Curated by Paata Ivanisvili

# N027, part S: hostile audit (version 1, d = 1, and version 2, every d >= 1)

Start: Wed Dec 30 03:07 AM PST 2026. End: 03:53 AM PST. Objects: `n027_S_audit_version.md`, md5 bbb585018969d607f0e4a194b06cc33b (read completely); `n027_S2_audit_version.md`, md5 985f87ba522633464f595b6261626cb2 (Sections 1, 2 read completely again, the rest where it differs). Read besides: the sheet of N027 (Propositions "rec", "const", Theorems "slope", "char", "nodef", "ends"), `CHECK_BRIEF.md`, `OWN_VM_RULES.md`, `constructor_F.md`. Not opened: the blind reconstruction and other audits of this part (a text search for the proof of Theorem "char" printed a few lines of `blind_reconstruction_E.md`, which is about another part; not used). Programs: `n027_S_audit_code/`.

## 0. Verdicts

| claim | d = 1 (version 1) | every d >= 1 (version 2) |
|---|---|---|
| (1) C_0 = 2Q, C_n increases strictly to C(Q), C_{n+1}-C_n > (kappa^2/486)(C_n-C_{n-1}), for the numbers defined by the **recursion** of Section 1 | VALID | VALID |
| (1) as announced: g_n is "the value with at most n nested jumps" (Definition, Remark (2), Section 0) | **VALID WITH FIXES.** The interpretation is false for n >= 1; the theorem is true with the same constants for the real supremum (proof in 2.1, 2.2) | the same (Section 6) |
| (2) corner: 1 < gamma_1 <= gamma_2 < 2 | VALID | VALID |
| (3) phi is an explicit transform of the trace of g on {b = C(Q)} (d = 1) | VALID WITH FIXES (one cited step had to be proved, Section 4) | d = 1 only |
| Section 3.2, "no closed system of chain type" | **NOT PROVED**: numerical for every Q > 1; exact only for the limit problem Q -> 1 and one particular scheme; two wrong numbers | the same |

**Answer to (b).** No. The natural definition is: inf w increases at most n times along every branch. Let G_n be the supremum over all weights with this property and C'_n the first zero of G_n(c,c), that is the best constant for these weights. The text allows only heavy children with <w> = Q inf w at the start: it uses y = g_{n-1}(z_+) where the supremum needs y = h_{n-1}(z_+) = Q sup_s U_{n-1}(z_+,s)/s. So C_n <= C'_n. For Q = 2: C_1 <= 4.1 < C'_1 (computer-assisted, floating point, 2.3); values 4.081 and 4.134. With h_{n-1} the theorem holds literally: C'_0 = 2Q, C'_n increases to C(Q), C'_{n+1}-C'_n > (kappa^2/486)(C'_n-C'_{n-1}), every d >= 1. So "boundedly many nested jumps never give C(Q)" is **true**, but the text as written does not prove it (g_n <= G_n is the wrong direction).

**Answer to (c).** (1) justifies: no truncation at finitely many levels is exact, and accuracy eps needs at least c(Q) log(1/eps) levels. It does not justify "no explicit formula" or "no closed finite system" (Section 5).

## 1. Theorem 1, line by line

*Definitions.* X_p[f] exists: f(a,b) <= Q-(b-a)/2 because the slope in a is 1/2 for a <= 0; by symmetry f <= E, and E is an admissible competitor. Infima of biconcave functions >= f are biconcave. The minimum of F_n exists: the right side of (1) is monotone in f and in y, and X_p[g] <= X_p. g_n increases to g: checked, including y = 0. OK.
*g_0.* From (0,2Q) and (2Q,2Q): g_0(a,2Q) >= 0; from (a,0) and (a,2Q): g_0 >= (2Q-a)(2Q-b)/(4Q). OK; the other direction needs Lemma 3 of `constructor_F.md` (checked in Section 4).
*Lemma 1.1.* The boundary values are preserved since sum lambda_i t_i = 1; the case y_i < 0 (concavity, X_0[g_n] = g_n) and the inequality Y >= X_{y/Q}[f] are correct. OK.
*Lemma 1.2.* (a) OK. (b) f'' = G''(1-beta/tau)+2 beta(tau G'-G)/tau^3 recomputed; the slope at C_n and at the diagonal OK; for z in the square one coordinate of z_+ is > C_n, so y <= 0, also if the other one is negative, because C_n >= 2Q. OK.
*Lemma 1.3.* Concavity on V-lines in the four cases, the edge a = t, the gluing, f >= g_{n-1} (uses 1.2(b) for n-1 and C_{n-1} < t), (1) for f. OK.
*Lemma 1.4.* (a) OK. (b) m(a)/(C_n-a) is both non-increasing (Lemma 1.3) and non-decreasing (m concave, >= 0): OK. (c), (d): r'(1-) is a subgradient; u' = u+va/C_n and u' = u-xa/C_n recomputed; the conditions on a in (c), (d) are exactly what is needed ((C_{n-1}+x)C_n-C_{n-1}(C_n+x) = x(C_n-C_{n-1}) > 0). OK.
*Final step.* Midpoint, pi = u/(2u+x), (1-pi)(2u+x) = u+x, bracket = kappa pi(eta-eta^2)-eta^2-tau-(tau+eta)^2: recomputed. tau+eta <= 10/81, pi >= 0.4709 > 4/9. The lower bound is mu^2(0.25-0.09028-0.0625-0.07716) = 0.0200 mu^2 > 0. t = mu^2 u/32 = kappa^2 l/486. Induction starts with C_{-1} = 0 < C_0 = 2Q. OK.
**So Theorem 1 is correct for the recursion as it is defined.**

## 2. Question (b): is C_n the supremum over weights with at most n nested jumps? NO for n >= 1; but Theorem 1 is true for the real supremum too

**2.1. The true class.** *Data of order <= n:* a finite dyadic tree with step functions phi, psi (steps with multipliers +-1) and at every leaf J a pair (w_J, m_J), 0 < m_J <= w_J <= Q m_J (mean and infimum of the weight on J); for a node m_J = minimum below J, w_J = mean, w_J <= Q m_J; along every branch m_J increases at most n times. (Step weights with at most n increases are contained: w_J = m_J at the leaves.) Let U'_n(z,s) be the supremum of E[w 1_{psi>=0}]-E[|phi|w] for m = 1, w = s at the root, G_n(z) = sup_s U'_n(z,s), X^n_p(z) = sup_s [U'_n(z,s)+p(Q-s)], C'_n = first zero of G_n(c,c).
The heavy child of a jump is an *arbitrary* element of order <= n-1. Its value per unit of weight is best at some s_+ in [1,Q], not always at s_+ = Q. Put
 h_{n-1}(z) = Q sup_s U'_{n-1}(z,s)/s = max{qQ : X^{n-1}_q(z) >= qQ}.
**Lemma A.** G_n is the least biconcave f with f = Q-|a-b|/2 for min(a,b) <= 0, f(b,b) >= 0 and
 f(z) >= y/2 + (1/2) X_{y/Q}[f](z_-), y = **h_{n-1}(z_+)**, whenever y > 0 (no such condition for n = 0); and X^n_p = X_p[G_n].
The text has y = g_{n-1}(z_+). For n = 1 the two differ: X_q[g_0](z) = (2Q_q-a)(2Q_q-b)/(4Q_q)+q(Q-1), Q_q = Q-(Q-1)q, so for Q = 2, z = (2,2): g_0 = 1/2, h_0 = 2-sqrt 2 = 0.5858. So **g_n is the value only for weights whose heavy children all start with <w>/inf w equal, or arbitrarily close, to Q** (saturated jumps). A heavy child with a smaller ratio s_+ and the value U(z_+,s_+) can be turned into a saturated one by lowering its infimum on a tiny interval, but this costs one more increase of the infimum; it is allowed for g, not for g_n.
**Numerically** (own lattice program, `n027_S_audit_code/lev.cpp`; it reproduces the numbers of Section 4 of the text):

| | recursion of the text | true class |
|---|---|---|
| C_1, Q = 2 (h = 0.1, 0.05, 0.033) | 4.080, 4.079, 4.080 | 4.136, 4.134, 4.135 |
| C_2, Q = 2 (h = 0.1, 0.05) | 4.173, 4.172 | 4.27, 4.24 |
| value at (3,3), n = 1, Q = 2 | 0.1788 | 0.2179 |
| C_1, Q = 1.2 / Q = 4 | 2.408 / 8.301 | 2.411 / 8.585 |

**Remark (2) of the text is false for n >= 1**, and the sentence of Section 0 "no strategy with boundedly many nested jumps gives C(Q)" does not follow from the text as it stands: g_n <= G_n is the wrong direction.

*Proof of Lemma A.* (>=) X^n_p is biconcave (concatenate two data with m = 1); it is >= p(Q-1) at (b,b) (phi = 0, w = 1); for min(a,b) <= 0 it equals Q-|a-b|/2: upper bound since w >= m and E|phi| >= |a-b|/2; for the lower bound let phi live on a set of probability theta with w = 1 and let w = Q elsewhere, all infima 1 (order 0), theta -> 0. Hence X^n_p >= X_p[G_n]. If z_+ carries data of order n-1 with value qs_+ and z_- data of order n with s_-, multiply the first weight by M = (2Q-s_-)/s_+ >= 1: value qQ/2+(1/2)[U_-+q(Q-s_-)]. This is the condition.

(<=) Let f satisfy the conditions. *Claim:* value + p(Q-s) <= X_p[f](z) for all data of order <= n with m = 1 and all p in [0,1]. Induction on the depth of the tree. *Leaf:* if min(a,b) <= 0: s(1-|x|)+p(Q-s) <= Q-|x|, |x| = |a-b|/2, as s >= 1 >= p. If a,b > 0: psi < 0, and -s|x|+p(Q-s) <= p(Q-1)-|x| <= X_p[f](a,b), since X_p[f] >= p(Q-1) at (b,b) and its slope in a is <= 1/2. *Both children have m = 1:* biconcavity. *One child (z_+) has m_+ > 1:* it is m_+ times data of order <= n-1 with value T and ratio s_+; w_+ = m_+s_+, s = (w_++s_-)/2 <= Q, and
 value + p(Q-s) = (1/2)[m_+(T-ps_+)+pQ]+(1/2)[U_-+p(Q-s_-)].
If T <= ps_+, replace m_+ by 1 and use the induction hypothesis and biconcavity. If T > ps_+, put q = T/s_+ in (p,1]. For fixed s_- the expression increases in w_+ <= 2Q-s_-, so it is at most its value at s = Q, which is qQ/2+(1/2)[U_-+q(Q-s_-)] <= qQ/2+(1/2)X_q[f](z_-) <= f(z) <= X_p[f](z), because 0 < qQ <= h_{n-1}(z_+) and the right side of the condition is monotone in y. QED

**2.2. Fix: Theorem 1 for the true class (d = 1), same constants.** *C'_0 = 2Q, C'_n increases to C(Q), and C'_{n+1}-C'_n > (kappa^2/486)(C'_n-C'_{n-1}); so C'_n < C'_{n+1} < C(Q) and C(Q)-C'_n > 2Q(kappa^2/486)^{n+1} for all n.*
*Proof.* G_0 = g_0 (no jump condition). Three facts replace the use of g_{n-1}:
(i) **sign:** h_{n-1}(z) > 0 if and only if G_{n-1}(z) > 0 (both say U'_{n-1}(z,s) > 0 for some s);
(ii) **G_n(tz) is convex in t** (supremum of functions A-tB: multiply phi, psi by t); this is Lemma 1.1;
(iii) h_n >= G_n where G_n > 0 (as s <= Q).
*Lemma 1.2(a)* uses only biconcavity, symmetry and D = 0 beyond the first zero. *Lemma 1.2(b), 1.3:* the comparison functions f are biconcave with the right boundary values, f <= G_n, f = G_n outside the square, resp. outside Sigma. For z outside, the condition of Lemma A for f follows from that for G_n (X_p[f] <= X_p[G_n]). For z inside, z_+ has a coordinate > C'_{n-1}; so G_{n-1}(z_+) <= 0 by 1.2(a) for n-1 (or by G = Q-|a-b|/2 < 0 if the other coordinate is <= 0), hence h_{n-1}(z_+) <= 0 by (i) and there is **no condition** at z. So G_n <= f by Lemma A. (The parts "f >= g_{n-1}" of the text are not needed.) *Lemma 1.4* uses only 1.1-1.3. *Final step:* the condition for G_{n+1} with y = G_n(a,C*-v_+) <= h_n(a,C*-v_+) by (iii) and monotonicity; X_{y/Q}[G_{n+1}] >= G_n at (alpha,C*+x), >= kappa y at the diagonal; the rest is unchanged. Finally g_n <= G_n <= g gives C'_n -> C(Q). QED
**Consequence.** With this section the statement "weights with boundedly many increases of the infimum never give C(Q), and accuracy eps needs at least c(Q) log(1/eps) increases" is a theorem, for step weights too. *Required fix in the text:* replace y = g_{n-1}(z_+) by y = h_{n-1}(z_+) in the definition (1) (then "at most n nested jumps" is literally true and Section 4 has to be recomputed), or keep the recursion, delete Remark (2), say that g_n belongs to saturated jumps only, and add 2.1-2.2.

### 2.3. C_1 < C'_1 is certified for Q = 2 (computer-assisted, floating point, no interval arithmetic)

*Lower bound* (`lower.cpp`): start with g_0, use only valid inequalities at lattice points (biconcavity, X_p >= p(Q-1)-|a-b|/2, jumps with y = h_0(z_+) in closed form, p rounded down). Mesh 1/20: G_1(4.1, 4.1) >= 1.79*10^-4. So **C'_1 > 4.1**.
*Upper bound for the text's C_1* (`upper.cpp`): a supersolution f^ on [0,L]^2. It is bilinear on the cells where min(a,b) <= 2Q; on [2Q,oo)^2 it is the function F of Lemma 1.3 with t = 2Q and a zero b* of the trace. A table X^_l >= X_{l/P}[min(g_1,f^)] is bilinear, with X^_l >= (l/P)(Q-1) at the nodes (j,j), (j,j+1). The jump condition with the explicit y = g_0(z_+) is checked at the vertices (a_i; b_+, b_-) of the cells, on which both sides are multilinear, with p rounded up to the largest value on the adjacent cells; jumps with b_+ < 0 are weaker than b_+ = 0, because slopes in b are <= 1/2. On b >= L: g_1 <= min(E, -(1/2)(1-c/b)(b-a)) for a known c >= C_1 (Lemma 1.1: the slope of g_1(tz) in t is <= -|a-b|/2) and X_p[g_1] <= min(E, g_1+p(Q-1)). Then min(g_1,f^) is in F_1, so g_1 <= f^ and C_1 <= b*. Chain (each line uses the bound of the line before; the first one only C_1 <= 20, and C_1 <= C(2) <= C*(2) = 6.77 by Theorem "all" of the sheet):

| L | mesh | P | C_1 <= |
|---|---|---|---|
| 20 | 0.1 | 20 | 4.4 |
| 12 | 0.05 | 20 | 4.2 |
| 12 | 0.05 | 20 | 4.15 |
| 9 | 0.025 | 20 | 4.125 |
| 9 | 0.02 | 20 | **4.1** |

All conditions hold up to 10^-13. So for Q = 2: **C_1 <= 4.1 < C'_1**: the C_n of the text are not the suprema over all weights with at most n increases of the infimum. For other Q and n >= 2 the strict inequality is numerical (2.1); the inequality C_n <= C'_n is proved.
*Finer values of the lattice program* (mesh 0.025, P = 40): C_1, C_2, C_3 = 4.081, 4.175, 4.262 (text), C'_1, C'_2, C'_3 = 4.134, 4.24, 4.32 (true class; error about 0.01-0.02 for n = 3).
*Meaning of C'_n:* it is the best constant in the weak-type inequality for weights with w-ratio <= Q whose infimum increases at most n times along every branch of the finite tree of phi (Lemma 1.2(a) for G_n covers all starting values of phi). If one counts for step weights the increases along their whole tree, the constants C^step_n satisfy C'_{n-1} <= C^step_n <= C'_n, because a leaf pair (w,m) is realized by one more increase (heavy child constant); so all conclusions are the same.

## 3. Theorem 2 (corner exponents), d = 1, line by line: VALID

*2.1:* -Y is convex because CY(x) eps = -g on the ray ((1-eps)(C+x), C+x) and t -> g(tz) is convex; Y > 0 by Lemma 2(b) of `constructor_F.md` (checked: K = C/b, g(Kz) >= g(z)+(1-K)|x|). OK.
*2.1(a):* tau_1 = C/(C-u), tau_2 z = (C+u, C+2x_1-x): recomputed; 2x_1-x >= x_1. (b), (c), (d) OK ((c): s(a,h)+s(a+h,h) <= (D(a+h)-D(a))/h). (e): x_1 = 2uC/(C-u) <= 3u needs u <= C/3, given. OK.
*2.2 (barrier):* L = 2 delta-S|a-b| where min(a,b) <= c_1; X_p[h] <= h+p(Q-1); X_{y/Q}[f] <= W on Sigma; the three positions of z_+-: OK. f has the properties in Proposition "rec", so g <= f.
*2.3:* j in 2.1(b) is not an integer there (J = 54C/Q); the statement is for real j >= 1, fine. Step 1 needs s+Ku/2 <= Ku, that is K >= 2J: covered by "K large". Steps 2-4 and the contradiction U <= U/2+4Cu/Q against J' = 9C/Q: OK.
*2.4:* 6 eps >= (1-eps')/K with eps -> 1/(40K): 0.15/K >= 0.975/K is false: OK. *2.5:* v_j+x = 2^{-j}(u+x), pi = 3u/(4u+x) >= 3/5, order of the constants k, then eps_4, eps, then w: OK.
So 1 < gamma_1 = 1+tau <= gamma_2 = 2-delta_1 < 2. The Corollaries follow. The exponents are not computed, and it is not claimed that one exponent exists.

## 4. Proposition 3.1: VALID WITH FIXES (I4); Lemma 3 of `constructor_F.md`: VALID

*Lemma 3 of `constructor_F.md`* with phi = sqrt Q (1-a/2Q) (one piece, c = 2Q, lambda_1 = 0) gives g_0 = F: OK.
*3.1:* The cited fact "there is b > C with g(a,b) >= L_a(b) for a in supp phi''" is only referred to. My own proof: take points 0 = a_0 < ... < a_m = a in supp phi'' (and 0), b_i = zero of the secant of phi over [a_{i-1},a_i] (decreasing, > C). If g(a_{i-1},b_{i-1}) >= L_{a_{i-1}}(b_{i-1})-e_{i-1}, concavity in b (contact point beta <= C) and then in a (towards (b_i,b_i)) give e_i <= e_{i-1}+(b_i-a_i) int_{a_{i-1}}^{a_i}(|phi'|-phi/(b_i-t))^2 dt, by the identity in 3.3(a). The sum is at most const * sum (osc phi')^2 (a_i-a_{i-1}), which tends to 0: phi' is monotone and bounded on [0,a], on a gap of supp phi'' the integrand is 0 (phi is affine there and b_i is its zero), and the other intervals can be taken short. e_0 = 0. The limit is b = a+phi(a)/|phi'(a-)| > C, because phi is not affine near C (Corollary 2). OK. *(To be added to the text, 5 lines.)*
The rest ((psi/u)' = (rho-m)^2, m' = (rho-m)/u, affine pieces) recomputed: OK. Claim (3) is correct. It is a reformulation: it needs the trace of U on {b = C(Q)}.

## 5. Section 3.2 (chain-type systems): what is proved

(a) is NUMERICAL (as the text says). For no Q > 1 is it proved that the march is not exact.
(b) **Wrong numbers.** T(u) = -(u-1/2)log(2u-1) is right (it follows from s T'-T = -s, s = u-1/2, and agrees with my lattice solution of the first-order problem for u >= 0.61 up to 3*10^-6). But T(u) = (1-u)^2 has the root **u = 0.59933**, not 0.6035, and there -1+(T'+2(1-u))^2/(4(1-u)) = **+0.254**, not +0.085. The number 0.6035 is the point where the *true* Phi(.,1/2) leaves u(1-u)/2 (tangent from (1/2, 0.13036): 0.60353). To be fixed. The conclusion survives: just below the root the march is strictly convex in u at v = 1/2, so it is not a solution of the first-order problem. This is an exact argument, but only for the limit problem Q -> 1; the expansion g = Q[uv+kappa Phi+...] with an error o(kappa), which would transfer it to Q near 1, is not proved in the text.

### 5 (continued). The march in the first-order problem, 3.3, and the answer to question (c)

*First-order problem, own programs* (`fo.py`, `march.py`): least solution minus march = 1.14, 1.13, 1.09 * 10^-4 for meshes 1/80, 1/160, 1/320, at (0.456, 0.425), value 0.1387: the text is confirmed. The march has positive second differences in u at v = 1/2 for u up to 0.597, consistent with my u* = 0.5993 (not with 0.6035). Its curvature: 2[Phi(u,1/2)-u(1-u)/2]/(u*-u)^2-1 = 0.179, 0.201, 0.225 at u = 0.57, 0.58, 0.59 (mesh 1/960), which extrapolates to 0.25 at u*; so +0.254 is right and +0.085 is not.
*3.3.* (a) d/dt[phi^2/(b-t)-sigma] = (|phi'|-phi/(b-t))^2: OK. (b) needs X_{y/Q}(a,b') > g(a,b') for the light child. This is not automatic (X_p = g is possible for small p where g(.,b') is strictly concave), but it holds for b' close to B(a), since g(.,B(a)) and its chord to (B(a),B(a)) have the same slope at a. One line to be added. (c) numerical, as marked. 3.3 is not used for (1)-(3).

**Question (c): what follows from (1) and what does not.**
*Justified* (with y = h_{n-1}, that is after 2.2; for every d and every Q > 1):
1. The constants C'_n of the problems "at most n increases of the infimum" never become stationary; C(Q)-C'_n > 2Q(kappa^2/486)^{n+1}, so accuracy eps needs n+1 > log(2Q/eps)/log(486/kappa^2) levels. In every sequence of data that is extremal for C(Q) the number of nested increases tends to infinity.
2. So a method that solves the problem level by level (level n from level n-1) does not end after finitely many levels, in contrast to the class of all finite filtrations.
*Not justified:*
3. "C(Q) has no explicit formula", "g has no explicit formula". The limit of an infinite recursion can be explicit. Example in the same sheet: lim C(Q)/(Q log Q) = 4/(8-e).
4. "There is no closed finite system." Proposition "rec" (one function g of two variables with its transforms X_p) and Theorem "char" (one concave function phi) are closed systems, and (1) says nothing about systems that contain all levels at once, for instance a self-similar system near the corner.
5. Non-definability. (1) implies nothing of this kind: B*_Q needs finitely many steps, and is still not definable (Theorem "nodef"(c)).
6. The converse direction: non-definability of B_Q (Theorem "nodef") concerns the function on Omega, not the number C(Q).
*Section 3.2* is **numerical for every Q > 1** and concerns **one particular** one-pass scheme. Exact is only: for the limit problem Q -> 1 this scheme does not give the least solution. The step from the limit problem to Q near 1 (an upper bound march <= Q[uv+kappa Phi_march+o(kappa)] and a lower bound for g) is not in the text. "I do not see one" is an opinion, not a statement. **Required change:** the title "... and why there is no closed system of chain type" and the heading "Chain-type systems are not exact" claim more than is shown. Replacement: "... and numerical evidence that a natural one-pass scheme is not exact".

*3.2(a), own program* (`march2.cpp`, same lattice and p-grid for both; Q = 2, L = 6): full recursion minus march at p = 1/2, near (1.60, 1.84): 3.6, 3.2, 3.5 * 10^-3 for meshes 0.05 (P = 20), 0.05 (P = 40), 0.025 (P = 40); at p = 0, (1.55, 1.65): 0.76, 0.96, 0.92 * 10^-3. This confirms 3.4*10^-3 and 8.8*10^-4 of the text as numerical facts.

## 6. Version 2 (every d >= 1; w = 2^{-d} is written "om"): Theorems 1 and 2 VALID for the recursion

All lines of Sections 1 and 2 of version 2 were read again for slanted admissible segments, not only the changed ones.

| step | what I checked | result |
|---|---|---|
| Lemma 1.0 | (-F)'' = H''(1-alpha/tau)+2 alpha(tau H'-H)/tau^3; b-a = (1+s)(b-a*), a* in [a_0,b_0]; diagonal crossing | OK |
| g_0 | gradient continuous at b = 2Q; at a = 0 d_bF continuous, d_aF drops; lower bound by two concavities | OK |
| g_n up to g | limit in (1); y = 0 by concavity | OK |
| Lemma 1.1 | y_i < 0 handled by concavity, sum lambda_i y_i >= y | OK |
| Lemma 1.2(b), 1.3 | on an admissible segment one coordinate of z_+ is >= that of z; other coordinate < 0 gives E < Q-C_n/2 <= 0; edges; corner (b*,b*) | OK |
| Lemma 1.4 | only H-, V-lines and rays | OK |
| Theorem 1 | x <= (2 tau+eta)u = 0.1235u at kappa = 1; identity for the bracket; value at om = 1/2, mu = 4/9: 0.1250-0.0139-0.0313-0.0313-0.0386 = 0.0100 > 0; decreasing in om and mu | OK |
| Lemma 2.1 | (G3) and H-, V-lines only | OK |
| Lemma 2.2 | L = delta/om-S\|z\| off Sigma; (i) y/(AQ) = om y/delta; (ii) om y+(1-om)X <= om L(z_+)+(1-om)L(z_-): the terms -(1-om)delta and +(1-om)delta cancel; (iii) 2 delta <= delta/om | OK |
| Lemma 2.3 | eps_3 <= om Q/(4C) <= 1/16; U <= U/2+2Cu/(om Q), so J' <= 4C/(om Q) against 5C/(om Q); needs K >= 2J, implied | OK |
| Lemma 2.4 | no change | OK |
| Lemma 2.5 | v_{j+1}+x = om(v_j+x); rho <= 3/4; sum of errors <= 8e; 26 against 25; order k, then eps_4, eps, then w | OK |

**Question (b) for d >= 2.** Same answer as for d = 1: C_n is not the supremum, G_n is, and Theorem 1 holds for G_n with the same constants. *Lemma A for d >= 1:* replace 1/2, 1/2 by om, 1-om; h_{n-1} is as before. (>=): one heavy child (M s_+, M) and 2^d-1 equal light children (s_-,1), M = (Q-(1-om)s_-)/(om s_+) >= 1, give om y+(1-om)[y(Q-s_-)/Q+U'_n(z_-,s_-)]. (<=): let the children i have data m_i(T_i, s_i), at z_i on one admissible line. For p in [0,1]
 value + p(Q-s) = om sum_i m_i(T_i-p s_i)+pQ, constraints m_i >= 1, om sum m_i s_i <= Q, and only children with m_i > 1 have order <= n-1.
If T_i <= p s_i for a child with m_i > 1, put m_i = 1. If other children with m_i > 1 remain, the expression is linear and increasing in them, so its maximum over the simplex is at a vertex: m_i = 1 for all i except one i_0 with the largest q = T_{i_0}/s_{i_0} > p, and s = Q. There it equals om qQ+om sum_{i != i_0}[T_i+q(Q-s_i)] <= om qQ+(1-om)X_q[f](z_-), z_- the mean of the other z_i (induction, concavity on the line), and this is <= f(z) as qQ <= h_{n-1}(z_{i_0}). QED
Section 2.2 then goes through word for word with version 2 instead of version 1 (y = h_{n-1}(z_+) > 0 is impossible for z in the square, resp. in Sigma; final step with h_n >= G_n). g_0 and h_0 do not depend on d, so the two recursions differ for every d (Q = 2, z = (2,2): g_0 = 1/2, h_0 = 2-sqrt 2).

## 7. Issues and fixes

**I1 (to be fixed; the statement of Theorem 1 and Remark (2)).** g_n is not the value with at most n nested jumps for n >= 1. Replacement for the Definition (every d >= 1):
> *Data of order <= n:* a finite 2^d-adic tree with phi, psi as in the sheet and a pair (w_J, m_J), 0 < m_J <= w_J <= Q m_J, at every leaf; for a node J w_J is the mean and m_J the minimum over its children, w_J <= Q m_J; along every branch m_J increases at most n times. U_n(z,s) is the supremum of E[w 1_{psi>=0}]-E|phi|w for m = 1, w = s at the root, g_n = sup_s U_n(.,s), h_n = Q sup_s U_n(.,s)/s, C_n = first zero of g_n(c,c).
> **Lemma A.** g_n is the least f in F_0 with (1') f(z) >= om y+(1-om)X_{y/Q}[f](z_-) whenever z = om z_+ +(1-om)z_-, z_+-z_- is admissible and y = h_{n-1}(z_+) > 0 (n >= 1). Also sup_s[U_n(.,s)+p(Q-s)] = X_p[g_n] and h_n(z) = max{qQ : X_q[g_n](z) >= qQ}.
Proof of Lemma A: 2.1 and Section 6. *Complete list of the changes in the proof of Theorem 1 (every d):*
> *g_n increases to g:* every datum is a finite tree, so it has a finite order. *Lemma 1.1:* replace (phi, psi) by (t phi, t psi); the value of a datum is A-tB, so g_n(tz) is a supremum of affine functions of t. *Lemma 1.2(a):* no change. *Lemma 1.2(b), 1.3:* omit "f >= g_{n-1}". (1') for f: if z is outside the square (outside Sigma), then f(z) = g_n(z) and X_p[f] <= X_p[g_n]. If z is inside, one coordinate of z_+ is >= the same coordinate of z, hence > C_{n-1} >= 2Q; so g_{n-1}(z_+) <= 0 by (a) for n-1, or g_{n-1}(z_+) = E(z_+) < 0. Then U_{n-1}(z_+,s) <= 0 for all s, h_{n-1}(z_+) <= 0, and (1') is empty at z. By Lemma A g_n <= f. *Lemma 1.4:* no change. *Proof of Theorem 1:* use (1') for g_{n+1} with y' = h_n(a,C*-v_+) >= y = g_n(a,C*-v_+) > 0 (because s <= Q); the right side of (1') does not decrease in y, so the inequality of the text holds with y.
Remark (2) is to be deleted. Remark (1), Section 2 and Proposition 3.1 use g_n only through the limit n -> infinity of Lemma 1.2, and stay. In Section 4 the row C_n for Q = 2 becomes 4, 4.134, 4.24, 4.32, ... (to be recomputed), or it is labelled "saturated jumps only".
**I2 (to be fixed; numbers in 3.2(b)).** "u* = 0.6035..., +0.085" must read "u* = 0.5993..., +0.254". (0.6035 is where the least solution, not the march, leaves u(1-u)/2 on v = 1/2.)
**I3 (to be fixed; wording).** Title and heading of 3.2, see (c) above.
**I4 (to be fixed; a missing step in 3.1).** Insert the proof given in Section 4 for "there is b > C with g(a,b) >= L_a(b)".
**I5 (cosmetic).** 3.3(b): one line, see above. Lemma 2.3: say that K depends on Q and d, and that K >= 2J is used in Step 1. Lemma 2.1(b): say "j >= 1 real".
**No fatal issue.**

## 8. The points that decide validity (own derivation)

P1. *No jump starts at a point with both coordinates > C_{n-1}.* On an admissible segment da db <= 0, so one coordinate of z_+ is >= that of z, hence > C_{n-1} >= 2Q. Then g_{n-1}(z_+) <= 0 (Lemma 1.2(a)), or z_+ has a negative coordinate and g_{n-1}(z_+) = Q-|a-b|/2 < 0. The same holds for h_{n-1}, which has the sign of g_{n-1}. This makes the comparison functions of 1.2(b), 1.3 admissible.
P2. *Rigidity.* m(a) = -d_b g_n(a,C_n-): Lemma 1.3 gives m(a)/(C_n-a) non-increasing; m concave and >= 0 up to C_n gives non-decreasing. So m = k(C_n-a). With convexity on rays this gives g_n >= -k x(u+x) beyond C_n: the loss is of second order at the scale of the gain kappa pi k v_+(u-v_+), which wins for v_+ = eta u with small eta.
P3. *Barrier (Lemma 2.2).* L = A g(nu(z-e)), A = delta/(om Q), is again a solution for heavy values y <= delta, because y/(AQ) <= om; off Sigma it exceeds g by (1/om-1)delta, which pays for X_{y/Q} <= g+kappa y.

*Order of the constants.* Theorem 1: kappa -> mu -> eta, tau (no dependence on n). Theorem 2: Q, d -> J' -> J -> K -> u_0; K -> eps' -> u_1, tau; K, kappa, om -> k -> eps_4, eps -> u_2, delta_1. No circle.

## 9. Two closing remarks

**Does this answer the question of the sheet?** No, and the text does not claim it. The source asks for B_Q explicitly and for C(Q) (d = 1), or at least for a supersolution of the size Q log Q. Theorems 1, 2 and Proposition 3.1 are structure results: with boundedly many increases of the infimum one never reaches C(Q) (after the fix I1), g(c,c) vanishes at c = C(Q) with an order strictly between 1 and 2 (so the rate in Theorem "const"(b) improves to K^{-1/gamma_2}), and phi is determined by the trace of g on {b = C(Q)}. Still open: an explicit formula or a finite closed system for C(Q), or a proof that there is none; the existence and an equation of an exact exponent gamma(Q); Conjecture F1*; a proof for fixed Q > 1 that one-pass schemes are not exact.

**Novelty and credit.** Short search (two queries on 30 December: exact Bellman function and best constant in the A_1 weighted weak-type bound for martingale transforms; number of jumps of extremal weights). What I found concerns the order Q log Q (Lerner, Ombrosi, Perez; Nazarov, Reznikov, Vasyunin, Volberg, Anal. PDE 11 (2018); Ivanisvili, Volberg; Lerner, Nazarov, Ombrosi; Osekowski) or the unweighted exact function. I found no statement on C(Q) for fixed Q, on the number of nested jumps, or on the behaviour at the corner. The tools (least biconcave functions, scaling (phi, psi) -> (t phi, t psi), barrier by a rescaled copy of the solution) are standard in this circle of ideas; the rigidity lemma 1.4 and its use for a lower bound of C_{n+1}-C_n seem to be new. A wider search was not made.
