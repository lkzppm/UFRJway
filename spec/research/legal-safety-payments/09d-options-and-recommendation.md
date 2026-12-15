> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §9 (9.8–9.11). The report's date, scope and labels (such as **unverified**) are set at the top of that file; this section was added on 2026-12-02.
> Sources: inline links; the list for this section is in [sources.md, Section 9 – Split payment](sources.md#section-9--split-payment-2026-12-02).

§9 continued: product consequences, options and recommendation.

### 9.8 Product consequences

- **Refunds.** Today nothing is held, so there is no refund rule for the contribution. With a split, every cancellation needs one, and it must be written before launch. A starting point, adapted from BlaBlaCar (9.7) to the cost-sharing line: driver cancels, full refund of contribution and fee; passenger cancels before departure, contribution refunded, fee kept or refunded per spec 14 §4 (CDC disclosure, Q12). BlaBlaCar's "half the contribution to the driver" on a late cancellation pays the driver for a seat nobody used, which looks like compensation rather than shared cost (inference; lawyer question in Q24).
- **Who bears a refund after the split.** Efí cannot refund amounts already split. Asaas reverses the split, which needs the driver's balance; if the driver has withdrawn, the outcome is **unverified**. Mercado Pago will not refund in full if the seller has no balance. In practice the platform would absorb these cases or hold the money until the ride.
- **When the driver is paid.** At payment (Efí, Asaas, Woovi split at receipt): no custody, but refunds hit the problem above. At ride start or after completion (BlaBlaCar's 1-hour window): needs a hold, which is the escrow spec 05 §6.3 rejects and which makes UFRJway, or its PSP in UFRJway's name, the custodian.
- **Paying late.** The charge would replace the fee charge of spec 05 §6.2: expiry at 24 h or T−60 min, unpaid seat released. The seat-confirmed predicate (spec 13 §6.3) keeps its shape: "accepted and the charge is paid". With one charge the contacts open only when the passenger has paid the driver too, which is what the owner wants against arranging rides outside the app. Option D gives the same gate today with the fee alone (spec 05 §6.5).
- **Free rides.** Nothing to split. With the fee waived (`fee_waive_free_rides`) there is no charge and the seat confirms on acceptance, as now.
- **Driver onboarding.** True only for splits between accounts of one PSP (Asaas, Efí, Mercado Pago, PagBank); Woovi, Transfeera, Stark Bank and Open Finance initiation need only the driver's key or bank details (9.12). A split between accounts needs a PSP account or subaccount per driver: ID document, selfie, approval wait, a second app or a withdrawal step. Asaas also caps the first 60 days at 10 subaccounts. The landing opinions show drivers are the scarce side (22 "daria" answers; 20 driver contacts against the 50–100 spec 10 §2 wants) and that ease is a condition: one driver who answered "talvez" would drop the app if arranging caronas takes work (research/landing-opinions.md F3, F9, F12).
- **Comprovante de rateio.** It keeps the cost calculation. With a split it must also show that the full contribution went to the driver ("R$6,00 repassados ao motorista"). In B1 and C the passenger's bank receipt names UFRJway as receiver of R$7,50, which works against the purpose of the comprovante at a blitz (spec 05 §1 rule 7).

### 9.9 Options compared

| | A. Today (two Pix, fee off) | B1. One charge by UFRJway, contribution split to the driver's PSP account | B2. One charge by the driver's subaccount, fee split to UFRJway | C. One charge to UFRJway, then a Pix to the driver's key | D. Fee-only charge gates the seat, contribution P2P (spec 05 §6.2, §6.5) |
|---|---|---|---|---|---|
| Who holds the money, how long | Nobody: bank to bank | The PSP, in the driver's account from payment; UFRJway's account issues the charge | The PSP, in the driver's account; UFRJway receives only its fee | **UFRJway**, from payment until the payout (seconds to days); this makes UFRJway the collector of the ride money and the payer of drivers, the Uber shape | UFRJway receives only its own fee; the contribution never touches it |
| Legal risk (as far as the sources go) | Lowest; matches every decision cited | High: the receipt names UFRJway; KYC'd drivers; fee taken from a combined payment; BaaS "own account" question | High: fee deducted from money paid to the driver reads as a commission (rule 2) | Highest: custody of third-party money without authorisation (no volume exemption after Res. BCB 494/2025); gross-revenue risk; the TJRJ fact reversed | Low: fee as access charge (TJSP 2021); still needs the Q11 opinion |
| Driver friction | Pix key, marks "recebi" | Opens a PSP account/subaccount (ID, selfie, approval), withdraws | Same as B1 | Pix key only, as today | As today |
| Passenger friction | One P2P Pix (copia-e-cola), marks "paguei" | One Pix | One Pix | One Pix | Two Pix: fee in the app, contribution P2P |
| Cost per R$6 ride, R$1,50 fee | R$0 | Efí ≈R$0,09; Woovi R$0,50; Asaas R$1,99 | same as B1 | Efí ≈R$0,09 (Pix out free); Asaas R$1,99 + R$2,00 per payout after 30/month | Efí ≈R$0,02 |
| Must exist first | Nothing | CNPJ; PSP contract with split/BaaS; written lawyer opinion; new terms with a mandate clause; refund policy; spec change of rules 1–2 | Same as B1 | CNPJ; lawyer opinion including payments regulation; accountant opinion on revenue | CNPJ; PSP account; Q11 opinion; terms; NFS-e (already the plan) |
| Effort | Built | High: driver KYC onboarding and status webhooks, split config, refunds, reconciliation, new tables | High, plus one API key per driver subaccount | Medium: one account, payouts, reconciliation; legal work is the big part | Medium: `create_fee_charge`, webhook, `fee_charges` (already specified) |

### 9.10 Recommendation

*Revised by the second pass: read 9.17 and 9.18 after this subsection. Options C2 and E are there.*

Keep A for the pilot, and build **D** when the fee is switched on. D already delivers what the owner wants from the split: one payment in the app confirms the seat and only then opens contacts and chat (spec 05 §6.5), at a fifth of the PSP cost, with no driver onboarding and with the legal line unchanged. The split adds one thing D lacks, a single payment for the passenger, and it pays for it with the fact the TJRJ relied on, a KYC step on the scarce side, refund duties and, in C, custody. Do not adopt B or C without a written lawyer opinion on Q24. If the lawyer clears it, prefer **B with a fixed split equal to the capped contribution, the PSP fee borne by UFRJway, release at payment, Efí as the PSP** (lowest percent, no minimum, free Pix out), offered as an option next to P2P rather than replacing it. Asaas and Woovi pricing make them unusable for production at these tickets.

**Smallest experiment, no real money.** A throwaway script outside the app and the database (no migration, no Edge Function), run against the **Asaas sandbox**, which has free signup, subaccount auto-approval and split on Pix:
1. Create the sandbox account; switch on BaaS and auto-approval in the sandbox settings.
2. Create one PF subaccount ("driver") by API with fictitious data; store its `walletId` and API key.
3. B1: create a R$7,50 Pix charge in the platform account with a split `fixedValue` 6,00 to the driver's `walletId`. B2: create the same charge with the driver's API key and a split `fixedValue` 1,50 to the platform.
4. Pay both in the sandbox and record: the receiver name on the Pix payload and receipt, the net in each account, the fee deducted and from whom, the webhooks (`PAYMENT_RECEIVED`, `PAYMENT_SPLIT_DONE`).
5. Refund in full and in part, before and after a withdrawal from the driver's subaccount to an outside key; record what is reversed and from whom.
6. Write the results into this section and close the matching unverified items.
Repeat steps 3–5 in Efí homologation if the owner opens an Efí account, because Efí is the production candidate and its refund rule differs.

### 9.11 Unverified items in this section

*Closed by the second pass (9.13, 9.15): Woovi subaccount onboarding and withdrawal, Asaas's Pix price, the official text of Resolução Conjunta 16/2025. What that pass left open is in 9.19.*

Pix with Mercado Pago's marketplace split; Woovi subaccount KYC, withdrawal and refunds; Pagar.me, Stark Bank, iugu and Transfeera prices, KYC and refunds; Asaas's current Pix price (two pages disagree) and the refund outcome after a withdrawal; Efí's driver account KYC and time; whether the Asaas sandbox needs a real CNPJ; the official text of Resolução Conjunta 16/2025 and Res. BCB 522/2025; e-Financeira thresholds under IN 2.278/2025; how BlaBlaCar collects in Brazil today.
