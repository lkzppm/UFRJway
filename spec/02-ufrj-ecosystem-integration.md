# 02 — UFRJ Ecosystem Integration

Sources: `research/ufrj-ecosystem.md` (all sections). Everything flagged **unverified** there must be confirmed with TIC/UFRJ before it becomes a hard dependency.

## 1. Summary

There is **no public UFRJ API** of any kind (no SIGA API, `dados.ufrj.br` is an empty CKAN portal, no OAuth/OIDC, no gov.br integration). Three identity paths exist, in ascending order of strength and institutional dependency:

| Tier | Mechanism | Proves | Needs UFRJ? | Use in |
|---|---|---|---|---|
| **A** | E-mail OTP to `@ufrj.br` / `*.ufrj.br` | The person controls an institutional alias | No | **MVP** |
| **B** | CAS (`novocas.tic.ufrj.br`) login + SIGA lookup (Caronaê's model) | Active enrollment, name, course, level, photo | Yes (TIC partnership, no public registration) | Phase 2 if partnership lands |
| **C** | CAFe (RNP SAML/Shibboleth federation) | Affiliation via `brEduAffiliationType` | Yes (institution must file SP request + sign SP privacy term) | Alternative to B |

Ship A. Design the `users` table so B or C can upgrade a user's `verification_level` later without migration pain.

## 2. Institutional e-mail (Tier A)

**Facts**
- Any student/professor/staff can self-create `nome.sobrenome@ufrj.br` on `intranet.ufrj.br` (CPF login). One per person, processing up to 1 h.
- It is a **forwarder only**: it redirects mail to a personal inbox and cannot send. So OTP codes work; magic-link "reply" or send-from flows do not; SPF/DKIM checks on inbound mail from students are meaningless.
- Real mailboxes exist for staff/professors (`email.ufrj.br`, Roundcube/SOGo) and for scholarship holders under `@bolsista.ufrj.br`.
- Unit sub-domains confirmed in use: `poli.ufrj.br`, `coppe.ufrj.br`, `macae.ufrj.br`, `dcc.ufrj.br`, `tic.ufrj.br`, `pu.ufrj.br`, `pr7.ufrj.br`, `reitoria.ufrj.br`, `ppgi.ufrj.br`. No definitive list exists.
- No evidence of Google Workspace/Microsoft 365 for the central domain (unit-level Google tenants may exist — unverified).
- Whether aliases are deprovisioned after graduation is **unverified**. Assume they are not.

**Decisions**
- Allowlist rule: `domain = 'ufrj.br' OR domain LIKE '%.ufrj.br'`. Enforce server-side (Supabase Before-User-Created hook, see 06). Do not enumerate sub-domains.
- Use a **6-digit OTP code**, not a magic link (forwarder + React Native deep-link friction).
- Onboarding must include a step "Ainda não tem e-mail @ufrj.br? Crie na Intranet" with the TIC FAQ link, and warn that delivery can take up to an hour and may land in spam of the personal inbox.
- Staff and professors are admitted (they were in Caronaê too, and they are drivers). Show role as self-declared ("Estudante de graduação", "Pós", "Docente", "Técnico") with the e-mail badge; do not claim to verify role.
- Because the alias does not prove *current* enrollment, add a **soft annual re-verification** (re-send OTP every 12 months) and an optional "comprovante" upload (see §4).

## 3. CAS + SIGA (Tier B) — the Caronaê pattern

- UFRJ's real SSO is CAS: `cas.ufrj.br/login` and the newer `novocas.tic.ufrj.br/login` (CPF/passport + Intranet password). It fronts Intranet, SIGA/Portal do Aluno, SISPessoal and CAFe. LDAP (self-registered via CadLDAP) is used by SEI/Nuvem/Chat.
- Caronaê's open-source `caronae-ufrj-authentication` (PHP, GPL-3.0) did: redirect to CAS (phpCAS) → on success query an **internal SIGA Elasticsearch endpoint** (`q=IdentificacaoUFRJ:{id}`) → read `nome`, `nomeCurso`, `situacaoMatricula` (regex `ativ[ao]`), `nivel`, `alunoServidor`, `urlFoto` → issue a token to the app. The SIGA endpoint is network-restricted and undocumented.
- There is **no public process** to register a CAS service. Caronaê got it through a partnership with the TIC superintendence, backed by Fundo Verde and Prefeitura Universitária.
- LGPD note: UFRJ is a public body; sharing personal data from its databases with a private entity requires a convênio communicated to ANPD plus user consent (LGPD art. 26 §1, 27). Plan the partnership as a formal extension project or convênio, not an informal API key.

**Action:** open a conversation with TIC/UFRJ (suporte.tic.ufrj.br) and DCC-IM (caronae@dcc.ufrj.br) early. Ask for: (1) CAS service registration, (2) a minimal "is this CPF/e-mail an active member, and what level" endpoint, (3) attribute release policy. Until then, Tier A.

## 4. Secondary proofs available today (no API)

- SIGA/Portal do Aluno self-issued declarations ("declaração de matrícula ativa", "cotista", "bolsista") carry an authentication code checkable by a human at `gnosys.ufrj.br/Documentos/autenticacao` (web form, no API; scraping legality unverified — do not automate).
- Digital student ID (carteirinha) lives in the "Portal Aluno UFRJ" app (`br.ufrj.siga.mobile`); a screenshot is a weak but cheap proof.
- Use: optional "Comprovante de vínculo" upload reviewed manually → sets `verification_level = 'document'` and a badge. Delete the image after review; keep only reviewer, date, expiry.

## 5. CAFe / eduGAIN (Tier C)

- RNP's SAML 2 / Shibboleth federation; UFRJ is an IdP member; students register a CAFe identity in the Intranet (café icon) using their `@ufrj.br` alias + Intranet password.
- To consume it, UFRJway must become a **Service Provider**: request filed by an institution's designated local responsible, "Termo de privacidade do SP" approved by RNP, Shibboleth SP 3.4 metadata exchange. No OIDC. Costs undisclosed. Student-built apps cannot self-register.
- Schema `brEduPerson` has `brEduAffiliationType ∈ {faculty, student, staff, position, scholarshipawardee, other}`, `brEntranceDate`, `brExitDate`; **which attributes UFRJ's IdP actually releases is unverified**.
- Verdict: same institutional dependency as B, heavier stack (SAML in a mobile app). Prefer B unless TIC prefers to route through CAFe.

## 6. UFRJ transport ecosystem to integrate with (data, not APIs)

| Asset | Owner | Format | Use |
|---|---|---|---|
| Internal lines 1–7 and Intercampi timetables | Prefeitura Universitária (PU) / Ditransp | HTML pages | Curate into `transit_schedules` seed; show "próximo Intercampi" next to ride search; note suspension in breaks |
| External line list (municipal/intermunicipal) | PU | HTML | Seed `hubs` at official stops; cross-check with data.rio GTFS |
| BRT Terminal Fundão | SMTR (city) | GTFS + live GPS (see 09) | "Próximo BRT" widget; hub |
| RioCard/Jaé gratuity | SMTR/concessionaire | none | Copy only: "você pode já ter passe livre; a carona vale pela velocidade e segurança" |
| Auxílio Transporte | PR-7/DAE | none | Copy/links in help |
| Security contacts (DISEG Fundão (21) 97380-2554, PV (21) 99207-4042, CCO 24h WhatsApp (21) 99871-1621) | PU | text | Emergency directory in-app |

## 7. Caronaê — partner, fork, or differentiate

**What it is:** Fundo Verde 2014 winner, launched Apr 2016, DCC-IM extension project, TIC partnership for CAS+SIGA auth, Prefeitura installed 10 colour-coded physical "Pontos de Carona" near parking exits (CT, CCMN, Reitoria, CCS, EEFD, Letras). Zones: Norte, Sul, Oeste, Centro, Baixada, Grande Niterói. Per-ride group chat. No money in-app. >16k users, >70k rides. Offline since Mar 2020 for lack of server/app-store money.

**Where it is now:** GitHub org `caronae` (Laravel backend, Android, Swift iOS, PHP auth adaptor, Terraform) archived Oct 2022 under GPL-3.0; `caronae-site-novo` had commits in Dec 2025; Parque Tecnológico grant R$49,880 for a relaunch pilot with park companies; hiring call Jul 2024; Fundo Verde council reactivated Feb 2026 citing Caronaê. No public relaunch date.

**Options**
1. *Partner*: bring UFRJway as the new client/backend for the Caronaê relaunch. Pros: instant institutional legitimacy, CAS/SIGA path, physical hubs already exist. Cons: GPL-3.0 (if you reuse code, your code is GPL), governance by DCC-IM, slow.
2. *Differentiate*: build independently under a permissive license, target the gaps (intermunicipal corridors Baixada/Niterói/Caxias, women-only, recurring schedules, Pix cost-sharing, transit fallback), and offer interoperability later.
3. *Fork*: legally fine (GPL), technically not attractive (PHP 7 / Laravel 5-era, native apps).

**Recommendation:** option 2 for the codebase, with an explicit, early outreach to DCC-IM and Fundo Verde to avoid a duplicate-app war and to inherit the hubs. Keep the door open to becoming the Caronaê relaunch. Reuse Caronaê's *domain model* (zones, hubs, IDA/VOLTA, routine rides) — ideas are not copyrightable.

## 8. Other UFRJ open-source communities

- `DevMobUFRJ` (extension group): BandejApp (official RU app, TS, 2025), Minerva Pocket, InfoProvas — a natural developer community and distribution channel.
- `ufrj-lab`: design system (AGPL) and gRPC user-service protos (2022) — hints that TIC has internal user services.
- RideUFF (UFF, 2019, idUFF auth) — same problem next door; the Ponte corridor is shared.

## 9. Contacts and channels (from public pages)

| Who | Why | Channel |
|---|---|---|
| TIC/UFRJ | CAS/SIGA/CAFe, e-mail policy | suporte.tic.ufrj.br |
| DCC-IM (Caronaê) | Partnership | caronae@dcc.ufrj.br |
| Fundo Verde | Funding, mobility agenda | fundoverde.ufrj.br |
| Prefeitura Universitária | Physical hubs, transport data, security | transporteintegrado@pu.ufrj.br; comunicacao@pu.ufrj.br |
| Parque Tecnológico | Grants, pilot with companies | parque.ufrj.br |
| DCE / Centros Acadêmicos | Launch, ambassadors | per unit |
| LGPD encarregado UFRJ | If any data flows to/from UFRJ | dadospessoais@reitoria.ufrj.br |
