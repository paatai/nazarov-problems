Curated by Paata Ivanisvili

# N045/N050: a maximum of the Gaussian density and the sign of the Riesz field (statements for a blind reconstruction)

Definitions and statements only. Task: prove or refute. Nothing about the proof is given.

**Setting.** 1 < s < n. nu >= 0 is a locally finite measure on R^n of growth s (nu(B(x,r)) <= C r^s for all x, r). Gaussian density: Theta(z,t) = (2 pi t)^{-s/2} int exp(-|x-z|^2/2t) dnu(x). K(x) = x|x|^{-s-1}. For z_0 in R^n, t_0 > 0:
 I(nu;z_0,t_0) = int int K(x-y).(x-z_0) exp(-|x-z_0|^2/2t_0) dnu(y) dnu(x),
principal value: the integral over |x-y| > epsilon, and epsilon -> 0 (after exchanging x and y the integrand has near the diagonal the size of |x-y|^{1-s}).

**Conjecture M.** If Theta(z,t) <= Theta(z_0,t_0) for all z in R^n, t > 0, then I(nu;z_0,t_0) >= 0.

**Theorem X.** (a) Let p be an integer, 2 <= p <= n-1. For s = p Conjecture M is false: there is a measure nu for which Theta attains its maximum over R^n x (0,infinity), and I(nu;z_0,t_0) < 0 at every maximum point (z_0,t_0).
(b) For every such p there is tau_p > 0 such that the same is true for all s with p - tau_p < s < p.

*Remark (part of the statement).* The measure in (a) can be taken close to the Lebesgue measure of a p-plane.
