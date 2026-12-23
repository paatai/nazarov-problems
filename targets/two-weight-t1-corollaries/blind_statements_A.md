Curated by Paata Ivanisvili

# Three corollaries of a two-weight testing theorem, and two negative remarks — statements only (level 1)

Task for the reader: prove or refute each claim below from this file alone. Claims A, B, C are **conditional**: the theorem (H) of Section 2 may be used as a black box, exactly as quoted. Claims D1 and D2 are unconditional.

## 1. Definitions and normalizations

**Measures and cubes.** σ, w are positive locally finite Borel measures on R^n; common atoms are allowed. A cube Q is closed, with sides parallel to the axes, side ℓ(Q), centre c_Q. (For n = 1: compact intervals.) |·| is the Euclidean norm.

**Muckenhoupt constants.**
- A = sup_Q w(Q) ∫_{R^n∖Q} (ℓ(Q)+|y−c_Q|)^{−2n} dσ(y), A* = sup_Q σ(Q) ∫_{R^n∖Q} (ℓ(Q)+|x−c_Q|)^{−2n} dw(x), and 𝒜_2 = A^{1/2} + (A*)^{1/2} ("one-tailed conditions with holes").
- A_2 = sup_Q σ(Q)w(Q)|Q|^{−2} (classical).

**Kernels.** Let m ≥ 1. 𝒦(C_0) is the class of functions k: {(x,y) ∈ R^n×R^n : x ≠ y} → R^m whose partial derivatives in x up to order n+1, and in y up to order n+1, exist and are continuous, with |D_x^j k(x,y)| + |D_y^j k(x,y)| ≤ C_0|x−y|^{−n−j} for 0 ≤ j ≤ n+1. (Complex kernels are the case m = 2.) No boundedness on L²(dx) is assumed.
- k is **non-degenerate** (constant c_0 > 0) if |k(x,y)| ≥ c_0|x−y|^{−n} for all x ≠ y.
- k is **Stein elliptic** (constant c_0 > 0) if there is a unit vector e with |k(x,x+re)| ≥ c_0 r^{−n} for all x ∈ R^n, r > 0.

**Truncations and operators.** Fix a nondecreasing χ ∈ C^∞([0,∞)) with χ = 0 on [0,1], χ = 1 on [2,∞). For τ = (a,b), 0 < a < b < ∞, put k_τ(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y) for x ≠ y and k_τ(x,x) = 0. For scalar functions f, g put

  T_τf(x) = ∫k_τ(x,y)f(y)dσ(y), T_τ^t g(y) = ∫k_τ(x,y)g(x)dw(x) (values in R^m).

N = sup_τ ‖T_τ‖_{L²(σ)→L²(w;R^m)} ∈ [0,∞].

**Tests.** In all suprema the pairs with vanishing denominator are omitted.
- Indicator tests (local): 𝒯 = sup_{τ,Q} ‖1_Q T_τ1_Q‖_{L²(w)} σ(Q)^{−1/2}, 𝒯^t = sup_{τ,Q} ‖1_Q T_τ^t1_Q‖_{L²(σ)} w(Q)^{−1/2}.
- Polynomial tests of degree d: B_d = sup_{τ,Q,p} ‖T_τ(p1_Q)‖_{L²(w)}/‖p1_Q‖_{L²(σ)}, B_d^t = sup_{τ,Q,p} ‖T_τ^t(p1_Q)‖_{L²(σ)}/‖p1_Q‖_{L²(w)}, over all real polynomials p on R^n of total degree ≤ d.

**Doubling.** A nonzero measure σ is doubling if σ(2Q) ≤ C_d σ(Q) for all cubes Q, where 2Q is concentric with Q and ℓ(2Q) = 2ℓ(Q).

"X ∼ Y" means C^{−1}X ≤ Y ≤ CX in [0,∞], with C depending only on the data listed.

## 2. The black box (H)

J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, unrefereed), Theorem 3.1, in the special case "d = n, t ≡ 0" of its notation:

> Let σ, w be positive Radon measures on R^n and Tf(x) = ∫κ(x,y)f(y)dσ(y), where κ is a real measurable kernel supported on a ≤ |x−y| ≤ b for some 0 < a < b < ∞. Suppose that |κ(x,y)| ≤ C_0|x−y|^{−n} and |κ(x,y)−κ(x′,y)| ≤ C_0|x−x′||x−y|^{−n−1} whenever x ≠ y and |x−x′| ≤ |x−y|/2, with the analogous difference estimate in the second variable. Suppose in addition that for each cube J of side length s, each x_0 ∈ J and each y with R = dist(y,J) ≥ C_0s, there is a real polynomial q of total degree at most n with q(x_0) = κ(x_0,y) and sup_{x∈J}|κ(x,y)−q(x)| ≤ C_0 s^{n+1}R^{−2n−1}; assume the corresponding polynomial approximation for κ(y,x) as a function of x. Let T*g(y) = ∫κ(x,y)g(x)dw(x), B_T = sup ‖T(p1_Q)‖_{L²(w)}/‖p1_Q‖_{L²(σ)} and B_{T*} = sup ‖T*(p1_Q)‖_{L²(σ)}/‖p1_Q‖_{L²(w)}, the suprema over all cubes Q and all real polynomials p of total degree at most n for which the denominators are nonzero. If 𝒜_2+B_T+B_{T*} < ∞, then ‖T‖_{L²(σ)→L²(w)} ≤ C(n,C_0)(𝒜_2+B_T+B_{T*}).

The constant does not depend on a, b.

## 3. Claims

**Theorem A (conditional on (H); arbitrary measures, all n).** Let k ∈ 𝒦(C_0) be non-degenerate with constant c_0. Then for all σ, w

  N ∼ 𝒜_2 + B_n + B_n^t,

with a constant depending only on n, m, C_0, c_0, χ. In particular this holds for k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n} with Ω ∈ C^{n+1}(S^{n−1};R^m) without zeros, for example for the kernel −1/(π(x−y)²) of the Beurling–Ahlfors transform on R² = C (tests on p1_Q, deg p ≤ 2).

**Theorem B (conditional on (H); arbitrary measures, n = 1).** Let n = 1 and let k ∈ 𝒦(C_0) be non-degenerate with constant c_0. Then for all σ, w

  N ∼ 𝒜_2 + 𝒯 + 𝒯^t,

with a constant depending only on m, C_0, c_0, χ. (No lower bound for the derivatives of k is assumed.)

**Theorem C (conditional on (H); doubling measures, all n).** Let σ, w be doubling with constant C_d and let k ∈ 𝒦(C_0). Then

  N ≤ C(A_2^{1/2} + 𝒯 + 𝒯^t), C = C(n, m, C_0, C_d, χ).

If k is Stein elliptic with constant c_0, then N ∼ A_2^{1/2} + 𝒯 + 𝒯^t, with a constant depending only on n, m, C_0, c_0, C_d, χ.

**Theorem D1 (unconditional; A_2 is not necessary for degenerate kernels).** Let n ≥ 2, let Ω: S^{n−1} → R^m be Lipschitz with Ω(θ_0) = 0 for some θ_0, and let k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n}. Then there are measures σ, w with densities that are bounded on bounded sets, such that N < ∞, but A_2 = ∞ and 𝒜_2 = ∞. This applies to every single Riesz transform k(x,y) = (x_j−y_j)|x−y|^{−n−1}, and to every scalar (m = 1) Lipschitz Ω with ∫_{S^{n−1}}Ω = 0.

**Theorem D2 (unconditional; tests alone are not sufficient for general kernels).** Let n ≥ 1 and let M ≥ 1, d ≥ 0 be integers. There are a real kernel k ∈ C^∞(R^n×R^n), supported in {1/2 ≤ |x−y| ≤ 4}, with |∂_x^α∂_y^β k(x,y)| ≤ C for |α|+|β| ≤ M, such that f ↦ ∫k(x,y)f(y)dy is bounded on L²(dx), and measures σ, w with densities bounded on bounded sets, such that B_d + B_d^t < ∞ (hence also 𝒯 + 𝒯^t < ∞), but N = ∞. (Necessarily 𝒜_2 = ∞ in this example if M ≥ n+1 and d ≥ n and (H) is true.)

## 4. What may be used besides (H)

Textbook facts only (Carleson embedding, Hardy inequalities, Markov and Jackson inequalities for polynomials, Taylor's formula, doubling measures). No other result of arXiv:2612.32079 may be used; in particular its Theorem 1.1 and the lemmas of its Section 2 have to be proved if they are needed.

## 5. What is NOT claimed

- (H) itself is not claimed; it is quoted from an unrefereed preprint.
- No claim that indicator tests suffice for non-degenerate kernels in dimension n ≥ 2 and arbitrary measures.
- D2 is not a counterexample to the statement "𝒜_2 and the tests together suffice". D1 and D2 say nothing about whether, for one fixed degenerate kernel such as a single Riesz transform, the tests alone suffice.
- Nothing is claimed for p ≠ 2, for sharp truncations, or for principal values.
