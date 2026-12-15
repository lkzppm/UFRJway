# Showcase — demo accounts and how to record a video

Everything here runs against the **local** Supabase stack. No hosted project is involved and no real
person's data is used: the five accounts below are fictional and live only in your Docker volume.

## 1. Load the dataset

```bash
pnpm db:start                  # if the stack is not already up
supabase/seed/showcase.sh      # idempotent — run it again before each take
```

The script creates the accounts through the Auth admin API, then publishes the rides through the app's
own RPCs, so the stored cost breakdowns and counters are exactly what the app would have written.

### The cast

| E-mail | Name | Role in the demo |
|---|---|---|
| `demo.marina@ufrj.br` | Marina Alves, CCS | **Sign in as her.** Empty account, so the passenger flow happens live on camera. |
| `demo.ana@poli.ufrj.br` | Ana Beatriz Moreira, CT | Verified driver, Fiat Argo prata, 4,9 (18). Owns three of the four open rides. |
| `demo.rafael@poli.ufrj.br` | Rafael Nunes, CT | Verified driver, Honda Fit cinza, 4,7 (11). Has a request waiting, so you can accept one on camera. |
| `demo.pedro@ufrj.br` | Pedro Henrique Lima, CCMN | Already accepted on Ana's ride, with a short chat you can open. |
| `demo.julia@ufrj.br` | Júlia Carvalho, CLA | The passenger waiting on Rafael's ride. |

### The rides

| When | Route | Driver | Seats | Contribution |
|---|---|---|---|---|
| Later today | Tijuca (Praça Saens Peña) → CT Bloco A | Ana | 2 of 3 | R$ 3,00 |
| Later today | CCMN → Tijuca | Ana | 3 of 3 | R$ 3,00 |
| Tomorrow 06:50 | Barra da Tijuca → CCMN | Rafael | 4 of 4 | R$ 8,00 |
| Tomorrow 07:40 | Botafogo → CCS, **só mulheres** | Ana | 2 of 2 | R$ 4,00 |

Two rides leave later today on purpose, so the default "Hoje" chip already shows a result and you do
not have to explain a date picker in the first ten seconds. The contributions look small because they
are capped by the cost-sharing formula in `spec/05-legal-safety-privacy.md` §3 — that cap is a feature
worth pointing at, not a rounding error.

## 2. Signing in

There is no password. Every sign-in sends a six-digit code, and locally that code never leaves your
machine: it lands in Mailpit at <http://127.0.0.1:54324>. Open the newest message, copy the code, type
it in. Switching accounts mid-demo means signing out from Perfil and signing in again, so plan the
takes around it or record the driver side separately.

## 3. Prepare the simulator

```bash
# a clean, believable status bar
xcrun simctl status_bar booted override \
  --time 9:41 --batteryLevel 100 --batteryState charged --cellularBars 4 --wifiBars 3

# undo it afterwards
xcrun simctl status_bar booted clear
```

Then, in the app: open the Expo dev menu (Cmd+D, or the floating gear), scroll to the developer tools
block and turn **Tools button** off. That removes the grey floating gear that otherwise sits over the
top-left corner of every screen. The setting sticks across reloads.

For a fully clean recording — no dev launcher at all — build the release variant instead:

```bash
cd apps/mobile && npx expo run:ios --configuration Release
```

It embeds the JavaScript bundle, so Metro does not need to be running, and the dev menu and its button
are compiled out. It still talks to your local Supabase.

## 4. Record

```bash
xcrun simctl io booted recordVideo --codec=h264 --mask=black ~/Desktop/ufrjway.mp4
# Ctrl+C to stop
```

`--mask=black` fills the rounded corners and the Dynamic Island cutout with black instead of leaving
them transparent, which matters if you drop the file straight into a slide deck. QuickTime's
*File → New Movie Recording* pointed at the simulator window works too and is easier to trim, but the
`simctl` capture is sharper because it grabs the framebuffer rather than the screen.

Record in one take per flow rather than one long take. Cuts between flows are easy; a fumbled tap
forty seconds into a three-minute take is not.

## 5. Shot list

Roughly two and a half minutes, in the order the product actually makes sense.

**Sign-in (20 s)** — Start signed out. Tap *Entrar com e-mail da UFRJ*, type `demo.marina@ufrj.br`,
tap *Receber código*. Cut to the code arriving, paste it. Land on Buscar. The point being made here is
the institutional gate: only a UFRJ address gets in, and it is enforced in the database, not in the app.

**Find a ride (35 s)** — On Buscar, tap *De onde?*, type "Tijuca", pick the result, drag the map a
little and tap *Confirmar ponto*. One result appears: Ana Beatriz M., verified, 4,9. Flip *Ida* to
*Volta* and back so the two rows swap. Show the *Só mulheres* chip without necessarily tapping it.

**Ask for a seat (30 s)** — Open the ride. Walk down the card: the route, the meeting point, the
driver's rating, and the contribution with its breakdown — tap *Comprovante de rateio* and let the
cost sheet sit on screen for a beat. That sheet is the answer to "is this a taxi?", so do not rush it.
Then tap *Pedir vaga* and show the status turning to *Aguardando*.

**The driver's side (35 s)** — Sign out, sign in as `demo.rafael@poli.ufrj.br`. Go to *Minhas caronas*,
switch to *Motorista*. Júlia's request is waiting. Accept it, and show that the contact details and the
Pix key only appear after both sides agreed.

**Safety (20 s)** — From a ride, show the *Compartilhar viagem* link and the *SOS* button, then open
Perfil → *Segurança e emergência* for the directory. Say out loud that location is foreground-only and that
the app never tracks anyone in the background.

**Publish (20 s)** — Still as Rafael, open *Oferecer*. Step through Trajeto with the campus picker and
the address search, then stop at the contribution step and point at the cap. You do not need to
complete the publish on camera.

## 6. Between takes

```bash
supabase/seed/showcase.sh      # rebuilds the rides and requests, keeps the accounts
```

If you accepted Júlia's request or asked for a seat as Marina, re-running the script puts both back to
where they started. To wipe everything and start from the migrations instead:

```bash
pnpm db:reset && supabase/seed/showcase.sh
```

## 7. What not to show

- Do not film the Mailpit window with anything other than the demo addresses in it.
- The UFRJ Minerva in `docs/brand/reference/` is reference only. It must not appear in anything
  published outside the team without written authorization from the Rectory (`docs/brand/README.md`).
- Hub and campus pins are OpenStreetMap-derived and still carry `location_verified = false`. If the
  video is shown to the university, say that they are pending on-site confirmation.
