# Slide Layout & Typography Rules (Ferraris Slide 4 + Final Deck Standard)

- **Canvas:** Fixed `1280×720 px` (`16:9`), scaled responsively in browser via `.deck-stage { flex: 0 0 auto; }` + `scaleStage()` (`resize`, `orientationchange`, `fullscreenchange`) in `deck.js` without flex shrinking/clipping on narrow viewports `< 1280px`, stacked 1:1 in `?export=pdf`.
- **Unified Background (Slides 1–14):** Deep nuclear-navy `#0B2545 → #164478` radial gradient with `40px` architectural coordinate grid, subtle `#E05A00` / `#2563EB` glows, and hexagonal lattice watermark.
- **Elevated Plates:** `.figure-card` frames stay pure `#FFFFFF` so white-background SEM micrographs and scientific plots integrate seamlessly; text cards, KPIs, and tables use soft off-white (`linear-gradient(180deg, #FFFFFF 0%, #F3F6FA 100%)`, `#F6F8FC` in PDF) to reduce projector glare.
- **Strict 3-Row CSS Grid (Slides 2–14):** `grid-template-rows: auto minmax(0, 1fr) auto;` with `overflow: hidden` and `padding: 5px; margin: -5px;` on `.slide-body` (reset to `0` in print/PDF) and `grid-template-rows: minmax(0, 1fr)` on `.split-grid`, `.dual-visual`, `.cols-3` (zero clipped captions, zero header/footer overlaps, full `-3px` hover lift & semantic glow without edge clipping).
- **Sharp Technical Geometry:** `border-radius: 0–2px` everywhere (rounded pill badges forbidden), including `rx="2"` in all inline/source SVG schematics (`s03`, `s05`, `s08`, `s12`).
- **Single Source of Truth:** `src/web-deck/U10Zr_Metallic_Fuel_SFR.html` is the locked single source of truth for slide copy, inline SVGs, and layout, synchronized with `content/data-tables.json`, `content/sources.md`, and `content/bibliography.md`.
- **Slide 1 (Cover):** Course title, `assets/branding/polito_logo_2021_white.png` (top-right, transparent white PNG on dark navy), title, sodium-orange rule, subtitle, 4 sharp tags, `Davide Rapallo • Matricola s324486 (s324486@studenti.polito.it)`, `Oklo Inc. (Simulated Case Study)`.
- **Slides 2–14 Header & Footer:**
  - Header bar: `U-10Zr Metallic Fuel for Sodium Fast Reactors` (left, **no** `text-transform: uppercase` so `Zr` keeps lowercase `r`) + theme-reactive section tag (right, steel-blue default ↔ sodium-amber `theme--amber` ↔ engineering-green `theme--green`, **no** progressive `1.–13.` numbers) + single-sentence takeaway below.
  - Footer: `assets/branding/polito_logo_2021_white.png` (transparent white PNG on dark navy, zero white pill/plate) + `Davide Rapallo – s324486@studenti.polito.it` (left) | `Oklo Inc. (Simulated Case Study)` + optional Step-Build dots + `Slide X / 14` (right, `11px`).
  - Navigation: keyboard-only (`ArrowRight`/`ArrowDown`/`Space`/`PageDown`, `ArrowLeft`/`ArrowUp`/`PageUp`, `Shift+ArrowLeft` skip slide, `Home`/`End`, `S` Step-Build toggle, `A` reveal all steps, `T`/`Shift+T` 10-Min Presenter Timer HUD & reset, `N` Speaker Notes drawer, `F`, `G`, `L`, `?`, `1–9`, `Alt + 1..14`); no bottom-center HUD (`Slide X / 14` is exclusively in the far-right footer and opens the Overview Grid on click).
- **Slide-Specific Grid & Chemical Standards:**
  - Use real HTML `<sub>` tags for all chemical subscripts (`δ-UZr<sub>2</sub>`, `γ<sub>2</sub>`, `γ<sub>1</sub>`, `Y<sub>2</sub>O<sub>3</sub>`, `k<sub>He</sub>` with `white-space: nowrap`).
  - Keep `.text-col` / `.bullet-list` / `.step-flow` compactly stacked (`justify-content: center` / `flex-start`, no vertical line behind `.step-flow`); use `align-items: stretch` on Slide 8 (`.cols-3`), symmetric `2×2` grid (`.bento-grid-2x2`, natural order 1–4) on Slide 10, and `58:42` two-column layout (`s12-two-stage-roadmap.svg` left + compact `.decision-stack-3` right) on Slide 12.

## Typography Hierarchy (`1280×720`)

| Text Role | Font Family | Size | Weight | Color |
| :--- | :--- | :--- | :--- | :--- |
| **Cover Title (Slide 1)** | `Plus Jakarta Sans` | `52px` | `700` | `#FFFFFF` on `#0B2545` |
| **Dynamic Takeaway (Slide 2–14)** | `Inter` | `18px` | `600` (`kern/liga` off, `word-spacing: 0.08em`) | `#FFFFFF` on `#0B2545` |
| **Fixed Header / Section Tag** | `Plus Jakarta Sans` / `IBM Plex Mono` | `13px / 11.5px` | `700` (mixed-case header) | `#E2E8F0` / `#FFFFFF` |
| **KPI Big Numbers** | `Plus Jakarta Sans` | `21–23px` | `700` | `#0B2545` / `#C2410C` / `#15803D` |
| **Card / Panel Subheadings** | `Plus Jakarta Sans` | `15–17px` | `700` | `#0B2545` / `#15803D` |
| **Body Copy / Bullets / Steps** | `Inter` | `14.2–15px` | `400` (`700` keywords) | `#1E293B` on `#FFFFFF` |
| **Trade-Off Table / Spec Sheet** | `Inter` / `IBM Plex Mono` | `13.2–13.5px` | `400–600` | `#1E293B` on `#FFFFFF` |
| **Captions / Footer / Metadata** | `Inter` / `IBM Plex Mono` | `11.5–12px` | `500–600` | `#475569` (on white) / `#CBD5E1` (on dark) |

- **Print / QA Modes:** `?export=pdf` and `@media print` enforce `print-color-adjust: exact`, force `opacity: 1`, `clip-path: none`, `stroke-dashoffset: 0`, and `*:not(svg):not(svg *) { transform: none !important; }` (preserving native SVG `transform` attributes), force `[data-step]` visibility (preserving `.cover-backdrop img` `0.14`, `.cover-hex-grid` `0.36`, `.closing-hex-watermark` `0.28` with `.closing-glow-circle` hidden, `.pdf-web-link` visible), hide all interactive overlays/ambient glows/step-dots/speaker-notes/timer/phase-band/zoom-cues, and use a single lightweight opaque `linear-gradient` background (`#164478 → #0B2545 → #06152B`, without `radial-gradient` rings or tiled `40px` grids), `box-shadow: none`, `filter: none`, and hidden `.cover-grid-overlay` / `.slide--content::after` for fast PDF scrolling; `?static=1` renders finished single-slide state for QA. `python src/web-deck/build_standalone.py` builds the 100% offline single-file bundle (`dist/U10Zr_Metallic_Fuel_SFR_standalone.html` + `docs/index.html`) with inline CSS, GSAP, `deck.js`, base64 assets, and base64 `.woff2` fonts (`vendor/fonts.css` + `vendor/fonts/`). `src/web-deck/export_pdf.py` exports `dist/U10Zr_SFR_Rapallo.pdf` via Playwright Chromium (awaiting `document.fonts.ready`) with automatic local headless Chrome/Edge fallback; root `publish.bat` automates both steps + interactive `git status` / commit / push confirmation.
- **Auto-Sync:** Keep this file and `GEMINI.md` synchronized automatically whenever layout, typography, chemical notation, or export rules are updated.
