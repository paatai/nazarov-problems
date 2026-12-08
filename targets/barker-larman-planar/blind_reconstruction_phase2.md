# Blind reconstruction, phase 2 — target barker-larman-planar (N116 = P137-Q5)

**Level 1** (computer-assisted claim: independent re-certification with own code). Ran 2026-12-08, 22:57–23:35 UTC.

Status: COMPLETE.

## Verdict
- **For the M256 body** (`code_A/hp_gn_coeffs_d0.08_M256_rigorous_N600.txt`, the file that Theorem 3's 2.44·10⁻⁹⁰ belongs to):
  **VALID.** Every part of H1 is certified, with a better constant: sup_θ |ℓ_K − ℓ_{R_{π/2}K}| ≤ **2.73·10⁻⁹¹**. This was certified
  twice, with two independent libraries and code (python-flint arb, and mpmath iv with my own series routines). The node values
  show the supremum is at least 2.717·10⁻⁹¹.
- **For the file named in my task** (`code_A/hp_gn_coeffs_d0.08_M128_rigorous_N480.txt`): **INVALID as stated, but only because
  of the ε.** Strict convexity, 1.3379B ⊂ K ⊂ 1.498B and the radial gap ≥ 0.1599 all hold. But |D(0.776611328125)| ≥ 3.7620·10⁻⁵⁸,
  rigorously and in both libraries, so the supremum exceeds 2.44·10⁻⁹⁰ by a factor of 10³². The best certified ε for this body is
  **3.77·10⁻⁵⁸** (sup |D| ≤ 3.7630·10⁻⁵⁸); the true supremum lies in [3.7620, 3.7630]·10⁻⁵⁸. The constructor's own header for this
  file claims only 3.29·10⁻⁵⁷, so this looks like a mix-up of file names in the task message, not an error in Theorem 3.
- Method: a real-variable Taylor model with a Lagrange remainder on 1609 subintervals covering [0, π/4], plus the exact symmetry
  reduction to that interval (§2). It is not the constructor's interpolation and complex-strip method, which is known to me only from
  the data file's header lines.
- Run time: about 38 minutes of wall-clock time in total. Each sup certificate took 1.3–7 minutes on 2 cores at nice 10: arb runs
  76–129 s, iv runs 260–406 s.

## 0. Inputs and blindness
- Read: `targets/ROLES.md`; first-pass files `constructor_A.md`, `AUDIT.md`, `blind_reconstruction.md` (for definitions); the data file
  `code_A/hp_gn_coeffs_d0.08_M128_rigorous_N480.txt` (coefficients and its result header). I also read, as data only, the sibling
  data file `code_A/hp_gn_coeffs_d0.08_M256_rigorous_N600.txt`, which is not a script; the reason is given in §1.2.
- Not read: `constructor_A_phase2.md`, `audit_hostile_phase2.md`, any script in `code_A/`, `NOTE.md`.
- Own code: `code_blind_phase2/`. The series computations and sup certificates use python-flint arb balls. A second sup
  certificate uses only mpmath `iv` intervals, with my own power-series routines. The point checks use mpmath `iv` with a
  direct chord computation.

## 1. Statement under certification (H1)
The centrally symmetric body K defined by the coefficient file is strictly convex, satisfies 1.3379B ⊂ K ⊂ 1.498B, has radial gap at
least 0.1599 to R_{π/2}K, and sup_θ |ℓ_K(θ) − ℓ_{R_{π/2}K}(θ)| ≤ 2.44·10⁻⁹⁰.

### 1.1 Definitions used (first pass, `constructor_A.md` §1–2 and §7)
- B is the closed unit disc; K must contain B in its interior. For θ ∈ ℝ, u(θ) = (cos θ, sin θ) and L_θ = {x : ⟨x, u(θ)⟩ = 1} is the
  line tangent to the unit circle at u(θ). ℓ_K(θ) = r_K(θ) + r̃_K(θ), where r_K and r̃_K are the clockwise and counterclockwise
  distances from u(θ) to ∂K along L_θ. So ℓ_K(θ) is the length of the chord K ∩ L_θ of the outer body K cut by the tangent line of
  the fixed inner disc B. There is no other normalisation.
- R_{π/2} is the rotation by π/2. Rotation maps L_{θ−π/2} onto L_θ, so ℓ_{R_{π/2}K}(θ) = ℓ_K(θ − π/2).

### 1.2 What the data file contains, and how I determined it
The file header lists pairs `k c_k` for k = 0, 2, 4, …, 128: 65 even indices, no odd ones. c_2 is the exact binary64 value of 0.08,
and the other coefficients are given to about 95 significant digits. I read these as the **cosine coefficients of the radial
function**, ρ(φ) = Σ_k c_k cos(kφ) in the polar angle φ, for three reasons:
1. The header's result lines say "lower bound of rho", "rho^2+2rho'^2-rho rho''" (the polar convexity expression for a radial
   function; for a support function the condition would be h + h'' > 0), "rho(0) - rho(pi/2)" and "radial distance".
2. `constructor_A.md` §7 states that the body is ρ(φ) = Σ_{m≤M} c_m cos mφ.
3. Consistency: at φ = π/2, ρ² − ρρ'' ≈ 1.402 with these coefficients, which matches the header's value 1.4017.

I take the decimal strings as the exact definition of K. Each one is converted to a ball or interval that contains it exactly.
Because only even k occur, ρ(φ + π) = ρ(φ) (K is centrally symmetric), ρ(−φ) = ρ(φ) and ρ(π − φ) = ρ(φ).

**Note on the file.** The file's own header reports, for this coefficient set, node values max_j |D(θ_j)| ≈ 3.758·10⁻⁵⁸ and a final
bound of 3.29·10⁻⁵⁷. The claim with 2.44·10⁻⁹⁰ in `AUDIT.md` (Theorem 3 of phase 2) is described there as using 129 cosine
coefficients, 1201 nodes and holomorphy on |Im θ| ≤ 0.2. None of these matches the named file, which has 65 coefficients,
961 nodes and a 0.15 strip. They do match the sibling data file `code_A/hp_gn_coeffs_d0.08_M256_rigorous_N600.txt`: even k from 0
to 256 gives 129 coefficients, and 2·600 + 1 = 1201 nodes. I therefore certify the named file as instructed (§3), and then the
M256 file as well (§4). The M256 file is data, not a script, so the blindness rules allow it; I disclose that I read it.

## 2. Method (own implementation)

### 2.1 Exact reduction to a computable formula
Let ρ > 1 everywhere (checked in (G1) below). Put a(φ) = arccos(1/ρ(φ)) = arctan √(ρ(φ)² − 1) ∈ (0, π/2) and R(φ) = √(ρ(φ)² − 1).
1. The boundary point X = ρ(φ)e^{iφ} lies on L_θ iff ρ(φ) cos(φ − θ) = 1, i.e. iff θ ≡ φ + a(φ) or θ ≡ φ − a(φ) (mod 2π). Its
   distance to u(θ) is |X − u(θ)| = √(ρ² − 2ρ cos(φ − θ) + 1) = R(φ).
2. a′ = ρ′/(ρR). By (G4) below, |a′| < 1, so g₊ = id + a and g₋ = id − a are increasing bijections of ℝ that commute with +2π.
   Hence each θ has exactly one boundary point on L_θ of each kind. The first kind (polar angle θ − a < θ) is the clockwise end,
   and the second kind is the counterclockwise end.
3. K is convex by (G3), and u(θ) ∈ B ⊂ int K. So K ∩ L_θ is the segment between these two points, with u(θ) inside it, and
   ℓ_K(θ) = R(Φ(θ)) + R(Φ̃(θ)), where Φ = g₊⁻¹ and Φ̃ = g₋⁻¹.
4. Since ρ is even, g₋(−φ) = −g₊(φ), so Φ̃(θ) = −Φ(−θ). With r := R∘Φ this gives ℓ_K(θ) = r(θ) + r(−θ).
5. Since ρ(φ + π) = ρ(φ), Φ(θ + π) = Φ(θ) + π, so ℓ_K is π-periodic. Hence
   D(θ) := ℓ_K(θ) − ℓ_{R_{π/2}K}(θ) = ℓ_K(θ) − ℓ_K(θ + π/2) = r(θ) + r(−θ) − r(θ + π/2) − r(−θ − π/2).
6. Symmetries: D(−θ) = D(θ) (ℓ_K is even), D(θ + π/2) = −D(θ), and so D(π/2 − θ) = −D(θ). Therefore
   sup_ℝ |D| = sup_{[0, π/4]} |D|.

### 2.2 Global properties (`global_checks.py`, two libraries)
By the symmetries of ρ it suffices to work on [0, π/2]. The interval is covered by subintervals [y_c − w, y_c + w]: 805 in arb with
w = 2⁻¹⁰, and 1000 in mpmath iv with w = π/4000. On each one a Taylor form gives
ρ ≥ ρ(y_c) − |ρ′(y_c)|w − S₂w²/2 (and the matching upper bound), and κ̃ := ρ² + 2ρ′² − ρρ″ ≥ κ̃(y_c) − K₁w. Here
S_p = Σ k^p |c_k| ≥ sup |ρ^{(p)}| and K₁ = 2ρ_max S₁ + 3S₁S₂ + ρ_max S₃ ≥ sup |κ̃′|, since κ̃′ = 2ρρ′ + 3ρ′ρ″ − ρρ‴. Further,
sup |a′| ≤ S₁/(ρ_min √(ρ_min² − 1)).
- **Strict convexity.** γ(φ) = ρ(φ)e^{iφ} is a simple closed analytic curve. Its curvature is
  κ̃/(ρ² + ρ′²)^{3/2} > 0, and a simple closed plane curve of positive curvature bounds a strictly convex region (Hopf's
  Umlaufsatz; e.g. do Carmo, *Differential Geometry of Curves and Surfaces*, §1-7).
- **Inclusions.** K is star-shaped about 0 with radial function ρ, so tB ⊂ K iff t ≤ min ρ, and K ⊂ tB iff max ρ ≤ t.
- **Radial gap.** ρ_{R_{π/2}K}(φ) = ρ(φ − π/2), so sup_φ |ρ_K − ρ_{R_{π/2}K}| ≥ |ρ(π/2) − ρ(0)|.

### 2.3 Sup of |D| over a continuum (`blcert.py`, `certify.py`; python-flint arb balls, 400 bits)
This is a real-variable Taylor model with a Lagrange remainder. Cover [0, π/4] by X_j = [θ_j − h, θ_j + h], with θ_j = (2j + 1)h,
h = 2⁻¹², j = 0, …, 1608. The check 2·1609·h > π/4 is done rigorously.
- **Taylor coefficients of r at a point or ball ψ.** First enclose Φ(ψ) by a bracket [x − δ, x + δ] with g₊(x − δ) < min ψ and
  g₊(x + δ) > max ψ; this is valid because g₊ is increasing. Next, compute the Taylor coefficients of ρ at that ball, ρ_n =
  Σ c_k kⁿ/n! cos(kφ + nπ/2). Then use ball power-series arithmetic: R = √(P² − 1), A = arctan R, G(τ) = τ + A(τ) − A(0),
  T = G^{−1} (series reversion), and r(ψ + t) = R(T(t)) (series composition). This is the Taylor series of the inverse function and
  of the composition. When ψ is a ball, each output coefficient encloses the true Taylor coefficient of r at every point of ψ,
  because the coefficients depend only on Φ(ψ), and that lies in the bracket.
- **On X_j.** D(θ_j + t) = Σ_{n<N} D_n(θ_j) tⁿ + D_N(ξ) t^N for some ξ ∈ X_j, by Taylor's theorem with Lagrange remainder; D is
  real-analytic. D_n(θ_j) comes from four point series, using r(−ψ − t) = Σ(−1)ⁿ r_n(−ψ) tⁿ. The remainder is bounded with no
  cancellation used: |D_N(ξ)| ≤ Σ over the four arguments (X_j, −X_j, X_j + π/2, −X_j − π/2) of sup |r_N|, from the ball
  series. The polynomial part is bounded by ball Horner evaluation on 4 sub-balls covering [−h, h].
- N = 30. Checks of correctness (not used in the proof): the Taylor polynomial reproduces direct evaluations of D(θ_j + t) to
  10⁻¹²⁰, and it reproduces ℓ_K to within the expected truncation error.

### 2.4 Independent point check (`crosscheck_iv.py`; mpmath iv, 440 bits)
This uses a different library and different formulas: no Φ, no series, and no symmetry of ρ. For K, with coefficients c_k, and
separately for R_{π/2}K, with coefficients (−1)^{k/2} c_k, both chord ends on L_θ are found as roots of
ρ(φ)cos(φ − θ) − 1 on (θ − π/2, θ) and (θ, θ + π/2). Each root is validated by an interval Newton step N(Y) ⊂ Y. The chord
length is the Euclidean distance |P − Q|.

## 3. Results for the named file `hp_gn_coeffs_d0.08_M128_rigorous_N480.txt`
Global properties (`code_blind_phase2/global_M128.txt`). Both libraries give the same result; the arb bounds are:

| property | certified bound | required | holds |
|---|---|---|---|
| (G1) min ρ | ≥ 1.33797753 (iv: ≥ 1.33797761) | ≥ 1.3379 | yes |
| (G2) max ρ | ≤ 1.49796831 (iv: ≤ 1.49796819) | ≤ 1.498 | yes |
| (G3) min (ρ² + 2ρ′² − ρρ″) | ≥ 1.39993 (iv: ≥ 1.40028) | > 0 | yes, so K is strictly convex |
| (G4) sup \|a′\| | ≤ 0.140937 | < 1 | yes |
| (G5) ρ(0) − ρ(π/2) | = 0.15999015725786396653 ± 2·10⁻²¹ | ≥ 0.1599 | yes |

The chord defect (arb: `cert_M128_part0.txt`, `cert_M128_part1.txt`; 1609 subintervals, run on 2 cores in 110 s) gives
- **sup_θ |D(θ)| ≤ 3.7629180·10⁻⁵⁸** (rigorous, for all θ). The largest remainder term is ≤ 3.9·10⁻¹⁰⁵.
- **|D(0.776611328125)| ≥ 3.7620759·10⁻⁵⁸** (rigorous lower bound at a node).
- The mpmath-iv-only certificate of §5 (`cert_iv_M128_part{0,1}.txt`, 260 s on 2 cores) gives the same numbers:
  sup_θ |D| ≤ 3.762917996·10⁻⁵⁸ and |D(0.776611328125)| ≥ 3.762075918·10⁻⁵⁸, with remainder ≤ 2.4·10⁻¹⁰⁵.

So for this file the supremum lies in [3.7620·10⁻⁵⁸, 3.7630·10⁻⁵⁸], and **the claimed bound 2.44·10⁻⁹⁰ is false for this file** (by a
factor of about 1.5·10³²). The independent mpmath iv check (`crosscheck_iv_M128.txt`) gives D(0.776611328125) ∈ [3.76207591752·10⁻⁵⁸,
3.76207591752·10⁻⁵⁸]. It agrees with the arb series value (`points_arb_M128.txt`) to 12 significant digits on D and 25 on ℓ_K
at all 11 test points, including θ = 1.0, π/2, 2.5, 4.0 and 5.9, which lie outside [0, π/4] and so also test the symmetry reduction.
My values are consistent with the file's own header, which reports node values ≈ 3.758·10⁻⁵⁸ and a bound of 3.29·10⁻⁵⁷.

## 4. Results for `hp_gn_coeffs_d0.08_M256_rigorous_N600.txt` (the file the 2.44·10⁻⁹⁰ claim belongs to)
The file has 129 coefficients, k = 0, 2, …, 256, all even, with about 150 significant digits. Its header's result line reads
"sup_theta |ell_K - ell_RK| <= 2.43760e-90", from 1201 nodes, strip 0.2, aliasing tail 2.2·10⁻¹⁰³ and a Lebesgue constant below
9. This matches the description of Theorem 3 in `AUDIT.md`.

Global properties (`global_M256.txt`). Both libraries agree with each other, and with M128 to the digits shown; the two bodies
differ only at the 10⁻⁴⁵ level.

| property | certified bound | required | holds |
|---|---|---|---|
| (G1) min ρ | ≥ 1.33797753 (iv: ≥ 1.33797761) | ≥ 1.3379 | yes |
| (G2) max ρ | ≤ 1.49796831 (iv: ≤ 1.49796819) | ≤ 1.498 | yes |
| (G3) min (ρ² + 2ρ′² − ρρ″) | ≥ 1.39993 (iv: ≥ 1.40028) | > 0 | yes, so K is strictly convex |
| (G4) sup \|a′\| | ≤ 0.140937 | < 1 | yes |
| (G5) ρ(0) − ρ(π/2) | = 0.15999015725786396653 ± 2·10⁻²¹ | ≥ 0.1599 | yes |

The chord defect was certified three times; all three covers cover [0, π/4]:

| run | library | h | N | sub-balls | sup_θ \|D\| ≤ | max node \|D(θ_j)\| ≥ | max remainder | time (2 cores) |
|---|---|---|---|---|---|---|---|---|
| `cert_M256_part{0,1}.txt` | arb, 400 bits | 2⁻¹² | 30 | 4 | **2.7214516·10⁻⁹¹** | 2.7174334·10⁻⁹¹ (θ = 0.770263671875) | 3.9·10⁻¹⁰⁵ | 129 s |
| `cert_M256_alt_part{0,1}.txt` | arb, 448 bits | 2⁻¹¹ | 40 | 8 | 2.7253773·10⁻⁹¹ | 2.7145087·10⁻⁹¹ | 8.6·10⁻¹²⁷ | 76 s |
| `cert_iv_M256_part{0,1}.txt` | mpmath iv, 400 bits | 2⁻¹² | 30 | 4 | **2.721449962·10⁻⁹¹** | 2.717433372·10⁻⁹¹ | 2.4·10⁻¹⁰⁵ | 406 s |

So **sup_θ |ℓ_K(θ) − ℓ_{R_{π/2}K}(θ)| ≤ 2.73·10⁻⁹¹ < 2.44·10⁻⁹⁰** for this body, certified twice with independent libraries. The node
values show the supremum is at least 2.717·10⁻⁹¹. So the true value lies in [2.717, 2.722]·10⁻⁹¹, and the claimed 2.44·10⁻⁹⁰ is
correct and conservative by a factor of about 9. That factor matches the constructor's Lebesgue factor, as reported in the header.
Point values (`points_arb_M256.txt` and `crosscheck_iv_M256.txt`, 7 points, including θ = 1.0, 2.5 and 4.0 outside [0, π/4])
agree between the two implementations to 12 digits on D and 25 on ℓ_K. At the maximising nodes
(`crosscheck_iv_M256_argmax.txt`, `points_arb_M256_argmax.txt`), the direct-chord iv computation and the arb series agree:
D(0.770263671875) = −2.71743337212·10⁻⁹¹, D(0.780517578125) = 2.71456504907·10⁻⁹¹ and D(0.391357421875) = −2.2789654333·10⁻⁹¹.

## 5. The second, library-independent certificate (`certify_iv.py`)
It uses only mpmath iv and my own interval power-series routines: products, square root, division, reversion by a power table
(O(N³)) and composition. It also changes the formulas, so that it tests the reductions used by the arb code:
- ℓ_K(θ) = R(Φ₊(θ)) + R(Φ₋(θ)). Both chord ends are expanded at θ itself, so the identity r̃(θ) = r(−θ) is not used.
- ℓ_{R_{π/2}K} is computed from the rotated body's own coefficients (−1)^{k/2} c_k, so the identity ℓ_{R_{π/2}K}(θ) = ℓ_K(θ − π/2)
  and the π-periodicity are not used inside D.
- No arctan or arccos of intervals is used. G(τ) = τ ± (a(φ₀ + τ) − a(φ₀)) comes from integrating the series of
  a′ = ρ′/(ρR). The root brackets are checked through the sign of ρ(φ)cos(φ − ψ) − 1. For φ on the correct side of ψ and within
  π/2 of it, this is equivalent to the sign of g_±(φ) − ψ; the side condition is asserted.

The only facts shared with the arb code are the cover of [0, π/4] (with the symmetry reduction of §2.1, item 6, which is exact)
and the Lagrange-remainder scheme. On the common subintervals the two codes agree on node values, polynomial bounds and
remainders to the printed digits.

## 6. Sanity checks (not part of the proof)
- `sanity_enclosure_M256.txt`: 2635 pairs (sample point ξ ∈ X, coefficient index n ≤ 30) at 5 balls X. Every point coefficient
  r_n(ξ) lies inside the ball enclosure r_n(X). The enclosures are 10–50 times wider than the point values, which is harmless
  because they only enter through the factor h^N ≈ 10⁻¹⁰⁸.
- Taylor polynomials of D at θ_j reproduce direct evaluations of D(θ_j + t) to 10⁻¹²⁰ for |t| ≤ 10⁻² (M128).
- D oscillates on a scale of about 0.01 in θ. Its Taylor coefficients behave like |D|·νⁿ/n! with ν of order 200–400, which is
  why each subinterval is short (h = 2⁻¹²) and why the polynomial part is bounded on sub-balls instead of by Σ|D_n|hⁿ.

## 7. Remark on the radial gap
The gap statement is about sup_φ |ρ_K − ρ_{R_{π/2}K}| ≥ ρ(0) − ρ(π/2) ≥ 0.1599. The same bound holds for the Hausdorff distance.
K is symmetric in both axes and strictly convex with a smooth boundary, so the tangents at (ρ(0), 0) and (0, ρ(π/2)) are
perpendicular to the axes. Hence h_K(e₁) = ρ(0) and h_K(e₂) = ρ(π/2), so h_{R_{π/2}K}(e₁) = h_K(−e₂) = ρ(π/2), and therefore
d_H(K, R_{π/2}K) ≥ |h_K(e₁) − h_{R_{π/2}K}(e₁)| ≥ 0.1599.

## 8. Scope and caveats
- **What is certified.** For each of the two bodies: strict convexity, the two inclusions, the radial gap, and an upper bound for
  sup_θ |ℓ_K − ℓ_{R_{π/2}K}| over all real θ, not only at sample points. The bound is 2.73·10⁻⁹¹ for M256 and 3.77·10⁻⁵⁸ for M128.
  There is also a rigorous lower bound at one node for each body, so both suprema are known to within 0.2%.
- **Trusted base.** The proof relies on the outward-rounded primitives of python-flint/arb and of mpmath iv (field operations,
  sqrt, cos, sin, and series reversion and composition in arb), and on my code implementing §2 correctly. Two independent
  implementations agree to the printed digits, in different libraries, with the formulas changed as in §5. A direct-chord
  computation that uses no series agrees at 21 points. Taken together, these make an implementation error unlikely.
- **Definition.** The task message describes ℓ_K as "the chord of a fixed outer body cut by the tangent line to K". I followed the
  first-pass definition, as the task instructs: chords of K cut by the tangent lines of the inner unit disc B (§1.1). That is the
  Barker–Larman setting, with B ⊂ int K.
- **Blindness.** The constructor's phase-2 write-up and scripts were not read, so I compared only against the numbers printed in the
  two data headers. My node values agree with the header values: M128 has 3.758·10⁻⁵⁸ (header) against 3.762·10⁻⁵⁸ (mine) on a
  different grid; M256 has 2.716·10⁻⁹¹ against 2.717·10⁻⁹¹. My suprema are below the headers' final bounds (3.29·10⁻⁵⁷ and
  2.4376·10⁻⁹⁰), by roughly the Lebesgue factor of about 9 that the headers report.
- **Reproduction** (from `code_blind_phase2/`, with F the coefficient file):
  `python3 global_checks.py F 1.3379 1.498 0.1599 OUT`;
  `python3 certify.py F 12 30 400 0 805 OUT0 4` and `... 805 1609 OUT1 4` (arb);
  `python3 certify_iv.py F 12 30 400 0 805 OUT0 4` and `... 805 1609 OUT1 4` (iv);
  `python3 crosscheck_iv.py F OUT θ…` and `python3 points_arb.py F OUT θ…`;
  `python3 sanity_enclosure.py F OUT`.
