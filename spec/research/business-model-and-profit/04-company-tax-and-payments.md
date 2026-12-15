> Research › [UFRJway Can Profit by Charging Passengers, Not Drivers](../business-model-and-profit.md) › §4. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the full list is [sources.md](sources.md).

## 4. Company, tax and payment setup: a Simples ME, a percent-only PSP, national NFS-e

### 4.1 Entity

MEI is out: it allows no partners, a revenue cap of **R$81,000** (the R$110,000 for 2027 and R$140,000 for 2028 on the government page are a proposal, PLP 186/2026), and software and platform CNAEs are not on the MEI list as far as checked ([gov.br MEMP](https://www.gov.br/memp/pt-br/teto-do-mei); [Contabilizei](https://www.contabilizei.com.br/contabilidade-online/atividades-excluidas-do-mei/), secondary). An **Empresa Júnior** is legally a non-profit association whose income "deverá ser revertida exclusivamente para o incremento das atividades-fim" and which may not raise funds for its members ([Lei 13.267/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/lei/l13267.htm)), so it cannot be the profit-distributing company; whether a non-student non-profit association could fund a spin-off was not researched. The practical vehicle is a **Simples Nacional ME as an LTDA or SLU**, optionally opened through **Inova Simples** (art. 65-A, LC 123/2006), which gives a fast CNPJ but limits experimental sales to the MEI ceiling, so it is a pilot-stage on-ramp that must convert to a regular ME as revenue grows (conversion mechanics not verified) ([Planalto, LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm)). The FAPERJ Centelha edital admits Inova Simples companies with a CINOVA certificate and bars MEI and sole proprietors ([FAPERJ Edital 12/2026](https://faperj.br/rp/downloads/Edital_FAPERJ_N%C2%BA_12_2026_Programa_CENTELHA_3_16_jun_2026.pdf)).

### 4.2 Tax

With no payroll the Fator R is zero, so the platform fee (Rio ISS item 10.02.02.002, "intermediação peer-to-peer exclusivamente via internet", 5%, or software licence item 1.05, 5%, per an aggregator, secondary) lands in **Simples Annex V, first band 15.5%**; reaching Annex III (6%) requires payroll of at least 28% of trailing revenue ([Planalto, LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm); [Buscador NCM, ISS Rio](https://buscadorncm.com.br/iss/rj/rio-de-janeiro), secondary). The ISS is inside the DAS, so the Rio rate does not add to it. The notes did not retrieve the statutory band tables; for revenue above R$180,000 this report uses effective Annex V rates computed from nominal bands and deductions I know from background knowledge (about 17% at R$403k, about 19% at R$1.3M); these are **unverified** and the accountant must confirm them. Rio moved to the **national NFS-e on 1 Jan 2026** (Decreto Rio 56.921/2025) ([Nota Gateway](https://notagateway.com.br/blog/emissao-de-nfs-e-no-rio-de-janeiro-rj-passa-a-ser-exclusivamente-no-padrao-nacional-a-partir-de-1o-de-janeiro-de-2026/), secondary), and IBS/CBS fields become mandatory on the NFS-e for Simples companies from **1 Jan 2027** (Ato Conjunto RFB/CGIBS 4/2026, secondary). No source confirms that Rio allows one consolidated monthly NFS-e for many R$1.50 fees; São Paulo accepts monthly issuance for continuous services, but that does not bind Rio. The plan must assume one automated NFS-e per fee or per pass, and the pass sharply reduces document count. LC 214/2025 art. 22 makes digital platforms jointly liable for IBS/CBS on intermediated operations only when they fail information duties or a contribuinte supplier fails to issue an invoice; whether cost-sharing drivers are contribuintes is unsettled, so **reporting exposure is the open point** ([Planalto, LC 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm); [EY, Jul 2026](https://www.ey.com/pt_br/newsroom/2026/07/obrigacoes-plataformas-digitais-contexto-ibs-cbs), secondary). Not holding the driver's money keeps UFRJway out of split-payment mechanics.

### 4.3 Payments

Only a percentage-only Pix tariff works for a R$1-2 charge. Net received per charge (published fees, snapshot 19 Nov 2026):

| PSP / tariff | R$1.00 | R$1.50 | R$2.00 | R$9.90 pass |
|---|---|---|---|---|
| Mercado Pago 0.99% | 0.990 | 1.485 | 1.980 | 9.802 |
| Efí 1.19% | 0.988 | 1.482 | 1.976 | 9.782 |
| Stripe Brazil 1.19% | 0.988 | 1.482 | 1.976 | 9.782 |
| Woovi 0.80% (minimum R$0.50) | 0.500 | 1.000 | 1.500 | 9.400 |
| Woovi fixed R$0.85 | 0.150 | 0.650 | 1.150 | 9.050 |
| Asaas R$1.99 flat (blog, updated 23 Apr 2026; first three months R$0.99) | 0.000 | 0.000 | 0.010 | 7.910 |
| Efí Pix Automático R$3.50 per settled Pix | 0.000 | 0.000 | 0.000 | 6.400 |

Sources: [Efí](https://sejaefi.com.br/tarifas), [Mercado Pago](https://www.mercadopago.com.br/ferramentas-para-vender/check-out), [Stripe BR](https://stripe.com/en-br/pricing), [Woovi](https://woovi.com/en/pricing), [Asaas blog](https://blog.asaas.com/taxas-asaas/). PagBank, Pagar.me, iugu and Inter PJ API prices rest on secondary or unverified sources; free-API claims for Sicoob, C6 and Inter come from user comments (2024-Aug 2025) and are leads to verify, not facts. The PSP drag is therefore about 1% of the fee; the real drags are the DAS (15.5% and rising) and the accountant. **Pix Automático** is available only to receivers with a CNPJ and is priced per settled Pix at Efí, so a pass should be a one-off dynamic Pix each month, not an automatic debit ([BCB Guia Pix Automático](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/automatico/guia_pix_automatico.pdf)). A company that receives only its own fee through a licensed PSP is a merchant, not a payment institution; collecting and splitting the driver's money would need a licensed split product or an authorisation, and the authorisation thresholds quoted in the repo (R$500M and so on) were **revoked by Res. BCB 494/2025**, so they must be removed from the spec ([Legisweb, Res. BCB 80 copy](https://www.legisweb.com.br/legislacao/?id=411674); [Capital Aberto](https://capitalaberto.com.br/regulacao/legislacao-mercados/2025/12/mudancas-estruturais-no-regime-de-autorizacao-de-instituicoes-de-pagamento-as-resolucoes-494-e-495-do-banco-central), secondary).

**App stores.** Apple 3.1.3(e) and Google Play's Payments policy exempt payments for physical services consumed outside the app, and Google names "transportation services", so a per-ride booking fee can be collected by Pix without In-App Purchase ([Apple guidelines](https://developer.apple.com/app-store/review/guidelines/); [Google Play Payments policy](https://support.google.com/googleplay/android-developer/answer/9858738)). The risk is a subscription that unlocks app features (Apple 3.1.1; Google lists "service upgrades" subscriptions). The CADE settlement in Brazil (Apple announcement 18 Jun 2026) covers digital goods and does not help; no store text names a "platform fee" or a "pass to book rides", so describe both in review notes as booking fees for specific real-world rides ([MJ Tsai summary](https://mjtsai.com/blog/?p=50554), secondary).

### 4.4 Setup costs

| Item | Figure | Source / label |
|---|---|---|
| Registry (SLU at JUCERJA) | about R$650 | Rio accountant quote, undated, **secondary**; JUCERJA's 2026 price table is an interactive calculator |
| e-CNPJ plus partner digital signature | about R$250 + R$150 | same quote, **secondary** |
| Inova Simples opening | R$0 in 2022 government material; R$200-800 in a 2026 guide | **secondary, conflicting** |
| Accountant | **R$225/month** (Contabilizei Padrão) to **R$259/month** (Agilize Basic), DAS on top; opening free only with a 12-month minimum term | vendor pricing pages, undated |
| Legal review (Q11/Q6) | no source; placeholder R$5,000-10,000 one-off | **assumption**, get quotes |
| NFS-e automation | not priced in the notes; ask the accountant whether unlimited NFS-e is included | gap |

One-off registry and certificate costs are therefore about **R$1,050**, and monthly fixed compliance about R$259 plus R$25 of certificate amortisation (used in §7).

---
