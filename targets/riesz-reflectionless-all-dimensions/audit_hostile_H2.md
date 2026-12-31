Curated by Paata Ivanisvili

# N047/N052, Theorem H2 (every d >= 3, 1.3712 <= s <= 1.4012): hostile audit

Target: `n047_H2_audit_version/constructor_H_all_d_2.md` (md5 bbc3e420c2e0704dfaeed7fa471200eb), with `constructor_H_all_d.md` (md5 e60be8c2382ed6544cd4f7d493f52754, audited in `n047_H_audit_hostile.md`) and programs `code_H_all_d_2/`. Started 30 December 2026, 16:02 PST.
Role: hostile auditor. No blind report was read. Programs: `n047_H2_audit_hostile_code/`. Verdict words: VALID / VALID WITH FIXES / GAP / FALSE.

## Verdicts

**Overall: Theorem H2 is VALID** (computer-assisted, given [CI] and [H1]). No gap, nothing false. The text needs one correction for reproducibility (issue 1) and some cosmetic additions.

| claim | verdict |
|---|---|
| form (1.2), (1.4), positivity of the new A in every dimension | VALID |
| Lemma 7; admissibility of the new kernel in Theorem R (k = 2, every d >= 3) | VALID |
| Proposition B (copositive matrix; used only for m >= 0) | VALID |
| Section 3 (limits at x, 0, infinity) | VALID |
| Lemma 8 (passage to (1.1), dl = 2Q-2q) | VALID |
| verify_B.cpp, endsB.h | sound (read line by line) |
| certificates B3 (contains s = 7/5) | VALID: run completely by me, 215/215 tasks; matrices and end constants also by own rigorous programs |
| certificates B2 | VALID: run completely by me with the task list of issue 1, 264/264 tasks; matrices and end constants also by own rigorous programs |
| Theorem H2; 1 < s <= 1.4012 for every d >= 3 | VALID |
| reproducibility: `runB.sh` for B2 | VALID WITH FIXES (issue 1) |

## Log of the audit (step - what I checked - result)

### Step 1. The form and Lemma 7 (attack point 1)

* *P_x is the G_5-term.* a(e_1,y) = |y|^(dl-e)k(y); a(y,e_1) = |y|^(-al)k(y/|y|^2) = |y|^(-e)k#(y), because k depends only on |y| and |y-e_1| (point of modulus 1/|y| at the same angle). With c' = int |z|^(dl-e)|z-x|^(-2Q)dmu one gets int int Phi(e_1,y;z)dmu dmu = P_x[m]. Degree of Phi: 2(dl-e)-al-2Q = -(s+s'+2e) = -A by the choice of al. Phi(y,x;z) = -Phi(x,y;z). Correct.
* *Condition (M), own derivation* (A = 3D, b = A-2sg = 2e; a is C^1 on (R^d minus {0})^2, homogeneous of degree -al+dl-e; a(x,y)-a(y,x) vanishes for y = x).
  Bounds: comparable |x|, |y| ~ M_1: |a| <= C M_1^(-al+dl-e), |a(x,y)-a(y,x)| <= C|x-y|M_1^(-al+dl-e-1). |y| < |x|/8: |a(x,y)| <= C|x|^(-al+dl-e)(|x|/|y|)^(e-dl), |a(y,x)| <= C|x|^(-al+dl-e)(|x|/|y|)^(al-2Q).
  (I) r = |x-y|: |Phi| <= C R^(2dl-2e-al)r_2^(-2Q)(r/r_2); 2dl-al = 2Q-2sg < 0 and r_2 <= 2R, so this is <= C R^(-b)r_2^(-2sg)(r/r_2) = C R^(-b)(r r_2)^(-sg)(r/r_2)^(1+sg). r = |y-z| or |x-z|: <= C R^(-b)r_2^(2Q-2sg)r^(-2Q) = C R^(-b)(r r_2)^(-sg)(r/r_2)^(sg-2Q); needs 2Q < sg.
  (IIa) z small: C R^(-A)(R/R_1)^(e-dl); y small: C R^(-A){(R/R_1)^(e-dl)+(R/R_1)^(al-2Q)(R/|x-z|)^(2Q)}; x small: the same with |y-z|.
  (IIb) z far: C R^(-theta)R_2^(theta-A)(R_2/R_1)^tau, theta = e-dl+2Q (no cancellation is needed, since theta > s); x far: theta = al for a(x,y)|y-z|^(-2Q)|z|^(dl-e), theta = e-dl+4Q for the other part, with the factor (R_2/|y-z|)^(2Q) or (R_2/R_1)^tau; y far: antisymmetry.
  So tau = max(e-dl,al-2Q), e_0 = max(s,2Q) < sg, and the five conditions (1.3) are exactly what is needed. Values at the limit: 2Q = 4-2s < 2 = sg; e-dl = (5s-6)/2 < s; al-2Q = 2s-2 < s; e-dl+2Q = (s+2)/2 > s; al = 2 > s: all strict for 6/5 < s < 2, so they hold nearby. **Lemma 7 is VALID.**
* *Admissibility.* The kernel is Sym(G_2+Phi_[H1]+Phi): G_2 and Phi_[H1] (H = 0) satisfy (M) by [H1] audit, Step 4 (every d >= 3); (M) may be satisfied by each term with its own exponents. The triple integral of Phi is 0 by antisymmetry (absolute convergence: Lemma 3.2 of the reduction). Lemma 5.1 of the reduction needs |Phi| <= C|y-z|^(-e_1), e_1 < sg, on compact sets: here 2Q < sg. (P) is used only for rho >= 0. So the reduction applies in every d >= 3.
* (1.4): correct; A(y,z) is the symmetrization of k(y)|y|^dl|z|^dl|y-z|^(-2Q). A >= 0: Lemma 2 of [H1] with the exponent Q <= 1 both in k and in D, applied to |y|^dl nu (support away from 0). In the additional dimensions |z|^2 = z_1^2+h^2 is constant on the spheres S_k, so Lemma 3 of [H1] holds for the new A. VALID.

### Step 2. Proposition B (attack point 2)

* Recomputed: with (c,c') = al g^i+be g^j, sigma = al sigma_i+be sigma_j: Q_x[m] >= al kp^i.(c,c')+be kp^j.(c,c')-A[sigma] = M_11al^2+2M_12al be+M_22be^2. The step int S_j dm >= 0 needs m >= 0 and al, be >= 0. Since m >= 0 gives c, c' >= 0 (both > 0 if m is not 0), only al, be >= 0 occur: copositivity is the right condition, and the theorem is used only for m >= 0 (as in the reduction). A positive definite matrix is not needed.
* The four vectors (1,0), (1,0.9), (1,2), (0,1) cover all ratios c'/c in [0,oo]. omega_0: c <= al+be because g_0 <= 1. Strict copositivity of a 2x2 matrix is M_11, M_22 > 0, M_12 > -(M_11M_22)^(1/2). Correct.
* Lemma 4 of [H1] is needed for al sigma_i+be sigma_j: same class of test charges; the tail at x may have a negative weight (the energy is quadratic, (3.3) does not use the sign). Tail at 0 with weights h^(a_2), a_2 = 2-s/2: potential converges (a_2 > 0, a_2+dl = 3-3s/2 > 0), energy converges (2a_2-2q = 1 > 0, 2(a_2+dl)-2Q = 2-s > 0). **Proposition B is VALID.**

### Step 3. Section 3, the ends (attack point 3)

Limit values: q+dl/2-Q = 0, q-Q = (s-1)/2, e-al+2Q = -s/2.
* k#(y) = |y|^(-s/2)sum C_i((1-a_iy_1)^2+a_i^2|y_perp|^2+tau_i|y|^2)^(-Q): correct (e-al = 3s/2-4, plus 2Q).
* *At x.* K_1 and B(x) = 0 as in [H1]; new terms: potential of the second part (bounded, Q < 1, also for the tail) and -kp_2|y|^dlX^(q-Q) = O(|y-x|^(s-1)). So X^qS_j -> K_1. Correct for both signs of w_T, kp_2.
* *At infinity.* The second part has the decay |y|^(dl-2Q) = |y|^(-2q), so sum w_k|zeta_k|^dlk(zeta_k)+w_T int k(1,sqrt tau)(1+tau)^(dl/2)dtau, -kp_1/(2q) and -kp_2 enter K_inf. Relative errors: k#: |y|^(-(1-s/2)); G_0: |y|^(-s/2); K0-part: |y|^(-2(s-1)), |y|^(-1); k(y)-part: |y|^(-2Q). Correct.
* *At 0, g_1 > 0.* Tail: 2dl+a_2-2Q = -s/2, so its second part balances -g_1 sum C_i|y|^(-s/2). F_0 depends only on |y|, F_0(rv) = F_0(v); sum over k in Z converges since 0 < a_2+dl = 3-3s/2 < 2Q = 4-2s. K0-part of the tail: a_2-2q = s/2-1 < 0 < a_2, so it is O(|y|^(s/2-1)), that is O(|y|^(s-1)) after normalization. kp_2psi and the second part of the other rings: O(|y|^dl), normalized O(|y|^(1-s/2)). Correct.
* *At 0, g_1 = 0.* No tail; leading order |y|^dl; the bounded terms give O(|y|^(s-1)). Correct.
* Constants of mode O recomputed: E1 = 2w_aL_kh_0^(s/2)/(1-r^(s/2)) (|k(y)-k(0)|+|k(0,h)-k(0)| <= 2L_kD, D^(1-2Q) <= h^(1-2Q) as 2Q > 1); E2 = 2w_ak(0)h_0^(-c)r^c/(1-r^c), c = 1-s/2; E3 = w_aC_0(1/(1-r^(a_2))+1/(1-r^c)), C_0 = 1.1(2p+p/q): correct (15.1D <= 0.1C_0 for D <= 0.001). Modes X, I: the additional terms and their signs are correct.

### Step 4. verify_B.cpp, endsB.h read line by line (attack point 4)

* iv.h is the file audited in [H1] (same md5). load() checks w_a > 0 if and only if g_1 > 0, r > 1/2, h_0 <= 0.001, T_0 < 0.001.
* *Sn, Sbox:* K0-part as in verify_A (checked there); second part |y|^dl{k(y)U0+U1+w_Tf(k(y)+k_T)J_Q}: for w_T >= 0 k and |zeta|^dl on the tail are replaced by their minimum, for w_T < 0 by their maximum: lower bound of S in both cases. Weights W^(-(s-s_m)/4), W^(-(s-s_m)/2), |zeta|^dl, h^(a_2), h^(a_2+dl); remainder k >= 70 with total weights for both exponents; signs of the s-derivatives of the weights are constant. Correct.
* *Mode M:* bilinear energies, both tails at 0, tails at x (closed form for K0, interval for k and |zeta|^dl; the integrals are enclosed also for the s-derivatives), self energy e_0(q)+second part. M_12 is bounded below; if this bound is negative, M_12^2 < M_11M_22 is tested with lower bounds of M_11, M_22: sufficient for strict copositivity for every s in the part. Remainder: |K0| <= 2D^(-2q), (1/2)(k+k') <= k(0)+1: correct, about 10^(-10).
* Second certificate: same rings, T_0, h_0, r, k are compared. Correct.
**No error found.** Coverage of the logs: Step 7.

### Step 5. Own numerical tests

* `own2.h` (quadruple precision, own unsymmetrized formula, general s, s', e, Q, dl) against `verify_B` (mode P): 8 certificates, 250 random points each, |y-x| >= 2^(-34), 2^(-40) <= |y| <= 2^27: no value outside the enclosures (for |y| < 1/16 with a tail at 0 the program prints the value without the midpoint remainder; differences <= 1.3e-5 there).
* Own closed form for the self energy of the tail at x: -int_0^oo u kk(u)du = (2/q)int_0^oo F_0(w)dw; equal to e_0(q) in 10 digits.
* The midpoint remainder: at all 54 points where my value lies outside the printed interval, own < program and the difference is at most the remainder EXTRA that the program subtracts.
* Containment test (`containB.cpp`: the Taylor enclosures of `verify_B` on random cells against own S at random (y,s) in cell x part of the interval of s, corners included): 3200 tests for the 8 certificates, no violation; in 693 accepted cells own S is never below the accepted lower bound; largest ratio (deviation)/(bound) 0.824.
* Direct minimization of Q_x[m] over m >= 0 with u(x) = 1 and fixed c' = lam, WITHOUT test charges (`qpB.py`: rings, infinite dimension, 1128 rings; `qpB4.py`: true dimension d = 4, 985 spheres): the minima over lam lie near lam = 1.5: 0.0297, 0.0265, 0.0215 for s = 1.3712, 1.3812, 1.3962 (rings), 0.0455, 0.0348 for s = 1.3712, 1.4012 (d = 4). For all eight lam in [0.3,3] the minimum is far above the lower bound of Proposition B computed from own matrices (0.0007 to 0.0030 for lam in [0.9,2]). The new matrix A(.,.) is positive definite in all cases. No contradiction to Lemma 7, Proposition B or the certificates.

**Own programs for the tight modes** (`tight.py`, `matT.py`: ball arithmetic (Arb), own formulas, Taylor in s with enclosed second derivative; so these are proofs for ALL s of the interval, independent of `verify_B.cpp`; the certificate files are the only common input; the rings k >= 60 of the tail at 0 are omitted in K_1, where they contribute less than 10^(-20), and are positive in K_inf and F_0; in the matrices they are estimated by 6*10^(-6)). The error terms of the end regions are checked only by the comparison in the second table:
| file | K_1 (end x) >= | K_inf >= | F_0 (end 0) >= | author: K_1, K_inf, F_0 >= |
|---|---|---|---|---|
| B2_0 | 0.587715 | 1.617301 | - | 0.587436, 1.617300, - |
| B2_a | 0.003230 | 0.014581 | 0.001588 | 0.003218, 0.014581, 0.000811 |
| B2_b | 0.015456 | 0.021417 | 0.029310 | 0.015438, 0.021416, 0.027294 |
| B2_i | 5.514715 | 0.804575 | 0.715574 | 5.514662, 0.804549, 0.706685 |
| B3_0 | 0.611158 | 1.668177 | - | 0.611065, 1.668177, - |
| B3_a | 0.042970 | 0.015706 | 0.002832 | 0.042966, 0.015706, 0.002321 |
| B3_b | 0.005300 | 0.023507 | 0.040688 | 0.005296, 0.023507, 0.039304 |
| B3_i | 5.106139 | 0.805778 | 0.732862 | 5.106126, 0.805769, 0.726995 |

Values of the normalized S on the borders of the end regions (own quadruple precision, 5 values of s, 65 angles; `endsown.cpp`), to be compared with the verified bounds in the table of the text:
| file | X^qS, \|y-x\| = 2^(-34) | S at 0, \|y\| about 2^(-40) | W^qS, \|y\| = 2^27 | verified in the text |
|---|---|---|---|---|
| B2_0 | 0.584745 | 3.038328 | 1.617300 | 0.575282, 2.998166, 1.617294 |
| B2_a | 0.003223 | 0.002048 | 0.014512 | 0.001249, 0.000412, 0.014497 |
| B2_b | 0.014974 | 0.030481 | 0.021264 | 0.010808, 0.026290, 0.021231 |
| B2_i | 5.510915 | 0.720475 | 0.804500 | 5.505416, 0.702573, 0.804452 |
| B3_0 | 0.605637 | 3.206185 | 1.668176 | 0.594891, 3.180301, 1.668172 |
| B3_a | 0.040970 | 0.003177 | 0.015620 | 0.038094, 0.001994, 0.015604 |
| B3_b | 0.005280 | 0.041584 | 0.023317 | 0.003660, 0.038464, 0.023283 |
| B3_i | 5.097673 | 0.736352 | 0.805684 | 5.093172, 0.723771, 0.805655 |

### Step 6. Lemma 8, passage to (1.1) (attack point 3)

General parameters: s' = 4-s-eta, e = (3s-4)/2+eta, Q = 2-s, dl = 2Q-2q = 1-s+eta. Then al = 2+eta, j_0 = al-e-2Q = s/2 exactly, a_2 = 2Q-2dl-j_0 = 2-s/2-2eta, q-Q = (s-1-eta)/2.
* (1.1) of [H1] holds for small eta > 0: s' < 4-s, s'+2e = 2s+eta > 2s, e > 0. (1.3) is open and strict at eta = 0.
* At x: the bracket of each ring vanishes for all (p,q) (as n_0 = p-q); the tail with the density (tau/T_0)^((p+q)/2-1) is critical for the perturbed exponents; new terms O(|y-x|^(s-1-eta)) and bounded. Uniform.
* At infinity: dl-2Q = -2q for every eta, so kp_1phi_x, kp_2psi and the second part of A keep the same decay: this is why dl is tied to q. k#: relative exponent e-al+2q = s/2-1-eta < 0. Uniform.
* At 0: g_1 > 0: k# and the tail have the same exponent -j_0; F_0 stays periodic in log|y|; other terms |y|^(j_0+dl), |y|^(a_2-2q+j_0) = |y|^(-dl), |y|^(j_0): exponents near 1-s/2, s-1, s/2, all > 0. g_1 = 0: leading order |y|^dl. Uniform.
* Energies: continuous (a_2+dl > 0, 2a_2-2q > 0, 2(a_2+dl)-2Q > 0 are strict; the self energy of the tail at x is w_iw_jT_0^(2-p-q)(2/q)int_0^oo F_0(w)dw+...). The set of strictly copositive matrices is open.
**Lemma 8 is VALID.** (As in [H1], eta must be small depending on s.) Numerical test: see the table below.

**Scans of the normalized S_j at the limit values** (own program, 8810 points per line, |y-x| from 2^(-70), |y| from 2^(-70) to 2^70); points with S_j <= 0: 0 in all 24 scans:
| file | s | near x | near 0 | middle | far | limits at x, 0, infinity |
|---|---|---|---|---|---|---|
| B2_0 | 1.3712 | 4.7610e-01 | 2.2632e+00 | 5.0965e-01 | 1.3486e+00 | 0.587723, 3.038550, 1.644407 |
| B2_0 | 1.3812 | 4.7978e-01 | 2.3250e+00 | 4.9908e-01 | 1.3400e+00 | 0.651011, 3.045514, 1.630944 |
| B2_0 | 1.3912 | 4.8150e-01 | 2.3826e+00 | 4.7710e-01 | 1.3306e+00 | 0.717615, 3.052346, 1.617301 |
| B2_a | 1.3712 | 2.0347e-03 | 1.9938e-03 | 1.9590e-03 | 2.3138e-03 | 0.005728, 0.002035, 0.014581 |
| B2_a | 1.3812 | 2.2754e-03 | 3.4756e-03 | 2.3972e-03 | 2.1517e-03 | 0.004511, 0.004470, 0.014620 |
| B2_a | 1.3912 | 1.9971e-03 | 4.9152e-03 | 1.9674e-03 | 1.9970e-03 | 0.003230, 0.007007, 0.014661 |
| B2_b | 1.3712 | 1.7813e-03 | 1.9750e-03 | 1.9711e-03 | 2.2671e-03 | 0.022259, 0.030471, 0.021417 |
| B2_b | 1.3812 | 2.2713e-03 | 4.7788e-03 | 2.5893e-03 | 2.1286e-03 | 0.019022, 0.036789, 0.021764 |
| B2_b | 1.3912 | 1.9694e-03 | 7.5854e-03 | 1.9847e-03 | 1.9887e-03 | 0.015456, 0.043374, 0.022126 |
| B2_i | 1.3712 | 5.9708e-01 | 6.0889e-01 | 6.0572e-01 | 6.0801e-01 | 5.514717, 0.720694, 0.804576 |
| B2_i | 1.3812 | 6.2628e-01 | 6.0784e-01 | 6.0945e-01 | 6.5099e-01 | 5.537348, 0.748550, 0.846743 |
| B2_i | 1.3912 | 6.5558e-01 | 5.9996e-01 | 6.0442e-01 | 6.9453e-01 | 5.560567, 0.777584, 0.889570 |
| B3_0 | 1.3912 | 4.9209e-01 | 2.5055e+00 | 5.0327e-01 | 1.3689e+00 | 0.611160, 3.206314, 1.682634 |
| B3_0 | 1.4000 | 4.9271e-01 | 2.5553e+00 | 4.9200e-01 | 1.3601e+00 | 0.668007, 3.212504, 1.669922 |
| B3_0 | 1.4012 | 4.9234e-01 | 2.5619e+00 | 4.8818e-01 | 1.3589e+00 | 0.675958, 3.213339, 1.668177 |
| B3_a | 1.3912 | 1.3057e-03 | 1.2680e-03 | 1.2959e-03 | 1.3566e-03 | 0.042969, 0.003184, 0.015706 |
| B3_a | 1.4000 | 1.5977e-03 | 2.6388e-03 | 1.4024e-03 | 1.3558e-03 | 0.043310, 0.005387, 0.015740 |
| B3_a | 1.4012 | 1.2914e-03 | 2.8224e-03 | 1.2860e-03 | 1.2990e-03 | 0.043356, 0.005694, 0.015745 |
| B3_b | 1.3912 | 1.0998e-03 | 1.2974e-03 | 1.2456e-03 | 1.3876e-03 | 0.008287, 0.041643, 0.023507 |
| B3_b | 1.4000 | 1.3676e-03 | 3.9601e-03 | 1.5367e-03 | 1.3102e-03 | 0.005672, 0.047617, 0.023810 |
| B3_b | 1.4012 | 1.1415e-03 | 4.3232e-03 | 1.2777e-03 | 1.2938e-03 | 0.005300, 0.048449, 0.023853 |
| B3_i | 1.3912 | 5.7732e-01 | 5.8778e-01 | 5.8713e-01 | 5.9253e-01 | 5.106140, 0.736909, 0.805779 |
| B3_i | 1.4000 | 6.0187e-01 | 5.8336e-01 | 5.8655e-01 | 6.2925e-01 | 5.123944, 0.762218, 0.840890 |
| B3_i | 1.4012 | 6.0523e-01 | 5.8203e-01 | 5.8508e-01 | 6.3429e-01 | 5.126395, 0.765742, 0.845717 |

**Own matrices of Proposition B** (quadruple precision; M_11, M_12, M_22 for the pairs (0,a), (a,b), (b,i)):
| interval, s, eta | (0,a) | (a,b) | (b,i) |
|---|---|---|---|
| B2, 1.3712, 0 | 0.010000, 0.000100, 0.000721 | 0.000721, 0.001283, 0.003004 | 0.003004, 0.030368, 0.337632 |
| B2, 1.3812, 0 | 0.124530, 0.003300, 0.000997 | 0.000997, 0.001295, 0.002193 | 0.002193, 0.015618, 0.177986 |
| B2, 1.3912, 0 | 0.233103, 0.006377, 0.001216 | 0.001216, 0.001216, 0.001216 | 0.001216, 0.000100, 0.010000 |
| B3, 1.3912, 0 | 0.010000, 0.000100, 0.000730 | 0.000730, 0.001116, 0.002101 | 0.002101, 0.016101, 0.169083 |
| B3, 1.3962, 0 | 0.068464, 0.002037, 0.000823 | 0.000823, 0.001020, 0.001522 | 0.001522, 0.008208, 0.090558 |
| B3, 1.4012, 0 | 0.125442, 0.003941, 0.000902 | 0.000902, 0.000902, 0.000902 | 0.000902, 0.000100, 0.010000 |
| B2, 1.3712, 1e-04 | 0.011549, 0.000221, 0.000715 | 0.000715, 0.001272, 0.002991 | 0.002991, 0.030440, 0.338644 |
| B2, 1.3912, 1e-04 | 0.234511, 0.006489, 0.001209 | 0.001209, 0.001205, 0.001203 | 0.001203, 0.000182, 0.011110 |
| B3, 1.4000, 1e-04 | 0.113364, 0.003616, 0.000877 | 0.000877, 0.000922, 0.001041 | 0.001041, 0.002144, 0.030548 |
| B3, 1.4012, 1e-04 | 0.126898, 0.004070, 0.000895 | 0.000895, 0.000891, 0.000888 | 0.000888, 0.000179, 0.011031 |
| B2, 1.3712, 1e-05 | 0.010155, 0.000112, 0.000721 | 0.000721, 0.001282, 0.003002 | 0.003002, 0.030375, 0.337733 |
| B2, 1.3912, 1e-05 | 0.233244, 0.006389, 0.001216 | 0.001216, 0.001215, 0.001215 | 0.001215, 0.000108, 0.010111 |
| B3, 1.4000, 1e-05 | 0.112047, 0.003500, 0.000883 | 0.000883, 0.000931, 0.001053 | 0.001053, 0.002074, 0.029625 |
| B3, 1.4012, 1e-05 | 0.125588, 0.003954, 0.000901 | 0.000901, 0.000900, 0.000900 | 0.000900, 0.000108, 0.010103 |
`matT.py` (ball arithmetic, all s of the interval): B2: strictly copositive, smallest diagonal entries 0.000715, 0.000715, 0.001197; B3: strictly copositive, 0.000724, 0.000724, 0.000893. So the matrix part of the certificates is verified by a second, independent rigorous program.

**Perturbed parameters (Lemma 8)**, 952 points per line, tails at x by quadrature with the perturbed density; points with S_j <= 0: 0 in 32 scans:
| file | s | eta | near x | near 0 | middle | far | limits at x, 0, infinity |
|---|---|---|---|---|---|---|---|
| B2_a | 1.3712 | 1e-04 | 2.2384e-03 | 1.9791e-03 | 2.0022e-03 | 2.4882e-03 | 0.005597, 0.002019, 0.014592 |
| B2_b | 1.3712 | 1e-04 | 1.7812e-03 | 1.9383e-03 | 1.9526e-03 | 2.7617e-03 | 0.022081, 0.030429, 0.021435 |
| B2_0 | 1.3712 | 1e-04 | 4.9292e-01 | 2.3453e+00 | 5.1568e-01 | 1.5340e+00 | 0.586334, 3.038981, 1.644238 |
| B2_i | 1.3712 | 1e-04 | 6.1112e-01 | 6.0829e-01 | 6.0792e-01 | 7.0818e-01 | 5.515337, 0.720511, 0.804915 |
| B2_a | 1.3912 | 1e-04 | 1.8914e-03 | 4.9792e-03 | 1.9936e-03 | 2.0108e-03 | 0.003087, 0.006989, 0.014672 |
| B2_b | 1.3912 | 1e-04 | 1.8923e-03 | 7.5337e-03 | 2.0035e-03 | 2.0275e-03 | 0.015261, 0.043328, 0.022144 |
| B2_0 | 1.3912 | 1e-04 | 4.9219e-01 | 2.4567e+00 | 4.9204e-01 | 1.5093e+00 | 0.716086, 3.052768, 1.617129 |
| B2_i | 1.3912 | 1e-04 | 6.6580e-01 | 6.0039e-01 | 6.0778e-01 | 7.9389e-01 | 5.561226, 0.777383, 0.889917 |
| B3_a | 1.4000 | 1e-04 | 1.6280e-03 | 2.6451e-03 | 1.4213e-03 | 1.3662e-03 | 0.043150, 0.005370, 0.015751 |
| B3_b | 1.4000 | 1e-04 | 1.5802e-03 | 4.0195e-03 | 1.5567e-03 | 1.3892e-03 | 0.005479, 0.047570, 0.023827 |
| B3_0 | 1.4000 | 1e-04 | 5.0208e-01 | 2.6278e+00 | 5.0540e-01 | 1.5566e+00 | 0.666309, 3.212942, 1.669739 |
| B3_i | 1.4000 | 1e-04 | 6.1375e-01 | 5.8270e-01 | 5.8995e-01 | 7.6142e-01 | 5.124544, 0.762017, 0.841212 |
| B3_a | 1.4012 | 1e-04 | 1.2873e-03 | 2.8335e-03 | 1.2971e-03 | 1.3132e-03 | 0.043195, 0.005677, 0.015756 |
| B3_b | 1.4012 | 1e-04 | 1.2597e-03 | 4.3926e-03 | 1.2948e-03 | 1.3487e-03 | 0.005106, 0.048402, 0.023869 |
| B3_0 | 1.4012 | 1e-04 | 4.9929e-01 | 2.6339e+00 | 5.0368e-01 | 1.5549e+00 | 0.674250, 3.213777, 1.667993 |
| B3_i | 1.4012 | 1e-04 | 6.1665e-01 | 5.8169e-01 | 5.8820e-01 | 7.6621e-01 | 5.126997, 0.765541, 0.846039 |
| B2_a | 1.3712 | 1e-05 | 2.2159e-03 | 2.0030e-03 | 1.9917e-03 | 2.4787e-03 | 0.005715, 0.002034, 0.014582 |
| B2_b | 1.3712 | 1e-05 | 1.7812e-03 | 2.0025e-03 | 1.9639e-03 | 2.7402e-03 | 0.022241, 0.030467, 0.021419 |
| B2_0 | 1.3712 | 1e-05 | 4.9399e-01 | 2.3451e+00 | 5.1567e-01 | 1.5342e+00 | 0.587585, 3.038593, 1.644390 |
| B2_i | 1.3712 | 1e-05 | 6.1120e-01 | 6.0883e-01 | 6.0748e-01 | 7.0786e-01 | 5.514779, 0.720676, 0.804610 |
| B2_a | 1.3912 | 1e-05 | 1.9956e-03 | 5.0271e-03 | 1.9992e-03 | 2.0009e-03 | 0.003216, 0.007005, 0.014662 |
| B2_b | 1.3912 | 1e-05 | 1.9983e-03 | 7.6006e-03 | 1.9868e-03 | 2.0057e-03 | 0.015436, 0.043370, 0.022127 |
| B2_0 | 1.3912 | 1e-05 | 4.9188e-01 | 2.4565e+00 | 4.9204e-01 | 1.5095e+00 | 0.717462, 3.052389, 1.617284 |
| B2_i | 1.3912 | 1e-05 | 6.6588e-01 | 6.0089e-01 | 6.0767e-01 | 7.9357e-01 | 5.560632, 0.777564, 0.889605 |
| B3_a | 1.4000 | 1e-05 | 1.6692e-03 | 2.6910e-03 | 1.4082e-03 | 1.3569e-03 | 0.043294, 0.005386, 0.015741 |
| B3_b | 1.4000 | 1e-05 | 1.6037e-03 | 4.0845e-03 | 1.5387e-03 | 1.3692e-03 | 0.005652, 0.047612, 0.023812 |
| B3_0 | 1.4000 | 1e-05 | 5.0193e-01 | 2.6275e+00 | 5.0542e-01 | 1.5567e+00 | 0.667837, 3.212548, 1.669904 |
| B3_i | 1.4000 | 1e-05 | 6.1382e-01 | 5.8319e-01 | 5.8988e-01 | 7.6112e-01 | 5.124004, 0.762198, 0.840923 |
| B3_a | 1.4012 | 1e-05 | 1.3110e-03 | 2.8795e-03 | 1.2992e-03 | 1.3031e-03 | 0.043340, 0.005693, 0.015746 |
| B3_b | 1.4012 | 1e-05 | 1.2896e-03 | 4.4577e-03 | 1.2794e-03 | 1.3286e-03 | 0.005281, 0.048444, 0.023854 |
| B3_0 | 1.4012 | 1e-05 | 4.9897e-01 | 2.6337e+00 | 5.0369e-01 | 1.5551e+00 | 0.675787, 3.213383, 1.668159 |
| B3_i | 1.4012 | 1e-05 | 6.1672e-01 | 5.8218e-01 | 5.8813e-01 | 7.6591e-01 | 5.126455, 0.765722, 0.845749 |

**Numerical test of condition (M)** (`lemma7.py`, s = 1.4, eta = 0.01, random triples in R^3 with moduli and mutual distances over 10^1 to 10^12, local search for the supremum): |Phi|/MM with (eta,e_0,theta,tau) = (0.795, 1.4, 1.7, 0.81) stays bounded: supremum 2.5 (range 10^4), 2.63 (10^8), 2.63 (10^12). For the G_5-term of [H1] with H = 0 (tau = e = 0.11): 33, 39, 42; it converges slowly, because e is small (the ratio behaves like const(1-(|x|/|y|)^e)), but it is bounded, as proved.

### Step 7. Logs and complete runs of the verification

* *Author's logs* (parsed by script): B3: 215 tasks, all verified; B2: 252 of 255 verified, the 3 failed tasks replaced by 12 tasks with four parts of s in `log_B2_extra.txt`. With these every scale -40..26 (centre 0) and -34..-2 (centre 1), the ends X, I, O and the three matrices are covered for every s of both intervals. The values in the table of Section 6 agree with the logs.
* *My run of B3* (compiled with g++ 13.3 and the options of the text): 215 tasks, 215 verified, no failure; all 287 result lines identical with `log_B3.txt`; coverage checked again on my log (`my_log_B3.txt`).
* *My run of B2* with the task list `runB2.sh` (the three critical tasks with four parts of s): 264 tasks, 264 verified, no failure; all 348 result lines identical with `log_B2.txt` and `log_B2_extra.txt`; coverage of all scales, ends and matrices for every s checked on my log (`my_log_B2.txt`). (That `runB.sh B2 log 5 8` itself fails in three tasks is taken from the text and the author's log; I did not repeat this.)

## Table of steps

| step | what I checked | result |
|---|---|---|
| 1 | form, Lemma 7, all regions of (M), use of Theorem R for every d >= 3 | correct |
| 2 | Proposition B | correct |
| 3 | the three ends, constants of the modes X, I, O | correct |
| 4 | verify_B.cpp, endsB.h line by line | sound |
| 5 | own S, containment test, direct minimization, own proofs for the tight modes | agree |
| 6 | Lemma 8 for general exponents; numerically at eta = 10^(-4), 10^(-5) | correct |
| 7 | logs, complete runs | see there |

## The points that decide the validity

**D1. The new kernel is admissible (Lemma 7).** The only new inequality of substance is in region (I): the difference a(x,y)-a(y,x) gives r/R and the difference of the potentials gives r/r_2, so |Phi| <= C R^(-2e)R^(2Q-2sg)r_2^(-2Q)(r/r_2); because 2Q < sg < 2sg, R^(2Q-2sg) <= C r_2^(2Q-2sg), and the bound becomes R^(-b)(r r_2)^(-sg)(r/r_2)^(1+sg). The singularity |y-z|^(-2Q) is weaker than |y-z|^(-sg). In regions (IIa), (IIb) no cancellation is used; the five conditions (1.3) are the conditions tau < 3D-2s (twice), theta > s (twice) and e_0 < sg.
**D2. Copositivity is enough (Proposition B).** The quadratic form in (al,be) arises only for al, be >= 0, because (c,c') = (int phi_xdm, int psi dm) lies in the closed quadrant for m >= 0 and the cones of consecutive g^i, g^j cover it. m >= 0 is all that the reduction needs (Lemma 5.1 there uses rho_eps = phi_eps*mu_F >= 0).
**D3. dl = 2Q-2q (Lemma 8).** Without this choice the constants kp_1, kp_2 would belong to different powers at infinity and the sign at infinity could change for eta > 0. With it all three ends are stable.

## Issues

**Fatal:** none. **Gap:** none.

**To be fixed.**
1. `runB.sh` does not reproduce the verification of B2: with one subinterval of s for the nodes 0 and i three tasks fail (the text says so). Add the list of tasks that was really verified. Exact text: in Section 6 replace "In runB.sh the nodes 0 and i use one subinterval; use 4 to repeat this." by "The complete list of verified tasks for B2 is in runB2.sh: the three tasks (node 0, centre 1, scales -34..-13; node i, centre 0, scales -40..-20 and 11..26) with four subintervals of s, all other tasks as in runB.sh; 264 tasks." The script is `n047_H2_audit_hostile_code/runB2.sh`.

**Cosmetic.**
2. Lemma 7: (M) needs an exponent e_0 with s <= e_0 < sg. Add "e_0 = max(s,2Q)" after "tau = max(e-dl,al-2Q,0) < 3D-2s".
3. Section 3, infinity: add the other relative errors: "the K_0-part of the rings is smaller by |y|^(-2(s-1)) and |y|^(-1), the terms with k(y) by |y|^(-2Q)."
4. After Lemma 8 add "(eta must be small depending on s and on the certificate.)"
5. Section 1, last sentence before (1.4): refer to the completed form of the reduction: "Theorem R holds for k = 2 and every d >= 3, and condition (P) is needed only for rho >= 0 (issue 1 of the audit of [H1])."
6. Section 2: "The critical ratio c'/c is about 1.4": in my direct minimization the minimum lies near 1.5 (coarse grid). Write "about 1.4 to 1.5".

## 1. Does Theorem H2 answer the question of the sheets, what is open?

Together with [CI] and [H1]: every nice reflectionless measure for the s-Riesz transform in R^d, d >= 3, is zero for 1 < s <= 1.4012; the set of good s is open, so a little more. This is N052(a) in this range, without a lower mass bound and without boundedness on L^2(mu), and it implies the maximum principle N047 for the same s ([CI], the argument uses only the statement for the given s). For d >= 4 the interval (1.3712,1.4012] is new; for d = 3 the sheets have 1 < s <= 7/5 and a non-explicit neighbourhood of 7/5, so only (7/5,1.4012] becomes explicit, but by a different proof that does not depend on d. Open: non-integer s in (1.4012,d-1), except the known neighbourhoods right of integers and left of d-1. By the text this class of forms ends near 1.415 (numerical, not checked).

## 2. Novelty and credit

As in the audit of [H1] (searched there two hours earlier; no other result for non-integer s in (4/3,d-1) was found). New here: a second potential of lower degree with weights in the same reduction, two constants and copositivity. Credits: Jaye and Nazarov (question), Eiderman and Nazarov (maximum principle), [CI] (density estimate), constructor S3 (Theorem R), constructor R (three-point form). The use of several potentials with own constants is also in `reduction_R9_S3.md`, Section 8 (constructor G); this should be mentioned.

## Not checked

[CI] itself; the numerical background in the last paragraph of the text; the programs that produce the certificates (mkB.py, two.py, pair.py, lam.py).

Finished 30 December 2026, 18:13 PST.
