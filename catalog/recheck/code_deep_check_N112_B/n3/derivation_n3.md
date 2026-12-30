Curated by Paata Ivanisvili

# n=3: proofs of the inequalities used by the certificates

Everything below is what `v4.cpp` uses. "Text" means arXiv:2612.41854v1; only the area identity (Lemma 7.1), the curvature identities (div1),(div2),(swap),(Schange),
their approximation argument (Section 8.5) and the expansions for (Vbox) are taken from there. The rest is proved here.

## 0. Setting
K=-K in R^3, h=h_K, rho=radial function, <.>=mean over S^2, (Ff)(u)=mean of f over the great circle orthogonal to u. area(K cap u^perp)=pi F(rho^2)(u).
A linear image gives <rho^2>=1 and 5 Cov(Unif K)=s^2 Id, that is <rho^5 u u^T>=(s^2A/3)Id with A=<rho^3>; in particular <rho^5>=s^2A and Pi_2(rho^5)=0.
f=rho^2, X=f-1, z=Ff, hz=c (the hypothesis), V=<X^2>. x=1/rho (support function of K^o), y=1/h (radial function of K^o), so z=cy.
p=grad x, q=grad y, kappa=p.q, R^2=x^2+|p|^2, 1/S^2=h^2+|grad h|^2=1/y^2+|q|^2/y^4. So |p|^2=R^2-x^2, |q|^2=y^4/S^2-y^2.
All functions are Lipschitz, gradients exist a.e.

## 1. Initial domain
* k. For a unit vector u let M(t)=area(K cap (tu+u^perp)), 0<=t<=h(u). sqrt(M) is concave and even, so M is nonincreasing and M(0)/3 h <= int_0^h M dt <= M(0)h.
  M(0)h=pi c is the same for all u and int_0^h M=vol/2=2 pi A/3. So I:=2A/(3c) lies in [1/3,1] and there is a unique k in [0,1] with I=I_0(k)=1-k+k^2/3. Hence c=C(k)A, C=2/(3I_0).
* Radii. psi(v)=sqrt(M(hv)/M(0)) is concave on [0,1], psi(0)=1, int psi^2=I_0(k). Put J=int v^2 psi^2. 5 Cov=s^2 gives h^2=s^2 I_0/(5J).
  Compare with psi_1=1-kv (same integral of the square): psi-psi_1 is concave and 0 at v=0, so it changes sign at most once, from + to -; hence J<=int v^2(1-kv)^2=I_2=1/3-k/2+k^2/5.
  Compare with psi_2=1 on [0,b], (1-v)/(1-b) on [b,1], b=(3I_0-1)/2 (same integral): psi-psi_2<=0 on [0,b], concave on [b,1], >=0 at 1: one change from - to +; hence J>=J_2=(1+2b+3b^2+4b^3)/30.
  So s l(k)<=h<=s H_0(k), l^2=I_0/(5I_2), H_0^2=I_0/(5J_2)=2(1+2b)/(1+2b+3b^2+4b^3). min rho=min h and max rho=max h, so the same bounds hold for rho.
* l increases: I_0'I_2-I_0I_2'=1/6-(8/45)k+k^2/30>0 on [0,1]. H_0 increases (it decreases in b, and b decreases in k): (1+2b)(2+6b+12b^2)-2(1+2b+3b^2+4b^3)=6b+18b^2+16b^3>=0.
* Nonballs. <rho^2>=1 gives min rho<1, so s l(k)<1. <rho^3(rho^2-s^2)>=0 gives max rho>s, so H_0(k)>1. By Santalo and Jensen 1/c=<1/h><=<h^-3>^(1/3)<=<rho^3>^(-1/3)<=1, so c>=A^(1/3)>1. s>1 by Jensen.
  l(k)>=l(0)=sqrt(3/5) gives s^2<5/3<(13/10)^2.
So all nonballs have (k,s) in [0,1]x[1,13/10], c=C(k)A>1, r_*=min rho in (0,1). This is the root box of cover3.py. (H_0(k)>1 means k>.26275, l(k)<1 means k<.60961.)
No certificate restricts r_*: each one holds for all r_* and for all c compatible with its cell.
* (Vbox): A-1=<j_1(rho)X^2>, (s^2-1)A=<g_1(rho)X^2>, g_1(t)=t+1/(1+t) increasing, j_1(t)=(t+1/2)/(1+t)^2 decreasing. With L<=rho<=H this gives V_-<=V<=V_+ and A_-<=A<=A_+.
  The verifier shrinks the k-interval of a cell by c=C(k)A, A in [A_-,A_+], c>=1 (and by the sector, Section 5).

## 2. Relations
(P) Pointwise a.e. xu+p in K^o and hu+grad h in K, so (xu+p).(hu+grad h)<=1. With grad h=-q/y^2: kappa>=y(x-y). Also kappa<=|p||q|, R<=1/L, S>=1/H, and x>=y because rho<=h. So a:=1/H<=S<=y<=x<=R<=1/L=:b.
(S) F acts on harmonics of even degree j by r_j=P_j(0): r_0=1, r_{j+2}=-(j+1)/(j+2) r_j. Z:=cy-1=z-1=FX, so <Z>=0, Z_j=r_jX_j, <Z^2><=V/4. For Lipschitz F_a with G_j=(<Pi_jF_a Pi_jF_b>)>=0:
    <F_aF_b>=<F_a><F_b>+sum_{j>=2}G_j[a,b],  <grad F_a.grad F_b>=sum_j j(j+1)G_j[a,b].
(T) Convexity tests in (x,y). x and h are support functions, so Delta x+2x and Delta h+2h are nonnegative Radon measures (sum of the principal radii). Let G1,G2>=0 be polynomials on the triangle a<=y<=x<=b.
    G1(x,y) is Lipschitz and >=0. Integration by parts gives  0<=int G1 d(Delta x+2x)=<2xG1-p.(G1_x p+G1_y q)>=<2xG1-G1_x|p|^2-G1_y kappa>.
    y^2G2(x,y) is Lipschitz and >=0, grad h=-q/y^2:  0<=int y^2G2 d(Delta h+2h)=<2hy^2G2+(q/y^2).grad(y^2G2)>=<2yG2+(2G2/y)|q|^2+G2_x kappa+G2_y|q|^2>.
    (Partial integration of a measure Delta x against a Lipschitz function: mollify the function; x is Lipschitz, so grad x is bounded and the gradients converge weakly* in L^infinity.)
    G1,G2 are written with nonnegative coefficients in the Bernstein basis of the triangle, in l1=(b-x)/D, l2=(x-y)/D, l3=(y-a)/D, D=b-a. In ball certificates
    G=l2 P_0+((x-1)/D)^2P_1+((y-1)/D)^2P_2 with P_i of this kind; so G>=0 and G=0 at x=y=1.
(A) Area identity of the text for (support,radial)=(x,y) and (h,rho), surface area divided by 4 pi written in two ways:
    <x^2-|p|^2/2-y^3/S>=0 and <h^2-|q|^2/(2y^4)-R/x^3>=0. Equalities, so their multipliers a1,a2 have free sign.
(C) Curvature identities. phi^1,phi^2,psi^1,psi^2 are polynomials in (F-1,R_F-1) of degree dc. Take (div1) with phi^1 and (div2) with phi^2 for F=x, w=R^2-x^2, and the same with psi^1,psi^2 for F=h, R_h=1/S, w_h=R_h^2-h^2.
    Move the dS_x and dS_h terms to the other body by (Schange) and dP_h,dD_h to the coordinates of x by (swap): dP_h=dD_x/(x^2R^4), dD_h=dP_x/(x^4R^2), (h,R_h)=(1/R,1/x). The sum is
      <N_1(x,R)+N_2(y,S)>=int c_P dP_x+int c_D dD_x,
      N_1=(2x^2-w)phi^1-xw phi^1_1+4xw phi^2-w^2 phi^2_1-(R/x^3)[2psi^1+w_h psi^1_2/R_h](1/R,1/x),   N_2=the same with the two bodies exchanged,
      c_P=phi^1_1+phi^2+(1/(x^4R^2))[h psi^1_2/R_h+3psi^2+w_h psi^2_2/R_h](1/R,1/x),   c_D=x phi^1_2/R+3phi^2+w phi^2_2/R+(1/(x^2R^4))[psi^1_1+psi^2](1/R,1/x).
    dP_x,dD_x>=0. If c_P,c_D>=0 on the triangle a<=x<=R<=b, then <N_1+N_2> >=0 for smooth pairs, hence for all bodies with radii in [L,H] by Section 8.5 of the text
    (N_1,N_2 are continuous in (x,grad x), (y,grad y); strong H^1 convergence and uniform bounds). Checked numerically: test_curv.py, 8 bodies, all monomials of degree <=4, relative error 3e-11.
(R) Radii from V. If min rho=r at w0, K lies in the slab |x.w0|<=r, so rho<=r/t, t=|u.w0|, and V>=int_r^1(1-(r/t)^2)^2dt=1-8r/3+2r^2-r^4/3 (decreasing in r).
    If max h=M at w1, then h>=Mt, z=c/h<=c/(Mt); with tau=c/M<1: 1-tau^2+2tau ln tau=int_tau^1(1-tau/t)^2dt<=<(z-1)^2>=sum r_j^2|X_j|^2<=(9/64)V+(7/64)V_2, V_2=|X_2|^2.
    Pi_2 rho^5=0 gives (5/2)|X_2|=|Pi_2 g|, g=(1+X)^(5/2)-1-(5/2)X, 0<=g<=(15/8)H X^2, |Pi_2 g|<=sqrt5<g>; so V_2<=5(3HV/4)^2.

## 3. Lemma R (axial certificates for min rho and max h; `axial` in v4.cpp, search in ax.py)
t=|u.w0| is uniform on [0,1]; bar=mean over the azimuth; P2=(3t^2-1)/2. Common facts: <rho^2-1>=0; <rho^5P2(t)>=0 for every axis; <v^2rho^3-rho^5> >=0 when s<=v.
Band means. For 0<e<1 let q(t)=t/sqrt(t^2-1+e^2) if t^2>1-e^2 and 0 otherwise. On the circle orthogonal to u one has |v.w0|=m|cos phi|, m=sqrt(1-t^2), and
(2/pi)int m cos phi/sqrt(m^2-(1-e^2)-m^2 sin^2 phi) d phi=(2/pi)(pi/2)=1 if t<e, and Fq=0 if t>=e. F is self-adjoint, so
  int_0^e Xbar dt=<X.Fq>=<FX.q>=int_0^e (zbar-1)(sqrt(1-e^2+w^2)) dw   (w^2=t^2-1+e^2).
(F) Suppose min rho=r'<=r at w0. Then rho<=r'/t<=r/t. For t>=r'/H: h<=r't+sqrt(H^2-r'^2)sqrt(1-t^2) (support function of slab cap ball), increasing in r', so for t>=r/H
    z>=c_0/(rt+sqrt(H^2-r^2)sqrt(1-t^2)); this is increasing in t. Used for 1-e^2>=(r/H)^2.
(T) Suppose max h=h'>=h0 at w1. Then h>=h't>=h0 t and z-1<=c_1/(h0 t)-1. K contains +-h'w1 and the ball LB, so by polarity 1/rho<=t/h0+sqrt(1/L^2-1/h0^2)sqrt(1-t^2) for t>=L/h0.
Certificate: real al,be, b_i>=0 (at e_i) with, l(t)=sum_{e_i>t}b_i,
    int_0^1 max_rho[v^2rho^3-rho^5+al(rho^2-1)+be P2(t)rho^5 +- l(t)(rho^2-1)]dt-sum b_iZ_i<0      (+ for F, - for T),
the maximum over the admissible rho (F: L<=rho<=min(H,r/t); T: max(L,hull)<=rho<=H), Z_i a lower sum of int_0^{e_i} of the bound of +-(zbar-1). The left side is >=0 for a body as in (F), (T). So min rho>r, resp. max h<h0.
The certificates of a cell are applied one after the other; each may use the radii, V_+-, c_0, c_1 obtained before.

## 4. The joint test
Functions (a subset may be used): x-type X, U=x-1+X/2, C3=100(x-1)^3, C4=1000(x-1)^4; y-type T=h-2m0+m0^2y, S3=100(y-1/m0)^3; Z=cy-1; G=x^-5-g_b.
Phi_c = F^T T0 F+(grad F)^T T1 grad F [G not in T1] + (mX0+mX1(c-c_0))X+(mZ0+mZ1(c-c_0))Z+sum mu_fF_f+m_3(x^-3-1)+m_5(x^-5-1)+k_0+(T)+(A)+(C), a function of (x,y,R,S,kappa) and c.
* Degree j>=2. The contribution is tr(M_jG_j), M_j=T0+j(j+1)T1 written in the coordinates (X,U,C3,C4,T,S3,G) by Z_j=r_jX_j. Required: M_j>0 for even j>=4, and for j=2 without the row of G (Pi_2 rho^5=0).
  T0,T1 do not depend on c. j<=400 one by one. For j>400 divide by j(j+1) and eliminate G; the result is affine in (xi,xi^2,tau), xi=r_j, tau=1/(j(j+1)). |xi|<=xb and the parabola lies in the triangle
  (-xb,xb^2),(0,-xb^2),(xb,xb^2), so positivity at these three points with tau=0 and tau=1/(402*403) suffices.
* Degree 0. <X>=<Z>=0. The means m_f of the other functions lie in [lo_f,hi_f]: U=(rho+2)/(2rho(1+rho)^2)X^2 (decreasing in rho), C3=100(x-1)x^4/(1+x)^2X^2 (increasing for x>.7584), C4=1000((x-1)x^2/(1+x))^2X^2,
  T=m0^2h(y-1/m0)^2, S3=100(y-1/m0)(y-1/m0)^2, <(y-1/m0)^2>=<Z^2>/c^2+(1/c-1/m0)^2<=V/(4c_0^2)+max(1/c-1/m0)^2.
  T0_GG<G>^2>=0 is dropped. The rest is a quadratic polynomial in the m_f and affine in (A,s^2A), which runs over a trapezoid. At its four corners the matrix of
  [rest-sum nu_f(m_f-lo_f)(hi_f-m_f)] in (1,m), nu_f>=0, must be positive definite. Then <Phi_c> >0.
* Pointwise. Phi_c<0 on the set (P) for all c in [c_0,c_1]. Phi_c is linear in (c,c^2); it suffices to check the three Bernstein points (c_0,c_0^2),((c_0+c_1)/2,c_0c_1),(c_1,c_1^2).
Then 0<<Phi_c><0, a contradiction: the cell contains no nonball (and no ball either).
The three Bernstein points are treated together, because N_X, N_Y and the cells do not depend on c.
Products 10^(i+j)(x-1)^i(y-1/m0)^j, (i,j)=11,21,12,22, are allowed as further functions F_f (their gradients have a p- and a q-part; |mean|<=k max|x-1|^(i-1) max|y-1/m0|^(j-1)(<(x-1)^2><(y-1/m0)^2>)^(1/2),
(x-1)^2<=b^4/(1+b)^2 X^2). Both verifiers can read them; the present list does not use them.
Pointwise proof in v4.cpp: Phi=P0(x,y)+B(x,y)kappa+[C_p|p|^2+N_X(x,R)]+[C_q|q|^2+N_Y(y,S)]. For th>=0 and et>0
  B kappa=(B+th)kappa-th kappa<=|B+th|(et|p|^2+|q|^2/et)/2-th y(x-y),
so Phi<=[P0-th y(x-y)]+f(R)+g(S), and the maxima over R and S separate. th,et are chosen anew for every cell in (x,(x-y)/(x-a)), every block in (R,S) and every Bernstein point.
Only R,S with |p|^2>=(y(x-y))^2/max|q|^2 and |q|^2>=(y(x-y))^2/max|p|^2 occur; the verifier cuts the (R,S)-square accordingly.
Second verifier w4.cpp: th=max(0,-B) and et=|q|/|p| at the centre of a pair of pieces, coordinates (x,x-y,R,S), pairs of pieces with |p||q|<y(x-y) are dropped.

## 5. Sectors
e=(1-1/c)/V is a positive number for every nonball. A sector cell is (k-interval)x(s-interval)x[e_0,e_1]; e_1 may be infinity. Because <y>=<z>/c=1/c, solutions in the sector satisfy <(1-y)-e_0X^2> >=0 and <e_1X^2-(1-y)> >=0.
Phi_c may contain n_1[(1-y)-e_0X^2]+n_2[e_1X^2-(1-y)], n_1,n_2>=0 (n_2=0 if e_1=infinity). c-range: 1/(1-e_0V_-)<=c<=1/(1-e_1V_+). Kind `sect`: otherwise as in Section 4.

## 6. Ball certificates (kind `ball`, s from 1)
Now c_0=1, m0=1, g_b=1, m_3=m_5=k_0=mu_f=0, and G1,G2 vanish at x=y=1. At the ball point x=y=R=S=1, |p|=|q|=0 all pieces of Phi_1 vanish except a1x^2+a2h^2+N_X+N_Y, and these add up to
a1+a2+[2phi^1-2psi^1-a2]+[2psi^1-2phi^1-a1]=0 identically (values at (1,1)).
Phi_1 has to have a critical point there; along x=y=R=S=1+u this is one linear condition, which fixes mX0 exactly (computed inside the verifier).
Conditions: (i) M_j>0 as in Section 4. (ii) T0 restricted to (means of U,..,G), plus diag(nu), is positive definite; so the degree-zero part is >= -sum nu_f m_f^2. In the sector |m_f|<=mbar_f V/V_+, because all the bounds of Section 4 are linear in V:
<T>,<|S3|> by <(y-1)^2><=V/4+(1-1/c)^2<=V(1/4+e_1 max(1-1/c)), |<G>|=|s^2A-1|<=(j_1(L)+g_1(H))V. Hence the degree-zero part is >= -cost V, cost=sum nu_f mbar_f^2/V_+.
(iii) Phi_c+thV X^2<=0 on (P) for all c in [1,c_1], with thV>cost. Then -cost V<=<Phi_c><=-thV V, so V=0 and K is the ball: the cell contains no nonball.
Last sector (e_1=infinity): V<=(1-1/c)/e_0, all bounds are linear in 1-1/c, X^2 in (iii) is replaced by 1-y, and the conclusion is c=1, so K is the ball by Section 1.
Near the ball point (iii) is proved with the exact double zero: on the diagonal by a second derivative, in |p|^2,|q|^2,x-y by strictly negative first derivatives (function `special`), elsewhere by the general method.

Remark ("parameter vertex" failures in job1.log, boxes with k in [.44,.46], s from 1). This message means that the small matrix at a corner (A,s^2A) was not positive definite. It was no obstruction and no splitting was needed:
at the corner A=1, s=1 the (1,1) entry is just k_0, and the search had put its whole margin into the pointwise part and left k_0 near 1e-5. The search now moves 7 percent of the pointwise margin to k_0.
With this change the undivided box [.44,.46]x[1,1.0125] is accepted by v4.

## 7. Arithmetic
v4.cpp uses intervals of doubles (-lo,hi) with all operations rounded upward; decimals of the certificate are widened by two units in the last place, fractions are divided as intervals. The cover uses exact fractions (cover3.py).

## 8. Hostile test
Ellipsoids outside covariance position are true solutions of hz=c. Without Pi_2 rho^5=0 the search finds no certificate at their parameters (delta=-2e-7), with it delta>0 (false3.py).
A first version of the program had forgotten the constant term of the circle kernels and reported a hundred times larger margins; this was found and removed. Circle kernels are not used by the final certificates.
