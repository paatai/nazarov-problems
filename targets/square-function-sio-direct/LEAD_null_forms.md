Curated by Paata Ivanisvili

# N058: a direct route by null forms (lead, 22 December 2026, 01:10 PT)

Nothing here is audited. Parts marked [proved] have a complete short argument below; parts marked [numerical] are linear programmes on grids.

Notation: x,y,z points, P=|x-y|^2, Q=|x-z|^2, R=|y-z|^2, p=|x-y|, q=|x-z|, theta = angle at x. For a kernel F(x;y,z), symmetric in y,z, homogeneous of degree -2s and rotation invariant about x, write F=(pq)^{-s} sum_l F_l(log(p/q)) P_l(cos theta); its multipliers F_l(tau), tau real, are the Fourier transforms.
Then iint F dnu dnu = sum_l int F_l(tau)|A_{l,tau}nu(x)|^2 dtau, A_{l,tau}nu(x)=int |y-x|^{-s-i tau}Y_l((y-x)/|y-x|)dnu(y). Sym F = F(x;y,z)+F(y;z,x)+F(z;x,y). A *null form* is an F with Sym F=0; then int iint F dnu dnu dnu = O(Lambda^2 nu(R^d)) after truncation.

## 1. The range 0<s<1: (iii) => (i) directly [proved, please check]
Let h be even, positive definite, h(0)=1, with Fourier transform >=0 supported in |tau|<=tau_0, where the Mellin transform of the profile phi of (iii) has no zero; replace h(u) by h(eps u). Put F_h=(y-x).(z-x)(pq)^{-s-1}h(log(p/q)). Then
(a) int iint F_h <= C int S_nu^2 dnu + C Lambda^2 nu (Plancherel in tau, truncation at |x-y|,|x-z|>delta);
(b) Sym F_h >= c L^{-2s} pointwise, L = longest side, if eps is small: for non-degenerate triangles by continuity from h=1 (Prat's inequality for the Riesz kernel, 0<s<1); if the shortest side is p<<L, the two terms with p add up to p^{-s-1}(y-x).[G(z-x)-G(z-y)], G(w)=w|w|^{-s-1}h(log(p/|w|)), which is O(L^{-2s}(p/L)^{1-s}), and the third term is >= L^{-2s}/2;
(c) for every odd kernel k with |k|<=|x|^{-s}, |grad k|<=|x|^{-s-1}: |sum_cyc k(x-y)k(x-z)| <= C L^{-2s} (NOTE.md, Section 4). Hence ||T_k 1_Q||^2_{L^2(mu|Q)} <= C int_Q S(1_Q)^2 dmu + C mu(Q), and the T1 theorem for antisymmetric kernels gives (i).
For s=1 (b) fails on collinear triples (p close to r), so null forms are needed.

## 2. All null forms whose multipliers vanish at tau=0
Let L_x = P d_P - Q d_Q + (P-Q) d_R and L_y, L_z its cyclic images (x->y->z->x: P->R->Q->P). Then [L_x,L_y]=L_x+L_y (cyclically), R L_x+Q L_y+P L_z=0, and L_x is d/dt (t=log(p/q)) at fixed theta, so its multiplier is i tau.
If N=L_x(M_x), M_x antisymmetric under y<->z, then N is null iff L_x M_x+L_y M_y+L_z M_z=0. Two families of solutions, lambda antisymmetric under all transpositions:
   M_x = R lambda_1        and        M_x = (L_y - L_z - 2) lambda_2.
A dimension count says that these are all. For monomials: P^{-a}Q^{-b}R^{-c}, a+b+c=s, has multiplier pi^{d/2} Gamma(d/2-c)/Gamma(c) g_b conj(g_a), g_b=Gamma((l+s)/2-b+i tau/2)/Gamma((l+d-s)/2+b-i tau/2).
*Why tau=0 is special:* Phi = Area(x,y,z)^{s-d} is symmetric, positive definite about every vertex, has no degree one part, and sits at tau=0, l even ("fractional s-planes"; for integer s these are the s-planes). Hence every null form that is >=0 in all degrees l != 1 vanishes at tau=0 for even l. This is harmless, since the multipliers b_l of the Riesz energy vanish there too.

## 3. (iii) => Riesz transform bounded, for 1<=s<d [numerical]
Identity (targets/riesz-square-function/constructor_A.md, Theorem 2'): 2(s-1) int |R^s_delta nu|^2 dnu = int Q_{x,delta}(nu) dnu + O(Lambda^2 nu), multipliers b_l(tau)=c tau Im k_l(tau). If a null form N has
   N_l(tau) >= b_l(tau) for all l != 1 and all tau,   N_1(tau) >= b_1(tau) for |tau|>=T,
where the Mellin transform of phi has no zero on |tau|<=T, then int |R^s nu|^2 dnu <= C int S^2 dnu + C Lambda^2 nu, and the T1 theorem gives the boundedness of R^s. No geometry is used. (For the profiles of the paper: non-increasing, 1 on [0,1), 0 on [2,infinity): no zero for |tau| < pi/log 2.)
The linear programme (code_lead/n58b.py; exact Gamma multipliers; both families, exponents inside the convergence range) is strictly feasible for s=1, d=2 (T=0.3), 3, 10; s=1.5, d=2; s=2, d=3; s=3, d=12, 40; s=5, 9, 20, d=40 (T=1). For s=50, d=100 it was not (small families only).
*Descent:* integrating out extra dimensions (targets/riesz-square-function-all-pairs/NOTE_from_integer_case.md, Section 1) carries a certificate for (s',d') to (s'-j,d'-j), and restriction lowers d. For odd integer s the multipliers are polynomials after division by |G_0|^2, so exact rational certificates are possible; the machinery is in targets/riesz-null-forms-integer/code_A/.

## 4. General kernels of Mattila-Preiss type, s>=1 [open]
For K=x|x|^{-s-1}|x|^{i sigma} the same method applies (Hermitian version). For general psi one needs, for two profiles at the scales 2^j and 2^{j+m}, sum_j a_j<K_j nu,K_{j+m} nu> = O(2^{-alpha m}) int S^2 for arbitrary bounded a_j.
<K_j nu,K_k nu> is half the integral of K_j(y-x).[K_k(z-x)-K_k(z-y)], of size 2^{-m} but with parts of degree l=0,2,... that do not vanish at tau=0. Wanted: a non-homogeneous null form that removes these parts in both variables, i.e. F+N = (pq)^{-s} D_p D_q[...] at fixed theta; then the strict positivity in Section 3 (with a margin) finishes the proof.
On s-planes this is Plancherel's theorem; the only obstruction that I see (Area^{s-d}) is harmless.
