"""Jinja2 + WeasyPrint HTML-to-PDF rendering for all 5 buyer templates."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape
import weasyprint

from .assets import generate_code128_data_uri


TEMPLATE_MAP = {
    "buyer_1": "buyer_1_sirclo.html",
    "buyer_2": "buyer_2_astro.html",
    "buyer_3": "buyer_3_gdn.html",
    "buyer_4": "buyer_4_lazada.html",
    "buyer_5": "buyer_5_shopee.html",
}

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"


def create_jinja_env() -> Environment:
    return Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
    )


def render_po_pdf(
    po_data: dict[str, Any],
    assets: dict[str, str],
    output_pdf_path: Path,
    jinja_env: Environment | None = None,
) -> Path:
    """Render a single PO payload to PDF using its buyer's Jinja2 template."""
    buyer_id = po_data["buyer_id"]
    template_name = TEMPLATE_MAP[buyer_id]
    env = jinja_env or create_jinja_env()
    template = env.get_template(template_name)

    ctx: dict[str, Any] = {"po": po_data, "assets": assets}
    if buyer_id == "buyer_4":
        ctx["barcode_uri"] = generate_code128_data_uri(po_data["po_number"])

    html_str = template.render(**ctx)
    output_pdf_path.parent.mkdir(parents=True, exist_ok=True)
    weasyprint.HTML(string=html_str).write_pdf(str(output_pdf_path))
    return output_pdf_path
