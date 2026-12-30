Curated by Paata Ivanisvili

# Additions on Riesz transforms and reflectionless measures: N047 (s = 1), N055, N060, N054

Constructor's text, 29 December 2026, PT. The proofs were found by the literature search of this project (one searcher wrote them, a second one checked them); they have had no hostile audit and no blind reconstruction before this target was opened. Collected from `catalog/recheck/sweep_2026_12_29_older/` (`report.md` and the notes named below), text unchanged. Words such as "this sheet" or "the sheet" refer to the problem sheets in `problems/`.

Parts: **A** N047, the maximum principle for s = 1 (report 1.17; long version `notes_D.md`); **B** N055, growth of reflectionless measures along a sequence of radii (report 1.7); **C** N060, reflectionless measures with a continuous field (report 1.16); **D** N054, solutions with atoms (report 1.4, only the Proposition in (ii); part (i) is literature).

---

# Part A

### 1.17. N047 (maximum principle for Riesz transforms): the case s = 1 holds in every dimension

**Open item of the sheet.** Conjecture 1.1 of Eiderman–Nazarov (2018): sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ| for μ = ρdm_d, ρ ≥ 0 continuous with compact support; open for s = 1 and for 4/3+η_d ≤ s < d−1. For s = 1 the sheet says that lines carry reflectionless measures, so that a stability theorem for lines and a classification of the 1-reflectionless measures would be needed. The proof below avoids the classification.

**Known results used (texts read).** (K1) J. Mateu, L. Prat, J. Verdera, *Capacities associated with scalar signed Riesz kernels, and analytic capacity*, Indiana Univ. Math. J. 60 (2011) (arXiv:1004.2170), Lemma 1: for K(x) = x/|x|² and the sum p_i over the three vertices of the products K_iK_i (i-th coordinates), p_i = Σ_{j≠i}(a_ib_j−b_ia_j)²/(|a|²|b|²|a+b|²) ≥ 0, a = x_2−x_1, b = x_3−x_2. (K2) L. Prat, X. Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015) (arXiv:1502.01483), Main Lemma 3.1: for s < 1 the curvature of a reflectionless measure is bounded at almost every point of a ball by its density (model for Step 3). (K3) the compactness argument of Eiderman–Nazarov (arXiv:1701.04500, Theorem 2.3) and (E) on the sheet: sup_{ℝ^d}|R¹μ| ≤ sup_{supp μ}|R¹μ|+C_1θ_μ, θ_μ = sup_{x,r}μ(B(x,r))/r.

**Theorem.** *Let d ≥ 2. There is C = C(d) with θ_μ ≤ C sup_{supp μ}|R¹μ|, hence sup_{ℝ^d}|R¹μ| ≤ C′ sup_{supp μ}|R¹μ|, for all μ = ρdm_d, ρ ≥ 0 continuous with compact support.*

*Proof. Step 0.* Let c(x,y,z) be the Menger curvature, c² = 4Σ_{i<j}(a_ib_j−a_jb_i)²/(|a|²|b|²|a+b|²). By (K1) p_i ≤ c²/4 and Σ_ip_i = c²/2. Write Rσ = K∗σ for σ with a bounded density of compact support. By Fubini, in every orthonormal basis:
(2) ∫(R_iσ)²dσ = ⅓∭p_idσ³ ≤ c²(σ)/12 = ½∫|Rσ|²dσ, so ∫(R_iσ)²dσ ≤ Σ_{j≠i}∫(R_jσ)²dσ;
(3) |Rσ(x)|²+2∫K(y−x)·Rσ(y)dσ(y) = ½∬c(x,y,z)²dσ(y)dσ(z).
*Step 1 (compactness).* If the theorem fails, there are ν_n of the given form with θ_{ν_n} ≤ 1, ε_n = sup_{supp ν_n}|Rν_n| → 0, ν_n(B(0,1)) ≥ ½. Let 𝓕 be the set of all measures ν ≠ 0 that are weak limits of sequences with θ_{ν_n} ≤ 1, ε_n → 0. Then 𝓕 ≠ ∅, ν(B(x,r)) ≤ r for ν ∈ 𝓕, 𝓕∪{0} is closed under weak limits, and 𝓕 is invariant under rigid motions and ν ↦ λ^{−1}ν(a+λ·). We show 𝓕 = ∅. *Decomposition:* let φ be Lipschitz with support in B(a,2R), χ a smooth cut-off, χ = 1 on B(a,4R), χ = 0 off B(a,8R). For y ∈ B(a,2R)
(4) R(φν)(y) = φ(y)Rν(y)+g(y)−φ(y)(V+h(y)), g(y) = ∫(φ(w)−φ(y))χ(w)K(y−w)dν(w), V = ∫(1−χ(w))K(a−w)dν(w), h(y) = ∫(1−χ(w))[K(y−w)−K(a−w)]dν(w).
V does not depend on φ. Let P = P_ν(a,R) = Σ_{k≥0}2^{−k}ν(B̄(a,2^kR))/(2^kR) ≤ 2. If |∇φ| ≤ C/R and θ_ν ≤ 1, then on B(a,2R) |g|, |h| ≤ CP, |∇h| ≤ CP/R, |g(y)−g(x)| ≤ C(|x−y|/R)log(20R/|x−y|). Since ∫R(φν)dφν = 0, for 0 ≤ φ ≤ 1:
(5) |V|∫φ²dν ≤ (sup_{supp ν}|Rν|+CP)∫φdν.
*Step 2 (no ν ∈ 𝓕 lies on a line).* Otherwise ν = fH¹|_L, f bounded, and a blow-up at a Lebesgue point of f gives cH¹|_{ℝe_1} ∈ 𝓕, c > 0. Call it ν, ν_n → ν. Let φ ∈ C_c^∞ be radial, nonincreasing in |x|, positive exactly in B(0,1); use (4) with a = 0 and the cut-off χ_1(·/M), M ≥ 2; then |h| ≤ C/M on B(0,1). The functions g_{n,M} converge uniformly on B(0,1) to g_M(y) = ∫(φ(w)−φ(y))χ_1(w/M)K(y−w)dν(w), which on ℝe_1 is odd and parallel to e_1. Integrating (4) against φν_n gives limsup_n|V_{n,M}| ≤ C/M. So for σ_n = φν_n limsup_nΣ_{j≥2}∫(R_jσ_n)²dσ_n ≤ C/M², by (2) also limsup_n∫(R_1σ_n)²dσ_n ≤ C/M², and ∫(e_1·g_M)²φdν ≤ C/M². But for M → ∞, 0 < t < 1, e_1·g_M(te_1) → c∫_0^∞(φ(t−u)−φ(t+u))du/u > 0, a contradiction.
*Step 3 (curvature at almost every point).* Let ν ∈ 𝓕, a ∈ supp ν, R > 0, ω(t) = t log(40/t). Then for ν-almost every x ∈ B(a,R)
(6) ∬_{B(a,R)²}c(x,y,z)²dν(y)dν(z) ≤ Cω(P_ν(a,R)).
Let ν_n → ν, φ = 1 on B(a,R), supp φ ⊂ B(a,2R), |∇φ| ≤ 2/R, x ∈ B(a,R)∩supp ν_n, σ = φν_n, P = P_{ν_n}(a,R). By (4) Rσ = u−φV with u = φRν_n+g_2, g_2 = g−φh, and by (4) for φ² (same V) R(φσ)(x) = u′−V, |u′| ≤ ε_n+CP. As K is odd, the left side of (3) at x is |u−V|²+2T+2S−2g_2·(u−V)+2V·(u′−V) = |u|²−|V|²+2V·(u′−u+g_2)−2g_2·u+2T+2S, with T(x) = ∫K(y−x)·Rν_n(y)φ(y)²dν_n(y), S(x) = ∫K(y−x)·(g_2(y)−g_2(x))dσ(y). Since 2V·w−|V|² ≤ |w|², V drops out:
(7) ½∬c(x,y,z)²dσdσ ≤ C(ε_n+P)²+2T(x)+2|S(x)|.
*S:* split at |x−y| = τR; the inner part is ≤ Cτlog(20/τ)+CP², the outer one ≤ CP²/τ; τ = P/2 gives |S| ≤ Cω(P). *T:* for ψ ≥ 0 Lipschitz with support in B(a,R), ∫ψTdν_n = ∫Rν_n·R(ψν_n)φ²dν_n → 0, because |Rν_n| ≤ ε_n and R(ψν_n) is bounded on supp ν_n uniformly in n by (4) and (5) (∫φ²dν_n → ∫φ²dν > 0). Integrate (7) against ψν_n and let n → ∞ (c² ≥ 0, set to 0 on the diagonals, is lower semicontinuous, the diagonals are ν³-null because ν has no atoms, ω is increasing on (0,2], limsup P_{ν_n}(a,R) ≤ P_ν(a,R)); this gives (6).
*Step 4.* Let ν ∈ 𝓕, a ∈ supp ν. By Step 2 supp ν is not in a line, so ∭c²dν³ > 0. By (6) for R = 1, 2, … there is x_0 with 0 < κ = ∬c(x_0,y,z)²dνdν < ∞ for which (6) holds for all large integers R. So ω(P_ν(a,R)) ≥ κ/(2C) for large R, hence P_ν(a,R) ≥ p_0 > 0, and ν(B(x_0,r)) ≥ p_1r for all large r. Let ν_∞ be a weak limit of λ^{−1}ν(x_0+λ·), λ → ∞. Then ν_∞ ≠ 0, ν_∞ ∈ 𝓕, and by scaling ∬_{|y|,|z|>δ}c(0,y,z)²dν_∞dν_∞ ≤ liminf_λ∬_{|y−x_0|,|z−x_0|>δλ}c(x_0,y,z)²dνdν = 0 for every δ > 0, because κ < ∞. So supp ν_∞ lies on a line through 0, a contradiction to Step 2. Hence 𝓕 = ∅. ∎

**What it settles.** The case s = 1, all d ≥ 3, of the first open point of the sheet (and s = 1 for densities on round m-spheres, m ≥ 2). With the sheet (1 < s < 4/3+η_d) the principle now holds for all 0 < s < 4/3+η_d and for d−1 ≤ s < d. **Still open:** 4/3+η_d ≤ s < d−1. The constant is not explicit. The argument needs the positivity of the symmetrized kernel, which fails for s > 1. *By-product (sketch in notes_D.md):* flatness of AD-regular 1-reflectionless measures in every ℝ^d. **Remark for the project.** Step 2 answers the open Problem "missing lemma (ML_1): stability of lines" of paper/riesz-max-principle, Section "Open problems", in the affirmative, for every d ≥ 2; the second input named there (all 1-reflectionless measures are flat) is not needed. Eiderman and Nazarov name the curvature estimates as the obstacle to s ≥ 1; at s = 1 the symmetrized kernel is still positive, and the only new difficulty is the line.

**Confidence:** high. *What was checked, and by whom:* the proof was written by one helper searcher. The first version of this entry was entered before anybody had checked it. Afterwards I re-derived every step by hand (Steps 0–4, the bounds for g, h and the modulus of g, the cancellation of V in (7), the limits, the scaling in Step 4) and found no gap; I tested (K1), (3), (4) and the algebra before (7) with an independent program (random point masses, d = 2, 3, 4, relative errors below 10^{−14}; for (K1) below 10^{−8}) and the sign in Step 2 by quadrature; I read (K1), (K2) and (K3) in the papers; (E) is Theorem E of paper/riesz-max-principle. *Not done:* a hostile audit and a blind reconstruction.

## Long version of Part A

## N047 (HIT of type (b): the maximum principle holds for s = 1 in every dimension)

**Theorem (derived here on 29 December from the known results (K1)–(K3); not yet checked by anybody else).** Let d ≥ 2. There is C = C(d) such that for every μ = ρ dm_d with ρ ≥ 0 continuous and compactly supported

(1) θ_μ := sup_{x,r} μ(B(x,r))/r ≤ C sup_{supp μ}|R¹μ|, and therefore sup_{ℝ^d}|R¹μ| ≤ C′ sup_{supp μ}|R¹μ|.

So Conjecture 1.1 of Eiderman–Nazarov is true for s = 1 and all d ≥ 3. This is the case s = 1 of the first open point of the sheet. The sheet says that one would need a stability statement for lines and the flatness of 1-reflectionless measures. Step 2 is the stability statement; Steps 3 and 4 make the flatness theorem unnecessary. The constant is not explicit. *Corollary:* the principle also holds for s = 1 and μ = f dσ on round m-spheres, m ≥ 2, f ≥ 0 continuous (the case s = 1 of the last open point): R¹μ is continuous on ℝ^d, so (1) passes from the mollified measures to μ.

**Known results used (texts read).**
- (K1) J. Mateu, L. Prat, J. Verdera, *Capacities associated with scalar signed Riesz kernels, and analytic capacity*, Indiana Univ. Math. J. 60 (2011), DOI 10.1512/iumj.2011.60.4355, arXiv:1004.2170, Lemma 1 and its proof. Let K(x) = x/|x|², x_1, x_2, x_3 ∈ ℝ^d distinct, a = x_2−x_1, b = x_3−x_2, and let p_i be the sum over the three vertices of the products K_iK_i, e.g. K_i(x_1−x_2)K_i(x_1−x_3). Then p_i = Σ_{j≠i}(a_ib_j−b_ia_j)²/(|a|²|b|²|a+b|²).
- (K2) L. Prat, X. Tolsa, *Non-existence of reflectionless measures for the s-Riesz transform when 0 < s < 1*, Ann. Acad. Sci. Fenn. Math. 40 (2015), DOI 10.5186/aasfm.2015.4055, arXiv:1502.01483, Main Lemma 3.1: for a reflectionless measure and s < 1 the "curvature" is bounded at almost *every* point of a ball by the square of the density of the ball. Step 3 is a version of this for s = 1, with smooth cut-offs and without L²(μ)-boundedness.
- (K3) The compactness argument of Eiderman–Nazarov (arXiv:1701.04500, Theorem 2.3) and (E) on the sheet: sup_{ℝ^d}|R¹μ| ≤ sup_{supp μ}|R¹μ| + C_1θ_μ.

**Step 0 (consequences of (K1)).** Let c(x,y,z) be the Menger curvature; c² = 4Σ_{i<j}(a_ib_j−a_jb_i)²/(|a|²|b|²|a+b|²). So p_i ≤ c²/4 and Σ_ip_i = c²/2. Let Rσ = K∗σ, where σ has a bounded density with compact support. Since d ≥ 2, all integrals below converge absolutely, and Fubini's theorem gives, in every orthonormal basis,

(2) ∫(R_iσ)²dσ = ⅓∭p_i dσ³ ≤ c²(σ)/12 = ½∫|Rσ|²dσ, that is, ∫(R_iσ)²dσ ≤ Σ_{j≠i}∫(R_jσ)²dσ;

(3) |Rσ(x)|² + 2∫K(y−x)·Rσ(y) dσ(y) = ½∬c(x,y,z)²dσ(y)dσ(z) for every x.

**Step 1 (compactness).** Suppose that (1) fails. By scaling there are ν_n = ρ_n dm_d (ρ_n ≥ 0 continuous, compactly supported) with θ_{ν_n} ≤ 1, ε_n := sup_{supp ν_n}|Rν_n| → 0 and ν_n(B(0,1)) ≥ ½. Let 𝓕 be the set of all measures ν ≠ 0 that are weak limits of sequences with θ_{ν_n} ≤ 1 and ε_n → 0. So 𝓕 ≠ ∅. Every ν ∈ 𝓕 satisfies ν(B(x,r)) ≤ r. 𝓕 ∪ {0} is closed under weak limits (diagonal sequences), and 𝓕 is invariant under rigid motions and under ν ↦ λ^{−1}ν(a+λ·). We show that 𝓕 = ∅.

*Decomposition.* Let φ be Lipschitz with support in B(a,2R), let χ = 1 on B(a,4R), χ = 0 off B(a,8R), χ smooth, 0 ≤ χ ≤ 1. For ν with bounded density and compact support and for y ∈ B(a,2R)

(4) R(φν)(y) = φ(y)Rν(y) + g(y) − φ(y)(V + h(y)), where g(y) = ∫(φ(w)−φ(y))χ(w)K(y−w)dν(w), V = ∫(1−χ(w))K(a−w)dν(w), h(y) = ∫(1−χ(w))[K(y−w)−K(a−w)]dν(w).

V does not depend on φ. Let P = P_ν(a,R) = Σ_{k≥0}2^{−k}ν(B̄(a,2^kR))/(2^kR) ≤ 2. If |∇φ| ≤ C/R and θ_ν ≤ 1, then |g|, |h| ≤ CP and |∇h| ≤ CP/R on B(a,2R), and |g(y)−g(x)| ≤ C(|x−y|/R)log(20R/|x−y|); use |K(p)−K(q)| = |p−q|/(|p||q|). Since ∫R(φν)·dφν = 0 by antisymmetry, (4) gives

(5) |V|∫φ²dν ≤ (sup_{supp ν}|Rν| + CP)∫φ dν for φ ≥ 0.

**Step 2 (no measure in 𝓕 is supported on a line).** Let ν ∈ 𝓕 be supported on a line L. Since ν(B(x,r)) ≤ r, ν = f H¹|_L with f bounded. Blow up at a Lebesgue point of f with f > 0: this gives cH¹|_{ℝe_1} ∈ 𝓕 with c > 0, after a rotation. Call this measure ν and let ν_n → ν as in the definition of 𝓕. Let φ ∈ C_c^∞ be radial, nonincreasing in |x|, and positive exactly in B(0,1). Use (4) with a = 0 and with χ replaced by χ_M = χ_1(·/M), χ_1 radial, χ_1 = 1 on B(0,1), M ≥ 2; then |h| ≤ C/M on B(0,1). The functions g_{n,M} converge uniformly on B(0,1) to the continuous function g_M(y) = ∫(φ(w)−φ(y))χ_M(w)K(y−w)dν(w), because the kernel is bounded, it is continuous off the diagonal, and ν_n(B(y,δ)) ≤ δ. By symmetry g_M is odd, so ∫g_Mφ dν = 0, and integrating (4) against φν_n gives limsup_n|V_{n,M}| ≤ C/M. On ℝe_1 the vector g_M is parallel to e_1. Let σ_n = φν_n. Hence limsup_nΣ_{j≥2}∫(R_jσ_n)²dσ_n ≤ C/M², and by (2) also limsup_n∫(R_1σ_n)²dσ_n ≤ C/M². Therefore ∫(e_1·g_M)²φ dν ≤ C/M². But for M → ∞ and 0 < t < 1

e_1·g_M(te_1) → c p.v.∫φ(s)ds/(t−s) = c∫_0^∞(φ(t−u)−φ(t+u))du/u > 0 (φ(s) := φ(se_1)),

because |t−u| ≤ t+u, and φ(t−u) > 0 = φ(t+u) for 1−t < u < 1+t. This is a contradiction. □

**Step 3 (pointwise bound for the curvature).** Let ν ∈ 𝓕, a ∈ supp ν, R > 0, ω(t) = t log(40/t). Then for ν-almost every x ∈ B(a,R)

(6) ∬_{B(a,R)²}c(x,y,z)²dν(y)dν(z) ≤ Cω(P_ν(a,R)).

*Proof.* Let ν_n → ν be as in the definition. Let φ = 1 on B(a,R), 0 ≤ φ ≤ 1, supp φ ⊂ B(a,2R), |∇φ| ≤ 2/R. Fix n and x ∈ B(a,R) ∩ supp ν_n, σ = φν_n, P = P_{ν_n}(a,R). By (4), Rσ = u − φV on supp ν_n with u = φRν_n + g_2, g_2 = g − φh, and, by (4) for φ² (same V), R(φσ)(x) = u′ − V with |u′| ≤ ε_n + CP. Since K is odd, ∫K(y−x)φ(y)dσ(y) = −R(φσ)(x) and ∫K(y−x)dσ(y) = −Rσ(x). So the left side of (3) is, with all functions taken at x,

|u−V|² + 2T + 2S − 2g_2·(u−V) + 2V·(u′−V) = |u|² − |V|² + 2V·(u′−u+g_2) − 2g_2·u + 2T + 2S,

T(x) = ∫K(y−x)·Rν_n(y)φ(y)²dν_n(y), S(x) = ∫K(y−x)·(g_2(y)−g_2(x))dσ(y).

Since 2V·w − |V|² ≤ |w|², (3) gives ½∬c(x,y,z)²dσ(y)dσ(z) ≤ C(ε_n+P)² + 2T(x) + 2|S(x)|. (7)

*S:* the part |x−y| < τR of the integral is at most C∫_{|x−y|<τR}log(20R/|x−y|)dν_n(y)/R + CP² ≤ Cτlog(20/τ) + CP², and the rest is at most CP·ν_n(B(a,2R))/(τR) ≤ CP²/τ. With τ = P/2 ≤ 1 we get |S(x)| ≤ Cω(P). *T:* let ψ ≥ 0 be Lipschitz with compact support in B(a,R). By Fubini ∫ψT dν_n = ∫Rν_n·R(ψν_n)φ²dν_n. By (4) for ψ and by (5), where ∫φ²dν_n → ∫φ²dν > 0, the functions R(ψν_n) are bounded on supp ν_n ∩ B(a,2R) uniformly in n. So |∫ψT dν_n| ≤ C(ψ,ν)ε_n → 0. Now integrate (7) against ψν_n and let n → ∞. Since c² ≥ 0 is continuous off the diagonals and limsup P_{ν_n}(a,R) ≤ P_ν(a,R), we get ½∫ψ(x)∬_{B(a,R)²}c(x,y,z)²dν(y)dν(z)dν(x) ≤ Cω(P_ν(a,R))∫ψ dν for all such ψ, which is (6). □

**Step 4 (end).** Let ν ∈ 𝓕 and a ∈ supp ν. By Step 2, supp ν is not contained in a line, so ∭c²dν³ > 0. By (6) for R = 1, 2, 3, … there is x_0 with 0 < κ := ∬c(x_0,y,z)²dν(y)dν(z) < ∞ for which (6) holds for all integers R > |x_0−a|. So Cω(P_ν(a,R)) ≥ κ/2 for all large integers R; hence P_ν(a,R) ≥ p_0 > 0, and since the tail Σ_{k>m} of P_ν is at most 2^{−m}, ν(B(x_0,r)) ≥ p_1r for all large r, with p_1 > 0. Let ν_λ = λ^{−1}ν(x_0+λ·), and let ν_∞ be a weak limit of a sequence ν_λ, λ → ∞. Then ν_∞(B̄(0,r)) ≥ p_1r, so ν_∞ ≠ 0 and ν_∞ ∈ 𝓕. By scaling, for every δ > 0,

∬_{|y|>δ,|z|>δ}c(0,y,z)²dν_∞dν_∞ ≤ liminf_λ∬_{|y−x_0|>δλ,|z−x_0|>δλ}c(x_0,y,z)²dν(y)dν(z) = 0, because κ < ∞.

So any two points of supp ν_∞∖{0} are collinear with 0, and supp ν_∞ is contained in a line. This contradicts Step 2. So 𝓕 = ∅ and (1) holds; the second part of (1) is (E). ∎

**Checks.** (K1) in the form p_e = ¼c²|π_Pe|² (P the plane of the triangle, π_P the orthogonal projection) and Σp_i = c²/2: numerically for random triples, d = 2, …, 5 (error 10^{−13}). The algebra before (7): random vectors (10^{−14}). (2): random clouds in ℝ³, largest share of one direction 0.45 < ½. The result agrees with d = 2, where C′ = 1 is known, and with C*(d,s) → ∞ as s ↑ 1 (sheet, (B)): the constant jumps at s = 1, as it does at s = d−1.

**Remarks.** (a) For s < 1 the same proof works (the symmetrized kernel is positive); for s > 1 it is not positive, and nothing follows. (b) For integers s = m ≥ 2 the stability of m-planes would follow from "a reflectionless measure of growth m with a flat blow-down is flat"; positivity is missing for Step 3. (c) *By-product for N051/N052 (b), n = 1.* The sheets quote Tolsa's remark that flatness is known for n = 1; the proof in the literature (Jaye–Nazarov 2013) is for the plane. For an AD-regular 1-reflectionless measure in ℝ^d, d ≥ 3, the argument of Step 3 with truncated kernels gives a bound C instead of Cω(P) in (6), so, as in Step 4, some blow-down lies on a line, and Theorem 2 of the manuscript on flat reflectionless measures (every n and d) shows that the measure is flat (sketch, not checked in detail).

**Other results of the search (first pass).** (T1) The maximum principle of Agmon and Miranda, ‖∇u‖_{L^∞(Ω)} ≤ C‖∇u‖_{L^∞(∂Ω)} for Δ²u = 0 with C independent of Ω, would give s = d−3, because R^sμ = c∇u with u biharmonic off supp μ. It fails for d ≥ 4: A. Barton, S. Mayboroda, arXiv:1508.04993, Section 3.1 (text seen), with the counterexamples of Maz'ya–Nazarov–Plamenevskii, Pipher–Verchota (1992, Section 10; 1995, Theorem 2.1) and Maz'ya–Rossmann (Ann. Global Anal. Geom. 10 (1992), Theorem 8). *Failing hypothesis:* the boundary layers there are signed, whereas μ ≥ 0 in N047. (T2) Gradient bounds for the obstacle problem of (−Δ)^σ, 1 < σ < 2 (Danielli–Haj Ali–Petrosyan, arXiv:2305.07201, seen in part): the bound is through Δψ, not ∇ψ. (T3) Evans–Vasilesco theorems exist only for scalar potentials (H. Wallin, Math. Scand. 19 (1966), Theorem 1). Eiderman's abstract of 7 December 2026 (known) still lists only 0 < s < 1 and d−1 ≤ s < d.

**Verdict.** HIT (b) for s = 1 (all d). NEAR MISS (T1) for the other s.

---

---

# Part B

### 1.7. N055 (growth of reflectionless measures): Question 10.4 along a sequence of radii for 2 < s < 8, for s ≥ d−7 and for all d ≤ 19

**Open item of the sheet used here.** μ(B(0,R_j)) ≥ R_j^{s/2+ε} for a sequence R_j → ∞ was known for non-integer s only (for 3 < s < d−3 with d ≤ 11); for integers s nothing was known.

**Source in another field.** The monotonicity formula for stationary harmonic and biharmonic maps (S.-Y. A. Chang, L. Wang, P. C. Yang, Comm. Pure Appl. Math. 52 (1999), 1113–1137; G. Angelsberg, Math. Z. 252 (2006), 287–293). For s = d−3 the potential U = |x|^{1−s}*μ satisfies Δ²U = cμ, and "reflectionless" means that U is critical under inner variations. For measures the formula is the test with the field |x|^{1−s}x; this test works for other s, too.

**Theorem A (derived here).** *Let 1 < s < d−1 and let s ≤ 5 or s ≥ d−3. If μ ≠ 0 is nice (μ(B(x,r)) ≤ Λr^s) and reflectionless for the s-Riesz transform, then limsup_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g < s−1.* Since s−1 > s/2 for s > 2, this is the bound of Question 10.4 for a sequence of radii, for s = 3, 4, 5 in all dimensions d ≥ s+2, for s ∈ {d−3, d−2}, s ≥ 3, and for non-integer 3 < s ≤ 5, d ≥ 12.

*Proof.* K(x) = x|x|^{−s−1}, σ = (d+1−s)/2 > 1, τ = (s−1)/2, σ+τ = d/2, X_p(x) = |x−p|^{1−s}(x−p). For a nice measure ν ≥ 0 with compact support let Q_p(ν) = ∬(X_p(x)−X_p(y))·K(x−y)dν(x)dν(y); it converges absolutely, since |X_p(x)−X_p(y)| ≤ C|x−y|(|x−p|^{1−s}+|y−p|^{1−s}) and ∫_{|x−y|<r}|x−y|^{1−s}dν(y) ≤ CΛr.
*Step 1: Q_p(ν) ≥ c∫_0^∞(r^{1−s}ν(B(p,r)))²dr/r ≥ c′(t^{1−s}ν(B(p,t)))² for all t.* Let p = 0 and let ν first have a density in C_c^∞(ℝ^d∖0); U = |x|^{1−s}*ν, V = x·∇U, (−Δ)^σU = κν, κ > 0. As ∇|x|^{1−s} = −(s−1)K, Q_0(ν) = −(2/((s−1)κ))∫|x|^{1−s}V(−Δ)^σU dx. From (−Δ)^σ(|x|^{iξ}Y_l) = A_l(ξ)|x|^{iξ−2σ}Y_l, A_l(ξ) = 4^σΓ((l−iξ)/2+σ)Γ((l+d+iξ)/2)/[Γ((l−iξ)/2)Γ((l+d+iξ)/2−σ)], and Plancherel's theorem in t = log|x|, Q_0(ν) = (1/(π(s−1)κ))Σ_{l,m}∫(−Im A_l(ξ)/ξ)|V̂_{lm}(ξ)|²dξ. For ξ = 2η > 0, a = l/2 and θ(b) = arg Γ(b+iη) we have −arg A_l = P_l = θ(a+σ)+θ(a+τ)−θ(a)−θ(a+σ+τ). As θ′(b) = Σ_{k≥0}η/((b+k)²+η²), θ is increasing and strictly concave, so P_l > 0. If σ ≤ 2 (s ≥ d−3), then P_l < θ(a+2)−θ(a) = arg(a+iη)+arg(a+1+iη) < π; by symmetry the same holds if τ ≤ 2 (s ≤ 5). So −Im A_l(ξ)/ξ = |A_l| sin P_l/ξ > 0 for all l and ξ. For l = 0 it has a positive limit at ξ = 0 and grows like ξ^{2σ−2}, so it is ≥ c > 0, and Q_0(ν) ≥ c∫_0^∞|V_0(r)|²dr/r with the spherical mean V_0 of V. By the divergence theorem and (−Δ)|x|^{1−s} = (s−1)(d−1−s)|x|^{−s−1} > 0, −V_0(r) = c″r^{2−d}∫∫_{B_r}(−Δ)|x−y|^{1−s}dx dν(y) ≥ cr^{1−s}ν(B_r). General ν: remove B(0,δ), mollify, and pass to the limit.
*Step 2.* Suppose μ(B(0,r)) ≤ C_1r^g for r ≥ 1, g < s−1. Then ∫(1+|x|)^{−s}dμ < ∞ and μ is diffuse at infinity, so ∬(φ(x)−φ(y))·K(x−y)dμdμ = 0 for all φ ∈ Lip_0(ℝ^d;ℝ^d) (Jaye–Nazarov II, Lemma 10.1), and by dominated convergence for φ = χ²X_p with χ = 1 on B(p,ρ), χ = 0 off B(p,2ρ), |∇χ| ≤ 2/ρ. Subtract this from Q_p(χμ): Q_p(χμ) = 2∬(χ(y)−χ(x))χ(x)X_p(x)·K(x−y)dμ(x)dμ(y).
*Step 3.* Let A(ρ) = sup{t^{1−s}μ(B(x,t)): |x| ≤ ρ, 0 < t ≤ ρ} ≤ Λρ, and let |p| ≤ ρ, ρ ≥ 1. Split the last integral: ρ/2 ≤ |x−p| ≤ 2ρ, |y−p| ≤ 4ρ gives at most Cρ^{1−s}μ(B(0,5ρ))A(6ρ)(1+log⁺(Λρ/A(6ρ))); |x−p| < ρ/2, ρ ≤ |y−p| ≤ 4ρ gives Cρ^{−s}μ(B(0,5ρ))∫_{B(p,ρ/2)}|x−p|^{2−s}dμ ≤ Cρ^{1−s}μ(B(0,5ρ))A(ρ); |y−p| > 4ρ gives CρA(6ρ)∫_{|y|>3ρ}|y|^{−s}dμ ≤ Cρ^{g+1−s}A(6ρ). So Q_p(χμ) ≤ C_2ρ^{g+1−s}(1+log⁺(Λρ/A(6ρ)))A(6ρ).
*Step 4.* By Step 1, for |p| ≤ ρ and t ≤ ρ, A(ρ)² ≤ ε(ρ)A(6ρ) with ε(ρ) ≤ C_3ρ^{g+1−s}log(2+ρ) → 0. With A(ρ) ≥ a_0 > 0 we get A(6ρ) ≥ 36A(ρ) for ρ ≥ ρ_1, hence A(6^jρ_1) ≥ 36^ja_0, against A(6^jρ_1) ≤ Λ6^jρ_1. ∎

**Extension.** (Same searcher, second pass; checked by me line by line; notation as above, η > 0, T(x) = arg(x+iη), P(a;σ,τ) = θ(a+σ)+θ(a+τ)−θ(a)−θ(a+σ+τ).)
*Lemma 1. If d ≤ 19, then 0 < P_l < π for all l, η and all s ∈ (1,d−1); so Theorem A holds for all these s.* Proof: P(a;σ,τ) increases in σ and in τ and, for fixed σ+τ, is largest at σ = τ (θ is concave); for an integer m, P(a;τ,m) = Σ_{k<m}[T(a+k)−T(a+k+τ)] does not increase with a (T is convex). So P_l ≤ P(0;19/4,5) = π/2+G, where G is the argument of N(η) = Π_{k=1}^4(k+iη)Π_{k=0}^4(k+19/4−iη). With t = η², 1024·Re N = 24320(t²−49)²+410400t(t−7)²+[5953555t²−44617225t+248853640] > 0 (exact; the discriminant of the bracket is negative), so |G| < π/2. For d = 20, s = 11 the lemma is false (η² = 8). ∎
*Theorem A′. Let 0 < κ ≤ s−1, γ = (s−1−κ)/2, and suppose (∗) P(l/2+γ/2;σ,κ/2) < π/2+T(γ/2) for all l ≥ 0, η > 0. Then limsup R^{−g}μ(B(0,R)) = ∞ for every g < κ.* Proof: use the field X_p = |x−p|^{−κ}(x−p) (κ = s−1 is Theorem A). In Step 1 write U_{lm}(r) = r^{−γ}W_{lm}(log r); then Q_0(ν) = C·Σ∫Re[(γ+iξ)A_l(−γ+iξ)]|Ŵ_{lm}(ξ)|²dξ, C > 0, with A_l(−γ+iξ) = 4^σΓ(a+σ−iη)Γ(a+σ+κ/2+iη)/(Γ(a−iη)Γ(a+κ/2+iη)), a = (l+γ)/2, ξ = 2η; the argument of (γ+iξ)A_l is T(γ/2)−P(a;σ,κ/2) ∈ (−π/2,π/2) by (∗). So Q_p(ν) ≥ c(t^{1−s+γ}ν(B(p,t)))² for all t. In Step 3 put A(ρ) = sup t^{1−s+γ}μ(B(x,t)) ≤ Λρ^{1+γ}; then ∫_{|x−y|≤6ρ}|x−y|^{1−s}dμ(y) ≤ C_ΛA(6ρ)^{1/(1+γ)}, and the three parts are at most C_Λρ^{g−κ}A(6ρ)^{1/(1+γ)}. Step 4: A(ρ)² ≤ Cρ^{g−κ}A(6ρ)^{1/(1+γ)} gives A(6ρ) ≥ 6^{2+γ}A(ρ) for large ρ, against A(ρ) ≤ Λρ^{1+γ}. ∎
*Lemma 2. (∗) holds for κ = 4 if s ≥ 5, and for κ = (s+1)/2 if s ≥ 3 and s ≥ d−7.* Proof: P(a;σ,2) = T(a)+T(a+1)−T(a+σ)−T(a+σ+1) < T(γ/2)+π/2 for a ≥ γ/2. In the second case σ ≤ 4, b := γ/2 = (s−3)/8, κ/2 = 2b+1, and P(a;σ,κ/2) ≤ P(b;4,2b+1) = T(b)+Σ_{k=1}^3[T(b+k)−T(3b+k)]−T(3b+4), where T(b+k)−T(3b+k) ≤ arctan(b/√((b+k)(3b+k))) < π/6. ∎

**What it settles.** Item (ii) of the open points (exponent above s/2 along a sequence R_j → ∞) for **2 < s < 8 (every d), for s ≥ d−7, s > 2, and for all s > 2 if d ≤ 19**, among them all integers in these ranges (exponents: every g < s−1 if s ≤ 5, s ≥ d−3 or d ≤ 19; every g < 4 if s ≥ 5; every g < (s+1)/2 if s ≥ d−7). **Still open:** all large R (item (i)); s = 2, where s−1 = s/2; 8 ≤ s < d−7 with d ≥ 20 (numerically (∗) holds with some κ > s/2 for d ≤ 37; for fixed s ≥ 8 and d → ∞ it fails, so large d needs another idea). **Confidence:** high (written by one searcher, checked line by line by a second one; numerical tests of Step 1; exact arithmetic for Lemma 1). It should go to the usual audit.

## Long version of Part B

## N055 (candidate HIT of type (b): Question 10.4 along a sequence of radii, for s = 3, 4, 5 and more)

**Open items (sheet).** Let μ ≠ 0 be nice and reflectionless, 1 < s < d−1, M(R) = μ(B(0,R)). (i) M(R) ≥ R^{s/2+ε} for all large R outside three intervals of s; (ii) the same for a sequence R_j → ∞, for integer s, and for non-integer 3 < s < d−3, d ≥ 12; (iii) M(R) ≥ cR^s.

**Theorems that would do it.** (T1) A monotonicity formula for critical points of the energy under inner variations, with homogeneity 0 (geometric measure theory: stationary harmonic and biharmonic maps). (T2) A lower bound for the number of charges in an infinite equilibrium of charges of one sign (Riesz gases, jellium, vortex lattices). (T3) A Liouville theorem for (−Δ)^σu = cμ with ∇u = 0 on μ.

**(T1) works.** For s = d−3 the potential U = |x|^{1−s}*μ satisfies Δ²U = cμ, and "reflectionless" says that U is critical for ∫|Δu|² under inner variations. The known formula is: S.-Y. A. Chang, L. Wang, P. C. Yang, *A regularity theory of biharmonic maps*, Comm. Pure Appl. Math. 52 (1999), 1113–1137, and G. Angelsberg, *A monotonicity formula for stationary biharmonic maps*, Math. Z. 252 (2006), 287–293 (I read the formula in arXiv:2605.14052, after (1.3), not in the two papers): Φ(a,r) − Φ(a,ρ) = 4∫_{B_r∖B_ρ}(|D∂_Xu|²|X|^{2−n} + (n−2)|∂_Xu|²|X|^{−n})dx with X = x−a and Φ(a,r) = r^{4−n}∫_{B_r}|Δu|² + boundary terms. For measures it is equivalent to testing with the field |X|^{1−s}X. This test works for other s, too, and gives the following statement. **The proof below is mine; nobody else has checked it.**

**Theorem A.** Let 1 < s < d−1, and s ≤ 5 or s ≥ d−3. If μ ≠ 0 is nice and reflectionless for the s-Riesz transform, then limsup_{R→∞} R^{−g}μ(B(0,R)) = ∞ for every g < s−1.

As s−1 > s/2 for s > 2, this is the bound of Question 10.4 for a sequence of radii when s = 3, 4, 5 (all d ≥ s+2), when s ∈ {d−3, d−2}, s ≥ 3, and for non-integer 3 < s ≤ 5, d ≥ 12. On the sheet these s are open.

*Notation.* K(x) = x|x|^{−s−1}, σ = (d+1−s)/2 > 1, τ = (s−1)/2 > 0 (so σ+τ = d/2), X_p(x) = |x−p|^{1−s}(x−p), and for a nice measure ν ≥ 0 with compact support Q_p(ν) = ∬(X_p(x)−X_p(y))·K(x−y)dν(x)dν(y). The integral converges absolutely, because |X_p(x)−X_p(y)| ≤ C|x−y|(|x−p|^{1−s}+|y−p|^{1−s}) and ∫_{|x−y|<r}|x−y|^{1−s}dν(y) ≤ Cr.

*Step 1 (monotonicity).* Q_p(ν) ≥ c∫_0^∞(r^{1−s}ν(B(p,r)))²dr/r, so Q_p(ν) ≥ c(t^{1−s}ν(B(p,t)))² for every t > 0.
Let p = 0. First let ν have a density in C_c^∞(ℝ^d∖0); U = |x|^{1−s}*ν and V = x·∇U. Then (−Δ)^σU = κν with κ > 0, and ∇|x|^{1−s} = −(s−1)K, so Q_0(ν) = −(2/((s−1)κ))∫|x|^{1−s}V(−Δ)^σU dx. The classical formula (−Δ)^σ(|x|^{iξ}Y_l) = A_l(ξ)|x|^{iξ−2σ}Y_l with A_l(ξ) = 4^σΓ((l−iξ)/2+σ)Γ((l+d+iξ)/2)/[Γ((l−iξ)/2)Γ((l+d+iξ)/2−σ)] and Plancherel's theorem in t = log|x| give
Q_0(ν) = (1/(π(s−1)κ))Σ_{l,m}∫_ℝ(−Im A_l(ξ)/ξ)|V̂_{lm}(ξ)|²dξ, V̂_{lm}(ξ) = ∫V_{lm}(e^t)e^{−iξt}dt.
Let ξ = 2η > 0, a = l/2, θ(a) = arg Γ(a+iη) (θ = 0 for η = 0). Then −arg A_l(ξ) = P_l = θ(a+σ)−θ(a)−θ(a+σ+τ)+θ(a+τ). As θ'(a) = Σ_{k≥0}η/((a+k)²+η²), θ is increasing and strictly concave for a ≥ 0; so P_l > 0. If σ ≤ 2 (that is s ≥ d−3), then θ(a+σ)−θ(a) ≤ θ(a+2)−θ(a) = arg(a+iη)+arg(a+1+iη) < π, and the other two terms are negative together; so P_l < π. P_l is symmetric in σ, τ, so the same holds if τ ≤ 2 (s ≤ 5). Hence −Im A_l(ξ)/ξ = |A_l|sin P_l/ξ > 0. For l = 0 this function has a positive limit at ξ = 0 and grows like ξ^{2σ−2} at ∞, so it is ≥ c > 0. Therefore Q_0(ν) ≥ c∫_0^∞|V_0(r)|²dr/r, where V_0 is the spherical mean of V. By the divergence theorem −V_0(r) = c'r^{2−d}∫(∫_{B_r}(−Δ)|x−y|^{1−s}dx)dν(y) with (−Δ)|x|^{1−s} = (s−1)(d−1−s)|x|^{−s−1} > 0; the points y ∈ B_r give −V_0(r) ≥ cr^{1−s}ν(B_r). For general ν remove B(0,δ), average over dilations and rotations near the identity, and pass to the limit; Q_0 is continuous, since pairs with |x−y| < δ' contribute O(δ') away from 0.

*Step 2 (the identity for μ).* Suppose M(r) ≤ C_1r^g for r ≥ 1, with g < s−1. Then ∫(1+|x|)^{−s}dμ < ∞. Nice measures are uniformly diffuse at infinity. So Lemma 10.1 of Jaye–Nazarov II (text seen) gives ∬(φ(x)−φ(y))·K(x−y)dμdμ = 0 for all φ ∈ Lip_0(ℝ^d;ℝ^d), without a condition on ∫φdμ. By dominated convergence (cut X_p off near p) it holds for φ = χ²X_p, where χ = 1 on B(p,ρ), χ = 0 off B(p,2ρ), |∇χ| ≤ 2/ρ. Subtract it from Q_p(χμ) = ∬χ(x)χ(y)(X_p(x)−X_p(y))·K dμdμ:
Q_p(χμ) = 2∬(χ(y)−χ(x))χ(x)X_p(x)·K(x−y)dμ(x)dμ(y).

*Step 3 (upper bound).* Let A(ρ) = sup{t^{1−s}μ(B(x,t)): |x| ≤ ρ, 0 < t ≤ ρ}. This is non-decreasing, and A(ρ) ≤ Λρ. Let |p| ≤ ρ, ρ ≥ 1. The integrand is at most 2|χ(x)−χ(y)|·|x−p|^{2−s}|x−y|^{−s}.
(a) ρ/2 ≤ |x−p| ≤ 2ρ, |y−p| ≤ 4ρ: at most Cρ^{1−s}∬|x−y|^{1−s} ≤ Cρ^{1−s}M(5ρ)·sup_xΣ_{j≥0}min{A(6ρ), 6Λρ2^{−j}} ≤ Cρ^{1−s}M(5ρ)A(6ρ)(1+log⁺(Λρ/A(6ρ))).
(b) |x−p| < ρ/2, ρ ≤ |y−p| ≤ 4ρ: at most Cρ^{−s}M(5ρ)∫_{B(p,ρ/2)}|x−p|^{2−s}dμ ≤ Cρ^{1−s}M(5ρ)A(ρ), since the shell of radius 2^{−j}ρ contributes C2^{−j}ρA(ρ).
(c) |x−p| ≤ 2ρ, |y−p| > 4ρ: at most CρA(6ρ)∫_{|y|>3ρ}|y|^{−s}dμ ≤ Cρ^{g+1−s}A(6ρ).
Together Q_p(χμ) ≤ C_2ρ^{g+1−s}(1+log⁺(Λρ/A(6ρ)))A(6ρ).

*Step 4.* By Step 1 for all |p| ≤ ρ, t ≤ ρ: A(ρ)² ≤ ε(ρ)A(6ρ) with ε(ρ) = C_3ρ^{g+1−s}log(2+ρ) → 0 (C_3 depends on μ through a_0 = A(ρ_0) > 0). For ρ ≥ ρ_1 we get A(6ρ) ≥ (a_0/ε(ρ))A(ρ) ≥ 36A(ρ), so A(6^jρ_1) ≥ 36^ja_0, against A(6^jρ_1) ≤ Λ6^jρ_1. Contradiction. ∎

*Numerical checks (light).* Q_0 computed directly for radial densities agrees with the multiplier formula to 10^{−5} for (d,s) = (5,2), (7,4), (8,3.5), (10,5.5), (25,13.5); so does the multiplier for l = 1. For d ≤ 19 and other test fields see the addendum.

**What stays open** (see the addendum below for the last item)**.** s = 2 (the exponent s−1 = 1 is exactly s/2); all large R (item (i)): the far field of the charges outside B(0,R) enters, and by this method I see only exponents below (s−1)/2; item (iii); 5 < s < d−3 for large d. For non-integer s the exponent s−1 is larger than the exponent 2⌈s⌉/3 of the sheet if 11/3 < s < 4 or s > 13/3, and smaller otherwise.

**(T2), searches** (equilibrium of infinitely many charges, Riesz gas, jellium ground state, force-free configuration, one-component plasma, vortex lattice, "infinite equilibrium of charges" also in Russian and German; zbMATH, arXiv, MathOverflow, web): no growth theorem. Lewin's survey (arXiv:2202.09240) treats positive density only. Clunie–Eremenko–Rossi (1993), Eremenko–Langley–Rossi (1994) and A. Eremenko's paper on positive logarithmic potentials without critical points (with a theorem of F. Nazarov) study zeros of the field of fixed charges, not equilibrium of the charges themselves.

**Verdict.** Candidate HIT for a part of item (ii). It needs an independent check of Steps 1–4.

### Addendum (29 December, 09:45 PT): Theorem A for all s if d ≤ 19, and an extension to all d if s < 8 or s ≥ d−7

*(Mine, not checked by anybody else. η > 0, θ(b) = arg Γ(b+iη), T(x) = arg(x+iη) = arctan(η/x), T(0) = π/2. Two facts: θ is increasing and strictly concave; T is decreasing and convex on [0,∞), since T″ = 2ηx/(x²+η²)². Hence T(x)−T(x+c) is non-increasing in x ≥ 0 for c > 0. Write P(a;σ,τ) = θ(a+σ)+θ(a+τ)−θ(a)−θ(a+σ+τ). By concavity P > 0, P increases in σ and in τ, and for fixed σ+τ it is largest at σ = τ. If m is an integer, P(a;m,τ) = P(a;τ,m) = Σ_{k=0}^{m−1}[T(a+k)−T(a+k+τ)], which is non-increasing in a.)*

**Lemma 1.** If 1 < s < d−1 and d ≤ 19, then 0 < P_l < π for all l ≥ 0 and η > 0. *So Theorem A holds for all s ∈ (1,d−1) if d ≤ 19.*
*Proof.* P_l = P(l/2;σ,τ) ≤ P(l/2;d/4,d/4) ≤ P(l/2;19/4,5) ≤ P(0;19/4,5) = π/2 + G(η), G(η) = Σ_{k=1}^4arctan(η/k) − Σ_{k=0}^4arctan(η/(k+19/4)). G is the argument of N(η) = Π_{k=1}^4(k+iη)·Π_{k=0}^4(k+19/4−iη), continuous with G(0) = 0. With t = η²
1024·Re N = 24320t⁴ + 410400t³ − 2175405t² − 24507625t + 307245960 = 24320(t²−49)² + 410400t(t−7)² + [5953555t² − 44617225t + 248853640],
and the bracket is positive, because 44617225² < 2·10¹⁵ < 5.9·10¹⁵ < 4·5953555·248853640. So Re N > 0 for all η, |G| < π/2 and P_l < π. ∎ (Exact arithmetic checked by computer; numerically max(π/2+G) = 3.0758.) For d = 20, s = 11 the lemma is false: P_0 > π at η² = 8, where the same polynomial with 5 in place of 19/4 is 25t⁴+350t³−4655t²−45300t+362880 = −15840.

**Theorem A′ (other test fields).** Let 0 < κ ≤ s−1 and γ = (s−1−κ)/2. Suppose that
(*) P(l/2+γ/2; σ, κ/2) < π/2 + T(γ/2) for all l ≥ 0, η > 0.
If μ ≠ 0 is nice and reflectionless, then limsup R^{−g}μ(B(0,R)) = ∞ for every g < κ.
*Proof.* As for Theorem A, with the field X_p(x) = |x−p|^{−κ}(x−p); γ = 0 is Theorem A. *Step 1.* Put U_{lm}(r) = r^{−γ}W_{lm}(log r). The same computation gives Q_0(ν) = C Σ_{l,m}∫Re[(γ+iξ)A_l(−γ+iξ)]|Ŵ_{lm}(ξ)|²dξ, C > 0, and with ξ = 2η the argument of (γ+iξ)A_l(−γ+iξ) is T(γ/2) − P(l/2+γ/2;σ,κ/2) ∈ (−π/2,π/2). [A_l(−γ+iξ) = 4^σΓ(a+σ−iη)Γ(a+σ+κ/2+iη)/(Γ(a−iη)Γ(a+κ/2+iη)), a = (l+γ)/2.] For l = 0, Re[…]/(γ²+ξ²) is positive, has a positive limit at ξ = 0 and grows like |ξ|^{2σ−2}; so Q_0(ν) ≥ c∫|r^γV_0(r)|²dr/r ≥ c′(t^{1−s+γ}ν(B(0,t)))² for all t. *Steps 2, 3.* Let A(ρ) = sup{t^{1−s+γ}μ(B(x,t)): |x| ≤ ρ, 0 < t ≤ ρ} ≤ Λρ^{1+γ}. For γ > 0, ∫_{|x−y|≤6ρ}|x−y|^{1−s}dμ(y) ≤ CΣ_jmin{A(6ρ)(2^{−j}ρ)^{−γ}, Λ2^{−j}ρ} ≤ C_ΛA(6ρ)^{1/(1+γ)}, and the parts (a), (b), (c) are at most Cρ^{−κ}M(5ρ)A(6ρ)^{1/(1+γ)}, Cρ^{−κ−γ}M(5ρ)A(ρ) and Cρ^{1+γ}A(6ρ)ρ^{g−s}; as A(6ρ) ≤ C_Λρ^γA(6ρ)^{1/(1+γ)}, all are ≤ C_Λρ^{g−κ}A(6ρ)^{1/(1+γ)}. *Step 4.* A(ρ)² ≤ Cρ^{g−κ}A(6ρ)^{1/(1+γ)} with g < κ and A ≥ a_0 > 0 gives A(6ρ) ≥ 6^{2+γ}A(ρ) for large ρ, against A(ρ) ≤ Λρ^{1+γ}. ∎

**Lemma 2.** (*) holds (i) for κ = 4 if s ≥ 5; (ii) for κ = (s+1)/2 if s ≥ 3 and s ≥ d−7.
*Proof.* (i) P(a;σ,2) = T(a)+T(a+1)−T(a+σ)−T(a+σ+1) < T(γ/2)+π/2 for a ≥ γ/2. (ii) Here σ ≤ 4, γ/2 = (s−3)/8 =: b and κ/2 = 2b+1. So P(a;σ,κ/2) ≤ P(b;4,2b+1) = T(b) + Σ_{k=1}^3[T(b+k)−T(3b+k)] − T(3b+4), and T(x)−T(y) = arctan(η(y−x)/(η²+xy)) ≤ arctan((y−x)/(2√(xy))) = arctan(b/√((b+k)(3b+k))) < arctan(1/√3) = π/6. ∎

**Result.** Question 10.4 has a positive answer along a sequence of radii (exponent above s/2) in each of these cases: **2 < s < 8 (every d); s ≥ d−7, s > 2; d ≤ 19, s > 2.** (Exponents: every g < min(s−1,4); every g < (s+1)/2; every g < s−1.) So item (ii) remains open only for s = 2 and for 8 ≤ s < d−7, d ≥ 20. *Numerically* (*) holds with some κ > s/2 for all s ∈ [8,d−7] if d ≤ 37 (grid 0.25 in s and κ). To certify this one needs, for each d, finitely many polynomial inequalities of the type of Lemma 1, because P is monotone in σ and κ. For s ≥ 8 fixed and d → ∞ condition (*) fails for every κ > s/2, since κ/2 > 4/2 and P tends to θ(a+κ/2)−θ(a); so large d needs another idea.

---

---

# Part C

### 1.16. N060 (reflectionless measures, d−1 < s < d): no new non-product examples with a continuous field of moderate growth

**Open item of the sheet.** The structure of the reflectionless measures that are not product measures (known example: concentric spheres, item (11)); is every one with full support a multiple of m_d?

**Known theorem of another field (potential theory of stable processes; text read).** K. Bogdan, T. Kulczycki, M. Kwaśnicki, *Estimates and structure of α-harmonic functions*, Probab. Theory Related Fields 140 (2008), 345–381 (arXiv:math/0607561), **Lemma 8**: let 0 < α < 2, B the unit ball of ℝ^d. For every η > 0 there is r > 0 such that for all open D ⊂ B and all nonzero measures λ_1, λ_2 ≥ 0 on B^c with finite Poisson integrals, the ratio P_D[λ_1]/P_D[λ_2] has relative oscillation (sup/inf) at most 1+η on D∩B_r. No regularity or connectedness of D is needed. (For the Laplacian this is false.)

**Theorem.** *Let d ≥ 2, d−1 < s < d, α = d+1−s ∈ (1,2), and let μ ≠ 0 have restricted growth, ∫(1+|x|)^{−s−1}dμ < ∞. Suppose that its renormalized field F is continuous on ℝ^d and F = 0 on supp μ. If F is bounded, then μ = c·m_d. More generally, if (G) sup_RE_{x_0}|F(X_{τ(R)})| < ∞ for one x_0 ∉ supp μ (X the isotropic α-stable process, τ(R) its first exit time from B(0,R)∖supp μ), then, up to a rigid motion, μ = c·m_d or μ = c·(x_d)_+^{(s−d+1)/2}dx.*
*The class:* every reflectionless μ = ρdx with ρ ∈ L^p_loc, p > d/(d−s), has a continuous field (after a normalization of the constant). The half-space measure satisfies (G); concentric spheres and families of hyperplanes have discontinuous fields.

*Proof.* Let D = ℝ^d∖supp μ, D_R = D∩B(0,R); if D = ∅, then F = 0. Let e be a unit vector, w = F·e.
(1) K(x) = x|x|^{−s−1} = ∇|x|^{1−s}/(1−s), and |x|^{1−s} = |x|^{α−d} is a multiple of the Riesz kernel of order α. So (−Δ)^{α/2}(K_e*μ_R) = c_1∂_eμ_R for μ_R = 1_{B(0,R)}μ. By restricted growth and α > 1, K_e*μ_R + const → w in L¹((1+|x|)^{−d−α}dx). Hence (−Δ)^{α/2}w = c_1∂_eμ in the sense of distributions, and the continuous function w is α-harmonic in D: w(x) = E_xw(X_{τ_U}) for open U with compact closure in D (Bogdan–Byczkowski 1999).
(2) Let U_n ↑ D_R. By quasi-left-continuity, the continuity of w, w = 0 on supp μ and domination of the far jumps by the Poisson kernel of B(0,R): w(x) = E_xw(X_{τ(D_R)}), x ∈ D_R.
(3) w_R^±(x) = E_xw^±(X_{τ(D_R)}) ≥ w^±(x); so w_R^± increase with R, and w = w_R^+−w_R^−. By (G) and Harnack's inequality the limits W^± are finite in D; W^± = 0 on supp μ, W^±(x) = E_xW^±(X_{τ(D_R)}) for all R, w = W^+−W^−.
(4) By (3) W^± = P_{D_R}[1_{|y|≥R}W^±dy]. Lemma 8, scaled to B(0,R), R → ∞: the ratio of any two of the nonzero functions W^±_e (all unit vectors e) is constant on D. So F = M·λ with a function M ≥ 0 and a vector λ ∈ ℝ^d.
(5) If F = 0, then ∂_eμ = 0 for all e and μ = c·m_d. Otherwise ∂_eμ = 0 for all e ⊥ λ, so μ is a product measure m_{d−1}⊗ν; ν has no atoms because F is continuous, and by items (17) and (19) of the sheet ν = c·m_1 or ν = c·(±(t−p))_+^{(s−d+1)/2}dt. The field of the second one is unbounded. ∎

**Corollary (cones, without (G)).** *If μ is homogeneous and reflectionless with a continuous field, then μ = c·m_d or, after a rotation, c·(x_d)_+^{(s−d+1)/2}dx.* *Proof.* If μ(rE) = r^gμ(E), then g < s+1, and F is homogeneous of degree a = g−s < 1 (a > 0 unless F = 0). The extension of w = F·e to the half-space ℝ^{d+1}_+ (Caffarelli–Silvestre) has on the half sphere the eigenvalue a(a+d−α) < 1+d−α for the weighted Laplacian with Dirichlet condition on supp μ and Neumann condition elsewhere on the equator. 1+d−α is the second eigenvalue of the Neumann problem, and Dirichlet conditions only increase the second eigenvalue; so w belongs to the first, simple eigenvalue for every e. Hence F = M·λ, and step (5) applies. ∎

**What it settles.** Every reflectionless measure that is not a product measure has a discontinuous field or violates (G); no cone gives a new example with a continuous field. **Still open:** measures with parts on hypersurfaces, fields that violate (G), full support without continuity. **Confidence:** high (Lemma 8 read in the text; the proof checked line by line by a second searcher; steps (1)–(3) deserve the attention of the audit).

## Long version of Part C

### Second pass (29 December, 11:00 PT): a hit of type (b) for the non-product measures

**Known theorem from another field (potential theory of stable processes).** K. Bogdan, T. Kulczycki, M. Kwaśnicki, *Estimates and structure of α-harmonic functions*, Probab. Theory Related Fields 140 (2008), 345–381, DOI 10.1007/s00440-007-0067-0, arXiv:math/0607561, **Lemma 8** (text seen): let 0 < α < 2 and let B be the unit ball of ℝ^d. For every η > 0 there is r > 0 such that for *all* open sets D ⊂ B and all nonzero measures λ_1, λ_2 ≥ 0 on B^c with finite Poisson integrals, sup_{D∩B_r}(P_D[λ_1]/P_D[λ_2]) ≤ (1+η)·inf_{D∩B_r}(P_D[λ_1]/P_D[λ_2]). (Here P_D[λ] is the nonnegative function that is α-harmonic in D with the exterior values λ and the value 0 on B∖D. No regularity or connectedness of D is needed. The analogue for the Laplacian, α = 2, is false.)

**Theorem B (mine, not checked by anybody else).** Let d ≥ 2, d−1 < s < d, α = d+1−s ∈ (1,2), and let μ ≠ 0 have restricted growth, ∫(1+|x|)^{−s−1}dμ < ∞. Suppose that the renormalized field F of μ (F(x)−F(x′) = ∫[K(x−y)−K(x′−y)]dμ(y) for almost all x, x′) is continuous on ℝ^d and that F = 0 on supp μ. If F is bounded, then μ = c·m_d. More generally, if
(G) sup_R E_{x_0}|F(X_{τ(R)})| < ∞ for one x_0 ∉ supp μ (X the isotropic α-stable process, τ(R) its first exit time from B(0,R)∖supp μ),
then up to a rigid motion μ = c·m_d or μ = c·(x_d)_+^{(s−d+1)/2}dx.
- *The class.* Every reflectionless μ = ρdx with ρ ∈ L^p_loc for some p > d/(d−s) has such a continuous field, if the constant is normalized: ∫fF dμ = 0 for all f with ∫f dμ = 0 says that F is constant on supp μ. The half-space measure satisfies (G), with F = c·(x_d)_−^{α/2}e_d. The concentric spheres of item (11) and all parallel hyperplanes have discontinuous fields. So **every reflectionless measure that is not a product measure has a discontinuous field, or its field violates the growth condition (G).**

*Proof.* Let D = ℝ^d∖supp μ and D_R = D∩B(0,R). If D = ∅, then F = 0. Let e be a unit vector and w = F·e.
(1) *w is α-harmonic in D.* K = ∇|x|^{1−s}/(1−s), and |x|^{1−s} = |x|^{α−d} is a multiple of the Riesz kernel of order α (α < d because s > 1). For μ_R = 1_{B(0,R)}μ, (−Δ)^{α/2}(K_e*μ_R) = c_1∂_eμ_R; constants are killed; and K_e*μ_R+const → w in L¹((1+|x|)^{−d−α}dx), since the tail is at most C|x|∫_{|y|>R}|y|^{−s−1}dμ for |x| < R/2, is o(|x|) in the mean over the shells |x| ~ 2^kR, and α > 1. So (−Δ)^{α/2}w = c_1∂_eμ in the sense of distributions. Hence the continuous function w has the mean value property w(x) = E_xw(X_{τ_U}) for all open U with compact closure in D (K. Bogdan, T. Byczkowski, Studia Math. 133 (1999), 53–92; (62) in the paper above).
(2) *Up to the boundary.* Let U_n ↑ D_R. By quasi-left-continuity X_{τ(U_n)} → X_{τ(D_R)}, w is continuous and 0 on D^c, and the jumps far away are dominated by the Poisson kernel of B(0,R). So w(x) = E_xw(X_{τ(D_R)}) for x ∈ D_R.
(3) *Positive and negative parts.* Put w_R^±(x) = E_xw^±(X_{τ(D_R)}); so w = w_R^+−w_R^−. Since w_R^± ≥ w^±, these functions increase with R. By (G) their limits W^± are finite at x_0, hence finite in D and bounded on bounded sets (Theorem 4 of the paper). By monotone convergence W^±(x) = E_xW^±(X_{τ(D_R)}) for all R, that is, W^± = P_{D_R}[W^±1_{|y|≥R}dy], and W^± = 0 on D^c; and w = W^+−W^−.
(4) *Lemma 8, scaled to B(0,R), R → ∞.* If two of the functions W^±_e (e a unit vector) are not zero, their ratio has relative oscillation at most 1+η on D∩B(0,rR), for every R. So the ratio is constant on D. Hence there are a function M ≥ 0 and a vector λ ∈ ℝ^d with F = M·λ.
(5) *Conclusion.* If F = 0, then c_1∂_eμ = 0 for all e, so μ = c·m_d. Otherwise ∂_eμ = 0 for all e ⊥ λ, so μ is invariant under all translations orthogonal to λ, that is, a product measure m_{d−1}⊗ν. The measure ν has no atoms, because F is continuous. By items (17) and (19) of the sheet ν = c·m_1 or ν = c·(±(t−p))_+^{β/2}dt. The field of the second one is unbounded. ∎

**Second, independent proof for bounded fields; continuity is not needed (sketch, unchecked; it is the extremal argument of Jaye–Nazarov II, Section 9.1, for measures with a constant background).** Let μ be reflectionless with restricted growth, d−1 < s < d, and |F| ≤ S := ess sup|F| < ∞. Then μ = c·m_d (or 0). Let F = ∇U (up to a constant factor); U is Lipschitz, and since ∂_e[(−Δ)^{α/2}U−c′μ] = 0 for all e, (−Δ)^{α/2}U = c′μ−λ_0 with a constant λ_0.
- *(a) Local growth.* Testing with a cut-off of B(x,2r) gives μ(B(x,r)) ≤ C(Sr^s+λ_0r^d), because α > 1 and d+1−α = s. If λ_0 = 0, then μ(B(x,r)) ≤ CSr^s for all balls, and μ = 0 by Jaye–Nazarov II, Proposition 3.3.
- *(b) F is uniformly continuous and vanishes on supp μ.* Otherwise there are points z_k ∈ supp μ and scales ρ_k → 0 at which a blow-up of μ is a non-zero measure with μ(B) ≤ Cr^s that is reflectionless (Jaye–Nazarov I, Lemma 8.4), against the same proposition; if all densities r^{−s}μ(B(z,r)) near z_k tend to 0, then the mean of F over μ near z_k is nearly the constant far field, which is not 0.
- *(c) Maximum principle.* Let S > 0, |F(x_k)| → S, F(x_k) → Se. By (b) dist(x_k, supp μ) ≥ r > 0. The translates U(x_k+·)−U(x_k) converge locally uniformly to a Lipschitz function U_∞ with (−Δ)^{α/2}U_∞ = c′μ_∞−λ_0, μ_∞(B(0,r)) = 0, and w = ∇U_∞·e has its maximum S at 0. So 0 = (−Δ)^{α/2}w(0) = c∫(S−w(y))|y|^{−d−α}dy, hence ∇U_∞ = Se, U_∞ is affine and c′μ_∞ = λ_0m_d. As μ_∞(B(0,r)) = 0, λ_0 = 0, and (a) gives μ = 0. So if μ ≠ 0, then S = 0 and μ = (λ_0/c′)m_d. ∎
So for bounded fields the classification is complete: **the only reflectionless measures with a bounded Riesz field are the multiples of m_d.** (For the hyperplane, the lattices of hyperplanes and the spheres the field is unbounded near the support; for the half-space it is unbounded at infinity.)

**Corollary (cones, without condition (G)).** If μ is homogeneous (μ(rE) = r^gμ(E) for all r > 0) and reflectionless with a continuous field, then μ = c·m_d or, after a rotation, c·(x_d)_+^{(s−d+1)/2}dx. *Proof.* Restricted growth gives g < s+1. So F is homogeneous of degree a = g−s < 1, and a > 0 unless F = 0 (F is continuous at 0 ∈ supp μ). The extension of w = F·e to ℝ^{d+1}_+ (Caffarelli–Silvestre) is homogeneous of degree a. Its trace on the half sphere is an eigenfunction of the weighted Laplacian with Dirichlet condition on supp μ and Neumann condition on the rest of the equator, with eigenvalue a(a+d−α) < 1+d−α. The number 1+d−α is the second eigenvalue without Dirichlet condition (eigenfunctions x_1,…,x_d), and by the min–max principle the second eigenvalue only grows with the Dirichlet set. So w belongs to the first eigenvalue, which is simple, for every e. Hence F = M·λ, and step (5) applies. ∎

**What it settles.** The last open item of the sheet ("the structure of non-product reflectionless measures beyond the concentric spheres") for continuous fields with (G), and for cones with continuous fields: there are none. **Still open:** continuous fields that violate (G); measures with parts on hypersurfaces (discontinuous fields); full support without continuity of the field. *What must be checked:* steps (1)–(3).

**Verdict.** HIT (b) for a part of the open item (Theorem B and its corollary); the rest open.

---

---

# Part D

### 1.4. N054 (measures with C(ν) = 0 ν-a.e.): the open point on solutions with atoms

**Open item of the sheet.** "A characterization of the solutions with atoms, positive or complex … it says nothing about purely atomic measures."

**(i) Known in fluid dynamics (stationary point vortices).** For real ν the conjugate of 𝒞ν/(2πi) is the velocity field of the vorticity ν, so C(ν) = 0 ν-a.e. says that every point vortex and every point of every vortex sheet is at rest.
- K. A. O'Neil, *Stationary configurations of point vortices*, Trans. Amer. Math. Soc. 302 (1987), 383–425. **Theorem 5.1.1**, verbatim: "For n ≥ 3, there exists a subvariety X^{n−1} ⊂ K_L of codimension 1 such that for every choice of circulations κ ∈ K_L − X^{n−1}, there exist exactly (n−2)! equilibrium configurations, which are nondegenerate and have distinct zeros of the flow." Here K_L = {κ ∈ ℂⁿ: κ_1 = 1, Σ_{i<j}κ_iκ_j = 0}, and a configuration is a class of (z_1,…,z_n), z_i ≠ z_j, modulo z ↦ b(z+a). **Lemma 1.2.1**: "Every equilibrium has circulations satisfying L = 0" (L = Σ_{i<j}κ_iκ_j). (Read in a machine-read full text; the introduction states the theorem "for almost every κ satisfying L = 0". A second source: P.-L. Cheung, T. W. Ng, arXiv:1409.2284, Section 1.) So for generic masses with Σ_{i<j}m_im_j = 0 there are exactly (n−2)! solutions ν = Σm_jδ_{z_j} up to similarity, and for Σ_{i<j}m_im_j ≠ 0 there are none.
- Masses ±1: the solutions are exactly the roots of two consecutive Adler–Moser polynomials; masses −1 and 2: the polynomials of Loutsenko (Burchnall–Chaundy 1930; Bartman 1984; Loutsenko, J. Phys. A 37 (2004), 1309–1321; read in I. Loutsenko, O. Yermolayeva, arXiv:2403.07537, Sections 2, 3, and P. A. Clarkson, arXiv:0901.0139, Theorem 3.1).
- Atoms together with densities on curves: K. A. O'Neil, Physica D 238 (2009), 379–383; Phys. Fluids 30 (2018), 107101; Regul. Chaotic Dyn. 23 (2018), 519–529 (abstracts only: explicit equilibria by one rational function). The sheet has no reference to this literature; its "elementary solutions" with atoms are of this kind.

**(ii) A formula for all solutions with integrable maximal function** (the proof of Melnikov–Poltoratski–Volberg, arXiv:0704.0621, Theorem 2.2, with atoms allowed).
*Proposition.* Let ν be a finite complex measure with the atoms m_j at z_j, C(ν) = 0 |ν|-a.e. (atoms included) and C_*ν ∈ L¹(|ν|). Then (𝒞ν(z))² = Σ_jm_j²(z−z_j)^{−2} for almost every z. If ν has compact support, then ν(ℂ)² = Σ_jm_j². A positive solution with compact support and C_*ν ∈ L¹(ν) is 0 or a single atom.
*Proof.* For almost every z the functions |z−w|^{−1} and C_*ν(w)|z−w|^{−1} are |ν|-integrable. For w ≠ ξ, (z−w)^{−1}(z−ξ)^{−1} = (w−ξ)^{−1}[(z−w)^{−1}−(z−ξ)^{−1}]. Integrate over {|w−ξ| > ε} with respect to ν×ν: the right side is 2∫C_ε(ν)(w)(z−w)^{−1}dν(w) and tends to 0 by dominated convergence. The left side tends to (𝒞ν(z))² − Σ_jm_j²(z−z_j)^{−2}, because only the diagonal over the atoms is missing. Compare the coefficients of z^{−2} at infinity. If ν ≥ 0, then ν(ℂ)² = Σm_j² ≤ ν(ℂ)max_jm_j ≤ ν(ℂ)², so ν is one atom (or 0). ∎

**What it settles.** In the class C_*ν ∈ L¹(|ν|) the solutions with atoms are described by their atomic part: 𝒞ν is a square root of Σm_j²(z−z_j)^{−2}. For finite, purely atomic real ν the literature has the necessary relation, the generic count and the complete list for the mass ratios −1 and −2. **Still open:** solutions with atoms for which C_*ν is not integrable (for example positive ones, which need inverse square root singularities at the ends of the sheets), and infinitely many atoms without integrability. **Confidence:** high (theorem of O'Neil read; the proposition checked by two searchers).
