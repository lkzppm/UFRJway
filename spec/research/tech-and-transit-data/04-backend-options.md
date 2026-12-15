> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §4. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Backend".

## 4. Backend options

### 4.1 Supabase (recommended)
- **Free plan (verified on supabase.com/pricing)**: 500 MB Postgres (shared CPU / 500 MB RAM), 1 GB storage, 5 GB egress + 5 GB cached egress, **50,000 MAU**, **Realtime 200 concurrent connections / 2M messages**, 500k Edge Function invocations, 2 active projects, **projects pause after 1 week of inactivity**, no backups. **Pro $25/month**: 8 GB disk, 100 GB storage, 250 GB egress, 100k MAU (+$0.00325/MAU), Realtime 500 connections (+$10/1k) / 5M messages (+$2.50/M), 2M edge invocations, $10 compute credit, daily backups, never paused.
- **Auth**: email OTP and magic link share `signInWithOtp()`; for React Native prefer the **6-digit OTP code** (`verifyOtp({type:'email'})`) over magic links, which require deep-link/universal-link setup. Rate limits: built-in SMTP **2 emails/hour** (dev only); custom SMTP starts at 30/hour and is configurable; OTP project-wide default 30/hour (configurable), 60 s per-user cooldown. Use Resend (free 3,000/month, **100/day cap**) or Amazon SES (~$0.10/1k) for production OTP mail.
- **Domain allowlist**: the **Before User Created auth hook** (Postgres function or HTTP endpoint) runs before the user row is inserted and can reject with `{ "error": { "message": ..., "http_code": 403 } }`. Supabase's docs ship a ready-made `signup_email_domains` table + `hook_restrict_signup_by_email_domain(event jsonb)` function; grant execute to `supabase_auth_admin` only. It covers email/password, magic link/OTP and OAuth signups. Available on all plans (docs don't gate it — **unverified for Free**; alternatively a `BEFORE INSERT` trigger on `auth.users` also works). Allowlist to seed: `ufrj.br`, `bolsista.ufrj.br`, plus unit subdomains (`poli.ufrj.br`, `coppe.ufrj.br`, `dcc.ufrj.br`, `im.ufrj.br`, `macae.ufrj.br`, `iq.ufrj.br`, `ccs.ufrj.br`, `fnd.ufrj.br`, `ufrj.br`-suffixed generally) — matching `*.ufrj.br` with a suffix check is simpler and safer than enumerating.
  ```sql
  -- minimal variant: allow any address ending in @ufrj.br or @<unit>.ufrj.br
  create or replace function public.hook_ufrj_only(event jsonb) returns jsonb language plpgsql as $$
  declare d text := lower(split_part(event->'user'->>'email','@',2));
  begin
    if d = 'ufrj.br' or d like '%.ufrj.br' then return '{}'::jsonb; end if;
    return jsonb_build_object('error', jsonb_build_object('message','Use seu e-mail institucional da UFRJ','http_code',403));
  end $$;
  ```
- **Important UFRJ fact**: an `@ufrj.br` address is created by the person on `intranet.ufrj.br` (CPF login), takes up to 1 h, is **receive-only (forwards to a personal mailbox; cannot send)**, one per person; scholarship holders get `@bolsista.ufrj.br` (TIC/UFRJ FAQ 44 and 141). So OTP-by-email works, but onboarding must tell students to create the alias first, and "reply-to" flows will not work. Whether every enrolled student is entitled to the alias (vs. staff/bolsistas) is **unverified** — confirm with TIC/UFRJ. Caronaê instead authenticated against **SIGA** (student registry) via a PHP adaptor (`caronae-ufrj-authentication`, GPL-3.0), which is the gold standard if UFRJ grants API access.
- **PostGIS**: enable the `postgis` extension into the `extensions` schema (not `public`, or its tables become visible through PostgREST). `geography(Point,4326)` columns + GIST index + `ST_DWithin` in RPC functions; RLS applies to RPCs run as `security invoker`.
- **Realtime**: Broadcast (pub/sub, not persisted) and Presence are recommended over Postgres Changes at scale; "Broadcast from Database" triggers (`realtime.broadcast_changes`) emit RLS-checked messages from an `insert` on `messages`. Use private channels.

### 4.2 Firebase
- Spark (free): Auth 50k MAU (email/social), Firestore 1 GiB, 50k reads / 20k writes / 20k deletes per day, 10 GiB egress; FCM free; Hosting 10 GB. **Cloud Functions require Blaze** (pay-as-you-go; 2M invocations free). Domain restriction needs **blocking functions (`beforeCreate`)**, which require **Identity Platform upgrade + Blaze**; otherwise you can only enforce it client-side/with security rules on a `users` doc. No PostGIS — geoqueries via geohash libraries; no SQL for matching. Verdict: fine, but weaker fit for spatial matching and relational ride data.

### 4.3 Next.js on Vercel + Neon + Drizzle/Prisma
- Vercel Hobby is **non-commercial only** (100 GB transfer, 1M function invocations, 4 h active CPU); Pro $20/seat. A free student app arguably fits Hobby, but a Pro seat is safer if any money changes hands.
- Neon Free: 100 projects, 0.5 GB/project, 100 CU-hours/project/month, 10 branches, auto-suspend after 5 min (cold starts), **PostGIS supported** (`create extension postgis`). Launch plan pay-as-you-go ($0.106/CU-hour, $0.35/GB-month).
- ORM: **Drizzle has native PostGIS `geometry(Point)` support**; **Prisma requires `Unsupported("geometry(Point,4326)")` and raw SQL** (open issue #25768). Auth would be Better Auth/Clerk/Auth.js, domain check in the sign-up callback. Verdict: more assembly than Supabase, no built-in realtime/push; choose only if you want a single Next.js codebase for admin + API.

### 4.4 Convex
- Free/Starter: 1M function calls, 0.5 GB DB, 1 GB bandwidth, 1 GB files; Professional $25/dev/month (25M calls, 50 GB). Excellent realtime/reactivity, TypeScript end-to-end, but **no PostGIS** (geospatial via community `@convex-dev/geospatial` component, H3-cell based) and domain restriction done in your `createOrUpdateUser` auth callback. Verdict: good DX, weaker for route-geometry matching.

### 4.5 PocketBase
- Single Go binary, SQLite, realtime subscriptions, auth with hooks (JS/Go) where you can reject non-UFRJ emails; v0.39.x (Jul 2026), still pre-1.0 (no backward-compat guarantee). Needs a VPS (~$5–6/month) and has no spatial indexing (you'd do bounding-box prefilter + haversine in code). Verdict: cheapest and simplest self-host; acceptable for a pilot, limiting later.

### 4.6 Push notification services
- **Expo Push Service**: free, unlimited volume, 600/s/project, one API for both platforms; FCM v1 + APNs credentials stored in EAS. Best fit with Expo; send from Supabase Edge Functions/DB webhooks.
- **FCM/APNs direct**: free, FCM v1 quota 600k messages/min/project; more code (two providers, token lifecycles).
- **OneSignal**: **free plan capped at 1,000 mobile MAU from 1 Sep 2026 (new accounts) / 1 Oct 2026 (existing)**; Growth $19 + $0.012/MAU (≈$139 at 10k MAU). Not worth it here.

---
