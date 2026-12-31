Curated by Paata Ivanisvili

# N131, determinant road: (D1) is true for all finite unions S, T, and more: D(S,T) <= D(J,T)(1+o(1)) for every fixed T (line H, 31 December 2026)

**Status.** Final text, 31 December 2026: `H_D1_reflection.md` (line H, md5 d597468da2c2f84779efd75553110ff7) with the fixes F1, C2, C3, C4 of the hostile audit (reports/D1_audit_hostile.md), marked [FIX ...]. Blind reconstruction at level 1, from the reflection theorem: reports/D1_blind_reconstruction.md. Complete proof relative to "[LT]" = `limit_theorem.md` (md5 2024e8a98ceebb9332f4b02bdda1e26e; published as `../../abn-exponent-4/R_reflection/audited/limit_theorem.md`; corrected copy one folder higher; hostile audit and blind reconstruction (level 2) there): Lemmas 2, 3, estimates (1.1)-(1.5), Theorem R with its proof; and to the known asymptotics for two intervals. No computer is used.

Notation. D(S,T) = -log det(1-P_SQ_TP_S). For a finite union S and a finite union T let K_{S,T}(x,y) be the reproducing kernel of PW_T with the norm ||F||_S = (int_{R minus S}|F|^2)^{1/2}. A partner tT, t -> oo; D ~ t^2. S_s = S+[-s,s], T_th = T+[-th,th]. Constants C, c > 0 depend on bounds for the hulls, lengths, gaps and numbers of components, not on t.

> **Theorem 1.** Let S, T be finite unions, J an interval with |J| = |S|. Then D(S,tT) <= D(J,tT)+o(t^2), t -> oo.
> **Corollary (D1).** D(S,tT) <= (pi^2/8)(|S||T|t)^2+o(t^2).

*Corollary.* D(S,T) = D(T,S). By Theorem 1 with exchanged roles D(J,tT) = D(tT,J) = D(T,tJ) <= D(J',tJ)+o(t^2), |J'| = |T| [scaling: D(lS,T) = D(S,lT)], and for two intervals D = (pi n)^2/8+O(log n), n = |J||J'|t. QED

## 1. Three elementary facts
(1.1) dD/de = n_eK_{S,tT}(e,e) for an end point e of S (n_e = 1 at right ends, -1 at left ends) [derivative of log det of the Gram operator int_{R minus S}F F^* on PW_{tT}].
(1.2) K_{S,tT}(e,e) <= Ct^2 at all end points [LT, (1.2): |F| <= Ct||F||_S on R minus S]. The same for the end points of T. So 0 <= D(S_s,tT_th)-D(S,tT) <= C(s+th)t^2.
(1.3) K_{S,tT_th}(e,e) is nondecreasing in th [PW_{tT_th} grows].

## 2. The main lemma: the outer end of the last component is weaker than its inner end
Let K = [a,b] be the last component of S, c = (a+b)/2, l = (b-a)/2. For s <= s_1 the set S_s has the last component [a_s,b_s] = [a-s,b+s] with the same centre c.
**Lemma 2.** Let th_1 > 0. For s = s(t) as in [LT, Section 3] (a "good" s in [s_0,2s_0]) and t large in the subsequence
 (2.1) K_{S_s,tT}(b_s,b_s) <= (1+Ct^{-3})K_{S_s,tT'}(a_s,a_s), T' = T_{th_1}. [FIX F1: the first version had the factor 1+e^{-c't}, which the proof below does not give; only 1+o(1) is used.]
*Proof.* Write S, a, b for S_s, a_s, b_s. |V|_w, |V|'_w are the dual norms of [LT] for (S,tT) and for (S,tT') (N components in both cases if th_1 is small).
(i) *Reflection.* Let F in PW_{tT}, ||F||_S = 1, |F(b)|^2 = K_{S,tT}(b,b), and G(w) = conj F(2c-conj w), bold G its vector. [FIX C4: Lemma 2 of [LT] allows every point w_0, also the end point a: the constant depends on K, R only, and by (1.5) p_w(e) <= t^C for |w-x| <= t^{-2}, x in R minus S.] The mirror c satisfies S^r n (-oo,c) = [a,c) c S. By the proof of Theorem R, 7b(ii): |G(w)|_w <= e^{o(t)} for Re w <= c, |w| <= R. Moreover |G.e(x)| = |F(2c-x)|, G.e(a) = conj F(b), and x < a near a implies 2c-x > b, so int_{a-r}^a|G.e|^2 <= int_{R minus S}|F|^2 = 1.
(ii) *Gain from the larger partner.* N(w) = cos(2 pi th_1t((w-a)(w-b))^{1/2}) is entire with spectrum in [-th_1t,th_1t], |N| <= 1 on R minus [a,b]. If Phi in PW_{tT}, ||Phi||_S <= 1, then N.Phi in PW_{tT'}, ||N.Phi||_S <= 1, with the vector N(w)Phi(w). Hence |V|'_w <= |V|_w min(1,1/|N(w)|). Let r = |w-a|, phi in [0,2pi] the angle of w-a measured from the direction of (-oo,a). Then |Im((w-a)(w-b))^{1/2}| >= c_1r^{1/2}sin(phi/2)-C_1r^{3/2} for r <= r_0, and |cos z| >= sinh|Im z|; so
   |V|'_w <= 4|V|_w exp(-2 pi th_1t(c_1r^{1/2}sin(phi/2)-C_1r^{3/2})).
(iii) *A multiplier.* Let q > 0 be small, d > 0, n = the smallest integer >= d t(q/2)^{1/2}/e, m(z) = (sin(dtz/n)/(dtz/n))^n; M(w) = m((a-w)^{1/2}) is entire (m is even), M(a) = 1, |M| <= 1 for real w <= a, and for q/2 <= r <= q
   |M(w)| <= exp(dt r^{1/2}sin(phi/2))(n/(dt r^{1/2}))^n <= 3 exp(dt r^{1/2}sin(phi/2)-dt(q/2)^{1/2}/e).
Take d = 2 pi th_1c_1 and then q so small that 2 pi th_1C_1q^{3/2} <= d(q/2)^{1/2}/(2e). By (i), (ii) the vector H = M.G satisfies
 (2.2) |H(w)|'_w <= e^{o(t)-c_2t} for q/2 <= |w-a| <= q, c_2 = d(q/2)^{1/2}/(2e) > 0.
(iv) *Gluing.* Let chi be a cut-off, chi = 1 for |w-a| <= 5q/8, chi = 0 for |w-a| >= 7q/8. The proof of Lemma 2 of [LT] for (S,tT') with w_0 = a (it is valid for every s) gives u with d-bar u = H d-bar chi, u(a) = 0, int |u|'^2_we^{-psi}dA <= C int |H d-bar chi|'^2_we^{-psi}(Delta psi)^{-1}dA <= e^{-c_2t}, the entire vector V = chi H-u, and V' = (V-h)/P, an element of PW_{tT'}. Put eps = e^{-c_2t/2}. As there: |u.e(x)| <= t^C eps(1+|x|)^3 for x in R minus S at a distance >= t^{-2} from supp grad chi; near supp grad chi |chi H.e| <= |H|'_wp'_w(e) <= t^C eps, so the same bound holds for V.e there. At the points z_k = ikt^3 V_j(z_k) = -u_j(z_k), and |u_j(z_k)| <= t^C eps e^{tg_j(z_k)} [mean value over a small disc, |u_j| <= |u|'_wp'_w(e_j) and (1.4) of [LT]]; so |h_j(x)| <= t^C eps(1+|x|)^{-2}. Finally |P(x)| >= 1-Ct^{-3} on R, |P(x)| >= c(1+|x|/t^3)^4. The main term is chi H.e with |chi H.e| <= |G.e|. Therefore
   ||V'.e||_S <= (int_{a-q}^a|G.e|^2)^{1/2}(1+Ct^{-3})+e^{-c_3t} <= 1+Ct^{-3}, V'.e(a) = conj F(b)+O(e^{-c_3t}).
Since K_{S,tT'}(a,a) >= t|T_1| (take the kernel of PW_{tT_1}), the additive error e^{-c_3t} is absorbed. This is (2.1). QED
*Remark.* No assumption on ghosts near a or b is used, and no edge asymptotics. The loss e^{o(t)} of Theorem R is absorbed by the small enlargement of T.

## 3. Proof of Theorem 1
Induction on the number M of components of S; M = 1 is trivial. Let K = [a,b] be the last component, g > 0 the gap before it, S' = S minus K, S^{(dl)} = S' u (K-dl), 0 <= dl <= g; S^{(g)} has M-1 components. It suffices to show
 (3.1) D(S,tT) <= D(S^{(g)},tT)+o(t^2).
Fix small s_0, Th > 0 (s_0 < g/20, Th < 1/4 of the smallest gap of T), dl_0 = g-7s_0 [FIX C2: so the gaps of (S^{(dl)})_s are >= 3s_0], and 0 < th_1 < Th. For dl <= dl_0, s in [s_0,2s_0], th <= 2Th let D(dl,s,th) = D((S^{(dl)})_s,tT_th), and k_a, k_b(dl,s,th) = the values of K_{(S^{(dl)})_s,tT_th} on the diagonal at the two ends of the last component. By (1.1)
 (3.2) d/d dl D(dl,s,th) = k_a(dl,s,th)-k_b(dl,s,th), 0 <= k_a, k_b <= C_*t^2, C_* = C_*(s_0).
**Claim.** For fixed dl, th, th_1: X_t := (1/s_0)int_{s_0}^{2s_0}t^{-2}(k_b(dl,s,th)-k_a(dl,s,th+th_1))^+ds -> 0 for t -> oo.
*Proof.* In [LT], Section 3, the numbers s with (3.1) of [LT] are found by the maximal inequality for the nondecreasing functions D_R(s), whose increase on [0,3s_0] is <= C_Rt. With Lambda_R = 2^{R+1}C_R/(s_0eta_1) [FIX C3; C_R and C_* depend on s_0; the increments use s+sigma <= 3s_0] the set of all s in [s_0,2s_0] which are NOT good has measure <= eta_1s_0, for every t. Suppose X_t >= eta > 0 for a sequence t -> oo. Take eta_1 = eta/(4C_*). Then for each of these t there is a good s = s(t) with t^{-2}(k_b-k_a)^+ >= eta/2. But for these s(t) Lemma 2 holds along a subsequence: k_b(dl,s,th) <= (1+o(1))k_a(dl,s,th+th_1), so the difference is <= o(1)C_*t^2, a contradiction. QED
By dominated convergence the averages of X_t over dl in [0,dl_0], th in [0,Th] tend to 0. Average (3.2) over s in [s_0,2s_0] and th in [0,Th] (notation <.>) and integrate over dl:
 <D(dl_0,s,th)>-<D(0,s,th)> >= int_0^{dl_0}<k_a(dl,s,th)-k_a(dl,s,th+th_1)>d dl-o(t^2).
By (1.3) k_a is nondecreasing in th, and int_0^{Th}[k_a(th+th_1)-k_a(th)]d th <= int_{Th}^{Th+th_1}k_a d th <= th_1C_*t^2. So
 (3.3) <D(0,s,th)> <= <D(dl_0,s,th)>+dl_0(th_1/Th)C_*t^2+o(t^2).
Left side: D(0,s,th) >= D(S,tT). Right side: (S^{(dl_0)})_s is contained in the set S^+ that arises from S^{(g)} by enlarging every component by 2s_0 on both sides and the last one by 10s_0 more; so by (1.2) (constants for S^{(g)} and T, independent of s_0, Th) D(dl_0,s,th) <= D(S^+,tT_Th) <= D(S^{(g)},tT)+C(s_0+Th)t^2. Let t -> oo, then th_1 -> 0, then Th -> 0 and s_0 -> 0. This is (3.1). QED

## 4. Remarks
1. For fixed T every shift of the last component inwards does not decrease lim D/t^2, whatever ghosts there are; by the symmetry x -> -x the same holds for the first component. So lim sup D(S,tT)/t^2 is maximal for S = J for every T (we do not prove that the limit exists). This is the analogue of the Saint-Venant inequality: for T = interval lim D/t^2 = pi|T|^2 int_S u_S (torsional rigidity).
2. The inequality D(S,T) <= D(J,T) (the same T) is false for finite n = |S||T| (quotient 1.036 at n = 2 in the first tests; the second reader of the sheet found 1.144 at n = 2, for sets with three and four components); the error is of lower order. For D(S,T) <= D(J,J') with two intervals no counterexample is known. For E_0 the same argument fails at one place only: d E_0/d dl = |F_0(a)|^2-|F_0(b)|^2 contains ONE function F_0, while K_S(a,a), K_S(b,b) are suprema.
3. In the limit D/t^2 is the renormalized Dirichlet energy of a harmonic map into the CAT(0) space of ultrametric norms on C^N, and Theorem 1 is the infinitesimal form of polarization (maximum and minimum of two norms) [heuristic, not used].
4. Measurable sets: Theorem 1 and (1.2) are for finite unions with constants depending on the shapes.
