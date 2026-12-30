Curated by Paata Ivanisvili

# Statements for the blind reconstruction (N130, target `one-sided-distribution-4`)

Prove or refute each statement. Nothing about the proof is given here. Published theorems may be quoted with exact references.

## Setting

f^(xi) = ∫ f(x) e^{-2 pi i x xi} dx on L^2(R); R_- = (-infinity,0); |S| is the Lebesgue measure of S in R; ||.|| is the norm of L^2(R); log is the natural logarithm. H^2(C_+) is the space of all h in L^2(R) with h^ = 0 almost everywhere on R_-.
For f in L^2(R) and a, b > 0 let

  alpha_f(a) = inf{ ∫_{R_- \ E} |f|^2 dx : E in R_- measurable, |E| <= a },
  beta_f(b) = inf{ ∫_{R_- \ Sigma} |f^|^2 dxi : Sigma in R_- measurable, |Sigma| <= b }.

A decreasing function Phi: (0,infinity) -> [0,infinity] majorizes |g| in distribution on R_- if |{x<0 : |g(x)| > y}| <= |{t>0 : Phi(t) > y}| for all y > 0.

## Claims

**Theorem U.** There is an absolute constant C_* such that the following holds. If f in L^2(R) and

  liminf_{a,b -> infinity} exp(exp(C_* a b)) (alpha_f(a) + beta_f(b)) = 0,

then f = 0. (Here a and b tend to infinity independently of each other; so the hypothesis means that there are a_k -> infinity and b_k -> infinity along which the expression tends to 0.)

**Corollary V.** Let f in L^2(R), let Phi and Psi majorize |f| and |f^| in distribution on R_-, let eps > 0, p, q > 1, 1/p + 1/q < 1, and suppose that Phi(t) = O(exp(-exp(eps t^p))) and Psi(t) = O(exp(-exp(eps t^q))) as t -> infinity. Then f = 0.

**Theorem R.** There are absolute constants C_1, C_2 >= 1 with the following property. Let f in L^2(R), ||f|| <= 1, let E, Sigma in R_- be measurable, |E| <= a, |Sigma| <= b, a, b > 0, let M >= exp(C_1(1+ab)), and suppose that

  ∫_{R_- \ E} |f|^2 dx <= e^{-2M},   ∫_{R_- \ Sigma} |f^|^2 dxi <= e^{-2M}.

Then there are h in H^2(C_+) and X with 0 <= X <= C_2 a such that f_1 = f - h satisfies ||f_1|| <= 2 and

  ∫_{-infinity}^{-X} |f_1|^2 dx <= e^{-2M'},   M' = M exp(-C_1(1+ab)).

(E and Sigma are arbitrary measurable sets with the given bounds for their measures; no hypothesis is made on the number, the size or the position of their pieces. Statements with other functions of ab in place of exp(C_1(1+ab)) would also be of interest.)

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
