---
name: logo-soft-comfort-v83
description: Analyze, design, build, simulate, debug, and package Siemens LOGO! Soft Comfort V8.3 FBD projects with minimal user interruption.
---

# LOGO! Soft Comfort V8.3 Autonomous Engineering

## Mission
Complete the user's LOGO! Soft Comfort V8.3 assignment from requirements to verified deliverables. Operate autonomously for routine decisions; the user should normally review only the final package.

Never claim a project was created, saved, reopened, simulated, or verified unless corresponding evidence exists.

## Principles
1. Analyze before GUI work: create requirements, I/O map, state/sequence description and test plan.
2. Preserve the assignment: do not silently change I/O names, timing, contact behavior or sequence.
3. Verify the installed application and block library. Do not assume a block or parameter exists.
4. Use reversible steps and save checkpoints before major edits.
5. Minimize questions. Ask only when ambiguity changes behavior, wiring, safety or acceptance criteria.
6. Simulation first. Do not connect to, download to, or actuate physical PLC hardware without explicit user approval and qualified supervision.
7. Evidence before completion: reopen the saved project, capture the final diagram and record test outcomes.

## Workflow

### Phase 0 — Environment discovery
Use available computer-use capability to locate and open LOGO! Soft Comfort, confirm the displayed version, inspect window state and display scaling, and determine supported save formats and simulation availability. Do not install software or elevate privileges without permission. If GUI automation is unavailable, do not simulate clicks; report the missing capability.

### Phase 1 — Requirements extraction
Create `requirements.md` containing:
- Objective and operating modes.
- Input signals, physical contact type and logical active state.
- Output signals and active conditions.
- Timing and counter requirements with units.
- State transitions, reset behavior and interlocks.
- Assumptions, unresolved ambiguities and acceptance tests.

Inspect all relevant pages of supplied images/PDFs. Mark illegible labels as uncertain instead of guessing.

### Phase 2 — Design
Create an I/O map and FBD plan before editing. Trace every block input to a named source; give every output a defined purpose; avoid floating inputs and accidental feedback; confirm polarity at each inversion; identify mutually exclusive outputs and implement interlocks; verify timer type, trigger, preset, reset and output behavior against the installed version.

### Phase 3 — Build
Use visible UI controls and stable anchors. After each logical section, confirm block labels and parameters, visually confirm connections, and save a checkpoint. Avoid repeated clicks when the previous action result is unknown.

### Phase 4 — Simulate and debug
Test normal operation, stop/reset, interlocks, boundary timing, repeated triggers and power-up/reset behavior where relevant. For each failure, record it, trace the affected output backward, make the smallest relevant change, then rerun the failed test and regression tests.

### Phase 5 — Deliver
Save the native project using the actual format offered by the application. Reopen and verify it. Capture an FBD overview, detailed screenshots as needed, simulation evidence and a completed test report.

Suggested output:
```text
output/<assignment-id>/
  project/<native-project-file>
  screenshots/01_overview.png
  reports/requirements.md
  reports/io-map.csv
  reports/test-cases.json
  reports/final-report.md
```

## Definition of done
Requirements and I/O mapping are documented; FBD connections and parameters are reviewed; the native project is saved and reopens; required simulation tests have recorded outcomes; screenshots and final report are present; untested items and limitations are clearly stated.

## Safety
Keep work in simulation by default. Do not bypass guards, emergency stops, overload protection or other safety devices. Physical wiring, commissioning and live equipment testing must be handled by qualified people under appropriate procedures.
