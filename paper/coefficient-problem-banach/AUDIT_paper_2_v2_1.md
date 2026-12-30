Curated by Paata Ivanisvili

# Hostile paper audit 2 — paper/coefficient-problem-banach, Section 8 (problem N142), and the changed sentences of version 2.1

Auditor 2. Started 2026-12-29 17:16 PST, finished 17:17 PST. Text audited: commit a7c12aa6e, `paper/coefficient-problem-banach/main.tex`, md5 `7f41cdc2e9fc33ce1a128a9c475eb02e`, version 2.1.
Not read: any other report on this target (`audit_*`, `blind_reconstruction_*`, `AUDIT.md`, `*_paper_1.md`).

## Verdict: ACCEPT WITH FIXES (only wording; no change of a statement or of a proof is necessary)

Proposition 8.1 is correct as stated, with the stated constants. Remark 8.2(a) and (b) are correct. The changed sentences of the abstract and of the introduction do not claim more than is proved, with one small inaccuracy (Issue 1). No fatal, no major issue.

## Table: place – what was checked – result

| Place | What was checked | Result |
|---|---|---|
| Hypothesis | "finitely C_0-large" is defined for a_j > 0 with sum of squares 1; used for b_j > 0 with arbitrary sum (scaling) | correct, b_j ≥ (1+ε)a_j > 0 |
| Order of choices | n_1, F_1, n_2, F_2, …: F_i needs n_i and S_(i−2); n_(i+1) needs S_i, a_1..a_(n_i) and nothing later | correct, no circularity |
| Start | i = 1: S_(−1) = 0; i = 2: S_0 = 0, tail beyond n_1; J_1 not empty | correct |
| (8.2) and the line after it | |x_j(F_i)+x_j(S_(i−2))| ≥ b_j − |x_j(S_(i−2))| = (1+ε)a_j | correct |
| (8.3) | both tails tend to 0 as n_(i+1) → ∞ (second one: Bessel for the fixed element S_i); right side positive, independent of n_(i+1) | correct |
| (8.4) | J_(i+2) lies beyond n_(i+1); Minkowski in ℓ²(J_(i+2)); exponent 2^(−(i+2)) | correct |
| Norms | ‖F‖ ≤ (1+ε)C_0|a| + ε(2^(−3)+2^(−5)+…) = … + ε/6; ‖F'‖ ≤ ε/4 + ε(2^(−4)+2^(−6)+…) = ε/3 | correct |
| Lower bounds | j ∈ J_i, j ≤ n_i ≤ n_(i+2s−2), ‖x_j‖ ≤ 1; error ≤ εa_jΣ_(s≥1)2^(−(i+2s)) ≤ εa_j/6 | correct |
| Degenerate cases | finite J (one element suffices); some a_j = 0 (drop these indices, the subfamily is still finitely C_0-large and Bessel); ε → 0 (F and F' change) | no problem; Issue 1 |
| Role of completeness | convergence of the two series in X | used, X is a Banach space |
| Weak* sentence | {y ∈ X*: |y(F)| < 1, |y(F')| < 1} contains no x_j/a_j | correct; Issue 3 |
| Remark 8.2(a) | bad λ for one j: |λ + x_j(F)/x_j(F')| < η_ja_j/|x_j(F')| ≤ 2η_j; other j: |x_j(F')| < a_j/2 forces |x_j(F)| ≥ a_j; area Σ4πη_j² < π; Ση_ja_j < ∞ by Cauchy–Schwarz; Ball's theorem needs inf‖x_j‖ > 0, true with 1/C_0 | correct; wording, Issue 2 |
| Remark 8.2(b) | notation of the proof of Proposition 7: x_0(F) = 1 ≥ 1/2; |l|/r_n ≥ n/r_n for |l| ≥ n; n/r_n = 2^(−n−4)/n → 0, so F' ∈ ℝ⊕c_0; x_(n,l)(F') = a_(n,l). Proof of Proposition 7(ii) re-read | correct |
| Abstract, last but one sentence | "If all finite problems have solutions of bounded norm …" | correct (Bessel inequality and square-summable a_j are assumed in the first sentences) |
| Abstract, shortened sentences | compared with Theorems 1, 2, 4, 6 and Corollaries 3–5, 7 | no change of meaning |
| Section 1.2, 1.4, 1.6 | new sentences | correct, Issue 1 |
| Reference [Kad] | journal page and arXiv:math/0312131 opened: Mat. Fiz. Anal. Geom. 11 (2004), no. 2, 161–168; content as described | correct |
| Built PDF | undefined references | none |

Attempts at a counterexample. (1) Removing the gap: with one element the norms satisfy only ‖F_i‖ ≤ C_0(α_i + ‖F_(i−1)‖), which may grow like C_0^i; so the gap is really used and the proof does not give one element. (2) Without completeness: finite linear combinations of an orthonormal system in ℓ² are finitely 1-large, and no pair F, F' of finite sums works for infinitely many a_j > 0; so completeness is needed, as assumed. (3) Without Bessel (example of Proposition 7) the tail in (8.3) need not converge: Σ_l|x_(n,l)(f)|² is of order r_n; the proposition is not claimed there.

## Issues

**Issue 1 (minor).** Section 1.2, paragraph after Corollary 5: "under the assumptions of Corollary 5 there are for all square-summable (a_j) elements F, F' …". The assumptions of Corollary 5 contain a condition on (a_j) (formula (1.5)) and a number γ, and exactly this condition is not needed. Replacement:

```latex
Nothing is lost if one allows two elements of $X$: if $X$ and $\{x_j\}$ satisfy \eqref{eq:B} and $X$ is finitely $C_0$-large with respect to $\{x_j\}$, then for all square-summable $(a_j)$ there are $F,F'\in X$ with $\max(|x_j(F)|,|x_j(F')|)\ge a_j$ for all $j$, and the norm of $F'$ can be made as small as one wishes (Proposition~\ref{prop:two}, added in version~2.1).
```

**Issue 2 (cosmetic).** Remark 8.2(a): "Combinations F+λF' with a scalar λ do not help." What is shown is that the argument which counts the bad λ gives nothing new. It is not shown that no combination of suitably chosen F, F' can work. Replacement of the first two sentences:

```latex
(a) We do not know how to get one element from two. The simplest attempt, a combination $F+\lambda F'$ in which the scalar $\lambda$ is found by measuring the set of bad values, gives nothing new.
```

**Issue 3 (cosmetic).** "The proposition can be stated in terms of the weak* topology". The statement on the weak* topology is a consequence (the norms are lost). Replacement:

```latex
The proposition has a consequence for the weak$^*$ topology: under its hypothesis $0$ is not a weak$^*$ cluster point of the sequence $x_j/a_j$ in $X^*$, and two elements of $X$ are enough to separate $0$ from it.
```

**Issue 4 (cosmetic, credit; optional).** In a real Hilbert space, for unit vectors and without the Bessel inequality, "two elements are enough" is contained in the cited paper: Kadets proves Theorem 3.1, (c) ⇒ (a), by passing to the complexification and applying Ball's complex plank theorem, and one complex functional is a pair of real ones. One may add after the reference to [Kad]:

```latex
In a real Hilbert space Kadets passes to the complexification and uses the complex plank theorem \cite{Ba01}. This gives for unit vectors $v_j$ and $\sum_ja_j^2\le1$, without the Bessel inequality, two elements $h,h'$ of norm at most $1$ with $\max(|\langle h,v_j\rangle|,|\langle h',v_j\rangle|)\ge2^{-1/2}a_j$ for all $j$.
```

**Issue 5 (cosmetic).** Proposition 8.1 is stated for a_j > 0 and an infinite sequence. The introduction speaks of all square-summable families. Add before the proof:

```latex
Indices with $a_j=0$ can be omitted, and for a finite family one element is enough.
```

## Own derivation of the decisive step

Let α_i = (Σ_(j∈J_i)a_j²)^{1/2} and let τ_i(m) = (Σ_(j>m)|x_j(S_i)|²)^{1/2}, which tends to 0 as m → ∞ because S_i ∈ X is fixed and Σ_j|x_j(S_i)|² ≤ ‖S_i‖². The element F_(i+2) solves the finite problem on J_(i+2) ⊂ (n_(i+1), ∞) with right side (1+ε)a_j + |x_j(S_i)|. So ‖F_(i+2)‖ ≤ C_0[(1+ε)(Σ_(j>n_(i+1))a_j²)^{1/2} + τ_i(n_(i+1))]. The number n_(i+1) is chosen after S_i and after a_1, …, a_(n_i) are known, so this can be made smaller than any prescribed positive number that depends on these data only, for example ε2^(−(i+2))min{1, a_1, …, a_(n_i)}. On J_i the sum S_i has |x_j(S_i)| ≥ (1+ε)a_j, and everything that is added later to the same element is at most Σ_(s≥1)‖F_(i+2s)‖ ≤ εa_jΣ_(s≥1)2^(−(i+2s)) ≤ εa_j/6 in the j-th coefficient. The blocks of the other parity do not enter. This is the whole proof. The size of the first solution is (1+ε)C_0(Σ_(j≤n_1)a_j²)^{1/2} for F and at most ε/4 for F'. ∎

Does the proposition answer the question of the sheet? No, and the paper says so: the question asks for one element. The new information is that the obstruction is not a weak* cluster point phenomenon with infinitely many elements; it is an interaction of neighbouring blocks.

Novelty: a search (coefficient problem, large spaces, two functions, weak* cluster points of functionals, plank theorems; Verreault's survey, version 2, Sections 3.3 and 5.3) gave no earlier statement for general Banach spaces. The claim "new as far as we know; its proof is an elementary construction with blocks and gaps" is a fair description.
