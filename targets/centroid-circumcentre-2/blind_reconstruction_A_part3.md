Curated by Paata Ivanisvili

# Blind reconstruction, part 3 (N121, second target): Theorems 5 and 6

22 December 2026. Started 09:26 PT, complete proofs on file by 09:30 PT. FINAL VERSION, 09:34 PT. Level 1.
**Read:** the rules for blind reconstructions and `blind_statements_A_part3.md` (md5 e047a42c96a0273d52f7e8d760f31bd7). Nothing else in the target folder was listed or opened; the hints file was not opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 5, inequality | **VALID**, complete proof for all convex bodies | §1 |
| Theorem 5, equality for cones | **VALID**, complete proof | §1, Step 4 |
| Theorem 6, the four strict inequalities | **VALID**, complete proof | §2 |
| Theorem 6, optimality of the four constants for every d ≥ 2 | **VALID**, complete proof | §3 |

No correction of the statements is needed. For a version of one page: Steps 1–4 of §1, then §2 (the Lemma can also be quoted, see §5) and §3.

**Notation.** S is the (d−1)-dimensional Hausdorff measure, ν(x) the outer unit normal of K at x ∈ ∂K (it is unique for almost every x), B the closed unit ball. We translate p, or the incentre i, to the origin. If 0 ∈ K, then h_K ≥ 0, h_K(ν(x)) = ⟨x,ν(x)⟩ almost everywhere on ∂K, and dist(0,∂K) = min h_K. By the divergence theorem
 (0) ∫_{∂K} ν dS = 0, ∫_{∂K} h_K(ν) dS = d|K|.

## 1. Theorem 5

Let p = 0, b = h_K(u) ≥ 0, ρ = dist(0,∂K), M = ∫_{∂K}⟨x,u⟩dS.

**Step 1: comparison of ∂K and ∂(tK).** Let 0 < t < 1. As 0 ∈ K, tK ⊂ K. Let f_t: ∂K → ∂(tK) be the nearest point map onto tK. It is 1-Lipschitz, and it is onto: from y ∈ ∂(tK) go in the direction of an outer normal of tK at y until K is left; the last point x ∈ K has f_t(x) = y. So S(A) ≤ S(f_t^{−1}(A)) for all Borel sets A ⊂ ∂(tK), and therefore ∫_{∂(tK)}φ dS ≤ ∫_{∂K}φ(f_t(x))dS(x) for every continuous φ ≥ 0. Take φ(y) = b − ⟨y,u⟩; it is ≥ 0 on K. The left side is t^{d−1}b|∂K| − t^dM, and φ(f_t(x)) = b − ⟨x,u⟩ + ⟨x−f_t(x),u⟩. Hence
 (1) (1−t^d)M ≤ (1−t^{d−1})b|∂K| + ∫_{∂K}⟨x−f_t(x),u⟩dS(x).

**Step 2: the limit t → 1.** *Claim:* v_t := (x−f_t(x))/(1−t) → h_K(ν)ν, ν = ν(x), for almost every x ∈ ∂K. Moreover |v_t| ≤ |x|, because tx ∈ tK.
Let x be a point at which ∂K has a unique supporting hyperplane; almost all points are of this kind. Put h = h_K(ν) = ⟨x,ν⟩. Since tK lies in {⟨y,ν⟩ ≤ th}, we have ⟨v_t,ν⟩ ≥ h. The point z = x − (1−t)hν satisfies ⟨z/t,ν⟩ = h, so z/t lies in the tangent hyperplane of K at x, and |z/t − x| = (1−t)|x−hν|/t. As ∂K is differentiable at x, a point y of this hyperplane has distance o(|y−x|) from K. So dist(z/t,K) = o(1−t), hence dist(z,tK) = o(1−t) and |x−f_t(x)| = dist(x,tK) ≤ |x−z| + o(1−t) = (1−t)h + o(1−t). So |v_t| ≤ h + o(1) and
|v_t − hν|² = |v_t|² − 2h⟨v_t,ν⟩ + h² ≤ (h+o(1))² − h² → 0.
Divide (1) by 1−t and let t → 1. By dominated convergence
 (2) dM ≤ (d−1)b|∂K| + ∫_{∂K}h_K(ν)⟨ν,u⟩dS.

**Step 3: the last term.** By (0), and since h_K(ν) ≥ ρ and ⟨ν,u⟩ ≤ 1,
 (3) ∫_{∂K}h_K(ν)⟨ν,u⟩dS = ∫_{∂K}(h_K(ν)−ρ)⟨ν,u⟩dS ≤ ∫_{∂K}(h_K(ν)−ρ)dS = d|K| − ρ|∂K|.
(2) and (3), divided by |∂K|, are the inequality of Theorem 5. ∎

**Step 4: equality for cones.** Let K = conv({0} ∪ A) with a (d−1)-dimensional convex body A ⊂ {⟨x,u⟩ = b}, b > 0. Then ρ = 0 and h_K(u) = b. Let L be the closure of ∂K∖A (the lateral surface). For 0 < s < 1 the part of L in {⟨x,u⟩ ≤ sb} is sL, and S(sL) = s^{d−1}S(L). So the mean of ⟨x,u⟩ over L is b∫_0^1s·(d−1)s^{d−2}ds = b(d−1)/d. With d|K| = bS(A) we get
dM = (d−1)bS(L) + dbS(A) = (d−1)b|∂K| + d|K|. ∎

**Second proof of (2), by polytopes.** Let K be a polytope with 0 ∈ K, F a facet with normal ν and h = h_K(ν). On F the field X(x) = ⟨x,u⟩(x−hν) is tangential, and div X = d⟨x,u⟩ − h⟨ν,u⟩; the field x−hν has divergence d−1. For a face E ⊂ F of dimension d−2 let n_{F,E} be the unit conormal: it is parallel to F, orthogonal to E, and points out of F. The divergence theorem on every facet, summed over all facets, gives
 dM − ∫_{∂K}h_K(ν)⟨ν,u⟩dS = Σ_Em_E∫_E⟨x,u⟩dH^{d−2}, (d−1)|∂K| = Σ_Em_EH^{d−2}(E), m_E = ⟨x, n_{F,E}+n_{F′,E}⟩ for x ∈ E,
where F, F′ are the two facets that contain E; m_E does not depend on x ∈ E. For x in the relative interior of E, K lies in x + V + {−αn_{F,E}−βn_{F′,E}: α,β ≥ 0}, where V is the linear space parallel to E. The point 0 ∈ K has such a representation, and this gives m_E = (α+β)(1+⟨n_{F,E},n_{F′,E}⟩) ≥ 0. With ⟨x,u⟩ ≤ b we get (2). The general case follows by approximation with polytopes P_n ⊂ K, 0 ∈ P_n: all terms in Theorem 5 are continuous in the Hausdorff metric (for ∫⟨x,u⟩dS use the nearest point maps ∂K → ∂P_n as in Step 1, together with |∂P_n| → |∂K|).

*Reformulation.* (2) for all u says that the point a := (d·c(∂K) − |∂K|^{−1}∫h_K(ν)ν dS)/(d−1) belongs to K.

## 2. Theorem 6: the inequalities

Let i = 0. Then B(0,r) ⊂ K, so h_K ≥ r, and dist(0,∂K) = r.

**Lemma.** |K| < r|∂K|.
*Proof.* Let δ(x) = dist(x,∂K) for x ∈ K. It is concave on K with maximum r, and |∇δ| = 1 almost everywhere in K. For 0 < t < r let K_t = {δ ≥ t}; this is a convex body and {δ = t} = ∂K_t. The coarea formula gives |K| = ∫_0^r|∂K_t|dt. Let D = max h_K ≥ r. If x ∈ K_t and v is a unit vector, then x+tv ∈ K, so ⟨x,v⟩ ≤ h_K(v) − t ≤ (1−t/D)h_K(v). Hence K_t ⊂ (1−t/D)K. The surface area is monotone for convex bodies, so |∂K_t| ≤ (1−t/D)^{d−1}|∂K| < |∂K|. ∎

By Theorem 5 with p = i = 0, the Lemma, and r ≤ h_K(−u),
 d⟨c(∂K),u⟩ ≤ (d−1)h_K(u) + d|K|/|∂K| − r < (d−1)(h_K(u)+r) ≤ (d−1)(h_K(u)+h_K(−u)) = (d−1)w_K(u).
The same holds for −u. This is the first inequality:
 (4) |⟨c(∂K)−i,u⟩| < ((d−1)/d)·w_K(u) for every unit vector u.
If c(∂K) = i, the other three are trivial. Otherwise apply (4) to u = (c(∂K)−i)/|c(∂K)−i|:
 |c(∂K)−i| < ((d−1)/d)·w_K(u) ≤ ((d−1)/d)·diam K.
Now diam K ≤ 2R. And K contains a segment of length diam K, so w̄(K) ≥ γ_d·diam K, because the width is monotone in every direction. ∎

*Remarks.* (a) The proof gives more: ⟨c(∂K)−i,u⟩ < ((d−1)/d)(h_{K−i}(u)+r). (b) (4) for all u is the same as c(∂K)−i ∈ ((d−1)/d)·int(K−K).

## 3. Theorem 6: optimality

Write x = (s,y,z) ∈ ℝ×ℝ^{d−2}×ℝ (for d = 2 there is no y). For 0 < η ≤ 1 and small ε > 0 let
 C_η = {(s,y): 0 ≤ s ≤ 1, |y| ≤ ηs} ⊂ ℝ^{d−1}, K = K_{η,ε} = {(s,y,z): (s,y) ∈ C_η, |z| ≤ ε(2−s)}.
C_η is a (d−1)-dimensional cone with apex 0 (for d = 2 it is [0,1]). K is an intersection of convex sets with interior points: a flat cone that is thickest at the apex. Let u = (1,0,0). Fix η and let ε → 0.

*Centroid.* ∂K consists of two graphs over C_η, each with area (1+ε²)^{1/2}|C_η|, and of a part over ∂C_η with area O(ε). So c(∂K) → (centroid of C_η, 0) = ((d−1)/d)·u, since s has the density (d−1)s^{d−2} on C_η.

*Incentres.* Let i = (s_0,y_0,z_0) be an incentre. The points i ± r(0,0,1) belong to K, so r ≤ ε(2−s_0). On the other hand let s_1 = 2ε(1+η²)^{1/2}/η (s_1 = 2ε for d = 2). The distance of the point (s_1,0,0) is 2ε to the lateral boundary {|y| = ηs} (to {s = 0} if d = 2), ε(2−s_1)/(1+ε²)^{1/2} to each of the hyperplanes |z| = ε(2−s), and 1−s_1 to {s = 1}. So for small ε
 ε(2−s_0) ≥ r ≥ ε(2−s_1)/(1+ε²)^{1/2}, hence 0 ≤ s_0 ≤ 2 − (2−s_1)/(1+ε²)^{1/2} → 0.
As |y_0| ≤ ηs_0 and |z_0| ≤ 2ε, every incentre tends to 0.

*Conclusion.* For fixed η and ε → 0 we have ⟨c(∂K)−i,u⟩ → (d−1)/d and |c(∂K)−i| → (d−1)/d, while w_K(u) = 1. This proves the optimality of the first constant. K tends to C_η, and C_η lies within the distance η of the segment [0,u]. So the limits of diam K, 2R and w̄(K) for ε → 0 are at most (1+4η²)^{1/2}, (1+4η²)^{1/2} and γ_d+2η. Now let η → 0: the quotients of |c(∂K)−i| and diam K, R, w̄(K) come arbitrarily close to (d−1)/d, 2(d−1)/d and (d−1)/(dγ_d). ∎

## 4. Checks

*Degenerate cases.* K = B, p = 0: the inequality of Theorem 5 is 0 ≤ (d−1). K = B, p = −u: d ≤ 2d−1. p ∈ ∂K is allowed; then ρ = 0, and h_K(ν) = 0 may happen on facets that contain p. In Theorem 6 the point c(∂K) = i is trivial, and the choice of the incentre plays no role in the proof (only B(i,r) ⊂ K is used).

*Numerical tests* (not used in any proof; the code is not in the repository, since the task names no code folder).
- Theorem 5, random polytopes (1500, 1500, 400, 400 in dimension 2, 3, 4, 5), p a random point or a vertex, u random or a facet normal: (right side − left side)/width ≥ −2·10⁻¹⁵, that is, no violation beyond rounding.
- Theorem 5, equality for 200 random cones in each of the dimensions 2, 3, 4: error at most 3·10⁻¹³.
- Lemma: the largest value of |K|/(r|∂K|) was 0.82. Theorem 6: the largest quotient of the two sides was 0.98 (d = 2).
- The bodies K_{η,ε} of §3 with η = 0.01, ε = 10⁻⁶: the quotients of the left side and the constant times width, diameter, mean width are 1.000, 1.000, 1.000 for d = 2; 0.9996, 0.9996, 0.990 for d = 3; 0.9997, 0.9996, 0.984 for d = 4. The incentre has s_0 = 2·10⁻⁴ for d = 3, 4, as §3 predicts.

## 5. Literature

Searched after the proofs were on file, 09:31–09:33 PT: five web searches, eight queries to the arXiv interface. No result came from a copy of this repository. The search was short.
- *Theorems 5 and 6:* not found. The nearest results compare c(∂K) with the centroid c(K) of the body: F. Nazarov, D. Ryabogin, V. Yaskin (arXiv:2305.15646; plane, |⟨c(∂K)−c(K),u⟩| ≤ w_K(u)/6), and the preprint arXiv:2611.11635 (S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, 8 November 2026; all dimensions, sharp constant D_d). I read the introductions and searched both texts for incentre, inradius, inscribed ball and related words: they do not occur in this sense, and I saw no inequality like Theorem 5. The first paper names other pairs of distinguished points and other notions of size as open questions. Flat bodies whose surface is concentrated on two graphs are used in the second paper too, for the sharpness of D_d.
- *Tools:* standard. (2) is the first variation of ∫(b−⟨x,u⟩)dS under dilations; for smooth K it reads d∫x dS = ∫h_Kν dS + ∫H h_K x dS (H the sum of the principal curvatures), a Minkowski type formula with a weight (compare C.-C. Hsiung, Math. Scand. 2 (1954), 286–294).
- *Lemma:* known. |K| ≤ r|∂K| is Proposition 2 of B. Sewell, arXiv:2401.03593 (2024), with a short proof for polytopes. Stronger: |K| ≤ r|∂K| − (d−1)|B|r^d, a conjecture of Wills, proved by Bokowski and by Diskant in 1973 (quoted from J. R. Sangwine-Yager, Pacific J. Math. 134 (1988), 173–178, and F. Chen, Math. Inequal. Appl. 14 (2011), 825–831; the originals were not opened). With it one gets d⟨c(∂K)−i,u⟩ ≤ (d−1)(h_{K−i}(u)+r) − d(d−1)|B|r^d/|∂K|.

**Novelty.** As far as I can tell Theorems 5 and 6 are new; the proofs are short and use standard tools.
