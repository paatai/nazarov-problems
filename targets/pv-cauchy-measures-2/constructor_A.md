Curated by Paata Ivanisvili

# N054: complex measures whose principal-value Cauchy transform vanishes almost everywhere are sums of atoms and rectifiable measures; the sets that carry them

Constructor A, target `pv-cauchy-measures-2`. Main problem of the task: N054 (N060 was not touched). Started Tuesday 22 December 2026, 04:18 PT.

**Status: the first open point of the sheet is settled; the full characterization is still partial.**
(1) A complex solution without atoms has finite upper linear density almost everywhere. So every complex solution is a countable sum of point masses plus a measure g H^1 on countably many rectifiable curves. The sheet had this for positive measures, and for complex measures under the hypothesis of finite upper density.
(2) This is a special case of a structure theorem for all complex measures with finite maximal Cauchy transform. For positive measures it is Tolsa's theorem (GAFA 2007). The proof given here is different and does not use his theorem.
(3) A Borel set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. The solutions are explicit: 2 sinh((1/2) int_E dw/(z-w)). On the line they are positive, for every set of positive length.
(4) By-product: explicit positive solutions on Cantor sets of positive length in R that are not critical with respect to any compact polar set (for a conjecture of Martinez-Finkelshtein and Rakhmanov; a preprint of 5 December 2026 announced such a measure first).
Not claimed: an explicit list of all pairs (E,g).

---

# 1. Claims

**Notation.** B(x,r) is the closed disc, dA is area, H^1 is length. nu is a finite complex Borel measure on C, mu=|nu|, nu=f mu with |f|=1.
    C_r nu(x) = int_{|x-y|>r} dnu(y)/(x-y),   C_* nu(x) = sup_{r>0}|C_r nu(x)|,   C(nu)(x) = lim_{r->0} C_r nu(x),   Theta(x,r) = mu(B(x,r))/r.
Cnu(z) = int dnu(w)/(z-w) is defined for dA-almost every z. nu is a *solution* if C(nu)=0 mu-almost everywhere. A *rectifiable curve* is a curve of finite length. A Borel set E is *purely unrectifiable* if H^1(E∩Gamma)=0 for every rectifiable curve Gamma, and *countably 1-rectifiable* if H^1-almost all of E lies in a countable union of rectifiable curves. q is the *approximate limit* of a function u at x if for every eta>0 the area of {z in B(x,r): |u(z)-q|>eta} is o(r^2) as r->0.
x is a *tame point* of nu if for some M<infinity: (|C_r nu(x)|-M)^+ = o(Theta(x,r)) as r->0. Let X(nu) be the set of tame points. It contains every x with C_* nu(x)<infinity (so every x at which C(nu)(x) exists), and every x with C_r nu(x)=o(Theta(x,r)).

**Theorem 1.** For mu-almost every x in X(nu), either nu({x}) is not 0, or limsup_{r->0} Theta(x,r) < infinity.

**Theorem 2.** mu|_{X(nu)} = sum_j a_j delta_{z_j} + sum_i g_i H^1|_{Gamma_i} + mu_0 with countable sums, a_j>0, rectifiable curves Gamma_i, 0<=g_i in L^1(H^1|_{Gamma_i}), and Theta(x,r)->0 as r->0 for mu_0-almost every x.

**Theorem 3.** Let C(nu) exist mu-almost everywhere and take only countably many values mu-almost everywhere; for instance, let nu be a solution. Then mu_0=0, so nu = sum_j m_j delta_{z_j} + sum_i g_i H^1|_{Gamma_i} with complex m_j and g_i. In particular:
(a) every solution without atoms is carried by countably many rectifiable curves and is absolutely continuous with respect to arc length;
(b) a solution carried by a purely unrectifiable set, for instance by a set of length zero, is purely atomic.

**Theorem 4.** A complex measure nu without atoms is a solution if and only if nu = g H^1|_E, where E is a countably 1-rectifiable Borel set, g in L^1(H^1|_E), g is not 0 on E, and (Cnu)^2 has an approximate limit (with respect to area) at H^1-almost every point of E. The approximate limit at x is then -pi^2 g(x)^2 tau(x)^{-2}, tau(x) a unit tangent of E at x.

**Theorem 5.** (i) Let E in R be a bounded Borel set of positive length and h(x) = p.v. int_E dt/(x-t). Then dnu_E = (2/pi) cosh(h/2) 1_E dx is a positive solution without atoms, nu_E(R)=|E|, and Cnu_E(z) = 2 sinh( (1/2) int_E dt/(z-t) ) off R.
(ii) There is an absolute constant kappa_0>0 such that the following holds. Let Gamma={t+i gamma(t)} with |gamma'|<=kappa_0, E in Gamma a bounded Borel set of positive length, b(z)=int_E dw/(z-w), and b_pv its principal value on Gamma. Then dnu_E = (2/pi) cosh(b_pv/2) dw|_E is a finite, non-zero complex solution without atoms, and Cnu_E = 2 sinh(b/2) off Gamma.
(iii) A Borel set E in C carries a non-zero complex solution without atoms if and only if E is not purely unrectifiable.

**Corollary 6.** Let E in R be compact, with positive length and empty interior. The positive measure nu_E of Theorem 5(i) has compact support, finite logarithmic energy and C(nu_E)=0 nu_E-almost everywhere, and it is not critical with respect to any compact polar set.

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem 1 | [proved] | T1 theorem of Nazarov, Treil and Volberg; covering theorems of Vitali and Besicovitch |
| Theorem 2 | [proved] | Theorem 1; the same T1 theorem; Leger's theorem (finite curvature implies rectifiable) |
| Theorem 3 | [proved] | Theorem 2; [P, Theorem 1.1]: no charge on the points of zero density where C(nu) equals a constant (verified earlier in this project) |
| Theorem 4 | [proved] | Theorem 3; tangent measures of rectifiable measures |
| Theorem 5 (i) | [proved] | Herglotz representation |
| Theorem 5 (ii) | [proved] | Coifman-McIntosh-Meyer; John-Nirenberg |
| Theorem 5 (iii) | [proved] | (ii) and Theorem 3 |
| Corollary 6 | [proved] | Theorem 5(i) |
| positivity of the symmetrized kernel; Theorem 5 (i), (ii) for four intervals, error 4e-7 | [numerical] | code_A/ |

---

# 3. The truncated kernel and its symmetrization

c, C, C', C_1,... are absolute constants unless their arguments are listed; C may change from line to line.

Fix chi in C^infinity([0,infinity)), nondecreasing, chi=0 on [0,1], chi=1 on [2,infinity). Let 0<delta<=1/100 and let Phi:C->(0,infinity) be delta-Lipschitz with inf Phi>0. Put Phi(x,y)=(Phi(x)+Phi(y))/2 and
    k(x,y) = chi(|x-y|/Phi(x,y))/(x-y),  k(x,x)=0;     T sigma(x) = int k(x,y) dsigma(y) for finite complex measures sigma.

(3.1) k(y,x)=-k(x,y); k(x,y)=0 if |x-y|<=Phi(x,y); k(x,y)=1/(x-y) if |x-y|>=2Phi(x,y), in particular if |x-y|>=2.1Phi(x).
(3.2) If k(x,y) is not 0, then |x-y|>=0.99max(Phi(x),Phi(y)). So |k(x,y)| <= min(1/|x-y|, 2/Phi(x), 2/Phi(y)).
(3.3) |k(x,y)-k(x',y)| <= C|x-x'|/|x-y|^2 if |x-x'|<=|x-y|/2.
(3.4) |k(x,y)-k(x',y)| <= C|x-x'|/(|x-y|+Phi(x)+Phi(y))^2 if |x-x'|<=Phi(x)/10.
By (3.1) the same holds in the second variable.
*Proof.* |x-y|>Phi(x,y)>=Phi(x)-(delta/2)|x-y| gives (3.2). For (3.3), (3.4): the local Lipschitz constant of k(.,y) at x'' is at most C|x''-y|^{-2} if |x''-y|>=Phi(x'',y), and 0 if |x''-y|<Phi(x'',y), because chi'(t) is not 0 only for 1<=t<=2 and Phi is delta-Lipschitz. By (3.2) it is at most C(|x''-y|+Phi(x'')+Phi(y))^{-2}. Integrate over the segment [x,x']; on it |x''-y|>=|x-y|/2 in (3.3), and |x''-y|+Phi(x'')+Phi(y) >= (|x-y|+Phi(x)+Phi(y))/2 in (3.4). QED

For points x,y,z let S(x,y,z) = Re[ k(x,y)conj k(x,z) + k(y,x)conj k(y,z) + k(z,x)conj k(z,y) ].

**Lemma 3.1.** (i) If Phi(x)=Phi(y)=Phi(z), then S(x,y,z)>=0.
(ii) In general S(x,y,z) >= -C_3 delta Phi(x)^{-2} 1{|x-y|<=3Phi(x), |x-z|<=3Phi(x)}.
(iii) For every finite positive measure sigma, int|T sigma|^2 dsigma = (1/3) iiint S dsigma^3.

*Proof.* (iii) k is bounded, so int|T sigma|^2dsigma = iiint k(x,y)conj k(x,z)dsigma^3 converges absolutely; it is real, and permuting the variables gives three times the same value.
(i), (ii). If two of the points coincide, S is 0 or |k|^2>=0. Let the points be distinct, a=|y-z|, b=|x-z|, c=|x-y|, and X,Y,Z the angles at x,y,z. S is symmetric, so we may assume a>=b>=c. Then cosY,cosZ>=0. As Re[1/((x-y)conj(x-z))] = cosX/(bc),
    S = chi_b chi_c cosX/(bc) + chi_a chi_c cosY/(ac) + chi_a chi_b cosZ/(ab),   chi_a=chi(a/Phi(y,z)), chi_b=chi(b/Phi(x,z)), chi_c=chi(c/Phi(x,y)).
Melnikov's identity says cosX/(bc)+cosY/(ac)+cosZ/(ab) = c_M^2/2 >= 0, c_M=c_M(x,y,z) the Menger curvature (the inverse of the circumradius). If cosX>=0, then S>=0. If cosX<0, we multiply Melnikov's inequality by chi_b chi_c and get
(3.5)   S >= chi_c(chi_a-chi_b)cosY/(ac) + chi_b(chi_a-chi_c)cosZ/(ab).
If Phi has the same value at the three points, then chi_a>=chi_b>=chi_c, since chi is nondecreasing. This proves (i).
In general S>=0 if chi_a=1. Let chi_a<1. Then a<2Phi(y,z); as Phi is delta-Lipschitz, the three values of Phi have quotients in [0.9,1.1] and a<=3Phi(x). Since |Phi(x,z)-Phi(y,z)|<=delta c/2 and b<=a, b/Phi(x,z) <= a/Phi(y,z)+C delta c/Phi(x), so chi_b-chi_a <= C delta c/Phi(x). In the same way chi_c-chi_a <= C delta b/Phi(x).
By (3.5), S >= -C delta(chi_b+chi_c)/(a Phi(x)). If chi_b+chi_c>0, then a>=0.9Phi(x) by (3.2). This is (ii); if x is another vertex of the triangle, only C_3 changes. QED

(3.6) If Phi is replaced by the constant t->0, then S(x,y,z)->c_M(x,y,z)^2/2 for distinct x,y,z.

# 4. An L^2 bound that does not depend on the number of scales

**Lemma 4.1.** Let 0<delta<=1/100, A_1>=1, M_0>=1. There are N=N(delta,A_1,M_0)<infinity and eps_1=eps_1(delta) in (0,1) with the following property. Let mu_0 be a positive measure on B(0,3), f a Borel function with |f|<=1, F in B(0,3) a non-empty compact set, and Phi a delta-Lipschitz function with inf Phi>0, Phi<=1 on B(0,3), Phi(x)>=delta dist(x,F) for all x. Suppose
(a) mu_0(B(x,r)) <= A_1 r for all x in C, r>=Phi(x);
(b) |T(f mu_0)(x)| <= M_0 for all x in B(0,4);
(c) int_{B(y,r)}|1-f|dmu_0 <= eps_1^{1/2} mu_0(B(y,r)) for all y in F, r>0.
Then int|T(h mu_0)|^2dmu_0 <= N^2 int|h|^2dmu_0 for all h in L^2(mu_0).

N does not depend on inf Phi. The proof is an application of the T1 theorem. In this proof C(.) denotes constants that depend on the arguments listed.

*Smearing.* Let pi be the measure dpi(y,y~) = dmu_0(y) 1{|y-y~|<=Phi(y)/10} dA(y~)/(pi(Phi(y)/10)^2) on C x C. Its first marginal is mu_0. Let mu~ be its second marginal; it is carried by B(0,4). For functions g on the first factor let g~(y~) = E_pi(g(y)|y~), and for functions G on the second factor let G^(y) = E_pi(G(y~)|y). Both maps are contractions between L^2(mu_0) and L^2(mu~). The second marginal of f dpi is f~mu~, |f~|<=1.

(4.1) mu~(B(x,r)) <= C A_1 r for all x in C, r>0.
Let y~ in B(x,r), |y-y~|<=Phi(y)/10. As Phi(y)<=Phi(x)+delta|x-y|, |x-y|<=1.01(r+Phi(x)/10). If r>=Phi(x)/2, this is at most 2r, and mu~(B(x,r))<=mu_0(B(x,2r))<=2A_1r. If r<Phi(x)/2, then |x-y|<=Phi(x) and Phi(y)>=0.99Phi(x), so on B(x,r) the measure mu~ has a density with respect to area which is at most C Phi(x)^{-2}mu_0(B(x,Phi(x))) <= C A_1/Phi(x), and mu~(B(x,r)) <= C A_1r^2/Phi(x) <= C A_1 r.

(4.2) Let P(x,y) = Phi(x)(|x-y|+Phi(x)+Phi(y))^{-2}. Then iint (P(x,y)+P(y,x)) |g(y)||h(x)| dmu_0(y)dmu_0(x) <= C A_1 ||g|| ||h|| in L^2(mu_0).
Indeed int P(x,y)|g(y)|dmu_0(y) <= sum_{j>=0} 4^{1-j}Phi(x)^{-1} int_{B(x,2^jPhi(x))}|g|dmu_0 <= C A_1 sup_{r>0} mu_0(B(x,r))^{-1}int_{B(x,r)}|g|dmu_0 by (a), and the centred maximal function of mu_0 is bounded on L^2(mu_0) (Besicovitch). The term P(y,x) is the transposed one.

(4.3) Let N_0 be the norm of h->T(h mu_0) on L^2(mu_0) and N~ the norm of h->T(h mu~) on L^2(mu~). Both are finite since k is bounded, and |N_0-N~| <= C A_1.
For g,h in L^2(mu_0), iint k(x,y)g(y)h(x)dmu_0dmu_0 = iint k(x,y)g(y)h(x)dpi(y,y~)dpi(x,x~). By (3.4) (used in both variables), |k(x,y)-k(x~,y~)| <= C(P(x,y)+P(y,x)) on the support of pi x pi. By (4.2) the replacement of k(x,y) by k(x~,y~) costs at most C A_1||g|| ||h||, and the new integral is the form of T for mu~ at the functions g~,h~. So N_0<=N~+C A_1. The other inequality follows in the same way with G^,H^.

*The T1 theorem.* We use the following case of [NTV, Theorems 0.1 and 0.3; definitions in Sections 0.1 and 1.1]: *let sigma be a positive measure on C with sigma(B(x,r))<=r for all x, r; let K be a bounded antisymmetric kernel with |K(x,y)|<=C|x-y|^{-1} and |K(x,y)-K(x',y)|<=C|x-x'||x-y|^{-2} for |x-y|>=2|x-x'|; let lambda>1. If for every square Q there is a constant c_Q with int_Q|int K(x,y)dsigma(y)-c_Q|^2dsigma(x) <= B^2sigma(lambda Q), then the operator with kernel K has norm at most C(lambda)(1+B) on L^2(sigma).*
(Bounded kernels are allowed there: Section 0.3.3, a priori bounded operators; any lambda>1 may be used in the definition of BMO, Section 1.1. In [NTV] the bound depends on B in an unspecified way. If B>1, apply the theorem to K/B; so the dependence is linear. Weak boundedness is trivial for a bounded antisymmetric kernel.)
We apply it to sigma=mu~/(C A_1) and K=k. So if for lambda=lambda(delta) and all discs B=B(z,r) with z in supp mu~
(4.4)   int_B|T mu~-c_B|^2dmu~ <= B_1^2 mu~(B(z,lambda r)) for some constant c_B,
then N~ <= C(delta)(A_1+B_1). (A square Q that meets supp mu~ lies in such a disc B with B(z,lambda r) in 8lambda Q.)

*Proof of (4.4).* Let z in supp mu~, r>0, B=B(z,r). The far part of an integral oscillates little:
(4.5) for every r>0 the function x -> int_{|y~-z|>2r}k(x,y~)G(y~)dmu~(y~), |G|<=2, varies on B by at most C r int_{|y~-z|>2r}|y~-z|^{-2}dmu~ <= C A_1.
(On the segment from z to x the distance to y~ is at least |y~-z|/2; use the Lipschitz constant from the proof of (3.3).)
*Case 1: r<=Phi(z).* For x in B, int_{B(z,2r)}|k(x,y~)|dmu~(y~) <= C Phi(z)^{-1}mu~(B(z,2r)) <= C A_1. With (4.5), (4.4) holds with B_1=C A_1.
*Case 2: r>Phi(z).* Let y_z in F be a nearest point to z, d=|z-y_z|; then d<=Phi(z)/delta<r/delta. On B write
    T mu~ = T(f~mu~) + T((1-f~)1_{B(z,2r)}mu~) + T((1-f~)1_{C\B(z,2r)}mu~) = I+II+III.
III varies by at most C A_1 on B. For II,
    int_B|II|^2dmu~ <= N~^2 int_{B(z,2r)}|1-f~|^2dmu~ <= 2N~^2 int 1{y~ in B(z,2r)}|1-f(y)|dpi(y,y~) <= 2N~^2 int_{B(y_z,4r/delta)}|1-f|dmu_0,
since y~ in B(z,2r) implies |y-z|<=3r. By (c) this is at most 2N~^2eps_1^{1/2}mu_0(B(y_z,4r/delta)). If y in B(y_z,4r/delta), then |y-z|<=5r/delta, Phi(y)<=Phi(z)+5r<=6r, and so y~ in B(z,6r/delta). Hence int_B|II|^2dmu~ <= 2N~^2eps_1^{1/2}mu~(B(z,6r/delta)).
For I we compare with T(f mu_0), which is bounded by M_0 on B(0,4): T(f~mu~)(x)-T(f mu_0)(x) = int (k(x,y~)-k(x,y))f(y)dpi(y,y~) = D_1(x)+D_2(x), where D_1 is the part with y in B(z,3r).
If |y-z|>3r, then Phi(y)<=Phi(z)+delta|y-z|<=0.4|y-z|, so |y~-z|>=0.9|y-z|>=2r, and as in (4.5) D_2 varies on B by at most C r int_{|y-z|>3r}|y-z|^{-2}dmu_0 <= C A_1.
By (3.4), |D_1(x)| <= C int_{B(z,3r)}P(y,x)dmu_0(y). For H>=0 in L^2(mu~) with support in B, int|D_1|H dmu~ <= C int int_{B(z,3r)}P(y,x)dmu_0(y) H^(x)dmu_0(x) (P(y,x~)<=4P(y,x) on the support of pi), and by (4.2) this is at most C A_1mu_0(B(z,3r))^{1/2}||H||. So int_B|D_1|^2dmu~ <= C A_1^2mu_0(B(z,3r)) <= C A_1^2mu~(B(z,4r)).
Altogether (4.4) holds with lambda=6/delta and B_1 = C(M_0+A_1+eps_1^{1/4}N~).

*End of the proof.* N~ <= C(delta)(A_1+M_0+eps_1^{1/4}N~). Choose eps_1 with C(delta)eps_1^{1/4}<=1/2. As N~ is finite, N~ <= 2C(delta)(A_1+M_0), and (4.3) gives the lemma. QED

# 5. The measure near a stopped point is close to a line

## 5.1. Symmetric measures of linear growth

**Lemma 5.1.** Let sigma be a non-zero positive Radon measure on C with sigma(B(0,r))<=C_s(1+r) for r>0, such that for all w in supp sigma and all psi in C_c((0,infinity))
(5.1)   int psi(|w-w'|)(w-w')dsigma(w') = 0.
Then supp sigma is a point, or supp sigma={p+jv: j in Z} with v not 0, or sigma=c H^1|_L with a line L and c>0. If sigma is finite, supp sigma is a point.

(Compare Mattila's classification of symmetric measures in the plane, [M95]. The short proof below uses the growth condition; it follows the moment method of Preiss.)

*Proof.* We may assume 0 in supp sigma. By dominated convergence (5.1) holds for psi(t)=exp(-st^2), s>0. Let <.,.> be the real scalar product, I(s)=int exp(-s|w'|^2)dsigma(w'), and let M(s) be the symmetric non-negative real 2x2 matrix with M(s)w = 2s I(s)^{-1} int w'<w,w'>exp(-s|w'|^2)dsigma(w').
For w=0, (5.1) gives int w'exp(-s|w'|^2)dsigma=0. For w in supp sigma we multiply (5.1) by -exp(s|w|^2) and get 0 = int (w'-w)exp(2s<w,w'>-s|w'|^2)dsigma(w'). With exp(u)=1+u+O(u^2e^{|u|}), u=2s<w,w'>,
    0 = -wI(s)+I(s)M(s)w+Rem,   |Rem| <= C_w s^2 int (|w'|+|w|)|w'|^2exp(-s|w'|^2/2)dsigma(w')   (0<s<=1),
because 2s|w||w'| <= s|w'|^2/2+2s|w|^2. By the growth condition Rem=O(1) as s->0, and Rem=O(s^{1/2}) if sigma is finite. If sigma is infinite, then I(s)->infinity; if it is finite, I(s)->sigma(C)>0. So in both cases M(s)w->w as s->0, for every w in supp sigma.
The trace of M(s) is 2sI(s)^{-1}int|w'|^2exp(-s|w'|^2)dsigma = -2sI'(s)/I(s). If sigma is finite, the trace tends to 0 by dominated convergence, so supp sigma={0}. If supp sigma contained two linearly independent vectors, M(s) would tend to the identity, so -sI'(s)/I(s)>=0.9 for 0<s<=s_0 and I(s)>=I(s_0)(s_0/s)^{0.9}; but I(s)<=C s^{-1/2} for s<=1 by the growth condition. So supp sigma lies in a line through 0, say in R.
For w in supp sigma let sigma_+ and sigma_- be the images of sigma restricted to {t>w} and {t<w} under t->|t-w|. By (5.1), int psi(s)s dsigma_+(s)=int psi(s)s dsigma_-(s) for all psi in C_c((0,infinity)), so sigma_+=sigma_-: sigma is invariant under the reflection of R at every point w of its support. Hence supp sigma is invariant under these reflections and under the translations by 2(w-w'), w,w' in supp sigma.
If supp sigma has an accumulation point, then w-w' can be arbitrarily small and not 0, so supp sigma=R; then sigma is invariant under all reflections, hence under all translations, and sigma is a multiple of H^1|_R. If supp sigma is discrete with at least two points, take two neighbours p<q in it. Reflecting at q, then at 2q-p, and so on, and in the other direction, we see that supp sigma={p+j(q-p)}. QED

## 5.2. Normalized configurations

Let eps in (0,1/100). An *eps-configuration* consists of a finite complex measure nu=f mu, mu=|nu|, |f|=1, and a compact set F_0 with
(N1) mu(B(0,1))=1 and mu(B(0,r))<=2r for r>=1;
(N2) |C_r nu(x)| <= eps(1+Theta(x,r)) for x in F_0 and 0<r<=20;
(N3) int_{B(0,20)}(1_{C\F_0}+|f-1|)dmu <= eps;
(N4) mu({x})=0 and limsup_{r->0}Theta(x,r)=infinity for x in F_0.
Let F_1 be the set of all x in F_0∩B(0,3) such that int_{B(x,r)}(1_{C\F_0}+|f-1|)dmu <= eps^{1/2}mu(B(x,r)) for 0<r<=10.

Let A>=100. For x in B(0,3): Theta(x,r)<=2(r+3)/r<=8 for r>=1, and Theta(x,r)<=mu(B(0,4))/r<=8/r for r<=1. For x in F_1 let
    l(x) = max{ r in (0,1]: Theta(x,r)>=A }.
The set is not empty by (N4), and the maximum exists because r->mu(B(x,r)) is upper semicontinuous. We have
(5.2)   l(x)<=8/A,   Theta(x,l(x))=A,   Theta(x,r)<=A for all r>=l(x).

**Lemma 5.2 (flatness).** For every K>=1 there are A_*(K)>=100 and eps_*(K)>0 such that for every eps-configuration with eps<=eps_*(K), every A>=A_*(K) and every y in F_1 there is a line L through 0 with
(5.3)   | int h dsigma - (1/2)int_L h dH^1 | <= 1/50   for all h: C->R with Lipschitz constant <=1 and support in B(0,K),
where sigma = sigma_y is defined by sigma(G)=mu(y+l(y)G)/(A l(y)).

*Proof.* Suppose not. Then for some K there are eps_j-configurations (nu_j,f_j,F_{0,j}), eps_j->0, A_j->infinity and y_j in F_{1,j} for which no line works. Let l_j=l(y_j)<=8/A_j->0, sigma_j=sigma_{y_j}, G_j=(F_{0,j}-y_j)/l_j, phi_j(w)=f_j(y_j+l_jw). By (5.2),
(5.4)   sigma_j(B(0,1))=1,   sigma_j(B(0,r))<=max(1,r) for all r>0.
By the definition of F_1, int_{B(0,r)}(1_{C\G_j}+|phi_j-1|)dsigma_j <= eps_j^{1/2}max(1,r) for r<=10/l_j. For w in G_j and 0<t<=20/l_j, (N2) gives, after division by A_j,
(5.5)   | int_{|w-w'|>t} phi_j(w')dsigma_j(w')/(w-w') | <= eps_j(1+sigma_j(B(w,t))/t).
(The scaling: C_{l_jt}nu_j(y_j+l_jw)=A_j int_{|w-w'|>t}phi_jdsigma_j/(w-w') and Theta(y_j+l_jw,l_jt)=A_jsigma_j(B(w,t))/t.)
Pass to a subsequence with sigma_j->sigma weakly (against C_c(C)). Then sigma(B(0,1))>=1 and sigma(B(0,r))<=r for r>=1.

*Step 1: sigma satisfies (5.1) at every w in supp sigma, and at w=0.* Let w in supp sigma. For t>0 liminf sigma_j(B(w,t))>0, while sigma_j(B(w,t)\G_j)->0. So there are w_j in G_j with w_j->w. For w=0 take w_j=0; this is in G_j because y_j in F_{0,j}. Let psi in C_c^1((0,infinity)) have support in [a,b] and put psi_2(t)=t^2psi(t). As psi_2(b)=0,
    int psi_2(|w_j-w'|)phi_j(w')dsigma_j(w')/(w_j-w') = int_a^b psi_2'(t) [int_{|w_j-w'|>t}phi_jdsigma_j/(w_j-w')] dt,
which tends to 0 by (5.5) and (5.4). The replacement of phi_j by 1 changes the left side by at most a^{-1}||psi_2||_inf int_{B(0,|w|+b+1)}|phi_j-1|dsigma_j->0. By weak convergence, int psi_2(|w-w'|)/(w-w')dsigma(w')=0. The complex conjugate of this is (5.1). For psi in C_c((0,infinity)) approximate.

*Step 2: supp sigma has no isolated point.* Let p be an isolated point of supp sigma, m=sigma({p})>0, and choose s in (0,1) with B(p,2s)∩supp sigma={p}. Let D=B(p,s) and m_j=sigma_j(D). Then m_j->m, sigma_j(D\B(p,s'))->0 for 0<s'<s, and sigma_j(D\G_j)->0.
Let r_j=inf{r>0: sigma_j(D∩B(z,r))>=(9/10)m_j for some z in C}. Then r_j->0. By compactness there is z_j with sigma_j(D∩B(z_j,r_j))>=(9/10)m_j, where B(z_j,0)={z_j}, and z_j->p. For large j, r_j>0: otherwise sigma_j({z_j})>=(9/10)m_j; since F_{0,j} contains no atoms, z_j is not in G_j, and sigma_j(D\G_j)>=(9/10)m_j, which is false for large j. By the definition of r_j, sigma_j(D∩B(z,r))<(9/10)m_j for all z and r<r_j.
*Claim: for large j, |x-z_j|<10r_j for all x in G_j∩B(p,s/4).* Let x in G_j∩B(p,s/4), d=|x-z_j|>=10r_j. For large j, d<=s/3. The annulus R={w': 0.8d<|x-w'|<=1.2d} contains B(z_j,r_j) and lies in D. For w' in B(z_j,r_j), |1/(x-w')-1/(x-z_j)| <= r_j/(0.9d^2) <= 1/(9d). So the part of R in B(z_j,r_j) contributes to int_R dsigma_j(w')/(x-w') at least (9/10)m_j(8/9)/d=0.8m_j/d in absolute value; the rest of R has mass at most m_j/10 and contributes at most m_j/(8d).
The replacement of 1 by phi_j costs at most (0.8d)^{-1}int_D|phi_j-1|dsigma_j=o(1)/d. Hence |int_R phi_jdsigma_j/(x-w')|>=m_j/(2d) for large j, uniformly in x. But by (5.5) for t=0.8d and t=1.2d this integral is at most 2eps_j(1+m_j/(0.8d)), which is smaller than m_j/(2d) for large j, as d<=1. This proves the claim.
By the claim and sigma_j(D\G_j)->0, sigma_j(B(p,s/4)\B(z_j,10r_j))->0. Let tau_j be the image of m_j^{-1}sigma_j|_{B(p,s/4)} under w'->(w'-z_j)/r_j. Then tau_j(C)->1 and tau_j(C\B(0,10))->0, so for a subsequence tau_j->tau weakly, tau a probability measure on B(0,10). As tau_j(B(u,1/2))<=9/10+o(1) for all u, tau is not a point mass.
On the other hand tau satisfies (5.1) at every u in supp tau: as in Step 1 there are u_j->u with x_j=z_j+r_ju_j in G_j, and for psi in C_c^1((0,infinity)) with support in [a,b] and j large (so that B(x_j,br_j) lies in B(p,s/4)),
    | int psi_2(|u_j-u'|)dtau_j(u')/(u_j-u') | <= (r_j/m_j)[ ||psi_2'||_1 max_{a<=t<=b}|int_{|x_j-w'|>tr_j}phi_jdsigma_j/(x_j-w')| + ||psi_2||_inf(ar_j)^{-1}int_D|phi_j-1|dsigma_j ].
By (5.5) the maximum is at most eps_j(1+m_j/(ar_j)), since B(x_j,tr_j) lies in D. So the right side tends to 0, and (5.1) follows as before.
Now let u be a point of supp tau with |u| maximal, and psi>=0. Then <u-u',u>=|u|^2-<u',u>>=0 on supp tau, with equality only for u'=u (if u=0, then supp tau={0}). By (5.1), int psi(|u-u'|)<u-u',u>dtau(u')=0 for all psi>=0, so supp tau={u}. This is a contradiction, since tau is not a point mass.

*Step 3: conclusion.* By Lemma 5.1 and Step 2, sigma=c H^1|_L with a line L. By (5.1) at w=0 the foot of the perpendicular from 0 to L is 0, so 0 in L. From sigma(B(0,1))>=1 and sigma(B(0,1))<=1 we get c=1/2. So sigma_j->(1/2)H^1|_L weakly. The functions h in (5.3) form a compact set in C_c(B(0,K+1)), so the convergence is uniform for them, and (5.3) holds for large j. This is a contradiction. QED

# 6. Proof of Theorem 1

## 6.1. Reduction to eps-configurations
Suppose that Theorem 1 is false. Then mu(X)>0 for the set X of all x in X(nu) with mu({x})=0 and limsup_{r->0}Theta(x,r)=infinity. (All functions of r used here are right-continuous, so the sets are Borel.) By Egorov's theorem there are M<infinity, r_1>0, a compact set F' in X with mu(F')>0 and a nondecreasing function omega on (0,r_1] with omega(r)->0 as r->0, such that
    |C_r nu(x)| <= M+omega(r)Theta(x,r)   for x in F', 0<r<=r_1.
By Besicovitch's differentiation theorem there is x_0 in F' with mu(B(x_0,r))^{-1}int_{B(x_0,r)}(1_{C\F'}+|f-f(x_0)|)dmu->0 as r->0. We may assume x_0=0 and f(0)=1 (multiply nu by a constant of modulus 1).
Let s(r)=sup_{t>=r}Theta(0,t); this is finite, and s(r)->infinity as r->0. For every t>0 there is r_0>=t with Theta(0,r_0)>=s(t)/2, and r_0->0 as t->0. So there are arbitrarily small r_0 with D_0:=Theta(0,r_0) arbitrarily large and Theta(0,r)<=2D_0 for r>=r_0.
Put nu'(G)=nu(r_0G)/(D_0r_0), F_0=F'/r_0. Then Theta'(x,r)=Theta(r_0x,r_0r)/D_0 and C_r nu'(x)=C_{r_0r}nu(r_0x)/D_0. So if 20r_0<=r_1, then for x in F_0 and r<=20
    |C_r nu'(x)| <= M/D_0+omega(20r_0)Theta'(x,r).
Hence for every eps>0 there is an eps-configuration (N1)-(N4). *We show that for some absolute eps>0 there is none.* This contradiction proves Theorem 1.

## 6.2. The parameters and the good set
delta in (0,1/100] will be an absolute constant, then A>=100 an absolute constant that depends on delta, then eps depends on delta and A. We shall use eps<=delta. Let an eps-configuration be given.
Fix phi_0 in C_c^infinity(C), 0<=phi_0<=1, phi_0=1 on B(0,2), supp phi_0 in B(0,3), |grad phi_0|<=2, and put mu_0=phi_0mu, nu_0=phi_0nu=f mu_0. So mu_0(C)<=6. Let F_1 and l be as in 5.2.
By the maximal inequality for centred discs (Besicovitch), applied to mu and to mu_0, there is a set F_2 in F_1 with mu_0(C\F_2)<=C eps^{1/2} and
(6.1)   int_{B(x,r)}|1-f|dmu_0 <= eps^{1/2}mu_0(B(x,r))   for x in F_2 and all r>0.
As l>0 on F_2 and {l>=t} is relatively closed, there are l_0>0 and a compact set F in F_2 with l>=l_0 on F and mu_0(C\F)<=C eps^{1/2}. In particular F is not empty and mu(F∩B(0,1))>=1-C eps^{1/2}>=1/2.
Let
(6.2)   Phi(x) = max{ delta dist(x,F), sup_{y in F}(l(y)-delta|x-y|) }.
Phi is delta-Lipschitz, Phi>=l_0/2, Phi>=l on F, and Phi<=max(7delta,8/A)<=1/10 on B(0,4). Let k, T, S be as in Section 3 for this Phi.
(6.3) *Growth.* mu(B(x,r))<=(2A/delta)r for x in C, r>=Phi(x); and mu(B(x,r))<=A r for x in F, r>=Phi(x).
Let y in F be nearest to x, d=|x-y|<=Phi(x)/delta<=r/delta. Then r+d>=Phi(x)+d>=l(y), so mu(B(x,r))<=mu(B(y,r+d))<=A(r+d) by (5.2).

## 6.3. T nu_0 is bounded on F
(6.4)   |T nu_0(x)| <= C_1(1+delta A) for x in F,     |T nu_0(x)| <= C_1A/delta for x in B(0,4).
*Proof.* Let x in F. For 0<r<8, since phi_0(y)=0 if |x-y|>8,
    C_r nu_0(x) = phi_0(x)(C_r nu(x)-C_8 nu(x)) + int_{r<|x-y|<=8}(phi_0(y)-phi_0(x))dnu(y)/(x-y),
and C_r nu_0(x)=0 for r>=8. The last integral is at most 2mu(B(0,11))<=44. By (N2), |C_8nu(x)|<=4eps, and |C_r nu(x)|<=eps(1+A) for r>=l(x). So
(6.5)   |C_r nu_0(x)| <= C+eps A   for x in F and r>=l(x).
Now int chi(|x-y|/Phi(x))dnu_0(y)/(x-y) = int_1^2 chi'(t)C_{tPhi(x)}nu_0(x)dt is at most C+eps A in absolute value, because Phi(x)>=l(x). The functions chi(|x-y|/Phi(x)) and chi(|x-y|/Phi(x,y)) differ only if 0.9Phi(x)<=|x-y|<=2.1Phi(x), and there by at most C|x-y||1/Phi(x)-1/Phi(x,y)|<=C delta. So T nu_0(x) differs from the last integral by at most C delta mu(B(x,2.1Phi(x)))/Phi(x)<=C delta A, by (6.3). As eps<=delta, this proves the first bound.
Let x in B(0,4), let y in F be nearest to x, d=|x-y|, rho=10(d+Phi(x)). Then rho>=l(y). If |w-y|>rho, then |x-w|>=9Phi(x), so k(x,w)=1/(x-w), and |1/(x-w)-1/(y-w)|<=2d/|y-w|^2. By (5.2), int_{|w-y|>rho}2d|y-w|^{-2}dmu<=4dA/rho<=A. By (6.5) int_{|w-y|>rho}k(x,w)dnu_0(w) is at most C+eps A+A. By (3.2) the rest of T nu_0(x) is at most (2/Phi(x))mu(B(y,rho))<=20A(d+Phi(x))/Phi(x)<=40A/delta. QED
As mu_0(C\F)<=C eps^{1/2}, it follows that
(6.6)   int|T nu_0|^2dmu_0 <= C_2( 1+delta^2A^2+(A/delta)^2eps^{1/2} ).

## 6.4. The energy from below
**Lemma 6.1.** There are an absolute constant c_5>0 and A_0(delta), eps_0(delta)>0 such that for A>=A_0(delta), eps<=eps_0(delta)
    iiint S^+ dmu_0^3 >= c_5A^2,     iiint S^- dmu_0^3 <= C( delta A^2+(A^2/delta)eps^{1/2} ).
*Proof.* By Lemma 3.1(ii) and (6.3), iiint S^-dmu_0^3 <= C_3delta int Phi(x)^{-2}mu(B(x,3Phi(x)))^2dmu_0(x) <= C_3delta( 9A^2mu_0(F)+(6A/delta)^2mu_0(C\F) ). This is the second inequality.
*Dominant points.* We call y in F dominant if there is no y'' in F with l(y'')>2l(y) and |y-y''|<=l(y'')/delta. For every y in F there is a dominant y* with l(y*)>=l(y) and |y-y*|<=2l(y*)/delta: if y is not dominant, replace it by a point y'' as in the definition, and repeat. Each step doubles l, and l_0<=l<=8/A, so the procedure stops; the steps have total length at most (l(y*)/delta)(1+1/2+1/4+...).
If y is dominant, then
(6.7)   l(y)<=Phi(y)<=2l(y),
since l(y'')-delta|y-y''| is at most 2l(y) if l(y'')<=2l(y), and negative otherwise.
Let A>=32/delta. By Vitali's covering lemma, applied to the discs B(y*,2l(y*)/delta), y in F∩B(0,1), there are dominant points y_1,y_2,... in B(0,3/2) with l_i=l(y_i), such that the discs B(y_i,2l_i/delta) are disjoint and F∩B(0,1) is contained in the union of the discs B(y_i,10l_i/delta). By (5.2), mu(B(y_i,10l_i/delta))<=10A l_i/delta, so
(6.8)   sum_i A l_i/delta >= mu(F∩B(0,1))/10 >= 1/20.
*One stopped disc.* Fix i, and let G_i be the set of all triples (x,y,z) with x in B(y_i,l_i/(4delta)), |x-y|<=l_i/2, 10l_i<|x-z|<=20l_i. All three points lie in B(y_i,l_i/(2delta)), which is contained in B(0,2), so mu_0=mu there. On B(y_i,l_i/(2delta)) we have l_i/2<=Phi<=2.5l_i, by (6.7), (6.2) and the Lipschitz condition.
So k(x,y)=0, k(x,z)=1/(x-z), k(y,z)=1/(y-z), and S(x,y,z)=Re[k(z,x)conj k(z,y)]=cosZ/(|x-z||y-z|)>=1/(500l_i^2) on G_i.
By Lemma 5.2 with K=1/delta (this fixes A_0(delta) and eps_0(delta)) the measure sigma=sigma_{y_i} is close to (1/2)H^1|_L, 0 in L, in the sense of (5.3). We use coordinates w=(x-y_i)/l_i.
 - If |w|<=1/(4delta) and dist(w,L)<=1/10, take h(w')=(1/2-|w-w'|)^+: int_L h dH^1>=0.15, so sigma(B(w,1/2))>=2int h dsigma>=2(0.075-0.02)>=1/10. In the same way, with h(w') = the distance of w' to the complement of {10<|w-w'|<20}, truncated at 1, sigma({10<|w-w'|<=20})>=1.
 - Take h(w)=min((1/10-dist(w,L))^+,(1/(4delta)-|w|)^+). Then int_L h dH^1>=1/(40delta), so sigma({|w|<=1/(4delta), dist(w,L)<=1/10})>=10int h dsigma>=1/(8delta)-1/5>=1/(10delta).
Hence mu^3(G_i)>=(A l_i)^3/(100delta), and
    iiint_{G_i}S dmu_0^3 >= (A l_i)^3/(100delta) * 1/(500l_i^2) = A^2(A l_i/delta)/50000.
The sets G_i are disjoint. Summing and using (6.8), we get the first inequality. QED

## 6.5. Conclusion
By (6.3), (6.4), (6.1) and Phi>=delta dist(.,F), Lemma 4.1 applies with A_1=2A/delta and M_0=C_1A/delta, if eps<=eps_1(delta). So there is N=N(delta,A) with int|T((1-f)mu_0)|^2dmu_0<=N^2int|1-f|^2dmu_0<=2N^2eps; here |1-f|<=2 and (N3) were used. By Lemma 3.1(iii), T mu_0=T nu_0+T((1-f)mu_0) and (6.6),
    c_5A^2 <= iiint S^+dmu_0^3 = 3int|T mu_0|^2dmu_0+iiint S^-dmu_0^3
           <= 6C_2(1+delta^2A^2+(A/delta)^2eps^{1/2}) + 12N^2eps + C(delta A^2+(A^2/delta)eps^{1/2}).
Choose delta so small that 6C_2delta^2+C delta<=c_5/4; then A>=A_0(delta), A>=32/delta, so large that 6C_2<=c_5A^2/4; then eps so small that the terms with eps are together less than c_5A^2/4. This is a contradiction. So there is no eps-configuration for this eps, and Theorem 1 is proved. QED

*Remark.* For positive nu one has f=1, and Section 4 is not needed. The argument is then a short proof of the finite-density part of Tolsa's theorem.

# 7. Proof of Theorems 2 and 3

**Proposition 7.1.** Let K be compact with mu(K)>0, and M>=1 such that C_* nu<=M on K, Theta(x,r)<=M for x in K and all r>0, and limsup_{r->0}Theta(x,r)>=1/M for x in K. Then H^1(K∩Gamma)>0 for some rectifiable curve Gamma.

*Proof.* By [M, Theorem 6.9], H^1(G)/(2M)<=mu(G)<=M H^1(G) for Borel sets G in K; so H^1(K)<infinity. Choose x_0 in K with mu(B(x_0,r))^{-1}int_{B(x_0,r)}(1_{C\K}+|f-f(x_0)|)dmu->0; we may assume x_0=0, f(0)=1. There are arbitrarily small r_0 with Theta(0,r_0)>=1/(2M). Put mu'(G)=mu(r_0G)/r_0, nu'(G)=nu(r_0G)/r_0, K'=K/r_0.
Then mu'(B(0,1))>=1/(2M), Theta'(x,r)<=M for x in K', r>0, C_* nu'<=M on K', and eps:=int_{B(0,20)}(1_{C\K'}+|f'-1|)dmu' tends to 0 with r_0, because mu'(B(0,20))<=20M.
Let delta=1/100, phi_0,mu_0,nu_0 as in 6.2 (with mu',nu'). As in 6.2 there is a compact set F in K'∩B(0,3) with int_{B(x,r)}|1-f'|dmu_0<=eps^{1/2}mu_0(B(x,r)) for x in F, r>0, and mu_0(C\F)<=C eps^{1/2}<1/(4M), if r_0 is small. For 0<t<1/10 let Phi_t(x)=max(delta dist(x,F),t).
The hypotheses of Lemma 4.1 hold with constants that depend only on M: (a) if y in F is nearest to x, d=|x-y|, r>=Phi_t(x), then mu_0(B(x,r))<=mu'(B(y,r+d))<=M(r+d)<=(2M/delta)r. (b) For y in F and r>0, |C_r nu_0(y)|<=2M+2mu'(B(y,8))<=18M, as in the proof of (6.5); and the proof of the second part of (6.4) gives |T nu_0|<=C M/delta on B(0,4) (now Theta'(y,r)<=M for all r). (c) holds if eps<=eps_1(delta).
So with N=N(M), for all t in (0,1/10), int_F|T(1_Fmu_0)|^2dmu_0<=N^2mu_0(F)<=6M N^2. On F the function Phi_t is the constant t. By Lemma 3.1 (iii), (i), (3.6) and Fatou's lemma (mu_0 has no atoms on F), iiint_{F^3}c_M^2dmu_0^3<=36M N^2<infinity.
Let F'=F∩B(0,1). There mu_0=mu', and mu'(F')>=1/(4M). As H^1|_{F'}<=2M mu'|_{F'}, the set F' has positive finite length and iiint_{F'^3}c_M^2(dH^1)^3<infinity. By Leger's theorem [L], H^1-almost all of F' is covered by countably many rectifiable curves. One of them, scaled back, is the curve Gamma. QED

**Proof of Theorem 2.** Let X_+ be the set of all x in X(nu) with 0<limsup_{r->0}Theta(x,r)<infinity. For such x the definition of a tame point gives C_* nu(x)<infinity, and sup_r Theta(x,r)<infinity. So X_+ is the union of the Borel sets X_n={x: C_* nu(x)<=n, sup_rTheta(x,r)<=n, limsup_{r->0}Theta(x,r)>=1/n}, and mu, H^1 have the same null sets in X_n, by [M, Theorem 6.9].
Let R be a countable union of rectifiable curves with mu(X_+∩R) as large as possible. If mu(X_+\R)>0, there are n and a compact set K in X_n\R with mu(K)>0; by Proposition 7.1 there is a rectifiable curve Gamma with H^1(K∩Gamma)>0, so mu(K∩Gamma)>0, which contradicts the choice of R. So mu|_{X_+} is carried by R, and it is absolutely continuous with respect to H^1|_R, which is sigma-finite. By the Radon-Nikodym theorem mu|_{X_+}=sum_i g_iH^1|_{Gamma_i}.
By Theorem 1, mu-almost every other point x of X(nu) is an atom or satisfies Theta(x,r)->0. QED

**Proof of Theorem 3.** If C(nu)(x) exists, x is tame. So Theorem 2 describes mu. Let alpha_1,alpha_2,... be the values of C(nu). By [P, Theorem 1.1] the set of all x with Theta(x,r)->0 and C(nu)(x)=alpha_k has mu-measure 0, for every k. So mu_0=0. Since nu=f mu, the formula for nu follows; (a) is a special case. (b): if mu is carried by E and H^1(E∩Gamma_i)=0 for all i, then the parts g_iH^1|_{Gamma_i} vanish. QED

# 8. Proof of Theorem 4

Let nu=g H^1|_E with E countably 1-rectifiable, g in L^1(H^1|_E), g not 0 on E. So mu=|g|H^1|_E and f=g/|g|. For H^1-almost every x in E: the measures mu_{x,r}(G)=r^{-1}mu(x+rG) converge vaguely to |g(x)|H^1|_{R tau}, tau=tau(x) (see [AFP, Theorem 2.83]), and x is a Lebesgue point of f with respect to mu. Then nu_{x,r}(G)=r^{-1}nu(x+rG) converges vaguely to g(x)H^1|_{R tau}, and S_x=sup_{r>0}Theta(x,r)<infinity. At such a point
(8.1)   Cnu(x+r zeta) = C_r nu(x) - i pi g(x)tau^{-1} sgn Im(zeta/tau) + o(1)   in L^1(B(0,1),dA(zeta)), r->0.
*Proof of (8.1)* (as in [P, Lemma 7.1]). Let |zeta|<=1, M>=2. As |1/(zeta-w)+1/w|<=2/|w|^2 for |w|>M, int_{|w|>M}dnu_{x,r}(w)/(zeta-w)=C_{Mr}nu(x)+O(S_x/M). The map w->(.-w)^{-1} from B(0,M) to L^1(B(0,1)) is continuous, so int_{|w|<=M}dnu_{x,r}(w)/(zeta-w)->g(x)int_{-M}^M dt/(zeta-t tau) in L^1(B(0,1)).
Also C_{Mr}nu(x)-C_r nu(x)=int_{1<|w|<=M}dnu_{x,r}(w)/w->0, and int_{-M}^M dt/(zeta-t tau)=-i pi tau^{-1}sgn Im(zeta/tau)+O(1/M). Let r->0 and then M->infinity. QED

*If nu is a solution without atoms*, then nu=g H^1|_E as above by Theorem 3 (E={g not 0}). By (8.1) and C_r nu(x)->0, Cnu(x+r.) converges in measure on B(0,1) to -+i pi g(x)/tau, so its square converges in measure to -pi^2g(x)^2tau^{-2}. This is the approximate limit.
*Conversely*, let x be a point at which (8.1) holds and at which (Cnu)^2 has an approximate limit q. Let r_j->0 with C_{r_j}nu(x)->c in C∪{infinity}. If c=infinity, then |Cnu(x+r_j.)|->infinity in measure, which is impossible. So c is finite, and with G=i pi g(x)/tau, (8.1) on the two half discs gives (c-G)^2=q=(c+G)^2. As G is not 0, c=0. Hence C_r nu(x)->0. This holds at mu-almost every x, so nu is a solution; it has no atoms. QED

# 9. The sets that carry solutions

## 9.1. Theorem 5(i)
Let b(z)=int_E dt/(z-t). For z=x+iy, y>0, Im b(z)=-int_E y/((x-t)^2+y^2)dt lies in (-pi,0). Let F_E=2sinh(b/2)=e^{b/2}-e^{-b/2}. The argument of e^{b/2} lies in (-pi/2,0), that of e^{-b/2} in (0,pi/2). So Im F_E<0 in the upper half-plane C_+. Also F_E(z)=|E|/z+O(|z|^{-2}) at infinity. By the Herglotz representation F_E(z)=int dnu(t)/(z-t) with a positive measure nu on R of mass |E|; this holds also in C_-, since F_E(conj z)=conj F_E(z).
Let 0<theta<1. In C_+ the function g=e^{i theta pi/2}e^{theta b} has argument in (-theta pi/2,theta pi/2), so |e^{theta b}|<=Re g/cos(theta pi/2). As Re g(.+iy) is positive and harmonic in C_+, int Re g(x+iy)dx/(pi(1+x^2))<=Re g(i+iy), which is bounded for 0<y<=1. The same holds for e^{-theta b}. Hence
(9.1)   sup_{0<y<=1} int_{-R}^R exp(theta|Re b(x+iy)|)dx < infinity for all R<infinity, theta<1.
In particular F_E(.+iy) is bounded in L^p(-R,R), 1<p<2, for 0<y<=1. So nu, the weak limit of -(1/pi)Im F_E(x+iy)dx, is absolutely continuous, with density -(1/pi)Im F_E(x+i0). For almost every x, b(x+i0)=h(x)-i pi 1_E(x), h(x)=p.v.int_E dt/(x-t). So F_E(x+i0)=-2i cosh(h/2) on E, and F_E(x+i0) is real off E.
Thus nu=nu_E. The principal value C(nu_E)(x) is the mean of F_E(x+i0) and F_E(x-i0)=conj F_E(x+i0) for almost every x, so it is 0 almost everywhere on E. QED
(For E=[-1,1]: h=log((1+x)/(1-x)), cosh(h/2)=(1-x^2)^{-1/2}: twice the arcsine measure. If E is a union of intervals [a_j,b_j], then F_E=(prod(z-a_j)-prod(z-b_j))/(prod(z-a_j)(z-b_j))^{1/2}.)

## 9.2. Theorem 5(ii)
Let zeta(t)=t+i gamma(t), E=zeta(E_0). By scaling we may assume E_0 in [0,1], gamma(0)=0, and, changing gamma off [0,1], gamma(t)=0 for t outside [0,2]; b, b_pv on E and nu_E do not change. Let kappa=sup|gamma'|<=kappa_0.
*Step 1.* sup_{0<|y|<1}int_{-3}^3 exp(0.6|Re b(zeta(x)+iy)|)dx < infinity if kappa_0 is small.
Let u_y(x)=Re int_{E_0}dt/(x-t+iy) and D_y(x)=Re b(zeta(x)+iy)-u_y(x)=Re int_{E_0}d_y(x,t)dt, d_y(x,t)=zeta'(t)/(zeta(x)-zeta(t)+iy)-1/(x-t+iy). Expanding in powers of i(gamma(x)-gamma(t))/(x-t+iy) we see that d_y is the kernel of a sum of operators with kernels (gamma(x)-gamma(t))^n(x-t+iy)^{-n-1}, n>=1, applied to zeta'1_{E_0}, and of i gamma'(t)/(x-t+iy).
By [CMM] the operators with y=0 and their maximal truncations have L^2 norm at most C^nkappa^n, and the kernels for y differ from those truncated at |x-t|>|y| by at most C^nkappa^n|y|/(|y|^2+|x-t|^2). So, for kappa_0 small, the operator with kernel d_y has norm at most C kappa on L^2(R), uniformly in y. Moreover |d/dx d_y(x,t)|<=C kappa|x-t|^{-2}. By the usual argument D_y has norm at most C kappa in BMO(R), and its mean over (-3,3) is bounded.
By the theorem of John and Nirenberg int_{-3}^3exp(2.4|D_y|)dx<=C if kappa_0 is small. With (9.1) for theta=0.8 and Hoelder's inequality, int exp(0.6|u_y|+0.6|D_y|)<=(int exp(0.8|u_y|))^{3/4}(int exp(2.4|D_y|))^{1/4}<=C.
*Step 2.* Let F_E=2sinh(b/2). It is holomorphic off the closure of E, F_E(infinity)=0, and |F_E|<=2exp(|Re b|/2). So F_E(zeta(.)+iy) is bounded in L^{6/5}(-3,3) for 0<|y|<1. For almost every x, b has at zeta(x) the non-tangential limits b_pv-+i pi 1_E from above and below (Plemelj; [CMM]). So F_E has the limits F_+-=-+2i cosh(b_pv/2) on E, and F_+=F_- on Gamma\E.
Let phi in C_c^infinity, supported in {|Re z|<3,|Im z|<1/2}. By Green's formula above Gamma+iy and below Gamma-iy, and by the uniform integrability,
    int F_E dbar phi dA = lim_{y->0}(1/2i)int (F_E(zeta+iy)phi(zeta+iy)-F_E(zeta-iy)phi(zeta-iy))zeta'dx = (1/2i)int(F_+-F_-)phi(zeta)zeta'dx = -2int_{E_0}cosh(b_pv/2)phi(zeta)zeta'dx.
For phi supported off the closure of E the left side is 0, since F_E is holomorphic there. So dbar F_E=pi nu_E with nu_E=(2/pi)cosh(b_pv/2)dw|_E, which is finite by Step 1 and Fatou's lemma. Cnu_E-F_E is entire and vanishes at infinity, so Cnu_E=F_E.
*Step 3.* nu_E is not 0: otherwise sinh(b/2)=0 off the closure of E, b is constant there, b=b(infinity)=0, but b jumps by 2 pi i across E. nu_E has no atoms, and nu_E=g H^1|_{E'} with E'={cosh(b_pv/2) not 0} in E. F_E^2 has at H^1-almost every zeta(x) in E the same non-tangential limit -4cosh^2(b_pv/2) from both sides, in the regions {dist(z,Gamma)>eta|z-zeta(x)|} for every eta>0. Where Gamma has a tangent, the complement of this region has area at most C eta r^2 in B(zeta(x),r). So F_E^2 has an approximate limit at H^1-almost every point of E, and by Theorem 4 nu_E is a solution. QED

## 9.3. Theorem 5(iii)
If E is purely unrectifiable, a solution without atoms carried by E is 0 by Theorem 3(b). Let H^1(E∩Gamma)>0 for a rectifiable curve Gamma. H^1-almost all of Gamma is covered by countably many embedded C^1 curves ([F, 3.2.29]). So there are a C^1 arc, which after a rotation is a graph as in (ii), and a compact subset E' of E in this arc with H^1(E')>0. The measure nu_{E'} is a non-zero solution without atoms carried by E. QED

## 9.4. Corollary 6
Let mu be a positive measure with compact support and finite logarithmic energy, h in C_c^infinity(C), and mu^t the image of mu under z->z+t h(z). The derivative at t=0 of the energy iint log(1/|z-w|)dmu^tdmu^t is -Re iint (h(z)-h(w))/(z-w)dmu dmu. mu is *critical* with respect to a compact polar set A if this vanishes for all h that vanish on A ([MFR, Section 3]); we use this only for h that vanish near A.
(9.2)   iint (h(z)-h(w))/(z-w)dmu(z)dmu(w) = -(1/pi)int (Cmu)^2 dbar h dA.
Indeed dbar_zeta[1/((zeta-z)(zeta-w))]=pi(delta_z-delta_w)/(z-w), and Fubini's theorem applies since int_{B(0,R)}dA(zeta)/(|zeta-z||zeta-w|)<=C_R(1+log^+(1/|z-w|)). In particular (Cmu)^2 is locally integrable.
Let mu=nu_E with E as in the corollary. Its density is in L^p for p<2, so the energy is finite, and C(mu)=0 mu-almost everywhere by Theorem 5(i). Suppose that mu is critical with respect to the compact polar set A. Using h and ih in (9.2) we get dbar((Cmu)^2)=0 in C\A, so (Cmu)^2=F_E^2 agrees almost everywhere with a holomorphic function Q on C\A.
A∩R has length zero. Q is not identically 0. So there are x_0 in E\A with Q(x_0) not 0 and |E∩I|>0 for all intervals I around x_0, and a disc D around x_0 with D∩A empty and Q not 0 on D. Let q be holomorphic in D with q^2=Q. D\E is connected, because E∩D is a relatively closed subset of a diameter without interior. As F_E^2=q^2 on D\E, F_E=q on D\E or F_E=-q on D\E. So F_E(x+i0)=F_E(x-i0) for all x in E∩D. But the difference is -4i cosh(h/2), which is not 0 almost everywhere on E. This is a contradiction. QED
(If polar sets that are not closed were allowed, the notion would be empty: every mu would be critical with respect to a countable dense subset of its support.)

## 9.5. Two remarks [proved]
(a) *All solutions on the line.* Let E in R be a bounded Borel set of positive length and let nu=g dx be a real measure, g in L^1(E). Then C(nu)=0 almost everywhere on E if and only if Cnu=F_E G in C_+, where G is in the Smirnov class N^+(C_+) and has real boundary values almost everywhere. (Cnu is in N^+; F_E is outer, since Im F_E<0; on E both have imaginary boundary values if C(nu)=0 there, and off E both are real.) By a theorem of Helson these G are the functions i(I_1+I_2)/(I_1-I_2) with inner I_1,I_2 for which I_1-I_2 is outer. A complex measure on R without atoms is a solution if and only if it is absolutely continuous (Theorem 3(a)) and this holds for its real and imaginary parts, with E={dnu/dx not 0}. (If E is unbounded, use b(z)=int_E(1/(z-t)+t/(1+t^2))dt; the argument is the same.)
(b) *Positive solutions are rarer than complex ones.* A positive solution mu without atoms that is carried by the boundary Gamma of a convex set is carried by a line. Let x in Gamma with C(mu)(x)=0, and let n(x) be the outer normal of a supporting line at x. Then <x-y,n(x)>>=0 for all y in Gamma, so Re(n(x)C_r mu(x)) = int_{|x-y|>r}<x-y,n(x)>|x-y|^{-2}dmu(y) is >=0 and does not decrease as r->0. Its limit is 0. So it is 0 for all r, and mu is carried by the supporting line at x. For instance no arc of a circle carries a positive solution, while by (ii) every subset of positive length of a circle carries complex ones.

# 10. Bearing on the sheet; what stays open

*Settled.* The sheet of N054 asks, under "What remains", whether every complex solution without atoms is carried by countably many rectifiable curves. The answer is yes (Theorem 3(a)). Atoms can be allowed: they split off. The hypothesis on the upper density in item (2') can be removed.
The second item there asks for an intrinsic description of the rectifiable sets E and weights g. Two parts of it are answered. (1) *Which sets carry a complex solution without atoms?* Exactly those that are not purely unrectifiable (Theorem 5(iii)). So the purely unrectifiable sets are exactly the sets of uniqueness of the problem. This is a sharp answer to the question "under which conditions on nu does C(nu)=0 force nu=0", as far as conditions on the carrier are concerned.
(2) *Which weights?* nu=g H^1|_E is a solution if and only if (Cnu)^2 has approximate limits almost everywhere on E (Theorem 4). On the line all solutions are F_E G with real Smirnov functions G (Remark 9.5(a)).
*Still open.* A parametrization of all weights g for a general rectifiable set E; which rectifiable sets carry positive solutions (not circular arcs, by Remark 9.5(b)).

# 11. Literature and credit

*Searches* (22 December 2026, web and arXiv): the maximal Cauchy transform of complex or signed measures and rectifiability; the question of the sheet; reflectionless Herglotz functions; critical measures. Read: Tolsa's survey (ICM 2006, Section 3 and Section 5, Problem 4), where the structure theorem is stated for positive measures and the question for complex ones is left open; the statements and definitions in [NTV]; the abstract of [K]; parts of [MFR] and [PR].
*Verdict.* Theorems 1-4 for complex measures, and Theorem 5(ii), (iii): NEW AS FAR AS WE CAN TELL. For positive measures Theorems 1 and 2 are Tolsa's theorem [T, Theorem 1.1] (his version for C_eps mu=o(density) included); the proof given here is different.
*Credit.* T1 theorem: Nazarov, Treil, Volberg. Curvature: Melnikov, Verdera. Finite curvature implies rectifiability: David, Leger. Symmetric measures as limits, for principal values: Mattila. Truncations adapted to a Lipschitz function: the suppressed kernels of Nazarov, Treil and Volberg are of this kind.
Theorem 5(i) is elementary: functions exp((1/2)int_E dt/(t-z)) are the standard reflectionless functions of spectral theory (Krein function 1/2 on E, see [PR]). Melnikov, Poltoratski and Volberg [MPV, Theorem 5.4] had positive solutions on E in R when harmonic measure of the complement is absolutely continuous; (i) needs no condition. Corollary 6: the negative answer to [MFR, Conjecture 5.13] for compact polar sets was announced by Koide [K] (5 December 2026, unrefereed), with a measure whose support is an interval; the example here is independent and explicit.

*References.* [P] Curated by Paata Ivanisvili, the paper `paper/cauchy-pv-zero-density` of this project (final version). [T] X. Tolsa, Growth estimates for Cauchy integrals of measures and rectifiability, Geom. Funct. Anal. 17 (2007), 605-643. [NTV] F. Nazarov, S. Treil, A. Volberg, The Tb-theorem on non-homogeneous spaces, Acta Math. 190 (2003), 151-239.
[L] J.-C. Leger, Menger curvature and rectifiability, Ann. of Math. 149 (1999), 831-869. [M] P. Mattila, Geometry of Sets and Measures in Euclidean Spaces, Cambridge 1995. [M95] P. Mattila, Cauchy singular integrals and rectifiability of measures in the plane, Adv. Math. 115 (1995), 1-34. [F] H. Federer, Geometric Measure Theory, Springer 1969. [AFP] L. Ambrosio, N. Fusco, D. Pallara, Functions of Bounded Variation and Free Discontinuity Problems, Oxford 2000.
[CMM] R. Coifman, A. McIntosh, Y. Meyer, L'integrale de Cauchy definit un operateur borne sur L^2 pour les courbes lipschitziennes, Ann. of Math. 116 (1982), 361-387. [MPV] M. Melnikov, A. Poltoratski, A. Volberg, Uniqueness theorems for Cauchy integrals, Publ. Mat. 52 (2008), 289-314. [MFR] A. Martinez-Finkelshtein, E. A. Rakhmanov, Comm. Math. Phys. 302 (2011), 53-111. [PR] A. Poltoratski, C. Remling, Reflectionless Herglotz functions and generalized Lyapunov exponents, arXiv:0805.4439.
[K] A. Koide, Reflectionless measures and criticality with compact polar sets, preprint, 5 December 2026, doi 10.6084/m9.figshare.35233315. Helson's theorem: H. Helson, Large analytic functions II, in: Analysis and Partial Differential Equations, Lecture Notes Pure Appl. Math. 122 (1990), 217-220.

# 12. What an auditor should attack

1. Lemma 4.1: that N does not depend on inf Phi or on the number of scales; (4.4), Case 2, where (c) is used on the large disc B(y_z,4r/delta), and lambda depends on delta only.
2. Lemma 3.1(ii): the negative part comes only from triples of diameter comparable with Phi.
3. Lemma 5.2, Step 2: isolated clusters of mass are impossible because F_0 contains no atoms. This is where atoms of nu are excluded.
4. Lemma 6.1: c_5 does not depend on delta (dominant points; the covering loses only a constant because mu has density A along the whole segment of length l_i/delta).
5. The order of the constants in 6.5: delta, then A, then eps.
6. (6.4): the bound on F uses C_r nu at radii r>=l(x) only.
7. Theorem 5(ii), Step 1 (exponential integrability with exponent larger than 1/2) and the approximate limit in Step 3.

# 13. Proposed text for the sheet (LaTeX)

\begin{itemize}
\item[(6)] \emph{All complex solutions are rectifiable up to atoms} (second pass). Let $\nu$ be a finite complex measure. For $|\nu|$-almost every $z$ with $C_*\nu(z)<\infty$, either $\nu(\{z\})\ne0$ or $\limsup_{r\to0}|\nu|(B(z,r))/r<\infty$. Consequently the restriction of $|\nu|$ to $\{C_*\nu<\infty\}$ is a sum of point masses, of a measure $\sum_ig_i\,\mathcal H^1|_{\Gamma_i}$ on rectifiable curves, and of a measure at whose points $\nu$ has zero linear density; for positive measures this is Tolsa's theorem \cite{Tol07}. With (1): if $C(\nu)=0$ $|\nu|$-a.e., then $\nu=\sum_jm_j\delta_{z_j}+\sum_ig_i\,\mathcal H^1|_{\Gamma_i}$. The density hypothesis in (2$'$) is not needed.
\item[(7)] \emph{Criterion.} A complex measure $\nu$ without atoms is a solution if and only if $\nu=g\,\mathcal H^1|_E$ with a countably $1$-rectifiable set $E$ and $(\mathcal C\nu)^2$ has an approximate limit at $\mathcal H^1$-almost every point of $E$; the limit is $-\pi^2g^2\tau^{-2}$, $\tau$ the unit tangent.
\item[(8)] \emph{The sets that carry solutions.} A Borel set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. If $E$ is a bounded subset of positive length of a line or of a Lipschitz graph with small constant, then $2\sinh\bigl(\frac12\int_E\frac{dw}{z-w}\bigr)$ is the Cauchy transform of such a solution; for $E\subset\mathbb R$ it is the positive measure $\frac2\pi\cosh\bigl(\frac12\,\mathrm{p.v.}\!\int_E\frac{dt}{x-t}\bigr)\mathbf 1_E(x)\,dx$. If $E\subset\mathbb R$ is compact, of positive length and without interior, this measure is not critical with respect to any compact polar set (compare \cite{Ko26}).
\end{itemize}
\emph{Proof in brief of (6).} Blow up at a point of infinite density and normalize the density at the top scale to $1$. Then $\nu=f\mu$ with $f$ close to $1$, and all truncations $C_r\nu$ are small on a set $F$ of almost full measure. Stop at the largest radius at which the density is $A\gg1$, and truncate the Cauchy kernel at a slowly varying function $\Phi$ comparable with this radius. The truncated transform $T$ of $\nu$ is $O(1)$ on $F$. The $T1$ theorem of Nazarov, Treil and Volberg, applied with an absorption argument, bounds $T$ on $L^2(\mu)$ independently of the number of scales, so $T\mu$ is $O(1)$ in the mean square as well. But the symmetrization of the truncated kernel is non-negative up to small errors, and each stopped disc contributes $cA^2$ per unit mass, because $\mu$ is close to a line there. This is a contradiction.
\emph{Still open:} a parametrization of the weights $g$ for a given rectifiable set, and the sets that carry positive solutions.

---

# Errata after the audit (added by the recorder, 06:25 PT, 22 December 2026)

The text above is the audited version (md5 d82e5553463f90e923d39fe1827f0c04). Status now: all claims passed the hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`). No proof was changed.

- F1 (Section 11, credit). For complex measures on a line Theorem 1 was known: P. W. Jones, A. G. Poltoratski, *Asymptotic growth of Cauchy transforms*, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99–120, Theorem 1.1.
- F2 (Section 11, credit). The part of Theorem 2 on points of positive finite upper density (Proposition 7.1) is known in substance: F. Nazarov, S. Treil, A. Volberg, *The Tb-theorem on non-homogeneous spaces that proves a conjecture of Vitushkin*, arXiv:1401.2479 (written in 1999), Theorems 2 and 3, together with Léger's theorem.
- F3 (Sections 1 and 11). Tolsa's version with C_εμ = o(μ(B(x,ε))/ε) is Theorem 1.3 of [T], not a part of Theorem 1.1. His Theorem 1.1 also says that the part of zero density is a countable sum of measures of finite curvature; Theorem 2 above does not. (For complex measures this holds as well: supplement S1 of the audit; the proof of Lemma 6 in the blind reconstruction also gives it.)
- F4 (Section 10, wording). "Atoms can be allowed: they split off" refers to the structure theorem only. The atomic part and the rectifiable part of a solution need not be solutions separately (example in the audit). Theorem 4 is a criterion for measures without atoms.
- F5 (citations). In the final version of [P] the theorem quoted as Theorem 1.1 is Theorem 1, and the lemma quoted as Lemma 7.1 is Lemma 8.1.
- O1 (optional). In Lemma 3.1(ii) the kernel S is non-negative for all δ ≤ 1/100 (audit, Section 2); the error terms with S^− can be deleted.
