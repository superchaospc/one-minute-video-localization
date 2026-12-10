---
name: one-minute-video-localization
description: Localize a Chinese short video of up to 60 seconds into English while preserving its shots, runtime, and location sound. Use for 一分钟以内短视频处理方案、1分钟以内短视频处理方案 or requests like 胡萝卜炖鸡那种英文版 with shot-timed narration and replacement hard subtitles.
metadata:
  version: "1.0.2"
---

# One-Minute Video Localization

Start with the source clip or an accessible link and deliver an English MP4. Keep the existing edit. For a revision, use the approved picture, dialogue, music and timing as the starting point and rebuild only the affected tracks. The [chicken stew example](references/chicken-stew.md) records the series choices and an actual cue sequence.

## Lock the picture and translate to the shot

1. Retrieve the best available original with authorized access, or use the supplied file. Probe the video stream for dimensions, rotation, presentation timestamps, frame count and last-frame end time. For sources over 60 seconds, follow any user-specified edit or ask which excerpt they want before shortening. A change to audio or text alone never requires cutting footage.
2. Watch the shots with sound. Compare Chinese speech recognition, on-screen Chinese text and visible actions. Record cue start/end, action, Chinese meaning, speakable English and the old subtitle region. Keep timing on the source presentation clock, including variable frame rates. The spoken words and original written captions may differ. Resolve discrepancies against context.
3. Write short, idiomatic lines. Preserve named actions, ingredients, quantities and durations. Convert any RMB prices into rounded whole US dollars (e.g., `about seven dollars` rather than `yuan` or `RMB`). Fit each line to its action; an opening line goes inside the existing opening shot. Shorten the translation before speeding up delivery. Keep the source cut points through the last frame.

## Replace the hard subtitles and record the English

- Sample subtitle appearances at the start, middle and end and across scene changes. Measure the full lettering, outline and any backing strip. Use the configured removal tool on the editing machine (Wayne uses the Mini and HitPaw). Group by location and active time; use the smallest region that clears the entire caption. Check moving edges, steam, hands and utensils at normal speed. If a brief exception remains, report its time or frame. Follow the operator's existing credit limits and reuse a completed export.
- Synthesize each independently placed cue as its own file. For Wayne use his configured ElevenLabs Professional Voice Clone and Eleven v4. Resolve the voice and model from the authorized account; other operators supply their own settings. Cache by text, voice, model and settings. Generate the spoken text with natural punctuation. Keep breaths and whole consonants at both ends. For a merged legacy recording, split only in a verified pause or regenerate the affected cue.
- Derive caption timing from actual speech alignment after any trimming or time adjustment. Place the English in the region formerly occupied by Chinese. Use bold uppercase English without punctuation for this treatment. Expand contractions or other ambiguous forms in the spoken script first, preserve meaningful numbers, and use the same words on screen. Break at natural phrases and test the widest line on the actual frame.

## Keep the kitchen audible

- Return to the original audio for the ambience. Use a clean dialogue-free production stem when available. With a mixed source, locate original speech and separate it from cooking effects, room tone and existing background audio. Listen to overlaps and restore original samples in speech-free sections. A voice detector proposes intervals; check consonants, breaths and tails against the original.
- [speech_bed.py](scripts/speech_bed.py) combines a source WAV with an aligned dialogue-removed WAV only inside reviewed speech windows. Include a short quiet margin for the crossfade on both sides. The input stem must contain the background, in sync with the original. Inspect for offset or phase cancellation before blending. Keep the source if it contains no dialogue.
- Add the English voice and any designated music as separate tracks. Wayne's cooking series reuses the existing ElevenLabs instrumental **Kitchen Groove**. Resolve its master from local settings. Keep music low enough to hear sizzling, pouring and pan hits. Where the source was quiet, preserve that quiet. Check the dialogue-removed track alone for remaining Chinese words, then audition the decoded final mix for both speech and effects.

## Export and verify

- Preserve source framing, orientation, playback speed and every frame. The chicken episode is vertical 1080×1920. Use the approved captioned video stream with FFmpeg stream copy for an audio-only revision. Mux audio to the measured video end and check the audio start, last spoken word and tail.
- Run [check_timeline.py](scripts/check_timeline.py) on source and final. For an audio-only pass, additionally compare video packet hashes against the approved captioned master. A matching timeline alone cannot detect substituted pictures.
- Inspect first and last frames, every subtitle transition and the areas repaired in motion. Compare the final English transcript with the cue sheet. Listen to the first and last words and adjacent silence of each cue in the final MP4. Check the full mix at normal listening volume.
- Deliver the checked **final-version** MP4 (and companion final delivery files only; keep intermediate workspace stems and caches on the production host) in the requested episode folder. In Wayne's two-Mac setup, store an identical SHA-256-verified copy of the final delivery folder on both Macs' external delivery drives (if one drive is unmounted, deliver to the mounted drive first and report the pending mirror), then reveal that exact file in Finder with `open -R`. Provide its path and any specific visual or audio exception.
