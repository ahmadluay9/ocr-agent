"""Manage visual assets (dummy buyer SVG logos, signature, Code128 barcodes)."""

from __future__ import annotations

import base64
import glob
import io
from pathlib import Path

import barcode
from barcode.writer import ImageWriter
import pymupdf


def _svg_data_uri(svg_markup: str) -> str:
    b64 = base64.b64encode(svg_markup.strip().encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"


# Crisp vector SVG logos with dummy buyer brand names matching each template's palette & proportions
DUMMY_SVG_LOGOS: dict[str, str] = {
    # Buyer 1 (Page 1 left): NUSACART COMMERCE (teal icon + teal/gold wordmark)
    "buyer1_commerce": """
<svg xmlns="http://www.w3.org/2000/svg" width="274" height="73" viewBox="0 0 274 73">
  <circle cx="36" cy="36.5" r="30" fill="#20a9c8"/>
  <circle cx="36" cy="36.5" r="22" fill="none" stroke="#ffffff" stroke-width="4.5"/>
  <path d="M26 44 V29 L46 44 V29" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="76" y="40" font-family="DejaVu Sans, Arial, sans-serif" font-size="30" font-weight="700" fill="#20a9c8" letter-spacing="1.2">NUSACART</text>
  <text x="78" y="61" font-family="DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="600" fill="#d9ad54" letter-spacing="4.8">COMMERCE</text>
</svg>
""",
    # Buyer 1 (Page 1 right): NEXLINK Powered by NUSACART (royal indigo box)
    "buyer1_partner": """
<svg xmlns="http://www.w3.org/2000/svg" width="206" height="71" viewBox="0 0 206 71">
  <rect width="206" height="71" fill="#3236b8"/>
  <text x="103" y="42" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="31" font-weight="700" fill="#ffffff" letter-spacing="2.2">NEXLINK</text>
  <text x="103" y="60" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.5" fill="#dce1ff" letter-spacing="0.8">Powered by NUSACART</text>
</svg>
""",
    # Buyer 1 (Page 2): NUSACART blue logo
    "buyer1_blue": """
<svg xmlns="http://www.w3.org/2000/svg" width="320" height="90" viewBox="0 0 320 90">
  <circle cx="44" cy="45" r="34" fill="#218cc4"/>
  <circle cx="44" cy="45" r="24" fill="none" stroke="#ffffff" stroke-width="5"/>
  <path d="M33 54 V36 L55 54 V36" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="92" y="58" font-family="DejaVu Sans, Arial, sans-serif" font-size="36" font-weight="700" fill="#218cc4" letter-spacing="1.5">NUSACART</text>
</svg>
""",
    # Buyer 2: KILAT sleek slanted black wordmark
    "buyer2_logo": """
<svg xmlns="http://www.w3.org/2000/svg" width="220" height="52" viewBox="0 0 220 52">
  <g transform="skewX(-16) translate(14, 0)">
    <text x="6" y="40" font-family="DejaVu Sans, Arial, sans-serif" font-size="40" font-weight="900" fill="#1e1e1e" letter-spacing="3">KILAT</text>
    <polygon points="154,10 168,10 158,25 169,25 151,44 156,29 147,29" fill="#1e1e1e"/>
  </g>
</svg>
""",
    # Buyer 3: CND CAKRAWALA NIAGA DIGITAL (blue/teal globe swoosh + wordmark)
    "buyer3_logo": """
<svg xmlns="http://www.w3.org/2000/svg" width="460" height="115" viewBox="0 0 460 115">
  <defs>
    <linearGradient id="cndBlue" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#35b7d9"/>
      <stop offset="100%" stop-color="#1467b3"/>
    </linearGradient>
    <radialGradient id="cndSun" cx="40%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#fff078"/>
      <stop offset="100%" stop-color="#f2b705"/>
    </radialGradient>
  </defs>
  <path d="M98,25 C68,6 22,22 18,58 C14,94 56,108 98,94 C112,89 116,74 102,68 C82,60 54,68 48,54 C44,44 64,34 86,36 C100,37 108,31 98,25 Z" fill="url(#cndBlue)"/>
  <circle cx="66" cy="48" r="10" fill="url(#cndSun)"/>
  <text x="128" y="64" font-family="DejaVu Sans, Arial, sans-serif" font-size="48" font-weight="700" fill="#1778c2" letter-spacing="4">CND</text>
  <text x="130" y="92" font-family="DejaVu Sans, Arial, sans-serif" font-size="17" font-weight="600" fill="#1778c2" letter-spacing="1.8">CAKRAWALA NIAGA DIGITAL</text>
</svg>
""",
    # Buyer 4: Megaza (orange-pink gradient heart/prism emblem + navy wordmark)
    "buyer4_logo": """
<svg xmlns="http://www.w3.org/2000/svg" width="360" height="96" viewBox="0 0 360 96">
  <defs>
    <linearGradient id="mgzGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ff6b00"/>
      <stop offset="55%" stop-color="#ff2e63"/>
      <stop offset="100%" stop-color="#d600a8"/>
    </linearGradient>
  </defs>
  <path d="M52,24 L76,10 C84,6 94,11 94,20 L94,54 C94,61 90,68 83,72 L52,90 L21,72 C14,68 10,61 10,54 L10,20 C10,11 20,6 28,10 Z" fill="url(#mgzGrad)"/>
  <polygon points="52,24 94,20 94,54 52,90" fill="#ff008c" opacity="0.28"/>
  <text x="114" y="66" font-family="DejaVu Sans, Arial, sans-serif" font-size="50" font-weight="700" fill="#10146b" letter-spacing="0.5">Megaza</text>
</svg>
""",
    # Buyer 5: Pasarku (orange shopping bag with P + Pasarku wordmark)
    "buyer5_logo": """
<svg xmlns="http://www.w3.org/2000/svg" width="84" height="86" viewBox="0 0 84 86">
  <rect x="0.5" y="0.5" width="83" height="85" fill="#ffffff" stroke="#e4e4e4" stroke-width="1"/>
  <path d="M31,22 C31,11 53,11 53,22" fill="none" stroke="#ee4d2d" stroke-width="4" stroke-linecap="round"/>
  <path d="M19,21 L65,21 L62,62 C61.6,65.5 58.8,68 55.3,68 L28.7,68 C25.2,68 22.4,65.5 22,62 Z" fill="#ee4d2d"/>
  <text x="42" y="55" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="31" font-weight="700" fill="#ffffff">P</text>
  <text x="42" y="81" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="13.5" font-weight="700" fill="#ee4d2d">Pasarku</text>
</svg>
""",
}


def _find_buyer_pdf(example_po_dir: Path, buyer_folder: str) -> Path:
    matches = sorted(glob.glob(str(example_po_dir / buyer_folder / "*.pdf")))
    if not matches:
        raise FileNotFoundError(
            f"No template PDF found in {example_po_dir / buyer_folder}"
        )
    return Path(matches[0])


def _save_xref_image(doc: pymupdf.Document, img_info: tuple, out_path: Path) -> None:
    xref, smask = img_info[0], img_info[1]
    if smask > 0:
        pix0 = pymupdf.Pixmap(doc, xref)
        mask = pymupdf.Pixmap(doc, smask)
        pix = pymupdf.Pixmap(pix0, mask)
        pix.save(str(out_path))
    else:
        base = doc.extract_image(xref)
        out_path.write_bytes(base["image"])


def ensure_signature_asset(example_po_dir: Path, assets_dir: Path) -> Path:
    """Extract the handwritten approval signature from buyer_5 template PDF."""
    assets_dir.mkdir(parents=True, exist_ok=True)
    sig_path = assets_dir / "buyer5_signature.png"
    if sig_path.exists():
        return sig_path
    with pymupdf.open(_find_buyer_pdf(example_po_dir, "buyer_5")) as doc:
        if len(doc) > 1:
            p2_imgs = doc[1].get_images(full=True)
            if p2_imgs:
                _save_xref_image(doc, p2_imgs[0], sig_path)
    return sig_path


def asset_to_data_uri(path: Path) -> str:
    """Read an image file and return a base64 data URI for inline HTML embedding."""
    ext = path.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def load_asset_data_uris(example_po_dir: Path, assets_dir: Path) -> dict[str, str]:
    """Return all dummy SVG logo data URIs plus the approval signature asset."""
    uris = {k: _svg_data_uri(svg) for k, svg in DUMMY_SVG_LOGOS.items()}
    sig_path = ensure_signature_asset(example_po_dir, assets_dir)
    if sig_path.exists():
        uris["buyer5_signature"] = asset_to_data_uri(sig_path)
    return uris


def generate_code128_data_uri(value: str) -> str:
    """Generate a clean Code128 barcode PNG as a base64 data URI (no caption text)."""
    code128 = barcode.get("code128", value, writer=ImageWriter())
    buf = io.BytesIO()
    code128.write(
        buf,
        options={
            "write_text": False,
            "module_width": 0.35,
            "module_height": 14.0,
            "quiet_zone": 1.5,
            "dpi": 200,
        },
    )
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"
