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
challenge/            Organizer-hosted deployment. Players never see this
                       folder — they only reach the running website.
  Dockerfile
  docker-compose.yml
  .dockerignore
  .env.example         Template for the real .env (copy it, see below)
  requirements.txt
  app.py              Flask application (routes, SSTI vulnerability)
  templates/           Jinja2 HTML templates
  static/              Vice City-styled CSS/JS
  description.md       Story/objective brief (you may share this with players)
  hints.md             Hints, in increasing order of detail (optional to share)

walkthrough/          Organizer-only — do NOT hand this to players
  WALKTHROUGH.md       Full, creative, step-by-step A-to-Z solve guide
  solve.py             Reference exploit script

tests/                Automated pytest suite that verifies the intended
                       exploit path end to end
README.md             This file
```

## How the flag is handled

Players never receive the Dockerfile, source, or any challenge file — the
organizer builds and hosts one container, and every player attacks the same
live site over the network. Because of that, the flag is kept out of the
repository entirely and only ever exists:

1. In `challenge/.env` (gitignored — never commit this), which you create
   locally from `challenge/.env.example`.
2. Baked into the built image at `challenge/flag.txt` via a Docker build
   arg — there is no flag file sitting in the source tree itself, so even
   someone who got hold of the `challenge/` folder couldn't just read it;
   it only exists inside the already-built container, reachable solely by
   exploiting the SSTI.

## Deploying the challenge (organizer)

```bash
cd challenge
cp .env.example .env
# edit .env and set CTF_FLAG to the real flag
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
  this container. The flag only reaches disk (`/app/challenge/flag.txt`)
  inside the built image — it's never loaded into app config, session, or
  any normal page, and it's never a plaintext file in the source tree.
- `challenge/.env` is gitignored — double-check `git status` before pushing
  to make sure it was never staged.
- **Do not export or share the built image or container** (`docker save`,
  `docker commit`, pushing it to a registry players can pull). The flag is
  passed as a Docker build arg, which means it's visible to anyone who can
  run `docker history --no-trunc` against the image, or inspect the build
  cache/host. This is fine for the intended setup — you build and host the
  container yourself, players only ever reach it over HTTP — but it is not
  safe to hand the image itself to anyone.
- Rebuild from a clean state before an event (`docker compose down && docker
  compose up --build -d`, from inside `challenge/`) to confirm there's no
  leftover state between runs.

## Running the automated tests

The test suite builds the flag from an environment variable too, so it
matches the same "no flag file in the source tree" model:

```bash
pip install -r challenge/requirements.txt pytest
CTF_FLAG='ARC{dead_air_vice_signal_996_52bb5c9b44ebd859}' python -m pytest tests/
```

## Verifying the solve path against a running container

```bash
cd challenge
cp .env.example .env   # set the real CTF_FLAG first
docker compose up --build -d
cd ..
pip install requests
python walkthrough/solve.py http://localhost:5000
```

This should print the flag you set in `challenge/.env`.
