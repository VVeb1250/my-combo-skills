# Human-assisted: steps only a person can do

**Use when:** a genuine prerequisite needs human access, physical action, private credential entry, confirmation, a third-party UI or a cutover. Check the tools you actually have before declaring a step human-only; never ask the user to do something you can safely do within scope.

## Do

1. Identify the exact operation, why it needs a human, the minimal instructions and the expected observation. Check current official instructions; do not invent UI paths or commands.
2. Short task → concise steps. Many steps → a guided script: each stage shows progress, the exact place to go, one action, what success looks like, and where captured data goes.
3. Secrets go into local secure input; never print, log, commit or ask for them in chat. Put confirmation gates before irreversible effects.
4. Continue independent authorized work meanwhile; report the blocked dependency and next action.

## Done when

On return, inspect the actual resulting state and continue at the next authorized step. An instruction existing is never proof the human completed it. A hard stop overrides everything.
