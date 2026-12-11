# dd-ep01 reel engine (snapshot)

Source snapshot of `D:\dd-reels`, adapted from the HYROX v2 reel engine. It is not self-contained: fonts, the YuNet face model, ffmpeg and headless Chrome live in `D:\dd-reels` (and `assets/`), and the raw footage in `D:\dd`.

Run order per reel (`run_all.sh R07`): `plans.py` -> `faces.py` -> `base.py` (picture) -> `mix.py` (voice only) -> `render.mjs` (overlay) -> then `loud.py` for -14 LUFS.

- `edl.py`: 21 topics + R00 recap, as phrase-anchored cuts
- `plans_reels.py`, `plans_reels2.py`: per-reel shots, graphics, captions
- `overlay.html`: graphics and captions; every element uses the soft rise-in (`RIN`)
- `base.py`: `CLEAN = True` turns off the navy grade/vignette, shake, punch and flash
- `mix.py`: `NO_SFX = True`
