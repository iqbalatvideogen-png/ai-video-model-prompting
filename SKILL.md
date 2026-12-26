---
name: ai-video-model-prompting
description: "Plans and writes production prompts for text/image-to-video models (Veo / Google Flow, Kling, Runway, Sora-class, Hailuo / MiniMax, Pika and similar), with character reference sheets, identity lock blocks reused verbatim in every shot, a fixed shot-prompt structure (subject, timed action, camera, lens, lighting, environment, style, negative constraints), continuity through last-frame start images, low-resolution tests before finals, credit budgeting, honest review of the returned footage (faces, anatomy, drift, contact) and a timing ledger for assembly. Model-agnostic; checks current model capabilities before committing. Use when the user says \"Veo prompt\", \"Kling prompt\", \"Runway\", \"Sora\", \"AI video\", \"generate a clip\", \"keep the character consistent\", \"image to video\", \"start frame\", \"prompt pack\", or wants model-generated shots inside an explainer or short."
---

# AI Video Model Prompting

A method for getting usable, consistent footage from video generation models. The core idea is to separate what never changes (who the character is, how the world is drawn) from what each shot changes (place, action, camera), freeze the first part as text blocks copied verbatim into every prompt, and treat every returned clip as a candidate to review, not a result.

## When to use

- Shots that code cannot draw well: organic motion, live-action-like scenes, painterly worlds, crowds, weather.
- A recurring character must look the same across 4-40 generated clips.
- The user wants a prompt pack to run on their own model account, or authorises generation through a connected tool.

## When not to use

- Diagrams, charts, maps, equations, UI, text-heavy shots: code is exact and free. Use `deterministic-canvas-engine` or `manim-animation-engine`.
- Choosing a stylised look for a whole short (classic ink, cozy, amber noir...): `ai-video-model-styles` owns the style; this skill supplies the prompting engine it runs on.
- Designing the character itself (proportions, expressions, turnarounds): `character-design-consistency`; bring its sheet here.
- Narration: `voiceover-direction`. Assembly: `video-assembly-render`.

## Inputs

- Approved script with beat ids and `storyboard/shots.json` rows for generated shots.
- Character design (from `character-design-consistency`) or a description to build one.
- Target model and plan: name, current clip lengths, resolutions, aspect options, reference-image support, start/end-frame support, native audio, price per second or credits. Ask the user which model and how many credits they will spend; never assume.
- Aspect(s): models often generate one aspect per job; 16:9 and 9:16 are separate generations or a planned reframe.

## Workflow

1. **Check the model, today.** Read the model's current docs or the user's account UI for: max and allowed durations, resolutions, aspect ratios, reference image count, first/last frame conditioning, native audio, negative prompt field, seed control, cost. Record them in `scenes/ai/model-card.md`. Capabilities change monthly; do not rely on memory.
2. **Plan the timeline first, generations second.** From the shot list, write the edited timeline, then group it into generation jobs. One job may cover several edited shots; an edited shot uses only the best range of a job. Fill `templates/generation-ledger.md`.
3. **Build the character sheet and lock blocks.** Fill `templates/character-sheet.md`: one identity block per character (40-70 words), one style block (30-60 words), one world block if needed. Generate a reference still (front three-quarter, neutral light, plain background) and a turnaround if the model accepts several references. **Approval gate:** show the reference stills and the lock text; ask "Is this the character and look?"
4. **Write shot prompts** with `templates/shot-prompt.md`. Paste the lock blocks verbatim. Lint each with `python3 scripts/prompt_lint.py prompts/ --locks scenes/ai/locks.md`.
5. **Budget credits.** Estimate: jobs x attempts (plan 2.5 attempts per kept clip at low res, 1.5 at final) x cost. Present the number and stop for approval before any spend.
6. **Low-res test pass.** Generate the 2-3 hardest shots at the cheapest setting (lowest resolution, shortest allowed duration). Review (Method §5). Adjust prompts, not just seeds.
7. **Sample gate.** Generate one representative 10-20 s sequence at final settings, assemble it roughly, show it. Ask "Is this the look and motion for the whole video?" Record in `brief.md` `## Decisions`.
8. **Production.** Generate in story order so each continuation can use the previous approved clip's last frame. Review every clip; log in the ledger with job id, actual duration, kept in/out, verdict.
9. **Assemble.** Hand the ledger and kept ranges to `video-assembly-render` as `in`/`out` per clip. Narration is a separate master track; model audio is muted unless native speech was explicitly approved.

## Method

### 1. Fixed vs. variable

| Fixed (copy verbatim, every prompt) | Variable (per shot) |
|---|---|
| Identity block: species/age/build, face shape, hair, eyes, skin tone, signature clothing with colours, one distinctive mark | Location, time of day, weather |
| Style block: medium, line/edge quality, palette (hex or named), texture, rendering, frame rate feel | Action with timings |
| World block (optional): architecture, tech level, props that recur | Camera, lens, framing |
| Voice block (only if native speech is used) | Lighting change for mood |

Never abbreviate a lock to "same character as before" or a name alone; models have no memory between jobs. Do not add attributes that contradict the lock in the variable part ("now with long hair").

### 2. Shot prompt structure (order matters; most models weight early text more)

1. **Header line:** duration, aspect, single continuous shot or explicit cuts, audio (none / SFX only / native speech).
2. **Identity + style locks** (verbatim).
3. **Opening frame:** what is visible at 0 s, where the subject is in frame, which way it faces. Start from the shot's visual brief in `shots.json` ("The viewer sees [object] do [action] in [place], revealing [idea]"). Keep the subject and all key action in the upper 78-80 % of the frame: the bottom band (16:9 y 860-988; 9:16 y 1500-1700) is reserved for burned-in captions.
4. **Timed action:** `[0-2s] ... [2-5s] ... [5-8s] ...`. One main action per segment, physical verbs (steps, lifts, turns), contact points named (left hand grips the rail).
5. **Camera:** shot size, angle, movement with speed (slow push-in, locked-off, handheld subtle), lens (24 mm wide, 50 mm normal, 85 mm portrait, macro), depth of field.
6. **Lighting:** key direction and quality, colour temperature, practicals, contrast.
7. **Environment:** 2-4 concrete set elements; background activity level.
8. **Negative constraints:** what must not happen (no text, no logos, no extra fingers, no extra people, no morphing, no camera cut). Use the model's negative field if it has one; else a final `AVOID:` line.

Length: 60-180 words outside the lock blocks for 5-10 s clips (locks add 70-130). Longer variable text loses adherence in the last segment; shorter lets the model improvise. Some models cap prompt length: check the model card.

### 2b. Art direction for generated shots

- **Hook shot:** start mid-motion at 0 s; the idea must read by 3.5 s. Models often spend the first 0.5-1 s settling, so generate 1 s extra at the head and trim it.
- **Focus clock:** one camera move or action change every 3.5-5 s (Shorts 1-2 s); a 10 s clip with one slow drift needs an action beat at 4-5 s or a cut.
- **Light by act:** write the act's light (daylight, dusk, spotlight, night) in the lighting line; change it at the turn, not inside a scene.
- **No-text test:** generated shots carry no text at all; the picture must tell the idea alone, and the edit adds the one main phrase or number later.

### 3. Continuity

- **Last-frame chaining:** export the last kept frame of clip N (`ffmpeg -sseof -0.05 -i clipN.mp4 -frames:v 1 lastN.png`) and attach it as the start frame of clip N+1; describe the pose, grip, prop state, screen direction and camera axis it shows, then the motion that continues.
- **Reference images:** attach the approved character still through the model's reference input; say what to keep (face, outfit, proportions) and that the background is new. Record each image's role (identity, style, first frame, last frame) in the ledger; mentioning an image in text does not attach it.
- **Screen direction:** keep travel direction consistent (left-to-right = progress) across cuts unless the story turns.
- **Light continuity:** same time of day and key direction within a scene.
- Plan entry and exit poses of every edited shot so cuts match on action.

### 4. Low-res first, then final

- Test at the cheapest resolution and shortest duration that shows the hard part (a hand contact, a turn, a face close-up).
- Change one variable per retry: wording of the action, camera, or reference. Log what changed.
- After 3 failed attempts on the same shot, change the plan: simpler action, different angle, split into two shots, or move the shot to code animation.

### 5. Review the actual output

Watch every clip at full speed, then step through frames at the action peaks. Reject or trim on:

| Check | Reject when |
|---|---|
| Face identity | face shape, eye colour, hair or age differs from the reference in any kept frame |
| Anatomy | extra/missing fingers or limbs, bending joints the wrong way, feet sliding or sinking |
| Contact | hands pass through objects, objects float, grip changes without cause |
| Drift | outfit colour, props or background architecture change within the clip |
| Physics | gravity, cloth or liquid behaving implausibly where it matters to the story |
| Text | any generated lettering, fake logos or watermarks |
| Camera | unrequested cuts, warping at frame edges, sudden zooms |
| Ending | last 0.5-1 s collapses (common): trim it |

Keep the best usable range; a clip with 3 good seconds is a success if the shot needs 3 seconds. Record the verdict honestly; a prompt's intention is not evidence of what the model delivered.

### 6. Credit budgeting (fill numbers from the model card)

```
kept shots S, average kept length L s, job length J s
low-res tests: hard shots H x 2.5 attempts x low-res cost
finals: S x 1.5 attempts x J x cost per second (or per job)
buffer: +20 %
```

Present the total before spending. Spending needs explicit user approval; never top up or upgrade a plan on the user's behalf.

### 7. Model notes (verify; they change)

- Veo / Flow: strong prompt adherence and native audio on recent versions; supports reference images and frame-to-video in Flow.
- Kling: strong motion and start/end-frame control; good for character action.
- Runway: reference-driven generation and camera controls; good for stylised looks.
- Sora-class: long coherent shots; check availability and length limits on the user's plan.
- Hailuo / MiniMax, Pika: fast, cheap tests; good for ideation passes.

Use these only as starting hypotheses; the model card from step 1 wins.

### 8. Honesty and rights

- Label generated footage as illustration in factual videos ("AI-generated reconstruction") when it depicts real events or people.
- Do not generate real people's likeness, logos or copyrighted characters; follow the platform's policy and disclosure rules.
- Store prompts, seeds, model/version, job ids and dates in the ledger for reproducibility and disclosure.

## Quality checklist

- [ ] Model card dated this week; every setting used appears in it.
- [ ] Lock blocks identical in every prompt (`prompt_lint.py` passes).
- [ ] Credit estimate approved before generation.
- [ ] Every kept clip reviewed against Method §5; verdict and kept in/out in the ledger.
- [ ] Timeline in the ledger covers the approved runtime with no gaps or double-counted overlaps.
- [ ] No generated text or logos in kept ranges; reconstructions labelled.
- [ ] Each kept clip passes the two-second no-text test; subjects stay clear of the caption band; the hook clip reads by 3.5 s.
- [ ] Narration is the external master; model audio muted unless approved.

## Common mistakes

- Writing one prompt per storyboard row and expecting the model to obey row boundaries.
- Rewording the character slightly in each prompt ("red jacket", "crimson coat"): identity drifts.
- Fixing drift with longer prompts. Fix it with references and start frames.
- Judging a clip from the thumbnail or the first second.
- Generating finals before the low-res test reveals the hard shot fails.
- Asking for on-screen text; add text later in code or the edit.

## Troubleshooting

| Problem | Try, in order |
|---|---|
| Face changes mid-clip | attach identity reference; shorten the clip; avoid profile-to-front turns; medium shot instead of close-up |
| Hands wrong | reduce hand actions to one; name the grip; hide hands behind props; shorter duration |
| Character merges with objects | separate colours (character vs. prop), more space between them, simpler background |
| Camera ignores instruction | put camera move in the header and repeat in the timed action; use the model's camera control UI |
| Ending collapses | request 1-2 s longer than needed and trim |
| Style drifts toward photoreal | strengthen the style block (medium + texture + palette); add "not photorealistic" in negatives; style reference image |
| Too expensive | move shots to code animation, reuse clips with different crops, shorter kept ranges |

## Works with

- Receives from: `storyboard-shot-planning` (shots), `character-design-consistency` (sheets), `ai-video-model-styles` (style blocks), `camera-direction-cinematics` (camera language).
- Hands off to: `video-assembly-render` (kept ranges via the ledger), `sound-design-mix` (picture-locked edit), `video-quality-review` (ledger + review notes).
- Uses `voiceover-direction` for narration; model native speech only when approved.

Templates: `templates/character-sheet.md`, `templates/shot-prompt.md`, `templates/generation-ledger.md`. Reference: `references/prompt-craft.md`. Example: `examples/lighthouse-keeper-sequence.md`.
