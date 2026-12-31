Curated by Paata Ivanisvili

# N131, arbitrary blocks at a reflection point: blind reconstruction of Theorem Q and Corollaries 1 to 3

Input: `EX/blind_inputs/n131_BLOCKS.md` (md5 a56878bc2adab0f5ed7d54e678a867cb) and `n131_POINT_REFLECTION.md`. Black boxes: Theorem Rw and the "simple bounds" as stated there. No other text on the subject was opened, except my own earlier reports.
Started 2026-12-30 15:51 PST. Finished 2026-12-30 15:54 PST. Status: complete; no level 2 request.

## 0. Verdict table

| statement | verdict | level | remarks |
|---|---|---|---|
| Theorem Q (a) | PROVED | 1 | determinant of the block (F_j), j in J: spectrum of length t\|Sigma_J\|; Hadamard at the reached point (section 4) |
| Theorem Q (b) | PROVED | 1 | reflection; uniformity on R\S by a limit argument (section 4) |
| Corollary 1 | PROVED | 1 | section 5 |
| Corollary 2 | PROVED | 1 | section 5 |
| Corollary 3 | PROVED | 1 | the same s(t) for both sides, by F -> conj F(2c-.) (section 5) |

All verdicts are relative to the given black boxes (Theorem Rw and the simple bounds), which are not proved here.

## 1. Attempt to refute the mirror principle (folder EX/n131_BLOCKS_blind_code)

`mirror_test.py`: S = (-1/2,1/2), l = 0, s = 0, Sigma = two intervals, (q,gap) = (.5,.3), (.2,.1), (.35,1). K(x) = the 2 x 2 matrix of the form p_{0,x}(v)^2, high precision, t = 4, 8, 12, 16. For neighbours |x| < |x'| in {0,.15,.3,.45,.6,1,2} the largest generalised eigenvalue m of K(x') with respect to K(x) (that is max_v p_{x'}(v)^2/p_x(v)^2) has (2 pi t)^{-1}log m <= .018 at t <= 8, <= .006 at t = 12 and < 0 at t = 16. So Corollary 3 (and Theorem Rw in this case) is confirmed; no counterexample.

## 2. Conventions and black boxes

Notation as in my report on POINT_REFLECTION (called [PR]): X = Cauchy process, tau_G = exit time from int G, (F3) = Phragmen-Lindeloef with E_z phi(X_{tau_G})+pi sigma u_G. H_s = PW_{tSigma} with the norm ||F||_s, p_{s,x}(v) = sup{|F_v(x)| : ||F||_s <= 1}. For v in C^N p_{s,x}(v)^2 is a Hermitian form K_s(x)[v] in v. The given simple bounds are used in the following form (0 <= s <= s' <= 3s_0, t >= 1, v in C^N):

    (B1) p_{s,x}(v) >= c|v| for bounded real x;      (B2) p_{s,x}(v) <= t^C|v| for real |x| >= R_0;
    (B3) p_{s,x} <= p_{s',x} <= t^Ce^{C(s'-s)^{1/2}t}p_{s,x} for real x;      (B4) |F(x)| <= Cte^{pi t l_s(x)}||F||_s for x not in S_s;
    (B5) p_{s,x}(v) <= Ce^{Ct}|v| for real x (Nazarov's inequality; for |x| <= R_0 only this crude bound is needed).

(The first inequality of (B3) is trivial, because ||F||_{s'} <= ||F||_s.) C, c do not depend on t, s, x, but may depend on s_0.

*What "|F_v| <= g on M" means.* It is the statement: for every eps there is C with p_{0,y}(v) <= Ce^{pi t(g(y)+eps)} for y in M, t >= 1.

## 3. Two lemmas

**Lemma 1 (reflection).** *Let y in R be carried to x_1 by at most n admissible steps and s_0 > 0. Every sequence t -> infinity has a subsequence with*

    p_{0,y}(v) <= exp(C(n+1)s_0^{1/2}t+o(t)) p_{0,x_1}(v)   uniformly in v,                           (3.1)

*where C does not depend on s_0, t, v (the o(t) may depend on y).*
Proof. Theorem Rw gives a subsequence and s^R(t) in [s_0,2s_0] with p_{s^R,2c-x} <= e^{o(t)}p_{s^R,x} for right-admissible c, x <= c. The map F -> F(-.) turns left-admissible mirrors into right-admissible ones for (-S,-Sigma,l(-.)); so for a further subsequence there is s^L(t) in [s_0,2s_0] with the same inequality for left-admissible c, x >= c. (s^L need not be s^R.) Let y = y_0 -> ... -> y_m = x_1, m <= n, and let s_i be s^R or s^L according to the kind of the i-th step. By (B3) p_{0,y_0} <= p_{s_1,y_0}; p_{s_i,y_{i-1}} <= e^{o(t)}p_{s_i,y_i}; p_{s_i,y_i} <= t^Ce^{C(2s_0)^{1/2}t}p_{s_{i+1},y_i}; and p_{s_m,x_1} <= t^Ce^{C(2s_0)^{1/2}t}p_{0,x_1}. Multiply. QED
(If the constant of (B3) were allowed to depend on s_0, one could use instead that t^{-1}log det K_s(x_1) is monotone in s, and Helly's theorem, as in section 2 of [PR].)

For a set J of indices let C^J = {w in C^N : w_j = 0 for j not in J} and K^J(y) = the restriction of K_0(y) to C^J, an m x m Hermitian form, m = |J|, positive definite by (B1).

**Lemma 2 (determinant of a block).** *Let J be not empty. (a) If F^(1),...,F^(m) are orthonormal in H_0 and D(z) = det(F_j^(i)(z))_{i<=m, j in J}, then |D(y)|^2 <= det K^J(y) for real y; for y = x_1 there is an m-tuple with equality. (b) log|D(x_1)| <= pi t|Sigma_J|u_S(x_1)+E_{x_1}log|D(X_{tau_S})|.*
Proof. (a) Let E: H_0 -> C^J, EF = (F_j(y))_{j in J}, and let Phi: C^m -> H_0 be the isometry with Phi e_i = F^(i). |D(y)|^2 = det(E Phi Phi^*E^*) <= det(EE^*) = det K^J(y), with equality if the range of Phi is the orthogonal complement of ker E (dimension m by (B1)). (b) D is a sum of products of one function from each PW_{tSigma_j}, j in J. The spectrum of such a product is in t sum_{j in J}Sigma_j (Minkowski sum), **an interval of length t|Sigma_J|**, wherever the Sigma_j lie. D is bounded on R. So (F3), applied to log|D| after a shift of the spectrum to a centred interval, gives (b). QED

## 4. Proof of Theorem Q

**(a)** Let B_J = |Sigma_J|u_S(x_1)+E_{x_1}g(X_{tau_S}) and suppose that |F_v| <= B_J at x_1 is false. By (B5) there are eps > 0 and a sequence t -> infinity with

    log p_{0,x_1}(v) >= pi t(B_J+eps).                                                                (4.1)

Let eta > 0; choose R_1 with C_3P_{x_1}(|X_{tau_S}| > R_1) <= eta (C_3 from (4.3)), n = the bound for the number of steps for |y| <= R_1, y not in S; then s_0 with mC(n+1)s_0^{1/2} <= eta. Pass to the subsequence of Lemma 1.
Let L = (1/2)log det K^J(x_1), and let y be in R\S, |y| <= R_1. Choose a basis v_1 = v, v_2,...,v_m of C^J that is orthogonal for K^J(x_1), W = the matrix with these rows. Hadamard's inequality for K^J(y), Lemma 1 for v_2,...,v_m, and the orthogonality give

    |det W|^2det K^J(y) <= p_{0,y}(v)^2 prod_{j>=2}p_{0,y}(v_j)^2 <= p_{0,y}(v)^2 e^{2 eta t+o(t)} prod_{j>=2}p_{0,x_1}(v_j)^2 = p_{0,y}(v)^2 e^{2 eta t+o(t)}|det W|^2 det K^J(x_1)/p_{0,x_1}(v)^2.

By hypothesis log p_{0,y}(v) <= pi t(g(y)+eta)+C_eta. So for y in R\S, |y| <= R_1

    (1/2)log det K^J(y) <= pi t g(y)+(pi+1)eta t+o_y(t)+L-log p_{0,x_1}(v).                            (4.2)

The function h_t(y) = t^{-1}[(1/2)log det K^J(y)-L+log p_{0,x_1}(v)] satisfies, by (B1) and (B5),

    h_t(y) <= C_3   for all real y, t >= 1.                                                            (4.3)

Take in Lemma 2 the m-tuple with |D(x_1)|^2 = det K^J(x_1). Then L <= pi t|Sigma_J|u_S(x_1)+E_{x_1}[(1/2)log det K^J(X_{tau_S})], that is

    t^{-1}log p_{0,x_1}(v) <= pi|Sigma_J|u_S(x_1)+E_{x_1}h_t(X_{tau_S}).

By Fatou's lemma, (4.2), (4.3) and the choice of R_1 the limes superior of the right side is <= pi|Sigma_J|u_S(x_1)+pi E_{x_1}g(X_{tau_S})+(pi+2)eta = pi B_J+(pi+2)eta. For small eta this contradicts (4.1). QED

**(b)** Let |F_v| <= Y at x_1, Y >= 0.
*One point.* Let y be carried to x_1 by n steps. By Lemma 1 every sequence t -> infinity has a subsequence with limsup t^{-1}log p_{0,y}(v) <= C(n+1)s_0^{1/2}+pi Y, for every s_0 > 0. So limsup_{t->infinity} t^{-1}log p_{0,y}(v) <= pi Y, that is |F_v| <= Y at y. This is the claim for the points of S that are carried to x_1, and it holds for every single y in R\S.
*Uniformity on R\S.* For |y| >= R_0 use (B2) (Y >= 0). Suppose that the bound is not uniform on {y in R\S : |y| <= R_0}. Then there are eps > 0, t_k (-> infinity by (B5)), y_k in this set and F_k with ||F_k||_0 <= 1, |(F_k)_v(y_k)| >= e^{pi t_k(Y+eps)}. For a subsequence y_k -> y_*, and t_k^{-1}log|(F_k)_v| converges to a subharmonic function V in L^1_loc(C), in L^1_loc(R) and a.e. on R; V(y_*) >= pi(Y+eps) (Hartogs). By the result for single points V <= pi Y a.e. on R\S. The closure of R\S contains an interval I that contains y_* (possibly as an end point). As in Lemma 7 of [PR] (the harmonic measure of a small disc about y_* minus I is absolutely continuous on I, and the boundary circle has harmonic measure -> 0 at y_*) V(y_*) <= pi Y, a contradiction. QED

(If "uniformly on compact sets" in Theorem Rw includes the mirrors c, the uniformity follows directly.)   **Theorem Q: PROVED** (level 1, with the black boxes).

## 5. The corollaries

**Corollary 1.** (g >= 0 is, as in Theorem Q(a), an upper semicontinuous step function with bounded support.) Let 1_B, 1_R in C^N be the indicator vectors of the components in Sigma_B, Sigma_R; F_B = F_{1_B}, F_R = F_{1_R}, F = F_B+F_R. By (B4) with s = 0 |F| <= l on R\S. So on R\S

    p_{0,y}(1_B) <= p_{0,y}(1)+p_{0,y}(1_R) <= Cte^{pi t l(y)}+C_eps e^{pi t(g(y)+eps)} <= C'_eps e^{pi t(max{l,g}(y)+eps)},

that is |F_B| <= max{l,g} on R\S, and max{l,g} is again an upper semicontinuous step function with bounded support. Theorem Q(a) for v = 1_B and for v = 1_R gives the two bounds at x_1. If H is the larger one of them (H >= 0), then |F(x_1)|^2 <= 2|F_B(x_1)|^2+2|F_R(x_1)|^2 <= C_eps e^{2 pi t(H+eps)} for F in the class F_l(t), that is A^l_{x_1}(S,Sigma) <= H. (If Sigma_B or Sigma_R is empty, the statement is trivial or is Theorem Q(a) for v = 1.) QED   **PROVED.**

**Corollary 2.** Let Y_* = inf{Y >= 0 : |F_R| <= Y at x_1}; it is finite by (B5), and |F_R| <= Y_* at x_1. By Theorem Q(b) |F_R| <= Y_* on R\S. Let g = Y_* on (closure of Z)\S and g = 0 elsewhere on R\S: an upper semicontinuous step function with bounded support. |F_R| <= g on R\S, because |F_R| <= 0 on R\(S u Z). The law of X_{tau_S} is absolutely continuous on R\S, so P_{x_1}(X_{tau_S} in closure of Z) = P. Theorem Q(a) gives |F_R| <= |Sigma_R|u_S(x_1)+Y_*P at x_1. By the definition of Y_*

    Y_* <= |Sigma_R|u_S(x_1)+P Y_*,   so   Y_* <= |Sigma_R|u_S(x_1)/(1-P) =: Y_0   (P < 1, Y_* < infinity).

So |F_R| <= Y_0 at x_1, and by Theorem Q(b) on R\S. QED   **PROVED.**

**Corollary 3.** Let S = [c-L_0,c+L_0], l = 0; phi = +infinity on S, 0 off S. If m >= c, z > m and z is in S, then 2m-z < z <= c+L_0 and 2m-z >= 2c-(c+L_0) = c-L_0, so 2m-z is in S. So every m >= c is right-admissible, and by symmetry every m <= c is left-admissible.
*Every x_1 in int S is reached:* for y > c+L_0 take m = (y+x_1)/2; then m > (c+L_0+c-L_0)/2 = c and y >= m, so one right-admissible step carries y to 2m-y = x_1. For y < c-L_0 the same with a left-admissible step. The mirrors stay in a compact set for |y| <= R_1.
*Comparison.* Let |x'-c| <= |x-c|. If x >= c, then m = (x+x')/2 >= c (x' >= c-(x-c)) and x >= m (x' <= x). So m is right-admissible, x = 2m-x' with x' <= m, and Theorem Rw gives p_{s,x}(v) <= e^{o(t)}p_{s,x'}(v) with s = s(t), uniformly on compact sets. If x < c, use the map

    (UF)(y) = conj F(2c-y).

It maps PW_{tSigma} onto itself (both conj and y -> 2c-y change the sign of the frequencies), (UF)_j = U(F_j), and ||UF||_s = ||F||_s, because S_s is symmetric about c and l = 0. So p_{s,x}(v) = p_{s,2c-x}(conj v) for all s, t, x. As 2c-x > c and |2c-x'-c| = |x'-c|, the first case gives p_{s,x}(v) = p_{s,2c-x}(conj v) <= e^{o(t)}p_{s,2c-x'}(conj v) = e^{o(t)}p_{s,x'}(v), **with the same s(t) and the same subsequence**. QED   **PROVED.**

## 6. Remarks

1. Theorem P is Theorem Q(a) for v = 1, g = l (with (B4) for s = 0); so section 4 is a second, shorter proof of Theorem P that uses the simple bounds instead of the monotonicity argument of [PR].
2. The black boxes enter only through Lemma 1 (Theorem Rw, (B3)), (B1), (B5) for the size of the determinants, (B2) for the uniformity at infinity, (B4) for Corollary 1. I did not prove them. What is needed from (B3) is that the constant in the exponent does not depend on s_0; without this one can argue as in [PR], section 2.
3. No property of the position of the Sigma_j is used, only the sum of their lengths.
