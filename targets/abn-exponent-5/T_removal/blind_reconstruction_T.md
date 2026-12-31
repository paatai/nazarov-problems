Curated by Paata Ivanisvili

# Blind reconstruction, N131, line T (removal of light clusters)

| statement | verdict | level |
|---|---|---|
| T1 | PROVED (log 5 suffices) | 1 |
| T4 | PROVED | 1 |
| T5 | PROVED | 1 |
| T8 | PROVED | 1 |
| T6 | PROVED (constants as stated) | 1 |
| T2 | PROVED (log 2.78 suffices) | 1 |

Input: blind_inputs/n131_night_T.md (md5 363100bb901f9cd46324eb1b3b6b0b7f). Report begun: 30 December 2026, 18:19 Pacific. Not opened: targets/abn-exponent-2/B, targets/abn-exponent-4, targets/abn-exponent-5, the folders n131_*_audit_version, the reports n131_*_audit_hostile.md. Used: my own earlier reports n131_U_blind_reconstruction.md (= [U], in particular Claim R and Lemma W there) and n131_BOUND_blind_reconstruction.md (= [BR]).

Notation: norms are L^2 norms; C, A absolute constants that may change.

## T1 — PROVED (even with log 5 in place of log 8)

delta(S,Sigma) = inf{||f-g||^2 : f in PW_Sigma, ||f|| = 1, g in L^2(S)}. Write f = f_X+f_Y, g = g_A+g_B, v_1 = f_X-g_A in V_1, v_2 = f_Y-g_B in V_2, et = ||v_1+v_2|| = ||f-g||. (If B and Y are null sets nothing is to prove; otherwise v_1 = 0 in the hypothesis gives D >= 0.) Then ||v_2|| <= e^{D/2}et, ||v_1|| <= et+||v_2|| <= 2e^{D/2}et, ||v_1||^2 >= delta(A,X)||f_X||^2, ||v_2||^2 >= delta(B,Y)||f_Y||^2, and f_X, f_Y are orthogonal:
 1 = ||f_X||^2+||f_Y||^2 <= max{1/delta(A,X),1/delta(B,Y)}(4e^D+e^D)et^2. Take the infimum. QED

## The scheme (used for T4, T6, T8)

Scale h = 1. f in L^2(G), F = f^, F_i = transform of f1_{I_i} (all intervals, ordered by position), F = sum F_i, ep^2 := int_{R minus Sigma^#}|F|^2 > 0. t as in the statement. E[u](z) = Poisson extension to both half planes, z = x+i eta; D(x,rho) disc, K_rho*u(x) := mean of E[u] over D(x,rho); K_rho >= 0, int K_rho = 1; la(rho) := 4rho/(3pi) = mean of |eta| over D(x,rho).
**S1 (local norms).** For holomorphic G put |G|_z := ( (1/2)int_{-1}^1|G(z+s)|^2ds )^{1/2}: norm of a holomorphic function with values in a Hilbert space; so log|G|_z is subharmonic, and the usual Phragmen-Lindelöf and Poisson estimates hold for it.
**S2 (threshold).** r_1 := t^{-20}, om(y) := (1+r_1^2y^2)^{-1}, nu(x)^2 := int_{R minus Sigma^#}|F(y)|^2om(x-y)dy, n := log nu. int nu^2 = pi ep^2/r_1. |n'| <= r_1, |n''| <= Cr_1^2, |n(x)-n(y)| <= 1+log(1+r_1|x-y|). Hence for rho <= Ct^2 and |z-x| <= rho: |E[n](z)-n(x)| <= e_0 := Ct^{-7}. And ||D|n| <= C_5r_1 (|D| = generator of the Poisson semigroup), i.e. E[n]+C_5r_1|eta| is subharmonic and E[n]-C_5r_1|eta| superharmonic in C. So for a finite union O of bounded open intervals with |O| <= Ct^5, x in O and the exit point X of the Cauchy process from O: |E_x[n(X)]-n(x)| <= C_5r_1u_O(x) <= C_5r_1|O|/2 <= e_0 (Phragmen-Lindelöf in D_O).
**S3 (type).** On R, log|F_i| always means the function x -> log|F_i|_x. If I_i has length <= q_0 and centre c_i, then log|e(c_i.)F_i|_z <= E[log|F_i|](z)+pi q_0|eta|. If log|F_i| <= n+u on R (u >= 0), then log|F_i|_x <= n(x)+K_rho*u(x)+pi q_0la(rho)+e_0.
**S4 (gluing).** *Let (x-2rho,x+2rho) not meet Sigma^#, 1 <= rho <= Ct^2, let u_i >= 0 on R with log|F_i| <= n+u_i, and let max_i|F_i|_x = nu(x)e^a, a >= log 16. Then there is a cut between two neighbouring intervals I_k, I_{k+1} such that, with ze = right end of I_k and d_i = dist(ze,I_i),*
  a <= log(8m')+e_0+ mean over D(x,rho) of { max_{i<=k}(E[u_i](z)-2pi d_i|eta|) for eta > 0; max_{i>k}(E[u_i](z)-2pi d_i|eta|) for eta < 0; and at least 0 },   m' = number of intervals.
 (max(.,0) is taken inside the mean.) *Proof.* L_k = sum_{i<=k}F_i. As |F_i|_x <= |L_i|_x+|L_{i-1}|_x, some |L_k|_x >= nu(x)e^a/2; and |F|_x^2 <= (1/2)int_{x-1}^{x+1}|F|^2 <= nu(x)^2, so k < m'. Let Q = e(ze .)L_k for eta > 0, Q = -e(ze .)(F-L_k) for eta < 0, Ph(z) = (1/2pi i)int_{x-2rho}^{x+2rho}e(ze s)F(s)(s-z)^{-1}ds. Q-Ph is holomorphic in D(x,2rho). |Ph|_z^2 <= (1/2)||F1_{(x-2rho,x+2rho)}||^2 <= nu(x)^2, also for the boundary values (Hardy space, translation in s). So |Q-Ph|_x >= nu(x)e^a/4. log|Q-Ph|_z is subharmonic in D(x,rho). For eta > 0, i <= k: |e(-(s-ze)z)| <= e^{-2pi d_i eta} on I_i, so log|e(ze .)F_i|_z <= E[n+u_i]-2pi d_i eta; the same for eta < 0, i > k. Hence log|Q-Ph|_z <= n(x)+e_0+log(2m')+max(..,0). Take the mean over D(x,rho). []
**S5 (decay).** The functions u used below have to be integrable. Replace F by F(y)(sin(pi ta y)/(pi ta y))^4, ta > 0: the intervals grow by 2ta on both sides, F_i = O(|y|^{-4}), while nu(x) >= c/(1+|x|). All sets Z = {x : max|F_i|_x > La nu(x)} below are then bounded. For ta -> 0 the functions converge pointwise, so |Z| <= liminf|Z_ta| (Fatou), and the bounds for |Z| hold in the limit. I do not write ta.
**S6 (end).** *Let Z be the set of the x with max_{k in J}|F_k|_x > La nu(x), La >= 1. Then for |G cap I_k| <= mu (k in J), 0 < th <= 1/2:*
  int_{u_{k in J}I_k}|f|^2 <= m c_0^{-1}exp(C_0mu|Z|/(1-th)) (4La^2/(th r_1)) ep^2.
 *Proof.* Z' := {y : |Z cap [y-1,y+1]|/2 > 1-th}, |Z'| <= |Z|/(1-th). For y not in Z' a proportion >= th of [y-1,y+1] is outside Z; so th int_{R minus Z'}|F_k|^2 <= int_{R minus Z}|F_k|_x^2dx <= La^2int nu^2. (N) for the sets G cap I_k and Z': ||F_k||^2 <= c_0^{-1}e^{C_0mu|Z'|}int_{R minus Z'}|F_k|^2. Add over k. []

## T4 — PROVED (with C_0 = the constant of (N))

h = 1, J the given index set; mu <= b without loss of generality. rho := A_1log(m+1), log La := 2pi rho+log 16, v(x) := log^+(max_i|F_i|_x/(La nu(x))) (all i), Z := {v > 0}. So log|F_i|_x <= n+log La+v on R for all i. Bad := Sigma^#+(-2rho,2rho), |Bad| <= W+4N rho.
 (i) x in Z minus Bad: S4 with u_i = log La+v, a = log La+v(x). Here E[u_i] >= 2pi|eta| in D(x,rho), d_i >= 0 for i <= k, d_i >= 1 for i > k: log La+v(x) <= log(8m)+e_0+log La+K_rho*v(x)-pi la(rho). As pi la(rho) = (4/3)rho, for A_1 large K_rho*v(x)-v(x) >= (3/4)pi la(rho).
 (ii) x in Bad, v(x) > 0: S3 gives K_rho*v(x)-v(x) >= -pi b la(rho)-e_0. (iii) v(x) = 0: K_rho*v(x)-v(x) >= 0.
 int(K_rho*v-v) = 0, so (3/4)|Z minus Bad| <= (b+e_0)|Bad| and |Z| <= (1+2b+2e_0)|Bad|.
 S6 with th = 1/(2+C_0b|Z|): C_0mu|Z|/(1-th) <= C_0mu|Z|+2, and mu e_0|Bad| <= C because W, N, b, m <= t. All of m, La, 1/r_1, 1/th are <= Ct^C. So
  D = C_0mu(1+2b)(W+A_0N log(m+1))+A_0log t. QED

## T5 — PROVED

Let I_1,..,I_m be the hulls of the h-clusters: lengths <= b(h), mutual distances >= h. Every component of Sigma_a has length >= 2a, so N a <= |Sigma_a|/2, i.e. N log(m+1)/h <= |Sigma_a|/2. T4 with G = S, Sigma^# = Sigma_a (which contains Sigma), J = the clusters of measure <= mu: for the extremal f in L^2(S), ||f|| = 1, int_{R minus Sigma}|f^|^2 = delta := delta(S,Sigma):
  int_{S_mu}|f|^2 <= e^Ddelta,  D <= Cmu(1+b(h)/h)|Sigma_a|+A_0log(2+m+N+(b(h)+h)|Sigma_a|+b(h)/h).
If this is >= 1/2, then E(S,Sigma) <= D+log 2. Otherwise f_1 = f1_{S minus S_mu} has norm^2 >= 1/2 and int_{R minus Sigma}|f_1^|^2 <= 2delta+2e^Ddelta <= 4e^Ddelta, so delta(S minus S_mu,Sigma) <= 8e^Ddelta. In both cases E(S,Sigma) <= E(S minus S_mu,Sigma)+D+log 8. QED

## T6 — PROVED (with the constants of the statement)

h = 1; index 0 = the long interval, i >= 1 the short ones; De := b_0-b; mu <= b; pi b >= C_5r_1 (S2; otherwise enlarge b to C_5r_1/pi, which changes D by <= C). rho := A_1log(m+2), log La := 2pi rho+log 16, l := n+log La, r := 20rho,
 O := Sigma^#+(-2rho,2rho), O' := O+(-r,r); |O| <= W+4N rho, |O'| <= W+44N rho.
 v := log^+(max_{i>=1}|F_i|_x/(La nu(x))), so l+v = max(l,max_{i>=1}log|F_i|).
**6.1 (extension into O).** Let V(z) be harmonic in D_O = C minus (R minus O), with boundary values l+v on R minus O and V-pi b|eta| bounded above by C+: V(z) = E_z[(l+v)(X_exit)]+pi b u_O(z). V is subharmonic in C: at x off O V(x) = l(x) or log|F_i|_x (i >= 1), and E[l]+C_5r_1|eta|, log|e(c_i.)F_i|_z are subharmonic and <= V by Phragmen-Lindelöf. Put v^- := V|_R-l; v^- = v off O, v^- >= 0. Hence for all x in R and s > 0
  (6.1) K_s*v^-(x)-v^-(x) >= -pi b la(s)-2e_0   (s <= Ct^2).
 On R: (6.2) log|F_i| <= l+v^- (i >= 1);  (6.3) log|F_0| <= l+v^-+log(m+1)+pi De u_O. [Off O: |F_0|_x <= |F|_x+sum_{i>=1}|F_i|_x, |F|_x <= nu(x); in O: Phragmen-Lindelöf in D_O with the type pi b_0.]
**6.2 (gluing).** Let v(x) > 0, x not in O'. S4 with u_i from (6.2), (6.3), a >= log La+v(x). I_0 lies on one side of the cut only; d_i >= 1 on the side eta < 0:
  v(x) <= log(8(m+1)^2)+e_0+K_rho*v^-(x)-pi la(rho)+pi De mean over D(x,rho) of 1_{one half}E[u_O].
 For z in D(x,rho), s in O: |s-z| >= (19/20)|s-x|; so E[u_O](z) = (|eta|/pi)int_O u_O(s)|s-z|^{-2}ds <= 1.11|eta|(X_O(x)-1). With e(x) := De(X_O(x)-1)/2 the last term is <= 1.11pi e(x)la(rho). For A_1 large: K_rho*v^-(x)-v^-(x) >= (3/4)pi la(rho) if e(x) <= 1/8.
**6.3 (measure).** Let O'' := O' u {x off O : e(x) > 1/8}. The permitted inequality with s = 1/8: |O|+|{x off O : e > 1/8}| <= (1+8De)^{1/2}|O|. So |O''| <= (1+8b_0)^{1/2}(W+44N rho). v^- is integrable (S5), int(K_rho*v^--v^-) = 0; the integrand is >= (3/4)pi la(rho) on {v > 0} minus O'', >= 0 where v^- = 0, >= -pi b la(rho)-2e_0 on O''. So for Z := {v > 0}: |Z| <= (1+(4/3)b+Ce_0)|O''| <= (1+4b)(1+8b_0)^{1/2}(W+44N rho)+Ce_0t^3.
 S6 with this Z and th = 1/(2+C_0b|Z|) as in T4: D = C_0mu(1+4b)(1+8b_0)^{1/2}(W+A_0N log t)+A_0log t. QED

## T8 — PROVED

h = 1, B := 1+b, B_0 := 1+b_0, De := b_0-b, H := min(h_L,B_0) (1 <= H, 1+b_0/H <= 2(1+b_0/h_L)), M := q+m, mu <= b, pi b >= C_5r_1 as in T6. LL = indices of the long, SS = of the short intervals. Constants in this order: A_1, A_2, A_3, A_4 (absolute, large):
 rho := A_1log t,  s := rho/H <= rho,  C' := A_2B log t,  rho_2 := A_3B log t,  log La := A_4B log t (>= 4pi rho_2+100log t),  l := n+log La.
On R: w := log^+(max_{SS}|F_i|_x/(La nu)), m_L := log^+(max_{LL}|F_i|_x/(La nu)), be := max(m_L,w). Bad := Sigma^#+(-2rho_2,2rho_2), |Bad| <= W+4N rho_2. Off Bad |F|_x <= nu(x). S4 is also used with the mean over a smaller disc D(x,s), s <= rho (same proof: Q-Ph is holomorphic in D(x,2rho)).
**8.1 (kernels).** (k1) E[l+w]+pi b|eta| is subharmonic (as in 6.1), so K_s*w <= K_rho*w+pi b la(rho)+Ce_0 for s <= rho, and w <= K_rho*w+pi b la(rho)+Ce_0. (k2) K_s <= C P_s, and P_eta(x'-y) >= (eta/3s)P_s(x-y) for |x'-x| <= s, 0 < eta <= s. (k3) K_rho(y) <= C la(rho)/y^2 for all y != 0 [K_rho <= 2/(pi rho), and K_rho(y) <= 4la(rho)/(pi y^2) for |y| >= 2rho].
**8.2 (Step 1).** P := {x off Bad : m_L(x) > K_rho*w(x)+C'}. *Claim: |P| <= (1+2b_0/H)|Bad|.*
 *A function without loss.* Cuts k = 1..M-1 of all intervals: L_k = sum_{i<=k}F_i, R_k = F-L_k. al := log^+(max_k|L_k|_x/(La nu)) off Bad, al := log^+(max_kmax(|L_k|_x,|R_k|_x)/(La nu)) on Bad. On R |F_i|_x <= 2La nu e^{al}, so be <= al+log 2; and al <= log M+be.
 (a) *x off Bad, al(x) > 0: K_s*al(x) >= al(x).* Let al(x) = log(|L_k|_x/(La nu(x))), ze the right end of the k-th interval, Q, Ph as in S4. For eta > 0 L_k has its spectrum left of ze: log|e(ze .)L_k|_z <= E[l+al](z), without any loss. For eta < 0 R_k has its spectrum at distance >= 1 right of ze, and |R_k| <= La nu e^{al}(1+1/La) on R (on Bad by definition, off Bad because |R_k| <= |F|+|L_k|): log|e(ze .)R_k|_z <= E[l+al](z)+1/La-2pi|eta|. With |Ph|_z <= nu(x) and E[al] >= 0: al(x) <= K_s*al(x)-pi la(s)+C e^{2pi rho}/La+Ce_0. As la(s) >= c/t, the errors are smaller than pi la(s).
 (b) *x in Bad, al(x) > 0: K_s*al(x) >= al(x)-pi b_0la(s)-log(4M).* al(x) <= log M+log|F_i|_x-l(x) for some i; use the type pi b_0 of F_i and |F_i| <= 2La nu e^{al} on R.
 (c) *x in P: K_s*al(x)-al(x) >= (1/2)pi H la(s).* By (k1), for A_2 >> A_1, w(x) < m_L(x)-C'/2; so al(x) <= m_L(x)+log M. The long parts: F_L = sum_{LL}F_i = F-sum_{SS}F_i has |F_L|_x <= (M+1)La nu e^{w(x)}, much smaller than La nu e^{m_L(x)} = max_{LL}|F_i|_x. So q >= 2 (for q <= 1 P is empty), and there is a cut between two consecutive long intervals such that the sum of the long parts left of it is >= (1/2)La nu e^{m_L(x)} in norm. Let ze be the right end of the long interval left of this cut, L the sum of ALL parts left of ze (this interval included): |L|_x >= (1/4)La nu e^{m_L(x)}. S4 with this L and the disc D(x,s): long parts right of ze have distance >= H, all others distance >= 0. With log|F_i| <= l+m_L (long), l+w (short):
   m_L(x) <= log(32M)+Ce_0+mean over D(x,s) of max{E[m_L]-2pi H|eta|1_{eta<0}, E[w]} <= log(32M)+Ce_0+K_s*be(x)-Y,
   Y := mean over D(x,s) of 1_{eta<0}min{2pi H|eta|, E[ps]},  ps := be-w >= 0.
  Since Y >= 0: K_s*ps(x) = K_s*be(x)-K_s*w(x) >= m_L(x)-K_rho*w(x)-pi b la(rho)-C log t >= C'/2. By (k2) P_sps(x) >= cC' and E[ps](z) >= c'C'|eta|/s in D(x,s), and c'C'/s = c'(A_2/A_1)BH >= 2pi H for A_2 >= CA_1. So Y = pi H la(s) = (4/3)A_1log t. With be <= al+log 2 and al(x) <= m_L(x)+log M: K_s*al(x)-al(x) >= pi H la(s)-log(64M^2)-Ce_0 >= (1/2)pi H la(s).
 al is integrable (S5), int(K_s*al-al) = 0. By (a), (b), (c): (1/2)pi H la(s)|P| <= (pi b_0la(s)+log(4M))|Bad|, and log(4M) <= (1/2)pi H la(s). []

**8.3 (Step 2, set-up).** w^ := K_rho*w. m_L and w^ are continuous, w^ >= 0, m_L has compact support (S5). Choose a finite union O of bounded open intervals with Bad u {m_L >= w^+2C'} in O, |O| <= |Bad|+|P| <= (2+2b_0/H)|Bad| (cover the compact set {m_L >= w^+2C'} minus Bad inside the set where m_L > w^+C'). So m_L <= w^+2C' off O. Let u = u_O and
  w~ := w^ off O,  w~(x) := E_x[w^(X_exit of O)]+pi b u(x) for x in O.
 (1) *w^ <= w~+Ce_0 on R, K_s*w~ >= w~-pi b la(s)-Ce_0 on R (s <= Ct^2).* Let W^ := K_rho*(l+w); E[W^]+pi b|eta| is a mean of real translates of E[l+w]+pi b|eta|, so subharmonic. The function V with the boundary values W^ off O, harmonic in D_O, of growth pi b|eta|, is >= it and is subharmonic in C (as in 6.1). V|_R differs from l+w~ by at most Ce_0 (S2).
 (2) *On R: log|F_i| <= l+w~+C' (short);  log|F_i| <= l+w~+3C'+pi De u (long).* Short: w <= w^+pi b la(rho)+Ce_0 (k1) and (1). Long: off O by m_L <= w^+2C'; in O by Phragmen-Lindelöf in D_O with the type pi b_0 = pi b+pi De.
**8.4 (Step 2, gluing).** *Let w(y) > 0, y not in Bad. Then w(y) <= K_{rho_2}*w~(y)-g(y), g(y) := (7/8)pi la(rho_2)-pi De K_{rho_2}*u(y).* S4 with rho_2 and (2): on the side eta < 0 all distances are >= 1, long intervals may lie on both sides; log La >= 2pi rho_2. So w(y) <= 3C'+C log t+K_{rho_2}*w~(y)-pi la(rho_2)+pi De K_{rho_2}*u(y), and 3C'+C log t <= pi la(rho_2)/8 for A_3 >> A_2.
 For every y in R with w(y) > 0 also w(y) <= w~(y)+C' <= K_{rho_2}*w~(y)+2pi b la(rho_2) +C' <= K_{rho_2}*w~(y)+3pi B la(rho_2); if w(y) = 0, then w(y) <= K_{rho_2}*w~(y). So with
  g^#(y) := max{g(y),-3pi B la(rho_2)} if w(y) > 0, y off Bad;  := -3pi B la(rho_2) on Bad;  := 0 otherwise:   w <= K_{rho_2}*w~-g^# on R.
**8.5 (Step 2, measure).** For x off O: w~(x) = K_rho*w(x) <= K_rho*K_{rho_2}*w~(x)-K_rho*g^#(x). For x in O, by (1) twice: w~(x) <= K_rho*K_{rho_2}*w~(x)+2pi B la(rho_2). w~ is integrable (w^ = O(x^{-2})), so the integral of K_rho*K_{rho_2}*w~-w~ over R is 0:
  0 >= int_{R minus O}K_rho*g^# - 2pi B la(rho_2)|O| >= int_R g^# - pi la(rho_2)|O|-2pi B la(rho_2)|O|,
 because g^# <= pi la(rho_2) and int K_rho = 1. Let Z := {w > 0}. Divide by pi la(rho_2):
  (7/8)|Z minus Bad| <= 3B|O|+3B|Bad|+ int_R min{De K_{rho_2}*u(y)/la(rho_2), 4B}dy.
 *The loss.* On O the last integrand is <= 4B. Off O, by (k3), K_{rho_2}*u(y)/la(rho_2) <= C int_O u(s)(y-s)^{-2}ds = C pi(X_O(y)-1), **for every y off O, however close to O**. So the permitted inequality with s = B gives int_{R minus O} <= C int_{R minus O}min{De(X_O-1)/2,B}dy <= C(B(B+De))^{1/2}|O|. As B <= (BB_0)^{1/2}, B+De <= 2B_0:
  |Z| <= C(BB_0)^{1/2}|O| <= C(BB_0)^{1/2}(1+b_0/h_L)(W+N B log t).
**8.6 (end).** S6 with this Z, J in SS, th = 1/(2+C_0b|Z|): int_{u_J I_k}|f|^2 <= e^Dep^2 with D <= C_0mu|Z|+2+log(4mLa^2/(c_0th r_1)) <= Cmu(1+b_0/h_L)((1+b)(1+b_0))^{1/2}(W+N(1+b)log t)+C(1+b)log t. This is the claim for h = 1. (M = 1: T4. q <= 1: P is empty and H = B_0, the proof is the same.) QED
*Remark.* For q = 1 the choice O = Bad with radius C log t suffices (T6), so N(1+b/h)log t/h can then be replaced by N log t/h, at the price of (1+b/h) in place of (1+b/h)^{1/2}.

## T2 — PROVED

delta := delta(S,Sigma) = e^{-E}; f in PW_Sigma extremal, ||f|| = 1, g = f1_S, ||f-g||^2 = delta; f = f_X+f_Y, g = g_A+g_B, v_1 = f_X-g_A, v_2 = f_Y-g_B, f-g = v_1+v_2. As X, Y and A, B are disjoint, <v_1,v_2> = -<f_X,g_B>-<g_A,f_Y>.
**Cross terms.** *||F1_B||^2 <= 2pi n_X(1+l r)(beta/l)||F||^2 for F in PW_X; ||G^1_Y||^2 <= 2pi n_A(1+l r)(upsilon/r)||G||^2 for G in L^2(A).* (l = length of the w.) Proof. Let F have its spectrum in one interval u; after a modulation it is centred at 0, so ||F'|| <= pi r||F||. For x in w: |F(x)|^2 <= mean over w of |F|^2+2int_w|FF'|. Hence sum_w max_w|F|^2 <= (1/l+2pi r)||F||^2, and int_B|F|^2 <= beta sum_w max_w|F|^2 <= 2pi(1+l r)(beta/l)||F||^2. For n_X intervals u use |sum F_u|^2 <= n_X sum|F_u|^2. The second inequality is the first one with exchanged roles of x and xi (l and r, beta and upsilon exchanged). []
So with ka^2 := 2pi(1+l r)max{n_A upsilon/r, n_X beta/l} <= (2pi/8)delta^2 < 0.79delta^2 (hypothesis),
 |<v_1,v_2>| <= ka(||f_X|| ||g_B||+||g_A|| ||f_Y||) <= ka(||f_X||^2+||f_Y||^2)^{1/2}(||g_A||^2+||g_B||^2)^{1/2} <= ka <= 0.89delta.
delta = ||v_1+v_2||^2 >= ||v_1||^2+||v_2||^2-2ka >= min{delta(A,X),delta(B,Y)}(||f_X||^2+||f_Y||^2)-1.78delta. So min{delta(A,X),delta(B,Y)} <= 2.78delta, E(S,Sigma) <= max{E(A,X),E(B,Y)}+log 2.78. QED

## Summary, checks, and what was not checked

- All six theorems are proved at level 1, in the form of the file. Slightly better constants: T1 with log 5, T2 with log 2.78. C_0 in T4 and T6 is the constant of (N).
- Main ideas. T4: (N) is applied to the sets G cap I_k themselves and to the set Z where one part is large; so no enlargement of G is allowed, and the pointwise values are replaced by local L^2 norms (functions with values in a Hilbert space) and a slowly varying threshold nu. T6: off Sigma^# the long part is at most the sum of the short ones; on Sigma^# it exceeds their harmonic extension by at most pi De u_O. T8: the set P where long parts dominate has measure <= (1+2b_0/h_L)|Bad|: there two long intervals must compensate each other, which gives a gain h_L in discs of radius log t/h_L; elsewhere the partial sums L_k give an inequality without any constant loss, so that the small radius is allowed. Then the short parts as in T6 with O = Bad u P. O may consist of many tiny pieces: the averaged loss is bounded by C(X_O-1) at every point off O.
- Quoted, not proved again: (N), the inequality for X_O (both permitted), u_O = |eta|+E[u_O], Phragmen-Lindelof and Poisson estimates for log-norms of holomorphic functions with values in a Hilbert space.
- No numerical test was made for these theorems.
- Points for a second reader: S2 and S5 (threshold nu and integrability), S4, in T8 the cases (a) and (c) of 8.2, the order of the constants A_1, A_2, A_3, A_4, and 8.5.
- Not done: no formal verification, no comparison with the constructor's texts (not opened).

Finished: 30 December 2026, 18:34 Pacific.
