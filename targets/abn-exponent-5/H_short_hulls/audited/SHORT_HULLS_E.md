Curated by Paata Ivanisvili

# N131: all pairs S, T with short hulls, any number of components, no lower bound for the defects (line E)

**Status.** 30 December 2026. Complete proof relative to LEVELS_ONLY_E.md ("[LO]": Theorem 1, Lemma 1, Lemma 3, Proposition 4), FEW_COMPONENTS_E.md ("[FC]") and the reflection theorem (Corollary W1 of `../energy/weighted_reflection.md`). The last step is one inequality (Q4) for levels of two intervals and the table Φ of [LO]; it is checked in floating point with safety factors for e ≥ 10^{−14} and proved by hand for e ≤ 10^{−14}.

**Theorem.** *Let S, T be finite unions of intervals with |hull S| ≤ 1.08·|S| and |hull T| ≤ 1.08·|T|. Then A(S,T) ≤ ½|S||T|.*

The numbers of components are arbitrary, tiny gaps and tiny pieces are allowed, and S, T may be arbitrarily close to intervals. So this contains a neighbourhood of the extremal pairs (intervals) that does not depend on the number of components.

## 0. Notation
|S| = |T| = 1 by scaling; h = 1.08; H_S = |hull S|, M_S = 2max u_S, d(S) = 1−M_S. Window, Γ(J), μ(J) (gap length and mass outside of the window J), outer mass: as in [LO]; e(J) = the total length of the gaps inside J = H_S−1−Γ(J). W(m;g) = the level of the block of length 1−m in [1−m|g|m], m ≤ ½. It decreases in g, and in m ≤ ½. [Let m < m′ ≤ ½. In the interval of length 1+g move the gap g from the outer mass m′ to m; with respect to the centre c of the smallest interval that contains both gaps the new set is the polarized one, because the part beyond the gaps has the length m ≤ 1−m′; polarization increases u_T on the preferred side.] The level of the other block is smaller.
 m_# = .2−.8(h−1) = .136, Ψ(e) = 1−W(m_#;e), nondecreasing in e.
 For 0 < m ≤ m_# let G*(m,e) be the smallest g for which the level of the block of length 1+e−m in [1+e−m|g|m] is ≤ 1 (∞, if there is none); it is nondecreasing in e.
 Ξ(e) = inf{e+2G*(m,e)+Φ(m) : 0 < m ≤ m_#}, nondecreasing in e. Φ is the table of [LO] for λ_0 = .8182.

*Suppose now that 2A(S,T) > 1, H_S, H_T ≤ h.* All statements below hold for S and, with exchanged roles, for T.

## 1. Three facts
**(1.1)** M_S > .89 and M_T > .89, that is d(S), d(T) < .11. [[LO], Theorem 1 for the pair (.89,1.08).]
**(1.2)** For every window J of S with μ(J) ≤ .35: d(T) < e(J)+Φ(μ(J)). [S is failing in the sense of [LO] with respect to M = M_T, H = H_T; λ = M_T/H_T > .89/1.08 > λ_0. Proposition 4: Γ(J)−η ≤ Φ(μ(J)) with η = H_S−1/M_T. As Γ(J) = H_S−1−e(J), this is 1/M_T−1 ≤ e(J)+Φ(μ(J)), and d(T) < 1/M_T−1.]
**(1.3)** Let J be a window of S such that S reaches at most |J|/3 beyond J on both sides. Then the level of J in S∪J is > 1. [S∪J has the component J and |S∪J| = 1+e(J). S ⊂ S∪J gives A(S,T) ≤ A(S∪J,T), and Corollary W1 gives 2A(S∪J,T) ≤ 2max u_{S∪J}. The maximum is attained on J: a point x > β = max J of S∪J has x ≤ β+|J|/3; reflect at c = β−|J|/3: the part of S∪J to the right of c is mapped into J, so u_{S∪J}(x) ≤ u_{S∪J}(2c−x), 2c−x ∈ J; the same on the left.]

## 2. The window J° and two inequalities
Let a be a component of S of level M_S. Start with J = a. As long as S reaches more than |J|/3 beyond J on some side, add to J the next component on the side on which the reach is larger. The process ends (at hull S at the latest) with a window J° as in (1.3). Put e_S = e(J°).

**(2.1)** *All gaps inside J° have outer mass > m_#.* When a component is added on a side with reach r (measured from J, the gap before the component included), r > |J|/3 and the reach on the other side is ≤ r; so |J| ≥ H_S−2r, 3r > H_S−2r, r > H_S/5. The outer mass of the gap is r minus the gaps beyond J on this side, so it is > H_S/5−(H_S−1) = 1/5−(4/5)(H_S−1) ≥ m_#.

**(2.2)** *0 < e_S ≤ h−1 and d(S) ≥ Ψ(e_S).* If e_S = 0, then J° = a, S∪J° = S, and (1.3) says M_S > 1, which is false. Let R, L be the total lengths of the gaps inside J° on the right and on the left of a, R+L = e_S. [LO], Lemma 1 (b = a, the gaps outside of J° are closed): M_S is at most the level of the middle block of [y_2|L|1−y_1−y_2|R|y_1] for some y_1, y_2 > m_#. For fixed y_1, y_2 this level is a convex function of (L,R) ([FC], Theorem 1), so on the segment L+R = e_S it is at most its value at one of the two ends, where one outer block is joined to the middle one: the level of the block of length 1−m in [1−m|e_S|m] for some m > m_#. If m ≤ ½, this is W(m;e_S) ≤ W(m_#;e_S). If m > ½ and 1−m ≥ m_#, reflection at the centre of the gap shows that the level is at most that of the longer block, W(1−m;e_S) ≤ W(m_#;e_S). If 1−m < m_#, the level is at most the one of the interval of length 1+e_S at a point with distance < m_# from its end, that is < 2(m_#(h−m_#))^{1/2} < .75, which contradicts (1.1).

**(2.3)** *d(T) < Ξ(e_S).* Let 0 < m ≤ m_# with g := G*(m,e_S) < ∞. For x ≥ 0 let r(x), l(x) be the total length of the gaps of S on the right, left of J° with outer mass > x; these are nonincreasing, right-continuous step functions.
 (i) *For 0 < x < m it is impossible that r(x) ≥ g and l(m−x) ≥ g; r(m) ≥ g is impossible, and so is l(m) ≥ g.* In S∪J° (measure 1+e_S, component J°) shorten the gaps counted in r(x) and in l(m−x) to the total length g on each side, close all others and use [LO], Lemma 1, for the component J°: its level is at most that of the middle block of [y_2|g|1+e_S−y_1−y_2|g|y_1], y_1 > x, y_2 > m−x (y_1, y_2 ≤ |J°|/3), hence at most that of the middle block of [m−x|g|1+e_S−m|g|x], and this is at most the level of the long block of [1+e_S−m|g|m], which is ≤ 1 by the definition of g. [(M4) of [LO] and (M5): among the splittings of the mass m the one-sided one gives the largest level.] But by (1.3) the level of J° in S∪J° is > 1. The one-sided cases in the same way.
 (ii) *There are m_1+m_2 = m, m_1, m_2 ≥ 0, with r(m_1) < g and l(m_2) < g.* Let m_1 = inf{x ∈ [0,m] : r(x) < g}; then r(m_1) < g. If m_1 = 0, use l(m) < g. If m_1 > 0, r(x) ≥ g for x < m_1, so l(m−x) < g by (i), and x ↑ m_1 gives l(m−m_1) < g.
 (iii) Let J′ be the window that ends on the right before the first gap with outer mass ≤ m_1 and on the left before the first one with outer mass ≤ m_2. By (2.1) and m ≤ m_# it contains J°. μ(J′) ≤ m, e(J′) ≤ e_S+2g. So (1.2) for J′ gives d(T) < e_S+2G*(m,e_S)+Φ(m). ∎

*The idea:* if the pieces outside of J° had more than about e_S of the mass at a visible distance, filling the gaps of J° would be paid by them (1.3); so almost all of the gap length outside of J° lies beyond tiny masses, and tiny masses cannot carry long gaps (Proposition 4). So T is very close to an interval, d(T) ≲ e_S^{2/3}. But a gap in the middle costs d(S) ≳ 1/log(1/e_S). For both sets together this is a contradiction:

## 3. End of the proof
By symmetry let e_S ≥ e_T. (2.3) with exchanged roles and the monotonicity of Ξ give d(S) < Ξ(e_T) ≤ Ξ(e_S); by (1.1) d(S) < .11; by (2.2) d(S) ≥ Ψ(e_S). This contradicts
 (Q4) Ψ(e) ≥ min{.11,Ξ(e)} for 0 < e ≤ h−1. ∎

**(Q4) for e ≤ 10^{−14}.** *(i)* A block b of length y at the distance g from a block of length ≤ 1 (no others, y ≤ g) has the level ≤ y(1+.66(1+y/g)^{1/2}g^{−1/2}): on the long block u ≤ 1.01(s+g+y)^{1/2}, s = the distance from its inner end (compare with the hull); so (1/π)∫u(w)(z−w)^{−2}dw ≤ (1.01/π)(1+y/g)^{1/2}∫_0^∞(s+g)^{−3/2}ds for z ∈ b; multiply by 2∫G_b ≤ y.
*(ii) G*(2e,e) ≤ 100e.* Let y = 2e, g = 100e. At a point x of the long block I (length 1−e) 2u(x) ≤ 2u_I(x)+w_bP_x(X_{τ_I} ∈ b), w_b ≤ .14√e by (i). If x has distance ≥ .01 from the ends, the harmonic measure of b is ≤ (y/π)(g·.01)^{−1/2} ≤ .64√e, and 2u(x) ≤ 1−e+.09e < 1. Otherwise 2u(x) ≤ .2+.14√e < 1.
*(iii)* For windows with μ(J) ≤ μ ≤ 2·10^{−14}: G := Γ(J)−η ≤ 3.1μ^{2/3}. Otherwise [LO], Lemma 3, and (i) with g = c_0 := .77μ^{2/3} ≤ G/4 (much larger than μ) give λG/2 < .7μc_0^{−1/2} ≤ .8μ^{2/3}, so G < 2μ^{2/3}, a contradiction. So one may use 3.1(2e)^{2/3} instead of Φ(2e) in (2.3) with m = 2e, and Ξ(e) may be replaced by 201e+3.1(2e)^{2/3} ≤ 8e^{2/3}.
*(iv) Ψ(e) ≥ .33/(ln(2/e)+1)−e.* Let g = e, I the interval of length 1+g, Z the gap (at the distance m_# from one end), T = I∖Z. u_T(x) = u_I(x)−E_x[u_I(X_{τ_T})] ≤ u_I(x)−P_x(X_{τ_T} ∈ Z)·min_Zu_I, min_Zu_I ≥ (m_#(1−m_#))^{1/2} > .34. If 2u_I(x) ≤ .9, there is nothing to show. Otherwise the Green function (1/π)ln[(1−ξζ+((1−ξ²)(1−ζ²))^{1/2})/|ξ−ζ|] of I (coordinates in (−1,1)) is ≥ .16 for z ∈ Z, and ≤ (1/π)ln(1/|w−z|)+.01 between points of Z; so P_x(X_{τ_T} ∈ Z) ≥ ∫_ZG_I(x,z)dz/sup_{w∈Z}∫_ZG_I(w,z)dz ≥ .49/(ln(2/g)+1).
As e^{2/3}(ln(2/e)+1) increases for e ≤ 10^{−14} and is < 2·10^{−8} there, (iv) is larger than 8e^{2/3}. ∎

## 4. The computation
`code/levels_only/verify_short2.c` with `tab_.8182.txt`: e runs through cells [e_−,1.12e_−] from 10^{−14} to h−1; .999·Ψ(e_−) is compared with min{.11,1.001·Ξ(e_+)}; the infimum over m is taken over a geometric grid in (0,m_#] (any m gives a valid bound); the level in the definition of G* is computed for the splittings m = m_1+m_2 with shares 0, .03, .2, .5, and the largest one is used. Result for h = 1.08: the inequality holds in all cells, the smallest quotient is 1.0087 (at e = .032; the factors .999, 1.001 included). (M5) was tested on 4000 random samples with 20 splittings each (`splitmax.c`): the maximum was always at the one-sided splitting. An earlier, simpler version of the argument (Ψ with e/2, both sides of J° with the same m) gives h = 1.06 with the quotient 1.054 and h = 1.05 with 1.22 (`verify_short.c`).
The pair (M,H) = (.89,1.08) in (1.1): `verify_center .89 1.08 tab_.8182.txt .02 .5` (contradiction at m = .04, .0250 > .0190).
*What limits h:* (2.1), (2.2) use only the mass on one side of J°. [numerical] For hulls ≤ 1.4 all sets S satisfy one of: [LO], Theorem 1, for a window; the reflection test J⁺⁺ of line A with the price |hull T|·max u_S; the bound B⁺ for one gap. So a larger constant should be possible with the same scheme.
