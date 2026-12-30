Curated by Paata Ivanisvili

# STATUS: `paper/lebesgue-definable-sparse-lines/` (problem N223, fourth paper of the series on Lebesgue constants, third one on Nazarov's conjecture)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**Version 1.0**, 30 December 2026, 00:55 PT (audited: version 0.9, 30 December 2026, 00:10 PT). "Lebesgue constants of definable sets, and of lattice sets with few points on short lines". 13 pages, 20 references, `amsart`. Target: `targets/lebesgue-constants-nonconvex-3/` (record of the earlier checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | ded56aa58466f76467487d89a34c76e8 (version 0.9: a2d2cbc834c02d2c6876a71b33a2d642) |
| `main.pdf` (contains a time stamp, changes with every build) | 02547ad190f98f2e6d9263f069683a23 |
| `AUDIT_paper_1.md` (programs in `code_audit1/`) | 5029262611ab401846b3e9e34445612e |
| `AUDIT_paper_2.md` | 61406dbf5a2c2e6e610fe2700795c017 |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes; auxiliary files removed.

**Paper audits** (both read version 0.9 completely and derived every statement again): 0 fatal, 0 major. Audit 1: 1 minor and 2 cosmetic issues, 1 for the sheet, 3 optional items. Audit 2: 1 minor and 4 cosmetic issues, 2 for the sheet, 3 optional items. All of them are applied; the list with the places is in `REVISIONS.md`. In two places the reports differ (Lemma 6.1; the remark on Podkorytov's sets); the decisions with proofs are in the `CHANGES.md` of the merge. After the merge all changed places were read again in the compiled PDF.

**Problem.** Partial: the conjecture (every bounded set that contains a ball) stays open, already for n = 2. The paper says so in the abstract and in Sections 1.1 and 1.6.

**Why a new paper.** `paper/lattice-lebesgue` (version 4) and `paper/lattice-lebesgue-general` are final. The paper quotes Theorems 1.5, 1.7(1), 1.7(2), 1.11 and Section 1.4 of the first one; the proofs of the second half are self-contained.

## Theorems, and where the proofs come from

| Paper | Claim | Readers before the two paper audits | Proof |
|---|---|---|---|
| Theorem 1.1 (one curved boundary piece) | O | hostile audit, blind reconstruction | blind, Proposition 2 |
| Theorem 1.2 (definable sets) | O | hostile audit, blind reconstruction | blind, Lemma 1; quotations from [I]; Lemma 2.1 after the hostile auditor |
| Corollary 1.3 (no growth between lnⁿN and N^(1/2)) | – | **integrator only** | half a page after Lemma 2.2 |
| Theorem 1.4 | 4⁺ | blind reader, integrator | blind, Section 8 |
| Corollary 1.5 | L4 | hostile audit, blind reconstruction | from Theorem 1.4 |
| Theorem 1.6, example of ramps | L7 | hostile audit, blind reconstruction | blind, Section 4; example: constructor |
| Theorem 1.7 | L1 | hostile audit, blind reconstruction | blind, Section 5 |
| Corollaries 1.8, 1.9 | 5⁺, 6⁺ (contain L5, L6) | L5, L6: both; 5⁺, 6⁺: blind reader, integrator | blind, Sections 7, 8 |
| Corollary 1.10 | L2, L3 | hostile audit, blind reconstruction | blind, Section 6 |
| Theorem 7.1, Corollary 7.2 | extension of E2 of the hostile auditor | **integrator only** | integrator |

Sources (md5): constructor_A.md ab1e1c279a567ac617a28ae350d840ee, constructor_A2.md a3bf2dd07cbfc352ef7041363809ed6f, audit d5195a3e8f5580c1485af5032219ca08, blind reconstruction 0a45e7ed49c04b7cee5b55fde33ca68d; ominimal_text.md 4f1f416bb4422f3d655cc9112e58f9e5, audit 22a4b625ba574f5f9d37e345226f2a37, blind reconstruction 2666837c9aa3a7981751d541cd9de66a.

## Checks after version 0.9

- Statements that only the integrator had read (Theorem 7.1, Corollary 7.2, Corollary 1.3 with its remarks) and statements with two readers (Theorem 1.4, Corollaries 1.8, 1.9): derived again by both paper auditors, valid.
- Numerical tests of both auditors (own programs; evidence, not proof): the inequality of Lemma 3.2 with the blocks of Sections 3.2 and 7, Lemma 3.3, Lemma 3.4, Lemma 6.1, Theorem 1.1 for one arc.
- Not opened by any auditor: Baiborodov, Belinsky, Konyagin, McGehee–Pigno–Smith, Liflyand–Ramm–Zaslavsky, Pichorides, Podkorytov (quoted from Liflyand's survey), Stein, Wilkie, Yudin. Audit 2 opened Brandolini 1990 and 1993.
- All checks were made by automated readers, not by human referees.
