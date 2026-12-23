Curated by Paata Ivanisvili

# Paper audit 1: "Sparse operators and one family of singular integrals on a weighted space"

Object: `paper/sparse-loss-one-weight/main.tex`, draft 1, 26 pages, md5 `6fde1591d44f68f7a12b6b63d0d28cae` (the same at the start and at the end of the audit). The text of `main.pdf` (md5 `4bba117dbd1ffca1e7e297707b3d24bf`) is identical with that of a fresh compilation.
Date: 22 December 2026, begun 05:59 PT.
Files in `code_audit1/`:

| File | Content | md5 |
|---|---|---|
| `fixes.diff` | the corrections of Section 5 | `fc0b21afd3aa7df4b2a9e5464034d125` |
| `optional.diff` | a stronger Theorem 4(b), (c); after `fixes.diff` | `0e5bb987da28ac876441dc504273d16d` |
| `optional2.diff` | a partial answer to open question 1; after `optional.diff` | `18a091cddb1c30dc6f3a64403bd8b535` |
| `check_noE.py`, `check_noE_output.txt` | numerical plausibility test for `optional2.diff` | |

The two optional files need a second check before they are used.
Not opened: the files `blind_*` of the target and the report of the other paper auditor. The blind reconstruction of the target was still running; nothing here depends on it.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 4.**

All theorems, the corollary, the proposition, the lemmas and the remarks were re-derived line by line, in two separate readings. No error was found in a proof. The corrections concern one sentence in the list of open questions that says more than Theorem 4 gives, one citation of a withdrawn preprint, the exact form of one attribution, and a missing condition on the dimension in the abstract.

## 2. Statements that had been checked by one side only

| Statement | Result |
|---|---|
| Lemma 2.1 (short proof with Lebesgue points and dilations) | complete and correct |
| Lemma 2.3 (short proof with the numbers t_j) | complete and correct |
| Remark 4.3, [w] ≤ C‖T‖^p under (E), including the use of Step 1 for arbitrary cubes | complete and correct |
| Lemma 6.1(a) (g_i = h_i^{2/p} h^{1-2/p}, Hölder twice) | complete and correct |
| Lemma 6.2, the signum part (Step 4) and the shorter proof as a whole | complete and correct |
| Proposition 7.1(iii) | complete and correct. Not circular: it uses Theorem 1(c) for H, proved in Section 5, and part (ii), whose proof does not use (iii). Exponents: (3q-2)/4 + (6-3q)/4 = 1 |
| Remark 8.1 (Schur test for the blocks) | complete and correct; n ≥ 2 is used where it is said |
| Remark 9.2 (Hölder over the generations g < m) | complete and correct |
| Remark 9.4 (Banach function spaces) | correct, given Proposition 3.4 and Theorem 3.26 of [Nie], which were compared with the source |

## 3. What was checked in each section

* **Section 1.** Every claim of the abstract and of the introduction was compared with the theorems. The dichotomy, the values for p = 2, the exponent 3 "from Theorems 1(a) and 4(a) alone", the two examples in dimension 2 and the statements (1)-(3) on the theorem of [Nie] are correct. The criticism of the chain on p. 27 of [Nie] is fair: Proposition 3.4 there gives [w]_2 ≤ C‖T‖², not [w]_2 ≤ C‖T‖. It is limited to the exponent, and it says what remains true.
* **Section 2.** Thin families, the testing theorem with coefficients 1/|R|, principal cubes, Lemma 2.4 (κ = 1/t'), Lemma 2.5.
* **Section 3.** The permutation q ↦ q*, both random-sign arguments, [w] ≤ CN^{2p}, the reduction by rotation, the exponents in Theorem 1(a) for p ≥ 2 and by duality for p ≤ 2.
* **Section 4.** The splitting procedure (side at most (4A+5)t, growth of both averages by a factor ≥ 3), the factor (4/3)^k 3^{-k} = (4/9)^k, both cases of (4.3).
* **Section 5.** Lemma 5.1 (the logarithm at the boundary of 2W is compensated by φ ≤ Cd/ℓ), the probabilities in Lemma 5.2 (sum ≤ 11n·2^{-r_0/2}), ½ℓ_W ≤ dist ≤ 5ℓ_W in Lemma 5.3, the geometric mean in Theorem 1(c), (p'-1)/(p'+2) = 1/(3p-2).
* **Section 6.** (6.2), Lemma 6.1, Steps 1-5 of Lemma 6.2 including (6.5), (6.6) and the decomposition of Ψ, both cases of Theorem 2(a).
* **Section 7.** The zeros of Hγ (0.281 > 8/49 at s = 0.17), (7.1)-(7.4), Claims 1 and 2, Lemmas 7.2 and 7.3 (κN^{1-q/2} = N^q, η^qκN = 16^{-q}N^q), parts (i)-(iv), the transfer to R^n and to p > 2, the corollary.
* **Section 8.** (8.1)-(8.3), the double integral C/δ, the example Ω_1 = u_1³, Ω_2 = u_1²u_2 (m_1 = c cos φ (1 - ⅓cos²φ), m_2 = ±c/3 where cos φ = 0).
* **Section 9.** The absorption argument (the supremum is finite; C_1 does not depend on K_0), 2^kP_R ⊂ 2^{k+5}R, the use of (3.2) of [Ler13], the order of the constants, type 1, Lemma 9.1 (including 1/9 - 6c_1 ≥ 1/18), the summation over chains, Remark 9.3.
* **Section 10.** Items 1-5; one sentence has to be changed (issue 1).

## 4. Citations

Opened and compared with the text (statement, hypotheses, numbering): Nieraeth (v3; Theorem A, Proposition 3.4, Theorem 3.26, both quotations and their page numbers), Lerner ((3.1), (3.2), definition of sparse families), Lerner-Nazarov (Definition 2.1, Theorem 3.1, Remark 3.2, Section 6.1, Theorem 13.2, quotation from Section 14), Hytönen-Pérez ((1.1), (1.5), Theorem 1.3), Hytönen-Lacey (Theorem 1.1), Treil (Theorem 2.1), Janson (Theorem 5, Corollaries 3 and 4 and the remark, quotation from p. 150), Uchiyama (Corollary 2), Tsutsui (Remark 2.7 of the printed version), Reguera-Scurry (their Theorem 1.9: H is bounded and M is not, for the Cantor measure and point masses at the zeros of its Hilbert transform), Lacey-Sawyer-Uriarte-Tuero 2012 (the same measures), Cen (abstract), and the companion paper (Theorems 2 and 6, Remark 9.4, both quotations from its Section 10). They agree with the paper.

The bibliographic data of all papers in journals and proceedings were compared with the publishers' records and are correct; for Fujii 1977/78 only the reference in Tsutsui's paper was seen. The two arXiv numbers that remain after issue 2 (0911.3437, 2611.22097) belong to the cited preprints. Not opened: the two books of Stein, including the page number 210 and Chapter III, Section 3 (the multiplier formula taken from there was checked independently).

One reference must be removed, see issue 2.

## 5. Issues (all MINOR; all in `fixes.diff`)

**Issue 1 (Section 10, item 1, last sentence): the claim is too general.** Theorem 4(b), (c) assumes Ω_j(u) = Ω_j(-u) = 0 for all j. If (E) fails, then the Ω_j have a common zero u, but not necessarily at -u. So Theorem 4(c), as stated, does not cover all "such families".
Old: `By Theorem~\ref{t:char}(c) the first inequality in Theorem~\ref{t:up}(c) is false for such families.`
New: `If moreover $\Omega_j(u)=\Omega_j(-u)=0$ for all $j$ and some unit vector $u$, then the first inequality in Theorem~\ref{t:up}(c) is false for the family, by Theorem~\ref{t:char}(c).`
(With `optional.diff` the old sentence is true.)

**Issue 2 (Section 1.4 and bibliography): a withdrawn preprint is cited.** arXiv:2608.22988 was withdrawn by its author on 25 August 2026, with the comment that its Theorem 1.6 is not true. The sentence and the reference have to go. No proof uses them.
Old: `Rule \cite{Rul26} deduces sparse form bounds for an operator from its boundedness for all weights. (Both are unrefereed preprints.)`
New: `(This is an unrefereed preprint.)`
Old: the line `\bibitem{Rul26} D.~Rule, \emph{Rubio de Francia's extrapolation theorem and sparse bounds}, unrefereed preprint (2026), arXiv:2608.22988.`
New: (nothing)

**Issue 3 (after Corollary 3): exact form of the attribution.** Corollary 4 of Janson is stated for real multipliers. In the paper the kernels are real, and the odd parts of the multipliers are imaginary. The argument is the same, but the statement is not literally his.
Old: `The first sentence of (b) and statement (d) are due to Janson \cite[Corollary~4 and the remark after it]{Jan77}.`
New: `The first sentence of (b) and statement (d) are due to Janson \cite[Corollary~4 and the remark after it]{Jan77}; he considers real multipliers in place of real kernels, and the argument is the same.`

**Issue 4 (abstract): the dimension.** For n = 1 the only Riesz transform is the Hilbert transform, and then the last sentence of the abstract is false (Remark 4.3 gives the exponent 2). The condition n ≥ 2 should be repeated where the two statements on one Riesz transform begin.
Old: `For one Riesz transform $R$ we also prove $\|\mathcal A_{\mathcal S}\|\le C\|R\|^2\log(e+\|R\|)$ on $L^p(w)$.`
New: `For one Riesz transform $R$ in dimension $n\ge2$ we also prove $\|\mathcal A_{\mathcal S}\|\le C\|R\|^2\log(e+\|R\|)$ on $L^p(w)$.`

## 6. Optional: Theorem 4(b), (c) for all families without (E) (`optional.diff`)

**Statement.** Theorem 4(b), (c) holds for *every* family with (ND) that does not satisfy (E). The hypothesis Ω_j(-u) = 0 is not needed.

**Proof.** If n = 1, then (E) holds; so n ≥ 2. Let u = e_n. In the proof of (b) the zeros of the Ω_j are used in one place only, in the estimate of T f_2 on {d_+ < 1}. There x_n > 3 and y_n < 1, so z = x - y has z_n > 2. With ω = z/|z| we have 1 - ω_n = |z'|²/(|z|(|z| + z_n)) ≤ |z'|/|z|, hence |ω - e_n| ≤ 2|z'|/|z|, and Ω_j(e_n) = 0 gives |K_j(z)| ≤ C|z'||z|^{-n-1}. The value at -e_n does not enter. In the opposite direction, from Π_+ to Π_-, the differences x - y point to -e_n; but there w(y)^{-1} ≤ 1 and w(x) ≤ 1, and the double integral of |K_j(x-y)|² is at most C without any cancellation. All other steps use only (8.1). ∎

**Consequence.** For families with (ND) the exponent 4 in Theorem 4(a) can be replaced by 2 if (E) holds (Remark 4.3), and it cannot be lowered if (E) fails. The formulations in Sections 1.5 and 10 become simpler.

## 7. Optional: a partial answer to open question 1 (`optional2.diff`)

Let μ_p = max(1/(p+1), 1/(2p-1)); so λ_p < μ_p < θ_p and μ_2 = ⅓.

**(a) Lower bound (new Proposition 8.2).** For every family without (E) and every 1 < p < ∞ there are weights with [w_i] → ∞ and 4/3-Carleson families such that ‖A_S‖ ≥ c[w_i]^{μ_p}‖T‖ and ‖A_S‖ ≥ c‖T‖² on L^p(w_i). So for families with (J) and (ND) but without (E) the best exponent is at least μ_p, not only λ_p; for p = 2 the interval [¼, ⅜] becomes [⅓, ⅜].

*Idea.* Let q = p ≤ 2, ε = 1/N, δ = N^{-q}, and let u be a common zero of the Ω_j. Take the power weight |x|^{(n-ε)(q-1)} and multiply it near each point 2^k u, k ∈ Z, by (δ + 2^{3-k}|x - 2^k u|)^{-n-1}. The dual weight has nearly all its mass near 0, on N scales, and the additional mass of w lies in the directions in which all kernels vanish. The result is [w] ~ N^{2q-1}, ‖T‖ ≤ CN and ‖A_S‖ ≥ cN² for one decreasing chain of cubes. The complete proof (one page) is in the file. It uses only Hölder's inequality and the boundedness of the T_j on L^q(dx).

**(b) Upper bound (new Remark 9.5).** If the family satisfies (J) and one of its operators satisfies Re Ω(u)u_1 > 0 for u_1 ≠ 0, after a rotation, then ‖A_S‖ ≤ C([w] log(e + [w]))^{μ_p}‖T‖. This is the geometric mean of Theorem 5 for this operator (Remark 9.3; only the real part of the kernel is used) and of (5.3).

**Consequence.** For the two examples in the paper, the family Ω_1 = u_1³, Ω_2 = u_1²u_2 and the single operator Ω = u_1²(u_1 + iu_2), the best exponent is μ_p, up to a logarithm. Whether this is so for all families with (J) and (ND) but without (E) remains open.

*Numerical test* (n = p = 2, block Toeplitz form of T, graded mesh; not a proof). The quotient ‖T‖/N for N = 2, 4, 8, 16, 32 stays bounded for the kernels that vanish at u (R_1: 9.5, 9.2, 9.0, 8.9, 8.9; u_1³: 7.3 to 7.0; u_1²u_2: 3.0 to 3.1), and it grows for R_2, which does not vanish at u (9.7, 10.5, 13.9, 22.8, 42.7). This agrees with the role of the zero in the proof.

If the file is used, the introduction changes in four places (included in the diff), and the abstract could mention the third value.

## 8. Tests

Every old text occurs exactly once in the file to which it is applied. In a copy of the folder `patch -p1 < fixes.diff`, then `optional.diff`, then `optional2.diff` apply without offset or fuzz. After each step three runs of pdflatex give no warning, no overfull or underfull box and no undefined reference; the page numbers are 26, 26 and 28.

House style: author line, `pdfauthor`, the acknowledgments sentence (once), no e-mail address, no internal expressions, novelty stated with "As far as we know". In order.

After `fixes.diff` the bibliography has one entry less; `STATUS.md` should be adapted if it mentions the number.
