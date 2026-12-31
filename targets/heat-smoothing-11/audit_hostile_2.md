Curated by Paata Ivanisvili

# N213, negative results: report of hostile auditor 2

Targets in n213_negative_audit_version/: P4_duality_and_trees.md (md5 2058ad401a73b85d066fdbfd4e6ebadb), NOTES_Z7_chains.md, Section 1 (md5 d1e5ffda57a3330aaeace2ef41bd0a52), FINITE_LEVELS.md (md5 0777ef4933482fea289b128e9407ae19). Work: 31 December 2026, 00:03 PST to the time at the end of the log. The report hostile_1 was not opened. Programs: n213_negative_audit_hostile_2_code/.

## 0. Verdicts

**No fatal error and no gap in a proof. Twelve statements: ten VALID, two VALID WITH FIXES.** Four passages of the text need a correction (I1 to I4 below); none of them changes a theorem.

| Statement | Verdict |
|---|---|
| P4, Theorem 1 (duality) | VALID |
| P4, Versions (i), (ii), (iii) | VALID (as statements "field implies inequality"; I5) |
| P4, Theorem 2 (no constant for all reversible chains) | VALID WITH FIXES (I1: last paragraph and the words "birth and death"; I2: Remarks (a), (d)) |
| P4, Theorem 3 (weights which are sums of squares) | VALID |
| P4, Corollary to Theorem 3 | VALID WITH FIXES (I3: constant in the case kappa = 1). Its hypothesis (V) is said to be false; the deduction in NOTES_T6, Section 6 is correct, but it uses a file that is not in the folder |
| P4, Theorem 4 (smooth coordinate laws) | VALID (it uses Theorem 1.1 of paper/heat-smoothing-gauss-space; quotation and rate 2/p correct) |
| Z7, transfer theorem (from q = p' to p) | VALID |
| Z7, Consequence | VALID; the quotation of arXiv:2612.36345 is correct (Theorem 1.1 there; preprint, not refereed) |
| Z7, Converse | VALID |
| FL, Theorem F (a), (b): c = c_p/L for every chain | VALID (the constant can be improved at no cost, I6) |
| FL, Lemma 1 | VALID |
| FL, Theorem 2 (two levels, p = 4, constant .32) | VALID (exact minimum of the printed polynomial: .321181 at t = -.6227) |

## 1. Table: step - what I checked - result

**P4, Theorem 1**

| Step | What I checked | Result |
|---|---|---|
| (F) implies (U) | summation by parts for each i; the chain need not be irreducible, E need not be normalised | correct |
| Step 1 | generator applied to z_i: 2(lam_i-r)/2 z_i + r(z_i - mean) = lam_i z_i, the mean over A^L is 0 because A = -A; all weights between different points are positive | correct |
| Step 2, zero masses | J is linear; (w+eps w°, pi+eps pi°) lies in the cone and has positive masses, so J >= 0 there; eps -> 0 | correct |
| Step 2, Farkas | finitely many linear equations, nonnegative variables; coefficient of the pair {z,z'}: Phi - <z-z', g(z)-g(z')>; coefficient of pi_z: <Lam z, g(z)> - c d abs(s)^p | correct |
| Step 3, ray | all terms of two sums with positive weights vanish; h_0(z)_j = -<z,h_0(a e_j)>/a is linear, K antisymmetric (take z = a e_i, z' = a e_j); z and -z separate h(0) from Kz; z = a(e_i+e_j) gives (lam_i-lam_j)K_ij = 0 | correct; it uses that the lam_i are different and positive |
| Step 4 | the Z_k are nested, inverse limit of nonempty compact sets; the point z_0 is an interior point of the cube, so max_j <z-v_j,e> >= delta for z near z_0; cluster values keep (1'), (2') also for two new points | correct |
| Step 5 | bounds hold for all solutions at once (restriction to Z_k, then Step 4), conditions are closed and each uses two points: compact in the product topology; the maps are continuous there, affine, commute, preserve (1') and (2') with exactly the powers t^{-p} | correct |
| numerically | two separate linear programmes (fields; chains) on grids up to 11 x 11, five ratios lam_2/lam_1 | equal to 5 digits |

**P4, Theorems 2, 3, 4**

| Step | What I checked | Result |
|---|---|---|
| T2, chain | kappa(y) at y = 1, 1 < y < M, y = M, y > M, y = R; N = h^{-1}Sh is symmetric in L2(h^2); eigenvalues alpha - 2cos theta_j; on T they are >= alpha+1 = 2cosh(b/2)+1 > 3 | correct |
| T2, function | hg = e^{ay}G, also at y = 1, Y_0, Y_0+1; alpha - 2cosh a <= b^2/3; second part <= 20.1/Y_0 (text 33/Y_0) | correct; numerically the norm of Ng is <= .26 b^2 times the norm of g for 8 values of b, 7 of p |
| T2, Claim | exponent (2-p')/(2p') = 1/2-1/p; bound of phi on all integers by oddness and period 2(R+1); dominated convergence; transform of phi analytic in a strip and 0 on an arc, so phi = 0 | correct |
| T2, Conclusion | Hahn-Banach; 5/8, 9/8, 4 log(9/5) = 2.351 <= 2.4 | correct |
| T2, No killing | matrix entries kappa(y) sqrt(pi(y)/Pi) -> 0 and Sum kappa pi/Pi -> 0; energy and mass of the extra state are O(Pi^{1-p/2}) | correct, wording see I1 |
| T2, "Hence" | with d = 3 the left side of (U) is <= 3b^2(1+Cp^2/(4(p-1))) | correct |
| T3 | R_i f lies in T_{d-r}; identity for one k, symmetrisation, N = Sum of (1-sigma_k)/2 | correct; 3,000 random cases, n = 5 |
| Corollary | Hoelder exponents (p-2)/p+1/p+1/p; (d-A kappa)delta <= kappa+B kappa; resolvent bound 2/(cd) in the disc and numerical range outside | correct for kappa > 1; kappa = 1: I3 |
| T4 | Hermite degree of the products of psi(g_i) is >= size of S; sgn(g_i)eta_i is a uniform sign independent of abs(g_i), so the randomised point has the law of psi_t(g); its conditional mean is e^{-Ct}psi(g) | correct |
| T4, criterion | d/dt(e^{Ct}e^{-tN}psi) = e^{Ct}e^{-tN}(C-N)psi, and e^{-tN} keeps odd functions which are >= 0 on (0,oo); psi in C^{1,1} has no singular part in psi'' | correct |
| T4, psi = sgn | averaging over abs(g_i): factor (2/pi)arcsin e^{-t} = e^{-s}, so 2t >= 1.2 s^2 for s <= 1 | correct with c = 1.2 |

**Z7, Section 1**

| Step | What I checked | Result |
|---|---|---|
| least majorant h | admissible set closed, stable under minimum, contains large constants (a > 0); h > 0 by irreducibility | correct |
| 0 <= (N+a)h <= ((N+a)phi)_+ | where h > phi one can lower h at one point, so (N+a)h = 0; where h = phi, h >= phi elsewhere gives (N+a)h <= (N+a)phi | correct |
| E h <= (1+q)E abs(u)^q | E(N+a)h = a E h; N phi <= q u_q Nu; Hoelder | correct |
| new chain | rates w h(x)h(y), measure h^2 pi, killing (N+a)h/h; on odd functions a jump (x,s) -> (x,-s) with rate k/2 gives k; eigenfunctions u_lam/h, levels lam+a | correct; the new chain is irreducible, because E(N+a)h > 0 |
| lower bound of the mass | p+q(2-p) = q; Jensen for theta^{2-p} (convex); points with u = 0 contribute 0 | correct |
| upper bound of the energy | h^{2-p} <= abs(u)^{q(2-p)}, p-1+q(2-p) = q-1 | correct |
| Consequence | every q in (1,2) is covered by Theorem 1.1 of the preprint, with real d-tails | correct |
| Converse | q+p(2-q) = p; q-1+p(2-q) = p-1; Hoelder with q, p; 0 < q(2-q) < 1 | correct |
| numerically | 3,000 random chains, both directions, 6,000 majorants | largest quotient left/right .74 and .80 |

**FL**

| Step | What I checked | Result |
|---|---|---|
| F(a) | divided differences of X^m are complete homogeneous polynomials with C(m,j) terms, nodes in (0,1]; Newton products have coefficient sum <= 2^j; Sum_{j<L}2^jC(5L,j) <= 2^{L-1}(5e)^L; factor (1/(2e))(10e^{-3})^L <= .0916 | correct, also for 1 <= p <= oo and for equal nodes |
| F(b) | constant 2^{p-2} (opposite signs), Stroock-Varopoulos constant 4(p-1)/p^2, 2^{-p}2^{1-p}/5 | correct |
| Lemma 1 | angle arccos(1-2/p), tan = 2sqrt(p-1)/(p-2); p = 4: 1+cos(2psi+pi/3) = 2cos^2(psi+pi/6) | correct |
| Theorem 2 | Q_0, Q_1 for general r; double root of {...} for x = (1+sqrt3)/4; y = (6-sqrt3)/8; five coefficients with 40 digits; the case t >= -.4 and the convexity argument for t < 0 | correct |
| Remark (b) | best single W for r = 1, 1.05, 1.2, 1.5, 2, 3, 10 | all seven printed numbers confirmed |

## 2. Issues and exact text of fixes

No fatal issue.

**I1 (to be fixed). P4, Theorem 2: "birth and death" and the last paragraph.** Only the chain with killing is a birth and death chain. In the final chain the extra state is joined to y = 1 and to every y >= M. Also the projection "on [3-o(1),oo)" is not the right one (E_low can have eigenvalues in [3, alpha+1); this happens for b = 1, M = 14, R = 28), and "Multiply N by 1+o(1)" is not needed.
Statement, replace "a finite reversible (birth and death) chain" by: "a finite reversible chain (a birth and death chain with one additional state)".
Last paragraph, replace by:
> **No killing.** Add a state ∂ with mass Π and w(y,∂) = κ(y)π(y). In the coordinates π^{1/2}u the matrix of the new N is S on X; the other entries are −κ(y)(π(y)/Π)^{1/2} and Σκ(y)π(y)/Π. So it tends to S ⊕ 0 as Π → ∞. The eigenvalues that belong to T are ≥ α−2cos θ* = 2cosh(b/2)+1 > 3 and are separated from all other eigenvalues of S ⊕ 0. Let f_Π be the image of (f,0) under the spectral projection of the new N for the eigenvalues near them; these are > 3 for large Π. Then f_Π → f on X, Π^{1/2}f_Π(∂) → 0 and Π^{1/2}(Nf_Π)(∂) → 0. Hence the contributions of ∂ to E|f_Π|^p and to E(f_Π)_pNf_Π are O(Π^{1−p/2}) → 0, and the quotient tends to its value for f in the chain with killing, which is ≤ 2.4b². So it is ≤ 3b² for large Π. ∎

If a birth and death chain is wanted: NOTES_T6, Section 1 has one without killing (reflection at both ends).

**I2 (to be fixed). P4, Remarks (a) and (d) after Theorem 2.** (a) The printed numbers are not minima: I find .724, .621, .530, .447, .373 for M = 10, 20, 40, 80, 160 (text .728, .629, .533, .449, .373). More important: "k/d ~ 1/log²M" is false for the binary tree when M → oo. There b = log 2 is fixed and the quotient has a positive lower bound: Theorem 1.2 of Heilman, Mossel and Oleszkiewicz holds for every reversible chain, so for p = 4 and mean 0 one has E f³Nf ≥ .6·(gap)·E f⁴, and k/d ≥ .6(√2−1)²/(√2+1)² = .0177 for every M. By NOTES_T6, Section 1, the upper limit is at most (3−2^{1/4}−2^{3/4})/(3+2√2) = .0221.
Replace the end of (a), from "(d/k)^{1/2}", by:
> In this range (d/k)^{1/2} grows by about .12 per doubling. For a fixed b the quotient does not tend to 0 (binary tree, p = 4: it stays ≥ .017). One has to let b → 0 together with M → ∞; this gives k/d ≤ C_p/log²L (NO_FIELD_AND_SPEEDS.md). So c(L) is not small for small L, and tests with 2 or 3 levels cannot see the effect.

(d) "explicit constants": M is not explicit, it comes from a compactness argument. Replace "(finite chain, explicit constants)" by "(finite chain; all constants explicit except M, which comes from compactness)". Size of M: see D2.

**I3 (to be fixed). P4, Corollary to Theorem 3, constant.** For kappa = max(1, norm of Nf / norm of f) = 1 the argument gives only d ≤ (Aδ+1+B)/δ, not the inequality. Replace "c = δ/(Aδ+1+B)" by:
> c = c_1δ/(Aδ+1+B), c_1 = (2p−2)/(p²−2p+2) ≤ 1. (If κ > 1, then ‖Nf‖_p/‖f‖_p = κ ≥ dδ/(Aδ+1+B). If κ = 1, then dδ/(Aδ+1+B) ≤ 1, and ‖Nf‖_p ≥ c_1‖f‖_p by the case d = 1 of Heilman, Mossel and Oleszkiewicz.)

(The corollary is empty if (V) is false; the correction is needed only if the corollary stays in the text.)

**I4 (to be fixed, references). P4, "Hypothesis (V) is FALSE" and "Theorem M3".** I checked the deduction in NOTES_T6, Section 6: smoothing step, energy bounds of h_1, tensor power, replacement of the factors one after the other with the error (1/2)eps Sum_k(3/2)^{k-1} <= eps(3/2)^m, order of the choices m, eps, J. It is correct. But it starts from a function U constructed in Section 7 of NEGATIVE2_constructor_A.md, and this file is not in the folder; Theorem M3 is not there either. So these two sentences are not audited. Add both sources to the folder, or write "according to ... (not proved here)".

**I5 (cosmetic). P4, Versions.** (i) to (iii) claim only the direction from the field to the inequality. This is correct. The word "Versions" suggests an equivalence; add: "In (i) and (ii) only (F) ⇒ (U) is claimed."

**I6 (optional improvement). FL, Theorem F (b).** The factor in (a) is at most (1/(2e))·10e^{−3} < .0916 for every L, not only < ½. With ‖f−P_tf‖_p ≥ .908‖f‖_p at t = 5L/d the same proof gives
> c_p = (8(p−1)/(5p²))·(.454)^p instead of (8(p−1)/(5p²))·(.25)^p.

**I7 (optional). P4, Theorem 4.** Explicit example: ψ(g) = sin(πg/(2w)) for |g| ≤ w, ψ = sgn outside. Then −ψ''+gψ' ≤ (π²/(4w²)+1)ψ for g > 0 (x cos x ≤ sin x), so C = π²/(4w²)+1. In the last line of the example one can take c = 1.2.

**I8 (cosmetic). Z7, "Meaning".** (1) "the spectrum [is] not destroyed": the levels are shifted from lam to lam+a. (2) "the exponents p and p' are equivalent" is correct, but needs one more step, because the theorem starts from a small norm quotient and ends with a small energy quotient. Text:
> For an exponent r let A_r and K_r be the infima of ‖Nf‖_r/(d‖f‖_r) and of E f_rNf/(dE|f|^r). Then K_r ≤ A_r (Hölder), K_p ≤ 2(1+q)^{p−2}A_q and K_q ≤ 2(1+p)^{2−q}A_p. If A_r > 0, then ‖P_t‖ ≤ ½ on Spec[d,∞) for t = C/(A_rd) (N is sectorial on L^r), and the low energy lemma gives K_r > 0. More exactly K_r ≥ c_rA_r. So A_p, K_p, A_q, K_q are comparable with constants that depend only on p. The transfer keeps the number of levels. So the same is true for functions f with at most L levels (on all chains): K_p(L) and K_q(L) are comparable, uniformly in L.

(3) For r < 2 the low energy lemma reads ‖f−P_tf‖_r^r ≤ C_r(t E f_rNf)^{r/2}(E|f|^r)^{1−r/2}.

## 3. Deciding points (own derivation)

**D1. Farkas and compactness.** The cone {(w,π) ≥ 0 with (E)} is polyhedral. So Farkas' lemma needs no interior point, and the multipliers exist although J ≥ 0 is known at first only for π > 0; the closure argument with ε(w°,π°) is exact, because (E) is linear and holds for (w°,π°) with the SAME numbers λ_i. Sign check: (E) at z multiplied by g(z), summed over z, gives ½Σw_{zz'}⟨z−z',g(z)−g(z')⟩−Σπ_z⟨Λz,g(z)⟩, so J minus this has the coefficients Φ−⟨z−z',g(z)−g(z')⟩ (per pair) and ⟨Λz,g(z)⟩−cd|s(z)|^p (per point). In Step 3 a ray would need h(0) = 0 and K = 0. It is essential that the levels are different: for λ_i = λ_j rotations K are invisible. In Step 5 one needs bounds for ALL solutions at one time; they hold, because the restriction of any solution to Z_k lies in the compact set of Step 3 and C_0, δ in Step 4 depend only on its bounds at the 2^L vertices.

**D2. Theorem 2 of P4.** (i) π^{1/p}Ng = e^{−ay}S(e^{ay}G) = αG−e^aG(y+1)−e^{−a}G(y−1), because e^{by/p}e^{−by/2} = e^{−ay}. (ii) The claim is a uniqueness statement: a function φ on ℤ with |φ(y)| ≤ e^{−a|y|} has an analytic transform, so it cannot vanish on an arc. The high frequencies of T are used only through the empty arc θ* < |θ| ≤ π. (iii) *Size of M [heuristic, two constants theorem].* For finite M the transform is O(1/a) in |Im θ| < a and O(e^{−aM}) on the arc. The harmonic measure of the arc in the strip, seen from θ = 0, is about e^{−π(2π/3)/(2a)}. So this proof needs log M ≈ π²/(3a), a = b(½−1/p): for p = 4, b = 1 about 10⁶ levels. My computation agrees: for b = 1, Y_0 = 10 the distance from g to T is .9999 of the norm for M = 12, …, 96. With the threshold angle π/4 instead of 2π/3 (b = 2) it is .60, .23, .038, .0017 for M = 12, 24, 48, 96. This is also the source of the law k/d ~ 1/log²L. (iv) Large mass: see I1; the quotient is constant to 6 digits from Π = 10⁴h(M)² on.

**D3. Transfer theorem.** With h = θ|u|^q, θ ≥ 1, p+q = pq:
 E_{h²π}f_pN^f = E u_ph^{2−p}(N+a)u ≤ E|u|^{q−1}|(N+a)u| ≤ 2aE|u|^q,
 E_{h²π}|f|^p = E|u|^qθ^{2−p} ≥ (1+q)^{2−p}E|u|^q.
The only delicate point is E h ≤ (1+q)E|u|^q. It uses three facts: (N+a)h vanishes off the contact set, it is ≤ (N+a)φ on it, and E N(·) = 0. The killing cannot vanish identically, since E(N+a)h = aE h > 0; so the chain on X×{1,−1} is irreducible. The function f is odd in s, hence E f = 0, as it must be.

**D4. Theorem 4 of P4.** Write g_i = σ_i|g_i|. The random point is ψ_t(|g_i|)σ_iη_i. Given |g|, σ_iη_i is a uniform sign for every law of η_i that depends only on |g_i|. So the point has exactly the law of ψ_t(g), and its mean given g is m_iψ_t(g_i) = e^{−Ct}ψ(g_i). The hypothesis is used only for 0 ≤ m_i ≤ 1. Multilinearity gives E[f(point) | g] = f(e^{−Ct}ψ(g)); Jensen gives the contraction.

**D5. FL.** (a) e^{L−1−5L}·2^{L−1}(5e)^L = (2e)^{−1}(10e^{−3})^L; b_k = e^kP_{k/d}f gives the factor e^{L−1}. (b) (.5)^p ≤ 2^{p−1}(5L/d)(p²/(4(p−1)))·k. Two levels: for t ≥ −.4 the last three terms are ≥ 0, so q ≥ .6y = .3201; for t < 0, F(u) = q(−u) is convex, F(.62) = .321187, F'(.62) = −.0046, F'(.65) = +.047.

## 4. Numerical tests (1 core; programs in n213_negative_audit_hostile_2_code/)

| Program | Test | Result |
|---|---|---|
| lp_dual.py | P4 Theorem 1 on grids: largest c for fields and smallest quotient for chains, computed separately | equal; decreasing when the grid is refined |
| thm2_steps.py | norm of Ng for the printed g; limit of large mass; limit for the binary tree | <= .26 b^2 times the norm of g; quotient converges; .0221 |
| eta.py, eta2.py | distance from g to T in L^4 (600 bits) | decreases with M, see D2 |
| tree_check.py, tree_big.py | table in P4 Remark (a), M = 10 to 160 | .724, .621, .530, .447, .373 |
| thm4_thm3.py | hypothesis and conclusion of Theorem 4 (w = .3, 1, 2; n = 3); Theorem 3 (n = 5) | no violation |
| transfer.py, transfer_mild.py | transfer theorem and converse, least majorant, new chain built explicitly | 0 violations; E h/((1+r)E phi) <= .87 |
| finite_levels.py | Theorem F, low energy lemma, Lemma 1, field and polynomial of Theorem 2 | 0 violations in 4,000 cases; field value >= .342 at random points |
| oneW_check.py | FL Remark (b) | seven values confirmed |
| jordan_sdp.py | FL Remark (c), semidefinite programme for all cubic fields | .3906, .3632, .3109, .2947, .2708, .2605, .2451 for L = 2 to 8: confirmed (text for L = 7: .261). The programme is badly scaled: divide the k-th variable by .6^k |

Not checked: P4 Remark (b) (heuristic), the number for M = 320 in P4 Remark (a), the value for r = oo in FL Remark (b).

## 5. Meaning for the sheet, credit

**Does it answer the question of N213? No.** The question is about the cube and p > 2. The texts show what a proof cannot do: no argument that uses only reversibility, positivity and the levels of f can give the linear rate for any p > 2, with or without the extra term C E|f|^{p/2}N|f|^{p/2}. By Theorem 1 this is the same as: there is no universal family of fields g with c independent of L. The positive results are the rate c_pd/L for functions with L levels (on the cube useful only for few levels) and the full rate for the smoothed laws of Theorem 4, with a constant that tends to 0 like w²/p.
The texts say this correctly. I found no sentence that claims a counterexample on the cube for p > 2.
NO_FIELD_AND_SPEEDS.md (not my target) states c(L) ≥ c_p(L log(eL))^{−(1−2/p)}. This is better than c_p/L in the order of L. Then the value of Theorem F is its short proof, the explicit constant and part (a) for all 1 ≤ p ≤ ∞.

**Credit (short search, 31 December 2026).**
- Heilman, Mossel, Oleszkiewicz (Trans. Amer. Math. Soc. 369 (2017)) prove the case d = 1 for ALL symmetric Markov semigroups with a spectral gap, and the case of {−1,0,1}-valued f for all d and all symmetric Markov semigroups. P4, Theorem 2 shows that the general case d > 1 is false in this generality. This contrast should be stated. I found no published statement on general chains for d > 1 and p > 2.
- For p < 2 on the cube: Heilman and Ivanisvili, arXiv:2612.36345 (preprint).
- The mechanism of Theorem 2 (L^p spectrum of a tree depends on p; transforms of L^{p'} functions are analytic in a strip) is classical: J. L. Clerc and E. M. Stein, Proc. Nat. Acad. Sci. USA 71 (1974), 3911-3912 (symmetric spaces); M. Cowling, S. Meda and A. G. Setti, Trans. Amer. Math. Soc. 352 (2000), 4271-4293 (homogeneous trees). Cite it.
- Two-point inequalities for symmetric contraction semigroups, in the spirit of (1'), (2'): A. Carbonaro and O. Dragičević, arXiv:1308.1338 (with the Bellman function of Nazarov and Treil). The duality with Farkas' lemma I did not find in print.
- The constant 2√(p−1)/(p−2) in Lemma 1 is the known sector of L^p contractivity. The interpolation argument in Theorem F is of the type of Turán's lemma for exponential sums.

## Working log
- 00:06 PST: first pass by hand finished for all statements. P4 Theorem 1: Farkas cone, zero masses (perturbation by the chain of Step 1), ray argument, inverse limit, local bound, Markov-Kakutani recomputed: correct. P4 Theorem 2: computation correct; but the chain without killing is not a birth and death chain (the extra state is joined to y = 1 and to all y >= M): wording. Z7 transfer theorem and converse: every line correct. FL Theorem F, Lemma 1, Theorem 2: all constants recomputed: correct. Numerical tests follow.
- 00:10 PST: numerics 1. transfer.py (3,000 random chains, both directions; new chain on X x {1,-1} built explicitly): 0 violations; largest quotient for the transfer bound .74, for the converse .80. tree_check.py: table of Remark (a) recomputed: .724, .621, .530, .447 (text .728, .629, .533, .449; so the printed numbers are upper bounds, not minima). eta.py, eta2.py: the distance from g to T decreases, but for the angle 2pi/3 extremely slowly (b = 1, p = 4, M = 96: still .9999); with threshold angle pi/4: .60, .23, .038, .0017 for M = 12, 24, 48, 96. Theorem 1.1 of the Gauss-space paper has the rate 2/p: quotation in P4 Theorem 4 correct.
- 00:13 PST: numerics 2. lp_dual.py: fields and chains on finite grids give the same number (duality), decreasing with the grid. finite_levels.py: q(t) = Q(t,1) to 1e-39, min q = .321182 at t = -.622, all inequalities of Theorem F, Lemma 1, Theorem 2 hold in 4,000 random cases. thm4_thm3.py: hypothesis and conclusion of Theorem 4 hold for psi = sin(pi g/2w), C = (pi/2w)^2+1; psi = sgn: the constant c in the last remark can be 1.2; Theorem 3 holds in 3,000 random cases. No violation so far.
- 00:15 PST: quotation of arXiv:2612.36345 checked in the text of the preprint (Theorem 1.1: 1 <= q < 2, real d-tails, arbitrarily large d, norm of Delta f less than eps d times norm of f): correct. FL Remark (b): .3906, .4000, .4244, .4596, .4946, .5277, .5678 confirmed (oneW_check.py). Credit: no published statement on general chains for d > 1 found; HMO treat all symmetric semigroups for d = 1 and for {-1,0,1}-valued f.
- 00:21 PST: report written. transfer.py repeated with the exact contact set: same maxima.
- 00:25 PST: tree_big.py (M = 160) and jordan_sdp.py (L = 2 to 8) added; both confirm the printed numbers. End of the audit.
