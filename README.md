# VICE SIGNAL 99.6 — DEAD AIR

A medium-difficulty Web Exploitation CTF challenge (Server-Side Template
Injection), set in a fictional pirate radio station inspired by the
atmosphere of GTA VI / Vice City / Leonida.

- **Category:** Web Exploitation
- **Difficulty:** Medium
- **Points:** 400
- **Flag format:** `ARC{...}`
- **Stack:** Python, Flask, Jinja2, HTML/CSS/JS, Docker

## Project structure

```
challenge/            Everything needed to deploy the public challenge
  Dockerfile
  docker-compose.yml
  .dockerignore
  requirements.txt
  app.py              Flask application (routes, SSTI vulnerability)
  templates/           Jinja2 HTML templates
  static/              Vice City-styled CSS/JS
  flag.txt             The flag (only reachable by exploiting the SSTI)
  description.md       Player-facing story/objective (the challenge brief)
  hints.md             Player-facing hints, in increasing order of detail

walkthrough/          Organizer-only — do NOT hand this to players
  WALKTHROUGH.md       Full, creative, step-by-step A-to-Z solve guide
  solve.py             Reference exploit script

tests/                Automated pytest suite that verifies the intended
                       exploit path end to end
README.md             This file
```

## Deploying the challenge

Everything players/organizers need to stand up the challenge lives in
`challenge/`:

```bash
cd challenge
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

## Security notes for organizers

- The container runs as a non-root user (`station`), exposes only port 5000,
  and has no access to the host filesystem, Docker socket, or privileged
  capabilities.
- The vulnerability (Jinja2 SSTI via `render_template_string`) is confined to
  this container. The flag file lives at `challenge/flag.txt` and is copied
  into the image at `/app/challenge/flag.txt`. It's never loaded into app
  config, session, or any normal page — it's only reachable by exploiting the
  SSTI to execute a command on the container's own filesystem.
- The flag itself (`ARC{dead_air_vice_signal_996_<random hex>}`) includes a
  random token generated with `secrets.token_hex`, so it can't be guessed
  from the story or source — only recovered by actually exploiting the bug.
- Rebuild from a clean state before an event (`docker compose down && docker
  compose up --build -d`, from inside `challenge/`) to confirm there's no
  leftover state between runs.

## Running the automated tests

```bash
pip install -r challenge/requirements.txt pytest
python -m pytest tests/
```

## Verifying the solve path against a running container

```bash
cd challenge && docker compose up --build -d && cd ..
pip install requests
python walkthrough/solve.py http://localhost:5000
```

This should print the flag from `challenge/flag.txt`.
