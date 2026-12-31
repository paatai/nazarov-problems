Curated by Paata Ivanisvili

# N027: hostile audit 1 of constructor_A.md (md5 0c3d8e5800be88e3bac03ccf0780caea)

Part of auditor 1: Section 1 (setting, reductions), Theorem 1, Theorem 3, Theorem 4, Theorem 5 (= Corollary 5), Theorem 6 (= Proposition 6). Started 7:47 PM PT, 29 December 2026. Skeleton saved 29 December 2026, 07:47 PM PT.

## Status
IN PROGRESS. No verdict yet.

## Step table (filled while reading)

| step | what I checked | result |
|---|---|---|
| S1 setting, Lemma 1 (a)–(e), (1.2) | first reading, all five parts recomputed by hand (one multiplier for all children; the small set E that carries φ; raising the mean of ω from the leaves upwards; duality in x₃; C = inf{c : U(0,−c,Q)=0}) | correct |
| S2 Lemma 2 (verification lemma) | recomputed: V non-increasing in m; children with w_i > Q (also several of them); converse (iii) with W → ∞ | correct |
| S3 Theorem 1, 4.1–4.5 | recomputed U₁, β, the lines P₀P₁, (4.3), the function v of 4.4, strictness 4.5 | correct (first reading) |
| S4 Theorem 3, 5.1–5.7 | recomputed (5.1)–(5.6), (I1)–(I3), (W1)–(W4), the Claim in 5.5, 5.6 | no error found in the first reading; one missing line in 5.6(c) (convexity of H_t in t), see issue 1 below |
| S5 Theorem 4 | recomputed comparison principle, lower bound 2Q log Q, upper bound, removal of the 1, Q → 1 | correct (first reading) |
| S6 Corollary 5 with Lemma 3, Lemma 6, 8.9 Steps 1–4 | recomputed | no error found in the first reading |
| S7 Proposition 6 | recomputed | the last claim ("g is the least function …") is FALSE as stated: the condition g(b,b) ≥ 0 (b ≥ 2) is missing, see issue 2 (counterexample to be written out) |

(First reading finished; numerics, source check and second reading follow.)

## Source check (arXiv:1612.03958 and 1506.04710, TeX files read)
* The source works with dyadic martingales on I = [0,1], |ε_J| ≤ 1 (or ±1), "the sum has only unspecified but finite number of terms", weights = all dyadic A₁ weights with [w] ≤ Q, x₅ = inf_I w, B = sup |I|⁻¹w{ψ ≥ 0}. The constructor takes step weights. This is the same function: if φ, ψ are constant on the intervals of generation n, replace w by its average w_n over these intervals; then w{ψ ≥ 0}, ⟨|φ|w⟩, ⟨w⟩ do not change, [w_n] ≤ [w], inf w_n ≥ inf w, and 𝐁 does not increase in x₅ (Lemma 1(d)). One sentence should be added (issue 3).
* Theorem 1(c) agrees with the commented-out lemma "sideBC" of the source file (I compared the three cases); the constructor says so correctly.

## Numerics 1: r and C*(Q) (formula.py, rcheck.py: two own programs, high-order quadrature, different variables; they agree to 9 digits)
C*(1.1) = 2.53981763, C*(1.25) = 3.22429446, C*(1.5) = 4.36344261, C*(2) = 6.76625658, C*(4) = 17.9056701, C*(5) = 24.1520089, C*(8) = 44.7116870. C*/(2Q)−log Q = 0.8058 (Q = 5), 0.7150 (8), 0.6001 (16), 0.5070 (32). The tables in 9.1 and 9.3 are right only up to discretization errors (3.225, 4.364, 6.767, 17.89 should be 3.224, 4.363, 6.766, 17.906; 0.59, 0.49 should be 0.60, 0.51). Cosmetic.

## Numerics 2: own value iteration for finite trees (trees.py, compare.py)
States (a,b,s) on a grid (only exact splits between grid points: 3D convex hulls in the planes b = const, a = const; jump over s = Q with W → ∞); start U = s−|x| for min(a,b) = 0, U = −|x| else. No formula of the paper enters, every value is a lower bound for U*.
* Q = 1.5 (mesh 0.1): 180 test points, formula − tree value between −1·10⁻¹⁵ and 1.4·10⁻². Q = 2: mesh 0.25: between −4·10⁻¹⁵ and 4.3·10⁻² (mean 9.8·10⁻³); mesh 0.125: at the same points between −4·10⁻¹⁵ and 2.1·10⁻² (mean 4.8·10⁻³). So the trees never exceed the formula and the defect halves with the mesh. Examples (Q = 2, s = 2; mesh 0.25 / 0.125 / formula): (5,10): −1.3649/−1.3431/−1.3220; (3.75,7.5): −0.6773/−0.6581/−0.6398; (1.25,1.25): 1.0829/1.0883/1.0934.

## Issue 2 (Proposition 6 = Theorem 6): the last claim is false as stated. TO BE FIXED (one condition is missing)
Claim in the text: "g is the least function with g = Q−|x| for min(a,b) ≤ 0, concave in a and in b, such that (2.4)", where W_p is the least separately concave function that is Q(1−p)−|x| for min(a,b) ≤ 0, ≥ g−pQ everywhere and ≥ −p on the ray {a = b ≥ 2}.
**Counterexample.** Let g = U^{(1)}(·,Q), c\* = C\*(Q), L(a,b) = C₀−(a+b)/4, C₀ = 4Q+c\*, g′ = min(g,L). By Theorem 3, g ≤ g\*, and g\*(a,b) = −(b−a)(S(c\*,b)−½) for c\* ≤ a ≤ b, S(c\*,b) ≥ 1−Q/(b−c\*).
1. L ≥ g where min(a,b) ≤ c\* (for min ≤ 0 because g = Q−|a−b|/2; for 0 < a ≤ c\*, b ≥ c\*+8Q because g ≤ Q−(3/8)(b−c\*); for b ≤ c\*+8Q because g ≤ Q ≤ L). So g′ has the right values for min(a,b) ≤ 0, is concave in a and in b, and g′(b,b) = C₀−b/2 < 0 = g(b,b) for b > 2C₀.
2. g′ satisfies (2.4). Let W′_p belong to g′; W′_p ≤ W_p. If g′(P) = g(P): 2g′(P₊)+W′_{p′}(P₋) ≤ 2g(P₊)+W_{p}(P₋) ≤ 2g(P), p′ = g′(P₊)/Q ≤ p = g(P₊)/Q, because W_p+pQ does not decrease in p. If g′(P) = L(P) < g(P), then P = (a,b), a, b > c\*, and g′(P₊) ≥ 0 is possible only at a diagonal point, say P₊ = (a,a) (g\* < 0 at the other points of the line, by the proof of (W4)); there g′ = 0, so a ≤ 2C₀, b > a, P₋ = (a,2b−a), and 2L(P) = 2C₀−(a+b)/2 ≥ −(b−a)/2 ≥ −2(b−a)(S(c\*,2b−a)−½) = g\*(P₋) ≥ W₀(P₋) ≥ W′₀(P₋); here a+b > 4C₀ gives 2b−a ≥ b > 2C₀ ≥ c\*+4Q, so S(c\*,2b−a) ≥ ¾.
So g′ has all listed properties and g′ < g at (b,b), b > 2C₀.
**Fix.** Add the condition "g(b,b) ≥ 0 for b ≥ 2" (equivalently W₀ = g). Then the claim is true: the family is closed under minima, so one may assume g′ ≤ g ≤ Q; W′₀ = g′; Q ȳ_p := W′_p+pQ does not decrease in p, W′_p+p ≥ U₁; (2.4) is condition (C) of Lemma 3 for N = 2, and the proof of Lemma 3 (coordinate directions) gives g ≤ g′. The same change in claim 6 of blind_statements_A.md. Nothing else in the text uses this claim.

## Numerics 3: random test of the one-step inequality (ustar.h, onestep.c; own C implementation of U*, agrees with formula.py to 10 digits)
V(z,w,m) = mU*(z,w/m), 2–4 children with arbitrary probabilities 10⁻⁶…1, |ε| ≤ 1 (admissible directions, 60 % coordinate directions), children far over w = Qm (up to the largest possible w), minima m_i ≥ 1, parents also at s = Q and with a, b up to 1.6C*. About 1.26·10⁵ tests for each Q = 1.02, 1.2, 1.5, 2 (85 % with jumps over s = Q): worst margin −4·10⁻¹⁵ (rounding). t ↦ H_t(a,b) is convex in 2·10⁴ random tests for each Q (worst −2·10⁻¹⁵). (My first run showed defects 10⁻⁵ at a, b < 0.01; this was my quadrature near m = 0, not the formula.)

## Issue 1 (Theorem 3(c), end of 5.6): one line is missing. TO BE FIXED (small)
"The minimum in (2.3) is attained where s = Q(1+∂_tH_t)" – this shows only that the points of the segments are stationary in t. Add: *by 5.6 W\*_p ≥ W_p for 0 ≤ p ≤ 1, and W\*_p(z) = sup_s(U\*(z,s)−ps) ≤ W_p(z) because U\* ≤ W_p+ps; so W_p = W\*_p is a supremum of affine functions of p, hence convex in p, and t ↦ H_t(a,b) = W_p−t+(a+b)/2 is convex. So a stationary point is a minimum, s(t) = Q(1+∂_tH_t) does not decrease in t, and the segments with different α do not cross.*
* Same test for Q = 3 and 5 (1.25·10⁵ tests each): worst margins −9·10⁻¹⁵, −1.2·10⁻¹⁴ (rounding).

## Numerics 4: dyadic cubes in ℝ^d (dyad.py), Theorem 5
Lower bounds from my own iteration (jumps over s = Q only with probability 2^{−d}; mesh 0.125), Q = 2: C^{(d)}(2) > 4.375, 4.75, 5.0, 5.62, 6.25 for d = 1, 2, 3, 5, 8, and g^{(d)}(4,4) = 0.0589, 0.0989, 0.1427, 0.2132, 0.2607 increases with d; C*(2) = 6.766. This is consistent with C^{(d)} ↑ C*, C^{(d)} < C*.

## Numerics 5: explicit finite trees, checked directly from the definition (explicit.py)
The trees are written out leaf by leaf (prob, φ, ψ, ω); means, min ω, max_J⟨ω⟩_J/min_Jω, the multipliers ±1 at every node and the gain are computed from the leaves only. Start x₁ = 0 (first four), jumps over s = Q with finite weight.

| Q | start (a,b,s) | leaves | A₁ constant | |x₂|⟨ω1_{ψ≥0}⟩/⟨|φ|ω⟩ | C*(Q) | C(Q), d = 1 (constructor's numbers) |
|---|---|---|---|---|---|---|
| 1.5 | (3.6,3.6,1.5) | 27966 | 1.5 | 3.929 | 4.3634 | 3.21 |
| 2 | (5,5,2) | 2082 | 2 | 5.593 | 6.7663 | 4.56 |
| 2 | (6,6,2) | 57248 | 2 | 6.182 | 6.7663 | 4.56 |
| 5 | (18,18,5) | 215181 | 5 | 19.37 | 24.152 | – |

So for general trees the constant is really larger than the dyadic one, all values are below C*(Q), and the lower bound comes from honest finite trees.

## INTERIM VERDICT (8:20 PM PT)
Theorem 1: valid. Theorem 3: valid with one small fix (issue 1). Theorem 4: valid. Theorem 5 (Corollary 5): valid (first reading, second reading of 8.9 follows). Theorem 6 (Proposition 6): VALID WITH FIX – the last claim is false as stated (issue 2), true with the additional condition g(b,b) ≥ 0. No fatal error found.
(Addition to Numerics 2: Q = 5, mesh 1/3, 180 points: formula − tree value between −1·10⁻¹³ and 7.1·10⁻², mean 1.8·10⁻²; relative to Q this is the same size as for Q = 2.)

## Source check 2 (published version, Anal. PDE 11 (2018), formula (2-4))
There B_Q(F,w,m,f,λ) = sup |I|⁻¹ω{Σε_J(φ,h_J)h_J > λ} with m ≤ inf_Iω instead of m = inf_Iω, and with ">" instead of "≥". This is the same function for x₃ > |x₁|x₅: the first change is harmless because 𝐁 does not increase in x₅ (Lemma 1(d)); for the second one 𝐁(x₂−δ) ≤ B^{>}(x₂) ≤ 𝐁(x₂) and 𝐁 is continuous in x₂.

## Search for prior results (two queries, 29 December, 8:22 PM PT)
Found: Osękowski, *Weighted inequalities for martingale transforms and stochastic integrals* (c[w](1+log[w]), not sharp constants), Osękowski, *Weighted weak-type inequality for martingales* (2017; bounded X, A_p), Osękowski et al., EJP 31 (2026), paper 195 (sharp maximal weak-type inequality without weights), N. Osipov, arXiv:2309.04874 (Bellman functions for arbitrary regular filtrations, L^p, no weights), arXiv:1711.10578 (lower bound Q log Q). No exact weighted weak-type function and no exact constant for A₁ weights, neither dyadic nor for general filtrations.
* Directed search (attack.c: 1500 random starts for each Q = 1.2, 1.5, 2, 5, then 700 steps of random descent of the one-step margin, splits kept away from the trivial one): running; so far the smallest margins are −2·10⁻¹⁵ … −1·10⁻¹⁴ (rounding).
* dyad.py for d = 12, 16 (Q = 2, mesh 0.125): largest grid point with g^{(d)}(b,b) > 0 is 6.375; g^{(d)}(5,5) = 0.1212, 0.1222; the class * on the same mesh gives 6.5 and 0.1251 (formula 0.1389). So the values approach those of the class * when d grows.
