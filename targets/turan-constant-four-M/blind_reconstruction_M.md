Curated by Paata Ivanisvili

# Blind reconstruction, target turan-constant-four-M (N129, line M)

Input: only the statements file blind_inputs/n129_M_blind_statements.md (md5 092c0284fbc1fa497654b3e09b1510fa) and its second version n129_M2_blind_statements.md (md5 658bfdcbc527aaacca1edec08df5889c, two claims added: Lemma R, Theorem M5), the sheet N129 and the papers named there for the exact interval theorem and Nazarov's theorem, and the two published papers of black box 1.
Started: 30 December 2026, 02:57 Pacific. First seven claims finished 03:16 Pacific; Lemma R and Theorem M5 added, finished 03:28 Pacific. Level: 1 for all claims (no hints were requested or received).

## Status table (final)

| claim | verdict | section |
|---|---|---|
| Theorem W | PROVED (from black box 1) | 1 |
| Lemma J | PROVED (with better constants) | 2 |
| Lemma C | PROVED | 3 |
| Theorem M1 | PROVED (C_1 = 102) | 4, 5 |
| Theorem M2 | PROVED (C_2 = 16 is enough) | 6 |
| Theorem M3 | PROVED | 7 |
| Theorem M4 | PROVED | 8 |
| Lemma R (room) | PROVED (c_0 = delta_0^2/2000) | 9 |
| Theorem M5 | PROVED (c = delta_0^2/32000, independent of s_0) | 10 |

## 0. Plan (saved 30 December 2026, 03:04 Pacific, before the details)

- W: the higher Gaudin Hamiltonians T_lambda(t) = prod_s(t - t_s + d_s) s_lambda(h), h = i diag(mu), have the Pluecker coordinates of V as eigenvalues. Sum them against s_lambda(x-t)/prod(lambda_i+k-i)!; by the Harish-Chandra--Itzykson--Zuber integral the sum is an integral over U(k) of e^{tr(h UXU*)} (tensor product over s of (UXU* - t_s)). For real x and real mu the exponential has modulus 1 and UXU* - t_s is normal with norm max_l|x_l - t_s|.
- J: the same operator integral with x_k = b and the other x_j near a; D_l is a Schur coefficient (one column), bounded with partial traces of antisymmetrizers.
- C: replace t_s by a point of the closed interval, then max(1,|b-t|/|a-t|) <= |I|/|a-t|, then Polya.
- M1: Cramer's rule q(b) = sum_l q^{(l)}(a) D_l/W(a) at a good point a of E (Lemmas J and C), derivatives by Cauchy on the disc of radius rho, good points by Jensen and a growth lemma.
- M2: M1 with eta = 2 sqrt(k/n), rho = c (k delta/((s+4)n))^{7/4}.
- M3: clusters of frequencies by pigeonhole on the scales n^{4i}; local comparison with sums of at most k exponentials (Nazarov's theorem), then M2 for every cluster.
- M4: replace every cluster by one multiple frequency (annihilating operator, Taylor polynomial, inverse operator with zero data), then M2.

## 1. Theorem W — PROVED

**1.0 The Wronskian.** Let f_j = P_j(z)e^{i mu_j z}, D = d/dz. Then f_j^{(l)} = e^{i mu_j z}(D+i mu_j)^l P_j, and (D+i mu_j)^lP_j = (i mu_j)^l P_j + (terms of degree < deg P_j). So the Wronskian is e^{i(mu_1+..+mu_k)z}g(z) with a polynomial g whose coefficient at z^d is prod_j lc(P_j) * det((i mu_j)^l)_{l,j} = prod_j lc(P_j) prod_{i<j}(i mu_j - i mu_i) != 0. Hence deg g = d exactly. A change of the basis multiplies it by a constant != 0.

**1.1 What is used from the literature.** Put N = k, h_j = i mu_j (different numbers), h = diag(h_1..h_k), z_s = -t_s (s = 1..d). For a partition lambda with at most k parts put l_i = lambda_i+k-i (i = 1..k) and
  Delta_lambda(V(t)) = det( f_j^{(lambda_{k-r+1}+r-1)}(t) )_{r,j=1..k}  (rows in the order of increasing derivatives), Delta_0(V(t)) = Wr(t).
For a function F of a k x k matrix H let dF(H) = sum_{i,j} (d/de)|_{e=0} F(H+eE_{ji}) (tensor) E_{ij}, and let d_s be this operation with E_{ij} acting in the s-th factor of (C^k)^{(tensor) d}. Put T_lambda(t) = (t+z_1+d_1)..(t+z_d+d_d) s_lambda(H) at H = h (s_lambda(H) is the Schur polynomial of the eigenvalues of H).
 (G1) [Mukhin–Tarasov–Varchenko 2008, Theorem 7.1(v); in this form Karp–Mukhin–Tarasov, Theorem 2.5(ii)] every space V of quasi-exponentials with the exponents h_1..h_k and the Wronskian const * e^{(h_1+..+h_k)u}prod(u+z_s) belongs to an eigenspace E != 0, E in (C^k)^{(tensor) d}, of the commutative Bethe algebra B_h(z_1..z_d). (The first paper needs different exponents; this is our case. Its module is the tensor product of the L_{lambda^(s)}(b_s) over the different zeros b_s; it is a submodule of the tensor product of d vector representations.)
 (G2) [Karp–Mukhin–Tarasov, Theorem 4.1] for every t in C the operators T_lambda(t) act on E as scalars T_{lambda,E}(t), and (T_{lambda,E}(t))_lambda = (Delta_lambda(V(t)))_lambda up to one common factor.

**1.2 Expansion of the determinant.** Let t in C be different from all t_s, x_j = t+y_j. Taylor's formula f_i(x_j) = sum_m f_i^{(m)}(t)y_j^m/m! and the Cauchy–Binet formula (absolutely convergent, f_i are entire) give, with the exponents m_r = lambda_{k-r+1}+r-1 and det(y_j^{m_r})_{r,j} = s_lambda(y) prod_{i<j}(y_j-y_i),
  det(f_i(x_j)) = Delta(x) sum_lambda Delta_lambda(V(t)) s_lambda(y)/prod_i l_i! .   (1)
Since c = 1, Delta_0(V(t)) = e^{it sum mu_j}prod_s(t-t_s) and T_0(t) = prod_s(t-t_s) != 0. So the common factor in (G2) is e^{it sum mu_j}:
  Delta_lambda(V(t)) = e^{it sum mu_j} T_{lambda,E}(t) for all lambda.   (2)

**1.3 Summation (Harish-Chandra–Itzykson–Zuber).** For a k x k matrix H and Y = diag(y_1..y_k) put Phi(H) = sum_lambda s_lambda(H)s_lambda(y)/prod_i l_i!. Claim:
  Phi(H) = (0!1!..(k-1)!)^{-1} int_{U(k)} e^{tr(HUYU*)} dU.   (3)
Proof. (tr M)^m = sum_{lambda |- m} f^lambda s_lambda(M), so e^{tr M} = sum_lambda (f^lambda/|lambda|!) s_lambda(M). By Schur's lemma int s_lambda(HUYU*)dU = s_lambda(H)s_lambda(Y)/s_lambda(1^k). Finally f^lambda/|lambda|! = prod_{i<j}(l_i-l_j)/prod l_i! and s_lambda(1^k) = prod_{i<j}(l_i-l_j)/(0!1!..(k-1)!), so the quotient of the two is 0!1!..(k-1)!/prod l_i!. Convergence: |s_lambda(M)| <= s_lambda(1^k)||M||^{|lambda|}, because s_lambda has nonnegative coefficients, and sum_lambda (f^lambda/|lambda|!)s_lambda(1^k)r^{|lambda|} = e^{kr}. With s_lambda(1^k)/prod l_i! = (f^lambda/|lambda|!)/(0!..(k-1)!) the same series majorizes Phi: the sum of the moduli is at most e^{kr}/(0!..(k-1)!) with r = ||H|| max|y_j|. So the series of Phi converges locally uniformly in the entries of H and may be differentiated term by term. []

For a fixed matrix M: d e^{tr(HM)} = M e^{tr(HM)}, since (d/de)tr((H+eE_{ji})M) = M_{ij}. Hence (t+z_1+d_1)..(t+z_d+d_d)e^{tr(HM)} = e^{tr(HM)} (tensor)_{s=1}^d (t-t_s+M). We apply this under the integral in (3) (compact group, smooth integrand) with M = UYU* = UXU*-t, X = diag(x_1..x_k), at H = h. Since tr h = i sum mu_j,
  sum_lambda T_lambda(t)s_lambda(y)/prod l_i! = e^{-it sum mu_j}(0!1!..(k-1)!)^{-1} R(X),
  R(X) := int_{U(k)} e^{tr(hUXU*)} (tensor)_{s=1}^d (UXU*-t_s) dU.   (4)

**1.4 The formula and the bound.** Let w in E, |w| = 1. By (4) w is an eigenvector of R(X); let R(X)w = tau(X)w. From (1), (2), (4) we get for ALL complex x_1..x_k
  det(f_i(x_j)) = Delta(x)/(0!1!..(k-1)!) * tau(X),  tau(X) = <R(X)w,w>.   (W*)
Now let x_j be real. Then UXU* is Hermitian, h = i diag(mu) with real mu, so tr(hUXU*) is purely imaginary and |e^{tr(hUXU*)}| = 1. The matrix UXU*-t_s = U(X-t_s)U* is normal with eigenvalues x_l-t_s, so its norm is max_l|x_l-t_s|; the norm of a tensor product is the product of the norms, and dU has total mass 1. Hence |tau(X)| <= ||R(X)|| <= prod_s max_l|x_l-t_s|. With (W*) this is Theorem W. For d = 0 the tensor product is the number 1 and (W*) is (3). QED

**1.5 Control.** (W*) was checked numerically: k = 2,3,4, d = 2 with the explicit matrix derivatives (relative error < 1e-37), k = 3, d = 3 (deg P_j = 1,1,1; 2,1,0; 3,0,0) with numerical mixed matrix derivatives (relative error < 3e-25), and k = 2, d = 2,3,4 with the integral over U(2) (relative error 1e-13). For d = 1 it is an identity that one checks by hand. The inequality was tested on about 10^4 random spaces, k = 2,3,4, deg P_j <= 3: largest quotient 0.999999996 (< 1). A local search for the largest quotient (nine types (k; deg P_j), k <= 4, d <= 4, 25 starts each) gave values between 0.982 and 0.9999985: the bound looks sharp and is never exceeded.

**1.6 Two remarks on black box 1.**
(a) *Only simple zeros are needed.* Let mu_j and p_j = deg P_j be fixed. The discriminant of the monic Wronskian polynomial prod(z-t_s) is a polynomial in the coefficients of the monic P_j. It is not identically zero: for P_j(z) = prod_i(z-Rxi_{ji}) with d different numbers xi_{ji}, 1.0 with z = R zeta shows that the zeros divided by R tend to the xi_{ji} as R -> infinity (derivatives of P_j lose a factor R). So every V is a limit of spaces V' with the same exponents and degrees and with simple zeros; the t_s, the normalized bases and both sides of Theorem W are continuous. Hence (G1), (G2) for pairwise different z_s are enough, i.e. Theorem 7.1 of the first paper for the tensor product of d vector representations at different points.
(b) *The case d = 1 by hand.* V = span{e^{h_ju} (j != r), (u+p)e^{h_ru}}. As (u+p)e^{hu} = (p+d/dh)e^{hu}, Delta_lambda(V(t)) = (p+d/dh_r)[s_lambda(h)prod_{i<j}(h_j-h_i)e^{t tr h}] = e^{t tr h}prod_{i<j}(h_j-h_i)[(t+z_1)s_lambda(h)+ds_lambda/dh_r], z_1 = p + d/dh_r log prod_{i<j}(h_j-h_i). On the other side T_lambda(t)e_r = ((t+z_1)s_lambda(h)+ds_lambda/dh_r)e_r. So (G2) holds with E = C e_r, with the signs and the normalization used here.

## 2. Lemma J — PROVED (even with L' = max|mu_j| + sum_s 1/m_s + (k-1)/|beta| <= L)

Notation: m = k-1 >= 1, r = k-1-l, mu = max|mu_j|, sigma = sum_s 1/m_s (all m_s >= |beta|/2 > 0), e_p = elementary symmetric polynomials, (1^j) = the partition with j parts 1, y in C^m, tau(y) := tau(diag(a+y_1,..,a+y_m,b)) from (W*).

**2.1 D_l is a Schur coefficient.** By (W*) with x_j = a+y_j (j <= m), x_k = b, and prod_{j<=m}(b-x_j) = prod_j(beta-y_j),
  det[rows f(a+y_1),..,f(a+y_m),f(b)] = Delta(y) prod_j(beta-y_j) tau(y)/(0!1!..(k-1)!),  f = (f_1,..,f_k).
Taylor's formula at a in the first m rows and Cauchy–Binet as in 1.2 give for the same determinant Delta(y) sum_nu s_nu(y)D^nu/prod_{i<=m}(nu_i+m-i)!, nu = partitions with at most m parts, D^nu = det[rows f^{(n_1)}(a),..,f^{(n_m)}(a),f(b)], n_i = nu_{m-i+1}+i-1. For nu = (1^r) the set {n_i} is {0,..,k-1} minus {l}; so D^nu = +-D_l and prod(nu_i+m-i)! = 0!1!..(k-1)!/l!. Both sides are entire functions of y and the s_nu(y) are linearly independent; so we compare the coefficients of s_{(1^r)}:
  +-l! D_l = coefficient of s_{(1^r)}(y) in prod_j(beta-y_j) tau(y).
Here prod_j(beta-y_j) = sum_p(-1)^p beta^{m-p}e_p(y), and by Pieri's rule s_{(1^r)} occurs in e_p s_nu only for nu = (1^{r-p}), and once. If tau_j denotes the coefficient of s_{(1^j)} in the Schur expansion of tau(y), then
  l!|D_l| <= sum_{p=0}^r |beta|^{k-1-p}|tau_{r-p}|.   (5)

**2.2 Claim:** |tau_j| <= (mu+sigma)^j/j! * prod_s m_s for 0 <= j <= m.   (6)
*End of the proof of Lemma J from (5), (6).* For p <= r we have r!/(r-p)! = binom(r,p)p! <= binom(r,p)r^p. So
  r!l!|D_l| <= |beta|^{k-1}prod_s m_s sum_{p=0}^r binom(r,p)(r/|beta|)^p(mu+sigma)^{r-p} = |beta|^{k-1}(mu+sigma+r/|beta|)^r prod_s m_s <= |beta|^{k-1}L^{r}prod_s m_s, because r <= k-1. This is the claim. []

**2.3 Proof of (6).** For U in U(k) let v = Ue_k, M_0 = a+beta vv*, and iota: C^m -> C^k, iota(xi) = U(xi,0), an isometry onto v^perp. For X = diag(a+y_1,..,a+y_m,b) we have UXU* = M_0 + iota diag(y) iota*. We replace U by U diag(W,1), W in U(m) (invariance of dU), and average over W; v does not change and iota becomes iota W. Hence
  tau(y) = int_{U(k)} int_{U(m)} G_U(W diag(y)W*) dW dU,  G_U(A) = e^{tr(h(M_0+N))}<(tensor)_s(M_0-t_s+N) w,w>,  N = iota A iota*.
The part of G_U(A) of degree j in A is L_U(A^{(tensor) j}), where for B in End((C^m)^{(tensor) j})
  L_U(B) = e^{tr(hM_0)} sum_{q=0}^{min(j,d)} 1/(j-q)! sum_{Q in {1..d},|Q|=q} <( Theta_q(B)_Q (tensor) (tensor)_{s not in Q}(M_0-t_s) ) w,w>,
  Theta_q(B) = Tr_{q+1..j}[ (1^{(tensor) q} (tensor) h^{(tensor)(j-q)}) iota^{(tensor) j} B (iota*)^{(tensor) j} ] in End((C^k)^{(tensor) q}),
Tr_{q+1..j} = partial trace over the last j-q factors. (For B = A^{(tensor) j} it is (tr hN)^{j-q}N^{(tensor) q}, and this is the term of degree j-q of e^{tr hN} times N in the slots of Q.)
*(i) Averages.* int_{U(m)}(W diag(y)W*)^{(tensor) j}dW = sum_{lambda |- j}(s_lambda(y)/s_lambda(1^m))P_lambda, with the central (isotypic) projections P_lambda of (C^m)^{(tensor) j}. Indeed, the left side commutes with all W^{(tensor) j} and with S_j; by Schur–Weyl duality it is in the centre of the image of C[S_j], so it is sum a_lambda P_lambda with a_lambda = Tr(P_lambda diag(y)^{(tensor) j})/Tr P_lambda = s_lambda(y)/s_lambda(1^m). For lambda = (1^j): P = the projection onto the antisymmetric tensors, s_{(1^j)}(1^m) = binom(m,j). Hence
  tau_j = binom(m,j)^{-1} int_{U(k)} L_U(P_{(1^j)}) dU.
*(ii) Partial traces.* iota^{(tensor) j}P_{(1^j)}(iota*)^{(tensor) j} = A_j := the orthogonal projection of (C^k)^{(tensor) j} onto Lambda^j(v^perp). Let p be the projection onto v^perp; A_j = (1/j!)sum_{pi in S_j}sgn(pi) pi p^{(tensor) j}. In the trace over the last factor the pi with pi(j) = j contribute the factor tr p = m, and each of the other pi gives an element pi' of S_{j-1} with the opposite sign (j removed from its cycle; every pi' occurs j-1 times). So Tr_j A_j = ((m-j+1)/j)A_{j-1}, and by iteration Tr_{q+1..j}A_j = (binom(m,j)/binom(m,q)) A_q.
*(iii) A norm.* If A >= 0 on H_1 (tensor) H_2 and B in End(H_2), then ||Tr_2((1 (tensor) B)A)|| <= ||B|| ||Tr_2A||. For unit vectors x,y in H_1 and e in H_1, |e| = 1: <Tr_2((1 (tensor) B)A)y,x> = Tr(A^{1/2}(y x* (tensor) B)A^{1/2}) = Tr([A^{1/2}(y e* (tensor) B)][(e x* (tensor) 1)A^{1/2}]), and by Cauchy–Schwarz this is at most (Tr A(yy* (tensor) BB*))^{1/2}(Tr A(xx* (tensor) 1))^{1/2} <= ||B|| ||Tr_2A||.

*(iv) End.* By (ii), (iii) with B = h^{(tensor)(j-q)}, ||h|| = mu: ||Theta_q(P_{(1^j)})|| <= mu^{j-q}binom(m,j)/binom(m,q) <= mu^{j-q}binom(m,j) (0 <= q <= j <= m; 0^0 = 1). M_0 is Hermitian with the eigenvalues a and b (both occur, since k >= 2), so ||M_0-t_s|| = max(|a-t_s|,|b-t_s|) = m_s, and |e^{tr(hM_0)}| = 1. Hence by (i)
  |tau_j| <= sum_q mu^{j-q}/(j-q)! sum_{|Q|=q} prod_{s not in Q}m_s = prod_s m_s * sum_q mu^{j-q}/(j-q)! e_q(1/m_1,..,1/m_d) <= prod_s m_s * sum_q mu^{j-q}sigma^q/((j-q)!q!) = prod_s m_s (mu+sigma)^j/j!,
because e_q <= sigma^q/q!. This is (6). QED

Control: on the same random spaces the quotient of the two sides of Lemma J was at most 0.9999993 (also with L' in place of L).

## 3. Lemma C — PROVED

Let [alpha,alpha'] be the closure of I, t = u+iv, and let t* be the point of [alpha,alpha'] next to u. For a, b in [alpha,alpha'], a != t, a != t*:
  max(1,|b-t|/|a-t|) <= |I|/|a-t*|.   (7)
If |b-t| <= |a-t|, the left side is 1 and |a-t*| <= |I|. Let |b-t| > |a-t|, that is |b-u| > |a-u|. Then |b-t|^2/|a-t|^2 = ((b-u)^2+v^2)/((a-u)^2+v^2) <= (b-u)^2/(a-u)^2 (for a = u the right side is infinite, but then u = t* = a is excluded). If u in [alpha,alpha'], then t* = u and |b-u| <= |I|. If u < alpha, then b > a and |b-u|/|a-u| = 1+(b-a)/(a-u) <= 1+(b-a)/(a-alpha) = (b-alpha)/(a-alpha) <= |I|/|a-t*|, since t* = alpha. The case u > alpha' is symmetric. This proves (7).
By (7), up to a finite set of points a, the set of Lemma C lies in {a in R: prod_s|a-t_s*| < (|I|/A)^d}, t_s* real. By Polya's inequality (black box 4) with c = |I|/A its measure is at most 4*2^{-1/d}|I|/A. QED (b may also be an end point of I.)

## 4. Two lemmas on the size of q near most points

In this section |I| = 1, the centre of I is 0, q != 0 has nu terms and all its frequencies are in [-S/2,S/2] (S >= 0 is the spread or any larger number).

**4.1 Lemma G.** |q(z)| <= e^{S|Im z|/2}(8(1+|z|))^{nu-1} sup_I|q| for all z in C.
Proof. Let sup_I|q| = 1. For real x with |x| >= 1/2 the exact interval theorem for I in [-|x|,|x|] gives |q(x)| <= (8|x|)^{nu-1}. Let y = Im z >= 0 and Q(z) = q(z)e^{iSz/2}(z+i)^{-(nu-1)}. On the closed upper half-plane |z+i| >= max(1,|z|), every term satisfies |P_j(z)e^{i(mu_j+S/2)z}| <= |P_j(z)| (mu_j+S/2 >= 0), and deg P_j <= nu-1; so Q is bounded there. On the real line |Q(x)| <= 8^{nu-1}: for |x| >= 1/2 because |x| <= |x+i|, for |x| <= 1/2 because |q(x)| <= 1 <= |x+i|. By the Phragmen–Lindelöf principle for bounded functions |Q| <= 8^{nu-1} in the half-plane, so |q(z)| <= e^{Sy/2}(8|z+i|)^{nu-1}. For y < 0 use the sum conj(q(conj z)), whose frequencies are -mu_j. []

**4.2 Lemma P.** Let 0 < rho <= 1/4 and g(a) = max_{|z-a|<=rho}log|q(z)| - log|q(a)| >= 0 (a in I; g = +infinity at the zeros). Then int_I g(a)da <= C_1(S+nu) rho log(e/rho), with C_1 = 102.
Proof. Let sup_I|q| = 1 = |q(x_0)|, x_0 in the closure of I, D(r) = {|z-x_0| < r}. By Lemma G log|q| <= Theta := (9/4)S+(nu-1)log 44 on D(4) (there |z| <= 9/2). Let z_1..z_m be the zeros of q in D(2). Jensen's formula in D(4), log|q(x_0)| = 0, gives m log 2 <= Theta. Let B = prod_j(z-z_j), H = log|q/B|. The function q/B is entire, and |B| >= 2^m >= 1 on |z-x_0| = 4; so H <= Theta in D(4) by the maximum principle. In D(2) H is harmonic, and H(x_0) >= 0-m log 2 >= -Theta. So u = Theta-H >= 0 is harmonic in D(2), u(x_0) <= 2Theta. By Harnack u <= 2Theta*(2+5/4)/(2-5/4) = (26/3)Theta on D(5/4), and |grad u(z)| <= 2u(z)/(3/4) <= 23.2 Theta there (positive harmonic function in the disc of radius 3/4 about z). For a in I and |z-a| <= rho the segment [a,z] is in the closure of D(5/4). Hence
  log|q(z)|-log|q(a)| <= sum_j log(1+rho/|a-z_j|) + 23.2 Theta rho.
Now int_I log(1+rho/|a-z_j|)da <= int_I log(1+rho/|a-Re z_j|)da <= 2 int_0^1 log(1+rho/t)dt = 2[(1+rho)log(1+rho)+rho log(1/rho)] <= 2rho(log(e/rho)+rho) <= (5/2)rho log(e/rho). Sum over j (m <= Theta/log 2): int_I g <= (2.5/log 2 + 23.2)Theta rho log(e/rho) <= 26.9 Theta rho log(e/rho), and Theta <= 3.79(S+nu). []

## 5. Theorem M1 — PROVED, with C_1 = 102 (black boxes used: 1 via Lemma J, 2 via Lemma G, 4 via Lemma C)

Let q = sum_{j=1}^k P_j e^{i mu_jx}, k >= 2, d = nu-k = sum deg P_j. By a translation and a factor e^{-i omega x} (it changes neither |q| on R nor the t_s) let I be centred at 0 and |mu_j| <= S/2. Let V, t_s, f_1..f_k (c = 1) be as in Theorem W; q in V. Let b in the closure of I with |q(b)| = sup_I|q|, M = sup_E|q|.

**5.1 The good point a.** Put A = 4/((1-eta)delta), X_1 = {a in I: prod_s max(1,|b-t_s|/|a-t_s|) > A^d}. If d >= 1, then |X_1| <= 4*2^{-1/d}/A < (1-eta)delta by Lemma C; if d = 0, X_1 is empty. Put Gamma = C_1(S+nu)rho log(e/rho)/(eta delta), X_2 = {a in I: g(a) >= Gamma}; by Lemma P and Chebyshev's inequality |X_2| <= eta delta. So E minus (X_1 cup X_2) has positive measure, and it contains a point a with a != b and a != t_s for all s. For this a
  max_{|z-a|<=rho}|q(z)| <= e^{Gamma}|q(a)| <= e^{Gamma}M,  hence |q^{(l)}(a)| <= l! rho^{-l}e^{Gamma}M (Cauchy).   (8)

**5.2 Cramer's rule.** The matrix (f_i^{(j)}(a)) (rows j = 0..k-1) has the determinant W(a), |W(a)| = prod_s|a-t_s| != 0. If q = sum c_if_i, then (f_i(b))_i = sum_l (D_l/W(a)) (f_i^{(l)}(a))_i, with D_l of Lemma J, so q(b) = sum_{l=0}^{k-1}(D_l/W(a)) q^{(l)}(a). With m_s = max(|a-t_s|,|b-t_s|) we have prod_s m_s/|a-t_s| = prod_s max(1,|b-t_s|/|a-t_s|) <= A^d. Lemma J and (8) give, with beta = b-a, |beta| <= 1,
  |q(b)| <= A^d e^{Gamma}M sum_{l=0}^{k-1} |beta|^{k-1}L^{k-1-l}rho^{-l}/(k-1-l)! .

**5.3 The sum.** m_s >= |beta|/2, since |a-t_s|+|b-t_s| >= |beta|. So |beta|L <= S|beta| + 4d + (k-1) <= S+4nu =: X (4(nu-k)+k-1 <= 4nu). With r = k-1-l the sum is
  sum_{r=0}^{k-1}(|beta|L)^r(|beta|/rho)^{k-1-r}/r! <= rho^{-(k-1)} sum_{r=0}^{k-1}X^r/r!  (|beta| <= 1, rho <= 1).
As X >= 4k > k-1, X^r <= (X/(k-1))^{k-1}(k-1)^r for r <= k-1; so the last sum is at most (X/(k-1))^{k-1}e^{k-1}. Altogether
  sup_I|q| = |q(b)| <= (4/((1-eta)delta))^{nu-k} e^{Gamma} (e(S+4nu)/((k-1)rho))^{k-1} M. QED

*Remark (k = 1).* If q = P(x)e^{i mu x}, deg P = d = nu-1 >= 1, Lemma C with A = 4/delta gives an a in E with |q(b)| <= prod_s(|b-t_s|/|a-t_s|)|q(a)| <= (4/delta)^{nu-1}M (t_s = the zeros of P), because 4*2^{-1/d}/A < delta. For d = 0 this is trivial.   (9)

## 6. Theorem M2 — PROVED, for example with C_2 = 16

Order of the constants: C_1 (absolute, Section 4), then c (absolute), then C_2 (absolute); then n, k, s, Lambda, E, q; then eta, rho.
Fix c in (0,1/4] with c(3.58+log(1/c)) <= 2/C_1 (for C_1 = 102: c = 0.0019, the left side is 0.0188 and the right side 0.0196), and C_2 = (e^2/c)^{1/3} (= 15.8 for this c).

By scaling |I| = 1. Let 0 != q in H_Lambda. Let q have k' different frequencies and nu terms. Then k' <= k, nu <= n (the degree of P_j is less than the multiplicity of mu_j in Lambda), and the spread of q is S <= sn. If k' = 1, then (9) gives sup_I|q| <= (4/delta)^{nu-1}sup_E|q|, and we are done. Let k' >= 2. Put
  B = (s+4)n/(k delta) >= 64,  eta = 2 sqrt(k/n) <= 1/2,  rho = c B^{-7/4} <= 1/4,
and apply Theorem M1 to q (with k', nu, S). The logarithm of the factor is the sum of four terms.
 (a) (nu-k')log(4/delta) <= (n-1)log(4/delta).
 (b) (nu-k')log(1/(1-eta)) <= n * 2 log 2 * eta = 4 log 2 sqrt(kn) <= 2.78 sqrt(kn), because -log(1-x) is convex, so it is at most 2x log 2 on [0,1/2].
 (c) Gamma = C_1(S+nu)rho log(e/rho)/(eta delta) <= C_1(s+1)n rho log(e/rho)/(2 delta sqrt(k/n)). Since log B <= (4/e)B^{1/4}, log(e/rho) = 1+log(1/c)+(7/4)log B <= (3.58+log(1/c))B^{1/4}; so rho log(e/rho) <= c(3.58+log(1/c))B^{-3/2} <= (2/C_1)B^{-3/2}. And B^{-3/2} = (k/n)^{3/2}(delta/(s+4))^{3/2} <= (k/n)^{3/2}delta/(s+1). Hence Gamma <= (s+1)n(k/n)^{3/2}delta/((s+1)delta sqrt(k/n)) = k.
 (d) (k'-1)log(e(S+4nu)/((k'-1)rho)). The function x -> x log(eY/x) is increasing on (0,Y]; with Y = (s+4)n/rho >= (S+4nu)/rho and k'-1 < k <= Y the term is at most k log(e(s+4)n/(k rho)) <= k log((e/c)B*B^{7/4}) = k log((e/c)B^{11/4}).
The sum of (c) and (d) is at most k log((e^2/c)B^{11/4}) <= k log(C_2^3B^3) = 3k log(C_2B), since B >= 1. So
  sup_I|q| <= (4/delta)^{n-1}exp{ 2.78 sqrt(kn) + 3k log(C_2(s+4)n/(k delta)) } sup_E|q|. QED

## 7. Theorem M3 — PROVED (black boxes: M2 and Nazarov's theorem for sums of at most k terms)

Given k, delta_0, eps. Order of the constants: eta in (0,1/4] with -log(1-2eta) <= eps/3; then n_0 = n_0(k,delta_0,eps,eta), large enough for the finitely many conditions marked (n). By scaling I = [0,1). Let 0 != q in H_Lambda, |E| = delta >= delta_0, M = sup_E|q|.

**7.1 Clusters.** Put sigma_i = n^{4i}, i = 0..k. The different frequencies of q have at most k-1 gaps, and the k intervals (sigma_i,sigma_{i+1}], i = 0..k-1, are disjoint; so there is an i <= k-1 such that no gap is in (sigma_i,sigma_{i+1}]. We cut the list of the frequencies at the gaps > sigma_{i+1}. This gives G <= k clusters, each of spread <= k sigma_i, and q = sum_{g=1}^G Q_g(x)e^{i omega_gx}, omega_g = the centre of the g-th cluster, Q_g != 0 a sum with at most n terms, at most k different frequencies, all in [-k sigma_i/2, k sigma_i/2], and |omega_g-omega_{g'}| > sigma_{i+1} = n^4 sigma_i for g != g'.

**7.2 Good points.** Put rho = 1/(n^2 sigma_i), tau = rho/n = 1/(n^3 sigma_i). By Lemma P (with S = k sigma_i, nu <= n) the set where max_{|z-a|<=rho}log|Q_g(z)| - log|Q_g(a)| > 1 has a measure of at most C_1(k sigma_i+n)rho log(e/rho) <= C_1((k+n)/n^2)(1+4k log n) =: zeta_n (we used sigma_i >= 1 and 1/rho <= n^{4k-2}), and zeta_n -> 0. Let A be the set of the a in I where the difference is <= 1 for all g; |I minus A| <= k zeta_n <= eta delta_0 (n).
1/tau is an integer. Divide I into 1/tau intervals J of length tau; call J good if |E cap A cap J| >= eta delta tau, and let E* be the union of the good J. The bad intervals contain at most the measure eta delta of E cap A; so |E*| >= |E cap A| - eta delta >= (1-2eta)delta.

**7.3 One good interval.** Let J be good, a a point of E cap A cap J, m_J = max_g|Q_g(a)|. For x in J, by Cauchy's estimate for Q_g' on the segment [a,x],
  |Q_g(x)-Q_g(a)| <= tau max_{|z-a|<=rho}|Q_g|/(rho-tau) <= (e/(n-1))|Q_g(a)| <= (6/n)m_J  (n >= 2).
Let p(x) = sum_g Q_g(a)e^{i omega_gx}. Then |q-p| <= (6k/n)m_J on J. Moreover |int_J e^{i(omega_g-omega_{g'})x}dx| <= 2/(n^4 sigma_i) = (2/n)tau for g != g', so
  (1/tau) int_J|p|^2 >= sum_g|Q_g(a)|^2 - (2/n)(sum_g|Q_g(a)|)^2 >= m_J^2(1-2k^2/n) >= m_J^2/4 (n),
hence sup_J|p| >= m_J/2. Nazarov's theorem for p (at most k terms) on J and the set E cap J, |E cap J| >= eta delta tau, gives sup_{E cap J}|p| >= (eta delta_0/316)^{k-1}m_J/2. So
  M >= sup_{E cap J}|q| >= ((1/2)(eta delta_0/316)^{k-1} - 6k/n)m_J >= (1/4)(eta delta_0/316)^{k-1}m_J (n).
Hence for all g and all x in J: |Q_g(x)| <= (1+6/n)m_J <= C_3M, C_3 = 8(316/(eta delta_0))^{k-1} (n >= 6). So sup_{E*}|Q_g| <= C_3M for every g.

**7.4 End.** Q_g is in H_{Lambda_g} for a list Lambda_g of exactly n real numbers with at most k different elements in an interval of length k sigma_i <= k n^{4k-4} (repeat one frequency if there are fewer than n terms). Let n >= 16k (n). Theorem M2 for Q_g and the measurable set E*, |E*| >= (1-2eta)delta >= delta_0/2, with s = k n^{4k-5} (respectively any s >= k sigma_i/n), gives
  sup_I|Q_g| <= (4/((1-2eta)delta))^{n-1} exp{3 sqrt(kn) + 3k log(2C_2(k n^{4k}+4)n/(k delta_0))} C_3M.
Here (1-2eta)^{-(n-1)} <= e^{eps n/3}, and k C_3 exp{..} <= e^{eps n/3} for n >= n_0, because k, delta_0, eta are fixed and the exponent is O(sqrt n + log n) (n). Therefore
  sup_I|q| <= sum_g sup_I|Q_g| <= (4/delta)^{n-1}e^{2 eps n/3}M <= (4/delta)^{n-1}e^{eps n} sup_E|q|. QED
(The Montgomery–Vaughan inequality is not needed for a fixed k: the elementary estimate of int_J e^{i omega x}dx is enough. All conditions (n) depend only on k, delta_0, eps, eta.)

## 8. Theorem M4 — PROVED (black boxes: M2 and, through Lemma G, the exact interval theorem)

**8.1 Replacement lemma.** Let I = [-1/2,1/2], s_0 >= 0, n >= 1, R >= 1, kappa > 0. Let Lambda', Gamma be lists of real numbers in [-s_0n/2,s_0n/2], |Lambda'| = n' >= 1, |Lambda'|+|Gamma| <= 2n, let Lambda' be contained in [c-kappa n/2,c+kappa n/2], c real, and let N >= n' be an integer. Let {c}^N be the list with N elements c. Then for every q in H_{Lambda' u Gamma} there is q~ in H_{{c}^N u Gamma} with
  sup_I|q-q~| <= e^{A_0n} e^{kappa nR/2} (2R)^{-(N-n')} sup_I|q|,  A_0 := 12+2s_0.   (10)
Proof. D = d/dz, m = |Gamma|, T = prod_{gamma in Gamma}(D-i gamma). H_Lambda is the kernel of prod_{lambda in Lambda}(D-i lambda) (dimension |Lambda|). Hence Tq is in H_{Lambda'}.
*(i) Size of Tq on I.* Let M_1 = max_{|z|<=3/2}|q|. By Lemma G (at most 2n terms, S = s_0n) M_1 <= e^{3s_0n/4}20^{2n-1}sup_I|q|. For x in I and j <= m <= 2n: |q^{(j)}(x)| <= j!M_1 <= (2n)^jM_1. The coefficient of D^j in T is at most binom(m,j)(s_0n/2)^{m-j} in modulus, so |Tq(x)| <= sum_j binom(m,j)(s_0n/2)^{m-j}(2n)^jM_1 = ((s_0/2+2)n)^mM_1.

*(ii) Taylor polynomial.* G(z) = e^{-icz}Tq(z) is in H_{Lambda'-c}, with frequencies in [-kappa n/2,kappa n/2] and at most n' terms. By Lemma G (S = kappa n) max_{|z|<=R}|G| <= e^{kappa nR/2}(8(1+R))^{n'-1}sup_I|G|. Let G~ be the Taylor polynomial of G at 0 of degree <= N-1. For |x| <= 1/2, R >= 1,
  |G(x)-G~(x)| <= sum_{j>=N}(2R)^{-j}max_{|z|=R}|G| <= 2(2R)^{-N}max_{|z|=R}|G| <= 2*8^{2n}e^{kappa nR/2}(2R)^{-(N-n')}sup_I|Tq|,
since 8(1+R) <= 8(2R), 2R >= 1, n' <= 2n, and |G| = |Tq| on R.
*(iii) Inversion.* For real gamma put (S_gamma f)(x) = int_0^x e^{i gamma(x-t)}f(t)dt; then (D-i gamma)S_gamma f = f, S_gamma maps entire functions to entire functions, and |S_{gamma_1}..S_{gamma_m}f(x)| <= (|x|^m/m!) max_{[0,x]}|f|. Let u = S_{gamma_1}..S_{gamma_m}(Tq-e^{icz}G~), Gamma = {gamma_1..gamma_m} (u = Tq-e^{icz}G~ if m = 0). Then Tu = Tq-e^{icz}G~ and sup_I|u| <= (2^mm!)^{-1}sup_I|G-G~|. Put q~ = q-u. Then Tq~ = e^{icz}G~, so (D-ic)^N T q~ = 0 and q~ is in H_{{c}^N u Gamma}.
*(iv) Constants.* By (i)–(iii) and n^m/m! <= e^n, sup_I|q-q~| = sup_I|u| is at most
  (n^m/m!)((s_0/2+2)/2)^m * 2*8^{2n} e^{3s_0n/4}20^{2n-1} * e^{kappa nR/2}(2R)^{-(N-n')}sup_I|q|,
and (s_0/4+1)^m <= e^{s_0m/4} <= e^{s_0n/2}, 1+log(64*400) < 11.2. So (10) holds with A_0 = 12+2s_0. []

**8.2 Order of the constants.** Given s_0, delta_0, eps; l_0 := log(4/delta_0) >= log 4.
 (1) kappa_0 in (0,1/32] with 6 sqrt(kappa_0) + 6 kappa_0 log(C_2(s_0+4)/(kappa_0 delta_0)) <= eps/4. It depends only on s_0, delta_0, eps.
 (2) theta = min(1/2, eps/(8 l_0)); A_1 = l_0+eps+1; A_0 = 12+2s_0.
 (3) Given K >= 1: R = (1/2)exp((A_0+A_1+1)K/theta) >= 1, kappa_1 = 2/R.
 (4) n_0 >= max(32K, K/kappa_0, 8K l_0/eps, 2 log 2/eps), with K e^{-A_1n} <= 1 and 2eK e^{-n} <= 1/2 for n >= n_0.

**8.3 Proof of Theorem M4.** By scaling, translation and a factor e^{i omega x}: I = [-1/2,1/2] (up to end points), Lambda in [-s_0n/2,s_0n/2]. Let n >= n_0, 0 != q in H_Lambda. We split the list: Lambda = Lambda_1 u .. u Lambda_K u Gamma_0, where Lambda_j is contained in the j-th of the K intervals (every element is given to one interval only) and |Gamma_0| <= kappa_0n. Empty Lambda_j are omitted. Let c_j be the midpoint of the convex hull of Lambda_j; so c_j is in [-s_0n/2,s_0n/2] and Lambda_j in [c_j-kappa_1n/2,c_j+kappa_1n/2]. Put n_j = |Lambda_j|, N_j = n_j + ceil(theta n/K) and
  Lambda^{(j)} = {c_1}^{N_1} u .. u {c_j}^{N_j} u Lambda_{j+1} u .. u Lambda_K u Gamma_0,  j = 0..K,  Lambda^{(0)} = Lambda.
All |Lambda^{(j)}| <= n+K ceil(theta n/K) <= (1+theta)n+K <= 2n.
*Replacement.* q^{(0)} = q. The replacement lemma 8.1 with Lambda' = Lambda_j, N = N_j, Gamma = the rest of Lambda^{(j-1)}, kappa = kappa_1 = 2/R gives q^{(j)} in H_{Lambda^{(j)}} with sup_I|q^{(j-1)}-q^{(j)}| <= e^{A_0n}e^{n}(2R)^{-theta n/K}sup_I|q^{(j-1)}| = e^{-A_1n}sup_I|q^{(j-1)}|, by the choice of R. As Ke^{-A_1n} <= 1, all sup_I|q^{(j)}| <= (1+e^{-A_1n})^K sup_I|q| <= e sup_I|q|. So q~ := q^{(K)} satisfies
  sup_I|q-q~| <= eK e^{-A_1n}sup_I|q|.   (11)
*Theorem M2 for q~.* The list Lambda^{(K)} has n~ elements, n <= n~ <= (1+theta)n+K <= 2n, spread <= s_0n <= s_0n~, and at most k~ := K+floor(kappa_0n) different elements; 1 <= k~ <= 2kappa_0n <= n/16 (n >= K/kappa_0; for the last bound kappa_0 <= 1/32). The function x -> x log(eY/x) increases on (0,Y]; with eY = C_2(s_0+4)n~/delta, Y >= n~, we may replace k~ by 2kappa_0n, and then n~ by 2n. So the exponent of M2 is at most n[6 sqrt(kappa_0) + 6kappa_0 log(C_2(s_0+4)/(kappa_0delta_0))] <= eps n/4. Moreover (4/delta)^{n~-1} <= (4/delta)^{n-1}e^{(theta n+K)l_0} <= (4/delta)^{n-1}e^{eps n/4}. With P := (4/delta)^{n-1}e^{eps n/2}: sup_I|q~| <= P sup_E|q~|.
*End.* By (11) sup_I|q| <= sup_I|q~| + eKe^{-A_1n}sup_I|q| <= P sup_E|q| + (P+1)eKe^{-A_1n}sup_I|q|. Here P <= e^{(l_0+eps/2)n}, so (P+1)e^{-A_1n} <= 2e^{-n}·e^{-eps n/2} <= e^{-n}·(2e^{-eps n/2}) <= e^{-n}, since n >= 2 log 2/eps. So the last term is at most (1/2)sup_I|q|, and sup_I|q| <= 2P sup_E|q| <= (4/delta)^{n-1}e^{eps n}sup_E|q|. QED

## 9. Lemma R (room) — PROVED, with c_0 = delta_0^2/2000

By scaling the closure of I is [0,1]. Let S be the set in Lemma R and r(t) = min(t,1-t) for t in [0,1].

**9.1 Reduction to t_s in [0,1].** Let t = u+iv and let t* be the point of [0,1] next to u. For a != t, t*: max(1,|b-t|/|a-t|) <= max(1,|b-t*|/|a-t*|). This is clear if |b-t| <= |a-t|. Otherwise |b-u| > |a-u| and, as in Section 3, |b-t|/|a-t| <= |b-u|/|a-u|; this is the claim for u in [0,1]; for u < 0 we have b > a and |b-u|/|a-u| = 1+(b-a)/(a-u) <= b/a, for u > 1 we have b < a and in the same way the bound (1-b)/(1-a). So, up to finitely many points, S does not become smaller if every t_s is replaced by t_s*. Let all t_s be in [0,1].

**9.2 Case 1.** Put theta = (1/d)sum_s r(t_s), theta_0 = delta_0^2/1000. For a, b, t in [0,1] both |a-t| and |b-t| are <= max(t,1-t) = 1-r(t), so max(1,|b-t|/|a-t|) <= (1-r(t))/|a-t|. Hence S lies in {prod_s|a-t_s| < A^{-d}prod_s(1-r(t_s))}, and by Polya |S| <= (4/A)(prod_s(1-r(t_s)))^{1/d} <= (4/A)e^{-theta}. If theta >= theta_0, then |S| <= (4/A)e^{-theta_0} <= (4/A)(1-theta_0/2) = (1-c_0)4/A, since e^{-x} <= 1-x/2 on [0,1].

**9.3 Case 2: theta < theta_0.** Then nearly all t_s are near 0 or 1. Put tau = delta_0/40, N_0 = {s: t_s <= tau}, N_1 = {s: t_s >= 1-tau}, N_2 = the other indices. For s in N_2 r(t_s) > tau, so #N_2 <= d theta/tau <= d theta_0/tau. Let Y(a) = (1/d)sum_{s in N_2}log(1/|a-t_s|) >= 0. As int_0^1 log(1/|a-t|)da <= 1+log 2 (maximum at t = 1/2), |{Y > 1/2}| <= 2(1+log 2)theta_0/tau <= 0.136 delta_0.
Let a be in S, 2tau < a < 1-2tau, Y(a) <= 1/2. Then a != b (for a = b the product is 1 <= A^d). Let a < b.
 - s in N_1: (a+b)/2 <= 1-tau <= t_s, so |b-t_s| <= |a-t_s|, and the factor is 1.
 - s in N_0: b-t_s <= b and a-t_s >= a-tau > 0, so the factor is at most b/(a-tau), a number > 1.
 - s in N_2: the factor is at most 1/|a-t_s|.
Hence log A < (#N_0/d)log(b/(a-tau)) + Y(a) <= log(b/(a-tau)) + 1/2, that is a < tau + b e^{1/2}/A. If a > b, the reflection x -> 1-x gives 1-a < tau + (1-b)e^{1/2}/A. So S lies in the union of {Y > 1/2}, an interval [0,max(2tau, tau+b e^{1/2}/A)] and an interval [1-max(2tau, tau+(1-b)e^{1/2}/A),1], and
  |S| <= 4tau + e^{1/2}/A + 0.136 delta_0 = e^{1/2}/A + 0.236 delta_0.
Since A <= 4/delta_0, delta_0 <= 4/A. So |S| <= (4/A)(e^{1/2}/4+0.236) <= 0.65*(4/A) <= (1-c_0)4/A. QED

Control: about 15000 random configurations (real and complex t_s, d <= 24, A <= 4/delta_0) and, as the natural extremal candidate, b = 0 with d = 200 Chebyshev zeros on [1-l,1], best l: the largest value of |S|A/4 was 0.63, 0.79, 0.88, 0.94, 0.96 for A = 4, 8, 16, 40, 80. So there is room of order 1/A, and c_0 = delta_0^2/2000 is far from optimal.

## 10. Theorem M5 — PROVED (with c = c_0/16 = delta_0^2/32000, which does not depend on s_0)

The proof is the one of Theorem M1 with Lemma R in place of Lemma C.

**10.1 Order of the constants.** Given s_0, delta_0. c_0 = c_0(delta_0) from Lemma R; eta = c_0/2; then rho in (0,1/4] with 2C_1(s_0+1)rho log(e/rho)/(eta delta_0) <= c_0/16; then kappa_* in (0,1] with kappa_* log(e(s_0+4)/(kappa_* rho)) <= c_0/16; c = c_0/16; n_0 = max(2, 16 log 4/c_0).

**10.2 The inequality.** By scaling |I| = 1. Let 0 != q in H_Lambda have k' different frequencies and nu terms, d = nu-k', and let b, V, t_s, g be as in Section 5 (after the same normalization). Then nu <= n, 1 <= k' <= kappa_*n, S <= s_0n. Put A = 4(1-c_0)/((1-eta)delta). Since c_0 < 1/5 and eta <= c_0, we have 1 < 4(1-c_0) <= A <= 4/delta <= 4/delta_0. So Lemma R can be used: X_1 = {a in I: prod_s max(1,|b-t_s|/|a-t_s|) > A^d} has |X_1| <= (1-c_0)4/A = (1-eta)delta (d >= 1), and X_1 is empty for d = 0.
Let k' >= 2. Put Gamma' = 2C_1(S+nu)rho log(e/rho)/(eta delta), X_2 = {a in I: g(a) >= Gamma'}. By Lemma P |X_2| <= eta delta/2, so |X_1|+|X_2| < delta, and there is an a in E minus (X_1 cup X_2) with a != b and a != t_s for all s. Sections 5.2 and 5.3 use only these properties of a, with Gamma' in place of Gamma. Hence
  sup_I|q| <= A^d e^{Gamma'} (e(S+4nu)/((k'-1)rho))^{k'-1} sup_E|q|.   (12)
If k' = 1, then q = P e^{i mu x}, the t_s are the zeros of P, and for a in E minus X_1, a != t_s, |q(b)| = prod_s(|b-t_s|/|a-t_s|)|q(a)| <= A^d|q(a)|; so (12) holds with the first factor alone.

**10.3 The three factors.**
 (a) (1-c_0)/(1-c_0/2) <= 1-c_0/2 <= e^{-c_0/2}, so A^d <= (4/delta)^d e^{-c_0d/2}. If d >= n/2, then A^d <= (4/delta)^{n-1}e^{-c_0n/4} (d <= n-1). If d < n/2, then A^d <= (4/delta)^{n/2} = (4/delta)^{n-1}(4/delta)^{-(n/2-1)} <= 4*2^{-n}(4/delta)^{n-1}, and 2^{-n} <= e^{-c_0n/4}. So always A^d <= 4e^{-c_0n/4}(4/delta)^{n-1}.
 (b) Gamma' <= 2C_1(s_0+1)n rho log(e/rho)/(eta delta_0) <= c_0n/16.
 (c) With Y = (s_0+4)n/rho, x -> x log(eY/x) is increasing on (0,Y], and k'-1 <= kappa_*n <= Y; so the logarithm of the last factor in (12) is at most kappa_*n log(e(s_0+4)/(kappa_*rho)) <= c_0n/16.
Therefore sup_I|q| <= 4e^{-c_0n/8}(4/delta)^{n-1}sup_E|q| <= e^{-c_0n/16}(4/delta)^{n-1}sup_E|q| for n >= n_0. QED

*Remark.* For k' = 1 Remez' inequality shows what is possible: T_{n-1}(2/delta-1)^{1/(n-1)} -> (4/delta)(2-delta+2 sqrt(1-delta))/4 as n -> infinity, so the best c for polynomials is about delta_0/2 for small delta_0.

## 11. Summary for the coordinator (all nine claims)

**11.1 Black boxes and where they are used.**
- Black box 1: only in 1.1 (G1), (G2), so in Theorem W and Lemma J, and through Lemma J in M1–M5. Exact statements read in arXiv:2405.20229v2 (Theorems 2.5, 4.1, formulas (1.4), (2.1)) and arXiv:0801.3120v1 (Theorem 7.1). Their proofs were not checked; formula (W*) was checked numerically (1.5).
- Black box 2: only in Lemma G (4.1), for real frequencies. Source: second final paper of the sheet (paper/turan-exact-l2), Theorem 1.3 with B = 0; for n = 1 it is trivial.
- Black box 3 (Nazarov 1993, Theorem 1.5): only in 7.3, for sums of at most k terms, k fixed.
- Black box 4 (Polya): only in Lemma C and in Case 1 of Lemma R.
- Black box 5 (Montgomery–Vaughan): not needed.
- Classical facts: Cauchy–Binet, Pieri's rule, Schur–Weyl duality, characters of GL_k and S_n, Jensen, Harnack, Phragmen–Lindelöf.

**11.2 Logical order.** (G1), (G2) => (W*) => Theorem W and Lemma J. Polya => Lemma C. Exact interval theorem => Lemma G => Lemma P. Lemmas J, C, P => M1 => M2. M2 and Nazarov (few terms) => M3. M2 and Lemma G => M4. There is no circle: M3 and M4 use M2 as a statement for all lists. Polya => Lemma R; Lemmas J, R, P => M5 (M5 does not use M2–M4).

**11.3 Differences from the statements.** None of the statements has to be changed. The proofs give slightly more:
- Lemma J holds with max|mu_j| + sum_s 1/m_s + (k-1)/|beta| in place of L;
- M1 with C_1 = 102; M2 with C_2 = 16 and 2.78 sqrt(kn) in place of 3 sqrt(kn);
- in M3 the loss is (1-2eta)^{-(n-1)} exp{3 sqrt(kn) + O(k^2 log n)} times a constant that depends on k, delta_0, eta;
- in M4 kappa_1 = 2/R depends on K, s_0, delta_0, eps; kappa_0 does not depend on K;
- Lemma R with the explicit c_0 = delta_0^2/2000; M5 with c = delta_0^2/32000, where only kappa_* (through rho) and not c depends on s_0.

**11.4 The two points that decide the validity.**
(1) The passage from the Pluecker coordinates to one operator R(X) with the norm prod_s max_l|x_l-t_s| (1.3, 1.4). It needs real x_j and real mu_j (for complex frequencies |e^{tr(hUXU*)}| is not 1), and the common eigenvector w does not depend on X.
(2) In M1 the factor (4/((1-eta)delta))^{nu-k} comes from prod_s m_s/|a-t_s| = prod_s max(1,|b-t_s|/|a-t_s|) and Lemma C only; the k-1 derivatives cost only the last factor. So the whole loss of M2 is exp{O(sqrt(kn) + k log(..))}.

**11.5 What was not checked.** The proofs of the black boxes. The statements of black boxes 3 and 4 were taken from the statements file (3 also from the citations in the final papers); the articles of Nazarov (1993) and Polya were not opened. The first paper of black box 1 was read in the arXiv version, not in the journal version, and the second one in arXiv version v2. The small programs of the numerical controls (1.5, end of 2.3, end of 9.3) are not stored in the shared folder; no step of a proof depends on them.
Files read: the two versions of the statements file, the two rule files, the sheet N129, the statements of the theorems in the introduction of paper/turan-exact-l2, the lines with the constant 316 in the four final papers, and the two articles of black box 1. No file of this target, no audit and no other n129 file was opened.
