# Product kit template (lives in Higgsfield, not in files)

Every teammate signs in to the **same shared Higgsfield account**, so the product kit lives there as Higgsfield elements, and everyone sees the same ones. There are no Drive or Dropbox folders.

**Note:** `<Brand>` and `<Product>` below are placeholders. Never commit real brand names to this repo.

## 1. Elements to create (in the shared account)

Put them in an element folder named `<Brand>`. Use these names so `/remake` can find them with `elements_search`:

| Element display name | Category | What it holds |
|---|---|---|
| `<Brand> <Product> (locked)` | prop | **Main product element:** front-view photos. Its **description holds the text rules (section 2)** |
| `<Brand> <Product> back` | prop | Back label |
| `<Brand> <Product> open` | prop | Cap off, pump or applicator |
| `<Brand> <Product> texture` | prop | Product on skin or in use |
| `<Brand> <Video> <Character>` | character | Approved character masters, one per character, per video or reused across videos |
| `<Brand> <Video> <Location>` | environment | Approved location stills |

- Mark approved elements with review status **approved**.
- `/remake` only uses elements with status `completed`, preferably approved ones.
- Voices live in the same account: use one saved voice per character, and write its id in the video's `voices.json`.

## 2. Text rules: paste this into the main product element's description

Higgsfield element descriptions hold up to 16,000 characters, so the rules travel with the images.

```
PRODUCT: <Brand> <Product>, <volume>.
SIZE: <height> in (<cm> cm) tall incl. cap, <width> wide. Source: <brief / product page / measured>, <date>.
SCALE CHECK: about <ratio> of an adult hand length; always <shorter/longer> than the hand; about <ratio> of face height.
PACKAGING: <colors, materials>. Label text exactly as printed: <...>.
OPEN / IN USE: <cap, pump, applicator>. Never <wrong variants>.
HANDS: held by <body/cap>; <one per hand>; who holds it is set by the script.
APPLICATION: <amount>, <where>, <how>. Texture: <...>. Fails: <drips, wrong color, ...>.
CLAIMS: say <...>. Never say <...>.
KNOWN RENDER FAILURES: <e.g. garbled brand name, oversized product>.
```

Also set these **element properties**, which can be searched:
- `kit = product`
- `height_in = <n>`
- `height_cm = <n>`

## 3. When a brief disagrees with the kit

The brief wins for its own video. For example, a brief may give a different size or texture.

- Write the difference in that video's README.
- If the brief is right for the product in general, update the element description. Ask the approver first, because the change applies to everyone on the shared account.

## Local fallback (optional)

If someone can't reach Higgsfield, a copy of the rules can sit in `brands/<brand>/<product>.md` on that Mac. That copy is ignored by git and never shared. Higgsfield stays the source of truth.
