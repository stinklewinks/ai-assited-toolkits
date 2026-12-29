# Reference department | Visual evidence

## Match the reference to a question

- Character identity: approved front, three-quarter, profile and paw detail PNGs. Record the design revision. A reference drawing carries no authority over actual rig capabilities.
- Intent: record two or three short takes of the same action with different relationships. Keep a moment of stillness before and after. Mark a real eye target. For a wave keep the whole hand, elbow, torso and support visible. Use a locked camera and record a closer face take if needed. Label separate takes. Do not pretend they are synchronized.
- Mechanics: real-time MP4, preferably with the original timing intact. Add a side view for depth questions. Look at anticipation, shoulder lead, wrist reversal and settle. Translate the intent to the character's anatomy.
- Facial acting: face video for transition and gaze, expression PNGs for on-model limits. Keep natural asymmetry. If audio drives the performance use the actual synchronized audio.
- Corrections: matched approved and rejected playblasts. Include the director's exact note, the frames it affects, what must remain and why the preferred take works.
- Validation: view the evaluated shot in the intended camera and timebase. A rig file can establish available controls. A movie alone cannot establish which control caused a defect.

## Input capability test

Verify each agent's actual input path. File access, decoding, image understanding and temporal playback are distinct. Ask for a visible detail at a known frame, check it against the image and record the result. If video is unsupported, use ordered frames with timestamps and a vision-capable viewer. A text-only model needs a human or vision specialist's annotated beat log. Never claim that an extracted sequence was viewed merely because it exists.

## Extract a short take from the project root

Python 3, FFmpeg and ffprobe on PATH. Use a new destination. Full-resolution sequences can be large.

    python .opencode/skills/character-performance/extract.py wave.mp4 selects --every 4
    python .opencode/skills/character-performance/extract.py wave.mp4 full

Use sparse frames for discovery and consecutive frames around changes. The CSV gives zero-based source index and elapsed time. Convert seconds to the shot frame using shot start + round(elapsed seconds * shot fps) only if the take has the same start and playback speed. Never time a blink from sparse samples alone.

## Reference log per clip

Source ID / permission and intended use / performer / take / viewing capability / timestamp or range / visible observation / proposed interpretation / recipient / preserve / ignore / version.

Example only: at recognition, eyes settle before the arm rises. Face preserves the order. Body adapts the elbow path to clear Petunia's ear. Neither copies the performer's finger count. Record observed timing only after checking the source.
