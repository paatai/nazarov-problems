Curated by Paata Ivanisvili

# Hostile paper audit 1: N047, the maximum principle for s = 1

- Audited file: `paper/riesz-max-principle/main.tex`, version 2, md5 cec4b378bf8aadfec83c9de70b6df3ba (commit df0008d9b), 22 pages.
- Scope: Theorem F, Section 9, and all sentences changed in version 2 (abstract, Sections 1.2, 1.4, end of 7, 8). I also re-derived the older results on which Section 9 rests: Theorem E(a), Lemmas 2.1, 2.2, 2.3, 7.3.
- Auditor 1 of 2, independent; no other report on this target was read (neither the paper audit 2, nor the hostile audit, nor the blind reconstruction). Started 29 December 2026, 16:52 PT, finished 29 December 2026, 16:59 PT.
- Program: `riesz_code_audit1/n047_identities.py` (identities of Lemmas 9.4, 9.6, Remarks 9.11, 9.23, 9.24; all confirmed).

## 1. Verdict: ACCEPT WITH FIXES (no fatal, no major issue; two minor and four cosmetic text corrections)

Theorem 9.1, Theorem F and Corollary 9.22 are proved, with complete and correct arguments. No constant, no order of choices and no limit is wrong. The minor issues concern one wrong reason in the "Idea of the proof" and one missing credit sentence (the factor ½ is in the quoted paper, up to an error term). The theorem answers Conjecture 1.1 of Eiderman and Nazarov for s = 1 and all d ≥ 3, exactly as it is claimed, with a non-explicit constant.

## 2. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| Abstract; 1.2; 1.4; end of 7; 8; Summary | open range 4/3+η_d ≤ s < d−1 stated the same way everywhere; no sentence left that says s = 1 is open; "new for d ≥ 3" | correct and consistent |
| Theorem F, statement | θ_μ taken for s = 1; d ≥ 2; second part for growth exponent β > 1; examples (m-spheres, m-planes, m ≥ 2) | correct; ν = 0 should be excluded in words (C1) |
| 9, d = 2 | Gauss: div Rμ = −2πρ; 2πμ(B) ≤ 2πr sup; (K1) | correct, C = 1 |
| Idea of the proof, (1) | reason given for "at most one half" | wrong reason (nonnegativity gives only "at most all"); minor (M1) |
| (9.2), (9.3) | both by hand; closed balls; no atoms | correct |
| c(x,y,z) | formula 2dist/(…), value 0 for coinciding points, lower semicontinuity on (R^d)^3 | correct (at zeros of c trivially, elsewhere continuity) |
| Lemma 9.4 | both identities; collinear triples (P not unique, both sides 0); every direction e, also π_P e = 0; measurability of \|π_P e\|²c² | correct; numerically to 1e-13 in d = 2,…,7 |
| Lemma 9.6 | absolute convergence (d ≥ 2, bounded density); weights 1/12 and 1/6, hence ½; which base point gives which term in (9.8); signs in (9.9), (9.10) | correct; checked also for discrete measures |
| Remark 9.11 | Tricomi: ∫(p.v.)²φ = (π²/3)∫φ³ | correct (numerically, Gaussian φ) |
| Lemma 9.12 | (a) with \|x\| ≤ ρ/2: 4\|x\|/ρ; mean of 1/\|·−y\| over B(0,ρ/2) ≤ 2d/((d−1)ρ) ≤ 4/ρ; sum C_1+11 at 0 and C_1+13 on the ball; (b) three ranges of \|y\| | correct |
| (L1)–(L4) | weak = vague convergence; metrizability; diagonal sequence; scaling of θ and of the field; lower semicontinuity on products | correct |
| Lemma 9.15 | (U); continuity of (1−χ_ρ(y))(K(y−x)−K(y)) at y = x and y = 0 (there 1−χ_ρ = 0); tail 4\|x\|/n; near field: cut-off at the diagonal costs 2ηb_φ; mass that escapes to infinity changes only the constant vector τ; g continuous up to the boundary, gφ extends by 0 | correct |
| Lemma 9.19 | line not through 0: K(y) is not parallel to e_1, but it cancels in T(x)−T(x'); orthogonal component −φτ'; use of (9.18) three times | correct (own derivation in Section 4) |
| Lemma 9.20 | order of choices f, r → N ≥ 8r → j; (i) ρ = N/2, (ii) ρ = 2N, (iii) ρ = 4r; the \|t\|² terms +a, −2a; three ranges; C_2 = 64+32(2c_3+9); E_j; j → ∞ first, then N → ∞ along the liminf sequence; Borel measurability of κ_ν | correct |
| Theorem 9.1 | normalization; ν(closed unit ball) ≥ ½; case θ_∞ = 0; case θ_∞ > 0 (scaling c(0,y/N,z/N) = N c(0,y,z) against N^{-2}); lower semicontinuity on {\|y\|,\|z\| > δ}; second point of the support exists because there are no atoms | correct |
| Theorem F, proof | Theorem E(a) for s = 1; β ≤ d; Lemma 2.2 with β ∈ (1,d]; Lemma 7.3 needs diam supp ν > 0; Lemma 2.3 | correct |
| Theorem E(a) (old) | doubling scale, good radius, antisymmetry, far part, constant C_1 | re-derived, correct |
| Corollary 9.22 | 1/8 − 1/40 = 1/10; independence of θ_μ ≤ 1 | correct; also follows directly from Lemma 9.19 |
| Remark 9.23 | sum 2^{1−s}−1; signs for s < 1, s > 1; left discontinuity at s = 1 | correct; first sentence too strong (C2) |
| Remark 9.24 | integration by parts, ∫\|log\|…\|\|du/u = π²/2 | correct |
| Quoted theorems | arXiv sources of [MPV11] (Lemma 1, its proof, end of Section 3), [PT15] (Main Lemma 3.1), [EN18] (proof of Theorem 2.3) | quoted correctly; credit for ½ incomplete (M2) |
| Novelty | arXiv and web search; announcement of a talk of V. Eiderman (PDMI, 7 December 2026): the case s ∈ [1,d−1) is called open, last results 2018 | "new as far as we can tell" is justified |

## 3. Issues with complete replacement text

**M1 (minor). Section 9, "Idea of the proof", item (1).** Nonnegativity of the symmetrization of each component gives only that a direction carries at most all of the energy. The factor ½ comes from the second identity of Lemma 9.4, or, what is the same, from p_i ≤ Σ_{j≠i} p_j. Replace the sentence "For a measure with a bounded density at most one half … is nonnegative \cite[Lemma~1]{MPV11}." by

```latex
For a measure with a bounded density at most one half of the energy $\int|R(\varphi\mu)|^2\varphi\dd\mu$ lies in any one direction, because the symmetrization of one component of the kernel $K$ is at most the sum of the symmetrizations of the other components \cite[Section~3]{MPV11}; see Lemma~\ref{lem:symm}.
```

**M2 (minor, credit). After Lemma 9.6 or in Remark 9.11.** The inequality (9.7), for truncated kernels and with an error O(μ(R^d)), is printed in [MPV11, Section 3] (display after the two corollaries: ‖R_ε(μ)‖² ≤ (2/3)Σ_{j≠i}∭p_j + O(‖μ‖), that is, p_i ≤ Σ_{j≠i}p_j). The paper credits the identity but not the inequality. Add at the end of the paragraph that follows Lemma 9.4 (before "We include the short proof."):

```latex
From this control they derive, for the truncated transforms of a measure with linear growth, the inequality \eqref{eq:half} with an additional error term $O(\mu(\R^d))$ \cite[Section~3]{MPV11}. For measures with a bounded density there is no error term, and this is what we need.
```

**C1 (cosmetic). Theorem F.** For ν = 0 the right-hand side is a supremum over the empty set. Replace "for every finite positive Borel measure $\nu$ on $\R^d$ with compact support" by

```latex
for every finite positive Borel measure $\nu\ne0$ on $\R^d$ with compact support
```

**C2 (cosmetic). Remark 9.23, first sentence.** For 0 < s < 1 there is an analogue of the first identity (the symmetrization is positive; this is what Prat and Tolsa use). What fails is the identity on lines and (9.7). Replace "For $s\ne1$ Lemma~\ref{lem:symm} has no analogue." by

```latex
For $s\ne1$ the symmetrization does not vanish for collinear points, and \eqref{eq:half} is not available.
```

**C3 (cosmetic). Section 1.4.** The step used in the proof is Lemma 9.19, not Corollary 9.22 (the corollary is deduced from Theorem 9.1). Replace "It is now proved (Corollary~\ref{cor:ML1}), and it is one of the two steps in the proof of Theorem~\ref{thm:F}." by

```latex
It is now proved (Corollary~\ref{cor:ML1}); in the form of Lemma~\ref{lem:noline} it is one of the two steps in the proof of Theorem~\ref{thm:F}.
```

**C4 (optional). Section 1.4, after "As far as we can tell …".** The question was still called open by one of its authors in December 2026; this supports the novelty claim. Possible sentence:

```latex
In the announcement of a seminar talk of 7~December 2026 (Seminar on Operator Theory and Function Theory, St.~Petersburg) Eiderman describes the maximum principle as proved for $0<s<1$ and $d-1\le s<d$ and as open in general.
```

**Note for the coordinator (not this paper).** `paper/reflectionless-cubic-identity/main.tex` (cited here as [Iva]) still says, in "What stays open", that the maximum principle is open for s = 1. It should be updated.

**Check of the fixes.** All old strings quoted above occur exactly once in `main.tex`. All replacement texts were inserted in a scratch copy: it compiles without errors, undefined references and overfull boxes, and the number of pages does not change (22).

## 4. Own derivation of the decisive steps

**(a) One direction carries at most half of the energy.** For distinct x, y, z put a = y−x, b = z−x and let e be a unit vector. With w = b/|b|² and v = a/|a|² the sum of the three products is, after reduction to the common denominator |a|²|b|²|a−b|²,
Σ_cyc (e·K)(e·K) = |(e·a)b − (e·b)a|²/(|a|²|b|²|a−b|²).
The vector (e·a)b − (e·b)a is the contraction of a∧b with e, so its length is |π_P e||a∧b|. Since c = 2|a∧b|/(|a||b||a−b|), the sum is ¼|π_P e|²c² ≤ ¼c². Summation over an orthonormal basis gives the full sum ¼c²·tr π_P = ½c². For a bounded density of compact support all triple integrals converge absolutely and the diagonals are null sets. So ∫(e·G)²φdμ = (1/12)∭|π_P e|²c²φφφ ≤ ½·(1/6)∭c²φφφ = ½∫|G|²φdμ with G = R(φμ). No information on μ besides the bounded density is used, and the constant ½ does not depend on the size of the density. This is why the inequality survives weak limits.

**(b) No line.** Let μ_j → ν vaguely with θ ≤ 1 and Rμ_j → 0 uniformly on supp μ_j. On supp μ_j, G_j = R(φμ_j) = ∫(φ(y)−φ(x)χ(y))K(y−x)dμ_j(y) + φ(x)Rμ_j(x) − φ(x)T_j(x). The first kernel is bounded, and its only discontinuity is the diagonal; balls of radius η have mass ≤ η, so the integrals converge uniformly in x. T_j − T_j(0) converges uniformly by the tail bound ∫_{|y|>n}|y|^{-2} ≤ 2/n, and T_j(0) is bounded (this needs sup|Rμ_j| ≤ 1+C_1 in the whole space, that is, Theorem E(a)). So G_j → g uniformly on supp μ_j, g is continuous, and the three relations ∫(e·g)²φdν ≤ ½∫|g|²φdν, ∫gφdν = 0, ∫x·gφdν = −½(∫φdν)² hold. If ν lives on a line ℓ ∥ e_1, then for x ∈ ℓ all y-integrals are parallel to e_1, up to one constant vector that comes from T; so g = γe_1 − φτ' with constant τ' ⊥ e_1. The second relation gives τ'∫φ²dν = 0. Then the first gives ∫γ²φdν ≤ ½∫γ²φdν, so g = 0 φν-a.e., and the third gives ∫φdν = 0. Hence ν = 0. (Consistency check: for ν = λH¹ on ℓ the limit is g(x) = λ p.v.∫φ(y)(y−x)^{-1}dy − φ(x)τ, and for τ = 0 one has ∫g²φdν = (π²/3)λ³∫φ³ > 0; so the relations are really contradictory, not only formally.)

**(c) Curvature at almost every point.** With f supported in B(0,r), φ_N = χ_{N/2}, G = R(φ_Nμ_j) and t = −T_{N/2}(0): G = t + O(ε+|y|/N) on supp μ_j ∩ B(0,N/4), and |G| ≤ c_3+9 up to N. Hence
½∭c²fφ_Nφ_N = ∫|G|²f + 2∫R(fμ)·Gφ_N = |t|²a − 2|t|²a + 2∫R(fμ)·(G−t)φ_N + small,
because ∫R(fμ)φ_Ndμ = −∫Gf ≈ −ta. The remaining integral is at most ∫_{2r<|y|<N}(2a/|y|)·O(|y|/N)dμ = O(a μ(B(0,N))/N), and the part near supp f is O(1/N) for fixed f as j → ∞. So ½∭c²fφ_Nφ_N dν³ ≤ C a ν(closed B(0,N))/N + C(f)/N, and N → ∞ along the liminf sequence gives κ_ν ≤ C_2θ_∞ ν-a.e. The bad far field enters only with the good sign −|t|²a.

**(d) Blow-down.** κ_ν(x_0) < ∞ and the scaling of c² give ∬_{|y|,|z|>δ}c(0,y,z)²dν_N² = ∬_{|y−x_0|,|z−x_0|>δN}c(x_0,y,z)²dν² → 0. If θ_∞ > 0, the blow-downs keep mass ≥ θ_∞/2 in the closed ball of radius 2, and each weak limit is a nonzero limit measure on a line. If θ_∞ = 0, then κ_ν(x_0) = 0 and ν itself is on a line. Both contradict (b).

## 5. Answer to the two standard questions

1. *Does the theorem answer the question of the sheet?* For s = 1: yes, completely (all d ≥ 3, all positive measures with continuous density and compact support), with a constant that is not explicit. Still open: 4/3+η_d ≤ s < d−1, as the paper says.
2. *Novelty and credit.* The scheme is that of Eiderman–Nazarov, the pointwise curvature bound follows Prat–Tolsa, the identity and the factor ½ are in Mateu–Prat–Verdera (M2). The combination (exclusion of the line by the energy inequality and the virial identity, no classification of reflectionless measures) was not found in the literature.
