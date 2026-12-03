# Dot Matrix Keychain

A browser tool for designing laser-cut, dot-matrix style acrylic keychains, made at [Maker's Asylum](https://makersasylum.com).

Type up to two lines of text and it lays them out on a 5×7 or 7×9 dot grid, previews the finished keychain in 2D and 3D, and exports laser-ready DXF and SVG files for three stacked acrylic plates.

**Use it online:** https://makersasylumindia.github.io/dot-matrix-keychain/

**New here?** Press **How to use** in the tool's header, or open the guide directly: https://makersasylumindia.github.io/dot-matrix-keychain/#help

![The keychain under the 3D preview's spotlight](docs/images/3d-spotlight.png)

## How the keychain is built

Three 3 mm acrylic plates are bolted together:

| Layer | Material | What the laser does |
|---|---|---|
| Top | Clear acrylic | Cuts the outline and 4 corner holes. Engraves the Maker's Asylum symbol, mirrored, then the plate is flipped left to right so the logo sits on its lower face. |
| Middle | Opaque acrylic (black works well) | Cuts the dots that make up each letter, raster engraves the rest of every character's dot grid, cuts the outline and holes. |
| Bottom | Translucent fluorescent acrylic | Cuts the outline and holes. Engraves `MAKE\|BREAK\|CREATE` and `makersasylum.com` mirrored on the face that touches the middle plate, so they read correctly from the back. |

Light passes through the cut dots and picks up the colour of the bottom plate, so the letters glow.

### Hardware

- 2 × M3 × 12 socket head screws with M3 nuts, or 2 × M3 Chicago screws with a 9 mm barrel, through the top-right and bottom-left holes (3.2 mm)
- 1 × 25 mm split ring through the top-left or bottom-right hole (3 mm)

### Default dimensions

| | 5×7 caps (max 10 characters) | 7×9 (max 8 characters) |
|---|---|---|
| Dot pitch / dot size | 1.41 mm / 1.06 mm | 1.41 mm / 1.06 mm |
| Character height | 9.5 mm | 12.3 mm |
| Single line | 19.5 mm tall | 22.3 mm tall |
| Double line (2-dot line gap) | 32.2 mm tall | 37.9 mm tall |
| Width | 8.6 mm + text + 16 mm logo zone + 8.6 mm | same |

Height is the character rows × pitch plus a 5 mm margin top and bottom. Width grows with the longest line. All of these can be changed in the tool.

## Laser files

Each export has one DXF and one SVG per plate, plus `all-plates` with the three stacked 5 mm apart. Units are millimetres.

| DXF layer | Colour | Operation |
|---|---|---|
| `ENGRAVE` | Yellow | Fill / raster engrave |
| `CUT_DOTS` | Red | Cut (middle plate) |
| `HOLES` | Green | Cut |
| `OUTLINE` | Blue | Cut, last |

Sample exports are in [`examples/`](examples/).

**Gotcha:** at the default 75% dot size there is only about 0.35 mm of acrylic between dots. Do a test cut first. If the strips between dots melt or break, lower the dot size to 60–65%.

## Run it on your own computer (Linux)

```bash
git clone https://github.com/MakersAsylumIndia/dot-matrix-keychain.git
cd dot-matrix-keychain
./install_launcher.sh      # adds "Dot Matrix Keychain" to your app menu and Desktop
```

The launcher runs `start_dashboard.sh`, which starts `dashboard_server.py` on `http://127.0.0.1:8766/` and opens your browser. The server stops by itself, and its terminal window closes, once you close the dashboard tab. Everything works offline: three.js is included in `vendor/`.

Without the launcher, any static web server works, for example `python3 -m http.server` in this folder.

## Files

| Path | What it is |
|---|---|
| `index.html` | The whole tool: one self-contained page |
| `dashboard_server.py`, `start_dashboard.sh`, `install_launcher.sh` | Local launcher |
| `vendor/` | three.js r128 and OrbitControls (MIT, see `vendor/three.js-LICENSE.txt`) |
| `assets/` | Launcher icon |
| `examples/` | Sample DXF/SVG exports |
| `docs/build-log.pdf` | How the project was designed, step by step |
| `docs/images/` | Screenshots |

## License

Code and design files: [GPL-3.0](LICENSE).

The Maker's Asylum name, logo and tagline are trademarks of Maker's Asylum and are not covered by the license. If you make your own version, swap in your own branding.

© 2026 Maker's Asylum
