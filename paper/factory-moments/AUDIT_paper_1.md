# Paper audit 1: factory-moments (problem N186)

Paper: `paper/factory-moments/main.tex` / `main.pdf`, *Finite moments of the number of tosses in Bernoulli
factories: the Besov condition is sufficient but not necessary*, 18 pp.; md5 main.tex
`d7664c69673134439cd2e4ec64d5e8df`, main.pdf `486e39e7a9869f47c0602cbccaa877f8` (both checked at the
start of the audit; they match `STATUS.md`).

Auditor: paper auditor 1. Independent of the second paper audit (not read). Scratch: `code_audit1/`
(re-runs of two shipped scripts) and `/tmp/audit1_fm/` (compilation).

Status: COMPLETE.

## Verdict: PASS WITH FIXES

Every result stated as proved is proved, and I found no mathematical error. The proofs were checked line
by line, including all the re-derived constants. The eight fixes of the hostile audit are applied. The
quotation, the credits, the bibliography, the author line, the acknowledgment and the compilation are
correct.

Two wording fixes are required:

1. Remark 3.1 is a sketch (of the second, independent route to Theorem A through Taylor's construction)
   but it is not labelled as one, and the paragraph after Theorem A cites it as if it were a proof.
2. The last sentence of Section 6 singles out the run with M = 16 as unconverged. This implies that the
   other runs converged, but two of them are also still decreasing at the largest J computed.

Three further fixes are recommended but not required. All fixes are specified exactly below, with their
locations in `main.tex`.

## Required fixes

### Fix 1 (Remark 3.1 is a sketch; label it as one)

The remark gives a second derivation of Theorem A from Taylor's unrefereed preprint [Ta]. The part in
Taylor's counting (fair tosses free) is a correct and complete reduction to [Ta, Proposition 3.3]; I
checked it against [Ta]. The passage to the model of [HNP] (binary digits for the branch choice, a
geometric number of fair tosses for the output, "the fair tosses can be made in the same rounds") is an
outline, not a proof. Theorem A is proved in full and independently in Section 3, so nothing depends on
the remark. Still, the remark is not labelled as a sketch, and line 108 presents it as the justification
of a claim. Three edits:

- (1a) `main.tex` line 383. Replace
  `\begin{remark}[Taylor's construction]\label{rem:taylor}`
  by
  `\begin{remark}[Taylor's construction; a sketch]\label{rem:taylor}`
- (1b) `main.tex` line 384, first sentence of the remark. Replace
  `Theorem~\ref{thm:A} is a routine consequence of Taylor's construction \cite[Section~3]{Ta}.`
  by
  `We sketch how Theorem~\ref{thm:A} also follows from Taylor's construction \cite[Section~3]{Ta}. The sketch is not used elsewhere in this paper; Theorem~\ref{thm:A} is proved in full above.`
- (1c) `main.tex` line 108. Replace
  `in which every round contains one fair toss (Remark~\ref{rem:taylor}).`
  by
  `in which every round contains one fair toss (sketched in Remark~\ref{rem:taylor}).`

### Fix 2 (Section 6: no run shows the limit)

`main.tex` line 647, last sentence of the paragraph on Proposition C(b). Replace

`These values are consistent with the proposition, and much larger than the constant $c_8$ of its proof; for $M=16$ the computed range does not show the limit.`

by

`These values are consistent with the proposition, and much larger than the constant $c_8$ of its proof. They do not show the limit as $J\to\infty$: at the largest $J$ computed every value is still decreasing, by about $1\%$ per step for $M=1$, by about $3\%$ and $6\%$ per step for $M=4$ and $\alpha=1/2$ and $1/4$, and by about $30\%$ per step for $M=16$.`

The reason, from the shipped outputs (minimum times \(2^{J\alpha}\), last two J):

| run | values | change per step |
|---|---|---|
| α = 1/2, M = 1, J = 7, 8 | 0.01743, 0.01726 | −1.0% |
| α = 1/4, M = 1, J = 8, 9 | 0.08764, 0.08681 | −0.9% |
| α = 1/2, M = 4, J = 9, 10 | 0.00519, 0.00504 | −2.8% |
| α = 1/4, M = 4, J = 8, 9 | 0.07928, 0.07459 | −5.9% |
| α = 1/2, M = 16, J = 9, 10 | 0.00322, 0.00227 | −29% |

The run with α = 1/4 and M = 4 decreases at a steady rate of about 6% per step over J = 5, …, 9
(0.0959, 0.0894, 0.0842, 0.0793, 0.0746). It is as unconverged as the M = 16 run, so the current
contrast is misleading. No statement of the paper rests on any of these runs (the proposition is proved),
so the fix is to the wording only.

## Recommended fixes (not required)

- (R1) Remark 3.1, `main.tex` line 384: make the round count precise. Replace
  `All moments of these numbers of fair tosses are finite, uniformly in $p$, and the fair tosses can be made in the same rounds as the tosses of the $p$-coin, so \Ucond{} follows in the model of \cite{HNP} as well.`
  by
  `All moments of these numbers of fair tosses are finite, uniformly in $p$. Since every round of \cite{HNP} contains one toss of each coin and unused tosses can be kept for later use, the number of rounds is at most the number of tosses of the $p$-coin plus the number of fair tosses, so \Ucond{} follows in the model of \cite{HNP} as well.`
  This is correct: with F₁ digits for the branch, n_j tosses of the p-coin and F₂ fair tosses for the
  output, the number of rounds is max{F₁+F₂, n_j} ≤ F₁+F₂+n_j.
- (R2) Remark 5.2, `main.tex` line 625. Replace
  `is of the largest order permitted for $f_0$ by \cite[Theorem~1.1]{Ta}.`
  by
  `decays at the fastest power rate permitted for $f_0$ by \cite[Theorem~1.1]{Ta}.`
  "Largest order" of a tail is ambiguous; the intended meaning (no uniform tail O(n^{−q}) with q > α) is
  correct. It follows from [Ta, Proposition 4.3], which holds for adaptive algorithms, because the number
  of p-tosses is at most the number of rounds, and from E_k(f₀) ≍ k^{−2α} (Corollary C1).
- (R3) Section 6, `main.tex` line 641: the inequality of Step 2(a) is checked by the script for
  n ∈ {16, 64, 256, 1024} only (n = 4 is used only for the consistency check). Optionally write
  `We used the exact laws $H_{2n,n}(k,\cdot)$ for $n\in\{4,16,64,256,1024\}$ (for Step~2(a), $n\ge16$) and all $k$`
  in place of
  `We used the exact laws $H_{2n,n}(k,\cdot)$ for $n\in\{4,16,64,256,1024\}$ and all $k$`.

Notes needing no change:

- In the proof of Proposition 7.2(b) (line 706), the factor \(2^\alpha\) in the second term of the last
  display is superfluous. The split at \(2^{\ell/2} = 2/\delta\) gives \((2/\delta)^{2\alpha}/(1-2^{\alpha-q-1})\)
  without it. The stated bound is larger and still correct.
- In Section 6, "The first uses exact rational arithmetic" is right for the Bernstein coefficients. The
  sup norms of the 40 random polynomials are evaluated on a 4001-point floating-point grid. This is
  harmless.

## 1. Statements and proofs, line by line (task item 1)

Section 1.

- The quotation and its location are discussed in item 3.
- The reading of the moment identity is correct. HNP's parenthetical \(\sum_{n\ge1} n^\alpha P(N>n)\) is off
  by one power: \(N^\alpha=\sum_{n=0}^{N-1}((n+1)^\alpha-n^\alpha)\) and Tonelli give
  \(E N^\alpha = \sum_{n\ge0}((n+1)^\alpha-n^\alpha)P(N>n)\), with weights ≍ \(n^{\alpha-1}\). The paper says so,
  and works with the number of rounds (each round is one toss of each coin; constants do not affect finiteness).
- The dyadic equivalence \(\sum_k k^{2\alpha-1}E_k<\infty \iff \sum_j 4^{j\alpha}E_{2^j}<\infty\) holds by
  monotonicity of \(E_k\).
- The description of (B_α) through the Ditzian–Totik modulus (Jackson-type theorem, weak converse,
  summation by parts) is standard.
- The title is accurate: Theorem A proves sufficiency, and Theorem B(a), (b) proves non-necessity.

Section 2. Verified:

- Lemma 2.1 (a)–(d). Hoeffding's lemma is applied correctly to the n summands.
- Lemma 2.2 (the constants a_α, b_α).
- Proposition 2.3, which is identical to the companion paper's Proposition 2.4.
- Lemma 2.4 (filling and rounding, gap + \(2^{1-n}\), the moment bound (2.4)).
- Proposition 2.5, including the monotonicity argument added by hostile fix F2 and the constant
  \(2^{1+|\alpha-1|}\).
- Lemma 2.7 (the Γ recursion).
- Lemma 2.8 (inverse estimate, constant C_I).
- Lemma 2.9 (Bernstein inversion at n ≥ 4m², Neumann series on Π_m): checked in full.
- Lemma 2.10 (quasi-interpolant with (R), (Loc), (Λ), constant C_Q(μ)).

Theorem A (Section 3). Verified:

- the choice 8/K ≤ δ/4;
- that e_j + 4T_j is nonincreasing, which gives consistency of the sandwiches;
- positivity of the coefficients;
- the tail bound (eq:A-tail);
- the moment bound (eq:A-moment), with \((4^\alpha-1)/(1-4^{-\alpha}) = 4^\alpha\).

Remark 3.1: see Fix 1. Its Taylor-counting part matches [Ta]. With α_j := E_{2^j}(f) in place of
C4^{−qj}, the branch probability is 2γ_j = 4(α_j + α_{j−1}) and the budget is L4^j, where L ≥ 2C_m is the
constant of [Ta, Lemma 3.1]. Finiteness of Σ_j γ_j under (B_α) gives J with α_J ≤ ε/4 and A < ε/2. The
digit count \(O((1+t)2^{-t})\) is right: about t/(2α) + O(1) dyadic intervals of length \(2^{-t}\) contain
branch boundaries.

Section 4.1 (parameters).

- The definitions check: q = max{1, ⌊2α⌋} is the least q ≥ 1 with β = q+1 > 2α, and β ≥ 2.
- βc_* ≤ γ2^{−2β−2} < 1, so c_* ≤ 1/2.
- c_0 = max{β/2, β/(4(1−2^{−α/2})), 1/c_*}.
- 𝒦 is even and decreasing, and |(log 𝒦)'| ≤ β/2.

Lemma 4.1 (one bump), Steps 0–7. Verified:

- the local error estimate of Step 1;
- the resolved barrier inequality, Step 2(a) and (b), with γ2^{−β−1} < 2^{−β/2}/4;
- the consistency in the resolved regime (Step 3), with the coefficient bound by C_Q K_ψ, whence D;
- the unresolved consistency via 𝒦 and the choice of c_0 (Step 4);
- the transition at N_b (Step 5);
- the moment estimates (Steps 6–7).

The constants:

- K_3 = 2^{2β}D(θ+1)(1+C_{2β}), from \(E(1+t)^{2\beta} \le 2^{2\beta-1}(1+C_{2\beta})\);
- c_0 includes 1/c_*, which is used in Steps 0, 5 and 7;
- K_2 = 5A, since 4e^{1/8} < 5;
- K_4 and K_5 are as stated.

Theorem B.

- (a) Separation: (1−2^{−1/2})/4 ≈ 0.0732 > 1/14, so at most one j has δ_j < 2^{−j/2}/28. The (28/32)^α
  bound needs j_0 ≥ 10; the paper's ε_0 < 1/4 keeps all coefficients in [1/4, 3/4]. The sum of the bump
  sandwiches is consistent and positive, with sup_p E_p N^α ≤ C_U < ∞.
- (b) Lower bound \(E_k \gtrsim k^{-2\alpha}\). The stencils are disjoint, since \(2^{j_0/2} > 14(1+r/2)\).
  The choices of σ and m = j − σ and the constant c_7 are correct, and the monotone extension to all k is
  correct.

Section 5.

- Lemma 5.1 (C0), the elementary replacement for Lorentz's inequality: correct. The constant evaluates
  to K_0 ≈ 584.4 < 600.
- Proposition C(a), (b), (c): correct. (a) obtains the lower bound "exactly as in Theorem B(b)", which is
  acceptable. (b) is the second-difference argument at the cusp with Lemma 5.1 applied to h_n − h_{2n}.
- Corollary C1 (c < 2^{2α−1}, the values of E_0, ≍ for all k ≥ 0) and the deduction that no condition on
  (E_k) that is monotone or invariant under ≍ characterizes (U_α) for 0 < α < 1: correct.
- Remarks 5.2–5.4 are correct (see R2). Remark 5.4 states that the cusp for α ≥ 1 is open.

Section 7.

- (7.1) has the weight exponent 2q+2 (fix F8).
- Proposition 7.1 and Proposition 7.2(a)–(c) are correct. 7.2(b) for general q rests on Step 1 of
  Lemma 4.1, which holds for every q ≥ 1 with β = q+1 (as STATUS notes).
- Conjecture D is stated as a conjecture, with the fixed exponent. Its two directions (D1), (D2) are
  labelled "Neither is proved here", and (D1) has "M = 2q+2 exactly".

## 2. Completeness and the hostile-audit fixes (task item 2)

Every result labelled theorem, proposition, lemma or corollary has a complete proof in the paper or an
exact citation of a published result. The only argument that is not a full proof is Remark 3.1, which is
not used (Fix 1). The fixes F1–F8 of `targets/factory-moments/audit_hostile.md` are all applied:

- F1: the constants Γ_s, Γ'_s are distinguished from C_s, C_I, C_U, C''.
- F2: the monotonicity sentence in Proposition 2.5.
- F3: the credit to Taylor.
- F4: the theorem-level citations of [DT].
- F5: Lemma 5.1 replaces the use of Lorentz's inequality.
- F6: Remark 5.3 on [NP, Question 3].
- F7: Section 7.1.
- F8: the exponent 2q+2.

## 3. The question, its location, and scope (task item 3)

- The quotation (lines 66–72) is verbatim. It matches the source TeX of arXiv:0808.1936v3, lines
  1831–1837 of `data/src/P047/smooth.tex`, including HNP's "that that". It is the last paragraph of
  Section 7, "Further questions and remarks", on p. 28 of v3 (checked in `data/pdf/P047.pdf`). The paper
  gives exactly this location and says that page numbers and result numbers refer to v3.
- The scope is stated correctly:
  - the characterization is open (abstract, Conjecture D);
  - the cusp for α ≥ 1 is open (Remark 5.4, abstract);
  - the pointwise version is open, and "We know no necessary condition for (P_α) beyond continuity"
    (Section 7.1).

## 4. Credits (task item 4)

- Taylor [Ta]: the cited numbers match the preprint (v1). These are Theorem 1.1 (uniform-tail
  characterization; O((1+n)^{−q}) tails; oblivious enterprise; bounded mean for q > 1), Lemma 3.1
  (Bernstein inversion), Lemma 3.2 (mixing signed corrections), Proposition 3.3, and Proposition 4.3
  (adaptive enterprises).
- Taylor's counting is "Its query count N is the number of rolls; fair coin flips are not counted", as
  the paper says. The paper credits the sufficiency direction to [Ta] in the abstract, after Theorem A and
  in Remark 3.1, and calls it a routine consequence.
- HNP: the numbering was checked in v3. It covers Theorem 8 (p. 6), Theorem 13 (p. 9), Result 3 (p. 3;
  the fair-coin form (ii′) and rounding on p. 4), Result 11 (p. 7), Lemma 9 (p. 6), Definition 2 (p. 3)
  and the barrier (47) (p. 22). Result 11 is "[3, Theorem 3]", and HNP's reference [3] is
  G. G. Lorentz, *The degree of approximation by polynomials with positive coefficients*, Math. Ann. 151
  (1963), 239–251. This is [Lo], so "Lorentz's inequality [Lo, Theorem 3], which is Result 11 of [HNP]"
  is correct.
- Nacu–Peres (checked in arXiv math/0309222v5):
  - Proposition 22: a finite k-th moment on an open S with uniformly decreasing tails of the moments
    implies f ∈ C^k(S).
  - Proposition 23: \(\sup_{p\in I} E_p N<\infty\) on a closed I ⊂ (0,1) implies Lipschitz.
  - Question 3: "uniformly bounded kth moment, if and only if it has k continuous derivatives".

  All are quoted and used correctly, including the restriction to algorithms that toss only the p-coin.
  Remark 5.3 says the cusp "bears on" the "if" direction of Question 3 for k = 1, which is appropriately
  modest and correct.
- [BF], the companion paper: the citations of Proposition 2.4, Lemma 6.1 (with θ_0(β), γ = (2^{β/2}−1)/2
  and the barrier (6.1)) and Theorem 1.1 (Zygmund case) match `paper/bernoulli-factory/main.tex`.
- [Oc]: the quoted open question is verbatim in the current online version of the notes: "For each r > 0,
  characterize the functions f(λ) that admit a Bernoulli factory where the expected number of coin flips,
  raised to the power of r, is finite."
- [KO] is cited for existence and [Ho] for Hoeffding's lemma. The equation number (4.16) is the standard
  citation; I did not re-check it against the original.

## 5. Bibliography (task item 5)

- All ten entries are cited, and every citation resolves (no undefined citations in the log).
- The data are correct:
  - [HNP]: Constr. Approx. 33 (2011), no. 3, 331–363, doi 10.1007/s00365-010-9108-5, arXiv:0808.1936v3.
  - [NP]: Ann. Appl. Probab. 15 (2005), no. 1A, 93–115, doi 10.1214/105051604000000549, as on the
    arXiv copy.
  - [Lo]: Math. Ann. 151 (1963), 239–251, doi 10.1007/BF01398235, as in HNP's reference list.
  - [DL]: Grundlehren 303, 1993.
  - [DT]: 1987.
  - [KO]: ACM Trans. Model. Comput. Simul. 4 (1994), no. 2, 213–219.
  - [Ho]: J. Amer. Statist. Assoc. 58 (1963), no. 301, 13–30.
  - [Ta]: the title and author match the preprint, and it is marked unrefereed.
  - [Oc]: online notes, dated version.
  - [BF]: the author line is the curated one, and the title matches the companion paper.
- Publisher names are omitted throughout (consistent; not an error).
- The chapter-level citations are [DL, Chapter 4] (Bernstein's and Markov's inequalities) and
  [DL, Chapters 7 and 8] (Jackson's theorem). They are for classical results and acceptable. The [DT]
  theorem numbers 7.2.1 and 7.2.4 are the standard ones; I had no copy to re-check them.

## 6. Author line, acknowledgment, writing rule (task item 6)

- In the tex, line 47 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. There is no `\address`,
  `\email`, `\thanks`, `\curraddr` or `\urladdr`.
- In the PDF metadata, the Author field is `Curated by Paata Ivanisvili`, set by `\hypersetup`. Creator and
  Producer are empty, and the only custom keys are `Trapped` and the TeX engine banner.
- The acknowledgment (lines 751–752) is exactly the prescribed sentence. A grep for company, product and
  laboratory names in `main.tex`, in the text of `main.pdf` and in `code/` finds only this sentence.

## 7. Compilation, PDF and metadata (task item 7)

- `main.tex` was copied to `/tmp/audit1_fm/` and compiled with pdflatex (pdfTeX 3.141592653-2.6-1.40.25,
  TeX Live 2023), four passes, each exiting 0.
- The final `main.log` (436 lines) contains no `Warning`, no `Overfull`/`Underfull` box, and no undefined
  reference or citation. The only match of the string "warning" is the package banner `infwarerr ...
  Providing info/warning/error messages`. There is no hyperref duplicate-anchor warning, so
  `hypertexnames=false` works as intended.
- A plain recompilation gives a different md5 only because of the dates. With
  `SOURCE_DATE_EPOCH=1796751352` (= 2026-12-08 17:35:52 UTC, the shipped `CreationDate`) and
  `FORCE_SOURCE_DATE=1`, the recompiled PDF has the same size (480932 bytes). It is byte-identical to the
  shipped `main.pdf` except for the 56 bytes of the two `/ID` strings in the trailer, which pdfTeX derives
  from the output path. After blanking `/ID` in both files they are identical, and their `pdftotext`
  outputs are identical. So `main.pdf` is the compilation of this `main.tex`, and its md5 `486e39e7…` is
  the one in `STATUS.md`.
- `pdfinfo` gives the paper title as Title, `Curated by Paata Ivanisvili` as Author, empty Creator and
  Producer, 18 pages, letter paper.

## Numerics (Section 6; flagged items)

Every number in Section 6 agrees with the shipped outputs in `code/`:

- Lemma 2.9: 1.1336 ≤ 1.134; 0.1418 ≤ 0.142; 1.018.
- Barrier margins: 0.0791, 0.1452, 0.2310, 0.3625 and 0.6084. The smallest working c_0 values are
  1.167, 0.749, 0.466, 0.473 and 0.322. The Step 2(a) constants are c = 4, 4, 2 at θ_0 and c = 1 at θ = 1.
- One-bump test: coefficients ≤ 78.985; sums between 640.7 and 1429.5. N_b = 256 and degrees up to 4096,
  D = 1.25 · D_needed, and A = 18 + 4D. These agree with the formulas of Section 4.1 at θ = 1, c_* = 1.
- Lemma 5.1 LP: 5.333, 4.267 and 4.000, and 5.392 at m = 8, from 1500 grid points.
- Proposition C(b) LP: 0.0173, 0.0050, 0.0023; 0.0868, 0.0746; the smooth control is 0 within 4·10⁻⁸;
  c = 2^{2α−2}. The script parameters (α, the M values, the J ranges, the grids) match the description.

The flagged numerical points:

- θ = 1 is disclosed: "Since θ = 1 is outside the hypothesis of [BF, Lemma 6.1], this tests the structure
  of the construction, not its constants."
- The unconverged M = 16 run is not used as evidence for any statement; Fix 2 corrects the wording.
- The script in Section 6 tests the consistency inequality with c_0 without the 1/c_* term, and says so.
  It holds already for smaller c_0.

I re-ran `check_lemma_2_9.py` and `lp_lemma_5_1.py`; their outputs in `code_audit1/` are identical to the
shipped ones.

## Flagged items of STATUS.md

- Title: accurate (item 1).
- Reading of HNP's identity: correct (item 1).
- Remark 3.1: a sketch, to be labelled as one (Fix 1).
- Re-derived constants: K_3 and the separation in Theorem B(a) were checked, as were c_0, K_2, K_4,
  K_5, C_U, c_7 and K_0.
- Chapter-level book citations: acceptable (item 5).
- Numerics: Fix 2.

## Re-review of revision 1

**Verdict: PASS.**

Versions:

- The audited version is `main.tex` md5 `d7664c69…`, as in commit ed90c9b.
- The revision is `main.tex` md5 `9ea6c89d47e929bfbb3892bbfb89e915` and `main.pdf` md5
  `6412808d4fa19d5398e09af09c14db3b`, 18 pages. Both match the files and the values in `STATUS.md`.

Scratch: `/tmp/audit1_fm_r1/`. I did not read the second audit; I checked its fixes, as described in
`REVISIONS.md`, for correctness only.

### Scope of the changes

`git diff ed90c9b -- paper/factory-moments/main.tex` changes exactly nine lines: 53, 109, 144, 151,
384, 385, 625, 641 and 647. No line is added or removed. Each change is one of the eleven listed in
`REVISIONS.md`, and nothing else changed. In particular:

- no theorem, proposition, lemma, corollary or conjecture statement, proof or constant is touched;
- the author line (l. 47) and the acknowledgment (l. 752) are unchanged;
- `code/` is unchanged.

### My fixes

- Fix 1 was applied with my exact texts:
  - the title of Remark 3.1 is now "[Taylor's construction; a sketch]";
  - its first sentence and the inserted sentence are as specified;
  - "(sketched in Remark 3.1)" follows Theorem A.

  My report gave the lines as 383, 384 and 108; the correct lines are 384, 385 and 109, because I
  miscounted by one. The reviser applied the texts by exact string match, so the result is as intended.
- Fix 2 (l. 647) was applied with my exact text. The percentages agree with the shipped outputs:
  −1.0% and −0.9% for M = 1, −2.8% and −5.9% for M = 4, and −29% for M = 16.
- R2 (l. 625) and R3 (l. 641) were applied with my exact texts. R3 is correct: the Step 2(a) check uses
  n ∈ {16, 64, 256, 1024}.
- Declining R1 is acceptable. It adds an argument, Remark 3.1 is now labelled a sketch, and nothing
  uses the remark.

### The other auditor's fixes

- l. 151: "his"/"His" became "Taylor's" (twice). This is correct and neutral, and no gendered pronoun
  remains in `main.tex`.
- l. 53 (abstract) and l. 144: "the cusp for α ≥ 1 with 2α ∉ 2ℕ". This is correct. For 2α ∈ 2ℕ the cusp
  1/2 + c(x − 1/2)^{2α} is a polynomial with values in (0, 1), so E_k = 0 for large k, and Theorem A
  (any continuous f : [0,1] → (0,1) with the Besov sum finite) gives (U_α). The new parenthesis at
  l. 144 says exactly this. All mentions of the cusp for α ≥ 1 now agree: l. 53, 144, 158 and
  632–633.
- O1 (abstract): "whose tails are O(n^{−α}) uniformly for p ∈ [1/8, 7/8]" is exactly the hypothesis of
  Proposition C(b) (l. 133). This is correct, and more precise than "near 1/2".
- O2 (l. 641): "minimal margins …, measured as (left side minus right side) divided by
  𝒦((x−ξ)√(2n)/c_0)". This is exactly the quantity computed by `check_U` in
  `check_lemma_4_1_barriers.py`, (lhs − 2^{−α/2}K2n)/K2n. Correct.

### Build

- `main.tex` was copied to `/tmp/audit1_fm_r1/` and compiled with pdflatex, four passes, each exiting 0.
  `main.log` (436 lines) has no `Warning`, no overfull or underfull box and no undefined reference or
  citation; the only match of "warning" is the infwarerr package banner.
- With `SOURCE_DATE_EPOCH=1796753660` (2026-12-08 18:14:20 UTC, the shipped `CreationDate`) and
  `FORCE_SOURCE_DATE=1`, the fresh PDF has the shipped size of 482076 bytes. It is identical to the
  shipped `main.pdf` after blanking the trailer `/ID`, and the `pdftotext` outputs are identical. All
  the revised passages appear in the PDF text.
- `pdfinfo` gives the paper title as Title, `Curated by Paata Ivanisvili` as Author, empty Creator and
  Producer, and 18 pages.

### STATUS.md

The md5 values of revision 1 match. Its record of this audit (verdict, Fixes 1–2 and R1–R3) is accurate.
