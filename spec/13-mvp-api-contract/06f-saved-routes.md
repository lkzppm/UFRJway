> Spec › [13 — MVP API contract (database ⇄ mobile)](../13-mvp-api-contract.md) › §6.4 · decided 2026-12-02 by the owner; flows in spec 04 §4.8, matching in spec 08 §4

### 6.4 Saved routes (`standing_requests`)

A **saved route** ("trajeto salvo") is a `standing_requests` row. The table keeps its name; there is no second concept. A route stores where and when the passenger usually goes and what the app may do for them: tell them when a ride that fits is published (`notify`, roadmap B1 "Avise-me") and ask for the seat on their behalf (`auto_request`; the driver still accepts or declines). The rows written by `post_standing_request` before 2026-12-02 are routes with `notify = true` and `auto_request = false`.

**Columns added** (spec 07 §2): `label`, `icon` (2026-12-03), `place_label`, `place_point` (with generated `place_lat`, `place_lng`), `notify`, `auto_request`, `max_contribution`, `paused`, `auto_cancel_count`, `expiry_warned_at`.

**States.** *Ativo*: `active and not paused and expires_at > now()`. *Pausado*: `active and paused`. *Expirado*: `active = false`. Only active routes notify, request, count as demand (§6.7) or appear in `my_route_matches`. All three states are listed to the owner.

**Expiry and renewal** (a route must not vanish silently):
- `expires_at = now() + route_ttl_days` (60) on creation, and again on every save, on `renew_route` and whenever a request is created from the route (automatic, or manual with `request_seat(…, p_route_id)`). Pausing does not stop the clock.
- `route_expiry_warning_days` (7) before `expires_at`, one push `route_expiring` (sets `expiry_warned_at`; a renewal clears it).
- At `expires_at` the row becomes `active = false` and stays in the owner's list as *Expirado* with a "Renovar" action. 90 days after `expires_at` an expired row is deleted (retention, spec 07 §5).
- All of this runs in `expire_standing_requests()`, rescheduled to 12:00 UTC (09:00 in Rio) so the warning does not arrive at night.

**Limits.** At most `routes_max_per_user` (10) rows with `active = true` per user (`route_limit`), of which at most `routes_auto_max_per_user` (3) with `auto_request` (`auto_route_limit`). A route with `auto_request` has a window of at most 120 minutes (`time_to − time_from`; `invalid_payload` otherwise), so one route cannot ask for every ride of the day.

| RPC | Signature | Behaviour |
|---|---|---|
| `save_route` | `(p jsonb) → uuid` | Creates a route, or updates the caller's route `p.id` (`not_member` when it is not the caller's). Payload below. Validates as `post_standing_request` plus the limits above (an edit of an active route counts only what it adds: a new automatic route, or a reactivated expired one); rounds the pin to 3 decimal places (about 110 m) before storing it; sets `active = true`, renews `expires_at`, clears `expiry_warned_at`; resets `auto_cancel_count` to 0 when `auto_request` goes from false to true. Returns the route id. |
| `set_route_paused` | `(p_route_id uuid, p_paused boolean) → void` | Owner only (`not_member`); needs a session, not an active account, so a suspended user can still stop a route. Pausing stops pushes, automatic requests and the demand count; it keeps the row and the requests already made. |
| `renew_route` | `(p_route_id uuid) → timestamptz` | Owner only. Sets `active = true`, `expires_at = now() + route_ttl_days`, clears `expiry_warned_at`; checks `route_limit` and `auto_route_limit` when the row was expired. Returns the new `expires_at`. The `route_expiring` push opens this. |
| `delete_route` | `(p_route_id uuid) → void` | Owner only; needs a session, not an active account. Deletes the row (it holds location data). `ride_requests.standing_request_id` becomes null; `route_matches` rows go with it. |
| `my_route_matches` | `(p_per_route int default 3) → setof route_match_row` | Security definer (the fit rule reads other people's gender and blocks), reading only the caller's routes. For each of the caller's active routes, the next `p_per_route` (1–5) rides that fit (`route_fits_ride`, §6.5), departing between `now() + 15 min` and `now() + 7 days`, `status = 'open'` with `seats_left > 0`, ordered by route `created_at`, then `depart_at`. `my_request_status` is filled, so the home card can show "Aguardando" instead of "Pedir vaga". `score` is the `search_rides` score with `wanted` = the middle of the route's window on that day. Computed live, so it also shows rides published before the route was saved. |
| `post_standing_request` | `(p jsonb) → uuid` (unchanged) | Kept for the current screen. Same as `save_route` with `notify = true`, `auto_request = false` and no label or pin; same limits; expiry now `route_ttl_days` instead of 30 days. |

`save_route` payload (zod `SaveRoutePayload` in `packages/shared/src/models.ts`):

```
{ id?: uuid,                         // present = update
  label?: string ≤ 40,               // "Casa → Fundão"; null = the app shows the bairro or zone name
  icon?: string | null,              // a key of ROUTE_ICONS (packages/shared): home, campus, work, lab, gym, people, heart, star;
                                     // null or absent = automatic; an edit without it clears it. See "Icon" below
  direction, hub_id, zone_id, bairro_id?: uuid | null,
  place_label?: string ≤ 120,        // the address as the search showed it
  place_lat?, place_lng?,            // both or neither; stored rounded to 3 decimals
  weekdays: int[] (1 = Mon … 7 = Sun), time_from: 'HH:MM', time_to: 'HH:MM' (> time_from, same day),
  women_only_pref: boolean,
  notify?: boolean = true, auto_request?: boolean = false,
  max_contribution?: number | null   // 0–999.99 BRL; null = no ceiling beyond the legal cap
}
```

**Icon** (2026-12-03). `icon` is a key, never an icon-library name. The set of keys and their drawings belong to the app (`ROUTE_ICONS` in `packages/shared/src/models.ts`, glyphs in `apps/mobile/src/features/routes/icons.ts`); the database only checks the shape (`^[a-z][a-z0-9_]{0,23}$`, `invalid_payload` otherwise), so a new icon needs no migration. A null icon, or a key the running build does not know, shows the direction icon (campus for `to_campus`, home for `from_campus`). The list is append-only. Owner only, like the label; it is not part of the push text.

`route_match_row`: `route_id uuid` followed by every column of `search_ride_row` (§6.1), in the same order.

**Direct access.** `select` on the caller's own `standing_requests` rows, every state (query `mySavedRoutes`). No insert, update or delete from the client. Drivers no longer read other people's rows: the demand board is the aggregate of §6.7 (the rows now hold an address pin and a label).

**Entry points in the app** (spec 04 §4.8): the saved-route form; the "Salvar este trajeto" button on Buscar's hero; "Avise-me" on an empty search; "Avise-me" on a full ride; "Salvar este trajeto" after a request; "Pedir de novo" on a past request. Each one prefills the form from what the screen already has (the search state or the ride) and opens it; nothing is saved without the form.
