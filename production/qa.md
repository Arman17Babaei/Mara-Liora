# Review gates and evidence

Human approval remains separate from agent review. This plan does not claim footage, animatic playback, image inspection, rights clearance or final export verification.

## Gates

| Gate | Acceptance evidence | Current state / next action |
|---|---|---|
| Document structure | Existing links resolve; 29 stable beats mapped to 35 unique shots; beat budgets preserved; all slots contiguous and total 180s | PASS on 16 Dec: 35 unique shots, 29 preserved beat budgets, contiguous 180s and local links checked; no artwork approval implied |
| References / style | Human-selected identities/rendering/props plus annotated sightlines and exact late/final pair | PARTIAL: existing C02/animated C05/C06/L01/L03/props accepted; new Mara pair, two-story exterior/panorama and memory await review. Mark right-underside integration and actual blocking tests remain pending; see [register](../assets/references.md) |
| Animatic | Actual full playback with scratch clock/response/breath; unfamiliar viewer understands relationship, cost, failure, substitute, uncertain choice and final smile | TODO: assemble slugs/stills, add sound and record comprehension notes |
| Generated take | Actual file opens; correct reference versions, identity, age, anatomy, props, expression, gaze, lighting, usable action and duration | TODO: log exact take notes; review stills at thumbnail/shot size/detail and clips at normal speed plus frame inspection |
| Sequence edit | Adjacent shots preserve direction, costume, marks and prop state; renewal timing works; no healing or unseen-glow violation | TODO: check source in/out and all joins; revise and replay surrounding shots |
| Audio / captions | Intelligible mix, meaningful cues, sync, no clipping, measured chosen loudness target; required captions match final voice and meaningful sound | TODO: record actual listening/measurement evidence after picture exists |
| Final delivery | Actual rendered file meets confirmed format/dimensions/fps/audio/color/caption requirements; full playback, duration ≤180s including titles/credits/fade; backup | TODO: export, independently review playback and confirm submission requirements and approval |

A structurally valid document package does not pass later gates. Do not check a gate as complete based on a plan, attractive still, tool result or unplayed timeline.

## Protected story and continuity checks

- Opening city beauty and happiness remain sincere; citizens retain thought, agency, love and physical pain.
- Successful ritual: both matching marks glow; active keeper still suffers; Mara never sees Liora's glow during Mara's offerings.
- Exactly 20:00: first strike releases accumulated painful emotion when renewal is missed; late success restores protection without healing injury or resetting crowd positions.
- Recognition: matching selected mark plus same infant wrapping cloth; young Mara leaves the infant on the threshold; no lore explanation.
- Private failed substitute: Mara refuses to risk Liora, attendant protects himself, no attendant glow/response; crowd interruption proves failure; Mara renews at the public altar.
- Final attempt: Liora chooses without certainty or Mara's permission; one relic, public altar, unchanged civilian costume; new injury persists.
- Final reversal: exact same late Mara body, wounds, fatigue, costume and supported posture; expression changes only. Liora grieves; love persists; embrace mirrors earlier comfort.
- Practical: one clock, one temple, connected recovery chamber; no second ritual altar/home or duplicated temple through window.

## Findings and review record

Use an adjacent take note or public-safe review Markdown file; link it in tracker `qa_record`. For whole-cut notes, link the versioned shared-storage review export and record actual playback coverage.

```text
Shot/cut ID, version, source file/link, reviewer, date:
Basis: project rule / reviewed design / production heuristic (name which)
Coverage: frames or time range actually inspected; viewer/device; audio on/off
Verdict: Pass / Pass with notes / Revise / Reject / Escalate
Finding: severity | timecode/frame/region | issue | evidence | smallest fix
Retest: changed area + surrounding cuts + full viewing/playback as appropriate
Unverified: missing source, unknown permissions, unavailable measurements
Human approval: pending, or actual who/when/link/scope
```

Keep requirement, observation and judgment distinct. Critical findings prevent delivery (corrupt file, missing core causality, runtime breach or unresolved required rights/spec); major findings need revision (lead identity/hand drift, physical healing, wrong mark visibility, confusing geography, unintelligible key audio); minor polish can remain only with recorded human acceptance. A QA Pass never writes APPROVED automatically.

The vendored [normalization helper](../.agents/skills/generated-media-qa/scripts/normalize_qa_report.py) is optional when a structured JSON report is needed. It normalizes supplied evidence and policy; it does not inspect media or grant approval. No extra report schema or automated release service is required for this film.

## Decisions still open

| Decision | Needed for |
|---|---|
| Master edit/storage path | Linking media and versioned exports |
| Resolution/fps/codec/color/audio/loudness and captions/disclosure requirements | Provider output choice and final delivery |
| Mandatory titles/credits/logo | Runtime allocation: current shot slots use all 180 seconds |
| Current still/video provider, supported inputs, duration, cost and usage terms | Actual generation; verify official docs at use |
| Source music/Foley/media usage evidence and any required attribution | Public delivery |

These open items remain explicit dependencies; the document alignment can finish without fabricating their answers or marking media ready.

## Document audit — 16 December 2026

Mechanical checks compared the expanded tracker with the pre-expansion beat tracker: every beat ID, beat window, total budget, prior status, actual-duration/media/reference cell and generation blocker was preserved. Shot IDs are unique; each has a board entry. There are 17 proposed new motion slots, with remaining slots using stills, composites or reused motion. All 190 local Markdown file/anchor links resolved across the repository at this check.

Eight PNG headers, sizes and SHA-256 values were recorded in the reference register; the three pre-existing recorded hashes matched their files. No media pixels, clips, audio or playable timeline were reviewed. Locked archives, existing images, historical exact generation prompts and upstream SKILL.md files were unchanged. All 35 shot statuses remain TODO, and generated reference proofs remain REVIEW. This passes the document-structure gate only.

The seven vendored QA report-normalization tests passed during the final repository check. These test report handling only; they do not validate or approve media.
