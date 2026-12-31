Curated by Paata Ivanisvili

# Hostile audit 3 of n054_ends2_audit_version/constructor_B_ends.md (N054; Theorems F1, F2, F3), Sections 0 to 4 and 6

Started: 30 Dec 2026 20:34 PST.

**VERDICT: VALID WITH FIXES. All proofs in Sections 1 to 4 and 6 are correct; Theorems F1, F2 (c), F3 are VALID as stated; Lemma 1 and Theorem F2 (a), (b) are VALID with the hypothesis (N_e), which 0.1 states only for infinitely many ends (Issue 0; without it Lemma 1 is false, example in Step 8). Besides, one sentence is missing in 0.3 (Issue 1), two references and some wordings. Complete texts in Section 2; no proof changes.**

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 1 (balance), also if one t_j is 0, one end, infinitely many ends | VALID WITH FIXES (Issue 0: (N_e) also for finitely many ends; Issue 2: one reference) |
| Lemma 2 (AA complete, functionals bounded), Lemma 3 (conjugate function), Lemma 4 (P_n, Q_n) | VALID |
| Lemma 5: (1.1), (1.2), (1.3), (1.4), signs | VALID (also tested numerically) |
| Proposition 6: ||g_J|| <= ||K_J|| for every embedding | VALID |
| **Theorem F3** (necessity on every connected surface) | **VALID** |
| 0.3: (G_N) is a finite system of polynomial inequalities | VALID (Issue 1: the reason has to be added) |
| 3.1: limit of the solutions, bounds, additional equations, infinitely many ends | VALID |
| **Theorem F1 (a), (b)** (domains); 3.5 (V = intersection of the V_N) | **VALID** (tested numerically) |
| 4.1 (orbits over O are straight; WW, AA on O; X = O) | VALID (Issue 3: quote Lemma 0 of [1]) |
| **Theorem F2 (a)** (O connected) | **VALID** with (N_e) stated in 0.1 (Issue 0) |
| **Theorem F2 (b)** (Section 6: systems (G_N^+), 6.4, 6.5) | **VALID** with (N_e) stated in 0.1 (Issue 0) |
| 4.3, **Theorem F2 (c)** (combs, without (P)) | **VALID**, given [A2], Lemmas 14, 15, which I read but did not audit (Issues 4, 5: wording) |

*Attack list:* (1), (8) Step 2; (2), (3), (9) Step 3; (4) Step 4; (5), (7) Step 5; (6) Step 6; tests Steps 4, 7; hypotheses Step 8. *Issues:* none fatal; 0 (hypothesis), 1 to 5 and 10 (sentences, references, wording) to be fixed; 6 to 9 cosmetic. *Not checked:* Section 5 (other auditor), Section 7 except one number, [A2] beyond Section 12. *Programs:* n054_ends2_audit_hostile_3_code/ (grunsky_two_discs.py, outer_approximation.py, point_of_V2.py).

## 1. Log of the audit (appended step by step)

### Step 1. Text read; plan

md5 059e6b8f86ce2e7f75ecca06f162887e: agrees. Read: Sections 0 to 4, 6 completely (5 only for the notation). Order: Lemma 1; Lemmas 2 to 5; Proposition 6, F3; the systems (G_N) and 3.1; 3.2 to 3.4 (F1); own numerical test; 4.1, 4.2, 4.3 (F2 (a), (c)); Section 6 (F2 (b)); finite systems, elimination.
- 20:35: step 1 saved

### Step 2. Lemma 1 (balance) and Lemmas 2 to 5

| Point | My derivation | Result |
|---|---|---|
| Lemma 1, x_0 | t = 1/q_0+O(q_0): 1/(t-a) = q_0(1+aq_0+...), so a = 0 is forced if oo is no end point | correct |
| Lemma 1, x_j | 1/t = 1/t_j-(A_j/t_j^2)q+(A_j^2/t_j^3-D_j/t_j^2)q^2+...: balanced iff t_jD_j = A_j^2; affine L: D_j = 0 | correct |
| Lemma 1, t_j = 0 | then 1/t sends x_j to oo, so oo is an end point; not allowed in (C), and t_jD_j = A_j^2 fails there, since A_j is not 0. The solution, if there is one, is found by (A) with x_j as x_0 | correct; no case is lost |
| only one end | (A) and (C) are empty conditions: solutions with x_0 at oo and at 0 exist, as in [2], Theorem 5 (c) | correct |
| (N_e) for L o t | needed for [2], Theorem 5 (a), if there are infinitely many ends; holds since M is connected, [2], 5.1 | reference missing (cosmetic) |
| Lemma 2 | constants c_n converge because g_n(x_0) = 0 on V_0; a.e. convergence and L^2 convergence of the derivatives give uniform convergence near every x_j | correct |
| Lemma 3 | k conj((t_0)_phi) = u_phi+iu_psi; div k = 0 on C; v = Phi o t_0 has v_phi = Re(i(u_phi+iu_psi)) = -u_psi, v_psi = u_phi | correct |
| Lemma 4 | int Delta = -(flux of Re(sq^{-n})) = 0 for n >= 1; functional bounded modulo constants; int grad xi.grad w = -int w Delta for w = 0 near x_0; w_0 harmonic at x_0; uniqueness with logarithmic cut-off and truncation; P^s = Re s P+i Im s Q = sS+conj(s)K | correct |
| (1.4) | int_{X_e}grad x.grad u = -int_{|q|=e} x d_r u ds (the outer normal of X_e is -d_r) | correct |
| (1.1), (1.2) | u = Re P_n: -int x d_ru ds -> pi n Re g_n; u = Im Q_n, x = Im g: -> -pi n Re g_n; with ig for g: int g_phi conj(P_n,phi) -> pi n g_n, int g_phi conj(Q_n,phi) -> -pi n g_n; half difference K_n, half sum S_n | correct, signs correct |
| (1.3) | S+K = P^{(s)}, S-K = -iP^{(is)}; both have the energy pi sum n|s_n|^2e^{-2n}+o(1) on X_e: the mixed terms e^{-n}Re(s_ne^{-ina}) ne^nRe(p_ne^{ina}) cancel; |S|^2+|K|^2 = (|S+K|^2+|S-K|^2)/2 | correct |
**Lemmas 1 to 5: VALID.**
- 20:37: step 2 saved

### Step 3. Proposition 6, Theorem F3, the systems (G_N) and 3.1

| Point | My derivation | Result |
|---|---|---|
| t bounded on X_e | t maps {|q_0| < e} onto a full neighbourhood {|w| > R} of oo (up to one point sets); t is injective outside of a null set, and preimages of null sets are null sets; so |t| <= R a.e. on X_e, and along a.e. orbit by continuity. No (P), no openness needed | correct |
| g_J in AA | principal parts cancel, constant s_0 removed, g_J = O(q_0); int_{X_e}|J'(t)|^2|t_phi|^2 <= sup|J'|^2 pi R^2 | correct |
| (2.1) | orientation: a increasing means t runs clockwise; area = -pi sum_m m|c_m|^2 e^{2m} = pi sum n|s_n|^2e^{-2n}-pi sum k|a_k|^2e^{2k} | correct |
| ||g_J|| <= ||K_J|| | expand |S_phi+g_phi|^2, (1.2), (1.3), e -> 0 | correct |
| (G_N) is Cauchy-Schwarz | <g_J, sum zK_n+sum yK_{j,i}> = sum conj(z_n) pi n (a_n-[S_J]_{0,n})+sum conj(y)(J_{j,i}-del_{i0}s_0-[S_J]_{j,i}) | correct |
| which b_k enter | coefficient of q^n in t^d: largest index k = n+d-1 <= 2N-1 | correct; b_{2N} is free in (G_N), harmless |
| elimination of J, z, y | for all J, z, y: |B(J,(z,y))| <= ||K_J|| ||K_{(z,y)}|| iff ||K_J||^2+||K_{(z,y)}||^2-2Re B >= 0 for all J, z, y (scale J by r e^{ia}, (z,y) by 1/r). This is ONE Hermitian form in the vector (coefficients of J; z; y): s_n, a_n, J_{j,i} are linear in the coefficients of J, and B is linear in J, antilinear in (z,y). So (G_N) = "a Hermitian matrix of size N+N+3m_N is >= 0", entries polynomials in the unknowns and their conjugates; >= 0 iff all principal minors are >= 0 | correct: finitely many polynomial inequalities |
| bounds independent of N | J(w) = w, one test number: |b_n-[S_1]_{0,n}| <= ||K_1|| ||K_n||/(pi n), |t_j-[S_1]_{j,0}| <= ||K_1|| ||K_{j,0}||, ... | correct |
| nested, diagonal sequence | (G_N) contains (G_{N'}), N' < N, with the same first unknowns; each unknown is bounded, so all converge along a diagonal sequence; (G_{N'}) and D_j = 0, t_jD_j = A_j^2 are closed conditions on finitely many unknowns; so they hold in the limit for every N' and every j, also for infinitely many ends. In case (C) the limit could have A_j = 0, but A_j is not 0 later, since f is injective | correct |
**Proposition 6, Theorem F3, 3.1: VALID.**
- 20:39: step 3 saved

### Step 4. Section 3: Theorem F1

| Point | My derivation | Result |
|---|---|---|
| Riesz | the left side of (G_N) is an antilinear functional on the span of all K_n, K_{j,i}; it is well defined, since it is bounded by ||K_J|| ||h||; so g_J exists, ||g_J|| <= ||K_J|| | correct |
| f, J(f) = Phi_J | Phi_J has at x_0 the Laurent coefficients s_n, s_0, [S_J]_n+[g_J]_n = a_n of the formal series J(t^); for J(w) = w t^ is the convergent series of f; so J(f) = Phi_J near x_0, and on Om by the identity theorem; at x_j the coefficients 0, 1, 2 are t_j, A_j, D_j | correct |
| (3.2) | int over Om_{e'} minus int over e' < |q_0| < e: -n|s_n|^2(e^{-2n}-e'^{-2n})+k|a_k|^2(e^{2k}-e'^{2k}) is subtracted; the rest is int_{G_e}|J'|^2-||K_J||^2+||g_J||^2 | correct |
| w_0 in C, e small | f has values in C off x_0; for small e w_0 is in G_e and the points |q_0| < e go outside of G_e | correct |
| Runge | H = S^2 minus f(Om) lies in G_e (f(Om) contains the curve and its outside) and is compact; H and Delta are disjoint compact sets; f(Om) minus Delta is connected (a closed disc inside of a connected open set does not separate it) and contains oo: polynomials suffice | correct |
| counting | w in G_e minus H has a preimage, and it is not in |q_0| < e; w in Delta has two in Om_e; int over Om_e of |p(f)f'|^2 = int |p|^2 n_e dA | correct; also if |H| = 0 or H is empty (p = 1) |
| J' = p | J = int_0 p is a polynomial with J(0) = 0 of any degree; here all N are used | correct |
| (a), (b) | D_j = 0, t_jD_j = A_j^2 hold for [f]_{j,i}; A_j is not 0 by injectivity | correct |
| 3.5 | V_{N+1} in V_N, V = intersection: same proof with D_j = c_jA_j | correct |
**Theorem F1: VALID.**

**Own test (grunsky_two_discs.py): sphere without |z| < 1 and |z-2.6-0.4i| < 0.8, x_0 = oo, x_1 = 1.2+1.3i, x_2 = -1.6-0.7i.** P_n, Q_n from the boundary value problems (own code). (1.1) holds up to 1e-8 for n <= 6; in (1.3) the difference tends to 0 like e^2. rho_N = largest quotient of the two sides of (G_N) over all J, z, y (N = 1, ..., 6):
       z                                    rho_N, N=1..6:  0.1258 0.1297 0.1408 0.1436 0.1468 0.1486
       Joukowski a=0.9e^{0.4i} at disc 1    rho_N, N=1..6:  0.7649 0.8936 0.8943 0.8988 0.8991 0.9004
       P_1                                  rho_N, N=1..6:  1.0000 1.0000 1.0000 1.0000 1.0000 1.0000
       (P_1+Q_1)/2                          rho_N, N=1..6:  0.0000 0.1673 0.1772 0.2087 0.2215 0.2316
       (P_1+Q_1)/2+0.7i(P_1-Q_1)/2          rho_N, N=1..6:  0.7000 0.7000 0.7000 0.7000 0.7000 0.7000
       NOT injective: a=1.15 at disc 1      rho_N, N=1..6:  0.9527 1.1486 1.2172 1.3698 1.5032 1.6605
       NOT injective: S_1+1.1 K_1           rho_N, N=1..6:  1.1000 1.1540 1.2582 1.3257 1.4372 1.5290
       NOT injective: z+0.62/(z-c1)^2       rho_N, N=1..6:  0.6959 0.8700 0.9456 1.0697 1.1798 1.2569
Injective functions: rho_N <= 1, with equality for the slit map P_1 (full area) and the value |lam| = 0.7 for S_1+lam K_1; functions that are not injective: rho_N > 1 from some N on. So (G_N), its signs and conjugates are right.
- 20:40: step 4 saved

### Step 5. Section 4: Theorem F2 (a) and (c)

| Point | My derivation | Result |
|---|---|---|
| X = O up to null sets | Z_0(x) in O for a.e. x; F^2 is not identically 0 on any component of O, so F is not 0 a.e. on O, and Z_0(M) = {F not 0} up to null sets | correct |
| orbits over U_0 | along a.e. orbit dW/ds = +-1. If the sign changed at time s_0, then Z_0(phi_{s_0+a}x) = Z_0(phi_{s_0-a}x) for small a, so (Z_0 injective on X) phi_{s_0+a}x = phi_{s_0-a}x for all small a, which makes x a fixed point, or phi_{2s_0}x = iota x, which is excluded for a.e. x by [1], Lemma 0. It does not matter whether supp nu_0 is met. So orbits are full W-segments in U_0, and a.e. segment is covered | correct; no (P) needed; quote Lemma 0 (Issue 3) |
| WW in W^{1,2}_loc(O), AA holomorphic on O | absolutely continuous on a.e. horizontal and vertical segment with L^2 derivatives; Cauchy-Riemann weakly, Weyl; isolated zeros and poles of F^2 are removable for finite Dirichlet integral; int_X|g_phi|^2 = int_O|g'|^2 (conformal invariance) | correct |
| ends in O | the punctured disc about Z_0(x_j) does not meet supp nu_0, so it belongs to O; adding the point keeps O connected; Z_0(x_j) is a pole of F | correct |
| 4.2: J(f) = Phi_J | both sides holomorphic on O minus x_0, same Laurent series at x_0, O connected; so a.e. on X | correct |
| 4.2: (3.2), 3.4 on O | (1.2), (1.3) hold on X; int_{X_e} = int_{O_e} by (4.1); 3.4 uses only: f holomorphic, not constant, on a connected open set | correct |
| 4.2: (E1) where orbits leave O | f = S_1+g_1, and S_1 (by Lemma 4) and g_1 (in AA) are functions on X that are absolutely continuous along a.e. orbit of X, not only over O; f_psi = if_phi a.e. This is why the numbers in (G_N) must be computed in WW of the surface and not in W^{1,2}(O) | correct, the decisive point |
| 4.2: (E2), (E3) | int_X H(f)|f_phi|^2 = int_{f(O)}H <= int H, so int_M <= 2 int H; [B1], 5.4, uses (E1), (E2), connectedness, f not constant | correct |
| infinitely many ends | additional equations for every j by 3.1; (N_e) for the new embedding by [2], 5.1 | correct |
| 4.3: where (P) enters | existence of an embedding [B1]; completeness [B2], Lemma 3. The other quotations ([1], 1.3, Lemma 0, 5.2 with Remark; [2], Theorem 5 (a), 5.1; [B1], 5.4; [B2], (0.1), 1.2) use (S), connectedness, (N_e), (E1) to (E3) only; I checked this for [1], 1.2, 1.3, Lemma 0, 5.2, [B1], 5.4, [B2], 1.2 | correct |
| 4.3: completeness without (P) | on each component c_{i,j} by Poincare; c_{i,j}-c_{k,j} converges if a set of positive measure of orbits joins G_i and G_k; the components that can be reached from G_0 by finitely many such steps form an invariant set of positive measure, so all of M | correct (say "by finitely many steps", Issue 4) |
| (c) | [A2], Lemma 14: M_c connected, (S), (N_e); ends = atoms and u = oo; Lemma 15: embeddings of c = embeddings of M_c with x_0 at oo, same balance; J <= B gives the isolated end x_0, isolated atoms are isolated ends without folds near them; Lemma 1, case (A) | correct, given Lemmas 14, 15 (read, not audited) |
**Theorem F2 (a), (c): VALID.**
- 20:51: step 5 saved

### Step 6. Section 6: Theorem F2 (b)

| Point | My derivation | Result |
|---|---|---|
| poles at y_i in O | Lemma 3 with 1/(t_0-t_0(y_i)) in place of t_0; near y_i functions in WW are W^{1,2} in the coordinate (4.1); so Lemmas 2 to 5 hold for y_i, also if y_i is no end | correct |
| jets of w_i | w_i = b_{i,1}/(T-b_{i,0}): at y_i 1/q_i-b_{i,2}/b_{i,1}+..., at y_0 value 0, at y_j finite; coefficients of J(w_i) up to order N need b_{i,l} with l <= 2N+1 <= 3N | correct |
| finite system | for every i one Hermitian matrix as in Step 3; entries are polynomials in the unknowns divided by powers of b_{i,1} and b_{j,0}-b_{i,0}; multiply the principal minors by the squared moduli | correct: polynomial inequalities and conditions "not 0" |
| 6.2 necessity | w_i is an embedding with a simple pole at y_i; the constant term of w_i goes into s_0 | correct |
| 6.3 | i = 0, J(w) = w: bounds for b_{j,k}, k <= N, independent of N; for i = 0 the entries are polynomials, so (6.1) passes to the limit; all Taylor coefficients at y_j are controlled, so f has the jets T_j and J(f) = Phi_J on every component | correct |
| 6.4, |c_N| -> oo | (u_N/c_N+1)(T_i^{(N)}-b_{i,0}^{(N)}) = b_{i,1}^{(N)}/c_N -> 0 coefficientwise, u_N/c_N -> 0 (also its pole term); so T_i = b_{i,0}, f constant near y_i, against i in GAM | correct |
| 6.4, limit | (u+c)(f-b_{i,0}) = b_{i,1} near all y_j, so on O; b_{i,1} = 0 would make u+c or f-b_{i,0} zero near y_i: impossible (pole; not constant). So f is not b_{i,0} anywhere else, also on components where f is constant; w_i^{(N)} converges coefficientwise to w_i; (6.1) for y_i and Riesz give (6.2) | correct |
| 6.5, V and G | S^2 minus H is the union of the f(G), G with f not constant; each f(G) is connected, so it lies in one component; the component V of w_0 contains some f(G), and G contains some y_i, i in GAM | correct |
| 6.5, Moebius map | v = b_{i,1}/(w-b_{i,0}) sends f(y_i) to oo; w_0 is chosen different from oo and from the countably many b_{i,0}; V' contains oo and v_0 | correct |
| 6.5, Runge | S^2 minus V' and Delta are disjoint compact subsets of C, the complement V' minus Delta is connected and contains oo; H' is contained in S^2 minus V' | correct; other components of S^2 minus H' do no harm: there p is small and only |p|^2 >= 0 and n >= 1 are used |
| 6.5, area | (3.2) for the pole y_i with (6.2), (1.2), (1.3); int_X = int_O; components with f constant contribute 0; Delta lies in G_e, since w_i({|q_i| <= e}) avoids Delta; points with |q_i| < e go outside of G_e | correct |
| 6.6 | n <= 1: int_X H(f)|f_phi|^2 <= int H; (E1) as in 4.2; (E3) by [B1], 5.4; a posteriori GAM contains all i ([1], Lemma 1: f_phi not 0 a.e.); balance closed; (C): t_jD_j = A_j^2 not 0 | correct |
**Theorem F2 (b): VALID.**

*Attempts to refute.* (1) f constant on a whole component and injective elsewhere satisfies 6.5; it is excluded only by (E3), that is, by the connectedness of M: this is right, because the conditions (G_N) use the functions of WW on M, which see how the components are joined. (2) Two components mapped onto the same set: excluded by n <= 1, for which the poles at points of EVERY component where f is not constant are needed; with the pole x_0 alone (systems (G_N)) the Runge argument fails if w_0 lies in a component of S^2 minus H that does not contain oo. So the additional systems are not superfluous in the proof.
- 20:52: step 6 saved

### Step 7. Own test of 3.5: the outer approximations V_N shrink to V

outer_approximation.py: Om = {|z| > 1} with oo, x_0 = oo, one more end x_1 = 2, q_1 = z-2. V = range of f''(2)/(2f'(2)) over all univalent f with f(oo) = oo: the exact disc (centre -0.005987, radius 0.172654, elliptic integrals, [A], E1). Maximum of Re(e^{-ia}D_1/A_1) under (G_N), complex unknowns, interior point method:

| N | a = 0 | a = 90 degrees | a = 180 degrees | minus the exact values of V |
|---|---|---|---|---|
| 1 | 0.346855 | 0.263522 | 0.180189 | +1.8e-1, +9.1e-2, +1.5e-3 |
| 2 | 0.190198 | 0.179764 | 0.178665 | +2.4e-2, +7.1e-3, +2.4e-5 |
| 3 | 0.170234 | 0.173311 | 0.178640 | +3.6e-3, +6.6e-4, -3e-7 (tolerance) |
| 4 | 0.167152 | 0.172720 | 0.178639 | +4.8e-4, +6.6e-5, -1e-6 (tolerance) |
| V | 0.166667 | 0.172654 | 0.178641 | |

V_1, V_2, ... decrease to V, as Theorem F1 and 3.5 say; this is a test of the sufficiency, too.
*By-product:* in the coordinate 1/z of Section 7 (2) (c -> -2-4c) my V_1 gives -3.3874 and -1.2792 as in the text, V_2 gives -1.28534 as in the text, but for the other end -2.7608 instead of -2.6926; the point is real, with real unknowns, and (G_2) was checked again by explicit formulas (point_of_V2.py: largest squared quotient 0.99999). So the number -2.6926 is only a local optimum (Issue 9).
- 20:54: step 7 saved

### Step 8. Second reading: are all hypotheses stated?

*(N_e) for finitely many ends is missing in 0.1.* The text assumes (N_e) only "if there are infinitely many" ends. But (N_e) does not follow from a finite list of isolated ends. **Example.** F = 1+1/z on S^2, eps constant on each sheet, multiplied by a generic e^{i th}: the surface is connected, (S), (P) hold, there is exactly one end in the sense of [2], Definition 5, at z = 0, isolated, q_0 = z e^z; at z = oo F tends to 1, the flows run straight to oo, no loops close, so this is no end, and (N_e) is false. EMB has one element, t = 1/z-1 = 1/q_0+O(q_0), and (A) is an empty condition; so Lemma 1 as written says that this surface carries a solution. It does not: in the coordinate t the field is -(1/(t+1)+1/(t+1)^2), it has a double pole at t = -1 and is not the Cauchy transform of a finite measure. So Lemma 1 needs (N_e) in every case (Issue 0). In F2 (a), (b) (N_e) is contained in "an embedding Z_0 with the measure nu_0" ([2], Theorem 5), but this should be said; in F2 (c) it is [A2], Lemma 14. F1 and F3 do not need it.
*Other hypotheses.* "eps has no jumps near the ends" is stated in 0.1 and used in Lemma 1 (constant term of the field) and for the discs in 0.4: complete. (P): used only as described in 4.3. Connectedness of M: used in Lemma 2, for (E3), for (N_e) of new embeddings. Connectedness of O: used once, for J(f) = Phi_J, and in 3.4. "In plain words" promises the criterion for all surfaces; it holds for a.e. open ones (Issue 10).
- 20:56: step 8 saved

## 2. Issues, with complete texts (none fatal; no proof changes)

**Issue 0 (to be fixed: a hypothesis; 0.1).** Replace "if there are infinitely many, (N_e) of [2] is assumed" by "(N_e) of [2] is assumed, also if there are only finitely many ends [it says that nothing else goes to infinity; it does not follow from the list of the ends: for F = 1+1/z there is exactly one end, at 0, but no finite measure]". Without it Lemma 1 is false (Step 8).
**Issue 10 (to be fixed: wording; "In plain words").** Replace "So a balanced embedding exists if and only if" by "So, if the surface is open almost everywhere (0.4), a balanced embedding exists if and only if", and add at the end of the paragraph: "For all other surfaces these conditions are necessary."

**Issue 1 (to be fixed, one sentence; 0.3, elimination).** The reason why J, z, y can be eliminated is missing. After "(G_N) says that a Hermitian matrix is positive semidefinite, whose entries are polynomials in the unknowns and their conjugates;" insert: "[write the left side as |B|; as J and (z,y) can be multiplied by r e^{ia} and 1/r, (G_N) means that ||K_J||^2+||sum z_nK_n+sum y_{j,i}K_{j,i}||^2-2Re B >= 0 for all J, z, y; the numbers s_n, a_n, J_{j,i} are linear in the coefficients of J, so this is one Hermitian form in the coefficients of J, the z_n and the y_{j,i}, a matrix of order 2N+3m_N; it is >= 0 if and only if its principal minors are >= 0]". In 6.1 the same sentence applies for every i (order 2N+N'(N+1)); the principal minors are multiplied by powers of |b_{i,1}|^2 and |b_{j,0}-b_{i,0}|^2.
**Issue 2 (reference; Lemma 1).** After "the limits exist, since the ends are isolated ([2], Theorem 5)" add: "; (N_e) holds for every L o t, since M is connected ([2], 5.1)". In Section 8, [2]: add "5.1".
**Issue 3 (reference; 4.1, bracket).** Replace "and the sign is constant, because Z_0 is injective on X and orbits do not run back in themselves" by "and the sign is constant: if it changed at the time s_0, Z_0(phi_{s_0+a}x) = Z_0(phi_{s_0-a}x) for small a, and as Z_0 is injective on X, phi_{s_0+a}x = phi_{s_0-a}x for all small a, which is impossible, or phi_{2s_0}x = iota x, which is true only on a null set ([1], Lemma 0); (P) is not used". In Section 8, [1]: add "Lemma 0". This matters for 4.3, where (P) is false.
**Issue 4 (wording; 4.3).** Replace "as M is connected, this is true for all i, k. So we can take c_{i,j} = c_{0,j}" by "the components that can be reached from G_0 by finitely many such steps form an invariant set of positive measure, and M is connected; so c_{i,j}-c_{0,j} converges for every i, and we can take c_{i,j} = c_{0,j}".
**Issue 5 (notation; F2 (c), 4.3, Section 9).** J is the polynomial of 0.3 and also the function of the comb. Write "with (T), whose function J ([Co], Definition 1.1; not the polynomial J of 0.3) is bounded from above".
**Issue 6 (wording; F2 (b)).** Replace "and they contain in addition one point of every component of O" by "(G_N^+) contains in addition the points y_1, ..., y_{N'} of a sequence that has a point in every component of O".
**Issue 7 (cosmetic; 0.3).** b_{2N} does not occur in (G_N) (only b_1, ..., b_{2N-1}, see Section 2); it can be omitted from the unknowns.
**Issue 9 (one number in Section 7 (2), not in my part).** Replace "of V_2 about [-2.6926,-1.28534] (local optimization with real unknowns)" by "V_2 contains the real points -2.7608 and -1.28534, V_3 and V_4 reach to about -2.6809 and -2.6686 on the left side (local optimization)".
**Issue 8 (cosmetic; 6.5).** After "p with |p| <= del on S^2\V'" add "[H' is contained in S^2\V']".

## 3. The points that decide the validity

1. *Energy of S_J.* S+K and S-K are slit functions, each with the energy pi sum n|s_n|^2e^{-2n}+o(1) on X_e; so S alone has ||K||^2 less, and S is orthogonal to AA in the limit. Hence for injective t: pi sum n|s_n|^2e^{-2n}-||K_J||^2+||g_J||^2+o(1) = int_{t(X_e)}|J'|^2 <= int_{G_e}|J'|^2 = pi sum n|s_n|^2e^{-2n}+o(1). That is ||g_J|| <= ||K_J||, and (G_N) is this inequality tested with finitely many functionals.
2. *Back.* All (G_N) together give one function f with J(f) = S_J+s_0+g_J, ||g_J|| <= ||K_J||, for ALL polynomials J, so int|p(f)f'|^2 over X_e is <= int_{G_e}|p|^2 for all polynomials p. If one disc Delta is covered twice, p near 1 on Delta and near 0 on the omitted set H gives a contradiction. This needs that H u Delta does not separate the plane: true if f lives on one connected open set; for several components one needs a pole in the component of S^2 minus H that contains w_0, and this is what (G_N^+) provides.
3. *Surfaces.* f is a combination of functions on X that are absolutely continuous along all typical orbits, also where these leave O; so (E1) is automatic, and injectivity on O = X (up to null sets) gives (E2). The identity theorem on O is the only place where "a.e. open" is used.

## 4. Does it answer the question of the sheet? Novelty

*The question.* The sheet asks which surfaces with a sign (combs) with atoms have a balanced embedding. For surfaces that are open almost everywhere (for example if the support of one solution off its atoms with this surface has area 0) and whose ends are all isolated, Theorem F2 answers it: yes, if and only if every one of a sequence of finite systems of polynomial inequalities has a solution; the coefficients come from linear boundary value problems on the surface. This includes the positive measures with isolated atoms and compact support (F2 (c)). It is an answer by an infinite list of finite tests, not by a closed formula; it can refute in finitely many steps, but not confirm. *Not answered:* atoms that are not isolated (there no Borel criterion exists for complex measures, Theorem C2 of target -10), surfaces that are not a.e. open (only necessity, F3), combs with unbounded support.
*Novelty and credit (short search).* H. Grunsky (1939) and S. Bergman, M. Schiffer, Kernel functions and conformal mapping, Compositio Math. 8 (1951), 205-249, Section 9, have the inequalities as necessary and sufficient conditions for univalence in domains of finite connectivity; general domains are treated by J. Burbea, Grunsky inequalities and Fredholm spectrum in general domains, J. Analyse Math. 45 (1985), 1-36 (only the abstract seen). The text gives this credit correctly (Section 8) and claims no novelty for F1. I found nothing on surfaces of measures or on the use for the equations at the atoms.
- 20:53: sections 2 to 4 saved
- 20:56: proofread, finished
