Curated by Paata Ivanisvili

# Blind reconstruction A, target lpp-weights-2: number of maximal directed paths for laws with an atom

**Verdict: PROVED, level 1 (no hints).** The claim is true as stated, "if" and "only if", for (T1) and for (T2).
31 December 2026, started 06:02 PT, finished 06:09 PT. Opened: `blind_statements_A.md` (md5 dde4ec8a…) and `paper/lpp-weights/main.tex` (repository, "[P]" below). No other file of this folder, no search, no hints. Used from the statement: (M), (M′), Proposition B. Used from [P]: Lemma 2.1(a) (chain bound; it is on indicators, so it holds for every law) and the fact on turns in Lemma 2.8(a). Everything else that [P] states for purely atomic laws is proved again here for general laws.

**Idea.** The value at which ties are made and the level to which the path is raised need not be the same. *Tie value:* any atom θ. *Raising level:* a number b near the top of the support, not an atom. If θ is low, the path loses weight at the turn where the tie is made; this loss is bounded, and it is paid by raising the path to values ≥ b in a window before and a window after the turn. "Set to an atom" is replaced by resampling; the map principle holds for such random maps.

*Notation* as in [P]: n = ‖x‖, paths π = (π_0,…,π_n) from 0 to x with ‖π_k‖ = k; Π(ω) = Π_max^{(x)}; turn y = π_k with partner y* = π_{k−1}+π_{k+1}−π_k; bif(π,ω) = turns with ω_y = ω_{y*}; an excursion of π′ from π is E = π′(z_0,z_1), z_0, z_1 ∈ π, E ≠ ∅, E∩π = ∅, and P = π(z_0,z_1) is the corresponding piece, |E| = |P|, on the same levels. If π is maximal in ω, then W_E ≤ W_P. W is the weight in ω, W′ that in ω′.

## 1. "Only if"
If E e^{tω_0^+} = ∞ for all t > 0, then (T1) and (T2) fail by Proposition B. Let ν have no atom. Two different paths π, π′ with the same number of sites have different sets of sites, so there is z ∈ π∖π′, and W_π−W_{π′} = ω_z+(a function of the other weights). Given the other weights, this is 0 with probability 0. So almost surely |Π_max^{(n)}| = 1 for all n and |Π_max^{(x)}| = 1 for all x. Hence P(|Π_max| ≤ 2^{δn}) = 1, and (T1) fails; (T2) fails for β = 1/4, with x = (k,k,0,…,0) ∈ C_{1/4}, k → ∞.

From now on ν is non-degenerate, has an atom, E|ω_0| < ∞ and E e^{t_0ω_0^+} < ∞. So (M) and (M′) hold.

## 2. The map principle for general laws
V is a finite set of sites, P = ν^{⊗V} on ℝ^V. An *operation* with the constant C ≥ 1 is a Markov kernel q on ℝ with ∫ν(du)q(u,·) ≤ Cν. We use:
- *keep:* u ↦ u, C = 1;
- *Set_θ,* θ an atom: u ↦ θ. ∫ν(du)δ_θ = δ_θ ≤ ν({θ})^{−1}ν;
- *Raise_b,* if ν([b,∞)) > 0: u ↦ u if u ≥ b; if u < b, a random value with the law ν_b := ν(·|[b,∞)). The integral is ν|_{[b,∞)}+ν((−∞,b))ν_b = ν_b ≤ ν([b,∞))^{−1}ν;
- *Lower_a,* if ν((−∞,a]) > 0: u ↦ u if u ≤ a; if u > a, a random value with the law ν(·|(−∞,a]). In the same way C = ν((−∞,a])^{−1}.

**Lemma 1.** *Let 𝓔, 𝓔′ ⊂ ℝ^V be Borel sets, 𝓕 a finite set, and for ω ∈ 𝓔 let S(ω) ⊂ 𝓕 be non-empty, with {ω ∈ 𝓔 : F ∈ S(ω)} Borel. For F ∈ 𝓕 let Q_F = ⊗_z q_z^F be a product of operations whose constants have a product ≤ 1/ε. For ω ∈ 𝓔, F ∈ S(ω) let Q_F(ω,·) be carried by a set A_F(ω) ⊂ 𝓔′ ("admissible configurations"), with {(ω,ω′) : ω′ ∈ A_F(ω)} Borel. Let T(ω′) = {F : there is ω ∈ 𝓔 with F ∈ S(ω), ω′ ∈ A_F(ω)}. If |T(ω′)| ≤ N for all ω′, then P(𝓔) ≤ N P(𝓔′)/(ε inf_𝓔|S|).*
*Proof.* By Fubini PQ_F = ⊗_z∫ν(du)q_z^F(u,·) ≤ ε^{−1}P. The set B_F = {ω′ : F ∈ T(ω′)} is the projection of a Borel set, so it is analytic and measurable for the completion of P. For ω ∈ 𝓔 and F ∈ S(ω) we have A_F(ω) ⊂ B_F∩𝓔′. So
P(𝓔) inf|S| ≤ Σ_F∫1{ω ∈ 𝓔, F ∈ S(ω)}Q_F(ω,A_F(ω))P(dω) ≤ Σ_F(PQ_F)(B_F∩𝓔′) ≤ ε^{−1}Σ_F P(B_F∩𝓔′) = ε^{−1}E[|T(ω′)|1_{𝓔′}] ≤ ε^{−1}N P(𝓔′). ∎

*Local maps.* Let 𝓕 consist of pairs F = (π,S), S a set of turns of π, and let F ∈ S(ω) imply π ∈ Π(ω). The admissible sets are *local* if for all ω ∈ 𝓔, F = (π,S) ∈ S(ω), ω′ ∈ A_F(ω):
(L1) π ∈ Π(ω′), and bif(π,ω′) is the union of S and a subset of bif(π,ω);
(L2) for every π′ ∈ Π(ω′) every excursion E of π′ from π has W_E = W_P, or E = {y*} with y ∈ S.

**Lemma 2** (Lemma 2.7 of [P] for relations). *If the admissible sets are local, |Π(ω)| ≤ 2^{δn} on 𝓔 and |S| ≤ δn, then |T(ω′)| ≤ 2^{5δn}.*
*Proof.* (∗) If π ∈ Π(ω) has m bifurcations, then |Π(ω)| ≥ 2^{⌈m/2⌉}: at least ⌈m/2⌉ of them are on levels of the same parity and can be exchanged with their partners independently. Let (π⁰,S⁰) ∈ T(ω′), with ω⁰. In π′ ∈ Π(ω′) replace every excursion {y*}, y ∈ S⁰, by {y}. By (L2) the other excursions have the ω⁰-weight of the pieces of π⁰; so the new path is in Π(ω⁰), and π′ is determined by it and by the set of the replaced y. So |Π(ω′)| ≤ 2^{|S⁰|}2^{δn} ≤ 4^{δn}, and by (L1) there are at most 4^{δn} paths π in T(ω′). For given π and (π,S) ∈ T(ω′), with ω¹, (∗) gives |bif(π,ω¹)| ≤ 2δn, so |bif(π,ω′)| ≤ 3δn by (L1). This set does not depend on S, and S ⊂ bif(π,ω′): at most 2^{3δn} sets S. ∎

## 3. The surgery lemma
Let a ≤ θ ≤ b, a < b, θ an atom, ν((−∞,a]) > 0, ν([b,∞)) > 0, D ≥ 0, R ≥ 1 an integer, L = 4R+1, p_* = min{ν({θ}), ν((−∞,a]), ν([b,∞))}. V = the sites at ℓ¹-distance ≤ 2R from [0,x].

**Definition.** A turn y = π_k of π ∈ Π(ω) is *good* if
(g1) 2R < k < n−2R;  (g2) ω_y−θ ≤ D and θ−ω_{y*} ≤ D;
(g3) Σ_{i=k−R}^{k−1}(b−ω_{π_i})^+ > 2D and Σ_{i=k+1}^{k+R}(b−ω_{π_i})^+ > 2D.

*Admissible configurations.* Let S be a set of good turns of π whose indices have pairwise distances ≥ L. The balls B(y) = {z : ‖z−y‖ ≤ 2R}, y ∈ S, are disjoint, since ‖π_i−π_j‖ = |i−j|. ω′ is admissible for (ω,π,S) if for all y ∈ S
- ω′_y = ω′_{y*} = θ (Set_θ);
- for z ∈ π∩B(y), z ≠ y: ω′_z = ω_z if ω_z ≥ b, and ω′_z ≥ b if ω_z < b (Raise_b);
- for z ∈ B(y)∖(π∪{y*}): ω′_z = ω_z if ω_z ≤ a, and ω′_z ≤ a if ω_z > a (Lower_a);
and ω′ = ω outside of the balls. The operations depend on (π,S) only and act on at most (4R+1)^d|S| sites, so ε = p_*^{(4R+1)^d|S|} is allowed in Lemma 1. (y* ∈ B(y), as ‖y*−y‖ = 2 ≤ 2R.) With S* = {y* : y ∈ S}:
(F1) ω′_z ≤ ω_z for z ∉ π∪S*, and ω′_{y*} ≤ ω_{y*}+D for y ∈ S;
(F2) ω′_z ≥ ω_z for z ∈ π∖S, and ω′_y ≥ ω_y−D for y ∈ S;
(F3) if y = π_k ∈ S and 1 ≤ |i−k| ≤ 2R, then ω′_{π_i} ≥ b and ω′_{π_i}−ω_{π_i} ≥ (b−ω_{π_i})^+; and ω′ ≤ a on B(y)∖(π∪{y*}).

**Lemma 3.** *These admissible sets are local.*
*Proof.* Let π′ ∈ Π(ω′), let E be an excursion of π′ from π, P = {π_i : i_0 < i < i_1} the piece, and let y_1,…,y_r be the elements of S in P, y_j = π_{k_j}, k_1 < … < k_r. If y* ∈ E∩S*, then y is the site of π on the level of y*, so y ∈ P; hence E∩S* ⊂ {y_1*,…,y_r*}. Replacing E by P in π′ shows W′_E ≥ W′_P.
*r = 0.* By (F1), the maximality of π and (F2) W′_E ≤ W_E ≤ W_P ≤ W′_P. So all are equal, and W_E = W_P.
*r ≥ 1.* We show that W′_E < W′_P, which is impossible, unless E = {y_1*}. The windows {k_j−R,…,k_j−1}, {k_j+1,…,k_j+R}, 1 ≤ j ≤ r, are pairwise disjoint and contain no k_l, because L > 2R. Let w be the number of those that lie in {i_0+1,…,i_1−1}. By (F2), (F3), (g3)
 W′_P−W_P ≥ −rD+2wD, with ">" if w ≥ 1;  by (F1) W′_E−W_E ≤ rD;  and W_E ≤ W_P.
(i) r ≥ 2: the window after k_j and the window before k_{j+1} lie between k_j and k_{j+1}, so w ≥ 2(r−1) ≥ r ≥ 1 and W′_P−W′_E > −rD+2rD−rD = 0.
(ii) r = 1, w ≥ 1: W′_P−W′_E > −D+2D−D = 0.
(iii) r = 1, w = 0: with k = k_1, y = y_1 we have i_0 ≥ k−R and i_1 ≤ k+R. Let u ∈ E be on the level l. If l ≤ k, then u ≥ π_{i_0}, y ≥ π_{i_0} and ‖u−y‖ ≤ (l−i_0)+(k−i_0) ≤ 2R; if l > k, then u ≤ π_{i_1}, y ≤ π_{i_1} and ‖u−y‖ ≤ (i_1−l)+(i_1−k) ≤ 2R. So E ⊂ B(y)∖π. Let m = |E| = |P|. By (F3) and a ≤ θ, W′_E ≤ θ+(m−1)a and W′_P ≥ θ+(m−1)b. For m ≥ 2 this gives W′_E < W′_P. For m = 1 E is the only other site between π_{k−1} and π_{k+1}, that is, E = {y*}, and W′_E = θ = W′_P.
So for every π′ ∈ Π(ω′) W′_E = W′_P for all excursions; hence W′_{π′} = W′_π and π ∈ Π(ω′). (L2) is proved, too. *Bifurcations:* y ∈ S is one in ω′. Let z ∉ S be a turn of π. For y ∈ S we have ‖z*−y‖ = ‖z−y‖ ([P], Lemma 2.8(a)). If z is in no ball, then z* is in none, and nothing changes at z, z*. If z ∈ B(y), then z* ∈ B(y)∖π, and z* ≠ y* (other level), so ω′_{z*} ≤ a < b ≤ ω′_z: no bifurcation. This is (L1). ∎

**Lemma 4 (surgery).** *For every δ_3 > 0 there is δ_4 > 0, which depends on δ_3, R, d, p_* only, such that for all x with n = ‖x‖ large*
 P(|Π| ≤ 2^{δ_4n} and some π ∈ Π has at least δ_3n good turns) ≤ e^{−δ_4n}.
*Proof.* Let δ = δ_4 = δ_3p_*^{(4R+1)^d}/(32e²L), k_n = ⌊δn⌋, 𝓔 the event, 𝓔′ = ℝ^V, S(ω) the set of the pairs (π,S), π ∈ Π(ω), S a set of k_n good turns of π at pairwise distances ≥ L. If π has at least δ_3n good turns, every L-th of them gives at least δ_3n/L ones at distances ≥ L; so |S(ω)| ≥ binom(⌈δ_3n/L⌉,k_n) ≥ (δ_3/(Lδ))^{k_n}. By Lemmas 2, 3 |T(ω′)| ≤ 2^{5δn} ≤ 32·32^{k_n}. Lemma 1 with ε = p_*^{(4R+1)^dk_n} gives P(𝓔) ≤ 32[32Lδ/(δ_3p_*^{(4R+1)^d})]^{k_n} = 32e^{−2k_n} ≤ 32e²e^{−2δn} ≤ e^{−δn} for large n. ∎

## 4. Case I: s* = sup supp ν ∈ (−∞,∞] is not an atom
Let θ be any atom. Then θ < s*. We use Section 3 with a = θ and with a number b close to s*.

**Constants** (β > 0 given). κ = κ(β) from (M); ε = min(κ/20, 1/(4d)); K ≥ 0 with −K ≤ θ and P(ω_0 < −K) ≤ (ε/(2c_d))^d; a_0 ∈ [θ,s*) with P(ω_0 > a_0) ≤ (ε/c_d)^d, which exists because s* is not an atom, so P(ω_0 > s) → 0 as s ↑ s*; b ∈ (a_0,s*), so b > θ = a and ν([b,∞)) > 0; D = a_0+K ≥ 0; an integer m > 2D/(b−a_0), R = 2m, L = 4R+1. (c_d is the constant of the chain bound.)

**Lemma 5.** *For x ∈ C_β, n = ‖x‖ large, with probability ≥ 1−e^{−κn}−e^{−εn}−e^{−εn/2} every π ∈ Π has at least κn/2 good turns.*
*Proof.* G_1: every π ∈ Π has at least κn turns; P(G_1^c) ≤ e^{−κn} by (M). G_2: every path from 0 to x has at most εn sites with ω > a_0; P(G_2^c) ≤ e^{−εn} by the chain bound. G_3: every path from 0 to x has at most εn turns y with ω_{y*} < −K. If there are more, more than εn/2 of them lie on levels of one parity; for two of them, y = π_k, y′ = π_l, l ≥ k+2, we have y* ≤ π_{k+1} ≤ π_{l−1} ≤ y′*, y* ≠ y′*; so their partners are a chain of more than εn/2 sites with ω < −K, and P(G_3^c) ≤ e^{−εn/2} by the chain bound.
On G_1∩G_2∩G_3 let π ∈ Π, A = {i : ω_{π_i} > a_0}, |A| ≤ εn. From the turns y = π_k of π remove those with ω_y > a_0 (≤ εn), those with ω_{y*} < −K (≤ εn), those that violate (g1) (≤ 4R+2), and those for which one of the two windows of (g3) contains more than m elements of A (each i ∈ A lies in at most R windows of each kind, so these are at most 2R|A|/m = 4|A| ≤ 4εn). At least κn−6εn−4R−2 ≥ κn/2 turns are left. They are good: ω_y−θ ≤ a_0−θ ≤ a_0+K = D and θ−ω_{y*} ≤ θ+K ≤ D; each window has at least R−m = m indices i with ω_{π_i} ≤ a_0, so its sum is ≥ m(b−a_0) > 2D. ∎

**(T2) in Case I.** Let δ_4 belong to δ_3 = κ/2 in Lemma 4 and δ = ½min(δ_4,ε/4). If |Π| ≤ 2^{δn}, then the event of Lemma 4 occurs, or some π ∈ Π has fewer than κn/2 good turns. So P(|Π| ≤ 2^{δn}) ≤ e^{−δ_4n}+e^{−κn}+e^{−εn}+e^{−εn/2} ≤ 4e^{−2δn} ≤ e^{−δn} for x ∈ C_β, n large. ∎
(The example ν = ½δ_0+½Unif[1,2]: θ = 0, K = 0, a_0 < b < 2 close to 2.)

## 5. Case II: s* < ∞ is an atom
Here ν may have a continuous part below s*. Affine maps ω ↦ αω+c, α > 0, do not change Π; so let s* = 1. Then ω ≤ 1 almost surely, p_1 := ν({1}) ∈ (0,1), and there is a < 1 with ν((−∞,a]) > 0. Let p_* = min(p_1,ν((−∞,a])). The proof is that of Section 6 of [P]; I go through all steps, because they are written there for purely atomic laws.

**Lemma 6.** *For every β > 0 there is δ_1 > 0 such that for x ∈ C_β, n large, P(some path from 0 to x has all weights 1, and |Π| ≤ 2^{δ_1n}) ≤ e^{−δ_1n}.*
*Proof.* κ = κ(β), δ = κp_*^{2d−1}/(64e²), k_n = ⌊δn⌋; 𝓔: there is a path with all weights 1, |Π| ≤ 2^{δn}, and every π ∈ Π has at least κn turns. On 𝓔 Π is the set of the paths with all weights 1. S(ω): the pairs (π,S), π ∈ Π(ω), S a set of k_n turns of π on levels at pairwise distances ≥ 2. For a turn y of π the *shield* of y is the set of the at most 2d−2 sites w ∉ π with ‖w−y*‖ = 1 (two of the 2d neighbours of y* are on π). Admissible ω′: ω′_{y*} = 1 for y ∈ S (Set_1); on the shields of the y ∈ S ω′_w = ω_w if ω_w ≤ a and ω′_w ≤ a otherwise (Lower_a); ω′ = ω elsewhere. (V: the sites at ℓ¹-distance ≤ 1 from [0,x].) This is consistent: shields of y ∈ S are on the levels ‖y‖±1, on which there is no element of S. All changed sites are off π, so π has all ω′-weights 1, and Π(ω′) is the set of the paths with all ω′-weights 1; π ∈ Π(ω′).
(L1): y ∈ S is a bifurcation in ω′. If a turn z ∉ S of π is one, then ω′_{z*} = 1; so z* is in no shield, and it is no partner of an element of S (other level); so ω_{z*} = 1 = ω_z. (L2): let E be an excursion of π′ ∈ Π(ω′). W_E ≤ |E| = W_P. If W_E < W_P, then there is u ∈ E with ω_u < 1 = ω′_u, so u = y*, y ∈ S. The two neighbours of u on π′ have ω′-weight 1; so they are in no shield, hence on π, and E = {y*}.
Lemma 1 with ε = p_*^{(2d−1)k_n}: at least κn/2 turns are on levels of one parity, so |S(ω)| ≥ binom(⌈κn/2⌉,k_n) ≥ (κ/(2δ))^{k_n}; |T| ≤ 32·32^{k_n} by Lemma 2. So P(𝓔) ≤ 32[64δ/(κp_*^{2d−1})]^{k_n} = 32e^{−2k_n} ≤ e^{−δn}. With (M) the probability in the lemma, for δ in place of δ_1, is ≤ e^{−δn}+e^{−κn}; take δ_1 = δ/2. ∎

**Lemma 7.** *Let W̃ be the maximum of W_{π∖{x}} over the paths π from 0 to x. There are δ_2 > 0 and n_0 such that for ALL x ∈ ℤ_+^d with n = ‖x‖ ≥ n_0: P(W̃ ≥ (1−δ_2)n, |Π| ≤ 2^{δ_2n}) ≤ e^{−δ_2n}.*
*Proof.* H(s) = −s ln s−(1−s)ln(1−s). Choose in this order: η_0 ∈ (0,1) with ρ_0 = P(ω_0 > 1−η_0) < 1 (possible, as P(ω_0 > 1−η) → p_1 < 1), λ = ln(1/ρ_0); β_* ∈ (0,½] with H(β_*)+β_*ln(d−1) ≤ λ/4; δ_1 = δ_1(β_*) from Lemma 6; s_0 ∈ (0,½] with H(s_0)+s_0ln(1/p_1) ≤ δ_1/4; s_1 = min(s_0/2,1/(2d)); η ∈ (0,η_0] with P(1−η < ω_0 < 1) ≤ (s_1/c_d)^d (possible, as this probability tends to 0 for every law); δ > 0 with δ ≤ min(ηs_0/4,δ_1/4,η_0/4), H(δ/η_0) ≤ λ/4; δ_2 = min(δ,s_1/2,λ/16,δ_1/4).
(i) x ∉ C_{β_*}: some x_i > (1−β_*)n, so there are at most e^{n(H(β_*)+β_*ln(d−1))} ≤ e^{λn/4} paths. If W_{π∖{x}} ≥ (1−δ)n, then Σ(1−ω) ≤ δn over the n sites of π∖{x}, so at most δn/η_0 ≤ n/4 of them have ω ≤ 1−η_0; for one path this has a probability ≤ e^{nH(δ/η_0)}ρ_0^{3n/4} ≤ e^{−λn/2}. So P(W̃ ≥ (1−δ)n) ≤ e^{−λn/4}.
(ii) x ∈ C_{β_*}. H_η: every path from 0 to x has at most s_1n sites with ω ∈ (1−η,1); P(H_η^c) ≤ e^{−s_1n} by the chain bound. Lemma 1 with 𝓔 = {W̃ ≥ (1−δ)n, |Π| ≤ 2^{δn}}∩H_η, 𝓔′ = {some path has all weights 1, |Π| ≤ 2^{δn}}, S(ω) = {(π,S_π) : π ∈ Π(ω)}, S_π = {z ∈ π : ω_z < 1}, and with Set_1 on S_π. For π ∈ Π(ω) W_{π∖{x}} = W̃; so at most δn/η ≤ s_0n/4 sites of π∖{x} have ω ≤ 1−η, at most s_1n ≤ s_0n/2 have ω ∈ (1−η,1), and |S_π| ≤ s_0n for large n. For every path π″ W′_{π″} = W_{π″}+Σ_{z ∈ S_π∩π″}(1−ω_z) ≤ W_π+Σ_{z ∈ S_π}(1−ω_z) = W′_π, with equality only if π″ ∈ Π(ω). So Π(ω′) ⊂ Π(ω), π ∈ Π(ω′) has all weights 1, and ω′ ∈ 𝓔′. ε = p_1^{s_0n}, |S| ≥ 1, |T(ω′)| ≤ |Π(ω′)|·#{S ⊂ π : |S| ≤ s_0n} ≤ 2^{δn}e^{(n+1)H(s_0)}, and P(𝓔′) ≤ e^{−δ_1n} by Lemma 6 (δ ≤ δ_1). So P(𝓔) ≤ 2^{δn}e^{(n+1)H(s_0)}p_1^{−s_0n}e^{−δ_1n} ≤ 2e^{−δ_1n/2}. Since δ_2 ≤ δ, the event of the lemma is contained in the one with δ; so in (ii) its probability is ≤ 2e^{−δ_1n/2}+e^{−s_1n}. Together with (i): the claim for n ≥ n_0, n_0 independent of x. ∎

**Lemma 8.** *For every β > 0 there are K ≥ 0, R ≥ 1 and δ_3 > 0 such that, for good turns with a as above, θ = b = 1, D = 1+K, for x ∈ C_β, n large: P(|Π| ≤ 2^{δ_3n} and some π ∈ Π has fewer than δ_3n good turns) ≤ e^{−δ_3n}.*
*Proof.* κ = κ(β); δ_2,n_0 from Lemma 7; ε = min(κ/8,1/(4d)); K with P(ω_0 < −K) ≤ (ε/(2c_d))^d; an integer r ≥ max(2D/δ_2,n_0) with 2(r+1)^{d−1}e^{−δ_2rκ/4} ≤ e^{−1}; R = 2r; δ_3 = min(κ/8,δ_2κ/32,1/(4r),ε/4). Let M = ⌊n/r⌋; the levels (j−1)r,…,jr−1 are the j-th slab, 1 ≤ j ≤ M.
*Slab event.* For y ≤ y′, ‖y′−y‖ = r, let A(y,y′) be the event that there are at most 2^{δ_2r} maximal paths from y to y′ and that max_σW_{σ∖{y′}} ≥ r−2D. It depends only on the weights on the levels ‖y‖,…,‖y′‖−1 (ω_{y′} is on every path), and r−2D ≥ (1−δ_2)r; so P(A(y,y′)) ≤ e^{−δ_2r} by Lemma 7. Let 𝓔_slab be the event that there are x_0 = 0, x_1,…,x_M with x_j−x_{j−1} ∈ ℤ_+^d, ‖x_j−x_{j−1}‖ = r, such that A(x_{j−1},x_j) occurs for more than κM/4 of the j. For fixed (x_j) these events are independent. So P(𝓔_slab) ≤ (r+1)^{(d−1)M}2^Me^{−δ_2rκM/4} ≤ e^{−M}.
*Deterministic part.* Let G_1, G_3 be as in Lemma 5 (with the present ε, K). Assume G_1, G_3, not 𝓔_slab, |Π| ≤ 2^{δ_3n}, and let π ∈ Π, x_j = π_{jr}. Call the j-th slab *saturated* if Σ_{i=(j−1)r}^{jr−1}(1−ω_{π_i}) ≤ 2D. The piece of π from x_{j−1} to x_j is maximal; so in a saturated slab A(x_{j−1},x_j) occurs, or there are more than 2^{δ_2r} maximal paths from x_{j−1} to x_j. The first happens for at most κM/4 slabs. As |Π| is at least the product of the numbers of the maximal paths from x_{j−1} to x_j, the second happens for at most δ_3n/(δ_2r) ≤ 2δ_3M/δ_2 ≤ κM/16 slabs. So at most 5κM/16 slabs are saturated.
Let y = π_k be a turn in the j-th slab with (g1), ω_{y*} ≥ −K, and let the slabs j−1, j+1 exist and be not saturated. Since (j−1)r ≤ k ≤ jr−1 and R = 2r, the window before k contains the levels of the slab j−1, the window after k those of the slab j+1; the terms 1−ω are ≥ 0, so (g3) holds. (g2): ω_y−1 ≤ 0 and 1−ω_{y*} ≤ 1+K = D. So y is good. The other turns are at most 2r·5κM/16 ≤ 5κn/8 (next to a saturated slab), 3r (first and last slab, levels ≥ Mr), 4R+2 (g1), εn ≤ κn/8 (ω_{y*} < −K). So π has at least κn/4−11r−2 ≥ δ_3n good turns for large n. The probability is ≤ e^{−⌊n/r⌋}+e^{−κn}+e^{−εn/2} ≤ e^{−δ_3n}. ∎

**(T2) in Case II.** a < θ = b = 1 satisfies the hypotheses of Section 3. With K, R, δ_3 from Lemma 8, D = 1+K, δ_4 from Lemma 4 and δ = min(δ_3,δ_4): P(|Π| ≤ 2^{δn}) ≤ e^{−δ_4n}+e^{−δ_3n} ≤ 2e^{−δn} ≤ e^{−δn/2} for x ∈ C_β, n large. ∎

## 6. (T1)
Let β be as in (M′), δ′ = δ(β) from (T2), δ = ½min(β,δ′). Outside an event of probability e^{−βn} all π ∈ Π_max^{(n)} end in C_β. Let then x be the end of one of them; ‖x‖ = n−1, Π_max^{(x)} ⊂ Π_max^{(n)}. If |Π_max^{(n)}| ≤ 2^{δn}, then |Π_max^{(x)}| ≤ 2^{δn} ≤ 2^{δ′(n−1)} (n ≥ 2). There are at most n^{d−1} sites x on the level n−1. So P(|Π_max^{(n)}| ≤ 2^{δn}) ≤ e^{−βn}+n^{d−1}e^{−δ′(n−1)} ≤ e^{−δn} for large n. ∎

Every law with an atom is in Case I or in Case II. So the "if" part is proved, and with Section 1 the claim. **PROVED.**

## 7. Where the hypotheses enter; tests
- *Atom:* only as the tie value θ. In Case I it can be anywhere below s*; its position changes only D, so R and δ. If s* is an atom, we take θ = s*; other atoms are not needed.
- *Continuous part:* only in the operations Raise_b and Lower_a (Lemma 1). No assumption on ν apart from the atom, (M) and (M′) is used in Sections 2 to 6.
- *Test of Lemma 3* (own program, exact integer weights, d = 2, laws ½δ_0+½Unif[1,2] with θ = a = 0, b = 1.93, and an atom of mass 0.4 at the top with a continuous part below): in 8,091 random environments with one or more good turns and random admissible ω′ (L2) and the maximality of π held for all maximal paths; no failure.
- *Numbers for the example* ½δ_0+½Unif[1,2] (evidence only; d = 2, x = (n/2,n/2), exact ties, 120 to 400 runs): the mean of log_2|Π|/n is 0.039, 0.034, 0.031, 0.028 for n = 50, 100, 200, 400, the smallest value at n = 400 is 0.0075. For a law without atoms |Π| = 1 in all runs.
- *Quoted, not checked again:* (M), (M′), Proposition B, the chain bound.
- The text was read once more completely by its author after it was finished; nobody else has read it.
