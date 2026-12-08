# Hostile audit B (second pass) — skeleton-topology (N068 = P037-Q6), constructor_B.md

Curated by Paata Ivanisvili.

Audited version: `constructor_B.md` md5 0734c592be2613adfb8be051a489303c (verified; identical to commit 2f2229cc), code
`code_B/ballg.py` (md5 a3f381d6…), `cert_theta.py` (5a3fe251…), `cert_theta_W.py` (43e1e5a2…), `g125_coeffs.txt` (0dda6dd7…),
log `cert_theta_log.txt` (dc6db712…), all identical to commit 2f2229cc. Paper: `paper/skeleton-topology/main.tex` (971 lines).
Scratch code and outputs: `code_hostile_B/`.

Claim audited: [computer-assisted, rigorous] the explicit real polynomial g of degree 199 satisfies (S1)–(S4) of
`thm:soft` for F = {a, ā, b}; its patch is Θ; hence Θ occurs with positive probability and (with `prop:theta-intro`)
[Iva1, Question 12.4] has a negative answer.

## Verdicts

| item | verdict |
|---|---|
| 1. Logic: hypotheses of `thm:soft` / `prop:theta-intro`, (C1)–(C6) ⇒ §3 lemmas ⇒ §4 steps 1–9 | **VALID WITH FIXES** (L1–L3: presentation only) |
| 2. Code: line by line, rerun, negative controls | **VALID WITH FIXES** (K1–K3: robustness only, no failing case) |
| 3. Independent re-verification of (C1)–(C6) with own code | **all reproduced** (0 failures) |
| 4. Novelty / openness | **VALID** |
| **Overall** | **VALID WITH FIXES. The certification is trustworthy.** Accept Theorem B and Corollary B as [computer-assisted, rigorous] |

None of the fixes changes a certified fact. Every item flagged below was also certified independently (§3).

## 0. Rerun (status: done)
`cd code_B && nice -n 10 python3 cert_theta.py OUT` was run in a scratch copy (python-flint 0.9.0, numpy 2.5.5, scipy 1.18.1).
It took 68 s and printed "RESULT: CERTIFIED". The log is byte-identical to `cert_theta_log.txt` (md5 dc6db712…, including the
timing field). A second run inside `code_hostile_B/dump_state.py` gave the same md5. That run pickled the certificate
geometry used by the independent checks.

## 1. Logic (verdict: VALID WITH FIXES)

**1.1 Target statements.** `thm:soft` (l. 123–131) needs, for an entire g and F = {a, ā, b}: (S1) simple zeros; (S2) the
basins B_g(a), a ∈ F, are bounded; (S3) the critical points of U_g on 𝓑_g = ∪ closure(B_g(a)) are nondegenerate; (S4) Γ_g
contains no saddle–saddle connection. Then (Γ_g, {B_g(a)}) is admissible, and every f ∈ 𝒫₁ close to g on a disk
realises it. `prop:theta-intro` (l. 212–214, proof l. 832–844) turns an occurrence of Θ (Figure 1(d): a triangle m, u, w, and
three edges from m to an interior vertex v, with all three bounded faces marked) into a violation of the equality in [Iva1, Q12.4]. That
proof is first-pass material and was re-read; it applies verbatim. The definitions used are those of the paper: patch
(l. 97), configuration and equivalence (l. 91–96), skeleton edges (l. 83–84), basins for the descending flow, and edges made of
ascending separatrices. I checked that the constructor uses them consistently.

**1.2 Conventions.** U_g = log|g| − |z|²/2, G = g'/g − z̄ = 2∂_zU_g, so ∇U ↔ conj(G) and ⟨∇U, n⟩ = Re(G n).
w = L' = (g'/g)'. As a real map, Hess U·h = −h + conj(w h), with eigenvalues −1 ± |w|. So |w| < 1 gives a nondegenerate
maximum and |w| > 1 a saddle, with unstable direction e₊ = e^{−i arg(w)/2}. All of this is consistent across
constructor_B §3, `ballg.py`, `cert_theta*.py`, and my own code.

**1.3 Lemmas of §3, given (C1)–(C6).**
- Ball forms: I re-derived the φ-form (φ(h) = e^{−λh}g(c+h), φ₁ = 0, 2φ₂/φ₀ = w(c)), the Cauchy tails with
  M_φ = e^{|λ|R}P_abs(|c|+R), the enclosures G(Q) ⊂ B(G(c), e₁/m₀ + ρ) and
  w(Q) ⊂ B(w(c), (e₂|φ₀| + 2|φ₂|e₀)/(|φ₀|m₀) + (e₁/m₀)²), and the closed tail sums. All correct.
- Trapping: ⟨∇U, z − m̃⟩ ≤ −(1−q)r² + (1+q)δr and injectivity of G from |w_av| ≤ q < 1. Correct.
- Cone: the side inequality ε(1+κ²) < 2κ|w̃| and the expansion inequality ε√(1+κ²) < |w̃| − 1 follow from writing
  ∇U = e₊[(|w̃|−1)α − i(|w̃|+1)β] + error, with |error| ≤ ε|h| (exact average-w identity on the star-shaped cone). Correct.
- Tubes: the piece-by-piece exit argument, using the Lyapunov function U with no critical point in the closed piece, is
  correct. Pieces are strictly convex and counter-clockwise, consecutive pieces share a gate traversed in opposite
  directions, and the last gate lies in a forward-invariant disk with a unique, attracting critical point. Zeros of g
  inside a piece would not matter, because U increases along the orbit. In any case all pieces are ≥ 0.69 from the zeros.

**1.4 §4, steps 1–9.** Checked one by one:
- Step 1: invariance of R; non-real orbits never meet R.
- Step 2: symmetric Jordan curve lemma.
- Step 3: the unmarked-square path argument. Open edges between two unmarked squares miss T, so closure(int T) ⊂ W.
- Step 4: the real flow on [m, v], using w(s₂) > 1.
- Step 5: C ∩ T = {m}, because separatrices are distinct orbits and share no critical point other than m.
- Step 6: Euler count V = 4, E = 6, F = 4.
- Step 7: (Re a, a] misses C and starts in int C, so a ∈ Φ. Also b ∈ (v, t₂) ⊂ Ψ.
- Step 8: basins = faces, as in Lemma triangle. Descending orbits cannot accumulate at maxima, or at saddles (that would
  put them on ascending separatrices, which lie in Γ). The faces are bounded and invariant.
- Step 9: (S1) holds by the zero Krawczyk test (|1 − y g'(X)| < 1 gives g' ≠ 0). (S2) holds because the faces lie in int T.
  (S3) holds by (C1) and (C5) plus symmetry. (S4) holds because every regular point of Γ lies on one of the 12
  certified ascending separatrices, each ending at a maximum. Facial walks and the Jordan–Schoenflies equivalence with Θ
  also check out; Θ is mirror-symmetric.

The 4 squares of W⁺ \ W come from the s₁→m separatrix running alongside f₁ (t₁→m) into m, so the two enclosures overlap.
Step 5 never uses the grid to locate e₁ relative to T, so this is harmless.

**Fixes (presentation, fully specified):**
- **L1** (§3, cone ⇒ "the branch of W^u(s) tangent to e₊,exact is in K for t → −∞"). The claim that the exact
  eigendirection differs from e₊ by an angle ≪ arctan κ is asserted without proof. Add the following argument. Let s* be the
  true saddle and H*h = −h + conj(w(s*)h). The cone check covers s*, so |w(s*) − w̃| ≤ ε, and the same two inequalities hold
  for the linear field H*. Hence the closed cone K₀ = {αe₊ + βe₋ : |β| ≤ κα} is forward invariant, with strict inflow
  through its sides and α̇ ≥ cα, c > 0, inside. For h ∈ K₀ \ {0}, |e^{tH*}h| → ∞, so e^{tH*}h/|e^{tH*}h| converges to the unstable eigendirection e*,
  and the limit lies in K₀. Strict inflow excludes the two side rays, so e* ∈ int K₀. The unstable branch tangent to e*
  is therefore in K near s*.
- **L2** (step 4 and (C1)). w(s₂) > 1 is load-bearing: with w(s₂) < −1, e₂ would not be the segment [m, v]. It should
  be stated as certified from the ball, not from the float value (see K1). w(t₂) < −1 is certified implicitly by the t₂
  cone check, because w̃ = −|w| there and a positive w(t₂) would make ε ≈ 8.6.
- **L3** ((C4) text). "No piece contains any of the 10 critical points (distance ≥ 0.021)" is correct for the pieces.
  The initial boxes P₁ come closer: 0.0128 from s₁ and 0.0425 from t₁ and t₂. Say so. The tube lemma needs P₁ to be free of
  critical points too; this is already implied by (C5), since P₁ ⊂ W⁺.

## 2. Code (verdict: VALID WITH FIXES)

**2.1 Read line by line:** `ballg.py` (PhiBox, PlainBox, tail closed forms, prec 128, J = 12, R = 1); `cert_theta.py`
(Newton, `krawczyk_crit` on the disk through the square with radius r√2(1+1e-9), `krawczyk_zero`, `seg_ok`, exact
convexity with Fractions, trapping disks, cones, P₁, RK4 tube building, `verify_piece` with gate −1, left wall −1 and right
wall +1 in its orientation, the chain identity); `cert_theta_W.py` (grid, `bbox_mark`, 4-connected labelling, frame and symmetry
checks, EXTRA, uniqueness disks, `excl` quadtree, (C6)).

Findings:
- Arb is used correctly. python-flint comparisons are "certainly true", and every proof-relevant test has the form
  `x.lower() > 0` or `x < y`, so an uncertain comparison makes the certificate fail, not pass.
- Segment normals are computed exactly in Arb. In the covering disk D(mid, |Q−P|/2·(1+1e-9) + 1e-13), the 1e-13 term
  absorbs the float error of `mid`.
- Input parsing is exact (repr doubles). The float model and the Arb polynomial use the same doubles, so the
  certified g is the polynomial with exactly these coefficients.

**Fixes (robustness; no failing instance exists):**
- **K1.** `check(wval['s2'].real > 1 and wval['t2'].real < -1, …)` uses floats. Replace it with the Krawczyk-box
  w-ball: `w_s2.real.lower() > 1`, `w_t2.real.upper() < -1`.
- **K2.** The known-critical-point distance check runs over `pieces` only. Loop over `[P1] + pieces`.
- **K3.** `box_in_disk` compares squared corner distances in floats. Do it with Fractions, or with Arb upper bounds.
  The corners are exact dyadics; a wrong acceptance would need a corner within about 1e-16 of a uniqueness circle.
- (K4, no change needed.) The grid index computations (±1e-9) and the bbox padding of 1e-9 are float bookkeeping. My
  own marking with a whole extra layer of squares gives W_mine ⊇ W, and the exclusion still succeeds (§3).

**2.2 Negative controls** (`code_hostile_B/perturb.py`, results in `perturb_results.txt`). Each test makes one edit in a
scratch copy and reruns the certificate. All seven give NOT CERTIFIED, and each fails exactly where it should:

| defect | failures reported |
|---|---|
| s₁→v middle gate shifted by 0.004 | tube s1->v |
| s₁ centre moved by 1e-8 (Krawczyk half-width 1e-10) | Krawczyk crit s1 |
| left-wall normal flipped | all five tubes |
| uniqueness disk of s₂ removed | exclusion on W and on the e₁ enclosure |
| cone at s₁ ten times longer (A = 0.15) | cones, initial boxes and tubes s1->v, s1->m |
| one coefficient of the Arb polynomial changed by 1e-24 | Krawczyk v, s₂, s₁, t₁, t₂, a, b |
| trapping disk at v enlarged to 0.3 | trap disk v |

## 3. Independent re-verification (all certified facts reproduced)

**What is shared with the constructor.** I re-verify the constructor's certificate rather than re-discover it. The
geometry (float centres, e₊, κ, A, P₁, the 1,846 quadrilaterals, trapping radii) is read from the pickled run. All
enclosure arithmetic, the uniqueness and zero disks, the region W (marking and flood fill), the exclusion and (C6) are my
own code; none of it calls `ballg.py`.

**Methods (different from the φ-form):**
- (i) `indep_tm.TM`: a Taylor model of g, g', g'' at the centre from exact binomial coefficients, with the Lagrange
  remainder P_abs^{(J+1)}(|c|+ρ)ρ^{J+1−i}/(i!(J+1−i)!). Lower bounds on |g| use the disk form |t₀| − r₀, because Arb's
  `abs()` of a wide box loses the lower bound.
- (ii) `indep_tm.LS`: the Taylor series of L = g'/g at c by exact ball recurrence (order 16). The tail comes from the
  Cauchy bound |ℓ_j| ≤ M_L R^{−j} on R = 0.05, with M_L = sup|g'| / inf|g| from an order-22 model (i).
- (iii) Existence of critical points by Brouwer on D(p, 1e-10), using |T(h)| ≤ (|G(p)| + ε r)/||w₀| − 1|. Uniqueness by
  injectivity of G on a disk whose convex w-enclosure misses the unit circle.
- (iv) Zeros by Rouché against g'(z₀)(z − z₀), plus H = g' − z̄g ≠ 0 on D(z₀, 0.02).
- (v) mpmath interval arithmetic, a second library. It uses a full Taylor shift at point intervals (g is a polynomial, so no
  remainder). That avoids the wrapping effect of rectangular complex Horner, which made a naive box Krawczyk fail at u.
  Tube walls are checked by a second-order centred form: Re(G n) ≥ Re((G(c) + w(c)h − h̄)n) − sup|w'|·|h|²|n|/2.

| fact | own check (file) | result |
|---|---|---|
| (C1) 7 upper critical points | (ii)+(iii), `indep_excl_out.txt`; (v) 2D Krawczyk, `indep_mpiv_out_B.txt` | all exist, are unique and have the claimed type; \|w\| = 0.0792, 0.0974, 2.0507, 4.3177, 1.2867, 3.4649, 0.3868 |
| (C1) zeros a, b simple and unique | (iv); (v) complex Krawczyk | yes |
| signs w(s₂) > 1, w(t₂) < −1 | (v) | Re w ∈ [2.050690, 2.050690] and [−4.317652, −4.317651] |
| (C2) trapping disks at m, v, u | (ii): sup\|w\| ≤ 0.264, 0.588, 0.401; inflow on 600 arcs per circle | yes (max of Re(G(z−m)) ≤ −4.3e-3) |
| (C3) 5 cones | (ii), cone covered with 2e-10 vertex padding | ε ≤ 0.0614, 0.0628, 0.1326, 0.1603, 0.0974 (constructor: 0.0617, 0.0627, 0.1438, 0.1655, 0.1041) |
| (C4) P₁, chains, convexity, last gates, 7,404 segment conditions | (ii) adaptive, `indep_tubes_out.txt` | all hold, in 14 s |
| (C4) the 12 tightest walls (float scan of all 7,404) and 12 others | (v), `indep_mpiv_out_B.txt`, `_A.txt` | all hold; smallest certified Re(G n)/\|n\| = 9.24e-5 (first pieces next to s₁) |
| (C5) W | own marking with an extra safety layer and BFS | W_mine symmetric, W_mine ⊇ W (42,676 vs 41,024 squares); 4 e₁-squares outside, as in the certificate |
| (C5) exclusion on W_mine⁺ ∪ e₁ squares | (i)+(ii)+(iii)+(iv), exact-rational disk tests | 21,340 squares, 0 failures: zeros exactly a, ā, b; critical points exactly the 10 |
| (C6) | exact rationals on the doubles, padded cones | segment misses e₁'s enclosure; m < Re a < v |

**Reproduce** (about 2 min on one core). In a scratch copy of `code_B`, run
`python3 dump_state.py /tmp/hb_state.pkl` (from `code_hostile_B`). Then copy `indep_tm.py`, `indep_tubes.py`, `indep_excl.py`,
`float_scan.py` and `indep_mpiv.py` into the copy and run each with an output path. `indep_mpiv.py` optionally takes
`float_scan_out.txt` as a second argument.

**Remarks.**
- The "smallest slack" list in `indep_tubes_out.txt` (about 2e-6) is an artefact of adaptive bisection: it is the slack of
  the last accepted sub-disk. The true minima of Re(G n)/|n| on those walls are 5e-4 to 5e-3. The true global minimum is
  9.2e-5, found by a float scan (`float_scan_out.txt`) and certified in mpmath. The tube margins are therefore
  comfortable, not near rounding.
- **Near-degeneracies.** The s₁→m tube shares a thin channel with t₁→m into m. The t₁→m pieces pass 0.0475 from s₁.
  The cone ε at s₁ is about half the admissible bound. None of this threatens rigour.
- **Trust base after this audit.** The constructor's checks and mine both rely on Arb through python-flint. Mine use
  different enclosure formulas and different uniqueness radii. The most delicate facts ((C1), the w-signs, and the tightest
  walls) were also confirmed with mpmath, an independent library.

## 4. Novelty / openness (verdict: VALID)
Searches on 2026-12-08:
- "skeleton gradient flow Gaussian entire function basins topological restrictions Nazarov Sodin Volberg question 2026";
- "arXiv December 2026 gravitational allocation Gaussian entire function separatrices loop saddle local maxima degree";
- "theta configuration OR loop count skeleton basins zeros Gaussian entire function computer-assisted 2026";
- earlier in this audit, the same topics plus "Question 12.5", "Question 12.4".

They returned only the known sources (NSV07, the NSV survey with §2.2.3, papers on white-noise spectrogram maxima, and the
2025 preprint on local repulsion of zeros and critical points). Nothing newer than 2026-12-06 addresses Q12.5, Θ, or loop
counts. NSV Question 12.5 remains open. Theorem B removes one candidate restriction (exclusion of Θ) but proves no
restriction and does not show that there are none. [Iva1] is the project's own preprint, so the negative answer to
[Iva1, Q12.4] is new. Conjecture A remains open; Theorem B is consistent with it.

## 5. Required changes

**constructor_B / code_B (minor):** K1–K3 (§2) and L1–L3 (§1).

**Paper (`main.tex`):**
1. **Abstract, last sentence.** Currently "…show that a positive answer to an open question on loop counts would exclude a
   certain configuration without cut edges". Change it to say that this configuration Θ occurs with positive probability
   (computer-assisted), so the loop-count equality of [Iva1, Q12.4] fails with positive probability. "This question remains
   open" (Q12.5) stays.
2. **After `prop:theta-intro` (l. 212–214).** Add Theorem B, "Θ occurs with positive probability" [computer-assisted], and
   Corollary B, "[Iva1, Q12.4] has a negative answer". Include g (degree 199, real coefficients, file reference), F = {a, ā, b}, a
   summary of (C1)–(C6) and of the topological reduction, and code availability.
3. **l. 222.** "We do not know which, if either, is true." is resolved. An affirmative answer to [Iva1, Q12.4] is ruled
   out; the first half of Conjecture A remains open and is consistent with Theorem B. The 3018-vertex sentence should now
   read as evidence that thetas are rare in complex samples. Optionally add constructor_B §5 (real-coefficient samples,
   7 thetas, Lemma 1) as numerical evidence.
4. **l. 846.** Replace "We do not know whether Θ occurs … this would answer [Iva1, Q12.4] negatively" by the result. Delete
   "Conversely, a proof that Θ is excluded almost surely would answer Question main affirmatively…", which is now vacuous.
5. **l. 858–860.** "This is consistent with an affirmative answer to [Iva1, Q12.4], and hence with the exclusion of Θ, but
   it does not rule out…" is now false in spirit. Replace with: thetas are rare but occur with positive probability (Theorem B).
   The equality deg(m) − M(m) = ℓ(m), seen at all 25,734 maxima tested, therefore fails with small positive probability.
6. **§10(2) (l. 868).** The question is answered. Replace it with follow-ups, for example the frequency of Θ per unit area, or
   which further configurations without cut edges can be certified. Keep "Question 12.5 remains open" in the §10 preamble.
7. **Figure 1(d) (l. 194, 196).** Change `bend left=40` / `bend right=40` to `bend left=20` / `bend right=20`. I confirmed
   the problem from the Bézier control points. At 40° the outer edges leave m above and below the triangle sides (slope 0.52)
   and re-enter near x ≈ 0.54. At 20°, each curve lies in the hull of its control polygon (slope ≤ 0.364), so it stays
   inside the triangle.
8. **§1 "Methods and related work".** Mention the second computer-assisted proof next to the triangular tiling, and state its
   trust base (Arb via python-flint), noting the independent re-verification described here.

## 6. Overall verdict and recommendation
**VALID WITH FIXES.** The logic from (C1)–(C6) to (S1)–(S4) and to the identification of the patch with Θ is complete,
apart from the small cone-direction argument L1 (now supplied). The code certifies what the text claims. The negative
controls show it is not vacuous. An independent implementation with different enclosure methods reproduces every certified
fact, and a second interval library confirms the most delicate ones. The certification is trustworthy.

Recommendation: accept Theorem B (Θ occurs with positive probability) and Corollary B ([Iva1, Q12.4] has a negative
answer) as [computer-assisted, rigorous]. Apply K1–K3 and L1–L3 before publication, update the paper as in §5, and keep NSV
Q12.5 and Conjecture A marked open.
