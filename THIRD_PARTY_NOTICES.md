# THIRD_PARTY_NOTICES — Third-Party Components and Licenses

> Original code and original content (story, setting, UI copy, original art, original audio) are
> licensed under the **MIT License**, Copyright (c) 2026 SukaKanger (see [LICENSE](LICENSE));
> third-party components keep their own licenses, itemized in [LICENSE-ASSETS.txt](LICENSE-ASSETS.txt).
> This file lists only third-party components actually bundled with or depended on by this release.
> Editor, tutorial and reference-project entries that are not shipped with this work are excluded.

---

## 1. Runtime base (bundled with the Ren'Py SDK)

| Component | License | Notes / license text |
|---|---|---|
| **Ren'Py** SDK core | MIT | Tom Rothamel (renpy.org). Used as the runtime base; engine source was not modified. Ren'Py attribution is built into the in-game about screen. |
| LGPL-derived SDK parts (chardet, FFmpeg/libav, Fribidi, libusb, Pygame_SDL2, etc.) | **GNU LGPL** | Taken from the Ren'Py SDK sources/binaries, redistributed unmodified; LGPL obligations (object files for relinking) apply on redistribution. |
| certifi (SDK third-party component) | **Mozilla Public License 2.0** | Bundled unmodified; MPL-2.0 entry is in the SDK license text. |
| Python 3.12 (bundled in the SDK) | PSF License | Distributed with Ren'Py. |

> License text: `renpy/LICENSE.txt` in the package; repository copy `docs/licenses/RenPy-SDK-LICENSE.txt`.
> The Ren'Py MIT terms, LGPL component list and full text, the certifi MPL-2.0 entry, and the rest of the
> bundled components (ANGLE BSD, aom BSD/AOM-PL, brotli MIT, bzip2, Freetype Zlib, harfbuzz MIT, etc.)
> are governed by that original text.
>
> Scope note: this project's own code and content are MIT; MPL-2.0 / LGPL bound only the listed
> third-party components. This repository is **not** dual-licensed under MIT and MPL/LGPL.

## 2. Bundled fonts

| Font | License | Copyright / source | License text |
|---|---|---|---|
| Noto Serif CJK SC (Bold / Light / Regular, `game/fonts/NotoSerifCJKsc-*.otf`) | **SIL Open Font License 1.1** | Copyright 2012 Google Inc.; Adobe co-developed | `game/fonts/OFL-NotoSerifCJK.txt`; repository copy `docs/licenses/OFL-1.1-NotoSerifCJK.txt` |
| Source Han Sans Lite (`game/fonts/SourceHanSansLite.ttf`) | **SIL Open Font License 1.1** | Adobe | Same OFL 1.1 text above |

## 3. Third-party music and audio

| Category | License | Ledger |
|---|---|---|
| BGM / UI sound effects / story placeholder SFX | CC0 1.0 (the third-party assets' own license) | `docs/audio_license_ledger.md`; `game/audio/` in the package |

> CC0 applies only to the third-party music/audio assets themselves; it does not place the project
> itself under CC0. The project's original parts are governed by the root LICENSE (MIT).

## 4. Acknowledgements (no code distributed; ideas only)

- **WebGAL** (OpenWebGAL), **VoidNovelEngine**, **Scratch**, **ComfyUI**, **inkle ink**,
  **Tavern of Spear / Wolf World**: referenced for interaction patterns, architecture ideas and
  gameplay concepts only. No source code was copied and no assets were distributed. If source files
  from these projects are introduced later, they will be marked under their original license
  (e.g. MPL-2.0) with the license text attached.

---

*Maintained with this work. Any new third-party dependency must be added to this list.*
*Last updated: 2026-12-01 (re-listed to match the VN4 runtime contents; editor/tutorial template
entries that are not shipped were removed; font names match the actual `game/fonts/` assets).*
