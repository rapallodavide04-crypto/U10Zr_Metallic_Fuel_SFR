"""
Generate a 1-page, 100% symmetric clickable Cover & QR Launcher PDF
(U10Zr_SFR_Web_Launcher.pdf in the repository root) for Google Drive, PC, tablet,
and smartphone:
  - Matches Slide 1's nuclear-navy visual identity, fonts & PoliTo branding.
  - Strict axial symmetry, uniform full-width container geometry, minimal copy.
  - Embeds a pure vector ISO/IEC 18004 QR Code (ECC Level Q) via segno.
  - Entire A4 cover page is a native clickable PDF URI link to the permanent live
    GitHub Pages URL (automatically reflects every future git push with zero
    re-uploading to Google Drive).

Usage:
  py -3 src/web-deck/export_launcher_pdf.py
  py -3 src/web-deck/export_launcher_pdf.py --url "https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/"
"""

from __future__ import annotations

import argparse
import base64
import io
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import segno

DEFAULT_PUBLIC_URL = "https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/"


def _find_chromium_binary() -> Path | None:
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    ]
    for path in candidates:
        if path.exists():
            return path
    for cmd in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(cmd)
        if found:
            return Path(found)
    return None


def _file_to_data_uri(path: Path, mime: str) -> str:
    raw = path.read_bytes()
    return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"


def _inline_local_fonts_css(deck_dir: Path) -> str:
    fonts_css_path = deck_dir / "vendor" / "fonts.css"
    css = fonts_css_path.read_text(encoding="utf-8")

    def repl(match: re.Match[str]) -> str:
        rel = match.group(1).strip("'\"")
        font_path = (fonts_css_path.parent / rel).resolve()
        if not font_path.exists():
            return match.group(0)
        uri = _file_to_data_uri(font_path, "font/woff2")
        return f"url('{uri}')"

    return re.sub(r"url\(([^)]+)\)", repl, css)


def _optimize_backdrop_uri(aurora_path: Path) -> str:
    try:
        from PIL import Image, ImageOps

        with Image.open(aurora_path) as im:
            im = ImageOps.exif_transpose(im)
            if im.mode != "RGB":
                im = im.convert("RGB")
            long_edge = max(im.size)
            if long_edge > 1280:
                scale = 1280 / long_edge
                im = im.resize(
                    (max(1, round(im.width * scale)), max(1, round(im.height * scale))),
                    Image.Resampling.LANCZOS,
                )
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=82, optimize=True, progressive=False, subsampling=2)
            return f"data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"
    except Exception:
        return _file_to_data_uri(aurora_path, "image/jpeg")


def _build_qr_svg(url: str) -> str:
    qr = segno.make(url, error="q")
    buf = io.BytesIO()
    qr.save(
        buf,
        kind="svg",
        border=2,
        dark="#0B2545",
        light="#FFFFFF",
        omitsize=True,
        xmldecl=False,
        svgclass="qr-svg",
    )
    return buf.getvalue().decode("utf-8")


def _render_launcher_html(repo_root: Path, url: str) -> str:
    deck_dir = repo_root / "src" / "web-deck"
    fonts_css = _inline_local_fonts_css(deck_dir)
    polito_logo_uri = _file_to_data_uri(
        repo_root / "assets" / "branding" / "polito_logo_2021_white.png", "image/png"
    )
    aurora_uri = _optimize_backdrop_uri(repo_root / "assets" / "branding" / "oklo-aurora.jpg")
    qr_svg = _build_qr_svg(url)
    clean_url = url.replace("https://", "").rstrip("/")
    if "/" in clean_url:
        url_host, url_path = clean_url.split("/", 1)
        display_url_html = f"{url_host}<br />/{url_path}"
    else:
        display_url_html = clean_url

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>U-10Zr Metallic Fuel for Sodium Fast Reactors — Interactive Web Launcher</title>
  <style>
{fonts_css}

    @page {{
      size: 210mm 297mm;
      margin: 0;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}

    html, body {{
      margin: 0;
      padding: 0;
      width: 210mm;
      height: 297mm;
      overflow: hidden;
      background: #0B2545;
      font-family: "Inter", "Segoe UI", system-ui, sans-serif;
    }}

    .launcher-page {{
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      width: 210mm;
      height: 297mm;
      padding: 15mm 16mm 14mm 16mm;
      color: #FFFFFF;
      background: linear-gradient(160deg, #164478 0%, #0B2545 52%, #06152B 100%);
      overflow: hidden;
    }}

    /* Subtle architectural photo backdrop */
    .bg-photo {{
      position: absolute;
      inset: 0;
      z-index: 0;
      overflow: hidden;
      pointer-events: none;
    }}
    .bg-photo img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 35%;
      opacity: 0.12;
    }}
    .bg-photo::after {{
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(11, 37, 69, 0.58) 0%, rgba(11, 37, 69, 0.78) 54%, rgba(6, 21, 43, 0.94) 100%);
    }}

    /* Centered Symmetric SFR Hexagonal Core Lattice Watermark */
    .hex-watermark {{
      position: absolute;
      left: 50%;
      top: 23mm;
      transform: translateX(-50%);
      width: 124mm;
      height: 124mm;
      z-index: 1;
      opacity: 0.24;
      pointer-events: none;
    }}

    .topbar, .hero, .launch-section, .footer {{
      position: relative;
      z-index: 2;
      width: 100%;
    }}

    /* 1. Top Bar (100% Width) */
    .topbar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding-bottom: 5.5mm;
      border-bottom: 1px solid rgba(255, 255, 255, 0.16);
    }}

    .course-badge {{
      display: inline-block;
      padding: 6px 12px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.5px;
      font-weight: 600;
      letter-spacing: 0.04em;
      color: #E2E8F0;
      background: rgba(255, 255, 255, 0.07);
      border: 1px solid rgba(148, 163, 184, 0.28);
      border-radius: 2px;
    }}

    .polito-logo {{
      height: 44px;
      width: auto;
      display: block;
    }}

    /* 2. Centered Hero Title Block (100% Width, Strict Vertical Axis) */
    .hero {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      padding: 4mm 0 2mm 0;
    }}

    .hero-eyebrow {{
      display: inline-block;
      margin-bottom: 16px;
      padding: 5px 14px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: #FDBA74;
      background: rgba(224, 90, 0, 0.20);
      border: 1px solid rgba(251, 146, 60, 0.42);
      border-radius: 2px;
    }}

    .hero-title {{
      margin: 0;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 46px;
      font-weight: 700;
      line-height: 1.12;
      color: #FFFFFF;
      letter-spacing: -0.01em;
      word-spacing: 0.06em;
      font-kerning: none;
      font-feature-settings: "kern" 0, "liga" 0;
    }}

    .accent-rule {{
      width: 88px;
      height: 4px;
      background: #E05A00;
      margin: 20px auto 18px auto;
    }}

    .hero-subtitle {{
      margin: 0 0 24px 0;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 18.5px;
      font-weight: 600;
      line-height: 1.35;
      color: #CBD5E1;
      letter-spacing: 0.005em;
      word-spacing: 0.04em;
      font-kerning: none;
      font-feature-settings: "kern" 0, "liga" 0;
    }}

    /* 4 Equal-Width Symmetric Tags Flush to 100% Width */
    .tag-grid {{
      width: 100%;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
    }}

    .tag {{
      display: flex;
      align-items: center;
      justify-content: center;
      height: 32px;
      padding: 0 8px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 11px;
      font-weight: 600;
      color: #E2E8F0;
      background: rgba(11, 37, 69, 0.65);
      border: 1px solid rgba(148, 163, 184, 0.30);
      border-radius: 2px;
      white-space: nowrap;
    }}

    /* 3. Symmetric Main Launch Section (100% Width) */
    .launch-section {{
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}

    /* White 50/50 Symmetric Card with Top Accent Stripe */
    .launch-card {{
      width: 100%;
      background: #FFFFFF;
      color: #0B2545;
      border-radius: 2px;
      border-top: 5px solid #E05A00;
      padding: 28px 28px 26px 28px;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0;
      align-items: center;
    }}

    .qr-col {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding-right: 26px;
      border-right: 1px solid #E2E8F0;
    }}

    .qr-frame {{
      width: 222px;
      height: 222px;
      padding: 8px;
      background: #FFFFFF;
      border: 1px solid #CBD5E1;
      border-radius: 2px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .qr-svg {{
      width: 100%;
      height: 100%;
      display: block;
    }}

    .qr-label {{
      margin-top: 11px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #475569;
      text-transform: uppercase;
    }}

    .cta-col {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding-left: 26px;
      gap: 14px;
      min-width: 0;
    }}

    .cta-eyebrow {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #C2410C;
      text-transform: uppercase;
    }}

    .cta-heading {{
      margin: 0;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 24px;
      font-weight: 700;
      line-height: 1.2;
      color: #0B2545;
      font-kerning: none;
      font-feature-settings: "kern" 0, "liga" 0;
    }}

    .cta-btn {{
      width: 100%;
      height: 48px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      background: #E05A00;
      color: #FFFFFF;
      text-decoration: none;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.04em;
      border-radius: 2px;
    }}

    .cta-url {{
      display: block;
      width: 100%;
      padding: 9px 10px;
      background: #F1F5F9;
      border: 1px solid #CBD5E1;
      border-radius: 2px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10px;
      font-weight: 600;
      line-height: 1.45;
      color: #0B2545;
      text-decoration: none;
      text-align: center;
    }}

    .cta-hint {{
      margin: 0;
      font-size: 11.8px;
      font-weight: 500;
      color: #475569;
      white-space: nowrap;
    }}

    /* 2 Equal-Width Symmetric Control Strip Cards Flush to 100% Width */
    .controls-grid {{
      width: 100%;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
    }}

    .ctrl-box {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 13px 16px;
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(148, 163, 184, 0.24);
      border-radius: 2px;
      gap: 5px;
    }}

    .ctrl-box__title {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 10px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #93C5FD;
      text-transform: uppercase;
    }}

    .ctrl-box__keys {{
      font-size: 12.5px;
      font-weight: 500;
      color: #E2E8F0;
      white-space: nowrap;
    }}

    .ctrl-box__keys strong {{
      color: #FFFFFF;
      font-weight: 700;
    }}

    /* 4. Symmetric Footer (100% Width) */
    .footer {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 16px;
      padding-top: 5.5mm;
      border-top: 1px solid rgba(255, 255, 255, 0.16);
      font-size: 12px;
      line-height: 1.55;
      color: #CBD5E1;
    }}

    .footer strong {{
      color: #FFFFFF;
      font-weight: 600;
    }}

    .footer-email {{
      display: inline-block;
      padding: 1px 6px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.5px;
      color: #FFFFFF;
      background: rgba(255, 255, 255, 0.14);
      border-radius: 2px;
    }}

    .footer-right {{
      text-align: right;
    }}
  </style>
</head>
<body>
  <div class="launcher-page">
    <div class="bg-photo">
      <img src="{aurora_uri}" alt="Oklo Aurora Powerhouse" />
    </div>

    <svg class="hex-watermark" viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <circle cx="200" cy="196" r="176" fill="none" stroke="#60A5FA" stroke-width="1" stroke-opacity="0.34" stroke-dasharray="6 4" />
      <circle cx="200" cy="196" r="162" fill="none" stroke="#93C5FD" stroke-width="1.5" stroke-opacity="0.44" />
      <g transform="translate(200, 196) scale(0.80) translate(-200, -172)" fill="none" stroke="#93C5FD" stroke-width="1.6" stroke-opacity="0.58">
        <polygon points="326,52 368,76 368,124 326,148 284,124 284,76" />
        <polygon points="326,196 368,220 368,268 326,292 284,268 284,220" />
        <polygon points="200,268 242,292 242,340 200,364 158,340 158,292" />
        <polygon points="74,196 116,220 116,268 74,292 32,268 32,220" />
        <polygon points="74,52 116,76 116,124 74,148 32,124 32,76" />
        <polygon points="200,-20 242,4 242,52 200,76 158,52 158,4" />
        <polygon points="242,52 284,76 284,124 242,148 200,124 200,76" />
        <polygon points="284,124 326,148 326,196 284,220 242,196 242,148" />
        <polygon points="242,196 284,220 284,268 242,292 200,268 200,220" />
        <polygon points="158,196 200,220 200,268 158,292 116,268 116,220" />
        <polygon points="116,124 158,148 158,196 116,220 74,196 74,148" />
        <polygon points="158,52 200,76 200,124 158,148 116,124 116,76" />
        <polygon points="200,124 242,148 242,196 200,220 158,196 158,148" fill="#F59E0B" fill-opacity="0.14" stroke="#F59E0B" stroke-width="2.8" stroke-opacity="1" />
        <circle cx="200" cy="172" r="13.5" stroke="#FBBF24" stroke-width="2.2" stroke-opacity="1" fill="#0B2545" fill-opacity="0.6" />
        <circle cx="200" cy="172" r="8.2" fill="#E05A00" fill-opacity="0.95" stroke="#FDE68A" stroke-width="1" />
        <circle cx="242" cy="100" r="5" stroke="#93C5FD" stroke-opacity="0.45" />
        <circle cx="284" cy="172" r="5" stroke="#93C5FD" stroke-opacity="0.45" />
        <circle cx="242" cy="244" r="5" stroke="#93C5FD" stroke-opacity="0.45" />
        <circle cx="158" cy="244" r="5" stroke="#93C5FD" stroke-opacity="0.45" />
        <circle cx="116" cy="172" r="5" stroke="#93C5FD" stroke-opacity="0.45" />
        <circle cx="158" cy="100" r="5" stroke="#93C5FD" stroke-opacity="0.45" />
        <circle cx="200" cy="144" r="6.5" fill="#0B2545" stroke="#FBBF24" stroke-width="1.3" stroke-opacity="0.85" />
        <circle cx="224" cy="158" r="6.5" fill="#0B2545" stroke="#FBBF24" stroke-width="1.3" stroke-opacity="0.85" />
        <circle cx="224" cy="186" r="6.5" fill="#0B2545" stroke="#FBBF24" stroke-width="1.3" stroke-opacity="0.85" />
        <circle cx="200" cy="200" r="6.5" fill="#0B2545" stroke="#FBBF24" stroke-width="1.3" stroke-opacity="0.85" />
        <circle cx="176" cy="186" r="6.5" fill="#0B2545" stroke="#FBBF24" stroke-width="1.3" stroke-opacity="0.85" />
        <circle cx="176" cy="158" r="6.5" fill="#0B2545" stroke="#FBBF24" stroke-width="1.3" stroke-opacity="0.85" />
      </g>
    </svg>

    <header class="topbar">
      <div class="course-badge">Advanced Materials for Nuclear Applications (A.Y. 2026/27)</div>
      <img class="polito-logo" src="{polito_logo_uri}" alt="Politecnico di Torino" />
    </header>

    <main class="hero">
      <div class="hero-eyebrow">Interactive Web Presentation &bull; 15 Slides</div>
      <h1 class="hero-title">U-10Zr Metallic Fuel for<br />Sodium Fast Reactors</h1>
      <div class="accent-rule"></div>
      <p class="hero-subtitle">Materials Selection, Degradation Mechanisms &amp; Cladding Trade-Off</p>
      <div class="tag-grid">
        <span class="tag">Oklo Aurora SFR</span>
        <span class="tag">U-10 wt% Zr Fuel</span>
        <span class="tag">HT9 vs 9Cr-ODS</span>
        <span class="tag">Two-Stage Roadmap</span>
      </div>
    </main>

    <section class="launch-section">
      <div class="launch-card">
        <div class="qr-col">
          <div class="qr-frame">{qr_svg}</div>
          <div class="qr-label">Scan QR Code</div>
        </div>

        <div class="cta-col">
          <div class="cta-eyebrow">Always Up to Date &bull; Live Web Link</div>
          <h2 class="cta-heading">Open Interactive Deck</h2>
          <a class="cta-btn" href="{url}">LAUNCH PRESENTATION &nbsp;&nearr;</a>
          <a class="cta-url" href="{url}">{display_url_html}</a>
          <p class="cta-hint">Click button or link &bull; Scan QR on Mobile</p>
        </div>
      </div>

      <div class="controls-grid">
        <div class="ctrl-box">
          <div class="ctrl-box__title">PC / Keyboard</div>
          <div class="ctrl-box__keys"><strong>&larr; &rarr; / Space</strong> Slides &nbsp;&bull;&nbsp; <strong>F</strong> Fullscreen &nbsp;&bull;&nbsp; <strong>G</strong> Grid</div>
        </div>
        <div class="ctrl-box">
          <div class="ctrl-box__title">Tablet / Smartphone</div>
          <div class="ctrl-box__keys"><strong>Swipe &larr; &rarr;</strong> Slides &nbsp;&bull;&nbsp; <strong>Edge Tap</strong> &nbsp;&bull;&nbsp; <strong>Tap Footer</strong></div>
        </div>
      </div>
    </section>

    <footer class="footer">
      <div>
        <strong>Davide Rapallo</strong> &bull; Matricola <strong>s324486</strong> &bull; <span class="footer-email">s324486@studenti.polito.it</span><br />
        Politecnico di Torino
      </div>
      <div class="footer-right">
        <strong>Role-Play: Fuel Materials R&amp;D Engineer</strong><br />
        Oklo Inc. (Simulated Case Study)
      </div>
    </footer>
  </div>
</body>
</html>
"""


def _export_via_playwright(html_path: Path, out_pdf: Path) -> None:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 794, "height": 1123})
        page.goto(html_path.as_uri(), wait_until="networkidle")
        page.emulate_media(media="print")
        page.evaluate("() => document.fonts.ready")
        page.evaluate(
            "() => Promise.all(Array.from(document.images).map(img => img.decode().catch(() => {})))"
        )
        page.pdf(
            path=str(out_pdf),
            width="210mm",
            height="297mm",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        browser.close()


def _export_via_headless_browser(html_path: Path, out_pdf: Path) -> None:
    binary = _find_chromium_binary()
    if binary is None:
        raise RuntimeError("Neither Playwright nor local Chrome/Edge was found.")

    if out_pdf.exists():
        out_pdf.unlink()

    with tempfile.TemporaryDirectory(prefix="u10zr_launcher_profile_") as profile_dir:
        cmd = [
            str(binary),
            "--headless=new",
            f"--user-data-dir={profile_dir}",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--no-pdf-header-footer",
            "--virtual-time-budget=4000",
            f"--print-to-pdf={out_pdf}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0 or not out_pdf.exists() or out_pdf.stat().st_size == 0:
            raise RuntimeError(
                f"Headless browser launcher PDF export failed (exit={res.returncode}): {res.stderr.strip()}"
            )


def export_launcher_pdf(url: str = DEFAULT_PUBLIC_URL) -> Path:
    repo_root = Path(__file__).resolve().parents[2]
    out_pdf = repo_root / "U10Zr_SFR_Web_Launcher.pdf"
    stale_dist_pdf = repo_root / "dist" / "U10Zr_SFR_Web_Launcher.pdf"
    if stale_dist_pdf.exists():
        stale_dist_pdf.unlink()

    html_content = _render_launcher_html(repo_root, url)
    with tempfile.TemporaryDirectory(prefix="u10zr_launcher_html_") as tmp_dir:
        tmp_html = Path(tmp_dir) / "launcher.html"
        tmp_html.write_text(html_content, encoding="utf-8")

        try:
            _export_via_playwright(tmp_html, out_pdf)
            engine = "Playwright Chromium"
        except ImportError:
            _export_via_headless_browser(tmp_html, out_pdf)
            engine = "Local Chrome/Edge headless"

    try:
        from pypdf import PdfReader, PdfWriter

        reader = PdfReader(str(out_pdf))
        writer = PdfWriter()
        writer.append(reader)
        writer.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
        with tempfile.NamedTemporaryFile(dir=out_pdf.parent, suffix=".pdf", delete=False) as tmp_out:
            tmp_path = Path(tmp_out.name)
            writer.write(tmp_out)
        tmp_path.replace(out_pdf)
    except Exception:
        pass

    size_kb = out_pdf.stat().st_size / 1024
    print(f"Exported clickable QR launcher PDF via {engine}: {out_pdf} ({size_kb:.1f} KB)")
    return out_pdf


def main() -> None:
    parser = argparse.ArgumentParser(description="Export clickable Cover & QR Launcher PDF.")
    parser.add_argument("--url", default=DEFAULT_PUBLIC_URL, help="Public presentation URL.")
    args = parser.parse_args()
    export_launcher_pdf(url=args.url)


if __name__ == "__main__":
    main()
