# Data dictionary

## `worldweatherweb-climate-normals.csv` / `.json` — 1,896 rows (158 × 12)

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `destination` | string | — | Place name, e.g. `Bali` |
| `slug` | string | — | URL slug used on worldweatherweb.com and in the widget/API, e.g. `bali` |
| `destination_type` | string | — | `city`, `country`, or `us_state` |
| `country` | string | — | Country the destination is in (for country rows, itself) |
| `representative_locality` | string | — | Locality the normals represent; for country/state rows this is one named place, not a national average |
| `latitude` | number | decimal degrees | Latitude of the locality |
| `longitude` | number | decimal degrees | Longitude of the locality |
| `month_number` | integer | 1–12 | Calendar month number |
| `month` | string | — | Month name, e.g. `August` |
| `avg_high_c` | number | °C | Monthly mean daily maximum temperature |
| `avg_low_c` | number | °C | Monthly mean daily minimum temperature |
| `avg_temp_c` | number | °C | Monthly mean temperature |
| `avg_high_f` | number | °F | `avg_high_c` in Fahrenheit |
| `avg_low_f` | number | °F | `avg_low_c` in Fahrenheit |
| `rain_mm` | number | mm/month | Monthly precipitation total |
| `rain_days` | number | days/month | Wet days per month (can be fractional: it is a mean) |
| `humidity_pct` | number | % | Mean relative humidity |
| `sun_hours_per_day` | number | hours/day | Mean sunshine hours per day — check `sun_source` |
| `comfort_score_1_10` | integer | 1–10 | WorldWeatherWeb comfort score; method: https://worldweatherweb.com/guides/how-our-comfort-score-works/ |
| `climate_source` | string | — | Provenance of temperature/rain/humidity (`nasa` = NASA POWER climatology, 2001–2020) |
| `sun_source` | string | — | `meteostat` = station normals; `nasa-proxy` = NASA-derived proxy, not station-observed |
| `source_url` | string | — | The destination-month guide this row comes from |

## `destinations.csv` / `.json` — 158 rows

| Column | Type | Meaning |
|---|---|---|
| `destination` | string | Place name |
| `slug` | string | URL slug |
| `destination_type` | string | `city`, `country`, or `us_state` |
| `country` | string | Country |
| `representative_locality` | string | Locality the normals represent |
| `latitude` / `longitude` | number | Coordinates (decimal degrees) |
| `guide_url` | string | Destination guide on https://worldweatherweb.com |

Licence: CC BY 4.0 — attribute WorldWeatherWeb, NASA POWER and Meteostat.
