"""
Export the optimized standalone offline deck (dist/U10Zr_Metallic_Fuel_SFR_standalone.html?export=pdf)
to dist/U10Zr_SFR_Rapallo.pdf (15 pages, 1280x720 16:9).

Automatically rebuilds the standalone bundle first if missing or stale so the PDF always receives
all 11 offline WOFF2 fonts, deduplicated branding assets, and Retina-safe 2400px JPEG figures
(native DCTDecode passthrough -> crisp 300 DPI output at ~3-6 MB instead of ~28+ MB).

Uses Playwright Chromium if installed; otherwise falls back automatically to local
Google Chrome / Microsoft Edge headless (`--headless=new --print-to-pdf`).
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

from build_standalone import build_pdf_html, build_standalone, get_active_slide_count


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


def _ensure_fresh_standalone(repo_root: Path) -> Path:
    deck_dir = repo_root / "src" / "web-deck"
    standalone_html = repo_root / "dist" / "U10Zr_Metallic_Fuel_SFR_standalone.html"
    inputs = [
        deck_dir / "U10Zr_Metallic_Fuel_SFR.html",
        deck_dir / "styles.css",
        deck_dir / "deck.js",
        deck_dir / "build_standalone.py",
    ]
    needs_build = not standalone_html.exists()
    if not needs_build:
        out_mtime = standalone_html.stat().st_mtime
        needs_build = any(p.exists() and p.stat().st_mtime > out_mtime for p in inputs)
    if needs_build:
        build_standalone()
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


def export_pdf() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    _ensure_fresh_standalone(repo_root)
    out_pdf = repo_root / "dist" / "U10Zr_SFR_Rapallo.pdf"
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="u10zr_pdf_html_") as tmp_dir:
        pdf_html = build_pdf_html(Path(tmp_dir) / "deck_pdf.html")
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

    slide_count = get_active_slide_count(Path(__file__).resolve().parent)
    size_bytes = out_pdf.stat().st_size
    print(f"Exported {slide_count}-slide smooth-scroll PDF via {backend} ({size_bytes:,} bytes / {size_bytes / 1048576:.2f} MB): {out_pdf}")


if __name__ == "__main__":
    export_pdf()
