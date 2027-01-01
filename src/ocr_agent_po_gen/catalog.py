"""Rich, diverse FMCG & consumer goods product catalog and master reference data."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib


@dataclass(frozen=True)
class ProductItem:
    sku_code: str          # Short alphanumeric SKU, e.g. KXB4H47
    barcode: str           # Valid 13-digit EAN-13 barcode
    name: str              # Full product display name
    brand: str             # Brand name
    category: str          # Category name
    supplier_key: str      # Key into SUPPLIERS dict
    variation: str         # Size/variant label (for Lazada/Shopee)
    uom: int               # Pieces per case (OUM for SIRCLO)
    unit_label: str        # e.g. Pcs, Pack, Box
    base_price_ex: int     # Typical unit price excl. tax in IDR


@dataclass(frozen=True)
class SupplierInfo:
    key: str
    name: str
    short_name: str        # Used in filenames like SOFTEX, UNILEVER
    gdn_name: str
    shopee_name: str
    address_line1: str
    address_line2: str
    city: str
    phone: str
    contact_name: str
    email: str


SUPPLIERS: dict[str, SupplierInfo] = {
    "softex": SupplierInfo(
        key="softex",
        name="PT. Softex Indonesia",
        short_name="SOFTEX",
        gdn_name="PT Softex KKE",
        shopee_name="ID_Softex Indonesia, PT",
        address_line1="The Prominence Tower Lt.5, Jl. Jalur Sutera Barat No.15",
        address_line2="Panunggangan Timur, Pinang, Tangerang, Banten 15143",
        city="Kota Tangerang 15143",
        phone="021-30055108",
        contact_name="Helen Siahaan",
        email="helen.siahaan@kcsoftex.com",
    ),
    "unilever": SupplierInfo(
        key="unilever",
        name="PT. Unilever Indonesia Tbk",
        short_name="UNILEVER",
        gdn_name="PT Unilever Indonesia Tbk",
        shopee_name="ID_Unilever Indonesia, PT",
        address_line1="Grha Unilever, Green Office Park Kav.3, Jl. BSD Boulevard Barat",
        address_line2="Sampora, Kec. Cisauk, Kabupaten Tangerang, Banten 15345",
        city="Kabupaten Tangerang 15345",
        phone="021-80827000",
        contact_name="Rina Kartika",
        email="rina.kartika@unilever-dist.co.id",
    ),
    "unicharm": SupplierInfo(
        key="unicharm",
        name="PT. Uni-Charm Indonesia Tbk",
        short_name="UNICHARM",
        gdn_name="PT Uni-Charm Indonesia Tbk",
        shopee_name="ID_Uni-Charm Indonesia, PT",
        address_line1="Sinarmas MSIG Tower Lt.42, Jl. Jend. Sudirman Kav.21",
        address_line2="Karet, Setiabudi, Jakarta Selatan, DKI Jakarta 12920",
        city="Jakarta Selatan 12920",
        phone="021-29490800",
        contact_name="Budi Santoso",
        email="budi.santoso@unicharm-id.co.id",
    ),
    "kao": SupplierInfo(
        key="kao",
        name="PT. Kao Indonesia",
        short_name="KAO",
        gdn_name="PT Kao Indonesia",
        shopee_name="ID_Kao Indonesia, PT",
        address_line1="Jl. MT Haryono Kav.39-40, Cikoko, Pancoran",
        address_line2="Kota Jakarta Selatan, DKI Jakarta 12770",
        city="Jakarta Selatan 12770",
        phone="021-7982245",
        contact_name="Dewi Lestari",
        email="dewi.lestari@kao-id.co.id",
    ),
    "wings": SupplierInfo(
        key="wings",
        name="PT. Sayap Mas Utama (Wings)",
        short_name="WINGS",
        gdn_name="PT Sayap Mas Utama",
        shopee_name="ID_Sayap Mas Utama, PT",
        address_line1="Jl. Tipar Cakung Kav.F 5-7, Cakung Barat",
        address_line2="Jakarta Timur, DKI Jakarta 13910",
        city="Jakarta Timur 13910",
        phone="021-4602696",
        contact_name="Andi Wijaya",
        email="andi.wijaya@wingscorp-dist.id",
    ),
    "indofood": SupplierInfo(
        key="indofood",
        name="PT. Indofood CBP Sukses Makmur Tbk",
        short_name="INDOFOOD",
        gdn_name="PT Indofood CBP Sukses Makmur",
        shopee_name="ID_Indofood CBP, PT",
        address_line1="Sudirman Plaza Indofood Tower Lt.23, Jl. Jend. Sudirman Kav.76-78",
        address_line2="Setiabudi, Jakarta Selatan, DKI Jakarta 12910",
        city="Jakarta Selatan 12910",
        phone="021-57958822",
        contact_name="Surya Pratama",
        email="surya.pratama@icbp-dist.co.id",
    ),
    "mayora": SupplierInfo(
        key="mayora",
        name="PT. Mayora Indah Tbk",
        short_name="MAYORA",
        gdn_name="PT Mayora Indah Tbk",
        shopee_name="ID_Mayora Indah, PT",
        address_line1="Gedung Mayora, Jl. Tomang Raya No.21-23",
        address_line2="Grogol Petamburan, Jakarta Barat, DKI Jakarta 11440",
        city="Jakarta Barat 11440",
        phone="021-5655320",
        contact_name="Nadia Putri",
        email="nadia.putri@mayora-dist.co.id",
    ),
    "sinarmas_tissue": SupplierInfo(
        key="sinarmas_tissue",
        name="PT. The Univenus (APP Sinarmas)",
        short_name="UNIVENUS",
        gdn_name="PT The Univenus",
        shopee_name="ID_The Univenus, PT",
        address_line1="Sinar Mas Land Plaza Menara 2 Lt.7, Jl. MH Thamrin No.51",
        address_line2="Gondangdia, Menteng, Jakarta Pusat, DKI Jakarta 10350",
        city="Jakarta Pusat 10350",
        phone="021-29650800",
        contact_name="Fajar Nugroho",
        email="fajar.nugroho@univenus.co.id",
    ),
    "pg": SupplierInfo(
        key="pg",
        name="PT. Procter & Gamble Home Products Indonesia",
        short_name="PGID",
        gdn_name="PT Procter & Gamble Indonesia",
        shopee_name="ID_Procter Gamble, PT",
        address_line1="Sentral Senayan III Lt.15, Jl. Asia Afrika No.8",
        address_line2="Gelora, Tanah Abang, Jakarta Pusat, DKI Jakarta 10270",
        city="Jakarta Pusat 10270",
        phone="021-57900500",
        contact_name="Citra Maharani",
        email="citra.maharani@pg-dist.co.id",
    ),
    "kalbe": SupplierInfo(
        key="kalbe",
        name="PT. Enseval Putera Megatrading Tbk",
        short_name="ENSEVAL",
        gdn_name="PT Enseval Putera Megatrading",
        shopee_name="ID_Enseval Putera, PT",
        address_line1="Jl. Pulo Lentut No.10, Kawasan Industri Pulogadung",
        address_line2="Cakung, Jakarta Timur, DKI Jakarta 13920",
        city="Jakarta Timur 13920",
        phone="021-46822422",
        contact_name="Hendra Gunawan",
        email="hendra.gunawan@enseval-dist.co.id",
    ),
    "paragon": SupplierInfo(
        key="paragon",
        name="PT. Paragon Technology and Innovation",
        short_name="PARAGON",
        gdn_name="PT Paragon Technology Innovation",
        shopee_name="ID_Paragon Technology, PT",
        address_line1="Jl. Swadharma Raya Kampung Baru IV No.1",
        address_line2="Ulujami, Pesanggrahan, Jakarta Selatan, DKI Jakarta 12250",
        city="Jakarta Selatan 12250",
        phone="021-5849070",
        contact_name="Ayu Rahmawati",
        email="ayu.rahmawati@paragon-corp.id",
    ),
    "ultrajaya": SupplierInfo(
        key="ultrajaya",
        name="PT. Ultrajaya Milk Industry Tbk",
        short_name="ULTRAJAYA",
        gdn_name="PT Ultrajaya Milk Industry",
        shopee_name="ID_Ultrajaya Milk, PT",
        address_line1="Jl. Raya Cimareme No.131, Padalarang",
        address_line2="Kabupaten Bandung Barat, Jawa Barat 40552",
        city="Bandung Barat 40552",
        phone="022-86700700",
        contact_name="Dedi Kurniawan",
        email="dedi.kurniawan@ultrajaya-dist.co.id",
    ),
}


def _ean13_from_seed(prefix: str, seed_text: str) -> str:
    """Create a deterministic valid 13-digit EAN-13 barcode."""
    digest = hashlib.sha256(seed_text.encode("utf-8")).hexdigest()
    digits_needed = 12 - len(prefix)
    body = "".join(str(int(digest[i * 2 : i * 2 + 2], 16) % 10) for i in range(digits_needed))
    raw12 = (prefix + body)[:12]
    total = sum(int(d) * (1 if idx % 2 == 0 else 3) for idx, d in enumerate(raw12))
    check = (10 - (total % 10)) % 10
    return f"{raw12}{check}"


def _sku_from_seed(brand_code: str, idx: int, seed_text: str) -> str:
    """Create a realistic compact alphanumeric SKU code like KXB4H47 or SWG9M28."""
    digest = hashlib.md5(seed_text.encode("utf-8")).hexdigest().upper()
    return f"{brand_code}{digest[:2]}{idx:02d}{digest[2:3]}"


def _build_catalog() -> list[ProductItem]:
    """Build 320+ varied, realistic Indonesian retail/FMCG products."""
    raw_specs: list[tuple[str, str, str, str, str, str, int, str, int]] = []
    # Format: (brand_code, brand, category, supplier_key, product_name, variation, uom, unit_label, base_price_ex)

    # 1. Feminine Care (Softex, Kotex, Laurier, Charm, Hers Protex)
    feminine_items = [
        ("KX", "Kotex", "softex", "Kotex Liners Longer & Wider Anti Bacteria 32s", "32s", 24, "Pcs", 14237),
        ("KX", "Kotex", "softex", "Kotex Liners Longer & Wider Unscented 32s", "32s", 24, "Pcs", 13545),
        ("KX", "Kotex", "softex", "Kotex Liners Longer & Wider Aloe Vera 32s", "32s", 24, "Pcs", 13545),
        ("KX", "Kotex", "softex", "Kotex Herbal Soft Wing 23cm 16 Pads", "23cm 16s", 24, "Pcs", 16800),
        ("KX", "Kotex", "softex", "Kotex Overnight ProActive Guards 35cm 8 Pads", "35cm 8s", 24, "Pcs", 19450),
        ("KX", "Kotex", "softex", "Kotex Luxe Ultrathin Wing 28cm 12 Pads", "28cm 12s", 24, "Pcs", 21300),
        ("KX", "Kotex", "softex", "Kotex Natural Soft Breathable Pantyliner 40s", "40s", 24, "Pcs", 15900),
        ("SX", "Softex", "softex", "Softex Daun Sirih 3in1 Pembalut Kewanitaan 16sheet 1pack", "16s", 24, "Pcs", 18562),
        ("SX", "Softex", "softex", "Softex Daun Sirih Wing 36cm Pembalut Wanita 12pads 1pack", "36cm 12s", 24, "Pcs", 17718),
        ("SX", "Softex", "softex", "Softex Daun Sirih Wing 29cm Pembalut Wanita 16pads 1pack", "29cm 16s", 24, "Pcs", 17530),
        ("SX", "Softex", "softex", "Softex Daun Sirih Pantyliner Pembalut Wanita 44pads 1pack", "44s", 36, "Pcs", 13138),
        ("SX", "Softex", "softex", "Softex Maternity Pembalut Bersalin 45cm 20sheet 1pack", "45cm 20s", 16, "Pcs", 31036),
        ("SX", "Softex", "softex", "Softex Celana Menstruasi Daun Sirih All Size 2s", "All Size 2s", 24, "Pcs", 16141),
        ("SX", "Softex", "softex", "Softex Celana Menstruasi Extra Size 5s", "XL 5s", 18, "Pcs", 25625),
        ("SX", "Softex", "softex", "Softex Comfort Night 29cm 18s Pembalut Malam", "29cm 18s", 24, "Pcs", 16254),
        ("SX", "Softex", "softex", "Softex Comfort Night 36cm 12s Pembalut Malam", "36cm 12s", 24, "Pcs", 14940),
        ("SX", "Softex", "softex", "Softex Comfort Night 42cm 8 Pads Pembalut Malam", "42cm 8s", 24, "Pcs", 19069),
        ("SX", "Softex", "softex", "Softex Natural Cool Mint & Daun Sirih 23cm 16s", "23cm 16s", 24, "Pcs", 17200),
        ("SX", "Softex", "softex", "Softex Hello Kitty Wing 23cm 20 Pads", "23cm 20s", 24, "Pcs", 16450),
        ("LR", "Laurier", "kao", "Laurier Relax Night Wing 35cm 16 Pads", "35cm 16s", 24, "Pcs", 22400),
        ("LR", "Laurier", "kao", "Laurier Relax Night Gather 40cm 8 Pads", "40cm 8s", 24, "Pcs", 18750),
        ("LR", "Laurier", "kao", "Laurier Active Day Super Maxi Non Wing 22cm 30s", "22cm 30s", 24, "Pcs", 15800),
        ("LR", "Laurier", "kao", "Laurier Super Slimguard Wing 25cm 16 Pads", "25cm 16s", 24, "Pcs", 24900),
        ("LR", "Laurier", "kao", "Laurier Healthy Skin Day Wing 22cm 16 Pads", "22cm 16s", 24, "Pcs", 17650),
        ("LR", "Laurier", "kao", "Laurier Cleanfresh Pantyliner Perfume 40s", "40s", 36, "Pcs", 14100),
        ("CH", "Charm", "unicharm", "Charm Body Fit Extra Maxi Wing 23cm 20 Pads", "23cm 20s", 24, "Pcs", 15400),
        ("CH", "Charm", "unicharm", "Charm Safe Night Wing 35cm 12 Pads", "35cm 12s", 24, "Pcs", 19800),
        ("CH", "Charm", "unicharm", "Charm Safe Night Gathers 42cm 8 Pads", "42cm 8s", 24, "Pcs", 21500),
        ("CH", "Charm", "unicharm", "Charm Cooling Fresh Wing 26cm 14 Pads", "26cm 14s", 24, "Pcs", 18350),
        ("CH", "Charm", "unicharm", "Charm Sleep Protect Celana Menstruasi M-L 2s", "M-L 2s", 24, "Pcs", 15900),
        ("HP", "Hers Protex", "wings", "Hers Protex Comfort Night Wing 30cm 20 Pads", "30cm 20s", 24, "Pcs", 14800),
        ("HP", "Hers Protex", "wings", "Hers Protex Cinnamoroll Daily Wing 23cm 20s", "23cm 20s", 24, "Pcs", 12950),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in feminine_items:
        raw_specs.append((bc, br, "Feminine Care", sup, nm, var, uom, ul, pr))

    # 2. Baby Diapers & Baby Care (Sweety, MamyPoko, Merries, Pampers, Happy Nappy, Zwitsal, Cussons)
    baby_items = [
        ("SW", "Sweety", "softex", "Sweety Silver Cloud Soft S32 Diapers Pants 1pack", "S", 8, "Pack", 47387),
        ("SW", "Sweety", "softex", "Sweety Silver Cloud Soft M28 Diapers Pants 1pack", "M", 8, "Pack", 55293),
        ("SW", "Sweety", "softex", "Sweety Silver Cloud Soft L26 Diapers Pants 1pack", "L", 8, "Pack", 55293),
        ("SW", "Sweety", "softex", "Sweety Silver Cloud Soft XL24 Diapers Pants 1pack", "XL", 8, "Pack", 57573),
        ("SW", "Sweety", "softex", "Sweety Silver Cloud Soft XXL22 Diapers Pants 1pack", "XXL", 8, "Pack", 60923),
        ("SW", "Sweety", "softex", "Sweety Bronze Dry X-Pert M32 Diapers Pants 1pack", "M", 8, "Pack", 51351),
        ("SW", "Sweety", "softex", "Sweety Bronze Dry X-Pert L28 Diapers Pants 1pack", "L", 8, "Pack", 51351),
        ("SW", "Sweety", "softex", "Sweety Bronze Dry X-Pert L42 Diapers Pants Jumbo", "L 42s", 6, "Pack", 80331),
        ("SW", "Sweety", "softex", "Sweety Bronze Dry X-Pert XL38 Diapers Pants Jumbo", "XL 38s", 6, "Pack", 80331),
        ("SW", "Sweety", "softex", "Sweety Gold Comfort NB-S44 Tape Baby Diapers", "NB-S", 6, "Pack", 78500),
        ("SW", "Sweety", "softex", "Sweety Gold Pants M34 Diapers NextGen 1pack", "M", 6, "Pack", 96284),
        ("SW", "Sweety", "softex", "Sweety Gold Pants L28 Diapers NextGen 1pack", "L", 6, "Pack", 96284),
        ("SW", "Sweety", "softex", "Sweety Gold Pants XL26 Diapers NextGen 1pack", "XL", 6, "Pack", 96284),
        ("SW", "Sweety", "softex", "Sweety Gold Pants M60 Jumbo Pack (NextGen)", "M 60s", 4, "Pack", 146149),
        ("SW", "Sweety", "softex", "Sweety Gold Pants L54 Jumbo Pack (NextGen)", "L 54s", 4, "Pack", 146150),
        ("SW", "Sweety", "softex", "Sweety Gold Pants XL44 Jumbo Pack (NextGen)", "XL 44s", 4, "Pack", 146151),
        ("SW", "Sweety", "softex", "Sweety Gold Junior Pants XXXL 3x20s Carton", "XXXL", 4, "Pack", 312500),
        ("SW", "Sweety", "softex", "Sweety Baby Wipes Perfumed Soft Pack 80 Sheets", "80s", 24, "Pcs", 14800),
        ("SW", "Sweety", "softex", "Sweety Baby Wipes Non Perfume Pure Water 80s", "80s", 24, "Pcs", 15200),
        ("MP", "MamyPoko", "unicharm", "MamyPoko Pants X-Tra Kering S38 Popok Celana", "S 38s", 6, "Pack", 56400),
        ("MP", "MamyPoko", "unicharm", "MamyPoko Pants X-Tra Kering M32 Popok Celana", "M 32s", 6, "Pack", 56400),
        ("MP", "MamyPoko", "unicharm", "MamyPoko Pants X-Tra Kering L28 Popok Celana", "L 28s", 6, "Pack", 56400),
        ("MP", "MamyPoko", "unicharm", "MamyPoko Pants X-Tra Kering XL26 Popok Celana", "XL 26s", 6, "Pack", 61200),
        ("MP", "MamyPoko", "unicharm", "MamyPoko Pants Royal Soft M46 Boys & Girls", "M 46s", 4, "Pack", 132500),
        ("MP", "MamyPoko", "unicharm", "MamyPoko Pants Royal Soft L42 Organic Cotton", "L 42s", 4, "Pack", 134900),
        ("MP", "MamyPoko", "unicharm", "MamyPoko Tape Preemie Newborn NB44", "NB 44s", 6, "Pack", 82300),
        ("MR", "Merries", "kao", "Merries Good Skin Pants S40 Baby Diapers", "S 40s", 6, "Pack", 61500),
        ("MR", "Merries", "kao", "Merries Good Skin Pants M34 Baby Diapers", "M 34s", 6, "Pack", 61500),
        ("MR", "Merries", "kao", "Merries Good Skin Pants L30 Baby Diapers", "L 30s", 6, "Pack", 61500),
        ("MR", "Merries", "kao", "Merries Good Skin Pants XL26 Baby Diapers", "XL 26s", 6, "Pack", 64800),
        ("MR", "Merries", "kao", "Merries Premium Pants L44 Japan Quality", "L 44s", 4, "Pack", 158900),
        ("PM", "Pampers", "pg", "Pampers Baby Dry Pants M48 Jumbo Pack", "M 48s", 4, "Pack", 118400),
        ("PM", "Pampers", "pg", "Pampers Baby Dry Pants L42 Jumbo Pack", "L 42s", 4, "Pack", 118400),
        ("PM", "Pampers", "pg", "Pampers Premium Care Tape NB52", "NB 52s", 6, "Pack", 129700),
        ("BH", "Baby Happy", "wings", "Baby Happy Body Fit Pants M34 Popok Bayi", "M 34s", 8, "Pack", 45900),
        ("BH", "Baby Happy", "wings", "Baby Happy Body Fit Pants L30 Popok Bayi", "L 30s", 8, "Pack", 45900),
        ("BH", "Baby Happy", "wings", "Baby Happy Body Fit Pants XL26 Popok Bayi", "XL 26s", 8, "Pack", 48200),
        ("ZW", "Zwitsal", "unilever", "Zwitsal Baby Bath Hair & Body Aloe Vera 300ml", "300ml", 12, "Pcs", 34200),
        ("ZW", "Zwitsal", "unilever", "Zwitsal Baby Bath Hair & Body Refill 450ml", "450ml", 12, "Pcs", 31500),
        ("ZW", "Zwitsal", "unilever", "Zwitsal Baby Shampoo Natural Aloe Vera Kemiri 300ml", "300ml", 12, "Pcs", 32800),
        ("ZW", "Zwitsal", "unilever", "Zwitsal Baby Oil Natural Aloe Vera 100ml", "100ml", 24, "Pcs", 24500),
        ("ZW", "Zwitsal", "unilever", "Zwitsal Baby Cologne Fresh Floral 100ml", "100ml", 24, "Pcs", 21900),
        ("ZW", "Zwitsal", "unilever", "Zwitsal Baby Cream Extra Care Zinc 100ml", "100ml", 24, "Pcs", 28400),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in baby_items:
        raw_specs.append((bc, br, "Baby Care", sup, nm, var, uom, ul, pr))

    # 3. Adult Care (Confidence, Lifree)
    adult_items = [
        ("CF", "Confidence", "softex", "Confidence Adult Diapers Classic Day M8", "M 8s", 12, "Pack", 43600),
        ("CF", "Confidence", "softex", "Confidence Adult Diapers Classic Day L7", "L 7s", 12, "Pack", 43600),
        ("CF", "Confidence", "softex", "Confidence Adult Diapers Classic Day XL6", "XL 6s", 12, "Pack", 45900),
        ("CF", "Confidence", "softex", "Confidence Adult Pants Ekstra Serap M10", "M 10s", 8, "Pack", 68500),
        ("CF", "Confidence", "softex", "Confidence Adult Pants Ekstra Serap L8", "L 8s", 8, "Pack", 68500),
        ("CF", "Confidence", "softex", "Confidence Adult Pants Heavy Flow XL12", "XL 12s", 6, "Pack", 104200),
        ("CF", "Confidence", "softex", "Confidence Underpad Perlak Dewasa 60x90cm 10s", "10s", 12, "Pack", 36400),
        ("LF", "Lifree", "unicharm", "Lifree Popok Celana Ekstra Serap M10", "M 10s", 8, "Pack", 72400),
        ("LF", "Lifree", "unicharm", "Lifree Popok Celana Ekstra Serap L8", "L 8s", 8, "Pack", 72400),
        ("LF", "Lifree", "unicharm", "Lifree Popok Perekat M9 Dewasa", "M 9s", 8, "Pack", 64900),
        ("LF", "Lifree", "unicharm", "Lifree Popok Perekat L8 Dewasa", "L 8s", 8, "Pack", 64900),
        ("LF", "Lifree", "unicharm", "Lifree Popok Celana Tipis & Nyaman XL6", "XL 6s", 10, "Pack", 58200),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in adult_items:
        raw_specs.append((bc, br, "Adult Care", sup, nm, var, uom, ul, pr))

    # 4. Tissue & Paper Products (Paseo, Nice, Jolly, Toply, Tessa, Kleenex)
    tissue_items = [
        ("PS", "Paseo", "sinarmas_tissue", "Paseo Smart Facial Tissue 250 Sheets 2-Ply", "250s", 24, "Pcs", 14200),
        ("PS", "Paseo", "sinarmas_tissue", "Paseo Elegant Facial Tissue 250 Sheets 2-Ply", "250s", 24, "Pcs", 16800),
        ("PS", "Paseo", "sinarmas_tissue", "Paseo Ultra Soft Facial Tissue 115 Sheets 3-Ply", "115s", 24, "Pcs", 18400),
        ("PS", "Paseo", "sinarmas_tissue", "Paseo Calorie Absorb Kitchen Towel 2 Rolls", "2 Rolls", 16, "Pack", 22900),
        ("PS", "Paseo", "sinarmas_tissue", "Paseo Bathroom Tissue Ultra Soft 10 Rolls 3-Ply", "10 Rolls", 8, "Pack", 44500),
        ("PS", "Paseo", "sinarmas_tissue", "Paseo Baby Pure Soft Facial Tissue 130 Sheets", "130s", 24, "Pcs", 15600),
        ("PS", "Paseo", "sinarmas_tissue", "Paseo Antibacterial Cleansing Wipes 25 Sheets", "25s", 36, "Pcs", 11900),
        ("NC", "Nice", "sinarmas_tissue", "Nice Genuine Facial Tissue 180 Sheets 2-Ply", "180s", 36, "Pcs", 9850),
        ("NC", "Nice", "sinarmas_tissue", "Nice Facial Tissue Kiloan 900g Soft Pack", "900g", 12, "Pack", 33400),
        ("NC", "Nice", "sinarmas_tissue", "Nice Kitchen Towel Roll 70 Sheets 2-Ply", "1 Roll", 24, "Pcs", 10700),
        ("NC", "Nice", "sinarmas_tissue", "Nice Bathroom Roll Embossed 10 Rolls", "10 Rolls", 8, "Pack", 29800),
        ("JL", "Jolly", "sinarmas_tissue", "Jolly Pop-Up Facial Tissue 200 Sheets 2-Ply", "200s", 36, "Pcs", 8900),
        ("JL", "Jolly", "sinarmas_tissue", "Jolly Culinary Kitchen Towel 150 Sheets", "150s", 24, "Pcs", 12400),
        ("JL", "Jolly", "sinarmas_tissue", "Jolly Bathroom Tissue Coreless 10 Rolls", "10 Rolls", 8, "Pack", 26500),
        ("TP", "Toply", "sinarmas_tissue", "Toply Cocktail Napkin Tissue 100 Sheets", "100s", 36, "Pcs", 9200),
        ("KL", "Kleenex", "softex", "Kleenex Facial Tissue Box Soft & Thick 140s", "140s", 24, "Box", 23400),
        ("KL", "Kleenex", "softex", "Kleenex Bath Tissue Cotton Soft 12 Rolls 3-Ply", "12 Rolls", 6, "Pack", 68900),
        ("KL", "Kleenex", "softex", "Kleenex Viva Kitchen Towel 2 Rolls", "2 Rolls", 16, "Pack", 27800),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in tissue_items:
        raw_specs.append((bc, br, "Tissue & Paper", sup, nm, var, uom, ul, pr))

    # 5. Bath & Body Care (Lifebuoy, Lux, Dove, Biore, Vaseline, Citra, Giv, Nuvo)
    bath_items = [
        ("LB", "Lifebuoy", "unilever", "Lifebuoy Body Wash Total 10 Refill 825ml", "825ml", 12, "Pcs", 36800),
        ("LB", "Lifebuoy", "unilever", "Lifebuoy Body Wash Mild Care Refill 825ml", "825ml", 12, "Pcs", 36800),
        ("LB", "Lifebuoy", "unilever", "Lifebuoy Body Wash Lemon Fresh Refill 400ml", "400ml", 24, "Pcs", 19900),
        ("LB", "Lifebuoy", "unilever", "Lifebuoy Body Wash Cool Fresh Pump 500ml", "500ml", 12, "Pcs", 39500),
        ("LB", "Lifebuoy", "unilever", "Lifebuoy Hand Wash Total 10 Refill 180ml", "180ml", 24, "Pcs", 13400),
        ("LB", "Lifebuoy", "unilever", "Lifebuoy Sabun Batang Total 10 Multipack 4x110g", "4x110g", 18, "Pack", 16900),
        ("LX", "Lux", "unilever", "Lux Botanicals Soft Rose Body Wash Refill 825ml", "825ml", 12, "Pcs", 38400),
        ("LX", "Lux", "unilever", "Lux Botanicals Magical Orchid Refill 400ml", "400ml", 24, "Pcs", 21200),
        ("LX", "Lux", "unilever", "Lux Hijab Series Zaitun & Madu Refill 400ml", "400ml", 24, "Pcs", 21500),
        ("DV", "Dove", "unilever", "Dove Deeply Nourishing Body Wash Refill 850ml", "850ml", 12, "Pcs", 54900),
        ("DV", "Dove", "unilever", "Dove Sensitive Skin Body Wash Pump 550ml", "550ml", 12, "Pcs", 59200),
        ("DV", "Dove", "unilever", "Dove Original Deodorant Roll-On 40ml", "40ml", 24, "Pcs", 22400),
        ("DV", "Dove", "unilever", "Dove Ultimate Repair Dark Marks Spray 150ml", "150ml", 12, "Pcs", 46800),
        ("VS", "Vaseline", "unilever", "Vaseline Healthy Bright UV Extra Brightening 400ml", "400ml", 12, "Pcs", 52300),
        ("VS", "Vaseline", "unilever", "Vaseline Gluta-Hya Dewy Radiance Serum Lotion 330ml", "330ml", 12, "Pcs", 64900),
        ("VS", "Vaseline", "unilever", "Vaseline Repairing Petroleum Jelly Original 100ml", "100ml", 24, "Pcs", 34700),
        ("CT", "Citra", "unilever", "Citra Pearly Glow UV Hand & Body Lotion 380ml", "380ml", 12, "Pcs", 31800),
        ("CT", "Citra", "unilever", "Citra Bengkoang Natural Glow UV Lotion 230ml", "230ml", 24, "Pcs", 21400),
        ("BR", "Biore", "kao", "Biore Guard Active Antibacterial Body Foam 800ml", "800ml", 12, "Pcs", 37200),
        ("BR", "Biore", "kao", "Biore Guard Energetic Cool Body Foam Refill 400ml", "400ml", 24, "Pcs", 20400),
        ("BR", "Biore", "kao", "Biore Pure Mild Body Foam Refill 800ml", "800ml", 12, "Pcs", 38600),
        ("NV", "Nuvo", "wings", "Nuvo Family Sabun Cair Total Protect Refill 825ml", "825ml", 12, "Pcs", 29400),
        ("NV", "Nuvo", "wings", "Nuvo Family Mild Protect Body Wash Refill 450ml", "450ml", 24, "Pcs", 16800),
        ("GV", "Giv", "wings", "Giv Perfumed Beauty Body Wash White Refill 825ml", "825ml", 12, "Pcs", 28900),
        ("GV", "Giv", "wings", "Giv Hijab Tin & Zaitun Body Wash Refill 450ml", "450ml", 24, "Pcs", 16400),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in bath_items:
        raw_specs.append((bc, br, "Bath & Body", sup, nm, var, uom, ul, pr))

    # 6. Hair Care (Pantene, Head & Shoulders, Sunsilk, Clear, Tresemme, Dove, Zinc, Emeron)
    hair_items = [
        ("PT", "Pantene", "pg", "Pantene Pro-V Hair Fall Control Shampoo 400ml", "400ml", 12, "Pcs", 54200),
        ("PT", "Pantene", "pg", "Pantene Pro-V Silky Smooth Care Shampoo 400ml", "400ml", 12, "Pcs", 54200),
        ("PT", "Pantene", "pg", "Pantene Pro-V Anti Dandruff Shampoo 290ml", "290ml", 12, "Pcs", 41800),
        ("PT", "Pantene", "pg", "Pantene 3 Minute Miracle Hair Fall Conditioner 300ml", "300ml", 12, "Pcs", 49500),
        ("PT", "Pantene", "pg", "Pantene Miracles Biotin Strength Shampoo 500ml", "500ml", 12, "Pcs", 72600),
        ("HS", "Head & Shoulders", "pg", "Head & Shoulders Cool Menthol Shampoo 400ml", "400ml", 12, "Pcs", 58900),
        ("HS", "Head & Shoulders", "pg", "Head & Shoulders Lemon Fresh Anti Dandruff 300ml", "300ml", 12, "Pcs", 46200),
        ("HS", "Head & Shoulders", "pg", "Head & Shoulders Sub Zero Sensation 400ml", "400ml", 12, "Pcs", 61400),
        ("HS", "Head & Shoulders", "pg", "Head & Shoulders Supreme Smooth Shampoo 480ml", "480ml", 12, "Pcs", 76500),
        ("SS", "Sunsilk", "unilever", "Sunsilk Black Shine Activ-Infusion Shampoo 320ml", "320ml", 12, "Pcs", 36400),
        ("SS", "Sunsilk", "unilever", "Sunsilk Soft & Smooth Activ-Infusion Shampoo 320ml", "320ml", 12, "Pcs", 36400),
        ("SS", "Sunsilk", "unilever", "Sunsilk Hijab Refresh Anti Dandruff Shampoo 320ml", "320ml", 12, "Pcs", 37800),
        ("SS", "Sunsilk", "unilever", "Sunsilk Super Shampoo Bye Bye Rambut Rontok 160ml", "160ml", 24, "Pcs", 23900),
        ("CL", "Clear", "unilever", "Clear Ice Cool Menthol Anti Dandruff Shampoo 300ml", "300ml", 12, "Pcs", 42700),
        ("CL", "Clear", "unilever", "Clear Complete Soft Care Shampoo 300ml", "300ml", 12, "Pcs", 42700),
        ("CL", "Clear", "unilever", "Clear Men Cool Sport Menthol Shampoo 300ml", "300ml", 12, "Pcs", 44100),
        ("TR", "Tresemme", "unilever", "Tresemme Keratin Smooth Shampoo 340ml", "340ml", 12, "Pcs", 58400),
        ("TR", "Tresemme", "unilever", "Tresemme Keratin Smooth Conditioner 340ml", "340ml", 12, "Pcs", 59900),
        ("TR", "Tresemme", "unilever", "Tresemme Scalp Care Anti Dandruff Shampoo 340ml", "340ml", 12, "Pcs", 56800),
        ("ZN", "Zinc", "wings", "Zinc Shampoo Refreshing Cool Anti Ketombe 340ml", "340ml", 12, "Pcs", 31200),
        ("ZN", "Zinc", "wings", "Zinc Shampoo Clean Active Anti Ketombe 170ml", "170ml", 24, "Pcs", 18400),
        ("ZN", "Zinc", "wings", "Zinc Shampoo Black Shine Urang Aring 340ml", "340ml", 12, "Pcs", 31200),
        ("EM", "Emeron", "wings", "Emeron Nutritive Shampoo Black Shine 340ml", "340ml", 12, "Pcs", 24900),
        ("EM", "Emeron", "wings", "Emeron Hijab Clean & Fresh Shampoo 340ml", "340ml", 12, "Pcs", 26400),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in hair_items:
        raw_specs.append((bc, br, "Hair Care", sup, nm, var, uom, ul, pr))

    # 7. Oral Care (Pepsodent, Close Up, Oral-B, Ciptadent)
    oral_items = [
        ("PP", "Pepsodent", "unilever", "Pepsodent Pencegah Gigi Berlubang 225g", "225g", 24, "Pcs", 14800),
        ("PP", "Pepsodent", "unilever", "Pepsodent Action 123 Herbal Pasta Gigi 190g", "190g", 24, "Pcs", 17400),
        ("PP", "Pepsodent", "unilever", "Pepsodent Sensitive Mineral Expert Gum Care 100g", "100g", 24, "Pcs", 29500),
        ("PP", "Pepsodent", "unilever", "Pepsodent Complete 8 Siwak & Mint 150g", "150g", 24, "Pcs", 18200),
        ("PP", "Pepsodent", "unilever", "Pepsodent Sikat Gigi Nanosoft Clean Isi 3", "3 Pcs", 24, "Pack", 22900),
        ("PP", "Pepsodent", "unilever", "Pepsodent Sikat Gigi Double Care Sensitive Isi 3", "3 Pcs", 24, "Pack", 24600),
        ("CU", "Close Up", "unilever", "Close Up Menthol Fresh Gel Toothpaste 160g", "160g", 24, "Pcs", 18900),
        ("CU", "Close Up", "unilever", "Close Up Everfresh Red Hot Gel 160g", "160g", 24, "Pcs", 18900),
        ("CU", "Close Up", "unilever", "Close Up White Attraction Natural Smile 100g", "100g", 24, "Pcs", 26400),
        ("OB", "Oral-B", "pg", "Oral-B Sikat Gigi All Rounder 123 Soft Isi 3", "3 Pcs", 24, "Pack", 21800),
        ("OB", "Oral-B", "pg", "Oral-B Sikat Gigi Ultra Thin Black Tea Soft Isi 3", "3 Pcs", 24, "Pack", 39400),
        ("OB", "Oral-B", "pg", "Oral-B Essential Dental Floss Mint 50m", "50m", 24, "Pcs", 32700),
        ("CP", "Ciptadent", "wings", "Ciptadent Maxi 12 Plus Cool Mint 225g", "225g", 24, "Pcs", 11900),
        ("CP", "Ciptadent", "wings", "Ciptadent Maxi Herbal Pasta Gigi 190g", "190g", 24, "Pcs", 13600),
        ("CP", "Ciptadent", "wings", "Ciptadent Sikat Gigi Crystal Clean Soft Isi 3", "3 Pcs", 24, "Pack", 14500),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in oral_items:
        raw_specs.append((bc, br, "Oral Care", sup, nm, var, uom, ul, pr))

    # 8. Skincare & Beauty (Wardah, Kahf, Emina, Pond's, Biore UV, Olay)
    skincare_items = [
        ("WD", "Wardah", "paragon", "Wardah UV Shield Essential Gel Sunscreen SPF35 40ml", "40ml", 24, "Pcs", 32400),
        ("WD", "Wardah", "paragon", "Wardah UV Shield Aqua Fresh Essence SPF50 30ml", "30ml", 24, "Pcs", 49800),
        ("WD", "Wardah", "paragon", "Wardah Perfect Bright Creamy Foam Bright+Smooth 100ml", "100ml", 24, "Pcs", 24900),
        ("WD", "Wardah", "paragon", "Wardah Lightening Micellar Gentle Wash 100ml", "100ml", 24, "Pcs", 25400),
        ("WD", "Wardah", "paragon", "Wardah Crystal Secret Pure Treatment Essence 100ml", "100ml", 12, "Pcs", 118500),
        ("WD", "Wardah", "paragon", "Wardah Hydra Rose Dewy Aqua Day Gel 40g", "40g", 12, "Pcs", 89200),
        ("WD", "Wardah", "paragon", "Wardah Nature Daily Aloe Hydramild Multifunction Gel 100ml", "100ml", 24, "Pcs", 33600),
        ("KH", "Kahf", "paragon", "Kahf Oil & Acne Care Face Wash 100ml", "100ml", 24, "Pcs", 36900),
        ("KH", "Kahf", "paragon", "Kahf Skin Energizing & Brightening Face Wash 100ml", "100ml", 24, "Pcs", 36900),
        ("KH", "Kahf", "paragon", "Kahf Triple Protection Sunscreen Moisturizer SPF30 30ml", "30ml", 24, "Pcs", 38400),
        ("KH", "Kahf", "paragon", "Kahf Humbling Forest Eau De Toilette 35ml", "35ml", 12, "Pcs", 68500),
        ("EM", "Emina", "paragon", "Emina Bright Stuff Face Wash 100ml", "100ml", 24, "Pcs", 24500),
        ("EM", "Emina", "paragon", "Emina Sun Battle SPF 45 PA+++ Sunscreen 30ml", "30ml", 24, "Pcs", 43200),
        ("EM", "Emina", "paragon", "Emina Glossy Stain Lip Tint 01 Autumn Bell", "01 Autumn", 24, "Pcs", 42800),
        ("PD", "Pond's", "unilever", "Pond's Bright Miracle Ultimate Clarity Facial Foam 100g", "100g", 24, "Pcs", 34200),
        ("PD", "Pond's", "unilever", "Pond's Age Miracle Whip Cream Night 50g", "50g", 12, "Pcs", 142500),
        ("PD", "Pond's", "unilever", "Pond's Men Energy Charge Facial Foam 100g", "100g", 24, "Pcs", 35800),
        ("BU", "Biore UV", "kao", "Biore UV Aqua Rich Watery Essence SPF50+ 50g", "50g", 12, "Pcs", 104500),
        ("BU", "Biore UV", "kao", "Biore UV Fresh & Bright Oil Control Matte 30g", "30g", 24, "Pcs", 34900),
        ("BU", "Biore", "kao", "Biore Make Up Remover Cleansing Oil 150ml", "150ml", 12, "Pcs", 89400),
        ("BU", "Biore", "kao", "Biore Pore Pack Black Strips 4 Sheets", "4s", 36, "Box", 15900),
        ("OL", "Olay", "pg", "Olay Regenerist Micro-Sculpting Day Cream 50g", "50g", 12, "Pcs", 184500),
        ("OL", "Olay", "pg", "Olay Natural Aura Light Instant Glowing Cream 50g", "50g", 12, "Pcs", 68900),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in skincare_items:
        raw_specs.append((bc, br, "Skincare & Beauty", sup, nm, var, uom, ul, pr))

    # 9. Home Care & Laundry (Rinso, Molto, Sunlight, Wipol, Super Pell, Attack, So Klin, Mama Lemon, Downy)
    home_items = [
        ("RN", "Rinso", "unilever", "Rinso Anti Noda Classic Fresh Deterjen Bubuk 770g", "770g", 12, "Pack", 24800),
        ("RN", "Rinso", "unilever", "Rinso Molto Deterjen Cair Perfume Essence 750ml", "750ml", 12, "Pcs", 26400),
        ("RN", "Rinso", "unilever", "Rinso Matic Front Load Liquid Detergent 1.45L", "1.45L", 8, "Pcs", 54900),
        ("RN", "Rinso", "unilever", "Rinso SensiFresh Gentle Care Liquid 700ml", "700ml", 12, "Pcs", 27800),
        ("ML", "Molto", "unilever", "Molto Pewangi Pakaian All-in-1 Blue Refill 1.6L", "1.6L", 8, "Pcs", 29500),
        ("ML", "Molto", "unilever", "Molto Pure Softener Baby Gentle Refill 650ml", "650ml", 12, "Pcs", 24200),
        ("ML", "Molto", "unilever", "Molto Eau de Parfum Elegant Pelembut 650ml", "650ml", 12, "Pcs", 26800),
        ("SL", "Sunlight", "unilever", "Sunlight Jeruk Nipis Sabun Cuci Piring Refill 650ml", "650ml", 12, "Pcs", 14900),
        ("SL", "Sunlight", "unilever", "Sunlight Extra Higienis Habbatussauda Refill 650ml", "650ml", 12, "Pcs", 16200),
        ("SL", "Sunlight", "unilever", "Sunlight Bio Nature Refill 650ml", "650ml", 12, "Pcs", 17500),
        ("WP", "Wipol", "unilever", "Wipol Karbol Cemara Pembersih Lantai Refill 750ml", "750ml", 12, "Pcs", 16800),
        ("WP", "Wipol", "unilever", "Wipol Karbol Sereh & Jeruk Refill 750ml", "750ml", 12, "Pcs", 17900),
        ("SP", "Super Pell", "unilever", "Super Pell Pembersih Lantai Fresh Apple 770ml", "770ml", 12, "Pcs", 14500),
        ("SP", "Super Pell", "unilever", "Super Pell Pembersih Lantai Lemon Ginger 770ml", "770ml", 12, "Pcs", 14500),
        ("AT", "Attack", "kao", "Attack Jaz1 Semerbak Cinta Deterjen Bubuk 800g", "800g", 12, "Pack", 19800),
        ("AT", "Attack", "kao", "Attack Hygiene Plus Anti Bau Liquid 1.2L", "1.2L", 8, "Pcs", 36900),
        ("AT", "Attack", "kao", "Attack Sensor Matic Deterjen Cair 1.2L", "1.2L", 8, "Pcs", 44200),
        ("AT", "Attack", "kao", "Attack Easy Purple Blossom Powder 700g", "700g", 12, "Pack", 22400),
        ("MG", "Magiclean", "kao", "Magiclean Wiper Dry Sheets Refill 20s", "20s", 16, "Pack", 32500),
        ("MG", "Magiclean", "kao", "Magiclean Bathroom Stain & Mold Spray 400ml", "400ml", 12, "Pcs", 46800),
        ("SK", "So Klin", "wings", "So Klin Softergent Pink Cotton Powder 770g", "770g", 12, "Pack", 21400),
        ("SK", "So Klin", "wings", "So Klin Liquid Deterjen Power Clean Action 720ml", "720ml", 12, "Pcs", 18900),
        ("SK", "So Klin", "wings", "So Klin Lantai Sereh & Geranium Refill 780ml", "780ml", 12, "Pcs", 12800),
        ("SK", "So Klin", "wings", "So Klin Pewangi Pakaian Romantic Pink 800ml", "800ml", 12, "Pcs", 13400),
        ("SK", "So Klin", "wings", "So Klin Pemutih Pakaian Regular 1000ml", "1000ml", 12, "Pcs", 14200),
        ("MM", "Mama Lemon", "wings", "Mama Lemon Jeruk Nipis Refill 680ml", "680ml", 12, "Pcs", 12400),
        ("MM", "Mama Lemon", "wings", "Mama Lime Charcoal Anti Bau Refill 680ml", "680ml", 12, "Pcs", 13900),
        ("DN", "Downy", "pg", "Downy Sunrise Fresh Pelembut Pakaian Refill 900ml", "900ml", 12, "Pcs", 34600),
        ("DN", "Downy", "pg", "Downy Mystique Parfum Collection Refill 850ml", "850ml", 12, "Pcs", 36200),
        ("DN", "Downy", "pg", "Downy Anti Apek Indoor Dry Refill 850ml", "850ml", 12, "Pcs", 36800),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in home_items:
        raw_specs.append((bc, br, "Home Care", sup, nm, var, uom, ul, pr))

    # 10. Beverages & Dairy (Ultra Milk, Indomilk, Teh Kotak, Le Minerale, Good Day, Kapal Api, Hydro Coco)
    bev_items = [
        ("UM", "Ultra Milk", "ultrajaya", "Ultra Milk UHT Full Cream 1000ml", "1L", 12, "Pcs", 17400),
        ("UM", "Ultra Milk", "ultrajaya", "Ultra Milk UHT Cokelat 1000ml", "1L", 12, "Pcs", 17400),
        ("UM", "Ultra Milk", "ultrajaya", "Ultra Milk UHT Low Fat High Calcium 1000ml", "1L", 12, "Pcs", 18900),
        ("UM", "Ultra Milk", "ultrajaya", "Ultra Milk UHT Strawberry 250ml Carton 24s", "24x250ml", 4, "Box", 138500),
        ("UM", "Ultra Milk", "ultrajaya", "Ultra Milk UHT Taro 250ml", "250ml", 24, "Pcs", 6200),
        ("UM", "Ultra Milk", "ultrajaya", "Ultra Milk Mimi Kids Full Cream 125ml 40s", "40x125ml", 2, "Box", 128000),
        ("TK", "Teh Kotak", "ultrajaya", "Teh Kotak Jasmine Melati 300ml", "300ml", 24, "Pcs", 4350),
        ("TK", "Teh Kotak", "ultrajaya", "Teh Kotak Less Sugar Jasmine 300ml", "300ml", 24, "Pcs", 4450),
        ("TK", "Teh Kotak", "ultrajaya", "Teh Kotak Rasa Lemon 200ml Carton 24s", "24x200ml", 4, "Box", 82400),
        ("SM", "Sari Kacang Ijo", "ultrajaya", "Ultra Sari Kacang Ijo Minuman 250ml", "250ml", 24, "Pcs", 5400),
        ("SA", "Sari Asem", "ultrajaya", "Ultra Sari Asem Asli Minuman 250ml", "250ml", 24, "Pcs", 5200),
        ("IM", "Indomilk", "indofood", "Indomilk UHT Full Cream 950ml", "950ml", 12, "Pcs", 16200),
        ("IM", "Indomilk", "indofood", "Indomilk UHT Korean Black Latte 180ml", "180ml", 24, "Pcs", 5300),
        ("IM", "Indomilk", "indofood", "Indomilk Susu Kental Manis Putih Pouch 545g", "545g", 12, "Pcs", 16800),
        ("IC", "Ichi Ocha", "indofood", "Ichi Ocha Teh Hijau Melati PET 350ml", "350ml", 24, "Pcs", 3600),
        ("CL", "Club", "indofood", "Club Air Mineral Botol 600ml Carton 24s", "24x600ml", 4, "Box", 48500),
        ("LM", "Le Minerale", "mayora", "Le Minerale Air Mineral Botol 600ml Carton 24s", "24x600ml", 4, "Box", 56800),
        ("LM", "Le Minerale", "mayora", "Le Minerale Air Mineral 1500ml Carton 12s", "12x1.5L", 4, "Box", 59400),
        ("TP", "Teh Pucuk", "mayora", "Teh Pucuk Harum Melati 350ml Carton 24s", "24x350ml", 4, "Box", 74200),
        ("TP", "Teh Pucuk", "mayora", "Teh Pucuk Harum Less Sugar 350ml", "350ml", 24, "Pcs", 3450),
        ("TR", "Torabika", "mayora", "Torabika Cappuccino Kopi Instan Pack 10x25g", "10x25g", 16, "Pack", 21400),
        ("TR", "Torabika", "mayora", "Torabika Creamy Latte Pack 10x25g", "10x25g", 16, "Pack", 20800),
        ("KJ", "Kopiko", "mayora", "Kopiko Lucky Day Thai Coffee Bottle 180ml", "180ml", 24, "Pcs", 6800),
        ("EG", "Energen", "mayora", "Energen Cereal Vanila Pack 10x34g", "10x34g", 16, "Pack", 21900),
        ("EG", "Energen", "mayora", "Energen Cereal Cokelat Pack 10x34g", "10x34g", 16, "Pack", 21900),
        ("HC", "Hydro Coco", "kalbe", "Hydro Coco Original Coconut Water 500ml", "500ml", 12, "Pcs", 14200),
        ("HC", "Hydro Coco", "kalbe", "Hydro Coco Vita-D Coconut Water 330ml", "330ml", 24, "Pcs", 10400),
        ("FT", "Floridina", "wings", "Floridina Orange Pulp Drink 350ml Carton 12s", "12x350ml", 4, "Box", 38400),
        ("GV", "Golda", "wings", "Golda Coffee Dolce Latte PET 200ml", "200ml", 24, "Pcs", 3500),
        ("IS", "Isoplus", "wings", "Isoplus Isotonic Coconut Water 350ml", "350ml", 24, "Pcs", 3700),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in bev_items:
        raw_specs.append((bc, br, "Beverages & Dairy", sup, nm, var, uom, ul, pr))

    # 11. Pantry, Noodles & Cooking (Indomie, Mie Sedaap, Bimoli, Kecap Bango, Royco, Sasa)
    pantry_items = [
        ("ID", "Indomie", "indofood", "Indomie Mi Goreng Original 85g Pack 5s", "5x85g", 8, "Pack", 14900),
        ("ID", "Indomie", "indofood", "Indomie Mi Goreng Rendang 91g Pack 5s", "5x91g", 8, "Pack", 15400),
        ("ID", "Indomie", "indofood", "Indomie Kuah Soto Mie 70g Carton 40s", "40x70g", 2, "Box", 112500),
        ("ID", "Indomie", "indofood", "Indomie Kuah Ayam Bawang 69g Carton 40s", "40x69g", 2, "Box", 112500),
        ("ID", "Indomie", "indofood", "Indomie Hype Abis Seblak Hot Jeletot 75g", "75g", 40, "Pcs", 3150),
        ("PP", "Pop Mie", "indofood", "Pop Mie Cup Rasa Ayam 75g Carton 24s", "24x75g", 2, "Box", 108400),
        ("PP", "Pop Mie", "indofood", "Pop Mie Cup Pedas Dower 75g", "75g", 24, "Pcs", 4950),
        ("BM", "Bimoli", "indofood", "Bimoli Minyak Goreng Klasik Pouch 2 Liter", "2L", 6, "Pcs", 35800),
        ("BM", "Bimoli", "indofood", "Bimoli Spesial Minyak Goreng Pouch 1 Liter", "1L", 12, "Pcs", 18600),
        ("RC", "Racik", "indofood", "Bumbu Racik Nasi Goreng Indofood 20g Pack 10s", "10x20g", 16, "Pack", 18500),
        ("SI", "Sambal Indofood", "indofood", "Sambal Indofood Extra Pedas Botol 335ml", "335ml", 12, "Pcs", 14200),
        ("MS", "Mie Sedaap", "wings", "Mie Sedaap Goreng Original 90g Pack 5s", "5x90g", 8, "Pack", 14600),
        ("MS", "Mie Sedaap", "wings", "Mie Sedaap Soto Koya Gurih 75g Pack 5s", "5x75g", 8, "Pack", 14200),
        ("MS", "Mie Sedaap", "wings", "Mie Sedaap Korean Spicy Chicken 87g Pack 5s", "5x87g", 8, "Pack", 15900),
        ("MS", "Mie Sedaap", "wings", "Mie Sedaap Cup Rawit Bingit 77g", "77g", 24, "Pcs", 4750),
        ("KS", "Kecap Sedaap", "wings", "Kecap Sedaap Kedelai Hitam Special Pouch 725g", "725g", 12, "Pcs", 19800),
        ("BG", "Bango", "unilever", "Kecap Bango Manis Refill Pouch 735ml", "735ml", 12, "Pcs", 26900),
        ("BG", "Bango", "unilever", "Kecap Bango Light Rendah Gula Pouch 550ml", "550ml", 12, "Pcs", 24500),
        ("BG", "Bango", "unilever", "Bumbu Bacem & Semur Bango Sachet 60g", "60g", 24, "Pcs", 6800),
        ("RY", "Royco", "unilever", "Royco Kaldu Ayam Bumbu Pelezat 230g", "230g", 24, "Pcs", 10400),
        ("RY", "Royco", "unilever", "Royco Kaldu Sapi Bumbu Pelezat 230g", "230g", 24, "Pcs", 10400),
        ("RY", "Royco", "unilever", "Royco Kaldu Jamur Non MSG 40g", "40g", 36, "Pcs", 6200),
        ("SW", "SariWangi", "unilever", "SariWangi Teh Celup Asli Box 50 Kantong", "50s", 24, "Box", 11800),
        ("SW", "SariWangi", "unilever", "SariWangi Teh Melati Box 25 Kantong", "25s", 36, "Box", 7400),
        ("JW", "Jawara", "unilever", "Saus Sambal Jawara Extra Hot Bawang Goreng 270ml", "270ml", 12, "Pcs", 14600),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in pantry_items:
        raw_specs.append((bc, br, "Pantry & Cooking", sup, nm, var, uom, ul, pr))

    # 12. Snacks & Confectionery (Chitato, Qtela, Roma, Beng-Beng, Astor, Malkist, Fitbar)
    snack_items = [
        ("CH", "Chitato", "indofood", "Chitato Keripik Kentang Sapi Panggang 68g", "68g", 24, "Pcs", 11200),
        ("CH", "Chitato", "indofood", "Chitato Keripik Kentang Indomie Goreng 68g", "68g", 24, "Pcs", 11200),
        ("CH", "Chitato Lite", "indofood", "Chitato Lite Nori Seaweed Potato Chips 68g", "68g", 24, "Pcs", 11400),
        ("QT", "Qtela", "indofood", "Qtela Keripik Singkong Barbeque 180g", "180g", 16, "Pcs", 15800),
        ("QT", "Qtela", "indofood", "Qtela Keripik Tempe Original 55g", "55g", 24, "Pcs", 8900),
        ("JZ", "Jetz", "indofood", "Jetz Hollow Choco Fiesta Snack 40g", "40g", 36, "Pcs", 6400),
        ("RM", "Roma", "mayora", "Roma Biskuit Kelapa Classic Pack 300g", "300g", 18, "Pack", 10900),
        ("RM", "Roma", "mayora", "Roma Sari Gandum Sandwich Cokelat 115g", "115g", 24, "Pack", 9400),
        ("RM", "Roma", "mayora", "Roma Malkist Crackers Abon Pack 135g", "135g", 24, "Pack", 8200),
        ("RM", "Roma", "mayora", "Roma Arden Choco Splendid Box 10x30g", "10x30g", 12, "Box", 28500),
        ("BB", "Beng-Beng", "mayora", "Beng-Beng Wafer Chocolate Share It Pouch 95g", "95g", 24, "Pack", 13800),
        ("BB", "Beng-Beng", "mayora", "Beng-Beng Maxx Wafer Box 12x32g", "12x32g", 12, "Box", 39400),
        ("AS", "Astor", "mayora", "Astor Wafer Stick Double Chocolate Box 150g", "150g", 16, "Box", 17600),
        ("BT", "Better", "mayora", "Better Sandwich Biscuit Vanilla Cream 120g", "120g", 24, "Pack", 10200),
        ("SL", "Slai O'lai", "mayora", "Slai O'lai Biskuit Selai Strawberry 128g", "128g", 24, "Pack", 9800),
        ("WK", "Wafello", "mayora", "Wafello Wafer Butter Caramel 114g", "114g", 24, "Pack", 11400),
        ("FB", "Fitbar", "kalbe", "Fitbar Multigrain Chocolate Snack Bar Box 5x22g", "5x22g", 16, "Box", 22900),
        ("FB", "Fitbar", "kalbe", "Fitbar Multigrain Tiramisu Snack Bar Box 5x22g", "5x22g", 16, "Box", 22900),
        ("FB", "Fitbar", "kalbe", "Fitbar Multigrain Fruits Snack Bar Box 5x22g", "5x22g", 16, "Box", 22900),
        ("SL", "Soyjoy", "kalbe", "Soyjoy Crispy Vanilla Soy Bar 25g Box 12s", "12x25g", 12, "Box", 96400),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in snack_items:
        raw_specs.append((bc, br, "Snacks", sup, nm, var, uom, ul, pr))

    # 13. Health, Nutrition & Wellness (Kalbe / Enseval: Prenagen, Diabetasol, Entrasol, Promag, Sakatonik, Woods, Blackmores, Vicks)
    health_items = [
        ("PR", "Prenagen", "kalbe", "Prenagen Mommy Susu Ibu Hamil Velvety Choco 400g", "400g", 12, "Box", 82500),
        ("PR", "Prenagen", "kalbe", "Prenagen Esensis Susu Persiapan Hamil Vanilla 360g", "360g", 12, "Box", 69800),
        ("DB", "Diabetasol", "kalbe", "Diabetasol Nutrisi Diabetes Cappuccino 570g", "570g", 8, "Box", 154200),
        ("DB", "Diabetasol", "kalbe", "Diabetasol Sweetener Zero Calorie 50 Sachets", "50s", 24, "Box", 42600),
        ("ET", "Entrasol", "kalbe", "Entrasol Gold Susu Nutrisi Dewasa Vanilla 560g", "560g", 8, "Box", 128400),
        ("ET", "Entrasol", "kalbe", "Entrasol Platinum High Protein Vanilla 400g", "400g", 8, "Can", 146800),
        ("PM", "Promag", "kalbe", "Promag Tablet Obat Maag Box 3 Blister (36 Tab)", "36 Tab", 24, "Box", 26400),
        ("PM", "Promag", "kalbe", "Promag Cair Gazero Herbal Box 6 Sachets", "6s", 24, "Box", 16800),
        ("SK", "Sakatonik", "kalbe", "Sakatonik ABC Multivitamin Anak Strawberry 30s", "30 Tab", 24, "Box", 19500),
        ("SK", "Sakatonik", "kalbe", "Sakatonik Activ Multivitamin Zat Besi 100ml", "100ml", 24, "Pcs", 16200),
        ("WD", "Woods", "kalbe", "Woods Peppermint Antitussive Obat Batuk 100ml", "100ml", 24, "Pcs", 36900),
        ("WD", "Woods", "kalbe", "Woods Lozenges Honey Lemon Permen Pelega 15s", "15s", 36, "Pack", 9400),
        ("FT", "Fatigon", "kalbe", "Fatigon Spirit Multivitamin Energi Box 30 Kaplet", "30 Kap", 24, "Box", 38400),
        ("MX", "Mixagrip", "kalbe", "Mixagrip Flu & Batuk Strip 4 Kaplet Box 25s", "25 Strip", 12, "Box", 62500),
        ("BM", "Blackmores", "kalbe", "Blackmores Odourless Fish Oil 1000mg 90 Capsules", "90 Caps", 12, "Pcs", 198500),
        ("BM", "Blackmores", "kalbe", "Blackmores Bio C 1000mg Vitamin C 30 Tablets", "30 Tab", 12, "Pcs", 124900),
        ("VC", "Vicks", "pg", "Vicks VapoRub Balsem Pelega Pernapasan 50g", "50g", 24, "Pcs", 38900),
        ("VC", "Vicks", "pg", "Vicks Formula 44 Sirup Obat Batuk 100ml", "100ml", 24, "Pcs", 32400),
        ("SG", "Sangobion", "pg", "Sangobion Kapsul Penambah Darah Strip 10s Box 4s", "40 Caps", 24, "Box", 82600),
        ("NB", "Neurobion", "pg", "Neurobion Forte Vitamin Neurotropik Box 30 Tab", "30 Tab", 24, "Box", 142500),
        ("GL", "Gillette", "pg", "Gillette Mach3 Pisau Cukur Handle + 2 Refill", "1+2s", 24, "Pack", 76400),
        ("GL", "Gillette", "pg", "Gillette Blue II Plus Disposable Razor 5s", "5s", 24, "Pack", 32800),
    ]
    for bc, br, sup, nm, var, uom, ul, pr in health_items:
        raw_specs.append((bc, br, "Health & Wellness", sup, nm, var, uom, ul, pr))

    # Build ProductItem list with deterministic valid EAN-13 barcodes and unique SKUs
    catalog: list[ProductItem] = []
    seen_names: set[str] = set()
    for idx, (bc, br, cat, sup, nm, var, uom, ul, pr) in enumerate(raw_specs, start=1):
        if nm in seen_names:
            continue
        seen_names.add(nm)
        # Indonesian GS1 prefix 899 (or 888 for Kotex)
        prefix = "8888" if br == "Kotex" else "899"
        ean = _ean13_from_seed(prefix, f"{sup}:{nm}")
        sku = _sku_from_seed(bc, idx, f"{sup}:{nm}")
        catalog.append(
            ProductItem(
                sku_code=sku,
                barcode=ean,
                name=nm,
                brand=br,
                category=cat,
                supplier_key=sup,
                variation=var,
                uom=uom,
                unit_label=ul,
                base_price_ex=pr,
            )
        )
    return catalog


PRODUCT_CATALOG: list[ProductItem] = _build_catalog()


# Buyer-specific fictional placeholder warehouse & PIC pools for natural variation
BUYER1_WAREHOUSES = [
    (
        "Gudang Utara - {short} (NND)",
        "Komplek Pergudangan Sentosa Blok A No. 1, Jl. Logistik Utama No. 11, RT.001/RW.001, Kel. Suka Maju,",
        "Kota Mandiri, Banten 15001.",
        ["Komplek Pergudangan Sentosa Blok A No. 1, Jl. Logistik Utama No. 11", "RT.001/RW.001, Kel. Suka Maju", "Kota Mandiri, Banten (ID) 15001", "Indonesia"],
    ),
    (
        "Gudang Timur - Hub (NND)",
        "Kawasan Pergudangan Fajar Indah Blok B No. 22, Jl. Distribusi Raya No. 20, Kec. Karya Timur,",
        "Kota Harapan, Jawa Barat 17002.",
        ["Kawasan Pergudangan Fajar Indah Blok B No. 22, Jl. Distribusi Raya No. 20", "Kec. Karya Timur", "Kota Harapan, Jawa Barat (ID) 17002", "Indonesia"],
    ),
    (
        "Gudang Pusat - DC1 (NND)",
        "Komplek Gudang Karya Bersama Blok C No. 3, Jl. Industri Contoh No. 33, Kec. Niaga Pusat,",
        "Jakarta Contoh, DKI Jakarta 13003.",
        ["Komplek Gudang Karya Bersama Blok C No. 3", "Jl. Industri Contoh No. 33, Kec. Niaga Pusat", "Jakarta Contoh (ID) 13003", "Indonesia"],
    ),
    (
        "Gudang Selatan - DC2 (NND)",
        "Sentra Logistik Bintang Timur Blok D No. 14, Jl. Niaga Selatan No. 44, Kec. Pelabuhan Baru,",
        "Surabaya Contoh, Jawa Timur 60004.",
        ["Sentra Logistik Bintang Timur Blok D No. 14", "Jl. Niaga Selatan No. 44, Kec. Pelabuhan Baru", "Surabaya Contoh, Jawa Timur (ID) 60004", "Indonesia"],
    ),
    (
        "Gudang Barat - Hub (NND)",
        "Taman Pergudangan Makmur Jaya Blok E No. 5, Jl. Raya Kargo No. 55, Kec. Karya Barat,",
        "Bandung Contoh, Jawa Barat 40005.",
        ["Taman Pergudangan Makmur Jaya Blok E No. 5", "Jl. Raya Kargo No. 55, Kec. Karya Barat", "Bandung Contoh, Jawa Barat (ID) 40005", "Indonesia"],
    ),
]

BUYER1_PICS = [
    "N2000556 - Siti Saerah",
    "N2000412 - Rahmat Hidayat",
    "N2000689 - Dian Permatasari",
    "N2000731 - Agus Setiawan",
    "N2000518 - Nurul Aini",
    "N2000804 - Hendra Pratama",
    "N2000625 - Putri Wulandari",
]

BUYER2_WAREHOUSES = [
    ("WH1 - Gudang Sentral Utara", "PT. KILAT CEPAT TEKNOLOGI INDONESIA, Jl. Logistik Contoh No. 12,\nKota Mandiri, Banten 15002, Indonesia"),
    ("WH2 - Gudang Distribusi Timur", "PT. KILAT CEPAT TEKNOLOGI INDONESIA, Jl. Kargo Fiktif KM 5,\nKota Harapan, Jawa Barat 17002, Indonesia"),
    ("WH3 - Gudang Transit Barat", "PT. KILAT CEPAT TEKNOLOGI INDONESIA, Kawasan Niaga Contoh Blok F No. 9,\nTangerang Contoh, Banten 15012, Indonesia"),
    ("WH4 - Gudang Logistik Selatan", "PT. KILAT CEPAT TEKNOLOGI INDONESIA, Jl. Gudang Raya No. 40,\nKota Sejahtera, Jawa Barat 16002, Indonesia"),
    ("WH5 - Gudang Ekspres Pusat", "PT. KILAT CEPAT TEKNOLOGI INDONESIA, Komplek Distribusi Contoh Blok K No. 7,\nJakarta Contoh, DKI Jakarta 11002, Indonesia"),
]

BUYER2_CREATORS = [
    "Zahrotu Diniyah",
    "Rizky Ramadhan",
    "Nabila Khairunnisa",
    "Kevin Wijaya",
    "Tania Kusuma",
    "Dimas Prasetyo",
    "Salsabila Azzahra",
    "Fikri Alamsyah",
]

BUYER3_WAREHOUSES = [
    (
        "WH-A - Gudang Cakramart Timur",
        "(CGW) Blok A No. 10\nGudang Cakramart Komplek\nPergudangan Mitra Fiktif\nJl. Raya Distribusi No. 15\nRT.001/RW.002",
        "Kota Harapan 17003",
    ),
    (
        "WH-B - Gudang Cakramart Utara",
        "Sentra Kargo Blok B No. 2\nGudang Cakramart Kawasan\nPergudangan Indah Contoh\nJl. Pelabuhan Fiktif No. 8",
        "Kota Mandiri 15003",
    ),
    (
        "WH-C - Gudang Cakramart Selatan",
        "Taman Logistik Harmoni\nBlok C No. 18 Gudang Cakramart\nJl. Lingkar Contoh KM 3\nKec. Makmur Jaya",
        "Kota Sejahtera 61003",
    ),
    (
        "WH-D - Gudang Cakramart Barat",
        "Komplek Pergudangan Lestari\nBlok D No. 6\nJl. Industri Fiktif No. 24\nKec. Karya Barat",
        "Kota Lestari 40003",
    ),
    (
        "WH-E - Gudang Cakramart Tengah",
        "Kawasan Logistik Mandiri\nBlok E No. 9 Gudang Cakramart\nJl. Raya Niaga No. 50\nKec. Sentral Timur",
        "Kota Sentosa 50003",
    ),
]

BUYER3_PURCHASING_GROUPS = [
    "C09 - Cakramart",
    "C04 - Health & Beauty",
    "C07 - Ibu & Anak",
    "C12 - Home & Living",
    "C03 - FMCG Groceries",
]

BUYER3_CREATORS = [
    "angelita",
    "ferdian.saputra",
    "melissa.tan",
    "raka.pradana",
    "yuliana.sari",
    "bagus.wibowo",
    "nadine.kusuma",
]

BUYER3_AP_CONTACTS = [
    "WINNY.SABATINI",
    "RATNA.DEWI",
    "CHRISTINE.HALIM",
    "VERONICA.TAN",
]

BUYER4_WAREHOUSES = [
    (
        "MBN ID - Medan Contoh",
        "Kompleks Gudang Logistik Contoh, Jalan Raya Kargo KM 8\nBlok A Nomor 1, Kec. Niaga Utara, Medan Contoh 20004",
        "0215550104",
    ),
    (
        "MBN ID - Depok Contoh",
        "Jl. Raya Distribusi KM 12, Kompleks Pergudangan Mandiri B2\nKec. Karya Selatan, Depok Contoh 16004 · Jawa Barat",
        "0215550114",
    ),
    (
        "MBN ID - Surabaya Contoh",
        "Kompleks Pergudangan Sentra Timur Blok C No. 10\nKec. Pelabuhan Baru, Surabaya Contoh 60004 · Jawa Timur",
        "0315550124",
    ),
    (
        "MBN ID - Bandung Contoh",
        "Kawasan Logistik Parahyangan Contoh Blok D No. 4\nJl. Raya Kargo Barat KM 9, Bandung Contoh 40004 · Jawa Barat",
        "0225550134",
    ),
    (
        "MBN ID - Semarang Contoh",
        "Kawasan Pergudangan Pesisir Contoh Blok E No. 7\nJl. Industri Utara KM 6, Semarang Contoh 50004 · Jawa Tengah",
        "0245550144",
    ),
    (
        "MBN ID - Makassar Contoh",
        "Kawasan Logistik Timur Nusantara Jl. Kargo 3 Kav. F-2\nKec. Niaga Timur, Makassar Contoh 90004 · Sulawesi Selatan",
        "04115550154",
    ),
]

BUYER4_ISSUERS = [
    "lelly.firliny@megaza.co.id",
    "andrea.wijaya@megaza.co.id",
    "bima.pratama@megaza.co.id",
    "clarissa.tan@megaza.co.id",
    "danny.setiawan@megaza.co.id",
    "erika.putri@megaza.co.id",
    "farhan.hakim@megaza.co.id",
]

BUYER5_WAREHOUSES = [
    (
        "IDL",
        "Sentra Gudang Fiktif Utara, Jalan Raya Logistik No. 101, RT 001/RW 002, Kec. Niaga Timur, Kota Harapan, Jawa Barat 17005",
        "0215550105",
    ),
    (
        "IDB",
        "Komplek Kargo Mandiri Blok A2, Jl. Distribusi Selatan KM 6, Kec. Karya Baru, Kab. Harapan, Jawa Barat 17015",
        "0215550115",
    ),
    (
        "IDS",
        "Gudang Mega Contoh Blok C-09, Jl. Lingkar Niaga No. 28, Kec. Sentosa, Kab. Sejahtera, Jawa Timur 61005",
        "0315550125",
    ),
    (
        "IDG",
        "Gudang Pasarku Hub Barat, Kawasan Pergudangan Fiktif Jl. Industri Contoh III, Kota Mandiri, Banten 15005",
        "0215550135",
    ),
    (
        "IDM",
        "Kawasan Logistik Nusantara II, Jl. Kargo Utara No. 14, Kec. Makmur Jaya, Kota Contoh Utara, Sumatera Utara 20005",
        "0615550145",
    ),
]

BUYER5_PICS_SOURCING = [
    "muthia.dewi@pasarku.co.id",
    "aditya.nugraha@pasarku.co.id",
    "felicia.gunawan@pasarku.co.id",
    "galih.prabowo@pasarku.co.id",
    "intan.kusuma@pasarku.co.id",
]

BUYER5_PICS_CATEGORY = [
    "harliana.halin@pasarku.co.id",
    "kevin.hartono@pasarku.co.id",
    "larasati.putri@pasarku.co.id",
    "monica.sanjaya@pasarku.co.id",
    "reza.mahendra@pasarku.co.id",
]
