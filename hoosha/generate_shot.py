#!/usr/bin/env python3
"""Upload ordered reference images and submit one Hoosha video generation."""

import argparse
from http.cookies import SimpleCookie
import json
import mimetypes
import os
from pathlib import Path
import shutil
import sys
import tempfile
import urllib.error
import urllib.request
import uuid


API_BASE = "https://api.hoosha.ai"


class RequestError(Exception):
    pass

class Unauthorized(RequestError):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, url):
        return None


def load_setting(env_file, key):
    value = os.environ.get(key, "").strip()
    if not value and env_file.is_file():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line.startswith("export "):
                line = line[7:].lstrip()
            name, separator, candidate = line.partition("=")
            if separator and name.strip() == key:
                value = candidate.strip()
                if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                    value = value[1:-1].strip()
    return value

def normalize_token(token):
    if token.lower().startswith("bearer "):
        token = token[7:].strip()
    if not token or any(character.isspace() or character in ';"\\' for character in token):
        raise RequestError("Set a valid HOOSHA_TOKEN in the environment or .env file.")
    return token

def load_token(env_file):
    return normalize_token(load_setting(env_file, "HOOSHA_TOKEN"))

def save_tokens(env_file, updates):
    text = env_file.read_text(encoding="utf-8-sig") if env_file.exists() else ""
    lines = text.splitlines(keepends=True)
    remaining = dict(updates)
    result = []
    for line in lines:
        candidate = line.strip()
        if candidate.startswith("export "):
            candidate = candidate[7:].lstrip()
        name, separator, value = candidate.partition("=")
        name = name.strip()
        if separator and name in updates:
            if name in remaining:
                result.append(f"{name}={remaining.pop(name)}\n")
        else:
            result.append(line)
    if remaining:
        if result and not result[-1].endswith("\n"):
            result.append("\n")
        result.extend(f"{name}={value}\n" for name, value in remaining.items())
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=env_file.parent,
                                         prefix=".hoosha-env-", delete=False) as target:
            temporary_path = Path(target.name)
            target.write("".join(result))
            target.flush()
            os.fsync(target.fileno())
        os.replace(temporary_path, env_file)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)

class AuthSession:
    def __init__(self, env_file, timeout):
        self.env_file = env_file
        self.timeout = timeout
        self.token = load_token(env_file)

    def refresh(self):
        refresh_token = load_setting(self.env_file, "SECURE_REFRESH_TOKEN")
        if not refresh_token:
            raise RequestError("HTTP 401: set SECURE_REFRESH_TOKEN to enable token refresh.")
        refresh_token = normalize_token(refresh_token)
        request = urllib.request.Request(
            API_BASE + "/account/api/token/refresh/", data=b"", method="POST",
            headers={"Accept": "application/json", "Origin": "https://hoosha.ai",
                     "Referer": "https://hoosha.ai/",
                     "Cookie": f"__Secure-refresh_token={refresh_token}"},
        )
        try:
            with urllib.request.build_opener(NoRedirect).open(request, timeout=self.timeout) as response:
                payload = json.loads(response.read())
                cookies = SimpleCookie()
                for header in response.headers.get_all("Set-Cookie", []):
                    cookies.load(header)
        except (urllib.error.URLError, OSError, ValueError) as error:
            raise RequestError("Token refresh failed; no further retry attempted. Check your session.") from error
        if not isinstance(payload, dict) or payload.get("success") is False:
            raise RequestError("Token refresh reported failure; no retry attempted.")
        containers = [payload] + [payload[name] for name in ("result", "data")
                                  if isinstance(payload.get(name), dict)]
        candidates = {value for container in containers
                      for name in ("access", "access_token", "token")
                      for value in [container.get(name)] if isinstance(value, str) and value.strip()}
        if len(candidates) != 1:
            raise RequestError("Refresh response has no unambiguous access token; no retry attempted.")
        access_token = normalize_token(candidates.pop())
        updates = {"HOOSHA_TOKEN": access_token}
        if "__Secure-refresh_token" in cookies:
            updates["SECURE_REFRESH_TOKEN"] = normalize_token(cookies["__Secure-refresh_token"].value)
        save_tokens(self.env_file, updates)
        self.token = access_token
        for name, value in updates.items():
            if name in os.environ:
                os.environ[name] = value
        print("Access token refreshed and saved to token file.", file=sys.stderr)

    def post(self, endpoint, fields, file_path=None, key=None):
        try:
            return post_multipart(endpoint, fields, self.token, self.timeout, file_path, key)
        except Unauthorized:
            self.refresh()
        return post_multipart(endpoint, fields, self.token, self.timeout, file_path, key)


def post_multipart(endpoint, fields, token, timeout, file_path=None, key=None):
    boundary = "hoosha-" + uuid.uuid4().hex
    with tempfile.TemporaryFile() as body:
        for name, value in fields.items():
            body.write(
                f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"'
                f"\r\n\r\n{value}\r\n".encode("utf-8")
            )
        if file_path is not None:
            filename = file_path.name.replace('"', '_').replace("\\", "_")
            filename = filename.replace("\r", "_").replace("\n", "_")
            mime_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
            body.write(
                f'--{boundary}\r\nContent-Disposition: form-data; name="file"; '
                f'filename="{filename}"\r\nContent-Type: {mime_type}\r\n\r\n'.encode("utf-8")
            )
            with file_path.open("rb") as source:
                shutil.copyfileobj(source, body)
            body.write(b"\r\n")
        body.write(f"--{boundary}--\r\n".encode("ascii"))
        size = body.tell()
        body.seek(0)
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Content-Length": str(size),
            "Origin": "https://hoosha.ai",
            "Referer": "https://hoosha.ai/",
        }
        if key:
            headers["Idempotency-Key"] = key
        request = urllib.request.Request(endpoint, data=body, headers=headers, method="POST")
        try:
            with urllib.request.build_opener(NoRedirect).open(request, timeout=timeout) as response:
                payload = response.read()
        except urllib.error.HTTPError as error:
            exception = Unauthorized if error.code == 401 else RequestError
            raise exception(
                f"HTTP {error.code} from {endpoint}. No retry was attempted; "
                "check your Hoosha account before resubmitting."
            ) from error
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            raise RequestError(
                f"Network failure ({type(error).__name__}) from {endpoint}. "
                "The request may have been accepted; check Hoosha before retrying."
            ) from error
    try:
        response = json.loads(payload)
    except (ValueError, UnicodeDecodeError) as error:
        raise RequestError(
            f"Non-JSON response from {endpoint}; check Hoosha before retrying."
        ) from error
    if isinstance(response, dict) and response.get("success") is False:
        raise RequestError(f"Hoosha reported success=false from {endpoint}.")
    return response


def media_id(response, field_path):
    if field_path:
        value = response
        try:
            for component in field_path.split("."):
                value = value[component]
        except (KeyError, TypeError):
            raise RequestError(f"Upload response has no field {field_path!r}.") from None
        if isinstance(value, str) and value.strip():
            return value
        raise RequestError("The configured upload ID field must be a non-empty string.")
    candidates = []
    containers = [response]
    if isinstance(response, dict):
        for name in ("result", "data"):
            if isinstance(response.get(name), dict):
                containers.append(response[name])
    for container in containers:
        if isinstance(container, dict):
            for name in ("id", "uuid", "media_id"):
                value = container.get(name)
                if isinstance(value, str) and value.strip() and value not in candidates:
                    candidates.append(value)
    if len(candidates) != 1:
        raise RequestError(
            "Cannot unambiguously identify the uploaded media. Inspect the saved upload "
            "response and pass --upload-id-field (for example data.id)."
        )
    return candidates[0]


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shot-id", required=True, help="Production shot ID (receipt label only)")
    prompt = parser.add_mutually_exclusive_group(required=True)
    prompt.add_argument("--prompt")
    prompt.add_argument("--prompt-file", type=Path, help="UTF-8 plain text, sent verbatim")
    parser.add_argument("--image", action="append", type=Path, default=[],
                        help="Local reference; repeat in image1, image2, image3 order")
    parser.add_argument("--media-id", action="append", default=[],
                        help="Existing upload ID; cannot be combined with --image")
    parser.add_argument("--aspect-ratio", default="16:9")
    parser.add_argument("--duration", type=int, default=6)
    parser.add_argument("--quality", default="1080")
    parser.add_argument("--mode", default="magi-2", help="Generation model")
    parser.add_argument("--upload-model", default="muse-video-2")
    parser.add_argument("--video-mode", default="reference-to-video")
    parser.add_argument("--generate-audio", choices=("true", "false"), default="true")
    parser.add_argument("--upload-id-field", help="Dotted path in upload JSON, e.g. data.id")
    parser.add_argument("--idempotency-key", default=str(uuid.uuid4()))
    parser.add_argument("--timeout", type=float, default=120)
    parser.add_argument("--env-file", type=Path,
                        default=Path(__file__).resolve().parent.parent / ".env",
                        help="Token file (default: repository-root .env); environment takes precedence")
    parser.add_argument("--output", type=Path, help="New JSON receipt; existing files are never overwritten")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print request plan, no network")
    args = parser.parse_args()
    if args.image and args.media_id:
        parser.error("use --image or --media-id, not both")
    if not 1 <= len(args.image or args.media_id) <= 3:
        parser.error("provide 1–3 references (the captured request has three image slots)")
    if args.duration <= 0 or not 0 < args.timeout < float("inf"):
        parser.error("duration and timeout must be positive finite values")
    if any(not identifier.strip() for identifier in args.media_id):
        parser.error("media IDs must not be empty")
    if not args.idempotency_key.strip() or any(
        character in args.idempotency_key for character in "\r\n"
    ):
        parser.error("idempotency key must be non-empty and contain no newlines")
    for image in args.image:
        if not image.is_file():
            parser.error(f"reference does not exist or is not a file: {image}")
    args.prompt_text = args.prompt_file.read_text(encoding="utf-8") if args.prompt_file else args.prompt
    if not args.prompt_text.strip():
        parser.error("prompt must not be empty")
    return args


def main():
    args = parse_args()
    fields = {
        "prompt": args.prompt_text,
        "aspect_ratio": args.aspect_ratio,
        "duration": str(args.duration),
        "quality": args.quality,
        "mode": args.mode,
        "generate_audio": args.generate_audio,
        "video_mode": args.video_mode,
    }
    if args.dry_run:
        print(json.dumps({
            "shot_id": args.shot_id,
            "upload_endpoint": API_BASE + "/chatai/media-upload/",
            "upload_model": args.upload_model,
            "references": [str(image) for image in args.image] or args.media_id,
            "generation_endpoint": API_BASE + "/chatai/ai-video/generate/",
            "fields": fields,
            "idempotency_key": args.idempotency_key,
        }, ensure_ascii=False, indent=2))
        return
    session = AuthSession(args.env_file, args.timeout)
    receipt = {
        "shot_id": args.shot_id,
        "idempotency_key": args.idempotency_key,
        "uploads": [],
        "generation_fields": fields,
    }
    output = args.output.open("x", encoding="utf-8") if args.output else None
    try:
        identifiers = list(args.media_id)
        for image in args.image:
            print(f"Uploading {image}…", file=sys.stderr)
            response = session.post(
                API_BASE + "/chatai/media-upload/", {"model": args.upload_model},
                file_path=image,
            )
            receipt["uploads"].append({"path": str(image), "response": response})
            identifiers.append(media_id(response, args.upload_id_field))
        fields.update({f"image{index}": identifier for index, identifier in enumerate(identifiers, 1)})
        print(f"Submitting {args.shot_id}; idempotency key: {args.idempotency_key}", file=sys.stderr)
        receipt["generation_response"] = session.post(
            API_BASE + "/chatai/ai-video/generate/", fields,
            key=args.idempotency_key,
        )
        print(json.dumps(receipt["generation_response"], ensure_ascii=False, indent=2))
    except (RequestError, OSError) as error:
        receipt["error"] = str(error)
        raise
    finally:
        if output:
            with output:
                json.dump(receipt, output, ensure_ascii=False, indent=2)
                output.write("\n")
        elif receipt["uploads"]:
            print("Upload responses (use --output to retain a receipt):", file=sys.stderr)
            print(json.dumps(receipt["uploads"], ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (RequestError, OSError, UnicodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
