Curated by Paata Ivanisvili

# Draft, part 1: unconditional tools (all 2 <= n <= d-1). Working file, to be merged into constructor_A.md

## 1. Potential, compactness, epsilon-regularity

Notation of `constant-potential-flat/blind_reconstruction_A.md` ([BR]) with K(x)=x|x|^{-n-1}, Phi(x)=-|x|^{1-n}/(n-1), grad Phi=K. m=d-n. 𝓡=𝓡(d,n,c_0,C_0).

**1.1 The potential.** Let zeta in C_c^infty([0,2)), zeta=1 on [0,1], c(y)=(1-zeta(|y|))K(-y), mu in 𝓡. Put
U_0(x)=int [Phi(x-y)-(1-zeta(|y|))(Phi(-y)+x.K(-y))]dmu(y), V(x)=int [K(x-y)-c(y)]dmu(y).
As in [BR, 3.1-3.3] (the proofs use only |K(x)|<=|x|^{-n}, |DK|<=C|x|^{-n-1} and AD-regularity): there is A in R^d with
(1.1) Lambda(phi)=A int phi dmu for all compactly supported Lipschitz phi, where, for bounded Borel E containing a neighbourhood of supp phi,
Lambda(phi)=(1/2)∬_{ExE}K(x-y)(phi(x)-phi(y))dmu dmu+int phi(x) int_{E^c}[K(x-y)-c(y)]dmu(y)dmu(x)-int phi dmu int_E c dmu;
u(x)=U_0(x)-A.x is Lipschitz on R^d with a constant L=L(d,n,c_0,C_0), grad u=V-A off Sigma. We call u + const the potential of mu.

**1.2 Compactness.** mu_j -> mu in 𝓡, 0 in Sigma_j, u_j(0)=0 ==> u_j -> u locally uniformly, D^k u_j -> D^k u locally uniformly off Sigma (k>=1), u the potential of mu with u(0)=0.
Proof. Lambda_j(phi) -> Lambda(phi) for fixed phi, as in [BR, Lemma 1.1]; so A_j -> A. V_j -> V locally uniformly off Sigma, and the same for derivatives. The u_j are equi-Lipschitz. |Sigma|=0.

**1.3 Scaling.** The potential of mu_{x,r} is z -> (u(x+rz)-u(x))/r. The potential of kappa H^n on an n-plane P is b kappa dist(.,P)+const, b=int_{R^n}(1+|y|^2)^{-(n+1)/2}dy.

**1.4 Epsilon-regularity.** There are eps_2, delta_0, m_1>0 and L_1, depending on d,n,c_0,C_0 only, such that for mu in 𝓡, x in Sigma, r>0 with E(x,r)<=eps_2:
(i) Sigma∩B(x,delta_0 r) is a C^{1,1/2} graph {p+g(p)} over a relatively open piece of an n-plane P (g with values in P^perp, |Dg|<=1/9), relatively closed in B(x,delta_0r) without boundary there;
(ii) u=u(x) on Sigma∩B(x,delta_0 r);
(iii) m_1 dist(X,Sigma)<=u(X)-u(x)<=L dist(X,Sigma) for X in B(x,delta_0 r).
Proof: [BR, Lemma 4.1(a)-(f)], word for word, with e^perp replaced by an n-plane and |z.e| by the distance to it (b kappa takes values in a compact subinterval of (0,infty)).
Reg = set of x in Sigma with E(x,r)<=eps_2 for some r>0; S=Sigma\Reg; S is closed; u is locally constant on Reg.
[S is the set of points at which mu is non-flat at every scale: E(x,r)>eps_2 for all r>0.]

## 2. T1: u is (n+1)-plurisubharmonic

DK(w)=|w|^{-n-1}(I-(n+1)w⊗w/|w|^2). For an (n+1)-dimensional subspace E: tr_E DK(w)=(n+1)|w_{E^perp}|^2|w|^{-n-3}>=0.
**Lemma 2.1.** For X not in Sigma: tr_E D^2u(X)=(n+1) int |(X-y)_{E^perp}|^2|X-y|^{-n-3}dmu(y)>=0, and =0 only if Sigma ⊂ X+E.
On X_0+E, as a distribution, Delta_E u = w_{n+1} mu|_{X_0+E} + (n+1) (int_{y not in X_0+E} |(X-y)_{E^perp}|^2|X-y|^{-n-3}dmu(y)) dX >=0 [w_{n+1}=|S^n|]. So u is subharmonic on every (n+1)-plane.
Proof of the second formula: Phi(.-y) restricted to X_0+E is smooth for y outside, and is the fundamental solution of the Laplacian of R^{n+1} for y inside. Fubini, and local uniform convergence of the truncated potentials.

**Lemma 2.2 (minimal surfaces).** Let V be a stationary (n+1)-varifold in an open set G, with weight ||V||, let s<sup_{spt||V||} u and suppose that spt||V||∩{u>=s} is compact. Then spt ||V|| ∩{u>s} is empty: contradiction. (No local maximum above the boundary values.)
Proof. u_e=u*phi_e is smooth, Lipschitz, (n+1)-psh, u_e -> u uniformly. g=u_e+e'|X|^2. For s<t: f=(g-t)^+ restricted to spt||V|| has compact support in G (e,e' small). Stationarity with the field f grad g: 0=int (|grad^T f|^2+f tr_T D^2 g)d||V|| >= 2e'(n+1) int f d||V||. So f=0 on spt ||V||. Let e,e'->0.

## 3. T2: no compact regular part

**Theorem 3.1.** mu in 𝓡. Sigma has no non-empty compact relatively open subset A with A ⊂ Reg.
Proof. A is a compact C^1 n-manifold without boundary, u is locally constant on A, max_A u=:u_*. Let M be an (n+1)-dimensional mass-minimizing flat chain mod 2 with boundary [A] (exists, compact support in the convex hull). It is stationary off A. A ⊂ spt M; the points of the component(s) P of A with u=u_* are limits of points X of spt M\A [H^{n+1}(A)=0 and M has no isolated lower-dimensional pieces, by the density lower bound at points of spt M\A; and P ⊂ spt ∂M]. By 1.4(iii), u(X)>u_* there. So s:=sup_{spt M}u>u_*. Take u_*<t<s; the set spt M∩{u>=t} is compact and does not meet A. Lemma 2.2 gives a contradiction.

## 4. T3: the criterion of Alt-Caffarelli-Friedman type

**Theorem 4.1.** mu in 𝓡. Suppose that for some (n+1)-plane E and some c the open set {X in E: u(X)>c} is not connected. Then mu is flat.
Proof. O_1 a component, O_2 the union of the other ones; u_i=(u-c)1_{O_i}: continuous, >=0, Lipschitz (constant L), subharmonic on E, u_1u_2=0. E is connected, so there is x_0 in E\(O_1∪O_2), u_i(x_0)=0. ACF: J(r)=r^{-4} prod_i int_{B(x_0,r)∩E}|grad u_i|^2|y-x_0|^{1-n}dy is non-decreasing, bounded by C L^4, and positive for large r. So J(r) -> J_infty in (0,infty).
z in Sigma, R_j -> infty; mu_j=mu_{z,R_j} -> mu_infty; potentials v_j(X)=(u(z+R_jX)-c)/R_j -> u_infty (v_j(0)->0). E_j=(E-z)/R_j=e_j+E_0, e_j->0. The rescaled u_i: w_{i,j}(Y)=u_i(z+R_j(e_j+Y))/R_j, Y in E_0, converge locally uniformly (subsequence) to w_i>=0, Lipschitz, subharmonic, w_1w_2=0, w_1+w_2=(u_infty)^+ on E_0.
Strong convergence of gradients in L^2_loc: int eta|grad w|^2=int eta(Delta(w^2)/2-wDelta w), Delta w_{i,j} converge weakly as measures and w_{i,j} uniformly. The weight |Y-x_j|^{1-n} is harmless since the gradients are bounded by L. So the ACF functional of (w_1,w_2) at 0 equals J_infty for all r>0.
Equality case of ACF: w_1=a_1(Y.e)^+, w_2=a_2(Y.e)^-, a_i>0, e a unit vector of E_0. So u_infty=(u_infty)^+>0 on E_0 off the n-plane N={Y in E_0: Y.e=0}, and u_infty|E_0 is harmonic on E_0\N. Take X in E_0\(N∪Sigma_infty) (Sigma_infty∩E_0 has measure zero in E_0). Lemma 2.1: tr_{E_0}D^2u_infty(X)=0 ==> Sigma_infty ⊂ E_0. Then Delta_{E_0}u_infty=w_{n+1}mu_infty vanishes off N ==> Sigma_infty ⊂ N. [BR, Lemma 1.6]: mu_infty is flat. So E_mu(z,R_j) -> 0, and mu is flat by [BR, Theorem 2]. QED
