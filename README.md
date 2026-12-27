# Story Collage

Collagen für Instagram-Storys (9:16) aus 2, 3 oder 4 Fotos und Videos, als MP4 oder JPG.
Alles läuft im Browser, es werden keine Dateien hochgeladen.

- `index.html`: fertige App, wird von GitHub Pages ausgeliefert. Nicht direkt bearbeiten.
- `src/index.html`: Quelltext. Nach Änderungen `python3 src/build.py` ausführen.

Verwendet [Mediabunny](https://mediabunny.dev) 1.66.0 und `@mediabunny/aac-encoder` 1.66.0 (MPL-2.0) sowie den HEVC-Decoder
[`@hevcjs/core`](https://github.com/lid-labs/hevc.js) 1.9.3 (MIT). Lizenztexte in `licenses/`.
