Curated by Paata Ivanisvili

# Blind reconstruction of the statements n045_EZ (Theorem Z1, Corollary Z2) and n045_D7 (Theorem N, Lemma P)

Input read: EX/blind_inputs/n045_EZ_blind_statements.md (md5 bd0f1d5db8dcfaa99b342bed4534a419), EX/blind_inputs/n045_D7_blind_statements.md (md5 70e4d53ca7dc56c1501b17844e3b420f), and my own two earlier reports (n045_D6_blind_reconstruction.md, n045_EK_blind_reconstruction.md). Nothing else on this subject.
Started: Wed Dec 30 11:42:48 AM PST 2026 (Pacific time). Level: 1 (no level 2 information was requested or used).

## Verdict table

| statement | verdict | level | where |
|---|---|---|---|
| Theorem Z1 | PROVED | 1 | Section 2 |
| Corollary Z2 | PROVED | 1 | Section 3 |
| Theorem N | PROVED | 1 | Section 4 |
| Lemma P | PROVED | 1 | Section 5 |

## 1. Conventions

G(x)=e^{-|x|^2/2}. "D6" is my report n045_D6_blind_reconstruction.md; I use its Section 0 (the form J_nu, admissible truncations, test fields of the class F, weak limits, scaling); all constants there are uniform for s in compact subsets of (0,d). A zero field nu has J_nu(X)=0 for all X in F with int X dnu=0. If Theta(z,t)<=Theta_0, then nu(B(x,r))<=e^{1/2}Theta_0r^s. With the heat truncations (0.3) of D6 and int(x-y)e^{-|x-y|^2/2tau}dnu(y)=-tau^{s/2+1}grad Theta(x,tau):

    int_0^oo tau^{-1/2}[int X(x).grad Theta(x,tau)dnu(x)]dtau=0   if X in F, int X dnu=0, |X|<=A(1+|x|)^{-s-2}.        (1.1)

(The integral converges absolutely: for tau<=1 the bracket is bounded, by symmetrization, for tau>=1 it is O(1/tau) because int X dnu=0 and grad Theta(x,tau)-grad Theta(0,tau)=O(|x|/tau).)
Heat equation: the function t^{-d/2}int e^{-|x-z|^2/2t}dnu is caloric, so

    d_t Theta=((d-s)/2t)Theta+(1/2)Lap Theta.                                                                          (1.2)

## 2. Theorem Z1

**Idea.** Contradiction and compactness, with a *defect* that contains the density deficit and the heights at all scales >=1. The normal part of the zero field equation forces the heights to be small compared with the defect (Liouville theorem for (-Lap)^{1/2}); the tangential part, tested with x'e^{-|x'|^2/2}, is then a sum of non-negative terms: the maximum of Theta at (0,1) gives the sign.

### 2.1 Set-up and the defect

Suppose the theorem is false for (k,d). Then there are s_j->k and zero fields nu_j of exponent s_j with a density maximum at (0,1), kappa_k(nu_j)->0, for which "s_j=k and nu_j=cH^k on a linear k-space" fails. Normalize Theta_j(0,1)=1; so nu_j(B(x,r))<=e^{1/2}r^{s_j}. Rotate so that V=R^k x {0} is spanned by eigenvectors for the k largest eigenvalues of C_j. Write n=d-k, x=(x',x_n) with x' in R^k and the *height* x_n in R^n (the index n means "normal"; it is a vector, not a coordinate). Then C_j is block diagonal, C_j=diag(C'_j,C''_j), kappa_j:=kappa_k(nu_j)=tr C''_j=int|x_n|^2G dnu_j->0, 0<=C'_j<=1, and

    eta_j:=tr(1-C'_j)=k-s_j+kappa_j>=0.                                                                    (2.1)

*Limit.* nu_j->g_0:=(2pi)^{-k/2}H^k|_V weakly. Indeed a limit nu has exponent k, a density maximum at (0,1) with value 1, and int|x_n|^2G dnu=0, so supp nu is in V. On V x (0,oo) Theta_nu(z',t)=t^{-k/2}int e^{-|x'-z'|^2/2t}dnu is caloric, <=1, and =1 at (0,1); by the strong maximum principle it is 1 for 0<t<=1, so nu=(2pi)^{-k/2}H^k|_V. Hence Theta_j(z,t)->e^{-|z_n|^2/2t} locally uniformly on R^d x (0,oo) with all derivatives.

I drop the index j. o(.), O(.) refer to j->oo; C denotes constants depending on k, d (and on what is indicated). Put, for z' in V, t>0,

    u(z',t)=1-Theta((z',0),t)>=0,   Q(z',t)=t^{-s/2}int|x_n|^2e^{-|x-(z',0)|^2/2t}dnu(x),   Q(t)=Q(0,t),
    U=int_0^oo tau^{-3/2}u(0,1+tau)dtau,   q=int_1^oo t^{-5/2}Q(t)dt,   **defect** D=kappa+eta+U+q.

D->0: u(0,1)=d_tu(0,1)=0 with bounded second derivatives, so tau^{-3/2}u(0,1+tau) is dominated by C min(tau^{1/2},tau^{-3/2}), and Q(t)<=Ct; both integrands tend to 0 pointwise. D>0: if D=0, then kappa=eta=0, so s=k and supp nu is in V, and as above nu=(2pi)^{-k/2}H^k|_V, which was excluded.
 Simple bounds: for t<=T

    Q(t)<=(T/t)^{s/2}Q(T),   Q(t)<=C t^{3/2}D for t>=1,   int_{|x|<=T}|x_n|^2dnu<=C T^{s+3}D for T>=1.          (2.2)

### 2.2 Everything at scales >=1 is controlled by D

By (1.2) and Lap_n Theta((z',0),t)=Q(z',t)/t^2-(n/t)Theta, with Lap' the Laplacian in V,

    (d_t-Lap'/2)u=-S,   S(z',t)=(1/2t)[(k-s)Theta((z',0),t)+Q(z',t)/t].                                     (2.3)

**Lemma 2.1.** For 0<2t<=T, z' in V: u(z',t)<=C(T/t)^C e^{C|z'|^2/T}[u(0,T)+|k-s|+Q(T)], and Q(z',t)<=C(T/t)^Ce^{C|z'|^2/T}Q(T).
*Proof.* The second bound: |x-(z',0)|^2/t>=|x|^2/T-C|z'|^2/T for T>=2t. Let P_r=e^{r Lap'/2} (heat semigroup on V, kernel g_r). Duhamel from t/2 to t and S>=-|k-s|/(2 sigma) give u(z',t)<=P_{t/2}u(.,t/2)(z')+C|k-s|. As g_{t/2}(z'-w)<=C(T/t)^{k/2}e^{C|z'|^2/T}g_{T-t/2}(w), the first term is at most C(T/t)^{k/2}e^{C|z'|^2/T} times
   P_{T-t/2}u(.,t/2)(0)=u(0,T)+int_{t/2}^T P_{T-r}S(.,r)(0)dr.
 Finally P_{T-r}Q(.,r)(0)=r^{-s/2}(r/T)^{k/2}int|x_n|^2e^{-|x'|^2/2T-|x_n|^2/2r}dnu<=(T/r)^{(s-k)/2}Q(T), so the integral is <=C(T/t)^C(|k-s|+Q(T)). QED

**Corollary 2.2.** For t>=t_0>0 all derivatives of u (of any fixed order, in z' and t) satisfy |d^a u(z',t)|<=C(t_0,a)(1+|z'|^2+t)^C D; the derivatives of Q(z',t) are <=C(t_0,a)(T/t)^Ce^{C|z'|^2/T}Q(T) for T>=4t.
*Proof.* Let T_1=4(1+|z'|^2+t). Since int_{T_1}^{2T_1}tau^{-3/2}u(0,tau)dtau<=U there is T in [T_1,2T_1] with u(0,T)<=C T_1^{1/2}D; also |k-s|<=kappa+eta<=D and Q(T)<=C T^{3/2}D. Use Lemma 2.1, then interior estimates for (2.3). The bound for Q(z',t) is obtained by differentiating the Gaussian. QED

### 2.3 The heights are o(D) at finite scales

Test fields X with values in V^perp=R^n: K(x-y).X=|x-y|^{-s-1}(x_n-y_n).X. Let k(x,y)=|x-y|^{-s-1}. For X Lipschitz with compact support in B_{R/2} (any mean) let

    J_R(X)=(1/2)∬_{B_R^2}k(x,y)(x_n-y_n).(X(x)-X(y))dnu dnu+int X(x).int_{|y|>R}(K(x-y)-K(-y))dnu(y)dnu(x).

nu is a zero field, so J_R(X)=b.int X dnu with a vector b=b_j in R^n (R fixed). For the limit g_0 the vector is 0 (heights 0), so b_j->0 for fixed R (weak limits, D6 Lemma 3).

**Lemma 2.3 (stray mass).** Let 0<c_1<1, w(x)=(|x_n|-c_1)_+x_n/|x_n|. Then int e^{-|x|}|w|dnu=o(D); hence int_{|x|<=R,|x_n|>=2c_1}|x_n|^2dnu=o(D) for every R.
*Proof.* Since |w|<=|x_n|^2/(4c_1), (2.2) gives A:=int e^{-|x|}|w|dnu<=C D and int_{|x|>=R_1}(1+|x|)e^{-|x|}|w|dnu<=e'(R_1)D, e'(R_1)->0 for R_1->oo (C, e' depend on c_1). Fix R_1, R=4R_1, phi=(e^{-|x|}-e^{-2R_1})_+, X=phi w.
 (1) Pairs with w(y)=0 (|y_n|<=c_1): (x_n-y_n).X(x)>=phi(x)|w(x)|(|x_n|-|y_n|)>=0. If |x|<=R_1, w(x)≠0, |y_n|<=c_1/2, it is >=phi|w||x_n|/2; and nu{y: |y_n|<=c_1/2, |y-x|<=2|x_n|}>=c|x_n|^k for these x if j is large (convergence to g_0). So these pairs contribute at least c_3int_{|x|<=R_1}phi|w|dnu, c_3>0 independent of R_1.
 (2) Pairs with w(x)≠0≠w(y). w is the gradient of a convex function of x_n, so with X(x)-X(y)=(1/2)(phi(x)+phi(y))(w(x)-w(y))+(1/2)(phi(x)-phi(y))(w(x)+w(y)) the first part contributes >=0. If |x-y|<=1, |phi(x)-phi(y)|<=C|x-y|e^{-|x|}, so the second part contributes at least -C int e^{-|x|}|w(x)|[int_{|x-y|<=1,w(y)≠0}|x-y|^{1-s}dnu(y)]dnu(x), and the inner integral over |x|<=R is o(1) (it is <=C r+r^{1-s}nu(B_{R+1}∩{|y_n|>c_1}) for every r>0). For |x-y|>=1 use |(x_n-y_n).(X(x)-X(y))|<=|x-y|(phi|w|(x)+phi|w|(y)): contribution >=-C A nu(B_R∩{|y_n|>c_1})=o(1)D.
 (3) The far term is <=C int phi|w||x|dnu/R<=(C/R_1)D, since |K(x-y)-K(-y)|<=C|x||y|^{-s-1}; and |b.int X dnu|<=o(1)A.
 Together c_3int_{|x|<=R_1}phi|w|dnu<=(C/R_1)D+o(D). As phi>=e^{-|x|}/2 on |x|<=R_1 (R_1>=1), limsup A/D<=C/R_1+e'(R_1); let R_1->oo. The last claim: |x_n|^2<=2R|w| there. QED

**Lemma 2.4 (heights).** For every R: int_{|x|<=R}|x_n|^2dnu=o(D) and ∬_{|x|<=R,|x-y|<=1}k(x,y)|x_n-y_n|^2dnu dnu=o(D). Consequently kappa=o(D), Q(t)=o(D) for every fixed t, and k-s=eta-kappa>=eta-o(D).
*Proof. Step 1 (Caccioppoli).* Let phi be Lipschitz, phi=1 on B_R, phi=0 off B_{2R}, l=int phi^2x_n dnu/int phi^2dnu, f=x_n-l, X=phi^2f; int X dnu=0, so J_{4R}(X)=0. With (a-b).(p^2a-r^2b)=|pa-rb|^2-(p-r)^2a.b and the symmetry of k,
   (1/2)∬_{B_{4R}^2}k|phi f(x)-phi f(y)|^2<=(1/2)∬_{B_{4R}^2}k(phi(x)-phi(y))^2|f(x)|^2+|far term|.
 The first integral on the right is <=C_R int_{B_{4R}}|f|^2dnu. For |y|>4R>=2|x|: |(K(x-y)-K(-y))_n|<=C|x_n||y|^{-s-1}+C|x||y_n||y|^{-s-2}, and by Cauchy-Schwarz on dyadic shells and (2.2)
   int_{|y|>4R}|y_n||y|^{-s-2}dnu<=C sum_{T=2^iR}T^{-2}Q(T^2)^{1/2}<=C(sum T^{-3}Q(T^2))^{1/2}(sum T^{-1})^{1/2}<=C D^{1/2}.
 With m(R)=int_{B_R}|x_n|^2dnu (note |l|^2<=C m(2R)) this gives
    ∬_{B_{4R}^2}k|phi f(x)-phi f(y)|^2dnu dnu<=C_R[m(4R)+D^{1/2}m(4R)^{1/2}],                                    (2.4)
 where C_R grows at most polynomially in R. By (2.2) the right side is <=C_RD.

 *Step 2 (weak limit).* The R^n-valued measures D^{-1/2}x_n nu have bounded mass on bounded sets (Cauchy-Schwarz, (2.2)). Along a subsequence they converge weakly to h g_0 with h in L^2_loc(V;R^n) (for psi in C_c: |int psi.x_n dnu|<=(int|psi|^2dnu)^{1/2}(int_{supp psi}|x_n|^2dnu)^{1/2}), and by (2.2) and Fatou, with T dyadic,
    sum_{T>=1}T^{-3-k}int_{|x'|<=T}|h|^2dx'<=C sum_T T^{-3}Q(T^2)/D<=C.                                         (2.5)
 *Equation:* int_V h.(-Lap')^{1/2}psi dx'=0 for all psi in C_c^oo(V;R^n) with int psi dx'=0. Let X(x)=(psi(x')-a psi_0(x'))chi(|x_n|), chi a smooth cut-off (1 on [0,1], 0 on [2,oo)), psi_0 in C_c^oo(V), int psi_0=1, a=a_j in R^n such that int X dnu=0; so a_j->0. Split k=k^e+(k-k^e), k^e(x,y)=k(x,y)zeta(|x-y|/e), zeta=0 on [0,1], =1 on [2,oo), smooth. In 0=J(X) the part with k-k^e is, by Cauchy-Schwarz and (2.4) (it only involves |x-y|<=2e), at most C D^{1/2}(∬_{|x-y|<=2e}k|X(x)-X(y)|^2)^{1/2}<=C(D e)^{1/2}. The part with k^e is int x_n.L^eX dnu, L^eX(x)=int k^e(x,y)(X(x)-X(y))dnu(y) (int X dnu=0 makes everything absolutely convergent: |L^eX(x)|<=C_e(1+|x|)^{-s-2}). L^eX converges, uniformly with this decay, to the corresponding function for g_0 and psi, and int_{|x|>T}|x|^{-s-2}|x_n|dnu<=C T^{-1/2}D^{1/2}. So |int h.L_0^e psi dg_0|<=C e^{1/2}, where L_0^e psi -> c(-Lap')^{1/2}psi for e->0. This proves the equation.
 *Liouville:* by (2.5) |h|(1+|x'|)^{-k-2} is integrable, and |(-Lap')^{1/2}psi|<=C(1+|x'|)^{-k-2} for Schwartz psi with int psi=0; so the equation extends to these psi. Given a Schwartz function f with Fourier transform in C_c^oo(R^k\{0}), psi=(-Lap')^{-1/2}f is of this kind, so int h f=0: the Fourier transform of h is supported in {0}, h is a polynomial, and by (2.5) its degree m satisfies 2m<3: h is affine. Since int x_n G dnu=0 and int x_n⊗x'G dnu=0 (mean 0, C block diagonal), int hG dx'=0 and int h⊗x'G dx'=0 (the tails are controlled by (2.2)). So h=0.
 *Step 3 (strong convergence).* So l=o(D^{1/2}) in Step 1. Let e in (0,1), a_e(x)=e^{-s/2}int phi f(y)e^{-|x-y|^2/2e}dnu(y); by Step 2 D^{-1/2}a_e->0 uniformly on B_{2R} for fixed e. Since e^{-s/2}exp(-r^2/2e)<=C e^{1/2}r^{-s-1},
    int Theta(x,e)|phi f|^2dnu=int phi f.a_e dnu+(1/2)e^{-s/2}∬e^{-|x-y|^2/2e}|phi f(x)-phi f(y)|^2dnu dnu<=o(D)+C_Re^{1/2}D
 (pairs with |y|>4R: use int_{|y|>4R}k dnu(y)<=C/R). For large j Theta(x,e)>=1/2 e^{-1/2} if |x|<=2R, |x_n|<=e^{1/2}. So int_{|x|<=R,|x_n|<=e^{1/2}}|x_n|^2dnu<=o(D)+C_Re^{1/2}D, and for |x_n|>=e^{1/2} use Lemma 2.3. Hence limsup m(R)/D<=C_Re^{1/2} for every e>0: m(R)=o(D).
 *Step 4.* Now (2.4) and m(4R)=o(D) give the claim on the energy. Q(t): int_{|x|>R}|x_n|^2e^{-|x|^2/2t}dnu<=C_te^{-R^2/4t}Q(2t)<=C_te^{-R^2/4t}D. QED

### 2.4 The tangential test field; scales tau>=delta

Let chi be a smooth cut-off, chi=1 on [0,1], chi=0 on [2,oo), and

    F(x)=x'e^{-|x'|^2/2}chi(|x_n|),   phi_0(x)=e^{-|x'|^2/2}chi(|x_n|),   X=F-a phi_0,   a=int F dnu/int phi_0dnu.

Since int x'G dnu=0 and |F-x'G|<=C min(1,|x_n|^2)e^{-|x|^2/8} (where F≠0 or |x_n|<=2; for |x_n|>2 F=0), |a|<=C Q(4)=o(D). (1.1) holds for X. For fixed delta in (0,1/4), M>=4 put

    T(tau)=-int F.grad'Theta(x,tau)dnu(x) for tau<=M,   T(tau)=-int F.[grad'Theta(x,tau)-grad'Theta(0,tau)]dnu(x) for tau>M.

The terms with a phi_0 contribute O(|a|)=o(D) to the integral (1.1) (for tau<=1 symmetrize; for tau>M note a int phi_0dnu=int F dnu, and grad'Theta(x,tau)-grad'Theta(0,tau)=O(|x|/tau)). So

    int_0^oo tau^{-1/2}T(tau)dtau=o(D)   (delta, M fixed, j->oo).                                              (2.6)

**Range B: delta<=tau<=M.** Claim: uniformly T(tau)=2 d_tu(0,1+tau)+(k-s)/(1+tau)+o(D).
 *Proof.* Expand in x_n: Theta(x,tau)=1-u(x',tau)+x_n.b(x',tau)+O(|x_n|^2), b=grad_nTheta((x',0),tau)=tau^{-1-s/2}int y_ne^{-|y-(x',0)|^2/2tau}dnu(y), |grad'b(x',tau)|<=C Q(x',2tau)^{1/2}, also after applying grad'. By Lemma 2.1 (with a large fixed T) and Lemma 2.4 Q(x',2tau)<=o(D)e^{|x'|^2/8}. So by Cauchy-Schwarz T(tau)=int F.grad'u(x',tau)dnu(x)+o(D). By Corollary 2.2 the functions u(.,tau)/D are precompact in C^1_loc(V) and grow at most polynomially, and F nu->x'e^{-|x'|^2/2}g_0 with uniform Gaussian tails; hence, with g_1 the standard Gaussian density on V,
    T(tau)=int_V x'g_1.grad'u(x',tau)dx'+o(D)=P_1Lap'u(.,tau)(0)+o(D)=2P_1[d_tau u(.,tau)+S(.,tau)](0)+o(D).
 By (2.3), Lemma 2.4 and |k-s|<=D: S(z',tau)=(k-s)/(2tau)+o(D)(1+|z'|)^C, also for the tau-derivative. Duhamel: P_1u(.,tau)(0)=u(0,1+tau)+int_0^1P_{1-r}S(.,tau+r)(0)dr=u(0,1+tau)+((k-s)/2)log((1+tau)/tau)+o(D), and the same after d/dtau. So T=2d_tu(0,1+tau)+(k-s)(1/(1+tau)-1/tau)+(k-s)/tau+o(D). QED
 Integrate by parts; u(0,1+delta)<=C delta^2D (u(0,1)=d_tu(0,1)=0, Corollary 2.2). So

    int_delta^M tau^{-1/2}T dtau>=int_0^M tau^{-3/2}u(0,1+tau)dtau+2M^{-1/2}u(0,1+M)+(k-s)int_delta^M tau^{-1/2}(1+tau)^{-1}dtau-C delta^{3/2}D-o(D).   (2.7)

**Range C: tau>=M.** Claim:

    int_M^oo tau^{-1/2}T dtau>=-2M^{-1/2}u(0,M)+int_M^oo tau^{-3/2}u(0,tau)dtau+(k-s)int_M^oo tau^{-3/2}Theta(0,tau)dtau+int_M^oo tau^{-5/2}Q(tau)dtau-C M^{-1/2}D-o(D).   (2.8)
 *Proof.* Taylor's formula at 0: grad'Theta(x,tau)-grad'Theta(0,tau)=(x.grad)grad'Theta(0,tau)+int_0^1(1-r)(x.grad)^2grad'Theta(rx,tau)dr.
 *First order.* int F⊗x'dnu=C'+O(Q(4))=1+O(D) and int F⊗x_n dnu=O(Q(4))=o(D) (block diagonal covariance), |D^2Theta|<=C/tau. So this term of T is -Lap'Theta(0,tau)+O(D/tau), and int_M^oo tau^{-3/2}D dtau<=C M^{-1/2}D. By (2.3) -Lap'Theta(0,tau)=Lap'u(0,tau)=2d_tau u(0,tau)+(k-s)Theta(0,tau)/tau+Q(tau)/tau^2. Integrating tau^{-1/2}2d_tau u by parts gives the main terms of (2.8).
 *Second order.* On supp F |x_n|<=2, and int|x_n|^2e^{-|x'|^2/4}1_{|x_n|<=2}dnu=o(D). Expand grad'Theta(rx,.) also in x_n. The terms are, with z'=rx':
  (i) third tangential derivatives of u at (z',tau): by Lemma 2.1 with T=8tau and interior estimates <=C tau^{-3/2}e^{C|x'|^2/tau}[u(0,8tau)+|k-s|+Q(8tau)/tau]; for M large the exponential is harmless, and int_M^oo tau^{-2}[u(0,8tau)+|k-s|+Q(8tau)/tau]dtau<=C M^{-1/2}(U+|k-s|+q)<=C M^{-1/2}D;
  (ii) terms with exactly one factor x_n: |x_n| times tangential derivatives of b of order 2 (then the other factor is |x'|) or 3 (|x'|^2): <=C|x_n|tau^{-2}Q(z',2tau)^{1/2}; as int_M^oo tau^{-5/2}Q(8tau)^{1/2}dtau<=C D^{1/2}, they contribute o(D^{1/2})D^{1/2};
  (iii) terms with |x_n|^2: <=C|x_n|^2tau^{-3/2}, they contribute o(D). QED
 The boundary terms in (2.7), (2.8) nearly cancel: 2M^{-1/2}|u(0,1+M)-u(0,M)|<=C M^{-3/2}[u(0,T)+|k-s|+Q(T)/M] for all T in [8M,16M] (interior estimate, Lemma 2.1), and for a suitable T this is <=C M^{-1}D.

### 2.5 Range A: small scales

**Proposition 2.5.** int_0^delta tau^{-1/2}T(tau)dtau>=-C delta^{1/4}D-o(D) for 0<delta<=1/4, C independent of delta.

(A0) *Removing the stray mass.* T(tau)=(1/2)tau^{-s/2-1}∬(F(x)-F(y)).(x'-y')e^{-|x-y|^2/2tau}dnu dnu. Let nu_1=nu restricted to {|x_n|<1}. Pairs with a point in {|x_n|>=1} contribute at most C int_{|x_n|>=1}e^{-|x|^2/8}dnu<=C Q(4)=o(D), uniformly in tau<=1/4 (for fixed x, tau^{-s/2-1}int|x-y|^2e^{-|x-y|^2/4tau}dnu(y)<=C). So T=T_1+o(D), T_1 formed with nu_1; on it F(y)=F_1(y'):=y'e^{-|y'|^2/2}. Let Th(z,t)=t^{-s/2}int e^{-|y-z|^2/2t}dnu_1(y)<=Theta<=1, z in R^d; it satisfies (1.2).

(A1) *Half time.* Let t=tau/2. Since e^{-|x-y|^2/4t}=(pi t)^{-d/2}int e^{-|x-z|^2/2t-|y-z|^2/2t}dz, write x'-y'=(x'-z')-(y'-z') and put A(z)=t^{-s/2}int F_1(y')e^{-|y-z|^2/2t}dnu_1(y). Then int F_1(x').(x'-z')e^{-|x-z|^2/2t}dnu_1=t^{1+s/2}div'A, int(y'-z')e^{-|y-z|^2/2t}dnu_1=t^{1+s/2}grad'Th, and an integration by parts gives

    T_1(2t)=-C_0t^{(s-d)/2}int_{R^d}A.grad'Th dz,   C_0=2^{-s/2}pi^{-d/2}.                                    (2.9)

(A2) *Computation of A.* Let E(z')=e^{-|z'|^2/2(1+t)} and for 0<=r<=1, t_r=t/(1+rt),
    X_r(z)=(1+rt)^{k/2}t^{-s/2}int exp(-|y'-z'/(1+rt)|^2/2t_r-|y_n-z_n|^2/2t)dnu_1(y).
 So X_0=Th. Completing the square, A=(1+t)^{-k/2}E(z')[z'(1+t)^{-1}X_1+t grad'X_1]. As a function of (m',t_r), m'=z'/(1+rt), t^{(s-k)/2}X_r is t_r^{-k/2} times a Gaussian integral in m', hence tangentially caloric; so dX_r/dr=-(t/(1+rt))z'.grad'X_r-(t^2/2)Lap'X_r. Therefore

    int A.grad'Th dz=(1+t)^{-k/2-1}int E z'.Th grad'Th dz+Err=-(1/2)(1+t)^{-k/2-1}int zeta_t(z')Th^2dz+Err,      (2.10)
    zeta_t=div'(Ez')=E(k-|z'|^2/(1+t)),   int_V zeta_t dz'=0,
    |Err|<=C t int_0^1dr int E(1+|z'|^2)(|grad'X_r|+t|Lap'X_r|)|grad'Th|dz.
 For t<=1/8 the functions grad'X_r and t^{1/2}Lap'X_r are bounded by averages of |grad'Th(.,t/2)| with Gaussian weights of width C t^{1/2} around (z'/(1+rt),z_n) (t_r-t/2>=t/4: heat flow for a tangential time t_r-t/2 and a normal time t/2, up to bounded factors). So by Cauchy-Schwarz |Err|<=C t int Om(z')|grad'Th(z,t/2)|^2dz with the weight

    Om=P_{1/2}[e^{-(1+|z'|^2)^{1/2}}] on V.   Note |Lap'Om|<=C_1Om, and Gaussians times polynomials are <=C Om.  (2.11)

(A3) *The functional W.* For psi on V let W[psi](t)=t^{(s-d)/2}int_{R^d}psi(z')Th(z,t)^2dz and Def[psi]=pi^{n/2}int_V psi dz'-W[psi]. By (2.9), (2.10), as int zeta_t=0,

    T_1(2t)>=-c(t)Def[zeta_t](t)-C t g(t/2),   c(t)=(C_0/2)(1+t)^{-k/2-1}>0,   g(t)=t^{(s-d)/2}int Om|grad'Th(z,t)|^2dz.   (2.12)

 For fixed z' let m=m_{z',t} be the measure on R^n with Th((z',z_n),t)=int e^{-|z_n-y|^2/2t}dm(y). Direct computation of Gaussian integrals gives
    int Th^2dz_n=(pi t)^{n/2}∬e^{-|y-y_1|^2/4t}dm dm,
    int|grad_nTh|^2dz_n=(n/2t)int Th^2dz_n-(1/4t^2)(pi t)^{n/2}∬|y-y_1|^2e^{-|y-y_1|^2/4t}dm dm.                 (2.13)
 With (1.2), d/dt int psi Th^2=((d-s)/t)int psi Th^2-int psi|grad Th|^2+(1/2)int Lap'psi Th^2. Insert (2.13), d-n=k:

    W[psi]'=((k-s)/2t)W[psi]+(1/2)W[Lap'psi]-t^{(s-d)/2}int psi|grad'Th|^2dz+R[psi],                          (2.14)
    0<=R[psi](t)<=C t^{-2}e(t) for 0<=psi<=Om,   e(t)=t^{-s/2}∬Om(x')|x_n-y_n|^2e^{-|x-y|^2/4t}dnu_1dnu_1.

 *Size of e.* e(t)<=C t (the kernel |x_n-y_n|^2e^{-|x-y|^2/4t} is <=C t e^{-|x-y|^2/8t}), and

    int_0^{1/2}t^{-3/2}e(t)dt<=C∬Om(x')|x-y|^{-s-1}e^{-|x-y|^2/4}|x_n-y_n|^2dnu_1dnu_1=o(D)                   (2.15)
 by (2.4) and Lemma 2.4 (for |x'|~R the constants grow polynomially in R, Om decays exponentially).

(A4) *Upper bound for W.* Let 𝒦 be the class of psi=P_{1/2}psi_0>=0 on V with |psi_0|<=C e^{-(1+|z'|^2)^{1/2}}. Claim: for psi in 𝒦, 0<t<=1/2

    -Def[psi](t)<=C D+C t^{-1}e(t).                                                                              (2.16)
 *Proof.* As Th<=1, integration of Th((z',y_1),t) against dm(y_1) gives ∬e^{-|y-y_1|^2/2t}dm dm<=m(R^n). With e^{-c/2}<=e^{-c}+(c/2)e^{-c/2}, c=|y-y_1|^2/2t, we get ∬e^{-|y-y_1|^2/4t}dm dm<=m(R^n)+∬(|y-y_1|^2/4t)e^{-|y-y_1|^2/4t}dm dm. Multiply by t^{(s-d)/2}(pi t)^{n/2}psi(z') and integrate; since m_{z',t}(R^n)=t^{-s/2}int e^{-|y'-z'|^2/2t}dnu_1(y),
    W[psi](t)<=pi^{n/2}(2pi)^{k/2}int P_tpsi(y')dnu_1(y)+t R[psi](t).
 The first term is linear in nu_1 and lives at scale 1: with P_tpsi=P_{1/2}(P_tpsi_0), int P_{1/2}f(y')dnu_1(y)=int_V f(z')pi^{-k/2}int e^{-|y'-z'|^2}dnu_1(y)dz', and pi^{-k/2}int e^{-|y'-z'|^2}dnu_1(y)=pi^{-k/2}2^{-s/2}Theta((z',0),1/2)+O(Q(z',1))=(2pi)^{-k/2}(1+O(D)(1+|z'|)^C) by Corollary 2.2 and |k-s|<=D. So the first term is pi^{n/2}int psi dz'+O(D). QED

(A5) *Upper bound for Def[Om].* Let y(t)=Def[Om](t), t_1=1/2. Use W[Om]<=C and W[Lap'Om]=-Def[Lap'Om]=Def[-Lap'Om]=Def[C_1Om]-Def[C_1Om+Lap'Om]<=C_1y+C D+C t^{-1}e(t) (by (2.16), as C_1Om+Lap'Om is in 𝒦). Then (2.14) with psi=Om, integrated from t to t_1, gives

    y(t)+int_t^{t_1}g(r)dr<=y(t_1)+int_t^{t_1}[C D/r+(C_1/2)y(r)+C D+C r^{-2}e(r)]dr.                          (2.17)
 y(t_1)<=C D: by (2.13) W[Om](1/2)>=pi^{n/2}2^{(k-s)/2}int Om[m(R^n)^2-(1/2)∬|y-y_1|^2dm dm]dz', where m(R^n)>=Th((z',0),1/2)>=1-u(z',1/2)-C Q(z',1), and ∬|y-y_1|^2dm dm<=C Q(z',1) (|y_n|<1 on supp nu_1); use Corollary 2.2. Gronwall's inequality (the free term is nonincreasing in t) yields for 0<t<=1/2

    y(t)<=C a(t),  int_t^{t_1}g dr<=C a(t)+C t^{-1}e(t),  a(t)=D log(2/t)+int_t^{1/2}r^{-2}e(r)dr,           (2.18)
 where for the second estimate y(t)>=-C D-C t^{-1}e(t) (2.16) was used.

(A6) *Conclusion.* zeta_t=zeta^+-zeta^-, zeta^+=kE, zeta^-=E|z'|^2/(1+t); zeta^+-, and C_2Om-zeta^+ are in 𝒦 for a suitable C_2 (Gaussians of variance 1+t>1/2 times polynomials are images under P_{1/2}), uniformly in t. By (2.16), (2.18) Def[zeta_t]=C_2y-Def[C_2Om-zeta^+]-Def[zeta^-]<=C(a(t)+t^{-1}e(t)). So by (2.12) T_1(2t)>=-C[a(t)+t^{-1}e(t)+t g(t/2)], and
    int_0^delta tau^{-1/2}T dtau>=-C int_0^{delta/2}t^{-1/2}[a(t)+t^{-1}e(t)]dt-C int_0^{delta/4}t^{1/2}g(t)dt-o(D).
 Here int_0^{delta/2}t^{-1/2}a(t)dt<=C delta^{1/4}D+2int_0^{1/2}r^{-3/2}e(r)dr. With H(t)=int_t^{t_1}g, int_0^{delta/4}t^{1/2}g dt<=(1/2)int_0^{delta/4}t^{-1/2}H(t)dt<=C int_0^{delta/4}t^{-1/2}[a(t)+t^{-1}e(t)]dt by (2.18). By (2.15) everything is <=C delta^{1/4}D+o(D). This proves Proposition 2.5. QED

### 2.6 End of the proof of Theorem Z1

Add (2.7), (2.8), Proposition 2.5 and (2.6); the boundary terms cancel up to C M^{-1}D:

    o(D)>=int_0^M tau^{-3/2}u(0,1+tau)dtau+int_M^oo tau^{-3/2}u(0,tau)dtau+(k-s)c_*+int_M^oo tau^{-5/2}Q dtau-C(delta^{1/4}+M^{-1/2})D,
    c_*=int_delta^M tau^{-1/2}(1+tau)^{-1}dtau+int_M^oo tau^{-3/2}Theta(0,tau)dtau,   1<=c_*<=C.
The first two terms are >=U/2 (shift tau by 1 in the second). (k-s)c_*=(eta-kappa)c_*>=eta-o(D). And int_M^oo tau^{-5/2}Q=q-int_1^M tau^{-5/2}Q=q-o(D) by Lemma 2.4. As kappa=o(D), the right side is at least (1/2)(U+eta+q)-C(delta^{1/4}+M^{-1/2})D-o(D)=[1/2-C(delta^{1/4}+M^{-1/2})]D-o(D). Choose delta small and M large (depending on k, d only) so that the bracket is >=1/4, then let j->oo: D/4<=o(D), a contradiction to D>0. So Theorem Z1 holds. QED

### 2.7 Remarks

1. The sign comes from three places: U>=0 (maximum of Theta at (0,1)), eta>=0 (C'<=1, i.e. the maximum again) and the heights at large scales, which enter with the good sign because off-plane mass increases the tangential divergence of the field. The normal equation is needed only to show that heights at bounded scales are negligible.
2. Numerical check of the exact identities (2.9), (2.10), (2.14) for a random finite sum of point masses (d=2, k=1): `EX/code_n045_ZD7_blind/z1_identities_test.py`, agreement to 3e-4 ... 1e-3, the accuracy of the finite differences.

## 3. Corollary Z2: PROVED (from Theorem Z1)

*Compactness statement (allowed).* Let s_j->s_0 in (1,d) and let nu_j be zero fields of exponents s_j with a density maximum at (0,1), normalized by Theta_{nu_j}(0,1)=1. Then nu_j(B(x,r))<=e^{1/2}r^{s_j}, a subsequence converges weakly to a zero field nu of exponent s_0, Theta_{nu_j}->Theta_nu pointwise, so nu has a density maximum at (0,1) with Theta_nu(0,1)=1; the covariance matrices converge, so kappa_k(nu_j)->kappa_k(nu).

(a) Suppose there are s_j->k, s_j≠k, and zero fields nu_j≠0 of exponents s_j. By the second allowed fact we may assume that nu_j has a density maximum at (0,1), normalized as above. Let nu be a limit. By (Z*)_{k,d} nu=cH^k|_V, V a linear k-space. Its covariance matrix is the projection onto V, so kappa_k(nu)=0 and kappa_k(nu_j)->0. For large j Theorem Z1 applies to nu_j and gives s_j=k, a contradiction.

(b) Let (Z*)_{s_0,d} hold, s_0 in (1,d), and suppose there are s_j->s_0 for which (Z*)_{s_j,d} fails: there are zero fields nu_j of exponents s_j with a density maximum at (0,1) which are not of the form cH^{s_j}|_V. Normalize and pass to a limit nu. If s_0 is not an integer, nu contradicts (Z*)_{s_0,d}. If s_0=k is an integer, then 2<=k<=d-1 (as 1<s_0<d), nu=cH^k|_V, kappa_k(nu_j)->0, and Theorem Z1 gives for large j: s_j=k and nu_j=c_jH^k|_{V_j}, a contradiction. So a neighbourhood of s_0 belongs to the set. QED

## 4. Theorem N: PROVED

Here r, W>=0 as in the statement; |r|=int r>0, |W|=int W>0. The measure is explicit: three Gaussian mixtures on three orthogonal s-planes (this is where d>=3s is used).

### 4.1 The measure

Let Lambda>=8 (fixed later, depending on r, W only) and e_q(x)=exp(-q|x|^2/(2s)). Let da(q)=Lambda^{-1}dq/q on [e^{-Lambda},1] (total mass 1), db(q)=Lambda^{-1}dq/q on [1,e^{Lambda/4}] (total mass 1/4),
    F=int e_q da(q)-int e_q db(q),   f_3=F,  f_2=e_1/4,  f_1=F-e_1/4,   nu=sum_{i=1}^3 f_i H^s|_{V_i},
with orthogonal s-dimensional linear subspaces V_1, V_2, V_3 of R^d. Since e_q>=e_1 for q<=1 and e_q<=e_1 for q>=1, F>=e_1-e_1/4, so f_1>=e_1/2>0; F<=1. So nu is a finite measure with bounded densities on three s-planes; in particular nu(B(x,R))<=3 omega_s R^s.

### 4.2 The density is maximal at the centre

**Lemma 4.1.** Theta(z,t)<Theta(0,t) for all z≠0, t>0.
*Proof.* Let z_i be the projection of z to V_i, z_4 the rest, rho_i=|z_i|^2/2t, P_i=e^{-rho_i} (i=1,...,4). For one Gaussian
    (2pi t)^{-s/2}int_{V_i}e_q(x)e^{-|x-z|^2/2t}dx=(1+qt/s)^{-s/2}exp(-sum_{j≠i}rho_j)exp(-c_q rho_i),   c_q=(qt/s)/(1+qt/s) in (0,1).
Let A_+=int(1+qt/s)^{-s/2}da, A_-=int(1+qt/s)^{-s/2}db, A_1=(1+t/s)^{-s/2}. So A_-<=A_1/4<=A_+/4. Using e^{-c_q rho}<=1 for a and e^{-c_q rho}>=e^{-rho} for b,
    (2pi)^{-s/2}Theta(z,t)<=P_4{P_2P_3[A_+-P_1A_--(1/4)A_1e^{-c_1rho_1}]+(1/4)P_1P_3A_1e^{-c_1rho_2}+P_1P_2[A_+-P_3A_-]}.
All brackets are positive, so the right side is strictly decreasing in rho_2 and rho_4; for rho_2=rho_4=0 it is, because P_1<=e^{-c_1rho_1}, at most (P_1+P_3)A_+-2P_1P_3A_-. Since 1-P_1P_3<=(1-P_1)+(1-P_3),
    (2A_+-2A_-)-[(P_1+P_3)A_+-2P_1P_3A_-]>=[(1-P_1)+(1-P_3)](A_+-2A_-)>=0,
with equality only for P_1=P_3=1. And 2A_+-2A_-=(2pi)^{-s/2}Theta(0,t). QED
 As r>=0, r≠0, D(z,t)<D(0,t) for z≠0: all maximum points of D are of the form (0,t*).

### 4.3 The maximum points

D(0,t)=2(2pi)^{s/2}M_s(log t), M_s(T)=int r(l)g_s(e^{T+l})dl, g_s(t)=A_+(t)-A_-(t). For s->oo g_s->g(t)=int e^{-qt/2}da-int e^{-qt/2}db uniformly in t>=0 (Lambda fixed), so M_s->M:=int r(l)g(e^{.+l})dl uniformly. Let Phi(T)=Lambda(1-g(e^T)). With t=e^T
    Phi(T)=int_{te^{-Lambda}}^t(1-e^{-x/2})dx/x+int_t^{te^{Lambda/4}}e^{-x/2}dx/x,   Phi'(T)=e^{-te^{-Lambda}/2}+e^{-te^{Lambda/4}/2}-2e^{-t/2} in [-1,1].
Elementary estimates of these integrals give an absolute constant C_0 with min(|T|,Lambda/4)-C_0<=Phi(T)<=|T|+C_0.   (4.1)
**Lemma 4.2.** There are u_r (depending on r only) and Lambda_1=Lambda_1(r) such that for Lambda>=Lambda_1 and s>=s_1(Lambda,r): sup_t D(0,t) is attained, and every maximum point t* satisfies |log t*|<=u_r.
*Proof.* M_s(T)->(3/4)|r| for T->-oo and ->0 for T->oo, while M(0)>=(1-e'(Lambda))|r|, e'(Lambda)->0 (dominated convergence, (4.1)). So the maximum is attained if Lambda and s are large. Let |T|<=Lambda/8. By (4.1), |Phi'|<=1 and with b(T)=int_{|l|>|T|/4}r dl
    Lambda(M(0)-M(T))=int r(l)[Phi(T+l)-Phi(l)]dl>=(|T|/2-2C_0)(|r|-b(T))-|T|b(T).
 (For |l|<=|T|/4: Phi(T+l)>=3|T|/4-C_0, Phi(l)<=|T|/4+C_0.) Choose u_r such that b(T)<=|r|/16 and |T|/8>=2C_0+1 for |T|>=u_r; then M(T)<=M(0)-|r|/Lambda for u_r<=|T|<=Lambda/8. For |T|>=Lambda/8 (4.1) gives g(e^{T+l})<=1-1/8+(|l|+C_0)/Lambda, so M(T)<=(15/16)|r|<M(0)-|r|/Lambda for large Lambda. Since M_s->M uniformly, the same holds with -|r|/(2Lambda) for M_s, s large. QED

### 4.4 The sign of I

Let X_v(x)=x v^{-(s+1)/2}e^{-|x|^2/2v}, so X_{W,t}=int W(l)X_{te^l}dl. *Convergence.* ∬|K(x-y)||X_v(x)-X_v(y)|dnu dnu<=C(s,Lambda)(1+log^+(1/v)): for |x-y|<=v^{1/2} use |grad X_v|<=C v^{-(s+1)/2}e^{-|x|^2/4v} and the growth of nu, for |x-y|>v^{1/2} use int|X_v|dnu<=C and int_{|x-y|>v^{1/2}}|x-y|^{-s}dnu(y)<=C(1+log^+(1/v)). As W(l)<=C e^{delta l} for l<=0, everything converges absolutely, and with K(z)=c(s)int_0^oo z e^{-|z|^2/2tau}tau^{-(s+3)/2}dtau, c(s)>0, Fubini gives

    I(nu;X_{W,t})=int W(l)I(nu;X_{te^l})dl,   I(nu;X_v)=c(s)int_0^oo tau^{-(s+3)/2}∬x.(x-y)v^{-(s+1)/2}e^{-|x|^2/2v-|x-y|^2/2tau}dnu(x)dnu(y)dtau.

Write f_i=int e_q dm_i(q) with signed measures m_3=a-b, m_2=(unit mass at 1)/4, m_1=m_3-m_2.

*Pairs in the same plane.* For x, y in R^s with weight exp(-(A|x|^2+B|x-y|^2+C|y|^2)/2), A=1/v+q/s, B=1/tau, C=q'/s, S=AB+BC+CA: the Gaussian integral of x.(x-y) is s C(2pi)^sS^{-s/2-1}. Since S=(A+C)/tau+AC,
    int_0^oo tau^{-(s+3)/2}S^{-s/2-1}dtau=(AC)^{-1/2}(A+C)^{-(s+1)/2}B_s,   B_s=Beta(1/2,(s+1)/2).
So the same-plane part of I(nu;X_v) is N_s L_s(v), N_s=c(s)(2pi)^s s^{1/2}B_s>0,
    L_s(v)=sum_i ∬(vq')^{1/2}(1+vq/s)^{-1/2}(1+v(q+q')/s)^{-(s+1)/2}dm_i(q)dm_i(q').                            (4.2)
L_s is bounded uniformly in v and s, and L_s(v)->L(v)=sum_i g_i(v)h_i(v) locally uniformly on (0,oo), where g_i(v)=int e^{-vq/2}dm_i, h_i(v)=int(vq)^{1/2}e^{-vq/2}dm_i.

*Pairs in different planes* (x.y=0). The integral of x.(x-y)=|x|^2 is s(2pi)^s(A+B)^{-s/2-1}(B+C)^{-s/2}. With tau=vx and A>=1/v, C>=e^{-Lambda}/s, the contribution to I(nu;X_v) is in absolute value at most C(Lambda)c(s)(2pi)^s s Y(v),
    Y(v)=int_0^oo x^{(s-1)/2}(1+x)^{-s/2-1}(1+e^{-Lambda}vx/s)^{-s/2}dx<=int_0^oo x^{-3/2}e^{-s/(2(1+x))}(1+e^{-Lambda}vx/s)^{-s/2}dx.
For x<=1 the first integrand is <=2^{-(s-1)/2}; for x>=1 use 1+x<=2x and substitute x=sw. With m=e^{-Lambda}: for mvw<=1 (1+mvw)^{-s/2}<=e^{-mvws/4}, and 1/(8w)+mvsw/4>=(mvs/8)^{1/2}; for mvw>1 it is <=2^{-s/2+2}(1+mvw)^{-2}. Hence s^{1/2}Y(v)<=C(e^{-c(vs)^{1/2}}+e^{-cs}) with c=c(Lambda)>0, and since B_s>=c s^{-1/2}, the different-plane part of I(nu;X_v) is <=C(Lambda)N_s s^{1/2}(e^{-c(vs)^{1/2}}+e^{-cs}).
 Integrate against W(l), v=te^l, |log t|<=u_r. For l<=0, W(l)<=C e^{delta l}: int s^{1/2}v^{delta}e^{-c(vs)^{1/2}}dv/v<=C s^{1/2-delta}->0, **because delta>1/2**; for l>=0 use that W is bounded. So, uniformly for |log t|<=u_r,

    I(nu;X_{W,t})/N_s=int W(l)L_s(te^l)dl+o(1)=int W(l)L(te^l)dl+o(1)   (s->oo, Lambda fixed).                    (4.3)

*The limit is negative.* g_3=g, g_2=e^{-v/2}/4, h_2=v^{1/2}e^{-v/2}/4, g_1=g_3-g_2, h_1=h_3-h_2, so
    L=2g_3h_3+2g_2h_2-g_3h_2-g_2h_3=-h_2(1-2g_2)+h_2(1-g)+h_3(2g-g_2).
Here 1-2g_2>=1/2; |h_3|<=(1/Lambda)int_0^oo x^{1/2}e^{-x/2}dx/x=C/Lambda; and h_2(v)(1-g(v))<=h_2(v)(|log v|+C_0)/Lambda<=C/Lambda by (4.1). So L(v)<=-v^{1/2}e^{-v/2}/8+C_2/Lambda with an absolute constant C_2, and for |log t|<=u_r
    int W(l)L(te^l)dl<=-c_{W,r}+C_2|W|/Lambda,   c_{W,r}=min_{|T|<=u_r}(1/8)int W(l)exp((T+l)/2-e^{T+l}/2)dl>0
(W>=0 is positive on an interval). Now choose Lambda>=Lambda_1(r) with C_2|W|/Lambda<=c_{W,r}/2, and then s_0>=s_1(Lambda,r) such that the o(1) in (4.3) is <c_{W,r}/2 for s>=s_0. Lambda and s_0 depend on r, W only (not on d). For s>=s_0 every maximum point (0,t*) of D has |log t*|<=u_r (Lemma 4.2), so I(nu;X_{W,t*})<0. This proves Theorem N. QED

### 4.5 Remarks

"Not identically 0" is understood as int r>0, int W>0. The proof gives an enormous s_0: the different-plane part is small only if s is much larger than e^{Lambda} (the outer radius of nu must be small compared with s^{1/2}|x|). Numerical evaluation of the formulas (`EX/code_n045_ZD7_blind/theorem_N_test.py`, r=W=1_{[0,1]}, Lambda=40): I/N_s=-0.0076 for s=10^20, -0.0451 for s=10^22, but I>0 for s=10^16; similar for two other pairs r, W. So the sign is as predicted, only for very large s with this measure. The hypothesis delta>1/2 enters exactly in the different-plane part.

## 5. Lemma P: PROVED

(The integral is assumed to converge so that U may be differentiated under the integral in y>0; s>1, n-s>1.) Put beta=s-n<-1, so Lf=Lap_zf+f_yy+(beta/y)f_y.
 1. LU=0: for X=(z-x,y), Lap|X|^{-m}+(beta/y)d_y|X|^{-m}=m(m+1-n-beta)|X|^{-m-2}, which is 0 for m=s-1; constants are killed by L.
 2. L commutes with d_{z_i}, so LG=0. Differentiating LU=0 in y: 0=d_y(LU)=LT-(beta/y^2)T, so LT=(beta/y^2)T=-((n-s)/y^2)T.
 3. L(fg)=fLg+gLf+2 grad f.grad g (grad in (z,y)). Hence, with grad_zT=d_yG,
    (1/2)L(T^2+c|G|^2)=-(n-s)T^2/y^2+T_y^2+|grad_zT|^2+c|D_zG|^2+c|d_yG|^2.
 4. Let q=div_zG=Lap_zU and b=(n-s)T/y. By LU=0, T_y=U_yy=-q-(beta/y)T=b-q. Moreover |D_zG|^2>=q^2/n. So
    (1/2)L(T^2+c|G|^2)>=-b^2/(n-s)+(b-q)^2+(c/n)q^2=(1-1/(n-s))b^2-2bq+(1+c/n)q^2.
 The quadratic form is >=0 for all b, q if (1-1/(n-s))(1+c/n)>=1 (n-s>1 makes the coefficients positive), i.e. 1+c/n>=(n-s)/(n-s-1), i.e. c>=n/(n-s-1). QED

## Log
- Wed Dec 30 11:42:48 AM PST 2026: skeleton written.
- Wed Dec 30 12:25:49 PM PST 2026: all proofs written; re-reading follows.
- Wed Dec 30 12:26:20 PM PST 2026: complete re-reading done, final version.
