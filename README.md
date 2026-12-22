# Charis Motion AI v0.1.0
**A simulation-first prototype for physical intelligence and industrial robotic sorting.**

Charis Motion AI is a standalone, offline research demonstrator. It is inspired by the author's vision-guided robotic inspection and sorting research: users formulate a supported task, inspect a deterministic plan, approve motion, observe a simulated robotic cell, test fault scenarios, and export a run record.

## Download v0.1.0

| Platform | Package |
|---|---|
| Windows 10/11 | [Windows installer ZIP](dist/Charis_Motion_AI_Windows_Setup.zip) |
| Ubuntu | [Debian package](dist/charis-motion-ai_0.1.0_all.deb) |
| Windows, Linux or macOS (portable) | [Self-contained HTML](dist/Charis_Motion_AI.html) |

Download the portable HTML from GitHub using **Download raw file**, then open it locally. There is no cloud service or hardware connection in this version.

## Install or run

No Python, API key, internet connection, package manager downloads, dedicated GPU, or robotics simulator is required. A recent desktop browser is needed; the app opens a local HTML file. No external scripts, fonts, assets or network calls are present.

### Windows 10/11
1. Extract the Windows ZIP completely.
2. Double-click `Install_Charis_Motion_AI.cmd`. It installs the application in your user LocalAppData folder and creates Desktop and Start menu shortcuts via Windows PowerShell; no administrator rights are required.
3. If script execution is restricted, open `Charis_Motion_AI.html` directly in your browser instead. This is the complete portable application. The uninstaller is included in the ZIP and copied to the installed folder.
4. To remove it, run `Uninstall_Charis_Motion_AI.cmd`.

### Ubuntu
1. Download the Debian package and open a terminal in its download folder.
2. Run `sudo apt install ./charis-motion-ai_0.1.0_all.deb`. The package needs the standard `xdg-utils` desktop launcher.
3. Find **Charis Motion AI** in Applications, or execute `charis-motion-ai` in a terminal.
4. Remove it with `sudo apt remove charis-motion-ai`.
5. For no-admin use, open the portable HTML instead.

### First task
- Open the lab. The initial scene contains six products; P-02 and P-05 are marked defective in the simulation.
- Try **Reject defective**, **Generate plan**, then **Approve & start**.
- Review the plan progress, object observations, accepted/rejected counts, synthetic grip force, and event log.
- Click **Reset cell** to restore the scene; choose **Sort all** and try again.
- Select **Motion zone obstacle**, **Excess grip force**, or **Low vision confidence** from Test scenario to examine model-level blocking or stop behavior; reset before a new trial.
- Use Iso/Top, drag to orbit, wheel to zoom, and adjust the time scale. Conveyor motion is available before a plan; planning stops the conveyor. The end sensor stops the belt when a product reaches its simulated boundary.
- Export run for a local JSON research record. Exports contain the task text, scenario, simulation times, observed object states, counts and logs. Runs are in-memory; save export before resetting or closing.

## Supported language / task constraints

This is a bounded, offline rule-based natural-language parser, not an LLM or a learned vision-language-action policy. Supported examples:
- Inspect all products on the conveyor.
- Sort all products into their correct bins.
- Sort defective products into the reject bin.
- Move acceptable products into the accept bin.
- Sort P-02 into the reject bin.

Unrecognised tasks are rejected. A mismatched bin request, unreachable target, or low model confidence blocks sorting; explicit user approval is required for every generated plan. Changes to a pending task or test scenario invalidate the plan. Stop is latched until reset; pause holds state, and reset restores the initial virtual scene.

## Model and architecture

- `src/engine.js`: deterministic simulation state machine, constrained task parsing, analytic two-link inverse kinematics, workspace/reach checks, sample product metadata, event logs and run report.
- `src/app.js`: Canvas 2D projection of 3D geometry (orbit/zoom/top); UI controls, plan execution, metrics and JSON export.
- `src/index.html`, `src/style.css`: local UI.
- `build.py`: embeds all three sources into a single self-contained HTML. Python is required only to rebuild from source, not to operate the bundled application.
- `tests/engine.test.js`: deterministic tests, run with Node.js.

The displayed articulated arm is **UR5e-inspired**, not an accurate UR5e six-joint digital twin. The gripper is **RG2-FT-inspired**, not an OEM model or device driver. The scene uses simplified kinematic approximation, procedural geometry, scripted object labels and confidence, fixed force samples, and time-based interpolated motions. It deliberately does not claim realistic camera perception, force dynamics, a rigid-body simulator, calibrated collision checking, path planning certification, or time-optimal motion. The obstacle scenario is a synthetic stop flag. No RTDE, URScript, ROS, PLC, or real equipment interfaces exist. No OpenAI API calls or cloud planner exist in this version.

**Research use only.** Do not apply model thresholds, plans, or simulated coordinates to real robot operation. Any future physical connection will require validated hardware models, independent safety/risk assessment, correct vendor interfaces, and certified safeguards appropriate to the application.

## Roadmap
- v0.2: URSim adapter and more faithful kinematic model, still simulation-first.
- v0.3: camera-backed perception and coordinate transformations, with validation datasets.
- v0.4: force/torque data, contact-aware manipulation and uncertainty.
- Future: validated multimodal policies and predictive world models, gated by simulation testing and operator supervision.

## Build and test from source

```sh
python3 build.py
node tests/engine.test.js
```

The generated single-file application is at `build/Charis_Motion_AI.html`. On Ubuntu with `dpkg-deb` installed, run `python3 packaging/build_packages.py` to regenerate distribution packages.

## Licence

Copyright (c) 2026 Gabriel Ogungbure. Released under the [MIT License](LICENSE). The project name is a working title; no trademark clearance has been performed. The software is supplied as-is and is a research demonstrator, not industrial safety software.
