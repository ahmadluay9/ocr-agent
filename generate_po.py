#!/usr/bin/env python3
"""Generate dummy Purchase Order PDFs based on templates in data/example_po/.

Usage:
    uv run python generate_po.py --count 100
    uv run python generate_po.py --count 10 --buyers buyer_1 buyer_2
    uv run python generate_po.py --count 100 --single-supplier softex --seed 42
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import os
from pathlib import Path
import random
import time
from typing import Any

from ocr_agent_po_gen.assets import load_asset_data_uris
from ocr_agent_po_gen.catalog import PRODUCT_CATALOG, SUPPLIERS
from ocr_agent_po_gen.data_generator import BUYER_GENERATORS
from ocr_agent_po_gen.renderers import create_jinja_env, render_po_pdf

# Worker-process globals so Jinja2 env and asset URIs are initialized once per process
_WORKER_ASSETS: dict[str, str] = {}
_WORKER_JINJA = None


def _init_worker(assets: dict[str, str]) -> None:
    global _WORKER_ASSETS, _WORKER_JINJA
    _WORKER_ASSETS = assets
    _WORKER_JINJA = create_jinja_env()


def _render_job(job: tuple[dict[str, Any], str, str | None]) -> tuple[str, str]:
    po_data, pdf_path_str, meta_path_str = job
    pdf_path = Path(pdf_path_str)
    render_po_pdf(po_data, _WORKER_ASSETS, pdf_path, jinja_env=_WORKER_JINJA)
    if meta_path_str:
        meta_path = Path(meta_path_str)
        meta_path.parent.mkdir(parents=True, exist_ok=True)
        meta_path.write_text(
            json.dumps(po_data, indent=2, ensure_ascii=False), encoding="utf-8"
        )
    return po_data["buyer_id"], pdf_path_str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate realistic dummy Purchase Order PDFs for each buyer template."
    )
    parser.add_argument(
        "--count",
        type=int,
        default=100,
        help="Number of PO documents to generate per buyer (default: 100).",
    )
    parser.add_argument(
        "--buyers",
        nargs="+",
        choices=sorted(BUYER_GENERATORS.keys()),
        default=sorted(BUYER_GENERATORS.keys()),
        help="Which buyers to generate POs for (default: all 5 buyers).",
    )
    parser.add_argument(
        "--example-dir",
        type=Path,
        default=Path("data/example_po"),
        help="Directory containing example buyer_1..buyer_5 template PDFs.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("data/generated_po"),
        help="Output directory for generated PDFs and metadata.",
    )
    parser.add_argument(
        "--assets-dir",
        type=Path,
        default=Path("assets/logos"),
        help="Cache directory for extracted buyer logos/signatures.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=202501,
        help="Random seed for reproducible generation (default: 202501).",
    )
    parser.add_argument(
        "--single-supplier",
        choices=sorted(SUPPLIERS.keys()),
        default=None,
        help="Optional: lock all POs to a single supplier key (e.g. 'softex') while still varying products.",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=min(8, max(1, (os.cpu_count() or 4) - 1)),
        help="Parallel worker processes for PDF rendering.",
    )
    parser.add_argument(
        "--no-metadata",
        action="store_true",
        help="Skip writing per-PO ground-truth JSON and manifest.jsonl.",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Remove previously generated PDFs for selected buyers before generating.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.count < 1:
        raise SystemExit("--count must be >= 1")

    t0 = time.perf_counter()
    print(
        f"Catalog loaded: {len(PRODUCT_CATALOG)} unique products across {len(SUPPLIERS)} suppliers."
    )
    assets = load_asset_data_uris(args.example_dir, args.assets_dir)
    print(f"Loaded {len(assets)} visual assets from {args.example_dir}.")

    jobs: list[tuple[dict[str, Any], str, str | None]] = []
    manifest_records: list[dict[str, Any]] = []

    for b_idx, buyer_id in enumerate(args.buyers):
        buyer_out = args.output_dir / buyer_id
        buyer_meta = args.output_dir / "metadata" / buyer_id
        if args.clean and buyer_out.exists():
            for old in buyer_out.glob("*.pdf"):
                old.unlink()
            if buyer_meta.exists():
                for old in buyer_meta.glob("*.json"):
                    old.unlink()
        buyer_out.mkdir(parents=True, exist_ok=True)

        gen_fn = BUYER_GENERATORS[buyer_id]
        seen_filenames: set[str] = set()
        rng = random.Random(args.seed + (b_idx + 1) * 10007)

        for i in range(1, args.count + 1):
            po_data = gen_fn(i, rng, single_supplier=args.single_supplier)
            fname = po_data["filename"]
            if fname in seen_filenames:
                stem = Path(fname).stem
                fname = f"{stem}_{i:03d}.pdf"
                po_data["filename"] = fname
            seen_filenames.add(fname)

            pdf_path = buyer_out / fname
            meta_path = (
                None
                if args.no_metadata
                else str(buyer_meta / f"{Path(fname).stem}.json")
            )
            jobs.append((po_data, str(pdf_path), meta_path))
            manifest_records.append(
                {
                    "buyer_id": buyer_id,
                    "po_number": po_data["po_number"],
                    "pdf_path": str(pdf_path),
                    "metadata_path": meta_path,
                    "order_date": po_data["order_date_iso"],
                    "item_count": len(po_data["items"]),
                    "products": [
                        it.get("product_name") or it.get("description")
                        for it in po_data["items"]
                    ],
                }
            )

    total_jobs = len(jobs)
    print(
        f"Rendering {total_jobs} PDFs ({args.count}/buyer x {len(args.buyers)} buyers) "
        f"using {args.workers} workers..."
    )

    completed = 0
    if args.workers <= 1 or total_jobs <= 5:
        _init_worker(assets)
        for job in jobs:
            _render_job(job)
            completed += 1
    else:
        with ProcessPoolExecutor(
            max_workers=args.workers,
            initializer=_init_worker,
            initargs=(assets,),
        ) as ex:
            futures = [ex.submit(_render_job, job) for job in jobs]
            for fut in as_completed(futures):
                fut.result()
                completed += 1
                if completed % 50 == 0 or completed == total_jobs:
                    elapsed = time.perf_counter() - t0
                    print(
                        f"  Progress: {completed}/{total_jobs} PDFs ({elapsed:.1f}s elapsed)"
                    )

    if not args.no_metadata:
        manifest_path = args.output_dir / "metadata" / "manifest.jsonl"
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        with manifest_path.open("w", encoding="utf-8") as f:
            for rec in manifest_records:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"Wrote manifest to {manifest_path} ({len(manifest_records)} entries).")

    elapsed = time.perf_counter() - t0
    print(
        f"Done! Generated {completed} PDFs in {elapsed:.2f}s "
        f"({completed / max(elapsed, 0.01):.1f} PDFs/sec)."
    )


if __name__ == "__main__":
    main()
