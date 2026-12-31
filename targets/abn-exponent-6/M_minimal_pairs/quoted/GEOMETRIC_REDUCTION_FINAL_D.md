Curated by Paata Ivanisvili

**Quoted text (integrator, 30 December 2026).** Only Section 1 (definitions, rules (K1)–(K3)) and the steps (i), (ii), (iii) of the proof of Theorem 1 are used by `../MINIMAL_PAIR_REDUCTION_v2.md`; the hostile auditor of that text checked these steps there. This text has no other check. The inequality (G) is not proved, and it is false for some sets (Section 3.3); Section 3 is numerical.

# N131: outside of the region of nearly intervals the whole problem follows from ONE inequality for ONE finite union (line D)

**Status.** 30 December 2026. *Proved:* Theorem 1 (the reduction), relative to `BOUND_FINAL_D.md` ("[B]"), `DEFECT_FINAL_D.md` ("[Dδ]") and `../energy/NEAR_MIRRORS_FINAL_A.md` ("[J]", Theorem J⁺⁺). *Not proved:* the inequality (G); so A(S,T) ≤ ½|S||T| for all pairs is NOT proved here. *Numerical:* (G) holds with a margin ≥ .055 for all sets found with d(S) ≥ .1; for smaller d(S) no exception was found as long as all lengths and gaps are ≥ .0015 (longest component = 1). *False:* (G) for extremely small d(S) (Section 3.3); so for pairs of nearly intervals other theorems are needed (`SMALL_PARTS_FINAL_D.md`, `../energy/NEAR_PAIRS_FINAL_A.md`).
The reduction uses no induction, no "good" sets, no multiplier, no levels-only theorem; (G) contains no t and no partner: it is a statement about lengths, gaps and Martin functions of one set.

## 1. Numbers attached to one set

S = S_1∪…∪S_n is a finite union, n ≥ 2, T the partner; u_S, m(S) = max u_S, d(S) = 1−2m(S)/|S| as in [Dδ]. Let 0 ≤ δ ≤ 1. A number c is a *δ-bound* of S_i if A_y(S,T) ≤ c|T| uniformly on S_i for all T with d(T) ≤ δ; (κ,β) is a *δ-pair* of S if A_ξ(T,S) ≤ κu_T(ξ)+β|T| uniformly on T for all these T. (δ = 1: all T.) The following δ-bounds and δ-pairs are known; let c_i(δ) be the smallest δ-bound of S_i and Π(δ) the set of all δ-pairs that they give in finitely many steps.

(K1) *Groupings.* Let I be the hull of a group of consecutive components, h_1 = |I|, and let the other components be grouped into clusters with hulls K_2, …, K_P that are disjoint from each other and from I, σ_i = |K_i| ≤ h_1, M = max σ_i. Take Σ = I∪K_2∪…∪K_P (intervals; S ⊂ Σ), and ζ_δ(τ), β_δ(τ_*) from [Dδ], Theorem 1δ, for Σ. Then
 for S_j ⊂ K_i: ½∫_0^{σ_i}ζ_δ dτ, ½σ_iζ_δ(0), β_δ(τ_*); for S_j ⊂ I: ½h_1ζ_δ(0), ½(h_1−M)+β_δ(τ_*); δ-pair (h_1−M,β_δ(τ_*)), τ_* ∈ [0,M].
(K2) *One interval.* The pair (|hull S|,0), and for every group of consecutive components with hull I the pair (|I|,c), where c is the largest known δ-bound of the components outside of I.
(K3) *Removal.* If R is a union of components with known δ-bounds ≤ c, then every δ-bound (δ-pair (κ,β)) of S∖R gives the δ-bound c+(·) (the δ-pair (κ,c+β)) of S.

*Why they hold.* (K1): S ⊂ Σ implies A_y(S,T) ≤ A_y(Σ,T) and A_ξ(T,S) ≤ A_ξ(T,Σ), and A*_+(K) = ½|K| for an interval; the rest is Theorem 1δ (a)–(d), and u_T ≤ ½|T|. (K3) is Lemma 3 of [B] (the partner is fixed in its proof). (K2): A_ξ(T,I) = |I|u_T(ξ) for an interval I, and (K3).

**The number h_*(S).** δ_0 = 1, δ_{k+1} = max{0, inf{1−(1−2β)/κ : (κ,β) ∈ Π(δ_k)}} (κ = 0: −∞ if 2β ≤ 1, otherwise omitted), replaced by δ_k if it is larger; h_*(S) = lim δ_k. By (K2) h_*(S) ≤ 1−|S|/|hull S|.

**The number 𝒥(S,δ).** Let J be the hull of a group of consecutive components, L = |J|, m_J its centre, N the components outside of J that lie within L/3 of J, F the other ones. Let ℓ be the weight (1.1), (1.2) of [J] on ℝ∖(J∪N) for the interval J (after the change of variable y → (y−m_J)/L), the components S_i of F and the values β_i = c_i(δ), h = ½−|x_1| with x_1 = (x−m_J)/L. Put
 𝒥_J(S,δ) = max{ max_{S_i⊂F}c_i(δ), max_{|x−m_J|≤L/6}[u_{J∪N}(x)+E_xℓ(X_τ)] } (exit from J∪N), 𝒥(S,δ) = min_J𝒥_J(S,δ).

## 2. The reduction

**(G) for S:** *if d(S) ≤ h_*(S), then 𝒥(S,h_*(S)) ≤ ½|S|.*

**Theorem 1.** *Let 0 ≤ d_0 < 1, and let (G) hold for all finite unions S with n ≥ 2 components and d(S) ≥ d_0. Then A(S,T) ≤ ½|S||T| for all finite unions S, T, except possibly for pairs with the following property (after an exchange of S and T, if necessary):*
 (2.1) d(S) < d_0, d(S) ≤ h_*(S), d(T) ≤ h_*(S), d(S) ≤ h_*(T).
*(For d_0 = 0 there is no exception.)*

*Proof.* If S or T is an interval, the inequality is known (A(I,T) = |I|m(T)). Let both have at least two components.
*(i) If d(T) > h_*(S), then A(S,T) ≤ ½|S||T|.* Let |S| = 1. There is k with δ_{k+1} < d(T) ≤ δ_k (δ_0 = 1 > d(T), δ_k ↓ h_*(S)). So there is (κ,β) ∈ Π(δ_k) with 1−(1−2β)/κ < d(T) (or κ = 0, 2β ≤ 1), i.e. ½κ(1−d(T))+β ≤ ½. As d(T) ≤ δ_k, the pair may be used for T: A(S,T) ≤ κm(T)+β|T| = |T|(½κ(1−d(T))+β) ≤ ½|T|.
*(ii) If d(T) ≤ h_*(S) and 𝒥(S,h_*(S)) ≤ ½|S|, then A(S,T) ≤ ½|S||T|.* The numbers c_i = c_i(h_*(S)) are bounds for this T. Let J be a group with 𝒥_J ≤ ½|S|, S′ = J∪N∪F ⊃ S. A function F_t ∈ PW_{tT} with ∫_{ℝ∖S}|F_t|² ≤ 1 is ≤ C_εe^{πt(c_i|T|+ε)} on S_i ⊂ F, and L²-bounded off S′. These are the hypotheses that the proof of Theorem J⁺⁺ uses for the set J∪N with the weight ℓ. So for x ∈ J with |x_1| ≤ 1/6 and for x ∈ N part (a), and for the other points of J part (b) with x_1 = ±1/6 (ϱ = ⅓) gives A_x(S,T) ≤ |T|𝒥_J; on F A_x(S,T) ≤ c_i|T| ≤ |T|𝒥_J.
*(iii) Conclusion.* Assume A(S,T) > ½|S||T|. By (i) for (S,T) and for (T,S) d(T) ≤ h_*(S) and d(S) ≤ h_*(T). If d(S) > h_*(S) and d(T) > h_*(T), then d(T) ≤ h_*(S) < d(S) ≤ h_*(T) < d(T), a contradiction. So one of the two sets, call it S, has d(S) ≤ h_*(S). If d(S) ≥ d_0, then (G) for S and (ii) give a contradiction. So d(S) < d_0, and (2.1) holds. ∎

*Remarks.* (1) Any other proved δ-bounds and δ-pairs may be added in the definitions of c_i and Π, and any other proved test in the place of 𝒥; Theorem 1 remains true. (2) By (K2), sets with d(S) > 1−|S|/|hull S| need no work. (3) If all components lie within |K|/3 of one component K, then 𝒥 ≤ max u_S ≤ ½|S|, so (G) is true.

## 3. Numerical evidence for (G) [no proof]

**3.1. Program:** code_D/geoH2.py, geoH4.py (contents: ubdH2.py). All bounds are used in the direction in which they are proved: the logarithmic term of β_δ is replaced by a slightly larger expression (compared with the exact integral in bdel.py on 1750 random parameters: exact/used between .79 and 1.00), δ is rounded upwards, exits through N cost the largest c_i. The integral ∫ζ_δdτ is computed with a midpoint rule (error at most +.3%, midchk.py), Martin functions in ordinary floating point arithmetic. Only groups J that contain the longest component are tried. Let
 w(S) = min{h_*(S)−d(S), 2𝒥(S,h_*(S))/|S|−1}; (G) follows from w(S) < 0.
**3.2. Results.** Hill climbing with restarts; longest component 1, k further components, lengths and gaps ≥ e^{−6.5} (k ≤ 2), e^{−6} (k = 3, 4), e^{−5.5} (k = 5, 6), e^{−5} (k = 8); single gaps up to 100, 20, 20, 6, 4, 4, 3. No set with w(S) ≥ 0 was found. Largest values:

| k | 1 | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|
| w, sets with d(S) ≥ .1 | −.098 | −.065 | −.055 | −.055 | −.056 | −.057 | −.070 |
| number of sets computed | 198 000 | 61 000 | 43 000 | 38 000 | 28 000 | 13 000 | 4 000 |

(In all cases the maximum is attained at d(S) ≈ .1.) For all sets, w/d(S): −.59, −.20, −.33, −.38, −.43 for k = 1, …, 5. The value for k = 3, …, 6 is the same within .002, so it does not seem to deteriorate with the number of components; for k = 8 the search is short. *Critical sets with d(S) ≈ .25:* [0,1]∪C∪(small components near C), |C| ≈ .25–.33, distance ≈ .1–.3, or C on the other side: w ≈ −.08 to −.1; two different windows J and h_* have nearly the same value there. *Many short components* (dust.py; one or two clouds with 8, 10, 14 components of variable density, with or without a further long component): w/d ≤ −.4.

**3.3. (G) is false for extremely small sets.** Let K = [0,1], S = K∪C_1∪C_2∪C_3, C_1 of length aε at distance ε from K, C_2, C_3 of length sε with a gap .05sε at distance 1000 from K. With the formulas of first order in ε (tiny2.py) the largest value of w(S)/ε over a, s is −.004 for ε = 10^{−4}, but **+.011 for ε = 10^{−5}** (a = .013, s = .49), +.020 for ε = 10^{−6}. *Reason:* the best bound for C_2∪C_3 by hull lengths is 2.5% larger than the fair share ½|C_2∪C_3|; the weights of [J] tend to 1 at large distances; the deficit of K∪C_1 is only ≈ aε; and C_1 is removed at a small price only if a ≲ 2ε^{1/2}. Clusters with more components may fail already for larger ε. The bounds by mass (Theorem 1δ(d) for clusters that are known to be good) avoid this; I did not use them in the definition of (G), because in the proof of Theorem 1 the two sets may be exchanged and T is arbitrary (the set Z_1 in the proof of [B], Theorem 1(d), may have more components than the partner; so an induction on the number of components does not work without a new idea).

**3.4. Simpler systems.** (1) With contents for all partners (δ = 1) and 1−|S|/|hull S| in the place of h_*(S), (G) fails also for large d(S): w = +.095 for [−5.906,−5.898]∪[0,1]∪[1.184,2.102]. (2) With groupings by one gap level only, contents min{½|K_i|ζ_δ(0),β_δ(0)}, and with (K2), (K3) (geos3.py; clusters by mass): no exception up to 5 further components; the largest w/d found increases with the number (−.22, −.13, −.12 for 3, 4, 5). (3) The same without (K3): −.02 for 4 further components. (4) With contents ½|K_i|ζ_δ(0) only: fails (w = +.076 for [0,1]∪[1.72,2.10]).

## 4. What remains
(a) *A proof of (G) for d(S) ≥ d_0, say d_0 = .1.* Finitely many components of length ≥ ε in a bounded hull form a compact family with a definite margin (accessible to a verified computation); many short components with a non-negligible total mass need a comparison (their contents are small compared with their mass); at large distances the contents tend to the ideal values.
(b) *The pairs (2.1)*, d(S) < d_0 and d(T) ≤ h_*(S): S is an interval up to small gaps and small components, and T has a small defect, too, if h_*(S) is small. For extremely small defects: `SMALL_PARTS_FINAL_D.md` (bounded hull, η_0 not explicit), `../energy/NEAR_PAIRS_FINAL_A.md` (fixed number of components). Between these theorems and d_0 = .1 one can use (G) (numerically true for lengths ≥ .0015) or contents by mass.
