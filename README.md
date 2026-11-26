# VICE SIGNAL 99.6 — DEAD AIR

A medium-difficulty Web Exploitation CTF challenge (Server-Side Template
Injection), set in a fictional pirate radio station inspired by the
atmosphere of GTA VI / Vice City / Leonida.

- **Category:** Web Exploitation
- **Difficulty:** Medium
- **Points:** 400
- **Flag format:** `ARC{...}`
- **Stack:** Python, Flask, Jinja2, HTML/CSS/JS, Docker

See `challenge/description.md` for the full story and objective, and
`challenge/hints.md` if players get stuck. `solution/WALKTHROUGH.md` and
`solution/solve.py` contain the full intended solution — keep these out of
anything handed to players.

## Running the challenge

```bash
docker compose up --build -d
```

The site is then available at:

```
http://localhost:5000
```

To stop it:

```bash
docker compose down
```

## Project structure

```
app.py                    Flask application (routes, SSTI vulnerability)
templates/                Jinja2 HTML templates
static/css, static/js     Vice City-styled interface assets
challenge/                flag.txt, description.md, hints.md (ship to players
                           minus flag.txt's real value if desired)
solution/                 Full walkthrough + reference solver (organizer-only)
tests/                    Automated pytest suite
Dockerfile, docker-compose.yml, .dockerignore, requirements.txt
```

## Security notes for organizers

- The container runs as a non-root user (`station`), exposes only port 5000,
  and has no access to the host filesystem, Docker socket, or privileged
  capabilities.
- The vulnerability (Jinja2 SSTI via `render_template_string`) is confined to
  this container. The flag file lives in `challenge/flag.txt` inside the
  image and is never loaded into app config, session, or any normal page —
  it is only reachable by exploiting the SSTI to execute a command on the
  container's own filesystem.
- Rebuild from a clean state before an event (`docker compose down && docker
  compose up --build -d`) to confirm there's no leftover state between runs.

## Running tests

```bash
pip install -r requirements.txt pytest
python -m pytest tests/
```

## Verifying the solve path

```bash
docker compose up --build -d
pip install requests
python solution/solve.py http://localhost:5000
```

This should print:

```
ARC{dead_air_vice_signal_996_52bb5c9b44ebd859}
```
