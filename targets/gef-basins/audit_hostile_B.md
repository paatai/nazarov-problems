# Hostile audit — Theorem B (gef-basins)

**Role:** hostile auditor (`targets/ROLES.md`).
**Version audited:** `constructor_B.md` as of 2026-12-06. This covers Theorem B, Props. D and B, Lemmas 2.1–2.7, 6.1 and
7.1–7.5. It also covers `code_B/ivlib.py`, `code_B/verify_D.py`, `code_B/verify_B.py`, and the certificate polylines
`scratch_B/verify_D_wall.txt` (727 vertices), `scratch_B/verify_B_W1.txt` (755) and `scratch_B/verify_B_W2.txt` (614).
**Assumed:** Theorem A (E S_0 = 8/3, E^0_max deg = 8, no saddle–saddle connections), recorded as verified in `AUDIT.md`.
**Own code:** `scratch_audit_B/`, written from scratch. It does not import anything from `code_B/`; it reads only the three
polyline files, which are part of the claimed proof.
**Scope of writes:** this file and `scratch_audit_B/` only, as instructed. No git write was run, and `AUDIT.md` was not
edited. The verdict below is ready to be transcribed there.

## Verdicts

| Part | Verdict |
|---|---|
| (i) Prop. D: double edge for every entire f with sup_{\|z\|≤3}\|f−g_D\| ≤ 1e-7 | **VALID** |
| (ii) Prop. B: bridge for every entire f with sup_{\|z\|≤3.5}\|f−g_B\| ≤ 1e-7; deg ≥ 3 and M ≤ deg−1 at its maximum | **VALID** (the bridge holds for every f in the ball; deg ≥ 3 and M ≤ deg−1 hold only on the almost-sure event Ω₀, which is how `constructor_B.md` states them; see R1) |
| (iii) Support lemma | **VALID** |
| (iv) N ≤ S (strict at a double edge), M ≤ deg, and the deduction P(N₀<S₀)>0, E N₀<8/3, Palm E M<8 | **VALID WITH FIXES**: F1, measurability of N₀ and of M (minor, fully specified in §4) |
| **Theorem B overall** | **VALID WITH FIXES** (F1 only). C1–C3 are recommended clean-ups of the submitted scripts. They do not block, because the independent certificate below does not rely on them. |

**No fatal error was found.** All computer-assisted inequalities of (i) and (ii) were re-certified from scratch. Two
independent interval libraries were used (python-flint arb at 128 bits; mpmath.iv at 80 bits), with exact normals, exact
rational geometry, a different grid and a different closing path. Everything passes at ε = 1e-7, and still passes with ε
enlarged 3000-fold (D) and 10⁴-fold (B).

---

## 1. What must be certified for every f in the ε-ball, and whether it is

Write f = g + h. Cauchy estimates on unit circles (Lemma 2.5) give |h| ≤ ε, |h′| ≤ ε and |h″| ≤ 2ε on |z| ≤ R−1. That is
|z| ≤ 2 for D (R = 3) and |z| ≤ 2.5 for B (R = 3.5). Every box evaluated through the perturbation model is certified to
lie in the open disk |z| < R−1; both of my libraries raise an error otherwise. The remaining evaluations, the Rouché and
|f′| > |z||f| checks, lie on D₊ ⊂ {|z| ≤ 1.59} by construction.

All geometric objects (boxes, walls, disks) are fixed and do not depend on f. Each inequality is proved for **all**
values (h, h′, h″) compatible with these bounds at each point. The deterministic lemmas are then applied to each f
separately.

| Object | Required for every f | Certified inequality (uniform in f) | Lemma |
|---|---|---|---|
| zero a₊ ∈ D₊ | exactly one zero, simple, no critical point of U_f in D₊, D₊ traps the descending flow | \|g\| > ε on ∂D₊ (Rouché); \|f′\| > \|z\|\|f\| on D₊; ⟨∇U_f, z−Z₀⟩ > 0 on ∂D₊ | 2.3 |
| saddle in Q (Q± for D, Q_s for B) | exactly one critical point, non-degenerate saddle; descending separatrices leave through the open left/right sides, ascending ones through the open top/bottom sides | Re w_f < −1 on Q, so det Hess = 1−\|w\|² < 0, U_xx < −2 and U_yy > 0; strict signs of U_x, U_y on the closed sides, so deg(∇U, Q) = −1 | 2.1 |
| maximum m ∈ D_m | exactly one critical point, a non-degenerate maximum, attracting every ascending trajectory that meets D_m | \|w_f\| < 1 on D_m (strict concavity; this check includes f ≠ 0); ⟨∇U_f, z−M₀⟩ < 0 on ∂D_m | 2.4 |
| separatrix ends at a₊ (D) / at m (B) | it enters a compact trap whose only singularity is in the disk | strict inflow on every closed boundary segment and arc (corners included); ∇U_f ≠ 0 and f ≠ 0 on a cover of trap∖int(disk); Jordan-curve topology from exact geometry | 2.2, 2.7 |
| other half | left separatrices (D), lower separatrix (B) | the ball is invariant under f ↦ f^R (g_D even with real coefficients) and f ↦ f* (g_B real) | 2.6 |

No trajectory of g is used in the proof. The walls were drawn from numerics of g, but only the certified inflow
inequalities enter, and they hold for every f in the ball. This is the robust trapping-region argument that the task asks
for. No Newton–Kantorovich step is needed, because location and non-degeneracy come from degree theory, Rouché's theorem
and strict concavity, all with f-uniform bounds.

**The uniformity argument is complete.**

---

## 2. Independent re-implementation

### 2.1 Design, and differences from `code_B/`

* **Perturbation bounds (arb, `alib.py`).** Using the exact identities
  L_f − L_g = (h′g − g′h)/(fg), f″/f − g″/g = (h″g − g″h)/(fg) and L_f² − L_g² = (L_f−L_g)(2L_g + L_f−L_g):
  * |L_f − L_g| ≤ dL = e₁/(|g|−e₀) + e₀|g′|/(|g|(|g|−e₀));
  * |w_f − w_g| ≤ dW = e₂/(|g|−e₀) + e₀|g″|/(|g|(|g|−e₀)) + dL(2|L_g| + dL);
  * here e₀ = e₁ = ε and e₂ = 2ε. Over a box I use a lower bound for |g| and upper bounds for |g′|, |g″|, |L_g|, and every
    predicate first requires |g| > e₀ to be certified.
  * `code_B` instead encloses f = g + [disc] directly. Both approaches are rigorous.
* **Second library (`ivcheck.py`, mpmath.iv).** It uses direct interval propagation, f = g + [−ε,ε]², f′ = g′ + [−ε,ε]²,
  f″ = g″ + [−2ε,2ε]², then L = f′/f and w = f″/f − L². It re-checks every predicate, including all cover cells.
* **Exact normals.** The normal of each wall segment is ±i(b−a) computed as an exact ball difference of the stored
  doubles. `code_B` forms it in double precision (see C1).
* **Exact geometry** with `fractions.Fraction` applied to the stored doubles:
  * simplicity of W₊, W₁ and W₂, including a test that adjacent segments do not fold back (see C2);
  * disjointness of W₁ and W₂;
  * "only the last segment meets the disk" and "last vertex inside the disk";
  * the ray premises of Lemma 2.7(a);
  * whether each cover cell meets the polygon (exact Liang–Barsky clipping).
* **Different closing path β.** I use the chord between the two last wall vertices, which are both strictly inside the
  disk, so β ⊂ D holds exactly (Lemma 2.7(b)). `code_B` uses 58 (D) and 28 (B) floating-point arc points (see C3).
* **Different cover.** The grid has h = 1/128, versus 0.02 in `code_B`.
  * Cells meeting the polygon are found exactly.
  * Cells whose centre is even–odd inside are found by a parity test. Such a centre lies at least h/2 from every edge, so
    the floating-point decision cannot be wrong.
  * A cell is skipped only if all four corners lie strictly inside the open disk (an exact test).
* **Circles** are covered for φ ∈ [0, 2π] using an arb enclosure of π. Segments are covered with exact dyadic
  parameters.

### 2.2 Results at ε = 1e-7 (`aud_D_1e-7.out`, `aud_B_1e-7.out`, `ivcheck_D.out`, `ivcheck_B.out`)

**Prop. D (`aud_D.py`).** All checks pass: 16,585 box evaluations in 3.7 s.

* **Geometry, exact.**
  * G0: w₀ = 0.01 + 0.28777i is the top-right corner of Q₊.
  * G1: Im w_k > 0 for all k.
  * G2: Re w_k > d_x for k ≥ 1.
  * G3: W₊ is simple, with no fold-back.
  * G4: only the last segment meets D₊, and the last vertex is inside (|w₇₂₆ − Z₀| = 0.14974 < 0.15).
  * G5: max Re w_k < Z₀ + r.
  * G6: the orientation premises (W₊ in the upper half-plane; J_r to the right of x = d_x).
  * G7: g_D has exactly one zero in D₊.
* **D1±.** Re w < −1 on Q₊ and on Q₋, plus the four side signs of each box: 3+4 boxes per box Q.
* **D2.** U_x < 0 on L = {0.01} × [−0.28777, 0.28777].
* **D3.** Descending inflow across W₊ and W₋ = conj(W₊), both certified directly with exact normals (2,644 boxes).
* **D4.** On the zero disk:
  * ⟨∇U, e^{iφ}⟩ > 0 on all of ∂D₊ (64 boxes);
  * |f′| > |z||f| on D₊ (484 boxes);
  * |g_D| > ε on ∂D₊ (64 boxes).
* **D5.** ∇U ≠ 0 and f ≠ 0 on 13,862 cells (494 meeting the boundary, 13,368 interior) covering P∖int D₊.

**Prop. B (`aud_B.py`).** All checks pass: 16,527 evaluations in 8.9 s.

* **Geometry, exact.**
  * G0: the walls start at the top corners of Q_s.
  * G1: Im > d_y after the first vertex.
  * G2: W₁ and W₂ are each simple.
  * G3: W₁ and W₂ are disjoint.
  * G4: only the last segments meet D_m, and the last vertices are inside.
  * G5: α_B ⊂ {Im ≥ d_y}, a computed check (not hard-coded).
* **B1.** Re w < −1 on Q_s and the four side signs.
* **B2.** Ascending inflow across W₁ (normal −i·d) and W₂ (normal +i·d): 1,367 boxes.
* **B3.** On the maximum disk:
  * ⟨∇U, e^{iφ}⟩ < 0 on all of ∂D_m (84 boxes);
  * |w| < 1 on D_m (4,762 boxes).
* **B4.** ∇U ≠ 0 and f ≠ 0 on 10,309 cells (917 meeting the boundary, 9,392 interior).

**mpmath.iv cross-check (`ivcheck.py`).** Every predicate passes, both for D (17,073 evaluations, including all 13,862
cells) and for B (20,539 evaluations, including all 10,309 cells).

### 2.3 Margins, negative controls, constructor's scripts, numerics

* **Robustness.** D passes at ε = 1e-5, 1e-4 and 3e-4 (`robust_D.out`). B passes at ε = 1e-5, 1e-4 and 1e-3
  (`robust_B.out`).
  * For D, a pointwise float scan of g_D shows which condition binds first. It is wall inflow on the first segments of
    W₊ next to the corner w₀, where ⟨∇U_g, i·d/|d|⟩ ≈ 3.8e-4 against dL ≈ 0.6ε, so failure is expected near ε ≈ 6e-4.
    Next come the side signs of U_y on Q±, where |U_y| ≈ 1e-3 because U_yy = −Re w − 1 ≈ 0.05 and d_y = 0.02; they would
    fail near ε ≈ 1.5e-3.
  * The saddle of g_D is close to degenerate: Re w(s₊) ≈ −1.051, so det Hess ≈ −0.105. The (D1) margin of about 0.04 is
    nonetheless about 2·10⁵ times dW ≈ 2e-7.
* **Negative controls** (`negctl.out`, `negctl_iv.out`). These are deliberately false statements; each must fail, and
  each does:
  * a flipped side sign;
  * a wall checked with the wrong-side normal, and with the wrong (ascending) flow;
  * Re w < −1 near a zero or near a maximum;
  * ∇U ≠ 0 on a cell containing the saddle or the maximum;
  * Rouché on a circle through the zero √2.05;
  * the inward condition on ∂D_m with the sign reversed;
  * |w| < 1 on the saddle box, or on a box containing the zero;
  * a box leaving the Cauchy disk (raises);
  * ε = 0.05 or 1e-2 on Q₊.

  One line of `negctl.out` prints True: Re w < −1 on Q₊ with ε = 1e-2. This is a true statement, since dW ≈ 0.02 is below
  the 0.04 margin. It is not a failure, and the side-sign condition correctly fails at that ε.
* **Constructor's scripts**, re-run read-only (`python3 -B verify_D.py --load`, `python3 -B verify_B.py --load`): both
  report ALL CHECKS PASSED, with 5,095 and 9,157 boxes (`constructor_verify_D.out`, `constructor_verify_B.out`).
* **Numerics (evidence only; `trace_sanity.py`, `trace_sanity.out`).**
  * Setup: random perturbations h = Σ_{k≤12} c_k z^k scaled so that Σ|c_k|R^k = ε; Newton's method for the critical
    points; separatrices traced with an 8th-order Runge–Kutta solver.
  * The double edge appears in 6/6 trials at each of ε = 1e-7, 3e-4, 3e-3 and 3e-2.
  * The bridge appears in 6/6 trials at each of ε = 1e-7, 1e-3, 3e-2 and 1e-1.

---

## 3. Line-by-line check of the proofs

**Lemma 2.1 (saddle box): correct.**
* Degree: the homotopy to A = (−(x−x_c), y−y_c) is legitimate because each side has one strictly signed component.
  Each critical point has index −1, so there is exactly one.
* The eigenvector for λ₋ has v_x ≠ 0. Otherwise Im w(s) = 0, and the eigenvalue would be U_yy > 0 ≠ λ₋.
* Strict convexity of y ↦ U(x_s, y) keeps the descending branch on one side of the vertical line through s, since
  U < U(s) along it.
* The closed top and bottom sides are excluded by the direction of the flow there; corners are included.
* The ascending case follows by exchanging x and y.

**Lemma 2.2 (trap): correct.** Both convex and reflex corners are handled. The hypotheses are met because f ≠ 0 on
every boundary piece: every flux predicate first certifies |g| > ε.

**Lemmas 2.3 and 2.4: correct.**
* 2.3: at a simple zero, d|z−a|²/dt = −2 + O(|z−a|).
* 2.4: strict concavity on a convex disk together with an inward gradient gives a unique interior maximum. LaSalle's
  principle then gives convergence.

**Lemma 2.5: correct.** Unit circles around points with |z| ≤ R−1 stay inside |z| ≤ R.

**Lemma 2.6: correct.** U_{f^R}(z) = U_f(−z̄); g_D has real coefficients and is even, and g_B is real.

**Lemma 2.7: correct.**
* (a) The θ-graph lemma applies because α ∩ D = {c₁, c₂}, which is certified exactly. The ray from the outer arc puts
  that arc on the unbounded component.
* (b) Parity: crossings of α ∪ β equal crossings of α ∪ A′ (odd) plus crossings of the closed curve β ∪ A′ ⊂ D (even
  for p ∉ D). This needs β ⊂ D (see C3).

**Prop. D: correct.**
* By G4, the last segment [w₇₂₅, w₇₂₆] crosses ∂D₊ exactly once, since one endpoint is strictly outside the disk and the
  other strictly inside.
* Orientation:
  * The leftward ray from d_x − δ misses J_r.
  * Inward normals: +1 on L, −i·d on W₊, i·conj(d) on W₋, and radially inward on the arc. These match D2, D3 and D4a,
    which I re-derived independently.
* Both right separatrices leave Q± through relative-interior points of L, where −∇U points into T′.
* T′∖int D₊ ⊂ (T∖D₊) ∪ ∂D₊ is free of zeros and critical points (D5 and D4). Hence each right separatrix terminates at
  a₊.
* The left separatrices follow from f^R, since R preserves Q± and swaps D±.
* a₊ ≠ a₋ and s₊ ≠ s₋, because the disks and boxes are disjoint.

**Prop. B: correct.**
* Orientation: the trap boundary, traversed as top side →, W₂, the long arc counterclockwise, then W₁ reversed, has
  T_a′ on its left. I checked this against the geometry: W₂ is the inner wall and W₁ the outer one, and the downward ray
  from S₀ + i(d_y−δ) misses the boundary.
* Inward normals: +i on the top side, +i·d on W₂, −i·d on W₁, and inward on the long arc.
* The upper ascending separatrix leaves through the open top side, where U_y > 0, and converges to the unique critical
  point m of T_a′.
* The lower separatrix follows from f*, since Q_s and D_m are invariant under conjugation.

**Lemma 6.1 (support): correct.**
* E|ξ| = √π/2 for a standard complex Gaussian. The tail estimate uses Markov's inequality.
* The head event has positive probability (positive Gaussian density) and is independent of the tail event.
* The three error terms sum to less than ε.
* Measurability: the supremum can be taken over a countable dense set.
* Also {sup < 10⁻⁷} ⊂ A_D, and likewise for A_B.

**Ω₀ (S0)–(S4): correct as sourced.**
* (S2): NSV Lemma 7.3 (`section7.tex`, label `lemma.17`) states that every oriented gradient curve starts at a critical
  point and terminates at a zero or a critical point, and that none escapes to or comes from infinity (long gradient
  curve theorem). So **both** directions are covered, which Lemma 7.5(ii) needs for ascending curves.
* (S3): C2 of Theorem A.
* (S4): from E Σ_{[0,1)²} S < ∞ and E Σ_{[0,1)²} deg = 8/(3π) < ∞, over countably many translates.
* (S0): every basin is bounded with a saddle on its boundary; each saddle lies on at most two basin boundaries; there are
  infinitely many basins.

**Lemma 7.1: correct.** It is only sketched (R2), but it is standard.

**Lemma 7.2: correct.**
* A neighbouring basin shares a gradient curve, which must be an ascending separatrix σ of some saddle s. By Lemma
  7.1(b), the two sides of σ lie in B(a₁(s)) and B(a₂(s)). So s has exactly one separatrix at a and one at b.
* The map b ↦ s is injective because b is determined by s.
* At a double edge (s₊, s₋), both saddles serve the single neighbour b, so one of them is unused. This gives the strict
  inequality, using S(a) < ∞ from (S4).
* This uses the NOTE §3 definition of S(a), which counts separatrices ending at a. With it, #{s : exactly one separatrix
  at a} ≤ S(a).

**Lemma 7.4: correct.**
* Each separatrix ending at m meets V_η in a single terminal arc, because U is monotone along it.
* deg(m) ≥ 1, because each basin is an increasing union of topological disks, hence simply connected.
* Sectors are connected and avoid the separatrices, so each lies in one basin. The basins meeting at m are exactly the
  basins of the sectors.

**Lemma 7.5: correct.**
* (i) int C and ext C are invariant, and δ_in, δ_out start on opposite sides of C, so a_in ≠ a_out.
* (ii) The claim ∂A(m) ⊂ Z_f ∪ ⋃_{s′∈S_m}({s′} ∪ δ(s′)) uses (S2) for ascending curves together with Lemma 7.1(c).
  * If S_m = {s}, then X = Z_f ∪ (closure of δ_in ∪ δ_out) ∪ {s} is an arc plus a closed discrete set, which does not
    separate the plane. So A(m) ⊃ ℂ∖X.
  * But by (S0) some saddle s″ ∉ X exists, and saddles are not in A(m). Hence |S_m| ≥ 2 and deg(m) ≥ 3.
* (iii) The cross-cut (σ₁ ∪ σ₂) ∩ V_η splits V_η into V_in and V_out. By Lemma 7.1(b) and the invariance of int C, the
  inner sides of σ₁ and σ₂ lie in B(a_in) and the outer sides in B(a_out).
  * A third separatrix τ (from s′ ≠ s) separates, on its own side, the two sectors adjacent to σ₁ and σ₂.
  * These are two distinct sectors in the same basin, so M ≤ deg−1.
* The bridge contributes 2 to deg(m), consistent with the NOTE definition (deg counts ascending separatrices ending at m).

**Deduction (Theorem B, §8): correct given F1.**
* *Stationarity.* T_p f is a centred Gaussian process with covariance e^{z ζ̄} and zero pseudo-covariance, so T_p f has
  the same law as f. Also U_{T_p f}(z) = U_f(z+p), so P(A_D^q) = P(A_D). Prop. D is deterministic and applies to T_q f;
  Ω₀ is used for f only.
* *Basin of the origin.* With q = −Z₀, D₊+q = {|z| ≤ 0.15} ⊂ B_f(a₊+q) by Lemma 2.3. So a₀ = a₊+q, which is an end of the
  double edge, and Lemma 7.2 gives N₀ ≤ S₀ − 1.
* *Expectation (i).* S₀ − N₀ ≥ 0 almost surely and E S₀ = 8/3 < ∞, so E N₀ = 8/3 − E(S₀−N₀) ≤ 8/3 − P(A_D).
* *Palm identification (ii).* q′ = (1+i)/2 − M₀ and D_m + q′ = {|z−(1+i)/2| ≤ 0.4} ⊂ [0,1)².
  * deg − M ≥ 0 at every maximum, and is ≥ 1 at the bridge maximum, so E Σ_{[0,1)²}(deg − M) ≥ P(A_B).
  * The subtraction is legitimate because E^0_max deg = 8 < ∞.
  * The §1.4 normalisation φ(m, f) agrees with Theorem A's φ(T_m f), because M_f(m) = M_{T_m f}(0) by covariance.
* *M versus deg.* M ≤ deg everywhere (Lemma 7.4), and at a bridge deg ≥ 3 and M ≤ deg − 1 (Lemma 7.5), always on Ω₀.

---

## 4. Fixes and remarks

**F1 (required, minor): measurability of N₀ and of m ↦ M(m).** `constructor_B.md` §1.3 marks this as [assumed]. Theorem
A's Lemma 6.2 (`constructor_A.md` §6.2) covers S, deg, the incidence measures μ^{SZ} and μ^{SM}, and the basin map, but
not N or M. Fix:

* On P′ := P ∩ {(S3)} (invariant under translations and phases, and containing a Borel set of full measure):
  * N_f(a) = #{b ∈ Z_f∖{a} : ∃ s ∈ S_f with n_f(s,a) = n_f(s,b) = 1};
  * M_f(m) = #{a ∈ Z_f : ∃ s ∈ S_f with n′_f(s,m) ≥ 1 and n_f(s,a) ≥ 1}.
* Why these hold:
  * The first identity: "⊂" is the proof of Lemma 7.2. For "⊃", Lemma 7.1(b) puts an ascending separatrix of s, which is
    a gradient curve, on ∂B(a) ∩ ∂B(b).
  * The second identity combines Lemma 7.4(iii), which says the basins at m are those of the sectors, with Lemma 7.1(b)
    at points of the separatrices near m. Every sector borders at least one separatrix, since deg ≥ 1.
* Both right-hand sides are countable combinations of Lemma 6.2's Borel objects:
  * first-capture enumeration of saddles, with discs D_j and located points x^S_{D_j};
  * the branch end-points E_ρ, E′_ρ;
  * Borel first-occurrence indicators to count distinct zeros.
* Hence g ↦ N_g(0)·1_{Z_g}(0) and g ↦ M_g(0)·1_{M_g}(0) have Borel versions.
* Then N₀ = φ_N(T_{a₀(f)} f) is measurable, by Lemma 6.2(c) and continuity of (w, f) ↦ T_w f. And
  Σ_{m∈M_f∩[0,1)²} M_f(m) is Borel, by Lemma 6.2(b).

**C1 (certificate clean-up, non-blocking): floating-point wall normals in `code_B`.** `verify_D.py` (lines 151–155) and
`verify_B.py` (lines 82–89) form d = b − a and ±1j·d in double precision before converting to balls.
* The difference is exact by Sterbenz's lemma when corresponding coordinates of a and b are within a factor 2 of each
  other. That fails where a coordinate changes sign: the walls of B cross Re z = 0.
* On such segments the scripts certify inflow for a normal rotated by about 1e-16, not for the exact normal.
* The audit certifies the exact normals (D3, B2).

**C2 (non-blocking): the (D6)/(B5) geometry is floating point.**
* `segments_simple` tests non-adjacent pairs with tolerance 1e-9.
* Adjacent segments are never tested for folding back onto each other, which would make the polyline non-simple.
* The audit's exact tests G2/G3 (both propositions) pass, including the fold-back test.

**C3 (non-blocking): β ⊂ D in Lemma 2.7(b).** The closing arc points z₀ + r e^{iφ} of the polygons in (D5)/(B4) are
floating-point values and may lie about 1e-16 outside the closed disk, whereas Lemma 2.7(b) needs β ⊂ D. The audit uses
the chord between the last wall vertices, both certified strictly inside, and the cover passes.

*Recommendation for C1–C3:* replace the float steps by exact arithmetic, or cite `scratch_audit_B/aud_D.py` and
`aud_B.py`.

**R1 (scope of (ii)).**
* The bridge holds for **every** f in the ball, because Prop. B is deterministic.
* "deg ≥ 3, M ≤ deg − 1" is **not** a property of every f in the ball. For g_B itself, s* is the only saddle, deg(m*) = 2,
  and the left descending separatrix of s* escapes to −∞.
* The statement holds for GEF samples in Ω₀, using (S0), (S2), (S3) and (S4).
* `constructor_B.md` states it correctly (Lemma 7.5 is conditional on (S0)–(S4)). The task's phrase "every f … forcing
  deg ≥ 3" must be read on Ω₀.

**R2.** Lemma 7.1 is sketched (Hartman–Grobman linearisation, continuous dependence, and trapping disks at zeros and
maxima). I agree with the sketch; writing it out in full is routine.

**R3.** P(A_D) and P(A_B) are positive but astronomically small, so both strict inequalities are only qualitative. No
quantitative gap is claimed, which is correct.

**R4.** The status tag "[… audit pending]" on Theorem B can be updated to reflect this audit once F1 is written out.

---

## 5. Reproduction

Environment: Python 3.12.3, python-flint 0.9.0, mpmath 1.3.0, numpy 2.5.5, scipy 1.18.1. Outputs (`*.out`, `*.npy`) are
git-ignored; the key numbers are copied above.

```bash
cd targets/gef-basins/scratch_audit_B
python3 aud_D.py              # Prop. D, arb 128-bit, eps = 1e-7 (writes cells_D.npy); also: python3 aud_D.py 3e-4
python3 aud_B.py              # Prop. B (writes cells_B.npy);                            also: python3 aud_B.py 1e-3
python3 ivcheck.py D          # second library (mpmath.iv), same predicates and cells
python3 ivcheck.py B
python3 negctl.py; python3 negctl_iv.py          # negative controls (must fail)
python3 trace_sanity.py D 1e-7 6; python3 trace_sanity.py B 1e-7 6   # numerical evidence only
cd ../code_B && python3 -B verify_D.py --load && python3 -B verify_B.py --load   # constructor's scripts, read-only
```

Files in `scratch_audit_B/`:
* `alib.py`: ball predicates, perturbation radii, exact geometry.
* `aud_D.py`, `aud_B.py`: the full certificates.
* `ivcheck.py`: the mpmath.iv cross-check.
* `negctl.py`, `negctl_iv.py`: the negative controls.
* `trace_sanity.py`: the numerics.
