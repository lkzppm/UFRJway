# UFRJway design system (v1, 2026-09-05)

Direction for the visual redesign of the mobile app. Tokens live in `packages/shared/src/theme.ts`; components in `apps/mobile/src/components`. Every screen must be built from these primitives; no ad-hoc colours, sizes or shadows in screens.

## 1. References and what we take from each

| System | What we borrow | Source |
|---|---|---|
| Uber Base | "Go big" type, one primary action per screen, 4 px grid, line-height = size × 1.45 rounded to 4, a single saturated accent, monospaced numbers for amounts | base.uber.com |
| Airbnb DLS | Flat borderless cards (12–16 px radius), pill search shell, soft shadow only on floating overlays, photography/avatar-first cards, 14/16/22 type roles | airbnb.design |
| BlaBlaCar | The ride card: time column on the left, vertical route line with two dots (origin → destination), driver avatar with rating and verified badge, price big on the right | blablacar.com.br |
| Apple HIG (iOS 26) | Large title that collapses on scroll, floating pill tab bar inset 21 pt, 44 pt tap targets, grouped lists for settings, sheets with grabber, SF-native feel; Liquid Glass only on the functional layer (tab bar, floating buttons), never on content | developer.apple.com/design |
| Material 3 Expressive | Shape as a personality tool (large 24–28 px radii on hero surfaces), tonal surfaces instead of borders, physics-based motion (spring), expressive weight contrast in headlines | m3.material.io |

## 2. Brand and colour

Primary is the UFRJ blue; the redesign adds a brighter interactive blue so navy stays for identity and text, and uses yellow as the single "way" accent.

| Token | Value | Use |
|---|---|---|
| `brand` | `#003366` | wordmark, hero header, primary button, large titles |
| `brandDeep` | `#00224A` | pressed primary, hero gradient end |
| `action` | `#1F5FBF` | links, selected states, focus ring, active tab |
| `actionSoft` | `#E8F0FB` | selected chip background, info banners |
| `accent` | `#F2B705` | route line, highlight stripe, price badge on dark, "way" |
| `accentSoft` | `#FFF4CC` | pending/attention chips |
| `accentDeep` | `#B58200` | accent-toned icons and text on light surfaces (raw `accent` fails 3:1) |
| `canvas` | `#F5F7FB` | screen background |
| `surface` | `#FFFFFF` | cards, sheets, inputs |
| `surfaceAlt` | `#EEF2F8` | secondary buttons, list separators, skeletons |
| `ink` | `#0F1B2D` | primary text |
| `inkMuted` | `#5A6B84` | secondary text, labels |
| `inkFaint` | `#9AA7BA` | placeholders, disabled |
| `line` | `#E3E8F0` | hairlines (1 px) only where tonal separation is not enough |
| `success` `#1E8E5A` · `warning` `#D97706` · `danger` `#C0392B` · `women` `#8E3B8E` | semantic | status and badge flags, SOS, women-only |

Rules: one primary button per screen; blue on white for CTAs on light screens, yellow only as a highlight, never as button fill except on the dark hero; text contrast ≥ 4.5:1.

### 2.1 Light and dark

The app has two schemes, chosen in Perfil → Aparência: **Automático** (follows the phone), **Claro**,
**Escuro**. Both palettes live in `packages/shared/src/theme.ts` (`palettes.light`, `palettes.dark`).

- **Brand surfaces stay UFRJ blue in both** (`brand`: hero, welcome, launch curtain), with the same white
  and yellow on top. What changes is everything on the canvas: `canvas` `#0B1220`, `surface` `#151E2E`,
  `surfaceAlt` `#1F2A3D`, `ink` `#EEF3FA`, lighter semantic colours on dark soft backgrounds.
- **Two tokens exist because navy cannot do both jobs on a dark canvas.** `brandInk` is the brand colour as
  text, icons and outlines (navy in light, `#D6E4FA` in dark); `Text color="brand"` and `Icon tone="brand"`
  resolve to it. `primary` is the fill of anything that carries a white label: primary button, selected
  weekday chip, own chat bubble, call button (navy in light, `#2F6FD6` in dark). Never put `brand` or
  `action` under a label.
- **How it is applied.** The scheme is a React context (`apps/mobile/src/lib/theme.tsx`): `ThemeProvider`
  wraps the app, components read the palette with `useColors()` and build their styles with `makeStyles`,
  which keeps one style sheet per scheme. Nothing at module scope reads a colour. A change in Perfil, or of
  the phone's setting under Automático, re-renders in the other palette at once, with no restart. An explicit
  choice also overrides the native side (keyboard, alerts, pickers), from the first frame (`index.js` loads
  the theme module ahead of the router). The choice is stored on the device only, never on the server.
- **Why not dynamic colours.** iOS dynamic colours were tried and rejected: fills and text repaint at once,
  but React Native resolves border colours when the prop is set, and recycled views that are not in a window
  yet resolve them against the phone's appearance, so outlines and hairlines went stale whenever the app and
  the phone disagreed. Do not use `DynamicColorIOS` / `PlatformColor`.
- **Raised parts.** `raised` is the thumb of a segmented control: white in light, lighter than its track in
  dark, so the selected segment always reads as the one on top.
- **Map.** OpenFreeMap `positron` in light, `dark` in dark.

## 3. Typography

Family **Plus Jakarta Sans** (variable, `@expo-google-fonts/plus-jakarta-sans`: 400, 500, 600, 700, 800) with the system font as fallback; tabular numerals for money and times.

| Role | Size / line / weight | Where |
|---|---|---|
| `display` | 34 / 40 / 800, tracking −0.5 | hero greeting, empty-state headline |
| `title` | 26 / 32 / 700, tracking −0.3 | screen large titles |
| `heading` | 20 / 28 / 700 | section titles, card titles |
| `subheading` | 17 / 24 / 600 | list row titles, button labels |
| `body` | 16 / 24 / 400 | paragraphs, inputs |
| `bodyStrong` | 16 / 24 / 600 | |
| `caption` | 13 / 18 / 500 | helper text, meta |
| `label` | 12 / 16 / 700, tracking 0.6, uppercase | form labels, eyebrow |
| `amount` | 28 / 32 / 800, tabular | contribution amounts |

## 4. Spacing, shape, elevation

- Grid 4 px. Scale: 4, 8, 12, 16, 20, 24, 32, 40, 48. Screen gutter 20 px. Card padding 16 px. Section gap 24 px.
- Radii: `xs` 8 (chips, inputs inner), `sm` 12 (inputs, list rows), `md` 16 (cards), `lg` 24 (sheets, hero panels), `pill` 999 (buttons, chips, tab bar).
- Elevation: cards are flat on `canvas` (no border) and rely on tonal contrast; floating elements (search shell overlapping the hero, sticky CTA bar, tab bar) get `shadow.float`: `0 8px 24px rgba(15,27,45,0.12)`; pressed state uses scale 0.97 + opacity 0.9.
- Touch targets ≥ 44 pt. Inputs 52 pt tall, buttons 52 pt (primary) / 44 pt (small).

## 5. Motion and feedback

Tokens in `packages/shared/src/theme.ts` (`motion`), helpers in `apps/mobile/src/lib/motion.ts`. Reanimated
honours the OS "reduce motion" setting on its own (springs, timings, layout and CSS transitions collapse to
their end state), so nothing checks it by hand.

- **Springs are critically damped and clamped.** `spring` (34 / 300) for press feedback and thumbs;
  `springSoft` (32 / 240) for the sheet panel. Everything else is an eased timing on `easing.out`
  (cubic-bezier 0.2 0.8 0.2 1): layout moves 240 ms, footer rise 300 ms, entrances 200 ms. Nothing
  overshoots — no zooms, pops or bounces (decided 2026-09-14: they read as cartoonish).
- **Two exceptions carry momentum.** The opening (below) and the Ida/Volta switch: its thumb is thrown on an
  underdamped spring (520 ms, damping ratio 0.48), stretches 7% on the way, squashes against the end of the
  track where it would overshoot and swings back off it before settling.
- **State changes are transitions, never swaps.** A primitive whose look depends on state animates that state
  itself with Reanimated CSS transitions (`transitionProperty` on an `Animated.View`): chip fill and border
  (160 ms), step-progress fill (350 ms, fills from the left and drains on the way back), OTP box border and
  lift, contribution track fill, stepper glyph dim, status-pill background, the chat send button, the button's
  disabled dim. Screens never toggle a style object for these.
- **A segmented control that swaps the content under it** ("Como passageiro" / "Como motorista" in Minhas
  caronas) never cuts: the content sits in a view keyed by the value, the old one fades out (`exitFade`,
  160 ms) while the new one fades in sliding 16 pt from the side of its segment (`enterFromSide`, 200 ms).
  Nothing plays on the first render.
- **Numbers tick.** When an amount or a seat count changes, the new value starts 6 pt low and faint and
  settles in 180 ms (`useTick`); OTP digits simply fade in.
- **Everything pressable answers on touch-down.** Buttons, cards and chips scale to 0.97 (`PressableScale`);
  text links and icon-only buttons (close, back, clear, retry) dim to 60% without scaling (`PressableDim`);
  list rows tint. A bare `Pressable` with no pressed state is a bug.
- **Buttons.** Spring scale on press; the label and the spinner cross-fade (the label keeps the width); a new
  title fades in over the old one, so the sticky CTA changes from "Pedir vaga" to "Confirmar presença"
  without a cut. Bar layout springs when the price summary appears or leaves.
- **Entrance and exit.** Cards and sections enter with `FadeInDown` 200 ms staggered 40 ms per sibling, capped
  at the 6th (`enterAt(i)`). Blocks that appear later (a banner, the contacts revealed after acceptance, a
  passenger card, a new chat row) use the same entering plus `exiting={FadeOut}`, and their siblings carry
  `layout={layoutSpring}` so the list slides instead of jumping. Only rows added after the first load animate
  in a chat; the initial history mounts still.
- **Screens that mount after a load** (ride detail) pass `animated` to `Screen`: content fades up, the footer
  rises in 300 ms. Screens pushed by the navigator do not: the native transition already moves them.
- **The opening.** The symbol is a vehicle, so it arrives like one (`ArrivingSymbol`), drawn from layers
  (14 crest feathers, body, wheels) so each part moves like the thing it is. It rolls in from the left edge
  at constant speed for 380 ms, stretched (107% × 94%) and leaning back 2°, the crest combed back by the
  wind (up to 9°, the upright feathers most). Then the brakes bite for 260 ms: it decelerates to 8 pt past
  its mark, dives 6°, squashes (92% × 108%), the tyres flatten and two puffs of dust leave the wheels. It
  rolls back to its place and rocks level with one overshoot while the feathers whip forward, tail last
  (11 ms apart), and sway until they rest. The wheels are plain rings and do not spin. Squash and stretch
  pivot on the ground line and keep the volume. Signed out, this is the welcome screen: the wordmark, the
  headline and the footer fade-rise 110 ms apart while it brakes. Signed in, `LaunchCurtain` plays the
  same arrival on the splash colour over the tabs and fades once it has stopped, about 1.2 s in all, once
  per cold start; with "reduce motion" on it is skipped. The native splash fades out in 200 ms and the run
  waits for the layers to be drawn. Pivots are written as translations: a percentage `transformOrigin`
  made the view disappear while Reanimated moved it. Bounce and squash live here and in the
  Ida/Volta switch only.
- **Choreographed first paints.** Profile: avatar, copy, then three tiles, each a fade-rise. Empty state:
  mark, copy, CTA in sequence.
- **Oferecer carona (one page, 2026-12-04).** No step transitions: the page reuses the hero parallax and
  `SwapRows` of Buscar. The blocks that open on demand (Zona/Bairro fallback, "Ajustar" distance and tolls,
  Observações) appear in place; a refused publish scrolls (animated) to the first block with an error.
  "Repetir toda semana" never cuts (owner, 2026-12-06): the day chips and the weekdays + end date cross-fade
  in place (old out `exitFade` 160 ms, new in `enterBelow` 200 ms, dropping 8 pt) and the time, the tolerance
  and the sections below slide to their new place (`layoutSpring`, 240 ms). Nothing plays on the first render.
- **Direction swap (Buscar):** flipping Ida/Volta trades the two shell rows with `SwapRows` — both
  translate to the other slot over 340 ms in-out-cubic and dim to 6 % through the middle third, where
  their paths cross. The separator does not move and the block keeps its height.
- **Hero parallax (Buscar, Oferecer carona; `BrandHero`).** The greeting lags the scroll (up to +70 pt over 200 pt) and fades to 25 %, and
  a pull past the top scales the block to 1.08 over a brand bleed, so the stretch never
  exposes the canvas.
- **Bottom sheets (`BottomSheet`)** present with **no native animation**: the scrim fades while the panel
  springs up (`springSoft`) and eases out in 200 ms to dismiss (never ease-in: it stalls at the moment the
  user is watching). The grabber zone (extended over the header row) is draggable: the panel follows the
  finger, the scrim thins with it, a release past 96 pt or a fling over 900 pt/s dismisses with a light
  haptic, otherwise it springs back; a release that is already moving back up keeps the sheet. Both release
  springs start at the finger's velocity, so drag and animation have no seam. Pulled above its resting place
  the panel rubber-bands (less travel the further it goes, 120 pt at most) instead of stopping dead. React Native's
  `animationType="slide"` translates the whole modal, scrim included, which reads as a black rectangle
  sliding up the screen. The panel is keyboard-aware (it lifts; with `scroll` its content shrinks) and the
  title row is draggable like the grabber.
- Full-screen sheets use `presentationStyle="overFullScreen"`, never `"fullScreen"`: the latter detaches
  the presenting screen and the window's black background shows through during the transition.
- **Live states breathe.** `StatusPill` with `live` (a ride *em andamento*, a request *aguardando*) expands a
  faint ring out of its dot every 2 s. It is the only motion that runs unprompted; nothing else loops.
- **Rejected input shakes.** A wrong OTP shakes the row (±8 pt, 250 ms) with the error haptic.
- Refresh controls belong to the pull gesture only. Background refetches (a focus refresh, a filter
  change) must not spin the control, or the list jumps every time a tab is opened.
- Lists: skeleton shimmer on the first load; fade-in of results (200 ms). A refetch keeps the previous
  results on screen and dims them to 40 %, so the swap lands while the region is faint instead of
  cutting. Counts and captions stay mounted across a refetch: unmounting one collapses its row and the
  whole list below jumps.
- Haptics (`expo-haptics`, `src/lib/haptics.ts`): selection on a discrete change (chip, weekday, segment,
  switch, stepper tick), light on a sheet dismissed by a drag, success when the server accepts an action that
  matters ("Pedir vaga", "Aceitar"), error on a rejected code, warning on SOS. Buttons have none by default
  (2026-12-02): the scale already answers the press.
- Never animate for decoration alone; every motion confirms an action, explains a layout change or shows
  that a state is still moving.

### 5.1 Rules for every screen (fluidity pass, 2026-12-02)

Feedback from 146 prospective users asked first for an app that is fluid and light on modest phones
(spec/11 B3). These rules are what the primitives already do; screens follow them too.

**Should it move at all?**
- Something seen 100+ times a day (tab switch, keyboard, scrolling, a toggle in a list) does not animate
  beyond the platform's own behaviour. Tabs never slide.
- Something seen tens of times a day (press feedback, a chip, a row) gets at most a 160 ms change.
- Sheets, toasts and new blocks get the standard entrance. Delight (the mascot) lives in rare moments only.
- If you cannot name the purpose (feedback, state, spatial link, avoiding a jump), remove the motion.

**How it moves.**
- Only `transform` and `opacity` animate. Never `height`, `width`, `margin`, `top` or `flex`. The one
  exception is an absolutely positioned bar with no children (the contribution track fill).
- Everything runs on the UI thread: shared values + `useAnimatedStyle`, Reanimated CSS transitions or
  layout animations. No `setState` per frame, no core `Animated`, no `PanResponder`, no `runOnJS` (use
  `scheduleOnRN` once, at the end of a gesture).
- Finger involved → spring, starting at the finger's velocity. No finger → eased timing on `easeOut`.
  Never ease-in. Entrances ≤ 250 ms, exits faster than entrances (`DURATION` in `lib/motion.ts`).
- Every animation is interruptible: a new state retargets from the current value (springs, CSS
  transitions). Keyframes only for loops (skeleton shimmer, live dot).
- Nothing appears from `scale(0)`: start at 0.95 and transparent, or fade only.
- Reduce motion: Reanimated collapses springs, timings, layout animations and repeats to their end state;
  loops (skeleton, live ring, mascots) stand still. Do not add a motion that skips Reanimated.

**Press.**
- Every pressable answers on touch-down: `PressableScale` (cards, buttons, chips), `PressableDim` (links,
  icon buttons), row tint (`ListRow`, `ToggleRow`). A bare `Pressable` with no pressed state is a bug.
- Hit targets are at least 44 × 44 pt. When the visual is smaller (a text link, "Ver a conta"), add
  `hitSlop`; do not grow the visual.
- The action runs on release (`onPress`), never on press-in.

**Loading, empty, error.**
- A region with a known shape loads with a skeleton of that shape (`RideCardSkeleton`,
  `SavedRouteCardSkeleton`, `ListGroupSkeleton`, `PageSkeleton`, `ChatSkeleton`), never a centred spinner.
  `LoadingView` is for the rare screen with no known shape.
- Show the skeleton only for `initialLoading` (`useQuery`). A refetch keeps the data on screen.
- Pull to refresh binds `refreshing` and `refresh` from `useQuery`; background refetches never spin it.
- Loading, empty and error states keep the same outer size where they can, so the screen does not jump
  when data lands. Counts and captions stay mounted across refetches.

**Optimistic feedback.** An action whose result is almost always yes shows it at once: the chat bubble
appears faint and turns solid, "Pedir vaga" turns into "Pedido enviado" with "Desfazer". Use
`useQuery().setData` to apply the change locally; on failure restore the previous value and say so with a
toast. Success haptic fires when the server answers, not on the press.

**Toasts, not alerts, for outcomes.** "Salvo", "Pedido enviado", "Denúncia enviada" are toasts (`useToast`),
and the screen goes back at once. `Alert.alert` is kept for questions that need an answer before
anything happens (sign out, delete the account, SOS, cancel a carona).

**Lists (modest Android phones are the target).**
- `FlatList` for anything that can pass a screen; stable `keyExtractor` (ids, never indexes).
- Rows are `memo` components; pass one stable handler (`useCallback`) that receives the item
  (`RideCard onPressRide`), not a new closure per row.
- Keep state that changes on every keystroke (a composer, a search field) in its own component, so
  typing does not re-render the list.
- No `entering` animation on virtualised rows at first paint; only rows added later may fade in.
- Images through `expo-image` (`Avatar`), which caches; give them a fixed size.
- Tuning for long lists: `initialNumToRender` ≈ one screen (6 ride cards), `windowSize` 7,
  `removeClippedSubviews` on Android only.

**Keyboard.** Forms live in `Screen` (keyboard avoidance with the header offset, `keyboardShouldPersistTaps`,
dismiss on drag). Sheets with a field use `BottomSheet scroll`, which shrinks the content above the keyboard.
Fields chain with `returnKeyType="next"` and `onSubmitEditing`.

**Dark mode and type.** Colours come from `useColors` / `makeStyles` only. Text uses the `Text` primitive
(capped at 1.3×); money and times use one line with `adjustsFontSizeToFit` instead of wrapping or
truncating; rows grow in height, never clip.

## 6. Signature patterns

1. **Hero header** (Buscar): brand-blue block with the greeting "Bora de carona, {nome}?" (it breaks before the name, and the name's line carries two `HeroIconButton`s on its trailing side, "Salvar este trajeto" and "Trajetos salvos", right above the card's corner: the first line keeps the full width, so the buttons cost no height and never sink under the results), a yellow line on its bottom edge dividing the blue from the canvas (it runs behind the search card), and the **search shell** card overlapping its bottom edge (Ida/Volta segmented, "De onde?" bairro, "Pra onde?" hub); under it the day as three chips (`DayChips`: Hoje, Amanhã, Outro dia) and the filters.
2. **Ride card** (BlaBlaCar-style): left column with departure time in `subheading` and a vertical route line (accent yellow, two dots); middle with origin (bairro + ponto de encontro) and destination (hub + campus); right with the amount in `amount` and "por pessoa" caption; footer row with avatar (32), "Nome S.", rating star, badges (Verificado, Só mulheres, Recorrente Seg·Qua), seats-left icons. The footer row wraps: when the badges and the seats do not fit beside the driver they drop under it, right-aligned, and never truncate or overlap.
3. **Status flag** (`StatusPill`): a dot + the word in the tone's colour on the surface itself (Aberta, Aguardando, Confirmada, Cheia, Em andamento, Concluída, Cancelada). **Badges are flags too** (`Badge`): a filled glyph + text in the tone's colour (E-mail verificado, Aceito, Pago…). Never pill badges: no tonal background, no border (decided 2026-11-13).
4. **Sticky action bar**: primary CTA docked above the tab bar/safe area with the price summary on the left ("R$ 5 · por pessoa") and the button on the right.
5. **Oferecer carona** (`features/publish/PublishForm.tsx`; one page, decided by the owner 2026-12-04, replacing the three-step stepper): the Buscar hero ("Tem vaga no carro, {nome}?") with the driver's last ride as a compact `onBrandFaint` row on the blue (car glyph, route on up to two lines, meta caption, and on the right a bare `repeat` glyph in raw `accent`, 26 pt in a 44 pt target, labelled "Repetir a última carona" for screen readers; it replaced the "Repetir" text pill, owner 2026-12-08): the row opens that ride's details and only the glyph repeats it (two separate targets, decided by the owner 2026-12-04); the route card overlapping it (Ida/Volta, the address row showing "bairro, zona" in its eyebrow, the campus hub, then the ponto de encontro as an inline row with a hint). Zona/Bairro pickers are a fallback only: a quiet link under the card, open by themselves when a pick does not resolve. Then Quando ("Repetir toda semana" first, because it swaps the day chips for the weekday chips and "Até"; the day is `DayChips`, the time `TimeField`, the end date `DateField`: nothing is typed), Vagas e contribuição (seat stepper, `ContributionBox`, the distance and tolls folded into "≈ 12 km · sem pedágio · Ajustar", open by themselves when the distance is missing), Observações as one line until asked for, and the sticky action bar. No review step: the page is the review. A refused publish: error haptic, scroll to the first block with an error, the error inline. A brand strip (`HeroStatusStrip`) stays under the status bar so its light icons stay readable once the hero scrolls away.
6. **Profile hero**: avatar 88 with verified ring, name, unit, three stat tiles (caronas, nota como motorista, nota como
   passageiro), then grouped rows. Since 2026-12-04 the tiles are buttons (`StatTile onPress`: press scale and a small
   `inkFaint` chevron in the top-right corner; a tile without `onPress` looks as before) that open **Suas métricas**
   (`app/profile/metrics.tsx`, spec 04 §4.6): a "Motorista | Passageiro" segmented control (driver tile →
   driver side, passenger tile → passenger side, caronas → driver if the person has a driver status, else passenger);
   a rating card (`RatingHero`: the average in `display` with stars and the count; under 3 ratings a 3-segment meter
   and "2 de 3 avaliações pra nota aparecer"; with none, a friendly line); metric tiles two per row (`MetricTile`:
   glyph, value in `title`, label; totals in brand; a counter with a limit reads "1 de 3" with a segment meter pinned
   to the bottom, `warning` one short of the limit, `danger` at it); "Confiabilidade" with the rules of spec 04 §4.6
   in plain words; one line on separate ratings. Someone who never drove sees the empty state with "Oferecer carona"
   on the driver side. Aggregates only: no single ratings, comments, raters or per-star split, no money totals. The
   semester counters are no longer a list on the profile. **Appearance** (`features/profile/AppearancePicker.tsx`)
   is three equal tiles, each a miniature of the app (canvas, brand band with the yellow line, a card, a primary bar)
   drawn in that scheme's own palette, so the previews keep their colours whatever the theme; "Automático" is split
   light | dark. Icon and label under each; the selected tile has a 2 pt `brandInk` ring and a check badge drawn
   over it (nothing moves), radio semantics, selection haptic, live switch.
7. **Empty states**: the brand symbol (helmet on two wheels) at 84 pt wide on the bare canvas, headline in `heading`, one CTA. No blob, no badge. **Inline variant** (Buscar with no results, 2026-09-14): a `surface` row with the logo car asleep (`SleepingSymbol`: eye shut with lashes, breathing, "Z z z" growing as they drift out of its face; 2026-11-13) or a bare Material glyph in `inkFaint`, title in `subheading` + caption, and a round brand "+" button on its side that publishes the pedido de carona (label via accessibility).
8. **Safety strip**: always-visible slim bar on the ride screen with "Compartilhar viagem" and "SOS" (danger), never buried in menus. In the ride chat the same two actions are header icon buttons (share, SOS in `danger` while the ride is live), so the conversation keeps the height (2026-11-13).
9. **Mascot states**: the parked symbol hops on tap (welcome, empty states); asleep for "nothing here yet"; happy with a beating heart and a jump-jump every few seconds in the "Apoie o UFRJway" cards (`HappySymbol`). Silent hops, the tap's haptic only on a tap; reduce motion keeps them still.
10. **Back is always top-left**: a step-back inside a multi-step flow is the header's back chevron, not a button under the CTA.
11. **OTP input**: six boxes, auto-advance, paste support, blue focus ring.
12. **Driver gate** ("Antes de oferecer", `features/publish/DriverGate.tsx`, 2026-12-03): the steps a new driver
    takes before the first carona on one vertical rail inside a single card: progress segments on top
    ("1 de 2 etapas prontas", same bar as the car screen's "1 de 2"), then each step with its marker (number
    filled in `primary` for the next step, an outlined number for a later one, a bare `checkmark-circle` /
    `time` / `alert-circle` glyph once it has an outcome), a status flag and one or two lines. Only the next
    step carries a button (full width, primary); a finished step is quiet (check, one line, "Editar"). The rail
    below a finished step turns `success`. Below the card, a short "Como funciona oferecer" list of product
    rules, no card. Motion: the screen's first paint is `enterAt(0..2)`; a step that changes state while the
    screen is mounted swaps its marker with a 240 ms fade and 0.9 → 1 settle, its button fades in, and the
    card reflows with `layoutSpring`; nothing replays on a tab visit.
13. **Live map** ("Acompanhar ao vivo", `app/ride/[id]/live.tsx`, revised 2026-12-06): a navigation view in
    the spirit of a turn-by-turn app, built on MapLibre (`features/live/LiveNavMap.tsx`), no extra SDK.
    - **Map:** edge to edge, floating back button top-left. In 3D (pitch 55°) the camera rides behind the car,
      which sits at 70 % of the free height between the top overlay and the panel, with the road ahead on top
      and buildings extruded (`fill-extrusion` on OpenFreeMap's `building` layer, 3D only). In 2D the map is
      north up and keeps the car and the target in frame, refitting only when the car nears the edge.
      Defaults: 3D for the driver in both phases and for everyone in progress; 2D for a passenger before the
      carona starts. A round `3D`/`2D` button (bottom-right, above the panel, shows the mode it switches to)
      overrides the default until the phase changes; a drag stops following and shows the recenter button
      (`locate`) above it.
    - **Car:** the mascot in 3D (`docs/brand/live-mascot.html`, a three.js scene): the logo's `brandDeep`
      helmet as a shell with one Corinthian opening (eyes round by the nose and pointed outwards, joined to the
      slit between the cheek guards) on four wheels, and the logo's crest itself, its crescent and feathers in
      `accent`, standing on the holder in the middle of the crown. `build-live-mascot.mjs` renders it in
      headless Chromium into 32 headings × 2 camera pitches (30°, 55°), 100 pt with the road point in the
      middle, in `assets/live/mascot/` and the index `mascotFrames.ts`. The map symbol stays upright on screen and shows
      the frame for the car's heading relative to the camera (the rest of the angle as a small turn), the 55°
      set in 3D (the 30° set while the camera is flatter). In 2D the car is the logo's symbol itself, upright with a
      white halo, facing right or left as the car goes (owner, 2026-12-08). Half transparent when stale.
    - **Route:** only the part ahead of the car, an `accent` line over a `brandDeep` casing. Target pin selected
      (people glyph for the meeting point, flag for the destination); on a volta before the start the hub too.
    - **Motion:** positions never jump. `CarMotion` slides the car to each new point along the route over about
      the time between points; every 250 ms the car (Reanimated, UI thread) and, in 3D, the camera ease
      linearly to where the car will be 360 ms ahead, so both move together. Nothing loops; arrival plays one
      success haptic.
    - **Opening and camera flights** (owner, 2026-12-08): the map stays under a `surfaceAlt` cover until it is
      framed, then the cover fades (260 ms), so the default view and the first jump are never seen. In 3D it
      opens north up on the whole stretch (the car, the route ahead, the target), holds 750 ms and descends to
      the car; in 2D it starts 0.7 zoom wider and settles in 1.1 s (ease-out). With no position after 1.4 s it
      opens on the target pin, and the car's first point starts the same flight. A flight (the opening, 2D ↔ 3D;
      0.9–2.6 s by the zoom travelled, ease-in-out) is keyframed in 130 ms linear legs that keep the car at one
      point of the screen while zoom, tilt and bearing change: one native ease across zoom levels swings the
      car off screen. The tilt and the turn come late when descending and first when levelling. A drag cancels
      a flight. With "reduce motion" on, the camera is placed with no flight and the cover still fades.
    - **Driver's turn card** (`ManeuverBanner.tsx`): a `primary` card at the top with the maneuver glyph, the
      distance in `title` and the instruction, two lines at most.
    - **Panel** (`LivePanel.tsx`, redesigned 2026-12-08 in the spirit of a ride app's trip sheet): white, top
      corners rounded, runs to the bottom edge (safe area inside it); fixed, not a draggable sheet.
      *Head:* the state as one `subheading` sentence ("Rafael está indo até o ponto de encontro", "Até CT…",
      "Saída às 10:32" while there is no position), a muted line under it (the place and "sai às 10:32" before
      the start; "Chegada às 10:17 · 7,0 km" in progress) and, on the right, a 56 pt square: the minutes left on
      `primary` (`heading` over "min"), the departure time on `surfaceAlt` while no car is on the map, a
      `success` check on arrival, a skeleton while the route loads.
      *People* (under a hairline): a passenger sees the driver row (48 pt `Avatar` with the verified seal, first
      name + initial, star + rating as a driver · caronas; on the right the plate in bold `subheading` over
      "Honda Fit · cinza") and one line with the other confirmed passengers (28 pt faces overlapping, "Com Júlia
      e Pedro Henrique" / "Só você de passageiro, por enquanto"); the driver sees the passengers' faces (40 pt),
      first names and "2 passageiros confirmados".
      *Actions:* a `surfaceAlt` pill "Chat da carona" (chat glyph, chevron) and, when the driver shares a number,
      a round WhatsApp button beside it.
      One status line when needed (no position yet, stale `warning` with the minutes, no route); for the driver
      one sharing row (dot, "Passageiros veem sua posição", ghost `Parar` / `Compartilhar` / `Abrir ajustes`).
      Rows keep their height with skeletons while they load, so the map's framing does not move. Icons are bare
      glyphs (§6.10). No "Atualizada há" chip: the stale line replaces it.
    - **Entry card** (`ActiveRideCard.tsx`, on top of Buscar and Oferecer; simplified by the owner 2026-12-08):
      the hero's `onBrandFaint` shortcut shape, as the last-ride row: one bare `navigate` glyph on the left, the state
      in `bodyStrong`, the route in a muted caption (two lines at most) and a chevron. No mascot, no "Ao vivo"
      ring.
    - **Map credits** (`MapCredits.tsx`): a 28 pt round "i" button at the bottom-left of the map, above the
      panel; a tap opens a small card with the OpenFreeMap / OpenMapTiles / OpenStreetMap credits and the
      OpenStreetMap licence link, closing by itself after 6 s.
    **Sharing banner** (`features/live/LiveShareBanner.tsx`): one card, one sentence that says whether the
    passengers see the car, one control (`Parar de compartilhar` ghost / `Voltar a compartilhar` secondary /
    `Abrir ajustes`). It sits on the ride screen above the `Acompanhar ao vivo` button; the live panel's sharing row reads the same store.

14. **Public profile** (`app/user/[id].tsx`, spec 04 §4.10, owner 2026-12-08): the Profile hero (item 6) for someone
    else, read-only: avatar 88 with the verified ring, first name + initial, role · unit, the two badges; three stat
    tiles that are not buttons (caronas, nota como motorista, nota como passageiro); one group with the semester's
    counters, the car of a verified driver and "No app desde"; one last group with `Denunciar` (only with a carona
    as context) and `Bloquear` (destructive) / `Desbloquear`. A photo that opens it is wrapped in `ProfileLink`
    (`components/ProfileLink.tsx`): dim feedback, "Ver perfil de {name}" for screen readers, 44 pt target through
    `hitSlop`, and no press at all on the viewer's own photo. Where the photo sits in a row with the name, the whole
    row is the link and ends in an `inkFaint` chevron. Loading is `PageSkeleton hero="avatar"`.

### 6.10 Icons

Bare glyphs, never a tonal disc behind them (decided 2026-09-07): the discs turned every list into a
column of coloured circles and buried the text. `Icon` draws the glyph alone and the tone only sets its
colour, all of which clear 3:1 on `surface` and `canvas`. Sizes: **22** in list rows, fields and picker
options (`ICON_SIZE`, and the row insets are derived from it), **26–28** for the mark of a section or
gate card, **40–56** for the single mark of a confirmation screen. The exceptions are *controls* that
need an affordance rather than decoration: the seat stepper's ± buttons, the floating map back
button and the hero's icon buttons (`HeroIconButton`: a 40 pt `onBrandFaint` disc, glyph in `onBrand`,
hit area grown to 48 pt) keep their circular fill. An icon-only button always carries an
`accessibilityLabel`, and is used only where a labelled control does not fit.

### 6.11 Map sheets (place pickers)

Full-screen `overFullScreen` modals with `StatusBar dark`. **Campus sheet:** campus chips → 260 pt map card (`radius.md`, `shadow.soft`) with brand pins (white disc, brand ring; selected = brand disc, accent ring, larger) → radio list → sticky `Confirmar`. **Address sheet:** search list first; a pick with coordinates opens the edge-to-edge map with a fixed centre pin, a back button and a "Arraste o mapa pra ajustar" hint pill on top, and a bottom card (label, secondary line, primary `Confirmar ponto`, ghost `Buscar outro endereço`, attribution caption). Dragging updates the pin and reverse-geocodes the label; while the label refreshes the button is disabled. Tiles: OpenFreeMap `positron` (light, low-contrast, lets the brand pins and the canvas lead). Compass, logo and pitch/rotate are off.

### 6.12 Building blocks for the feature screens (2026-12-02)

All in `apps/mobile/src/components`, strings in `ptBR.ui`. Each file has a usage example in its doc comment.

| Primitive | Use it for | Signature (props) |
|---|---|---|
| `BrandHero`, `HeroIconButton`, `HeroCard`, `HeroStatusStrip` (`BrandHero.tsx`, 2026-12-04) | The brand-blue hero of Buscar and Oferecer carona: eyebrow, greeting, icon buttons beside the greeting's last line (write the greeting with a line break before it), a slot on the blue, the yellow line, the parallax; the white card that overlaps its bottom edge; the brand strip under the status bar (render it after the scroll view) | `BrandHero { eyebrow, title, scrollY: SharedValue<number>, actions?, children?, testID? }`; `HeroIconButton { icon, label (screen readers), onPress, testID? }`; `HeroCard { children, testID? }` (overlaps by `HERO_OVERLAP` = 56); `HeroStatusStrip` (no props) |
| `SavedRouteCard` (`SavedRouteCard.tsx`) | A saved route with its next fitting ride and one "Pedir vaga" in one tap; `compact` (288 pt) for the horizontal rail on Buscar | `label, direction, from, to, weekdays, windowStart?, windowEnd?, notify?, autoRequest?, nextRide?: { driverName, time, contribution } \| null (undefined = looking), requestState?: 'idle' \| 'pending' \| 'sent', onRequest?, onUndo?, onPress?, onCostPress?, compact?, testID?` |
| `CostBreakdownSheet` + `CostLink` (`CostBreakdownSheet.tsx`) | "Ver a conta" (spec/11 B8): distance → fuel → tolls → trip cost → ÷ people → cap → this ride's value | `CostBreakdownSheet { visible, onClose, breakdown: CostBreakdown \| null }`; `CostBreakdown { distanceKm, consumptionKmPerL, fuelPricePerL, tolls, tripCost?, people?, cap?, value }` (numbers or null); `costBreakdownFrom(storedBreakdown, { cap, value })` maps `rides.cost_breakdown`; `CostLink { onPress, label?, testID? }` |
| `RuleNotice` (`RuleNotice.tsx`) | A reliability rule where the decision is made (before "Pedir vaga", beside accept/decline; spec/11 B2) | `title, lines?: string[] (max 3), icon?, tone?: 'neutral' \| 'info' \| 'warning', link?: { label, onPress }, testID?` |
| `useToast` / `ToastProvider` (`Toast.tsx`) | Outcomes and undo. One at a time, queued (3), under the status bar, above native modals on iOS, announced to screen readers, flick up to close | `const toast = useToast(); toast.show({ message, tone?: 'neutral' \| 'success' \| 'danger', icon?, action?: { label, onPress }, durationMs?, id?, haptic? })`; `toast.showUndo(message, onUndo)`; `toast.dismiss(id?)` |
| `ToggleRow` (`ListRow.tsx`) | Label + helper + switch; the whole row toggles; one switch element for screen readers. `SwitchRow` is the same component | `label, help?, value, onValueChange, disabled?, icon?, iconTone?, testID?` (testID on the switch, `${testID}-row` on the row) |
| `TimeWindowField` (`TimeWindowField.tsx`) | "Between X and Y" with one thumb: De / Até steppers, 15 min per tap, hold to repeat, ends never cross | `start: 'HH:MM', end: 'HH:MM', onChange({ start, end }), stepMin? = 15, minLengthMin?, presets?: { label, start, end }[], testID?`; helpers `toMinutes`, `fromMinutes` |
| `DayChips` (`DayChips.tsx`, 2026-12-04) | The day of a carona on Buscar and Oferecer: "Hoje", "Amanhã", "Outro dia". The third chip opens `CalendarSheet` and then reads the picked day ("Sex 18/12") | `value: Date \| null, onChange(day), maxDate?, accessibilityLabel?, testID?` (chips `${testID}-today\|tomorrow\|other`, sheet `${testID}-calendar`) |
| `CalendarSheet` (`CalendarSheet.tsx`, 2026-12-04) | Picking a date: one month in a sheet, Sunday first, one tap picks and closes. Today has a ring, the picked day the primary fill, days outside the limits are faint and inert, the arrows stop at the limits' months | `visible, onClose, title?, value: Date \| null, onSelect(day), minDate? = today, maxDate?, testID?` (days `${testID}-day-YYYY-M-D`) |
| `TimeSheet` (`TimeSheet.tsx`, 2026-12-04) | Picking a time: the time large on top, the 24 hours and the minutes (every 5) as grids of one-tap cells, "Usar 07:20" docked. An off-step value keeps its minute as an extra cell | `visible, onClose, title?, value: 'HH:MM', onConfirm(value), minuteStep? = 5, testID?` (cells `${testID}-hour-7`, `${testID}-minute-20`, button `${testID}-confirm`) |
| `TimeField`, `DateField` (`DateTimeField.tsx`, 2026-12-04) | A time or a date as a form field: the `TextField` box as a button that opens `TimeSheet` / `CalendarSheet`. Dates and times are never typed | `TimeField { label, value: 'HH:MM', onChange, error?, help?, testID? }`; `DateField { label, value: 'DD/MM/AAAA', onChange, minDate?, maxDate?, error?, help?, testID? }` |
| `WeekdayChips` | Weekdays in one row on every phone (equal slices, 44 pt tall); `shortcuts` adds "Seg a Sex" and "Limpar" | `value, onChange, includeWeekend? = true, shortcuts?, testID?` |
| `ContactLockNotice` (`ContactLockNotice.tsx`) | Where WhatsApp, Pix key, plate or chat will appear, saying when it unlocks (after the driver accepts) | `items?: ('whatsapp' \| 'pix' \| 'plate' \| 'chat')[], status?: 'none' \| 'pending' \| 'queued', perspective?: 'passenger' \| 'driver', body?, testID?` |
| `QueuePositionPill`, `queuePill`, `awaitingConfirmationPill` (`StatusPill.tsx`) | "Na fila · 2º" (spec/11 B4) and "Aguardando confirmação"; new tones `queue` and `waiting` | `QueuePositionPill { position?, size?, testID? }`; `queuePill(position) / awaitingConfirmationPill()` return `{ label, tone, live }` for `StatusPill` |
| `RideCard` (additive) | The ride card, now `memo` | new: `onPressRide?(ride)` (stable handler), `onCostPress?(ride)` (adds "Ver a conta" under the value + a screen-reader action), `trailing?` (under the value), `footer?` (under the driver row); `onPress` still works |
| `EmptyState` (additive) | Empty screens | new: `secondaryAction?: { title, onPress, testID? }`, a ghost button under the CTA ("Avise-me") |
| `BottomSheet` (additive) | Any modal sheet | new: `title?` (standard header, close on the left), `scroll?` (content scrolls and shrinks for the keyboard), `footer?` (docked action) |
| Skeletons (`Skeleton.tsx`) | Loading with the shape of the content; one shared shimmer clock | `Skeleton`, `SkeletonText`, `RideCardSkeleton`, `ListRowSkeleton`, `ListGroupSkeleton { rows?, eyebrow? }`, `SavedRouteCardSkeleton { compact? }`, `PageSkeleton { hero?: 'avatar' \| 'title' \| 'none', groups? }`, `ChatSkeleton` |
| `useQuery` (additive) | Data hook | new: `initialLoading`, `refreshing`, `refresh()` (for pull to refresh), `setData()` (optimistic updates) |

**Patterns these make.**
- *Pedir vaga in one tap:* `requestState` goes `idle → pending → sent` at once on the tap response; on
  failure back to `idle` and `toast.show({ message, tone: 'danger' })`. `onUndo` cancels the request just
  made. A `RuleNotice` with the late-cancel and falta rule sits above the screen's "Pedir vaga", not in the card.
- *Value you can audit:* the value and its `CostLink` sit together; the sheet opens from both the card and
  the ride detail, before the person asks for the seat.
- *Waiting:* `awaitingConfirmationPill()` for a request with the driver, `QueuePositionPill` on a full ride,
  and a `ContactLockNotice` in the place the contacts will take, so nothing jumps when they arrive.

## 7. Accessibility and tone

- Dynamic type allowed up to 1.3×; layouts must wrap, not truncate money or times.
- Every touchable has `accessibilityRole` and label; status conveyed by text + colour, never colour alone.
- Copy stays informal and short (spec 04 §6); money vocabulary is always "contribuição" / "rateio".

## 8. Implementation notes (phase 1, 2026-09-05)

- **Tab bar:** `expo-router/unstable-native-tabs` (SDK 57). iOS 26 renders the floating Liquid Glass bar by
  itself; iOS ≤ 18 gets `systemChromeMaterial` blur; Android the Material 3 bar. Icons are SF Symbols +
  Material Symbols (`sf` / `md` props). Native tabs have no header, so `publish/`, `rides/` and `profile/`
  nest a `Stack`; Buscar and Oferecer carona have no header because their brand hero paints under the status
  bar (Oferecer shows it only on the driver gates). Web falls back
  to the JS tabs in `(tabs)/_layout.web.tsx`.
- **Fonts:** Plus Jakarta Sans is loaded at runtime with `useFonts` (`src/lib/fonts.ts`) and the splash is
  held until it resolves; the `expo-font` config plugin is not used because iOS registers the PostScript
  name, which differs from the `PlusJakartaSans_*` keys the `Text` primitive relies on. With the family
  loaded, `fontWeight` is never set (Android would synthesise a faux bold on top of the real weight).
- **Search shell:** the campus end of the route is a fixed, non-interactive "UFRJ" row (lock icon) — the
  hub is chosen on the ride, not as a search filter (spec 13 §6.1); the eyebrow flips between "De onde?"
  and "Pra onde?" with Ida/Volta.
- **Sheets:** the close control sits on the **left** of a sheet header (grabber + scrim tap also close);
  the dev-client floating button covers the top-right 48×48 pt on simulators.
- **Test IDs:** every interactive primitive accepts `testID`; picker rows are `option-<value>`, sheet close
  is `sheet-close`, the OTP hidden input is `otp-input`. Screens use the `auth-*`, `onb-*`, `photo-*`,
  `terms-*`, `search-*`, `ride-*` prefixes (`ride-card-<ride_id>`, `ride-request`).
- **Status bar:** dark by default; screens with a brand hero (Buscar) render `<StatusBar style="light" />`
  while focused. Always declarative: the imperative `setStatusBarStyle` bypasses React Native's style
  stack, so the next `<StatusBar>` that mounts (every sheet has one) wipes it.
- **Primary action:** on the ride screen the single primary CTA lives in the sticky bar and changes with
  state (Pedir vaga → Confirmar presença → Avaliar for passengers; Saindo → Concluída → Avaliar for
  drivers); every other action is secondary/ghost.
