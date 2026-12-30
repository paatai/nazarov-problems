Curated by Paata Ivanisvili

# N054, Theorems B', E, F (all finite positive measures: atoms, unbounded supports): hostile audit

Audited text: `n054_7B_audit_version.md` (md5 f9da7d660322b42edbf0425f57e7d20a, checked); definitions `n054_7_DEFINITIONS_V2.md` (md5 89e58fe26812211e18622084b8af9a59, checked); `targets/cauchy-transform-zero-7/constructor_A2.md`, Sections 1, 2 (my snapshot of 04:42 PT, md5 ff61f9b9b6411789c191d271bcf1a484).
Started: Wednesday 30 December 2026, 04:42 PT. Finished: Wednesday 30 December 2026, 05:03 PT.

## Verdict

| theorem | verdict | exact place |
|---|---|---|
| **Theorem B'** (B1'), Lemma 13', (B2') | **VALID** | - |
| Lemmas 0, 1', B, 2', C of text A2 (as used here) | VALID | - |
| **Theorem E** (a), (b), (d) | **VALID** | - |
| **Theorem E** (c) | **VALID WITH FIXES** | definition of P and of E(nu) for int log^+\|w\|dnu = oo; the cell must be D_{h'}, h' < h (7.1) |
| **Theorem F** (a), (b), (c), (e) | **VALID** | - |
| **Theorem F** (d) | **VALID WITH FIXES** | the proof covers only isolated atoms; the statement is true in general (7.2) |

No gap in the main line: neither fix is used anywhere else in the text. Both fixes are written out completely in Section 7. (B2') inherits from Theorem B of target -5 the quotation of item (G)(b) of the sheet, or, with the shorter ending of my audit of that theorem, Tolsa's structure theorem and item (1) of the sheet.

## 0. What I read, what I did not read
* Read: the audited text; the definitions; text A2 (Sections 1, 2 checked line by line; the rest only seen, not audited); the frozen Theorem B of target -5 and Lemmas 1, 2 of text A (from my audit of today); the sheet N054; the programs in `code_B` (re-run: same results up to rounding digits).
* Not opened: every blind file and every other report on this target, constructor_D.md, NOTE_PLAN.md.
* Own programs: `n054_7B_audit_hostile_code/`.

## 1. Truncation and existence (text Sections 1, 2): Theorem (B1')

| step | what I checked | result |
|---|---|---|
| remark (R) | separation of four different points is an open condition; density points of E_i have neighbours in E_i of positive measure; tau, tau_j preserve length, so v and tau(v) are density points for a.e. v | correct |
| Lemma 1, (C2) | J(v,.) = J_j for a.e. v in A_j from the ultrametric inequality with J = -oo on A_j x A_j | correct |
| Lemma 1, (C3) | four cases. v not in A, w in A_j: (G4) with J(w_1,w_2) = -oo and J(v,w_1) >= H(v) > -oo. A_i/A_j: (G5) and J > -oo off the squares. Same A_j: l_j keeps the cyclic order, {l,-l} are nested. Countably many atoms: countably many null sets | correct |
| Lemma 1, (C4) for v in A_j | (G5) for a.e. v_1, v_2 in A_j, then (R) for v, tau_j(v), for fixed (w_1,w_2) with J_j(w_1) > J(w_1,w_2) | correct |
| Lemma 1, (C5), (T0), classes | monotone k; for -L < u <= K {J^k >= u} = {J >= u} | correct |
| Lemma 2, Green function | V_n <= t on the boundary of D (a connected set is not thin at its closure), V_n <= t + m g_E by the maximum principle, also in bounded components of the complement of E | correct |
| Lemma 2(b) | uses only nu_n(\|z\| <= 1) >= \|C_0\|/2pi, V_n <= t + m log 8 on \|z\| <= R, and M(2) >= t_0 - 2m log 12 (Poisson kernel >= 1/3 at \|y\| <= 1): log(R/2) <= (2pi/\|C_0\|)(t - t_0 + m log 8 + 2m log 12) | correct, independent of n |
| limit, (E1)-(E3) | classes of level u in (-L_n,K_n) do not depend on n, so (E2) is linear with fixed sets; averages over parts of the class; C(t) exhausts S because J < oo a.e. | correct |
| (E5') | from V_n(Z_n(u,v)) = u and Lemma 2(a), with K = t_0 + m log 4; no moment of nu is used | correct |
| (E4') off A | tau is fixed (tau^k = tau there), the relation is linear | correct |
| (E4') at atoms | [A2] Lemma 0(b) for V_n = U'_n + k_n, k_n >= t_0 - m log 2; A_j lies in one class at every level u > -L_n; (2.2) with C' independent of n and u, for each atom separately | correct; infinitely many atoms do no harm |

**Exact test of Lemma 1** (`atoms_exact.py`, rational numbers): 1500 random general combs with atoms that are split into up to 4 intervals by other blocks, 3000 truncations with random zero points s_j and also with L, K inside the range of J: (C1)-(C5) hold in all cases. Control: with the folding l -> l + half circle instead of l -> -l 1338 of 1500 combs violate them.

## 2. The general lemmas in [A2], Sections 1, 2, as far as they are used

| lemma | what I checked | result |
|---|---|---|
| Lemma 0(a) | equilibrium measure of a curve X in {r <= \|z\| <= 2r} of diameter >= r: p >= log(r/4) everywhere; three ranges of \|w\|; the bound depends on nu only through omega(r) = nu(\|w\| > r). No log moment | correct |
| Lemma 0(b) | the same with X in {r <= \|z-x\| <= 2r}; C = m log(8(2R+8)) | correct |
| Lemma 0(c) | exponential integrability on dyadic rings (not used in text B) | correct |
| 2.1, (2.1) | curves on [H(v),b] or [a,b]; closed level curves of each class; summation over classes on {\|Z\| < R}, where Z_u is in L^2 | correct |
| Lemma 1' | dbar(G_L - Cc nu_L) = 0; both functions have means O((log R)^{1/2}/R) over discs of radius R, so the entire difference is 0. This replaces (E5); it uses only u <= m log(1+\|Z\|)+K. L -> oo: e_L -> e a.e., also on A | correct; no log moment |
| U > -oo on the lines | otherwise an unbounded curve would lie in the polar set {U = -oo} | correct |
| Lemma B | U is non-decreasing on the lines and constant (= k) on c_{u,C}; so the lines of C below u lie in the component of {U < k+1} that contains c_{u,C}, bounded by Lemma 0(a). (N) is not used | correct |
| Lemma 2' | one constant k_0 because J < oo a.e.; psi_i with an additive constant fixed on the lines, Poincare's inequality on discs that meet Z(Omega) in positive area; J = J_U also on A (closure of the line contains x_j); x_i = x_j would give J = -oo on A_i x A_j, against (G6) | correct |
| Lemma C = (0.1) | F 1_{D_u} = Cc(nu\|_{D_u} - omega_u), D_u bounded; both sides holomorphic in D_u, evaluated at x_j | correct |

No circle: Lemmas 0, 1', B do not use (N); Lemmas 2', C are used in text B only after Lemma 13'.

## 3. Every embedding (text Section 3): Lemma 13' and (B2')

| step | what I checked | result |
|---|---|---|
| (ii') | capacity argument on [max(H(v),-L),c]; a last time exists by (E5') | correct; e(v) is not x_j for a.e. v not in A |
| (3.1) | almost all lines of the window lie in the class C_{u_0+1}(v_0), on which \|Z\| <= R_0; the exceptional lines have measure o(1) in the window, which is enough for (5.6) | correct |
| Lemma 13' | case 1 of the blow-up uses (E1)-(E3), (T0), (ii'), (3.1), (iii') and nothing on tau; v_0 in A allowed | correct |
| Lemma 9 near A | v_0 a density point of S \ A; pairs with a point in A have measure o(r^2); the squeezing argument for tau needs only density 1 of D at v_0 and at tau(v_0) | correct |
| case 2, Section 6 | (3.2) instead of (6.1); U is locally bounded above; atoms near e(v_0) have total mass o(r) in the window | correct |
| last step | (S) at nu-a.e. point without mass; [G] is stated for all finite nu >= 0. (My shorter ending in the audit of Theorem B, 7.4, also works: Tolsa's theorem and item (1) hold for finite measures with atoms and any support) | correct |
| atoms | C_r(nu)(x_j) = (1/2pi) int over {\|e(v)-x_j\| > r}: the atom itself and all closer charges are excluded, exactly the principal value of the source at the point x_j | correct |

## 4. Theorem E (text Section 4)

| part | what I checked | result |
|---|---|---|
| (a) circles | mean of 1/(z-w) over \|z-x\| = r, also for w = x (gives 0: the atom does not act on itself) | VALID |
| (a) level curves, equivalence | (0.1) = Lemma C; if int \|w-x_j\|^{-1} dnu < oo, both truncations tend to c_j because D_u and the discs shrink to x_j. The restriction is *necessary*, see 6.2 | VALID |
| (b) | A_j a class of level h: Z is holomorphic and injective in q for \|q\| < e^{h/m_j}, bounded by Lemma B; c_j = -m_j b_j/a_j^2 from (0.1); inner radius: derivative of log(\|f'(y)\|(1-\|y\|^2)) at 0. For Q = D_h itself: the image of the full disc is all of D_h, because U is upper semicontinuous and tends to h+k_0 at the boundary of the image | VALID |
| (c) formula | recomputed: int log\|x-w\| deta_x = m_j(L-log r(x)), E(eta_x) = m_j^2(log r(x_j)+log r(x)-2L), sum = -m_j^2 log(r(x)/r(x_j)) | correct |
| (c) as stated | two places need words, see 7.1: P = +oo if int log^+\|w\| dnu = oo; and Q must be a cell D_{h'} with h' < h | **VALID WITH FIXES** |
| finite combs with atoms | Euler characteristic: every (0,A_j) contributes 1 (point p_j), sum over nodes i >= 1 of (1-l) is 1-n, total 2; partition at level h_1 non-crossing by (G3)-(G5); uniqueness: Z' o Phi^{-1} is holomorphic off finitely many points, bounded near them, injective, so affine by (E5') | correct |
| (d) | (4.1): F has the regular part c_j at x_j; poles of F^2 at vertices only for k = 1; (4.2): log\|1+sG\| with bounded G; Fubini with C(1+\|log\|y-w\|\|). Compact support, so all energies are finite off the diagonal | VALID |

Check of (4.1) on a new example that is not balanced (2 atoms, 6 arcs, `f2_check.py`): relative error 10^{-13} or less at random points.

## 5. Theorem F (text Section 5)

| part | what I checked | result |
|---|---|---|
| (a) | uniqueness of the embedding of a finite comb; b_j = 0 does not depend on the normalization; (T) is automatic for finite combs | VALID |
| (b) | v in an arc A_j: [v_1,v_2] n C_u = [v_1,v_2] on every level, so Z is holomorphic and injective in the slit plane G; Koebe function 4Ry/(1+y)^2; \|4Rb_j/a_j - 2\| <= 2; b_j = 0 forces Z = x_j + a_j q on G, area used up, Z_u = 0 on the other lines, against Lemma 13' | VALID (write "with (T0)") |
| (c) new comb | exact test: 1335 random finite combs with split atoms, three twigs in each atom, different L_j: (G1)-(G5) always hold; control violated always | correct |
| Lemma 3(i) | quasiconformal comparison with dilatation -> 1, normalized at oo | correct |
| Lemma 3(ii) | Step 1: normal family, limit injective, so Z; Step 2: area of the ring >= 0 bounds the negative Laurent coefficients, sum k\|e_k\|^2 <= C; Step 3: W is a common coordinate off the three points, limit is injective on C minus 3 points and y + O(1/y), so y; Step 4: forces | correct |
| (c) conclusion | limit map affine and injective in (t_{j0},t_{j1}), Brouwer on a small ball | VALID; confirmed numerically, see 6.4 |
| (d) formula | correct, but the proof uses the expansion in q, so it covers only isolated atoms; the statement has no such restriction | **VALID WITH FIXES**, see 7.2 |
| (e) | levels t_0 < -L < t_1 in [B], Lemma 6; C_j' is a class of the lowest level; -oo in place of the lowest value inside one class keeps (G2)-(G6). Exact test of the whole construction: 684 runs, 1706 atoms, no violation, no two atoms in one class; the share of S where the atoms differ goes down with d and the grid (mean 0.139 -> 0.057) | VALID |

## 6. The five points of special attention

**6.1 Solution at an atom.** Source: C_eps(nu)(z) = int_{|z-xi|>eps} dnu(xi)/(z-xi), and C(nu)(z) = lim must exist and be 0 at |nu|-a.e. z, so at *every* atom. At x_j the atom and all charges closer than eps are left out. In the comb this is int_{|e(v)-x_j|>r} dv/(x_j-e(v)) -> 0, the definition of "balanced", because the x_j are different (Lemma 2') and e(v) is not x_j for a.e. v not in A (ii'). So (B2') has the notion of the source, including existence of the limit.
**6.2 Divergent integral.** "Balanced" is defined with discs and is the principal value also if int |w-x_j|^{-1}dnu = oo. Theorem E(a) claims the equivalence with (0.1) only for a convergent integral, and this restriction is necessary. *Example* (`divergent.py`): nu = delta_0 + sum_k 0.2*2^{-k} sigma_k, sigma_k on |w| = 2^{-k} with density (1+(1/2)cos 2t+(1/2)cos 3t)/2pi. Every truncation over |w| > r is 0, but int_{C\D_u}dnu(w)/(-w) reaches 0.054 on every circle, on intervals of levels u, for u -> -oo. (nu is used only at the atom 0; it need not be a solution elsewhere.) For the levels between two circles the integral is 0, so the bad levels have a share that tends to 0, like the exceptional set T in item (G)(c) of the sheet; but the limit along a.e. level fails. So balance must not be defined by level curves; the text does not do this.
**6.3 J = -oo, infinitely many atoms.** All statements on atoms are for one j or for pairs (i,j), so countable unions of null sets. (E4') at A_j has a bound that depends on j only through t with A_j in C(t). Atoms that accumulate at a point e(v_0), v_0 not in A, carry mass o(r) in the window, since v_0 is a density point of S\A. Atoms that accumulate at x_j may make the integral in 6.2 diverge; then only the principal value is used.
**6.4 Theorem F(c), (e).** Beyond the exact tests I solved the full problem for an example (`twigs.py`, `balance_twigs.py`: a holomorphic system of 15 equations; residual 10^{-14}). Two atoms m = 1, 0.6: c_j' tends to c_j-(1/a_j)sum t e^{-is} with an error O(g log(1/g)). For g = 0.02, 0.01, 0.005 Newton's method finds twig masses with c_1' = c_2' = 0 up to 10^{-12}, close to t^0 (all t > 0); the forces computed from the charges and the residues of F^2 at the atoms are 0 to the same accuracy.
**6.5 Growth at infinity.** (E5') comes from V_n(Z_n) = u and U <= m log(1+|z|); Lemmas 0, 1', B, 2' use only that nu is finite. No log moment is used in Theorem B', E(a), (b), and E(d), F concern finite combs with compact support or local statements. *The only silent use* is Theorem E(c), see 7.1.

## 7. Fixes (complete text)

**7.1 (to be fixed) Theorem E(c): log moment, and which cell.**
*Problem 1.* P = int log|.-w|dbeta(w) is +oo everywhere if int log^+|w|dnu(w) = oo, and E(nu), E(nu_T) are then not defined. The general combs of this text allow such nu. *Problem 2.* The theorem speaks of the cell Q = D_h, but the proof needs that the boundary of Q is an analytic curve without charge near it, that is, Q = D_{h'} with h' < h.
*Statement.* "(c) Let h' < h and let Q = D_{h'} be the component of {U < h'+k_0} that contains x_j. ... For rho > 0 let nu^rho be the restriction of nu to B(0,rho). For all large rho with nu(|w| = rho) = 0 we have E(nu_T^rho)-E(nu^rho) = -m_j^2 log(r(x,Q)/r(x_j,Q)). If int log^+|w|dnu < oo and E(beta) > -oo, this is E(nu_T)-E(nu). In general we take it as the definition of the change of the reduced energy."
*Proof.* "Replace beta by its restriction beta^rho to B(0,rho), with rho so large that cl Q lies in B(0,rho), and P by P_rho(z) = int log|z-w|dbeta^rho(w); it is finite and harmonic near cl Q. The self-energy of beta^rho occurs in both energies and is left out [also if it is -oo]. The computation in the text holds word by word for P_rho, and its result does not contain P_rho."
[Equivalently: use P(z) = int(log|z-w|-log^+|w|)dbeta(w). An additive constant in P cancels in D(x), since the two atoms have the same mass and eta_x has the total charge 0.]

**7.2 (to be fixed) Theorem F(d): the proof covers only isolated atoms.** Either add "for an isolated atom", or replace the proof by the following, which holds for every atom with int_{w not x_j}dnu(w)/|w-x_j| < oo.
"By (E3) f is injective near x_j, so f'(x_j) is not 0, and x_j' = f(x_j). For small u let C_u be the class of level u that contains A_j and D_u, D_u' the domains of Lemma C for Z and Z', D_u inside the domain of f. For v not in C_u e'(v) lies outside of the open set D_u', which contains x_j'; so |e'(v)-x_j'| >= c > 0. For v in C_u \ A_j e'(v) = f(e(v)) and |e'(v)-x_j'| >= c|e(v)-x_j|. So the integral for nu' is finite, too, and by Theorem E(a) c_j' = lim (1/2pi) int_{C_u} dv/(f(Z(u,v))-f(x_j)) for u -> -oo. Now 1/(f(z)-f(x_j)) = 1/(f'(x_j)(z-x_j)) - f''(x_j)/(2f'(x_j)^2) + O(|z-x_j|), Z(u,v) -> x_j uniformly on C_u, and |C_u| -> |A_j| = 2pi m_j. So c_j' = c_j/f'(x_j) - m_j f''(x_j)/(2f'(x_j)^2)." QED

**7.3 (cosmetic).**
* F(b): "no embedding" needs (T0) (Lemma 13' and 3.1(i') are used). In the consequence after F(d) write "a comb *with (T)* that has finitely many ... atoms".
* E(a)-(c) need only (T0), not (T).
* E(b), for Q = D_h (level h itself) add: "If f(y_n) -> z, |y_n| -> 1, then U(f(y_n)) -> h+k_0, so U(z) >= h+k_0, since U is upper semicontinuous. So the image of the disc {|q| < e^{h/m_j}} is relatively closed in D_h, and it is D_h."
* F(c): if J has no finite value, then S = A_1 and nu is one point mass; it is balanced, and nothing is to be done (h_1 does not exist).
* Section 4, uniqueness for finite combs: for "Z' is bounded on {u < c}" quote [A2], Lemma B, with c above the highest value of J.
* Credit for finite combs: for quadratic differentials with double poles and a given measured foliation compare Strebel and Gupta-Wolf ("Meromorphic quadratic differentials with complex residues and spiralling foliations"); that equilibrium of charges means double poles of F^2 without simple part is standard (for example Loutsenko 2003); stationary point vortices together with bounded sheets: O'Neil 2018 (sheet, reference ON18b).

## 8. What this gives, novelty, what was not checked

**For the question of the sheet.** N054 asks for all finite measures with C(nu) = 0 nu-a.e. Theorem B' extends the existence half of the description to *all finite positive* measures: every general comb with (T) has embeddings, each of them gives a measure with C(nu) = 0 at all points without mass, and it is a solution exactly if it is balanced at every atom. Balance is again the equation C(nu)(x_j) = 0, so at the atoms this is a reformulation and not a criterion that can be read off the comb; Theorem F(a), (b), (c), (e) say precisely how far the comb decides it (for finite combs by the numbers b_j; never for an isolated atom with one gap; and not in a limit). Not covered: complex measures; which embedding of an infinite comb is balanced; uniqueness of the embedding.

**Novelty and credit** (short search, 30 December 2026). No earlier statement of B', E(c) or F was found. Related: quadratic differentials with double poles and a given foliation (Strebel; Gupta-Wolf); equilibrium of charges as "double poles without simple part" (for example Loutsenko 2003); critical measures (Martinez-Finkelshtein, Rakhmanov); stationary point vortices with bounded sheets (O'Neil 2018); conformal centre (Haegi 1951).

**Not checked.** Text A2 beyond Section 2 (Theorem A'); constructor_D.md (the correspondence); numerical values of constants. Sections 2, 3 of the text were not tested numerically, only read.
