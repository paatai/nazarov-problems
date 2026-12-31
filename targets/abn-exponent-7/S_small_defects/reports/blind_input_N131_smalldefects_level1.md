Curated by Paata Ivanisvili

# N131, finite unions of intervals, small defects: input for a blind reader (level 1, statements only)

**Definitions.** S, T = finite unions of disjoint compact intervals of positive length, #S = number of components, |S| = measure. PW_T = {F ∈ L²(ℝ) : F^ = 0 off T}, F^(ξ) = ∫F(x)e^{−2πixξ}dx. δ(S,T) = min{∫_{ℝ∖S}|F|² : F ∈ PW_T, ‖F‖_2 = 1}. A(S,T) = limsup_{t→∞}(2πt)^{−1}log(1/δ(S,tT)). *Local exponents:* for y ∈ S, "A_y(S,T) ≤ β uniformly on Q ⊂ S" means: for every ε > 0 there is C_ε with |F(y)|² ≤ C_εe^{2πt(β+ε)}∫_{ℝ∖S}|F|² for all t ≥ 1, F ∈ PW_{tT}, y ∈ Q. The content of a component Q of S (with respect to T) = the infimum of the β with A_y(S,T) ≤ β uniformly on Q. The roles of S and T may be exchanged (A(S,T) = A(T,S); contents of components of T with respect to S are defined with the exponents A_ξ(T,S)).
u_S = the continuous function on ℂ that is 0 on ℝ∖int S, positive and harmonic off ℝ∖int S, with u_S(z) = |Im z|+O(1) at ∞. m(S) = max u_S, d(S) = |S|−2m(S) ≥ 0 ("defect"; it is 0 exactly for one interval).
(H_N): A(S′,T′) ≤ ½|S′||T′| for all finite unions S′, T′ with #S′+#T′ < N.

**May be used without proof.**
(N) Nazarov: A_y(S,T) ≤ C_0|S||T| uniformly on S, for all finite unions, C_0 ≥ 1 absolute.
(One interval) A(K,T) = |K|m(T) for an interval K.
(Removal) If T_b is a union of components of T with contents ≤ b with respect to S, then A_y(S,T) ≤ b+A_y(S,T∖T_b).
(Decoupling) If S = S_0∪S_1 (unions of components, or of compact pieces), Q ⊂ S∖S_1 is compact, the exponents of (S,T) on S_1 are ≤ m(·) (m = 0 off S_1) and (2/π)∫_0^∞(sup_{0≤u≤s}m(y+u)+sup_{0≤u≤s}m(y−u))s^{−2}ds < 2ε on Q, then A_y(S,T) ≤ A_y(S_0,T+[−ε,ε]) uniformly on Q.
(Position of the mass) |S| = 1, d(S) ≤ 1/10, u_S(x_0) = m(S); the gap distance of a point is the total length of the gaps of S between it and x_0. If the points of S on one side of x_0 with gap distance ≥ G have measure ≥ q, 0 < q ≤ ½, 0 < G ≤ q/40, then d(S) ≥ .29q/log(32q/G).

**Statement I (different defects).** There is an absolute c_2 > 0 such that for all finite unions with |S| = |T| = 1, d(T) > 0 and d(S) ≤ c_2d(T)³/log(2/d(T)): 2A(S,T) ≤ 1−d(T)/5. [No induction hypothesis, no condition on numbers of components, gaps, hulls. Any other fixed power of d(T) and any other factor in the place of 1/5 is good enough.]

**Statement II (light parts).** For |S|, |T| ≤ 1 and 0 < s, η ≤ 1: if S ⊂ J∪R, where J is an interval of length ≤ 2, every component of S lies in J or is disjoint from J, and |S∖J| ≤ c·ηs·min{η,s} with a small absolute c > 0, then every component of S at a distance ≥ s from J has a content ≤ η, for every T. [No condition on the numbers of components.]

**Statement III (two small defects).** There is an absolute d_0 > 0 such that: if |S| = |T| = 1, (H_{#S+#T}) holds and d(S), d(T) ≤ d_0, then A(S,T) ≤ ½. [No condition on hulls, gaps, numbers of components.]

**Consequence.** With an absolute d_* > 0: (H_{#S+#T}), |S| = |T| = 1 and min{d(S),d(T)} ≤ d_* imply A(S,T) ≤ ½.

**Task.** Prove II, then I, then III (III is the longest; if time is short, prove it first for sets with hulls ≤ h and a d_0(h) that does not depend on the numbers of components), or show that a statement is false or needs a further hypothesis.
