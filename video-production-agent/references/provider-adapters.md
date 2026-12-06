# Provider adapter contract

Do not assume a specific provider is installed. Discover available tools and use their documented schemas only.

## Image adapter
Inputs: prompt, negative_prompt, aspect_ratio, reference_images, output_path. Output: generated image path/URL plus model, seed, and usage metadata where available.

## Video adapter
Inputs: source_image/video, motion_prompt, duration, aspect_ratio, reference constraints. Output: clip path/URL and job ID. Check job status before retrying; avoid duplicate billable submissions.

## TTS adapter
Inputs: text, language, voice_id, pace, output_path. Output: audio path/URL and provider metadata. Test a short sample first; manually review Pashto.

## Renderer adapter
Use FFmpeg or another installed renderer. Normalize inputs, create independent 9:16 and 16:9 timelines, mix audio, render H.264/AAC, and validate with ffprobe.

## Provider selection
Prefer tested local/free capability. Verify current pricing, region availability, terms, watermark, commercial rights, and quotas. Ask before any charge unless the user has already authorized a specific cap.
