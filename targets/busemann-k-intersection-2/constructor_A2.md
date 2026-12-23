Curated by Paata Ivanisvili

# N118, part 2: the conjecture near ellipsoids in the volume metric, for all n and all 0 < k < n/2

Second part of the constructor report on `busemann-k-intersection-2`. `constructor_A.md` (Theorems A, B) is frozen and in audit; nothing here changes it, and the
results below do not use it. Notation of `constructor_A.md`: S = S^{n-1}, sigma normalized measure on S, f_[k](x) = |x|^{-n+k} f(x/|x|), T_kf = restriction to S of the Fourier transform of
f_[k], lambda = T_k1 > 0, Lambda = T_k/lambda, so that Lambda 1 = 1 and Lambda acts on the harmonics H_{2j} by m_j, m_0 = 1, m_j = (-1)^j prod_{i<j} (2i+k)/(2i+n-k).
For a star body K: f_K = rho_K^{n-k}, V_k(K) = |{ |(||x||_K^{-n+k})^| > 1 }| (= (k/(n-k))^{-n/k} |I_kK| if I_kK exists), B_K = centred ball with |B_K| = |K|.

## 0. Claims

* **Theorem C (local theorem in the volume metric).** Let n >= 2 and 0 < k < n/2 (k real). There are delta, c > 0, depending only on n and k, such that for every origin-symmetric star body
  K in R^n with d(K) := inf_E |K triangle E|/|K| <= delta (E over all centred ellipsoids),
  V_k(K)/V_k(B_K) <= exp(-c d(K)^2),   with V_k(K) = V_k(B_K) if and only if K is a centred ellipsoid.
  In particular |I_kK| <= |I_kB_K| for these K, if I_kK exists; for (n,k) = (5,2) this is the conjecture in a neighbourhood of the ellipsoids in the metric |K triangle E|.
* **Theorem C' (functions).** Put p = n/(n-k), q = n/k, R(f) = ||Lambda f||_{L^q(sigma)}/||f||_{L^p(sigma)} for even real f in L^p(S), f not 0. There are delta, c > 0 such that, if
  dist(f) := inf_{E,a} ||f - a f_E||_p/||f||_p <= delta (E centred ellipsoids, a real), then R(f) <= exp(-c dist(f)^2), and R(f) = 1 only if f = a f_E.
* **Corollary D (bodies with isotropic constant close to that of the ball).** For n >= 2 and 0 < k < n/2 there is eta > 0 such that every origin-symmetric star body K in R^n with
  L_K <= (1+eta) L_B satisfies V_k(K) <= V_k(B_K), with equality only for centred ellipsoids. (Hence the conjecture holds for all such K for which I_kK exists.)

Comparison: Yaskin's local theorem (arXiv:2208.03882, Theorem 5) is about bodies close to the ball in the Banach-Mazur distance, that is, with rho_K close to rho_E uniformly.
Theorem C needs only that K and E differ on a set of small volume; for example, K may have arbitrarily long thin spikes. The quadratic rate in d(K) is optimal (perturbations in H_4).
The scheme (expansion near the maximizers in the critical space, orthogonality from the symmetry group, spectral gap) is the usual one for stability of sharp inequalities
(Bianchi-Egnell; for the Hausdorff-Young inequality Christ; the elementary inequality below is of the type used by Figalli and Zhang). The application to T_k seems to be new.

## 1. Preliminaries

p = n/(n-k) in (1,2), q = n/k > 2, 1/p + 1/q = 1, sigma_0 := n/2 - k > 0, theta_0 := (m_2/m_1)^2 = ((2+k)/(2+n-k))^2 < 1. |m_j| decreases strictly in j >= 0; |m_1| = k/(n-k), and
(1)  (q-1) m_1^2 = ((n-k)/k)(k/(n-k))^2 = k/(n-k) = p - 1.
Constants C, c > 0 depend only on n and k and may change; they do not depend on f.

**Lemma 1.** For even f in L^p(S), f_[k] belongs to L^{p,infty}(R^n), and T_kf (defined by its Fourier transform, a homogeneous function of degree -k) belongs to L^q(S), with
||T_kf||_{L^q(S)} <= C ||f||_{L^p(S)}, and ||T_kf||_{L^2(S)} <= C ||f||_{L^p(S)}.
*Proof.* |{ |f_[k]| > t }| = n^{-1} t^{-p} int_S |f|^p. By real interpolation between L^1 -> L^infty and L^2 -> L^2 the Fourier transform maps L^{p,infty}(R^n) into L^{q,infty}(R^n) (1 < p < 2).
The transform of f_[k] is homogeneous of degree -k = -n/q, so its L^{q,infty} quasi-norm is n^{-1/q} ||T_kf||_{L^q(S)}. This gives the first bound (and the definition agrees with that for smooth f).
For the second, |lambda m_j| <= C (1+j)^{-sigma_0}, so T_k maps H^{-sigma_0}(S) into L^2(S), and L^p(S) is contained in H^{-sigma_0}(S), because H^{sigma_0}(S) embeds into L^q(S): Sobolev's
condition 1/2 - sigma_0/(n-1) <= k/n is equivalent to n - 2k >= 0 (if 2 sigma_0 >= n-1, then H^{sigma_0} embeds into every L^r, r < infty). []

**Lemma 2.** (a) For every kappa in (0,1) there are tau in (0,1) and c_0 > 0 such that for all real t:
|1+t|^p >= 1 + pt + (1-kappa) (p(p-1)/2) t^2 if |t| <= tau,   |1+t|^p >= 1 + pt + c_0 |t|^p if |t| > tau.
(b) For every kappa in (0,1) there is C_kappa with |1+t|^q <= 1 + qt + (1+kappa)(q(q-1)/2) t^2 + C_kappa |t|^q for all real t.
*Proof.* (a) The first part is Taylor's formula. phi(t) = |1+t|^p - 1 - pt is strictly convex, nonnegative, and phi(t)/|t|^p -> 1 as |t| -> infty; so it has a positive minimum on |t| >= tau.
(b) Taylor's formula for small |t|; for |t| >= t_0(kappa) every term on the right except the last can be absorbed into C_kappa |t|^q, since q > 2. []

**Lemma 3 (normal form).** There are delta_1, C > 0 such that every real even f in L^p(S) with ||f - 1||_p <= delta_1 can be written f = a pi_A(1+h) with |a - 1| + |A - I| <= C ||f-1||_p,
||h||_p <= C ||f-1||_p, and int_S h Y dsigma = 0 for all Y in H_0 + H_2. Here pi_A f (theta) = |A^{-1}theta|^{-(n-k)} f(A^{-1}theta/|A^{-1}theta|), i.e. pi_A corresponds to f_[k] -> f_[k] o A^{-1}.
*Proof.* For A in GL(n) put (pi_Af)_[k] = f_[k] o A^{-1}. Then ||pi_Af||_p^p = |det A| ||f||_p^p, R(pi_Af) = R(f), and pi_A1 = f_{AB}. For smooth Y let Y^~(x) = |x|^{-k} Y(x/|x|).
Since (f_[k] o A^{-1}) Y^~ is homogeneous of degree -n,
int_S (pi_Af) Y dsigma = |det A| int_S f(phi) |A phi|^{-k} Y(A phi/|A phi|) dsigma(phi).
So for c > 0 and A = e^S, S symmetric and traceless, the map Phi(c,S;f) = ( c int (pi_{e^S} f) Y_i dsigma - delta_{i0} )_i, where Y_0 = 1 and (Y_i)_{i>=1} is an orthonormal basis of H_2, is linear in f and smooth in (c,S)
near (1,0), with derivatives bounded by C ||f||_1. Phi(1,0;1) = 0. At (1,0) and f = 1 the derivative in c is (int Y_i)_i = (delta_{i0})_i, and the derivative in the direction S is
(n-k) (int (theta.S theta) Y_i dsigma)_i, because |e^{-S}theta|^{-(n-k)} = 1 + (n-k) theta.S theta + O(|S|^2). S -> theta.S theta is an isomorphism from traceless symmetric matrices onto H_2. So the derivative is
invertible, and by the implicit function theorem Phi(c,S;f) = 0 has a solution with |c-1| + |S| <= C ||f-1||_1 if ||f-1||_1 is small. Put g = c pi_{e^S} f = 1 + h; then int hY = 0 for Y in H_0 + H_2,
and ||h||_p <= c ||pi_{e^S}(f-1)||_p + ||c pi_{e^S}1 - 1||_p <= C ||f-1||_p. Finally f = c^{-1} pi_{e^{-S}}(1+h). []

## 2. The expansion near f = 1

*Invariance.* (pi_Af)^_[k] = |det A| (f_[k])^ o A^T. For a function g on S and B in GL(n) let g_B be the function whose extension of degree -k is composed with B^{-1}; then ||g_B||_q^q = |det B| ||g||_q^q.
So ||T_k pi_Af||_q = |det A|^{1-1/q} ||T_kf||_q, while ||pi_Af||_p = |det A|^{1/p} ||f||_p, and R(pi_Af) = R(f), because 1 - 1/q = 1/p. Also dist(pi_Af) = dist(f) and dist(af) = dist(f).

**Proposition 4.** There are tau in (0,1), delta_2 > 0 and c_1 > 0 (depending on n, k) such that for every real even h in L^p(S) with ||h||_p <= delta_2 and int hY dsigma = 0 for Y in H_0 + H_2,
log R(1+h) <= -c_1 D,   D := int_{|h|<=tau} h^2 dsigma + int_{|h|>tau} |h|^p dsigma,   and D >= ||h||_p^2/4.
*Proof.* Choose kappa in (0,1) with (1-kappa)^2 - (1+kappa)^2 theta_0 >= (1-theta_0)/2, and let tau, c_0, C_kappa be as in Lemma 2. Put h_1 = h 1_{|h|<=tau}, h_2 = h - h_1, so
D = int h_1^2 + int |h_2|^p. Since int h_1^2 <= tau^{2-p} int |h_1|^p, D <= 2 ||h||_p^p; so D is as small as we like if delta_2 is small. For D <= 1,
(2)  ||h||_p^p <= (int h_1^2)^{p/2} + int |h_2|^p <= 2 D^{p/2},   hence ||h||_p^2 <= 4D.
(a) *The denominator.* By Lemma 2(a) and int h = 0, ||1+h||_p^p >= 1 + X, X = (1-kappa)(p(p-1)/2) int h_1^2 + c_0 int |h_2|^p <= CD. For small D, log(1+X) >= (1-kappa)X, so
log ||1+h||_p >= (1-kappa)^2 ((p-1)/2) int h_1^2 + (1-kappa)(c_0/p) int |h_2|^p.
(b) *The numerator.* Lambda 1 = 1 and int Lambda h = int h = 0. By Lemma 2(b), ||1+Lambda h||_q^q <= 1 + Y, Y = (1+kappa)(q(q-1)/2) ||Lambda h||_2^2 + C ||Lambda h||_q^q, and
log ||1+Lambda h||_q <= Y/q. By Lemma 1 and (2), ||Lambda h||_q^q <= C ||h||_p^q <= C D^{q/2}. Next, ||Lambda h||_2^2 <= (1+kappa) ||Lambda h_1||_2^2 + (1+1/kappa) ||Lambda h_2||_2^2, and by Lemma 1
||Lambda h_2||_2^2 <= C ||h_2||_p^2 <= C D^{2/p}. For h_1 let P_i be the orthogonal projections onto H_0 and H_2 (i = 0, 1). P_ih = 0, so ||P_ih_1||_2 = ||P_ih_2||_2 <= C ||h_2||_1 <= C tau^{1-p} int |h_2|^p <= CD.
Since |m_j| <= |m_2| for j >= 2 and |m_0|, |m_1| <= 1, ||Lambda h_1||_2^2 <= m_2^2 int h_1^2 + C D^2. By (1), (q-1) m_2^2 = theta_0 (p-1). Altogether
log ||1+Lambda h||_q <= (1+kappa)^2 theta_0 ((p-1)/2) int h_1^2 + C (D^{2/p} + D^2 + D^{q/2}).
(c) *Conclusion.* The exponents 2/p, 2, q/2 are larger than 1. Subtracting (a) from (b),
log R(1+h) <= -((p-1)/4)(1-theta_0) int h_1^2 - (1-kappa)(c_0/p) int |h_2|^p + o(D) <= -c_1 D   if delta_2 is small. []

*Exact second variation.* For smooth h in the sum of the H_{2j}, j >= 2, with components h_j, (1) and Taylor's formula give
R(1+eps h) = 1 - (eps^2/2)(p-1) sum_{j>=2} (1 - (m_j/m_1)^2) ||h_j||_2^2 + O(eps^3), and for h in H_2 the second-order term is 0 (linear images of the ball). So the quadratic rate in Theorem C is optimal.

## 3. Proof of Theorems C' and C

*C'.* Let dist(f) <= delta, delta < 1/4. There are a in R and E = A_0B with ||f - a f_E||_p <= 2 delta ||f||_p. Then a is not 0, and f' = a^{-1} pi_{A_0^{-1}} f satisfies
||f' - 1||_p = ||f - a f_E||_p/||a f_E||_p <= 2 delta/(1-2 delta), because ||pi_{A_0^{-1}} g||_p = |det A_0|^{-1/p} ||g||_p and f_E = pi_{A_0} 1. If delta is small, Lemma 3 gives f' = b pi_A(1+h) with ||h||_p <= delta_2,
and by Proposition 4 log R(f) = log R(f') = log R(1+h) <= -c_1 D. Moreover dist(f) = dist(1+h) <= ||h||_p/||1+h||_p <= 2 ||h||_p <= 4 D^{1/2}. So R(f) <= exp(-c dist(f)^2). If R(f) = 1, then D = 0, h = 0, and f is a
multiple of pi_{A_0} pi_A 1 = f_{E'}; conversely R(a f_E) = 1. []

*C.* Let f = f_K. Since V_k(K) = (|S|/n) lambda^q int |Lambda f_K|^q dsigma and ||f_K||_p^p = int rho_K^n dsigma = n|K|/|S|, V_k(K)/V_k(B_K) = R(f_K)^q. For a, b >= 0 we have |a^{1/p} - b^{1/p}|^p <= |a - b|; with a = rho_K^n
and b = rho_E^n this gives ||f_K - f_E||_p^p <= int |rho_K^n - rho_E^n| dsigma = n|K triangle E|/|S|. So dist(f_K)^p <= d(K), and Theorem C' applies if d(K) is small. Conversely, let ||f_K - a f_E||_p <= 2 dist(f_K) ||f_K||_p with
dist(f_K) small; then a > 0 and a f_E = f_{E'} with E' = a^{1/(n-k)}E. From |x^p - y^p| <= p|x-y|(x^{p-1}+y^{p-1}) for x, y >= 0 and Hoelder's inequality,
|K triangle E'| <= C ||f_K - f_{E'}||_p (||f_K||_p^{p-1} + ||f_{E'}||_p^{p-1}) <= C dist(f_K) |K|. So d(K) <= C dist(f_K), and V_k(K)/V_k(B_K) = R(f_K)^q <= exp(-c d(K)^2). The equality case follows from
C'. []

## 4. Proof of Corollary D

For star bodies K, L_K^2 = (det S_K)^{1/n} |K|^{-1-2/n} with S_K = int_K x x^T dx, and L_K >= L_B with equality only for ellipsoids (see below). L_K and V_k(K)/V_k(B_K) do not change under GL(n). Suppose the claim fails. Then
there are star bodies K_i with |K_i| = |B|, L_{K_i} -> L_B, and either V_k(K_i) > V_k(B) or V_k(K_i) = V_k(B) and K_i is not an ellipsoid. After volume-preserving linear maps S_{K_i} = L_{K_i}^2 |B|^{1+2/n} I. Then
int_{K_i} |x|^2 dx is bounded, so sup_i |K_i \ RB| -> 0 as R -> infty. A subsequence of 1_{K_i} converges weakly in L^2 to g, 0 <= g <= 1, and by tightness int g = |B|. For every y, int g(x)(x.y)^2 dx <= liminf int_{K_i} (x.y)^2 dx
= L_B^2 |B|^{1+2/n} |y|^2 = int_B (x.y)^2 dx (first with the weight (x.y)^2 1_{RB}, then R -> infty). Adding over an orthonormal basis, int g|x|^2 <= int_B |x|^2. By the bathtub principle, among all g with 0 <= g <= 1 and
int g = |B|, int g|x|^2 is minimal only for g = 1_B. So g = 1_B, int_{K_i} 1_B -> |B|, and |K_i triangle B| = 2|B| - 2|K_i cap B| -> 0. For large i this contradicts Theorem C. (The same argument with one body K and a fixed
position shows L_K >= L_B with equality only for ellipsoids.) []

*Relation to `constructor_A.md`.* For n even and k = n/2 - 1, Corollary A2 there gives |I_kK|/|I_kB_K| <= (L_K/L_B)^{n/k} for all K; Corollary D says that the conjecture itself holds when L_K/L_B is close to 1.

## 5. Numerical check (evidence only)

`code_A2/check_spikes.py`: zonal f = 1 + M 1_{cap} and f = 1 + M 1_{band}, M up to 300, (n,k) = (5,2), (7,3), (8,3), 500 even harmonics. For small ||h||_p (tall thin spikes, not close to 1 uniformly) R(f) < 1 in every case, and
(1 - R(f))/D lies between 0.31 and 0.60 when D is small (here D is computed for f/||f||_p - 1 with tau = 1/2, without the normal form of Lemma 3).

## Errata after the audit (22 December 2026, 05:55 PT)

The text above is unchanged (md5 without this section: 10cbe15ab5498b9b090df5bc4bcdce1c). Corrections required by `audit_hostile_A2.md`.
1. Section 3, proof of C: "||f_K - a f_E||_p <= 2 dist(f_K) ||f_K||_p" is not possible in general if dist(f_K) = 0. Take (dist(f_K) + e) ||f_K||_p with e > 0 and let e -> 0.
2. Lemma 2(a), proof: the function with a positive infimum on |t| >= tau is phi(t)/|t|^p.
3. Credits: Christ, arXiv:1406.1210, Theorem 1.1 (the same form of the remainder for the Hausdorff-Young inequality); Figalli and Zhang, Duke Math. J. 171 (2022), arXiv:2003.04037 (elementary inequalities for p < 2).
4. Addition: Corollary D has a direct proof with an explicit rate, d(K)^2 <= C_n ((L_K/L_B)^2 - 1) (Section 4.1 of the audit; Section 7 of the blind reconstruction). Among the bodies for which I_kK exists there are bodies
   with arbitrarily long thin spikes and d(K) arbitrarily small (Section 4.2 of the audit).
