STATUS: FINAL (2026-12-07 17:16 UTC). Verdict VALID WITH FIXES. No fatal error found. Seven minor, fully specified fixes (F1–F7).
Corollary C2 is VALID, so constructor A §7, `NOTE.md` C9 and `AUDIT.md` ("smallest open case") are refuted: Example O satisfies (C).
Literature: C2 is in substance a 1993 remark of Travaglini. The curved case of C3, and with it all cusp domains, is known from
Liflyand–Ramm–Zaslavsky 1996 (power growth). The novelty claim for piecewise-C² cusp domains must be withdrawn. Theorems A/B, Lemma Q,
B1–B4, D and E are new as far as we can tell.

# N223 lattice-lebesgue — hostile audit B (with literature check) of `constructor_B.md`

Curated by Paata Ivanisvili

Role: hostile auditor B, with a literature check.
Audited text: `constructor_B.md`, "Version 3 (2026-12-07)" (md5 b51634129ae82b068bbea523e7761de4).
Scratch, outside the repository: `/tmp/ll_hostB/`. Third-party texts are kept there only.
Audit code: `code_auditB/checks.py` (single-threaded numpy/mpmath; `python3 checks.py [const geomO overA ba lemQ lemW colsC loc]`).

## 0. Verdicts

Overall: **VALID WITH FIXES**. I read every proof line by line, re-derived every displayed inequality and constant, and recomputed the
constants numerically (§3). None of the issues found breaks a proof. The fixes are:

- F1, F2, F3: one incomplete step in each of C3(a), C3(c) and C4(i). Each is repaired by a one-line hypothesis or argument.
- F4: an unjustified sentence in Proposition D.
- F5: wording of the B3 cusp remark.
- F6: novelty wording.
- F7: one false sentence about numerical ratios in §8, which no proof uses.

| Item | Verdict | Fix | Literature (§4) |
|---|---|---|---|
| Lemma 1 (localization) | VALID | — | standard (Travaglini 1993 p. 107; Liflyand 2006 Lemma 4.2, from [L2], [LRZ]) |
| Theorem C (clean corners) | VALID | — | partly known (Travaglini 1993: vertex cut-off + Yudin, sketched; one-angle remark) |
| Theorem C′ (convex caps) | VALID | — | new as far as we can tell (a localized form of Yudin's convex bound) |
| Corollary C1 (i), (ii) | VALID | — | follows from C, C′ |
| **Corollary C2 (Example O)** | **VALID** | — | **in substance known** (Travaglini 1993 remark, no written proof) |
| Corollary C3(a) | VALID WITH FIXES | F1 | partly known (LRZ 1996 for arcs with a curved piece; Yudin for convex W) |
| Corollary C3(b) | VALID | — | partly known (Travaglini 1993 remark) |
| Corollary C3(c) | VALID WITH FIXES | F2, F6 | largely known (LRZ 1996 curved case, incl. all cusps; Travaglini 1993 single-angle case) |
| Corollary C4(i) | VALID WITH FIXES | F3 | partly known (same as Theorem C) |
| Corollary C4(ii) | VALID | — | known (Kolomoitsev–Lomako 2018, Thm 4.2) |
| Theorems A₀, A (K = 4) | VALID | — | new as far as we can tell (elementary) |
| Lemma Q | VALID | — | new as far as we can tell (elementary) |
| Model sets, Theorem B | VALID | — | new as far as we can tell |
| Lemma W | VALID | — | elementary |
| B1, B2, B4 | VALID | — | new as far as we can tell |
| B3 | VALID | F5 (wording only) | new as far as we can tell |
| Proposition D | VALID WITH FIXES | F4 | consequence of the above |
| Fact F | VALID | — | standard |
| Proposition E (given (BA)) | VALID | — | new as far as we can tell (standard ingredients) |
| (BA) for α = (θ, θ²), θ real cubic | VALID | — | classical (standard norm argument) |
| Conditional case (S) | VALID as stated | — | (S) is Schmidt's 1970 theorem on linear forms; the [conditional] label is over-cautious |
| ML-B ⇒ (Q*_2) | VALID | — | — |
| §8 numerics | reproduced (`model1d`; `multiscale2d` N = 32, 64, 256; `dirty` N ≤ 256; `maxcentre` N = 64), except one ratio claim | F7 | — |

**Example O.** Constructor A's §7 claim that Example O is open is **refuted**. Corollary C2 proves
‖ℤ² ∩ (NW_O + b)‖ ≥ (C₀²/16)[ln²(0.0041N) − 2.41] for all real N ≥ 343 and all b ∈ ℝ². I checked this by hand, and §3 checks the geometry
and every constant. The same entries must be changed in `NOTE.md` C9, `AUDIT.md` (lines 10 and 55: "smallest open case …") and the paper's §7.
In substance this was already asserted, without a written proof, by Travaglini (1993) for partially polygonal sets (§4). Paper audit 1's
re-review reached the same conclusion independently (`AUDIT.md`, "Independent confirmation").

## 1. Required fixes (all minor, fully specified)

**F1 (C3(a), proof, l. 167–168).** The sentence "Its section at depth s₀ has positive length, because x₁ ∈ ∂K is a limit of interior points
of K, which have positive depth" does not follow as written. If every interior point of K′ had depth < s₀, the section at depth s₀ could
be degenerate.

Replace it by: "Decreasing s₀ if necessary (caps only shrink), we may assume s₀ < π·y − π·x₁ for some y ∈ int K′. The open segment from x₁
to y lies in int K′, and its depth runs continuously from 0 to π·y − π·x₁ > s₀. So the line at depth s₀ meets int K′, and the section has
positive length."

**F2 (C3(c), statement l. 157 and proof l. 173–178).** Replace "a finite union of C² arcs, any two of which meet only at endpoints" by
"a finite union of regular embedded C² arcs (C² up to the endpoints, with non-vanishing derivative), any two of which meet only at common
endpoints". Three steps need this:

- (i) "Otherwise every arc is a segment" needs regularity. A C² map with vanishing derivative can trace a corner, e.g. t ↦ (t³, |t|³), and
  then curvature is undefined there.
- (ii) "Near x the boundary is a strictly convex arc" and "W is locally one closed side of it" need x to lie at positive distance from the
  other arcs. This holds when arcs meet only at common endpoints and x is not an endpoint.
- (iii) Embeddedness, so that a small disc about x is cut by the arc into exactly two sides.

With this reading the proof is complete. The two-sided argument and the polygon case are correct.

**F3 (C4(i), l. 191–192).** Add the hypothesis r ≤ N (or replace r by min(r, N) in the bound). As stated, R = Q_N avoids every ball, so
letting r → ∞ would give ‖Q_N‖ = ∞. For r ≤ N the quadrant at v agrees with Q_N inside B(v, r), and Theorem C (right angle) applies.
C4(ii) uses r = N and is unaffected.

**F4 (Proposition D, item 2, l. 293–296).** "All but o(ln²N) pairs" says nothing about the O(ln N) pairs with L₁ = 8: they may all be
exceptions. So the sentences "This includes elongated pairs: for L₁ = 8 and every L₂, … along a length of order L₂. So they hug both edge
lines near every corner, at every scale." are not justified.

Delete them, or replace them by: "So near every corner, at all but o(ln²N) scale pairs (in particular at most pairs with
L₂/L₁ ≥ N^η, for each fixed η ∈ (0, 1)), the protrusions have weighted density ≥ 3.6·10⁻⁵."

The proof of items 1–4 is otherwise correct: S∖Q_N lies outside B(v, N), its density is ≤ 2.3·10⁻⁵ for L_i ≤ 3·10⁻³N, and δ is subadditive.

**F5 (B3, cusp remark, l. 275–276; wording).** "harmless at pairs with L₁ ≍ L₂ between 2.2·10⁵ and cN" understates the result. Pairs with
bounded ratio number only O(ln N). Replace it by: "harmless at all pairs with 8 ≤ L₁ ≤ L₂ and 2.2·10⁵ ≤ L₂ ≤ min(2.6·10⁻⁷N, 3·10⁻³r).
There 94L₁²/(NL₂) ≤ 94L₂/N ≤ 2.5·10⁻⁵, which gives (½ − o(1))log₂²N pairs when r ≍ N."

**F6 (novelty wording: summary row C3 "new as far as we know", main finding (1), and l. 179–181 "covered by no earlier result we know").**
Withdraw the claim for "any domain whose boundary is piecewise C² with cusps … (by (c))". In the dichotomy of the proof of (c):

- If some arc has a point of non-zero curvature, Liflyand–Ramm–Zaslavsky (J. Fourier Anal. Appl. 2 (1996) 287–301; Liflyand 2006,
  Thm 4.2 and Thm 1.3) already give L ≳ N^{1/2}. Their hypothesis is local: one boundary piece of smoothness > 1 with non-vanishing
  curvature. This is much stronger than ln²N.
- A genuine cusp (two arcs tangent at a tip) needs a curved arc, so every cusp domain of class (c) falls under the previous case.
- If all arcs are straight, Travaglini's remark covers W whenever W agrees with one convex angle near some point. Only vertices where W is
  a union of several sectors are new (C3(b)).

Suggested wording for row C3: "partly known: curved case, hence all cusp domains of (c), LRZ 1996 (power growth, b = 0); single-angle
case Travaglini 1993 (remark, no proof). New: complete proof, uniform in real N and b ∈ ℝ²; multi-sector vertices; arcs that are not
straight but contain no piece of non-vanishing curvature (C3(a), e.g. convex C¹ arcs with zero curvature a.e.)." The rounded-square example on l. 179–180 may stay as an example not covered by
Yudin (non-convex) or LRZ (no curved C^{1+} piece). It is covered by Travaglini's remark only if one reads "angle" there to include reflex
angles (at the junctions of the cusps).

**F7 (§8, l. 412; numerical evidence only).** Replace "and ≤ 1.5 for a, b ≤ 4" by "≤ 1.22 for a, b ≤ 3 and ≤ 1.85 for a, b ≤ 4
(1.845 at (4, 4))". My rerun of `multiscale2d.py 256` gives this ratio table (§3).

Optional, not required:

- l. 344–346: (S) follows from Schmidt's theorem on linear forms in algebraic numbers (Acta Math. 125 (1970), 189–201; see also Schmidt,
  *Diophantine Approximation*, LNM 785, Ch. VI). For α = (√2 − 1, √3 − 1) the hypothesis that 1, α₁, α₂ are linearly independent over ℚ
  holds. The case q₁q₂ = 0 is also covered by that theorem, so Roth is not needed. The [conditional] label can be lifted once the exact
  statement is checked.
- C2, l. 145: the parenthetical "(The nodes s = 1/j … are also clean corners …)" is true at nodes where the two slopes differ. It is not used.

## 2. Line-by-line notes (what was checked)

**(F1)–(F5) facts.**
- (F2) Fejér: Φ_M^{⊗2} = μ̂ for μ = K_M ⊗ K_M ≥ 0 of mass 1.
- (F3) MPS holds with complex coefficients.
- (F4) Hanson's weighted fibre form: the proof (MPS in t for fixed y, with u_j = F_{f_{m_j}}(y), then integrate in y) is correct. It does
  not use 0/1 coefficients, and the rank remark (empty columns only lower ranks) is correct.
- (F5) Brunn: in the plane σ(s) = u(s) − l(s) with u concave and l convex. Hence σ is concave and σ(s) ≥ (s/H)σ(H).

**Lemma 1.** The identity Σ_k f(k) μ̂(k − v) e(k·t) = ∫ F_f(t − s) e(v·s) dμ(s) holds with μ̂(k) = ∫ e(−k·s) dμ. Then the triangle
inequality and Fubini. v ∈ ℤ² is needed so that e(v·s) is a character, and the proofs always take v ∈ ℤ².

**Theorem C.**
- (a) U B(p, r) ⊃ B(p′, r/κ), because |U⁻¹(y − p′)| ≤ κ|y − p′|. Also y₁ = π·x ≥ γ|π||x| ≥ γ′|y|.
- (b) Window and supports:
  - r ≥ 17κ/γ′ gives r′ ≥ 17 and M = ⌊r′/√2⌋ ≥ 12.
  - supp w ⊂ {|k_i − v_i| ≤ M − 1} ⊂ B(p′, √2(M − ½)) ⊂ B(p′, r′) ⊂ U B(p, r).
  - Convex type: Λ = UR ∩ supp w.
  - Complementary type: (ℤ² ∩ B′) ∖ (p′ + C′) ⊂ UR gives UR ∩ supp w = supp w ∖ Λ, so w1_{UR} = w − w1_Λ. With ‖w‖_W = 1 this gives the
    loss ε = 1.
- (c) Column counts:
  - Λ ⊂ p′ + C′ ⊂ {x₁ ≥ p′₁}.
  - C′° ∩ {x₁ = h} is a union of ≤ q open intervals of total length ℓ_C h. Merging overlaps leaves ≤ q components, each of length ℓ_j
    containing ≥ ℓ_j − 1 integers, so #Λ_m ≥ ℓ_C h − q.
  - Every point of Λ_m (not only the guaranteed ones) satisfies |k − p′| ≤ h/γ′, so for i ≤ I all coefficients of the column are in
    [¼, 1]. Indeed (i + 1)/γ′ + ½ ≤ ⌊γ′(M − 1)/2⌋/γ′ + ½ ≤ M/2. This matters because MPS uses ranks.
  - ln(1 + ℓ_C i − q) ≥ ln(ℓ_C i/2) when ℓ_C i ≥ 2q.
- (d) Hanson and constants:
  - Column m₀ + i has rank ≤ i + 1.
  - For x ≥ i₁, ln(ℓ_C x/2)/x is decreasing, since ℓ_C x/2 ≥ e. Also 1/(i + 1) ≥ 1/(2i), and the sum dominates the integral.
  - ℓ_C i₁/2 ≤ max(q, e) + ℓ_C/2 ≤ q + e + ℓ_C.
  - I ≥ γ′r′/(2√2) − γ′ − 2 ≥ γ′r′/6, because 0.1869·17 = 3.18 ≥ γ′ + 2. I checked the last step on a grid (§3, `const`: min of
    I − γ′r′/6 = 0.78 ≥ 0).
  - If I < i₁, the stated bound is ≤ 0, consistent with the ln² convention.
- Right angle: π = (1,1), γ = 2^{−1/2}, U = (1 1; 0 1), κ = ‖U‖ = 1.618, γ′ = 0.618, ℓ_C = 1, q = 1. Then ℓ_Cγ′/(12κ) = 0.03183,
  ln²(4.718) = 2.407 and r₀ = 44.5. All confirmed.

**Theorem C′.**
- M = ⌈2ρ⌉ + 2 gives supp w ⊂ B(p, √2(M − 1) + 0.71) ⊂ B(p, 2.83ρ + 3.54) ⊂ B(p, 3ρ + 4), and B(p, ρ) ⊂ inner box (M ≥ 2ρ + 1).
- Columns ⌈μ₀⌉ + i with i ≤ ⌊H⌋ − 1 have depth in [i, i + 1) ⊂ [0, H]. The whole column of K lies in K_H ⊂ B(p, ρ), so all weights are ≥ ¼
  (ranks again).
- int K meets the column in an open interval of length σ(h) ≥ λh. For h = 0 the bound λ·0 − 1 is vacuous, as it should be.
- Hanson with i₁ = ⌈e/λ⌉: λi₁ ≤ e + λ, and I = ⌊H⌋ − 1 ≥ H − 2.
- Degenerate K (a segment) gives λ = 0 and a trivial bound.
- §3 checks the inclusions numerically for ρ ∈ [1, 500] (0 violations).

**C1.**
- (i) A clean corner of radius Nε at Nx₀ + b. Theorem C needs Nε ≥ 17κ/γ′.
- (ii) After U and dilation:
  - The cap of depth H = Ns₀ lies in B(p, ρ) with ρ = Nε/(4κ) ≥ 4. This uses U B(c, t) ⊂ B(Uc, ‖U‖t) and the hypothesis that the cap lies
    in B(x₁, ε/(4κ‖U‖)).
  - 3ρ + 4 ≤ Nε/κ ⟺ N ≥ 16κ/ε.
  - N UW + Ub agrees with N UK + Ub on B(p, Nε/κ).
  - σ(H) = Nσ₀ gives λ = λ₀, and H ≥ 3 ⟺ N ≥ 3/s₀.

**C2.**
- T₁ ⊂ {x ≥ 1, |y − ½| ≤ e⁻¹}, so its distance to the corners (1, 0) and (1, 1) is ≥ ½ − e⁻¹ = 0.13212 > 0.13. Its distance to (0, 0) and
  (0, 1) is ≥ 1. The other cusps follow by symmetry.
- Hence W_O ∩ B(corner, 0.13) = [0,1]² ∩ B(corner, 0.13), a clean right-angle corner of convex type, so ε = 0 and there is no −1.
- Constants: 0.13·0.03183 = 0.004138 ≥ 0.0041, and 44.51/0.13 = 342.4 gives N ≥ 343.
- §3: 4·10⁵ Monte Carlo points per corner show no mismatch between W_O and the square in B(corner, 0.13).
- The bound holds for every real N ≥ 343 and every real b, so (C) holds for W_O (which contains a ball).
- The bound is weak: it is positive only for N > 1150. With C₀ ≤ 1 it is far below the observed ≈ ln²N. It is a valid lower bound of the
  right order.

**C3.**
- (a) Checked:
  - int K ≠ ∅.
  - The normal arc J has nonempty interior (otherwise Γ′ lies in one supporting line).
  - Only finitely many faces meeting Γ′ have length ≥ ε/2. Each such face contributes length ≥ ε/2 inside B(Γ′, ε/2), where ∂K has
    finite length.
  - Distinct π give distinct, non-overlapping segment faces, so Σ_π length(F_π) < ∞, while Σ_π |π|⁻² = ∞ over primitive π with direction
    in −J (≍ T² of them with |π| ≤ T). Hence some F_π is short.
  - A second row τ with det = ±1 and |τ| ≤ |π| exists (reduce the component along π; for |π| = 1 take τ = e₂ or e₁). For |det U| = 1,
    ‖U⁻¹‖ = ‖U‖ ≤ ‖U‖_F ≤ √2|π|.
  - The π-face of K′ is F_π, and caps of the compact K′ decrease to F_π.
  - The only gap is the positivity of the section (F1).
  - If K is unbounded, faces may be rays. They are among the finitely many long faces and are excluded, so nothing changes.
- (b) Correct:
  - If the directions of C span an arc of length exactly π, x₀ is the midpoint of a segment in W̄.
  - If they span more than π, 0 ∈ int conv C.
  - Otherwise C is admissible (π in the interior of the dual cone).
- (c) The two-sided argument is correct: each side of the arc in a small disc is entirely in int W or entirely in the exterior. The
  "polygon" branch is correct: conv W = conv ∂W, its vertices are extreme points and endpoints of segments, and W is the union of the
  closures of the sectors meeting int W, which are convex because they lie inside the hull angle < π. Fix F2 is needed for the
  regularity issues.

**C4.** (i) needs F3. (ii) is correct (R ⊂ [0, CN]² puts R∖Q_N outside B(0, N)).

**Theorem A₀/A.**
- Fubini: ∫_D |F ∗ ν| ≤ ∫ |F(u)| μ(D − u) du, with μ(D − u) ≤ 1_{D − supp μ}(u).
- Overlap: S_a − supp ρ_{L₁} ⊂ {(3/8)2^{−a} ≤ ‖s‖ < (9/8)2^{−a}}. For fixed ‖s‖ the admissible a lie in an interval of length log₂3 < 2, so
  there are ≤ 2 per coordinate and K = 4. At a = 1 wrap-around is harmless since ‖s‖ ≤ ½.
- §3 (`overA`): at most 2 enlarged shells contain any point.
- With ν = e(v·s)μ, F ∗ ν = F_{f μ̂(·−v)}, and μ̂_{a,b}(k) = β̂(k₁/L₁)β̂(k₂/L₂) since β is real and even.
- β has mass 1, β̂ = sinc²(πξ/8), and β̂ ≤ 64/(π²ξ²) = 6.485ξ⁻².

**Lemma Q.**
- Poisson: P_L = Σ_m ρ_L(· + m) ≥ 0, ∫P_L = 1, and P_L = 0 off ‖u‖ ≤ 1/(8L). Hence Re g_L = ½(1 + P_L) = ½ on S_L.
- Im g_L = ½ P̃_L, the conjugate function, computed by Abel means. The kernel 2r sin2πx/(1 − 2r cos2πx + r²) has coefficients
  −i sgn(j) r^{|j|} and tends to cot πx uniformly on ‖x‖ ≥ 3/(8L) ⊃ s − supp P_L for s ∈ S_L. The interchange of limits is justified,
  since β̂(j/L) = O(j⁻²) is summable.
- For s ∈ [1/(2L), 1/L), s − u ∈ [3/(8L), 9/(8L)] ⊂ (0, ½) when L ≥ 8.
- x cot x is decreasing; x₀ cot x₀ = 0.93408 at x₀ = 9π/64, and 0.93408·0.28294/2 = 0.13215.
- §3 (`lemQ`): min Im g/L = 0.151–0.160 ≥ 0.1321 and ∫_{S_L}|g| = 0.222–0.225 for L ∈ {8, 8.5, 16, 33.3, 64, 256}. Re g − ½ vanishes up
  to truncation error.

**Model sets / Theorem B.**
- The factorization e(v·t)g_{L₁}(σ₁t₁)g_{L₂}(σ₂t₂) is exact. 0.1321² = 0.01745 ≥ τ₀ = 0.0174.
- The windowed plane and half-plane vanish on D_{a,b}: P_L = 0 on S_L.
- Cauchy–Schwarz with |D_{a,b}| = 1/(L₁L₂) and Parseval give the error δ^{1/2}.
- τ₀²/4 = 7.57·10⁻⁵ ≥ 7.5·10⁻⁵ and τ₀/8 = 0.002175.
- 1_S w ∈ ℓ¹ for the infinite quadrant S.

**Lemma W.**
- (a) is exact: Poisson for ρ_L ∗ ρ_L, whose support lies in (−1, 1), gives Lβ² integrated = 16L/3.
- (b): 2AL⁴(T⁻⁴ + T⁻³/3) = (2A/3)(1 + 3/T)L⁴T⁻³ with 2A/3 = 28.03.
- (c)–(e): numerically 6.79L, 12.97L² and 44.03L³ for L ∈ [8, 1024], consistent with the claimed 7.2, 14 and 47 (§3).

**B1–B4.**
- B1: (16/3)(28.03)(1 + 3/T) = 150.6 ≤ 151 at r = 600, and 302·(6.2·10⁻³)³ = 7.198·10⁻⁵. Also 6.2·10⁻³/√2 = 4.38·10⁻³ ≥ 4.3·10⁻³, and
  0.00217/ln²2 = 0.0045.
- B2: one point per row or per column gives mass ≤ (16/3) max L_i. The thresholds 16/(3·1.5·10⁵) = 3.56·10⁻⁵ and
  302·(4.9·10⁻³)³ = 3.55·10⁻⁵ both hold.
- B3: column counts are ≤ 2ψ + 1. The bounds 28θL₁/L₂ (via W(d)) and 94L₁²/(NL₂) (via W(e)) hold, and the three thresholds of
  2.4–2.5·10⁻⁵ hold. The count (½ − o(1))log₂²r for wedges is correct.
- B4: w² ≤ m₁m₂, and the layer cake over centred intervals gives Σ_E m₁m₂ ≤ ε₁(7.2)²L₁L₂. With 51.9·7·10⁻⁷ = 3.63·10⁻⁵ and
  far part 3.36·10⁻⁵, the total is ≤ 7.5·10⁻⁵.

**Fact F.** Poisson summation gives F_{f_N}(t) = Σ_m N²θ̂(N(m − t)), with L¹(𝕋²) norm ≤ ‖θ̂‖_{L¹(ℝ²)}.

**Proposition E.**
- (1) vol B_T = 8. For λ < 1, k ≠ 0 (as T ≥ 1), and (BA) gives λ³ ≥ c_α/2, so λ₁ ≥ Λ^{−1/2}. Minkowski II with
  λ₁λ₂λ₃·8 ≤ 8 gives λ₃ ≤ λ₁⁻² ≤ Λ.
- Determinant: the map (k, y) ↦ (k, k·α − y) has determinant −1. Expanding along the error row gives 1 ≤ 3ΛT⁻² max|det(k^{(j)}, k^{(l)})|.
- (2) J_α exists by compactness. Cramer gives |y_i| ≤ 2N·√2ΛT·3Λ/T², so |y·ε| ≤ 12√2Λ³N/T³ = ⅛ at T = Λ(96√2N)^{1/3}.
- (3) c + m·ε ∈ [⅛, ⅞], so {k·α} = c + m·ε. The equivalence {k·α} < ϑ(k) ⟺ φ(k) > c + m·ε holds in all three cases of the clipping.
  K is convex and bounded (not closed, which is harmless, since A's φ₂ allows any bounded convex K containing a closed disc).
  P ⊂ K. The disc radius is (N − 1)/(2‖U‖) ≥ (N − 1)/(4ΛT) ≥ N^{2/3}/(21Λ²) for N ≥ 48.
- (4) A's Lemma 2 (coset restriction) applies, and x ↦ Uᵀx preserves Haar measure.
- A's Proposition 3: φ₂(ρ) ≥ (C₀²/12)ln²(ρ/64), ρ ≥ 64, which I checked in A's text. Since 21·64 = 1344, all constants confirmed.
- (BA) for cubic θ: a₃θ is integral, so a₃²ξ is a nonzero algebraic integer (1, θ, θ² independent). Its norm is ≥ 1 in absolute value,
  and the conjugate factors are ≤ C_θ|q|.
  §3 (`ba`): for θ = 2^{1/3}, min |q|²‖q·α‖ over 0 < |q|_∞ ≤ 400 is 0.1056.
- Conditional case: with Λ_T ≤ C_δT^{δ}, T solves a monotone fixed-point equation, and ρ = N^{2/3 − O(δ)} gives (C₀²/27 − O(δ))ln²N.

**Proposition D** (beyond F4). Items 1 and 3 follow from Theorems C, C′ and B. Item 4 is quoted from A (audited earlier).

## 3. Computer checks (`code_auditB/checks.py`; outputs in `/tmp/ll_hostB/out1–3.txt`)

- `const`: every numerical constant of Theorem C (right angle), C2, C′, Lemma Q, Lemma W, B1–B4, Prop D and Prop E recomputed. All
  agree with the text; values are quoted in §2.
- `geomO`: the distance from T₁ to the corners is 0.13212. In B(corner, 0.13), W_O and the square agree at 4·10⁵ random points per corner.
- `colsC`: 300 random admissible cones (random sectors, unions of 1–3 sectors, random real apex p, random r). Results:
  - every lattice point of the window support lies in B(p′, r′);
  - the minimum weight on columns i ≤ I is 0.470 ≥ ¼;
  - #Λ_m ≥ ℓ_C h − q in all cases (minimum slack 0.14).
- `overA`: shell overlap ≤ 2. `lemQ`, `lemW`: see §2. `ba`: see §2.
- `loc` (Example O, the whole chain of Theorem C at the corner, real translations b = (0, 0) and (0.37, 0.81), N = 200, 400, 800).
  Columns:

  | N | ‖R‖ | ‖w1_R‖ (Fejér window at the corner) | Hanson sum S (C₀ := 1) |
  |---|---|---|---|
  | 200 | 27.8 | 1.6–1.8 | 2.4–2.7 |
  | 400 | 37.8–38.1 | 2.2–2.3 | 3.5–3.7 |
  | 800 | 50.6–51.5 | 2.9 | 4.8–4.9 |

  - Lemma 1 is respected: ‖R‖ ≥ ‖w1_R‖.
  - All supported points lie in the cone, and the first nonempty column is m₀.
  - S/ln²N grows slowly (0.08 → 0.11), as the ln² bound with an additive loss predicts.
  - ‖w1_R‖/S ≈ 0.60–0.67. So (F4) needs only C₀ ≤ 0.59 at these sizes, and known admissible MPS constants are much smaller.
- Constructor B's numerics (`code_B/`): `model1d.py` and the N = 32, 64 rows of `multiscale2d.py` reproduce §8.
- `python3 multiscale2d.py 256` (57 s, one core) also reproduces §8:
  - ‖[0,N]²‖ = 10.470; ¼ΣT = 0.690 (square), 1.227 (W_O); ‖NW_O‖ = 30.871.
  - Square diagonal T_{a,a} = .0791 .0549 .0504 .0492 .0486 .0516 .0637.
  - The ratio T_{a,b}(W_O)/T_{a,b}(square) is 1.000–1.001 for a, b ≤ 2, and grows to 4.30 at the largest scales.
  - But it is **1.845 at (a, b) = (4, 4)**, so the sentence "≤ 1.5 for a, b ≤ 4" (l. 412) is false. The correct bounds are ≤ 1.22 for
    a, b ≤ 3 and ≤ 1.85 for a, b ≤ 4. This is fix F7 (numerical evidence only; no proof uses it).
- `python3 dirty.py square,sturm,sturm_inf,random 32 64 128 256` reproduces every entry of the §8 table for N ≤ 256 to the printed digits,
  e.g. N = 256: 10.29, 42.56, 0.250, 37.13, 1.208, 156.6. It also reproduces the grid-factor remark: 0.1% for the halos and 5% for the
  square at N = 128.
- `python3 maxcentre.py sturm_inf 64`: max_v T_{1,1} = 0.946 ("up to 0.95 at (1,1)" confirmed) and ¼Σ max_v T = 1.11. The N = 128 and
  256 maxcentre figures were not rerun.

## 4. Literature (duty 2)

Sources read (texts in `/tmp/llp_audit1/src`, `/tmp/ll_host`, `/tmp/ll_hostB/src`; none in the repository):

1. G. Travaglini, Polyhedral summability of multiple Fourier series (and explicit formulas for Dirichlet kernels on Tⁿ and on compact Lie
   groups), Colloq. Math. 65 (1993) 103–115. Read in full, in particular:
   - Theorem 1. Its lower-bound proof (p. 107) concerns summability polyhedral sets: finite unions of non-overlapping integer convex
     polyhedra, origin interior, convexity not needed. The proof fixes a vertex a and takes a smooth cut-off Φ at a, then ‖D_N‖₁ ≥
     c‖ψ_N ∗ D_N‖₁; "Now Yudin's proof works for the polynomial ψ_N ∗ D_N with minor changes."
   - Section "More general Dirichlet kernels" (pp. 110–112): the definition of *partially polygonal* sets (compact, closure of an open set,
     origin interior, ∂ of finite upper Minkowski measure, agreeing with an angle on a disc), and the remark "The Lebesgue constants of D_N
     range from log²(N) to N^{1/2} (see the proof of Theorem 1 and [18])". No proof of the lower bound is written. Dilations are by
     integers N about a fixed interior origin, with no translations.
2. E. Liflyand, Lebesgue constants of multiple Fourier series, Online J. Anal. Comb. 1 (2006), #5 (survey). Read:
   - Thms 1.1–1.4;
   - §4: Nazarov's conjecture "still open"; Lemma 4.2 (localization, [L2, LRZ]); Theorem 4.2 [LRZ];
   - §6: polygons, Podkorytov [P6], Nazarov–Podkorytov [NP];
   - §11: Dyachenko, monotone type, upper bounds.
3. E. Liflyand, A. G. Ramm, A. I. Zaslavsky, Estimates from below for Lebesgue constants, J. Fourier Anal. Appl. 2 (1996) 287–301:
   abstract, and the statement as Liflyand 2006 Thm 4.2. If ∂S ∩ U = V for an open U and a curve V of smoothness r > 1 with non-vanishing
   curvature (n = 2, α = 0), and λ = 1 near V inside S, then ‖L_{NS}‖ ≥ C N^{1/2}. The hypothesis is local and S need not be convex.
   Announced earlier as Thm 1.3 ([L2] VINITI 1986; [L3] Trudy MIAN 180 (1987)).
4. L. Brandolini, Fourier transform of characteristic functions and Lebesgue constants for multiple Fourier series, Colloq. Math. 65 (1993)
   51–59. Assumes ∂C is a *global* manifold of class [N/2] + 5 and gives L ≍ τ^{(N−1)/2}. It does not cover corners or cusps.
5. Yu. Kolomoitsev, T. Lomako, On the growth of Lebesgue constants for convex polyhedra, Trans. Amer. Math. Soc. 370 (2018) 6909–6932
   (arXiv:1801.00608). Thm 4.2: [0, n₁] × ⋯ × [0, n_d] ⊂ P ⊂ ℝ^d₊ implies L(P) ≳ ∏ log(n_j + 1), via the polydisc Hardy inequality. The
   proof never uses convexity, so it gives C4(ii). It does not apply to W_O, which lies in no translate of a quadrant having a large box
   at the vertex.
6. J. M. Ash, L. De Carli, Growth of L^p Lebesgue constants for convex polyhedra and other regions, Trans. Amer. Math. Soc. 361 (2009)
   4215–4232.
   Caution: §1.3 says that for bounded B with non-empty interior "When p = 1, the expected lower bound estimate of γ log^m(1 + N) is
   valid". No proof or citation is given there, and this contradicts the open status recorded by Liflyand 2006 §4.2. We treat it as an
   unsupported remark, not as a solution of (C).
7. S. V. Konyagin, Sequences of partial sums of multiple trigonometric Fourier series, Sb. Math. 216:3 (2025) 368–385. Divergence to ∞
   along subsequences, for convex sets. No lower bounds for non-convex sets.
8. E. Liflyand, A. Podkorytov, Hyperbolic Lebesgue constants, Israel J. Math. (2026); Growth of Lebesgue constants, Trans. A. Razmadze
   Math. Inst. 180 (2026) 167–174. These concern hyperbolic crosses only.
9. E. Liflyand, A. Podkorytov, M. Skopina, Matrix summation of Fourier series, J. Math. Sci. (2026): Yudin's *upper* estimate for matrix
   dilations of balanced sets. E. Nursultanov, S. Tikhonov, F. Weisz, Pitt's inequalities and bounds for Dirichlet kernels, J. Fourier
   Anal. Appl. 32 (2026) 56: L^p, p > 1, convex polyhedra, balls and hyperbolic crosses. Neither covers C3.
10. B. Hanson, Littlewood's problem for sets with multidimensional structure, IMRN 2020 (rnaa043; arXiv:2003.01561): the fibre inequality
    (F4) (Thm 1.2) and the strongly r-dimensional bound (Thm 1.3). Neither paper contains a multiscale or perturbative lower bound.

Not read: Il'in, Kuznetsova, Podkorytov's original papers, Dyachenko's papers, the Trigub–Belinsky book, and Brandolini–Colzani–Travaglini.
They are known only through items 2, 5 and 6 (Il'in: balls; Podkorytov, Kuznetsova, Skopina: polyhedra and polygons; Dyachenko:
monotone-type upper bounds; Brandolini–Colzani–Travaglini: decay of Fourier transforms and lattice points). None of the statements reported
there concerns non-convex sets with a local corner, cusp or curved arc beyond items 1 and 3.

Queries and results:
- OpenAlex (title searches; earlier attempts in this session hit HTTP 429, repeated with delays):
  - "Polyhedral summability of multiple Fourier series Travaglini", "Estimates from below for Lebesgue constants Liflyand Ramm Zaslavsky",
    "A lower bound for Lebesgue constants Yudin", "On the growth of Lebesgue constants for convex polyhedra Kolomoitsev Lomako",
    "Lebesgue constants of multiple Fourier series Liflyand survey". Results: the works above, plus "Asymptotics of the Lebesgue constants
    for a d-dimensional simplex" (2020) and "… bivariate approximation processes" (2021). Both concern polyhedra, upper or asymptotic
    bounds.
  - `filter=cites:` W2184247572 (Liflyand 2006; all 45 citing works listed), W2594477839 (KL 2018; 9), W2509881232 (DEKL 2017; 11).
    No citing work treats lower bounds for non-convex planar sets with corners, cusps or curved arcs, or a multiscale/perturbative method.
    Topics covered: hyperbolic crosses, simplices, Lissajous interpolation, Hardy spaces, Pitt inequalities, matrix summation.
- arXiv API:
  - all:"Lebesgue constants" returned 109 records. 28 mention Fourier/lattice/polygon/convex/torus. The relevant ones are KL 2018,
    DEKL 2017 and Liflyand funct-an/9501003; the others concern interpolation nodes, Vilenkin systems and the like.
  - Phrase combinations returned 0 records each: "partially polygonal"; "Lebesgue constant" + cusp; + "piecewise smooth"; + localization
    + vertex; "Wiener norm" + "lattice points" + "lower bound"; "L1 norm" + "exponential sums" + lattice + convex.
- Web searches:
  - LRZ 1996 abstract;
  - Konyagin 2025;
  - Liflyand–Podkorytov 2026;
  - "Lebesgue constants lower bound non-convex domain Nazarov conjecture …" (found Ash–De Carli 2009, NP 1995, the 2019 KL slides);
  - Nursultanov–Tikhonov–Weisz 2026;
  - Liflyand–Podkorytov–Skopina 2026;
  - "L1 norm exponential sum quasi-periodic set … Littlewood two-dimensional" (found Hanson 2020, Petridis, Pichorides);
  - Brandolini 1993 page.

Conclusions per claim:
- Lemma 1: **known** (Travaglini 1993 p. 107; Liflyand 2006 Lemma 4.2 = [L2], [LRZ]).
- Theorem C: **partly known**. Travaglini (1993) sketches vertex localization + Yudin for integer polyhedral sets in every dimension, and
  remarks the planar one-angle case. New: complete proof, multi-sector and complementary (reflex) cones, real apex, real N and
  translations, explicit constants.
- Theorem C′, C1(ii): **new as far as we can tell** (a localized Yudin argument; the method is A's Proposition 3 fibre argument).
- C2 (Example O): **known in substance**, from Travaglini's 1993 remark on partially polygonal sets.
  - The closure of W_O minus (½, ½) is partially polygonal: compact, the closure of its interior, rectifiable boundary, origin interior,
    and equal to a right angle near (−½, −½).
  - Its integer dilates give L_N(W_O) for even N, up to the ≤ 4 cusp-tip points, which change the norm by ≤ 4. For odd N they give the
    translate b = (½, ½).
  - New: a complete proof, constants, real N, all b.
  - Either way, Example O was never an open case.
- C3(a): **partly known**. If Γ contains a piece of smoothness > 1 with non-vanishing curvature: LRZ 1996 (≳ N^{1/2}). If W is convex:
  Yudin 1979. New as far as we can tell: non-straight convex arcs without such a piece (e.g. C¹ arcs with zero curvature a.e., or polygonal
  arcs with infinitely many vertices accumulating) in non-convex W.
- C3(b): **partly known** (Travaglini 1993 remark for one angle; Theorem 1 for integer polyhedral sets). New: finite unions of sectors with
  real data, with proof.
- C3(c): **largely known**.
  - Curved case: LRZ 1996 gives the stronger power growth, for b = 0. LRZ's own proof localizes to a disc around the curved piece. There,
    closed W versus open int W changes the localized kernel by the O(N^{2/3}) lattice points of a strictly convex arc (Jarník's bound),
    i.e. by O(N^{1/3}) in L¹ ≤ L².
  - Every genuine cusp of class (c) involves a curved arc, so all cusp domains of the class fall under the curved case.
  - Polygonal case: covered by Travaglini's remark whenever W agrees with one convex angle near some point (e.g. at a straight-sided wedge
    tip).
  - New: hull vertices where W is a union of several sectors (only C3(b) handles them); a unified, self-contained ln² proof, uniform in
    real N and b ∈ ℝ². This also makes `NOTE.md` C6 unconditional.
- C4(ii): **known** (Kolomoitsev–Lomako 2018 Thm 4.2; `audit_hostile.md`).
- Theorems A₀/A, Lemma Q, Theorem B, Lemma W, B1–B4, Proposition D, ML-B: **new as far as we can tell**. No multiscale-localization or
  perturbative lower bound for Lebesgue constants was found. The ingredients are elementary: Fubini, Poisson summation, the conjugate
  kernel, Cauchy–Schwarz.
- Fact F: **standard** (Poisson summation; the Wiener algebra norm of smooth bumps).
- Proposition E: **new as far as we can tell**. Its ingredients are standard: coset restriction, Minkowski's second theorem, Yudin-type
  convex bound. (BA) for (θ, θ²) with θ cubic is classical (the standard norm argument); (S) is Schmidt 1970.

## 5. Bottom line for the coordinator

- Constructor B's results are correct after F1–F7. None of the fixes affects any displayed bound except C4(i), which needs r ≤ N.
- Example O is not open. This should be corrected in `NOTE.md` C9, `AUDIT.md` lines 10 and 55, and the paper's §7, citing Travaglini's
  remark and constructor B's C2.
- The genuinely open problem remains (Q*_2) with positive-density, non-quasi-periodic protrusions at almost all scales near every corner
  (missing lemma ML-B), together with (C) for planar sets whose boundary has no non-straight locally convex or concave arc and no angle point.
