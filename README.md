# Regional Commerce, Grocery & Delivery APIs (Swiggy, Zomato, Tesco, Ocado, Flipkart, Talabat, Agoda)

Official starter kit, runnable examples, and Postman collection for accessing **real-time structured JSON** across 15+ high-demand regional commerce, grocery, food delivery, travel, and job platforms using a single REST API or hosted MCP server — powered by [Upscrape](https://upscrape.com).

- **Website:** https://upscrape.com
- **API Documentation:** https://upscrape.com/docs
- **Hosted MCP Server:** `https://data.upscrape.com/mcp` ([Setup Guide](https://upscrape.com/mcp-server))
- **Pricing:** Transparent per-request pricing shown before execution; failed requests are free.

## Supported Regional Platforms (Track A Starter Examples)

| Region | Platform | Official Docs | Use Cases |
| --- | --- | --- | --- |
| India | **Swiggy API** | [upscrape.com/scrapers/swiggy](https://upscrape.com/scrapers/swiggy) | Live restaurant menus, dish prices, delivery ETAs, ratings |
| India | **Zomato API** | [upscrape.com/scrapers/zomato](https://upscrape.com/scrapers/zomato) | Restaurant discovery, structured menus, dining & delivery reviews |
| India | **Blinkit API** | [upscrape.com/scrapers/blinkit](https://upscrape.com/scrapers/blinkit) | Hyperlocal quick-commerce SKU pricing, discounts, dark-store stock |
| India | **Zepto API** | [upscrape.com/scrapers/zepto](https://upscrape.com/scrapers/zepto) | Instant grocery catalog, MRP vs. selling price, pin-code stock |
| India | **Flipkart API** | [upscrape.com/scrapers/flipkart](https://upscrape.com/scrapers/flipkart) | Product listings, seller ratings, price history, customer reviews |
| UK | **Ocado API** | [upscrape.com/scrapers/ocado](https://upscrape.com/scrapers/ocado) | UK online supermarket catalog, nutrition facts, live pricing |
| UK | **Tesco API** | [upscrape.com/scrapers/tesco](https://upscrape.com/scrapers/tesco) | Supermarket SKU search, Clubcard prices, promotions, availability |
| UK | **Sainsbury's API** | [upscrape.com/scrapers/sainsburys](https://upscrape.com/scrapers/sainsburys) | UK grocery prices, Nectar offers, category tracking |
| UK / EU | **Asda, Lidl & Aldi APIs** | [upscrape.com/scrapers/aldi](https://upscrape.com/scrapers/aldi) | Cross-supermarket basket price comparison & inflation tracking |
| UAE / MENA | **Talabat API** | [upscrape.com/scrapers/talabat](https://upscrape.com/scrapers/talabat) | MENA restaurant menus, pricing, and grocery catalog monitoring |
| Global Travel | **Agoda API** | [upscrape.com/scrapers/agoda](https://upscrape.com/scrapers/agoda) | Real-time hotel room rates, availability, and verified guest reviews |
| US / Global | **ZipRecruiter API** | [upscrape.com/scrapers/zip-recruiter](https://upscrape.com/scrapers/zip-recruiter) | Structured job postings, hiring companies, and salary ranges |
| Global Retail | **IKEA API** | [upscrape.com/scrapers/ikea](https://upscrape.com/scrapers/ikea) | Furniture catalog, product dimensions, pricing, and store stock |

## Quickstart (cURL)

```bash
curl -X POST https://data.upscrape.com/v1/execute \
  -H "Authorization: Bearer $UPSCRAPE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platform": "swiggy",
    "action": "search",
    "params": { "query": "biryani", "lat": 12.9716, "lng": 77.5946 }
  }'
```

## Quickstart (Python & Node.js)

- Python: [`quickstart.py`](./quickstart.py) (`UPSCRAPE_API_KEY=... python3 quickstart.py ocado`)
- Node.js: [`quickstart.mjs`](./quickstart.mjs) (`UPSCRAPE_API_KEY=... node quickstart.mjs tesco "organic milk"`)
- Postman Collection: [`upscrape-regional-apis.postman_collection.json`](./upscrape-regional-apis.postman_collection.json)

## Official Upscrape SDKs & Agent Skills

- **Go SDK:** [`pkg.go.dev/github.com/Upscrape/upscrape-go`](https://pkg.go.dev/github.com/Upscrape/upscrape-go)
- **Rust Crate:** [`crates.io/crates/upscrape`](https://crates.io/crates/upscrape) ([docs.rs](https://docs.rs/upscrape))
- **JavaScript / TypeScript SDK:** [`github.com/Upscrape/upscrape-js`](https://github.com/Upscrape/upscrape-js)
- **AI Agent Skills (Claude Code / OpenClaw):** [`github.com/Upscrape/upscrape-agent-skills`](https://github.com/Upscrape/upscrape-agent-skills)

## License

MIT
