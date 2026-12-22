Curated by Paata Ivanisvili

# N131: spectral pieces far apart decouple; fragmentation of one set is harmless when the other has few pieces

Constructor A, 22 December 2026, 05:30-05:55 PT. By-product of the work on N130 (form (a) is blocked, see `NOTE.md`), found with
the fallback problem N131 (exponent in the Amrein-Berthier-Nazarov inequality for two general sets).
**Status: PROVED (partial result for N131; structural, constants not optimized); not yet audited.**

## Claims

Notation: f^(xi) = int f(x) e^{-2 pi i x xi} dx; P_E is multiplication by 1_E, P_Sigma the Fourier multiplier by 1_Sigma; C(E,Sigma) is
the best constant in ||f||^2 <= C (int_{R \ E} |f|^2 + int_{R \ Sigma} |f^|^2). Put delta(E,Sigma) = 1 - ||P_Sigma P_E||^2. For
|E|, |Sigma| < infinity, delta(E,Sigma) is the least value of int_{R \ E} |f|^2 over f with ||f|| = 1 and spectrum in Sigma, and
C = 1/(1 - ||P_Sigma P_E||), so 1/C <= delta <= 2/C.

> **Theorem A (separated pieces decouple).** For every integer q >= 1 and every eta in (0,1] there are K, C, depending only on q and
> eta, with the following property. Let Sigma be contained in a union of at most q intervals of length at most b whose pairwise
> distances are at least K b. Then for every measurable E with |E| < infinity
>   delta(E,Sigma) >= C^{-1} e^{-(pi+eta) b |E|},  hence  C(E,Sigma) <= 2C e^{(pi+eta) b |E|}.
> If Sigma contains an interval of length b, the exponent pi b |E| is optimal (E an interval).
>
> **Theorem B (fragmentation is harmless against few pieces).** For every q >= 1, eta in (0,1] and kappa in (0,1/4] there are Q_0, C,
> depending only on q, eta, kappa, such that: if Sigma is contained in a union of at most q intervals of length at most b (at
> arbitrary positions), then for every measurable E with 0 < |E| < infinity there is a union E* of at most Q_0 intervals with
> |E*| <= |E|/(1-kappa) and
>   delta(E,Sigma) >= C^{-1} e^{-eta b |E|} delta(E*,Sigma).
>
> By the symmetry between f and f^ (Section 1) both theorems hold with the roles of E and Sigma exchanged.

In particular, if Sigma is a union of q intervals J_1,...,J_q whose distances are at least K max|J_j|, then the best exponent over all
measurable E is that of the longest piece: log C(E,Sigma) <= (pi+eta)|E| max|J_j| + O_{q,eta}(1) for every E, while for intervals E
log C(E,Sigma) >= pi|E| max|J_j| - O(log(2 + |E| max|J_j|)). So in this class of pairs, in which neither set need be an interval, intervals are the worst case at the exponential
level, and splitting Sigma into separated pieces lowers the exponent from pi|E||Sigma| to pi|E| max|J_j|.

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1 | Lemma 1 (regularization of E at the scale c|E|) | [proved], uses (T2) |
| B | Theorem B | [proved], uses L1, (T3) |
| A | Theorem A | [proved], uses L1, (T1), (T3) |
| S | Optimality of the exponent in Theorem A | [proved], uses (T4) |
| N | Table in Section 5 | [numerical, guide only] |
| O | N131 for two general sets; Theorem A for gaps comparable to b | [open] |

## 1. Tools

(T1) *One-interval theorem* (sheet N131, "Our progress", verified): if J is an interval, |B| < infinity and eta_1 > 0, then
C(B,J) <= (2 pi/eta_1 + 3/2) e^{(pi+eta_1)|B||J|}. Hence, with kappa_0 = kappa_0(eta_1) = (2 pi/eta_1 + 3/2)^{-1}, every G in L^2
with spectrum in J satisfies int_{R \ B} |G|^2 >= kappa_0 e^{-(pi+eta_1)|B||J|} ||G||^2.

(T2) *Nazarov's Turan lemma* (N93, Theorem 1.5): there is an absolute A >= 1 (A = 316 is known) such that for
P(t) = sum_{k=1}^n c_k e^{i lambda_k t}, lambda_k real, every bounded interval I and every measurable S in I with |S| > 0,
sup_I |P| <= (A|I|/|S|)^{n-1} sup_S |P|. The same holds with n = qM for P(t) = sum_{j=1}^q e^{i mu_j t} Q_j(t), mu_j real, Q_j polynomials
of degree < M: replace each monomial t^m by ((e^{i eps t} - 1)/(i eps))^m; for small eps > 0 this is a sum of at most qM exponentials with
distinct real frequencies, and as eps -> 0 it converges to P uniformly on I. *L^2 form:* if |S| >= kappa |I|, then
  int_I |P|^2 <= B int_S |P|^2,  B = (2/kappa)(2A/kappa)^{2qM}.
Indeed, let m^2 be the mean of |P|^2 over S. The set S' of the points of S with |P|^2 <= 2m^2 has |S'| >= |S|/2 >= kappa|I|/2, so
sup_I |P|^2 <= (2A/kappa)^{2qM} 2m^2 and int_I |P|^2 <= |I| sup_I |P|^2 <= (2A/kappa)^{2qM} (2/kappa) int_S |P|^2.

(T3) *Nazarov's theorem* (N93, Theorem 2.2): C(E,Sigma) <= 130 e^{66|E||Sigma|}, so delta(E,Sigma) >= (1/130) e^{-66|E||Sigma|}.

(T4) For intervals E, J, delta(E,J) <= C (1+|E||J|)^{1/2} e^{-pi|E||J|} (Fuchs, Slepian; sheet N131).

*Roles of E and Sigma.* The Fourier transform conjugates P_E into the Fourier multiplier by 1_{-E} and P_Sigma into multiplication by
1_Sigma; hence ||P_Sigma P_E|| equals the same quantity for the pair (Sigma, -E). So it is enough to prove both theorems as stated.

## 2. Lemma 1 (regularization)

**Lemma 1.** Let q >= 1, kappa in (0,1/2], eta in (0,1], R > 0. There are c in (0,1), Q_0 and C_1, depending only on q, kappa, eta, R,
with the following property. Let Sigma be contained in a union of q intervals of length <= b, let E be measurable, 0 < a = |E| < infinity,
T = ab, and let f have spectrum in Sigma, ||f|| = 1. Let E* be the union of those cells I = [m ell, (m+1) ell), m in Z, ell = c a,
with |E cap I| > (1-kappa)|I|. Then E* consists of at most Q_0 cells, |E*| <= a/(1-kappa), and
  int_{R \ E*} |f|^2 <= C_1 ( e^{eta T} int_{R \ E} |f|^2 + e^{-R T} ).

*Proof.* Let Lambda = log(2A/kappa), y = eta/(q Lambda), L = 2 pi e exp(q Lambda (R+eta)/eta), c = y/(2L), and M = ceil(L c T) >= 1.
Then 2Lc = y, q Lambda y = eta, y log(L/(2 pi e)) = R + eta, and L c T <= M <= L c T + 1. The number of cells in E* is at most
sum |E cap I|/((1-kappa) ell) <= 1/((1-kappa)c) <= 2/c =: Q_0, and |E*| <= a/(1-kappa).

*Taylor approximation.* Write the given intervals as subsets of c_j + [0,b] and split f^ into q disjoint parts supported there. Then
f(t) = sum_j e^{2 pi i c_j t} g_j(t), g_j with spectrum in [0,b] and sum_j ||g_j||^2 = 1. On a cell I with left end t_I put
p_I(t) = sum_j e^{2 pi i c_j t} sum_{m<M} g_j^{(m)}(t_I)(t-t_I)^m/m!. The remainder e_j of g_j is
int_{t_I}^t g_j^{(M)}(s)(t-s)^{M-1}/(M-1)! ds, so by Cauchy's inequality and integration in t
  int_I |e_j|^2 <= (M/(2(2M-1))) (ell^M/M!)^2 int_I |g_j^{(M)}|^2 <= (ell^M/M!)^2 int_I |g_j^{(M)}|^2.
Summing over I and using ||g_j^{(M)}|| <= (2 pi b)^M ||g_j||, |f - p_I|^2 <= q sum_j |e_j|^2 and M! >= (M/e)^M,
  rho^2 := sum_I int_I |f - p_I|^2 <= q ((2 pi b ell)^M/M!)^2 <= q (2 pi e c T/M)^{2M} <= q (2 pi e/L)^{2LcT} = q e^{-(R+eta)T};
here b ell = cT, 2 pi e c T/M <= 2 pi e/L < 1 and M >= LcT.

*Turan's lemma on good cells.* Let |E cap I| <= (1-kappa)|I| and S = I \ E, |S| >= kappa|I|. By (T2), int_I |p_I|^2 <= B int_S |p_I|^2 with
B = (2/kappa) e^{2qM Lambda} >= 1. Hence
  int_I |f|^2 <= 2B int_S |p_I|^2 + 2 int_I |f-p_I|^2 <= 4B int_{I \ E} |f|^2 + 6B int_I |f-p_I|^2.
Summing over all cells outside E*, int_{R \ E*} |f|^2 <= 4B int_{R \ E} |f|^2 + 6B rho^2. Since B <= (2/kappa) e^{2q Lambda} e^{q Lambda y T}
= (2/kappa) e^{2q Lambda} e^{eta T}, the lemma holds with C_1 = (12q/kappa) e^{2q Lambda}. []

## 3. Proof of Theorem B

If |Sigma| = 0, both sides are 1. Otherwise let T = b|E|; |Sigma| <= qb. P_Sigma P_E is a Hilbert-Schmidt operator, so there is f with spectrum in Sigma, ||f|| = 1 and
int_{R \ E} |f|^2 = delta(E,Sigma) =: delta. Apply Lemma 1 with the given kappa and eta and R = 66q. Then, for the set E* of the lemma,
delta(E*,Sigma) <= int_{R \ E*} |f|^2 <= C_1 (e^{eta T} delta + e^{-66qT}). By (T3), delta >= (1/130) e^{-66|E||Sigma|} >= (1/130) e^{-66qT},
so e^{-66qT} <= 130 delta and delta(E*,Sigma) <= 131 C_1 e^{eta T} delta. []

## 4. Proof of Theorem A

We may assume |E|, |Sigma| > 0 (otherwise delta(E,Sigma) = 1). Fix kappa = eta/128, eta_1 = eta/8, eta_2 = eta/4, and let Q_0, C_1 be the constants of Lemma 1 for
(q, kappa, eta_2, R = pi+2). Put K = max(1, 8Q_0/kappa). Let J_1,...,J_{q'} (q' <= q) be the given intervals, |J_j| <= b, with pairwise
distances >= d, where d >= Kb. Let a = |E|, T = ab, and let f be extremal for delta = delta(E,Sigma) as in Section 3. By Lemma 1,
  (4)  int_{R \ E*} |f|^2 <= C_1 ( e^{eta_2 T} delta + e^{-(pi+2)T} ),
E* a union of at most Q_0 cells, |E*| <= a/(1-kappa) <= (1+2 kappa) a.

*Frequency cut-offs.* Let J_j^+ be the d/2-neighbourhood of J_j; then J_i has distance >= d/2 from J_j^+ for i != j. Let
sigma = d/(8(pi+3)T)^{1/2} and phi_j = 1_{J_j^+} * gamma_sigma, gamma_sigma the normal density with standard deviation sigma. A normal
variable with standard deviation sigma exceeds d/2 in absolute value with probability at most 2e^{-d^2/(8 sigma^2)} = 2e^{-(pi+3)T}. So
0 <= phi_j <= 1, |1-phi_j| <= 2e^{-(pi+3)T} on J_j and phi_j <= 2e^{-(pi+3)T} on J_i, i != j. Hence f_j := phi_j(D) f (Fourier multiplier
with symbol phi_j) satisfies
  (5)  ||f_j - P_{J_j} f|| <= 2 e^{-(pi+3)T}.
The kernel k_j of phi_j(D) is the inverse transform of 1_{J_j^+} times e^{-2 pi^2 sigma^2 t^2}; so |k_j(t)| <= (b+d) e^{-2 pi^2 sigma^2 t^2}
<= 2d e^{-2 pi^2 sigma^2 t^2} and, with alpha = 2 pi^2 sigma^2,
  ||k_j||_1 <= 2d (pi/alpha)^{1/2} = 4((pi+3)T/pi)^{1/2} <= 6 T^{1/2},   int_{|t|>=r} |k_j| <= 6 T^{1/2} e^{-alpha r^2}.
Take r with alpha r^2 = (pi+3)T, that is, r = (2(pi+3)/pi) T/d <= 4T/(Kb) = 4a/K. Let N be the r-neighbourhood of E*. Then
|N| <= |E*| + 2r Q_0 <= (1+2 kappa)a + 8a Q_0/K <= (1+3 kappa) a.

*Leakage outside N.* Off N, phi_j(D)(1_{E*} f) only involves values k_j(s) with |s| >= r, and phi_j(D)(1_{R \ E*} f) has norm at most
||k_j||_1 ||1_{R \ E*} f||. By Young's inequality, (4) and (5), for T >= 1,
  ||P_{J_j} f||_{L^2(R \ N)} <= 6T^{1/2} (C_1(e^{eta_2 T} delta + e^{-(pi+2)T}))^{1/2} + 6T^{1/2} e^{-(pi+3)T} + 2e^{-(pi+3)T}
                       <= 6T^{1/2} (C_1(e^{eta_2 T} delta + e^{-(pi+2)T}))^{1/2} + 8T^{1/2} e^{-(pi+3)T}.

*Conclusion.* f = sum_j P_{J_j} f with orthogonal terms, so some j has ||P_{J_j} f||^2 >= 1/q. By (T1) for G = P_{J_j} f and B = N,
  U := (kappa_0/q)^{1/2} e^{-(pi+eta_1)(1+3 kappa)T/2} <= ||P_{J_j} f||_{L^2(R \ N)},   kappa_0 = kappa_0(eta_1).
Here (pi+eta_1)(1+3 kappa) <= pi + eta/8 + 3(pi+1) eta/128 <= pi + 0.23 eta < pi+2. Hence there is T_0 >= 1, depending only on q and eta,
such that for T >= T_0 we have 8T^{1/2} e^{-(pi+3)T} <= U/2 and 36 T C_1 e^{-(pi+2)T} <= U^2/8. For such T, U^2/4 <= 36 T C_1 (e^{eta_2 T} delta
+ e^{-(pi+2)T}) <= 36 T C_1 e^{eta_2 T} delta + U^2/8, so
  delta >= (kappa_0/(288 q C_1 T)) e^{-(pi + 0.23 eta + eta/4) T} >= c_1 e^{-(pi+eta)T},
with c_1 = c_1(q,eta) > 0, since T^{-1} e^{0.52 eta T} is bounded below on [1,infinity). For T < T_0, (T3) and |Sigma| <= qb give
delta >= (1/130) e^{-66 q T_0} >= (1/130) e^{-66 q T_0} e^{-(pi+eta)T}. []

*Optimality.* If Sigma contains an interval J with |J| = b and E is an interval, then ||P_Sigma P_E|| >= ||P_J P_E||, so by (T4)
delta(E,Sigma) <= C(1+b|E|)^{1/2} e^{-pi b|E|}. []

## 5. Relation to N131, and what is left

N131 asks for the optimal exponent kappa* in C(E,Sigma) <= A e^{(kappa*+o(1))|E||Sigma|} over all pairs of sets; intervals give pi, and it
is conjectured (corrected form on the sheet) that they are the worst case. Known before: one of the two sets an interval (project
theorem with exponent pi+eta; exactly, in an unrefereed preprint of Abreu and Speckbacher). Theorem A covers pairs in which
neither set need be an interval: one set lies in boundedly many windows of length b, pairwise separated by K b, and the other is
arbitrary; then the exponent is pi times |E| times the window length, so such pairs never beat intervals. Theorem B says that,
against a set with boundedly many pieces at arbitrary positions, an arbitrary measurable set can be replaced by a union of boundedly
many intervals at the cost of an arbitrarily small exponential factor. So for sets Sigma with at most q pieces, N131 is a problem
about pairs of finite unions of intervals with a bounded number of parameters. Open: gaps comparable to b (Theorem A needs K, which
the proof makes enormous: about 3 * 10^218 for q = 2, eta = 1), and unboundedly many pieces (the Turan constant grows with q).

*Numerics* (`code_A/two_intervals.py`): Sigma = two intervals of length 1/2 with gap g, E optimised over all grid sets by
alternating maximisation. -log of the smallest leakage outside E:

| |E| | one interval of length 1 | g = 0.05 | g = 0.25 | g = 0.5 | g = 2 |
|---|---|---|---|---|---|
| 2 | 3.97 | 2.32 | 2.41 | 2.29 | 2.19 |
| 4 | 9.79 | 6.03 | 4.90 | 4.80 | 4.70 |
| 5 | 12.42 | 6.78 | 6.68 | 6.07 | 6.00 |

For one interval of length 1/2 the values are 1.53, 3.97 and 5.37. So for gaps of at least the piece length (g >= 0.5) the two pieces
do better than one piece by less than 0.9 in all three cases, a bounded factor, and stay far below one interval of total length 1.
For smaller gaps the values lie in between. [numerical, small |E|; a guide only]

## 6. Literature and credit

- N93 = F. L. Nazarov, St. Petersburg Math. J. 5 (1994), 663-717: Theorem 1.5 (Turan's lemma for measurable sets) and Theorem 2.2.
- One-interval theorem: sheet N131 (via the sharp Remez inequality of Tikhonov and Yuditskii). The preprint arXiv:2607.19192 (Abreu,
  Speckbacher) gives the exact extremal statement for one interval; it is not used here.
- D. L. Donoho, P. B. Stark, SIAM J. Appl. Math. 49 (1989), 906-931, Theorem 10: for an interval W and a fixed union T of n equal
  intervals, ||P_W P_T|| tends to the value for one of the pieces when their separation tends to infinity. (A limit for fixed sets;
  there is no uniformity over the other set and no rate.) Similar limits for multiband spectra: J. A. Hogan, J. D. Lakey, Duration
  and Bandwidth Limiting, 2012, Chapter 4.
- Theorems A and B, in particular the uniformity over all measurable E and a separation proportional to b, were not found in the
  literature (two web searches, 22 December 2026; not a complete search).

## 7. Steps an auditor should attack

1. Lemma 1: the choice of y, L, c, M; that the Taylor errors add up over cells (local derivative norms, then Bernstein); the order
   qM in Turan's lemma with polynomial coefficients; the exponent accounting 2qM Lambda <= 2q Lambda + eta T.
2. Section 4: the bound for |N| uses both that E* has at most Q_0 components and r <= 4a/K; check the constants 2(pi+3)/pi <= 4 and
   4((pi+3)/pi)^{1/2} <= 6.
3. The use of (T1) for the set N (any set of finite measure) and the spectral interval J_j of length <= b.
4. That T_0 and all constants depend only on q and eta, and that the case T < T_0 needs only (T3).
5. Theorem B: the extremal f exists (compactness), and (T3) absorbs the error e^{-66qT}.

## 8. Proposed sheet text (sheet N131, "Our progress"; after an audit)

\item (Not yet audited.) \emph{Separated pieces.} For every $q$ and $\eta\in(0,1]$ there are $K,C$ depending only on $q,\eta$ such that:
if one of the sets, say $\Sigma$, is contained in at most $q$ intervals of length at most $b$ with pairwise distances at least $Kb$,
then $C(E,\Sigma)\le Ce^{(\pi+\eta)b|E|}$ for every measurable $E$ of finite measure, and the exponent $\pi b|E|$ is optimal when $\Sigma$ contains
an interval of length $b$. In particular, for unions of boundedly many widely separated intervals the exponent is that of the longest
piece, for every measurable $E$. Moreover, for $\Sigma$ in at most $q$ intervals at arbitrary positions, an arbitrary set $E$ can be replaced by a
union of at most $Q_0(q,\eta,\kappa)$ intervals of total length at most $|E|/(1-\kappa)$ at the cost of a factor $Ce^{\eta b|E|}$. The proof
combines Nazarov's Tur\'an lemma on cells of length $c|E|$ with Gaussian frequency cut-offs and the one-interval bound above. What
remains is the case of gaps comparable to the lengths of the pieces and of unboundedly many pieces.

## Errata after the audit (22 December 2026, 07:01 PT)

Audit: `audit_hostile_A.md`, md5 9ee23e8c6b47f75b6c5d27001c034455, Section 4 (F1-F8). The audited text is everything above this section
(md5 576f67edd8b385f55605b57dbf0d65a6). No theorem and no step of a proof changes.

- E1 (Section 4). If there is only one interval, no distance d is given; put d = K b.
- E2 (Section 4). E* can be empty. Then N is empty, |N| = 0, and the use of (T1) is trivial.
- E3 (Section 6). Donoho-Stark, Theorem 10: "no rate" is not correct. The proof (p. 921) has an additive error of order 1/Delta, Delta the
  smallest distance of the pieces, for fixed n and |T|. It says nothing about leakages that are exponentially small in |T||W|. The reference to
  the book of Hogan and Lakey is withdrawn (it was not opened).
- E4 (Section 6, missing credits). Spectra in unions of intervals: O. Kovrijkine, Proc. Amer. Math. Soc. 129 (2001), no. 10, 3037-3047,
  Theorem 2 (n intervals of length b at arbitrary positions, constant independent of the positions; it gives C(E,Sigma) <= C_n^{1+b|E|});
  O. Kovrizhkin, Contemp. Math. 320 (2003), 249-257, and J. Math. Anal. Appl. 288 (2003), 606-633; M. Saucedo, S. Tikhonov,
  arXiv:2603.21950 (2026, unrefereed): lacunary sequences of intervals. None of them contains the exponent pi or Theorem B.
- E5 (Section 5, an overstatement). "so such pairs never beat intervals" is not proved if Sigma is thin inside its windows (|Sigma| < b), because
  the exponent in Theorem A is pi b|E|. Read: "so unions of boundedly many, widely separated intervals never beat one interval".
- E6 (Section 8). The proposed sheet text is replaced by the wording in Section 7 of the audit: it says that K is enormous and that E* may have
  the larger measure |E|/(1-kappa).
- E7 (Section 4, optional). Since 0 <= phi_j <= 1, the operator phi_j(D) has norm at most 1 on L^2, so the factor 6T^{1/2} in front of
  ||1_{R \ E*} f|| is not needed. Then Theorem A follows from Theorem B in a few lines (the proof on the sheet).
- E8 (`NOTE.md`, Section 1). Problem N134 has four passes now, items (4)-(8) on its sheet.
- The words "not yet audited" (head, Section 8, `NOTE.md`) are out of date: both checks are positive, see `AUDIT.md`.
