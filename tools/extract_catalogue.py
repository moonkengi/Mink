"""Build Mink's browser-ready product catalogue from Encom's source workbooks."""
from __future__ import annotations

import json
from pathlib import Path
import openpyxl


ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "Inventory"
OUT = ROOT / "products.json"

CATEGORY_MAP = {
    "Accessories": "Accessories",
    "AIOs": "All-in-one PCs",
    "Desktops": "Desktops",
    "Laptops": "Laptops",
    "Mobile_Phones": "Mobile phones",
    "Servers": "Servers",
    "Sound": "Audio & conferencing",
    "Tablets": "Tablets",
    "UPS": "Power & backup",
}


def category_for(path: Path) -> str:
    for key, value in CATEGORY_MAP.items():
        if key in path.stem:
            return value
    return "Other"


def master_sheet(workbook):
    return next(sheet for sheet in workbook.worksheets if "(Search)" in sheet.title)


def clean(value):
    if value is None:
        return ""
    return str(value).replace("\n", " ").strip()


products = []
seen = set()
for path in sorted(INVENTORY.glob("*.xlsx")):
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    sheet = master_sheet(workbook)
    rows = list(sheet.iter_rows(values_only=True))
    header_index = next(
        index for index, row in enumerate(rows) if clean(row[0]).lower() == "encom sku"
    )
    headers = [clean(cell) for cell in rows[header_index]]
    for row in rows[header_index + 1 :]:
        record = {headers[index]: clean(value) for index, value in enumerate(row) if index < len(headers)}
        sku = record.get("Encom SKU", "")
        name = record.get("Product Name", "")
        if not sku or not name or (sku, name) in seen:
            continue
        seen.add((sku, name))
        products.append(
            {
                "sku": sku,
                "name": name,
                "category": category_for(path),
                "brand": name.split()[0].title(),
                "fastMover": "YES" in record.get("Fast- Mover", record.get("Fast-Mover", "")).upper(),
                "supplier": record.get("Supplier", ""),
                "supplierSku": record.get("Supplier SKU", ""),
                "tier": record.get("Tier", ""),
                "priceExVat": record.get("Supplier Price (KES Ex VAT)", ""),
                "specs": " · ".join(
                    value
                    for key, value in record.items()
                    if key in {"Processor", "RAM", "Storage", "Screen Size", "Other Key Specs"} and value
                ),
            }
        )

products.sort(key=lambda product: (product["category"], product["brand"], product["name"]))
OUT.write_text(json.dumps(products, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {len(products)} products to {OUT.name}")
