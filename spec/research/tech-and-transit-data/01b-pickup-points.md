> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §1 (1.6). The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Pickup points, tolls and fuel (§1.6–1.7, 2026-11-13)".

### 1.6 Pickup points: sources and OSM coordinates (researched 2026-11-13)

**Which points the community uses.**
- Caronaê's Fundão hubs, hard-coded in `caronae-ios` `Caronae/CaronaeConstants.m` until commit a34752e (7 Sep 2017, "Sincroniza localidades através da rota /places"): *CT: Bloco A, CT: Bloco D, CT: Bloco H, CCMN: Frente, CCMN: Fundos, Letras, Reitoria, EEFD, CCS: Frente, CCS: HUCFF*; Praia Vermelha *Hub - Frente, Hub - Trás*; centres *CT, CCMN, CCS, EEFD, Reitoria, Letras*. `caronae-backend` `database/seeds/InstitutionSeeder.php` repeats the list, adds *CCS: Fundos* and names the PV hubs *Praia Vermelha: Psicologia* and *Praia Vermelha: Pinel-Fundos*. The seeder is a dev seed; that production data matched it is **unverified** (the 2016–17 app constants did ship).
- Meyer, TCC Poli/UFRJ 2019 (LTC/COPPE): the hubs were placed in the corridors of the centres, not in parking lots or at the kerb, following Jane Jacobs' "eyes on the street"; photos of the points at Letras and "CCMN – Frente"; the CT had the most rides offered and completed. Historically (1960s–80s) people waited at an Av. Brasil "ponto de carona" for the ride in and at parking-lot exits for the ride home.
- Revista Vírus/USP (Caronaê article): the system's tripod was "plataforma digital móvel - pontos de carona - mudança de cultura"; photo of the Letras point.
- Fundo Verde, *Informativo Mobilidade 2* (2014): internal lines Circular 1, 2 and 3 all stop at the Hospital Universitário; municipal 956A/956B end at the HU; 31 internal stops on the island. Moovit (undated) lists "Hospital Universitário (Linhas Internas)" on internal Linha 2.
- DevMob UFRJ BandejApp (`src/Pages/Informacoes/index.tsx`): Fundão RUs are *CT, Central, Letras, 2CT*, which is why "Bandejão Central" can't be matched to an unnamed OSM "Restaurante Universitário" node.
- Fórum de Ciência e Cultura seat: Palácio Universitário, Av. Pasteur 250 (FCC Conselho Diretor minutes 2019/2023, forum.ufrj.br).
- Student posts: the Niterói–Fundão carona piece (*Trem das Onze*, 2019) names only "posto X" in Niterói and the CT as destination, at R$ 7. No web source found for specific off-campus pickup points, so the off-campus presets (§3 of spec 09) were left as they are. **Unverified**: which Niterói "postos" are used today.

**Decision.** Added one hub, **HU — Hospital Universitário (HUCFF)**: backed by Caronaê (app constants and backend), by the internal bus network (Fundo Verde 2014, Moovit) and by the municipal lines that end there. Not added (single source, Caronaê only): CT Bloco D, CCMN fundos, CCS fundos, PV "Psicologia" / "Pinel-Fundos". Nothing renamed.

**Coordinates.** OpenStreetMap (ODbL) centroids from Nominatim `/lookup?osm_ids=…` (the same centroid Photon returns), with Overpass used to search for candidate objects. Generic User-Agent, ≤ 1 request/s. **None of these points was verified on site**; all ship with `location_verified = false` in `supabase/migrations/20261113200001_reference_data_osm_tolls_fuel.sql`.

| Campus / hub | lat | lng | OSM object | Precision note |
|---|---|---|---|---|
| campus `fundao` | -22.85335 | -43.23317 | [R3271449](https://www.openstreetmap.org/relation/3271449) amenity=university "Universidade Federal do Rio de Janeiro" | campus area (was the suburb R3221999) |
| campus `praia_vermelha` | -22.95407 | -43.17567 | [W991851269](https://www.openstreetmap.org/way/991851269) "UFRJ - Campus Praia Vermelha" | campus area |
| campus `centro` | -22.90510 | -43.18084 | [W1052028428](https://www.openstreetmap.org/way/1052028428) Largo de São Francisco de Paula | IFCS square; the Centro "campus" is scattered |
| campus `caxias` | — | — | none | campus not mapped in OSM |
| campus `macae` | -22.38907 | -41.80679 | [W478326509](https://www.openstreetmap.org/way/478326509) "UFRJ", Av. Aluízio da Silva Gomes | campus area |
| CT — Bloco A (entrada principal) | -22.86070 | -43.23103 | [R932910](https://www.openstreetmap.org/relation/932910) Centro de Tecnologia | whole CT building; Bloco A entrance not mapped |
| CT — Bloco H / estacionamento | -22.860924 | -43.227310 | only footway [W367943062](https://www.openstreetmap.org/way/367943062) "Bloco H" in OSM | point supplied by the project owner 2026-11-13 (migration `20261113200002`); not verified on site |
| CCMN | -22.85764 | -43.23254 | [W79879271](https://www.openstreetmap.org/way/79879271) | building |
| CCS — entrada principal | -22.84152 | -43.23386 | [W41088309](https://www.openstreetmap.org/way/41088309) | building; entrance not mapped |
| HU — Hospital Universitário (HUCFF) | -22.84214 | -43.23750 | [W41088303](https://www.openstreetmap.org/way/41088303) amenity=hospital | building |
| Letras / Faculdade de Letras | -22.86069 | -43.22516 | [W59888209](https://www.openstreetmap.org/way/59888209) | building |
| EEFD | -22.84429 | -43.23225 | [R4232381](https://www.openstreetmap.org/relation/4232381) Escola de Educação Física | building |
| Reitoria / Fórum | -22.86263 | -43.22302 | [R5643339](https://www.openstreetmap.org/relation/5643339) "Reitoria" | building (was the garden W594356171) |
| Terminal BRT Fundão / Estação de Integração | -22.83942 | -43.23997 | [W1231160552](https://www.openstreetmap.org/way/1231160552) Terminal Aroldo Melodia | bus station |
| Alojamento estudantil | -22.83820 | -43.22806 | [W41091870](https://www.openstreetmap.org/way/41091870) | building |
| Parque Tecnológico | -22.86501 | -43.21833 | [W562314386](https://www.openstreetmap.org/way/562314386) | centroid of the whole park area |
| Bandejão Central / Praça | — | — | ambiguous: RU nodes N3718079735, N744020266, N1993218561 ("CT 2"), W309553453 | none named "Central" → NULL |
| COPPEAD | -22.86003 | -43.21857 | [W59888192](https://www.openstreetmap.org/way/59888192) | building |
| Portão principal (Av. Venceslau Brás) | — | — | none | no gate/entrance node on the campus outline → NULL |
| Praça General Tibúrcio | -22.95507 | -43.16566 | [W15113185](https://www.openstreetmap.org/way/15113185) | square, ~1 km east of the campus (seed text "em frente ao campus" should be checked) |
| Fórum de Ciência e Cultura | -22.95239 | -43.17450 | [R71857](https://www.openstreetmap.org/relation/71857) Palácio Universitário, Av. Pasteur 250 | building (was Casa da Ciência W257775184, a different address) |
| Largo de São Francisco (FND / IFCS) | -22.90510 | -43.18084 | [W1052028428](https://www.openstreetmap.org/way/1052028428) | square in front of IFCS; FND itself is at Rua Moncorvo Filho (not checked) |
| Praça XV | -22.90294 | -43.17299 | [R7436360](https://www.openstreetmap.org/relation/7436360) Praça Quinze de Novembro | square (was VLT stop N4970876626); Intercampi stop not mapped |
| Escola de Música (Lapa / Passeio) | -22.91336 | -43.17833 | [W1006317089](https://www.openstreetmap.org/way/1006317089) | building |
| Portão do campus (Rod. Washington Luiz km 104,5) | — | — | none | campus not mapped → NULL |
| Estação Santa Cruz da Serra (trem) | — | — | none | no railway station of that name in OSM; nearest SuperVia stations N1053355283 Saracuruna, N1304139978 Morabi, N1304214216 Imbariê. **Unverified** that such a station exists → NULL, check the name on site |
| Polo Universitário (Macaé) | -22.38956 | -41.80717 | [W229061426](https://www.openstreetmap.org/way/229061426) "Pólo Universitário de Macaé" | area |
| NUPEM | -22.32786 | -41.73650 | [W492692688](https://www.openstreetmap.org/way/492692688) "NUPEM - UFRJ" | area |
| Terminal Central (Macaé) | -22.38060 | -41.78036 | [W273901972](https://www.openstreetmap.org/way/273901972) amenity=bus_station | urban bus terminal, not the Rodoviária (W273860844) |
