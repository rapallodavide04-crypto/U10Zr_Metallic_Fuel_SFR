"""
Build self-contained, offline-ready single-file HTML bundles for any U-10Zr SFR deck variant.

Variants (defined in tools/deck-build/deck_variants.py):
  - extended (alias: full)       : src/web-deck-extended/U10Zr_SFR_Extended_Version.html
                                   -> exports/U10Zr_SFR_Extended_Version_standalone.html + docs/extended/index.html
  - revised (alias: streamlined) : src/web-deck-revised/U10Zr_SFR_Revised_Presentation.html
                                   -> exports/U10Zr_SFR_Revised_Presentation_standalone.html + docs/revised/index.html
  - original                     : src/web-deck-original/U10Zr_Metallic_Fuel_SFR.html (frozen baseline)
                                   -> exports/original/U10Zr_SFR_Original_standalone.html + docs/index.html
  - active                       : builds both editable variants (Extended Version + Revised Presentation), leaving original untouched
  - all                          : builds all three variants

Usage:
  py -3 tools/deck-build/build_standalone.py --variant full
  py -3 tools/deck-build/build_standalone.py --variant streamlined
  py -3 tools/deck-build/build_standalone.py --variant active
  py -3 tools/deck-build/build_standalone.py --variant full --url "https://..." --no-optimize
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import mimetypes
import re
from collections import Counter
from pathlib import Path

from deck_variants import (
    DEFAULT_EDITABLE_VARIANT,
    REPO_ROOT,
    DeckVariant,
    get_variant,
    resolve_variants,
)

MIME_OVERRIDES = {
    ".svg": "image/svg+xml",
    ".avif": "image/avif",
    ".webp": "image/webp",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".woff2": "font/woff2",
}

TRANSPARENT_1PX_GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"

# Retina-safe long-edge caps (pixels) — masters in assets/ remain untouched
MAX_EDGE_FIGURE = 2400
MAX_EDGE_PHOTO = 1920
JPEG_QUALITY = 88

# Smooth-scrolling PDF profile (baseline single-pass DCTDecode, ~240-280 DPI on 1280x720 slides)
PDF_MAX_EDGE_FIGURE = 1500
PDF_MAX_EDGE_PHOTO = 1280
PDF_MAX_EDGE_LOGO = 280
PDF_JPEG_QUALITY = 84


def get_active_slide_count(variant: DeckVariant | str = DEFAULT_EDITABLE_VARIANT) -> int:
    """Return active slide count based on the generic DISABLED_SLIDES list in deck.js."""
    v = variant if isinstance(variant, DeckVariant) else get_variant(variant)
    html = v.html_path.read_text(encoding="utf-8-sig")
    js = (v.deck_dir / "deck.js").read_text(encoding="utf-8-sig")
    slide_ids = re.findall(r'<section\s+class="slide\b[^>]*\bdata-slide-id="([^"]+)"', html)
    if not slide_ids:
        return len(re.findall(r'<section\s+class="slide\b', html))
    disabled: set[str] = set()
    match = re.search(r"const\s+DISABLED_SLIDES\s*=\s*\[([^\]]*)\]", js)
    if match:
        disabled.update(re.findall(r"""["']([^"']+)["']""", match.group(1)))
    return sum(1 for sid in slide_ids if sid not in disabled)


def raw_to_data_uri(asset_path: Path) -> tuple[str, int]:
    raw = asset_path.read_bytes()
    ext = asset_path.suffix.lower()
    mime = MIME_OVERRIDES.get(ext) or mimetypes.guess_type(str(asset_path))[0] or "application/octet-stream"
    encoded = base64.b64encode(raw).decode("ascii")
    return f"data:{mime};base64,{encoded}", len(raw)


def optimize_image_to_data_uri(
    asset_path: Path, repo_root: Path, *, pdf_mode: bool = False
) -> tuple[str, int, str]:
    """
    Non-destructive in-memory Retina-safe resize + compression for standalone HTML & PDF.
    Never modifies files on disk in assets/.
    In pdf_mode, emits baseline (non-progressive) 4:2:0 JPEG & compact PNG logos for fast
    single-pass hardware DCTDecode and minimal RAM on mobile/tablet/desktop PDF viewers.
    Returns (data_uri, encoded_raw_bytes, summary_note).
    """
    ext = asset_path.suffix.lower()
    orig_bytes = asset_path.stat().st_size

    # Keep SVG and fonts lossless; resize branding PNGs in pdf_mode to reduce per-page SMask RAM
    if ext in (".svg", ".woff2") or (ext == ".png" and not pdf_mode):
        uri, nbytes = raw_to_data_uri(asset_path)
        return uri, nbytes, f"lossless ({nbytes / 1024:.1f} KB)"

    if ext not in (".jpg", ".jpeg", ".webp", ".avif", ".png"):
        uri, nbytes = raw_to_data_uri(asset_path)
        return uri, nbytes, f"raw ({nbytes / 1024:.1f} KB)"

    try:
        from PIL import Image, ImageOps
    except ImportError:
        uri, nbytes = raw_to_data_uri(asset_path)
        return uri, nbytes, f"raw (Pillow missing; {nbytes / 1024:.1f} KB)"

    rel_parts = asset_path.relative_to(repo_root).parts
    is_figure = "figures" in rel_parts
    if pdf_mode:
        if ext == ".png":
            max_edge = PDF_MAX_EDGE_LOGO
        else:
            max_edge = PDF_MAX_EDGE_FIGURE if is_figure else PDF_MAX_EDGE_PHOTO
        jpeg_q = PDF_JPEG_QUALITY
    else:
        max_edge = MAX_EDGE_FIGURE if is_figure else MAX_EDGE_PHOTO
        jpeg_q = JPEG_QUALITY

    with Image.open(asset_path) as im:
        im = ImageOps.exif_transpose(im)
        orig_w, orig_h = im.size
        long_edge = max(orig_w, orig_h)
        if long_edge > max_edge:
            scale = max_edge / long_edge
            new_size = (max(1, round(orig_w * scale)), max(1, round(orig_h * scale)))
            im = im.resize(new_size, Image.Resampling.LANCZOS)
        else:
            new_size = (orig_w, orig_h)

        # Preserve transparency only if actually present; scientific plots/photos are opaque RGB
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        if has_alpha:
            buf = io.BytesIO()
            im.save(buf, format="PNG", optimize=True)
            out_bytes = buf.getvalue()
            mime = "image/png"
            fmt_tag = "PNG"
        else:
            if im.mode != "RGB":
                im = im.convert("RGB")
            buf = io.BytesIO()
            # Web bundle: 4:4:4 progressive JPEG for crisp 200% Lightbox zoom.
            # PDF bundle: baseline (non-progressive) 4:2:0 JPEG for instant single-pass PDF scrolling.
            subsampling = 2 if (pdf_mode or not is_figure) else 0
            progressive = not pdf_mode
            im.save(
                buf,
                format="JPEG",
                quality=jpeg_q,
                optimize=True,
                progressive=progressive,
                subsampling=subsampling,
            )
            out_bytes = buf.getvalue()
            mime = "image/jpeg"
            mode_tag = "baseline" if not progressive else "prog"
            fmt_tag = f"JPEG q{jpeg_q} {'4:4:4' if subsampling == 0 else '4:2:0'} {mode_tag}"

    encoded = base64.b64encode(out_bytes).decode("ascii")
    note = (
        f"{orig_w}x{orig_h} -> {new_size[0]}x{new_size[1]} {fmt_tag} "
        f"({orig_bytes / 1024:.1f} KB -> {len(out_bytes) / 1024:.1f} KB)"
    )
    return f"data:{mime};base64,{encoded}", len(out_bytes), note


def _assemble_bundled_html(
    variant: DeckVariant,
    web_url: str | None = None,
    *,
    optimize: bool = True,
    pdf_mode: bool = False,
    quiet: bool = False,
) -> tuple[str, Path, int, int, int, int]:
    deck_dir = variant.deck_dir
    repo_root = REPO_ROOT

    html_path = variant.html_path
    css_path = deck_dir / "styles.css"
    js_path = deck_dir / "deck.js"
    gsap_path = deck_dir / "vendor" / "gsap.min.js"
    fonts_css_path = deck_dir / "vendor" / "fonts.css"

    html = html_path.read_text(encoding="utf-8-sig")
    css = css_path.read_text(encoding="utf-8-sig")
    js = js_path.read_text(encoding="utf-8-sig")
    gsap_js = gsap_path.read_text(encoding="utf-8-sig")

    # 0. Replace external Google Fonts links with inline base64 WOFF2 @font-face rules
    font_count = 0
    if fonts_css_path.exists():
        fonts_css = fonts_css_path.read_text(encoding="utf-8-sig")
        font_url_pattern = re.compile(r"url\('(fonts/[^']+\.woff2)'\)")

        def replace_font(match: re.Match[str]) -> str:
            nonlocal font_count
            fpath = (fonts_css_path.parent / match.group(1)).resolve()
            if not fpath.exists():
                raise FileNotFoundError(f"Missing local font referenced in fonts.css: {fpath}")
            font_count += 1
            uri, _ = raw_to_data_uri(fpath)
            return f"url('{uri}')"

        fonts_css = font_url_pattern.sub(replace_font, fonts_css)
        gfont_links_pattern = re.compile(
            r'(?:\s*<link\s+rel="preconnect"\s+href="https://fonts\.g(?:oogleapis|static)\.com"[^>]*>\s*)+'
            r'\s*<link\s+href="https://fonts\.googleapis\.com/css2\?[^"]+"\s+rel="stylesheet"\s*/?>'
        )
        if not gfont_links_pattern.search(html):
            raise RuntimeError(f"Could not find Google Fonts <link> tags in {html_path}")
        html = gfont_links_pattern.sub(lambda _: f"\n  <style>\n{fonts_css}\n  </style>", html, count=1)

    # 1. Inline styles.css
    css_link_pattern = re.compile(r'<link\s+rel="stylesheet"\s+href="styles\.css"\s*/?>')
    if not css_link_pattern.search(html):
        raise RuntimeError(f'Could not find <link rel="stylesheet" href="styles.css" /> in {html_path}')
    html = css_link_pattern.sub(lambda _: f"<style>\n{css}\n  </style>", html, count=1)

    # 2. Remove external GSAP & deck.js script tags from <head>
    gsap_pattern = re.compile(r'\s*<script\s+src="(?:vendor/gsap\.min\.js|https://[^"]*gsap\.min\.js)"\s+defer></script>')
    if not gsap_pattern.search(html):
        raise RuntimeError(f"Could not find GSAP <script> tag in {html_path}")
    html = gsap_pattern.sub("", html, count=1)

    deck_js_pattern = re.compile(r'\s*<script\s+src="deck\.js"\s+defer></script>')
    if not deck_js_pattern.search(html):
        raise RuntimeError(f'Could not find <script src="deck.js" defer></script> in {html_path}')
    html = deck_js_pattern.sub("", html, count=1)

    # 3. Inline all local ../../assets/... images with deduplication + optimization
    asset_pattern = re.compile(r'src="(\.\./\.\./assets/[^"]+)"')
    all_matches = asset_pattern.findall(html)
    ref_counts = Counter(all_matches)

    asset_cache: dict[str, str] = {}
    dedup_registry: dict[str, str] = {}
    dedup_keys: dict[str, str] = {}
    embedded_count = 0
    dedup_saved_refs = 0

    if not quiet:
        profile_lbl = "PDF smooth-scroll profile" if pdf_mode else "Retina web/standalone profile"
        print(f"[{variant.name}] Asset optimization & deduplication ({profile_lbl}; masters in assets/ untouched):")
    for rel, count in sorted(ref_counts.items()):
        resolved = (deck_dir / rel).resolve()
        if not resolved.exists():
            raise FileNotFoundError(f"Missing local asset referenced in HTML: {resolved}")
        if optimize:
            uri, _, note = optimize_image_to_data_uri(resolved, repo_root, pdf_mode=pdf_mode)
        else:
            uri, nbytes = raw_to_data_uri(resolved)
            note = f"raw ({nbytes / 1024:.1f} KB)"
        asset_cache[rel] = uri
        if count > 1:
            key = f"a{len(dedup_keys)}"
            dedup_keys[rel] = key
            dedup_registry[key] = uri
            dedup_saved_refs += count - 1
            if not quiet:
                print(f"  [dedup x{count:2d}] {resolved.name:36s} {note}")
        else:
            if not quiet:
                print(f"  [inline x1] {resolved.name:36s} {note}")

    def replace_asset(match: re.Match[str]) -> str:
        nonlocal embedded_count
        rel = match.group(1)
        embedded_count += 1
        if rel in dedup_keys:
            return f'src="{TRANSPARENT_1PX_GIF}" data-asset="{dedup_keys[rel]}"'
        return f'src="{asset_cache[rel]}"'

    html = asset_pattern.sub(replace_asset, html)

    # 4. Inject synchronous asset-hydration script BEFORE GSAP & deck.js right before </body>
    hydration_block = ""
    if dedup_registry:
        registry_json = json.dumps(dedup_registry, separators=(",", ":")).replace("</", "<\\/")
        hydration_block = (
            "  <script>\n"
            f"(function(){{var A={registry_json};"
            "document.querySelectorAll('img[data-asset]').forEach(function(i){"
            "var u=A[i.getAttribute('data-asset')];if(u)i.src=u;});})();\n"
            "  </script>\n"
        )

    safe_gsap = gsap_js.replace("</script", "<\\/script")
    safe_deck = js.replace("</script", "<\\/script")
    if "</body>" not in html:
        raise RuntimeError(f"Could not find </body> in {html_path}")
    html = html.replace(
        "</body>",
        f"{hydration_block}  <script>\n{safe_gsap}\n  </script>\n  <script>\n{safe_deck}\n  </script>\n</body>",
        1,
    )

    # 5. Update the PDF web link URL (explicit --url overrides variant default)
    effective_url = web_url or variant.public_url
    if effective_url:
        html = re.sub(
            r'(<a\s+class="pdf-web-link"\s+href=")[^"]+(")',
            rf"\g<1>{effective_url}\g<2>",
            html,
            count=1,
        )

    # Sanity check: ensure no unresolved relative asset/script/style paths remain
    leftover = re.findall(r'(?:src|href)="(?:\.\./|styles\.css|deck\.js|vendor/)[^"]*"', html)
    if leftover:
        raise RuntimeError(f"Unresolved local references remain in standalone HTML: {leftover}")

    return html, repo_root, len(ref_counts), embedded_count, dedup_saved_refs, font_count


def build_pdf_html(
    out_path: Path,
    variant: DeckVariant | str = DEFAULT_EDITABLE_VARIANT,
    web_url: str | None = None,
) -> Path:
    """Build a temporary smooth-scrolling PDF-optimized HTML bundle for the requested variant."""
    v = variant if isinstance(variant, DeckVariant) else get_variant(variant)
    html, _, _, _, _, _ = _assemble_bundled_html(v, web_url, optimize=True, pdf_mode=True, quiet=False)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    return out_path


def build_standalone(
    variant: DeckVariant | str = DEFAULT_EDITABLE_VARIANT,
    web_url: str | None = None,
    optimize: bool = True,
) -> tuple[Path, Path | None]:
    v = variant if isinstance(variant, DeckVariant) else get_variant(variant)
    html, _, unique_count, embedded_count, dedup_saved_refs, font_count = _assemble_bundled_html(
        v, web_url, optimize=optimize, pdf_mode=False, quiet=False
    )

    dist_out = v.standalone_out
    dist_out.parent.mkdir(parents=True, exist_ok=True)
    dist_out.write_text(html, encoding="utf-8")

    docs_out = v.docs_out
    if docs_out is not None:
        docs_out.parent.mkdir(parents=True, exist_ok=True)
        docs_out.write_text(html, encoding="utf-8")

    # Maintain lightweight instant redirects from legacy /full/ and /streamlined/ URLs
    legacy_redirects = {
        "extended": (REPO_ROOT / "docs" / "full" / "index.html", "../extended/"),
        "revised": (REPO_ROOT / "docs" / "streamlined" / "index.html", "../revised/"),
    }
    if v.name in legacy_redirects:
        legacy_path, rel_target = legacy_redirects[v.name]
        if legacy_path != docs_out:
            legacy_path.parent.mkdir(parents=True, exist_ok=True)
            redirect_html = (
                "<!DOCTYPE html>\n"
                '<html lang="en">\n<head>\n'
                '  <meta charset="UTF-8" />\n'
                f'  <meta http-equiv="refresh" content="0; url={rel_target}" />\n'
                f'  <link rel="canonical" href="{v.public_url}" />\n'
                f"  <title>Redirecting to {v.label}…</title>\n"
                f'  <script>window.location.replace("{rel_target}" + window.location.hash);</script>\n'
                "</head>\n<body>\n"
                f'  <p>Redirecting to <a href="{rel_target}">{v.label}</a>…</p>\n'
                "</body>\n</html>\n"
            )
            legacy_path.write_text(redirect_html, encoding="utf-8")

    print(
        f"[{v.name}] Embedded {unique_count} unique assets ({embedded_count} refs, {dedup_saved_refs} duplicates eliminated) "
        f"+ {font_count} WOFF2 fonts + CSS + GSAP + deck.js"
    )
    print(f"[{v.name}] Standalone HTML ({dist_out.stat().st_size:,} bytes / {dist_out.stat().st_size / 1048576:.2f} MB): {dist_out}")
    if docs_out is not None:
        print(f"[{v.name}] Web deploy HTML ({docs_out.stat().st_size:,} bytes / {docs_out.stat().st_size / 1048576:.2f} MB): {docs_out}")
    return dist_out, docs_out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build standalone offline/web HTML bundle(s).")
    parser.add_argument(
        "--variant",
        default=DEFAULT_EDITABLE_VARIANT,
        choices=["original", "extended", "revised", "full", "streamlined", "active", "all"],
        help=f"Deck variant to build (default: {DEFAULT_EDITABLE_VARIANT}; 'active' = Extended Version + Revised Presentation).",
    )
    parser.add_argument("--url", help="Public HTTPS URL override for the PDF cover link", default=None)
    parser.add_argument(
        "--no-optimize",
        action="store_true",
        help="Disable Retina-safe resizing/recompression and embed raw master assets (deduplication still active)",
    )
    args = parser.parse_args()
    for target in resolve_variants(args.variant):
        build_standalone(target, web_url=args.url, optimize=not args.no_optimize)
