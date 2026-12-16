# AI Video Model Prompting

> Character-locked prompts for Veo/Flow, Kling, Runway, Sora-class models; reference sheets, continuity, low-res test then final.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Engines (technical)). Version 1.2.0.

Plans and writes production prompts for text/image-to-video models (Veo / Google Flow, Kling, Runway, Sora-class, Hailuo / MiniMax, Pika and similar), with character reference sheets, identity lock blocks reused verbatim in every shot, a fixed shot-prompt structure (subject, timed action, camera, lens, lighting, environment, style, negative constraints), continuity through last-frame start images, low-resolution tests before finals, credit budgeting, honest review of the returned footage (faces, anatomy, drift, contact) and a timing ledger for assembly. Model-agnostic; checks current model capabilities before committing. Use when the user says "Veo prompt", "Kling prompt", "Runway", "Sora", "AI video", "generate a clip", "keep the character consistent", "image to video", "start frame", "prompt pack", or wants model-generated shots inside an explainer or short.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/ai-video-model-prompting.git ~/.claude/skills/ai-video-model-prompting
```

Project-only install: clone into `<your-project>/.claude/skills/ai-video-model-prompting` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `ai-video-model-prompting` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the ai-video-model-prompting skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  lighthouse-keeper-sequence.md
references/
  prompt-craft.md
scripts/
  prompt_lint.py
templates/
  character-sheet.md
  generation-ledger.md
  shot-prompt.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of DoorlessAI stickman Model Engine. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
