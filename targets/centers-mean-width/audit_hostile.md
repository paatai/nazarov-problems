# Hostile audit (with literature check) — target centers-mean-width (N121 = P139-Q3), constructor_A.md

**Status: DONE (2026-12-07, 17:50 UTC).** Audited version: `constructor_A.md` of 2026-12-07 17:09 (33408 bytes, unchanged
during the audit). Auditor's code: `code_audit/` (single-threaded, < 100 kB); scratch outside the repository. This file is
meant to be appended to `AUDIT.md` by the coordinator.

## 0. Verdicts

| item | verdict | fixes / remarks |
|---|---|---|
| A1 | VALID | classical |
| A2 | VALID | lower bound unconditional; upper bound and "not attained" correctly tagged conditional on MRTY Thm 1.1 for d ≥ 3 (unconditional for d = 2 by NRY, refereed) |
| A3 | VALID | two-sided bound unconditional; the limit is correctly conditional (MRTY, and MTY's D_d → D_∞) |
| A4 | VALID WITH FIXES | F1 below: "(in particular surface area^{1/(d−1)} …)" is false for d = 2 |
| A5 | VALID | all five limits re-derived by hand |
| B1 | VALID | confirmed numerically to 7e-14 with closed-form arc integrals |
| B2 | VALID | |
| B3 | VALID | cosmetic F3 in a [numerical] line |
| B4 | VALID | (the bound holds for every direction, not only the axis) |
| B5 | VALID | |
| B6 | VALID | key argument and strictness checked; numerics never violate the refined bounds |
| B7 | VALID WITH FIXES | F2 below: only "≤" is proved for the supremum; "B_3 < 0.85017" is not proved |
| B8 | VALID (as a reduction) | MLB correctly tagged open; auditor's flat-limit search supports MLB (§3.8) |

**No fatal error found.** The fixes are minor and fully specified in §5.

## 1. MRTY: identification, exact claim, status
- MRTY = S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, *The sharp bound on the distance between the centers of mass
  of a convex body and its boundary*, arXiv:2611.11635. Only v1 exists (submitted 8 Nov 2026, math.MG, no journal
  reference; abstract page checked 2026-12-07). **Unrefereed.**
- Thm 1.1 (read in the source): for every convex body K ⊂ ℝ^n, n ≥ 2, and every u ∈ S^{n−1},
  |⟨c(∂K) − c(K), u⟩| ≤ D_n w_K(u); consequently |c(∂K) − c(K)| ≤ D_n diam K; D_n is optimal in both. Here
  D_n = max over affine ℓ ≥ 0, ℓ ≢ 0 on [0,1], of I_2/I_1 − I_1/I_0, I_j = ∫_0^1 t^j ℓ^{n−2} (the constant of MTY =
  Myroshnychenko–Tatarko–Yaskin, Math. Ann. 390 (2024)). This matches NOTE.md §3 and constructor_A.md §1.3.
- The proof (MRTY §5) applies the localization lemma of Kannan–Lovász–Simonovits, cited as "[KLS, Corollary 2.4]", in ℝ^{n−1}
  with one strict constraint ∫φ > 0 and one **equality** constraint ∫ψ = 0. I did not audit MRTY. Whether the cited corollary
  covers exactly this case is a point a referee of MRTY should check; constructor A says the same (§1.3). Only the claims tagged
  conditional depend on it.
- Which claims use MRTY. A2(ii), A3 (limit only), A4(a),(b) (upper bounds) use only the diameter form; B7 uses the width form.
  The MRTY sharpness family (their §3; re-derived in constructor_A.md §1.2) is elementary and independent of the localization
  step, so A2(i), A4(a),(b) lower bounds are unconditional. I re-derived §1.2: K_ε is convex (ℓ affine), the volume density is
  (2εℓ)^{n−2}ε²t, so c_x = I_2/I_1 exactly. The faces z = 0 and z = ε²t have e_1-centroid I_1/I_0, the faces |y_i| = εℓ have total
  area O(ε^{n−1}) against Θ(ε^{n−2}), and the face t = 1 has area O(ε^n). The tagging in constructor_A.md and NOTE.md is correct
  throughout.

## 2. Line-by-line findings

**A1.** Mean width is monotone under inclusion, and K contains a diameter segment; w̄([0,De]) = Dγ_d. The closed form of γ_d is
right (γ_2 = 2/π, γ_3 = 1/2). Equality only for segments, which is used correctly for "not attained" in A2.

**A2.** (i) For d = 2, NRY's triangles converge to a unit segment, and |w̄(K) − w̄(L)| ≤ 2d_H(K,L), so the ratio tends to π/12.
For d ≥ 3, K_ε ⊃ [0,e_1] and K_ε ⊂ [0,e_1] + C_ℓεB give w̄(K_ε) → γ_d. Correct. (ii) MRTY diameter form plus A1. For d ≥ 3,
"not attained" is part of the conditional statement (it needs the upper bound), and it is stated under the conditional tag.
Values M_2 = π/12, M_3 = 2 − (2/3)√6, M_4, M_10 recomputed (§3.7).

**A3.** Minkowski–Radon (w/(d+1) ≤ ⟨c,u⟩ ≤ dw/(d+1)) together with 0 ≤ ⟨c_∂,u⟩ ≤ w gives |⟨c − c_∂, u⟩| ≤ dw/(d+1). Take u
along c − c_∂ and use A1. D_d ≥ 1/6 (ℓ ≡ 1). γ_d√d → √(2/π). Correct. The limit M_d/√d → D_∞√(π/2) needs MRTY and D_d → D_∞,
and is tagged so.

**A4.** (a) diam ≤ 2R gives the upper bound; R is 1-Lipschitz in d_H, and R([0,e_1]) = 1/2. Correct. (b) w_p is monotone for
every p. For p ∈ (−1,0), |u_1|^p is integrable and dominates w_{K_ε}^p; for p = 0, log|u_1| is integrable. Correct.
(c) The thin cone C_ε gives c_x = d/(d+1), c_∂x → (d−1)/d, |c − c_∂| → 1/(d(d+1)). w_min and inradius are ≤ 2ε, V_k(C_ε) → 0 for
k ≥ 2, and for p ≤ −1 monotone convergence gives ∫(|u_1| + 2ε)^p → ∞. All correct, **but** the parenthetical "(in particular
surface area^{1/(d−1)} and volume^{1/d})" is false for d = 2. There the surface area is the perimeter = 2V_1, not a V_k with
k ≥ 2: C_ε is a thin triangle whose perimeter tends to 2, and NRY prove |c − c_∂| ≤ perimeter/12, sharp. P139.md lists this as
known. The list "V_k^{1/k}, 2 ≤ k ≤ d" itself is correct for every d. → Fix F1. The same slip is in NOTE.md §4 O2 and possibly
§5 ("area"). NOTE.md §3 already says "for d ≥ 3".

**A5.** Thin cone 1/6 is the d = 3 case of A4(c). For the double cone I recomputed the volume moments
((2β−1)/4 + (1−β)/3)/(1/3) = (2β+1)/4 and the lateral moments 2((2β−1)/3 + (1−β)/2) = (β+1)/3; difference |2β−1|/12, ratio
|2β−1|/6. The tetrahedron's section is [−ε(1−t), ε(1−t)] × [0, ε²t]: volume density t(1−t), surface density 1−t, so
c − c_∂ = 1/2 − 1/3. MRTY family 2D_3. All correct.

**B1.** Step 1: h is Lipschitz, so ∇h exists a.e. (Rademacher). It is 0-homogeneous, so it exists σ-a.e. on the sphere. Divergence theorem on B^d for Lipschitz h:
∫_B ∂_i h = ∫_S h u_i dH^{d−1}, and the left side is (1/d)∫_S ∂_i h dH^{d−1}. With s(K) = d∫h u dσ (Schneider's normalization
κ_d^{−1}∫h u dH^{d−1}; note |S^{d−1}| = dκ_d) this gives s = ∫∇h dσ. ∇h(v) is the unique support point (Schneider Cor. 1.7.3).
Step 2: dσ = sin^{d−2}ψ dψ dσ_{d−2}/W(π); for d = 2 this is dψ/(2π), with mass 1/2 on each of ±e_2. Step 3: h_K(v) = max_s
[s cos ψ + G_ω(s) sin ψ] because sin ψ > 0. Also φ' = sin ψ(cot ψ − cot θ_t) with cot θ_t = −G', and ψ < θ_t ⟺ φ'(t) > 0, by
monotonicity of cot. Concavity then localizes argmax φ on one side of t; both inclusions were checked. Step 4: the two-sided
sandwich of X(v) is valid for a.e. t. Since {ψ = θ_t} is a single point, both bounds integrate to W(θ_t)/W(π) = Φ_d(G'_ω(t)).
Fubini/Tonelli apply because the integrands are bounded and nonnegative. Measurability: G is Carathéodory (continuous in ω,
concave in t), so the difference quotients are jointly measurable. The non-differentiability set is null for every ω, hence
null in the product. No gap. B1' (Φ_2(a) + Φ_2(−b) = 1 + (arctan a − arctan b)/π) and B1'' (if a + b ≤ 0 then
Φ(a) + Φ(b) ≤ Φ(a) + Φ(−a) = 1, because Φ is increasing) are correct.

**B2.** Step 1: for t < x_0, f'_+(t) ≥ f'_+(t') > 0 for some t' ∈ (t, x_0), so arctan G' − arctan g' ∈ (0,π) a.e. on (0,x_0).
For t > x_0 it is ≤ 0. Hence s_x ≤ (1+x_0)/2, strictly if x_0 > 0. Step 2: subtracting f(x_0/2) is allowed because
∫_0^{x_0}(t − x_0/2) = 0; correct. Step 3: the arc of ∂K in {x ≥ x_0} joining the endpoints of E has length ≥ f(x_0); ∂K⁻ is
the closure of ∂K ∩ {x < x_0} together with E; correct, including x_0 = 1. (★): ρ − f' = [√(1+G'²) − G'] + [√(1+g'²) + g'] is
nondecreasing, since a ↦ √(1+a²) ∓ a is monotone and G' ↓, g' ↑. The Stieltjes integration by parts with Λ = t(1−t)/2 ≥ 0 is
valid, the boundary terms vanish (ε|G'(ε)| → 0 for a monotone integrable derivative), f(1) − f(0) = ∫f' since f is monotone
and continuous, and T ≥ ∫t f' ≥ 0. Step 4: strictness in both cases x_0 > 0 and x_0 = 0. Step 5: the trapezoid closed forms
were reproduced to 10 digits. No gap.

**B3.** g(ω) = a|ω_2| − τΣ|ω_j| ≥ a|ω_2| − τ√(d−2) → ∞ when a → ∞ and a/τ → ∞, so dominated convergence gives s_x → 1.
c_x → ∫t(1−t)^{d−2}/∫(1−t)^{d−2} = 1/d when a/L → 0. Facet areas: the slanted facets have total area
4L√(1+τ²)(2τ)^{d−3}(1 + O(a/L)) against the back facet's 4Lτ(2τ)^{d−3}, with ratio √(1+τ²)/τ → 1. The facets
x_2 = ±(L + ax_1) have relative size √(1+a²)/L → 0. So c_∂x → 1/(2(d−1)). All correct. Auditor's closed form for d = 3
(integrate Φ_3 over the circle using the antiderivative of r cos θ/√(1 + r²cos²θ), which is arcsin(r sin θ/√(1+r²))):
s_x(W(L,a,τ)) = 1/2 + (1/π)[arcsin(a/R) − arcsin(τ/R)], R = √(1+a²+τ²). It is independent of L and matches the polytope code
to 8–10 digits. Hence along τ = 1, a = k, L = k²: s_x − c_x = 2/3 − ((1+√2)/π + 1/18)/k + O(k^{−2}). → cosmetic F3 (§3.4).

**B4.** Correct: G_ω = r for all ω; Φ_d(r') ≤ 1/2 where r' ≤ 0; A = c r^{d−1} is nondecreasing on [0,x_0]; the sharpness family
r = R(1+δt) is linear, hence concave. Remark: since s and c lie on the axis and [0,1]e_1 ⊂ K, w_K(u) ≥ |u_1|. So the bound
|⟨s − c, u⟩| < w_K(u)/2 holds for every u, not only u = e_1.

**B5.** w_K(ω) ≥ ℓ_K(v)⟨v,ω⟩ and |x − y| = w_L(ω)/⟨v,ω⟩ ≥ w_K(ω)/⟨v,ω⟩ ≥ ℓ_K(v). Each fibre of a convex M in direction z is an
interval lengthened by |z| in M + [0,z], so vol(M + [0,z]) = vol M + |z| vol_{n−1}(M|z^⊥). Then vol(M|v^⊥) =
(1−λ)^{n−1}vol(K|v^⊥) and vol K ≤ ℓ_K(v) vol_{n−1}(K|v^⊥). All correct; the degenerate cases (vol K = 0, L lower-dimensional)
are fine. The equality case (cube, edge segment) is correct. For n = 1 the statement is |(1−λ)K + λL| ≥ |K|, as used for d = 2
in B6.

**B6 (key result).** (P1): for t > T ≥ τ(ω), any existing derivative of the concave function t ↦ w_t(ω) is ≤ 0. (P2): a concave
function is strictly increasing on [0, τ] (τ = smallest maximizer); I proved this separately. No measurability of τ(·) is
needed, since only the existence of ω with τ(ω) > r is used. Step 1: E = {∂_t w > 0} ⊂ S^{d−2} × [0,T], so |E| ≤ T. On E^c the
paired integrand is ≤ 1/2, and on E it is < 1, so s_x ≤ 1/2 + |E|/2 ≤ (1+T)/2. Strictness: if |E| > 0, ∫_E(1 − integrand) > 0;
if |E| = 0 and T > 0, s_x ≤ 1/2 < (1+T)/2. Correct. Step 2: λ = (t−s)/(r−s) gives (1−λ)s + λr = t. K_t ⊇ (1−λ)K_s + λK_r by
convexity. (P2) provides the dominating width for Lemma B5 with n = d−1. Then let r ↑ T. Correct. Step 3: Chebyshev's
inequality for two nondecreasing functions, applied with the truncation min(m, M) (m may blow up at T), then monotone
convergence; ∫_0^T A < ∞. The mean of t under (T−t)^{d−2}dt on [0,T] is T/d (Beta(1, d−1)). The tail part uses t ≥ T ≥ T/d.
Correct. Step 4: 1/2 + (d−2)T/(2d) ≤ (d−1)/d. Strict by Step 1 if T > 0; if T = 0, then s_x ≤ 1/2 and c_x > 0. Correct.
Together with B3 (d ≥ 3) and B2 (d = 2): S_d = (d−1)/d for every d ≥ 2, not attained. **Valid.**

**B7.** The pointwise inequality |⟨s − c_∂, u⟩| < ((d−1)/d + D_d) w_K(u) is correct (conditional on the MRTY width form), but
strict pointwise bounds give only B_d ≤ (d−1)/d + D_d for the supremum. Moreover 2/3 + D_3 = 5/3 − √(2/3) = 0.8501701 > 0.85017.
So "B_3 < 2/3 + 0.18351 = 0.85017" is literally not established: 2/3 + 0.18351 is 0.8501767, and the displayed 0.85017 is a
truncation. The later line "B_d ≤ min(1, (d−1)/d + D_d), e.g. 0.75 ≤ B_3 ≤ 0.8502" is right. B_d ≤ 1 is trivial (slab).
→ Fix F2. Strictness of the supremum is plausible: MRTY extremals are needles, S_d-extremals are wedges. But it is not proved.

**B8.** Orthogonal projection along e_1 is 1-Lipschitz and maps ∂K ∩ {x_1 ≥ T} onto a superset of K_T (rays in direction e_1),
so H^{d−1}(∂K ∩ {x_1 ≥ T}) ≥ vol(K_T), and x_1 − β ≥ T − β ≥ 0 there. ∂Q = cl(∂K ∩ {x_1 < T}) ∪ K_T up to an
H^{d−1}-null set (relbd K_T). The peak times of Q are those of K, all ≤ T. The equivalence "(P2) on [0,1) ⟺ T = 1" holds:
if T < 1, all widths are nonincreasing on [T,1]. Then MLB applied to Q/T, plus B6 Step 1, gives
s_x − c_∂x < 1/2 + (d−2)T/(2(d−1)) ≤ (2d−3)/(2d−2), with strictness as in B6. **Valid as a reduction**; MLB itself is open, and
correctly tagged. The evidence items (a)–(d) were checked; for (d), the lateral density R²[(2π−4)(1−t) + 4t] and the value
(π+2)/(6π) were re-derived, and the 400-gon value 0.272882 was reproduced (§3.8).

## 3. Independent numerics (`code_audit/`, evidence only)
Run from `code_audit/` with OMP_NUM_THREADS=1: `check_B1_exact.py`, `check_B1_B6.py 300`, `check_planar_wedge.py`
(`constants` for §3.7 only), `wedge_precise.py`, `adversarial_B6.py N seed` (N = 6, seed 11; N = 9, seed 12), `mlb_flat.py 1`.
Each takes < 2 min except the adversarial runs.
1. `poly3_audit.py`: exact Steiner point from normal-cone solid angles (Van Oosterom–Strackee). Σ external angles = 1 to 1e-12.
   Against Fibonacci quadrature of 3∫h u dσ (4·10^5 nodes): agreement 5–7e-8, limited by the quadrature.
2. B1 (`check_B1_exact.py`): 200 random multi-scale polytopes (coordinate scales e^{±3}, random rotations), RHS slab by slab.
   With closed-form arc integrals: **max |RHS − s_x| = 7.3e-14**. With 64-point Gauss–Legendre: 3.1e-7 (quadrature error; an
   earlier draft quoted 5.6e-7 from this version). Planar B1' on 200 random polygons: 3.5e-10 (finite-difference slopes).
3. B2 (`check_planar_wedge.py`): 4000 random polygons × 8 directions: max ⟨s−c,u⟩/w = 0.320, max ⟨s−c_∂,u⟩/w = 0.253.
   Trapezoids T_{H,δ}, H = δ^{−2}: closed forms reproduced to 10 digits; at δ = 1e-4, s−c = 0.499960 and s−c_∂ = 0.499943 (as
   constructor).
4. B3 (`wedge_precise.py`, 30 digits): closed forms equal the polytope code to 9 digits on 4 parameter sets.
   Exact s−c (τ = 1, a = k, L = k²) for k = 10, …, 10^6: 0.5850020, 0.6584288, 0.6658427, 0.6665843, 0.6666584, 0.6666658.
   Exact s−c_∂ (τ = k, a = k², L = k³): 0.6738765, 0.7423838, 0.7492384, 0.7499238, 0.7499924, 0.7499992.
   The constructor's code (scipy quad) loses accuracy for k ≥ 10^5: it gives 0.66666161 at k = 10^5, where the true value is
   0.6666584. The text quotes this number as "0.6666616" and labels the list "k = 10,…,10^6" although it has five entries,
   k = 10,…,10^5. Cosmetic (F3).
5. B5 (n = 2): 1500 random pairs (L rescaled so that max_ω w_L/w_K = 1 on 3600 directions) × 6 values of λ: min ratio 1.0061 ≥ 1.
6. B6 (`check_B1_B6.py`, `adversarial_B6.py`). T is computed exactly as the last vertex level where the difference body of the
   section is not contained in the previous one. On 300 random multi-scale polytopes: min((1+T)/2 − s_x) = 0.058,
   min(c_x − T/3) = 0.131, min(1/2 + T/6 − (s_x − c_x)) = 0.361. Adversarial Nelder–Mead over hulls of N points with two free
   log-scales: max s_x − c_x = 0.638 (N = 6) and 0.654 (N = 9) < 2/3, at wedge-like optima (s_x ≈ 0.996, c_x ≈ 0.342, T ≈ 0.99).
   max (s_x − (1+T)/2) = 0.000000 (tight in a degenerate limit, never positive). max (T/3 − c_x) = −0.040 (N = 6), −0.0096
   (N = 9). Bug note: a first run reported s_x − (1+T)/2 = 0.497. This was traced (`debug_T.py`, brute force over 4000
   directions × 2001 levels) to the auditor's own containment test, which used an absolute tolerance on bodies of aspect ratio
   ~1e12. It was fixed by whitening (affine invariance), and all numbers above are from the fixed code.
7. Constants (golden-section search, 30 digits; `check_planar_wedge.py constants`): D_3 = 0.183503419072 = 1 − √(2/3),
   D_4 = 0.189345672, D_10 = 0.197425636, D_50 = 0.200840348, D_100 = 0.201233238, D_∞ = 0.20161927408 (λ* = −2.3533174),
   D_∞√(π/2) = 0.2526922866. M_2 = 0.2617994 = π/12, M_3 = 0.3670068, M_4 = 0.4461352, M_10 = 0.7631748, M_100/10 = 0.25158.
   All agree with constructor_A.md §1.1, A2, A3.
8. Attack on MLB (open), d = 3 (`mlb_flat.py`): flat limit of prismatoids conv(RP_0 × {0} ∪ RP_1 × {1}), R → ∞. The lateral
   density is λ(t) = R²[(1−t)α + tβ] + O(R), with α = ∫|h_1 − h_0| dS_{P_0} and β = ∫|h_1 − h_0| dS_{P_1}, so
   c_∂x → F = (α/6 + β/3 + A_1)/(A_0 + (α+β)/2 + A_1), and T = 1 ⟺ w_{P_1}(ω) > w_{P_0}(ω) for some ω. Nelder–Mead over polygon
   pairs (n_0 ≤ 6, n_1 ≤ 4, 12 starts each): **min F = 0.250001 ≥ 1/4**, at rectangle-to-segment (wedge) configurations; the
   disk-to-segment case gives 0.272882. Auditor's remark: if P_1 is a segment of length ℓ and direction e with P_1 ⊂ P_0 and
   w_{P_0}(e) = ℓ, then α = 2A_0 − m, β = m, m := ℓ w_{P_0}(e^⊥), so F = 1/6 + m/(12A_0) ≥ 1/4, because
   A_0 ≤ w_{P_0}(e)w_{P_0}(e^⊥). Equality holds only for rectangles. So MLB holds in this sub-case, with the wedge as unique
   extremal. No counterexample to MLB was found.

## 4. Literature check
Queries (zbMATH Open API, arXiv API, general web search; 2026-12-07) and results:

| query | result |
|---|---|
| arXiv abstract page 2611.11635 | v1 only, 8 Nov 2026, no journal ref (unrefereed) |
| zbMATH "Steiner point centroid", "Steiner point center of gravity", "curvature centroid centroid", "Steiner point width", "Steiner point centroid inequality", "Steiner point mean width centroid" | nothing relevant: triangle geometry; Kaiser 1993 (perimeter centroid formula); Kaiser–Morin–Trafalis 1991 (survey of centers, DIMACS vol. 4: definitions of Steiner point, curvature centroids, etc.); Groemer 2004 (Steiner ball, L² deviation); McMullen 1984; general books (Asymptotic Geometric Analysis I; Balestro–Martini–Teixeira 2024) |
| zbMATH "Krümmungsschwerpunkte" | Schneider 1972 I, II (curvature centroids; no review text); Bose–Roy 1935; Darboux, Koenigs (kinematics) |
| zbMATH review JFM 61.1428.03–06 (Bose–Roy, Bull. Calcutta Math. Soc. 1935–36, centroids of ovals and convex surfaces) | qualitative: chords bisected at a point, Meissner's G_0 = G_1 for constant width, loci of the centroids of parallel bodies (line, conic, twisted cubic), collinearity; no width-normalized inequalities |
| arXiv abs:"Steiner point" AND abs:centroid / AND abs:width / abs:"curvature centroid" | 1 / 0 / 2 hits, all irrelevant (2505.08017 planar ovals; pedal curves; Minkowski functionals in physics) |
| arXiv au:Yaskin AND abs:centroid; au:Ryabogin AND abs:"center of mass" | MTY (2212.14456), NRY (2305.15646), MRTY (2611.11635), Grünbaum-type inequalities; nothing on the Steiner point |
| arXiv au:Brandenberg, au:Gonzalez_Merino, au:Barany, au:Martini, au:Makai with centroid / Steiner | 0 relevant hits |
| zbMATH Makai–Martini (18 joint papers), Brandenberg / González Merino / Bárány with "Steiner point" | cross-section bodies, sections, antipodality; Steiner trees; nothing relevant |
| web: Brandenberg–González Merino asymmetry, width, centroid | their work relates Minkowski asymmetry to diameter/width (arXiv 2306.11460, 1612.06767; K. von Dichter, doctoral thesis, TU Munich 2023): no Steiner point or centroid (thesis text searched) |
| web: Schneider "Krümmungsschwerpunkte II"; Steiner point vs Grünbaum measures of symmetry; Steiner point via sections / arctan | standard facts only: definition, planar Fourier description s = (a_1, b_1), characterization theorems (Schneider 1971, Positselskii 1973, Gruber's book §13), Steiner ball. One search-engine summary asserted an "inequality comparing the Steiner point with the centroid" that appears in none of the returned sources; disregarded |
| Minkowski–Radon | classical (Minkowski d = 2, 3; Radon 1916); confirmed in the survey on affine diameters (Expo. Math. 2005) |

Not accessible here (residual risk; a literature pass with library access should check them): Grünbaum, *Measures of
symmetry for convex sets* (1963); Schneider, *Convex Bodies* 2nd ed., Notes to §1.7 and §5.4; Schneider 1972 (I, II);
Kaiser–Morin–Trafalis 1991; Bose–Roy 1935 (full text). The Croft–Falconer–Guy problem A25 behind P139-Q3 concerns centroid,
boundary centroid and circumcenter, not the Steiner point.

Conclusions per claim:
- A1: **known** (classical). w̄(K) = γ_d V_1(K) with γ_d = 2κ_{d−1}/(dκ_d), so A1 is the statement V_1(K) ≥ diam K, i.e.
  monotonicity of V_1 plus V_1(segment) = length (e.g. Schneider, *Convex Bodies*).
- A2: **partly known**. For d = 2, immediate from NRY (published). For d ≥ 3, an immediate corollary of MRTY (unrefereed) plus A1
  and the MRTY family; the constant D_d/γ_d is not found stated anywhere, so it is new as an explicit statement.
- A3, A4: **new as far as we can tell, but immediate** (Minkowski–Radon / MRTY plus monotonicity; needle examples). The list of
  size functionals is posed in P139-Q3. The d = 2 perimeter case is known (NRY).
- A5: **new as far as we can tell** (elementary computations, no claim of significance).
- B1: **new as far as we can tell.** The formula was not found; it is a short consequence of the classical identity
  s(K) = ∫∇h_K dσ plus slicing.
- B2 (S_2 = B_2 = 1/2), B3, B4, B6 (S_d = (d−1)/d): **new as far as we can tell.** Folklore context: already in the plane (thin
  obtuse triangles, or the trapezoids of B2) the Steiner point can come arbitrarily close to a supporting line in units of
  the width. The content of B2/B6 is the simultaneous control of s and c.
- B5: **new as far as we can tell; likely folklore** (elementary Brunn–Minkowski-type estimate; for n = 2 equivalent to
  V(K,L) ≥ A(K)/2 under width domination).
- B7: **new** (immediate corollary of B6 and MRTY; conditional). B8: **new** reduction; MLB open.

## 5. Fixes (all minor)
- **F1 (A4(c); also NOTE.md §4 O2 and §5).** Replace "(in particular surface area^{1/(d−1)} and volume^{1/d})" by "(in particular
  volume^{1/d}, and surface area^{1/(d−1)} for d ≥ 3; for d = 2 the perimeter bound |c − c_∂| ≤ perimeter/12 of NRY holds and is
  sharp)". In NOTE.md O2, restrict "surface area^{1/(d−1)}" to d ≥ 3. In §5, read "area" as "volume (area for d = 2) and, for
  d ≥ 3, surface area".
- **F2 (B7; also constructor §0 table and NOTE.md C9).** Replace "B_d < (d−1)/d + D_d; in particular B_3 < 2/3 + 0.18351 =
  0.85017" by "for every K and u, |⟨s(K) − c(∂K), u⟩| < ((d−1)/d + D_d) w_K(u); hence B_d ≤ (d−1)/d + D_d; in particular
  B_3 ≤ 5/3 − √(2/3) = 0.8501701 < 0.8502" (conditional on MRTY Thm 1.1, width form). "0.75 ≤ B_3 < 0.8502" in NOTE.md C9
  remains true as written; the inequality "B_d < (d−1)/d + D_d" there should become "≤".
- **F3 (B3 [numerical] line, cosmetic).** Replace "0.585, 0.6584, 0.66584, 0.666584, 0.6666616 for k = 10,…,10^6" by "0.5850,
  0.6584, 0.66584, 0.666584, 0.6666584, 0.6666658 for k = 10,…,10^6". Optionally add the d = 3 closed form
  s_x = 1/2 + (1/π)[arcsin(a/R) − arcsin(τ/R)], R = √(1+a²+τ²). Also 0.749239 → 0.749238.
- Optional remark (B4): the bound holds for every direction u.
