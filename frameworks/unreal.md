# Production contract

Read MCP-SETUP.md for editor work. Fill templates/brief.md and templates/routes.csv before assembly. Track all rates as fractions. At 30 fps there are 33.33 ms per frame. At 60000/1001 there are approximately 16.68 ms. Measure CPU, GPU and encoder under simultaneous load. A timecode label identifies a frame. Verify physical synchronization separately where required.

## Ownership

| Boundary | Authoritative owner | Evidence |
|---|---|---|
| Face, body, instrument | Performance | Subject bindings and neutral reset |
| Lens and cut | Camera or explicitly delegated sequence | First and last frames of transition |
| Graphics | One designated playout device | Fill/key or composite recording |
| Mix | Audio engineer | Decoded program and isolated tracks |
| Final audience view | Human switcher operator | Program recording and receiver check |
| Recovery and rejoin | Caller | Timed drill and operator acknowledgment |

## Operating states

OFFLINE starts with no external output. STANDBY means sources are checked in private preview. Only a human can take PROGRAM. On loss of confidence call HOLD and select the independent fallback. Confirm picture and sound separately. Restore sources in preview, clear stale graphics, confirm clocks and wait for caller release at a named rejoin. CLEAR ends the show. Confirm transmission ended before changing the scene or stopping recorders.

## Version checks

Use documentation matching the actual engine. Confirm plugins, supported platforms and editor versus standalone behavior before committing to an approach.

- [Motion Design and Rundown](https://dev.epicgames.com/documentation/unreal-engine/motion-design-in-unreal-engine)
- [Live Link and Take Recorder](https://dev.epicgames.com/documentation/unreal-engine/record-gameplay-in-unreal-engine)
- [Timecode and synchronization](https://dev.epicgames.com/community/learning/courses/lPA/unreal-engine-virtual-production-visualization-guide-chapter-1-fundamentals/Lnp2/unreal-engine-timecode-and-synchronization)
