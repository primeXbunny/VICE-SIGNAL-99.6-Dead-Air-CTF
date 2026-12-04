# Walkthrough Folder — VICE SIGNAL 99.6: DEAD AIR

> ⚠️ **Organizer-only.** Everything in this folder spoils the challenge,
> including the working exploit and the flag. Never share this folder, or
> anything in it, with players. Players only ever get `challenge/`
> (optionally just `challenge/description.md` and `challenge/hints.md`).

## What's in here

| File | What it is |
|---|---|
| `WALKTHROUGH.md` | The full, creative, step-by-step A-to-Z solve (organizer answer key, includes the real flag) — written as an investigation narrative. Covers reconnaissance, the decoy input form, reading the diagnostics log, confirming the path-traversal / arbitrary file read in the archive player, the deliberate "the obvious flag path is a decoy" twist, reading the app source to find the hidden vault path, and recovering the real flag. Also catalogs every planted decoy. |
| `WALKTHROUGH.pdf` | A **player-facing** styled, Vice-City-themed PDF that any normal player can follow end to end to solve the challenge. It does **not** print the real flag (shows a `<random>` placeholder), so it is safe to hand to players if you choose to run a guided event. |
| `walkthrough_source.html` | The HTML/CSS source `WALKTHROUGH.pdf` is rendered from. Edit this (not the PDF directly) if the walkthrough content changes, then regenerate. |
| `MANUAL_TESTING.md` | Organizer/QA checklist (includes the real flag): setup, the full intended solve by hand, every planted trap, and a pass/fail list to confirm the challenge is solvable and leaks nothing early. |
| `solve.py` | A reference exploit script. Run it against a live deployment (`python solve.py http://localhost:5000`) to confirm the challenge is solvable and recover the real flag programmatically (reads the app source, parses the vault path, reads the flag). |

### Regenerating the PDF

If you edit `WALKTHROUGH.md` or `walkthrough_source.html`, regenerate the PDF
with a headless browser (any Chromium-based `page.pdf()` call works, e.g.
Playwright):

```js
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + require('path').resolve('walkthrough_source.html'));
  await page.pdf({
    path: 'WALKTHROUGH.pdf',
    printBackground: true,
    width: '850px',
    height: '1100px',
    margin: { top: '0px', bottom: '0px', left: '0px', right: '0px' },
  });
  await browser.close();
})();
```

## Why this exists

This folder is the organizer's answer key — useful for:

- **Verification** before an event: confirm the deployed challenge is
  solvable exactly as intended, end to end, after every rebuild.
- **Judging / scoring support**: if a participant's writeup needs checking
  against the intended path, this is the reference.
- **Onboarding co-organizers**: anyone helping run the event can read
  `WALKTHROUGH.pdf` without needing to re-derive the exploit themselves.

## Keeping it safe

- This folder (and the repository as a whole, if private) should stay out
  of anything handed to players.
- The flag shown in `WALKTHROUGH.md` / `WALKTHROUGH.pdf` is only correct for
  the specific `CTF_FLAG` value set in `challenge/.env` at build time — if
  you change the flag before an event, regenerate the PDF so it doesn't
  show a stale value.
