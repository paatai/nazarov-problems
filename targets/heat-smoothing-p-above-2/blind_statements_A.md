Curated by Paata Ivanisvili

# Blind statement, level 1: heat smoothing on the Hamming cube for exponents p > 2 (partial results and reductions)

Task for the reader: prove or refute the statements below from this file alone. No other file is needed.

## 1. Notation

Ω_n = {−1,1}^n with the uniform probability; E is the expectation; all functions are real; ‖f‖_p = (E|f|^p)^{1/p}. w_S(x) = ∏_{i∈S}x_i, f = Σ_S f̂(S)w_S, Nw_S = |S|w_S. x^{(i)} is x with the sign of x_i changed.
𝒫_m is the space of functions of degree at most m (f̂(S) = 0 for |S| > m). T_d (d ≥ 1) is the space of f with f̂(S) = 0 whenever |S| < d ("tails of level d").

Throughout 2 < p < ∞, q = p/(p−1), b = 2 − 2/p, M_β(t) = sgn(t)|t|^β, M_β(0) = 0.

*Decision trees.* A decision tree T on Ω_n queries coordinates one after the other; the next coordinate may depend on the answers. Its leaves ω are disjoint subcubes that cover Ω_n. The depth of T is the largest number of queries on a path. The tree of depth 0 has the single leaf Ω_n.

*Expected degree.* For R ≥ 0 on Ω_n and 0 < s ≤ 1 let R^s𝒫_j = {R^sG : G ∈ 𝒫_j} (R^s = 0 where R = 0), and

𝔇_s(R) = Σ_{j=0}^{n−1} dist(R, R^s𝒫_j)², distances in L²(Ω_n).

*Flatness.* For f ≠ 0 and a tree T: θ_T(f) = (E|f|^p)^{−1}Σ_ω(E1_ω|f|^{1+p/2})²/(E1_ωf²), sum over the leaves on which f is not identically zero.

*K-functionals.* K(t,G;E∩L^r,E∩L^u) = min{‖A‖_r + t‖B‖_u : A, B ∈ E, A + B = G} for a space E of functions on Ω_n and G ∈ E; without E all functions are allowed.

Properties of the exponent p that are *not* claimed to be true:

(HS_p) there is c > 0 with E|f|^{p−2}f·Nf ≥ c d E|f|^p for all n ≥ d ≥ 1, f ∈ T_d on Ω_n. (Equivalent to the heat smoothing conjecture for real functions and this p; the equivalence is known.)
(P_p) for every η > 0 there is C such that for all n, k ≥ 1 and g ∈ 𝒫_k with ‖g‖_2 ≤ 1 there is Q ∈ 𝒫_{Ck} with ‖M_b(g) − Q‖_q ≤ η.
(ED_s) there is C such that 𝔇_s(R) ≤ C·E RNR for all n and all R ≥ 0 on Ω_n.
(ML_p) there are C ≥ 1, c > 0 such that for all n, k ≥ 1 and W ≥ 0 on Ω_n with E W^{p/2} = 1 and E W^{p/4}N(W^{p/4}) ≤ k there is G ∈ 𝒫_{Ck} with E WG² ≤ 1 and E W^{(p+2)/4}G ≥ c.

## 2. The claims

**Theorem E.** Let f ∈ T_d on Ω_n, 1 ≤ d ≤ n, and H = M_{p/2}(f). Then E HNH + 𝔇_{2/p}(|H|) ≥ d·E H².
Consequently, if (ED_{2/p}) holds with the constant C, then E|f|^{p−2}f·Nf ≥ (4(p−1)/(p²(1+C)))·d·E|f|^p for all f ∈ T_d.

**Theorem F.** Let f ∈ T_d on Ω_n, f ≠ 0, and let T be a decision tree of depth at most δd, 0 ≤ δ < 2/3, such that on every leaf |f| is a product of nonnegative functions of the single free coordinates. Then

E|f|^{p−2}f·Nf ≥ (2(p−1)/(p²−2p+2))·(1 − 3δ/2)·d·E|f|^p.

In particular ‖Nf‖_p ≥ (2(p−1)/(p²−2p+2)) d‖f‖_p for all f ∈ T_d for which |f(x)| = ∏_iu_i(x_i) with u_i ≥ 0 (no condition on the signs of f).

**Theorem B.** If f ∈ T_d, f ≠ 0, and T is a decision tree of depth at most δd, 0 ≤ δ < 1, then E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)((1−δ)θ_T(f) − δ/2)·d·E|f|^p.

**Theorem A.** (HS_p) holds if and only if (P_p) holds. It is even enough to have (P_p) for the single value η = 1/4.

**Theorem D.** (ED_{2/p}) implies (ML_p), and (ML_p) implies (HS_p).

**Theorem C.** For d ≥ 2 let Λ_d be the smallest number (possibly infinite) with K(t,F;T_d∩L²,T_d∩L^∞) ≤ Λ_dK(t,F;L²,L^∞) for all n, all F ∈ T_d on Ω_n and all t > 0. Then 1 + 2Λ_d ≥ ½exp((d−1)/64).

**Proposition G.** Let a ≥ 5, and let g be an entire function of exponential type at most λ with g(0) = 1, |g| ≤ 1 on ℝ and |g(x)| ≤ e^{−a|x|} for 1/a ≤ |x| ≤ a, x real. Then λ ≥ (a log a)/5.

## 3. Published facts that may be used as black boxes

* Hoeffding's inequality; the Hahn–Banach theorem; Bernstein's inequality |g'(x+iy)| ≤ λe^{λ|y|} and the Poisson majorant log|g(iy)| ≤ λy + (y/π)∫log|g(x)|/(x²+y²)dx, y > 0, for entire functions of type λ bounded by 1 on ℝ.

## 4. What is not claimed

* The conjecture (HS_p) itself, for any p > 2; the truth of (P_p), (ED_s) or (ML_p).
* Anything for 1 < p < 2. Any optimality of the constants.
