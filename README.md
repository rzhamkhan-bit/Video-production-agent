# Video-production-agent

Two things live in this repo.

## 1. `video-production-agent.zip` - Claude Code skill

An autonomous, free-first workflow for documentaries, cartoons and stories (vertical 9:16 and landscape 16:9). It plans, scripts, storyboards, generates or sources assets, narrates, edits, captions and checks the result, with rules for factuality, rights, spending approval and no public upload without consent.

Contents of the zip:

- `SKILL.md` - the main skill instructions
- `README.md` - install and usage prompts
- `references/` - research, visual, audio/localization, cartoon continuity and provider notes
- `templates/` - brief, scene script, shot manifest, series bible, QC, cost and capability reports
- `scripts/doctor.py` - checks which tools are installed (ffmpeg, ffprobe, python, blender, ComfyUI) without showing credentials
- `.env.example` - optional integration settings, with blank values

**Install:** unzip it so the folder is `~/.claude/skills/video-production-agent/` with `SKILL.md` directly inside, then run `python scripts/doctor.py` from that folder. Keep real keys in environment variables, never in the repo.

## 2. `src/` - 2D cartoon-short renderer (Pig War example)

Turns a voiceover into a finished vertical cartoon short (1080x1920, 30 fps) with a synthesized music bed and sound effects mixed at half the voice level. Example output: **The War Over One Dead Pig**, 84 s.

- `scripts/pig-war.md` - the script, with ElevenLabs pause tags
- `timing/starts.json` - start time (seconds) of each script phrase in the voiceover
- `src/scenes.py`, `src/chars.py`, `src/lib.py` - frames drawn as a function of time
- `src/render.py` - pipes frames to ffmpeg
- `src/audio.py` - synthesizes music and effects and mixes them

### Requirements

Python 3 with numpy, scipy, opencv-python and Pillow (`pip install -r requirements.txt`), plus ffmpeg.

### Run

```bash
cd src
cp ../timing/starts.json .
python3 render.py 0 2526 video.mp4      # silent video, frames 0..2525
python3 audio.py                        # set VOICE at the top first; writes mix.wav
ffmpeg -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac out.mp4
```

For a final master, measure loudness with ffmpeg ebur128, apply one linear gain to about -14 LUFS and add an `alimiter` at -1 dBFS before muxing.

### Notes

- The timings in `starts.json` were set by hand from the pause structure of the recording. For a new voiceover, redo them first.
- Stories, characters and shots must be original. No real living people and no brand logos.
