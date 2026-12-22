Curated by Paata Ivanisvili

# Blind statement, level 1: heat smoothing on the Hamming cube for exponents p > 2 (partial results and reductions)

Task for the reader: prove or refute the statements below from this file alone. No other file is needed.

## 1. Notation

Ω_n = {−1,1}^n with the uniform probability; E is the expectation; all functions are real. w_S(x) = ∏_{i∈S}x_i, f = Σ_S f̂(S)w_S, Nw_S = |S|w_S. The *degree* of f ≠ 0 is max{|S| : f̂(S) ≠ 0}. 𝒫_m is the space of functions of degree at most m (𝒫_0 = constants).
T_d (d ≥ 1) is the space of f with f̂(S) = 0 whenever |S| < d ("tails of level d"). ‖f‖_p = (E|f|^p)^{1/p}.

Throughout 2 < p < ∞, q = p/(p−1), b = 2/q = 2 − 2/p ∈ (1,2), and M_β(t) = sgn(t)|t|^β for real t, M_β(0) = 0.

*Decision trees.* A decision tree T on Ω_n queries coordinates one after the other; the next coordinate may depend on the answers. Its leaves ω correspond to disjoint subcubes of Ω_n (all points that lead to ω) that cover Ω_n. The depth of T is the largest number of queries on a path from the root to a leaf.
The tree of depth 0 has one leaf, Ω_n. For f ≠ 0 put

θ_T(f) = (E|f|^p)^{−1} Σ_ω (E 1_ω|f|^{1+p/2})² / (E 1_ω f²),

where the sum is over the leaves on which f is not identically zero. (By the Cauchy–Schwarz inequality 0 < θ_T(f) ≤ 1, and θ_T(f) = 1 if and only if on every leaf |f| takes at most one nonzero value.)

*K-functionals.* For a finite-dimensional space E ⊂ L^1(Ω_n), G ∈ E and t > 0 let K(t,G;E∩L^r,E∩L^s) = min{‖A‖_r + t‖B‖_s : A, B ∈ E, A + B = G}; for E = all functions on Ω_n write K(t,G;L^r,L^s).

## 2. The claims

Two properties of the exponent p:

(HS_p) there is c > 0 such that ‖Nf‖_p ≥ c d‖f‖_p for all n ≥ d ≥ 1 and all f ∈ T_d on Ω_n.
(This is equivalent to the heat smoothing conjecture of Mendel and Naor for real functions and the exponent p; the equivalence is known and is not part of the claims.)

(P_p) for every η > 0 there is C such that for all n, k ≥ 1 and all g ∈ 𝒫_k with ‖g‖_2 ≤ 1 there is R ∈ 𝒫_{Ck} with ‖M_b(g) − R‖_q ≤ η.

**Theorem A.** For every p ∈ (2,∞): (HS_p) holds if and only if (P_p) holds. It is even enough to have (P_p) for the single value η = 1/4.

**Theorem B.** Let 2 < p < ∞, d ≥ 1, 0 ≤ δ < 1, let f ∈ T_d on Ω_n, f ≠ 0, and let T be a decision tree of depth at most δd. Then

E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)·((1−δ)θ_T(f) − δ/2)·d·E|f|^p,

and therefore ‖Nf‖_p ≥ (4(p−1)/p²)((1−δ)θ_T(f) − δ/2) d ‖f‖_p.
In particular (δ = 0): ‖Nf‖_p ≥ (4(p−1)/p²) θ(f) d‖f‖_p with θ(f) = (E|f|^{1+p/2})²/(E f² · E|f|^p), for every f ∈ T_d.

**Theorem C.** For d ≥ 2 let Λ_d be the smallest number (possibly infinite) such that for all n, all F ∈ T_d on Ω_n and all s > 0: K(s,F;T_d∩L²,T_d∩L^∞) ≤ Λ_d K(s,F;L²,L^∞). Then 1 + 2Λ_d ≥ ½exp((d−1)/64).
So the couples of tail spaces (T_d∩L²,T_d∩L^∞) are not K-closed in (L²,L^∞) with a constant independent of d.

**Theorem D (a reduction that does not see the signs).** Let 2 < p < ∞, and suppose that the following holds.

(ML_p) There are C ≥ 1 and c > 0 such that for every n, every k ≥ 1 and every function W ≥ 0 on Ω_n with E W^{p/2} = 1 and E W^{p/4}N(W^{p/4}) ≤ k there is a function G of degree at most Ck with E W G² ≤ 1 and E W^{(p+2)/4}G ≥ c.

Then (HS_p) holds.

## 3. Published facts that may be used as black boxes

* (Stein.) For 1 < p < ∞ and |arg z| ≤ ω_p := π min(1/p, 1/p') the operator e^{−zN} is a contraction of the complex space L^p(Ω_n).
* Hoeffding's inequality; the Hahn–Banach theorem.

## 4. What is not claimed

* The conjecture (HS_p) itself, for any p > 2; the truth of (P_p) or of (ML_p).
* Anything for 1 < p < 2. Any optimality of the constants.
