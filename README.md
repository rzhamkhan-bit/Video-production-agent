# Video-production-agent

Turns a voiceover into a finished vertical cartoon short (1080x1920, 30 fps) with a synthesized music bed and sound effects mixed at half the voice level.

Example output: **The War Over One Dead Pig** (the 1859 Pig War), 84 s.

## Pipeline

1. **Idea and script** - see `scripts/pig-war.md` (pause markers included for ElevenLabs).
2. **Voiceover** - record or generate it, export without music.
3. **Timing** - `timing/starts.json` holds the start time (seconds) of each script phrase in the voiceover.
4. **Picture** - `src/scenes.py` draws every frame as a pure function of time. `src/chars.py` has the cartoon characters and props, `src/lib.py` the drawing helpers, `src/render.py` pipes frames to ffmpeg.
5. **Sound** - `src/audio.py` synthesizes music and effects and mixes them at 50 percent of the voice level.
6. **Finish** - normalize to about -14 LUFS, limit peaks to -1 dBFS, mux with the video.

## Requirements

- Python 3 with numpy, scipy, opencv-python and Pillow
- ffmpeg

## Run

```bash
cd src
python3 render.py 0 2526 video.mp4      # silent video, frames 0..2525
python3 audio.py                        # writes mix.wav (edit the voice path at the top first)
# loudness: measure with ebur128, apply one linear gain, add alimiter, then mux:
ffmpeg -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac out.mp4
```

The scripts expect `starts.json` next to them (copy it from `timing/`). The font is ArchivoBlack if installed, otherwise Poppins Bold.

## Notes

- Timings in `starts.json` were set by hand from the pause structure of the recording. For a new voiceover, redo them (speech recognition or listening) before rendering.
- `video-production-agent.zip` was uploaded earlier and is left untouched.
- Stories, characters and shots must be original. No real living people, no brand logos.
