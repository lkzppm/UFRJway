> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §1 (1.1–1.5). The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Rio transport data".

## 1. Rio de Janeiro public-transport data

### 1.1 data.rio / SMTR open data (municipal: SPPO buses, BRT, vans)

| Dataset | What it is | Access | License / keys |
|---|---|---|---|
| **GTFS do Rio de Janeiro** | Static GTFS with municipal bus lines (SPPO) **and BRT**. "Updated monthly by SMTR". 25.4 MB zip. | data.rio item `8ffe62ad3b2f42e49814bf941654ea6c` (download via ArcGIS item page) | **CC BY 4.0**, no key. Hub metadata shows "modified 2024-06-07" — check freshness before relying on stop_times. |
| **API de GPS dos ônibus (SPPO)** | Real-time vehicle positions for the whole municipal bus fleet, "updated every 20 seconds", filterable by `dataInicial`/`dataFinal`. | `https://dados.mobilidade.rio/gps/sppo` (`?dataInicial=AAAA-MM-DD+HH:MM:SS&dataFinal=...`) | **CC BY 4.0**, **no API key**. Publisher SUBTT/SMTR, contact dados.smtr@prefeitura.rio. The endpoint answered HTTP 500 twice during this session — treat as best-effort, cache aggressively. |
| **API de GPS do BRT** | Same shape for BRT. Verified live: JSON `{ "veiculos": [...] }` with fields `codigo, placa, linha, latitude, longitude, dataHora (epoch ms), velocidade, id_migracao_trajeto, sentido ("ida"/"volta"), trajeto, hodometro, direcao, ignicao, capacidadePeVeiculo, capacidadeSentadoVeiculo`; ~450 records; no auth. | `https://dados.mobilidade.rio/gps/brt` | no key |
| **Histórico de GPS (SPPO/BRT)** | Daily-updated historical positions since 2021-03 (SPPO) / 2021-11 (BRT); planned trips (`viagem_planejada_onibus`), GPS-identified trips (`viagem_onibus`), subsidy data. | BigQuery via the `prefeitura-rio/queries-datario` project / data.rio; SMTR docs at `rj-smtr.github.io/pipelines-docs` list datasets `gtfs, cadastro, monitoramento, financeiro, bilhetagem, subsidio, sustentabilidade`. | Public BigQuery (needs a Google Cloud account; free 1 TB/month query quota). Exact table ids not confirmed — **unverified**. |
| **api.mobilidade.rio** | SMTR's own Django/Postgres "static API" serving GTFS entities (agencies, calendars, routes, shapes, stops, stop_times, trips). Base URLs `https://api.mobilidade.rio`, `api.staging.mobilidade.rio`. | Repo `RJ-SMTR/mobilidade-rio-api` (GPL-3.0 default for the org) | Whether the production API is open to third parties is **unverified**; it backs the city's QR-code bus-stop web app. |
| **pygtfsrealtime** | SMTR repo (AGPL-3.0) for GTFS-Realtime generation — suggests a GTFS-RT feed exists or is planned; no public GTFS-RT URL found. | github.com/RJ-SMTR | **unverified** |

Practical reading for the spec:
- For "is there a bus alternative to this carona?" the static GTFS (stops/routes/shapes) is enough and is CC BY 4.0. Load it into Postgres/PostGIS once a month.
- Live bus positions are free and keyless but the endpoint is flaky and returns the whole fleet (~thousands of rows); proxy it through your backend (Edge Function/cron every 20–60 s) and filter to lines serving Fundão rather than calling it from phones.

### 1.2 Jaé (municipal ticketing)
- Jaé is the city's digital ticketing system (buses, BRT, VLT, vans, "cabritinhos"), run by a concessionaire. University students on federal quotas / ProUni or with per-capita family income ≤ 1 minimum wage get **76 free trips/month** (gratuidade) via the Jaé app (QR code) or card.
- **No public API.** Transaction data is exposed only as an SMTR Power BI transparency dashboard and (aggregated) in the SMTR BigQuery `bilhetagem` datasets (per SMTR docs; FGV note on Jaé database reliability). Adoption was ~10% of transactions in early 2025 (FGV report). Nothing here is usable for per-user integration; at most, the spec can mention "students may already have free bus trips — carpool value is speed/safety, not only price".

### 1.3 Trains, metro, ferries (state concessions — not in data.rio)
- SMTR's GTFS **does not include SuperVia (train) or MetrôRio** (IPEA/ipeaGIT documentation of the Rio GTFS explicitly notes this).
- **MetrôRio**: no official public GTFS/API found. **SuperVia**: a `gtfs_supervia.zip` circulates in research tooling (ipeaGIT/gtfstools issues) but no official open-data page was found. **CCR Barcas** (ferries): only timetables on the concessionaire site / third-party PWAs; no API. All three: **unverified as open data** — assume you must hand-curate timetables or link out to Moovit/Google Maps transit.

### 1.4 Fundão / Cidade Universitária specifics
- **BRT Terminal Fundão** (a.k.a. Terminal Aroldo Melodia, on Ilha do Fundão, with "access to the main campus of UFRJ") is on the **TransCarioca** corridor (routes 38 Fundão–Alvorada and 42A Galeão–Madureira per Wikipedia's station list — dated, verify against current GTFS).
- **BRT TransBrasil** opened 24 Feb 2024 (partial); full corridor operation from 30 Mar 2024. **Service 90 "Terminal Gentileza × Fundão (parador)"** stops at INTO, Vasco da Gama, Benfica, Fiocruz, Hospital de Bonsucesso, Baixa do Sapateiro, Maré and Terminal Fundão. Initially 10h–15h; from 8 Apr 2024 it runs **04h–00h daily, 6-min peak headway** (Prefeitura do Rio). There is no station named "Cidade Universitária" on TransBrasil; the campus is served by Terminal Fundão. Later (2025–26) changes to service 90: **unverified**.
- **Municipal bus lines serving the campus** (UFRJ Prefeitura Universitária, "Conexões Municipais e Intermunicipais"): 321, 323, 325, 327, 329, 485, 486, 616, 634, 635, 663, 696, 910A, 913, 914, 915, 936, 945; intermunicipal 111C, 113C, 410T, 420T, 760D. **616 and 913 connect to Metro Del Castilho** (no weekend service). Most external lines run weekdays only; Saturdays 07–18h. New **line 979 Madureira–Fundão** started 3 Jun 2025 (44 trips/day).
- **UFRJ internal shuttles**: internal lines every 10 min 05h–19h, every 30 min 19h–23h59; "intercampi" lines leave Cidade Universitária for other UFRJ units at the end of evening classes (Prefeitura Universitária "Linhas Internas"). No machine-readable feed; scrape/curate.
- Product implication: the natural pickup hubs are Terminal Fundão (BRT), the CT/CCS/Letras/Reitoria bus stops and the campus gates; the natural "corridors" are Linha Vermelha (→ Zona Norte/Baixada/Centro), Linha Amarela (→ Barra/Jacarepaguá), Av. Brasil (→ Zona Oeste), and Ponte Rio–Niterói (→ Niterói/São Gonçalo).

### 1.5 Traffic data (Linha Vermelha, Ponte Rio–Niterói)
- **Waze for Cities** (formerly Connected Citizens): COR-Rio has been a partner since 2013; the feed is a GeoRSS/JSON polygon feed updated every 2 minutes plus up to 1 TB/month of BigQuery analysis. **Free, but eligibility is public agencies / emergency services / highway concessionaires only** — a student app does not qualify unless UFRJ or COR sponsors it. **No open Waze API** for third parties.
- **Ecovias Ponte** (Rio–Niterói bridge concessionaire) publishes real-time travel time, cameras and an "Ponte Rio-Niterói" app (checks every 5 min, alerts when crossing time ≥ 30 min). No public API found (site returned 403 to automated fetch) — **unverified**; scraping would violate ToS.
- **Google Routes API** (`computeRoutes` with `TRAFFIC_AWARE`) is the practical way to get live ETA for Linha Vermelha / Ponte: Essentials SKU, 10,000 free calls/month (see §2). Mapbox Directions also has live traffic (`driving-traffic` profile), 100,000 free/month.
