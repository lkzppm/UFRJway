> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §9 (9.12–9.14). The report's date, scope and labels (such as **unverified**) are set at the top of that file; this section was added on 2026-12-02.
> Sources: inline links; the list for this section is in [sources.md, Section 9 – Split payment](sources.md#section-9--split-payment-2026-12-02).

§9 continued: second pass, made the same day after the owner challenged 9.2 ("there must be a gateway or proxy that does this split; could Asaas do it?"). Provider pages were read again in their own documentation.

### 9.12 Does a gateway pay the driver's own Pix key? Yes

The reading under the table of 9.2 was too narrow. Four families exist:

| Family | How the driver's share arrives | What the driver registers | Who holds the money in between | Providers |
|---|---|---|---|---|
| 1. Split between accounts of one PSP | Internal transfer at the moment of payment | An account or subaccount at that PSP (ID document, selfie) | The PSP, in the driver's own account | Asaas, Efí, Mercado Pago, PagBank, Pagar.me (recipient plus KYC link) |
| 2. Split to a Pix key or outside bank account | The whole Pix lands in the platform's account at the PSP, which then sends a second Pix to the driver | A Pix key (Woovi, Transfeera) or bank details (Stark Bank) | The platform's account at the PSP, seconds to days | Woovi, Transfeera, Stark Bank |
| 3. Receive, then forward by API | The platform's webhook orders a Pix to the driver's key | A Pix key | The platform's own account | Asaas transfers, Efí, Banco Inter, any bank with a Pix API |
| 4. Open Finance payment initiation | The app starts a Pix from the passenger's bank straight to the driver's key, and a second one for the fee | A Pix key | Nobody: bank to bank | Efí, Pluggy, Belvo |

9.1 still holds: on the Pix rail one payment has one receiver. In families 2 and 3 the passenger's receipt names UFRJway and the driver gets a second Pix from UFRJway's account. Family 4 is two Pix.

### 9.13 Provider facts (read 2026-12-02)

- **Asaas.**
  - Split goes only to Asaas accounts: "cada recebedor deve possuir uma conta Asaas", identified by `walletId`; it runs at receipt, no future date ([split](https://docs.asaas.com/docs/split-de-pagamentos), [FAQ](https://docs.asaas.com/docs/faq-do-split)).
  - A driver account can be opened by API as a subaccount. The parent must be a CNPJ ("Contas de pessoa física (CPF) não podem criar subcontas"); the owner sends ID and selfie through an `onboardingUrl`; the first 60 days allow 10 subaccounts and R$2.000 per subaccount until a "homologação regulatória"; Asaas's brand must be shown to the end client ([subcontas](https://docs.asaas.com/docs/criacao-de-subcontas), [período de avaliação](https://docs.asaas.com/docs/faq-periodo-de-avaliacao), [aprovação](https://docs.asaas.com/docs/detalhamento-do-fluxo-de-aprovação-de-subcontas)).
  - Without subaccounts, the platform's own account can pay any key: `POST /v3/transfers` with `pixAddressKey` ([transferências](https://docs.asaas.com/docs/transferencia-para-contas-de-outra-instituicao-pix-ted)). That is family 3.
  - Price: R$1,99 per Pix received (R$0,99 in the first three months); a company has 30 free transfers a month, then R$2,00 each ([pix-asaas](https://www.asaas.com/pix-asaas)). Standard prices; a contract may differ. This settles the conflict noted in 9.2.
  - So Asaas can do it in two ways, but at standard prices the PSP cost of a R$7,50 charge is higher than the R$1,50 fee.
- **Woovi (OpenPix).**
  - Split type `SPLIT_SUB_ACCOUNT`: "Sub contas são contas virtuais representadas por uma chave pix"; "Cada subconta só precisa de uma chave pix única para ser aberta, de qualquer tipo"; the key "não precisa ser necessariamente atrelada a uma conta da woovi" and is checked in the DICT ([split intro](https://developers.woovi.com/docs/splits/split-introduction), [criar subconta](https://developers.woovi.com/docs/subaccount/how-to-create-a-subbaccount)).
  - Split amounts are fixed values per charge. "Transações de split para sub contas são transações virtuais": the money stays in the main account until `POST /api/v1/subaccount/{pixKey}/withdraw` sends it to that key ([split para subconta](https://developers.woovi.com/docs/subaccount/how-to-create-charge-with-split-to-subbaccount-using-api), [saque](https://developers.woovi.com/docs/subaccount/how-to-withdraw-from-subaccount-using-api)).
  - The main account is a company account (CNPJ); the Split and Subconta features are switched on by support.
  - Price: 0,80% per Pix received, minimum R$0,50 (or R$0,85 fixed); split free; withdrawal R$1,00 when under R$500 ([pricing](https://woovi.com/pricing)). Whether a subaccount withdrawal pays that tariff is **unverified**.
  - This corrects the Woovi row of 9.2: no driver account and no KYC, only a valid key.
- **Transfeera** (authorised payment institution). The immediate-charge endpoint takes `split_payment[]` with `mode` (FIXADO or PERCENTUAL), `amount`, `destination_bank_account.pix_key` and a payout date ([API](https://docs.transfeera.dev/reference/post_pix-qrcode-collection-immediate)). "Não é necessário que o recebedor tenha conta na Transfeera"; the value goes first to the key of the QR Code and is "posteriormente repassado" ([split](https://transfeera.com/solucoes/split-de-pagamentos/)). Prices are not public; split exists on the plan without a minimum ([planos](https://transfeera.com/planos-e-precos/)).
- **Stark Bank.** Public prices: Pix invoice R$0,15 + R$0,50, split 0,20% of volume, Pix transfer R$0,50 ([pricing](https://starkbank.com/pricing)). Receivers are any bank account (9.2). Whether each payout also pays the transfer tariff is **unverified**.
- **Efí.**
  - Split "só pode ser realizado entre contas Efí". An account-opening API starts a simplified account for an individual (CPF, name, birth date, mother's name, phone, address); it "é restrita e requer uma avaliação" ([split](https://dev.efipay.com.br/docs/api-pix/split-de-pagamento-pix/), [abertura de contas](https://dev.efipay.com.br/docs/api-abertura-de-contas/cadastro-simplificado)).
  - As initiator (family 4): `POST /v1/pagamentos/pix` takes the payer (CPF and bank) and a `favorecido` given as bank account or `chave`; "Pagamentos por Biometria" link the payer's account once and later payments are confirmed with the phone's biometrics ([imediatos](https://dev.efipay.com.br/docs/api-open-finance/pagamentos-imediatos), [biometria](https://dev.efipay.com.br/docs/api-open-finance/pagamentos-por-biometria)). Needs an Efí Empresas account. The price per initiation, and whether the favorecido may be a third party such as a driver, are **unverified**.
- **Pagar.me.** Recipient with an account at any bank plus a KYC "prova de vida" link ([recebedores](https://docs.pagar.me/docs/recebedores-2), [KYC](https://docs.pagar.me/reference/criar-link-recebedor)). Family 1 in practice.
- **PagBank.** Split covers "boleto, cartão de crédito e Pix"; receivers are PagBank accounts ([divisão](https://developer.pagbank.com.br/reference/como-utilizar-a-divisao-de-pagamento)).
- **Mercado Pago.** Its own marketing says the marketplace split accepts Pix; the developer page could not be read (**secondary**). Seller's own account, linked by OAuth.
- **Banco Inter.** Company and MEI account free, "Transações via pix gratuitas"; the API has immediate Pix charges with webhook and "Pix Pagamento" by key ([APIs](https://blog.inter.co/apis-do-inter)). API tariffs **unverified**.
- **Other initiators.** Pluggy: payments from R$500 a month, recipient is any bank account ([pricing](https://www.pluggy.ai/pricing), [docs](https://docs.pluggy.ai/en/docs/payments/overview)). Belvo: price on proposal (**secondary**).

### 9.14 Cost of one R$6,00 ride with the R$1,50 fee, by route

| Route | PSP cost per ride | UFRJway keeps (before tax) | Driver registers |
|---|---|---|---|
| Fee-only charge (option D), Efí | ≈R$0,02 | ≈R$1,48 | Pix key, as today |
| Receive and forward, Inter | ≈R$0 (**unverified**) | ≈R$1,50 | Pix key |
| Receive and forward, Efí | ≈R$0,09 | ≈R$1,41 | Pix key |
| Efí split to the driver's Efí account | ≈R$0,09 | ≈R$1,41 | Efí account |
| Woovi subaccount, one withdrawal a week (8 seats) | R$0,50 + R$1,00 ÷ 8 ≈ R$0,63 | ≈R$0,87 | Pix key |
| Stark Bank split | ≈R$0,67 (R$1,17 if the payout pays the transfer tariff) | ≈R$0,83 (R$0,33) | Bank details |
| Woovi subaccount, withdrawal after every ride | R$1,50 | R$0 | Pix key |
| Asaas, receive and forward | R$1,99, plus R$2,00 after 30 transfers a month | negative | Pix key |
| Transfeera split; Open Finance initiation | not public (Pluggy: from R$500 a month) | unknown | Pix key |

The cheap routes are the ones UFRJway builds itself on a percent tariff. A packaged split to a key costs between a third and all of the fee at this ticket. Paying drivers weekly lowers the cost but means UFRJway holds their money for days (9.15).
