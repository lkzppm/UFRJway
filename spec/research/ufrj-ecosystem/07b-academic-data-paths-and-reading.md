> Research › [UFRJ Carpooling App – Background Research](../ufrj-ecosystem.md) › §7 (7.2–7.5), researched 2026-11-30 and 2026-12-02. The report's labels (such as **unverified**) are set at the top of that file. The experiments E1–E15 this part cites are in [07a-academic-data-experiments.md](07a-academic-data-experiments.md).
> Sources: inline in part 7.1; the full list is [sources.md](sources.md).

### 7.2 What each path can deliver

| Path | Data it gives | What it proves | Needs | Status |
|---|---|---|---|---|
| P1. Read the address | Unit (from the sub-domain); for Poli, what looks like the entry period (E2) | Nothing new: it restates the verified e-mail | A mapping of sub-domains to units | Possible today |
| P2. Google sign-in with the unit's Workspace account, checking `hd` | The name and photo of the Google account | The account is managed by that unit. Not the name (the user can edit it, E12), not current enrollment (E10), not the DRE | A Google OAuth client; native sign-in (E9) | Works for Poli (E12). A faster login, little added trust |
| P3. Self-declared DRE | DRE | Nothing: there is no format to check it against (E11, E12) | — | Discard; the DRE comes from P4 |
| P4. SIGA enrollment declaration, code checked at gnosys | Full name, course, shift, campus, DRE, enrollment status "ATIVA", date of issue (E13) | Current enrollment, on UFRJ's own document, once the code is checked | The user issues it with one button and uploads the PDF; the fields are read automatically (E15); the code is checked by a person (E7), because the PDF is not signed (E14) | Possible without TIC; spec/02 §4 foresees it as optional. Owner (2026-12-02): it can be the requirement for the verified badge |
| P5. CAS + SIGA lookup, or CAFe | Everything Caronaê had (§3.1): name, course, enrollment status, level, photo | Current enrollment, live | A TIC partnership (spec/11 Q2); blocked until then by CLAUDE.md workflow rule 4 | Unchanged; E6 and E8 add no shortcut |
| P6. Microsoft sign-in | A name the user typed | Nothing beyond the e-mail (E5) | — | Discard |

### 7.3 Reading

- The e-mail alone yields the unit. It does not yield the name or the DRE: there is no public directory, and E6–E8 close the server-side routes.
- **The declaration is the source.** One sentence carries the name, course, shift, campus, DRE and the active enrollment, and it is machine-readable (E13, E15). The DRE is extracted from it, never typed by the user.
- **Its weak point is the check.** The PDF is unsigned (E14), so an edited copy parses just as well. Three ways to check the code:
  1. a reviewer checks every code by hand at gnosys, in the queue already planned for driver documents;
  2. the badge is granted on parsing and a reviewer checks a sample, plus every account that is reported;
  3. UFRJ (DRE or TIC) gives an endpoint, or permission to automate the form. This is a smaller request than CAS (Q2), but still a request.
  Way 1 fits the beta: the contact list has 146 people. Until the code is checked the profile must not say "verificada"; a state such as "em conferência" is honest (spec/11 Q20).
- **What the DRE is good for.** It is not shown to anyone. Stored as a keyed hash with a unique constraint, it gives one verified account per student: a person suspended for conduct can create another e-mail alias, but not another DRE.
- **Name.** The declaration's full name is compared with the profile name; the public profile keeps first name and initial (rule 6). The course can be shown if Q19 says so.
- **Freshness.** The declaration is dated. Accept it only if issued within a set number of days (Jaé asks for 60, §3.4) and let the badge expire at the end of the academic period; issuing a new one is one button.
- **Data minimization.** The declaration also carries the number and issuer of an identity document, which the app has no use for. Read the fields in an Edge Function, never store that number, and delete the PDF after the check, as for driver documents (rule 6). Keep: course, shift, campus, date of issue, the DRE hash, reviewer, date, expiry.
- **Coverage.** Seen for one undergraduate. gnosys lists post-graduate types (E7); staff and faculty have no SIGA declaration, and what they could present is unknown (spec/11 Q21).
- P2 no longer earns a "nome confirmado" label (E12). It stays as a possible faster login.
- The institutional gate stays the e-mail domain enforced in the database (rule 4). The badge is extra, not a condition to create the account.
- Full name and DRE are personal data: adopting this means updating the retention table (spec/07 §5) and the privacy policy first.

### 7.4 The owner's tests

**Done (2026-12-02), results in E12–E15:** the Google name is editable; third-party Google sign-in works with PoliMail; the declaration is issued with one button; the DRE has no usable pattern and is in the declaration.

**Still open, own accounts only, nothing automated:**

1. Check the own code at gnosys: which document type must be chosen, what the result page shows (the whole text, or only "válido"?), and how long it takes by hand. If the page shows the text, the reviewer needs only the code and the extracted fields, and the PDF need not be stored at all.
2. Issue the declaration twice, some minutes apart: is the code the same or new each time, and does an older code stay valid?
3. Read the wording of one more document type ("Regularmente Matriculado Com Período") and, through a colleague, of a post-graduate declaration, to see whether the patterns of E15 hold.

### 7.5 Earlier statements this section updates

- §1.1 and spec/02 §2: "unit-level Google tenants … unverified" is now confirmed for 25 domains (E4); "no evidence of Microsoft 365 for the central domain" is superseded by E5 (the tenant exists, with self-created accounts).
- §1.3 and spec/02 §3: `novocas.tic.ufrj.br` no longer resolves; `cas.ufrj.br` is behind a bot challenge (E6).
- §1.2: add `eq`, `fau`, `biof` and other unit domains seen in E1 to the list of sub-domains in real use by students; in this sample the central alias is the exception.
- §3.2 and spec/02 §4: the declaration is a PDF with a text layer, not an image, and it states the DRE, course, shift and campus besides the enrollment (E13–E15).
