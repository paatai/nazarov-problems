Curated by Paata Ivanisvili

# Hostile audit A: `constructor_A.md` (N213, heat smoothing conjecture, p > 2: Gauss space and a norming form)

Audited file: `constructor_A.md`, md5 6152e95cdb9cd64dd094e443388b18d1. Audit: 22 December 2026, 05:46 PT to (see the end). Sections 1 to 6 were written and saved at 06:32 PT, before any `blind_reconstruction` file was opened. Section 7 compares with the blind report.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 1** as an implication: (1D_p) ⟹ heat smoothing in Gauss space, constant one | **VALID**, but **EMPTY for p = 4 and p = 6: the hypothesis (1D_p) is false there** (exact counterexamples, Section 2). Numerically it is also false for p = 3, 5, 8, 12 |
| "Numerical observation" (status, item 1; Section 7): the best constant for degrees in [d, D] is the same in all dimensions | the listed values are right, the conclusion is **FALSE**. All tests used wide windows [d, D] |
| Theorem 1 with the repaired hypothesis (Section 3; my repair) | **VALID**; but the weak form of the hypothesis is *equivalent* to the conjecture, and the strong form has no real numerical support |
| **Theorem 2**, (HS_p) ⟺ (N_p), with the constants | **VALID** |
| **Proposition 3** | **VALID**; superseded by the counterexample of Section 2 |
| **Proposition 4** | **VALID**, routine |
| Proposed sheet text (viii) | **NOT ACCEPTABLE** (it rests on the false equality) |
| Proposed sheet text (ix) | acceptable as one sentence inside item (vii)(c), not as a new item |

The conjecture is not settled for any p > 2. The status "obstruction / partial" is right.

## 2. The hypothesis (1D_p) is false for p = 4

(1D_p) says that for all m, 1 ≤ d ≤ D and t > 0 the supremum of ‖S_tf‖_p/‖f‖_p over functions on R^m with Hermite degrees in [d, D] is the same as for m = 1.

**Counterexample (p = 4, m = 2, d = 4, D = 6).** Let s = |x|²/2 on R², and let L_k be the Laguerre polynomials. L_k(s) is an eigenfunction of L with the eigenvalue 2k, and s has the exponential law, E s^j = j!. Put
f = 4L_2(s) + L_3(s) = −(s³ − 21s² + 66s − 30)/6.
Then E f⁴ = 14409 and E f³Lf = 49062, so R_4(f) := E f³Lf/E f⁴ = 16354/4803 = 3.40496….
*One variable:* let g = aHe_4 + bHe_5 + cHe_6 ≠ 0 and ρ = 41/12 = 3.41666…. With c = ua/24 one gets
E g³(Lg − ρg) = a⁴(9085325u⁴ + 36360000u³ + 59079360u² + 45527040u + 13741056)/64 + 15a²b²(1465375u² + 3223920u + 1935648) + 106088400b⁴.
Both polynomials in u are positive for all real u (Sturm; negative discriminant), also for a = 0. So R_4(g) > 41/12 > R_4(f) for every such g.
Since the space of all g is invariant under S_t, this gives ‖S_tg‖_4 ≤ e^{−41t/12}‖g‖_4 for all t ≥ 0, while ‖S_tf‖_4 = (1 − (16354/4803)t + O(t²))‖f‖_4. So (1D_4) fails for (m, d, D) = (2, 4, 6) and all small t > 0. ∎

**p = 6, m = 2, d = 2, D = 4.** f = 6L_1(s) + L_2(s) = (s² − 16s + 14)/2 has R_6(f) = 578588/368561 = 1.5698…, and every one-variable g with degrees 2, 3, 4 has R_6(g) > 1.58. (Both cases: `exact_1D_false.py`, exact arithmetic.)

**How it was found, and how general it is** (numerical, `radial_windows.py` and a second-variation test in all dimensions):

| p = 4, degrees | m = 1 | best radial function, m ≥ 2 |
|---|---|---|
| [4,6] | 3.42039 | 3.39392 (m = 4); m = 2: 3.40334 |
| [4,8] | 3.22344 | 3.20495 (m = 2) |
| [8,16] | 5.77453 | 5.70430 (m = 3) |
| [12,24] | 8.14438 | 8.02144 (m = 4) |
| [4,16], [8,28], [12,40] | 2.92999, 5.32384, 7.60489 | 3.03544, 5.39051, 7.64224: larger |

(values of the minimum of R_4). So higher dimension wins if D/d is not large, and the failure is present in every direction of the table except wide windows. The windows tested in `constructor_A.md` were (1,3), (2,8), (2,14), (3,9), (4,12), (4,20), (8,28) for p = 4 and (3,13) for p = 6: all wide. The same second-variation test shows a failure for p = 3 at [9,11] and for p = 5, 8, 12.

## 3. What can be saved

For m, d ≥ 1 and t ≥ 0 let A_m(d,t) be the supremum of ‖S_tf‖_p/‖f‖_p over all real Gaussian tails f ≠ 0 of level d on R^m, **without a bound for the degree from above**.

**(a) Equivalence.** *For 1 < p < ∞ the heat smoothing conjecture holds in Gauss space in all dimensions if and only if there are K ≥ 1 and c ∈ (0,1] with A_m(d,t) ≤ K·A_1(d,ct) for all m, d, t.*
Proof. By Step 1 of the constructor and density, A_1(d,s) ≤ 2e^{−c_pds}. So A_m(d,t) ≤ 2Ke^{−c_pcdt}, and tensor powers remove 2K. Conversely, if A_m(d,t) ≤ C e^{−c_0dt}, then C = 1 is possible by tensor powers, c_0 ≤ 1, and A_1(d,c_0t) ≥ e^{−c_0dt}, as He_d shows. ∎
So a comparison with one variable up to constants is a reformulation of the conjecture, not a step towards it.

**(b) Equality.** Theorem 1 stays true, with the same proof, if (1D_p) is replaced by A_m(d,t) = A_1(d,t) for all m, d, t. This is open for p > 2.
- For d = 1 it is true, for all p ≥ 1 and t: if E f = 0 and f* is the increasing rearrangement of f on the line, then E S_tf·g ≤ E S_tf*·g* (Borell's inequality), so ‖S_tf‖_p ≤ ‖S_tf*‖_p, and E f* = 0, ‖f*‖_p = ‖f‖_p.
- *Numerical evidence is worthless here.* I computed A_1(d,t) and the corresponding suprema over Y_l(x)g(|x|) on R^m (no bound on the degree, `power_method.py`, `scan_inf.py`): for p = 3, 4, 6, d ≤ 24, m ≤ 20 one variable always gives more. But the same programs give the same answer for p = 1.5 (d ≤ 8) and, for general functions in the plane, for p = 4/3 with wide windows, [2,10] and [2,14]; and for 1 < p < 2 the equality is false, because it would imply the conjecture. So such tests do not see the failure when it is there.
- For the same reason the remark in Section 7, "(1D_{4/3}) fails, as it must", explains nothing: the difference 0.0645 against 0.0623 comes from the narrow window [2,6]; for [2,10] and [2,14] line and plane agree to five digits.

## 4. Line-by-line reading of the proofs

- *Theorem 1, Step 1.* [EI, Corollary 2] is quoted correctly (1 < p < ∞, all d ≥ 1, complex polynomials of one variable). Stein's theorem needs only a symmetric contraction semigroup on all L^p. The disc |z−t| ≤ t sin ω lies in the sector; Cauchy's formula gives ‖LS_t‖ ≤ M_p/(t sin ω). 2^{−j} ≤ 2·2^{−t/t_0} because t < (j+1)t_0. The constant does not depend on D. This is the argument of item (i) of the sheet.
- *Steps 2 to 4.* Correct. Step 3 uses the hypothesis in dimension km and for degrees [kd, kD].
- *Theorem 2, first direction.* ‖u − T_ρu‖_p^p ≤ 2^{p−2}E(g(X)−g(Y))² ≤ 2^{p−1}kt; at t = 2^{1−3p}/k this is 4^{−p}. c_0Dt ≥ ln 8 gives δ ≥ 5/9. C ≥ 1 because c_0 ≤ 1 (characters). k = 0 and D > n are treated correctly.
- *Theorem 2, second direction.* k = ⌈d/C⌉ − 1 gives Ck < d ≤ C(k+1), and max(1,⌈Ck⌉) ≤ d since d is an integer. f = M_{2/p}(H) and (4.1) give the upper bound (2^{p−2}ε)^{1/p}. The final constant is right.
- *Proposition 3.* All eight numbers recomputed exactly (2160, 7056, 49/15, 1620, 5340, 89/27).
- *Proposition 4.* Correct; for p > 2 the function M_{p−1}(f) is C¹.

Tests: `audit_checks.py` (4000 random functions on cubes with n ≤ 6 for the inequalities in Theorem 2 and Proposition 4; no violation).

## 5. What is new, and what is already on the sheet

- *Theorem 2* is item (vii)(c) of the sheet in a slightly stronger form. By duality (N_p) says: some Q of degree less than D has ‖Q‖_{p′} ≤ 1 and E Qu ≥ c‖u‖_p, u = sgn(g)|g|^{2/p}. If the approximation property of (vii)(c) holds with one η < 1, then (N_p) holds with c = (1−η)/(1+η). So the only gain is: "It is enough to have this for η = ¼" becomes "for one η < 1".
- *Theorem 1* combines items already on the sheet (weak form ⟹ decay, tensor powers) with the theorem of Eskenazis and Ivanisvili.
- *Missing reference.* The comparison "one variable is extremal" has a history: for even p the quotient ‖f‖_p/‖f‖_2 on the n-th chaos is largest for h_n(x_1) (Janson, *Gaussian Hilbert Spaces*, 1997), he asked for the other p, and for 0 < p < 2 and large n the answer is no (L. Larsson-Cohn, *L^p-norms of Hermite polynomials and an extremal problem on Wiener chaos*, Ark. Mat. 40 (2002), 133–144).
- *Search* (22 December 2026: ten arXiv listings on heat smoothing, tail spaces, Bernstein–Markov inequalities in Gauss space, Wiener chaos; web; Hexagon 2612.03357, still version 2): no proof of the Gaussian case for p > 2 in dimension ≥ 2 and no comparison of dimensions as in (1D_p).
- *Novelty verdict:* the counterexamples of Section 2 and Theorem 2 are new as far as I can tell; all are elementary.

## 6. What deserves a place on the sheet

1. **Theorem 2:** yes, as a change of the last sentence of (vii)(c).
2. **Theorem 1:** not in the present form. At most a short remark: the comparison with one variable up to constants is equivalent to the Gaussian conjecture; equality fails if the degrees are bounded from above.
3. **Proposition 3:** no. The counterexample of Section 2 contains its message: the projections of f to lines have degrees 4 to 6, so all of them have a larger quotient than f.
4. **Proposition 4:** no (routine).
