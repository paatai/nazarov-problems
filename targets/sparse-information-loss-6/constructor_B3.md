Curated by Paata Ivanisvili

# N028, different weights, third part: the best power of the norm for all components R_j^{(i)}

Problem: N028. Role: constructor B, folder `targets/sparse-information-loss-5`, question (M3), powers of the norm. This file continues `constructor_B.md` (md5 d783d3b0ce14e9d7b3d3c949bb4fdaab), quoted as [B], and `constructor_B2.md` (md5 fc2e30835ea9d282f16297bebf7309fe), quoted as [B2]. Notation, lemmas and conventions are those of [B] and [B2]; statements are numbered on. Started 30 December 2026, 5:25 AM PT.

**Status: PROVED.** Theorem 5(a), (b), (c): complete proofs, no computer. Theorem 5(d) for p_{min} > 2 uses [B, Lemma 14], which is computer-assisted (interval arithmetic, see `constructor_B_errata.md`). Hostile audit VALID, blind reconstruction PROVED at level 1. *What is new:* for the family (F2) of all components R_j^{(i)} and different weights the best power of the norm N_2 is found, for all n ≥ 1, in the following cases: all m ≥ 3 and all exponents with p > 1; m = 2 and min(p′,p_1,p_2) ≤ 2, in particular p ≥ 2; m = 2 and n = 1. For p ≥ 2 it is 1+1/(m+1), as for equal weights. The case m = 2, n ≥ 2, p ≥ 2 is included: the statement on vector fields that is missing for the exponent of the characteristic (point (O1) of [B], [B2]) is not needed for the power of the norm. *Not claimed:* anything new on the exponent of the characteristic [w⃗]; Section 5 only describes what is missing for (O1).

**Changes after the audits (integrator, 30 December 2026).** The audited version has the md5 7a4c5fadaa9c080f79bb0adaa8eed595. Changed: the status line; Theorem 5(d) (the words "computer-assisted"). The md5 of [B2] in this text is that of its audited version. Everything else is unchanged. Verdicts: `AUDIT.md`.

---

## 1. Claims

M = m+1, p_M = p′, β_k = 1−1/p_k, Σ_{k≤M}1/p_k = 1, Σβ_k = m, p_{min} = min(p′,p_1,…,p_m). q_1 ≤ … ≤ q_M are the numbers p′, p_1, …, p_m in increasing order, and for 1 ≤ k ≤ m
 S_k = 1/q_1+…+1/q_k, κ_k = m−k+k·max(2,1/S_k). (1.1)
So κ_k ≥ m+k, with equality if and only if S_k ≥ ½. If S_k ≤ ½, then κ_k is the number ε_k of [B2, (1.2)]. κ_1 = m−1+max(2,p_{min}), and κ_m = 2m, because S_m = 1−1/q_M ≥ ½. N_2(w⃗) is the largest norm of the operators R_j^{(i)}, 1 ≤ i ≤ m, 1 ≤ j ≤ n, from ΠL^{p_i}(w_i) to L^p(v).

> **Theorem 5.** Let n ≥ 1, m ≥ 2, 1 < p_1,…,p_m < ∞, 1/p = Σ1/p_i, p > 1. Let β_∗ be the infimum of the numbers β such that ‖A_{𝒮,m}‖ ≤ CN_2(w⃗)^β for all w⃗ with [w⃗] < ∞ and all Λ_0-Carleson families 𝒮, with C = C(β,n,m,p_1,…,p_m,Λ_0).
> (a) Let 𝔫 = min(κ_1,…,κ_{m−1},2m−1). Then for all these w⃗ and 𝒮
> ‖A_{𝒮,m}‖ ≤ CN_2(w⃗)^{1+1/𝔫}(log(e+N_2(w⃗)))^{m+1}.
> (b) β_∗ ≥ 1+1/κ_k for every k ∈ {1,…,m}.
> (c) So for m ≥ 3, for all n ≥ 1 and all exponents with p > 1,
> β_∗ = 1+1/min(κ_1,…,κ_{m−1}).
> If p_{min} ≤ 2, for instance if p ≥ 2, then β_∗ = 1+1/(m+1), for all n ≥ 1 and all m ≥ 2.
> (d) Let m = 2 and p_{min} > 2. Then 1+1/(1+p_{min}) ≤ β_∗ ≤ 1+1/3. If n = 1, then β_∗ = 1+1/(1+p_{min}) (computer-assisted, through [B, Lemma 14]).

For p ≥ 2 we have p′ ≤ 2, so p_{min} ≤ 2. Hence for p ≥ 2 different weights do not change the power of the norm: 1+1/(m+1) is also the best power for equal weights ([A, Theorem 2], [A] = `constructor_A.md`). (b) follows from the examples in [B2, Proposition 6]. The upper bounds are new; before, (a) was known with the smaller number min(ε_1,…,ε_{m−1},2m−2+2/q_M) in place of 𝔫 ([B2, Theorem 4(a)]).

*Examples.* 1. m = 2, p_1 = p_2 = 4, p = 2, any n: ‖A_{𝒮,2}‖ ≤ CN_2^{4/3}(log(e+N_2))³, and 4/3 is the best power. For the exponent of the characteristic one knows in this case 1/6 for n = 1, and only 1/6 ≤ γ_2 ≤ 1/5 for n ≥ 2. 2. For m = 3 the best power is 1+1/(2+max(2,p_{min})) if p_{min} ≤ 3 and 6/5 if p_{min} ≥ 3 (always p_{min} ≤ 4; κ_2 = 5, because S_2 ≥ ½). 3. For p_1 = … = p_m = p′ = m+1, S_k = k/(m+1), and min κ_k is 5, 7, 8, 10, 11 for m = 3, 4, 5, 6, 7.

*Main idea.* In [B] and [B2] powers of N came only from a ≤ CN, where a ≈ x_R. This loses if the functions f_l, l ∈ L, have a common core of mass. If this core survives h generations of the family of cubes, then the norm is not only ≥ ca but ≥ cah^{S−1/2} up to a logarithm, S = Σ_{l∈L}1/p_l (Lemma 20: a test on one tree of cubes), while the loss is at most h^{1/2} up to a logarithm (Lemma 21).

---

## 2. What is used from [B] and [B2]

**2.1 Setting.** N = N_2(w⃗), K = [w⃗]^{1/p}, f_k = g_kσ_k ≥ 0, ‖f_k‖_{X_k} = ‖g_k‖_{L^{p_k}(σ_k)} = 1; x_R = Π⟨σ_k⟩_R^{β_k} ≥ 1,
 λ_R = |R|Π_k⟨f_k⟩_R = x_RΠ_k⟨g_k⟩_Rσ_k(R)^{1/p_k} ([B, (2.2)]), ⟨g_k⟩_R the mean with respect to σ_k. (2.1)
As in [B, 5.2], 𝒮 is a finite η-thin family of split cubes (θ_1 = ¼, ς fixed); 𝒢(R) is the grid of the dyadic subcubes of R of side γℓ(R), q_k(R) is a cube of 𝒢(R) with the largest σ_k-measure; γ is a small power of 2 that depends only on m and ς, and η ≤ min(¼,γⁿ). ℱ_k, π_k, γ_k are the two-sided principal cubes of g_k and the averages ([B, 3.1]), ½γ_k(R) ≤ ⟨g_k⟩_R ≤ 2γ_k(R). 𝓡 ⊂ 𝒮 is k-spread if for every F ∈ ℱ_k the cubes R ∈ 𝓡 with π_k(R) = F are disjoint. For ∅ ≠ I ⊂ {1,…,M} and 1 ≤ a ≤ K an I-family is a family 𝓡 ⊂ 𝒮 with a ≤ x_R < 2a for all R ∈ 𝓡 that is k-spread for every k ∈ I. L = {1,…,M}∖I, S_L = Σ_{l∈L}1/p_l, B_L = Σ_{l∈L}β_l = |L|−S_L. By [B, Lemma 4] K ≤ CN^{(m+1)/m}; so N ≥ c and log(e+K) ≤ C log(e+N).

**2.2 The types, slightly refined.** Two functions k, k′ see each other in R if there are a coordinate j, a sign ς′ and sets U, U′ ⊂ R with ς′(y−z)_j ≥ c_0ℓ(R) for y ∈ U, z ∈ U′, and σ_k(U) ≥ c_0σ_k(R), σ_{k′}(U′) ≥ c_0σ_{k′}(R). In [B, 5.2] the case (β) was: a fixed i ∈ I sees every l ∈ L. Here we need that *every* k ∈ I sees every l ∈ L. For this we choose the cubes in [B, 5.2] with more care.

Let 𝓡 be an I-family, L ≠ ∅, and fix i ∈ I. Let c_R be the centre of q_i(R), Q_R the cube with centre c_R and side ςℓ(R)/2, and for 1 ≤ r ≤ M+1 let Q_R^r be the concentric cube whose side is the largest odd multiple of γℓ(R) that is ≤ 4^{−r}ςℓ(R)/2. Let γ ≤ 4^{−M−4}ς. Then Q_R ⊃ Q_R^1 ⊃ … ⊃ Q_R^{M+1} ⊃ q_i(R), R∩Q_R^r is a union of cubes of 𝒢(R), and points of Q_R^{r+1} and of ℝⁿ∖Q_R^r, or of Q_R^1 and of ℝⁿ∖Q_R, have distance_∞ ≥ cςℓ(R), c = c(M). For l ≠ i let o_l^r = σ_l(R∖Q_R^r)/σ_l(R); it is non-decreasing in r. Let θ^{(j)} = 2^{−j−2}. For 1 ≤ j ≤ M we call l *j-near* if o_l^{j+1} ≤ θ^{(j)}, and *j-far* if o_l^j > θ^{(j−1)}. If l is neither j-near nor j-far, then o_l^{j+1} > θ^{(j)}, so for every j′ > j we have o_l^{j′} > θ^{(j)} ≥ θ^{(j′−1)}, and l is j′-far. So for every l there is at most one such j. As there are m indices l ≠ i and M = m+1 numbers j, there is a j = j(R) for which every l ≠ i is near or far. We split 𝓡 according to j(R).
(i) *If l is far, then l and i see each other, and l and every near k see each other.* Every point y ∈ R∖Q_R^j satisfies |(y−c_R)_{j′}| ≥ ½ side(Q_R^j) for some coordinate j′. So for some j′ and some sign a set U ⊂ R∖Q_R^j with at least the (2n)-th part of the mass σ_l(R∖Q_R^j) lies in one half-space {ς′(y−c_R)_{j′} ≥ ½ side(Q_R^j)}; take U′ = q_i(R) for i, and U′ = R∩Q_R^{j+1}, which has at least 7/8 of the σ_k-mass of R, for k near.
(ii) *If all l ≠ i are near, then i and l see each other for every l ≠ i.* If σ_i(R∖Q_R) ≤ ¼σ_i(R), then R would be concentrated, because σ_l(R∖Q_R) ≤ o_l^{j+1}σ_l(R) ≤ ¼σ_l(R) for the other l. So σ_i(R∖Q_R) > ¼σ_i(R); for l use R∩Q_R^{1}.
Now R is of one of the following types.
(α) Some k ∈ I∖{i} and i see each other. By (i), (ii) this is so if some k ∈ I∖{i} is far, or if |I| ≥ 2 and all l ≠ i are near.
(β) (α) does not hold; and all l ∈ L are far, or I = {i} and all l ∈ L are near. Then *every k ∈ I and every l ∈ L see each other*: if |I| ≥ 2, then all k ∈ I∖{i} are near, because (α) does not hold; use (i). If I = {i}, use (i) or (ii).
(γ) Neither (α) nor (β). Then all k ∈ I∖{i} are near, some l ∈ L is far and some l′ ∈ L is near. The numbers o_l^j, o_{l′}^j differ by at least θ^{(j−1)}−θ^{(j)} ≥ θ^{(M)}.
By splitting 𝓡 into boundedly many families we may assume that all R ∈ 𝓡 have the same type, with the same j(R), the same k in (α), l, l′ in (γ), and the same coordinates. The estimates of [B, 5.2] for the types (α), (γ) hold without any change: (α) uses only that k and i see each other, and (γ) only that the probability vectors (σ_l(q)/σ_l(R))_{q∈𝒢(R)} and (σ_{l′}(q)/σ_{l′}(R))_q have a distance ≥ κ_0 > 0 in ℓ¹. In type (β) in particular i sees every l ∈ L; so all estimates of [B, 5.2] and [B2, 2.2] for type (β) hold. We list what we need.

**2.3 Type (β).** Let 𝓡 be an I-family of type (β), L ≠ ∅, 𝓡 ≠ ∅. Then a ≤ CN, and:
(R1) Σ_{R∈𝓡}γ_i(R)^{p_i}σ_i(R) ≤ C and ‖(Σ_{R∈𝓡}γ_i(R)²1_R)^{1/2}‖_{L^{p_i}(σ_i)} ≤ C for every i ∈ I ([B, (3.1)]).
(R2) For all i ∈ I, l ∈ L there are a coordinate j = j(i,l), and for every R ∈ 𝓡 a sign ς_R and sets U_R^{il}, V_R^{il} ⊂ R with ς_R(y−z)_j ≥ c_0ℓ(R) for y ∈ U_R^{il}, z ∈ V_R^{il}, σ_l(U_R^{il}) ≥ c_0σ_l(R), σ_i(V_R^{il}) ≥ c_0σ_i(R).
(R3) There are disjoint sets H_R ⊂ E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}, R ∈ 𝓡, such that for t_k(R) = σ_k(H_R)/σ_k(R) ∈ (0,1]
 Π_{k≤M}t_k(R)^{β_k} ≥ c/a, Σ_{R∈𝓡}t_l(R)^{1/2}λ_R ≤ CN for l ∈ L, and, *if |I| ≥ 2*, Σ_{R∈𝓡}t_i(R)^{β_i}λ_R ≤ CN for i ∈ I. (2.2)

---

## 3. Functions with a common core

In this section 𝓡 is a non-empty I-family with L ≠ ∅, a ≤ CN, for which (R1), (R2) and (R3) hold; for instance a family of type (β). Of the bounds in (2.2) for i ∈ I we use only those that are named. S = S_L ∈ (0,1); so Σ_{i∈I}1/p_i = 1−S.

**3.1 The core.** For l ∈ L let θ_l = 1/(p_lS), so Σ_{l∈L}θ_l = 1. For cubes R and i ∈ I let
 Ξ(R) = Π_{l∈L}σ_l(R)^{θ_l}, c_i(R) = Ξ(R)/σ_i(R). (3.1)
Then Π_{l∈L}σ_l(R)^{1/p_l} = Ξ(R)^S, and
 Π_{k≤M}σ_k(R)^{1/p_k} = Ξ(R)^SΠ_{i∈I}σ_i(R)^{1/p_i} = Ξ(R)Π_{i∈I}c_i(R)^{−1/p_i}. (3.2)
By Hölder's inequality ΣΞ(R′) ≤ Ξ(R) for disjoint cubes R′ ⊂ R. For R_0 ∈ 𝓡 and g ≥ 0 let 𝓡_g(R_0) be the set of the R ∈ 𝓡, R ⊂ R_0, for which exactly g cubes R′ ∈ 𝓡 satisfy R ⊊ R′ ⊂ R_0. The cubes of 𝓡_g(R_0) are disjoint, and 𝓡_0(R_0) = {R_0}. Let
 d_g(R_0) = Σ_{R∈𝓡_g(R_0)}Ξ(R)/Ξ(R_0), h = max{g+1: g ≥ 0, d_g(R_0) ≥ ½ for some R_0 ∈ 𝓡} ≥ 1. (3.3)
Every cube of 𝓡_{g+1}(R_0) lies in a cube of 𝓡_g(R_0); so 1 = d_0 ≥ d_1 ≥ d_2 ≥ …. By the definition of h, d_h(R_0) < ½ for all R_0 ∈ 𝓡. For R ∈ 𝓡_g(R_0) the cubes of 𝓡_{g+h}(R_0) in R are those of 𝓡_h(R); hence d_{g+h}(R_0) ≤ ½d_g(R_0), and
 Σ_{R∈𝓡_g(R_0)}Ξ(R) ≤ 2^{−⌊g/h⌋}Ξ(R_0) for all R_0 ∈ 𝓡, g ≥ 0. (3.4)
*A crude bound for h.* By (R3) c/a ≤ Π_{l∈L}t_l(R)^{β_l} ≤ max_{l∈L}t_l(R)^{B_L}; so max_{l∈L}t_l(R) ≥ δ := ca^{−1/B_L} for R ∈ 𝓡. The cubes of 𝓡_1(R) are disjoint from H_R. So by Hölder's inequality and the inequality of the arithmetic and geometric means Σ_{R′∈𝓡_1(R)}Ξ(R′) ≤ Ξ(R)Π_{l∈L}(1−t_l(R))^{θ_l} ≤ Ξ(R)(1−Σθ_lt_l(R)) ≤ (1−cδ)Ξ(R). Hence d_g ≤ (1−cδ)^g, h ≤ C/δ ≤ CK^{1/B_L}, and log(e+h) ≤ C log(e+N). (3.5)

**Lemma 20 (a common core makes the norm large).** ah^{S−1/2} ≤ CN(log(e+h))^S.

Proof. For bounded h this follows from a ≤ CN. So let h be large, depending on m and the p_k. Choose R_0 ∈ 𝓡 with d_{h−1}(R_0) ≥ ½, and let 𝓣 = ∪_{0≤g<h}𝓡_g(R_0); the *generation* of R ∈ 𝓡_g(R_0) is g. Then d_g(R_0) ≥ ½ for g < h; every point lies in at most h cubes of 𝓣, and Σ_{R∈𝓣}Ξ(R) ≤ hΞ(R_0).
*Step 1: the numbers c_i do not fall much.* For i ∈ I let 𝒟_i be the set of the R ∈ 𝓣 for which c_i(R) < h^{−3}c_i(R′) for some R′ ∈ 𝓣, R ⊂ R′. For fixed R′ these R satisfy ΣΞ(R) = Σc_i(R)σ_i(R) ≤ h^{−3}c_i(R′)·hσ_i(R′) = h^{−2}Ξ(R′). We sum over R′: Σ_{R∈𝒟_i}Ξ(R) ≤ h^{−1}Ξ(R_0).
*Step 2: in C log h generations one of them grows.* By the proof of [B, Lemma 3] there is t ∈ (0,1), depending on m and the p_k, such that for R_1 ∈ 𝓣 and Y ≥ 1, by (3.2),
 Σ_{R∈𝓡_Y(R_1)}(Ξ(R)/Ξ(R_1))Π_{i∈I}(c_i(R_1)/c_i(R))^{1/p_i} ≤ (2·2^{−Y})^t. (3.6)
Let Y be the smallest integer with 2^{tY} ≥ 4h⁵; so Y ≤ C log h. For R ∈ 𝓣 of a generation g ≥ Y let R^Y be the cube of the generation g−Y that contains R; so R ∈ 𝓡_Y(R^Y). Let 𝒩 be the set of these R for which c_i(R) < 2h³c_i(R^Y) for all i ∈ I. As Σ_{i∈I}1/p_i ≤ 1, the product in (3.6) is ≥ (2h³)^{−1} for them. Summing over R_1 ∈ 𝓣 we get Σ_{R∈𝒩}Ξ(R) ≤ 2h³·2·2^{−tY}·hΞ(R_0) ≤ h^{−1}Ξ(R_0).
*Step 3: selected cubes.* For i ∈ I define 𝓣_i ⊂ 𝓣, going through the cubes of 𝓣 in the order of decreasing size: R_0 ∈ 𝓣_i; a cube R ≠ R_0 belongs to 𝓣_i if and only if c_i(R) ≥ 2c_i(R_1), where R_1 is the smallest cube of 𝓣_i that strictly contains R. *So c_i at least doubles from each cube of 𝓣_i to the next smaller ones.* Let 1 ≤ j ≤ J := ⌊(h−1)/Y⌋, and let R ∈ 𝓣 have the generation jY, R ∉ 𝒩, R^Y ∉ ∪_i𝒟_i. Then for some i ∈ I
 c_i(R) ≥ 2h³c_i(R^Y) ≥ 2c_i(R′) for all R′ ∈ 𝓣 with R′ ⊃ R^Y.
Hence some cube R″ ∈ 𝓣_i satisfies R ⊂ R″ ⊊ R^Y: otherwise the smallest cube of 𝓣_i that strictly contains R would contain R^Y, and R would be selected. So R lies in a cube of ∪_i𝓣_i with a generation in ((j−1)Y,jY]. The cubes R of the generation jY that are excluded here have together Ξ-mass ≤ (|I|+1)h^{−1}Ξ(R_0) ≤ ¼Ξ(R_0), by Steps 1 and 2; those that remain have Ξ-mass ≥ ¼Ξ(R_0). Adding Ξ over the maximal ones of the selected cubes with generations in ((j−1)Y,jY] we see that these have Ξ-mass ≥ ¼Ξ(R_0). We sum over j: Σ_{i∈I}Σ_{R∈𝓣_i}Ξ(R) ≥ ¼JΞ(R_0). So for some i ∈ I, which we fix now,
 H := Σ_{R∈𝓣_i}Ξ(R)/Ξ(R_0) ≥ ch/log h. (3.7)
*Step 4: the test.* Fix one l_1 ∈ L. For R ∈ 𝓣_i let y_R = Ξ(R)/(HΞ(R_0)), so Σ_{R∈𝓣_i}y_R = 1, and
 f_l = σ_l(R_0)^{−1/p_l}σ_l1_{R_0} (l ∈ L), F_k = σ_k·max_{R∈𝓣_i}(y_R/σ_k(R))^{1/p_k}1_R (k ∈ I∖{i}),
 u_R = σ_{l_1}(R_0)^{−1/p_{l_1}}σ_{l_1}1_{U_R}, v_R = (y_R/σ_i(R))^{1/p_i}σ_i1_{V_R}, U_R = U_R^{il_1}, V_R = V_R^{il_1}.
We apply [B, Lemma 1] to the set 𝓣_i, the places l_1 and i, with the functions f_l, l ∈ L∖{l_1}, and F_k, k ∈ I∖{i}. The norms: ‖f_l‖_{X_l} = 1. ‖F_k‖_{X_k}^{p_k} = ∫max_R(y_R/σ_k(R))1_Rdσ_k ≤ Σy_R = 1. ‖(Σu_R²)^{1/2}‖_{X_{l_1}} ≤ h^{1/2}, because every point lies in at most h cubes of 𝓣. *And ‖(Σv_R²)^{1/2}‖_{X_i} ≤ C:* with b_R = y_R/σ_i(R) = c_i(R)/(HΞ(R_0)) the p_i-th power of this norm is at most ∫(Σ_{R∈𝓣_i}b_R^{2/p_i}1_R)^{p_i/2}dσ_i. By Step 3 the numbers b_R at least double along the cubes of 𝓣_i that contain a given point; so the sum is at most C times its largest term, and the integral is ≤ C∫max_Rb_R1_Rdσ_i ≤ CΣ_Rb_Rσ_i(R) = C.
The left side of [B, Lemma 1] is, by (2.1) for the functions σ_k, at least
 cΣ_{R∈𝓣_i}x_RΠ_{k≤M}σ_k(R)^{1/p_k}·Π_{l∈L}σ_l(R_0)^{−1/p_l}·Π_{k∈I}(y_R/σ_k(R))^{1/p_k} ≥ caΣ_{R∈𝓣_i}(Ξ(R)/Ξ(R_0))^Sy_R^{1−S} = caH^{−(1−S)}·H = caH^S.
Hence caH^S ≤ CNh^{1/2}, and (3.7) gives the lemma. ∎

**Lemma 21 (the loss is at most h^{1/2}, up to a logarithm).** Σ_{R∈𝓡}λ_R ≤ CN(h log(e+K))^{1/2}.

Proof. As in [B, 5.2, type (γ)], for R ∈ 𝓡 let Π(R) be the smallest cube of ∪_{l∈L}ℱ_l that contains R, 𝓡(Q) = {R ∈ 𝓡: Π(R) = Q}, and let 𝓡_g(Q) be the set of the R ∈ 𝓡(Q) that are strictly contained in exactly g cubes of 𝓡(Q). (In 3.1 the notation 𝓡_g(R_0) was used for R_0 ∈ 𝓡 and all cubes of 𝓡 in R_0; here only cubes of 𝓡(Q) are counted.) For R ∈ 𝓡(Q) and l ∈ L we have γ_l(R) = γ_l(Q). Let R ∈ 𝓡_g(Q), and let R_0 be the cube of 𝓡_0(Q) that contains R. If R′ ∈ 𝓡 and R ⊂ R′ ⊂ R_0, then Q = Π(R) ⊂ Π(R′) ⊂ Π(R_0) = Q, so R′ ∈ 𝓡(Q). Hence R belongs to 𝓡_g(R_0) in the sense of 3.1. The cubes of 𝓡_0(Q) are disjoint; so by (3.4)
 Σ_{R∈𝓡_g(Q)}Ξ(R) ≤ 2^{−⌊g/h⌋}Σ_{R_0∈𝓡_0(Q)}Ξ(R_0) ≤ 2^{−⌊g/h⌋}Ξ(Q). (3.8)
*Large g.* By (2.1), λ_R ≤ CaΠ_{i∈I}γ_i(R)σ_i(R)^{1/p_i}·Ξ(R)^SΠ_{l∈L}γ_l(Q) for R ∈ 𝓡(Q). Hölder's inequality (Σ_{i∈I}1/p_i+S = 1), (3.8) and Ξ(Q)^S = Π_{l∈L}σ_l(Q)^{1/p_l} give
 Σ_{R∈𝓡_g(Q)}λ_R ≤ Ca2^{−S⌊g/h⌋}Π_{i∈I}G_{Q,i}Π_{l∈L}γ_l(Q)σ_l(Q)^{1/p_l}, G_{Q,i}^{p_i} = Σ_{R∈𝓡(Q)}γ_i(R)^{p_i}σ_i(R).
We sum over Q with Hölder's inequality; Σ_QG_{Q,i}^{p_i} ≤ C by (R1), and Σ_{Q∈𝒮}γ_l(Q)^{p_l}σ_l(Q) ≤ CK^{1/β_l} by [B, (2.7)]. So the cubes of ∪_Q𝓡_g(Q) contribute at most CK^{C_5}2^{−S⌊g/h⌋}. Let G = ⌈C_7h log(e+K)⌉. The sum of these bounds over g ≥ G is ≤ CK^{C_5}h2^{−SG/h} ≤ C, if C_7 is large, because h ≤ CK^{1/B_L}.
*Small g.* Fix i ∈ I. For k ∈ L let 𝓡^{(k)} be the set of the R ∈ 𝓡 such that R ∈ 𝓡_g(Π(R)) for some g < G, and k is the smallest index in L with Π(R) ∈ ℱ_k. For fixed g these cubes form a k-spread family ([B, 3.4]): for F ∈ ℱ_k the cubes R of this family with π_k(R) = F are disjoint. So at every point Σ_{R∈𝓡^{(k)}}γ_k(R)²1_R ≤ GΣ_{F∈ℱ_k}⟨g_k⟩_F²1_F, and by [B, Lemma 2(iii)]
 ‖(Σ_{R∈𝓡^{(k)}}γ_k(R)²1_R)^{1/2}‖_{L^{p_k}(σ_k)} ≤ CG^{1/2}.
Now [B, Lemma 1] for the places k and i, with u_R = γ_k(R)σ_k1_{U_R^{ik}}, v_R = γ_i(R)σ_i1_{V_R^{ik}} and the functions f_l, l ≠ i, k, together with (R1), gives Σ_{R∈𝓡^{(k)}}λ_R ≤ CNG^{1/2}. We add over k ∈ L. Since N ≥ c, h ≥ 1, the lemma follows. ∎

**Proposition 7.** *Let S = S_L ≥ ½, and let I_0 ⊂ I be a set (possibly empty) such that Σ_{R∈𝓡}t_i(R)^{β_i}λ_R ≤ CN for all i ∈ I_0. Let ϖ = |I_0|+2|L|−1 ≥ 2. Then* Σ_{R∈𝓡}λ_R ≤ C log(e+N)·N^{1+1/ϖ}.

Proof. Let χ = C_8(N(log(e+N))^S)^{1/ϖ}, where C_8 is a large constant; since N ≥ c, we may assume χ ≥ 1. The cubes R ∈ 𝓡 with t_l(R) ≥ χ^{−2} for some l ∈ L or t_i(R)^{β_i} ≥ χ^{−1} for some i ∈ I_0 contribute at most CNχ to the sum of the λ_R, by (2.2) and the hypothesis. If h ≤ χ², then Lemma 21 gives Σ_{R∈𝓡}λ_R ≤ CNχ(log(e+N))^{1/2}. *If h > χ², then 𝓡 contains no other cubes:* for such an R (R3) would give c/a ≤ Π_{k≤M}t_k(R)^{β_k} ≤ χ^{−2B_L−|I_0|}, and by Lemma 20, (3.5) and 2S−1 ≥ 0
 CN(log(e+N))^S ≥ ah^{S−1/2} ≥ cχ^{2B_L+|I_0|}χ^{2S−1} = cχ^ϖ = cC_8^ϖN(log(e+N))^S,
because B_L+S = |L|. This is impossible if C_8 is large. So in all cases Σ_{R∈𝓡}λ_R ≤ CNχ(log(e+N))^{1/2} ≤ CN^{1+1/ϖ}(log(e+N))^{1/2+S/ϖ}, and S/ϖ ≤ ½. ∎

*Remark 3.1.* If L = {l}, p_l ≤ 2, I_0 = I, then ϖ = m+1. This case can also be proved without trees and without the logarithm by Hölder's inequality at each point, as in [A, Proposition 3(b)].

---

## 4. Proof of Theorem 5

**4.1 The exponents.** For ∅ ≠ L ⊊ {1,…,M}, |L| ≤ m−1, let
 κ(L) = m−|L|+|L|·max(2,1/S_L). (4.1)
S_k is the largest of the numbers S_L with |L| = k. So κ(L) ≥ κ_{|L|} ≥ 𝔫. If S_L ≤ ½, then κ(L) is the number e(L) = |I|+B_L/S_L of [B2, (1.1)], because |I| = M−|L| and B_L = |L|−S_L. If S_L ≥ ½, then κ(L) = m+|L| = |I|+2|L|−1.

**4.2 The upper bound (a).** Let 𝒮 and the f_k be as in 2.1. We claim that for every I-family 𝓡
 Σ_{R∈𝓡}λ_R ≤ C(log(e+N))^{M−|I|}N^{1+1/𝔫}. (4.2)
The proof is by induction on |L|, L = {1,…,M}∖I. If L = ∅, then Σλ_R ≤ CN ([B, 5.2], type (α)). Let L ≠ ∅. We split 𝓡 into boundedly many families of the types (α), (β), (γ) of 2.2. Note that N ≥ c.
* *Type (α):* Σλ_R ≤ CN ([B, 5.2]).
* *Type (β), |I| ≥ 2, S_L ≥ ½.* By (2.2) we can take I_0 = I in Proposition 7. Then ϖ = |I|+2|L|−1 = κ(L) ≥ 𝔫, and the bound is C log(e+N)N^{1+1/𝔫}.
* *Type (β), |I| ≥ 2, S_L < ½.* By [B2, Proposition 5] Σλ_R ≤ C log(e+a)·Na^{1/e(L)}, and a ≤ CN, e(L) = κ(L) ≥ 𝔫. (If p_{min} ≤ 2, then 𝔫 = m+1, see 4.4, and the simpler bound Σλ_R ≤ CNa^{1/e}, e = |I|+2B_L = m+1+|L|−2S_L ≥ m+|L|, from [B, 5.2] is sufficient.)
* *Type (β), I = {i}, p_i ≥ 2.* Here S_L = 1−1/p_i ≥ ½, |L| = m. Proposition 7 with I_0 = ∅, ϖ = 2m−1 ≥ 𝔫, gives the bound C log(e+N)N^{1+1/𝔫}.
* *Type (β), I = {i}, p_i < 2.* By (R3) c/a ≤ max_{l∈L}t_l(R)^{B_L}, hence Σλ_R ≤ CNa^{1/(2B_L)} (this is the bound of [B, 5.2]). Here B_L = m−β_i = m−1+1/p_i, so 2B_L ≥ 2m−1 ≥ 𝔫, and a ≤ CN.
* *Type (γ).* The proof in [B, 5.2] bounds the sum by C+C log(e+K)·max_{k∈L}(the right side of (4.2) for I∪{k}), and log(e+K) ≤ C log(e+N).
As M−|I| ≥ 1 if L ≠ ∅, this proves (4.2). For the classes 𝒮^∗_{ν,i} (I = {i}, a = 2^ν ≤ K), [B, Lemma 9] and the sum over i ≤ M and over the at most C log(e+K) numbers ν give Σ_{R∈𝒮}λ_R ≤ C(log(e+N))^{m+1}N^{1+1/𝔫}. By [B, Lemma 11] this gives (a). ∎

**4.3 The lower bound (b).** Let L be the set of the k smallest exponents, so |L| = k, S_L = S_k. [B2, Proposition 6] gives weights and families, for all large J, with (Λ = ⌈C_2log₂J⌉, s_L = min(S_L,½), χ = J^{s_L}, 𝖪 = (JΛ)^{B_L}χ^{|I|})
 c𝖪 ≤ K ≤ C𝖪, N_2 ≤ CΛ𝖪J^{S_L−s_L}, ‖A_{𝒮,m}‖ ≥ c𝖪J^{S_L}.
Hence ‖A_{𝒮,m}‖ ≥ cΛ^{−1}J^{s_L}N_2 = cΛ^{−1}χN_2. If S_k ≤ ½, then J = χ^{1/S_L}, and N_2 ≤ CΛ^Cχ^{|I|+B_L/S_L} = CΛ^Cχ^{κ_k}. If S_k ≥ ½, then J = χ², and N_2 ≤ CΛ^Cχ^{|I|+2B_L+2S_L−1} = CΛ^Cχ^{|I|+2|L|−1} = CΛ^Cχ^{κ_k}. In both cases
 ‖A_{𝒮,m}‖ ≥ cΛ^{−C}N_2^{1+1/κ_k}. (4.3)
By [B, Lemma 4] N_2 ≥ cK^{m/(m+1)} ≥ cJ^c. So N_2 → ∞ for J → ∞, and Λ ≤ C log(e+N_2). This proves (b). (For p_{min} ≤ 2, k = 1, this is [B, Theorem 2(b)].) ∎

**4.4 Proof of (c).** Let p_{min} ≤ 2. Then S_1 ≥ ½, κ_1 = m+1, κ_k ≥ m+k ≥ m+1 for all k, and 2m−1 ≥ m+1. So 𝔫 = m+1 = κ_1, and (a), (b) give β_∗ = 1+1/(m+1). Let now m ≥ 3, and let k′ be the smallest number with S_{k′} ≥ ½. S_{k′−1} is the sum of the k′−1 largest of M numbers with the sum 1; so (k′−1)/M ≤ S_{k′−1} < ½ (if k′ ≥ 2) and k′ ≤ ⌈(m+1)/2⌉ ≤ m−1. Hence min_{k≤m−1}κ_k ≤ κ_{k′} = m+k′ ≤ 2m−1. So 𝔫 = min_{k≤m−1}κ_k, and (a), (b) give the claim. ∎

**4.5 Proof of (d).** Let m = 2, p_{min} > 2. Then κ_1 = 1+p_{min} > 3, 𝔫 = 3, and (a), (b) with k = 1 give the first statement. Let n = 1. We have to prove ‖A_{𝒮,2}‖ ≤ CN_2^{1+1/κ_1}(log(e+N_2))³, κ_1 = 1+p_{min}; as M = 3, p_{min} ≤ 3 and κ_1 ≤ 4. We follow [B, 6.4]. By [B, Lemma 16] we may consider a finite η-thin family 𝒮 of good split intervals, η small as there. We show (4.2) with κ_1 in place of 𝔫.
*|I| ≥ 2.* The cases in 4.2 are: L = ∅; type (α); type (β) with L = {l}, S_L = 1/p_l < ½, so κ(L) ≥ κ_1. Type (γ) needs |L| ≥ 2.
*I = {i}.* The unbalanced intervals ([B, 6.4 (a)]) contribute at most C+C log(e+K) times the bound for |I| = 2. The balanced intervals of the first kind contribute at most CN ([B, 6.4 (b)]). Let 𝓡′ be the family of the balanced intervals of the second kind. By [B, 6.4 (b), (c)] i sees every l ∈ L in all R ∈ 𝓡′ (so a ≤ CN if 𝓡′ ≠ ∅), and there are disjoint sets H_R ⊂ E_R, |H_R| ≥ c_5|R|, such that for t_k(R) = σ_k(H_R)/σ_k(R)
 Σ_{R∈𝓡′}t_i(R)^{β_i}λ_R ≤ CN, Σ_{R∈𝓡′}t_l(R)^{1/2}λ_R ≤ CN (l ∈ L), Π_kt_k(R)^{β_k} ≥ c/a.
(This uses [B, Lemmas 13, 14, 15].) So (R1)–(R3) hold for 𝓡′, S_L = 1−1/p_i > ½, and in Proposition 7 we may take I_0 = {i}; then ϖ = 2m = 4 ≥ κ_1. We get Σ_{R∈𝓡′}λ_R ≤ C log(e+N)N^{1+1/κ_1}.
The end of the proof is as in 4.2, with [B, Lemma 16] in place of Lemma 11. ∎

---

## 5. On (O1): what is missing (nothing is claimed in this section)

*What is missing.* Let m = 2, n ≥ 2, p ≥ 2. For I = {i}, i ≤ 2, type (β), one needs (A_i) of [B, 5.4]: the 2n fields 𝒯_i^k(f_l: l ≠ i) (k ≠ i, all coordinates j) must not all be small, compared with A_R = Π_{l≠i}⟨f_l⟩_R, on most of E_R. A certain loss is allowed. Let t = max_{l≠i}t_l(R), and suppose that one of the fields is ≥ ct^θA_R on H_R ⊂ E_R, |H_R| ≥ c|R|. Then Σt^θt_i^{β_i}λ_R ≤ CN, as in [B, 6.4 (c)]; together with Σt^{1/2}λ_R ≤ CN this gives the loss a^{1/e} with e = 2m−1+2/p_i−2θ. For m = 2 this is ≥ 2+2/p, the value needed for the exponent 1/(2p+2), if and only if θ ≤ ½−1/p_{3−i}; for p_1 = p_2 = 4 this is θ ≤ ¼. The random signs of [B, Lemma 1] correspond to θ = ½.

*Why other tests do not help [heuristic].* Suppose that the fields are small on E_R for all R of a tree with h ≈ 1/t generations ("a trap"). One can test the operators with u_lf_l, |u_l| ≤ 1, in place of f_l. But the field of these functions on E_R is of the size A_R times the change of the averages of the u_l from R to its next generation. The averages form a bounded martingale, so the squares of these changes have a bounded sum along most branches, and on average they are ≤ Ch^{−1/2} ≈ t^{1/2}. This is θ = ½ again. So one needs a rigidity statement: *there is no singular measure ν on ℝⁿ for which the fields 𝒯_i^kν are constant almost everywhere.* For m = 1 this is a theorem of F. and M. Riesz type (Stein and Weiss: |F|^q is subharmonic for q ≥ (n−1)/n); for m = 2 an exponent q < ½ ≤ (n−1)/n would be needed ([B, Remark 6.4]).

*Certificates in the half-space.* For i = M (all functions equal, m = 2, n = 2, 3) such a statement is contained in `constructor_A4.md`, `constructor_A6.md`: there ∫Φ(P,V)dx is monotone up to controlled terms for a suitable Φ, F = (P,V) = −∇U. For p ≥ 2 only i ≤ 2 matters. Then the field is −∇W_A, W_A(x) = c∫∫(|x−z|²+|z−y|²)^{−(2n−1)/2}ν(z)ν(y)dzdy. For n = 2 there are extensions U of W_A to the half-space with P > 0 and Q = (∂_t²+Δ)U ≥ 0 (`lp_n2.py`, a linear programme in the class of [B, Lemma 14]) [numerical]. The method of [A4] also uses a relation S = −∂_tQ ≥ c|∇P|²/P, and in this class I found no extension with S ≥ 0. But a linear programme (`nf_lp.py`) indicates that with the null forms of second order of `constructor_A5.md`, `constructor_A6.md` this relation is not needed: P > 0, Q ≥ 0 and simple bounds for the first derivatives of F are enough [numerical]. So for n = 2 the statement may be within reach; this is continued separately. For n = 1 only P > 0 and Q ≥ 0 are needed ([B, Lemma 12]).

*Evidence that the statement is true [numerical].* Let f > 0 be periodic with mean 1, n = 1, 2, W the potential of the field (i = M or i ≤ 2), so 𝒯f = −∇W. (a) In all tests sup_x|𝒯f+v|/f² was larger than the values of |V+v|/p² in the half-space, V, p being the harmonic extensions of 𝒯f, f (`ratio_test.py`, `ratio_test2.py`; for n = 2 the smallest quotient found was 1.6, for one component 1.2; it tends to 1 for f → 1). A strict form of this maximum principle would exclude traps by compactness. (b) In all tests f(x_0) < 1 at the global minimum x_0 of W (`minpot2.py`, `minpot_n2.py`, `minpot_chk.py`; the largest value found under the condition Var f ≥ 0.02 was 0.95 for n = 1 and 0.73 for n = 2). The output of the runs for n = 2 is in `o1_tests.log`. If the scales of a construction are well separated, this excludes traps, too: at x_0 the field of the step vanishes, so the total field is unchanged while the density drops, and the quotient of the two grows. For m = 1, W = |∇|^{−1}(f−1), and (b) is trivial, because |∇|W < 0 at a global minimum. For m = 2 I have no proof of (b), and for general measures neighbouring scales contribute terms of the same order, so that a further argument would be needed.

*What I expect [heuristic].* There are no traps, and the exponent for (F2), m = 2, p ≥ 2 is 1/(2p+2) for all n. If a trap ν existed for some i ≤ 2, then weights σ_l ≈ ν, l ≠ i, and σ_i with peaks off the core should give the larger exponent 1/(2p+2p/p_i). So the two questions seem to be equivalent.

---

## 6. Bearing on (M3), and what stays open

*Bearing.* (M3) asks whether different weights lose more than equal weights. For the family (F2) of all components, measured by powers of the norm, the answer is now complete for p ≥ 2: for all m ≥ 2, all n ≥ 1 and all p_1, …, p_m with p ≥ 2 the best power is N_2^{1+1/(m+1)}, the same as for equal weights. For the family (F1) the best power is N_1^{1+1/m} in both cases ([B, Theorem 1(c)], [A, Theorem 1]). So for p ≥ 2 the choice of the weights does not matter for the power of the norm; the differences found in [B] and [B2] concern only the exponent of the characteristic. For p < 2 the power depends on the exponents p_i. It is now known for all m ≥ 3, and for m = 2 if n = 1 or p_{min} ≤ 2:

| best power of N_2, up to logarithms | n ≥ 1 |
|---|---|
| p_{min} ≤ 2 (all p ≥ 2), m ≥ 2 | 1+1/(m+1) |
| p_{min} > 2, m ≥ 3 | 1+1/min_{1≤k≤m−1}(m−k+k·max(2,1/S_k)) |
| 2 < p_{min} ≤ 3, m ≥ 3 (special case) | 1+1/(m−1+p_{min}) |
| p_{min} > 2, m = 2, n = 1 | 1+1/(1+p_{min}) |
| p_{min} > 2, m = 2, n ≥ 2 | between 1+1/(1+p_{min}) and 1+1/3 |

(Third line: κ_1 = m−1+p_{min} ≤ m+2 ≤ κ_k for k ≥ 2.) *What the formula means:* the worst weights have a common core of mass for the k functions with the smallest exponents, and peaks for the others; S_k decides whether the square function (S_k ≥ ½) or Hölder's inequality (S_k ≤ ½) limits the loss.

*Open.* (O1) As in Section 5: the exponent of the characteristic for (F2), m = 2, n ≥ 2. (O2′) The power of the norm for m = 2, n ≥ 2, p_{min} > 2; it would follow from (A_i), i ≤ 3, by Proposition 7 with I_0 = {i}. (O3′) p ≤ 1. (O4′) The logarithms.

## 7. Ledger, literature, steps to attack

*Ledger.* Theorem 5(a), (b), (c), Proposition 7, Lemmas 20, 21, and the refined types in 2.2: [proved]. Theorem 5(d), first statement: [proved]; second statement (n = 1): [proved], computer-assisted through [B, Lemma 14]. Section 5: [numerical] and [heuristic] as marked, not used anywhere. Quoted results on which the proofs depend: from [B] Lemmas 1–4, 7, 9, 11, (2.2), (2.3), (2.4), (2.7), 3.1, 3.4, the types (α), (β), (γ) of 5.2; for p_{min} > 2 also from [B2] Proposition 5 (with Lemmas 17, 18) for S_L < ½, |I| ≥ 2, and Proposition 6 for the lower bounds; for p_{min} ≤ 2 (all p ≥ 2) the file uses only [B], with [B, Theorem 2(b)] for the lower bound. For (d) also [B, Section 6]. An error there would also concern this file. For m = 2, p ≥ 2 the only sets L that occur in the proof of (a) are {l} and those with |L| = 2. The identities between the exponents were also checked by a short program at random parameters. Not audited.

*Literature.* As in [B, Section 8] and [B2]. Lemmas 20, 21 are new as far as I know. I know of no earlier result on this question.

*Steps an auditor should attack first.*
1. 2.2: the choice of j(R) (for each l at most one j is bad); that all k ∈ I and all l ∈ L see each other in type (β); that the estimates of [B, 5.2] and [B2, 2.2] use the types only through "seeing" and, in (γ), through the distance of two probability vectors on the grid.
2. 3.1: h is defined with the family 𝓡 itself, as a supremum over all R_0 ∈ 𝓡; (3.4) holds for every R_0 ∈ 𝓡.
3. Lemma 20, Step 1: σ_i is additive and every point lies in at most h cubes of 𝓣; so a fall of c_i = Ξ/σ_i by the factor h^{−3} is possible only on a part of small Ξ-mass. Step 2: (3.6) is the estimate for one generation in the proof of [B, Lemma 3]; the exponents of c_i are 1/p_i, i ∈ I.
4. Step 3: the logic of the selection. R ∈ 𝓣 of the generation jY is good if some c_i has grown by 2h³ since the generation (j−1)Y and if there was no large fall before; then c_i(R) is at least twice as large as all earlier values, and so the family 𝓣_i must have a member between. The index i may depend on R and j; one i with many selected cubes is chosen at the end.
5. Step 4: random signs only in the places l_1 and i; the functions F_k, k ∈ I∖{i}, are maxima and need no packing. ‖(Σv_R²)^{1/2}‖_{X_i} ≤ C needs the doubling of c_i along 𝓣_i. The exponents of y_R add up to Σ_{k∈I}1/p_k = 1−S.
6. Lemma 21: the cubes of 𝓡_g(Q) are cubes of the generation g below some R_0 ∈ 𝓡_0(Q) in the sense of 3.1; the families for fixed g < G are k-spread, and the constant does not depend on g; the crude bound for h is needed only for the g ≥ G.
7. Proposition 7: for h > χ² no cube with small t_l, l ∈ L, and small t_i, i ∈ I_0, can exist in 𝓡, although h was produced by another part of the family: Lemma 20 uses only the number a, which is common to all cubes of 𝓡. S ≥ ½ is used for h^{S−1/2} ≥ χ^{2S−1}.
8. 4.2: every pair (I,L) of type (β) is covered. For |I| = 1 only Σt_l^{1/2}λ_R ≤ CN, l ∈ L, is used.
9. 4.3: the powers of χ in N_2, for S_k ≤ ½ and S_k ≥ ½.
