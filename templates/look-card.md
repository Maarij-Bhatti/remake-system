# Reference look card

Every start-frame and clip prompt is written against this card.

- **Format and style:** live action / AI-realistic drama / Pixar-style 3D / 2D / UGC / motion graphics.
- **Technical:** resolution, fps, bitrate (`ffprobe`). Sharpness on 2–3 close-ups (`tools/look_sharpness.py 480 854 ref.mp4@t`).
- **Light:** time of day, key direction, rim or back light, contrast, practical lights in frame.
- **Lens:** depth of field, focal length per shot size.
- **Skin and surfaces:** glossy or matte, texture, pores and wrinkles, age read.
- **Grade:** warm or cool, saturation, film look.
- **Stills:** 2–3 reference stills saved next to this card.
- **Prompt look line:** one sentence to paste into every prompt, e.g. "golden-hour backlight, warm rim light, shallow depth of field, glossy natural skin, warm grade".
- **Resolution to generate at:** from `settings.yaml`, or the gap to the reference stated at Gate 1.
