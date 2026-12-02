# AI-first bed and console experiment, 2 December 2026

Records how the three tilted bed states and the three Management poses were
regenerated and registered after the project made AI generation its production
route for artwork (see artwork rules 7 and 9 in `AGENTS.md`, and issues #27 and
#37). The shipped results live under `src/play/content/presentation/assets/`;
their catalogue entries hold the exact prompts, models and settings, and the
full-resolution pre-matte masters are in `docs/art/production/sources/`.

- `register_bed.py` keys a generated bed off its green field, scales it so its
  area matches the rest-state bed, and pins the planted foot to the rest-state
  pivot. Registration is scale and translation only; the generator supplies the
  tilt.
- `polish_console.py` keys a generated Management pose, registers its console to
  the rest pose's console, and pastes the rest pose's box and plinth over it so
  the fixed furniture is identical in every pose.
- `bed-rest-flat.png` and `mgmt-*-flat.png` are the flattened references that
  were sent to the generator.
- `compare-*.png` and `zoom-polished.png` are the comparison sheets used to
  choose between models and variants.

What the comparison found: GPT Image 2 held the character and console far better
than Nano Banana Pro or Seedream 5.5 for these edits; Nano Banana Pro barely
changed the console. Prompts alone could not make the console identical, which
is why the final step is a composite. Rejected variants and the intermediate
files are kept locally and are not committed.
