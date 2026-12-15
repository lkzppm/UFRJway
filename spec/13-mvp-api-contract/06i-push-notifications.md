> Spec › [13 — MVP API contract (database ⇄ mobile)](../13-mvp-api-contract.md) › §6.8 · catalogue written 2026-12-02

### 6.8 Push notifications queued by the database

Every push is a row in `notifications_outbox` (`title`, `body`, `data jsonb`) queued by `enqueue_notification` and delivered by the `send_push` Edge Function. `data.type` says what happened; the app routes a tap with it (`PushData` in `packages/shared/src/models.ts`). The pt-BR texts of the new kinds are the `push` block of `packages/shared/src/i18n/pt-BR.ts`; the SQL writes the same text with the placeholders filled. Dates are Rio time: `{data}` is `DD/MM`, `{hora}` is `HH24:MI`. `{rota}` is the route's `label`, or its bairro name, or its zone name. `{nome}` is `display_name` (first name and initial).

**Before 2026-12-02** (unchanged):

| `data.type` | To | Other keys |
|---|---|---|
| `request_seat` | driver | `ride_id`, `request_id`; new optional `auto: true` (automatic request) or `from_waitlist: true` (offered seat) |
| `request_accepted` | passenger | `ride_id`, `request_id`; new optional `auto: true` |
| `request_declined` | passenger | `ride_id`, `request_id`, optional `reason` (`ride_started`, `ride_completed`) |
| `request_cancelled` | driver | `ride_id`, `request_id` |
| `ride_cancelled`, `ride_completed` | passengers | `ride_id` |
| `marked_paid` | driver | `request_id` |
| `message` | conversation members (seat-confirmed, §6.3) | `ride_id`, `conversation_id` |
| `driver_reviewed` | driver | `approved` |

**New:**

| `data.type` | To | Title / body | Other keys | Tap opens |
|---|---|---|---|---|
| `route_match` | route owner | one ride: "Carona nova: {rota}" / "{nome} sai dia {data} às {hora}. Toque pra pedir vaga." Several: "{n} caronas novas: {rota}" / "A primeira sai dia {data} às {hora}. Toque pra ver." | `route_id`, `ride_id` (the first), `count` | the ride when `count = 1`, else the route's matches on the home |
| `route_auto_requested` | route owner | "Pedimos uma vaga pra você" / "{rota}: carona de {nome} dia {data} às {hora}. Enquanto o motorista não aceitar, cancelar não conta nada." | `route_id`, `ride_id`, `request_id` | the ride |
| `route_expiring` | route owner | "Seu trajeto vai expirar" / "{rota} expira dia {data}. Toque pra renovar por mais {dias} dias." | `route_id`, `expires_at` | the route, with "Renovar" |
| `route_auto_paused` | route owner | "Pedido automático desligado" / "{rota}: {n} pedidos automáticos foram cancelados, então paramos de pedir por você. Dá pra ligar de novo no trajeto." | `route_id` | the route |
| `waitlist_moved` | passenger | "A carona lotou" / "Seu pedido entrou na lista de espera, na posição {posicao}. A gente avisa se abrir vaga." | `ride_id`, `request_id`, `position` | the ride |
| `waitlist_offered` | passenger | "Abriu uma vaga!" / "Seu pedido na carona de {nome} dia {data} às {hora} saiu da lista de espera e foi pro motorista. Falta o aceite." | `ride_id`, `request_id` | the ride |
| `driver_no_show_reported` (2026-12-03) | driver | "Falta informada" / "{nome} informou que você não apareceu na carona. Se não foi isso, conteste em até 24 h." | `ride_id`, `request_id` | the ride |
| `presence_check` (2026-12-06) | accepted passenger who has not confirmed; the driver | passenger: "Confirma que você vai?" / "A carona de {nome} sai às {hora}. Confirme até 15 min antes, senão a vaga é liberada."; driver: "Sua carona sai em breve" / "Carona das {hora}. Toque em \"Saindo\" quando estiver a caminho do ponto de encontro." Queued once by `ride_day_presence` at T−60 | `ride_id`; `request_id` for the passenger | the ride |
| `seat_released` (2026-12-06) | released passenger; the driver | "Vaga liberada" / passenger: "Você não confirmou presença na carona de {nome} das {hora}, então a vaga foi liberada."; driver: "{nome} não confirmou presença e a vaga foi liberada." | `ride_id`, `request_id` | the ride |
| `seat_cancelled` (2026-12-06) | passenger | "Vaga cancelada" / "Sua vaga na carona de {nome} dia {data} às {hora} foi cancelada. Procure outra carona." Sent by `block_user` when the driver blocks an accepted passenger of a ride that has not started; it does not say why | `ride_id`, `request_id` | the ride |
| `driver_no_show_contested` (2026-12-03) | passenger | "Falta contestada" / "{nome} contestou a falta que você informou. A equipe analisa em até 48 h." | `ride_id`, `request_id` | the ride |

The driver's `request_seat` push keeps its title; its body becomes "{nome} pediu uma vaga na sua carona (pedido automático de um trajeto salvo)." when `auto`, and "{nome} estava na lista de espera e pediu a vaga que abriu." when `from_waitlist`.

Rules: no push to the person who acted, except `route_auto_paused`, which goes to the passenger whose cancellation reached the limit (it is the only way they learn the switch went off); `route_match` and `route_expiring` are never queued during `quiet_hours` (the matching and the expiry job do not run then; the expiry warning also goes to paused routes, since pausing does not stop the clock); the push preference `expo_push_enabled` is honoured by `enqueue_notification` as today. `message` (2026-12-06, QA M7): at most one push per recipient and conversation per 60 seconds; a message inside that minute queues no push, so a burst (or one insert of many rows) wakes each member once and the chat shows the rest. No `message` push goes to a member who blocked the sender or was blocked by them (2026-12-06, QA A4: a ride in progress keeps both on it, and two passengers can block each other); they do not read those messages either (§6.2). Tapping a push opens the chat for `message`, the driver's documents for `driver_reviewed` (its bodies say "Veja os detalhes no app" / "Envie de novo no app"; decided 2026-12-06), the home with the saved-route rail for `route_match` with `count > 1`, the ride for any other kind that carries `ride_id` (`presence_check` lands on the ride's "Confirmar presença" button, also offered in Minhas caronas), and the saved routes for route kinds without a ride. A kind the app build does not know yet is routed by the same keys. `marked_paid` carries no `ride_id` and opens nothing.

**Delivery and device tokens** (decided 2026-12-06, QA A3 and L14):
- **Tokens.** `push_tokens.expo_token` is unique: a token belongs to the account that registered it last on that device (`register_push_token`). The app releases it with `unregister_push_token` on sign-out and when the switch is turned off, keeps the last token it registered on the device, and registers again at every start while `profiles.expo_push_enabled` is on and the OS permission is granted, without prompting (a new phone or a reinstall needs the user to turn the switch on, which prompts). The switch in Perfil shows on only when the account setting is on **and** the OS permission is granted; turning it on with the permission denied offers the phone's settings.
- **Retry.** `send_push` retries Expo network errors, 429 and 5xx three times with backoff (0.5, 1, 2 s). A row still unsent is retried by the sweep: `pg_cron` `ufrjway_push_sweep` every 10 minutes calls `send_push` with `{"type": "SWEEP"}`, which resends rows with `sent_at` null created between 24 h and 2 minutes ago and `attempts < 5` (`notifications_outbox.attempts`, `last_error`).
- **Receipts.** The ticket id of every accepted message goes to `push_receipts` (service role only). The sweep reads receipts of tickets older than 15 minutes; `DeviceNotRegistered` (in a ticket or a receipt) deletes the token. Unread receipts are dropped after 2 days.
- **Android.** Expo delivers to Android through FCM, which needs a Firebase project: put its `google-services.json` in `apps/mobile` and set `android.googleServicesFile` in `app.json`, and upload the FCM V1 service-account key to EAS (`eas credentials`, Android, Push Notifications). Without it `getExpoPushTokenAsync` fails on Android and the app shows the switch off. Not done yet: it needs the project's Firebase account (owner action).
