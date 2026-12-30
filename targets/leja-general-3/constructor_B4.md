Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, fourth report: a supermartingale criterion, and all compact sets with C^{1,a} outer boundary

Folder leja-general-3. Wed Dec 30, 2026. Self-contained; independent of the reports B, B2, B3.

**STATUS: PROVED by the constructor, given the cited theorems (Section 6). The author re-read the full text once after writing it (log item 123). No independent audit.**

## 1. Claims

K is a compact set in the plane, Omega the unbounded component of its complement, Gamma = boundary of Omega (outer boundary), g_K the Green function with pole at infinity, diam K = 1. All nodes are assumed to lie on Gamma. (For tau = 1 this holds for all x_m, m >= 1, by the maximum principle; x_0 has to be chosen on Gamma.)

> **Definition.** Gamma has the property (S_e), 0 < e <= 1, if there is a strong Markov process Z on Gamma with right-continuous paths that hits every point of Gamma in finite time almost surely, for every starting point, and such that for all X, z in Gamma, z != X,
>     E_z |Z_S - X|^e <= |z - X|^e   for every stopping time S <= T_X (T_X = hitting time of X).                          (1.1)

> **Theorem 1 (criterion).** Let g_K be Hoelder continuous and let Gamma have the property (S_e) for some e > 0. Then for every tau-Leja sequence of K with nodes on Gamma: Lambda_n <= C n^C and |w_n'(x_k)| >= n^{-C} ||w_n||_K, 0 <= k < n, n >= 2; C depends on e, tau and the Hoelder data.

> **Theorem 2.** If Gamma is a finite disjoint union of Jordan curves of the class C^{1,a}, 0 < a < 1, then Gamma has the property (S_e) for some e > 0. So Theorem 1 applies to every compact K with such an outer boundary (no convexity, any number of components).

## 2. Proof of Theorem 1

M_m = log max_K |w_m|, h_m = M_m + m g_K - log|w_m| >= 0, h_m(x_m) <= ell = log(1/tau) (m >= 1), |x_i-x_k| >= d_* := c N^{-A} for i < k <= N (Hoelder continuity). As in the paper of the project it suffices to show D(j,N) := M_N - M_j - sum_{j<i<N} log|x_j-x_i| <= C log(1/d_*).
Fix j < N, y = x_j, E_i = {x_i,...,x_N}, T_i = hitting time of E_i by Z started at y, p_i = P(Z_{T_i} = x_i), f_X = log|X-.|, cost_i = E f_{x_i}(Z_{T_{i+1}}) - f_{x_i}(y).

**Step 1.** D(j,N) <= ell + sum_{j<i<N} (cost_i + ell p_i). Let pi_i = law of Z_{T_i}, H_i = int h_i dpi_i. T_i <= T_{i+1}, with < only if Z_{T_i} = x_i; so pi_{i+1} >= pi_i - p_i delta_{x_i}. On Gamma h_{i+1} = h_i + M_{i+1} - M_i - f_{x_i}. Hence
H_{i+1} - H_i >= - ell p_i + M_{i+1} - M_i - cost_i - f_{x_i}(y). Sum over i; H_N = h_N(x_N) <= ell, H_{j+1} >= 0, M_{j+1} - M_j <= 0.

Now fix i, X = x_i, E = E_{i+1}, T = T_{i+1}, r = dist(X,E), t = |X-y|, p in E with |X-p| = r, B = {|w-X| < r}. E does not meet B.

**Step 2.** For every starting point w: E_w |Z_T - X|^e <= (|w-X| + r)^e + r^e. (T <= T_p, so (1.1) for p gives E_w|Z_T-p|^e <= |w-p|^e.) By Jensen, for w in B: E_w f_X(Z_T) <= log r + (log 3)/e.

**Step 3.** If t >= r, then cost_i + ell p_i <= a ( ell + (1+log 3)/e - log(t/r) ), where a = P_y(sigma < T), sigma = entrance time into B. In particular it is <= 0 if t >= C_0 r, C_0 := exp(ell + (1+log 3)/e).
*Proof.* To hit X, Z must enter B, so p_i <= a. On {sigma < T} use the strong Markov property and Step 2: contribution <= a (log r + (log 3)/e). S = min(sigma,T) <= T_X, so by (1.1) E[|Z_T-X|^e ; sigma >= T] <= t^e, and by Jensen on this event (probability 1-a)
E[f_X(Z_T); sigma >= T] <= (1-a) log t + ((1-a)/e) log(1/(1-a)) <= (1-a) log t + a/e, because log x <= x-1. Add up and subtract f_X(y) = log t. QED

**Step 4.** If t < C_0 r, then cost_i + ell p_i <= C + log^+(r/t). (Step 2 with w = y: E f_X(Z_T) <= log r + C.)

**Step 5.** Let I be the set of the i with t_i < C_0 r_i. If i < k are in I and t_i, t_k are in [2^{-m},2^{1-m}), then |x_i-x_k| >= r_i > 2^{-m}/C_0. So I has at most C elements for each m, and at most C log(1/d_*) in all, since t_i >= d_*. If r_i >= 2t_i, then dist(y,E_i) = t_i and
dist(y,E_{i+1}) >= r_i/2, so log(r_i/t_i) <= log 2 + log( dist(y,E_{i+1})/dist(y,E_i) ). These terms telescope (dist(y,E_i) is nondecreasing and lies in [d_*,1]). So sum_{I} (cost_i + ell p_i) <= C log(1/d_*), and by Step 3 the other i contribute <= 0. QED

## 3. The kernel

Gamma as in Theorem 2, |dw| = arc length. The complement of Gamma consists of Omega and the interiors of the curves. For f in C^{1,b}(Gamma) let Hf be the harmonic extension to the complement (bounded at infinity) and Nf(z) the sum of the two normal derivatives of Hf at z, each in the
direction from Gamma into the domain. By Kellogg's theorem (conformal maps and Green functions are C^{1,a} up to the boundary, with non-vanishing derivative) Nf(z) = p.v. int (f(w)-f(z)) j(z,w)|dw| with a symmetric j > 0, continuous off the diagonal, and
    j(z,w) = (2/pi) |z-w|^{-2} (1 + O(|z-w|^a))   as |z-w| -> 0.                                                      (3.1)
(On a simply connected side j = |phi'(z)phi'(w)| / (pi |phi(z)-phi(w)|^2), phi = conformal map onto a half plane or disc, locally; for Omega with several boundary curves the difference is bounded.) For X in Gamma, Hf_X = log|.-X| - g_K in Omega and = log|.-X| in the interiors. At z != X the
normal derivatives of log|.-X| from the two sides cancel, so
    int (f_X(w)-f_X(z)) j(z,w)|dw| = - 2 pi mu'(z) <= - c_mu < 0   for all X != z,                                       (3.2)
mu' = density of the equilibrium measure (Hopf's lemma). Let 0 < s < a/2, 0 < c_1 < 1, phi(r) = (r/c_1)^{-s} for r < c_1, phi(r) = 1 for r >= c_1, and
    a(z,w) = phi(|z-w|) j(z,w),      Af(z) = p.v. int (f(w)-f(z)) a(z,w)|dw| .

**Lemma 1.** There are c_1, c > 0 and, for this c_1, s_0 > 0 such that for 0 < s <= s_0 and X != z in Gamma, R = |X-z|:   Af_X(z) <= - c - c s (phi(R)/R) 1{R < 2c_1}.

*Proof.* By (3.2), Af_X(z) = -2 pi mu'(z) + I, I = int_{|w-z|<c_1} l(w)(phi-1) j|dw|, l(w) = log(|w-X|/|z-X|). Let w = gamma(u), z = gamma(0), u = arc length.
*Case R >= 2c_1.* l(w) = - Re((w-z)/(X-z)) + O(|w-z|^2/R^2), w-z = u gamma'(0) + O(|u|^{1+a}), |w-z| = |u|(1+O(|u|^a)), and (3.1). The odd main term cancels. As int_0^{c_1}(phi-1)u^{a-1}du = s c_1^a/(a(a-s)) and int_0^{c_1}(phi-1)du = s c_1/(1-s),
|I| <= C s (c_1^a/R + c_1/R^2) <= C s/c_1. For s <= s_0(c_1) this is <= c_mu/2.
*Case R < 2c_1.* For small c_1, X = gamma(q), |q| = R(1+O(R^a)). *Main term:* replace gamma by its tangent line and j by (2/pi)u^{-2}. With x = |q|/c_1 and phi(u)-1 = s int_u^{c_1} phi(v)dv/v we get
    I_0 = (2/(pi|q|)) s int_0^{1/x} (xv)^{-s} G(v) dv/v ,   G(v) = int_{-v}^{v} log|1-u| u^{-2} du .
G(0) = G(infinity) = 0 and G'(v) = v^{-2} log|1-v^2| is < 0 for v < 2^{1/2} and > 0 for v > 2^{1/2}; so G < 0 on (0,infinity). As 1/x >= 1/3, I_0 <= - c_3 s phi(R)/R with an absolute c_3 > 0.
*Errors.* Write w-z = u gamma'(0)(1+e(u)), e(u) = O(|u|^a). For |u| <= |q|/2, (w-z)/(X-z) = (u/q)(1+e(u))/(1+e(q)), so l(w) - log|1-u/q| = (odd term const*u) + O(|u|^{1+a}/|q|) + O(u^2|q|^{a-2}); the odd term cancels against the even weight. For |u| > |q|/2 the difference is O(|u|^a),
since |gamma(u)-gamma(q)| = |u-q|(1+O(|u-q|^a)). The errors in j and phi(|w-z|) are relative errors O(|u|^a), and s O(|u|^a)phi. With phi(u)-1 <= s log(c_1/u) phi(u) all these errors sum up to at most
C s phi(R) R^{a-1} (1+log(c_1/R)^+) <= C c_1^{a/2} s phi(R)/R. For small c_1 this is <= (c_3/2) s phi(R)/R. (c_1 is chosen first, then s_0.) QED

**Lemma 2.** For c_1, s as in Lemma 1 there is e in (0,1/4] such that for all X != z in Gamma: p.v. int (|w-X|^e - |z-X|^e) a(z,w)|dw| <= 0.

*Proof.* Let l be as above. e^v - 1 <= v + v^2 e^{v^+}/2 gives int (|w-X|^e-|z-X|^e) a <= e R^e [ Af_X(z) + (e/2) int l^2 (1+|w-z|/R)^{1/4} a(z,w)|dw| ]. The last integral is <= C(c_1,s) (1 + (phi(R)/R) 1{R<2c_1}): for |w-z| < R/2 we have l^2 <= C|w-z|^2/R^2 and
int_0^R phi(u)du <= C R phi(R); for |w-z| in (R/2,2R) the singularity log^2 at X is integrable; for |w-z| > 2R use int_R^{infinity} log^2(u/R)(u/R)^{1/4} phi(u) u^{-2}du <= C phi(R)/R. So by Lemma 1 the bracket is <= 0 for small e. QED

## 4. The process; proof of Theorem 2

By (3.1), j > 0 and compactness, a(z,w) is comparable to |z-w|^{-2-s} for all z != w in Gamma, and Gamma is a 1-set. Let E(f,f) = (1/2) int int (f(z)-f(w))^2 a(z,w)|dz||dw|, D = {f : E(f,f) < infinity} in L^2(Gamma,|dz|). By [CK, Theorem 1.1] (d = 1, order 1+s in (1,2)) this form belongs to a
conservative Hunt process Z on Gamma with a continuous transition density q_t(z,w), comparable to min(t^{-1/(1+s)}, t|z-w|^{-2-s}) for 0 < t <= 1. As 1/(1+s) < 1, int_0^1 q_t(z,X)dt is bounded above and below by positive constants, uniformly in z, X; hence P_z(T_X <= 1) >= c > 0 for all z, X
(compare the occupation times of small discs around X, then use quasi-left-continuity), and T_X is finite almost surely with exponential tails.

**Lemma 3.** Let s < b <= 1 and f in C^{1,b}(Gamma). Then Af is bounded and continuous, and f(Z_t) - int_0^t Af(Z_u)du is a martingale under every P_z.

*Proof.* Let A_h f(z) = int_{|w-z|>h} (f(w)-f(z))a(z,w)|dw|. By (3.1) and f(gamma(u)) - f(gamma(0)) = u f'(0) + O(|u|^{1+b}), the part h' < |w-z| < h contributes O(h^{b-s}+h^{a-s}) (odd terms cancel up to this error). So A_h f -> Af uniformly, and Af is continuous. For Lipschitz h_1,
- int h_1 A_h f |dz| = (1/2) int int_{|z-w|>h} (f(z)-f(w))(h_1(z)-h_1(w)) a -> E(f,h_1). Lipschitz functions are dense in D, so f is in the domain of the generator, and the generator maps f to Af. Hence Q_t f = f + int_0^t Q_u Af du almost everywhere, and everywhere, because both sides are
continuous (Q_t = semigroup of Z). The Markov property gives the claim. QED

*Proof of Theorem 2.* Let e be as in Lemma 2, z != X, v(w) = |w-X|^e, 0 < h < |z-X|, and v_h(w) = v(w) chi(|w-X|/h), chi smooth and nondecreasing, chi = 0 on [0,1/2], chi = 1 on [1,infinity). Then v_h is in C^{1,a}(Gamma), a > s, 0 <= v_h <= v, and v_h = v where |w-X| >= h. So for |z'-X| >= h:
Av_h(z') <= p.v. int (v(w)-v(z'))a(z',w)|dw| <= 0 by Lemma 2. Let sigma_h be the entrance time into {|w-X| < h} and S <= T_X a stopping time. By Lemma 3 and optional stopping E_z v_h(Z_{min(S,sigma_h)}) <= v(z), hence E_z[v(Z_S); S < sigma_h] <= v(z). For h -> 0 the times sigma_h increase to a
time sigma_0 <= T_X, and Z_{sigma_h} -> X; by quasi-left-continuity Z_{sigma_0} = X, so sigma_0 = T_X. On {S < T_X} we have S < sigma_h for small h, and on {S = T_X} v(Z_S) = 0. Monotone convergence gives (1.1). QED

## 5. Remarks

1. Theorem 1 uses the greedy property only through h_i >= 0 and h_i(x_i) <= ell. The constants are explicit in e: C_0 = exp(ell + (1+log 3)/e).
2. *Corners (numerical evidence, no proof).* For an infinite corner let j be the kernel of the trace of planar Brownian motion on its two sides (explicit). The kernel |z-w|^{-s} j(z,w) gave int log(|w-X|/|z-X|) |z-w|^{-s} j(z,w)|dw| < 0 for s = 0.05 and s = 0.2, for the angles 20, 45, 90, 120, 135, 170
degrees and 68 positions of X each (code_B/damped_corner.py). At a corner with exterior angle > pi, mu' is large, as needed for far X. At re-entrant corners mu' -> 0, and (S_e) cannot be expected for far X: see 4. Polygons with re-entrant corners are treated in constructor_B2.md by another argument.
3. *Numerical test of Lemmas 1 and 2 (code_B/curve_check.py).* Curves zeta + b zeta^{-2}, |zeta| = 1, b = 0, 0.2, 0.35 (not convex for b > 1/4), c_1 = 0.3, s = 0.1 and 0.3, e = 0.02, 3360 pairs (z,X) for each curve, |X-z| down to about 0.002. Both integrals were < 0 for all pairs; the largest value of
Af_X was -0.42 or less in all cases, and |Af_X| was at least 900 times the error in the exact identity (3.2) for the same pair. (A first version of the program did not resolve the singularity at X; its results were discarded.)
4. *Limits of the method (heuristic).* If A generates a process on Gamma with A f_X <= 0 for all X, then int A f_X(z) dmu(X) = 0 apart from the contribution of X near z, since the potential of mu is constant on Gamma. So the slack for far X is limited by mu'(z). For fractal quasicircles the ratio of the harmonic
measures of the two sides is unbounded over the scales, and a uniform slack at every point is not to be expected. Quasicircles remain open.

## 6. Literature

Kellogg's theorem and Hopf's lemma: Ch. Pommerenke, Boundary Behaviour of Conformal Maps, Springer 1992, Section 3.3 (cited from memory). [CK] Z.-Q. Chen, T. Kumagai, Heat kernel estimates for stable-like processes on d-sets, Stochastic Process. Appl. 108 (2003), Theorem 1.1 (statement read).
General facts on symmetric Hunt processes: M. Fukushima, Y. Oshima, M. Takeda, Dirichlet Forms and Symmetric Markov Processes, de Gruyter (cited from memory).

## 7. Steps that an auditor should attack first

1. Section 2, Step 3 (Jensen on the event sigma >= T) and Step 5. 2. (3.1) for several boundary curves and (3.2). 3. Lemma 1, case R < 2c_1: cancellation of the odd terms, size of the errors, order of the choice of c_1 and s. 4. Proof of Theorem 2: Av_h <= Av, and the limit h -> 0.

## 8. Proposed text for the problem sheet (LaTeX)

```latex
\textbf{Smooth boundaries.} Let the outer boundary $\Gamma$ of $K$ be a finite disjoint union of Jordan curves of class $C^{1,\alpha}$, $0<\alpha<1$ (no convexity). Then $\Lambda_n\le Cn^C$ and $|w_n'(x_k)|\ge n^{-C}\|w_n\|_K$ for every
$\tau$-Leja sequence with nodes on $\Gamma$. The proof has two parts. (1) If there are $\varepsilon>0$ and a strong Markov process $Z$ on $\Gamma$ that hits points, such that $|Z_t-X|^\varepsilon$ is a supermartingale up to the hitting time of $X$
for every $X\in\Gamma$, then the growth is polynomial. (2) The trace of planar Brownian motion on $\Gamma$, with the rate of short jumps multiplied by $|z-w|^{-s}$, has this property for small $s,\varepsilon>0$. (Proved by one constructor; not yet audited.)
```
