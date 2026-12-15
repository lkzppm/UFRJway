> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §9 (9.15–9.20). The report's date, scope and labels (such as **unverified**) are set at the top of that file; this section was added on 2026-12-02.
> Sources: inline links; the list for this section is in [sources.md, Section 9 – Split payment](sources.md#section-9--split-payment-2026-12-02).

§9 continued: regulation re-read, what others do, revised options and recommendation after the second pass.

### 9.15 Regulation, re-read in the official texts

- **Accounts used for third parties ("contas-bolsão").** [Res. BCB 518](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=518) (payment accounts) and [Res. CMN 5.261](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=5261) (deposit accounts), both of 3 Nov 2025 and in force since 1 Dec 2025, say institutions "devem encerrar" an account whose holder provides payment services "sem a devida previsão legal". That includes "a utilização, pelo cliente titular, dos recursos mantidos em contas de pagamento para pagamentos, recebimentos ou compensação de obrigações em nome de terceiros, que possa permitir a ocultação ou a substituição de obrigações financeiras desses terceiros e inviabilizar sua identificação". Each institution applies "critérios próprios".
  - Receiving passengers' contributions and paying drivers is receiving and paying for third parties. Whether it is the forbidden kind depends on the identification clause, and the PSP is the one that decides.
  - Inference: families 2 and 3 carry the risk that the PSP closes the account. The risk is lower in a product the PSP sells for this purpose, where every recipient key is declared to it (Woovi subaccounts, Transfeera split), than in a plain bank account driven by API (Inter), and lower with immediate payouts than with held balances. Lawyer question (Q24).
- **BaaS.** [Resolução Conjunta 16](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20Conjunta&numero=16) of 28 Nov 2025, official text, art. 8: the contract must carry "a vedação à entidade tomadora de serviços de BaaS de realizar transações de pagamento, recebimentos e depósitos em conta própria de valores relacionados a serviços prestados pela instituição prestadora de serviços de BaaS aos clientes". Asaas says the classic white-label model "não é mais permitido" ([Asaas](https://blog.asaas.com/whitelabel/)). This closes the unverified item of 9.5. It applies to family 1 when UFRJway opens the driver accounts (Asaas subaccounts, Efí account opening). A driver who gives only a key is not a client of the PSP, so the BaaS rule is not the issue in families 2 to 4.
- **Pix rules.** Art. 90-A of the Pix Regulation (Res. BCB 269/2022) stops participants from serving a third party that holds transactional accounts and offers Pix without being a participant ([Finsiders](https://finsidersbrasil.com.br/opinioes-e-artigos-fintechs/o-que-muda-na-pratica-com-as-novas-regras-para-o-arranjo-pix/), **secondary**). In the [Fórum Pix of 16 Feb 2023](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Forum_Pix_Plenaria/20230216-Forum_Pix.pdf) the BCB drew the "marketplace doméstico" case, in which the marketplace is the receiving user and "envia recursos em outro momento para usuário recebedor por meio do Pix ou de qualquer outro arranjo", among models that still needed treatment in the Regulation. No later rule on it was found, including in [Voto 105/2026](https://www.mobiletime.com.br/wp-content/uploads/2026/09/Voto_do_BC_105_2026.pdf) of 17 Sep 2026. As far as found, the Pix rules neither allow nor forbid the receive-and-forward marketplace by name.
- **Held balances.** A driver "wallet" that accumulates until withdrawal looks like a prepaid payment account managed for an end user, the emissor de moeda eletrônica activity of Res. BCB 80 (9.5). Paying out at once avoids keeping balances; weekly batches do not (inference; lawyer).
- **A source to discard.** A law-course blog says "Resoluções BCB 552 e 553" created a regulated class of split platforms ("PSAVs") ([Legale](https://legale.com.br/blog/plataformas-separacao-valores-conformidade-riscos/)). The official texts of both, dated 3 Mar 2026, only extend existing rules to virtual-asset service providers. No such class exists in them.

### 9.16 What others do in Brazil

- **BlaBlaCar charges only its fee online.** Company reply of 5 Aug 2023: "o pagamento da taxa de serviço é feito apenas dentro da plataforma da BlaBlaCar [...] Já o pagamento da contribuição da carona permanece como antes, sendo feito diretamente ao condutor no momento da viagem" ([Reclame Aqui](https://www.reclameaqui.com.br/bla-bla-car/taxa-de-reserva_iNQMNqpoykykjySP/)). The terms keep both models open ("o Passageiro paga online o valor da Contribuição ao Custo e/ou da Taxa de Serviço", [terms](https://blog.blablacar.com.br/about-us/terms-and-conditions)). A competitor that read BlaBlaCar's Brazilian pricing page in Oct 2026 reports the same split: fee online, contribution straight to the driver (**secondary**). The company that holds the whole payment in Europe (9.7) uses option D in Brazil. This narrows the unverified item of 9.7.
- **VaiJunto collects everything.** A Brazilian carpool site: the passenger pays the whole amount by Pix on the site; "O valor fica protegido pela plataforma e só é liberado ao motorista depois que a viagem termina"; the driver "recebe 100% do valor que anunciou por lugar" into a wallet and asks for the payout; the chat opens once the booking is accepted and paid ([VaiJunto, 19 Oct 2026](https://vaijunto.com/blog/pagamento-na-carona), its own blog). A live precedent for collecting with custody. It is not in spec 03.
- **Waze Carpool** (Brazil, closed in 2022) charged a card in the app and paid drivers' bank accounts (search excerpt, **secondary**).
- No enforcement against either payment model was found. That is not clearance.

### 9.17 Options, revised

Two rows join the table of 9.9:

| | C2. One charge, the PSP forwards the contribution to the driver's key (family 2 or 3) | E. Two Pix started in the app through Open Finance (family 4) |
|---|---|---|
| Who holds the money | UFRJway's account at the PSP, until the payout | Nobody; the contribution never touches UFRJway |
| Rules 1 and 2 | Reversed, as in C | Kept as written: the driver receives 100% from the passenger, the fee is a separate Pix to UFRJway |
| Legal risk | As C: the receipt names UFRJway (9.7); account-closure rule (9.15); custody if payouts wait | As D, plus what the lawyer says about starting the P2P Pix from the app |
| Driver friction | Pix key only | Pix key only |
| Passenger friction | One Pix | Links the bank once, then two biometric confirmations |
| Seat confirmed when | The charge is paid | The initiator reports both Pix paid |
| Cost | 9.14 | Unknown |
| Must exist first | CNPJ; Q24 in writing; refund policy; immediate payout | CNPJ; an initiator that accepts a third-party key; price; bank coverage |

What changed since 9.10: driver onboarding no longer argues against the split, because families 2 to 4 need only a key. What remains: the legal line (9.7), the account-closure rule, custody when payouts are not immediate, refunds and cost.

### 9.18 Recommendation after the second pass

1. Pilot: unchanged (A, fee off).
2. Test **E** first, in Efí's homologation. If Efí accepts a driver's key as favorecido at a price near its Pix tariff, E gives the owner's goal (pay in the app, contacts only after payment) without reversing a rule.
3. If E fails, build **D** when the fee is switched on. It is what BlaBlaCar does in Brazil.
4. **C2** only after Q24 is answered in writing. Then: fixed split equal to the capped contribution, PSP cost borne by UFRJway, payout at once. Compare Efí receive-and-forward (≈R$0,09), Woovi (packaged, R$0,63 to R$1,50) and a Transfeera quote. Asaas does not fit at standard prices.
5. Every route except A needs a company with a CNPJ (Q25).

Experiments, no real money (they replace the list of 9.10):
- Efí homologation: start a Pix to a third-party key through the Open Finance API; link an account for biometrics; make two payments in a row; record receipts and webhooks.
- Woovi sandbox: create a subaccount from a key, charge R$7,50 with a R$6,00 split, withdraw, refund before and after the withdrawal; record the receiver name in the payload.
- Ask in writing: Efí (price per initiation; third-party favorecido), Transfeera (prices), Woovi (tariff of a subaccount withdrawal; how it applies Res. BCB 518 to subaccounts), Stark Bank (payout tariff).

### 9.19 Unverified items added by this pass

Woovi's tariff on subaccount withdrawals and its sandbox signup; Transfeera, Belvo and Efí Open Finance prices; whether Efí lets the favorecido be a third party; Stark Bank's payout tariff and its account requirements; Inter's API tariffs and whether its terms allow forwarding third-party money; Pix in Mercado Pago's marketplace split (vendor claim only); the current text of art. 90-A of the Pix Regulation; BlaBlaCar's Brazilian pricing page (read through a competitor); whether two Open Finance payments can share one confirmation.

### 9.20 Owner's constraint: the passenger pays once (2026-12-02)

After the second pass the owner stated the goal: "o usuário pagar uma vez só e tanto a UFRJway quanto o motorista receberem". One payment rules out D and E, which are two Pix. What remains is one charge with a split between accounts (B1) or with a forward to the driver's key (C2).

Preferred design under that constraint. It is a proposal: rules 1 and 2 stay in force until Q24 and Q25 are answered.
- **One charge.** Contribution plus flat fee, itemised, issued by UFRJway's account at Efí. The paid charge confirms the seat (spec 13 §6.3) and opens contacts.
- **Fixed forward to the driver's key.** The contribution leaves by Efí's Pix send API as a fixed amount. UFRJway bears the 1,19% (≈R$0,09), so the driver receives exactly the capped contribution.
- **Payout after the ride, not at payment.** The contribution is sent once the ride is completed (`complete_ride` or the automatic completion, spec 13 §6) and a short window passes with no complaint from the passenger. The owner expects this timing (2026-12-02). A cancellation, or a driver who does not show up, is then a plain refund of the charge, with nothing to recover from a driver. BlaBlaCar in Europe waits 1 hour after the trip (9.7) and VaiJunto 30 minutes after arrival (9.16). The price is a hold from payment until after the ride, hours to a few days in UFRJway's account, which is question (k) of Q24. If the lawyer rejects any hold, pay out at payment and treat a cancellation as an amount the driver owes. A way for the passenger to contest inside the window does not exist yet (today only the driver marks a no-show).
- **Drivers with an Efí account** can be paid by Efí's own split, with no hold in UFRJway's account.
- **Precondition at Efí.** The Pix send endpoint (`PUT /v3/gn/pix/:idEnvio`) comes with a pre-approved daily limit of R$1,00 on an Efí Empresas account (R$0,30 on Efí Pro), and only an Efí Empresas account can ask for more ([envio](https://dev.efipay.com.br/docs/api-pix/envio-pagamento-pix/)). So Efí has to approve the use before the forward works in production; that request is also where Efí applies its own criteria under Res. BCB 518 (9.15).
- **Why Efí:** lowest cost for these tickets (9.14); one provider for the charge, the send, the split and the Open Finance API; a homologation environment. Ask Transfeera for a quote, because its split to a key is this same design sold as a product, with the recipient declared in the charge.
