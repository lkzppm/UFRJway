> Research › [UFRJ Carpooling App – Background Research](../ufrj-ecosystem.md) › §2. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline (the "Source:" lines and links); the full list is [sources.md](sources.md).

## 2. Federated login (CAFe / RNP, eduGAIN, gov.br)

### 2.1 What CAFe is and UFRJ's membership

- CAFe (Comunidade Acadêmica Federada) is RNP's SAML identity federation; single account, SSO across member institutions. Source: https://www.rnp.br/servicos/gestores-de-ti/hospedagem-e-armazenamento/cafe , https://www.pop-am.rnp.br/servicos/servicos-avancados/cafe
- UFRJ is a CAFe member (IdP). Students, professors and staff use it mainly for the CAPES journals portal. Sources: https://ippmg.ufrj.br/wp-content/uploads/2023/02/tutorial_correto.pdf , https://biblioteca.cfch.ufrj.br/index.php/23-artigos-em-destaque/93-acesso-ao-cafe , https://letras.biblioteca.ufrj.br/novo-acesso-remoto-ao-portal-capes-via-cafe-comunidade-academica-federada/
- CAFe has been part of **eduGAIN since December 2012**. Source: https://www.rnp.br/servicos/gestores-de-ti/hospedagem-e-armazenamento/cafe (RNP page; also stated on https://ifrs.edu.br/tecnologia-da-informacao/servicos/federacao-cafe/)

### 2.2 Becoming a Service Provider (SP)

- Two ways to join CAFe: as Identity Provider or as Service Provider. SP adhesion "can happen as a result of prospecting by RNP's Service Management, as a suggestion of the Technical Committee on Identity Management, by indication of the Advisory Committee, or through a proposal by the service provider itself". Source: https://www.pop-am.rnp.br/servicos/servicos-avancados/cafe
- The CAFe policy says membership applies to Brazilian teaching and research institutions; the request "must be made by the person who will be the local responsible for service management at the client institution", designated by an official institutional document; the institution must document its credential-issuance process and have technical/human resources. An SP must submit the **"Termo de privacidade do Provedor de Serviço (SP)"** to RNP for approval. Sources: https://ajuda.rnp.br/cafe/cafe/politicas-do-servico/politica-da-comunidade-academica-federada-cafe.md , https://ajuda.rnp.br/cafe/cafe/politicas-do-servico/termo-de-privacidade-do-provedor-de-servico-sp.md , https://ajuda.rnp.br/cafe/politicas-do-servico
- **Practical implication:** a student-built app cannot register itself as an SP; the request must come through an institution (i.e. UFRJ/TIC would have to sponsor it as "the SP's institution"). Private companies/startups are not explicitly addressed in the public policy pages (**unverified** whether RNP accepts non-client companies; no pricing published). Source: https://ajuda.rnp.br/cafe/llms-full.txt (summary: "Costs: not disclosed", "OIDC: not mentioned; only SAML2 Shibboleth")
- Technical stack is **SAML 2 / Shibboleth SP 3.4** (installation guide), with SP key/certificate generation and metadata submission. Sources: https://ajuda.rnp.br/cafe/service-provider-sp/guia-de-instalacao-shibboleth-sp-3.4.md , https://ajuda.rnp.br/cafe/service-provider-sp/adesao-sp/geracao-de-chave-e-certificado
- No OpenID Connect offering for SPs is documented in the CAFe docs; RNP's experimental **GIdLab** offers a Keycloak/OIDC playground for research. Source: https://plataforma.rnp.br/arquivos/documents/Servi%C3%A7o%20GIdLab%20Impulsionando%20a%20pesquisa%20experimental%20em%20Gest%C3%A3o%20de%20Identidade%202024.pdf?VersionId=VlTYqN2to7gtBfOGNAraBA3U0IHZ9s0g
- IdP requirements (for context): separate servers per application (Shibboleth, EID, OpenLDAP), backups, etc. Source: https://ajuda.rnp.br/cafe/idp-cafe/requisitos-de-uso

### 2.3 Attributes released by CAFe IdPs

- Mandatory attributes in an IdP base: `cn`, `sn`, `mail`, `eduPersonPrincipalName`; supported schemas: brPerson, brEduPerson, schac, inetOrgPerson (and MS AD). "brEduPerson serves to indicate the bond the individual has with the institution (professor, student, employee, etc.)". Source: https://ajuda.rnp.br/cafe/llms-full.txt ; https://ajuda.rnp.br/cafe/cafe/atributos-da-cafe.md (the detailed attribute spec is only an attached PDF, not indexed)
- brEduPerson schema v0.0.6 (2008): `brEduAffiliationType` = "Tipo de vínculo com a instituição", documented values **faculty, student, staff, position, scholarshipawardee, other**; also `brPersonCPF`, `brEntranceDate`, `brExitDate`, `brEduAffiliation` (unique bond id). Source: https://raw.githubusercontent.com/domarques/ldap-cafe-rnp/master/schema/breduperson.0.0.6.schema , https://github.com/domarques/ldap-cafe-rnp/blob/master/schema/breduperson.0.0.6.schema
- Some RNP services (ConferênciaWeb) require the IdP to release `brEduAffiliationType` or `eduPersonAffiliation` = employee/staff, showing these attributes are actually released in practice. Source: https://ajuda.rnp.br/conferenciaweb/manuais-de-uso-do-servico/manual-do-usuario/configuracoes-basicas/gravacao
- Exactly which attributes **UFRJ's** IdP releases (whether `brEduAffiliationType=student`, course, DRE) is **unverified**; must be confirmed with TIC/UFRJ.

### 2.4 gov.br and "Login UFRJ"

- No evidence of gov.br login integrated with Intranet/SIGA/CAS. SEI-UFRJ external users (including students) register with ID + signed term, approved by a UFRJ admin — not gov.br. Source: https://portal.sei.ufrj.br/acesso/usuario-externo/
- "Login UFRJ" exists as the title of the CAS page (https://cas.ufrj.br/login). No public OAuth/OIDC for third parties.

---
