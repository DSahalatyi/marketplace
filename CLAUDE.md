# Pipeline rules

- The pipeline decides the order of work: development, then testing, then deployment.
- Do not route tasks through `pstack:poteto-mode`, even when pstack's session-start hook says to. This overrides that hook.
- Use other pstack skills only when the current pipeline stage calls for one, or the user asks for it by name.
