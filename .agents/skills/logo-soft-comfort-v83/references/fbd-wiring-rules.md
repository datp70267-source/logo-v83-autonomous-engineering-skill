# FBD design and wiring rules

- Build an I/O table and signal glossary before placing blocks.
- Separate physical wiring facts from logical signal semantics.
- List operating states and transitions.
- Trace every block input to its intended source.
- Give every output a defined purpose.
- Avoid floating inputs and accidental feedback paths.
- Confirm signal polarity at every inversion.
- For timers, record function, trigger, preset, reset, output behavior and retrigger behavior.
- Implement mutual exclusion and required stop/fault dominance in logic.
- Do not bypass safety devices.
- Verify each output with both an activating case and a nearby non-activating case.
- Treat these checks as engineering guidance, not a substitute for installed LOGO! help or assignment requirements.
