Curated by Paata Ivanisvili

# Many maximal paths for every law with an atom (N211, Question 11.3 of paper/lpp-weights)

Version 2, 31 December 2026: version 1 was frozen at 06:06 PT (md5 aaedbd0a52e6f29edd8b09c104a4b1e4) and passed a hostile audit (06:12 PT: valid with fixes; one minor and four cosmetic points, entered here) and a blind reconstruction (06:09 PT: proved from the statement alone). "[P, Lemma x]" means Lemma x of `paper/lpp-weights/main.pdf` (version 2). Notation as there: ‖·‖ is the ℓ¹ norm; π = (π_0,…,π_n) is a directed path from 0 to x, n = ‖x‖, ‖π_i−π_j‖ = |i−j|; a turn is an inner site y = π_k at which the direction changes; its partner y* = π_{k−1}+π_{k+1}−π_k; the only sites between π_{k−1} and π_{k+1} are y and y*; a bifurcation of π (in ω) is a turn with ω_y = ω_{y*}; W_A = Σ_{z∈A}ω_z, W′_A = Σ_{z∈A}ω′_z; σ(u,v) is the open portion of a path σ between two of its sites; an excursion of π′ from π is a non-empty portion E = π′(z_0,z_1) without sites of π, where z_0, z_1 ∈ π. If z_0 = π_s, z_1 = π_t, then P = π(z_0,z_1) = {π_{s+1},…,π_{t−1}} has as many sites as E.

## Theorem

Let d ≥ 2 and let ν be a non-degenerate law with E|ω_0| < ∞. The following are equivalent: (T1); (T2); **ν has at least one atom and E e^{tω_0^+} < ∞ for some t > 0**.

More precisely: every non-degenerate law with an atom which satisfies (M) satisfies (T2); with (M′) also (T1). No other property is used.

*Necessity.* The moment: [P, Proposition B], valid for all laws. The atom: if ν has no atom, then for two different directed paths π, π′ with the same number of sites W_π − W_{π′} = W_{π∖π′} − W_{π′∖π} is a non-empty signed sum of independent atomless variables, hence atomless; so P(W_π = W_{π′}) = 0, the maximal path is a.s. unique, and (T1), (T2) fail.

*Sufficiency.* Under E e^{t_0ω_0^+} < ∞ and E|ω_0| < ∞ the law satisfies (M) and (M′) ([P, Theorems 9.11 and 9.13]; atoms are not used there, [P, Remark 9.12(1)]). (T2) and (M′) give (T1) by the argument of [P, Remark 7.2(b)], which does not use atoms. It remains to prove (T2) from (M). Case I (Sections 2–4): s* = sup supp ν ∈ (−∞,∞] is not an atom. Case II (Section 5): s* is an atom.

## 1. Map principle and cost for arbitrary laws

V ⊂ ℤ^d finite, P = ν^V on ℝ^V; ξ is an auxiliary random element independent of ω. Three operations on one site:
* Set_v, v an atom: replace ω_z by v;
* Raise_b, ν([b,∞)) > 0: keep ω_z if ω_z ≥ b, otherwise replace it by an independent sample of ν(·|[b,∞));
* Lower_a, ν((−∞,a]) > 0: keep ω_z if ω_z ≤ a, otherwise replace it by an independent sample of ν(·|(−∞,a]).

**Lemma 1 (cost).** The law of the result is ≤ p^{−1}ν with p = ν({v}), ν([b,∞)), ν((−∞,a]) respectively. Hence, if independent operations are applied on a fixed set M ⊂ V, with all p ≥ p_*, the law of the resulting configuration is ≤ p_*^{−|M|}·P.
*Proof.* δ_v ≤ ν({v})^{−1}ν. For Raise_b: ν|_{[b,∞)} + ν((−∞,b))ν(·|[b,∞)) = [ν([b,∞))+ν((−∞,b))]·ν(·|[b,∞)) = ν(·|[b,∞)) ≤ ν([b,∞))^{−1}ν. Lower_a in the same way. The coordinates are independent; take products (the sites outside M keep the law ν). ∎

**Lemma 2 (map principle).** Let 𝓔 ⊂ ℝ^V be Borel, 𝓕 a finite set, and for ω ∈ 𝓔 let 𝒮(ω) ⊂ 𝓕 with |𝒮(ω)| ≥ N ≥ 1, such that {ω ∈ 𝓔 : F ∈ 𝒮(ω)} is Borel for each F. For F ∈ 𝓕 let T_F(ω,ξ) be a random configuration, measurable in (ω,ξ) and defined for all ω ∈ ℝ^V, whose law, for ω ~ P, is ≤ C·P, and let G_F ⊂ ℝ^V be Borel with T_F(ω,ξ) ∈ G_F almost surely (in ξ) whenever ω ∈ 𝓔, F ∈ 𝒮(ω). Then
P(𝓔) ≤ (C/N)·sup_{ω′}#{F : ω′ ∈ G_F}·P(∪_F G_F).
*Proof.* P(𝓔) ≤ N^{−1}Σ_F P(ω∈𝓔, F∈𝒮(ω)) ≤ N^{−1}Σ_F P(T_F(ω,ξ)∈G_F) ≤ (C/N)Σ_F P(G_F) = (C/N)E#{F : ω′∈G_F}. ∎

In the applications F = (π,S) with π a directed path from 0 to x and S ⊂ π; all events are finite Boolean combinations of linear inequalities in ω|_V, hence Borel.

**Lemma 3 (counting).** Let δ > 0, |Π_max^{(x)}(ω)| ≤ 2^{δn}, π ∈ Π_max^{(x)}(ω), S a set of turns of π with |S| ≤ δn, and let ω′ be a configuration such that
(L1) π ∈ Π_max^{(x)}(ω′), and bif(π,ω′) is the union of S and a subset of bif(π,ω);
(L2) for every π′ ∈ Π_max^{(x)}(ω′) and every excursion E = π′(z_0,z_1) from π either W_E = W_{π(z_0,z_1)} (in ω), or E = {y*} for some y ∈ S.
Then ω′ ∈ G_{(π,S)} := {ω′ : π ∈ Π_max^{(x)}(ω′), |Π_max^{(x)}(ω′)| ≤ 4^{δn}, |bif(π,ω′)| ≤ 3δn, S ⊂ bif(π,ω′)}, and #{(π,S) : ω′ ∈ G_{(π,S)}} ≤ 2^{5δn} for every ω′.
*Proof.* This is [P, Lemma 2.7]: replace in π′ ∈ Π_max(ω′) all excursions {y*}, y ∈ S, by y; by (L2) the result is in Π_max(ω), and π′ is determined by it and by the set of replaced y; so |Π_max(ω′)| ≤ 2^{|S|}2^{δn} ≤ 4^{δn}. A maximal path with m bifurcations in ω gives |Π_max(ω)| ≥ 2^{⌈m/2⌉} (take those on levels of one parity), so |bif(π,ω)| ≤ 2δn and |bif(π,ω′)| ≤ 3δn by (L1). For fixed ω′ there are at most 4^{δn} paths π and for each at most 2^{3δn} subsets S of bif(π,ω′). ∎

## 2. The new surgery: bifurcations at a low atom

Let a be an atom of ν and b > a a real number with ν([b,∞)) > 0; D_0 ≥ 0, R ≥ 1 an integer; p_* = min(ν({a}), ν([b,∞))); L = 4R+5; B(y) = {z : ‖z−y‖ ≤ 2R+2}; V = {z : dist_1(z,[0,x]) ≤ 2R+2}.

**Definition.** A turn y = π_k of π ∈ Π_max^{(x)}(ω) is *good* if
(g1) 2R+3 ≤ k ≤ n−2R−3;
(g2) ω_y − ω_{y*} ≤ D_0 and ω_y − a ≤ D_0;
(g3) Σ_{i=k−R}^{k−1}(b−ω_{π_i})^+ > D_0 and Σ_{i=k+1}^{k+R}(b−ω_{π_i})^+ > D_0.

**Transformation.** S is a set of good turns of π with pairwise distances ≥ L, S* = {y* : y ∈ S}. The balls B(y), y ∈ S, are pairwise disjoint (L > 2(2R+2)), y* ∈ B(y), and π ∩ B(y) = {π_i : |i−k| ≤ 2R+2} for y = π_k. ω′ = T_{(π,S)}(ω,ξ):
* Set_a at y and y*, y ∈ S;
* Raise_b at the sites of (π∩B(y))∖{y}, y ∈ S;
* Lower_a at the sites of B(y)∖(π∪{y*}), y ∈ S;
* no change elsewhere.
(In contrast to [P, Section 4], the two sites of the new bifurcation get the low value a. The loss at y is paid by the windows.) Facts:
(F1) ω′_z ≤ ω_z for z ∉ π∪S*;
(F2) ω′_z ≥ ω_z for z ∈ π∖S, and ω′_y = a ≥ ω_y−D_0 for y ∈ S;
(F3) for y = π_k ∈ S: ω′_{π_i} ≥ b and ω′_{π_i}−ω_{π_i} ≥ (b−ω_{π_i})^+ for 1 ≤ |i−k| ≤ 2R+2; ω′_z ≤ a for z ∈ B(y)∖π.

*Windows.* For y = π_k ∈ S let w^−(y) = {π_{k−R},…,π_{k−1}}, w^+(y) = {π_{k+1},…,π_{k+R}}. The 2|S| windows are pairwise disjoint and contain no site of S (as L > 2R+1). By (g3) and (F3) the weight of each window grows by more than D_0. With (F2):

(G) *if a portion P of π contains q sites of S and at least q′ ≥ 1 whole windows, then W′_P > W_P + (q′−q)D_0. If P∩S = ∅, then W′_P ≥ W_P.*

**Lemma 4 (the surgery is local).** (L1) and (L2) hold for ω′, for every value of ξ.

*Proof.* Let π′ ∈ Π_max^{(x)}(ω′), E = π′(z_0,z_1) an excursion from π, z_0 = π_s, z_1 = π_t, P = π(z_0,z_1). We show: either (i) E∩S* = ∅, W_E = W_P and W′_E = W′_P, or (ii) E = {y*} for some y ∈ S and W′_E = W′_P. Maximality of π′ in ω′ gives W′_E ≥ W′_P. (*)

A. *E∩S* = ∅ and P∩S = ∅.* By (F1), maximality of π in ω, and (G): W′_E ≤ W_E ≤ W_P ≤ W′_P. With (*) all are equal: (i).

B. *E∩S* = ∅ and q = |P∩S| ≥ 1* is impossible. If P contains at least q windows, then W′_P > W_P ≥ W_E ≥ W′_E by (G) and (F1), against (*). If q ≥ 2 and y_1,…,y_q are the sites of S on P in path order, then P contains the q windows w^+(y_1),…,w^+(y_{q−1}), w^−(y_q). So let q = 1, y = π_k ∈ P, and let P contain none of the two windows of y: s ≥ k−R and t ≤ k+R. Every u ∈ E lies, like y, in the box [π_s,π_t], so ‖u−y‖ ≤ ‖π_t−π_s‖ = t−s ≤ 2R; thus E ⊂ B(y)∖π and ω′ ≤ a on E by (F3). Let m = |E| = |P|. If m = 1, then E is a site between π_{k−1} and π_{k+1} different from y, so E = {y*}, against E∩S* = ∅. If m ≥ 2, then W′_E ≤ ma < a+(m−1)b ≤ W′_P, since P consists of y (weight a) and of m−1 sites π_i with 1 ≤ |i−k| < R, where ω′ ≥ b. This contradicts (*).

C. *E∩S* ≠ ∅.* Let y_0* be the first site of S* on E, y_0 = π_k, j = k−s ≥ 1. Suppose j ≥ 2. Let E_0 = π′(z_0,y_0*), P_0 = {π_{s+1},…,π_{k−1}}; both have j−1 ≥ 1 sites, and E_0 contains no site of π∪S*. As π_{k−1} → y_0* is a unit step, replacing E_0 by P_0 in π′ gives a directed path from 0 to x, so W′_{E_0} ≥ W′_{P_0}. (**)
 – If j ≤ R+1: every u ∈ E_0 has ‖u−y_0‖ ≤ j+1 ≤ R+2 ([P, Lemma 2.8(b)]), so ω′_u ≤ a; the sites of P_0 are π_i with 1 ≤ k−i ≤ R, so ω′ ≥ b there. So W′_{E_0} ≤ (j−1)a < (j−1)b ≤ W′_{P_0}, against (**).
 – If j ≥ R+2: π′[z_0,y_0*] followed by π_{k+1} is a directed path with the same end points as π[π_s,π_{k+1}]. Maximality of π in ω gives W_{E_0}+ω_{y_0*} ≤ W_{P_0}+ω_{y_0}, so W′_{E_0} ≤ W_{E_0} ≤ W_{P_0}+D_0 by (F1), (g2). P_0 contains w^−(y_0) and, for each of its q sites y ∈ S, the window w^+(y); these are q+1 windows, so W′_{P_0} > W_{P_0}+D_0 by (G), against (**).
So j = 1, z_0 = π_{k−1}. By symmetry, if y_1* is the last site of S* on E and y_1 = π_l, then z_1 = π_{l+1}.
Suppose E contains two sites of S*; let y_2*, y_3* be two that are consecutive along E, y_2 = π_k, y_3 = π_l, l−k ≥ L. Let E_2 = π′(y_2*,y_3*), P_2 = {π_{k+1},…,π_{l−1}}. Both have l−k−1 sites, E_2 contains no site of π∪S*. Replacing E_2 by P_2 in π′ gives a directed path (y_2* → π_{k+1} and π_{l−1} → y_3* are unit steps), so W′_{E_2} ≥ W′_{P_2}. The directed path π_{k−1}, y_2*, E_2, y_3*, π_{l+1} has the same end points as π[π_{k−1},π_{l+1}]; maximality of π in ω and (g2) give W′_{E_2} ≤ W_{E_2} ≤ W_{P_2}+2D_0. P_2 contains w^+(y_2), w^−(y_3) and w^+(y) for each of its q sites y ∈ S, so W′_{P_2} > W_{P_2}+2D_0 by (G). Contradiction.
So E contains exactly one site y_0* of S*, z_0 = π_{k−1}, z_1 = π_{k+1}, E = {y_0*}, and W′_E = a = ω′_{y_0} = W′_P: (ii).

*Conclusion.* W′_{π′}−W′_π is the sum of W′_E−W′_P over all excursions of π′ from π, hence 0; so π ∈ Π_max^{(x)}(ω′), and (L2) is (i)/(ii). Bifurcations of π in ω′: every y ∈ S is one, since ω′_y = ω′_{y*} = a. Let z ∉ S be another turn of π. If z ∈ B(y) for some y ∈ S, then z* ∈ B(y)∖π ([P, Lemma 2.8(a)]: ‖y−z‖ = ‖y−z*‖), so ω′_{z*} ≤ a < b ≤ ω′_z: no bifurcation. If z lies in no B(y), neither does z*, both weights are unchanged, and z ∈ bif(π,ω′) iff z ∈ bif(π,ω). This is (L1). ∎

**Lemma 5 (surgery lemma).** For every δ_3 > 0 there is δ_4 = δ_4(δ_3,R,d,p_*) > 0 with
P(|Π_max^{(x)}| ≤ 2^{δ_4n} and some π ∈ Π_max^{(x)} has at least δ_3n good turns) ≤ e^{−δ_4n} for all x with n = ‖x‖ large.
*Proof.* δ = δ_4 = δ_3p_*^{L^d}/(32e²L), k_n = ⌊δn⌋. Lemma 2 with 𝓔 the event of the lemma, 𝒮(ω) the set of all (π,S) with π ∈ Π_max^{(x)}(ω), S a set of k_n good turns of π with pairwise distances ≥ L, T_F as above, G_F from Lemma 3. Taking every L-th good turn of a path with ≥ δ_3n good turns gives ≥ δ_3n/L of them with distances ≥ L, so |𝒮(ω)| ≥ binom(⌈δ_3n/L⌉,k_n) ≥ (δ_3/(Lδ))^{k_n}. The operations depend only on F and act on at most k_n|B(0)| ≤ k_nL^d sites, and ν((−∞,a]) ≥ ν({a}) ≥ p_*, so C = p_*^{−L^dk_n} by Lemma 1. By Lemmas 3 and 4 the supremum is ≤ 2^{5δn} ≤ 32·32^{k_n}. Hence P(𝓔) ≤ 32[32Lδ/(p_*^{L^d}δ_3)]^{k_n} = 32e^{−2k_n} ≤ 32e²e^{−2δn} ≤ e^{−δn} for n large. ∎

## 3. Case I: good turns are abundant

Let ν have an atom a, let s* = sup supp ν not be an atom, and let (M) hold. Then a < s*. Fix β > 0, κ = κ(β) from (M), ε = min(κ/20, 1/(4d)), K ≥ 0 with P(ω_0 < −K) ≤ (ε/(2c_d))^d (c_d from [P, Lemma 2.1]). Then s* > −K (otherwise P(ω_0 < −K) ≥ P(ω_0 < s*) = 1). As P(ω_0 > s) → 0 for s ↑ s*, there is a_0 ∈ [max(a,−K), s*) with P(ω_0 > a_0) ≤ (ε/c_d)^d. Choose b ∈ (a_0,s*); then ν([b,∞)) > 0 and b > a. Put D_0 = max(a_0+K, a_0−a) ≥ 0, m = ⌊D_0/(b−a_0)⌋+1, so that m(b−a_0) > D_0, and R = 2m.

**Lemma 6.** For x ∈ C_β with n large: P(some π ∈ Π_max^{(x)} has fewer than κn/2 good turns) ≤ e^{−κn}+e^{−εn}+e^{−εn/2}.
*Proof* (as [P, Lemma 5.1]). Outside an event of this probability: every maximal path has ≥ κn turns, by (M); every directed path from 0 to x has at most εn sites with ω > a_0, and at most εn turns y with ω_{y*} < −K ([P, Lemma 2.1(a)], for the second with ε/2: of the turns on levels of one parity the partners form a chain). Let π be maximal and A = {i : ω_{π_i} > a_0}, |A| ≤ εn. Discard the turns π_k with ω_{π_k} > a_0 (≤ εn), those with ω_{y*} < −K (≤ εn), those violating (g1) (≤ 4R+4), those with |A∩[k−R,k−1]| > m and those with |A∩[k+1,k+R]| > m (≤ R|A|/m = 2|A| ≤ 2εn each). For a remaining turn, ω_y−ω_{y*} ≤ a_0+K ≤ D_0, ω_y−a ≤ a_0−a ≤ D_0: (g2); each window contains at least R−m = m indices i with ω_{π_i} ≤ a_0 < b, each contributing at least b−a_0, so the sums are ≥ m(b−a_0) > D_0: (g3). There remain ≥ κn−6εn−4R−4 ≥ κn/2 turns for n large. ∎

## 4. Conclusion in Case I

Lemma 5 with δ_3 = κ/2 and Lemma 6: for δ = ½min(δ_4,ε/4) and x ∈ C_β, n large, P(|Π_max^{(x)}| ≤ 2^{δn}) ≤ e^{−δ_4n}+e^{−κn}+e^{−εn}+e^{−εn/2} ≤ e^{−δn}. This is (T2). Example: ν = ½δ_0+½Unif[1,2] (a = 0, s* = 2).

## 5. Case II: the top of the support is an atom

As in [P, Section 6] let s* = 1, so ω ≤ 1 and p_1 = ν({1}) ∈ (0,1). There need not be another atom; choose a real a < 1 with ν((−∞,a]) > 0 (possible, as p_1 < 1) and p_* = min(p_1, ν((−∞,a])). The proofs of [P, Section 6] and of the surgery lemma [P, Lemma 4.2, Claim 4.3] for the pair a < b = 1 hold with the following changes only.
* "min(ω_z,a)" is replaced by the operation Lower_a of Section 1 (keep the weight if it is ≤ a, otherwise take an independent sample of ν(·|(−∞,a])). The operations Set_1 and Raise_1 = max(·,1) are the old ones (the result of both is 1). A site that is a shield site of several y ∈ S gets one operation Lower_a.
* [P, Lemmas 2.4, 2.5, 2.7] are replaced by Lemmas 2, 1, 3.
The deterministic parts use only: (surgery) [P, (F1)–(F3)], that is, ω′ ≤ ω off π∪S*, ω′ ≥ ω on π, ω′ = 1 on the path in the balls and at y*, ω′ ≤ a at the other sites of the balls; ([P, Lemma 6.1]) ω′ ≤ 1, ω′ ≤ a < 1 at the shield sites, and ω′ > ω only at the partners. All this holds for the new Lower_a, for every value of ξ.
In [P, Lemma 6.2] only Set_1 on S_π = {z ∈ π : ω_z < 1} is used. There take in Lemma 2 G_{(π,S)} = {ω′ : ω′ ≤ 1 on V, ω′ = 1 on π, |Π_max^{(x)}(ω′)| ≤ 2^{δn}} for |S| ≤ s_0n, S ⊂ π. The new configuration is in this set almost surely, because ω ≤ 1 almost surely; and for ω′ ∈ G_{(π,S)} the path π is maximal in ω′, because ω′ ≤ 1. For each ω′ at most 2^{δn}e^{(n+1)H(s_0)} pairs satisfy ω′ ∈ G_{(π,S)}, and ∪G_F is contained in the event 𝓔′ of that proof; so Lemma 2 gives the same bound P(𝓔) ≤ p_1^{−s_0n}2^{δn}e^{(n+1)H(s_0)}P(𝓔′). The other parts of [P, Lemma 6.2] and [P, Lemma 6.3] use only P(1−η < ω_0 < 1) → 0, P(ω_0 > 1−η) → p_1 < 1 (η ↓ 0), P(ω_0 < −K) → 0, (M), ω ≤ 1 and independence, not that ν is atomic. So [P, Theorem 6.4], that is (T2), holds for every law with (M) whose top is an atom. ∎

## 6. What remains open
Laws with a non-integrable lower tail (only (M) and (M′) are missing; Sections 1–5 do not use integrability), and exponentially many maximal paths without the rate e^{−δn} under weaker upper moments.
