> Spec › [06 — Architecture and Stack](../06-architecture-and-stack.md) › §3

## 3. Repository layout (monorepo)

```
UFRJway/
  CLAUDE.md
  spec/                     # this directory — source of truth for product decisions
  apps/
    mobile/                 # Expo app (expo-router)
    landing/                # Astro static landing page, https://ufrjway.pages.dev (Cloudflare Pages since 2026-11-22)
    admin/                  # Astro private admin site (business plan, costs, opinion results), Cloudflare Pages behind Access (2026-11-22; was apps/plan until 2026-11-24)
    video/                  # Remotion promo video, passageiro/motorista 9:16 variants (2026-11-13)
  packages/
    shared/                 # zod schemas, types generated from Supabase, i18n strings, contribution calculator
  supabase/
    migrations/             # SQL migrations (PostGIS in `extensions` schema)
    functions/              # Edge Functions (Deno/TS)
    seed/                   # hubs.json, zones.json, bairros.json, transit seeds
  docs/                     # ops runbook, privacy policy, terms (pt-BR)
```
