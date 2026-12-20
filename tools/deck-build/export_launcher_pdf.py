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
  py -3 tools/deck-build/export_launcher_pdf.py
  py -3 tools/deck-build/export_launcher_pdf.py --mode single --variant full
  py -3 tools/deck-build/export_launcher_pdf.py --mode dual
  py -3 tools/deck-build/export_launcher_pdf.py --mode both
  py -3 tools/deck-build/export_launcher_pdf.py --url "https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/"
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

from build_standalone import get_active_slide_count
from deck_variants import (
    DEFAULT_PUBLIC_BASE_URL,
    PRIMARY_WEB_VARIANT,
    REPO_ROOT,
    DeckVariant,
    get_variant,
)

DEFAULT_PUBLIC_URL = DEFAULT_PUBLIC_BASE_URL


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


def _build_static_fonts_css(deck_dir: Path) -> str:
    """
    Build @font-face CSS using ONLY static fonts so Chromium embeds native /Type0
    TrueType vector fonts instead of exploding variable WOFF2 fonts into slow /Type3
    glyph streams (major cause of slow/blurry progressive rendering in Google Drive).
    Falls back gracefully to _inline_local_fonts_css if fontTools/brotli is absent.
    """
    fonts_dir = deck_dir / "vendor" / "fonts"
    rules: list[str] = []

    # IBM Plex Mono weights 500/600/700 are already static WOFF2 -> native /Type0
    for weight in (500, 600, 700):
        p = fonts_dir / f"ibm-plex-mono-{weight}-latin.woff2"
        if p.exists():
            uri = _file_to_data_uri(p, "font/woff2")
            rules.append(
                f"@font-face {{ font-family: 'IBM Plex Mono'; font-style: normal; "
                f"font-weight: {weight}; font-display: block; src: url('{uri}') format('woff2'); }}"
            )

    try:
        from fontTools.ttLib import TTFont
        from fontTools.varLib.instancer import instantiateVariableFont

        def _add_static_instances(
            family: str, var_filename: str, weights: tuple[int, ...]
        ) -> None:
            var_path = fonts_dir / var_filename
            if not var_path.exists():
                return
            base_font = TTFont(str(var_path))
            for weight in weights:
                inst = instantiateVariableFont(base_font, {"wght": weight}, inplace=False)
                inst.flavor = None  # Export uncompressed TrueType (.ttf) for direct /Type0 embedding
                buf = io.BytesIO()
                inst.save(buf)
                uri = f"data:font/ttf;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"
                rules.append(
                    f"@font-face {{ font-family: '{family}'; font-style: normal; "
                    f"font-weight: {weight}; font-display: block; src: url('{uri}') format('truetype'); }}"
                )

        _add_static_instances("Plus Jakarta Sans", "plus-jakarta-sans-600-700-latin.woff2", (600, 700))
        _add_static_instances("Inter", "inter-400-700-latin.woff2", (400, 500, 600, 700))
        return "\n".join(rules)
    except Exception:
        return _inline_local_fonts_css(deck_dir)


def _optimize_polito_logo_uri(logo_path: Path, target_width: int = 420) -> str:
    """Keep PoliTo logo >300 DPI (4K crisp at 44px height) while cutting raw bitmap RAM."""
    try:
        from PIL import Image

        with Image.open(logo_path) as im:
            im = im.convert("RGBA")
            if im.width > target_width:
                scale = target_width / im.width
                im = im.resize(
                    (target_width, max(1, round(im.height * scale))),
                    Image.Resampling.LANCZOS,
                )
            buf = io.BytesIO()
            im.save(buf, format="PNG", optimize=True)
            return f"data:image/png;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"
    except Exception:
        return _file_to_data_uri(logo_path, "image/png")


def _build_composited_backdrop_uri(aurora_path: Path, width: int = 1654, height: int = 2339) -> str:
    """
    Pre-composite the 3 full-page A4 background layers (160deg navy gradient +
    Oklo Aurora photo at 12% opacity + vertical dark veil) into ONE flat, opaque
    baseline 4:2:0 JPEG at 200 DPI A4 (1654x2339).
    Eliminates all PDF Shading/Tiling Patterns and full-page Transparency Groups
    so Google Drive renders the page crisp almost instantaneously.
    """
    try:
        import math
        import numpy as np
        from PIL import Image, ImageOps

        # 1. Base CSS linear-gradient(160deg, #164478 0%, #0B2545 52%, #06152B 100%)
        angle = math.radians(160.0)
        dx, dy = math.sin(angle), -math.cos(angle)
        grad_len = abs(width * dx) + abs(height * dy)
        xs = np.linspace(0.0, width - 1.0, width, dtype=np.float32) - (width - 1.0) * 0.5
        ys = np.linspace(0.0, height - 1.0, height, dtype=np.float32) - (height - 1.0) * 0.5
        proj = ys[:, None] * dy + xs[None, :] * dx
        t = np.clip(proj / grad_len + 0.5, 0.0, 1.0)

        c0 = np.array([0x16, 0x44, 0x78], dtype=np.float32)
        c1 = np.array([0x0B, 0x25, 0x45], dtype=np.float32)
        c2 = np.array([0x06, 0x15, 0x2B], dtype=np.float32)

        t_lo = np.clip(t / 0.52, 0.0, 1.0)[..., None]
        t_hi = np.clip((t - 0.52) / 0.48, 0.0, 1.0)[..., None]
        mask_hi = (t >= 0.52)[..., None]
        canvas = np.where(mask_hi, c1 + (c2 - c1) * t_hi, c0 + (c1 - c0) * t_lo)

        # 2. Architectural photo backdrop (object-fit: cover; object-position: 50% 35%; opacity: 0.12)
        with Image.open(aurora_path) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            fitted = ImageOps.fit(
                im, (width, height), method=Image.Resampling.LANCZOS, centering=(0.5, 0.35)
            )
            photo = np.asarray(fitted, dtype=np.float32)
        canvas = canvas * 0.88 + photo * 0.12

        # 3. Vertical veil: rgba(11,37,69,0.58) 0% -> rgba(11,37,69,0.78) 54% -> rgba(6,21,43,0.94) 100%
        v = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
        v_lo = np.clip(v / 0.54, 0.0, 1.0)
        v_hi = np.clip((v - 0.54) / 0.46, 0.0, 1.0)
        vmask = v >= 0.54

        v_rgb = np.where(
            vmask[..., None],
            c1 + (c2 - c1) * v_hi[..., None],
            np.broadcast_to(c1, (height, 1, 3)),
        )
        v_alpha = np.where(vmask, 0.78 + (0.94 - 0.78) * v_hi, 0.58 + (0.78 - 0.58) * v_lo)[..., None]
        out = np.clip(canvas * (1.0 - v_alpha) + v_rgb * v_alpha, 0.0, 255.0).astype(np.uint8)

        buf = io.BytesIO()
        Image.fromarray(out, mode="RGB").save(
            buf, format="JPEG", quality=84, optimize=True, progressive=False, subsampling=2
        )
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


def _render_launcher_html(variant: DeckVariant, url: str) -> str:
    deck_dir = variant.deck_dir
    slide_count = get_active_slide_count(variant)
    fonts_css = _build_static_fonts_css(deck_dir)
    polito_logo_uri = _optimize_polito_logo_uri(
        REPO_ROOT / "assets" / "branding" / "polito_logo_2021_white.png"
    )
    aurora_uri = _build_composited_backdrop_uri(
        REPO_ROOT / "assets" / "branding" / "oklo-aurora.jpg"
    )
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
      background: #0B2545;
      overflow: hidden;
    }}

    /* Pre-composited opaque architectural backdrop (zero PDF transparency/patterns) */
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
      display: block;
      object-fit: fill;
    }}

    /* Centered Symmetric SFR Hexagonal Core Lattice Watermark (pure opaque 4K vector) */
    .hex-watermark {{
      position: absolute;
      left: 50%;
      top: 23mm;
      transform: translateX(-50%);
      width: 124mm;
      height: 124mm;
      z-index: 1;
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
      border-bottom: 1px solid #355172;
    }}

    .course-badge {{
      display: inline-block;
      padding: 6px 12px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.5px;
      font-weight: 600;
      letter-spacing: 0.04em;
      color: #E2E8F0;
      background: #203E63;
      border: 1px solid #345072;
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
      background: #37343E;
      border: 1px solid #715646;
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
      background: #0C2748;
      border: 1px solid #364E6E;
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
      background: #17273D;
      border: 1px solid #2A3A51;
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
      border-top: 1px solid #303E52;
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
      background: #2B394E;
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
      <circle cx="200" cy="196" r="176" fill="none" stroke="#14345C" stroke-width="1" />
      <circle cx="200" cy="196" r="162" fill="none" stroke="#1B3A60" stroke-width="1.5" />
      <g transform="translate(200, 196) scale(0.80) translate(-200, -172)" fill="none" stroke="#204066" stroke-width="1.6">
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
        <polygon points="200,124 242,148 242,196 200,220 158,196 158,148" fill="#152E4C" stroke="#45463E" stroke-width="2.8" />
        <circle cx="200" cy="172" r="13.5" stroke="#464E44" stroke-width="2.2" fill="#0B2546" />
        <circle cx="200" cy="172" r="8.2" fill="#3D353C" stroke="#47575C" stroke-width="1" />
        <circle cx="242" cy="100" r="5" stroke="#1B3B61" />
        <circle cx="284" cy="172" r="5" stroke="#1B3B61" />
        <circle cx="242" cy="244" r="5" stroke="#1B3B61" />
        <circle cx="158" cy="244" r="5" stroke="#1B3B61" />
        <circle cx="116" cy="172" r="5" stroke="#1B3B61" />
        <circle cx="158" cy="100" r="5" stroke="#1B3B61" />
        <circle cx="200" cy="144" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="224" cy="158" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="224" cy="186" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="200" cy="200" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="176" cy="186" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="176" cy="158" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
      </g>
    </svg>

    <header class="topbar">
      <div class="course-badge">Advanced Materials for Nuclear Applications (A.Y. 2026/27)</div>
      <img class="polito-logo" src="{polito_logo_uri}" alt="Politecnico di Torino" />
    </header>

    <main class="hero">
      <div class="hero-eyebrow">Interactive Web Presentation &bull; {slide_count} Slides</div>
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
          <a class="cta-btn" href="{url}">LAUNCH PRESENTATION <svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M3 11L11 3M5 3H11V9" stroke="#FFFFFF" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter"/></svg></a>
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


def _format_display_url(url: str) -> str:
    clean_url = url.replace("https://", "").rstrip("/")
    if "/" in clean_url:
        url_host, url_path = clean_url.split("/", 1)
        return f"{url_host}<br />/{url_path}"
    return clean_url


def _format_inline_url(url: str) -> str:
    return url.replace("https://", "").rstrip("/")


def _render_dual_launcher_html(full_variant: DeckVariant, compact_variant: DeckVariant) -> str:
    full_slides = get_active_slide_count(full_variant)
    compact_slides = get_active_slide_count(compact_variant)
    fonts_css = _build_static_fonts_css(full_variant.deck_dir)
    polito_logo_uri = _optimize_polito_logo_uri(
        REPO_ROOT / "assets" / "branding" / "polito_logo_2021_white.png"
    )
    aurora_uri = _build_composited_backdrop_uri(
        REPO_ROOT / "assets" / "branding" / "oklo-aurora.jpg"
    )
    full_qr_svg = _build_qr_svg(full_variant.public_url)
    compact_qr_svg = _build_qr_svg(compact_variant.public_url)
    full_display_url = _format_inline_url(full_variant.public_url)
    compact_display_url = _format_inline_url(compact_variant.public_url)
    arrow_svg = (
        '<svg width="13" height="13" viewBox="0 0 14 14" fill="none" '
        'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        '<path d="M3 11L11 3M5 3H11V9" stroke="#FFFFFF" stroke-width="2" '
        'stroke-linecap="square" stroke-linejoin="miter"/></svg>'
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>U-10Zr Metallic Fuel for Sodium Fast Reactors — Dual-Edition Web Launcher</title>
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
      padding: 12.5mm 15mm 11.5mm 15mm;
      color: #FFFFFF;
      background: #0B2545;
      overflow: hidden;
    }}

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
      display: block;
      object-fit: fill;
    }}

    .hex-watermark {{
      position: absolute;
      left: 50%;
      top: 16mm;
      transform: translateX(-50%);
      width: 118mm;
      height: 118mm;
      z-index: 1;
      pointer-events: none;
    }}

    .topbar, .hero, .launch-section, .footer {{
      position: relative;
      z-index: 2;
      width: 100%;
    }}

    .topbar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding-bottom: 4.5mm;
      border-bottom: 1px solid #355172;
    }}

    .course-badge {{
      display: inline-block;
      padding: 5.5px 11px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.2px;
      font-weight: 600;
      letter-spacing: 0.04em;
      color: #E2E8F0;
      background: #203E63;
      border: 1px solid #345072;
      border-radius: 2px;
    }}

    .polito-logo {{
      height: 40px;
      width: auto;
      display: block;
    }}

    .hero {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      padding: 2mm 0 1mm 0;
    }}

    .hero-eyebrow {{
      display: inline-block;
      margin-bottom: 11px;
      padding: 4.5px 13px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10px;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: #FDBA74;
      background: #37343E;
      border: 1px solid #715646;
      border-radius: 2px;
    }}

    .hero-title {{
      margin: 0;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 40px;
      font-weight: 700;
      line-height: 1.1;
      color: #FFFFFF;
      letter-spacing: -0.01em;
      word-spacing: 0.06em;
      font-kerning: none;
      font-feature-settings: "kern" 0, "liga" 0;
    }}

    .accent-rule {{
      width: 84px;
      height: 3.5px;
      background: #E05A00;
      margin: 14px auto 12px auto;
    }}

    .hero-subtitle {{
      margin: 0 0 16px 0;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 17px;
      font-weight: 600;
      line-height: 1.3;
      color: #CBD5E1;
      letter-spacing: 0.005em;
      word-spacing: 0.04em;
      font-kerning: none;
      font-feature-settings: "kern" 0, "liga" 0;
    }}

    .tag-grid {{
      width: 100%;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 9px;
    }}

    .tag {{
      display: flex;
      align-items: center;
      justify-content: center;
      height: 29px;
      padding: 0 8px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 10.6px;
      font-weight: 600;
      color: #E2E8F0;
      background: #0C2748;
      border: 1px solid #364E6E;
      border-radius: 2px;
      white-space: nowrap;
    }}

    .launch-section {{
      display: flex;
      flex-direction: column;
      gap: 11px;
    }}

    .dual-card {{
      width: 100%;
      background: #FFFFFF;
      color: #0B2545;
      border-radius: 2px;
      border-top: 4px solid #E05A00;
      padding: 18px 22px;
      display: grid;
      grid-template-columns: 182px 1fr;
      gap: 0;
      align-items: center;
    }}

    .dual-card--compact {{
      border-top-color: #15803D;
    }}

    .qr-col {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding-right: 20px;
      border-right: 1px solid #E2E8F0;
    }}

    .qr-frame {{
      width: 144px;
      height: 144px;
      padding: 6px;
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
      margin-top: 7px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 9.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #475569;
      text-transform: uppercase;
      white-space: nowrap;
    }}

    .cta-col {{
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      justify-content: center;
      text-align: left;
      padding-left: 22px;
      gap: 9px;
      min-width: 0;
    }}

    .cta-header-row {{
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }}

    .cta-eyebrow {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 10px;
      font-weight: 700;
      letter-spacing: 0.09em;
      color: #C2410C;
      text-transform: uppercase;
    }}

    .dual-card--compact .cta-eyebrow {{
      color: #15803D;
    }}

    .slide-pill {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 9.5px;
      font-weight: 700;
      letter-spacing: 0.06em;
      padding: 3px 8px;
      border-radius: 2px;
      color: #9A3412;
      background: #FFEDD5;
      border: 1px solid #FDBA74;
      text-transform: uppercase;
      white-space: nowrap;
    }}

    .dual-card--compact .slide-pill {{
      color: #166534;
      background: #DCFCE7;
      border-color: #86EFAC;
    }}

    .cta-heading {{
      margin: 0;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 21px;
      font-weight: 700;
      line-height: 1.18;
      color: #0B2545;
      font-kerning: none;
      font-feature-settings: "kern" 0, "liga" 0;
    }}

    .cta-desc {{
      margin: 0;
      font-size: 12px;
      font-weight: 500;
      line-height: 1.38;
      color: #475569;
    }}

    .cta-btn {{
      width: 100%;
      height: 40px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      background: #E05A00;
      color: #FFFFFF;
      text-decoration: none;
      font-family: "Plus Jakarta Sans", "Inter", sans-serif;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.04em;
      border-radius: 2px;
    }}

    .dual-card--compact .cta-btn {{
      background: #15803D;
    }}

    .cta-url {{
      display: block;
      width: 100%;
      padding: 7px 10px;
      background: #F1F5F9;
      border: 1px solid #CBD5E1;
      border-radius: 2px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 9.6px;
      font-weight: 600;
      line-height: 1.35;
      color: #0B2545;
      text-decoration: none;
      text-align: center;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}

    .controls-grid {{
      width: 100%;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 11px;
    }}

    .ctrl-box {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 10px 14px;
      background: #17273D;
      border: 1px solid #2A3A51;
      border-radius: 2px;
      gap: 4px;
    }}

    .ctrl-box__title {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 9.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #93C5FD;
      text-transform: uppercase;
    }}

    .ctrl-box__keys {{
      font-size: 12px;
      font-weight: 500;
      color: #E2E8F0;
      white-space: nowrap;
    }}

    .ctrl-box__keys strong {{
      color: #FFFFFF;
      font-weight: 700;
    }}

    .footer {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 16px;
      padding-top: 4.5mm;
      border-top: 1px solid #303E52;
      font-size: 11.6px;
      line-height: 1.5;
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
      font-size: 10.2px;
      color: #FFFFFF;
      background: #2B394E;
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
      <circle cx="200" cy="196" r="176" fill="none" stroke="#14345C" stroke-width="1" />
      <circle cx="200" cy="196" r="162" fill="none" stroke="#1B3A60" stroke-width="1.5" />
      <g transform="translate(200, 196) scale(0.80) translate(-200, -172)" fill="none" stroke="#204066" stroke-width="1.6">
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
        <polygon points="200,124 242,148 242,196 200,220 158,196 158,148" fill="#152E4C" stroke="#45463E" stroke-width="2.8" />
        <circle cx="200" cy="172" r="13.5" stroke="#464E44" stroke-width="2.2" fill="#0B2546" />
        <circle cx="200" cy="172" r="8.2" fill="#3D353C" stroke="#47575C" stroke-width="1" />
        <circle cx="242" cy="100" r="5" stroke="#1B3B61" />
        <circle cx="284" cy="172" r="5" stroke="#1B3B61" />
        <circle cx="242" cy="244" r="5" stroke="#1B3B61" />
        <circle cx="158" cy="244" r="5" stroke="#1B3B61" />
        <circle cx="116" cy="172" r="5" stroke="#1B3B61" />
        <circle cx="158" cy="100" r="5" stroke="#1B3B61" />
        <circle cx="200" cy="144" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="224" cy="158" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="224" cy="186" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="200" cy="200" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="176" cy="186" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
        <circle cx="176" cy="158" r="6.5" fill="#0B2546" stroke="#3E4845" stroke-width="1.3" />
      </g>
    </svg>

    <header class="topbar">
      <div class="course-badge">Advanced Materials for Nuclear Applications (A.Y. 2026/27)</div>
      <img class="polito-logo" src="{polito_logo_uri}" alt="Politecnico di Torino" />
    </header>

    <main class="hero">
      <div class="hero-eyebrow">Interactive Web Presentations &bull; Full &amp; Compact Editions</div>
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
      <div class="dual-card dual-card--full">
        <div class="qr-col">
          <div class="qr-frame">{full_qr_svg}</div>
          <div class="qr-label">Scan QR &bull; Full</div>
        </div>
        <div class="cta-col">
          <div class="cta-header-row">
            <span class="cta-eyebrow">Edition 01 &bull; Extended Reference</span>
            <span class="slide-pill">{full_slides} Slides</span>
          </div>
          <h2 class="cta-heading">Full Technical Version</h2>
          <p class="cta-desc">Complete engineering analysis, PIE figures, trade-off tables &amp; references</p>
          <a class="cta-btn" href="{full_variant.public_url}">LAUNCH FULL TECHNICAL DECK {arrow_svg}</a>
          <a class="cta-url" href="{full_variant.public_url}">{full_display_url}</a>
        </div>
      </div>

      <div class="dual-card dual-card--compact">
        <div class="qr-col">
          <div class="qr-frame">{compact_qr_svg}</div>
          <div class="qr-label">Scan QR &bull; Compact</div>
        </div>
        <div class="cta-col">
          <div class="cta-header-row">
            <span class="cta-eyebrow">Edition 02 &bull; Streamlined Delivery</span>
            <span class="slide-pill">{compact_slides} Slides</span>
          </div>
          <h2 class="cta-heading">Compact Presentation Version</h2>
          <p class="cta-desc">Distilled high-impact narrative tailored for live speaking &amp; quick review</p>
          <a class="cta-btn" href="{compact_variant.public_url}">LAUNCH COMPACT DECK {arrow_svg}</a>
          <a class="cta-url" href="{compact_variant.public_url}">{compact_display_url}</a>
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


def _render_html_to_pdf(html_content: str, out_pdf: Path) -> str:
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
    return engine


def export_launcher_pdf(
    variant: DeckVariant | str = PRIMARY_WEB_VARIANT,
    url: str | None = None,
) -> Path:
    v = variant if isinstance(variant, DeckVariant) else get_variant(variant)
    effective_url = url or v.public_url
    out_pdf = v.launcher_out
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    stale_dist_pdf = REPO_ROOT / "dist" / "U10Zr_SFR_Web_Launcher.pdf"
    if stale_dist_pdf.exists() and stale_dist_pdf != out_pdf:
        stale_dist_pdf.unlink()

    html_content = _render_launcher_html(v, effective_url)
    engine = _render_html_to_pdf(html_content, out_pdf)

    size_kb = out_pdf.stat().st_size / 1024
    print(f"[{v.name}] Exported clickable QR launcher PDF via {engine}: {out_pdf} ({size_kb:.1f} KB)")
    return out_pdf


def export_dual_launcher_pdf(out_pdf: Path | None = None) -> Path:
    full_v = get_variant("full")
    compact_v = get_variant("streamlined")
    target_pdf = out_pdf or (REPO_ROOT / "U10Zr_SFR_Web_Launcher_Dual.pdf")
    target_pdf.parent.mkdir(parents=True, exist_ok=True)

    html_content = _render_dual_launcher_html(full_v, compact_v)
    engine = _render_html_to_pdf(html_content, target_pdf)

    size_kb = target_pdf.stat().st_size / 1024
    print(f"[dual] Exported dual-edition QR launcher PDF via {engine}: {target_pdf} ({size_kb:.1f} KB)")
    return target_pdf


def main() -> None:
    parser = argparse.ArgumentParser(description="Export clickable Cover & QR Launcher PDF(s).")
    parser.add_argument(
        "--mode",
        default="both",
        choices=["single", "dual", "both"],
        help="Launcher mode: 'single' (primary deck), 'dual' (Full + Compact stacked), or 'both' (default).",
    )
    parser.add_argument(
        "--variant",
        default=PRIMARY_WEB_VARIANT,
        choices=["original", "full", "streamlined"],
        help=f"Deck variant for single-mode launcher (default: {PRIMARY_WEB_VARIANT}).",
    )
    parser.add_argument("--url", default=None, help="Optional public presentation URL override (single mode).")
    args = parser.parse_args()
    if args.mode in ("single", "both"):
        export_launcher_pdf(variant=args.variant, url=args.url)
    if args.mode in ("dual", "both"):
        export_dual_launcher_pdf()


if __name__ == "__main__":
    main()
