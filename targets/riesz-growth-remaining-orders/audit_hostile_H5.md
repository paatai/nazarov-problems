Curated by Paata Ivanisvili

# Hostile audit of N055: fifth report of constructor H (Theorems W, H8, H9)

**Verdict: VALID** (Theorem W, Theorem H8, Theorem H9). No fatal error, no gap, no counterexample. No statement that was proved under condition (C) is used for a pair (s,d) without (C) (complete list in Section 3). Eight small points with complete texts (Section 5, F8 in Section 9): six clarifications (F1–F4, F6, F8), one cosmetic (F5), one credit (F7). No exponent, no order of constants and no conclusion changes.

Audited: `EX/n055_H5_audit_version.md`, md5 ab4061c3e57c93067c8c7b8206c4155f. Assumed: [H4] with F1, F2 of my audit (`n055_H4_audit_hostile.md`), [R4] with its two one-line fixes (`n055_ERRATA_R4.md`), [H2], [H3], [G], [V] as audited. Constructor R's reading `n055_H5_CHECK_by_R.md` was not opened before this verdict was written (see Section 9). Automated reader. Started 30 December 2026, 04:28 (Pacific time).

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| **Theorem W** (weighted energies do not concentrate; every s > 3, every d) | **VALID** (F1: one more radius in (T1)) |
| Lemma 4.1 (Theorem W for T-flat measures) | VALID |
| Lemma 4.2 (weak limits), (4.4) with a constant C_*(s) | VALID |
| Lemma 4.3 (no small masses off the plane) | VALID |
| Corollary 4.4 | VALID |
| Lemma 5.1 (the heights improve), new Step 4 | VALID |
| 6.1 (limits on the plane, constant A), Lemma 6.1 (one block) | VALID (F3 clarification) |
| **Theorem H8** (no planar pairs in thin clusters; every d) | **VALID** (F4: write d > s+1; list of conditions for T_0) |
| Proposition 7.1, Lemmas 7.2, 7.3 (rate 0+ on flat scales, non-integer s, every d) | VALID (F2, F6 clarifications) |
| **Theorem H9** (non-integer s > 5, every d > s+1, every g < s/2+3/(2(s-2))) | **VALID** |
| Consequence in Section 1: Question 10.4 has the answer YES for all s in (3,d-1), all d | correct, with [H2] (3 < s <= 4), [H3] (4 < s <= 5), [H4] (integers), H9 |

## 2. Table: step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| 3, statement | homogeneity in phi (phi -> 𝒩^{-1/2}phi); the Lipschitz constant of phi, Omega, G, L do not enter C_1; sup theta < infinity only for convergence | OK |
| 3.1 | r_j >= T_j^{-2C_0}, g_j >= r_j^zeta, (3.1) up to R = 2/r_j | OK |
| 3.2 | (3.2) from the covering inequality; (T1)–(T4) with all dyadic sums; H = J+phi²abs(G), ∫J dnu <= 1 | OK, F1 |
| 3.3 | scalings of U, N, J, G; bounds Rr_j^{2-2zeta}nũ_j(B(0,R)), r_j^{2-2zeta}, Rr_j^{1-2zeta}nũ_j(B(0,R)); (3.7) | OK |
| 3.4 | test field X̃Theta(phĩ_j); far pairs; splitting of the near pairs; Cauchy–Schwarz with (3.5), (3.4) | OK |
| 3.5 | semicontinuity for Theta_jnũ_j; plane; lambda ≠ 0; lambda in 𝓛_n, 2zeta < beta(n,s) | OK |
| 4.1 | dilation by varrho_u; test field phi²eta, 8T^{-c_0}𝒩; points within distance 1 of supp phi | OK |
| 4.2 | Q_{nu_j}(8rho); hypotheses of [H4, H5] for rho^{a''-s}nu_j(rho·); convergence of energies; second bound in (4.4) | OK |
| 4.3 | lower bound E_0 of the field; (4.7), (4.8), (4.9); Lambda_2 = 3s/zeta+s+2; start for j -> infinity by 4.2(a) | OK |
| 4.4 | (c) for all i <= I'_j; tail; (b) by 4.3 | OK |
| 5.1, Steps 1–3, 5 | each use of [H3, (3.3)] is replaced; full vectors Q_n+F_n bounded, normal parts O(omega_n) | OK |
| 5.1, Step 4 | (5.5); (5.6) with the radii r_l; (5.7) uniform in i; J-energy of phi_i; (5.8), Lambda_3 = 2s/zeta+s+3; contradiction at y_n | OK |
| 6.1 | (4.2), (4.3), (5.3) of [H3] from (4.4); constants depend on s, A only; A free of delta_0 | OK, F3 |
| Lemma 6.1 | (A), (B), (C); energies for l <= i' and i' < l <= I'; heights; last pair (delta',omega/2)-planar | OK |
| 6.2 | (6.1); both regimes; T-flatness from the plane P in the second one; order N_1, c_3, c_2, delta_1^{(2)}, N_3 | OK, F4 |
| 7.1 | [H4, 5.1 (a)–(d)] for every b in (0,1); tails (7.1); flatness of mu_j | OK, F2 |
| 7.2 | masses, energies, tail, flatness for nu'_j; I' = floor(½log_2(1/r)); H8 at (r_jx_j,r_jr) | OK |
| 7.3 | [H3, 9.2] with 7.2 in place of [H3, 9.1] | OK, F6 |
| 8 | flatness over L_0; F(t), Q; (8.1); h_1 > 1; exponent | OK |

## 3. Is a statement proved under (C) quoted for a pair (s,d) without (C)? No.

In [H3] condition (C) enters only in its Section 3 (so also [H3, Section 12], remark 1). It has two consequences there: the bounds [H3, (3.3)] (density and potential at EVERY point p of ℝ^d, and the averaged energy h), and the thinness of the cluster ([H2, Section 5]). The thinness is not quoted in the new text; [R4, Theorem B] takes its place. For (3.3) I searched [H3] for every use, also of its corollaries, and compared with the new text:

| Quoted statement | Quoted in | Where (3.3) or (C) was used in it | Now |
|---|---|---|---|
| [H3, (3.4)] local equation | (4.1) | nowhere ([G, (5.4)]) | – |
| [H3, Section 5] closeness, (5.1), (5.3) | 4.3 | nowhere | – |
| [H3, 5.1] convergence of the field | 4.3 (1) | Q_j -> 0 and tails, from [H3, 4.1] | 4.2(b) and (4.3) |
| [H3, 5.1] iteration | – | mu(B(x,tau)) <= C tau^{s-1+beta} | not quoted; new proof of 4.3 |
| [H3, 5.2] | – | through 4.1, 5.1 | new Corollary 4.4 |
| [H3, 6.1] Step 1 | 5.1 | ∬_{B(0,8R)²}abs(x-y)^{1-s} <= C_R | energy bound in (c) |
| [H3, 6.1] Step 2 | 5.1 | "no small masses" (5.1) | (b) of the definition |
| [H3, 6.1] Step 3 | 5.1 | pairs with abs(x-y) < tau: C tau^{beta/2} | C tau^{zeta/2} by 4.2(a) |
| [H3, 6.1] Step 4 | – | sup of the potential of nu_n | new Step 4 |
| [H3, 6.1] Step 5 | 5.1 | nowhere | – |
| [H3, 7.1–7.4] | 6.1 | (4.2) of [H3]; the number e of [H3, 3.1] in ℝ^d | (4.4) with C_*(s); e = e(s) of [H4, Section 3]; forms only in ℝ^{m+1}, N = (m+2-s)/2 < 1 |
| [H3, 8.1] | Lemma 6.1 | only through 6.1, 7.4 and [H3, 4.1] | 5.1, 7.4 as above, 4.2 |
| [H3, 9.1] | – | Theorem H4 of [H3] (needs (C)) | new Lemma 7.2 with H8 |
| [H3, 9.2] | 7.3 | (L1), (L2⁻) from (3.3); 9.1 | [H4, 3.1]; 7.2; forms only in ℝ^{k+1}, N <= 3/2 |
| [H2, 6.1] (through [H3, 7.1, 9.2]) | 6.1, 7.3 | condition in ℝ^{m+1}, ℝ^{k+1} | holds there for all these exponents |
| [H4, 3.1, H5, 5.1, 5.2, 6.1, 6.2] | 3–8 | forms in ℝ^D, D = floor(s)+2, s >= D-3; [V] with kappa = 4 | no condition on (s,d) |
| [G, 7.1]; [R4, Theorem B] | 7, 8 | nowhere | – |
| [H2], [H3] as theorems | Section 1 | (C) | only for 3 < s <= 5, where (C) holds for all d |

So d enters only through covering constants C_d and through compactness.

## 4. The author's points of attack, with own derivations

**4.1. Theorem W.** Let 𝒢(r) = ∫phi²U_r dnu. At the extremal scale r_j (𝒢 almost maximal against r^zeta) choose a point that is typical for phi²u dnu/g_j. *Why the weight does no harm.* The J-energy has the dimension phi²·energy·length^{-2}. It is <= 1 at the unit scale, g_j >= r_j^zeta, so at a typical point J(x_j) <= r_j^{-2zeta}phi(x_j)²u_j, and after scaling ∫abs(1-phĩ_j)²abs(z)^{-s-1}dnũ_j <= r_j^{2-2zeta} -> 0. So phĩ_j -> 1 in measure on bounded sets, whatever the Lipschitz constant of phi is. *Why the cut-off Theta(phĩ_j) is needed.* The energies near 0 are bounded only with the weight phĩ_j² ((3.4)); where phĩ_j is small nothing is known. The field X̃Theta(phĩ_j) lives where phĩ_j >= 1/4 and is admissible in (w1), because its support lies in {phi_j > 0} ⊂ Omega. *Two near terms.* With 2(ab-cd) = (a+c)(b-d)+(a-c)(b+d): the term with X̃(y)-X̃(z) has the density (Theta_j(y)+Theta_j(z))abs(y-z)^{1-s}, uniformly small for abs(y-z) < varrho by (3.4); the term with Theta_j(y)-Theta_j(z) is <= C(J-energy)^{1/2}(∬phĩ_j²abs(y-z)^{1-s})^{1/2} -> 0. *Far pairs, up to 1/r_j:* only the potential at the typical point itself is needed, ∫_{R'/2<=abs(z)<=2/r_j}abs(z)^{-s}dnũ_j <= CR'^{2zeta-1}, by (T1), which carries no weight. *Field:* ∫phĩ_j²abs(G̃_j) <= Rr_j^{1-2zeta}nũ_j(B(0,R)). So only ∫phi²abs(G) <= 1 is needed, not a bound for G. The limit has zero field, lives on a translate of L, has mass <= CR^{s-1+2zeta}, and [H4, 3.1] gives 0. Correct. Compared with H5 of [H4] the gain is that C_1 is the same for all weights; this is what the two iterations below use.

**4.2. Lemma 4.3.** Two inequalities for the masses M_i and energies Z_i in shrinking balls: the force balance E_0M_{i+1} <= C(2^iZ_i+S_iM_i), and Theorem W for phi_i, Z_{i+1} <= Cr^zeta{4^iZ_i+(1+S_i)M_i}+Cr^{1-s}M_{i+1}². The constants do not depend on i, because C_1 in Theorem W does not see phi_i, and all distances and the field G_j are fixed once y and n_0 are fixed. Charges in B_{l-1}∖B_l have distance >= 2^{-l-3}varrho from supp phi_i; they enter the force with 2^{ls}, the J-energy with 2^{l(s+1)}, so S_i with the exponent s+1 majorizes both. With r = A_i^{1/s}: r^zeta·4^iA_i and r^{1-s}A_i² = A_i^{1+1/s} are both <= C4^iA_i^{1+zeta/s}, hence A_{i+2} <= C{8^iA_i^{zeta/s}+S_{i+1}}A_i. For A_i <= kappa 2^{Lambda_2(1-i)} the first term is <= (kappa 2^{Lambda_2})^{zeta/s}2^{i(3-Lambda_2zeta/s)}, bounded since Lambda_2 >= 3s/zeta, and S_{i+1} <= C kappa since Lambda_2 > s+1. So the induction closes for small kappa, and the start M_{-1}+A_0 -> 0 follows from closure(B_*)∩P = ∅ and Lemma 4.2(a). Correct.

**4.3. Lemma 5.1, Step 4.** In [H3] the potential p of nu_n was bounded at every point; here only averages are available, so the maximum principle must be replaced by an iteration over level sets O_i = {Psi > c_i}, c_i increasing from eta_2/4 to eta_2/2. *(5.5)* is an identity: with v_n = Psi+C_6abs(x-y_n)² the quadratic part is, by (abs(a)²-abs(b)²)(g-g') = 2(a-b)·(ga-g'b)-abs(a-b)²(g+g') and (4.1) for the field g_i(x)(x-y_n), equal to -C_6∫g_ip-2C_6∫(Q_n+F_n)·(x-y_n)g_i; all integrals are finite for fixed n (sup theta < infinity). *(ii)* The bad term is C_6∫g_ip. For x in O_i and z in O_{l-1}∖O_l, l < i, the gap Psi(x)-Psi(z) is >= eta_2 2^{-l-3}; so C_6abs(x-z)^{1-s} is at most one eighth of the density of D_i if abs(x-z) <= r_l, r_l² = eta_2 2^{-l-6}/C_6, and at most C2^{l(s-1)/2} otherwise. What remains is W_i, the pairs inside O_{i-1}. *(iii)* Points z near P with Psi(z) <= eta_2/8 have almost full measure; so D_i >= c eta_2 tau_0^{-1-gamma}∫g_i. The annulus tau_0 < abs(x-z) < 2tau_0 and the set {Psi > eta_2/8} do not depend on i, so tau_0 and n_1 are uniform in i. This gives (5.7): D_i+∫g_i(1+p) <= CW_i. *(iv)* abs(phi_i(x)-phi_i(z))² <= (c_{i+1}-c_i)^{-2}(Psi(x)-Psi(z))(g_i(x)-g_i(z)), so the J-energy of phi_i is <= C4^iD_i <= C4^iW_i; phi_i may have a Lipschitz constant of size 2^i/omega_n, which Theorem W allows. So ∫_{O_{i+1}}U_r <= Cr^zeta4^iW_i, W_{i+1} <= C{r^zeta4^iW_i+r^{1-s}4^iW_{i-1}W_i}, and r = W_{i-1}^{1/s} gives (5.8). *(v)* The induction needs Lambda_3zeta/s >= 2 and Lambda_3 > (s+1)/2 (for S_i); both hold. For n -> infinity nu_n(O_{-1}) -> 0 and W_0 -> 0, hence nu_n({Psi >= eta_2/2}) = 0, while Psi(y_n) >= eta_2 and y_n in supp nu_n. Correct. The extension of g_i from E_n to a Lipschitz function on ℝ^d is harmless, because in (4.1) and in Lemma 4.1 only points of supp nu_n∩B(0,n_0) occur.

**4.4. Section 6.** *Energies at a good scale i':* E(B(0,2^l)) of nu_{n,i'} is c^{-2}2^{i'(m+1-gamma)}E_{nu_n}(B(x_n,2^{l-i'})). By (G1) the density of nu at y is <= 2^sA_1omega_mc2^{i'gamma-(l+j)(gamma-alpha_4)} at the radius 2^{l+j+1-i'}; (4.4) turns this into the energy bound C_*2^{3s+3}omega_m²A_1²2^{l(m+1-gamma+2alpha_4)}: the powers of c and of 2^{i'} cancel (m+1-gamma+2gamma-(s+1) = 0). So A needs only A_1, omega_m, e_m, C_*(s), and is fixed before delta_0. *H8, first regime:* thickness T^{-c_0} over L, scales r_0 to T^{-c_0/2}r_0, about c_0log_2T/(2N_1) blocks, each halves omega: omega <= T^{-c_3}. *Second regime:* now the plane P itself (enlarged to dimension k) is the flat plane, thickness T^{-c_2}, c_2 = c_3/2, because abs(z_⊥) <= omega(2T^{c_2/4})^{1+alpha_2} <= 4T^{-3c_2/2}. No lower bound for the scale is needed any more; omega decreases and theta doubles in each block, against theta_mu <= 1. *Order:* (c_0,C_0) -> (c_1,C_1) -> delta_1^{(1)} -> N_1 -> c_3, c_2 -> delta_1^{(2)} -> N_2, N_3 -> omega_0 -> T_0; no circle, because delta' in Lemma 6.1 is free and the block length N may depend on it.

**4.5. Lemma 7.2.** *Energy.* E_{nu'_j}(B(0,2^i)) has the upper limit <= c^{-2}r^{-(m+1-gamma)}E_nu(B(x,R)), R = 2^{i+1}r. From (ii), theta_nu(x,2^lR) <= A_0cr^{-alpha_4/2}(2^lR)^{-gamma+alpha_4/2} as long as 2^lR <= 2; the larger radii give CC_1R. In (4.4) this second part must be dominated by the first one: CC_1R^{1+gamma-alpha_4/2} <= A_0cr^{-alpha_4/2}. As only c >= r^{1/2} is known, this is false for R ~ 1, but true for R <= 2r^{1/2} and small r, because (1+gamma-alpha_4/2)/2 > (1-alpha_4)/2 (the difference is gamma/2+alpha_4/4). This is the reason for I' = floor(½log_2(1/r)); it still tends to infinity, which is all that Corollary 4.4 needs. *Tail:* the shells 2^{I'}r <= abs(w-x_j) <= 1 give CA_02^{-I'(1+gamma-alpha_4/2)}, the rest C C_1c^{-1}r^{1+gamma} <= CC_1r^{1/2+gamma}. *H8 at the pair (r_jx_j,r_jr):* r is fixed, T_j -> infinity. theta_mu <= 1; theta_mu(r_jx_j,r_jr) = 𝐅_jtheta_{mu_j}(x_j,r) >= T_j^{-s-2}c_mcr^{-gamma} >= T_j^{-s-3} >= T_j^{-C_0}; points z of supp mu with abs(z-r_jx_j) <= T_j^{eps/8}r_jr have abs(z) <= T_j^{eps/4}r_j, so by the flatness of the scale r_j their N-components lie within T_j^{-eps}r_j <= T_j^{-eps/2}(r_jr) of b_0. With c_0 = eps/2, C_0 = s+4 all hypotheses of H8 hold for large j. The planar pair produced by 4.4 has the same delta_1, omega_0, A. Correct.

**4.6. Lemma 7.3.** I went through [H3, 9.2] again with 7.2 in place of 9.1. In part (B) the pair (x',r), c = c'omega(B(x,r))/(chi(x)r^m), satisfies (i), (ii) of 7.2 with A_0' = A_0'(s), and c >= r^{1/2} because pairs with theta_omega(x,r) <= r^{kappa/2+c_5} were put aside. The numbers delta_4, K_1, N', eta_0, c_6 now depend also on eps and a' (through delta_3), hence also C_0 in [H3, (9.1)] and the step gamma_0 of the induction; they do not depend on rho, on the measure nu, or on epsilon -> 0. So finitely many steps lead from -kappa_R across kappa_m = -2gamma to any kappa_e < 2(k-s), and the constants are the same for all nu^rho, rho >= 1. This gives (L2) of [G, 7.1]. Correct (F2, F6).

**4.7. Section 8, the count.** a = T^{-1-x}, t = T^tau: (8.1) gives (s-2)tau >= (s-1)/2+x, so log_T M = (s+1)tau-1-x >= (s²-2s+3)/(2(s-2))+3x/(s-2) >= s/2+3/(2(s-2)). By program the same (exact arithmetic). For s = 5 the value is 3 = (2s-1)/3, and 3/(2(s-2)) < 1/2 for s > 5, as needed for [H4, 6.2]. If h_1 = 1 then t² <= T, but at >= T^{-o(1)} and a <= C/T force t >= T^{1-o(1)}. The bound is attained by a = 1/T, t²/T = T^{1/(s-2)}: rate 0 from t to t²/T, rate (s-3)/2 from t²/T to 1. As in H6, all sequences T -> infinity are excluded, so the bound holds for all large R.

## 5. Issues with complete texts (none fatal, none changes a proof)

**F1 (3.2 and 3.4; one more radius).** In 3.4 points z with abs(z) <= 1/r_j+R occur, but the largest dyadic number <= 2/r_j may be only slightly larger than 1/r_j. *Write in (T1):* "for R = 2^i <= 2/r_j, i ∈ ℤ, and for R = 2/r_j". (The proof is the same, since (3.1) holds for all R <= 2/r_j; one more term in Chebyshev's inequality.) Then ∫_{R'/2<=abs(z)<=2/r_j}abs(z)^{-s}dnũ_j <= CR'^{2zeta-1} as stated.

**F2 (7.1, the measures nu^rho; clarification).** "Replace r_j by rho r_j" is not literally the same normalization, since 𝐅(rho r_j) may be smaller than rho^{-a'}𝐅_j. *Write:* "nu^rho is the weak limit of mu_j^{(rho)}(B) = mu(rho r_jB)/((rho r_j)^s rho^{-a'}𝐅_j). By (5.2) of [H4], 𝐅(t rho r_j) <= 2t^{-a'}rho^{-a'}𝐅_j for 1 <= t <= J_j/rho, so [H4, (5.3)] holds for mu_j^{(rho)} with the same constants. For fixed rho and large j, sup theta <= rho^{a'}/𝐅_j <= T_j^{s+3}, and the tails are <= Cn_0^{-1-a'}+Crho^{1+a'}J_j^{-1}. So Lemma 7.2 holds for all nu^rho, rho >= 1, with the same delta_3, r_3." (C_0 = s+4 in the proof of 7.2 is large enough: there c^{-1}r^{gamma}rho^{a'}T_j^{s+2} <= T_j^{s+3} and theta_mu >= rho^{-a'}T_j^{-s-2}c_mcr^{-gamma} >= T_j^{-s-3} for large j.)

**F3 (6.1; clarification).** (4.4) is stated for p ∈ L, while [H3, Section 7] works on P, and P need not lie in L. *Add:* "Only points p ∈ supp nu ⊂ P∩L occur in [H3, 7.1–7.4] and in [H2, 6.1]. (Or apply [H4, Proposition 3.1] with n = m, which is allowed since s-1 < m; then (4.4) holds for all p ∈ P.)"

**F4 (Theorem H8 and 6.2; clarification).** *Add to the theorem:* "d > s+1". *Replace "and T_0 large" by:* "and T_0 so large that for T >= T_0: T >= T_6^{(1)}, T_6^{(2)}, T_6^{(3)}; C_mT^{C_0} <= T^{C_1}; 2+T^{c_0/8} <= T^{c_0/4}; 2T^{-c_0/(2N_1)} <= T^{-c_3} <= min(omega_0^{(2)},omega_0^{(3)}); 4 <= T^{c_2/2}."

**F5 (Section 3; cosmetic).** C_1 must not depend on L, Omega, G, phi. *Add after "Then there are T_j, nu_j, phi_j, G_j as above":* "(with Omega_j, L_j; by rotations L_j = L)".

**F6 (7.3; clarification).** "The order of the choices is not changed" is right, but the dependence is. *Add:* "delta_3 depends on d, s, eps, a' and A_0'; so the numbers delta_4, K_1, N', eta_0, c_6 and C_0 of [H3, 9.2], and the step gamma_0 of the induction in [H2, 6.1 (d)], now depend also on d, eps, a'. They are the same for all measures nu^rho, rho >= 1, and for all kappa ∈ [-kappa_R,kappa_e]; this is all that is needed."

**F7 (credit).** *Add to Remark 9.1:* "The iterations in 4.3 and in Step 4 of 5.1 are of De Giorgi type (shrinking balls, respectively level sets, with a gain of a power of the energy); for non-local operators such iterations are known, see L. Caffarelli, C. H. Chan, A. Vasseur, J. Amer. Math. Soc. 24 (2011), 849–869, and A. Di Castro, T. Kuusi, G. Palatucci, Ann. Inst. H. Poincaré Anal. Non Linéaire 33 (2016), 1279–1299. Here the gain comes from Theorem W, since no Sobolev inequality is available for the measure." (The credits of the audits of [H3], F8, and [H4], F7, stay as they are.)

## 6. List of the constants in their order (no circle)

*Theorem W.* n, s -> beta(n,s) -> zeta = min{beta/8,1/16,c_0/(8(C_0+1))} -> Lambda(d,zeta) -> C_1(d,s,n,C_0,c_0) by compactness. *Lemma 4.1:* varrho_u, (c_0,C_0) -> (c_0/2,C_0+1) -> zeta, C_1, T_3.
*Section 4.* s -> e, kappa_R, beta(k,s), C_*(s) of (4.4). *4.3:* y, varrho -> n_0 -> E_0, C_y (fields, distances, C_1 for varrho_u = varrho/2) -> Lambda_2(zeta,s) -> kappa -> j.
*Constant A.* s -> m, gamma, alpha_i -> delta_*, c_m, C_m -> eta = c_malpha_1/64 -> A_1, lambda_0 ([H3, 7.4]; on m, gamma) -> A = A(s) (with A_1, omega_m, e_m, C_*) -> i_2(s).
*Lemma 5.1.* (c_0,C_0), A -> C_7 -> delta_0, omega_1, T_5 (compactness). Inside Step 4: eta_2, R -> R', n_0 -> C, C_6 -> r_l -> tau_0 -> n_1 -> zeta, C_1 -> Lambda_3 -> kappa -> n.
*Lemma 6.1.* (c_0,C_0) -> delta_1 -> delta' <= delta_1 -> N_0(s,delta'/2) -> N -> omega_0, T_6. *Theorem H8.* (c_0,C_0) -> (c_1,C_1) = (c_0/2,C_0+1) -> delta_1^{(1)}, N_1, omega_0^{(1)} -> c_3 = c_0/(3N_1), c_2 = c_3/2 -> delta_1^{(2)}, N_2, omega_0^{(2)} -> N_3, omega_0^{(3)} -> delta_1, omega_0 -> T_0.
*Section 7.* mu, eps, eps_4, a' = b -> C_1(d,s,a') of (L1), (L2⁻) -> (c_0,C_0) = (eps/2,s+4) -> delta_1, omega_0, T_0 of H8 -> A_0(s) -> A_0'(s) -> delta_2, I_0, T_4 -> delta_3 -> delta_4, K_1 -> N', eta_0, c_6 -> C_0, gamma_0; and r_3 -> r_4; then j.
*Theorem H9.* g -> eps_0 = 1/(s+4) -> eps_1 -> eps', b, eps_4, so sigma small against s/2+3/(2(s-2))-g -> T >= T_0(mu).

## 7. Attempts to refute; what is still missing

1. *The model H_P* (dim P = m) is T-flat over every k-plane that contains P, satisfies the local equation with Q = F = 0, and passes 4.2, 5.1, 6.1 with omega as small as one likes. It is excluded only by theta <= 1, as in [H3]. So the chain of scales in 6.2 is consistent.
2. *Rare points of very high density* (the reason why [H3] needs (C); in ℝ^d the one-centre form can be negative, for example on rings around an axis). Could a dense cluster of mass m_j -> 0 stay at a height h over P? Its inner forces cancel; what is left is the force E_0m_j ~ h^{-gamma}m_j of the plane, against the interaction with other small masses nearby. Lemma 4.3 bounds this interaction by C(2^iZ_i+S_iM_i), and Theorem W says that the energy Z of a small mass is small on the average, although its potential may be huge at single points. A cluster with energy Z ~ M at all scales would need the energy ratio r^{zeta} to fail, which is Theorem W for phi = phi_i. No way out was found.
3. *Highly oscillating weights.* Could Theorem W fail for a weight phi that oscillates at the scale r_j of concentration? Then abs(phi(x)-phi(y))² is comparable with phi(x)² for typical pairs at distance ~ r_j, so 1 >= J-energy >= c∬_{abs(x-y)~r_j}phi(x)²abs(x-y)^{-s-1}dnu dnu ~ r_j^{-2}g_j, that is g_j <= Cr_j², against g_j >= r_j^{zeta}. So no; this is what (T4) expresses.
4. *Both iterations* with adverse constants 10^3, 10^8 and small zeta (own program): they close for small kappa, as claimed.
5. *Large d, s about d/2,* extremal profile for (s,d) = (10.5,21): a = 1/T, t = T^{0.559}, density constant from t to t²/T = T^{0.118}, then rate (s-3)/2 = 3.75 down to 1. All forms used above T^{0.118} live in ℝ^{12}, below it only [V] with kappa = 4 is used. No inequality of the proof fails there.
6. *Comparison with (C)-cases:* for s in (5,d-1) with s >= d-3 or d <= 15 (d <= 19 by F6 of my audit of [H4]), [H3] gives the larger exponent (2s-1)/3 >= s/2+3/(2(s-2)), equality at s = 5. Consistent.

*Pairs (s,d), 1 < s < d-1, after H9:* 1 < s < 3: [Ref], [G], [G2]; 3 < s <= 4: [H2]; 4 < s <= 5: [H3]; integers s >= 6: [H4]; non-integer s > 5: H9; all in every dimension d > s+1. **Not covered by these texts: only s = 3 (d >= 5).** Two other texts of today treat it: [R7] reduces it to a lemma on measures in ℝ^4 (`n055_R7_audit_hostile.md`: VALID, conditional on the lemma), and [S3] writes a proof of this lemma (`n055_S3_audit_hostile.md`: in work when I looked, no verdict yet). I read only the statements and verdict lines of these files; until [S3] is confirmed, s = 3 counts as open.

## 8. The question, novelty, credit; what was not checked

**(1) The question.** [JN19, Question 10.4] asks, for a nice reflectionless mu ≠ 0 and s in (1,d-1), for an eps > 0 with mu(B(0,R)) >= R^{s/2+eps} for all sufficiently large R. H9 gives it for all non-integer s > 5 and all d > s+1, every eps < 3/(2(s-2)); the exponent depends on s only, the radius on mu. Together with [Ref], [G], [G2], [H2], [H3], [H4] the answer is YES for all s in (1,d-1) except s = 3; for s = 3 see the end of Section 7. The strong form (eps = s/2) stays open for every s, and so does N052 (are there non-zero nice reflectionless measures for non-integer s at all?); H8 says that such a measure cannot look like an m-plane inside a thin cluster.

**(2) Novelty and credit.** The searches of today (audits of [H3], [H4]) and one more for this text found no result on Question 10.4 and nothing like Theorems W or H8. Nearest: L. Chen, H. Liu, H. Liu, arXiv:2609.32179 (26 September 2026), Theorem 1.1: integer dimension n, a lower bound for the mass at large scales, finite orthogonal energy over an n-plane; then the support lies in a translate of the plane. No weights, no estimate at small scales, no non-integer s. The quantity in (w4) is a weighted, local form of its orthogonal energy; the credit proposed in F7 of the audit of [H4] covers it. Known ingredients: compactness and blow-up in the style of Jaye and Nazarov; the flatness improvement of [H3] with its credit (preprint DOI 10.83295/x64v-efgw for Steps 1–3); De Giorgi type iterations (F7); the Liouville theorem [G, 7.1]; [V] for kappa = 4. New as far as I can see: the weighted form of the energy theorem with constants that do not see the weight, its use as a replacement for a pointwise density bound, and the change of the flat plane from L to P in the second regime of 6.2.

**(3) Test** (folder `code_n055_H5_hostile/`, evidence only): `check_iterations.py` (both iterations, exact count for H9, inequalities between the small exponents). The tests of the forms belong to the audits of [H3] and [H4].

**(4) Not checked.** The facts (F1)–(F3) from [JN18]. [H4], [H3], [H2], [G], [R4], [V] were audited before (by me or by others); here I checked every quotation for its hypotheses and went once more through the quoted steps of [H3] (6.1 Steps 1–3 and 5, 8.1, 9.2) and of [H4] (5.1 (a)–(d), 5.2, 6.1), looking at what changes in the new setting. [H3, 7.1–7.4] were derived in my audit of [H3]; here I checked only that their hypotheses hold with constants that depend on s and A. No blind reconstruction was opened.

## 9. Comparison with constructor R's reading (opened after the verdict)

`n055_H5_CHECK_by_R.md` was opened after Sections 1 to 8 were complete (see the log). It comes to the same result, no gap in Sections 3 to 8, and has the same cosmetic point as F1. It does not re-derive [H3, 6.1 Steps 1–3 and 5, 7.1–7.4, 9.2], [G, 7.1], [H4, 3.1], [R4, Theorem B]; these are covered by the table in Section 3 above and by the audits of those texts. One of its remarks deserves a sentence in the text; I had used the fact without listing it:

**F8 (6.2, end of the first regime; clarification).** *Add after the definition in 4.3:* "If nu is (delta,omega)-planar along P and omega <= omega' < 1, delta <= delta' < 1, then nu is (delta',omega')-planar along P, since (a), (b), (c) become weaker (the same I can be used)." This is needed when omega = 2^{-l_1}omega_0 is replaced by T^{-c_3}, and when a delta'-planar pair is used as a delta_1^{(2)}-planar one.

## 10. Log (working notes)
- Wed Dec 30 04:34:43 AM PST 2026. Frozen text read completely, first pass with pencil through every formula of Sections 3 to 8. No fatal error found so far. First list for the second pass: end point of (T1) in 3.4; hidden uses of [H3, (3.3)] in the quoted steps; constants in 6.2; (4.4) only on supp nu. The file n055_ERRATA_R4.md was not in the shared folder; I use the two fixes as written in n055_R4_audit_hostile.md.
- Wed Dec 30 04:36:23 AM PST 2026. n055_ERRATA_R4.md arrived in the meantime and was read: the same two fixes. *Search for hidden uses of (C):* in [H3] the only consequence of (C) after its Section 3 is the bound (3.3). It is used in [H3] at: 4.1/(4.2), 5.1, 6.1 Step 1 (one integral), 6.1 Step 3 (pairs with |x-y| < tau), 6.1 Step 4 (potential of nu_n), and for (L1), (L2⁻) in Section 9; "no small masses" (5.1) is used in 5.2 and 6.1 Step 2; Theorem H4 in 9.1 only. Each of these places is replaced in the new text (table in Section 3). [H3, 7.1-7.4, 8.1, 9.2] contain no other use.
- Second pass, Section 3 (Theorem W): all Chebyshev bounds, all scalings in (3.3)-(3.6), both parts of the splitting in 3.4 derived again. One cosmetic point: in 3.4 radii up to 1/r_j+R occur, so (T1) is needed also for R = 2/r_j. VALID.
- *Program `check_iterations.py`*: the iterations (4.9) and (5.8) with constants 10^3, 10^8 and zeta = 1/16, 1/100, 1/200 converge for small kappa with the stated Lambda_2, Lambda_3; the minimum of log M/log T in Section 8 is exactly s/2+3/(2(s-2)) (a = 1/T, t^2/T = T^{1/(s-2)}).
- Wed Dec 30 04:39:49 AM PST 2026. Sections 1 to 8 complete, verdict fixed (md5 of the report at this moment: 4abd033dba4093795ec78af72ee6622f). After this line n055_H5_CHECK_by_R.md was opened for the first time.
- Wed Dec 30 04:40:02 AM PST 2026. R's reading compared: same result; F8 (monotonicity of planarity) added, header adapted; the verdict is unchanged.
- Wed Dec 30 04:47:09 AM PST 2026. *Changed after the verdict was fixed* (verdict, table of steps, Sections 4, 5, 6 unchanged): F8 (from R's reading); Section 3, first paragraph: (C) has two consequences in [H3], not one, because the thinness of [H2, Section 5] also uses it (it is not quoted in the audited text; the table was complete); Section 7: the statement on s = 3 now names [R7] and [S3], which appeared today; Section 8: arXiv:2609.32179 compared, wording of (4) made exact. All quotations of [H2] and [H3] in the audited text were listed once more by a text search (33 on 22 lines): each one is in the table of Section 3 or is only a remark.

Finished: Wed Dec 30 04:47:44 AM PST 2026
