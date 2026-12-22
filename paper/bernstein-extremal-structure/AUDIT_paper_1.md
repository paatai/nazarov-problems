Curated by Paata Ivanisvili

# Paper audit 1 — `paper/bernstein-extremal-structure/main.tex` (N155)

Audited version: `main.tex` md5 `c45c6a73aef07a2cc55b71aea1836215` at the start (15:31 PT, Monday 21 December 2026) and at the end (15:59 PT); it did not change.
Focus: the mathematics. The other auditor's files were not opened. Scripts, their outputs and `fixes.diff` are in `code_audit1/`.

## 1. Verdict: ACCEPT WITH FIXES

**0 FATAL, 0 MAJOR, 8 MINOR.** Every numbered statement is correct as printed and every proof is complete. None of the eight points concerns the truth of a statement or a gap in a proof; they concern two undefined letters, one
unmentioned extension of a function, credit, two duplicated or imprecise sentences, and one open question that can be put more precisely. All replacements are in `code_audit1/fixes.diff` (10 replacements, `patch -p1` inside the paper
folder). The patched copy compiles in three runs without warnings, without overfull or underfull boxes, 18 pages.

## 2. Issues and replacements

In each case the old text occurs exactly once in `main.tex`.

**M1 (MINOR, Section 1.2). `[·]` and `E` are not defined.** In the display quoted from (7.1) of the source the letter `E` appears without explanation.
Old: ``For $a=0$ and the extremal function $F$ they write, by analogy,``
New: ``For $a=0$ and the extremal function $F$ they write, by analogy (here $[\,\cdot\,]$ is the integer part and $E$ is the error, that is, $E=\mu(p)$),``

**M2 (MINOR, Section 1.2, third comment). The constant `L` of the conjecture.** The source does not say what `L` is in (7.6). The paper finds it (`L = L_0`) and shows that it is not determined without `v → π`. This belongs to the comparison with the printed conjecture.
Old: ``This property is not among the conditions listed in the conjecture. We prove it, and we show that it is an essential condition: without it the map is not determined.``
New: ``This property is not among the conditions listed in the conjecture, and the constant $L$ is not specified there. We prove the property, we find $L$, and we show that the property is an essential condition: without it neither $L$ nor the map is determined.``

**M3 (MINOR, Section 4, first paragraph). `arcsin` is used outside its domain of definition.** Section 3 defines `arcsin` on the closed quadrant only; Step 1 of Proposition 4.1 uses `arcsin(z/n)` in `Π \ [n,∞)`, and (3.4) there.
Old: ``it extends to an analytic function in $\Pi\setminus[1,\infty)$. Let $n=2m$ and``
New: ``it extends to an analytic function in $\Pi\setminus[1,\infty)$. We extend $\arcsin$ in the same way; then \eqref{eq:compare} holds in $\Pi\setminus[1,\infty)$. Let $n=2m$ and``

**M4 (MINOR, Section 1.4 and bibliography). A closely related recent preprint is not mentioned.** arXiv:2612.21879 (14 December 2026) describes the extremal functions of point evaluation in the Paley–Wiener spaces by a conformal map onto an explicit region and gets uniqueness from it. The problem is a different one, but the idea is the same.
Old: ``in which the curve is explicit; see also their survey \cite{EY12}.``
New: ``in which the curve is explicit; see also their survey \cite{EY12}. In the recent preprint \cite{ORS} the functions of minimal $L_q$ norm, $0<q<\infty$, among the entire functions of exponential type at most $\pi$ with the value $1$ at $0$ are described by conformal maps of the half-plane onto explicit regions.``
Old: ``\bibitem{PY}`` New: the item
``\bibitem{ORS} J.~Ortega-Cerd\`a, D.~Radchenko and K.~Seip, \emph{Paley--Wiener extremals via conformal maps}, preprint, December 2026; arXiv:2612.21879.`` followed by an empty line and ``\bibitem{PY}``.

**M5 (MINOR, Section 1.4 and bibliography). The same information about the version of [8] is given three times** (twice in one sentence, once in the bibliography).
Old: ``We read \cite{Lu07} in the author's version of November 2005 (dated November 14, 2005), and we did not have access to the printed version, so that the numbering and the quoted words may differ there.``
New: ``We quote \cite{Lu07} from the author's version dated November 14, 2005; the numbering and the wording may be different in the printed version.``
Old: ``303--366. (Read in the author's version dated November 14, 2005; the numbering of statements is that of this version.)`` New: ``303--366.``

**M6 (MINOR, Section 1.4). Incomplete pointer.** Conditions (1.11) for `F` are proved in Lemma 2.3, not in Proposition 9.2.
Old: ``proofs of them are contained in the proof of Theorem~\ref{thm:structure} (see Proposition~\ref{prop:extremal}).``
New: ``proofs of them are contained in the proof of Theorem~\ref{thm:structure} (see Proposition~\ref{prop:extremal} and, for \eqref{eq:Lub}, Lemma~\ref{lem:FfromPsi}).``

**M7 (MINOR, after Theorem 1.8). Hypothesis in the comparison with Akhiezer's theorem.** In that theorem `g` is real on the real line; Theorem 1.8 does not assume this for `F_1` (Remark 9.3 says so, the introduction does not).
Old: ``The first part of Theorem~\ref{thm:Akh} is a case of a theorem of Akhiezer \cite[Theorem~1]{Ak65}; see Remark~\ref{rem:Akh}.``
New: ``For functions $F_1$ that are real on $\R$, the first part of Theorem~\ref{thm:Akh} is a case of a theorem of Akhiezer \cite[Theorem~1]{Ak65}; see Remark~\ref{rem:Akh}.``

**M8 (MINOR, Section 10.3, question 3). The question can be stated more precisely, and the numerical answer is positive.** Steps 1–3 of the proof of Proposition 7.1 use neither (a) nor (b). They show that any two solutions with the same `L` satisfy `ψ_1 − ψ_2 = az/Λ(z)` with a real number `a`. If `v → 0` at both ends, then
`log|Λ(iy)| = (1+o(1)) log y`, and nothing forces `a = 0`; the difference may tend to a real constant. I solved (1.5) for `p = 1`, `L = 1` with prescribed `β = lim(ψ(z) − z)` and found solutions for `β = 0.05, …, 0.5` that are not symmetric (`nonsymmetric.py`): for `β = 0.5` the maximum of `v` is 0.709 on the right and 1.308 on the left.
The residual is about 10^{-6} (step 0.08), the maxima agree to three digits for two step sizes, and `Re cosh ψ` has the same derivative at 0 from both sides (0.27920), which was not imposed. This is numerical evidence only; if a second numerical claim is not wanted in the paper, the last clause can be dropped.
Old: ``Does \eqref{eq:EQ} have solutions that are not symmetric, for example with $L>L_0$? By Theorem~\ref{thm:unique} there are none with $v\to\pi$.``
New: ``Does \eqref{eq:EQ} have solutions that are not symmetric? By Theorem~\ref{thm:unique} there are none with $v\to\pi$. For $L>L_0$ the argument of Section~\ref{s:sameL} does not exclude a one-parameter family of solutions with $v\to0$ and $\psi(z)=z+\beta+o(1)$, $\beta\in\R$, and for $p=1$, $L=1$ a numerical computation gives such solutions.``

## 3. The mathematics, statement by statement

All steps were re-derived from the printed text. "OK" means: correct as printed, hypotheses complete, proof complete.

| Statement | Result, and what was checked |
|---|---|
| (F1)–(F3), (2.2) | OK. Identity `(1+t²)(1/(t−z) − t/(1+t²)) = (1+tz)/(t−z) = z + (1+z²)/(t−z)`; the bound uses `\|z\| Im z ≤ 1+\|z\|²`. |
| Lemma 2.1 | OK. Covering, deck group `w → w+2πn`; the sets `U ∩ D(z_0,ϱ)` are convex. |
| Lemma 2.2 | OK. (2.4): metric `\|dw\|/sin(Im w)`, `e^d ≤ 2cosh d = 2+\|z−i\|²/Im z`. Valid for every `p > 0`; for `p < 1` only `x ≠ 0` is used in (c). |
| Lemma 2.3 | OK. `Im F_ψ(−ix) = −s x^p + σ\|s\|x^p = 0`; sub-mean value argument across the imaginary axis; `y_j` strictly inside `((j−1)π, jπ)`. |
| Lemma 2.4 | OK. |
| Lemma 3.1 | OK. The signs in (3.2) were recomputed: `ω̃_i = (i+1)ε_{i+1}` for `i < r`, `p/2` for `i = r`, `−iε_i` for `i > r`. **Family II:** `ω̃_m < 0` excludes `V = m`, so `V = m−1`: one pair of equal neighbours, or one zero term (two zero terms give `V ≤ m−2`; a zero term at an end is impossible because `ω̃_r > 0 > ω̃_m`). So the defect lies in `{r,…,m−1}`, as stated. |
| Lemma 3.2 | OK. Total change of the argument `2πm + 2(ℓ−m)π` in both families. The point 0 needs no indentation, since `f(0) = 1−c > 0`. |
| Lemma 3.3 | OK. Boundary values 0 on both sides of the slit and in `[0,π)` on the imaginary axis; `log\|z+2\| > 0` in `Π̄`. |
| Remark 3.4 | OK (the Poisson kernel of the strip of width π/2 was recomputed). |
| Proposition 4.1 | OK. `λ > 0` because `z^p` has no even entire extension; `φ(0) = 0` (and not another multiple of 2π) is proved correctly in Step 3. |
| Lemma 5.1 | OK. `liminf R^{-1} log S(R) ≥ cos θ` for every θ, hence ≥ 1; the sign condition on the tail carries this to the real axis, where (5.3) gives the sign of `cos v`. |
| Lemma 5.2 | OK. With `sin v = x^p/(L sinh u)` the first term of `v'` is `O(e^{−(1−3η)x})`. `J(z)` is bounded up to the real axis, because `f'` is bounded for `\|t\| ≥ T`. |
| Lemma 5.3 | OK. Winding number for functions continuous up to the boundary; `h(ℍ)` is open and misses the exterior, so it misses Γ. |
| Proposition 6.1 | OK. (6.2)–(6.4) recomputed; `W ≥ p` comes from the term `j = 0`. |
| Proposition 7.1 | OK. *Step 2:* `\|z²−R²\| = 2R\|Im z\|` on `\|z\| = R`; the coefficient bound gives `a_k = 0` for `k ≥ 3` (`R → ∞`) and for `k ≤ −3` (`R → 0`). *Step 3:* kernel `t(1−y²)/((t²+y²)(1+t²))`; near 0 the sign of `ϑ(t) − ϑ(−t)` is the good one, so Λ(iy) is bounded and `a_{−2} = a_{−1} = a_0 = 0`. *Step 4:* (a) `Λ(−z̄) = −conj Λ(z)`, so `T(iy)` is real and equal to `iay`; (b) `\|Λ(iy)\| ≤ Cy^{−1+η}`, so `a = 0`. Cases with `D(x) = 0` at some `x` are covered, because `X = sinh ψ_2` there. |
| Lemma 8.1 | OK. |
| Lemma 8.2 | OK. The coefficient of `log k`: `2 − (2a+1) = 1−2a > 0`; the main terms `2k` cancel exactly against `2R/π`. |
| Proposition 8.3 | OK. Complex-valued `F_1` and `F_2` are treated correctly; the count `2j` in `[−y_j, y_j]` is right. |
| Lemma 9.1, Proposition 9.2 | OK. No circularity: Lubinsky's and Bernstein's theorems are not used. |
| Theorem 1.2 | OK. (c): `u(x) > x` by Fatou; the local argument at `w_1` with `Im(1/ψ_0') < 0` is right. (d): right constant `2/L_0`. |
| Theorems 1.3, 1.4, (1.9) | OK. Section 9.5 (the task names a "Lemma 9.5", which does not exist): for fixed `j` the sign of `ε_j(m)` is that of family I if `j_0(m) → ∞`, so `v → π` and Theorem 1.3 gives `L = L_0`; otherwise `j_0` is constant on a subsequence and `v → 0`. `(2m)^p E_{2m−2} → μ(p)` is used correctly. |
| Proposition 1.5 | OK. |
| Theorem 1.6 | OK. `q`, `q'`, `q''` recomputed; (1.10) follows from `x_k = (k−1)π + q(x_k)`. |
| Theorems 1.7, 1.8 | OK. `F_L` satisfies all conditions of Lubinsky's Theorem 1.2(b) and has a larger deviation. |
| Remark 9.3 | OK. See Section 4; the exponents `2−2a`, `2` and `0` of `y` were recomputed and tested numerically. |
| (10.1), Remark 10.1 | OK. For `p > 2` the inclusion `φ_0(Q) ⊂ Q` was checked with the symmetry; the leading exponent is unique, since `p` is not an even integer. |

*Behaviour near the origin.* The three places where 0 matters are Step 3 of Proposition 4.1, Step 3 of Proposition 7.1 and Remark 10.1; all are right. *Range of `p`.* `r = [p/2] ≥ 0` is arbitrary everywhere; `p < 1`, odd integers and `p > 2` need no change in any proof.
*Uniqueness.* Symmetry in Proposition 7.1(a) cannot simply be dropped (M8), and the paper does not claim this. *Conformal map.* Univalence uses only injectivity on ℝ and `ψ → ∞`.

## 4. Citations

| Item | Result |
|---|---|
| [10] (arXiv:0903.3652) | TeX source read. Conjecture 7.1, (5.3), (7.1)–(7.7), Theorem 5.1 and the three quotations are exact. `L` is not defined in (7.6) (M2). The integral after the conjecture is over (0,∞) and the second kernel is missing, as the paper says. |
| [11] (arXiv:math/0608253) | TeX source read: Theorem 7.1 has the right-hand side `y`. |
| [8] | Author's version of 14 November 2005 read: Theorems 1.1, 1.2, (1.6)–(1.8), Remarks (a), (b), Section 3, Theorem 3.2 with the sentence after it. The sign `(−1)^{j+[p/2]+1}` agrees with (1.8) there. The quotations are exact. The remark on `e^{2y}` is right: the functions of Section 3 there have type 2. |
| [1] | Original text of 1965 read (p. 111–114). Theorem 1 is on p. 113. With weight 1 the majorant is `e^{−iσz}`, and condition (2) there becomes (9.3). The statement in Remark 9.3 is right. |
| [9] | Problems 2.1 and 2.2 read; they are as described. |
| [5], [6] | Read. In [5] the boundary curves are explicit. [6] does not treat `\|x\|^p`. |
| [4], [7] | Books not opened. Theorem 6.2.4 of [4] is quoted with exactly this content in three papers; the representation of positive harmonic functions in the half-plane is in Chapter I, Section 3 of [7]. Both facts are standard. |
| [2], [3], [12], all bibliographic data | Checked against bibliographic databases and the pages of the journals: titles, volumes, years and pages are right ([3]: pp. 169–190; for the translation of [1] one database has 1–31, the reference list of [8] has 1–30 as in the paper). |

Search for earlier work (21 December 2026): lists of citing works of [8] and [10], arXiv listings, five web searches (text of the conjecture, the constant with "conformal map", characterization by alternation, recent preprints). No proof or refutation of the conjecture, and no counterexample to the expectation in [8], was found. The only
related paper that should be mentioned is the one in M4. The abstract and the introduction claim nothing beyond the theorems.

## 5. Numerical checks (own scripts, evidence only; outputs in `code_audit1/output.txt`)

1. *Limit equation with `v → π` and unknown `L`* (`solve_eq.py`; variable `log x`, convolution with symbol `tanh(πω/2)/ω`, Newton's method). `L_0|sin(πp/2)|` = 0.3486482327, **0.2801694990**, 0.1783603317, 0.2749659750, 0.591106958 for `p` = 1/2, 1, 3/2, 5/2, 3. The value for `p = 1` agrees with the known
   constant 0.2801694990…. In all cases `u > x`, and `v' > 0`, `u' > 0`, `W ≥ p` (`monotonicity.py`, eight values of `p` from 0.3 to 3); so question 2 of Section 10.3 is stated correctly.
2. *Best polynomials* (`extrapolate.py`, degrees 12 to 36, extrapolation): `μ(p)` = 0.34864823273, 0.28016949902, 0.17836033169, 0.59110695863, 2.4829548477 for `p` = 1/2, 1, 3/2, 3, 9/2. The scaled alternation points agree with the points `x_k` from item 1.
3. All numbers in Section 10.2 are confirmed: `c_1 = 2.721356`, `x_1,…,x_4 = 1.203326, 3.742244, 6.659259, 9.693284`, and for `L = 1/2` the values `y_j/π = 0.644039, 1.742997, 2.814665, 3.857003` from the equation and from the polynomials of family II.
4. *Structure at finite degree* (`families.py`; `p` = 1/2, 1, 3, 9/2, 5, both families): signs in Lemma 3.1, no zeros of `G − c` in the quadrant, inequality (3.4) at random points, `W ≥ p` and `v' > 0`.
5. *Remark 9.3* (`akhiezer.py`): `|Ω(iy)|/(y²e^y)` = 0.192, 0.181, 0.177 at `y` = 30, 100, 300 for `F`; `|Ω(iy)|/e^y` = 0.833, 0.869, 0.880 for `F_L`, `L = 1`.
6. *Figure 1* (`figure_check.py`): the plotted points lie on the computed curves within 0.001 (thick curve, `L = 1`) and 0.007 (`L = 1/2`, at the sharp turn).

## 6. Writing and house rules

Author line, PDF metadata and the Acknowledgments sentence are as prescribed; no other tool, model, company or e-mail address occurs. No undefined references, no uncited items, no overfull lines. The text is clear, neutral and self-contained. Title and abstract are accurate.
No action needed: Remarks 3.4 and 6.2 are not used in the proofs (3.4 says so); they are short and correct and help the reader.
