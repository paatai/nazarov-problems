Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of blind_statements_C.md

Started: Tue Dec 29 07:37 PM PST 2026. Finished: Tue Dec 29 08:24:25 PM PST 2026. Level 1 (no hints were requested). Read: OWN_VM_RULES.md, CHECK_BRIEF.md, blind_statements_C.md, and the sheet problems/N041-*/problem.tex (for the three-point identity). Nothing else of the project was opened.

## Status of the claims (updated after every step)

| Claim | Status | Where |
|---|---|---|
| Theorem 1 (i), incl. kappa=4 with eta=1-4/(s-1) | **PROVED** (explicit eta(s,kappa), also for signed measures) | Part A |
| Theorem 2, 3<s<=9 | **PROVED** | Part B1 |
| Theorem 2, 1<s<=3 | **PROVED** (Lambda-nice not needed) | Part B2 |
| Theorem 2, s>9 | **PROVED** (uses Theorem 1 (ii)) | Part B1, C |
| Theorem 1 (ii) | **PROVED**, even with eta=1/5 for all s>=7 (three one-variable inequalities by ball arithmetic); with some eta(s)>0 without computer | Part C, G |
| Theorem 3 | **PROVED**; also with larger exponents: min{4,s-1} for 2<s<7, and G*_s in [(s+1)/2,s/2+1] for s>=7 | Part D, G |
| Theorem 4 | **PROVED** | Part E |

## Notation

sigma=(s-1)/2, X_p(x)=(x-p)|x-p|^{-kappa}. With p=0, |x|=e^u, |y|=e^v, w=u-v, t=cos of the angle between x and y, D=2cosh w-2t we have |x-y|^2=|x||y|D and
K(x-y).(X(x)-X(y)) = (|x||y|)^{-kappa/2-sigma} k(w,t),  k = 2 D^{-sigma-1}[cosh((kappa/2-1)w) - t cosh(kappa w/2)] = cosh(kappa w/2) Phi + (1/sigma) sinh(kappa w/2) d_w Phi,  Phi=D^{-sigma}.

---

# Part A. Theorem 1 (i)

Conventions: sigma=(s-1)/2, so 0<sigma<(d-1)/2 (because 1<s<d); 0<kappa<2sigma. Psi_0=Gamma'/Gamma. We may take p=0. e is a fixed point of S^{d-1}, P_l is the Gegenbauer polynomial of degree l for S^{d-1} with P_l(1)=1. G=R x S^{d-1}, dX=dw dtheta.

**Step A0 (the kernel).** With |x|=a, |y|=b:
(x-y).(x a^{-kappa}-y b^{-kappa}) = a^{2-kappa}+b^{2-kappa}-ab t(a^{-kappa}+b^{-kappa}) = 1/2(a^{-kappa}+b^{-kappa})|x-y|^2 + 1/2(a^{-kappa}-b^{-kappa})(a^2-b^2).
Division by |x-y|^{s+1}=(ab)^{sigma+1}D^{sigma+1} gives the two formulas for k in "Notation" (d_w Phi=-2 sigma sinh(w) D^{-sigma-1}). Since t<=1, D>=2cosh w-2>=w^2, so |sinh(kappa w/2) d_wPhi|=2sigma|sinh(kappa w/2)sinh(w)|D^{-1}Phi<=C_L Phi for |w|<=L; hence
(A.1) |k(w,t)| <= C_L Phi(w,t) for |w|<=L,  |k|<=C e^{kappa|w|/2}Phi for all w.
Phi<=C e^{-sigma|w|} for |w|>=1, and Phi is comparable with dist^{-2sigma} near (w,t)=(0,1); 2sigma<d=dim G. So e^{c|w|}Phi is integrable on G for c<sigma.

**Lemma A1.** For |Im z|<sigma let M_l(z)=int_G Phi(w,e.theta)P_l(e.theta)e^{-izw}dX. Then
M_l(z)=C Gamma((l+sigma+iz)/2)Gamma((l+sigma-iz)/2) / [Gamma((l+d-sigma+iz)/2)Gamma((l+d-sigma-iz)/2)],  C=pi^{d/2}Gamma(d/2-sigma)/Gamma(sigma)>0.
*Proof.* Stein, Singular Integrals, Ch. III, Thm 5: for 0<alpha<d the Fourier transform of |x|^{-d+alpha}Y_l(x/|x|) is gamma_{l,alpha}|xi|^{-alpha}Y_l(xi/|xi|), gamma_{l,alpha}=(-i)^l pi^{d/2-alpha}Gamma((l+alpha)/2)/Gamma((l+d-alpha)/2) (complex alpha with 0<Re alpha<d by analytic continuation). Hence for z real and a=d-sigma-iz (Re a and Re a+2sigma-d=sigma lie in (0,d)) the convolution of |x|^{-2sigma} with |x|^{-a}Y_l is c|x|^{d-2sigma-a}Y_l, c=gamma_{0,d-2sigma}gamma_{l,d-a}/gamma_{l,2d-2sigma-a}, and this c is the right side above (the powers of pi add up to pi^{d/2}). In the coordinates x=e^u theta, y=e^v theta', |x-y|^{-2sigma}=e^{-sigma(u+v)}Phi(u-v,theta.theta'), and by Funk-Hecke the same convolution is e^{-sigma u+izu}M_l(z)Y_l(theta). So M_l(z)=c for real z; both sides are analytic in |Im z|<sigma. QED

M_l is even and M_l(conj z)=conj M_l(z), because Phi is even in w and real. For real tau: M_l(tau)>0.

**Lemma A2.** k_l(tau):=int_G k(w,e.theta)P_l(e.theta)e^{-i tau w}dX = (1/sigma)Re[(sigma-kappa/2+i tau)M_l(tau+i kappa/2)].
*Proof.* k=cosh(kappa w/2)Phi+(1/sigma)sinh(kappa w/2)d_wPhi; all integrals converge absolutely by (A.1) and kappa/2<sigma. For fixed t<1 integrate by parts in w (no boundary terms):
int sinh(kappa w/2)e^{-i tau w}d_wPhi dw = 1/2[i z_+ Phi^(z_+) - i z_- Phi^(z_-)], z_{+-}=tau +- i kappa/2, Phi^(z)=int Phi e^{-izw}dw. Together with int cosh(kappa w/2)Phi e^{-i tau w}dw=1/2[Phi^(z_+)+Phi^(z_-)] and integration against P_l this gives k_l=1/2[(1+i z_+/sigma)M_l(z_+)+(1-i z_-/sigma)M_l(z_-)]; the second summand is the conjugate of the first, and 1+i z_+/sigma=(sigma-kappa/2+i tau)/sigma. QED
(Checked numerically for d=3, l=0,1,2: agreement to 12 digits.)

**Lemma A3 (reduction to multipliers).** Let 0<kappa<2sigma, eta in R and k_l(tau)>=eta M_l(tau) for all l>=0, tau in R. Then Q_p(mu)>=eta E_p(mu) for all mu of Theorem 1 (also for signed mu with finite energy of |mu|).
*Proof.* p=0. Let m be the image of |x|^{-kappa/2-sigma}mu under x->(log|x|,x/|x|): a finite measure on G with compact support in {|u|<=L/2}. Then Q_0(mu)=∬k dm dm, E_0(mu)=∬Phi dm dm<oo (arguments (u-v,theta.theta')). Put F=k-eta Phi; |F|<=C Phi for |w|<=L+4, F is continuous off the diagonal, and m x m does not charge the diagonal.
Let rho_eps be a smooth even probability density on (-eps,eps) and omega_eps(theta.theta')>=0 smooth, zonal, supported in {angle<eps}, of integral 1, with rho_eps omega_eps<=C eps^{-d}. Let f_eps=rho_eps omega_eps * m (bounded, compact support) and F^eps the average of F with rho_eps omega_eps in both variables, so ∬F f_eps f_eps dXdY=∬F^eps dm dm. F^eps->F off the diagonal. Moreover |F^eps|<=C Phi^eps<=C'Phi for |w|<=L, eps<=1: Phi is comparable with r^{-2sigma}, r the distance on G; if r(X,Y)>=8eps the averaging changes r by a factor at most 2; if r(X,Y)<8eps, then Phi^eps(X,Y)<=C sup_{X'}eps^{-d}∫_{r(X',Y')<C eps}r(X',Y')^{-2sigma}dY'<=C eps^{-2sigma}<=C r(X,Y)^{-2sigma}. By dominated convergence ∬F f_eps f_eps -> Q_0(mu)-eta E_0(mu).
For bounded f with compact support expand f=Σ f_{lm}(u)Y_{lm}(theta). F is integrable on G (weight included, kappa/2<sigma), so f->∫F(.,Y)f(Y)dY is bounded on L^2(G) (Schur), and by Funk-Hecke it maps f_{lm}Y_{lm} to (F_(l)*f_{lm})Y_{lm} with F_(l)(w)=∫F(w,e.theta)P_l(e.theta)dtheta in L^1(R). So by Plancherel
∬F f f = (1/2pi) Σ_{l,m} ∫ (k_l-eta M_l)(tau)|f_{lm}^(tau)|^2 dtau >= 0. QED

**Proposition A4.** Let A=(l+sigma)/2, B=(l+d-sigma)/2, h=kappa/4, y=tau/2. Then A-h>=a:=(sigma-2h)/2>0, delta:=B-A=(d-2sigma)/2>1/2, and
k_l(tau)/M_l(tau)=(1/sigma)Re[(sigma-2h+2iy)rho], rho=Gamma(A-h+iy)Gamma(A+h-iy)|Gamma(B+iy)|^2/(|Gamma(A+iy)|^2 Gamma(B-h+iy)Gamma(B+h-iy)).
(a) If 0<kappa<min(4,2sigma), then k_l/M_l >= eta:=(1-kappa/(s-1)) cos(pi kappa/8) exp(-2h^2(a^{-2}+a^{-1})), a=(s-1-kappa)/4, h=kappa/4: it depends only on s and kappa.
(b) If kappa=4<2sigma, then k_l/M_l>=1-4/(s-1).
*Proof of (a).* The formula is Lemma A1+A2 with iz=i tau-kappa/2. k_l and M_l are even in tau: let y>=0. Facts for x>0: g(x):=Im Psi_0(x+iy)=Σ_{n>=0} y/((n+x)^2+y^2) is >=0 and non-increasing in x; ∫_x^{x+1}g=pi/2-arctan(x/y)=arctan(y/x) (telescoping).
*Modulus.* Let H(x)=log|Gamma(x+iy)|. |H''(x)|=|Σ Re (n+x+iy)^{-2}|<=Σ(n+x)^{-2}<=x^{-2}+x^{-1}. log|rho| is the second difference H(A+h)+H(A-h)-2H(A) minus the same at B; each is at most h^2(a^{-2}+a^{-1}) in absolute value. So |rho|>=c_1:=exp(-2h^2(a^{-2}+a^{-1})).
*Argument.* arg rho=-omega, omega=∫_{A-h}^{A+h}[g(x)-g(x+delta)]dx, so 0<=omega<=∫_{A-h}^{A+h}g. Let beta=arctan(2y/(sigma-2h)); since A-h>=(sigma-2h)/2, beta>=arctan(y/(A-h))=∫_{A-h}^{A-h+1}g. Hence omega-beta<=J:=∫_{A-h+1}^{A+h}g. If h<=1/2, J<=0. If 1/2<h<1, put x_0=A-h+1>1; then J=arctan(y/x_0)-∫_{A+h}^{x_0+1}g <= arctan(y/x_0)-(2-2h)arctan(y/(x_0+1)) (g non-increasing, so g>=∫_{x_0+1}^{x_0+2}g=arctan(y/(x_0+1)) on [A+h,x_0+1]) and arctan(y/(x_0+1))>=arctan(y/(2x_0))>=(1/2)arctan(y/x_0). So J<=h arctan(y/x_0)<=h pi/2.
If omega<=beta: Re[(sigma-2h+2iy)rho]=|rho||sigma-2h+2iy|cos(beta-omega)>=|rho||sigma-2h+2iy|cos beta=|rho|(sigma-2h). If omega>beta: 0<omega-beta<=h pi/2<pi/2 and the same quantity is >=|rho|(sigma-2h)cos(h pi/2). Division by sigma gives (a), since 2h/sigma=kappa/(s-1).
*Proof of (b).* h=1, sigma>2, a=(sigma-2)/2. Gamma(z+1)=z Gamma(z) gives rho=(A-iy)(B-1+iy)/((A-1+iy)(B-iy)). Put a'=A-1/2=(l+sigma-1)/2>1/2, b'=B-1/2=a'+delta, q=1/4+y^2. Multiplying by the conjugates of the denominators,
rho=N/Den, N=[(a'^2-q)-2ia'y][(b'^2-q)+2ib'y], Den=(a'^2-a'+q)(b'^2+b'+q)>0,
Re N=(a'^2-q)(b'^2-q)+4a'b'y^2, Im N=-2y delta(a'b'+q), and, using a'b'(1+4y^2)=4q a'b', Den-Re N=delta(2q delta+q-a'b').
Therefore {Re[(sigma-2+2iy)N]-(sigma-2)Den}/delta = 4y^2(a'b'+q)-(sigma-2)(2q delta+q-a'b')
= delta{(sigma-2)(a'-1/2)+2y^2(2a'-(sigma-2))} + {(sigma-2)(a'^2-1/4)+y^2(4a'^2+4q-(sigma-2))} >= 0,
because 2a'>=sigma-1>sigma-2, a'>1/2 and 4a'^2>=(sigma-1)^2>sigma-1. So Re[(sigma-2+2iy)rho]>=sigma-2, i.e. k_l/M_l>=1-2/sigma=1-4/(s-1). QED

**Theorem 1 (i) is PROVED** (Lemma A3 + Proposition A4), with the explicit constant
eta(s,kappa)=(1-kappa/(s-1)) cos(pi kappa/8) exp(-(kappa^2/8)(a^{-2}+a^{-1})), a=(s-1-kappa)/4, for 0<kappa<min(4,s-1), and eta=1-4/(s-1) for kappa=4, s>5. It holds for signed measures as well. (Random test with 40000 parameter values, d up to 10^5: no violation.)

**Corollary A5 (regularized fields).** Let 1<s<d and suppose that the inequality Q>=eta E of Theorem 1 holds for (s,kappa) in dimension d+1. For p in R^d, r>0 put N(x)=(|x-p|^2+r^2)^{1/2}, X_{p,r}(x)=(x-p)N(x)^{-kappa}. Then for every finite compactly supported mu on R^d with ∬|x-y|^{1-s}dmu dmu<oo
(A.2) ∬K(x-y).(X_{p,r}(x)-X_{p,r}(y))dmu dmu >= eta ∬(N(x)N(y))^{-kappa/2}|x-y|^{1-s}dmu dmu.
*Proof.* Apply the inequality in R^{d+1} to mu x delta_0 and the point (p,r), which is not in R^d x {0}. The last component of X_{(p,r)}(x,0)=(x-p,-r)N(x)^{-kappa} does not contribute, because the last component of (x-y,0) is 0. QED
By (i) this applies to all 0<kappa<min(4,s-1), to kappa=4<s-1, and (see Part C) to the kappa of (ii).

---

# Part B. Theorem 2

Let nu be reflectionless, I:=∫∫_0^oo (nu(B(x,r))/r^s)^2 dr/r dnu(x)<oo; suppose nu≠0. C depends on s,d,kappa only. m(R)=nu(B(0,R)), eps(R)=∫∫_R^oo(nu(B(x,r))/r^s)^2 dr/r dnu(x) -> 0 (R->oo). nu has no atoms.

**B0 (growth).** If |x|<=R and r>=2R then B(x,r) contains B(0,R); so m(R)^3∫_{2R}^oo r^{-2s-1}dr<=eps(2R), i.e.
(B.1) m(R)<=C eps(R)^{1/3}R^{2s/3} for all R>0; in particular m(R)<=C I^{1/3}R^{2s/3} and m(R)=o(R^{2s/3}).
Local energy e(R)=∬_{B(0,R)^2}|x-y|^{1-s}dnu dnu: for |x|<=R the inner integral is at most (s-1)∫_0^{2R}r^{-s}nu(B(x,r))dr+(2R)^{1-s}nu(B(x,2R)), and by Cauchy-Schwarz ∫_{B(0,R)}∫_0^{2R}r^{-s}nu(B(x,r))dr dnu<=I^{1/2}(2R^2m(R))^{1/2}. So
(B.2) e(R)<=C[I^{1/2}R m(R)^{1/2}+R^{1-s}m(3R)^2]; hence e(R)=o(R^{1+s/3}).

## B1. The case s>3
**Hypothesis H(s,kappa,d+1):** 1+s/3<=kappa and the inequality Q>=eta E of Theorem 1 holds for some eta>0 in dimension d+1. For 3<s<9 take kappa=1+s/3<min(4,s-1) and Theorem 1 (i); for s=9 take kappa=4=1+s/3 (<s-1=8) and Theorem 1 (i); for s>9 take kappa=(s+1)/2>1+s/3 and Theorem 1 (ii).

X(x)=x(1+|x|^2)^{-kappa/2} (Corollary A5 with p=0, r=1). Since kappa>=1+s/3: |X|<=C(1+|x|)^{-s/3}, |DX|<=C(1+|x|)^{-1-s/3}. Let chi in C_c^oo(B(0,2)), 0<=chi<=1, chi=1 on B(0,1), chi_R=chi(./R), v_R=∫chi_R X dnu/∫chi_R dnu, X_R=chi_R(X-v_R). X_R is Lipschitz, supported in B(0,2R), ∫X_R dnu=0. So with A=B(0,4R)
0=B_nu(X_R)=1/2∬_{B_R^2}K(x-y).(X(x)-X(y))dnu dnu+E1+E2+E3, where B_R=B(0,R) (there chi_R=1),
E1=1/2∬_{A^2\B_R^2}K(x-y).(chi_RX(x)-chi_RX(y)), E2=-1/2∬_{A^2\B_R^2}K(x-y).v_R(chi_R(x)-chi_R(y)), E3=∫X_R(x).∫_{A^c}[K(x-y)-K(-y)]dnu(y)dnu(x).
By (A.2) for mu=nu|B_R the first term is >=(eta/2)F(R), F(R)=∬_{B_R^2}(N(x)N(y))^{-kappa/2}|x-y|^{1-s}dnu dnu.

*Choice of R.* There are R_j->oo with m(12R_j)<=12^s m(R_j): otherwise m(12^kR_0)>=12^{sk}m(R_0)>0 for all k, against (B.1). Put J(R)=∫_{B(0,R)}(1+|y|)^{-s/3}dnu. By (B.1), J(R)<=m(1)+Σ_{1<=2^i<=R}2^{-is/3}m(2^{i+1})=O(1)+o(R^{s/3}).

*E1.* Let |x|>=|y|, |x|>R. If |y|>=R/2, then |chi_RX(x)-chi_RX(y)|<=C R^{-1-s/3}|x-y| (gradient bound if |x-y|<R/4, size bound otherwise): contribution <=C R^{-1-s/3}e(4R)=o(1). If |y|<R/2, then |K|<=C R^{-s} and the difference is <=C(1+|y|)^{-s/3}: contribution <=C R^{-s}m(4R)J(4R)=R^{-s}o(R^{2s/3})(O(1)+o(R^{s/3}))=o(1).
*E3.* |K(x-y)-K(-y)|<=C|x||y|^{-s-1} for |y|>4R>=2|x|, and ∫_{|y|>4R}|y|^{-s-1}dnu=o(R^{-1-s/3}) by (B.1). For R=R_j: ∫|X_R||x|dnu<=2R(∫_{B_{2R}}|X|dnu+|v_R|m(2R))<=C R J(2R), since |v_R|<=C J(2R)/m(R). So E3=J(2R)o(R^{-s/3})=o(1).
*E2.* |E2|<=C|v_R|R^{-1}e(4R). If nu(R^d)<oo: |v_R|<=C, and e is bounded: e<=(s-1)∫[∫_0^1r^{-s}nu(B(x,r))dr]dnu+nu(R^d)^2<=C(I^{1/2}nu(R^d)^{1/2}+nu(R^d)^2). So E2=O(1/R). If nu(R^d)=oo, R=R_j: by (B.2), |E2|<=C(J(2R)/m(R))[I^{1/2}m(R)^{1/2}+R^{-s}m(R)^2]<=C I^{1/2}J(2R)m(R)^{-1/2}, because R^{-s}m(R)^{3/2}<=C I^{1/2}. For fixed T>=1, by (B.1): J(2R)<=m(T)+CΣ_{2^i>=T/2}min{2^{-is/3}m(4R), eps(T/2)^{1/3}2^{is/3}}<=m(T)+C eps(T/2)^{1/6}m(4R)^{1/2}. Hence limsup_j|E2|<=C I^{1/2}eps(T/2)^{1/6} for every T, so E2->0.

Thus (eta/2)F(R_j)->0. F is non-decreasing, so F(R)=0 for all R. The integrand is positive, so (nu x nu)(B_R^2)=0 for all R: nu=0. **Theorem 2 is proved for 3<s<=9, and for s>9 under H(s,kappa,d+1).**

## B2. The case 1<s<=3 (the assumption "Lambda-nice" is not needed)
For three points let p=|x-y|, q=|x-z|, r=|y-z|, M=max, m=min of p,q,r, and B_x(y,z) the kernel of the sheet N041:
B_x(y,z)=p^{-s-1}(r^{1-s}-q^{1-s})+q^{-s-1}(r^{1-s}-p^{1-s})+(s-1)[K(y-x).K(y-z)+K(z-x).K(z-y)].
Facts: (F1) B_x+B_y+B_z=2(s-1)[K(x-y).K(x-z)+K(y-x).K(y-z)+K(z-x).K(z-y)] (the first two terms cancel). (F2) |B_x|<=C M^{-s-1}m^{1-s}. [If m=r: K(y-x).K(y-z)+K(z-x).K(z-y)=K(y-z).(K(y-x)-K(z-x))=O(m^{-s}m M^{-s-1}), the other terms are clear. If m=p: q^2=r^2+p^2-2(y-x).(y-z) gives r^{1-s}-q^{1-s}=(s-1)/2 r^{-s-1}(p^2-2(y-x).(y-z))+O(p^2M^{-s-1}), so p^{-s-1}(r^{1-s}-q^{1-s})+(s-1)K(y-x).K(y-z)=O(p^{1-s}M^{-s-1}); the other terms are O(M^{-s-1}m^{1-s}).]

**Lemma B1.** For every measure mu: V(mu):=∭M^{-s-1}m^{1-s}dmu^3<=C∫∫_0^oo(mu(B(x,r))/r^s)^2dr/r dmu(x).
*Proof.* By symmetry it suffices to integrate over {m=|x-y|}; there M/2<=|x-z|<=M and |x-y|<=|x-z|. With theta(r)=mu(B(x,r))r^{-s}, u(rho)=∫_{|x-y|<=rho}|x-y|^{1-s}dmu(y)=(s-1)∫_0^rho theta dr+rho theta(rho), a dyadic decomposition in |x-z| gives ∫|x-z|^{-s-1}u(|x-z|)dmu(z)<=C∫_0^oo rho^{-1}u(rho)theta(rho)drho/rho<=C∫theta^2 drho/rho, by Cauchy-Schwarz and Hardy's inequality (theta->rho^{-1}∫_0^rho theta=∫_0^1 theta(lambda rho)dlambda has norm <=1 on L^2(drho/rho)). QED

**Lemma B2.** Let mu be finite, 1<s<d, ∫∫_0^oo(mu(B(x,r))/r^s)^2dr/r dmu<oo. Let K_eps(z)=K(z)(1-chi(z/eps)), T_eps mu(x)=∫K_eps(x-y)dmu(y). Then T_eps mu converges in L^2(mu), as eps->0, to a field T(mu); ||T(mu)||^2=(1/(2(s-1)))∭B_x(y,z)dmu^3; and ∫X.T(mu)dmu=1/2∬K(x-y).(X(x)-X(y))dmu dmu for bounded Lipschitz X.
*Proof.* mu has no atoms. Let S_{eps,del}(x,y,z) be the sum of K_eps(x-y).K_del(x-z) over the 6 permutations of (x,y,z). |K_eps|<=|z|^{-s}, |DK_eps|<=C|z|^{-s-1} uniformly in eps. As in (F2), |S_{eps,del}|<=C M^{-s-1}m^{1-s} uniformly in eps,del: if m=|y-z|, the two products at x are O(M^{-2s}), and K_eps(y-z).[K_del(y-x)-K_del(z-x)]=O(m^{-s}m M^{-s-1}), same with eps,del exchanged. S_{eps,del} converges for distinct x,y,z to 2Σ_v (products of K at the vertex v). By dominated convergence (Lemma B1) <T_eps mu,T_del mu>=(1/6)∭S_{eps,del}dmu^3 -> L:=(1/3)∭Σ_v dmu^3=(1/(2(s-1)))∭B_x dmu^3 (F1). So ||T_eps-T_del||^2->L-2L+L=0. The last claim: antisymmetry, |K_eps(x-y).(X(x)-X(y))|<=C min(1,|x-y|)|x-y|^{-s} and ∬_{|x-y|<=1}|x-y|^{1-s}dmu dmu<oo (as (B.2)). QED

**Lemma B3a (multipliers of B_x; own derivation of the formula and of the positivity stated on the sheet).** Let sigma=(s-1)/2, c=sigma+1, |y|=e^u, |z|=e^v, w=u-v. Then (|y||z|)^sB_0(y,z)=2c cosh(cw)Phi+2sinh(cw)d_wPhi-2cosh w, and its multipliers are, for tau≠0, b_l(tau)=Re[2i tau M_l(tau+ic)] (M_l the meromorphic function of Lemma A1). If 1<s<=3 and d>s, then b_l(tau)>0 for all l>=0, tau≠0, and b_0(tau)>=c_0tau^2(1+|tau|)^{-N}, c_0>0.
*Proof.* (s-1)K(y).K(y-z)=-|y|^{-s-1}y.grad_y|y-z|^{1-s}, so B_0=|y|^{-s-1}(1-y.grad_y)|y-z|^{1-s}+|z|^{-s-1}(1-z.grad_z)|y-z|^{1-s}-|y|^{-s-1}|z|^{1-s}-|z|^{-s-1}|y|^{1-s}; insert |y-z|^{1-s}=e^{-sigma(u+v)}Phi, y.grad_y=d_u.
*Transform.* Put Phi_l(w)=∫Phi P_l dtheta. Expanding Phi=e^{-sigma|w|}(1-2te^{-|w|}+e^{-2|w|})^{-sigma} (∫t^kP_l=0 for k<l and for k-l odd): Phi_l=A_le^{-(sigma+l)|w|}+Psi_l, Psi_l=O(e^{-(sigma+l+2)|w|}), A_0=|S^{d-1}|. For even real f decaying faster than e^{-c|w|} the transform of 2c cosh(cw)f+2sinh(cw)f' is Re[(2c+2i(tau+ic))f^(tau+ic)]=Re[2i tau f^(tau+ic)] (as Lemma A2). This applies to Psi_l, and to A_le^{-(sigma+l)|w|} if l>=2. For l=1, f=e^{-c|w|}: the function is 2c e^{-2c|w|}, transform 8c^2/(4c^2+tau^2)=Re[2i tau·2c/(c^2+(tau+ic)^2)]. For l=0, f=e^{-sigma|w|}, including -2cosh w: the function is (2sigma+1)e^{-(2sigma+1)|w|}-e^{-|w|}, transform 2(2sigma+1)^2/((2sigma+1)^2+tau^2)-2/(1+tau^2)=Re[2i tau·2sigma/(sigma^2+(tau+ic)^2)] (partial fractions). Since M_l is the continuation of Phi_l^, the formula follows (for l>=1, cosh w is orthogonal to P_l).
*Sign.* Let y=tau/2>0. By Lemma A1, M_l(tau+ic)=C Gamma((l-1)/2+iy)Gamma((l+s)/2-iy)/[Gamma((l+d-s)/2+iy)Gamma((l+d+1)/2-iy)]; so b_l=2tau|M_l|sin(Th_l), Th_l=-arg M_l. With g(x)=Im Psi_0(x+iy)>0 (decreasing, ∫_x^{x+1}g=arctan(y/x)<pi/2) and Gamma(z)=Gamma(z+1)/z for l=0,1:
l>=2: Th_l=∫_{(l-1)/2}^{(l+s)/2}g-∫_{(l+d-s)/2}^{(l+d+1)/2}g, in (0,pi): both lengths are (s+1)/2<=2 and the second interval lies to the right of the first one (left end points).
l=1: Th_1=pi/2+∫_1^{(1+s)/2}g-∫_{x_1}^{x_1+(s+1)/2}g, x_1=(1+d-s)/2. Th_1<pi, as ∫_1^{(1+s)/2}g<=∫_1^2g<pi/2. Th_1>0, as ∫_{x_1}^{x_1+1}g<pi/2 and ∫_{x_1+1}^{x_1+(s+1)/2}g<=∫_1^{(1+s)/2}g.
l=0: Th_0=pi-arctan(2y)+∫_{1/2}^{s/2}g-∫_{x_2}^{x_2+(s+1)/2}g=pi-∫_{s/2}^{3/2}g-∫_{x_2}^{x_2+(s+1)/2}g, x_2=(d-s)/2>0. So Th_0<pi; and Th_0>0, since ∫_{x_2}^{x_2+1}g<pi/2 and ∫_{x_2+1}^{x_2+(s+1)/2}g<=∫_{1/2}^{s/2}g, so the two subtracted integrals are together <pi/2+∫_{1/2}^{3/2}g=pi/2+arctan(2y)<pi.
Hence b_l>0. For y->0, pi-Th_0~const·y with a positive constant and |M_0| has a positive limit; for y->oo, g(x)=pi/2-(x-1/2)/y+O(y^{-2}) gives Th_0~const/y with a positive constant ((s+1)(2d-s-1)/8+∫_{s/2}^{3/2}(x-1/2)dx), and |M_0| behaves like a power of y (Stirling). This gives the bound for b_0. QED (Formula checked by quadrature for d=3, l=0,1,2.)

**Lemma B3 (positivity, s<=3).** Let 1<s<=3, V_x:=∬M^{-s-1}m^{1-s}dnu(y)dnu(z)<oo, nu({x})=0, and Q_0(x)=∬B_x(y,z)dnu dnu. Then Q_0(x)>=0; if Q_0(x)=0 then nu(B(x,r))=c r^s for all r>0 with a constant c>=0.
*Proof.* Let x=0. By Lemma B3a (this is also step 3 (alpha) of the sheet N041) the multipliers b_l(tau) of B_0 are >=0, and b_0(tau)>=c_0tau^2(1+|tau|)^{-N}, c_0>0. Let sig=nu|{del<|y|<R'}. The kernel (|y||z|)^sB_0 is a function of (log|y|-log|z|, angle), continuous off the diagonal, O(|y-z|^{1-s}) near it, and O(e^{-|w|}) for large |w|. With the mollification of Lemma A3 (and Fatou for the right side) ∬B_0dsig dsig>=c∫b_0(tau)|F(tau)|^2dtau, F(tau)=∫|y|^{-s-i tau}dsig(y) (we keep l=0 only). Let phi in C_c^oo(0,oo), ∫phi(t)t^{s-1}dt=0. A(r)=r^{-s}∫phi(|y|/r)dsig(y) is a convolution in log r of |y|^{-s}dsig with g(u)=e^{su}phi(e^u), g^(0)=0, so |g^|^2<=C_phi b_0 and ∫|A|^2dr/r<=C_phi∬B_0dsig dsig. Let del->0, R'->oo: the right side tends to C_phi Q_0(0), and Fatou gives ∫|r^{-s}∫phi(|y|/r)dnu(y)|^2dr/r<=C_phi Q_0(0). If Q_0(0)=0, then ∫phi(|y|)dnu(y)=0 for all these phi, so the image of nu under |y| is c' t^{s-1}dt on (0,oo). QED

**Proof of Theorem 2 for 1<s<=3.** V(nu)<=C I<oo by Lemma B1. By (B.1), tau(R):=∫_{|y|>R}|y|^{-s}dnu<=CΣ_{i>=0}(2^iR)^{-s}m(2^{i+1}R)=o(R^{-s/3}). For R>0 let nu_R=nu|B(0,R), T_R=T(nu_R) (Lemma B2) and U_R(x)=∫_{|y|>R}K(x-y)dnu(y), |x|<R (absolutely convergent). T:=T_R+U_R on {|x|<R} does not depend on R (nu-a.e.), so T in L^2_loc(nu) is defined nu-a.e.
*(1) T is constant.* Let X be Lipschitz, supported in B(0,rho), ∫X dnu=0, A=B(0,2rho). By Lemma B2, 0=B_nu(X)=∫X.T_{2rho}dnu+∫X.U_{2rho}dnu-(∫X dnu).∫_{A^c}K(-y)dnu(y)=∫X.T dnu. With X=e_i(phi_1/∫phi_1dnu-phi_2/∫phi_2dnu), phi_j>=0 Lipschitz with compact support, all averages of T_i coincide: T=c_0 nu-a.e.
*(2) c_0=0.* If nu(R^d)<oo, then T=T(nu)=lim T_eps nu in L^2(nu) and ∫T_eps nu dnu=0 by antisymmetry. If nu(R^d)=oo: ||T_R||^2_{L^2(nu_R)}<=C V(nu)<=C I for all R, and |U_R|<=2^s tau(R) on B(0,R/2); so |c_0|^2m(rho)<=2∫_{B(0,rho)}|T_R|^2dnu+C tau(R)^2m(rho), R>2rho; R->oo gives |c_0|^2m(rho)<=C I for all rho, and m(rho)->oo.
*(3) liminf_{R->oo}||T_R||_{L^2(nu_R)}=0.* If nu(∂B(0,R))=0 (all R up to a countable set), then T_R=-U_R nu_R-a.e. For |x|<=R/2: |U_R|<=2^s tau(R), contribution <=C tau(R)^2m(R)=o(1). For R/2<|x|<R: {|y|>R} is contained in {|x-y|>=R-|x|}, and |x-y|>=(2/3)|y| if |x-y|>4R; so |U_R(x)|<=C∫_{R-|x|}^{8R}(nu(B(x,r))/r^s)dr/r+C tau(R), and with W(x)=∫_0^oo(nu(B(x,r))/r^s)^2dr/r, |U_R(x)|^2<=C W(x)log(8R/(R-|x|))+C tau(R)^2. For fixed x, ∫_{R_0}^{2R_0}1_{|x|<R}log(8R/(R-|x|))dR/R_0<=∫_0^2log(16/t)dt. So the average over R in [R_0,2R_0] of ∫_{R/2<|x|<R}|U_R|^2dnu is <=C∫_{|x|>R_0/2}W dnu+o(1)->0.
*(4) End.* By Lemma B2 and dominated convergence (V(nu)<oo) ∭B_x dnu^3=lim_R 2(s-1)||T_R||^2=0 (along a sequence). By Lemma B3 Q_0(x)>=0 for nu-a.e. x, so Q_0(x)=0 for nu-a.e. x, and for these x nu(B(x,r))=c_x r^s for all r; W(x)<oo forces c_x=0, i.e. nu(B(x,r))=0 for all r. So nu=0. **Theorem 2 is PROVED for 1<s<=3** (level 1; from the sheet only the kernel B_x and the idea of its positivity are used, the proofs are above).

*Remark.* The same proof works for every pair (s,d), for which the multipliers of B_x (or B_x+null form) are >=0 and b_0>0 for tau≠0.

---

# Part C. Theorem 1 (ii)

**Theorem C.** If s>=7 and kappa=(s+1)/2, then Q_p(mu)>=(1/5)E_p(mu) for every d>s and all (positive) mu as in Theorem 1. This implies (ii), since 1/2-1/(s-1)-0.305=0.195-1/(s-1)<1/5 (and this number is >0 for s>=7).

**C0. Notation.** i=sqrt(-1). kappa=sigma+1>=4, m=kappa/2>=2, n_0=m-1>=1, j=2[kappa/4]=2[m/2]: an EVEN integer with j>=2 and j<=m<j+2; c=n_0+j=m-1+j<=2m-1<kappa; eta=1/5, C_0=(1-eta)/j. Since sigma+1=kappa,
k=D^{-kappa}[2cosh(n_0w)-2t cosh(mw)], Phi=D^{1-kappa}. Put G(w,t)=2C_0D^{-kappa}(1-t^j cosh(cw)).
Lemma C1: the quadratic form of G is >=0. Lemma C2: k-eta Phi>=G pointwise. With the image measure lam of Lemma A3 (called m there; it is a positive measure) this gives Q_p(mu)-eta E_p(mu)=∬(k-eta Phi)dlam dlam>=∬G dlam dlam>=0. Positivity of mu is used only here.

**Lemma C1.** For every finite signed measure lam on R x S^{d-1} with compact support and ∬Phi d|lam|d|lam|<oo: ∬G(u-v,theta.theta')dlam dlam>=0.
*Proof.* For 0<rho<1 let D_rho=2cosh w-2rho t. Then D_rho^{-kappa}=Σ_n rho^nt^n phi_n(w), phi_n=((kappa)_n/n!)2^n(2cosh w)^{-kappa-n}, and G_rho:=2C_0D_rho^{-kappa}(1-(rho t)^j cosh(cw))=2C_0Σ_n rho^nt^n chi_n(w), chi_n=phi_n-psi_n, psi_n=cosh(cw)phi_{n-j} for n>=j, psi_n=0 for n<j.
*Claim: chi_n has a non-negative integrable Fourier transform.* From ∫(2cosh w)^{-L}e^{-izw}dw=Gamma((L+iz)/2)Gamma((L-iz)/2)/(2Gamma(L)), |Im z|<L, we get phi_n^(z)=(2^{n-1}/(n!Gamma(kappa)))Gamma((kappa+n+iz)/2)Gamma((kappa+n-iz)/2). With N=(kappa+n)/2, al=(j+c)/2, al'=(c-j)/2=n_0/2, y=tau/2, n>=j (N-al>0, since c<kappa):
|psi_n^(tau)|<=|phi_{n-j}^(tau+ic)|=r_n(y)phi_n^(tau), r_n(y)=2^{-j}(n!/(n-j)!)|Gamma(N-al+iy)Gamma(N+al'-iy)|/|Gamma(N+iy)|^2. We show r_n(y)<=1.
(a) r_n(y)<=r_n(0). For y>0 let g(x)=Im Psi_0(x+iy)=∫_0^oo e^{-xs}sin(ys)/(1-e^{-s})ds, x>0. d/dy log r_n=2g(N)-g(N-al)-g(N+al'). g is non-increasing (Part A), so g(N-al)>=g(N-al'), and N-al'=(m+n+1)/2>=1/2. g is convex on [1/2,oo): for x=1/2+x', g''(x)=∫_0^oo e^{-x's}h(s)sin(ys)ds, h(s)=s^2/(2sinh(s/2)). For x'=0 this is S(y)=-(d/dy)^2[(pi/2)tanh(pi y)]=pi^3 tanh(pi y)/cosh^2(pi y)>=0 for y>=0; for x'>0 it is the Poisson integral (1/pi)∫_0^oo S(u)[x'/(x'^2+(y-u)^2)-x'/(x'^2+(y+u)^2)]du>=0 (S is odd). So 2g(N)<=g(N-al')+g(N+al') and the derivative is <=0.
(b) r_n(0)<=1. (N-al)(N+al')=[(kappa+n-j)^2-c^2]/4, so r_{n+2}(0)/r_n(0)=(n+1)(n+2)[(n+kappa-j)^2-c^2]/((n+1-j)(n+2-j)(n+kappa)^2), which is >=1 iff P(n)>=0, P(u)=(u+1)(u+2)[(u+kappa-j)^2-c^2]-(u+1-j)(u+2-j)(u+kappa)^2. Now j(2kappa-3)-c^2=j-(m-j-1)^2>=j-1>0, and P decreases in c^2; with c^2 replaced by j(2kappa-3) one finds
P(u)>=j{[2kappa(kappa-j-3)+3j+5]u+kappa^2(3-j)-8kappa+2j+6}. For kappa>=2j, j>=2 the coefficient of u is increasing in kappa, hence >=(4j-5)(j-1)>0; at u=j the brace is kappa^2(j+3)-2kappa(j^2+3j+4)+3j^2+7j+6, increasing in kappa>=2j, hence >=3(j-1)(j-2)>=0. So P(u)>=0 for u>=j and r_n(0)<=r_{n+2}(0)<=r_{n+4}(0)<=...->1 (Stirling). This proves the claim. (Identities checked by computer algebra: n041C_blind_code/verify_algebra.py.)
So ∬t^n chi_n(u-v)dlam dlam=(1/2pi)∫chi_n^(tau)|∫theta^{⊗n}e^{i tau u}dlam|^2dtau>=0 and ∬G_rho dlam dlam>=0 (for rho<1 the series converges uniformly). As rho->1, G_rho->G off the diagonal. For |w|<=L: |1-(rho t)^j cosh(cw)|<=C D_rho (as D_rho>=w^2+2(1-rho t)) and D_rho>=D/2; so |G_rho|<=C D_rho^{1-kappa}<=C'Phi, and dominated convergence gives the lemma. QED

**Lemma C2.** k-eta Phi>=G for all w in R, -1<=t<=1, (w,t)≠(0,1). Equivalently (multiply by D^kappa/2, D=2(cosh w-t))
(C.0) F:=cosh(n_0w)-t cosh(mw)-eta(cosh w-t)-C_0(1-t^j cosh(cw))>=0, eta=1/5, C_0=(1-eta)/j.
*Proof.* Let w>=0 (F is even in w). Since n_0>=1, cosh(n_0w)-eta cosh w>=(1-eta)cosh w>=1-eta.
**(1) t<=0.** j is even, so F>=(1-eta)+|t|(cosh(mw)-eta)-C_0>=(1-eta)(1-1/j)>0.
**(2) j=2 (4<=kappa<8; the proof works for all m>=2).** c=m+1, C_0=2/5. F is a quadratic polynomial in t with leading coefficient C_0cosh(cw)>0; F>=0 for all real t iff
(cosh(mw)-eta)^2<=2(1-eta)cosh((m+1)w)[cosh((m-1)w)-eta cosh w-(1-eta)/2]. By the product formulas the difference (right minus left) is
0.3cosh(2mw)+0.8cosh(2w)+0.24cosh(mw)-0.16cosh((m+2)w)-0.64cosh((m+1)w)-0.54 = Σ_{k>=1}T_kw^{2k}/(2k)!,
T_k=0.3(2m)^{2k}+0.8*2^{2k}+0.24m^{2k}-0.16(m+2)^{2k}-0.64(m+1)^{2k} (the term k=0 is 0). For m>=2:
T_1=0.64(m^2-3m+3)>0; T_2=0.64 at m=2, and dT_2/dm=4[5.04m^3-0.16(m+2)^3-0.64(m+1)^3]>=4m^3(5.04-1.28-2.16)>0 because m+2<=2m, m+1<=3m/2; for k>=3, T_k>=(2m)^{2k}(0.3-0.16-0.64(3/4)^6)>0. So F>=0.
**(3) j>=4 (kappa>=8), t>0.** Put T=cosh(mw)-eta>0, H=cosh(n_0w)-eta cosh w-C_0>=(1-eta)(1-1/j)>0. F=H+C_0cosh(cw)t^j-Tt. By weighted AM-GM H+C_0cosh(cw)t^j>=t(jH/(j-1))^{(j-1)/j}((1-eta)cosh(cw))^{1/j}. So F>=0 follows from
(C.1) (1-eta)cosh(cw)(jH/(j-1))^{j-1}>=T^j.
Let Y=e^{-mw}, Z=e^{-n_0w}=Ye^w, E=e^{2w}, D_1=1-2eta Y+Y^2. Then T=D_1/(2Y), cosh(cw)=(1/2)e^{cw}(1+e^{-2cw}), H=(1/(2Z))[1+Z^2-2eta Z cosh w-2C_0Z], so jH/((j-1)T)=e^{-w}R with R=(j/(j-1))[1+Z^2-2eta Z cosh w-2C_0Z]/D_1>0. As c-(j-1)-m=0, (C.1) is equivalent to
(C.2) (1-eta)(1+e^{-2cw})R^{j-1}>=D_1.
Since Z^2=Y^2E and Z cosh w=Y(E+1)/2: 1+Z^2-2eta Z cosh w=D_1+Y(E-1)(Y-eta). Hence R=1+q_1/((j-1)D_1), q_1=D_1+jY(E-1)(Y-eta)-2(1-eta)Z. By 2Z=2Y sqrt(E)<=2Y+Y(E-1),
D_1+q_1>=2-2(1+eta)Y+2Y^2+Y(E-1)b, b:=j(Y-eta)-(1-eta).
By Bernoulli (R>=0, j-1>=1) R^{j-1}>=1+q_1/D_1. So (C.2) follows from
(C.3) (1-eta)(1+e^{-2cw}){P_0+Y(E-1)b}>=D_1^2, P_0=2-2.4Y+2Y^2, D_1=1-0.4Y+Y^2, b=j(Y-0.2)-0.8, 0<Y<=1.
Let y=log(1/Y)=mw, beta=2/m, a=2(j-1)/m=(j-1)beta. Then E=Y^{-beta}, e^{-2cw}=Y^{2+a}; j<=m<=j+2 and j>=4 give a+beta=2j/m<=2, 1<=2(j-1)/(j+2)<=a<=2, beta=a/(j-1)<=a/3.
*Region 0<Y<=2/5.* If b>=0 drop the term with b. If b<0: E-1<=Y^{-2/j}-1, and (Y^{-2/j}-1)(0.8+j(0.2-Y)) is, where positive, non-increasing in j>=4 (Y^{-2/j}-1 and j(Y^{-2/j}-1) decrease in j; treat Y<=0.2 and Y>0.2 separately). So {...}>=P_0-(Y^{1/2}-Y)(1.6-4Y), and with z=Y^{1/2}
0.8[P_0-(z-z^2)(1.6-4z^2)]-D_1^2=0.6-1.28z+0.16z^2+3.2z^3-3.76z^4+0.8z^6-z^8,
and 2/5<(7/11)^2. For 0<=z<=7/11: 3.76z^4<=2.4z^3 and z^8<=0.8z^6, so this is >=0.6-1.28z+0.16z^2+0.8z^3; the derivative of the last polynomial is <=-1.28+0.32(7/11)+2.4(7/11)^2<-0.1, so it is >= its value at 7/11, which is >0.05. (Also checked with a Sturm sequence.) So (C.3) holds with the factor (1+e^{-2cw}) replaced by 1.
*Region 2/5<=Y<=1.* Now b>=4(Y-0.4)>=0 and E-1=e^{beta y}-1>=beta y(1+beta y/2); beta b=a(Y-0.2)-beta(1-Y). So
{...}>=P_0+Yy(1+beta y/2)[a(Y-0.2)-beta(1-Y)]. The beta-derivative of (1+beta y/2)[a(Y-0.2)-beta(1-Y)] is <=y(Y-0.2)-(1-Y)<=0 (a<=2, y<=(1-Y)/Y). So we may replace beta by the larger number beta'(a)=min(a/3,2-a), and (C.3) follows from the inequality in the two real variables (a,Y):
(C.4) 0.8(1+Y^{2+a}){P_0+Yy(1+beta'y/2)[a(Y-0.2)-beta'(1-Y)]}>=D_1^2, 1<=a<=2, 2/5<=Y<=1, y=log(1/Y).
*Reduction to one variable.* Y^{2+a}>=Y^{3.5}(1-(a-1.5)y) (tangent line of the convex function a->Y^a). v(a):=1+Y^{3.5}(1-(a-1.5)y) is linear, non-increasing and positive.
- 1<=a<=1.5: beta'=a/3, [a(Y-0.2)-beta'(1-Y)]=(4a/3)(Y-0.4)>=0, 1+beta'y/2>=1+y/6. So {...}>=u_1(a)=P_0+(4a/3)Yy(Y-0.4)(1+y/6), linear and non-decreasing in a; u_1v is concave in a, so >=min at a=1, a=1.5.
- 1.5<=a<=2: beta'=2-a, {...}=u_2(a)=P_0+Yy(1+(2-a)y/2)[0.8a-2(1-Y)], concave in a, and u_2'(a)>=Yy[0.8-y(Y-0.2)]>=0 because y(Y-0.2)<=1-Y<=0.6. So (u_2v)''=u_2''v+2u_2'v'<=0, and u_2v>=min at a=1.5, a=2; u_2(1.5)=P_0+2Yy(Y-0.4)(1+y/4)>=u_1(1.5).
So (C.4) follows from three inequalities for 2/5<=Y<=1:
(V1) 0.8(1+Y^{3.5}(1+y/2)){P_0+(4/3)Yy(Y-0.4)(1+y/6)}>=D_1^2,
(V2) 0.8(1+Y^{3.5}){P_0+2Yy(Y-0.4)(1+y/6)}>=D_1^2,
(V3) 0.8(1+Y^{3.5}(1-y/2)){P_0+2Yy(Y-0.2)}>=D_1^2.
*Verification.* Let f_1,f_2,f_3 be left minus right as functions of y in [0,log(5/2)], log(5/2)<0.93. At y=0: f=0.8*2*1.6-1.6^2=0. At y=0 dY/dy=-1, P_0'=-1.6, (D_1^2)'=-5.12, and 0.8(v'u+vu')=0.8(-3*1.6+2*(-0.8)), 0.8(-3.5*1.6+2*(-0.4)), 0.8(-4*1.6+0), each equal to -5.12; so f'(0)=0. With ball arithmetic (n041C_blind_code/verify_onevar.py, 100 bits; second program with exact Taylor coefficients: verify_second.py; 400 intervals for f'' on [0,1/5], 4000 intervals for f on [1/5,0.93]) f''/2>=0.196, 0.211, 0.421 on [0,1/5] and f>=0.0141, 0.0123, 0.0225 on [1/5,0.93]. So f_1,f_2,f_3>=0. This proves (C.3), hence (C.0). QED

**Theorem 1 (ii) is PROVED with the better constant eta=1/5** (computer: only the three inequalities (V1)-(V3) in one variable; everything else by hand). Independent random tests: (C.0) at 2.2 million points (w,t,kappa), r_n(y)<=1 at 200000 points: no violation.

*Remarks.* 1. For eta=0 inequality (C.0) with C_0=1/j is immediate: g_l=t^l cosh((n_0+l)w) is convex in l, so g_0-g_1>=(g_0-g_j)/j>=(1-g_j)/j. So Q_p(mu)>=0 needs no computation. 2. For signed measures no constant larger than 1-kappa/(s-1)=1/2-1/(s-1) is possible (multipliers k_l/M_l for l->oo, tau fixed).

---

# Part D. Theorem 3 (in a stronger form)

g_s>s/2: for s>=7 clear; for 2<s<7: 4>s/2, and s+1/2-(s+1/4)^{1/2}>s/2 iff (s+1)^2>4s+1 iff s>2.
Put G_s=(s+1)/2 for s>=7 and G_s=min{4,s-1} for 2<s<7. Since (s+1/4)^{1/2}>=3/2 for s>=2, G_s>=g_s.

**Theorem D.** Let s>2, nu Lambda-nice and reflectionless, and nu(B(0,R))<=C_1R^g for all R>=1 with some g<G_s. Then nu=0.
(This gives Theorem 3: if limsup R^{-g}nu(B(0,R))<oo for some g<g_s, then nu=0.)
Suppose nu≠0. Fix kappa with g<kappa for which Theorem 1 holds in every dimension: kappa in (max(g,0),min(4,s-1)) if s<7, kappa=(s+1)/2 if s>=7 (Theorem 1 (ii)). In all cases kappa<s-1. C depends on s,d,kappa,g,C_1,Lambda. m(R)=nu(B(0,R)), e(p,R)=∬_{B(p,R)^2}|x-y|^{1-s}dnu dnu.

**Lemma D1.** For every Lipschitz field X with compact support (no condition on ∫X dnu): ∬_{R^d x R^d}K(x-y).(X(x)-X(y))dnu dnu=0, absolutely convergent.
*Proof.* Let supp X in B(0,rho). Absolute convergence: nu is admissible, and ∫_{|y|>2rho}|y|^{-s}dnu<oo as g<s. Let R'>=4rho be large, v=∫X dnu/∫chi_{R'}dnu, X'=X-v chi_{R'}, A'=B(0,4R'). ∫X'dnu=0, so
0=B_nu(X')=1/2∬_{A'^2}K(x-y).(X(x)-X(y))-1/2∬_{A'^2}K(x-y).v(chi_{R'}(x)-chi_{R'}(y))+∫X'(x).∫_{A'^c}[K(x-y)-K(-y)]dnu(y)dnu(x).
There are R'->oo with m(4R')<=4^s m(R') (otherwise m(4^kR_0)>=4^{sk}m(R_0), against g<s). For these R': the first term tends to 1/2∬_{all}. For |x|<=4R' and every rho_0>0, ∫_{A'}|x-y|^{1-s}dnu(y)<=C[Lambda rho_0+rho_0^{1-s}m(12R')]; with rho_0=R'^{max(g,0)/s} this is <=C R'^{max(g,0)/s}; so the second term is <=C|v|R'^{-1}e(0,4R')<=C|∫X dnu|(m(4R')/m(R'))R'^{max(g,0)/s-1}->0. The third is <=C[1+|v|R'm(2R')]∫_{|y|>4R'}|y|^{-s-1}dnu<=C(1+R')R'^{g-s-1}->0. QED

**Lemma D2.** For |p|<=R, R>=1, 0<r<=R, with N=(|x-p|^2+r^2)^{1/2} and F=∬_{B(p,R)^2}(N(x)N(y))^{-kappa/2}|x-y|^{1-s}dnu dnu:
(D.1) c{r^{-kappa}e(p,r)+r^{1-s-kappa}nu(B(p,r))^2}<=F<=C{R^{-kappa}e(p,4R)+R^{2g+1-s-kappa}}.
*Proof.* The left inequality: N<=2r and |x-y|<=2r on B(p,r). For the right one use Lemma D1 with X_R(x)=chi((x-p)/R)X_{p,r}(x), X_{p,r}=(x-p)N^{-kappa}. On B(p,R)^2 the integral is >=eta F by (A.2). So eta F<=|E|, E the integral over the complement of B(p,R)^2. By symmetry let |x-p|>=|y-p|, |x-p|>R.
(a) |y-p|>=R/2, |x-p|<=4R: |X_R(x)-X_R(y)|<=C R^{-kappa}|x-y|; contribution <=C R^{-kappa}e(p,4R).
(b) |y-p|<R/2: |K(x-y)|<=C|x-p|^{-s}; contribution <=C theta∫_{B(p,R)}|X_{p,r}|dnu+C R^{1-kappa-s}nu(B(p,2R))^2, theta:=∫_{|x-p|>R}|x-p|^{-s}dnu.
(c) |y-p|>=R/2, |x-p|>4R: X_R(x)=0, and |y-p|<=2R if X_R(y)≠0; contribution <=C R^{1-kappa}nu(B(p,2R))theta.
As |p|<=R: nu(B(p,2R))<=C R^g, theta<=CΣ_{i>=0}(2^iR)^{-s}(2^{i+2}R)^g<=C R^{g-s}. Moreover |X_{p,r}|<=N^{1-kappa}; with rho_l=2^lr<=2R and rho_l'=min(rho_l,R), F>=c rho_l^{1-s-kappa}nu(B(p,rho_l'))^2, so ∫_{B(p,R)}|X_{p,r}|dnu<=CΣ_l rho_l^{1-kappa}nu(B(p,rho_l'))<=C F^{1/2}Σ_l rho_l^{(s+1-kappa)/2}<=C F^{1/2}R^{(s+1-kappa)/2}. Altogether
eta F<=C R^{-kappa}e(p,4R)+C R^{g-s}R^{(s+1-kappa)/2}F^{1/2}+C R^{2g+1-s-kappa}, and the middle term is <=(eta/2)F+C R^{2g+1-s-kappa}. F<oo since nu is admissible. QED

**Proof of Theorem D.** Let E(R)=e(0,R), b(R)=R^{-kappa}E(5R)+R^{2g+1-s-kappa}, L=1/(s+1-kappa). As kappa<s-1, 0<L<1/2. By (D.1), since B(p,4R) is contained in B(0,5R),
(D.2) nu(B(p,r))<=C r^{(kappa+s-1)/2}b(R)^{1/2} and r^{-kappa}e(p,r)<=C b(R) for |p|<=R, 0<r<=R, R>=1.
For |x|<=R: ∫_{B(0,R)}|x-y|^{1-s}dnu(y)<=(s-1)∫_0^{2R}rho^{-s}nu(B(x,rho))drho+(2R)^{1-s}nu(B(x,2R)). Use nu(B(x,rho))<=Lambda rho^s for rho<=rho_0, (D.2) for rho_0<=rho<=R, and nu(B(x,rho))<=C R^g for R<=rho<=2R. Since -s+(kappa+s-1)/2=-(s+1-kappa)/2=-1/(2L)<-1, the integral is <=C[rho_0+rho_0^{1-1/(2L)}b(R)^{1/2}+R^{1-s+g}] for every rho_0>0. With rho_0=b(R)^L:
(D.3) E(R)<=C R^g[b(R)^L+R^{1-s+g}], R>=1.
Suppose E(R)<=C R^a for R>=1. This is true for a=g+1 (nu is Lambda-nice, so the inner integral is <=C Lambda R). Put a_*=2g+1-s. Since g<kappa<s-1, a_*<kappa. If a>=a_*, then b(R)<=C R^{a-kappa} and (D.3) gives E(R)<=C R^{a'} with a'=max{g+L(a-kappa),a_*}. The map a->g+L(a-kappa) has slope L<1/2 and the fixed point (g-L kappa)/(1-L)<kappa (because g<kappa). So after finitely many steps E(R)<=C R^{a_1} with a_1<kappa. (If a<a_* at some step, take a_*.) Then b(R)<=C R^{max(a_1,a_*)-kappa}->0, and (D.2) with p=0 and fixed r gives e(0,r)=0 for every r>0, that is nu=0: a contradiction. QED

**Theorem 3 is PROVED**, and for 2<s<7 with the larger exponent G_s=min{4,s-1}.

---

# Part E. Theorem 4

M = Radon measures on R^d, vague topology (Polish). theta_mu(x,r) is continuous in x, r and (vaguely) in mu, and r^{-s}mu(B(x,r))<=theta_mu(x,r)<=r^{-s}mu(B(x,2r)). C depends on s,d only.

**E0. The approximating laws.** By hypothesis and homogeneity (divide mu by Lambda; both sides have degree 3) there are for every n>=1 finite measures mu=mu_n≠0 with mu(B(x,r))<=r^s and ∫∫_0^oo(mu(B(x,r))/r^s)^2dr/r dmu>n(S_n+mu(R^d)), S_n=liminf_{eps->0}∫|R_eps mu|^2dmu. By monotone convergence there are 0<a_n<b_n<oo with
(E.0) Z_n:=∫∫_{a_n}^{b_n}theta_mu(x,r)^2dr/r dmu(x)>n(S_n+mu(R^d)); Z_n<oo since theta_mu<=2^s.
For x in supp mu put nu_{x,r}(A)=mu(x+rA)/(r^s theta_mu(x,r)). Let P_n be the law of nu_{x,r} under the probability Z_n^{-1}1_{[a_n,b_n]}(r)theta_mu(x,r)^2dmu(x)dr/r; E_n its expectation. For nu=nu_{x,r}:
(E.1) theta_nu(y,rho)=theta_mu(x+ry,rho r)/theta_mu(x,r); theta_nu(0,1)=1; S_rho nu_{x,r}=nu_{x,rho r}; tau_y nu_{x,r}=nu_{x+ry,r}.

**E1. Properties of P_n.**
(E.2) |E_n[G(S_rho nu)theta_nu(0,rho)^2]-E_n[G(nu)]|<=C|log rho|/n for Borel 0<=G<=1, rho>0. [By (E.1) the first term is Z_n^{-1}∫∫_{rho a_n}^{rho b_n}G(nu_{x,r})theta_mu(x,r)^2dr/r dmu; the two r-intervals differ by a set of dr/r-measure <=2|log rho|, theta_mu^2<=4^s, mu(R^d)<=Z_n/n.]
(E.3) E_n∫G(nu,y)dnu(y)=E_n∫G(tau_y nu,-y)theta_nu(y,1)dnu(y) for Borel G>=0. [With x'=x+ry the left side is Z_n^{-1}∫(dr/r)r^{-s}∬G(nu_{x,r},(x'-x)/r)theta_mu(x,r)dmu(x)dmu(x'), the right side is Z_n^{-1}∫(dr/r)r^{-s}∬G(nu_{x',r},(x-x')/r)theta_mu(x',r)dmu(x)dmu(x').]
(E.4) E_n[theta_nu(0,rho)^2]<=1+C|log rho|/n (G=1 in (E.2)); so E_n[nu(B(0,rho))^2]<=rho^{2s}(1+C|log rho|).
(E.5) P_n[theta_nu(0,del)<eps]<=C del^{-d}eps for 0<del,eps<1. [Fix r. Let Bad={x in supp mu: theta_mu(x,del r)<eps theta_mu(x,r)} and divide R^d into cubes Q of diameter del r, centre x_Q. If x in Bad∩Q, then mu(Q)<=mu(B(x,del r))<=eps(del r)^s theta_mu(x,r)<=eps mu(B(x,2r))<=eps mu(B(x_Q,3r)), and theta_mu(x,r)<=r^{-s}mu(B(x_Q,3r)). So ∫_{Bad}theta_mu(x,r)^2dmu<=eps r^{-2s}Σ_Q mu(B(x_Q,3r))^3<=eps r^{-2s}Σ_Q∫_{B(x_Q,3r)}mu(B(x,6r))^2dmu(x)<=C del^{-d}eps∫theta_mu(x,6r)^2dmu. Integration over r and (E.0) (as in (E.2)) give <=C del^{-d}eps Z_n.]
(E.6) For every rho the functions theta_nu(0,rho)^2 are uniformly integrable with respect to (P_n). [If rho<=1, theta_nu(0,rho)<=rho^{-s}theta_nu(0,1)=rho^{-s}, as eta is non-increasing. If rho>1: theta_{S_rho nu}(0,1/rho)=1/theta_nu(0,rho), so (E.2) with G(nu)=1{theta_nu(0,1/rho)<1/A} and (E.5) give E_n[theta_nu(0,rho)^2;theta_nu(0,rho)>A]<=C rho^d/A+C log(rho)/n; every single E_n[theta_nu(0,rho)^2] is finite.]
(E.7) Let J_del(nu)=∬_{|y|<rho,|y-z|<del}|y-z|^{1-s}dnu(z)dnu(y), rho>=1, 0<del<=1. Then E_nJ_del<=C_rho del(1+|log del|). [By (E.3) with G(nu,y)=1_{|y|<rho}∫_{|z-y|<del}|z-y|^{1-s}dnu(z), for which G(tau_y nu,-y)theta_nu(y,1)=1_{|y|<rho}∫_{|z|<del}|z|^{1-s}dnu(z): E_nJ_del<=E_n[nu(B(0,rho))∫_{|z|<del}|z|^{1-s}dnu(z)]; the inner integral is <=(s-1)∫_0^del u^{-s}nu(B(0,u))du+del^{1-s}nu(B(0,del)); use Cauchy-Schwarz and (E.4).]
(E.8) E_n∫_{|y|>R}|y|^{-s-1}dnu<=C R^{-1}(1+log R), R>=2 (dyadic sum and (E.4)).

**E2. The limit P; (I1), (I2).** By (E.4), P_n{nu: nu(B(0,l))>A 2^l l^s for some l in N}<=C A^{-2}; the complements are relatively compact in M, so (P_n) is tight. Let P_n->P weakly along a subsequence.
*Support.* {theta_nu(0,1)=1} is closed, so theta_nu(0,1)=1 P-a.s. {theta_nu(0,del)<eps} is open, so P[theta_nu(0,del)=0]<=liminf P_n[theta_nu(0,del)<eps]<=C del^{-d}eps for all eps: theta_nu(0,del)>0 for all rational del, i.e. 0 in supp nu, P-a.s. In particular theta_nu(0,rho)>0 for all rho>0 and S_rho nu is defined.
*(I1).* Let 0<=G<=1 be continuous. nu->G(S_rho nu)theta_nu(0,rho)^2 (:=0 if theta_nu(0,rho)=0) is continuous on M and <=theta_nu(0,rho)^2; by (E.6) its P_n-expectations converge to the P-expectation. (E.2) gives (I1) for continuous G; both sides are finite measures in G, so (I1) holds for all Borel G>=0.
*(I2).* Let 0<=G<=1 be continuous on M x R^d, G(nu,y)=0 for |y|>=rho_0. A(nu)=∫G(nu,y)dnu(y) is continuous (if nu_k->nu, then G(nu_k,.)->G(nu,.) uniformly on B(0,rho_0), by compactness of {nu_k}∪{nu}). The function (nu,y)->G(tau_y nu,-y)theta_nu(y,1) (:=0 if theta_nu(y,1)=0) is continuous, since it is <=theta_nu(y,1) and tau_y nu is continuous where theta_nu(y,1)>0; so its integral A'(nu) against dnu(y) is continuous too. A<=nu(B(0,rho_0)) and A'<=nu(B(0,rho_0+2))^2 are uniformly integrable by (E.6). So (E.3) passes to the limit: E_P A=E_P A'. Both sides are measures in G, finite on M x B(0,rho_0); hence (I2) for all Borel G>=0.

**E3. nu is admissible P-a.s.** The integrands of J_del and of nu->∫_{|y|>R}|y|^{-s-1}dnu are lower semicontinuous and >=0, so both functionals are suprema of increasing sequences of continuous functions of nu, and (E.7), (E.8) hold for P (E_P<=liminf E_n). Hence for all rho: J_1<oo P-a.s., and ∫(1+|y|)^{-s-1}dnu<oo P-a.s.

**E4. A square function estimate.** Let phi_0 be Lipschitz, 0<=phi_0<=1, phi_0=1 on B(0,2), supp phi_0 in B(0,4). If theta_nu(0,1)=1, then ∫phi_0dnu>=1. For a Lipschitz field X with |X|<=1, supp X in B(0,rho), rho>=4, put X^nu=X-phi_0∫X dnu/∫phi_0dnu. Then ∫X^nu dnu=0, supp X^nu in B(0,rho), |X^nu| and Lip(X^nu) are <=C_X(1+nu(B(0,rho))). Let T_X(nu)=B_nu(X^nu).
(E.9) E_n[1{nu(B(0,4rho))<=A}|T_X(nu)|^2]<=C(A,X)/n for all A>=1.
*Proof.* Let mu=mu_n, u(x,r)=r^s theta_mu(x,r), psi_{x,r}(z)=X^{nu_{x,r}}((z-x)/r), Omega={(x,r): x in supp mu, a_n<=r<=b_n, mu(B(x,4rho r))<=A u(x,r)}. As nu_{x,r} is finite and ∫X^nu dnu=0, B_nu(X^nu)=1/2∬_{all}K(y-z).(X^nu(y)-X^nu(z))dnu dnu; by scaling
T_X(nu_{x,r})=(u(x,r)theta_mu(x,r))^{-1}·1/2∬K(y-z).(psi_{x,r}(y)-psi_{x,r}(z))dmu dmu=(u theta_mu)^{-1}lim_{eps->0}∫psi_{x,r}.R_eps mu dmu (antisymmetry; dominated convergence, since mu(B(x,r))<=r^s).
Claim: for f in L^2(mu;R^d), ∬_Omega u(x,r)^{-2}|∫psi_{x,r}.f dmu|^2dmu(x)dr/r<=C(A,X)||f||^2_{L^2(mu)}. By duality (TT*) and Schur's test it suffices that the kernel k((x,r),(x',r'))=1_Omega1_Omega u(x,r)^{-1}u(x',r')^{-1}∫psi_{x,r}.psi_{x',r'}dmu has bounded row sums. Let r'<=r. On Omega, |psi|<=C, Lip(psi_{x,r})<=C/r; as ∫psi_{x',r'}dmu=0, |∫psi_{x,r}.psi_{x',r'}dmu|=|∫(psi_{x,r}(z)-psi_{x,r}(x')).psi_{x',r'}(z)dmu(z)|<=C(r'/r)mu(B(x',rho r'))<=C(r'/r)u(x',r'), and it is 0 if |x-x'|>2rho r. So |k|<=C(r'/r)u(x,r)^{-1}1{|x-x'|<=2rho r}.
Row sum over r'<=r: <=C u(x,r)^{-1}mu(B(x,2rho r))∫_0^r(r'/r)dr'/r'<=C. Row sum over the larger radius (fix (x',r'), integrate over r>=r', x): for (x,r) in Omega with |x-x'|<=2rho r, u(x,r)>=A^{-1}mu(B(x,4rho r))>=A^{-1}mu(B(x',2rho r)); so the x-integral of u(x,r)^{-1}1{|x-x'|<=2rho r} is <=A, and ∫_{r'}^oo(r'/r)dr/r=1. This proves the claim.
Take f=R_eps mu, let eps->0 along a sequence realizing S_n; by Fatou ∬_Omega theta_mu^2|T_X(nu_{x,r})|^2dmu dr/r<=C(A,X)S_n. Divide by Z_n>=nS_n (if S_n=0 the left side is 0). QED

**E5. nu is reflectionless P-a.s.** Let M_1={nu: theta_nu(0,1)=1} (closed; P_n(M_1)=P(M_1)=1). Let omega_del be continuous, 0<=omega_del<=1, omega_del(u)=0 for |u|<=del/2, =1 for |u|>=del, and let chi be the cut-off function of Part B. For 0<del<1, R>=2rho+2 let
T^{del,R}(nu)=1/2∬chi(y/R)chi(z/R)omega_del(y-z)K(y-z).(X^nu(y)-X^nu(z))dnu(y)dnu(z).
It is continuous on M_1 (X^nu depends uniformly continuously on nu, the integrand is continuous with compact support). For admissible nu in M_1
(E.10) |T_X(nu)-T^{del,R}(nu)|<=C_X(1+nu(B(0,rho)))^2[J'_del(nu)+∫_{|z|>R}|z|^{-s-1}dnu(z)], J'_del = J_del with rho+1 instead of rho.
[In the definition of B_nu(X^nu) one may replace 1_A(y)1_A(z) by h(y)h(z) and 1_{A^c}(z) by 1-h(z), h=chi(./R): the change is ∫X^nu dnu times a vector, that is 0. The near-diagonal part is <=C Lip(X^nu)J'_del, and |K(y-z)-K(-z)|<=C rho|z|^{-s-1} for |y|<=rho, |z|>R.]
By (E.4), (E.7), (E.8), and E3 for P: for every eps_1>0, P_n[|T_X-T^{del,R}|>eps_1] and P[|T_X-T^{del,R}|>eps_1] are <=o(1) as del->0, R->oo, uniformly in n (first restrict to nu(B(0,rho))<=A, up to probability C_rho/A^2). By (E.9) and (E.4), limsup_n P_n[|T_X|>eps_1]<=C_rho A^{-2} for every A, so it is 0. The set {nu in M_1: |T^{del,R}|>2eps_1} is relatively open in M_1, so
P[|T_X|>3eps_1]<=P[|T^{del,R}|>2eps_1]+o(1)<=liminf_n P_n[|T^{del,R}|>2eps_1]+o(1)<=liminf_n P_n[|T_X|>eps_1]+o(1)=o(1).
So T_X(nu)=0 P-a.s. for every fixed X. The Lipschitz fields with |X|<=1, Lip(X)<=l and support in B(0,l) form a separable space in the sup norm; choose countable dense subsets for all l in N. If X_k->X uniformly with bounded Lipschitz constants and supports in a fixed ball, then T_{X_k}(nu)->T_X(nu) for every admissible nu in M_1 (dominated convergence). So P-a.s. B_nu(X^nu)=0 for all Lipschitz X with compact support, and if ∫X dnu=0 then X^nu=X. Hence nu is reflectionless P-a.s.

**E6. (I3).** Let s>3. If nu is reflectionless and ∫∫_0^oo(nu(B(x,r))/r^s)^2dr/r dnu<oo, then nu=0 by Theorem 2, which contradicts theta_nu(0,1)=1. So (I3) holds P-a.s. **Theorem 4 is PROVED.**

---

# Part F. Order of the constants, sources, differences to the statements

**Order of the constants.** Theorem 1: (s,kappa)->eta; d enters nowhere. Theorem 2, s>3: s->kappa->eta (Theorem 1 in dimension d+1)->chi->C(s,d,kappa); for given nu: T, then R_j->oo, then T->oo. Theorem 2, s<=3: phi->C_phi; R_0->oo, R in [R_0,2R_0] chosen after R_0. Theorem 3: g->kappa in (g,G_s)->eta->constants of (D.1)-(D.3) (depend on Lambda, C_1)->number of iteration steps (depends on s,g,kappa)->R->oo. Theorem 4: X, rho fixed; A; then n->oo; then del->0, R->oo; then A->oo; the subsequence n_k is chosen once, before X.

**Literature used.** Stein, Singular Integrals (1970), Ch. III Thm 5 (Fourier transform of |x|^{-d+alpha}Y_l); Funk-Hecke formula; Hardy's inequality; Schur's test; Prokhorov's theorem and the portmanteau theorem; standard facts on Gamma (Beta integral, Stirling, Im psi). From the sheet N041: the kernel B_x of the three-point identity; the identity (Lemma B2) and the positivity for s<=3 (Lemma B3a) are proved above.

**Differences to the statements (all in the stronger direction).**
1. Theorem 1 (ii): eta=1/5 for all s>=7 instead of 0.195-1/(s-1). (Numerically (C.0) with C_0=(1-eta)/j holds for all kappa>=4 up to eta=0.229.)
2. Theorem 2: for 1<s<=3 the hypothesis "Lambda-nice" is not needed.
3. Theorem 3: for 2<s<6 the exponent min{4,s-1} is larger than g_s; for s>=7 see Corollary G2 (b).
4. Theorem 1 (i): explicit eta(s,kappa); valid for signed measures.

**Points an auditor should look at first.** (1) Lemma C1 (a),(b): the claim that all t^n-coefficients of G have non-negative transforms. (2) Lemma C2, the steps (C.1)->(C.3) (AM-GM, Bernoulli). (3) Lemma D1 (the mean-value correction disappears at infinity when g<s) and the bootstrap (D.3). (4) (E.9), where the smallness 1/n is transferred to all scales at once by the TT* argument.

---

# Part G. Addendum: a computer-free version with an unspecified constant, and a larger range of kappa

**Proposition G1.** Let s>=7, j an even integer, 2<=j<=(s+1)/4, and 4<kappa<=kappa_j:=2+2(j(s-2))^{1/2}-2j. Then there is eta>0, depending only on kappa and j, with Q_p(mu)>=eta E_p(mu) for all d>s and all (positive) mu as in Theorem 1.
*Proof.* Put ze=(s+1)/2=sigma+1, n_0=kappa/2-1>1, c=n_0+j. kappa<=kappa_j means c^2<=j(s-2)=j(2ze-3); as j<=ze/2, also c<ze. Let G_1=(2(1-eta)/j)D^{-ze}(1-t^j cosh(cw)).
*G_1 is positive definite in every dimension:* the proof of Lemma C1 works with the exponent ze instead of kappa; it uses only that j is an integer >=2, ze>=2j, c<ze, c^2<=j(2ze-3), and 0<c-j<ze (then N-al>0 and N-al'>=1/2, N=(ze+n)/2, n>=j).
*Pointwise:* k=2D^{-ze}[cosh(n_0w)-t cosh((n_0+1)w)] and Phi=D^{1-ze}, so k-eta Phi-G_1=2D^{-ze}F_eta, F_eta=g_0-g_1-eta(cosh w-t)-((1-eta)/j)(1-g_j), g_l:=t^l cosh((n_0+l)w). Let w>=0.
If t<=0: g_j>=0 and F_eta>=(1-eta)(1+|t|)-(1-eta)/j>0.
If 0<=t<=1: put De_l=g_{l+1}-2g_l+g_{l-1}=(1/2)[e^{n_0w}(te^w)^{l-1}(1-te^w)^2+e^{-n_0w}(te^{-w})^{l-1}(1-te^{-w})^2]>=0. From g_j=g_0+j(g_1-g_0)+Σ_{l=1}^{j-1}(j-l)De_l we get
jF_eta=A-eta B, A=(cosh(n_0w)-1)+Σ_{l=1}^{j-1}(j-l)De_l, B=j(cosh w-1)+[j(1-t)-(1-t^j)]+t^j(cosh(cw)-1).
Claim: A>=eta_0B with eta_0=eta_0(n_0,j)>0; then F_eta>=0 for eta<=eta_0.
- 0<=w<=1: B<=C(w^2+(1-t)^2), since 0<=j(1-t)-(1-t^j)<=(j(j-1)/2)(1-t)^2; and A>=n_0^2w^2/2+(1/2)e^{-n_0}(1-te^{-w})^2>=c'(w^2+(1-t)^2) (term l=1).
- w>=1: let xi=te^w. B<=j e^w+xi^je^{n_0w}<=C e^{n_0w}(1+xi^j); A>=(cosh(n_0w)-1)+(1/2)e^{n_0w}xi^{j-2}(1-xi)^2>=c'e^{n_0w}(1+xi^j) (term l=j-1; distinguish xi<=2 and xi>=2).
So k-eta Phi>=G_1 for 0<eta<=eta_0, and the conclusion follows as in C0. QED

**Corollary G2.** (a) For s>7 and kappa=(s+1)/2, j=2[(s+1)/8], the condition c^2<=j(s-2) was checked in Lemma C1; for s=7, kappa=4, Theorem 1 (i) gives eta=1/3. So Theorem 1 (ii) with SOME eta=eta(s)>0, and therefore Theorems 2, 3 and 4 completely, do not depend on any computation. The ball arithmetic is needed only for the numerical value 1/5.
(b) Theorem D (Part D) holds for s>=7 with the larger exponent G*_s=max{kappa_j: j even, 2<=j<=(s+1)/4}, because kappa_j<=s/2+1<s-1: indeed kappa_j=s/2+1-2(j^{1/2}-(s-2)^{1/2}/2)^2. We have (s+1)/2<=G*_s<=s/2+1, with equality on the right if (s-2)/4 is an even integer; e.g. G*_7=2*10^{1/2}-2=4.32..., G*_10=6.
(Numerical check at kappa=kappa_j for 12 values of s in [7,100]: r_n(y)<1, and the best eta_0 is between 0.25 and 0.48.)
