# Build and Export Workflow (3-Version Deck Architecture)

## Variants (`tools/deck-build/deck_variants.py`)
- **`original`** (`src/web-deck-original/U10Zr_Metallic_Fuel_SFR.html`): Frozen baseline (READ-ONLY) → `docs/index.html` (`.../`) & single-QR `U10Zr_SFR_Web_Launcher.pdf` (plus `docs/original/index.html` alias).
- **`full`** (`src/web-deck-full/U10Zr_Metallic_Fuel_SFR_full.html`): Full Technical / Approfondita → `docs/full/index.html` (`.../full/`) & Dual Launcher Edition 01.
- **`streamlined`** (`src/web-deck-streamlined/U10Zr_Metallic_Fuel_SFR_streamlined.html`): Streamlined / Compatta (lighter live-speaking deck) → `docs/streamlined/index.html` (`.../streamlined/`) & Dual Launcher Edition 02.

## Commands
1. Review any variant directly in a browser by opening its HTML file (or via the root shortcuts `U10Zr_Metallic_Fuel_SFR_Original.lnk`, `U10Zr_Metallic_Fuel_SFR_Full.lnk`, `U10Zr_Metallic_Fuel_SFR_Streamlined.lnk`).
2. Build offline standalone HTML & GitHub Pages deploy (`docs/`, binding each variant's Slide 1 `.pdf-web-link` to its exact GitHub Pages URL):
   ```powershell
   py -3 tools/deck-build/build_standalone.py --variant full
   py -3 tools/deck-build/build_standalone.py --variant streamlined
   py -3 tools/deck-build/build_standalone.py --variant active
   ```
3. Export 16:9 (`1280×720`) smooth-scroll PDFs to `dist/`:
   ```powershell
   py -3 tools/deck-build/export_pdf.py --variant full
   py -3 tools/deck-build/export_pdf.py --variant streamlined
   py -3 tools/deck-build/export_pdf.py --variant active
   ```
   Outputs (each linking to its own GitHub Pages HTML version on Slide 1):
   - `dist/U10Zr_SFR_Rapallo_Full_Technical.pdf` → `https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/full/`
   - `dist/U10Zr_SFR_Rapallo_Streamlined.pdf` → `https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/streamlined/`
   - `dist/U10Zr_SFR_Rapallo_Original.pdf` → `https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/`
4. Regenerate clickable A4 Cover & QR Launcher PDFs (single `U10Zr_SFR_Web_Launcher.pdf` for Original at root `.../` + dual stacked Full `.../full/` & Compact `.../streamlined/` `U10Zr_SFR_Web_Launcher_Dual.pdf`):
   ```powershell
   py -3 tools/deck-build/export_launcher_pdf.py --mode both
   ```
5. Or run `publish.bat` (`publish.bat [active|full|streamlined|all]`) to execute steps 2–4 and optionally commit & push to GitHub.
