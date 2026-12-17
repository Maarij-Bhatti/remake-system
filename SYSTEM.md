# Remake System: run order

**Goal:** the output is a **99–100% match to the reference video, shot by shot**: same cuts, framing, timing, performance, captions, sound design and look. Only the brand and product are swapped in, along with the brief's script and any brief-specific changes.

**Inputs**
- A reference video.
- A brief (Notion page or file).
- A product kit from `brands/`.

**Output**
- A cut that follows the reference shot by shot, with the brief's script.
- A Part one breakdown with a side-by-side HTML report.
- A README with credits and the 13-point QC.

`RULES.md` applies at every step. `$SYS` is this folder, and `$V` is the video folder; if none is given, use a new folder under `config.yaml → output_folder`. Every tool runs through `"$SYS/tools/py"`, the package's own Python, isolated. Per-machine settings (resolution, approver, output folder, brands folder, Higgsfield workspace) are in `config.yaml`; team-wide ones are in `settings.yaml`.

## 0. Set up

**Brand and product are given every run.** This is a general system: never assume or reuse a brand. If the person running `/remake` hasn't said them, ask first, before any other step:
- the brand and product names;
- the Higgsfield element ids or names for the product (or images to make into elements, with the approver's OK);
- the product details: real size, label and cap rules, how it's held, how it's applied, claims, if they aren't already in the main product element's description.

```
"$SYS/tools/new_project.sh" "$V"     # folders + templates; copies the reference to $V/ref.mp4 yourself
```

- Fill in `brief-intake.md` from the brief first (rule 1).
- **Load the product kit from the shared Higgsfield account** (scope: `config.yaml → higgsfield_elements_scope`):
  - Run `elements_search` with the brand name, or in the brand's element folder, to find `<Brand> <Product> (locked)`, `back`, `open` and `texture`.
  - Run `elements_get` on the main element. Its **description is the kit's text rules** (size, scale, label, hands, application, claims), and its properties include `height_in` / `height_cm`.
  - Use only elements with status `completed`, preferably review status `approved`.
- If the brief disagrees with the element description (size, texture), the brief wins for this video. Note it in the README and ask the approver before editing the shared element.
- If the product has no elements yet, follow `brands/_TEMPLATE product kit.md` and ask the approver for the photos and facts. Creating elements costs no credits, but it changes the shared account, so ask first.
- Only if Higgsfield can't be reached, read the local fallback at `brands_dir/<brand>/<product>.md`.

## 1. Reference breakdown: rea-video Part one only (runs locally)

Run in `$V`:

```
rea-video --help && rea-video memory
rea-video survey ref.mp4 -o rea-breakdown            # look at the images, answer `waiting`, rerun until status: done
rea-video decompose ref.mp4 -o rea-breakdown --lang en --ocr-lang en
rea-video summary rea-breakdown/breakdown.json
rea-video review rea-breakdown                       # look at every high-priority shot, fill review_answers.json
rea-video apply-review rea-breakdown --by claude
rea-video summary rea-breakdown/breakdown.json
cd rea-breakdown && "$SYS/tools/py" "$SYS/tools/part_one_only.py"
```

- Follow rea-video's own self-check list: storyboard and audio, low-confidence shots (`rea-video tiles`), cast, sound stems, packaging.
- Never run rea-video's `plan`, `remake`, `remake-run`, `drive`, `code-remake` or `assemble`. That is the Part two we drop.
- Never edit the rea-video repo.

**Local models it uses:**
- UVR-MDX and BandIt for stem separation.
- SenseVoice and silero VAD for speech to text.
- pyannote and CAM++ for speakers.
- RapidOCR for on-screen text.
- YuNet for faces.
- OpenCV and ffmpeg.

There is no cloud VLM: Claude does the visual review.

## 2. Reference look card

- Fill in `look-card.md`.
- Measure sharpness with `tools/look_sharpness.py`.
- Its one-sentence look line goes into every prompt (rule 5).

## 3. Shot-by-shot plan

- Fill in `shot-plan.md` with one row per reference cut, in the same order.
- Lines come from the brief word for word; framing comes from the reference wherever the brief is silent.
- Mark product shots, then apply the product kit: refs, size, hand rule, label to camera.
- **Lock voices:** one Higgsfield voice reference per character, entered in `voices.json`.
  - Measure each approved sample with `tools/pitch.py` and write the result in as `locked_hz`.
  - Add the tone, e.g. "calm, low; never shouting".
- Write the start-frame and clip prompts using the rules in the template.

## 4. GATE 1: quote and hard stop

- Check the live rates first with Higgsfield `estimate_image_cost` and `estimate_video_cost` (both free).
- Fill in a `quote.json` and run `"$SYS/tools/py" "$SYS/tools/credit_quote.py" quote.json`.
- Send the approver (`config.yaml → approver`):
  - the plan (shots, refs, prompts);
  - the resolution, from `config.yaml → resolution_default` (480p); upscaling is an optional extra, off unless asked for, quoted separately;
  - the total.
- **STOP.** Generate nothing until they give a spelled-out OK to that amount. A bare "yes" relayed without context is not an OK; ask again.

## 5. Generate (only after the OK, within the approved amount, in `config.yaml → higgsfield_workspace`)

1. **Masters, if new:** character sheets and a location still. Once the approver approves them, save each as an element in the shared account (`<Brand> <Video> <Character>`, review status approved) so every teammate reuses the same ones. Every shot uses them.
2. **Start frames:** Nano Banana Pro 1K, 9:16, with the masters, location and product kit refs attached.
   - Look at every frame against QC points 1, 3, 5, 6 and 9 before using it.
   - A frame retake costs 2 credits. Stay inside the budget, or ask.
3. **Clips:** Seedance 2.5 `omni_reference`, with `start_image`, `image_references` (masters and product) and `audio_references` (the character's locked voice).
4. **Download everything:** clips go to `clips/`; record every job id in the README.

## 6. Per-clip QC (before the edit)

For each clip, run:

```
"$SYS/tools/qc_strip.sh" clips/P01.mp4 <in> <out> qc/P01.jpg     # look at it: points 1-9, 13
"$SYS/tools/py" "$SYS/tools/speech_to_text_words.py" clips/*.mp4   # point 10, word for word
"$SYS/tools/py" "$SYS/tools/pitch_check.py" voices.json clips              # point 11, pitch vs lock
```

- Also check point 11 by eye: the right mouth moves, and an off-screen speaker's on-screen partner keeps their lips closed.
- Check scale against the kit's real size and its hand and face ratios.
- Fill in `qc-table.md`.
- Each FAIL gets its fix and cost. **Do not retake**; it goes to the approver.

## 7. Edit

- Write `edit/plan.json`: one shot per reference cut, with in and out around the line, captions per the brief, and caption heights chosen to keep off the label.
- Add a bed taken from quiet stretches of our own clips.

```
"$SYS/tools/py" "$SYS/tools/edit_cut.py" clips edit "<FINAL name>.mp4"
"$SYS/tools/py" "$SYS/tools/check_lipsync.py" "<FINAL name>.mp4" clips edit/sync_edl.json   # every shot within ±42 ms
```

- No music unless the brief says so.
- Loudness at -16 LUFS.
- Look at a frame strip of the cut to check caption placement.

## 8. Side-by-side report

- Write `edit/sbs.json`, one row per shot. Use the reference frame from `ref.mp4@<mid>` and ours from `<cut>.mp4@<mid>`, with the status, line and QC note.
- Run it from `rea-breakdown/`:

```
"$SYS/tools/py" "$SYS/tools/side_by_side_html.py" ../edit/sbs.json
```

- Refresh it after the plan, after the frames, after the clips and after the cut. Each batch keeps its own section id.

## 9. Report (GATE 3)

- Fill in `batch-readme.md`: credits checked against Higgsfield `transactions`, jobs, cut list, lip sync, pitch, the QC table, and FAIL fixes with costs.
- Reply to the approver opening with: **file name, length, credits spent, QC pass/fail count**. Then give what failed, and the fix and cost of each.
