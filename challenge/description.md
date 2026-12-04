# VICE SIGNAL 99.6 — DEAD AIR

**Category:** Web Exploitation
**Difficulty:** Medium
**Points:** 400
**Flag format:** `ARC{...}`

## Story

At 99.6 MHz, Vice City never sleeps.

But tonight, something has interrupted the signal.

The station is still online. The schedule is still running. The DJ is still
broadcasting. Yet the original transmission is gone.

Deep inside Leonida, the underground pirate station **Vice Signal 99.6** is
run by a fictional DJ known only as **Ghostwave**. The public site is still
up — player, schedule, message wall, all of it — but the real broadcast has
gone to dead air, and all that's left behind is a corrupted archive.

You've been hired as an independent digital investigator to figure out what
happened and recover the missing transmission.

## Objective

Investigate the Vice Signal 99.6 website, find the feature responsible for
the outage, exploit how it loads archived transmissions, and recover the one
real master transmission containing the flag.

## Difficulty Notes

This is a medium-difficulty challenge. There is no single obvious request
that solves it — you'll need to read the site carefully, find the right
feature, confirm how it behaves, and build an exploit from there. Nothing
here requires more than a browser and curl/Burp, but it does require
following the trail.

**Heads-up:** not everything shaped like `ARC{...}` is the flag. The station
is littered with look-alike placeholder tokens; only the real master
transmission counts. If a flag turned up without any real effort, it's a
decoy — keep digging.

## Submission

Submit the flag exactly as recovered, in the format `ARC{...}`.

See `hints.md` if you get stuck.
