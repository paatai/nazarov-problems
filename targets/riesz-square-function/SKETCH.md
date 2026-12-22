Curated by Paata Ivanisvili

# An exact square-function identity for the s-Riesz transform, 1 < s < d (sketch, 21 December 2026, 20:35 PT)

Problems concerned: N041, N045 (Mateu–Prat–Verdera), N052, N051 (reflectionless measures), N046, N050, N037 (integer s), N055, N056.

## 0. Notation

K(u)=u|u|^{-s-1}, R^s mu(x)=int K(x-y)dmu(y), U(x)=int |x-y|^{1-s}dmu(y), so grad U = -(s-1)R^s mu. For three points x,y,z: p=|x-y|, q=|x-z|, r=|y-z|.
P_x=K(x-y).K(x-z)=(p^2+q^2-r^2)/(2p^{s+1}q^{s+1}), similarly P_y, P_z, and p_s(x,y,z)=P_x+P_y+P_z. For a smooth compactly supported density mu:
int |R^s mu|^2 dmu = (1/3) iiint p_s dmu^3 (absolutely convergent since s<d).

## 1. The identity (pure algebra)

B_x(y,z) := p^{-s-1}(r^{1-s}-q^{1-s}) + q^{-s-1}(r^{1-s}-p^{1-s}) + (s-1)(P_y+P_z).

The first two terms, summed over the three vertices, cancel edge by edge. Hence B_x+B_y+B_z = 2(s-1) p_s and

    int |R^s mu|^2 dmu = (1/(2(s-1))) int dmu(x) [ iint B_x(y,z) dmu(y)dmu(z) ].      (I)

Equivalently (y.grad_y with origin x): B_x(y,z) = p^{-s-1}[(1-y.grad_y) r^{1-s} - q^{1-s}] + q^{-s-1}[(1-z.grad_z) r^{1-s} - p^{1-s}], i.e.
iint B_x dmu dmu = 2 int |X-x|^{-s-1} [U(X)-U(x)-(X-x).grad U(X)] dmu(X).

For s=d-1 this is the integrated Weiss monotonicity formula: int|R mu|^2 dmu = d/((d-2)^2|S^{d-1}|) int dmu(x) int_{R^d} [(X-x).grad U-U+U(x)]^2|X-x|^{-d-2}dX
(checked numerically, d=3, unit ball: 44.09782 on both sides).

## 2. Positivity: the multiplier

B_x is homogeneous of degree -2s and invariant under rotations about x. With t=log(p/q), c=cos(angle at x):
B_x=(pq)^{-s} beta(t,c),  beta(t,c)=2 d/dt[ sinh((s+1)t/2)(2cosh t-2c)^{(1-s)/2} ] - 2cosh t = O(e^{-|t|}).
So iint B_x g g = (1/2pi) sum_{l,m} int beta_l(tau) |int g(x+u)|u|^{-s-i tau}Y_{lm}(u/|u|)du|^2 dtau with (classical formula for int |y-z|^{-a}|y|^{-b}Y_l dy)

    beta_l(tau) = 2 pi^{d/2} Gamma((d-s+1)/2)/Gamma((s-1)/2) * tau * Im k_l(tau),
    k_l(tau) = Gamma((l+s+i tau)/2) Gamma((l-1-i tau)/2) / [ Gamma((l+d-s-i tau)/2) Gamma((l+d+1+i tau)/2) ].

(Checked numerically by direct integration for (d,s)=(3,1.5),(4,2),(4,2.5),(5,1.7), l=0..3, tau=0.5, 2: agreement to 1e-5.)
For s=d-1: beta_l = C tau^2/[((l-1)^2+tau^2)((l+s)^2+tau^2)] > 0.

Sign. Let A(a)=arg Gamma(a+i tau/2) (continuous in a, tau>0), dA/da = Im psi(a+i tau/2) = sum_n (tau/2)/((a+n)^2+tau^2/4) > 0, decreasing in a>0. The phase of k_l is
theta_l = [A((l+s)/2)-A((l-1)/2)] - [A((l+d+1)/2)-A((l+d-s)/2)],
two increments over intervals of the same length (s+1)/2, the second one shifted to the right by (d-s+1)/2 > 0. Hence theta_l>0 (for l=0 use |a|<=|a+shift|).
So beta_l(tau)>0 iff theta_l(tau)<pi.

* 1<s<=3, every d: theta_l(tau) < A((l+s)/2)-A((l-1)/2) <= A((l+3)/2)-A((l-1)/2) = arg[((l+1)/2+i tau/2)((l-1)/2+i tau/2)] <= pi (equal to pi only for l=0). So beta_l>0 for all l and tau != 0.
* theta_l is symmetric under s <-> d-s. So d-3<=s<d is also fine (check the formal use of the symmetry for d-s<1).
* d<=11: numerically theta_l<pi for all l, tau and all s in (1,d). The critical case is l=0, tau->0:
  psi(s/2)+psi((d-s)/2) < psi(-1/2)+psi((d+1)/2). It fails first for d=12, s in about (5.5,6.6). A rigorous proof for d<=11 is needed (finite computation with interval arithmetic plus asymptotics, or a slicker inequality).
* The set of good pairs is called P below. For s=d/2 and d large positivity of this particular B fails; then B must be changed by other zero-sum terms (separate task).

Also beta_l(0)=0 for l != 1 and beta_1(0)>0: the form Q_x(mu)=iint B_x dmu dmu vanishes iff mu is s-conical about x (mu(x+rA)=r^s mu(x+A)) with zero first moment on spheres.

## 3. Square functions

For (s,d) in P, mu finite with mu(B(x,r))<=r^s, and psi(u)=phi(|u|)Y_l(u/|u|), phi in C_c^infty(0,infty), int phi(t)t^s dt/t=0 if l != 1:

    int int_0^infty | r^{-s} int psi((y-x)/r) dmu(y) |^2 (dr/r) dmu(x) <= C(psi) ( liminf_{eps->0} int |R^s_eps mu|^2 dmu + mu(R^d) ).    (S)

Proof: apply (I) to mu_eps=mu*phi_eps; |R^s mu_eps - R^s_eps mu|<=C everywhere by growth; |hat phi|^2<=C beta_l because beta_l decays only polynomially; let eps->0 (Fatou).

## 4. Consequences

(a) Non-integer s (N041, N045). A measure nu whose square functions (S) vanish at all scales for nu-a.e. x in a ball is s-conical about every point of its support in the ball. Dilation about x by r followed by dilation about x' by 1/r is the translation by (r-1)(x'-x),
and it preserves nu; so nu = c H^k on a k-plane with k=s, impossible. Compactness plus the usual choice of balls with almost maximal density (Jaye–Nazarov 2019, Jaye–Nazarov–Tolsa 2018) gives the Wolff energy bound: int W^mu dmu <= C( int|R mu|^2 dmu + mu(R^d) ).
This is the Mateu–Prat–Verdera conjecture for (s,d) in P: all non-integer s in (1,3] and [d-3,d), and all non-integer s in (1,d) for d<=11. In particular the first open case d=3, 1<s<2.

(b) Integer s=n, AD-regular mu (N046, independent of the unrefereed claim recorded there). The same compactness: if the bilateral beta number of B(x,r) is >eps, then the local square functions on B(x,r)x(r/N,Nr) are >= eta r^n. So bounded R^n gives a Carleson packing condition for the non-flat balls,
i.e. the bilateral weak geometric lemma, hence uniform rectifiability (David–Semmes 1993, Theorem I.2.4). New short proof also for n=d-1 (Nazarov–Tolsa–Volberg).

(c) General measures, integer s (N037, N050): Jaye–Nazarov–Tolsa (Adv. Math. 2018) characterize by beta numbers the measures for which all smooth odd square functions are bounded; their argument should run with the class of psi in (S).

(d) The identity (I) is an equality. So for (s,d) in P the operator R^s_mu is bounded on L^2(mu) iff mu has growth and int_Q Q_x(mu|_Q)dmu(x)<=C mu(Q) for all cubes: a complete analogue of the Menger curvature criterion (c^2(mu|Q)<=C mu(Q)), as asked in the source of N037.

(e) Reflectionless measures (N051, N052): there grad U=0 on supp mu weakly, so Q_x(mu)=2 int|X-x|^{-s-1}[U(X)-U(x)]dmu(X). If U is constant on supp mu, then Q_x=0 for all x and mu is flat. With weights Phi(U(x)), Phi increasing, the antisymmetric term has the good sign. Missing: control at infinity / constancy of U.
