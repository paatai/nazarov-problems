Curated by Paata Ivanisvili

# Rigidity in every dimension N >= 124: complete proof text

Line numbers "l. ..." refer to main.tex of arXiv:2612.41854v1 (S. Shao). The scheme is the direct comparison of Part IV of that paper, with the CORRECT parity constant (the printed test l. 2723-2726
is wrong, see R.3) and with own constants, own refinements and own programs. How to run the programs: README.md.

## 0. Statement, inputs, logic

THEOREM. Let N>=124 be an integer and let K be a convex body in R^N with 0 in its interior such that h_K(u)|K cap u^perp| is the same number for all unit vectors u. Then K is a centred ellipsoid.
 N>=200 is Part U, 124<=N<=199 is Part R.  (K=-K automatically: |K cap u^perp| is even in u, hence h_K is even.)

Inputs which are NOT proved here:
 (I1) Letwin: Var<BV,V> <= 8|S_V^{1/2}BS_V^{1/2}|^2 for symmetric B and even log-concave V with covariance S_V (|.| = Hilbert-Schmidt norm).
 (I2) Transport (Prop. support, l. 1343-1403, and l. 2648-2681): with the quantities a,p of P.1 and r=a/N,  1<=Psi_r(p/a) and 1<=Psi^+_r(p/a), where
      Psi_r(y)=y+log(1+2.92ry/3)/(2r), Psi_0(y)=223y/150,   Psi^+_r(y)=y+log(1+.965ry)/(2r), Psi^+_0(y)=593y/400.  Both increase in y and decrease in r.
 (I3) Prop. ent (l. 1293-1352): 0<=a<.19N, and a=0 only for ellipsoids (l. 187).
 (I4) Prop. fourth (l. 1411-1486): |kappa_4|^2<28.223N for the fourth cumulant of an isotropic even log-concave law.                 [only Part R]
 (I5) C<1.32 for 124<=N<=199, C=bc the affine invariant of P.1 (l. 2223-2253; proved separately with interval arithmetic).           [only Part R, only in pass 1]
Nonsmooth bodies: the inequalities below are proved for smooth data and passed to the limit as in l. 1550 and l. 2703 (z in H^2, convergence of convex domains in volume); no constant changes.

LOGIC. Suppose K is a solution and not an ellipsoid. Put K in the position of P.2. Then 0<r=a/N<.19 and 0<=h=H_f/a<=1. For these parameters we prove an upper bound y of p/a with Psi_{r_-}(y)<1
(resp. Psi^+_{r_-}(y)<1), where r_-<=r is the left end of the interval which contains r. This contradicts (I2).

## P. Position and common facts

### P.1 Notation
sigma = normalized surface measure, <.> its integral, kappa_N = volume of the unit ball. t=rho_K (radial function), I=<t^{N-1}>, A=<t^N>=|K|/kappa_N, b=I/A, f=t^{N-1}/I, dmu=f dsigma, X=sqrt N theta.
z(theta)=|K cap theta^perp|/(kappa_{N-1}I) (spherical section transform of f), <z>=1. The equation is h_K z=c with a constant c; C=bc is affine invariant.
S=(N+2)Cov(Unif K), a=(1/2)log det S-log A, delta=-(1/2)log det S (so A=e^{-a-delta}), p=(N/2)log<h_K^2>-log A, H_f=<f log f>. J=cK^o has radial function z and support function H=c/t; J^o=K/c.
Y is uniform on sqrt(N+2)K, R=|Y|/sqrt N, Q=R^2; E = expectation for Y; b_*=E R^{-1}, dP_*=(Rb_*)^{-1}dP, E_* = its expectation. T_j = symmetric trace-free part of E_mu X^{(j)} (j-fold tensor power).

### P.2 Position
In the compact family of linear images of K with tr S=N, l Id<=S<=h_0 Id (l=.45, h_0=1.74) take a maximizer of I/A^{(N-1)/N}. Then A<=I, 0<=delta<=N log b, 0<=H_f<=a.
 Proof. For every member <t^{N+2}>=A (tr S=N), so by Jensen under f dsigma (A/I)^3<=<t^{N+2}>/I=A/I, i.e. A<=I. For the member with S=Id: -log A=a, so I/A^{(N-1)/N}>=A^{1/N}=e^{-a/N}. Hence at the
 maximizer (N-1)log A-N log I<=a, which gives H_f=(N-1)<f log t>-log I<=(N-1)log(A/I)-log I<=a and log b>=(-log A-a)/N=delta/N. delta>=0 since tr S=N.
First variation along exp(tB)K, B symmetric: d log(I/A^{(N-1)/N})/dt=tr[(Id-F)B]/N, F=E_mu XX^T. Criterion: if F_ee>1 for all unit eigenvectors e of S with eigenvalue h_0 and F_ee<1 for those with eigenvalue l,
 then no eigenvalue equals h_0 or l, and F=Id. (Move an active eigenspace inwards by B=-(projector) resp. +(projector): the first variation is positive; restoring tr S=N by a dilation moves all active
 eigenvalues strictly inwards. So the maximizer is interior and all first variations vanish.)

### P.3 The maximizer is interior for every N>=n, (n,h_0)=(116,1.74), (130,1.74)      (program code/interior_check.py)
Polar integration, valid without F=Id:
 (1.1) the law of X=Y/R under P_* is the law of X under mu; b_*=(N/(N-1))sqrt(N/(N+2)) b>=b; E R^{-3}YY^T=b_*F; E Q=1; S=E YY^T=bE_mu t^3XX^T; E_mu t=E_mu t^3=1/b;
       E R^4g(X)=((N+2)^2/(N(N+4)))bE_mu t^5g(X).
 (1.2) If L<=A^{1/N}, the law of (R,X/sqrt N) has a density <=N varpi tau^{N-1}L^{-N}dtau dsigma, varpi=(1+2/n)^{-n/2} (decreasing in the dimension). So for 0<c<L, q<N:
       P(R<c)<=varpi(c/L)^N, E R^{-q}1_{R<c}<=varpi(c/L)^N N/((N-q)c^q), and mu(t<c)<=c^{N-1}/L^N. These bounds decrease in N.
 (1.3) Covariance form C(B,B')=Cov(<BY,Y>,<B'Y,Y>). The law with density ~exp(-|x|_K), scaled to covariance S, has the same directions and (1+xi) times the fourth moments of Y,
       xi=xi_N=(N+3)(N+4)/((N+1)(N+2))-1. So (I1) gives 0<=C<=U,  U(B,B')=(8tr(SBSB')-xi tr(BS)tr(B'S))/(1+xi).
       For B=Id/N: Var Q<=U(Id/N,Id/N)<=V_r(N):=(8(N+d_0)/N^2-xi)/(1+xi) if |S-Id|^2<=d_0. The programs determine c_v>4 such that (c_v-4)N^3+(7c_v-14-8d_0)N^2+(12c_v-16-24d_0)N-16d_0 has
       nonnegative coefficients as a polynomial in N-n; it equals N^2(N+3)(N+4)(c_v/N-V_r(N)). So V_r(N)<=c_v/N for all N>=n. Put v_u=c_v/n.   N xi and N(1+xi) increase in N.
 (1.4) If F=Id: |S-Id|^2<=8alpha^2[k_0(c)^2Var Q+varpi(c/L)^N N/((N-6)c^6)] for every c<L, alpha>=|S|_op, k_0(R)=(1+R+R^2)/(R^3(1+R)).
       Proof: for |B|=1, tr B=0, g=<BY,Y>: 0=E R^{-3}g, so (E R^{-3})E g=-E(R^{-3}-1)(g-E g); E R^{-3}>=1 (Jensen), Var g<=8alpha^2; |R^{-3}-1|=k_0(R)|1-Q| and k_0 decreases.
 (1.5) b_*-1<=beta(Var Q):=chi(c)Var Q+varpi(c/L)^N/((N-1)c) for every c<L, c<=1, chi(R)=(R+2)/(2R(1+R)^2) (decreasing).
       Proof: 1/R-1-(1-Q)/2=chi(R)(1-Q)^2. For R<c: 1/R-1-(1-Q)/2<=chi(c)(1-Q)^2+1/R-1/c, because (3-R^2)/2+chi(c)(1-R^2)^2 decreases on [0,c] and equals 1/c at c. Take E, E Q=1.
 (1.6) For a unit eigenvector e of S with eigenvalue s: F_ee>=s/(b_*(1+Cov(Y_e^2/s,Q))^{3/2}), and
       Cov(Y_e^2/s,Q)<=(8s-N xi)/(2N(1+xi))+(1/2)sqrt(8v_u).                                                               [v_u bounds U(Id/N,Id/N); the smaller bounds of Var Q must NOT be used here]
       Proof: F_ee=E Y_e^2R^{-3}/b_*=(s/b_*)E_wQ^{-3/2}>=(s/b_*)(E_wQ)^{-3/2} with the weight w=Y_e^2/s, E_wQ=1+Cov(Y_e^2/s,Q). C-U/2 lies between -U/2 and U/2, so
       C(B,B')<=U(B,B')/2+(1/2)sqrt(U(B,B)U(B',B')); B=ee^T/s, B'=Id/N: U(B,B')=(8s/N-xi)/(1+xi), U(B,B)<=8, U(B',B')<=v_u. The bound decreases in N if 8s>N xi.
       In the other direction the power mean of t with respect to N theta_e^2dsigma gives s=<t^{N+2}X_e^2>/A>=(F_ee I)^{(N+2)/(N-1)}/A>=F_ee^{(N+2)/(N-1)}A^{3/(N-1)}.
Rounds. Let D>=delta/N, d>=|S-Id|^2/N. Start (chords of convex functions of the eigenvalues): D=-[(1-l)log h_0+(h_0-1)log l]/(2(h_0-l)), d=(h_0-1)(1-l). Put L=exp(-.19-D), u=Le^{-4/n}, v=(4+8d)/n.
 Then Var Q<=vn/N and U(Id/N,Id/N)<=vn/N ((N+4)xi>=4), .38>varpi, and (1.5) with c=Le^{-4/N} gives b_*-1<=(n/N)(b_0-1), b_0=1+chi(u)v+.38e^{-4}/((n-1)u). By P.2 delta<=N(b_*-1)<=n(b_0-1): so D may
 be replaced by min(D,b_0-1), and d by min(d,6.25D) because x-1-log x>=.32(x-1)^2 on (0,h_0]. After 9 rounds put alpha=b_0(1+sqrt(2v)+(4h_0-1.9)/n)^{3/2} (N xi>=3.8). By (1.6) F_ee>=s/alpha, so F_ee>1 if s=h_0>alpha;
 if s=l and F_ee>=1, then l>=A^{3/(N-1)}>=L^{3N/(N-1)}>=L^{3n/(n-1)}. The program proves alpha<h_0 and L^{3n/(n-1)}>l. So F=Id.
 Results: n=116: alpha<1.601230, L^{3n/(n-1)}>.520459, delta<2.993170; n=130: alpha<1.547885, L^{3n/(n-1)}>.526940, delta<2.848652. (Row (90,1.81) of the text: 1.762181, .499684, 3.480809.)
From now on F=Id: E_mu XX^T=Id, E R^{-3}YY^T=b_*Id, and the parts of degree two of f and z vanish. For an eigenvalue s of S (1.6) becomes
 s<=b_*(1+(8s-N xi)/(2N(1+xi))+(1/2)sqrt(8v_u))^{3/2} and s>=A^{3/(N-1)}, so S>=d Id with d=L^{3n/(n-1)}, and delta=(1/2)sum(s_i-1-log s_i)<=kappa|S-Id|^2, kappa=(d-1-log d)/(2(1-d)^2)
 [(x-1-log x)/(x-1)^2 decreases]. Also delta<=N log b<=N(b_*-1).

## U. Every dimension N>=n, n=200 (or n=248)      (program code/prove_unbounded.py n strips)

Write N=sn, s>=1. The interval [0,.19] of r is divided into equal strips [r_-,r_+] (76 strips for n=200, 38 for n=248). All constants are computed in the base dimension n; it is shown that they are
valid, or scale by a known power of s, for every N>=n. H_f<=a is used everywhere.

(U0) Position. Start with delta<=2.848652, alpha=1.74 from P.3 (n=130). Fourteen rounds of: L=exp(-r_+-delta/n)<=A^{1/N}; d_0 from (1.4) (minimum over cuts c) and v=c_v/n from (1.3); b_+=1+beta(v), alpha from
 (1.6), delta<=min(kappa d_0,n beta(v)). Every quantity is a bound for all N>=n: the terms of (1.4), (1.5), (1.6) decrease in N, Var Q<=vn/N, N beta(vn/N)<=n beta(v), L^{3N/(N-1)}>=L^{3n/(n-1)}.
 Each round uses only bounds which are already proved.

(U1) Tilted laws. Omega=exp(3(1-Q)/2)<=W_0:=exp(3(1-R))<=R^{-3}. Omega>=1/R+1-Q for R>=.61 [(3.1) below with gamma_0=3; the program checks 1+2c^3-3c^3Omega(c)<0 at c=.61], so
 E Omega>=b_*(1-err), err=varpi(.61/L)^n(n/(.61(n-1))+1), and b_*/E W_0<=b_*/E Omega<=b_1:=1/(1-err). As Omega,W_0<=R^{-3} and E R^{-3}YY^T=b_*Id, the covariances of the laws ~Omega dP, ~W_0dP are <=b_1Id.

(U2) A_2>=sup{E_mu P[X^2]^2: |P|=1, tr P=0}. Put H_2=8alpha^2+d_0>=E P[Y^2]^2 and c_L=L^{-5}e^{3(L-1)}. E_mu P[X^2]^2=E R^{-5}P[Y^2]^2/b_*.
 (a) R^{-5}<=c_LW_0 on [L,5/3] (R^{-5}e^{3(R-1)} decreases there), R^{-5}<=W_0+.002 for R>=1 (for R<=2.5 because -5log R+3(R-1) is convex and <=0 at both ends; on [2.5,3.6] by a grid; 3.6^{-5}<.002), c_L>=1.
     For R<L: R^{-5}<=c_LW_0+(R^{-5}-L^{-5}).
 (b) The part R<L costs E R^{-1}(1-(R/L)^5)P[X^2]^2 1_{R<L}<=varpi(N/L)(1/(N-1)-1/(N+4))(2N/(N+2))=10varpi N^2/((N-1)(N+4)(N+2)L) by (1.2).
 (c) The law ~W_0dP has covariance <=(b_*/E W_0)Id, so by (I1) E W_0P^2/b_*<=8b_*/E W_0+(E W_0P)^2/(b_*E W_0)<=8b_1+(E W_0P)^2 (b_*>=1, E W_0>=1+3(1-E R)>=1).
     E W_0P=E(W_0-R^{-3})P since E R^{-3}P[Y^2]=0. For c<=R: |W_0-R^{-3}|<=k_1|Q-1|, k_1=max(1/9,(3/2)(1-c)/(c^4(1+c))): for R<1 use R^{-3}-W_0<=3R^{-3}(R-1-log R)<=(3/2)R^{-4}(1-R)^2; for R>1
     R^{-3}-W_0<=(3/2)R^{-3}(R-1)^2 and (3/2)(R-1)/(R^3(R+1))<1/9. For R<c: |W_0-R^{-3}|<=R^{-3}. So (E W_0P)^2<=H_2(k_1^2v+zeta), zeta=varpi(c/L)^nn/((n-6)c^6), c=.955L.
 Result: A_2=c_L[8b_1+H_2(k_1^2v+zeta)]+.002H_2+10varpi n^2/((n-1)(n+4)(n+2)L), decreasing in the dimension.   q_4=max(2,A_2-2n/(n+2)).

(U3) Parity constants. The tilted law P_Omega (gamma_0=3, g=3/N) satisfies the inequalities of R.3. Dropping the term with gamma lam(p-s)^2 there gives the weaker test (l. 2717-2720):
 gK^2(b_1+K/(1+gK))>b_1^2(1+gK) implies k_e<K. (The left side divided by 1+gK increases in K.) K_e is found for g=3/n; K_o=(K_e+b_1)/(1+gK_e).
 Scaling: in dimension sn the constants sqrt(s)K_e and sqrt(s)K_o are admissible if gK_e^2<=b_1 (checked). For K_e: (g/s)(sqrt s K)^2=gK^2, (g/s)sqrt s K<=gK, and K/(1+gK/sqrt s)sqrt s>=K/(1+gK). For K_o:
 (sqrt sK_e+b_1)(1+gK_e)<=sqrt s(K_e+b_1)(1+gK_e/sqrt s) is (sqrt s-1)gK_e^2<=(sqrt s-1)b_1.

(U4) Excess. For a unit symmetric trace-free tensor Pi of order >=j and p>=1:   (9/4)E_*(Q-p^2)_+|Pi_j|^2<=T'_j:=B_j j!, also <=B_j((2j)!v)^{1/2}/(p^2-1) if p>1, B_j=4.5(N alpha/2)^{j/2}((j-1)/(j+1))^{(j-1)/2}/((j+1)p^{j-1}).
 Proof: the norm of E_*w X^{(j)}(X^{(j)})^T is <=sup_e N^{j/2}E_*w|X_e|^j (Schur test for the kernel (X.X')^j)<=N^{j/2}E wR^{-j-1}|Y_e|^j; sup_Q(Q-p^2)_+Q^{-(j+1)/2}=(2/(j+1))p^{1-j}((j-1)/(j+1))^{(j-1)/2};
 E|Y_e|^j<=j!(alpha/2)^{j/2} (1.9); for p>1 use 1_{Q>p^2}<=|Q-1|/(p^2-1) and Cauchy. A third bound: take out |Q-1| first, sup_Q(Q-p^2)/((Q-1)Q^{(j+1)/2}) is attained at
 q=(b'+sqrt(b'^2-4p^2))/2, b'=1+p^2+2(p^2-1)/(j+1): (9/4)(N alpha/2)^{j/2}((2j)!v)^{1/2}(q-p^2)/((q-1)q^{(j+1)/2}).
 E_*(Q-p^2)_+<=eps_p:=min(sqrt v/2, v/(4(p^2-1))) since E(Q-1)=0 and (x-y)_+<=x^2/(4y).

(U5) Slices (notation of R.4) with u=1, gamma_0=3. For R>=1/3, p>=1: (3R-1/R)^2<=(3p-1/p)^2+9(Q-p^2)_+. Let beta=1-K kappa_p/n, kappa_p=(3p-1/p)^2/4, g_j=Kj^2/c^2, c=Le^{o/n}, e_j=2varpi n(j-1)!e^o/((n-1)(n-3)c),
 err=varpi n^jL^{-n}3^{3-n}(1/2+K/(n-3)) (part R<1/3, as in R.4). For even j let D be the tilted mean and M=E_*Pi_j, |M|^2<=m_j; for th>0
 |Pi_j-D|^2<=(1+th)|Pi_j|^2+(1+1/th)(2|M|^2+2|D-M|^2), and E_*|Pi_j-D|^2=t_j-|M|^2+|D-M|^2. Put ab=(9/2)(1+1/th)eps_p. If beta>=K ab/n, the terms with |D-M|^2 can be dropped, and
   t_j<=A_j:=[beta m_j+g_j(A_{j-1}+e_j)+err+(K/n)((1+th)T'_j+ab m_j)]/(beta+g_j/n)      (odd j: m_j=0, th=0, ab=0),   also A_j<=nA_{j-1}.
 Scaling: A_j(sn)<=s^{j-2}A_j(n), m_j(sn)<=s^{j-2}m_j(n) for j>=2 (A_0=A_1=1, A_2 does not grow). Proof by induction. Let N=sn, constant sqrt sK, same o,p,th. Multiply numerator and denominator by sqrt s:
   t_j-m_j<=[s g'(A_{j-1}+e_j)-(g'/n)m_j+sqrt s err+(K/n)((1+th)T'_j+ab m_j)]/(sqrt s+(g'-K kappa_p)/n),   g'=g_je^{(2o/n)(1-1/s)}<=g_js^{2o/n}  (all quantities on the right in dimension N).
   The bound of t_j is increasing in m_j (beta>0), so m_j may be replaced by s^{j-2}m_j(n). e_j(N)<=e_j(n) (o<=n), T'_j(N)<=s^{j-2}T'_j(n) (j>=4: s^{j/2}<=s^{j-2}; j=3: only the variants with sqrt v, s^{3/2-1/2}=s),
   sqrt s err(N)<=s^{j-2}err(n) (j/n<log(3L)). So with a_j=(g_j-K kappa_p)/n: (t_j-s^{j-2}m_j(n))/s^{j-2}<=(g'/g_j)[(1+a_j)/(sqrt s+a_j)](A_j(n)-m_j(n)), and the factor is <=1 if
   4o max(1,1+a_j)<=n (checked): (sqrt s+a_j)/(1+a_j)>=s^{1/(2(1+a_j))} for a_j>=0 (weighted geometric mean), >=sqrt s for -1<a_j<0.
 Means: m_4=min{|T_4|^2,nA_3,(|T_4|^2+8A_3+6q_4^2)/15} for orders >=6 (5.4), m_k=min{|T_k|^2,nA_{k-1}} for k=6,8 and orders >k.

(U6) Heat dissipation (R.6, (6.1), normal projection). For k=4,6,8,10, h=k-1: D(x)<=x^{-k(k-2)/n}sum_{i<=h}binom(h,i)^2(h-i)!A_i((1-x)/x)^{h-i} [(6.2) with d_i>=1, x^{2i(i-1)/N}<=1]. This is decreasing in x; on 512 cells take the
 left end point x_c, y_c=1/D(x_c), drop the first cell, I=sum y_c/512, J_0=sum x_cy_c^2/512. In dimension sn: D<=s^{k-3}D(n). Cauchy as in (6.4):
   2H_f(s^{k-3}I-|T_k|^2J_0/N)>=|T_k|^2I^2, so with H_f<=a (the bound increases in H_f): |T_k|^2<=2a s^{k-3}/I_*,  I_*=I+2r_-J_0/I.
 So |T_k|^2<=2r_+n s^{k-2}/I_*, and W_k/a=C_k(N)N^{2-k}|T_k|^2/a<=2C_k(n)/(s n^{k-2}I_*), C_k(N)=l_k^2r_k^2d_k/(N^2k!) (decreasing in N: pair the factors), l_k=k(k+N-2), r_k=prod_{i<k/2}(2i+1)/(N-1+2i) up to sign,
 d_k=prod_{i<k}(N+2i), W_k=<|(Delta z)_k|^2> (part of degree k).

(U7) Tail of degree >=12 (R.8, kernel 0, k=12). T=(N-4)^2w'_12 sup_eE h^{-1}g(q^2/h^2), g(y)=y^6(1+y/4)/(1+y)^5<=y^6, q=|Y_e|/sqrt N, h^2=R^2-q^2. Let J_0=sqrt(13/3), l=Le^{-d/n} (d in {15,...,23}), l_0=Le^{-46/n}.
 (a) l<=h, R<=J_0: h^{-1}g<=q^12h^{-13}<=Omega q^12e^{1.5q^2}l^{-13}e^{1.5(l^2-1)}, because h^{-13}e^{1.5h^2} decreases for h<=J_0. By the comparison law of (8.3) (density ~exp(-tx-1.5x^2/n) with second moment >=b_1, integral I_0):
     main=((1+2v)/(tI_0))l^{-1}e^{1.5(l^2-1)}12!/(t^2nl^2)^6.
 (b) h<l: excess <=((l/h)^13-1)l^{-1}g(q^2/l^2), integrated with the density .31sqrt n(n-1)h^{n-2}L^{-n} of (8.2): exc=.31sqrt n 13e^{-d}/((n-14)l^2) int_0^{J_0}g(q^2/l^2)dq (upper Riemann sum).
 (c) R>J_0, h>=l_0: h^{-1}g<=q^12R^{-8}h^{-5}<=q^12J_0^{-8}l_0^{-5} [g=q^kR^{2-k}h^{-4}(h^2+q^2/4)], E q^12<=12!(alpha/(2n))^6: far=12!(alpha/(2n))^6J_0^{-8}l_0^{-5}.
 (d) h<l_0: h^{-1}g<=R^4h^{-5}<=4n^2h^{-5} (R^2<=2n by comparison with the double cone, alpha<4n^2/((n+1)(n+2))), and h has a density <=2n(n-1)h^{n-2}L^{-n}: near=8n^3(n-1)e^{-46}/((n-6)l_0^6).
 T(n)=(n-4)^2w'_12(main+exc+far+near).
 Scaling: for N=sn keep t,l,l_0,J_0 (the law ~exp(-tx-1.5x^2/N) has a larger second moment and a larger integral). The four terms get factors <=s^{-6}, s^{-1/2}e^{-d(s-1)}, s^{-6}, s^3e^{-46(s-1)}, all <=s^{-6}, and
 N-4<=s^2(n-4). So T(sn)<=s^{-2}T(n). [l. 2996 claims s^{-4} with the same constant; the exact statement has the additional factor ((1-4/N)/(1-4/n))^2. Only the factor 1/s is needed.]
 With (8.4): W_tail/a<=min{[p'_iT+(p_i-e^ip'_i)omega_12]/p_i^2, T/(r_-n)}/s (omega_12(sn)<=s^{-5}omega_12(n)).

(U8) Final estimate. By (U6), (U7) all energies are <=(base value)/s. Put G=W_4/4+W_6/6+W_8/8+W_10/10+W_tail/12, V=the same sum with 1/k^2, W=sum of all, D=sum_{k<=10}W_k(1-(n-2)/(k(k+n-2)))+W_tail (lambda_k(N)=k(1+(k-2)/N)>=k; the
 weights of D decrease in N). Z=pi e^{3r_+n/(n-1)} in (9.1) [2N^2<(N+1)(2N+1)]; z>=1/2 by (1.8). (9.2) with p_0>=3 (Z>=3: 3Z/4>=p_0/(p_0-1)), G and NW<=nW(n) gives N<wd>/a<=F_0.
 (9.3) with wU(tau_i)<=U(eta)d_i^2 [z>=1: U(x)/x^2 increases; z<1: d(log(z^{q-2}U(t_z)))/d(log z)=(q-2)-t_z^2/U(t_z)>=0 for t_z=1/(1+eps z), as (q-2)U(eta)>=eta^2] gives for q=p_0>=3, (p_0-2)U(eta)>=eta^2:
   p/a<=y:=[(G+p_0V)/n+U(eta)D+xi F_0]/B+V[(p_0/(Bn))^2+4/n],   B=1-(p_0/2)sqrt(r_+V/n).
 The program minimizes over xi=1-eta and proves 223y/150<1 on every strip. As Psi_r<=Psi_0, this contradicts (I2).
 RESULT: n=200, 76 strips: 223y/150<=.979477723.   n=248, 38 strips: <=.628068987 (printed .9069789298).

## R. Dimensions n<=N<=u (ten groups with union {124,...,199})      (programs cpp/; numbers (1.7), (2.1), ... are quoted in the comments of the programs)

### R.0 Logic
A cell is r=a/N in [r_-,r_+], h=H_f/a in [h_-,h_+]. All constants below are bounds which hold for EVERY integer N in [n,u] and every (r,h) in the cell.
 Pass 1 uses (I5) and proves p/a<1 on all cells of [0,.19]x[0,1]. Since h_K=c/z, p-a=N log c+(N/2)log<z^{-2}>+delta>=N log c (<z>=1, Jensen; delta>=0). So c<1.
 Pass 2 uses c<=1 and proves Psi^+_{r_-}(p/a)<1 on all cells. This contradicts (I2). Hence no solution other than an ellipsoid exists for n<=N<=u.
Covering: the cells have the corners r in 1e-5 Z, h in Z/400; the verifier checks on the integer grid that they cover the closed rectangle in both passes, that 116<=n<=u<=247 (range of the start values of R.1 and of
(I5)), and that every integer in [124,199] belongs to a proved group.

### R.0a One-variable facts      (exact polynomials / interval arithmetic for all N>=100: program code/scalar_facts.py)
phi(t)=(t+2)/2+3/(4t+2), M=N+2, x=t-1, w_j(t)=t^{j+1}(1+g x/M)^{-(M+j-2)} for j=0,2,4 with the parameter g=3 or 3.3.
 (S1) (t^3-t)/2-log t>=phi(t)x^2 for t>0 [the derivative of the difference is x^3/(t(2t+1)^2)].
 (S2) (t^2+t+1)^2<=5(1+t^5/4)phi(t).     (S3) (t^2+t+1)^2<=((111+69t^5)/40)phi(t).     (S4) l(t)=t(t+1)^2/phi(t) increases.
 (S5) g=3: 0<=w_2<=1, and (1-w_2)^2<=.16phi x^2 on [.75,2.3].
 (S6) g=3.3: (1-w_2)^2<=.25phi x^2 on [.75,2.3], w_2<=1.05 on [0,.75].
 (S7) g=3.3: (1-w_4)^2<=1.72phi x^2; g=3: (1-w_4)^2<=2.1phi x^2, on [.75,2.3]; w_4<=1 on [0,.75] for both.
 (S8) w_0>=1+(1-gN/M)(t^3-t)/2 on [.67,2.3]; on [0,.67] the right side lies in [0,1.4] (g=3), in [0,1.5] (g=3.3).
 (S9) g=3: w_4 increases on [0,5/3], decreases afterwards, and w_4(2.3)>w_4(l) for .5<=l<=1.055.

### R.1 Constants of the position (function `position`)
Start: delta<=2.995, alpha=1.74 (P.3 with n=116), d_0=6.25delta. L:=exp(-r_+-delta/n)<=A^{1/N}. Ten rounds of (1.3)-(1.8); each uses only bounds which are already proved. v<=v_u denotes the best bound of Var Q.
 d_0: (1.4) with v. v_u: (1.3). b_+:=1+beta(v). alpha<=min{b_+(1+(8alpha-n xi)/(2n(1+xi))+(1/2)sqrt(8v_u))^{3/2} (8alpha>n xi checked), 1+sqrt(d_0), 1+dev}.
 delta<=min{kappa d_0, n beta(v_u), u beta(v)}  [delta<=N(b_*-1); Var Q<=v_un/N in the second, N<=u in the third bound].
 (1.7) Entropy route, used only after T_0<2.3 (1.8) has been proved without it. Phi:=E_mu phi(t)(t-1)^2.
       a-H_f=log b-delta-(N-1)E_mu log t (from a=-log A-delta, H_f=(N-1)E_mu log t-log I). E_mu(t^3-t)=0, (S1), log b>=0:  (1-h)a>=(N-1)Phi-kappa|S-Id|^2.
       <P,S-Id>=bE_mu(t^3-1)P[X^2] for unit traceless P; (S2) and Cauchy: |S-Id|^2<=5C_0Phi, C_0=b_+^2A_2+b_+H_2/4, A_2>=E_mu P[X^2]^2 (R.2), H_2=8alpha^2+d_0>=E P[Y^2]^2>=bE_mu t^5P[X^2]^2.
       So  Phi<=(1-h_-)r_+n/(n-1-5kappa C_0)  (N/(N-1-x) decreases in N), and d_0 may be replaced by 5C_0Phi.
       By (S4) bE_mu t(t^2-1)^2<=b_+l(T_0)Phi=:D_0, and bE_mu t(t^2-1)^2=(N(N+4)/(N+2)^2)(1+Var Q)-1 by (1.1), so Var Q<=D_0+4(1+D_0)/(N(N+4)).
       S_ee-1=bE_mu(t^3-1)(X_e^2-1); (S3) and Cauchy: |S_ee-1|^2<=Phi(111b_+^2D_e+69b_+H_e)/40=:dev^2, D_e>=E_mu(X_e^2-1)^2 (R.2), H_e>=E(Y_e^2-Q)^2: with s=S_ee, c_4=6(N+1)(N+2)/((N+3)(N+4)), E Y_e^4<=c_4s^2 (1.9):
         E(Y_e^2-Q)^2=Var(Y_e^2-Q)+(s-1)^2<=c_4s^2-2s+1+v+2s sqrt((c_4-1)v), increasing in s>=.45, so take s=alpha, c_4 at u.
       Another bound: Phi<=v/l(3/4)+(5/2)(3/4)^{n-1}/L^n  (t(t^2-1)^2=l(t)phi(t)(t-1)^2, bE_mu t(t^2-1)^2<=Var Q, phi<=5/2 on [0,3/4]).
 (1.8) T_0>=max t: t<=h_K=c/z. The marginal of K in a direction has the peak p_0=|K cap theta^perp|/|K| and p_0^2Var>=1/12; (kappa_N/kappa_{N-1})^2>2pi/(N+1) gives b^2z^2>=pi(N+2)/(6(N+1)alpha).
       So t<=C sqrt(6alpha/pi): T_0=1.32sqrt(6alpha/pi) in pass 1, T_0=b_+sqrt(6alpha/pi) in pass 2 (C=bc<=b_+). R<=R_max:=T_0sqrt((n+2)/n).
       The same inequality gives z>=1/2 (checked: pi(N+2)/(6(N+1)b_+^2alpha)>1/4).
 (1.9) Marginal moments: E|Y_e|^j<=c_{N,j}(S_ee/2)^{j/2}, c_{N,j}=j![(N+1)(N+2)]^{j/2}/prod_{i=1}^j(N+i)<=j! (l. 2514-2521).

### R.2 A_2>=sup_{|P|=1,tr P=0}E_mu P[X^2]^2 and D_e>=sup_e E_mu(X_e^2-1)^2      (functions `A2bound`, `f0const`)
 For g in {3,3.3} let c'=g/(N+2) and consider the gauge (1-c')|x|_K+c'|x|; its radial function is t/(1+c'(t-1)), and w_j(t)=t^{j+1}(1+c'(t-1))^{-N-j}. For the law V with density
 ~exp(-gauge) polar integration gives E V^{(j)}=N(N+1)..(N+j-1)N^{-j/2}E_mu w_jX^{(j)}/U, U=E_mu w_0. V/sqrt(N+1) has covariance E_mu w_2XX^T/U.
 Take g=3. w_2<=1 (S5), so the covariance is <=Id/U. U>=1-1.4(.67)^{n-1}/L^n by (S8), E_mu(t^3-t)=0 and (1.2).
 E_mu(1-w_2)^2<=eps:=m0+.16Phi, m0=(3/4)^{n-1}/L^n (S5). (I1) for V and Cauchy for the mean E_mu w_2P[X^2]=-E_mu(1-w_2)P[X^2] give
 (2.1) E_mu w_4P[X^2]^2<=(N(N+1)/((N+2)(N+3)U))(8+eps A_2^*),  A_2^*=sup_P E_mu P[X^2]^2;    E_mu w_4X_e^4<=6N(N+1)/((N+2)(N+3)U)  (fourth moment<=6 variance^2).
 Let l=Le^{i/u}, i in {0,..,4}, l<=1.055. For l<=t<=T_0<2.3: w_4(t)>=w_4(l) (unimodal, (S9)). For t=xl, x<=1: w_4(t)/w_4(l)=x^5 exp((N+4)int_t^l 3/(N+2+3(s-1))ds)
 >=x^5e^{3l(1-x)}>=1-f_0(1-x) on [0,1]; the constant f_0 is proved by the program for l=k/200 (rounded down; the left side increases with l): for y=1-x<=1/250 from (1-y)^5e^{3ly}>=(1-5y)(1+3ly), for y>=.0039 on a
 geometric mesh (log of the left side is concave in y, so its minimum on a mesh interval is at an end point). The loss is
   f_0E_mu(1-t/l)_+P[X^2]^2<=f_0(l/L)^N/(e(N-1)l)*<P[X^2]^2>, <P[X^2]^2>=2N/(N+2)<=2, <X_e^4>=3N/(N+2)<=3, (l/L)^N<=e^i   [max_x x^{N-1}(1-x)<=1/(e(N-1))].
 With F=u(u+1)/((u+2)(u+3)U w_4^-(l)), w_4^-(l) the minimum of w_4(l) over N in [n,u] ((N+2)log(1+y/(N+2)) increases in N; the factor (1+y/(N+2))^{-2} is monotone):
 (2.2) A_2=(8F+2f_0e^{i-1}/((n-1)l))/(1-F eps) (denominator checked >1/2),   D_e=6F+3f_0e^{i-1}/((n-1)l)-1;  minimum over i.
 q_4:=max(2,A_2-2n/(n+2)). The form P->E_mu P[X^2]^2 on traceless symmetric matrices is T_4+2N/(N+2)Id, T_4=STF E_mu X^{(4)}. So its 2|2 flattening satisfies -2<=T_4<=q_4.

### R.3 Parity constants of the tilted law      (functions `wvar`, `b1const`, `parity`); CORRECTED version of l. 2721-2737
 gamma_0 in {3,3.3,3.6,4,4.6,5.4,6.5,8}, g=gamma_0/N, Omega=exp(gamma_0(1-Q)/2), dP_Omega=Omega dP/E Omega: a log-concave law with density ~exp(-g|Y|^2/2) on sqrt(N+2)K.
 (3.1) Omega>=1/R+((gamma_0-1)/2)(1-Q) for R>=c_0=.7 (.65): D=difference, R^2D'=E(R)=1+(gamma_0-1)R^3-gamma_0R^3Omega, E(1)=0, E'/R^2=3(gamma_0-1)-gamma_0Omega(3-gamma_0R^2)
       increases while gamma_0R^2<5 and is positive when gamma_0R^2>=3, and at R=1 it is gamma_0^2-3>0. So E decreases, then increases; E(c_0)<0 (checked) gives E<=0 on
       [c_0,1], E>=0 for R>=1, D>=D(1)=0. As c_0<L, (1.2) gives E Omega>=b_*(1-err), err=varpi(c_0/L)^n(n/((n-1)c_0)+(gamma_0-1)/2), b_*/E Omega<=q:=1/(1-err).
 (3.2) Cov_Omega(Y)<=b_1Id with b_1=qC_g, C_g=max_R R^3Omega=(3/gamma_0)^{3/2}e^{(gamma_0-3)/2}, since Omega<=C_gR^{-3} and E R^{-3}YY^T=b_*Id. Also
       b_1=1+q sqrt((c_wv+s_c)D_e): E_Omega Y_e^2=(b_*/E Omega)E_*(R^3Omega)X_e^2=E_Omega Q+(b_*/E Omega)E_*(R^3Omega-1)(X_e^2-1), E_Omega Q<=E Q=1 (Omega decreases in Q), and
       (R^3Omega-1)^2<=c_wR(Q-1)^2 on [.8,R_max] (interval arithmetic in the variable Q), E_*R(Q-1)^2<=Var Q; for R<.8: (R^3Omega-1)^2<=1+(C_g-1)^2, E_*1_{R<.8}<=varpi(.8/L)^nn/(.8(n-1)).
 (3.3) Let k_e,k_o be the best Poincare constants of P_Omega for even and odd functions. For E_Omega g=0, E_Omega g^2=1 let -(Delta-gY.grad)w=g with Neumann condition, V=grad w,
       t=E_Omega|V|^2=E_Omega g w. Reilly: E|DV|^2+gE|V|^2<=1 (the boundary term is >=0, K convex).
       Odd g: V is even, |E V|^2=|E gY|^2<=b_1, so t<=b_1+k_e(1-gt) and k_o=sup t<=(b_1+k_e)/(1+gk_e).
       Odd vector (tensor) fields W, x=E|W|^2, q'=E|DW|^2, z_1=|E WY^T|^2. Solve componentwise -(Delta-gY.grad)U=W, t_1=E|DU|^2. E DU=E WY^T, so t_1-z_1<=k(x-gt_1) with k=k_e
       or any larger number. x=E<DU,DW>, so x^2<=q't_1<=q'(kx+z_1)/(1+gk), hence   (3.4) x<=Hq'+z_1/k, H=k/(1+gk)   [if x>=Hq': x-Hq'<=(q'/x)z_1/(1+gk)<=z_1/k].
       If E DW=0: x^2<=q'(t_1-z_1)<=q'H(x-gz_1), so x<=Hq' and x<=Hq'-gz_1(Hq'/x)<=Hq'-gz_1.   (3.5)
       Even g: D=E DV (symmetric), W=V-DY has E DW=0, q'=E|DV|^2-|D|^2. q_0=E|DY|^2=s^2, sp:=E V.DY, 2sp=E g<DY,Y><=(8b_1q_0)^{1/2} by (I1), so p^2<=2b_1 (if p>0).
       lam:=q_0/|D|^2<=b_1; |E(V-DY)Y^T|^2>=(E(V-DY).DY)^2/|D|^2=lam(p-s)^2. (3.5) gives
         t<=H(1-gt)+2sp-(1+H/lam)s^2-g lam(p-s)^2<=H(1-gt)+p^2(1+g lam-gH)/(1+H/lam+g lam)      (maximum of the quadratic in s; main.tex prints 1-gH in the numerator).
       The quotient increases in lam: its derivative has the sign of (1+g lam)^2-gH>0 (gH<1). So with lam=b_1, p^2=2b_1, and sup t=k=k_e, k-H(1-gk)=2gk^2/(1+gk):
         gk^2/(1+gk)<=b_1^2(1+gb_1-gH)/(b_1+H+gb_1^2),  H=k/(1+gk).
       The left side increases in k, the right side decreases in H and hence in k. So the CORRECT TEST
 (3.6)   gK_e^2/(1+gK_e)>b_1^2(1+gb_1-gH_e)/(b_1+H_e+gb_1^2), H_e=K_e/(1+gK_e)
       implies k_e<K_e. It is checked by interval arithmetic for one number K_e and each integer N in [n,u]. Then H<=H_e(N)<=K_e/(1+gamma_0K_e/u), and
       k_o<=K_o:=(K_e+b_1)/(1+gamma_0K_e/u) (increasing in k_e since gb_1<1, checked).

### R.4 Slices      (functions `radial`, `slice_den`, `errj`, `slice_val`)
 Pi: unit symmetric trace-free tensor of order >=j, Pi_j=Pi[X^j,.], t_j=E_*|Pi_j|^2<=A_j, m_j>=|E_*Pi_j|^2 (m_j=0 for odd j). A_0=A_1=1, A_2 from R.2 (a family of matrices P_a with sum|P_a|^2=1).
 Trivially t_j<=N t_{j-1}, m_j<=N A_{j-1}.
 Let o>=0 be an integer, c_N=Le^{o/N}, c_-:=Le^{o/u}<=c_N<=c_+:=Le^{o/n}; u(R)=1+q_u(R-A)_+^2 with A>=max(1,c_+) and u<=R/c_+ on [A,R_max]
 (A-c_++x-c_+q_ux^2>=0 for x=R-A is concave in x: end points). Apply the Poincare inequality with K=K_e (j even) or K_o (j odd) to W=u(R)(Pi_j-D)/sqrt(R Omega), D=0 for odd j,
 D=the constant which makes E_Omega W=0 for even j. dP_Omega/(R Omega)=(b_*/E Omega)dP_*. With phi_u=u(R Omega)^{-1/2}: radial derivative N^{-1/2}(u'+(gamma_0R-1/R)u/2)(R Omega)^{-1/2};
 tangential: sum_e|d_ePi_j|^2=(j^2/R^2)(|Pi_{j-1}|^2-|Pi_j|^2/N). So
 (4.1) E_*[u^2-(K/N)(u'+(gamma_0R-1/R)u/2)^2]|Pi_j-D|^2<=Kj^2E_*(u^2/R^2)(|Pi_{j-1}|^2-|Pi_j|^2/N).
 Right side: u^2/R^2<=c_N^{-2}+(R^{-2}-c_N^{-2})_+; the bracket is >=0; in the excess drop -|Pi_j|^2/N and integrate over the whole ball, (1.2):
   c_N^2E_*(R^{-2}-c_N^{-2})_+|Pi_{j-1}|^2<=2varpi N(c_N/L)^N(j-1)!/((N-1)(N-3)c_N)<=e_j:=2varpi n(j-1)!e^o/((n-1)(n-3)c_-)   (<|Pi_i|^2>_sigma=i!N^i/(N(N+2)..(N+2i-2))<=i!).
 Left side: beta<=min over [1/3,R_max] of the bracket for K/N<=K/n (proved: for u=1 the square is largest at an end point; on [A,R_max] u and u'+(gamma_0R-1/R)u/2 increase, mesh).
   Part R<1/3: |Pi_j-D|^2<=4N^j, |gamma_0R-1/R|<=1/R: loss<=4N^jE_*1_{R<1/3}(1+K/(4NR^2))<=varpi N^jL^{-N}3^{3-N}(1/2+K/(N-3))<=1e-6 (checked at n; decreasing in N since e^{j/n}<3L).
   E_*|Pi_j-D|^2>=t_j-m_j.
 (4.2) t_j<=[beta m_j+g_j(A_{j-1}+e_j)+1e-6]/(beta+g_j/u), g_j=Kj^2/c_-^2.
   Proof: (4.1) gives beta_N(t_j-|M|^2)<=g_N(A_{j-1}+e_j-t_j/N)+1e-6 with the constants of the dimension N, M=E_*Pi_j. The right side is >=0 (t_j<=N A_{j-1}) and <=g_j(A_{j-1}+e_j-t_j/u)+1e-6, so on the left beta_N may be
   replaced by its lower bound beta and |M|^2 by m_j (if t_j<m_j the left side is negative). Solve for t_j.

### R.5 Projected odd slices      (functions `dwsup_`, `DW`, `proj`, `solve_t`)
 For odd j use (3.4) with k=K_e instead of K_o: the right side of (4.1) (with K=H_e) gets the additional term (E Omega/b_*)z_1/K_e, z_1=|E_Omega WY^T|^2=(b_*/E Omega)^2|E_*W~Pi_jX^T|^2,
 W~=u(R)R^{3/2}exp(gamma_0(1-Q)/4). With M=E_*Pi_jX^T, D_W>=sup_eE_*(1-W~)^2X_e^2: |E_*W~Pi_jX^T|<=|M|+sqrt(D_Wt_j) (duality and Cauchy). So
 (5.1) t_j<=X_j+rho_j(|M|+sqrt(D_Wt_j))^2,  X_j=(g_j(A_{j-1}+e_j)+1e-6)/(beta+g_j/u), rho_j=q/(K_e(beta+g_j/u)), g_j=H_ej^2/c_-^2;
       this is solved for sqrt(t_j) (quadratic inequality, 1-rho_jD_W>.3). Notation t_j<=tau_j(|M|^2), increasing in |M|^2. Always |M|^2<=t_j (Bessel, E_*XX^T=Id).
 (5.2) D_W: for r_c in {.70,..,.90}, r_c<.985L, m in {3,4}, p=2-2/m let C_W>=sup_{[r_c,R_max]}(1-W~)^2/(R^3|Q-1|^p) (interval arithmetic; near R=1: |1-W~|<=sup|W~'||R-1|, W~(1)=1 as A>=1).
       E_*R^3X_e^2|Q-1|^p=E Y_e^2|Q-1|^p/b_*<=(E(Q-1)^2)^{1-1/m}(E|Y_e|^{2m})^{1/m}<=v^{1-1/m}((2m)!)^{1/m}alpha/2 (Hoelder, (1.9)).
       For R<r_c: u=1, 0<=W~<=C_g^{1/2}<2 (gamma_0<=8), (1-W~)^2<=1, E_*X_e^21_{R<r_c}<=varpi(r_c/L)^nn/((n-1)r_c).  D_W=C_Wv^{1-1/m}((2m)!)^{1/m}alpha/2+this.
 (5.3) Orders>=6: |M|^2=|Pi:_3T_4|^2 (Pi[X^3,.]X^T: only T_4 contributes). Let T_4=sum_a s_a t_a x v_a be the singular value decomposition of the 1|3 flattening; t_a are orthonormal
       STF 3-tensors, sum s_a^2=|T_4|^2. |M|^2=sum s_a^2p_a, p_a=|Pi:_3t_a|^2, sum p_a<=|Pi|^2=1. For order 6 let B be the unit 3-tensor ~Pi:_3t_a (STF):
       p_a=<Pi,t_a x B>^2<=|Sym_6(t_a x B)|^2=(1/20)sum over the 20 splittings of 6 positions into 3+3; 1,9,9,1 splittings exchange 0,1,2,3 indices; the first and last terms are <=1, the
       others <=k_a=squared operator norm of the 1|2 flattening of t_a. So p_a<=(1+9k_a)/10. s_a^2k_a=sup(T_4[v_a,w,S])^2<=q_4^2 (2|2 flattening of T_4). Orders>6: apply this to the
       components in the remaining indices (the squares of their norms have the sum 1). For theta>0: |M|^2<=theta sum p_a+sum_a(s_a^2-theta)_+(1+9q_4^2/s_a^2)/10<=theta+(|T_4|^2/10)max_{y>0}(1-theta y)(1+9q_4^2y),
       the maximum is at y=(9q_4^2-theta)/(18q_4^2theta). Also |M|^2<=min(|T_4|^2,A_3). (Function `omega3`.)
 (5.4) m_4 for orders>=6: |Pi:_4T_4|^2<=|Sym_6(T_4 x B)|^2 with a unit STF 2-tensor B; 15 splittings 4+2, of which 1,8,6 have 2,1,0 common indices:
       m_4<=(|T_4|^2+8min(A_3,|T_4|^2)+6q_4^2)/15 (1|3 flattening of T_4: squared norm <=A_3, since <T_4[v],S>=E_*X_vS[X^3]; 2|2 flattening: q_4). Also m_4<=min(|T_4|^2,uA_3).
       m_k<=|T_k|^2 for orders>k (k=6,8), and m_k<=u t_{k-1}.

### R.6 Heat dissipation      (functions `heat_setup`, `heat`, `heatk`)
 k even, h=k-1, P=T_k/|T_k|, f_s=e^{s Delta}f, x=e^{-2Ns}, mu_i=i+2i(i-1)/N, l_k=k(k+N-2). G_i(x)=E_{f_s}|P[X^i,.]|^2 satisfies (tau=2Ns) G_i'=i^2G_{i-1}-mu_iG_i.
 <f_sP[X^k]>=x^{l_k/(2N)}|T_k|. Since l_k<f_sP[X^k]>=<grad f_s,grad P[X^k]>, |grad P[X^k]|^2=Nk^2(|P[X^h,.]|^2-P[X^k]^2/N), 2H_f=2int J ds, J=<|grad f_s|^2/f_s>, ds=-dx/(2Nx):
 (6.1) 2H_f>=kappa_k^2|T_k|^2int_0^1dx/D(x), kappa_k=l_k/(Nk)=1+(k-2)/N, D(x)=x^{1-l_k/N}G_h(x)-x|T_k|^2/N,    or
       D(x)=x^{1-l_k/N}G_h(x)-x|M+b_k(x)B_k|^2, M=E_*P_hX^T, B_k=(hN/(N+2k-4))E_*P_{h-1}, b_k(x)=x^{-1-(2k-4)/N}-1  (subtract the linear field M_sX, M_s=E_{f_s}P_hX^T=
       x^{l_k/(2N)}(M+b_kB_k): the tangential part of a linear field has divergence of degree <=2, which is orthogonal to f_s by balance).
 (6.2) Duhamel, with the later rates replaced by the smaller numbers mu_i+l(1+4i/N): x^{1-l_k/N}G_h(x)<=sum_{i=0}^hbinom(h,i)^2(h-i)!G_i(1)x^{i-h+(2i(i-1)-k(k-2))/N}((1-x^{d_i})/d_i)^{h-i}, d_i=1+4i/N.
       In the program d_i is taken at u ((1-x^d)/d decreases in d), the exponent correction e/N at n if e<0 and at u if e>=0. G_i(1)<=A_i for i<h; the term i=h is x^{(k-2)^2/u}t_h.
 (6.3) Cells [c/256,(c+1)/256], c>=1 (the first cell is dropped). int_cell dx/D>=(1/256)^2/int_cell D. The terms i<h are (x^{-p}-x^{d-p})^{h-i}/d^{h-i}, p>0: x^{-p}-x^{d-p} is >=0, decreasing, convex if
       0<=d-p<=1 or p(p+1)>|q||q-1|, q=d-p<0 (checked), so are its powers >=1: trapezoid rule is an upper bound of the average. x^{(k-2)^2/u} is concave ((k-2)^2<n): midpoint.
       b_k(x)<=x_c^{-1-(2k-4)/n}-1 at the left end point, |M+b_kB_k|>=(|M|-b_k|B_k|)_+, |B_k|<=(k-1)sqrt(m_{k-2}), B_4=0.
 (6.4) Let D_c=base_c+U_cT-(projection)_c be the bound of the average with t_h=T, y_c<=1/D_c, I_0=sum y_c/256, F=sum U_cy_c^2/sum y_c, J_0=sum x_cy_c^2/256. For t_h=tau<=T the average is
       <=1/y_c-U_c(T-tau), and by Cauchy sum y_c/(1-U_cy_c(T-tau)-x_cy_c|T_k|^2/N)>=(256I_0)^2/(256(I_0(1-F(T-tau))-J_0|T_k|^2/N)). Hence (rh>=r_-h_-)
         |T_k|^2<=2H_f(1-F(T-tau))/I,  I=kappa^2I_0+2r_-h_-J_0/I_0 (normal projection), I=kappa^2I_0 (linear projection), kappa=1+(k-2)/u.
       The program divides 0<=|M|^2<=tau_h(A_h) into intervals [om_a,om_b], uses |M|^2>=om_a in the linear projection and T=tau_h(om_b), and takes the better of the two projections.
 (6.5) So |T_k|^2<=2h_+r_+u/min I, and W_k/a=C_k(N)N^{2-k}|T_k|^2/a<=2h_+C_k(n)n^{2-k}(1-F(T-tau))/I with C_k(N)=l_k^2r_k^2d_k/(N^2k!) (decreasing in N).

### R.7 The fourth cumulant bound for |T_4|      (`run_cell`, loop gi)
 In R.2 with g=3 or 3.3: covariance C_V=E_mu w_2XX^T/U<=(w_2^max/U)Id, w_2^max=max_tw_2 (at t=(3-3c')/(g-3c'); it decreases in N; 1 for g=3), U>=1-1.5(.67)^{n-1}/L^n (S8).
 STF E V'^{(4)}=STF kappa_4(V')+3STF(C_V^o x C_V^o) (C^o traceless part), |kappa_4(V')|<=|C_V|_op^2sqrt(28.223N), |C_V^o|^2<=A_2E_mu(1-w_2)^2/U^2, and
 T_4=STF E_mu w_4X^{(4)}+STF E_mu(1-w_4)X^{(4)}:
 (7.1) |T_4|<=(u(u+1)/((u+2)(u+3)U))[(w_2^max)^2sqrt(28.223u)+3A_2(m0+c_2Phi)]+sqrt((m0+c_4Phi)A_44), (c_2,c_4)=(.16,2.1) for g=3, (.25,1.72) for g=3.3 (S5)-(S7),
       A_44>=E_*Pi[X^4]^2 for order 4: (4.2) with m_4=min(|T_4|^2,uA_3). Iterated three times from the bound of (6.5).

### R.8 The tail of degree >=k, k=10,12      (functions `gker`, `tail_T`, `omegak`, `ent_tail`)
 B_k=(Delta F)^2 restricted to even degrees>=k (F=spherical section transform, F f=z). (8.0) Sum_{j>=k}W_j=<(f-1)B_k(f-1)>.
 Kernel majorants (main.tex l. 2892-2956). The kernel of F^2 is g_N(1-t^2)^{-1/2}=g_N sum_{j even}c_jt^j, t=theta.theta', c_j=2^{-j}binom(j,j/2), g_N=B(1/2,(N-1)/2)/B(1/2,(N-2)/2)<1. As
 Delta t^j=j(j-1)t^{j-2}-l_jt^j and c_{j+2}/c_j=(j+1)/(j+2), the kernel of Delta^2F^2 has the coefficients g_Nc_j{(1-(N-4)j)^2-2(N-4)(j+1)^2}, and 0<=(1-(N-4)j)^2-2(N-4)(j+1)^2
 =(N-4)(N-6)j^2-6(N-4)j-2(N-4)+1<=(N-4)(N-6)j^2 for j>=10. t^j is a positive semidefinite kernel with degrees <=j; so on the degrees >=k only the powers j>=k matter, and
 B_k<=(N-4)(N-6)w_k'F_k((theta.theta')^2) as operators, w_k'=k^2c_k, for every F_k=sum_{i>=0}p_is^{k/2+i} with p_i>=w'_{k+2i}/w'_k, also after adding a polynomial of degree <k/2 in s for which
 F_k has nonnegative multipliers in the degrees 0,..,k-2:
   ker 0: F_k=s^{k/2}(1-3s/4)(1-s)^{-5/2} [coefficient (3/2)_i/i!(1+i/6) of s^{k/2+i}; it dominates w'_{k+2i}/w'_k because the quotients of consecutive coefficients satisfy
          (j+2)(j+1)/j^2<=(i+3/2)(i+7)/((i+1)(i+6)), j=k+2i, i.e. i^2+17.5i+64.5>=0 for k=10 and 2.5i^2+32.5i+105>=0 for k=12],
   ker 1 (k=10, N<=126) and ker 2 (k=10, N<=155): the corrected kernels F_c of the text with N_0=126, 155; exact check of the coefficients, of the multipliers in the degrees 0,..,8 in dimension N_0 (a positive
          semidefinite polynomial kernel stays so on smaller spheres; the rest of the series is positive) and of |F_c|<=F[1-(1-s)^m]^3+affine function, m=4 resp. 5: code/check_kernels.py.
 Schur test: |f^{1/2}B_kf^{1/2}|<=T:=(N-4)(N-6)w_k' sup_e E_mu|F(X_e^2/N)|. With q=|Y_e|/sqrt N, h^2=R^2-q^2, y=q^2/h^2: E_mu F(X_e^2/N)=(1/b_*)E R^{-1}F(q^2/R^2)<=E h^{-1}g(q^2/h^2),
   g(y)=y^{k/2}(1+y/4)(1+y)^{1-k/2} (ker 0), times (1-(1+y)^{-5})^3 (ker 2, plus the additive term (300+1100*155/N)/155^5),
   g(y)=y^5(100+83y+13y^2)(1-(1+y)^{-4})^3/(100(1+y)^5) (ker 1, plus (280+900*126/N)/126^5). All g are increasing and convex (code/check_kernels.py).
 (8.1) For l<=1, l<=h, R<=R_max: h^{-1}g(q^2/h^2)<=Omega l^{-1}e^{1.5(l^2-1)}e^{1.5q^2}g(q^2/l^2), Omega=e^{1.5(1-Q)}. Indeed 1/2+y g'/g>=(a_1+a_2/(1+y))/2 with (a_1,a_2)=(3,k-2) [ker 0,2: the
       factor (1-(1+y)^{-5})^3 decreases in h], (2.6,8.4) [ker 1]; integrating the logarithmic derivative in h^2 from l^2, x=h^2-l^2, it suffices that
       a_1log(1+x/l^2)-a_2log(1-x/R_max^2)>=3x, and the derivative of the left side is >=(sqrt a_1+sqrt a_2)^2/(l^2+R_max^2)>=3 (checked with l<=1).
       For h<l: h^{-1}g(q^2/h^2)<=(l/h)^bl^{-1}g(q^2/l^2), b=k+1 (g/y^{k/2} decreases), b=17 for ker 1 (g/y^8 decreases), b=17 for ker 2 (1-(1+y)^{-5} is concave: at most three more powers of y);
       and l^{-1}g(q^2/l^2) is <= the right side of the first inequality.
 (8.2) Strips x_{i-1}<=q<=x_i, x_i=i/50, i<=115 (q<=R_max<2.3), l_i=Le^{-d_i/N}. The density of (q,h) is <=2(N-1)varpi(kappa_{N-1}/kappa_N)h^{N-2}L^{-N}<=.31sqrt N(N-1)h^{N-2}L^{-N}
       ((kappa_{N-1}/kappa_N)^2<=(N+1)/(2pi); checked). So the excess for h<l_i is at most (.31sqrt N/50)(b/(N-1-b))sum_ie^{-d_i}l_i^{-2}g(x_i^2/l_i^2).
 (8.3) Main part: on each strip B_i(s)=l_i^{-1}e^{1.5(l_i^2-1)}g(s/l_i^2) is convex and increasing in s=q^2; v_i=the larger of the adjacent values at s_i=x_i^2; b_j=max(b_{j-1},(v_{j+1}-v_j)/(s_{j+1}-s_j)), b_{-1}=0.
       B(s)=v_0+sum(b_j-b_{j-1})(s-s_j)_+ is increasing, convex and >=B_i on strip i. Under P_Omega (gamma_0=3) the density of |Y_e| divided by exp(-tx-1.5x^2/N) is log-concave (Prekopa). Let t be such
       that the law ~exp(-tx-1.5x^2/N), x>0, has second moment >=1.0001>=b_1(gamma_0=3) (table cert/cmp.txt, code/cmp_table.py, with a lower bound B_* of its integral). The difference of the two
       densities has at most the signs -,+,-; subtract from an increasing convex function of x^2 its secant through the sign changes: the comparison law gives the larger expectation. Apply this to
       e^{1.5q^2}B(q^2); E Omega<=1+2Var Q (e^x-1-x<=.881x^2 for x<=1.5). With lam=t sqrt N:
         E Omega e^{1.5q^2}B(q^2)<=((1+2v)/(tB_*))[v_0+sum_j(b_j-b_{j-1})e^{-lam x_j}(2x_j/lam+2/lam^2)].
 (8.4) From T to entropy: psi(x)=int_0^1(1-v)/(1+vx)dv=((1+x)log(1+x)-x)/x^2, H_f=<(f-1)^2psi(f-1)>, 1/psi concave. For x_0=e^i-1, p_i=psi(x_0), p_i'=-psi'(x_0): 1/psi(f-1)<=((p_i-e^ip_i')+p_i'f)/p_i^2, so
       sum_{j>=k}W_j<=H_f[p_i'T+(p_i-e^ip_i')omega_k]/p_i^2, omega_k=(l_kr_k)^2=|B_k| (decreasing in the degree and in N; both coefficients checked positive); also sum_{j>=k}W_j<=<f,B_kf><=T.
       Divided by a: factor h_+, resp. 1/(r_-n).

### R.9 Support function against radial function, and the determinant      (cell.hpp `final`, rowlp.hpp)
 Notation: W_4,W_6,..,W_tail denote now bounds of W_j/a, lam_k=l_k/N=k(1+(k-2)/N), kap_k=1-(N-2)/l_k. G=sum W_k/lam_k, V=sum W_k/lam_k^2, W=sum W_k(1-1/l_k)^2 (tail: weight 1 and lam at its first degree),
 E=W_tail+sum_{k>=6}W_kkap_k. Then <|grad z|^2><=aG/N, <(z-1)^2><=aV/N^2, <(Delta z+z-1)^2><=aW, <|D_Sz|^2>=sum W_kkap_k (Bochner).
 (9.1) H^2<=Z. Let theta be an outer normal of K at the boundary point t(e)e: h_K(theta)=t(e)<e,theta>, so H(e)=c/t(e)=<e,theta>z(theta)<=z(theta)=|K cap theta^perp|/(kappa_{N-1}I).
       A symmetric 1/(N-1)-concave density with variance s^2 has peak p_0 with p_0^2s^2<=N^2/(2(N+1)(N+2)) (double cone). So H^2<=(kappa_N/kappa_{N-1})^2N^2/(2(N+1)b^2S_{theta theta}), and
       (kappa_N/kappa_{N-1})^2<4pi/(2N+1). Finally b^2S_ee>=1-dev, and b^2S_ee>=b^{3N/(N-1)}A^{3/(N-1)}>=e^{-3a/(N-1)} (power mean, delta<=N log b). So
       Z=pi(2N^2/((2N+1)(N+1)))min(e^{3r_+N/(N-1)},1/(1-dev)) (program: Z>=3).
 (9.2) d=H-z>=0, w=min(1,z^{p_0}), p_0>=4, F=wd. J contains Htheta+grad H and lies in the supporting half space at z theta: z d<=grad z.grad H. Multiply by w, integrate by parts and drop -w'd|grad z|^2:
       <F><=<|grad z|^2>-<F(Delta z+z-1)>. Moreover F^2<=|grad z|^2(Z-(1+F)^2): |grad H|^2<=Z-H^2; for z>=1 clear; for z<1 one needs z^{2p_0-2}(Z-(z+d)^2)<=Z-(1+z^{p_0}d)^2 for 0<=d<=sqrt Z-z:
       the d^2-coefficient of the difference is z^{2p_0-2}(1-z^2)>=0, its constant term >=(1-z^{2p_0-2})(Z-p_0/(p_0-1)), the linear loss 2z^{p_0}(1-z^{p_0-1})d<=(1-z^{2p_0-2})z(sqrt Z-z)
       <=(1-z^{2p_0-2})Z/4, and 3Z/4>=p_0/(p_0-1).
       Let t'=N<F>/a, s'=N<F^2>/a. Cauchy (Delta z+z-1 has mean 0): (t'-G)_+^2<=NW(s'-rt'^2). Jensen with weight F^2 for the increasing convex function 1/(Z-(1+F)^2) and <F^3><F>>=<F^2>^2: s'<=G(Z-(1+s'/t')^2).
       With b(t')=r_-t'^2+(t'-G)^2/(NW), b(t')/t' increasing for t'>=G: if F_0>G and b(F_0)+G(1+b(F_0)/F_0)^2>GZ then t'<F_0.
 (9.3) L'=J^o has support function 1/z. For eps>0, eta=1/(1+eps), xi=1-eta, U(x)=-log(1-x)-x, q=p_0, B=<w>:
       p<=4N<(z-1)^2>+q^2<(z-1)^2>/B^2+(1/B)[Nq<(z-1)^2>+<|grad z|^2>+N xi<wd>+<sum_iwU(tau_i)>], tau_i=min(d_i/z,1)/(1+eps z), d_i the eigenvalues of D_Sz.
       Proof: support function Q'=1/z+eps of L'+eps B_2; its boundary point y=Q'theta+grad Q' has gauge <=1+eps H in L'; Jacobian of theta->y/|y| is Q'det(D^2Q'+Q')/|y|^N; so
       A(L')>=<((1+eps z)/(z(1+eps H)))^Nprod(1-tau_i)> (D^2(1/z)>=-D_Sz/z^2 and D^2Q'+Q'>=eps). -log of the first factor is <=N(z-1+xi d):
       for z<=1 log[z(1+eps H)/(1+eps z)]=log(z+eps z d/(1+eps z))<=z-1+xi d, for z>=1 split off log z<=z-1 and use eps/(1+eps z)<=xi. Jensen with density w/B (entropy<=Var(w)/B^2<=q^2<(z-1)^2>/B^2),
       -log(1-tau)=tau+U(tau), tau_i<=d_i/(z(1+eps z)), integration by parts with (w/(z(1+eps z)))'>=-1, <w(z-1)><=q<(z-1)^2>, and (N/2)log<z^{-2}><=4N<(z-1)^2> as z>=1/2.
 (9.4) wU(tau_i)<=U(eta min(d_i,1)) if q>=4 and qU(eta)>=eta^2+eta^2/(1-eta). Proof. z>=1: tau_i lies between 0 and eta min(d_i,1), U is monotone on both half lines. z<1, d<0:
       tau=eta d psi, psi=(1+eps)/(z(1+eps z))<=z^{-2}, U(-la y)<=la^2U(-y) for la>=1, so z^qpsi^2<=1. z<1, d>=z: tau=s:=1/(1+eps z), U(eta min(d,1))>=U(eta z); the logarithmic derivative in log z of
       z^qU(s)/U(eta z) is q-s^2/U(s)-x^2/((1-x)U(x)), x=eta z, >=q-eta^2/U(eta)-eta^2/((1-eta)U(eta))>=0 [U(x)/x^2 increases, (1-x)U(x)/x^2=int_0^1(1-x)v/(1-vx)dv decreases], and the quotient is 1 at z=1.
       z<1, 0<d<z: U(eta d)-z^qU(eta d psi)=sum_{m>=2}(eta d)^m(1-z^qpsi^m)/m; the coefficients change sign once from + to -, so if it is >=0 at d=z (just proved) it is >=0 for smaller d.
       (The program uses the stronger condition p_0U(eta)>1+eta^2/(1-eta).)     B>=1-(p_0/2)sqrt(r_+V/N) since 1-w<=p_0(1-z)_+ and <(1-z)_+>=<|z-1|>/2.
 (9.5) Rows. Let U(eta min(d,1))<=Yd^2+Bdh+Xh^2+Jdh^2+Ph^3+Ch^4 for all real d,h, with J>=0, C>0. Let D_S=sum_{i>=4}D_i be the spherical Hessian of z (extended by 0 on the normal line; D_i: part of degree i) and
       H_4=L_4T_4[theta,theta,.,.], L_i=r_id_i/(N^{i/2}(i-2)!), r_{i+2}=-((i+1)/(i+N-1))r_i, r_0=1, d_i=N(N+2)..(N+2i-2). Weight the inequality for the pairs (d,h) of eigenvalues of D_S and H_4 with the squared overlaps of
       the eigenvectors, sum and average. With [A]:=<tr A>/<|(Delta z)_4|^2> and the actual value W_4=<|(Delta z)_4|^2>/a one gets (Y>0)
         (1/a)<sum U(eta min(d_i,1))><=W_4(Y kap_4+B[D_SH_4]+X[H_4^2]+J[D_SH_4^2]+P[H_4^3]+C[H_4^4])+YE.
       Constants (l. 3046-3056; m_2,m_3,m_4 have here this meaning only): phi_1(s)=1-10/s+36/(s(s+2)), m_2=(3/4)/(1-6/(N+4)+16/((N+4)(N+6))), L_4=3(N+2)(N+4)(N+6)/(2N(N^2-1)), m_3=4L_4m_2/(N+4),
       m_4=m_2L_4^2/(2(N+4)(N+6)), |L_6|=15d_6/(24N^3(N-1)(N+1)(N+3)), c_6=12|L_6|m_2phi_1(N+8)/((N+4)(N+6)). Put P=T_4/|T_4|, u=tr T_4^3/|T_4|^2 (2|2 flattening; u in [-2,q_4]), v_6=<T_6,T_4:_1T_4>/|T_4|^2,
       tau=E_*|P[X^3,.]|^2, omega=|M|^2, M=E_*P[X^3,.]X^T=T_{1|3}T_{1|3}^T/|T_4|.
       Identities: [D_SH_4]=3/4, [H_4^2]=m_2, [H_4^3]=m_3u, [D_SH_4^2]=m_3phi_1(N+6)u-c_6v_6, [H_4^4]=(m_4/|T_4|^2)(8S_1+16S_2+36S_3).
         Proof: the averages are multilinear in the tensors, so it suffices to insert powers of null vectors and to count pairings; this is done in rational arithmetic for every N in [116,247] by code/trace_identities.py.
         (D_i with i>=10 does not contribute to [D_SH_4^2]: an index of T_i would be contracted with another index of T_i.) S_1, S_2, S_3 are the contractions of four copies of T_4 with edge multiplicities (3,1,0),
         (2,2,0), (2,1,1): S_1=tr(T_{1|3}T_{1|3}^T)^2=|T_4|^2omega, S_2=tr T_4^4<=q_4^2|T_4|^2 (2|2 flattening, spectrum in [-2,q_4], q_4>=2), |S_3|<=|T_4^2|^2=S_2 (Cauchy). So [H_4^4]<=m_4(8omega+52q_4^2).
         v_6=tau-9Nu/(N+8)-6N^2/((N+2)(N+4)): E_mu X^{(6)}=T_6+(N/(N+8))sum_15 delta T_4+(N^2/((N+2)(N+4)))sum_15 delta delta delta (take one trace, E_mu X^{(4)}=T_4+(N/(N+2))sum_3 delta delta, T_2=0);
         contract with P:_1P: only pairings between its two groups of three indices survive, 9 single ones with the value tr(P^2T_4)=u and 6 complete ones with the value |P|^2=1.
       Result: (1/a)<sum U(eta min(d_i,1))><=W_4(S_0'+8Cm_4omega-Jc_6tau)+YE,
         S_0'=Y kap_4+3B/4+m_2X+6Jc_6N^2/((N+2)(N+4))+[J(m_3phi_1(N+6)+9Nc_6/(N+8))+Pm_3]u+52Cm_4q_4^2 (for u the worse end point of [-2,q_4] is taken).
       For each interval of omega (R.6) W_4<=min(C_4|T_4|^2/(n^2r_-n), w(1-F(T-tau))), 0<=tau<=T: the product with the decreasing affine function of tau is bounded by the maximum of a concave quadratic
       (vertex or end points) and by its value at the crossing point of the two bounds of W_4.
 (9.6) Proof of a row (verify_row): poly-U=C(h^2+Ph/(2C)+td)^2+a_1h^2+(B-Pt)dh+(Y-Ct^2-U/d^2)d^2, a_1=X-P^2/(4C)+(J-2Ct)d. For every interval of d (mesh 1/8 on [-10,10], bisected) one t is chosen such that a_1>0 and
       4a_1(Y-Ct^2-r)>(B-Pt)^2 at both end points (a_1 is affine in d), r=max of U(eta min(d,1))/d^2 on the interval (it increases for d<=1 and decreases for d>=1). For |d|>=10: t=J/(2C).
 (9.7) Final bound, for every N in [n,u] separately:
       p/a<=y:=[(G+p_0V)/N+W_4(..)+YE+xi F_0]/B+V[(p_0/(BN))^2+4/N].   Pass 1: y<1.   Pass 2: y+log(1+.965r_-y)/(2r_-)<1 (593y/400<1 if r_-=0).

## Erratum to main.tex used here
l. 2731-2737, hence the test l. 2723-2726: the maximum over s of 2sp-(1+H/lam)s^2-g lam(p-s)^2 is p^2(1+g lam-gH)/(1+H/lam+g lam); main.tex prints p^2(1-gH)/(1+H/lam+g lam). The correct test is (3.6); with g/b_1 in place of g b_1
(allowed since b_1>=1) it reads gK_e^2/(1+gK_e)>(b_1^2+g b_1-gH)/(b_1+H+g). The weaker test l. 2717-2720 is right.
l. 2575: a-H_f=log b-delta-(N-1)E_mu log t (printed: n log b). Harmless.
