# Shot-by-shot plan

One row per reference cut, in the reference's order.

| # | Ref timecode | Reference shows | Ours shows (our story) | Who is in frame | Line (brief, word for word) | Product in shot? | Start frame prompt | Clip prompt | Refs attached (masters, location, product, voice) | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | 4 |

**Prompt rules**
- Start each prompt with the look card's look line.
- Each speaker's line starts within the first second of the clip.
- One speaker per clip where possible. If two speak, name who speaks first and say the other's lips stay closed.
- Off-screen lines: say who is off-screen and that the on-screen character's lips stay closed.
- Product shots: attach the kit's elements, state the size and the hand rule, and say "label facing camera".
- Attach the character's locked voice reference (`voices.json`) as the audio reference.

**Gate 1 quote:** see `tools/credit_quote.py`. Write the total here, then stop until the approver OKs it.
