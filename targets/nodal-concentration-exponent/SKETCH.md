Curated by Paata Ivanisvili

# Sketch: the optimal exponent in the exponential concentration of the number of nodal components (N087)

Main problem now: N087. Claim aimed at: p_* = 1. Known before: p_* <= 3 (this project), p_* >= 1/2 only heuristically.

## Why isoperimetry stops at 3 and what replaces it
In the isoperimetric proof a perturbation g with small L^2 norm is allowed to hit all nearly critical cells (about delta n^2 of them). A spherical harmonic g has only 2n+1 parameters and cannot do this. So work with laws instead of perturbations: let Q = P( . | bad event), H(Q|P) = eta n, and estimate E_Q N - E_P N.

## Ideas
1. (first order, survives) Local laws: the average over x of the relative entropy of the law of K modes at x is at most (2K+1)/(2n+1) H(Q|P) (geometric Brascamp-Lieb inequality; one line with the Foellmer drift). Pinsker gives |E_Q N - E_P N| <= C n^2 sqrt(eta), i.e. exponent 2. This is sharp at levels different from 0.
2. (second order, survives, main step) At the level 0 the chaoses of order 1 and 2 of N vanish. Write E_Q G = int E<grad M_t, u_t> dt with the Foellmer drift u_t and the heat flow M_t of G = average over x of F(modes at x). Gradient and Hessian of M_t vanish at time 0, and their growth along the process is driven by u_t. Two averaging identities give |E_Q G - E_P G| <= C (number of modes) sup|F| eta sqrt(log) + o(1) as n -> infinity. No smoothness of F is needed: the singularities (1-t)^{-1} are harmless because u_t is square integrable in time.
3. (all components) Components of diameter about L: number of modes about L, sup|F| about 1/L after truncation. So each dyadic L <= 1/eta costs eta times logarithms; components of diameter > 1/eta are at most C eta n^2 in number.
4. (opposite direction: lower bound for the probability) Multiply the variance of the harmonics Y_{n,m} with |m| >= (1-rho^2) n by C/rho. Cost: relative entropy C rho n. Effect: in a band of width rho around the equator the field is dominated by a plane wave, and nearly all components there disappear: N drops by c rho n^2. So P(N < (a - eps) n^2) >= exp(-C eps n), p_* >= 1. No information on second derivatives of the Nazarov-Sodin constant is needed.

## To be checked with care
truncation of the number of curves (large values), truncation to finitely many modes under Q (not only under P), the order of limits (eps fixed, n -> infinity), the smallness of the second chaos after truncation.
