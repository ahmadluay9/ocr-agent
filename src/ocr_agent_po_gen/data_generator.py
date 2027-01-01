"""Generate realistic, mathematically consistent dummy PO payloads for each buyer."""

from __future__ import annotations

from datetime import datetime, timedelta
import random
from typing import Any

from .catalog import (
    BUYER1_PICS,
    BUYER1_WAREHOUSES,
    BUYER2_CREATORS,
    BUYER2_WAREHOUSES,
    BUYER3_AP_CONTACTS,
    BUYER3_CREATORS,
    BUYER3_PURCHASING_GROUPS,
    BUYER3_WAREHOUSES,
    BUYER4_ISSUERS,
    BUYER4_WAREHOUSES,
    BUYER5_PICS_CATEGORY,
    BUYER5_PICS_SOURCING,
    BUYER5_WAREHOUSES,
    PRODUCT_CATALOG,
    SUPPLIERS,
    ProductItem,
    SupplierInfo,
)

ID_DAYS = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
ID_MONTHS = [
    "",
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]
EN_MONTHS_SHORT = [
    "",
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]


def fmt_en_int(n: int | float) -> str:
    return f"{int(round(n)):,}"


def fmt_en_dec(n: float, decimals: int = 2) -> str:
    return f"{n:,.{decimals}f}"


def fmt_id_int(n: int | float) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


def fmt_id_dec(n: float, decimals: int = 2, trim_trailing_zero: bool = False) -> str:
    s = f"{n:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    if trim_trailing_zero and "," in s:
        s = s.rstrip("0").rstrip(",")
    return s


def _random_date(rng: random.Random) -> datetime:
    start = datetime(2024, 6, 1, 8, 0, 0)
    span_days = 680  # spans mid-2024 through early-2026
    d = start + timedelta(
        days=rng.randint(0, span_days),
        hours=rng.randint(0, 9),
        minutes=rng.randint(0, 59),
        seconds=rng.randint(0, 59),
    )
    return d


def _select_supplier_and_products(
    rng: random.Random,
    min_items: int,
    max_items: int,
    single_supplier_key: str | None = None,
) -> tuple[SupplierInfo, list[ProductItem]]:
    """Select a supplier and varied products.

    When single_supplier_key is None, picks a supplier weighted by catalog size
    (so every supplier & product gets rich coverage). If the supplier has fewer
    items than requested, draws additional items from the wider catalog (just
    like a multi-brand distributor PO).
    """
    n_items = rng.randint(min_items, max_items)
    if single_supplier_key:
        supplier = SUPPLIERS[single_supplier_key]
        # Mix products from the entire catalog for maximum product name variety
        pool = list(PRODUCT_CATALOG)
        items = rng.sample(pool, k=min(n_items, len(pool)))
        return supplier, items

    # 75% chance: pick a brand/manufacturer supplier and mostly their own products
    # 25% chance: mixed multi-brand distributor basket across all 300+ products
    if rng.random() < 0.75:
        by_sup: dict[str, list[ProductItem]] = {}
        for p in PRODUCT_CATALOG:
            by_sup.setdefault(p.supplier_key, []).append(p)
        sup_keys = list(by_sup.keys())
        weights = [len(by_sup[k]) for k in sup_keys]
        sup_key = rng.choices(sup_keys, weights=weights, k=1)[0]
        supplier = SUPPLIERS[sup_key]
        own_pool = list(by_sup[sup_key])
        if len(own_pool) >= n_items:
            items = rng.sample(own_pool, k=n_items)
        else:
            other_pool = [p for p in PRODUCT_CATALOG if p.supplier_key != sup_key]
            items = own_pool + rng.sample(other_pool, k=n_items - len(own_pool))
            rng.shuffle(items)
        return supplier, items
    else:
        sup_key = rng.choice(list(SUPPLIERS.keys()))
        supplier = SUPPLIERS[sup_key]
        items = rng.sample(PRODUCT_CATALOG, k=min(n_items, len(PRODUCT_CATALOG)))
        return supplier, items


def _jitter_price(rng: random.Random, base_price: int) -> int:
    """Slightly vary unit price (+/- 7%) so prices aren't identical across POs."""
    factor = rng.uniform(0.93, 1.07)
    return max(1000, int(round(base_price * factor)))


# ---------------------------------------------------------------------------
# Buyer 1: PT Nusantara Niaga Digital (NUSACART)
# ---------------------------------------------------------------------------
def generate_buyer_1(
    idx: int, rng: random.Random, single_supplier: str | None = None
) -> dict[str, Any]:
    supplier, products = _select_supplier_and_products(
        rng, min_items=2, max_items=7, single_supplier_key=single_supplier
    )
    order_dt = _random_date(rng)
    # Delivery 3-7 days after PO
    ship_dt = order_dt + timedelta(days=rng.randint(4, 7))
    # Page 1 text delivery date (usually 3-5 days after PO)
    p1_deliv_dt = order_dt + timedelta(days=rng.randint(3, 5))

    seq_num = 1000 + idx * 17 + rng.randint(1, 15)
    po_number = f"PO/NND/{order_dt.year}/{seq_num:09d}"
    po_compact = po_number.replace("/", "")
    filename = f"{supplier.short_name} {po_compact} {order_dt.strftime('%d%m%Y')}.pdf"

    wh_tpl, wh_addr1, wh_addr2, wh_p2_lines = rng.choice(BUYER1_WAREHOUSES)
    warehouse_name = wh_tpl.format(short=supplier.short_name.title())
    pic = rng.choice(BUYER1_PICS)
    keterangan = rng.choice(
        [
            "Pemenuhan Stock - PO GOODS",
            "Replenishment Stock - PO GOODS",
            "Restock Warehouse - PO GOODS",
        ]
    )
    lead_brand = products[0].brand
    order_pref = f"PO {lead_brand} - {order_dt.strftime('%d%m%Y')}"

    tax_rate = 0.11
    line_items = []
    total_pcs = 0
    total_cases = 0
    p1_total_ex = 0
    p1_total_inc = 0
    p2_subtotal = 0.0
    p2_total_inc = 0.0

    for p in products:
        oum = p.uom
        cases = rng.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25])
        pcs = cases * oum
        price_ex = _jitter_price(rng, p.base_price_ex)
        # Page 1 rounds unit inc. PPN to integer, matching template behavior
        p1_price_inc = int(round(price_ex * (1 + tax_rate)))
        p1_line_ex = pcs * price_ex
        p1_line_inc = pcs * p1_price_inc
        # Page 2 computes exact 11% tax on line excl. tax
        p2_line_ex = float(p1_line_ex)
        p2_line_inc = round(p2_line_ex * (1 + tax_rate), 2)

        total_pcs += pcs
        total_cases += cases
        p1_total_ex += p1_line_ex
        p1_total_inc += p1_line_inc
        p2_subtotal += p2_line_ex
        p2_total_inc += p2_line_inc

        barcode_sci = f"{int(p.barcode):.5E}"

        line_items.append(
            {
                "sku_code": p.sku_code,
                "barcode": p.barcode,
                "barcode_sci": barcode_sci,
                "product_name": p.name,
                "oum": oum,
                "qty_pcs": pcs,
                "qty_case": cases,
                "unit_label": p.unit_label,
                "price_ex": price_ex,
                "p1_price_inc": p1_price_inc,
                "p1_total_ex": p1_line_ex,
                "p1_total_inc": p1_line_inc,
                "p2_total_ex": p2_line_ex,
                "p2_total_inc": p2_line_inc,
                "note": "",
                # Formatted strings
                "price_ex_en": fmt_en_int(price_ex),
                "p1_price_inc_en": fmt_en_int(p1_price_inc),
                "p1_total_ex_en": fmt_en_int(p1_line_ex),
                "p1_total_inc_en": fmt_en_int(p1_line_inc),
                "price_ex_id": f"Rp{fmt_id_dec(price_ex, 2)}",
                "p2_total_ex_id": f"Rp{fmt_id_dec(p2_line_ex, 2)}",
                "p2_total_inc_id": f"Rp{fmt_id_dec(p2_line_inc, 2)}",
            }
        )

    p2_taxes = round(p2_subtotal * tax_rate, 2)
    p2_grand_total = round(p2_subtotal + p2_taxes, 2)

    p1_delivery_str = (
        f"{ID_DAYS[p1_deliv_dt.weekday()]}, "
        f"{p1_deliv_dt.day} {ID_MONTHS[p1_deliv_dt.month]} {p1_deliv_dt.year}"
    )

    return {
        "buyer_id": "buyer_1",
        "buyer_name": "PT Nusantara Niaga Digital (NUSACART)",
        "filename": filename,
        "po_number": po_number,
        "order_date_iso": order_dt.strftime("%Y-%m-%d"),
        "tanggal_po_p1": f"{order_dt.day:02d}-{EN_MONTHS_SHORT[order_dt.month]}-{order_dt.year % 100:02d}",
        "order_date_p2": f"{order_dt.day}/{order_dt.month}/{order_dt.year}",
        "schedule_date_p2": f"{ship_dt.day}/{ship_dt.month}/{ship_dt.year}",
        "p1_delivery_date_text": p1_delivery_str,
        "supplier_name": supplier.name,
        "supplier_address": "-",
        "keterangan": keterangan,
        "warehouse_name": warehouse_name,
        "warehouse_addr_line1": wh_addr1,
        "warehouse_addr_line2": wh_addr2,
        "warehouse_p2_lines": wh_p2_lines,
        "order_preference": order_pref,
        "purchase_representative": "",
        "pic": pic,
        "items": line_items,
        "total_pcs": total_pcs,
        "total_cases": total_cases,
        "p1_total_ex": p1_total_ex,
        "p1_total_inc": p1_total_inc,
        "p1_total_ex_en": fmt_en_int(p1_total_ex),
        "p1_total_inc_en": fmt_en_int(p1_total_inc),
        "p2_subtotal": p2_subtotal,
        "p2_taxes": p2_taxes,
        "p2_grand_total": p2_grand_total,
        "p2_subtotal_id": f"Rp{fmt_id_dec(p2_subtotal, 2)}",
        "p2_taxes_id": f"Rp{fmt_id_dec(p2_taxes, 2)}",
        "p2_grand_total_id": f"Rp{fmt_id_dec(p2_grand_total, 2)}",
        "currency": "IDR",
        "tax_rate": tax_rate,
    }


# ---------------------------------------------------------------------------
# Buyer 2: PT Kilat Cepat Teknologi Indonesia (KILAT)
# ---------------------------------------------------------------------------
def generate_buyer_2(
    idx: int, rng: random.Random, single_supplier: str | None = None
) -> dict[str, Any]:
    # Buyer 2 POs often have 4 to 16 items, spanning 1, 2, or 3 pages
    supplier, products = _select_supplier_and_products(
        rng, min_items=4, max_items=16, single_supplier_key=single_supplier
    )
    order_dt = _random_date(rng)
    print_dt = order_dt + timedelta(days=1, hours=rng.randint(1, 6))
    ship_dt = order_dt + timedelta(days=rng.randint(5, 10))
    ship_hour = rng.choice(["09:00", "11:00", "13:00", "15:00", "16:00"])

    serial = 5000 + idx * 13 + rng.randint(1, 11)
    yymm = order_dt.strftime("%y%m")
    po_number = f"ID1/POR/{yymm}{serial:010d}"
    clean_vendor = supplier.name.replace(".", "")
    filename = f"{serial} {clean_vendor}.pdf"

    wh_code, wh_addr = rng.choice(BUYER2_WAREHOUSES)
    created_by = rng.choice(BUYER2_CREATORS)
    payment_terms = rng.choice(["30 DAYS", "30 DAYS", "14 DAYS", "45 DAYS"])
    disc_rate = rng.choice([0.02, 0.02, 0.03, 0.05, 0.015])
    tax_rate = 0.11

    line_items = []
    subtotal = 0
    total_diskon = 0
    total_pajak_exact = 0.0

    for p in products:
        qty = rng.choice([12, 16, 24, 32, 40, 48, 54, 56, 72, 96, 120, 144, 160, 240, 288, 360])
        harga_satuan = _jitter_price(rng, p.base_price_ex)
        harga_diskon = int(round(harga_satuan * (1 - disc_rate)))
        line_subtotal = qty * harga_satuan
        line_discount = qty * (harga_satuan - harga_diskon)
        line_tax = round(qty * harga_satuan * (1 - disc_rate) * tax_rate, 2)

        subtotal += line_subtotal
        total_diskon += line_discount
        total_pajak_exact += line_tax

        badges = ["Quick Commerce", "Schedule Delivery"]
        if rng.random() < 0.22:
            badges.insert(0, "Kilat Go")

        line_items.append(
            {
                "sku": p.barcode,
                "product_name": p.name,
                "badges": badges,
                "qty": qty,
                "harga_satuan": harga_satuan,
                "harga_diskon": harga_diskon,
                "subtotal_pajak": line_tax,
                "sub_total": line_subtotal,
                "harga_satuan_id": fmt_id_int(harga_satuan),
                "harga_diskon_id": fmt_id_int(harga_diskon),
                "subtotal_pajak_id": fmt_id_dec(line_tax, 2, trim_trailing_zero=True),
                "sub_total_id": fmt_id_int(line_subtotal),
            }
        )

    total_pajak = int(round(total_pajak_exact))
    shipping_cost = 0
    grand_total = subtotal - total_diskon + total_pajak + shipping_cost

    # Print header timestamp like 1/15/25, 5:02 PM
    hr12 = print_dt.hour % 12 or 12
    ampm = "AM" if print_dt.hour < 12 else "PM"
    print_ts = f"{print_dt.month}/{print_dt.day}/{print_dt.year % 100:02d}, {hr12}:{print_dt.minute:02d} {ampm}"

    return {
        "buyer_id": "buyer_2",
        "buyer_name": "PT Kilat Cepat Teknologi Indonesia (KILAT)",
        "filename": filename,
        "po_number": po_number,
        "order_date_iso": order_dt.strftime("%Y-%m-%d"),
        "date_str": f"{order_dt.day:02d} {EN_MONTHS_SHORT[order_dt.month]} {order_dt.year}",
        "shipping_date_str": f"{ship_dt.day:02d} {EN_MONTHS_SHORT[ship_dt.month]} {ship_dt.year} {ship_hour}",
        "print_timestamp": print_ts,
        "print_url": f"https://admin.kilatmart.id/dashboard/purchase-order-lite?pageIndex=1&poNumber={po_number}",
        "warehouse_code": wh_code,
        "warehouse_address_lines": wh_addr.split("\n"),
        "created_by": created_by,
        "vendor_name": clean_vendor,
        "vendor_contact": f"{supplier.email} /",
        "payment_terms": payment_terms,
        "other_notes": rng.choice(["-", "-", "-", "Harap konfirmasi jadwal kedatangan H-1."]),
        "items": line_items,
        "subtotal": subtotal,
        "total_diskon": total_diskon,
        "total_pajak": total_pajak,
        "biaya_pengiriman": shipping_cost,
        "grand_total": grand_total,
        "subtotal_id": f"Rp {fmt_id_int(subtotal)}",
        "total_diskon_id": f"Rp {fmt_id_int(total_diskon)}",
        "total_pajak_id": f"Rp {fmt_id_int(total_pajak)}",
        "biaya_pengiriman_id": "Rp -" if shipping_cost == 0 else f"Rp {fmt_id_int(shipping_cost)}",
        "grand_total_id": f"Rp {fmt_id_int(grand_total)}",
        "currency": "IDR",
        "tax_rate": tax_rate,
        "discount_rate": disc_rate,
    }


# ---------------------------------------------------------------------------
# Buyer 3: PT. Cakrawala Niaga Digital Tbk. (CND / Cakramart)
# ---------------------------------------------------------------------------
def generate_buyer_3(
    idx: int, rng: random.Random, single_supplier: str | None = None
) -> dict[str, Any]:
    supplier, products = _select_supplier_and_products(
        rng, min_items=2, max_items=7, single_supplier_key=single_supplier
    )
    order_dt = _random_date(rng)
    deliv_dt = order_dt + timedelta(days=rng.randint(2, 6))

    po_num_int = 2500100000 + idx * 347 + rng.randint(1, 299)
    po_number = str(po_num_int)
    filename = f"{po_number}.pdf"

    wh_name, wh_addr, wh_city = rng.choice(BUYER3_WAREHOUSES)
    pgroup = rng.choice(BUYER3_PURCHASING_GROUPS)
    creator = rng.choice(BUYER3_CREATORS)
    ap_contact = rng.choice(BUYER3_AP_CONTACTS)
    payment_terms = rng.choice(["Credit Term 14 Days", "Credit Term 30 Days", "Credit Term 21 Days"])
    cetakan = rng.choices([1, 2], weights=[85, 15], k=1)[0]
    disc_rate = rng.choice([0.0, 0.02, 0.03, 0.03, 0.05])
    tax_rate = 0.11

    line_items = []
    total_qty = 0
    subtotal = 0

    for line_no, p in enumerate(products, start=1):
        qty = rng.choice([24, 36, 48, 60, 72, 96, 120, 144, 192, 240])
        unit_price = _jitter_price(rng, p.base_price_ex)
        gross = qty * unit_price
        disc_amount = int(round(gross * disc_rate))
        line_total = gross - disc_amount

        total_qty += qty
        subtotal += line_total

        # GDN MTA SKU format: MTA-180775586-00001
        mta_digits = p.barcode[4:13]
        mta_sku = f"MTA-{mta_digits}-{line_no:05d}"

        line_items.append(
            {
                "no": line_no,
                "sku": mta_sku,
                "description": p.name,
                "qty": qty,
                "uom": "PC" if p.unit_label == "Pcs" else p.unit_label.upper()[:3],
                "unit_price": unit_price,
                "disc": -disc_amount if disc_amount > 0 else 0,
                "ppn": "Y",
                "total": line_total,
                "unit_price_en": fmt_en_int(unit_price),
                "disc_en": f"-{fmt_en_int(disc_amount)}" if disc_amount > 0 else "0",
                "total_en": fmt_en_int(line_total),
            }
        )

    delivery_cost = 0
    tax = int(round(subtotal * tax_rate))
    grand_total = subtotal + delivery_cost + tax

    return {
        "buyer_id": "buyer_3",
        "buyer_name": "PT. Cakrawala Niaga Digital Tbk. (CND)",
        "filename": filename,
        "title": rng.choices(["PURCHASE ORDER DRAFT", "PURCHASE ORDER"], weights=[75, 25], k=1)[0],
        "po_number": po_number,
        "order_date_iso": order_dt.strftime("%Y-%m-%d"),
        "date_str": order_dt.strftime("%d.%m.%Y"),
        "scheduled_delivery_str": deliv_dt.strftime("%d.%m.%Y"),
        "cetakan": cetakan,
        "currency": "IDR",
        "purchasing_group": pgroup,
        "supplier_name": supplier.gdn_name,
        "supplier_address_lines": [supplier.address_line1, supplier.address_line2],
        "supplier_city": supplier.city,
        "supplier_phone": supplier.phone.replace("-", "").replace("021", "6221"),
        "supplier_contact": "",
        "terms_of_payment": payment_terms,
        "quotation_ref": "",
        "ship_to_name": wh_name,
        "ship_to_address_lines": wh_addr.split("\n"),
        "ship_to_city": wh_city,
        "ap_contact": ap_contact,
        "creator": creator,
        "items": line_items,
        "total_qty": total_qty,
        "subtotal": subtotal,
        "delivery_cost": delivery_cost,
        "tax": tax,
        "grand_total": grand_total,
        "subtotal_en": fmt_en_int(subtotal),
        "delivery_cost_en": fmt_en_int(delivery_cost),
        "tax_en": fmt_en_int(tax),
        "grand_total_en": fmt_en_int(grand_total),
        "tax_rate": tax_rate,
        "discount_rate": disc_rate,
    }


# ---------------------------------------------------------------------------
# Buyer 4: PT. Mega Belanja Nusantara (Megaza)
# ---------------------------------------------------------------------------
def generate_buyer_4(
    idx: int, rng: random.Random, single_supplier: str | None = None
) -> dict[str, Any]:
    supplier, products = _select_supplier_and_products(
        rng, min_items=3, max_items=10, single_supplier_key=single_supplier
    )
    order_dt = _random_date(rng)
    deliv_dt = order_dt + timedelta(days=rng.randint(7, 14), hours=rng.randint(1, 3))

    po_num_int = 1040000 + idx * 73 + rng.randint(1, 69)
    po_number = f"IDP{po_num_int}"
    filename = f"{po_number}.pdf"

    wh_name, wh_addr, wh_phone = rng.choice(BUYER4_WAREHOUSES)
    issuer = rng.choice(BUYER4_ISSUERS)
    payment_term = rng.choice(["Due in 30 Days", "Due in 30 Days", "Due in 14 Days", "Due in 45 Days"])
    delivery_method = rng.choice(["Land", "Land", "Land", "Air"])
    tax_rate = 0.11

    line_items = []
    total_qty = 0
    grand_total = 0.0

    for line_no, p in enumerate(products, start=1):
        qty = rng.choice([12, 16, 24, 30, 36, 48, 60, 76, 96, 120, 144, 192])
        # Lazada unit costs have 2 decimal places
        raw_ex = _jitter_price(rng, p.base_price_ex)
        # Occasionally add decimal cents like 347351.35 (derived from round inc. price / 1.11)
        if rng.random() < 0.4:
            unit_inc_target = round(raw_ex * (1 + tax_rate), -1)
            unit_ex = round(unit_inc_target / (1 + tax_rate), 2)
            unit_inc = round(unit_ex * (1 + tax_rate), 2)
        else:
            unit_ex = float(raw_ex)
            unit_inc = round(unit_ex * (1 + tax_rate), 2)

        line_total_inc = round(qty * unit_ex * (1 + tax_rate), 2)
        total_qty += qty
        grand_total = round(grand_total + line_total_inc, 2)

        fsku_left = rng.randint(600000000, 8999999999)
        fsku_right = rng.randint(900000000, 15999999999)
        fulfillment_sku = f"{fsku_left}_ID-{fsku_right}"
        supplier_sku = f"11{p.sku_code}000IM0" if rng.random() < 0.35 else ""
        inbound_ban = rng.choice(["801", "802", "810", "821"])

        line_items.append(
            {
                "no": line_no,
                "fulfillment_sku": fulfillment_sku,
                "supplier_sku": supplier_sku,
                "inbound_ban": inbound_ban,
                "description": p.name,
                "variation": p.variation,
                "qty": qty,
                "unit_cost_ex": unit_ex,
                "tax_pct": f"{tax_rate * 100:.2f}%",
                "unit_cost_inc": unit_inc,
                "total_cost_inc": line_total_inc,
                "unit_cost_ex_en": fmt_en_dec(unit_ex, 2),
                "unit_cost_inc_en": fmt_en_dec(unit_inc, 2),
                "total_cost_inc_en": fmt_en_dec(line_total_inc, 2),
            }
        )

    contact_first = supplier.contact_name.split()[0].lower()
    return {
        "buyer_id": "buyer_4",
        "buyer_name": "PT. Mega Belanja Nusantara (Megaza)",
        "filename": filename,
        "po_number": po_number,
        "order_date_iso": order_dt.strftime("%Y-%m-%d"),
        "order_date_str": order_dt.strftime("%Y-%m-%d %H:%M:%S"),
        "delivery_date_str": deliv_dt.strftime("%Y-%m-%d %H:%M:%S"),
        "supplier_name": supplier.name,
        "supplier_contact_name": contact_first,
        "po_note": "",
        "payment_term": payment_term,
        "delivery_method": delivery_method,
        "logistic_type": "Delivered To Warehouse",
        "consignment_outright": "Outright",
        "seller_name": "ID-PT. Mega Belanja Nusantara",
        "supplier_addr_line1": supplier.address_line1,
        "supplier_addr_line2": f"{supplier.address_line2} Indonesia",
        "supplier_phone": supplier.phone.replace("021-", "6221-"),
        "delivery_wh_name": wh_name,
        "delivery_addr_lines": wh_addr.split("\n"),
        "delivery_phone": wh_phone,
        "issued_by": issuer,
        "items": line_items,
        "total_qty": total_qty,
        "grand_total": grand_total,
        "grand_total_str": f"IDR {fmt_en_dec(grand_total, 2)}",
        "currency": "IDR",
        "tax_rate": tax_rate,
    }


# ---------------------------------------------------------------------------
# Buyer 5: PT Pasar Kilau Indonesia (Pasarku)
# ---------------------------------------------------------------------------
def generate_buyer_5(
    idx: int, rng: random.Random, single_supplier: str | None = None
) -> dict[str, Any]:
    supplier, products = _select_supplier_and_products(
        rng, min_items=3, max_items=10, single_supplier_key=single_supplier
    )
    order_dt = _random_date(rng)
    ship_dt = order_dt + timedelta(days=rng.choice([0, 2, 3, 5, 7]))

    wh_id, wh_addr, wh_phone = rng.choice(BUYER5_WAREHOUSES)
    pic_sourcing = rng.choice(BUYER5_PICS_SOURCING)
    pic_category = rng.choice(BUYER5_PICS_CATEGORY)

    suffix_chars = "0123456789ABCDEFGHJKLMNPQRSTUVWXYZ"
    suffix = (
        suffix_chars[(idx // 34) % len(suffix_chars)]
        + suffix_chars[idx % len(suffix_chars)]
        + rng.choice(suffix_chars)
    )
    po_number = f"POIDO{wh_id}{order_dt.strftime('%y%m%d')}{suffix}"
    filename = f"PASARKU_{po_number}_{order_dt.strftime('%Y%m%d%H%M%S')}.pdf"
    tax_rate = 0.11

    line_items = []
    total_pcs = 0
    grand_total = 0.0

    for line_no, p in enumerate(products, start=1):
        qty_units = rng.choice([72, 120, 144, 240, 288, 360, 480, 528, 576, 660, 720, 960, 1200, 1320])
        qty_pcs = qty_units
        # Shopee displays prices with 2 decimals, no thousand separators
        raw_ex = _jitter_price(rng, p.base_price_ex)
        # Compute clean inc-tax price and back-calc ex-tax with decimals like template
        price_inc = round(raw_ex * (1 + tax_rate) + rng.uniform(-50, 50), 2)
        price_ex = round(price_inc / (1 + tax_rate), 2)
        # Re-align price_inc from price_ex so math is exact
        price_inc = round(price_ex * (1 + tax_rate), 2)
        line_subtotal = round(qty_units * price_inc, 2)

        total_pcs += qty_pcs
        grand_total = round(grand_total + line_subtotal, 2)

        sp_sku_a = rng.randint(9000000000, 24999999999)
        sp_sku_b = rng.randint(10000000000, 24999999999)
        shopee_sku = f"{sp_sku_a}_{sp_sku_b}"
        supplier_sku = p.barcode if rng.random() < 0.78 else ""
        model_name = rng.choice(["Default", "Default", "Default", p.variation, "", "0"])

        line_items.append(
            {
                "no": line_no,
                "buyer_sku": shopee_sku,
                "supplier_sku": supplier_sku,
                "barcode": p.barcode,
                "product_name": p.name,
                "model_name": model_name,
                "qty_unit": qty_units,
                "unit": p.unit_label,
                "qty_pcs": qty_pcs,
                "price_ex": price_ex,
                "tax_pct": 11,
                "price_inc": price_inc,
                "subtotal_inc": line_subtotal,
                "price_ex_str": f"{price_ex:.2f}",
                "price_inc_str": f"{price_inc:.2f}",
                "subtotal_inc_str": f"{line_subtotal:.2f}",
            }
        )

    payment_terms = rng.choice(["30 NET", "30 NET", "14 NET", "45 NET"])

    return {
        "buyer_id": "buyer_5",
        "buyer_name": "PT Pasar Kilau Indonesia (Pasarku)",
        "filename": filename,
        "po_number": po_number,
        "order_date_iso": order_dt.strftime("%Y-%m-%d"),
        "tanggal_pembelian": order_dt.strftime("%Y-%m-%d"),
        "tanggal_pengiriman": ship_dt.strftime("%Y-%m-%d"),
        "tanggal_ttd": f"{order_dt.day:02d}-{EN_MONTHS_SHORT[order_dt.month]}-{order_dt.year}",
        "tipe_pembelian": "Outright",
        "warehouse_id": wh_id,
        "warehouse_address": wh_addr,
        "warehouse_phone": wh_phone,
        "pic_sourcing": pic_sourcing,
        "pic_category": pic_category,
        "ketentuan_pembayaran": payment_terms,
        "mata_uang": "IDR",
        "supplier_name": supplier.shopee_name,
        "supplier_address": f"{supplier.address_line1}, {supplier.address_line2}",
        "supplier_phone": f"08{rng.randint(11, 99)}{rng.randint(1000000, 9999999)}",
        "supplier_email": supplier.email,
        "supplier_country": "ID",
        "items": line_items,
        "total_pcs": total_pcs,
        "grand_total": grand_total,
        "grand_total_str": f"{grand_total:.2f}",
        "currency": "IDR",
        "tax_rate": tax_rate,
    }


BUYER_GENERATORS = {
    "buyer_1": generate_buyer_1,
    "buyer_2": generate_buyer_2,
    "buyer_3": generate_buyer_3,
    "buyer_4": generate_buyer_4,
    "buyer_5": generate_buyer_5,
}
