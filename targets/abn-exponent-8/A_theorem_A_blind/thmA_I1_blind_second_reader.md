Curated by Paata Ivanisvili

# N131, assembly 3, Theorem A: second blind reader for the accounting inequality (I1)

Started 2026-12-31 03:12 PT. Status: finished 2026-12-31 03:42 PT.

## 0. Verdict table

| claim | verdict | where |
|---|---|---|
| **Theorem A** (given (FC), (N) and the published theorem "reductions", (i)) | **PROVED** (first reader's reductions, checked, + Theorem 1 and Proposition 2 below) | Section 3 |
| Theorem 1: noise <= C (V/h)(u/v)^{1/2} meas A_2 for two classes of blocks (short: length <= u; long: length <= V, mutual distances >= v) | PROVED | 2.0 to 2.6 |
| (I1) for one k | PROVED WITH CHANGES: with the longest length V in place of the s_j, noise and slopes defined with l^2-norms | 2.7 |
| Proposition 2: weak form of S4, replaces Proposition 3 of the first reader | PROVED | 2.8 |
| Reductions of the first reader (Lemma R, S1, W, C, S2, S5, assembly) | CORRECT, with one small correction (choice of e_j in the iteration) | Section 1 |
| S3 with the factor e^{-c Theta}, S4 with powers of N, (I1) for all k with the sum over the classes | not proved, not needed for Theorem A | - |

## 1. Critical reading of the reductions in Part 2 of the first reader

I read EX/n131_assembly3_thmA_blind_reconstruction.md (md5 65852c57535004406271bd5cf6ee67e4) completely and checked every step that is used for Theorem A.

| step | what I checked | result |
|---|---|---|
| Lemma R | both cases m >= 1/4, m < 1/4; content may be negative | correct |
| S1 | the claim "there is i in [m/2,m] with a_i <= (A/m)(R_i+beta)", small m, A >= m; the sum over the steps uses only that the removed sets are disjoint; n is an upper bound fixed before the first step | correct |
| Lemma W, Lemma C, families | tails of the kernel, support of the Fourier transform, (N) for (S n K^+,Sigma_a) | correct |
| S2 | case (i)/(ii), the 9R enlargements inside 9K_0, S1 with cells measured by |Sigma n K|/T, the first inequality with N_S(l) >= (M_0/(9T))|Sigma_{T/l}|, number of steps | correct; in the class P(R) one has |S_l| <= 2e^{3R} instead of 2e^{2R}, which changes D_1 only to C(R+1)+CRe^{-2R}T: harmless |
| S5 | V' = number of components, factor 1.1, comparison of V(l) and lW(1/l), both cases of (2) | correct |
| "the enlarged sets do not grow" | Sigma' is contained in Sigma, which has <= T^{2/5} components, a <= CT^{2/5}log T; the same for S' and a/T | correct. This is the only place where the range [T^{-2/5},T^{2/5}] is used |
| Claim, iteration | see the remark | **one small correction** |
| end of the proof | the published theorem "reductions", (i), with exchanged roles, K = e^{R_*}/eps | correct |
| (O), (T), (S3_0), Proposition 3 | read; not needed any more (Section 2 is self-contained) | - |

**Correction (iteration with the weak form of S4).** With Proposition 3 (or Proposition 2 below) one has R_{j+1} = C(log(R_j+2)/e_j)^B with a fixed B > 2. The choice e_j = eps R_j^{-1/2} of the text is then not possible: it gives R_{j+1} >= R_j^{B/2} > R_j. Take e_j := eps (log R_j)^{-2}. Then R_{j+1} <= C_eps(log R_j)^{3B}, so for R_{j+1} >= R_*(eps) we have log R_j >= 2 log R_{j+1}; hence sum_j e_j <= 2 eps (log R_*)^{-2} <= eps, and the R_j reach R_*(eps) after O(log log T) rounds. No other change.

No other gap was found. (The first reader says correctly that S3 with the factor e^{-c Theta} and S4 with powers of N are not proved by him; they are not needed for Theorem A.)

## 2. The accounting step: a complete proof of what Proposition 3 needs from (I1)

**2.0 Setting and statement.** f in L^2(S), int_{R\Sigma}|f^|^2 = 1 (f = extremal function divided by delta^{1/2}, so ||f|| <= e^{C(T+1)}). Sigma is a finite union of n_Sigma intervals, |Sigma| <= T. S lies in the closed intervals ("blocks") I_1 < ... < I_P with mutual distances >= h, P >= 2; f_q = f1_{I_q}. mu := log(2P); l := a number >= 1+log(2P)+log(T+2)+log(n_Sigma+1)+|log h|+|log V|. C, c are absolute constants, C_1 a large one. (mu and l may be replaced by larger numbers; l >= C.) For b > 0 let A(b) = {x : dist(x,Sigma) < b}; a := C_1 mu/h, A_1 := A(a), A_2 := A(2a), sig := |A_2| >= 4a.

**Theorem 1 (two classes of blocks).** *Let h <= u <= v/100, v <= V. Let every block be short (length <= u) or long (length <= V), and let any two long blocks have distance >= v (short blocks may be anywhere at distances >= h). Then there is a set N* containing A_2 with*
    |N*| <= C(V/h)(u/v)^{1/2} |A_2|,   |f_q^(x)| <= e^{Cl} for all x not in N* and all q.
*Hence for every block K: log int_K|f|^2 <= C(V/h)(u/v)^{1/2}|S n K||A_2| + Cl.*
(The plain balance gives V/h. The gain (u/v)^{1/2} is all that is needed. No condition on the number of long blocks or on short-long distances.)

*Idea.* (1) Not the maximum of the pieces, but the l^2-norm of a VECTOR of holomorphic functions is used on the gaps; its logarithm is subharmonic, so there is no error log P per step, and steps of any size r > 0 are allowed. The error log P occurs only when one passes from Sigma to the gaps; Sigma is thickened by a >= C_1 log(2P)/h, so it is absorbed. (2) Ties of two long blocks do not produce any lead of the long blocks; the lead comes only from A_2. (3) Therefore the weak-type estimate is not needed: the lead that leaves a neighbourhood of A_2, in which A_2 and the long-long ties have density <= kappa, is at most C kappa times the whole.

**2.1 Kernels.** P_eta = Poisson averages on R; for r > 0, K_r[g](x) := mean over phi in [0,2pi] of P_{r|sin phi|}[g](x+r cos phi) (= mean over the circle |z-x| = r of the function P_{|Im z|}[g](Re z)); below always eta = r|sin phi|. K_r is the convolution with an even probability density. Kb := average of K_r over r in [r_0,2r_0].
(K1) If |psi| <= 1, |psi'| <= 1/L, |psi''| <= 1/L^2 and r <= L, then |K_r psi-psi| <= Cr/L. [The term r cos(phi) psi'(x) has mean 0, the second order term is <= r^2/L^2, and |P_eta psi-psi| <= C eta/L.] If psi = sup_i psi_i with such psi_i (finitely many), then psi-K_r psi <= Cr/L (take the i with psi(x) = psi_i(x) and K_r psi >= K_r psi_i).
(K2) Let X_n be the random walk with transition kernel Kb. If |A| < oo, its exit time tau_A from A satisfies sup_x E_x tau_A <= C(1+|A|/r_0). [The Fourier transform of K_r is k(r xi), k(s) = (1/pi)int_0^pi exp(2 pi i|s|e^{i phi})d phi = 1-(2/pi)Si(2 pi|s|); so |k| < 1 for s not 0, k(s) <= 1-c|s| for |s| <= 1, and k(s) = O(1/|s|) with an oscillating main term cos(2 pi s)/(pi^2|s|); the average over r in [r_0,2r_0] is O((r_0 xi)^{-2}). So X_n-X_0 has a density <= C/(n r_0), P_x(tau_A > n) <= C|A|/(n r_0) <= 1/2 for n >= C(1+|A|/r_0); iterate with the Markov property.]
(K3) For g >= 0: mean over r in [r_0,2r_0] and phi of min(pi h eta,P_eta[g](x+r cos phi)) >= c min(h r_0,Kb[g](x)). [For |sin phi| >= 1/2 one has eta >= r_0/2 and P_eta[g](x+r cos phi) >= cP_{r_0}[g](x); and the density of Kb is <= C/r_0 everywhere and <= Cr_0/t^2 for |t| >= 4r_0, so Kb[g] <= CP_{r_0}[g].]

**2.2 The functions.** Let c_j be the midpoint of the gap between I_j and I_{j+1}, L_j = sum_{q<=j}f_q^, R_j = sum_{q>j}f_q^ (1 <= j <= P-1), G_j(z) = e^{2 pi i c_j z}L_j(z) for Im z > 0, G_j(z) = -e^{2 pi i c_j z}R_j(z) for Im z < 0, G = (G_j)_j, ||G|| = l^2-norm. Floor m := 20 l. On R define
    w := max(m, log||G(x+i0)||, log||G(x-i0)||),  y := max(m, (1/2)log sum_{q short}|f_q^|^2),  Y := max(m, (1/2)log sum_{q long}|f_q^|^2),  M := max(y,Y).
They are continuous, equal to m for large |x| (f_q^ -> 0), and
 (1) y <= w+mu, Y <= w+mu, w <= M+mu on R. [f_q^ = L_q-L_{q-1}, f_P^ = R_{P-1}, and |L_j|,|R_j| <= sum|f_q^|.]
 (2) *If dist(x,Sigma) > r, then w(x) <= mean_phi max(P_eta[w](x+r cos phi)-pi h eta, m)+E_r(x), where E_r >= 0, ||E_r||_{L^2(R)} <= 3e^{-m}P^{1/2}.*
*Proof.* e^{-pi i h z}G_j(z) = int_{t<c_j}f(t)e^{2 pi i(c_j-h/2-t)z}dt is in H^2 of the upper half-plane (c_j-h/2-t >= 0 on the support), and in the same way e^{pi i h z}G_j in the lower one. The logarithm of the norm of an H^2 vector is at most the Poisson integral of its boundary values, so log||G(x'+-i eta)|| <= P_eta[w](x')-pi h eta. (*) The jump of G_j on R is e^{2 pi i c_j x}f^(x), so G_j is the Cauchy integral of this function. Write G = A+B, A_j = Cauchy integral of e^{2 pi i c_j x}f^1_Sigma, B_j = that of e^{2 pi i c_j x}f^1_{R\Sigma}. A is holomorphic in C\Sigma; B_j is in H^2 of both half-planes with norms <= 1, so int||B(x+-i eta)||^2dx <= P for all eta >= 0. Use log(alpha+beta) <= max(log alpha,m)+e^{-m}beta twice: log||G(x+-i0)|| <= max(log||A(x)||,m)+e^{-m}||B(x+-i0)||; log||A(x)|| <= mean_phi log||A(x+re^{i phi})|| (log||A|| is subharmonic in the disc, which does not meet Sigma); and log||A(z)|| <= max(log||G(z)||,m)+e^{-m}||B(z)||, then (*). E_r is the sum of the three terms with B. QED
 (3) *y <= K_r[y]+2ur and M <= K_r[M]+2Vr on R for all r > 0.* [F_q(z) = e^{2 pi i b_q z}f_q^(z), b_q = centre of I_q; e^{pi i u z}(F_q)_{q short} is in H^2 of the upper half-plane, so log||(F_q)(x+i eta)|| <= P_eta[y](x)+pi u eta, the same below; log||(F_q)|| is subharmonic in C; mean of |sin phi| = 2/pi.]
 (4) *If dist(x,Sigma) > r and Y(x) > y(x)+4mu, then Y(x) <= 4mu+mean_phi max(P_eta[Y]-2v eta, P_eta[y])(x+r cos phi)+E_r(x)* (E_r as in (2), perhaps with 6 in place of 3).
*Proof.* Let J_1 < ... < J_k be the long blocks. If k = 1: off Sigma f^ = B_j(x+i0)-B_j(x-i0), so |f_{J_1}^| <= P^{1/2}e^y+2||B||, and Y > y+4mu gives Y <= m+1+E_r. Let k >= 2. In the gap between J_i and J_{i+1} take c_i* = its centre, or, if the centre has distance < h/2 from a short block, the next point with distance h/2 from this block. So c_i* is in no block and has distance >= v/2-u-h >= v/3 from all long blocks. Let G* = (G_{c_i*})_i, G_c defined as above with the cut c. A long f_q^ is a difference of two components of G*(x+i0) (or, for J_k, a component of G*(x-i0)), up to a sum of short f_q^, which is <= P^{1/2}e^{y(x)} <= P^{1/2}(2P)^{-4}e^{Y(x)}. So Y(x) <= 2mu+max log||G*(x+-i0)||. As in (2) (cut c_i* instead of c_j, same B-estimates) max(log||G*(x+-i0)||,m) <= mean_phi max(log||G*(x+re^{i phi})||,m)+E_r(x), and in the half-planes |G_c(x'+-i eta)| <= sum_q exp(P_eta[log|f_q^|](x')-2 pi dist(c,I_q)eta), where the long q have 2 pi dist >= 2v. QED
 (5) *Tails.* With om = C(T+1)/h: int_{dist(x,Sigma)>om}|f_q^|^2 <= 4 for all q. [Take the cut-off w_q = 1_{I_q+(-h/2,h/2)} * (normalized (sin)^n-kernel) with spectrum in [-om,om], |w_q-1| <= e^{-C(T+1)} on I_q, |w_q| <= e^{-C(T+1)} on the other blocks: fw_q = f_q+O(1) in L^2, and off A(om) (fw_q)^ = (f^1_{R\Sigma})*w_q^.] Since w > m implies max_q|f_q^| >= e^{m-2mu}, |{w > m}| <= |A(om)|+4P <= e^{4l}. So int_{{w>m} u A_2}E_r <= e^{-15 l} for all r.

**2.3 Step A: the long-long ties, thick and thin part.** kap := (u/v)^{1/2} <= 1/10, lam := 1000mu/kap, r_1 := kap lam/v = 1000mu/v (so r_1 <= a/2 for C_1 large, because v >= 100h).
    DL := {x not in A_2 : Y(x) > y(x)+lam},   DL_thick := {x in DL : |DL n (x-r_1,x+r_1)| >= kap r_1}.
 (6) |DL_thick| <= C(V/v) sig + e^{-14 l}.
*Proof.* w-m >= 0 is bounded with compact support, so int(w-K_{r_1}[w]) = 0. Upper bounds for w-K_{r_1}[w] at x: (a) x in A_2: w <= M+mu <= K_{r_1}[M]+2Vr_1+mu <= K_{r_1}[w]+2Vr_1+2mu <= K_{r_1}[w]+3Vr_1, since Vr_1 >= vr_1 = 1000mu. (b) x not in A_2, w(x) > m: <= E_{r_1}(x) by (2). (c) w(x) = m: <= 0. (d) x in DL_thick: by (1), (4) w(x) <= Y(x)+mu <= 5mu+mean max(P_eta[Y]-2v eta,P_eta[y])+E_{r_1}(x). Here Y <= w+mu everywhere, y <= w+mu everywhere and y < Y-lam <= w+mu-lam on DL; so P_eta[y] <= P_eta[w]+mu-lam P_eta[1_DL], and w(x) <= K_{r_1}[w](x)+6mu-mean_phi min(2v eta, lam P_eta[1_DL](x+r_1cos phi))+E_{r_1}(x). For |sin phi| >= 1/2 (2/3 of the circle) 2v eta >= 1000mu and P_eta[1_DL](x+r_1cos phi) >= (1/(10 pi r_1))kap r_1, so the minimum is >= 1000mu/(10 pi), the mean is >= 21mu, and w(x)-K_{r_1}[w](x) <= -15mu+E_{r_1}(x). Summing up: 15mu|DL_thick| <= 3Vr_1 sig+e^{-15l} = 3000mu(V/v)sig+e^{-15 l}. QED

**2.4 Step B: the neighbourhoods.** Q := A_2 u DL_thick. O := union of all open intervals I with |Q n I| > kap|I|; so |O| <= (2/kap)|Q|, and |Q n I| <= kap|I| for every open interval I that is not contained in O. A_2 is contained in O. Let JJ be the (finite) set of the components J of O that meet A_2; kJ = interval with the same centre and k times the length; U_2 = union of the 2J, U_4 = union of the 4J, J in JJ. J contains a component of A_2 (length >= 4a), and every interval I that contains it with |I| < 4a/kap lies in O; so |J| >= 4a/kap. Further |U_4| <= 4|O| <= (8/kap)|Q| <= (C/kap)(V/v)sig (v <= V).
    D := A_2 u (DL n U_4).
 (7) |D n 2J| <= 5kap|J| for J in JJ. [2J contains the end points of J, so |Q n 2J| <= 2kap|J|. An interval of length r_1 that contains a point of DL\DL_thick contains less than kap r_1 of DL; 2J is covered by <= 2|J|/r_1+1 such intervals, r_1 <= |J|: together <= 3kap|J|.]
Let r_0 := e^{-5 l}/h (so r_0 is much smaller than a, r_1), X_n the walk with kernel Kb, tau = exit time from D (finite, |D| < oo).
 (8) *For x in A_2: P_x(X_tau not in U_2) <= C kap.* *Proof.* Let x in J. Let psi = 0 on J, psi = 1 off 2J, 0 <= psi <= 1 smooth on the scale |J|. For the exit time tau' from D n 2J: P_x(X_{tau'} not in 2J) <= E_x psi(X_{tau'}) = psi(x)+E_x sum_{n<tau'}(Kb psi-psi)(X_n) <= 0+C(r_0/|J|)E_x tau' <= C(r_0/|J|)(1+5kap|J|/r_0) <= C kap by (K1), (K2), (7). If X_{tau'} is in 2J, it is in 2J\D, so tau = tau' and X_tau is in 2J. QED

**2.5 Step C: the comparison function.** Smooth functions 0 <= chi_A, chi <= 1: chi_A = 1 on A_1, = 0 off A_2 (scale a); chi = sup_J chi_J, chi_J = 1 on 2J, = 0 off 4J (scale |J| >= 4a/kap). By (K1), for r in [r_0,2r_0]: 4mu(chi_A-K_r chi_A) <= C mu r/a <= Vr and 4lam(chi-K_r chi) <= C lam kap r/a = 1000C mu r/a <= hr <= ur (C_1 large).
    W := max(w, M-2mu+4mu chi_A).   So w <= W, W = w off A_2 (M-2mu < w), and
 (9) W <= K_r[W]+3Vr 1_{A_2}+E_r on R. [If W(x) = w(x), then x is not in A_1 (there M+2mu > w), so (2) applies. Otherwise x is in A_2, and W(x) <= K_r[M]+2Vr-2mu+4mu chi_A(x) <= K_r[W](x)+3Vr by (3).]
    Z(x) := 6Vr_0 E_x #{0 <= n < tau : X_n in A_2} for x in D, Z := 0 off D.   So Z = 6Vr_0 1_{A_2}+Kb[Z] on D; Z is bounded.
    **Phi := max(W-Z, y-2lam+4lam chi, m).**
Phi-m is >= 0, bounded, with compact support, so int(Phi-Kb[Phi]) = 0. Let Eb be the average of E_r over r in [r_0,2r_0]. Bounds for Phi-Kb[Phi] at x:
 *Case 1, Phi(x) = m:* <= 0.
 *Case 2, Phi(x) = y(x)-2lam+4lam chi(x):* by (3) <= 4ur_0+2ur_0 = 6ur_0. *This case occurs only for x in U_4:* if x is not in U_4, then chi(x) = 0, x is not in D, Z(x) = 0, and y(x)-2lam < y(x)-mu <= w(x) <= W(x)-Z(x).
 *Case 3, x in D, Phi(x) = W(x)-Z(x):* by (9) W(x)-Z(x) <= Kb[W](x)+6Vr_0 1_{A_2}(x)+Eb(x)-Z(x) = Kb[W-Z](x)+Eb(x) <= Kb[Phi](x)+Eb(x).
 *Case 4, x not in D, Phi(x) = W(x) > m* (Z(x) = 0). Then x is not in A_2 and W(x) = w(x). *Moreover x is not in U_2:* on U_2\D we have x not in DL, so M(x) <= y(x)+lam and w(x) <= y(x)+lam+mu < y(x)+2lam = y-2lam+4lam chi, a contradiction. By (2), W <= Phi+Z and Phi >= m,
    Phi(x) <= mean_phi max(P_eta[Phi]+P_eta[Z]-pi h eta, m)+E_r <= K_r[Phi](x)+K_r[Z](x)+E_r(x)-mean_phi min(pi h eta, P_eta[Phi-m](x+r cos phi)).
 Average over r in [r_0,2r_0] and call the last term co(x) >= 0: Phi-Kb[Phi] <= Kb[Z]+Eb-co at x.
**The leak.** Let X := R\(D u U_2). With the symmetric operator Gr = sum_n (1_D Kb 1_D)^n on L^2(D): Z = 6Vr_0 Gr 1_{A_2}, so
    int_X Kb[Z] = 6Vr_0 <Gr 1_{A_2}, Kb 1_X>_D = 6Vr_0 int_{A_2}(Gr Kb 1_X)(x)dx = 6Vr_0 int_{A_2}P_x(X_tau in X)dx <= C kap V r_0 sig   by (8).
**Balance.** 0 = int(Phi-Kb[Phi]) gives int_{case 4}co <= 6ur_0|U_4|+C kap Vr_0 sig+e^{-15 l}.
Let x be in case 4 with Phi(x) >= m+2hr_0. Since Phi(x)-m <= Kb[Phi-m](x)+Kb[Z](x)+Eb(x), either Kb[Z](x)+Eb(x) >= hr_0, or Kb[Phi-m](x) >= hr_0 and then co(x) >= chr_0 by (K3). So the set of these x has measure <= (C/(hr_0))(ur_0|U_4|+kap Vr_0 sig+e^{-15 l}) <= C((u/h)|U_4|+kap(V/h)sig)+e^{-9 l}.

**2.6 End of the proof of Theorem 1.** N* := U_4 u {w > m+1}. If x is not in U_4 and w(x) > m+1, then chi(x) = 0, x is not in D, Phi(x) = w(x): x is in case 4 and Phi(x) >= m+2hr_0. So by 2.5 and |U_4| <= (C/kap)(V/v)sig
    |N*| <= C((u/h)(1/kap)(V/v)+kap V/h) sig+e^{-9 l} = 2C(V/h)(u/v)^{1/2} sig+e^{-9 l},
and e^{-9 l} <= sig, (V/h)(u/v)^{1/2} >= (uv)^{1/2}/h >= 1. Off N* |f_q^| <= e^{w+mu} <= e^{m+1+mu} by (1). For a block K, (5) gives int_{R\N*}|f_K^|^2 <= 4+e^{2(m+1+mu)}|A(om)| <= e^{Cl}, and (N) for the pair (S n K,N*) gives int_K|f|^2 = int_R|f_K^|^2 <= e^{C_0|S n K||N*|+C_0}e^{Cl}. QED

**2.7 Relation to (I1).** The proof with a free kap in (0,1/10] gives, for the noise {w > m+1} outside A_2 u DL (the ties in which a short block takes part),
    h |noise of the short blocks| <= C( kap^{-1} u d + kap V sig ),   d := |A_2|+|DL_thick|;
kap = (u/V)^{1/2} gives h|noise| <= C(uV)^{1/2}d. This is (I1) for one k (s_k = u, t_is_i = h for the short classes), with the length V of the longest block in place of the lengths s_j of the single classes and with "tie" and "slope" defined by the l^2-norms above. The first reader's two missing points: (1) *step size:* there is no additive error per step for the vector G; the long-long ties of size much smaller than l/v ("the long blocks may lead slightly on a set whose measure I cannot bound") are the set DL\DL_thick: its measure is not bounded here either, but it has density <= kap on the scale r_1, so the walk leaves it at once, and it is a set where the G-inequality (2) holds anyway; it is used only inside U_4. (2) *weak-type estimate:* replaced by (8), which holds for every set.

**2.8 Weak form of S4 (replaces Proposition 3 of the first reader).**
**Proposition 2.** *Let N = |S_h|/h >= C, rho = (log N)^{-1/7}. All h-clusters K with hull <= 20h, except some of total length <= 2 rho|S_h|, satisfy content(K) <= C rho^{3/2} N|S n K||A_2|+Cl, A_2 = {dist(x,Sigma) < 2C_1 log(2P)/h}, P = number of h-clusters.*
*Proof.* V_0 := |S_h| = Nh. In [20h,rho^2V_0) there are >= log(rho^2N/20)/(4 log(1/rho))-1 >= rho^{-6} disjoint windows [u,rho^{-4}u) (log N = rho^{-7}, N >= C). The h-clusters (lengths measured in S_h) have total length V_0; so there is a window such that the clusters with hull length in it have total length <= rho^6V_0. Call a block big, if its length is >= u. At the beginning the blocks are the hulls of the h-clusters; <= rho^6V_0/u of the big ones are shorter than rho^{-4}u, and <= rho^4V_0/u are longer. Put v = rho^{-3}u. As long as two big blocks have a distance < v, replace them and everything between them by one block. Every step lowers the number of big blocks, so there are <= 2rho^4V_0/u steps, and each adds a gap of length < v: together <= 2rho V_0. A small cluster that is swallowed lies in one of these gaps with its h/2-neighbourhood, so the swallowed ones have total length <= 2rho V_0 in S_h. At the end all blocks have length <= V := 2V_0, big blocks have mutual distances >= v >= 100u, v <= rho^3V_0 <= V, the other blocks have length < u, all distances are >= h. Theorem 1 gives the claim for every small cluster that was not swallowed, with (V/h)(u/v)^{1/2} = 2N rho^{3/2}. QED (P >= 2, because one cluster with hull <= 20h has N <= 21.)

## 3. Completion of Theorem A

**Theorem A.** *(FC) implies: for every eps there is C(eps) with E(S,Sigma) <= (pi+eps)|S||Sigma|+C(eps) for all finite unions whose lengths, gaps and hulls lie in [T^{-2/5},T^{2/5}] (|S| = 1) and in T[T^{-2/5},T^{2/5}] (|Sigma| = T).*

*Proof.* As in the first reader's section "Theorem A from S1, S2, S4, S5", with Proposition 2 in place of S4. I write out the part that changes. T >= T_0(eps); P(R), R_0 = (2/5)log T+1 as there.
**Claim'.** For R_1(eps) <= R <= R_0, 0 < e <= 1 and (S',Sigma') in P(R): at a cost <= eT+T^{1/2} one reaches a pair in P(R'), R' = C(log(R+2)/e)^5+C log(R/e).
Put M_0 = (C/e)R log(R+2), log N_0 = (C log(R+2)/e)^5. For the present pair:
 (1) if S2 (with M_0) fails for a dyadic l in [e^{-2R},e^{2R}], make a step of the first reader's proof of S2: a family of >= N/10 cells, cost <= (CR/M_0)N T max|cell|+D_1 (cells of Sigma' measured in units of T).
 (2) If S2 holds and there is a dyadic h in [e^{-R},e^R] with N := |S'_h|/h >= N_0 such that the h-clusters of length <= 20h have total length >= |S'_h|/20: apply Proposition 2 to the pair (S',Sigma'), its extremal function f divided by delta^{1/2}. All numbers in l have logarithms <= C log T (number of h-clusters <= N <= 2e^{3R}, h >= T^{-2/5}/e, the number of components of Sigma' is <= T^C; only |A(om)| is needed, and A(om) of Sigma' lies in that of Sigma). A_2 lies in {dist(x,Sigma) <= C(log T)T^{2/5}}, so |A_2| <= T+CT^{4/5}log T <= 2T. As 2rho <= 2(log N_0)^{-1/7} <= 1/40, the good clusters have total length >= |S'_h|/40; they are >= N/800 in number, and by Lemma R the removal of any family K' of them costs <= C(log N_0)^{-3/14}N T max_{K'}|S' n K|+C log T. For Sigma' the same with exchanged roles (scales Th, blur <= C(log T)T^{-3/5} of S, |A_2(S)| <= 2).
 S1 (first reader), applied to each of the four kinds of steps, makes the choice of the families: a step (1) lowers a number of cells by the factor 19/20, a step (2) lowers |S'_h| (or |Sigma'_{Th}|) by the factor 1-1/1600. All these numbers never increase and lie between bounds with ratio e^{CR}; there are <= CR scales; so n <= CR^2 steps. Total cost <= C log(R+2)[R/M_0+(log N_0)^{-3/14}]T+CR^2(R+log T+Re^{-2R}T) <= eT+T^{1/2}, because 5*3/14 > 1 [(C log(R+2)/e)^{-15/14} log(R+2) <= e/C for a large constant C], R >= R_1(eps), e >= eps(log R)^{-2}.
 At the end S2 and (H) hold with M_0, N_0, and S5 gives P(R'), R' = C log(M_0N_0) (if R' >= R there is nothing to prove).
*Iteration.* e_j = eps(log R_j)^{-2} as in Section 1: after O(log log T) rounds R_j <= R_*(eps), sum e_j <= eps, and the additive errors are O(T^{1/2}log log T). So E(S,Sigma) <= E(S',Sigma')+2eps T, S' in <= e^{R_*} intervals of length <= e^{R_*}. If |S'| <= eps, (N) gives E <= C_0 eps T+C_0; otherwise the published theorem "reductions", (i), with exchanged roles, gives E(S',Sigma') <= (pi+eps)T+C(eps) under (FC). QED

*Remark.* The number 2/5 may be replaced by any theta < 1/2: |A_2| <= T+CT^{2theta}log T is all that is used. (R_0 = theta log T+1.)

*Quoted:* (N) for measurable sets (Nazarov); the published theorem "reductions", (i), of the sheet N131; (FC) as the hypothesis. *Own proofs of the first reader that I checked and use:* Lemma R, S1, Lemmas W, C, S2, S5. *Own:* Theorem 1, Proposition 2, the correction in Section 1. S3 with the factor e^{-c Theta}, S4 with powers of N, S6 and (V') are not needed.

## 4. Independence, checks

Opened for this task: the first reader's report, the two statement files (level 1, level 2) and my own level 2 report on Theorem 9. Not opened: the constructors' folders, the n131 audit folders, other reports. No git write commands. No computer was used in the proofs. A floating point sanity check (n131_thmA_I1_code/check_ineq.py, five small pairs, E between 3 and 18, about 1500 random circles for (2) and 1800 for (3)) found no violation of (2) and (3). The published theorem "reductions", (i), was compared with the text of the sheet N131 (commit 4a52d912d, Section 3.1): it is quoted correctly (all measurable E; Sigma measurable, in at most K intervals of length at most K|Sigma|). This report has been proofread only by its author; Section 2 needs an independent check.
Points where a hostile reader should look first: (i) inequality (2), which has no additive error although the cut changes from point to point (vector function G); (ii) case 4 in 2.5, the claim that x is not in U_2; (iii) the leak formula with the walk and (8).
