---
name: gamedev-vfx
description: Build and verify game visual effects using established renderer tools, gameplay cues, and performance and accessibility constraints.
---

# Visual effects

- Identify the cue's meaning, trigger and attachment point, lifetime, simultaneous instances, camera distance, and accessibility settings. Reuse the project's existing renderer-compatible effect systems. A persistent surface look belongs to the Texturizer. Temporary surface pulses or particles are effects.
- Build a preview that communicates the event at normal speed and stays readable near other UI or effects. Use the project's current motion, flash, and shake preferences. Keep cue playback independent of damage, score, movement, and other authoritative results.
- Check repeated and overlapping triggers, pause, interruption, level exit, and cleanup as applicable. Where the same cue is used by different scenes or modes, verify a representative scene from each relevant render path.
- At the target settings, confirm that the effect communicates the outcome and respects the agreed budget. Capture frame-time or equivalent data if the brief defines a budget, and record the hardware and quality preset used.
- Hand off the effect asset and bindings, tunable parameters, fallbacks where required, cleanup behavior, and screenshots, video, or exact reproduction steps.
