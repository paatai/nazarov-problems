Curated by Paata Ivanisvili

# N053, third attack: statements only

## Definitions
K(z) = conj(z)/z^2, c(z) = 1/z on the plane; d = d/dz, dbar = d/d(conj z). B(x,r) is the open disc. A Borel measure mu on the plane is *AD-regular* (with constant C_0) if C_0^{-1}r <= mu(B(x,r)) <= C_0 r for all x in supp mu, 0 < r <= diam supp mu, r < infinity.
T_K is *bounded on L^2(mu)* if the truncated operators f -> int_{|x-y|>eps}K(x-y)f(y)dmu(y) are bounded on L^2(mu) (on functions with bounded support) uniformly in eps > 0. UR = uniformly rectifiable in the sense of David and Semmes.
*Blow-up limits:* W(mu) is the set of weak limits of the measures mu_{x_i,s_i}, mu_{x,s}(A) = s^{-1}mu(x+sA), x_i in supp mu, s_i > 0, s_i/diam(supp mu) -> 0 (no condition on s_i if the support is unbounded).

For an AD-regular nu with unbounded support let
    C_nu(z) = int[1/(z-w)+1_{|w|>1}/w]dnu(w),   u_nu(z) = int[K(z-w)+1_{|w|>1}K(w)]dnu(w)   (z outside supp nu).
Both functions are in L^p_loc for all p < infinity; dbar C_nu = pi nu and dbar u_nu = -d C_nu in the sense of distributions.

nu has *constant densities of all orders* if there are complex numbers lambda, gamma_1, gamma_2, ... such that with C = C_nu, u = u_nu-lambda, gamma(t) = sum_{m>=1}gamma_mt^m
    dbar( t u e^{tC} ) + d( e^{tC} ) = t gamma(t) dbar( e^{tC} )                         (*)
as formal power series in t with distributions as coefficients (e^{tC} = sum t^mC^m/m!).

## Statements
**Theorem 1.** Let mu be AD-regular, T_K bounded on L^2(mu), and let mu be not UR. Then W(mu) contains a measure nu which has constant densities of all orders and whose support is not contained in a line.

**Theorem 2.** Let nu be AD-regular with unbounded support and with constant densities of all orders. Then the power series gamma converges near 0 and extends to a meromorphic function in the whole plane. If this function has at least one pole, then nu = D H^1|_L for some line L and some D > 0.
(For nu = D H^1|_L, L with direction e^{i alpha}, one has t gamma(t) = e^{-2i alpha}(s cot s-1), s = pi D e^{-i alpha}t.)

**Theorem 3.** Let mu be AD-regular, T_K bounded on L^2(mu), mu not UR. Then W(mu) contains a measure nu with constant densities of all orders, with entire gamma, such that for some c > 0, for all x in supp nu, all r > 0 and all lines L there is y in supp nu ∩ B(x,r) with dist(y,L) >= cr.

**Corollary 4.** Let mu be AD-regular, E = supp mu. Suppose that for every eps > 0 there is N such that for every x in E and 0 < r <= diam E, r < infinity, there are y in E, s >= r/N and a line L with B(y,s) ⊂ B(x,r) and dist(w,L) <= eps s for all w in E∩B(y,s). If T_K is bounded on L^2(mu), then mu is UR. In particular T_K is unbounded on L^2(mu) if E is purely unrectifiable.

**Corollary 5.** Let nu be AD-regular with unbounded support and constant densities of all orders. If some weak limit of measures nu_{x_i,r_i}, x_i in supp nu, r_i > 0, is of the form D H^1|_L, L a line, then nu is of this form. This is the case if H^1(supp nu ∩ Gamma) > 0 for some rectifiable curve Gamma.

## Results that may be quoted
(i) Existence of dyadic cubes with small boundaries on AD-regular sets. (ii) Azuma-Hoeffding inequality. (iii) David-Semmes: the Carleson condition for the numbers beta_1 implies UR. (iv) [earlier result of this project] If nu is AD-regular with unbounded support, satisfies the coefficients of t^2 and t^3 of (*), and supp nu is locally a C^1 arc off a closed discrete set, then nu = D H^1|_L.
(v) [earlier result of this project] Theorem 1 with "all orders" replaced by "orders t^2 and t^3".
