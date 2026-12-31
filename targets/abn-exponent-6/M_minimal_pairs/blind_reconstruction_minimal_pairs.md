Curated by Paata Ivanisvili

# N131, line D: mass contents, gaps of minimal pairs, nested contents and tail sums: blind reconstruction

Input: `EX/blind_inputs/N131_mass_contents_blind_L1.md` (md5 ed3b96d76fde6c5ed64ddded8b8be882). Started 2026-12-30 20:46 PT. Status: COMPLETE, 2026-12-30 21:04 PT.

## 0. Verdict table

| claim | verdict | level | where, main idea |
|---|---|---|---|
| (1) Theorem 1 (exceptional set Z with at most #S components) | PROVED | 1 | Sections 2, 3: Z = positivity set of an obstacle problem for \|d/dx\|; X_S and the jump kernel are convex on every gap |
| (1) Corollary 2 | PROVED (hypothesis needed only for K = K_i) | 1 | 4.2 |
| (1) Corollary 3 | PROVED | 1 | 4.3 |
| (2) Theorem 1 (gaps of a minimal pair) | PROVED with the stated constants | 1 | Section 5: multiplier with b much larger than the diameter of S |
| (3) Lemma 1 (nested contents) | PROVED | 1 | 4.1: direct transfer without thickening of S |
| (3) Proposition 1' (tail sums) | PROVED | 1 | 6.2: removal of the tail |

No level 2 request was necessary. All proofs are by hand; the facts listed in the input are used without own proof.

## 1. Conventions and quoted facts

Definitions: from the published texts `targets/abn-exponent-4/D_bound/` and `N_noise/` ([B] = BOUND_FINAL_D.md, [D] = DEFECT_FINAL_D.md). lambda = lambda(rho) = 4rho/3 is the mean value of pi|Im z| over {|z-x| < rho}. cl = closure. "Fact (k)" = the facts listed in the input for the part in question. From [B] I also use (N) (Nazarov's inequality with some constant), (F4) (u_{S_r} -> u_S uniformly), Lemma 4 and from [D] the continuity and monotonicity of mu_delta(c) in delta.

*Remark 0.* (a) A_y <= B uniformly on the first set implies A <= B: if |F(x)|^2 <= Ce^{2pi t(B+eps)}int_{R\S}|F|^2 for x in S, integrate over S. (b) Conversely A_x(S,Sigma) <= A(S,Sigma) uniformly on S: |F(x)|^2 <= t|Sigma| ||F||^2 <= t|Sigma| delta(S,tSigma)^{-1}int_{R\S}|F|^2; the same for A_eta(Sigma,S). (c) A is homogeneous of degree one in S and in T.
*Remark 1.* For x in R\S: X_S(x) = 1+(1/pi)int_S u_S(y)(x-y)^{-2}dy ([B], (3.1)). A component G of R\S lies on one side of every y in S, and s -> s^{-2} is convex on each half-line. **So X_S is convex on every component of R\S**, and X_S -> 1 at infinity.

## 2. An obstacle problem on the line

For W in C_c(R) let v = P[W] be its bounded harmonic extension to both half-planes; K_rho*W(x) = mean of v over {|z-x| < rho}. For u not 0, K_rho(u)/lambda(rho) -> 1/(pi^2u^2) as rho -> 0 (the Poisson kernel at (u-xi,eta) is |eta|/(pi((u-xi)^2+eta^2)), and the mean of |eta| is lambda/pi).

**Setting.** E = union of finitely many disjoint bounded open intervals; f: R -> R is bounded and uniformly continuous; there are M_1, g_0 > 0 and A with E in (-A,A), f = M_1 on E, f <= -g_0 for |x| >= A; and on every component G of R\E  f = min{M_1,Psi} with a convex function Psi on G. (So Psi is monotone, nonincreasing towards infinity, on the two unbounded components: it is convex and bounded above there.)

**Proposition 1.** *There is W in C_c(R), W >= 0, such that with Z = {W > 0}:*
 (i) *K_rho*W(x)-W(x) <= -lambda(rho)inf_{|y-x|<rho}f(y) for all x in R and 0 < rho < 1/2;*
 (ii) *E in Z, and every component of Z contains a component of E (so Z has at most #E components);*
 (iii) *int_Z f dx >= 0.*

**2.1 Construction on I_R = (-R,R), R > A.** Let D_R = C\{x real: |x| >= R}, g_R(z,y) its Green function (g_R(z,y) = -log|z-y|+harmonic), and G_Rh(z) = (1/pi)int_{-R}^R g_R(z,y)h(y)dy for h in L^infinity(I_R). G_Rh is continuous on C, 0 on R\I_R, tends to 0 at infinity, is symmetric and harmonic off I_R, and Delta(G_Rh) = -2h(x)dx in D_R. So G_Rh = P[G_Rh|_R] off R, and with k_rho(u) = int_{|u|}^rho log(s/|u|)2s ds/rho^2 (so int k_rho = lambda(rho)) the mean value formula (Jensen) reads, for W = G_Rh|_R, |x| < R-rho,
    K_rho*W(x)-W(x) = -(1/pi)int k_rho(y-x)h(y)dy.                                                  (2.1)
G_R: L^infinity(I_R) -> C([-R,R]) is compact (logarithmic kernel, Arzela-Ascoli).
Let theta_n(s) = min{1,max{0,1-ns}}. The map phi -> G_R[pi f+pi f^- theta_n(phi)] of C([-R,R]) is continuous with relatively compact range; by Schauder it has a fixed point W_n = G_Rh_n, h_n = pi f+pi f^-theta_n(W_n), pi f <= h_n <= pi f^+. *W_n >= 0:* otherwise let x_0 be a minimum point, W_n(x_0) < 0. Near x_0 W_n < 0, so h_n = pi f^+ >= 0 there, and K_rho*W_n(x_0)-W_n(x_0) <= 0 for small rho by (2.1). But K_rho > 0, W_n >= W_n(x_0), and W_n = 0 > W_n(x_0) off I_R; so the left side is > 0, a contradiction.
For a subsequence h_n -> h weak* and W_n -> W = G_Rh uniformly. So W >= 0, pi f <= h <= pi f^+, and h = pi f a.e. on Z_R = {W > 0} (on compact subsets of Z_R W_n > 1/n for large n).

**2.2 Zeros of W = W_R.** *If x in I_R and W(x) = 0, then (1/pi^2)int W(y)(x-y)^{-2}dy <= -f(x).* (2.2)
By (2.1) and h >= pi f, K_rho*W(x) <= -int k_rho(y-x)f(y)dy = -lambda(rho)(f(x)+o(1)); divide by lambda(rho), rho -> 0, Fatou. In particular W is not identically 0 (otherwise f <= 0 on I_R, but f = M_1 on E), hence f(x) < 0 at every zero x in I_R of W, and E in Z_R.

**2.3 Components.** *Every component I = (p,q) of Z_R contains a component of E.* Suppose not. Every component of E is a connected subset of Z_R, so I does not meet E; I and its end points lie in one component G of R\E. For x in [p,q] let
    H_I(x) = (1/pi)int_{R\I}W(y)(x-y)^{-2}dy in [0,infinity].
For every y not in [p,q] x -> (x-y)^{-2} is convex on [p,q]; so H_I is convex on [p,q]. *Claim: pi f+H_I < 0 on I.*
- p, q in I_R: W(p) = W(q) = 0, and (2.2) says pi f(p)+H_I(p) <= -(1/pi)int_I W(y)(p-y)^{-2}dy < 0, and the same at q. So f(p), f(q) < 0 < M_1, f = Psi at p and q; Psi is convex, so Psi < 0 and f = Psi on [p,q]. Hence pi f+H_I is convex on [p,q] and < 0 at both ends.
- q = R, p > -R: G is the right unbounded component of R\E (E is in (-A,A), R > A), f is nonincreasing on G, and H_I is nonincreasing on [p,R], since W = 0 on [R,infinity). So pi f+H_I <= pi f(p)+H_I(p) < 0 on I by (2.2). The case p = -R, q < R is symmetric.
- p = -R, q = R: then I contains E.
Now let W_1 = W1_I (continuous, >= 0) and let x_1 in I be a maximum point of W_1. Then K_rho*W_1(x_1)-W_1(x_1) <= 0 for all rho. On the other hand h = pi f a.e. on I, so for small rho by (2.1)
    K_rho*W_1(x_1)-W_1(x_1) = -int k_rho(y-x_1)f(y)dy-K_rho*(W1_{R\I})(x_1) = -(lambda(rho)/pi)(pi f(x_1)+H_I(x_1)+o(1)) > 0,
a contradiction. QED (The point of the proof: in a gap of E the jumps to the other components of Z_R act as a convex function.)

**2.4 Measure.** *int_{Z_R}f dx >= 0.* W is integrable, so int_R(K_rho*W-W)dx = 0; off Z_R the integrand is >= 0. Let N <= #E be the number of components of Z_R. The points of Z_R at distance <= rho from the boundary of Z_R have measure <= 2N rho, and sup|K_rho*W-W| -> 0, since W is uniformly continuous; their contribution is o(rho). At the other points of Z_R K_rho*W(x)-W(x) = -int k_rho(y-x)f(y)dy = -lambda(rho)(f(x)+o(1)) uniformly. So 0 >= -lambda(rho)(int_{Z_R}f dx+o(1)); let rho -> 0. QED

**2.5 End of the proof.** By 2.4 0 <= 2AM_1-g_0|Z_R\[-A,A]|, so |Z_R| <= 2A(1+M_1/g_0). By 2.3 every component of Z_R meets (-A,A). So Z_R is contained in (-A_1,A_1), A_1 = A+2A(1+M_1/g_0), for every R > A. **Fix R = A_1+1 and W = W_R, Z = Z_R.** This gives (ii), (iii). (i): If |x| < R-rho, use (2.1) and h >= pi f. Let x >= R-rho > A_1 (x <= -(R-rho) is symmetric). For xi >= A_1 put a(xi) = (1/pi)int W(y)(xi-y)^{-2}dy; a is nonincreasing, f is nonincreasing on [A_1,infinity), and a <= -pi f on [A_1,R) by (2.2); so a <= -pi f on [A_1,infinity). As P[W](xi+i eta) <= |eta|a(xi) and W(x) = 0, K_rho*W(x)-W(x) <= mean of |eta|(-pi f(xi)) over the disc <= -lambda(rho)inf_{|xi-x|<rho}f(xi). QED

*Remark 2.* W is the solution of the obstacle problem W >= 0, Lambda W >= pi f, (Lambda W-pi f)W = 0, Lambda = |d/dx|.

## 3. Part (1), Theorem 1 (the exceptional set)

Let eta > 0. Parameters: r > 0 (small; all gaps of S are > 10r), kappa_0 in (0,1), eta_1 in (0,g/4). S' := cl(S_{2r}), e := (Delta/2)(X_{S'}-1) >= 0 on R\S', E := S_{3r}, and
    f = eta_1+M on E,   f = eta_1+min{M,Psi_0} on R\E,
    Psi_0(x) = max{-g, (1+kappa_0)e(x)-X, M-(M+g)dist(x,E)/r}.
**3.1 f satisfies the Setting of Section 2.** On a component G of R\E e is convex and finite (Remark 1 for S'; dist(x,S') >= r), dist(.,E) is concave on G (the minimum of one or two affine functions), so Psi_0 is convex on G. Psi_0 >= M at the end points of G, so f is continuous; f -> eta_1-g at infinity, because e -> 0 and X >= g. So f is bounded and uniformly continuous, M_1 = M+eta_1, g_0 = g/2, A suitable. Let W, Z be the function and the set of Proposition 1.

**3.2 (a).** Z is open and bounded, E = S_{3r} is in Z, and each component of Z contains a component of S_{3r}, hence a component of S. In particular #Z <= #S.

**3.3 (c).** Let eps > 0. For F in F(t;S,Sigma) let w, alpha, wbar be as in the facts, for this eps and r. Let rho be so small that facts (1), (2) hold with kappa <= kappa_0 and |f(x)-f(y)| <= eta_1/2 for |x-y| < rho. *Claim: wbar <= tW on R for t >= t_0, t_0 independent of F.* Otherwise the continuous function wbar/t-W, which vanishes for large |x|, has a maximum > 0 at some x_0, and wbar(x_0) > 0. As K_rho >= 0, int K_rho = 1,
    (K_rho*wbar(x_0)-wbar(x_0))/t <= K_rho*W(x_0)-W(x_0) <= -lambda(f(x_0)-eta_1/2)   (Proposition 1 (i)).          (3.1)
If x_0 in S_{3r}: by fact (1) the left side is >= -M lambda = -lambda(f(x_0)-eta_1), a contradiction. If x_0 is not in S_{3r}: wbar(x_0) = w(x_0) > 0, so alpha(x_0) > 0, and facts (1), (2) give
    left side >= -lambda min{M, max{(1+kappa)e(x_0)-X,-g}}-C/t >= -lambda(f(x_0)-eta_1)-C/t,
so lambda eta_1/2 <= C/t, which is false for t > 2C/(lambda eta_1). This proves the claim.
Let x not in Z. Then w(x) <= wbar(x) <= tW(x) = 0, so |F_i(x)| <= e^{eps t} for i >= 2; and x is not in S, so |F_1(x)| <= |F(x)|+sum_{i>=2}|F_i(x)| <= Pe^{eps t}. Z does not depend on eps, t, F. This is (c).

**3.4 (b).** Put etil := f-eta_1+g, so 0 <= etil <= g+M; Proposition 1 (iii) says
    (g-eta_1)|Z| <= int_Z etil dx.                                                                 (3.2)
*Claim: int_G etil dx <= |S|E_delta(|G|/|S|)+o(1) for r, kappa_0 -> 0, uniformly in the measurable sets G.*
First bound: int_G etil = int_0^{g+M}|G n {etil > a}|da <= int_0^{g+M}min{|G|,|{etil > a}|}da. Off S_{4r} etil = min{g+M,((1+kappa_0)e-(X-g))^+}. So for a > 0 {etil > a} is contained in S_{4r} u {x not in S' : X_{S'}(x) >= c_a}, c_a = 1+2(a+X-g)/((1+kappa_0)Delta) > 1 (for Delta = 0 in S_{4r}), and by fact (3) for S'
    |{etil > a}| <= |S_{4r}\S'|+mu_{delta_r}(c_a)|S'|,  delta_r = d(S') -> d(S) = delta by (F4)   (mu(infinity) = 1).
mu_delta(c) is continuous in (delta,c) and nondecreasing in delta, with mu_delta(c) <= pi/(2arccos(1/c)) = O(1+(c-1)^{-1/2}) ([D], Lemma 8delta(b)); so int_0^{g+M}(|S_{4r}\S'|+mu_{delta_r}(c_a)|S'|-mu_delta(1+2(a+X-g)/Delta)|S|)^+da -> 0 by dominated convergence. This is the first argument of the minimum in E_delta.
Second bound: for y >= 0 min{g+M,(y-(X-g))^+} <= ((g+M)/(X+M))min{y,X+M}. With fact (4) for S', s = X+M, s+Delta = X+h_1:
    int_R etil <= (g+M)|S_{4r}\S'|+(1+kappa_0)((g+M)/s)(s|S'|+int_{R\S'}min{s,e}dx) <= (g+M)|S_{4r}\S'|+(1+kappa_0)(g+M)V|S'| -> (g+M)V|S|. QED
Let y = |Z|/|S| and D(y) = gy-E_delta(y). By (3.2) and the claim y is bounded by a constant (E_delta <= V(g+M)) and D(y) <= eta_1y+o(1). E_delta is concave, E_delta(0) = 0, so D is convex, D(0) = 0 = D(zeta), D(y) = -My < 0 for 0 < y <= 1 (mu_delta >= 1, V >= 1), so zeta > 1, and D(zeta+eta) > 0 by the definition of zeta; hence D >= D(zeta+eta) > 0 on [zeta+eta,infinity). Choose r, kappa_0, eta_1 so small that eta_1y+o(1) < D(zeta+eta). Then y < zeta+eta. **Theorem 1 is PROVED.** (gy <= E_delta(y) <= V(g+M) gives zeta <= V(g+M)/g.)

## 4. Contents: Lemma 1 of part (3), Corollaries 2 and 3 of part (1)

**4.1 Lemma 1 (nested contents)**, written with the letters of part (1): Sigma = K_1 u ... u K_P is grouped, S is the partner. *Let C be a union of components of K_i, and let A_y(K_i,Z) <= c|Z| uniformly for y in C, for every finite union Z with #Z <= #S. Then A_y(Sigma,S) <= c zeta|S| uniformly for y in C.* (For part (3) read (S,T) for (Sigma,S).)

*Proof.* Let C_1 be the constant of [B], Lemma 4: for 0 < h <= 1/4, t >= 1, F in PW_{tSigma} with int_{R\S}|F|^2 <= 1 we have ||F||_2 <= C_1e^{C_1t} and |F| <= C_1h^{-1}e^{C_1ht} off S^h := S+[-h,h]. Fix a small h and eps > 0; C(h) denotes constants that do not depend on t, f, y.
*Step 1.* Let f in L^2(S), int_{R\tSigma}|f^|^2 <= 1, and F^ = f^1_{tSigma} (no thickening of Sigma). Then ||F-f||_2 <= 1, so int_{R\S}|F|^2 <= 1, and hC_1^{-1}e^{-C_1ht}F is in F(t;S^h,Sigma). Theorem 1 for the pair (S^h,Sigma) (with eta = h) gives Z containing S^h, #Z <= #S^h <= #S, |Z| <= (zeta_h+h)|S^h|, zeta_h = the number zeta for the defect d(S^h), and |F_i| <= C(h)e^{(eps+C_1h)t} off Z for t >= t_0.
*Step 2: int_{R\Z}|F_i|^2 <= N^2 := C(h)e^{2(eps+C_1h)t}.* Let d = g/4, n = ceil(t), k^ = 1_{t(hull K_i+[-2d,2d])} * nu * ... * nu (n factors nu = normalized indicator function of [-td/n,td/n]). Then 0 <= k^ <= 1, k^ = 1 on tK_i, k^ = 0 on t(Sigma\K_i), so F_i = F*k; and |k(x)| <= (pi|x|)^{-1}(n/(2pi td|x|))^n <= (pi|x|)^{-1}(pi d|x|)^{-n} <= (pi|x|)^{-1}e^{-(C_1+1)t} for |x| >= L := e^{C_1+1}/(pi d). So (F1_{R\S})*k has L^2-norm <= 1, and |(F1_S)*k| <= C_1|S|^{1/2}e^{-t}/dist(x,S) where dist(x,S) >= L. On the bounded set {x not in Z : dist(x,S) < L} use Step 1.
*Step 3.* Let f_i = F_i1_Z. Off tK_i f_i^ = -(F_i1_{R\Z})^, so int_{R\tK_i}|f_i^|^2 <= N^2, and the hypothesis for cl(Z) gives |f_i^(ty)|^2 <= C(h)e^{2pi t(c|Z|+eps)}N^2 for y in C. On tC f^ = F_i^ = f_i^+(F_i1_{R\Z})^. Hence int_{tC}|f^|^2 <= C(h)te^{2pi t(c|Z|+eps)}N^2.
*Step 4 (pointwise).* Let d_1 be the smallest distance of two components of Sigma, y in C, J = (ty-td_1/2,ty+td_1/2). A point of Sigma at distance < d_1 from y lies in the component of y, so J n tSigma is in tC, and int_J|f^|^2 <= m^2 := 1+C(h)te^{2pi t(c|Z|+eps)}N^2. N_0(z) = log||f^(z+.)||_{L^2(-1/2,1/2)} is subharmonic, N_0(z) <= C+C_1t+C|Im z|, and N_0 <= log m on {x real: |x-ty| < td_1/2-1/2}. The harmonic measure of the half-circle over this interval is <= C|z-ty|/t at z; so N_0 <= log m+C for |z-ty| <= 2, and |f^(ty)|^2 <= pi^{-1}int_{|z-ty|<1}|f^|^2dA <= Cm^2. (For t <= t_0 |f^(ty)|^2 <= |S| ||f||_2^2 <= C by (N).)
So A_y(Sigma,S) <= c|Z|+2eps+C_1h/pi uniformly on C, where |Z| <= (zeta_h+h)|S^h|. Let eps -> 0, h -> 0. d(S^h) -> d(S) by (F4), and zeta_h -> zeta: E_delta(y) is continuous in delta, uniformly in y (dominated convergence as in 3.4), and D(zeta-eta) < 0 < D(zeta+eta) for small eta > 0. QED   **Lemma 1 is PROVED.**

**4.2 Corollary 2.** Take K = K_i in the hypothesis: A(K_i,Z) <= |K_i||Z|/2 for all Z with #Z <= #S; by Remark 0(b) A_y(K_i,Z) <= |K_i||Z|/2 uniformly on K_i. Lemma 1 with C = K_i, c = |K_i|/2. **PROVED.**

**4.3 Corollary 3.** Apply Corollary 2 to Sigma := S and the partner S := T. As P >= 2, #K_i <= #S-1; so for #K <= #K_i, #Z <= #T we have #K+#Z < N and A(K,Z) <= |K||Z|/2. So A_y(S,T) <= |K_i|zeta|T|/2 uniformly on K_i, zeta formed with delta = d(T). By fact zeta <= V(g+M)/g with M = h_2, and X -> (X+h_1)/(X+h_2) is nonincreasing, X >= g: V(g+h_2)/g <= ((g+h_1)(g+h_2))^{1/2}/g = ((1+h_1/g)(1+h_2/g))^{1/2}. **PROVED.**

## 5. Part (2), Theorem 1 (gaps of a minimal pair)

Let (S,T) be a minimal pair and suppose g >= h_1(4+(1/2)log^+(1/(100 theta))). I show A(S,T) <= |S||T|/2, a contradiction. For T use A(S,T) = A(T,S).
Notation: R = the other part, omega = |L| <= rho = |R|, H = |hull S| = g+h_1+h_2, q = ((1+h_1/g)(1+h_2/g))^{1/2} <= 1+h_1/g <= 5/4, l = |hull L|, omega = theta l. By homogeneity h_1 = 1, |T| = 1; put G = g >= 4. So rho <= 1, l <= 1.

**5.1 The easy bounds.** By fact (1) A_x(S,T) <= q omega/2 on L, and (q-1)omega <= omega/4 <= rho; so A_x(S,T) <= (omega+rho)/2 on L. If (q-1)rho <= omega, then also A_x(S,T) <= q rho/2 <= (rho+omega)/2 on R, and Remark 0(a) gives A(S,T) <= |S||T|/2. **From now on omega < (q-1)rho**, so rho/omega > G.

**5.2 The bound on R.** Let hull L = [m-c,m+c], c = l/2, D = g+c; so |x-m| >= D for x in R. Let b > D and v > 0 (chosen below), P = {u_T >= v}, beta = q omega/2, J = J(b), gamma = beta/J, tail = int_D^b((b^2-s^2)/(s^2-c^2))^{1/2}ds. A_y(S,P) <= A_y(S,T) <= beta on L, since P is in T. For eps > gamma/2 the set P^eps = P+[-eps,eps] has at most #T components (fact (2)), and #R < #S; so by minimality and Remark 0(b) A_x(R,P^eps) <= rho|P^eps|/2 uniformly on R. Let eps -> gamma/2: |P^eps| -> |P+[-gamma/2,gamma/2]| <= v/(v-gamma/4) by fact (4). Facts (2) and (3) give uniformly on R (for P empty this is trivial)
    A_x(S,T) <= Hv+(rho/2)v/(v-gamma/4)+gamma tail.                                                 (5.1)
Put v = gamma/4+(rho gamma/(8H))^{1/2}. Then (5.1) is rho/2+H gamma/4+(H rho gamma/2)^{1/2}+gamma tail, and with gamma = q omega/(2J) this is <= (rho+omega)/2 if and only if
    Hq/(4J)+(H rho q/(J omega))^{1/2}+q tail/J <= 1.                                                 (5.2)
*The point:* b may be much larger than the diameter of S; then gamma tail is only a part of beta, although R lies inside the support of psi, and gamma is so small that the thickening costs little even if omega/rho is small.

**5.3 Choice of b.** kappa := 3G^2, b := kappa H rho/omega >= 3G^2 G G = 3G^4 (> 100c, > D). Let Lam := log(4b/c)-1.001; fact (5): J >= b Lam. For s >= D (s^2-c^2)^{-1/2} <= sigma/s, sigma = (1-c^2/D^2)^{-1/2}, and int_D^b(b^2-s^2)^{1/2}ds/s = b[arcosh(b/D)-(1-D^2/b^2)^{1/2}] <= b[log(2b/D)-1+D^2/b^2]. As log(2b/D) = Lam+1.001-log(2D/c),
    tail/J <= sigma(Lam-log(2D/c)+.001+D^2/b^2)/Lam,  D^2/b^2 <= (9G/8)^2/(9G^8) < .0001.
Further Hq/(4J) <= q omega/(4kappa rho Lam) <= (5/4)(1/4)/(192 Lam) <= .0017/Lam and H rho q/(J omega) <= q/(kappa Lam). Multiply (5.2) by Lam and put a = q sigma-1: (5.2) follows from
    .0017+(q Lam/kappa)^{1/2}+a Lam <= (1+a)(log(2D/c)-.0011).                                       (5.3)

**5.4 Proof of (5.3).** Let u = log(1/l) >= 0. log(2D/c) = log(2+4G/l) = u+log(4G+2l). The hypothesis says log(1/theta) <= log 100+2(G-4) (also for theta >= 1/100, since G >= 4). H <= G+1+l <= G+2 (one of l, |hull R| is 1), rho <= 1, omega = theta l, so 4b/c = 8 kappa H rho/(theta l^2) and
    Lam <= 2u+L_G,  L_G := log(2400)+2log G+log(G+2)+2(G-4)-1.001 = 2G+2log G+log(G+2)-1.2178.
The left side of (5.3) increases with Lam. q <= q_1 := 1+1/G, c/D = l/(2G+l) <= 1/(2G+1), so a <= a_1 := (1+1/G)(1-(2G+1)^{-2})^{-1/2}-1 <= .2578. Bring a(u+log(4G+2l)) to the left; since L_G > log(4G+2), it is enough that
    .0031+(q_1(2u+L_G)/kappa)^{1/2}+a_1(u+L_G-log(4G)) <= u+log(4G+2l).                              (5.4)
*u = 0 is the worst case:* the left side grows in u at a rate <= (q_1/(kappa L_G))^{1/2}+a_1 <= .05+.26, the right side at a rate >= 1-2/(4G+2) >= 8/9. So let u = 0, l = 1. Now
- L_G-log(4G) = 2G+log(G(G+2))-2.6041 <= 2.225G: .225G+2.6041-log G-log(G+2) is convex with its minimum at G = 8 (1/8+1/10 = .225), and its value there is 4.4041-log 80 = .022 > 0;
- G a_1 = 1+(G+1)((1-x)^{-1/2}-1) with x = (2G+1)^{-2} <= 1/81; (1-x)^{-1/2}-1 <= .51x, so G a_1 <= 1+.51(G+1)/(2G+1)^2 <= 1.032;
- q_1L_G/(3G^2) is decreasing in G >= 4, so (q_1L_G/kappa)^{1/2} <= (1.25*11.347/48)^{1/2} <= .5437.
The left side of (5.4) is <= .0031+.5437+1.032*2.225 <= 2.844 < 2.890 = log 18 <= log(4G+2). So (5.4), (5.3) and (5.2) hold.
Hence A_x(S,T) <= (rho+omega)/2 = |S||T|/2 uniformly on R and on L, and A(S,T) <= |S||T|/2 by Remark 0(a): a contradiction. **Theorem 1 of part (2) is PROVED**, with the stated constants.

## 6. Part (3)

**6.1 Lemma 1** is 4.1 with (S,T) in the place of (Sigma,S). **PROVED.** (Used: only Theorem 1 of part (1), (N), Lemma 4 of [B]; no stability of the constant c under thickening of K_i is needed, because Sigma is not thickened in Step 1.)

**6.2 Proposition 1'.** Let W_j = K_j u ... u K_P, s_j = m_j+...+m_P. All pairs with a smaller number of components satisfy A <= |S'||T'|/2, so Corollary 3 applies to the grouping (the smallest distance of two clusters is g' >= g, and ((1+h_1/g')(1+h_2/g'))^{1/2} <= zeta): A_y(S,T) <= m_i zeta|T|/2 uniformly on K_i, and since m_i <= m_j for i >= j,
    A_y(S,T) <= m_j zeta|T|/2 uniformly on W_j.                                                    (6.1)
*j = 1:* W_1 = S, so |S||T|/2 < A(S,T) <= m_1 zeta|T|/2 by Remark 0(a), i.e. s_1 = |S| < zeta m_1.
*j >= 2:* S\W_j = K_1 u ... u K_{j-1} is not empty and has fewer components than S, so A(S\W_j,T) <= (|S|-s_j)|T|/2. Removal (fact (2)) with (6.1): |S||T|/2 < A(S,T) <= (m_j zeta+|S|-s_j)|T|/2, i.e. s_j < zeta m_j.
*Consequence.* s_{j+1} = s_j-m_j < s_j-s_j/zeta = (1-1/zeta)s_j (zeta > 1), and s_1 = |S|; so s_j <= |S|(1-1/zeta)^{j-1}. **PROVED.** (Facts (3), (4) of the input are not needed.)

## 7. Checks, independence, remarks

**7.1 Numerical sanity checks** (floating point, not used in any proof; folder `n131_mass_contents_blind_code`). `obstacle_test.py`: the obstacle problem on a grid for 59 random configurations (2 to 5 components of S, random g, X, Delta): no component of {W > 0} without a component of S; largest quotient |Z|/(zeta|S|) = .83. `gap_check.py`: (5.2) with the exact integrals J, tail and b as in 5.3 on a grid of (G,l,theta,rho): largest left side .980 (G = 4, l = 1, theta = .01, rho = 1); the reduced inequality (5.4) at u = 0 on a fine grid G <= 4000: margin >= .133. `thickening_test.py`: fact (4) of part (2) for 80 random sets T and 4320 pairs (v,gamma): largest quotient left/right side .987, no violation.
**7.2 What was read.** The input file; the published texts BOUND_FINAL_D.md, DEFECT_FINAL_D.md and their statement files (for the definitions of F(t;S,Sigma), F_i, P[phi], X_S, mu_delta and for the tools (N), (F4), Lemma 4). Not opened: EX/targets/abn-exponent-4, EX/n131_v6_audit_version, audits, logs, other blind reports.
**7.3 Remarks.** (1) Corollary 2 needs its hypothesis only for K = K_i. (2) In Lemma 1 the constant c is used only for K_i itself. (3) In Theorem 1 of part (1) Z depends only on S, Sigma and eta (through r, kappa_0, eta_1); it is the positivity set of an obstacle problem. (4) In part (2) the constants of the statement leave little room for this method (.980 of 1 at G = 4, theta = .01).
**7.4 Taken from the input without own proof:** all facts listed there; in particular facts (1), (2), (3), (4) of part (1) and facts (2) to (5) of part (2).
