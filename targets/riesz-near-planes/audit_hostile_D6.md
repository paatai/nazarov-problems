Curated by Paata Ivanisvili

# Hostile audit of n045_D6_audit_version.md (md5 1c4d26bd4dc14a410f0e2a6d8ba868f1)

Constructor D, part 6. Problems N045, N050. Audit started 30 December 2026, 09:08 Pacific time. STATUS: FINAL, 10:36 Pacific time.

## 0. Table of verdicts

| Claim | Verdict | Main point |
|---|---|---|
| Theorem A | VALID | formula, orientation, cusps, collinear triples checked by hand; own numerics: 400 random triples, 0<s<20, relative error < 2e-7 |
| Lemma B1 | VALID | derivatives at the maximum; exponential moments recomputed |
| Lemma B2 | VALID | L converges because tau^{-1-s/2} int |y|^2 e^{-|y|^2/2tau} dnu <= C Lambda; it is not used in Theorems B, C |
| Theorem B | VALID (wording fixes F3, F4) | every step rederived for all 1<s<d |
| Theorem C (a), (b) | implication VALID WITH FIXES (F1, F2, F5); its hypothesis is false for many pairs | definition (4.1) wrong as printed; compactness and Preiss with the normalization r^{-n} |
| Theorem D (1), (2), (3) | VALID | Radon-Nikodym cocycle, Hopf, Halmos, (I2) in both orders, measurability checked |
| Property (M*)_{s,d} as stated | **FALSE** for (30,60), (40,60) and all integers s>=30, d-s>=30 or s>=40, d-s>=20; also for some non-integer s | explicit compact example (union of 30-dimensional cubes in R^60), Section 5; computer-assisted: (2.1) by branch and bound, sign of one integral |
| Novelty of Theorem A | new as far as a short search shows | only bounds (Prat) and negative results (Farag) are known |

## 1. Theorem A
**Numerics (own program `n045_D6_audit_code/thmA_check.py`).** With u=(1-cos p)/2, v=(sin p)/(2t), 0<p<pi, 0<t<1, one has dA=dp dt, so the integral is over a rectangle. 400 random triples in R^1..R^4, s in (0,1), s=1,2,3, s in (1,20), every fifth triple collinear, every seventh with two close points: relative error <= 1.7e-7 (the size of the quadrature error at s=19), mostly 1e-13. c_s=(1/2)B((s+1)/2,(s+1)/2) (c_1=1/2).
**Proof, line by line.**
| Step | Check | Result |
|---|---|---|
| Delta N=2N, \|grad N\|^2=N^2-4A^2 | (av+q)^2-(av-q)^2=4av q with v q=au^2-2bu+c; minus 4(au-b)^2 gives 4(ac-b^2) | correct |
| (1.2) | chain rule | correct |
| conformal invariance | int Delta f dA=int (f_uu+f_vv)du dv=outer Euclidean flux | correct |
| side u=1 | N_u=2x.(x-y)/v, v=t\|x-y\|/\|x\| | correct, sign - |
| side u=0 | outer normal -d_u, N_u=-2b/v | correct, sign - |
| third side | w'=1/(1-w) has matrix (0 1;-1 1), det 1, maps 0->1->oo->0, so D to D with orientation; w=(w'-1)/w', N_w(x,y)=N_{w'}(x-y,x); K(x-y).K(-y)=K(y-x).K(y) | correct |
| cusps | N>=V\|x\|^2 at oo; in the other cusps the leading vector is x-y (at 1) and y (at 0); all three are not 0 | correct |
| degenerate cases | d=1, collinear triples (A=0), 0<s<1: nothing changes, N>0 on the closed triangle in H, integrand O(v^{-s-2}) at the cusps | correct |
Remark (i) is correct (K.K summed = c^2/2 for s=1). Remarks (ii), (iii) are not statements that can be checked: in (ii) an infinite dilation invariant measure gives an infinite average of N^{-s}, a normalization is missing; in (iii) one must say on which functions det(d_Q) has the constant s(s-1)...(s-j+1) (it is right for the degree of det(Q)^{-s/2}, not for functions of tr(QG) if j>=3). They are not used.

## 2. Lemmas B1, B2
Theta is smooth for t>0 by the growth bound. At (0,1): grad_z Theta=Theta_0 E x, D_z^2 log Theta=C-1, t d_t log Theta=(E|x|^2/t-s)/2, (t d_t)^2 log Theta=-E|x|^2/2t+Var|x|^2/4t^2 (rederived; at a critical point the sign of (t d_t)^2 is the sign of d_t^2). Exponential moments: -(1-a)|x|^2/2+z.x=-|x-tz|^2/2t+t|z|^2/2 with 1/t=1-a, so the integral is t^{s/2}e^{t|z|^2/2}Theta(tz,t)/Theta_0: correct for all a<1, also a<0.
B2: tr C C~<=tr C~ needs 0<=C<=1 and C~>=0: true. s-tr C~=-2tau d_tau log Theta: true. The boundary term tau^{-1/2}(Theta(0,tau)-Theta_0) vanishes at tau=1 and at infinity. L converges absolutely (Theta tr C~ is bounded by C Lambda).

## 3. Theorem B
All points named in the task were rederived; no gap.
* *V_eps exists for every s>1.* For |y|>2(|x|+eps): integrand=(s-1)x.y(|y|^2+eps^2)^{-(s+1)/2}+O(|x|^2|y|^{-s-1}). The first term is odd on spheres and int omega dsigma=0, so its integral over {R<|y|<T} is exactly 0; the second is absolutely integrable, int_{|y|>R}|y|^{-s-1}dnu=C/R. There is no difference between 1<s<2 and s>=2. Near the poles |x-y|^{1-s} is nu-integrable by the growth bound.
* *(3.1).* For |y|<T Fubini is allowed (int_{|y|<T}|x-y|^{1-s}dnu<oo). For T->oo one needs a majorant in tau: the inner difference is bounded by C Lambda tau^{s/2} for tau<=|x|^2, and by C Lambda|x|^2tau^{s/2-1} for tau>=|x|^2, uniformly in T, because the first order term cancels on every sphere. This line should be added (F4).
* *V_eps->V_0:* 0<=|z|^{1-s}-(|z|^2+eps^2)^{(1-s)/2}<=C min(|z|^{1-s},eps^2|z|^{-s-1}), so |V_eps-V_0|<=C Lambda eps for all x, uniformly, for every 1<s<d. The same computation gives |eps d_eps V_eps|<=C Lambda eps.
* *Euler relation, (3.2):* V_eps(rho x)=rho V_{eps/rho}(x) (scaling -s of the measure and 1-s of the kernel); grad V_eps=(1-s)int(x-y)(|x-y|^2+eps^2)^{-(s+1)/2}dnu(y) as a limit over |y|<T, by the same cancellation. psi=x phi(|x|) is Lipschitz with compact support, int psi dnu=int r^s phi dr int omega dsigma=0.
* *Sign and equality:* V_0<=0, phi>=0 arbitrary, nu({0})=0. V_0(x)=0 forces Theta(x,tau)=Theta_0 for almost all, hence all tau. Then E e^{x.y}=e^{|x|^2/2} on the cone E; second order: C omega.omega=1, so C omega=omega; E lies in V=ker(1-C), so C=0 on the complement of V and s=tr C=dim V.
* *nu=cH^s on V:* nu<<H^s|_V by growth, so H^s(E)>0, and a real analytic function on V that vanishes on a set of positive measure is 0; the Laplace transform determines mu.
* *Test on an example that is not a zero field:* nu=sum of H^s on several s-planes through 0 has V_0(x)=-c sum dist(x,V_j)<0 and the field pushes outwards; consistent.

## 4. Theorem C (the implication)
Verdict: the implication "(M*)_{s,d} => N045 / N050" is **VALID WITH FIXES F1, F2, F5**. But (M*)_{s,d} is false for many pairs (Section 5); for these pairs the theorem says nothing.
| Step | What I checked | Result |
|---|---|---|
| definition (4.1) | see 4-1 | the sentence "which changes nothing" is wrong as printed; fix F1 |
| (1) | Theta<=C Lambda; Theta_{nu_j}(z,t)=Theta_nu(z_j+t_j^{1/2}z,t_j t)<=Theta_0; tails uniform by growth; the limit is not 0 because Theta_{nu_oo}(0,1)=Theta_0>0 | correct |
| (1), compactness | the class {growth Lambda, reflectionless} is weakly closed: pairs with \|x-y\|<delta give <=C_psi delta, \|y\|>R gives <=C_psi/R (after the correction int psi_j dnu_j=0), the rest converges | correct, no reference or proof in the text; fix F5 |
| (2) | see 4-1; error terms for every 1<s<d | correct with F1, F2 |
| (3) | upper density 0 almost everywhere, then mu(E)<=2^s lambda H^s(E) for all lambda>0 (Mattila, Theorem 6.9) | correct |
| (4) | y_j exists because int_{\|x\|>R}e^{-\|x\|^2/2}dnu<=C Lambda R^s e^{-R^2/4}; (y_j-z_j)/t_j^{1/2} converges for a subsequence; the limit is a translate of nu_oo with 0 in its support | correct |
| (4), Preiss | the theorem is usually stated with arbitrary normalizing constants c_i; here Tan_n uses r^{-n} | true, proof in F5 |
| [D5], Lemma 4.1 | "mu finite, no atoms, R_mu bounded, 1<s<d: for mu-almost every x every nu in Tan_s(mu,x) is nice and reflectionless" | quoted correctly; hostile audit VALID |
| [D5], Theorem 17 | needs one nu != 0 with comparable ball masses in Tan_n(mu,x) at almost every x with positive upper density, 2<=n<d | quoted correctly; hostile audit VALID, blind reconstruction PROVED. For a flat nu Theorem 16 alone is enough |
| form of N045 | sheet: mu finite, growth s, H^s(supp mu)<oo, R_mu bounded => mu=0. Take E=supp mu; growth excludes atoms | covered |
| form of N050 | sheet: 0<H^n(E)<oo, R bounded on L^2(H^n\|_E) => E n-rectifiable. mu=H^n\|_E has positive upper density almost everywhere | covered (also n=d-1) |

**4-1. The matrix (4.1) and step (2), own derivation.** Let f(x)=x e^{-|x|^2/2}, int f dnu=0. Subtracting K(-y)1_{|y|>1} only on {|x-y|>1} changes the matrix by
> J=∬_{|x-y|<=1,|y|>1}f(x)(tensor)K(-y)dnu dnu, tr J=-∬_{|x-y|<=1,|y|>1}x.y|y|^{-s-1}e^{-|x|^2/2}dnu dnu,

because int f dnu=0 needs the integral over all x, not over {|x-y|>1}. On this set 2x.y=|x|^2+|y|^2-|x-y|^2>0, so tr J<0 for every nu with mass outside the unit ball. With the printed reading step (2) would be false for all these nu, for example for the flat measures, which are zero fields. With F1 it is correct: for a Lipschitz field Y with compact support let
> L(Y)=(1/2)∬_{|x-y|<1}(Y(x)-Y(y)).K(x-y)dnu dnu+∬Y(x).[K(x-y)1_{|x-y|>=1}-K(-y)1_{|y|>=1}]dnu dnu.

L(Y) converges absolutely (for |y|>2|x|+2 the bracket is O(|x||y|^{-s-1}), and int_{|y|>1}|y|^{-s-1}dnu<=C Lambda for every s>0; otherwise it is <=2), it is linear, and it equals the reflectionless pairing if int Y dnu=0. For X=B^T f, eta a cut-off, chi a fixed bump with int chi dnu>0: 0=L(eta(./T)X-c_T chi)=L(eta(./T)X)-c_T.L(chi), |c_T|<=C e^{-T^2/4}, and L(eta(./T)X)->L(X)=sum B_ij I_ij by dominated convergence, since |eta(x/T)X(x)-eta(y/T)X(y)|<=C|x-y|e^{-|x|^2/4} for |x-y|<1, T>=1. The second field does not grow; there is no restriction on s in (1,d).

## 5. Property (M*): it is false as stated
> **Proposition M (this audit).** Let a=0.298663782471, b=1.963568288983 (so a e^{-a^2/2}=b e^{-b^2/2}), Q={x in R^2: a<=|x_1|<=b, a<=|x_2|<=b}, E=(Q x {0}) u ({0} x Q) in R^4, and nu=H^30 restricted to E^15 in R^60 (a finite union of 30-dimensional cubes in coordinate planes). Then nu(B(x,r))<=C r^30 for all balls, Theta_nu(z,t)<=Theta_nu(0,1) for all z, t (s=30), and I(nu)=0. So (M*)_{30,60} is false.

This pair is open for N050. The proof is by formulas plus two numerical facts: a branch and bound check with explicit Lipschitz constants for (2.1), and the change of sign of one integral of one variable. Standard floating point arithmetic, no interval arithmetic; the margins are far above the rounding error.

**5-1. Products.** If nu_i on R^{d_i} (exponent s_i) satisfy (2.1), then so does nu_1 x nu_2 with s=s_1+s_2, because Theta_{nu_1 x nu_2}((z_1,z_2),t)=Theta_{nu_1}(z_1,t)Theta_{nu_2}(z_2,t). Growth is inherited, too. The measures with (2.1) form a convex cone.
**5-2. The matrix is a multiple of 1.** nu is invariant under the sign change of every coordinate (so I_ij=0 for i != j) and under permutations that act transitively on the 60 coordinates (so all I_ii are equal). Hence I(nu)=0 if and only if tr I(nu)=0. Here C=(s/d)1, so B=1+kappa(1-C) is a multiple of 1 as well: the expected inequality sum B_ij I_ij>0 fails for every kappa>=0.
**5-3. Formula.** With K(z)=c_K int_0^oo z t^{-(s+1)/2}e^{-|z|^2/2t}dt/t (c_K>0), applied to the symmetrized integrand (absolutely integrable), one gets for a product of n equal centrally symmetric factors nu_1 of dimension s_1
> tr I(nu)=c_K Theta_nu(0,1)^2 T, T=n int_0^oo M(t)w(t)^{n-1}dt/t,
> w(t)=Theta_1(0,1)^{-2}t^{-s_1/2}∬e^{-|x|^2/2-|x-y|^2/2t}dnu_1dnu_1, M(t)=Theta_1(0,1)^{-2}t^{-(s_1+1)/2}∬x.(x-y)e^{-|x|^2/2-|x-y|^2/2t}dnu_1dnu_1.

For nu_1=H^2|_E: let x be distributed on [a,b] with density ~e^{-x^2/2}, xi standard normal, y=x+sqrt(t)xi, E_1=[a,b] u [-b,-a], g=P(xi in [a,b]), A=P(y in E_1), A_1=t^{-1/2}E[x(x-y);y in E_1], B=E[e^{-x^2/2t}]P(sqrt(t)xi in E_1), B_1=t^{-1/2}E[x^2e^{-x^2/2t}]P(sqrt(t)xi in E_1), F_0=2(2g)^2=Theta_1(0,1)/2pi. Then w=(A^2+B^2)/F_0, M=2(A A_1+B B_1)/F_0.
*Independent test of 5-3:* direct quasi Monte Carlo with the kernel K itself for (s,d)=(2,4),(3,6),(4,8),(5,10): agreement within the statistical error (0.3 to 3 percent), `verify_formula.py`. *Of the decisive sign:* direct simulation of M(t), w(t) from their definition for the example of Proposition M (2.10^7 points): M=-0.0023, -0.0054, -0.0106, -0.0101, +0.473 for log t=-5, -4, -3, -2.5, 0 (errors 1 to 3.10^{-4}), equal to the formula within the errors.
**5-4. Sign.** T as a function of a (b=b(a)), n=15: T(0.2)=+0.0388, T(0.3)=-0.0015988 (positive part 0.02949, negative part -0.03109). The integrand is analytic in log t for |Im log t|<pi/2, so the trapezoidal rule converges exponentially: the steps 0.1, 0.05, 0.025 agree to 12 digits, twice as many inner nodes change T by 4e-11; a second program (25 digits, closed forms for A_1, B, B_1) agrees to 11 digits on the same nodes (`verify_T_3060.py`). So T=0 for some a in (0.2,0.3), numerically a=0.298663782471.
**5-5. (2.1) for nu_1.** For z=(z_1,z_2) in R^2 x R^2, Theta_1(z,t)/2pi=e^{-(|z_1|^2+|z_2|^2)/2t}(H(z_1)+H(z_2)), H(sqrt(v)omega)=(2 pi t)^{-1}int_Q e^{-|x|^2/2t}cosh(sqrt(v)x.omega/t)dx, convex in v. So for given |z| the maximum has z_1=0 or z_2=0, and it remains to show for al(x,t)=P(x+sqrt(t)xi in E_1)
> F(x,y,t)=al(x,t)al(y,t)+e^{-(x^2+y^2)/2t}al(0,t)^2<=F_0=1.0242 (x>=y>=0, t>0).

*t<=0.04:* F<=1+(2P(xi>a/0.2))^2<1.019. *t>=3.5:* al<=2(b-a)/sqrt(2 pi t), F<=1.01. *x>=4, t<=3.5:* F<0.25. *Near (0,0,1)* (x,y<=0.3, |log t|<=0.3): al(0,t)<=al(0,1), because t d_t log al(0,t) has the sign of a e^{-a^2/2t}-b e^{-b^2/2t}, that is, of (b^2-a^2)/(2 log(b/a))-t=1-t; and al(x,t)=al(0,t)e^{-x^2/2t}q(x^2), q(v)<=1+kv, k=(m_2(t)/2t^2)cosh(0.3b/t), m_2=mean of x^2 on [a,b] for e^{-x^2/2t}; so F<=F_0 follows from (1+kv)(1+kv')+1<=2+(v+v')/t<=2e^{(v+v')/2t}, that is, from k+0.045k^2<=1/t; the largest ratio of the two sides is 0.83. *Rest:* branch and bound with |d_x al|<=0.39895t^{-1/2}, |d_{log t}al|<=0.48395, |d_{log t}al(0,t)|<=0.24198: complete after 38812 boxes (`verify_max_3060.py`, `zero_and_noninteger.py`). A multistart maximization in R^4 x (0,oo) directly from the definition finds the maximum only at (0,1) (next local maximum 0.976, `full_space_check.py`).

**5-6. Mechanism (why high dimension matters).** M(t)<0 for small t (here for log t<-2.1) and M(t)>0 for t of order 1, while the pair weight w is largest at small t: w(0+)=0.976, w<=0.67 for |log t|<=1. The power w^{n-1} selects the small scales. In low dimension the scale t=1 dominates; this is why the tests of the text (n<=20 for mixtures, homogeneous cones for n<=40) did not see it. At small scales the self-interaction of a piece of an s-plane is negative as soon as the matter lies in cubes that are cut off at an inner and an outer end.
*The sign for large n by asymptotics, simplest example.* Cross E_1={+-r e_1, +-r e_2: 1/2<=r<=b} in R^2, b=1.608311, nu=H^n on E_1^n in R^{2n}. With h(r)=r e^{-r^2/2}, h(a)=h(b): M(t)=-kt+O(t^{3/2}), k=4(h'(a)+h'(b))/Theta_1(0,1)^2, h'(a)+h'(b)=h(a)(a+b)(1/(ab)-1)>0, since ab<(b^2-a^2)/(2log(b/a))=1 (geometric mean < logarithmic mean of a^2, b^2). w(t)=w(0+)-c sqrt(t)+O(t), c>0, and w<w(0+)=0.982 for t>0 (computed: w<=0.947 for log t>=-6). So int M w^{n-1}dt/t=-2k w(0+)^{n-1}(cn')^{-2}(1+o(1)) with n'=n/w(0+): negative for all large n. Numerically T<0 for n>=34 (n=34: -0.0015; n=40: +0.0013-0.0052). (2.1) is verified by branch and bound (F_0=1.0186).
**5-7. A version with 0 in supp nu, full support.** Take nu with beta<0 (a=0.3) and rho=|x|^{s-d}dx (it satisfies (2.1), tr I(rho)>0). On the segment (1-l)nu+l rho the matrix is beta(l)1, beta(0)<0<beta(1), so it vanishes for some l in (0,1). So "0 in supp nu" does not save (M*).
**5-8. Other pairs.** (M*)_{s,d} false => (M*)_{s,d+1} false (same measure in a larger space) and (M*)_{s+1,d+1} false (nu x H^1: Theta is multiplied by a constant; the new matrix is const.I(nu)+0, by int(r^2+u^2)^{-(s+2)/2}du=C r^{-s-1} and oddness).
| Pairs | Example | (2.1) |
|---|---|---|
| all integers s>=30, d-s>=30 | (30,60), above | branch and bound |
| all integers s>=40, d-s>=20 | (40,60): 20-fold product of H^2 on the squares a<=|x_i|<=b in the three coordinate planes of R^3, a=0.43: T=-0.00184 | branch and bound (`verify_4060.py`) |
| real s: (35.75,72), (39.5,80), and s=47, 47.25, ..., 47.98 with d=96, T from -0.0001 to -0.022 (so presumably all real s>=47, d-s>=49) | H^{2n} on E^n with a, b adapted to s; it has compact support, so it has growth s for every s<=2n | branch and bound (`noninteger2.py`); near (0,1): E_t[x^2]/t is decreasing (checked) |
| (24,72), (28,84), (20,100), (60,75) and larger | cubes in every second orthant of p orthogonal 4- or 5-planes, or all coordinate 4-planes of R^5 | multistart maximization only (`more_examples.py`) |
| d=80, every integer 30<=s<=65 | T<0 for the best member of these families (`scan_d.py`) | not checked one by one |
| *heuristic*: s=17,...,24, d=60 | conical pieces of s-planes in general position, mean field: T=-0.07+-0.01 (s=17), -0.16 (s=20), -0.27 (s=24); s=15: no sign | not a proof (`heur.py`) |

**5-9. Consequences.** (i) The ledger line "(M*) [OPEN]" is wrong for these pairs; (M*) cannot be used for N050 at (n,d)=(30,60), (36,66), (40,60), ..., nor for N045 at large s, d-s. I expect that it is false for all n>=18, d>=60, that is, in practice for the whole open range. (ii) No contradiction to N045, N050: nu is not a zero field. (A finite measure nu != 0 with int|x-y|^{1-s}dnu dnu<oo and compact support is never one: R nu would be constant on supp nu in the weak sense, the constant is 0 by antisymmetry, and testing with x gives int|x-y|^{1-s}=0.) (iii) If (M*) is required only for zero fields, then it is *equivalent* to "a zero field with Theta<=Theta(0,1) is flat", because I(nu)=0 for all zero fields. Then Theorem C is the known remark that one may assume a density maximum (sheet of N045, *What a counterexample would give*) plus Theorem 17 of [D5]. So the single matrix identity at the maximum is not enough; more test fields (other centres, other scales, fields that depend on nu) must be used.

**5-10. Where I found no counterexample.** (i) By products with R^k, (M*)_{s,d} implies the same property for (s-k,d-k), k<s; for non-integer s in (d-1,d) the last case is d=1, 0<theta<1, one scalar inequality S(lambda)=∬x sgn(x-y)|x-y|^{-theta}e^{-x^2/2}dlambda dlambda != 0. I minimized S over symmetric densities on 33 intervals under (2.1) (SLSQP, 10 random starts each, `dim1_test.py`): the minimum, with Theta(0,1)=1, is 0.21, 0.31, 0.36, 0.36, 0.30, 0.19 for theta=0.2, 0.35, 0.5, 0.65, 0.8, 0.95; it is close to the value of |x|^{theta-1}dx. Without symmetry (3 starts each) the minima are 0.28, 0.36, 0.35, 0.23 for theta=0.3, 0.5, 0.7, 0.9. So S>0 there, as far as tested. (ii) O(d)-invariant nu with s<=d-1: tr I>0, since the potential of a sphere is superharmonic. (iii) s->d, nu=(1+(d-s)g)dx, first order in d-s (formal): (2.1) reads P_tg(z)+(1/2)log t<=P_1g(0) (P_t the heat semigroup), and tr I is a positive multiple of (d-s)int_0^oo t^{-3/2}(P_1g(0)-P_{1+t}g(0))dt>=(d-s)int_0^oo t^{-3/2}(1/2)log(1+t)dt>0. (iv) In all families of 5-8, T>0 for s<=18. So (M*) is consistent in low dimension and fails in high dimension; I do not know the exact border (heuristically s about 17 for d=60).

## 6. Theorem D
| Step | What I checked | Result |
|---|---|---|
| T=S_{1/2} non-singular | S_aS_b=S_{ab}, S_1=id by theta(0,1)=1, theta(0,rho)>0 as 0 in supp nu; (I1) with G=1_{T^nA}: P(T^nA)=E[1_A theta(0,2^{-n})^2], so dP o T^n/dP=theta(0,2^{-n})^2 | correct |
| Hopf | for invertible non-singular T on a probability space the conservative part is {sum_{n>=0} dP o T^n/dP=oo} (f=1), and it is the same for T^{-1}; so off Con both sums are finite; sums and integrals are comparable (theta(x,r)<=2^s theta(x,r') for r<=r'<=2r) | correct |
| Con is S_rho-invariant | int_0^1 theta(0,rho r)^2dr/r | correct |
| (1) | Rec(tau_y nu)=Rec(nu)-y, Rec(S_rho nu)=Rec(nu)/rho; density theorem for centred balls (Besicovitch); (I2) with G=1{\|y\|<n}1_D gives E[1_D nu(B(0,n))]=0 and nu(B(0,n))>0; Halmos on Con | correct |
| (2) | nu in Con: by (1). nu not in Con: (I2) with G=1{nu not in Con}1{tau_y nu in Con}; the right side is E[1_Con(nu) int 1{y not in Rec(nu)}theta(y,1)dnu]=0 by (1), as tau_{-y}tau_y nu=nu | correct |
| (3) | (L') contradicts (1); no light place: theta(x,r/2)>=eps_0(1/2)theta(x,r) from the term rho=r | correct |
| measurability | (nu,y)->int_0^1theta(y,t)^2dt/t is Borel; "nu has a light place" is an open condition in (nu,x,r) (finite partial sums), so it is {nu: nu(x: ...)>0 for a rational r}, Borel | correct, add one line (F6) |
The statement of Theorem D is therefore valid; it is conditional on (L') and says nothing on dissipative laws, as the text says.

## 7. List of issues with complete fixes
**F1 (to be fixed; a wrong sentence in the definition (4.1)).** Replace the parenthesis after (4.1) by: "(Let f(x)=xe^{-|x|^2/2}. On {|x-y|<1} the integrand is (1/2)(f(x)-f(y)) (tensor) K(x-y)=O(|x-y|^{1-s}e^{-|x|^2/4}). In the remaining part K(x-y)1_{|x-y|>=1} is replaced by K(x-y)1_{|x-y|>=1}-K(-y)1_{|y|>=1} **for all x, also for |x-y|<1**; this changes nothing because int f dnu=0, and then the integral converges absolutely.)"
**F2 (small, step (2) of Theorem C).** "Let chi be Lipschitz with compact support, int chi dnu_oo>0, eta a Lipschitz cut-off, eta=1 on B(0,1). Take psi=eta(x/T)e^{-|x|^2/2}B^Tx-c_T chi(x), c_T=(int chi dnu_oo)^{-1}int eta(x/T)e^{-|x|^2/2}B^Tx dnu_oo=O(e^{-T^2/4}). With the regularization in (4.1) the pairing is linear in psi and finite for each of the two fields; the second one contributes O(|c_T|), the first one tends to sum B_ij I_ij by dominated convergence." (The text uses one letter chi for both and does not say that int chi dnu_oo must be positive.)
**F3 (cosmetic, Theorem B).** V_eps(0)=0 is already built in. Write: "|eps d_eps V_eps(x)|<=C int eps^2(|x-y|^2+eps^2)^{-(s+1)/2}dnu(y)+C int eps^2(|y|^2+eps^2)^{-(s+1)/2}dnu(y)<=C Lambda eps and |V_eps(x)-V_0(x)|<=C Lambda eps for all x."
**F4 (small, (3.1)).** Add: "For T<oo Fubini applies. The inner difference int_{|y|<T}(e^{-|x-y|^2/2tau}-e^{-|y|^2/2tau})dnu(y) is at most C Lambda tau^{s/2} for tau<=|x|^2 and at most C Lambda|x|^2tau^{s/2-1} for tau>=|x|^2, uniformly in T, because the term of first order in x integrates to 0 over spheres; so T->oo is allowed by dominated convergence."
**F5 (small, two quoted facts in Theorem C).** *Compactness.* "Let nu_j be reflectionless with constant Lambda, nu_j->nu weakly, psi Lipschitz with compact support, int psi dnu=0. If nu != 0 take chi with int chi dnu>0 and psi_j=psi-chi int psi dnu_j/int chi dnu_j. In the pairing of nu_j with psi_j the pairs |x-y|<delta contribute at most C_psi delta, the points |y|>R at most C_psi/R (as int psi_j dnu_j=0), and the rest converges. So nu is reflectionless."
*Change of the base point with the normalization r^{-n}.* "Let M be the compact metric space of the measures with constant Lambda, D its metric, mu_{x,r}=r^{-n}mu(x+r.). For mu-almost every x: if nu in Tan_n(mu,x), y in supp nu, then nu(y+.) in Tan_n(mu,x). Otherwise there are k and a set S in M of diameter <1/k such that the set A of the x that have nu in Tan_n(mu,x), y in supp nu with nu(y+.) in S and D(nu(y+.),mu_{x,r})>2/k for 0<r<1/k has positive outer measure. Then D(omega,mu_{x',r})>1/k for all omega in S, x' in A, r<1/k. Let x in A be a density point of a measurable hull of A, nu=lim mu_{x,r_j}, y in supp nu as in the definition of A. Since mu(B(x+r_jy,delta r_j))>=c_delta r_j^n and the part of B(x,(|y|+1)r_j) outside the hull has measure o(r_j^n), there are x_j in A with (x_j-x)/r_j->y. So mu_{x_j,r_j}->nu(y+.) in S, a contradiction." (This is Preiss' argument; growth replaces the doubling along the sequence.)
**F6 (cosmetic, Theorem D).** "theta(0,.) changes slowly" should read "theta(x,r)<=2^s theta(x,r') for r<=r'<=2r". Add: "'nu has a light place' is an open condition on (nu,x,r) for finite partial sums, so the event is {nu(x: ...)>0 for some rational r}, a Borel set."
**F7 (must be changed: status of (M*)).** Ledger: "(M*)_{s,d}: [FALSE] for all integers s>=30, d-s>=30 and s>=40, d-s>=20 (audit, Section 5), and numerically for many more pairs; open for small s or d-s". Delete "(Expected: ...)", "all numerical tests support it for all measures", and in the title "a reduction of N045 and N050 to an inequality at a density maximum", or restrict the claim to the pairs that are not excluded.
**F8 (cosmetic, remarks after Theorem A).** (ii): say in which sense the average is finite (weight |x|^{2s}, or an average over a dilation period). (iii): the constant s(s-1)...(s-j+1) is that of Cayley's identity for det(Q)^{-s/2}; say that the functions have degree -js/2 in Q.
No fatal error in Theorems A, B, D and Lemmas B1, B2.

**The points that decide the validity:** (1) the regularization in (4.1) and the limit T->oo (Section 4-1); (2) the sign of V_0 and the equality case (Section 3); (3) the truth of (M*) (Section 5).

## 8. Does the text answer the questions of the sheets? Novelty and credit
**Sheets.** Theorem C(a) with E=supp mu is the statement of N045, Theorem C(b) with mu=H^n|_E is the statement of N050, but only under (M*). For the pairs in Section 5-8 the hypothesis is false, for the other open pairs it is unproved and doubtful. So no new pair is settled and N041, N045, N050 stay as they are. Unconditional are Theorem A, Theorem B (homogeneous zero fields with the density maximum at the vertex are flat; for non-integer s there are none) and, under (L'), Theorem D. Theorem B does not imply N045 or N050, since blow-ups of zero fields need not be homogeneous.
**Novelty of Theorem A (short search, 30 December 2026).** Known: M. Melnikov 1995 (s=1, squared Menger curvature); L. Prat, IMRN 2004, Lemma 4.2: for 0<s<1 only the two-sided bound (2-2^s)L^{-2s}<=p_s<=2^{1+s}L^{-2s}, L the largest side (repeated in Mateu, Prat, Verdera, arXiv math/0411441, Lemma 2.1); H. Farag, Publ. Mat. 43 (1999), Theorem 2, and Pacific J. Math. 196 (2000): for integers m>=2 no non-negative identity of Melnikov type, in any L^k; Chousionis, Mateu, Prat, Tolsa 2012 and Chousionis, Prat, arXiv 1401.6863: positivity for other kernels, of homogeneity -1 and -s with 0<s<1. I found no exact formula for general s and no integral over an ideal triangle. The formula is new as far as this search shows; it gives Prat's positivity for 0<s<1 at once and is consistent with Farag's sign change. Its proof is Green's formula for N^{-s}. Theorem B: I know no earlier statement of this form (not searched in depth).
**Not checked.** The proofs of [C], Theorem 4, [D5], Theorem 17 and of Theorem X (audited elsewhere); the numerical items (a) to (c) of Section 5 of the text and its counterexamples for the trace (s=2,4,8), which are consistent with my formulas; (2.1) for the examples marked "multistart" or "scan" in 5-8.
Programs: `n045_D6_audit_code/` (outputs in `outputs.txt`).
