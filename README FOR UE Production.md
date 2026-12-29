# Winkles Interactive • OpenCode Unreal Live Production 1.0

Open this folder as the OpenCode workspace. Keep .opencode beside AGENTS.md. For a real production copy this kit into an empty show folder and attach the intended Unreal project under Projects or reference its exact path in a brief. In an existing OpenCode project merge the instructions manually and preserve existing files. No global settings or plugins are installed. The pack follows the WI game workspace's primary-agent format.

## First session

Run these separately. Paste the prior handoff with each new assignment.

~~~text
/live-plan Read Projects/Blackwater/brief.md and cues.csv. Plan a solo guitar rehearsal. Identify which cues need a second operator.
/live-design Trace Scarlett to OBS and the Unreal clean feed. Keep music alive during renderer loss.
/live-call Write a cue book for Projects/Blackwater/cues.csv including a held chorus.
/live-connect Verify my rehearsal project and map read-only. Report missing capabilities.
~~~

Pick only the specialists the brief requires. Then use /live-build, /live-rehearse, /live-audit and /live-release. Use /live-handoff between sessions and /live-wrap after recording. Planning and review roles return copyable reports. Save accepted reports in your show folder. No command runs a show automatically.

~~~powershell
python tools/check_cues.py Projects/Blackwater/cues.csv
~~~

The checker validates the paper plan only. See frameworks/unreal/rehearsal.md for the human tests. For a virtual presenter start with performance, camera and graphics. For a keyed interview add video and audio. For a tracked LED stage add volume and venue technicians. See Projects/README.md.

| Command | Primary agent | Assignment |
|---|---|---|
| `/live-plan` | Executive Producer | Define the show and route the crew |
| `/live-connect` | Unreal Systems Engineer | Verify the editor and production capabilities |
| `/live-design` | Technical Director | Design the signal flow and show state |
| `/live-stage` | Virtual Art Director | Build a camera-ready Unreal venue |
| `/live-performance` | Performance Capture Supervisor | Prepare MetaHuman or custom performer inputs |
| `/live-camera` | Director of Photography | Prepare lenses, coverage and switching |
| `/live-lighting` | Lighting Director | Program virtual lighting looks |
| `/live-graphics` | Broadcast Graphics Designer | Build titles and reusable live graphics |
| `/live-audio` | Broadcast Audio Engineer | Route live music, speech and returns |
| `/live-playback` | Playback and Sequencer Operator | Prepare stings, sequences and flexible holds |
| `/live-control` | Show Control Programmer | Design cue triggers and operator controls |
| `/live-video` | Video and Compositing Engineer | Prepare keying, media inputs and output color |
| `/live-volume` | Virtual Production Supervisor | Plan nDisplay and in-camera VFX tests |
| `/live-stream` | Streaming Engineer | Prepare OBS scenes and delivery profiles |
| `/live-record` | Recording and Media Supervisor | Plan performance capture and archive |
| `/live-build` | Integration Developer | Assemble the approved rehearsal candidate |
| `/live-call` | Show Caller | Write the operator cue book |
| `/live-rehearse` | Rehearsal Supervisor | Run an isolated rehearsal and fault drills |
| `/live-audit` | Independent Reviewer | Audit technical and creative evidence |
| `/live-release` | Readiness Reviewer | Assess readiness for a named show |
| `/live-handoff` | Production Coordinator | Package a session handoff |
| `/live-wrap` | Postproduction Supervisor | Reconcile takes and produce a postmortem |
