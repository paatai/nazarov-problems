Curated by Paata Ivanisvili

# Blind reconstruction: pairs of finite unions of intervals, one of them with large gaps (N131_gaps_level1.md, md5 2e5b87fc5fbb6c355ceb825df0d57d09)

Started 31 December 2026, 04:33 PT; last change 04:46 PT. Level 1: only the statement file was read. No LEVEL 2 REQUEST.

| Statement | Verdict | Level |
|---|---|---|
| Theorem 1, N = 2 | PROVED (constant l_2/(2g) as stated; precisely l_2(l_1+l_2)/(2g|T|)) | 1 |
| Theorem 1, N >= 3 | PROVED, with a better constant: l_2/(2g) instead of l_2/g, precisely l_2(l_1+l_2)/(2g|T|) (Theorem 1') | 1 |
| Consequence | PROVED, stronger: for every N it is enough that every gap of T is >= (l_1+l_2)/2 (so >= |T|/2 is enough, >= |T| is not needed) | 1 |
| Theorem 2 | PROVED (Theorem 2'); the hypothesis "constant on no interval" is not needed. "Piecewise analytic" is read as in Section 1 | 1 |

Used: Riesz' rearrangement inequality, compactness of subharmonic functions with Hartogs' lemma, Phragmen-Lindeloef, a convex minimization. The known one-interval theorem is not needed (Theorem 2' gives u_S <= |S|/2).

## 1. Theorem 2: proof (and a more general form)
**Notation.** |D|_e f(x) = (1/pi) int_{|x-y|>e} (f(x)-f(y))(x-y)^{-2} dy. For bounded f and s with |{f>s}| < oo:
 P_s(f) = (1/pi) int_{f>s} int_{f<=s} (f(x)-f(y))/(x-y)^2 dy dx, a number in [0,oo].
**(1.1)** int_{f>s} |D|_e f dx increases to P_s(f) as e -> 0: over {f>s} x {f>s} the double integral vanishes by antisymmetry, and on {f>s} x {f<=s} the integrand is >= 0.

**Theorem 2'.** Let f >= 0 be continuous on R, f -> 0 at infinity, R = |{f>0}|/2 < oo, and P_s(f) <= tau |{f>s}| for every s > 0. Then max f <= tau R.

*Proof.* Let f not be 0. f* = symmetric decreasing rearrangement of f; it is continuous, f*(0) = max f, {f* > s} = (-rho(s),rho(s)), 2rho(s) = |{f>s}|.
*Step 1: P_s(f*) <= P_s(f).* Let k_e(z) = min(z^{-2},e^{-2}), E = {f>s}, E* = {f*>s}. Then int_E int_{E^c}(f(x)-f(y))k_e(x-y)dydx = int_E int_R (f(x)-f(y))k_e(x-y)dydx = ||k_e||_1 int_E f - int int 1_E(x)f(y)k_e(x-y)dxdy. Under rearrangement int_E f = int_{E*} f* does not change and the last double integral does not decrease (Riesz; k_e is symmetric decreasing, (1_E)* = 1_{E*}). So the left side is not smaller for (f,E) than for (f*,E*). Let e -> 0 (monotone convergence).
*Step 2: f* as a mixture of intervals.* Let lam = -df* on (0,R], a positive measure of mass f*(0); f*(x) = lam((|x|,R]). For 0 < rho <= R put
 Lam(rho) = (1/pi) int_{|x|<rho} int_{|y|>rho} (f*(x)-f*(y))/(x-y)^2 dydx = int L(r,rho) dlam(r), L(r,rho) = (2/pi) log((r+rho)/|r-rho|).
Indeed f*(x)-f*(y) = lam{r : |x| < r <= |y|} for |x| < |y|, and for a = min(r,rho) < b = max(r,rho): int_{|x|<a} int_{|y|>b} (x-y)^{-2} dydx = int_{-a}^{a} (1/(b-x)+1/(b+x))dx = 2log((b+a)/(b-a)).
*Step 3: Lam(rho) <= 2 tau rho for 0 < rho < R.* If rho = rho(s) for some s > 0, this is Step 1 and the hypothesis. Otherwise f* is constant (= s_0 > 0) on an interval [rho_1,rho_2] that contains rho, with rho_1 = rho(s_0) and rho_2 = lim rho(s) for s increasing to s_0. The bound holds at rho_1 (if rho_1 > 0; Lam(0+) = 0 otherwise, see below), and at rho_2 by Fatou's lemma. lam has no mass in (rho_1,rho_2), and there rho -> L(r,rho) is convex for every r outside: its second derivative is (2/pi) 4 r rho/(r^2-rho^2)^2 > 0. So Lam is convex on [rho_1,rho_2] and lies below the linear function 2 tau rho. (If rho_1 = 0, then lam has no mass on (0,rho_2) and L(r,0+) = 0, so Lam(0+) = 0: for rho <= rho_2/2 use L(r,rho) <= C rho/r.)
*Step 4: the test function.* q(rho) = R/(pi rho (R^2-rho^2)^{1/2}) > 0 satisfies
 (1.2) int_0^R L(r,rho)q(rho)drho = 1 for every r in (0,R].
Proof: let R = 1, I(r) = int_0^1 log|(r+rho)/(r-rho)| drho/(rho(1-rho^2)^{1/2}). For 0 < r < 1: I'(r) = -2 p.v. int_0^1 drho/((r^2-rho^2)(1-rho^2)^{1/2}) = -(1/r) p.v. int_{-1}^{1} drho/((r-rho)(1-rho^2)^{1/2}) = 0. I is continuous on (0,1], and I(1) = sum_k (2/(2k+1)) int_0^1 rho^{2k}(1-rho^2)^{-1/2}drho = pi sum_k ((2k-1)!!/(2k)!!)/(2k+1) = pi arcsin 1 = pi^2/2. So the integral in (1.2) is (2/pi^2)(pi^2/2) = 1.
*Step 5.* All integrands are >= 0 (Tonelli):
 max f = f*(0) = int dlam(r) = int int L(r,rho)q(rho)drho dlam(r) = int_0^R q(rho)Lam(rho)drho <= int_0^R 2 tau rho q(rho)drho = (2 tau R/pi) int_0^R (R^2-rho^2)^{-1/2}drho = tau R. ∎

**Theorem 2 follows.** "Piecewise analytic" is used only in this form: f is Hoelder continuous of order 1/2 on R, and |f''(x)| <= C d(x)^{-3/2} in S, d(x) = distance to a finite set (ends of the pieces and of S). This holds if f is analytic up to the ends of the pieces, or has expansions in powers of |x-a|^{1/2} there. For x in S with d = d(x) > 0: the part |x-y| < d/2 of |D|_e f(x) is <= C int_0^{d/2} z^2 d^{-3/2} z^{-2} dz <= C d^{-1/2}, the part |x-y| > d/2 is <= C int_{d/2}^oo z^{1/2-2}dz <= C d^{-1/2}. So | |D|_e f | <= C d^{-1/2}, integrable on S, and by (1.1) int_{f>s}|D|f dx = P_s(f) for every s > 0. Theorem 2' with R <= |S|/2 gives max f <= tau|S|/2. ∎
*Remark.* The hypothesis "constant on no interval of {f>0}" is not needed (Step 3). Equality holds for one interval, f = tau (R^2-x^2)^{1/2}.

## 2. Theorem 1: statement that is proved
**Theorem 1'.** Let N >= 2, l_1 >= l_2 >= ... >= l_N, g as in Theorem 1. For every finite union S
 2A(S,T) <= |S| ( l_1 + l_2(l_1+l_2)/(2g) ).
As l_1+l_2 <= |T|, this gives 2A(S,T)/(|S||T|) <= l_1/|T| + l_2/(2g) for EVERY N >= 2: Theorem 1 with the better constant of the case N = 2 for all N. *Consequence:* A(S,T) <= |S||T|/2 for all S as soon as g >= l_2(l_1+l_2)/(2(|T|-l_1)); as |T|-l_1 >= l_2, it is enough that every gap is >= (l_1+l_2)/2, in particular >= |T|/2, for all N. (S and T can be exchanged by A(S,T) = A(T,S).)

**Conventions.** S is closed. T_1,...,T_N = components of T, numbered by LENGTH, T_j = [al_j,be_j], |T_j| = l_j. The N-1 gaps are numbered from left to right; T_j is "above" ("below") a gap if it lies to the right (left) of it. E(u,v) = (1/2pi) int int (u(x)-u(y))(v(x)-v(y))(x-y)^{-2}dxdy, H = {u in L^2: E(u,u) < oo}. P[f](x+iy) = Poisson integral of f in the upper half-plane, for y < 0 P[f](x+iy) = P[f](x+i|y|).
For a finite union S: u_S = 0 off S, |D|u_S = 1 on S, 0 <= u_S <= |S|/2; D_S := -|D|u_S = (1/pi) int_S u_S(s)(x-s)^{-2}ds > 0 off S.
**(2.1)** D_S is continuous off S, D_S -> 0 at infinity, D_S -> oo at the ends of S (from outside), int_{R\S} D_S dx = |S|. *Proof.* u_S >= u_I for every component I of S, u_I = square root of the product of the distances to the ends; so D_S(x) >= c d^{-1/2} at a small distance d from an end. By Fubini int_{R\S}D_S dx = (1/pi) int_S int_{R\S} u_S(s)(x-s)^{-2}dxds = P_0(u_S) = int_S |D|u_S = |S| ((1.1); u_S has the regularity used in Section 1). ∎

## 3. The barrier
Let 0 < c < g/2 and h > 0 be small, S' = S+[-h,h] (a finite union), m = l_1-l_2 >= 0, lam = l_2+c, ga = g-c, u_0 = u_{S'}, D_0 = D_{S'},
 kap = lam on S', kap = min(lam, -ga+(m/2)D_0) off S'. So -ga <= kap <= lam, and kap -> -ga at infinity.
**Lemma 3.1.** For every th in (0,1) there is a continuous u in H, u >= 0, u -> 0 at infinity, with |D|u = b := kap^+ - kap^- min(u/th,1) in L^2 n L^oo. So |D|u >= kap a.e., and |D|u = kap a.e. on {u >= th}.
*Proof.* Let G(u) = int_0^{u^+} min(s/th,1)ds (convex, G >= 0, (u-th)^+ <= G(u)), J(u) = E(u,u)/2 - int kap^+ u + int kap^- G(u) on H (values in (-oo,oo]). J(u^+) <= J(u), so consider u >= 0. Let kap <= -ga/2 for |x| >= X, K >= 2, A_1 = int_{|x|<X}u, B_1 = int_{X<|x|<KX}u. By the Poincare inequality on (-KX,KX) (int |u-mean| <= C_K E(u,u)^{1/2}): A_1 <= B_1/(K-1)+C_K E(u,u)^{1/2}. Choose K with lam/(K-1) <= ga/8. As int kap^- G(u) >= (ga/4) int_{|x|>X}G(u) + (ga/4)(B_1-2KX th) and int kap^+ u <= lam A_1,
 J(u) >= E(u,u)/2 - C E(u,u)^{1/2} + (ga/8)B_1 + (ga/4) int_{|x|>X}G(u) - C.
So along a minimizing sequence E(u,u), A_1, int_{|x|>X}G(u) are bounded; then also ||u||_2: min(u,th)^2 <= 2 th G(u), and w = (u-th)^+ is bounded in L^1 with E(w,w) <= E(u,u), ||w||_2^2 <= 2||w||_1^2+E(w,w) (Fourier transform). A weak limit u is a minimizer (J is convex and lower semicontinuous). J is differentiable at u: E(u,f) = int b f for all f in H, that is |D|u = b. b is bounded, and b in L^2, because kap^+ has compact support and min(u/th,1) <= u/th. So u in L^2, |D|u in L^2: u in H^1(R), continuous, u -> 0 at infinity. ∎

**Lemma 3.2.** Let E_u = {u > th} (bounded). Then |E_u \ S'| <= (lam+m/2)|S'|/ga and max u <= th + lam|E_u|/2.
*Proof.* As u is in H^1, |D|_e u -> |D|u in L^2, so by (1.1) int_{u>s}|D|u dx = P_s(u) for all s >= th. For s = th: 0 <= P_th(u) = int_{E_u} kap <= lam|S'| - ga|E_u \ S'| + (m/2) int_{R\S'}D_0, and the last integral is |S'| by (2.1). Second: f = (u-th)^+; for s > 0, f(x)-f(y) <= u(x)-u(y) if u(x) > s+th >= u(y), so P_s(f) <= P_{s+th}(u) = int_{u>s+th}kap <= lam|{f>s}|. Theorem 2' gives max f <= lam|E_u|/2. ∎

**The barrier functions:** B_j = u+(l_j-l_2)u_0, j = 1,...,N. Properties:
 (a) B_j is continuous, B_1 >= B_2 = u >= B_3 >= ... >= B_N >= 0, and B_j = u off S'. (B_N >= 0: u >= lam u_0 by the comparison principle, since |D|(u-lam u_0) >= 0 on S' and u-lam u_0 >= 0 off S'.)
 (b) On S': |D|B_j >= lam+l_j-l_2 = l_j+c a.e.
 (c) Off S': |D|B_j = |D|u+(l_2-l_j)D_0 >= |D|u >= kap for j >= 2, and |D|B_1+|D|B_2 = 2|D|u-mD_0 >= 2kap-mD_0; this is = -2ga where kap = -ga+(m/2)D_0.

## 4. Comparison: A(S,T) <= max B_1
Let A = A(S,T) > 0 (otherwise nothing to prove); A < oo, because A(S,T) <= A(S,hull T). Choose t_n -> oo and F_n in PW_{t_nT}, ||F_n||_2 = 1, int_{R\S}|F_n|^2 = de_n^2 = eps(S,t_nT), (1/(pi t_n))log(1/de_n) -> A. F_n = sum_j F_{n,j}, F_{n,j} = part of F_n with frequencies in t_nT_j. For 1 <= k <= N-1 let Psi_{n,k} = sum of the F_{n,j} with T_j above gap k; Psi_{n,0} = F_n, Psi_{n,N} = 0.

**Step 1 (limit functions).** For Phi_n one of F_n, F_{n,j}, Psi_{n,k} consider (1/(pi t_n))log(|Phi_n(z)|/de_n), a subharmonic function in C. Since ||F_{n,j}||_2 <= 1, |F_{n,j}(x+iy)| <= (t_n l_j)^{1/2} e^{pi t_n h_j(y)}, h_j(y) = -2al_j y for y >= 0, h_j(y) = 2be_j|y| for y <= 0. So all these functions are bounded above on compact sets, and after passing to a subsequence each of the (finitely many) sequences converges in L^1_loc(C) to a subharmonic function, or tends to -oo locally uniformly (limit := -oo). Limits: psi_F, v_j, psi_k (psi_0 = psi_F, psi_N = -oo).
 (4.1) v_j(z) <= A+h_j(y) in C.
 (4.2) If T_j is the k-th component from the left, F_{n,j} = Psi_{n,k-1}-Psi_{n,k}, so v_j <= max(psi_{k-1},psi_k) in C. For 1 <= k <= N-1: psi_k <= max{v_j : T_j above gap k}, and, as Psi_{n,k} = F_n - sum of the F_{n,j} with T_j below gap k, psi_k <= max(psi_F, max{v_j : T_j below gap k}) in C.
 (From |a_1+...+a_M| <= M max|a_i| these hold a.e. for the limits; both sides are subharmonic, so they are the limits of their means over small discs, and the inequalities hold everywhere.)
 (4.3) If [x_0-2r,x_0+2r] does not meet S, then psi_F(z) <= C|y| for |z-x_0| < r. *Proof.* I = (x_0-2r,x_0+2r), U = upper half disc over I, z in U, |z-x_0| < r; om = harmonic measure of U at z, with density <= C_z on I; om(arc) <= C y. By subharmonicity and Jensen log|F_n(z)| <= int_I log|F_n| dom + int_{arc}log|F_n|dom <= om(I)log de_n + C_z + int_{arc}log|F_n|dom. Subtract log de_n = (om(I)+om(arc))log de_n, divide by pi t_n: (1/(pi t_n))log(|F_n(z)|/de_n) <= C om(arc)+o(1) <= C y+o(1). In the same way for y < 0. So psi_F <= C|y| a.e. near x_0, hence everywhere (means).
 (4.4) max_j max_S v_j >= A. *Proof.* de_n -> 0, so int_S|F_n|^2 >= 1/2 for large n, and |F_n(x_n)|^2 >= 1/(2|S|) for some x_n in S. So |F_{n,j}(x_n)| >= 1/(N(2|S|)^{1/2}) for some j; for a subsequence j is fixed, x_n -> x_* in S, and by Hartogs' lemma v_j(x_*) >= limsup (1/(pi t_n))log(|F_{n,j}(x_n)|/de_n) >= A.

**Step 2 (mean value lemma).** Let V be continuous in the disc B(x_0,r), x_0 real, and let its distributional Laplacian be a measure on the real line with density <= -c_0 < 0. If v is subharmonic and v <= V+a in B(x_0,r), then v(x_0) < V(x_0)+a.
*Proof.* Lap|y| = 2dx on R, so V+(c_0/2)|y| is superharmonic; its mean over |z-x_0| = r' < r is <= V(x_0). So v(x_0) <= mean of v <= a + mean of V <= a+V(x_0)-(c_0/2)(2r'/pi). ∎
*Laplacians that occur:* if f_1 = f_2 on R near x_0, f_i continuous, |D|f_i in L^1 near x_0, and V = P[f_1]+p_1 y for y >= 0, V = P[f_2]+p_2|y| for y <= 0, then near x_0 (Green's formula in y > s and y < -s, s -> 0)
 (4.5) Lap V = (p_1+p_2-|D|f_1-|D|f_2)dx on R, V is harmonic for y /= 0.

**Step 3 (the contact point).** Let 0 < ep < c/8, W(x) = log(1+x^2); P[W](x+iy) = log(x^2+(1+|y|)^2), |D|W = -2/(1+x^2) in [-2,0]. f_j := B_j+ep W >= 0. a := max_j sup_R(v_j-f_j). **Claim: a <= 0.** Suppose a > 0. As v_j <= A on R is upper semicontinuous and f_j -> oo at infinity, a = v_{j_0}(x_0)-f_{j_0}(x_0) for some j_0, x_0. Put V_j(z) = P[f_j](z)+h_j(y). Then
 (4.6) v_j <= V_j+a in C for all j:
in each half-plane v_j-V_j-a is subharmonic, bounded above (<= A by (4.1), P[f_j] >= 0), with upper limits <= 0 at the real points; so it is <= 0 (Phragmen-Lindeloef).
By (4.5) Lap V_j = 2(l_j-|D|f_j)dx on R (h_j has the slopes -2al_j and 2be_j).

*Case A: x_0 is an interior point of S'.* By (b) |D|f_{j_0} >= l_{j_0}+c-2ep > l_{j_0}+c/2 near x_0. Step 2 with v = v_{j_0}, V = V_{j_0}: v_{j_0}(x_0) < f_{j_0}(x_0)+a. Contradiction.

*Case B: x_0 is not an interior point of S'.* Then the distance of x_0 from S is >= h, and all f_j(x_0) are equal, = f(x_0). By (4.3) psi_F(x_0) <= 0 < a <= v_{j_0}(x_0). So (4.2) gives a gap k, 1 <= k <= N-1, with psi_k(x_0) >= v_{j_0}(x_0) = f(x_0)+a. Again by (4.2) there are a component T_i above gap k and a component T_{i'} below gap k with v_i(x_0) >= f(x_0)+a, v_{i'}(x_0) >= f(x_0)+a (then equality holds).

*Case B1: x_0 is not in S' and kap(x_0) = lam, or x_0 is an end of S' and m > 0.* kap is continuous off S', and near an end of S' kap = lam also outside if m > 0 (D_0 -> oo). So kap >= l_2+c/2 in a neighbourhood of x_0. One of i, i' is not 1; call it j; j >= 2. By (b), (c) |D|f_j >= min(l_j+c, l_2+c/2)-2ep >= l_j+c/4 a.e. near x_0. Step 2 with v = v_j, V = V_j: v_j(x_0) < f(x_0)+a. Contradiction.

*Case B2: x_0 is not in S' and kap(x_0) < lam, or x_0 is an end of S' and m = 0.* Near x_0: f_1 = f_2 on R and
 (4.7) |D|f_1+|D|f_2 >= -2ga-4ep.
(If x_0 is not in S', then f_1 = f_2 = u+ep W near x_0, and (4.7) is (c), because kap = -ga+(m/2)D_0 < lam also near x_0. If m = 0, then f_1 = f_2 = u+ep W everywhere and |D|u >= kap >= -ga everywhere.)
Let al = lower end of the first component above gap k, be = upper end of the last component below gap k: al-be >= g. The component T_1 is either above or below gap k. If it is above, put f_+ = f_1, f_- = f_2; if it is below, f_+ = f_2, f_- = f_1. Since f_i <= f_2 for i >= 2, f_i <= f_+ for all T_i above gap k and f_i <= f_- for all T_i below gap k. Define
 Q = P[f_+]-2al y for y >= 0, Q = P[f_-]+2be|y| for y <= 0.
Q is continuous near x_0, and by (4.5), (4.7) Lap Q <= (-2al+2be+2ga+4ep)dx <= (-2g+2ga+4ep)dx = (-2c+4ep)dx <= -c dx.
psi_k <= Q+a near x_0: for y >= 0, (4.2), (4.6) give psi_k <= max over T_i above gap k of (P[f_i]-2al_i y)+a <= Q+a, as al_i >= al. For y <= 0: psi_k <= max(psi_F, max over T_i below gap k of (P[f_i]+2be_i|y|)+a) <= max(C|y|,Q+a), as be_i <= be, and C|y| < Q+a near x_0, because Q(x_0)+a = f(x_0)+a > 0.
Step 2 with v = psi_k, V = Q: psi_k(x_0) < f(x_0)+a. Contradiction. This proves the claim.

**Step 4.** So v_j <= B_j+ep W on R for all small ep > 0, hence v_j <= B_j on R. By (4.4) and (a): A <= max B_1. ∎

## 5. End of the proof of Theorem 1'
By Lemma 3.2 and u_0 <= |S'|/2:
 A(S,T) <= max B_1 <= max u + (l_1-l_2) max u_0 <= th + (lam/2)|S'|(1+(lam+m/2)/ga) + (l_1-l_2)|S'|/2.
Let th -> 0, then h -> 0 (|S'| -> |S|), c -> 0 (lam -> l_2, ga -> g, lam+m/2 -> (l_1+l_2)/2):
 2A(S,T) <= |S|( l_2 + l_2(l_1+l_2)/(2g) + l_1 - l_2 ). ∎

## 6. Remarks and a numerical test
1. The proof gives more than Theorem 1': A(S,T) <= max B_1 for all small c, h, th. In the limit (I did not write out the passage to the limit; it is not used) this is the maximum of u+(l_1-l_2)u_S, u = solution of the obstacle problem u >= 0, |D|u >= kap, |D|u = kap on {u>0}, kap = l_2 on S, kap = min(l_2, -g+((l_1-l_2)/2)D_S) off S.
2. For N equal intervals of length l the bound is A(S,T) <= (|S|l/2)(1+l/g), for every N; it is <= |S||T|/2 as soon as g >= l/(N-1).
3. Where the hypotheses enter: off S the two largest of the functions v_j agree (4.2), and the gap makes their half-Laplacians have the sum <= -2g; the shorter of the two has a half-Laplacian <= l_2.
4. Test (not part of the proof): S, T symmetric, given by their parts S+, T+ in [0,oo) ((0,a) stands for (-a,a)); eigenvalues with 450 to 1050 bits, even functions; slopes of log(1/eps(S,tT))/(2 pi) between t = 30, 60, 90; max B_1 from a discretized obstacle problem (mesh .002).

| S+ | T+ | slopes (-> A) | max B_1 | Theorem 1' | |S||T|/2 |
|---|---|---|---|---|---|
| [(0.15, 0.5)] | [(0.25, 0.75)] | 0.0913, 0.0971 | 0.1064 | 0.3500 | 0.3500 |
| [(0, 0.1), (0.3, 0.55)] | [(0.25, 0.75)] | 0.0654, 0.0667 | 0.0769 | 0.3500 | 0.3500 |
| [(0.15, 0.5)] | [(0, 0.25), (0.5, 0.6)] | 0.0909, 0.0921 | 0.0974 | 0.2170 | 0.2450 |
| [(0, 0.1), (0.3, 0.55)] | [(0, 0.1), (0.2, 0.4)] | 0.0298, 0.0292 | 0.0521 | 0.2100 | 0.2100 |
| [(0.05, 0.15), (0.25, 0.35), (0.45, 0.55)] | [(0, 0.1), (0.2, 0.3), (0.4, 0.5)] | 0.0065, 0.0051 | 0.0218 | 0.1050 | 0.1800 |

First row for t = 90, 120, 150: slopes .0914, .0997. All measured slopes are below max B_1, which agrees with Section 4; slopes at finite t are only approximations of A, and in the last two rows (short intervals) t is probably still too small for the limit.
