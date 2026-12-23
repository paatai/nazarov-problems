Curated by Paata Ivanisvili

# Separated bumps, second part: arbitrary growth functions, entropy bumps, bumps that depend on the averages

Target `separated-bumps` (extension of N020; written 22 December 2026, PT). **Status: checked only by its author (the recorder of N020). Not on the sheets. Needs a hostile audit and a blind reconstruction (`blind_statements_A2.md`).**

> **Credit (added 22 December, 01:00 PT; the first version of this file called all of it new, which was wrong).** M. Pavlov, *Entropy Packing and the Separated Orlicz Bump Conjecture* (Zenodo, version 1.0, public since 20 December 2026, unrefereed, DOI 10.5281/zenodo.25449018) proves the strong type part (a) of Corollary A′ for all Young functions, with a constant that is linear in the integral (his Theorem 1.2), **by the same main idea**: the Shannon entropy of the distribution of ⌊log₂u⌋ with respect to u dx on principal cubes. He has priority for this result and for this idea. This file was written before his preprint was known to its author (saved 00:23 PT, preprint opened 00:52 PT). The two proofs differ in the decomposition: he fixes level, rank and ratio class and restarts the alphabet; here the classes are formed by the size of u_Q^{p−1}v_Q, and the entropy enters only through the Carleson constant of the crossing cubes.
> **Not in his preprint:** part (b) (weak type; Conjecture 2 of Cruz-Uribe–Reznikov–Volberg), general nondecreasing Φ, the optimality of the constant (Section 4), Theorem B (entropy bumps, first power, p ≠ 2), Theorem C (Lerner's (6.4); it is also Conjecture 2.1 of R. Rahm, Anal. Math. 49 (2023), for p = q). For these parts no earlier proof was found (arXiv, OpenAlex, Zenodo, DataCite, web, 22 December 2026).

What it contains: the two points that the first version of the sheet N020 listed as "not settled here". (i) Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg (Adv. Math. 255 (2014)) for *arbitrary* Young functions; also in the form of Lerner (Proc. AMS 150 (2022), (6.3)). (ii) The dependence of the constants on Φ: linear in the integral, and this is optimal. In addition: separated entropy bumps with the first power of the penalty for all 1 < p < ∞ (Zhou, arXiv:2610.35949, Theorem 2.6, has p = 2), and Lerner's conjecture (6.4) on bumps ψ(⟨u⟩_Q).

## 0. Statements

u, v ≥ 0 locally integrable on R^n; Q denotes cubes; u_Q = ⟨u⟩_Q = |Q|^{−1}∫_Qu; u(E) = ∫_Eu; 1 < p < ∞, p′ = p/(p−1); ∞·0 = 0. T is a Calderón–Zygmund operator (bounded on L², Dini-continuous kernel). A *growth function* is any nondecreasing Φ: [0,∞) → [0,∞] with Φ(t) ≥ t for t ≥ 1. No convexity, no continuity, no doubling. ‖u‖_{Φ,Q} = inf{λ > 0 : ⟨Φ(u/λ)⟩_Q ≤ 1} (not a norm in general). (The normalization Φ(t) ≥ t is reached by Φ(ct) as soon as t/Φ(t) → 0.)

**Theorem A.** Let Φ_1, Φ_2 be growth functions, I_1 = ∫_1^∞(t/Φ_1(t))^{p−1}dt/t < ∞, I_2 = ∫_1^∞(t/Φ_2(t))^{p′−1}dt/t < ∞, K_1 = sup_Q‖u‖_{Φ_1,Q}^{p−1}⟨v⟩_Q, K_2 = sup_Q⟨u⟩_Q‖v‖_{Φ_2,Q}^{p′−1}. Then for bounded f with compact support
 (a) ‖T(fu)‖_{L^p(v)} ≤ C[((1+I_1)K_1)^{1/p} + ((1+I_2)K_2)^{1/p′}] ‖f‖_{L^p(u)};
 (b) λ^p v{|T(fu)| > λ} ≤ C((1+I_2)K_2)^{p−1}∫|f|^pu for all λ > 0.
C depends only on n, p, T.

**Corollary A′.** Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg are true for all Young functions.
*Proof.* Let B be a Young function with complementary function B̄ ∈ B_p, that is ∫^∞B̄(s)s^{−p−1}ds < ∞. In the present notation (u here = v^{1−p′} there, v here = u there) the bump of the first condition is ‖u^{1/p′}‖_{B,Q}^p⟨v⟩_Q = ‖u‖_{Φ_1,Q}^{p−1}⟨v⟩_Q with Φ_1(t) = B(t^{1/p′}). Put b(τ) = B(τ)/τ, nondecreasing. If b(τ) < s, then B̄(2s) ≥ 2sτ − B(τ) ≥ sτ. So |{τ : b(τ) < s}| ≤ B̄(2s)/s, and ∫_{τ_0}^∞b^{−(p−1)}dτ = (p−1)∫_{b(τ_0)}^∞s^{−p}|{τ > τ_0 : b(τ) < s}|ds ≤ (p−1)∫_{b(τ_0)}^∞B̄(2s)s^{−p−1}ds < ∞. With t = τ^{p′}, ∫^∞(t/Φ_1(t))^{p−1}dt/t = p′∫^∞(τ/B(τ))^{p−1}dτ < ∞; since b is nondecreasing and Φ_1(t)/t^{1/p′} = b(t^{1/p′}), also t/Φ_1(t) → 0, and Φ_1(ct) is a growth function for a suitable c. The second condition is the same with p′ and v. ∎

**Theorem B (entropy bumps, first power).** Let ρ_Q(u) = 1 + u(Q)^{−1}∫_Qu log⁺(u/u_Q) (comparable with ‖u‖_{L log L,Q}/u_Q and with ⟨M(u1_Q)⟩_Q/u_Q). Let α: [1,∞) → (0,∞), tα(t) nondecreasing, C_α = 1/α(1) + ∫_1^∞dt/(tα(t)) < ∞. If L_1 = sup_Q u_Q^{p−1}v_Q ρ_Q(u)α(ρ_Q(u)) < ∞ and L_2 = sup_Q v_Q^{p′−1}u_Q ρ_Q(v)α(ρ_Q(v)) < ∞, then ‖T(fu)‖_{L^p(v)} ≤ C[(C_αL_1)^{1/p} + (C_αL_2)^{1/p′}]‖f‖_{L^p(u)}; L_2 < ∞ alone gives the weak type (p,p) bound.

**Theorem C (bumps by the averages; conjecture (6.4) of Lerner).** Let ψ: (0,∞) → (0,∞) be nonincreasing on (0,1), nondecreasing on (1,∞), inf ψ > 0, D_ψ = 1/inf ψ + ∫_0^∞dt/(tψ(t)) < ∞. If L_1 = sup_Q u_Q^{p−1}v_Qψ(u_Q) < ∞ and L_2 = sup_Q v_Q^{p′−1}u_Qψ(v_Q) < ∞, then ‖T(fu)‖_{L^p(v)} ≤ C[(D_ψL_1)^{1/p} + (D_ψL_2)^{1/p′}]‖f‖_{L^p(u)}; L_2 < ∞ alone gives the weak type (p,p) bound.

All follow from one principle.

## 1. The principle

𝒟 is a dyadic lattice, S ⊂ 𝒟 a finite family with
 (S) for every Q ∈ S the cubes of S strictly inside Q cover at most half of Q.
R ∈ 𝒟 is fixed; S_R = {Q ∈ S : Q ⊂ R, u(Q)v(Q) > 0}; i(Q) = ⌊log₂u_Q⌋.

**Proposition 1.** For Q ∈ S_R let κ_Q ≥ 1 be numbers with
 (1) u_Q^{p−1}v_Q ≤ κ_Q^{−(p−1)},
and let r(Q) = ⌊log₂κ_Q⌋ ≥ 0. Suppose that there are a countable set Λ, a measurable map h: R → Λ (the *label* of a point), sets W(i,r) ⊂ Λ (i ∈ Z, r = 0,1,2,…) and a number P ≥ 1 such that
 (A) u({x ∈ Q : h(x) ∉ W(i(Q),r(Q))}) ≤ u(Q)/8 for all Q ∈ S_R;
 (B) Σ_{r≥0}2^{−(p−1)r}·#{i ∈ Z : λ ∈ W(i,r)} ≤ P for every λ ∈ Λ;
 (C) #W(i,r) ≤ P2^{(p−1)r} for all i, r.
Then ∫_R(Σ_{Q∈S_R}u_Q1_Q)^p v dx ≤ C_p P u(R).

*Meaning.* If κ_Q ≈ 2^r and u_Q ≈ 2^i, then most of the mass u(Q) sits at points with labels in a small set W(i,r). In Theorem A the label is the height log₂u(x).

### Proof
**Step 1 (principal cubes).** 𝓕 ⊂ S_R: the maximal cubes of S_R, and with each F ∈ 𝓕 the maximal Q ∈ S_R with Q ⊊ F, u_Q > 2u_F. π(Q) = smallest cube of 𝓕 containing Q. Then u_Q ≤ 2u_{π(Q)}, and F′ ⊊ F in 𝓕 gives u_{F′} > 2u_F, so i(F′) ≥ i(F)+1. Hence
 (2) for each x the numbers i(F), x ∈ F ∈ 𝓕, are distinct.
For Q ∈ S_R, F = π(Q), let j(Q) = i(F) − i(Q) ≥ −1. Then
 (3) 2^{−j−1}u_F < u_Q < 2^{1−j}u_F.
Let a_Q = (u_Q^{p−1}v_Q)^{1/(p−1)}. By (1)
 (4) a_Q ≤ 1/κ_Q ≤ 1, u_Q^pv(Q) = a_Q^{p−1}u(Q), v_Q = (a_Q/u_Q)^{p−1}.
Let l(Q) ≥ 0 be the integer with 2^{−l−1} < a_Q ≤ 2^{−l}. By (4), 2^{−l−1} < 2^{−r(Q)}, so
 (5) r(Q) ≤ l(Q).

**Step 2 (one class).** For 𝒞 ⊂ S_R and F ∈ 𝓕 let 𝒞_F = {Q ∈ 𝒞 : π(Q) = F}, max𝒞_F its maximal cubes, E(𝒞) = Σ_FΣ_{Q∈max𝒞_F}u_Q^pv(Q).
 *Lemma 2.* If j is constant on 𝒞 and l is constant on each 𝒞_F, then ∫(Σ_{Q∈𝒞}u_Q1_Q)^pv ≤ C_pE(𝒞).
 *Proof.* N_F = Σ_{Q∈𝒞_F}1_Q. At a point x let F_0 ⊋ … ⊋ F_m be the cubes F with N_F(x) ≥ 1, δ_i = 2^{−(m−i)/2}. As u_{F_i} ≤ δ_i²u_{F_m}, we have u_{F_i}N_{F_i} ≤ δ_i(u_{F_m} + u_{F_i}N_{F_i}²) (distinguish N_{F_i} ≤ 1/δ_i and > 1/δ_i). By Hölder and N_{F_m} ≥ 1, (Σ_Fu_FN_F)^p ≤ C_pΣ_Fu_F^pN_F^{2p}. On 𝒞_F the number u_Q varies by a factor < 2 (i(Q) is constant), a_Q by < 2, so v_Q by < 4^{p−1}. By (S) the cubes of 𝒞_F of generation q inside a maximal cube Q_0 ∈ max𝒞_F cover at most 2^{1−q}|Q_0|; so v{N_F ≥ q} ≤ 4^{p−1}2^{1−q}Σ_{max𝒞_F}v(Q) and ∫N_F^{2p}v ≤ C_pΣ_{max𝒞_F}v(Q). By (3), Σ_𝒞u_Q1_Q ≤ 2^{1−j}Σ_Fu_FN_F and 2^{1−j}u_F < 4u_Q on 𝒞_F. ∎

**Step 3 (rich cubes).** Let δ = 1/32. F ∈ 𝓕 is (j,r)-*rich* if u({x ∈ F : h(x) ∈ W(i(F)−j,r)}) ≥ δu(F). Let r_*(F,j) = min{r ≥ 0 : F is (j,r)-rich} (∞ if there is none). For every j
 (6) Σ_{F∈𝓕}2^{−(p−1)r_*(F,j)}u(F) ≤ 32P u(R),
since the left side is at most δ^{−1}∫_RΣ_{r≥0}2^{−(p−1)r}#{F ∈ 𝓕 : x ∈ F, h(x) ∈ W(i(F)−j,r)}u(x)dx, and by (2) and (B) the integrand is at most Pu(x). By (A), F is (0,r(F))-rich. So r_*(F,0) ≤ r(F), and
 (7) Σ_{F∈𝓕}κ_F^{−(p−1)}u(F) ≤ 32P u(R).

**Step 4 (classes).** For j ≥ −1 put
 𝓡_{j,s} = {Q ∈ S_R : j(Q) = j, l(Q) = r_*(π(Q),j)+s}, s ≥ 0 (regular),
 𝓧_{j,l} = {Q ∈ S_R : j(Q) = j, l(Q) = l < r_*(π(Q),j)}, l ≥ 0 (crossing).
They form a partition of S_R, and Lemma 2 applies to each of them.
 *Regular.* By (4), (3) and (6), E(𝓡_{j,s}) ≤ Σ_F2^{−(p−1)(r_*(F,j)+s)}Σ_{max}u_Q|Q| ≤ 2^{1−j−(p−1)s}Σ_F2^{−(p−1)r_*(F,j)}u(F) ≤ C2^{−j−(p−1)s}Pu(R).
 *Crossing, first bound.* By (3), (4), (7), E(𝓧_{j,l}) ≤ Σ_F(2^{1−j}u_F)^pv(F) = 2^{(1−j)p}Σ_Fa_F^{p−1}u(F) ≤ C_p2^{−jp}Pu(R).
 *Crossing, second bound.* Let 𝒢 be the union of the sets max(𝓧_{j,l})_F, F ∈ 𝓕.
 *Lemma 3.* Σ_{Q∈𝒢}u(Q) ≤ C_p(l+1+log P)u(R).
 With a_Q ≤ 2^{−l} this gives E(𝓧_{j,l}) ≤ C_p2^{−(p−1)l}(l+1+log P)u(R).
 The geometric mean of the two bounds is ≤ C_p2^{−jp/2−(p−1)l/2}(l+1)^{1/2}P u(R), because P(l+1+log P) ≤ (l+1)P².

**Step 5 (summation).** By Minkowski's inequality in L^p(v) and Lemma 2, ‖Σ_{S_R}u_Q1_Q‖_{L^p(v)} ≤ C_p(Pu(R))^{1/p}[Σ_{j≥−1,s≥0}2^{−(j+(p−1)s)/p} + Σ_{j≥−1,l≥0}2^{−j/2−(p−1)l/(2p)}(l+1)^{1/(2p)}] ≤ C_p(Pu(R))^{1/p}. ∎

### Proof of Lemma 3
Fix j, l. For Q ∈ 𝒢 write W_Q = W(i(Q),r(Q)); for a set V ⊂ Λ and a set E with 0 < u(E) < ∞ let f_V(E) = u({x ∈ E : h(x) ∈ V})/u(E). We have:
 (P1) f_{W_Q}(Q) ≥ 7/8, by (A).
 (P2) f_{W_Q}(π(Q)) < δ: with F = π(Q) we have W_Q = W(i(F)−j,r(Q)), and r(Q) ≤ l(Q) = l < r_*(F,j) by (5), so F is not (j,r(Q))-rich.
 (P3) 1 ≤ #W_Q ≤ P2^{(p−1)l}, by (P1), (C) and (5).
 (P4) If Q′ ⊊ Q are in 𝒢, then π(Q′) ⊊ Q. Indeed F′ = π(Q′) ⊂ π(Q) = F. If F′ = F, then Q, Q′ are two maximal cubes of the same set (𝓧_{j,l})_F, one inside the other, impossible. If F′ is not strictly inside Q, then Q ⊂ F′ ⊊ F, against F = π(Q).
Let M be the largest of the numbers u(Q_0)^{−1}Σ_{Q∈𝒢,Q⊂Q_0}u(Q), Q_0 ∈ 𝒢; it is finite. Fix Q_0 and put V = W_{Q_0}, N = #V.

*Bad cubes.* Let ℬ be the set of maximal cubes B ∈ 𝒢, B ⊊ Q_0, with f_V(B) ≤ 3/4. By (P1) for Q_0, Σ_ℬu(B) ≤ 4u({x ∈ Q_0 : h(x) ∉ V}) ≤ u(Q_0)/2. The cubes of 𝒢 inside cubes of ℬ contribute at most MΣ_ℬu(B) ≤ Mu(Q_0)/2.

*Good cubes.* Let 𝒢′ be the set of all Q ∈ 𝒢, Q ⊊ Q_0, that lie in no cube of ℬ. For Q ∈ 𝒢′ we have f_V(Q) > 3/4, so with (P1)
 (8) f_{V∩W_Q}(Q) > 5/8, while f_{V∩W_Q}(π(Q)) < δ by (P2).
Consider the label with values in V ∪ {*}, where all labels outside V are replaced by *. For a measurable E ⊂ Q_0 with u(E) > 0 let μ_E be its distribution under u dx/u(E), a probability on N+1 points, and H(E) its Shannon entropy (natural logarithm), 0 ≤ H(E) ≤ log(N+1). If P is partitioned up to a u-null set into sets P_1, P_2, … of positive u-measure, then
 (9) u(P)H(P) − Σ_iu(P_i)H(P_i) = Σ_iu(P_i)D(μ_{P_i}‖μ_P) ≥ 0, D = relative entropy.
Let 𝒫 = {Q_0} ∪ 𝒢′ ∪ {π(Q) : Q ∈ 𝒢′}; by (P4) all its members lie in Q_0. Partition every P ∈ 𝒫 into the maximal members of 𝒫 strictly inside P and the remainder; sum (9) over P ∈ 𝒫. Every member of 𝒫 except Q_0 occurs exactly once as a part, so the sum telescopes and is at most u(Q_0)H(Q_0) ≤ u(Q_0)log(N+1). On the other hand, let Q ∈ 𝒢′, F = π(Q). Then Q ≠ F: otherwise Q ∈ 𝓕 and j = 0, r_*(F,0) ≤ r(F) ≤ l, not crossing. And Q is one of the parts of F: if Q ⊊ P ⊊ F with P ∈ 𝒫, then P is no π(Q″) (since π(Q) = F and π(Q″) ∈ 𝓕), and P ∉ 𝒢 by (P4). By (8), and since relative entropy decreases when the label is replaced by the indicator of V∩W_Q,
 D(μ_Q‖μ_F) ≥ d(5/8‖δ′) with δ′ = f_{V∩W_Q}(F) < δ, d(a‖b) = a log(a/b) + (1−a)log((1−a)/(1−b)),
and for b < 1/2 < a, d(a‖b) ≥ d(1/2‖b) = ½log(1/(4b(1−b))) ≥ ½log(1/(4b)). With b < 1/32 this is > ½log 8 > 1. Hence Σ_{Q∈𝒢′}u(Q) ≤ u(Q_0)log(N+1).

Together, M ≤ 1 + M/2 + log(N+1), so M ≤ 2 + 2log(N+1) ≤ C_p(l+1+log P) by (P3). The maximal cubes of 𝒢 are disjoint, so Σ_𝒢u(Q) ≤ Mu(R). ∎

## 2. Proofs of the testing inequalities
By (S) and Section 3 below, it suffices to prove for finite S with (S) and all R ∈ 𝒟:
 (T) ∫_R(Σ_{Q∈S,Q⊂R}u_Q1_Q)^pv ≤ C_p·X·u(R), X = (1+I_1)K_1, C_αL_1, D_ψL_1, respectively
(cubes with u(Q)v(Q) = 0 contribute nothing).

**2.1 Theorem A.** Write Φ, I, K for Φ_1, I_1, K_1. We may assume that Φ is left-continuous (this does not change ‖·‖_{Φ,Q}), 0 < K < ∞. For Q ∈ S_R let λ_Q = ‖u‖_{Φ,Q}; it is finite, since v(Q) > 0, and positive; ⟨Φ(u/λ_Q)⟩_Q ≤ 1. As s ≤ 1+Φ(s) for all s ≥ 0, u_Q ≤ 2λ_Q. Put κ_Q = 2λ_Q/u_Q ≥ 1; (1) holds for v/(2^{p−1}K) in place of v. Let g(s) = s/Φ(s) (∞ if Φ(s) = 0 < s). Then g(s′) ≥ (s′/s)g(s) for 0 < s′ ≤ s, and g ≤ 1 on [1,∞).
 *Labels:* h(x) = ⌊log₂u(x)⌋ ∈ Z where u(x) > 0. *Sets:* W(i,r) = {h ∈ Z : h−i−r−1 ∈ 𝒩_r}, 𝒩_r = {n ∈ Z : n ≥ −r−5, g(2^n) ≥ 2^{−r−7}}.
 (A): Let i = i(Q), r = r(Q). The set where g(u/λ_Q) < u_Q/(16λ_Q) has u-mass ∫(u/λ_Q)λ_Q = λ_Q∫g(u/λ_Q)Φ(u/λ_Q) ≤ (u_Q/16)|Q| = u(Q)/16; the set where u < u_Q/16 has mass ≤ u(Q)/16. At the other points of Q with u > 0 put s = u(x)/λ_Q, n = h(x)−i−r−1. Since λ_Q = κ_Qu_Q/2 ∈ [2^{i+r−1},2^{i+r+1}), we have s/8 < 2^n < s; so g(2^n) ≥ g(s)/8 ≥ u_Q/(128λ_Q) = 1/(64κ_Q) > 2^{−r−7}. And u(x) ≥ 2^{i−4}, so h ≥ i−4 and n ≥ −r−5.
 (B), (C): #W(i,r) = #𝒩_r = #{i : h ∈ W(i,r)}. In 𝒩_r there are at most r+6 numbers n ≤ 0. For n ≥ 1 we sum 2^{−(p−1)r} over the r ≥ 0 with 2^{−r} ≤ 2^7g(2^n) and get ≤ C_pg(2^n)^{p−1} ≤ C_p∫_{2^{n−1}}^{2^n}g^{p−1}dt/t. So Σ_r2^{−(p−1)r}#𝒩_r ≤ C_p(1+I). Take P = C_p(1+I). ∎

**2.2 Theorem B.** β(t) = tα(t)/α(1), nondecreasing, β(1) = 1. Put ρ_Q = ρ_Q(u), κ_Q = β(ρ_Q)^{1/(p−1)} ≥ 1; (1) holds for vα(1)/L_1. Let t_r = sup{t ≥ 1 : β(t) < 2^{(p−1)(r+1)}} < ∞. If r(Q) = r, then ρ_Q ≤ t_r.
 Labels as in 2.1, W(i,r) = {h ∈ Z : i−4 ≤ h ≤ i+1+24t_r}. (A): the set where u < u_Q/16 has mass ≤ u(Q)/16, the set where log(u/u_Q) > 16ρ_Q has mass ≤ (ρ_Q−1)u(Q)/(16ρ_Q) ≤ u(Q)/16; elsewhere 2^{i−4} ≤ u ≤ e^{16t_r}2^{i+1}, and 16/log 2 < 24.
 (B), (C): #W(i,r) and #{i : h ∈ W(i,r)} are ≤ 30t_r. Σ_r2^{−(p−1)r}t_r ≤ C_p(1+∫_1^∞dt/β): group the r by 2^k ≤ t_r < 2^{k+1}, k ≥ 0, and let r_k be the smallest r in the group; the group contributes ≤ C_p2^k2^{−(p−1)r_k}; for k ≥ 1, β(t) < 2^{(p−1)(r_k+1)} for all t < 2^k, so 2^k2^{−(p−1)r_k} ≤ C_p∫_{2^{k−1}}^{2^k}dt/β. Hence P = C_p(1+α(1)∫_1^∞dt/(tα(t))) = C_pα(1)C_α, and (T) follows with P·L_1/α(1). ∎

**2.3 Theorem C.** Normalize inf ψ = 1. κ_Q = ψ(u_Q)^{1/(p−1)}; (1) holds for v/L_1. Λ = {0}, h = 0, W(i,r) = {0} if there is t ∈ [2^i,2^{i+1}) with 2^{(p−1)r} ≤ ψ(t) < 2^{(p−1)(r+1)}, otherwise ∅. (A), (C) are clear. (B): for fixed i the sum over r is ≤ C_pm_i, m_i = sup_{[2^i,2^{i+1})}1/ψ; m_i ≤ 1, and by monotonicity m_i ≤ (log 2)^{−1}∫_{2^{i−1}}^{2^i}dt/(tψ) for i ≥ 1, m_i ≤ (log 2)^{−1}∫_{2^{i+1}}^{2^{i+2}}dt/(tψ) for i ≤ −2. So P = C_p(1+∫_0^∞dt/(tψ)). ∎
(Here there are no crossing cubes: every F is rich.)

## 3. From (T) to T
As in Sections 7 and 8 of `constructor_A.md` and Sections 3 and 4 of `blind_reconstruction_A.md`: Lerner's sparse domination; three lattice theorem; a Λ-Carleson family is a union of m families with Carleson constant 1+(Λ−1)/m ≤ 3/2 (Lerner–Nazarov, Lemma 6.6), and Carleson constant 3/2 is (S); testing theorems of Lacey–Sawyer–Uriarte-Tuero for p = q: (T) and (T) with (p′,v,u) give the strong type with constant C(X_1^{1/p}+X_2^{1/p′}); the second one alone gives the weak type with constant CX_2^{1/p′}.

## 4. The dependence on the integral is optimal
Let Φ = Φ_1 be a growth function with Φ(1) = 1 and Φ(t)/t^θ nondecreasing for some θ ∈ (0,1] (after normalization: all Young functions, θ = 1, and all functions of Corollary A′, θ = 1/p′). Let Φ^{−1}(y) = sup{t : Φ(t) ≤ y}, y ≥ 1. Then 1 ≤ Φ^{−1}(y) ≤ y, Φ^{−1}(1) = 1, and Φ^{−1}(4y) ≤ 4^{1/θ}Φ^{−1}(y). For m ≥ 1 let Q_k = [0,2^{−k}), u = 2^m1_{Q_m}, β_k = (2^{−m}Φ^{−1}(2^{m−k}))^{p−1} for 0 ≤ k ≤ m (nonincreasing in k), v = β_k on Q_k∖Q_{k+1} (0 ≤ k < m), v = β_m on Q_m, v = 0 elsewhere. If |I ∩ Q_m| > 0, then ‖u‖_{Φ,I} = 2^m/Φ^{−1}(|I|/|I ∩ Q_m|).

*K_1 ≤ C(p,θ).* Let |I ∩ Q_m| > 0. (1) |I| ≤ 2^{−m}: I ∩ [0,1) ⊂ Q_{m−1}, v ≤ β_{m−1} ≤ 2^{(1−m)(p−1)}, ‖u‖_{Φ,I} ≤ 2^m. (2) 2^{−k−1} < |I| ≤ 2^{−k}, 0 ≤ k < m: I ∩ [0,1) ⊂ Q_{max(k−1,0)}, so v ≤ (2^{−m}Φ^{−1}(2^{m−k+1}))^{p−1} on I, and ‖u‖_{Φ,I} ≤ 2^m/Φ^{−1}(2^{m−k−1}); the product is ≤ 4^{(p−1)/θ}. (3) |I| > 1: ⟨v⟩_I ≤ β_0, ‖u‖_{Φ,I} ≤ 2^m/Φ^{−1}(2^m); the product is ≤ 1.

*K_2 ≤ C(p,Φ_2)* for every growth function Φ_2 with c_2 = sup{t : Φ_2(t) ≤ 1} > 0: ‖v‖_{Φ_2,I} ≤ ‖v‖_{L^∞(I)}/c_2. In the three cases ⟨u⟩_I is at most 2^m, 2^{k+1}, 1, and ‖v‖_{L^∞(I)}^{p′−1} is at most 2^{1−m}, 2^{−m}Φ^{−1}(2^{m−k+1}) ≤ 2^{1−k}, 2^{−m}Φ^{−1}(2^m) ≤ 1.

*Lower bound.* For the Hilbert transform H, |Hu(x)| ≥ 1/(πx) > 2^k/π on Q_k∖Q_{k+1}, k ≤ m−1 (x ≠ 2^{−m}). So ∫|Hu|^pv ≥ c_pΣ_{k<m}2^{k(p−1)}β_k = c_pΣ_{q=1}^m(2^{−q}t_q)^{p−1}, t_q = Φ^{−1}(2^q). As Φ > 2^{q−1} on (t_{q−1},∞), ∫_{t_{q−1}}^{t_q}(t/Φ)^{p−1}dt/t ≤ C_p(2^{−q}t_q)^{p−1}. Hence, with t_0 = 1, ∫|Hu|^pv ≥ c_p(1+∫_1^{t_m}(t/Φ(t))^{p−1}dt/t), while ∫u = 1.

So, with f = 1_{Q_m}: the best constant in (a) has p-th power ≥ c_p(1+∫_1^{t_m}(t/Φ_1)^{p−1}dt/t), and K_1 ≤ C(p,θ), K_2 ≤ C(p,Φ_2) for all m. Therefore I_1 < ∞ is necessary, and the factor (1+I_1)^{1/p} has the right order. By duality the same is true for I_2, in (a) and in (b): if W is the weak type constant and u, v change their roles in the example, then |∫fuHv| = |∫H(fu)v| ≤ p′W‖f‖_{L^p(u)}(∫v)^{1/p′}, so ‖Hv‖_{L^{p′}(u)} ≤ p′W.

*Consistency check.* Let w ∈ A_p, σ = w^{1−p′}, u = σ, v = w, Φ_1(t) = t^{1+ε}, Φ_2(t) = t^{1+ε′} with ε = c/[σ]_{A_∞}, ε′ = c/[w]_{A_∞}. By the reverse Hölder inequality K_1 ≤ C[w]_{A_p}, K_2 ≤ C[w]_{A_p}^{p′−1}, and I_1 ≈ [σ]_{A_∞}, I_2 ≈ [w]_{A_∞}. Theorem A gives ‖T‖_{L^p(w)} ≤ C[w]_{A_p}^{1/p}([σ]_{A_∞}^{1/p}+[w]_{A_∞}^{1/p′}): the sharp mixed bound (Hytönen–Pérez for p = 2, Hytönen–Lacey).

## 5. Where the argument differs from the first part
For convex Φ (more generally, if Φ(t)/t is comparable with a nondecreasing function) the ratio κ_Q has a superadditive version, and Lemma 3 holds with an absolute constant ("no return", sheet N020, Step 5). For general Φ this fails: κ can fall and rise again along nested cubes that carry the same mass. But for this the mass must change its heights, and every crossing gives a fixed amount of information about the height; the information that is available is at most log#W(i,r) ≲ r. For the quotient of K. Li (Wu's counterexample, arXiv:2612.24322) property (A) fails: a small part of the mass can make this quotient small.

## 6. Numerical evidence and proposed text for the sheet

*Evidence* (`code_A2/`, results in `code_A2/results.txt`; no part of a proof). `check_label_principle.py`: true ‖·‖_{Φ,Q} for staircase functions Φ (Φ(t)/t far from monotone), random trees, worst admissible v; (A), (6) and the partition into classes are asserted. No crossing cubes occur there, because the constants 2^{−7}, 1/32 are generous. `crossing_test.py`: prescribed label sets with (B), (C), κ_Q defined by (A); crossing cubes occur (about 0.3 %), no violation of Lemma 3. Nested crossing cubes are rare in random trees. The order of the bound in Lemma 3 is right: if every crossing cube takes 1/1000 of the mass of its principal cube and one label set out of 1000, then G generations of crossing cubes with total mass ≈ G·u(R) need 1000^G labels.

*Only if both checks of this file are positive*, change on the sheet N020 (with the credit to Pavlov given above):
- in the theorem: "let Φ_1, Φ_2: [0,∞) → [0,∞] be nondecreasing with (I)" (no convexity; ‖·‖_{Φ,Q} by the same formula), and the bound with (1+I_i)K_i after the normalization Φ_i(t) ≥ t for t ≥ 1;
- under "What remains open": delete (i) and (ii). Text: "Conjectures 1 and 2 of [CURV] are true for all Young functions. The constant is C(n,p,T)·((1+I_1)K_1)^{1/p} + …, and the dependence on I_1, I_2 is optimal."
- in the remark on earlier proofs: "For general Φ the supermartingale property fails; it is replaced by an entropy estimate."

## 7. Errata after the audit (22 December 2026, 03:05 PT)
Hostile audit `audit_hostile_A2.md` (02:13 PT): VALID WITH FIXES, no gap, no proof changed. The text above is the audited version; these corrections belong to it.

*Mathematics and conventions.*
- **M1** (Section 0). In all suprema the cubes with u(Q)v(Q) = 0 are omitted. ρ_Q(u) = ∞ is possible; then ρ_Qα(ρ_Q) = ∞ (tα(t) → ∞, because C_α < ∞).
- **M2** (2.1). After the passage to the left-continuous version Φ(t) ≥ t holds for t > 1 only. So g ≤ 1 on (1,∞). Nothing else changes.
- **M3** (Section 4, normalization). A dilation alone does not give Φ(1) = 1 together with Φ(t) ≥ t. Correct: choose c ≥ 1 with Φ(c) < ∞ and replace Φ(t) by Φ*(t) = max{Φ(ct)/Φ(c), t}. For a growth function Φ(ct)/Φ(c) ≤ Φ*(t) ≤ Φ(ct)/c on [1,∞), so both integrals converge or both diverge; and ‖u‖_{Φ,Q} ≤ c^{−1}Φ(c)^{1/θ}‖u‖_{Φ*,Q}, because Φ(A^{−1/θ}s) ≤ A^{−1}Φ(s) with A = Φ(c). (Written out in `paper/separated-bumps`, end of Section 5.)
- **M4** (Section 4). The example is for n = 1 and the Hilbert transform. "I_1 < ∞ is necessary" means: necessary for a bound that depends only on K_1 and K_2.
- **M5** (Section 5). The sentence "κ can fall and rise again along nested cubes that carry the same mass. But for this the mass must change its heights" is false (u = H1_E, Φ constant on long intervals). Correct: what matters is κ at a fixed level relative to the principal cube. W(i,r) depends only on i and r; so the label must have different distributions on a crossing cube Q and on π(Q), and this gives a fixed amount of information about the label. The sentence is not used in any proof.

*Credit.*
- **C1.** Conjecture 2 for Young functions (Theorem A(b)) also follows from Pavlov's Theorem 1.2, applied to (w,σ,p′,A), and Theorem 1.8 of Lacey–Sawyer–Uriarte-Tuero. He does not state it.
- **C2.** Pavlov's proof covers nondecreasing Φ as well, after changes of constants. The general form is new only in form.
- **C3.** Theorem B: X. Cen, arXiv:2611.22097v1 (17 November 2026, unrefereed), Lemma 2.3, has the testing inequality for all p if α is constant on [1,H] and ρ_Q ≤ H, with the factor 1+log H. For p = 2: Zhou. All α with C_α < ∞ and p ≠ 2: no earlier proof found.
- **C4.** Theorem C is Lerner's conjecture (6.4), and the case α = 0 of Conjecture 2.1 of Rahm, which is formulated for fractional sparse operators T_{α,S}, 0 ≤ α < d. For 0 < α < d that conjecture is false (R2 in the audit; a simpler version with complete proof in `paper/separated-bumps`, Section 7.3).
- **C5.** The example of Section 4 is a truncated version of the one of Treil and Volberg (arXiv:1408.0385, Section 9 and Remark 9.2). New are the quantitative form and functions Φ that are not equivalent to convex ones.
- **C6.** The last sentence of the credit box should read: "The example of Section 4 is due to Treil and Volberg. For Theorem B with p ≠ 2 and all α with C_α < ∞, and for Theorem C, no earlier proof was found."

*Status after both checks (03:40 PT).* The line "checked only by its author" at the head is out of date. Hostile audit: VALID WITH FIXES (above). Blind reconstruction (`blind_reconstruction_A2.md`): Theorems A (a), (b), Corollary A′, Theorems B and C VALID, no correction, with a different proof. Section 4 (optimality) was not among the statements of the blind reconstruction; it has one independent check.
