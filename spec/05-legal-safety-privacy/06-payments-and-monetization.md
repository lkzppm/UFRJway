> Spec › [05 — Legal, Safety and Privacy Requirements](../05-legal-safety-privacy.md) › §6

## 6. Payments and monetization

### 6.1 Driver contribution: always P2P, never through the app
- Driver stores a Pix key (encrypted, hidden until the seat is confirmed, §6.5). App generates a static **Pix copia-e-cola (EMV BR Code)** with the computed contribution and a txid; passenger pays from their bank; both mark paid/received. The app never holds the contribution → not an instituição de pagamento (Lei 12.865/2013, Res. BCB 80/2021). Zero fees on this flow, forever.
- This preserves the fact the TJRJ Turma Recursal (Dec 2024) relied on: the money goes to the driver as cost-sharing, not to the platform as a fare.

### 6.2 Monetization goal: a flat platform fee per confirmed seat
**Decision (2026-09-02):** the end-state revenue model is a **flat service fee per confirmed seat, paid by the passenger to UFRJway in a separate Pix**, on top of the driver's contribution. It is an access/booking charge for the platform service, the model the TJSP accepted for BlaBlaCar (fee = access charge, not fare).

Rules that make the fee legally distinct from a commission:
1. **Flat**, not a percentage of the contribution (e.g., R$1,00–2,00 per confirmed seat; value in `app_config.fee_per_seat_brl`). Kept trivially small relative to the contribution.
2. **Separate money flow**: a second Pix, from passenger to the platform's PSP account. A single Pix cannot be split between two keys, and routing the driver's contribution through the platform would make UFRJway a funds custodian and a commercial intermediary.
3. **Driver receives 100% of the rateio.** The fee never reduces the driver's share and never appears in the driver's comprovante de rateio.
4. **Charged only on a confirmed seat** (request accepted and not released), never on publishing, searching or chatting. Waived for "grátis" rides in the first version to avoid taxing free carpooling; revisit with data.
5. **Terms** describe it as "taxa de serviço da plataforma", separate from the contribution; the driver's contribution remains cost-sharing under §1.
6. Non-payment of the fee is handled by reputation/access (seat not confirmed until fee paid, or grace period + later block), never by the driver.

Rollout:
| Phase | Model | Requirements |
|---|---|---|
| MVP | No fee. Voluntary "Apoie o UFRJway" Pix tip on the ride-completed screen | none (personal or entity Pix key) |
| Volume (after ~60 completed rides/day and lawyer review, Q11) | **Flat fee per confirmed seat** via PSP dynamic Pix QR (txid + webhook confirms payment) | CNPJ, PSP account, terms update, fee tables (07), accounting |
| Optional | Semester pass replacing per-seat fees (one payment, same legal nature) | same |

PSP requirements: dynamic Pix QR/copia-e-cola with txid, payment webhook, refund API, sandbox. Candidates: Efí, Mercado Pago, Asaas, Banco Inter, PagSeguro (Pix ≈1% at gateways; watch fixed minimums on R$1 charges — pick a percent-only Pix tariff). The platform is a merchant receiving its own fee, not an IP.

Flow: request accepted → `fee_charges` row created with PSP charge (expires 24 h or at T−60 min, whichever first) → passenger pays in bank app → webhook marks paid → seat state "confirmada". If unpaid at expiry: seat released (counts as passenger cancel, no penalty the first time).

### 6.3 What is explicitly rejected
- Percentage commission on the contribution.
- Split payments where the passenger pays once and a PSP splits to driver sub-accounts (Mercado Pago Marketplace, Asaas subaccounts, Pagar.me, Stripe Connect): KYC'd driver "sellers" with traceable revenue plus a platform cut reads as remunerated transport and raises CDC/insurance exposure. Only reconsider with a sponsor that needs escrow and with legal review.
- Any wallet, balance or escrow of driver money.

### 6.4 Store and tax notes
- Apple 3.1.3(e): rides are physical services → no In-App Purchase for the fee either; Pix outside IAP is allowed for real-world services.
- Fee revenue is taxable income of the entity (Simples Nacional / association rules per Q5). Issue NFS-e per fee if required by the municipality once a PSP is used.
- Driver tax: proportional reimbursement of real costs is not income; habitual net gain is. The comprovante + yearly summary help drivers document this; the platform fee is not part of the driver's numbers.

### 6.5 Seat confirmation gates every contact (decided 2026-12-02)
Owner's direction: do as much as possible so nobody games the system by arranging the carona outside the app; show the contact of one side to the other only after the seat is paid or confirmed.

- **One server-side predicate, "seat confirmed"**: the request is accepted **and** the platform fee is not due (`fee_enabled` off, or a free ride with `fee_waive_free_rides`) or its `fee_charges` row is `paid` or `waived`. Contract: spec 13 §6.3 (`seat_confirmed`).
- **Everything that reveals contact goes through it**: full name, WhatsApp (also needs the person's opt-in), the driver's Pix key, the plate (`get_ride_contacts`), and the ride chat (membership, reading, sending, chat pushes). Before confirmation both sides see only the public profile: first name and initial, photo, role, unit, badges, rating, counters, car model and colour. Who else is on the carona follows the same gate (2026-12-08, `ride_companions`): a passenger with a confirmed seat sees the first name and photo of the other confirmed passengers, public-profile data only, and never someone in a block with them.
- **Free text before confirmation cannot carry a contact**: the seat request message, the ride notes and meeting point text, the names on the profile, the car model and colour and the cancellation reason reject phones (8 or more digits), e-mails, @handles, links and Pix keys, with a clear message (`contact_in_text`). Patterns: spec 13 §6.3.
- **The legal lines do not move.** The driver's contribution stays a Pix from passenger to driver outside the app, 100% to the driver (§6.1, rule 1). The only monetization is the flat fee per confirmed seat, paid separately to UFRJway (§6.2, rule 2). No PSP is integrated now; `fee_enabled` stays false until Q11 is answered. With the fee off, "confirmed" equals "accepted", so the only visible change today is the rule on free text. With the fee on, contacts and chat open only after the fee is paid.
- **Safety does not wait for payment**: the share-trip link and SOS work on any accepted seat (§5).
- **What this cannot prevent.** A number written in words or sent in a photo, and two people who already rode together exchanging numbers in the car. Policing that would cost trust and is not the product. The answer is convenience: saved routes with automatic requests and one-tap repeat (spec 04 §4.8–4.9) make the app the shorter path, and the reliability record and the waiting list exist only inside it.

### 6.6 Proposed change: one charge with split (owner's direction, 2026-12-02; not adopted)
Owner's words: "a split payment: one Pix code is generated per ride and the money goes part to the driver's key and part to the UFRJway account".

- **What it would replace:** `CLAUDE.md` rule 1 (the contribution moves passenger→driver outside the app, never through us) and rule 2 (the fee is a separate Pix), §6.1 (contribution always P2P) and §6.3 (split payments rejected). §6.2 items 2 and 3 and the seat-confirmed predicate of §6.5 would change their wording, not their purpose.
- **What the research found** (`research/legal-safety-payments.md` §9; second pass in §9.12–9.19):
  - A Pix has one receiver, so a "split" is a second movement made by the receiving PSP after payment.
  - Splits between accounts of one PSP (Asaas, Efí, Mercado Pago, PagBank) need the driver to hold an account there.
  - Woovi, Transfeera and Stark Bank forward the driver's share to a plain Pix key or bank account, and any PSP with a Pix API can do the same by transfer. The driver registers only a key, but the whole Pix first lands in UFRJway's account. That raises the custody question and the rule on accounts used for third parties (Res. BCB 518/2025).
  - An Open Finance initiator could start two Pix from the app, one straight to the driver's key and one to UFRJway. That would keep rules 1 and 2 as written (option E, untested; price and third-party receiver unverified).
  - BlaBlaCar in Brazil charges only its fee online and leaves the contribution with the driver, which is §6.5.
  - §6.5 already gives the owner's goal (one payment confirms the seat and opens contacts) with the fee alone, but as two Pix. The owner then stated that the passenger must pay once (2026-12-02); the design preferred under that constraint is one charge at Efí with the contribution forwarded to the driver's key after the ride is completed (research §9.20).
- **Before it can be adopted, all of these must be true:**
  1. A written lawyer opinion answers spec 11 Q24 (transport characterisation, BaaS and payments regulation, refunds, mandate clause, DETRO exposure).
  2. The accountant confirms that only the fee is UFRJway's revenue (Q24).
  3. The owner answers Q25: entity with a CNPJ, PSP, who bears the PSP fee, release timing, refund policy, whether P2P stays available.
  4. A PSP sandbox test (research §9.18) shows the driver receives exactly the capped contribution and records who is named as receiver and what a refund does. Option E is tested first.
  5. The split is a fixed amount equal to the capped contribution, the fee stays flat and itemised, the comprovante shows that the full contribution reached the driver, and the cap, the habituality flag and the vocabulary do not change.
  6. `CLAUDE.md` rules 1 and 2, §6.1–6.3, spec 07 (tables, retention), spec 13 (charge RPCs, webhook) and the terms and privacy drafts are updated in the same change.
