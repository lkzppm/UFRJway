> Spec › [13 — MVP API contract (database ⇄ mobile)](../13-mvp-api-contract.md) › §6.3 · decided 2026-12-02 by the owner; the product rule is spec 05 §6.5, the flows spec 04 §4.4

### 6.3 Seat confirmation and the contact gate

**The predicate.** One SQL function says whether a seat is confirmed. Every reveal calls it; nothing re-implements it.

`public.seat_confirmed(p_request_id uuid) → boolean` (stable, security definer, granted to `authenticated`). True when the request is `accepted` **and** one of these holds:
- `app_config.fee_enabled` is false or missing;
- the ride is free (`rides.contribution_set = 0`) and `app_config.fee_waive_free_rides` is not false;
- a `fee_charges` row of the request has status `paid` or `waived`.

Called by a client, it answers only for the passenger or the driver of that request and returns false for anyone else. That caller check lives in the public wrapper only: the rule itself is `private.seat_confirmed_core(p_request_id uuid) → boolean` (no caller check, not granted to API roles), which RLS helpers, triggers and RPCs call, because `notify_new_message` and `get_ride_contacts` ask about other people's requests. With the fee off (MVP) it equals `status = 'accepted'`, so today's behaviour does not change. It reads the flag live, so switching the fee on or off needs no data change, and seats confirmed before the switch stay confirmed only if the predicate still holds. Do not switch `fee_enabled` on before the fee flow (`create_fee_charge` and the PSP webhook, spec 07 §4) exists: with no charge row no seat is confirmed and no contact opens.

**What it gates.**

| Surface | Rule |
|---|---|
| `get_ride_contacts` | The driver gets rows only for passengers whose seat is confirmed. A passenger gets the driver row only when the own seat is confirmed. Everyone else: empty. Columns unchanged. |
| Ride chat | `is_ride_member(ride_id)` = the driver, or a passenger with a seat-confirmed request on the ride. It drives the `conversations` select, the `messages` select and insert, and the recipients of `notify_new_message`. |
| System message "{nome} entrou na carona." | Written when the seat becomes confirmed: inside `decide_request` when the predicate is already true at acceptance (fee off, free ride), otherwise by the fee webhook (not built; spec 11 Q11). |
| Public data | Unchanged: `profiles_public`, `vehicles_public` (model and colour), ride rows, ratings aggregate. This is all either side sees before confirmation. |
| `create_trip_share`, `sos` | Stay on `accepted`: a safety feature never waits for a payment. The share link shows the masked plate only. They use `is_ride_participant(ride_id)` (the driver or an accepted passenger); `is_ride_member` is the confirmed membership. |

The app reads the state with `seat_confirmed` (wrapper `rpc.seatConfirmed`) to show "Vaga confirmada" or "Aguardando a taxa" on an accepted request. With the fee off it may skip the call and treat `accepted` as confirmed.

**Free text shown before confirmation.** These fields are seen by the other side before any seat is confirmed, so they must not carry a contact. The RPCs reject them with `contact_in_text`.

| RPC | Fields checked |
|---|---|
| `request_seat` | `p_message` |
| `publish_ride`, `publish_template` | `notes`, `meeting_point_text` |
| `complete_onboarding` | `p_first_name`, `p_last_name` |
| `register_vehicle` | `p_model`, `p_color` |
| `driver_cancel_ride` | `p_reason` |

Not checked: the chat (confirmed members only), report descriptions (admins only), rating text (after the ride), the label and place label of a saved route (owner only). Rows written before 2026-12-02 are not rewritten.

Helpers: `public.contact_in_text(p_text text) → text` returns the kind of the first match or null; `public.assert_no_contact(p_text text)` raises `contact_in_text`. Both immutable and internal (service role only). Matching is case-insensitive, on the trimmed text.

Patterns, tried in this order so the reported kind is the most specific (Postgres ARE with the `~*` operator; the JS mirror uses the same expressions with the `i` flag, `\s` for `[:space:]`, and `(?![\p{L}\p{N}_])` for `\M`, so an accented letter after the ending does not count as a boundary):

```
pix_key  [0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}
         random Pix keys (EVP); the other key types (CPF, phone, e-mail) are caught below
email    [a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}
link     (https?://|www\.)
         or [a-z0-9-]+(\.[a-z0-9-]+)*\.(com|net|org|br|me|ly|io|app|gg|link|to|co|ee|bio|site)\M
         links, wa.me, t.me, bit.ly, linktr.ee, instagram.com
handle   (^|[^a-z0-9._%+-])@[a-z0-9_.]{3,}                    @user of Instagram, Telegram, X
phone    \d([[:space:]().+-]*\d){7,}
         8 or more digits with only spaces, dots, dashes, parentheses or a plus between them:
         phones with or without DDD and +55, CPF, CNPJ, a Pix copia-e-cola; also a CEP (accepted
         false positive). Dates written with "/" and times with ":" pass.
```

The SQL writes `\d` as `[0-9]` (JS `\d` is ASCII only) and relies on `\M` treating accented letters as word characters, which holds under the `en_US.UTF-8` locale of the hosted projects (checked on staging with the vector "R.Brás de Pina"). The JS mirror is `findContactInText(text)` in `packages/shared/src/contactFilter.ts`; its vectors in `packages/shared/test/contactFilter.test.ts` are copied into `supabase/tests/contact_filter.sql`, as for the calculator (§8). The app checks before sending, shows `errors.contact_in_text` and sends the PostHog event `contact_text_rejected` with `{field, kind}`, never the text (input for Q22).

**Limits, said plainly.** The filter does not catch a number written in words, split across fields or sent in a photo, and it cannot stop two people who already rode together from exchanging numbers in the car. The answer to that is convenience, not policing: saved routes and automatic requests (§6.4–6.5), one-tap repeat (spec 04 §4.9) and a reliability record that only exists inside the app.
