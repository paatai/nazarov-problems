Curated by Paata Ivanisvili

# N054, 7U: Theorem U (canonical embeddings of a comb, uniqueness): blind reconstruction

Input: blind_inputs/n054_7U_blind_statements.md (md5 66a61ca8a89bd527c381fdf12e4cfcc2) and my own report n054_7B_blind_reconstruction.md (quoted as [7B]; from it only the existence of one embedding, (B1'), and the area formula, Lemma 2 (a)). No other file about this theorem was opened. Finished: 2026-12-30 06:17 PT. No level 2 request was needed.

| part | verdict | level |
|---|---|---|
| (a) canonical embeddings P^t | PROVED (section 2; existence of one embedding from [7B]) | 1 |
| (b) extremal property (0.2) | PROVED (section 3) | 1 |
| (c) uniqueness, five equivalent conditions | PROVED (section 4) | 1 |
| (d) solutions | PROVED (section 5, uses [D]) | 1 |
| (e) unbounded J, sufficient condition | PROVED (section 6) | 1 |

Order: 1 preparations; 2 (a); 3 (b); 4 (c); 5 (d); 6 (e); 7 remarks.

## 1. Preparations

Notation: Om_C = {(u,v) : v in C, H(v) < u < c} for a class C of level c; S_C = the circle that C becomes when its gaps are removed; q = e^{-(u+iv)/m}. In sections 1-5 J <= B; so for u > B S is the only class, and functions in WW are W^{1,2}_loc functions on the cylinder {u > B}.

**1.1 Rules in WW.** (i) If w_1,...,w_k in WW and psi is C^1 with bounded gradient on the range of (w_1,...,w_k) on {u < c} for every c, then psi(w_1,...,w_k) is in WW with the chain rule for d_u, d_v; the same for max(w,M), min(w,M), and for products of functions in WW that are bounded on each {u < c}. ((W4) is clear.) (ii) *Localization.* Let C be a class of level c, w in WW, w(c,v) = 0 for a.e. v in C. Then 1_{Om_C}w is in WW, with the gradient 1_{Om_C}grad w: a class of a level u < c is contained in C or disjoint from C (up to null sets), and v in C iff tau(v) in C (v not in A), by (G2). If C is a class of level c and chi is a Lipschitz function on R with chi = 0 on [c,oo), then 1_{v in C}chi(u) is in WW if int chi'^2 < oo, with D = |C| int chi'^2.

**1.2 Embeddings.** Let Z be an embedding of a comb with (T0). By [7B, Lemma 2 (a)] ((T0), (E2), approximate differentiability, area formula) and (E3) there is a Borel set, called Z(Om), with
(1.1) int int phi(Z)|Z_u|^2du dv = int_{Z(Om)}phi dA for all Borel phi >= 0,
and Z is injective on a set of full measure. Preimages of null sets are null sets (Z_u is not 0 a.e., [LB]).

**1.3 Lemma A.** If f in W^{1,2}_loc(C), then f o Z (suitable version) is in WW, with w_u = <grad f(Z),Z_u>, w_v = <grad f(Z),iZ_u>, and D_c(f o Z) = int_{Z({u<c})}|grad f|^2dA.
*Proof.* Let f_j be mollifications of f with ||grad f_j-grad f||_{L^2(B(0,j))} <= 2^{-j}, f_j -> f a.e., and rho = sum_j 1_{B(0,j)}|grad f_j-grad f| (in L^2(C), since the j-th term has a norm <= 2^{-j}); (E3) gives int int_{u<c}rho(Z)^2|Z_u|^2 < oo for all c, because Z is bounded on {u < c}. So for a.e. v int rho(Z)|Z_u|du < oo on bounded intervals of (H(v),oo), up to the end H(v) if v is not in A; and for a.e. (u,v) f_j(Z) -> f(Z). Hence f_j(Z(.,v)) converges locally uniformly on (H(v),oo), and up to the end if v is not in A, to an absolutely continuous function with the derivative <grad f(Z),Z_u>. Its limit at H(v) is lim f_j(e(v)); so (E4') gives (W4). In the same way for a.e. u f_j(Z(u,.)) converges uniformly on S_C for every class C of level u, which gives (W2). (W3) and the last formula follow from (1.1). []

**1.4 Lemma B (conjugates).** Let Z be an embedding, a, b real measurable functions on Omega with int int_{u<c}(a^2+b^2) < oo for all c and int int(a (f o Z)_u + b (f o Z)_v)du dv = 0 for all real f in C_c^oo(C). Then there is p in WW with p_u = -b, p_v = a.
*Proof.* For z = Z(W), W in the set of full measure on which Z is injective, let h(z) = -(b(W)+ia(W))/(2Z_u(W)), and h = 0 off Z(Omega). If |Z(u,v)| < R then u < c_R by (E5'); so by (1.1) h is in L^2_loc(C). Let om = h dz + conj(h)dzbar. For f in C_c^oo and w = f o Z we have f_z(Z)Z_u = (w_u-iw_v)/2, hence |Z_u|^2 f_z(Z)conj(h(Z)) = -(w_u-iw_v)(b-ia)/4, whose imaginary part is (aw_u+bw_v)/4. As df ^ om = 4 Im(f_z conj(h))dA, (1.1) gives int df ^ om = int int(aw_u+bw_v)du dv = 0. So om is closed in the sense of distributions, om = dF with a real F in W^{1,2}_loc(C), F_z = h. Then p := F o Z is in WW by Lemma A, p_u = 2Re(h(Z)Z_u) = -b, p_v = -2Im(h(Z)Z_u) = a. []

**1.5 Lemma C.** Let 𝓗 = {w in WW : D(w) < oo} modulo constants. (i) 𝓗 with the norm D^{1/2} is a Hilbert space. (ii) For every w in WW with D(w) < oo there are w_n in WW_0 with D(w_n-w) -> 0.
*Proof.* (i) Let (w_n) be a Cauchy sequence, c_1 > B, int_S w_n(c_1,v)dv = 0, grad w_n -> (a,b) in L^2(Omega). By Poincare's inequality on (c_1,c_1+1) x S the traces w_n(c_1,.) converge in L^2(S) to a function w(c_1,.). Put w(u,v) = w(c_1,v)+int_{c_1}^u a(s,v)ds. For L > 0 the function sup{|w_n(u,v)-w(u,v)| : max(H(v),-L) < u < L} of v tends to 0 in L^2(S). So for a subsequence w_n(.,v) -> w(.,v) uniformly on these sets for a.e. v and all L; this gives (W1) and w_n* -> w* a.e. off A, hence (W4). For a.e. u and a subsequence (w_n)_v(u,.) -> b(u,.) in L^2({H < u}); this gives (W2) with w_v = b. So w in WW, D(w_n-w) -> 0.
(ii) Let chi_n(u) = 1 for u <= n, 2-u/n for n <= u <= 2n, 0 for u >= 2n; w_n = chi_nw is in WW_0. D(w-w_n) <= 2 int int_{u>n}|grad w|^2 + (2/n^2)int_n^{2n}int_S w^2 dv du. Let M(u) be the mean of w(u,.) over S. By Wirtinger's inequality int_S(w-M)^2dv <= m^2 int_S w_v^2dv, and |M(u)| <= |M(n_0)|+(u-n_0)^{1/2}(int int_{u>n_0}w_u^2/|S|)^{1/2} for u > n_0 > B. So the upper limit of the second term is <= C int int_{u>n_0}w_u^2 for every n_0, that is 0. []

## 2. Part (a)

**2.1 The minimum problem.** Fix t. On {u > B} put theta(u,v) = Re(e^{-it}/q) = e^{u/m}cos(v/m-t), a harmonic function with int_S theta dv = 0 for every u. Let chi be smooth, chi = 0 for u <= B+1, chi = 1 for u >= B+2, l = chi theta (in WW), and for w in 𝓗
Lam(w) = -int int_{B+1<u<B+2} w Laplace(l) du dv.
As int_S Laplace(l)(u,v)dv = 0, Lam does not change if a constant is added to w, and by Poincare's inequality |Lam(w)| <= C D(w)^{1/2}. For w in WW_0 partial integration on the cylinder {u > B} gives int int grad l . grad w = Lam(w). By Lemma C (i) the functional D(y)+2Lam(y) has exactly one minimum y in 𝓗, and int int grad y . grad w = -Lam(w) for all w in 𝓗. So x := l+y satisfies (0.1) for all w in WW_0. By (0.1) with w in C_c^oo({u > B}) x is harmonic on {u > B}; y is harmonic with finite Dirichlet integral for u > B+2, so it is there Re(c_0+c_1q+...). We choose the constant in y such that c_0 = 0:
(2.1) x_t := x = Re(e^{-it}/q)+Re(c_1q+c_2q^2+...) for large u.
*Uniqueness:* if x, x' in WW satisfy (0.1) and x-x' -> 0 as u -> oo, then z = x-x' is Re(c q+...) for large u, so D(z) < oo, and by Lemma C (ii) (0.1) holds with w = z: D(z) = 0, z = const = 0.

**2.2 The conjugate function.** Let Z_0 be an embedding of the comb; it exists by [7B, (B1')]. For f in C_c^oo(C) f o Z_0 is in WW_0. So by (0.1) and Lemma B with a = x_u, b = x_v there is p in WW with p_u = -x_v, p_v = x_u. g := x+ip satisfies g_v = ig_u; it is holomorphic in q for u > B, and with a suitable constant in p g = e^{-it}/q+O(q). We use
(2.2) grad x . grad p = 0, |grad x|^2 = |grad p|^2 = |g_u|^2. Put P^t := e^{it}g = 1/q+a_1q+O(q^2).

**2.3 Maximum principle.** *For a.e. level c and every class C of level c the values of x and p on Om_C lie between the minimum and the maximum of x(c,.), p(c,.) on S_C.* (For a.e. c these are continuous functions on S_C by (W2).) Let M = max x(c,.). By 1.1 w = 1_{Om_C}max(x-M,0) is in WW_0, and (0.1) gives 0 = int int_{Om_C, x>M}|grad x|^2 = D(w). So w(.,v) is constant, equal to w(c,v) = 0, for a.e. v in C: x <= M. The same for -x. So x is bounded on Om_C. Let M' = max p(c,.), h in C_c^oo((M',oo)), h >= 0. Then w = 1_{Om_C}x h(p) is in WW_0 (h(p) = 0 at the level c), and by (2.2)
0 = int int_{Om_C}(h(p)|grad x|^2 + x h'(p)grad x . grad p) = int int_{Om_C}h(p)|g_u|^2.
So g_u = 0 a.e. on Om_C n {p > M'}, max(p-M',0) is constant on a.e. line in Om_C, equal to 0 at the level c: p <= M'. The same for -p. []
With C = S, c > B: g is bounded on {u < c} for every c.

**2.4 The area.** Let lam be the image of |g_u|^2du dv under g, a measure on C; it is finite on discs, because g -> oo as u -> oo and D_c(x) < oo. For real psi in C_c^oo(C) psi(g) is in WW_0 ((W4) holds since x* and p* satisfy it). With z = x+ip, psi_x = d psi/dx, (0.1) and (2.2) give
0 = int int grad x . grad psi(g) = int int psi_x(g)|grad x|^2 = int psi_x dlam.
So lam is invariant under all translations z -> z+a, a real. For large u g is injective and holomorphic in q with a simple pole at q = 0, and g is bounded on the rest of Omega; so there is R such that every z with |z| > R has exactly one preimage, and lam = dA on {|z| > R}. Every bounded Borel set is moved into {|z| > R} by a real translation. *Hence lam = dA:*
(2.3) int int phi(g)|g_u|^2du dv = int_C phi dA for all Borel phi >= 0.

**2.5 P^t is an embedding.** (E1), (E2) are (W1), (W2) for x and p, with P^t_v = iP^t_u. (E3) is (2.3), rotated, with equality. (E5'): |P^t| >= e^{u/m}/2 for u > c_1, so u <= m log|P^t|+m log 2 there; for u <= c_1 it is trivial if K >= c_1. (E4'): for a.e. v not in A the limit at H(v) exists since P^t_u(.,v) is in L^2 near the finite level H(v), and e(tau(v)) = e(v) by (W4). Let A_j be an atom, C(u) the class of the real level u that contains A_j, and L(u) = int_{C(u)}|g_u(u,v)|dv. For fixed c_1 int_{-oo}^{c_1}L(u)^2du <= |S| D_{c_1}(x) < oo; so there are levels u_n -> -oo, for which 2.3 holds, with L(u_n) -> 0. On the closed curve g(u_n,.) on S_{C(u_n)} x and p vary by at most L(u_n); by 2.3 the same is true on Om_{C(u_n)}, which contains {(u,v) : v in A_j, u < u_n}. So for a.e. v in A_j P^t(u,v) converges as u -> -oo, and the limit does not depend on v. So P^t is a normalized embedding.
By (1.1) and (2.3) the complement of P^t(Omega) has area 0.
*Uniqueness in (a).* If P' is a normalized embedding for which x' = Re(e^{-it}P') satisfies (0.1), then x' is in WW and x'-x_t -> 0 as u -> oo, so x' = x_t by 2.1; the conjugate function is determined up to a constant, which is 0 by the normalization: P' = P^t.

**2.6 The formula.** Let R = (P+Q)/2+e^{2it}(P-Q)/2. Then e^{-it}R = P cos t - iQ sin t, so Re(e^{-it}R) = cos t x_0 + sin t x_{pi/2}, because x_{pi/2} = Re(-iQ). By linearity this function satisfies (0.1); R = 1/q+O(q). By the uniqueness in 2.1 Re(e^{-it}R) = x_t, and R = P^t as before. []

**((a) is PROVED, level 1.)** The existence of an embedding was used in 2.2 from [7B, (B1')]; everything else is self-contained.

## 3. Part (b)

Let Z be a normalized embedding, d := a_1(Z)-a_1(P^t), y := Re(e^{-it}(Z-P^t)). Z-P^t is in HH and is d q+O(q^2) for large u; so y is in WW, D(y) < oo and |grad y|^2 = |Z_u-P^t_u|^2. Put E = area(C \ Z(Omega)), r = e^{c/m}, c > B large, theta = v/m.
*Areas.* On {u > B} Z is injective and holomorphic in 1/q; Z({u > c}) is the exterior of the analytic Jordan curve Z(c,.), whose interior has the area pi(r^2-|a_1|^2r^{-2}-...) = pi r^2+O(r^{-2}). So by (1.1) int int_{u<c}|Z_u|^2 = pi r^2-E+O(r^{-2}), and by (2.3) int int_{u<c}|P^t_u|^2 = pi r^2+O(r^{-2}).
*Green's formula.* (0.1) with w = y times (1 for u <= c, 1-(u-c)/eps for c <= u <= c+eps, 0 for u >= c+eps), eps -> 0, gives int int_{u<c}grad x_t . grad y = int_S y(c,v) d_ux_t(c,v)dv (x_t, y are smooth near the level c). By (2.1) y(c,.) = r^{-1}Re(e^{-it}d e^{-i theta})+O(r^{-2}), d_ux_t(c,.) = (r/m)Re(e^{-it}e^{i theta})+O(r^{-1}), dv = m dtheta. So the integral is
int_0^{2pi}Re(e^{-it}d e^{-i theta})Re(e^{-it}e^{i theta})dtheta + O(r^{-1}) = pi Re(e^{-2it}d)+O(r^{-1}).
Since |Z_u|^2 = |grad Re(e^{-it}Z)|^2 = |grad x_t|^2+2 grad x_t . grad y+|grad y|^2, we get
pi r^2-E = pi r^2+2pi Re(e^{-2it}d)+int int_{u<c}|grad y|^2+O(r^{-1}).
c -> oo: 2pi Re(e^{-2it}(a_1(P^t)-a_1(Z))) = -2pi Re(e^{-2it}d) = D(y)+E, which is (0.2). []

## 4. Part (c)

(0.2) with t = 0, Z = Q and area(C\Q(Omega)) = 0 gives s = (1/2pi) int int|P_u-Q_u|^2 du dv >= 0.
**(i) <=> (ii).** P, Q are normalized embeddings; so (i) implies P = Q. By the formula for s, s = 0 iff P_u = Q_u a.e., iff P = Q (both are 1/q+O(q)). Let P = Q and let Z be a normalized embedding. (0.2) with t = 0 gives Re(a_1(P)-a_1(Z)) >= 0, with t = pi/2 Re(a_1(Q)-a_1(Z)) <= 0. So both are 0, and (0.2) gives Z_u = P_u, Z = P. Every embedding is an affine image of a normalized one: (i).
**(ii) => (v), with Z = P.** Let P = Q, x = Re P, p = Im P. Then x_0 = x and x_{pi/2} = Re(-iQ) = p satisfy (0.1). The complement of P(Omega) has area 0. For w in WW let f(P(W)) = w(W), a measurable function defined a.e. on C. Let first w be bounded. For real phi in C_c^oo(C) w phi(P) is in WW_0, and by (2.2) grad x . grad phi(P) = phi_x(P)|P_u|^2, grad p . grad phi(P) = phi_p(P)|P_u|^2. So (0.1) for x and p and (1.1) give
int f phi_x dA = int int w phi_x(P)|P_u|^2 = -int int phi(P)grad x . grad w = -int phi F_1 dA, int f phi_p dA = -int phi F_2 dA,
F_1(P) = grad x . grad w/|P_u|^2, F_2(P) = grad p . grad w/|P_u|^2. As grad x, grad p are orthogonal and of length |P_u|, F_1(P)^2+F_2(P)^2 = |grad w|^2/|P_u|^2, and int_{|z|<R}|F|^2dA = int int_{|P|<R}|grad w|^2 < oo. So f is in W^{1,2}_loc(C), grad f = F. If w is not bounded, apply this to w_M = max(min(w,M),-M): f_M = max(min(f,M),-M) has gradients bounded in L^2(B(0,R)) uniformly in M, and |f_M| <= lam on more than half of B(0,R) for some lam and all M; so by Poincare's inequality (f_M) is bounded in W^{1,2}(B(0,R)), and f = lim f_M is in W^{1,2}(B(0,R)). Hence (v).
**(v) => (iii), with the same Z.** Let g = x+ip in HH, x = f_1(Z), p = f_2(Z), f = f_1+if_2 in W^{1,2}_loc(C). By Lemma A g_u = f_z(Z)Z_u+f_{zbar}(Z)conj(Z_u) and g_v = if_z(Z)Z_u-if_{zbar}(Z)conj(Z_u). So g_v = ig_u gives f_{zbar}(Z)conj(Z_u) = 0 a.e.; since Z_u is not 0 a.e. and C\Z(Omega) has area 0, f_{zbar} = 0 a.e. on C, and f is entire.
**(iii) => (iv).** Let g in HH be bounded, g = G(Z), G entire. Z(Omega) contains {|z| > R} for some R, so G is bounded there, hence constant.
**(iv) => (ii).** P-Q is in HH, bounded on {u < c} for every c and O(q) for large u; so it is bounded, hence constant, and the constant is 0.
So (i) <=> (ii) => (v) => (iii) => (iv) => (ii). []

## 5. Part (d)

Let the comb satisfy (T).
**s = 0.** Let nu' be a solution off its atoms whose comb is equivalent to the given one. By [D] nu' = e'_*(dv/2pi) for an embedding Z' of the comb (after a rotation of S and a shift of u). By (c) Z' = aZ+b with one fixed embedding Z; so nu' is the image of e_*(dv/2pi) under z -> az+b.
**s > 0.** Put M = (P+Q)/2 = 1/q+al q+..., D = (P-Q)/2 = be q+..., Re be = s/2 > 0, P^t = M+lam D, lam = e^{2it}, 0 <= t < pi. D is not 0, so these embeddings are different; nu_t := (e^t)_*(dv/2pi) is a solution off its atoms with this comb by [D]. Call t, t' equivalent if nu_{t'} is the image of nu_t under a map z -> az+b, a not 0. *Claim: every equivalence class is countable.* Then there are uncountably many classes, and one t from each class gives the assertion.
Suppose that uncountably many t' are equivalent to t. aP^t+b is an embedding of the comb with the measure nu_{t'}; so by [D] P^{t'}(u+k,v+r) = aP^t(u,v)+b a.e. with real k, r (and Omega is invariant under this shift up to a null set). With w = u+iv, ka = (k+ir)/m and q(w+m ka) = e^{-ka}q(w) the expansions for large u give a = e^{ka}, b = 0:
(5.1) P^{t'}(w+m ka) = e^{ka}P^t(w) for a.e. w in Omega.
ka determines t'. Choose one ka = ka(t') for every t'; so we get an uncountable subset K of the separable metric space C/2 pi i Z, and all but countably many points of K are condensation points of K. Let ka_* = ka(t_*) be such a point, ka_n = ka(t_n) in K, ka_n -> ka_*, eps_n = ka_n-ka_* not 0. (5.1) for t_n and for t_* gives
(5.2) P^{t_n}(w+m eps_n) = e^{eps_n}P^{t_*}(w) for a.e. w in Omega.
Comparing the coefficients of q: al+lam_n be = e^{2eps_n}(al+lam_* be), so lam_n-lam_* = (e^{2eps_n}-1)(al/be+lam_*). Since P^{t_n} = P^{t_*}+(lam_n-lam_*)D,
(5.3) (P^{t_*}(w+m eps_n)-P^{t_*}(w))/(m eps_n) = ((e^{eps_n}-1)/(m eps_n))P^{t_*}(w) - ((lam_n-lam_*)/(m eps_n))D(w+m eps_n).
*The limit n -> oo.* By (E1), (E2), (T0) P^{t_*} has a.e. the approximate partial derivatives P^{t_*}_u, iP^{t_*}_u; so it is approximately differentiable a.e., with the complex linear approximate differential zeta -> P^{t_*}_u zeta [7B, Lemma 2 (a)]. By Whitney's theorem every bounded part of Omega is, up to sets of arbitrarily small measure, a compact set F on which P^{t_*} agrees with a C^1 function whose differential at the points of F is P^{t_*}_u dw. Since |F \ (F-m eps_n)| -> 0, for a subsequence a.e. w in F satisfies w+m eps_n in F for all large n; for these w the left side of (5.3) tends to P^{t_*}_u(w). Also D(w+m eps_n) -> D(w) a.e. for a subsequence (D = 0 off Omega; continuity of translations in measure). So a.e. on Omega m P^{t_*}_u = P^{t_*}-2(al/be+lam_*)D, that is
(5.4) m(M_u+lam_*D_u) = M-lam_*D-2(al/be)D.
There are uncountably many condensation points ka_*, and they belong to different t_*; so (5.4) holds for two different values of lam_*. Hence m D_u = -D a.e. on Omega. So for a.e. v e^{u/m}D(u,v) does not depend on u in (H(v),oo). For large u D = be q+d_2q^2+..., so d_n = 0 for n >= 2, and D = be q on Omega.
*Contradiction.* D is in HH, so it is bounded on {u < c}; but |q| = e^{-u/m} -> oo as u -> -oo on the lines of v in A. So |A| = 0. By (W4) for Re D, Im D we have D*(tau(v)) = D*(v) for a.e. v, D*(v) = be e^{-(H(v)+iv)/m}; with H(tau(v)) = H(v) this gives e^{-i tau(v)/m} = e^{-iv/m}, tau(v) = v a.e. in S, against (G1). So every equivalence class is countable. []

## 6. Part (e)

Let (H,tau,J) be a general comb with (T0), Z an embedding as in (e), Z' any embedding. 1.1 (ii) and 1.2 hold here. *Lemma A for f in W^{1,2}(C):* f o Z satisfies (W1), (W2) with the chain rule; the proof in 1.3 works with rho = sum_j|grad f_j-grad f| in L^2(C), because int int rho(Z)^2|Z_u|^2 <= int rho^2dA.
*Step 1.* Fix a class C_0 of a level c_0 and for c > c_0 let C_c be the class of level c that contains C_0. Let R > 0; by (E5') |Z(u,v)| < R implies u < c_R. *For R >= R_0 and c > max(c_0,c_R)+1 a.e. (u,v) in Omega with |Z(u,v)| < R satisfies v in C_c, u < c-1.* Let chi = 1 on (-oo,c-1], chi = c-u on [c-1,c], chi = 0 on [c,oo). By 1.1 (ii) w_0 := 1_{v in C_c}chi(u) is in WW_b. So w_0 = theta(Z), theta in W^{1,2}(C). Where |Z| < R we have chi(u) = 1, so w_0 is 0 or 1; since C\Z(Omega) has area 0, theta is 0 or 1 a.e. on B(0,R). A W^{1,2} function with values in {0,1} on a disc is constant. Let R_0 be such that |Z| < R_0 on a part of {(u,v) : v in C_0, u < c_0} of positive measure; there w_0 = 1. So for R >= R_0 theta = 1 a.e. on B(0,R), which is the claim.
*Step 2.* By [LB] Z' is bounded on Om_{C_c}, so by (E3) int int_{Om_{C_c}}|Z'_u|^2 < oo, and w_0Re Z', w_0Im Z' are in WW_b. So w_0Z' = G_R(Z) with G_R in W^{1,2}(C;C), and Z' = G_R(Z) where |Z| < R. Hence the function G defined a.e. on C by G(Z(W)) = Z'(W) is in W^{1,2}(B(0,R)) for all R >= R_0. As in (v) => (iii), Z'_v = iZ'_u and Z_v = iZ_u give G_{zbar}(Z)conj(Z_u) = 0 a.e., so G_{zbar} = 0 a.e. and G is an entire function with Z' = G(Z).
*Step 3.* Z'_u = G'(Z)Z_u is not 0 a.e., so G is not constant. By (1.1) and (E3) for Z', int phi(G)|G'|^2dA = int int phi(Z')|Z'_u|^2du dv <= int phi dA for all phi >= 0. So G is injective (two points with the same value would give multiplicity >= 2 on an open set), and an injective entire function is az+b. []

## 7. What was used, what was not checked

*From the input:* [LB] (Z_u not 0 a.e., boundedness of embeddings on classes) in 1.2, 1.3, 6; [D] only in (d): solutions belong to embeddings, and equal measures give embeddings that differ by a shift. They are used as given and were not checked.
*From my report [7B]:* the existence of one embedding ((B1'); used only in 2.2, where Lemma B needs some embedding to integrate the conjugate differential), and Lemma 2 (a) (approximate differentiability and area formula). The proof of (B1') in [7B] uses the fact [L2] of its own input file, for finite combs.
*Outside facts:* Riesz' theorem, Poincare and Wirtinger inequalities, Weyl's lemma, closed L^2_loc forms on C are exact, Whitney's theorem for approximately differentiable functions.
*(T)* is used only in (d), through [D]. J <= B is used in (a)-(d): the pole at q = 0, Lemma C (ii), and the boundedness of g on {u < c}.
*Main points for an auditor:* 2.3 (the test function x h(p) for the maximum principle of the conjugate function), 2.4 (the image of |g_u|^2du dv is invariant under real translations, hence equal to dA: this gives (E3) and the area 0 at once), and 5.2-5.4 (an uncountable class forces mD_u = -D, so D is a multiple of q, which contradicts the folding tau(v) not v).
No numerical test was made.
