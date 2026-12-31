Curated by Paata Ivanisvili

# Blind report, N131: pairs of sets with short hulls (1.2)

| claim | verdict | level |
|---|---|---|
| Statement 1 (reflection with two ranges) | PROVED | 1 |
| Theorem (both hulls <= 1.2 times the measures imply A(S,T) <= 1/2 abs(S)abs(T)) | PROVED, computer-assisted (Section 5 says what is certified) | 1 |

Input: blind_inputs/N131_hulls12_blind_L1.md (md5 94134e42020083b6b2c7e07fe652f1fe). Report begun: 30 December 2026, 20:46 Pacific. No hint and no level 2 list was used. Not opened: EX/targets/abn-exponent-4/, EX/n131_v6_audit_version/, audit reports, logs. Used: the published sheet N131 with its targets in the repository (named where used) and my own earlier reports.

## 1. Statement 1 — PROVED

*Quoted* (published): Theorem P and the Remark after it, `targets/abn-exponent-4/P_point_reflection/POINT_REFLECTION_v2.md` (= [P]), with weight 0. For a finite union S' a mirror c is right-admissible if z > c, z in S' imply 2c-z in S'; left-admissible if this holds for z < c. A step is y -> 2c-y, y >= c, c right-admissible, or y <= c, c left-admissible. If all y in R minus S' (|y| <= R_1) are carried to an interior point x_1 of S' by at most m steps with mirrors from a compact set, then A_{x_1}(S',T) <= |T|u_{S'}(x_1); a point of S' that is carried to x_1 has the same bound; and pointwise bounds on S' by one number bound A(S',T).
**Proof.** S is contained in S' := S u J, so A(S,T) <= A(S',T). J is a component of S' = J u (parts beyond J). Scale and translate: J = [0,1], L = 1; S' reaches at most al beyond 1 and at most be below 0. By reflection let al >= be; if al = 0, S' = J is an interval (one-interval theorem). So 0 < al <= 1/2, 2al+be <= 1. Put X := 1-(al+be)/2.
*(0) Admissible mirrors.* (R) c with 1+al <= 2c <= 2 is right-admissible: J cap (c,inf) goes into [2c-1,c) in J, points 1+r (r <= al) go to 2c-1-r in [0,c) in J. All c >= 1+al are right-admissible. (L) c with 0 <= 2c <= 1-be is left-admissible: [0,c) goes into (c,2c] in J, points -r (r <= be) go to 2c+r <= 1, > c. All c <= -be are left-admissible.
*(1) Every x_1 in [al,X] is reached from every y in R minus S'.* (al <= X since 3al+be <= 2.) Let y = 1+s, s > 0.
 (i) s <= 1-x_1: 2c = 1+s+x_1 lies in [1+al,2], and (R) carries y to x_1.
 (ii) 1-x_1 < s <= al: 2c = 1+al (R) carries y to y' = al-s in [0,al], y' <= x_1. Then 2c' = y'+x_1 >= 0, and 2c' = al-s+x_1 <= 1-be, because s > 1-x_1 >= al+be+x_1-1; the last inequality is x_1 <= X. So (L) carries y' to x_1.
 (iii) s > al: the mirror (y+1+al)/2 >= 1+al carries y to 1+al; then (i) or (ii).
 Let y = -s, s > 0. If s <= be: 2c = x_1-s >= al-be >= 0 and <= X <= 1-be (al >= be); (L) carries y to x_1. If s > be, the mirror (y-be)/2 <= -be carries y to -be, then as before.
 At most three steps, mirrors in a compact set for |y| <= R_1. x_1 is an interior point of J. By Theorem P A_{x_1}(S',T) <= |T|u_{S'}(x_1) <= |T|max_Ju_{S'}.
*(2) Every x in S' is carried to a point of [al,X].* x in [al,X]: nothing to do. X < x <= 1: v := 1+al-x satisfies al <= v <= X, because x > X >= (3al+be)/2 = 1+al-X (this is 2al+be <= 1); 2c = x+v = 1+al (R), and x >= c since X >= (1+al)/2 (again 2al+be <= 1). 1 < x <= 1+al: v = al, 2c = x+al in [1+al,2]. -be <= x < al: v = al, 2c = x+al in [0,1-be] (L) (al+x < 2al <= 1-be), and x <= c.
So A_x(S',T) <= |T|max_Ju_{S'} for all x in S', hence A(S,T) <= A(S',T) <= |T|max_Ju_{S u J}. With |T| = 1 this is Statement 1. QED
*Remark.* The condition (W2) of Corollary W1 in `R_reflection/weighted_reflection.md` (a condition on the gaps next to J) is not needed.

## 2. Theorem: reduction to one set and four constraints

**Quoted** (published, `targets/abn-exponent-5/H_short_hulls/LEVELS_ONLY_v2.md` = [LO], and the papers named there): A(S,T) = A(T,S); the window inequality (1.1); (Mon) u_T grows with T, a level does not increase when a gap gets longer (closing a gap included), levels are <= |T|; Lemma 1 (gaps on one side of a block b with total length c, and on the other side with total length >= c' or none taken into account: the level of b is at most the maximum of its levels in the sets in which only one gap (length c) and one gap (length c') remain); Lemma A; Lemma 3; Proposition 4. The proofs of Lemma 3 and Proposition 4 use only condition (1.2) below.

*Notation.* |S| = |T| = 1, h = 6/5, H_S = |hull S| <= h, M_S = 2max u_S, w_S(K) = 2max_Ku_S (level of K), om_S(J) = largest level of a component outside the window J (0 if there is none). [x_1|g_1|x_2|...] = consecutive intervals of lengths x_i with gaps g_i. Outer mass of a gap = measure of the set beyond the gap (seen from the block or window considered). *Central* window J: S reaches at most al, be beyond J on the two sides, 2al+be <= |J|, al+2be <= |J|.

**Reduction.** Suppose 2A(S,T) > 1, and M_T <= M_S (symmetry). By (1.1) with the roles exchanged |J|M_T+H_Tom_S(J) > 1 for every window J of S; by Statement 1 the level of J in S u J is > 1 for every central J. Since M_T <= M_S, H_T <= h, it suffices to show:
**(*)** *There is no finite union S with |S| = 1, H_S <= h, (i) |J|M_S+h om_S(J) > 1 for all windows J, (ii) level of J in S u J > 1 for all central windows J.*

Let S be as in (*), M := M_S, D := 1/M-1. J = hull S in (i): H_SM > 1, so M > 5/6 and 0 <= D < H_S-1 <= 1/5. Put eta := H_S-1/M = H_S-1-D > 0; mu(J), Gamma(J) = measure and total gap length of S outside J; |J| = H_S-mu(J)-Gamma(J). So (i) reads om_S(J) > (M/h)(Gamma(J)-eta+mu(J)), and because M/h > 25/36 =: lam_0,
 (1.2) om_S(J) > lam_0(Gamma(J)-eta+mu(J)) for every window J
(if the bracket is negative this is trivial). Hence Lemma 3 and Proposition 4 of [LO] hold for S with lam_0: Gamma(J)-eta <= Phi(mu(J)) for the certified table Phi of Section 5.

Let a be a component with w_S(a) = M; R(x), L(x) := total length of the gaps on the right, left of a with outer mass > x (nonincreasing). J(m_1,m_2) := window around a that contains exactly the gaps counted in R(m_1), L(m_2); it has outer masses <= m_1 (right), <= m_2 (left), inner gap length e = R(m_1)+L(m_2), and |S u J| = 1+e.

**(H)** D < R(0)+L(0) = H_S-1 <= 1/5.
**(C)** R(m_1)+L(m_2) >= D-Phi(m_1+m_2). [Gamma(J)-eta = D-R(m_1)-L(m_2), mu(J) <= m_1+m_2.]
**(Z)** J(m_1,m_2) is central if 3m_1+2m_2+2R(0)+L(0) <= 1+3R(m_1)+2L(m_2) and 3m_2+2m_1+2L(0)+R(0) <= 1+3L(m_2)+2R(m_1). [With outer masses mu_i <= m_i: al = mu_1+R(0)-R(m_1), be = mu_2+L(0)-L(m_2), |J| = 1-mu_1-mu_2+e.]
**(A)** Let J(m_1,m_2) be central. Then e > 0, and for 0 < x <= m_1 with g := R(x)-R(m_1) > 0 the long block of [1+e-x|g|x] has level > 1, if 1+e-m_1 >= x; the same with L. *Proof.* If e = 0, J = a, S u J = S and (ii) says M > 1, false. Lemma 1 for the block J of S u J, I = the gaps on the right of J with outer mass > x (total length g), nothing on the left: 1 < level of the left block of [1+e-y|g|y] for some x < y <= m_1. Lemma A (no left block; 1+e-y >= x) moves y to x. QED
**(B)** Let 0 <= m_1, m_2 <= 1/5.
 (B1) If m_1 > 0 and R(m_1) >= r >= 1/(10^7+1), then M <= level of the long block of [1-m_1|r|m_1]; the same with L, m_2.
 (B2) If m_1, m_2 > 0 and R(m_1) >= r, L(m_2) >= l, with r, l >= 1/1001, then M <= level of the middle block of [m_2|l|1-m_1-m_2|r|m_1].
*Proof.* Six single levels, certified in ball arithmetic (`check_small.py`):
 (X1) long block of [3/5|1/1001|2/5]: .79204; (X2) block 2/5 of [2/5|1/1001|7/10]: .69750; (X3) block 3/10 of [3/10|1/1001|1]: .66413; (X4) block 1/5 of [1/5|1/(10^7+1)|1]: .67830; all < 5/6 < M; (X5) long block of [22/25|q|3/25], q = 4.9*10^-7: .96719; (X6) block 3/25 of [3/25|q|1]: .50198; both < 1/1.03.
 (B1) By Lemma 1, M <= level of the left block of [X|r|y], X = 1-y > 0, for some y > m_1. If X >= m_1, Lemma A moves y to m_1. If X < m_1 <= 1/5, the set lies in [1/5|1/(10^7+1)|1] with its left block in the left block (gap shortened), so M <= .6784, impossible.
 (B2) By Lemma 1 (I, Q = the gaps counted in R(m_1), L(m_2)), M <= level of the middle block of [y_2|l|X|r|y_1], y_i > m_i, X > 0. If X >= max(m_1,m_2), Lemma A moves first y_1 to m_1 and then y_2 to m_2 (X grows). If X < max(m_1,m_2) <= 1/5, then y_1+y_2 > 4/5; let y_1 > 2/5 (the other case is symmetric) and close the left gap: M <= level of the left block of [1-y_1|r|y_1]. For 1-y_1 >= 2/5 Lemma A gives the bound (X1), for 3/10 <= 1-y_1 < 2/5 inclusion gives (X2), for 1-y_1 < 3/10 it gives (X3): impossible. QED
**(D)** If R(3/25)+L(3/25) > 10^-6, then D > 3/100. *Proof.* One of the two sums is > q. As in (B1): M <= level of the left block of [1-y|q|y], y > 3/25; if 1-y >= 3/25 this is at most (X5), otherwise at most (X6). So M < 1/1.03. QED

## 3. Small inner gaps, by hand: e := R(.12)+L(.12) <= 10^-4 is impossible

J := J(.12,.12) is central, because .6+2R(0)+L(0) <= .6+2/5 = 1. By (A) e > 0.
*Step 1: D >= .339/l-e/2, l := ln(4(1+e/2)/e)+1.* Let R(.12) >= e/2 =: c (or the same for L). By Lemma 1, M <= level of the left block of T = [1-y|c|y], y > .12. Let I = hull T = (0,L), L = 1+c, Z = the gap of T; u_I(x) = (x(L-x))^{1/2}. If y > .88, u_T <= u_I < .33 on the left block, impossible. Let y <= .88. For the Cauchy process, u_T(x) = u_I(x)-E_x[u_I(X_s); s < t_I], s = hitting time of Z, and u_I >= (y(1-y))^{1/2} on Z. With the Green function g_I(x,w) = (1/pi)ln[(p+q)^2/(L|x-w|)], p = (w(L-x))^{1/2}, q = (x(L-w))^{1/2}, and f(x) = int_Z g_I(x,w)dw one has P_x(s < t_I) >= f(x)/sup_Zf. Here p+q <= L (arithmetic-geometric mean), so sup_Zf <= (c/pi)(ln(2L/c)+1) = cl/pi. For x < w: p^2-q^2 = L(w-x), so g_I = (1/pi)ln((p+q)/(p-q)) >= 2q/(pi p) >= (2/pi)(xy/((L-x)(1-y+c)))^{1/2}. Hence on the left block
 2u_T(x) <= 2(x(L-x))^{1/2}-(4y/l)((1-y)/(1-y+c))^{1/2}(x/(L-x))^{1/2} <= 2(x(L-x))^{1/2}-(.4798/l)(x/(L-x))^{1/2}.
For x >= L/3 this is <= L-.339/l; for x < L/3 it is < .943L < L-.339/l, since l > 11. So M <= 1+e/2-.339/l, and D >= 1-M.
*Step 2: R(2e) < R(.12)+10e and L(2e) < L(.12)+10e.* Suppose R(2e)-R(.12) >= 10e. As in (A) (the window J is central) 1 < level of the left block A = (0,al), al = 1-e, of T = [1-e|10e|2e]. Let B be the right block, I = hull T, |I| = 1+11e. On B u_T <= u_I <= (2e(1+11e))^{1/2} =: b. With the Poisson kernel of A, for y in A,
 u_T(y) = (y(al-y))^{1/2}+int_B (1/pi)(y(al-y)/(z(z-al)))^{1/2}u_T(z)/(z-y)dz <= (y(al-y))^{1/2}+k(y(al-y))^{1/2}/(al-y+10e), k := 2eb/(pi(10 al e)^{1/2}) <= .2849e.
If y <= 3al/4, the last term is <= 3^{1/2}k, so 2u_T(y) <= al+.987e < 1. If y > 3al/4, then (y(al-y))^{1/2} <= .4331, and al-y+10e >= 2(10e(al-y))^{1/2} bounds the last term by k/(2(10e)^{1/2}) < .001, so 2u_T(y) < .87. So the level is < 1, a contradiction.
*Step 3: D < 21e+8.88e^{2/3}.* Let J' := J(2e,2e): mu(J') <= 4e, G := Gamma(J')-eta = D-R(2e)-L(2e) > D-21e. Let G > 0 (otherwise done); G <= D < 1/5, c := G/4 < .05. Lemma 3: lam_0G/2 < sup_{x<=4e}V_2(x;c), V_2(x;c) = level of the right block B of T = [1-x|c|x]. For x <= c: with the Poisson kernel of B (at distance d >= c from B it is <= (x/(2pi))d^{-2}) and u_T <= u_{hull T} <= ((1+c)(d+x))^{1/2} <= (2(1+c)d)^{1/2} there,
 V_2(x;c) <= x+2int_c^inf (x/(2pi))d^{-2}(2(1+c)d)^{1/2}dd = x+(2x/pi)(2(1+c)/c)^{1/2} <= 1.147x/c^{1/2}.
If 4e > c, then G < 16e < 8.88e^{2/3}. If 4e <= c, then lam_0G/2 < 1.147*4e*2/G^{1/2}, so G^{3/2} < 26.43e, G < 8.88e^{2/3}. In both cases D < 21e+8.88e^{2/3}.
*Step 4.* Steps 1 and 3 give .339 < l(21.5e+8.88e^{2/3}). The right side increases in e on (0,10^-4] (l > 3/2), and at e = 10^-4 it is < .248. Contradiction. QED

## 4. The remaining case e = R(.12)+L(.12) > 10^-6: elimination

By (D) and Section 2, 3/100 < D < 1/5. Grid x_i in {0,.01,.02,.035,.05,.07,.09,.12,.14,.16,.18,.2}; unknowns: D, R(x_i), L(x_i), 25 numbers. D runs through 40 equal cells [D_-,D_+] of [.03,.2]; at the start R(x_i), L(x_i) in [0,1/5]. A box (cell and intervals [R_-,R_+](x_i), [L_-,L_+](x_i)) is made smaller by the monotonicity of R, L and by R(0)+L(0) <= 1/5; it contains no failing set, if one of the following is true:
 (N) an interval is empty; (H) R_+(0)+L_+(0) <= D_-; (E) R_+(.12)+L_+(.12) <= 10^-6;
 (C) R_+(x_i)+L_+(x_j) < D_- -Phi(x_i+x_j);
 (B) the level in (B1) or (B2) with m_1 = x_i, m_2 = x_j, r = R_-(x_i), l = L_-(x_j) is < 1/(1+D_+) (levels decrease in r, l, and M >= 1/(1+D_+));
 (A) the inequalities (Z) for (x_i,x_j) hold in the whole box (R_- on the right side; on the left the maxima of 2R(0)+L(0), 2L(0)+R(0) under R(0) <= R_+(0), L(0) <= L_+(0), R(0)+L(0) <= 1/5), and with e_+ = R_+(x_i)+L_+(x_j), g = R_-(x_k)-R_+(x_i) > 0, 0 < x_k < x_i, the long block of [1+e_+-x_k|g|x_k] has level <= 1; or the same with L; or e_+ = 0. (The level increases with e_+, inclusion, and decreases in g.)
The proof is a finite tree: a box is empty for one of these reasons, or a part {value >= q} or {value <= q} of it is empty for one of these reasons and is cut off, or it is split into two boxes. **Certified result:** the tree closes in all 40 cells (1626 boxes, 33 163 steps, 13 420 levels). So no S as in (*) has e > 10^-6; by Section 3 none has e <= 10^-4. This proves (*), and with it the Theorem. QED

## 5. What is certified, and how

*Upper bounds of levels* (`rlev.py`). T = union of (a_i,b_i), i <= n. In every block one takes a number xi_i (double precision, afterwards treated as exact) and P(z) = prod(z-xi_i), F' = P/(prod(z-a_i)(z-b_i))^{1/2} = 1+O(1/z). Im F has normal derivative 0 on T, is constant (= c_i) on the i-th complementary interval, and grows inside block i up to xi_i and then decreases. If all c_i >= 0, then Im F-u_T is bounded and harmonic in the upper half-plane, >= 0 on R minus T, with normal derivative 0 on T; so Im F >= u_T, and the level of block i is <= 2(c_{i-1}+int_{a_i}^{xi_i}|F'|dx). The xi_i are chosen so that the c_i nearly vanish; the actual c_i are enclosed, and a constant makes them >= 0. The 2n integrals are computed by the rigorous adaptive quadrature of analytic functions in ball arithmetic (Arb, through python-flint 0.9.0; x = a_i+s^2 or b_i-s^2, 64 bits, tolerance 2^-36). A comparison is accepted only if the whole ball satisfies it.
*Table Phi* (`check_phi.py`). lam_0 = 25/36, zeta = .01 (binary double), 172 values mu_k from 10^-4 to .401 (ratio <= 1.05), Phi_k from .0043 to .2607 (6.7-10 % above the solution of the one-block equation for mu >= .02). (Q0), (Q1), (Q2) of Proposition 4 are checked for all k: the cells [c_-,c_+] cover [zeta Phi_k,Phi_k), and in a cell the level is taken at c_- and c' = Phi_k-c_+-Phi(m); the suprema over lengths are covered by boxes [x_1,x_2]x[y_1,y_2], in which the middle block of [1-x-y|c|x|c'|y] is bounded by the one of [1-x_1-y_1|c|x_2|c'-(x_2-x_1)|y_2], of [1-x_1-y_1|c-(x_2-x_1)|x_2|c'|y_2], or by the right block of [1-x_1-y_1|c|x_2+y_2] (inclusion, shorter gap, closed gap). The covering is checked with exact rationals. 110 005 boxes, 0 failures, 54 s on 8 cores.
*Elimination* (`check_tree.py`): exact rationals for all interval ends, ball arithmetic for the levels; 0 failures, 6 s. *Single levels* (`check_small.py`): (X1)-(X6).
The certificates were found by double precision searches (`phis.cpp`, `tree.cpp`), which are not part of the proof.

## 6. Files, checks, limits

*Files* (programs, certificates, `verify.sh`): folder `n131_hulls12` (my own store; nothing but this report was written in EX). md5: rlev.py aeee3a6a8be1ec00fc549a00f89398d3, check_phi.py 7bf9f9f832794139c4b7ea973d325f96, check_tree.py ae513fe4d5fe6118fde26cc5a4620be2, check_small.py 4f402f122e0d27c42f27e24b5c3db832, phi.cert fb0cbfb47a3f5fc99e90f860cd37812e, tree.cert 196e7fed560188331112e86a0b0cff32 (both stored with gzip). The stored copy was unpacked and run again from the beginning: all three checks end with VERIFIED.

*Checks* (none of them is part of the proof).
- Levels: comparison with an independent method (Chebyshev collocation for the half-Laplacian, no period equations) on 12 random sets with 2-4 blocks: largest difference 2*10^-9.
- (A) and (B) on random sets with 3-5 components: 296 and 280 cases, no violation.
- Proposition 4 with the table Phi, tested on arbitrary sets: for every S and J it says Gamma(J)-eta* <= Phi(mu(J)), eta* = max(0, max over windows J' of Gamma(J')+mu(J')-om_S(J')/lam_0). Hill climbing (1920 starts, 2-6 components, `p4test.cpp`): the largest ratio of the two sides found is .948.
- The checkers can fail: they reject the certificates for hull bound 1.25, for lam_0 = .68, for Phi larger by 10 %, for e_min = 10^-8, and if (A) or (B) is asked with 1 % reserve. A first control (q replaced by .6q in three cuts) was accepted: the checker recomputed these levels and the altered cuts are still true.
- Section 3 at sample points e = 10^-4,...,10^-7: all estimates hold with room (e.g. sup of V_2(x;c)c^{1/2}/x is about .54, the bound is 1.147).

*Not checked.* The quoted published results were used as they stand: Theorem P; A(S,T) = A(T,S); in [LO] (1.1), Lemma 1, Lemma A, Lemma 3, Proposition 4. I read the proofs of Lemma 3 and Proposition 4 again only to see that they need nothing but (1.2). The certificate also relies on the correctness of the ball arithmetic library and its quadrature. No second implementation of the checkers was written.

*Limits* [numerical]. The certificates have a reserve of .1 % in the levels; the four constraints with this grid stop closing already at h = 1.205. The one-set statement (*) itself has more room: for e about .01 the largest value found for the smallest test number is .955 at h = 1.2 and .976 at h = 1.35 (3 and 4 components, search only). So a larger h needs more constraints, not a new reduction. (*) is stronger than the Theorem, so its limit is not a limit of the Theorem.

Finished: 30 December 2026, 21:29 Pacific.
