> Research › [UFRJ Carpooling App – Background Research](../ufrj-ecosystem.md) › Key implications. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline (the "Source:" lines and links); the full list is [sources.md](sources.md).

## Key implications for the product spec (synthesis)

1. **Email verification is feasible but weak.** Every student can create `name.surname@ufrj.br`, but it is a forwarder; verification must be inbound (send a code), and the address does not prove *current* enrollment. Accept `@ufrj.br` and `*.ufrj.br` (bolsista, poli, coppe, macae, dcc…).
2. **Stronger options require UFRJ sponsorship:** CAS (`novocas.tic.ufrj.br`) + SIGA lookup exactly as Caronaê did (needs TIC partnership), or CAFe/SAML (needs an institution to file the SP request and sign the SP privacy term; attributes like `brEduAffiliationType=student` exist in the schema but UFRJ's release policy is unverified). No OIDC/gov.br path.
3. **Secondary proofs:** SIGA/Portal declarations with authentication codes checkable at gnosys.ufrj.br; digital carteirinha in the Portal Aluno app.
4. **Demand is well documented:** ~80–120k people/day at Fundão; >1/3 of students live outside Rio city; night bus service irregular after 20h; recurring Maré operations closing Linha Amarela/Vermelha; university buses stop during breaks and Intercampi has only a handful of departures; Baixada/Niterói/Caxias/Xerém corridors have organic carpool demand (petition 416T/417T, Niterói groups).
5. **Caronaê is the incumbent:** >70k rides, GPL code, dormant since 2020, DCC-IM relaunch in progress (site work Dec 2025, Parque Tecnológico grant). Decide early: build on/partner with it, or differentiate (e.g. intercampus + Baixada corridors, gender-safety features, Jaé/BU integration, schedule around Intercampi gaps).

---
