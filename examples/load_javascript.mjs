// Print the 12 months for one destination. Usage: node load_javascript.mjs [slug]
import { readFileSync } from "node:fs";
const slug = process.argv[2] || "bali";
const rows = JSON.parse(readFileSync(new URL("../data/worldweatherweb-climate-normals.json", import.meta.url)))
  .filter((r) => r.slug === slug);
if (!rows.length) { console.error(`unknown slug: ${slug}`); process.exit(1); }
for (const r of rows)
  console.log(`${r.month.padEnd(10)} high ${r.avg_high_c}C low ${r.avg_low_c}C rain ${r.rain_mm}mm/${r.rain_days}d score ${r.comfort_score_1_10}/10`);
const best = rows.reduce((a, b) => (b.comfort_score_1_10 > a.comfort_score_1_10 ? b : a));
console.log(`Best month for ${rows[0].destination}: ${best.month} (${best.comfort_score_1_10}/10)`);
