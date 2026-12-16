# Prompt craft reference

## Vocabulary that models follow reliably

| Category | Prefer | Avoid |
|---|---|---|
| Shot size | extreme wide, wide, medium-wide, medium, medium close-up, close-up, insert | "cinematic shot" alone |
| Angle | eye level, low angle, high angle, top-down, over-the-shoulder | "dynamic angle" |
| Movement | locked-off, slow push-in, slow pull-out, dolly left/right, crane up, handheld subtle, orbit 30 degrees | "epic camera", several moves in 4 s |
| Lens | 24 mm wide, 35 mm, 50 mm, 85 mm, macro; shallow / deep depth of field | "8K", "ultra HD" (no effect on composition) |
| Light | soft key from window left, hard noon sun, rim light, practical lamp, overcast, golden hour, 3200 K / 5600 K | "beautiful lighting" |
| Action | steps, lifts, turns head, grips, places, pushes; one verb per segment | "does something interesting" |
| Pace | slowly, in one smooth motion, pauses for one second | "fast-paced" for character acting |

## Segment budgets

| Clip length | Segments | Main actions |
|---|---|---|
| 4-5 s | 2 | 1-2 |
| 6-8 s | 3 | 2-3 |
| 10-15 s | 3-4 | 3-4, with a hold at the end |

Each segment should be at least 1.5 s; actions shorter than that tend to be skipped or merged.

## Identity block writing rules

- Order from large to small: age and build, face, hair, clothing with colours, one distinctive mark.
- Use plain colour names a model knows (mustard yellow, navy, cream) or hex if the model honours it; never synonyms across prompts.
- One distinctive mark helps the model and the reviewer (a whistle, a scar, a red scarf).
- End with a consistency sentence: "Same face, hair, outfit and proportions in every frame."
- Stylised characters: describe construction (round head 1/4 of body height, dot eyes, no mouth) not just "cute".

## Start-frame and end-frame use

| Goal | Input |
|---|---|
| Continue an action across clips | last kept frame of the previous clip as start frame |
| Hit an exact final composition (e.g. a title plate area) | end frame (if supported) + start frame |
| New scene, same character | identity reference image, no start frame; describe the new opening frame |
| Fix a drifting outfit | regenerate the reference still first, then re-run from it |

Extract frames:

```
ffmpeg -sseof -0.05 -i J01.mp4 -frames:v 1 lastframes/J01-last.png      # last frame
ffmpeg -ss 4.5 -i J01.mp4 -frames:v 1 lastframes/J01-at4.5.png          # a kept out-point
```

Use the frame at the kept out-point, not the file's literal last frame, when the clip is trimmed.

## Review procedure (per clip, 3-5 minutes)

1. Watch once at full speed with sound off: is the story action readable?
2. Step through frames at action peaks (contact, turns) at 4-8 fps.
3. Compare a face frame with the reference side by side.
4. Mark the usable range; note failures in the ledger with timestamps.
5. Decide: keep, trim, retry (one variable changed), or re-plan the shot.

## Aspect strategies

- Generate natively in each aspect when the model supports both and the budget allows (best framing).
- Otherwise generate 16:9 with the subject centred and enough headroom, then crop 9:16 in `video-assembly-render` (`fit: crop`); state "subject centred, generous space above and below" in the prompt.
- Never rely on outpainting for faces at the frame edge.

## Sound

- External narration is the default (house voice policy); request "sound effects only" or no audio from the model.
- If native speech is approved, freeze a voice lock block and paste it verbatim like the identity lock; never let a scene change recast the voice.
