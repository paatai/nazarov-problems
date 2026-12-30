Curated by Paata Ivanisvili

# Second hostile audit of paper/riesz-max-principle, version 2: Theorem F and Section 9 (maximum principle for s = 1 in every dimension; problem N047)

Written 29 December 2026, 17:27 Pacific time. Audited: commit df0008d9b, `main.tex` md5 cec4b378bf8aadfec83c9de70b6df3ba (22 pages, compiles without errors). Read: Theorem F and the text around it, all changed sentences of the abstract and of Sections 1.2, 1.4, 7 and 8 (comparison with the version before), all of Section 9, and Theorem E(a), Lemmas 2.1 to 2.3 and 7.3, on which it rests.

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1, cosmetic 1, one optional addition. Theorem 9.1, Theorem F, Corollary 9.22 and all lemmas of Section 9 are correct. The minor point is a wrong reason in the sketch of the idea; the proof itself does not use it.

## 1. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| (9.2), (9.3) | \|K(a)−K(b)\|² expanded; layer cake with closed balls | correct |
| Lemma 9.4 | first identity by the law of sines; second by Re a Re b = ½Re(ab)+½Re(ab̄) and Σ_cyc ab = 0; every direction e; collinear points; factor ¼\|π_Pe\|² | correct; also numerically for d = 2, 3, 4, 6 (error 2·10^{-14}) |
| Lemma 9.6, (9.7) | 1/12 and 1/6, so exactly the factor ½; bounded density ⇒ the triples with two equal points are null | correct |
| (9.8), (9.9), (9.10) | base points x, y, z; signs | correct |
| Remark 9.11 | Tricomi: ∫(p.v.)²φ = (π²/3)∫φ³ | correct (also numerically) |
| Lemma 9.12(a) | mean of \|·−y\|^{-1} over a ball ≤ 2d/((d−1)ρ) ≤ 4/ρ; (1+C₁)+8+2+2 | correct |
| Lemma 9.12(b) | identity (9.13); \|k_φ\| ≤ b_φ in both ranges; k_φ = 0 for \|y\| ≥ 2ρ | correct |
| (L1)–(L4) | semicontinuity for open and closed balls; metrizability; Rμ^{x₀,r}(x) = Rμ(x₀+rx); diagonal sequences | correct |
| Lemma 9.15 | mass may escape to infinity: only T_ρ(0) is not controlled by ν, it converges along a subsequence to τ; tails ≤ 2ρ/n; near field: error 2ηb_φ uniformly in j; smallness of the field used on supp μ_j only | correct |
| Lemma 9.19 | line not through 0; orthogonal part of g is −φτ', removed by ∫gφ = 0; then (9.7) gives g = 0 and the virial identity gives ∫φ = 0 | correct |
| Lemma 9.20, (i)–(iii) | radii ρ = N/2, 2N, 4r; constants 8\|y\|/N, c₃+9, 2a/\|y\| | correct |
| Lemma 9.20, sum | terms with \|t\|²: 1−2 = −1; C₂ = 64+32(2c₃+9); E_j; order of limits j → ∞, N → ∞; φ_N increases with N | correct |
| Proof of Thm 9.1, θ_∞ = 0 | open set of independent pairs; ν has no atoms, so a second point of the support exists | correct |
| Proof of Thm 9.1, θ_∞ > 0 | ν_N(B̄(0,2)) ≥ θ_∞/2; c² scales with N², mass with N^{-2}; lower semicontinuity of 1_{\|y\|,\|z\|>δ}c(0,y,z)² | correct |
| Proof of Theorem F | Theorem E(a); Lemmas 2.2, 2.3, 7.3 for growth exponent β > 1; β ≤ d | correct |
| Corollary 9.22 | μ(B(0,1)) ≥ 1/8−1/40; every d ≥ 2 | correct |
| Remarks 9.23, 9.24 | sum 2^{1−s}−1 for 0, e, 2e; integral π²/2; the measure on the line has density ≥ 1 on [−1,1] and p.v. field ≤ (π²/2)ε | correct (also numerically) |
| Sketch of the idea, item (1) | reason for "at most one half" | **reason is wrong**, issue 1 |
| Credits | MPV 2011, Lemma 1 and its proof (arXiv, last version: Lemma 1; formula p_i = Σ_{j≠i}(a_ib_j−b_ia_j)²/(\|a\|²\|b\|²\|a+b\|²), which is ¼\|π_Pe_i\|²c²); the remark on S. Semmes stands before its Section 3; Prat–Tolsa, Main Lemma 3.1; Eiderman–Nazarov, Theorem 2.3 | correct |
| Open range | abstract, Sections 1.2, 1.4, 7, 8: "4/3+η_d ≤ s < d−1" | consistent everywhere; agrees with Theorem 2 of the companion |

(Programs: `riesz_code_audit2/n047_checks.py`.)

## 2. Issues with fixes (complete replacement text)

**1 (minor) "Idea of the proof", item (1): the reason given does not imply the claim.** The text says that at most one half of the energy lies in one direction "because the symmetrization of each component of the kernel K is nonnegative". Nonnegativity of the components p_e ≥ 0 and Σ_i p_{e_i} = ½c² give only p_e ≤ ½c², that is, "at most all of the energy". The bound by one half needs that one component is controlled by the others, p_{e_1} ≤ Σ_{i≥2}p_{e_i}, which follows from the formula in the proof of [MPV11, Lemma 1] (this is the fact attributed to S. Semmes), or from p_e = ¼|π_Pe|²c² in Lemma 9.4. The proof uses the right fact. Replace the second sentence of item (1) by
```latex
For a measure with a bounded density at most one half of the energy $\int|R(\varphi\mu)|^2\varphi\dd\mu$ lies in any one direction, because the symmetrization of one component of the kernel $K$ is nonnegative and at most the sum of the symmetrizations of the components in the directions orthogonal to it \cite[Lemma~1 and its proof]{MPV11}; see Lemma~\ref{lem:symm}.
```

**2 (cosmetic) The attribution before the proof of Lemma 9.4.** "contained in [MPV11, Lemma 1 and its proof]" is correct, but the formula there is written with coordinates. One line would save the reader the computation. Add after "S. Semmes.":
```latex
(With $a=y-x$ and $b=z-y$ their formula for the $i$-th component is $\sum_j(a_ib_j-b_ia_j)^2/(|a|^2|b|^2|a+b|^2)$, and the numerator is $|\pi_Pe_i|^2$ times the square of twice the area of the triangle.)
```

**3 (optional addition) The density bound holds for the measures of the second part of Theorem F, too.** Add at the end of the proof of Theorem F:
```latex
The density bound also passes to these measures: with $\nu_\delta$ as in Lemma~\ref{lem:thick}, $\nu(B(x,r))\le\liminf_{\delta\to0}\nu_\delta(B(x,r))\le Cr\limsup_{\delta\to0}\sup_{\supp\nu_\delta}|R\nu_\delta|\le Cr\sup_{\supp\nu}|R\nu|$ for every ball.
```
and in Theorem F, after "with some $\Lambda<\infty$ and some $\beta>1$": `These measures satisfy $\theta_\nu\le C\sup_{\supp\nu}|R^1\nu|$ as well.`

## 3. Own derivation of the decisive steps

**(i) Why a line cannot be a limit.** For bounded densities write E_e = ∫(e·R(φμ))²φdμ. Expanding the square and averaging over the three base points gives E_e = (1/12)∭|π_Pe|²c²φφφ. As Σ_i|π_Pe_i|² = 2, E_{e_1} ≤ Σ_{i≥2}E_{e_i}: *the longitudinal energy is at most the transversal energy.* Both sides are integrals of truncated fields. On supp μ_j the truncated field R(φμ_j) differs from the smooth expression ∫k_φdμ_j − φT_ρ only by φRμ_j, which tends to 0 uniformly; this is where the hypothesis enters. So both energies converge to those of g. If the limit is carried by a line, the transversal part of g is −φτ' with a constant τ' (far field), and ∫gφ = 0 (oddness) gives τ' = 0. Hence the transversal energy of the limit is 0, so the longitudinal one is 0, so g = 0. But ∫x·gφ = −½(∫φ)², because (y−x)·K(y−x) = 1. Contradiction. For length measure and principal values the longitudinal energy is (π²/3)∫φ³ and the transversal one is 0; so the inequality is false there, and the bounded density is really needed.

**(ii) The curvature bound.** In ½∭c²fφφ = ∫|G|²f + 2∫R(fμ)·Gφ, G = R(φ_Nμ), let G = t + (G−t), t = the value of the field of φ_Nμ near 0. The first term gives |t|²a. By oddness 2t·∫R(fμ)φ = −2t·∫Gf = −2|t|²a + small. The sum is −|t|²a ≤ 0, so the uncontrolled constant t helps. The rest is ∫|R(fμ)||G−t| with |R(fμ)| ≤ 2a/|y| and |G−t| ≤ ε+8|y|/N, which is at most Ca·μ(B_N)/N. I recomputed all constants. The order of limits is: f and N fixed, j → ∞ (removes ε_jN), then N → ∞ (removes C(f)/N).

**(iii) The end of the proof.** κ_ν(x₀) < ∞ and scaling (c² has the degree −2 in lengths, ν⊗ν the degree 2) show that the part of κ outside B(x₀,δN) tends to 0; by lower semicontinuity the blow-down has κ(0) = 0, so it is carried by a line through 0. It is not 0, because its mass in B̄(0,2) is at least θ_∞/2. If θ_∞ = 0, then already κ_ν(x₀) = 0. Both cases contradict (i). The set of limit measures is closed under blow-down and weak limits (diagonal sequences), so (i) applies.

**(iv) The passage from the density bound to the maximum principle** uses Theorem E(a) with s = 1. I read its proof again: the doubling scale exists since μ is finite, the good radius by Chebyshev, the mean of Rμ₁ over B vanishes by oddness; correct.

**(v) Attempts at a counterexample.**
1. *Thin tubes and cables around a line, d = 3.* After integration along the axis the field in the cross-section has the kernel πx'/|x'|, which does not decay. By the virial identity in the cross-section the transversal field on the support cannot be small. This agrees with Lemma 9.19.
2. *Hollow tubes, bundles of parallel tubes, tubes with slowly varying density:* the same computation applies at the scale of the cross-section.
3. *Mass that escapes to infinity:* it enters only through the vector τ, which is removed by oddness; a constant external field cannot help.
4. *Sparse measures (θ_∞ = 0):* then κ_ν = 0 almost everywhere and the measure itself is on a line.
5. *s ≠ 1:* the three-point sums of Remark 9.23 show that step (i) fails on both sides of s = 1, in agreement with C*(d,s) → ∞ for s ↑ 1.
No counterexample to any lemma.

## 4. Does the text claim more than it proves?

No. Theorem F is stated for all d ≥ 2, the case d = 2 is called classical, the constant is not explicit, and the open range is stated correctly. The text says that (C_s) is not claimed for s ≥ 1. Novelty: Eiderman and Nazarov say in the paper that the proof for 0 < s < 1 does not extend to s ≥ 1; the abstract of a talk of V. Eiderman of 2026 on the web still names 0 < s < 1 and d−1 ≤ s < d as the known cases. I found no earlier proof for s = 1, d ≥ 3.
