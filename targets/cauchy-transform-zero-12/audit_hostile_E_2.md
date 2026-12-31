Curated by Paata Ivanisvili

# Hostile audit 2 of n054_ends_audit_version/constructor_A_ends.md (N054; Theorems E1 and E2), Sections 4, 5, 6

Started: 30 Dec 2026 19:43 PST. md5 of the text: f95fd880e47cbc43fec74b9a98d15fd6 (agrees).

**VERDICT, version of 19:44 PT (constructor_A_ends_1944.md, md5 c1b9a18a943cc2d64242030c282077c2): Theorem E1 (attainment) and Theorem E2 are VALID; the text is VALID WITH FIXES (credit in 6.2; one missing reference; one wording).**
**First version (constructor_A_ends.md, md5 f95fd880e47cbc43fec74b9a98d15fd6): the same proofs, but Theorem E2 and Section 6 lack the hypothesis "eps constant near the isolated ends"; as written there Theorem E2 is false (counterexample in Section 6 of this report). I had overlooked this before the note about the new version came; the 19:44 version repairs it completely.**

## 0. Verdicts

| Statement | 19:44 version | First version |
|---|---|---|
| Lemma 8 (one null set for all lam with |lam| = 1) | VALID | VALID |
| Lemma 9 (contraction); 1.2 (double cover connected) | VALID | VALID |
| Proposition 10 (Z_lam in EMB for |lam| <= 1, c = c_*-lam R) | VALID | VALID |
| **Theorem E1**, attainment: every number of the disc is a value c(Z); second sentence of (c) | **VALID** | **VALID** |
| Theorem E1, (b), (d), "all c(Z) lie in the disc" (Sections 1 to 3; other auditor) | read once, no objection, confirmed numerically | the same |
| **Theorem E2**: all equivalences, uniqueness, uncountably many solutions, (5.1); given Sections 1 to 3 | **VALID** (Issue 8: one reference to be added) | **VALID WITH FIXES** (Issue 0: missing hypothesis, false as written) |
| Section 6, cases (A), (B), (C); Propositions 11 (a), 12 | VALID | VALID WITH FIXES (Issue 0) |
| Proposition 11 (b) | VALID except the word "compact": it rests on Theorem E3 in constructor_A_ends2.md, which I have not seen | the same; there the reference is empty (Issue 1) |
| 6.1 (range of J not a disc: numerical; variation of J) | VALID as a numerical statement (own program: widths 5.07 and 5.58; |J| <= 0.111 for r = 0.5) | the same |
| 6.2 (known cases) | VALID WITH FIXES (Issue 2, complete new text) | the same |
| Section 7 (status, new) | correct as a list; Issue 8 | not there |

*Attack list:* (a) Step 2; (b) Step 3; (c) Step 4; (d) Step 6; (e) Step 7; own numerical test Steps 5 and 7; credit Step 8; the new version: Section 6. *Issues:* 0 (hypothesis) and 1 are settled in the 19:44 version; 2 and 8 to be fixed; 3 to 7 cosmetic. *Programs:* n054_ends_audit_hostile_2_code/ (two_discs.py, extremal.py, case_C.py, sign_jumps.py).

## 1. Log of the audit (appended step by step)

### Step 1. Text read completely; plan

md5 f95fd880e47cbc43fec74b9a98d15fd6: agrees. Order of work: Lemma 8, Lemma 9, Proposition 10 (Section 4); then an own numerical example (outside of two discs, ends at an inner point and at oo); then Section 5 (E2, (5.1), (ii)-(v)), Section 6 (Propositions 11, 12, remark on J); statements quoted from [1], [2], [B1], [B2], [Co] are compared with the published files.
- 19:44: step 1 saved

### Step 2. Lemma 8: is there one null set for all lam with |lam| = 1?

I went through [1], Lemma 1 (Steps 1 to 4) and 1.3 and listed every property of the base point x_0 that is used:

| Used for x_0 | Depends on Z? | Uniform in lam? |
|---|---|---|
| (S1) to (S3), 1.2, Lemma 0 of [1] | no | yes |
| for all l, om: |{|t| < r : sup_{|s|<=l} d(Z(phi_s psi_t x_0),Z(phi_s x_0)) > om}| = o(r), and with phi, psi exchanged | yes | yes: Theta = +-(S,K) is continuous along a.e. orbit with values in Y = C^2/{1,-1}; approximate continuity at t = 0 of t -> Theta(phi_. psi_t x) in C([-l,l],Y) holds for a.e. x. {Theta(phi_s x_0) : |s| <= l} is compact, and (+-(a,b),lam) -> (a+lam b)^{-2} is uniformly continuous near this compact set times {|lam| = 1}; so one o(r) serves all lam |
| Step 2: the values along phi and along psi agree at the crossing points ((0.0) for the null set O) | yes | yes: O is taken for Theta; where the two versions of Theta agree, all Z_lam agree |
| (E1) on a.e. orbit of the windows, Z_psi = iZ_phi | yes | yes: the null sets of S and K |
| the orbit avoids oo | yes | not uniform, but not needed: only the value z_0 = Z_lam(phi_{s_0}x_0) has to be finite, and the windows shrink to it; replace Z_lam by L o Z_lam, L a rotation with L(z_0) = 0 |
| (E2), (E3) | global properties of Z_lam | true for each lam (Proposition 6); no null set of points |
| b_r, U_r, the windows | may depend on lam | no problem: they are constructed after x_0, s_0, lam are fixed |
In 1.3 the two base points are x (with s_0 = s) and y (with s_0' = 0); the result is y = phi_s x or y = iota phi_s x = phi_{-s}iota x, that is, y is on an orbit through x or iota x, which is excluded. For psi the same (the version of 1.3 for two orbits of psi, not the mixed one). Lemma 1 holds for EVERY s_0, so "for all real s" is right.
**Lemma 8: VALID.**
- 19:47: step 2 saved

### Step 3. Lemma 9 (contraction) and 1.2 (connectedness)

| Point | My derivation | Result |
|---|---|---|
| not both differences are 0 | S(a_s)-S(b) = 0 = K(a_s)-K(b) would give zet_lam(a_s) = zet_lam(b) for every lam: excluded by Lemma 8 | correct |
| |r| = 1 is excluded | r = (K-K')/(S-S'), |r| = 1: with lam = -1/r one gets S-S'+lam(K-K') = 0, |lam| = 1 | correct |
| r continuous into S^2 | numerator and denominator are continuous in s, never both 0; r = oo where S(a_s) = S(b) | correct |
| points with S = oo | S = oo only at tau = 0, the centre of the end x_1; there W = m log q = oo, so no orbit reaches it in finite time; S, K have values in C on a.e. orbit (they are holomorphic functions with values in C). At x_2 zet = 0, no problem | correct |
| invariance | for a.e. x (x outside of N_1 and of the orbits of y and iota y, which are null sets) the function s -> 1_{|r|<1}(a_s) is constant; the same for psi; S, K are functions on X^ = M^/iota, so iota changes nothing; the lifted flows are those of M^ | correct |
| not null | near x_1 |S(a)| -> oo, K(a) -> 0, S(b), K(b) finite | correct |
| connectedness (1.2) | B u jB and B n jB are j-invariant, so null or full; over V_+ the coordinate W = 2m log tau lives on one connected half-cylinder (circumference 4 pi|m|), 1_B is locally constant a.e. in W, so B is null or full there, and jB = B there up to null sets, since tau -> -tau maps this half-cylinder to itself; contradiction to "B n jB null, B u jB full" | correct |
| conclusion | {a : |r(a)| < 1} has full measure for a.e. b; Fubini | correct |
**Lemma 9: VALID.** (The idea in one line: r cannot cross the unit circle, because the maps with |lam| = 1 are injective.)
- 19:47: step 3 saved

### Step 4. Proposition 10: every zet_lam, |lam| < 1, gives an embedding

| Point | My derivation | Result |
|---|---|---|
| from a.e. pair to all pairs outside of N_2 | the condition |k-k'| <= |s-s'| is closed; the image measure m of a finite equivalent measure lives on its support; supp m x supp m = supp(m x m) | correct |
| injective | zet_lam(a) = zet_lam(b): |S-S'| = |lam||K-K'| <= |lam||S-S'|, so S = S', K = K', P(a) = P(b). P is injective on X^ (not only P^2 on X): P(a) = P(ja) = -P(a) would give P(a) = 0, a null set | correct |
| P: X^ -> C bijective up to null sets, null sets correspond | (2.4) with h = 1_N, P_phi not 0 a.e. ([1], Lemma 1), injectivity | correct |
| derivative in windows | [1], Lemma 1 with s_0 = 0 for P^{-2}: (P^{-2}(R_r)-z_0)/b_r -> s+it in measure and r(P^{-2})_phi(R_r)/b_r -> 1 in measure (from (1.4)). (P^{-2})_phi(R_r) -> (P^{-2})_phi(x) in measure: along phi uniformly for base points in a set G of almost full measure (Egorov), and psi_{rt}x is in G for most t; so b_r/r -> (P^{-2})_phi(x). The branch of the root does not jump for most (s,t), since sup_{|s|<=l}|Theta(phi_s psi_t x)-Theta(phi_s x)| is small for most t. So (P(R_r)-P(a))/r -> P_phi(a)(s+it); the same for Q in the SAME window, so for S+lam K | correct |
| parts of measure o(r^2) have small images | |P_phi(R_r)|^2 converges in L^1 on U_r ((1.4)), so it is equi-integrable; the image of a part V has the area int_V|P_phi|^2 = o(r^2) | correct |
| approximate derivative of f = zet_lam o P^{-1} | for p' = P(R_r(s,t)): s+it = (p'-p)/(rP_phi(a))+o(1), f(p') = f(p)+(zet_lam)_phi(a)/P_phi(a)(p'-p)+o(r), for p' in B(p,cr) but a set of area o(r^2) | correct, complex linear |
| area formula | Federer 3.1.8 (approximately differentiable a.e. gives a countable decomposition into sets on which f is Lipschitz) and 3.2.3; Jacobian |f'|^2; multiplicity <= 1 outside of a null set | correct |
| back to X^ | int_C h(f)|f'|^2 = int_{X^}h(zet_lam)|(zet_lam)_phi|^2 by (2.4) | correct |
| (E2) for Z_lam | z = zeta^{-2} is two to one, |dz/dzeta|^2 = 4|zeta|^{-6}; int_{X^} of an even function = int_M; so int_M k(Z_lam)|(Z_lam)_phi|^2 <= 2 int k dA | correct |
| (E1) | S, K absolutely continuous along a.e. orbit, zeta -> zeta^{-2} is a Lipschitz map S^2 -> S^2; Z_psi = iZ_phi | correct |
| (E3) | [B1], 5.4: {Z = z} is invariant, M connected, Z_lam not constant near x_1 | correct |
| normalization | zet_lam = 1/tau+(b_*+lam del)tau+...: Z_lam = q-2(b_*+lam del)q^2+... | correct |
| Z_lam(x_2) = oo | end points of different ends are different ([2], Lemma 10), so z_2 not 0; a small loop c of x_2 with Z_lam(c) near z_2 (not 0, oo) and Z_0(c) separating 0 and oo; the lift of c joins a with ja; zet_lam is continuous along the lift and stays in one of the two components of the preimage of the disc under zeta -> zeta^{-2}; but zet_lam(ja) = -zet_lam(a). The loop can be the same for Z_0 and Z_lam, since "most points x of U_s" are good for each of them | correct |
**Proposition 10: VALID; with Section 3 it gives Theorem E1 (a) and (c), second sentence.**
*Remark.* A shorter way to the area formula: on X^\N_2 K = kappa(S) with a 1-Lipschitz function kappa, so S -> S+lam kappa(S) is bi-Lipschitz for |lam| < 1; only S itself needs the argument with windows. Not necessary.
- 19:48: step 4 saved

### Step 5. Own numerical test of Theorem E1 (n054_ends_audit_hostile_2_code/two_discs.py)

Om = sphere without one or two closed discs, x_1 = 0, x_2 = oo, q = w; P, Q = h(w)/w^{1/2}, computed from Im P = const, Re Q = const on every circle (own least squares code, 150 terms per disc; boundary error 1e-14, third example 2e-8).

| Example | p-p' | centre c_* | R | (1/2pi) int|(P-Q)_phi|^2 |
|---|---|---|---|---|
| |w-1| < 0.8 | 2.00179264, imaginary part 1e-16 | 0.224015 | 2.00179264 | 2.00179264 |
| |w-1-0.3i| < 0.6 and |w+0.7-0.5i| < 0.5 | 1.12116446, imaginary part 3e-16 | -0.028529+0.028086i | 1.12116446 | 1.12116446 |
| |w-1-0.3i| < 0.9 and |w+1.1+0.2i| < 1.0 | 7.52630216, imaginary part 2e-15 | -0.344940+0.135687i | 7.52630216 | 7.52630216 |

*Lemma 9:* for 2 to 3 million random pairs of points of the double cover min(1-|K-K'|/|S-S'|) = 3e-3 to 5e-3 > 0. On the boundary: equality for two points of the same component (P-P' is real, Q-Q' is imaginary there), strict inequality for different components.
*Proposition 10:* for lam = 0, 0.5, -0.9i, 0.95e^{i} the boundary curves of zet_lam have total index 0 about 40 image points: injective. *(5.1):* the area omitted by zet_lam is pi del(1-|lam|^2) in all digits. So (b), (c), (0.3), (5.1) are confirmed for domains of connectivity 1 and 2 (4 boundary components on the double cover).
*Closed form for one disc |w-1| < r* (K, E: complete elliptic integrals of modulus r): c_* = 2+r^2/(1-r^2)-2(E/K)/(1-r^2), R = 2(1-E/K)/(1-r^2); it agrees with the computed p, p' in 10 digits for r = 0.5, 0.8, 0.9. It is equivalent to the classical disc for zg''(z)/g'(z), g univalent in |z| > 1, |z| = 1/r (centre 4(E/K)/(1-r^2)-4-2r^2/(1-r^2), radius 4(1-E/K)/(1-r^2)), which I quote from memory and do not prove; the source in Step 8 has a formula with elliptic integrals of another modulus.
- 19:50: step 5 saved

### Step 6. Section 5: proof of Theorem E2

| Point | My derivation | Result |
|---|---|---|
| (i) <=> (ii) | M is connected, so (N_e) holds for every embedding ([2], 5.1) and [2], Theorem 5(a), gives a finite measure; its only atom in C is x_1 when Z(x_2) = oo; x_1 is isolated AND eps is constant on V_+ [assumed in the 19:44 version only, see Issue 0], so C_r(nu)(0) is constant for small r and equal to -mc(Z)/A (0.1); after z -> az+b Z is in EMB; so "c(Z) = 0 for some Z in EMB" <=> |c_*| <= R by E1 | correct |
| (ii) <=> (iii) | |p+p'|^2-|p-p'|^2 = 4Re(p conj(p')), p-p' >= 0 | correct |
| (iv) | f = Z' o Z^{-1} = z+f_2z^2+...: c(Z') = c(Z)+f_2, so {f_2} = disc about c_*-c(Z), radius R; C(nu_Z)(0)/m = -c(Z) lies in it iff |c_*| <= R; the condition does not depend on Z ("one or every") | correct |
| (v) and (2.2) | P_A = AP_th with A = e^{-i th}, so A bet(A) = e^{-2i th}b(th); boundary term at |tau| = e: 2 int Re(Ae^{-ia})Re(bet e^{ia})da = 2pi Re(A bet), with Delta w_A = -Delta_A on the support of chi; max_w [2 int w Delta-D(w)] = D(w_A). So sup of the left side in (v) = 2pi Re(e^{-2i th}b(th)) = 2pi(Re(e^{-2i th}b_*)+del'); >= 0 for all th in [0,pi) (2th runs through all directions) iff |b_*| <= del' | correct |
| (5.1) | int|K_phi|^2 = pi del from (0.3); 2pi del(1-Re lam)-pi del|1-lam|^2 = pi del(1-|lam|^2) | correct; confirmed numerically |
| compact H | S^2 minus Z(M) has positive area for |lam_0| < 1; H compact in C minus {0}; a neighbourhood of 0 is free of H; f_mu is conformal near 0, f_mu(oo) = oo | correct |
| f_mu o Z in EMB | f_mu in W^{1,2}(S^2;R^3), dbar f_mu = 0 a.e. on Z(M): chain rule [B2], 1.2; change of variables; [B2], 4.1 (there for t 1_K, the proof is the same for mu in L^oo(H)) | correct |
| variation formula | z^2/(w^2(w-z)) = 1/(w-z)-1/w-z/w^2: dbar g = mu, g(0) = g'(0) = 0, g = O(z) at oo; coefficients of z^2, z^3: -(1/pi)int mu w^{-3}, -(1/pi)int mu w^{-4} | correct |
| implicit functions | F(s mu_1+t mu_2) is holomorphic in (s,t) (Ahlfors and Bers, normalization by a Moebius map), d_sF = -1/pi, d_tF = 0; so s(t) = O(t^2); w^{-3}, w^{-4} are linearly independent on a set of positive area, so mu_1, mu_2 exist | correct |
| different embeddings | third coefficient of f o Z = c_3(Z)+T(t), T'(0) = -1/pi (Z has second coefficient 0); T is injective near 0; elements of EMB with different expansions are not equivalent | correct |
| equality case | |c_*| = R > 0: 3.1 (c), one Z; R = 0 = c_*: EMB has one element | correct |
**Theorem E2: VALID** with the hypothesis "eps constant on V_+" (given Sections 1 to 3, which the other auditor has, and Theorem E1).
- 19:59: step 6 saved

### Step 7. Section 6: total charge 0, two atoms

| Point | My derivation | Result |
|---|---|---|
| cases (A), (B), (C) | the measure of L o Z depends, up to affine maps, only on a = L^{-1}(oo): a = x_2, a = x_1, or no end point; nu^ has the atoms x_1, x_2 only, so nu(C) = -m_2, -m_1, 0 | correct |
| Prop. 11 (a), sign at x_1 | L = 1/(z-a), Z = q+c_1q^2: L o Z = -(1/a)(1+q/a+(c_1/a+1/a^2)q^2+...): balanced iff c_1+1/a = 0, a = -1/c_1 (= m_1/bet_1 with bet_1 = -m_1c_1) | correct |
| Prop. 11 (a), coordinate at oo | Z = 1/Y, Y = kap(q_2+c_2q_2^2): L o Z = Y/(1-aY) = kap q_2+(kap c_2+a kap^2)q_2^2+...: balanced iff a = -c_2/kap | correct |
| (6.1) | a_1 = a_2 iff c_1c_2 = kap; as kap is not 0, c_1 and c_2 are not 0, so a is not 0 and not oo, that is, not an end point | correct |
| Prop. 11 (b) | c_2: Z -> 1/(kap Z) is a bijection of EMB onto the class with x_1, x_2 exchanged, so E1 applies. "Solution of the kind (C) iff 1 is a value of c_1c_2/kap" follows from (a) alone. Compactness of BB: Theorem E3, which is NOT in this text | (b) without the word "compact": correct; compactness: not checked (issue 1) |
| Prop. 12 | near x_2 the cover is a disc in tau_2 = q_2^{1/2} (Z has a simple pole in q_2), S, K have finite Dirichlet integral there, so they extend, odd, value 0; zet_lam^2 = e^2(q_2+2(g/e)q_2^2+...): kap = e^2, c_2 = 2g/e; (6.1) becomes (6.2); e is not 0 by injectivity | correct |
| variation of J | with g(z) = -(1/pi)int mu z^2/(u^2(u-z)): del c_1 = -(1/pi)int mu u^{-3}, del kap/kap = -(1/pi)int mu u^{-2}, del c_2 = -(kap/pi)int mu u^{-1}; so del J = (1/pi)int mu (u^2+a_2u+a_1a_2)/(a_1u^3) dA; square in t = u^{1/2} iff a_2^2 = 4a_1a_2 | correct |

**Tests (extremal.py, case_C.py, own programs).** Outside of |w-1| < r, q_1 = w, q_2 = 1/w; maximization over compositions of 12 slit maps and one straight slit (no use of P, Q).
(1) c_1: in 8 directions the maximum is never above the support function of the disc of Theorem E1 (differences -1e-14 to -0.11 for r = 0.8, -3e-14 to -2e-3 for r = 0.5; the circle itself is reached by the explicit maps Z_th).
(2) J, r = 0.8: widths 5.074, 5.349, 5.522, 5.582, 5.503, 5.351 in the directions 0, 30, ..., 150 degrees; smallest real part -1.913 at -1.913+-0.621i. This agrees with the numbers of the text (5.07, 5.58, two points): the range is not a disc. r = 0.5: support function <= 0.111, so |J| <= 0.12 is right.
(3) (6.2): r = 0.8 has the root lam = 0.76434; with a = 0.76568 the second Taylor coefficient of 1/(Z_lam-a) is 0 at BOTH ends (1e-13, 2e-15), so (6.1), (6.2) and their signs are right. r = 0.6, 0.5: no root with |lam| <= 1. Two discs (third example of Step 5): root |lam| = 0.371, both coefficients 0 up to 4e-14. For r = 0.8 the family |lam| <= 1 has min Re J = -1.55, all maps -1.91: so (6.2) is sufficient, not necessary, as the text says.
**Section 6: VALID WITH FIXES (references to a missing Theorem E3; credit).**
- 20:00: step 7 saved

### Step 8. Short literature search (credit of Theorem E1 for plane domains)

*Found, and read in the places named:* G. M. Golusin, Ueber die Verzerrung bei schlichter konformer Abbildung mehrfachzusammenhaengender Bereiche (Russian, German summary), Mat. Sbornik 2 (44) (1937), no. 1, 37-64, Sections 7 to 10. For a domain B of finite connectivity with oo in B he takes the double cover of B branched at z and oo, its two parallel slit maps with their coefficients (his p*, q*), and proves in (75), (77), (80): *for fixed z the numbers f''(z)/f'(z), f univalent in B, f(oo) = oo, lie in the disc |w-4p*| <= 4|q*|, and this disc is the exact range*; equality only for the squares of slit maps, (76). With c = f''(0)/(2f'(0)) this is Theorem E1 (a) to (c) for plane domains of finite connectivity, with the same double cover and the same two linear problems. (91) is the same for f(z), f = zeta+gamma/zeta+... (the form in 6.2 of the text); 3) there is the outside of a circle, with elliptic integrals. That every number of the disc is attained is shown there by a deformation argument, not by a contraction.
*Also:* H. Groetzsch, Ueber die Verschiebung bei schlichter konformer Abbildung schlichter Bereiche, I: Ber. Verh. Saechs. Akad. Wiss. Leipzig, Math.-Phys. Kl. 83 (1931), 254-279; II: 84 (1932), 269-278 (only cited by others; not seen). I. Lind, Some problems related to iterative methods in conformal mapping, Ark. Mat. 7 (1967), Theorem 3.9: existence and uniqueness of the slit maps along confocal coaxial parabolas, by the double cover branched at 0 and oo.
So 6.2 can and should be replaced by an exact credit (issue 2).
- 20:02: step 8 saved

## 2. Issues, with complete texts

**Issue 0 (first version only: the statement of Theorem E2 is false as written; settled in the 19:44 version).** An isolated end is defined in 0.1 by (M,iota) alone. If eps has infinitely many jumps in V_+, the atom at x_1 is not isolated in supp nu, (0.1) does not hold, and (i) can fail although (ii) is true; example in Section 6. *Text:* in Theorem E2 "let x_1 be isolated and eps constant on V_+"; in Section 6 "let eps be constant near those ends that are isolated". This is what the 19:44 version says.

**Issue 1 (first version: missing references; settled in the 19:44 version by the reference to constructor_A_ends2.md and by Section 7; the text for (b) below remains an optional improvement, since the criterion does not need compactness).** Theorem E3 is quoted in Proposition 11 (b), in its proof and in 6.1, and announced in the title ("compactness"), but it is not in the text; there is no "last section" with the status. No proof of E1, E2, Proposition 11 (a) or 12 uses E3. Texts:
- *Title:* "# N054, isolated ends: the criterion for two ends (disc theorem)".
- *Line 5:* replace "*Status: see the last section.*" by "*Status: written by one constructor; hostile audits 1 (Sections 0 to 3) and 2 (Sections 4 to 6) of 30 December 2026.*"
- *Proposition 11 (b):* "(b) c_1 and c_2 fill closed discs (Theorem E1; for c_2 replace Z by 1/(kap Z), which exchanges x_1 and x_2). There is a solution of the kind (C) if and only if the set {c_1c_2/kap : Z in EMB} contains the number 1. [By the compactness theorem for embeddings (Theorem E3, separate text; not used here) the set BB of the triples (c_1,c_2,kap) is compact in C^3 and 0 is not a value of kap; so this set is compact, too.]" *Its proof:* "(b) follows from (a) and Theorem E1. QED"
- *6.1, last sentence:* "Case (C) is therefore treated together with three and more ends in a separate text."

**Issue 2 (to be fixed; credit).** Replace 6.2 by: "**6.2. Known cases.** For plane domains of finite connectivity, without the flat structure, Theorem E1 is classical: G. M. Golusin, Ueber die Verzerrung bei schlichter konformer Abbildung mehrfachzusammenhaengender Bereiche (Russian, German summary), Mat. Sbornik 2 (44) (1937), no. 1, 37-64, Sections 7 to 10. For fixed z he considers the numbers f''(z)/f'(z) of the functions f that are univalent in the domain with f(oo) = oo; by the two parallel slit maps of the double cover that is branched at z and oo he shows that they fill a closed disc, and that every boundary point belongs to one f up to affine maps. He refers to H. Groetzsch, who treated related problems from 1931 on (Ueber die Verschiebung bei schlichter konformer Abbildung schlichter Bereiche, Ber. Verh. Saechs. Akad. Wiss. Leipzig, Math.-Phys. Kl. 83 (1931), 254-279, and 84 (1932), 269-278; not looked up). The slit maps along confocal parabolas are also in I. Lind, Ark. Mat. 7 (1967), Theorem 3.9. New here: surfaces of measures (no open set is needed; for plane domains this includes infinite connectivity), an end x_2 that need not be isolated, the proof by the contraction (Lemma 9) that every number of the disc is attained, and the criterion (Theorem E2)."

**Issue 3 (cosmetic; Lemma 9).** Insert after the first sentence of the proof: "S and K have values in C along a.e. orbit: the only pole of S is the centre tau = 0 of the end x_1, where W = 2m log tau is infinite, so no orbit reaches it in finite time."
**Issue 4 (cosmetic; Proposition 10, bracket on windows).** Replace "The same for Q." by "The same for Q, with its own numbers b_r, in the same windows. For most (s,t) the branch of the root does not change in the window, by (c) in the proof of Lemma 8."
**Issue 5 (cosmetic; Proposition 10, last sentence).** Add: "[the small loop can be chosen good for both embeddings Z_0 and Z_lam, since for each of them it exists for most starting points far out in the end ([2], 1.2)]".
**Issue 6 (cosmetic; Section 5).** After "f_mu o Z is in EMB ([B2], 4.1" add: "; there for mu = t 1_K, the proof for mu in L^oo(H) is the same: f_mu is in W^{1,2}(S^2;R^3), dbar f_mu = 0 a.e. on Z(M), so the chain rule [B2], 1.2, and the change of variables give (E1), (E2)".
**Issue 7 (cosmetic; "In plain words", also in the 19:44 version).** Replace "A solution nu with one atom and total charge not 0 belongs" by "A solution nu with exactly one atom, isolated in supp nu, and total charge not 0 belongs", and "up to z -> az" by "up to z -> az+b" [f(0) = 0 fixes the position of the atom].
**Issue 8 (to be fixed; one reference, also in the 19:44 version).** Section 5, (i) <=> (ii): after "holds at x_1" insert "[M is connected, so (N_e) holds for every embedding ([2], 5.1), and every Z in EMB gives a finite measure, [2], Theorem 5 (a)]". In the same line replace "since x_1 is isolated" by "since the atom at x_1 is an isolated point of supp nu", and in the proof of Proposition 11 "since the ends are isolated" by "since both atoms are isolated points of supp nu". Section 7, "Quoted without proof", [2]: add "3.2, 5.1, (0.2), (0.4)". After the audits replace "*Not checked by anybody else:* everything." by the result of the two audits.

## 3. The points that decide the validity

1. *One null set for all lam (Lemma 8).* In [1], Lemma 1 and 1.3, the base point x_0 has to be typical only for (S), for the approximate continuity of t -> Z(phi_. psi_t x_0) at t = 0, for the agreement of the values of Z along phi and psi, and for (E1). For Z = (S+lam K)^{-2} all this follows from the same properties of the ONE map +-(S,K), uniformly in lam. The pole of Z_lam can lie anywhere on the orbit; only the value at the point considered is moved to 0 by a rotation.
2. *Contraction (Lemma 9).* r = (K(a)-K(b))/(S(a)-S(b)) is continuous along a.e. orbit of a, and |r| = 1 would mean zet_lam(a) = zet_lam(b) for lam = -1/r, |lam| = 1. So {|r| < 1} is invariant; near x_1 r -> 0; the double cover is connected. Hence |r| < 1 a.e., and S+lam K is injective for |lam| < 1: |S-S'| = |lam||K-K'| forces S = S', K = K'.
3. *Criterion.* If eps is constant on V_+, then C(nu_Z)(0) = -mc(Z) (this is where the hypothesis is needed); c runs through exactly the disc |c-c_*| <= R; so 0 is a value iff |p+p'| <= p-p'. For |c_*| < R the balanced Z_lam omits the area pi del(1-|lam|^2) of the zeta-plane, and quasiconformal variations on this set give uncountably many other solutions.

## 4. Does it answer the question of the sheet? Novelty

*The question.* The source asks for a description of the finite measures with C(nu) = 0 nu-a.e. The list by surfaces with a sign leaves one equation at every atom, and it was not known which surfaces have a balanced embedding. Theorem E2 answers this for exactly one atom, isolated in the support, and nu(C) not 0: two linear boundary value problems give a disc, and the answer is yes iff 0 is in it. *My remark (not in the text, not audited):* this contains the POSITIVE measures with exactly one atom, isolated: for them nu(C) > 0, and all embeddings of the surface of e^{i theta}nu give again e^{i theta} times positive measures, because the charges on the jumps of eps do not depend on the embedding ([2], Theorem 5 (a)). *Still open:* two atoms with nu(C) = 0 (only (6.1) and the sufficient condition (6.2)), three and more ends, atoms that are not isolated. For infinitely many atoms there is no Borel criterion for complex measures (Theorem C2 of target -10); so a criterion of this kind can exist only for special classes.
*Novelty.* See Step 8: the disc for plane domains is due to Golusin (1937), after Groetzsch. I found no earlier text for surfaces that belong to measures, for ends that are not isolated, or for the criterion (one short search).
- 20:02: sections 2 to 4 saved
- 20:03: verdict table saved
- 20:04: proofread, finished

## 5. Quotations and what was not checked

Compared with the published files: [1], (S), 1.2, Lemmas 0, 1, 1.3; [2], Lemma 10, 1.2, 1.3, Theorem 5 (a), (c), (0.2), (0.4), 5.1; [B1], 5.4; [B2], (0.1), 1.2, (3.2), 4.1; [Co], Lemma 13.4 (b), Proposition 13.8 (the same disc theorem for a pole at oo, S+lam T, omitted area (pi s/2)(1-|lam|^2)): all quoted correctly. *Not checked:* Sections 1 to 3 only by one reading (no objection); Theorem E3 (not in the text); Federer 3.1.8, 3.2.3 and the theorem of Ahlfors and Bers are used as known; "the range of J is not a disc" is numerical, here and in the text.
- 20:04: section 5 saved, finished

## 6. The version of 19:44 PT (md5 c1b9a18a943cc2d64242030c282077c2)

I compared the two files line by line (diff). Changed: lines 3, 5, 8, 16, 33, 118, 125, 130; new: Section 7. All other lines, in particular all of Sections 1 to 5 (also Lemmas 8, 9, Proposition 10, the proof of Theorem E2) and 6.2, are identical.

| Line | Change | My check |
|---|---|---|
| 3, 125, 130 | title without "compactness"; Theorem E3 is now quoted from constructor_A_ends2.md | right as a reference; I have not seen that file; settles Issue 1 |
| 5 | status; nu is first multiplied by e^{i th} | right: q = exp((1/m)int Cc nu dz), C(nu)(0)/m, "nu is a solution" do not change |
| 8 | "and with x_2 at oo ... up to z -> az" | right idea; it should be z -> az+b (Issue 7) |
| 16 | x_2: an isolated end, or an end in the sense of [2] for some branch | right. The end points differ also if x_1, x_2 are ends for different branches: Z(V) is a punctured neighbourhood of Z(x_1) up to a null set, Z is injective, and the half-orbits of x_2 stay outside of V |
| 33 | Theorem E2: "eps constant on V_+" | necessary, see below; sufficient: Lemma 1 (b) then applies to every Z in EMB [if eps = -1 on V_+, exchange V_+ and iota V_+, which changes the sign of m] |
| 118 | Section 6: "eps constant near those that are isolated" | necessary and sufficient in the same way for (A), (B), and at both ends for (C), Propositions 11, 12 |
| Section 7 | list of quoted texts, tests, points to attack | the list is nearly complete (Issue 8); "K-conj(S) constant on every hole" agrees with my test in Step 5 (|S-S'| = |K-K'| on one boundary component). I did not run the programs in code_A/ |

**Why the hypothesis is needed (counterexample to Theorem E2 as written in the first version).** Let m have Re m, Im m not 0, F_0 = m/z: the surface is a cylinder with the two isolated ends 0 and oo, q = z, all embeddings are Moebius maps, EMB = {z}, P = Q = 1/tau, p = p' = 0; so (ii), (iii), (v) are true. Let r_k = 16^{-k}, rho_k = r_k^{3/2}/4, D_k the disc of radius rho_k about r_k, and change the sign on the D_k: F = -m/z in the D_k, F = m/z elsewhere. The new sign has finite variation, since int_{dD_k}|F||dz| = 2 pi|m|rho_k/r_k(1+o(1)) is summable; so (M,iota) with this sign has again exactly the two ends 0, oo ([2], 3.6). The measure is nu = m del_0+sum_k nu_k, nu_k = (m/(pi i))dz/z on dD_k, a finite measure with C(nu) = 0 at all inner points of the circles. For r between the discs C_r(nu)(0) = 0, but for r = r_k
 |C_r(nu)(0)| = (2|m|/(pi r_k)) sin(alpha_k), alpha_k about rho_k/r_k, that is about 2|m|rho_k/(pi r_k^2) = |m|/(2 pi r_k^{1/2}) -> oo.
So the limit in (0.2) of [2] does not exist, nu is not a solution, and as EMB has only one element, (i) is false. (sign_jumps.py: |C_r(nu)(0)| = 0.66, 2.66, 10.6, 42.5, ... at r = r_1, r_2, ..., and 1e-12 or less between the discs.)

**Result.** Everything in Steps 2 to 8 holds for the 19:44 version, too; Step 6 (first row) and Step 7 use exactly the hypothesis that was added there. Theorem E1 does not contain eps and is not affected. Open points of the 19:44 version: Issue 2 (credit), Issue 8 (reference), Issues 3 to 7 (cosmetic).
- 20:10: section 6 (19:44 version) saved, finished
