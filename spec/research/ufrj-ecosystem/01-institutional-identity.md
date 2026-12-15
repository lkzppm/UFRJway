> Research › [UFRJ Carpooling App – Background Research](../ufrj-ecosystem.md) › §1. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline (the "Source:" lines and links); the full list is [sources.md](sources.md).

## 1. UFRJ institutional identity (email, Intranet, SIGA, CAS)

### 1.1 The @ufrj.br address for students is a *forwarder*, not a mailbox

- Any UFRJ community member (student, professor, staff) can self-create an `@ufrj.br` address by logging in to the Intranet (CPF or passport + password) and clicking "E-mail @ufrj.br". Processing takes up to one hour; one address per person. Source: https://suporte.tic.ufrj.br/kb/faq.php?id=141
- The address follows the pattern `name.surname@ufrj.br` and is described as guaranteeing "a unique identity and recognition across all UFRJ units". Source: https://eq.ufrj.br/area-do-aluno/sobre-a-inscricao-em-disciplinas-aa/
- **Critical for verification design:** the student @ufrj.br address "only redirects the messages it receives with the @ufrj.br to a personal email; it is not possible to send emails using the @ufrj.br address". Source: https://suporte.tic.ufrj.br/kb/faq.php?id=141 (also echoed at https://youtube.govt.lc/e-mail-institucional-ufrj.html). Implication: an email-verification flow (send code to @ufrj.br) works, but you cannot rely on students *sending* from @ufrj.br, nor on SPF/DKIM of an inbound email from them.
- Real mailboxes ("Correio UFRJ", Roundcube/SOGo at https://email.ufrj.br, IMAP/SMTP `email.ufrj.br`, `vmail.tic.ufrj.br`) exist but are provisioned by ticket for **staff (SIAPE), professors and bolsistas** — not for regular students. Sources: https://wiki.tic.ufrj.br/doku.php?id=servicos%3Aemail , https://suporte.tic.ufrj.br/kb/faq.php?id=6 , https://cartadeservicos.ufrj.br/servico/32 , https://suporte.tic.ufrj.br/kb/faq.php?id=44
- Bolsistas (scholarship students) get mailboxes under the domain **`@bolsista.ufrj.br`**, requested by a staff member with the student's DRE. Source: https://suporte.tic.ufrj.br/kb/faq.php?id=44
- No evidence that UFRJ runs Google Workspace or Microsoft 365 for student mail; the TIC docs only describe the in-house Roundcube/SOGo mail (see above). IGEO/UFRJ pages tagged "Google Workspace for Education" exist (https://igeo.ufrj.br/tag/google-workspace-for-education/) — suggesting **unit-level** Google tenants, but this is **unverified** for the central @ufrj.br domain.

### 1.2 Sub-domains used by units (no definitive public list found)

Confirmed in use by official pages:
- `@poli.ufrj.br` — "POLIMAIL", Escola Politécnica communicates with students via @poli.ufrj.br (e.g. sae@poli.ufrj.br, daex@poli.ufrj.br). Source: https://poli.ufrj.br/estudante/faq/ , https://poli.ufrj.br/comunicacao/equipe-e-contatos/
- `@coppe.ufrj.br` — e.g. diretoria@coppe.ufrj.br. Source: https://coppe.ufrj.br/en/students/
- `@macae.ufrj.br` — e.g. decania@macae.ufrj.br; TIC Macaé uses suportemacae@tic.ufrj.br. Source: https://ufrj.br/a-ufrj/contatos/centros-e-unidades/ , https://tic.ufrj.br/wp-content/uploads/2020/05/Tutorial_CAFE_INTRANET.pdf
- `@dcc.ufrj.br` — caronae@dcc.ufrj.br (Caronaê contact). Source: https://github.com/caronae/desafio-tecnico-caronae-dev
- `@tic.ufrj.br`, `@pu.ufrj.br` (Prefeitura), `@pr7.ufrj.br`, `@reitoria.ufrj.br`, `@ppgi.ufrj.br` appear in official contacts (e.g. https://cartadeservicos.ufrj.br/servico/282 , https://ct.ufrj.br/transporte-na-cidade-universitaria-apos-a-retomada-das-atividades-presenciais/ , https://ufrj.br/acesso-a-informacao/lgpd/).
- **Conclusion:** the only address *every* student can obtain is `firstname.lastname@ufrj.br` (forwarder). Sub-domain mailboxes are unit-specific and not universal. A safe allow-list rule is "any address ending in `.ufrj.br` or `@ufrj.br`", but be aware that staff/bolsista/unit addresses are included, and that a @ufrj.br forwarder is not proof of *current* enrollment (there is no public statement about deprovisioning after graduation — **unverified**).

### 1.3 Intranet UFRJ, CAS ("Login UFRJ") and SIGA / Portal do Aluno

- Access to the Intranet (https://intranet.ufrj.br) "is permitted only to professors, technical-administrative staff and students". Students log in with **CPF** (initial password = CPF or DRE); first login requires changing the password and registering an email. Sources: https://intranet.ufrj.br/como-acessar-a-intranet , https://xn--graduao-2wa9a.ufrj.br/index.php/559-sistema-integrado-de-gestao-academica/164-siga
- The Intranet was relaunched on 25 May 2015 on Drupal with **CAS (Central Authentication Service)** single sign-on developed by SuperTIC. Source: https://prefeitura.ufrj.br/2015/05/ufrj-tem-nova-intranet/
- Official TIC doc: UFRJ has two auth mechanisms — **CAS** (CPF + password; used by Intranet, SIGA, SISPessoal, CAFe) and **LDAP** (username + password; used by SEI, Nuvem UFRJ, Chat da TIC; users self-register via "CadLDAP" at cadldap.tic.ufrj.br). Sources: https://suporte.tic.ufrj.br/kb/faq.php?id=206 , https://tic.ufrj.br/tutorial-mecanismos-de-acesso-aos-sistemas/
- Live CAS endpoints: https://cas.ufrj.br/login ("Login UFRJ", credits TIC) and the newer https://novocas.tic.ufrj.br/login (title "Sistema de autenticação central da UFRJ", fields CPF/Passaporte + senha; `intranet.ufrj.br/minha-conta` redirects there with `?service=`). Sources: https://cas.ufrj.br/login , https://novocas.tic.ufrj.br/login?service=https%3A%2F%2Fintranet.ufrj.br%2Fminha-conta
- The TIC documentation contains **no public process for third parties to register a CAS service**; Caronaê obtained CAS + SIGA access via an institutional partnership with the TIC superintendence (see §5). Source: https://coppe.ufrj.br/planeta-coppe/alunos-lancam-aplicativo-para-estimular-o-uso-compartilhado-de-veiculos-no-campus-da-ufrj/
- **SIGA** (Sistema Integrado de Gestão Acadêmica) was developed by NCE/UFRJ; students reach it through the Intranet and can issue the CRID (proof of course enrollment), transcripts and declarations. Sources: http://www.nce.ufrj.br/servicos/siga/ , https://xn--graduao-2wa9a.ufrj.br/index.php/559-sistema-integrado-de-gestao-academica/164-siga
- **Portal do Aluno / "Portal Aluno UFRJ" app** (Android id `br.ufrj.siga.mobile`, iOS id 1478665826, publisher UFRJ, v3.7.2 of 26 May 2024, rating 3.5/5 with complaints of infinite loading) provides document issuance, **digital student ID (carteirinha digital)**, class enrollment and request tracking. Sources: https://play.google.com/store/apps/details?id=br.ufrj.siga.mobile&hl=en_US , https://apps.apple.com/br/app/portal-aluno-ufrj/id1478665826 , https://www.facebook.com/PortalUFRJ/photos/o-portal-do-aluno-tamb%C3%A9m-chamado-de-siga-sistema-integrado-de-gest%C3%A3o-acad%C3%AAmica-%C3%A9/1594576087244709/
- "Identidade Digital UFRJ" as a branded product: **not found**. The closest concepts are the CAS account ("Sistema de autenticação central da UFRJ") and the Intranet "Minha Conta" page. **Unverified** whether TIC uses the term internally.
- LGPD: UFRJ's data-protection officer is the Superintendente-Geral de Governança (contact dadospessoais@reitoria.ufrj.br). Source: https://ufrj.br/acesso-a-informacao/lgpd/ , https://governanca.ufrj.br/lgpd/

### 1.4 eduroam and CAFe credentials (the *federated* identity every student can create)

- eduroam identity at UFRJ = an email address ending in **@ufrj.br** defined in the Intranet; password = the Intranet password. Sources: https://tic.ufrj.br/conheca-o-eduroam/ , https://suporte.tic.ufrj.br/kb/faq.php?id=141
- CAFe registration (TIC Macaé tutorial): log in to Intranet with CPF → click the "café" icon → register a valid institutional email (create @ufrj.br first if needed) → confirm with Intranet password → wait ≥30 min for RNP homologation; then "use the institutional email as ID and the Intranet password on any platform in the world that uses CAFe as login". Source: https://tic.ufrj.br/wp-content/uploads/2020/05/Tutorial_CAFE_INTRANET.pdf ; also https://suporte.tic.ufrj.br/kb/faq.php?id=72 , https://intranet.ufrj.br/cafe-2 , https://eq.ufrj.br/cafe/

---
