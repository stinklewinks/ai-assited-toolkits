# Craft notes by department

Use the section assigned to your role. Layout owns staging, Body owns blocking and mechanics, Face owns facial performance, Secondary owns accessories. Integration and Review check the composite.



Confirm the actual scene, rig version, active action, frame rate, range, camera, framing, audio, scale and export destination. Follow gamedev-mcp before editor writes. For gameplay also read gamedev-animation and the engine guide. Respect input, root motion and event ownership. For a standalone film shot prioritize the cut and screen composition.

Inspect control names, custom properties, constraints, drivers, IK/FK, rotation modes, parent spaces, limits, shape keys, facial symmetry and corrective shapes. Map functional roles to real controls. Check whether body, eyes, and face live on separate objects or actions. Never guess a bone name or assume a human digit count. Verify left/right in character space and describe screen direction separately.

Capture the baseline. Protect the original scene, actions, linked data and existing tracks. Work in a versioned take with independent animation data for every edited object. Verify which action actually evaluates before keying. Avoid keying driven channels, deform bones or all controls by default. Keep rig changes separately scoped.

If only a still exists, deliver pose directions, exposure sheet and missing rig requirements. If only some controls exist, animate supported channels within scope and explain the compromise. A still cannot establish rig capability. Never describe a plan, script or unseen render as observed animation.

## Pass order

At every checkpoint preview from the intended camera, compare with the previous take, record the strongest issue and correct it at its source. Keep a restorable checkpoint at blocking, breakdowns, spline and final. Recheck dependent passes after upstream edits.

1. **Staging and thumbnails.** Choose the line of action, support, negative spaces, gaze target and dominant shape. Plan the eye path across the frame. Test the most compressed and most extended pose in silhouette at delivery size. Preserve facial landmarks, volume and model proportions. Move the pose before proposing a camera change.
2. **Stepped blocking.** Key only storytelling poses, including essential gaze, brows, mouth and hand shapes. Establish starting state, stimulus, anticipation, action, response and final thought as applicable. A hold can carry a decision. Play at speed. If the intention is unclear, revise poses or exposure lengths here.
3. **Weight and breakdowns.** Establish ground contacts and support changes. Trace pelvis, rib cage, head, elbow and wrist. Decide what leads, what resists and what catches up. Specify the path between extremes with passing poses. Design uneven spacing, controlled reversals and moving holds. Use overlap only when anatomy, force or intent justifies it. Check from side and front for hidden drift.
4. **Spline and timing.** Convert in small control groups. Compare key silhouettes and beat times with blocking. Protect planted contacts and deliberate holds. Inspect overshoot, rotation flips, tangent flattening, constraint pops and unwanted drift. Check frame spacing along the arc before touching handles. Choose interpolation per channel. Avoid smoothing the whole take.
5. **Facial acting.** Refine the attention target and verify both eyes converge in camera. Coordinate lids with gaze. Pose brows, cheeks, muzzle, mouth corners and jaw as related shapes. Decide when the smile begins, peaks and softens relative to the gesture. Use asymmetry with purpose. Place a blink where thought or physical effort motivates it. Keep critical recognition visible. For dialogue mark stressed sounds and listening beats first, then integrate jaw, lip closures, vowels and transitions against actual audio. Check muted and with sound.
6. **Hands and overlap.** Shape the whole paw before individual digits. Track palm orientation, wrist compression, thumb clearance and fingertip arcs. Maintain an appealing resting shape on the other side. Refine cloth, fur, ears or accessories only where the asset supports them. Remove competing accents. Compare with secondary motion muted.
7. **Polish and delivery.** Apply review.md. Check the final evaluated scene after save and reopen in a safe copy where possible. For a loop test the seam over three repeats including velocity. For a one-shot preserve the ending thought. For gameplay test entry, cancellation, replay and blended exit in context. Keep editable source separate from baked exports.

If a review fails, identify the earliest causal pass, make a focused change and compare the same frames and playback speed. If progress stalls, report the exact unresolved defect and evidence. Distinguish authored, rendered, visually reviewed, runtime tested and director approved. Only the director can grant the last status.
