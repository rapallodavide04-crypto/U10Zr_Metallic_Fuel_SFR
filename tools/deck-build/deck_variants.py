"""
Canonical registry of the three U-10Zr SFR presentation deck variants:
  - original : Frozen baseline presented originally (src/web-deck-original/, READ-ONLY; exports/original/)
  - extended : Extended Version (src/web-deck-extended/, .../extended/, Rapallo_Davide_U10Zr_SFR/01_...)
  - revised  : Revised Presentation (src/web-deck-revised/, .../revised/, Rapallo_Davide_U10Zr_SFR/02_...)

The official delivery folder `Rapallo_Davide_U10Zr_SFR/` at repo root receives all 3 final PDFs
directly (zero duplicate copies):
  - 00_Rapallo_Davide_U10Zr_Interactive_Web.pdf
  - 01_Rapallo_Davide_U10Zr_Extended_Version.pdf
  - 02_Rapallo_Davide_U10Zr_Revised_Presentation.pdf
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
EXPORTS_DIR = REPO_ROOT / "exports"
DELIVERY_DIR = REPO_ROOT / "Rapallo_Davide_U10Zr_SFR"
DUAL_LAUNCHER_OUT = DELIVERY_DIR / "00_Rapallo_Davide_U10Zr_Interactive_Web.pdf"

DEFAULT_PUBLIC_BASE_URL = "https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/"

# Variant published to docs/index.html (root URL)
PRIMARY_WEB_VARIANT = "original"
# Default editable variant for build_standalone.py / export_pdf.py when --variant is omitted
DEFAULT_EDITABLE_VARIANT = "extended"


@dataclass(frozen=True)
class DeckVariant:
    name: str
    label: str
    frozen: bool
    deck_dir: Path
    html_name: str
    standalone_out: Path
    pdf_out: Path
    docs_out: Path | None
    launcher_out: Path
    public_url: str

    @property
    def html_path(self) -> Path:
        return self.deck_dir / self.html_name


def _make_variants() -> dict[str, DeckVariant]:
    original_is_primary = PRIMARY_WEB_VARIANT == "original"
    extended_is_primary = PRIMARY_WEB_VARIANT == "extended"
    revised_is_primary = PRIMARY_WEB_VARIANT == "revised"

    return {
        "original": DeckVariant(
            name="original",
            label="Original (Frozen Baseline)",
            frozen=True,
            deck_dir=REPO_ROOT / "src" / "web-deck-original",
            html_name="U10Zr_Metallic_Fuel_SFR.html",
            standalone_out=EXPORTS_DIR / "original" / "U10Zr_SFR_Original_standalone.html",
            pdf_out=EXPORTS_DIR / "original" / "U10Zr_SFR_Original.pdf",
            docs_out=(
                REPO_ROOT / "docs" / "index.html"
                if original_is_primary
                else REPO_ROOT / "docs" / "original" / "index.html"
            ),
            launcher_out=EXPORTS_DIR / "original" / "U10Zr_SFR_Original_Web_Launcher.pdf",
            public_url=(
                DEFAULT_PUBLIC_BASE_URL
                if original_is_primary
                else f"{DEFAULT_PUBLIC_BASE_URL}original/"
            ),
        ),
        "extended": DeckVariant(
            name="extended",
            label="Extended Version",
            frozen=False,
            deck_dir=REPO_ROOT / "src" / "web-deck-extended",
            html_name="U10Zr_SFR_Extended_Version.html",
            standalone_out=EXPORTS_DIR / "U10Zr_SFR_Extended_Version_standalone.html",
            pdf_out=DELIVERY_DIR / "01_Rapallo_Davide_U10Zr_Extended_Version.pdf",
            docs_out=(
                REPO_ROOT / "docs" / "index.html"
                if extended_is_primary
                else REPO_ROOT / "docs" / "extended" / "index.html"
            ),
            launcher_out=EXPORTS_DIR / "U10Zr_SFR_Extended_Web_Launcher.pdf",
            public_url=(
                DEFAULT_PUBLIC_BASE_URL
                if extended_is_primary
                else f"{DEFAULT_PUBLIC_BASE_URL}extended/"
            ),
        ),
        "revised": DeckVariant(
            name="revised",
            label="Revised Presentation",
            frozen=False,
            deck_dir=REPO_ROOT / "src" / "web-deck-revised",
            html_name="U10Zr_SFR_Revised_Presentation.html",
            standalone_out=EXPORTS_DIR / "U10Zr_SFR_Revised_Presentation_standalone.html",
            pdf_out=DELIVERY_DIR / "02_Rapallo_Davide_U10Zr_Revised_Presentation.pdf",
            docs_out=(
                REPO_ROOT / "docs" / "index.html"
                if revised_is_primary
                else REPO_ROOT / "docs" / "revised" / "index.html"
            ),
            launcher_out=EXPORTS_DIR / "U10Zr_SFR_Revised_Web_Launcher.pdf",
            public_url=(
                DEFAULT_PUBLIC_BASE_URL
                if revised_is_primary
                else f"{DEFAULT_PUBLIC_BASE_URL}revised/"
            ),
        ),
    }


VARIANTS: dict[str, DeckVariant] = _make_variants()

VARIANT_ALIASES: dict[str, str] = {
    "full": "extended",
    "streamlined": "revised",
}


def get_variant(name: str = DEFAULT_EDITABLE_VARIANT) -> DeckVariant:
    key = name.strip().lower()
    key = VARIANT_ALIASES.get(key, key)
    if key not in VARIANTS:
        valid = ", ".join(list(VARIANTS.keys()) + list(VARIANT_ALIASES.keys()))
        raise ValueError(f"Unknown deck variant '{name}'. Valid options: {valid}")
    return VARIANTS[key]


def resolve_variants(selector: str = DEFAULT_EDITABLE_VARIANT) -> list[DeckVariant]:
    key = selector.strip().lower()
    if key == "active":
        return [VARIANTS["extended"], VARIANTS["revised"]]
    if key == "all":
        return [VARIANTS["original"], VARIANTS["extended"], VARIANTS["revised"]]
    return [get_variant(key)]
