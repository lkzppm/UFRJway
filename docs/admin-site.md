# Private admin site (Cloudflare Pages + Access)

The internal site of the project: the business plan (`/`, from `spec/14-business-model.md`), the cost and capacity plan (`/custos/`) and the answers of the landing page's opinion form (`/opinioes/`, spec/10 §8). It is an Astro app, `apps/admin` (`@ufrjway/admin`), that only an allowlist of people can open: the repo collaborators and the mentor.

History: decided 2026-11-22 as the plan site (`apps/plan`, Pages project `ufrjway-plano`), rebuilt that day from two hand-written HTML files into the Astro app; **renamed to the admin site on 2026-11-24** (`apps/admin`, project `ufrjway-admin`) when the opinion results were added. A Pages project cannot be renamed, so `ufrjway-admin` is a new project with its own Access applications; the project `ufrjway-plano` was deleted the same day and the access workflow removes its two Access applications.

**How it is built.** It shares the landing's design system instead of copying it: `@landing` (an alias to `apps/landing/src`) gives the colour tokens, `global.css`, the icons, the wordmark and the theme switch, and `scripts/sync-assets.mjs` copies the landing's fonts and icons into `apps/admin/public` before every dev/build (gitignored there). What the site adds lives in `apps/admin/src`: `lib/cost-model.ts` and `lib/business-model.ts` (the typed models, tested in `test/models.test.ts`), `lib/charts.ts` + `lib/specs.ts` (inline SVG charts drawn at build time and redrawn in the browser), `lib/opinions.ts` (the counting behind the opinion page), `lib/chart-tween.ts` (how a chart moves from one set of numbers to another when a filter changes: springs that re-target mid-flight, off under "reduce motion"), `styles/plan.css`, the components and the three pages. Local preview of the plan pages: `pnpm --filter @ufrjway/admin dev`.

**Why not GitHub Pages:** access control for Pages ("privately published sites") exists only for organizations on GitHub Enterprise Cloud; the repo is on a personal account, where a Pages site is public on the internet. Vercel's equivalent (Deployment Protection for other people) needs paid seats.

| Piece | Value |
|---|---|
| Source | `apps/admin` (Astro, static output in `apps/admin/dist`, one Pages Function in `apps/admin/functions`; `public/_headers` adds `noindex` and `no-store`, every page also carries `<meta name="robots" content="noindex, nofollow">`) |
| Host | Cloudflare Pages project `ufrjway-admin` → `https://ufrjway-admin.pages.dev` |
| Deploy | `.github/workflows/admin-site.yml` on push to `develop` touching `apps/admin/**`, the landing files it reuses, `docs/brand/*.svg` or `packages/shared/**`, or manual run: filtered install, typecheck, tests, `astro build`, then `wrangler pages deploy dist` from `apps/admin` (so `functions/` is compiled with it); always deployed as the production branch, so no public preview URLs are created. Skipped until the secrets exist |
| Secrets (GitHub Actions) | `CLOUDFLARE_API_TOKEN` (custom token: Account › Cloudflare Pages › Edit, plus the Access permissions below), `CLOUDFLARE_ACCOUNT_ID` |
| Secrets (Pages project) | `ACCESS_AUD` (written by the access workflow) and `OPINIONS_TOKEN` (written by `supabase/admin-site-token.sh`); see "The opinion page" |
| Login | Cloudflare Access, One-time PIN by e-mail (no IdP); Allow policy = e-mail list |
| Who | repo collaborators (`lkzppm`, `juliomenescal`, `edu-a-p-martins` on 2026-11-22) + Prof. Xexéo. Keep this list in step with the repo's collaborators |

## The opinion page (`/opinioes/`)

The two plan pages are static. The opinion page ships **empty** and reads the answers when it opens, so no answer is ever part of the build or of a cached file.

```
browser ──GET /api/opinions──▶ Pages Function ──POST rpc/admin_landing_opinions {p_token}──▶ Supabase (production)
          (Access cookie)       1. verifies the Access login again                            returns the answers,
                                2. sends OPINIONS_TOKEN                                       contacts included
```

- **`functions/api/opinions.ts`** (logic in `src/server/opinions-api.ts`, tested in `test/access.test.ts`) answers only a request whose `Cf-Access-Jwt-Assertion` header carries a valid Access token: RS256 signature against the team's keys (`https://ufrjway.cloudflareaccess.com/cdn-cgi/access/certs`), issuer = the team, audience = one of this site's two Access applications (`ACCESS_AUD`), not expired. This repeats what Access already did at the edge on purpose: if the Access application is ever removed or misconfigured (see the incident below), the data stays closed. With `ACCESS_AUD` or `OPINIONS_TOKEN` missing it answers `503 not_configured`, never data.
- **The database side** is the RPC `admin_landing_opinions(p_token)` (spec/13 §6, migration `20261124000002`). It answers only to the token stored in Vault as `admin_site_token`. Since 2026-11-25 (migration `20261125000001`) what it returns includes the e-mail and the WhatsApp number a person left to be told about the beta; before that it returned only a `has_contact` flag. The site therefore holds a credential that can read the opinion answers, contacts included, and nothing else; the project's secret key is never given to Cloudflare. That makes the two gates above the protection of personal data: treat `OPINIONS_TOKEN` as such (rotate it with `supabase/admin-site-token.sh` if it may have leaked) and keep the allowlist to the people who send the beta notice.
- **The page** (`src/pages/opinioes.astro`, `src/scripts/opinions.ts`) writes everything a visitor typed (comment, bairro, link tag, contact) as text, never as HTML, and the CSV exports defuse cells a spreadsheet would run as formulas. An e-mail becomes a `mailto:` link with everything but the address encoded; a number becomes a `wa.me` link only when it has the shape the form stores (`+55` and 10 or 11 digits).
- **Contacts on the page.** The section "Contatos" lists who asked to be told when the beta opens, under the page's filters, with copy buttons and a CSV of its own (`ufrjway-contatos-beta-<date>.csv`). The general CSV (`ufrjway-opinioes-<date>.csv`) has no contact column, only "Deixou contato": it is the one that ends up in a report. A downloaded contact file is a copy of personal data: use it for the beta notice and delete it afterwards; a removal request (`supabase/README.md`) covers the copies too. If the page is deployed before the migration, it says the database does not send contacts yet and shows the rest.

Setting it up, or rotating the token:

1. `supabase/deploy.sh production` so the RPC exists.
2. `supabase/admin-site-token.sh production`: generates a token, stores it in Vault and as the Pages secret `OPINIONS_TOKEN` (needs `supabase login` and `wrangler login`).
3. `ACCESS_AUD` is stored by the access workflow every time it runs.
4. Pages secrets reach the function on the next deployment: `gh workflow run admin-site.yml --ref develop`.

Local run with the function: copy `apps/admin/.dev.vars.example` to `.dev.vars`, fill it (`supabase/admin-site-token.sh local` prints a token for the local stack), then `pnpm --filter @ufrjway/admin pages:dev` and open `http://localhost:8788/opinioes/`. `ACCESS_DEV_BYPASS=1` skips the Access check and is honoured on a loopback host only; it must never be set in the Pages project. Plain `astro dev` has no `/api`, and the page says so.

## One-time setup (done 2026-11-22 for `ufrjway-plano`, repeated 2026-11-24 for `ufrjway-admin`)

1. Cloudflare account of the project owner; Zero Trust team **`ufrjway`** (`ufrjway.cloudflareaccess.com`, Free).
2. Pages project, Direct Upload, production branch `main`: `npx wrangler pages project create ufrjway-admin --production-branch=main --force`. Wrangler 4.166 delegates new Pages projects to Workers and fails at the monorepo root; `--force` keeps classic Pages and is needed only on create.
3. Secrets: `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN`. The token has *Account · Cloudflare Pages · Edit* (deploy, and the `ACCESS_AUD` secret) plus *Access: Organizations, Identity Providers, and Groups · Edit* and *Access: Apps and Policies · **Edit*** (the access workflow; with *Read* the writes fail with `auth.forbidden`).
4. Repo variable `ADMIN_SITE_ALLOWLIST`: comma-separated e-mails (kept out of git). Change it with `gh variable set ADMIN_SITE_ALLOWLIST --body "a@x,b@y"` and re-run *Admin site access*.
5. `.github/workflows/admin-site-access.yml` (idempotent) creates or updates the organization, the One-time PIN login method, and two self-hosted Access applications, `ufrjway-admin.pages.dev` (production) and `*.ufrjway-admin.pages.dev` (previews and per-deployment URLs), each with one Allow rule built from the allowlist and OTP as the only login method. It then stores the two applications' audience tags as the Pages secret `ACCESS_AUD`.
6. Dashboard, once: Workers & Pages › `ufrjway-admin` › Settings › General › **Preview access** enabled (it reuses the `*.` application). No public API was found for this toggle.
7. Enforcement started about 10 minutes after the applications were created. **Before publishing content, always check with a placeholder page** that both `https://ufrjway-admin.pages.dev/` and a preview URL answer `302` to `ufrjway.cloudflareaccess.com`: `curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" https://ufrjway-admin.pages.dev/`.

Incident, 2026-11-22: the first content deploy went out before Access was enforced, so the plan was publicly reachable for about one minute (`noindex`, URL not shared). It was replaced by a placeholder and that deployment was deleted; step 7 exists because of it, and so does the second check inside the opinion function.

## Rules

- The static pages are internal but carry **no personal data and no secrets**; figures carry their sources as in the spec.
- Data about people reaches the site only at run time, through a server function that verifies the Access login, and only through an RPC written for that page that returns the minimum it shows. The contacts of the opinion form (e-mail, WhatsApp) are part of that minimum since 2026-11-25, because the page is where the beta notice is prepared; they are never in the static build, in a cached response or in the general CSV. A new admin view follows the same pattern: its own RPC, its own narrow token or check, no secret key on Cloudflare.
- Everyone on the allowlist sees those contacts, the mentor included. The privacy policy says who reads them (`docs/privacy-policy.pt-BR.md`, "Formulário de opinião do site"); change the two together.
- A collaborator removed from the repo is removed from both Access policies the same day.
- The allowlist is a repo variable, and the access workflow's log shows it (GitHub prints a step's environment). That is fine while the repo is private, since only collaborators read variables and logs. Before the repo is made public: move the list to a secret and delete the *Admin site access* and *Plan site access* runs.
- Adding a custom domain later needs its own self-hosted Access application **before** the domain is attached (Cloudflare cannot add a custom domain that already has an Access policy), and its audience tag added to `ACCESS_AUD`.
