Curated by Paata Ivanisvili

# STATUS: paper/zygmund-union-popular-differences

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Zygmund's inequality for unions of two spectra: popular differences". **Version 1.1**, 30 December 2026, 01:28 PT (audited draft: version 1.0, 30 December 2026, 00:33 PT). Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-popular`.

| | |
|---|---|
| Pages | 14 (audited draft: 13), 8 references, `amsart` |
| `main.tex` | md5 `a980ac1cc70b4841787798204651f980` (audited draft: `b8b83d67324f1badb3f29509ef805744`) |
| `main.pdf` | md5 `877cc9250ffb44a9673792ce415034c8` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `4cf3ff6ecd03465ef64aca42a5980fb3`: 0 fatal, 0 major, 9 minor, 4 cosmetic; programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `dacaa1020e5523723bcbde3fb9cdf5c2`: 0 fatal, 0 major, 4 minor, 4 cosmetic; its programs were not handed in |
| Changes | `REVISIONS.md` (old and new text of all 21 changes), `code_audit1/merged_fixes.diff` |

**General pairs: the question stays open for mu(E) <= 1/2.** Every theorem of the paper has a hypothesis on the pairs (a,b) with popular differences. The remaining case is described in Section 1.5; it is open already for two sets with R <= 1.

No theorem, proof of a theorem or number of a statement or formula has changed. Changed statements: the definition of consecutive blocks before Corollary 1.4 (nonempty blocks), Theorem 1.2(c) and Proposition 7.1(c) (pieces may be empty), Proposition 7.2(c)(iv) (stronger: growth condition only for j >= j_0, with proof). Merged by paper auditor 1.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull or underfull boxes; all fonts Type 1.

## Fixes of the two paper audits
A1 = audit 1, A2 = audit 2, with the number of the issue.

| Fix | Place (page of version 1.1) | What was done |
|---|---|---|
| A1.1 (minor, necessary) | definition before Corollary 1.4 (p. 2) | consecutive blocks are nonempty; otherwise the proof of Corollary 1.4 fails |
| A1.2 (minor) | Theorem 1.2(c) (p. 2) | disjoint union, some sets may be empty; the same words in Proposition 7.1(c) (p. 11) |
| A2.1 (minor) | abstract (p. 1) | the one-sided form needs that the part tends to 0 |
| A1.8 = A2.2 (minor) | Section 1.3, last sentence (p. 3) | the earlier theorems restrict E or have unbounded parameters |
| A2.8 (cosmetic) | Section 1.3 (p. 3) | [Iv2, Theorem 5] needs divisibility |
| A1.9 = A2.6 (minor) | Section 1.4 (p. 4) | version of Jensen's inequality for few dyadic intervals; S = A gives only rho(A) -> 0, then rho(B) -> 0 |
| A1.10 = A2.7, A1.11 (cosmetic) | Section 1.4 (p. 4) | meaning of o(1); g = U+V+o(1) |
| A1.12 = A2.3 (minor) | Section 1.5 (p. 4) | what remains is covered neither by Theorem 1.6 nor by the earlier results |
| A1.13 (cosmetic) | before Proposition 7.2 (p. 12) | "one bound for all sets of positive measure" |
| A1.3 to A1.6 = A2.4 (minor) | Proposition 7.2(c), (iv) and its proof (pp. 12, 13) | new parameter j_0, new count |
| A1.7, A2.4, A2.5 (minor) | end of Section 7 (p. 13) | [Iv3, Theorem 1.2(a)]; how [Iv2, Theorem 4] is covered by (iv); theorems for all pairs restrict E |
| A2.5 (cosmetic) | proof of Proposition 7.2(c), first line (p. 13) | why all numbers r_i(v) are different |
| A1, optional 1, 2, 3, 5 | abstract, Sections 1.1, 1.5, Proposition 7.1(c) (pp. 1, 4, 11) | grammar; "see also [Na, Section 3.4]"; "the proof of [Iv4, Theorem 8.1]"; D >= 0 is an integer |
| A2, optional 1 | Section 1.3; after the proof of Proposition 7.1 (pp. 3, 12) | boundedly many translates of one set are contained in (c) with D = 1; proof complete in report 2, checked again by the merger |

**Not applied (optional items only).** A1, optional 4 (the grid example violates E(Z,K,1/9) for large p): proposed by one report only. A2, optional 2 (an example that Theorem 1.6 is not contained in Theorem 1.2): it needs a proof, which the report does not contain; the example is on the sheet and in the target. A2, optional 3 (the letter sigma for a side of 0 and for a small number): each is defined where it is used, and the sheet has the same letters.

**Read again in the PDF after the changes:** pages 1 to 4 and 11 to 14.

## How often the statements were checked
T = text, H = hostile audit, R = blind reader (level 1, own proofs), I = integrator, writer of version 1.0; P1, P2 = the paper auditors, who read every statement and derived it again. H, R, I, P1, P2 are different readers.

| Statement | Proof in the paper | Checked by |
|---|---|---|
| Lemma 2.1 | from the final fourth paper, Lemmas 2.1, 2.2 | I, P1, P2 |
| Lemmas 2.2, 2.4 | T; form of R | H, R, I, P1, P2 |
| Lemma 2.3 | quoted: fourth paper, Lemma 4.2; proof for D = 0 included | H, I, P1, P2; two paper audits there |
| Lemmas 3.1, 3.2 | blind reader's version (Prop. 5.1), written with explicit order of the constants | R, I, P1, P2; T has another proof: H |
| Theorem 1.2(a), (b), (c) | T, with Lemma 3.2 | H, R (own proof), I, P1, P2 |
| Corollary 1.3 (= Theorem X), 1.4 | from Theorem 1.2(c), new derivation | statements: H, R (own proofs); derivation: I, P1, P2 |
| Theorem 1.6, Corollary 1.7 | T | H, R (own proof), I, P1, P2 |
| Corollaries 1.5, 1.8 | T, consequences 4 and 3 | H, I, P1, P2 |
| Proposition 7.1 | T, corrected after issues 1, 2 of H | H, I, P1, P2; remark on J translates: P2, P1 as merger |
| Proposition 7.2 | H, Section 7; generic choice of the numbers: I | H, I, P1, P2 (both also by computer in small cases); new form of (c)(iv): P1, P2 |

## Older records (version 1.0)
Sources: `text_theorems_XWZ.md` md5 `d6a5e069fdca520859d32d2fce4aed82`; hostile audit `audit_hostile_A.md` md5 `d0697c5ab86d71192216b68679e5003c` (VALID, 7 points); `blind_statements_A.md` md5 `7833c4213743fdc0e31917303df93b2b`; blind reconstruction (level 1) `blind_reconstruction_A.md` md5 `80854fbb65e83a60b9ff74b79485445a`; fourth paper (final) `paper/zygmund-union-few-scales/main.tex` md5 `82c8c36025a4fd2fc02fb2629b69c99c`.
Names in the text, in the audit and in the paper: Theorem Z = Theorem 1.2; Theorem X = Corollary 1.3, its special case = Corollary 1.4; Theorem W = Theorem 1.6, its special case = Corollary 1.7; Theorem U is contained in Corollary 1.3.
New against the four earlier papers: Theorem 1.2 (energy of the popular differences), the main lemma (eps does not depend on K), localization to one difference (Section 4.2), change of gauge (Theorem 1.6), and pairs of B_2-sets for which only the new results give a bound (Section 7).
Literature: no new outside source. Neither auditor could open Nazarov (1993), Zygmund, Mikheev and Hare; the quotation of Nazarov agrees with the catalogue and with the first three papers, where it was compared with the author's draft; the data of Mikheev and Hare agree with Crossref. No claim of novelty is made in the paper beyond the comparison in Section 7.
Programs: `targets/union-two-spectra-popular/checks/integrator_checks.py`, `code_audit1/` (finite checks only; no proof uses a computation).
