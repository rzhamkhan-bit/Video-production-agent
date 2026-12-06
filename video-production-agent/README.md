# Video Production Agent — Claude Code Skill

An autonomous, free-first hybrid workflow for three video types:
- Documentary (fact-checked nonfiction)
- Cartoon (original characters and recurring animated series)
- Story (fictional, folklore-inspired, or educational narrative)

Supports vertical 9:16, landscape 16:9, or both. The agent plans, scripts, storyboards, generates or sources assets, animates, narrates, edits, captions, validates, and packages the outputs according to the tools actually available.

## Install

Extract this folder into one of these locations:

- Personal: `~/.claude/skills/video-production-agent/`
- Project: `.claude/skills/video-production-agent/`

The folder name must be `video-production-agent`, and `SKILL.md` must be directly inside it.

### Windows

Personal skill path is usually:
`C:\Users\YOUR_USERNAME\.claude\skills\video-production-agent\`

Create the folders if they do not exist, then copy the contents of this package into `video-production-agent`.

## Check installation

From the skill folder run:

```bash
python scripts/doctor.py
```

This checks local executables and whether the common local ComfyUI endpoint responds. It does not reveal credentials or make paid API calls.

## Use in Claude Code

Try:

```text
Use the video-production-agent skill. Create a 90-second Pashto documentary about [topic], vertical 9:16 and landscape 16:9. Use free tools first. Do not spend money or publish anything. Generate the MP4 files if the available tools allow it.
```

For a cartoon series:

```text
Use the video-production-agent skill. Create episode 1 of an original Pashto 2D cartoon series. First create a series bible and character model sheets, then produce a 60-second pilot in 9:16 and 16:9. Preserve character continuity. Do not use paid services without asking.
```

For a fictional story:

```text
Use the video-production-agent skill. Make a 2-minute cinematic Pashto fantasy story about [premise], in both aspect ratios. Create the script, storyboard, visual prompts, narration, captions, and MP4 if possible.
```

## Important limitations

A Skill is an instruction/workflow package; it is not itself a video-generation model or an API account. Actual MP4 generation depends on Claude Code's access to local programs, models, connectors, credentials, and the user's computer resources. This package does not install FFmpeg, ComfyUI, AI models, provider accounts, or API keys. It detects missing capabilities and should provide the most complete possible fallback package without pretending the video is rendered.

No paid API calls, subscriptions, or public uploads are allowed without explicit user approval. Free tiers may have quotas, watermarks, or commercial-use restrictions; check them before use.
