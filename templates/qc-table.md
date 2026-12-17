# Per-clip QC (13 points)

Fill this in for every clip before it goes into the edit, and again on the cut.

**Key:** ✅ pass · ⚠ note, not a fail · ❌ fail · — not in this shot.

| Check | Fails when | C1 | C2 | … |
|---|---|---|---|---|
| 1 Product correct | Wrong product; garbled label; **wrong scale vs hand or face (against the kit's real size)**; wrong cap, pump or applicator vs the kit | | | |
| 2 Applied correctly | Wrong amount, place or texture vs the kit | | | |
| 3 Product consistent | Product, label, cap or size changes between shots | | | |
| 4 Physically possible | Walks through objects; floats; grip with no hold; limbs bend wrongly | | | |
| 5 Hands and fingers | Extra or missing fingers; hands fuse with the product or props | | | |
| 6 Characters on model | Face, hair or outfit drifts from the master | | | |
| 7 Text and labels | On-screen text, labels or signs garbled | | | |
| 8 Continuity | Props, hand used, light or time of day jump across a cut | | | |
| 9 Background stable | People or objects appear; location changes (e.g. house color or material changes) | | | |
| 10 Words | Speech-to-text isn't word for word with the brief | | | |
| 11 Voice | Pitch off the character's lock by more than 3 semitones (`pitch_check.py`); tone wrong (shouting); wrong mouth moves | | | |
| 12 Lip sync | Off by more than ±1 frame (`check_lipsync.py`) | | | |
| 13 Render look | Resolution, light, depth of field, skin or grade off the look card | | | |
| **Verdict** | | | | |

Every FAIL gets: what's wrong, the fix, and its credit cost. Nothing is retaken without the approver's OK.

Small issues that a trim hides are marked PASS with a note.
