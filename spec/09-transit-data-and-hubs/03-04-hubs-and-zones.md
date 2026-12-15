> Spec › [09 — Transit Data, Hubs and Zones](../09-transit-data-and-hubs.md) › §3–4 · the coordinates status note (2026-11-13) is at the end of §6: [06-transit-fallback.md](06-transit-fallback.md)

## 3. Curated hubs (seed `hubs`)

Coordinates are **to be captured on site or from OpenStreetMap** during implementation; do not ship guessed coordinates. Mirror Caronaê's 10 colour-coded "Pontos de Carona" and ask PU whether the signs still exist. Caronaê's list (hard-coded in its iOS app until Sep 2017, then served by `/places`; same names in its backend seeder): **CT: Bloco A, CT: Bloco D, CT: Bloco H, CCMN: Frente, CCMN: Fundos, Letras, Reitoria, EEFD, CCS: Frente, CCS: HUCFF**; Praia Vermelha "Hub - Frente" / "Hub - Trás" (later "Psicologia" and "Pinel-Fundos"). Sources and the per-point OSM table: `research/tech-and-transit-data.md` §1.6.

### Fundão (campus `fundao`)
| Hub | Where | Notes |
|---|---|---|
| CT — Bloco A (entrada principal) | Centro de Tecnologia | busiest; engineering; lit |
| CT — Bloco H / estacionamento | CT rear parking exit | driver-friendly exit |
| CCMN | Centro de Ciências Matemáticas e da Natureza | near IM/IF/IQ |
| CCS — entrada principal | Centro de Ciências da Saúde | medicine, biology; HU nearby |
| HU — Hospital Universitário (HUCFF) | Hospital Universitário Clementino Fraga Filho | added 2026-11-13: Caronaê hub "CCS: HUCFF", stop of every internal line (Fundo Verde 2014, Moovit Linha 2), terminus of municipal 956A/956B |
| Letras / Faculdade de Letras | Av. Horácio Macedo | |
| EEFD | Escola de Educação Física | |
| Reitoria / Fórum | Prédio da Reitoria | central |
| Terminal BRT Fundão / Estação de Integração | Aroldo Melodia | transit interchange; BRT + internal lines |
| Alojamento estudantil | Alojamento | 24 h internal line 3 |
| Parque Tecnológico | Parque | staff/companies; Caronaê relaunch pilot |
| Bandejão Central / Praça | | evening rendezvous |
| COPPEAD | | Line 2 |

### Praia Vermelha (`praia_vermelha`)
Portão principal Av. Venceslau Brás; Praça General Tibúrcio (bus/metro Botafogo walk); Fórum de Ciência e Cultura.

### Centro (`centro`)
Largo de São Francisco (FND/IFCS); Praça XV (Intercampi stop); Escola de Música (Lapa/Passeio).

### Duque de Caxias (`caxias`)
Campus gate on Rod. Washington Luiz km 104,5; Santa Cruz da Serra station (Trem).

### Macaé (`macae`)
Polo Universitário, NUPEM, Terminal Central — phase 2+.

### Off-campus meeting points (free-text presets by zone)
Praça Saens Peña (Tijuca), Largo do Machado, Metrô Botafogo, Estação Central do Brasil, Terminal Alvorada (Barra), Norte Shopping, Estação Del Castilho, Terminal Gentileza, Terminal Nova Iguaçu, Terminal de Caxias, Posto da Alameda São Boaventura / Praça Araribóia (Niterói), Terminal de São Gonçalo (Alcântara). Stored as `bairro` presets with a suggested `meeting_point_text`; drivers can override.

## 4. Zones and bairros (seed `zones`, `bairros`)

Zones follow Caronaê / Plano Diretor: **Zona Norte, Zona Sul, Zona Oeste, Centro, Baixada Fluminense, Grande Niterói (Niterói + São Gonçalo + Maricá), Outros (Caxias/Magé/Petrópolis…)**.

Bairros: import the city of Rio's official bairro list (data.rio "Limite de Bairros", 160+ bairros, with centroids) and add municipality-level entries plus principal bairros for Niterói (Icaraí, Centro, Santa Rosa, Fonseca, São Francisco, Charitas, Ingá), São Gonçalo (Alcântara, Centro, Neves), Duque de Caxias (Centro, Xerém, Jardim Primavera, Vila São Luís), Nova Iguaçu (Centro, Comércio), Nilópolis, São João de Meriti, Belford Roxo, Mesquita, Queimados, Magé, Maricá. Adjacency table for neighbouring bairros as in 08 §2.

Demand priorities (from Caronaê data): Tijuca, Copacabana, Botafogo, Vila Isabel, Ipanema, Barra, Flamengo, Recreio, Centro de Niterói, Baixada (Nova Iguaçu, Caxias).
