# I/O mapping guide

Use `templates/io-map.csv` for each assignment.

## Inputs
Record address, signal name, physical contact/device, logical active state, momentary/maintained behavior, active condition and evidence source.

## Outputs
Record address, load/function, active condition, interlocks and expected initial state.

## Validation
- No duplicate physical address with conflicting meanings.
- No unavailable addresses.
- Confirm configured hardware supports requested I/O.
- Confirm assignment I/O limits.
- Distinguish physical NC contacts from logically inverted signals.
- Record spare I/O as unused.
