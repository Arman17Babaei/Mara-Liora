# Production workspace

This directory applies the [project filmmaking skills](../.agents/skills/README.md) to The First Promise. Working plans are proposals until reviewed; they do not change the locked narrative or grant artwork approval.

## File hierarchy and authority

| Record | Purpose and authority |
|---|---|
| [AGENTS.md](../AGENTS.md) | Project constraints and media records; explicit later user decisions take precedence |
| [Archived treatment](../docs/archive/treatment-v1.3.md), [archived breakdown](../docs/archive/scene-breakdown-v1.0.md) | Preserved locked narrative baseline |
| [Operational story](../docs/story.md) | Current story rules, overriding temple staging and 29 beat budgets |
| [Working treatment](../docs/treatment.md), [working breakdown](../docs/scene-breakdown.md) | Review revisions; no independent narrative approval |
| [Production plan](../docs/production.md) | Asset scope, production methods and delivery constraints |
| [Style](../assets/style.md), [asset library](../assets/README.md) | V3 rendering; canonical character/location/prop design specifications |
| [Reference register](../assets/references.md) and adjacent generation notes | Actual source files, reference roles, provenance, review and design selections |
| [Continuity](continuity.md) | Cross-shot chronology, physical/emotional state, blocking and unresolved selections |
| [Shot board](shot-board.md) | 35 parent production slots (39 proposed editorial segments with the opening wrist comparison): framing, performance, lighting, sound, acceptance and fallback |
| [Shot tracker](shot-tracker.csv) | Sole shot-level status, planned/actual duration, media, prompt, reference and approval links |
| [Sound plan](sound-plan.md) | Early spotting, motifs, perspective and stems |
| [QA](qa.md) | Animatic, take, edit and export review gates; evidence and open decisions |

Asset folders keep stable C/L/P IDs. L01A and L01B are sublocations under the existing `assets/locations/L01-elevated-sanctum/` path; the legacy directory name does not reinstate private-sanctum ritual staging. C03/C04 are age states, P05 belongs to L01 and P06 is shot-integrated. No new reference-sheet jobs or media directories are required. Large takes, editor projects and exports belong in agreed shared storage; record their actual links here when available.

## Make the placeholder edit

1. Read story, production plan, continuity and selected asset prompts. Resolve the lowest-cost staging with the text shot board first.
2. Build 35 ID/action/state slugs at tracker durations and add scratch chime, renewal, ambience and breath cues. Keep the review status of any existing stills visible.
3. Watch in real time, then test comprehension without explanatory lore. Record notes by shot/timecode using the QA format. No playable animatic is present in this repository audit.
4. If a shot splits, append a stable new shot ID; preserve existing IDs, beat membership and cumulative runtime. Update board and tracker together. Multi-day fixed-frame dissolves are compositing plans; additional discrete editorial cuts must be counted.
5. Replace only accepted placeholders with reviewed takes. Do not label a reference review or an animatic review as finished footage.

The tracker previously held 29 beat-level rows. On 16 December it was expanded to 35 shot rows, retaining every beat ID and its total budget. `budget_sec` now means usable shot duration, and `start_sec`/`end_sec` are edit positions in seconds. The sum is 180; there is no extra title/credit allowance. Film-only reduction to 175–178 seconds is a target to re-budget after submission rules are known, not an implemented cut.

## Record a generated take

A shot row describes the selected working take; preserve other versions and their notes rather than overwriting them. Use `S06-B03-SH01_v02.mp4` and matching `S06-B03-SH01_v02.md` in agreed storage. Store exact prompts in Git when public-safe, or link restricted source notes without copying private data here. Reference stills retain their existing asset IDs and adjacent notes.

Each take note must contain:

```text
Shot ID / version / parent take / change reason:
Creation date:
Actual media path or link / source provider path if different:
Exact positive and negative prompt:
Actual reference paths or links / versions / roles (identity, geometry, style):
Provider / tool / model / verification date / route / parameters:
Seed / request or job ID: not_provided if unavailable
Source start/end pose / costume / hair / anatomical hands / mark / prop possession:
Usable source in/out / source duration / intended edit duration / dimensions / fps:
Post-processing and derivative lineage (crop, glow, retime, color, audio):
Checksum / metadata or content credentials checked:
Origin / permitted use / unresolved source permissions:
QA findings / fix / fallback / next action:
Human approval evidence (who, when, reference, exact approved scope):
```

Use `not_provided`, `not_checked` or `not_applicable` honestly; a filename or version number is never approval. The selected take's note supplies the source/reference ledger and asset manifest information. Existing asset prompts plus continuity supply the bible; do not start competing approval spreadsheets.

## Status and media records

Allowed tracker statuses: `TODO`, `IN_PROGRESS`, `REVIEW`, `APPROVED`, `BLOCKED`. TODO means planned; IN_PROGRESS means work actually started; REVIEW requires an actual deliverable link; APPROVED requires human evidence and approved scope; BLOCKED names the missing dependency. Pending generation dependencies remain in `blocker`; placeholders can proceed without changing them to fabricated completed work. All four opening shots have REVIEW still candidates; the other 31 rows remain TODO. Three new opening stills/keyframes are linked from the tracker (the offering motion is not produced); S01-B03-SH02 retains an archived historical candidate. No shot is approved.

Record selected media, exact prompt/take note, actual usable duration, source reference versions, QA note and next action. Fill `approval_evidence` only with actual human review. `reference_version` records the versions actually used, not planned dependencies. Blank actual-duration/media cells mean no recorded output. Reference design readiness stays in the reference register; it does not promote shot status.

Import accepted deliverables into one master timeline and record selected source in/out, compositing, retime and audio changes in the linked take/edit note. Compare adjoining shots and the late/final state pair. Final human approval and measured export QA are separate from any mechanical QA report result.

## Skill application and audit scope

| Skill | Concrete project record |
|---|---|
| storyboard-previsualization | Shot board and placeholder-edit procedure |
| cinematic-shot-direction | Per-shot frame, gaze, axis, camera, duration and fallback |
| performance-direction | Playable actions in shot board; protected versus keeper behavior in continuity |
| visual-style-direction | Existing V3 direction and sequence colors; shot lighting inherits it |
| lighting-direction | Motivated source/contrast contract and shot-to-shot light continuity |
| character-design-continuity | Existing character state tables plus cross-shot continuity |
| asset-continuity-management | Existing reference register, take-note contract and linked tracker fields |
| google-gemini-image | Existing still prompts, labeled reference roles; verify provider only at actual use |
| editing-montage | Timed slots, sound bridges, recurring frames and protected final embrace |
| sound-design-foley | Spotting, mix hierarchy, source logging and synchronized stems |
| generated-media-qa | Evidence-based gates, findings format and export playback checks |

This alignment is a document/structure audit. It does not validate unseen concepts, approve identities, generate media, establish rights or prove an animatic works. Existing media, historical exact prompts, locked archives and upstream skill files are preserved. Provider selection, installation, paid calls and publishing are outside this documentation task.
