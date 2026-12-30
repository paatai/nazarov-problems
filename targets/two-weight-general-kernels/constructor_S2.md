Curated by Paata Ivanisvili

# N017, p = 2, Part II: common point masses

Constructor S. Complete and re-read by the author before MAIN_READY_2.txt was written. Part I = `constructor_S.md` in this folder (frozen); its notation is used, and (I.3.2) means (3.2) there. Here r = 1.

> **Theorem 3.** Let σ, w be any locally finite positive measures on ℝⁿ, common point masses allowed, k ∈ 𝒦(C₀) bounded with bounded range, k(x,x) = 0. Then ‖T‖_{L²(σ)→L²(w)} ≤ C(𝒜_h+𝓑+𝓑*), C = C(n,C₀), where 𝒜_h is defined with the integrals over ℝⁿ∖Q.
> **Corollary 4.** (H) of the sheet N017 is true for all pairs σ, w. So Theorem (cond) (a), (b), (c) holds unconditionally for all pairs.

(H) is Theorem 3.1 of the unrefereed preprint arXiv:2612.32079 of Li, Shen, Volberg and Wick; it is not used. *Plan:* at a common point mass t the two atoms do not see each other. We remove from T the part of the kernel with x = t, 0 < |y−t| < ℓ_t; it is bounded by A₂ alone (Lemma 9). For the rest the atom of w at t acts like a mass at the distance ℓ_t from ℝⁿ, and with this picture the full A₂ condition holds and Part I applies.

## 10. The common point masses

Let 0 < 𝒜_h < ∞ (if 𝒜_h = 0, then by (10.1) T = 0). D = {t : σ_tw_t > 0}, σ_t = σ({t}), w_t = w({t}). C depends only on n, C₀. Section 7 of Part I, without the last step, gives for every cube G
  (w×σ){(x,y) ∈ G×G : x ≠ y} ≤ C𝒜_h²ℓ(G)^{2n}.  (10.1)
With cubes centred at t whose sides tend to 0 we get
  w_t∫_{y≠t}|y−t|^{−2n}dσ(y) ≤ C₁𝒜_h², σ_t∫_{x≠t}|x−t|^{−2n}dw(x) ≤ C₁𝒜_h².  (10.2)
Let K = K(n) ≥ 1 be a large constant and ℓ_t = (σ_tw_t/(K𝒜_h²))^{1/(2n)} for t ∈ D, so σ_tw_t = K𝒜_h²ℓ_t^{2n}. Put h(x) = ℓ_x for x ∈ D and h(x) = 0 otherwise.

(10.3) *Separation: |t−t′| ≥ M(ℓ_tℓ_{t′})^{1/2} for t ≠ t′ in D, with M = c(n)K^{1/(2n)}.* By (10.2) w_tσ_{t′} and w_{t′}σ_t are at most C₁𝒜_h²|t−t′|^{2n}; multiply. We take K so large that M ≥ 8√n. So *a cube J contains at most one t ∈ D with ℓ_t ≥ ℓ(J)/2.*

(10.4) *For every cube G, σ(G)w{x ∈ G : h(x) < ℓ(G)} ≤ C𝒜_h²ℓ(G)^{2n}.* By (10.1) it is enough to bound X = Σσ_tw_t over D_G = {t ∈ D∩G : ℓ_t < ℓ(G)}. Every term is ≤ K𝒜_h²ℓ(G)^{2n} =: X₀. If X > 3X₀, divide D_G into two sets D₁, D₂ with Σ_{D_i}σ_tw_t ≥ X/3. Then (Σ_{D_i}σ_t)(Σ_{D_i}w_t) ≥ Σ_{D_i}σ_tw_t ≥ X/3, so one of the products (Σ_{D₁}σ_t)(Σ_{D₂}w_t), (Σ_{D₂}σ_t)(Σ_{D₁}w_t) is ≥ X/3, and both are bounded by (10.1). So X ≤ C𝒜_h²ℓ(G)^{2n}.

**Lemma 9 (near field).** *The operator f ↦ ∫_{0<|y−x|<h(x)}|x−y|^{−n}f(y)dσ(y) has norm ≤ C𝒜_h from L²(σ) to L²(w).*

*Proof.* Let E_t = {y : 0 < |y−t| < ℓ_t}. By duality we must show ∫(Σ_{t∈D(y)}g(t)w_t|y−t|^{−n})²dσ(y) ≤ C𝒜_h²Σg(t)²w_t for g ≥ 0 on D, where D(y) = {t ∈ D : y ∈ E_t}. For t ≠ t′ in D(y) we have |t−t′| < 2max(ℓ_t,ℓ_{t′}), so by (10.3) min(ℓ_t,ℓ_{t′}) ≤ (4/M²)max(ℓ_t,ℓ_{t′}). For t ∈ D(y) let N_t(y) ∈ {0,1,…,∞} be the number of s ∈ D(y) with ℓ_s < ℓ_t. We claim that
  w_tF_m(t) ≤ C₁(C₂/K)^m𝒜_h², F_m(t) = ∫_{{y∈E_t : N_t(y)≥m}}|y−t|^{−2n}dσ(y), C₂ = 4ⁿC₁.  (10.5)
For m = 0 this is (10.2). Let m ≥ 1, y ∈ E_t, N_t(y) ≥ m. Among the s ∈ D(y) with ℓ_s < ℓ_t there is one with the largest ℓ_s, since these numbers decrease at least geometrically. Then y ∈ E_s and N_s(y) ≥ m−1. By (10.3) and ℓ_t ≥ (M²/4)ℓ_s, |s−t| ≥ (M²/2)ℓ_s ≥ 2|y−s|, so |y−t| ≥ |s−t|/2. Hence
  F_m(t) ≤ 4ⁿΣ_{s∈D,s≠t}|s−t|^{−2n}σ{y ∈ E_s : N_s(y) ≥ m−1} ≤ 4ⁿΣ_s|s−t|^{−2n}ℓ_s^{2n}F_{m−1}(s) ≤ 4ⁿC₁(C₂/K)^{m−1}K^{−1}Σ_s|s−t|^{−2n}σ_s,
because ℓ_s^{2n}𝒜_h²/w_s = σ_s/K. With (10.2) this proves (10.5). Let K ≥ 4C₂. Then N_t(y) < ∞ for σ-a.e. y ∈ E_t, and ∫_{E_t}|y−t|^{−2n}2^{N_t(y)}dσ ≤ Σ_m2^mF_m(t) ≤ 2C₁𝒜_h²/w_t. The numbers N_t(y), t ∈ D(y), are different, so Σ_{t∈D(y)}2^{−N_t(y)} ≤ 2. By the Cauchy-Schwarz inequality
  ∫(Σ_{t∈D(y)}g(t)w_t|y−t|^{−n})²dσ ≤ 2Σ_tg(t)²w_t²∫_{E_t}|y−t|^{−2n}2^{N_t(y)}dσ ≤ 4C₁𝒜_h²Σ_tg(t)²w_t. ∎

## 11. The operator T̃ and its tests

Let χ₀ ∈ C^∞([0,∞)), χ₀ = 0 on [0,½], χ₀ = 1 on [1,∞). Put k̃(x,y) = k(x,y)χ₀(|x−y|/h(x)) if h(x) > 0 and k̃(x,y) = k(x,y) if h(x) = 0, and let T̃ be the operator with this kernel. By Lemma 9, ‖T−T̃‖ ≤ C𝒜_h. By (10.1) ‖T‖ < ∞ (as in "Finiteness" of Part I, since k(x,x) = 0). So it is enough to bound ‖T̃‖ < ∞. Clearly
  ‖T̃(1_Qp)‖_w ≤ (𝓑+C𝒜_h)‖1_Qp‖_σ for cubes Q, p ∈ 𝒫.  (11.1)

**Lemma 10.** *Let J be a half-open cube such that the boundaries of its dyadic subcubes are null sets for σ and w, t ∈ J, p ∈ 𝒫. Then*
  ‖T̃*(1_{J∖{t}}p)‖_σ ≤ C(𝒜_h+𝓑*)‖1_{J∖{t}}p‖_w, ‖T̃*(1_Jp)‖_σ ≤ C(𝒜_h+𝓑*)‖1_Jp‖_w, ‖T̃*1_{{t}}‖_σ ≤ C𝒜_hw_t^{1/2}.

*Proof.* The second estimate is the test 𝓑* and Lemma 9; the third follows from (10.2), because T̃*1_{{t}} = w_tk̃̄(t,·). For the first let u = 1_{J∖{t}}p; by Lemma 9 we may replace T̃* by T*. Let 𝒮 be the set of the dyadic subcubes S of J with t ∉ S whose parent contains t. They are disjoint with union J∖{t}. Let r(y) = |y−t|, m(x,y) = max(|x−t|,|y−t|), θ = ¼, 𝒮(y) = {S ∈ 𝒮 : S∩B(y,2θr(y)) ≠ ∅}. If x ∈ S and |x−y| < θm(x,y), then |x−y| < 2θr(y), so S ∈ 𝒮(y). If S ∈ 𝒮(y), then S contains a point at distance ≥ r(y)/2 from t, and the parent of S contains t; so ℓ(S) ≥ c r(y). Hence 𝒮(y) has at most C elements. The part of ∫k̄(x,y)u(x)dw(x) with |x−y| < θm(x,y) differs from Σ_{S∈𝒮(y)}T*(1_Sp)(y) by integrals over sets where |x−y| ≥ θm(x,y), and there |k(x,y)| ≤ Cm(x,y)^{−n}. So
  |T*u(y)| ≤ Σ_{S∈𝒮(y)}|T*(1_Sp)(y)|+C∫_{x≠y}m(x,y)^{−n}|u(x)|dw(x).
The square of the norm of the first sum is at most CΣ_S‖T*(1_Sp)‖_σ² ≤ C𝓑*²Σ_S‖1_Sp‖_w² = C𝓑*²‖u‖_w². In the last integral let first y = t: by (10.2) its value is ≤ C𝒜_hσ_t^{−1/2}‖u‖_w. Let y ≠ t and A_i = {x : 2^i ≤ |x−t| < 2^{i+1}}. If x and y lie in the same A_i, the Hilbert-Schmidt norm of the block is ≤ C𝒜_h by (10.1). For x ∈ A_i, y ∈ A_j with i < j, respectively i > j, the integral is at most C|y−t|^{−n}∫_{0<|x−t|<|y−t|}|u|dw, respectively C∫_{|x−t|>|y−t|}|x−t|^{−n}|u|dw. These are bounded operators from L²(w) to L²(σ) with norms ≤ C𝒜_h by Hardy's inequality with two measures (Muckenhoupt 1972), since
  w{0<|x−t|<ϱ}∫_{|y−t|≥ϱ}|y−t|^{−2n}dσ+σ{0<|y−t|<ϱ}∫_{|x−t|≥ϱ}|x−t|^{−2n}dw ≤ C𝒜_h² (ϱ > 0)
by (10.1) and the definition of 𝒜_h. ∎

## 12. Trees, A₂, kernel

**12.1. The tree for w.** Let K₀, L, 𝒟, 𝒟′ be as in Section 2; L is also larger than all ℓ_t, t ∈ D∩K₀ (these are bounded, because σ_tw_t ≤ σ(K₀)w(K₀)). For J ∈ 𝒟′ let J° = {x ∈ J : h(x) < ℓ(J)}, and X₀ = (Q₀′)°. Let 𝒯′_j be the partition of X₀ into the sets J°, J ∈ 𝒟′_j, and the singletons {t}, t ∈ D∩X₀, ℓ_t ≥ 2^{−j}L. Its elements are called nodes of level j and size 2^{−j}L. 𝒯′_{j+1} refines 𝒯′_j: J° is the union of the C°, C ∈ ch_1(J), and of the singletons {t} with t ∈ J, ℓ(J)/2 ≤ ℓ_t < ℓ(J); a singleton has one child, itself. By (10.3) J° = J or J° = J∖{t} for one t, and there is at most one new singleton in J°. So J° has at most 2^{ni}+Σ_{a=1}^i2^{n(a−1)} ≤ 2·2^{ni} descendants of level i below it. By Lemma 10
  ‖T̃*(1_Xp)‖_σ ≤ C(𝒜_h+𝓑*)‖1_Xp‖_w for all nodes X and p ∈ 𝒫.  (12.1)
For σ we keep the tree 𝒟. The projections Π′_X, Π′_j, Δ′_X = Σ_{C child of X}Π′_C−Π′_X are defined with {1_Xp : p ∈ 𝒫}. For singletons Δ′_X = 0. We write Δ′_J for Δ′_{J°}: it lives on J°, is of the form 1_Cp on each child C, and Δ′_J(1_{J°}p) = 0. If g = 0 off K₀, then g = 0 off X₀ w-a.e. and Π′_jg → g.

**12.2. A₂.** For P ∈ 𝒟, respectively P ∈ 𝒟′,
  w{x ∈ P : h(x) < ℓ(P)}Σ_{A∈𝒟,A⊇P}(ℓ(P)/ℓ(A))^{2n}σ(A) ≤ C𝒜_h²ℓ(P)^{2n},  (12.2)
  σ(P)Σ_{A∈𝒟′,A⊇P}(ℓ(P)/ℓ(A))^{2n}w(A°) ≤ C𝒜_h²ℓ(P)^{2n}.  (12.3)
(12.2): σ(A) = σ(P)+σ(A∖P); use (10.4) for σ(P) and 𝒜_h for the rest. (12.3): A° ⊂ (A∖P)∪P°∪{t ∈ D∩P : ℓ(P) ≤ ℓ_t < ℓ(A)}. The first set is handled by 𝒜_h, the second by (10.4). The third contains at most one point t, which does not depend on A, and σ(P)w_t ≤ σ(P∖{t})w_t+σ_tw_t ≤ C𝒜_h²ℓ(P)^{2n}+K𝒜_h²ℓ_t^{2n} ≤ C𝒜_h²ℓ_t^{2n}, while the sum of (ℓ(P)/ℓ(A))^{2n} over ℓ(A) > ℓ_t is ≤ C(ℓ(P)/ℓ_t)^{2n}.

**12.3. Kernel.** Let |x−y|_h = |x−y|+h(x). If h(x) ≤ |x−y|, then k̃(x,y) = k(x,y). On the support of k̃, |x−y| ≥ h(x)/2, so |D_y^ik̃(x,y)| ≤ C|x−y|_h^{−n−i}, 0 ≤ i ≤ n+1.
(a) Let J ∈ 𝒟′, x ∈ J°, |y−c_J| ≥ 2√nℓ(J). Then |x−y| > ℓ(J) > h(x), so k̃(x,y) = k(x,y), and with ρ_J of Part I
  ‖Δ′_JT̃(1_Eu)‖_w ≤ ‖1_{J°}∫_Eρ_J(·,y)dσ(y)u(y)‖_w if E ⊂ {|y−c_J| ≥ 2√nℓ(J)}.  (12.4)
(b) Let I ∈ 𝒟, y ∈ I, |x−c_I|_h ≥ 8√nℓ(I), and ρ̃_I(x,y) = k̃(x,y)−Σ_{|α|≤n}(y−c_I)^αD_y^αk̃(x,c_I)/α!. Then |x−y′|_h ≥ ½|x−c_I|_h for y′ ∈ I, so by Taylor's formula |ρ̃_I(x,y)| ≤ Cℓ(I)^{n+1}|x−c_I|_h^{−2n−1}, and Δ_IT̃*(1_Eu) is estimated by ρ̃_I if E ⊂ {|x−c_I|_h ≥ 8√nℓ(I)}.

## 13. Proof of Theorem 3

Let 𝓑̃ = C(𝒜_h+𝓑+𝓑*), so that (11.1) and (12.1) hold with 𝓑̃. We show ‖T̃‖ ≤ C(𝒜_h+𝓑̃) by the proof of Part I, with T̃, the tree 𝒟 for σ and the tree 𝒯′ for w. κ is so large that also 2^{κ/2} ≥ 8√n. We go through all steps.

**13.1. Section 3 on trees.** Let 𝒯 be 𝒟 or 𝒯′, with σ or w, and m̂_P = Σ_{A⊇P}(ℓ(P)/ℓ(A))^{2n}σ̂(A), the sum over the nodes A above P (one for each level), ℓ the size of the node. *Lemmas 1, 2, 3, formula (3.6) and the remark (3.7) hold for 𝒯.* The proofs use only that the children of P form a partition of P, and that their number ν(P) enters in the same way on both sides: the sum over the children of P gives (1+4^{−n}ν(P))V(P)−Z(P) (minus the term with Λ_P in Lemma 2), and Σ_{C child of P}Z(C) ≥ 4^{−n}ν(P)V(P). So again 𝒮_{j+1} ≤ (𝒱_j−𝒱_{j+1})+(𝒵_{j+1}−𝒵_j). In the proof of Lemma 3 the number of children does not occur.
*Lemma 4* holds in the following two forms, with 𝒜_h in place of 𝒜. For 𝒟: θ_{P,C} are functions on P that vanish where h(x) ≥ ℓ(P). For 𝒯′ (φ ∈ L²(w), norm of L²(σ) on the left): θ_{P,C} are functions on the cube J if P = J°, and θ_{P,C} = 0 if P is a singleton. In (3.8), (3.2) is replaced by (12.2), respectively (12.3). In (b) one needs Σ_{C∈ch_i(P)}m̂_C ≤ Cm̂_P: since a node has at most 2·2^{na} descendants a levels below it, the sum is at most Σ_{t=1}^i2·2^{−n(i−t)}σ̂(P)+2·2^{−ni}m̂_P. The rest is unchanged.

**13.2. T̃ from σ to w (Sections 4, 5).** J runs through the good cubes of 𝒟′_{j+κ} that meet K₀, B[Q] = ΣΔ′_J, and a_{P,Q}, b_{S,Q} are defined with T̃. By (12.4) only x ∈ J° and k̃ = k occur, so (1.3), (1.4), 4.2 and (4.3) apply. In Lemma 5 w(J) becomes w(J°), and Σ_{J⊂S}w(J°) ≤ w{x ∈ S : h(x) < ℓ(S)}, since ℓ(J) ≤ ℓ(S); use (12.2). In Lemma 6 θ vanishes off the sets J° ⊂ {x ∈ P : h(x) < ℓ(P)}, as Lemma 4 requires. Proposition 7 follows as before. In the second sum of Proposition 8, Σ_{J:c_J∈G}w(J°)σ(G*) ≤ w{x ∈ G* : h(x) < ℓ(G*)}σ(G*), and (10.4) replaces (1.1).

**13.3. T̃* from w to σ.** I runs through the good cubes of 𝒟_{j+κ} that meet K₀, Q(I) ∈ 𝒟′_j, B[Q] = Σ{Δ_I : Q(I) = Q}. For cubes Q ⊆ S and Q ⊊ P of 𝒟′ put b_{S,Q}c = B[Q]T̃*(1_{S°}p_c), a_{Q,Q} = b_{Q,Q}, a_{P,Q}c = B[Q]T̃*(1_{P°∖P[Q]°}p_c). As P[Q]° ⊂ P°, b_{S,Q} = Σ_{Q⊆P⊆S}a_{P,Q}; (4.1) follows from (12.1). *Separation:* let Q ∈ 𝒟′_j, P ∈ 𝒟′_{j−m}, E = P°∖P[Q]°, R as in 4.2; R ≤ ℓ(P)/2. Then |x−c_I|_h ≥ R for x ∈ E: if x ∉ P[Q], because I is good; if x ∈ P[Q], because then h(x) ≥ ℓ(P[Q]) = ℓ(P)/2. By (4.2) R ≥ 8√nℓ(I), so 12.3(b) applies.
*Lemma 5:* by 12.3(b), (1.2) and (4.3) ‖Δ_IT̃*(1_Ep_c)‖_σ ≤ Cℓ(P)^{−n}(ℓ(Q)/ℓ(P))^{n+1/2}(σ(I)w(P°))^{1/2}ŵ(P°)[c]^{1/2}, and σ(S)Σ_{P⊇S}ℓ(P)^{−2n}w(P°) ≤ C𝒜_h² by (12.3).
*Lemma 6:* we discretize x ↦ ρ̃_I(x,y) on E. Let i₀ be the smallest integer ≥ 1 with 2√n2^{−i₀}ℓ(P) ≤ R/8. For i ≥ i₀ the set E is the union of nodes i levels below P: of sets C°, C ∈ ch_i(P), C ⊄ P[Q], and of singletons {t}. Let ρ_I be formed with k instead of k̃, and
  A_iρ̃_I(x,y) = ρ_I(c_C,y) for x ∈ C°, A_iρ̃_I(t,y) = ρ̃_I(t,y) for the singletons.
For x ∈ C° we have h(x) < 2^{−i}ℓ(P) ≤ R/16, |x−c_I| ≥ R and |c_C−c_I| ≥ R; so k̃(x,·) = k(x,·) on I, and by (1.4) (with the variables exchanged) and (4.3) |ρ̃_I(x,y)−A_iρ̃_I(x,y)| ≤ Cℓ(P)^{−n}2^{−nm}2^{−η(i−i₀)}. Hence the same bound holds for A_iρ̃_I−A_{i−1}ρ̃_I, i > i₀, which is constant in x on the nodes i levels below P (a singleton that is new at level i lies in a set C′° of the level before); and |A_{i₀}ρ̃_I| ≤ Cℓ(P)^{−n}2^{−nm} by (1.3) and 12.3(b). With Lemma 4 for 𝒯′ the proof ends as before.
*Propositions 7 and 8:* Λ_Q is as before for nodes Q° and 0 for singletons; in Step 2, 𝕃_S = 0 for singletons S. In Proposition 8 for x ∈ X₀∖P_i(I)° we have |x−c_I|_h ≥ R := U2^{−γj−(1−γ)i}L, by goodness or because h(x) ≥ 2^{−i}L. Use the sets {2^qR ≤ |x−c_I|_h < 2^{q+1}R}; if c_I ∈ G, they lie in {x ∈ G* : h(x) < ℓ(G*)}, and (10.4) applies.

**13.4. Section 6.** ‖T̃‖ < ∞. The bad cubes and the top nodes (Π′₀g = 1_{X₀}p) are treated as before. (I) For near pairs use (11.1). For far pairs, D > 8√n s, I and J are disjoint, (12.4) applies, and w(J)σ(I) ≤ C𝒜_h²D^{2n} by (10.1). (II), (III) follow from 13.2, 13.3. So ‖T̃‖ ≤ C_κ(𝒜_h+𝓑̃)+2δ_κ^{1/2}‖T̃‖, and with the choice of κ = κ(n), ‖T̃‖ ≤ C(𝒜_h+𝓑+𝓑*), and the same for T. ∎

*Order of the constants:* C₁, C₂ (they depend only on n), then K and M (only on n), then κ (only on n), then C = C(n,C₀).

**13.5. Proof of Corollary 4.** As in Section 7 of Part I: k_{a,b} ∈ 𝒦(C) uniformly in a, b, so Theorem 3 is (H), with the tests for the same a, b. The deductions of (a), (b), (c) on the sheet use (H) and results that do not depend on (H) and hold for all pairs. ∎

## 14. Claim ledger, points to attack, sheet text

| Claim | Status | Where |
|---|---|---|
| Near-field operator at common point masses bounded by 𝒜_h | proved | Lemma 9 |
| Tests on J∖{t} follow from tests on cubes and 𝒜_h | proved | Lemma 10 |
| Theorem 3, that is (H) for all pairs σ, w (r = 1) | proved, with Part I | Section 13 |
| (a), (b), (c) of the sheet for all pairs | proved, given the unconditional theorems of the sheet | 13.5 |
| p ≠ 2; tests on indicators for general kernels, n ≥ 2 | NOT claimed | – |

*Used without proof, in addition to Part I:* Hardy's inequality with two measures (Muckenhoupt, Studia Math. 44 (1972)).
*Points to attack.* (1) (10.5): the induction, and that the outermost inner atom s exists. (2) (10.4): the splitting argument. (3) Lemma 10: the number of cubes in 𝒮(y) when t is near the boundary of J. (4) (12.3): the atoms t ∈ P with ℓ(P) ≤ ℓ_t < ℓ(A). (5) 13.1: Lemmas 1-3 on trees whose nodes have a variable number of children. (6) 13.3: separation in height for x ∈ P[Q], and the discretization with singletons. (7) k̃ is not smooth in x; it is used only where k̃ = k in x (12.4), or exactly at singletons.

*Proposed text for the sheet N017 (LaTeX), in place of the theorem in Section 9 of Part I:*

```latex
\noindent\emph{The hypothesis} (H) \emph{holds.} The estimate in (H) is true for all $k\in\mathcal K(C_0)$, all positive locally finite measures $\sigma,w$ on $\R^n$, also with common point masses, and all $0<a<b<\infty$. Hence Theorem~\ref{t:cond} is unconditional. The statement is due to Li, Shen, Volberg and Wick \cite{LSVW}; the proof given here (this project, December 2026) does not use their preprint. In place of stopping cubes it uses the averages that minimize $c\mapsto\sum_{A\supseteq P}(\ell(P)/\ell(A))^{2n}\int_A|f-p_c|^2\,d\sigma$ over the polynomials $p_c$ of degree at most $n$. At a common point mass $t$ the part of the kernel with $0<|y-t|<\ell_t$, where $\sigma(\{t\})w(\{t\})\sim\mathcal A^2\ell_t^{2n}$, is bounded by the one-tailed $A_2$ conditions alone; for the rest the point mass of $w$ behaves like a mass at distance $\ell_t$ from $\R^n$. For measures without common point masses the proof also covers matrix-valued measures.
```
