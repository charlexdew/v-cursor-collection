# V Cursor Collection

Original V-shaped cursor artwork by **charlexdew**, released under the MIT license.

**[Website](https://charlexdew.github.io/v-cursor-collection/)** · **[Español](https://charlexdew.github.io/v-cursor-collection/?lang=es)**

Eight colors × three finishes plus **NAVI V Glass** (red and gold) = 25 downloadable KDE cursor themes. Rebuild NAVI with `python build_navi.py` and refresh previews with `python build_preview_bounds.py` (Pillow and rsvg-convert required). This repository contains the static showcase, original SVG preview frames, and the prebuilt single-theme 1.0.0 archives. Full theme artwork and MIT license are inside each archive; the original generator/build workspace is not included in this website repository.

## Languages

English and Spanish, selected through the header's **English / Español** menu. First visits use the browser language when supported; a manual selection is remembered locally. Share `?lang=en` or `?lang=es` to request a specific language. Package names and IDs stay unchanged.

## Run locally

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory .
# Open http://127.0.0.1:8765/
python3 verify_site.py
```

Plain HTML/CSS/JavaScript. No framework, build step, external fonts, analytics or paid services. GitHub Pages deploys from the root of `main`.

## Preview positioning

Large (144 px), actual-size (48 px), and state thumbnails (40 px) translate the
visible artwork into the center of fixed-size display slots. The original SVG
canvas size, tilt, paths, downloads, and pointer hotspots are unchanged. The
hover cursor still uses its original tip hotspot, not the preview translation.

`preview-bounds.json` contains one rendered-alpha envelope per state, unioned
across every animation frame and all 25 themes. Translation stays fixed during
animation and color/finish switching; the full envelope fits without clipping.
Bounds include all nonzero alpha at 4× raster resolution, including strokes and
antialiasing. Intentionally invisible edge-on flip frames add no bounds.

After changing SVG artwork or frame metadata, regenerate and verify:

```sh
# Generation/re-render check require Pillow and librsvg's rsvg-convert.
python3 build_preview_bounds.py
python3 build_preview_bounds.py --check
# Ordinary site verification requires Python + Node.js, not raster libraries.
python3 verify_site.py
```

Verification includes source-digest freshness, state coverage, all three display
scales, full-envelope containment, and frame-invariant translation tests.

## Install a cursor theme

Choose a variant on the website, download its `.tar.gz`, then use KDE System Settings → Colors & Themes → Cursors → Install from File. Select the installed theme and apply it. Each archive has exactly one root theme directory. Nothing is installed by visiting the website.

Verify downloads from a checkout with `sha256sum -c SHA256SUMS`.

## Compatibility and experimental animation

Native SVG support begins with Plasma 6.2. This release was tested on KWin 6.8.2 Wayland, not every desktop/application. One-shot morph holds use a zero-delay final frame, accepted by the tested KWin version but outside KDE's published animation schema. Future versions may behave differently. XCursor holding states use static final images; link, wait and progress remain animated. Glass is translucent artwork, not real background blur.

Website playback uses the actual source SVG frames and metadata delays. It is not a recording or verification of native KDE behavior. The hover preview is a static final-frame cursor, and playback respects reduced-motion preferences.

## Español

Colección de cursores originales en forma de V: ocho colores y tres acabados, más NAVI en rojo y dorado (solo cristal). Usa el selector **Español** de la web para ver los controles, las instrucciones de instalación y los avisos de compatibilidad traducidos. Los nombres de los archivos no cambian. Las animaciones que mantienen el fotograma final son experimentales; consulta el aviso de la web antes de instalar.

MIT © charlexdew. See [LICENSE](LICENSE).