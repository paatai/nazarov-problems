Curated by Paata Ivanisvili

# N129, line M: the constant 4 for all measurable sets and all lists with o(n) different frequencies

Status: complete proofs of Theorems W, M1, M2, M3, M4, M5, M6, M7 (not audited). (T4) for ALL lists is NOT proved; what is missing is said in the last section.
Theorem M6 (lists inside one progression with a large step) is independent of everything else and elementary (Section 9B).
The exact inequality behind everything (Theorem W) uses two published theorems on Wronskians of quasi-exponentials (quoted in Section 2).

Notation. I is a bounded interval, E in I measurable, |E| > 0, delta = |E|/|I|. A *sum with k different frequencies and nu terms* is
q(x) = sum_{j=1}^k P_j(x) e^{i mu_j x}, mu_1,...,mu_k different real numbers, P_j != 0 complex polynomials, nu = sum_j (1 + deg P_j).
S = max mu_j - min mu_j (spread). For a list Lambda of n real numbers (repetitions allowed), H_Lambda is the span of x^r e^{i lambda x}, 0 <= r < multiplicity of lambda.
So q in H_Lambda has at most k different frequencies and nu <= n terms, if Lambda has k different elements. C, C_1, ... are absolute constants.
Delta(x) = prod_{i<j}(x_j - x_i); Wr = Wronski determinant.

## 1. Statements

**Theorem W (exact, every k).** Let mu_1..mu_k be different real numbers, P_j != 0 polynomials, V = span{P_j(z) e^{i mu_j z}}, d = sum deg P_j. Then the Wronskian of a basis of V is
c e^{i(mu_1+...+mu_k)z} prod_{s=1}^d (z - t_s), c != 0, t_s in C. Let f_1..f_k be a basis of V with c = 1. Then for all REAL x_1,...,x_k

  |det( f_i(x_j) )_{i,j=1..k}| <= |Delta(x)| / (0! 1! ... (k-1)!) * prod_{s=1}^d max_{1<=l<=k} |x_l - t_s|.                          (W)

(The numbers t_s are arbitrary complex numbers. For k = 1 there is equality. (W) is sharp for every k: V = polynomials of degree < k.)

**Theorem M1.** Let q have k different frequencies, nu terms and spread S, |I| = 1, delta = |E|. For 0 < eta < 1, 0 < rho <= 1/4, k >= 2:
  sup_I|q| <= (4/((1-eta)delta))^{nu-k} * exp( C_1 (S+nu) rho log(e/rho)/(eta delta) ) * ( e(S+4nu)/((k-1)rho) )^{k-1} * sup_E|q|.
For k = 1 sup_I|q| <= (4/delta)^{nu-1} sup_E|q|.

**Theorem M2 ((T4) for k = o(n)).** Let Lambda be a list of n real numbers with at most k different elements, 1 <= k <= n/16, spread at most s n/|I|, delta = |E|/|I|. Then for all q in H_Lambda
  sup_I|q| <= (4|I|/|E|)^{n-1} exp{ 3 sqrt(kn) + 3k log( C_2 (s+4) n/(k delta) ) } sup_E|q|.
So (T4) holds, uniformly in E and in the frequencies, as soon as k = o(n), k log(2+s) = o(n), k log(1/delta) = o(n). Example: every frequency has multiplicity
>= M(n), M(n) -> infinity, s bounded; k clusters of any sizes at any mutual distances e^{o(n/k)} n/|I|.

**Theorem M3 (no condition on the spread).** For every k, delta_0 in (0,1), eps > 0 there is n_0 such that for all n >= n_0, all lists of n real numbers with at most k different
elements, all E with |E| >= delta_0|I| and all q in H_Lambda: sup_I|q| <= (4|I|/|E|)^{n-1} e^{eps n} sup_E|q|. More precisely the last factor may be replaced by
exp{ eps n + C(k^2 log n + k^3 log(C/(eps delta_0))) }, so k = o(n^{1/3}) is allowed.

**Theorem M4 (atomic limits).** Let s_0, delta_0, eps be given. There is kappa_0 = kappa_0(s_0,delta_0,eps) > 0, and for every K there are kappa_1 > 0 and n_0 (depending on K, s_0, delta_0,
eps) such that the following holds for n >= n_0. Let Lambda be a list of n real numbers with spread <= s_0 n/|I|, and suppose that K intervals of length <= kappa_1 n/|I| contain all but at
most kappa_0 n of the numbers. Then for |E| >= delta_0|I| and q in H_Lambda: sup_I|q| <= (4|I|/|E|)^{n-1} e^{eps n} sup_E|q|.
So (T4) holds for every sequence of lists Lambda_n with bounded normalised spread for which every weak limit of the measures (1/n) sum_{lambda in Lambda_n} delta_{lambda|I|/n} is purely
atomic. (Given a limit measure choose K atoms that carry the mass > 1 - kappa_0/2 and then n large.) Nothing is assumed about the fine structure inside the groups (resonances, gaps), nor
about the kappa_0 n exceptional frequencies.

**Theorem M5 (room; exact constant 4).** For all s_0 > 0 and delta_0 in (0,1) there are kappa_* > 0, c > 0 and n_0 such that for n >= n_0, every list Lambda of n real numbers with spread <= s_0 n/|I| and at most
kappa_* n different elements, every E with |E| >= delta_0|I| and q in H_Lambda:  sup_I|q| <= e^{-cn} (4|I|/|E|)^{n-1} sup_E|q|.
So for such lists the inequality holds with the constant 4 and without any loss. A sequence of lists that violates it for ratios >= delta_0 must have more than kappa_* n different frequencies.

**Theorem M6 (subsets of a progression with a large step; no loss).** Let D > 0, c_0 real, m_1 < ... < m_n ARBITRARY integers, p(x) = sum_{j=1}^n a_j e^{i(c_0+Dm_j)x}, E in I measurable, |E| > 0.
(a) If D|I| >= 2.8, then  sup_R|p| <= (4|I|/|E|)^{n-1} exp( (1/|E|) int_E log|p|dx ) <= (4|I|/|E|)^{n-1} sup_E|p|.  If D|I| >= pi, 4 may be replaced by 4e^{-0.11} < 3.6.
(b) For all s_0 > 0, delta_0 in (0,1) there are kappa_* > 0, n_0: if n >= n_0, Lambda is a list of n real numbers with spread <= s_0n/|I|, and all but at most kappa_*n elements of Lambda are different elements of a progression
c_0+DZ, D|I| >= pi (c_0, D may depend on Lambda), then for |E| >= delta_0|I|, q in H_Lambda: sup_I|q| <= e^{-n/20}(4|I|/|E|)^{n-1}sup_E|q|.
(c) (Circle.) If D|I| = 2 pi, then sup_R|p| <= (2|I|/|E|)^{n-1} exp( (1/|E|) int_E log|p|dx ). (Equality for |E| = |I|, p = (1+e^{iDx})^{n-1}.)
The frequencies may have gaps of any size and any limit distribution of density <= 1/D; the spread is not restricted in (a) and (c).

**Theorem M7 (adding frequencies).** Let the list Lambda be the union of the lists Lambda_1 and Lambda_2, n = |Lambda|, m = |Lambda_2| >= 1, S = spread of Lambda, |I| = 1, delta = |E|, 0 < eta < 1, 0 < rho <= 1/4, G >= 1. Suppose that
sup_I|g| <= G sup_F|g| for all g in H_{Lambda_1} and all measurable F in E with |F| >= (1-eta)delta. Then for all q in H_Lambda
  sup_I|q| <= (m+1) G ( e(S/(2m)+1/rho) )^m exp( C_1(S+n)rho log(e/rho)/(eta delta) ) sup_E|q|.
(So every inequality of type (T4) is stable under o(n) additional arbitrary frequencies, for bounded normalised spread. Compare Theorem L+ of line P and Lemma 2 of constructor_C3.md.)

**Proposition P (pointwise form).** Let q be a sum with k different frequencies, nu terms and spread S, and let t_1..t_d be the numbers of Theorem W, d = nu - k. There is a constant c in R
(the midpoint of the frequencies) such that for all real a != b, |a-b| <= 1, a not in {t_s}, 0 < rho <= 1, k >= 2:
  |q(b)| <= max_{|z-a|<=rho}|e^{-icz}q(z)| * ( e(S+4nu)/((k-1)rho) )^{k-1} * prod_{s=1}^d max( 1, |b-t_s|/|a-t_s| ).
So on the exponential scale q is never smaller at a than a polynomial with the zeros t_s which are nearer to a than to b. This replaces the closing of the gaps of E and the sign of the second
variation (Section 9).

## 2. Theorem W: the quoted theorems

We use the following notation of [KMT] with N = k, n = d, u = z. Let h in M_k(C) have the eigenvalues h_1..h_k; for a function F(h) with values in End((C^k)^{tensor d}) put
(d_s F)(h) = sum_{i,j} (d/de)|_{e=0} F(h + e E_{ji}) * E_{ij}^{(s)}, the matrix unit E_{ij} acting in the s-th tensor factor. For a partition lambda with at most k parts let
s_lambda(h) be the Schur polynomial of the eigenvalues of h and

  T_lambda(u) = (u + z_1 + d_1) ... (u + z_d + d_d) s_lambda(h)   in End((C^k)^{tensor d})      (T_lambda(u) = s_lambda(h) for d = 0).

For a k-dimensional space V = span(f_1..f_k) of entire functions let Delta_lambda(V(t)) = det( f_j^{(m_l)}(t) )_{l,j}, m_l = lambda_{k+1-l} + l - 1 (l = 1..k), be its Pluecker
coordinates at t. In particular Delta_0(V(t)) = Wr(f_1..f_k)(t).

**[MTV]** (E. Mukhin, V. Tarasov, A. Varchenko, *Spaces of quasi-exponentials and representations of gl_N*, J. Phys. A 41 (2008) 194017, Theorem 7.1; quoted as Theorem 2.5 in [KMT].) For
h_1..h_k, z_1..z_d in C there is a commutative algebra B_h(z_1..z_d) in End((C^k)^{tensor d}) such that every space V of quasi-exponentials with exponents h_1..h_k and Wronskian
e^{(h_1+...+h_k)u} prod(u+z_s) is the space V_E attached to some eigenspace E != 0 of B_h(z_1..z_d).
**[KMT]** (S. N. Karp, E. Mukhin, V. Tarasov, *Positivity and universal Pluecker coordinates for spaces of quasi-exponentials*, Int. Math. Res. Not. IMRN 2025, no. 15, rnaf235; arXiv:2405.20229v2,
Theorem 4.1.) Fix t in C, let E be an eigenspace of B_h(z_1..z_d) and V_E as above. Then all T_lambda(t) act on E as scalars T_{lambda,E}(t), and the vector (T_{lambda,E}(t))_lambda is equal
to (Delta_lambda(V_E(t)))_lambda up to a common factor.

We apply this with h_j = i mu_j and z_s = -t_s.

**(2.1) The Harish-Chandra-Itzykson-Zuber series.** For h in M_k(C), y in C^k, Y = diag(y), dU = Haar probability measure on U(k):
  int_{U(k)} e^{tr(hUYU*)} dU = sum_lambda ( prod_{j<k} j! / prod_{l=1}^k m_l(lambda)! ) s_lambda(h) s_lambda(y),     m_l(lambda) = lambda_{k+1-l}+l-1.
(Classical. By Frobenius' formula e^{tr A} = sum_lambda (f^lambda/|lambda|!) s_lambda(A); by Schur's lemma int s_lambda(hUYU*)dU = s_lambda(h)s_lambda(y)/s_lambda(1^k); and f^lambda/|lambda|! =
prod_{i<j}(m_j-m_i)/prod m_l!, s_lambda(1^k) = prod_{i<j}(m_j-m_i)/prod_{j<k} j!.) The series converges with all derivatives, locally uniformly in h and y.

**(2.2)** For A in M_k(C) and F(h) = e^{tr(hA)}B, B an operator that acts as the identity in the s-th factor: d_sF = A^{(s)}e^{tr(hA)}B, because (d/de) tr((h+eE_{ji})A) = A_{ij}. So
(u+z_1+d_1)...(u+z_d+d_d) e^{tr(hA)} = e^{tr(hA)} tensor_{s=1}^d (u+z_s+A).

## 3. Proof of Theorem W

*The Wronskian.* (P_j e^{i mu_j z})^{(r)} = e^{i mu_j z}(D+i mu_j)^r P_j, and (D+i mu_j)^r P_j = (i mu_j)^r P_j + (lower degree). So Wr(P_1e^{i mu_1z},..,P_ke^{i mu_kz}) = e^{i sum mu_j z}w(z), w a
polynomial whose coefficient of z^d is prod lead(P_j) * prod_{i<j}(i mu_j - i mu_i) != 0. So dim V = k, deg w = d.

Let M = diag(mu_1..mu_k), h = iM, z_s = -t_s. For a k x k matrix X put

  C(X) = int_{U(k)} e^{i tr(M U X U*)} tensor_{s=1}^d ( U X U* - t_s I ) dU   in End((C^k)^{tensor d}).

**Proposition 3.1.** There is a unit vector v in (C^k)^{tensor d} (depending on V only) such that for all x in R^k
  det( f_i(x_j) ) v = ( Delta(x)/prod_{j<k} j! ) C(diag(x)) v.                                           (3.1)

Proof. By [MTV] V = V_E for some eigenspace E; let v be a unit vector of E. Fix t in C different from all t_s. By [KMT] T_lambda(t)v = gamma Delta_lambda(V(t))v for all lambda, gamma independent of
lambda. For lambda = 0: T_0(t) = prod(t-t_s) and Delta_0(V(t)) = e^{i sum mu_j t}prod(t-t_s), so gamma = e^{-i sum mu_j t}. Let y_j = x_j - t. Taylor's formula f_i(x_j) = sum_m
f_i^{(m)}(t)y_j^m/m!, the Cauchy-Binet formula and det(y_j^{m_l})_{j,l} = s_lambda(y)Delta(y) (m_l = lambda_{k+1-l}+l-1) give
  det(f_i(x_j)) = Delta(x) sum_lambda s_lambda(y) Delta_lambda(V(t)) / prod_l m_l(lambda)!.
Apply this to v and use the definition of T_lambda, (2.1), termwise differentiation, and (2.2) with A = UYU*, Y = diag(x) - tI:
  det(f_i(x_j))v = Delta(x)e^{i sum mu_j t} (t+z_1+d_1)...(t+z_d+d_d) (1/prod j!) int e^{tr(hUYU*)}dU v
  = (Delta(x)/prod j!) int e^{i sum mu_j t} e^{i tr(MUYU*)} tensor_s( t - t_s + UYU* ) dU v,
and t + UYU* = U diag(x) U*, i sum mu_j t + i tr(MUYU*) = i tr(MU diag(x) U*). QED

*End of the proof of Theorem W.* For real x the matrix A = U diag(x)U* is self-adjoint with eigenvalues x_1..x_k. So tr(MA) is real, |e^{i tr(MA)}| = 1, and A - t_sI is normal with norm
max_l|x_l-t_s|. Hence ||C(diag(x))|| <= prod_s max_l|x_l-t_s| in the usual Hilbert space norm of (C^k)^{tensor d}, and (3.1) gives (W). For k = 1 both sides are prod|x_1-t_s|. QED

(Formula (3.1) was checked numerically for k = 2, d = 2, 3: the left side is an eigenvalue of the matrix on the right with an error 1e-14, with the same eigenvector for different x; code_M/formula_check.py.
(W) itself: 30 000 random cases, k = 2,..,5, largest ratio 1.000000; code_M/theoremW_check.py.)

## 4. The transition from a to b

Let V, f_1..f_k, t_1..t_d be as in Theorem W, k >= 2, a != b real, beta = b - a. For 0 <= l <= k-1 let D_l be the determinant of the k x k matrix whose rows are
(f_1^{(j)}(a),..,f_k^{(j)}(a)), j = 0..k-1, with the row j = l replaced by (f_1(b),..,f_k(b)). Put m_s = max(|a-t_s|,|b-t_s|) (>= |beta|/2 > 0), mu_* = max_j|mu_j|,

  L = 2 mu_* + 2 sum_{s=1}^d 1/m_s + (k-1)/|beta|.

**Lemma 4.1.** l!(k-1-l)! |D_l| <= |beta|^{k-1} L^{k-1-l} prod_{s=1}^d m_s   (0 <= l <= k-1).

Proof. *Step 1 (a class function).* For Y in M_{k-1}(C) let X_Y = (aI_{k-1}+Y) + (b) (block diagonal, k x k). By (3.1), and by continuity where points coincide, C(X_Y)v = <C(X_Y)v,v>v for real
diagonal Y, hence for complex diagonal Y (both sides are entire in Y). Put Phi(Y) = det(beta I - Y)<C(X_Y)v,v>. Phi is entire on M_{k-1}(C), and Phi(WYW*) = Phi(Y) for W in U(k-1), because dU is
invariant under U -> U(W+1). So the homogeneous parts of Phi are polynomial invariants of conjugation and Phi(Y) = sum_lambda c_lambda s_lambda(Y) (lambda with at most k-1 parts).
For Y = diag(y), x = (a+y_1,..,a+y_{k-1},b) we have Delta(x) = Delta(y)det(beta I-Y), so by (3.1) det( f(a+y_1);..;f(a+y_{k-1});f(b) ) = Delta(y)Phi(diag y)/prod_{j<k}j!. The expansion of the left
side by Taylor's formula at a (as in Section 3) is Delta(y) sum_lambda s_lambda(y) B_lambda/prod_p m_p!, B_lambda = det( f^{(m_1)}(a);..;f^{(m_{k-1})}(a);f(b) ). Compare the coefficients for
lambda = (1^r), r = k-1-l: here {m_p} = {0..k-1} minus {l}, B_lambda = +-D_l, prod m_p! = prod_{j<k}j!/l!. So

  |c_{(1^r)}| = l! |D_l|,  r = k-1-l.                                                                (4.1)

*Step 2 (extraction of the coefficient).* Let E_{i,j} be the matrix units of M_{k-1}(C). For r <= k-1

  r! c_{(1^r)} = sum_{pi in S_r} sgn(pi) (d/d eps_1)...(d/d eps_r)|_{eps=0} Phi( sum_{i=1}^r eps_i E_{i,pi(i)} ).      (4.2)

Indeed only the part of degree r of Phi matters. For |lambda| = r, s_lambda(Y) = (1/r!) sum_sigma chi^lambda(sigma) p_sigma(Y), p_sigma(Y) = prod over the cycles of sigma of tr(Y^{length}). Its polarisation
at (Y_1..Y_r) is sum_sigma chi^lambda(sigma) prod_{cycles (i_1..i_q) of sigma} tr(Y_{i_1}...Y_{i_q}), and for Y_i = E_{i,pi(i)} the product of traces is 1 if sigma = pi and 0 otherwise. So the right side
of (4.2) is sum_lambda c_lambda sum_pi sgn(pi)chi^lambda(pi) = r! c_{(1^r)}. For r = 0 (4.2) says c_0 = Phi(0).

*Step 3 (estimate).* Fix U and let u_i = U(first k coordinates: e_i), i = 1..r; these are orthonormal vectors of C^k (e_i the standard basis; r <= k-1). With A = U X_0 U*, X_0 = aI + (b), we have
U X_Y U* = A + sum_i eps_i u_i u_{pi(i)}* for Y = sum eps_i E_{i,pi(i)}. The integrand of Phi is the product of
 (F0) det(beta I - Y) = sum_j (-1)^j beta^{k-1-j} e_j(Y), e_j(Y) = sum of the principal j x j minors;
 (F1) e^{i tr(MA)} prod_i exp( i eps_i u_{pi(i)}* M u_i );
 (F2) tensor_s ( A - t_s + sum_i eps_i u_i u_{pi(i)}* );
and <.v,v> is taken at the end. Apply (d/d eps_1)...(d/d eps_r) at eps = 0 by the product rule: sum over the ordered partitions [r] = R_0+R_1+R_2 (R_j = the indices whose derivative acts on (Fj)).
Let |R_0| = j, |R_1| = q, |R_2| = p, j+q+p = r. Sum over pi with sgn(pi), collecting first the pi with given images I_0 = pi(R_0), I_1 = pi(R_1), I_2 = pi(R_2): then pi is given by three bijections
pi_c: R_c -> I_c, and sgn(pi) = +-sgn(pi_0)sgn(pi_1)sgn(pi_2), where the sign +- depends on the sets only. So the sum is the product of three alternating sums.
 (F0): the coefficient of prod_{i in R_0} eps_i in e_j(Y) is sgn(pi_0) if I_0 = R_0 and 0 otherwise (Y is a weighted permutation matrix). So the alternating sum is (-1)^j j! beta^{k-1-j} if I_0 = R_0,
      and 0 otherwise.
 (F1): e^{i tr(MA)} i^q det( u_{i'}* M u_i )_{i in R_1, i' in I_1}; by Hadamard's inequality its modulus is <= prod_{i in R_1}|M u_i| <= mu_*^q.
 (F2): the derivative is the sum over injective maps sigma: R_2 -> [d] of tensor_{i in R_2}(u_iu_{pi(i)}*)^{(sigma(i))} tensor_{s not in sigma(R_2)}(A-t_s)^{(s)}. For a fixed image set T = sigma(R_2), the
      alternating sum over pi_2 and the sum over the bijections sigma: R_2 -> T give on the factors in T the operator |xi><eta| with xi = sum_sigma sgn(sigma) tensor_{s in T} u_{sigma^{-1}(s)}, eta =
      sum_tau sgn(tau) tensor_{s in T} u_{tau(s)} (tau = pi_2 sigma^{-1}: T -> I_2, sgn(pi_2) = sgn(tau)sgn(sigma)). The tensors in xi are orthonormal, so |xi|^2 = |eta|^2 = p!, and the norm is p!.
      As ||A-t_s|| = m_s, the total norm is <= p! sum_{|T|=p} prod_{s not in T} m_s <= (sum_s 1/m_s)^p prod_s m_s.
The number of the choices (R_0,R_1,R_2,I_1) with I_0 = R_0 is r!/(j!q!p!) * (r-j)!/(q!p!). With x = mu_*, y = sum_s 1/m_s we get
  r!|c_{(1^r)}| <= |beta|^{k-1} prod m_s * sum_{j=0}^r (r!/(r-j)!) |beta|^{-j} sum_{q+p=r-j} binom(r-j,q)^2 x^q y^p.
The inner sum is <= (sum_q binom(r-j,q) x^{q/2}y^{p/2})^2 = (sqrt x + sqrt y)^{2(r-j)} <= (2x+2y)^{r-j}, and r!/(r-j)! <= r^j <= binom(r,j) r^j. So the sum over j is <= (2x+2y+r/|beta|)^r <= L^r.
With (4.1) this is the lemma. QED

## 5. Proof of Proposition P

Let c be the midpoint of the smallest interval that contains mu_1..mu_k, p(z) = e^{-icz}q(z). The space e^{-icz}V has the same numbers t_s and frequencies mu_j-c, |mu_j-c| <= S/2. Let f_1..f_k be its
normalised basis. By Cramer's rule (f_i(b))_i = sum_{l=0}^{k-1} (D_l/N(a)) (f_i^{(l)}(a))_i, N(a) = Wr(f_1..f_k)(a), |N(a)| = prod|a-t_s| != 0; hence p(b) = sum_l p^{(l)}(a)D_l/N(a).
Let Q = max_{|z-a|<=rho}|p(z)|. By Cauchy |p^{(l)}(a)| <= l! rho^{-l}Q, and by Lemma 4.1 (with |beta| <= 1, rho <= 1)
  |q(b)| = |p(b)| <= Q rho^{-(k-1)} prod_s max(1,|b-t_s|/|a-t_s|) sum_{l=0}^{k-1} (|beta|L)^{k-1-l}/(k-1-l)!.
Since |beta|/m_s <= 2 we have |beta|L <= S + 4d + k-1 <= S+4nu =: x, and x >= k-1. For 0 <= r <= m = k-1 <= x: x^r/r! = (x/m)^r m^r/r! <= (x/m)^m m^r/r!, so sum_{r<=m}x^r/r! <= (ex/m)^m. QED

## 6. Two lemmas

**Lemma 6.1 (doubling at most points).** Let q be a sum with nu terms and spread S (any number of different frequencies), p = e^{-icz}q as in Section 5, I = [0,1], 0 < rho <= 1/4, w > 0. Then
  |{a in I: max_{|z-a|<=rho}|p(z)| > e^w|p(a)|}| <= C_1 (S+nu) rho log(e/rho)/w.

Proof. Let M = max_I|q| = |p(x_1)| > 0. *Growth.* For real t the exact interval theorem (`turan-exact-l2/constructor_A.md`, (1.2)) gives |p(t)| <= M(4(1+|t|))^{nu-1}. p e^{+-iSz/2} is bounded by a
polynomial in |z| in the closed upper (lower) half plane, so log|p(x+iy)| <= S|y|/2 + (|y|/pi) int log|p(t)| dt/((x-t)^2+y^2). Because 1+|x+yt| <= (1+|x|+|y|)(1+|t|) and
(1/pi) int log(1+|t|)dt/(1+t^2) < 1, log|p(z)| <= V := log M + 2S + 5nu for |z| <= 4.
*Zeros.* Let w_1..w_Z be the zeros of p in |z-x_1| <= 2. Jensen's formula in |z-x_1| < 3 (inside |z| <= 4) gives Z log(3/2) <= V - log M, so Z <= 5S+13nu. Put g = p/prod_j(z-w_j). On |z-x_1| = 5/2
|z-w_j| >= 1/2, so log|g| <= V + Z log 2 in |z-x_1| <= 5/2, and log|g(x_1)| >= log M - Z log 2. In |z-x_1| < 2 the function h = V + Z log 2 - log|g| is harmonic and >= 0, h(x_1) <= 2S+5nu+2Z log 2 <=
C(S+nu). By Harnack's inequality |grad h| <= C(S+nu) for |z-x_1| <= 5/4. So for a in I (not a zero) and |z-a| <= rho
  log|p(z)/p(a)| <= sum_j log(|z-w_j|/|a-w_j|) + C(S+nu)rho <= D(a) := sum_{j<=Z} log(1+rho/|a-Re w_j|) + C(S+nu)rho.
int_I log(1+rho/|a-x|)da <= 2 int_0^1 log(1+rho/t)dt = 2[(1+rho)log(1+rho) - rho log rho] <= 4 rho log(e/rho). So int_I D <= C(S+nu)rho log(e/rho); use Chebyshev's inequality. QED

**Lemma 6.2 (Cartan's lemma with the constant 4).** Let I be a bounded interval, b in I, t_1..t_d in C, d >= 1, A > 0. Then
  |{a in I: prod_{s=1}^d max(1, |b-t_s|/|a-t_s|) > A^d}| <= 4*2^{-1/d}|I|/A.

Proof. *Reduction to t_s in I.* Let xi = Re t and let t' be the point of I nearest to xi. If |b-t| > |a-t|, then |b-t|/|a-t| <= |b-xi|/|a-xi| (subtract (Im t)^2 from numerator and denominator of the
square, a fraction > 1). If xi > max I =: e_2, then b < a and (xi-b)/(xi-a) = 1+(a-b)/(xi-a) <= (e_2-b)/(e_2-a); similarly for xi < min I. So max(1,|b-t|/|a-t|) <= max(1,|b-t'|/|a-t'|).
*t_s in I.* Let a be in the set and J = {s: |b-t_s| > |a-t_s|}. Then prod_{s in J}|a-t_s| < A^{-d} prod_{s in J}|b-t_s| <= A^{-d}|I|^{|J|}, and |a-t_s| <= |I| for s not in J. So
prod_{s=1}^d|a-t_s| < (|I|/A)^d. By Polya's inequality |{a in R: prod|a-t_s| <= c^d}| <= 4*2^{-1/d}c for real t_s. QED

## 7. Proof of Theorems M1 and M2

*Theorem M1.* Let I = [0,1], sup_E|q| = 1 (sup_E|q| = 0 implies q = 0), |q(b)| = sup_I|q|, b in the closure of I. *k = 1:* |q(b)/q(a)| = prod|b-t_s|/|a-t_s|; Lemma 6.2 with A = 4/delta gives a in E,
a not in {t_s}, with |q(b)| <= (4/delta)^d|q(a)|. *k >= 2:* put w = C_1(S+nu)rho log(e/rho)/(eta delta). By Lemma 6.1 the set E' of all a in E with a != b, a not in {t_s} and
max_{|z-a|<=rho}|p(z)| <= e^w|p(a)| has measure >= (1-eta)delta. For d >= 1 Lemma 6.2 with A = 4/((1-eta)delta) gives a set of measure < (1-eta)delta, so there is a in E' with
prod_s max(1,|b-t_s|/|a-t_s|) <= (4/((1-eta)delta))^d (for d = 0 trivially). As |p(a)| = |q(a)| <= 1, Proposition P gives Theorem M1 (d = nu-k). QED

*Theorem M2.* By an affine change of the variable |I| = 1; then S <= sn. Let q have k' <= k different frequencies and nu <= n terms. The case k' = 1 is contained in Theorem M1; the right side of the
claim increases with k (k log(X/k) increases for k < X/e). So let k' = k >= 2. Put eps = sqrt(k/n) <= 1/4, eta = eps, A = eps^2 delta/(C_3(s+1)), rho = A^2 with C_3 >= max(2, 1.3C_1). Then rho <= 1/4,
rho log(e/rho) = A^2(1+2log(1/A)) <= 1.3A, so C_1(S+nu)rho log(e/rho)/(eta delta) <= 1.3 C_1 n(s+1)A/(eps delta) <= eps n. Further (1-eps)^{-(nu-k)} <= e^{2 eps n}, and
  ( e(S+4nu)/((k-1)rho) )^{k-1} <= ( 2e(s+4)n C_3^2(s+1)^2 n^2/(k * k^2 delta^2) )^{k-1} <= ( C_2(s+4)n/(k delta) )^{3(k-1)}   (1/rho = C_3^2(s+1)^2/(eps^4 delta^2), eps^4 = k^2/n^2, k-1 >= k/2).
Insert this in Theorem M1 and use (4/delta)^{nu-k} <= (4/delta)^{n-1}. QED

## 8. Theorem M3: no condition on the spread

Let |I| = 1, q = sum_{j<=k}P_je^{i mu_jx}, nu <= n terms, k >= 2, sup_E|q| = 1, 0 < eta <= 1/4, theta = eta delta/16, kappa = [8 sqrt(2k)(316/theta)^{k-1}]^{-1}.
*Choice of the scale.* Let R > 1 (chosen below) and mu_1 < ... < mu_k. There are k-1 gaps, so for some i in {0,..,k-1} no gap lies in (nR^i, nR^{i+1}]. Put G = nR^i (so n <= G <= nR^{k-1}) and cut the list
at all gaps > RG. We get groups g = 1..m; inside a group all gaps are <= G, so its spread is S_g <= (k-1)G; two midpoints c_g, c_{g'} of different groups have distance > RG. Let q = sum_g q_g, nu_g the number of
terms of q_g, p_g = e^{-ic_gz}q_g.
*Choice of rho_0.* Let rho_0 in (0,1/4] be such that C_1(kG+n)rho_0 log(e/rho_0) <= eta delta/4; we can take rho_0 = c eta delta/(kG log(ekG/(eta delta))), c > 0 absolute. By Lemma 6.1 with w = 1 for every
q_g (sum_g(S_g+nu_g) <= kG+n), outside a set of a in I of measure <= eta delta/4 we have
  max_{|z-a|<=rho_0}|p_g(z)| <= e|p_g(a)|  for all g.                                                                      (8.1)
Let r = kappa rho_0, J_a = [a-r,a+r]. The set of a in E with |E n J_a| < 2 theta r has measure <= 4 theta = eta delta/4: cover I by at most 1/r+1 intervals of length r; an interval that contains such a point a
lies in J_a, so it contains less than 2 theta r of E, and 2 theta r(1/r+1) <= 4 theta. Let E_1 be the set of the a in E with (8.1) and |E n J_a| >= 2 theta r; |E_1| >= (1-eta/2)delta.
*Decoupling.* Let a in E_1, Q_a(x) = sum_g q_g(a)e^{ic_g(x-a)}, s_a = sum_g|q_g(a)|. The function e^{-ic_g(z-a)}q_g(z) has the value q_g(a) at a and modulus <= e|q_g(a)| for |z-a| <= rho_0; by Schwarz' lemma
it differs from q_g(a) by at most (e+1)|q_g(a)||z-a|/rho_0. So |q-Q_a| <= 4 kappa s_a on J_a. Suppose
  R G kappa rho_0 >= 2 pi.                                                                                                  (8.2)
The frequencies c_g of Q_a have mutual distances > RG, so by the inequality of Montgomery and Vaughan (J. London Math. Soc. (2) 8 (1974), 73-82) int_{J_a}|Q_a|^2 >= (2r - 2pi/(RG)) sum_g|q_g(a)|^2 >=
r sum_g|q_g(a)|^2, hence s_a <= sqrt(2k) sup_{J_a}|Q_a|. By Nazarov's lemma for the at most k-term sum Q_a (Algebra i Analiz 5 (1993), Theorem 1.5: constant 316)
  sup_{J_a}|Q_a| <= (316*2r/(2 theta r))^{k-1} sup_{E n J_a}|Q_a| <= (316/theta)^{k-1}(1+4 kappa s_a).
So s_a <= sqrt(2k)(316/theta)^{k-1} + s_a/2, that is |q_g(a)| <= A_k := 2 sqrt(2k)(316/theta)^{k-1} for all g and all a in E_1.
*Choice of R.* (8.2) says R >= (2 pi k/(c kappa eta delta)) log(ekG/(eta delta)), G <= nR^{k-1}. Take R = (C_4k^2n/(kappa eta delta))^2. Then log(ekG/(eta delta)) <= k log R <= k sqrt R, and (8.2) holds if C_4 >= 2 pi/c.
Moreover log R <= C(log n + k log(C/(eta delta))).
*End.* Apply Theorem M1 to each q_g/A_k on E_1 with the same eta and with rho = c' eta delta/(kG log(ekG/(eta delta))) (<= 1/4), c' so small that the exponential factor is <= e. Since S_g <= kG,
nu_g <= n, |E_1| >= (1-eta)delta:
  sup_I|q_g| <= A_k (4/((1-eta)^2 delta))^{n-1} * e * ( e(kG+4n)/rho )^{k-1},
and log of the last factor is <= Ck( log(kG) + log(C/(eta delta)) ) <= C( k^2 log n + k^3 log(C/(eta delta)) ). Sum over the at most k groups, and take eta = min(1/4, eps/4): (1-eta)^{-2n} <= e^{4 eta n} <=
e^{eps n}. This is Theorem M3. QED

## 9. Theorem M4: atomic limits

Let |I| = 1, |lambda| <= s_0n/2 for lambda in Lambda (multiply by an exponential), q in H_Lambda, M = sup_I|q|, sup_E|q| = 1. Let the K intervals have the centres c_g (|c_g| <= s_0n/2) and length <= kappa_1 n,
let Lambda_g be the part of Lambda in the g-th interval (each frequency in one group only), n_g = |Lambda_g|, and Lambda_0 the rest, |Lambda_0| <= kappa_0 n. We may assume kappa_1 <= 1.
*Contour integral.* q(z) = (1/2 pi i) oint_{|zeta|=(s_0+3)n} b(zeta)e^{i zeta z}d zeta, b = B/prod_{lambda}(zeta-lambda), deg B <= n-1. On the contour b(zeta) = i int_0^infty q(e^{i alpha}r)e^{-|zeta|r}e^{i alpha}dr
with e^{i alpha} = -i|zeta|/zeta. By the growth estimate of Lemma 6.1, |q(z)| <= M e^{s_0nr/2}(11(1+2r))^n for |z| = r, and (1+2r)^n <= e^{2nr}; so |b| <= 11^n M on the contour.
*Replacement of the groups by points.* Let e = ceil(eps_1n) and theta_g(zeta) = (zeta-c_g)^{n_g+e}/prod_{lambda in Lambda_g}(zeta-lambda) = sum_{j>=0} h_j(zeta-c_g)^{e-j}, |h_j| <= binom(n_g+j-1,j)(kappa_1n/2)^j. Let
P_g = sum_{j<=e}h_j(zeta-c_g)^{e-j}, a polynomial of degree e.
On the contour |zeta-c_g| >= 3n, so |theta_g-P_g| <= |zeta-c_g|^e sum_{j>e}2^{n_g+j}(kappa_1/6)^j <= |zeta-c_g|^e 2^n(kappa_1/3)^e, and |theta_g| >= |zeta-c_g|^e(1+kappa_1/6)^{-n} >= |zeta-c_g|^e2^{-n}. So
|P_g/theta_g - 1| <= tau := 4^n(kappa_1/3)^{eps_1n}, and |prod_gP_g/theta_g - 1| <= 2K tau if K tau <= 1. Let q'(z) = (1/2 pi i) oint b prod_g(P_g/theta_g)e^{i zeta z}d zeta. The rational function here is
B prod_gP_g / ( prod_{lambda in Lambda_0}(zeta-lambda) prod_g(zeta-c_g)^{n_g+e} ), with numerator of degree <= n-1+Ke. So q' is in H_{Lambda'}, where Lambda' consists of Lambda_0 and of the points c_g with
multiplicity n_g+e; it has n' = n+Ke elements and at most kappa_0n+K different ones, and spread <= s_0n. On I
  |q-q'| <= (s_0+3)n * 11^n M * 2K tau * e^{(s_0+3)n} =: T_n M,   T_n <= exp{ -n[ eps_1 log(3/kappa_1) - log 44 - s_0 - 3 ] + log(2K(s_0+3)n) }.
*End.* Theorem M2 for q' (k' = kappa_0n+K <= 2 kappa_0n for n >= K/kappa_0) gives sup_I|q'| <= F sup_E|q'|,
  F = (4/delta)^{n'-1} exp{ 3 sqrt(k'n') + 3k' log( C_2(s_0+4)n'/(k' delta) ) } <= (4/delta)^{n-1} exp{ n[ eps/4 + 6 sqrt(kappa_0) + 6 kappa_0 log( C(s_0+4)/(kappa_0 delta_0) ) ] + O_K(log(4/delta_0)) },
if eps_1 = eps/(4K log(4/delta_0)) and n' <= 2n. Choose first kappa_0 (depending on s_0, delta_0, eps only) so that the bracket is <= eps/2, then kappa_1 so small that T_nF <= 1/4 and T_n <= 1/4 for large n.
Then (3/4)M <= sup_I|q'| <= F(1+T_nM) <= F + M/4, so M <= 2F <= (4/delta)^{n-1}e^{eps n} for n >= n_0. QED

## 9A. Theorem M5: room for a fixed ratio

**Lemma 9A.1.** For every delta_0 in (0,1) there is c_0 in (0,1/5) such that for every bounded interval I, b in I, t_1..t_d in C, d >= 1, and 1 <= A <= 4/delta_0:
  |{a in I: prod_s max(1,|b-t_s|/|a-t_s|) > A^d}| <= (1-c_0) 4|I|/A.

Proof. Let I = [0,1]; as in Lemma 6.2 we may assume t_s in I. Let tau = (1/d) sum delta_{t_s}, U(a) = int log|a-t|dtau(t), L = log A <= log(4/delta_0), and let X be the set in question. If a in X, J = {s: |b-t_s| > |a-t_s|},
then prod_{s in J}|a-t_s| < A^{-d}prod_{s in J}|b-t_s|. As |b-t| and |a-t| are at most M(t) := max(t,1-t), we get U(a) < -L-g, g := int log(1/M(t))dtau(t) >= 0, and by Polya's inequality |X| <= 4e^{-L-g}.
Let eps_1 in (0,1/16) be a small number that depends on delta_0 only. If g >= eps_1^2, then |X| <= 4e^{-eps_1^2}/A. If g < eps_1^2, then int(1-M)dtau <= g < eps_1^2, so the part tau_2 of tau on (eps_1,1-eps_1) has mass
<= eps_1. For a in [2 eps_1, 1-2 eps_1] we have U(a) >= log(min(a,1-a)-eps_1) + int log|a-t|dtau_2(t), and the last term is >= -sqrt(eps_1) outside a set of measure <= 4 exp(-1/sqrt(eps_1)) (Polya's inequality for the
normalised tau_2). So X is contained in {min(a,1-a) <= e^{-L+sqrt(eps_1)}+2 eps_1} and a set of measure 4exp(-1/sqrt(eps_1)), |X| <= 2e^{sqrt(eps_1)}/A + 4 eps_1 + 4 exp(-1/sqrt(eps_1)) <= 3/A if eps_1 is small,
because 1/A >= delta_0/4. QED

*Proof of Theorem M5.* Let |I| = 1. In the proof of Theorem M1 replace Lemma 6.2 by Lemma 9A.1 with eta = c_0/8 and A = (1-c_0/2)4/((1-eta)delta); here 1 < A <= 4/delta <= 4/delta_0, because delta <= 1 and
(1-c_0/2)/(1-c_0/8) <= 1. The exceptional set has measure <= (1-c_0)(1-eta)delta/(1-c_0/2) < (1-eta)delta. So for q with k different frequencies and nu <= n terms
  sup_I|q| <= ( (1-c_0/2)4/((1-eta)delta) )^{nu-k} exp( C_1(S+nu)rho log(e/rho)/(eta delta) ) ( e(S+4nu)/((k-1)rho) )^{k-1} sup_E|q|     (k >= 2; for k = 1 without the last two factors).
(1-c_0/2)/(1-c_0/8) <= 1-c_0/4 =: e^{-c_1}. The base 4e^{-c_1}/delta is > 1, so the first factor is <= (4/delta)^{n-1}e^{-c_1(n-k)}. Choose rho (depending on s_0, delta_0) so small that the exponent of the second factor is <= c_1n/8, and
then kappa_* so small that the third factor is <= e^{c_1n/8} for k <= kappa_*n (its logarithm is <= kappa_*n log(e(s_0+4)/(kappa_*rho)) + O(1)) and kappa_* <= 1/4. This gives the claim with c = c_1/4. QED

## 9B. Theorem M6: subsets of a progression with a large step

**Lemma 9B.1 (worst position of the zeros).** Let mu be a positive measure on the unit circle T with bounded density, M >= 1, w_1..w_M in C. Then
  int log|sum_{j<=M} w/(w-w_j)| dmu(w) <= sup_{zeta_1..zeta_M in T} int log|sum_{j<=M} w/(w-zeta_j)| dmu(w).

Proof. We move one point after the other. Fix all points except the first one, let A(w) be the sum over the other ones, and u(z) = int log|A(w)+w/(w-z)|dmu(w), z in the Riemann sphere. For fixed w in T (not a pole of A) the
function z -> A(w)+w/(w-z) is holomorphic for z != w (value A(w) at z = infinity), so log|A(w)+w/(w-z)| is subharmonic in |z| < 1 and in |z| > 1 (infinity included). It is at most
log 2 + log^+|A(w)| + log^+(1/|w-z|), and int log^+(1/|w-z|)dmu(w) is a continuous function of z because mu has a bounded density. So by Fubini and Fatou u is subharmonic (or = -infinity) in both domains, u is bounded above, and
limsup_{z -> zeta} u(z) <= u(zeta) for zeta in T. By the maximum principle u(w_1) <= sup_T u. Replace w_1 by a zeta_1 in T with u(zeta_1) >= u(w_1) - eps/M, continue with w_2, ..., w_M, and let eps -> 0. QED

**Lemma 9B.2 (exact distribution).** For zeta_1..zeta_M in T there is a finite Blaschke product B with B(0) = 0 and |sum_j w/(w-zeta_j)| = M/|1-B(w)| on T. So the function L(w) = log|(2/M) sum_j w/(w-zeta_j)| has on T the same distribution
(with respect to arc length) as log(1/|sin(theta/2)|), 0 < theta < 2 pi.

Proof. Psi(z) = (1/M) sum_j(zeta_j+z)/(zeta_j-z) has positive real part in |z| < 1, Psi(0) = 1, and Re Psi = 0 on T outside the points zeta_j. So B = (Psi-1)/(Psi+1) is a rational function that maps the unit disc into itself, |B| = 1 on T,
B(0) = 0, i.e. a finite Blaschke product. As w/(w-zeta) = (1/2)(1-(zeta+w)/(zeta-w)), the sum is (M/2)(1-Psi) = -M B/(1-B). B preserves the arc length measure of T, because int_T B^k = 0 for k >= 1 (B(0) = 0). QED

**Lemma 9B.3.** Put a(y) = (1/y) int_0^y log(1/sin t)dt, 0 < y <= pi/2. Then a is decreasing, a(y) <= log(pi/y) on (0,pi/2], a(y) <= log(pi/y) - 0.11 on (0,pi/4], and a(y) <= 1.028 - log y on (0,0.7].

Proof. a is the mean value of a decreasing function. a(y) = 1 - log y + r(y), r(y) = (1/y) int_0^y log(t/sin t)dt; r is increasing, because t/sin t is increasing. a(pi/2) = log 2, so r(y) <= r(pi/2) = log 2 - 1 + log(pi/2) = log pi - 1. For
0 < t <= 1 log(t/sin t) <= t^2/6 + t^4/100, so r(pi/4) <= pi^2/288 + pi^4/128000 < 0.0351 < log pi - 1.11 and r(0.7) <= 0.0273+0.0005 < 0.028. QED

**Theorem 9B.4 (one step).** Let D > 0, lambda_1 < ... < lambda_n, n >= 2, be elements of c_0+DZ, p(x) = sum_j a_j e^{i lambda_j x}, all a_j != 0, S = lambda_n - lambda_1, q_e = p' - i lambda_e p for e = 1 and e = n. Let I be an interval, E in I measurable,
|E| > 0, l = 2 pi/D the period, N the smallest integer with N l >= |I|. Then
  (1/|E|) int_E log|q_e/p|dx <= log(S/2) + a( pi|E|/(2 N l) ),  e = 1, n,    and for every b in R  max_e |q_e(b)| >= (S/2)|p(b)|.

Proof. q_1 - q_n = i S p, which gives the last claim. Let M = S/D, w = e^{iDx}, p(x) = e^{i lambda_1x}P(w), P a polynomial of degree M with P(0) != 0 and the zeros w_1..w_M. Then q_1/p = iD wP'(w)/P(w) = iD sum_j w/(w-w_j). Further
q_n/p = q_1/p - iS = iD sum_j w_j/(w-w_j) = -iD sum_j v/(v-1/w_j) with v = 1/w = e^{-iDx}. So it is enough to treat e = 1 for an arbitrary set E. The image of dx on E under x -> e^{iDx} is a measure mu on T; I meets every class modulo l
in at most N points (take I half open), so mu has a density <= N with respect to the image of dx on one period. By Lemma 9B.1 it is enough to consider zeros zeta_j in T. By Lemma 9B.2 L = log|(2/M)sum_j w/(w-zeta_j)| >= 0 has, on one period,
the decreasing rearrangement L*(s) = log(1/sin(pi s/(2l))), 0 < s < l. So int_E L dx <= N int_0^{|E|/N}L*(s)ds = |E| a(pi|E|/(2 N l)) (note |E|/N <= |I|/N <= l). As DM/2 = S/2, this is the claim. QED

**Proof of Theorem M6.** (a) and (c). If D|I| >= pi, then l <= 2|I|; for l >= |I| we have N = 1, N l <= 2|I|, and for l < |I| N l < |I|+l < 2|I|. So y := pi|E|/(2 N l) >= pi|E|/(4|I|) =: y_1, y_1 <= pi/4, and a(y) <= a(y_1) <= log(4|I|/|E|) - 0.11.
If 2.8 <= D|I| < pi, then l > 2|I|, N = 1, y = D|E|/4 >= 0.7|E|/|I|, and a(y) <= a(0.7|E|/|I|) <= 1.028 - log 0.7 + log(|I|/|E|) < log(4|I|/|E|) (1.028+0.3567 = 1.3847 < 1.3862). In (c) l = |I|, N = 1, a(y) <= log(pi/y) = log(2|I|/|E|).
So in all cases the right side of the one step inequality is <= log(S/2)+log K with K = 4e^{-0.11}|I|/|E|, 4|I|/|E|, 2|I|/|E|. Now we prove by induction on n that |p(b)| <= K^{n-1}exp((1/|E|)int_E log|p|dx) for all b in R and all sums p with n terms and frequencies in
c_0+DZ. For n = 1 |p| is constant. If a coefficient vanishes, p has fewer terms (K > 1). Let n >= 2, p(b) != 0, and take e with |q_e(b)| >= (S/2)|p(b)|. q_e has n-1 terms with frequencies in c_0+DZ, so
|p(b)| <= (2/S)|q_e(b)| <= (2/S)K^{n-2}exp((1/|E|)int_E(log|p|+log|q_e/p|)dx) <= K^{n-1}exp((1/|E|)int_E log|p|dx).

(b) Let |I| = 1. Let Lambda_1 be the n_1 elements in the progression, m = n - n_1 <= kappa_*n. For m = 0 use (a). Otherwise Theorem M7 with eta = 1/40, G = (4e^{-0.11}/((1-eta)delta))^{n_1-1} (this is allowed by (a)) gives
log(sup_I|q|/sup_E|q|) <= (n_1-1)(log(4/delta) - 0.11 + 0.026) + w + log(m+1) + m log(e(S/(2m)+1/rho)), w = 40C_1(S+n)rho log(e/rho)/delta. Choose first rho (depending on s_0, delta_0) with w <= n/200, then kappa_* so small that the last two terms are <= n/200
(m log(e(s_0n/(2m)+1/rho)) <= kappa_*n log(e(s_0/(2kappa_*)+1/rho)) for m <= kappa_*n, because t log(e(A/t+B)) increases in t) and 0.084 kappa_* <= 1/200, and n large. The sum is <= (n-1)log(4/delta) - n/20. QED

*Remarks.* 1. In (a) and (c) there is no condition on the exponents and no loss at all; the norm on the right is the geometric mean over E. For E = T (c) reads sup|p| <= 2^{n-1}M(p), M = Mahler measure, with equality for (1+w)^{n-1}. 2. (a) contains lists with
continuous limit distributions of every density <= 1/D: any subset of the progression. 3. The complex zeros of p are no problem because of Lemma 9B.1: moving them to the unit circle increases the cost of the step.

## 9C. Theorem M7: adding frequencies

**Proof of Theorem M7.** Let I = [0,1], M_E = sup_E|q| > 0, c the midpoint of the hull of Lambda, p = e^{-icz}q, nu_1..nu_m the elements of Lambda_2 minus c, |nu_j| <= S/2, p_0 = p, p_j = p_{j-1}' - i nu_j p_{j-1}. Then p_m = e^{-icz}g with g in H_{Lambda_1}. By Lemma 6.1 the
set E' of all a in E with max_{|z-a|<=rho}|p(z)| <= e^w|p(a)| has measure >= (1-eta)delta. For a in E' Cauchy's estimates give |p^{(i)}(a)| <= i! rho^{-i}e^wM_E, so
  |p_j(a)| <= sum_i binom(j,i)(S/2)^{j-i} j^i rho^{-i}e^wM_E = (S/2+j/rho)^j e^wM_E      (0 <= j <= m; 0^0 = 1).
In particular sup_{E'}|g| <= (S/2+m/rho)^m e^wM_E, and by hypothesis sup_I|g| <= G(S/2+m/rho)^m e^wM_E. From p_{j-1}(x) = e^{i nu_j(x-a)}p_{j-1}(a) + int_a^x e^{i nu_j(x-y)}p_j(y)dy we get by iteration for b in I, with any fixed a in E',
  |p(b)| <= sum_{j<m}|p_j(a)|/j! + sup_I|p_m|/m! <= e^wM_E( sum_{j<m}(S/2+j/rho)^j/j! + G(S/2+m/rho)^m/m! ) <= (m+1)G e^w (e(S/(2m)+1/rho))^m M_E,
because (S/2+j/rho)^j/j! <= (e(S/(2j)+1/rho))^j for j >= 1 and this increases with j (derivative of the logarithm: 1+log(S/(2j)+1/rho) - (S/(2j))/(S/(2j)+1/rho) > 0). QED

## 10. Remarks: signs, gaps of E, sharpness

1. *What happened to the variational idea.* On the exponential scale the k functions P_je^{i mu_jz} define a k-sheeted Riemann surface with the function zeta = q'/(nq); the zeros t_s of the Wronskian are the poles of
zeta (the zeros of q in its cancellation zones, or zeros of the P_j). Proposition P says: for real a, b and every element q of the space, (1/n)log|q(a)/q(b)| >= sum' (1/n)log(|a-t_s|/|b-t_s|), the sum over the t_s
that are nearer to a than to b. For Lambda = 0 this is trivial. What is needed is therefore not the sign of a second variation, but a norm bound for the factors of a unitary integral.
2. *Another way to (W)* (k = 2, x = (a,b); a sketch, not used): |det| is the modulus of an algebraic function of t_1..t_d, so the maximum over its branches is plurisubharmonic in (t_1..t_d);
log max(|a-t|,|b-t|) is harmonic in t outside the perpendicular bisector G of [a,b]; so by the maximum principle the worst t_s lie on G. There, by the theorem of Mukhin, Tarasov and Varchenko (*On reality property of Wronski maps*,
Confluentes Math. 1 (2009), 225-247, Theorem 4.1) the space is invariant under the reflection f(z) -> conj f(a+b-conj z), w = f_1/f_2 is real on G and locally injective outside G, every component of {Im w > 0} is mapped
conformally onto the upper half plane, and the Schwarz-Pick lemma gives |Im w(a)| <= (|b-a|/2)|w'(a)|, which is (W).
3. *Signs which are false.* (a) For a progression with step D and 2 pi/D < |I| the kernel E_t(x) = -d/dt log|q(x)| = (D/2)cot(D(x-t)/2) has the wrong sign for pi < D(x-t) < 2 pi; closing gaps does not work.
(b) For clusters the kernel by kernel comparison 0 <= E_t(x)-E_t(0) <= 1/(x-t)+1/t (0 < t < x), which would give Proposition P by moving zeros, fails for few far outliers (n = 36, one frequency at distance 2n from the
others: 1.43 instead of <= 1; code_M/k1test.py). (c) For a fixed set E polynomials are not the worst case in general: E = two tiny intervals at -1 and 1, base point 0 in the gap, two
equal clusters at distance s n, s = 0.5: (1/n)log of the growth is larger than for polynomials by 0.0302 (n = 121, code_M/gap_point.py; explicit limit formula of constructor C: 0.0303). So a comparison with polynomials
for every fixed E ("line P") is false for points x in a gap of E; it is not needed here, because Lemma 6.2 compares with the set of the same measure.
4. *Sharpness.* 4 is best possible already for k = 1. The factor exp(o(n)) cannot be omitted by this method; for fixed k it is a power of n: M1 with eta = 1/n, rho = (n^3(1+s)/delta)^{-1}: sup_I|q| <=
(C n(1+s)/delta)^{C k}(4/delta)^{n-k} sup_E|q|.

## 11. What is not proved

(T4) for all lists. By Theorems M2, M4 and M5 the open lists have a positive proportion of frequencies outside groups of diameter o(n/|I|) and more than kappa_* n different frequencies: the limit distribution of lambda|I|/n has a
continuous part, and the local multiplicity stays bounded there. Theorem M6 settles such lists if they lie (up to o(n) elements) in one progression with step >= pi/|I|. Results of the parallel lines (their texts, not audited here) settle
further classes: |E| <= delta_0|I| for all lists, spread <= kappa_1(n-1)/|I| for all E, o(n/log n) blocks of consecutive elements of one progression with any step (line P); gaps <= 0.65/|I|, or large spread of all blocks, mixtures of
these, and |E| >= (1-eps)|I| for all lists (constructor C2, C3). What remains is the middle range: ratios |E|/|I| in [delta_0,1-eps], normalised spread in a fixed interval [kappa_1,K], continuous limit distribution with gaps of size
comparable with 1/|I| that do not come from one progression. Remaining questions of this line: (i) lists with bounded multiplicities M: Theorem M2 gives the constant 4 + eps(M), eps(M) -> 0 as M -> infinity, for bounded normalised spread;
(ii) a form of (W) for spaces spanned by exponential sums with small spread; (iii) k = o(n) and spreads larger than e^{o(n/k)}n/|I| for k > n^{1/3}; (iv) Theorem M6 for steps < 2.8/|I|, and for several progressions with the same step.
