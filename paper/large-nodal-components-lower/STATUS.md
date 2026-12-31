Curated by Paata Ivanisvili

# STATUS — paper/large-nodal-components-lower

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**31 December 2026, 08:25 PT: one quotation corrected; the paper stays FINAL.** Section 1.6 quoted Alexander's Theorem 3.4 (bounded level lines for a nonnegative covariance that tends to 0) without a condition. The law of the field also has to be invariant under the reflections in two orthogonal axes: this is missing in the printed statement, too, but the printed proof is complete only with it (`paper/nodal-domains-bounded`, Section 1.1; `paper/nodal-domains-infinite-volume`; sheet N093). It is not known whether the theorem holds without it. No result of this paper depends on the quotation. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new sentences were not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 15 pages. md5 values: table below. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

- Title: "Lower bounds for large nodal components of random spherical harmonics". 15 pages, 35 references, `amsart`. Final version of 22 December 2026, 09:29 PT.
- Problem N091 (Nazarov–Sodin 2010, Question 6.2), partial: lower bounds. Theorem 7 belongs to N093(a) (Nazarov–Sodin 2016, Section 1.1.3), a sufficient condition only.
- Targets: `large-components-lower` (Theorems 1, 2, 4, 6, Corollary 3, Propositions 5, 8), `nodal-whole-plane` (Theorem 7: its Theorems A, B and the first half of D).
- **What stays open** is said in the abstract and in Section 1.8: no lower bound that tends to infinity is known without a hypothesis for any α < 1; the hypotheses (circuits, four arcs) are not known for f_n or for the random plane wave.
- The sheets N091 and N093 link this paper.

| File | md5 |
|---|---|
| `main.tex` | 01f906ea3c55f291fbcf6a06cf213a27 (before the note of 31 December 2026: 842b79e0049a7667cb505644540b30a8) |
| `main.pdf` (15 pages) | b0311c5fda18eca59a6710e012bcc882 (before the note of 31 December 2026: 56d650a689a03b3ea06946d015e4516e) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes. The paper relies on no computation, so there is no `code/`.

## Paper audits

Both auditors read draft 1 (`main.tex` md5 ddb3d7dc4558f168a6412a1c1a456213, 14 pages).

| Report | Verdict | md5 | `fixes.diff` |
|---|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (fatal 0, major 2, minor 7) | 0d5eeddcb6c0d646ffba203120d70a85 | e87a7a3d541e0d96d21573886958b911 |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (fatal 0, major 1, minor 12) | 5d8dbd292279803aa8f4743b1e58e183 | b9951bde2ce7c809e0e947f3f6c78354 |

Both: all statements correct, all proofs complete, also those that had been checked once or not at all. The major points concern the text on the status of the hypotheses and the literature (crossing estimates at the level 0; bounded nodal domains).
**Applied fixes and deviations from the audits:** complete list in `REVISIONS.md`. The optional change of audit 1 (Theorem 6(b) for general η) is applied; the optional addition of audit 2 is not.

## Sources

| Short name | File | md5 |
|---|---|---|
| C | `targets/large-components-lower/constructor_A.md` (with the errata of 08:20 PT at the end) | f658aad5baea5a6f0f261868e5907eee |
| H | `targets/large-components-lower/audit_hostile_A.md` | c5009289be52f4c46a1479df57687110 |
| B | `targets/large-components-lower/blind_reconstruction_A.md` | bcc64d8f24a4f2d9f89b6173f8a72302 |
|  | `targets/large-components-lower/AUDIT.md` | ea94a33131207b324f3760fbf4d14196 |
| CW | `targets/nodal-whole-plane/constructor_A.md` | dd1e48067bf8e69eabe7354a9b0089b2 |
| HW | `targets/nodal-whole-plane/audit_hostile_A.md` | df5093e60133d0a7d0beba738fc85c5e |
| BW | `targets/nodal-whole-plane/blind_reconstruction_A.md` | 84159172a86065d233cf1ec2e6718f83 |
|  | `targets/nodal-whole-plane/AUDIT.md` | 335fce22cc2cf57d36765b34c1f1187f (at draft 1: 5690dbd121f7c02e5b1ab0af093cc39b; the changes concern only Theorem E and the record) |

The author of draft 1 wrote H and recorded N091 (third reader of B). The other reports are not by him.

## Map: statements, sources, checks

"Both" = hostile audit and blind reconstruction of the target. In addition both paper audits checked every proof.

| Paper | Source | Checked before the paper audits |
|---|---|---|
| Theorem 1 (circuits) | C Theorem 1; proof along B Section 6 | both. The form without the factor K in the lower end ηr/C and in the condition on nr: proof in B Section 6, and H, "Optional" |
| Theorem 2, inequality (1.1) | C Theorem 2 = CW Theorem B on the sphere; proof along B Section 7 | both |
| Theorem 2, second part (1/(30τ)) | C Theorem 2, last statement | both; constants computed anew |
| Corollary 3(a) | C Corollary 4(a) | both; the hypothesis on four arcs is stated in a simpler form (1/(30τ), one τ ≤ n^ε) |
| Corollary 3(b) | C Corollary 4(b); B Section 8 | both, in the form that follows from Theorem 1 without the factor K |
| Theorem 4 (no hypothesis) | C Theorem 3; proof along B Sections 4, 5 | both |
| Proposition 5 (barrier) | C Proposition 5; zeros by Sturm's theorem as in B Section 9, two circles by the Gaussian correlation inequality as in C Section 8 | both |
| Theorem 6 (exponential error terms), Lemma 9.1, (9.1) | B Section 10 (Theorems 1⁺ and 3⁺, Corollary 4⁺, Lemma 8) | one author and one reader; proved again by both paper audits |
| Theorem 7 (plane) | CW Theorems A, B, D (first two statements); (c), first statement: direct proof from audit 2 | both |
| Remark 1.1 (random plane wave) | written for the paper: Theorem 1 and Theorem 4(a) pass to the local limit | only by the paper audits |
| Lemma 2.1 (duality), Section 2.2 | standard; proof written for the paper | the statement: both |
| Lemma 2.2 (few modes) | B Section 2; the constants 3, 1/16, 20(m+1), 15nρ were computed anew | method: both |
| Lemma 2.3 (crossings are stable) | C Lemma 3.4, B Section 3 | both |
| Lemma 3.1, Proposition 3.2 (averages) | C Lemma 3.5, B Sections 2, 3 | both |
| Lemmas 4.1, 4.2 | B Section 4 (another proof than C Section 4) | both for the consequence |
| Lemma 7.1 (chain of annuli) | C Section 7, CW Section 3, B Section 7 | both |
| Proposition 8 (two places) | C Proposition 6(b), B Section 3a | both; the form for events is derived here from the form for functionals of few modes. Not used in the paper |

The fixes that the hostile audits of the two targets required are in the text (H F1–F7 and "Optional"; HW F1–F8). H F8 and HW F9–F14 do not concern this paper.

## Deviations from the reports of the targets

- Notation: a_n, a and "four arcs" in place of a₄ and "four arms"; N_n[ρ,ρ′]; the letter m is used for the number of modes in Sections 2, 3, 9, 10 and for the number of annuli in Theorems 2, 7 and Section 7.
- Not in the paper: C Lemmas 3.2, 3.3 (replaced by Lemma 4.1); the bound for the probability in Theorem 1⁺ of B; CW Theorems C, E, G and the densities in D; the simulations of H and B.
- The upper bound of N091 is only cited ([Iva26a], [Iva26b]).

## Sources that were not opened

Gandolfi–Keane–Russo and Antal–Pisztora (abstracts only), Pisztora (summary of the publisher), Alexander (as quoted in [Iva26b] and in four papers), Azaïs–Wschebor (book; the number of the Kac–Rice theorem is not verified).
