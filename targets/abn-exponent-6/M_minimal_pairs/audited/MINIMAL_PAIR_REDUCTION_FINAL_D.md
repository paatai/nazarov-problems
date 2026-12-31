Curated by Paata Ivanisvili

# N131: the finite case follows from one inequality (G_m) for one finite union, without an exceptional region (line D)

**Status.** 30 December 2026. *Proved:* Lemma 1 (nested contents), Proposition 1′ (tail sums) and Theorem 2 (the reduction), relative to `MASS_CONTENTS_FINAL_D.md` ("[MC]"), `GEOMETRIC_REDUCTION_FINAL_D.md` ("[GR]"), `CLUSTER_GAPS_FINAL_D.md` ("[CG]", formula (1.1)), and the reflection theorem J⁺⁺ (`../energy/NEAR_MIRRORS_FINAL_A.md`) or J\* (`../energy/REFLECTION_RANGES_FINAL_A.md`). *Not proved:* (G_m). So the inequality A(S,T) ≤ ½|S||T| for all finite unions is NOT proved here. *Numerical:* Section 3; no exception is known, also for very small pieces.
*Difference to [GR].* There all bounds were universal, and (G) was false for extremely small d(S). For a minimal pair contents by mass are allowed ([MC], Corollary 3); with them the exceptional region disappears in the tests, and Theorem 2 has no exception.

A *minimal pair* (S,T): A(S,T) > ½|S||T|, and A(S′,T′) ≤ ½|S′||T′| whenever #S′+#T′ < #S+#T. If the finite case is false, a minimal pair exists. Both sets have at least two components.

## 1. Nested contents

**Lemma 1.** *Let S be grouped into clusters K_1,…,K_P, P ≥ 2, with disjoint hulls, let ζ = ζ_δ (δ = d(T)) or ζ = V(g+M)/g be the number of [MC], Theorem 1, for this grouping, and let C be a union of components of K_i. Suppose that A_y(K_i,Z) ≤ c|Z| uniformly on C for all finite unions Z with #Z ≤ #T. Then A_y(S,T) ≤ cζ|T| uniformly on C.*
*Proof.* Let H ∈ 𝓕(t;T,S) (frequencies in tS, |H| ≤ 1 off T), H_i its part with frequencies in tK_i. By [MC], Theorem 1 (with S as Σ and T as the partner), for every η, ε > 0 |H_i| ≤ Ce^{εt} off an open set Z ⊃ T with at most #T components, |Z| ≤ (ζ+η)|T|. As in the proof of [MC], Corollary 2, multiply H_i(x) by sin(πκtx)/(πκtx), centred at an arbitrary point: the product has its frequencies in t(K_i+[−κ,κ]) and is square integrable off Z with the norm ≤ C(κ)e^{εt}. The hypothesis for K_i (stable under small thickenings, as always) bounds its part with frequencies in t(C+[−κ,κ]) by exp(πt(c|Z|+o(1))). Let κ, η, ε → 0 and use Lemma 5 of [B]. ∎
So the content of C inside an isolated cluster is the content in this cluster alone, times ζ; the rest of S enters only through ζ. With C = K_i and c = ½|K_i| this is Corollary 3 of [MC].

**Proposition 1′ (tail sums).** *Let (S,T) be a minimal pair. Group S into clusters K_1,…,K_P, P ≥ 2, with disjoint hulls and mutual distances ≥ g; let h_1 ≥ h_2 be the two largest hull lengths, ζ = ((1+h_1/g)(1+h_2/g))^{1/2} (or ζ = ζ_δ, δ = d(T)), and let m_1 ≥ m_2 ≥ … ≥ m_P be the measures of the clusters in decreasing order. Then for every j = 1,…,P*
 Σ_{i≥j}m_i < ζ·m_j, *hence* Σ_{i≥j}m_i ≤ |S|(1−1/ζ)^{j−1}.
*Proof.* By [MC], Corollary 3, the content of the i-th cluster is ≤ ½m_iζ. For j = 1: A(S,T) ≤ ½m_1ζ|T|, and A(S,T) > ½|S||T|. For j ≥ 2 remove W, the union of the clusters number j,…,P, at once ([B], Lemma 3, for the fixed partner T): A(S,T) ≤ ½m_jζ|T|+A(S∖W,T) ≤ ½(m_jζ+|S|−|W|)|T|. So |W| < ζm_j. With s_j = Σ_{i≥j}m_i this says s_{j+1} = s_j−m_j < s_j(1−1/ζ). ∎
So at every gap level the masses of the clusters decrease geometrically. Examples: N clusters of equal measure and hull ℓ at distances ≥ κℓ are possible only if N < 1+1/κ; outside of the main cluster one cluster has at least the part 1/ζ of the outer mass. The same holds for T. (The statement is strict; with the multiplier in the place of the removal one gets a better factor for clusters that are far from the points where A_x(S,T) is large, see [CG].)

## 2. The reduction

Let (S,T) be a minimal pair, δ ∈ [0,1]. δ-bounds and δ-pairs of S as in [GR], Section 1, but only for partners T with d(T) ≤ δ *for which (S,T) is a minimal pair*. To the rules (K1), (K2), (K3) of [GR] we add
(K4) *mass:* for every grouping of S into clusters K_1,…,K_P the δ-bound ½|K_i|ζ_δ for the components of K_i;
(K5) *nested contents:* Lemma 1, where c is any bound for C as a part of K_i alone that holds for all partners with at most #T components [for example ½|C′|ζ_1 for a cluster C′ ⊃ C in a grouping of K_i, or a bound by hull lengths].
[(K3) for a minimal pair: if R is removed, the bounds for S∖R are used for the pair (S∖R,T) with fewer components; all rules hold for it, because every pair with fewer components than (S,T) satisfies the inequality.]
Let c_i(δ), Π(δ), h_*(S) be the numbers of [GR] with these rules, and 𝒥(S,δ) the reflection bound of [GR] (with J⁺⁺ or J\*). Let finally
 ℳ(S,δ) = the smallest number of the form max{max_{x∈R°}[½|R|+(½|R|Hγ)^{1/2}+¼Hγ+ψ(x)], max_{L}c_i(δ), max_{R∖R°}c_i(δ)}
over all runs L of consecutive components, R = S∖L ≠ ∅, all b > c, with β = max_Lc_i(δ), γ = β/J(c,b), ψ as in [CG], H = |hull S|, and all unions R° of components of R. (|T| = 1; by [CG], (1.1), A(S,T) ≤ ℳ(S,δ)|T| if d(T) ≤ δ; for the components in R∖R° and L the contents are used directly.)

**(G_m) for S:** *if d(S) ≤ h_*(S), then min{𝒥(S,h_*(S)), ℳ(S,h_*(S))} ≤ ½|S|.*

**Theorem 2.** *If (G_m) holds for all finite unions S with at least two components, then A(S,T) ≤ ½|S||T| for all finite unions S, T.*
*Proof.* Otherwise there is a minimal pair (S,T); (T,S) is minimal, too. Steps (i), (ii), (iii) of the proof of Theorem 1 of [GR] apply with d_0 = 0: (i) if d(T) > h_*(S), a δ_k-pair gives A(S,T) ≤ ½|S||T|; the same with S and T exchanged; (iii) so one of the two sets, call it S, has d(S) ≤ h_*(S), and its partner has d(T) ≤ h_*(S); (ii) by (G_m) and Theorem J⁺⁺ (J\*), or by [CG], (1.1), A(S,T) ≤ ½|S||T|. A contradiction. ∎

*Remark.* (G_m) does not refer to T: the hypothesis "minimal" is used only to allow the rules (K4), (K5) and ℳ. By [CG], Theorem 1, only sets S have to be considered in which every gap is shorter than h_1(4+½log^+(1/(100ϑ))).

## 3. Numerical tests of (G_m) [no proof]

Program code_D/geoM2.py: rules (K1)–(K4), tests h_*, J\* (program of A) and J⁺⁺, ℳ; only proved bounds are used. (K5) is not used. w(S) = the smallest of h_*(S)−d(S), 2𝒥/|S|−1, 2ℳ/|S|−1. Hill climbing for w/d(S), longest component 1, k further components:

| k | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| lengths and gaps ≥ | e^{−6.5} | e^{−10} | e^{−10} | e^{−6.5} | e^{−7} | e^{−6} |
| largest w/d(S) found | −.59 | −.27 | −.25 | −.29 | −.27 | −.23 |
| number of sets | 100 000 | 207 000 | 260 000 | 80 000 | 49 000 | 33 000 |

(k = 1: value of [GR] and of a short run here. k = 8 was only touched.) Clouds of tiny components (code_D/dustM.py, dustL.py: one or two clouds of variable density, with or without a second long component): with the same contents as above ≤ −.25 for 7–15 components. The contents by hull LEVELS (Theorem 1δ with τ > 0) are needed for this: with contents by one gap level, mass and removal only, the value is −.08 for a cloud of 12 components in front of a second long component ([0,1], 12 pieces in [1.16,1.50], [1.54,1.69]).

No set with w ≥ 0 was found. In contrast to [GR], the quotient w/d stays below −.2 also for pieces of the length 5·10^{−5} (k = 2, 3). The three tests have nearly equal values at the critical sets.

## 4. What is missing for a proof of (G_m)
Every number in (G_m) is explicit for a given S; the difficulty is the arbitrary number of components. Two tools that are independent of this number: contents by mass and nested contents (this file), and, if the hull of the partner is bounded, the removal of all components C with max_Cu_S ≤ κ at the price κ·|hull T| (paid once); the remaining components of a far part of mass f with u_S > κf lie in at most C/κ intervals of length 4f (`SMALL_PARTS_FINAL_D.md`, Lemma 2). For small far parts this gives everything (SMALL_PARTS); for far parts of size comparable with 1 an estimate with good constants is missing.

*Version 2 (20:04).* Only the numbers in Section 3 were changed (longer searches; the value −.14 for clouds in version 1 was too small in absolute value: with the simple contents −.08 occurs). Statements and proofs are unchanged.
