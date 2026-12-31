# Troubleshooting

## Application not detected
- Check whether LOGO! Soft Comfort is installed and launched.
- Search Start menu and taskbar.
- Do not assume an installation path.
- Report the exact blocker if the application is absent.

## GUI actions do not land
- Capture the current screen.
- Check focus, maximization, scaling and modal dialogs.
- Prefer visible labels and stable UI anchors over fixed coordinates.
- Do not repeat clicks while the previous action result is unknown.

## Block or parameter mismatch
- Inspect displayed block name and properties.
- Compare with the assignment and installed help.
- Replace only after tracing affected connections.
- Rerun affected and regression tests.

## Simulation mismatch
- Check input polarity and initial conditions.
- Trace output backward through each block.
- Check timer mode, preset, trigger and reset semantics.
- Check unintended latches and simultaneous paths.
- Record the failing test before editing.
