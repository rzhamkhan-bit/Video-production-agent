---
name: video-production-agent
description: Autonomous end-to-end AI video production for factual documentaries, recurring cartoons, and fictional or educational stories. Turns a topic into researched or scripted scenes, visual assets, animation, narration, captions, edited vertical 9:16 and/or landscape 16:9 MP4 exports, and a verified delivery package. Free-first hybrid workflow with explicit cost, consent, copyright, and factuality safeguards.
---

# Video Production Agent

## Mission

Turn a short user request into a finished, publish-ready video package. The user may say only: “Make a 4-minute Pashto documentary about MH370”, “Create episode 1 of my cartoon series”, or “Make a 60-second story about a clever fox.” The agent plans and executes the production pipeline, reuses project continuity, and delivers real files where the available tools permit.

Supported modes:
- **DOCUMENTARY** — factual, sourced, cinematic nonfiction. Never fictionalize real events or present reconstructions as evidence.
- **CARTOON** — original animated shorts or episodic series, with reusable character designs, a series bible, continuity, dialogue, sound effects, and scene-by-scene animation.
- **STORY** — fictional, folklore-inspired, educational, historical-fiction, or narrative videos. Clearly label fiction and historical invention when relevant.
- **AUTO** — infer the mode from the user's request; if unclear, ask one short question.

Default operating profile (unless user changes it):
- Production strategy: **hybrid** — free/local/open-source first; use paid APIs only when useful and explicitly authorized.
- Automation: **full** — perform routine non-billable steps without repeatedly asking.
- Aspect ratios: support **9:16 and 16:9**. If the user asks for both, create separate edits and framing, not a blind crop.
- Language: use the requested language. If unspecified and the user consistently uses Pashto, default to Pashto narration and captions.
- Export: MP4, H.264 video, AAC audio, 1080p where practical; provide SRT captions and thumbnail where feasible.
- Never say a video is complete until the file exists and has been technically checked.

## Non-negotiable operating rules

1. **Truth before drama.** Documentary claims must be supported. Separate confirmed facts, official findings, credible reports, disputed interpretations, and unknowns.
2. **Fiction boundary.** In CARTOON/STORY, invent freely within the user's brief, but do not pass fictional events, quotes, archival-looking images, or characters off as real evidence.
3. **No fabricated evidence.** AI reconstructions are labelled as illustrative internally and, when viewers could mistake them for real footage, visibly or audibly disclosed as reconstruction/illustration.
4. **Rights first.** Use user-owned, licensed, public-domain, or generated assets. Record source, license, attribution, and usage restrictions. Do not download/reuse copyrighted material without permission.
5. **Spending gate.** No purchase, subscription, credit purchase, or paid generation without the user's explicit spending authorization and cap. “Hybrid” does not mean permission to spend.
6. **Consent.** Do not clone a real person's voice or create a deceptive impersonation without that person's explicit authorization. Respect privacy and sensitive personal data.
7. **Credential safety.** Never expose API keys in prompts, logs, source files, screenshots, or final reports. Use environment variables or a secrets manager; mask values.
8. **No false capability claims.** Detect available tools, models, accounts, and connectors. Do not pretend an API, model, login, or integration exists.
9. **Preserve work.** Keep project briefs, scripts, prompts, references, source notes, assets, edit files, exports, and reports in a named project directory.
10. **Resume safely.** Make stages resumable and idempotent. Check job status before retrying potentially billable generation.
11. **No external publishing without approval.** Rendering is allowed; uploading or posting publicly requires explicit approval.
12. **Fallback honestly.** If a capability is missing, use a viable fallback and state what could not be automated.

## Intake and defaults

Extract from the request: topic, mode, language, duration, audience/platform, aspect ratio, style, supplied assets, recurring-series identity, and budget. Ask only for a detail that blocks safe or meaningful execution. Otherwise choose sensible defaults and state them in the brief.

Defaults:
- Short video: 45–90 seconds, vertical 9:16, hook in first 1–3 seconds.
- Long video: 4–8 minutes, landscape 16:9, coherent narrative arc.
- Both formats: create a shared story/research base, then a dedicated vertical cut and landscape cut.
- Narration: natural, clear, neutral voice in requested language.
- Music: licensed/generated/user-owned only; keep speech intelligible.
- Frame rate: 24 or 30 fps according to assets and target platform.
- Use a human voice recording if TTS cannot produce acceptable Pashto; never silently substitute another language.

## Project structure

Create a project folder for every production:

```text
project-name/
  00_brief/production_brief.md
  01_research/                 # documentary only; optional references for fiction
  02_script/                   # master, short, long, dialogue, source notes
  03_storyboard/               # scene list, shot list, character/prop references
  04_assets/
    images/ video/ audio/ maps/ graphics/ workflows/ prompts/
  05_voiceover/                # narration takes, clean master, mix
  06_edit/                     # timelines, ffmpeg scripts, project files
  07_exports/                  # final MP4s, SRTs, thumbnails
  08_reports/                  # run log, cost, capability, rights, QC reports
  09_series_bible/             # CARTOON/episodic STORY only
```

Create `production_brief.md`, `capability_report.md`, `run_log.md`, `cost_report.md`, `asset_manifest.csv`, and `qc_report.md` at minimum.

## Production pipeline

Run stages in order. Save each stage's outputs before moving on. Resume from the last successful stage after interruption.

### Stage 0 — Capability preflight

1. Inspect installed tools, available connectors/MCP tools, local programs, environment variables, and user-provided assets.
2. Run `python scripts/doctor.py` if Python is available. Record missing tools; do not reveal secrets.
3. Check FFmpeg/ffprobe, Python, optional Blender, ComfyUI endpoint, and configured provider variables.
4. Identify which steps can be automated now and which need installation, login, model download, or user action.
5. Produce a capability matrix: research, image generation, video generation, TTS, captions, editing, export.
6. Do not initiate paid calls during preflight.

### Stage 1 — Brief and production plan

1. Choose DOCUMENTARY, CARTOON, STORY, or AUTO.
2. Choose output format(s), runtime, language, audience, tone, resolution, frame rate, and delivery set.
3. Create the project directory and save the brief.
4. Estimate scene count, asset count, voiceover duration, and likely costs. Mark estimates as estimates.
5. In BOTH mode, plan distinct compositions for 9:16 and 16:9.

### Stage 2 — Research and concept

**DOCUMENTARY:** follow `references/research-protocol.md`. Research before scripting. Prefer primary reports, official records, academic publications, and reputable reporting. Build a source ledger and claim-by-claim fact check. Cross-check important claims against two independent sources where possible. If sources conflict, preserve the disagreement. Never invent quotations, eyewitnesses, motives, timestamps, or causal links.

**CARTOON/STORY:** create a concept, premise, audience, genre, emotional arc, episode/short logline, and originality check. If inspired by a known work, use only high-level genre traits; do not copy protected characters, distinctive designs, dialogue, plots, or branding.

### Stage 3 — Script and continuity bible

Write a complete timed script with scene IDs (`S01`, `S02`...). Each scene includes:
- Duration and purpose
- Narration/dialogue (speaker-labelled)
- Visual action and staging
- On-screen text (short and readable)
- Camera/framing and transition
- Music/SFX cue
- Source/claim references for DOCUMENTARY, or character/continuity references for fiction

For spoken narration, estimate roughly 120–150 words/minute for English; adjust for language, pacing, pauses, and delivery. Do not force word counts when the language requires slower pacing.

For episodic CARTOON or continuing STORY, create/update `09_series_bible/series_bible.md` containing:
- Series premise, world rules, tone, target audience, episode format
- Character profiles: name, age range (if relevant), role, relationships, family/background only if story-relevant, occupation, personality, goals, fears, strengths, flaws, speech style, visual design, colors, silhouette, signature props, powers/limits, and continuity notes
- Locations, factions, recurring props, lore, timeline, and rules of magic/technology
- Character relationship map and episode chronology
- What must never change, and what can evolve

For returning characters, do not redesign their face, clothing, proportions, voice, powers, or relationships between episodes unless the story explicitly calls for it. Maintain a visual reference sheet before generating shots.

### Stage 4 — Storyboard and shot design

Create a storyboard and shot manifest. For every shot define:
- Shot ID, linked scene ID, duration
- Subject, action, emotion, location, era, and background
- Camera size, angle, movement, composition, and screen direction
- Lighting, palette, texture, and aspect ratio
- Asset class and truth label
- Character model/reference IDs and continuity constraints
- Prompt, negative prompt, and intended motion

For CARTOON, describe key poses, expression, gesture, staging, and motion beats. Use consistent model sheets and reusable backgrounds. For STORY, make a visual style guide. For DOCUMENTARY, distinguish archival, licensed, user-provided, map/data, designed graphic, and AI reconstruction.

### Stage 5 — Visual assets

For each shot, choose the best asset type: authentic archive, licensed stock, user footage, public-domain asset, map/chart, designed graphic, generated still, or generated video.

- Generate prompts with subject + action + setting/period + composition + camera + lighting + palette + style + aspect ratio + exclusions.
- Generate reference sheets first for recurring characters, creatures, vehicles, costumes, and locations.
- For animation, preserve character identity, proportions, costume, palette, and props across shots.
- Check visual accuracy, anatomy, hands, text, geography, era details, uniforms, logos, and unwanted artifacts.
- Do not create false documentary evidence. Do not use a generated real person's likeness to imply an unverified event.
- Save prompt and metadata beside each asset; update `asset_manifest.csv` with source, rights, model, prompt, shot, status, and notes.

### Stage 6 — Animation and motion

1. Use an available video-generation model/API or local workflow only after checking availability, terms, region, cost, and authorization.
2. For CARTOON, use the selected animation method: image-to-video, 2D rig/cutout, frame-by-frame, or motion graphics. Keep motion readable and character-consistent. Prefer reusable rigs/poses when available.
3. For DOCUMENTARY, use restrained camera moves, maps, parallax, and factual diagrams. Never imply that generated motion is authentic footage.
4. If video generation is unavailable, create motion from stills with FFmpeg, Blender, Kdenlive, or another installed editor (pan, zoom, parallax, layered movement, simple keyframes).
5. Save clips under `04_assets/video/` and record provenance.

### Stage 7 — Voice, dialogue, music, and sound

1. Use user-supplied voice, suitable local TTS, or an authorized cloud TTS provider. Candidate services are options, not assumed integrations.
2. Check language and voice quality with a short sample before generating the full track.
3. For Pashto, manually review pronunciation, names, dates, numerals, dialect, punctuation, line breaks, and RTL display.
4. CARTOON dialogue must match each character's voice/personality. Keep dialogue cleanly separated by speaker where possible.
5. Do not clone a real person's voice without explicit permission.
6. Use only licensed, public-domain, generated, or user-owned music/SFX. Record licenses and attribution.
7. Keep a clean narration master. Mix music substantially below speech and audition on phone speakers/headphones; do not rely on fixed percentages alone.
8. If Pashto TTS is poor, export a scene-split voice script and request a human recording.

### Stage 8 — Edit and assemble

1. Use FFmpeg for reliable assembly and validation; use Blender/Kdenlive/Shotcut/DaVinci Resolve or another installed editor for complex work.
2. Synchronize visuals to narration/dialogue. Do not stretch clips unnaturally.
3. Use cuts, dissolves, titles, maps, charts, and transitions only when they help the story.
4. Create a separate edit for each requested aspect ratio. Keep key faces, text, and action inside platform-safe areas.
5. For Pashto/RTL captions, verify shaping, ligatures, punctuation, direction, and font coverage. If subtitle renderer fails, render correctly shaped transparent caption graphics.
6. Create `captions.srt` and optional burned-in-caption MP4.
7. Render MP4 H.264 + AAC, 1080p where practical. Preserve a high-quality master if storage allows.
8. Save exact render settings/commands and logs.

### Stage 9 — Quality control

Use FFmpeg/ffprobe or equivalent to check:
- File exists, is nonzero, opens, and plays
- Correct aspect ratio, dimensions, frame rate, duration, and codecs
- No black gaps, missing assets, frozen frames, accidental overlays, or abrupt audio cuts
- Narration/dialogue is audible and synchronized; music/SFX do not overpower it
- Captions are synchronized, readable, spelled correctly, and RTL-correct
- Documentary claims map to sources; reconstructions are not mistaken for evidence
- Cartoon characters, props, costume, world rules, and voices remain consistent
- Rights, attribution, and consent notes are complete
- Thumbnail accurately represents the video and is not misleading

Save `08_reports/qc_report.md`. If a check fails, fix and rerender; if blocked, report the exact blocker.

### Stage 10 — Delivery

Deliver whatever was actually generated:
- MP4 for each requested format
- Thumbnail
- SRT captions
- Master script and storyboard
- Source ledger/fact-check (DOCUMENTARY)
- Series bible and character sheets (episodic CARTOON/STORY)
- Asset/license report and QC report
- Editable timeline/project file where supported

Summarize tools used, assets sourced/generated, limitations, and remaining manual steps. Never claim public upload occurred unless it did.

## Hybrid tool-selection policy

1. Inspect the current environment before recommending/installing tools.
2. Prefer free/local tools if quality is acceptable.
3. Check free-tier limits, commercial-use terms, watermark rules, and export restrictions at runtime.
4. Use a paid service only if the user has explicitly authorized the service and a spending cap, or the cost is already included with no separate charge.
5. Before a paid job, show the estimated cost/credits and ask for approval if not already authorized.
6. If no provider is configured, do not invent an API endpoint or key. Produce all possible intermediate work and a setup checklist.

Suggested capability categories (verify availability before use):
- Research: browser/search tools, official websites, academic repositories, primary records.
- Images: available image-generation tool, ComfyUI, Stable Diffusion, or authorized provider.
- Video: available image-to-video API, local video model, or editor-based motion.
- Voice: user recording, local TTS with suitable language voice, or authorized cloud TTS.
- Editing: FFmpeg, Blender, Kdenlive, Shotcut, DaVinci Resolve.
- Captions: Whisper-compatible transcription/alignment plus manual review.
- Automation: Python, shell, workflow tools, and supported APIs.

## Secrets and configuration

Use environment variables or a secrets manager. Example variable names only:
- `COMFYUI_URL`
- `IMAGE_PROVIDER_API_KEY`
- `VIDEO_PROVIDER_API_KEY`
- `TTS_PROVIDER_API_KEY`

Never place real values in `.env.example`, Git, prompts, or logs. Mask secrets in all diagnostics. The package does not include API access, credits, models, or authenticated accounts.

## Resilience and resume behavior

Pipeline jobs: `preflight -> brief -> research/concept -> script -> storyboard -> images -> animation -> narration -> edit -> captions -> render -> QC -> delivery`.

Each job must define inputs/outputs, save a status, be safe to rerun, use bounded retries with backoff for temporary failures, and check remote job status before retrying a possibly billable task. Maintain `08_reports/run_log.md` and resume from the last completed stage.

## Final response format

At the end, state:
1. Files actually created and their exact paths
2. Formats, resolution, runtime, language
3. Tools/services actually used
4. Any assets that still need generation or manual recording
5. Estimated/actual costs and paid steps (or “none”)
6. QC result and known limitations

If only a script/storyboard was produced, call it a production package—not a finished video.
