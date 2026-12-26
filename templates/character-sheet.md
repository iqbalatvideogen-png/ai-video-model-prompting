# Character sheet: <NAME>

Project: <project> | Version: v1 | Approved: <date / pending> | Used in shots: <S01, S04...>

## Reference images (attach through the model's reference input; record role)

| File | View | Role (identity / style / first frame) | Notes |
|---|---|---|---|
| refs/<name>-front34.png | front three-quarter, neutral light, plain #808080 background | identity | master reference |
| refs/<name>-side.png | profile | identity (secondary) | |
| refs/<name>-full.png | full body, arms relaxed | identity + outfit | |

## Identity lock (copy verbatim into every prompt; 40-70 words)

```
LOCK-ID-<NAME>:
<age range> <gender/species>, <build and height relative to surroundings>. <Face shape>, <eye colour and shape>, <eyebrows>, <nose>, <skin tone>. <Hair: colour, length, style>. Wears <garment 1 with colour>, <garment 2 with colour>, <shoes>. Distinctive mark: <one unmistakable detail>. Same face, hair, outfit and proportions in every frame.
```

## Style lock (verbatim; 30-60 words)

```
LOCK-STYLE:
<medium, e.g. hand-painted 2D animation / soft 3D clay / cinematic live-action look>. <Line or edge quality>. Palette: <3-5 colours with names or hex>. <Texture/grain>. <Lighting signature>. <Frame-rate feel, e.g. smooth 24 fps>. Not <the look to avoid>.
```

## World lock (optional; verbatim)

```
LOCK-WORLD:
<era, architecture, materials, recurring props with colours, signage policy (no readable text)>.
```

## Voice lock (only if the model's native speech is approved)

```
LOCK-VOICE:
One <off-screen narrator / on-screen speaker>, <age>, <accent>, <timbre and pitch>, <pace>, <recording character: close and dry>. Same voice throughout.
```

## Expression and pose notes

| Need | Description that worked | Avoid |
|---|---|---|
| neutral | | |
| surprise | | |
| walking | | |

## Do-not list

- No change of outfit colours, hairstyle or age.
- No readable text, logos or watermarks.
- <character-specific failure seen in tests>
