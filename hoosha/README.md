# Hoosha shot submission

`generate_shot.py` uses Python 3.9+ standard-library modules only. It uploads
ordered references, then submits a single video generation using the multipart
fields captured in the local sample requests. It does not poll, download video,
approve footage or modify the shot tracker. A successful response means a
submission response, not finished or approved footage.

## Credentials

The original browser captures contain access **and refresh credentials**. Treat
them as exposed: revoke/rotate the session, and do not commit or share the captures.
They are ignored by this directory's `.gitignore`; the script never reads them.
Supply a current access token via the environment or the repository-root `.env`.
Both `HOOSHA_TOKEN=ey...` and `HOOSHA_TOKEN=Bearer ey...` are accepted; the script
adds exactly one `Bearer` prefix. Optional matching quotes and `export` are
supported. The file is parsed as text, never executed. Environment values take
precedence over the file; `--env-file /path/to/.env` selects another token file.
The root `.env` is Git-ignored. Keep alternate token files outside Git too.
For example, in bash or zsh (hidden input; no token in shell history):

```sh
read -rs HOOSHA_TOKEN
export HOOSHA_TOKEN
```

For automatic recovery from HTTP 401, add `SECURE_REFRESH_TOKEN=your_refresh_token`
to the same `.env` (or environment). The script follows the captured empty POST
to `/account/api/token/refresh/`, sending the `__Secure-refresh_token` cookie.
It accepts an access token named `access`, `access_token` or `token` at the root,
under `result` or under `data`; an ambiguous or missing token stops the request.
On success it atomically updates `HOOSHA_TOKEN` in `.env`, preserving unrelated
settings and comments, with owner-only file permissions. A rotated refresh cookie
is also saved as `SECURE_REFRESH_TOKEN`. Active environment overrides are updated
within the script's process (not your parent shell). Tokens are never printed or
included in receipts. Each failed request is retried only once, retaining its
generation idempotency key. A second 401 stops; there is no automatic login.

## Upload and generate

Create a UTF-8 plain-text prompt containing only the exact generation prompt.
Do not pass an entire Markdown take note with production metadata. For example,
with your own `prompt.txt` in the current directory:

```sh
python3 hoosha/generate_shot.py \
  --shot-id S01-B01-SH01 \
  --prompt-file ./prompt.txt \
  --image magi-scene-01-attachments/S01-B01-SH01_v01.png \
  --duration 6 \
  --output /tmp/hoosha-S01-B01-SH01-take01.json \
  --dry-run
```

Review the printed plan, then remove `--dry-run` to **upload and request a
potentially billable generation**. Dry-run needs no token and writes no receipt.
Repeat `--image` up to three times: argument order maps to `image1`, `image2`,
`image3`. Paths and prompts with spaces are supported. Alternatively, skip uploads
using repeated `--media-id EXISTING_ID`; do not combine this with `--image`.
Use `--prompt '…'` instead of `--prompt-file` for short prompts.

Captured defaults are `aspect_ratio=16:9`, `duration=6`, `quality=1080`,
`mode=magi-2`, `generate_audio=true`, `video_mode=reference-to-video`, with
`model=muse-video-2` on uploads. The different model names come directly from the
captures; their compatibility and other supported values have **not** been
verified against the live service. Override them with `--mode`, `--upload-model`,
`--quality`, `--aspect-ratio`, `--generate-audio` and `--video-mode` as needed.
One to three references are supported here; the captures do not establish support
for other media types, additional slots or text-only generation.

## Responses and recovery

- Generation JSON goes to stdout; progress goes to stderr. `--output` writes a
  new JSON receipt containing shot ID, exact prompt/settings, reference paths,
  upload responses, generation response and idempotency key. Existing receipts
  are never overwritten. Keep receipts outside Git: responses may contain private
  or signed links. Never place tokens in prompts or receipts.
- The supplied upload response uses `success=true` and `result.id`; this is
  supported automatically. The script also accepts one unambiguous string `id`,
  `uuid` or `media_id` at the response root or under `result` or `data`. Otherwise
  inspect the receipt and specify `--upload-id-field data.your_actual_id_field`.
  It does not guess IDs from URLs. Reuse an already uploaded ID with `--media-id`
  to avoid uploading it again.
- The supplied generation response uses `success=true` with `result.id`,
  `result.mode` and `result.status=PENDING`. The full response is printed and
  saved unchanged; `PENDING` is a queued job, not completed video. A response
  containing `success=false` stops the script with an error.
- Except for one refresh-and-retry on HTTP 401, requests are **not retried**,
  especially after timeouts. Check your account
  before resubmitting: the server may already have accepted the job. A fresh
  idempotency key is printed for each live invocation and saved in its receipt;
  `--idempotency-key` lets you reuse it deliberately, but server deduplication
  behavior is unverified. Default per-request timeout is 120 seconds.
- Submission HTTP errors do not print response bodies, to avoid accidentally
  exposing credentials. Non-JSON responses stop the script. Authentication,
  account credits and live API compatibility require your own account validation.

After reviewing actual output, record the provider job ID and selected media in
the existing [take-note workflow](../production/README.md#record-a-generated-take)
and [shot tracker](../production/shot-tracker.csv). This CLI does not change any
production status automatically.
