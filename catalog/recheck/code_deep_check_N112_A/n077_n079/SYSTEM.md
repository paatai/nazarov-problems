Curated by Paata Ivanisvili

# Rigidity of ellipsoids for the fifth Busemann-Petty equation in dimensions 77 to 123: complete proof text

The scheme is the one of S. Shao, arXiv:2612.41854v1, Section 25 (main.tex l. 3105-3463) and of the sections it uses. "l. ..." always means a line of that
main.tex. The text below is complete: every inequality that enters a certificate is stated and proved, except the external facts F1-F5 (and F7 for n<80) of Section 1.
Marks: [P l. ...] = taken from the paper, checked, same statement; [C l. ...] = the paper's statement is wrong or has a gap there and is corrected here;
[O] = our own change. The programs are in code/, the certificates in cert/n77.json, cert/n78.json, cert/n79.json.
The certificates for n=80,...,123 are in the separate folder n080_n123/ with their own programs and log. They need neither F7 nor the additions of 3.6, 11.3, 13.2, 13.3, 13.4 (all marked "n<80" or "n<76" below).
The text is one text for all these dimensions. Where a constant or a step differs for n<90, this is said explicitly ("n<90: ..."); Section 17 lists every constant that had to be proved
again for n<90.

Contents. 0 Statement and logic. 1 External facts. 2 Position and entry constants. 3 The necessary condition (transport). 4 Parity constants (corrected).
5 Slices. 6 Heat flow. 7 Tails. 8 Coordinates and exact algebra. 9 Matrix form of the slices and of the Fisher information. 10 Radial cells.
11 Support excess. 12 The rows for p/a. 13 One-sided estimate and caps. 14 Residual estimate, certificates, conclusion. 15 Lemmas proved by computer.
16 Table: names of the rows in the program and their proofs. 17 The constants for n<90.

====================================================================================================================================================
## 0. Statement and logic

THEOREM. Let 77<=n<=123 and let K be a convex body in R^n such that h_K(u) vol_{n-1}(K cap u^perp) is constant on the unit sphere. Then K is an ellipsoid.
(The section volume is an even function of u, so h_K is even and K=-K; we assume this from now on, l. 69.)

Logic. Suppose that K satisfies the equation and is NOT an ellipsoid; call such a K a solution. Two numbers are attached to K:
the affine invariant a=a(K), and p=p(K)>=0, computed in the position of Section 2. The proof has three parts.

 (A) RANGE. 0<a<=a_n:=(n/2)log(pi(n+2))-log Gamma(1+n/2)-1.2296 n   (F3).
 (B) NECESSARY CONDITION (Section 3). There is a number Delta with 0<=Delta<=p such that for every Q with 0<=Q<=a
        1<=Phi_Q(Delta/a),    Phi_Q(u)=u+(n/(2Q)) log min{1+.965 Q u/n, 16/15}  (Q>0),    Phi_0(u)=593u/400.                                  (0.1)
     Phi_Q is increasing in u; hence also 1<=Phi_Q(p/a).   For n<90 the sharper function (0.1+) of Section 3.4 takes the place of Phi_Q.
 (C) UPPER BOUND (Sections 4-13). For a in [Q,P] finitely many numbers attached to K, the "coordinates" u_i, satisfy absolute bounds |u_i|<=b_i and a list of
     affine matrix inequalities M_j(u)>=0 whose coefficients depend only on (n,Q,P). One coordinate is y=min(2,p/a).

 A certificate for [Q,P] is a list of multipliers. By the residual estimate (Section 14) it proves p/a<=u, or in the last step Delta/a<=u, for every solution
 with a in [Q,P], together with Phi_Q(u)<1. This contradicts (0.1), so NO solution has a in [Q,P].
 The intervals of the file cert/n<n>.json satisfy Q_1=0, P_i=Q_{i+1}, P_last>=a_n; the checker asserts this. They are closed and cover (0,a_n]. By (A) there
 is no solution at all, and the theorem follows.
 Direction of the inequalities: the certificate proves that p/a (or Delta/a) is SMALL, namely below the threshold u_*(Q) defined by Phi_Q(u_*)=1, while (0.1) needs p/a>=u_*(Q).
 The threshold is 400/593=.6745 for Q=0 and at most .8051 on all intervals used here (n=78, last interval). The certificate does not prove "p/a>1".

====================================================================================================================================================
## 1. External facts

F1 (Letwin, arXiv:2607.24164, Theorem 1.2). For an isotropic log-concave random vector X and a symmetric matrix M: Var<MX,X><=8|M|^2 (|.| = Hilbert-Schmidt norm).
   Consequence for a centred log-concave X with covariance S:  Var<MX,X><=8 tr(SMSM)<=8|S|_op tr(MSM)<=8|S|_op^2|M|^2.
F2 (Kipp-Milman, arXiv:2611.41211, Lemmas 2.1, 2.2, with the constants of the paper, l. 1243-1282, 1364-1403, 2647-2680). Let Y be symmetric with density
   ~exp(-|y|_K^2/2), G a standard Gaussian vector. There is P_0>0 such that the Brenier map T from G to P_0Y satisfies E DT=Id (for smooth uniformly convex
   approximations of K, the inequalities below pass to the limit, l. 1402, 3138). With tau=DT, V=E|tau-Id|^2, Delta=-E log det tau:
        V<=2.895 Delta,      2V<=(n+V)/3.
   The basis of these and of the sharper lines in 3.4 is the weighted matrix inequality (l. 1256-1282, Lemma "weight"; proof also in 6.1 of the text for n=14,...): for continuous
   nonnegative nondecreasing w on [0,infinity), H(x)=int_1^x w(u)du/u, F(x)=int_0^x w^2:   2E|H(tau)-E H(tau)|^2<=E tr[F(tau)tau^{-1}].                                     (1.1)
F3 (Kipp-Milman tools; the paper's Proposition "ent", l. 1293-1352). a(K)<=a_n. Moreover a(K)>=0 with equality only for ellipsoids (l. 187).
F4 (the paper's Proposition "fourth", l. 1411-1486; it uses F1 and the tools of F2). For an even isotropic log-concave law the fourth cumulant tensor satisfies
   |kappa_4|^2<28.223 n.
F5 (Levy). Spherical isoperimetry: among sets of given sigma-measure the d-neighbourhood is smallest for spherical caps.
F6 (proved here, Section 2.5 and lemmas.py, L3). C:=c_K/A<1.32 for every solution, n>=66; the paper has 1.32 for 90<=n<=247 and 1.35 for 41<=n<=89 (l. 2252, 2520).
F7 (C. Viana, Isoperimetry and volume preserving stability in real projective spaces, J. Differential Geom. 125 (2023), arXiv:1907.09445v2; used only for n=77,78,79). Quoted: "Corollary 1.3. The isoperimetric
   regions in the real projective space RP^{n+1} are tubular neighborhoods of projective subspaces RP^k in RP^{n+1}." Here (Section 4 there) a region Omega of finite perimeter is called isoperimetric if
   |bd Omega|=inf{|bd Omega'|: |Omega'|=|Omega|}; for every volume one exists (Theorem 4.4 there), and the classification covers minimisers with singular sets (text after Lemma 4.5 there).
   Statement used: a set of finite perimeter in RP^{n-1} has at least the perimeter of the best tube about some RP^k, 0<=k<=n-2, of the same volume.
   How it enters (one line): only in 13.2, as the lower bound of sigma{d(.,E_r)<=s} for the even set E_r={t>=r}, i.e. in the caps of the one-sided steps "ose" and "o"; no other step and no dimension >=80 uses it.
Classical tools used without further mention: Brunn-Minkowski and Prekopa, the weighted Reilly formula, Funk-Hecke, Isserlis' formula, Schur's test, and
   E x^{2m}<=(2m)!(E x^2/2)^m for even log-concave densities on R.
F1-F4 and F7 are used as black boxes; the proofs of F1-F4 were examined separately and are not part of this text. F7 is taken from the published paper (its classification covers singular minimisers).

====================================================================================================================================================
## 2. Position and entry constants      [code/entry.py; P l. 1502-1602, 2484-2628]

2.1 Notation. sigma = normalised measure of the sphere, <.> its integral, kappa_n=|B|, t=rho_K, I=<t^{n-1}>, A=<t^n>=|K|/kappa_n, b=I/A, f=t^{n-1}/I (<f>=1),
 dmu=f dsigma, E_mu its mean, X=sqrt(n)theta. R = Funk transform (average over the equator theta^perp), z=Rf, <z>=1. The equation reads h_K z=c with a constant c, and
 C:=c_K/A=bc is affine invariant. S=(n+2)Cov(Unif K)=<t^{n+2}XX^T>/A; we normalise tr S=n. Then
   a=(1/2)log det S-log A,   delta=-(1/2)log det S>=0,  so A=e^{-a-delta};   p=(n/2)log<h_K^2>-log A;   H_f=<f log f>>=0.
 a and p are unchanged by dilations. J:=cK^o has radial function z and support function H=c/t; hence J^o=K/c and p(J^o)=p(K).
 For tr S=n we have <t^{n+2}>=A, i.e. E_mu t^3=E_mu t=1/b, and E_mu t^3>=(E_mu t)^3 gives b>=1, I>=A.
 Regularity: t is Lipschitz and positive, f in H^1, z is Lipschitz and in H^2 (Funk multipliers; l. 1549).
 In what follows L denotes a proved lower bound of A^{1/n}. As dmu=(t^{n-1}/I)dsigma and I>=A>=L^n, the density of mu at t is <=t^{n-1}/L^n, and mu(t<s)<=s^{n-1}/L^n.

2.2 The position. Among the linear images of K with tr S=n, l Id<=S<=h Id, l=.45, h=1.81 (n<90: h=h(n), the first of the numbers 1.70, 1.71, ... for which the two signs below
 are proved, e.g. h(89)=1.70, h(85)=1.73, h(80)=1.79), take a maximiser of I/A^{(n-1)/n} (a compact family). The image K_0 with
 S=Id belongs to it; for K_0 we have A_0=e^{-a}, I_0>=A_0, so the maximum is >=A_0^{1/n}=e^{-a/n}. Hence at the maximiser
     0<=delta<=n log b,      0<=H_f<=(n-1)log(E_mu t)-log I=(n-1)log A-n log I<=a.                                                              (2.1)
 Put F=E_mu XX^T. The first variation of log(I/A^{(n-1)/n}) along exp(sB)K, B symmetric, is tr[(Id-F)B]/n. If F_ee>1 for every unit eigenvector e of S with
 eigenvalue h, and F_ee<1 for every one with eigenvalue l, then moving all active eigenvalues inwards increases the functional; so at the maximiser no
 eigenvalue is active, the point is interior and F=Id:
     E_mu XX^T=Id,   S=b E_mu t^3XX^T,   the degree-two parts of f and of z vanish.                                                              (2.2)
 The two signs are proved for each n by the following computation (function interior; it asserts them).
 Let Y be uniform on sqrt(n+2)K, R=|Y|/sqrt n, Q=R^2, so E YY^T=S, EQ=1. Put b_*=E R^{-1} and E_*phi=E[R^{-1}phi]/b_*. Polar integration:
     b_*=(n/(n-1))sqrt(n/(n+2)) b,     E_*phi(X)=E_mu phi(X)  (X=Y/R),     E R^{-3}YY^T=b_*F.                                                      (2.3)
  (i) The law with density ~exp(-|x|_K) has the same directions; after matching covariances its fourth moments are larger by the factor
      1+xi=(n+3)(n+4)/((n+1)(n+2)). F1 for this law gives for the forms <MS^{-1/2}Y,S^{-1/2}Y> the covariance operator 0<=Cv<=U:=(8 Id-xi|Id><Id|)/(1+xi).
      Since Q is the form with M=S/n and |S|^2=n+|S-Id|^2:  Var Q<=(1+8(n+|S-Id|^2)/n^2)/(1+xi)-1.
  (ii) R^{-1}=1+(1-Q)/2+chi(R)(1-Q)^2, chi(R)=(R+2)/(2R(1+R)^2) decreasing. As |K|>=kappa_nL^n, P(R<s)<=(n/(n+2))^{n/2}(s/L)^n. For u=Le^{-4/n} and all R
      R^{-1}-1-(1-Q)/2<=chi(u)(1-Q)^2+(R^{-1}-u^{-1})_+ (for R<u use that (3-R^2)/2+chi(u)(1-R^2)^2 decreases), hence
      b_*-1<=chi(u)Var Q+(n/(n+2))^{n/2}e^{-4}/((n-1)u).  By (2.1), (2.3): delta/n<=log b<=b_*-1.
  (iii) Start: delta/n<=D=-[(1-l)log h+(h-1)log l]/(2(h-l)), |S-Id|^2/n<=d=(h-1)(1-l) (chords), L=exp(-.18934-D) (a_n<.18934n, L5; n<90: L=exp(-a_n/n-D)). Repeat: (i), (ii),
      D:=min(D,b_*-1), d:=min(d,2D/q_h) since x-1-log x>=q_h(x-1)^2 for 0<x<=h; q_h=.32 for h=1.81, and q_h=(h-1-log h)/(h-1)^2 for n<90 (the quotient (x-1-log x)/(x-1)^2 decreases).
  (iv) Let e be a unit eigenvector of S with eigenvalue s, T_e=Y_e/sqrt s. Since Cv-U/2 lies between -U/2 and U/2,
      Cov(T_e^2,Q)<=[8s/n-xi+sqrt((8-xi)(8(1+d)/n-xi))]/(2(1+xi))=:cv.  By (2.3) and Jensen (weight T_e^2, function Q^{-3/2})
      F_ee=(s/b_*)E T_e^2Q^{-3/2}>=(s/b_*)(1+cv)^{-3/2}. For s=h: F_ee>1 if b_*(1+cv)^{3/2}<h.
      The power mean of t under the probability X_e^2dsigma gives s=<t^{n+2}X_e^2>/A>=(IF_ee)^{(n+2)/(n-1)}/A>=F_ee^{(n+2)/(n-1)}L^{3n/(n-1)}. For s=l: F_ee<1 if L^{3n/(n-1)}>l.

2.3 Entry constants, valid for all solutions with a<=P (function refine). Put r=P/n. All steps are repeated; every step uses only bounds already proved.
 Abbreviations: V(t)=t(t^2-1)^2, L=exp(-r-delta_+/n) with delta_+>=delta, m_0=.75^{n-1}/L^n, U_-=1-3(.67)^{n-1}/L^n, phi(t)=(t+2)/2+3/(4t+2). The scalar inequalities L2(g),(i) are used for t<=T_c, T_c=2.49 (n<90: T_c=3.2); the program asserts t_max<T_c in every round.
  (a) VQ>=Var Q by (i), with d_0>=|S-Id|^2.
  (b) For the cone measure dnu=bt dmu: E_nu t^2=1 and bE_mu V=E_nu(t^2-1)^2=(n(n+4)/(n+2)^2)(1+Var Q)-1<=:V_t with VQ in place of Var Q (polar integration of |Y|^4). As b>=1, E_mu V<=V_t.
  (c) Auxiliary law. The gauge (1-c)|.|_K+c|.|, c=3/(n+2), has the radial function t/(1+c(t-1)). Its exponential law divided by sqrt(n+1) has second and fourth moments
      E_mu w_2XX^T/U and ((n+2)(n+3)/(n(n+1)))E_mu w_4X^{(4)}/U, with w_j=t^{j+1}(1+c(t-1))^{-n-j}, U=E_mu w_0. Here w_2<=1 (maximum at t=1), and U>=U_-:
      by L2(g) w_0>=1+(1-3n/(n+2))(t^3-t)/2 for .67<=t<=T_c, E_mu(t^3-t)=0, and for t<.67 the difference is >=-3. Let A_2>=E_mu P[X^2]^2 for all unit traceless
      symmetric P (P[X^2]=<PX,X>). As E_mu P[X^2]=0, (E_mu w_2P[X^2])^2<=E_mu(1-w_2)^2A_2<=(m_0+.12V_t)A_2 by L2(i). So F1 gives
      E_mu w_4P[X^2]^2<=(n(n+1)/((n+2)(n+3)U_-)){8+(m_0+.12V_t)A_2}. For l=Le^{i/n}, i=0,1,2,3, w_4>=w_4(l) on [l,t_max] (w_4 is unimodal; the end point is
      checked), and w_4(t)>=w_4(l)(1-f_0(1-t/l)) on [.75,l] (L2(h)). With s^{n-1}(1-s)<=1/(e(n-1)) and <P[X^2]^2>=2n/(n+2):
      A_2:=[8F+2f_0e^{i-1}n/((n-1)(n+2)l)+2m_0]/(1-F(m_0+.12V_t)),  F=n(n+1)/((n+2)(n+3)U_-w_4(l)).
  (d) 1-1/b=E_mu(t+2)(t-1)^2/2 (since E_mu t=E_mu t^3=1/b).  Testing S-Id=bE_mu(t^3-1)XX^T (on traceless matrices) with P=(S-Id)/|S-Id|: |S-Id|^2<=b^2A_2E_mu(t^3-1)^2.
      Both functions are <=r_1V on [t_1,t_max] with r_1 the largest quotient, (t+2)/(2t(t+1)^2) (decreasing) and psi(t)=t+1/t+1/(t+2+1/t) (maximal at an end point), and
      below t_1=Le^{-k/n} the excess is <=sup_{t<t_1}(fun-r_1V)_+t^{n-1}/L^n.
  (e) By the last formula of 2.2(iv) with F=Id: S>=d Id, d=L^{3n/(n-1)}; hence delta=sum(s_i-1-log s_i)/2<=kappa|S-Id|^2, kappa=(d-1-log d)/(2(1-d)^2).
  (f) b_*<=1+.51VQ+int(chi-.51)_+(1-R^2)^2(n/(n+2))^{n/2}nR^{n-1}dR/L^n; the integral by layers on [.6,R_c], chi(R_c)=.51, and chi(R)(1-R^2)^2<=1/R below .6.
  (g) alpha>=|S|_op: by 2.2(iv) with F_ee=1, |S|_op<=b_*(1+cv(alpha))^{3/2}, repeated.
  (h) From the definitions a-H_f=log b-delta-(n-1)E_mu log t. With E_mu(t^3-t)=0 and L2(c) (n-1)E_mu phi(t)(t-1)^2<=a-H_f+delta. By L2(a), Cauchy and
      bE_mu t^5P[X^2]^2=(n(n+4)/(n+2)^2)E P[Y^2]^2<=8alpha^2+d_0=:H_2 one gets |S-Id|^2<=5C_0E_mu phi(t-1)^2, C_0=b^2A_2+bH_2/4. With (e):
      E_mu phi(t)(t-1)^2<=d_*:=(nr/(n-1))/(1-5kappa C_0/(n-1)).  Then:  |S-Id|^2<=(111b^2A_2+69bH_2)d_*/40 (L2(b));  1-1/b<=d_*;
      bE_mu V<=b l(t_max)d_*, l(t)=t(t+1)^2/phi(t) increasing (L2(d)), and Var Q=((n+2)^2/(n(n+4)))(1+bE_mu V)-1;
      for a unit eigenvector e of S: S_ee-1=bE_mu(t^3-1)(X_e^2-1), so |S|_op-1<=((111b^2D_e+69bH_e)d_*/40)^{1/2} with E_mu(X_e^2-1)^2<=D_e, bE_mu t^5(X_e^2-1)^2<=H_e:
      D_e=6n(n+1)/((n+2)(n+3)U_-w_4(l))+9/((n-1)l)+3m_0-1 (fourth moment of a marginal of the auxiliary law <=6(second moment)^2; losses as in (c), l=min(1,Le^{1/n})),
      H_e=c_4alpha^2-2alpha+1+VQ+2((c_4-1)alpha^2VQ)^{1/2}, c_4=6(n+1)(n+2)/((n+3)(n+4)) (fourth moment of a marginal of a convex body, cone comparison).
  (i) t<=h_K=C/(bz) (as h_Kz=c, C=bc). The marginal of Y in direction e has the peak kappa_{n-1}bz(e)/(kappa_n sqrt(n+2)) and variance S_ee<=alpha; a density with maximum M has
      variance >=1/(12M^2). With (kappa_n/kappa_{n-1})^2>=2pi/(n+1):  bz>=(pi(n+2)/(6(n+1)alpha))^{1/2}. Hence, by F6,
      t<=t_max:=1.32(6(n+1)alpha/(pi(n+2)))^{1/2}<T_c,   R<=R_max:=t_max((n+2)/n)^{1/2},   z>=z_min:=(pi(n+2)/(6(n+1)alpha))^{1/2}/b>1/2.
 The program asserts t_max<T_c, z_min>1/2 and all sign conditions. For a<=a_n, n>=90: L>.838, t_max<2.281, b<=b_*<1.0231, alpha<1.581, V_t<.0438, as at l. 3158-3161.

2.4 Harmonic coefficients [P l. 1521-1540, 2686-2694]. T_j=STF E_mu X^{(j)} (symmetric trace-free part of the j-th moment), e_j=|T_j|^2/a. T_2=0. r_j = Funk multipliers: r_0=1,
 r_{j+2}=-r_j(j+1)/(j+n-1). l_j=j(j+n-2), lambda_j=l_j/n, rho_j=lambda_j/2, d_j=n(n+2)...(n+2j-2). For symmetric trace-free tensors <T[theta^j]T'[theta^j]>=(j!/d_j)<T,T'>
 (Isserlis). Hence the j-th harmonic part of f is d_j/(j!n^{j/2})T_j[theta^j], z_j=r_jf_j, and
   w_j:=l_j^2<z_j^2>/a=(l_j^2r_j^2d_j/(n^jj!))e_j;    <|Delta z|^2>=a sum w_j,   n<|grad z|^2>=a sum w_j/lambda_j,   n^2<(z-1)^2>=a sum w_j/lambda_j^2   (j=4,6,8,...).
 w_14 denotes from now on the SUM of w_j over all even j>=14. G_0:=sum w_j/lambda_j and V_0:=sum w_j/lambda_j^2 are taken with the denominators of degree 14 for w_14; so they are
 upper bounds of n<|grad z|^2>/a and n^2<(z-1)^2>/a.

2.5 Proof of F6 [P l. 393-407, 2205-2253; the constant in delta_2 is ours]. Take the position S=s^2Id, I=1. Then 1<=A<=s (moments of t under f dsigma), n log s-log A=a<=a_n, c=CA.
  - Marginals: for a unit vector e the density of x.e, x uniform on K, divided by its peak and rescaled to [0,1] is phi(v) with phi^{1/(n-1)} concave and int phi=kappa_n/(2kappa_{n-1}C)=:Y_0.
    Comparison with (1-kv)^{n-1} of the same integral gives h_K(e)>=s l_0, l_0^2=Y_0/((n+2)int v^2(1-kv)^{n-1}dv), and l_0 increases with C. So min t=min h_K>=s l_0(C).
  - x=1/t is the support function of K^o whose radial function is z/c. The supporting half-space of K^o at its boundary point (z/c)theta contains xtheta+grad x, so
    zx-z^2/c<=grad z.grad x; and x^2+|grad x|^2<=(min t)^{-2}. With <x>>=1 (power mean) and Cauchy, G=<|grad z|^2>, V_z=<(z-1)^2>:
         1<=(1+V_z)/c+(((s l_0)^{-2}-1)_+(G+V_z))^{1/2}.                                                                                          (2.4)
  - R^2 has the kernel gamma(1-u^2)^{-1/2}, u=theta.theta', gamma=B(1/2,(n-1)/2)/B(1/2,(n-2)/2), so G=-<f,Delta R^2f>=E_{mu x mu}gamma((n-3)u^2-1)(1-u^2)^{-3/2}
    <=gamma E[-1+(n-4.5)u^2+(1.5n-51/8)u^4(1-u^2)^{-3/2}].  E u^2=1/n+delta_2, delta_2=|E_mu theta theta^T-Id/n|^2. Test f-xi t^{n+2} (<t^{n+2}P[theta^2]>=0 for
    traceless P in this position) against P[theta^2], Cauchy with the weight t^{n+4}, and F1 for the exponential law: delta_2<=(8(n+1)As^4/(n(n+2)(n+3)))<t^{n-6}(1-xi t^3)^2> for every xi, and the average is <=lam(A-1)+(1-xi)^2 for the
    pairs (xi,lam) of L3. <t^{n+4}theta_e^4><=6(n+1)As^4/(n(n+2)(n+3))=:D_4, and Hoelder with P=(n+4)/5 bounds the last term by
    (1.5n-51/8)D_4^{1-1/P}(B(5/2,(n-1-3P)/2)/B(1/2,(n-1)/2))^{1/P}.   V_z<=n(n+2)delta_2/(2(n-1)^2)+G/(4(n+2)).
  - L3 verifies by subdivision, for every n>=66 separately, that at C=1.32 the right side of (2.4) is <1 on the whole region {1<=A<=s, n log s-log A<=a_n}. The right side decreases in C. So C<1.32.

====================================================================================================================================================
## 3. The necessary condition (0.1)      [P l. 3109-3153; caps.transport_rows, prove.Phi]

3.1 Notation of F2. Y has density ~exp(-|y|_K^2/2); its entropy is that of G plus log A and its covariance is S (radial integration). So h(P_0Y)=h(G)+log A+log det P_0, and
 Delta=-E log det tau=-log det P_0-log A. Also Delta=E tr(tau-Id-log tau)>=0, and a=Delta+(1/2)log det Cov(P_0Y). By symmetry T is odd, and E T(G)G^T=E DT=Id; so T(G)-G has only
 Hermite degrees >=3 and tr Cov T<=n+V/3. By F2 and the arithmetic-geometric mean inequality
      a<=Delta+(n/2)log(1+V/(3n))<=Delta+(n/2)log min{1+.965Delta/n,16/15}      (V<=2.895Delta, V<=n/5).
 Divide by a: 1<=u+(n/(2a))log min{1+.965au/n,16/15}, u=Delta/a. Both log(1+xu)/x and const/x decrease in x, so a may be replaced by any Q in (0,a]; for Q=0 use log(1+x)<=x and
 1+.965/2=593/400. This is (0.1).
3.2 Delta<=p. Id=E T G^T gives tr P_0^{-1}=E G.Y<=E h_K(G)|Y|_K<=(E h_K(G)^2 E|Y|_K^2)^{1/2}=n<h_K^2>^{1/2}, and tr P_0^{-1}>=n(det P_0)^{-1/n}. So
 -log det P_0<=(n/2)log<h_K^2>, i.e. Delta<=p.
3.3 Improved form (used only in a last step "tr", and only after p/a<1.6 is proved). Put c_0=<h_K^2>^{1/2}, g=h_K/c_0, 0<r<1. Write G=R_1theta, Y=R_2t(omega)omega; R_1,R_2 are chi_n variables, each
 independent of its own direction; theta~sigma, omega~nu. Then G.Y<=R_1R_2min(h_K(theta),t(omega)), and min(g,s)^2<=max(g^2,r^2)min(1,s^2/r^2) for all g,s>0. Cauchy gives
 tr P_0^{-1}<=nc_0((1+C_r)(1-J_r))^{1/2} and therefore
      Delta<=p-(n/2)(J_r-C_r),     J_r=E_nu(1-t^2/(rc_0)^2)_+,    C_r=<(r^2-g^2)_+>.                                                               (3.1)
 C_r: g^2=z^{-2}/<z^{-2}>. Put V'=<(z-1)^2>. Since z>=1/2, z^{-2}-1+2(z-1)=(z-1)^2(2z+1)/z^2<=8(z-1)^2, so <z^{-2}><=1+8V'; also z^{-2}>=1-2(z-1). Hence
 (r^2-g^2)_+<=(2(z-1)-(1-r^2)+8V')_+<=(z-1)^2/(1-r^2)+8V', C_r<=(8+1/(1-r^2))V'<=(8+1/(1-r^2))aV_0/n^2.
 J_r: J_r>=E_mu(t-t^3/(rc_*)^2)_+ for any c_*<=c_0 (b>=1). Since c_0=e^{(p-a-delta)/n} and p>=Delta, and since (0.1) gives Delta/a>d_Q whenever Phi_Q(d_Q)<1, and a-Delta<=(n/2)log(16/15):
      c_*:=exp{max(-(1-d_Q)P/n,-(1/2)log(16/15))-delta_+/n}.   This uses only (0.1), not a bound to be proved.
 The function t-t^3/(rc_*)^2 is concave, so on a radial cell its chord is a lower bound of its positive part. With the cell coordinates (10):
      Delta/a<=y,    Delta/a<=y-(n/2)sum_E[y_EF(l)+(m_E-y_E)F(h)]+(V_0/(2n))(8+1/(1-r^2)),  F=t-t^3/(rc_*)^2,  r=.70,.75,.80,.84,.87,.90,.92,.94,.95,.96,.97,.98,    (3.2)
 the sum over cells with l<rc_* and useful chord (omitted cells contribute >=0). y=p/a here because p/a<1.6.

3.4 Sharper necessary condition [O], used for n<90. For w, H, F as in (1.1), real k and 0<=c<1 put t=x-1 and
      Q_{w,k,c}(x)=2(H^2-(H-kt)^2/(1+ct))-F/x.      Then E tr Q_{w,k,c}(tau)<=0.                                                                         (3.3)
 [W_1:=Id+c(tau-Id) is positive definite and E W_1=Id, E(tau-Id)=0. For Z:=H(tau)-k(tau-Id) (it commutes with W_1) the matrix (Z^2W_1^{-1},Z;Z,W_1) is >=0, so its mean is >=0 and
 E Z^2W_1^{-1}>=(E Z)(E W_1)^{-1}(E Z)=(E H(tau))^2. Take traces: |E H(tau)|^2<=E tr[(H-kt)^2/(1+ct)](tau), and insert this in (1.1). This is the device of l. 1366-1372.]
 Suppose that numbers alpha,beta,b_j>=0, real gam and weights (w_j,k_j,c_j) satisfy for all x>0
      alpha(t-log x)+beta+gam t+sum_jb_jQ_{w_j,k_j,c_j}(x)>=t^2.                                                                                      (3.4)
 Apply this to the eigenvalues of tau and take E tr: as E tr(tau-Id)=0 and E tr(tau-Id-log tau)=Delta,  V<=alpha Delta+beta n.
 L6 proves (3.4) for four lines with explicit piecewise linear weights (data/vlines.json):  (alpha,beta)=(2.248888,.01164), (1.4593433,.049138), (1.1307598,.074723), (.6137284,.12409).
 With g(eps):=min{2.895eps, 1/5, alpha_ieps+beta_i (i=1..4)}, V/n<=g(Delta/n), the computation of 3.1 gives a<=Delta+(n/2)log(1+g(Delta/n)/3). Divide by a. For an affine function
 (1/a)log(1+(alpha au/n+beta)/3) decreases in a, because log(1+s)>=s/(1+s); a minimum of decreasing functions decreases. So for every Q with 0<Q<=a
      1<=Phi_Q(Delta/a),    Phi_Q(u):=u+(n/(2Q))log(1+g(Qu/n)/3),      Phi_0(u)=593u/400.                                                             (0.1+)
 Phi_Q increases in u, and it is <= the function in (0.1). For Q about .09n the threshold u_* rises from .681 to .74.
3.5 Slices in p/a [O], used for n<90 (steps "pl"). Let p/a<=u<1.6 be proved for all solutions with a in [Q,P], and let 0<y_1<u. For the solutions with y_1<=y=p/a<=u
      log c_0=(p-a-delta)/n>=((y_1-1)a'-delta_+)/n,   a'=P if y_1<1, a'=Q if y_1>=1.    Let c_* be the exponential of the right side.                  (3.5)
 With this c_* (larger than the one of 3.3) the rows (3.2) hold, now for r=.75,.84,.90,.93,.95,.96,.97,.975,.98,.985,.99,.993,.996. Maximise Delta/a under all constraints, these rows and
 y_1<=y<=u. If the bound b satisfies Phi_Q(b)<1, then by (0.1+) there is no solution in the slice, i.e. p/a<=y_1 for all solutions with a in [Q,P]. If Phi_Q(y_1)<1, the interval is excluded.
 The gain Delta/a<=p/a-gain is large for large a: there the extremal measures mu have short rays, t<c_0.

3.6 Rows with r near 1 [O], used for n<80 in the intervals that start with the marker "g2" (caps.gain_rows). In (3.1) every r>0 is allowed: <max(g^2,r^2)>=1+C_r because <g^2>=1. Put V'=<(z-1)^2>=aV_0/n^2, e=1-r^2.
 g^2=z^{-2}/m with 1<=m=<z^{-2}><=1+8V' and z^{-2}>=1-2(z-1). For 1/2<=z<=3/2 this gives g^2>=(1-2(z-1))(1-8V')>=1-2(z-1)-16V'; for z>3/2 the number 1-2(z-1) is negative and g^2>=1-2(z-1).
 So 1-g^2<=2(z-1)+16V' everywhere. As w_+<=(w+kap)^2/(4kap) for every kap>0, and <z-1>=0,
      C_r=<(1-g^2-e)_+><=[4V'+(kap-e+16V')^2]/(4kap)<=[(4+32|kap-e|+256V'_m)V'+(kap-e)^2]/(4kap),      V'<=V'_m:=PV_max/n^2.                             (3.6)
 With this in (3.1) the rows (3.2) become
      Delta/a<=y-(n/2)sum_E[y_EF(l)+(m_E-y_E)F(h)]+(4+32|kap-e|+256V'_m)V_0/(8kap n)+n(kap-e)^2zeta/(8kap),     F=t-t^3/(rc_*)^2,                         (3.7)
 used for r=.990,.995,1,1.004,1.008,1.012 and kap about (4PV/n^2+e^2)^{1/2}, V=.02,.03,.042. For V_0 about .03 they are better than (3.2) by about .02, because (3.2) loses V'/(1-r^2) and the rays with rc_0<t<c_0.

====================================================================================================================================================
## 4. Parity constants      [C l. 2692-2737, the numerator at l. 2725 and l. 2734 is wrong; slices.parity]

4.1 The tilted law. gamma_0=3.3, gamma=gamma_0/n, Omega=exp(gamma_0(1-Q)/2), E_Omega phi=E[Omega phi]/E Omega: uniform-times-Gaussian on the convex body sqrt(n+2)K. The maximum of
 R^3Omega is C_0:=e^{(gamma_0-3)/2}(3/gamma_0)^{3/2}, so E Omega YY^T<=C_0E R^{-3}YY^T=C_0b_*Id. For R>=.61 Omega>=R^{-1}+1.15(1-Q) (L2(e)); the part R<.61 contributes at most
 1.8(n/(n-1))(.61)^{n-1}/L^n<10^{-7} (asserted in the program); EQ=1. So E Omega>=b_*-10^{-7}, and with b_1:=C_0(1+2^{-20}) (=1.00707...)
      E_Omega YY^T<=b_1Id,       b_*/E Omega<=b_1.                                                                                                  (4.1)
4.2 Neumann problem. For centred g with E_Omega g^2=1 let u solve -(Delta-gamma y.grad)u=g with Neumann condition; V=grad u, s=E_Omega|V|^2. Integration by parts and the weighted Reilly
 formula on a convex domain: 1=E_Omega grad g.V,  E_Omega|grad V|^2<=1-gamma s. (Smooth convex approximation of the domain, fixed test functions.) The best constant in the Poincare
 inequality E_Omega g^2<=kE_Omega|grad g|^2 for a class of g (even or odd) is sup s over that class. Let k be the constant for EVEN functions, H:=k/(1+gamma k).
4.3 Odd functions. If g is odd, V is even and E_Omega V=E_Omega gY has norm^2 <=b_1; so s<=b_1+k(1-gamma s), s<=(b_1+k)/(1+gamma k).
4.4 Odd fields. Let W be an odd tensor field, x=E_Omega|W|^2, q=E_Omega|grad W|^2, z_1=|E_Omega WY^T|^2. Solve componentwise with source W, solution U, t_1=E_Omega|grad U|^2. The mean of grad U is
 E_Omega WY^T, so t_1-z_1<=k(x-gamma t_1), i.e. t_1<=Hx+z_1/(1+gamma k).
   If E_Omega grad W=0: x=E grad W.(grad U-E grad U), x^2<=q(t_1-z_1)<=qH(x-gamma z_1); hence x<=qH and x^2<=qHx-gamma z_1x, i.e.  x<=Hq-gamma z_1.                    (4.2)
   In general: x^2<=qt_1<=q(Hx+z_1/(1+gamma k)); if x>Hq then q/x<1/H and  x<=Hq+z_1/k; if x<=Hq this is trivial.                                                   (4.3)
 Only t_1-z_1<=k(x-gamma t_1) was used, so (4.2), (4.3) hold with every larger number in place of k.
4.5 Even functions. Let g be even, E_Omega g^2=1; V is odd. Put D=E_Omega grad V (symmetric). If D=0, (4.2) gives s<=H(1-gamma s). Otherwise put sigma^2=E_Omega|DY|^2, sigma p_1=E_Omega V.DY,
 lam=sigma^2/|D|^2<=b_1. By parts 2sigma p_1=E_Omega gY^TDY, and F1 for the tilted law gives (2sigma p_1)^2<=8b_1sigma^2, p_1^2<=2b_1. Apply (4.2) to V-DY:
 E|grad V-D|^2<=1-gamma s-|D|^2, and |E(V-DY)Y^T|^2>=<E(V-DY)Y^T,D>^2/|D|^2=lam(p_1-sigma)^2. Hence
      s<=H(1-gamma s)+2sigma p_1-(1+H/lam)sigma^2-gamma lam(p_1-sigma)^2.
 The maximum over sigma of the last three terms: with g=gamma lam it is p_1^2[(1+g)^2-g(1+H/lam+g)]/(1+H/lam+g)=p_1^2(1+gamma lam-gamma H)/(1+H/lam+gamma lam).          (4.4)
 [The paper has 1-gamma H in the numerator, l. 2734: the term gamma lam is missing. E.g. H=0: the maximum of 2sp-s^2-g(p-s)^2 is p^2, not p^2/(1+g).]
 As a function of lam the fraction increases: the numerator of its derivative is gamma H/lam+(1-gamma H+gamma lam)H/lam^2+gamma^2H>0 (gamma H<1). So take lam=b_1, p_1^2=2b_1. If H>=b_1:
      2b_1^2(1+gamma b_1-gamma H)/(b_1+H+gamma b_1^2)<=2(b_1^2+gamma b_1-gamma H)/(b_1+H+gamma),
 because (b_1^2+gamma b_1-gamma H)-b_1^2(1+gamma b_1-gamma H)=gamma(b_1^2-1)(H-b_1)>=0 and b_1>=1. The supremum of s over even g is k, and k-H(1-gamma k)=2gamma k^2/(1+gamma k). Therefore
      gamma k^2/(1+gamma k)<=(b_1^2+gamma b_1-gamma H)/(b_1+H+gamma).                                                                             (4.5)
 The left side increases and the right side decreases in k. So if a number K_e violates (4.5) strictly and K_e/(1+gamma K_e)>b_1, then k<K_e. (If H<b_1 for the true k, then k<K_e as well,
 since H increases with k.) The program finds K_e by bisection and asserts the violation in ball arithmetic.
 K_o:=(K_e+b_1)/(1+gamma K_e) bounds the constant for odd functions, H_e:=K_e/(1+gamma K_e) is the constant to be used in (4.2), (4.3).
 Effect of the correction: K_e grows by 1.5% at n=90 and 1.1% at n=123.

====================================================================================================================================================
## 5. Slices      [P l. 2739-2800, 3163-3177 with own weights; slices.py]

5.1 The basic inequality. Let W(X)=sum_ic_iPi_i[X^{j_i}] with trace-free symmetric Pi_i (free slots allowed) and exponents j_i of one parity, different from each other; W'=sum c_ij_iPi_i[X^{j_i}],
 G=sum c_ij_iPi_i[X^{j_i-1}] (one more free slot). Put w=(3.3R-1/R)/2 and K=K_e for even exponents, K=K_o for odd ones. Let l>L and let u(R)>=0 be a Lipschitz function with
      u=1 for R<=l,   u<=R/l for R>=l,    u^2-(K/n)(u'+wu)^2>=beta:=1-KB/n  on [1/3,R_max].                                                       (5.1)
 Apply the Poincare inequality of the tilted law to u(R)(W-D)/(R Omega)^{1/2}, D constant such that the mean is zero (D=0 for odd exponents). The factor b_*/E Omega cancels. The radial derivative
 of u(R Omega)^{-1/2} with respect to R is (R Omega)^{-1/2}(u'+wu), and |Y|=sqrt(n)R gives the factor 1/n; the tangential part of grad W is R^{-1}(G minus its normal part). So
      E_*{[u^2-(K/n)(u'+wu)^2]|W-D|^2}<=KE_*{u^2R^{-2}(|G|^2-|W'|^2/n)}.
 On the right u^2/R^2<=l^{-2}+(R^{-2}-l^{-2})_+. In the second part replace the law of Y by its density bound (whole ball, factor (n/(n+2))^{n/2}/L^n): with o=n log(l/L) it is at most
 (n/(n+2))^{n/2}(2ne^o/((n-1)(n-3)l^3))<|G|^2-|W'|^2/n>, where <.> is the spherical mean; terms of different degree are orthogonal, and for a unit Pi of any order
      <j^2|Pi[X^{j-1}]|^2-j^2|Pi[X^j]|^2/n>=j^2q_j,   q_j=(j-1)!((n+j-2)/(n+2j-2))prod_{s=0}^{j-2}(1+2s/n)^{-1}.
 On the left, for R<1/3 (there u=1, w^2<=1/(4R^2), beta<=1) the bracket minus beta is >=-K/(4nR^2); |W-D|^2<=4n^j|Pi|^2; E_*R^{-2}1_{R<1/3}<=(n/(n-3))3^{-(n-3)}L^{-n}: the loss is <=40n^{12}/(3^{n-3}L^n)<10^{-6} per unit tensor
 (asserted for n>=90). For n<90 the exact form is kept: the loss is <=z_0n^j, z_0=(K/n)(n/(n+2))^{n/2}n/((n-3)3^{n-3}L^n), which is added to the numerator of (5.4), and 3z_0n^8<10^{-7} is asserted for (5.2); for a sum of at most three terms it is charged as 10^{-5}c_i^2|Pi_i|^2. Since E_*phi(X)=E_mu phi(X) and E_*|W-D|^2>=E_mu|W|^2-|E_mu W|^2:
      beta(E_mu|W|^2-|E_mu W|^2)<=(K/l^2)E_mu(|G|^2-|W'|^2/n)+sum_ic_i^2|Pi_i|^2[(Kj_i^2/l^2)(n/(n+2))^{n/2}(2ne^o/((n-1)(n-3)l))q_{j_i}+10^{-5}],                       (5.2)
 where |E_mu W|^2 is dropped (it is not needed) for odd exponents.
5.2 The weight u [O]. With kap=K/n, (5.1) reads |u'+wu|<=((u^2-1)/kap+B)^{1/2}. We take u=1 on [1/3,l] and then a piecewise linear function with (nearly) the largest admissible slope; B is
 found by bisection. Proof on each linear piece [R_0,R_1] with slope s: w>0 increases, u is monotone, so (s+wu)^2<=max((s+w(R_1)u_max)^2,(s+w(R_0)u_min)^2), compared with
 (u_min^2-1)/kap+B; on [1/3,l]: w^2<=max(w(1/3)^2,w(l)^2)<=B. (The paper's weight is 1+.6(R-A)_+^2 with B=2.35+13(A-1); here B is between .9 and 2.1. This gain is larger than the loss from the
 correction in Section 4.) l runs over multiples of 1/250, R_max is rounded up to a multiple of 1/20.
5.3 Projected version for odd exponents [P l. 2794-2800]. By (4.3), (5.2) holds with K=H_e and the additional term (b_1/K_e)|E_mu(omega W)X^T|^2 on the right, where omega=u(R)R^{3/2}exp(.825(1-Q)):
 indeed E_Omega[u(R Omega)^{-1/2}WY^T]=(b_*/E Omega)E_*[u(R Omega)^{1/2}RWX^T], and one factor b_*/E Omega cancels, the other is <=b_1. For th>0
      |E_*(omega W)X^T|^2<=(1+th)|E_mu WX^T|^2+(1+1/th)D_WE_mu|W|^2,    D_W>=sup_{|e|=1}E_*(1-omega)^2X_e^2.                                      (5.3)
 (Cauchy for matrices: |E_*(1-omega)WX^T|^2<=|E_*(1-omega)^2XX^T|_opE_*|W|^2.) Here u=1 up to l_0=max(1,l). Bound of D_W: for .6<=c<l_0 let b_c=sup_{R>=c}(1-omega)^2R^{-3}|1-Q|^{-4/3}. By Hoelder
 and E Y_e^6<=720(alpha/2)^3 the part R>=c is <=b_c(720VQ^2)^{1/3}alpha/2; for R<c, (1-omega)^2<=1 and the density bound gives (n/(n+2))^{n/2}(c/L)^nn/((n-1)c). The best c on a grid is used; b_c is
 computed on the actual u by intervals, near R=1 with the mean value theorem. The program uses th=.3 and th=1.
5.4 Scalar bounds. For k in {4,5,6,8,10,12} let A_j=A_j^{(k)} be a bound of E_mu|Pi[X^j]|^2 over all unit symmetric trace-free Pi of order k (k-j free slots). A_0=A_1=1; A_2 from 2.3(c), and
 A_2<=2n/(n+2)+|T_4| (remove the traces). For j>=3, |Pi[X^j]|^2<=n|Pi[X^{j-1}]|^2, and (5.2) with one term gives
      A_j=min{nA_{j-1}, [beta m_j+g(A_{j-1}+err_j)+10^{-6} (n<90: +z_0n^j)]/(beta+g/n)},   g=Kj^2/l^2,  err_j=(n/(n+2))^{n/2}(2ne^o/((n-1)(n-3)l))q_j,                                (5.4)
 with m_j=0 for odd j, and for even j any bound of |E_mu Pi[X^j]|^2=|Pi:_jT_j|^2: m_j=nA_{j-1}, or, since |Pi:_jT_j| is the largest value of <Pi,Sym(T_jxR')> over the unit symmetric tensors R' of order k-j,
      m_j<=|Sym(T_jxR')|^2<=sum_{i=0}^{min(j,k-j)}C(j,i)C(k-j,i)/C(k,j)|T_j|^2_{i|j-i}.                                                            (5.5)
 [Average over the C(k,j) placements of the slots of T_j; when i slots are exchanged the term is an inner product of two contractions T_j:_iR', each of norm <=|T_j|_{i|j-i}, the operator norm of T_j
 as a map from i-tensors to (j-i)-tensors; i=0 gives |T_j|^2.]  l is chosen as the best multiple of 1/250 near a start value.
5.5 Operator norms [P l. 3217-3222, with explicit constants]. Test with symmetric trace-free tensors (enough, as T_j is symmetric and trace-free), use Cauchy on the raw moment, and subtract the pairings
 in E X^{(4)}=T_4+(n/(n+2))sum_3delta delta, E X^{(6)}=T_6+cc sum_15delta T_4+c' sum_15delta delta delta, cc=n/(n+8), c'<=1:
      T_4: |T_4|_{1|3}<=A_3^{1/2};  as a 2|2 form on traceless symmetric matrices its spectrum lies in [-2n/(n+2),A_2-2n/(n+2)], hence in [-2,q], q:=max(2,A_2-2n/(n+2)).
      T_6: |T_6|_{1|5}<=(A_5^{(5)})^{1/2}+5cc|T_4|;   |T_6|_{2|4}<=(A_2A_4)^{1/2}+8cc A_3^{1/2};   as a 3|3 form on trace-free symmetric 3-tensors it lies in [-6-9cc q,A_3+18cc].
 (Only pairings between the two groups survive: 5, 8, 9 of the first kind; for 3|3 there are 3!=6 full pairings.)  T_j, any j: <=|T_j|<=(Pe_j^+)^{1/2}.
5.6 |T_4| from F4 [P l. 3279-3289]. For the auxiliary law of 2.3(c) with covariance Sigma=E_mu w_2XX^T/U<=Id/U_- : |STF of its fourth moment|<=|Sigma|_op^2(28.223n)^{1/2}+3|Sigma_0|^2, Sigma_0 = traceless part,
 |Sigma_0|^2<=A_2E_mu(1-w_2)^2/U^2. (The three products Sigma Sigma enter only through Sigma_0 Sigma_0.) Hence
      |STF E_mu w_4X^{(4)}|<=c_4:=(n(n+1)/((n+2)(n+3)))((28.223n)^{1/2}+3A_2E_2)/U_-,  E_2>=E_mu(1-w_2)^2.                                          (5.6)
 Pairing with T_4/|T_4|:  |T_4|<=c_4+(E_mu(1-w_4)^2A_4)^{1/2}. Here E_mu(1-w_j)^2<=m_0+V_t sup_{[.75,t_max]}(1-w_j)^2/V, the supremum by intervals (mean value theorem near t=1).
5.7 Order of the computation. Start with A_j=n^{j-1}, then six passes: for each k the A_j in increasing order, then e_k^+ of Section 6, then |T_4|. Every value is a minimum of proved bounds.

5.8 A second fourth-cumulant inequality [O], used for n<=83. Take the gauge (1-th)|.|_K+th|.| with th=5/(n+4) and U_j=t^{j+1}(1+th(t-1))^{-n-j}; now U_4<=1 has its maximum at t=1. As in 2.3(c) its
 exponential law divided by sqrt(n+1) has covariance Sigma'=E_mu U_2XX^T/U and fourth moment E_mu U_4X^{(4)}/(b_4U), U=E_mu U_0, b_4=n(n+1)/((n+2)(n+3)). Write E_mu U_2XX^T=om(Id+E), om=E_mu U_2,
 tr E=0 (trace: |X|^2=n), Id+E>=0. Let kappa be the fourth cumulant tensor of the whitened law, |kappa|<=k_4:=(28.223n)^{1/2} (F4). The fourth moment is (Sigma'^{1/2})^{(x)4}kappa+3Sym(Sigma'(x)Sigma'), so
      <T_4,E_mu U_4X^{(4)}>=b_4(om^2/U)<((Id+E)^{1/2})^{(x)4}T_4,kappa>+3b_4(om^2/U)<T_4:E,E>        (T_4 is trace-free, hence only E(x)E survives in the second term).        (5.7)
 (i) |((Id+E)^{1/2})^{(x)4}T_4|^2=<(Id+E)^{(x)4}T_4,T_4><=Tr[(Id+E)^4Gm], Gm:=T_4:_3T_4 (matrix, tr Gm=|T_4|^2): the four factors commute and are >=0, use xyzw<=(x^4+y^4+z^4+w^4)/4 and the symmetry of T_4.
     With ep=|E|, |Gm|_op=|T_4|^2_{1|3}<=A_3 and Gm_0=traceless part:  Tr[(Id+E)^4Gm]<=|T_4|^2+4ep|Gm_0|+A_3(6ep^2+4ep^3+ep^4), and 4ep|Gm_0|<=2th_1ep^2+(2/th_1)(|Gm|^2-|T_4|^4/n) for every th_1>0.
 (ii) -2ep^2<=<T_4:E,E><=q ep^2 (5.5).     (iii) ep^2<=A_2E_mu(U_2-1)^2/om^2 (test with traceless P, E_mu P[X^2]=0).
 (iv) Bounds of om and om^2/U: let Ub_j=U_j-1-U_j'(1)(t^3-t)/2, so E_mu U_j=1+E_mu Ub_j. By L7 Ub_0>=0 and 0<=Ub_2<=Ub_0/2 for .67<=t<=3.2, Ub_0<=6.6V for .75<=t<=3.2, Ub_0<=2 on [.67,.75], and |Ub_0|<=20,
     |Ub_2|<=3 below .67, where mu has mass <10^{-6} (asserted). So om>=.999, and with x=6.6V_t+2m_0:  om^2/U<=(1+x/2)^2/(1+x)(1+10^{-4})=(1+x^2/(4(1+x)))(1+10^{-4})=:cb.

====================================================================================================================================================
## 6. Heat flow      [P l. 2832-2872, 3172-3177; slices.Heat]

 f_s=e^{s Delta}f on the sphere, x=e^{-2ns}, E_{f_s}phi=<f_sphi>. Then E_{f_s}T_j[X^j]=x^{rho_j}|T_j|^2, and f_s has no part of degree two. For a unit trace-free P of order k and
 y_i=E_{f_s}|P[X^i]|^2 (homogeneous harmonic components, product rule): xy_i'=mu_iy_i-i^2y_{i-1}, mu_i=i+2i(i-1)/n. So for h=k-1
      y_h(x)=sum_{i<=h}y_i(1)(prod_{j=i+1}^hj^2)sum_{j=i}^hx^{mu_j}/prod_{i<=m<=h,m!=j}(mu_m-mu_j),    all coefficients >=0 (iterated integrals).
 The vector field T_k[X^{k-1}] satisfies E_{f_s}grad log f_s.T_k[X^{k-1}]/sqrt n=(1+(k-2)/n)x^{rho_k}|T_k|^2 (integration by parts). Entropy: 2H_f=int_0^1E_{f_s}(|grad log f_s|^2/n)dx/x. Cauchy with
 P=T_k/|T_k| gives 2H_f>=(1+(k-2)/n)^2|T_k|^2int_0^1dx/D(x), D(x)=x^{-h-k(k-2)/n}y_h(x)<=sum_iC_{hi}(x)A_i^{(k)}. Hence
      e_k<=e_k^+H_f/a<=e_k^+,     e_k^+=2/((1+(k-2)/n)^2 int_0^1dx/D).                                                                               (6.1)
 On a mesh of 256 cells (the first one dropped) C_{hi} is bounded by (power x^{mu_i-h-k(k-2)/n} at its worse end) times (remaining factor, which increases with -log x, at the left end).

====================================================================================================================================================
## 7. Tails      [P l. 2893-3003, 3328-3340 with own kernels; tail.py, kernels.py]

7.1 Operator majorant. Let B_k=Delta^2R^2 restricted to the degrees >=k, so sum_{j>=k}w_j=<f,B_kf>/a. R^2 has the kernel gamma'(1-t^2)^{-1/2}=gamma'sum c_jt^j, t=|theta.theta'|, c_j=2^{-j}C(j,j/2) (j even),
 gamma'<1. As Delta t^j=j(j-1)t^{j-2}-l_jt^j and c_{j+2}=c_j(j+1)/(j+2), the coefficient of t^j in the kernel of Delta^2R^2 is gamma'c_j{(1-(n-4)j)^2-2(n-4)(j+1)^2}, and the brace lies in
 [0,(n-4)(n-6)j^2] for j>=8. The powers t^j are positive semidefinite kernels of degrees <=j. Put w'_j=j^2c_j, s=t^2, F_k(s)=s^{k/2}(1-3s/4)(1-s)^{-5/2}. By L1, w'_{k+2i}/w'_k<=[s^i](1-3s/4)(1-s)^{-5/2} for
 all i>=0. So, as operators, B_k<=C_kF_k restricted to degrees >=k, C_k=(n-4)(n-6)w'_k. If p(s)=sum_{i<k/2}p_is^i is such that the multipliers of F_k+p in the degrees 0,2,...,k-2 are >=0, then B_k<=C_k(F_k+p).
 By Schur's test with the weight f^{1/2}
      |f^{1/2}B_kf^{1/2}|_op<=T_k:=C_k sup_e E_mu|F_k+p|(X_e^2/n).                                                                                  (7.1)
 L1 in detail. a_i=w'_{k+2i}/w'_k, b_i=[s^i](...)=((3/2)_i/i!)(1+i/6). With j=k+2i the quotient (b_{i+1}/b_i)/(a_{i+1}/a_i) is >1 exactly if
      N(i)=(2i+3)(i+7)j^2-(j+2)(j+1)(2i+2)(i+6)=(6k-52)i^2+(3k^2-6k-100)i+(9k^2-36k-24)>0.
   k=10: N=8i^2+140i+516;  k=12: 20i^2+260i+840;  k=14: 32i^2+404i+1236: positive for all i>=0, so a_i/b_i decreases from a_0/b_0=1.
   k=8: N=-4i^2+44i+264, positive for i<=15 and negative for i>=16: a_i/b_i decreases for i<=16 and then increases to its limit 12/w'_8=.6857<1. So a_i<=b_i for all i, without a finite check.
 Choice of p [O]. data/kernels.json contains for each n, k several (m,p,lam_0,lam_1) with
      |F_k+p|<=F_k[1-(1-s)^m]^3+lam_0+lam_1s  on [0,1).                                                                                             (7.2)
 They were found by linear programming; the checker proves (kernels.verify): the multipliers of degrees <k are >=0 (exact rationals: the series of F_k truncated after 40 terms is a lower bound), and
 (7.2): both sides times (1-s)^{5/2} are polynomials in v=(1-s)^{1/2} with rational coefficients; no root in (0,1], certified root isolation. As E_mu X_e^2/n=1/n the last two terms contribute lam_0+lam_1/n.
 For n<90 one kernel per (n,k) is stored. For n>=90 p=0 is also used, and for k=10, n<=126 the paper's kernel (l. 2908-2929, L4; positive definite functions on S^{125} are positive definite on smaller spheres).
7.2 Row integral. Fix e; q=|Y_e|/sqrt n, h^2=R^2-q^2, y=q^2/h^2, so s=y/(1+y), 1-s=1/(1+y). By (2.3) and b_*>=1, E_mu F_k[...]^3<=E h^{-1}g(y) with
      g(y)=y^{k/2}(1+y/4)(1+y)^{1-k/2}[1-(1+y)^{-m}]^3   (last factor absent for p=0).   g is increasing and convex for 0<=y<=32 (tail.convex_ok), and only y<=J_0^2/l^2<32 is used (asserted).
 Let Omega=exp(g_0(1-Q)/2), J_0=R_max rounded up. All R are <=J_0. For n>=90 g_0=3. For n<90 (J_0 is larger) g_0 is the first of the numbers 3, 2.8, 2.6, 2.4, 2.2, 2 for which the condition in (i) holds.
 The formulas are written for general g_0; for g_0=3 the numbers are those of the paper.
  (i) h>=l, l<=1. Along fixed q the function h^{-1}g(q^2/h^2)/Omega at h is at most its value at l: with x=h^2-l^2, y(log g)'>=1+(k/2-1)/(1+y) and 1+y=R^2/h^2, integration of the logarithmic
      derivative gives the sufficient condition 3log(1+x/l^2)-(k-2)log(1-x/J_0^2)>=g_0x on [0,J_0^2-l^2]; l=1 is the worst case; proved for the actual J_0 (tail.mono_ok; the derivative
      argument of l. 2966-2971 is not enough for k=8).  So h^{-1}g<=Omega e^{g_0q^2/2}B_l(q^2), B_l(s)=l^{-1}e^{g_0(l^2-1)/2}g(s/l^2).
  (ii) h<l. g(Ny)<=N^{k/2+3}g(y) for N>=1 (N^{k/2} without the cubic factor: y(log g)'<=k/2; and 1-(1+y)^{-m} is concave), hence h^{-1}g(q^2/h^2)<=l^{-1}g(q^2/l^2)(l/h)^{bb}, bb=k+7 (k+1). The part l^{-1}g(q^2/l^2) is covered by (i); the excess, integrated
      with the density bound 2(n-1)(kappa_{n-1}/kappa_n)(n/(n+2))^{n/2}h^{n-2}/L^n of (q,h), is at most const g(q^2/l^2)l^{n-2}[1/(n-1-bb)-1/(n-1)]dq/L^n.
  (iii) Strips x_{i-1}<=q<=x_i, i<=230, with l_i=L exp(-min(15x_i,28)/n)<=1. The function of s=q^2 equal to B_{l_i} on the i-th strip is <= a piecewise linear increasing convex function B^(s) through its (larger)
      node values v_i: slopes b_j=max(b_{j-1},(v_{j+1}-v_j)/(x_{j+1}^2-x_j^2)).
  (iv) In the tilted law the density of |Y_e| divided by e^{-g_0x^2/(2n)} is log-concave (Prekopa) and E_Omega Y_e^2<=b_1(g_0):=e^{(g_0-3)/2}(3/g_0)^{3/2}(1+10^{-5}): as in 4.1, now with
      Omega>=1/R+((g_0-1)/2)(1-R^2) for R>=.61 (L2(e) for g_0=3, tail.omega_ok otherwise) and the part R<.61 <10^{-7} (asserted). Compare with the density
      ~e^{-tx-g_0x^2/(2n)} on x>0 whose second moment is >=b_1(g_0): the difference has signs (-,+,-) or (+,-); subtract the secant in x^2 at the crossings. So the comparison law gives larger means to all
      increasing convex functions of x^2. With E Omega<=1+2VQ (L2(f); the function (e^{av}-1-av)/v^2 increases in a), lam=t sqrt n and a lower bound B_* of the normalising integral
        E h^{-1}g<=((1+2VQ)/(tB_*))[v_0+sum_j(b_j-b_{j-1})e^{-lam x_j}(2x_j/lam+2/lam^2)]+(excess of (ii)).
7.3 The three tail inequalities. omega_k=(l_kr_k)^2 is the largest multiplier of B_k. For k in {8,10,12,14}:
  (T1) sum_{j>=k}w_j<=T_k/a.
  (T2) sum_{j>=k}w_j<=(H_f/a)[dT_k+(u-e^id)omega_k]/u^2, u=psi(e^i-1), d=-psi'(e^i-1), psi(x)=int_0^1(1-v)/(1+vx)dv: H_f=<(f-1)^2psi(f-1)>, 1/psi is concave (weighted harmonic mean of affine functions),
       1/psi(f-1)<=[u+d(f-e^i)]/u^2, Cauchy for <(f-1)B_k^{1/2}g>. Used when u-e^id>=0.
  (T3) for eta>0, q_eta=(1+eta L^n/t^{n-1})^{-1}: sum_{j>=k}w_j<=(T_k+eta omega_k)E_mu q_eta/a: Cauchy <fB_k^{1/2}g>^2<=<fq_eta><(f/q_eta)(B_k^{1/2}g)^2>, and f/q_eta=f+eta L^n/I<=f+eta.
 For j>=14 this gives also e_j<=(bound of the tail k=14)/(w_j/e_j).

====================================================================================================================================================
## 8. Coordinates and exact algebra      [P l. 3180-3222, blocks of 8.4 in our form; algebra.py, model.py]

8.1 Coordinates. All contractions of the T_j are divided by a once: e_4,...,e_12, w_14; triple contractions <T_i,T_j:T_l>/a (the degrees determine the graph: the number of common slots of T_i,T_j is (i+j-l)/2);
 contractions of four tensors with degrees in {4,6,8}, one coordinate for each isomorphism class of loopless multigraphs on four vertices with these degrees (loops vanish by trace-freeness). Further
 coordinates: F_0..F_4 (9.2), the radial variables (10), t_0,s_0,v (11), y=min(2,p/a), u_+ (13), Delta/a (3).
 Bounds: |triple|<=(Pe_ie_je_l)^{1/2}, |quadruple|<=P(e_ie_je_le_m)^{1/2} with the upper bounds of the e_j (Cauchy over the edges; a<=P).
8.2 Moments along the heat flow. D_{ijk}(x)=a^{-1}E_{f_s}<T_i[X^{i-k}],T_j[X^{j-k}]> (k common free slots). With u=i-k, v=j-k the product rule gives xD_{ijk}'=rho_{u+v}D_{ijk}-uvD_{ij,k+1}; so
      D_{ijk}=sum_mO_{ijk,m}x^{rho_m},   O_{ijk,m}=uvO_{ij,k+1,m}/(rho_{u+v}-rho_m) (m<u+v),   O_{ijk,u+v}=<T_{u+v},T_i:_kT_j>/a   (0 if u+v=2, e_idelta_ij if u+v=0).
 (The top coefficient is the pairing of the highest harmonic part of the product with E_mu.) All D_{ijk} are linear in the coordinates, with rational coefficients.
8.3 Traces of Hessians. D_j=grad^2z_j on theta^perp=(r_jd_j/(n^{j/2}(j-2)!))(Pi T_j[theta^{j-2}]Pi-T_j[theta^j]Pi/(j-1)), Pi=Id-theta theta^T. The averages <tr D_iD_j..> are linear combinations of the contractions: write T_j
 formally as u^{(j)} with u.u=0, x_i=u_i.theta, Pi u_i.Pi u_k=u_i.u_k-x_ix_k, tr Pi=n-1; the average of prod x_i^{p_i} is (1/d_m)sum over pairings without internal pairs (2m=sum p_i), and a class with multiplicities
 m_{ik} contains prod p_i!/prod m_{ik}! pairings. For two factors <tr D_iD_j>=delta_ij(1-(n-2)/l_j)l_j^2<z_j^2> (Bochner).  <tr Q'^2D_j>=0 for j larger than the degree of Q'^2 as a polynomial in theta (<=12).
8.4 Contraction blocks ("contr m= k="). Let m in {2,4,...,12}. For i<=j in {4,6,8}, i+j-2c=m, and a set A of i-c of the m free slots let G_A=T_i:_cT_j with the free slots of T_i in A. For 0<=k<=m/2 let
 w_k(A)=prod_{r<k}(1[slot 2r in A]-1[slot 2r+1 in A]) and Z_{ijc}=sum_Aw_k(A)G_A. The Gram matrix of the tensors Z_{ijc}, divided by a, is positive semidefinite, and its entries are linear in the quadruple coordinates
 (an overlap |A cap B| determines the graph). For k=0, m>=4 the tensor T_m is added (entries: triple contractions, e_m). For k=0, m=2, Q>0 the tensor Id is added: <Id,Z>=2e_i if i=j, 0 otherwise, <Id,Id>/a=n zeta.
 "contr m=0": the Gram matrix of the numbers 1,|T_4|^2,|T_6|^2,|T_8|^2 divided by a. (Different k give orthogonal types of the symmetric group; this is not needed: every block is a Gram matrix.)
8.5 Norm rows. "flat ijc": |T_i:_cT_j|^2<=|T_i|^2_{c|i-c}|T_j|^2 and the same with i,j exchanged (5.5). "spec4j": T_4^2<=(q-2)T_4+2q and -2<=T_4<=q as 2|2 forms, applied to the two-slot slices of T_j, j=4,6,8.
 "tri446", "tri666": -6-9cc q<=T_6<=A_3+18cc as 3|3 form, applied to the three-slot slices of T_4 and T_6.
8.6 Scalar rows. 0<=e_j<=e_j^+; e_j<=e_j^+sum_cF_c/2 (6.1); w_14>=0; (T1), (T2) for k=10,12,14 with H_f/a<=1 and with H_f/a=sum F_c/2; 1/P<=zeta<=1/Q, zeta=1/a.

====================================================================================================================================================
## 9. Matrix form of the slices and of the Fisher information      [P l. 3223-3237 with degree 8 and own details; model.build]

9.1 Slices at time zero. For fixed k the fields T_i[X^{i-k}], i in {4,6,8}, i-k>=1 (>=2 for even k), have exponents of one parity. (5.2) for all combinations sum_ic_iT_i[X^{i-k}] is the matrix inequality "slice k= l=":
   (K/l^2)[uvD_{ij,k+1}(1)-(uv/n)D_{ijk}(1)]-beta D_{ijk}(1)+beta M_{ijk}+delta_ije_i(error of (5.2))>=0,   u=i-k, v=j-k,
 M_{ijk}=<T_i:_{i-k}T_{i-k},T_j:_{j-k}T_{j-k}>/a, the Gram matrix of the means, for even k (zero if i-k=2 or j-k=2); absent for odd k. For odd k also the two projected versions ("p0.3","p1"): K=H_e, plus
   (b_1/K_e)[(1+th)N_{ijk}+(1+1/th)D_WD_{ijk}(1)],  N = Gram matrix of E_muT_i[X^{i-k}]X^T=T_i:_{i-k}T_{i-k+1}+((i-k)n/(n+2(i-k-1)))T_i:_{i-k-1}T_{i-k-1}  (second term only for i-k>=5),
 from E X^{(N)}=T_N+(n/(n+2N-4))sum delta T_{N-2}+(terms with two deltas), where only deltas joining the free slot to a contracted slot survive, and T_2=0; for i-k=1 the tensor is T_i itself (E_muXX^T=Id) and
 N_{ijk}=D_{ijk}(1). Up to three values of l per k.
 "bessel k=": D_{ijk}(1)-M_{ijk} (k even), D_{ijk}(1)-N_{ijk} (k odd) is >=0: variance, and projection onto linear functions, E_muXX^T=Id. "A(i-k) on T i": D_{iik}(1)<=A^{(i)}_{i-k}e_i.
9.2 Fisher information. S_s=grad log f_s/sqrt n, F_c=int_{I_c}E_{f_s}|S_s|^2dx/(ax), I_c=[(c/5)^2,((c+1)/5)^2], c=0..4. sum_cF_c=2H_f/a<=2 ("entropy").
 Fields V_{i,r}=x^{beta_i+r}T_i[X^{i-1}], i in {4,6,8}, r=0,1, with beta_i=i/2, 0 or 1-i/2 depending on the cell. <S_s,V_{i,r}>=(1+(i-2)/n)x^{rho_i+beta_i+r}ae_i (Section 6).
 S_s is orthogonal in L^2(f_s) to the normal fields g(X)X and to all linear fields BX (E_{f_s}div of its tangential part is tr B-E X^TBX=0, no degree two). So V_{i,r} may be replaced by its part orthogonal to both.
 Let P_N,P_L,P_I be the projections onto normal fields, linear fields and their common line RX. For tr B=0, |g|=1: <gX,BX><=(E(X^TBX)^2)^{1/2}, |gX|^2=n, |BX|=|B|, and
 E_{f_s}(X^TBX)^2<=(2n/(n+2)+(A_2-2n/(n+2))x^{rho_4})|B|^2 (degrees 0, 2, 4). So outside RX the cosine is <=c_h, c_h^2=(2n/(n+2)+(A_2-2n/(n+2))x_r^{rho_4})/n, x_r = right end of the cell, and the projection
 onto the sum of the spaces is >=P_I+(P_N+P_L-2P_I)/(1+c_h). The three projections give D_{ij0}(x)/n, <M_i(x),M_j(x)>/a with M_i(x)=x^{rho_i}T_i:_{i-1}T_i+((i-1)n/(n+2(i-2)))x^{rho_{i-2}}T_i:_{i-2}T_{i-2}
 (second term for i>=6), and |T_i|^2|T_j|^2x^{rho_i+rho_j}/(an). Integrating the Gram matrix of S_s and the six reduced fields over the cell against dx/(ax) gives the 7x7 block "fisher c": first row F_c and
 (1+(i-2)/n)e_iint x^{rho_i+beta_i+r-1}dx; the other entries int[D_{ij1}-D_{ij0}/(n(1+c_h))-<M_i,M_j>/(a(1+c_h))-(1-2/(1+c_h))|T_i|^2|T_j|^2x^{rho_i+rho_j}/(an)]x^{beta_i+beta_j+r+r'-1}dx.

====================================================================================================================================================
## 10. Radial cells (only for Q>0)      [P l. 3239-3277, 3333-3340; model.radial]

 zeta=1/a. The cells E=[l,h] have the end points .75,.79,.82,.84,.86,.88,.90,.92,.94,.955,.97,.98,.99,1,1.01,1.02,1.03,1.045,1.06,1.08,1.10,1.13,1.16,1.20,1.25,1.31,1.38,1.46,1.55,1.65,1.76,1.88,2,2.14,2.29
 (n<90: also 2.45,2.62,2.8,3,3.2; n<=81: additionally .89,.91,.93,.95,.96,1.04,1.05,1.07,1.09,1.115 instead of .955,1.045); cells above
 t_max are dropped, the last one contains t_max (asserted). m_E=mu(E)/a, y_E=a^{-1}int_E(h-t)/(h-l)dmu, eps=.75^{n-1}/L^n>=mu(t<.75).
 (R1) 0<=y_E<=m_E<=min(1,h^{n-1}/L^n)zeta;  (1-eps)zeta<=sum m_E<=zeta;  sum m_E(L/h)^{n-1}<=zeta/L (because 1>=sum sigma(E), dsigma=It^{1-n}dmu, I>=L^n).
 Chord rule: for a C^2 function F, int_EF dmu/a is >=y_EF(l)+(m_E-y_E)F(h)-m_E(h-l)^2sup_E(F'')_+/8 and <=y_EF(l)+(m_E-y_E)F(h)+m_E(h-l)^2sup_E(-F'')_+/8. It is used in the direction needed.
 (R2) 0<=sum_Eint_E(t^3-t)dmu/a<=eps zeta  ("balance": E_mu(t^3-t)=0 and -1<=t^3-t<=0 below .75).   (R3) sum_Eint_EV dmu/a<=V_tzeta  ("V budget").
 (R4) D(t)=(n-1)[(t^3-t)/2-log t]+(t+2)(t-1)^2/2 is convex and >=0. From a-H_f=log b-delta-(n-1)E_mu log t, log b>=1-1/b=E_mu(t+2)(t-1)^2/2, E_mu(t^3-t)=0:  E_muD+H_f<=a+delta. With D_E>=(tangent of D at three
      points of the cell, integrated: ("D tan")) and dl=delta/a:   sum_ED_E+sum_cF_c/2<=1+dl  ("entropy2"),   0<=dl<=delta_+zeta,   dl<=kappa A_2b^2(sum_Eint_E(t^3-1)^2dmu/a+eps zeta)  (2.3(d),(e)).
 (R5) "radial eta=": v=(1,w_4-1) with w_4 of 2.3(c), q=(T_4[theta^4],T_6[theta^6]), eta in {0,1,4}, q_eta as in (T3). The Gram matrix of q_eta^{1/2}v and q_eta^{-1/2}q in L^2(mu), divided by a, is >=0. Its blocks are
      replaced by upper bounds (diagonal blocks) or are coordinates:
      - vv: on a cell q_eta(t)<=q_eta(h); w_4 differs from its chord by <=de=sup|w_4''|(h-l)^2/8; with B_2=max(|v(l)|,|v(h)|)+de the error matrix is <=diag(de/s,de s+2B_2de), s=max(B_2,.05); the outer product of
        the chord is <=the chord of the outer products. So the cell contributes q_eta(h)[y_Ev(l)v(l)^T+(m_E-y_E)v(h)v(h)^T+m_Ediag(..)]. Below .75: |v_i|<=1, contribution <=2eps zeta/(1+eta/eps)Id.
      - vq: E_muT_j[theta^j]/a=e_jn^{-j/2}; the entries E_mu(w_4-1)T_j[theta^j]/a are two new coordinates u_4,u_6, |u_j|<=3n^{-j/2}(A_j^{(j)}e_j/Q)^{1/2} (|w_4-1|<=1).
      - qq: dmu/q_eta=dmu+eta(L^n/I)dsigma<=dmu+eta dsigma: D_{ij0}(1)n^{-(i+j)/2}+eta delta_ij(j!/d_j)e_j.
 (R6) "c4": <T_4,STF E_muw_4X^{(4)}>/a=e_4+n^2u_4=:g; by (5.6) g^2<=c_4^2zeta e_4, i.e. [[c_4^2zeta,g],[g,e_4]]>=0.
 (R6') "radial U4", "st", "c4b" (n<=83), from 5.8. New coordinates x_j=a^{-1}E_mu(U_4-1)T_j[theta^j], j=4,6, and st=3b_4(om^2/U)<T_4:E,E>/a. The Gram matrix of (U_4-1;T_4[theta^4],T_6[theta^6]) in L^2(mu)/a, with
      the upper left entry replaced by the cell bound of E_mu(U_4-1)^2/a. Let Lm:=(A_2/.999^2)(cell bound of E_mu(U_2-1)^2/a)>=ep^2/a. Rows -6b_4cb Lm<=st<=3b_4cb q Lm, and by (5.7) for th_1=12,40,130
      [[(b_4cb k_4)^2zeta, e_4+n^2x_4-st],[., e_4+(2th_1+C_3A_3)Lm+(2/th_1)(|T_4:_3T_4|^2-|T_4|^4/n)/a]]>=0,   C_3>=6+4ep+ep^2, ep^2<=A_2 sup E_mu(U_2-1)^2/.999^2.
      (The cell bound of E_mu(U_j-1)^2: chord of the square plus 2B de as in (R5); below .75 |U_j-1|<=1.)
 (R7) "schur k= i=": (T3) for k=8,10,12,14, eta=e^i, i=0,1,..: a^{-1}E_muq_eta<=sum_Em_Eq_eta(h)+eps^2zeta/eta (q_eta<=eps/eta below .75).

====================================================================================================================================================
## 11. Support excess      [P l. 3005-3021, 3342-3353; model.support]

 J has radial function z and support function H; d:=H-z>=0, F:=min(1,z^4)d. The boundary point of J with outer normal theta is x=Htheta+grad H (for almost every theta). The gauge of J is |y|/z(y/|y|), its gradient at
 theta is theta/z-grad z/z^2, and by convexity and homogeneity 1>=|x|_J>=<theta/z-grad z/z^2,x>=H/z-grad z.grad H/z^2. Hence
      zd<=grad z.grad H,      H^2+|grad H|^2=|x|^2<=max H^2.                                                                                         (11.0)
 (S0) max H^2<=Z:=(n^2/(2(n+1)))(kappa_n/kappa_{n-1})^2e^{3P/(n-1)}. Let e be a direction of smallest radius r_0 of K. There h_K(e)=r_0, so c=r_0z(e) and max H=c/r_0=z(e). The marginal of the uniform law of K in direction
      e has the peak M=bz(e)kappa_{n-1}/kappa_n and variance S_ee/(n+2); among even densities with concave (n-1)-th root and peak M the double cone has the largest variance n^2/(2M^2(n+1)(n+2)). So
      z(e)^2<=(kappa_n/kappa_{n-1})^2n^2/(2(n+1)b^2S_ee), and b^2S_ee>=b^{3n/(n-1)}A^{3/(n-1)}>=e^{-3a/(n-1)} by the power mean (2.2(iv), F=Id) and (2.1).
 (S1) <F><=<|grad z|^2>-<F(Delta z+z-1)>.  With w=min(1,z^4) multiply zd<=|grad z|^2+grad z.grad d by w and integrate by parts: <w grad z.grad d>=-<wd Delta z>-<w'd|grad z|^2><=-<wd Delta z>.
 (S2) F^2<=|grad z|^2(Z-(1+F)^2).  From (11.0) (zd)^2<=|grad z|^2(Z-H^2). If z>=1: F=d, 1+F<=H, F^2<=(zd)^2. If z<1: F^2=z^6(zd)^2<=|grad z|^2z^6(Z-(z+d)^2), and
      Z-(1+z^4d)^2-z^6(Z-(z+d)^2)>=(1-z^6)(Z-4/3-zd)>=(1-z^6)(3Z/4-4/3)>=0, because (1-z^8)<=(4/3)(1-z^6), 2z^4(1-z^3)<=z(1-z^6), zd<=z(Z^{1/2}-z)<=Z/4, and Z>16/9 (L5).
 Coordinates t_0=n<F>/a, s_0=n<F^2>/a, S_0:=sum_j(1-1/l_j)^2w_j (last term with factor 1), v:=a number >=0 and >=t_0-G_0. Delta z+z-1 has mean zero and <(Delta z+z-1)^2><=aS_0. Write F=<F>+F_0. (S1) gives
 (t_0-G_0)_+^2<=nS_0(n<F_0^2>/a), and n<F>^2/a=at_0^2/n>=Qt_0^2/n. So with v=(t_0-G_0)_+:
      [[s_0,t_0,v],[t_0,n/Q,0],[v,0,nS_0]]>=0  ("support"; for Q=0 without the second row).                                                          (11.1)
 "gap": by (S2) |grad z|^2>=F b(F), b(u)=u/(Z-(1+u)^2), convex on [0,Z^{1/2}-1). Jensen with the weight F/<F>: G_0>=t_0b(s_0/t_0)>=(b(u)-ub'(u))t_0+b'(u)s_0 for u=0,.02,.04,...
 Bounds of the coordinates: s_0<=(Z-1)G_0, t_0<=G_0+(nWs_0)^{1/2}, W=sum w_j.

11.3 Sharper bound of max H for n<76 [O] (rows "gapZ"; model.gapz, plane_z, plane_ok). NOT USED by the certificates of this folder; the program switches these rows on only for n<76. By (S0) max H^2<=Z_0/(b^2S_ee) with Z_0=(n^2/(2(n+1)))(kappa_n/kappa_{n-1})^2 and b^2S_ee=b^3E_mu t^3X_e^2>=E_mu t^3X_e^2.
 For 0<l<1: E_mu t^3X_e^2>=l^3-E_mu(l^3-t^3)_+X_e^2>=l^3-(rho_l(1+A_2))^{1/2}>=S_1-(1+A_2)rho_l/(2e), S_1=l^3-e/2, for every e>0; here rho_l=E_mu(l^3-t^3)_+^2, and E_mu X_e^4=1+E_mu(X_e^2-1)^2<=1+A_2
 (P=ee^T-Id/n, |P|<1). Together with b^2S_ee>=s_m:=e^{-3P/(n-1)} the convex function Z_0/max(s_m,S_1-(1+A_2)rho/(2e)) of rho lies below its chord: max H^2<=Z_rho:=min(Z,Z_1+sg rho_l), Z_1=Z_0/S_1,
 sg=(Z-Z_1)(1+A_2)/(2e(S_1-s_m)). (S2) holds with Z_rho in the place of Z. For numbers A<=0, B,C>=0 with
      A F+B F^2-C(Z'-Z_1)<=F^2/(Z'-(1+F)^2)   for all Z' in [Z_1,Z], 0<=F<Z'^{1/2}-1                                                                       (11.2)
 the mean of |grad z|^2>=F^2/(Z_rho-(1+F)^2) gives  G_0>=A t_0+B s_0-C n sg rho_l/a, and rho_l/a is bounded by the chord rule (l is a cell end point; -((l^3-t^3)^2)''<=12t(l^3-t^3)). A,B,C are found by linear programming and
 (11.2) is proved in the program: the minimum over Z' of the right side plus C(Z'-Z_1) is attained at Z*=(1+F)^2+F/C^{1/2}, or at Z_1, or at Z; in the first case the difference is a concave quadratic polynomial of F (end
 points), in the other two cases b_Z(F)=F/(Z-(1+F)^2) is convex and a first order bound on small pieces is used.

====================================================================================================================================================
## 12. The rows for p/a      [P l. 1525-1551, 3354-3395; model.row_form, rowcheck.py]

12.1 Geometry. L_1:=J^o has support function 1/z and radial function 1/H; p=p(L_1)=(n/2)log<z^{-2}>-log A(L_1), A(L_1)=<H^{-n}>. Let eps_1>0, eta=1/(1+eps_1), xi=1-eta. The body L_1+eps_1B has the support function 1/z+eps_1;
 write q=1/z+eps_1. Its boundary point with normal theta is y=q theta+grad q=(point of the boundary of L_1)+eps_1theta, so its gauge in L_1 is <=1+eps_1/rho_{L_1}(theta)=1+eps_1H(theta). The map theta->y/|y| has the
 Jacobian q det(q Id+grad^2q)/|y|^n, and rho_{L_1}(y/|y|)=|y|/|y|_{L_1}; so A(L_1)>=<(q/(1+eps_1H))^n det(Id+grad^2q/q)>. Now Id+grad^2q/q>=eps_1Id/q=(1-1/(1+eps_1z))Id (convexity of L_1), and
 Id+grad^2q/q>=Id-D/(z(1+eps_1z)), D=grad^2z on theta^perp, since grad^2(1/z)=-D/z^2+2grad z grad z^T/z^3. By the min-max principle, with the eigenvalues u_1,...,u_{n-1} of D (l. 1531-1537),
      A(L_1)>=<((1+eps_1z)/(z(1+eps_1H)))^n prod_i(1-min(u_i/z,1)/(1+eps_1z))>.                                                                      (12.0)
 (z in H^2 only: smooth the support function 1/z by rotations; the integrated inequality below passes to the limit, l. 1549-1550.)
 Let p_0>=4, w=min(1,z^{p_0}). Logarithmic Jensen with the density w/<w>: -log A(L_1)<=<w>^{-1}<w(-log integrand)>+Ent, Ent<=<w^2>/<w>^2-1<=p_0^2<(z-1)^2>/<w>^2 (0<=1-w<=p_0(1-z)_+).
  - Power factor. For z<=1: log[z(1+eps_1H)/(1+eps_1z)]<=log(1+x), x=z-1+xi d; for z>=1 it is <=(z-1)+log(1+xi d). With log(1+x)<=x-x^2/(2(1+x_+)), (z-1+xi d)^2>=.8xi^2d^2-4(z-1)^2 and d<=Z^{1/2}-1/2 it is in both cases
    <=z-1+xi d-c_*d^2+2(z-1)^2, c_*=.8xi^2/(2(1+xi(Z^{1/2}-1/2))). Next <w(z-1)><=p_0<(z-1)^2>; and w(xi d-c_*d^2)<=xi F-c_*F^2, since wd<=F, w<=1 and xi u-c_*u^2 increases on [0,Z^{1/2}-1/2].
  - Determinant. -log(1-x_i)=x_i+U(x_i), U(x)=-log(1-x)-x, x_i=min(u_i/z,1)/(1+eps_1z). Linear part: <w sum x_i><=<w Delta z/(z(1+eps_1z))><=<|grad z|^2> (parts; (w/(z(1+eps_1z)))'>=-1).
    Remainder: wU(x_i)<=U(eta min(u_i,1)) if p_0U(eta)>1+eta^2/(1-eta) and (p_0-2)U(eta)>=eta^2 (l. 3380-3388: U(x)/x^2 and xU'(x)/U(x) increase); p_0 is the smallest number >=4 in tenths with these properties.
  - (n/2)log<z^{-2}><=4n<(z-1)^2> as in 3.3.   <w>>=B_*:=1-p_0(PV_max)^{1/2}/(2n) (<(z-1)_->=<|z-1|>/2); B_*>0 is asserted; V_max is an a priori bound of V_0.
 Altogether, with B:=a^{-1}<sum_iU(eta min(u_i,1))>,
      p/a<=[B+(G_0+(p_0+2)V_0)/n+xi t_0-c_*s_0]/B_*+V_0[(p_0/(nB_*))^2+4/n].                                                                       (12.1)
 The bracket is >=0 (B>=0, and xi t_0-c_*s_0=n<xi F-c_*F^2>/a>=0), so <w> could be replaced by its lower bound B_*.
12.2 Majorant of B. Let alpha in {0,1/5,2/5,3/5,4/5}, Q'=D_4+alpha D_6, R'=D-Q'. Suppose that for ALL real q,u
      U(eta min(u,1))<=Xq^2+Y(u-q)^2+2Bq(u-q)+Cq^4+F_3q^3+J_3q^2(u-q).                                                                               (12.2)
 Diagonalise Q' and D; the squared overlaps of the two orthonormal bases are doubly stochastic, so B<=a^{-1}<tr(XQ'^2+YR'^2+2BQ'R'+CQ'^4+F_3Q'^3+J_3Q'^2R')>. This is a linear form in the coordinates (8.3); the degrees >=14
 enter only through YR'^2, with the factor 1-(n-2)/l_j<=1.
 Proof of (12.2) for given rational eta,X,Y,B,C,F_3,J_3 (rowcheck.check). g=F_3-J_3, h=Y-B, j=X+Y-2B-g^2/(4C); C,Y,j>0. Subtract C(q^2+gq/(2C)+vu)^2>=0: there remains the quadratic form in (u,q) with matrix
 [[Y-Cv^2,-(h+gv/2)],[.,j+(J_3-2Cv)u]]. It suffices that it stays >=0 when Y-Cv^2 is lowered by r=sup U(eta min(u,1))/u^2 over the cell of u (U(x)/x^2 increases). On each cell a rational v is given; the diagonal entries and the
 determinant are affine in u and are checked at both ends. For |u|>=64 take v=J_3/(2C). Exact rationals and balls. (12.2) does not contain n.
 The row "row" of the program: y<=right side of (12.1), y=min(2,p/a), with B replaced by the linear form.

====================================================================================================================================================
## 13. One-sided estimate and caps (Q>0, after p/a<=u<1.6 is proved)      [P l. 3397-3419, the omitted check of l. 3405 is now asserted; caps.py]

 Om=(.038P)^{1/2}/n, lam=.9 (n<90: lam is a number given in the certificate; the estimates hold for every lam>0), m_0=1-lam Om, Y'=(z-1)/Om, Z'=(z_4+alpha z_6)/Om. For tau>=0, h real and B'=tau(h+Z')^2: (Y'+lam)_+^2>=2(Y'+lam)B'-B'^2. With the coordinate u_+:=(.038P/a)<(Y'+lam)_+^2> this gives the rows "oneside"
      u_+>=(.038P/a)(2<(Y'+lam)B'>-<B'^2>),
 which are linear in the coordinates: <z_iz_jz_l>, <z_iz_jz_lz_m> are contractions by the pairing formula of 8.3, and .038P/a=n^2Om^2/a. Since m_0-z=-Om(Y'+lam) and <Y'>=0,
      (n^2/a)<(m_0-z)_+^2>=(.038P/a)(<Y'^2>+lam^2-<(Y'+lam)_+^2>)<=V_0+.038lam^2P zeta-u_+.                                                         (13.1)
 u_+<=V_max+.038lam^2P/Q; the program asserts that this is <10, the bound used for the coordinate.
 A step "os" bounds the right side of (13.1) by a number v_-, using all rows and in addition y>=u_*, where Phi_Q(u_*)<=1 (allowed by (0.1): Phi_Q(p/a)>=1>=Phi_Q(u_*)).
 Caps. From h_Kz=c: p=n log c+(n/2)log<z^{-2}>+a+delta and <z^{-2}>>=1, so n log c<=p-a<=(u-1)a and c<=c_+:=exp((u-1)Q/n) if u<1 (P instead of Q if u>=1). Let r>1 and E_r={t>=r} (a closed even set). If theta has distance d<pi/2
 from E_r, then h_K(theta)>=r cos d, z(theta)<=c_+/(r cos d). Suppose c_+/(rm_0)=:kap<1 and sigma(E_r)>=C(b), the measure of a cap of angular radius b. By F5 the set {d<=s} has measure >=C(b+s). The function (1-z/m_0)_+^2 has
 mean <=Pv_-/(n^2m_0^2) and is >=(1-kap/cos d)_+^2, a decreasing function of d; rounding d up to multiples of h_1=.005 and summing by parts gives
      Pv_-/(n^2m_0^2)>=(1-kap)^2C(b)+sum_{i>=1}(1-kap/cos(ih_1))_+^2[C(b+ih_1)-C(b+(i-1)h_1)].                                                     (13.2)
 If the right side is larger than the left side for some b, then sigma(E_r)<C(b). (C from the incomplete beta function in ball arithmetic; b multiple of h_1.) If no b works, use 1.
 For the radii r_1<...<r_N (all cell end points >1.015; r_N>=t_max) and bounds c_i of sigma(E_{r_i}), layer integration of dmu<=L^{-n}t^{n-1}dsigma gives
      mu(E_{r_i})<=s_i:=L^{-n}[r_i^{n-1}c_i+sum_{j>=i}c_j(r_{j+1}^{n-1}-r_j^{n-1})],
 For n<90 (step "osf") h_1=1/500, and the radii are the cell end points >1.015 and the points between them with step 1/200 up to 1.45 (caps.fine_suffix); s_i is used at the cell end points. This costs nothing and
 gains a factor 4-10, because r^{n-1} grows fast between two cell end points. If the bound v_- is negative, (13.1) is contradictory and the interval is excluded at once.
 and the rows "suffix r=": sum of m_E over the cells with l>=r_i is <=s_izeta (if s_i<1). With these rows the volume step is repeated ("cap"): (R7) becomes strong because long rays are rare.

13.2 Caps for even sets [O], used for n<80 (even.py, caps.cap_bounds_even). E_r={t>=r} is even. Let S^k be a great k-sphere, C_k(rho)=sigma{theta: d(theta,S^k)<=rho}=I_x((n-1-k)/2,(k+1)/2), x=sin^2 rho (regularised
 incomplete beta function), C_k'(rho)=2sin^{n-2-k}rho cos^k rho/B((n-1-k)/2,(k+1)/2); C_0(rho)=2C(rho) is a pair of antipodal caps. Even sets are the preimages of the sets in RP^{n-1}, and for an even set E the
 distance d(.,E) is the distance in RP^{n-1}.
  - Comparison. For all k=1,...,n-2 and every volume v with C_0(.8)<=v<=v_1 the boundary measure C_k' at volume v is >= C_0' at volume v. The program proves this for each n with the largest v_1 of the list .22,.20,.18,... for
    which it works: C_0' increases on (0,pi/2), and C_k' is unimodal (log-concave) in rho; on a piece [v_i,v_j] it is enough that C_0'(v_j)<=min(C_k'(x),C_k'(y)) for numbers x,y with C_k(x)<=v_i, C_k(y)>=v_j.
  - Let E be even and closed, sigma(E)>=2C(b), b>=.8, v(s)=sigma{d(.,E)<=s}. d is Lipschitz with |grad d|=1 almost everywhere outside E, so by the coarea formula v is absolutely continuous on s>0 and v'(s)=H^{n-2}{d=s}
    (normalised) >= Per{d<s} >= C_0'(at volume v(s)) by F7 and the comparison, as long as v(s)<=v_1. Hence v(s)>=2C(b+s) as long as 2C(b+s)<=v_1.
  - So (13.2) holds with 2C in the place of C, if the sum is taken only over the i with 2C(b+ih_1)<=v_1 (the function of d on the left decreases, the omitted part is >=0). If the right side is larger than the left side,
    then sigma(E_r)<2C(b). The smaller one of this bound and of the bound (13.2) is used. The gain in the suffix masses is a factor .5-.6.
13.3 Better constants from the model itself [O], used for n<80 (step "cb"). The bounds delta_+ (it enters in L=exp(-(P+delta_+)/n) and in c_*) and V_max (it enters in B_*, 12.1) are a priori bounds. Every bound of delta/a (coordinate
 dl of (R4)) and of V_0, which is proved with the constraints of the model for all solutions with a in [Q,P], may take their place in the FOLLOWING steps: delta<=P max(dl). (Typical: delta_+ falls from .46 to about .15.)

13.4 Finer grids [O], used for n<80 in the intervals with the marker "g3" (caps.suffix2). The bounds of 13.2 with the angle step h_1=1/2000 and the radius step 1/1000 up to r=1.2 (then 1/200 up to 1.45), only for even
 sets; for r>1.2, and where the bound reaches the lower end b=.8 of the comparison, the bound (13.2) for one cap (step 1/500) is used too. s_i is the same formula on the finer list of radii. This is only a sharper
 evaluation of the same integrals (sum by parts instead of an integral); the suffix masses become 20-30% smaller.
 With the marker "g4" the radial cells of Section 10 have the additional end points .965,.975,1.055,1.065,1.075,1.085,1.095, so that the suffix rows act on finer cells.

====================================================================================================================================================
## 14. Residual estimate, certificates, conclusion      [P l. 1636-1642; prove.py]

14.1 Residual estimate. Let M_j(u)>=0 be affine symmetric matrix inequalities and |u_i|<=b_i. For an affine function l and arbitrary real matrices L_j expand l+sum_jtr(L_jL_j^TM_j)=beta+sum_iv_iu_i. Since tr(L_jL_j^TM_j)>=0,
      l<=beta+sum_ib_i|v_i|        for all admissible u.                                                                                            (14.1)
 Nothing is assumed about the origin of the L_j.
14.2 The file cert/n<n>.json. "rows": a list of [eta,alpha,[X,Y,B,C,F_3,J_3]] (rationals). "intervals": a list of [Q,P,steps]. Steps:
   ["vol",unit,rows,duals]    objective y, all constraints of Sections 8-12 and the listed rows; result p/a<=u.
   ["os",unit,u_*,[[h,tau,alpha],...],duals]    objective (13.1); same constraints plus y>=u_* and the listed "oneside" rows; result v_-; then the caps are computed from u and v_-.
   ["cap",unit,rows,duals]    as "vol" with the suffix rows; the new u is the smaller one.
   ["tr",unit,duals]    objective Delta/a, constraints of the preceding step and (3.2); result Delta/a<=u.
   For n<90:  ["osf",unit,u_*,lam,[[h,tau,alpha],...],duals]  as "os" with the depth lam and the finer cap estimate; v_-<0 excludes the interval.
   ["pl",unit,y_1,duals]  slice of 3.5: objective Delta/a, constraints of the preceding step, y_1<=y<=u and the rows (3.2) with (3.5); if Phi_Q(result)<1, then u:=min(u,y_1).
   For n<80:  ["g2"]  from here on the rows of 3.5 are used together with (3.7).   ["g3"]  from here on the caps of 13.2 are evaluated on the finer grids of 13.4.   ["g4"]  finer radial cells (13.4).
   ["ose",unit,u_*,lam,[[h,tau,alpha],...],duals,rows]  as "osf", with the additional constraints Delta/a>=u_* ((0.1+): Phi_Q(Delta/a)>=1>=Phi_Q(u_*)) and the rows of 3.5 for y_1=u_*, and with the caps of 13.2; then the
      model is rebuilt with the new suffix rows and the listed rows for p/a.   ["cy",unit,duals]  objective y in the present model.
   ["py",unit,y_1,u_*,duals]  slice y_1<=y<=u, the rows of 3.5 and Delta/a>=u_*, objective y with result w: every solution has p/a<=max(y_1,w), which is the new u.
   ["cb",u_*,unit,duals,unit,duals]  the constraints of "py" with y_1=u_*, objectives dl and V_0 (13.3).
   ["ps",y_1,u_*,[[unit,duals],...],unit,duals]  slice y_1<=y<=u: first bounds of dl under the constraints of "py" (each one sharpens delta_+ in c_* for the next one), then as "pl"; the new delta_+ is used in this slice only.
   ["in",y_1,u_*,[sub-steps]]  the slice y_1<=p/a<=u with its own bounds; every bound found here is conditional on p/a>=y_1. ul is the current upper bound of p/a in the slice (ul=u at the start). Sub-steps, all with the
      constraints y_1<=y<=ul, the rows of 3.5 (3.6) for y_1 and Delta/a>=u_* (except "x"):
      "d" bound of dl, it sharpens delta_+;   "v" bound of V_0;   "o" one-sided step and caps (the model is rebuilt with the new suffix rows and the listed rows for p/a; if v_-<0 the slice is empty, ul:=y_1);
      "y" objective y: ul:=max(y_1,result);   "x" as "pl": if Phi_Q(result)<1, then ul:=y_1;   ["s",y,[[unit,duals],...],unit,duals] thin slice y<=p/a<=ul inside, treated as in "ps": ul:=y.
      At the end every solution has p/a<=y_1 or y_1<=p/a<=ul, so u:=ul (if ul>=y_1). The other bounds of the slice are forgotten.
 duals = list of [number of the block, upper triangle of an integer matrix]. The multiplier is unit times this matrix, for the block scaled by the powers of two S_j=diag(2^{-round(log_2 sqrt t_r)}), t_r = largest |coefficient| times
 bound in the diagonal entry r (computed from the block itself). The checker takes the float eigendecomposition, sets negative eigenvalues to zero, takes the float matrix L_j as an EXACT dyadic matrix, forms S_jL_jL_j^TS_j in ball
 arithmetic and evaluates (14.1). Rounding of the multipliers can only make the bound worse, never false.
14.3 What `prove.py check n` does: computes all constants of Sections 2-7 for (n,Q,P) in ball arithmetic (python-flint, 128 bits, 256 bits in 7.2(iv)), proves the kernels (7.2) and the majorants (12.2), builds all blocks, evaluates (14.1) for
 every step, asserts Phi_Q(u)<1 for the last bound, and asserts Q_1=0, P_i=Q_{i+1}, Q_i<P_i, P_last>=a_n.
 Order of dependence within an interval: vol -> (u<1.6) -> [pl ->] os -> v_- -> caps -> cap -> [pl ->] ... -> (tr). Each step uses only results of earlier steps.
14.4 Conclusion. For n=77,78,79 all files of this folder pass (check_all.log), for n=80,...,123 those of the folder n080_n123/ (log there). Let K be a solution. By F3 0<a<=a_n, so a lies in one of the closed intervals [Q,P]. All inequalities of Sections 2-13 hold for K, therefore p/a<=u or Delta/a<=u with
 Phi_Q(u)<1, contradicting (0.1). Hence K is an ellipsoid. QED

====================================================================================================================================================
## 15. Lemmas proved by computer without certificates (code/lemmas.py)

 L1 The coefficient comparison of 7.1 for all i (k=8,10,12,14).
 L2 Scalar inequalities; phi(t)=(t+2)/2+3/(4t+2), c=3/(n+2), w_j(t)=t^{j+1}(1+c(t-1))^{-n-j}:
   (a) (t^2+t+1)^2<=5(1+t^5/4)phi(t);   (b) (111+69t^5)phi/40-(t^2+t+1)^2=(t-1)^2(138t^5+621t^4+1289t^3+1557t^2+1185t+475)/(80(2t+1));   (c) (t^3-t)/2-log t>=phi(t)(t-1)^2;   (d) t(t+1)^2/phi(t) increases   (all t>0);
   (e) exp(gamma_0(1-R^2)/2)>=1/R+c_1(1-R^2) for R>=.61, (gamma_0,c_1)=(3.3,1.15) and (3,1);   (f) e^{1.5v}-1-1.5v<=2v^2 for v<=1;
   for every n separately, with T_c=2.49 for n>=90 and T_c=3.2 for n<90: (g) w_0(t)>=1+(1-3n/(n+2))(t^3-t)/2 on [.67,T_c];   (h) 1-w_4(t)/w_4(l)<=f_0(1-t/l) for .75<=t<=l<=1.041, f_0=3 for l>=.76, f_0=2.2 for l>=.94;   (i) (1-w_2)^2<=.12t(t^2-1)^2 on [.75,T_c].
   (Double roots at 1 are treated by second derivatives. In (h) the quotient increases with l, so the smallest l suffices.)
 L3 F6: certified pairs (xi,lam) for 2.5, valid for all m>=m_0 (m_0=89 for n>=90, m_0=(smallest n)-1 for n<90), and the subdivision of the region (70x60 boxes) for every n; C<1.32 for n>=66.
 L4 The paper's kernel of order ten: coefficient identity l. 2922, multipliers at N_0=126, absolute bound l. 2927.
 L5 Z>16/9 and the two signs of 2.2 for every n; a_n<.18934n for n>=90 (for n<90 a_n itself is used).
 L6 The four lines V<=alpha Delta+beta n of 3.4: (3.4) for all x>0 (vlemma.py). On (0,.001] and [2000,infinity) by direct estimates (-log x>=-log .001; division by x^2), between them interval bisection with the mean value form.
 L7 (n<90) th=5/(n+4), U_j=t^{j+1}(1+th(t-1))^{-n-j}, Ub_j=U_j-1-U_j'(1)(t^3-t)/2: Ub_0>=0, 0<=Ub_2<=Ub_0/2 on [.67,3.2]; Ub_0<=6.6V on [.75,3.2], Ub_0<=2 on [.67,.75]; |Ub_0|<=20, |Ub_2|<=3 on (0,.67]; U_2<=2.
   (The program treats t>=.0001. For t<.0001: U_0<=t(1+5/(n-1))^n<.02, U_2<10^{-9}, |U_j'(1)|<4, |t^3-t|<.0001, so |Ub_j|<1.03.)

====================================================================================================================================================
## 16. Names of the rows in the program

 name in the program           statement                                              proof
 zeta<, zeta>                  1/P<=zeta<=1/Q                                         a in [Q,P]
 F c>=0, entropy               F_c>=0, sum F_c<=2                                     9.2, (2.1)
 e j>=0, e j<=, e j<=hf        0<=e_j<=e_j^+, e_j<=e_j^+H_f/a                         (6.1), 5.6
 w14>=0, tail k, tail k h, z   (T2) with H_f<=a, (T2), (T1)                           7.3
 contr m= k=, contr m=0        Gram matrices of contractions                          8.4
 flat, spec4, tri              norm rows                                              8.5, 5.5
 slice k= l= (p th)            slices for all combinations, projected versions        9.1, (5.2), (5.3)
 A . on T .                    scalar slice bounds                                    5.4
 bessel k=                     variance / linear projection                           9.1
 fisher c                      score against tensor fields                            9.2
 y>=0, m>=y, mass cap, mass<=, mass>=, sigma, balance, V budget                       (R1)-(R3)
 dl>=0, dl<=delta, dl<=T, D tan, entropy2                                             (R4)
 schur k= i=                   weighted Schur tests                                   (R7)
 radial eta=, c4               radial Gram matrices, fourth cumulant                  (R5), (R6)
 t0>=0, tv, support, gap       support excess                                         11
 gapZ l i                      support excess with the sharper max H (n<76)           11.3
 y<=2, row                     definition of y, volume rows                           12
 up>=0, oneside, p>=ustar      one-sided estimate                                     13
 suffix r=                     caps                                                   13
 dd<=y, gain r=                transport with truncation                              (3.2), (3.5)
 y>=y1, y<=y2                  the slice                                              3.5
 radial U4, st<=, st>=, c4b    second fourth-cumulant inequality (n<=83)              5.8, (R6')
 The parameters (l, th, eta, alpha, radii) influence only the quality of a row, not its validity. The program chooses them by fixed rules from (n,Q,P), so that the numbering of the blocks is reproducible.

====================================================================================================================================================
## 17. The constants for n<90

 All statements that were proved for n>=90 only, or whose proof uses the size of n, and what is used for n<90. ("asserted" = checked by the program in every run, for the actual n and [Q,P].)
  1. Interior position 2.2: h(n) instead of 1.81, L from a_n/n instead of .18934, constant q_h; both signs asserted for every n (entry.interior, L5).
  2. C<1.32 (F6): L3 for every n=66,...,89 separately (the paper has only C<1.35 there; the pairs (xi,lam) are proved again for m>=65).
  3. t_max: up to 2.7 in the first rounds, so L2(g),(i) are proved on the larger range t<=3.2 for every n; t_max<3.2 asserted. z_min>1/2 asserted.
  4. L2(h): proved for every n with f_0=3 for l>=.76, f_0=2.2 for l>=.94, l<=1.041; the program asserts l>=.76.
  5. L2(a)-(f), L1: no n. L5: Z>16/9 for every n.
  6. U_-, m_0, eps, m_1=(.67)^{n-1}/L^n: computed for the actual n. The part R<.61 in 4.1 and 7.2(iv): <10^{-7} asserted. The part R<1/3 in 5.1: exact form z_0n^j, assertion 3z_0n^8<10^{-7}.
  7. Parity constant: (4.5) with gamma=3.3/n; H>b_1 and the strict violation asserted. b_1 does not depend on n.
  8. Radial weights u (5.1), D_W: certified on [1/3,R_max] for the actual n and R_max (slices.Weight, WeightP).
  9. Tails: own kernels for every (n,k), proved by kernels.verify in every run (multipliers on S^{n-1}, inequality (7.2)). The brace of 7.1 lies in [0,(n-4)(n-6)j^2] for j>=8, n>=60, and (l_jr_j)^2 decreases in j for n>=7.
     Larger J_0=R_max: tilt g_0<=3 with the condition 7.2(i) asserted for the actual J_0 (tail.mono_ok); convexity of g on [0,32], range asserted.
 10. F1-F5 hold for all n. F3 (a_n) for n>=4.
 11. Heat flow: the table C_{hi} is computed for the actual n. Contraction algebra: exact rational functions of n, evaluated at n.
 12. 5.8 is used for n<=83 only; L7 is proved for every n=60,...,89.
 12a. For n<80: 13.2 (v_1 is found and the comparison is proved for the actual n), 13.3, 13.4; for n<76: 11.3 (not used here).
 13. Radial grid: end points up to 3.2; the last cell contains t_max (asserted).
 14. B_*>0, p/a<=u<1.6 before caps and slices, u_+<10, tau>=0: asserted.
 Not used for n<90: the paper's kernel of order ten (L4), the bound a_n<.18934n, the steps "os" and "tr" with the coarse grids ("tr" occurs in some files for n=84,...,89, where the old score function is a weaker statement).
