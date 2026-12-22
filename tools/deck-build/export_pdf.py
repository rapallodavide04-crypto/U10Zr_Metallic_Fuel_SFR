"""
Export any U-10Zr SFR deck variant to a smooth-scrolling 1280x720 16:9 PDF.

Outputs by variant (see tools/deck-build/deck_variants.py):
  - extended (alias: full)       -> Rapallo_Davide_U10Zr_SFR/01_Rapallo_Davide_U10Zr_Extended_Version.pdf
  - revised (alias: streamlined) -> Rapallo_Davide_U10Zr_SFR/02_Rapallo_Davide_U10Zr_Revised_Presentation.pdf
  - original                     -> exports/original/U10Zr_SFR_Original.pdf (frozen baseline)
  - active                       -> exports Extended Version + Revised Presentation (leaves original untouched)
  - all                          -> exports all three variants

Uses Playwright Chromium if installed; otherwise falls back automatically to local
Google Chrome / Microsoft Edge headless (`--headless=new --print-to-pdf`).
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

from build_standalone import build_pdf_html, build_standalone, get_active_slide_count
from deck_variants import DEFAULT_EDITABLE_VARIANT, DeckVariant, get_variant, resolve_variants


def _find_chromium_binary() -> Path | None:
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ]
    for path in candidates:
        if path.exists():
            return path
    for cmd in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(cmd)
        if found:
            return Path(found)
    return None


def _ensure_fresh_standalone(variant: DeckVariant) -> Path:
    standalone_html = variant.standalone_out
    inputs = [
        variant.html_path,
        variant.deck_dir / "styles.css",
        variant.deck_dir / "deck.js",
        Path(__file__).resolve().parent / "build_standalone.py",
    ]
    needs_build = not standalone_html.exists()
    if not needs_build:
        out_mtime = standalone_html.stat().st_mtime
        needs_build = any(p.exists() and p.stat().st_mtime > out_mtime for p in inputs)
    if needs_build:
        build_standalone(variant)
    return standalone_html


def _export_via_playwright(html_path: Path, out_pdf: Path) -> None:
    from playwright.sync_api import sync_playwright

    url = f"{html_path.as_uri()}?export=pdf"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.goto(url, wait_until="networkidle")
        page.emulate_media(media="print")
        page.evaluate("() => document.fonts.ready")
        page.evaluate(
            "() => Promise.all(Array.from(document.images).map(img => img.decode().catch(() => {})))"
        )
        page.pdf(
            path=str(out_pdf),
            width="1280px",
            height="720px",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        browser.close()


def _export_via_headless_browser(source_html: Path, out_pdf: Path) -> None:
    binary = _find_chromium_binary()
    if binary is None:
        raise RuntimeError(
            "Neither Playwright nor a local Chrome/Edge executable was found. "
            "Install Playwright (`pip install playwright && playwright install chromium`) "
            "or Google Chrome."
        )

    if out_pdf.exists():
        out_pdf.unlink()

    url = f"{source_html.as_uri()}?export=pdf"
    with tempfile.TemporaryDirectory(prefix="u10zr_pdf_profile_") as profile_dir:
        cmd = [
            str(binary),
            "--headless=new",
            f"--user-data-dir={profile_dir}",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--no-pdf-header-footer",
            "--virtual-time-budget=6000",
            f"--print-to-pdf={out_pdf}",
            url,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0 or not out_pdf.exists() or out_pdf.stat().st_size == 0:
            raise RuntimeError(
                f"Headless browser PDF export failed (exit={res.returncode}): {res.stderr.strip()}"
            )


def export_pdf(variant: DeckVariant | str = DEFAULT_EDITABLE_VARIANT) -> Path:
    v = variant if isinstance(variant, DeckVariant) else get_variant(variant)
    _ensure_fresh_standalone(v)
    out_pdf = v.pdf_out
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="u10zr_pdf_html_") as tmp_dir:
        pdf_html = build_pdf_html(Path(tmp_dir) / f"deck_pdf_{v.name}.html", variant=v)
        try:
            import playwright  # noqa: F401

            _export_via_playwright(pdf_html, out_pdf)
            backend = "Playwright Chromium"
        except ImportError:
            _export_via_headless_browser(pdf_html, out_pdf)
            backend = "Headless Chrome/Edge"

    # Lossless PDF object deduplication (eliminates duplicate fonts/logos/resources across pages for faster scrolling)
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

    slide_count = get_active_slide_count(v)
    size_bytes = out_pdf.stat().st_size
    print(
        f"[{v.name}] Exported {slide_count}-slide smooth-scroll PDF via {backend} "
        f"({size_bytes:,} bytes / {size_bytes / 1048576:.2f} MB): {out_pdf}"
    )
    return out_pdf


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export U-10Zr SFR presentation variant(s) to PDF.")
    parser.add_argument(
        "--variant",
        default=DEFAULT_EDITABLE_VARIANT,
        choices=["original", "extended", "revised", "full", "streamlined", "active", "all"],
        help=f"Deck variant to export (default: {DEFAULT_EDITABLE_VARIANT}; 'active' = Extended Version + Revised Presentation).",
    )
    args = parser.parse_args()
    for target in resolve_variants(args.variant):
        export_pdf(target)
