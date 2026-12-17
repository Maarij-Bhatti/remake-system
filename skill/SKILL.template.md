---
name: remake
description: Remake a reference ad shot by shot for any brand and format (Pixar 3D, realistic drama, UGC…) from a reference video + brief + brand product kit. Runs rea-video Part one, reference look card, shot plan with voice locks, a credit quote with a hard stop for the approver's OK, generation, 13-point per-clip QC, edit with lip-sync check, side-by-side HTML report. Use for /remake or when asked to remake/recreate a reference video.
---

# /remake

The system is installed at `__SYS__` (`$SYS`). This file was written by `install.sh`.

**Before doing anything, read these in full:**
- `$SYS/RULES.md`
- `$SYS/SYSTEM.md`
- `$SYS/settings.yaml`
- `$SYS/config.yaml`
- the product kit named in the arguments, **from the shared Higgsfield account**: `elements_search` for `<Brand> <Product>`, then `elements_get` on the main `(locked)` element. Its description holds the text rules. Use `<brands_dir>/<brand>/<product>.md` only if Higgsfield can't be reached.

Then follow `SYSTEM.md` step by step.

**Arguments:** `<reference video> <brief link or file> <brand>/<product> [video folder]`.

**Goal:** the output is a **99–100% match to the reference video, shot by shot**: same cuts, framing, timing, performance, captions, sound design and look. Only the brand and product are swapped in, along with the brief's script and any brief-specific changes.

**Brand and product are given every run.** This is a general system: never assume or reuse a brand. If the person running `/remake` hasn't said them, ask first, before any other step:
- the brand and product names;
- the Higgsfield element ids or names for the product (or images to make into elements, with the approver's OK);
- the product details: real size, label and cap rules, how it's held, how it's applied, claims, if they aren't already in the main product element's description.

If the reference video or brief is missing, ask for it too.

**Hard rules, repeated here so they can't be missed:**
- **Credits:**
  - Spend no credits before Gate 1.
  - At Gate 1, show the quote from `tools/credit_quote.py`, then stop.
  - Generate only after the approver (`config.yaml → approver`) gives a spelled-out OK to that amount.
  - Never retake a failed clip on your own, and never go over the approved amount.
  - Upscaling is off by default; quote it and ask first.
- **Resolution:** generate at `config.yaml → resolution_default` (480p) unless told otherwise.
- **Brief first:** the brief comes before the reference, and its words are used word for word.
- **Reference look:** match the reference's look in any format. Length may differ.
- **Music:** none, unless the brief asks for it.
- **Product:** the product always comes from the kit's locked references, and its real size and scale are checked against the kit. Where the brief gives a size, the brief wins.
- **Voices:** one locked voice per character, checked with `tools/pitch_check.py`.
- **rea-video:** never edit the rea-video repo or skill. Use Part one only.
- **Python:** run tools with `$SYS/tools/py <tool>.py`.
- **Reports:** open with the file name, length, credits spent and the QC pass/fail count.
