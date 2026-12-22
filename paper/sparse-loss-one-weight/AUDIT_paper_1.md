Curated by Paata Ivanisvili

# Paper audit 1: "Sparse operators and one family of singular integrals on a weighted space"

Object: `paper/sparse-loss-one-weight/main.tex`, draft 1, 26 pages, md5 `6fde1591d44f68f7a12b6b63d0d28cae` (the same at the start and at the end of the audit; `main.pdf` md5 `4bba117dbd1ffca1e7e297707b3d24bf` agrees with a fresh compilation).
Date: 22 December 2026, 05:59 to 07:00 PT.
Files: this report, `code_audit1/fixes.diff` (the corrections), `code_audit1/optional.diff` (a stronger statement; it needs a second check before it is used).
Not opened: the files `blind_*` of the target and the report of the other paper auditor. The blind reconstruction of the target was still running when this report was written; nothing here depends on it.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 4.**

All five theorems, the corollary, the proposition, all lemmas and all remarks were re-derived line by line, in two separate readings. No error was found in a proof. The four corrections concern one sentence in the list of open questions that says too much, one citation of a withdrawn preprint, the exact form of one attribution, and one missing hypothesis on the dimension in the abstract.

## 2. Statements that had been checked by one side only

| Statement | Result |
|---|---|
| Lemma 2.1 (short proof with Lebesgue points and dilations) | complete and correct |
| Lemma 2.3 (short proof with the numbers t_j) | complete and correct; constant 16/δ |
| Remark 4.3, [w] ≤ C‖T‖^p under (E), including its use of Step 1 for arbitrary cubes | complete and correct |
| Lemma 6.1(a) (g_i = h_i^{2/p} h^{1-2/p}, Hölder twice) | complete and correct |
| Lemma 6.2, the signum part (Step 4) and the shorter proof as a whole | complete and correct |
| Proposition 7.1(iii) | complete and correct. Not circular: it uses Theorem 1(c) for H (proved in Section 5) and part (ii), whose proof does not use (iii). Exponents: (3q-2)/4 + (6-3q)/4 = 1 |
| Remark 8.1 (Schur test for the blocks) | complete and correct; n ≥ 2 is used where it is said |
| Remark 9.2 (Hölder over the generations g < m) | complete and correct |
| Remark 9.4 (Banach function spaces) | correct, given Proposition 3.4 and Theorem 3.26 of [Nie], which were compared with the source |

The proof of the second quotation in Remark 4.3 ("for p = 2 this is (1.5)") is covered by the same check.

## 3. What was checked in each section

* **Section 1.** Every claim of the abstract and of the introduction was compared with the theorems. The dichotomy, the values for p = 2, the exponent 3 "from Theorems 1(a) and 4(a) alone", the two examples in dimension 2 and the statements (1)-(3) on the theorem of [Nie] are correct. The criticism of the chain on p. 27 of [Nie] is fair: Proposition 3.4 there gives [w]_2 ≤ C‖T‖², not [w]_2 ≤ C‖T‖. It is limited to the exponent, and it says what remains true.
* **Section 2.** Thin families, the use of the testing theorem with coefficients 1/|R|, principal cubes, Lemma 2.4 (κ = 1/t'), Lemma 2.5.
* **Section 3.** The permutation q ↦ q*, both random-sign arguments, [w] ≤ CN^{2p}, the reduction by rotation, the exponents in Theorem 1(a) for p ≥ 2 and by duality for p ≤ 2.
* **Section 4.** The splitting procedure (side at most (4A+5)t, growth of both averages by a factor ≥ 3), the factor (4/3)^k 3^{-k} = (4/9)^k, both cases of (4.6).
* **Section 5.** Lemma 5.1 (the logarithmic singularity at the boundary of 2W is compensated by φ ≤ Cd/ℓ), the probabilities in Lemma 5.2 (sum ≤ 11n·2^{-r_0/2}), the bounds ½ℓ_W ≤ dist ≤ 5ℓ_W in Lemma 5.3, the geometric mean in Theorem 1(c), (p'-1)/(p'+2) = 1/(3p-2).
* **Section 6.** (6.2), Lemma 6.1, Steps 1-5 of Lemma 6.2 including (6.6), (6.7) and the decomposition of Ψ, both cases of Theorem 2(a).
* **Section 7.** The zeros of Hγ (0.281 > 8/49 at s = 0.17), (7.2)-(7.5), Claims 1 and 2, Lemmas 7.2 and 7.3 (κN^{1-q/2} = N^q, η^qκN = 16^{-q}N^q), all three parts of (ii), (iii), (iv), the transfer to R^n and to p > 2, the corollary.
* **Section 8.** (8.1)-(8.4), the double integral C/δ, the example Ω_1 = u_1³, Ω_2 = u_1²u_2 (m_1 = c cos φ (1 - ⅓cos²φ), m_2 = ±c/3 where cos φ = 0).
* **Section 9.** The absorption argument (𝔸 is finite; C_1 does not depend on K_0), 2^kP_R ⊂ 2^{k+5}R, the use of (3.2) of [Ler13], the order of the constants, type 1, Lemma 9.1 (including 1/9 - 6c_1 ≥ 1/18), the summation over chains, Remark 9.3.
* **Section 10.** Items 1-5; one sentence has to be changed (issue 1).

## 4. Citations

Opened and compared with the text (statement, hypotheses, numbering): Nieraeth (v3; Theorem A, Proposition 3.4, Theorem 3.26, both quotations and their page numbers), Lerner ((3.1), (3.2), definition of sparse families), Lerner-Nazarov (Definition 2.1, Theorem 3.1, Remark 3.2, Section 6.1, Theorem 13.2, quotation from Section 14), Hytönen-Pérez ((1.1), (1.5), Theorem 1.3), Hytönen-Lacey (Theorem 1.1), Treil (Theorem 2.1), Janson (Theorem 5, Corollaries 3 and 4 and the remark, quotation from p. 150), Uchiyama (Corollary 2), Tsutsui (Remark 2.7 of the printed version), Reguera-Scurry (their Theorem 1.9: H is bounded and M is not, for the Cantor measure and point masses at the zeros of its Hilbert transform), Lacey-Sawyer-Uriarte-Tuero (the same measures), Cen (abstract), and the companion paper (Theorem 6, Theorem 2, Remark 9.4, both quotations from its Section 10). They agree with the paper.

The bibliographic data of 15 of the printed papers were compared with the publishers' records (Buckley, Coifman-Fefferman, Fefferman-Stein 1971, Hytönen-Lacey, Hytönen-Pérez, Janson, Lacey-Sawyer-Uriarte-Tuero 2012, Lerner, Lerner-Nazarov, Nieraeth, Petermichl, Reguera-Scurry, Treil, Tsutsui, Uchiyama) and are correct. The data of the other classical references were not compared with a record; they agree with the usual citations. Page 210 of Stein's book (1993) was not opened.

One reference must be removed, see issue 2.

## 5. Issues (all MINOR; all in `fixes.diff`)

**Issue 1 (Section 10, item 1, last sentence): the claim is too general.** Theorem 4(b), (c) assumes Ω_j(u) = Ω_j(-u) = 0 for all j. If (E) fails, then the Ω_j have a common zero u, but not necessarily at -u. So Theorem 4(c), as stated, does not cover all "such families".
Old: `By Theorem~\ref{t:char}(c) the first inequality in Theorem~\ref{t:up}(c) is false for such families.`
New: `If moreover $\Omega_j(u)=\Omega_j(-u)=0$ for all $j$ and some unit vector $u$, then the first inequality in Theorem~\ref{t:up}(c) is false for the family, by Theorem~\ref{t:char}(c).`
(The sentence is true as it stands if Theorem 4(b) is strengthened as in Section 6 below.)

**Issue 2 (Section 1.4 and bibliography): a withdrawn preprint is cited.** arXiv:2608.22988 was withdrawn by its author on 25 August 2026, with the comment that its Theorem 1.6 is not true. This is a result of the kind that the paper describes. The sentence and the reference have to go. No proof uses them.
Old: `Rule \cite{Rul26} deduces sparse form bounds for an operator from its boundedness for all weights. (Both are unrefereed preprints.)`
New: `(This is an unrefereed preprint.)`
Old: the line `\bibitem{Rul26} D.~Rule, \emph{Rubio de Francia's extrapolation theorem and sparse bounds}, unrefereed preprint (2026), arXiv:2608.22988.`
New: (nothing)

**Issue 3 (after Corollary 3): exact form of the attribution.** Corollary 4 of Janson is stated for real multipliers. In the paper the kernels are real, so the odd parts of the multipliers are imaginary. The argument is the same, but the statement is not literally his.
Old: `The first sentence of (b) and statement (d) are due to Janson \cite[Corollary~4 and the remark after it]{Jan77}.`
New: `The first sentence of (b) and statement (d) are due to Janson \cite[Corollary~4 and the remark after it]{Jan77}; he considers real multipliers in place of real kernels, and the argument is the same.`

**Issue 4 (abstract): the dimension.** For n = 1 the only Riesz transform is the Hilbert transform, and then the last sentence of the abstract is false (Remark 4.3 gives the exponent 2). The restriction n ≥ 2 should be repeated where the two statements on one Riesz transform begin.
Old: `For one Riesz transform $R$ we also prove $\|\mathcal A_{\mathcal S}\|\le C\|R\|^2\log(e+\|R\|)$ on $L^p(w)$.`
New: `For one Riesz transform $R$ in dimension $n\ge2$ we also prove $\|\mathcal A_{\mathcal S}\|\le C\|R\|^2\log(e+\|R\|)$ on $L^p(w)$.`

## 6. Optional: a stronger Theorem 4(b), (c) (`optional.diff`, to be applied after `fixes.diff`; needs a second check)

**Statement.** Theorem 4(b), (c) holds for *every* family with (ND) that does not satisfy (E); the hypothesis Ω_j(-u) = 0 is not needed.

**Proof.** If n = 1, then (E) holds, so n ≥ 2. Let u = e_n. In the proof of (b) the zeros of Ω_j are used in one place only, in the estimate of T f_2 on {d_+ < 1}. There x_n > 3 and y_n < 1, so z = x - y has z_n > 2. With ω = z/|z| we have 1 - ω_n = |z'|²/(|z|(|z| + z_n)) ≤ |z'|/|z|, hence |ω - e_n| ≤ 2|z'|/|z|, and Ω_j(e_n) = 0 gives |K_j(z)| ≤ C|z'||z|^{-n-1}. The value at -e_n does not enter. In the opposite direction (from Π_+ to Π_-) the differences x - y point to -e_n, but there w(y)^{-1} ≤ 1 and w(x) ≤ 1, and the double integral of |K_j(x-y)|² is at most C without any cancellation. All other steps use only (8.1). ∎

**Consequence.** For families with (ND) the best exponent in [w]_{A_2} ≤ C‖T‖^a is a = 2 at most if (E) holds (Remark 4.3), and it is 4 if (E) fails. The sentence in Section 10, item 1, becomes true for all families there, and Sections 1.5 and 10, item 3, can be formulated with (E).

**A second, smaller addition** (same file; Section 10, item 1). For the family Ω_1 = u_1³, Ω_2 = u_1²u_2 of Section 8 and p = 2 the interval [¼, ⅜] can be replaced by [¼, ⅓], up to a logarithm. Indeed Ω_1(u)u_1 > 0 for u_1 ≠ 0, so by Remark 9.3 ‖A_S‖ ≤ C‖T_1‖² log(e + ‖T_1‖) ≤ C N² log(e + N), and by (5.5) ‖A_S‖ ≤ C[w]^{1/2}N^{1/2}. The product of the powers ⅓ and ⅔ of the two bounds is C[w]^{1/3} N (log(e + N))^{1/3}, and N ≤ C[w].

## 7. Test of the two files

Every old text occurs exactly once in `main.tex`. `patch -p1 < fixes.diff` inside a copy of the folder applies without offset or fuzz; three runs of pdflatex give 26 pages, no warning, no overfull or underfull box, no undefined reference. The same holds for `optional.diff` applied after it.

House style: author line, `pdfauthor`, the acknowledgments sentence (once), no e-mail address, no internal expressions, novelty stated with "As far as we know". In order.

After `fixes.diff` the bibliography has 25 entries; `STATUS.md` should be adapted if it mentions the number.
