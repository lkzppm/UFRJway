> Spec › [09 — Transit Data, Hubs and Zones](../09-transit-data-and-hubs.md) › §5

## 5. Corridors and tolls (`app_config.tolls`, shipped by migration)

| Corridor | Serves | Toll |
|---|---|---|
| Linha Vermelha | Centro, Zona Sul (via Aterro), Baixada (Caxias), Ilha | free |
| Linha Amarela | Barra, Jacarepaguá, Méier, Del Castilho | tolled, `linha_amarela` |
| Av. Brasil / Transbrasil | Zona Oeste, Baixada (Nova Iguaçu, SJM) | free |
| Ponte Rio–Niterói | Niterói, São Gonçalo, Maricá | tolled, `ponte_rio_niteroi` (Niterói-bound only per earlier research; not re-confirmed 2026-11) |
| Transcarioca / Av. Brigadeiro Trompowski | Ilha do Governador, Penha, Madureira | free |
| Transolímpica | Recreio, Vargens, Jacarepaguá → Av. Brasil | tolled; **not in config** (no i18n label yet; add `transolimpica` with a label in `packages/shared/src/i18n/pt-BR.ts` if Recreio demand shows up) |

### 5.1 Current values (`app_config.tolls`, category 1 = car, 2 axles, BRL per passage)

Shipped by `supabase/migrations/20261113200001_reference_data_osm_tolls_fuel.sql` with `"verified": true` (decided 2026-11-13: every value has an official, dated source). The JSON holds numbers only (plus the flag); provenance sits in the private key `app_config.reference_data_sources`.

| Key | Value | Effective | Official source |
|---|---|---|---|
| `ponte_rio_niteroi` | **6.60** | 18/03/2026 | Deliberação ANTT nº 75, 13/03/2026, DOU 17/03/2026 (praça P1, categoria 1) |
| `linha_amarela` | **4.00** | 00h 18/04/2026 | LAMSA tariff page (annual IPCA-E adjustment under the concession) |
| (`transolimpica`, not shipped) | 9.95 | 00h 03/05/2026 | ViaRio "Tarifas do pedágio" |

**Linha Amarela status (2026-11):** being charged, by LAMSA. The 2019–2024 fight (booths torn down Oct 2019, LC 213/2019 encampação, STJ allowed it Sep 2020, STF suspended it, provisional R$ 4 under STF conciliation) ended with the Prefeitura–LAMSA agreement of 16/06/2025, homologated by the STF on 17/06/2025: R$ 3,80 from 20/06/2025, LAMSA keeps operating, the lawsuits were closed. Annual adjustment to R$ 4,00 from 18/04/2026. Timeline and URLs: `research/tech-and-transit-data.md` §1.7.

**Refresh:** Ponte, every March (ANTT annual readjustment; search anttlegis for "Ponte Rio-Niterói" deliberações). Linha Amarela, every April (LAMSA IPCA-E adjustment). Each change ships as a new migration updating `tolls` and `reference_data_sources`; if a value can't be confirmed from an official page, set `"verified": false` (the app then offers no toll) instead of guessing.

### 5.2 Fuel price (`app_config.fuel_price_brl_per_l`)

Value **6.48** (R$/L): ANP *Levantamento de Preços de Combustíveis*, weekly summary for **01–07/11/2026**, sheet `MUNICIPIOS`, row `RIO DE JANEIRO / RIO DE JANEIRO / GASOLINA COMUM`, preço médio revenda (81 stations, min 6,09, max 6,99). Retrieved 2026-11-13. Replaces 6.56 (a Jul 2026 state-level figure from a secondary site, no ANP file).

**Refresh procedure (monthly, or when the weekly average moves more than R$ 0,10):**
1. Open https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/levantamento-de-precos-de-combustiveis-ultimas-semanas-pesquisadas and take the newest `resumo_semanal_lpc_*.xlsx` (scrape the link: the date separators in the file name vary between weeks, so the URL can't be built).
2. Sheet `MUNICIPIOS`: row with ESTADO `RIO DE JANEIRO`, MUNICÍPIO `RIO DE JANEIRO`, PRODUTO `GASOLINA COMUM`; column PREÇO MÉDIO REVENDA. Dates are Excel serials (46327 = 2026-11-01); weeks run Sunday–Saturday.
3. Ship a migration that upserts `fuel_price_brl_per_l` and the `fuel_price_brl_per_l` entry of `reference_data_sources` (url, week, stations, retrieved_on). Do not put the value back in `seed.sql`.
4. Rides keep the price they were published with (`cost_breakdown.fuel_price`), so a refresh never changes an existing ride.

A future Edge Function cron can automate steps 1–3; until then it is a manual monthly task.
