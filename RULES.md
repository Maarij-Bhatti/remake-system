# Standing rules (apply to every video, every brand, every format)

1. **The brief comes first.**
   - The script is used word for word.
   - The brief sets the caption style, music (or no music), hold times and any SFX it names.
   - Where the brief and the reference disagree, the brief wins.
2. **The reference comes second.** Wherever the brief is silent, match the reference: shot count, framing, who is in frame, cut points, pacing, captions and look.
3. **Shot by shot.** Every reference cut gets a cut of ours at the same place in the story, rewritten for our script.
   - Ours may run longer or shorter where the brief's lines are longer or shorter. Length may differ; the order of cuts may not.
4. **No music** unless the brief asks for it.
5. **Match the reference's render quality and look in any format.**
   - This covers Pixar-style 3D, realistic drama, UGC, motion graphics or anything else.
   - The reference sets the resolution target, style, skin and surface detail, light (time of day, key direction, rim light), depth of field and grade.
   - Prompts describe the reference look card, not a generic look.
6. **Brand- and format-agnostic.**
   - Nothing is tied to one ad.
   - The brand comes from a product kit in `brands/`.
   - The look comes from the reference.
   - The words come from the brief.
7. **Product consistency.** The product is never generated from text alone.
   - Every shot that shows the product gets the kit's locked reference images or elements.
   - The kit's real size, label, cap and hand rules are checked in QC (points 1–3), scale included.
   - Where a brief gives a product size or texture, the brief wins for that video. The shared element is only changed after the approver OKs it.
   - The kit lives in the shared Higgsfield account: the product elements' images, plus the text rules in the main element's description.
8. **Voice consistency.**
   - Each character has one locked voice reference and a locked pitch, used for every line.
   - Every clip's pitch is checked against the lock (QC point 11, `tools/pitch_check.py`).
9. **No credits without the approver's spelled-out OK** (`config.yaml → approver`).
   - Before any generation they see the quote (`tools/credit_quote.py`) and say yes to that amount.
   - A failed clip is reported with its fix and cost, never retaken on our own.
   - Going over an approved budget needs a new OK.
9b. **Resolution:** generate at 480p by default (`config.yaml`). Upscaling is optional, off by default, and quoted before any credits.
10. **Check before calling it done.** Before a cut is shown as done:
    - lip sync is within ±1 frame (`tools/check_lipsync.py`);
    - every line is word for word (speech to text);
    - the look is compared to the reference;
    - the 13-point QC table is filled in.
11. **Report format.** Open every report with the result:
    - file name and length;
    - credits spent;
    - QC pass and fail count.
    Then give what failed and what each fix costs.
