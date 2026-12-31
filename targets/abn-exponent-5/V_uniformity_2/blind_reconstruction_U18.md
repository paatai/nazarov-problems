Curated by Paata Ivanisvili

# N131, Claims U18 and U17: blind reconstruction

Reader: blind reconstructor, own machine. Started Wed Dec 30, 2026, 6:20 PM PST. Input: `blind_inputs/n131_night_U18.md`, md5 429946990202379d47c3773072621dd0, and the statements U1, U2, U4, U15 named there (from `blind_statements_U.md`; for the setting of U15 I read the statement of Claim R', and by accident the statement of U8; neither is used below unless I say so).
**STATE: complete (07:48 PM PST).**
*Level 2* (from 7:42 PM PST, allowed by the coordinator): `blind_inputs/n131_night_T.md` and `n131_T_blind_reconstruction.md`; used only in Section 3.
*Earlier knowledge.* On 30 December I audited Theorems 11, 12, 14, 15, 16 of constructor B of this problem (another text). I have not seen Claims U17, U18 or their proofs before, and I opened none of the forbidden files.

## 0. Verdicts

| claim | verdict | level |
|---|---|---|
| U18 (closing argument) | **PROVED** (for the reading of (MS) in 1.0); a weaker form (MS*) is enough, see 1.4 | 1 |
| U17 (short clusters next to a long one) | **PROVED**, as stated, see Section 3 (level 1: not proved, Section 2) | 2 |

## 1. U18: PROVED (level 1)

### 1.0. The reading of (MS)

(MS) contains two words that are not defined in the input: "range of scales" and the parameter w. I use the following reading; everything else is literal.
- *Class P_R* (R >= 1): S and Sigma are finite unions of closed intervals; every component of S has length >= e^{-R}|S|, S lies in an interval of length e^R|S|; the same for Sigma. "R = log of the range of scales" means: (S,Sigma) is in P_R (R is an upper bound).
- *(MS)*: there is an absolute constant C_M such that for all R >= 2, all eps, w in (0,1] and all (S,Sigma) in P_R the statement holds with p = (R/(eps w))^{C_M}, D_0 = eps w|S||Sigma|/(C_M R^4), for one extremal F [F^ = 0 off Sigma, ||F|| = 1, int_{R\S}|F|^2 = delta(S,Sigma)], and for the pair (Sigma,-S). So w is a free parameter (the loss allowed in one round is w|S||Sigma|), and (MS) can be used for sub-pairs and for small eps.
- The right side of (MS) increases with p; so I may take p as a power of 2 (then C_M+1 in place of C_M).

*Notation.* A_S(h) = |S+[0,h]|, n_S(t) = number of the t-clusters. "Dyadic" = power of 2. C, C_0, C_1, ... absolute constants, C_0, c_0 as in (N). E(S,Sigma) = log(1/delta(S,Sigma)). Facts used without comment:
 (1.1) A_S(h) = |S|+int_0^h n_S(t)dt [every bounded gap contributes min(h,gap), the outside h]; so A_S is increasing, A_S(h) >= |S|+h, and A_S(h) = sum of the lengths of the components of S+[-h/2,h/2], each >= h. If some h-clusters are deleted, the h-clusters of the rest are the other ones, and A_S(h) decreases by at least h for each deleted cluster.
 (1.2) delta decreases if S or Sigma grows. delta(S,Sigma) = min{int_{R\Sigma}|g^|^2 : g in L^2(S), ||g|| = 1} [this is delta(Sigma,-S)].

### 1.1. Removal

**Lemma 1.** Let F be extremal for (S,Sigma), and let r h-clusters K of S satisfy int_K|F|^2 <= e^D delta. Let S' be S without them. If S' is not empty, E(S,Sigma) <= E(S',Sigma)+D+log(1+r). If S' is empty, E(S,Sigma) <= D+log(1+r).
*Proof.* int_{R\S'}|F|^2 <= (1+re^D)delta, and F is admitted for (S',Sigma). If S' is empty, 1 = ||F||^2 <= (1+re^D)delta. QED

### 1.2. One round

**Proposition 1.** There are absolute constants C_1, C_2, C_3 with the following property. Let 0 < eps <= 1/C_1, 0 < w <= 1, R >= C_1 log(2/eps), lam = R/(eps w), (S,Sigma) in P_R, T = |S||Sigma| >= lam^{C_2}. Then (a) E(S,Sigma) <= (w+C_1 eps)T+C_1, or (b) there is a pair (S_1,Sigma_1) in P_{R_1}, R_1 = C_3 log lam, with |S_1| <= (1+C_1 eps)|S|, |Sigma_1| <= (1+C_1 eps)|Sigma| and E(S,Sigma) <= E(S_1,Sigma_1)+wT.

*Step 1: removal until the pair is stable.* This is the only place where (MS) is used. All pairs (S',Sigma') below consist of components of S and of Sigma. We stop with (a) as soon as |S'| < eps|S| or |Sigma'| < eps|Sigma|: then by (N) E(S',Sigma') <= C_0 eps T+log(1/c_0) (or S' is empty, see Lemma 1). Otherwise (S',Sigma') is in P_{2R}, since R >= log(1/eps). We use (MS) with 2R in place of R; p, D_0 = eps w|S'||Sigma'|/(16C_M R^4) belong to 2R. For dyadic h let
 Q(h) = sum over dyadic s in [h,A_{S'}(h)] of (s/h)^{1/2}A_{Sigma'}(p/s).
An h-cluster K of S' is *light* if 2p|S' n K|Q(h) <= D_0. By (MS) all light h-clusters but at most x(h) = (eps/2R)A_{S'}(h)/h satisfy int_K|F|^2 <= e^{D_0}delta. Let t_0 be the largest dyadic number <= eps e^{-R}|S|, HH_S the set of the dyadic h in [t_0,e^R|S|]; it has at most 8R elements. The pair is *stable* if for every h in HH_S the number of the light h-clusters of S' is < 2x(h), and if the same holds for Sigma'.
If S' has >= 2x(h) light h-clusters for some h in HH_S, we delete all those that satisfy int_K|F|^2 <= e^{D_0}delta; these are at least x(h). So A_{S'}(h) is multiplied by a factor <= 1-eps/2R. At the beginning A_{S'}(h) <= 2e^R|S|, and always A_{S'}(h) >= h >= t_0. So for each h there are at most CR^2/eps deletions, together at most CR^3/eps; for Sigma' the same. S' has at most e^R components; so by Lemma 1 a deletion costs at most D_0+R+1. The total cost is at most
 (CR^3/eps)(eps w T/(16C_M R^4)+R+1) <= CwT/R+CR^4/eps <= wT/2,
if C_1 and C_2 are large. So we stop with (a), or we reach a stable pair with E(S,Sigma) <= E(S',Sigma')+wT/2, |S'| >= eps|S|, |Sigma'| >= eps|Sigma|.

*Step 2: a stable pair is solid at a coarse scale.* We write S, Sigma for the stable pair and S_in, Sigma_in for the pair at the beginning; so eps|S_in| <= |S| <= |S_in|, T' := |S||Sigma| >= eps^2 T. Put A = A_S, B = A_Sigma, g(s,h) = (s min(s,h))^{1/2}. Note g(s,h) <= s and g(s,h) <= (sh)^{1/2}.
(2.1) *Claim: there is q <= lam^C such that with kap = eps/(3q) for every h in HH_S with A(h) > (1+21 eps)|S| there is a dyadic s <= A(h) with g(s,h)B(p/s) >= kap A(h)|Sigma|.*
Proof. A cluster that is not light has |S n K| > D_0/(2pQ(h)); so there are at most 2p|S|Q(h)/D_0 of them. As the pair is stable, n_S(h) <= 2p|S|Q(h)/D_0+2x(h). By (1.1), int_t^{2t}n_S <= t n_S(t) and int_0^{t_0}n_S <= t_0 n_S(0) <= eps|S| [n_S(0) <= e^R|S|/|S_in|],
 A(h) <= (1+eps)|S|+(2p|S|/D_0) sum_{t in HH_S, t < h} tQ(t)+(eps/R) sum_{t in HH_S, t<h} A(t).
The last sum is <= 8R A(h): *here the size (eps/R)A(h)/h of the exceptional set is needed.* The first sum is
 sum_t sum_{s in [t,A(t)]}(st)^{1/2}B(p/s) <= sum_{s <= A(h)} s^{1/2}B(p/s) sum_{t <= min(s,h)}t^{1/2} <= 4 sum_{t_0 <= s <= A(h)} g(s,h)B(p/s),
with at most 9R numbers s. So A(h)/|S| <= (1+10 eps)(1+q m), m = max_s g(s,h)B(p/s)/(|S||Sigma|), q = 72pR|S||Sigma|/D_0 = C pR^5/(eps w). If A(h) > (1+21 eps)|S|, then qm >= eps, so 1+qm <= 2qm/eps and A(h)/|S| <= 3qm/eps = m/kap. QED
By symmetry: (2.1') *for the scales y in HH_Sigma with B(y) > (1+21 eps)|Sigma| there is a dyadic tau <= B(y) with g(tau,y)A(p/tau) >= kap B(y)|S|.*
We say that S is *solid* at h if A(h) <= (1+21 eps)|S|; then A(h) <= 2|S|. S is solid at every h < t_0. The same for Sigma.

(2.2) *Claim: if T' > 8p kap^{-3}, then S is solid at all dyadic h <= kap^2|S|/8, and Sigma at all dyadic y <= kap^2|Sigma|/8.*
Proof. Suppose that S is not solid at h_0 <= kap^2|S|/8; so h_0 is in HH_S. We construct h_0, y_1, h_1, y_2, h_2, ...; at all h_j S is not solid, h_j in HH_S.
 *From h_j to y_{j+1}.* Take s from (2.1) for h_j, y = y_{j+1} = p/s (dyadic). If y > e^R|Sigma_in|, then B(y) <= 2y, and kap A(h_j)|Sigma| <= g(s,h_j)B(y) <= s.2p/s = 2p, impossible, since A(h_j)|Sigma| >= T'. Suppose that Sigma is solid at y. Then kap A(h_j) <= 2(s h_j)^{1/2} and s <= A(h_j), so
 (2.3) A(h_j) <= 4kap^{-2}h_j.   *[here s <= A(h) is needed]*
 For j = 0 this gives h_0 >= kap^2|S|/4, a contradiction. For j >= 1 y_j and tau = p/h_j belong to the step before, and by g(tau,y_j) <= tau: kap B(y_j)|S| <= (p/h_j)A(h_j) <= 4p kap^{-2}, impossible, since B(y_j)|S| >= T'. So Sigma is not solid at y_{j+1}, and y_{j+1} is in HH_Sigma.
 *From y_j to h_j.* Take tau from (2.1') for y_j, h_j = p/tau. As before h_j <= e^R|S_in|. If S were solid at h_j, then kap B(y_j) <= 2(tau y_j)^{1/2}, tau <= B(y_j), so B(y_j) <= 4kap^{-2}y_j; and by the step before (s = p/y_j, g <= s) kap A(h_{j-1})|Sigma| <= (p/y_j)B(y_j) <= 4p kap^{-2}, impossible. So S is not solid at h_j, and h_j is in HH_S.
 *The gain.* With g(s,h) <= (sh)^{1/2} in both steps, s y_{j+1} = p and tau h_{j+1} = p,
 kap A(h_j)|Sigma| <= (s h_j)^{1/2}B(y_{j+1}),  kap B(y_{j+1})|S| <= (tau y_{j+1})^{1/2}A(h_{j+1}),
 so A(h_j)h_j^{-1/2} <= (p/(kap^2 T'))A(h_{j+1})h_{j+1}^{-1/2}.   *[here the exponent 1/2 is needed: s and y cancel]*
 So A(h_j)h_j^{-1/2} is strictly increasing in j, and the h_j are infinitely many different elements of the finite set HH_S. Contradiction. For Sigma begin with y_0. QED
As kap^{-1} <= lam^C, p <= lam^C, T' >= eps^2T, the condition in (2.2) follows from T >= lam^{C_2}.

*Step 3: thickening.* Let h_1, y_1 be the largest dyadic numbers <= kap^2|S|/8, kap^2|Sigma|/8, S^# = S+[0,h_1], Sigma^# = Sigma+[0,y_1]. By (2.2) |S^#| <= (1+21 eps)|S|, |Sigma^#| <= (1+21 eps)|Sigma|; both are unions of at most N_0 = 40 kap^{-2} intervals of length >= h_1, y_1. By (1.2) E(S,Sigma) <= E(S^#,Sigma^#).

*Step 4: distant groups decouple.*
**Lemma 2.** There is an absolute constant C_5. Let S = S_1 u ... u S_M, S_i in intervals J_i of length <= b with mutual distances >= H > 0, Sigma measurable, |S|, |Sigma| < oo, delta = delta(S,Sigma) >= e^{-T_*}, T_* >= 1, a = C_5T_*/H. Then delta(S_i,Sigma+[-a,a]) <= C_5M log^2(2+a(b+H)) delta for some i.
*Proof.* Let m be the smallest integer >= T_*+C, u = 2e^2/(pi H), psi(x) = c (sin(pi u x)/(pi u x))^{2m}, int psi = 1. Then psi >= 0, psi^ = 0 off [-mu,mu], and mu <= a. c <= Cum^{1/2}, so int_{|x|>=H/2}psi <= Cum^{1/2}H(pi uH/2)^{-2m} <= Cm^{1/2}e^{-4m} <= e^{-3m}. Let I_i = J_i+[-H/2,H/2], chi_i = 1_{I_i}*psi. Then 0 <= chi_i <= 1, chi_i >= 1-e^{-3m} on J_i, chi_i <= e^{-3m} on the other J_k. chi_i^ = (1_{I_i})^ psi^ lives on [-a,a], and |(1_{I_i})^(x)| <= min(b+H,1/(pi|x|)), |psi^| <= 1; so ||chi_i^||_1 <= C log(2+a(b+H)) =: Lam.
Take g in L^2(S), ||g|| = 1, int_{R\Sigma}|g^|^2 = delta (1.2), g_i = g1_{S_i}. Then ||g chi_i-g_i|| <= e^{-3m}. For x not in Sigma+[-a,a] (g chi_i)^(x) = int g^(x-v)chi_i^(v)dv contains only values of g^ off Sigma. By Young's inequality the norm of (g chi_i)^ in L^2(R\(Sigma+[-a,a])) is <= Lam delta^{1/2}, so that of g_i^ is <= Lam delta^{1/2}+e^{-3m} <= 2 Lam delta^{1/2}. For some i ||g_i||^2 >= 1/M. QED

We apply Lemma 2 twice. By (N) all delta in question are >= e^{-CT}. Let H = C_6N_0|S_in|/eps^2. The H-clusters S_i of S^# lie in intervals of length <= 2N_0H with mutual distances >= H; there are at most N_0 of them. a = CT/H satisfies 2aN_0 <= eps^2|Sigma_in| <= eps|Sigma^#|, if C_6 is large; so Sigma' := Sigma^#+[-a,a] has at most N_0 components and |Sigma'| <= (1+eps)|Sigma^#|. For some i
 E(S^#,Sigma^#) <= E(S_i,Sigma')+C log(N_0 T).
If |S_i| < eps|S_in|, (N) gives (a). Otherwise we do the same with (Sigma',-S_i), H' = C_6N_0|Sigma_in|/eps^2, and get a cluster Sigma_1 of Sigma' and S_1 := S_i+[-a',a'], |S_1| <= (1+eps)|S_i|, with E(S_i,Sigma') <= E(S_1,Sigma_1)+C log(N_0 T). If |Sigma_1| < eps|Sigma_in|, (N) gives (a).
Otherwise (b): |S_1| <= (1+eps)(1+21eps)|S_in|, the same for Sigma_1. Every component of S_1 has length >= h_1 >= kap^2 eps|S_in|/16, and S_1 lies in an interval of length <= C N_0^2|S_in|/eps^2; and eps|S_in| <= |S_1| <= 2|S_in|. The same for Sigma_1. So (S_1,Sigma_1) is in P_{R_1} with R_1 = C log(1/(kap eps)) <= C_3 log lam. The losses are wT/2+C log(N_0T) <= wT. This proves Proposition 1. QED

### 1.3. Conclusion: rounds with R -> C log R

**Theorem (U18).** (MS) and (FC) imply: there is an absolute constant c > 0, and for every eps in (0,1] a constant C(eps), such that C(S,Sigma) <= C(eps)e^{(pi+eps)|S||Sigma|} for all (S,Sigma) in P_R with R <= (|S||Sigma|)^c.
*Order of the constants:* C_M (from (MS)); C_1, C_2, C_3; c = 1/(6C_2); eps; e = eps/C_9; R_* = R_*(e); T_1 = T_1(e); then the constant of (FC) for M = N = e^{R_*}.
*Proof.* Let T_0 = |S||Sigma|, e small. R_* is so large that for all R >= R_*: C_1log(2R/e) <= R and C_3log(R^3/e^2) <= R/2. Let R_0 = max(R,R_*), R_{j+1} = max(R_*,C_3log(R_j^3/e^2)); so R_{j+1} = R_* or R_{j+1} <= R_j/2. Let J be the first index with R_J = R_*. Then sum_{j<J}1/R_j <= 2/R_* <= 1.
(S_0,Sigma_0) = (S,Sigma). In round j < J we apply Proposition 1 with R = R_j, *eps_j = w_j = e/R_j*; so lam_j = R_j^3/e^2. Let T_j = |S_j||Sigma_j|. If T_j < eT_0, we stop: E(S_j,Sigma_j) <= C_0eT_0+C by (N). If T_j >= eT_0, then T_j >= lam_j^{C_2}, because lam_j^{C_2} <= max(T_0^{1/2},R_*^{3C_2})e^{-2C_2} and T_0 >= T_1(e). In case (a) we stop, E(S_j,Sigma_j) <= CeT_j+C. In case (b) (S_{j+1},Sigma_{j+1}) is in P_{R_{j+1}}, T_{j+1} <= (1+C_1e/R_j)^2T_j. So T_j <= (1+Ce)T_0 for all j, and the sum of the losses is at most sum_j(e/R_j)2T_0 <= 2eT_0.
If we stop, E(S,Sigma) <= CeT_0+C. Otherwise (S_J,Sigma_J) is in P_{R_*}; so S_J and Sigma_J have at most e^{R_*} components, a number that depends only on e. By (FC) E(S_J,Sigma_J) <= (pi+e)T_J+log(1/c(e^{R_*},e^{R_*},e)). Together E(S,Sigma) <= (pi+Ce)T_0+C(e). For T_0 < T_1(e) use (N). As C(S,Sigma) <= 2/delta, this is the claim with C_9 large. QED

U1, U2, U4, U15 are not needed.

### 1.4. Where (MS) is used, and what is enough

*Place.* (MS) is used only in Step 1 of Proposition 1, for the light clusters. Its parts enter as follows.
| part of (MS) | where it is needed |
|---|---|
| the bound, only when its right side is <= D_0 | Lemma 1, cost of one deletion |
| D_0 = eps w T/(CR^4) | at most CR^3/eps deletions, total loss <= wT |
| at most (eps/R)A(h)/h exceptions | (i) every deletion lowers A(h) by the factor 1-eps/2R; (ii) the exceptions add <= C eps A(h) in (2.1) |
| s <= A(h) | (2.3), the end of the chain |
| (s/h)^{1/2} | "The gain" in (2.2): s and y = p/s cancel |
| both roles | both halves of the chain; and S, Sigma both have to become solid |
| all sub-pairs, eps_j = w_j = e/R_j | rounds in 1.3 (the losses and the factors 1+C eps_j have to be summable) |

*A weaker form that is enough.* Let lam = R/(eps w), rho = (eps/R)^{C_M}.
> **(MS\*)** For (S,Sigma) in P_R with T = |S||Sigma| >= lam^{C_M} and dyadic h call an h-cluster K of S *light* if |S n K| max{(s/h)^{1/2}|Sigma+[0,lam^{C_M}/s]| : h <= s <= lam^{C_M}A(h)} <= lam^{-C_M}T. If more than (eps/R)A(h)/h of the h-clusters are light, there is a set KK of h-clusters with |KK| >= rho A(h)/h and int_{union of KK}|F|^2 <= exp(rho wT/(C_M R^2)) delta. The same for (Sigma,-S).

So it is enough to remove a polynomially small proportion rho of the light clusters, together, at a polynomially small cost; no bound is needed for clusters that are not light, and none for each single cluster; the powers of lam may be different at every place. The proof is the same: at most CR^2/rho deletions; in (2.1) kap^{-1} <= lam^C; in (2.3) A(h_j) <= 4kap^{-2}lam^{C_M}h_j. The size (eps/R)A(h)/h may be replaced by e_h A(h)/h with sum_h e_h <= eps, e_h >= rho.

*The exponent 1/2 is the limit of this argument.* Smaller exponents make (MS) stronger. Let (MS_t) be (MS) with (s/h)^t, 1/2 < t < 1. Then (MS_t) can be empty for a pair that is not solid. *Example.* u = (1-t)/(2t-1), N = T^{1+2u}; S = N intervals of length 1/N with period T^{-1-u} (so |S| = 1, and S fills an interval of length T^u); Sigma = N intervals of length T/N with period T^{-u} (it fills an interval of length T^{1+u}). For h <= T^{-1-u} a cluster of S is one interval; with s ~ A_S(h) >= Nh we have (s/h)^t >= cN^t, 1/s >= cT^{-u}, |Sigma+[0,p/s]| >= cT^{1+u}, so
 |S n K|(s/h)^t|Sigma+[0,p/s]| >= cN^{t-1}T^{1+u} = cT^{1+u-(1-t)(1+2u)} = cT.
For larger h S is one cluster, and the product is >= T with s = h. In the same way for Sigma: (T/N)N^t.cT^u = cT. So no cluster is light at any scale, in either role; the right side of (MS_t) is >= cpT >= E(S,Sigma) for all clusters, and (MS_t) says nothing. But A_S(h) >= T^u for h >= T^{-1-u}, so S is far from solid. Here R = (1+2u)log T, a bounded multiple of log T for fixed t. For t = 1/2 u is infinite. [The pair itself is harmless: its cells have one size, and U15 with b <= h removes them. It only shows that (MS_t), t > 1/2, and (FC) do not close by this argument.]

*Not needed:* U1, U2, U4, U15, and the precise form of f outside of the light clusters. *Not examined:* whether (MS) is true.

### 1.5. Numerical check of (2.2) and of the exponent

The largest functions A, B that satisfy (2.1), (2.1') can be computed on the dyadic grid by monotone iteration (`n131_U18_blind_reconstruction_code/fix.py`, fix2.py). It confirms the proof and the last remark; it is not used in it.
- Exponent 1/2, eps = 0.001, p = 2^4, q = 2^8 (so kap^2/8 = 2^{-42}): for log_2 T = 120, range 2^{+-200}, and for log_2 T = 240, range 2^{+-300}, S is solid up to h = 2^{-30} and Sigma up to 2^{-30}T. The scale depends neither on T nor on the range, as (2.2) says.
- Exponent t > 1/2, log_2 T = 60: for a short range the same happens, but when the range R/log 2 passes about 140-160 (t = 0.6), 80-100 (t = 0.7), 60-80 (t = 0.75), the largest solution is not solid at any scale. So in these computations the argument fails for t > 1/2 exactly when the range is longer than a multiple of log T.

## 2. U17 at level 1: not proved; level 2 request (answered, see Section 3)

I worked on it from 6:31 PM to 06:57 PM PST. Result: a reduction (proved) that explains all terms of D, and one step that I cannot do. I found nothing that speaks against the claim. U18 does not use U17.

### 2.1. Reduction (proved)

Let eps^2 = int_{R\Sigma}|f^|^2, f_k = f1_{I_k}, and let lam = c(1+b_0/h)^{-1/2} with a small absolute c. Put
 Sigma' = Sigma_a u {x : |Sigma n [x-r,x+r]| > 2 lam r for some r > 0}.
By the maximal theorem of Hardy and Littlewood |Sigma'| <= |Sigma_a|+(C/c)(1+b_0/h)^{1/2}|Sigma|. This is the bracket {...} in U17.
**Lemma 3.** *Suppose that (\*) int_{R\Sigma'}|f_k^|^2 <= t^C eps^2. Then U17 holds for I_k with b <= h.* Proof: f_k is in L^2(G n I_k). By (N) for the pair (G n I_k,Sigma'), int|f_k|^2 <= c_0^{-1}e^{C_0|G n I_k||Sigma'|}int_{R\Sigma'}|f_k^|^2. QED
[For b > h one needs (\*) with a set Sigma' that is larger by the factor 1+b/h.]
So U17 would follow, if *the Fourier transform of the short piece f_k is small already off the set where Sigma has density > c(h/b_0)^{1/2} at some scale, or distance < C log t/h.* (I do not claim that (\*) is equivalent to U17.)

*Where the square root comes from.* cos(pi W(x^2-b_0^2/4)^{1/2}) is entire of type pi W, bounded by 1 for |x| >= b_0/2; at the distance h from [-b_0/2,b_0/2] it oscillates with the frequency about W(b_0/h)^{1/2}/4. So for an interval Sigma of length W the set in (\*) must have at least this length.

### 2.2. The exact point where I am stuck

Let x be off Sigma'. Let chi be a function with band [-r,r], chi = 1 near I_k. Then f_k^(x) = (f chi)^(x)-(contribution of I_0)-(contributions of the other short intervals), up to small terms.
- If r < dist(x,Sigma), the first term is <= C eps log t. On I_0 a band r allows |chi| <= e^{-c_1 r(b_0h)^{1/2}} (Chebyshev). *But the energy of f in I_0 can be as large as e^{Cb_0|Sigma|}eps^2*, with the whole measure |Sigma|, and r(b_0h)^{1/2} is only comparable with b_0|Sigma n [x-r,x+r]|.
- If r is so large that chi kills I_0, the band reaches Sigma, where f^ is large.
- If Sigma is one interval, both should fit (r ~ (b_0/h)^{1/2}|Sigma|+log t/h; I have not written this case out). For many intervals one would like to treat each part Sigma n Q (Q a component of Sigma') alone, with the energy e^{Cb_0|Sigma n Q|}. *The parts p_Q of f with frequencies in Q are not small in the gaps one by one; only their sum is.* I cannot separate them with the loss t^C, because the smoothing at the scale a = C log t/h only gives a factor t^{-C} against energies e^{Cb_0|Sigma|}.

**LEVEL 2 REQUEST (statements only):**
1. How is the energy in the neighbouring cells, which can exceed that of I_k by more than any power of t, removed at the cost of a = C log t/h only? (The same happens already in U15, where a = C log(2+T_*)/h, but delta >= e^{-T_*}.) A statement of the lemma that does this for one scale would be enough for a second attempt.
2. Is (\*) the statement that is proved, or is the argument on the side of x (random periodization, then a local form of (NT) or (TN) for polynomials with holes)?

## 3. U17, level 2: PROVED

*Level 2 input* (allowed by the coordinator at 7:42 PM PST): the statement T6 with the permitted facts in `blind_inputs/n131_night_T.md`, and the report `n131_T_blind_reconstruction.md` of another blind reader (its scheme S1 to S6 and its proof of T6). The scheme is his; I have derived every step again, because the window changes. *New here:* two lengths. The local norms use a tiny window th, so the long piece is under control off a set O of measure <= 2|Sigma|, and only O is multiplied by the square root. The length C log t/h is used only in the gluing step, so it costs only |Sigma_a|. The statement (\*) of Section 2 is not used and stays undecided.

> **Theorem (U17).** I_0 of length b_0 and I_1..I_m of lengths <= b <= b_0 have mutual distances >= h; G is a measurable subset of the union, Sigma a union of N bounded intervals, f in L^2(G), k >= 1. Then int_{I_k}|f|^2 <= e^D int_{R\Sigma}|f^|^2,
> D = C|G n I_k|(1+b/h){|Sigma_a|+(1+b_0/h)^{1/2}|Sigma|}+C log t, a = C log t/h, t >= 2+m+N+(b_0+h)|Sigma_a|+b_0/h+N/(h|Sigma|).

### 3.0. Conventions

By scaling h = 1. t may be replaced by Ct (t >= 2; this changes only the absolute constants in a and in C log t), so I assume that t is large. F = f^, F_i = (f1_{I_i})^ (entire), F = sum_{i>=0}F_i, ep^2 = int_{R\Sigma}|F|^2. We may assume f != 0; then ep > 0. x is the frequency variable, z = x+i eta. D(x,s) is a disc; E[u] is the Poisson extension of u to both half planes; K_s*u(x) = mean of E[u] over D(x,s), so K_s >= 0, int K_s = 1; la(s) = mean of |eta| over D(x,s) = 4s/(3 pi).
**Constants, in this order.**
- *the tiny window:* th = min{1/2,|Sigma|/(2N)}, slightly smaller if necessary, such that the components of O := Sigma+(-th,th) have disjoint closures. So |O| <= 2|Sigma| and 1/th <= 4t;
- r_1 = t^{-20};  rho = A_1 log t, A_1 absolute and large;  log La = 2 pi rho+(1/2)log(1/th)+log 8;
- O' := Sigma+(-r,r), r = 21 rho; so |O'| <= |Sigma_a|, if a = 21A_1 log t;
- B := 1+b, Dl := b_0-b >= 0. (Short pieces have the type pi B, the long one pi(B+Dl).)
*Local norm:* |G|_z = ((1/2th) int_{-th}^{th}|G(z+s)|^2ds)^{1/2}. It is the norm of a holomorphic function with values in L^2(-th,th); so log|G|_z is subharmonic. For real s |e(sz)|, z -> z+real, does not change; so |e(c.)G|_x = |G|_x for real c, x.

### 3.1. The threshold

om(y) = (1+r_1^2y^2)^{-1}, nu(x)^2 = int_{R\Sigma}|F(y)|^2om(x-y)dy, n = log nu, l = n+log La. Then
 (3.1) int nu^2 = pi ep^2/r_1;  |n'| <= r_1, |n''| <= Cr_1^2, |n(x)-n(y)| <= 1+log(1+r_1|x-y|)
[|om'| <= r_1om, |om''| <= Cr_1^2om, om(x-y) <= 2(1+r_1^2|x-x'|^2)om(x'-y)]. Hence |E[n](z)-n(x)| <= e_0 := t^{-7} for |z-x| <= t (t large), and |(-Laplace)^{1/2}n| <= C_5r_1 <= 1; so E[n]+|eta| is subharmonic in C.
 (3.2) *If (x-th,x+th) does not meet Sigma, then |F|_x <= th^{-1/2}nu(x) <= La nu(x)/8.* [|F|_x^2 <= nu(x)^2/(2th om(th)).]
*This is the point of the tiny window:* (3.2) holds for all x off O.
v := log^+(max_{i>=1}|F_i|_x/(La nu(x))): the excess of the SHORT pieces. So l+v = max(l,max_{i>=1}log|F_i|_x).
*Decay.* We may assume that v has compact support. Otherwise replace f by f*g_d, g_d^(y) = (sin(pi d y)/(pi d y))^4: the intervals grow by 2d on both sides, F_i becomes O(|y|^{-4}), while nu(x) >= c/(1+|x|). The proof below gives a bound for |{v_d > 0}| with b+4d, b_0+4d and the distance 1-4d; for d -> 0 F_i and nu converge pointwise, so 1_{v>0} <= liminf 1_{v_d>0}, and Fatou's lemma gives the bound for |{v > 0}|. Section 3.5 is applied to the original f. (With the distance 1-4d the gain in Lemma 4 is 2 pi(1-4d)|eta|; there is room for this.)

### 3.2. Extension into O

D_O := C\(R\O); u = u_O its Martin function (harmonic in D_O, 0 on R\O, |eta|+O(1) at oo); X_O(x) = 1+(1/pi)int_O u(s)(x-s)^{-2}ds.
Let V be the function that is harmonic in D_O, equal to l+v on R\O, with V-pi B|eta| = O(log(2+|z|)): V = (harmonic extension of l+v)+pi B u. Let v^- := V|_R-l; so v^- = v off O.
(a) *V >= log|e(c_i.)F_i|_z for i >= 1 (c_i = centre of I_i), and V >= E[l]+|eta|, in C.* The left hand functions are subharmonic, their growth is at most pi b|eta|+C and |eta|+O(log|z|), and pi b, 1 <= pi B; on R\O they are <= l+v. Phragmen-Lindelöf in D_O.
(b) *V is subharmonic in C.* This is clear in D_O. At x off O V(x) = max(l(x),max_{i>=1}log|F_i|_x) is the value of one of the functions in (a), which is <= its means, hence <= the means of V.
(c) As V = E[V|_R]+pi B|eta|, (b) gives for all real x
 (3.3) K_rho*v^-(x)-v^-(x) >= -pi B la(rho)-e_0.
 By (a) v^- >= 0 on R, and
 (3.4) log|F_i|_x <= l(x)+v^-(x) on R, i >= 1;
 (3.5) log|F_0|_x <= l(x)+v^-(x)+log(m+1)+pi Dl u(x) on R.
 *(3.5):* off O F_0 = F-sum_{i>=1}F_i, so by (3.2) |F_0|_x <= (m+1)e^{l+v}. *The long piece is bounded by the short ones off O.* In D_O log|e(c_0.)F_0|_z is subharmonic of growth pi b_0|eta|+C <= pi(B+Dl)|eta|+C, and V+log(m+1)+pi Dl u is harmonic with the growth pi(B+Dl)|eta|; Phragmen-Lindelöf again.

### 3.3. Gluing at the length rho

**Lemma 4.** *Let x be off O' and v(x) > 0, and let e(x) := (1/2)Dl(X_O(x)-1) <= 1/8. Then K_rho*v^-(x)-v^-(x) >= (3/4)pi la(rho).*
*Proof.* Order all M = m+1 intervals by position, J_1 < ... < J_M, and let L_j be the sum of the transforms of the first j pieces; L_0 = 0, L_M = F. Some short piece has |F_i|_x = La nu(x)e^{v(x)}, and it is a difference of two consecutive L_j; so |L_j|_x >= La nu(x)e^{v(x)}/2 for some j. By (3.2) j < M. Let ze be the right end of J_j, and
 Q = e(ze.)L_j for eta > 0,  Q = -e(ze.)(F-L_j) for eta < 0,  P(z) = (1/2 pi i)int_{x-2rho}^{x+2rho}e(ze s)F(s)(s-z)^{-1}ds.
On (x-2rho,x+2rho) both have the jump e(ze s)F(s), so Q-P is holomorphic in D(x,2rho). (x-2rho,x+2rho) does not meet Sigma; so ||F||_{L^2(x-2rho,x+2rho)} <= 2^{1/2}nu(x), and by the bound of the Cauchy projection in L^2 on every horizontal line |P|_z <= th^{-1/2}nu(x), also for the boundary values. As La >= 8th^{-1/2}, |Q-P|_x >= La nu(x)e^{v(x)}/4 (boundary values from above). By the mean value inequality
 (3.6) l(x)+v(x)-log 4 <= mean over D(x,rho) of log|Q-P|_z.
*Upper bound.* Let eta > 0. For i <= j e(ze z)F_{J_i}(z) = int_{J_i}f(s)e((ze-s)z)ds with ze-s >= 0 is bounded in the upper half plane; so log|.|_z <= E[log|F_{J_i}|](z). Let eta < 0. For i > j s-ze >= 1 on J_i, so log|.|_z <= E[log|F_{J_i}|](z)-2 pi|eta|. We insert (3.4), (3.5), E[n] <= n(x)+e_0, and log La >= 2 pi rho >= 2 pi|eta|:
 log|Q-P|_z <= l(x)+e_0+log(M+1)+log(m+1)+E[v^-](z)-2 pi|eta|1_{eta<0}+pi Dl E[u](z)1_H(z),
where H is the half plane on whose side I_0 lies [upper, if I_0 is one of J_1..J_j]. The term P is included: |P|_z <= th^{-1/2}nu(x) <= e^{l(x)-2 pi rho}/8 by the choice of La.
For z in D(x,rho), s in O: |s-x| >= 20rho, so |s-z| >= (19/20)|s-x| and E[u](z) = (|eta|/pi)int_O u(s)|s-z|^{-2}ds <= 1.11|eta|(X_O(x)-1). The mean of |eta| over a half disc (divided by the area of D) is la(rho)/2. So by (3.6)
 v(x) <= C log t+K_rho*v^-(x)-pi la(rho)+1.11 pi e(x)la(rho),
because M, m+1 <= t. pi la(rho) = (4/3)A_1 log t; for A_1 large C log t <= pi la(rho)/10, and 1.11/8 < 0.14. As v = v^- at x, the claim follows. QED

### 3.4. The measure of the set where the short pieces are large

Let Z = {v > 0}, O'' = O' u {x off O : e(x) > 1/8}. The permitted inequality s|O|+int_{R\O}min{s,(1/2)Dl(X_O-1)}dx <= (s(s+Dl))^{1/2}|O| with s = 1/8 gives |{x off O : e(x) > 1/8}| <= (1+8Dl)^{1/2}|O|. *Here the square root arises, and it stands only at |O| <= 2|Sigma|.* So
 |O''| <= |Sigma_a|+2(1+8b_0)^{1/2}|Sigma|.
v^- is bounded with compact support, so int(K_rho*v^--v^-)dx = 0. The integrand is >= (3/4)pi la(rho) on Z\O'' (Lemma 4), >= -pi B la(rho)-e_0 on O'' (3.3), and >= 0 at all other points, since there v^- = v = 0. So (3/4)|Z\O''| <= (B+1)|O''|, and
 (3.7) |Z| <= 4(1+b)|O''| <= 8(1+b){|Sigma_a|+(1+8b_0)^{1/2}|Sigma|}.

### 3.5. End of the proof

Let k >= 1, mu = |G n I_k|, 0 < q <= 1/2, Z' = {y : |Z n (y-th,y+th)| > (1-q)2th}; |Z'| <= |Z|/(1-q). Off Z |F_k|_x <= La nu(x). So
 q int_{R\Z'}|F_k|^2 <= int_{R\Z}|F_k|_x^2dx <= La^2 int nu^2 = pi La^2 ep^2/r_1.
f1_{I_k} is in L^2(G n I_k); (N) for the sets G n I_k and Z' gives
 int_{I_k}|f|^2 <= c_0^{-1}e^{C_0mu|Z|/(1-q)}int_{R\Z'}|F_k|^2 <= c_0^{-1}e^{C_0mu|Z|/(1-q)}(pi La^2/(q r_1))ep^2.
With q = 1/(2+C_0mu|Z|) the exponent is <= C_0mu|Z|+2; and log(La^2/(q r_1)) <= C log t, since mu, b_0, |Sigma_a|, 1/th <= 4t. With (3.7) this is the theorem for h = 1. QED

### 3.6. Remarks

1. *What the two lengths do.* With one window of length h, as in T6, the long piece is controlled only off Sigma+(-C log t/h,C log t/h), and the square root stands at |Sigma_a|. Here it is controlled off Sigma+(-th,th), |O| <= 2|Sigma|. The tiny window costs only a factor th^{-1/2} in La, that is C log t in D; for this t has to contain N/(h|Sigma|). The gluing step needs the length C log t/h, but its excluded set O' enters (3.7) without the square root.
2. *Answer to my request in 2.2.* The energy of the long piece is never estimated absolutely. Off O it is at most the sum of the short pieces and of the threshold (3.5), and into O it can grow only by pi Dl u_O, a function that depends on O alone. The maximum of the short pieces satisfies K_rho*v^- >= v^- up to the loss (3.3), with a gain where the intervals can be separated; since int(K_rho*v^--v^-) = 0, the gain can occur only on a small set.
3. *Used without proof:* (N) and the inequality for X_O, both permitted; Phragmen-Lindelöf, Poisson and Cauchy projection estimates for functions with values in a Hilbert space. The inequality for X_O was tested for 1200 cases (random unions of 1 to 5 intervals, Dl = 1, 30, 1000, s = 1/8; `n131_U18_blind_reconstruction_code/xo.py`): the left side is never larger than the right side, and for one interval they are equal.
4. *Not claimed:* the constant C_0 of (N) in the main term (T6 has it; here C = 8C_0 etc.), and the statement (\*) of Section 2.
5. The same proof gives the estimate for a set of short intervals: int over the union of the I_k, k in JJ, with mu = max|G n I_k|; add over k (a factor m <= t).
