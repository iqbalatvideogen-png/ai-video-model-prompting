# Worked example: a three-job generated sequence with one locked character

## Request

> "My short story video needs about 20 seconds of an old lighthouse keeper climbing the stairs during a storm and lighting the lamp. Painterly look, not photoreal. I have Kling and Veo credits. Can you write the prompts so he looks the same in every clip?"

## 1. Questions asked once (batched)

Which model for finals and how many credits may this sequence use? Landscape, vertical or both? Narration recorded separately (yes, so model audio = SFX only)?
Answers (hypothetical): Veo for finals, Kling for tests; 16:9 only; up to 40 credits.

## 2. Timeline first, then jobs

| Final timeline | Edited shot | Action / purpose | Job | Requested | Kept |
|---|---|---|---|---|---|
| 0.0-4.0 | S01 | wide: keeper enters stair tower, lantern in right hand | J01 | 8 s | 0.5-4.5 |
| 4.0-7.5 | S02 | climb, low angle, rain on window | J01 | (same job) | 4.5-8.0 |
| 7.5-13.5 | S03 | reaches lamp room, sets lantern down | J02 (start frame: J01 last kept frame) | 8 s | 0.0-6.0 |
| 13.5-20.0 | S04 | strikes match, lamp ignites, beam sweeps | J03 (start frame: J02 last kept frame) | 8 s | 0.5-7.0 |

## 3. Lock blocks (`scenes/ai/locks.md`)

```
LOCK-ID-KEEPER:
Elderly man around seventy, stocky and slightly stooped, medium height. Broad weathered face, deep-set pale grey eyes, thick white eyebrows, short white beard, ruddy fair skin. Short white hair under a navy knit cap. Wears a heavy mustard-yellow oilskin coat over a cream wool sweater, dark brown trousers, black rubber boots. Distinctive mark: brass whistle on a cord around his neck. Same face, hair, outfit and proportions in every frame.

LOCK-STYLE:
Hand-painted 2D animation with visible gouache brush texture and soft edges. Palette: storm teal, slate blue, warm amber lamplight, mustard yellow, cream. Gentle paper grain. Lamplight is the only warm source. Smooth 24 fps feel. Not photorealistic, not 3D render.
```

## 4. Prompt for J02 (lints clean)

```
8-second 16:9 single continuous shot. Audio: sound effects only.

LOCK-ID-KEEPER:
Elderly man around seventy, stocky and slightly stooped, medium height. Broad weathered face, deep-set pale grey eyes, thick white eyebrows, short white beard, ruddy fair skin. Short white hair under a navy knit cap. Wears a heavy mustard-yellow oilskin coat over a cream wool sweater, dark brown trousers, black rubber boots. Distinctive mark: brass whistle on a cord around his neck. Same face, hair, outfit and proportions in every frame.

LOCK-STYLE:
Hand-painted 2D animation with visible gouache brush texture and soft edges. Palette: storm teal, slate blue, warm amber lamplight, mustard yellow, cream. Gentle paper grain. Lamplight is the only warm source. Smooth 24 fps feel. Not photorealistic, not 3D render.

OPENING FRAME: matches the attached start frame. The keeper is on the top steps at frame left, facing right, lantern in his right hand at hip height.

TIMED ACTION:
[0-3s] He climbs the last three steps, left hand sliding along the iron rail.
[3-6s] He enters the round lamp room and lowers the lantern onto a wooden bench with his right hand.
[6-8s] He straightens, breathes out, and looks up at the large unlit lamp. Hold this pose.

CAMERA: medium-wide, eye level, slow dolly following him left to right, 35 mm lens, deep focus.
LIGHTING: cold blue storm light through rain-streaked windows, warm lantern glow on his face, high contrast.
ENVIRONMENT: curved brick wall, iron spiral rail, brass lamp housing at frame right, rain lashing the glass.

AVOID: readable text, logos, watermarks, extra people, extra fingers or limbs, face changes, outfit changes, morphing objects, camera cuts, lantern changing hands.
```

## 5. Budget shown before any spend

Hard shot for testing: J03 (match strike = hand contact + fire). Low-res tests: 1 hard shot x 2.5 attempts on the test model. Finals: 3 jobs x 1.5 attempts. Credits per job are read from the user's model card at the time; total + 20 % buffer presented for approval.

## 6. Review notes after the low-res test (hypothetical)

| Attempt | Finding | Change |
|---|---|---|
| J03-1 | match appears in left hand, then right | name the hand in every segment; one hand action per segment |
| J03-2 | last 1 s: beam turns into text-like streaks | trim to 0.5-7.0; add "no streaks of text" to AVOID |
| J03-3 | usable 0.5-7.0 | keep |

## 7. Hand-off

Kept ranges go to `video-assembly-render` as `in`/`out`; the narration master and storm ambience come from `voiceover-direction` and `sound-design-mix`. The ledger lists model, version, job ids and dates for the disclosure line.
