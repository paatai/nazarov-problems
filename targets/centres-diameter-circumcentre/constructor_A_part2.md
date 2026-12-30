Curated by Paata Ivanisvili

# N121: centroid, circumcentre and diameter in dimension d >= 4. Part 2: two-sided bounds for Delta_d in every dimension

Problem N121, entry "c(K), o, diam K" of the table (open for d >= 4). Target `centres-diameter-circumcentre`. Text begun Wednesday 30 December 2026, 07:44 PT. Part 1 is `constructor_A.md` (Theorems 1, 2: the numbers h*_d, Delta_d >= h*_d).

**Status: complete, with ledger (Section 8). The exact value of Delta_d is NOT claimed for any d >= 4.**

## 1. Claims

Notation as in Part 1: K convex body in R^d, g centroid, B(o,R) smallest ball that contains K, Delta_d = sup |g-o|/diam K. h*_d = max_{1<=m<=d-1} h_{m,d},

  h_{m,d} = (d-m)/(d-m+1) sup_T int T^{d-m+1}/int T^{d-m},  T >= 0 concave on the simplex {w in R^{m+1}: w_j >= 0, sum w_j = 1}, T^2 <= q_m(w) = sum_{i<j} w_iw_j.

> **Theorem 6.** For every d >= 4:  h*_d <= Delta_d <= 1.05 h*_d.

The proof is by hand for d >= 50. For 4 <= d <= 49 the upper bound rests on finitely many explicit polynomial identities (certificates), which were found numerically and verified in exact rational arithmetic and ball arithmetic. More precisely Delta_d <= 1.05 L_d with the closed lower bounds L_d <= h*_d of Lemma 9 (L_4 = 0.34482 < c_4/2).

> **Theorem 7 (principle).** Let d >= 2, 1/d <= delta <= 1 and M > 0. If there is a certificate (Definition in Section 3) for (d,delta,M), then |g-o| <= M R for every convex body K in R^d with (diam K)^2 <= 2(1+delta)R^2.

> **Theorem 12.** If K is a convex body in R^4 with (diam K)^2 <= 2.8 R^2, then |g-o| < (c_4/2) diam K. (Section 6.)

No information about the contact points is used in Theorem 7 except the two consequences of the diameter in Lemma 8; all contact sets and all positions of g relative to them are treated at the same time.

## 2. Two lemmas

Let o = 0, R = 1, (diam K)^2 = 2(1+delta'). Let p_1,...,p_k be contact points and lambda_j > 0 with sum lambda_j = 1, sum lambda_j p_j = 0, and N = sum lambda_j p_j x p_j (so <Nx,y> = sum lambda_j <x,p_j><y,p_j>).

**Lemma 8.** (a) <x,p_j> >= -delta'-(1-|x|^2)/2 for x in K. (b) N <= delta' I. In particular 1/d <= delta' <= 1.
*Proof.* (a) |x-p_j|^2 = |x|^2+1-2<x,p_j> <= 2(1+delta'). (b) Let e be a unit eigenvector for the largest eigenvalue d1 of N, a_j = <p_j,e>, and let i be an index with a_i = max a_j. As sum lambda_j a_j = 0 and sum lambda_j a_j^2 = d1 > 0, a_i > 0. We have sum_j lambda_j <p_i,p_j> = 0 and sum_j lambda_j a_j <p_i,p_j> = <p_i,Ne> = d1 a_i. Hence sum_j lambda_j (<p_i,p_j>+delta')(a_i-a_j) = delta' a_i-d1 a_i. All terms on the left are nonnegative: for j different from i with p_j different from p_i use (a) with x = p_i, |x| = 1. So d1 <= delta'. The trace of N is 1, so d1 >= 1/d. []
(That N <= delta' I is on the sheet already; the short proof is repeated for completeness.)

**Lemma 9 (closed lower bounds).** Let w be uniformly distributed on the simplex Delta^m, X = q_m(w), N = d-m, k = floor((N+1)/2). Then h_{m,d} > N/(N+1) (IE X^k/IE X^{k-1})^{1/2}. The numbers IE X^k are rational: IE X^k = 2^{-k} sum_i (-1)^i binom(k,i) IE(sum_j w_j^2)^i, and IE (sum_j w_j^2)^i = i! m!/(m+2i)! times the coefficient of x^i in (sum_a (2a)! x^a/a!)^{m+1}.
*Proof.* T = X^{1/2} is admissible in the definition of h_{m,d} (Part 1, Corollary 3), so h_{m,d} >= N/(N+1) IE X^{(N+1)/2}/IE X^{N/2}. By Hoelder's inequality phi(a) = log IE X^a is convex, strictly, because X is not constant. If N is even, k = N/2 and phi(k+1/2)-phi(k) > (phi(k)-phi(k-1))/2. If N is odd, k = (N+1)/2 and phi(k)-phi(k-1/2) > (phi(k)-phi(k-1))/2. The formula for the moments follows from IE prod w_j^{2a_j} = m! prod (2a_j)!/(m+2 sum a_j)! and the multinomial theorem. []
Let L_d be the maximum of these lower bounds over 1 <= m <= min(d-1, d/2+2) for d >= 5 (rounded down), and L_4 = 0.34482 < c_4/2 = h_{1,4}.

## 3. Certificates, and the proof of Theorem 7

**Notation.** v is a unit vector of R^d. For x in the unit ball and a unit vector p let

  u = 1-|x|^2, h = <x,v>, t = <x,p>, s = <p,v>,  x' = x-hv, p' = p-sv;  so |x'|^2 = 1-u-h^2, <x',p'> = t-hs, |p'|^2 = 1-s^2.

All polynomials below are polynomials in the four variables u, h, t, s with real coefficients. They are functions of (x,p) by this substitution. Put

  Y = 1-u-h^2, C = t-hs, Z = 1-s^2, W = YZ-C^2 = |x'|^2|p'|^2-<x',p'>^2.

**The cone A.** Let m_1,m_2,... be monomials in u,h,t,s. A is the set of all sums of expressions of the three forms

  (A0) sum_{ij} Q_ij m_i m_j;  (A1) sum_{ij} Q_ij <w_i,w_j>, where each w_i is m_i x' or m_i p';  (A2) sum_{ij} Q_ij m_i m_j W,

with symmetric positive semidefinite matrices Q (the inner products in (A1) are written with Y, C, Z). Elements of A are >= 0 for all x with |x| <= 1 and all unit vectors p.

**The operator G.** For a polynomial Psi let

  G(Psi) = d Psi - 2(1-u-t) dPsi/du + (h-s) dPsi/dh + (t-1) dPsi/dt.

If p is fixed, then G(Psi) is the divergence with respect to x of the vector field Psi(x,p)(x-p): the gradients of u, h, t with respect to x are -2x, v, p, and <-2x,x-p> = -2(1-u-t), <v,x-p> = h-s, <p,x-p> = t-1.

**The cone B_delta.** This is the set of all sums of the following expressions; m_i are now monomials in u, h only, and the matrices are symmetric and positive semidefinite:

  (B0) sum_{ij} Q_ij (delta <y_i,y_j> - <y_i,p><y_j,p>), where each y_i is m_i v or m_i x' (so <v,p> = s, <x',p> = C, <v,x'> = 0);
  (B1) sum_{ij} Q_ij m_i m_j ((d-2) delta Y - W);  (B2) sum_{ij} Q_ij m_i m_j ((d-1) delta - Z).

**Definition.** A *certificate* for (d,delta,M) consists of polynomials S_1,S_2,S_3,P_1,P_2,P_3 in A, L in B_delta, polynomials a(u,h), b(u,h) and real numbers k_1,k_2,k_3 such that, with

  S = S_1+uS_2+(t+delta+u/2)S_3,  Psi = P_1+uP_2+(t+delta+u/2)P_3,  F = a t+b s+(k_1 s+k_2 s^2+k_3 s^3)(t-sh),

the identity  **(3.1)  M-h = S+G(Psi)+L-F**  holds in the polynomial ring R[u,h,t,s].

*Proof of Theorem 7.* Let o = 0, R = 1; if g = 0 there is nothing to prove; let v = g/|g|. (diam K)^2 = 2(1+delta') with 1/d <= delta' <= delta. Let p_j, lambda_j be as in Section 2. We integrate (3.1) over x in K with p = p_j and take the sum over j with the weights lambda_j.

1. For x in K and p = p_j: u >= 0, and t+delta+u/2 >= 0 by Lemma 8 (a). So S >= 0 and Psi >= 0.
2. int_K G(Psi)dx >= 0 for each p_j: K has a Lipschitz boundary with outer normal nu almost everywhere, <x-p_j,nu> >= 0 because p_j in K, and Psi >= 0 on the boundary; use the divergence theorem.
3. sum_j lambda_j L(x,p_j) >= 0 for every x: for (B0) it is sum Q_ij <y_i,(delta I-N)y_j> >= 0, by Lemma 8 (b) and because the matrix with the entries <y_i,(delta I-N)y_j> is positive semidefinite. For (B1): W = |x'|^2 |p''|^2, where p'' is the component of p orthogonal to v and x' (if x' is not 0), so sum lambda_j W(x,p_j) = |x'|^2 tr(N restricted to {v,x'}^perp) <= (d-2) delta |x'|^2. For (B2): sum lambda_j|p_j'|^2 = tr(N restricted to v^perp) <= (d-1)delta.
4. sum_j lambda_j F integrates to 0: sum lambda_j <x,p_j> = 0 and sum lambda_j <p_j,v> = 0 for every x; and int_K (t-sh)dx = |K| (<g,p_j>-<p_j,v><g,v>) = 0, because g = |g|v.

Hence int_K (M-<x,v>)dx >= 0, that is, |g| = <g,v> <= M. []

**Remark 10 (numerical certificates).** Suppose that (3.1) holds only up to a polynomial r: M-h = S+G(Psi)+L-F+r. On the set where the certificate is used, 0 <= u <= 1 and |h|,|t|,|s| <= 1. So |r| <= rho, rho = the sum of the absolute values of the coefficients of r, and the proof gives |g| <= M+rho.

**Remark 11 (use).** If delta_0 < delta_1 and (diam K)^2/(2R^2)-1 lies in [delta_0,delta_1], then a certificate for (d,delta_1,M) gives |g-o|/diam K <= M/(2(1+delta_0))^{1/2}.

## 4. Proof of Theorem 6 for d >= 50

The lower bound is Theorem 2 of Part 1. *Upper bound.* Let o = 0, R = 1 and Psi = u/2 = (1-|x|^2)/2. The field Psi(x)(x-p_j) has the divergence d u/2-|x|^2+<x,p_j>. As in Section 3 (steps 2 and 4), int_K (d(1-|x|^2)/2-|x|^2)dx >= 0. So the mean of |x|^2 over K is at most d/(d+2), and

(4.1)  |g|^2 <= d/(d+2).

By Lemma 8 (diam K)^2 >= 2(1+1/d) (this is Jung's theorem). Hence Delta_d <= d (2(d+1)(d+2))^{-1/2}. Corollary 3 (b) of Part 1 gives h*_d >= (N/(N+1)) (m/(2(m+2)))^{1/2} for m = d-N.
*d even, m = N = d/2:* the square of the quotient of the upper and the lower bound is (d+2)(d+4)/(d(d+1)) = 1+(5d+8)/(d^2+d), which decreases in d and is 1+258/2550 < 1.1012 < 1.05^2 for d = 50.
*d odd, m = (d-1)/2, N = (d+1)/2:* it is F(d) = d^2(d+3)^3/((d+1)^3(d+2)(d-1)). F'/F = (d-4)/(d(d+2)(d-1))-6/((d+1)(d+3)) < 0 for d >= 4, because (d+1)(d+3) < 6(d+2)(d-1); and F(51) = 409563864/372611200 < 1.0992 < 1.05^2. []

## 5. Proof of Theorem 6 for 4 <= d <= 49

Let L_d be the lower bound of Lemma 9, rounded down to six decimals, L_4 = 0.34482. (d = 4: c_4/2 = h_{1,4} >= (3/4) int_0^1 T^4/int_0^1 T^3 for T(w) = min(aw,(w(1-w))^{1/2},a(1-w)), a = ((1-w_0)/w_0)^{1/2}, w_0 = 37/150; this is 0.3448208..., evaluated in ball arithmetic.)

*d = 49:* d/(d+2) <= 2(1+1/d)(1.05 L_d)^2, so (4.1) and Jung's theorem are enough.

*4 <= d <= 48:* The file `certificates/cert_105.jsonl.xz` contains 186 certificates (3.1) with small remainder. For each d they belong to numbers 1/d = b_0 < b_1 < ... < b_n = e_d: the i-th certificate is one for (d,b_i,M_i), with the remainder bound rho_i of Remark 10. Let U_i = M_i+rho_i. The program checks in exact arithmetic

(5.1)  U_i^2 < 2(1+b_{i-1})(1.05 L_d)^2 for i = 1,...,n;  and e_d = 1, or d/(d+2) <= 2(1+e_d)(1.05 L_d)^2.

Let K be a convex body in R^d, R = 1, (diam K)^2 = 2(1+delta'). By Lemma 8, 1/d <= delta' <= 1. If b_{i-1} <= delta' <= b_i, then |g-o| <= U_i < 1.05 L_d diam K by Remarks 10 and 11. If delta' >= e_d, then |g-o|^2 <= d/(d+2) <= (1.05 L_d)^2 (diam K)^2 by (4.1). []

**What is verified, and how.** `code/verify0.py` reads the matrices Q and the coefficients of a, b, k_1, k_2, k_3, M as binary floating point numbers, that is, as exact rational numbers. It
(i) proves that every matrix Q is positive definite, by a Cholesky decomposition in ball arithmetic (160 bits); for 119 of the 190 certificates a multiple tau I with tau < 1e-12 is added to some of the matrices first, and then Q+tau I is used in everything that follows;
(ii) computes the remainder r = M-h-S-G(Psi)-L+F exactly in Q[u,h,t,s] and rho = the sum of the absolute values of its coefficients.
`code/verify_all.py` does this for the whole file and checks (5.1) and the numbers L_d in exact arithmetic. It needs half a minute. Its output is `certificates/verify_105.txt`: all d = 4,...,48 (and d = 49,...,79 without certificates) VERIFIED, largest remainder bound 1.2e-7 (for d <= 16 at most 1.1e-8). The smallest reserve 1.05 L_d-max_i U_i/(2(1+b_{i-1}))^{1/2} is 4e-5.
An independent plausibility test (`code/soundness0.py`, not part of the proof): random vectors v, p, x in R^d, the divergence by finite differences, all signs in the proof of Theorem 7 and the averages over contact sets with N <= delta I; seven certificates, error of the identity below 5e-10.

**How the certificates were found (not part of the proof).** For fixed (d,delta) the smallest M is a semidefinite program: degrees of the monomials as in `code/make0.py`, about 30 seconds on one core with SDPA. `code/adapt0.py` chooses the grid; `certificates/run_105.txt` is its protocol.

| d | L_d | certificates | bound for Delta_d | bound/L_d | | d | L_d | certificates | bound for Delta_d | bound/L_d |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 0.344820 | 31 | 0.36195 | 1.0497 | | 16 | 0.566076 | 4 | 0.59399 | 1.0494 |
| 5 | 0.387297 | 16 | 0.40638 | 1.0493 | | 17 | 0.572877 | 3 | 0.60143 | 1.0499 |
| 6 | 0.417260 | 18 | 0.43809 | 1.0500 | | 18 | 0.578664 | 3 | 0.60729 | 1.0495 |
| 7 | 0.445077 | 12 | 0.46700 | 1.0493 | | 20 | 0.589787 | 3 | 0.61673 | 1.0457 |
| 8 | 0.468625 | 8 | 0.49162 | 1.0491 | | 22 | 0.598636 | 3 | 0.62452 | 1.0433 |
| 9 | 0.488661 | 7 | 0.51255 | 1.0489 | | 24 | 0.606626 | 2 | 0.63643 | 1.0492 |
| 10 | 0.503000 | 7 | 0.52776 | 1.0493 | | 28 | 0.619215 | 2 | 0.64193 | 1.0367 |
| 11 | 0.517372 | 6 | 0.54279 | 1.0492 | | 32 | 0.628989 | 2 | 0.64976 | 1.0331 |
| 12 | 0.530111 | 5 | 0.55590 | 1.0487 | | 36 | 0.636798 | 2 | 0.65687 | 1.0316 |
| 13 | 0.540912 | 5 | 0.56734 | 1.0489 | | 40 | 0.643184 | 1 | 0.67168 | 1.0444 |
| 14 | 0.549498 | 4 | 0.57653 | 1.0492 | | 44 | 0.648502 | 1 | 0.67394 | 1.0393 |
| 15 | 0.558104 | 4 | 0.58560 | 1.0493 | | 48 | 0.653002 | 1 | 0.67581 | 1.0350 |

## 6. Dimension 4: exact inequality for bodies of small diameter

> **Theorem 12.** Let K be a convex body in R^4 with (diam K)^2 <= 2.8 R^2. Then |g-o| < (c_4/2) diam K. More precisely |g-o| < 0.34482 diam K.

*Proof.* As in Section 5, with four certificates for the intervals 1/4 < 23/80 < 729/2000 < 193/500 < 813/2000 of delta and 0.34482 in place of 1.05 L_d (`certificates/cert_d4_small_diameter.jsonl.xz`, verified by `code/verify_all.py`, output `verify_d4_small_diameter.txt`; bounds .29658, .34377, .34248, .34293). (diam K)^2 <= 2.8 means delta' <= 0.4 < 813/2000. []

By Jung's theorem (diam K)^2 >= 2.5 R^2 in R^4. So a body in R^4 with |g-o| >= (c_4/2) diam K, if there is one, satisfies 2.8 R^2 < (diam K)^2 < 4R^2 (the last inequality is |g-o| < c_4R, Theorem (a) of the sheet).

## 7. What is missing for the exact value [numerical statements, no proofs]

The conjecture of Part 1 is Delta_d = h*_d. For d = 4 it says Delta_4 = c_4/2. By Theorem 12 only delta > 0.4 is open there. If one also uses the largest eigenvalue d1 of N and its eigenvector, certificates of the same kind give numerically a bound below (c_4/2) diam K for all values (delta,d1) except in two regions:

* (W) 0.455 <= d1 <= delta <= 0.54, near D^2 = 3R^2. The critical contact set is the regular triangle; the true value for v orthogonal to it is .34327, the needed one .34482, so the reserve is 0.45 per cent. For exact regular triangles three-point certificates of degree 8 in three variables give .34350. For all contact sets in the window the certificates that we could compute are not sharp enough (best ratio about 1.007 with degree 6).
* (A) d1 > 1-10^{-4}: almost antipodal contact points, near the extremal bodies (D = 2R). There no certificate with a fixed reserve can exist, because equality is approached. The method for d = 3 (targets/centroid-circumcentre-diameter) uses a decomposition in half-planes and should be adapted.

For d >= 5 the largest value h*_d is attained inside the range of delta (m >= 2), so the region near the extremal bodies must be treated by a local argument at contact sets that are regular m-simplices.

## 8. Ledger

* Proved by hand: Theorem 7, Lemmas 8 and 9, Theorem 6 for d >= 50 (and d = 49, one numerical inequality); the lower bound in Theorem 6 is Theorem 2 of Part 1.
* Proved with a rigorous computation (exact rational arithmetic and ball arithmetic; the certificates are in a file): Theorem 6 for 4 <= d <= 48; Theorem 12.
* Numerical only: Section 7; the statement that certificates of slightly higher degree give Delta_d <= 1.02 h*_d for 5 <= d <= 12.
* Open: the exact value of Delta_d for every d >= 4.

## 9. Literature and credit

The question is from Nazarov, Ryabogin and Yaskin, arXiv:2305.15646 (distances between centres; "other size functionals and other pairs of centres"). Known before (problem sheet N121 and its targets): the sharp constant relative to R in all dimensions, Delta_2 (Eggleston), Delta_3 = c_3/2, Delta_d > c_d/2 for d >= 5 and the asymptotics of Delta_d. Theorem 6 contains the asymptotics Delta_d -> 1/sqrt 2 only up to the factor 1.05, so it does not replace that theorem; for d >= 50 our simple bound Delta_d <= d(2(d+1)(d+2))^{-1/2} = (1/sqrt 2)(1-3/(2d)+O(d^{-2})) is weaker than the asymptotic theorem. Jung's theorem is classical. Sums of squares together with the divergence theorem are a standard way to prove integral inequalities by semidefinite programming; we do not claim novelty for the method. We did not find two-sided bounds of this kind for Delta_d in the literature known to the project; a separate search was not made for this text.

## 10. Points for the auditor

1. Section 3, step 3: signs in the cone B_delta, in particular (B1) if x' = 0 and the factor d-2.
2. Section 3, step 4: g = |g|v is used for the term (k_1s+k_2s^2+k_3s^3)(t-sh).
3. Remark 11: the certificate is taken at the right end, the diameter at the left end of each interval.
4. An independent check of the certificates: read `cert_105.jsonl.xz` with own code (format: one JSON object per line; numbers are hexadecimal floats; "role" S, P, L, Li, Lt = cone A for S, cone A for Psi, (B0), (B1), (B2); "loc" 1, u, LT = factor 1, u, t+delta+u/2; an item [type,[e1,e2,e3,e4]] is u^e1 h^e2 t^e3 s^e4 times: 1 (type "1"), x' ("Y"), p' ("Q") in cone A, a function with the factor W (type "A"); v ("d") and x' ("Y") in (B0); the lower triangle of Q is stored).
5. Lemma 9, the direction of the two convexity inequalities.

## 11. Proposed text for the sheet

"For every d >= 4 we have h*_d <= Delta_d <= 1.05 h*_d, where h*_d is the explicit number of Theorem ... (the supremum for contact points orthogonal to g-o). The proof of the upper bound is by hand for d >= 49; for 4 <= d <= 48 it uses explicit polynomial identities that were found by semidefinite programming and verified in exact arithmetic. For d = 4 moreover |g-o| < (c_4/2) diam K whenever (diam K)^2 <= 2.8 R^2. The exact value of Delta_d is open for every d >= 4; we conjecture Delta_d = h*_d."
