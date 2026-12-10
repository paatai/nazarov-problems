# Blind reconstruction B — uncentered-maximal-dimension (N029), second pass

Level 1 (statements R1–R6 of `blind_statements_B.md` only). Read: `ROLES.md`, `blind_statements_B.md`, `NOTE.md`, `AUDIT.md`,
`paper/uncentered-maximal-dimension/main.tex`, and the two certificate DATA files `code_B/cert_inside_L128_g16_h1.txt`,
`code_B/cert_cross_L128_g16_h1.txt`. Not read: `constructor_B.md`, any other file in `code_B/` (scripts, json, logs, README),
any `audit_hostile_*.md`, the paper audits, git history. Scratch code and outputs: `code_blind_B/`.

STATUS: COMPLETE (started 2026-12-10 00:02 UTC; final update 00:35 UTC). Verdict at the end: R1–R6 all reconstructed, none false.

| item | status |
|---|---|
| R1 (a) duality / (b) finite reduction | (a) PROVED (extra hypothesis: w bounded — automatic for cell-constant w); (b) PROVED, in the per-side form below |
| R2 (inside certificate, FPL_{2,1} false) | VERIFIED by own exact checker: 65,528 families + 32,503 integer squares, 0 violations; ∫w = 8590395169/524288 = \|V_*\| + 2.878480911…; max excess over nondegenerate admissible squares −8.23·10⁻⁷ |
| R4 (crossing certificate, LSA_1 false) | VERIFIED by own exact checker: 52,288,872 families (incl. 835,936 hole-crossing, 51,387,408 leaving [0,128]²), 0 violations; ∫f = \|V_*\| + 249785/2^20 = \|V_*\| + 0.238213539…; LSA_1 fails in every n ≥ 2 |
| R6 (2^{n/2} positive result) | PROVED (dyadic stopping time, density threshold 2^{−n/2}); no extra hypothesis |
| R3 (higher dimensions) | PROVED via a certificate-free slicing transfer lemma; FPL_{n,C} fails for all C < 1 + 1.4541·10⁻⁵, every n ≥ 2 |
| R5 (restricted inequality) | PROVED for all t ∈ (0, 3/4] (indeed t ≤ 1/max f ≈ 0.75056), every n ≥ 2 |

## Data (observed)
Each certificate file: 3 comment lines (header JSON with T = 2^20, K = 20, E = 20, so w = w_int/2^20), 128 lines `#V` with the
cell mask (row i, column j; cell [i,i+1]×[j,j+1]), then 128 lines of 128 integers `w_int`. My loader checks the shapes. In both files
the non-V cells are exactly (55,63) and (72,63), i.e. the holes (55,56)×(63,64) and (72,73)×(63,64) of V_*; |V_*| = 16382; w_int = 0
on both hole cells; w_int ≥ 0 everywhere. Inside file: max w = 4913403/2^20 ≈ 4.6858. Crossing file: max w = 698525/2^19 ≈ 1.332331 < 4/3.

## R1 — duality and the finite check

Notation: V a voxel set (finite union of closed unit lattice cells), Z = R² \ int V = union of the closed non-V cells (a point of
∂V lies on a cell of V and on a non-V cell). Admissible (inside) square: closed Q ⊂ V with Q ∩ ∂V ≠ ∅. Since Q ⊂ V gives
int Q ⊂ int V, the contact lies on ∂Q.

### R1(a) [PROVED, extra hypothesis W := ‖w‖_∞ < ∞]
**Crossing-control lemma.** Let w ≥ 0 be bounded on V and satisfy ∫_Q w ≤ |Q| for every admissible Q. Then for every closed square
Q ⊄ int V of side s, with ρ := |Q \ V|,
  ∫_{Q∩V} w ≤ |Q| + K s √ρ,  K := W·max(4, √|V|).
*Proof.* ρ = 0: Q \ V is relatively open in Q, so Q ⊂ V; Q ⊄ int V gives Q ∩ ∂V ≠ ∅, so Q is admissible. ρ ≥ 1:
∫_{Q∩V} w ≤ W min(s², |V|) ≤ W s √|V| ≤ K s √ρ. 0 < ρ < 1: let C be a closed non-V cell with |Q ∩ C| > 0, Q ∩ C = I × J, |I| = a,
|J| = b, ab ≤ ρ < 1. If a < 1 the interval I is cut by a vertical side of Q, so every point of Q ∩ C is within horizontal distance a of
that side; similarly for b. Hence every point of Q ∩ C is at ℓ∞-distance ≤ min(a,b) ≤ √ρ from ∂Q (if a = 1 then b ≤ ρ ≤ √ρ). A closed
non-V cell meeting int Q has |Q ∩ C| > 0, so with d = √ρ the open concentric square of side s − 2d misses Z, i.e. lies in int V, and its
closure Q_{s−2d} ⊂ V. If s ≤ 2d then ∫_{Q∩V} w ≤ W s² ≤ 2W s √ρ. If s > 2d let r* = max{r ≤ s : Q_r ⊂ V} (concentric squares,
closed condition), r* ≥ s − 2d > 0, r* < s since Q ⊄ V. Taking z_r ∈ Q_r \ V for r ↓ r* and a limit point gives a point of
Q_{r*} ∩ cl(R² \ V) ⊂ ∂V, so Q_{r*} is admissible and ∫_{Q∩V} w ≤ |Q_{r*}| + W(s² − r*²) ≤ |Q| + 4W s d. ∎

**Proof of R1(a).** Let (Q_i, λ_i) be a cover: Q_i ⊄ int V, Σλ_i 1_{Q_i} ≥ 1 a.e. on V, Σλ_i|Q_i| ≤ (1+η)|V|. Then
ρ_i := |Q_i \ V| satisfy Σλ_iρ_i = Σλ_i|Q_i| − ∫_V Σλ_i1_{Q_i} ≤ η|V|. By Tonelli, the lemma and Cauchy–Schwarz,
  ∫_V w ≤ Σλ_i ∫_{Q_i∩V} w ≤ (1+η)|V| + K (Σλ_i s_i²)^{1/2} (Σλ_iρ_i)^{1/2} ≤ (1+η)|V| + K|V|√(η(1+η)).
If V were 1-coverable, letting η → 0 gives ∫w ≤ |V|. So ∫w > |V| ⟹ V is not 1-coverable. ∎
(Quantitatively this only excludes C < 1 + O((m/(K|V|))²); for V_* that is ≈ 1 + 10⁻¹³. The crossing certificate of R4 gives
directly — no limit — that every cover by squares ⊄ int V_* costs ≥ ∫f = |V_*| + 0.2382, i.e. V_* is not C-coverable for
C < 1 + 1.454·10⁻⁵. So R4's certificate alone already proves FPL_{2,1} false, with a much better constant.)

### R1(b) [PROVED; precise finite reduction]
Let w be constant on cells (w = 0 off V). Fix s > 0 and write Q = [x, x+s] × [y, y+s], F(Q) = ∫_Q w − s².
1. ∫_Q w = Σ_c w_c ℓ_x(c) ℓ_y(c) with ℓ_x(c) = |[x,x+s] ∩ [a,a+1]| piecewise affine in x with breakpoints x ∈ Z ∪ (Z − s); so F is
   bilinear on each face of the arrangement {x ∈ Z ∪ (Z−s)} × {y ∈ Z ∪ (Z−s)}.
2. Inside admissibility forces a side of Q onto a lattice line: if the contact point lies on a side on a non-lattice line, it lies on a
   boundary edge crossing that side transversally, and Q would enter the open non-V cell next to that edge unless the contact is at a
   corner of Q whose other side is on the lattice line. So admissible ⟹ x ∈ Z or x + s ∈ Z or y ∈ Z or y + s ∈ Z (lines of the
   arrangement). On such a line (say x = i), within an open 1-face in y the set of cells met by int Q and the set of boundary lattice
   points on ∂Q are constant, so admissibility is constant there; the admissible set is closed; F is affine on each closed face. Hence
   the maximum over admissible squares of side s is attained at a breakpoint, i.e. at a square with a **lattice corner**.
3. Lattice corner p, orientation o (p = lower-left/lower-right/upper-left/upper-right corner), m = ⌊s⌋, θ = s − m ∈ (0,1). With S = sum of
   w over the m×m block at p, R = sum over the 2m cells of the L-shaped rim of the (m+1)-block, c = the far corner cell,
     F = q(θ) = (S − m²) + (R − 2m) θ + (c − 1) θ².
   For θ ∈ (0,1) admissibility does not depend on θ: (inside) the (m+1)-block lies in V and one of the 2m+1 lattice points on the two
   sides through p at distance ≤ m from p lies in ∂V (equivalently: a non-V cell in the rim of the (m+2)-block behind p);
   (crossing, R4) the (m+2)-block of closed cells around the square contains a non-V cell. Since sup over (0,1) of q equals
   max over [0,1] (continuity), the check per family is max_{θ∈[0,1]} q ≤ 0: endpoints q(0), q(1) and, if c < 1 and
   0 < R − 2m < 2(1 − c), the vertex value q(0) + (R − 2m)²/(4(1 − c)). In integers (units 2^−20) the vertex test is
   4(D − c)(S − m²D) + (R − 2mD)² ≤ 0, D = 2^20.
4. Integer squares (s ∈ Z) are checked separately (inside: k-block in V and a lattice point of ∂Q in ∂V; crossing: they are the
   θ = 0 endpoints of families with the same admissibility test). m = 0 covers all squares of side < 1: they force c ≤ 1 for every cell
   with a vertex in ∂V (inside), resp. with a vertex on a non-V cell (crossing) — this includes squares touching ∂V only at a corner.
5. Crossing version: the admissible set {Q meets a closed non-V cell} = ∪_c [a − s, a + 1] × [b − s, b + 1] is a union of closed
   arrangement faces, F is bilinear on each, so again the max is at a lattice-corner square; squares far away have F = −s², and squares of
   side ≥ 128 have F ≤ ∫f − s² < 0, so corners in [−128, 256]² and m ≤ 128 suffice.
So the certificate condition is a finite check, as claimed in R1(b).

## R2 — own exact checker on `cert_inside_L128_g16_h1.txt` [VERIFIED]
Code: `code_blind_B/blind_check.py` (numpy int64 with an asserted overflow bound |values| < 2^61, exact maxima with `Fraction`),
independent pure-Python/Fraction re-enumeration `code_blind_B/blind_check_details.py`, category maxima
`code_blind_B/blind_check_categories.py`; outputs `*_out.txt`, `*_log.txt`. No floating point in any decision.
- admissible lattice-corner families (p, o, m) checked: **65,528** (same count from two independent formulations of admissibility);
  7,313 of them have an interior vertex; **violations: 0**.
- admissible integer squares checked: **32,503**; violations 0; max excess −1/2^20 (unit square [0,1]²).
- max of ∫_Q w − |Q| over admissible squares of side ≥ 1: **−865589/1051117748224 ≈ −8.23·10⁻⁷** (corner (72,64), on top of the right
  hole, m = 1, θ ≈ 0.2501). Side < 1: every cell with a vertex in ∂V (524 cells) has w ≤ 1 − 2^−20, so F = (c − 1)θ² < 0. The supremum
  0 is approached only by squares shrinking to a point.
- ∫w = 17180790338/2^20 = 8590395169/524288 = **16384.878480911…** = |V_*| + 1509153/524288 = |V_*| + **2.878480911…** (matches the claim).
- brute force (exact rationals, admissibility from the definition): 67,048 squares near the holes, outer corners and edges (1/8-grid,
  sides 1/8…3, plus 40,000 random squares with odd denominators, sides 1/37…237): 306 inside-admissible, none positive, max −9/2^26.
- targeted test of the reduction (`code_blind_B/blind_check_offlattice.py`): 200,000 inside-admissible squares with a side on a lattice
  line through ∂V_* (along both hole edges from all four sides, single-corner contacts, outer boundary; random rational positions;
  177,628 without a lattice corner; 140,340 of side ≥ 1, 59,660 of side < 1): 0 exceed the reduction's prediction; max F = −1/2^20
  (side ≥ 1), −7.3·10⁻¹⁴ (side < 1).
With R1(a) (w bounded by 4.686): V_* is not 1-coverable, so FPL_{2,1} is false. [VERIFIED]

## R4 — crossing certificate and LSA_1 [VERIFIED]
**Lemma.** f ≥ 0, f = 0 off V, ∫_Q f ≤ |Q| for all closed Q ⊄ int V, ∫f > |V| ⟹ ∫_{Mf>1} f > |{Mf > 1}|.
*Proof.* If x ∉ int V, every closed square containing x is ⊄ int V, so Mf(x) ≤ 1; thus U := {Mf > 1} ⊂ int V (U is open: a square
with average > 1 can be enlarged slightly keeping average > 1, and then contains a neighbourhood of x). By Lebesgue differentiation
f ≤ Mf a.e., so f ≤ 1 a.e. on V \ U. Hence ∫_U f ≥ ∫_V f − |V \ U| > |V| − |V \ U| = |U|. ∎
**Checker** (same reduction, crossing admissibility, corners in [−130, 258]², m ≤ 128): **52,288,872** admissible families
(65,528 inside V touching ∂V, 835,936 crossing a hole, 51,387,408 leaving [0,128]²), 75,351 with an interior vertex, **violations 0**.
Max excess over nondegenerate squares: inside-V −24797/50385125376 ≈ −4.92·10⁻⁷; crossing a hole −1/2^18 ≈ −3.81·10⁻⁶; leaving
[0,128]² −1/2^20 ≈ −9.54·10⁻⁷; side < 1: all 524 cells sharing a vertex with a non-V cell have w ≤ 1 − 2^−20. Brute force: 37,393
crossing-admissible squares out of 67,048 tested, none positive (max −9/2^26). f = 0 on the holes. Independent pure-Python
re-enumeration of all hole-crossing families (`code_blind_B/blind_check_holes_pure.py`): 835,936 families, 0 violations, max
−1/262144 at the same square (corner (72,67), m = 3) — identical to the numpy result.
∫f = 17178021817/2^20 = **16382.238213539…** = |V_*| + 249785/2^20 = |V_*| + **0.238213539…** (matches).
So LSA_1 fails in R² (at t = 1, for this step function f; also for some f ∈ C_c^+: f is lower semicontinuous after a null change, take
continuous f_k ↑ f, then Mf_k ↑ Mf, {Mf_k > 1} ↑ U, and monotone convergence passes the strict inequality to some f_k).
**Every n ≥ 2.** F = f ⊗ 1_{[0,L]^{n−2}}. Cubes are Q' × Q'', ⟨F⟩_{Q'×Q''} ≤ ⟨f⟩_{Q'}, with equality if Q'' ⊂ [0,L]^{n−2}. A square
with ⟨f⟩_{Q'} > 1 has side ≤ ℓ := 129 (∫f < 129²). Hence U × [ℓ, L−ℓ]^{n−2} ⊂ {MF > 1} ⊂ U × [−ℓ, L+ℓ]^{n−2}, and
∫_{MF>1} F − |{MF>1}| ≥ (L−2ℓ)^{n−2} ∫_U f − (L+2ℓ)^{n−2}|U| = L^{n−2}(∫_U f − |U| − O(ℓ/L)) > 0 for L large. So LSA_1 fails
in every n ≥ 2. [PROVED, modulo the verified certificate]

## R6 — positive result with constant 2^{n/2} [PROVED, no extra hypothesis]
**Claim.** Every open U ⊂ R^n with 0 < |U| < ∞ has a countable cover by closed cubes Q_j ⊄ U with Σ_j 1_{Q_j} ≥ 1 everywhere on U and
Σ_j |Q_j| ≤ 2^{n/2}|U|.
*Proof (dyadic stopping time with density threshold θ = 2^{−n/2}).* Dyadic cubes are half-open, P = 2^{−k}(m + [0,1)^n); P̄ is the
closed cube. Call P *inner* if P̄ ⊂ U, and *dense* if P̄ ⊄ U and |P ∩ U| ≥ 2^{−n/2}|P|.
- For y ∈ U the dyadic cubes containing y form a chain; small ones are inner (U open), inner ones have |P| ≤ |U|, and children of
  inner cubes are inner; so there is a largest inner P_y ∋ y, and its parent P̂_y is not inner. Distinct maximal inner cubes are disjoint.
- Dense cubes have |R| ≤ 2^{n/2}|U|, so each lies in a maximal dense cube; maximal dense cubes R are pairwise disjoint.
- If a maximal inner P meets a maximal dense R, then P ⊂ R (R ⊂ P is impossible: R̄ ⊄ U, P̄ ⊂ U).
Family: (i) R̄ for every maximal dense R; (ii) for every maximal inner P not contained in any maximal dense cube, the closed cube N(P)
of side √2·ℓ(P) sharing with P̄ the corner of P̄ that is a corner of cl(P̂) (so P̄ ⊂ N(P) ⊂ cl(P̂)).
- *Admissible:* R̄ ⊄ U by definition. For (ii), P̂ is not inner and not dense (otherwise P ⊂ P̂ ⊂ some maximal dense cube), so
  |P̂ \ U| > (1 − 2^{−n/2})|P̂| = (2^n − 2^{n/2})ℓ^n = |P̂ \ N(P)|; hence |N(P) \ U| > 0 and N(P) ⊄ U.
- *Cover:* y ∈ U lies in a maximal dense R, or else in P_y, which then meets no maximal dense cube, so y ∈ P_y ⊂ N(P_y).
- *Cost:* Σ|R̄| ≤ 2^{n/2} Σ|R ∩ U| and Σ|N(P)| = 2^{n/2} Σ|P|; the sets R ∩ U and the cubes P of (ii) are pairwise disjoint subsets of
  U. Total ≤ 2^{n/2}|U|. ∎
(The constant balances the two costs: threshold θ costs 1/θ in (i) and θ2^n in (ii); θ = 2^{−n/2} equalises them.)
**Consequences.** LSA_{2^{n/2}}: for f ≥ 0, t > 0, U = {Mf > t} is open (enlarge a good closed cube slightly); if |U| = ∞ there is
nothing to prove, if U = ∅ both sides vanish; otherwise every Q_j contains a point where Mf ≤ t, so ⟨f⟩_{Q_j} ≤ t and
∫_U f ≤ Σ_j ∫_{Q_j} f ≤ t Σ_j|Q_j| ≤ 2^{n/2} t|U|. Layer cake + Tonelli + Mf ≥ f a.e. give ‖M_cube f‖_p^p ≥ (p/C)∫t^{p−2}∫_{Mf>t}f
= (p/((p−1)C))∫f(Mf)^{p−1} ≥ p/((p−1)2^{n/2}) ‖f‖_p^p with C = 2^{n/2}. In the plane C = 2 and p/(2(p−1)) > 1 iff p < 2, so
ε*_cube(2,p,1) ≥ (p/(2(p−1)))^{1/p} − 1 > 0 for 1 < p < 2 (in R^n: for p < 2^{n/2}/(2^{n/2} − 1)). [PROVED]
In particular FPL_{n,2^{n/2}} holds in the strong form η = 0 with unit weights (a voxel set differs from its interior by a null set).

## R3 — FPL_{n,1} fails for every n ≥ 2 [PROVED, modulo the verified certificates]
**Transfer lemma (slicing; certificate-free).** Let V ⊂ R^d be a voxel set such that every cover of V (cubes ⊄ int V, Σλ_i1_{Q_i} ≥ 1
a.e. on V) costs ≥ C₀|V|. Let s* = diam_∞(V) (a closed cube inside the open set int V can be enlarged inside int V, so its side is
< s*) and L > 2s* an integer. Then every cover of the voxel set
V_L = V × [0,L]^k ⊂ R^{d+k} costs ≥ C₀(1 − 2s*/L)^k |V_L|.
*Proof.* A cube is Q' × Q'' (Q' ⊂ R^d, Q'' ⊂ R^k, same side). Given a cover (Q_i, λ_i) of V_L, by Fubini for a.e.
y ∈ Y := [s*, L − s*]^k the cubes with y ∈ Q''_i give Σλ_i1_{Q'_i} ≥ 1 a.e. on V. For such i, Q'_i ⊄ int V: otherwise
side(Q'_i) < s*, while Q_i ⊄ int V_L = int V × (0,L)^k forces Q''_i ⊄ (0,L)^k, and Q''_i ∋ y then has side ≥ dist_∞(y, R^k∖(0,L)^k) ≥ s*.
So Σ_{i: y∈Q''_i} λ_i|Q'_i| ≥ C₀|V| for a.e. y ∈ Y; integrating, Σλ_i|Q_i| ≥ Σλ_i|Q'_i||Q''_i ∩ Y| ≥ C₀|V|(L − 2s*)^k. ∎
**Application.** For V_* every cover costs ≥ ∫f = |V_*| + 0.2382… (crossing certificate of R4: ∫_V f ≤ Σλ_i∫_{Q_i} f ≤ Σλ_i|Q_i|), i.e.
C₀ = 1 + 249785/(2^20·16382) = 1 + 1.4541·10⁻⁵ (the inside certificate of R2 with R1(a) also gives some C₀ > 1, ≈ 1 + 10⁻¹³).
With s* = 128 and L → ∞: for every n ≥ 2 and every C < C₀, V_* × [0,L]^{n−2} is not C-coverable. Hence FPL_{n,1} fails for every
n ≥ 2, and even FPL_{n,C} fails for every C < 1 + 1.4541·10⁻⁵. (Alternative route: FPL_{n,1} ⟹ LSA_1 for f ∈ C_c^+ — the paper's
Theorem B(i), whose proof I re-derived — contradicts R4 in R^n; and a direct certificate F = f ⊗ 1_{[128, L−128]^{n−2}} also works: it
is a crossing certificate for V_* × [0,L]^{n−2}, since a cube with Q' ⊂ int V_* has side < 128 and if it leaves the slab it misses
[128, L−128]^{n−2}, and ∫F = (|V_*| + 0.2382)(L − 256)^{n−2} > |V_*|L^{n−2} for L large.)

## R5 — restricted inequality fails [PROVED for all t ∈ (0, 3/4], every n ≥ 2, modulo the verified crossing certificate]
Let W = max f = 698525/2^19 for the crossing certificate; 1/W = 524288/698525 ≈ 0.750564 > 3/4. Fix t ∈ (0, 1/W].
*n = 2.* Parameters κ ∈ (0,1), D₀ > 0, ε > 0 with 1/ε ∈ N, D₀ ∈ εN. Let G be the union of the ε-grid cubes P ⊂ V_* at ℓ∞-distance
≥ D₀ from R² ∖ int V_*. In each such P (inside the unit cell c) put a closed corner square E_P ⊂ P of area δ_c|P|,
δ_c = t(1−κ)f_c ≤ 1 − κ. Let E = ∪E_P (bounded, finite union of squares).
- A closed square Q ⊄ int V_* meeting E has side s ≥ D₀ (it contains a point of E and a point off int V_*).
- For every square Q of side s: |Q ∩ E| ≤ t(1−κ)∫_Q f + 8ε(s + 2ε) (ε-cubes inside Q contribute exactly t(1−κ)∫_P f; those meeting ∂Q
  number ≤ 8(s/ε + 2) and contribute ≤ ε² each). For Q ⊄ int V_* meeting E, ∫_Q f ≤ s² (R4), so |Q ∩ E| ≤ t s² once
  8ε(s+2ε) ≤ tκ s², which holds for all s ≥ D₀ if ε ≤ tκD₀/24.
- Hence M1_E ≤ t off int V_*, {M1_E > t} ⊂ int V_*, |{M1_E > t}| ≤ |V_*|.
- |E| = t(1−κ)∫_G f ≥ t(1−κ)(∫f − W·522(D₀+ε)) (the ρ-neighbourhood of ∂V_* inside V_* has area ≤ 522ρ for ρ ≤ 1/4). With
  κ = 10⁻⁶, D₀ + ε ≤ 10⁻⁴: (1−κ)(16382.2382 − 0.0696) > 16382.15 > |V_*|, so |E| > t|V_*| ≥ t|{M1_E > t}|.
So |{M1_E > t}| < |E|/t.
*n ≥ 3.* E' = E × [0,L]^{n−2}: a cube Q'×Q'' with |E' ∩ Q'×Q''| > t|Q'×Q''| has |E ∩ Q'| > t|Q'| and side < ℓ := √(|E|/t) + 1, so
{M1_{E'} > t} ⊂ {M1_E > t} × [−ℓ, L+ℓ]^{n−2} and |{M1_{E'} > t}| ≤ |{M1_E > t}|(L + 2ℓ)^{n−2} < |E|L^{n−2}/t = |E'|/t for L large. ∎
So R5 holds for **all** t ∈ (0, 3/4] (indeed all t ≤ 0.75056). Not established for t ∈ (0.7506, 1) (density t·f would exceed 1).

## Comparison and discrepancies
- I could not compare with the written proofs (`constructor_B.md` and the `code_B` scripts are off-limits for this role). The final
  paper `main.tex` predates these claims: it states that (FPL_{n,1}) is open, that LP found no counterexample, and lists the restricted
  inequality with constant 1 as an open consequence. If R1–R6 are adopted, the fractional tiling problem (`prob:fpl`, first two
  questions), the abstract, §4, Remark `rem:duality` and the discussion of Theorem B(iii) must be revised: FPL_{n,1} and LSA_1 are false for all n ≥ 2; the conditional route to p/(p−1) via
  Theorem B with C = 1 is closed (this does not disprove c_cube(n,p) = p/(p−1)).
- R1(b) as worded ("the supremum … is attained at squares with a lattice corner"): the right statement is per side length s (max over
  admissible squares of side s attained at a lattice-corner square), plus constancy of admissibility for θ ∈ (0,1) and separate integer
  squares. For both stored certificates the overall supremum over admissible squares is 0 and is not attained by any nondegenerate
  square (all cells touching ∂V or a hole have w ≤ 1 − 2^−20; side ≥ 1 maxima are −8.2·10⁻⁷ / −4.9·10⁻⁷).
- R1(a) needs w bounded (true here). Quantitatively, the inside certificate excludes only C < 1 + ~10⁻¹³, while the crossing
  certificate alone gives C < 1 + 1.454·10⁻⁵; R4's certificate therefore supersedes R2's for the conclusion "FPL_{2,1} false".
- No numerical discrepancy with the claims: ∫w − |V_*| = 1509153/524288 = 2.878480911…, ∫f − |V_*| = 249785/2^20 = 0.238213539…
  (both match the header values and R2/R4).

## Verdict (blind reconstruction B, level 1)
R1 VALID (extra hypothesis: w bounded, automatic here; R1(b) in the per-side form above). R2 VALID (own exact checker). R3 VALID
(slicing transfer lemma). R4 VALID (own exact checker, all crossing / outside squares). R5 VALID for all t ∈ (0, 3/4]. R6 VALID
(constant 2^{n/2}, honest cover, no extra hypothesis). Nothing found false.
