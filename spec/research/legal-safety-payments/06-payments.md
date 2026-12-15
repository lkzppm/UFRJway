> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §6. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the list for this section is in [sources.md, Section 6 – Payments / tax](sources.md#section-6--payments--tax).

## 6. Payments

### 6.1 Pix is the norm; showing a Pix key/"copia e cola" does not make you a payment institution

- **Lei 12.865/2013 art. 6** defines *arranjo de pagamento*, *instituição de pagamento* (IP) and *conta de pagamento*; only entities that **manage payment accounts, issue e-money, acquire merchants or initiate transactions** are IPs. Authorization (Resolução BCB 80/2021) is required by modality and above thresholds (e.g., R$ 500 M/12 months for acquirers; R$ 300 M or R$ 30 M in prepaid balances for e-money issuers, 2024 figures declining to 2028). A platform that merely **displays the driver's Pix key / generates a Pix copia-e-cola string (EMV BR Code) that the passenger pays from their own bank app** never touches funds and is **not** an IP. ([Levy & Salomão](https://www.levysalomao.com.br/publicacoes/artigo/instituicoes-de-pagamento-quando-pedir-autorizacao), [Silva Lopes](https://silvalopes.adv.br/instituicao-de-pagamento-o-que-e-modalidades-e-pedido-de-autorizacao/), [Resolução BCB 80](https://www.legisweb.com.br/legislacao/?id=411674), [Nubank – copia e cola](https://blog.nubank.com.br/pix-copia-e-cola/))
- **Where the line is:** if the app **collects money from passengers and later pays drivers** (escrow/wallet), it is managing payment accounts/e-money → needs an authorized IP behind it (or becomes a *subcredenciador/facilitador*, which today is not itself authorized but must operate under an acquirer and settle via the CIP/registration rules; BCB has floated forcing large ones to become acquirers). ([Migalhas – subcredenciador](https://www.migalhas.com.br/depeso/277839/banco-central-disciplina-a-figura-do-subcredenciador), [Adiq/BS2](https://www.bs2pay.com.br/blog/responsabilidades-legais-e-regulatorias-dos-subcredenciadores/))
- **MVP recommendation:** off-platform Pix. Driver registers a Pix key (hash it, show only at trip confirmation), app generates a **static BR Code / copia-e-cola** with the computed share and a txid, passenger pays in their bank; passenger marks "paguei", driver marks "recebi". Zero BCB exposure, zero fees, and it keeps the "money goes to the driver, not the platform" fact the TJRJ judge relied on.

### 6.2 If in-app split payments are wanted later

| Provider | Model | Notes |
|---|---|---|
| **Mercado Pago (Marketplace / split)** | Sellers (drivers) need MP accounts linked by OAuth; platform commission deducted after MP fee; Pix, cards, boleto. | Pix fee around 0.99% (**unverified**, varies). ([MP split](https://www.mercadopago.com.br/blog/split-pagamento-complexo-marketplace)) |
| **Asaas** | Parent account + subaccounts; split instant on Pix; card D+30 | Regulated as IP; requires KYC of each driver subaccount. ([Asaas split](https://blog.asaas.com/split-de-pagamento/), [Asaas API](https://blog.asaas.com/qual-api-oferece-split-de-pagamentos/)) |
| **Pagar.me** | Recipients + split rules; Pix and cards | Enterprise onboarding. ([Transfeera comparison](https://transfeera.com/blog/split-de-pagamentos-marketplace/)) |
| **Stripe Connect** | Stripe Brasil is a licensed IP/acquirer; Connect available for BR platforms; Pix supported as payment method; payouts to BR bank accounts | Check BR-specific Connect pricing. ([Stripe Connect BR](https://stripe.com/en-br/connect), [Stripe pricing](https://stripe.com/connect/pricing)) |
| Market reference 2026 | Pix ~1% at gateways; PagSeguro offers free Pix receipt in some plans | ([FWC comparativo 2026](https://fwctecnologia.com/en/blog/post/payment-gateways-brazil-comparison-2026), [Mind Group 2026](https://mindconsulting.com.br/2026/07/gateways-pagamento-online-brasil-comparativo-2026/)) |

Caveat: once drivers become "sellers" with KYC'd subaccounts and the platform takes a commission, the whole arrangement looks more like remunerated transport (see §1.4 item 4) and the driver's receipts become traceable "revenue".

### 6.3 Tax implications for drivers

- Reimbursement of actual, documented, proportionally shared expenses is **not income** (Receita Federal guidance on rateio de despesas — developed for companies, applied by analogy to individuals; **unverified** for IRPF specifically). Habitual, organized activity with net gain is taxable (carnê-leão; the 2025+ rule lets app drivers presume 40% cost deduction — that regime is for *remunerated* drivers). ([ABRAS – RFB rateio](https://www.abras.com.br/clipping/juridico/81257/receita-federal-esclarece-rateio-de-despesas), [APET](https://apet.org.br/artigos/rateio-de-despesas-e-a-tributacao/), [Jovem Pan – IR 2026 motoristas](https://jovempan.com.br/noticias/economia/tudo-sobre-como-declarar-rendimentos-de-uber-e-99-no-imposto-de-renda-2026-e-deduzir-despesas.html))
- **Reforma tributária (IBS/CBS)**: test phase 2026, ramp 2027–2032; commentators expect platforms to be pulled into reporting of intermediated services and habitual BlaBlaCar-style drivers to be pushed to MEI + NFS-e. Occasional cost-sharers are expected to stay out of scope. ([Nota Gateway](https://notagateway.com.br/blog/blablacar-e-impostos-quando-a-carona-passa-a-ser-considerada-prestacao-de-servico/), [FDR](https://fdr.com.br/2026/02/28/quem-oferece-carona-pelo-blablacar-tera-que-emitir-nota-fiscal-e-pagar-imposto/))
- Product implication: keep per-driver volume modest, keep the cost calculator auditable, and show a yearly "resumo de rateio" so drivers can document non-income.

---
