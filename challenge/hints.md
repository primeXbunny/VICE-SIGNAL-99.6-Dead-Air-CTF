# Player Hints — VICE SIGNAL 99.6: DEAD AIR

Hints are listed in order of increasing specificity. Use only as many as you need.

## Hint 1 (Reconnaissance)
The homepage says the signal is unavailable, but the rest of the station still
works. Walk every page in the nav bar — schedule, DJ messages, transmission
archive, diagnostics — before looking for bugs anywhere.

## Hint 2 (Diagnostics)
The Signal Diagnostics page is an engineering log, not decoration. Read it
carefully — it tells you which tool was in use right before the signal dropped,
what that tool does with the input it's given, and an important warning about
"placeholder" files left lying around.

## Hint 3 (The tool itself)
The Transmission Archive plays back a tape **by name**. Think about what the
server has to do with that name to read the tape off disk. What happens if the
name isn't a real tape — what if it's a path to somewhere else?

## Hint 4 (Confirming the bug)
The tape name is never sanitised, so `../` escapes the archive directory. This
is a path-traversal / arbitrary file read. Try reading something you know
exists, e.g. `?tape=../../../../etc/passwd`, to confirm.

## Hint 5 (Don't trust the easy flag)
Your first instinct is to read `../flag.txt` (or `challenge/flag.txt`,
`secret.txt`, …). Those files exist — and every one of them is a **decoy** in
the real flag's exact format. Submitting one will be rejected. The diagnostics
log already warned you the web-root flag files are placeholders, not the master.

## Hint 6 (Where the real flag actually lives)
The real "master transmission" is sealed in an operator vault at a path that is
**not** in any public listing. The only place that path is written down is the
archive player's own configuration — i.e. the application source. Use the file
read you already have to read the app's source code and find where the master
archive path is set.

## Hint 7 (Putting it together)
Read `?tape=../app.py`, find the `MASTER_ARCHIVE` constant (it points at
`vault/<something>/…`), then read that exact path through the same traversal
bug. That file holds the one real flag.
