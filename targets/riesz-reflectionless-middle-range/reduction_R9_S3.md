Curated by Paata Ivanisvili

# (R9): a certificate with three points and an origin implies (NR). Reduction theorem with complete proof

Constructor S3, 30 December 2026. Status: complete proof of the implication; the certificate itself is NOT constructed here.
Version 2 (30 December, 11:09 PT): the border between the regions (I) and (IIa) is |x_1| = R/16 instead of R/8 (correction by R; with R/8 a small point could be close to the second one). Sections 1 to 5 were checked line by line by constructor R (log 11:02).
[CI] = paper/reflectionless-cubic-identity (main.tex). Numbers of [CI] are the labels in the source.

## 1. Setting

d >= 3, s in (1,d-1) not an integer, k = ceil(s), and (s <= 3 or s >= d-3 or d <= 11) (hypothesis (H) of [CI]; for k = 2 it is always satisfied).
K(v) = v|v|^{-s-1}, k_s(v) = |v|^{1-s}/(s-1), so K = -grad k_s. B(x,r) open balls. mu is a measure with mu(B(x,r)) <= r^s for all x, r, reflectionless for the s-Riesz transform.

Fix two numbers

(1.1)  s < sigma < k,   s < D < (k+2s)/3,   and put A = 3D, s' = 2 sigma-s, kappa = 2(sigma-s), b = 3D-2 sigma.

So 0 < kappa < 2(k-s), and s < 3D-2s < k. (Such D exist, because s < k.)

**The majorant.** Let x_1, x_2, x_3 be distinct points of R^d minus {0}, numbered so that |x_1| <= |x_2| <= |x_3| = R. Let r_1 <= r_2 <= r_3 be the distances between them. For eta > 0, s <= e_0 < sigma, theta > s, 0 <= tau < 3D-2s let MM = MM_{eta,e_0,theta,tau} be the symmetric function
- (I)   if |x_2| >= R/8 and |x_1| >= R/16:   MM = R^{-b}(r_1r_2)^{-sigma}(r_1/r_2)^eta;
- (IIa) if |x_2| >= R/8 and |x_1| < R/16:   MM = R^{-A}(R/|x_1|)^tau (R/|x_2-x_3|)^{e_0};
- (IIb) if |x_2| < R/8:   MM = R^{-theta}|x_2|^{theta-A} q, with q = (|x_2|/|x_1-x_2|)^{e_0} if |x_1| >= |x_2|/8, and q = (|x_2|/|x_1|)^tau if |x_1| < |x_2|/8.

**Definition.** Let kap(p,q) = K(p-q)+K(q). A *certificate* for (s,sigma,D) is a real Borel function b(x;y,z), symmetric in y, z, defined for distinct x, y, z in R^d minus {0}, continuous in (y,z), with b = Sym_{y,z}(G_1+...+G_5), where Sym_{y,z}G = (G(x;y,z)+G(x;z,y))/2,

- G_1 = X(y,x).[K(y-z)-K(x-z)],
- G_2 = Y(y,z).[K(y-x)-K(z-x)],
- G_3 = Z(x,z).kap(x,y),
- G_4 = H(x,y){k_s(y-z)-k_s(x-z)+(1/2)(y-x).[K(y-z)+K(x-z)]}, H(x,y) = H(y,x),
- G_5 = Phi(x,y;z), Phi(x,y;z) = -Phi(y,x;z),

(X, Y, Z vector-valued, all functions Borel) such that

- (M) |G_i| <= C MM_{eta,e_0,theta,tau} for i = 1,...,5 with some admissible C, eta, e_0, theta, tau (they may depend on i);
- (P) there is a continuous function h(x,y) > 0 on the set of pairs x != y, x, y != 0, with
  int int [b(x;y,z)-h(x,y)h(x,z)] rho(y)rho(z)dydz >= 0 for every x != 0 and every rho in C_c(R^d minus {0,x}).

Homogeneity and rotation invariance of b are not needed. (If b is homogeneous of degree -A about 0 and invariant under rotations, (P) has to be checked for x = e_1 only.)

> **Theorem R.** If there is a certificate for (s,sigma,D) with (1.1), then mu = 0.

So one certificate for one pair (sigma,D) proves (NR) for this s and d.

## 2. Which terms satisfy (M)

(2.1) *Let |X(y,x)| <= C|x-y|^{-s'}m^{-b}(m/m')^{tau}, m = max(|x|,|y|), m' = min(|x|,|y|), 0 <= tau < 3D-2s. Then G_1 satisfies (M).* The same holds for Y(y,z) and G_2, and for H and G_4 if |H(x,y)| <= C|x-y|^{-s'-1}m^{-b}(m/m')^tau.

(2.2) *Let |Z(x,z)| <= C|x-z|^{-e}m^{-(A-s-e)}(m/m')^tau with 0 <= e < sigma, 0 <= tau < 3D-2s, m, m' formed with x, z. Then G_3 satisfies (M).*

Proof. Write g = sigma-s in (0,1) (sigma < k < s+1); then s' = sigma+g and s = sigma-g. Take eta <= min(g,1-g,sigma-e).
*Region (I).* Then m, m' ~ R. Let r be the shortest distance; the two others are ~ r_2 >= r. For G_1: if r = |x-y|, the bracket is <= C r r_2^{-s-1}, so |G_1| <= C R^{-b}r^{1-s'}r_2^{-s-1} = C R^{-b}(r r_2)^{-sigma}(r/r_2)^{1-g}. If r = |y-z| or r = |x-z|, then |G_1| <= C R^{-b}r_2^{-s'}r^{-s} = C R^{-b}(r r_2)^{-sigma}(r/r_2)^g. For G_2 exchange the roles of x and z.
For G_4: let r = |x-y|. The function k_s(y-z)-k_s(x-z)+(1/2)(y-x).[K(y-z)+K(x-z)] is the error of the trapezoidal rule for k_s on the segment [x,y]; it is <= C r^2 r_2^{-s-1}, so |G_4| <= C R^{-b}r^{1-s'}r_2^{-s-1} as before. If r = |y-z| or |x-z|, the brace is <= C(r^{1-s}+r_2r^{-s}) <= C r_2r^{-s}, so |G_4| <= C R^{-b}r_2^{-s'}r^{-s}.
For G_3: |kap(x,y)| <= C|x-y|^{-s} (as |y| ~ R >= |x-y|/2). If r = |x-z|, then |G_3| <= C r^{-e}R^{-(A-s-e)}r_2^{-s} <= C R^{-b}(r r_2)^{-sigma}(r/r_2)^{sigma-e}, because A-s-e = b+(2 sigma-s-e), 2 sigma-s-e > 0 and r_2 <= 2R. If r = |x-y| the bound is C R^{-(A-s-e)}r_2^{-e}r^{-s} <= C R^{-b}r_2^{-(2 sigma-s)}r^{-s}, and if r = |y-z| both |x-y|, |x-z| ~ r_2 and |G_3| <= C R^{-b}r_2^{-2 sigma}.
*Region (IIa).* Two points have modulus in [R/8,R], one has modulus R_1 < R/16; so the small point has distance >= R/16 from the two others. Put e_0 = max(s,s'-1,e); this is < sigma, because s'-1 = sigma+g-1. We may enlarge tau, so let tau >= s (allowed, since s < 3D-2s). Recall s'+b+s = A.
G_1. If x or y is the small point, then |X| <= C R^{-s'-b}(R/R_1)^tau, and the bracket is <= C(|p-q|^{-s}+R^{-s}) with p, q the two large points; so |G_1| <= C MM. If z is small, then |X| <= C|x-y|^{-s'}R^{-b} and the bracket is <= C|x-y|R^{-s-1}; so |G_1| <= C R^{-A}(R/|x-y|)^{s'-1} <= C MM. G_2 is the same with x and z exchanged.
G_4. If x or y is small: |H| <= C R^{-s'-1-b}(R/R_1)^tau, brace <= C R|p-q|^{-s} (p, q the large points). If z is small: |H| <= C|x-y|^{-s'-1}R^{-b}, brace <= C|x-y|^2R^{-s-1}, and we have the same bound as for G_1.
G_3. If y is small: |kap(x,y)| <= C(R/R_1)^sR^{-s}, |Z| <= C|x-z|^{-e}R^{-(A-s-e)}. If x is small: |Z| <= C R^{-(A-s)}(R/R_1)^tau, |kap(x,y)| = |K(x-y)-K(-y)| <= C R^{-s}. If z is small: the same bound for Z, |kap(x,y)| <= C|x-y|^{-s}.
*Region (IIb).* The far point has modulus R, the largest near point has modulus R_2 < R/8, the other one R_1 <= R_2.
If the far point is the source, that is z in G_1 and G_4, x in G_2, y in G_3, then the bracket is <= C|x-y|R^{-s-1} (G_1), C|y-z|R^{-s-1} (G_2), C|x|R^{-s-1} (G_3), and the brace is <= C|x-y|^2R^{-s-1}. With the bounds for X, Y, Z, H at the scale R_2 we get |G_i| <= C R^{-(s+1)}R_2^{(s+1)-A}q, that is theta = s+1. (Use (R_2/|x-y|)^{s'-1} <= C q for G_1 if R_1 >= R_2/8, and |x-y| ~ R_2 otherwise.)
If the far point is an argument of X, Y, Z or H, then this function is <= C R^{-(3D-s-tau)}|p|^{-tau} for X, Y, Z (resp. with an additional factor R^{-1} for H), where p is its other argument, since s'+b = A-s = 3D-s. The bracket is <= C|p-p'|^{-s}, p' the third point; the brace is <= C R|p-p'|^{-s}; |kap(x,y)| <= C(|x-y|^{-s}+|y|^{-s}) if z is far, and <= C|y|^{-s} if x is far. In all cases |G_i| <= C R^{-theta}R_2^{theta-A}q with theta = 3D-s-tau, and theta > s because tau < 3D-2s. QED

(2.3) *Remarks.* (a) X(y,x).[K(y-z)+K(z)] with a singular X (|x-y|^{-s'}, s' > sigma) does NOT satisfy (M); the bracket must vanish at y = x, that is one has to use V(y)-V(x) and not V(y)-V(0). The difference is X(y,x).kap(x,z), a term of the form G_3 with an exponent e = s' > sigma.
(b) In the same way the potential term H(x,y)(k_s(y-z)-k_s(x-z)) alone does not satisfy (M); the correction (1/2)(y-x).[...] in G_4 is a sum of terms (1/2)H(x,y)(y-x).K(y-z) and (1/2)H(x,y)(y-x).K(x-z), which vanish after summation over z because V(y) = V(x) = 0. In the computation of symbols these corrections are the analytic continuation in the degree l = 1.

## 3. Integrability

**Lemma 3.1 ([CI]).** (a) mu(B(x,r)) = o(r^t) as r -> 0 for mu-almost every x and every t < k. (b) For every R > 0 and every p in R^d, with D_r(y) = r^{-sigma}mu(B(y,r)),

(3.1)  int_{B(p,R)} int_0^{8R} D_r(y)^2 dr/r dmu(y) <= C R^{-kappa} mu(B(p,18R)).

Proof. (a) is [CI, Theorem thm:small]. (b): apply [CI, Proposition prop:main] to the translate of mu by p with 9R in place of R, nu = chi_{9R}mu. For y in B(p,R) and r <= 8R one has B(y,r) in B(p,9R), where chi = 1; so D_r(y) is the same for nu and mu. The bound is C(9R)^{-kappa}nu(R^d) <= C R^{-kappa}mu(B(p,18R)). (There kappa in (0,2(k-s)) is fixed and C depends on it.) QED

If mu != 0, choose by (a) (and Lemma 4.1 below) a point of supp mu that is typical and move it to the origin. So we assume from now on:

(3.2)  for every t < k there is C_t with mu(B(0,r)) <= C_t r^t for r <= 1; of course mu(B(0,r)) <= r^s for all r.

**Lemma 3.2.** Under (3.2) int int int MM(x,y,z)dmu(x)dmu(y)dmu(z) < infinity.

Proof. By symmetry number the points as in the definition of MM; R runs over the dyadic numbers 2^j, j in Z, |x_3| in [R,2R). Let m(R) = mu(B(0,CR)) with a suitable absolute constant C. Fix t in (3D-2s,k), so close to k that also 3D < 2s+t and 3D < 2t+s; possible by (1.1). [3D < k+2s, and k+2s < 2k+s.]

*(I)* Let p be an end point of the shortest side. Then the two other points are in B(p,r_1) and in B(p,2r_2), up to factors, and all points lie in B(0,2R) minus B(0,R/16). With dyadic r_1 <= r_2 <= 4R the integral over (I) at the scale R is at most
C R^{-b} int_{B(0,2R)} sum_{r_1 <= r_2 <= 4R} (r_1/r_2)^eta r_1^{-sigma}mu(B(p,2r_1)) r_2^{-sigma}mu(B(p,4r_2)) dmu(p) <= C_eta R^{-b} int_{B(0,2R)} int_0^{16R}D_r^2 dr/r dmu <= C R^{-b-kappa}m(R),
by the Schur test for (r_1/r_2)^eta and by (3.1) (with 2R for R; enlarge constants). As b+kappa = 3D-2s, the sum over R is finite: for R <= 1, m(R) <= C R^t with t > 3D-2s; for R >= 1, m(R) <= C R^s with s < 3D-2s.

*(IIa)* For fixed x_2: int (R/|x_2-x_3|)^{e_0} dmu(x_3) <= C R^{e_0} sum_{r <= 4R}r^{-e_0}mu(B(x_2,2r)) = C R^{e_0} sum_r r^{sigma-e_0}r^{-sigma}mu(B(x_2,2r)). By the Cauchy-Schwarz inequality and (3.1)
(3.3)  R^{e_0} int_{B(0,2R)} sum_{r <= 4R}r^{sigma-e_0}D_{2r}(x_2)dmu(x_2) <= C R^{e_0}(R^{-kappa}m(R))^{1/2}(R^{2(sigma-e_0)}m(R))^{1/2} = C R^s m(R),
since e_0 < sigma and kappa/2 = sigma-s. So the integral at the scale R is <= C R^{-A+s}m(R) sum_{R_1 < R}(R/R_1)^tau mu(B(0,2R_1)). For R <= 1 the last sum is <= C R^t (tau < 3D-2s < t), and R^{-A+s+2t} is summable. For R >= 1 it is <= C(1+log R)R^{max(s,tau)}, and -A+2s+max(s,tau) < 0. So the sum over R converges.

*(IIb)* Let R_2 ~ |x_2|. If |x_1| >= |x_2|/8, then by (3.3) int int q <= C R_2^s m(R_2). If |x_1| < |x_2|/8, then int int q <= C m(R_2) sum_{R_1 <= R_2}(R_2/R_1)^tau mu(B(0,2R_1)), which is <= C R_2^{t}m(R_2) <= C R_2^s m(R_2) for R_2 <= 1 and <= C(1+log R_2)R_2^{max(s,tau)}m(R_2) for R_2 >= 1. Moreover S(R_2) = sum_{R >= R_2}R^{-theta}m(R) is <= C R_2^{s-theta} for R_2 >= 1 (theta > s), and <= C(1+R_2^{t-theta}) for R_2 <= 1 (choose t != theta).
For R_2 >= 1 the terms are <= C(1+log R_2)R_2^{theta-A+max(s,tau)+s+s-theta}, with the exponent 2s+max(s,tau)-A < 0. For R_2 <= 1 they are <= C R_2^{theta-A+s+t}(1+R_2^{t-theta}), with the exponents theta+s+t-A > 2s+t-3D > 0 and s+2t-3D > 0. So the sum converges. QED

## 4. The sum over the three points is zero

**Lemma 4.1.** For mu-almost every x: int_{|x-z|<1}|x-z|^{-s}dmu(z) < infinity. For mu x mu-almost all (x,x')

(4.1)  int [K(x-z)-K(x'-z)]dmu(z) = 0,

and the integral converges absolutely.

Proof. By (3.1), int_0^1 D_r(x)^2 dr/r < infinity for almost every x. So int_{|x-z|<1/2}|x-z|^{-s}dmu(z) <= C int_0^1 r^{-s}mu(B(x,r))dr/r = C int_0^1 r^{sigma-s}D_r(x)dr/r < infinity. For |z| >= 2(|x|+|x'|) the integrand in (4.1) is <= C|x-x'||z|^{-s-1}, which is integrable at infinity since mu(B(0,r)) <= r^s. Hence absolute convergence.
Let T_delta be the functions of [CI, Lemma lem:JN]: |T_delta| <= C, T_delta(x)-T_1(x) = int[K_delta(x-y)-K_1(x-y)]dmu(y), T_delta(x)-T_delta(x') = int[K_delta(x-y)-K_delta(x'-y)]dmu(y), and int T_delta f dmu -> 0 for all Lipschitz functions f with compact support; here K_delta(v) = v max(|v|,delta)^{-s-1}. At every x with int_{|x-z|<1}|x-z|^{-s}dmu < infinity, T_delta(x) converges as delta -> 0 to a number T(x) (dominated convergence). As |T_delta| <= C, int T f dmu = 0 for all f, so T = 0 almost everywhere. Letting delta -> 0 in the last difference formula we get int[K(x-y)-K(x'-y)]dmu(y) = T(x)-T(x') = 0. QED

We may choose the origin such that (3.2) holds, int_{|z|<1}|z|^{-s}dmu(z) < infinity and T(0) = 0. (Almost every point of supp mu has these properties.) Then also

(4.2)  int kap(x,z)dmu(z) = int [K(x-z)-K(-z)]dmu(z) = 0 for almost every x, absolutely convergent.

**Lemma 4.2.** int int int b(x;y,z)dmu(x)dmu(y)dmu(z) = 0, and the integral converges absolutely.

Proof. Absolute convergence of each G_i: (M) and Lemma 3.2 (mu has no atoms, so the points with coincidences form a null set). By Fubini's theorem we may integrate in any order. G_1: integrate first in z; int[K(y-z)-K(x-z)]dmu(z) = 0 for almost all (x,y) by (4.1). G_2: integrate first in x; int[K(y-x)-K(z-x)]dmu(x) = 0. G_3: integrate first in y; (4.2). G_4: the brace changes its sign if x and y are exchanged, and H is symmetric; so the integral over (x,y) is 0 for almost every z. G_5: the same. The operation Sym_{y,z} does not change the integral. QED

## 5. Positivity for mu

**Lemma 5.1.** For mu-almost every x:  b(x;mu,mu) := int int b(x;y,z)dmu(y)dmu(z) >= (int h(x,y)dmu(y))^2 in [0,infinity].

Proof. Let x be such that int int |b(x;y,z)|dmu(y)dmu(z) < infinity (almost every x, by (M) and Lemma 3.2). Let F be a compact subset of R^d minus {0,x}, mu_F = mu restricted to F. Let phi_eps be a mollifier (support in B(0,eps), phi_eps <= C eps^{-d}) and rho_eps = phi_eps*mu_F in C_c(R^d minus {0,x}) for small eps. By (P)
(5.1)  int int b(x;y,z)rho_eps(y)rho_eps(z)dydz >= (int h(x,y)rho_eps(y)dy)^2.
The right side tends to (int_F h(x,y)dmu(y))^2. The left side is int int b_eps(y',z')dmu_F(y')dmu_F(z') with b_eps(y',z') = int int b(x;y,z)phi_eps(y-y')phi_eps(z-z')dydz. For y, z in a neighbourhood of F with y != z one has |b(x;y,z)| <= C_F|y-z|^{-e_1} with e_1 = max(e_0,sigma-eta) < sigma, by (M) (x is fixed, y and z stay away from 0 and x). So b_eps -> b(x;.,.) for y' != z', |b_eps(y',z')| <= C_F|y'-z'|^{-e_1} for |y'-z'| >= 4 eps, and |b_eps(y',z')| <= C_F eps^{-e_1} for |y'-z'| < 4 eps, because e_1 < d.
The part |y'-z'| < 4 eps contributes at most C_F int_F eps^{-e_1}mu(B(y',4 eps))dmu(y') <= C_F eps^{sigma-e_1} int_F D_{4 eps}(y')dmu(y'), and this tends to 0: D_{4 eps} <= 2^sigma D_r for 4 eps <= r <= 8 eps, so int_F D_{4 eps}^2dmu <= C int_F int_{4 eps}^{8 eps}D_r^2 dr/r dmu -> 0 by (3.1). The part |y'-z'| >= 4 eps converges to int int_{F x F}b(x;y',z')dmu dmu by dominated convergence, since int_F int_F|y'-z'|^{-e_1}dmu dmu <= C int_F int_0^{2 diam F}r^{sigma-e_1}D_r(y')dr/r dmu(y') < infinity by (3.1) and the Cauchy-Schwarz inequality.
So int int_{F x F}b(x;y,z)dmu dmu >= (int_F h(x,y)dmu(y))^2. Let F increase to R^d minus {0,x}. By the choice of x the left side converges to b(x;mu,mu), and the right side by monotone convergence. QED

**Proof of Theorem R.** Let mu != 0. By Lemma 4.2 and Fubini's theorem int b(x;mu,mu)dmu(x) = 0. By Lemma 5.1 the integrand is >= (int h(x,y)dmu(y))^2 > 0 for almost every x, because h > 0 and mu(R^d minus {0,x}) > 0 (mu has no atoms). This is a contradiction. QED

## 6. Remarks for the construction of certificates

1. *Range.* (1.1) is needed as follows: sigma < k and t < k for the small scales; D > s for the far scales; D < (k+2s)/3 because (3.1) is linear in the mass. For k = 2, s = 3/2 this is D in (1.5, 1.666...).
2. *Openness.* If (P) holds with a margin, that is with b-h(x)h replaced by b-h(x)h-(eps times the main singular form), the same functions X, Y, Z, H, Phi with exponents depending continuously on s give a certificate for all s near the given one. Independently, the set of good s is open ([CI], last step of the proof of Theorem thm:zero).
3. *Necessary condition near x* (log, 07:13): the leading part of b(x;.,.) at y, z -> x is a translation invariant one-centre form, null on homogeneous charges of degree sigma and even order l; so the numerical test needs long logarithmic ranges near x.
4. G's terms of type C (08:32) are G_3 (with V(0) = 0 included); the terms K(y).Z(x,z) with V(0) = 0 alone are not needed separately: they are differences of terms G_3 and terms Z(x,z).K(x-y) with V(x) = 0, and each has to be summed absolutely, which G_3 does.

## 7. Application to R's form (R10): it is a certificate in the sense of Theorem R

Here d = 3, k = 2, s in (1,2). (The reduction below works for all d >= 3; the extension of (R11), (R12) needs d-1 < s' < d+1, and s' < 4-s then forces d = 3.) Notation of (R10), log 09:20:
x = e_1, s' and e are numbers, kappa_R = s'-s, n_0 = 1-kappa_R/2, phi(v) = |v|^{1-s'}/(s'-1), so -grad phi = K_{s'} with K_{s'}(v) = v|v|^{-s'-1}; dm = |y|^{-e}dmu, u = phi*m,

(7.1)  Q_x[m] = int {K(y-x).(-grad u)(y)+h_1(y)u(y)-h_0(y)u(x)}dm(y),  h_1(y) = n_0|y-x|^{-s-1}+H(y),  h_0(y) = |y|^{e-s-1}h_1(y/|y|^2).

**Assumptions.**
(7.2)  2 < s' < 4-s,  e > 0,  2s < s'+2e < 2+s.
(7.3)  H is a finite sum of functions |y-x|^{-l}w(|y|) with l < s+1 and w in C^1(0,infinity), and
  |H(y)| <= C|y|^{-j} for |y| <= 1/2 with some j < min(1, s'+e-s), |H(y)| <= C|y|^{-m_0} for |y| >= 2 with some m_0 > max(s+1-s'-e, 2s+1-s'-2e).
(7.4)  There are a constant omega_0 > 0 with Q_x[m] >= omega_0 u(x)^2 for all m = rho dy, rho in C_c(R^3 minus {0,x}) (real-valued).

> **Theorem R'.** Under (7.2)-(7.4) every nice reflectionless measure for this s (in R^3) is zero.

Proof. Put sigma = (s+s')/2 and D = (s+s'+2e)/3. Then s < sigma < 2 by (7.2) (s' > 2 > s and s' < 4-s), and s < D < (2+2s)/3 is the last condition in (7.2). So (1.1) holds, and b := 3D-2 sigma = 2e, 3D-2s = s'+2e-s.
Extend Q_x to all x != 0 by rotation and homogeneity: for R_x a rotation with R_x x = |x|e_1 and h_i(x;y) = |x|^{-s-1}h_i(R_xy/|x|) (this does not depend on the choice of R_x, because h_i depends only on |y| and |y-x|). As a form in mu,

(7.5)  b(x;y,z) = Sym_{y,z}{ Y(y,z).K(y-x)+|y|^{-e}|z|^{-e}[h_1(x;y)phi(y-z)-h_0(x;y)phi(x-z)] },  Y(y,z) = |y|^{-e}|z|^{-e}K_{s'}(y-z).

*First term.* Y(z,y) = -Y(y,z), so Sym_{y,z}{Y(y,z).K(y-x)} = (1/2)Y(y,z).[K(y-x)-K(z-x)]. This is a term G_2 with |Y(y,z)| <= |y-z|^{-s'}m^{-2e}(m/m')^e, m = max(|y|,|z|), m' = min(|y|,|z|). By (2.1) it satisfies (M), since 2e = b and e < 3D-2s = s'+2e-s. (So only V(y)-V(z) = 0 is used, and no normalization of V at a point.)

*Second term.* From h_0(y) = |y|^{e-s-1}h_1(y/|y|^2) one gets h_0(x;y)|y|^{-e} = h_1(y;x)|x|^{-e} for all x, y (for |x| = 1: h_1(y;x) = |y|^{-s-1}h_1(point of modulus 1/|y| and angle(x,y)) = |y|^{-s-1}h_1(y/|y|^2); the general case by homogeneity). So the second term is
Phi(x,y;z) = |z|^{-e}{h_1(x;y)|y|^{-e}phi(y-z)-h_1(y;x)|x|^{-e}phi(x-z)}, which is antisymmetric in (x,y): a term G_5. We check (M).
- *Region (I)*: all points at distances ~ R from 0; r = the shortest side, the two other sides ~ r_2 <= C R. A summand |y-x|^{-l}w(|y|) of h_1 gives h_1(x;y) = |x|^{l-s-1}|x-y|^{-l}w(|y|/|x|). As l <= s+1 (l = s+1 and w = n_0 for the main term), |h_1(x;y)| <= C|x-y|^{-s-1} in this region. Moreover, for |x-y| <= R/16,
  g(x,y) := h_1(x;y)|y|^{-e}-h_1(y;x)|x|^{-e} is a sum of terms |x-y|^{-l}[G(|x|,|y|)-G(|y|,|x|)] with G(a,b) = a^{l-s-1}b^{-e}w(b/a) in C^1, so |g(x,y)| <= C R^{l-s-2-e}|x-y|^{1-l} <= C R^{-e-1}|x-y|^{-s}.
  If r = |x-y|: Phi = |z|^{-e}{g(x,y)phi(y-z)+h_1(y;x)|x|^{-e}(phi(y-z)-phi(x-z))}, hence |Phi| <= C R^{-2e}(R^{-1}r^{-s}r_2^{1-s'}+r^{-s-1}r r_2^{-s'}) <= C R^{-2e}r^{-s}r_2^{-s'} = C R^{-b}(r r_2)^{-sigma}(r/r_2)^{sigma-s}.
  If r = |y-z| or r = |x-z|: |Phi| <= C R^{-2e}r_2^{-s-1}r^{1-s'} = C R^{-b}(r r_2)^{-sigma}(r/r_2)^{n_0}, because sigma-s'+1 = 1-(s'-s)/2 = n_0; and n_0 > 0, since s'-s < 4-2s < 2.
- *One point tends to infinity*, its modulus is R, the others are fixed. z: |Phi| <= C R^{-e+1-s'}; e+s'-1 > s, because e > (2s-s')/2 gives e+s'-1 > s-1+s'/2 > s. y: h_1(x;y) = O(R^{-min(m_0,s+1)}), so the first part is O(R^{-min(m_0,s+1)-e+1-s'}), with exponent > s by (7.3); and h_1(y;x) = O(R^{-s-1+max(j,0)}) with s+1-max(j,0) > s. x: by antisymmetry.
- *One point tends to 0*, its modulus is R_1. z: |Phi| <= C R_1^{-e}. y: first part O(R_1^{-e-max(j,0)}), second part h_1(y;x) = R_1^{-s-1}O((1/R_1)^{-min(m_0,s+1)}) = O(R_1^{-(s+1-min(m_0,s+1))}). All exponents are < 3D-2s = s'+2e-s by (7.3). x: by antisymmetry.
- The dependence on the two remaining points in the regions (IIa), (IIb) is that of MM with e_0 = max(s,s'-1) < sigma: the singularities at coincident points are |x-y|^{-s} (by the estimate of g and of phi(y-z)-phi(x-z), as above, with the modulus of x, y in place of R) and |y-z|^{1-s'}, |x-z|^{1-s'}.
So (M) holds for G_5.

*Positivity.* By (7.4), homogeneity and rotation invariance, int int b(x;y,z)rho(y)rho(z)dydz >= omega_0|x|^{-A+...}(int phi(x-z)|z|^{-e}rho(z)dz)^2 with the power of |x| that makes both sides homogeneous of the same degree. So (P) holds with h(x,y) = sqrt(omega_0)|x|^{-(A-2(s'-1)-2e)/2}phi(x-y)|y|^{-e} > 0. Theorem R applies. QED

*When does (7.4) hold?* In (R12), I Q_x[m] = int int t^{s'-3}{v^T M v+H|D_ang W|^2}dy dt, v = (d_1W, d_perp W, W, c), c = u(x). If M(p) >= 0 and H >= 0 everywhere and v^T M(p) v >= omega(p)c^2 with a continuous omega >= 0 that is not identically 0 (for example M(p) positive definite for all p in some open set), then (7.4) holds with omega_0 = I^{-1} int int t^{s'-3}omega.
*The two examples of R:* s = 1.35, s' = 2.62, e = 0.05: s'+2e = 2.72 in (2.70,3.35). s = 1.40, s' = 2.57, e = 0.125: s'+2e = 2.82 in (2.80,3.40). Both satisfy (7.2). R's condition s+1-e-(s'-1)/2 < m < s'-1 for the decay of H implies the one for m_0 in (7.3): (s+1-e-(s'-1)/2)-(2s+1-s'-2e) = e+(s'+1)/2-s > 0 and (s+1-e-(s'-1)/2)-(s+1-s'-e) = (s'+1)/2 > 0.
*Range of s for one weighted potential:* (7.2) can be satisfied for every s in (1,2).
