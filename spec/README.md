# UFRJway — Specification Index

**UFRJway** is a carpooling ("carona entre gente da UFRJ") mobile app restricted to the UFRJ community, run as a for-profit company whose rides stay capped cost-sharing (business model in 14, proposal of 2026-11-19). Accounts are created with an institutional e-mail (`@ufrj.br` or `*.ufrj.br`). Drivers publish trips they are already making to or from a UFRJ campus; passengers join and split the real cost of the trip. It formalizes what today happens in dozens of WhatsApp and Facebook groups.

Research date: **2026-09-02**. Every document below is grounded in the raw research reports under `research/` (which carry ~400 cited URLs). Items that could not be confirmed against a primary source are marked **unverified** in the research files; treat them as hypotheses to validate.

## How to read this directory

| # | File | What it answers |
|---|---|---|
| 01 | [01-problem-and-context.md](01-problem-and-context.md) | Why Fundão is hard to reach, who commutes, where they live, what already exists informally. |
| 02 | [02-ufrj-ecosystem-integration.md](02-ufrj-ecosystem-integration.md) | How to verify a UFRJ student (e-mail, CAS, SIGA, CAFe), what UFRJ exposes (nothing public), campus buses, Caronaê, who to partner with. |
| 03 | [03-market-and-lessons.md](03-market-and-lessons.md) | Uber/99/inDrive/BlaBlaCar/Caronaê/Waze Carpool and campus-carpool programs worldwide; what killed them; what to copy. |
| 04 | [04-product-spec.md](04-product-spec.md) | Personas, principles, MVP scope, user flows, feature-by-feature requirements, out-of-scope list. |
| 05 | [05-legal-safety-privacy.md](05-legal-safety-privacy.md) | Cost-sharing vs. remunerated transport, LGPD, driver verification, insurance, payments, app-store rules, safety features. |
| 06 | [06-architecture-and-stack.md](06-architecture-and-stack.md) | Expo + Supabase/PostGIS architecture, services, environments, cost model. |
| 07 | [07-data-model.md](07-data-model.md) | Tables, enums, RLS policies, retention. |
| 08 | [08-matching.md](08-matching.md) | Zone/hub/corridor matching, detour scoring, recurring rides, saved routes matched on publish, demand by corridor. |
| 09 | [09-transit-data-and-hubs.md](09-transit-data-and-hubs.md) | Rio open transit data, Fundão bus/BRT lines, curated pickup hubs and destination zones. |
| 10 | [10-growth-and-launch.md](10-growth-and-launch.md) | Semester-start launch plan, partners, incentives, metrics. |
| 11 | [11-roadmap-and-open-questions.md](11-roadmap-and-open-questions.md) | Phased roadmap, risks, and the questions that must be answered with UFRJ before building certain features. |
| 12 | [12-differentiation-from-caronae.md](12-differentiation-from-caronae.md) | Why a new app instead of (just) Caronaê: side-by-side differences and the pitch paragraph. |
| 13 | [13-mvp-api-contract.md](13-mvp-api-contract.md) | Implementation contract for the first MVP build: auth gate, storage buckets, tables, RPC names/payloads, the seat-confirmation gate, saved routes, waiting list, push kinds, `app_config` keys. |
| 14 | [14-business-model.md](14-business-model.md) | For-profit business model (proposal, 2026-11-19): revenue streams and prices, the legal invariants, unit economics, break-even, profit scenarios, rollout gates. Costs and capacity, plus both simulators, on the private admin site `../apps/admin` (`docs/admin-site.md`). |
| 15 | [15-qa-audit-2026-12-05.md](15-qa-audit-2026-12-05.md) | QA audit of 2026-12-05 (14 test agents on the `main` of that day): 4 critical and 14 high findings, the decisions they need (Q27–Q31 in 11), what holds up and what was not tested. Fix PRs cite its IDs. |
| — | [research/](research/) | Raw research reports with sources: `ufrj-ecosystem.md`, `market-and-competitors.md`, `tech-and-transit-data.md`, `legal-safety-payments.md`, `business-model-and-profit.md`, `landing-opinions.md`. |

Files 05, 06, 07, 09, 10, 11 and 13 and every research report except `research/landing-opinions.md` are **hubs**: each keeps its path, title and opening paragraph, and its **Sections** table maps every § to a file in the directory of the same name (`05-legal-safety-privacy.md` → [`05-legal-safety-privacy/`](05-legal-safety-privacy/)). Files 01, 02, 03, 04, 08, 12, 14 and 15 are whole documents. Layout and citation rules: [How the files are organised](#how-the-files-are-organised).

| Research report (hub) | Date | Sections |
|---|---|---|
| [research/ufrj-ecosystem.md](research/ufrj-ecosystem.md) | 2026-09-02 (§7 2026-11-30, 2026-12-02) | [research/ufrj-ecosystem/](research/ufrj-ecosystem/) |
| [research/market-and-competitors.md](research/market-and-competitors.md) | 2026-09-02 | [research/market-and-competitors/](research/market-and-competitors/) |
| [research/tech-and-transit-data.md](research/tech-and-transit-data.md) | 2026-09-02 (§1.6–1.7 2026-11-13, §9 2026-11-14) | [research/tech-and-transit-data/](research/tech-and-transit-data/) |
| [research/legal-safety-payments.md](research/legal-safety-payments.md) | 2026-09-02 (§9 2026-12-02) | [research/legal-safety-payments/](research/legal-safety-payments/) |
| [research/business-model-and-profit.md](research/business-model-and-profit.md) | 2026-11-19 | [research/business-model-and-profit/](research/business-model-and-profit/) |
| [research/landing-opinions.md](research/landing-opinions.md) | 2026-11-30 | whole file (answers to the landing opinion form; its source is the database, not URLs) |

## How the files are organised

**Hubs and modules.** A spec file that passed the size rule below is a hub: it keeps its path, its title and its opening paragraph (purpose, sources, rules) and a **Sections** table maps every § to the file that holds it, in a sibling directory with the same name. The module text was moved verbatim from the original file on 2026-11-30; nothing was reworded or renumbered.

**Module names start with the section number.**
- `06-payments-and-monetization.md` holds §6 with all its subsections (§6.1–§6.6).
- `07-08-insurance-and-terms.md` holds §7 and §8: consecutive sections too small to stand alone share one file named after the first and the last.
- `02a-…`, `02b-…`, `02c-…` are the parts of one long section, in reading order. A part that does not start with the section's heading says in its first line which section it continues; a table split across parts repeats its header row.
- Research reports follow the same rule, with `00-` for a §0, letters for the parts of a long section (`01a-`, `01b-`), and a name without a number for unnumbered sections (`conclusion.md`, `recommended-stack.md`, `key-implications.md`) and for the source list (`sources.md`).

**Every module opens with a navigation line** (`> Spec › … › §N` or `> Research › … › §N`) that links back to its hub. A research module also says where its sources are: each report keeps its source list whole in `sources.md`, in the report's own grouping, and the claims in a module reach it through inline links, `Source:` lines or `[Sn]` markers. The report's date, scope and the meaning of its labels (**unverified**, **secondary**, **assumption**) stay at the top of the hub.

**Resolving a citation.** `spec NN §N`, `spec/NN §N`, `spec/NN-slug.md §N` and, between spec files, `NN §N` all point to the same place: open `spec/NN-*.md`. In a whole file §N is one of its headings; in a hub the Sections table names the file. A subsection (§6.2) is in its section's file unless the table gives it a row of its own. `research/<report>.md §N` works the same way. Hubs keep the original paths and numbers, so the citations in code, migrations and docs did not change.

**When to split (rule of thumb).**
- Keep a file whole up to about 12 KB (about 3,000 tokens), and also above that while its sections are normally read together (04, 14).
- Past that size, or when a file is about to pass it and its sections are consulted on their own (11), make it a hub.
- Aim for modules of 2–8 KB. A section gets its own file from about 1 KB; smaller neighbours share a range file.
- Split one section into lettered parts only when it alone passes about 10 KB, at `###` headings or between list items or table rows, never inside a paragraph.
- Never renumber. Check sizes with `find spec -name '*.md' -size +12k`.

**Adding content.**
- A new subsection, list item or table row goes into the module that holds its section.
- A new section takes the next free number, in a new module (or at the end of a small range module), plus a row in the hub's Sections table.
- A new research report is `research/<topic>.md`, with its date and scope in the first lines and a `## Sources` list at the end; it becomes a hub with `research/<topic>/` once it passes the size rule. Add it to the research table above and to `CLAUDE.md`.

## The five findings that shape everything

1. **This has been done at UFRJ before and it worked.** Caronaê (2016–2020) reached >16k users and >70k rides. It died from lack of money for servers and app-store fees, not from lack of demand. Its GPL-3.0 code is on GitHub and DCC-IM has a small grant to relaunch it. Decide early whether to partner or differentiate (see 11).
2. **Institutional e-mail is a weak but workable gate.** Every student can self-create a `nome.sobrenome@ufrj.br` alias in the Intranet, but it is a receive-only forwarder and does not prove *current* enrollment. Stronger verification (CAS + SIGA lookup, or CAFe/SAML) requires a formal UFRJ/TIC partnership. There is no public UFRJ API of any kind.
3. **Legally, the rides must be cost-sharing, not ride-hailing, even though the company aims for profit.** No profit for drivers (hard cap on contributions), driver already making the trip, max 4 passengers, no commission on the contribution, money flows passenger-to-driver via Pix outside the app. The end-state revenue model is a **flat platform fee per confirmed seat**, paid separately to UFRJway (05 §6.2), never a cut of the rateio. This keeps it on the BlaBlaCar side of Brazilian case law and outside Rio's app-transport decrees.
4. **Matching is a corridor problem, not an Uber problem.** One endpoint is nearly always a campus. Caronaê's model (zone → neighborhood → physical hub, separate IDA/VOLTA, recurring weekly rides) is the right shape, and the return trip is where most matches happen.
5. **Keep fixed costs near zero.** Expo + Supabase (Postgres/PostGIS, Auth hook for the domain allowlist, Realtime chat) + Expo Push + free map tiles runs a pilot for roughly US$10–45/month. Address entry via hubs/zones instead of free-text autocomplete is what keeps it that cheap at scale.

## Conventions

- Product language: **Portuguese (pt-BR)** for all user-facing text. Code, docs and commit messages in **English**.
- Vocabulary: "carona", "contribuição", "rateio", "ponto de encontro". Never "corrida", "tarifa", "ganhos".
- Campus names: Fundão (Cidade Universitária), Praia Vermelha (PV), Centro, Duque de Caxias, Macaé.
