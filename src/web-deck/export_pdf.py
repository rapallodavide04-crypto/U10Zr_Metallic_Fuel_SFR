"""
Export src/web-deck/U10Zr_Metallic_Fuel_SFR.html?export=pdf (or the standalone offline bundle)
to dist/U10Zr_SFR_Rapallo.pdf (14 pages, 1280x720 16:9).

Uses Playwright Chromium if installed; otherwise falls back automatically to local
Google Chrome / Microsoft Edge headless (`--headless=new --print-to-pdf`).
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path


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


def _export_via_playwright(html_path: Path, out_pdf: Path) -> None:
    from playwright.sync_api import sync_playwright

    url = f"{html_path.as_uri()}?export=pdf"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.goto(url, wait_until="networkidle")
        page.emulate_media(media="print")
        page.evaluate("() => document.fonts.ready")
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
    src_html = repo_root / "src" / "web-deck" / "U10Zr_Metallic_Fuel_SFR.html"
    standalone_html = repo_root / "dist" / "U10Zr_Metallic_Fuel_SFR_standalone.html"
    out_pdf = repo_root / "dist" / "U10Zr_SFR_Rapallo.pdf"
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    try:
        import playwright  # noqa: F401

        _export_via_playwright(src_html, out_pdf)
        backend = "Playwright Chromium"
    except ImportError:
        # Prefer standalone bundle so all 11 local WOFF2 fonts & assets render offline cleanly
        target_html = standalone_html if standalone_html.exists() else src_html
        _export_via_headless_browser(target_html, out_pdf)
        backend = "Headless Chrome/Edge"

    print(f"Exported 14-slide PDF via {backend} ({out_pdf.stat().st_size:,} bytes): {out_pdf}")


if __name__ == "__main__":
    export_pdf()
