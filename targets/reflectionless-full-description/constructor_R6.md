Curated by Paata Ivanisvili

# An infinite-dimensional family of reflectionless measures without continuous symmetry, in every dimension (N060)

Problem N060. Constructor R, sixth report, 30 December 2026. It uses the method of `constructor_R.md` ([R1]) and `constructor_R3.md` ([R3]), both audited.

**Status: PARTIAL for N060.** Proved: for every d >= 2 and s in (d-1,d) there is a real-analytic family of reflectionless measures, parametrized injectively up to at most four coincidences by an open subset of an infinite-dimensional Banach space, none of which is invariant under a one-parameter group of rigid motions. They consist of infinitely many layers of prescribed masses, one of which is light and buckles between its heavy neighbours, periodically in all d-1 horizontal directions. So (i) the measures without a (d-1)-dimensional symmetry are not described by finitely many parameters, and not even by a countable union of finite-dimensional families; (ii) outside the symmetric class the ordered masses do not determine the measure.

## 1. Claims

n = d-1, beta = s-n in (0,1), J = Z+1/2, J_0 = J with 0 added, <j> = 1+|j|, x = (x',y) in R^n x R. Let WW be the Banach space of the real sequences om = (om_j), j in J, with |om|_WW = sup <j>^3|om_j| < infinity and sum om_j = 0. SS is the class of the functions on (R/2piZ)^n that are even in every variable and invariant under permutations of the variables; S(th) = cos th_1+...+cos th_n.

**Theorem F.** There are w_* in (0,1/4), del > 0, eps_0 > 0 and, for om in WW, |om|_WW < del, and |eps| < eps_0, measures
mu_{om,eps} = sum over j in J_0 of w_j(1+sigma_j(kx'))dx' on the surfaces y = p_j+h_j(kx'),  w_0 = w_*, w_j = 1+om_j (j in J),
with k > 0, h_j in C^{1}, sigma_j continuous, both in SS and of mean 0, p_j increasing in j, such that:
(a) mu_{om,eps} is diffuse, has restricted growth and is reflectionless for the s-Riesz transform; (k,p,h,sigma) is a real-analytic function of (om,eps) in the norms of Section 3; the component of h_0 along S is eps, and (h,sigma) = eps(e+O(|om|_WW+|eps|)) with a fixed sequence e whose h_0-component is S+(small terms without S-component), all with the weight <j>^{-1-beta};
(b) mu_{om,0} is the product measure m_n x sum w_jdelta_{p_j}; for eps != 0, mu_{om,eps} is invariant under no one-parameter group of rigid motions of R^d; in particular it is not a product and not rotation invariant;
(c) a measure mu_{om,eps} is congruent (by a rigid motion) to mu_{om',eps'} only if eps' = +-eps and om' = om or om'_j = om_{-j}.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemma F.1 (stiffness of the lattice, Green function) | [proved] |
| Lemma F.2 (the force is an analytic map between weighted spaces) | [proved] |
| Lemma F.3 (base configuration; linearization; one simple critical mode) | [proved] |
| Theorem F | [proved] |
| Newton solutions with one light layer in a period of three (Section 7) | [numerical], not used |

Nobody else has checked the text.

## 3. Spaces and the force

Let c_1sgn(t)|t|^{-beta} = int_{R^n}K_y(u,t)du, c_1 > 0, k(t) = sgn(t)|t|^{-beta}, gam = 1+beta, alpha in (0,1-beta), eta = beta+alpha < 1. l_gam is the space of the sequences f on J with |f| = sup <j>^gam|f_j| < infinity. Constants C, c do not depend on w_* in (0,1/4).

**Lemma F.1.** Let (H_0pi)_i = beta c_1sum_{j != i}|i-j|^{-1-beta}(pi_i-pi_j), i in J. There is a convolution operator G_0 with H_0G_0f = f for f in l_gam and, for pi = G_0f, |pi_j| <= C|f|<j>^{beta-1}, |pi_{j+1}-pi_j| <= C|f|<j>^{-del_1}, del_1 = min(2-beta,1+beta) > 1; moreover pi = 0 only for f = 0.
Proof. H_0 is the multiplier b(z) = 2beta c_1sum_{v>=1}v^{-1-beta}(1-cos zv) > 0 for z != 0 mod 2pi, and by the expansion of the polylogarithm b(z) = c|z|^beta+(even analytic function vanishing at 0), |z| < 2pi, c > 0. So 1/b is integrable and |(1/b)^{(m)}| <= C|z|^{-beta-m} for m <= 3, and its Fourier coefficients satisfy |G_0(v)| <= C<v>^{beta-1}, |G_0(v+1)-G_0(v)| <= C<v>^{beta-2} (split the integral at |z| = 1/|v| and integrate by parts). The bounds for pi follow from sum_i<j-i>^{-p}<i>^{-q} <= C<j>^{-min(p,q)} if max(p,q) > 1 >= min(p,q) or p, q > 1. H_0G_0f = f by multiplying the symbols. QED

Let PP = G_0(l_gam), normed by |pi|_PP = |f|. *Reference positions:* q_j = j+(w_*/2)sgn j for j in J, q_0 = 0. The unknowns are z = (p_0,pi,h,sigma) in Z := R x PP x X_1 x X_2, p_j = q_j+pi_j for j in J;
X_1: h = (h_j), j in J_0, h_j in C^{1,eta} and in SS, mean 0, sup <j>^gam|h_j|_{C^{1,eta}} < infinity;  X_2: the same for sigma_j with C^eta.
F^i = (F^i_{x'},F^i_y)(th) is the force on the point of the layer i over x' = th/k: principal value of int K(X-X')dmu(X') on the layer i, symmetric summation over the other layers. Put G^i = F^i_{x'}+kF^i_ygrad h_i, a gradient: it is a multiple of grad_th of the potential of mu restricted to the layer i (for smooth data by differentiation, in general by density). So we look at Phi = ((F^i_y)_i,(G^i)_i) with values in Y_1 x Y_2,
Y_1: f_i in C^alpha and in SS, sup <i>^gam|f_i|_{C^alpha} < infinity;  Y_2: g_i = grad psi_i, psi_i in C^{1,alpha} and in SS, sup <i>^gam|g_i|_{C^alpha} < infinity.
Phi = 0 if and only if F^i = 0 for all i.

**Lemma F.2.** For |om|_WW, |z|_Z small and k in a compact subset of (0,infinity), (om,k,z) -> Phi is real-analytic with values in Y_1 x Y_2.
Proof. *Self-force.* In polar coordinates v = r omega, the layer i acts on itself by k^{beta}w_i int_{S^{n-1}/+-}d omega int_0^infinity r^{-1-beta}[A(th,r omega)-A(th,-r omega)]dr with A as in [R1], Section 4 (homogeneity: K is of degree -s and dv = r^{n-1}dr d omega, n-1-s = -1-beta). [R1], Lemma A.1 applies for each omega with s replaced by 1+beta, uniformly in i and with the weight <i>^{-gam}.
*Layer j != i, undulated part.* Let D = p_i-p_j (|D| >= c<i-j>, |D| >= 1/4), zeta = h_i(th)-h_j(th-ku). The layer j acts by w_jint K(u,D+zeta)(1+sigma_j(th-ku))du = w_jc_1k(D)e_y+w_j(T_1+T_2+T_3),
T_1 = int d_yK(u,D)zeta du+int K(u,D)sigma_j(th-ku)du, T_2 = int d_yK(u,D)zeta sigma_jdu, T_3 = int [K(u,D+zeta)-K(u,D)-d_yK(u,D)zeta](1+sigma_j)du.
In T_1 the term with h_i is -beta c_1|D|^{-1-beta}h_i(th)e_y (int d_yK_{x'}du = 0). The terms with h_j and sigma_j have mean 0; they are convolutions with the periodizations of smooth kernels whose Fourier transforms at xi != 0 are O(exp(-|xi||D|/2)), so their C^{1,alpha} norms are <= Ce^{-k|D|/4}(|h_j|+|sigma_j|). As |d_y^mK(u,D)| <= C^mm!|(u,D)|^{-s-m} and int|(u,D)|^{-s-m}du <= C|D|^{-beta-m}, |T_2| <= C|D|^{-1-beta}(|h_i|+|h_j|)|sigma_j| and |T_3| <= C|D|^{-2-beta}(|h_i|+|h_j|)^2 in C^{eta}, with convergent power series in zeta (|zeta| <= |D|/4). The sums over j have the weight <i>^{-gam}, because sum_j<i-j>^{-p}<j>^{-gam} <= C<i>^{-gam} for p >= gam and sum_jw_j|D|^{-gam} <= C. Everything is analytic also in p_i-p_j, k and w_j.
*Mean part.* M_i := c_1sum_{j != i}w_jk(p_i-p_j) (symmetric summation), i in J_0. We show M in R x l_gam, analytically. (1) *Reference configuration* pi = 0, p_0 = 0, om = 0: M_0 = 0 by symmetry; for i > 0, since sum_{j in J,j != i}k(i-j) = 0 (symmetric summation), M_i/c_1 = sum_{m = 1/2,3/2,...}[(i+m+w_*)^{-beta}-(i+m)^{-beta}]+w_*(i+w_*/2)^{-beta} = O(w_*i^{-1-beta}), because beta sum_m(i+m)^{-1-beta} = i^{-beta}+O(i^{-1-beta}). (2) *Masses:* sum_jom_jk(q_i-q_j) = O(|om|<i>^{-1-beta}), since sum om_j = 0 and sum|j||om_j| < infinity (for |j| < |i|/2 compare with k(q_i); for the other j use |om_j| <= C|i|^{-3}). (3) *Light layer:* w_*[k(q_i+pi_i-p_0)-k(q_i)] = O(w_*<i>^{-1-beta}(|p_0|+|pi_i|)). (4) *Displacements:* sum_{j in J}w_j[k(q_i-q_j+pi_i-pi_j)-k(q_i-q_j)]. The linear part with w_j = 1 and |i-j| in place of |q_i-q_j| is -(H_0pi)_i/c_1, in l_gam by definition of PP. The replacement of the distances concerns only i, j on opposite sides and costs Cw_*sum_{ij<0}<i-j>^{-2-beta}|pi_i-pi_j| <= Cw_*|pi|<i>^{-1-beta}; the factor om_j costs C|om||pi|<i>^{-1-beta}. The terms of order m >= 2 are <= C^msum_j<i-j>^{-m-beta}|pi_i-pi_j|^m; for |i-j| <= |i|/2, |pi_i-pi_j| <= C|pi||i-j|<i>^{-del_1}, which gives C|pi|^2<i>^{1-beta-2del_1} <= C|pi|^2<i>^{-1-beta}, and for |i-j| > |i|/2 the sum is <= C|pi|^2<i>^{-1-beta}. For i = 0 all is clear. So M is given by convergent power series. QED
In particular, at (om,z) near (0,0) the derivative of (M_i)_{i in J} with respect to pi is -H_0+O(w_*+|om|+|z|) as an operator PP -> l_gam.   (1)

## 4. The base configuration and its linearization

**Lemma F.3.** For w_* small enough the following holds. (i) For |om|_WW <= del there is exactly one small zero (p_0,pi)(om) of M in R x PP, analytic in om, and D_{(p_0,pi)}M is an isomorphism of R x PP onto R x l_gam there. (ii) Let om = 0 and let L_k be the derivative of Phi with respect to (h,sigma) at this zero with h = sigma = 0. There is an interval [k_-,k_+] and exactly one k_c in it for which L_k : X_1 x X_2 -> (elements of Y_1 x Y_2 with int f_i = 0 for all i) is not an isomorphism. L_{k_c} has a one-dimensional kernel, spanned by e = (h,sigma) with S-component of h_0 equal to 1, a closed range of codimension one, and (dL_k/dk)e at k_c is not in the range.

Proof. (i) For om = 0, w_* = 0 the derivative of (M_0,(M_i)_{i in J}) is block triangular with the diagonal entries -beta c_1sum_{j in J}|j|^{-1-beta} < 0 and -H_0, an isomorphism; by (1) this persists for small w_*, om, z, with bounds independent of w_*. M = O(w_*+|om|) at (p_0,pi) = 0. The analytic implicit function theorem (contraction) gives the zero, |pi| <= C(w_*+|om|).
(ii) On the Fourier mode nu in Z^n, nu != 0, xi = k|nu|, L_k acts on the coefficients (a_i), (b_i) of (h_i), (sigma_i) by
F_y: (w_ic_2xi^{1+beta}-S_i)a_i+sum_{j != i}w_j(e_{ij}a_j+o_{ij}b_j);  G (potential): w_ic_3xi^{beta-1}b_i+sum_{j != i}w_j(e'_{ij}a_j+o'_{ij}b_j),
c_2, c_3 > 0, S_i = beta c_1sum_{j != i}w_j|p_i-p_j|^{-1-beta} in [S_-,S_+] with 0 < S_- < S_+ independent of w_* (the light layer has neighbours at distance about 1/2), and all coupling coefficients are <= Cexp(-xi|p_i-p_j|/2)(1+xi)^2: self-terms by [R1], Section 5, in n variables, the others by T_1. Note that the second row has no diagonal term in a_i, because the force of the flat layers on each other is 0.
Let xi_0 = (S_0/(w_*c_2))^{1/(1+beta)}, which tends to infinity as w_* -> 0, and k_+- = 1.1^{+-1}xi_0. For k in [k_-,k_+]:
- i in J: c_2xi^{1+beta}-S_i >= c_2xi^{1+beta}/2.  - i = 0, |nu| >= 2^{1/2}: |w_*c_2xi^{1+beta}-S_0| >= c w_*xi^{1+beta}, since 2^{1/2}/1.1 > 1.
Divide the rows by w_ixi^{1+beta}, w_ixi^{beta-1}. Except for the entry (i = 0, |nu| = 1) the diagonal is bounded and bounded away from 0, and the remaining entries have the norm <= Cw_*^{-1}e^{-k_-/8}, small for small w_*, on the sequences with the weight <i>^{-gam}. So these parts are invertible, and for |nu| = 1 (one function S in SS) elimination of all other coefficients leaves for a_0 the factor
d(k) = w_*c_2k^{1+beta}-S_0+r(k), |r|+|r'| <= Cw_*^{-1}e^{-k_-/8}, r analytic.
As d changes sign on [k_-,k_+] and d' >= S_0/(2k_+) > 0 there, d has exactly one zero k_c, and it is simple.
This holds in the Hoelder spaces: for i in J, c_2(k|D|)^{1+beta}-S_i is an isomorphism of the mean-zero part of C^{1,eta} = C^{1+beta+alpha} onto that of C^alpha with inverse bounded uniformly in i (Neumann series, k large); (k|D|)^{beta-1} maps C^{eta} onto C^{1,alpha}; for i = 0 the operator is the same up to a multiple of h_0, so of Fredholm index 0; and the couplings are smoothing with norm <= Ce^{-k_-/8} between the weighted spaces. QED

## 5. Proof of Theorem F

*Bifurcation with the masses as parameters.* Fix w_* as in Lemma F.3. For om small let z(om) = (p_0(om),pi(om),0,0) be the zero of Lemma F.3(i); Phi(om,k,z(om)) = 0 for all k. Let Z_1 be the closed subspace of Z of the z for which h_0 has no component along S, and e also the vector (0,0,e) in Z. For eps != 0 put
Psi(om,k,eps,psi) = eps^{-1}Phi(om,k,z(om)+eps(e+psi)), psi in Z_1, and Psi(om,k,0,psi) = D_zPhi(om,k,z(om))(e+psi).
Psi is real-analytic near (0,k_c,0,0), Psi(0,k_c,0,0) = 0. Its derivative with respect to (k,psi) at this point is (kap,psi) -> kap(dL_k/dk)e+D_zPhi psi. At h = sigma = 0 the mean parts of F_y depend to first order only on (p_0,pi), the other parts only on (h,sigma); so by Lemma F.3 this derivative is an isomorphism of R x Z_1 onto Y_1 x Y_2. The analytic implicit function theorem gives k(om,eps), psi(om,eps) with Psi = 0, k(0,0) = k_c, psi(0,0) = 0. The measures with the data z(om)+eps(e+psi) have F^i = 0 on all layers. For small parameters |sigma_j| <= 1/2, w_j > 0 and |h_j| <= 1/16, the layers lie in disjoint slabs |y-p_j| <= 1/16 (neighbouring p_j differ by at least 1/4).

*(a)* mu is a sum of measures with bounded density on C^{1,eta} surfaces, one in each of these slabs, so mu(B(X,r)) <= C(r^n+r^{n+1}), and the argument of [R1], Section 7, applies word for word with S_J = {|y| < p_J+1/8}: F^i = 0 for all i implies that mu is reflectionless.

*(b)* eps = 0: h = sigma = 0. Let eps != 0 and suppose mu is invariant under the rigid motions g_t = exp(t xi), t in R. The support is the union of the layers, which lie in disjoint slabs, so by continuity g_t maps every layer to itself. A layer has bounded distance from the hyperplane {y = p_j} and projects onto it; so the linear part R_t of g_t maps R^n x {0} to itself, g_t(x',y) = (R_tx'+tau_t,y+c_t), and c_t = 0, since g_t preserves the layer 0 and h_0 has mean 0 on large balls. Hence f(x') := h_0(kx') satisfies f(R_tx'+tau_t) = f(x'). f is a trigonometric series with frequencies in kZ^n, and its coefficients at the frequencies +-k e_1, ..., +-k e_n are eps/2 != 0. The set of the frequencies of f is invariant under R_t and countable, so by continuity R_t fixes k e_1, ..., k e_n, and R_t = 1. Then g_t is a translation by t v, v in R^n, and comparing the coefficients at k e_i, exp(i k t v_i) = 1 for all t, so v = 0. So the group is trivial.

*(c)* Let g be a rigid motion with g_#mu_{om,eps} = mu_{om',eps'}. It maps layers to layers, and w_j is the mean density of the layer j per unit area of R^n; the light layer is the only one with a density mean < 1/4, so it is mapped to the light layer, and the order of the layers is preserved or reversed: om'_j = om_j or om'_j = om_{-j} for all j. The eps with h_0 having the S-component eps is determined up to its sign: g acts on R^n by a rigid motion x' -> Rx'+tau, on y by +-1 and a translation, and the largest modulus of the Fourier coefficients of h_0(k .) at the frequencies of the smallest length that occur is |eps|/2. So |eps'| = |eps|. QED

## 6. What this says about the question

**Corollary.** For every d >= 2 the set of the reflectionless measures on R^d without a one-parameter symmetry group, modulo rigid motions and with the vague topology, is not a countable union of finite-dimensional subsets.
Proof. For t in the Hilbert cube [0,1]^N let om(t) = c sum_{m>=1}m^{-5}(1+t_m)(del_{2m-1/2}-del_{2m+1/2}), c small, and fix a small eps > 0. The map t -> om(t) is continuous into WW (the weights <j>^3 leave a summable factor), so t -> mu_{om(t),eps} is continuous for vague convergence. It is injective modulo rigid motions by Theorem F(c), since om(t) vanishes for j < 0 and not for all j > 0. The cube is compact, so this is a homeomorphism onto its image, and the Hilbert cube is not a countable union of finite-dimensional subsets (Hurewicz). QED

- So outside the symmetric class no description by finitely many real parameters exists, not even locally or in countably many pieces. (By "countably many real parameters" nothing is excluded: the ordered masses are such parameters.)
- For each om the measures mu_{om,eps}, |eps| < eps_0, have the same ordered masses. So in R^d the ordered masses are complete invariants only within the class of the measures with a (d-1)-dimensional symmetry group (constructor_R2.md, constructor_R4.md).
- Mechanism: a light layer is held by its heavy neighbours, its self-repulsion is unstable against bending for short waves, and at one wave number the two effects balance. The heavy layers and all other wave numbers are far from this resonance, so the critical mode is isolated although there are infinitely many layers. (For equal masses, [R1], it is the end of a band.)

## 7. Numerical check (not used)

code_R/light.py, d = 2, s = 1.5, three layers per vertical period 3, four harmonics per function, Newton's method with fixed first coefficient eps of h_0. All four cases converged; the maximum of |F| over all layers was at most 1.5e-7.

| w_0, w_1, w_2 | eps | k | first coefficients of h_1, h_2 | p_1, p_2 |
|---|---|---|---|---|
| 0.2, 1, 1 | 0.01 | 4.331297 | -0.000046, -0.000046 | 0.823591, 2.176409 |
| 0.2, 1, 1 | 0.03 | 4.349091 | -0.000137, -0.000137 | 0.823612, 2.176388 |
| 0.2, 1.2, 0.9 | 0.01 | 4.475375 | -0.000022, -0.000070 | 0.901642, 2.259970 |
| 0.2, 1.2, 0.9 | 0.03 | 4.494979 | -0.000066, -0.000206 | 0.901636, 2.259921 |

The bending is concentrated on the light layer.

## 8. Literature

As in [R1], Section 11 with its errata. Localized critical modes at a defect of a periodic structure are a standard idea; I know no earlier use for reflectionless measures. The Green function of H_0 is that of a symmetric stable-like walk on Z of index beta < 1.

## 9. Steps an auditor should attack

1. Lemma F.1: the decay of G_0 and of its differences; that PP contains no constants, so that translations are fixed.
2. Lemma F.2, mean part: the reference positions q_j (shift by w_*/2) make the residual decay like <i>^{-1-beta}; the quadratic terms for beta close to 1 and close to 0.
3. Lemma F.2: G^i is a gradient; analyticity with the weights.
4. Lemma F.3: constants independent of w_*, exponential smallness of the couplings against w_*^{-1}; only |nu| = 1 is critical, and in SS it is one-dimensional.
5. Theorem F(b): one-parameter groups in R^d, d >= 3, including screw motions.
6. Corollary: injectivity modulo rigid motions.

## 10. Proposed sheet text (LaTeX)

\item[(40)] \emph{Outside the symmetric class: infinitely many parameters}. For every $d\ge2$, $s\in(d-1,d)$ there is a real-analytic family of reflectionless measures $\mu_{\omega,\varepsilon}$, with $\omega$ in a ball of an infinite-dimensional Banach space of sequences and $|\varepsilon|<\varepsilon_0$, such that for $\varepsilon\ne0$ none of them is invariant under a one-parameter group of rigid motions, and at most four of them are congruent to a given one. They consist of infinitely many layers $y=p_j+h_j(kx')$, $x'\in\R^{d-1}$, with densities $w_j(1+\sigma_j(kx'))$, where $h_j$ and $\sigma_j$ are $2\pi$-periodic in all variables; the masses are $w_j=1+\omega_j$ except for one light layer, which buckles between its neighbours: $h_0=\varepsilon\sum_i\cos\theta_i+\dots$. For $\varepsilon=0$ they are product measures with the same ordered masses. Consequently the reflectionless measures without continuous symmetry are not a countable union of finite-dimensional families, and outside the class of (38) the ordered masses do not determine the measure. New as far as we can tell.
