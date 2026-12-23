Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): statements (N1), (N2), (N3), problem N149

Started 22 December 2026, 01:02 PT. First version: 01:29 PT. Final version: 01:52 PT. Statements read: `blind_statements_A.md` of this folder (setting and black boxes) and the three claims of the task.

## Verdicts

| claim | verdict | where |
|---|---|---|
| (N1) A = x^4, q = 0: Lambda_A(J) < oo iff (r2) and dJ in l^6 | **VALID** (complete proof; it is the case q = 0 of (N2)) | Theorem A, Section 3 |
| (N2) only zero of A in [-2,2] is 0, multiplicity 4: finite iff p-1, q in l^6, q_{n-1}+2q_n+q_{n+1} in l^2, p_n+2p_{n+1}+p_{n+2}-4+q_n^2/2 in l^2 | **VALID** as stated (complete proof, both directions); the constant 1/2 and the exponent 6 are the only possible ones | Theorem A, Sections 3 and 5 |
| (N3) circle, real coefficients, critical points 0 (mult. 2) and pi (mult. 1): Lukic's conditions are necessary | **VALID**, and more: they are necessary **and sufficient for all complex** Verblunsky coefficients; reality is not needed | Theorem B, Section 4 |

No correction of the three statements is needed. (Two remarks: in (N2) the term q_n^2/2 may be replaced by q_{n+1}^2/2, the index is immaterial; in (N3) the word "real" may be deleted and "necessary" replaced by "necessary and sufficient".) Idea of the proof: for A = x^4 the functional is a cubic trace polynomial of the five-diagonal matrix J^2 - 2, and for the circle weight it is *the same* cubic trace polynomial of C + C^* (C the CMV matrix). For this polynomial there is an exact identity "sum of three squares + cubic terms", and the cubic terms have a sign.

Disclosure. At 01:02 PT, in the same command that printed the rules, the names of the files in the target folder were listed once. No file of the folder other than `blind_statements_A.md` was opened, neither then nor later.

## 0. Conventions and imported theorems

All sequences are indexed by Z or by n >= n_0; "x in l^r" for a sequence on n >= n_0 means that the tail is r-summable. ||.||_r is the l^r norm, C an absolute constant that may change. P_n = p_n - 1, (Sx)_n = x_{n+1}. Free matrix: p = 1, q = 0. The following products are used all the time:

(0.1) l^6 . l^3 is contained in l^2, l^3 . l^3 is contained in l^{3/2}, hence in l^2, and l^a is contained in l^b for a <= b.

Imported (all checked in the sources, arXiv versions):
- **[NPVY]** (math/0311469v3), Theorem 1.4: *A a nonnegative polynomial, J with spectrum [-2,2] u X, X discrete, +-2 the only possible accumulation points of X. Then Lambda_A(J) < oo iff the series (11) converges, and then H_A(J) = Lambda_A(J).* Here (11) is the series of the local terms of formula (10); for the truncation J(N) (p(N)_k = p_k, q(N)_k = q_k for k < N, and 1, 0 for k >= N) formula (10) reads Lambda_A(J(N)) = tr{Phi(J(N)) - Phi(J_0)} - a sum_{k<N} log p_k, a = (1/pi) int_{-2}^{2} A sqrt(4-x^2) dx, Phi'(z) = zA(z) - (1/pi) int_{-2}^{2} (A(x)-A(z))/(x-z) sqrt(4-x^2) dx. In particular, if Lambda_A(J) < oo then Lambda_A(J(N)) -> Lambda_A(J) (displayed in their Section 4). Corollary 2.3: Lambda_A(J) <= liminf Lambda_A(J(N)). Lemma 2.2: for a normalized weight rho >= 0 with rho log rho in L^1, mu -> int rho log(dm/dmu_ac) dm is lower semicontinuous for weak convergence.
- **[D]** Denisov, Proc. AMS 132 (2004): essential spectrum [-2,2] and sigma'_ac > 0 a.e. on [-2,2] imply p_n -> 1, q_n -> 0.
- **[R]** Rakhmanov's theorem (Simon, OPUC, Ch. 9): w > 0 a.e. implies alpha_n -> 0. The Schur algorithm, Geronimus' theorem (Schur parameters = Verblunsky coefficients) and the CMV matrix are also taken from that book.
- Lukic's conditions are quoted from Breuer-Simon-Zeitouni, arXiv:1703.00653, (1.13)-(1.15): alpha = beta^(1) + ... + beta^(k), (S - e^{i theta_j})^{m_j} beta^(j) in l^2, beta^(j) in l^{2 m_j + 2} for the weight prod (1 - cos(theta - theta_j))^{m_j}. Their Theorem 9.1 is the sufficiency for (0, pi; 2, 1) and real coefficients; it is not used below.

## 1. The algebraic core

Let k = (k_n), l = (l_n) be real, l_n > -1, and m = (m_n) complex, all finitely supported on Z. Put

 X_n = k_n - l_n - l_{n-2}, Y_n = l_n - l_{n-2}, Z_n = m_{n+1} - m_n, g(t) = 2( t - t^2/2 + t^3/3 - log(1+t) ),

 C_n = - k_n^3/3 - k_n (l_n^2 + l_{n-2}^2) - (4/3) l_n^3 - k_n(|m_n|^2 + |m_{n-1}|^2) - 2 Re(conj(m_n) m_{n+1}) l_n,

(1.1) **Q(k,l,m) = sum_n { X_n^2 + Y_n^2 + |Z_n|^2 + C_n + 2 g(l_n) }.**

**Lemma 1 (trace formula).** Let K be the bounded self-adjoint matrix on l^2(Z) with K_{n,n} = k_n, K_{n,n+1} = mu_n, K_{n,n+2} = 1 + l_n and K_{ij} = 0 for |i-j| > 2, where |mu_n| = |m_n| and Re(mu_n mu_{n+1}) = Re(conj(m_n) m_{n+1}) for all n; let K_0 be the matrix with k = l = m = 0. Then, with Psi(K) = -K^3/3 + K^2 + 2K,

 Q(k,l,m) = sum_n [ Psi(K)_{nn} - Psi(K_0)_{nn} ] - 4 sum_n log(1 + l_n)

(both sums are finite).

*Proof.* Sum over closed paths; all sums over n below are understood after subtraction of the (constant) terms belonging to K_0, and then they are finite and invariant under n -> n+1. sum K_{nn} = sum k_n. sum (K^2)_{nn} = sum { k_n^2 + 2|m_n|^2 + 2(1+l_n)^2 }. In sum (K^3)_{nn} = sum_{i,j,h} K_{ij}K_{jh}K_{hi} the terms with i = j = h give k_n^3; those with exactly two equal indices give 3 k_n [ |m_n|^2 + |m_{n-1}|^2 + (1+l_n)^2 + (1+l_{n-2})^2 ]; three different indices whose differences are at most 2 are n, n+1, n+2, and their six orders give 6 Re(mu_n mu_{n+1})(1+l_n). For K_0: Psi(K_0)_{nn} = 2. Now
 (1+l_n)^2 + (1+l_{n-2})^2 = 2 + 2(l_n + l_{n-2}) + l_n^2 + l_{n-2}^2 and 2(1+t)^2 - 2 - 4 log(1+t) = 4t^2 - (4/3)t^3 + 2g(t).
Hence the right side is sum { k_n^2 - 2k_n(l_n + l_{n-2}) + 4 l_n^2 + 2|m_n|^2 - 2Re(conj(m_n) m_{n+1}) + C_n + 2g(l_n) }. Finally sum 4 l_n^2 = sum { (l_n + l_{n-2})^2 + (l_n - l_{n-2})^2 } and sum { 2|m_n|^2 - 2Re(conj(m_n)m_{n+1}) } = sum |m_{n+1} - m_n|^2. QED

(The identity is also verified symbolically, `code_blind_B/exact_identities.py`.)

Write M = sum_n ( X_n^2 + Y_n^2 + |Z_n|^2 ).

**Lemma 2 (normal form of the cubic terms).** If |k_n|, |l_n|, |m_n| <= eta <= 1/2 for all n (an absolute bound on the size of the coefficients), then

 | Q - M + sum_n ( 8 l_n^3 + 6 l_n |m_n|^2 ) | <= C eta^{1/2} ( M + ||l||_3^3 + ||m||_3^3 ).

*Proof.* We have l_{n-2} = l_n - Y_n, k_n = 2 l_n + X_n - Y_n, m_{n+1} = m_n + Z_n, m_{n-1} = m_n - Z_{n-1}. After this substitution C_n is a homogeneous polynomial of degree 3 in l_n, m_n, X_n, Y_n, Z_n, Z_{n-1} (and conjugates). Its part without X, Y, Z is
 -(8/3) l_n^3 - 4 l_n^3 - (4/3) l_n^3 - 4 l_n|m_n|^2 - 2 l_n|m_n|^2 = -8 l_n^3 - 6 l_n |m_n|^2.
Every other monomial has a factor X, Y or Z. So with v_n = |X_n| + |Y_n| + |Z_n| + |Z_{n-1}| <= C eta,
 | C_n + 8 l_n^3 + 6 l_n|m_n|^2 | <= C v_n ( l_n^2 + |m_n|^2 + v_n^2 ).
By Cauchy-Schwarz sum v_n l_n^2 <= ||v||_2 ||l||_4^2 <= ||v||_2 eta^{1/2} ||l||_3^{3/2} <= eta^{1/2}( ||v||_2^2 + ||l||_3^3 ), the same holds for m, sum v_n^3 <= C eta ||v||_2^2, and ||v||_2^2 <= C M. For |t| <= 1/2, |g(t)| = 2|sum_{i>=4} (-t)^i / i| <= t^4, so sum |g(l_n)| <= eta ||l||_3^3. QED

**Lemma 3 (interpolation).** Let nu in {1,2}, let y be a finitely supported complex sequence, pi a real sequence with |pi_n| <= 2, constant outside a finite set, and mu_n = pi_n ( y_{n+nu} - y_n ). Then

 sum |mu_n|^3 <= C sum_n ( |y_n|^6 + |pi_{n+1} - pi_n|^6 + |mu_{n+1} - mu_n|^2 ).

*Proof.* Let phi(z) = |z| conj(z). Then phi(z) - phi(w) = |z| conj(z-w) + (|z|-|w|) conj(w), so |phi(z) - phi(w)| <= (|z|+|w|)|z-w|. Summation by parts gives
 sum |mu_n|^3 = sum phi(mu_n) pi_n (y_{n+nu} - y_n) = sum_n y_n [ phi(mu_{n-nu}) pi_{n-nu} - phi(mu_n) pi_n ],
and the bracket is at most 2(|mu_{n-nu}| + |mu_n|)|mu_{n-nu} - mu_n| + |pi_{n-nu} - pi_n||mu_n|^2. By Hoelder (1/6+1/3+1/2 = 1 and 1/6+1/6+2/3 = 1), with t = ||mu||_3, a = ||y||_6, b = ||(S-1)pi||_6, d = ||(S-1)mu||_2: t^3 <= 8 a d t + 2 a b t^2. So t^3 <= 64 (ad)^{3/2} or t^3 <= 64 (ab)^3, and (ad)^{3/2} <= a^6 + d^2, (ab)^3 <= a^6 + b^6. QED

**Corollary (one-sided form).** If y in l^6 and (S-1)^2 y in l^2 on n >= n_0, then (S-1)y in l^3. If y in l^6 and (S+1)^2 y in l^2, then (S+1)y in l^3.
*Proof.* Replace y by chi y, where chi = 1 on [n_0+1, N], chi = 0 outside [n_0+1, 2N], linear on [N, 2N]. Since y is bounded, the second differences of chi y differ from chi_{n+1}(S-1)^2 y by terms whose l^2 norm is bounded uniformly in N (finitely many terms near n_0, and near [N,2N] at most CN terms of size C/N). Apply Lemma 3 with pi = 1 and let N -> oo. For the second statement use (-1)^n y_n. QED

## 2. Jacobi matrices: the two-sided inequality

Let A = x^4. Then a = 4, Phi'(x) = x^5 - 2x^3 - 2x, and we take Phi(x) = x^6/6 - x^4/2 - x^2. For two-sided sequences p_n = 1 + P_n > 0, q_n with P, q finitely supported let J be the two-sided Jacobi matrix (J_{n-1,n} = p_n, J_{nn} = q_n) and

 F(p,q) = sum_{n in Z} { Phi(J)_{nn} - Phi(J_0)_{nn} - 4 log p_n }.

Put
 (2.1) l_n = p_{n+1}p_{n+2} - 1, k_n = 2 - p_n^2 - p_{n+1}^2 - q_n^2, m_n = (-1)^n p_{n+1}(q_n + q_{n+1}), 4 delta_n = (p_n - p_{n+1})^2 + q_n^2,
and let X, Y, Z, M be as in Section 1, G = sum delta_n^3.

**Lemma 4.** F(p,q) = (1/2) Q(k,l,m).
*Proof.* J^2 - 2 has the entries (J^2-2)_{nn} = -k_n, (J^2-2)_{n,n+1} = p_{n+1}(q_n+q_{n+1}) = (-1)^n m_n, (J^2-2)_{n,n+2} = p_{n+1}p_{n+2} = 1 + l_n. Let eps_n be the 4-periodic sequence +,+,-,-; then eps_n eps_{n+1} = (-1)^n, eps_n eps_{n+2} = -1. With D = diag(eps_n) the matrix K = -D(J^2-2)D has the diagonal k_n, K_{n,n+1} = -m_n, K_{n,n+2} = 1 + l_n, as in Lemma 1. Since Phi(x) = y^3/6 + y^2/2 - y - 8/3 for y = x^2 - 2, we get Phi(J)_{nn} = (1/2) Psi(K)_{nn} - 8/3. Finally 4 sum log p_n = 2 sum log(p_{n+1}p_{n+2}) = 2 sum log(1+l_n). Apply Lemma 1. QED

**Two exact relations.** Since k_n = -4 delta_n - 2 l_{n-1},
 X_n = -4 delta_n - ( l_{n-2} + 2 l_{n-1} + l_n ), Y_n = l_n - l_{n-2}.
Let a_n = (l_n + l_{n+1})/2, b_n = (l_n - l_{n+1})/2. Then 2(a_{n-1} + a_{n-2}) = -4 delta_n - X_n and 2(a_{n-1} - a_{n-2}) = Y_n, hence
 (2.2) **a_{n-1} = - delta_n + (Y_n - X_n)/4.**

**Proposition 1.** There are absolute constants eta_0 > 0, C such that for ||P||_oo, ||q||_oo <= eta_0

 (1/C)(M + G) <= F(p,q) <= C(M + G), and ||l||_3^3 + ||m||_3^3 <= C(M + G).

*Proof.* Let eta_0 <= 1/10, eta = max(|k_n|,|l_n|,|m_n|) <= 5 eta_0. *Step 1: ||m||_3, ||l||_3.* With y_n = (-1)^n q_n we have m_n = -p_{n+1}(y_{n+1} - y_n). As |q_n| <= 2 delta_n^{1/2} and |p_{n+1} - p_n| <= 2 delta_n^{1/2}, Lemma 3 (nu = 1) gives ||m||_3^3 <= C(G + M). Next b_n = (1/2) p_{n+2}( p_{n+1} - p_{n+3} ); with y_n = (-1)^n (p_{n+1} - p_{n+2}) this reads (-1)^n b_n = -(1/2) p_{n+2}( y_{n+1} - y_n ), because p_{n+1} - p_{n+3} = (p_{n+1}-p_{n+2}) + (p_{n+2}-p_{n+3}) = (-1)^n (y_n - y_{n+1}). The first differences of (-1)^n b_n have modulus |b_n + b_{n+1}| = |l_n - l_{n+2}|/2 = |Y_{n+2}|/2. So Lemma 3 gives ||b||_3^3 <= C(G+M). By (2.2), ||a||_3^3 <= C(G + ||X||_3^3 + ||Y||_3^3) <= C(G + M), and l_n = a_n + b_n.

*Step 2: the cubic term.* Average over n and n+1 and use l_n = a_n + b_n, l_{n+1} = a_n - b_n, m_{n+1} = m_n + Z_n:
 sum ( 8 l_n^3 + 6 l_n m_n^2 ) = sum { 4( l_n^3 + l_{n+1}^3 ) + 3( l_n m_n^2 + l_{n+1} m_{n+1}^2 ) } = sum { a_n ( 8a_n^2 + 24 b_n^2 + 6 m_n^2 ) + 3 l_{n+1} Z_n ( 2m_n + Z_n ) }.
By (2.2) a_n = -delta_{n+1} + h_n, |h_n| <= |X_{n+1}| + |Y_{n+1}|. Therefore
 - sum ( 8 l_n^3 + 6 l_n m_n^2 ) = sum delta_{n+1}( 8a_n^2 + 24b_n^2 + 6m_n^2 ) + R,
 |R| <= C sum |h_n|( a_n^2 + b_n^2 + m_n^2 ) + C sum |Z_n||l_{n+1}|( |m_n| + |Z_n| ) <= C eta^{1/2}( M + G ),
the last step exactly as in Lemma 2 together with Step 1. Since delta >= 0 and a_n^2 >= delta_{n+1}^2/2 - h_n^2, the main sum is >= 4 sum delta_{n+1}^3 - 8 sum delta_{n+1}h_n^2 >= 4G - C eta_0^2 M; and it is <= C(G + ||l||_3^3 + ||m||_3^3) <= C(M+G).

*Step 3.* By Lemmas 4 and 2 and Steps 1, 2: 2F = Q >= M + 4G - C eta_0^{1/2}(M+G) >= (M+G)/2 if eta_0 is small, and Q <= C(M+G). QED

Remark. delta_n is (gap length)^2/16 for the 2-periodic matrix with coefficients p_n, p_{n+1}, q_n, -q_n, and (2.2) says that the average of l_n over two neighbours is -delta_n up to an l^2 error: this is where the sign comes from.

## 3. Theorem A: (N2) and (N1)

**Theorem A.** Let A be a real polynomial, A >= 0 on R, whose only zero in [-2,2] is 0, of multiplicity 4, and let J be in the class JJ. Then Lambda_A(J) < oo if and only if
 (i) p_n - 1 in l^6 and q_n in l^6, (ii) q_{n-1} + 2q_n + q_{n+1} in l^2, (iii) p_n + 2p_{n+1} + p_{n+2} - 4 + q_n^2/2 in l^2.
For q = 0 and A = x^4 this is (N1), because (r2) then says p_n + 2p_{n+1} + p_{n+2} - 4 in l^2.

**Step 0: reduction to A = x^4.** Put h = log( sqrt(4-x^2)/(2 pi sigma'_ac) ). As log^+ t <= t, int h^- A sqrt(4-x^2) dx <= max_{[-2,2]} A . 2 pi int sigma'_ac dx < oo. So Lambda_A(J) < oo iff int h^+ A sqrt(4-x^2) dx < oo and sum_X F_A < oo. On [-2,2] the quotient A/x^4 lies between positive constants; near +-2 the functions F_A and F_{x^4} are both comparable with |x -+ 2|^{3/2}, and only finitely many points of the bounded set X lie outside a neighbourhood of {2,-2}. Hence Lambda_A(J) < oo iff Lambda_{x^4}(J) < oo.

**Step 1: truncation.** Suppose p_n -> 1, q_n -> 0 and choose n_0 >= 1 with |P_n|, |q_n| <= eta_0 for n >= n_0. For N > n_0 let (p^N, q^N) be the two-sided sequences equal to (p_n, q_n) for n_0 <= n < N and to (1,0) otherwise. Then
 (3.1) | Lambda_{x^4}(J(N)) - F(p^N, q^N) | <= C(J, n_0) for all N.
Indeed, by (10) of [NPVY] Lambda_{x^4}(J(N)) = sum_{n>=0} {Phi(J(N)) - Phi(J_0)}_{nn} - 4 sum_{1<=k<N} log p_k. The entry Phi(.)_{nn} is a fixed polynomial in the coefficients with indices at distance at most 3 from n. So the terms with n >= n_0 + 4 agree in both expressions, the terms of F with n < n_0 - 3 vanish, and the remaining boundedly many terms, as well as sum_{k<n_0} log p_k, are bounded by C(J,n_0).
Write M_N, G_N, l^N, ... for the quantities of Section 2 formed with (p^N,q^N), and X_n, Y_n, Z_n, delta_n, l_n, m_n (n >= n_0+2) for those formed with J.

**Step 2: Lambda_A(J) < oo iff (a) X, Y, Z in l^2 and delta in l^3.** *Only if:* Lambda_A(J) < oo forces sigma'_ac > 0 a.e. on [-2,2]; the essential spectrum is [-2,2]; so p_n -> 1, q_n -> 0 by [D]. By [NPVY] Lambda_{x^4}(J(N)) stays bounded (it converges to Lambda_{x^4}(J); it differs from a partial sum of the convergent series (11) by boundedly many terms near N, which tend to 0), by (3.1) F(p^N,q^N) stays bounded, and by Proposition 1 M_N + G_N + ||l^N||_3^3 + ||m^N||_3^3 <= C uniformly in N. For fixed n >= n_0+2 the terms do not depend on N once N > n+4. Let N -> oo: (a) holds, and moreover l, m in l^3. *If:* (a) gives q_n -> 0, p_n - p_{n+1} -> 0, by (2.2) a_n -> 0, and b_n = p_{n+2}(p_{n+1} - p_{n+3})/2 -> 0; so l_n -> 0 and p_n -> 1. Thus Step 1 applies, and M_N + G_N differs from the partial sums of the series in (a) by boundedly many bounded terms, so it is bounded; by Proposition 1 and (3.1) sup_N Lambda_{x^4}(J(N)) < oo, and Corollary 2.3 of [NPVY] gives Lambda_{x^4}(J) < oo.

**Step 3: (a) with l, m in l^3 implies (i)-(iii).** q_n^2 <= 4 delta_n gives q in l^6. From p_n^2 - 1 = l_{n-1} + p_n(p_n - p_{n+1}) and |p_n - p_{n+1}| <= 2 delta_n^{1/2} we get P in l^6. So (i) holds. Next
 (3.2) q_n + q_{n+1} = +- m_n/p_{n+1} in l^3, P_n + P_{n+1} = l_{n-1} - P_nP_{n+1} in l^3.
From the definition of m_n,
 (3.3) +-Z_n = ( q_n + 2q_{n+1} + q_{n+2} ) + P_{n+1}(q_n + q_{n+1}) + P_{n+2}(q_{n+1} + q_{n+2}),
and the last two products are in l^2 by (0.1): (ii). Put U_n = P_{n-1} + 2P_n + P_{n+1}. Then
 l_{n-2} + l_{n-1} = p_n(p_{n-1} + p_{n+1}) - 2 = (1+P_n)(2 - 2P_n + U_n) - 2 = U_n - 2P_n^2 + P_nU_n,
 4 delta_n = q_n^2 + ( 2P_n - (P_n + P_{n+1}) )^2,
and X_n + Y_n = -4 delta_n - 2(l_{n-2} + l_{n-1}). Therefore
 (3.4) **-(X_n + Y_n) = 2U_n + q_n^2 + R_n, R_n = 2P_nU_n - 4P_n(P_n + P_{n+1}) + (P_n + P_{n+1})^2.**
U_n = (P_{n-1}+P_n) + (P_n+P_{n+1}) is in l^3, so R in l^2 by (0.1), and U_n + q_n^2/2 in l^2. Since q_n^2 - q_{n-1}^2 = (q_n + q_{n-1})(q_n - q_{n-1}) in l^2, also U_n + q_{n-1}^2/2 in l^2, which is (iii). (So the index of q in (iii) is immaterial.)

**Step 4: (i)-(iii) imply (a).** By (i) p_n -> 1, q_n -> 0. By (i), (ii) and the Corollary of Lemma 3, q_n + q_{n+1} in l^3; hence q_n^2 - q_{n-1}^2 in l^2. Let P^_n = P_n + q_n^2/8; it is in l^6 and
 P^_{n-1} + 2P^_n + P^_{n+1} = ( U_n + q_{n-1}^2/2 ) + (1/8)[ 2(q_n^2 - q_{n-1}^2) + (q_{n+1}^2 - q_{n-1}^2) ] in l^2.
So P^_n + P^_{n+1} in l^3 by the Corollary, and P_n + P_{n+1} in l^3 because q^2 in l^3. Clearly delta in l^3. (3.3) gives Z in l^2. From the formula for l_{n-2} + l_{n-1},
 Y_n = (l_{n-1} + l_n) - (l_{n-2} + l_{n-1}) = (U_{n+1} - U_n) - 2(P_{n+1} - P_n)(P_{n+1} + P_n) + P_{n+1}U_{n+1} - P_nU_n;
here U_{n+1} - U_n = -(q_n^2 - q_{n-1}^2)/2 + (l^2 sequence) by (iii), so Y in l^2 by (0.1). Finally X_n = -Y_n - 2U_n - q_n^2 - R_n in l^2 by (3.4). QED

This proves Theorem A, hence (N2) and (N1). Nothing was assumed about the set X except membership in the class.

## 4. Theorem B: the circle, critical points 0 (multiplicity 2) and pi (multiplicity 1)

Let mu be a probability measure on the unit circle, w = density of mu_ac with respect to dtheta/2pi, alpha_n in D its Verblunsky coefficients (Phi_{n+1} = z Phi_n - conj(alpha_n) Phi_n^*), rho_n = (1-|alpha_n|^2)^{1/2}, and

 W(theta) = (1 - cos theta)^2 (1 + cos theta) = 1/2 - (1/4)cos theta - (1/2)cos 2theta + (1/4)cos 3theta.

**Theorem B.** For arbitrary complex Verblunsky coefficients the following are equivalent:
 (A) int W log w dtheta/2pi > -oo;
 (B) (Lukic's conditions) alpha = beta + gamma, (S-1)^2 beta in l^2, beta in l^6, (S+1)gamma in l^2, gamma in l^4;
 (C) alpha in l^6, (S-1)alpha in l^4, (S-1)^2(S+1)alpha in l^2.
In particular (N3) holds, without the assumption that the alpha_n are real.

**(B) iff (C).** If (B) holds, then alpha in l^6 and (S-1)^2(S+1)alpha in l^2 are clear, and (S-1)beta in l^3 by the Corollary of Lemma 3, (S-1)gamma in l^4. If (C) holds, use 4 = (1-z)^2 + (1+z)(3-z): put beta = (1/4)(S+1)(3-S)alpha, gamma = (1/4)(S-1)^2 alpha. Then beta in l^6, (S-1)^2 beta = (1/4)(3-S)(S-1)^2(S+1)alpha in l^2, gamma in l^4, (S+1)gamma in l^2.

**4.1. Two-sided inequality.** For a finitely supported complex sequence alpha on Z, |alpha_j| < 1, put
 k_j = -2Re( conj(alpha_j) alpha_{j-1} ), l_j = rho_j rho_{j+1} - 1, d_j = alpha_{j+1} - alpha_{j-1}, m_j = rho_j d_j, Q(alpha) = Q(k,l,m).
By the arithmetic-geometric mean inequality rho_j rho_{j+1} <= 1 - (|alpha_j|^2 + |alpha_{j+1}|^2)/2, so
 (4.1) (|alpha_j|^2 + |alpha_{j+1}|^2)/2 <= -l_j <= |alpha_j|^2 + |alpha_{j+1}|^2. **In particular l_j <= 0 for all j.**

**Proposition 2.** If ||alpha||_oo <= eta_0 (absolute), then (1/C)( M + ||alpha||_6^6 ) <= Q(alpha) <= C( M + ||alpha||_6^6 ) and ||m||_3^3 <= C( M + ||alpha||_6^6 ).
*Proof.* By (4.1) ||l||_3^3 and ||alpha||_6^6 are comparable. Lemma 3 with nu = 2, y_j = alpha_{j-1}, pi_j = rho_j and |rho_{j+1} - rho_j| <= |alpha_j|^2 + |alpha_{j+1}|^2 gives the bound for ||m||_3^3. As l_j <= 0, -sum( 8 l_j^3 + 6 l_j |m_j|^2 ) >= 8 ||l||_3^3, and it is <= C(||l||_3^3 + ||m||_3^3). Now use Lemma 2; all k, l, m are O(eta_0). QED

**4.2. Spectral meaning of Q(alpha).** Let E = LM be the two-sided CMV matrix with coefficients alpha: Theta_j = [[conj(alpha_j), rho_j],[rho_j, -alpha_j]] acts on span(e_j, e_{j+1}), L is the direct sum over even j and M over odd j. E is unitary, and a direct multiplication gives for K = E + E^*:
 K_{jj} = k_j, K_{j,j+2} = rho_j rho_{j+1} = 1 + l_j, K_{j,j+1} = conj(m_j) for j even and = m_j for j odd.
So K is as in Lemma 1. Because E is unitary, -K^3/3 + K^2 + 2K = (E + E^*) + (E^2 + E^{*2}) - (E^3 + E^{*3})/3 + 2, and so
 (4.2) Q(alpha) = 2 Re sum_j ( E + E^2 - E^3/3 )_{jj} - 4 sum_j log rho_j^2.

Now let mu be as in the theorem, |alpha_n| < 1 for all n, and let w^[N] = prod_{j<N} rho_j^2 / |Phi_N^*|^2 be the density of the measure with coefficients alpha_0, ..., alpha_{N-1}, 0, 0, ....

**Lemma 5.** For n_0 <= N let alpha^{N} be the two-sided sequence equal to alpha_j for n_0 <= j < N and 0 otherwise. Then | -8 int W log w^[N] dtheta/2pi - Q(alpha^{N}) | <= C(n_0, alpha_0, ..., alpha_{n_0}) for all N.
*Proof.* Let C_N be the upper left N x N block of the one-sided CMV matrix. Its characteristic polynomial is Phi_N: the CMV basis vectors chi_0, ..., chi_{N-1} span z^{-s} times the space Pol_N of polynomials of degree < N for some s, so C_N is unitarily equivalent to the compression T of multiplication by z to Pol_N in L^2(mu); T^i 1 = z^i for i < N, so 1 is a cyclic vector, and Phi_N(T)1 is the projection of Phi_N to Pol_N, which is 0; hence Phi_N(T) = 0 and Phi_N is the minimal and the characteristic polynomial of T. Its zeros lie in D. Hence on |z| = 1 we have |Phi_N^*(z)| = |det(1 - conj(z) C_N)| and
 log w^[N] = sum_{j<N} log rho_j^2 + 2 Re sum_{r>=1} conj(z)^r tr(C_N^r)/r,
so int cos(r theta) log w^[N] dtheta/2pi = Re tr(C_N^r)/r and
 -8 int W log w^[N] dtheta/2pi = -4 sum_{j<N} log rho_j^2 + 2 Re tr( C_N + C_N^2 - C_N^3/3 ).
Compare with (4.2) for alpha^{N}: the diagonal entries of the r-th power, r <= 3, depend on matrix entries at distance at most 6; they agree for n_0 + 10 <= j <= N - 10, vanish in (4.2) for j outside [n_0 - 10, N + 10], and there are boundedly many others (their number depends on n_0 only), all of modulus <= 1. QED

**Lemma 6 (truncation on the spectral side).** int W log w dtheta/2pi <= int W log w^[N] dtheta/2pi + max W for every N (for every bounded weight W >= 0).
*Proof.* Let f be the Schur function of mu, f_0 = f, f_n = (alpha_n + z f_{n+1})/(1 + conj(alpha_n) z f_{n+1}). A.e. on the circle w = (1-|f|^2)/|1 - zf|^2. Put D_n = Phi_n^* - z f_n Phi_n; D_0 = 1 - zf. From the recursions for Phi_n, Phi_n^* one gets D_n (1 + conj(alpha_n) z f_{n+1}) = D_{n+1}, and 1 - |f_n|^2 = rho_n^2 (1 - |f_{n+1}|^2)/|1 + conj(alpha_n) z f_{n+1}|^2. By induction
 w = prod_{j<N} rho_j^2 (1 - |f_N|^2)/|Phi_N^* - z f_N Phi_N|^2 = w^[N] . u_N, u_N = (1 - |b_N f_N|^2)/|1 - z b_N f_N|^2, b_N = Phi_N/Phi_N^*,
where |b_N| = 1 on the circle and |b_N| <= 1 in D. So u_N is the boundary value of the positive harmonic function Re (1 + z b_N f_N)/(1 - z b_N f_N), which is 1 at z = 0; therefore int u_N dtheta/2pi <= 1 and int W log u_N <= int W u_N <= max W. QED

**4.3. (A) implies (C).** By (A) w > 0 a.e., so alpha_n -> 0 by [R]. Choose n_0 with |alpha_n| <= eta_0 for n >= n_0. By Lemmas 6 and 5 and Proposition 2, M + ||alpha||_6^6 + ||m||_3^3 for alpha^{N} is bounded uniformly in N. Let N -> oo: on j >= n_0 + 3 we have alpha in l^6, X, Y, Z in l^2, m in l^3. Hence d_j = m_j/rho_j in l^3 and
 d_{j+1} - d_j = Z_j + (1 - rho_{j+1})d_{j+1} - (1 - rho_j)d_j in l^2, since 1 - rho_j <= |alpha_j|^2 in l^3;
and d_{j+1} - d_j = ((S-1)^2(S+1)alpha)_{j-1}. By (4.1) and |alpha_{j+1}|^2 >= |alpha_{j-1}|^2 - 2|alpha_{j-1}d_j|, |alpha_{j-2}|^2 >= |alpha_j|^2 - 2|alpha_j d_{j-1}|,
 (4.3) X_j = -2Re( conj(alpha_j)alpha_{j-1} ) - l_j - l_{j-2} >= |alpha_j - alpha_{j-1}|^2 - |alpha_{j-1}d_j| - |alpha_j d_{j-1}|.
The last two terms are in l^2 by (0.1), so |alpha_j - alpha_{j-1}|^2 in l^2, i.e. (S-1)alpha in l^4. This is (C). In particular (N3) is proved.

**4.4. (C) implies (A)** (for real alpha: Breuer-Simon-Zeitouni, Theorem 9.1). (S+1)alpha in l^6 and (S-1)^2(S+1)alpha in l^2 give d in l^3 (Corollary of Lemma 3). Then Z_j = (d_{j+1} - d_j) - (1-rho_{j+1})d_{j+1} + (1-rho_j)d_j in l^2; |Y_j| <= |rho_j - rho_{j-2}| + |rho_{j+1} - rho_{j-1}| <= C( |alpha_j| + |alpha_{j-2}| )|d_{j-1}| + C( |alpha_{j+1}| + |alpha_{j-1}| )|d_j| in l^2 for large j; and -l_j = (|alpha_j|^2 + |alpha_{j+1}|^2)/2 + O(|alpha_j|^4 + |alpha_{j+1}|^4), |alpha_{j+1}|^2 = |alpha_{j-1}|^2 + 2Re conj(alpha_{j-1})d_j + |d_j|^2, |alpha_{j-2}|^2 = |alpha_j|^2 - 2Re conj(alpha_j)d_{j-1} + |d_{j-1}|^2 give X_j = |alpha_j - alpha_{j-1}|^2 + (l^2 sequence) in l^2. So M and ||alpha||_6 for alpha^{N} are bounded uniformly in N, by Proposition 2 and Lemma 5 inf_N int W log w^[N] > -oo, and Lemma 2.2 of [NPVY] (the measures converge weakly to mu) gives (A). QED

## 5. Attempts to refute (N2); leading terms; the constant 1/2 and the exponent 6

**5.1. Exact leading terms, slowly varying case** (`code_blind_B/leading_terms.py`, formal jets over Q, parity average, reduction modulo total derivatives by the variational derivative). Let t = eps n and
 q_n = (-1)^n eps s(t) + eps^3 v(t), p_n - 1 = (-1)^n eps r(t) - c eps^2 s(t)^2 + eps^3 u(t).
Modulo total derivatives the density of F(p,q) vanishes in the orders eps^1, eps^2, eps^3; in the order eps^4 it is (8c-1)^2 s^4/2; for c = 1/8 it vanishes in the order eps^5, and in the order eps^6 it is, with z = 2r + is,
 (5.1) |z''|^2/2 + |z|^2|z'|^2 + Re( conj(z)^2 z'^2 )/4 + |z|^6/16 + (8u - s s')^2/2 + (4v + 2 r s')^2/2.
This is coercive: |z|^2|z'|^2 dominates the fourth-order term of indefinite sign. (Up to scaling, the part with z is the conserved functional |z''|^2 + ... + 2|z|^6 of the defocusing cubic Schroedinger equation.) A nonzero s^4 term for c different from 1/8 is the reason for the quadratic correction: c = 1/8 means p_n + 2p_{n+1} + p_{n+2} - 4 = -q_n^2/2 to leading order. For the circle, alpha_j = eps B(t) + (-1)^j eps^{3/2} G(t), the density of Q(alpha) is 16|G'|^2 eps^5 + eps^6 { 4( |B''|^2 + 8|B|^2|B'|^2 + 2Re( conj(B)^2 B'^2 ) + 2|B|^6 ) + 16|G|^4 }.

**5.2. The constant 1/2 is the only one.** Let q_n = (-1)^n n^{-kappa} with 1/6 < kappa <= 1/4 and p_n = 1 - (c/4) q_n^2 for large n. Then P, q in l^6, (ii) holds, and p_n + 2p_{n+1} + p_{n+2} - 4 = -c q_n^2 + O(n^{-2kappa-1}), so p_n + 2p_{n+1} + p_{n+2} - 4 + c q_n^2 in l^2, while q^2 is not in l^2. By Theorem A Lambda_A(J) < oo iff c = 1/2. In particular for p = 1 (c = 0; discrete Schroedinger operators) Lambda_A(J) < oo iff q in l^4 and q_{n-1} + 2q_n + q_{n+1} in l^2; so the literal form "(r2) and dJ in l^6" is false when q is not 0, already for A = x^4.

**5.3. The exponent 6 is the only one.** q = 0, p_n = 1 + (-1)^n n^{-kappa} for large n satisfies (ii), (iii) for every kappa > 0, and Lambda_A(J) < oo iff kappa > 1/6. None of the conditions in (i) can be dropped: take p_n - 1 = (-1)^n n^{-1/10}, q = 0, respectively q_n = (-1)^n n^{-1/10}, p_n = 1 - q_n^2/8 (then (iii) holds up to O(n^{-6/5}), an l^2 error).

**5.4. Numerical attempts** (evidence only; `refute_search.py`, `spectral_side.py`). (a) The sum rule was compared with the spectral side (quadrature and bound states) for random finite-rank perturbations with 0 to 3 eigenvalues outside [-2,2]: largest difference 1.2e-11. For the circle with random complex coefficients, n up to 320, the difference between -8 int W log w and Q stays bounded while Q grows. (b) Local optimisation of F(p,q)/{ sum P^6 + q^6 + (q_{n-1}+2q_n+q_{n+1})^2 + (P_n+2P_{n+1}+P_{n+2}+q_n^2/2)^2 } over finitely supported sequences: see the table in Section 7; no sign of degeneration. (c) Truncations of the examples of 5.2: for kappa = 1/5 the functional stays bounded for c = 0.5 and grows for c = 0, 0.4, 0.6 with the predicted rate (2c-1)^2/2 sum q_n^4.

## 6. Remarks

1. (N1) and (N2) do not assume anything about the eigenvalues outside [-2,2]; they enter only through [NPVY].
2. The conditions of (N2) are equivalent to: q_n and p_{n+1} - p_n in l^6 and X, Y, Z in l^2, which is what comes out of the proof first.
3. Theorem B covers by rotation any two antipodal critical points with multiplicities 2 and 1. Nothing is claimed for other pairs of points or other multiplicities.
4. Why (N2) has a correction term and (N3) has none (heuristics, not used). In (N2) the product of two critical modes (each in l^6) is only in l^3, and it sits at the non-critical frequency 0, where l^2 is required. On the circle the functional is even in alpha, so the first possible corrections are products of three components; for multiplicities at most 2 they are in l^6 . l^6 . l^6, contained in l^2, and may be ignored. For multiplicity 3 the components are only in l^8 and three-fold products need not be in l^2; this is exactly the range of exponents (1/8, 1/6] in the counterexample of J. Yan to the general form of Lukic's conjecture (Section 7).
5. The weights in (N2) and (N3) are the same after the substitution kappa = x^2 - 2 and kappa = 2 cos theta: x^4 sqrt(4-x^2) dx = (1/2)(2 + kappa) sqrt(4-kappa^2) dkappa, and W dtheta is proportional to (2 - kappa) sqrt(4-kappa^2) dkappa. This is why one lemma serves both.

## 7. Tables, files, literature

**Table (local optimisation, evidence only).** R = F(p,q)/N2 with N2 the sum in 5.4(b), and R' = Q(alpha)/sum( |alpha|^6 + |(S-1)alpha|^4 + |(S-1)^2(S+1)alpha|^2 ) for complex alpha; extreme values found with 12 random starts.

| support, sup norm | min R | max R | min R' | max R' |
|---|---|---|---|---|
| 8, 0.2 | 0.394 | 2.78 | 0.880 | 1.83 |
| 16, 0.2 | 0.370 | 2.80 | 0.868 | 3.75 |
| 40, 0.2 | 0.369 | 4.91 | 0.865 | 8.63 |
| 40, 0.1 | 0.416 | 2.37 | 0.957 | 5.06 |
| 80, 0.1 | 0.397 | 5.15 | 0.956 | 8.67 |
| 120, 0.05 | 0.432 | 2.17 | 0.987 | 7.47 |

The random starts miss the worst case, long flat profiles, which were therefore tested separately. By (5.1) the ratio must tend to 1/16 = 0.0625 for q_n = (-1)^n delta (flat top, p corrected) and to 4 for p_n - 1 = (-1)^n delta. Computed for delta = 0.05 and length 200000: 0.06251 and 4.0012. Optimisation started from flat profiles (delta = 0.3, supports 60, 120, 200) gave the minima 0.0812, 0.0665, 0.0641, i.e. nothing below 1/16. For the circle the same test gives the ratios 8.002 (slowly varying) and 0.9990 (alternating), limits 8 and 1.

**Files** (`code_blind_B/`): `exact_identities.py` (Lemmas 1 and 4, (2.2), (3.3), (3.4), the formulas of Step 4, the entries of E + E^*, the expansion behind (4.3); symbolic, exact), `leading_terms.py` (Section 5.1, exact), `spectral_side.py`, `refute_search.py` (numerical, evidence only), `outputs.txt` (their output).

**Literature** (searched 22 December 2026, 01:40-01:46 PT, after the proofs, Sections 1-5, had been written; Remarks 4 and 5 of Section 6 were added after the search, Remark 4 uses the paper of J. Yan; no search result came from a copy of this repository).
- (N1), (N2): **not found.** For interior zeros the known explicit results concern multiplicity 2: Laptev-Naboko-Safronov (Comm. Math. Phys. 241 (2003)) and [NPVY], Theorem 6.4 (A = U_n^2). For A = (4-x^2)^m Kupin (J. Funct. Anal. 227 (2005)) has sufficient conditions and states the necessary and sufficient ones as open. [NPVY], Theorem 1.4, and Gamboa-Nagel-Rouault (arXiv:2004.13566, polynomial potentials) give criteria in terms of the trace functional only.
- (N3): Lukic (arXiv:1210.6953), Theorem 1.3, has the equivalence under the additional assumption (S^2-1)alpha in l^2, alpha in l^6. Breuer-Simon-Zeitouni, Theorem 9.1: sufficiency for real alpha. **Necessity without extra assumptions, and the complex case, were not found in a valid form.** A proof of the general conjecture was announced in D. Piao, arXiv:2601.12332 (January 2026); the arXiv record of version 2 states that the proofs of Theorem 3.9 and Lemma 4.1 are incorrect, and indeed its Lemma 4.14 (beta bounded and (S - e^{-i theta})^m beta in l^2 imply beta in l^{2m+2}), on which the necessity part rests, fails for beta = 1, theta = 0. The general conjecture is false: J. Yan, arXiv:2607.26419 (July 2026), gives alpha satisfying Lukic's conditions for the angles 0, pi/2 with multiplicities (3,3) and with divergent integral; this does not concern multiplicities (2,1). For one critical point necessity is claimed in D. Piao, arXiv:2604.23032 (m <= 3) and arXiv:2605.06722 (all m); these proofs were not checked here.
- So Theorem B, if confirmed by the audit, settles the case (2,1) at antipodal points completely, for complex coefficients.
