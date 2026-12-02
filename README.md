# One-Minute Video Localization

[简体中文](README.zh-CN.md)

Turn a Chinese clip up to 60 seconds long into an English MP4 with the same shots and runtime. The agent fits each spoken line to the action, replaces burned-in Chinese captions in place, and keeps the original effects and ambience audible under the new voice.

The worked example is a 23.27-second chicken stew recipe with 698 portrait frames. The opening **COOKING ALONE IN CHINA** fits inside the first shot. The package includes all 13 narration windows and the final caption treatment. [View the example](references/chicken-stew.md)

## Install and use

For Codex, install the tagged release in your skills directory.

```sh
mkdir -p ~/.codex/skills
git clone --branch v1.0.0 --depth 1 https://github.com/superchaospc/one-minute-video-localization.git ~/.codex/skills/one-minute-video-localization
```

For Claude Code, use `~/.claude/skills/one-minute-video-localization` as the destination. Open a new session and provide a video file or accessible link.

> Use $one-minute-video-localization on this chicken stew clip. Fit the English to the shots, keep the pan sounds, replace the Chinese captions with uppercase English without punctuation, and keep the original runtime.

Use an authorized voice, an editor capable of removing burned-in text, and a dialogue-removal tool or aligned background stem. The chicken series uses Wayne’s configured ElevenLabs PVC with Eleven v4 and reuses the instrumental Kitchen Groove. Supply your own voice and music when installing elsewhere. Configure account access and paid-tool limits locally.

## Included helpers

The agent follows [SKILL.md](SKILL.md) for transcription, cue writing, voice generation, subtitle removal, mixing and export. Two small Python 3.9+ helpers cover the steps that benefit from exact checks.

- `scripts/check_timeline.py` uses FFprobe on your PATH. It compares display dimensions, frame count, every frame’s presentation time and the end of the last frame.
- `scripts/speech_bed.py` needs NumPy and SoundFile. Give it the original WAV, a dialogue-removed WAV aligned to the same samples and channels, and reviewed speech windows in seconds. Include quiet margins for the default 20 ms fades. Outside the windows it copies original sample values. An empty list keeps the full original. The output must be a new file.

Run these commands from the installed skill directory, using paths to your own media. The sample times illustrate the JSON format.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy soundfile
printf '%s\n' '[[2.50, 5.45], [5.55, 7.28]]' > speech-windows.json
.venv/bin/python scripts/speech_bed.py source.wav background.wav speech-windows.json kitchen.wav
python3 scripts/check_timeline.py source.mp4 final.mp4
```

Mix the resulting WAV with narration and the designated music. Listen to overlaps, inspect repaired areas in motion, and check the first and last word of each cue in the final encode. When only the mix changes, copy the approved video stream.
