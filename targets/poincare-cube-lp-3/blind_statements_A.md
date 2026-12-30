Curated by Paata Ivanisvili

# Blind statements A — target poincare-cube-lp-3 (problem N207)

Setting. For f on {-1,1}^n: d_j f(x) = (f(x) - f(S_j x))/2 (S_j flips the j-th coordinate), |grad f| = (sum_j (d_j f)^2)^{1/2}, E = uniform mean. For 1 <= p <= 2, c_p and T_p are the largest constants with c_p(E|f|^p - |Ef|^p) <= E|grad f|^p and T_p E|f - Ef|^p <= E|grad f|^p for all n and all real f. gamma = standard Gaussian measure on R, Z ~ gamma.

Claims.

1. Let phi: R -> R be Lipschitz, let E be a finite set, and suppose phi is C^1 on R \ E and phi' is uniformly continuous on each component of R \ E (with one modulus of continuity). Let 1 <= p <= 2 and m = int phi dgamma. If int|phi|^p dgamma > |m|^p, then c_p <= int|phi'|^p dgamma / (int|phi|^p dgamma - |m|^p). If phi is not constant, then T_p <= int|phi'|^p dgamma / int|phi - m|^p dgamma.

2. Let a = 2686/10000, k = 2326/100 and phi_0(x) = sign(x)(1 - (1 + a|x|)^{1-k})/(a(k-1)). Then int|phi_0'|^p dgamma < int|phi_0|^p dgamma for every p in [1, 2231/2000]. (Computer-assisted claim; an independent rigorous evaluation is expected.)

2'. Let a = 8384/10000, k = 11642/1000, b = 43845/10000 and let phi_1 be the odd function with phi_1'(x) = (1 + a|x|)^{-k}(1 + b|x|) and phi_1(0) = 0. Then int|phi_1'|^p dgamma < int|phi_1|^p dgamma for every p in [1, 44623/40000]. (Computer-assisted claim.)

3. c_p <= T_p < 1 for every p in [1, 1.115575].

4. For 1 < p <= 2: T_p <= sqrt(2/pi) (p-1)^{-(p-1)} / (1 - sqrt(2/pi) p(p-1)/(p+1)).

4'. For 1 < p <= 1.1 and every odd nondecreasing locally absolutely continuous phi on R with 0 < int|phi|^p dgamma < infinity:
   int|phi'|^p dgamma >= sqrt(2/pi) exp((p-1)[log(1/(p-1)) - log log(p/(p-1)) - 2.72]) int|phi|^p dgamma.

4''. Let 1 < p <= 2, q = p/(p-1). For lam > 0 let (phi, u) solve phi' = |u|^{q-2}u, u' = x u - lam|phi|^{p-2}phi, phi(0) = 0, u(0) = 1 on [0, inf). Let P be the set of lam for which u > 0 on [0, inf) and Z the set of lam for which u has a zero. Then sup P = inf Z, and this number equals inf { int|phi'|^p dgamma / int|phi|^p dgamma : phi odd, nonzero, phi in W^{1,p}(gamma) }.

5. For g on {-1,1}^n let Tg = grad Delta^{-1}(g - Eg), Delta = sum_j d_j. In Gauss space (R^n, gamma_n) let L = -Delta_{R^n} + x.grad and T^G g = grad L^{-1}(g - int g dgamma_n). Then for bounded continuous g,
   T^G g(x) = int_0^1 E[(Y - s x) g(Y)] ds/(1-s^2), Y ~ N(s x, (1-s^2) I_n),
and on the cube Tg(x) = int_0^1 E[(xi - s x) g(xi)] ds/(1-s^2), where xi has independent coordinates in {-1,1} with E xi_j = s x_j.
