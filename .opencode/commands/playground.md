---
description: Start the SlopLang playground server in the background on a chosen port
---

Use `$ARGUMENTS` as the port, defaulting to `8080` when `$ARGUMENTS` is empty.

Current listening TCP sockets:

!`lsof -nP -iTCP -sTCP:LISTEN`

Check the output above for an existing Sloperator server (including its listening port). If a Sloperator server is already running, do not start another one; report the existing server instead. Otherwise, start `uv run playground/server.py <chosen-port>` in the background and report the URL.
