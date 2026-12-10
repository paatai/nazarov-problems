# Hostile audit C — constructor C (third pass), uncentered-maximal-dimension (N029)

Curated by Paata Ivanisvili.

**Status: FINAL (2026-12-10).**
- Audited: `constructor_C.md` (191 lines, md5 `0d5a9221ccb4bf96434c02b44c407f9e`, re-checked at the end of the audit) and `code_C/` (`README.md`, `mc_rho.py`, `run_mc.py`, `mc_results.txt`).
- Context read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md`, and the paper (`paper/uncentered-maximal-dimension/main.tex`, version 2). From the paper: Definition `def:fpl`, Problem `prob:fpl`, Lemma `lem:levelset`, Remark `rem:indicator`, Theorems A–G (CE, D, E, F, G in full), the two Trotter subsections, the definition of C_n(λ), and Problem 3 of the problem list.
- Not read: `blind_statements_C.md`, `code_blind_C/`, and the other hostile audits (only the header of `audit_hostile_B.md`, for the format).
- No git write command was run. Written: this file and `code_hostile_C/` (independent code and outputs; every file < 10 kB). Third-party sources were kept in `/tmp`.

## 0. Bottom line

- **No FATAL or SERIOUS finding.** There are three MINOR findings, each with an exact fix in §3:
  - F1a and F1b, in Proposition C5 (one missing line, one definitional sentence);
  - F2, one inaccurate sentence in the comparison remarks after Corollary C4.
- **Verdicts.**
  - C0, C1, C2 and C3 are VALID.
  - C4 is VALID WITH FIXES. The statement and proof are correct; F2 concerns a comparison remark only.
  - C5 is VALID WITH FIXES (F1a, F1b).
- **What is established.** Let κ_n = ∫₀¹ n u^{n−1}/(1+u) du > 1/2 and γ_n(λ) = λⁿ∫₀^{1/λ} n u^{n−1}/(1+u) du > λ/(1+λ). Then:
  1. **Cover constant.** C^cov_n ≤ 1/κ_n < 2 for every n. This answers the first question of the paper's Problem `prob:fpl` (is C^cov_n bounded independently of n?): yes. It also gives C^cov_2 ≤ 1.629445.
  2. **Level-set inequality.** For every centrally symmetric convex body K, every n and every λ ∈ (0,1]: ∫_{M_λf>t} f ≤ t|{M_λf>t}|/γ_n(λ).
  3. **L^p bounds.** Hence c_K(n,p,λ) ≥ γ_n(λ)p/(p−1). For λ = 1 this means:
     - for 1 < p < 2, ε*_K(n,p,1) is bounded below independently of n, for cubes and balls alike;
     - at p = 2, ε*_K(n,2,1) ≥ 1/(5(n+1)), so the decay is at most polynomial;
     - for fixed p > 2 nothing new is obtained for large n.
- **What stays open.** IJN's question (a) remains open for p > 2. The true order of ε* for p ≤ 2 is also open.
- **Novelty.** C1, C2, C3 and C4 are NEW AS FAR AS WE CAN TELL (searches in §6). The device is elementary; we cannot exclude that it is folklore.

## 1. Verdict table

| Claim (`constructor_C.md`) | Verdict | Notes |
|---|---|---|
| §0 constants: κ_1…κ_4 closed forms; 1/2 + 1/(4(n+1)) ≤ κ_n ≤ 1/2 + 1/(n+1); 1/κ_n < 2 | VALID | Re-derived; also checked to 30 digits (`consistency.txt`). |
| Lemma C0: measurability, Tonelli, ∫ρ_U = \|U\|, ∫gρ_U = ∫_U⟨g⟩_{B(c)}dc | VALID | §2.1 |
| Theorem C1: ρ_U ≥ κ_n on U, equality at the centre of a cube | VALID | §2.2: (P), s*, (L), the substitution, s* = ∞, and the equality cases. |
| Corollary C2: Whitney discretisation; C^cov_n ≤ 1/κ_n | VALID | §2.4; also built literally in code (§5). |
| Theorem C3: level-set inequality with γ_n(λ), every K, λ ∈ (0,1] | VALID | §2.3; γ_n(λ) is sharp for this transport for every λ and K (O1). |
| Corollary C4: L^p and indicator bounds | VALID WITH FIXES | Proof correct (§2.5). F2: one comparison sentence. |
| Proposition C5: ρ = κ_n on a cube minus 2n unit cells | VALID WITH FIXES | F1a (s* = s0 exactly), F1b (definition of V). |
| Remarks after C1 and C2; §5 side remark (Trotter); §6 numerics; §7 open items; §8 pointers | no error found | W1 (wording, optional). §7.3 is correct: C4(b) does not bound Lerner's local C_n(λ). |

## 2. The attack, claim by claim

Notation:
- U ⊊ ℝⁿ is open and δ = dist_∞(·, ℝⁿ∖U), extended by 0 off U.
- B(c) = c + δ(c)[−1,1]ⁿ.
- ρ_U(y) = ∫_U 1_{B(c)}(y)|B(c)|^{−1} dc.

### 2.1 Lemma C0 — VALID

- **Measurability.** The set {(c,y) ∈ U×ℝⁿ : |y−c|_∞ ≤ δ(c)} is relatively closed in U×ℝⁿ, because δ is continuous. Also (c,y) ↦ |B(c)|^{−1} = (2δ(c))^{−n} is continuous on U×ℝⁿ. So the integrand is Borel and non-negative.
- **Tonelli.** Tonelli gives ∫ g ρ_U = ∫_U ⟨g⟩_{B(c)} dc for every Borel g ≥ 0.
- **Mass and support.** g ≡ 1 gives ∫ρ_U = |U|. Also supp ρ_U ⊂ Ū, since B(c) ⊂ Ū.
- **Edge cases.** None arise. U ≠ ℝⁿ makes δ finite. The case |U| = ∞ only makes both sides infinite.

### 2.2 Theorem C1 — VALID

**Formula (P).** For the cone probability measure σ on ∂K_∞ (with K_∞ = [−1,1]ⁿ), ∫h = n2ⁿ∫_{∂K_∞}∫₀^∞ h(y+sθ)s^{n−1} ds dσ(θ).
- Check on the cone sets {y + sθ : a < s ≤ b, θ ∈ A}: both sides equal (bⁿ − aⁿ)2ⁿσ(A).
- These sets form a π-system generating the Borel sets of ℝⁿ∖{y}, because (s,θ) ↦ y + sθ is a homeomorphism (0,∞)×∂K_∞ → ℝⁿ∖{y}.
- Dynkin's π–λ theorem and monotone convergence then give (P) for every Borel h ≥ 0.
- The same proof holds for ‖·‖_K and its cone measure, which is what C3 uses.

**The function g and s\*.**
- On the ray, ‖y − (y+sθ)‖_∞ = s, so the integrand is 1[s ≤ δ(y+sθ)]·n s^{n−1}δ(y+sθ)^{−n}.
- g(s) = δ(y+sθ) − s is continuous and non-increasing, because δ is 1-Lipschitz and |θ|_∞ = 1. Also g(0) = δ(y) > 0.
- Hence {s : s ≤ δ(y+sθ)} = {g ≥ 0} = [0, s*], with g(s*) = 0 when s* < ∞ (by continuity).
- No measurability of θ ↦ s*(θ) is needed. Tonelli applies to the original integrand, and the lower bound is applied ray by ray.

**Inequality (L) and the substitution.**
- For 0 ≤ s ≤ s* < ∞, (L) is δ(y+sθ) ≤ δ(y+s*θ) + (s*−s) = 2s* − s. This uses only the Lipschitz property.
- The ray integral is therefore ≥ ∫₀^{s*} n s^{n−1}(2s*−s)^{−n} ds = ∫₀¹ n t^{n−1}(2−t)^{−n} dt.
- With u = t/(2−t) we have t = 2u/(1+u), dt = 2(1+u)^{−2}du and 2 − t = 2/(1+u). Then t^{n−1}(2−t)^{−n}dt = u^{n−1}(1+u)^{−1}du, with u running over [0,1]. This gives κ_n. ✓

**The case s\* = ∞.** Here δ(y+sθ) ≤ δ(y) + s, so the ray integral is ≥ ∫₀^∞ n s^{n−1}(δ(y)+s)^{−n} ds = ∞. ✓

**Equality cases, all re-derived.**
- Centre of (−1,1)ⁿ: δ(sθ) = 1 − s and s* = 1/2, so (L) holds with equality on every ray.
- Remark (ii): for U = ℝⁿ∖{±re_i}, δ(sθ) = r − s for s ≤ r/2, and s* = r/2 exactly. Beyond r/2, δ(sθ) ≤ |sθ − re_i|_∞ < s for the i with θ_i = ±1 (the sign chosen to match).
- Proposition C5: see §2.6.

### 2.3 Theorem C3 (λ ∈ (0,1], every symmetric K) — VALID

**(1) U = {M_λf > t} is open.**
- Take x ∈ U, and S = c + rK with x ∈ c + λrK and ⟨f⟩_S > t.
- Put S_ε = c + (r+ε)K. Then ⟨f⟩_{S_ε} → ⟨f⟩_S by dominated convergence (f ∈ L¹(S₁)).
- By Minkowski additivity of the convex body K, c + λ(r+ε)K = (c + λrK) + λεK ⊇ x + λεK.
- So M_λf > t on x + λεK for small ε. This step uses λ > 0.

**(2) The bodies S(c) are admissible.**
- For c ∈ U, δ_K(c) = dist_K(c, U^c) lies in (0,∞), because U is open and |U| < ∞ forces U ≠ ℝⁿ.
- The distance is attained at some z ∈ U^c, since U^c is closed and non-empty.
- Put S(c) = c + (δ_K(c)/λ)K. Its λ-dilate is c + δ_K(c)K, which contains z.
- Since z ∉ U, ⟨f⟩_{S(c)} ≤ M_λf(z) ≤ t.

**(3) Averaging.** Tonelli, as in C0, gives ∫ f ρ = ∫_U ⟨f⟩_{S(c)} dc ≤ t|U|.

**(4) The rays.**
- Put c = y + sθ with θ ∈ ∂K. Symmetry of K gives ‖y − c‖_K = s. So y ∈ S(c) iff λs ≤ δ_K(y+sθ).
- The ray integrand is nλⁿ s^{n−1}δ_K^{−n}.
- Here g(s) = δ_K(y+sθ) − λs is not monotone for λ < 1, and the support of the integrand can be larger than [0, s*]. Take s* to be the first exit, s* = inf{s : g(s) < 0}.
  - On [0, s*] we have g ≥ 0, and g(s*) = 0 if s* < ∞, by continuity.
  - (L) becomes δ_K(y+sθ) ≤ λs* + (s* − s) = (1+λ)s* − s.
  - Discarding the support beyond s* is harmless, because the integrand is non-negative.
- This gives ρ(y) ≥ nλⁿ∫₀¹ t^{n−1}(1+λ−t)^{−n} dt = γ_n(λ).
- The equality with λⁿ∫₀^{1/λ} n u^{n−1}/(1+u) du follows from u = t/(1+λ−t). Both forms agree to 30 digits on a grid.
- When s* = ∞ the ray integral diverges, as in C1.

**Properties of γ_n(λ).**
- γ_n(λ) > λ/(1+λ), since 1/(1+u) > 1/(1+1/λ) on [0,1/λ).
- γ_n(λ) is increasing in λ and γ_n(λ) ≤ κ_n (grid check, no violations).
- The quoted values γ_2(1/2) = 0.4507, γ_10(1/2) = 0.3562 and γ_100(1/2) = 0.3356 are correct.

**Finiteness.** If ∫_U f were infinite, then ∫fρ ≥ γ∫_U f = ∞, contradicting ∫fρ ≤ t|U| < ∞. So the conclusion is never ∞ ≤ ∞.

**(O1) Sharpness.**
- For U = int K and y = 0, δ_K(sθ) = 1 − s, the support is exactly [0, 1/(1+λ)], and (L) holds with equality.
- So ρ(0) = γ_n(λ) for every λ and every K. The constant γ_n(λ) cannot be improved for this transport.
- My code confirms this for the cube at λ = 1, 1/2 and 1/4.

### 2.4 Corollary C2 — VALID

**Countability, disjointness and coverage of U.**
- A dyadic cube P is *good* if P̄ ⊂ U and ℓ(P) ≤ ε·dist_∞(P̄, U^c).
- For x ∈ U, the small dyadic cubes containing x are good, since dist(P̄, U^c) → δ(x) > 0.
- Good cubes containing x have ℓ ≤ εδ(x), so the largest good cube P_x in the dyadic chain of x exists.
- Goodness need not be monotone along the chain, but "largest" is well defined. Two largest good cubes are nested or disjoint, so they are equal or disjoint.
- So the P_j are countable, pairwise disjoint, and their union is U.

**Radius bound.** r_j = ℓ(P_j)/2 ≤ (ε/2)·dist(P̄_j, U^c) ≤ (ε/2)δ(p_j).

**Q_j ⊄ U.** Q_j = B̄_∞(p_j, δ(p_j) + 2r_j) contains a point of U^c nearest to p_j.

**Coverage.**
- For c ∈ P_j, |c − p_j|_∞ ≤ r_j and δ(c) ≤ δ(p_j) + r_j, so B(c) ⊂ Q_j.
- Hence Σ_jλ_j1_{Q_j}(y) ≥ κ_n^{−1}Σ_j∫_{P_j}1_{B(c)}(y)|B(c)|^{−1}dc = ρ_U(y)/κ_n ≥ 1 on U.

**Mass.**
- δ(c) ≥ δ(p_j) − r_j on P_j, so |Q_j|/|B(c)| ≤ ((δ_j + 2r_j)/(δ_j − r_j))ⁿ ≤ ((1+ε)/(1−ε/2))ⁿ, using r_j ≤ (ε/2)δ_j.
- Hence Σ_jλ_j|Q_j| ≤ ((1+ε)/(1−ε/2))ⁿ|U|/κ_n.

**The limit ε → 0.** Given η > 0, take ε small enough that ((1+ε)/(1−ε/2))ⁿ/κ_n ≤ 1/κ_n + η. This is exactly the form of Definition `def:fpl`, which allows η > 0. Remark (iii) of C2 says so correctly.

**Voxel sets.**
- Take U = int V. Then |V ∖ int V| = 0, since the boundary lies in finitely many hyperplanes. So "≥ 1 on U" means "≥ 1 a.e. on V".
- Q_j ⊄ int V means Q_j ∈ 𝒬(V).
- Cubes that leave V are explicitly allowed: the paper says "The cubes need not lie in V".
- The Q_j are closed, axis-parallel, and carry weights λ_j > 0. V = ∅ is trivial.

**Values.**
- The quoted expansions 1.629445…, 1.725799…, 1.783343… and 1.821263… are correct truncations of 1/κ_n = 1.62944568, 1.72579963, 1.78334304, 1.82126394.
- The summary-table bounds "≤ 1.62945" and "≤ 1.72580" are correctly rounded up.

### 2.5 Corollary C4 — proof VALID; F2 in the comparison remarks

**(a) L^p bound.**
- For λ ≤ 1, M_λ ≤ M_1, and M_1 is bounded on L^p for p > 1. So |{M_λf > t}| < ∞ and C3 applies at every level t.
- M_λf ≥ M_0f ≥ f a.e., by Lebesgue differentiation for the dilates of K.
- `lem:levelset` with C = 1/γ_n(λ) gives c_K(n,p,λ) ≥ γ_n(λ)p/(p−1). The layer-cake computation was redone: ∫p t^{p−1}|U_t| ≥ γ∫p t^{p−2}∫_{U_t}f ≥ γ∫f∫₀^f p t^{p−2} = γ p/(p−1)∫f^p.

**Consequences in (a).**
- ε*_K(n,p,1) > (p/(2(p−1)))^{1/p} − 1 for 1 < p < 2, using κ_n > 1/2.
- Positivity holds for p < 1/(1−κ_n), and 1/(1−κ_n) ≥ 2 + 2/(2n+1). This follows from κ_n ≥ 1/2 + 1/(4(n+1)); it was also checked numerically for n < 60 and n ∈ {100, 200, 400, 1000}.
- For general λ, positivity holds for p < 1/(1−γ_n(λ)), a range that contains (1, 1+λ).

**(b) Indicators.**
- At density points of E, M_λ1_E ≥ M_0 1_E = 1 > t. So for t < 1, |E ∖ U_t| = 0 and |E| ≤ t|U_t|/γ.
- Then R_p(1_E) ≥ ∫₀¹ p t^{p−1}max(1, γ/t) dt = 1 + γ^p/(p−1). ✓

**The comparison remarks.** All are correct except one sentence (F2, §3):
- the IJN comparison "in particular for 1 < p ≤ 2 − 2/B(n)";
- the improvement over Theorem D(c), via κ_n > 1/2 ≥ 2^{−n/2};
- the remark on balls;
- the remark on λ → 0 against Theorem G(a);
- the Theorem G(b) bullet (checked in §4).

### 2.6 Proposition C5 — VALID WITH FIXES

Put s0 = (r − 1/2)/2. The distance computations in the proof are right. On [0, s0], δ(y+sθ) = r − 1/2 − s exactly:
- the upper bound comes from the cell H_{i,±} that matches the coordinate with θ_i = ±1;
- the lower bound holds because every cell is at distance at least r − 1/2 − s in its own coordinate, and the outer boundary at distance at least m + 1/2 − s.

**Gap (F1a).** The proof stops at "δ(y+sθ) = r − 1/2 − s on [0, s0], so s*(θ) = s0". That yields only g(s0) = 0 and s* ≥ s0. Since g is merely non-increasing, g might vanish on an interval beyond s0. That would add positive mass and make ρ > κ_n. The missing line is the one given in F1a; it holds, so the equality ρ = κ_n is true.

**Numerical check.** At the centre, ρ = 0.613706 (n = 2, m = 5, r = 2) and 0.579442 (n = 3, m = 3, r = 2), equal to κ_2 and κ_3 to 10⁻¹⁴. Cartesian Monte Carlo gives 0.6195 ± 0.0066 and 0.5841 ± 0.0109.

**Side remark after C5.** "Filling 3 of the 4 holes and tiling the resulting annulus (Trotter's Theorem 2) gives C(V) ≤ 1 + 3/|V|" is correct.
- The interior is homeomorphic to an annulus, or to a disc if the remaining hole touches the outer boundary (r = m), where Theorem 1 applies.
- Trotter's tiles touch the boundary of the filled set, so they are ⊄ int V.
- The mass is |V| + 3.

### 2.7 Other parts of `constructor_C.md`

- §7, item 1: "1/κ_n = 2 − 1/n + O(1/n²)" is correct (n(2κ_n − 1) → 1/2).
- §7, item 2:
  - "the level-set route can never reach p ≥ 6.9·10⁴" is correct, since C ≥ 1 + 1.454·10⁻⁵ forces C/(C−1) ≤ 6.88·10⁴;
  - the slab asymptotics ρ ~ ½log(1/y_n) is correct;
  - the reason given for why the transport does not give (M2) is correct.
- §7, item 3: the coverage 2^{−n}κ_n at the corner for Lerner's local problem is re-derived (substitute m = t/2). So C4(b) does not improve the paper's local constant C_n(λ) (Theorem D(d)). The constructor says so, correctly.
- §5 lattice remark: (2ⁿ−1)Σ_{m≥1}(2m+1)^{−n} = 0.362599, 0.220170 and 0.140237 for n = 3, 4, 5, matching the quoted run minima.
- §6 table and `code_C/`: the scripts are correct for λ = 1. The polar code finds s* by bisection, which is legitimate because g is monotone at λ = 1. My independent code reproduces the qualitative picture (§5).

## 3. Required fixes (all minor, fully specified)

**F1a (C5, proof).** After "Hence δ(y + sθ) = (r − 1/2) − s on [0, (r−1/2)/2]", insert:

> For s > s0 := (r−1/2)/2, take i and the sign with θ_i = ±1. Then
> δ(y+sθ) ≤ dist_∞(y+sθ, H_{i,±}) = max(r − 1/2 − s, max_{j≠i}(s|θ_j| − 1/2)_+) < s,
> because r − 1/2 − s < s and (s|θ_j| − 1/2)_+ < s. So g < 0 on (s0, ∞), and s*(θ) = s0 exactly. The support of the ray integrand is [0, s0], and there δ = 2s0 − s.

**F1b (C5, statement).** Replace "let V = [0,L]ⁿ with the 2n unit cells H_{i,±} = … removed" with:

> let V be the union of the closed unit cells of [0,L]ⁿ other than the 2n cells H_{i,±} = … (so V is a voxel set and int V = (0,L)ⁿ ∖ ∪_{i,±} H_{i,±}); the condition m ≥ r makes these cells lie in [0,L]ⁿ.

**F2 (comparison remarks after C4, line 121).** Replace "For p ≥ 2 and large n it is trivial, and IJN's bound remains the only one for general f." with:

> At p = 2 it gives c_K(n,2,1) ≥ 2κ_n ≥ 1 + 1/(2(n+1)), so ε*_K(n,2,1) ≥ 1/(5(n+1)) for every K: at p = 2 the decay is at most polynomial. It beats IJN's 1 + 1/((p−1)B(n)) exactly when p < (1 − 1/B(n))/(1 − κ_n); for cubes (B(n) ≥ 2ⁿ) this includes p = 2 for every n ≥ 3 (2κ_3 − 1 = 0.159 > 1/8, and 1/(2(n+1)) > 2^{−n} for n ≥ 4) and, e.g., p < 2.08 at n = 3 and p < 2.10 at n = 10. For each fixed p > 2 it is trivial once 1/(1−κ_n) ≤ p, i.e. for all large n, and there IJN's bound remains the only one for general f.

The arithmetic behind F2:
- ε* ≥ √(1+x) − 1 = x/(1+√(1+x)) ≥ x/2.12, with x = 1/(2(n+1)) ≤ 1/4.
- The thresholds (1−2^{−n})/(1−κ_n) are 2.0806 (n = 3), 2.1483 (n = 5), 2.1027 (n = 10) and 2.0512 (n = 20).
- They are listed in `consistency.txt`.

**W1 (optional wording, Remark (ii) after C1).** "even on sets that are a cube up to a null fraction" → "even on sets that are a cube up to a fraction 2n/Lⁿ → 0 of its volume".

## 4. Consistency (task 2) — all pass

**Theorem CE.**
- (b)–(c) give C^cov_n ≥ 1 + 1.454·10⁻⁵. C2 gives C^cov_n ≤ 1/κ_n ∈ [1.4427, 2).
- (d) says the level-set constant for cubes is ≥ 1 + 1.454·10⁻⁵. C3 gives at most 1/κ_n.
- (e) says the restricted constant is < 1. C4(b) gives κ_n < 1.
- **No conflict.**

**Theorems A, D, E.**
- C4's κ_n p/(p−1) lies below every upper bound in the paper: p/(p−1) for cubes, and the slab limit (p+1)/(p−1).
- It improves Theorem D(b)–(c), where the constant 2^{n/2} becomes 1/κ_n.

**Theorem G(b), balls, p > n/(n−2).**
- Consistency requires γ_n(λ)p/(p−1) ≤ κ^G_n(λ)^p.
- The ratio is decreasing in p (since κ^G ≥ 1), so the worst case is p → n/(n−2), where it reads γ_n(λ)·(n/2) ≤ κ^G_n(λ)^{n/(n−2)}.
- On the grid n ∈ {3, 4, 5, 6, 8, 10, 20, 50, 100, 200}, with 60 log-spaced λ ∈ [10⁻⁴, 1], the maximum of the left side over the right side is 0.198, at n = 3, λ ≈ 0.287. **No conflict.**

**The centred failure for balls (λ = 0).**
- At λ = 0, f = min(1,|x|^{2−n}) is a fixed point. Its level-set ratio ∫_{f>t}f/(t|{f>t}|) → n/2 as t → 0.
- So no λ-uniform dimension-free level-set constant exists for balls. For λ > 0 the same family gives the lower bound (n/2)κ^G_n(λ)^{−n/(n−2)}.
- C3's constant 1/γ_n(λ) ~ (n−1)/(nλ) blows up as λ → 0 and stays above that lower bound at every grid point, for example 1.4955 against 668 at n = 3, λ = 10⁻³.
- C4's range p < 1/(1−γ_n(λ)) shrinks to (1, 1 + O(λ)), below n/(n−2), as λ → 0.
- **No conflict.**

**Lerner's local constant.**
- The paper's C_n(λ) is local (E ⊂ Q_0, M_{Q_0}). C4(b) is global and does not bound C_n(λ) from below (§2.7).
- Theorem CE(e) bounds C_n(λ) ≤ (1−9·10⁻⁶)/λ and is unaffected.

## 5. Numerics (independent code, `code_hostile_C/`)

All runs used one thread, at nice 10. The total was about 6 minutes. Everything here is evidence only.

**`rho_indep.py` and `run_rho.py`.**
- **Setup.**
  - δ is computed exactly for voxel sets in the ℓ∞ and Euclidean norms.
  - The polar estimator locates the support {s : λs ≤ δ(y+sθ)} on a 400-point grid and bisects every sign change. It does not assume monotonicity or (L).
  - It integrates nλⁿs^{n−1}δ^{−n} by composite Gauss–Legendre quadrature.
  - A Cartesian Monte Carlo over centres serves as a cross-check.
- **Cases.**
  - 2D: three random 18² sets (density 0.8), the C5 set (m = 5, r = 2), a 12² L-shape, and a 24² square with two unit holes at gap 6. Each in both norms, at λ ∈ {1, 1/2, 1/4}.
  - 3D: a random 7³ set (density 0.85) and the C5 set (m = 3, r = 2), at λ = 1.
- **Points.** The deepest cell centres, random points, near-boundary points, the 3 lowest of 60 cheaply screened candidates, and the C5 centre.
- **Results.**
  - Over all rays and points, the smallest ray integral equals γ_n(λ) to 1.5·10⁻¹⁴ in the ℓ∞ norm. In the Euclidean norm it is 10⁻⁸ to 4·10⁻⁶ above γ_n(λ), which is quadrature error.
  - No mean falls below γ_n(λ).
  - Worst-point means at λ = 1 in the ℓ∞ norm:

    | set | ray mean | Cartesian estimate |
    |---|---|---|
    | random sets | 0.6421–0.6601 | 0.651–0.663 |
    | L-shape | 0.6426 | 0.6573 |
    | two-hole square | 0.6648 | 0.6718 |
    | C5 centre, 2D | 0.613706 (= κ_2) | — |
    | random set, 3D | 0.626 | 0.643 |
    | C5 centre, 3D | 0.579442 (= κ_3) | — |

  - The ray means at the argmin sit below the Cartesian values by up to 2.4 standard errors. That is the expected downward bias of a minimum over noisy estimates.
  - At λ = 1/2 and 1/4, every worst-point mean exceeds γ_n(λ) by 0.02–0.16.
- **Earlier artifact.** A first version gave δ > 0 outside the computation box. At λ = 1/4 that produced false support. It was fixed (δ = 0 off the box); λ = 1 results were never affected.

**`whitney_check.py`.** This builds the C2 family literally: maximal good dyadic squares down to side 2⁻⁶, Q_j, and λ_j by 6×6 Gauss–Legendre quadrature. The sets were a 16² square with two holes and a notch (ε = 1/2 and 1/4) and a random 12² set (ε = 1/2).

| check | ε = 1/2 | ε = 1/4 |
|---|---|---|
| every Q_j meets U^c | yes | yes |
| minimum coverage, 3000 random points with δ ≥ 1/4 | 1.69 and 1.51 (two sets) | 1.34 |
| largest per-square mass factor | 3.77 (bound 6.52) | 2.64 (bound 3.33) |

Only squares of side > εd₀/(4(1+ε)) can matter at points with δ ≥ d₀, so truncating at side 2⁻⁶ is harmless there.

**`ratio2d.py` (cubes, n = 2).**
- **Method.** The lattice maximal operator M_h ≤ M (h = 3 subcells per unit, 32² support, padding 16) gives a lower bound for M inside the box. Outside it, the rigorous tail bound Mf ≥ ‖f‖₁/(N+r)² is used.
- **Test functions (11).**
  - indicators: the two-hole square, random sets of density 0.5, 0.8 and 0.95, a checkerboard, and Swiss cheese;
  - |x|_∞^{−a} for a = 0.5, 1 and 1.5;
  - two lognormal arrays.
- **Results.**
  - Every function satisfies R_p ≥ κ_2 p/(p−1) at p ∈ {1.2, 1.5, 1.8, 2, 3}, with a margin factor of at least 1.8. The closest case is the checkerboard at p = 3: 1.66 against 0.92.
  - For indicators, the valid one-sided check min_t t|{M_h1_E > t}|/|E| ≥ 0.667 > κ_2 = 0.614.
- **Discarded diagnostic.** Level-set ratios computed with M_h are not reported. They are not monotone under inner approximation: a first version gave spurious values of 1/t for the checkerboard and up to 1.65 near the singularity of |x|^{−1.5}. For |x|_∞^{−a} the true ratio is constant in t and at most 1, by homogeneity and U_1 ⊇ {f > (2−a)/2}.

**`consistency.py` (30 digits).** Checks the closed forms of κ_1…κ_5, all the κ_n bounds, the two γ formulas and the quoted values, monotonicity, the lattice corner sums, Theorem G(b), the fixed-point ratios, the p = 2 comparison, and the thresholds in F2.

## 6. Literature and novelty (task 3)

**Citation lists (OpenAlex `cites:` filter, complete scans).**
- **IJN** (DOI 10.1093/imrn/rnw106; W2277224243), 5 citing works. None gives a dimension-free lower bound for M_λ with λ > 0:
  - Ivanisvili–Zbarsky 2019 and Zbarsky 2019 (centred lower bounds and fixed points);
  - Pérez Lázaro 2020 (centred, real line);
  - Lerner 2026 (arXiv 2601.19272, the local constant C_n(λ));
  - an unrefereed 2017 preprint on Orlicz and grand Lebesgue spaces.
- **Lerner 2010** (J. Anal. Math. 112; W1970506216): 35 citing works, none relevant.
- **Grafakos–Kinnunen** (W2060369791): 31 citing works, all on forward estimates. These include an unrefereed 2026 preprint (arXiv 2609.07880) on a sharp covering theorem and Solyanik estimates for balls, which concerns upper bounds.
- **Smaller lists.**

  | cited work | citing works | what they are |
  |---|---|---|
  | Pan–Dong (arXiv 2210.00526) | 2 | 2022 preprints by one of the authors |
  | Zbarsky | 2 | — |
  | Ivanisvili–Zbarsky | 3 | — |
  | Lerner 2026 | 1 | a later preprint by the same author, arXiv 2603.09388 |
  | Pérez Lázaro 2020 | 1 | — |
  | Melas–Nikolidakis (local lower norm estimates for dyadic maximal operators) | 3 | the three centred lower-bound papers above |

- **Melas, Annals 2003** (W2350437989; 114 citing works) and **Aldaz, Annals 2011** (W2099451168; 49 citing works). I scanned titles for lower|reverse|Stein|Herz|rearrangement|level set|fixed point|dimension|uncentered, then read the abstracts of the possible hits:
  - Nie–Yan–Liu–Deng, Banach J. Math. Anal. 16 (2022): the best constant on weak L^p, a forward bound;
  - Pan 2022 (arXiv 2210.09649): the weak (1,1) constant on radial functions;
  - Pérez Lázaro, Mediterr. J. Math. 2022: growth of weak-type norms;
  - an unrefereed 2026 preprint (arXiv 2607.06041) on high-dimensional limits of operator norms.

  None is about lower bounds for ‖M_λf‖/‖f‖ or reverse level-set inequalities.

**Keyword searches** (OpenAlex search, the arXiv API with about 11 phrasings, and web searches) covered:
- dimension-free lower bounds for uncentered or almost-centred maximal operators;
- "reverse weak type" with dimension-free constants;
- the Herz inequality (Mf)* ≥ c f**, with rearrangements;
- Stein's L log L converse with dimension-free constants;
- the rising sun lemma in higher dimensions;
- averaging over the centres of maximal inscribed cubes or balls, "continuous Besicovitch", "Whitney-type averaging", and the adjoint of a Whitney-ball average;
- whether IJN's question has been answered.

Relevant findings:
- **Reverse inequalities with dimensional constants.**
  - Stein (1969/1970): constant 2^{−n} by Calderón–Zygmund.
  - Andersen–Young, Pacific J. Math. 1984: 2^{−n}.
  - Muckenhoupt, Pacific J. Math. 1985: a constant of order 300n.
  - Asekritova–Kruglyak–Maligranda–Persson, Studia Math. 124 (1997): the Stein and Herz inequalities for general weights, with a Besicovitch constant "only dependent on the dimension".
  - Lerner, Bull. LMS 2005: of order 3ⁿ.
  - Korenovskyy–Lerner–Stokolos 2005: the rectangle lemma.
- **Surveys.** The Deleaval–Guédon–Maurey survey and the Bourgain–Mirek–Stein–Wróbel survey treat upper bounds only.
- **An unrefereed October 2026 preprint** (arXiv 2610.10247) computes exact operator norms p′ (suprema, not infima) for semigroup maximal operators.
- **IJN's own text.** The exponential decay is "a direct consequence of our use of the Besicovitch covering lemma", and Lerner's one-dimensional argument "does not extend to high dimensions".
- **Lerner 2026.** The Calderón–Zygmund bound C_n(λ) ≥ 1/(2ⁿλ) is "the only classical lower bound".

**Novelty verdicts.**

| claim | verdict | content |
|---|---|---|
| C1 | NEW AS FAR AS WE CAN TELL | The coverage bound ρ_U ≥ κ_n for the continuous average of maximal centred cubes. |
| C2 | NEW AS FAR AS WE CAN TELL | Answers the paper's own Problem `prob:fpl`, first question. The best previous bound was 2^{n/2} (the paper's Theorem D). |
| C3 | NEW AS FAR AS WE CAN TELL | Dimension-free level-set inequality for M_λ, every K, every λ ∈ (0,1]. All reverse or level-set inequalities found have constants 2^{−n}, 3^{−n}, 1/(300n) or Besicovitch-dependent ones. |
| C4 | NEW AS FAR AS WE CAN TELL | Partially answers IJN question (a): no decay for p < 2 at λ = 1, at most polynomial decay at p = 2, for every K including balls. Gives an explicit λ-dependence, ε*(n,p,λ) ≥ (λp/((1+λ)(p−1)))^{1/p} − 1 for p < 1+λ, relevant to IJN's remark that their λ-dependence is qualitative. Question (a) stays open for p > 2. |

**Caveat.** The argument is short and elementary. A dimension-free reverse weak-type inequality may exist in some source we did not reach, for example under an ergodic or "maximal ergodic" name, or in older Russian literature.

## 7. Optional additions (not required for validity)

- **(O1)** State the sharpness of γ_n(λ) for the transport at the centre of int K, for every λ and K (§2.3).
- **(O2)** Two consequences of C3, with dimension-free constants that do not appear in the sources found. Write γ = γ_n(λ).
  - **Stein-type:** |{M_λf > t}| ≥ (γ/t)∫_{f>t} f. This holds because {f > t} ⊂ U_t a.e.
  - **Herz-type:** (M_λf)*(s) ≥ (γ/(1+γ)) f**(s). If |U_τ| ≤ s, then s f**(s) ≤ τs + ∫(f−τ)₊ ≤ τs + ∫_{U_τ}f ≤ τs(1 + 1/γ); now let τ ↓ (M_λf)*(s).
- **(O3)** The p = 2 statement in F2.
