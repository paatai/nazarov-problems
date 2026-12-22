Curated by Paata Ivanisvili

# N053, fifth attack (constructor with fresh eyes): sketch of ideas

Started 04:25 PT, 22 December 2026. K(z) = conj(z)/z^2, u = K*nu - lambda, C = (1/z)*nu, E = supp nu, Omega = complement of E, d(z) = dist(z,E).

## Structure found so far (all formal, to be proved)

S1. Dual numbers. With j^2=0 one has 1/(z - j conj z) = 1/z + j K(z). So W = C + j u is ONE Cauchy transform, for the operator dbar + j d and the coordinate zeta = z - j conj z.
Powers of W give a law of every order: j-part of (dbar + j d) e^{tW} = pi t [mean of t u e^{tC} on nu]. The known laws (reflectionless; h) are the orders t^2, t^3.

S2. Holomorphic form. On Omega u = -(conj(z) C' + g'), with g = -(1/z)*(conj(w) nu) holomorphic on Omega. "All densities constant" is the statement
   (L)   closed curves Gamma in Omega:  int_Gamma e^{tC} (g' + gamma(t)) dz = 0   for all t,
with ONE function gamma(t) = gamma_1 t + ... (gamma_1 = -pi^2 h_0/3). For a horizontal line of density 1: gamma = pi cot(pi t) - 1/t.
Both integrals int e^{tC}dz, int e^{tC}g'dz are entire in t, so gamma is meromorphic in the plane.

S3. Better Theorem C (to be proved). Let g^{(m)}_Q be the coefficient of order m of gamma, computed on a cube Q. The drift of g^{(m)} from a cube to its children only contains increments of lower orders. This should give sum E|Delta g^{(m)}|^2 <= C_m(1+V^{1-2^{-m}}), still sublinear in V. So a non-flat blow-up limit exists for which ALL gamma_m are constant.

S4. The function S_c = -(g'+c)/C' = conj(z) + (u-c)/C'. u is bounded on Omega. If C' has its natural size 1/d near E, then S_c = conj(z) + O(d). Poles only at the critical points p of C with u(p) != c.
If there are no poles, S_c is continuous across E, hence holomorphic (sets of finite length are removable for continuous functions), S_c = conj(w) on E, and E lies on an analytic curve.

S5. Large t (saddle points): (L) gives u(p) = c_a and S_{c_a}'(p) = sigma_a at every critical point p of C that dominates some curve Gamma in a direction of type a; c_a, sigma_a are the coefficients of gamma at infinity.
If gamma has no pole, there is one type, c = 0, sigma = 0: then S' = 0 at points accumulating at E, S is constant, contradiction. So: no pole => no uniformly non-flat example.

## Open in this plan
(a) gamma with poles (this contains the line type gamma = pi cot(pi t) - 1/t and non-flat measures with flat limits);
(b) the rigorous version of S3 and of the saddle point argument.
