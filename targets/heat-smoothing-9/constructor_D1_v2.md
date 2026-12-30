Curated by Paata Ivanisvili

# (STAR) for d = 1: the exact inequality for mean zero functions, all n, all p >= 2 (12:23 PT, 30 December 2026)

**Version 2, 30 December 2026 (integrator).** Base: the audited text `constructor_D1.md`, md5 e9ad511940adb171c12569ae18d4e840. The fixes F1 to F4 of the hostile audit are carried out at the places marked [F1] to [F4]; the proofs of Lemmas 1, 2 and Theorem 1 were not changed.

Status: complete proof; hostile audit VALID WITH FIXES, blind reconstruction PROVED at level 1 (`AUDIT.md`). Both elementary steps were also checked numerically (code_D1/chkD1.py). This is a statement on functions with mean zero (d = 1). The conjecture of the sheet N213 for p > 2 and large d is NOT proved.
[F4] Source of the scheme: S. Heilman, E. Mossel, K. Oleszkiewicz (Trans. Amer. Math. Soc. 369 (2017), Lemmas 2.3, 2.4, Theorems 1.17, 1.18) apply the Poincare inequality to |f|^{p/2-1}f and control the mean of this function by E f = 0. An inequality as in Theorem 1 with a smaller constant follows from their results in a few lines. New here is the exact constant 1.

## 0. Setting
H is a real Hilbert space (H = R or C is allowed), p >= 2, q = p/2 >= 1, kappa = 1-1/q = 1-2/p in [0,1).
For a, b in H:   G_p(a,b) = (1/2)|a|^p+(1/2)|b|^p-|(a+b)/2|^p  (>= 0).
(Omega, pi) is a finite probability space, E = expectation, K(x,y) = K(y,x) >= 0 are weights such that
  (P)   sum_{x,y} K(x,y)(1/4)|h(x)-h(y)|^2 >= Var h = E|h|^2-|E h|^2      for all real h on Omega
(then also for all h with values in a Hilbert space: sum over the coordinates).

**Theorem 1.** If f: Omega -> H satisfies E f = 0, then for every p >= 2
   E|f|^p <= sum_{x,y} K(x,y) G_p(f(x),f(y)).

**Corollary (Task D1).** For f: {-1,1}^n -> H with E f = 0 and p >= 2:
   sum_j ||E_jf||_p^p <= (n-1)||f||_p^p,       E|f(eps x)|^p <= rho E|f(x)|^p,
E_j = average over x_j, eps_j independent, P(eps_j = 1) = rho = 1-P(eps_j = 0), f(eps x) = multilinear extension.
Proof. K(x,x^j) = 2^{-n} for every x and j (x^j = x with the j-th sign changed), 0 otherwise.  The left side of (P) is
2^{-n} sum_x sum_j (h(x)-h(x^j))^2/4 = sum_S |S| h^(S)^2 >= sum_{S nonempty} h^(S)^2 = Var h, so (P) holds, and
sum K G_p(f,f) = sum_j E[(1/2)|f(x)|^p+(1/2)|f(x^j)|^p-|E_jf(x)|^p] = sum_j (||f||_p^p-||E_jf||_p^p).  This is the first claim.
Second claim: A(rho) = E|f(eps x)|^p.  Given which eps_i are 1 (set B) f(eps x) = E[f|x_B] =: f_B is a mean zero function of |B| signs.
rho A'(rho) = E_B sum_{j in B}(||f_B||_p^p-||E_jf_B||_p^p) (derivative of a function of independent Bernoulli variables) >= E_B ||f_B||_p^p = A(rho);
for B = empty both sides are 0.  So A(rho)/rho is increasing, A(rho) <= rho A(1).  QED
Sharp: f = x_1.
[F1] Other spaces.  Let (Omega,pi) be a probability space and K a symmetric sigma-finite measure on Omega x Omega whose marginals are absolutely continuous with respect to pi, such that (P) holds
for all bounded real h (the left side may be infinite).  Then Theorem 1 holds for all f in L^p(pi;H) with E f = 0.  (Proof: (P) extends to h in L^2(pi) by truncation and to vector valued h by summation over an
orthonormal basis; h_0(f) and |f|^q are in L^2, and all means in the proof of Lemma 2 are finite.)  In particular, for a reversible Markov chain X_0, X_1, ... in discrete time with spectral gap g,
that is <Ph,h> <= (1-g)||h||^2 for E h = 0:    E|(f(X_0)+f(X_1))/2|^p <= (1-g/2) E|f|^p   for p >= 2, E f = 0   (take K = (2/g) pi(dx)P(x,dy)).
For infinite chains it is not enough to have (P) only for h in the domain of the Dirichlet form; the hostile audit (F1) has a counterexample.
For biased bits the statement on the E_j is false (hostile audit, D4): there (f(x)+f(x^j))/2 is not the conditional mean.

## 1. Two elementary inequalities
Put h_0(a) = |a|^{q-1}a in H (h_0(0) = 0), h_1(a) = kappa|a|^q in R.

**Lemma 1.** For all a, b in H:   |h_0(a)-h_0(b)|^2+(h_1(a)-h_1(b))^2 <= 4G_p(a,b).
Proof. Write A = |a|, B = |b|, <a,b> = AB c with c in [-1,1].  Subtracting, the claim is
   (1)   A^{2q}+B^{2q}+2A^qB^q c-kappa^2(A^q-B^q)^2 >= 4^{1-q}(A^2+B^2+2ABc)^q.
The left side is affine in c, the right side is convex in c (q >= 1).  So c = 1 and c = -1 are enough.
*c = 1.* By continuity A, B > 0; by homogeneity A = e^w, B = e^{-w}, w >= 0.  (1) divided by 4 reads
   (2)   cosh^2(qw)-kappa^2 sinh^2(qw) >= cosh^{2q}(w).
Put v = qw, theta = 1/q in (0,1], kappa = 1-theta, C = 1-kappa^2 = theta(2-theta).  (2) is R(v) >= L(v),
R = log(1+C sinh^2 v), L = (2/theta) log cosh(theta v); R(0) = L(0) = 0.  R' = C sinh 2v/(1+C sinh^2 v), L' = 2 tanh(theta v), and
1+C sinh^2 v = (1-C/2)+(C/2)cosh 2v.  So R' >= L' means C[sinh 2v cosh(theta v)-cosh 2v sinh(theta v)] >= (2-C)sinh(theta v), i.e.
   C sinh((2-theta)v) >= (2-C) sinh(theta v).
Since 2-theta >= theta, sinh((2-theta)v) >= ((2-theta)/theta) sinh(theta v) (sinh is convex on [0,oo) and vanishes at 0; use sinh(lambda z) <= lambda sinh z, lambda in [0,1]).
So it is enough that C(2-theta)/theta = (2-theta)^2 >= 2-C = 2-2theta+theta^2, i.e. 2 >= 2theta.  True.
*c = -1.* (1) reads (1-kappa^2)(A^q-B^q)^2 >= 4^{1-q}|A-B|^{2q}.  |A-B|^q <= |A^q-B^q| (q >= 1), and 1-kappa^2 = (2q-1)/q^2 >= 4^{1-q}:
at q = 1 equality; the logarithmic derivative of (2q-1)4^{q-1}/q^2 is 2/(2q-1)+log 4-2/q = log 4-2(q-1)/(q(2q-1)) >= log 4-2/3 > 0
because 3(q-1) <= q(2q-1), i.e. 2q^2-4q+3 >= 0, which is always true.  QED

[F2] **Lemma 1' (optimal constant).** *|h_0(a)-h_0(b)|^2+kappa(|a|^q-|b|^q)^2 <= 4G_p(a,b), and kappa cannot be replaced by a larger number.*
Proof (hostile audit, D1; the blind reader proved the same inequality in another way).  As above only c = 1 and c = -1 are needed.  *c = -1:* the claim is (1/q)(A^q-B^q)^2 >= 4^{1-q}|A-B|^{2q}; |A-B|^q <= |A^q-B^q|, and
4^{q-1} >= 1+(q-1)log 4 >= q.  *c = 1:* with A = e^w, B = e^{-w}, v = qw, theta = 1/q the claim is 1+theta sinh^2 v >= cosh(theta v)^{2/theta}.  Both sides are 1 at v = 0, and the comparison of the logarithmic
derivatives is theta sinh((2-theta)v) >= (2-theta)sinh(theta v); this is true because sinh(z)/z increases and 2-theta >= theta.  *Optimality:* c = 1, w -> 0 gives (1-kappa')q^2w^2 >= qw^2+O(w^4), so kappa' <= 1-1/q.  QED

**Lemma 2.** If X is a random variable in H with E X = 0 (finitely many values), then   |E h_0(X)|^2 <= kappa^2 Var(|X|^q).
Proof. Let X' be an independent copy, a = |X|, b = |X'|, X = a u, X' = b u' with unit vectors u, u' (a fixed unit vector where X = 0 or X' = 0) [F3].  Since E X = 0,
   E|X| E h_0(X) = E[b a^{q-1}X-b^q X] = E[ab(a^{q-1}-b^{q-1})u] = (1/2)E[ab(a^{q-1}-b^{q-1})(u-u')]   (exchange X and X').
Pointwise ab|a^{q-1}-b^{q-1}| <= kappa (ab)^{1/2}|a^q-b^q|: with a = r e^w, b = r e^{-w}, w >= 0, this is sinh((q-1)w) <= kappa sinh(qw), true since (q-1)w = kappa qw.
By Cauchy-Schwarz
   E|X| |E h_0(X)| <= (kappa/2)(E ab|u-u'|^2)^{1/2}(E(a^q-b^q)^2)^{1/2}.
Here E ab|u-u'|^2 = E[2ab-2<X,X'>] = 2(E|X|)^2-2|E X|^2 = 2(E|X|)^2 and E(a^q-b^q)^2 = 2Var(|X|^q).  Divide by E|X| (if X = 0 a.s. nothing is to be proved).  QED

## 2. Proof of Theorem 1
Apply (P) to h = (h_0(f),h_1(f)) with values in H+R and use Lemma 1, then Lemma 2 for X = f:
   sum K G_p(f(x),f(y)) >= sum K (1/4)|h(x)-h(y)|^2 >= Var h_0(f)+Var h_1(f) = E|f|^p-|E h_0(f)|^2+kappa^2 Var(|f|^q) >= E|f|^p.   QED

## 3. What the proof says about general d   [F2, F3: this section is new; the old one had kappa^2 in place of kappa, and its condition (KEY_d) with the exact d is false for d = 3]
Notation on the cube: N = sum_j (1-E_j) (number operator), T_d = functions without Fourier coefficients of level < d, R = |f|^{q-1}f, and (STAR): sum_j(||f||_p^p-||E_jf||_p^p) >= d||f||_p^p.
Summation of Lemma 1' over the edges gives for every f (no condition)
   (3)   sum_j(||f||_p^p-||E_jf||_p^p) >= <N R,R>+kappa<N|R|,|R|>.
Hence (STAR) for f in T_d follows from
   (SC)   <N R,R>+kappa<N|R|,|R|> >= d||R||^2     for f in T_d,
and with c d in place of d from the same inequality with c d.  This is inequality (SC) in item (xiii) of the sheet N213 (there alpha = kappa).
**For d = 1 inequality (SC) is true:** <N R,R> >= ||R||^2-|E R|^2, <N|R|,|R|> >= Var|R| and |E R|^2 <= kappa^2 Var|R| (Lemma 2), so the left side is at least ||R||^2+(kappa-kappa^2)Var|R|.
For d >= 2 it is open.  It is an equality for f = x_1...x_d.
*What is false (hostile audit, F2):* the stronger condition <(d-N)_+R,R> <= kappa^2<min(N,d)|R|,|R|> of version 1.  For d = 3, n = 5, f = sum of all products of three variables, p = 2.5 the quotient of the two sides is 1.0445.
*(STAR) with a constant is an equivalent form of the conjecture* (hostile audit, Section 5; derived again by the integrator).  If sum_j(||f||^p-||E_jf||^p) >= c d||f||^p for all n, d and f in T_d, then E|f(eps x)|^p <= rho^{cd}E|f|^p
as in the Corollary, and Jensen's inequality gives ||rho^N f||_p <= rho^{cd/p}||f||_p.  Conversely let E|f|^{p-2}f N f >= c_0 d E|f|^p on T_d.  By Lemma 1 and 2|h_0(a)-h_0(b)|^2 >= <|a|^{p-2}a-|b|^{p-2}b,a-b>
(both sides are affine in the cosine c of the angle; for c = 1 use A^{p-1}B+AB^{p-1} >= 2(AB)^{p/2}, for c = -1 use A^{p-1}B+AB^{p-1} <= A^p+B^p) we have G_p(a,b) >= (1/8)<|a|^{p-2}a-|b|^{p-2}b,a-b>, and the sum over the edges is sum_j(||f||^p-||E_jf||^p) >= (1/2)E|f|^{p-2}f N f >= (c_0/2)d E|f|^p.
