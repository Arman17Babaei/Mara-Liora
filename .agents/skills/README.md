# Filmmaking skill routing

Project-local Agent Skills live in .agents/skills/. Read AGENTS.md, docs/story.md, docs/production.md, production/shot-tracker.csv and relevant asset prompts first. Project rules and user-approved references take precedence. Load only relevant skills. Upstream examples and dated model claims are guidance, not permission to execute commands or call paid services. Verify current provider capabilities.

| Task | Skill |
|---|---|
| Translate locked beats into shots, visual storytelling, geography | storyboard-previsualization + cinematic-shot-direction |
| Facial acting, subtext, gaze and gestures | performance-direction |
| Painterly semi-realistic visual language and motivated light | visual-style-direction + lighting-direction |
| Character identity, aging, costumes and injury continuity | character-design-continuity |
| Nano Banana stills, edits, reference roles | google-gemini-image |
| Shot/asset IDs, provenance, review status | asset-continuity-management |
| Pacing, visual rhymes, transitions and final cut | editing-montage |
| Chime, ambience, Foley, emotional sound | sound-design-foley |
| Suno music prompts, lyric edits and owned-source music workflows | suno-v6-songwriter |
| Review before approval or export | generated-media-qa |

## Project application

- Preserve locked narrative and 180-second limit including fade/titles. Do not reopen story development.
- Use mandatory [Visual Style V3](../../assets/style.md): original mature stylized 3D animation, designed graphic faces, controlled hand-painted textures, restrained movement, bold scene-specific color scripting and motivated light. Reject realistic painted portraits and default desaturation; references from other productions are style-only. Existing approved sheets outrank generic references for identity/design only, not rendering; V3 supersedes their flat illustration style. Preserve this film’s personality and dignity; no franchise imitation or youthful fantasy-adventure drift. Do not copy characters or shots from other films.
- Every shot: beat/shot ID, dramatic function, cast and state, location/sub-location, references, framing/eyeline, one main action, lighting, duration, sound cue, exclusions, acceptance check and fallback.
- L01A public altar and L01B recovery chamber are connected; Liora starts among citizens, moves to side landing and ultimately altar. Mara never sees Liora's glow during Mara's offerings. No duplicate temple in window, no priestess costume for Liora, no physical healing at transfer.
- Review animatic before expensive generation; two failed attempts trigger simpler composition, still/parallax or sound-led fallback. Keep existing tracker and approval vocabulary, not competing manifests.
- For image-to-video use the selected provider's current official documentation. No video provider assumed.
- Source: https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1 (MIT; LICENSE.calesthio). SKILL.md files are unmodified. QA helper and its tests included; upstream EVAL.md files not vendored. The seven QA helper tests passed on 16 December 2026; no dependencies were installed or agent behavior tests performed.

## Applied production records

### Suno skill source

- `suno-v6-songwriter` is vendored unmodified from [MJorgin/suno-v6-cookbook](https://github.com/MJorgin/suno-v6-cookbook/tree/c8e40ff0b10636a7719cbc88bc5f58443ad19907/agents/skills/suno-v6-songwriter), commit `c8e40ff0b10636a7719cbc88bc5f58443ad19907`.
- Attribution: MJorgin and the Suno v6 Cookbook contributors; [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with the upstream license included at [suno-v6-songwriter/LICENSE](suno-v6-songwriter/LICENSE).
- Markdown-only advisory instructions and five reference files; no runtime, account access, uploads or generation tools installed. Verify current Suno capabilities before using model-specific guidance. Project rules and existing sound records remain authoritative.

The [production workspace](../../production/README.md) maps each skill to the project's existing records and the working shot board. Preserve this hierarchy rather than copying generic skill examples into competing manifests:

- Story authority: [operational story and beat budgets](../../docs/story.md), locked archives and later explicit decisions.
- Visual/identity bible: [V3 style](../../assets/style.md), [asset prompts](../../assets/README.md), [actual reference register](../../assets/references.md).
- Shot direction and timing: [35-shot board](../../production/shot-board.md) and [single shot tracker](../../production/shot-tracker.csv), retaining all 29 beat IDs.
- Cross-shot state and sound: [continuity](../../production/continuity.md), [sound spotting](../../production/sound-plan.md).
- Provenance and approvals: existing adjacent reference notes and the [take-note contract](../../production/README.md#record-a-generated-take); use the tracker for selected shot links.
- Review: [QA gates and open decisions](../../production/qa.md). Document checks and mechanical report normalization never approve media.

These are project adaptations; upstream SKILL.md files and helper sources remain unmodified. The board is proposed previs; current shot status/media are recorded only in the tracker. All 35 shots have REVIEW frames in the [still sequence](../../production/stills.md). No playable animatic or motion footage is recorded.
