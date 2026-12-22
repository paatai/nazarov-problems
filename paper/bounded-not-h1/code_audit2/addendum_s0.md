Curated by Paata Ivanisvili

# Addendum to AUDIT_paper_2: the number s_0 in Theorem 3 (third open question of Section 10)

Status: found in this audit, **one check only** (the finder). Not needed for the acceptance of the paper. Not in fixes.diff.
Notation and numbers as in main.tex (md5 f548eafaf37e4c92fe45e9a8d1295595).

The paper takes s_0 = 1/2 if DG(0) = 0 or A >= 0, and s_0 close to 1 otherwise, and leaves open whether s_0 = 1/2 is always allowed.

**Proposition A.** If sigma(A) ∩ (-eps,0) = ∅ for some eps > 0, one can take s_0 = 1/2 in Theorem 3, for every G as in the theorem.

**Proposition B.** For every m in (0,1) there are a bounded self-adjoint A whose spectrum accumulates at 0 from both sides, a bounded
self-adjoint L with ||L|| <= m, and s_1 in (1/2,1) such that for every s in (1/2,s_1] there is x in X_s, x != 0, with

    (Ax)' = -x + Lx   and   kappa(x) = (x(0) - Lx(0))_+ = 0.

So for G(x) = Lx the map kappa is not injective on M_{s,eta}, for every eta > 0 and 1/2 < s <= s_1: Theorem 3(a) is false for these s. So is (b): 1-SL is
injective on X_1 (||(Sf)'|| <= ||f'||), hence x is not in H^1(0,oo), although kappa(x) = 0. The first statement of Theorem 3 is not affected.
The number s_0 cannot be 1/2 in general, whatever the value of ||DG(0)|| in (0,1). One can take A = diag(1;2^-k;-2^-n).

Together: the restriction s > s_0 can be removed if the negative spectrum does not accumulate at 0, and not in general if the
spectrum accumulates at 0 from both sides. This is the same division as in Theorem 4.

## Proof of Proposition A

Write S = S' + S'' with S''f = 1_{a<0} Sf. Where a < 0 we have |a| >= eps and a(Sf)' = -Sf + f, so ||(S''f)'|| <= (2/eps)||f||, and S'' maps X_s
into X_1. For 1/2 < s <= 1 put |f|_1 = ||f'||. By the proof of Lemma 3.2, |S'f|_s <= |f|_s and ||S'f|| <= ||f|| + (alpha/2)^{1/2}|f(0)|, also for s = 1,
and (2.2) holds for s = 1. So the argument of Section 6.1 with c' = 1 shows that S'L has norm < 1 in an equivalent norm of X_s, for every
s in (1/2,1]. Hence J = 1 - S'L is invertible on X_s and on X_1, and J^{-1} on X_1 is the restriction of J^{-1} on X_s (Neumann series). In the
same way 1 - SL is invertible on X_1, because ||(Sf)'|| <= ||f'|| for both signs of a.

*1 - SL is bijective on X_s.* If x = SLx, x in X_s, then Jx = S''Lx in X_1, so x in X_1 and x = 0. If f in X_s, let y = J^{-1}f. Then
(1-SL)y = f - S''Ly with S''Ly in X_1. Let z in X_1 with (1-SL)z = S''Ly. Then (1-SL)(y+z) = f.

So DF(0) is invertible for all s in (1/2,1), and (a) follows as in Section 6.2. The first half of (b), and (c), do not change. For the second
half of (b) let kappa(x) in K_1 and g_1 = S''(G∘x) in X_1. Then x = U kappa(x) + g_1 + S'(G∘x), and y -> S'(G∘y) is a contraction near 0 in the
norm |.|_s + mu||.||. The iteration y_{j+1} = U kappa(x) + g_1 + S'(G∘y_j), y_0 = 0, converges to x if eta is small, and
||y_{j+1}'|| <= ||(U kappa(x) + g_1)'|| + gamma ||y_j'||. So x in X_1. The bound (6.2) then follows from x = U kappa(x) + S(G∘x) and ||(Sf)'|| <= ||f'||. ∎

## Proof of Proposition B

**1. The operators.** Let V = artanh m, C = [[0,1],[-1,0]], so C^2 = -1 and exp(phi C) = cos(phi) + C sin(phi). Let H = l^2(N_0;R^2) with
basis e_j^+ = (1,0), e_j^- = (0,1) at the place j, and for R >= 2

    A e_j^+ = a_j e_j^+,  a_j = R^{-2j},       A e_j^- = -R^{-2j-1} e_j^-,
    (Lx)_i = sum_{j-i odd} (2m/pi) (j-i)^{-1} C x_j .

For a function T(z) = sum_k T_k z^k on |z| = 1 with matrix values let (Tx)_i = sum_{j>=0} T_{j-i} x_j. The symbol of L is i m sgn(theta) C at
z = e^{i theta}, |theta| < pi. So ||L|| <= m, and L is self-adjoint, because both (j-i)^{-1} and C are antisymmetric. Let

    h(z) = (2V/pi) artanh(z) = (V/pi) log((1+z)/(1-z)),   |z| < 1 .

It is real on (-1,1), |Im h| <= V/2, and h(z) - h(1/z) = iV sgn(theta) for z = e^{i theta} (boundary values; h has real coefficients). Put

    U_0(z) = exp(-h(z)C),   L_0(z) = exp(h(1/z)C),   D = (1-m^2)^{1/2} = 1/cosh V .

Then D U_0 L_0 = D exp(-iV sgn(theta) C) = 1 - i m sgn(theta) C is the symbol of M := 1 - L. On N_0 the operator U_0 is upper triangular
(it uses j >= i), L_0 is lower triangular (j <= i), both with diagonal blocks 1. In the product (U_0L_0)_{ij} only k >= max(i,j) occur, so

    M = D U_0 L_0   on l^2(N_0;R^2).

U_0, L_0 and their inverses have norm at most K = e^{V/2}, because C is normal with eigenvalues ±i.

**2. Approximate solutions.** Let V^j = L_0^{-1} e_j^+. It is supported on places i >= j, V^j_j = (1,0), |V^j| <= K. Let W^j = U_0 e_j^+. It is
supported on i <= j, W^j_j = (1,0), |W^j| <= K, and M V^j = D W^j. Let Y^j = a_j A^{-1}(W^j - e_j^+). It is supported on i < j, where |A| >= R a_j, so
|Y^j| <= K/R. Let E_j(t) = exp(-Dt/a_j), let rho = (rho_j) be real with

    ||rho||_w^2 = sum_j a_j^{1-2s} rho_j^2 < oo,

and u = sum_j rho_j E_j (V^j + Y^j). Since A(e_j^+ + Y^j)/a_j = W^j, we get (Au)' = -Mu + e with

    e = sum_j rho_j E_j e^j,   e^j = M Y^j - (D/a_j) A (V^j - e_j^+),   |e^j| <= 3K/R,

because V^j - e_j^+ is supported on i > j, where |A| <= R^{-2} a_j.

**3. Almost orthogonality.** *For 1/2 < s <= 3/4, R >= R_0 and f = sum_j rho_j E_j v_j with vectors v_j we have ||f||_s <= C sup|v_j| ||rho||_w, and
||f||_s >= c ||rho||_w if 1 <= |v_j| <= 2K for all j. Here R_0, C, c > 0 depend only on m.* Let lambda_j = D/a_j. Then [f]_s^2 = sum rho_j rho_k <v_j,v_k> G_jk with

    G_jk = 2/(lambda_j+lambda_k) * int_0^oo h^{-1-2s} (1-e^{-lambda_j h})(1-e^{-lambda_k h}) dh .

For lambda_j <= lambda_k use 1-e^{-r} <= min(1,r) and split at 1/lambda_k and 1/lambda_j, with h^{-2s} <= h^{-1} lambda_k^{2s-1} between these points:
G_jk <= 2 lambda_j lambda_k^{2s-2} (3 + log(lambda_k/lambda_j)). So G_jk (lambda_j lambda_k)^{1/2-s} <= 2 (lambda_j/lambda_k)^{3/4} (3 + log(lambda_k/lambda_j)), which is
at most 2 R^{-3|j-k|/2}(3 + 2|j-k| log R). By Schur's test the part j != k is O(R^{-3/2} log R). For j = k we have G_jj = theta_s lambda_j^{2s-1} with theta_s between two
positive constants. The L^2 norm is at most C sup|v_j| ||rho||_w, because sum a_j^{2s-1}/lambda_j is bounded. This proves the claim.

It applies to v_j = V^j + Y^j: the supports of V^j and Y^j are disjoint, so 1 <= |v_j| <= 2K. Hence ||u||_s >= c||rho||_w and ||e||_s <= (C/R)||rho||_w.

**4. Exact solutions.** The operator N of Section 6.3 satisfies |||NLf||| <= m|||f|||, |||Nf||| <= |||f||| for every s in (1/2,1), and ||f||_s <= |||f||| <= 2||f||_s. So there
is y in X_s with y = N(Ly + e), that is, (Ay)' = -My + e, and ||y||_s <= (C/R)||rho||_w. Then x = u - y in X_s solves (Ax)' = -x + Lx, and
||x||_s >= (c - C/R)||rho||_w > 0 if rho != 0 and R is large.

**5. kappa(x).** For v, g in X_s with (Av)' = -Mv + g let k[v,g] = (Mv(0) - g(0))_+. By Lemma 3.3 v = U k[v,g] + S(Lv+g), and by Lemmas 3.1 and 3.2, (2.1) and
(2.3), |k[v,g]|_{K_s} <= C (s-1/2)^{-2} (||v||_s + ||g||_s). Hence

    kappa(x) = k[u,e] - k[y,e],   |k[y,e]|_{K_s} <= C (s-1/2)^{-2} R^{-1} ||rho||_w .

For t > 0 we have Mu - e = -(Au)' = D sum_j rho_j E_j(t) a_j^{-1} A(V^j + Y^j). We take the component along e_i^+ and let t -> 0; sum|rho_j| < oo. With
cos h(z) = sum_k u_k z^k, the (1,1) entry of U_0(z),

    k[u,e]_i = D ( sum_{j>=i} u_{j-i} rho_j + sum_{j<i} (a_i/a_j)(V^j_i)_1 rho_j ) .

The space K_s is the space of all sequences with ||.||_w < oo, with this norm. In the second sum the weighted matrix entries are at most
K (a_i/a_j)^{3/2-s} <= K R^{-3(i-j)/2}, so it is O(R^{-3/2})||rho||_w. Altogether

    kappa(x) = D (T + Delta) rho,   (T rho)_i = sum_{j>=i} u_{j-i} rho_j,   ||Delta|| <= C (s-1/2)^{-2} R^{-1}  in the norm ||.||_w .

**6. The kernel.** The zeros of cos h(z) in the disc are ±r_0, ±r_1, ... with r_k = tanh((2k+1) pi^2/(4V)), because h(z) = (k+1/2)pi forces (1+z)/(1-z) > 0. Fix
w in (r_0,r_1), and for large R choose s = s(R) by R^{-2(s-1/2)} = w, that is,

    s(R) = 1/2 + log(1/w)/(2 log R) .

With rho_j = w^j sigma_j the norm ||rho||_w is the l^2 norm of sigma, and T becomes phi(B) with the backward shift B on l^2(N_0) and phi(z) = cos h(wz). The
function phi is analytic in a neighbourhood of the closed unit disc, it has the two simple zeros ±r_0/w in the open disc and no zero on the
circle. So phi(B) = (B - r_0/w)(B + r_0/w) psi(B) with psi(B) invertible. Each factor B - z, |z| < 1, is surjective with a one-dimensional
kernel, so phi(B) is surjective with a two-dimensional kernel. Since ||Delta|| <= C (log R)^2/R -> 0, for large R the operator T + Delta is also
surjective with a two-dimensional kernel. A vector rho != 0 in this kernel gives x in X_s, x != 0, with (Ax)' = -x + Lx and kappa(x) = 0.

Fix such an R and let s_1 = s(R). For 1/2 < s <= s_1 the same x is in X_s. Since beta x is a solution with kappa(beta x) = 0 = kappa(0) for all real beta, kappa is not
injective on M_{s,eta}. For A = diag(1;2^-k;-2^-n) take R = 2^p, let L act as above on the coordinates with a = R^{-2j} and a = -R^{-2j-1}, j >= 0, and be 0 on
the others; the other components of x are 0. ∎

## Numerical check

check_s0.py computes all decaying solutions of the truncated example exactly in high precision and minimizes |kappa(x)|_{K_s}/[x]_s. For s < s_1 the minimum
decays exponentially in the number N of scales, for s > s_1 it stabilizes. check_s0_onesided.py does the same with negative spectrum in [-1,-1/2]
(Proposition A): the minimum stays bounded below, also for s = 0.51. Output in outputs.txt.

## If the authors want to use this

*Theorem 3, last sentence.* Old: "If $D\cG(0)=0$ or $A\ge0$, one can take $s_0=\frac12$."
New: "If $D\cG(0)=0$, or if $\sigma(A)\cap(-\eps,0)=\emptyset$ for some $\eps>0$, one can take $s_0=\frac12$."
with the proof of Proposition A at the end of Section 6.2.

*Section 10, third question.* Replace it by Proposition B, or by the sentence "If $D\cG(0)\ne0$ and the spectrum of $A$ accumulates at $0$ from both sides, then $s_0=\frac12$ is
in general not possible, even for linear $\cG$ with small norm; we do not know the exact condition." Both statements need a second check first.
