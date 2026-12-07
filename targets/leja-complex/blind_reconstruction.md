STATUS: DONE (blind reconstructor, level 1; 2026-12-07, started 19:20 UTC, final save 19:52 UTC). L1 VALID; L2 VALID; L3 VALID WITH FIXES (q ≥ 2; better
constants); L4 VALID (better exponent); L5 identity VALID, and I_1 is UNBOUNDED for the golden ratio (proved modulo a cited
computer-assisted Sudler-product estimate; numerically ≈ q^{0.91}).

# Blind reconstruction of L1–L5 (target leja-complex)

Level: 1 (statements only). Read: `targets/ROLES.md`, `blind_statements.md`, `NOTE.md` §§1–3 (lines 1–88 only), and the source
`data/src/P129/and.naz.21.1.tex` ([AN]) in full. Not read: `NOTE.md` §4 onwards, `constructor_A.md`, `code_A/`, any audit file.
Code: `code_blind/` (single-threaded numpy/mpmath, runs in seconds). Numerics are evidence only.

## Verdict table

| Claim | Verdict | Key idea |
|---|---|---|
| L1 | VALID | (a) \|φ(z)−φ(w)\| = \|z−w\|·\|φ′(z)φ′(w)\|^{1/2}; count how often each point occurs: y_0 once upstairs and q times downstairs, y_i (i≥1) c_i times as reference. Then e_i = c_i (i<q), e_q = c_q−1. (b) \|φ′(y_0)/φ′(y_i)\|^{1/2} = \|y_i−p\|/\|y_0−p\| ≤ 2r/\|y_0−p\|. |
| L2 | VALID | L1(b) with p the antipode of y_0 = x_k (all factors ≤ 1); real ratio D′/Δ′ ≤ 2r·diam K/(d*·Δ); AN Key Lemma + Separation Lemma. G(δ) ≤ √(6δ/r)/sin(Θ/4) for an arc of angle Θ via g_A(z) ≤ g_{[cos(Θ/2),1]}((z+1/z)/2). |
| L3 | VALID WITH FIXES | Fix: q ≥ 2 (for q = 1 the Δ-hypothesis is vacuous and both bounds fail for large Δ). Key idea: put the pole p where the antipode of p lies in the Voronoi cell of y_0; then every L1 factor is ≤ 1. One neighbour of y_0 is separated, which leaves an arc of length θ_Δ/2 to choose p from, with min\|y_i−p\| ≥ Δ/8. Constants improve to (2/τ²)(16rD/Δ²)^κ and (2/τ²)(√65·D²/Δ²)^κ. |
| L4 | VALID | (1) maximum principle; (2) Poisson representation of log\|ω′\| (zeros on 𝕋, mean 0) gives ‖ω′‖/\|ω′(a)\| ≤ ‖ω′‖^{(1+\|a\|)/(1−\|a\|)}, and ‖ω′‖_𝕋 ≤ 1+Λ′ (interpolate z^{n−1}); this exponent is ≤ the claimed one. (3) L3(b) with τ = τ_a. |
| L5 | identity VALID; I_1 UNBOUNDED (proved modulo a cited estimate) | The blocks telescope to Sudler products, and P_0 = 1 absorbs the first block. The digit bound (H) P_ℓ(α) ≥ ρ^{z(ℓ)} (z = number of Zeckendorf terms) implies I_1 ≥ ρ^{z(q−1)}, by subadditivity of z (proved here). (H) with ρ = ρ_H ≈ 1.13 comes from Hauke (arXiv:2111.12974, computer-assisted). Hence I_1 ≥ ρ_H^{⌊m/2⌋} for q = F_m. Numerically the optimal compositions of F_m−1 are its Zeckendorf digits and I_1 ≈ q^{0.91}. So with D/Δ = 1 the AN form fails in ℂ without mutual separation. |

---

## 0. Conventions; the two reductions re-checked in ℂ

Notation as in `blind_statements.md`. For a switching sequence 𝐧 put X_j := y_{n_{l+1}} for n_l ≤ j < n_{l+1} (the reference point
at the moment y_j is subtracted). Then

  R_𝐧(y) = ∏_{j=0}^{q−1} |X_j − y_j| / ∏_{j=1}^{q} |y_0 − y_j|,   X_{q−1} = y_q,   X_{j−1} ∈ {X_j, y_j},

and m(𝐧) = number of distinct reference points = 1 + number of switches. (This is the description in [AN] §5, TeX lines 351–358.)

**(R1) [AN §3] holds in ℂ.** Let K ⊂ ℂ be compact and infinite, x_0,…,x_{n−1} τ-Leja in K. The τ-Leja inequality at index
n′ ∈ [1, n−1] applied to any point w ∈ K reads ∏_{j<n′}|w − x_j| ≤ τ^{−1}∏_{j<n′}|x_{n′} − x_j| (and it forces the x_j to be
distinct, the right side being ≥ τ·max_K∏_{j<n′}|·−x_j| > 0). For x = x_n ∈ K and k = n_0 < n_1 < … < n_m = n, apply it
successively at n′ = n_{m−1}, …, n_0 (with w = x_{n_m}, …, x_{n_1}; at n′ = 0 the products are empty) to get
∏_{j<n}|x − x_j| ≤ τ^{−m}∏_{j<k}|x_k − x_j| ∏_{l<m}∏_{n_l≤j<n_{l+1}}|x_{n_{l+1}} − x_j|. For x ∉ {x_k,…,x_{n−1}},
|L_{k,n}(x)| = ∏_{j<n}|x−x_j| / (∏_{j<k}|x_k−x_j| ∏_{k<j≤n}|x_k−x_j|), hence |L_{k,n}(x)| ≤ τ^{−m}R_𝐧(x_k,…,x_{n−1},x) for every
𝐧, i.e. |L_{k,n}(x)| ≤ I_τ(x_k,…,x_{n−1},x). Only the triangle-free algebra of moduli is used. For x ∈ {x_k,…,x_{n−1}},
|L_{k,n}(x)| ∈ {0,1}. For k = n−1 (q = 1) the bound is I_τ = 1/τ.

**(R2) [AN Lemma 1] holds in ℂ.** Recall G(δ) := max{g(z) : dist(z,K) ≤ 2δ} ([AN] TeX line 171; g = Green function of the
unbounded component, pole ∞). Let K be regular, p(z) = ∏_{j<k}(z − x_j), M = max_K|p|, so |p(x_k)| ≥ τM. On the unbounded
component Ω of ℂ̄∖K, u = log(|p|/M) − n·g is harmonic off ∞, has limsup ≤ 0 at ∂Ω ⊂ K, and u = (k−n)log|z| + O(1) → −∞ at ∞;
so u ≤ 0 on Ω. On bounded components of ℂ∖K, |p| ≤ M by the maximum principle (their boundary lies in K) and g = 0 there. Hence
|p(z)| ≤ M e^{n g(z)} ≤ M e^{nG(δ)} on the disc |z − x_k| ≤ 2δ (such z have dist(z,K) ≤ 2δ). Cauchy's estimate on discs of
radius δ: |p′| ≤ Mδ^{−1}e^{nG(δ)} on |z − x_k| ≤ δ. For |z − x_k| < Δ := τδe^{−nG(δ)} (≤ δ): |p(z) − p(x_k)| < τM ≤ |p(x_k)|,
so p(z) ≠ 0. Thus |x_i − x_j| ≥ Δ for i ≠ j < n. No real structure is used.

**AN Key Lemma** ([AN] Lemma 2, TeX lines 309–319, used as given): real x_0,…,x_q (distinct), |x_0 − x_j| ≤ D for 1 ≤ j ≤ q,
|x_0 − x_j| ≥ Δ for 1 ≤ j ≤ q−1, **with D ≥ Δ > 0** ⟹ I_τ(x) ≤ (2/τ²)(D/Δ)^κ, κ = 9/8 + (2/λ)log(1/τ). (The task's paraphrase drops
"D ≥ Δ"; it is automatic when q ≥ 2 and matters only for q = 1, see L3.) Numerically λ = 0.24565978189…. Sanity check,
evidence only (`code_blind/test_AN.py`, 20000 random and adversarial real configurations): max log(I_τ/bound) = −0.017. The constant
is attained: x = (0,−1,1), τ = 1 gives I_1 = 2 = 2·1^{9/8}.

**Möbius distortion identity.** For φ(z) = (az+b)/(cz+d), ad−bc ≠ 0, finite at z, w:
φ(z) − φ(w) = (ad−bc)(z−w)/((cz+d)(cw+d)) and φ′(z) = (ad−bc)/(cz+d)², hence

  (M)  |φ(z) − φ(w)| = |z − w| · |φ′(z)|^{1/2} |φ′(w)|^{1/2},  with 0 < |φ′| < ∞ at finite points.

---

## 1. L1 (Möbius transfer) — VALID

**(a) Claim.** For a Möbius φ finite at y_0,…,y_q and every 𝐧,
R_𝐧(y) = R_𝐧(φ(y)) ∏_{i=1}^{q}(|φ′(y_0)|/|φ′(y_i)|)^{e_i/2} with integers e_i ≥ 0, Σe_i = q−1.

*Proof.* φ is injective, so the φ(y_i) are distinct. Let c_i := #{j ∈ [0,q−1] : X_j = y_i} (1 ≤ i ≤ q). Then c_{n_{l+1}} = n_{l+1} − n_l,
c_i = 0 for i ∉ {n_1,…,n_m}, c_q ≥ 1 and Σc_i = q. Apply (M) to each of the q factors upstairs and the q factors downstairs and write
ℓ(z) := log|φ′(z)|. Then R_𝐧(y) = R_𝐧(φ(y))·W with

  log W = −½[ Σ_{j=0}^{q−1}(ℓ(X_j) + ℓ(y_j)) − qℓ(y_0) − Σ_{j=1}^{q}ℓ(y_j) ]
        = −½[ Σ_{i=1}^{q}c_iℓ(y_i) + ℓ(y_0) − ℓ(y_q) − qℓ(y_0) ]
        = ½[ (q−1)ℓ(y_0) − Σ_{i=1}^{q}e_iℓ(y_i) ],   e_i := c_i − [i = q].

Since Σe_i = q − 1, log W = ½Σ_i e_i(ℓ(y_0) − ℓ(y_i)). Explicitly e_{n_{l+1}} = n_{l+1} − n_l for l ≤ m−2, e_q = q − n_{m−1} − 1, all
other e_i = 0. ∎ (Numerical check, evidence only: `code_blind/test_L1.py`, 2000 random (y, φ, 𝐧), max log-error 3.5e−14.)

**(b) Claim.** S = {|z−c| = r}, y_i ∈ S distinct, p ∈ S∖{y_i}, φ Möbius with φ(p) = ∞ and φ(S∖{p}) ⊂ ℝ. Then
I_τ(y) ≤ (2r/|y_0−p|)^{q−1} I_τ(φ(y)); for p = 2c − y_0, I_τ(y) ≤ I_τ(φ(y)).

*Proof.* φ(p) = ∞ forces φ(z) = A/(z−p) + B with A ≠ 0, so |φ′(z)| = |A|/|z−p|² and
(|φ′(y_0)|/|φ′(y_i)|)^{e_i/2} = (|y_i−p|/|y_0−p|)^{e_i} ≤ (2r/|y_0−p|)^{e_i}, because |y_i − p| ≤ diam S = 2r and e_i ≥ 0. By (a) and
Σe_i = q−1, R_𝐧(y) ≤ (2r/|y_0−p|)^{q−1}R_𝐧(φ(y)) for every 𝐧; multiply by τ^{−m(𝐧)} (the same m on both sides) and minimise over 𝐧.
For the antipode, |y_0 − p| = 2r. ∎

*Remarks.* (i) The direction is the useful one: the complex I_τ is bounded by the real one. (ii) The hypothesis φ(S∖{p}) ⊂ ℝ is not
used in the inequality; it only makes φ(y) real so that the AN Key Lemma applies. Such a φ exists, e.g.
φ(z) = i(p + z − 2c)/(p − z) (for z = c + (p−c)e^{iθ} one gets φ(z) = −cot(θ/2)). (iii) **Voronoi principle** (used in L3): the same
computation shows that if p ∉ {y_0,…,y_q} and |y_i − p| ≤ |y_0 − p| for all i ≥ 1, then I_τ(y) ≤ I_τ(φ(y)) for every Möbius φ with
pole p (no circle needed). (iv) For a single R_𝐧 the factor (2r/|y_0−p|)^{q−1} is attained (𝐧 = (0,q) gives e_q = q−1, and take y_q
antipodal to p), so the constant in (b) cannot be improved by this method when p is not the antipode.

---

## 2. L2 (antipode-free subsets of circles) — VALID

**Claim.** K ⊂ S regular compact, d* := d*(K) = min_{x∈K}dist(2c−x, K) > 0, τ ∈ (0,1], (x_j) τ-Leja in K, n ≥ 2, δ > 0. Then
Λ_n ≤ (2n/τ²)[(2r·diam K/d*)·e^{nG(δ)}/(τδ)]^κ.

*Proof.* Put Δ := τδe^{−nG(δ)}; the claim reads Λ_n ≤ (2n/τ²)(2r·diam K/(d*Δ))^κ. Fix 0 ≤ k ≤ n−1 and x ∈ K∖{x_k,…,x_{n−1}}.
If k = n−1, |L_{n−1,n}(x)| ≤ 1/τ. Otherwise q := n−k ≥ 2; put y_i := x_{k+i} (0 ≤ i ≤ q−1), y_q := x, p := 2c − y_0. As
dist(p, K) ≥ d* > 0, p ∉ {y_i}. Take φ(z) = i(p + z − 2c)/(p − z) and t_i := φ(y_i) ∈ ℝ (distinct). L1(b) gives
I_τ(y) ≤ I_τ(t). By the formula in (M) with |φ′(z)| = |A|/|z−p|²,

  |t_i − t_0| = |A|·|y_i − y_0| / (|y_i − p|·|y_0 − p|),   |y_0 − p| = 2r.

For 1 ≤ i ≤ q: |y_i − y_0| ≤ diam K and |y_i − p| ≥ d*, so |t_i − t_0| ≤ D′ := |A|diam K/(2r d*). For 1 ≤ i ≤ q−1:
|y_i − y_0| = |x_{k+i} − x_k| ≥ Δ by (R2) and |y_i − p| ≤ 2r, so |t_i − t_0| ≥ Δ′ := |A|Δ/(4r²). Here D′/Δ′ = 2r·diam K/(d*Δ) ≥ 1
(d* ≤ 2r and Δ ≤ |x_1 − x_0| ≤ diam K since n ≥ 2). The AN Key Lemma gives I_τ(t) ≤ (2/τ²)(2r·diam K/(d*Δ))^κ, so by (R1)
|L_{k,n}(x)| is at most this. The values 1/τ (k = n−1) and 1 (x a node) are smaller, because the bracket is ≥ 1. Finally
Λ_n ≤ n·max_k‖L_{k,n}‖_K. ∎

*The example.* If K lies in a closed arc of angle Θ < π, then d*(K) ≥ 2r cos(Θ/2). For x, y in the arc, at angles θ_x, θ_y from its
midpoint (|θ_x|, |θ_y| ≤ Θ/2), the antipode of x is at angle θ_x + π, so its angular distance to y is ≥ π − |θ_x − θ_y| ≥ π − Θ.
The chord is then ≥ 2r sin((π−Θ)/2) = 2r cos(Θ/2). For the whole arc there is equality (endpoints), with diam = 2r sin(Θ/2).

**Lemma G (Green function of an arc; proved here).** Let A be a closed arc of angle Θ ∈ (0, 2π) on a circle of radius r. For
0 < δ ≤ r/4,

  G_A(δ) ≤ √(6δ/r) / sin(Θ/4).

For a finite union of nondegenerate closed arcs, G(δ) ≤ max_i √(6δ/r)/sin(Θ_i/4) (δ ≤ r/4). For the full circle,
G(δ) = log(1 + 2δ/r) ≤ 2δ/r.

*Proof.* By similarity (g_{c+rA′}(z) = g_{A′}((z−c)/r)) take r = 1, c = 0, A = {e^{iθ} : |θ| ≤ θ_0}, θ_0 = Θ/2 ∈ (0,π). Let
T(z) = (z + 1/z)/2, s_0 = cos θ_0 ∈ (−1,1) and E = [s_0, 1].

1. T(z) = w ⟺ z² − 2wz + 1 = 0. For w ∈ [−1,1] the two roots are e^{±i·arccos w} ∈ 𝕋. Hence T(z) ∈ [−1,1] forces z ∈ 𝕋, and
   T^{−1}(E) = A.
2. u := g_E∘T (g_E the Green function of ℂ̄∖E with pole ∞) is harmonic on ℂ∖(A ∪ {0}), continuous on ℂ∖{0}, zero on A, and
   satisfies u = log|z| + O(1) at ∞ and u → +∞ at 0. Put v := u − g_A. It is harmonic on Ω := ℂ̄∖(A ∪ {0}): the logarithmic poles
   at ∞ cancel, so ∞ is removable. It is continuous with v = 0 on A (g_A is continuous because a nondegenerate continuum is regular),
   and v → +∞ at 0 (g_A is bounded near 0). Ω is connected, so the minimum principle gives v ≥ 0, i.e. **g_A ≤ g_E∘T**.
3. Every w ∈ ℂ∖[−1,1] is w = (ζ + 1/ζ)/2 with |ζ| = e^s > 1, and g_{[−1,1]}(w) = s. The point w lies on the ellipse with foci ±1
   and semi-axes a = cosh s, b = sinh s. The distance from this ellipse to [−1,1] is a − 1:
   - for a point (X,Y) with |X| ≤ 1 it is |Y| = b√(1 − X²/a²) ≥ b²/a = (a−1)(a+1)/a ≥ a − 1;
   - for 1 < |X| ≤ a it is the focal distance a − |X|/a ≥ a − 1.

   Hence s²/2 ≤ cosh s − 1 ≤ dist(w,[−1,1]), i.e. g_{[−1,1]}(w) ≤ √(2·dist(w,[−1,1])) for all w. For a segment E of length L,
   g_E(w) = g_{[−1,1]}(ψ(w)) with ψ affine of slope 2/L, so g_E(w) ≤ 2√(dist(w,E)/L).
4. Let dist(z, A) ≤ 2δ ≤ 1/2, x ∈ A with |z − x| ≤ 2δ. Then |z| ≥ 1/2 and T(z) − T(x) = (z−x)(1 − 1/(zx))/2, so
   |T(z) − T(x)| ≤ 3δ and dist(T(z), E) ≤ 3δ. With L = 1 − s_0 = 2sin²(θ_0/2),
   g_A(z) ≤ 2√(3δ/(2sin²(θ_0/2))) = √(6δ)/sin(Θ/4).

For unions, the nearest point of z lies in some arc A_i, and g_K ≤ g_{A_i} (K ⊃ A_i, maximum principle). For 𝕋, g = log⁺|z|. ∎

**Corollary (arcs of angle Θ < π).** Take δ = r/n² (n ≥ 2, so δ ≤ r/4). Then nG(δ) ≤ C_Θ := √6/sin(Θ/4) and
Λ_n ≤ (2/τ²)[2tan(Θ/2)e^{C_Θ}/τ]^κ n^{1+2κ} = O(n^{1+2κ}). For τ = 1, κ = 9/8 and the exponent is 1 + 9/4 = 13/4.
The arc's d* = 0 when Θ ≥ π (the antipode of an endpoint lies in the arc), so L2 covers exactly the arcs with Θ < π; L3 covers the rest.

---

## 3. L3 (separated Key Lemma on circles) — VALID WITH FIXES (q ≥ 2 needed; constants improvable)

**(a) Statement as written is false for q = 1.** For q = 1, I_τ(y_0,y_1) = 1/τ, while the hypothesis "|y_i − y_j| ≥ Δ for
0 ≤ i < j ≤ q−1 = 0" is vacuous. So Δ may be arbitrarily large, and then (2.6/τ²)(50πr²/Δ²)^κ < 1/τ and (2.6/τ²)(17πD²/Δ²)^κ < 1/τ
(e.g. τ = 1, Δ = 100r, D = |y_1 − y_0|). **Fix:** assume q ≥ 2 (then Δ ≤ |y_1 − y_0| ≤ min(D, 2r)), or assume Δ ≤ min(D, 2r).
Under the fix, for q = 1 both right sides are ≥ 2.6/τ² ≥ 1/τ. This is the same "D ≥ Δ" proviso as in [AN] Lemma 2.

**Proposition L3(a′) (proved here; stronger than claimed).** Let q ≥ 2, y_0,…,y_q distinct on S (centre c, radius r),
|y_i − y_j| ≥ Δ (0 ≤ i < j ≤ q−1), |y_i − y_0| ≤ D (1 ≤ i ≤ q). Then

  (i)  I_τ(y) ≤ (2/τ²)(16rD/Δ²)^κ;
  (ii) if D < 2r: I_τ(y) ≤ (2/τ²)(2rD/(Δ√(4r² − D²)))^κ;
  (iii) I_τ(y) ≤ (2/τ²)(32r²/Δ²)^κ ≤ (2.6/τ²)(50πr²/Δ²)^κ  and  I_τ(y) ≤ (2/τ²)(√65·D²/Δ²)^κ ≤ (2.6/τ²)(17πD²/Δ²)^κ.

**Lemma V (choice of the pole).** Under the hypotheses of (a′) there is p ∈ S∖{y_0,…,y_q} with
(V1) |y_i − p| ≤ |y_0 − p| for 1 ≤ i ≤ q, and (V2) |y_i − p| ≥ Δ/8 for 1 ≤ i ≤ q.

*Proof.* Let p* := 2c − p and θ_Δ := 2arcsin(Δ/(2r)) ∈ (0, π] (the angle of a chord of length Δ; note Δ ≤ |y_1 − y_0| ≤ 2r).
Points of S are θ_Δ-separated in angle iff they are Δ-separated in chord. For y ∈ S, |y − p|² + |y − p*|² = 2|y−c|² + 2|p−c|² = 4r².
So (V1) ⟺ |y_i − p*| ≥ |y_0 − p*| for all i ≥ 1, i.e. p* lies in the closed Voronoi cell of y_0 within S.
- Since q ≥ 2 there are at least two points besides y_0. The first one met counterclockwise from y_0 and the first one met clockwise
  are therefore different, and at most one of them is y_q. Reflecting if necessary, the counterclockwise one is some y_{i*} with
  1 ≤ i* ≤ q−1, at angle θ_+ ≥ θ_Δ.
- If z ∈ S is at counterclockwise angle t ∈ [0, θ_+/2] from y_0, then every y_i (i ≥ 1) is at counterclockwise angle β_i ∈ [θ_+, 2π),
  and angdist(z, y_i) = min(β_i − t, 2π − β_i + t) ≥ t = angdist(z, y_0). Since the chord increases with the angular distance,
  |z − y_0| ≤ |z − y_i|.
- Hence every p in P := {p ∈ S : p* at counterclockwise angle t ∈ [0, θ_Δ/2] from y_0} satisfies (V1). P is a closed arc of angular
  length θ_Δ/2.
- For (V2) let ε := θ_Δ/8. The open angular ε-neighbourhood of P is an open arc of angular length θ_Δ/2 + 2ε = 3θ_Δ/4 < θ_Δ, so it
  contains at most one of the mutually θ_Δ-separated points y_0,…,y_{q−1}. Hence at most two of y_1,…,y_q (one separated point,
  and y_q) are at angular distance < ε from P.
- The points of P within angular distance < ε of these points lie in at most two open arcs J_1, J_2 of the circle, each of
  length 2ε. One such arc cannot contain P (2ε < 4ε = length(P)). If P ⊂ J_1 ∪ J_2 with both needed, then P ∩ J_1 ∩ J_2 ≠ ∅
  because P is connected. Then J_1 ∪ J_2 is an open arc of length < 4ε (the overlap has positive length; 4ε ≤ π/2 rules out
  wrapping around the circle), which cannot contain the closed arc P of length 4ε. So some p ∈ P lies outside J_1 ∪ J_2.
- Then angdist(p, y_i) ≥ ε for all i ≥ 1, so |p − y_i| ≥ 2r sin(ε/2) = 2r sin(arcsin(Δ/(2r))/8) ≥ 2r·(Δ/(2r))/8 = Δ/8. The last
  step uses sin(x/8) ≥ sin(x)/8 on [0,π], by concavity. By (V1), |y_0 − p| ≥ |y_1 − p| > 0. ∎

*Proof of (i).* Take p from Lemma V and φ(z) = i(p + z − 2c)/(p − z), t_i = φ(y_i) ∈ ℝ. By L1(a) with
|φ′(z)| = |A|/|z−p|², R_𝐧(y) = R_𝐧(t)∏_i(|y_i−p|/|y_0−p|)^{e_i} ≤ R_𝐧(t) for every 𝐧 by (V1), hence I_τ(y) ≤ I_τ(t).
- For i ≤ q: |t_i − t_0| = |A||y_i − y_0|/(|y_i−p||y_0−p|) ≤ |A|D/((Δ/8)|y_0−p|) =: D′.
- For 1 ≤ i ≤ q−1: |t_i − t_0| ≥ |A|Δ/(2r|y_0 − p|) =: Δ′.
- D′/Δ′ = 16rD/Δ² ≥ 8 (as D ≥ Δ and 2r ≥ Δ).

The AN Key Lemma gives (i). ∎

*Proof of (ii).* p := 2c − y_0. (V1) is trivial, because |y_0 − p| = 2r. By Thales, |y_i − p| = √(4r² − |y_i − y_0|²) ≥ √(4r² − D²).
As in L2, D′/Δ′ ≤ [D/√(4r²−D²)]/[Δ/(2r)]. ∎

*Proof of (iii).* (i) with D ≤ 2r gives 32r²/Δ² (and 32 < 50π, 2 < 2.6). For the D²-form put t = D/r ∈ (0,2]. By (i) the base is
(16/t)·D²/Δ². By (ii), using D/Δ ≥ 1, it is ≤ (2/√(4−t²))·D²/Δ². Now min(16/t, 2/√(4−t²)) ≤ √65 ≈ 8.06, the two functions crossing
at t² = 256/65. And √65 < 17π ≈ 53.4. ∎

Numerical check (evidence only, `code_blind/test_L3.py`, 4000 random configurations with q ≤ 39 and adversarial y_q): min s/Δ = 0.139
(proof: ≥ 1/8); I_τ(y) ≤ I_τ(φ(y)) always; log(I_τ / bound (i)) ≤ −3.05; log(I_τ / claimed bounds) ≤ −5.1.

**(b) Claim.** K ⊂ S regular compact, (x_j) τ-Leja in K, n ≥ 2, δ > 0:
Λ_n ≤ (2.6n/τ²)[√(17π)·diam K·e^{nG(δ)}/(τδ)]^{2κ}. VALID; in fact Λ_n ≤ (2n/τ²)[65^{1/4}·diam K·e^{nG(δ)}/(τδ)]^{2κ}.

*Proof.* By (R1), |L_{k,n}(x)| ≤ I_τ(y) with y = (x_k,…,x_{n−1},x), q = n−k. For q ≥ 2, by (R2) the points y_0,…,y_{q−1} are
mutually Δ-separated, Δ = τδe^{−nG(δ)}, and |y_i − y_0| ≤ D := diam K. Then (iii) gives
|L_{k,n}(x)| ≤ (2/τ²)(√65·diam K²/Δ²)^κ = (2/τ²)[65^{1/4}diam K/Δ]^{2κ}. For q = 1 and for x a node, the bounds 1/τ and 1 are
smaller (Δ ≤ diam K). Then Λ_n ≤ n·max. Since 65^{1/4} ≈ 2.84 < √(17π) ≈ 7.31 and 2 < 2.6, the claimed bound follows. ∎

**Polynomial growth (the "in particular").**
- 𝕋: G(δ) ≤ 2δ (Lemma G). With δ = 1/n, Λ_n ≤ (2n/τ²)[2·65^{1/4}e²n/τ]^{2κ} = O(n^{1+2κ}) for every τ ∈ (0,1]. For τ = 1 this is
  O(n^{13/4}); the much better O(n) bounds known for Leja points on 𝕋 (NOTE §3) use the binary structure, which τ < 1 destroys.
- Finite unions of arcs: G(δ) ≤ C√δ (Lemma G). With δ = n^{−2}, Λ_n = O(n^{1+4κ}).
- Uniformly perfect K ⊂ S: G(δ) ≤ Cδ^β (Lemma H below). With δ = n^{−1/β}, Λ_n = O(n^{1+2κ/β}).

**Lemma H (Hölder Green function for uniformly perfect subsets of a circle; reduction to the line).** Let K ⊂ S be compact and
uniformly perfect. Then G_K(δ) = O(δ^β) for some β > 0.

*Proof.* If K = S, use Lemma G. Otherwise pick p ∈ S∖K, d_p := dist(p,K) > 0, φ(z) = i(p + z − 2c)/(p − z) = A/(z−p) + B and
E := φ(K) ⊂ ℝ.
- (H1) On K, |φ(z) − φ(w)| = |A||z−w|/(|z−p||w−p|) ∈ [|A|/(4r²), |A|/d_p²]·|z−w|, so φ|_K is bi-Lipschitz, with constant L say.
  Uniform perfectness with constant γ passes to E with constant γ/L². Given x′ = φ(x) and ρ′ < diam E ≤ L·diam K, apply the
  definition at x with ρ = ρ′/L < diam K: the image of the point found lies in {γρ′/L² ≤ |ζ′ − x′| ≤ ρ′}.
- (H2) [cited, as in AN line 197: Carleson–Totik, Acta Sci. Math. (Szeged) 70 (2004), pp. 562–563]: a uniformly perfect E ⊂ ℝ has
  G_E(δ) = O(δ^β) (pole at ∞) for some β > 0. In particular E is regular.
- (H3) Conformal invariance: g_K(z,∞) = g_E(φ(z), w_∞), where w_∞ = φ(∞) ∉ ℝ̄ because φ(S) = ℝ̄ and ∞ ∉ S.
- (H4) Let η := dist(w_∞, ℝ)/2 and M := max_{|w−w_∞|=η}g_E(w,w_∞) / min_{|w−w_∞|=η}g_E(w,∞) < ∞ (the circle does not meet ℝ).
  The function g_E(·,w_∞) − M·g_E(·,∞) is harmonic on ℂ∖(E ∪ B̄(w_∞,η)), ≤ 0 on the circle, → 0 at E (regularity) and → −∞ at ∞.
  So g_E(w,w_∞) ≤ M·g_E(w,∞) whenever |w − w_∞| ≥ η.
- (H5) If |z − x| ≤ 2δ ≤ d_p/2 with x ∈ K, then |φ(z) − φ(x)| ≤ 4|A|δ/d_p². For δ small this is < η, so |φ(z) − w_∞| > η and
  g_K(z) ≤ M·g_E(φ(z),∞) ≤ M·C_E(4|A|δ/d_p²)^β. ∎

(Planar statements "uniformly perfect ⟹ Hölder continuous Green function" also exist in the literature; Lemma H only needs the
real-line statement that [AN] already cites.)

---

## 4. L4 (closed disc, interior starting point) — VALID (with a sharper exponent)

Setting: 𝕋 ⊂ K ⊂ 𝔻̄ compact, (x_j) Leja in K, x_0 = a, |a| < 1, τ_a = (1−|a|)/(1+|a|).

**(1)** For k ≥ 1, ω_k(z) := ∏_{j<k}(z − x_j) is a nonconstant polynomial. Because 𝕋 ⊂ K ⊂ 𝔻̄, max_K|ω_k| = max_{𝔻̄}|ω_k|. By the
strict maximum principle this maximum is attained only on 𝕋, so x_k ∈ 𝕋. For k ≥ 2, using |x_k − a| ≤ 1+|a| and |z − a| ≥ 1−|a| on 𝕋:

  ∏_{1≤j<k}|x_k − x_j| = |ω_k(x_k)|/|x_k − a| ≥ max_𝕋|ω_k|/(1+|a|) ≥ ((1−|a|)/(1+|a|))·max_{z∈𝕋}∏_{1≤j<k}|z − x_j|,

so (x_1, x_2, …) is τ_a-Leja on 𝕋 (x_1 is its free starting point). ∎ (Numerically the realised ratio is somewhat above τ_a.)

**(2)** *Claim.* Λ_n ≤ (1+Λ′_{n−1})^{1+4|a|/(1−|a|²)} + τ_a^{−1}Λ′_{n−1}. *Proved here in the sharper form*

  Λ_n ≤ (1+Λ′_{n−1})^{(1+|a|)/(1−|a|)} + τ_a^{−1}Λ′_{n−1}.

Since (1+|a|)/(1−|a|) = 1 + 2|a|(1+|a|)/(1−|a|²) ≤ 1 + 4|a|/(1−|a|²) and 1 + Λ′ ≥ 1, the claim follows.

*Proof.* Let N = n−1 ≥ 1, ω′(z) = ∏_{j=1}^N(z − x_j), ℓ′_k the Lagrange basis of x_1,…,x_N, Λ′ = max_𝕋Σ_k|ℓ′_k|.
- Σ_k|L_{k,n}| is subharmonic and K ⊂ 𝔻̄ ⊃ 𝕋 ⊂ K, so Λ_n = max_{z∈𝕋}Σ_k|L_{k,n}(z)|.
- For k ≥ 1, L_{k,n}(z) = ℓ′_k(z)(z−a)/(x_k−a). So on 𝕋, Σ_{k≥1}|L_{k,n}| ≤ ((1+|a|)/(1−|a|))Λ′ = Λ′/τ_a.
- For k = 0, L_{0,n} = ω′/ω′(a).
- ‖ω′‖_𝕋 ≤ 1 + Λ′. Indeed z^N − ω′(z) has degree ≤ N−1 and equals z^N at the nodes, so z^N − ω′(z) = Σ_k x_k^Nℓ′_k(z), and
  |ω′(z)| ≤ 1 + Σ_k|ℓ′_k(z)| on 𝕋.
- ‖ω′‖_𝕋/|ω′(a)| ≤ ‖ω′‖_𝕋^{1/τ_a}. Let h = log|ω′| = Σ_j log|z − x_j|, harmonic in 𝔻. For ρ ∈ [1/4, 1),
  h(ρa) = ∫_𝕋 h(ρζ)P_a(ζ)dm(ζ) with P_a(ζ) = (1−|a|²)/|ζ−a|² ∈ [τ_a, 1/τ_a]. Since |ρζ − x_j|² = (1−ρ)² + ρ|ζ − x_j|², we have
  |ζ−x_j|/2 ≤ |ρζ − x_j| ≤ 2, which gives an integrable majorant. Letting ρ → 1 (dominated convergence) gives
  h(a) = ∫h P_a dm, and in particular ∫h dm = h(0) = Σ_j log|x_j| = 0. Put M_0 = log‖ω′‖_𝕋 ≥ 0 (the mean of h is 0). Then
  h(a) = M_0 − ∫(M_0 − h)P_a dm ≥ M_0 − τ_a^{−1}∫(M_0 − h)dm = M_0(1 − τ_a^{−1}). So log(‖ω′‖/|ω′(a)|) ≤ M_0/τ_a.

Summing: Λ_n ≤ (1+Λ′)^{1/τ_a} + Λ′/τ_a. ∎
(Evidence: `code_blind/test_L4.py`. For a = 0 the bound is attained, e.g. n = 8: Λ_8 = 15 = (1+7)+7. For a ≠ 0 there is large slack.)

**(3)** By (1), (x_1, x_2, …) is τ_a-Leja on 𝕋. By L3(b) with G_𝕋(δ) ≤ 2δ and δ = 1/(n−1), Λ′_{n−1} ≤ C_a n^{1+2κ(τ_a)} (n ≥ 3), so
Λ_n = O(n^{A(a)}) with A(a) = (1 + 2κ(τ_a))·(1+|a|)/(1−|a|), κ(τ_a) = 9/8 + (2/λ)log((1+|a|)/(1−|a|)). VALID; it depends on L3(b),
reconstructed above. ∎

---

## 5. L5 (center + golden rotation orbit) — identity VALID; I_1 unbounded (modulo a cited computer-assisted estimate)

**Identity.** y_0 = 0, y_j = e^{2πi(j−1)α} (1 ≤ j ≤ q), α irrational (so the y_j are distinct). Every |y_0 − y_j| = 1, so the
denominator of R_𝐧 is 1. In block l of 𝐧 the reference is y_{n_{l+1}}.
- l = 0: the factor for j = 0 is |y_{n_1} − 0| = 1. For 1 ≤ j < n_1 the factor is |e^{2πi(n_1−1)α} − e^{2πi(j−1)α}| =
  |2 sin π(n_1−j)α|. So block 0 contributes P_{n_1−1}(α), with P_0 := 1.
- l ≥ 1: j runs over [n_l, n_{l+1}) and the factors are |2 sin π(n_{l+1}−j)α|, d = n_{l+1}−j ∈ [1, n_{l+1}−n_l]. So block l
  contributes P_{n_{l+1}−n_l}(α).

Hence R_𝐧(y) = P_{ℓ_1}∏_{l≥2}P_{ℓ_l} with ℓ_1 = n_1 − 1 ≥ 0, ℓ_l = n_l − n_{l−1} ≥ 1, Σℓ = q−1. Because P_0 = 1, the products with
ℓ_1 = 0 are exactly the products over compositions of q−1 into positive parts (drop ℓ_1), and those with ℓ_1 ≥ 1 are too. With
τ = 1 there is no switching penalty, so I_1(y) = f(q−1), where f(N) := min{∏P_{ℓ_i}(α) : compositions of N}. For q = 1 the formula
needs the empty composition, f(0) = 1. ∎ (Exact DP check up to q = 299: agreement 1e−11.)

**AN hypotheses.** |y_j − y_0| = 1 for all j ≥ 1, so D = Δ = 1 in [AN] Lemma 2's hypotheses (which do not require mutual separation).
A complex analogue "I_τ ≤ C_τ(D/Δ)^{A_τ} without mutual separation" would force f to be bounded. Note that y_0 is the centre, not a
point of the circle, so L3 does not apply; the mutual separation of y_1,…,y_q is only ≍ 1/q.

### 5b. Is I_1(y) bounded in q for the golden ratio? — No: unbounded (proved modulo a cited computer-assisted estimate)

Let α = (√5−1)/2. P_ℓ is unchanged by α ↦ α + 1, so the golden ratio itself gives the same products. Fibonacci numbers here:
F_1 = 1, F_2 = 2, F_{k+1} = F_k + F_{k−1}. z(N) is the number of terms in the Zeckendorf representation of N (greedy; distinct,
non-consecutive Fibonacci numbers). Note z(F_m − 1) = ⌊m/2⌋, since F_m − 1 = F_{m−1} + F_{m−3} + ⋯.

**Lemma Z (self-contained).** z(a + b) ≤ z(a) + z(b). More generally, if N is a sum of s Fibonacci numbers (repetitions allowed),
then z(N) ≤ s.

*Proof.* Rewrite a representation (a multiset of Fibonacci numbers) by the rules
- F_i + F_{i+1} → F_{i+2};
- 2F_i → F_{i+1} + F_{i−2} (i ≥ 3);
- 2F_2 → F_3 + F_1;
- 2F_1 → F_2.

Each rule preserves the sum and does not increase the number of terms. Each rule raises the largest changed index, so it increases
the multiplicity vector in the lexicographic order read from the top index. Only finitely many representations of N exist (all terms
are ≤ N), so the process terminates. A terminal representation has no repeated term and no two consecutive indices, so it is the
Zeckendorf representation (unique by Zeckendorf's theorem). ∎

**Proposition 5.1 (self-contained implication).** Suppose (H): there is ρ > 1 with P_ℓ(α) ≥ ρ^{z(ℓ)} for all ℓ ≥ 1. Then
f(N) ≥ ρ^{z(N)} for all N. In particular, for q = F_m, I_1(y) = f(F_m − 1) ≥ ρ^{⌊m/2⌋} ≥ c·q^{log ρ/(2 log φ)} with φ = (1+√5)/2.

*Proof.* For a composition (ℓ_1,…,ℓ_k) of N, concatenating the Zeckendorf representations of the parts writes N with Σz(ℓ_i)
Fibonacci terms, so z(N) ≤ Σz(ℓ_i) by Lemma Z. Hence ∏P_{ℓ_i} ≥ ρ^{Σz(ℓ_i)} ≥ ρ^{z(N)}. ∎

**(H) holds with ρ ≈ 1.13 (cited, computer-assisted; hypotheses checked, numbers not re-verified).** M. Hauke, *On extreme values for
the Sudler product of quadratic irrationals*, arXiv:2111.12974 (v1, 2021; published version not checked), §2.2 and §3:
- For N = F_n + F_{n_k} + ⋯ + F_{n_1} (Zeckendorf, top term F_n), P_N(φ) = P_{F_n}(φ)·∏_{i=1}^{k}P_{F_{n_i}}(φ, ε_i) (eqs. (28)–(29)).
  Here P_{F}(φ, ε) := ∏_{r=1}^{F}2|sin π(rφ ± ε/F)| is a shifted product, and every shift satisfies ε_i ∈ (−0.19, 0.3)
  (eqs. (30)–(32)).
- ε ↦ log P_{q_k}(φ, ε) is concave on zero-free intervals (eq. (46)), so P_{q_k}(φ, ε) ≥ min{P(−0.19), P(0.3)} for all k ≥ 0 and
  ε ∈ [−0.19, 0.3] (eq. (47)), where P is the computable minorant (49).
- In the proof of (54) Hauke computes min{P(−0.19), P(0.3)} ≈ 1.13 and concludes that every non-top factor is > 1. The proof in fact
  gives ≥ ρ_H := min{P(−0.19), P(0.3)} ≈ 1.13.
- Theorem 2(ii) there: min_{N≥1}P_N(φ) = P_1(φ) ≈ 1.864, so the top factor P_{F_n}(φ) ≥ 1.864.

Hence P_N(φ) ≥ 1.864·ρ_H^{z(N)−1} ≥ ρ_H^{z(N)}, which is (H) with ρ = ρ_H. (Hauke handles N < 21 by direct computation. For
those N, (H) is a finite check; numerically P_ℓ^{1/z(ℓ)} ≥ 1.864 for all ℓ ≤ 3·10^5.) There is a partly independent route through
Grepstad–Kaltenböck–Neumüller (Proc. AMS 147 (2019) 4863–4876), proof of their Lemma 2.3. There the ratio of shifted to unshifted
factor is ≥ g(p_j) + O(φ^{−n_j/5}) with g(x) = (1+x)(1 − (1+2x)²/7) ≥ 0.462 on [−φ^{−2}, φ^{−1}], while P_{F_n}(φ) → 2.407. So the
factors for large digits are ≥ 1.11 − o(1). Take S with all factors ≥ 1.1 for digit indices ≥ S. Every factor is ≥ K_1 > 0
(Mestel–Verschueren, GKN Lemma 2.2), and at most S/2 digits have index < S. So P_N ≥ K_1^{S/2}·1.1^{z(N)−S/2} ≥ 1.05^{z(N)} once
z(N) ≥ Z_0. For z(N) < Z_0 use Hauke's min P_N = P_1 = 1.864. Together this gives (H) with the ineffective
ρ = min(1.05, 1.864^{1/Z_0}) > 1.

**Conclusion.** With the cited estimate, I_1(y) ≥ ρ_H^{z(q−1)}, and along q = F_m, I_1(y) ≥ ρ_H^{⌊m/2⌋} → ∞ (ρ_H ≈ 1.13), i.e.
at least of order q^{log ρ_H/(2 log φ)} ≈ q^{0.13}. The configuration has D/Δ = 1 in the AN hypotheses, so **no bound I_τ ≤ C_τ(D/Δ)^{A_τ} without mutual separation can hold in
ℂ**: the AN Key Lemma does not extend verbatim. Upper bound (cited): splitting q−1 into its Zeckendorf digits gives
I_1 ≤ ∏_iP_{F_{m_i}}(α) ≤ (sup_mP_{F_m}(α))^{z(q−1)}. Here sup_m P_{F_m} < ∞ because P_{F_m}(φ) → 2.407 (Mestel–Verschueren,
quoted as GKN Thm 2.1), so the growth is at most polynomial in q.

**Numerics (evidence only; `code_blind/test_L5.py`, `test_L5_digits.py`, `test_L5_factors.py`).** Fractional parts are computed exactly mod 2^64, and the
composition DP is exact.
- Identity vs the exact I_1 DP: agreement 1e−11 for q ≤ 299.
- min_{ℓ≤3·10^5}P_ℓ = P_1 = 1.86406, and min_{ℓ≤3·10^5}P_ℓ^{1/z(ℓ)} = P_1, so (H) holds numerically with ρ = 1.864 in that range.
- Hauke's block structure, checked directly (`test_L5_factors.py`): split P_N into consecutive blocks of the Zeckendorf digit
  lengths, top digit first. Over all N ≤ 3·10^5 (about 3·10^5 non-top blocks), every non-top block factor is ≥ 1.351, and every
  top block is ≥ P_1 = 1.864. This is consistent with the cited uniform minorant ≈ 1.13.
- Up to N = 1.5·10^5 the optimal composition of F_m − 1 is exactly its set of Zeckendorf digits, so
  f(F_m − 1) = ∏P_{F_{m−1−2i}} ≈ 2.407^{m/2}. The ratio log f(F_m−1)/log F_m lies in [0.90, 0.91] for 10 ≤ m ≤ 25 and tends to
  log 2.407/(2 log φ) ≈ 0.913. For example f(F_25 − 1) = f(121392) ≈ 41735, with 12 parts.
- max_{N<F_m}f(N) is attained at N = F_m − 1.
- f(N) ≤ ∏(Zeckendorf digit products) for all N ≤ 6·10^4, with equality for about 8.5% of N.

So I_1(y) ≈ q^{0.91} along q = F_m.

*Elementary remark (rigorous, finite).* Already at q = 3, I_1(y) = min(P_2, P_1²) = P_2(α) = |2 sin πα|·|2 sin 2πα| = 2.5183… > 2,
which exceeds the AN constant 2/τ²·(D/Δ)^κ = 2. So even the constant fails in ℂ, before the growth question arises.

---

## 6. Role of the unseparated point y_q, and directions of the inequalities

- **y_q.** In (R1), y_q = x is an arbitrary point of K, so it is not separated (as in [AN], where no lower bound is imposed for
  |x_q − x_0|).
  - L2 needs only |y_q − p| ≥ d* (true since x ∈ K) and |y_q − y_0| ≤ diam K. The real image t_q may be arbitrarily close to t_0,
    which the AN Key Lemma allows.
  - In L3, y_q can squeeze the Voronoi cell of y_0 on one side and can sit near any candidate pole. Lemma V handles both: it uses the
    side of y_0 whose neighbour is a separated point, and it spends one of the two excluded arcs on y_q. This is why q ≥ 2 is needed:
    for q = 1 there is no separated point at all.
  - In L5 the issue is not y_q but the lack of mutual separation of y_1,…,y_{q−1} (their separation is ≍ 1/q while D = Δ = 1).
- **Directions under the Möbius map.** I_τ(y) ≤ [max_𝐧∏(|y_i−p|/|y_0−p|)^{e_i}]·I_τ(φ(y)), and the factor is ≤ 1 exactly when y_0 is the
  farthest of the y_i from p. For the real ratio, |t_i − t_0| = |A||y_i−y_0|/(|y_i−p||y_0−p|):
  - its upper bound uses lower bounds on |y_i − p| (d* in L2, Δ/8 in L3, √(4r²−D²) in L3(ii));
  - its lower bound uses |y_i − p| ≤ 2r;
  - the factor |y_0 − p| cancels in D′/Δ′.

## 7. Issues found (false as written / corrections) and dependencies

1. **L3(a) is false as written for q = 1.** The Δ-hypothesis is vacuous there, and both bounds drop below I_τ = 1/τ when Δ is large.
   Corrected statement: assume q ≥ 2 (equivalently Δ ≤ min(D, 2r)). The task's paraphrase of [AN] Lemma 2 likewise drops [AN]'s
   proviso D ≥ Δ > 0.
2. **L3 constants are not sharp (not an error).** The claimed (2.6/τ²)(50πr²/Δ²)^κ and (2.6/τ²)(17πD²/Δ²)^κ follow from the proved
   (2/τ²)(32r²/Δ²)^κ and (2/τ²)(√65·D²/Δ²)^κ. Likewise L3(b) holds with (2n/τ²)[65^{1/4}diam K·e^{nG(δ)}/(τδ)]^{2κ}.
3. **L4(2) exponent is not sharp (not an error).** It can be lowered to (1+|a|)/(1−|a|) = 1/τ_a. For a = 0 the bound is attained.
4. **L1(b): a superfluous hypothesis.** φ(S∖{p}) ⊂ ℝ is not needed for the inequality, only for applying the real Key Lemma. The
   general principle is: y_0 farthest from p ⟹ I_τ(y) ≤ I_τ(φ(y)).
5. **L5 conventions.** For q = 1 the formula needs the empty composition, f(0) = 1. The boundedness question is answered "unbounded".
   This rests on the cited computer-assisted bound of Hauke (per-digit factor ≥ min{P(−0.19), P(0.3)} ≈ 1.13, from the proof of
   (54) in arXiv:2111.12974, and min_N P_N(φ) = P_1(φ), Thm 2(ii) there). The reduction from it is proved here (Lemma Z,
   Proposition 5.1). An alternative route uses GKN 2019 (Lemma 2.2, Lemmas 4.1–4.2 and the proof of Lemma 2.3) together with
   Hauke's min_N P_N = P_1, with ineffective constants.
6. **Cited, not re-proved.**
   - [AN] Lemma 2, the real Key Lemma (as permitted).
   - Carleson–Totik (Acta Sci. Math. 70 (2004), pp. 562–563, as cited by [AN]) for "uniformly perfect E ⊂ ℝ ⟹ G_E(δ) = O(δ^β)".
     It is used only for the uniformly-perfect-Cantor part of L3(b), via the Möbius transfer Lemma H, which is proved here.
   - Hauke / GKN / Mestel–Verschueren for L5's unboundedness and its polynomial upper bound.

   Everything else (R1, R2 in ℂ, L1, L2, Lemma G for arcs, L3, L4, the L5 identity, Lemma Z, Proposition 5.1) is proved above.
7. **No comparison with the written proof.** This task forbids reading `constructor_A.md`, so the comparison step of the blind
   reconstruction protocol is left to the coordinator. The verdicts above are on the claims as stated in `blind_statements.md`.
