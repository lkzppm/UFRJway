> Research › [UFRJ Carpooling App – Background Research](../ufrj-ecosystem.md) › §8. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline (the "Source:" lines and links); the full list is [sources.md](sources.md).

## 8. Google sign-in for UFRJ accounts (2026-12-06)

Asked by the owner on 2026-12-06: add "Entrar com Google" for institutional accounts. This section checks which UFRJ addresses can be Google accounts and whether Google's `hd` hint can restrict the chooser. It builds on §7 (E4, E9, E10, E12).

### 8.1 Where UFRJ mail is hosted (DNS, 2026-12-06)

MX records read through `https://dns.google/resolve?name=<domain>&type=MX` on 2026-12-06 (**verified**, DNS):

| Domain | MX | Platform |
|---|---|---|
| `ufrj.br` | `9 smtp.ufrj.br.` (SPF `v=spf1 ip4:146.164.170.153/32 -all`) | UFRJ's own server, not Google |
| `poli`, `cos`, `nce`, `im`, `eq`, `dre`, `fau`, `letras` `.ufrj.br` | `aspmx.l.google.com` and alternates | Google |
| `coppe`, `ic`, `dcc` `.ufrj.br` | `1 smtp.google.com.` | Google |
| `iq`, `if` `.ufrj.br` | `*.mail.protection.outlook.com` | Microsoft 365 |
| `gta.ufrj.br` | `10 mailhost.gta.ufrj.br.` | own server |
| `pr1`, `pr4`, `macae`, `tic` `.ufrj.br` | `0 email.ufrj.br.` | central UFRJ mail |
| `aluno.ufrj.br`, `med.ufrj.br` | no MX | — |

- This agrees with E4 (§7.1: 25 of 34 unit domains on Google Workspace, 2 on Microsoft 365, the central domain on `smtp.ufrj.br`).
- TIC documents central mail as Roundcube/SOGo on `email.ufrj.br` and does not mention Google. Source: https://wiki.tic.ufrj.br/doku.php?id=servicos%3Aemail (**verified**).
- `ufrj.br` carries two `google-site-verification` TXT records. They only show that someone verified the domain with a Google service; they do not mean mail or accounts are on Google (records **verified**, meaning **inference**).
- The Instituto de Computação moved its students' Gmail login from `@dcc.ufrj.br` to `@ic.ufrj.br`; the old address still receives mail, and former students stay on `dcc.ufrj.br`. Source: https://ic.ufrj.br/noticias/mudanca-do-dominio-dos-emails/ (**verified**). That fits a primary/secondary-domain setup in one Google organization (**inference**).
- There is no student-wide domain (`aluno.ufrj.br` has no MX, **verified**).

### 8.2 Who can sign in with Google

1. **Unit Google Workspace accounts** (PoliMail and the other ~25 Google-hosted unit domains): "Entrar com Google" works on third-party sites (E12, one tenant tested by the owner). The address passes `is_ufrj_email`.
2. **Personal Google accounts registered on a UFRJ address.** Google lets anyone create a Google account on an existing e-mail address after proving it with a code sent there; such an account has `email_verified = true` and no `hd` claim. Every `@ufrj.br` forwarder (§1.1) can become one. Google's "create an account" help page (https://support.google.com/accounts/answer/27441, offers "use your existing email address") — **unverified**: the page was not re-read on 2026-12-06 and the flow was not tested with a UFRJ address.
3. Central `@ufrj.br` addresses are **not** Google Workspace accounts (8.1), so without route 2 a regular `@ufrj.br` user has no Google account on that address.

### 8.3 The `hd` parameter

Source: https://developers.google.com/identity/openid-connect/openid-connect (**verified**):

- The `hd` request parameter takes **one** Workspace/Cloud organization domain (or `*`) and only streamlines the account chooser; Google says not to rely on it for access control, because the request can be modified. The `hd` claim of the ID token is what can be trusted, and it is present only for accounts of an organization.
- Whether a user on a secondary domain of an organization gets the primary domain in `hd` is not stated on that page (**unverified**).
- Supabase keeps the `hd` claim only for `signInWithIdToken`, not for the web redirect flow (E9).

**Decision (spec 13 §1, 2026-12-06):** no `hd` hint. One domain would hide every other unit and every personal Google account on a UFRJ address (8.2), and it adds no security. The institutional rule stays where it is, in the database: the Before-User-Created hook and the `BEFORE INSERT` trigger check the e-mail Google returns, as for the e-mail code (CLAUDE.md rule 4). The app asks Google for `prompt=select_account`, so a person signed in with a personal Gmail first can pick the UFRJ account.

### 8.4 What Google sign-in proves, and what it does not

- Same as the e-mail code: control of a UFRJ address today. Not current enrollment: PoliMail accounts stay with former students (E10), and a personal Google account registered on a `@ufrj.br` forwarder keeps working after the forwarder is gone (**inference**; Google does not re-check the address).
- One person can hold several UFRJ addresses (`nome@ufrj.br`, `nome@poli.ufrj.br`), each a separate UFRJway account; Google sign-in does not change that.
