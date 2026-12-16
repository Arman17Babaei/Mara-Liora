# Shot board — working previs V1

Prepared 16 December 2026 from [the operational story](../docs/story.md), existing asset prompts and project filmmaking skills. This is a text shot board for a timed placeholder edit, not an approved animatic or generated footage. All framing, screen directions, splits and methods below are production proposals. Locked narrative, beat IDs and beat budgets are preserved. Human review remains pending.

**Edit promise:** Over 180 seconds, make the audience understand a mother's costly attempt to reconnect and a daughter's uncertain choice that reverses their emotional separation, while their love and the city's genuine beauty endure.

## Shared shot contract

- [Tracker](shot-tracker.csv) is the sole shot status, timing and media record. Each heading below is a stable shot ID. Use existing environment, crowd and prop plates in lead composites and the master timeline.
- 35 editorial slots; 17 proposed new motion clips. Still, composite and reuse rows request no new moving clip. Multi-day dissolves stay in one fixed composition; if the animatic needs additional discrete cuts or motion jobs, count and re-budget them explicitly. Usable durations exclude source handles; request short still handles only if the selected provider supports them. No video provider, queue time or capability is assumed.
- Provisional 16:9, normal field of view for people, moderate wide for geography, level eye-height cameras unless stated. Keep camera locked; any motion is composited parallax unless specified. Keep faces and essential marks clear of possible subtitle area. Export resolution/frame rate and caption requirements await submission specifications.
- Proposed temple axis: altar upstage, congregation downstage, landing/door on one service side. Liora's path to altar reads left-to-right; keep cameras on the congregation side of that path. This is a screen plan to test against the L01 master, not approved architecture. Use [continuity checks](continuity.md) before generating interiors; never mirror approved asymmetric designs to fit this plan.
- Relationship two-shots use Mara frame-left / Liora frame-right and opposing eyelines. Bridge location/time changes with an establishing frame or explicit cut; preserve pose, hands, costume, prop possession, key direction and gaze on continuous cuts. The final composition echoes the earlier embraces without reversing anatomical handedness.
- Lighting inherits [V3 sequence color direction](../assets/style.md#color-script-flexible-production-defaults-not-fixed-palettes). Temple evening: broad warm city-opening light plus cool sky bounce, source side fixed by reviewed master; no invented practicals. L03: open daylight, warm faces/cool foliage bounce. L01B: same city-facing window logic, softer falloff, hall light through door only when open. L04: simple subdued ambient doorway light. Keep scar/mark and eyes readable; renewal changes established mark glow, not the whole lighting rig.
- References: each listed C/L/P ID resolves to its prompt through [asset library](../assets/README.md); use actual selected file/version from [reference register](../assets/references.md). C01/P01/L02 legacy sources lock design only; V3 proofs remain REVIEW. Missing P03/P04, C02 body, L01 geometry, C05 hand and Liora offering-hand selections block final generation of affected shots, while text placeholders can proceed.
- Current locks: matching marks on palm-facing underside of anatomical RIGHT wrist below crease, never side/top; re-test concealment. Round two-story temple, hall/recovery upstairs. Memory: closed door, naturally resting infant with supported full swaddle, quieter young Mara color and shoulder-led backward look; mark may be hidden naturally.

- Exclusions for every shot: identity/age/costume drift, mirrored left-hand injury or relic mount, mark redesign, continuous glow, second relic/altar/home, priestess Liora, physical healing, Mara seeing Liora glow during Mara offerings, added saint/cave lore, procedural injury, gore, copied franchise designs, realistic portrait rendering and blanket desaturation.

## Prompt construction

For a still, combine the V3 prefix, only the relevant asset anchors, and this shot's frame/action/state/lighting and exclusions. For motion, use a human-selected still as geometry/identity input and request one continuous shot with its single primary action, start/end pose, usable duration and no internal cuts. The entries below are direction specifications; save the exact combined prompt and actual reference paths used before running a provider. The [take-note format](README.md#record-a-generated-take) captures tool metadata, references, lineage and approvals without guessing unknown fields. Verify current official provider documentation only when choosing or running that provider; no API/model claims are made here.

## Timed panels

Replace every slot with a plain ID/action/state slug first. Add scratch chime, response and breath cues from the [sound plan](sound-plan.md); watch the whole 180-second edit. This document does not claim a timeline or playable animatic exists. Protect recognition, first reversal, failed substitute, uncertain choice and final embrace before polish. See [QA gates](qa.md) for review and concrete unresolved decisions.

## S01-B01-SH01

000–006s · 6s usable · still/parallax · L02 · C06

- **Purpose:** Establish a truly desirable city and temple destination.
- **Frame / camera / gaze:** Extreme wide; elevated city panorama; slow composited approach toward the single temple.
- **Action / performance:** Citizens gather naturally; keep individual gestures minimal.
- **Sound / cut:** City water and conversation; opening melody; distant hall air.
- **State / acceptance:** One temple; retain source canals, terraces and trams; sincere public happiness.
- **Fallback after two failed attempts:** Hold approved panorama with layered crowd silhouettes; lose travel, retain beauty.

## S01-B02-SH01

006–011s · 5s usable · still/composite · L01A · C01 C06 P02 P06

- **Purpose:** Establish Mara as beloved and locate the nightly ritual.
- **Frame / camera / gaze:** Congregation-side medium wide; Mara at altar, side landing and recovery door readable; clock only if geographically visible.
- **Action / performance:** Mara acknowledges raised flowers with her characteristic gentle smile.
- **Sound / cut:** Crowd warmth; clock mechanism rises beneath melody.
- **State / acceptance:** Early C01; left-hand damage; clock approaches 20:00; no second clock.
- **Fallback after two failed attempts:** Hold master and composite clock detail within frame; reuse the environment plate.

## S01-B03-SH01

011–015s · 4s usable · motion · L01A · C01 P01 P03 P05

- **Purpose:** Show renewal costs Mara physical and emotional pain.
- **Frame / camera / gaze:** Altar-side waist-up; right grip and scarred left hand readable without injury mechanics; congregation-side axis.
- **Action / performance:** Mara contains a single recoil; finish on visible pain as her mark lights.
- **Sound / cut:** Eight chimes begin at renewal; restrained breath; renewal response on success.
- **State / acceptance:** Right hand holds relic; left supplies offering; active keeper remains distressed; frame out procedural contact.
- **Fallback after two failed attempts:** Two approved poses with composited mark; no contact animation.

## S01-B03-SH02

015–018s · 3s usable · still/composite · L01A · C02 C06 P03

- **Purpose:** Reveal matching glow to audience while public joy remains sincere.
- **Frame / camera / gaze:** Close foreground Liora wrist with face and celebrating congregation behind; Mara outside this camera-facing sightline.
- **Action / performance:** Liora watches with genuine warmth; keep wrist naturally occluded from Mara.
- **Sound / cut:** Carry same chime/renewal tail and rising congregation response.
- **State / acceptance:** Same successful instant as preceding shot; same P03 shape; Mara cannot see Liora glow.
- **Fallback after two failed attempts:** Hold wrist/crowd plate and animate glow only; preserve eyeline.

## S02-B01-SH01

018–023s · 5s usable · motion · L02 · C01 C02 P03

- **Purpose:** Turn an ordinary encounter into recognition.
- **Frame / camera / gaze:** Medium two-shot; Mara frame-left looks down-right toward Liora wrist; maintain relationship axis.
- **Action / performance:** Mara tries to greet her, then her practiced smile stops on the unlit mark.
- **Sound / cut:** City bed bridges from celebration; music thins for recognition.
- **State / acceptance:** Post-ritual same costumes; mark unlit; Liora remains intelligent and curious.
- **Fallback after two failed attempts:** Held reaction with matched wrist crop; lose subtle gaze animation.

## S02-B02-SH01

023–029s · 6s usable · still/composite · L02 · C01 C02 P03 P04

- **Purpose:** Make mother-daughter identification readable without exposition.
- **Frame / camera / gaze:** Tight two-person hands/face composition; compare wrists and reveal cloth in Liora possession.
- **Action / performance:** Liora presents the worn cloth; Mara recognizes its selected motif.
- **Sound / cut:** Close cloth rustle; restrained breath; city bed stays present.
- **State / acceptance:** One selected P03 placement on both; P04 wrapping-cloth scale and motif; no extra mark.
- **Fallback after two failed attempts:** Composite approved marks and cloth into held two-shot; keep motif readable.

## S02-B03-SH01

029–032s · 3s usable · still/parallax · L04 · C03 C04 P03 P04

- **Purpose:** Confirm abandonment through a brief visual memory.
- **Frame / camera / gaze:** Doorstep medium wide; young Mara departing frame-left; wrapped infant remains on threshold.
- **Action / performance:** Hold separation, with infant face and marked wrist safely visible.
- **Sound / cut:** Present cloth sound bridges into muted threshold ambience.
- **State / acceptance:** C03 age 23–25 shares C01 identity; P04 wraps infant; no new orphanage set.
- **Fallback after two failed attempts:** Single shared C03/C04/L04 frame; no independent infant generation.

## S02-B03-SH02

032–035s · 3s usable · motion · L02 · C01 C02 P04

- **Purpose:** Resolve recognition in an embrace that the ending can mirror.
- **Frame / camera / gaze:** Medium two-shot; return to Mara left/Liora right; same height and angle planned for S08-B02.
- **Action / performance:** Mara reaches into one embrace; Liora returns affection sincerely.
- **Sound / cut:** Cloth and shared breath; melody returns softly.
- **State / acceptance:** Return to present early costume; Liora retains cloth until S03 handoff; log exact arm pose.
- **Fallback after two failed attempts:** Two held embrace poses and sound; preserve mirrored composition.

## S03-B01-SH01

035–043s · 8s usable · still/composite · L03 · C01 C02

- **Purpose:** Establish real affection and the passage of days.
- **Frame / camera / gaze:** Reusable bench two-shot, Mara left/Liora right; modest parallax; food stays shot dressing.
- **Action / performance:** Share a small meal; composite between-day costume states in the same staging.
- **Sound / cut:** Garden bed, light food handling, intimate melody variation.
- **State / acceptance:** Changes between days only; label costume states; no new cafe or extra sheet.
- **Fallback after two failed attempts:** Held bench scene with a gentle dissolve between costume states; no new angle.

## S03-B02-SH01

043–050s · 7s usable · reuse/composite · L01A · C01 C02 C06 P01 P03

- **Purpose:** Connect repeated renewal to worsening cost.
- **Frame / camera / gaze:** Reuse opening altar composition; one editorial montage slot with overlaid time-state changes.
- **Action / performance:** Repeat one contained recoil through altered costume/wrap states; no action chain.
- **Sound / cut:** Recurring chime/renewal motif; tired breaths accumulate.
- **State / acceptance:** Both marks on success; Liora now on side landing and hidden from Mara; increasing left-hand damage.
- **Fallback after two failed attempts:** Reuse ritual poses, clock and glow; no new generated motion clip.

## S03-B03-SH01

050–057s · 7s usable · motion · L03 · C01 C02 P04

- **Purpose:** Show Mara asking for emotional reconciliation.
- **Frame / camera / gaze:** Intimate chest-up two-shot at bench; Mara left holding cloth, Liora right.
- **Action / performance:** Mara offers an apology; Liora answers with sincere affection, seeking to reassure.
- **Sound / cut:** Breath and cloth first; optional provisional apology only if selected.
- **State / acceptance:** P04 passes to Mara at entry; Liora loves and understands without painful emotion.
- **Fallback after two failed attempts:** Hold apology and answering smile; use silence rather than added dialogue.

## S03-B04-SH01

057–063s · 6s usable · motion · L03 · C01 C02 P04

- **Purpose:** Expose the emotional distance inside their love.
- **Frame / camera / gaze:** Closer two-shot on same axis; hands/cloth low in frame; keep both faces.
- **Action / performance:** Mara searches Liora face then yields into her comfort; Liora tries to soothe.
- **Sound / cut:** Let breath interrupt melody; retain garden air.
- **State / acceptance:** Same encounter wardrobe and cloth; echo pose in final embrace without making Liora robotic.
- **Fallback after two failed attempts:** Held comfort pose plus breath; reduce tactical change, retain mismatch.

## S04-B01-SH01

063–070s · 7s usable · still/parallax · L03 · C06 P06

- **Purpose:** Extend the emotional contradiction to the whole city.
- **Frame / camera / gaze:** Memorial-corner medium wide; parent and child beside closed coffin; same garden geography.
- **Action / performance:** Child places a flower and leans into parent; affection and respect without grief.
- **Sound / cut:** Garden air and soft cloth; no horror sting.
- **State / acceptance:** Closed coffin only here; no cemetery; love remains genuine.
- **Fallback after two failed attempts:** Hold respectful parent-child pose with a flower insert composited in frame.

## S04-B02-SH01

070–077s · 7s usable · motion · L03 · C06

- **Purpose:** Prove emotional protection preserves agency and judgment.
- **Frame / camera / gaze:** Service-counter medium two-shot; worker left, official right; simple payment cue readable.
- **Action / performance:** Worker calmly challenges unfair payment and turns toward another remedy.
- **Sound / cut:** Clear payment tap and purposeful conversation texture; no exposition.
- **State / acceptance:** Same ensemble identities; assertive thinking, no blank smile; counter is garden dressing.
- **Fallback after two failed attempts:** Two held poses showing payment disagreement and chosen remedy.

## S04-B03-SH01

077–082s · 5s usable · still/composite · L03/L02 · C01 C06

- **Purpose:** Let Mara reinterpret beauty without declaring the city false.
- **Frame / camera / gaze:** Close Mara reaction over reused garden/square imagery; keep gaze to established public activity.
- **Action / performance:** Mara tries to find shared grief; eyes settle as understanding changes.
- **Sound / cut:** Opening melody thins, city sounds remain warm and ordinary.
- **State / acceptance:** Middle state; beauty and actual happiness persist; no dystopian palette reversal.
- **Fallback after two failed attempts:** Held Mara reaction over earlier plate; omit extra city coverage.

## S05-B01-SH01

082–089s · 7s usable · motion · L01A · C01 P01 P02 P05

- **Purpose:** Make refusal deliberate before the catastrophe.
- **Frame / camera / gaze:** Altar-side medium; clock insert composited only if needed; same side of ritual axis.
- **Action / performance:** Mara sets down the relic and withdraws her healthy right hand.
- **Sound / cut:** Clock mechanism foreground; hold back renewal response.
- **State / acceptance:** Relic remains on altar; no offering or mark glow; approaching 20:00.
- **Fallback after two failed attempts:** Held relinquished-relic pose and clock sound; preserve deliberate refusal.

## S05-B02-SH01

089–096s · 7s usable · still/composite · L01A/L02 · C06 P02

- **Purpose:** Make the missed deadline the immediate cause of suffering.
- **Frame / camera / gaze:** Matched crowd composition; clock state reaches exactly 20:00 as distress begins.
- **Action / performance:** Composited crowd expressions lose composure on first chime.
- **Sound / cut:** Eight chimes; first strike triggers distress; no renewal response.
- **State / acceptance:** Same evening clothes/positions; emotion returns immediately, not after eighth strike.
- **Fallback after two failed attempts:** Still crowd state change on first chime; sound carries escalation.

## S05-B03-SH01

096–102s · 6s usable · motion · L02 · C06 P06

- **Purpose:** Show why Mara cannot accept the cost of stopping.
- **Frame / camera / gaze:** Square medium wide; restrain action at frame edge; casualty aftermath and scattered flowers readable.
- **Action / performance:** A brief shove breaks gathering; cut action emphasis to people reacting and one motionless adult.
- **Sound / cut:** Distress and one restrained impact; no graphic injury sweeteners.
- **State / acceptance:** Select existing adult extra casualty; record outfit, position and flowers for next shot.
- **Fallback after two failed attempts:** Aftermath still with offscreen impact and reaction; lose visible shove.

## S05-B04-SH01

102–105s · 3s usable · reuse/composite · L01A · C01 P01 P03 P05

- **Purpose:** Show Mara trapped into restoring the Promise late.
- **Frame / camera / gaze:** Reuse altar-side frame; relic retrieved from same altar position; avoid procedural contact.
- **Action / performance:** Mara resumes renewal; contained painful pose and mark glow.
- **Sound / cut:** Renewal response begins only on success; catastrophe sound continues until then.
- **State / acceptance:** Mara remains distressed; right grips P01 and left supplies offering; late restoration.
- **Fallback after two failed attempts:** Reuse approved ritual pose with changed middle state and glow.

## S05-B04-SH02

105–107s · 2s usable · still/composite · L02 · C06 P06

- **Purpose:** Prove restored happiness cannot undo injury.
- **Frame / camera / gaze:** Match aftermath framing exactly; casualty and scattered flowers remain fixed.
- **Action / performance:** Survivors settle emotionally around the unchanged physical consequence.
- **Sound / cut:** Crowd noise settles; city bed returns without a reset.
- **State / acceptance:** Same casualty identity, position and outfit; no healing, disappearance or magical cleanup.
- **Fallback after two failed attempts:** Hold aftermath plate and change only surviving expressions.

## S06-B01-SH01

107–115s · 8s usable · reuse/composite · L01A · C01 C02 P01 P03

- **Purpose:** Compress weeks of escalating entrapment.
- **Frame / camera / gaze:** Repeat altar framing with composited costume, hair and wrap-state progression.
- **Action / performance:** Mara braces for the same duty; each state grows less capable.
- **Sound / cut:** Recurring clock/renewal; breath increasingly strained.
- **State / acceptance:** Keep age identity, left damage and right grip; Liora glow hidden; no decades-long aging.
- **Fallback after two failed attempts:** Reuse ritual poses; state changes and sound carry progression.

## S06-B02-SH01

115–121s · 6s usable · motion · L01B · C01 C05 P06

- **Purpose:** Show Mara deteriorating while the attendant retains agency.
- **Frame / camera / gaze:** Private medium two-shot; closed recovery door; no altar; flowers at frame edge.
- **Action / performance:** Mara knocks flowers aside; attendant withdraws to protect himself.
- **Sound / cut:** Flower scatter and cloth; subdued hall through closed door.
- **State / acceptance:** Same attendant face; physical recoil without resentment while protected; no public audience.
- **Fallback after two failed attempts:** Sound-led flower scatter with held defensive pose.

## S06-B03-SH01

121–126s · 5s usable · motion · L01B · C01 C02 C05 P01

- **Purpose:** Make refusal to risk Liora clear before the substitute attempt.
- **Frame / camera / gaze:** Private medium three-shot; C02 near door; relic in Mara healthy right hand; practical wash basin only.
- **Action / performance:** Mara blocks Liora approach, redirecting attention toward the attendant.
- **Sound / cut:** Close breath; room tone; no explanatory lore or activation sound.
- **State / acceptance:** Mara suspects but does not know Liora can succeed; no voluntary succession.
- **Fallback after two failed attempts:** Held blocking gesture and eyeline shift; omit contact choreography.

## S06-B03-SH02

126–131s · 5s usable · motion · L01B · C01 C02 C05 P01

- **Purpose:** Show failed substitute through consequence, not procedure.
- **Frame / camera / gaze:** Closer aftermath composition on same axis; injury mechanics outside frame.
- **Action / performance:** Attendant recoils; Liora moves to help his selected injured hand.
- **Sound / cut:** Restrained recoil/breath and linen; pointed absence of renewal response.
- **State / acceptance:** No mark or glow on C05; record injured anatomical hand; relic stays with Mara for exit.
- **Fallback after two failed attempts:** Aftermath still with one helping gesture; no generated injury action.

## S06-B04-SH01

131–133s · 2s usable · reuse/composite · L01B/L01A · C05 C06 P02

- **Purpose:** Confirm the substitute failed when eight arrives.
- **Frame / camera / gaze:** From recovery doorway, visible congregation argument/shove; match reviewed door geography.
- **Action / performance:** Crowd distress returns while attendant remains injured in near-frame.
- **Sound / cut:** First of eight chimes at 20:00; distress immediate; no response.
- **State / acceptance:** Open same private door; no second hall; C05 injury persists.
- **Fallback after two failed attempts:** Doorway crowd still, offscreen shove sound; omit extra angle.

## S06-B04-SH02

133–136s · 3s usable · reuse/composite · L01A · C01 C02 C05 C06 P01 P03

- **Purpose:** Restore protection through Mara while preserving the failed attempt cost.
- **Frame / camera / gaze:** Reuse public altar pose with doorway/landing at edge; bridge chamber-to-altar exit by cut.
- **Action / performance:** Mara renews late; crowd settles; Liora keeps helping attendant off-axis.
- **Sound / cut:** Renewal response on success; retain physical-pain breath.
- **State / acceptance:** One relic moves chamber to public altar; no successful L01B ritual; attendant never glows.
- **Fallback after two failed attempts:** Reuse ritual frame with composited glow and crowd expression change.

## S06-B05-SH01

136–142s · 6s usable · still/composite · L01B · C01 C02 P01

- **Purpose:** Bring Mara to physical incapacity while care persists.
- **Frame / camera / gaze:** Recovery daybed medium two-shot; closed or quiet door; relic within Mara reach.
- **Action / performance:** Liora tends Mara; hold exhausted posture, with between-day state change only.
- **Sound / cut:** Soft linen, labored breath, muted room/hall tone.
- **State / acceptance:** Later evening state; select exact late appearance; ordinary civilian care, no new home.
- **Fallback after two failed attempts:** Held care pose with changing light/state; no new motion clip.

## S07-B01-SH01

142–148s · 6s usable · motion · L01B/L01A · C01 C02 C06 P01 P02

- **Purpose:** Re-establish deadline and physically place Mara for the ending.
- **Frame / camera / gaze:** Medium wide from landing toward platform-edge seat; move left-to-right on provisional temple axis.
- **Action / performance:** Liora supports Mara the short distance into the seat; relic arrives within altar reach across cut.
- **Sound / cut:** First strike releases distress; crowd swells beyond foreground care.
- **State / acceptance:** Same late costume; record who carries P01 and altar placement; no added transport shot.
- **Fallback after two failed attempts:** Start on seated Mara with doorway behind and sound-led assisted-exit inference.

## S07-B02-SH01

148–153s · 5s usable · motion · L01A · C01 C02 P03

- **Purpose:** Make Liora choice compassionate and uncertain.
- **Frame / camera / gaze:** Medium close Liora on side landing looking down at wrist then toward altar; Mara seated at edge.
- **Action / performance:** Liora tests resolve; Mara weakly reaches to object; she commits despite uncertainty.
- **Sound / cut:** Chime tail, uneven breath; no triumphant succession music.
- **State / acceptance:** Mark unlit before attempt; no certainty of power, permission or voluntary handover.
- **Fallback after two failed attempts:** Hold unlit wrist and uncertain look with Mara objection audible as breath.

## S07-B03-SH01

153–159s · 6s usable · motion · L01A · C01 C02 P01 P03 P05

- **Purpose:** Make the risky choice succeed and transfer the emotional cost.
- **Frame / camera / gaze:** Altar-side medium wide; short landing-to-altar path in same frame; seated Mara remains visible.
- **Action / performance:** Liora makes one offering action, contact obscured; both marks light at success.
- **Sound / cut:** Restrained physical-pain breath then established renewal response.
- **State / acceptance:** Select offering/grip hands before generation; record new injury; Mara exact pre-transfer physical state.
- **Fallback after two failed attempts:** Start at altar after implied crossing; composite both marks on held action pose.

## S07-B04-SH01

159–161s · 2s usable · motion · L01A · C01 P03

- **Purpose:** Reveal emotional freedom without physical healing.
- **Frame / camera / gaze:** Close seated Mara; same light, scale and physical pose as pre-transfer reference.
- **Action / performance:** Mara gentle smile returns while exhausted posture remains unchanged.
- **Sound / cut:** Crowd calms on renewal tail; return opening melody softly.
- **State / acceptance:** Only expression changes; same wounds, fatigue, hair, costume and support.
- **Fallback after two failed attempts:** Expression-only edit of late still; no posture animation.

## S07-B04-SH02

161–163s · 2s usable · motion · L01A · C02 P01 P03

- **Purpose:** Reveal the cost has passed to Liora.
- **Frame / camera / gaze:** Matched close Liora; look back toward seated Mara on same axis; injured hand remains low but trackable.
- **Action / performance:** Liora tries to steady herself as grief becomes visible.
- **Sound / cut:** Liora unsteady breath foreground against sincere offscreen joy.
- **State / acceptance:** Same civilian costume and new offering-hand injury; sustained keeper emotion, not villainy.
- **Fallback after two failed attempts:** Held tearful frame; keep injury state in adjacent wide.

## S08-B01-SH01

163–168s · 5s usable · still/composite · L01A · C01 C02 P01 P04

- **Purpose:** Reinterpret their shared history through the cloth.
- **Frame / camera / gaze:** Close two-person handoff; relic already resting on altar in entry pose; Mara healthy right hand ready.
- **Action / performance:** Liora places the worn cloth into Mara healthy right hand.
- **Sound / cut:** Close cloth sound and Liora breath; opening melody under crowd.
- **State / acceptance:** P01 on altar before handoff; record P04 possession from S03 into Liora entry pose across cut; new injury persists.
- **Fallback after two failed attempts:** Hold completed cloth handoff with soft parallax; no relic-setting action chain.

## S08-B02-SH01

168–176s · 8s usable · motion · L01A · C01 C02 P04

- **Purpose:** Mirror earlier comfort with emotional roles reversed.
- **Frame / camera / gaze:** Medium two-shot matching S02-B03-SH02/S03-B04 pose; Mara left seated, Liora right kneeling.
- **Action / performance:** Liora folds into Mara embrace; Mara comforts sincerely but cannot share the grief.
- **Sound / cut:** Liora breath and cloth foreground; warm melody and public celebration beyond.
- **State / acceptance:** Mara remains physically unchanged and supported; Liora injury persists; P04 in Mara right hand.
- **Fallback after two failed attempts:** Held final embrace with breath and minimal parallax; protect full emotional hold.

## S08-B03-SH01

176–180s · 4s usable · still/parallax · L01A/L02 · C01 C02 C06

- **Purpose:** Let paradise continue around its new isolated keeper.
- **Frame / camera / gaze:** Opening city composition echoed, with embrace held as foreground/composite if readable; fade within slot.
- **Action / performance:** Hold sincere celebration, then fade to black by 180 seconds.
- **Sound / cut:** Opening melody returns with Liora breath memory; resolve room/city tail inside runtime.
- **State / acceptance:** No reset of injuries; no extra lore/title time; credits require re-budget before export.
- **Fallback after two failed attempts:** Reuse opening panorama and fade; no new environment or moving clip.
