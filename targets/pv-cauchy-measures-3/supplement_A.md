Curated by Paata Ivanisvili

# N054, supplement to constructor_A.md: positive and real solutions in the plane, and an explicit construction of the approximations

Constructor A, target `pv-cauchy-measures-3`, Tuesday 22 December 2026. Notation, tools (T1), (T2), Lemmas 3.1, 3.2 and Theorem 1 are those of `constructor_A.md`. This file removes the first open item of its Section 8: positive solutions off a line are limits of positive elementary ones.

**Status: PROVED (Theorems 5 and 6).** Checked by nobody else yet.

# S0. Statements

A *motion of size d* (0<d<1/4) is a homeomorphism Psi of C with |Psi(z)-z|<=d and |(Psi(z)-z)-(Psi(w)-w)|<=d|z-w| for all z, w. Psi_*mu is the image of the measure mu.

**Theorem 5.** Let nu be a finite positive measure on C without atoms. Then C(nu)=0 nu-almost everywhere if and only if for every d>0 there are a positive elementary solution nu' without atoms and a motion Psi of size d with ||Psi_*nu'-nu||<d. The same is true for real measures nu and real elementary solutions nu' without atoms that have a constant sign on each of their arcs.
(For these nu' the arcs are analytic, (Cnu')^2=R is a rational function with at most simple poles, and the arcs are trajectories of the quadratic differential -R(z)dz^2. The positive ones are critical measures with respect to a finite set in the sense of Martinez-Finkelshtein and Rakhmanov.)

**Theorem 6.** Let nu be a finite complex measure without atoms with C(nu)=0 |nu|-almost everywhere, and d>0. There are finitely many disjoint Borel sets I_j with |nu|(C\U I_j)<d and diam I_j<d, and disjoint C^1 arcs s_j with dist(s_j,I_j)<d, such that there is exactly one elementary solution nu' without atoms that is carried by the arcs s_j and satisfies nu'(s_j)=nu(I_j) for all j; and ||nu'-nu||<d.
(So nu' = (i/pi)(P/rho_+)dw, where the coefficients of P solve a linear system with the right side (nu(I_j)). This is a second, constructive proof of the approximation in Theorem 1(a).)

*Why a motion.* A positive elementary solution lives on analytic arcs. The set that carries nu may meet all analytic arcs in length zero. I do not know whether the motion can be avoided for some nu; for complex nu' it is not needed (Theorem 1).

# S1. Theorem 5, "if"

Let nu_n, Psi_n belong to d_n=2^{-n}, n>=3. Let mu_n=(Psi_n)_*nu_n, th_n=Psi_n^{-1}-id; then |th_n(x)-th_n(y)|<=2d_n|x-y|. The measures mu_n live on Lipschitz images of C^1 arcs. Let S be the union of these sets for all n, a countably rectifiable set. As sum||mu_n-nu||<infinity, nu=g H^1|_S, mu_n=g_n H^1|_S and g_n->g almost everywhere on S. Let Gamma be a C^1 arc; H^1-almost all of S lies on countably many of them.
Let k_n(x,y)=1/(x-y+th_n(x)-th_n(y)) and D_n(x,y)=k_n(x,y)-1/(x-y). Then |D_n(x,y)|<=4d_n/|x-y|, and D_n is a Calderon-Zygmund kernel with constants <=c d_n. By [CMM] (kernels F((A(x)-A(y))/(x-y))/(x-y) with analytic F and Lipschitz A) the operator with kernel D_n is bounded on L^2(Gamma) with norm <=c_Gamma d_n. As for the Cauchy kernel ([MM]; for general Calderon-Zygmund kernels: F. Nazarov, S. Treil, A. Volberg, Weak type estimates and Cotlar inequalities for Calderon-Zygmund operators on nonhomogeneous spaces, Int. Math. Res. Not. 1998, no. 9, 463-487) its maximal operator D_{n,*} satisfies H^1({x in Gamma: D_{n,*}mu(x)>t})<=c_Gamma d_n||mu||/t for all finite complex measures mu on C.
For mu_n-almost every x the principal value of int k_n(x,y)dmu_n(y), with the truncation |Psi_n^{-1}(x)-Psi_n^{-1}(y)|>r, is C(nu_n)(Psi_n^{-1}(x))=0. The truncation |x-y|>r differs from it only for (1-4d_n)r<=|x-y|<=(1+4d_n)r. At almost every x the |mu_n|-mass of this annulus is at most c d_n|g_n(x)|r for small r. Hence for almost every x in Gamma with g_n(x) not 0
  |C(mu_n)(x)| <= D_{n,*}mu_n(x) + c d_n|g_n(x)|.
As sum d_n<infinity, D_{n,*}mu_n->0 almost everywhere on Gamma. As in Section 4 of constructor_A.md C(mu_n)->C(nu) almost everywhere on Gamma. So C(nu)(x)=0 for almost every x in S with g(x) not 0. QED

# S2. The lattice

c, C are positive constants that depend only on tau and Lambda (below); they change from line to line. Let s>0, 0<tau<1/8, 0<l<=(1-tau)s/2, m in C\{0}. For n in Z let the measure w^{(n)} on [ns-l,ns+l] be the translate by ns of the measure w^{(0)} with the density
  (2.1)  (m/s) cos(pi x/s) ( sin^2(pi l/s)-sin^2(pi x/s) )^{-1/2},  |x|<l.
It is the image of (m/pi)dt on (0,pi) under t->x_l(t)=(s/pi)arcsin(sin(pi l/s)cos t). So it is symmetric, its mass is m, and |dx_l(t)/dl|<=1.
Let T(z)=sin(pi z/s)(1-sin^2(pi l/s)/sin^2(pi z/s))^{1/2} with the principal branch. It is holomorphic off the union of the lattice segments, T^2=sin^2(pi z/s)-sin^2(pi l/s), and T has opposite boundary values on the two sides of each segment.

**(2.2)** *sum_n Cw^{(n)} = (pi m/s)cos(pi z/s)/T(z) (symmetric summation). So the principal value of the left side is 0 on the lattice segments.* Indeed both sides have the same jumps and singularities O(|z-e|^{-1/2}) at the end points; the difference is entire, has the period s and tends to 0 as |Im z|->infinity, since both sides tend to -+i pi m/s.
Let Q^0(z)=(z^2-l^2)^{1/2}(pi m/s)cos(pi z/s)/T(z). On (-l,l)
  (2.3)  Q^0(x)=(pi m/s)cos(pi x/s)( (l^2-x^2)/(sin^2(pi l/s)-sin^2(pi x/s)) )^{1/2},   c|m|<=|Q^0(x)|<=C|m|, Q^0/m>0,
because sin^2 a-sin^2 b=sin(a-b)sin(a+b) and 0<a+-b<=pi(1-tau). Q^0 is holomorphic and bounded by C|m| in the tau l/8-neighbourhood of [-l,l].

**Lemma S1.** Let 0<l<1/2, and let h_n, n in Z, be measures on [n-l,n+l] with h_n([n-l,n+l])=0 and densities q_n(x)(l^2-(x-n)^2)^{-1/2}, q_n continuous, |q_n|<=C_0. If sum_n h_n has the principal value 0 on all these segments, then h_n=0 for all n.
*Proof.* f=sum_n Ch_n converges absolutely off the segments, since |Ch_n(z)|<=C/|z-n|^2 for |z-n|>=1. So |f(z)|<=C/|Im z| for |Im z|>=1. By (T2) f has opposite boundary values on the two sides of the segments. With T for s=1 the function G=fT is entire (at the end points it is bounded), |G(z)|<=C e^{pi|Im z|}/(1+|Im z|), and G is bounded on R. As T(z+1)=+-T(z) with a constant sign and T has constant argument on each side of a segment, h_n(...)=0 says
  int_{-l}^{l} G(n+x)u(x)dx=0 for all n in Z,   u(x)=(sin^2(pi l)-sin^2(pi x))^{-1/2}.
Let A(z)=int_{-l}^{l}G(z+x)u(x)dx. Then A is entire, A(n)=0 for n in Z, and A(z)/sin(pi z) is entire, bounded, and tends to 0 as Im z->infinity. So A=0. The Fourier transform of the bounded function G on R is supported in [-pi,pi], and that of A is its product with u^(xi)=int u(x)cos(x xi)dx, which is positive for |xi|<=pi, because |x xi|<pi/2. So G=0 and f=0. QED

# S3. Many short segments

Fix tau in (0,1/8) and Lambda>=1. Let N>=16 be an integer, kap=N^{-2}, s>0.

**Configurations.** J is a finite set of indices. For k in J there are p_k in C, a unit vector e_k, 0<l_k<=(1-tau)s/2 and m_k in C\{0}; V>=sum|m_k|. Let s_k=[p_k-l_k e_k, p_k+l_k e_k] and N_k={z: dist(z,s_k)<tau l_k/8}. We assume:
(C1) |p_j-p_k|>=s/40 and dist(N_j,s_k)>=c|p_j-p_k| for j not k.
(C2) Every j in J is *small*, that is, l_j<=kap s|m_j|/V, or it is *regular*: there are indices j+n in J for |n|<=N with
  |p_{j+n}-p_j-ns e_j|<=kap s, |e_{j+n}-e_j|<=kap, |m_{j+n}-m_j|<=kap|m_j|, |l_{j+n}-l_j|<=(|n|+1)s/N,
and sum'_k |m_k|s/|p_k-p_j|^2 <= (Lambda/N)|m_j|/s, the sum over all k in J that are not of the form j+n, |n|<=N. ((j+n)+n'=j+(n+n') whenever both sides are defined.)
Small segments have l_j<=kap s. Let w_k be the measure (2.1) with m=m_k, l=l_k, moved to s_k, ext_j=sum_{k not j}Cw_k, let ext_j^0 be the same sum for the lattice of segments with centres p_j+ns e_j, direction e_j, half-length l_j and mass m_j, and r_j=ext_j-ext_j^0, a holomorphic function in N_j. The third assumption is, with a number kap_1,
(C3) l_j sup_{N_j}|r_j| <= kap_1|m_j| for all j.

**One segment.** Let rho_j(z)=((z-p_j)^2-l_j^2e_j^2)^{1/2}, holomorphic off s_j. *Let mu be a measure on s_j with density in L^{5/4} and mass m, let q be holomorphic and bounded in N_j, and C(mu)+q=0 almost everywhere on s_j. Then Q=rho_j(Cmu+q) is holomorphic in N_j, and for z in N_j'={dist(z,s_j)<tau l_j/16}*
  (3.1)  Q(z)=m+(1/2 pi i)oint rho_j(zeta)q(zeta)dzeta/(zeta-z),
*with the integral over {dist(zeta,s_j)=tau l_j/9}. The density of mu at p_j+xe_j with respect to dx is Q/(pi(l_j^2-x^2)^{1/2}).* Indeed, let A be the integral in (3.1) as a function of z inside and outside the contour. A jumps by rho_j q. So f=(m+A)/rho_j outside and f=(m+A)/rho_j-q inside the contour defines a function that is holomorphic off s_j, m/z+O(z^{-2}) at infinity and O(|z-e|^{-1/2}) at the end points, and the mean of its boundary values on s_j is -q. So f=Cmu' with a measure mu' of mass m and C(mu')=-q on s_j. By Lemma 3.2(b) C(mu-mu')=const/rho_j, and the constant is the mass 0. So mu=mu'. The density follows from (T2). In particular
  (3.2)  |Q-m|<=C l_j sup_{N_j}|q| on N_j',   ||mu||<=|m|+C l_j sup_{N_j}|q|.
For a measure h_k on s_k with h_k(s_k)=0, by (C1)
  (3.3)  |Ch_k(z)|<=C||h_k||l_k/|p_j-p_k|^2,  z in N_j, j not k.
Let B_j=sum_{k not j}|m_k|l_k/|p_j-p_k|^2. By (C1), (C2)
  (3.4)  l_jB_j<=C kap|m_j| if j is small,   l_jB_j<=C(l_j/s)|m_j| if j is regular.

**Lemma S2.** There are N_0 and C_2, depending on tau and Lambda, with the following property. Let N>=N_0, let (C1), (C2) hold, let h_k be measures on s_k with densities in L^{5/4} and h_k(s_k)=0, and let C(sum_k h_k)=-r_j almost everywhere on s_j with functions r_j that are holomorphic and bounded in N_j. Then max_j ||h_j||/|m_j| <= C_2 max_j l_j sup_{N_j}|r_j|/|m_j|.
*Proof.* Otherwise there are configurations with N->infinity and such measures with max||h_j||/|m_j|=1 and max l_j sup|r_j|/|m_j|->0. Let the first maximum be attained at j (all objects depend on the configuration). We apply (3.1), (3.2) to h_j with m=0 and q_j=r_j+sum_{k not j}Ch_k. By (3.3)
  1=||h_j||/|m_j|<=C l_j sup|q_j|/|m_j|<=o(1)+C l_jB_j/|m_j|.
By (3.4) j is not small, and l_j/s>=c. Translate, rotate, scale and divide the measures so that p_j=0, e_j=1, s=1, m_j=1. We may assume l_j->l in [c,1/2-tau/2]. Fix n in Z. For large N l_{j+n}>=c/2, so j+n is not small, hence regular, and s_{j+n}->[n-l,n+l], m_{j+n}->1. So by (3.3), (3.4) the functions q_{j+n} are bounded in N_{j+n}, and by (3.1) the functions Q_{j+n} belonging to h_{j+n} are bounded. After passing to a subsequence they converge uniformly on N_{j+n}' (slightly smaller), for every n. So the densities of h_{j+n}, as functions of the position relative to the segment, converge in L^1 to those of measures h_n, which satisfy the assumptions of Lemma S1 on [n-l,n+l] except for the condition on the principal value; ||h_n||<=1 and ||h_0||=1. In q_{j+n} the terms with k not of the form j+n+n', |n'|<=L, contribute at most C/L+C/N by (3.3) and (C2). So q_{j+n}->sum_{n' not n}Ch_{n'} uniformly near [n-l,n+l], and sum_n h_n has the principal value 0 on all segments. By Lemma S1 h_0=0, a contradiction. QED

**Lemma S3.** There are N_0, C_3, depending on tau and Lambda, such that for N>=N_0 and (C1), (C2), (C3) there is exactly one elementary solution mu without atoms that is carried by U s_j and has mu(s_j)=m_j for all j. The functions Q_j=rho_jCmu are holomorphic in N_j', and |Q_j-Q_j^0|<=C_3kap_1|m_j| there, where Q_j^0(p_j+e_jx) is the function Q^0 of S2 with m=m_j, l=l_j.
*Proof.* The functions P/rho with deg P<|J| form a space of dimension |J|. The map to the masses (mu(s_j))_j is injective by Lemma S2 with r=0. So mu exists and is unique. Let h_j=mu|_{s_j}-w_j. As C(w_j)+ext_j^0=0 on s_j by (2.2), C(sum h_k)=-C(sum w_k)=-(C(w_j)+ext_j)=-r_j on s_j. By Lemma S2 and (C3) ||h_j||<=C kap_1|m_j|. Let q_j=ext_j+sum_{k not j}Ch_k. Then C(mu|_{s_j})+q_j=0 on s_j, and by (3.3), (3.4) l_j|q_j-ext_j^0|<=kap_1|m_j|+C kap_1l_jB_j<=C kap_1|m_j| in N_j. We subtract (3.1) for mu|_{s_j}, q_j and for w_j, ext_j^0. QED

# S4. From nu to a configuration

Let nu be a complex solution without atoms. We may assume ||nu||=1. Let 0<eps<1/16. Let del(tau) be the L^1-distance of the density (2.1) for s=m=1, l=(1-2tau)/2 (extended by 0) from 1 on (-1/2,1/2). These densities tend to 1 pointwise and have integral 1, so del(tau)->0 as tau->0. We fix tau with del(tau)<=eps.
*Gamma, K, M.* As in Section 5 of constructor_A.md (Step 1, J=0) there are a finite union Gamma of disjoint C^1 arcs, K in Gamma compact without end points of the arcs, and M>=1 with |nu|(C\K)<eps such that, with nu|_Gamma=g~H^1|_Gamma, for all x in K: 1/M<=|g~(x)|<=M, |nu|(B(x,r))<=Mr for all r>0, C(nu)(x)=0. Let Lambda=C M^2 with an absolute constant C, N>=N_0 (N will be large, depending on eps, tau, M), kap=N^{-2}. Choose R with Gamma in B(0,R/2), |nu|(C\B(0,R))<=eps and |nu|(C\B(0,R))<=R/(16MN), and let nu_R=nu|_{B(0,R)}, V=||nu||=1.
*Cells.* Let s be small. (a) Each arc of Gamma is divided into consecutive subarcs of length s; the last one has a length in [s,2s). (b) The sets (Q n B(0,R))\Gamma for the half-open squares Q of side s of a grid. For a cell I_k let m_k=nu_R(I_k), v_k=|nu_R|(I_k); cells with m_k=0 are dropped. For a cell of type (a) p_k is its midpoint and e_k the unit tangent of Gamma there. For type (b) p_k is a point of Q that has at least the distance s/20 from the boundary of Q and from Gamma, and e_k=1. (For small s the part of Gamma in 2Q is empty or s/100-close to a subset of a line.)
*Good cells.* A cell I_j of type (a) is good if there is x in I_j n K such that
 (G1) the cells j+n, |n|<=2N, of the same arc exist and have length s; |m_{j+n}-m_j|<=kap|m_j|/8, v_{j+n}<=2|m_j|, |m_j|>=s/(2M); in B(x,8Ns) Gamma is one arc whose tangent varies by at most kap/(100N); and |nu_R|(B(x,4Ns)\Gamma)<=kap|m_j|;
 (G2) |C_{Ns}(nu_R)(x)|<=|m_j|/(Ns).
For fixed N and |nu|-almost every x in K the cell that contains x is good for all small s: (G1) holds at Lebesgue points of g~ on Gamma at which |nu| restricted to C\Gamma has density 0; (G2) holds since C_{Ns}(nu)(x)->0 and |m_j|/(Ns)>=1/(2MN), while the part of nu outside B(0,R) contributes at most 1/(8MN).
*Lengths.* For good j let n_j=min(N, smallest |n| for which j+n is not a good cell), so n_j>=1, and let a_j, b_j be the points of I_j whose projections to the tangent line at p_j have the distance (1-2tau)s n_j/(2N) from p_j, on the two sides. s_j=[a_j,b_j]. We change p_j, e_j to the centre and the direction of s_j. By (G1) this changes them by at most kap s/(50N) and kap/(50N). (The factor 1/N is needed in (C2), where the direction is multiplied by ns.) So |p_{j+n}-p_j-ns e_j|<=kap s and |e_{j+n}-e_j|<=kap for |n|<=N. For all other cells l_k=kap s|m_k|/V.
*(C1) and (C2).* If j is good and j+n is good, then |n_{j+n}-n_j|<=|n|; if j+n is not good, then n_j<=|n|. So |l_{j+n}-l_j|<=(|n|+1)s/N. Neighbouring segments on Gamma have a distance at least tau s, since l_j+l_{j+1}<=(1-tau)s, and all other parts of (C1) are clear from the choice of the points p_k. In (C2) the sum over cells of type (b) at a distance less than Ns/2 is at most kap|m_j|s/(s/40)^2; the other cells contribute at most C s int_{|w-x|>Ns/4}d|nu|(w)/|w-x|^2<=C M/N<=(2CM^2/N)|m_j|/s. The same bound holds with v_k in place of |m_k|. So good cells are regular in the sense of (C2), and all other cells are small.
*(C3) with kap_1=C_M/N, where C_M depends on tau and M.* For small k |ext_k|<=C V/s and |ext_k^0|<=C|m_k|/s in N_k, so l_k|r_k|<=C kap|m_k|. Let j be good, z in N_j. Then r_j(z) is the sum of three terms.
 (1) sum_{0<|n|<=N}(Cw_{j+n}-Cw_j^{(n)})(z), where w_j^{(n)} are the measures of the lattice in ext_j^0. By the parametrization in S2 and by symmetry the change of l contributes at most C(|m_j|/s)sum_n (|n|+1)/(N|n|^3); the changes of the mass, the centre and the direction contribute at most C(|m_j|/s)sum_n kap/|n|. Together this is at most C|m_j|/(Ns).
 (2) -sum_{|n|>N}Cw_j^{(n)}(z), which is at most C|m_j|/(Ns).
 (3) sum'_k Cw_k(z). The cells of type (b) at a distance less than Ns from x contribute at most C kap|m_j|/s. For the other cells we replace w_k by nu_R|_{I_k}, which has the same mass; the error is at most C sum' v_k s/|p_k-p_j|^2<=C_M|m_j|/(Ns) (dropped cells are included here). What remains is int dnu_R(w)/(z-w) over a set that differs from {|w-x|>Ns} by a subset of {||w-x|-Ns|<=4s}, where |nu_R| has a mass of at most C|m_j|, so this differs from C_{Ns}(nu_R)(x) by at most C|m_j|/(Ns)+C s int_{|w-x|>Ns/2}d|nu|/|w-x|^2<=C_M|m_j|/(Ns). Finally we use (G2).
So l_j|r_j|<=C_M|m_j|/N. This is (C3).
*Core cells.* Let core be the set of the good cells with n_j=N. For fixed N, |nu|(U_core I_j)>=|nu|(K)-eps>=||nu||-2eps if s is small. Indeed, for almost every x in K the cell of x is good for all s<s_x. The sets K_t={s_x>t} increase to K as t->0. If x is a point of density of K_t (on Gamma), then for small s all cells j+n, |n|<=N, around x contain points of K_t, and so they are good.

# S5. Proof of Theorems 5 and 6

Let mu be the elementary solution of Lemma S3 for this configuration. We take N so large that C_3kap_1 is as small as we like, compared with eps and with the constants c in (2.3).

**Theorem 6.** For good j the subarc G_j of Gamma between a_j and b_j lies in N_j', since the tangent of Gamma varies there by at most kap. Cmu=Q_j/rho_j in N_j' with a holomorphic function Q_j. We replace the cut s_j by G_j: let f=Cmu outside the regions between s_j and G_j, and f=-Cmu inside these regions. Then f is holomorphic off the arcs G_j (j good) and s_k (k small), and by Lemma 3.2(a), f=Cnu' with an elementary solution nu'. The masses are the same, because mu(s_j)=(1/2 pi i)oint Cmu dz around s_j. It is the only elementary solution with these masses on these arcs, since an elementary solution on the new arcs gives one on the old arcs in the same way.
*Total variation.* On s_j the measure mu has the density Q_j/(pi(l_j^2-x^2)^{1/2}) and w_j has the density Q_j^0/(pi(l_j^2-x^2)^{1/2}). So ||mu|_{s_j}-w_j||<=C_3kap_1|m_j|, and ||mu|_{s_j}||<=(1+C_3kap_1)|m_j| for all j in J, as ||w_j||=|m_j|. In passing from s_j to G_j the factor rho_j changes at corresponding points (same projection to the line of s_j) by a factor 1+O(kap) and Q_j by O(kap)|m_j|. For a core cell, by the choice of tau, w_j differs from the measure (m_j/s)dx on the projection of I_j by at most eps|m_j|+C kap|m_j|. Hence for core cells
  ||nu'|_{G_j}-nu|_{I_j}|| <= (eps+C kap_1)|m_j| + int_{I_j}|g~-m_j/s|dH^1.
The sum of the last terms over all cells of type (a) tends to 0 as s->0, since g~ is integrable on Gamma. All cells that are not in the core have together at most |nu|-mass 2eps, and nu' has there a total variation of at most (1+C kap_1)2eps. So ||nu'-nu||<=8eps if N is large and then s is small. This is Theorem 6 with I_j the cells (the cells dropped have together at most the mass 2eps, too). QED

**Theorem 5, "only if".** Let nu be real. Then all m_j are real. In S3 the segments s_j are used. Fix j in J and write z=p_j+l_je_jcos(w), w=t+iy; s_j corresponds to 0<=t<=pi, y=0. As dz/rho_j=+-i dw (one sign in the whole strip |y|<c), Cmu dz=+-i Q_j dw. Let I(w)=m_j^{-1}int_0^w Q_j(p_j+l_je_jcos w')dw'. By Lemma S3 and (2.3) I'=Q_j/m_j satisfies Re I'>=c and |Im I'|<=C(|y|+kap_1) for |y|<c, and I(pi)=pi is real, because the mass of s_j is m_j. So |Im I(t)|<=C kap_1 min(t,pi-t) for 0<=t<=pi, and for every t in [0,pi] there is exactly one y(t) with |y(t)|<c and Im I(t+iy(t))=0. We have |y(t)|<=C kap_1min(t,pi-t) and |y'(t)|<=C kap_1. Let g_j be the arc {p_j+l_je_jcos(t+iy(t))}. It has the end points of s_j, it lies in N_j', and it is the graph of a function over s_j with slope at most C kap_1. It is an analytic arc also at its end points, since I is odd in w (Q_j depends on cos w) and z-(p_j+l_je_j) is an analytic function of I^2 near w=0.
As in the proof of Theorem 6 we replace the cuts s_j by g_j, for all j in J, and get an elementary solution nu' with Cnu'=+-Cmu. On g_j the measure nu' is (1/pi)m_jdI, because +-Cmu dz=+-i m_jdI, and I is real and increasing on g_j. So nu' is real, it has on g_j the sign of m_j and the mass m_j. If nu is positive, then all m_j>0 and nu' is positive.
*The motion.* For core cells let u_j be the difference of the two functions over the line of s_j whose graphs are G_j and g_j. It is Lipschitz with a constant at most C(kap+kap_1), and |u_j|<=C(kap+kap_1)s. We extend it to the whole line by its values 0 at the end points. Let chi_j be a cut-off function that is 1 on N_j' and 0 outside N_j, |grad chi_j|<=C/s. In coordinates (x,y) along s_j let Psi(x,y)=(x,y+chi_j(x,y)u_j(x)) in N_j, for all core cells j, and Psi=id elsewhere. The sets N_j are disjoint. So Psi is a motion of size C(kap+kap_1), and Psi(g_j)=G_j. In the variable t the measures nu'|_{g_j} and w_j are (1/pi)m_jI'(..)(1+iy')dt and (1/pi)Q_j^0(p_j+l_je_jcos t)dt, and the projection of g_j to the line of s_j is l_jcos(t)(1+O(kap_1)), more precisely l_jcos(t~) with t~=t+O(kap_1), dt~/dt=1+O(kap_1). So Psi_*(nu'|_{g_j}) differs from w_j, both projected to the line, by at most C kap_1|m_j|. As in the proof of Theorem 6 we get ||Psi_*nu'-nu||<=8eps. QED

# S6. Consequences

1. *Positive solutions off a line.* The first open item in Section 8 of constructor_A.md is settled: a positive measure without atoms is a solution if and only if it is a limit of positive elementary solutions, where the convergence is convergence in norm after motions that tend to the identity in the Lipschitz sense. So the class of positive solutions is described in the same way as the class of complex solutions.
2. *Conjecture 5.13 of Martinez-Finkelshtein and Rakhmanov* (every positive solution of finite energy is a critical measure) is false, but it is true up to limits of this kind: positive elementary solutions are critical measures with respect to finite sets.
3. *Still open:* which rectifiable sets carry positive solutions. Theorem 5 describes the pairs (set, measure), not the sets alone.

*Numerical test* (code_A/check_lattice.py; not a proof). (1) The formula (2.3) for a long chain. (2) A slowly turning chain of up to 1152 segments with the masses of the arcsine law, a small noise and a strong defect (one mass multiplied by 3, the next one by 1/5), lengths graded as in S4: Re Q_j/m_j stays above 0.36 on all segments (0.49 is the minimum of (2.3) for these lengths), and the argument of Q_j/m_j is at most 0.045, which is the effect of the curvature. (3) Theorem 6 for the complex solution (i/pi)dw/rho_+ on a circular arc of length 2, which carries no positive solution (code_A/check_theorem6.py): the solution nu' is computed from the masses of 40 to 320 cells alone. On the core cells ||nu'-nu|| divided by the mass is 0.2001 (320 cells, 1-2tau=0.9) and 0.0436 (0.98); the limits predicted by S2 are 0.1993 and 0.0397. The mass outside the core decreases like the square root of the mesh size.

# S7. What an auditor should attack

1. Lemma S2: that the limit is a lattice with constant half-length (this uses the grading |l_{j+n}-l_j|<=(|n|+1)s/N), and that the normalization survives in the limit.
2. (C3): term (3), where C(nu)=0 is used, at one point x of the cell; and the role of (G2).
3. The small segments: their length kap s|m_k|/V makes every outer field harmless (V/s times l_k).
4. S5, the arcs g_j: reality of the mass gives Im I(pi)=0. Without this the trajectory from a_j would miss b_j.
5. S1: the kernels D_n for general measures, and the change of the truncation.

# S8. Proposed text for the sheet (LaTeX), in addition to Section 11 of constructor_A.md

```latex
\item[(9)] \emph{Positive solutions in the plane.} Let $\nu\ge0$ be a finite measure without atoms. Then $\nu$ is a solution if and only if it is a limit of positive measures $\nu_n$, each carried by finitely many disjoint analytic arcs, with $C(\nu_n)=0$ $\nu_n$-a.e.\ and $(\mathcal C\nu_n)^2$ rational with simple poles, in the following sense: there are homeomorphisms $\Psi_n$ of $\C$ such that $\Psi_n-\mathrm{id}$ and its Lipschitz constant tend to $0$ uniformly and $\|(\Psi_n)_*\nu_n-\nu\|\to0$. The measures $\nu_n$ are critical measures with respect to finite sets. So the conjecture of \cite[Conjecture~5.13]{MFR11}, which is false, is true up to such limits. For complex solutions no motion is needed, and the approximations in (6) can be found explicitly: divide the arcs that carry most of $\nu$ into short cells $I_j$; the solution on slightly shorter arcs $s_j$ with $\nu'(s_j)=\nu(I_j)$ for all $j$ is unique, it is given by a linear system, and it tends to $\nu$.
```

*What remains (sheet), new version:* which rectifiable sets carry positive solutions; whether the motions in (9) can be avoided.

---

# Errata after the audit (added by the recorder, 09:15 PT, 22 December 2026)

The text above is the audited version (md5 0289f7f866f57a5403bc4d1391465b81). Theorems 5 and 6 passed the hostile audit (`audit_hostile_A.md`, Section 5) and the blind reconstruction (`blind_reconstruction_supplement_A.md`, level 1). No proof was changed.

- W2 (Theorem 6, wording; asked for by the blind reconstruction). "Carried by the arcs s_j" means that the s_j are the arcs that *define* nu', that is Cnu' = P/rho with the function rho of the arcs s_j. If it only means |nu'|(C\U s_j)=0, uniqueness is false: on shorter arcs inside the s_j there is another elementary solution with the same masses. In the first meaning existence and uniqueness hold for all finite families of disjoint C^1 arcs and all complex masses (`blind_reconstruction_supplement_A.md`, Lemma 1; proof checked by the recorder).
- W3 (Theorem 5, wording). Motions are defined for 0<d<1/4. So "for every d>0" means "for every d in (0,1/4)".
- F6 (S5, proof of Theorem 5). "dz/rho_j=+-i dw (one sign in the whole strip)" is not correct as it stands: the sign is opposite for y>0 and y<0, the two sides of s_j. What the proof uses is correct: the analytic continuation of Cmu dz across s_j is, up to one constant sign, i Q_j dw in the whole strip.
- F7 (S1, tools). For the kernels D_n see also R. R. Coifman, G. David, Y. Meyer, Adv. Math. 48 (1983), 144–148, where the function F depends on several variables.
- F8 (S0, "Why a motion"). The hostile audit contains a construction of a positive solution without atoms that gives measure 0 to every C^2 arc (Proposition M, Section 5.3). If it is correct, the motion in Theorem 5 cannot be avoided. It has been checked by nobody else and is not part of the record.
- R1 (S6, item 2, and S8, exact statement; found by the recorder). "The conjecture is false" must be read as in erratum R1 of `constructor_A.md`: the negative answer was verified for compact polar sets.
