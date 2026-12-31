Curated by Paata Ivanisvili

**Later result (30 December 2026, 10:38 PT; the paper stays FINAL and is not changed).** Not in a paper: `targets/leja-general-3/constructor_B5_v2.md` (hostile audit valid with fixes, blind reconstruction of level 2; sheet N162, result (b), last paragraph). If K is a compact subset of a finite union Γ of segments, the points x_j may lie on all segments of Γ, also on those that do not face the unbounded component, and log(‖w_N‖/|w_N'(x_j)|) ≤ C(Γ,τ) log(1/δ), where δ is the smallest distance of the points. So the constants do not depend on gaps in K. The proof is the one of the paper without the reduction to segments that face the unbounded component. The same text shows a limit of the method of the paper: it uses the earlier points only through h_j ≥ 0 at the later points and h_j(x_j) ≤ log(1/τ), and with this information alone the polynomial bound is false on some Ahlfors regular continuum. None of this answers an open question of Section 1.5; for quasicircles there is a sufficient condition now (sheet N162, result (j)).

# STATUS: paper/leja-graphs-cantor

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 16:25 PT: later results; the paper stays FINAL.** Dated note added: polynomial growth is false for connected sets in general, also for the Leja sequences themselves (tau = 1): a continuum and all Leja sequences with one suitable first point (N162, theorem on connected sets on the sheet; `targets/leja-general-3/constructor_B10_v2.md`). This replaces the sentence on tau = 1 in the note of 14:38 PT below. No theorem and no proof changed. Place: Section 1.5, question (a). `main.tex` md5 dd2e2404bb9b95f469594de1f57a39eb (before: 6baa9ffcdd7b1bfa0ff2754945ab148c).

**30 December 2026, 14:38 PT: later results; the paper stays FINAL and is not changed.** Not in a paper: `targets/leja-general-3/constructor_B8_v2.md` and `constructor_B9_v2.md` (sheet N162, "The best known upper bound" and "Connected sets"). (1) For all uniformly perfect sets Lambda_n <= exp(C log^2 n (1+loglog n)^7), n >= 3. It replaces exp(C log^3 n loglog n) in the note in Section 1.5, question (a). (2) For tau <= e^{-6} polynomial growth is false for tau-quasi Leja sequences of some continuum; for the Leja sequences (tau = 1) of connected sets the question is open.

**30 December 2026, 11:36 PT: a better upper bound; the paper stays FINAL.** Note added that the bound for all uniformly perfect sets is now exp(C log^3 n loglog n) (N162, theorem on the upper bound on the sheet; paper `leja-all-compact-sets`, draft at that time, final since 13:19 PT). No theorem or proof changed. Place: Section 1.5, question (a). `main.tex` md5 6baa9ffcdd7b1bfa0ff2754945ab148c (before: 22414ac83715450c14cbd07f5181d523).

**30 December 2026, 10:09 PT: the general question is answered; the paper stays FINAL.** Note added that polynomial growth is false for some uniformly perfect sets in the plane (N162, Main Theorem of the sheet; paper leja-superpolynomial-uniformly-perfect). No theorem or proof changed. Place: Section 1.5, question (a): the answer is no in general, open for connected sets. The new sentences were not read by the paper auditors. `main.tex` md5 22414ac83715450c14cbd07f5181d523 (before: d9ed473a863932a673a72ac4ee3dc5c7), `main.pdf` 30 pages.

*Polynomial Lebesgue constants for Leja points on plane graphs, smooth curves and Cantor sets*. Version 1.1, 30 December 2026, 05:19 PT. Problem N162 (it stayed partial with this paper; solved since 30 December 2026, see the note above).

| | |
|---|---|
| Pages | 30, 19 references, `amsart` |
| `main.tex` | md5 22414ac83715450c14cbd07f5181d523 (before the note of 30 December 2026, 10:09 PT: d9ed473a863932a673a72ac4ee3dc5c7; audited version 1.0: 12496bf448767ff1901c1f524d093f58) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Audit 1 | `AUDIT_paper_1.md`, md5 3ec6539fd97386a8a8a22b344d838a7c: ACCEPT WITH FIXES (0 fatal, 0 major; paper 2 minor, 2 cosmetic; sheet 2 minor); programs and outputs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 2d0f00c5b056d9f328e01211f4517f1a: ACCEPT WITH FIXES (0 fatal, 0 major; paper 1 minor, 1 cosmetic; sheet 1 minor, 2 cosmetic); programs in `code_audit2/` |

Both auditors derived every proof again, independently of each other, and found no error in a statement. This includes the two parts that had fewer checks before: **Corollary 6 (Key Lemma)**, which only the integrator had read, and **the C^4 edges** (Lemmas 5.4, 5.5(b), (f), (5.5), 5.7, Section 5.7), which had only the hostile audit. For these two parts there is still no blind reconstruction. No number of a theorem, lemma, equation or reference changed (all 143 labels were compared).

## Main results

- Theorem 1: outer boundary contained in a finite plane graph with C^4 edges and without cusps (re-entrant corners, letter T, crosses, all finite unions of segments). Theorem 2: disjoint C^{1,alpha} curves and arcs. Theorem 3: all uniformly perfect and uniformly disconnected sets. In all cases Lambda_n <= C n^C, |w_n'(x_k)| >= n^{-C}||w_n||/C, ||w_n|| <= C n^C cap(K)^n, x_0 arbitrary.
- Theorem 4 and Corollary 5: criterion ("hitting property"). Corollary 6: the Key Lemma of the source for all sets without isolated points that have this property. Proposition 5.18: the stronger supermartingale condition fails at re-entrant corners.

## Fixes of the two paper audits

Old and new text of the paper: `code_audit1/merged_fixes.diff`. A1, A2 = audit 1, audit 2.

| Item | Place | What was done |
|---|---|---|
| A1 no. 1 (minor) | proof of Lemma 2.5, case k = 0 | annuli with a large ratio B in place of dyadic ones; a uniformly perfect set need not meet every dyadic annulus |
| A2 no. 1 (minor, credit) | Section 1.4; proof of Corollary 6 | the probabilistic form of the averaging argument (random reference points, expected cost) is due to Pouchol, Section 3.1; checked by the merger in arXiv:2607.01836v2 |
| A1 no. 2 (minor, credit) | Section 1.3 | on circles the Key Lemma was known for mutually separated points |
| A1 no. 3 = A2 no. 2 (cosmetic) | Section 2.6 | hypothesis of the Key Lemma of the source: no lower bound for x_q; "without isolated points". Text of audit 1 |
| A1 no. 4 (cosmetic) | proof of Lemma 5.6 | correct reason for b ~ d |
| A2 optional 1 = A1 optional 4 | after Theorem 1 | edges of class C^{3,beta} are enough; where more than two derivatives are used |
| A1 optional 2, 3 | (5.16); Section 5.5, text after (5.22) | short reasons: integrability at the stopping times; the numbers in (5.22) are finite |
| A2 optional 3, 4 | Proposition 5.2; Section 1.3 | "with values in Gamma"; Problem 10.2 of [PC] stays open for nested circles |
| A1 no. 5 = A2 S1 (minor, sheet) | sheet N162, head | hypothesis "uniformly perfect" and the condition on the points x_j (joined text) |
| A1 no. 6 (minor, sheet) | sheet, outline | "by any process that hits all points" |
| A2 S2, S3 (cosmetic, sheet) | sheet, outline and credit | normalization of the diameter; credit to Pouchol |
| both, status lines | sheet, statements (i), (ii), "Still open", audit records | checked in both paper audits, no blind reconstruction; paper final |

Not applied: A1 optional 1 (a shorter proof of (5.8), (5.9); the printed proof is correct), A1 optional 5 (the printed text already says "for every path of Z"), A2 optional 2 (size of s in finite models of Cantor sets; numerical evidence only).

Merged by paper auditor 1. Every changed place was read again in the compiled PDF, with the text before and after it.

---

## Record of version 1.0 (30 December 2026, 04:08 PT)

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1, straight edges | VALID WITH FIXES, all fixes built in | PROVED, main claim at level 2, operator at level 1 |
| Theorem 1, curved edges (C^4) | VALID WITH FIXES, all fixes built in | none (the blind statements exclude curved sides) |
| Theorems 2 and 3 | VALID; VALID WITH FIXES | PROVED, level 1 |
| Corollary 6 | none | none; one reader (the integrator) and a numerical test |

Details: targets/leja-general-3/AUDIT.md.

Sources (md5): constructor_B.md 8be16ca37ccda69edfbaddc5ba146178; constructor_B2.md 134ccfba01b170d33c3c72be92546fcd; constructor_B2_curved.md 409a17240423a9b9ebc7d6951756bb65; constructor_B3.md e1d005530bc9dfb24c96eea1d362048c; constructor_B4.md c1e47ae129c50de89a364a228b4651d0.
Blind reconstructions: of B a2137c02e320e2d6c3be17b208f86bbd; of B2 179ea28112b70756b664573befae3136; of B3 f1d80aa4860c022d5fe7ea97e4236a48; of B4 b15f898c04f8a3c8e8e5951bf43e1a1e.
Hostile audits: of B a9c91aca505984f2c01d255bc32d4469; of B2 d3874c8f5891d6503f4a76e2d94511cc; of B3 4b505205b6a05778a1adf2942a5612e2; of B4 f40d5946bc1883aff2b3d02f192ba54e.

Printed proofs: Section 3 (curves) and Section 4 (Cantor sets) follow the proofs of the blind readers; Section 5 follows constructor_B2.md and its addendum with all fixes of the hostile audit, and the blind reader has a second, different proof for straight edges; Section 2 (rule "add a node only if its cost is positive", x_0 not on Gamma) and Corollary 6 were written for the paper; Proposition 5.18 is from the hostile audit of B4.

Code: `code/key_lemma_test.py` (exact evaluation of I_tau, output in `key_lemma_test.txt`), `code/check_formulas.py`. No program of any folder is used in a proof.
