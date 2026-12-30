Curated by Paata Ivanisvili

# Hostile paper audit 1: N055, growth along a sequence of radii

- Audited file: `paper/reflectionless-growth/main.tex`, version 3, md5 8cbb27892ded559bc9a118406006597e (commit df0008d9b), 31 pages.
- Scope: Theorem 3, Section 14 (all of it, with Remarks 14.21–14.23), and all sentences changed in version 3 (abstract, 1.1, 1.3, 1.4, 1.6, 1.7, 1.8, 13).
- Auditor 1 of 2, independent; no other report on this target was read. Started 29 December 2026, 16:59 PT, finished 29 December 2026, 17:08 PT.
- Programs in `riesz_code_audit1/`: `n055_poly_check.py` (Lemma 14.7, exact, written independently of the paper's script), `n055_multipliers.py` (Lemma 14.12(ii) against direct quadrature; condition (14.2) in the cases (a)–(d); Remark 14.22(a)), `n055_remark_b.py` (Remark 14.22(b)), `n055_form_montecarlo.py` (Proposition 14.9 on point clouds).

## 1. Verdict: ACCEPT WITH FIXES (no fatal, no major issue; one minor credit fix, five cosmetic)

Theorem 3 is proved completely. All constants are chosen in a consistent order, the end points are treated correctly, and the statement about what is open is correct everywhere. The paper says clearly that Question 10.4 (all large R) is not answered. The only substantial remark is a credit: not only the inequality but also the diagonalization, and formula (i) of Lemma 14.12, are in Eilertsen's article.

## 2. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| Abstract, 1.1, 1.3, 1.4, 1.7, 13 | ranges for exponents above s/2: 2 < s < 8; s > 2 and s ≥ d−7; s > 2 and d ≤ 19; open: s = 2 (d ≥ 4), 8 ≤ s < d−7 (d ≥ 20); comparison with the companion paper (Theorem 3(b), Corollary 4(a) there, read) | correct and consistent |
| Theorem 3 from Lemma 14.4 and Proposition 14.3 | choice of κ in (g, s−1); d ≤ 19 ⇔ s−1 ≤ s+18−d; (iii): (s+1)/2 < s−1 ⇔ s > 3, and s = 3 separately | correct |
| Parameters | σ > 1 ⇔ s < d−1; σ+τ = d/2; β = κ+γ; s−β = 1+γ | correct |
| Lemma 14.6 | digamma series, signs of θ', θ''; concavity in y; (i), (ii) | correct |
| Lemma 14.7 | complete recomputation in exact arithmetic: all ten coefficients and the formula for p_0 | correct |
| Lemma 14.4 | (a) b ≤ 2; (b) σ ≤ 2; (c) σ+b ≤ 19/2, comparison (19/4,19/4) → (5,19/4); (d) σ ≤ 4, b ≤ 1+2x_0, x+b+k ≤ 3x+1+k, π/6-bound; strictness | correct; margins on 1500 random parameter sets positive (smallest 0.36 in case (c), d = 19) |
| (14.8) | both cases \|x−y\| ≤ \|x\|/2 and > \|x\|/2, also κ > 1 (X_p singular) | correct |
| (14.10), (14.11) | polar form, powers of \|x\|\|y\|, identity for q; integrability for 2τ = s−1 < d; decay for b > 1 (uses b < τ) | correct |
| Lemma 14.12(i) | Gaussian superposition, mean value property, both Beta/Gamma integrals, power of π, analytic continuation in w | correct |
| Lemma 14.12(ii) | h_l continuous at 0; \|h_l'\| ≤ C near 0 exactly because s < d−1; integration by parts; conjugation; substitution of the four arguments | correct; agrees with direct quadrature to 7–8 digits (six parameter sets, d = 3, 4, 5, l = 0, 1, 2) |
| Proposition 14.9, Step 1 | argument Φ = arctan(η/x_0) − Θ; ξ = 0; limit τ^{-1}(τ−b+2bσ) of the quotient for l = 0 | correct |
| Step 2 | Plancherel, only l = 0 kept, (\|x\|\|y\|)^{-τ}h_0 ≥ \|S^{d−1}\|(\|x\|+\|y\|)^{1−s}, powers t^{−κ}(2t)^{1−s} = 2^{1−s}t^{−2β} | correct |
| Step 3 | restriction to \|x\| > δ, mollification, uniform smallness near the diagonal, open balls, no atoms | correct |
| (14.16) | "the proposition fails" ⇒ growth ≤ C_1R^g for all R ≥ 1 with some 0 < g < κ | correct |
| Section 14.3, Step 1 | [JN2, Lemma 10.1] read in the source: hypotheses are (10.1) and uniform diffuseness, both hold; χ²X_p for κ > 1: majorant uniform in δ, far part integrable | correct |
| (14.18) | algebraic identity, symmetry, separate absolute convergence of the two halves | correct |
| (14.19) | ranges (a), (b), (c); A^{γ/(1+γ)} ≤ Cρ^γ; constant independent of p for \|p\| ≤ ρ | correct |
| Step 3, iteration | (14.20), A(6ρ) ≥ 6^{2+γ}A(ρ) against A ≤ Λρ^{1+γ} | correct |
| Remark 14.21 | comparison with (2/3)⌈s⌉ | correct (s ≤ 11/3, 4 < s ≤ 13/3) |
| Remark 14.22(a) | product −17520300 − 8100i; Θ(0;5,5;3) = 3.14205… > π, and < 5π/2 | correct |
| Remark 14.22(b) | limit σ → ∞; numerical statement d ≤ 37, failure at d = 38 near s = 19 | correct; reproduced on my own grid |
| Remark 14.23 | from (c); s > 2(d−18); d = 20, 21 cover all s > 2; part of the range for d ≤ 28 | correct |
| [Eil] | introduction after (6), (41), remark at the end of Section 5, read in a machine-read text | quoted correctly; credit incomplete (M1) |

## 3. Issues with complete replacement text

**M1 (minor, credit). Section 14, "What is known", and Lemma 14.12.** The method (polar coordinates, spherical harmonics, Fourier transform in log|x|, comparison of multipliers) is that of [Eil, Section 3], and formula (i) of Lemma 14.12 is formula (15) there: with his parameters σ = τ = τ_here/2, λ = τ_here it reads Φ_j(ξ) = const · Γ(σ+z)Γ(τ+z̄)/(Γ(n/2−τ+z)Γ(n/2−σ+z̄)), z = (j+iξ)/2. The paper credits only the inequality. Insert after the sentence "He also finds the exact condition: … \cite[remark at the end of Section~5]{Eil}.":

```latex
His method is also the one that we use: the quadratic form is diagonalized by spherical harmonics and by the Fourier transform in $\log|x|$, and the multipliers are quotients of Gamma functions \cite[Section~3]{Eil}. Formula~(i) of Lemma~\ref{lem:symbol} is \cite[(15)]{Eil} in our notation.
```

**C1 (cosmetic). Same paragraph, last but one sentence.** Case (a) of Lemma 14.4 (κ ≤ 4) is a version of the known theorem only for s ≤ 5; for s > 5 the exponent κ ≤ 4 is far from the limiting case. Replace "So the cases (a) and (b) of Lemma~\ref{lem:phase} and Proposition~\ref{prop:positive} are versions of a known theorem, for $\kappa<s-1$, for measures, and with a lower bound; we give complete proofs." by

```latex
So the case (a) of Lemma~\ref{lem:phase} for $s\le5$, the case (b) and Proposition~\ref{prop:positive} are versions of a known theorem, for $\kappa<s-1$, for measures, and with a lower bound; we give complete proofs.
```

**C2 (cosmetic). Section 14.2, after (14.11).** The decay of q for b > 1 uses b < τ; say so. Replace "and $q$ and $h$ decay exponentially as $|v|\to\infty$." by

```latex
and $q$ and $h$ decay exponentially as $|v|\to\infty$, because $0<b<\tau$.
```

**C3 (cosmetic). Section 14.3, Step 1, second sentence.** The identity between the two forms of the pairing uses the antisymmetry of K; one clause helps the reader. Replace "Under \eqref{eq:JN101} this pairing is the absolutely convergent integral" by

```latex
Under \eqref{eq:JN101} this pairing is, because $K$ is odd, the absolutely convergent integral
```

**C4 (cosmetic). "What is known", sentence on biharmonic maps.** In [CWY, Section 3] the test field is x−p cut off at the sphere |x−p| = r; the factor |x−p|^{1−s} appears only after integration in r (∫_ρ^R r^{3−d}1_{\{|x|<r\}}dr = (max(|x|,ρ)^{4−d}−R^{4−d})/(d−4)). Replace "is also the one that gives the monotonicity formula for stationary biharmonic maps \cite{CWY,Ang}." by

```latex
corresponds to the monotonicity formula for stationary biharmonic maps \cite{CWY,Ang}: there one tests with the field $x-p$ on the balls $B(p,r)$, and integration over $r$ with the weight $r^{3-d}$ gives the factor $|x-p|^{4-d}=|x-p|^{1-s}$.
```

**C5 (cosmetic). Abstract.** Theorem 3 is proved for 1 < s < d−1 (Lemma 14.12 uses s < d−1), while the sentence before in the abstract speaks of "every s > 1" (Theorem 1 holds for 1 < s < d). Replace "Along a sequence of radii we obtain larger exponents: $\limsup_{R\to\infty}" by

```latex
Along a sequence of radii we obtain, for $1<s<d-1$, larger exponents: $\limsup_{R\to\infty}
```

**Check of the fixes.** All old strings quoted above occur exactly once in `main.tex`. All replacement texts were inserted in a scratch copy: it compiles without errors, undefined references and overfull boxes, and the number of pages does not change (31).

## 4. Own derivation of the decisive steps

**(a) The multipliers.** With x = e^tω, y = e^uω', v = t−u: (X(x)−X(y))·K(x−y) = (|x||y|)^{−b−τ}q(v,c), q = cosh(bv)h + τ^{-1}sinh(bv)∂_vh, h = (2cosh v−2c)^{−τ}. After Funk–Hecke and the Fourier transform, and after one integration by parts (∫e^{−iξv±bv}h_l' = (iξ∓b)ĥ_l(ξ±ib)),
q̂_l(ξ) = (1/2τ)[(τ−b+iξ)ĥ_l(ξ+ib) + c.c.].
The Mellin transform of h_l is computed from ∫|x−y|^{−2τ}Y(y/|y|)|y|^{w−d}dy by writing both powers as Gaussian integrals; the m-integral gives Γ((l+2τ−w)/2), the u-integral gives B(d/2−τ,(l+w)/2), and w = τ+iz gives (i). Inserting z = ξ+ib, ξ = 2η:
q̂_l = (2C_τ/τ)·Re[(x_0+iη)Γ(x+iη)Γ(x+b−iη)/(Γ(x+σ+iη)Γ(x+σ+b−iη))], x = x_0+l/2.
Its phase is arctan(η/x_0) − Θ(x;σ,b;η), Θ > 0. As the phase is continuous in η and 0 at η = 0, positivity for all η is equivalent to Θ < π/2 + arctan(η/x_0). So (14.2) is exactly the positivity of all multipliers.

**(b) The phase bound.** Θ(x;σ,b) = ∫_0^σ∫_0^b m(x+u+v)dvdu with m > 0 decreases if σ or b decreases, and for a fixed sum it is largest for σ = b (concavity of θ in y). For an integer n, Θ(x;n,b) = Σ_{k<n}[arctan(η/(x+k)) − arctan(η/(x+b+k))]. For n = 2: < arctan(η/x)+π/2, which gives (a), (b). For σ+b ≤ 19/2: Θ ≤ Θ(x;19/4,19/4) ≤ Θ(x;5,19/4) = arctan(η/x) + Ψ, and Ψ is the phase of a product W of nine linear factors with Re W > 0. For (d): with n = 4 and b ≤ 1+2x the differences arctan(η/(x+k)) − arctan(η/(3x+k)) are at most arctan(½(√3−1/√3)) = π/6 each, and there are three of them.

**(c) The lower bound.** From q̂_0 ≥ c_0ĥ_0 and q̂_l ≥ 0: Q_0(ν) ≥ c_0|S^{d−1}|^{-1}∬(|x||y|)^{−b−τ}h_0(log(|x|/|y|))dνdν, and |x||y|Δ ≤ (|x|+|y|)² gives the kernel c_0(|x||y|)^{−b}(|x|+|y|)^{1−s} > 0; on |x|,|y| < t it is ≥ c_02^{1−s}t^{−2β}. The quotient q̂_0/ĥ_0 is bounded below because it is continuous, positive and tends to τ^{-1}(γ+2bσ) > 0: indeed ĥ_0(ξ+ib)/ĥ_0(ξ) = (1+ib/ξ)^{−2σ}(1+O(ξ^{−2})).

**(d) Localization.** If μ(B(0,R)) ≤ C_1R^g with g < κ (< s), then for φ = χ²X_p the pairing vanishes without a mean-zero condition, and Q_p(χμ) = 2∬(χ(y)−χ(x))χ(x)X_p(x)·K(x−y)dμdμ. Near the cut-off: ρ^{-1}·ρ^{1−κ}·ρ^g·sup_x∫_{B(x,6ρ)}|x−y|^{1−s}dμ(y), and the last factor is ≤ C A^{1/(1+γ)} by the two bounds μ(B(x,t)) ≤ min(At^β,Λt^s). Away from it: ρ^{−s}·ρ^{1+γ}A·ρ^g = ρ^{g−β}A ≤ Cρ^{g−κ}A^{1/(1+γ)}, since A ≤ Cρ^{1+γ}. So A(ρ)² ≤ C_2ρ^{g−κ}A(6ρ)^{1/(1+γ)}, hence A(6ρ) ≥ (ρ^{κ−g}/C_2)^{1+γ}a_0^{1+2γ}A(ρ): A grows faster than every power, against A(ρ) ≤ Λρ^{1+γ}. The gain κ−g > 0 is used only here; this is why one gets every g < κ, but only along a sequence of radii.

## 5. The two standard questions

1. *Does the theorem answer the question of the sheet?* No, and the paper says so: Question 10.4 asks for all large R. What is proved is the bound with an exponent above s/2 along a sequence of radii, for the ranges listed. Open along a sequence: s = 2 (d ≥ 4) and 8 ≤ s < d−7 (d ≥ 20, partly covered by Remark 14.23).
2. *Novelty and credit.* Positivity in the limiting case and the diagonalization: Eilertsen (2001). The use for reflectionless measures, the localization, the iteration and the explicit ranges (c), (d) were not found elsewhere.

What I could not do: open the PDF of [Eil] at the publisher; the quotations were compared with a machine-read full text in which the numbers of the theorems of Section 5 are not legible (the paper cites formula numbers, which are legible).
