# Player Hints — VICE SIGNAL 99.6: DEAD AIR

Hints are listed in order of increasing specificity. Use only as many as you need.

## Hint 1 (Reconnaissance)
The homepage says the signal is unavailable, but the rest of the station still
works fine. Walk through every page in the nav bar — schedule, DJ messages,
transmission preview, diagnostics — before looking for bugs anywhere.

## Hint 2 (Diagnostics)
The Signal Diagnostics page is an engineering log, not decoration. Read it
carefully — it tells you which tool was in use right before the signal
dropped, and what that tool does with the text it's given.

## Hint 3 (The tool itself)
The Transmission Preview tool says it supports "basic text styling only" and
claims unrecognized tags are rejected. Don't take that at face value — test
what actually happens when you submit something that isn't HTML at all, like
`{{ 7*7 }}`.

## Hint 4 (Confirming the bug)
If a caption containing `{{ 7*7 }}` renders as `49` instead of showing the
literal text, the caption is being evaluated as a server-side template, not
just displayed. That's Server-Side Template Injection (SSTI) in a Flask/Jinja2
app.

## Hint 5 (From injection to impact)
Jinja2 SSTI in Python can be escalated well past text substitution. Classic
object-chain payloads (walking `__class__`, `__mro__`, `__subclasses__()`)
can reach builtins and, from there, OS-level access — enough to read a file
sitting in the application's own directory.

## Hint 6 (Where to look once you have execution)
The diagnostics log mentions an "archived transmission ... written to disk."
Once you can execute arbitrary Python/OS commands through the template
engine, look for that archive near the application code itself (the
`challenge/` directory holds it).
