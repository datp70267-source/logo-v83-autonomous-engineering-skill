# Timer and counter design checklist

For each timer/counter:
1. Identify the event that starts or increments it.
2. Identify reset conditions.
3. Determine level-sensitive or edge-sensitive behavior.
4. Record preset and unit exactly as specified.
5. Determine behavior after power-up and reset.
6. Check repeated triggers and interrupted timing.
7. Verify boundary cases in simulation.

Do not infer a timer mode from a familiar symbol. Inspect the block name and parameter dialog in the installed LOGO! version.
