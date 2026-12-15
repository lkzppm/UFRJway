> Spec › [09 — Transit Data, Hubs and Zones](../09-transit-data-and-hubs.md) › §1–2

## 1. Open data available

| Dataset | Access | License | Use |
|---|---|---|---|
| **GTFS Rio (SPPO buses + BRT)** | data.rio, item `8ffe62ad3b2f42e49814bf941654ea6c`, monthly zip | CC BY 4.0, no key | Monthly import into `transit_*`; stops near hubs; "alternativa de ônibus" |
| **Live GPS SPPO** | `https://dados.mobilidade.rio/gps/sppo` (20 s updates, whole fleet, flaky; returned 500 during research) | CC BY 4.0, no key | Optional proxy via Edge Function cron, filtered to Fundão lines |
| **Live GPS BRT** | `https://dados.mobilidade.rio/gps/brt` (verified live JSON `{veiculos:[{linha, latitude, longitude, sentido, ...}]}`) | no key | "Próximo BRT no Terminal Fundão" |
| Historical GPS / planned trips | BigQuery `rj-smtr` datasets | public BigQuery (GCP account) | analysis only |
| `api.mobilidade.rio` (SMTR static GTFS API) | GPL-3.0 repo `RJ-SMTR/mobilidade-rio-api`; third-party access unverified | | avoid dependency |
| Train (SuperVia), Metro, Barcas | **no official open feeds** | | link out to Moovit/Google Maps; hand-curate last-mile hints |
| Jaé ticketing | no API | | copy only |
| Waze for Cities | public agencies only | | not available unless UFRJ/COR sponsors |
| Live ETA on Linha Vermelha / Ponte | Google Routes (traffic-aware, 10k free) or Mapbox Directions (100k free) | | show ETA on ride card (v1.1) |

Rules: proxy and cache all SMTR feeds server-side (never from phones); check GTFS `feed_info`/modified date before trusting `stop_times` (hub metadata showed 2024-06 at research time).

## 2. Lines serving Fundão (seed for `transit_schedules_ufrj` and hub notes)

- **BRT**: Terminal Fundão (Aroldo Melodia) — TransCarioca (38 Fundão–Alvorada, 42A Galeão–Madureira, verify against GTFS); TransBrasil service 90 Terminal Gentileza ↔ Fundão (04h–00h, 6-min peak since Apr 2024).
- **Municipal**: 321, 323, 325, 327, 329 (Castelo); 485/486 (Ipanema/Siqueira Campos via Linha Vermelha); 616, 913 (Metrô Del Castilho — weekdays only); 634/635 (Saens Peña); 663, 696 (Méier); 910A; 914, 915, 936 (Campo Grande); 945; 979 (Madureira, since Jun 2025).
- **Intermunicipal**: 111C, 113C (Duque de Caxias); 410T, 420T (Barra ↔ São João de Meriti / Nilópolis); 479I (Nova Iguaçu, 30-min headway, 04:10–23:00); 760D (Charitas/Niterói). 416T/417T (Caxias/Xerém–Barra) cross the island without official stops (Aug 2026 petition).
- **UFRJ internal (free, Mon–Fri)**: Line 1 BRT/Estação × Gráfica (10 min 05–19h, 30 min 19–24h); Line 2 Estação × COPPEAD; Line 3 BRT/Estação × Alojamento (24 h); Line 4 × Parque Tecnológico (until 20:30); Line 5 express Estação × CT/CCMN at peaks; Line 6 Alojamento × Reitoria hourly 7–22h; Line 7 weekends 6–19h. All stop at the Estação de Integração next to the BRT terminal.
- **Intercampi** (suspended in breaks): CU → Praia Vermelha 06:30/12:15/17:15 (via Fórum, Av. Pres. Vargas, Central, Cidade Nova) and PV → CU 12:15/15:30/19:00/22:30; express CU → PV 06:30/12:00/17:15; CU → Praça XV 19:30/20:30/21:30/22:20; Praça XV → CU 17:20; CU → Bonsucesso 20:30/21:40/22:20 (some via Norte Shopping/Cascadura); Caxias/Xerém lines per campus site. Operator: Real Brasil. **Curate as seed JSON; re-verify each semester.**

Contacts for timetable changes: transporteintegrado@pu.ufrj.br; PU WhatsApp (21) 96962-3203.
