# Shot prompt: <JOB-ID> (covers edited shots <S..>)

Model / mode / version: <from model card> | Duration requested: <s> | Aspect: <16:9 / 9:16> | Resolution: <test / final>
Start frame: <none / refs/... / lastframes/S03-last.png> | References attached: <files + roles> | Seed: <if supported>

## Prompt (paste into the model; keep the section labels if the model handles them well)

```
<DURATION>-second <ASPECT> single continuous shot. Audio: <none | sound effects only | native narration per LOCK-VOICE>.

<LOCK-ID-NAME block, verbatim>
<LOCK-STYLE block, verbatim>
<LOCK-WORLD block, verbatim, if used>

OPENING FRAME: <subject position in frame (left third / centre), facing direction, pose, key prop state, background>.

TIMED ACTION:
[0-<a>s] <one physical action, named contact points>.
[<a>-<b>s] <next action; cause and visible consequence>.
[<b>-<end>s] <final action; end pose to hold for the cut: describe exactly>.

CAMERA: <shot size>, <angle>, <movement and speed>, <lens mm>, <depth of field>.
LIGHTING: <key direction and quality>, <colour temperature>, <practicals>, <contrast>.
ENVIRONMENT: <2-4 concrete set elements>, <background activity level>.

AVOID: readable text, logos, watermarks, extra people, extra fingers or limbs, face changes, outfit changes, morphing objects, camera cuts, <shot-specific failure>.
```

## Continuity in / out

| | Pose | Hands / props | Screen direction | Camera axis |
|---|---|---|---|---|
| Entry (matches previous shot exit) | | | | |
| Exit (next shot must match) | | | | |

## Review (fill after generation)

| Attempt | Job id | Actual duration | Face | Anatomy | Contact | Drift | Text | Ending | Kept in-out | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | |
