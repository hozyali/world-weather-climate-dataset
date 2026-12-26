# WorldWeatherWeb Climate Normals — 158 destinations × 12 months

![WorldWeatherWeb](https://img.shields.io/badge/WorldWeatherWeb-climate%20data-0b3d66) ![License](https://img.shields.io/badge/license-see%20LICENSE-green) ![Destinations](https://img.shields.io/badge/destinations-158-blue)

> Free travel-weather tools and climate data from [WorldWeatherWeb](https://worldweatherweb.com) · [WordPress plugin](https://wordpress.org/plugins/worldweatherweb-climate-widget/) · [Widget picker](https://worldweatherweb.com/widget/)


Monthly climate normals for 158 travel destinations (100 cities, 38 countries,
20 US states), compiled by **[WorldWeatherWeb](https://worldweatherweb.com)**.

Each row is one destination-month (1,896 rows): average high/low/mean
temperature (°C and °F), rainfall (mm), rain days, relative humidity (%),
sunshine hours per day, and a 1–10 comfort score.

## Get the data

- **This repo:** CSV and JSON in [`data/`](data/)
- **Kaggle:** https://www.kaggle.com/datasets/hozyali/climate-normals-for-158-travel-destinations
- **Live guides:** https://worldweatherweb.com
- **WordPress plugin (free climate widget):** https://wordpress.org/plugins/worldweatherweb-climate-widget/

## Files

| File | Contents |
|---|---|
| `data/worldweatherweb-climate-normals.csv` | Main table, 1,896 rows |
| `data/worldweatherweb-climate-normals.json` | Same table as a JSON array of objects (numbers typed) |
| `data/destinations.csv` | Destination index: 158 places with coordinates and guide URLs |
| `data/destinations.json` | Same index as JSON |
| `DATA_DICTIONARY.md` | Every column: type, unit, meaning, provenance |
| `examples/` | Load-and-query examples in Python and JavaScript (no dependencies) |
| `tests/` | Integrity tests: row counts, 12 months per destination, value ranges |

Quick start:

```bash
python3 examples/load_python.py bali
node examples/load_javascript.mjs bali
python3 -m unittest discover -s tests -v
```

## Sources and method

- Temperature, rainfall and humidity normals derive from **NASA POWER**
  climatology (2001–2020 daily records aggregated by month).
- Sunshine hours come from **Meteostat** station normals where available
  (`sun_source = meteostat`, 576 rows); elsewhere they are a NASA-derived
  proxy (`sun_source = nasa-proxy`, 1,320 rows) — check the flag before
  treating sunshine as station-observed.
- Country and US-state rows represent one named locality
  (`representative_locality`), not a national average.
- Comfort score (recalibrated December 2026): starts at 10 for a
  daytime-weighted effective temperature (65% of the average high + 35% of
  the average low) near 20.5 °C, then penalises distance from that ideal,
  rainfall amount, rain days and high humidity (extra penalty for
  hot + humid). Method:
  https://worldweatherweb.com/guides/how-our-comfort-score-works/

## Licence and attribution

Compiled dataset © WorldWeatherWeb, released under **CC BY 4.0** (see `LICENSE`).
Underlying data: NASA POWER (CC BY 4.0) and Meteostat (CC BY 4.0) —
attribute all three when reusing:

> WorldWeatherWeb Climate Normals, https://worldweatherweb.com —
> underlying data NASA POWER and Meteostat, CC BY 4.0.

## Caveats

- Normals describe typical conditions, not a forecast.
- Grid/station values can differ from a specific neighbourhood or altitude.
- Known bias: lows can run cool vs city-centre station normals
  (e.g. Paris September). The comfort score's daytime weighting (above)
  mitigates that bias but does not remove it. Prefer the high/mean and
  rain columns for cross-city comparison.

## Suggested citation

WorldWeatherWeb (2026). *Climate normals for 158 travel destinations
(monthly)*. https://worldweatherweb.com