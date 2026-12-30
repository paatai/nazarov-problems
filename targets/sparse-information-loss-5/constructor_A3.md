Curated by Paata Ivanisvili

# N028, one weight, third part: all components of the m-linear Riesz transforms, p > 2: the power of the norm without the logarithm

Role: constructor A. Started 29 December 2026, 19:20 PT. Continues `constructor_A.md` (called [A], frozen) and `constructor_A2.md` (called [A2], finished).

**Status (20:20 PT, 29 December): Theorem 4: [proved], not audited.** Notes on dimension n ≥ 2, p < 2 are in `notes_A_n2.md`.

## 1. Claim

Setting and notation as in [A, Section 1]: n ≥ 1, m ≥ 2, r = mp, σ = w^{−1/(r−1)}, N_2(w) = max_{i,j}‖R_j^{(i)}‖.

> **Theorem 4.** Let p ≥ 2. For all w ∈ A_{mp} and all Λ-Carleson families 𝒮: ‖A_{𝒮,m}‖ ≤ CN_2(w)^{1+1/(m+1)}, C = C(n,m,p,Λ).

For p = 2 this is [A, Theorem 2(c)]; for p > 2 [A, Theorem 2(c)] has the additional factor log(e+N_2). The power 1+1/(m+1) is the best one by the example in [A, (7.1)]. Together with [A2, Theorem 2] no upper bound for the family of all components contains a logarithm any more.

## 2. Proof

Let p > 2, N = N_2(w). By [A, 2.2, Propositions 1 and 4(b), (c)] it is enough to show τ_2(𝒮) ≤ CN^{1+1/(m+1)} for finite η-thin 𝒮 (τ_1 ≤ CN^{1+1/(2m−1)}, 2m−1 ≥ m+1 and N ≥ c). We use the notation of [A, Section 3]: G, ℱ, c_F, 𝒮_F, X, ℳ_l, b_R = c_{F(R)}⟨σ⟩_R, T_l = Σ_{R∈ℳ_l}b_R^mw(R), and k(R), q(R), q′(R), R^♯, j(R) from [A, Lemma 5] with the ε_1 of [A, Proposition 3(b)], so that w(R) ≤ C9^{mk(R)}w(q(R)). Put 𝒯 = w(G)^{1/p′}X^m and b_* = Xw(G)^{−1/r}. By [A, (3.1)] we have to show Σ_lT_l ≤ CN^{1+1/(m+1)}𝒯.

**Known facts.** (i) T_l ≤ CN2^{l/(mp+2)}𝒯 [A, Proposition 3(b)].
(ii) 2^lΣ_{R∈ℳ′}c_{F(R)}^rσ(R) ≤ Σ_{R∈ℳ′}b_R^rw(R) ≤ 2^{l+1}Σ_{R∈ℳ′}c_{F(R)}^rσ(R) for ℳ′ ⊂ ℳ_l, because b_R^rw(R) = c_{F(R)}^rK_Rσ(R); and Σ_{R∈ℳ_l}c_{F(R)}^rσ(R) ≤ X^r.
(iii) Σ_{R∈ℳ_l}b_R^{m−1}w(R) ≤ CNw(G)^{1/p′+1/r}X^{m−1}. This follows from b^{m−1} = (b^{(m−1)r′}a^{−1/(r−1)})^{1/r′}a^{1/r} (note (r−1)r′ = r), Hölder's inequality with the weights w(R), [A, (3.5)] and [A, (3.6)].

**A localized square function.** *Let ℳ′ ⊂ ℳ_l and X′ = (Σ_{R∈ℳ′}c_{F(R)}^rσ(R))^{1/r}. Then*
 ∫_G(Σ_{R∈ℳ′}9^{mk(R)}b_R^{2m}1_{q(R)})^{p/2}w ≤ CN^p(X′)^{mp}. (2.1)
Proof. For fixed F the cubes of ℳ_{F,l} are disjoint. So the cubes R ∈ ℳ′ that contain a given point belong to different F ∈ ℱ; these F are nested, and their numbers c_F differ at least by the factors 2, 4, …. Hence φ′ = Σ_{R∈ℳ′}c_{F(R)}1_R ≤ 2sup_{R∈ℳ′}c_{F(R)}1_R and ‖φ′‖_{L^r(σ)} ≤ 2X′; also φ′ ≥ c_{F(R)} on R ∈ ℳ′. Now repeat the proof of [A, (3.9)] with φ′ in place of φ° and f_ε = Σ_{R∈ℳ′}ε_Rc_{F(R)}σ1_{q′(R)}, |f_ε| ≤ φ′σ. ∎

**Dyadic values of b_R.** For j ∈ ℤ let ℳ_{l,j} = {R ∈ ℳ_l: 2^jb_* < b_R ≤ 2^{j+1}b_*} and T_{l,j} = Σ_{R∈ℳ_{l,j}}b_R^mw(R). We claim
 (a) T_{l,j} ≤ C2^jN𝒯, (b) T_{l,j} ≤ C2^{l−jm(p−1)}𝒯, (c) T_{l,j} ≤ CN(N^p2^{−l})^{1/(p−2)}𝒯.
(a) T_{l,j} ≤ 2^{j+1}b_*Σb_R^{m−1}w(R); use (iii) and b_*w(G)^{1/r} = X. (b) b_R^m = b_R^{−m(p−1)}b_R^r; so by (ii) T_{l,j} ≤ (2^jb_*)^{−m(p−1)}2^{l+1}X^r, and b_*^{−m(p−1)}X^r = X^mw(G)^{1−1/p} = 𝒯.
(c) Let ℳ′ = ℳ_{l,j}, X′ as above, b_0 = 2^jb_*, Λ = Σ_{R∈ℳ′}9^{mk(R)}1_{q(R)}. Since b_0 < b_R ≤ 2b_0, (2.1) gives
 b_0^{mp}∫_GΛ^{p/2}w ≤ CN^p(X′)^r. (2.2)
By (ii) and w(R) ≤ C9^{mk(R)}w(q(R)), (X′)^r ≤ 2^{−l}(2b_0)^rΣ_{R∈ℳ′}w(R) ≤ C2^{−l}b_0^r∫_GΛw. So
 ∫_GΛ^{p/2}w ≤ C_1Υ∫_GΛw, Υ = N^p2^{−l}.
Let λ = (2C_1Υ)^{2/(p−2)}. Then ∫_{Λ>λ}Λw ≤ λ^{1−p/2}∫Λ^{p/2}w ≤ ½∫_GΛw. All sums are finite; so
 ∫_GΛw ≤ 2∫_{Λ≤λ}Λw ≤ 2λ^{1/2}∫_GΛ^{1/2}w ≤ 2λ^{1/2}(∫_GΛ^{p/2}w)^{1/p}w(G)^{1/p′} ≤ Cλ^{1/2}N(X′)^mb_0^{−m}w(G)^{1/p′},
the last step by (2.2) (r/p = m). Finally T_{l,j} ≤ (2b_0)^mΣ_{R∈ℳ′}w(R) ≤ Cb_0^m∫_GΛw ≤ CΥ^{1/(p−2)}N𝒯, since X′ ≤ X. This is (c).

**Summation.** Let l_0 be the real number with 2^{l_0} = N^{(mp+2)/(m+1)}. By (i), Σ_{l<l_0}T_l ≤ CN2^{l_0/(mp+2)}𝒯 = CN^{1+1/(m+1)}𝒯. Let l = l_0+λ_1, λ_1 ≥ 0, and D = N^{1+1/(m+1)}2^{−λ_1/(p−2)}. Since p−(mp+2)/(m+1) = (p−2)/(m+1), (c) says T_{l,j} ≤ CD𝒯 for all j. By (a), the j with 2^j ≤ D/N contribute at most CD𝒯. By (b), the j with 2^{jm(p−1)} ≥ 2^l/D contribute at most CD𝒯. Here D/N = N^{1/(m+1)}2^{−λ_1/(p−2)}, and
 2^l/D = N^{(mp+2−m−2)/(m+1)}2^{λ_1(1+1/(p−2))} = (N^{1/(m+1)}2^{λ_1/(m(p−2))})^{m(p−1)}.
So between them there are at most 2+λ_1(1+1/m)/(p−2) numbers j. Hence T_l ≤ C(1+λ_1)2^{−λ_1/(p−2)}N^{1+1/(m+1)}𝒯, and the sum over the l ≥ l_0 is at most CN^{1+1/(m+1)}𝒯. ∎

**Remark.** The point is that a class K_R ≈ 2^l with large l can be extremal only for few overlapping cubes: Λ ≤ C(N^p2^{−l})^{2/(p−2)} on most of its mass. For the family (M1) the same computation gives no decay in l; there we do not know whether the logarithms in [A, Theorem 1(c)] are necessary.

*Steps to attack:* (2.1): φ′ ≥ c_{F(R)} on R^♯ ⊂ R and the geometric growth of c_F; (c): the use of the lower bound K_R ≥ 2^l in (ii); the exponents in the summation.
