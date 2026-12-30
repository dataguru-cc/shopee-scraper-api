"""Shopee scraper API: DataGuru Python SDK example.

Runs DataGuru's Shopee APIs and prints the JSON they return:
  - Shopee Product Details: $0.0021 per successful request ($2.10 per 1,000)
  - Shopee Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py shopee-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def shopee_product_details(dg):
    """Shopee Product Details: Get detailed product data from a Shopee product URL, including title, description, all images, variations with stock status, attributes, specifications, ratings and seller location. Prices are not included because Shopee shows them only to logged-in shoppers, so the price fields are usually null."""
    return dg.call(
        "shopee-product-details",
        product_url="https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869",
    )


def shopee_product_search(dg):
    """Shopee Product Search: Search Shopee products by keyword across Southeast Asia and global regional markets (Singapore, Malaysia, Philippines, etc.) and get items with titles, prices, ratings, discount rates, seller locations, and high-resolution images."""
    return dg.call(
        "shopee-product-search",
        query="wireless earbuds",
    )


EXAMPLES = {
    "shopee-product-details": shopee_product_details,
    "shopee-product-search": shopee_product_search,
}
DEFAULT = ['shopee-product-details', 'shopee-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
