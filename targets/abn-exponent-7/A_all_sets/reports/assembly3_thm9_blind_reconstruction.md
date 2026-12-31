Curated by Paata Ivanisvili

LEVEL 2. (First version, 23:55 PT: level 1, partial, with a level 2 request; Sections 1 to 4 are unchanged since then.)

# N131, uniform constants: Theorem 9 (scales in [e^{-R},e^R], R <= T^{c_*}), blind reconstruction

Inputs: `EX/blind_inputs/N131_assembly3_level1.md` (md5 614c7ce0308cad84b2b1f5e6d276ced0), started 2026-12-30 23:03 PT; `EX/blind_inputs/N131_assembly3_level2.md` (md5 bf4c00448700ea722c51c0e3d9605574), opened 2026-12-31 00:05 PT. Status: 2026-12-31 01:20 PT.

## 0. Verdict table

| claim | verdict | level | where |
|---|---|---|---|
| **Theorem 9** | **PROVED WITH CHANGES, given (FC), Theorem A, S3 and ONE more quoted statement for the top window: S7 there, or S4 with 20h replaced by Ah** | 2 | Section 5 (5.4, 5.7) |
| Proposition 1: at most T^{1/30} components in S and in Sigma, NO condition on the scales | PROVED (from Theorem A) | 1 | Section 1 |
| Lemma 2 (dust lemma) | PROVED | 1 | Section 2 |
| Theorem 3: hull S <= T^{1/50} meas S, hull Sigma <= T^{1/50} meas Sigma, NO lower bound on lengths and gaps (all measurable sets) | PROVED (from Theorem A) | 1 | Section 3 |
| Lemma 4 (sharp folding, all measurable sets) | PROVED | 1 | Section 4 |
| S2 in the form needed (M_0 = T^{eps_9}) | PROVED | 2 | 5.1, 5.2 |
| S1 | PROVED (other constant than 40), not used | 2 | 6.3 |
| S7 for nearly solid windows (meas S_D <= T^{eps_0} meas S_h, D/h about T^{1/64}) | PROVED from S3 | 2 | 6.1, Proposition 6 |
| S7 in general; needed only in the top window T^{-1/64}l_1 <= h < l_1 (few cells, blur of Sigma harmless) | **NOT PROVED**, quoted | 2 | 5.6, 6.1' |
| Variant: Theorem 9 from S3 and S4 with hulls <= Ah (A a large absolute constant) instead of 20h; S7 not needed | PROVED (S4_A is an assumption, slightly stronger than S4) | 2 | 5.7, Proposition 7 |
| S3 | quoted (as allowed) | 2 | used in Proposition 6 |
| S5, S6 (and S4 as stated) | not used | | |

*What is missing for a proof from S3 and S4 alone:* S4 is stated for hulls <= 20h; I need it for hulls <= Ah with a large absolute constant A (and with R in place of log T). The reader who reconstructs S4 can probably say at once whether his proof gives this.

*Changes against the level 2 plan:* S1, S5, S6 are not needed; S4 and Theorem 3 only in the variant 5.7. The proof has three ingredients: the removal of small clusters with a power gain (S7), the fact that a power gain at each of the at most 7R <= 7T^{c_*} scales is summable (this is where R <= T^{c_*} is used), and Proposition 1.

Conventions. |S| = 1, |Sigma| = T (dilation). PW_Sigma = {F in L^2 : F^ = 0 off Sigma}. delta(S,Sigma) = min{int_{R\S}|F|^2 : F in PW_Sigma, ||F||_2 = 1}, E = log(1/delta). E increases with S and with Sigma, E(S,Sigma) = E(Sigma,-S). (N): E <= C_0|S||Sigma|+C_0. It is enough to prove E <= (pi+eps)T for T >= T_0(eps); for T <= T_0 use (N). C, c > 0 are absolute constants.

## 1. Few components

**Lemma 0 (cut-off).** *Let S = S_1 u ... u S_m, hulls of the S_k disjoint with mutual distances >= D, A := |S||Sigma|+1. There is C_2 such that for omega = C_2(A+log m)/D: E(S,Sigma) <= max_k E(S_k,Sigma+[-omega,omega])+log m+C, provided |Sigma+[-omega,omega]| <= 2|Sigma|.*
*Proof.* Let n be an even integer, eta_n(x) = (sin(pi x/n)/(pi x/n))^n: spectrum in [-1/2,1/2], int eta_n >= 1, eta_n(x) <= (n/(pi|x|))^n. Let r(x) = omega eta_n(omega x)/int eta_n, chi_k = 1_{I_k}*r, I_k = hull S_k+[-D/2,D/2]. If omega D/2 >= n, then 0 <= chi_k <= 1, chi_k has spectrum in [-omega,omega], and with tau = 4pi^{-n}: chi_k >= 1-tau on S_k, chi_k <= tau on S_j, j not k. Let F in PW_Sigma, ||F||_2 = 1, int_{R\S}|F|^2 = delta(S,Sigma) =: delta <= 1/2 (else nothing to prove), E_* = max_k E(S_k,Sigma+[-omega,omega]) <= 2C_0A+C_0. chi_kF has spectrum in Sigma+[-omega,omega], so (1-tau)^2int_{S_k}|F|^2 <= e^{E_*}int_{R\S_k}|chi_kF|^2 <= e^{E_*}(delta+tau^2). Sum over k: 1/2 <= 2m e^{E_*}(delta+tau^2). With n = the even integer next to C_3(A+log m) we have 2m e^{E_*}tau^2 <= 1/4, so delta >= e^{-E_*}/(8m). QED

**Proposition 1.** *Assume (FC). For every eps there is C(eps) with E(S,Sigma) <= (pi+eps)T+C(eps) for all S, Sigma with at most N = T^{kap} components each, kap = 1/30 (no condition on lengths, gaps, hulls).*
*Proof.* Let a = T^{-2kap}, b = T^{1-2kap}. Replace S by S+[-a,a] and fill all gaps shorter than a; replace Sigma by Sigma+[-b,b] and fill all gaps shorter than b. E does not decrease, the measures become <= 1+3T^{-kap}, <= T(1+3T^{-kap}), all lengths and gaps are >= a, >= b. Now collect the components of S in clusters: neighbours at distance < D = T^{4kap} belong together. Then the clusters S_k have mutual distances >= D and hulls <= 2+ND <= T^{6kap}. Lemma 0: omega <= CT^{1-4kap}, which adds at most 2N omega <= T^{1-2kap} to |Sigma| and leaves lengths, gaps >= b/2. In the same way (roles exchanged) cut Sigma into clusters Sigma_l with hulls <= T^{1+6kap}; this thickens S_k by <= CT^{-4kap}. So E(S,Sigma) <= max_{k,l}E(S_k',Sigma_l')+C log T, where |S_k'| <= 1+5T^{-kap}, |Sigma_l'| <= T(1+5T^{-kap}), lengths and gaps are >= a/2 and >= b/2, hulls <= 2T^{6kap} and <= 2T^{1+6kap}. T' := |S_k'||Sigma_l'| >= ab/4 = T^{1-4kap}/4, and after division by |S_k'| in [a/2,2], |Sigma_l'| in [b/2,2T] all scales are in [T^{-2kap}/4,4T^{8kap}], which is contained in [T'^{-2/5},T'^{2/5}] for large T (8/30 < (2/5)(26/30)). Theorem A gives E(S_k',Sigma_l') <= (pi+eps/2)T'+C(eps/2) <= (pi+eps)T. QED

## 2. The dust lemma

For S measurable, x real, w > 0, 0 < eta <= 1 call the scale w *dusty at x* if |(x-w,x+w)\S| >= 2 eta w.

**Lemma 2.** *There are absolute constants c_0 in (0,1), C such that: let Sigma be contained in an interval of length L, F in PW_Sigma, ||F||_2 = 1, int_{R\S}|F|^2 <= e^{-2M}, M >= 0. If x is real and K of the scales w_j = 4^jw_0, 0 <= j <= J, are dusty at x, then*
    |F(x)|^2 <= exp(-2M(1-(1-c_0eta)^K)+C L w_J+C log(2+L)+C log(2+1/(eta w_0))).                  (2.1)
*Proof.* Multiply F by a character: Sigma in [-L/2,L/2]. F is entire, |F(u+iv)| <= L^{1/2}e^{pi L|v|}. Let U = log|F| (subharmonic), m_j = sup{U(z) : |z-x| <= w_j}, m_{J+1} = sup{U(z) : |z-x| <= 4w_J} <= (1/2)log^+L+4pi L w_J.
Let w = w_j be dusty at x, E = (x-w,x+w)\S, |z-x| <= w. Start a planar Brownian motion at z, stop it on the circle |zeta-x| = 2w, and then at the exit from the half-disc {|zeta-x| < 3w, +-Im zeta > 0} that contains the point reached. The law nu of the end point satisfies U(z) <= int U dnu; it lives on [x-3w,x+3w] and on the circle |zeta-x| = 3w; by scaling its density on (x-w,x+w) lies between c_1/w and C_1/w (harmonic measure of the disc from |z-x| <= w, then of the half-disc from the points 2we^{i phi}). So nu(E) >= 2c_1eta =: q, and by Jensen's inequality
    int_E U dnu <= nu(E)(1/2)log(nu(E)^{-1}(C_1/w)int_E|F|^2) <= nu(E)a,  a := -M+(1/2)log^+(C_1/(2c_1eta w_0)).
On the rest U <= m_{j+1}. So m_j <= max{a,qa+(1-q)m_{j+1}}. At a scale that is not dusty m_j <= m_{j+1}. Hence (m_0-a)^+ <= (1-q)^K(m_{J+1}-a)^+ <= (1-q)^K(M+m_{J+1}^+), and U(x) <= m_0 <= -M(1-(1-q)^K)+(1/2)log^+(C_1/(qw_0))+m_{J+1}^+. This is (2.1) with c_0 = 2c_1. QED

## 3. Small scales are harmless

**Proposition 3'.** *Let 0 < eps < 1/10, b >= 0, kap > 0. There is T_0 such that for T >= T_0: if |S| = 1, |Sigma| = T, S measurable, Sigma measurable and contained in an interval of length T^{1+b}, then there is a union S' of at most T^{b+2kap} intervals with |S'| <= 1+eps, S' within distance 1 of S, and E(S,Sigma) <= E(S',Sigma)+eps T.*
*Proof.* L = T^{1+b}, eta = eps/8, w_0 = T^{-b-2kap}, J = [kap log_4T], so w_J <= T^{-b-kap}, L w_J <= T^{1-kap}. Fix K = K(eps) with (1-c_0eta)^K C_0 <= eps/4. Let F be extremal, int_{R\S}|F|^2 = delta(S,Sigma) = e^{-2M}, 2M = E(S,Sigma) <= C_0T+C_0. Let S_d be the set of x in S at which at least K of the scales w_0,...,w_J are dusty. By (2.1), |F|^2 <= e^{-2M+eps T/2} on S_d for large T. For x in S_a = S\S_d there is a scale w(x) among the w_j that is not dusty (J+1 > K). Let V be the union of the intervals (x-w(x),x+w(x)), x in S_a. Finitely many of these intervals have a subfamily with the same union and multiplicity <= 2; so for their union Q |Q\S| <= sum|I\S| <= eta sum|I| <= 2 eta|Q|, |Q| <= 1/(1-2eta). Hence |V| <= 1/(1-2eta) <= 1+4eta; the components of V have lengths >= 2w_0, so there are at most 1/w_0 of them. Put S' = V. S\S' is contained in S_d (up to a null set), so
    delta(S',Sigma) <= int_{R\S'}|F|^2 <= int_{R\S}|F|^2+int_{S_d}|F|^2 <= e^{-2M}(1+e^{eps T/2}). QED

**Theorem 3.** *Assume (FC). For every eps there is C(eps) with E(S,Sigma) <= (pi+eps)|S||Sigma|+C(eps) for all measurable S, Sigma such that, with T = |S||Sigma|, S is contained in an interval of length T^{1/50}|S| and Sigma in one of length T^{1/50}|Sigma|.* So in Theorem 9 the lower bound e^{-R} for lengths and gaps is not needed when the hulls are at most T^{1/50} (relative).
*Proof.* |S| = 1. Proposition 3' with b = 1/50, kap = 1/300 replaces S by a set S' with at most T^{.027} intervals, |S'| <= 1+eps, in an interval of length <= T^{1/50}+2; add an interval to S' if necessary, so that |S'| >= 1 (E does not decrease). Apply Proposition 3' to the pair (Sigma,-S') (after dilation; the relative hull of S' is <= T^{.021}): Sigma is replaced by Sigma' with at most T^{.028} intervals, |Sigma'| <= (1+2eps)T, and again we may enlarge Sigma' so that |Sigma'| >= T. Now Proposition 1 (1/30 > .028): E(S,Sigma) <= E(S',Sigma')+3eps T <= (pi+eps)(1+2eps)^2T+3eps T+C(eps); rename eps. QED

## 4. Folding: large hulls can be removed at the price of a discrete partner (sharp constant)

**Lemma 4.** *Let 0 < eps <= 1. There is P_0(eps) such that for all measurable S, Sigma with |S| = 1, |Sigma| = T >= 1 and all P >= P_0(eps) there are p in [P,2P], theta in [0,1) such that Lambda = {m in Z : (m+theta)/p in Sigma} has at most (1+eps)pT elements and*
    delta(S,Sigma) >= (eps/4) delta_{p,theta},   delta_{p,theta} = min{sum_{m not in Lambda}|g^(m)|^2 : g in L^2(R/pZ), g = 0 off S mod p, sum_m|g^(m)|^2 = 1}.
*(|S mod p| <= 1; P may be a constant that depends only on eps.)*
*Proof.* delta(S,Sigma) = min{int_{R\Sigma}|f^|^2 : f in L^2(S), ||f|| = 1}; let f be extremal, and g_{p,theta}(x) = sum_k f(x+kp)e^{-2pi i theta(x+kp)/p}: p-periodic, supported in S mod p, with Fourier coefficients p^{-1}f^((m+theta)/p). So N_{p,theta} := p^{-1}sum_m|f^((m+theta)/p)|^2 = ||g_{p,theta}||^2, and with the part D_{p,theta} of this sum over m not in Lambda: int_0^1N dtheta = 1, int_0^1D dtheta = delta(S,Sigma). Call (p,theta) good if #Lambda <= (1+eps)pT. For fixed xi let theta = p xi mod 1; then (Z+theta)/p = xi+Z/p. Let v = 1/p be uniformly distributed in [1/(2P),1/P]. With u = |eta-xi|
    Exp[v sum_{k not 0}1_Sigma(xi+kv)] = 2P int_Sigma u sum{k^{-2} : k >= 1, 1/(2P) <= u/k <= 1/P}d eta <= T+(2+4log(1+TP))/P,
since the inner sum is <= 1/(2Pu)+min{1,(Pu)^{-2}}. Adding k = 0: Exp[#Lambda/p] <= (1+eps/4)T if P >= P_0(eps). By Markov's inequality (p,p xi mod 1) is good with probability >= eps/4, for EVERY xi. Hence Exp_p int_{theta good}N_{p,theta}dtheta = int|f^(xi)|^2Prob(good)dxi >= eps/4. Take p with int_{good}N dtheta >= eps/4 >= (eps/(4 delta(S,Sigma)))int_{good}D dtheta; so N >= (eps/(4 delta(S,Sigma)))D, N > 0 for some good theta. QED

*Remark (not used below).* This is the averaging argument of Nazarov with the sharp constant in the number of frequencies. It shows that large scales of S cost only a factor; but Lambda/p is a subset of a lattice, and I have no way back to sets for which Theorem A can be applied when Lambda is spread (a cut-off to one period needs a thickening by CT/p, which destroys Lambda). By duality the same holds for Sigma.

## 5. LEVEL 2: proof of Theorem 9 from S3 and S7

Input: `EX/blind_inputs/N131_assembly3_level2.md` (md5 bf4c00448700ea722c51c0e3d9605574). **Used from it: S3** (through Proposition 6 in 6.1, which is S7 for nearly solid windows), **S7 in one other window** (case (B), the top window), and the idea of S2 (own proof in 5.1). S1, S4, S5, S6 and Theorem 3 are not needed; the end is Proposition 1 (level 1). In the variant 5.7 S7 is replaced by S4 with a larger constant, and the end is Theorem 3 (level 1).

**5.0 Conventions.** S_h = S+(-h/2,h/2), n_S(h) = |S_h|/h, the same for Sigma. |S_h| is nondecreasing in h and |S_{qh}| <= q|S_h| for q >= 1 (every component of S_h has length >= h); so n_S is nonincreasing. The number of cells [jh,(j+1)h) that meet S lies between n_S(h)/2 and 2n_S(h). "Removing K' costs <= y" means E(S,Sigma) <= E(S\K',Sigma)+y (E = 0 for an empty set). We may enlarge R: R >= 100 log T, R <= T^{c_*}. D_R = all l = 2^j in [e^{-2R},e^{2R}]; scales of S are l in D_R, scales of Sigma are T/l, l in D_R. Condition (S2) with constant M_0:
    |S_l| <= M_0 n_Sigma(T/l)  and  n_Sigma(T/l) <= M_0|S_l|   for all l in D_R.                       (5.1)
Because n_Sigma(T/l) = l|Sigma_{T/l}|/T, this is the same as n_S(l) <= M_0|Sigma_{T/l}|/T, |Sigma_{T/l}|/T <= M_0n_S(l): the condition is symmetric in S/1 and Sigma/T.

**S7 (quoted), in the form used.** eta in (0,1/12), c in (0,1) absolute; eps' > 0 any small absolute number, eps_4 = eps_4(eps') > 0; th := eta eps'/2. Let 1/(2C_0) <= |S| <= 1, T/(2C_0) <= |Sigma| <= T (dilation: only constants change), (5.1) with M_0 <= T^{eps_4/10}, hT^{1/2} <= D <= hT^{1-6eta}. Call an h-cluster K *small* if its hull is <= hT^{2th}. All small h-clusters, except some of total length <= C_1T^{-th}|S_h|, have the property: removing any family K' of them costs <= C_1 r n_S(h)T max_{K'}|K|+C_1T^{6eta}+C_1log T, where
    r = r_S(h,D) := M_0 n_S(D)(T^{eps'}+min(D/h,n_S(h))^{1-c})/n_S(h).                               (5.2)
The same with S/1 and Sigma/T exchanged.

**5.1 Lemma 5 (one step of localization).** *Let |S| <= 1, |Sigma| <= T, l in D_R. If the second inequality in (5.1) fails for l, one can remove a part of Sigma at cost <= C(T/M_0+1) such that the number of cells of length T/l that meet Sigma decreases to at most 3/10 of its value. If the first one fails, the same holds for S and cells of length l.*
*Proof.* Second inequality; g = T/l; N >= n_Sigma(g)/2 > M_0|S_l|/2 cells meet Sigma. Fewer than N/10 cells I are heavy: |Sigma n I| > 10|Sigma|/N. Let K' be the set of the cells that meet Sigma and are neither heavy nor neighbours of heavy cells: at least 7N/10 cells. For I in K' let I' be the union of I and its two neighbours: |Sigma n I'| <= 30T/N. Let F in PW_Sigma be extremal, ||F|| = 1, int_{R\S}|F|^2 = delta, f = F1_S; so ||F-f||^2 = delta, int_{R\Sigma}|f^|^2 <= delta. As in Lemma 0 let chi_I = 1_{I+[-g/2,g/2]}*r with n = an even integer near C(T+R) and omega = 2n/g <= Cl: 0 <= chi_I <= 1, chi_I >= 1-tau on I, chi_I <= tau off I', tau = 4pi^{-n}, sum_I chi_I <= 2. chi_If^ is the transform of a function h_I in L^2(S+[-omega,omega]), |S+[-omega,omega]| <= C|S_l|. (N) for the pair (S+[-omega,omega],Sigma n I') gives, with y_1 = C|S_l|T/N+C <= C T/M_0+C,
    int_I|f^|^2 <= 2||h_I||^2 <= 2e^{y_1}(int_{R\Sigma}chi_I^2|f^|^2+tau^2).
Sum over I in K' (N <= e^{4R}, N tau^2 <= delta by (N) and the choice of n): int_{K'}|f^|^2 <= 8e^{y_1}delta. So the part F_B of F with frequencies in K' has ||F_B||^2 <= 18e^{y_1}delta. If this is >= 1/4, then E(S,Sigma) <= y_1+C. Otherwise F-F_B in PW_{Sigma\K'} has norm >= 1/2 and int_{R\S}|F-F_B|^2 <= 38e^{y_1}delta, so E(S,Sigma) <= E(S,Sigma\K')+y_1+C. The first inequality: exchange the roles (blur of Sigma by CT/l, |Sigma_{T/l}| = Tn_Sigma(T/l)/l, at least |S_l|/(2l) cells of S). QED

**5.2 Parameters and the procedure.** vt := 1/64; eps_0 = the number of Proposition 6 (6.1), eps_0 <= vt/800. eps_8 := min{1/40, eps_0/2}, eps_7 := c eps_8/2; eps' := min{eps_8/4, eps_7/2, eps_0} (or smaller, if S7 requires it); th = eta eps'/2, so 3th <= eps_7/8 and th <= eps_0; eps_9 := min{eps_4/10, eps_0/4, c eps_8/24}, M_0 := T^{eps_9}; c_* := min{eps_9/4, eps_7/16, th/4, eps_0/4, 1/32}. All these numbers are absolute and explicit in terms of the constants of S3 and S7; T is large.
*S is solid at h*, if the small h-clusters have total length <= 2C_1T^{-th}|S_h| (C_1 >= 1 from S7). If S is not solid at h, then:
 (A) if |S_D| <= T^{eps_0}|S_h| for some D in D_R with T^{vt}/4 <= D/h <= T^{vt}, Proposition 6 removes at least T^{-3th}n_S(h)/10 small h-clusters at a cost <= T^{1-eps_0};
 (B) if r_S(h,D) <= T^{-eps_7} for some D in D_R admissible in S7: at least C_1T^{-th}|S_h| of the length is not exceptional in S7; a component has length <= 2hT^{2th}, so these are at least T^{-3th}n_S(h)/2 clusters. The half of them with the smallest measures satisfies |K| <= 4T^{3th}/n_S(h) and can be removed at a cost <= CT^{3th}r_S(h,D)T+C_1T^{6eta}+C_1log T <= T^{1-eps_7/2}+2C_1T^{1/2}.
*Procedure.* Given (S^0,Sigma^0) as in Theorem 9. For the present pair (S,Sigma):
 (0) stop if |S| < 1/(2C_0) or |Sigma| < T/(2C_0);
 (1) if (5.1) fails for some l in D_R, do the step of Lemma 5;
 (2) if (5.1) holds and for some h in D_R S is not solid at h and (A) or (B) applies, remove these clusters; the same for Sigma (scales T/l);
 (3) otherwise stop.
*Number of steps.* |S_h|, |Sigma_g| and the numbers of cells never increase. For each scale the number of cells in (1) is between 1 and e^{4R}, so (1) occurs at most CR times per scale, CR^2 times in all. A step (2) at the scale h removes at least T^{-3th}n_S(h)/10 components of S_h, each of length >= h: |S_h| gets smaller by the factor 1-T^{-3th}/10, and h <= |S_h| <= e^{4R}; so (2) occurs at most CR^2T^{3th} times.
*Total cost* <= CR^2(T^{1-eps_9}+1)+CR^2T^{3th}(T^{1-eps_0}+T^{1-eps_7/2}+T^{1/2}) <= T^{1-c'}, c' > 0 absolute (R <= T^{c_*}, 3th <= eps_7/8; T large). **So the accounting S1 is not needed.**
*If the procedure stops by (0)*, then E(S^0,Sigma^0) <= T^{1-c'}+C_0T/(2C_0)+C_0 <= T for large T, and we are done. From now on (S,Sigma) is the final pair, stopped by (3): (5.1) holds, and S (Sigma) is solid at every scale at which (A) or (B) applies.

**5.3 Solid scales.** *If S is solid at h, then |S_{2h}| <= (1+CT^{-th})|S_h|.* A component of S_h of length m gives a part of S_{2h} of length <= m+h: for components with hull > hT^{2th} this is <= (1+T^{-2th})m, for the small ones <= 2m, and these have total length <= 2C_1T^{-th}|S_h|. D_R has at most 7R <= 7T^{th/4} elements, so for large T:
    *if S is solid at all scales of D_R in [h_1,h_2), then |S_{h_2}| <= (1+T^{-th/2})|S_{h_1}|.*          (5.4)
At the lower end nothing is lost: S is in S^0, whose components have lengths >= e^{-R}; so |S_h| <= |S^0_h| <= 1+e^{-R/2} for h <= 2e^{-2R}, and |Sigma_g| <= (1+e^{-R/2})T for g <= 2Te^{-2R}. **(5.4) is the place where R <= T^{c_*} is used:** a power gain at each scale beats the number of scales.

**5.4 The final pair.** Let l_1 be the smallest l in D_R with n_S(l) <= T^{eps_8}. It exists (n_S(l) <= 2 for l >= e^R >= hull S), l_1 <= 2e^R, and l_1 >= e^{-R}, since n_S(l) >= |S|/l. n_S(l) <= T^{eps_8} for l >= l_1, n_S(l) > T^{eps_8} for l < l_1. Let l_b in D_R, 2T^{vt}l_1 <= l_b < 4T^{vt}l_1.
*Step 1: Sigma is solid at T/l for every l in D_R, l >= l_b.* Choose h in D_R with T^{vt}/4 <= l/h <= T^{vt}, h >= l_1. By (5.1)
    |Sigma_{T/h}| = (T/h)n_Sigma(T/h) <= M_0T n_S(h) <= M_0T^{1+eps_8},   |Sigma_{T/l}| = (T/l)n_Sigma(T/l) >= (T/l)|S_l|/M_0 >= T/M_0.
The quotient is <= M_0^2T^{eps_8} <= T^{eps_0}: (A) applies to Sigma with the scales g = T/l and D_Sigma = T/h, so Sigma is solid there. By (5.4) and the remark after it |Sigma_{T/l}| <= 2T for l >= l_b, and by (5.1)
    n_S(l) <= M_0|Sigma_{T/l}|/T <= 2M_0   for l in D_R, l >= l_b.                                  (5.5)
*Step 2: S is solid at every h in D_R, h < l_1.* Induction downwards; let S be solid at all scales of D_R in (h,l_1) (nothing for h = l_1/2). Let n := n_S(h) > T^{eps_8}.
 (i) h >= l_1T^{-vt} (*top window*). We use (B) with D in D_R, hT^{1-6eta}/2 < D <= hT^{1-6eta}; hT^{1/2} <= D and D >= l_1T^{1-6eta-vt}/2 >= l_b for large T. By (5.5) r_S <= 2M_0^2(T^{eps'}/n+n^{-c}) <= 2M_0^2(T^{eps'-eps_8}+T^{-c eps_8}) <= T^{-eps_7}.
 (ii) h < l_1T^{-vt}: let D in D_R, T^{vt}/4 <= D/h <= T^{vt}; D < l_1, and by (5.4) |S_D| <= 2|S_{2h}| <= 4|S_h| <= T^{eps_0}|S_h|: (A) applies.
So S is solid at h in all cases. [Near l_1 the few cells of size D are counted by Sigma through (5.5); far below l_1 S is solid above h, so S is nearly solid in the window.]
*Conclusion.* By (5.4) with h_1 = min D_R, h_2 = l_1: S is contained in S^* := S_{l_1},
    |S^*| <= 1+3T^{-th/2},   number of components of S^* <= |S_{l_1}|/l_1 = n_S(l_1) <= T^{eps_8} <= T^{1/40}.
All conditions are symmetric in S/1 and Sigma/T; so in the same way Sigma is contained in Sigma^*, |Sigma^*| <= (1+3T^{-th/2})T, with at most T^{1/40} components.

**5.5 End of the proof.** |S^*||Sigma^*| >= T/(4C_0^2), so T^{1/40} <= (|S^*||Sigma^*|)^{1/30} for large T and Proposition 1 (no condition on the positions and scales!) gives
    E(S^0,Sigma^0) <= T^{1-c'}+E(S^*,Sigma^*) <= T^{1-c'}+(pi+eps)(1+3T^{-th/2})^2T+C(eps) <= (pi+2eps)T+C'(eps).
For T <= T_0(eps) use (N). **This proves Theorem 9, given (FC) (through Theorem A), S3 and S7 in the top window.** QED

**5.6 What of S7 is really used** (for the reader who checks S7). Only case (B) in Step 2 (i), the top window: h in [l_1T^{-vt},l_1), D about hT^{1-6eta}, n_S(D) <= 2M_0 and even |Sigma_{T/D}| <= 2T (Step 1), T^{eps_8} < n_S(h) <= T^{vt+eps_8}; and only this conclusion: if the small h-clusters are not negligible (total length >= 2C_1T^{-th}|S_h|), then SOME family of at least T^{-3th}n_S(h)/10 of them can be removed at a cost <= T^{1-eps_7/2}. This is the situation of S4 (few cells, blur of Sigma harmless), but with hulls up to hT^{2th} instead of 20h. 5.7 shows that hulls <= Ah, A a large absolute constant, are enough.

**5.7 Variant without S7: S4 with a larger constant is enough.** Let A := an absolute constant with A >= max{20, 8vt/eps_0}.
**(S4_A)** = S4 with "hull <= 20h" replaced by "hull <= Ah" (its constants eta in (0,1), c_7, C may depend on A) and log T replaced by R (because l <= CR for our sets, as in S3).
**Proposition 7.** *(FC), S3 and (S4_A) imply Theorem 9.* (Here Theorem 3 and Lemma 0 finish the proof, not Proposition 1.)
*Proof.* Parameters now (S7 is not used): th = eps_0/8, eps_8 = min{1/40,eps_0/2}, eps_9 = eps_0/4, c_* = min{eps_0/32, c_7eps_8/8, 1/32}. Say that S is A-solid at h, if the h-clusters with hull <= Ah have total length <= |S_h|/A; then |S_{2h}| <= (1+2/A)|S_h|. In the procedure 5.2 replace (B) by
 (B_A) if S is not A-solid at h, N = n_S(h) in [T^{eps_8},T^{vt+eps_8}] and |Sigma_{2a}| <= 2T, a = CR^6N^{3eta}/h: the h-clusters with hull <= Ah that are not exceptional in (S4_A) have total length >= |S_h|/(2A), so they are at least N/(4A^2); the half of them with the smallest measures has |K| <= 8A^2/N and is removed at a cost <= C_A(TN^{-c_7}+R^4N^{3eta}+R) <= T^{1-c_7eps_8/2}. |S_h| decreases by a factor 1-1/(8A^2): at most C_AR^2 such steps. The total cost is again <= T^{1-c'}.
Final pair, l_1 and l_b as in 5.4. Step 1 is unchanged: Sigma is solid at T/l for l >= l_b, |Sigma_{T/l_b}| <= (1+2T^{-th/2})T.
*Top window* h in [l_1T^{-vt},l_1): T^{eps_8} < N <= T^{vt+eps_8}, a <= T^{1/4}/h, and T/l_b >= T^{1-2vt}/(4h) >= 2a; so |Sigma_{2a}| <= 2T and (B_A) shows that S is A-solid at h. Hence |S_{l_1}| <= 2T^{3vt/A}|S_h| <= 2T^{3eps_0/8}|S_h| for all these h.
*Below:* h < l_1T^{-vt}, S solid at all scales of D_R in (h,l_1T^{-vt}); h_1 := the smallest element of D_R in the top window. For D as in (A), |S_D| <= 2T^{3eps_0/8}|S_{h_1}| <= 8T^{3eps_0/8}|S_h| <= T^{eps_0}|S_h|: (A) applies, S is solid at h. So by (5.4) |S_{h_1}| <= 1+3T^{-th/2} and |S_{l_1}| <= T^{eps_0}.
*Position of l_1.* l_1 <= |S_{l_1}| <= T^{eps_0}, and |S_{l_1}| <= T^{eps_8}l_1, |S| >= 1/(2C_0) give l_1 >= T^{-eps_8}/(2C_0). S lies in the at most T^{eps_8} components of S_{l_1}. The same for Sigma/T, with g_1 in place of l_1: Sigma lies in at most T^{eps_8} intervals of total length <= T^{1+eps_0}.
*Cutting.* Unite the components of S_{l_1} with distances < D_1 := 16C_2l_b: hulls <= T^{eps_0}+T^{eps_8}D_1 <= T^{1/55} (vt = 1/64, eps_8 <= eps_0/2 <= vt/1600). Lemma 0 with A replaced by 4T (its proof only needs |S||Sigma+[-omega,omega]| <= 8T) has omega = C_2(4T+log m)/D_1 <= T/(2l_b): Sigma is replaced by a subset Sigma' of Sigma_{T/l_b}. Sigma' lies in at most T^{eps_8} intervals of total length <= T^{1+eps_0}+T^{1+eps_8}/l_b <= 2T^{1+eps_0}. Now cut Sigma' in the same way with distances G_1 := 16C_2T/h_1 <= T^{1+vt+2eps_8}: hulls <= T^{1+1/55}, and the parts of S are blurred by at most h_1/2, so they stay in S_{h_1}. Result: E(S,Sigma) <= max E(S'',Sigma'')+C log T, |S''| <= 1+3T^{-th/2}, |Sigma''| <= (1+3T^{-th/2})T, hulls <= 2T^{1/55}, <= 2T^{1+1/55}. Add intervals next to the hulls until the measures are equal to these bounds (E does not decrease). Theorem 3 gives E(S'',Sigma'') <= (pi+eps)(1+3T^{-th/2})^2T+C(eps). QED
*S4 as it is stated (20h) is not enough for this argument:* it allows |S_{2h}| about 1.05|S_h| at each scale, a factor up to T^{0.07vt} in the top window, while eps_0 (from the constant c of S3) is much smaller. Example that S4 does not see: a Cantor type set with blocks of length 20.5h, gaps h, at every scale h.

## 6. The lemmas of the level 2 file

**6.1 S7 in nearly solid windows (case (A) of 5.6): PROVED from S3.** S3 is quoted, for all f in L^2(S), c = the constant in e^{-c Theta}.

**Proposition 6.** *There is an absolute eps_0 > 0 with the following property. Let (5.1) hold, M_0 <= T^{eps_0}, R <= T^{eps_0}, 0 < th <= eps_0, h, D in D_R, T^{vt}/4 <= D/h <= T^{vt} (vt = 1/64), |S_D| <= T^{eps_0}|S_h|, and let the small h-clusters (hull <= hT^{2th}) have total length >= T^{-th}|S_h|. Then at least T^{-3th}n_S(h)/10 of them can be removed at a cost <= T^{1-eps_0}.* The same for Sigma/T.
*Proof. 1. Localization.* Let f in L^2(S) be extremal, ||f|| = 1, int_{R\Sigma}|f^|^2 = delta. For an interval W of the grid of length D let chi_W = 1_{W+[-D/2,D/2]}*r be the cut-off of Lemma 0 (omega = 4n'/D, n' even near CT, tau = 4pi^{-n'}), f_W = 1_{3W}chi_Wf in L^2(S_W), S_W = S n 3W. Then chi_W >= 1-tau on W+[-D/4,D/4], chi_W <= tau off 3W, and (chi_Wf)^ is the sum of a function supported in Sigma' := Sigma+[-omega,omega] and one of norm <= delta^{1/2}; so int_{R\Sigma'}|f_W^|^2 <= 4delta. By (5.1) |Sigma'+(-T/D,T/D)| <= C|Sigma_{T/D}| = C(T/D)n_Sigma(T/D) <= CM_0Tn_S(D).
*2. Systems of blocks.* Let s_k = 2^kh, n = [log_2(3D/h)], kappa = 2^{-14}, k_2 = max{16,2+ceil(2th log_2T)}. Start with B_0 = the hulls of the h-clusters of S_W (distances >= h). For a set I in [k_2,n] of integers define u_k, k_2 <= k <= n: u_k = kappa s_k if k is not in I; u_k = u_{k-1} if k, k-1 in I; u_k = kappa s_{k-1} if k in I, k-1 not in I, k > k_2; u_{k_2} = h if k_2 in I. Let L_k be the set of the elements of B_{k-1} of length >= s_k; B_k arises from B_{k-1}, if each maximal chain of consecutive elements of L_k with gaps < u_k is replaced by the hull of its union (everything between is swallowed). For a small cluster K with midpoint in W (so |K| < s_k for k >= k_2) define I(K) recursively: k is in I(K), if in B_{k-1} (formed with I(K) n [k_2,k)) K lies between two consecutive elements of L_k whose distance r_k is < kappa s_k. (r_k = infinity, if K is not between two elements.)
 (a) An element of B_k of length >= s_{k+1} is an element of L_k or a union of such elements. So r_{k+1} >= r_k, and if r_{k+1} > r_k, then the new gap contains the old one and an element of length >= s_k; so r_{k+1} >= s_k > kappa s_{k+1}. Hence r_k is constant while k runs through a run of I(K).
 (b) r_k >= u_k for all k: clear for k not in I(K) and inside a run; at the beginning k > k_2 of a run r_k >= r_{k-1} >= kappa s_{k-1} = u_k; r_{k_2} >= h. So K is never swallowed: K is a block of the final system B_n.
 (c) u_k is nondecreasing, h <= u_k <= s_k, and in B_n two blocks of length >= s_k have distance >= u_k (true after step k; later steps unite only blocks of length >= s_k). So S3 can be applied to S_W with t_ks_k = h for k < k_2, t_ks_k = u_k for k >= k_2, beta <= 3D < s_{n+1}.
*3. Most K have few critical levels.* Let I have the runs [i_j,q_j], l_j = q_j-i_j+1, j = 1,...,J. If I(K) = I, then K lies at the level q_j in a gap g_j between consecutive elements of L_{q_j}, |g_j| < kappa s_{i_j}; g_1 in g_2 in ...; |g_{j+1}| >= s_{q_j} by (a); two such gaps of the same level are separated by an element of length >= s_{q_j}. All these K have the same systems. So the gaps g_j inside one g_{j+1} have total length <= (2|g_{j+1}|/s_{q_j})kappa s_{i_j} = 4kappa 2^{-l_j}|g_{j+1}| (g_{J+1} := 3W). Hence the K with I(K) = I have total length <= 6D prod_j(4kappa 2^{-l_j}), and those with |I(K)| >= n/64 at most
    6D 2^{-n/128}sum_J binom(n,J)(4kappa sum_{l>=1}2^{-l/2})^J <= 6D 2^{-n/128}(1+10kappa)^n <= 6D 2^{-n/200}.
At most 2n_S(D) intervals W meet S; so the exceptional K have total length <= 12|S_D|2^{-n/200} <= CT^{eps_0-vt/200}|S_h| <= T^{-th}|S_h|/2 for small eps_0. The other small clusters are at least T^{-3th}n_S(h)/5 in number; let K' be the half of them with the smallest measures: |K| <= 10T^{3th}/n_S(h).
*4. The gain.* Let |I(K)| < n/64. t_k = kappa for k not in I(K), k >= k_2; t_k = kappa 2^{-(k-i+1)} in a run [i,q], i > k_2; t_k = 2^{-k} for k < k_2 and in a run that begins at k_2. So min t_k >= kappa 2^{-n/64-k_2} >= T^{-1/50}. A run [i,q] of length l makes t~_k < kappa only for k in (i-4l,q], since 2^{(k'-k)/4} >= 2^{k'-i+1} for k <= i-4l, k' in the run. So t~_k >= kappa for all k in [k_2,n] except at most 5n/64 of them; k_0 <= n/64+k_2+15, k_2 <= n/50 (small eps_0): Theta >= kappa n/2. Also a = Cl^6/(h min t_k) <= T/D (l <= CR). S3 for the block K gives, with c' = c kappa/2,
    log(int_K|f|^2/delta) <= C+C|K|*M_0Tn_S(D)*(D/h)^{1-c'}+T^{1/20} <= C T^{3th+eps_0}(n_S(D)D/(n_S(h)h))(D/h)^{-c'}T+T^{1/10} <= CT^{1+3th+2eps_0-c'vt}+T^{1/10},
because n_S(D)D = |S_D| <= T^{eps_0}|S_h|. For small eps_0 this is <= T^{1-2eps_0}. Removing K' costs at most the maximum of these numbers plus log|K'|+C (|K'| <= e^{4R}), as in the proof of Lemma 5. QED
(If pieces of S are very short, enlarge S by e^{-3R} before S3 is applied, so that l <= CR.)

**6.1' S7 in the top window: NOT PROVED, quoted.** There n_S(h) may be much smaller than D/h, and S7 claims the gain relative to n_S(h). Then beta <= 3D is not enough: closing gaps of relative size < kappa makes the blocks longer than n_S(h)h by a factor up to n_S(h)^{C kappa}, and S3 gains only n_S(h)^{-c kappa/2}. I have no selection of blocks that settles this comparison. S4 contains such a selection for hulls <= 20h.
**6.2 S2:** replaced by Lemma 5 and the procedure 5.2, which give (5.1) with the weaker constant M_0 = T^{eps_9} (enough for 5.4). PROVED.
**6.3 S1: not used** (each step has a power gain, R <= T^{c_*}). It is true; short proof. In step k let a_1 <= ... <= a_M, M >= c_1N_k, be the measures of the cells, r_j = a_1+...+a_j, L = 4ln(n+2). If Ma_j <= Lr_j for some j in [M/2,M], remove the j smallest cells: cost <= (rho/c_1)TLr_j+D_1. Otherwise r_{j-1} < (1-L/M)r_j for all these j, so r_{ceil(3M/4)} <= e^{-L/4}r_M <= C/(n+2), hence Ma_{ceil(M/2)} <= 4C/(n+2); remove the ceil(M/2) smallest cells: cost <= (rho/c_1)T 4C/(n+2)+D_1. The removed parts are disjoint, so the sum of the r_j is <= 1, and the total is <= (rho/c_1)T(4ln(n+2)+C')+nD_1. PROVED up to the value of the constant 40.
**6.4 S5, S6: not used.** The role of S5 is played by 5.4.

## 7. Division of levels, independence

Level 1 (before the level 2 file was opened): Lemma 0, Proposition 1, Lemma 2, Proposition 3', Theorem 3, Lemma 4. Level 2: Section 5 (the theorem, from S3 and S7), Lemma 5 (own proof; the statement S2 was known), Proposition 6 (S7 for nearly solid windows, from S3), Proposition 7, 6.3. In the proof of Theorem 9 the level 1 part that is used is Lemma 0 and Proposition 1; Theorem 3 is used in the variant 5.7; Lemma 4 is an independent result.
Opened: the two input files; lists of statements of the published papers abn-constant, abn-short-intervals, abn-two-intervals and of `targets/abn-exponent-2/constructor_A.md` (nothing from them is used). Not opened: the forbidden folders, Sections 3.6 to 3.8 of the sheet. No computer was used.
