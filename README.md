# Shopee Scraper API

Scrape Shopee with a JSON API. This repo has working Python examples for DataGuru's Shopee scraper APIs: Shopee Product Details and Shopee Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Shopee APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Shopee Product Details](#shopee-product-details) | Get detailed product data from a Shopee product URL, including title, description, all images, variations with stock status, attributes, specifications, ratings and seller location. Prices are not included because Shopee shows them only to logged-in shoppers, so the price fields are usually null. | $0.0021 | [https://dataguru.cc/apis/shopee-product-details/](https://dataguru.cc/apis/shopee-product-details/) |
| [Shopee Product Search](#shopee-product-search) | Search Shopee products by keyword across Southeast Asia and global regional markets (Singapore, Malaysia, Philippines, etc.) and get items with titles, prices, ratings, discount rates, seller locations, and high-resolution images. | $0.0012 | [https://dataguru.cc/apis/shopee-product-search/](https://dataguru.cc/apis/shopee-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/shopee-scraper-api.git
cd shopee-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py shopee-product-details
```

## Examples

Every example covers all 2 Shopee APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O shopee.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Shopee Product Details

Get detailed product data from a Shopee product URL, including title, description, all images, variations with stock status, attributes, specifications, ratings and seller location. Prices are not included because Shopee shows them only to logged-in shoppers, so the price fields are usually null.

- Endpoint: `POST https://api.dataguru.cc/api/v1/shopee/products/details`
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/shopee-product-details/
- Documentation: https://dataguru.cc/documentation/shopee-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Shopee product URL (e.g. https://shopee.sg/product-name-i.12345678.9876543210). |
| `region` | string | no | Two-letter country/region code (default SG). |

**Response fields:** `item_id`, `shop_id`, `product_url`, `title`, `brand`, `model`, `description`, `highlights`, `pricing`, `rating`, `seller`, `shipping`, `availability`, `warranty`, `specifications`, `features`, `image`, `images`, `variation_options`, `variations`, `attributes`, `badges`, `region`, `domain`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shopee/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "item_id": "12815045869",
  "shop_id": "520130789",
  "product_url": "https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869",
  "title": "🔥ready stock🔥 Wireless Mouse 2.4Ghz Receiver Optical Adjustable Silent led usb Rechargeable for Laptop notebook 鼠标",
  "brand": null,
  "model": "2.4GHz/ 2.4GHz + Bluetooth",
  "description": "🎉 Welcome to our shop! 1️⃣ We are a local seller. 24 hours shipping, 1-2 days delivery! 2️⃣ All products are in stock, you can order directly. 3️⃣ Follow our shop for free vouchers! 4️⃣ Welcome distribution/resale/wholesale/agent! 📌 If you have any questions, please contact us. We will try our best to solve your problem. 💖 We hope you can have a pleasant shopping experience in our shop! 【𝙋𝙧𝙤𝙙𝙪𝙘𝙩…",
  "highlights": [
    "1 ★ Wireless receiver",
    "1 ★ USB charging cable",
    "🎉 Welcome to our shop! 1️⃣ We are a local seller",
    "24 hours shipping, 1-2 days delivery! 2️⃣ All products are in stock, you can order directly",
    "3️⃣ Follow our shop for free vouchers! 4️⃣ Welcome distribution/resale/wholesale/agent! 📌 If you have any questions, please contact us"
  ],
  "pricing": {
    "price": null,
    "original_price": null,
    "currency": "SGD",
    "currency_symbol": "$",
    "discount_percentage": 60,
    "discount_label": null
  },
  "rating": {
    "average_rating": 4.83
  },
  "seller": {
    "shop_id": "520130789",
    "location": "SG",
    "shop_url": "https://shopee.sg/shop/520130789"
  },
  "shipping": {
    "ships_from": "SG",
    "is_local_delivery": true,
    "is_free_shipping": false
  },
  "availability": {
    "is_in_stock": true,
    "status": "IN_STOCK"
  },
  "warranty": null,
  "specifications": {
    "Product name": "2.4G + Bluetooth wireless mouse",
    "Battery capacity": "500mAh",
    "Model": "2.4GHz/ 2.4GHz + Bluetooth",
    "Buttons": "4 buttons",
    "DPI value": "800-1200-1600",
    "Power supply mode": "rechargeable lithium battery",
    "Dimensions": "112x58x25mm",
    "Receiver": "ergonomic support for external receiver Working distance 10 meters",
    "Wireless carrier frequency": "2402MHz-2480MHz",
    "Wireless working channels": "16, automatic frequency hopping",
    "Key stroke": "0.8mm",
    "Keystroke force": "60-70±10g",
    "Key life times": "3 million times",
    "System requirements": "Windows2000/XP/Vista/Linux/7/ and MAC operating system 9: Brand switch, better click effect, improved use comfort, silent design of left and right buttons, quieter"
  },
  "features": [
    {
      "feature": "Engineering design",
      "benefit": "stylish appearance and comfortable feel"
    },
    {
      "feature": "Optical positioning",
      "benefit": "positioning is more accurate"
    },
    {
      "feature": "Smart mini receiver",
      "benefit": "automatic connection, no need for cumbersome code matching"
    }
  ],
  "image": "https://down-sg.img.susercontent.com/file/sg-11134207-7rdyf-lzsvvtriunqv7e",
  "images": [
    "https://down-sg.img.susercontent.com/file/sg-11134207-7rdyf-lzsvvtriunqv7e",
    "https://down-sg.img.susercontent.com/file/acf5991e0eab8ddefbf8b759be65cac0",
    "https://down-sg.img.susercontent.com/file/c57b2fe1f309b44fe6fe951cad7fad3a",
    "https://down-sg.img.susercontent.com/file/daf349cdeda1a8676799ac8dd369ebc3",
    "https://down-sg.img.susercontent.com/file/980f49af43e593da6f7028982ab575a8"
  ],
  "variation_options": [
    {
      "name": "Type",
      "values": [
        {
          "value": "2.4G+BT5.2 Back",
          "image": "https://down-sg.img.susercontent.com/file/sg-11134207-23020-cmoc8m9x81nv40"
        },
        {
          "value": "2.4G+BT5.2 Grey",
          "image": "https://down-sg.img.susercontent.com/file/sg-11134207-23020-dbkz6g6x81nve2"
        }
      ]
    }
  ],
  "variations": [
    {
      "variation_id": "267874649745",
      "name": "USB Keyboard Light",
      "options": {
        "Type": "USB Keyboard Light"
      },
      "in_stock": true,
      "image": "https://down-sg.img.susercontent.com/file/sg-11134201-825af-mrv31qp67htz54"
    },
    {
      "variation_id": "95001386040",
      "name": "Mousepad Grey",
      "options": {
        "Type": "Mousepad Grey"
      },
      "in_stock": true,
      "image": "https://down-sg.img.susercontent.com/file/777ba7065e6d18fcf06f3dc4a5d97b15"
    },
    {
      "variation_id": "95001386039",
      "name": "Mousepad Black",
      "options": {
        "Type": "Mousepad Black"
      },
      "in_stock": true,
      "image": "https://down-sg.img.susercontent.com/file/3bb2a3c4e0993335722bf31f276eb1ff"
    }
  ],
  "attributes": [
    {
      "name": "Connection Type",
      "value": "Wireless"
    },
    {
      "name": "Gaming Focused",
      "value": "No"
    },
    {
      "name": "Bundle Set",
      "value": "No"
    }
  ],
  "badges": [],
  "region": "SG",
  "domain": "shopee.sg",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Shopee Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Shopee Product Search

Search Shopee products by keyword across Southeast Asia and global regional markets (Singapore, Malaysia, Philippines, etc.) and get items with titles, prices, ratings, discount rates, seller locations, and high-resolution images.

- Endpoint: `POST https://api.dataguru.cc/api/v1/shopee/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/shopee-product-search/
- Documentation: https://dataguru.cc/documentation/shopee-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return. Default: `20`. |
| `page` | integer | no | Page number for pagination. Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "wireless earbuds" or "mechanical keyboard" |
| `region` | string | no | Two-letter country/region code (SG, MY, PH, ID, VN, TH, TW, BR). Default: `SG`. |

**Response fields:** `query`, `region`, `domain`, `page`, `page_title`, `total_results`, `returned_results`, `search_url`, `products`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shopee/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wireless earbuds"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "region": "string",
  "domain": "string",
  "page": 0,
  "page_title": "string",
  "total_results": 0,
  "returned_results": 0,
  "search_url": "https://example.com/...",
  "products": [
    {
      "item_id": "1234567890",
      "shop_id": "1234567890",
      "title": "string",
      "brand": "string",
      "url": "https://example.com/...",
      "price": 0.0,
      "original_price": 0.0,
      "currency": "USD",
      "currency_symbol": "string",
      "discount_percentage": 0,
      "discount_label": "string",
      "rating": 0.0,
      "seller_location": "string",
      "is_local_delivery": false,
      "warranty": "string",
      "image": "string",
      "image_webp": "string",
      "badges": [
        "string"
      ],
      "is_mall": false,
      "is_preferred": false,
      "display_model_id": "1234567890",
      "extra_params": {}
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Shopee Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
