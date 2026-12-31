Curated by Paata Ivanisvili

# Statements only (unions of good sets at large distances). Prove or refute.

**Definitions.** PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}, f^(ξ) = ∫f(x)e^{−2πixξ}dx. Finite union = finite union of disjoint compact intervals of positive length; hull = smallest interval containing the set. δ(S,T) = min{∫_{ℝ∖S}|F|² : F ∈ PW_T, ‖F‖_2 = 1}, A(S,T) = limsup_{t→∞}(2πt)^{−1}log(1/δ(S,tT)). A*(G) = sup{A(G,T) : T a finite union, |T| = 1}, A*_+(G) = lim_{h→0+}A*(G+[−h,h]). G is good if A*_+(G) ≤ ½|G|.

**Theorem A.** Let S_0 be good, h_0 = |hull S_0|, C an interval with |C| ≤ h_0, |C| ≤ 8|S_0|, dist(C,hull S_0) ≥ 4h_0. Then S_0∪C is good.

**Theorem A′.** The same with |C| ≤ 4|S_0| (instead of 8|S_0|) and dist(C,hull S_0) ≥ 2h_0 (instead of 4h_0).

**Theorem B.** Let S_0, G be good, h_0 = |hull S_0| ≥ |hull G|, 10^{−5}h_0 ≤ |G| ≤ 8|S_0|, dist(hull S_0,hull G) ≥ 10h_0. Then S_0∪G is good.

**Lemma 2.** log cot(π(1−s)/4) ≤ (π/2)s(1−s)^{−1/2} for 0 ≤ s < 1.
