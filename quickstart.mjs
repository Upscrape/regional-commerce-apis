const apiKey = process.env.UPSCRAPE_API_KEY;
const platform = process.argv[2] || "tesco";
const query = process.argv[3] || "organic milk";

if (!apiKey) {
  console.error("Set UPSCRAPE_API_KEY first (https://upscrape.com).");
  process.exit(1);
}

const res = await fetch("https://data.upscrape.com/v1/execute", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({ platform, action: "search", params: { query } }),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}:`, await res.text());
  process.exit(1);
}

console.log(JSON.stringify(await res.json(), null, 2));
