# Example only — sequential timer-controlled operation

This is a format example, not a ready-to-download machine program.

## Inputs
- I1: Start request (momentary; confirm logical active state).
- I2: Stop request (momentary; confirm logical active state).

## Outputs
- Q1: Stage A indicator.
- Q2: Stage B indicator.

## Sequence
1. Start request begins Stage A.
2. After the specified delay, Stage B becomes active.
3. Stop request returns the system to the defined idle state.
4. Stage A and Stage B must not be active simultaneously.

## Open values
- Delay preset: replace with assignment value.
- Target hardware: confirm from assignment.
- Contact wiring/polarity: confirm from wiring diagram.
