# Constructor B (second pass) — uncentered-maximal-dimension (N029): the fractional tiling lemma (FPL)

Target: (FPL_{n,C}) — every voxel set V ⊂ ℝⁿ is C-coverable: for every η > 0 there are closed cubes Q_i ⊄ int V and λ_i > 0
with Σλ_i 1_{Q_i} ≥ 1 a.e. on V and Σλ_i|Q_i| ≤ (C+η)|V|. Under (FPL_{n,1}) constructor A's Thm 3.3 gives
ε*_cube(n,p,1) = (p/(p−1))^{1/p} − 1. Code and outputs: `code_B/` (index in `code_B/README.md`). Time stamps UTC, 2026-12-09.

## Summary

1. **(FPL_{2,1}) is false** [proved, computer-assisted; NEW AS FAR AS WE CAN TELL]. Let V_* = [0,128]² minus the two open unit
   squares (55,56)×(63,64) and (72,73)×(63,64) (a 128 × 128 voxel square with two unit holes at distance 16; |V_*| = 16382).
   There is an explicit density w on the cells of V_* (integers / 2^20, file `code_B/cert_inside_L128_g16_h1.txt`) with
   ∫_Q w ≤ |Q| for **every** closed square Q ⊂ V_* touching ∂V_* (real corner, real side) and
   ∫ w = 8590395169/524288 = |V_*| + 2.8785. Hence every measure partition of V_* by such squares is impossible, and V_* is not
   1-coverable (Thm B5). Exact parts: the integer certificate and an exhaustive integer-arithmetic check, made finite by the
   breakpoint lemma B3; no LP output is trusted. `code_B/verify_certificate.py` re-runs the check from the text file in seconds.
2. **Structure** [proved; NEW AS FAR AS WE CAN TELL]:
   - Lemma B1: in the limit η → 0 crossing cubes give nothing, so 1-coverability equals an exact measure partition by cubes inside
     V̄ touching ∂V.
   - Lemma B3: the continuum dual check for piecewise-constant w is finite (lattice-corner squares, quadratic in the side).
   - Lemma B6: certificates tensorize.
   - Lemma B7: obstructions pass to tall prisms one dimension up, by slicing.
   - Lemma B8: a crossing certificate is literally a counterexample to the level-set inequality.
   - Lemma B9: crossing certificates exist whenever the measure-valued crossing problem has value > 1, in particular whenever an
     inside certificate exists.
3. **All dimensions n ≥ 2** [proved, given Thm B5]:
   - (FPL_{n,1}) fails for V_* × [0,R_1] × ⋯ × [0,R_{n−2}] with R_1 > 256 and R_{k+1} > 2R_k (Lemma B7 iterated).
   - It also fails for V_* × [0,R]^{n−2} with R > 1.5·10⁶ (n−2) (Lemma B6).
   - In ℝ³ it also fails for a **polycube ball** S = V_* × [0,385] ∪ [0,128]² × [385,386]; this is the fractional form of
     Trotter's Thm 6.
   - **The level-set inequality LSA_1, ∫_{Mf>t} f ≤ t|{Mf>t}|, is false for the uncentered cube maximal function in every
     dimension n ≥ 2** (Cor. B10). So constructor A's route Thm 3.3 with C = 1 is blocked.
   - The target value ε*_cube = (p/(p−1))^{1/p} − 1 itself is **not** refuted.
4. **Explicit counterexample to the level-set inequality** [proved, computer-assisted; NEW AS FAR AS WE CAN TELL]. The file
   `code_B/cert_cross_L128_g16_h1.txt` gives f = w_int/2^20 on the cells of V_*, with 0 ≤ f ≤ 1.3324 and f = 0 off V_*.
   - Every closed square Q ⊄ int V_* has ∫_Q f ≤ |Q|. This is verified exactly for all real squares, including those crossing a
     hole or the outer boundary.
   - ∫ f = 17178021817/1048576 = |V_*| + 0.2382.
   - Hence {Mf > 1} ⊂ int V_* and ∫_{Mf>1} f ≥ |{Mf>1}| + 0.2382 (Lemma B8), for the uncentered square maximal function. The LSA
     ratio at t = 1 is ≥ 1 + 1.454·10⁻⁵.
   - Lemma B6 carries the counterexample to every ℝⁿ, n ≥ 2.
5. **Where the obstruction lives** [numerical; lattice LP, interior point, no crossover].
   - Two-hole sets V(L,g,h) have exact lattice fractional partitions when the holes are not small relative to the gap
     (g ≤ 8h), or the outer square is small (L ≤ 72 for g = 12; L ≤ 80 for g = 16).
   - The lattice excess appears only for h/g ≤ 1/12, once L passes a threshold that drops as h/g drops (about 6–6.7 gaps at
     h/g = 1/12, at most 4 gaps at h/g = 1/32). At fixed g it is non-decreasing in L.
   - The continuum relaxation keeps 2.886 of the 3.5 lattice cells on V_*, and 0.697 of 1.4 on V(96,12,1); a second exact
     certificate is `cert_inside_L96_g12_h1.txt`, margin 0.692. It removes the lattice excess entirely on V(80,12,1), a negative
     control: a lattice excess alone proves nothing.
   - Both certificates live on Trotter's fault lines: their large values sit on the row through both holes and the columns
     through each hole.
6. **Goal 1 (positive result): (FPL_{n,2^{n/2}}), so C = 2 in the plane** [proved; NEW AS FAR AS WE CAN TELL] (Prop. B12).
   - Every open U ⊂ ℝⁿ of finite measure has a cover by cubes ⊄ U of total measure ≤ 2^{n/2}|U|. The proof takes maximal
     dyadic cubes of density ≥ 2^{−n/2} and enlarges the ones inside U just enough to reach U^c.
   - Hence LSA_{2^{n/2}} holds and c_cube(n,p) ≥ p/((p−1)2^{n/2}). In the plane, ε*_cube(2,p,1) ≥ (p/(2(p−1)))^{1/p} − 1 > 0
     for 1 < p < 2.
   - This improves the classical dyadic constant 2ⁿ (4 in the plane), and beats IJN's Besicovitch bound at least for
     p < 1 + 2^{−n/2}.
   - No C < 2 in the plane, and no exact partition theorem for a new class (two-hole data only, §6).
   - The dimension-free question (FPL_{n,C}) with C independent of n remains open: tensorization only shows
     C_LSA(n) ≥ C_LSA(2) > 1, non-decreasing in n, against the upper bound 2^{n/2}.
7. **Restricted version also fails** [proved, computer-assisted; NEW AS FAR AS WE CAN TELL]. For every n ≥ 2 and every
   t ∈ (0, 3/4] there is a bounded E with |{M1_E > t}| < |E|/t (Cor. B11, homogenising the flat crossing certificate). So even
   the indicator inequality |{M1_E > t}| ≥ |E|/t, which the audit listed as unknown, is false. For Lerner's local constant
   C_n(λ) this gives C_n(λ) < 1/λ = C_1(λ) for n ≥ 2 and λ ≤ 3/4. In the other direction, Prop. B12 gives
   C_n(λ) ≥ 1/(2^{n/2}λ), improving the classical Calderón–Zygmund value 1/(2ⁿλ).
8. **Smallest missing lemma** (§7). A dimension-free covering constant: there is an absolute C < ∞ such that every bounded open
   U ⊂ ℝⁿ has a fractional cover by cubes not contained in U with mass ≤ C|U|. This gives a dimension-free
   ε*_cube(n,p,1) ≥ (p/((p−1)C))^{1/p} − 1 for p < C/(C−1). C = 1 is now excluded in every n ≥ 2, and C = 2^{n/2} is proved
   (Prop. B12).

## 1. Setting

Cubes are closed and axis-parallel. For a bounded open U ⊂ ℝⁿ with |∂U| = 0 (true for U = int V, V a voxel set):
- 𝒬_cr(U) = {Q : Q ⊄ U} (the task's family; cubes may cross ∂U);
- 𝒬_in(U) = {Q ⊂ Ū : Q ∩ ∂U ≠ ∅} ⊂ 𝒬_cr(U).

For a finite Borel measure μ on a family of cubes, cov_μ(x) = μ{Q ∋ x}. Then ∫ cov_μ = ∫|Q| dμ (Fubini).
- τ(U) = inf{Σλ_i|Q_i| / |U| : finite, Q_i ∈ 𝒬_cr(U), Σλ_i 1_{Q_i} ≥ 1 a.e. on U}. V is C-coverable iff τ(int V) ≤ C.
- τ_cr^μ(U), τ_in^μ(U): the same infimum over finite measures on 𝒬_cr(U), resp. 𝒬_in(U), with cov_μ ≥ 1 a.e. on U.
  Then 1 ≤ τ_cr^μ ≤ min(τ, τ_in^μ).
- A *certificate* (inside, resp. crossing) is w ∈ L^∞, w ≥ 0, w = 0 off U, with ∫_Q w ≤ |Q| for all Q ∈ 𝒬_in(U),
  resp. all Q ∈ 𝒬_cr(U).

## 2. Structural lemmas

**Lemma B1 (crossing cubes are useless in the limit)** [proved]. If τ_cr^μ(U) = 1, there is a finite measure μ on 𝒬_in(U)
with cov_μ = 1 a.e. on U and cov_μ = 0 a.e. off U. In particular τ_in^μ(U) = 1, attained.

*Proof.*
1. Take μ_j on 𝒬_cr(U), cov_j ≥ 1 a.e. on U, with cost c_j = ∫ cov_j → |U|. Since c_j ≥ |U| + ∫|Q∖U| dμ_j, we get
   ∫|Q∖U| dμ_j → 0 and ∫_U (cov_j − 1) → 0.
2. Cubes missing U can be deleted. A cube meeting U with side s ≥ s_0 := 2^{1/n} diam_∞(U) has |Q∖U| ≥ |Q|/2, so the
   |Q|-weighted mass of such cubes tends to 0. They can be dropped at a cost of o(1) to the coverage of U.
3. The weighted measures ν_j = |Q| dμ_j then live on the compact space K of (centre, side) ∈ (bounded set) × [0, s_0],
   degenerate cubes included, with bounded mass. Take a weak-* limit ν.
4. For φ ∈ C_c(U), Φ(Q) = |Q|^{-1}∫_Q φ extends continuously to K by Φ = φ(centre) at side 0. A degenerate limit of cubes
   ⊄ U is a point of ℝⁿ∖U, where φ = 0. Hence ∫_U φ cov_j = ∫Φ dν_j → ∫Φ dν. Also ∫_U φ ≤ ∫_U φ cov_j ≤ ∫_U φ + ‖φ‖_∞ o(1)
   for φ ≥ 0, so ∫∫_Q φ dμ(Q) = ∫_U φ for μ = |Q|^{-1}ν on non-degenerate cubes. Therefore cov_μ = 1 a.e. on U.
5. "Q meets ℝⁿ∖U" is a closed condition, and Q ↦ |int Q ∖ Ū|/|Q| (set to 0 at side 0) is lower semicontinuous and equals
   |Q∖U|/|Q| (|∂U| = 0). So ∫|Q∖Ū| dμ ≤ liminf ∫|Q∖U| dμ_j = 0. Hence μ-a.e. Q ⊂ Ū and Q ∩ ∂U ≠ ∅.
6. Finally ∫ cov_μ ≤ lim c_j = |U| and cov_μ ≥ 1 on U give cov_μ = 0 a.e. off U. ∎

**Lemma B2 (certificates)** [proved]. If w is an inside certificate, then τ_in^μ(U)|U| ≥ ∫ w. If ∫ w > |U|, then
τ(U) ≥ τ_cr^μ(U) > 1, so V is not 1-coverable.
*Proof.* ∫_U w ≤ ∫ w cov_μ = ∫∫_Q w dμ ≤ ∫|Q| dμ for every admissible μ. The second claim follows from B1, since τ_cr^μ = 1
would force τ_in^μ = 1. ∎

**Lemma B3 (finite exact check in the plane)** [proved]. Let V ⊂ ℝ² be a union of closed unit cells of ℤ² and w constant on
cells, zero off V.

(a) Fix the side s. Then G(a,b) = ∫_{[a,a+s]×[b,b+s]} w is bilinear on each rectangle of the grid of lines a ∈ ℤ ∪ (ℤ − s),
b ∈ ℤ ∪ (ℤ − s). The admissible sets {(a,b) : Q ∈ 𝒬_in} and {(a,b) : Q ∈ 𝒬_cr} are unions of closed cells (faces, edges or
vertices) of this grid. Hence the supremum of ∫_Q w − |Q| over admissible squares is attained at a square with a lattice corner.

(b) For lattice corner P, orientation σ ∈ {±1}², and side s = m + θ with θ ∈ [0,1]:
∫_Q w − s² = (S_m − m²) + θ(col_m + row_m − 2m) + θ²(w_corner − 1).
Here S_m is the sum of w over the m×m block at P, col_m and row_m are the sums over the partial column and row, and w_corner is
the cell at the far corner. Admissibility of the inside version (cells outside the grid count as non-V):
- for θ ∈ (0,1), the (m+1)×(m+1) block at P lies in V and the (m+2)×(m+2) block around it meets a non-V cell; then the
  endpoints θ = 0, 1 are admissible too;
- at θ = 1, the (m+1)×(m+1) block lies in V and the (m+3)×(m+3) block around it meets a non-V cell.
Side m + 0 is the case θ = 1 of family m − 1, so sides s ∈ (m, m+1] are all covered. The crossing version drops the condition
"block lies in V".

*Proof.*
- G(a,b) = Σ_{ij} w_ij ℓ_i(a) ℓ_j(b), where ℓ_i(a) = |[a,a+s] ∩ [i,i+1]| is affine between consecutive points of
  {i, i+1, i−s, i+1−s}.
- Q ⊂ V iff (a,b) avoids the open grid rectangles (c_x − s, c_x+1) × (c_y − s, c_y+1) of the non-V cells c.
- Q meets the closed cell c iff (a,b) lies in the closed rectangle [c_x − s, c_x+1] × [c_y − s, c_y+1].
- So both admissible sets are unions of closed grid cells. A bilinear (or affine) function attains its maximum over a closed
  cell at a vertex, and vertices are squares with a corner in ℤ².
- (b) is direct computation. ∎

**Lemma B4 (cell-averaged relaxation)** [proved]. Let (R_V) be: minimise Σλ_Q|Q| over Q ∈ 𝒬_in (real squares) subject to
Σλ_Q|Q ∩ c| ≥ 1 for every cell c of V. Then val(R_V) ≤ τ_in^μ(V)|V|, since a.e. coverage implies cell-averaged coverage. Its dual
is "maximise Σw over cell-constant inside certificates". The crossing analogue (R_V^cr) satisfies the same relations with
𝒬_cr and τ_cr^μ.

**Theorem B5 (FPL_{2,1} is false)** [proved, computer-assisted]. The certificate in `code_B/cert_inside_L128_g16_h1.txt` is an
inside certificate for V_* with ∫ w = 8590395169/524288 > 16382 = |V_*|. Hence τ_in^μ(V_*) ≥ 1 + 1.757·10⁻⁴, τ(V_*) > 1, and
V_* is not 1-coverable.

*Verification* (`certify_dual.py`, output `certify_inside_L128_g16_h1.json`):
- w = w_int / 2^20 with w_int ∈ ℤ_{≥0}, w_int = 0 on the two holes, max w = 4.6858.
- By B3 it suffices to check, for each of the 4 orientations, every lattice corner P and every integer m, that
  max_{θ∈[0,1]} (A + Bθ + Cθ²) ≤ 0 on the admissible ranges.
- A, B, C are computed exactly in int64. The interior vertex (C < 0, 0 < B < −2C) is tested by B² ≤ 4AC: floating point with a
  10⁻⁹ relative margin, and Python integers when undecided. No rescaling was needed (T = 2^E).

Re-verification from the shipped text file alone (`verify_certificate.py`, output `verify_inside_L128_g16_h1.json`): the
exact integer check passes again and returns the same fraction.

Independent cross-checks (`crosscheck_certificate.py`, outputs `crosscheck_inside_L128_g16_h1.json`, `…_2M.json`):
- the certificate is re-read from the text file and the sum recomputed with Python integers;
- float pricing gives a maximum of exactly 0, attained only by the degenerate square;
- random admissible squares with real corners and real sides, placed in contact with a hole or the outer boundary: 105564 of
  them, and 1409529 in a longer run with the same seed (2·10⁶ samples); the maximum of ∫_Q w − |Q| is −2.4·10⁻⁹ in both runs.

**Lemma B6 (tensorization)** [proved]. Let w be an inside (resp. crossing) certificate for U ⊂ ℝ², D = diam_∞(U), R > 2D, and
U_n = U × (0,R)^{n−2}. Then w_n = w ⊗ 1_{[D,R−D]^{n−2}} is an inside (resp. crossing) certificate for U_n with
∫w_n = ∫w·(R − 2D)^{n−2}.
*Proof.* Write Q = Q' × Q''.
- If Q' ∈ 𝒬_in(U) (resp. 𝒬_cr(U)), then ∫_Q w_n ≤ ∫_{Q'} w·|Q''| ≤ |Q|.
- Otherwise Q' ⊂ U, so s ≤ D, and Q'' touches or leaves ∂(0,R)^{n−2}. Then one side interval of Q'' meets [D, R−D] in at most
  one point, and ∫_Q w_n = 0. ∎

Hence ∫w_n/|U_n| = (∫w/|U|)(1 − 2D/R)^{n−2} > 1 for R large. For V_* (∫w/|U| − 1 = 1.757·10⁻⁴, D = 128) any
R > 256(n−2)/(1.757·10⁻⁴) ≈ 1.46·10⁶ (n−2) works, so (FPL_{n,1}) fails for V_* × [0,R]^{n−2}. Iterating Lemma B7 instead gives
much smaller prisms: V_* × [0,R_1] × ⋯ × [0,R_{n−2}] with R_1 > 256 and R_{k+1} > 2R_k.

**Lemma B7 (slicing; fractional Trotter Thm 6)** [proved]. Let S ⊂ ℝⁿ be bounded open and V ⊂ ℝ^{n−1} bounded open with
d = diam_∞ V, and suppose S ∩ (ℝ^{n−1} × (a,b)) = V × (a,b) with b − a > 2d. If S has an inside measure partition, so does V.
So if τ_in^μ(V) > 1, then S is not 1-coverable (by B1, as τ_cr^μ(S) = 1 would give an inside measure partition of S).
*Proof.* A cube Q ∈ 𝒬_in(S) meeting height z_0 ∈ (a+d, b−d) has its section at z_0 inside V̄, so s ≤ d. Hence
Q ⊂ V̄ × (a,b), its contact point with ∂S lies in ∂V × (a,b), and its projection Q' lies in 𝒬_in(V). By Fubini, for a.e. such
z_0, the push-forward of μ restricted to the cubes meeting height z_0, under Q ↦ Q', has coverage 1 a.e. on V. ∎

Applied to S = int(V_* × [0,385] ∪ [0,128]² × [385,386]): the top slab closes the two tunnels into wells, so S is a polycube
homeomorphic to a ball. Since τ_in^μ(V_*) > 1, S has no inside measure partition, and by B1 S is not 1-coverable.

**Lemma B8 (crossing certificate ⇒ LSA_1 fails)** [proved]. If w is a crossing certificate for U with ∫ w > |U|, then f = w
satisfies {Mf > 1} ⊂ U and ∫_{Mf>1} f − |{Mf>1}| ≥ ∫ f − |U| > 0.
*Proof.*
- If x ∉ U, every cube containing x is ⊄ U, so its average is ≤ 1 and Mf(x) ≤ 1.
- On U' = {Mf > 1} ⊂ U we have ∫_{U'} f = ∫ f − ∫_{U∖U'} f, and f ≤ Mf ≤ 1 a.e. on U∖U'. Hence
  ∫_{U'} f ≥ ∫ f − |U∖U'| = |U'| + (∫ f − |U|). ∎

The LSA ratio at t = 1 is therefore ≥ 1 + (∫ f − |U|)/|U|.

**Lemma B9 (crossing certificates exist)** [proved]. If τ_cr^μ(U) > 1 for a voxel set, then for some dyadic resolution 2^{-j}
there is a crossing certificate, constant on cells of side 2^{-j}, with ∫ w > |U|.
*Proof.*
1. Let P_j be the cell-averaged crossing relaxation at resolution 2^{-j}. Its coefficient vectors a_Q = (|Q ∩ c|/|Q|)_c form a
   compact set A_j ⊂ [0,1]^N: degenerate limits are realised by small cubes (local conicity of voxel sets), and the limits at
   s → ∞ by cubes far away.
2. val(P_j) is the gauge of b = (|c|)_c with respect to the closed convex set conv(A_j) − ℝ^N_+ ∋ 0. By the bipolar theorem it
   equals max{b·w : w ≥ 0, a·w ≤ 1 ∀a ∈ A_j}, the best cell-constant crossing certificate.
3. The proof of B1 (weak-* limits; ∫_U φ cov ≥ Σ_c min_c φ·|c| → ∫ φ) gives liminf_j val(P_j) ≥ τ_cr^μ(U)|U| > |U|. ∎

**Corollary B11 (the restricted inequality with constant 1 fails)** [proved; computer-assisted through §3.5; NEW AS FAR AS WE
CAN TELL]. For every n ≥ 2 there is a bounded set E ⊂ ℝⁿ with |{M1_E > 3/4}| < (4/3)|E|. Hence the restricted reverse
inequality |{M_cube 1_E > t}| ≥ |E|/t, true for n = 1 by the rising sun lemma, fails at t = 3/4; the same proof works for
every t ∈ (0, 3/4] (take δ smaller for small t). Lerner (arXiv 2601.19272, Bull. LMS 2026) defines
C_n(λ) = inf{|{x ∈ Q : M_Q 1_E(x) > λ}| / |E| : E ⊂ Q, 0 < |E| ≤ λ|Q|}, with M_Q the maximal operator over cubes inside the
cube Q. Put our E inside a cube Q so large that |E| ≤ λ|Q|. Since M_Q 1_E ≤ M1_E, we get **C_n(λ) < 1/λ for all n ≥ 2 and
λ ∈ (0, 3/4]**. In dimension one, C_1(λ) = 1/λ (rising sun lemma, KNOWN). So the one-dimensional value is not attained for
n ≥ 2.

*Proof for n = 2.* Let f be the certified crossing certificate of §3.5 (0 ≤ f ≤ 1.3324, ∫ f = |V_*| + 0.2382). Fix t = 3/4,
γ = 10⁻⁶, δ = 2⁻⁴⁰, s_0 = δ(1+γ)/(2tγ) < 7·10⁻⁷, and ρ_c = t f_c/(1+γ) ≤ 0.9994 on each cell c.
1. Let E_0 ∩ c = {(x,y) ∈ c : frac(x/δ) < ρ_c} (vertical stripes, exactly 1/δ periods per cell). For a rectangle R ⊂ c,
   |R ∩ E_0| ≤ ρ_c|R| + (δ/4)·height(R), with no error if R spans the full width of c.
2. Hence, for any square Q of side s, |Q ∩ E_0| ≤ (t/(1+γ))∫_Q f + δs/2: only the two extreme columns of cells contribute
   error, of total height ≤ 2s.
3. For Q ⊄ int V_* with s ≥ s_0, ∫_Q f ≤ |Q| gives |Q ∩ E_0| ≤ t s²/(1+γ) + δs/2 ≤ t|Q|.
4. Let E = E_0 ∩ {x : dist_∞(x, ℝ²∖int V_*) > s_0}. A square Q ⊄ int V_* of side < s_0 misses E, and the larger ones satisfy
   step 3. So |Q ∩ E| ≤ t|Q| for every Q ⊄ int V_*, M1_E ≤ t off int V_*, and |{M1_E > t}| ≤ |V_*|.
5. The removed layer has area ≤ s_0 × (boundary length 520) < 4·10⁻⁴. So
   |E| ≥ t(∫f/(1+γ)) − 4·10⁻⁴ ≥ t|V_*| + 0.75·0.2218 − 4·10⁻⁴ > t|V_*|.

For n ≥ 3, use E × [D, R−D]^{n−2} with D = 128 and R large, by the argument of Lemma B6. ∎

**Corollary B10 (LSA_1 fails in every dimension n ≥ 2)** [proved; computer-assisted through Thm B5 or §3.5]. There are two
routes:
- abstractly, Thm B5 + B2 give τ_cr^μ(V_*) > 1, and B9 gives a crossing certificate;
- explicitly, the certified crossing certificate of §3.5.

B6 (crossing version, R > 256(n−2)/(1.454·10⁻⁵)) carries it to ℝⁿ. B8 turns it into an f ≥ 0, bounded with compact support,
with ∫_{Mf>1} f > |{Mf>1}| for the uncentered cube maximal function on ℝⁿ.

Consequently C_LSA(n) := sup_{f,t} ∫_{Mf>t} f / (t|{Mf>t}|) satisfies C_LSA(n) ≥ C_LSA(n−1) ≥ … ≥ C_LSA(2) > 1 = C_LSA(1). The
monotonicity follows from the same tensorization with f ⊗ 1_{[0,R]}.

## 3. Trotter-type two-hole sets: computations

V(L,g,h) = [0,L]² minus two h×h cells in row ⌊(L−h)/2⌋, horizontal gap g, centred (`fpl_diff_lp.two_holes`). Trotter's
Thm 3 set has, in these units, hole/gap = 0.01 and outer half-side/gap = 100. V_* = V(128,16,1) has hole/gap = 1/16 and
half-side/gap = 4.

### 3.1 Lattice LP (exact fractional partitions by lattice squares inside V touching ∂V) [numerical]

The LP encodes coverage by the 2-D difference operator: 4 nonzeros per square, HiGHS interior point, 1 thread
(`fpl_diff_lp.py`, `run_twohole.py`). τ − 1 is the excess; values ≤ 10⁻⁵ cells are reported as 0. Files: `twohole_runs.jsonl`,
`twohole_scan.jsonl`; the value for 128/16/1 is round 0 of `cg_L128_g16_h1.log` (the same lattice LP).

| g | h | L with excess 0 | L with positive excess (cells) |
|---|---|---|---|
| 6 | 1 | 64 | — |
| 8 | 1 | 48, 56, 96, 128 | — |
| 10 | 1 | 56, 64, 72, 80 | — |
| 12 | 1 | 64, 72 | 80 (0.286), 96 (1.40), 128 (1.40) |
| 16 | 1 | 64, 80 | 96 (0.75), 112 (1.25), 128 (3.50), 256 (4.00) |
| 16 | 2 | 128 | — |
| 24 | 1 | — | 128 (1.88) |
| 32 | 1 | — | 128 (0.74) |
| 32 | 2 | — | 256 (15.0 = 3.75 coarse cells) |

So in this scan: no excess when g ≤ 8h (L ≤ 128) or g = 10h (L ≤ 80 = 8g). For h/g ≤ 1/12 the excess appears once L passes a
threshold that drops as h/g drops: between 6g and 6.7g at h/g = 1/12, between 5g and 6g at 1/16, at most 5.3g at 1/24 and at
most 4g at 1/32. At fixed g it is non-decreasing in L. Here 256/32/2 is the 2× analogue of 128/16/1. The excess does not
decrease under refinement, which was the first sign of a genuine (non-lattice) obstruction. The zero-excess cases are lattice fractional partitions, so they are also continuum
partitions, but they were not re-verified exactly here; the hostile audit verified similar ones with crossover.

### 3.2 Continuum column generation [numerical; becomes a proof through Thm B5]

`fpl_continuum_cg.py` solves (R_V) with all real squares. Pricing is exact by B3; each real square is a column with ≤ 9
nonzeros (2-D difference of a tensor of two 3-term 1-D patterns). The value decreases monotonically from the lattice value:

| set | \|V\| | lattice excess | continuum (R_V) excess | rounds | exact certificate (LB − \|V\|) |
|---|---|---|---|---|---|
| V(128,16,1) = V_* | 16382 | 3.500 | 2.8864 | 21 | **+2.8785** (`cert_inside_L128_g16_h1.txt`) |
| V(96,12,1) | 9214 | 1.400 | 0.6969 | 20 | **+0.6923** (`cert_inside_L96_g12_h1.txt`) |
| V(80,12,1) | 6398 | 0.286 | 3·10⁻⁶ (≈ 0) | 24 | none (−0.003 after rounding) |
| V_*, crossing (R_V^cr) | 16382 | — | 0.2463 | 20 | **+0.2382** (`cert_cross_L128_g16_h1.txt`) |

Every column-generation run stopped with no square violated by more than 10⁻⁷. Logs: `cg_L128_g16_h1.log`,
`cg_L96_g12_h1.log`, `cg_L80_g12_h1.log`, `cgcross_L128_g16_h1.log`. The pricing was cross-checked against brute-force non-lattice squares on an
independent dual (`test_pricing.py`): brute maximum 0.2465 ≤ exact maximum 0.25. Direct re-evaluation of priced squares
matched to 3·10⁻¹¹.

### 3.3 The certificate (structure) [numerical description of an exact object]

- Mirror-symmetric about x = 63.5.
- 1642 cells have w = 1 to within 10⁻⁶, 450 cells have w < 1/2, and 332 cells have w > 3/2.
- The large values (up to 4.69) lie on the hole row y = 63, at x = 43–44, 50–53 and 57–62 (and mirror images), and on the hole
  columns x = 55 and x = 72, at y = 50–53, 57–61 and 66–67 (and mirror images). These are Trotter's fault lines (the extensions
  of the holes' sides).
- The partial sums Σ(w − 1) over ℓ∞-balls about the centre are +12.7 (radius 4), −12.7 (8), +15.1 (16), +17.7 (24),
  +15.0 (32), +9.5 (48), and 2.88 overall.
- So the certificate is global: it uses the whole 128-square, consistent with Trotter needing a large outer square, and with the
  zero excess for L ≤ 80 at g = 16.

### 3.4 Interpretation

The obstruction is the fractional shadow of Trotter's fault-line/tunnel argument. Squares touching a tiny hole have edges
essentially on the lines through the hole's sides. An exact measure partition must then give the strips along those lines
coverage exactly 1, using squares that cannot simultaneously fit the outer geometry. The dual penalises exactly these strips.
[heuristic]

### 3.5 Crossing relaxation: an explicit LSA_1 counterexample [proved, computer-assisted]

`fpl_crossing_cg.py` solves (R_V^cr) on V_*: all real squares ⊄ int V_*, which may pass through a hole or stick out. The LP
uses an 8-cell margin around the box; the value is |V_*| + 0.2463 cells.

The exact check (`certify_dual.py … cross`, output `certify_cross_L128_g16_h1.json`) uses a 130-cell margin. Every square
meeting V_* of side < 129 lies in it, and squares of side ≥ 129 satisfy ∫ f ≤ |V_*| + 0.24 < 129². It passes with no rescaling:
∫ f = 17178021817/1048576 = 16382.2382.

Re-verification from the text file alone: `verify_cross_L128_g16_h1.json` (passes, same fraction).

Cross-checks (`crosscheck_cross_L128_g16_h1.json`, `crosscheck_cross_L128_g16_h1_2M.json`):
- float pricing maximum exactly 0;
- random crossing squares with real corner and side (60% placed through a hole): 120037 of them give maximum −1.2·10⁻⁴, and
  1600093 in a longer run with the same seed (2·10⁶ samples) give maximum −3.3·10⁻⁵.

Shape:
- 0 ≤ f ≤ 1.3324;
- f ≈ 0.99 on the cells adjacent to the holes, which small crossing squares force;
- the larger values (1.1–1.33) sit again on the hole row and the hole columns, mirror-symmetric;
- the excess is spread over the whole square (partial sums of f − 1: +0.99 at radius 4, −1.02 at 8, +1.17 at 16, +0.29 total
  within radius 64).

Consistency: the crossing excess 0.24 is below the inside excess 2.88, and below the upper bound of 1 cell. That bound comes
from filling one hole (cost 1 cell) and tiling the remaining annular set exactly (Trotter Thm 2) [conditional on Trotter Thm 2
applying to a square with one square hole].

## 4. Dimension n ≥ 3 (Goal 3)

- [proved, given Thm B5]: (FPL_{n,1}) fails in every n ≥ 2 (Lemmas B6 and B7), already for prisms
  V_* × [0,R_1] × ⋯ × [0,R_{n−2}] with R_1 > 256 and R_{k+1} > 2R_k.
- [proved, given Thm B5]: in ℝ³, the polycube ball S = V_* × [0,385] ∪ [0,128]² × [385,386] is not 1-coverable (Lemma B7).
  KNOWN for exact finite tilings (Trotter Thm 6, built the same way from his Thm 3 set); NEW AS FAR AS WE CAN TELL for
  fractional or approximate covers.
- In ℝ², simply connected and annular sets do admit exact tilings (Trotter Thms 1–2, KNOWN), so the planar obstruction needs
  ≥ 2 holes. Certified planar obstructions have L = 8g with h/g = 1/12 and 1/16. The lattice data suggest that smaller holes
  need fewer gaps of outer square (§3.1).

## 5. Falsifiability and consequences for N029 (Goal 4)

1. **Level-set route with C = 1: blocked** [proved, Cor. B10]. LSA_1 fails for cubes in all n ≥ 2, so Thm 3.3 of constructor A
   cannot be applied with C = 1. Its hypothesis (FPL_{n,1}) is false (Thm B5, Lemma B6).
2. **What is not refuted.** The value ε*_cube(n,p,1) = (p/(p−1))^{1/p} − 1 (upper bound proved by A, Prop. 2.1) may still be
   correct. LSA_1 failing at one level does not give f with ‖Mf‖_p^p < (p/(p−1))‖f‖_p^p.
   The layer-cake proof of the L^p bound uses two inequalities at each level t: LSA_1, and ∫_{Mf>t} f ≥ ∫_{f>t} f. For a flat
   f like ours (f ≈ 1 on most of V_*) the second has slack comparable to |V_*| near t = 1, which swamps the LSA deficit 0.24
   [heuristic]. A violation therefore needs f ≈ Mf on most level sets (power-type profiles, as in the 1-D extremals) and LSA
   deficits at many levels at once.
   Falsification test (not run): optimise R_p over functions built from many rescaled copies of the certificate, e.g.
   f = Σ_k a_k w(·/r_k) with nested supports, aiming to make many level sets bad at once.
3. **C > 1.** The route still gives c_cube(n,p) ≥ p/((p−1)C) whenever (FPL_{n,C}) or LSA_C holds. Known constants are
   dimension-dependent:
   - Prop. B12 (§6) gives C = 2^{n/2} [proved]: C = 2 in the plane, useful for p < 2. The classical dyadic-parent constant
     2ⁿ and the Whitney constant (1 + 4√n)ⁿ are KNOWN IN SUBSTANCE and weaker.
   - The counterexample only shows C_LSA(n) ≥ C_LSA(2) ≥ 1 + 1.454·10⁻⁵ (certified crossing margin, §3.5). The inside margin
     1.757·10⁻⁴ bounds the inside-only covering constant τ_in, not C_LSA.
   - So a **dimension-free** C remains possible, and would give a dimension-free lower bound for p < C/(C−1). For p → ∞ any
     C > 1 is useless, so for large p the level-set route is blocked and question (a) for large p needs another mechanism.
4. **Restricted (indicator) version: also false** [proved, Cor. B11]. |{M1_E > t}| ≥ |E|/t fails for every t ∈ (0, 3/4]
   in every n ≥ 2. The flat crossing certificate (max 1.33 < 4/3) is homogenised into a set. The audit had recorded this restricted
   inequality as "not found in the literature". It is now refuted, with a tiny relative margin (~10⁻⁵).
   Open: the restricted version with a constant C > 1, i.e. |{M1_E > t}| ≥ |E|/(Ct) with C dimension-free. Lerner's
   C_n(λ) ≥ 1 + (1−λ)/(B_nλ) is dimension-dependent.

## 6. Goal 1 (positive results) — status

**Proposition B12 ((FPL_{n,2^{n/2}}); in the plane C = 2)** [proved; NEW AS FAR AS WE CAN TELL, an elementary refinement of
the classical Calderón–Zygmund constant 2^n]. Let U ⊂ ℝⁿ be open with 0 < |U| < ∞. There are closed cubes Q_j ⊄ U (countably
many; finitely many if U = int V for a voxel set V) with Σ_j 1_{Q_j} ≥ 1 on U and Σ_j |Q_j| ≤ 2^{n/2}|U|.

*Proof.* Fix α ∈ (0,1). Call a half-open dyadic cube P *dense* if |P ∩ U| ≥ α|P|.
1. Every x ∈ U lies in a dense dyadic cube (small dyadic cubes containing x lie in U), and no cube with |P| > |U|/α is dense.
   So x lies in a maximal dense dyadic cube. The maximal ones are pairwise disjoint and cover U.
2. Let P be maximal, of side ℓ. If P̄ ⊄ U, put Q_P = P̄. Then |Q_P| = |P| ≤ |P ∩ U|/α.
3. If P̄ ⊂ U, let d = dist_∞(P̄, ℝⁿ∖U) > 0 and let P̂ ⊃ P be the dyadic parent (side 2ℓ), which is not dense. P occupies a
   corner of P̂, and every point at ℓ∞-distance < d from P̄ lies in U.
   - If d ≥ ℓ, then P̂ ⊂ U, contradicting |P̂ ∩ U| < α|P̂|. So d < ℓ.
   - The half-open corner cube of P̂ of side ℓ + d that contains P lies in U, since its points are at ℓ∞-distance < d
     from P̄. Hence (ℓ + d)ⁿ ≤ |P̂ ∩ U| < α 2ⁿ ℓⁿ.
   - Take z ∉ U with dist_∞(z, P̄) = d. Extending P̄ by d towards z in each coordinate gives a closed cube Q_P of side ℓ + d
     with P̄ ⊂ Q_P and z ∈ Q_P. So Q_P ⊄ U and |Q_P| < α2ⁿ|P| = α2ⁿ|P ∩ U|.
4. Summing over the disjoint maximal cubes gives Σ|Q_P| ≤ max(1/α, α2ⁿ)|U|. Take α = 2^{−n/2}.
5. For U = int V with the dyadic grid refining the unit lattice, every unit cell of V is dense. So all maximal cubes have side
   ≥ 1, and there are finitely many. ∎

Sanity check [numerical]: `code_B/check_prop_b12.py` builds this cover (n = 2, α = 1/2) on 8000 random voxel sets in a 128²
grid (output `check_prop_b12.json`). Every square touches a non-V cell, every cell is covered, and the worst ratio
mass/|V| is 2.000, attained for rectangles. So the constant 2 is sharp for this construction, though not necessarily for
the covering problem.

Consequences [proved, via constructor A's Lemma 3.1]. Apply B12 to U = {Mf > t}, which is open with finite measure for
f ∈ L¹. A cube Q ⊄ U contains a point y with Mf(y) ≤ t, so ∫_Q f ≤ t|Q|. Hence
∫_{Mf>t} f ≤ Σ_P ∫_{Q_P} f ≤ 2^{n/2} t |{Mf>t}|, i.e. LSA_{2^{n/2}} holds for the uncentered cube maximal function, and
- c_cube(n,p) ≥ p/((p−1)2^{n/2}) for every n and p;
- in the plane, c_cube(2,p) ≥ p/(2(p−1)), so ε*_cube(2,p,1) ≥ (p/(2(p−1)))^{1/p} − 1 > 0 for 1 < p < 2.
This is (FPL_{2,C}) with an explicit C = 2 < p/(p−1) for p < 2, the second alternative of Goal 1.

Local version [proved]. Let E ⊂ Q with |E| ≤ λ|Q|, and run the same construction inside the cube Q, with the dyadic
subcubes of Q and U = {x ∈ Q : M_Q 1_E(x) > λ}, relatively open in Q.
- If Q itself is dense, then |E| ≤ λ|Q| ≤ λ|U|/α directly.
- Otherwise every maximal P has its parent inside Q. In step 3 use d = dist_∞(P̄, Q∖U) and z ∈ Q∖U. The bounding box of
  P̄ ∪ {z} has all sides ≤ ℓ + d < 2ℓ ≤ side(Q), so it extends to a cube of side ℓ + d inside Q.
- Cubes R ⊂ Q with R ⊄ U contain a point where M_Q 1_E ≤ λ, so |R ∩ E| ≤ λ|R|. Also E ⊂ U up to a null set.
Hence |E| ≤ 2^{n/2} λ |U|, i.e. Lerner's constant satisfies **C_n(λ) ≥ 1/(2^{n/2}λ)**. Lerner records the
Calderón–Zygmund bound 1/(2ⁿλ) as the only classical lower bound. His Thm 1.1, C_n(λ) ≥ 1 + (1−λ)/(B_nλ), is weaker than
ours exactly when λ < (2^{−n/2} − B_n^{−1})/(1 − B_n^{−1}). If B_n ≥ 2ⁿ (as for Besicovitch constants of cubes) this
includes all λ < 1/(2^{n/2} + 1).

Comparison:
- The dyadic-parent argument (Calderón–Zygmund) gives 2ⁿ, i.e. 4 in the plane (KNOWN; audit remark i2). The Whitney bound
  (1 + 4√n)ⁿ is worse still.
- IJN Thm 1 gives c ≥ 1 + 1/((p−1)B(n)), with B(n) the Besicovitch constant of cubes. B(n) ≥ 2ⁿ, as 2ⁿ cubes can share a
  corner. Our bound is larger iff (p−1)(1 − 2^{−n/2}) < 2^{−n/2} − 1/B(n), so at least for 1 < p < 1 + 2^{−n/2}
  [proved, given IJN Thm 1 as recorded in NOTE.md].
- The bound still grows with n. Removing that growth is exactly the missing lemma (§7).

Other attempts:
- [failed] No proof of (FPL_{2,C}) for any C < 2. Induction on holes with fractional bridging and convex combinations of exact
  tilings of modified sets are both blocked on V_*:
  - *Filling a hole* costs its area, and the inside excess on V_* is 2.88 cells > 1 hole cell. So no inside fractional
    partition exists, even though crossing covers with excess ≤ 1 cell do.
  - *Convex combinations of tilings of modified sets* are inside fractional partitions, so Thm B5 excludes them for V_*.
- [numerical] Natural classes where FPL_1 seems to hold, with exact lattice partitions:
  - two holes with g ≤ 8h (all L ≤ 128 tested);
  - two holes in a small outer square: L ≤ 6g when h/g ≥ 1/12, L ≤ 5g when h/g = 1/16;
  - all small Swiss-cheese sets tested by A and the hostile audit.

  A theorem of the form "two holes, L/g ≤ φ(h/g) ⇒ exact partition", with φ decreasing, is plausible. In the data the
  obstruction needs both a small hole/gap ratio (≤ 1/12) and L/g above φ(h/g); φ(1/32) ≤ 4.
- [proved, KNOWN] (FPL_{n,1}) holds for boxes in place of cubes (IJN 2016, Cor. 1; Trotter Thms 4–5), and for n = 1 (rising sun).

## 7. Smallest missing lemma

**(FPL_{dim-free}).** There is an absolute constant C < ∞ such that for every n and every bounded open U ⊂ ℝⁿ (equivalently,
every voxel set), there are cubes Q_i ⊄ U and λ_i > 0 with Σλ_i 1_{Q_i} ≥ 1 a.e. on U and Σλ_i|Q_i| ≤ C|U|. Equivalently,
LSA_C holds in every dimension.

It would give ε*_cube(n,p,1) ≥ (p/((p−1)C))^{1/p} − 1 > 0 uniformly in n for 1 < p < C/(C−1): the first dimension-free lower
bound for cubes.

The C = 1 case is now **false**, both for general f (Cor. B10) and for indicators (Cor. B11). In dimension n the best
constant satisfies 1 + 1.45·10⁻⁵ ≤ C_LSA(n) ≤ 2^{n/2} (Cor. B10 and Prop. B12). So C_LSA(∞) := sup_n C_LSA(n) ∈
[1 + 1.45·10⁻⁵, ∞]. Deciding whether it is finite is the smallest open question on this route. A concrete target is to
replace the dyadic grid in Prop. B12 by a selection whose loss does not grow with n.

A cheaper first step is a dimension-free restricted version, |{M1_E > t}| ≥ |E|/(Ct). Lerner's 2026 bound is
dimension-dependent. For large p the route is blocked anyway, since C > 1 is useless once p > C/(C−1); question (a) for large p
needs a mechanism that does not pass through single level sets.

## 8. Novelty searches (2026-12-09)

Searched: Bennett–Sharpley 1979 (PSPM 35, 201–229); Trotter 1985 (Ann. NY Acad. Sci. 440); Spillner 2006 (Math. Logic Quart.,
boundary-touching tilings of polyominoes: algorithmic, simply connected); fractional covers by squares touching the boundary;
rising sun lemma in two dimensions (Korenovskyy–Lerner–Stokolos, Proc. AMS 133 (2005), arXiv:math/0308211: the exact local
rising sun lemma fails for cubes and holds for rectangles); restricted reverse weak type (Lerner, arXiv 2601.19272, 2026: C_n(λ) ≥ 1 + (1−λ)/(B_n λ), dimension-dependent);
Ivanisvili–Jaye–Nazarov 2016 (arXiv 1602.05895: A(n,p) = (p/(p−1))^{1/p} for parallelepipeds, cubes open); arXiv 2608.10892
(one-dimensional sharp one-sided John–Nirenberg via the rising sun lemma, not about covers).

Labels:
- Trotter's exact-tiling counterexamples (Thms 3, 6): KNOWN.
- Fractional/measure versions (Thm B5, Lemma B7 application), the failure of LSA_1 for cubes (Cor. B10), the failure of the
  restricted inequality with constant 1 (Cor. B11, including C_n(λ) < 1/λ), Lemma B1 (crossing useless in the limit), Lemma B3
  (finite exact check), and Lemmas B6, B8, B9 in this form: NEW AS FAR AS WE CAN TELL.
- Prop. B12 (covering constant 2^{n/2}; LSA_{2^{n/2}}; C_n(λ) ≥ 1/(2^{n/2}λ)): NEW AS FAR AS WE CAN TELL. It is an
  elementary refinement of the Calderón–Zygmund argument, so it may be folklore. However, Lerner's 2026 paper lists
  1/(2ⁿλ) as the only classical bound, and a web search (CZ reverse weak type, constant 2^{n/2}) found nothing better.
  The dyadic-parent constant 2ⁿ is KNOWN.
- Context: the Korenovskyy–Lerner–Stokolos cube counterexample concerns the exact local rising sun decomposition (averages equal
  to A), which is a different statement. It does not imply the failure of the level-set inequality, and constructor A found
  numerically that the level-set inequality holds on that example (§3.5 of constructor_A.md).
- The duality "certificate ⟺ level-set counterexample": KNOWN IN SUBSTANCE (it is the hostile audit's remark i3, made exact).
- Whitney bound: KNOWN IN SUBSTANCE.

## 9. Caveats

- Thm B5 and §3.5 are computer-assisted. Their correctness rests on Lemma B3 and on `certify_dual.py` (about 60 lines of
  integer arithmetic), plus the text certificates. `verify_certificate.py` re-runs the exact check from the text files alone
  (a few seconds each). Two independent float checks agree: exact pricing re-run, and brute force over 1.4·10⁶ (inside) and
  1.6·10⁶ (crossing) random admissible real squares.
- A bug in the vertex test (wrong sign of B) was found and fixed during the run. The fixed test is the standard criterion
  0 < −B/(2C) < 1 ⟺ (C < 0, 0 < B < −2C).
- The two-hole parameters were chosen by LP scans. The smallest certified set is V(96,12,1). V(80,12,1) shows that lattice
  excess can be an artefact. Trotter's own proportions (hole/gap 0.01, half-side/gap 100) were **not** tested. That would need
  a non-uniform grid. Lemma B3 extends to tensor grids with variable spacing: corners on the grid, and F piecewise quadratic in
  the side between consecutive differences of grid lines.
- B9 is an existence proof; Cor. B10 no longer needs it, given §3.5.
