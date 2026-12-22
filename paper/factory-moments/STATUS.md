Curated by Paata Ivanisvili

# Paper status: factory-moments (P047-Q2, problem N186)

**Version 2 (23:26 PT, 21 December 2026). Status: draft of version 2, before the paper audits.** Version 1 passed two paper audits; its record follows below.

- 21 pages. `main.tex` md5 `d5a2bc6d09c96952235fed7fdb9b2325` (890 lines), `main.pdf` md5 `d3e46b59a597ba0cd254d6058dc5ecec`.
- Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
- Reason: Conjecture D of version 1 is false in both directions (C. D. Long, Hexagon 2612.01357v1, Theorems 2.2 and 2.5), the four open problems of version 1 are answered in the same preprint, and older literature on sequential tests was not cited.
- Unchanged: Theorems A and B, Proposition C, Corollary C1, Propositions 7.1 and 7.2, all their proofs, and Section 6.
- Exact old and new text: `REVISIONS.md`, section "Version 2", and `catalog/recheck/paper_credit_updates_B.md`.

| New or changed statement | Source | Verification |
|---|---|---|
| Section 1, "Sequential tests": Hoeffding 1960, Abraham 1969 / Berk 1975, Farrell 1964, Robbins–Siegmund 1974, Le Cam 1955 | the papers; Hoeffding through Simons 1967, (1.4), Abraham through Berk | statements read at the source; (1.6) has a two-line proof in the text |
| Proposition 5.5: every algorithm for the cusp has E N^α = ∞ at 1/2, 0 < α < 1 | `targets/factory-moments/constructor_B.md`, Theorem 3 and Corollary 7, special case of a symmetric two-point measure | the general statement passed hostile audit B and blind reconstruction B (20 December); the text of the proof is new; numerical test of the inequality on 400 random algorithms: no violation |
| Proposition 7.3: (U) does not imply (L) for α ≥ 1 | Long, Theorem 2.2; one example for all α ≥ 1 in place of two | complete proof in the text, by the writer of version 2; numerical check for α = 1, 1.5, 2, 2.7; not audited |
| Theorem 7.4: (L) does not imply (U), all α > 0 | Long, Theorem 2.5 | cited; proof checked by the second sweep (two readers) and again by the writer |
| Quotations of Long, Theorems 1.1, 2.1, Propositions 1.2, 2.3, 2.4, 2.8, Sections 2.4 and 2.5 | the preprint | proofs checked by the writer, no gap found; Proposition 2.7 is not used and was not checked |
| Section 1, Novelty: archive [TT] (12 October 2026) and manuscript [An] (25 November 2026) | the archive's theorem `bernoulli_logarithmic_common_endpoint_charge`; Theorem M of the manuscript | statements read; the archive was not compiled |

**What a referee should check first:** the proof of Proposition 7.3 (scaling limit and the step from the free auxiliary variable to the model with one fair toss per round, by Proposition 2.5(a)); the proof of Proposition 5.5; the wording of the credits in Section 1.

# Record of version 1 (8 December 2026)

**Status of version 1: final** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 9ea6c89d…,
`main.pdf` md5 6412808d…, 18 pp.). Credit as recorded in `targets/factory-moments/AUDIT.md`: Theorem A a routine consequence
of Taylor's mixture construction; Theorem B, Proposition C and Corollary C1 new as far as we can tell; Conjecture D and the
cusp for α ≥ 1 with 2α ∉ 2ℕ open (N186 PARTIAL). Marked final 2026-12-08 10:26 PT.

- Title: *Finite moments of the number of tosses in Bernoulli factories: the Besov condition is
  sufficient but not necessary*
- Author line: Curated by Paata Ivanisvili (amsart, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`;
  PDF author set, empty Creator/Producer; no affiliation, address or e-mail). `\NoCaseChange` is the
  LaTeX kernel command; the companion paper does not define it either.
- `main.tex` (revision 1): 788 lines, md5 `9ea6c89d47e929bfbb3892bbfb89e915`. The audited version
  had md5 `d7664c69673134439cd2e4ec64d5e8df`; the changes are listed in `REVISIONS.md`.
- `main.pdf` (revision 1): 18 pages, md5 `6412808d4fa19d5398e09af09c14db3b`. The audited version had
  md5 `486e39e7a9869f47c0602cbccaa877f8`. Compiled with pdflatex, four passes after the last edit, in
  a scratch directory; only `main.pdf` was copied here, so this directory holds no auxiliary files.
  The log has no warnings, no undefined references or citations and no overfull or underfull boxes.

## Target

- Problem N186, catalogue P047-Q2. Holtz, Nazarov and Peres, *New coins from old, smoothly*,
  Constr. Approx. 33 (2011), no. 3, 331-363, arXiv:0808.1936: characterize the f that admit a
  Bernoulli factory whose number of tosses has a finite alpha-th moment.
- The question is quoted verbatim in Section 1 from Section 7 ("Further questions and remarks"),
  last paragraph, p. 28 of arXiv:0808.1936v3. Page and result numbers of [HNP] refer to v3.
- Reading (Section 1). N counts rounds; each round has one toss of the p-coin and one fair toss,
  as in [BF, Proposition 2.4]. HNP's parenthetical identity E_p(N^alpha) = sum_n n^alpha P_p(N > n)
  is off by one power: the right side is finite iff E_p N^(alpha+1) < infinity. The question is read
  as one about E_p(N^alpha). It is studied in two forms: uniform, (U_alpha): sup_p E_p N^alpha < infinity,
  and pointwise, (P_alpha): E_p N^alpha < infinity for every p. The Besov condition is
  (B_alpha): sum_k k^(2 alpha - 1) E_k(f) < infinity.

## Source

- `targets/factory-moments/NOTE.md`; `constructor_A.md` (all statements and proofs);
  `audit_hostile.md` (overall VALID WITH FIXES, fixes F1-F8, Lemma C0, literature);
  `blind_reconstruction.md` (I1-I4 all VALID; its route I1 is used for Theorem A); `AUDIT.md`
  (coordinator's verdict of 2026-12-08 08:24 PT: Theorem A, Theorem B, Proposition C and Corollary C1
  VERIFIED by hostile audit and blind reconstruction; N186 PARTIAL).
- Companion paper [BF] = `paper/bernoulli-factory/`, *New coins from old at integer smoothness: a
  conjecture of Holtz, Nazarov and Peres*. Its Lemmas 2.1-2.3, Proposition 2.4, Definition 5.1,
  Lemma 5.2, Lemma 6.1 with display (6.1), Lemmas 7.2-7.3 and Theorem 1.1 are cited by these numbers,
  checked against its compiled PDF.

## Scope

The paper does not answer the question: it characterizes neither (U_alpha) nor (P_alpha). It proves
that (B_alpha) implies (U_alpha) (Theorem A), that (B_alpha) is not necessary for (U_alpha) for any
alpha > 0 (Theorem B), and, for 0 < alpha < 1, that no monotone or asymptotically invariant condition
on (E_k(f)) characterizes (U_alpha) (Proposition C, Corollary C1). The following are stated as open
in the abstract, in the Scope paragraph of Section 1 and in Section 7 (7.3 and 7.4):
- Conjecture D (local characterization);
- the cusp for alpha >= 1 with 2 alpha not in 2N (for integer alpha the cusp is a polynomial), and
  whether Corollary C1 holds for such alpha (Problem 2 in 7.4);
- the pointwise version (P_alpha), about which nothing is proved beyond Section 7.1;
- a summable form of Taylor's necessity theorem (Problem 4 in 7.4).

The numerics of Section 6 are evidence only.

## Results

| Result (paper) | Statement | Source | Verification status |
|---|---|---|---|
| Theorem A (Sec. 3; (1.3), (1.4)) | (B_alpha) implies (U_alpha), with the explicit uniform tail sup_p P_p(N > n) <= 8 T_j + 2^(1-n) for K 4^j <= n < K 4^(j+1), and an explicit moment bound | constructor_A §2; proof by blind_reconstruction I1 (Lemma 2.9, constant gaps at levels K 4^j) | VERIFIED (hostile audit + blind reconstruction). Credited in the abstract and in Sec. 1 as a routine consequence of Taylor's mixture construction, in Taylor's counting and in HNP's; that derivation is only sketched, in Remark 3.1 |
| Lemma 2.9 | for P of degree m and n >= 4m^2, the degree-n Bernstein coefficients satisfy \|c_k^(n)(P)\| <= 2 \|\|P\|\| and \|c_k^(n)(P) - P(k/n)\| <= (4m^2/n) \|\|P\|\| | blind_reconstruction I1; the one-coin case of [Ta, Lemma 3.1] | VALID (blind); proof re-derived by the writer; numerical check in Sec. 6 |
| Theorem B (Sec. 4.3) | for every alpha > 0, a sum f_eps of separated bumps satisfies (U_alpha) when eps <= eps_0, and E_k(f_eps) is of exact order k^(-2 alpha), so (B_alpha) fails. Main new result | constructor_A §4 (Lemma B1, Theorem B) | VERIFIED (hostile audit, fixes F1 and F4; blind I2). Some constants re-derived by the writer, see the points for the auditors |
| Lemma 4.1 (Sec. 4.2) | one-bump consistent sandwich (S1)-(S5) with per-bump moment K_5 eps min{1, (w/delta)^alpha} | constructor_A §4 (Lemma B1) | VALID WITH FIXES (hostile audit, F1); every step re-derived by the writer |
| Proposition C (Sec. 5) | for 0 < alpha < 1, the cusp f_0 = 1/2 + c\|x - 1/2\|^(2 alpha) has E_k of exact order k^(-2 alpha); a tail bound M n^(-alpha) on [1/8, 7/8] forces E_(1/2) N^alpha = infinity; f_0 fails (U_alpha) | constructor_A §5, with Lemma C0 of audit_hostile §6 in place of HNP Result 11 (F5) | VERIFIED (hostile audit, fixes F5 and F6; blind I3, elementary route) |
| Lemma 5.1 (Sec. 5) | P = sum_k c_k p_(m,k) with c_k >= 0 and P <= Omega on [1/8, 7/8] gives \|P''\| <= K_0 m Omega on [1/4, 3/4], where K_0 = 2 (16/3)^2 8 e^(1/4) < 600 | audit_hostile §6 (Lemma C0) | proved in the hostile audit and checked there by linear programming; re-derived by the writer; numerical check in Sec. 6 |
| Corollary C1 (Sec. 5) | for 0 < alpha < 1, no monotone or asymptotically invariant property of (E_k(f)) characterizes (U_alpha) | constructor_A §5 | VERIFIED (hostile audit; blind I4, even at k = 0) |
| Proposition 2.5 (Sec. 2.2) | (U_alpha) and (P_alpha) in terms of consistent sandwiches | constructor_A §1 | VALID WITH FIXES (hostile audit, F2) |
| Proposition 7.1 (Sec. 7.2) | local approximation numbers are bounded by best approximation numbers | constructor_A, Lemma A1 | VALID (hostile audit) |
| Proposition 7.2 (Sec. 7.2) | consistency of Conjecture D with Theorems A, B and Proposition C | constructor_A §7 | VALID WITH FIXES (hostile audit, F8); not blind-reconstructed |
| Conjecture D (Sec. 7.3) | (U_alpha) iff (L_alpha), with weight exponent 2q+2 | constructor_A §7 | conjecture, not claimed; plans (D1), (D2) and Remark 7.3 are heuristic |
| Remarks 3.1, 3.2, 3.3, 4.2, 4.3, 5.2, 5.3, 5.4 | remarks | constructor_A, audit_hostile §§3, 5, 6 | remark level; Remark 3.1 is labelled a sketch and is not used |

## Fixes F1-F8 of the hostile audit and where they are applied

- F1 (two constant families called C_s). C_s is reserved for the moment constants of
  [BF, Lemma 2.3], condition (M) in Sec. 2.1. The Bernstein-inequality constants are Gamma_s and
  Gamma'_s (Lemma 2.7); the constant of Proposition 7.1 is C'' = 2^(q+1) Gamma'_(q+1)/(q+1)!. The
  constants C_I (Lemma 2.8) and C_U (proof of Theorem B(b)) are named separately.
- F2 (monotonicity in the reformulation). Proof of Proposition 2.5: (iv) makes T_n(p) nonincreasing
  in n, so restricting to dyadic n costs only a constant factor. Also stated in the sentence after
  Proposition 2.5.
- F3 (credit for Theorem A). Abstract; the paragraph after Theorem A in Sec. 1 ("a routine
  consequence of the mixture construction of Taylor ... both in Taylor's counting ... and in the
  counting of [HNP]"); Remark 3.1 (alpha_j := E_(2^j)(f) in [Ta, Proposition 3.3], branch digits
  with tail O((1+t) 2^(-t)), geometric fair tosses); the Novelty paragraph of Sec. 1.
- F4 (citation for the Besov and Zygmund-type classes). Sec. 1 after (1.2) and Remark 4.2 cite the
  Ditzian-Totik direct theorem [DT, Theorem 7.2.1] and its weak converse [DT, Theorem 7.2.4].
- F5 (optional, adopted). Lemma 5.1 (Lemma C0, with full proof) replaces Lorentz's inequality
  ([Lo, Theorem 3] = [HNP, Result 11], mentioned at the start of Sec. 5). Proposition C(b) is stated
  with hypotheses only on [1/8, 7/8].
- F6. Remark 5.3: "a uniform hypothesis on a neighbourhood of 1/2".
- F7. Sec. 7.1: "the sufficient Hoelder thresholds from [HNP, Theorem 8] for the endpoints and for
  the whole interval differ by a factor 2".
- F8. Sec. 7.2: weight exponent fixed at 2q+2 in e_n(f;p), in (L_alpha) and in Conjecture D; the
  shift inequality (7.1) holds with exponent 2q+2 exactly, by Lemma 2.1(b) (the audit cites the
  same inequality as [BF, Lemma 2.2(b)]); (D1) uses M = 2q+2 exactly.
- The audit's recommended note. For alpha >= 1, nothing proved here excludes that (U_alpha) is
  equivalent to E_k(f) = O(k^(-2 alpha)): stated after Corollary C1 in Sec. 1. Conjecture D
  predicts that this equivalence fails: stated in Sec. 7.3.

## Contents

1. Introduction: model, verbatim quote, reading of the question, (U_alpha), (P_alpha), (B_alpha),
   Theorems A and B, Proposition C, Corollary C1, Context, Novelty, Scope, Organization.
2. Preliminaries: Bernstein form (Lemma 2.1); moments (Lemma 2.2); fair-coin Result 3
   (Proposition 2.3 = [BF, Proposition 2.4]); filling and rounding (Lemma 2.4); reformulation
   (Proposition 2.5); polynomial inequalities (Lemmas 2.6-2.9); local quasi-interpolant
   (Lemma 2.10).
3. Proof of Theorem A; Remarks 3.1-3.3.
4. Separated bumps: parameters, one bump (Lemma 4.1), proof of Theorem B; Remarks 4.2, 4.3.
5. The cusp: Lemma 5.1, proofs of Proposition C and Corollary C1; Remarks 5.2-5.4.
6. Numerical evidence.
7. Towards a characterization: the pointwise condition (7.1), local approximation numbers and
   Propositions 7.1-7.2 (7.2), Conjecture D with (D1), (D2) (7.3), open problems (7.4).

Section numbering differs from the notes: the numerics are Section 6 and the conjecture Section 7.

## Code (`code/`; evidence only, not used in the proofs)

The scripts were copied from `targets/factory-moments/` and renamed after the paper's numbering:
`check_lemma_2_9.py` from `code_blind/check_lemmaK_hyp.py`, `check_lemma_4_1_barriers.py` from
`code_A/check_B1.py`, `sandwich_lemma_4_1.py` from `code_hostile/sandwich_B1.py`, `lp_lemma_5_1.py`
from `code_hostile/lp_lemmaC0.py` and `lp_prop_C.py` from `code_hostile/lp_propC.py`. Only docstrings,
comments and printed labels were changed. The first script uses exact rational arithmetic; the others
use Python 3 with the numerical and linear-programming libraries imported at the top of each script.
Rerunning all seven commands below (217 s in total) reproduces every shipped output exactly, apart
from timing lines.
- `check_lemma_2_9.py` -> `check_lemma_2_9_out.txt` (about 24 s): Lemma 2.9 for Chebyshev and random
  integer polynomials.
- `check_lemma_4_1_barriers.py` -> `check_lemma_4_1_barriers_out.txt`: the two barrier inequalities
  of Lemma 4.1 (Steps 2(a) and 4).
- `sandwich_lemma_4_1.py 0.5` -> `sandwich_lemma_4_1_out_a05.txt`: the whole one-bump construction
  with practical constants (theta = 1, c_* = 1).
- `lp_lemma_5_1.py` -> `lp_lemma_5_1_out.txt`: the sharp constant of Lemma 5.1 by linear programming.
- `lp_prop_C.py 0.5` -> `lp_prop_C_out_a05.txt`; `lp_prop_C.py 0.25 1,4 1 9 0` -> `lp_prop_C_out_a025.txt`;
  `lp_prop_C.py 0.5 4,16 6 10 0` -> `lp_prop_C_out_a05_large.txt`: the linear program of Sec. 6 for
  Proposition C(b).

## Points for the auditors

- Title. It differs from the example title in the task, because non-determinacy by (E_k) is proved
  only for 0 < alpha < 1, while the Besov statements hold for every alpha > 0.
- Reading of the question (Sec. 1): HNP's parenthetical identity, and counting by rounds.
- Theorem A is credited plainly to Taylor's construction. Remark 3.1, the transfer to HNP's
  counting, is a sketch, and since revision 1 it is labelled as one. Theorem A itself is proved
  independently in Sec. 3.
- Constants and steps re-derived by the writer (differences from `constructor_A.md` noted):
  - K_3 = 2^(2 beta) D (theta+1)(1 + C_(2 beta)) in Lemma 4.1 (S4); the constructor has
    2^(beta+1) D (theta+1)(1 + C_(2 beta)^(1/2)).
  - c_0 includes the term 1/c_*.
  - In Theorem B(a) the centres are separated by more than 2^(-j/2)/14 ((4.6)), and "close" means
    delta_j < 2^(-j/2)/28. This gives the bound K_5 eps (1 + (1 - 2^(-alpha/2))^(-1)); the constructor
    has a threshold 2^(-j/2)/64 and a factor 64^alpha.
  - The lower bound in Theorem B(b) was re-derived; it uses the shift m = j - sigma >= 0, as in the
    constructor's notes.
- Remark 5.3 on [NP, Question 3] for k = 1: the cusp result "bears on the 'if' direction". On [0,1]
  this also follows from Taylor's necessity theorem.
- Citations to check against the books and papers:
  - [DL, Chapter 4] for the Bernstein and Markov inequalities, and [DL, Chapters 7 and 8] for
    Jackson's theorem for algebraic polynomials. These are chapter-level citations. The chapter
    numbers and titles were checked against the chapter list in a published review of the book
    (Acta Sci. Math. (Szeged) 59 (1994)) and in online catalogue records of the book, not against the
    book itself. Paper audit 2 confirmed them independently.
  - [DT, Theorems 7.2.1 and 7.2.4]; [Ho, (4.16)]; [Lo, Theorem 3].
  - [NP, Propositions 22, 23 and Question 3].
  - [Ta, Lemmas 3.1, 3.2, Propositions 3.3, 4.3 and Theorem 1.1].
  - [HNP, Theorem 8, Theorem 13, Result 3, Result 11, Lemma 9, Definition 2, (47), pp. 3-4, p. 4].
- Bibliography. The DOIs were checked; publisher names are omitted, as in the companion paper. The
  [DT] entry omits its series, whose name contains a publisher's name. [Ta] is an unrefereed 2026
  preprint, and [Oc] is online notes in their version of 5 December 2026.
- The novelty statement rests on a literature search up to December 2026, by the hostile audit and
  the writer.
- `hypertexnames=false` is set so that the lettered results (A, B, C, C1, D) get unique anchors;
  the companion paper does not need this.
- Numerics: the one-bump test uses theta = 1, outside the hypothesis of [BF, Lemma 6.1], so it tests
  the structure of the construction and not its constants. None of the linear-program runs shows
  the limit as J -> infinity. Since revision 1, Section 6 says so for every run and gives the
  per-step decrease at the largest J computed.
- Proposition 7.2(b) for general q relies on Step 1 of the proof of Lemma 4.1.

## Audits

- 2026-12-08 10:05 PT: paper audit 1 finished (`AUDIT_paper_1.md`, on main.tex md5 d7664c69…,
  main.pdf md5 486e39e7…): **PASS WITH FIXES**. No mathematical error; every proof checked line by
  line, including the re-derived constants; F1-F8 applied; quotation, credits, bibliography, author
  line, acknowledgment and build correct. Required:
  - Fix 1: label Remark 3.1 as a sketch (title, first sentence, and "sketched in" at l. 109);
  - Fix 2: the last sentence of Section 6 must say that no linear-program run shows the limit.

  Recommended (optional): R1 (round count in Remark 3.1), R2 (wording in Remark 5.2), R3 (n range of
  the Step 2(a) check).
- 2026-12-08 10:11 PT: paper audit 2 finished (`AUDIT_paper_2.md`, same version): **PASS WITH
  FIXES**. No mathematical error; every displayed inequality re-derived; independent numerics in
  `code_audit2/` reproduce Section 6. Required:
  - R1: neutral reference to the author of [Ta] at l. 151;
  - R2: the cusp question is open only for alpha >= 1 with 2 alpha not in 2N (abstract l. 53,
    l. 144).

  Optional: O1 (abstract: [1/8, 7/8] in place of "near 1/2"), O2 (normalization of the Step 4 margins
  in Section 6). It also noted, for this file, "the cusp for alpha >= 1", "in his counting" and the
  source of the [DL] chapter check; all three are corrected above.
- 2026-12-08 10:15 PT: revision 1 applied (`REVISIONS.md`).
  - Applied with the auditors' exact texts: all required fixes (audit 1 Fixes 1-2; audit 2 R1, R2)
    and the optional pure-wording fixes (audit 1 R2, R3; audit 2 O1, O2).
  - Declined: audit 1 R1, which adds an argument to Remark 3.1 rather than rewording it.
  - No statement, proof or constant changed.
  - Clean four-pass build: main.tex md5 9ea6c89d…, main.pdf md5 6412808d…, 18 pages.
  - Status (then): awaiting confirmation of revision 1 by both paper auditors.
- 2026-12-08 10:22 PT: both re-reviews of revision 1 (appendices of `AUDIT_paper_1.md` and `AUDIT_paper_2.md`): **PASS**.
  - Audit 1: exactly nine lines changed (53, 109, 144, 151, 384, 385, 625, 641, 647); Fixes 1–2, R2 and R3 verbatim;
    declining R1 is acceptable; the other auditor's changes are correct; rebuild identical to `main.pdf` after blanking /ID,
    with the creation date pinned.
  - Audit 2: R1, R2, O1 and O2 exact; the other auditor's changes introduce no error (the Section 6 percentages recomputed
    from the shipped outputs); clean build with identical PDF text.
  - No statement, proof or constant changed. final (version 1) on main.tex md5 9ea6c89d…, main.pdf md5 6412808d…, 18 pp.
