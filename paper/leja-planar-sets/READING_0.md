Curated by Paata Ivanisvili

**Reading before the audit, made by a helper of the integrator; not a paper audit. Auditors of the paper should not open this file before they have written their own reports.** The numbers of pages and the texts quoted below belong to earlier versions of the draft (main.tex, main_v2.tex); the last section concerns the text after the fixes. Scripts: `code_reading/`.

# Referee report on "Lebesgue constants of Leja points in the plane"

Checked: main.tex, and main_v2.tex (new Section 6.5 with Prop. 6.3; Sections 1.2-1.4 and 9.2 changed). Numbers below are those of main_v2.pdf. Every estimate was re-derived; I did not check quotations from the literature.

## 0. Verdicts

| Item | Verdict | Points |
|---|---|---|
| Lemma 2.1 (separation) | VALID | - |
| Lemma 2.2 (end) | VALID | - |
| Lemma 2.3 (descent) | VALID | 2-B |
| Section 2.2, Section 2.4 | VALID | 2-A |
| Lemma 3.1 (geometry, Harnack) | VALID | 3-A, 3-C, 3-D |
| Lemma 3.2 (potential of harmonic measure, also x on Gamma) | VALID | 3-E |
| Lemma 3.3 (measure lambda_{y,h}) | VALID WITH FIXES (order of constants) | 3-A |
| Lemma 3.4 (dyadic sum) | VALID | - |
| Lemma 3.5 (vertices) | VALID WITH FIXES (c_1) | 3-B |
| Lemma 4.1 | VALID | - |
| Lemma 4.2 (states on a side) | VALID | 4-A, 4-C |
| Lemma 4.3 (states at a vertex) | VALID | 4-B, 4-D |
| Lemma 5.1 (start of the descent) | VALID | - |
| Lemma 5.2 (step from a side) | VALID | - |
| Lemma 5.3 (step from a vertex) | VALID | 5-A |
| Lemma 6.1 (points inside a curve) | VALID | - |
| Prop. 6.2 (three cases) | VALID | 6-C |
| Theorem 1 | VALID | - |
| Prop. 6.3 (all regular K) | VALID WITH FIXES (two sentences) | 6-A, 6-B |
| Corollary 2 | VALID | 6-D |
| Lemma 7.1 | VALID WITH FIXES (c_1) | 7-A, 7-C |
| Lemma 7.2 (Cases 1-5) | VALID | 7-D |
| Lemma 7.3 | VALID WITH FIXES (one missing sentence) | 7-B |
| Theorem 3 | VALID | 7-E |
| Lemma 8.1 | VALID | - |
| Lemma 8.2 | VALID | - |
| Lemma 8.3 (second moments) | VALID | 8-B |
| Theorem 4 (i)-(iv) | VALID | 8-A, 8-C, 8-D |
| Corollary 5 | VALID | - |
| Introduction, abstract | one wrong statement in the sketch (1-A), one inexact sentence (1-B) | 1-A ... 1-F |
| Section 9 | two sentences claim too much | 9-A, 9-B |

## 1. List of points

**Fatal:** none.

**To be fixed** (no proof breaks; full text and replacement text below, in the section named by the first digit):
1. **3-A** order of constants: rho_* is chosen after kappa and after the constant of Lemma 3.1(d); Lemma 3.1 and Section 5.1 say the opposite, which reads as circular.
2. **3-B = 7-A** c_1 is decreased in Lemmas 3.5 and 7.1, after M, k_0, c_3 were chosen with it (Lemma 4.2). Fix c_1 once, at the start.
3. **7-B = 4-D** Lemma 7.3: the cost of a switch for x in W at a vertex is not covered by any stated bound. It is true; one sentence is missing.
4. **6-A** Prop. 6.3: the proof says that (1.2) "was used only for these facts", but it was also used to make delta_1 and Delta small. For delta_1 this is covered by c_7. For Delta it is needed in one place (Lemma 6.1, estimate (2.1) with R = Delta), and there a constant that depends on Gamma repairs it.
5. **1-A** Section 1.4: the bound -c ab/|x-y|^2 is false for |x-y| much smaller than max(a,b).
6. **1-B** abstract: the condition on the points of tau-Leja sequences is not stated exactly.
7. **9-A** Section 9.2: in Section 7 condition (1.1) is also used in (7.1), (I1), (7.6).
8. **9-B** Section 9.1: the last conclusion is stronger than what the argument shows.

**Cosmetic:** 1-C, 1-D, 1-E, 1-F, 2-A, 2-B, 3-C, 3-D, 3-E, 4-A, 4-B, 4-C, 5-A, 6-B, 6-C, 6-D, 7-C, 7-D, 7-E, 8-A, 8-B, 8-C, 8-D.

## 2. Details by section

### Section 3 (far references) -- checked line by line, re-derived. No fatal error found.

What I re-derived:
- **Lemma 3.1.** (a) lower bound 1/2 needs |s-s'| <= 2 rho_* <= 1/kappa_0: correct. Second claim: scaling near a vertex, compactness if rho = rho_*. (b) |p.nu| <= kappa_0 sigma^2/2 <= 2 kappa_0 |p|^2 gives |p -+ r nu| >= r for r <= 1/(4 kappa_0); r = c_0 rho <= 1/(16 kappa_0). (d) pi < psi_v < 2pi - omega_v is equivalent to omega_v < pi; cos(pi^2/(2 psi_v)) > 0. (e) Harnack factor (R-|z|)/(R+|z|) = h/(2R-h) >= h/(2R).
- **Lemma 3.2.** Sign check for bounded and unbounded W_q; for x on Gamma the argument (means over circles, Gamma has area zero, all points regular) is complete.
- **Lemma 3.3.** Positivity: (1/2) omega_{q+} >= 2 c_2 (h/rho) omega_{z0}. Mass 1. Potential: the coefficient of g(z_0) is +c_2h/rho - 2c_2h/rho = -c_2h/rho, that of g(z_1) is -c_2h/rho; so the bound with B(x) is right. B(x) for |x-v| <= 2r_*: difference of squares = rho (x-v).e_v + (3/4) rho^2, right; x = v is included. B(x) for |x-v| > 2r_*: |log ratio| <= (rho/2)/(1.5 r_*), g(z_0) >= c rho^kappa, right. All constants are uniform in rho.
- **Lemma 3.4.** Sum (3.7): my value of the supremum over all dyadic sequences is 2.27 (< 4). Mass <= M 2^{k0+1}/(k_0 c_0 rho^2).
- **Lemma 3.5.** Right; the case phi = +-pi/2 of Lemma 3.1(d) is what is used.

Points (all "to be fixed" or cosmetic):
- **3-A (to be fixed, order of constants).** Proof of Lemma 3.3, "c rho^kappa >= 2 rho/r_* for all rho <= rho_* if rho_* is small": here rho_* is chosen AFTER kappa and after the constant c of Lemma 3.1(d). But Lemma 3.1 introduces kappa and c after rho_*, and Section 5.1 says "in the order r_*, rho_*, c_0, kappa, c_1". As written this looks circular. It is not, because kappa = max pi/psi_v depends only on the angles and the c in (d) only on Gamma and r_*. Fix: add at the end of Lemma 3.1: "The number kappa depends only on the angles omega_v, and the constants in (c) and (d) depend only on Gamma and r_*, not on rho_*." In Section 5.1 write "in the order kappa, r_*, rho_*, c_0, c_1".
- **3-B (to be fixed).** c_1 is made smaller later: "if c_1 is small enough" in Lemma 3.5 and in Lemma 7.1. But M, k_0, c_3 (Lemma 4.2) depend on c_1, and Lemma 7.1 uses the same M, k_0. Fix, after Lemma 3.5: "(3.3) and (3.6) remain true if c_1 is decreased. We fix c_1 so small that Lemmas 3.3, 3.5 and 7.1 hold; the constant c_1 needed in Lemma 7.1 does not depend on M and k_0."
- **3-C (cosmetic).** Lemma 3.1(e): say "with nu as in (b)". In (b), if v is an end point of an arc, there is no angle: add "(if v is an end point, both directions are possible)".
- **3-D (cosmetic).** Proof of 3.1(b): "By (a) no other point of Gamma lies in these discs if r = c_0 rho and c_0 <= 1/8": for this inclusion (discs in D(y,2c_0 rho)) no bound on c_0 is needed. The bound c_0 <= 1/8 (even c_0 <= 1/2) is used for r = c_0 rho <= 1/(4 kappa_0). Say so.
- **3-E (cosmetic).** After Lemma 3.2: the constant in omega_q(D(x,s)) <= C(s/dist(q,Gamma))^{1/2} uses that every component of Gamma has diameter >= c (hypothesis of (2.1) with R = c dist(q,Gamma)). Add these words.

### Section 4 (two moving references) -- checked line by line, all constants recomputed. No error found.

What I re-derived:
- **Lemma 4.1.** (c) from log|1-u| <= -Re u + |u|^2/2, alpha a = beta b, alpha a^2 + beta b^2 = ab. (b) both cases a <= t and a > t, with P(a,t)-P(a,b) = log(b/t) + log(min(a,b)/min(a,t)). (a) log(1+s) <= s - s^2/(2(1+s)); (1-s)^{-2} <= 1+2s+8s^2 on [0,1/2] (equality at 1/2, since sum (k+3)2^{-k} = 8); the two cases a <= xi, a > xi give 16u and 12u; bracket z+log(|1-z|+0.01) = -0.1733 at 1/2 and -0.0971 at 5/4; 0.09*16/25 = 0.0576 > 0.05. Test with 2*10^6 random triples: the smallest value of -Phi t(t+a)/(ab) is 0.0871 (claimed 0.05); (c) is sharp.
- **Lemma 4.2.** Step 1 (kappa_0/2 + 1/2 <= kappa_0, t <= 1). Step 2: formula for P', Lipschitz constant 4 kappa_0/|sigma| on |s| <= |sigma|/2, the linear terms cancel because alpha a = beta b. Step 4, t >= 2c_0 rho: kappa_0/(2c_0) - (kappa_0/(2c_0)+1) = -1. Step 4, t < 2c_0 rho: 0.99*(-9/200)+1/100 = -0.0345 <= -0.03, and 1/|sigma| >= 1/(2t). (c): f'(a) = b(a+b)^{-2}[1-(2ab+a^2)|lambda_y|], and a^2|lambda_y| <= 1/100 as well, because a <= 1.01 c_3 rho; second part: maximum 0.905 <= 0.95. Monotonicity is needed only for one coordinate, both are covered.
- **Lemma 4.3.** (4.6): exact for segments (|s e_2 - a e_1|^2 = (s+a)^2 - 2 chi s a); in general the error is alpha*2Ca + beta*Cb = 3C eps. Step 2 for s >= a and s < a, end point: log(1/4) = -1.386 < -5/4. Step 4: 0.99/4 - 1/10 = 0.1475 >= 1/8. t >= r_*: (a+b)/2 <= 1 is used. (c): derivative 1 - 2 eps|lambda_v|. End point: only eps = b changes.

Points:
- **4-A (cosmetic).** Lemma 4.2, Step 5(c): "f'(a) has the sign of 1-(2ab+a^2)|lambda_y| > 0": add the reason for the term a^2: "since a, b <= 1.01 c_3 rho, also a^2|lambda_y| <= 1/100".
- **4-B (cosmetic).** Lemma 4.3, Step 1, "this was shown in Step 2 of the preceding proof": there s runs over |s| <= rho about an inner point; here over [0,2r_*] from the end v. Add "(with v in place of y, for 2r_* <= 1/kappa_0)".
- **4-C (cosmetic).** Lemma 4.3 needs M_v >= 1 and M >= 1 for Lemmas 3.4, 3.5: true (M, M_v >= 2), but not said.
- **4-D (to be fixed, one sentence).** Lemma 4.3(b) is stated only for x on Gamma. In Lemma 7.3 the same bound is used at points x in W. See 7-B below.

### Sections 5 and 6 -- checked line by line (version main_v2.tex). No fatal error found.

What I re-derived:
- **(5.1), (5.2), (5.3).** Lemma 2.1 with d = 6 Delta/tau = (An)^{-1/b}/2: separation 6 Delta/e = 2.2 Delta; g_K <= 1/n up to distance 2d = 12 Delta/tau. log(1/delta) <= C log n + l.
- **Lemma 5.1.** Tail sum <= 2Cn(c_6/n^3)^{1/2}.
- **Lemma 5.2.** First switch: 0.95 pi <= (1-s_0) pi; 0.95*0.99^2/100 = 0.0093 >= 1/200; the costs are taken with the measure BEFORE the switch, as Lemma 2.3 requires; telescoping sum <= 3 log(1/delta); sum of ab|lambda_y| <= 5/100. The constant C does not depend on C_1.
- **Lemma 5.3.** 0.95*0.495 > 0.4; |X-v| <= r/r_1 in both cases; |E| <= 2; all j with x_j = v or x_j = y lie in E; error 2 delta_1/Delta <= 1/(50n) per node.
- **Lemma 6.1.** Sign of the Green function, bad points of dW, tail n(delta/Delta)^{1/2} log(1/delta).
- **Prop. 6.2.** Steps 1-4. The cases are exhaustive (y in V is in Case 3). Contraction 1-s_0+s_0(1-s_1) = 1-s_0 s_1. The auxiliary points z, X may lie outside K; this is allowed, since Lemmas 5.2, 5.3 are for y in Gamma and dist(z,K), dist(X,K) <= delta_1. s depends on rho_1, hence on K, not on n, m, y.
- **Section 6.4.** (iv): Jensen, A delta^b <= 1/n, integral of h_n with respect to mu_K.

**Prop. 6.3 (all regular K).** Q >= 2n: right (p = (z-a)^n, |p'(z_0)| = n (diam K)^{n-1}, radius 2d). Separation: |x_i-x_j| >= tau d e^{-nG(d)} = 2 Delta: right. log(1/delta) = 4 log n + log Q + l + C(K,Gamma), so L <= C(1+l)^2 log Q: right. nG(d) <= log Q <= L because d <= diam K <= 1. Changed Lemma 2.2: right.

*Main question: where is (1.2) used in Sections 5-6 up to Prop. 6.2?* Complete list:
1. 5.1: definition of Delta; (5.2); |zeta-x_i| >= 2 Delta; n g_K <= 1 near K.
2. 5.1: "delta_1 is smaller than any given constant" (there: A may be increased).
3. (5.3), used in Cases 2 and 3 of Step 3; Step 1 of Prop. 6.2 (m g_K <= 1 at distance delta).
4. Regularity only (not (1.2)): H_m finite, Lemma 2.3, h_m >= 0, F has no isolated points, zeta in F.
5. 6.1: "(1.2) remains true with another A": not needed for regular K.
6. Lemma 6.1, "By (2.1) and (5.2), omega(D(x_i,s)) <= C(s/Delta)^{1/2}": (2.1) is used with R = Delta, and its hypothesis needs that dW is not contained in a disc of radius Delta. In Theorem 1 this holds because A may be increased. In Prop. 6.3 we only know Delta <= (diam K)/(4n), so for small n and a small component of Gamma it can fail.

Apart from this, Lemmas 5.1, 5.2, 5.3, 6.1 use only (5.2), delta_1 <= Delta/(100n), delta = c_6 delta_1/n^3 and the smallness of delta_1. (Lemma 5.3 is right also for Delta > r_1: then there are no switches.) So the answer is NO, there is no other use. **Prop. 6.3 is correct.** Items 2 and 6 are the ones that the proof does not name; both are harmless.

Points:
- **6-A (to be fixed, two sentences).** Proof of Prop. 6.3: "condition (1.2) was used only for these facts": items 2 and 6 are missing. Add: "In addition, A was increased in Section 5.1 in order to make delta_1 small; now this follows from the choice of c_7, since Delta <= 1/2. In the proof of Lemma 6.1 we use (2.1) with R = min(Delta, r_0), where 4 r_0 is the smallest diameter of a component of Gamma. Since Delta <= 1, this gives the same bound C(s/Delta)^{1/2} with a constant that depends on Gamma (for R < s <= Delta it is trivial)." Also say that Delta <= 2d and delta <= 2d, so that n g_K <= log Q holds where (5.3), Step 1 of Prop. 6.2 and Lemma 2.2 need it.
- **6-B (cosmetic).** Same proof: "the reduction in Section 6" -> "in Section 6.1". The same proof gives also (i): |w_n(z)| >= Q^{-C} min(1,dist(z,{x_j})) ||w_n||; one could state it.
- **5-A (cosmetic).** Lemma 5.3, "min(a,b) <= (ab)^{1/2}": at an end point a = infinity; add "at an end point eps = b decreases geometrically".
- **6-C (cosmetic).** Case 3, "Then |X-v| >= delta_1": reason: |X_v-v| >= rho(X_v)/2 > rho_1 > 4 delta_1.
- **6-D (cosmetic).** Corollary 2(d): that the outer boundary of K is the union of the outer boundaries needs one line: the filled sets are pairwise disjoint, and a finite union of disjoint compact sets that do not separate the plane does not separate the plane. In (c) say "of two overlapping discs".

### Section 7 (interior nodes, Theorem 3) -- checked line by line. No fatal error found.

What I re-derived:
- **(7.1), (I1)-(I3).** Sign, largest index, concavity of dist(.,dW) on convex W, Harnack chain of length C/theta.
- **Lemma 7.1.** G_S(q^-,x) = (1/2) log(1+4h eta'/|x-q^-|^2); case t < 2c_0 rho: U <= log(|x-q^+|/t), |x-q^+|^2 = t^2+2h eta+h^2; case t >= 2c_0 rho: t >= 4h, 2h eta'/|x'-q^-|^2 <= 8h/|x'-y|, 12.8 h/t on W n D(p,t/4), pole q^- outside this disc (distance >= 5t/8), comparison with a half-disc. C_2 does not depend on M, k_0.
- **Lemma 7.2.** The five cases are exhaustive. Case 1: potential upper semicontinuous on the closure, gap not on dW. Case 2: -1+1/200 (far) and 0.99*(-1/20)+1/100 = -0.0395 (near). Case 3: 0.989 t <= b' <= 1.0101*0.8 b = 0.8081 b < 0.81 b. Case 4: ab/(rho t) <= 2. Case 5: also right if only one of a, b is > 2t, by the matching half of Lemma 4.1(b). Number of deep nodes C(1+l) log(1/delta), cost C each.
- **Lemma 7.3.** (7.5) in both cases (random test with segments: no violation); substitutes b' <= 1.01*0.8 b.
- **End of the proof.** Hyperbolic count, (7.6), sum over i.

Points:
- **7-A (to be fixed; = 3-B).** Lemma 7.1, "if c_1 is small enough": c_1 cannot be changed here, because M, k_0 of Lemma 4.2 (used in Lemma 7.2) were chosen with the old c_1. Fix as in 3-B: take the smallest c_1 from the beginning.
- **7-B (to be fixed, one sentence is missing).** Lemma 7.3, "The switches and the deep nodes without a switch cost at most CL in total; the proof is the same as for Lemma 7.2." In Lemma 7.2 the cost of a switch comes from Lemma 4.1(b), because there Psi = Phi_{a,b}. At a vertex Psi is not Phi_{a,b}, and Lemma 4.3(b) is stated only for x on Gamma. The bound is true: |x-ae_1| <= t+a and |x-be_2| <= t+b give Psi(x) <= alpha log(1+a/t) + beta log(1+b/t), and the proof of Lemma 4.1(b) uses nothing else. Add: "For x in W we have Psi(x) <= alpha log(1+a/t)+beta log(1+b/t), and the proof of Lemma 4.1(b) shows that this is at most log 4 + P(a,t)-P(a,b) if t <= b, and at most log 4 + P(t,b)-P(a,b) if t <= a. So a switch costs at most C + P(a',b')-P(a,b) + eps|lambda_v| log(1/Delta), plus s_1 log(1/Delta) at the first switch."
- **7-C (cosmetic).** Lemma 7.1 is also used at x = q^-, where Lemma 3.2 is not defined; the inequality holds by continuity. Say "x != q^-, the other case by continuity", or restrict to nodes.
- **7-D (cosmetic).** Case 5: "Then t < c_0 rho" - reason: t < max(a,b)/2 <= 0.51 c_3 rho. In Lemma 7.3 the constant q depends on theta and on omega_v.
- **7-E (remark).** Section 7 uses F = Gamma only for (1.2) with b = 1/2 and for dW in K. The proof works for every K with (1.2) whose outer boundary F lies in a finite union of polygons and polygonal arcs, if the polygons contained in F are convex. This would close the difference between Theorem 3 and the abstract (see 1-B).

### Numerical test of Lemmas 3.2 and 3.3 (decides signs and uniformity in rho)

Gamma = boundary of a lens with corners at +-1, two circular arcs, interior angle omega; outside and inside are mapped explicitly to a half-plane by power maps, so omega_q, g_Gamma and G_W are explicit. I built the measure lambda_{y,h} of Lemma 3.3 (with q^-, z_0, z_1), integrated log|x-Y| numerically and compared with the formula, for x on both arcs, 10^{-3} rho <= |x-v| <= diameter.
- omega = 0.5, pi/2, 2.6; rho = 10^{-1}, ..., 10^{-5}; h/rho = 1/40, 1/320: the density is positive, the mass is 1.000000, |integral - formula| <= 10^{-3} (quadrature error).
- smallest value of [log t + (1/2)log(1+h^2/t^2) - integral] (rho+t)/h: for omega = pi/2: 0.113, 0.042, 0.027, 0.024, 0.0236 for rho = 10^{-1}, ..., 10^{-5}. It converges to a positive limit. So (3.3) holds with a constant that is uniform in rho.
- The segment [-1,1] with y near an end point: 0.043 for rho = 10^{-4}, limit c_2 log(4/3) = 0.036; without z_0, z_1 the same quantity goes to 0 like rho^{1/2} (0.23, 0.072, 0.023, 0.007), as the text after Lemma 3.3 says. Scripts: test_lem33.py, test_lens.py, test_lem41.py, test_sec34.py, test_sec8.py in this folder.

### Section 8 (all regular sets, Theorem 4, Corollary 5) -- checked line by line. No fatal error found.

What I re-derived:
- **Parameters.** 1/(3e) = 0.1226 < 1/8; eps <= sigma/16; (2 sigma-eps)/(2 sigma+eps) >= 31/33 for (8.2); kappa_1 = log(6en/(tau d)); 1+log_2 n <= 3(1+log n).
- **(G1), (G2).** Poles, boundary values, also for x in E'.
- **Lemma 8.1.** (8.4) in all cases, also z in B_i with i < N' (maximum principle for the harmonic function U_J).
- **Lemma 8.2.** Lemma 2.3 with nodes only; the index m = 0 is allowed because w_0 = 1; the term g(y,inf) is dropped with the right sign; p_m(m) <= gamma_m/kappa_1.
- **Lemma 8.3.** Step 1: Green function of the exterior of B_N, 2/eps^2 = 2n^2/sigma^4 <= (2n/sigma)^4. Step 2: 8 kappa_1 * 4(T+1). Step 3: order of the hitting times on F_i n F_m, 2*2*2/kappa_1 = 8/kappa_1, number of classes ceil(log_2 n) <= kappa_2; 4 kappa_1(1+kappa_2) <= 8 kappa_1 kappa_2; choice of h gives 32+32 = 64.
- **(i)-(iii).** Number of blocks <= kappa_2, |I_r| <= |J|, E contains B_N; T <= C l^2 (T+1)^{1/2} + C l^3 implies T <= C l^4; the constant depends only on tau.
- **(iv).** Sign of the Laplacian, integral of log(eps/|z-x_i|) over B_i = pi eps^2/2, n eps^2 <= sigma^4 <= r^2.
- **Corollary 5.** 2d <= (An)^{-1/b}, log(en/d) <= C log n.

Numerical check on a Leja sequence of the boundary of a square (201 points, N = 50, 128, 200, 8 points y each, Green functions of the discs from linear systems): gamma_m/(kappa_1 p_m) lies in [1.24, 3.15] (claimed [1,4]); Lemma 8.2, the bound of Step 2 and the bound of Step 3 hold in every block. The signs in (8.5), (8.6) are right.

Points (all cosmetic):
- **8-A.** (iv): N = s = 0 is allowed, but (8.7) is stated for N >= 1. Add "h_0 = 0".
- **8-B.** Lemma 8.3, Step 3: "Since (E X_k)^2 <= E X_k^2, we get E X_k <= 1+8h/kappa_1": say "if E X_k > 0".
- **8-C.** Definition of I_r: say that the blocks cover [0,N), because 2^r >= N for r = floor(kappa_2), and that at most kappa_2 of them are used.
- **8-D.** Section 8.5, case |y-x_N| <= eps: D(x_N,2 sigma) lies within distance 2d of K; this is why Lemma 2.1(a) applies. Add "since 2 sigma <= 2d".

### Section 2, introduction, Section 9 (main_v2.tex)

What I re-derived: Lemma 2.1 (Cauchy on a disc of radius d inside {dist <= 2d}); (2.4); Lemma 2.2 (all three bounds, also for z within delta of a node); Lemma 2.3 (direction of the descent, g_K >= 0 has the right sign, moved mass is taken only from points with log|w_j| >= log||w_j|| - l', terms with j in E are <= 0 because diam(Q u K) <= 1); Section 2.2 (S connected; diam of the outer boundary = diam K). The statements of Theorems 1, 3, 4, Corollaries 2, 5 and Prop. 6.3 are what is proved. I did not check quotations from the literature.

Points:
- **1-A (to be fixed; a wrong statement in Section 1.4).** "Then the cost of a node x on the side of y, outside a gap about y, is at most -c ab/|x-y|^2." This is false if |x-y| is small compared with max(a,b). Example: a = 1, b = 10^{-6}, x-y = 10^{-5}: the cost is -0.105, but ab/|x-y|^2 = 10^4. Lemma 4.1(a) gives (and only this is true) -c ab/(t(t+a)) on the side of b. Replace by: "is at most -c ab/(|x-y|(|x-y|+a+b))".
- **1-B (to be fixed; abstract).** "The results extend to tau-Leja sequences; if the outer boundary is curved, their points have to lie on it." Not exact: (1) Theorem 4 and Corollary 5 have no such condition; (2) if the outer boundary is a full polygon together with, say, a Cantor set on a segment, it is not curved, but Theorem 3 does not cover it and Theorem 1 needs x_j in F. Replace by: "The results extend to tau-Leja sequences. For polynomial growth we then assume that the points lie on the outer boundary, unless this is a union of convex polygons and polygonal arcs." (Or extend Theorem 3 as in 7-E.)
- **9-A (to be fixed; Section 9.2).** "In Sections 3-7 condition (1.1) is used only for the separation (5.2) and when mass is moved to x_j or to a substitute of x_j." In Section 7 it is also used in (7.1) and (I1), to bound the number of deep nodes and the sum (7.6). Add: "and, in Section 7, for the bound (I1) of the number of interior nodes".
- **9-B (to be fixed; Section 9.1).** Last conclusion: "So two references near v and a small measure far away cannot make all costs nonpositive." The argument shows less: no measure lambda has N <= eta/|x-v| on Gamma and N <= -1 for |x-v| >= r_*, so Lemma 3.5 is false at v for large k_0. A family of measures with costs <= 0 that are o(eps) is not excluded by it. Replace by: "So there is no measure with the properties of Lemma 3.5 at v if k_0 is large." If a statement about the costs themselves is wanted, this one has a complete proof: "For every probability measure pi on Gamma, the integral of Phi^v_pi with respect to mu is 0. If the costs outside the gap were at most -c eps/|x-v| with a, b comparable to eps, they would contribute at most -c' eps to this integral, but the gap contributes only O(eps^{1/theta} log(1/eps)) = o(eps), because 1/theta > 1. So Lemma 4.3(a) is false at v for every choice of lambda."
- **2-A (cosmetic).** Section 2.2: use the capacity of F n closed D(a,r/4), not of F n closed D(a,r); otherwise the capacity could sit next to the circle |z-a| = r, where paths leave D(a,r). "Hence" is right with r/4.
- **2-B (cosmetic).** Lemma 2.3: all integrals of u_j are finite (induction: log|z-x_j| <= 0 on Q, h_m integrable, log|w_j(p)| finite). One sentence.
- **1-C (cosmetic).** Abstract: "a small fixed measure": the measure is ab lambda, and ab changes. Better "a small multiple of a fixed measure".
- **1-D (check).** Section 1.3 and Prop. 6.3 quote [AN, Theorem 1] with G from (1.3), that is, with distance 2d. If [AN] uses distance d, the quoted bound is still true, because G increases, but say "in our notation".
- **1-E (cosmetic).** Section 1.3 cites a "note added in version 3.5" of a preprint that itself refers to unpublished notes. A reader cannot check this; give a date or leave it out.
- **1-F (cosmetic).** Acknowledgments: the word "using" occurs twice in one sentence; rephrase.

## 3. Check of version 3 (main_v3.tex, only the changed places)

The diff file is complete (compared with my own diff). No broken references. All changes are correct; the additions below are half sentences for exactness, none of them concerns the validity of a proof.

**(1) Section 9.1 -- OK, one link is missing.** Checked: Tonelli applies (all logarithms are <= 0 for diam Gamma <= 1), the integral of Phi^v_pi with respect to mu is 0 for every probability measure pi on Gamma; Phi <= log(1/|x-v|); far part <= -c eps mu(|x-v| >= r_0) with c' independent of eps; near part O(eps^{1/theta} log(1/eps)), only the upper bound for the density is needed; 1/theta > 1. The measure in place of lambda_v may even depend on a and b.
- Missing link: eps is not defined in this section, and Lemma 4.3(a) speaks about the complement of J^v_{a,b}, not about |x-v| >= C eps. For a much smaller than b the two are different. Add after "with constants C, c > 0": "For a = b this follows from Lemma 4.3(a), because then eps = a/2 and J^v_{a,a} lies in D(v, 8 eps/5)."
- "In particular, the far references of Lemma 3.5 do not exist": true, but as written it needs the whole proof of Lemma 4.3. Direct proof in one line: "Also, integration of (3.8) with respect to mu gives 0 <= M(4 k_0^{-1} int |x-v|^{-1} dmu - c_1), and this integral is finite. So the far references of Lemma 3.5 do not exist at v if k_0 is large."

**(2) Proposition 6.3 -- OK.** Delta <= d/2 and Delta <= 1/2; the points where n g_K is used lie at distance <= Delta from K; R = min(Delta,c) in Lemma 6.1 loses only a factor depending on Gamma; the first two bounds of Lemma 2.2 do not use n g_K <= 1; the new lower bound for |w_n(z)| is right, and the constant factors from the scaling are absorbed because Q >= 4.
- For consistency, Section 5.1: "we may assume that delta_1 is smaller than any given constant" -> "we may assume that Delta and delta_1 are smaller than any given constant", since Lemma 6.1 uses this for Delta.

**(3) Lemma 7.3 -- OK.** The bound for Psi on W, both halves of Lemma 4.1(b), the cost of a switch (one reference or both), the first switch, and the substitutes for deep nodes (sector intersected with D(0,2t), t < r_*, constant depends on theta and omega_v) are right.

**(4) Remark 7.4 -- the statement is correct, including (iv); two additions.** Checked with F different from Gamma: g_K = g_Gamma is not needed ((7.1) uses only g_Gamma = 0 in W and dW in K); (I1)-(I3), Lemmas 7.1-7.3 use Gamma after the reduction; Steps 1-3 of Prop. 6.2 are written for F in Gamma; (7.6) is a statement inside W; (iv) uses (1.2) and nodes anywhere in K. Reduction 6.1: polygons not contained in F become polygonal arcs (their re-entrant corners are then corners of arcs, which are allowed); the remaining closed ones lie in F and are convex; so (3.1) holds and K lies in F and the interiors.
- F = Gamma was used also for (3.1). Replace the first two sentences by: "The equality F = Gamma was used in this section only for (1.2), (3.1) and dW in K. The last two hold after the reduction in Section 6.1, if F is only contained in Gamma. So the proof gives more."
- The dependence of the constant is missing. Write "the bounds (i)-(iv) of Theorem 1 hold for every tau-Leja sequence of K, with a constant C that depends only on K, on this union and on tau".

**(5) c_1 and the order of the constants -- OK.** kappa, r_*, rho_*, c_0, c_1, then M, k_0, c_3 and M_v, k_v, r_1, c_4: every constant depends only on earlier ones (c_2 lies between c_0 and c_1, c_5 depends only on the angles).
- The sentence after Lemma 3.5 should name (3.8) too: "The inequalities (3.3), (3.6) and (3.8) remain true if c_1 is decreased." Lemma 7.1 makes sense only for polygonal Gamma; write "and, in the situation of Section 7, also Lemma 7.1".

**Other changed places -- OK:** abstract, Sections 1.4, 2.2, Lemma 2.3, Lemma 3.1, text after Lemma 3.2, Lemmas 4.2, 4.3, 5.3, Case 3 of Prop. 6.2, Corollary 2(d), Lemma 7.1, Case 5 of Lemma 7.2, Section 8. Section 9.2: (7.1) is used also directly in the proof of (7.6) ("each of these contributes at most l"); "for the inequality (7.1)" would be more exact than "for the bound (I1)".
