# 09 — Transit Data, Hubs and Zones

Sources: `research/tech-and-transit-data.md` §1, `research/ufrj-ecosystem.md` §4.

## Sections

| § | Contents | File |
|---|---|---|
| 1–2 | 1. Open data available / 2. Lines serving Fundão (seed for `transit_schedules_ufrj` and hub notes) | [01-02-open-data-and-fundao-lines.md](09-transit-data-and-hubs/01-02-open-data-and-fundao-lines.md) |
| 3–4 | 3. Curated hubs (seed `hubs`) / 4. Zones and bairros (seed `zones`, `bairros`) | [03-04-hubs-and-zones.md](09-transit-data-and-hubs/03-04-hubs-and-zones.md) |
| 5 | 5. Corridors and tolls (`app_config.tolls`, shipped by migration): 5.1 Current values (`app_config.tolls`, category 1 = car, 2 axles, BRL per passage); 5.2 Fuel price (`app_config.fuel_price_brl_per_l`) | [05-corridors-tolls-and-fuel.md](09-transit-data-and-hubs/05-corridors-tolls-and-fuel.md) |
| 6 | 6. Transit fallback feature (v1.1) | [06-transit-fallback.md](09-transit-data-and-hubs/06-transit-fallback.md) |

Each row is one file in [`09-transit-data-and-hubs/`](09-transit-data-and-hubs/). Section numbers never change, so a citation such as "spec 09 §N" resolves through this table (subsections such as §N.M are in their section's file). How spec files are split: [README.md](README.md#how-the-files-are-organised).
