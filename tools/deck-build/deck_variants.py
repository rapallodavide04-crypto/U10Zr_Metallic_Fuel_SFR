"""
Canonical registry of the three U-10Zr SFR presentation deck variants:
  - original    : Frozen baseline presented originally (src/web-deck-original/, READ-ONLY; root URL & single launcher)
  - full        : Full Technical / Approfondita (src/web-deck-full/, .../full/ & dual launcher)
  - streamlined : Streamlined / Snella (src/web-deck-streamlined/, .../streamlined/ & dual launcher)

To switch which variant is deployed to docs/index.html and the root single-QR launcher PDF
(U10Zr_SFR_Web_Launcher.pdf), change PRIMARY_WEB_VARIANT below.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PUBLIC_BASE_URL = "https://rapallodavide04-crypto.github.io/U10Zr_Metallic_Fuel_SFR/"

# Variant published to docs/index.html and root single-QR launcher U10Zr_SFR_Web_Launcher.pdf
PRIMARY_WEB_VARIANT = "original"
# Default editable variant for build_standalone.py / export_pdf.py when --variant is omitted
DEFAULT_EDITABLE_VARIANT = "full"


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
    full_is_primary = PRIMARY_WEB_VARIANT == "full"
    streamlined_is_primary = PRIMARY_WEB_VARIANT == "streamlined"

    return {
        "original": DeckVariant(
            name="original",
            label="Original (Frozen Baseline)",
            frozen=True,
            deck_dir=REPO_ROOT / "src" / "web-deck-original",
            html_name="U10Zr_Metallic_Fuel_SFR.html",
            standalone_out=REPO_ROOT / "dist" / "U10Zr_Metallic_Fuel_SFR_Original_standalone.html",
            pdf_out=REPO_ROOT / "dist" / "U10Zr_SFR_Rapallo_Original.pdf",
            docs_out=(
                REPO_ROOT / "docs" / "index.html"
                if original_is_primary
                else REPO_ROOT / "docs" / "original" / "index.html"
            ),
            launcher_out=(
                REPO_ROOT / "U10Zr_SFR_Web_Launcher.pdf"
                if original_is_primary
                else REPO_ROOT / "dist" / "U10Zr_SFR_Web_Launcher_Original.pdf"
            ),
            public_url=(
                DEFAULT_PUBLIC_BASE_URL
                if original_is_primary
                else f"{DEFAULT_PUBLIC_BASE_URL}original/"
            ),
        ),
        "full": DeckVariant(
            name="full",
            label="Full Technical (Approfondita)",
            frozen=False,
            deck_dir=REPO_ROOT / "src" / "web-deck-full",
            html_name="U10Zr_Metallic_Fuel_SFR_full.html",
            standalone_out=REPO_ROOT / "dist" / "U10Zr_Metallic_Fuel_SFR_Full_standalone.html",
            pdf_out=REPO_ROOT / "dist" / "U10Zr_SFR_Rapallo_Full_Technical.pdf",
            docs_out=(
                REPO_ROOT / "docs" / "index.html"
                if full_is_primary
                else REPO_ROOT / "docs" / "full" / "index.html"
            ),
            launcher_out=(
                REPO_ROOT / "U10Zr_SFR_Web_Launcher.pdf"
                if full_is_primary
                else REPO_ROOT / "dist" / "U10Zr_SFR_Web_Launcher_Full.pdf"
            ),
            public_url=DEFAULT_PUBLIC_BASE_URL if full_is_primary else f"{DEFAULT_PUBLIC_BASE_URL}full/",
        ),
        "streamlined": DeckVariant(
            name="streamlined",
            label="Streamlined (Snella)",
            frozen=False,
            deck_dir=REPO_ROOT / "src" / "web-deck-streamlined",
            html_name="U10Zr_Metallic_Fuel_SFR_streamlined.html",
            standalone_out=REPO_ROOT / "dist" / "U10Zr_Metallic_Fuel_SFR_Streamlined_standalone.html",
            pdf_out=REPO_ROOT / "dist" / "U10Zr_SFR_Rapallo_Streamlined.pdf",
            docs_out=(
                REPO_ROOT / "docs" / "index.html"
                if streamlined_is_primary
                else REPO_ROOT / "docs" / "streamlined" / "index.html"
            ),
            launcher_out=(
                REPO_ROOT / "U10Zr_SFR_Web_Launcher.pdf"
                if streamlined_is_primary
                else REPO_ROOT / "dist" / "U10Zr_SFR_Web_Launcher_Streamlined.pdf"
            ),
            public_url=(
                DEFAULT_PUBLIC_BASE_URL
                if streamlined_is_primary
                else f"{DEFAULT_PUBLIC_BASE_URL}streamlined/"
            ),
        ),
    }


VARIANTS: dict[str, DeckVariant] = _make_variants()


def get_variant(name: str = DEFAULT_EDITABLE_VARIANT) -> DeckVariant:
    key = name.strip().lower()
    if key not in VARIANTS:
        valid = ", ".join(VARIANTS.keys())
        raise ValueError(f"Unknown deck variant '{name}'. Valid options: {valid}")
    return VARIANTS[key]


def resolve_variants(selector: str = DEFAULT_EDITABLE_VARIANT) -> list[DeckVariant]:
    key = selector.strip().lower()
    if key == "active":
        return [VARIANTS["full"], VARIANTS["streamlined"]]
    if key == "all":
        return [VARIANTS["original"], VARIANTS["full"], VARIANTS["streamlined"]]
    return [get_variant(key)]
