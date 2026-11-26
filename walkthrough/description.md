# Walkthrough Folder — VICE SIGNAL 99.6: DEAD AIR

> ⚠️ **Organizer-only.** Everything in this folder spoils the challenge,
> including the working exploit and the flag. Never share this folder, or
> anything in it, with players. Players only ever get `challenge/`
> (optionally just `challenge/description.md` and `challenge/hints.md`).

## What's in here

| File | What it is |
|---|---|
| `WALKTHROUGH.md` | The full, creative, step-by-step A-to-Z solve — written as an investigation narrative, not just a payload dump. Covers reconnaissance, the decoy input form, reading the diagnostics log, confirming SSTI, the deliberate "textbook `Popen` payload fails here" twist, and the final escalation that recovers the flag. |
| `WALKTHROUGH.pdf` | The same walkthrough, laid out as a styled, Vice-City-themed PDF — easier to read end to end, print, or hand to a co-organizer / judge who wants to verify the intended solve without running the exploit themselves. |
| `walkthrough_source.html` | The HTML/CSS source `WALKTHROUGH.pdf` is rendered from. Edit this (not the PDF directly) if the walkthrough content changes, then regenerate. |
| `solve.py` | A reference exploit script. Run it against a live deployment (`python solve.py http://localhost:5000`) to confirm the challenge is solvable and recover the flag programmatically. |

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
