Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N121: centroid, incentre, circumcentre)

Object: `targets/centroid-circumcentre/constructor_A.md`, md5 3eb3306688de875d3974b2e83845a510 ("the object"). Started 22 December 2026, 01:00 PT; first full version 02:24 PT; final version 02:25 PT. I did not open any `blind_*` file of this target. Own code: `code_audit_A/`.

Notation as in the object: d ≥ 2, K ⊂ R^d a convex body (compact, convex, interior points), g centroid, i an incentre, B(i,r) a largest inscribed ball, o and R circumcentre and circumradius, w_K(v) directional width, w̄ mean width, γ_d the mean width of a unit segment, h_K support function.

## 1. Verdicts

**Overall: VALID WITH FIXES.** All theorems and their proofs are correct. One sentence of the header (and the sheet text built on it) claims more than is proved; Section 5 closes this gap.

| Claim | Verdict |
|---|---|
| Lemmas A, B, C, D | VALID |
| Theorem 1: centroid and incentre, four sharp constants, all d ≥ 2 | VALID |
| Theorem 2: incentre and circumcentre, two sharp constants, all d ≥ 2 | VALID |
| Theorem 3, consequences (a), (b), strictness for d ≥ 3, sharpness of c_d | VALID |
| Theorem 4 | VALID |
| Proposition 5 | VALID |
| Proposition 6 (d = 3) | VALID |
| Header, "Lead 6 is **false** for d ≥ 3 (Proposition 6)"; sheet text "thin bodies for d ≥ 3, not the hull of a cap and two antipodal points" | VALID WITH FIX F1: Proposition 6 covers d = 3 only. The statement is true for every d ≥ 3 (repair in Section 5, mine). |

The conjecture C_d = c_d for d ≥ 3 is correctly labelled as not proved. My own attack on it found no counterexample (Section 7).

## 2. Line by line

**Lemma A.** At almost every boundary point ⟨x,ν⟩ = h_K(ν) ≥ ⟨Mx,ν⟩ since Mx ∈ K; φ ≥ 0; so the flux of φ(x)(x−Mx) is ≥ 0. div(x−Mx) = d−tr M = d−1 and ∇φ = −v. The sign and the constants are right. **Lemma B**: same argument with a point p ∈ K; the strictness argument is right (if φ > 0 on ∂K except at one point, zero flux would give ∫⟨x−p,ν⟩ = 0, but this integral is d|K|).

**Theorem 1.** (1) Contact normals with 0 in their convex hull exist; the proof also covers N = ∅. (2) (4.1): −rΣμ_kn_k = 0 removes the constant term; the coefficients are ≥ 0 because K ⊂ {⟨x,n_k⟩ ≤ r}. (3) |Mg| < r: g is an interior point, so all coefficients are positive, and the points −rn_k are not all equal because Σμ_kn_k = 0. (4) (4.2) uses d−1 ≥ 1 and h_K(±v) ≥ r with i = 0. (5) (b), (c), (d) follow; if g = i they are trivial. The proof works for *every* incentre.
*Sharpness.* K_ε is a convex body. It lies in {|y| ≤ ε²}, so r = ε²; K_ε∩{y = ε²} is one point (since |y| ≤ (1−ε)ε² on F_ε), so 0 is the *only* incentre. T_ε is linear, so it commutes with the centroid; T_εK_ε → K_0, which has interior points, and the centroid is continuous there. First coordinate of g(K_0): ∫t^{d−1}/∫t^{d−2} = (d−1)/d. Moreover w(e_1), diam → 1, R → 1/2, w̄ → γ_d. Correct also for d = 2 (limit: a rectangle).

**Theorem 2.** |i| ≤ R−r because B(i,r) ⊂ B(o,R). (5.1) is right. Case k ≤ d: k/(k−1) ≥ d/(d−1). Case k = d+1: the touching point z of B(0,a) lies in F and is the foot of the perpendicular from 0, so all vertices of F have distance √(1−a²) from z, and at most d of them have positive weight; r ≥ a; (1−a)² < 1−a² since 0 < a < 1. *Sharpness*: K_ε ⊂ B(0,1), o = 0, R = 1 because 0 ∈ conv{q_j}; slab argument as above, (1−ε)q_1 is the only incentre; |i−o| = 1−ε, diam → √(2d/(d−1)).

**Lemma C.** Ξ_d is strictly decreasing (three negative terms); signs at both ends are right, so c_d exists and is unique. (6.1) is right: for d ≥ 4 the left side is > 1.13 > h_0; d = 3: 0.857 > 0.7; d = 2: value ≥ 0.046 > 0. For d = 2 the equation is the one of Dutkevich and Scott. **Lemma D**: both elementary integrals are right.

**Theorem 3.** Step 0: correct, also for σ = 1 (d(1−h) < 9/10 by Lemma C). (7.1): convex combination checked. (7.2): |x|² ≤ 1 for x = −σv+(θ+v)/λ gives the formula. Step 2: R'Mξ is a convex combination of the a_j; Φ(Ω_λ) ⊂ Ω_{λ'}; Φ is injective also when M is singular (the monotonicity gives M^{1/2}(ξ−ξ') = 0, hence θ = θ'); det(I+A) ≥ 1+tr A holds because M·Dξ has the eigenvalues of a positive semidefinite matrix; the area formula applies (Φ Lipschitz and injective). Step 3: (7.5) and its second part are right; λ_0 < Λ < 1/γ' holds; U is nondecreasing on [Λ,∞) because N is a supremum over μ ≤ Λ ≤ λ; the discarded part {⟨x,v⟩ ≤ −σ} only helps; the substitution λ = 1/(t+σ) and the comparison with (Def) are right; (1−σ)(1+σ)⁵ ≥ 1 on [0,9/10] (value at 9/10: 2.476). Step 4: correct for n = d−1 ≥ 2.
(a): use the points of P with positive weights; v ⊥ aff P gives σ = 0. (b): T(o) = o, T(g) = g by uniqueness; if g ≠ o the direction v of ℓ satisfies ½(p−o)+½(Tp−o) = −σRv. *Sharpness*: K_ε is convex (|z| convex, m concave, Γ_ε a convex cone), lies in B(0,1), contains (±1,0), and is invariant under the half-turn about {0}×Re; so o = 0 and g is on this line.

**Theorem 4.** Lemma B with a contact point at height −σ; Mx = Σλ_j(1+⟨p_j,x⟩)p_j ∈ K; Σλ_js_j² ≤ σ from (s_j+σ)(1−s_j) ≥ 0. The product of the two bounds gives (d+1)γ² < d−1. The asymptotic statement is right.

**Proposition 5.** Correct (d ≥ 3; the incentre 0 is unique; dominated convergence is justified). **Proposition 6.** Sections, moments, the substitution and the polynomial f are right; both quadratic factors are positive; c_3 > 0.59 confirmed with my own code: Ξ_3(0.59) = 0.0021825 and c_3 = 0.5970825.

## 3. Equality, uniqueness, degenerate bodies

* **Attainment.** Theorem 1 (all four), Theorem 2 (both), Theorem 4, Proposition 5: strict, never attained. Theorem 3 (a), (b): strict for d ≥ 3; for d = 2 equality holds for the figure M_h (this is the known planar extremal figure).
* **Uniqueness of the incentre** is never needed. The upper bounds hold for every incentre; in all extremal sequences the incentre is unique, so the constants stay sharp for any choice of the incentre.
* **Degenerate bodies.** Interior points are assumed and are needed for strictness: for a segment every point is an "incentre" with r = 0, and |i−o| = R occurs. The extremal sequences converge to bodies without interior points: a segment in Theorem 1, a (d−1)-dimensional simplex in Theorem 2, the plane figure M_h in Theorem 3 if d ≥ 3.
* **When (a) of Theorem 3 is empty.** If every set P of contact points with o ∈ conv P spans R^d affinely, then dist(g, aff P) = 0 and (a) says nothing. So for such bodies only Theorem 4 is available. The object does not hide this (its Section 11), but the sheet should not suggest more.

## 4. Fixes (all minor, fully specified)

* **F1 (required).** Header, Section 12 and the sheet text: Proposition 6 proves the failure of Lead 6 for d = 3 only. Either write "d = 3", or add Proposition 6' of Section 5 below (then "for every d ≥ 3" is correct).
* **F2 (required on the sheet).** Define "half-turn about a line ℓ" in R^d: the isometry that fixes ℓ pointwise and is −1 on ℓ^⊥ (for d = 2 this is the reflection in ℓ). Define γ_d (mean width of a unit segment) and "incentre" (not unique).
* **F3 (required on the sheet).** Say that for d = 2 the statement on c_d is the theorem of Dutkevich (1976) and Scott (1989).
* **F4 (recommended).** Compare Theorem 4 with the elementary bound |g−o| < (d/(d+1))R (Lemma B with a contact point at height ≤ 0). Theorem 4 improves it only in the second order in 1/d: 0.577 against 0.667 for d = 2, 0.707 against 0.750 for d = 3. The asymptotics C_d = 1−(1+o(1))/d already follows from the elementary bound and Lemma C (iii). In the same way the elementary constant for ⟨g−i,v⟩ is d/(d+1); Theorem 1 replaces it by the sharp (d−1)/d.
* **F5 (recommended).** Say that |i−o| < R is elementary (|i−o| ≤ R−r). What is added is that the constant is sharp in every dimension. For d = 2 the sharpness is classical: Euler's relation |i−o|² = R²−2Rr for thin acute isosceles triangles.
* **F6 (recommended).** Add the literature of Section 8.
* **F7 (editorial).** Ledger, line S: Lemma C proves c_2 > 11/30 = 0.3667 by hand, not c_2 > 0.37 (which holds by the interval computation; it is not used). On the sheet write g = c(K), since c(K) already denotes the centroid there and c_d is a constant.

## 5. Repair of F1 for every d ≥ 3 (mine)

**Proposition 6'.** Let d ≥ 3, p ⊥ u unit vectors, L_h = conv({±p} ∪ {x ∈ B(0,1): ⟨x,u⟩ ≥ h}), 0 < h < 1. Then sup_h |g(L_h)−o(L_h)| < c_d, although c_d is the sharp constant in the class of Theorem 3 (b), which contains all L_h.

*Proof.* o = 0, R = 1 because of ±p. L_h is invariant under the half-turn about Ru, so |g(L_h)| < c_d for each h by Theorem 3 (b) (strict for d ≥ 3). The function h ↦ |g(L_h)| is continuous on (0,1). It remains to see that both limits are < c_d.
*h → 0*: L_h tends to the half ball {|x| ≤ 1, ⟨x,u⟩ ≥ 0}, a convex body with circumcentre 0, contact points ±p and the same symmetry; by Theorem 3 (b) its centroid has distance < c_d from 0.
*h → 1*: let ρ = √(1−h²) → 0. As in the proof of Proposition 6 the section at height sh, 0 ≤ s < 1, is a translate of (1−s)[−p,p]+sρB^{d−1}, with volume κ_{d−1}(sρ)^{d−1}+2(1−s)κ_{d−2}(sρ)^{d−2}, where κ_m is the volume of the unit ball of R^m. The part of L_h with ⟨x,u⟩ ≥ h has volume O(ρ^{d+1}). So the term with ρ^{d−2} dominates and
|g(L_h)| → ∫_0^1s^{d−1}(1−s)ds / ∫_0^1s^{d−2}(1−s)ds = (d−1)/(d+1) < (d−9/10)/(d+1) < c_d by Lemma C (ii). ∎

Numerically max_h |g(L_h)| = 0.5669, 0.6532, 0.7109, 0.8421 for d = 3, 4, 5, 10, against c_d = 0.5971, 0.6896, 0.7481, 0.8719.

## 6. Three further sharp results that the same tools give (mine)

These are not in the object. **They have been checked only by me (proof and numerics); another reader should check this page before it is used.**

**S1 (centroid and circumcentre, directional width).** For all d ≥ 2, K and unit vectors v: |⟨g−o,v⟩| < ((d−1)/d)·w_K(v). The constant is optimal for every d.

*Proof.* Let o = 0, R = 1, a = h_K(−v), b = h_K(v); a, b ≥ 0. Let 0 = Σλ_jp_j, λ_j > 0, Σλ_j = 1, p_j ∈ K, |p_j| = 1, t_j = ⟨p_j,v⟩ ∈ [−a,b], M = Σλ_jp_j⊗p_j. As in Theorem 4, Mx = Σλ_j(1+⟨p_j,x⟩)p_j ∈ conv{p_j} ⊂ K for x ∈ K, so Lemma A gives
 (∗) d⟨g,v⟩ ≤ (d−1)b+⟨Mg,v⟩.
(i) *⟨Mg,v⟩ ≤ (d−1)a.* Let Π = Σλ_jt_j⁺ = Σλ_jt_j⁻ (equal since Σλ_jt_j = 0). Then Π ≤ b·Σ_{t_j>0}λ_j and Π ≤ a·Σ_{t_j<0}λ_j; multiply by a and b and add: (a+b)Π ≤ ab, so Π ≤ a. Hence ⟨Mg,v⟩ = Σλ_j⟨p_j,g⟩t_j ≤ 2|g|Π ≤ 2|g|a. If d ≥ 3, then 2|g| < 2 ≤ d−1. If d = 2, then 2|g| ≤ 2c_2 < 1 by the theorem of Dutkevich and Scott.
(ii) *(∗) is strict.* If not, ⟨x−Mx,ν(x)⟩ = 0 for almost every x ∈ ∂K with ⟨x,v⟩ < b. For x ∈ K, x ∉ {−p_j}, all weights λ_j(1+⟨p_j,x⟩) are positive, so Mx is in the relative interior of S = conv{p_j}. S lies in K, hence on one side of the supporting hyperplane at x, and this hyperplane contains Mx; so it contains S. Thus at almost every boundary point with ⟨x,v⟩ < b the normal is orthogonal to L = span S and the supporting hyperplane passes through 0. K is the intersection of its supporting half-spaces at almost all boundary points, so K = C∩{⟨x,v⟩ ≤ b} with a closed convex cone C ⊃ L. But L ≠ {0} contains a vector y ≠ 0 with ⟨y,v⟩ ≤ 0, and the ray through y is in K, a contradiction.
So d⟨g,v⟩ < (d−1)(a+b) = (d−1)w_K(v); the same for −v.
*Sharpness.* In R×R^{d−2}×R let 0 < H < 1/2, s = √(1−2H²), K_H = conv({±e_1} ∪ {(x,y,H): |x| ≤ s, |y| ≤ H}). K_H ⊂ B(0,1), so o = 0, R = 1. The section at height tH is an interval of length 2(1−(1−s)t) times a ball of radius tH in R^{d−2}, so ⟨g,e_d⟩/w(e_d) = ∫_0^1t^{d−1}(1−(1−s)t)dt/∫_0^1t^{d−2}(1−(1−s)t)dt → (d−1)/d as H → 0. ∎

**S2 (incentre and circumcentre, mean width).** |i−o| < w̄(K)/(2γ_d), optimal for every d ≥ 2.

*Proof.* w̄(K) ≥ 2γ_dR is a theorem of Linhart (Arch. Math. 29 (1977), 558–560; also Theorem 1.4 (i) of arXiv:1909.00782, in the form V_1(K) ≥ 2R(K)). Short proof: with o = 0, R = 1 and λ_j, p_j as above, t_j = ⟨p_j,v⟩, A = max t_j, B = −min t_j, the sum of λ_j(A−t_j)(t_j+B) ≥ 0 gives AB ≥ Σλ_jt_j², so w_K(v) ≥ A+B ≥ 2√(AB) ≥ 2Σλ_j|t_j|; average over v. Hence |i−o| ≤ R−r < R ≤ w̄/(2γ_d). *Sharpness*: conv({±e_1} ∪ B((1−ε)e_1,ε²)) has o = 0, R = 1, the only incentre (1−ε)e_1 (slab |x_d| ≤ ε²), and w̄ → 2γ_d. ∎

**S3 (incentre and circumcentre, directional width).** For d ≥ 3: |⟨i−o,v⟩| < w_K(v), and the constant 1 is optimal. For d = 2: |⟨i−o,v⟩| ≤ ½w_K(v), and equality occurs.

*Proof for d ≥ 3.* o ∈ K and B(i,r) ⊂ K give |⟨i−o,v⟩| ≤ w_K(v)−r. Optimal: K_ε = conv({±e_1} ∪ B((1−ε)e_2,ε²)) has o = 0, R = 1, the only incentre (1−ε)e_2 (slab |x_3| ≤ ε²), and for small ε w(e_2) = 1−ε+ε².
*Proof for d = 2.* Let o = 0, R = 1, v = e_2, s = ⟨i,v⟩ > 0, a = h_K(−v) ≥ 0, b = h_K(v) ≥ s+r. If a = 1, then 2s < 2b ≤ b+1 = w_K(v). Let a < 1.
(1) *There are p, q ∈ K, |p| = |q| = 1, with p_1 ≥ √(1−a²), q_1 ≤ −√(1−a²) and p_2, q_2 ≤ a.* All contact points have height ≥ −a. If there were no such p, all contact points would lie on the arc from (√(1−a²),a) (excluded) over the top to z_0 = (−√(1−a²),−a) (included). This is a half-open half circle, so 0 ∈ conv of the contact points would force all of them with positive weight to be z_0 ≠ 0, a contradiction. The same for q.
(2) *s−r ≤ a.* Suppose s−r > a. Among the contact normals of B(i,r) (0 is in their convex hull) there is n with n_2 ≤ 0. Let z = i+rn ∈ K. Then z_2 ≥ s−r > a and |z| ≤ 1, so |z_1| < √(1−a²). If n_1 ≥ 0, then ⟨p−z,n⟩ = (p_1−z_1)n_1+(p_2−z_2)n_2 with p_1−z_1 > 0, p_2−z_2 < 0, n_2 ≤ 0, n ≠ 0; so it is > 0, which contradicts p ∈ K ⊂ {⟨x−z,n⟩ ≤ 0}. If n_1 < 0, use q.
(3) w_K(v) = a+b ≥ (s−r)+(s+r) = 2s.
*Equality*: K = conv({±e_1} ∪ B(ρe_2,ρ)), 0 < ρ ≤ 1/2, has o = 0, r = ρ, i = ρe_2, w_K(e_2) = 2ρ. ∎
(For d = 2 this contains the diameter bound of Theorem 2 with "≤".)

## 7. Numerics (no violation anywhere)

`code_audit_A/`, own routines for polytopes (centroid, incentre by linear programming, smallest ball).
* `check_bounds.py`: largest ratio to the claimed bound in the order 1(a), 1(b), 2(R), 2(diam), 4. d = 2 (3224 bodies): .880, .880, .9995, .9995, .653. d = 3 (5381): .797, .733, .983, .851, .694. d = 4 (6732): .914, .914, .979, .799, .765. Local ascents: at most .9875 of the bounds.
* `check_theorem3.py`: inequality (7.3) in 6000 random cases, no violation; the bracket of Step 3 is ≤ 0 for all tested σ; ascents over bodies with contact points at height −σ reach .9975 (d = 2), .9705 (d = 3), .932 (d = 4) of c_d, less for larger σ; Lemma C, Lemma D, table of c_d confirmed.
* `thin_limit.py`: attack on the conjecture C_d = c_d in the limit of thin bodies with general positions of the contact points: at most .989, .987, .998, .998 of c_d for d = 3, 4, 6, 12 (a few searches for each d; evidence only).
* `check_supplements.py`, `check_supplement_lemmas.py`: S1: best values .4935, .6360, .6916 for d = 2, 3, 4 against 1/2, 2/3, 3/4; Lemma A and (i) in about 30000 tests for each d; S3 in the plane: 88000 tests of (2), best ratio .50000; Linhart's inequality for d = 2, 3; Proposition 6' for d = 3, …, 30.
* The object's `check_centres.py`, run on a copy: both interval sign checks and the table are reproduced.

## 8. Literature and novelty

Searches on 22 December 2026: arXiv (26 queries), zbMATH (10), web (about 15), citing papers of Scott, Dutkevich and Nazarov–Ryabogin–Yaskin (by title). One citation index (OpenAlex) was not reachable. I did not open the full texts of Dutkevich, Scott, Linhart and Groemer. The planar theorem of Dutkevich and Scott is taken from the sheet and from three secondary sources (listed below), which agree; Linhart's theorem is taken from arXiv:1909.00782 and arXiv:2511.11901, and a short proof is in Section 6.

**Known.**
* |g−o| ≤ c_2R in the plane: Dutkevich 1976, Scott 1989; also Finch, *Mathematical Constants*, Section 8.19; OEIS A379565; Dragomir–Keady 1996, Theorem C.1.
* |g−o| ≤ 0.2139… diam in the plane: Eggleston 1969.
* w̄ ≥ 2γ_dR: Linhart 1977 (used in S2).
* R+r ≤ diam, with equality only if every incentre is a circumcentre: Brandenberg–González Merino, arXiv:1412.8693, Lemma 2.4, and older Euclidean sources cited there. It gives |i−o| ≤ diam−2r, not the bound of Theorem 2.
* For *simplices*: R²−|i−o|² ≥ d²r², R²−|g−o|² ≥ d²r² (Klamkin; Yang–Wang; quoted in DOI 10.1186/s13660-015-0572-0, (3.2), (3.3)), and |i−o|² ≤ (R−dr)(R+(d−2)r) (Grace, Danielsson for d = 3; Egan's conjecture, proved in arXiv:2310.10816). Here o is the centre of the sphere through the vertices. None of these gives a bound by the diameter or the width.

**Related, without these bounds.** Brasco–Magnanini, *The heart of a convex body* (the heart contains g, o and, if unique, i; only lower bounds for its diameter); Hernández Cifre and coauthors (planar bodies with given minimal annulus and inradius; intrinsic volumes and successive radii); Brandenberg, González Merino, Grundbacher and coauthors (Minkowski asymmetry, symmetrizations, diameter–width ratio, complete bodies, arXiv:2108.07203, 2306.11460, 2312.17512, 2512.04633, 2607.27041 and others: radii and containment, no distances between these centres); Myroshnychenko–Ryabogin–Tatarko–Yaskin, arXiv:2611.11635 (centroid and boundary centroid). I found no result of Groemer on these pairs.

**Novelty verdict.**
* Theorem 1: new as far as I can tell, in every dimension including d = 2.
* Theorem 2: the diameter bound and the sharpness for d ≥ 3 are new as far as I can tell; |i−o| < R is elementary; its sharpness for d = 2 is classical.
* Theorem 3: known for d = 2 (Dutkevich, Scott); new as far as I can tell for d ≥ 3.
* Theorem 4: new as far as I can tell, a second-order improvement of the elementary bound.
* Propositions 5, 6: new as far as I can tell, minor.
* S1, S3: new as far as I can tell. S2: immediate from Linhart's theorem.

## 9. Which pairs are settled now (question of the sheet)

"Settled" means: the sharp constant is known for all convex bodies in the stated dimensions.

| Pair | Functional | Dimensions | Sharp constant | Attained | Source |
|---|---|---|---|---|---|
| centroid, incentre | directional width | all d ≥ 2 | (d−1)/d | no | Theorem 1 |
| | diameter | all | (d−1)/d | no | Theorem 1 |
| | circumradius | all | 2(d−1)/d | no | Theorem 1 |
| | mean width | all | (d−1)/(dγ_d) | no | Theorem 1 |
| incentre, circumcentre | circumradius | all | 1 | no | Theorem 2 |
| | diameter | all | √((d−1)/(2d)) | no | Theorem 2 |
| | mean width | all | 1/(2γ_d) | no | S2 (mine) |
| | directional width | d ≥ 3; d = 2 | 1; 1/2 | no; yes | S3 (mine) |
| centroid, circumcentre | directional width | all | (d−1)/d | no | S1 (mine) |
| | circumradius | d = 2 | c_2 = 0.42787… | yes | known (Dutkevich, Scott) |
| | diameter | d = 2 | 0.2139… | yes | known (Eggleston) |
| Steiner point, incentre | directional width | d ≥ 3 | 1 | no | Proposition 5 |

**Partly settled:** (centroid, circumcentre), circumradius, d ≥ 3: sharp constant c_d for bodies with a half-turn symmetry and for the distance to a contact flat; in general c_d ≤ C_d ≤ √((d−1)/(d+1)).
**Still open (as far as I know):** C_d = c_d for d ≥ 3; (centroid, circumcentre) for the diameter if d ≥ 3 and for the mean width; (Steiner point, incentre) for d = 2 and for the other functionals; all pairs of the boundary centroid with i or o, and of the Steiner point with o. (The object's remark that (d−1)/d is a lower bound for the pair (boundary centroid, incentre) is right: in K_ε the two large faces carry almost all of the surface area.)

## 10. Wording that I accept on the sheet

With F1 repaired by Proposition 6'. The label "verified" needs the blind reconstruction too; I have not seen it.

```latex
\textbf{Centroid and incentre (every dimension).} Let $K\subset\R^d$, $d\ge2$, be a convex body with centroid $g=c(K)$, circumcentre $o$
and circumradius $R$. Let $i$ be an incentre (the centre of a largest inscribed ball; it need not be unique), and let $\gamma_d$ be the mean
width of a unit segment. Then for every unit vector $u$
\[
|\langle g-i,u\rangle|<\tfrac{d-1}d\,w_K(u),\qquad |g-i|<\tfrac{d-1}d\,\mathrm{diam}\,K\le\tfrac{2(d-1)}d\,R,\qquad
|g-i|<\tfrac{d-1}{d\gamma_d}\,\overline w(K),
\]
and all constants are sharp (thin bodies). \emph{Upper bound.} Let $i=0$ and let $n_k$ be contact normals of the largest inscribed ball $rB$
with $\sum\mu_kn_k=0$, $\mu_k>0$, $\sum\mu_k=1$. The matrix $M=\sum\mu_kn_k\otimes n_k$ has trace $1$ and maps $K$ into $rB$, since
$Mx=\sum\mu_k(1-\langle x,n_k\rangle/r)(-rn_k)$. The field $(h_K(u)-\langle x,u\rangle)(x-Mx)$ has nonnegative flux through $\partial K$;
the divergence theorem gives $d\langle g,u\rangle\le(d-1)h_K(u)+\langle Mg,u\rangle<(d-1)h_K(u)+r\le(d-1)w_K(u)$.

\textbf{Incentre and circumcentre (every dimension).} $|i-o|<R$ (elementary) and $|i-o|<\sqrt{(d-1)/(2d)}\,\mathrm{diam}\,K$; both constants
are sharp for every $d\ge2$.

\textbf{Centroid and circumcentre.} Let $c_d$ be the root $\gamma\in(0,\frac d{d+1})$ of
$\int_h^1(t-\gamma)t^{d-2}\sqrt{1-t^2}\,dt=\frac{h^d}{(d-1)d(d+1)}$, $h=\frac{d+1}d\gamma$ ($c_2=0.4278\ldots$, $c_3=0.5970\ldots$).
If $P$ is a set of contact points of the circumscribed ball with $o\in\mathrm{conv}\,P$, then the distance from $g$ to the flat spanned by $P$
is at most $c_dR$. If $K$ is invariant under a half-turn about a line $\ell$ (the isometry that fixes $\ell$ pointwise and is $-1$ on
$\ell^\perp$), then $|g-o|\le c_dR$. The constant $c_d$ is sharp in both statements. For $d=2$ they are contained in the theorem of Dutkevich
and Scott. For $d\ge3$ the inequalities are strict, thin bodies approach the constant, and the convex hulls of a cap of the circumscribed
ball and two antipodal points orthogonal to the axis of the cap do not. For all bodies $|g-o|<\sqrt{(d-1)/(d+1)}\,R$ (the elementary bound is $\frac d{d+1}R$).
\emph{Open for $d\ge3$:} is $|g-o|\le c_dR$ for all $K$? As far as we know these results are new, except for the stated planar case.
```

In the paragraph "Still open" of the sheet replace "other pairs of centres (incentre, circumcentre in higher dimensions, \ldots)" by:

```latex
the centroid and the circumcentre for $d\ge3$ (is $c_d$ the sharp constant relative to $R$ for all bodies? the diameter), and relative to the
mean width for all $d$; the boundary centroid or the Steiner point against the incentre or the circumcentre (except the trivial width bound
$|\langle s(K)-i,u\rangle|<w_K(u)$, which is sharp for $d\ge3$).
```

Optional, only after another reader has checked Section 6:

```latex
\textbf{Further sharp bounds.} For every convex body $K\subset\R^d$ and every unit vector $u$: $|\langle g-o,u\rangle|<\frac{d-1}d\,w_K(u)$;
$|i-o|<\overline w(K)/(2\gamma_d)$ (from Linhart's inequality $\overline w\ge2\gamma_dR$); $|\langle i-o,u\rangle|<w_K(u)$ if $d\ge3$ and
$|\langle i-o,u\rangle|\le\frac12w_K(u)$ if $d=2$. All constants are sharp; only the last one is attained.
```

If Section 6 is not used, the sheet must also list as open: (centroid, circumcentre) and (incentre, circumcentre) for the directional width, and (incentre, circumcentre) for the mean width.

## 11. Limits of this audit

Proofs were checked by hand; the numerical tests are evidence, not proof. "New as far as I can tell" rests on the searches of Section 8. Proposition 6' and S1–S3 are mine and have no second reader yet.
