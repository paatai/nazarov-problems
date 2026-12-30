Curated by Paata Ivanisvili

# N052 (part (a), Question 1.2(a) of Jaye–Nazarov) and N047: hostile audit of Theorem Y

**Verdict: VALID.** Theorem Y, Corollary Y′ and all claims Y1 to Y7 (with Proposition 6 for s = d−1) are correct as written; no fatal issue, nothing that has to be repaired, five cosmetic remarks. Audited text: n052_Y_audit_version.md (frozen copy of targets/riesz-random-zoom/constructor_Z2.md), md5 0e62e68ddcc9c24a559855532ca2d608.
Started: Wednesday, 30 December 2026, 1:32 AM PT. Finished: 1:52 AM PT. No file blind_reconstruction_* and no file of the first text (constructor_Z.md, its audits) was read.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| Y1 (Lemmas 1, 2): sup\|F\| and the growth constant are comparable, uniformly in ε | VALID |
| Y2 (Lemma 3, (2.2), (2.3)): no dust | VALID |
| Y3 (Lemma 4): limits | VALID |
| Y4 (Lemma 5): stress tensor, error O(ε), limit −p.v.∫(X·e)h^{−1} | VALID |
| Y5 (Proposition 6): s = d−1, attained supremum implies flatness | VALID |
| Y6 (Lemma 7): flatness at many scales and points | VALID |
| Y7 (Lemmas 8, 9): deviation O(ε), on both sides, no concentration | VALID |
| **Theorem Y** | **VALID** |
| **Corollary Y′** | **VALID** (with the reduction on the sheet N047, which I derived again for all s ∈ (1,d−1)) |

No fatal issue, no issue that has to be repaired. Section 3 has five cosmetic remarks.

## 2. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| §1, F and ⟨φF⟩ | c_{N′}−c_N equals the full double integral (antisymmetry); tail O(1/N); (1.2) against the definition of Jaye–Nazarov (same pairing up to the sign); independence of φ_0; (1.3); scaling | correct |
| (1.1) | exponent 1/s ∈ [1/(d−1), 2/3]; constants bounded because s ≥ 3/2 | correct |
| Lemma 1 | 3t_{i−1} = t_i/2; doubling radii exist (growth 6^{2d} against 6^s); both cases; M < ∞ is then used in Lemma 2 | correct |
| Lemma 2 | div F ≥ ω_d r^ε μ(B); also ε = 0; C_0 = C_0(d) | correct |
| Lemma 3 | start i = 0; annuli; first L, then δ_0; decay 6^{−2di} against 6^{di} balls; \|F\| ≤ 1 not needed | correct |
| (2.2), (2.3) | inclusions of balls; Lebesgue points in G | correct |
| Lemma 4 | uniform tails; diagonal by (1.1); Lemma 3 for the exponents s_j; derivatives need a fixed distance from G_j, which the neighbourhood of A gives | correct |
| Lemma 5 (i) | product limit in the mollification; (4.1); K̄_ρ odd, 0 ≤ ∂_RΦ̄_ρ ≤ R^{−s} (rearrangement); Taylor for \|v\| ≥ 2ρ; the bracket ≤ C min(1,\|x−y\|); ε = 0: ϖ_δ∗ϖ_δ is a mean of spheres | correct, C independent of ε |
| Lemma 5 (ii) | parts ρ < τ and ρ > 1/τ uniformly small; κ_τ(h) = 1/\|h\| for \|h\| ≥ τ; no extra term on {h = 0} | correct |
| (4.2) to (4.4) | recomputed (also symbolically); N ≥ 0, tr N ≤ kg | correct |
| Prop. 6, Steps 1 to 3 | strong maximum principle for v = u−x·e; blow-up at the nearest point: positive and negative part of ⟨ω,y−z⟩ separately; μ′ ≠ 0 by (2.2); reflection; b = 0; ∂O ⊂ G | correct |
| Prop. 6, Step 4 | \|D²φ\| ≤ φ (eigenvalues −1/w and \|y\|²/w²−1/w³); G_φ″ = −P_φ, zero Cauchy data | correct; no maximum principle across G is needed |
| (6.1) to (6.4) | nontrivial limit by (2.2); 0 lies on the side where F_0 = e, so Π = {x·e = −1}; ΔF = ε∇V, \|∇V\| ≤ C dist^{−2} | correct |
| Lemma 7 | see 4.2 | correct |
| Lemma 8 | ζ″ ≥ 2kζ against \|N:D²φ\| ≤ kgφ; ζ ∈ C², so the fields ζ∇φ, ζ′φe are Lipschitz | correct |
| Lemma 9 | see 4.3 | correct |
| §8 (a) | q_j = O(ε_j) on both sides from (ii) and (4.4); curl and div | correct |
| §8 (b), (c) | second derivative of 𝔤_φ+(∫φ)log\|h\| is a measure, so no atom at h = 0; ∂_h𝔪 = 0 across the plane | correct |
| (8.2), Liouville | see 4.4 | correct |

## 3. Issues

None fatal, none to be repaired. Cosmetic:

1. §0, after Corollary Y′: "yes for 1 < s < 4/3+η_3 (known)". This range is Theorem I on the sheet N052, a result of this project. Write "(Theorem I on the sheet N052)" in place of "(known)".
2. Corollary Y′: say that C = C(d,s) is not bounded as s ↑ d−1. The text says it in the next paragraph, but not in the statement.
3. Lemma 7(a): the chain starts at p = e; one can add "(z_j+e → p, and at the scale r = 1 the measure is close to 𝔽)".
4. Lemma 5: "By Fubini, for a.e. ρ the mean F̄_ρ(y) is defined for μ-a.e. y."
5. Lemma 9, after (7.1): "take r = max(½,|z−z_j|/100)"; this gives the bound for |h(z)|.

## 4. The points that decide the validity, own derivations

**4.1 Lemma 5: where reflectionlessness enters.** For ε > 0 the identity ∂_jT_ij = F_i div F gives 𝒮(X) = −ε∫X·F V dx, V = ∫|·−y|^{−d+ε}dμ(y). In polar coordinates about y this is −ε∫_0^∞ρ^{−1+ε}A(ρ)dρ. The weight ερ^{−1+ε}dρ has total mass 1 on (0,1), so 𝒮(X) = −A(0+)+O(ε) in general, with A(0+) = ω_d·"∫X·F dμ". Everything depends on |A(ρ)| ≤ Cρ.
- A(ρ) = ω_d∫X·F̄_ρdμ+O(ρ), F̄_ρ the spherical mean. Subtract the regularized value ⟨X·F⟩ = 0, with the same constants c_N: only the kernel K̄_ρ−K remains, symmetrized with a bracket of size min(1,|x−y|).
- |K̄_ρ(v)| ≤ |v|^{−s}: the flux of K̄_ρ through |v| = R is the mean over ω of ∫_{B(ρω,R)}ε|v′|^{−d+ε}dv′, and a ball with centre 0 maximizes this integral. So |K̄_ρ−K| ≤ 2|v|^{−s} for |v| < 2ρ and ≤ Cρ²|v|^{−s−2} beyond. With (1.1): CΛ(ρ+ρ²/ρ). The constant does not see ε.
- Then |𝒮(X)| ≤ ε(∫_0^1ρ^ε dρ·C+C)‖X‖_*.

*Discontinuity of F on supp μ* is harmless: F enters only as a bounded function in T, and through ⟨X·F⟩, a double integral with a Lipschitz bracket. In the limit (ii) the part ρ < τ is ≤ Cτ, for tangential X as well, so there is no term on {h = 0}, neither normal nor tangential.

*Decisive test.* For c_0|y|^{−ε} (d = 3, not reflectionless) A(0+)/ε does not vanish: the tangential field is ε y/|y|. I computed r/ε+log|h| → log(|h|+|x|)−1, whose Laplacian is (2/|y|)dy on the plane, a positive source. This is exactly the term that Lemma 5 removes. With it |F| can stay bounded at all heights; without it it cannot. So the proof fails for this measure at the right place.

**4.2 Lemma 7.** Order: C_H and the geometry of the chains (radius ≈ height) give C_1 = C_1(d); then θ_0 with C_1θ_0 ≤ ½ (C_1 takes care of all factors: R_j ≤ ε_j^{−2θ_0}, T_j/r_j ≤ ε_j^{−3θ_0}); then η; then j.
- (a) On [1,R_j] the rescaled measures are η-close to 𝔽, so by (6.3) the vertical line over z_j is free of G_j with distance ≥ 0.9r. The chain has ν ≤ C(1+log R_j) balls and q_j(p) = 0, so q_j ≤ C_H^ν νε_j ≤ Cε_j^{1−C_1θ_0}. In the limit F_ν(te) = e for all t ∈ (0,1], and te ∉ supp ν. Proposition 6 gives a plane {h = h′} with h′ ≤ 0; h′ < 0 is impossible because ν_{0,t} would tend to 0, but it stays η-close to 𝔽 and η < 𝖽(0,𝔽). So ν = 𝔽, against 𝖽(ν,𝔽) = η.
- (b) For other z ∈ G_j translation is negligible at the scales ≥ κT_j. Down to the first bad scale r_j the same chain works, with ν ≤ C(1+θ_0log(1/ε_j)). Now h′ = 0 because 0 ∈ supp ν: a point of G_j at the origin, where |F_ν| = 1, is excluded by Lemma 4, that is by Lemma 3.

The normal is the same vector e at all scales and points, because q_j is measured against the fixed e.

**4.3 Lemmas 8 and 9.** (4.3) reads ∂_h²g+∂_a∂_bN_ab = O(ε), with 0 ≤ N and tr N ≤ kg. Tested with φ it is an inequality |G″| ≤ kG+O(ε) in h alone. So smallness passes from one side of the plane to the other, at the price e^{C(H+τ)}, and nothing about supp μ is used.
- *Rates.* η_j → 0 has no rate, so the heights of G_j over |y| ≤ 8Y_j are known only to be ≤ Cη_jY_j+o(1). With τ_j = 2+C_2η_jY_j one has e^{Cτ_j} = ε_j^{−4CC_2η_j−o(1)} = ε_j^{−o(1)}. This is why Y_j = O(log 1/ε_j) is allowed, and Y_j must be a multiple of log(1/ε_j) so that the tail e^{−2Y_j} is below ε_j².
- *Heights (Step 3).* The potential u_j grows by exactly t+o(1) on both sides of a point z ∈ G_j. So h(z) = ½(a_−−a_+)+o(1), where a_±(y) = u_j(y±h_*e) are constant up to Y_jε_j^{1/2−o(1)}. One point z_j → 0 fixes the constant. I checked that all points used have distance ≥ ½ from G_j and lie in |y| ≤ 3Y_j+1, |h| ≤ 3τ_j.
- *Step 4* then has polynomial weights (1+|y|)^C against e^{−|y|}, and Lemma 8 with τ = 2 gives O(ε_j) on both sides.

**4.4 The limit equation.** Off the plane, for h > 0, put u = h+√ε ψ(y)+εa. Then div F = εV with V → 1/h gives Δa = 1/h, Δψ = 0, and 𝔯 = −∂_ha−½|∇ψ|², so Δ(𝔯+log h) = −½Δ|∇ψ|² = −|D²ψ|². This is (8.2) with w = ∇ψ; an independent check of the sign. Across the plane (8.1) has no source, by 4.1. Since 𝔯 ≥ 0, 𝔥 = 𝔯+log|h| is superharmonic with 𝔥 ≥ log|h|.
- f = |Dw|² is subharmonic in y. If f ≢ 0, its means are ≥ c_1, and the mean of 𝔥 over |x| = R is ≤ 𝔥(0)−cc_1R², against ≥ log R−C.
- If f ≡ 0, 𝔥 is harmonic, and ⨍_{B_R}|𝔥| ≤ 𝔥(0)+2⨍_{B_R}(log|h|)^− ≤ 𝔥(0)+C/R. So 𝔥 is constant, against 𝔥 ≥ log|h|. ∎

**4.5 Corollary Y′.** Fix s in the range and suppose that no constant exists. By scaling there are μ_n = ρ_ndx with sup|R^sμ_n| = 1 and |R^sμ_n| ≤ 1/n on supp μ_n. Let θ_n be the growth constant. Lemma 2 (F = R^sμ_n up to the sign, no constant c_N needed) gives θ_n ≤ C_0. In the proof of Lemma 1 replace ⟨φF⟩ = 0 by |∫φFdμ_n| ≤ (1/n)∫φdμ_n; the result is 1 ≤ 1/n+Cθ_n. So there are balls with μ_n(B(x_n,r_n)) ≥ c r_n^s, and the rescaled measures have a weak limit ν ≠ 0. For Lipschitz f with compact support and ∫f dν = 0 the pairing ⟨R(fν_n),1⟩ is, after a small correction of f, O(1/n), and it passes to the limit as in Lemma 4. So ν is a nonzero nice reflectionless measure, against Theorem Y. This is the argument of Eiderman and Nazarov, as on the sheet N047.

## 5. Tests and examples

Programs: EX/n052_Y_audit_code (checks.py, planar_density.py, with outputs). They only support the reading.

1. **μ = c𝓗^{d−1} on a hyperplane, s = d−1.** F = ½ω_dc sgn(h)e, reflectionless, |F| constant off Π. Lemma 2: growth constant and sup|F| are proportional. Corollary (2.3): in the regularized sense F = 0 on μ. Proposition 6 returns exactly this measure with c = 2/ω_d if sup|F| = 1. 𝒮(X) = 0 holds: T is constant. For s < d−1 this μ is not nice (r^{d−1} against r^s for large r), so it is no counterexample.
2. **Planar densities |y|^{s−(d−1)}.** Growth s, nice. The field on the plane is c(ε)y/|y| with c(ε)/ε between 5.7 and 9.2 for k = 2, 3, 5 and ε ≤ ½ (formula for |x|^{−a}∗|x|^{−b}); it is never 0, so μ is not reflectionless, in accordance with Theorem Y. The first order deviation is log(|h|+|x|)−1−log|h| for d = 3 (checked at six points; the difference is at most 5·10^{−4} for ε = 10^{−4}); the positive source on the plane is the tangential field (4.1). The density also shows that C(d,s) in Corollary Y′ is at least c/(d−1−s).
3. **Two parallel hyperplanes, s = d−1, densities c_0/2.** F = ±e outside, 0 between. |F| attains its maximum 1 off supp μ, and μ is not one plane. No contradiction to Proposition 6: the mean of the two sides on each plane is ±½e, so ⟨φF⟩ = ±½e∫φdμ ≠ 0. In the proof, Lemma 5(i) fails (T jumps, 𝒮(X) = −ω_d∫X·F̄dμ). For any finite union of parallel planes with positive densities the zero mean on each plane forces F⁺ > 0 above and F⁻ < 0 below each of them; so there can be only one.
4. **Products.** If ν is reflectionless in ℝ^{d−m} for s−m, then ν×𝓗^m is reflectionless in ℝ^d for s. With s just below d−1 the exponent s−m is just below (d−m)−1. So Theorem Y is consistent with itself in all dimensions, and for d−m = 2 with Prat–Tolsa (no such ν for exponents in (0,1)).
5. **Kernel mean.** |K̄_ρ(v)||v|^s ≤ 1 for d = 3, 4, 6 and ε from 0.02 to 0.5; |K̄_ρ−K| ≤ 0.26ρ²|v|^{−s−2} for |v| ≥ 2ρ.

## 6. Order of the constants

d → C_0(d) = Λ_d (Lemma 2, for 0 ≤ ε ≤ ½) → L(d), then δ_0(d) (Lemma 3) → η_1(d) (compactness, (6.3)) → C_H(d), C_1(d) (Harnack, chains) → θ_0(d) (Lemma 7). Then the contradiction sequence ε_j → 0, for every η ∈ (0,η_1) an index j_0(η), hence η_j → 0 without a rate; Y_j = 4log(1/ε_j), τ_j = 2+C_2η_jY_j; H, R fixed, j ≥ j(H,R). The order is consistent. η(d) in Theorem Y comes from the contradiction and is not explicit.

## 7. Answer to the question of the source; what is open

Question 1.2(a) of Jaye–Nazarov asks, for every non-integer s, whether a reflectionless measure with μ(B(x,r)) ≤ r^s is 0. Theorem Y answers it with yes for d ≥ 3 and d−1−η(d) < s < d−1, under exactly the hypotheses of the question (no lower bound, no L² bound). It is a partial answer: η(d) is not explicit. Together with Theorem I on the sheet N052, for d = 3 the range 4/3+η_3 ≤ s ≤ 2−η(3) stays open. For d ≥ 4 the non-integer s between 4/3+η_d and d−1−η(d) stay open, except for what the first text (constructor_Z.md, exponents just above integers) gives; I did not read that text. The proposed sentences for the sheets are correct. For N047: the maximum principle holds for these s, with a constant C(d,s) that is not bounded as s ↑ d−1.

The method is limited to the integer d−1, as remark R3 says: for k ≤ d−2 the function |F| has no strong maximum principle at s = k.

## 8. Novelty and credit

Three searches on the question and one on the tensor (30 December 2026).
- *Question 1.2(a), maximum principle.* No result found for exponents in (1,d−1) close to d−1. Jaye–Nazarov prove (a) for s ∈ (d−1,d), Prat–Tolsa (arXiv:1502.01483) for s ∈ (0,1). Eiderman–Nazarov (arXiv:1701.04500) prove the maximum principle for 0 < s < 1 and call the general case open; the abstract of a talk of V. Eiderman of 2026 (mathnet.ru) still does so for 1 < s < d−1.
- *Two recent preprints, integers only.* "Riesz transforms and uniform rectifiability in higher codimension" (24 September 2026; AD-regular measures, 2 ≤ n ≤ d−2) and L. Chen, H. Liu, H. Liu, arXiv:2609.32179 (26 September 2026; flatness of reflectionless measures under a finite orthogonal energy or flatness outside a ball). I read the introductions and searched the texts for non-integer exponents, stress tensor and maximum principle: no overlap with Theorem Y, Lemma 5 or Proposition 6. The second paper quotes a question of Tolsa (survey of 2026, Question 4.10): is every reflectionless measure with n-growth flat, 2 ≤ n ≤ d−1? Proposition 6 is a partial positive answer for n = d−1; this is worth a sentence.
- *Tensor.* F⊗F−½|F|²I with divergence F div F is the stress–energy tensor, "a standard notion in mechanics and calculus of variations" (S. Serfaty, Lectures on Coulomb and Riesz gases, arXiv:2407.21194, Definition 6.1 and (6.1.6)). One sentence with this credit would be good. New is the use for a measure that is only reflectionless, with the error O(ε) (Lemma 5).
- The reduction in Corollary Y′ is due to Eiderman and Nazarov. I did not open the sources that §9 names for the touching balls and for d = 2; no step of the proof rests on them.

## Log
- 1:32 AM PT text frozen, md5 checked; skeleton saved
- 1:34 AM PT Section 1 derived: kernel, div K, (1.1) uniform since s >= 3/2; existence of F (difference of brackets, sum of the antisymmetric parts), (1.2) equivalent to the definition of Jaye-Nazarov, independence of phi_0, splitting (1.3), scaling: correct. Lemma 1 (doubling radii t_i = 6^i, 3 t_{i-1} = t_i/2, two cases) VALID, constant depends on d only. Lemma 2 (cut-off, div F >= omega_d r^eps mu(B)) VALID, C_0(d) uniform in eps.
- 1:34 AM PT Section 2: Lemma 3 derived: induction (2.1) including i = 0, order L then delta_0, exponent 1/s in [1/(d-1), 2/3], covering with 6^{di} balls against decay 6^{-2di}: VALID (|F| <= 1 is not needed). (2.2), (2.3): VALID. Section 3: Lemma 4: VALID (uniform tails, near-diagonal parts by (1.1), use of Lemma 3 for the exponents s_j).
- 1:35 AM PT Lemma 5 derived: stress identity by mollification (F bounded, div in L1_loc), (4.1), |A(rho)| <= C rho uniformly in eps (kernel means: 0 <= d_R Phi_rho <= R^-s by rearrangement; Taylor for |v| >= 2 rho; the regularised value <X.F> = 0 is used), eps = 0 by double mollification, part (ii) with kappa_tau = 1/|h|: VALID. Components (4.2)-(4.4) recomputed: correct.
- 1:35 AM PT Proposition 6 derived: Step 1 (v = u - x.e subharmonic, constant on B+), Step 2 (blow-up at the nearest point, mu' planar, reflection, b = 0, omega = -e), Step 3, Step 4 (G_phi'' = -P_phi, |P_phi| <= k G_phi, zero Cauchy data): VALID. F discontinuous on supp mu does no harm: only g in L^infty is used.
- 1:38 AM PT Section 6 derived: (6.1) attained supremum, (6.2) limit plane {x.e = -1} (0 lies on the side where F_0 = e), (6.3), (6.4) Harnack with Delta q = O(eps/dist^2). Lemma 7: (a) R_j -> infinity, chain of C(1+log R_j) balls, C_1 = C_1(d), theta_0 after C_1, h' = 0 since nu_{0,t} stays eta-close to F; (b) T_j/r_j -> infinity, h' = 0 since 0 in supp nu by Lemma 4: VALID.
- 1:38 AM PT Section 7 derived: Lemma 8 (zeta'' >= 2k zeta, |N:D^2 phi| <= k g phi because N >= 0, tr N <= k g): VALID. Lemma 9: (7.1), |h(z)| <= tau_j/8, tau_j = o(log 1/eps), Steps 1-4: VALID. Section 8: (a), (b) (second derivative of g_phi + (int phi) log|h| is a measure), (c), (8.2), Liouville step (mean over spheres, -c c_1 R^2 against log R - C; then harmonic, bounded L^1 means, constant): VALID. First pass complete: no gap found.
- 1:40 AM PT Question 1.2(a) and the definition on sheet N052 compared: (1.2) uses the same pairing. Corollary Y': reduction on N047 read and derived again for all s in (1,d-1) (theta_n bounded above by Lemma 2, below by the variant |F| <= delta + C Lambda of Lemma 1, limit nonzero, pairing -> 0): correct
- 1:43 AM PT checks.py: (a) spherical mean of K: |Kbar_rho(v)| |v|^s <= 1 for d = 3, 4, 6 and eps = 0.02 to 0.5, |Kbar-K| <= 0.26 rho^2 |v|^(-s-2); (b) density |y|^(-eps) on R^k: tangential field c(eps) y/|y| with c(eps)/eps between 5.7 and 9.2, so not reflectionless; (c) Delta(r + log h) = -|Dw|^2 from an independent expansion; (d) tensor identity
- 1:44 AM PT planar_density.py: for c_0|y|^(-eps), d = 3: r/eps + log|h| = log(|h|+|x|) - 1 + O(eps) (6 points, difference <= 5e-4 at eps = 1e-4), source (2/|y|)dy on the plane = tangential field; this is the term that Lemma 5 excludes for reflectionless mu
- 1:44 AM PT Sections 1 to 3 of this report written
- 1:45 AM PT Section 4 (own derivations) written
- 1:45 AM PT Sections 5 to 8 written
- 1:52 AM PT second complete reading of the frozen text, every step derived again: no change of the verdict
- 1:52 AM PT 3 web searches on the question, 1 on the stress-energy tensor; two preprints of September 2026 looked through (integers only, no overlap); Section 8 rewritten, two cosmetic remarks added
- 1:52 AM PT credit of the reduction (Eiderman-Nazarov, proof of Theorem 2.3) and hypothesis of Question 1.2 (growth only) checked in the sources; report finished
