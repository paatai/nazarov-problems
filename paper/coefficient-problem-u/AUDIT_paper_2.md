Curated by Paata Ivanisvili

# Paper audit 2: "Large spaces and the coefficient problem for uniformly convergent Fourier series"

**Audited file.** `paper/coefficient-problem-u/main.tex`, md5 `de680d32e9b07348304bdd64c14ab4c6` (17 pages), read from 03:21 PT, 22 December 2026. The file did not change during the audit.
**This version of the report.** Final version, 03:57 PT. The report of the first auditor was not opened.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 1.

- Every proof was read line by line and all constants were recomputed. All proofs are complete and correct.
- Theorem 1 answers Nazarov's question on U(𝕋) as it is printed (Section 2 below).
- The one issue is a missing step in a remark on open questions (Section 8, item (2)). The claim made there is true; the diff adds the argument.
- `code_audit2/fixes.diff`, md5 `f2fc26e0e89c13e8f16d4f46b80eaf6e`: tested on a copy; `patch -p1` applies, 17 pages, no warnings, no overfull lines.

## 1. The issue

**MINOR 1 (Section 8, item (2), last sentence).** The text shows that a space X with a finite cost A(δ) satisfies the dual condition for every family with (1.2) and (1.4), and concludes: "So a negative answer would disprove Nazarov's conjecture on the dual condition."

A negative answer to question (2) means only that no constant C(β) serves for all families, because Theorem 3 is a uniform statement. For each k there is then a family Ψ^(k) for which X is not k-large. This is not yet one space and one family for which the space is not large, and one cannot simply take the union of the families in the same space.

The conclusion is nevertheless correct, by gluing:
- The constant in the dual condition is c = 1/(2B·A(1/(2B))) and depends only on β and A(·), so it is the same for all k.
- Let X̃ be the space of functions F on T × ℕ, with the measure 2^{−k}μ on T × {k}, and ‖F‖² = Σ_k 2^{−k}‖F(·,k)‖²_X. Then ‖F‖_2 ≤ ‖F‖_X̃. The functions 2^{k/2}ψ_j^(k) on T × {k} (and 0 elsewhere) satisfy (1.2).
- *Dual condition.* Given b_{kj} > 0 with Σb² = 1, let β_k² = Σ_j b_{kj}², choose f_k ∈ X with ‖f_k‖_X = 1 and Σ_j b_{kj}|(f_k,ψ_j^(k))| ≥ cβ_k, and put F(·,k) = 2^{k/2}β_kf_k. Then ‖F‖ = 1 and the dual sum is at least Σ_k β_k·cβ_k = c.
- *Not large.* If X̃ were C-large, then for sequences supported on the k-th block the function 2^{−k/2}F(·,k) would show that X is C-large with respect to Ψ^(k), which is false for k ≥ C. So X̃ is not large, by Lemma 2.2.

This is the construction of Proposition 3.6 of the companion preprint [LS]. The diff states it in three sentences.

- Old text (occurs once): `So a negative answer would disprove Nazarov's conjecture on the dual condition.`
- New text: see `code_audit2/fixes.diff`.

## 2. Does Theorem 1 answer Nazarov's question?

Yes. Compared with the author's English text (the file cited in the bibliography) and with the sheet N139:
- *"Large"*: for every sequence of positive a_j with Σa_j² = 1 some F ∈ X has |(F,ψ_j)| ≥ a_j for all j. Same definition; Theorem 1 gives more (a_j ≥ 0, Σa_j² ≤ 1, a bound for the norm).
- *Norm of U(𝕋)*: supremum of ‖S_{n,m}f‖_∞ over all n ≤ m. Same as (1.3). This is also the norm in Kislyakov's Theorem 4.
- *Hypotheses*: ‖Σa_jψ_j‖_2 ≤ (Σa_j²)^{1/2} and ∫|ψ_j| ≥ β > 0, no orthogonality. Same as (1.2) and (1.4).
- *Scalars*: Nazarov works with real functions. For 𝕂 = ℝ the theorem gives a real F.
- The hypothesis (1.4) is necessary (one-point sequences), so Corollary 2 is a complete characterization.

## 3. Proofs

"Complete" means: read as a referee, every inequality recomputed, no gap found. The statements marked ● are those with the fewest earlier checks according to `STATUS.md`.

| Statement | Result | Points recomputed |
|---|---|---|
| Lemmas 2.1, 2.2 | complete | weak continuity of L on balls; constant 1/C; the passage from "large" to "C-large" with a_j ≥ 0 |
| Lemma 2.3 | complete | Kislyakov's Theorem 4 with the parameter δ²/4: ‖f−G‖ ≤ δ/2, 1+log(4/δ²) ≤ C log(1/δ) for δ ≤ ½; Fejér means do not increase the norm (1.3); real parts |
| Theorem 1, construction | complete | nested boxes, both comparisons admissible, weak upper semicontinuity |
| Theorem 1, Step 1 | complete | all terms with q cancel; 2ε_k/κ_k = 16^{−k} |
| Theorem 1, Step 2 | complete | measure of the exceptional set at most (256/27)·β²/4096 < β²/4; β²/8 − β²/16 = β²/16 |
| Theorem 1, Step 3 and conclusion | complete | (33/32)/128 < 1/100; λ_k/ε_{k+1} = 2^{4k+13}/β; Σ2^{−k}(4k+14) = 36; 1/16 − 1/100 > 1/20 |
| Corollary 2 | complete | |
| ● Remark 3.1 | correct | (a) the factor μ(E)^{1/2}: (1.2) and (1.4) hold in L²(μ_E), completeness of the space, G = 0 off E because \|G\| ≤ \|f\|. (b) Corollary 1 and Theorem 1 of [Ki95] give the hypothesis; their constants do not depend on E |
| Remark 3.2 | correct | (1.2) from Σcos(2πj/n) = 0 for n ≥ 2; ∫\|ψ_j\| = 4/(π√n); ‖F‖ ≥ √2·n/π ≈ 0.73β^{−2} |
| ● Lemma 4.1 | complete | case \|x\| ≤ 2(\|y\|+\|e\|): 2min·4max = 8\|y\|\|e\|; other case: the segment stays outside the disc of radius \|x\|/2, bound 2 |
| ● Theorem 3 (all θ > 0; exp(bδ^{−α}), α < 2/3) | complete | λ_{k+1} ≤ λ_k; δ_k = c_1c_2β³(k+1)^{−3/2−2τ}/51200; 160β^{−2}ε_k = κ_kr_k; exceptional set ≤ β²/1600; 3/320 < 1/16 − 1/20; the order of the induction ((c) for k−1, then (a), (b), (c) for k) is sound; the constant is C(β,b,α)·A, respectively C(θ)β^{−3−3θ}A |
| Corollary 4 | complete | Hölder with t = t(q) < 1 |
| ● Proposition 4.2 | complete | (i)⇒(ii) by support functions. One block: Hessian of χ in [0,2]; ε_{k+1}/λ_k = β³/(12800n^{3/2}); ‖h_0‖² ≤ 3η²/2; 320β^{−2}+2 ≤ 400β^{−2}; 16n/Λ² = β²/4; 3/(32√n) < 1/32 − 1/40 for n ≥ 400; ε_n = qη. Iteration: N = 5n2^n, ν^m ≥ (ν/20)b_j^ς, 1+ς ≤ 2/p |
| Proposition 5.1 | complete | subharmonic function v, maximum principle, derivative at ζ = 1; constant kβ²/M; weak* compactness for infinite families |
| ● Proposition 5.2 | complete | compactness of Σ, Σ'; subgradients at the points of a net, extension by Hahn–Banach, Goldstine for the finitely many points e_l; total error δ/2 + 4Λρ = δ; δ_m is defined by finitely many conditions because m_j → ∞; Σ_{m≥n}p_m = 1/n; 2√2 < 3 |
| ● Theorem 5, first case | complete | Λ = 2C_0²(M+1), κ = kβ²/C_0², bound 6C_0⁴(M+1)k^{−1}β^{−2} |
| ● Theorem 5, second case, (5.4), (5.5) | complete | adjoint operator, little Grothendieck theorem with (π/2)^{1/2}, singular part removed along E_n, (5.5) by duality in L²(φdν), g = 0 on {φ = 0}; second derivative by Cauchy–Schwarz; κ = β²/(2C_0²(1+K²)); bound 3πC_0³(1+K²)β^{−2} |
| Corollary 6, Section 5.4 | correct | constant ½ for L¹ over ℂ: I(r) = 1 + r²/4 + …, I(r) = rI(1/r), Minkowski's inequality in the right direction |
| ● Proposition 5.3 (with the new last step) | complete | ‖f(w)‖ ≤ 1 by Abel summation; ‖F_w‖_U ≤ 3; f'(w)(F_w) = (1−\|w\|²)^{−1}; kernel 1+cos s; χ ∈ C¹ with integrable Laplacian, so the circular means may be moved to χ; formula for Δχ; ∫\|Δχ\| ≤ 4π(2+τ) ≤ 12π; ∫(1−\|w\|²)^{τ−1} = π/τ; monotone convergence as r → 1 |
| Lemmas 6.1, 6.2 | complete | (1−δ)² ≤ ĝ(n)/Λ_k ≤ (1−δ)^{−1} on Σ_k ∪ Σ_{k+1}; Λ_k^{−2} ≤ 2^k since k_i ≥ i; second sum δ/√2; 2√2 + 1/√2 < 4; the case k = 0 |
| Theorem 7, Remark 6.3 | complete | 8δ ≤ η; compactness of G ↦ g*G; (b) with η = c/4 |
| Theorem 8 (a) | complete | separation in ℝ^I; P ≥ c'²s/24 (Paley–Zygmund); s/6 + s/6 = s/3; 12·2·24 = 576 |
| Theorem 8 (b), Remark 7.1 | complete | mass c²/4, with one of two signs c²/8; sum of the norms at most 32c^{−3}; later corrections vanish at the repaired indices |
| Section 8 | correct after MINOR 1 | (3): cotype 2 gives the dual condition; (4): Theorem 7(b) with Proposition 3.5 of [LS] |

Remark on Theorem 3: the proof uses for f only |f| ≤ 1 and for g only (1.7); nothing depends on the family except β.

## 4. Citations

Seen in the original (or in the author's version named in the bibliography) and correct as used:
- **Nazarov**: definition, conjecture and the sentence on what people believe, the case of finite subsystems, the partial result for U(𝕋) with γ > 2 and the mistake he mentions, the support problem, the bound for L^p, the example (Part 2, Remark 1), and the quotation (word by word). The page numbers of the Russian original (272, 273, 282, 283, 284, 286) could not be checked, because the full text on Math-Net was not reachable at the time of the audit; the volume, the number and the pages 272–287 are correct.
- **Kislyakov 1995**: properties A1, A2 and Theorem 1 (p. 179), Corollary 1 (p. 181), norm of U^∞ and Theorem 4 (p. 183), the role of Carleson's theorem (pp. 183, 186).
- **Kislyakov 1988**: introduction (Sidon; the result of 1981 for U(𝕋)), Part II, Theorem 4.
- **Lust-Piquard 1997**: Theorem 5 (finite trace, Bessel inequality in L²(τ), constant 16C²β^{−3}τ(1)), Theorem 3(d) with its proof by a multiplier with slowly decreasing coefficients; it refers to the original paper of de Leeuw, Katznelson and Kahane for this device.
- **Bourgain–Davis 1986**: (3.2) is (1.8) of the paper for 𝕂 = ℂ; Theorem 3.2; the statement that L¹/H¹ has no such renorming is attributed there to Davis, Garling and Tomczak-Jaegermann, as in the paper.
- **Ball, Handbook** (author's version): Theorems 12 and 16, §3.4 (the question and the guess "cotype 2").
- **Pisier**, arXiv:1101.4195: Theorem 5.2, constant (π/2)^{1/2} for real scalars.
- **Verreault**, arXiv:2203.05540v2, §5.3: treats L^p, L^∞ and the matrix version; the question on U(𝕋) is not mentioned, so "reports no progress" is correct.
- **[LS]**: Question 1.4, Theorem 1.5(a), Propositions 3.5 and 3.6; the description in Section 1.5 and the question in Section 8, item (4), agree with them. **[HI]**: H^∞ and the disc algebra.

Seen only as quoted in other papers: Davis–Garling–Tomczak-Jaegermann, Corollary 4.2 and Theorem 4.3; Lee, Corollary 4.2 (both in arXiv:1701.03823 and Bourgain–Davis). Not opened: de Leeuw–Katznelson–Kahane, Kislyakov 1981, Ekeland, Borwein–Preiss, Yosida–Hewitt (standard facts).

Bibliographic data: compared with Crossref for all items that are recorded there, and with the reference lists of Kislyakov 1988 and Nazarov for [dLKK] and [Ki81], which are not; no error found.

## 5. Novelty

Searched on 22 December 2026, 03:21–03:56 PT:
- arXiv, Crossref (including posted content), zbMATH, HAL, DataCite (Zenodo), the preprint server Hexagon: coefficient problem with Bang, large spaces with Bessel systems, uniformly convergent Fourier series with coefficients or majorants, plank problem with cotype 2, de Leeuw–Kahane–Katznelson. No competing result.
- World Research State: the two public index files (titles of 12195 papers; 17678 questions with short answers) for the same terms; the full texts of its papers were not searched. No relevant hit.
- The project's own sweeps of the same day (`catalog/recheck/sweep3_F.md`, `sweep3_G_he.md`) also report nothing for N139, N141, N142.

Recent papers near the subject, none of which treats general Bessel families in U(𝕋) or the two general questions: M. Saucedo, S. Tikhonov, J. Anal. Math. 158 (2025), 779–800, arXiv:2503.14133 (the theorem of de Leeuw, Kahane and Katznelson for smoothness spaces); L. Liehr, M. Taylor, P. Yu, arXiv:2608.12280 (inner products of Bessel sequences as correlations of bounded functions).

*Not seen:* S. V. Kislyakov, Banach spaces and classical harmonic analysis, Handbook of the Geometry of Banach Spaces, Vol. 1 (2001), 871–898 (no access; the hostile audit of the target had none either). It appeared four years after Nazarov's paper and is the one place in the literature where a remark on this question could still be hidden. The survey of 2025 (§5.3), which is later, reports nothing.

With this reservation the words "as far as we know … new, except for the special cases that we have mentioned" are justified.

## 6. Claims and house style

- The abstract and the introduction claim nothing beyond the theorems. The statements agree with the sheets N139, N141 and N142 and with the two `AUDIT.md` files. The open parts (general dual condition, general finite subfamilies, arbitrary finite cost, best power of β) are named as open.
- Credit is fair: Nazarov's method, Kislyakov's correction theorem, Lust-Piquard, Ball, Davis–Garling–Tomczak-Jaegermann, Ekeland and Borwein–Preiss for the quadratic terms.
- Author line and `pdfauthor` are exactly "Curated by Paata Ivanisvili"; the disclosure sentence occurs exactly once, in the Acknowledgments; no other tools, companies or persons of the project are named; no e-mail address; Creator and Producer of the PDF are empty. No internal jargon.
- All references are cited, all labels resolve, no undefined symbols found.
