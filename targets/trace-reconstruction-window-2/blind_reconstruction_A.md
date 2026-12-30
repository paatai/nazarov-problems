Curated by Paata Ivanisvili

# N203 — blind reconstruction of the statements in blind_inputs/n203_blind_statements.md

Started 2026-12-29 19:13 PST (Pacific). Level: 1 (no key-lemma hints requested so far).

Read: EX/briefs/OWN_VM_RULES.md, EX/briefs/CHECK_BRIEF.md, EX/blind_inputs/n203_blind_statements.md, and the published
manuscript [UB2] (DOI 10.83295/wutv-gb4e). Not opened: any constructor file, sheet, audit or other report on this target.

## Verdict table (updated after every step)

| Claim | Status |
|---|---|
| Lemma C | PROVED (C = 14; only sets with exactly k elements needed), level 1 |
| Lemma A | PROVED, level 1 |
| Lemma B | PROVED (hypothesis U <= e^{0.001E} not needed), level 1 |
| Proposition 5.1 | PROVED (complete statement in part 4), level 1 |
| Proposition S | PROVED, level 1 |
| Theorem M | PROVED, level 1 |

## 0. Source and conventions
[UB2] = the manuscript with DOI 10.83295/wutv-gb4e (version 1.0.0, 29 pages, md5 of the PDF f69078be61b3b9ab551ffb272f3d2bdb; Sections 1-4
read with all proofs; equation numbers below are those of the PDF). Every step of [UB2] that is used is named by its number and is
proved again here, so that the report can be read alone. I found no error in the parts of [UB2] that are used. Words are 0/1 words; "feature", H_f, S_f(s,omega) are recalled in part 4.

## 1. Lemma C — PROVED, with C = 14
Notation: eps = max over the sets I with exactly k elements of |E_x T_I - E_y T_I| (smaller sets are not needed),
W = sum_{r=0}^{k-1} log(1/(1-|Z_r*|)), W' = sum_r log(1/(1-|Z_r*|^2)) <= W, w_r = (1+Z_r*)/(1-Z_r*) = xi_r + i zeta_r, xi_r >= kappa.

**Step 1 (generating identity, [UB2, (4.14)]).** For u in C^k let
G(u) = sum_{1<=l_1<...<l_k<=n} (E_y T_l - E_x T_l) u_0^{l_1-1} prod_{r=1}^{k-1} u_r^{l_{r+1}-l_r-1}. If Z_r = q + p u_r, then
(prod_r Z_r) G(u) = p^k F(Z).   (1)
Proof. Fix input places i_1<...<i_k with letters 1. They are all retained with probability p^k; then the weight is
u_0^{(number of retained letters before i_1)} prod_r u_r^{(number of retained letters strictly between i_r and i_{r+1})}. Every one of the
i_1 - 1 letters before i_1 gives independently the factor q + p u_0 = Z_0 in the mean, every letter between i_r and i_{r+1} gives Z_r,
letters after i_k give 1. Sum over (i_r), take the difference y minus x, multiply by prod Z_r.

**Step 2 (geometry).** Let |Z|<1, w = (1+Z)/(1-Z), u = (Z-q)/p. Then 1-|Z|^2 = 4 Re w/|w+1|^2. As Z-q = (pw-(1+q))/(w+1) and p+1+q = 2,
p^2|w+1|^2 - |pw-(1+q)|^2 = 2p(p+1+q) Re w + p^2-(1+q)^2 = 4p Re w - 4q, so 1-|u|^2 = 4(p Re w - q)/(p^2|w+1|^2). Hence
Re w >= 2q/p implies 1-|u|^2 >= 2 Re w/(p|w+1|^2) = (1-|Z|^2)/(2p) > 0.   (2)

**Step 3 (one strip).** R := 2q/(p kappa) > 0. On -1/2 <= Re v <= R put w_r(v) = (1+v) xi_r + i zeta_r, Z_r(v) = (w_r(v)-1)/(w_r(v)+1).
Re w_r(v) = (1+Re v) xi_r > 0, so |Z_r(v)| < 1, Z_r is analytic, Z_r(0) = Z_r*. Since |w_r(v)+1| <= |w_r+1| + |v| xi_r <= (1+|v|)|w_r+1|,
1-|Z_r(v)|^2 >= (1+Re v)(1-|Z_r*|^2)/(1+|v|)^2.   (3)

**Step 4 (the two sides).** Left, Re v = -1/2: the coefficients of F are 0, 1 or -1; geometric series and (3) give
|F(Z(v))| <= prod |Z_r(v)|/(1-|Z_r(v)|) <= prod 2/(1-|Z_r(v)|^2) <= 4^k (1+|v|)^{2k} e^{W'}.
Right, Re v = R: Re w_r(v) >= R kappa = 2q/p, so (2) holds for u_r = (Z_r(v)-q)/p. By (1), |Z_r(v)| < 1 and geometric series in u_r,
|F(Z(v))| <= p^{-k} |G(u)| <= p^{-k} eps prod 1/(1-|u_r|) <= p^{-k} eps prod 2/(1-|u_r|^2) <= eps prod 4/(1-|Z_r(v)|^2) <= eps 4^k (1+|v|)^{2k} e^{W'}.
(The factor p^{-k} is cancelled by (2), and no factor n^k appears because the series is summed away from |u_r| = 1.)

**Step 5 (three lines).** g(v) = F(Z(v))/(2+v)^{2k} is analytic and bounded on the strip (F is a polynomial, |Z_r(v)|<1, |2+v|>=3/2). There
|2+v|^2 = |v|^2+4+4Re v >= 1+|v|^2 >= (1+|v|)^2/2. So |g| <= 8^k e^{W'} on the left side and |g| <= eps 8^k e^{W'} on the right side.
The three lines theorem at v = 0 (weights 2R/(2R+1) and 1/(2R+1)) gives |g(0)| <= 8^k e^{W'} eps^{1/(2R+1)}; in particular eps > 0
(for eps = 0 the theorem with arbitrarily small positive numbers in place of eps would give g(0) = 0), because |g(0)| = 4^{-k}|F(Z*)| >= 4^{-k} e^{-a} > 0. So log(1/eps) <= (2R+1)(a + W' + k log 32). Finally W' <= W, a + W >= 0 (as
e^{-a} <= |F(Z*)| <= prod |Z_r*|/(1-|Z_r*|) <= e^W), log 32 < 3.5 and 2R+1 <= 4(1+q/(p kappa)):
log(1/eps) <= 14 (1 + q/(p kappa)) (a + k + W).  QED

## 2. Lemma A — PROVED, level 1
Put om(v) = 1/(pi(1+v^2)); mu has the density om(t-w).

**Step 1 (matching of the Cauchy mass, [UB2, Lemma 3.2]).** Let r > 0. Pairs (v, v-r) get the density h(v), where
h(v) = sum_{m>=0} (-1)^m om(v+mr) for v >= r/2,  h(v) = sum_{m>=0} (-1)^m om(v-r-mr) for v < r/2.
The terms decrease in modulus (|v+mr|, resp. |v-r-mr|, increases with m), so h >= 0. Claim: h(v)+h(v+r) <= om(v) for all v
(v is the upper point of one pair and the lower point of one pair). For v >= r/2 and for v < -r/2 the series telescope and there is
equality. For -r/2 <= v < r/2, om(v)-h(v)-h(v+r) = sum_{j in Z} (-1)^j om(v+jr) =: rho(v). The transform of om is e^{-|xi|}; the Poisson
formula with period 2r, minus its translate by r, gives with tau = e^{-pi/r}, a = pi v/r, |a| <= pi/2:
rho(v) = (2/r) sum_{m>=0} tau^{2m+1} cos((2m+1)a) = (2/r) Re[ tau e^{ia}/(1-tau^2 e^{2ia}) ] = (2/r) tau(1-tau^2) cos a/|1-tau^2 e^{2ia}|^2 >= 0.
This proves the claim. Integration: 2 int h = 1 - int_{-r/2}^{r/2} rho = 1 - (4/pi) sum_{m>=0} (-1)^m tau^{2m+1}/(2m+1) = 1 - (4/pi) arctan(e^{-pi/r}),
decreasing in r. For r <= 2.12: e^{-pi/2.12} < 0.22721, arctan(0.22721) < 0.22721 - 0.22721^3/3 + 0.22721^5/5 < 0.22343, so 2 int h > 0.7155.

**Step 2 (part (i)).** Let r = |y| > 0, t = w+v, t' = w+v-r. Let A be the set of v with |t|,|t'| <= 2600. By the claim of Step 1,
int_{A^c} h <= int_{|w+v|>2600} (h(v)+h(v+r)) dv <= mu(|t|>2600) <= (1/pi)(1/(2600-w)+1/(2600+w)) < 0.000245, so 2 int_A h > 0.7155-0.00049 > 0.715.
Again by the claim, int_A (g(w+v)+g(w+v-r)) h(v) dv <= int g(w+v)(h(v)+h(v+r)) dv <= int g dmu = G. So for some v in A
g(t)+g(t') <= G/int_A h <= 2G/0.715 = R. For y = r take (t,t'), for y = -r take (t',t). For y = 0 the same argument works with the pairs (v,v)
and h = om/2 (then 2 int h = 1).

**Step 3 (part (ii)).** Put c = 2.895, J = [-2.12, 2.12], M = mu(J). G <= 1.002 gives R <= 2.803 < c. Suppose that no lambda exists: for every
lambda in J either g > c, or g <= c and q > 2c - R - max(g,R). Then for every lambda in J
q + (2-2R/c) g >= 2c - 2R.   (4)
Indeed: if g > c, the left side is >= (2-2R/c)c = 2c-2R. If g <= R, q > 2c-2R. If R < g <= c, the left side exceeds
2c-R-g+2g-2Rg/c = 2c-2R + [R(1-g/c) + g(1-R/c)] >= 2c-2R.
Integrate (4) over J and use int_J q dmu <= 1.002-G, int_J g dmu <= G: 1.002 - G + (2-2R/c)G >= (2c-2R)M.   (5)
Here M = (arctan(2.12-w)+arctan(2.12+w))/pi is even in w and decreasing in |w|, so M >= (arctan 0.1177 + arctan 4.1223)/pi > 0.4615; as 2c-2R > 0
we may put 0.4615 for M in (5). With R = 2G/0.715 (5) becomes 1.002 >= f(G),
f(G) = 5.79*0.4615 - (1 + (4/0.715)*0.4615) G + (4/(0.715*2.895)) G^2 >= 2.67208 - 3.58182^2/(4*1.93243) > 1.012 for all real G. Contradiction. QED
(The numerical facts 0.7155, 0.000245, 0.4615, 1.012 were also verified in exact rational arithmetic. In (i) the reserve is only 0.00004: with
2.12 the tail bound 2600 is really needed. The bound 50 for g, q is not needed.)

## 3. Lemma B — PROVED, level 1 (only U >= 1 is used, not U <= e^{0.001E})
**Step 1 (choice of g and q).** N(t) = max(|F_1(t)|,|F_2(t)|) <= U, D(t) = |F_2(t)-F_1(t)| <= 2N(t). Put g(t) = min{50, E^{-1} log(U/N(t))}
(50 if N(t)=0) and q(t) = min{50, E^{-1} log(2N(t)/D(t))} (50 if D(t)=0). They are measurable with values in [0,50]. The integral in the
hypothesis is finite and its integrand is >= -log 2, so D > 0 almost everywhere, and there g+q <= E^{-1}(log(U/D)+log 2). Hence
int (g+q) dmu <= 1.001 + (log 2)/E <= 1.002, and Lemma A applies; it gives R = 2G/0.715 <= 2.803, pairs for every |y| <= 2.12, and lambda.
All values of g, q supplied by Lemma A are <= 5.79 < 50, so at these points the minimum is not the number 50, i.e. N = U e^{-gE} and
D(lambda) = 2N(lambda) e^{-q(lambda)E}, N(lambda) > 0.

**Step 2 (assumption to be refuted).** Call a product prod F_j(t_r)^{(s_r)} with 1 <= m <= 4, |t_r| <= 2600, |sum s_r t_r| <= b admissible. Suppose that
for every admissible product the values for j = 2 and j = 1 differ by less than eps := e^{-5.8E}.
(a) If |t| <= 2600 and g(t) <= 2.895, then |F_1(t)| >= N(t)/2: the product F_j(t) conj F_j(t) is admissible, so | |F_2(t)|^2-|F_1(t)|^2 | < eps, while
N(t)^2 >= U^2 e^{-5.79E} >= e^{0.01E} eps >= 4 eps/3. This applies to t = lambda and to both points of every pair (there g <= R < 2.895).

**Step 3 (chain of numbers of modulus close to 1).** Let J >= 1 be the least integer with J b >= |lambda|, y_i = i lambda/J. Then |y_i-y_{i-1}| <= b and
J <= 1+2.12/b <= e^{0.001E}. For 0 < i < J let (t_i,t_i') be the pair of Lemma A(i) for y = y_i. For j = 1,2 put
P_j^0 = 1,  P_j^i = F_j(t_i) conj F_j(t_i') (0<i<J),  P_j^J = F_j(lambda);  z_i = P_2^i/P_1^i.
By (a) and U >= 1: |P_1^i| >= N(t_i)N(t_i')/4 >= e^{-RE}/4 for 0<i<J and |P_1^J| >= N(lambda)/2 >= e^{-g(lambda)E}/2. Put
xi = 16 eps exp((R+max(R,g(lambda)))E).
P_j^i conj P_j^{i-1} (1 <= i <= J) is an admissible product: at most 4 factors, sum of the signed frequencies y_i - y_{i-1}. Division by
P_1^i conj P_1^{i-1} gives |z_i conj z_{i-1} - 1| <= eps/|P_1^i P_1^{i-1}| <= xi in all cases (2 or 4 or 3 factors, or 1 factor if J = 1; R >= 0).
For 0<i<J, |P_j^i|^2 is admissible (4 factors, frequency 0), so | |z_i|^2-1 | <= 16 eps e^{2RE} <= xi; for i = 0 it is 0.
As q(lambda) >= 0, Lemma A(ii) gives R+max(R,g(lambda)) <= 5.79, so xi <= 16 e^{-0.01E} <= 16 e^{-100} < 1/4 and |z_{i-1}| >= 1/2 for 1<=i<=J. So
|z_i - z_{i-1}| = | z_i conj z_{i-1} - |z_{i-1}|^2 | / |z_{i-1}| <= 4 xi,   |z_J - 1| <= 4 J xi.

**Step 4 (contradiction).** D(lambda) = |F_1(lambda)| |z_J-1| <= 4J xi N(lambda) = 64 J N(lambda) exp((-5.8+R+max(R,g(lambda)))E). By Lemma A(ii)
D(lambda) = 2N(lambda) e^{-q(lambda)E} >= 2N(lambda) exp((-5.79+R+max(R,g(lambda)))E). So 2e^{0.01E} <= 64J <= 64e^{0.001E}, e^{0.009E} <= 32, E < 386,
against E >= 10^4. QED

Remark (why 5.8). The chain costs 2R or R+g(lambda), the signal at lambda costs q(lambda) beyond N(lambda): the condition is
q + R + max(g,R) < 5.8 and 2g < 5.8, exactly Lemma A(ii). [UB2, Lemmas 3.3-3.5] adds the worst cases of these numbers separately (7.94).

## 4. Proposition 5.1 (one multiscale step, two words) — PROVED, level 1
**Setting.** x != y in {0,1}^n, d = first place with x_d != y_d, Delta[P] = P(y)-P(x) for polynomials P in the letters X_1..X_n (complex
coefficients). Delta[P] = 0 if P uses only places < d. A feature of order k with parameters z_h = e^{-a_h+i th_h}, a_h > 0 (1<=h<k):
f_j = sum_{i_1<...<i_k=j} X_{i_1}...X_{i_k} prod_h z_h^{i_{h+1}-i_h}, H_f = prod_h (1+1/a_h), S_f(s,om) = sum_{j=1}^n Delta[f_j] e^{(-s+i om)(j-d)}.
The sum of the moduli of the coefficients of f_j is <= prod 1/(e^{a_h}-1) <= H_f, so |f_j(word)| <= H_f and |Delta[f_j]| <= H_f; terms j < d vanish.

**Statement.** There are absolute constants 0<beta,eta_0<1, C_0,C_1>=1 such that: if 0<S<=4, 0<S'<=min{1,eta_0 S}, beta S<=s<=S, |om|<=2.002s,
|S_f(s,om)| >= e^{-E} and E >= C_0(1+k log(2k)+log H_f+log(1/S')), then some feature f' of order k', 1<=k'<=4k, has
|S_{f'}(s',om')| >= e^{-5.84E}, beta S'<=s'<=S', |om'|<=2.002s', H_{f'} <= H_f^4 (1+1/(beta S'))^3, and there are 1<=m<=4 lists, each equal to
(z_1..z_{k-1}) or its conjugate, and at most m-1 added parameters e^{-a+i th} with a >= beta S', |th| <= C_1 S, such that every parameter of f' is a
nonempty product of at most one entry of each list and at most one added parameter. (= [UB2, Prop. 3.1] with 5.84 for 7.98; the evaluation at y is
a positive moment functional of every order, so the condition 4k <= D is void.)

**Order of the constants.** rho = 1/2.002, d_0 = 1-4rho^2 > 0.0019, c_1 = d_0/2, C_4 = 3+(4+rho)^2(1+8rho^2/d_0), C_1 = 7804; then K with c_1K^2/1024 >= 30;
then beta <= 1/4 with C_4K^2 beta^2/2 <= 0.001; then eta_0 = min{1/2, beta K/50000}; at last C_0. Put sig = K E^{1/2}/S', b = beta S',
W(l) = exp(-l^2/(2 sig^2)). Since S' <= 1, for C_0 large: E >= 10^4, and the logarithms of 3H_f(1+1/b), 6H_f(1+sig), 3.2+9/b, (4k)^{4k}, H_f^4(1+1/b)^4 and
of (1+rho)(2/c_1)^2 are all <= 0.001E (they are <= C(1+k log(2k)+log H_f+log(1/S')) + log E).

**Step 1 (window, [UB2, (3.5)-(3.9)]).** A(t) = sum_{j=1}^n f_j W(j-d) e^{it(j-d)}. Its value at any word is <= H_f sum_{l in Z} W(l) <= H_f(1+sig sqrt(2pi)) <= 3H_f(1+sig) =: U, U >= 1.
P(z) := sum_{j>=d} Delta[f_j] W(j-d) z^{j-d}, so P(e^{it}) = Delta[A(t)]. Claim: |P(e^{-s_1+i om})| >= e^{-E}/2 for some s_1 with |s_1-s| <= 10^{-4}s.
Proof. Let V be normal, mean 0, variance sig^{-2}, D = 10^{-4}. W(l) E e^{Vl} = 1, so S_f(s,om) = E P(e^{-s+V+i om}). Moreover (tilting)
W(l) E[e^{Vl}; |V|>Ds] = Pr(|V+l/sig^2|>Ds) <= 2exp(-D^2s^2sig^2/8) if 0<=l<=Ds sig^2/2, and <= 1 otherwise. So the part |V|>Ds of the mean is at most
H_f sum_l e^{-sl} Pr(...) <= H_f(1+1/s)(2e^{-D^2s^2sig^2/8}+e^{-Ds^2sig^2/2}). As s sig >= beta S K E^{1/2}/S' >= (beta K/eta_0)E^{1/2} >= 50000 E^{1/2}, both
exponents are >= 3E, and 1/s <= 1/b; the part is <= 3H_f(1+1/b)e^{-3E} <= e^{-2E}. So sup_{|v|<=Ds}|P(e^{-s+v+i om})| >= e^{-E}-e^{-2E} >= e^{-E}/2.

**Step 2 (Poisson-Jensen, [UB2, (3.10)-(3.11)]).** P is not 0. For a polynomial log|P(z)| <= Poisson integral of log|P| on the circle, |z|<1. The density
s_1/(pi(s_1^2+(t-om)^2)) has the Fourier coefficients e^{-s_1|j|+i om j}, so its 2pi-periodization is the Poisson kernel of the point e^{-s_1+i om}. So
int log(U/|Delta[A(t)]|) s_1 dt/(pi(s_1^2+(t-om)^2)) <= log U - log|P(e^{-s_1+i om})| <= E + log(2U) <= 1.001E.   (6)

**Step 3 (balanced product; replaces [UB2, Lemmas 3.3-3.5]).** Use Lemma B with F_1(tau) = value of A(s_1 tau) at x, F_2(tau) = value at y, w = om/s_1,
|w| <= 2.002/0.9999 < 2.0023, U from Step 1, and b_0 = min{1, b/s_1} for its b. Substituting t = s_1 tau in (6) gives its integral hypothesis;
log(1+2.2/b_0) <= log(3.2+2.2 s_1/b) <= log(3.2+9/b) <= 0.001E as s_1 <= 4.001; E >= 10^4. Result: 1<=m<=4, signs s_r, reals tau_r; put
t_r = s_r s_1 tau_r. Then |t_r| <= 2600*1.0001 S <= 2601 S, |t_1+...+t_m| <= b, and the polynomial G = prod_r A_r, A_r = sum_j f_j^{(r)} W(j-d) e^{it_r(j-d)}
(f^{(r)} = f if s_r = 1, and f^{(r)} = the feature with the conjugate parameters if s_r = -1) satisfies |Delta[G]| >= e^{-5.8E}.   (7)

**Step 4 (Gaussian contour, [UB2, (3.19)-(3.27)]).** For u in R^m let Om = sum_r (u_r+t_r), v_r = b+iu_r (r<m), v_m = -mb-rho|Om|+iu_m,
dnu(u) = (sig/sqrt(2pi))^m exp((sig^2/2) sum v_r^2)(1+i rho sgn Om) du. Claim: for all integers l_1,...,l_m
prod_r W(l_r) = int exp(sum_r v_r l_r) dnu(u).   (8)
Proof. W(l) = (sig/(i sqrt(2pi))) int_{iR} exp(sig^2v^2/2+vl) dv (Gauss integral). The integrand is entire. For r<m shift the line to Re v = b. For r = m
and fixed u_1..u_{m-1} replace iR by the graph u_m -> v_m(u), on which dv = i(1+i rho sgn Om) du_m; on the horizontal segments at height T between
both paths |Re v| <= rho|T|+const, so the modulus is <= exp(-sig^2(1-rho^2)T^2/2+O(|T|+1)) -> 0. Multiply the m formulas; (9) below gives absolute
convergence. (Also checked numerically for m = 2, 3: agreement to 1e-14.)
Size of nu: |t_1+..+t_m| <= b, m <= 4, so |Om| <= 2|u|+b and sum_r (Re v_r)^2 = (m-1)b^2+(mb+rho|Om|)^2 <= 3b^2+(2rho|u|+(4+rho)b)^2 <= (1-c_1)|u|^2+C_4b^2
by (X+Y)^2 <= (1+e)X^2+(1+1/e)Y^2 with e = d_0/(8rho^2) (then (1+e)4rho^2 = 1-d_0/2). Since sig b = K beta E^{1/2},
|dnu| <= (1+rho)(sig/sqrt(2pi))^m exp(C_4K^2 beta^2E/2 - c_1 sig^2|u|^2/2) du.   (9)
Integration: ||nu|| <= (1+rho)c_1^{-m/2} e^{0.001E} <= e^{0.002E}. Let B = {max|u_r| <= S'/16}. Outside B, c_1 sig^2|u|^2/4 >= c_1K^2E/1024 >= 30E, so
|nu|(B^c) <= (1+rho)(2/c_1)^{m/2} e^{0.001E-30E} <= e^{-29E}.   (10)
Rewriting: with g_r := v_r+it_r (r<=m) and j_1<=...<=j_m, sum_r g_r(j_r-d) = (sum_r g_r)(j_m-d) - sum_{r<m}(g_1+..+g_r)(j_{r+1}-j_r), where
sum_r g_r = -s'+i Om with s' = b+rho|Om|, and g_1+..+g_r = rb+i sum_{l<=r}(u_l+t_l) for r<m. So the factor is e^{(-s'+i Om)(j_m-d)} times links
zeta_r^{j_{r+1}-j_r}, zeta_r = exp(-rb-i sum_{l<=r}(u_l+t_l)), 1<=r<m.   (11)
Always s' >= b, |Om| <= 2.002 s', damping rb >= b. For u in B: |Om| <= (1/4+beta)S', so beta S' <= s' <= (beta+rho(beta+1/4))S' <= S', and the angle of zeta_r is at most
3(2601S+S'/16) <= C_1 S.

**Step 5 (interleavings, [UB2, Section 3.5 and (3.29)]).** Expand Delta[G] over m increasing k-tuples (copies). An interleaving II is the weak order type of the
mk labelled places; there are at most (mk)^{mk} <= (4k)^{4k} <= e^{0.001E}. Fix II, number the copies so that their end points satisfy j_1<=...<=j_m, use (8)
(times e^{i sum t_r(j_r-d)}) and (11). Let i_1<...<i_v = j_m be the distinct places, 1<=v<=mk. Graph on them: the k-1 inner edges of every
copy (weights z_h or conj z_h to the power of the length) and the links j_r -> j_{r+1} (weight zeta_r; a link of length 0 has weight 1 and is
dropped). An edge of weight z and length L crosses consecutive gaps with sum L, so z^L = product of z^{gap} over the crossed gaps. So the
total weight is e^{(-s'+i Om)(i_v-d)} prod_{a<v} (z'_a)^{i_{a+1}-i_a}, z'_a = product of the parameters of the edges crossing the gap a. The graph is
connected (every copy is a path to its end point, the links join the end points), so every gap is crossed and |z'_a| < 1. The inner edges of one
copy do not overlap, nor do the links: z'_a has at most one factor of each copy and at most one zeta_r. By X_i^2 = X_i the letters give
X_{i_1}...X_{i_v}, and the tuples of type II are exactly all i_1<...<i_v in [n]. Summation over them gives, for the feature f^{II,u} of order v with
parameters z'_a (finite sums, absolutely convergent integrals),
Delta[G] = sum_{II} int S_{f^{II,u}}(s'(u),Om(u)) dnu_{II}(u).   (12)

**Step 6 (height, [UB2, Lemma 3.6, (3.28), (3.30)]).** There is an injective map gap a -> edge e(a) such that e(a) crosses a: take a spanning tree with its v-1
edges, M_{e,a} = 1 if e crosses a, else 0. If Mg = 0, then y_1 = 0, y_{a+1} = y_a+g_a is equal at both ends of every tree edge, hence constant, g = 0; so
det M != 0 and some term of its expansion is not 0. The damping of z'_a is the sum of those of the crossing edges, so it is at least that of
e(a). Therefore H_{f^{II,u}} <= prod_{all edges}(1+1/a_e) <= H_f^m (1+1/b)^{m-1} <= H_f^4(1+1/b)^3, and for all u, since s' >= b and terms j<d vanish,
|S_{f^{II,u}}(s',Om)| <= H_f^4(1+1/b)^3 sum_{l>=0} e^{-bl} <= H_f^4(1+1/b)^4 <= e^{0.001E}.   (13)

**Step 7 (conclusion).** If |S_{f^{II,u}}(s',Om)| < e^{-5.84E} for all II and all u in B, then by (10), (12), (13) |Delta[G]| <=
e^{0.001E}(e^{0.002E-5.84E} + e^{0.001E-29E}) < e^{-5.83E} + e^{-28E} < e^{-5.8E}, against (7). So some II and u in B give f' = f^{II,u}, k' = v <= 4k, s' = s'(u),
om' = Om(u) with |S_{f'}(s',om')| >= e^{-5.84E}; the bounds for s', om' and the angles are at the end of Step 4, the height is in Step 6, the
structure of the parameters in Step 5.  QED

## 5. Proposition S — PROVED, level 1
Constants in this order: beta, eta_0, C_0, C_1 from Proposition 5.1; al = 0.001; J_* = 3000 (al J_* = 3); H = J_*+3; eta = min{eta_0, 1/4, 1/e, 4^{-(H+2)/J_*}};
then C_5, c_2; at last C. C also denotes absolute constants that change from line to line. nu_0 := 5.84.
Q = 1+log(1/q_*) >= 1, Y = 1+(log n)/Q, so QY = Q+log n <= 1+2log n <= 4 log n. Y <= 2X: equality Y = X if q >= 1/n, and Y < 2 if q < 1/n.
h = ceil(log_2 Y)+H, D = 4^h <= 4^{H+1}Y^2, A_0 = Q+log Y >= 1.

**Step 1 (scales, [UB2, (4.3)-(4.5)]).** th = eta q_* Y^{-al} < 1, S_0 = 4, S_j = th S_{j-1} min{1, D S_{j-1}} (1<=j<=h).
(a) S_j <= eta S_{j-1}, so 0 < S_j <= min{1, eta_0 S_{j-1}}.
(b) S_h <= 1/n. With tau_j = D S_j: tau_j = th tau_{j-1} min{1,tau_{j-1}}, tau_0 <= 4^{H+2}Y^2, so tau_{J_*} <= th^{J_*} tau_0 <= 4^{H+2} eta^{J_*} Y^{2-3} <= 1. For j > J_*
tau_j = th tau_{j-1}^2, so tau_h <= th^{2^{h-J_*}-1}; 2^{h-J_*} >= 8Y, log(1/th) >= 1+log(1/q_*) = Q; tau_h <= e^{-Q(8Y-1)} <= e^{-Q(Y-1)} = 1/n, S_h <= tau_h.
(c) log(1/S_j) <= C 2^j A_0: log(1/th) <= C A_0, and max{0,log(1/S_j)} <= log(1/th)+2max{0,log(1/S_{j-1})} because D >= 1.

**Step 2 (iteration, [UB2, (4.6)-(4.8)] with 5.84).** Let d be the first place with x_d != y_d. Claim: with E_j = C_5 A_0 nu_0^j there is for 0<=j<=h a feature f^{(j)} of
order k_j <= 4^j and s_j, om_j with beta S_j <= s_j <= S_j, |om_j| <= 2.002 s_j, |S_{f^{(j)}}(s_j,om_j)| >= e^{-E_j}, log H_{f^{(j)}} <= C 4^j A_0.
j = 0: f_i = X_i, s_0 = 4, om_0 = 0: |S| >= 1-sum_{r>=1}e^{-4r} > 1/2. Step j-1 -> j: Proposition 5.1 with S = S_{j-1}, S' = S_j, E = E_{j-1}. Its
hypothesis: C_0(1+k_{j-1}log(2k_{j-1})+log H+log(1/S_j)) <= C(1+j4^{j-1}+4^{j-1}A_0+2^jA_0) <= E_{j-1} for C_5 large, since
j(4/nu_0)^{j-1} and 2^j/nu_0^{j-1} are bounded. The signal is >= e^{-nu_0E_{j-1}} = e^{-E_j}, and log H_{f^{(j)}} <= 4log H_{f^{(j-1)}}+3log(1+1/(beta S_j)) <=
4log H_{f^{(j-1)}}+C2^jA_0, which sums to C4^jA_0 with a constant that does not depend on C_5.
Let f = f^{(h)}, k = k_h, s = s_h, om = om_h, z_1..z_{k-1} its parameters. k <= D, s <= 1/n, and k <= n because the signal is not 0.

**Step 3 (sector, [UB2, (4.9), Lemma 4.1]).** Call elementary: all added parameters of the h steps, and z_0 = e^{-s+i om}. An added one of
step j has a >= beta S_j = beta th S_{j-1}min{1,D S_{j-1}} and |ang| <= C_1S_{j-1}, so a >= (beta th/C_1^2) min{|ang|, D ang^2}. With
gam = c_2 q_* Y^{-al}, c_2 = beta eta/(3C_1^2), all elementary parameters e^{-a+i ang} satisfy a >= gam min{|ang|, D ang^2} (for z_0: s >= |om|/2.002 and gam <= 1/3).
The parameters of f^{(j)} are products of at most N_j elementary ones or their conjugates, N_0 = 0, N_j <= 4N_{j-1}+1, N_j <= (4^j-1)/3.
So Z_0* := z_0 and Z_r* := z_r z_0 (1<=r<k) are nonempty products of at most (4^h-1)/3+1 <= D factors. Claim: Re((1+Z_r*)/(1-Z_r*)) >= 0.09 gam =: kappa.
Proof. Let z = e^{-T+i psi} be a product of at most D factors with a_j >= gam min{|ang_j|, D ang_j^2}. Let U_1, V_1 be the sums of |ang_j| over |ang_j| >= 1/D and
over |ang_j| < 1/D. By Cauchy-Schwarz T >= gam(U_1+V_1^2) >= (gam/2)min{1,(U_1+V_1)^2} >= (gam/2)min{1,psi^2}. If T <= 1: 1-|z|^2 >= 0.86T and
|1-z|^2 <= T^2+min{4,psi^2} <= T+8T/gam <= 9T/gam; the quotient (1-|z|^2)/|1-z|^2 is >= 0.09gam. If T > 1 it is >= (1-e^{-2})/4 > 0.09gam.

**Step 4 (transfer to the trace, [UB2, (4.10)-(4.13)]; Lemma C instead of [UB2, (4.15)-(4.22)]).** Let F be the polynomial of Lemma C for this k. At Z* the powers of z_0
telescope: F(Z*) = sum_i Delta[X_{i_1}...X_{i_k}] z_0^{i_k} prod z_r^{i_{r+1}-i_r} = z_0^d S_f(s,om), and |z_0|^d = e^{-sd} >= 1/e. So |F(Z*)| >= e^{-a}, a = E_h+1.
|Z_r*| < 1. With dampings a_r of z_r, 1/(1-|Z_r*|) <= 1+1/(a_r+s), so W = sum_r log(1/(1-|Z_r*|)) <= log H_f+log(1+1/(beta S_h)) <= C 4^h A_0.
kappa = 0.09 gam = 0.09 c_2 q_* Y^{-al} and q <= q_* give 1+q/(p kappa) <= C Y^{al}/p. Lemma C yields a set I with |I| = k <= D = 4^{ceil(log_2 Y)+H} and
log(1/|E_x T_I-E_y T_I|) <= C p^{-1}Y^{al}(E_h+1+k+W) <= C p^{-1}Y^{al}A_0(5.84^h+4^h) <= C p^{-1} Y^{al+log_2 5.84} A_0.
Here 5.84^h <= 5.84^{H+1}Y^{log_2 5.84}, log_2 5.84 < 2.546, A_0 <= Q(1+log Y), QY <= 4log n. Therefore
log(1/|E_x T_I-E_y T_I|) <= C p^{-1}(QY) Y^{1.547}(1+log Y) <= C p^{-1}(log n) Y^{1.55} <= C p^{-1}(log n) X^{1.55},
because Y^{-0.003}(1+log Y) is bounded on [1,oo) and Y <= 2X. A larger C makes the inequality strict (p^{-1}(log n)X^{1.55} >= log 2).  QED
(The term k log(n/p) of [UB2, (4.22)], which is of order Y^2 log n, is what Lemma C removes; the rest is governed by log_2 5.84 - 1 < 1.546.)

## 6. Theorem M — PROVED, level 1
q = 0: the trace is x, T(n,0,delta) = 1, log T = 0. Let 0 < q < 1, Gam = p^{-1}(log n)X^{1.55}, e_0 = exp(-C Gam) with C from Proposition S, D as there.
For 0 < delta < 1 take N = ceil(2 e_0^{-2} log(2^{n+1}/delta)) independent traces. For every nonempty I in {1..n} with |I| <= D (fewer than 2^n sets) let t_I be
the empirical mean of T_I (a variable with values 0, 1). Hoeffding: P(|t_I-E_xT_I| >= e_0/2) <= 2exp(-N e_0^2/2) <= delta 2^{-n}. So with probability
>= 1-delta all these deviations are < e_0/2 (event Good). Output the first word z in {0,1}^n (lexicographic order) with |t_I-E_zT_I| < e_0/2 for all I,
and 0^n if there is none. On Good the word x is admitted; if y != x were admitted, |E_xT_I-E_yT_I| < e_0 for all I with |I| <= D, against
Proposition S. So the output is x on Good, T(n,q,delta) <= N, and
log T(n,q,delta) <= 2C Gam + log(2(n+1)log 2 + 2 log(1/delta) + 1).
For delta = 1/3 the last term is <= C log n <= C Gam (n >= 2, X >= 1, p <= 1): log T(n,q,1/3) <= C(1-q)^{-1}(log n)X(n,q)^{1.55}.
For fixed q, delta in (0,1) and n >= 3: X <= 1+log n <= 2log n, so log T(n,q,delta) <= C_{q,delta}(log n)^{2.55}.  QED

## 7. Second reading, checks, limits (finished 2026-12-29 19:26 PST)
- Second reading of all parts against the PDF of [UB2] done; the order of the constants is: numerical constants of Lemma A -> K -> beta -> eta_0 -> C_0 (C_1 = 7804
  independent) -> H, eta -> C_5, c_2 -> C of Proposition S -> C of Theorem M. No constant depends on n, q, x, y.
- Small checks (scripts in n203_blind_code/): exact rational arithmetic for Lemma A (0.71504 > 0.715; M >= 0.46153; min f = 1.01233 > 1.002); identity (1) of
  Lemma C and the formula for 1-|u|^2 by enumeration of all deletion patterns (defect 7e-16); contour identity (8) with (11) for m = 2, 3 (defect 2e-14);
  the merging of copies in Step 5 of part 4 by enumeration, (m,k) = (2,2), (2,3), (3,2), (3,1), (4,1) (defect 3e-15).
- Hypotheses that are not needed: U <= e^{0.001E} in Lemma B; the bound 50 in Lemma A; in Lemma C only sets I with exactly k elements occur.
- Tight places: Lemma A(i), where 0.71504 is compared with 0.715 (correct, but 2.12, 2600 and 0.715 cannot be changed separately), and the
  exponent log_2 5.84 + 0.001 - 1 = 1.54697 < 1.55.
- The proofs of 5.1 and S are for two words (Delta = difference of two evaluations). Lemma B uses this: z_i are numbers of modulus close to 1.
  Nothing is claimed here for general positive moment functionals, so the running-time theorem of [UB2] is not improved by this argument.
- Not checked: Section 5 of [UB2] (decoder), which is not used; novelty and priority.
