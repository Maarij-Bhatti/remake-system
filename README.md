# Remake System

This system remakes a reference ad shot by shot for any brand and any format (Pixar-style 3D, realistic drama, UGC and more):
- the **brief** gives the words;
- the **reference** gives the cuts and the look;
- a **product kit** gives the product.

**Goal:** the output is a **99–100% match to the reference video, shot by shot**: same cuts, framing, timing, performance, captions, sound design and look. Only the brand and product are swapped in, along with the brief's script and any brief-specific changes.

You run it from Claude Code with `/remake`. Because the system is general, **you tell it the brand and product every time**; if you don't, it asks before doing anything else. It never spends Higgsfield credits until the approver OKs a quote.

This is a private repo. Claude Code reads the key rules from `CLAUDE.md`.

---

## What it does, step by step

1. **Asks for the brand and product** if they weren't given (names, Higgsfield elements, size and label rules), then **sets up the video folder** from the templates.
2. **Breaks down the reference** with rea-video, Part one only, all on this Mac.
3. **Writes the reference look card:** style, light, depth of field, skin, grade and sharpness.
4. **Plans shot by shot:** one shot of ours for every reference cut, with the brief's lines word for word. It locks one voice per character.
5. **Stops at the credit quote.** Nothing is generated until the approver says yes to that amount.
6. **Generates** the start frames (Nano Banana Pro) and clips (Seedance 2.5) at **480p**. Upscaling is off unless asked for, and quoted first.
7. **Runs the 13-point QC on every clip:**
   - product correct and **to scale** (against the real size in the product kit);
   - correct application and product consistency;
   - nothing physically impossible;
   - hands, faces and characters on model;
   - text, continuity and background;
   - words word for word;
   - **voice pitch against its lock**;
   - lip sync;
   - render look.

   A failed clip is reported with its fix and cost, and never retaken without an OK.
8. **Edits:** cuts snapped to whole frames, captions kept off the product label, ambience bed, no music unless the brief asks, -16 LUFS. Then it **re-checks lip sync**, which must be within ±1 frame.
9. **Builds the side-by-side HTML:** each reference shot next to ours.
10. **Reports**, opening with the file name, length, credits spent and the QC pass/fail count, then each failure with its fix and cost.

## Set up on the office Mac Mini (or any Mac)

Each person uses **their own** GitHub and Claude Code sign-ins. Everyone connects the **same shared Higgsfield account**; get its sign-in from the account owner. No keys or passwords go in this repo.

**1. Install Homebrew**, if it isn't there yet (from https://brew.sh). Then open a new Terminal.
```
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**2. Sign in to GitHub and clone the private repo.** Replace `<owner>` with the GitHub account that owns the repo.
```
brew install gh git
gh auth login          # choose GitHub.com → HTTPS → log in with a web browser
gh repo clone <owner>/remake-system ~/remake-system
```

**3. Run the one-step installer.** It installs:
- ffmpeg and Python 3.12;
- rea-video with its speech add-on;
- the local models, about 1 GB the first time;
- the package's own Python environment;
- the `/remake` command.

It spends no credits.
```
cd ~/remake-system
./install.sh
```

**4. Set this Mac's settings:** the approver, output folder and Higgsfield elements scope. The resolution is already 480p.
```
open -e ~/remake-system/config.yaml
```
Nothing else needs copying: product, character and location references are elements in the shared Higgsfield account (see "Product kits" below).

**5. Sign in to Claude Code and Higgsfield.**
```
brew install --cask claude-code    # or: npm install -g @anthropic-ai/claude-code
claude                             # then type /login and sign in with your own account
```
Connect Higgsfield to your Claude account: on claude.ai, open **Settings → Connectors → Higgsfield → Connect**, and sign in with the **shared team Higgsfield account**, not a personal one.

**6. Restart Claude Code and run it.**
```
cd ~/remake-system && claude
/remake <reference video> <brief: Notion link or file> <brand>/<product>
```

**To update later:**
```
cd ~/remake-system && git pull && ./install.sh
```

## Product kits: in the shared Higgsfield account

Brand and product references live as **elements in the shared Higgsfield account**: product images, characters, locations and voices. Every teammate sees the same ones; there are no Drive or Dropbox folders.

- **Images:** one element folder per brand. Name elements `<Brand> <Product> (locked)`, `back`, `open`, `texture`. Characters are `<Brand> <Video> <Character>`.
- **Text rules** (real size, scale check, label, cap and hand rules, application, claims): in the **description of the main product element**, plus the searchable properties `kit=product` and `height_in` / `height_cm`. Element descriptions hold up to 16,000 characters, so the rules travel with the images and every teammate reads the same version.
- **Template:** `brands/_TEMPLATE product kit.md` has the format.
- **Optional local copy:** `brands/<brand>/<product>.md`, git-ignored, for when Higgsfield can't be reached. Higgsfield stays the source of truth.

## What's in the repo

| Path | What |
|---|---|
| `CLAUDE.md` | Key rules that Claude Code reads automatically |
| `RULES.md` | Full standing rules: brief first, then reference; match the look in any format; length may differ; no music unless the brief says; 480p default; product and voice consistency; no credits without the approver's OK |
| `SYSTEM.md` | The run order, with commands |
| `install.sh` | One-step install and update |
| `config.example.yaml` → `config.yaml` | Per-machine settings: resolution 480p, approver, output folder, Higgsfield elements scope, optional local kit folder. `config.yaml` is not in git |
| `settings.yaml` | Team-wide: models, credit rates, QC thresholds; upscaling optional and off |
| `brands/_TEMPLATE product kit.md` | How to set up a product in the shared Higgsfield account: element names and folder, the text rules for the main element's description, searchable properties |
| `templates/` | Brief intake, look card, shot plan, `voices.json` (voice locks), QC table, batch README |
| `tools/` | Local tools, run as `tools/py tools/<name>.py`, or `tools\py.cmd tools\<name>.py` on Windows (see below) |
| `skill/SKILL.template.md` | The `/remake` command; `install.sh` writes it into `~/.claude/skills/remake/` |

### Tools

All of these run locally and none of them spends credits.

| Tool | Does |
|---|---|
| `new_project.sh` | Makes a video folder with the standard layout and the templates |
| `part_one_only.py` | Cuts rea-video's report to Part one and sets up the side-by-side HTML |
| `look_sharpness.py` | Sharpness reading: ours vs the reference at the same size |
| `credit_quote.py` | The Gate 1 quote; it only prints |
| `qc_strip.sh` | Frame strip of the part of a clip that will be used |
| `speech_to_text_words.py` | Words with times (SenseVoice); checks lines are word for word |
| `pitch.py`, `pitch_check.py` | Voice pitch per clip, checked against each character's locked pitch |
| `edit_cut.py` | The edit, with no lip-sync drift |
| `check_lipsync.py` | Sound vs picture per shot; passes within ±1 frame |
| `side_by_side_html.py` | Adds or refreshes a reference-vs-ours section in the HTML report |
| `rebrand_report.py` | Puts Phazor Media (`settings.yaml → report_brand`) on the HTML report: tab title, header, wordmark, footers and print footer, with no link to the breakdown tool. Runs automatically after `part_one_only.py` and `side_by_side_html.py` |

## Never in this repo

The `.gitignore` keeps all of these out:
- API keys, tokens and `.env` files;
- `config.yaml`;
- videos, frames, images and audio;
- reference ads and brief text;
- brand product kits (they live as elements in the shared Higgsfield account; only the blank template is in git);
- model weights (the installer fetches them).

## Troubleshooting

- **`rea-video` not found after install:** open a new Terminal and run `./install.sh` again.
- **"SenseVoice model missing":** run `rea-video asr <any video>` once, or `./install.sh` again.
- **No Higgsfield tools in Claude Code:** connect Higgsfield on claude.ai (step 5), then restart Claude Code.
- **`/remake` can't find a product's elements:** check that you connected the shared team account, not a personal one, and that the elements follow the names in `brands/_TEMPLATE product kit.md`.

## Credits

The reference breakdown uses [rea-video](https://github.com/JuneYaooo/rea-video) (Apache-2.0), installed unmodified. See `NOTICE`. Reports carry the Phazor Media name instead of rea-video's branding.
