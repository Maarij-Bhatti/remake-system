# Remake System: rules for Claude Code

This repo remakes a reference ad shot by shot. Run it with `/remake`; the steps are in `SYSTEM.md` and the full rules in `RULES.md`.


**Goal:** the output is a **99–100% match to the reference video, shot by shot**: same cuts, framing, timing, performance, captions, sound design and look. Only the brand and product are swapped in, along with the brief's script and any brief-specific changes.

**Key rules**
0. **Brand and product are given every run.** This is a general system: never assume or reuse a brand. If the person running `/remake` hasn't said them, ask first, before any other step:
   - the brand and product names;
   - the Higgsfield element ids or names for the product (or images to make into elements, with the approver's OK);
   - the product details: real size, label and cap rules, how it's held, how it's applied, claims, if they aren't already in the main product element's description.
1. **Credits:**
   - **No Higgsfield credits without the approver's spelled-out OK** (`config.yaml → approver`).
   - Stop at the Gate 1 quote (`tools/credit_quote.py`).
   - Never retake a failed clip on your own, and never go over the approved amount.
2. **Brief first, then the reference.** The script is used word for word. Wherever the brief is silent, match the reference shot by shot: one cut of ours for every reference cut. Length may differ.
3. **Match the reference's render look in any format:** Pixar-style 3D, realistic drama, UGC or anything else.
4. **No music** unless the brief asks for it.
5. **480p by default.** Upscaling is optional, off by default, and quoted before any credits.
6. **Product consistency:**
   - The product always comes from its locked elements in the **shared Higgsfield account**. Text rules are in the main product element's description (`elements_get`). Never generate the product from text alone.
   - Check its real size and scale against a hand and a face in QC.
   - Where the brief gives a product size or texture, the brief wins.
7. **Voice consistency:** one locked voice per character (`voices.json`). Check pitch with `tools/pitch_check.py`.
8. **QC before the edit:** the 13-point per-clip QC (`templates/qc-table.md`). The cut must be within ±1 frame of lip sync (`tools/check_lipsync.py`).
9. **Reports open with:** file name, length, credits spent, QC pass/fail count.
10. **rea-video:**
    - Use Part one only.
    - Never run its `plan`, `remake`, `remake-run`, `drive`, `code-remake` or `assemble` steps.
    - Never edit its repo.
11. **Tools:** run them as `tools/py tools/<name>.py` (on Windows, `tools\py.cmd tools\<name>.py`). Settings live in `config.yaml` (per machine, not in git) and `settings.yaml` (team-wide).
12. **Higgsfield:** the whole team uses one shared account. Characters, locations, products and voices are reused from its elements. Ask before creating or editing elements there; it changes them for everyone.
13. **Never commit** keys, `.env` files, `config.yaml`, media (video, frames, audio), reference ads, brief text, brand product kits or model weights. Keep the repo brand-agnostic: no brand or product names.
14. **Repo:** private, under the owner's account, with no collaborators unless the owner adds them.
