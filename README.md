# LOGO! Soft Comfort V8.3 Autonomous Engineering Skill

An Antigravity Agent Skill for turning Siemens LOGO! Soft Comfort V8.3 assignments into a validated FBD project, screenshots, and a test report—with minimal user interruption.

> **Important:** This repository provides an engineering workflow and helper scripts. It does not magically provide GUI automation. Antigravity must have a working computer-use/browser-desktop capability or another approved UI automation bridge, and the target PC must have LOGO! Soft Comfort V8.3 installed.

## Goals

- Read assignment text, screenshots, and PDFs supplied by the user.
- Extract requirements into an explicit I/O map and sequence specification.
- Design FBD logic before touching the application.
- Operate LOGO! Soft Comfort V8.3 through an available desktop-control tool.
- Simulate and verify expected behavior.
- Deliver the native project file, FBD screenshots, and a concise test report.
- Ask the user only when a missing fact materially changes the design or safe execution.

## Install in Antigravity

1. Download or clone this repository.
2. Copy `.agents/skills/logo-soft-comfort-v83/` into your Antigravity workspace at:
   `.agents/skills/logo-soft-comfort-v83/`
3. Open the workspace in Antigravity.
4. Invoke the skill using `/logo-soft-comfort-v83` if slash-command skill invocation is enabled, or ask Antigravity to use the `logo-soft-comfort-v83` skill.
5. Ensure Antigravity can access the LOGO! Soft Comfort application through an approved computer-use tool.

## Recommended usage

Provide the assignment image/PDF and say:

```text
Use the logo-soft-comfort-v83 skill. Complete the assignment end-to-end:
analyze requirements, design FBD, build the project in LOGO! Soft Comfort V8.3,
simulate, debug, save the native project, capture the final FBD, and produce
a test report. Do not stop for routine confirmations. Ask only if a missing
requirement prevents a correct implementation. Do not download to or connect
to physical PLC hardware without my explicit approval.
```

## Deliverables

Expected output folder for each assignment:

```text
output/<assignment-id>/
├── project/
│   └── <assignment-name>.<native-extension>
├── screenshots/
│   ├── 01_overview.png
│   └── ...
├── reports/
│   ├── requirements.md
│   ├── io-map.csv
│   ├── test-cases.json
│   └── final-report.md
└── evidence/
    └── simulation-evidence/
```

The exact native file extension depends on the installed LOGO! Soft Comfort version and the project type. The agent must inspect the actual Save As dialog and use the application's supported native format; it must not invent an extension.

## Automation contract

- **Autonomous by default:** make reversible design decisions and continue without asking.
- **Evidence-based:** every completion claim must be backed by a saved file, screenshot, or test result.
- **No silent assumptions:** record assumptions in `requirements.md`.
- **Fail closed:** if a critical I/O mapping, timing requirement, or safety interlock is ambiguous, stop at the design checkpoint and ask one concise question.
- **Simulation first:** use simulation and virtual I/O only unless the user explicitly authorizes physical commissioning with qualified supervision.
- **Never claim success** if the project cannot be reopened or the test evidence is missing.

## Repository layout

- `SKILL.md`: main Antigravity workflow.
- `references/`: LOGO/FBD design and validation notes.
- `scripts/`: local, deterministic validation helpers; they do not control the GUI.
- `templates/`: reusable input/output and test-report templates.
- `examples/`: example requirement specifications.

## Limitations

This skill cannot guarantee fully autonomous operation on every PC. GUI automation can be affected by window layout, display scaling, dialogs, version differences, and unavailable computer-use permissions. The agent must detect these conditions and report them rather than pretending it completed the task.

## Safety

LOGO! projects can control real machinery. Keep development in simulation by default. Do not bypass guards, emergency stops, overload protection, or other safety devices. Physical wiring, commissioning, and live equipment testing must be handled by qualified people under appropriate procedures.
