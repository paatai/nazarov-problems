Curated by Paata Ivanisvili

# N108, n = 3: every solution of Π²K = cK that is not strictly convex is a prism

Problem id: N108. Constructor A. Started 22 December 2026, 01:06 PT.

**Status: PROVED (partial answer to the problem)**: complete proofs below; not yet audited.
* The solutions of Π²K = cK in R³ (hence also of ΠK = TK) that are not strictly convex are classified completely: they are the prisms A(C×[−1,1]). There is no hypothesis on the number of atoms, and no computer certificate is used. This contains items (iii), (vi), (vii), (viii) of the sheet, in which only ΠK = TK with finitely many atoms was settled.
* All other solutions K are strictly convex and smooth, ΠK is strictly convex and smooth, and S_K, S_{ΠK} have full support and vanish on great circles.
* For ΠK = TK a normal form reduces the open part to ΠK = λK and ΠK = λR_{π/n}K with K invariant under R_{2π/n}.
* **Still open:** are the strictly convex solutions ellipsoids? (Known for bodies of revolution, sheet item (ix), and near the ball.)
* Lead 5 of the second sweep contains a false step; see Section 9.

## 1. Claims

A *prism* is a set A(C×[−1,1]) with A ∈ GL(3) and C ⊂ R² a convex body, C = −C.

> **Theorem 1.** Let K ⊂ R³ be a convex body with Π²K = cK, c > 0. Then exactly one of the following holds.
> (a) K is a prism.
> (b) K and ΠK are strictly convex and smooth (one outer unit normal at each boundary point); S_K and S_{ΠK} vanish on every great circle and have support S².
>
> **Corollary 2.** The same holds if ΠK = TK for some T ∈ GL(3).
>
> **Theorem 3 (entropy form of the de Bruijn–Erdős theorem).** Let w_1, w_2, … be finitely or countably many pairwise non-parallel unit vectors in R³, not all in one plane, b_j > 0, Σb_j < ∞, and let P(X=x,Y=y,Z=z) be proportional to b_xb_yb_z|det(w_x,w_y,w_z)|. If H(X) < ∞, then H(span(w_X,w_Y)) ≥ H(X), with equality if and only if all w_j except one lie in one plane.
>
> **Proposition 4 (normal form, all d ≥ 2).** If ΠK = TK with T ∈ GL(d), then some linear image K' of K satisfies ΠK' = λVK', V²K' = K' with λ > 0 and V orthogonal.
>
> **Corollary 5.** If K ⊂ R³, ΠK = TK, and K is neither an ellipsoid nor a prism, then a linear image K' of K is strictly convex and smooth and satisfies ΠK' = λK', or ΠK' = λR_{π/n}K' and R_{2π/n}K' = K' for an integer n ≥ 1, where R_φ is the rotation by φ about a fixed axis.

**Main idea.** Points and lines: let the "points" be the atoms of S_{ΠK} (facets of ΠK, segment summands of K) and the "lines" the atoms of S_K (facets of K), with incidence = orthogonality. Weil's theorem for polytopes is an equality case of the de Bruijn–Erdős theorem (n non-collinear points span at least n lines). For bodies with diffuse parts and infinitely many atoms, cardinalities are useless. We use two weighted versions. First, a double count of incidences with the affine invariant weights A_i = 16α_ih_K(e_i)/c and B_j shows that a facet of a non-prism solution has no diffuse part, and then that S_K and S_{ΠK} are purely atomic (Section 4). Second, the entropy inequality of Theorem 3, applied to K and to ΠK, whose random triangles have the same side and vertex distributions, excludes the purely atomic case (Sections 5–7).

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1, L2 | S_L on a great circle; facets of ΠL (Section 3) | [proved] |
| P6 | weighted double count; no diffuse part in facets (Section 4) | [proved] |
| P7 | one atom and not a prism ⇒ S_K, S_{ΠK} purely atomic | [proved] |
| L8 | configurations: near-pencil, or infinitely many points on every line | [proved]; uses the Sylvester–Gallai theorem |
| L9, L10 | side and vertex laws agree; entropies are finite | [proved] |
| T1, C2, T3, P4, C5 | as above | [proved]; C5 uses sheet item (ix) |
| N | exact checks of the identities on prisms, tests of Theorem 3 (`code_A/check_identities.py`) | sanity checks only, not used |

## 3. Notation; the facets of K = ΠL

**Conventions.** For an even finite Borel measure ρ on S² (or on a great circle), Z(ρ) is the compact convex set with support function x ↦ ∫|x·v|dρ(v). So ΠK = Z(½S_K) by Cauchy's formula. Lower-case names w, e, v, u denote unit vectors. For a unit vector e let R_e be the rotation by 90° in the plane e^⊥. "Atoms" of an even measure come in pairs ±u; an even measure on a great circle is the sum of its atomic part and its *diffuse* part (without atoms).

**Normalisation.** Let Π²K = cK. As Π²K = −Π²K, K = −K. Since Π(tK) = t²ΠK, the body tK with t³c = 1 satisfies Π²(tK) = tK. So we assume c = 1 and put L = ΠK:

(3.1) L = ΠK = Z(½S_K), K = ΠL = Z(½S_L).

This system is symmetric in K and L. By Fubini 3|L| = ∫h_LdS_L = ½∬|u·v|dS_K(u)dS_L(v) = ∫h_KdS_K = 3|K|. Put V := |K| = |L|. Recall Π(AK) = |det A|A^{−t}ΠK and, for C = −C ⊂ R², Π(C×[−t,t]) = (4tR_{90}C)×[−|C|,|C|]; so *K is a prism if and only if L is a prism*.

**Faces.** For M = Z(½ρ) the face F(M,u) = {x ∈ M: x·u = h_M(u)} is a translate of Z(½ρ|_{u^⊥}) (differentiate h_M at u; Schneider, *Convex Bodies*, Thm 1.7.2). Let ±e_i (i ∈ I) be the atoms of S_K, α_i = S_K({e_i}), and ±w_j (j ∈ J) the atoms of S_L, β_j = S_L({w_j}); I, J are finite, countable or empty. Put
 F_i = Z(½S_L|_{e_i^⊥}), |F_i| = α_i; Q_j = Z(½S_K|_{w_j^⊥}), |Q_j| = β_j,
the centred facets of K with normal e_i and of L with normal w_j. Write **i~j** if e_i·w_j = 0, and then v_ij = e_i×w_j. Finally put

(3.2) A_i = 16α_ih_K(e_i), B_j = 16β_jh_L(w_j).

**Lemma 1.** Let M ⊂ R³ be a convex body, e a unit vector, and for p in the boundary of the planar body M|e^⊥ let ℓ(p) be the length of M∩(p+Re). For a Borel set ω ⊂ e^⊥∩S² let ν^{−1}(ω) be the set of boundary points of M|e^⊥ with an outer normal in ω. Then S_M(ω) = ∫_{ν^{−1}(ω)}ℓ dH¹.

*Proof.* A point x ∈ M has an outer normal u ⊥ e if and only if its projection x|e^⊥ lies in the boundary of M|e^⊥ and has the outer normal u there. So the set of x ∈ ∂M with a normal in ω is {x ∈ M: x|e^⊥ ∈ ν^{−1}(ω)}, a part of the cylinder over a rectifiable curve, and its area is given by Fubini's theorem. ∎

**Lemma 2.** Let i ∈ I and let s_i be the length measure of L|e_i^⊥ (the surface area measure of this planar body, a measure on e_i^⊥∩S²). There are β'_ij ≥ 0 with
 S_L|_{e_i^⊥} = 2α_is_i + Σ_{j~i}β'_ij(δ_{w_j}+δ_{−w_j}).

*Proof.* Let e = e_i. By (3.1), L = α_i[−e,e]+L', L' = Z(½ρ'), where ρ' is S_K without the atoms ±e. The fibres of L over the boundary points p of L|e^⊥ = L'|e^⊥ have the length 2α_i+ℓ_{L'}(p). By Lemma 1, S_L|_{e^⊥} = 2α_is_i+S_{L'}|_{e^⊥}, and S_{L'}|_{e^⊥} is carried by the normals u ⊥ e for which F(L',u) contains a non-degenerate segment parallel to e. For such u the face F(L',u), a translate of Z(½ρ'|_{u^⊥}), is two-dimensional; otherwise ρ'|_{u^⊥} would be concentrated on ±e, which are not atoms of ρ'. So u is an atom of S_{L'}. There are at most countably many atoms, hence S_{L'}|_{e^⊥} is purely atomic. If |F(L',u)| > 0, then |F(L,u)| > 0, so u is one of the vectors ±w_j. ∎

For j~i let λ_ij = s_i({w_j}), the length of the edge of L|e_i^⊥ with normal w_j. By Lemma 2, β_j = 2α_iλ_ij+β'_ij. Put

(3.3) c_ij = 2α_iλ_ij/β_j ∈ [0,1].

Let D_i = Z(d_i), where d_i is the diffuse part of ½S_L|_{e_i^⊥}; by Lemma 2 it is also the diffuse part of α_is_i. Put G_i = Z(α_is_i). Then

(3.4) F_i = Σ_{j~i}β_j[−w_j,w_j]+D_i, G_i = Σ_{j~i}c_ijβ_j[−w_j,w_j]+D_i.

For a planar convex body M = −M ⊂ e^⊥ with length measure s_M and a unit vector x ∈ e^⊥, ∫|x·u|ds_M(u) is the total variation of the coordinate R_ex along the closed boundary curve, that is 4h_M(R_ex). As h_{L|e^⊥} = h_L on e^⊥,

(3.5) h_{G_i}(x) = 4α_ih_L(R_{e_i}x) (x ∈ e_i^⊥); so G_i is L|e_i^⊥ rotated by 90° and multiplied by 4α_i, and |G_i| = 16α_i²|L|e_i^⊥| = 16α_i²h_{ΠL}(e_i) = 16α_i²h_K(e_i) = A_iα_i.

In particular, as R_{e_i}v_ij = ±w_j,

(3.6) h_{G_i}(v_ij) = 4α_ih_L(w_j).

*The same construction with the roles of K and L exchanged* gives numbers c'_ij ∈ [0,1] and planar sets D'_j, G'_j ⊂ w_j^⊥ with

(3.4') Q_j = Σ_{i~j}α_i[−e_i,e_i]+D'_j, G'_j = Σ_{i~j}c'_ijα_i[−e_i,e_i]+D'_j, |G'_j| = B_jβ_j,
(3.6') h_{G'_j}(v_ij) = 4β_jh_K(e_i).

The edge of L|e_i^⊥ with normal w_j is the projection of the facet of L with normal w_j along e_i. So λ_ij is the length of the projection of Q_j to the line Rv_ij, i.e. λ_ij = 2h_{Q_j}(v_ij). With the dual statement,

(3.7) c_ij = 4α_ih_{Q_j}(v_ij)/β_j, c'_ij = 4β_jh_{F_i}(v_ij)/α_i.

**Lemma 3.** (a) If i~j, then 0 < A_i ≤ c_ij ≤ 1 and 0 < B_j ≤ c'_ij ≤ 1.
(b) A_i ≤ 1, and A_i = 1 only if K is a prism. B_j ≤ 1, and B_j = 1 only if K is a prism.

*Proof.* (a) By (3.4'), G'_j is a Minkowski summand of Q_j and both are centred, so h_{Q_j}(v_ij) ≥ h_{G'_j}(v_ij) = 4β_jh_K(e_i), and (3.7) gives c_ij ≥ 16α_ih_K(e_i) = A_i. The other inequality is dual.
(b) G_i ⊂ F_i by (3.4), so A_iα_i = |G_i| ≤ |F_i| = α_i. Let A_i = 1. Then G_i = F_i. Put h = h_K(e_i) and K_t = {y ∈ e_i^⊥: y+te_i ∈ K} for |t| < h. The facet of K is he_i+x_0+F_i with x_0 ∈ e_i^⊥. Since K is convex and symmetric, K_t ⊃ (t/h)x_0+F_i. For a unit vector x ∈ e_i^⊥ the projection of K to (R_{e_i}x)^⊥ = span(e_i,x) has at the height t a slice of length h_{K_t}(x)+h_{K_t}(−x), and K_{−t} = −K_t. So

(3.8) h_L(R_{e_i}x) = 2∫_{−h}^{h}h_{K_t}(x)dt,

h_{F_i}(x) = h_{G_i}(x) = 8α_i∫_{−h}^hh_{K_t}(x)dt ≥ 8α_i∫_{−h}^h((t/h)x_0·x+h_{F_i}(x))dt = 16α_ih·h_{F_i}(x) = h_{F_i}(x).
Hence equality holds, h_{K_t}(x) = (t/h)x_0·x+h_{F_i}(x) for almost every t and, by continuity, for all |t| < h. So K = {te_i+(t/h)x_0+y: |t| ≤ h, y ∈ F_i} is a prism. If B_j = 1, the same argument shows that L is a prism, and then K is one. ∎

## 4. A weighted double count

For i ∈ I and different j, j' ~ i put
 π_i^{jj'} = 4β_jβ_j'|w_j×w_j'|/α_i > 0, δ_ij = 4β_jh_{D_i}(v_ij)/α_i ≥ 0, η_i = |D_i|/α_i ≥ 0.
In a plane, |Σ_jt_j[−w_j,w_j]+D| = Σ_{{j,j'}}4t_jt_j'|w_j×w_j'|+Σ_j4t_jh_D(v_j)+|D| for t_j ≥ 0, Σt_j < ∞, D = −D convex and v_j ⊥ w_j a unit vector of the plane (bilinearity of the mixed area; countable sums by continuity). Moreover |w_j'·v_ij| = |w_j×w_j'|. So (3.4) and |F_i| = α_i, |G_i| = A_iα_i give

(4.1) 1 = Σ_{{j,j'}}π_i^{jj'}+Σ_jδ_ij+η_i, A_i = Σ_{{j,j'}}c_ijc_ij'π_i^{jj'}+Σ_jc_ijδ_ij+η_i;

the support functions in (3.4) at v_ij, multiplied by 4β_j/α_i, give with (3.7), (3.6), (3.2)

(4.2) c'_ij = Σ_{j'≠j}π_i^{jj'}+δ_ij, B_j = Σ_{j'≠j}c_ij'π_i^{jj'}+δ_ij (j~i).

(All sums over j, j' run over the indices ~i; {j,j'} are unordered pairs.) Summing (4.2) over j, the second equation with the factor c_ij, and using (4.1):

(4.3) Σ_{j~i}c'_ij = 2−2η_i−Σ_jδ_ij, Σ_{j~i}c_ijB_j = 2A_i−2η_i−Σ_jc_ijδ_ij.

The dual relations, with δ'_ij = 4α_ih_{D'_j}(v_ij)/β_j and η'_j = |D'_j|/β_j, are

(4.3') Σ_{i~j}c_ij = 2−2η'_j−Σ_iδ'_ij, Σ_{i~j}c'_ijA_i = 2B_j−2η'_j−Σ_ic'_ijδ'_ij.

**Proposition 6.** Let K be a solution of (3.1) that is not a prism. Then D_i = {0} for all i ∈ I and D'_j = {0} for all j ∈ J. That is, S_L|_{e_i^⊥} and S_K|_{w_j^⊥} are purely atomic.

*Proof.* ΣA_i ≤ 8∫h_KdS_K = 24V and ΣB_j ≤ 24V are finite. All series below have non-negative terms and are bounded by 2ΣA_i or 2ΣB_j. Evaluate Σ_{i~j}A_ic'_ij once with the first equation of (4.3) and once with the second of (4.3'); evaluate Σ_{i~j}B_jc_ij with the first of (4.3') and the second of (4.3):
 2ΣA_i−2ΣA_iη_i−ΣA_iδ_ij = 2ΣB_j−2Ση'_j−Σc'_ijδ'_ij,
 2ΣB_j−2ΣB_jη'_j−ΣB_jδ'_ij = 2ΣA_i−2Ση_i−Σc_ijδ_ij.
Add the two equations:

(4.4) 2Σ_i(1−A_i)η_i+Σ_{i~j}(c_ij−A_i)δ_ij+2Σ_j(1−B_j)η'_j+Σ_{i~j}(c'_ij−B_j)δ'_ij = 0.

By Lemma 3 all terms are ≥ 0, so they vanish. K is not a prism, so A_i < 1 and B_j < 1, and η_i = 0, η'_j = 0. Thus D_i = Z(d_i) is a planar symmetric convex set of area 0; it lies in a line, so d_i is concentrated on one pair ±u, and d_i = 0 because d_i has no atoms. The same for D'_j. ∎

**Proposition 7.** Let K be a solution of (3.1) that is not a prism, and suppose that S_K or S_L has an atom. Then S_K and S_L are purely atomic.

*Proof.* (3.1) is symmetric and L is not a prism, so let I ≠ ∅ and e = e_i for some i ∈ I. By Proposition 6 and Lemma 2, s_i is purely atomic, and its atoms are atoms of S_L; so s_i = Σ_{j~i}λ_ij(δ_{w_j}+δ_{−w_j}). By (3.5), for y = R_ex ∈ e^⊥,
 h_L(y) = ¼∫|x·u|ds_i(u) = ½Σ_jλ_ij|x·w_j| = ½Σ_jλ_ij|y·v_ij|.
On the other hand h_L(y) = ½∫|y·v|dS_K(v) = ½∫|y·v|dτ(v) for y ∈ e^⊥, where τ is the image of the measure |v|e^⊥|dS_K(v) on S²∖{±e} under v ↦ (v|e^⊥)/|v|e^⊥|. An even measure on a circle is determined by its cosine transform. So τ = ½Σ_jλ_ij(δ_{v_ij}+δ_{−v_ij}), and S_K-almost every v ≠ ±e lies in span(e,v_ij) = w_j^⊥ for some j~i. Hence S_K is carried by {±e} and countably many great circles w_j^⊥, and on each of them it is purely atomic by Proposition 6. So S_K is purely atomic.
As S_K is not concentrated on a great circle, it has two atoms e_i ≠ ±e_k, and for w = e_i×e_k/|e_i×e_k| the facet F(L,w) ⊃ (translate of) α_i[−e_i,e_i]+α_k[−e_k,e_k] has positive area. So J ≠ ∅, and the same argument shows that S_L is purely atomic. ∎

## 5. Purely atomic solutions: the configuration and the random triangle

In Sections 5–7 let K be a solution of (3.1) that is not a prism, with S_K and S_L purely atomic. We derive a contradiction. Now
 K = Σ_jβ_j[−w_j,w_j], L = Σ_iα_i[−e_i,e_i],
all D_i, D'_j, δ_ij, δ'_ij, η_i, η'_j vanish, and (4.3), (4.3') read

(5.1) Σ_{j~i}c'_ij = 2, Σ_{i~j}c_ij = 2.

Call the elements of J *points* and those of I *lines*; the point j lies on the line i (j ∈ i) if i~j.
(C1) Two different points lie on exactly one line (for j ≠ j' the vector e = w_j×w_j'/|w_j×w_j'| is an atom of S_K, because F(K,e) contains a translate of β_j[−w_j,w_j]+β_j'[−w_j',w_j']).
(C2) Two different lines meet in exactly one point (dual).
(C3) Every line contains at least two points and every point lies on at least two lines (F_i and Q_j have positive area). The points do not all lie on one line, since K has interior points.

**Lemma 8.** Let J, I satisfy (C1)–(C3), realised by vectors w_j, e_i in R³ as above. Then either all points except one lie on one line, or every line contains infinitely many points and every point lies on infinitely many lines.

*Proof.* If all points except p lie on a line b, then the lines are b and the lines joining p to the points of b. So the first alternative ("near-pencil") is self-dual, and it is enough to show: if some line contains only finitely many points, then we have a near-pencil.
*(i) J finite.* By the Sylvester–Gallai theorem some line i_0 contains exactly two points j, j'. Every other line meets i_0 in j or in j'. Suppose that there are two lines a_1 ≠ a_2 through j and two lines b_1 ≠ b_2 through j', all different from i_0. The points x = a_1∩b_1 and y = a_2∩b_2 are not on i_0 and x ≠ y. The line xy passes through j or j'. In the first case it is a_1 and also a_2, in the second b_1 and also b_2; a contradiction. So, by (C3), we may assume that exactly one line a ≠ i_0 passes through j. Every point outside i_0 is joined to j by a line ≠ i_0, so it lies on a. All points except j' lie on a.
*(ii) J infinite and a line i with the points j_1,…,j_n only.* Here n ≥ 2 by (C3).
Through a point z ∉ i there are at most n lines, because each meets i in one of its points. Each point z ∉ i lies on a line through j_1 and on a line through j_2 and is determined by them; so infinitely many lines pass through one of these points, say through j_1. Each line a' ≠ i through j_1 contains a point x(a') ∉ i. Fix one such line a and x = x(a). For every other such line a' the line joining x and x(a') contains one of j_2,…,j_n (not j_1, as x(a') ∉ a). So one of the lines xj_2,…,xj_n, call it b, contains infinitely many points outside i. If there were a point z outside i and b, infinitely many different lines would join z to points of b; but at most n lines pass through z. So all points lie on i∪b. Let j_k = i∩b. Suppose that i contains two further points j_p, j_q. Take points x ≠ x' on b outside i. The lines j_px and j_qx' are different; let z be their intersection. If z ∈ i, then z = j_p and z = j_q; if z ∈ b, then z = x and z = x'. Both are impossible. So i contains only one point besides j_k, and all points except this one lie on b. ∎

In a near-pencil K = Σ_{j∈b}β_j[−w_j,w_j]+β_p[−w_p,w_p] is the sum of a planar body and a segment, i.e. a prism. This is excluded. So

(5.2) every line contains infinitely many points and every point lies on infinitely many lines.

**The random triangles.** |K| = 8Σ_{{x,y,z}}β_xβ_yβ_z|det(w_x,w_y,w_z)| (volume of a zonotope, and continuity). So
 p(x,y,z) = (4/(3V))β_xβ_yβ_z|det(w_x,w_y,w_z)|, p'(a,b,c) = (4/(3V))α_aα_bα_c|det(e_a,e_b,e_c)|
are probability measures on J³ and on I³. Let (X,Y,Z) have the law p; almost surely the three points are not on a line. Let N = 24V, and define P(i) = A_i/N for i ∈ I and P(j) = B_j/N for j ∈ J.

**Lemma 9.** Under p:
(a) P(X=x) = B_x/N and P(YZ=i) = A_i/N, where YZ is the line through Y and Z. In particular Σ_iA_i = Σ_jB_j = N.
(b) Given YZ = i, the point X is independent of (Y,Z), and P(Y=y | YZ=i) = ½c'_iy.
(c) P(YZ=i | X=x) = α_i|w_x·e_i|/h_L(w_x).
(d) P(X=x,Y=y) ≤ C₁B_xB_y|w_x×w_y| with a constant C₁.
(e) P(XY=i | X=x) = A_ic'_ix/(2B_x) = Σ_{i'∌x}P(YZ=i' | X=x)·½c'_{i',i∩i'} for i ∋ x.
Under p' the dual statements hold, with points and lines, A and B, c' and c exchanged. In particular a side of the triangle with law p' has the law P(i), and a vertex has the law P(j).

*Proof.* If y ≠ z lie on i, then |det(w_x,w_y,w_z)| = |w_y×w_z||w_x·e_i|. So p(x,y,z) = (4/(3V))·β_x|w_x·e_i|·β_yβ_z|w_y×w_z|, a product. Here Σ_xβ_x|w_x·e_i| = h_K(e_i), and the sum of β_yβ_z|w_y×w_z| over ordered pairs on i is α_i/2 by (4.1). So P(YZ=i) = (4/(3V))h_K(e_i)α_i/2 = A_i/(24V), and (b) follows from (4.2): P(Y=y | YZ=i) = Σ_zβ_yβ_z|w_y×w_z|/(α_i/2) = ½Σ_zπ_i^{yz} = ½c'_iy. Moreover P(X=x,YZ=i) = (2/(3V))α_iβ_x|w_x·e_i|; the sum over i is (2/(3V))β_xh_L(w_x) = B_x/(24V). This gives (a) and (c). For (d) use |det(w_x,w_y,w_z)| ≤ |w_x×w_y| and β_x = B_x/(16h_L(w_x)). (e) The first equality: P(XY=i,X=x) = P(XY=i)·½c'_ix by exchangeability and (b). The second: given X = x and YZ = i' ∌ x, the event XY = i is the event Y = i∩i' (a point by (C2)), and by (b) its probability is ½c'_{i',i∩i'}. ∎

## 6. The entropies are finite

**Lemma 10.** ΣP(i)log(1/P(i)) < ∞ and ΣP(j)log(1/P(j)) < ∞.

*Proof.* C, C_m, … denote constants that depend on K and on m, but not on the truncation level M below.

*Step 0: a uniform gap.* There is c₀ > 0 with
(6.1) P(XY=i or XZ=i | X=x) ≤ 1−c₀ for all points x and all lines i ∋ x, and dually for p'.
The probability on the left is twice that in Lemma 9(e), i.e. q = Σ_{i'∌x}P(YZ=i' | X=x)c'_{i',i∩i'}. Choose three lines g_1, g_2, g_3 without a common point, so that e_{g_1}, e_{g_2}, e_{g_3} are linearly independent and max_k|w·e_{g_k}| ≥ δ₀ > 0 for all unit vectors w. For each line g, θ_g := max_{y∈g}c'_gy < 1: the maximum is attained since Σ_yc'_gy = 2, and c'_gy < 1 because by (4.1), (4.2) 1−c'_gy is the sum of the numbers π_g^{y'y''} > 0 over the pairs of points of g different from y, and there are such pairs by (5.2). Given x choose k with |w_x·e_{g_k}| ≥ δ₀. Then g_k ∌ x and P(YZ=g_k | X=x) ≥ α_{g_k}δ₀/max h_L, so 1−q ≥ min_kα_{g_k}δ₀(1−θ_{g_k})/max h_L > 0.

*Step 1: notation.* u_i = log(1/A_i) ≥ 0, v_x = log(1/B_x) ≥ 0, T(s) = min(s,M) for a level M ≥ 1. T is subadditive on [0,∞) and has the Lipschitz constant 1. Put Λ = Σ_iP(i)T(u_i), Ξ = Σ_xP(x)T(v_x); both are ≤ M. If two different lines a, b pass through x, then β_x ≥ 4α_aα_b|e_a×e_b| by the dual of (4.1), so

(6.2) v_x ≤ u_a+u_b+log(1/|e_a×e_b|)+C.

*Step 2: points on no big line.* For m > 0 let 𝒢_m = {g ∈ I: u_g ≤ m}, a finite set, and let J_m be the set of points that lie on some g ∈ 𝒢_m. Then

(6.3) Σ_{x∉J_m}P(x)T(v_x) ≤ ε_m(Λ+1), ε_m → 0 as m → ∞.

Under p' the vertex x = b∩c of the random triangle (a,b,c) has the law P(x), and if x ∉ J_m, then u_b > m and u_c > m. By (6.2) and the dual of Lemma 9(d) the left side is at most
 Σ_{b,c: u_b,u_c>m}C₁A_bA_c|e_b×e_c|(T(u_b)+T(u_c)+log(1/|e_b×e_c|)+C).
Since |e_b×e_c| ≤ 1 and t log(1/t) ≤ 1, this is ≤ C·P{i: u_i > m}·(Λ+1), and P{i: u_i > m} → 0.

*Step 3: a tiny point on a big line.* Fix m. For x ∈ J_m choose g(x) ∈ 𝒢_m with x ∈ g(x). Choose m' such that C₁N²·P{y: v_y > m'} ≤ c₀/16, and δ ∈ (0,1) such that C₁N·Σ{B_y: y ∉ g, |w_y·e_g| < δ} ≤ c₀/16 for each of the finitely many g ∈ 𝒢_m. By Lemma 9(a),(d), P(Y=y | X=x) ≤ C₁N·B_y. So for x ∈ J_m, g = g(x), under p conditioned on X = x:
 the expected number n of lines among XY, XZ that are ≠ g is ≥ 1+c₀ by (6.1);
 P(v_Y > m' or v_Z > m') ≤ c₀/8; P(Y ∉ g, |w_Y·e_g| < δ) ≤ c₀/16, and the same for Z.
If i = XY ≠ g and |w_Y·e_g| ≥ δ, then |e_i×e_g| = |(w_x×w_Y)×e_g|/|w_x×w_Y| = |w_Y·e_g|/|w_x×w_Y| ≥ δ (as w_x·e_g = 0), so by (6.2) u_i ≥ v_x−m−log(1/δ)−C and T(u_i) ≥ T(v_x)−C_m. Therefore, as n ≤ 2,
 E_p[(T(u_XY)+T(u_XZ))·1{v_Y ≤ m', v_Z ≤ m'} | X=x] ≥ (1+c₀−2·c₀/8−2·c₀/16)T(v_x)−2C_m ≥ (1+c₀/2)T(v_x)−2C_m.
By Lemma 9(a) and exchangeability 3Λ = E_p[T(u_XY)+T(u_YZ)+T(u_ZX)]. The three events {v_X > m', v_Y ≤ m', v_Z ≤ m'}, and the two obtained by permutation, are disjoint. So
 Λ ≥ E_p[(T(u_XY)+T(u_XZ))·1{v_X > m', v_Y ≤ m', v_Z ≤ m'}] ≥ (1+c₀/2)Σ_{x∈J_m, v_x>m'}P(x)T(v_x)−2C_m
 ≥ (1+c₀/2)(Ξ−m'−ε_m(Λ+1))−2C_m.
Choose m with (1+c₀/2)ε_m ≤ c₀/8. Then (1+c₀/8)Λ ≥ (1+c₀/2)Ξ−C.

*Step 4.* The dual argument gives (1+c₀/8)Ξ ≥ (1+c₀/2)Λ−C. Adding, (3c₀/8)(Λ+Ξ) ≤ 2C with C independent of M. Let M → ∞. ∎

## 7. The entropy inequality; proof of Theorems 1 and 3

**Lemma 11.** Let 𝒥 be a finite or countable set of points and ℐ the set of all lines that contain at least two of them (in a plane in which two points lie on one line and two lines have at most one common point). Let (X,Y,Z) be a random triple of non-collinear points of 𝒥 with an exchangeable law such that, given the line YZ, the points X and Y are independent. If H(X) < ∞, then H(XY) ≥ H(X). Equality holds if and only if, given X, the lines XY and YZ are independent.

*Proof.* All entropies below are finite, since they are at most H(X,Y,Z) ≤ 3H(X). Let a = XY, a' = YZ. By exchangeability the *flags* (a,X) and (a',Y) have the same law. Given X and a' (X ∉ a'), Y ↦ a = XY is injective on the points of a'. Hence

(7.1) H(a|X) ≥ H(a|X,a') = H(Y|X,a') = H(Y|a') = H(X|a).

The third step is the conditional independence. So H(a) = H(a,X)−H(X|a) ≥ H(a,X)−H(a|X) = H(X). Equality holds iff H(a|X) = H(a|X,a'), i.e. iff a and a' are independent given X. ∎

**Lemma 12.** In the situation of Lemma 11 let P(X=x,Y=y,Z=z) > 0 for all non-collinear triples, and let the points be given by pairwise non-parallel vectors in R³ (lines = planes through 0). If equality holds, then all points except one lie on one line.

*Proof.* Let i ∋ x and i' ∌ x be lines in ℐ. Then P(X=x, YZ=i') > 0 and P(XY=i | X=x) > 0. Equality means
 P(Y ∈ i | YZ=i') = P(XY=i | X=x, YZ=i') = P(XY=i | X=x) =: κ(i,x) > 0.
So i∩i' is a point of 𝒥, and q(i',y) := P(Y=y | YZ=i') = κ(i,x) if y = i∩i' ≠ x. Any two lines i ≠ i' of ℐ meet in a point of 𝒥 (take x ∈ i outside i'). So (C1)–(C3) hold. Suppose that we do not have a near-pencil. By Lemma 8 every line contains infinitely many points and every point is on infinitely many lines. Let x, z, y be different points of i, and i' ∋ y, i' ≠ i. Then κ(i,x) = q(i',y) = κ(i,z). So κ(i,·) =: κ_i is constant on i, and q(i',y) = κ_i for all different lines i, i' through y. Comparing three lines through y, κ_i is the same for all i ∋ y; as any two lines meet, κ_i = κ for all lines, and q(i',y) = κ > 0 for all y ∈ i'. But Σ_{y∈i'}q(i',y) = 1 and i' contains infinitely many points, a contradiction. ∎

**Proof of Theorem 3.** For the law ∝ b_xb_yb_z|det(w_x,w_y,w_z)| and y, z on a line i with unit normal e, |det| = |w_y×w_z||w_x·e|. So, given YZ = i, X is independent of (Y,Z). Lemmas 11 and 12 give the inequality and one direction of the equality statement. Conversely, let all points except p lie on a line b. Each triangle has the vertex p, the side b, and with the vertices x, y ∈ b the sides px, py. So P(side=b) = 1/3 = P(X=p) and P(side=px) = P(X=x), and the entropies are equal. ∎

**Proof of Theorem 1.** *Step 1: if S_K or S_L has an atom, K is a prism.* Otherwise S_K and S_L are purely atomic by Proposition 7, and we are in the situation of Sections 5–7. By Lemma 10 all entropies are finite. Theorem 3 for p gives H({P(i)}) ≥ H({P(j)}), because by Lemma 9 a side has the law P(i) and a vertex the law P(j). Theorem 3 for p' (points and lines exchanged) gives H({P(j)}) ≥ H({P(i)}). So equality holds in both, and by Theorem 3 all points except one lie on one line. By the remark before (5.2), K is a prism, a contradiction.
*Step 2: if K is not strictly convex, K is a prism.* Some face F(K,u) contains a segment, and it is a translate of Z(½S_L|_{u^⊥}). If it is two-dimensional, u is an atom of S_K. Otherwise S_L|_{u^⊥} ≠ 0 is concentrated on one pair ±w, an atom of S_L. Apply Step 1.
*Step 3: K not a prism.* By Step 1 there are no atoms. Then every face F(K,u) is at most one-dimensional, and by Step 2 it is a point; so S_L|_{u^⊥} = 0 for every u. By the symmetry of (3.1) (L is not a prism), L is strictly convex and S_K|_{u^⊥} = 0 for every u.
*Supports.* We use the known formula S_K = Φ_#(|v×w|S_L⊗S_L), Φ(v,w) = (v×w)/|v×w|, for K = Z(½S_L) (for zonotopes it is the formula for the areas of the facets; the general case follows by weak continuity). It shows: if x, y ∈ supp S_L are not parallel, then x×y/|x×y| ∈ supp S_K; and dually. Let Σ = supp S_L. As S_L vanishes on great circles, there are four vectors in Σ, no three of them on a great circle. Σ is closed and contains, with these four points of the projective plane, all points obtained from them by joining and intersecting: the intersection of the lines xy and zt is represented by (x×y)×(z×t). These points are the points with rational coordinates in the projective frame given by the four points, and they are dense. So Σ = S². The same for S_K.
*Smoothness.* Suppose that x ∈ ∂K has two outer unit normals u ≠ u'. Then u' ≠ −u, since x·u = h_K(u) > 0. As h_K(u+u') = x·(u+u') = h_K(u)+h_K(u'), we get ∫(|u·v|+|u'·v|−|(u+u')·v|)dS_L(v) = 0, so S_L vanishes on the non-empty open set {v: (u·v)(u'·v) < 0}. This contradicts Σ = S². The same for L.
*Exclusiveness.* A prism is not strictly convex. ∎

**Proof of Corollary 2.** ΠK = TK implies Π²K = |det T|K (sheet item (i); see also Section 8). ∎

## 8. The equation ΠK = TK

**Proof of Proposition 4.** *ΠK = TK implies Π²K = |det T|K* (sheet item (i); proof for completeness). TK = −TK, so K = −K. Put L = ΠK. By Fubini (V denotes the mixed volume) and Minkowski's inequality
 |L| = V(L,…,L,ΠK) = V(K,…,K,ΠL) ≥ |K|^{(d−1)/d}|Π²K|^{1/d}.
Here |L| = |det T||K|, and Π²K = Π(TK) = |det T|T^{−t}ΠK = |det T|T^{−t}TK, so |Π²K| = |det T|^d|K|. Hence equality holds, Π²K is homothetic to K, and by symmetry Π²K = |det T|K.
*Consequence:* T^{−t}TK = K. So W := T^{−t}T belongs to Aut(K) = {g ∈ GL(d): gK = K}, a compact group.
*First reduction.* For S ∈ GL(d) and K₁ = SK we have ΠK₁ = |det S|S^{−t}TS^{−1}K₁. So T is replaced by T₁ = |det S|S^{−t}TS^{−1}, and T₁^{−t}T₁ = SWS^{−1}. Choose S such that S·Aut(K)·S^{−1} ⊂ O(d). So we may assume that W is orthogonal.
*T is normal.* T = T^tW. Transposing, T^t = W^{−1}T, so T = W^{−1}TW, i.e. T commutes with W, and T^t = W^{−1}T commutes with T. Let T = |T|V be the polar decomposition, |T| = (TT^t)^{1/2} > 0, V orthogonal; for a normal T the factors commute. Then W = T^{−t}T = |T|^{−1}V·|T|V = V². So V²K = K.
*Second reduction.* Take S = |T|^{1/2}: K' = |T|^{1/2}K satisfies ΠK' = |det S||T|^{−1/2}|T|V|T|^{−1/2}K' = |det T|^{1/2}VK', and V²K' = |T|^{1/2}V²K = K'. ∎

**Proof of Corollary 5.** Take K' from Proposition 4. As K' = −K', we may replace V by −V and assume that V is a rotation R_β about an axis. K' is invariant under R_{2β}. If β/π is irrational, K' is invariant under all rotations about the axis (the stabiliser is closed), and by sheet item (ix) K' is an ellipsoid or a circular cylinder, which is excluded. Otherwise 2β ≡ 2πm/n (mod 2π) with coprime integers m, n, n ≥ 1; then R_{2π/n}K' = K' and β ≡ πm'/n (mod 2π) with an integer m'. If m' is even, VK' = K' and ΠK' = λK'. If m' is odd, VK' = R_{π/n}K'. By Corollary 2, K' is strictly convex and smooth. ∎

*Remark.* The converse of Proposition 4 is trivial: if ΠK' = λVK' and K' = SK, then ΠK = TK with T = |det S|^{−1}S^tλVS. For the prisms C×[−t,t] one has V = R_{90} about the axis of the prism (n = 2, m' odd).

## 9. The strictly convex case: what is known, and a correction to lead 5

(9.1) By (3.8) and h_{ΠL}(e) = |L|e^⊥|, the equation Π²K = cK in R³ is equivalent to
 4|∫_{−h}^hK_t dt| = c·h_K(e) for every unit vector e, h = h_K(e),
where K_t is the section of K by e^⊥+te (as a subset of e^⊥) and the integral is a Minkowski integral. Equivalently: the cylinder with the mean section and the height 2h_K(e) has the volume c/8 for every e.
(9.2) By the Brunn–Minkowski inequality c·h_K(e) ≥ 4(∫|K_t|^{1/2}dt)², i.e. c/|K| ≥ 4R_K(e) in the notation of lead 5 (Saroglou), with equality if and only if the sections orthogonal to e are homothetic. **Lead 5 asserts the equality c/|K| = 4R_K(e) for a suitable reason of extremality; this is false in general:** for the cube, which is a solution, the inequality is strict in the direction (1,1,1), because the sections are triangles, hexagons and triangles. So the classification of bodies with homothetic sections does not apply to all solutions.
(9.3) *Why the method stops here (heuristic remark, not used).* If S_K and S_L have densities, the argument of Section 7 can be written with differential entropies, but the map Y ↦ XY has a Jacobian. One is led to the inequality E_p log sin(side)+E_{p'}log sin(angle) ≥ E log|X·a'| (a' the side opposite to the vertex X), and not to a contradiction; the ball is not a case of equality. So the strictly convex case needs another idea.

**Open.** (1) Is every strictly convex solution of Π²K = cK in R³ an ellipsoid? (2) By Theorem 1 this is the only remaining question in R³. For ΠK = TK it is enough to study ΠK = λK and ΠK = λR_{π/n}K, R_{2π/n}K = K, with K strictly convex and smooth.

## 10. Match with the sheet, literature

*Sheet.* N108 asks for all K with ΠK = TK, and for Π²K = cK. In R³ the sheet lists as open: "strictly convex fixed points that are not of revolution; fixed points with infinitely many segment summands; and the full classification". Theorem 1 settles the second item and extends it from ΠK = TK to Π²K = cK. After Theorem 1 the list "ellipsoids and prisms" is complete if and only if every strictly convex solution is an ellipsoid. The result is PARTIAL for N108.
*What is used from the literature:* Cauchy's formula, faces and surface area measures of zonoids (Schneider's book; Weil 1976), Minkowski's inequality, injectivity of the cosine transform on the circle, the Sylvester–Gallai theorem, elementary properties of the Shannon entropy.
*Known before.* Weil (1971) for polytopes; Saroglou (2015): 6|K| ≤ c ≤ 8|K| and c = 8|K| exactly for prisms; Saroglou–Zvavitch (2017), Ivaki (2018): near the ball; the project's items (iii)–(ix). Milman–Shabelman–Yehudayoff (Invent. Math. 2025, §9.2) and problem 1.44 of the AIM list ask for the classification.
*Searches* (22 December 2026; arXiv listing and full-text web search: "projection body" with fixed points, homothetic, second projection body, Petty; "de Bruijn–Erdős" with entropy): see the file `LITERATURE.md` in this folder.

## 11. Hints for the auditor

1. Lemma 2 (S_{L'} on e^⊥ is purely atomic) and the two representations (3.4) with the *same* diffuse part D_i. This is where the coefficients c_ij enter; c_ij ≤ 1 and c_ij ≥ A_i.
2. (4.2), second equation: it uses (3.6), i.e. h_{G_i}(v_ij) = 4α_ih_L(w_j). The pairing in Proposition 6: A_ic'_ij is summed with (4.3) and (4.3'), B_jc_ij with (4.3') and (4.3).
3. Proposition 7: s_i purely atomic ⇒ S_K is carried by the circles w_j^⊥ and ±e_i.
4. Lemma 9: the *same* laws P(i), P(j) for p and p'; this needs (3.1) in both directions.
5. Lemma 10 is needed only because the number of atoms may be infinite. For finitely many atoms Sections 5 and 7 (or Lemma 8(i) alone) suffice.
6. (7.1): exchangeability, the injection Y ↦ XY, conditional independence of X and Y given YZ.
7. The exact check `code_A/check_identities.py` verifies (4.1)–(4.3'), Lemma 3 and Lemma 9(a) on 59 prisms over random polygons, and Theorem 3 on random configurations.

## 12. Text for the sheet (LaTeX)

```latex
\item[(x)] \emph{Solutions that are not strictly convex: complete answer in $\R^3$.} Let $K\subset\R^3$ be a convex body with $\Pi^2K=cK$ (in
particular, any $K$ with $\Pi K=TK$). Then either $K$ is a linear image of a prism $C\times[-1,1]$, or $K$ and $\Pi K$ are both strictly convex and
smooth and the measures $S_K$, $S_{\Pi K}$ vanish on all great circles and have full support. No assumption on the number of segment summands is made;
this contains (iii) and (vi)--(viii). Idea: let $e_i$ be the atoms of $S_K$ (the facets of $K$, ``lines'') and $w_j$ those of $S_{\Pi K}$ (the segment
summands of $K$, ``points''), incident if $e_i\perp w_j$. A double count of the incidences with the weights $A_i=16\,S_K(\{e_i\})h_K(e_i)/c$ and
$B_j=16\,S_{\Pi K}(\{w_j\})h_{\Pi K}(w_j)/c^2$ shows that, unless $K$ is a prism, the facets have no diffuse part, and then that $S_K$ and $S_{\Pi K}$ are
purely atomic. In the purely atomic case choose a random triangle whose vertices $w_x,w_y,w_z$ have probability proportional to
$\beta_x\beta_y\beta_z|\det(w_x,w_y,w_z)|$. For such triangles the entropy of a side is at least the entropy of a vertex, with equality only if all points but
one lie on one line (an entropy form of the de Bruijn--Erd\H{o}s theorem). For $K$ and $\Pi K$ the roles of sides and vertices are exchanged while their
distributions agree, so equality holds and $K$ is a prism.
\item[(xi)] \emph{Normal form for $\Pi K=TK$.} In every dimension a linear image $K'$ of $K$ satisfies $\Pi K'=\lambda VK'$, $V^2K'=K'$ with $V$ orthogonal.
In $\R^3$, if $K$ is neither an ellipsoid nor a prism, then $K'$ is strictly convex and smooth and $\Pi K'=\lambda K'$, or $\Pi K'=\lambda R_{\pi/n}K'$ and
$R_{2\pi/n}K'=K'$ for some $n\ge1$, with rotations $R_\varphi$ about a fixed axis.
```
Still open after this: strictly convex solutions in R³ that are not bodies of revolution.

## Errata after the audit
Added at the record, 22 December 2026, 02:51 PT. The text above is the audited version (md5 b3102e54ab2de36213786b4329c0e18b). No mathematical correction was required.
1. *Status line.* Both checks are positive (`audit_hostile_A.md`, `blind_reconstruction_A.md`): verified.
2. *Lemma 2.* If L' has empty interior, it lies in a plane that does not contain the direction e. Then S_{L'} vanishes on e^⊥ and the formula holds with β'_ij = 0.
3. *Lemma 9.* The laws P(i) and P(j) are the normalised cone-volume measures of K and of L = ΠK.
4. *Lemma 11.* (7.1) is an identity: H(XY) − H(X) = I(XY; YZ | X), the conditional mutual information. If H(X) = ∞, then H(XY) = ∞, because X is the common point of XY and XZ; so the inequality needs no hypothesis, but the statement on equality does.
5. *Section 12.* The sheet prints another text. It must be said there that the entropies are finite and that this needs a proof if there are infinitely many atoms.
