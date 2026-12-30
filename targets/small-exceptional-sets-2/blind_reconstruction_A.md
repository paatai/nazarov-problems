Curated by Paata Ivanisvili

# Blind reconstruction: N234, Theorem P and Corollary P (power rate for small exceptional sets in Turán's lemma)

Role: blind reconstructor. Input: EX/blind_inputs/n234_P_blind_statements.md (md5 353e961decf115d81a2d370342bd1a4d, checked).
Used as known: the statements (N), (H), (B), (R) of the input file; the paper paper/small-exceptional-sets/main.pdf (weaker bound), paper/zygmund-exponent-one.
Not opened: n234_P_audit*, targets/small-exceptional-sets*, problems/N234-*.

## Status
**Verdict (level 2): Theorem P PROVED, Corollary P PROVED** (complete proofs in the part "LEVEL 2" below; all lemmas of the level 2 file proved).
Level 1: NOT DONE (the level 1 part contains only partial ideas and the level 2 request, no proof).

## Log

### 09:53 PST – plan, and what is clear so far (nothing of Theorem P is proved yet)
Read: input file, rules, paper small-exceptional-sets (main.pdf).
**Where the logarithm comes from.** In the paper P is filtered around a centre at scales w_j = KnQ^j; levels lambda_j; steps j with
mu - lambda_j <= Gamma M_j are critical. For a good level mu in [beta n/2, beta n) there are at most N = C log(1/beta)/beta critical steps,
all other steps are harmless (level sets are passed on without loss of measure). In every critical step the level set may shrink by the factor
theta = beta^C, so the total loss is theta^N = exp(-C log^2(1/beta)/beta). This is the only source of the logarithm.
**What must be changed.** The total loss of measure over all critical steps must be beta^C, not beta^{CN}. Allowed: additive losses
beta^{-C} log(en) in the exponent (n >= C beta^{-8}), and losses of the level of size kappa M_j per critical step.
**Facts that I want to use.**
 (a) consecutive critical steps can be treated at once with (R): scales in [w,|J|], Y = log(|J|/w) <= beta^{-C}, cost C(1+mvY)Y + C log(em).
 (b) critical steps are at most N in number; so blocks of critical steps (gaps <= beta^{-C}) contain at most beta^{-C'} scales in total.
 (c) between two blocks there are only harmless steps: there P_{j'}-P_j is <= e^{mu-g/2} everywhere on I, so these frequencies can be removed.
**Plan A.** Fine to coarse, exceptional set of the j-th sum defined by density of the ORIGINAL set E at scales >= 1/w_j (maximal function,
total measure <= C|E|/theta), cost of a critical step linear in the local density v_j(t), and summation of the v_j(t) over the critical steps.
**Plan B.** Remove the harmless scales and squeeze the frequency gaps, so that only beta^{-C} scales remain; then apply (R) once with Y = beta^{-C}.
**Next step.** Read how (R)/(B) are used in paper/zygmund-exponent-one (allowed), decide between A and B.

### 10:12 PST – the plan that I now follow (Plan C; solved in the model with separated scales, technical version still to be written)
Do NOT work with one centre. Work with P itself at a *typical point* x and follow u(L) = log of the (weighted) L^2 mean of |P| over [x-L,x+L] from L ~ 1/(Kn) down to L = 0
(there |P(x)| <= 1). Gaps g_1,...,g_{n-1} between neighbouring frequencies; number of *mergers* in a block of scales [L',L]:
  Ch(L',L) = sum_i ( min(1,L g_i) - min(1,L' g_i) ).   **Key point: the sum over all blocks is <= n-1, there is no log n.** (Counting frequencies instead of mergers gives n log n.)
x typical: (T1) density of E in [x-L,x+L] <= theta = beta^C for all L; (T2') the loss of a group S of frequencies between two scales is <= ell r_S, ell = C log(1/beta), up to
exceptions with total sum <= beta^4 n (Nazarov's theorem (N) + averaging over x; no union bound, so no log n).
(i) Blocks with <= m = beta^{-2} mergers: P = P1 + P2, P1 = groups that are involved in mergers (<= beta^{-C} terms), P2 = all other groups (constant modulus on the block).
  If P2 carries a part e^{-ell^18} of the L^2 mean, it survives: loss <= ell^18. If not, P1 is a beta^{-C}-term sum that is small off a set of density theta: contradiction to (B)
  (or to an elementary L^2 argument). Loss per block <= C ell^18, number of blocks <= 2n/m, total << beta n.
(ii) One scale (ratio Q = beta^{-C}) with Ch >= m/2: if the loss is D >= kappa Ch + C ell, then by (T2') at most 2 ell/kappa groups are relevant, each has type <= beta^{-C} D/L,
  so P is on tiny cells a sum with << kappa D terms, (N) gives smallness on all typical cells, and the mean value inequality for log|p_S| (type <= beta^{-C}D/L) gives smallness
  everywhere: contradiction. Loss <= kappa Ch.
Total: u(L_0) <= beta n for all typical x, i.e. off a set of measure beta^C; the passage from the scale 1/(Kn) to I is as in the paper (Section 7).
**To do:** growth conditions between scales, almost orthogonality with weights, (T2') for non separated groups.

### 10:15 PST – technical set-up fixed (still to be proved in detail)
Norms: ||f||_{x,L}^2 = int |f(x+Ls)|^2 eta(s) ds, eta >= 0 a probability density with eta^ supported in [-1,1] and eta(s) <= C exp(-c|s|^{1/2}).
**Exact orthogonality:** if the frequencies are split into groups S separated by gaps >= 1/L, then ||P||_{x,L}^2 = sum_S ||p_S||_{x,L}^2.
Scales L_j = L_0 Q^{-j}, L_0 = 1/(Kn). P(L) = partition of the spectrum at the gaps >= 1/L. For S in P(L_{j+1}): rho_{S,j} = sum over the gaps g in S of min(1, L_j g); diam(S) L_j <= Q rho_{S,j}.
Loss of a group: lam_{S,j}(x) = log ( ||p_S||_{x,L_j} / ||p_S||_{x,L_{j+1}} ). **Activity** Act_j(x) = sum_S ( rho_{S,j} + lam_{S,j}^+(x) ).
**Lemma T' (to prove):** the mean over x of sum_j Act_j(x) is <= C_Q n. (No union bound; zero counting.)
Block lemma (i): a block of steps with total activity <= m loses at most a constant factor of ||P||_{x,L} (no (B) needed: |P1|^2 <= 2m sum |p_S|^2, and E has density <= theta << (Qm)^{-4}).
One-step lemma (ii): D_j <= kappa Act_j + C ell (at most 2/kappa relevant groups, since every relevant group has lam >= D/2; then (N) on tiny cells and the mean value inequality).
Total loss <= kappa C_Q n + C ell C_Q n/m <= beta n. So neither (B) nor (R) seems to be needed.

### 10:18 PST – refined structure (bookkeeping settled)
M_j = 1 + Ch_j (Ch_j = sum_S rho_{S,j}, number of mergers at step j; sum_j Ch_j <= C_Q n). Kernel at step j: eta_{M_j}, Fourier support in [-1,1], tail exp(-(M_j|s|/H)^{1/2}).
**Lemma T (typical points), to be proved:** E_x sum_{j,S} ( lam_{S,j} - A(1+rho_{S,j}) )^+ <= beta^5 n and E_x sum_{j,S} lam_{S,j}^+ <= C_Q n. (E_x = mean over x in I.)
u_j = log ||P||_{x,j}; monotone envelope \hat u_j = max_{j'>=j} u_{j'}; \hat D_j = \hat u_j - \hat u_{j+1}. Steps/blocks whose growth condition
\hat u_{j-i} - \hat u_j <= 4*2^i \hat D fails carry at most half of the total loss. Excess steps carry <= 8 beta^5 n. Steps with D <= kappa M_j carry <= kappa C_Q n.
Remaining single steps with D >= 16A: at most 4A/kappa relevant groups -> contradiction (one-step lemma ii). Remaining blocks (activity <= m) lose <= C_* each, number <= 2 C_Q n/m.
Order of constants: Q, kappa, H, A, C_*, m, then theta (density of E at x), then x(beta) = theta * beta^C.

### 10:27 PST – tested the technical version; what changes
L^2 norms with band-limited weights are not good at one scale with many mergers (their tails exp(-|s|^{1/2}) see peaks at distance D^2 r, the loss is "delayed"). Change:
use sup norms u(r) = log sup_{[x-r,x+r]} |P| (monotone in r, no tails), scales r_j = r_0 Q^{-j}, loss D_j = u(r_j) - u(r_{j+1}), growth condition u(r_{j-i}) - u(r_j) <= 4*2^i D_j
(steps that violate it carry at most half of the total loss: sum_i i 2^{-i}/4 = 1/2).
At such a step use *windows* of frequency length W/r_j, W = C_beta D_j (then P^omega can be extracted on [x-r_{j+1},x+r_{j+1}] with error e^{u(r_j)-2D_j}).
**Pigeonhole that replaces orthogonality:** count gaps g <= C_2/r_j with C_2 >> C_beta: Ch_j = sum_{g <= C_2/r_j} min(1, r_j g), sum_j Ch_j <= C log(C_2) n. If D_j >= kappa Ch_j and more than K windows
are relevant (sup >= e^{u(r_j)-D_j/2}), then one of them has <= Ch_j/K + C_beta D_j/C_2 << D_j effective terms, but loses >= D_j/3 : atypical for x by (N).
If at most K windows are relevant: contradiction with |P| <= 1 off E (tiny cells + (N), then mean value inequality).
**Open technical point:** the sum of the atypical losses over all steps (no union bound allowed when D_j << log n). Idea: only gaps in [eps_1/r_j, C_2/r_j] and atypical tight clusters can cause a loss.

### 10:38 PST – status of the technical point; model case is complete
**Model case (independent scales), complete proof idea:** P = F(x_1,...,x_J), x_j independent on compact groups, mu_j = number of mergers at scale j, sum mu_j <= n-1.
u_j = log ( sum_S |p_S(x_1..x_j)|^2 )^{1/2}, S = clusters at scale j. If the loss at step j is D >= kappa mu_j + C_K: either <= K clusters are relevant (>= e^{u-D/2}) and the smallness of P
off E contradicts it, or one relevant cluster S* has mu_{S*} <= mu_j/K mergers but loses D/2; by (N) this has conditional probability <= exp(-cD/mu_{S*}) given x_1..x_{j-1},
and the sum of these exceptional losses has mean <= kappa n exp(-c kappa K). Blocks with sum mu_j <= m lose O(C_K). Total <= beta n.
**General case, open point (precise).** For non separated gaps a relevant window of frequency length C_beta D/r_j may have few gaps of size ~1/r_j but many smaller gaps closed at earlier steps.
Its coefficients are then only eps-slowly varying, (N) cannot be applied with "one term per tight cluster" if the number of clusters exceeds log(1/eps),
and with the exact number of terms the count gives n log n again (binary tree of clusters). Two ways that may work: windows of variable length (length C_beta M/r with at most M gaps, so that
the loss is bounded by the type), or a three-circles argument (for one fixed function the losses per step decrease).

### 10:45 PST – LEVEL 2 REQUEST (stuck > 40 min at the main point; no proof of Theorem P yet)
**Exact point where I am stuck.** In the proof of the weaker bound (paper small-exceptional-sets) the log comes from theta^{N+1}, theta = beta^C, N = C beta^{-1} log(1/beta).
(1) I cannot bound the number of critical steps by O(1): every active step occupies an interval of levels mu of length >= C_0 z_j + (margin) (the price of (N) for P_{j+1}-P_j),
    sum z_j ~ n, and mu runs through an interval of length beta n; so ~1/beta critical steps for every choice of mu (blocks of steps do not change sum z_j).
(2) I cannot make the loss of measure in a critical step small: the peak argument (Lemma 4.1) loses the ratio type(P_{j+1})/(filter scale) = beta^{-C}.
    Replacing (N) by (B) for P_{j+1}-P_j gives the price C(z_j v+1) log^17(e z_j), which contains log n when z_j is large.
(3) My own route (typical point x, u(r) = log sup_{[x-r,x+r]}|f|, count of mergers of gaps, sum <= n) works in a model with separated scales,
    but in general a relevant frequency window contains many small gaps closed at earlier scales (binary tree of clusters gives n log n again).
**Request (statements only).** (a) The lemma that replaces Lemma 4.1 (or the bound N), i.e. where (B) or (R) is used: which function, which interval J, which exceptional set,
which m and v. (b) The lemma that bounds the total loss over all critical steps (or the new definition of critical steps / of the levels). (c) The order of the parameters in beta.

# LEVEL 2 (statements of n234_P_blind_statements_level2.md, md5 51baab04847d6689ab7e8dbe4816f746)
Every statement of the level 2 file was checked by deriving it; the complete proofs follow section by section, in the order 0 (constants, facts),
1 (framework, level lemma), 2 (Lemmas A, B), 3 (Lemmas 1-5), 4 (Lemma 6), 5 (Proposition 7, Lemma 8, end, Corollary P).

## 0. Constants and facts
A = constant of (N); C_0 = log(2A), C_1 = log(32A), C_2 = C_1+4; L = 1/β ≥ 2, l_0 = log(eL) = log(e/β).
r = β²/1152, σ_0 = β/(32C_2), κ = σ_0/8, H = 2^21 κ^-2, C_4 = max{4C_0, 8 log(8/σ_0)}, N_0 = 16C_2C_4/β, D = 240C_1(1+C_4)/β,
eps = 1/(8(N_0+2)), m_0 = 500C_0D/σ_0. Then with absolute constants C, c > 0:
(S) σ_0, κ = c/L; H ≤ CL²; c l_0 ≤ C_4 ≤ C l_0; N_0, D ≤ CLl_0, D ≥ C_4 ≥ 1; log(A/eps) ≤ C l_0; m_0 ≤ CL²l_0.
Q = a large absolute constant, fixed after all constants C of the proof; every use of "Q large" is one of finitely many conditions that hold for all L ≥ 2 once Q ≥ Q_0.
q ∈ [QL⁴l_0³, 2QL⁴l_0³] integer, K = e^{2q}; Y_0 = Q²L⁵l_0³, n_0 = C_4Y_0/σ_0 (≤ CQ²L⁶l_0⁴), Y_1 = QL, M' = Q³L⁷l_0⁵,
v_1 = Q^-3 L^-14 l_0^-9, ρ = v_1/Q, v_2 = 1/(QM'), x(β) = Q^-9 L^-21 l_0^-14. So v_2ρ/8 = Q^-8 L^-21 l_0^-14/8 > x(β), and x(β) ≤ ρ.
n(β) = C(Q)L⁸ with C(Q) so large that n ≥ n(β) implies n > 2eDn_0, C_2n ≥ M', βn ≥ 8(Y_1+1), 0.1βn ≥ C(q + log(en)), log(180n³) ≤ βn. (Possible: Dn_0 ≤ CQ²L⁷l_0⁵, M' ≤ Q³L⁷l_0⁵, Lq ≤ CQL⁵l_0³.)
Facts from the paper small-exceptional-sets (allowed):
(F1) [Lemma 2.3] F ≢ 0 a finite sum with frequencies in [-W,W], s ∈ ℝ, R > 0: log|F(s)| ≤ WR/2 + ∫k_R(v) log|F(s+v)|dv with k_R ≥ 0, ∫k_R = 1, k_R ≤ 1/R,
  k_R(v) ≤ R/v² for |v| ≥ 2R; and log|F(x+iy)| ≤ W|y| + ∫Π_|y|(v-x) log|F(v)|dv for y ≠ 0 (Poisson kernel Π).
(F2) [Lemma 2.6] m finite measure, α > 0: if every point of a measurable set Y lies in an open interval I with m(I) ≥ α|I|, then |Y| ≤ (2/α)m(ℝ).
(F3) [Section 2.3] for real M ≥ 1: b_M is the characteristic function of an absolutely continuous law on [-1/4,1/4], |b_M| ≤ 1, M → b_M is continuous (sup norm),
  |b_M(v)| ≤ exp{κM/16 - (M|v|/H)^{1/2}} (the paper has H = 2^18 κ^-2; a larger H only weakens the bound).
(N) and (B) hold for E*_m by a limit argument (elements of E*_m are locally uniform limits of m-term sums). Consequence of (N):
(N') p ∈ E*_m, J an interval, 0 < ε ≤ 1: |p| ≥ (1/2)(ε/A)^{m-1} sup_J|p| on J outside a set of measure < ε|J|.
  (If {|p| < λ} with λ = (1/2)(ε/A)^{m-1}sup_J|p| had measure ≥ ε|J|, then (N) gives sup_J|p| ≤ (A/ε)^{m-1}λ = sup_J|p|/2, so p = 0 and the claim is trivial.)

## 1. Framework and level lemma
Fix β, n ≥ n(β), an n-term sum f and G with sup_{I∖G}|f| = 1, |G| ≤ x(β) (≤ 1/4). By (N) |f(t)| ≤ (4A(1+|t|))^n on ℝ (formula (2.1) of the paper). Fix a centre; after
multiplication of f by a unimodular exponential it is 0. w_j = Kne^{qj} (j ≥ 0), J with |ω| ≤ w_J for all frequencies, Ω = [2r,1-2r].
**Construction** (paper, Section 3, with ratio e^q instead of Q). Φ_ϖ = Fejér kernel, φ = (ϖ_1Φ_{ϖ_1} - (5/2)Φ_{5/2})/(ϖ_1-5/2), ϖ_1 = e^q - 1/2: φ^ = 1 on [-5/2,5/2], φ^ = 0 for |ω| ≥ e^q-1/2,
0 ≤ φ^ ≤ 1, ‖φ‖_1 ≤ (e^q+2)/(e^q-3) ≤ e^{κ/16} ≤ 2. ν_{j,M}(τ) = w_jφ(w_jτ)b_n(w_jτ)b_M(w_jτ), M ≥ 1. The multiplier ν^_{j,M}(ω) is an average of φ^ over [ω/w_j - 1/2, ω/w_j + 1/2], so it lies in
[0,1], is 1 for |ω| ≤ 2w_j and 0 for |ω| ≥ w_{j+1}; |ν_{j,M}(τ)| ≤ w_j|φ(w_jτ)|exp{κM/16-(Mw_j|τ|/H)^{1/2}}, ‖ν_{j,M}‖_1 ≤ 2. Moreover
(1.1) |b_n(wτ)|(16A(2+|τ|))^n ≤ (κ/32)^n for w ≥ Kn, |τ| ≥ r, since K = e^{2q} ≥ (H/2r)(C_1+2+log(32/κ))² (proof of (3.4) in the paper).
From fine to coarse: P_J = f, λ_J = 0. Given P_{j+1}, λ_{j+1}, let z_j = #{ω : 2w_j < |ω| < w_{j+2}}. If z_j = 0: P_j = P_{j+1}, λ_j = λ_{j+1}. If z_j ≥ 1 ("j active"): M_j ≥ z_j is chosen as in the paper
(continuity in M of L(log|P_{j+1}∗ν_{j,M}|), where L(u) = inf{λ : |{t∈Ω: u(t)>λ}| ≤ ρ}), P_j = P_{j+1}∗ν_{j,M_j} = f∗ν_{j,M_j}, λ_j = max{λ_{j+1}, L(log|P_j|)}. Then M_j = max{z_j, λ_j-λ_{j+1}}.
Put u_j = log|P_j| and, for active j, Θ_j = λ_j + C_0z_j. The proof of Lemma 3.1 of the paper uses only the properties above, |G| ≤ ρ and 4r+2ρ ≤ 1/2; it gives:
(P1) the coefficients of P_j are those of f for |ω| ≤ 2w_j and 0 for |ω| ≥ w_{j+1} (for j = J: all of f). If i is active and i < j, then P_i = P_j∗ν_i, because the multiplier of P_j is 1 on the support of ν^_i.
(P2) |P_j(t)| ≤ (16A(1+|t|))^n on ℝ; u_j ≤ C_1n on [0,1]; for t∈[0,1], τ∈ℝ: u_j(t+τ) ≤ C_1n + n log(1+|τ|).
(P3) for i ≥ j: |{t∈Ω : u_i(t) > λ_j}| ≤ ρ; 0 = λ_J ≤ ... ≤ λ_0 ≤ C_1n; Σz_j ≤ 2n; for active j: 1 ≤ M_j = max(z_j, λ_j-λ_{j+1}); ΣM_j ≤ 2n+λ_0 ≤ C_2n. If λ_j > μ ≥ λ_{j+1}, then |{t∈Ω: u_j(t) > μ}| > ρ.
(P4) |P_{j+1}-P_j| ≤ e^{Θ_j} on [0,1] for active j (on Ω off a set of measure ≤ 2ρ the difference is ≤ 2e^{λ_j}; it has z_j terms; (N) on [0,1]); for inactive j it is 0.
**Level lemma.** Let λ_0 ≥ βn. For μ∈[βn/2,βn) let j_* = max{j: λ_j > μ} (so 0 ≤ j_* < J, λ_{j_*+1} ≤ μ < λ_{j_*}, j_* is active), y_b = μ-λ_b (≥ 0, nondecreasing for b > j_*),
S_b = Σ_{j_*≤i<b, i active} M_i. b∈[j_*,J) active is *critical* if b = j_* or y_b ≤ C_4M_b. There is μ with
(i) y_b ≥ σ_0S_b for j_* < b ≤ J; (ii) at most 1+N_0 critical indices; (iii) for critical b: Θ_{b-i} ≤ μ+(D/2)M_be^i for 0 ≤ i ≤ b with b-i active, and n ≤ DM_be^b.
And |{t∈Ω: u_{j_*}(t) > μ}| > ρ by (P3).
*Proof.* (i) Let m have the mass M_i at λ_{i+1} for active i; m(ℝ) ≤ C_2n. If j_* ≤ i < b, then λ_b ≤ λ_{i+1} ≤ μ, so S_b ≤ m([λ_b,μ]). If (i) fails, then m([λ_b,μ]) > (μ-λ_b)/σ_0, and μ lies in an open interval
I with m(I) ≥ |I|/σ_0; by (F2) such μ have measure ≤ 2σ_0C_2n = βn/16. (ii) For fixed active b, the μ with b > j_*(μ), y_b ≤ C_4M_b lie in [λ_b,λ_b+C_4M_b]. So the integral over μ of the number of critical
b > j_* is ≤ C_4C_2n, and it exceeds N_0 only on a set of measure ≤ C_4C_2n/N_0 = βn/16. (iii) If b is critical for μ, then μ∈X_b = [λ_{b+1},λ_b+C_4M_b], |X_b| ≤ (1+C_4)M_b (for b = j_* use λ_{j_*+1} ≤ μ < λ_{j_*}).
Call an active b poor if M_b < (2e^{-i}/D)(λ_{b-i}-λ_{b+1}+C_0z_{b-i}) for some 0 ≤ i ≤ b, or M_b < e^{-b}n/D. For fixed i, Σ_b(λ_{b-i}-λ_{b+1}) ≤ (i+1)C_1n (each difference λ_k-λ_{k+1} occurs ≤ i+1 times). Hence
Σ_{b poor}M_b ≤ (n/D)[2Σ_ie^{-i}((i+1)C_1+2C_0) + Σ_be^{-b}] ≤ (n/D)[5.01C_1+6.33C_0+1.59] ≤ 13C_1n/D. So the μ in X_b for some poor b have measure ≤ (1+C_4)13C_1n/D = 13βn/240 < βn/16. For the other μ every critical b
is not poor, and since μ ≥ λ_{b+1}: Θ_{b-i}-μ ≤ λ_{b-i}-λ_{b+1}+C_0z_{b-i} ≤ (D/2)e^iM_b, and n ≤ DM_be^b. The three bad sets have total measure ≤ 3βn/16 < βn/2. ∎

## 2. Lemma A and Lemma B
**Lemma A.** F a finite sum of exponentials with frequencies in [ω'-W,ω'+W], log|F(t+τ)| ≤ a+X·max(1,|τ|/δ)^{1/4} for all τ∈ℝ, δ > 0, X ≥ 0, 0 < θ ≤ 1/2, N ≥ 1. Then there is a polynomial T, deg T < N,
with |F(t+τ)-e^{iω'τ}T(τ)| ≤ 2exp(a+C_7X+Wδ)θ^N for |τ| ≤ θδ. (C_7 = 4.)
*Proof.* Let F ≢ 0 and G(τ) = F(t+τ)e^{-iω'τ}: an entire function, frequencies in [-W,W], |G| = |F(t+·)| on ℝ. Let |z| ≤ δ, z = x+iy, y ≠ 0. By (F1) log|G(z)| ≤ W|y|+∫Π_|y|(v-x)(a+X·max(1,|v|/δ)^{1/4})dv.
As max(1,|v|/δ)^{1/4} ≤ 1+(|x|/δ)^{1/4}+(|v-x|/δ)^{1/4} and ∫Π_|y|(u)|u|^{1/4}du = |y|^{1/4}/cos(π/8), we get log|G(z)| ≤ a+Wδ+(2+1/cos(π/8))X ≤ a+Wδ+4X; for y = 0 this is the hypothesis. By Cauchy's
estimates the Taylor coefficients of G at 0 are ≤ δ^{-k}exp(a+Wδ+4X), and the tail Σ_{k≥N} at |τ| ≤ θδ is ≤ 2θ^Nexp(a+Wδ+4X). T = the Taylor polynomial of degree < N. ∎

**Lemma B.** g ∈ E*_m, J an interval, 0 < κ_0 ≤ 1/4, 0 < h ≤ κ_0|J|/16, S' ⊂ J, |g| ≤ 1 on J∖S', |S'+[-3h,3h]| ≤ v|J|, v < 1, Λ = log(|J|/h). Then log|g(t)| ≤ C(1+mvΛ/κ_0)Λ+C log(em) for t∈J, dist(t,∂J) ≥ κ_0|J|.
(E*_m contains every translation invariant space of exponential polynomials of dimension m, so this is the form in the statement.)
*Proof.* Cut J into closed cells of equal length in [h,2h), and let V be J minus the union of the cells that do not meet S'. Then J∖V is a finite union of closed intervals of length ≥ h, |g| ≤ 1 on J∖V,
V ⊂ S'+[-2h,2h], so |V+[-h,h]| ≤ |S'+[-3h,3h]| ≤ v|J| < |J|, and J∖V ≠ ∅. (R) with w = h (≤ κ_0|J|/8) gives the claim for m-term sums. For g∈E*_m take m-term sums p_k → g uniformly on J:
for ε > 0 and large k, |p_k| ≤ 1+ε on J∖V; apply (R) to p_k/(1+ε), let k → ∞, ε → 0. ∎

## 3. A critical step of large size: Lemmas 1–5
(LS): 0 ≤ b < J, b active, M = M_b ≥ Y_0, w = w_b, ℓ ≥ 0, y = ℓ-λ_{b+1}, (G) Θ_{b-i} ≤ ℓ+DMe^i for 0 ≤ i ≤ b with b-i active, n ≤ DMe^b; (M) σ_0M/2 ≤ y ≤ DM.
S = {t∈Ω : u_{b+1}(t) > ℓ-y} = {t∈Ω: u_{b+1} > λ_{b+1}}, so |S| ≤ ρ by (P3). δ_l = e^{(l-1)q-q/4}M/w (l ≥ 2), δ_* = e^{7q/8}M/w = e^{q/8}δ_2.
Since M ≤ C_2n and w ≥ ne^{(b+2)q}: δ_l ≤ C_2e^{(l-b)q-3q-q/4} ≤ C_2e^{-3q} for l ≤ b, δ_2 ≤ C_2e^{-5q/4} and δ_* ≤ C_2e^{-(b+9/8)q} for all b ≥ 0. All these are < r/8. Also y ≥ σ_0Y_0/2 = Q²L⁴l_0³/(64C_2) is large.
Regular (for t∈[r/2,1-r/2]): sup_{|τ|≤δ_l}|P_{b-l}(t+τ)| ≤ e^{ℓ+4DMe^l} for all 2 ≤ l ≤ b (if b < 2 every t is regular).
By (P4) and (G), for 0 ≤ i_1 < i_2 ≤ b+1 and s∈[0,1]: |P_{b+1-i_1}(s)-P_{b+1-i_2}(s)| ≤ Σ_{i_1≤i<i_2}e^{Θ_{b-i}} ≤ (i_2-i_1)e^{ℓ+DMe^{i_2-1}}. (3.1)

**Lemma 1.** t regular ⇒ u_j(t+τ) ≤ ℓ+C_{10}DM·max(1,|τ|/δ_*)^{1/4} for all τ∈ℝ, j∈{b-2,b-1,b,b+1}, j ≥ 0.
*Proof.* Let b ≥ 2 and |τ| ≤ δ_l, 2 ≤ l ≤ b. Then t+τ∈[0,1], and by regularity and (3.1) |P_j(t+τ)| ≤ e^{ℓ+4DMe^l}+(l+1)e^{ℓ+DMe^l} ≤ e^{ℓ+5DMe^l}. For |τ| ≤ δ_3 this gives ℓ+5e³DM (if b = 2, use δ_2). If δ_{l-1} < |τ| ≤ δ_l,
4 ≤ l ≤ b, then (|τ|/δ_*)^{1/4} ≥ e^{((l-2)q-9q/8)/4} ≥ e^l (q ≥ 20), so 5DMe^l ≤ 5DM(|τ|/δ_*)^{1/4}. Let |τ| > δ_b (b ≥ 2), or b < 2 and τ arbitrary. By (P2) and n ≤ DMe^b: u_j(t+τ) ≤ C_1n+n log(1+|τ|). If b ≤ 2, C_1n ≤ e²C_1DM.
If b ≥ 3, (|τ|/δ_*)^{1/4} ≥ e^{(b-17/8)q/4} ≥ e^b, so C_1n ≤ C_1DM(|τ|/δ_*)^{1/4}. For |τ| ≤ 1, n log(1+|τ|) ≤ n log 2 ≤ C_1n. For |τ| ≥ 1, log(1+|τ|) ≤ 4(1+|τ|)^{1/4} ≤ 5|τ|^{1/4} and δ_*^{-1/4} ≥ C_2^{-1/4}e^b
(q ≥ 4), so n log(1+|τ|) ≤ 5DMe^b|τ|^{1/4} ≤ 5C_2^{1/4}DM(|τ|/δ_*)^{1/4}. Since ℓ ≥ 0, the claim follows with an absolute C_{10}. ∎

**Lemma 2.** t∈[r/2,1-r/2] not regular ⇒ for some 2 ≤ l ≤ b: u_{b+1} > ℓ on a part ≥ 1-eps of [t-δ_l,t+δ_l].
*Proof.* Let l be the largest index in {2,...,b} with sup_{|τ|≤δ_l}|P_{b-l}(t+τ)| > e^{ℓ+4DMe^l}. Put δ = e^{q/8}δ_l. Claim: log|P_{b-l}(t+τ)| ≤ ℓ+X·max(1,|τ|/δ)^{1/4} for all τ, X = C_{11}DMe^l.
For l < l' ≤ b and |τ| ≤ δ_{l'}: regularity for l' and (3.1) give |P_{b-l}(t+τ)| ≤ e^{ℓ+4DMe^{l'}}+(l'-l)e^{ℓ+DMe^{l'}} ≤ e^{ℓ+5DMe^{l'}}. For l' = l+1 this covers |τ| ≤ δ (≤ δ_{l+1}). For δ_{l'-1} < |τ| ≤ δ_{l'}, l' ≥ l+2,
(|τ|/δ)^{1/4} ≥ e^{(l'-l-9/8)q/4} ≥ e^{l'-l}, so the bound is ≤ ℓ+5DMe^l(|τ|/δ)^{1/4}. For |τ| > δ_b (all τ if l = b) use (P2) and n ≤ DMe^b as in Lemma 1: if l < b, (|τ|/δ)^{1/4} ≥ e^{(b-l-1/8)q/4} ≥ e^{b-l};
for |τ| ≥ 1, δ ≤ C_2e^{(l-b)q-3q} gives e^b|τ|^{1/4} ≤ C_2^{1/4}e^l(|τ|/δ)^{1/4}. This proves the claim.
Lemma A with F = P_{b-l}, ω' = 0, W = w_{b-l+1} = e^{-(l-1)q}w (P1), so Wδ = e^{-q/8}M, θ = e^{-q/8}: there is a polynomial T of degree < N = ⌈(8/q)(C_7X+M+2)⌉ with |P_{b-l}(t+τ)-T(τ)| ≤ 2e^{ℓ+C_7X+M}e^{-qN/8} ≤ e^ℓ for |τ| ≤ δ_l.
Hence sup_{|τ|≤δ_l}|T| ≥ e^{ℓ+4DMe^l}-e^ℓ ≥ (1/2)e^{ℓ+4DMe^l}. By (N') with ε = eps, |T| ≥ (1/2)(eps/A)^{N-1}(1/2)e^{ℓ+4DMe^l} on a part ≥ 1-eps of [-δ_l,δ_l]. Here (N-1)log(A/eps) ≤ (C/q)DMe^l·Cl_0 ≤ (1/2)DMe^l, since
q ≥ QL⁴l_0³. So there |P_{b-l}(t+τ)| ≥ (1/4)e^{ℓ+3.5DMe^l}-e^ℓ ≥ e^{ℓ+3DMe^l}, and by (3.1) |P_{b+1}(t+τ)| ≥ e^{ℓ+3DMe^l}-(l+1)e^{ℓ+DMe^l} > e^ℓ. ∎

**The set T*** = {u∈[5r/2,1-5r/2] : u regular, |S∩[u-4δ_2,u+4δ_2]| ≤ v_1δ_2}. **Claim: |T*| ≥ 3/4.** (T* is measurable: the suprema in the definition of "regular" are continuous in t.)
*Proof.* If u is not regular, then by Lemma 2 u_{b+1} > ℓ ≥ ℓ-y on a part ≥ 1-eps of [u-δ_l,u+δ_l] ⊂ Ω, i.e. |S∩[u-δ_l,u+δ_l]| ≥ (1-eps)2δ_l. By (F2) (intervals slightly enlarged) these u have measure ≤ 2|S|/(1-eps) ≤ 3ρ.
The u with |S∩[u-4δ_2,u+4δ_2]| > v_1δ_2 have measure ≤ (2·8/v_1)|S| ≤ 16ρ/v_1 = 16/Q. So |T*| ≥ 1-5r-3ρ-16/Q ≥ 3/4 (r ≤ 1/4608, Q large). ∎

**Lemma 3.** u∈T* ⇒ |P_{b+1}| ≤ e^{ℓ-0.9y} on [u-δ_2,u+δ_2].
*Proof.* J = [u-2δ_2,u+2δ_2] ⊂ [0,1], |J| = 4δ_2, κ_0 = 1/4 (so dist(·,∂J) ≥ κ_0|J| on [u-δ_2,u+δ_2]).
*Approximation.* For active b-i, C_0z_{b-i} = Θ_{b-i}-λ_{b-i} ≤ ℓ+DMe^i-λ_{b+1} = y+DMe^i ≤ DM(1+e^i). (3.2) Let b ≥ 2. P_{b+1}-P_{b-2} has at most z_b+z_{b-1}+z_{b-2} ≤ (DM/C_0)(4+e+e²) ≤ 10.3DM frequencies
(C_0 ≥ log 4). By Lemma 1 with j = b-2, Lemma A applies to P_{b-2} at t = u with ω' = 0, W = w_{b-1} = e^{-q}w, δ = δ_*, Wδ = e^{-q/8}M, a = ℓ, X = C_{10}DM, θ = 2δ_2/δ_* = 2e^{-q/8}: a polynomial T of degree < N, N ≤ C DM/q+1 ≤ DM,
approximates P_{b-2} on J up to e^{ℓ-DM}. So g = (P_{b+1}-P_{b-2})+T(·-u) ∈ E*_m, m ≤ 12DM, |P_{b+1}-g| ≤ e^{ℓ-DM} ≤ e^{ℓ-y} on J. If b < 2, take g = P_{b+1}, m = n ≤ DMe^b ≤ 3DM. In all cases m ≤ 12DM.
*Exceptional set.* S' = {t∈J : u_{b+1}(t) > ℓ-0.95y}. On J∖S', |g| ≤ e^{ℓ-0.95y}+e^{ℓ-y} ≤ 2e^{ℓ-0.95y}. Let R = y/(50w_{b+2}); as w_{b+2} = e^{2q}w and y ≤ DM, R ≤ (D/50)e^{-2.75q}δ_2.
Let s∈S', A_s = {v : u_{b+1}(s+v) > ℓ-y}. (F1) with W = w_{b+2} (WR/2 = 0.01y) gives ℓ-0.95y < 0.01y+(ℓ-y)+∫_{A_s}k_R(v)(u_{b+1}(s+v)-ℓ+y)dv. By Lemma 1 the bracket is ≤ (C_{10}+1)DM·max(1,|s+v-u|/δ_*)^{1/4}, so
∫_{A_s}k_R(v)max(1,|s+v-u|/δ_*)^{1/4}dv ≥ 0.04y/((C_{10}+1)DM) ≥ 2ε_3, ε_3 := 0.01σ_0/((C_{10}+1)D). (y ≥ σ_0M/2.)
Put B = 4/ε_3. For BR ≤ |v| ≤ δ_2 the max is 1 (|s-u| ≤ 2δ_2, 3δ_2 ≤ δ_*), and ∫_{|v|≥BR}k_R ≤ 2/B = ε_3/2. For |v| ≥ δ_2, |s+v-u| ≤ 3|v| and k_R ≤ R/v², so this part is ≤ ∫_{|v|≥δ_2}(R/v²)(1+(3|v|/δ_*)^{1/4})dv ≤ 6R/δ_2 ≤ ε_3/2.
Hence ∫_{A_s∩[-BR,BR]}k_R ≥ ε_3 and |A_s∩[-BR,BR]| ≥ ε_3R. Since BR ≤ δ_2, s+A_s∩[-BR,BR] ⊂ S∩[u-4δ_2,u+4δ_2], and every s'∈S'+[-R,R] lies in an open interval (s-2BR,s+2BR) in which S has density ≥ ε_3²/16. By (F2) and u∈T*:
|S'+[-R,R]| ≤ (32/ε_3²)v_1δ_2 ≤ C(D/σ_0)²v_1δ_2.
*Lemma B* for g/(2e^{ℓ-0.95y}) on J, h = R/3 (≤ κ_0|J|/16), v = C(D/σ_0)²v_1 (< 1 by (S)), Λ = log(12δ_2/R) = log(600e^{2.75q}M/y) ≤ 3q: on [u-δ_2,u+δ_2]
log|g| ≤ ℓ-0.95y+log 2+C(1+4mvΛ)Λ+C log(em).
Sizes (S): CΛ ≤ CQL⁴l_0³ ≤ 0.01y since y ≥ Q²L⁴l_0³/(64C_2); CmvΛ² ≤ C·DM·(D/σ_0)²·v_1·q² ≤ C·M·L⁵l_0³·Q^-3L^-14l_0^-9·Q²L⁸l_0⁶ = CM/(QL) ≤ (C/Q)σ_0M ≤ 0.01y; C log(em) ≤ C(log M+l_0) ≤ 0.01y (M ≥ Y_0).
So log|g| ≤ ℓ-0.91y and |P_{b+1}| ≤ e^{ℓ-0.91y}+e^{ℓ-y} ≤ e^{ℓ-0.9y} on [u-δ_2,u+δ_2]. ∎

**Lemma 4.** ξ = e^{-q/2}w, χ(τ) = (sin τ/(πτ))·b_M(τ) (M = M_b; b_M is the characteristic function of an absolutely continuous law η on [-1/4,1/4]), R_v = the sum that arises from P_{b+1} when the coefficient of e^{iωt} is multiplied by χ^(ω/ξ-2v).
There is a set Rel of at most m_0 integers v ≠ 0 with P_{b+1} = R_0+Σ_{v∈Rel}R_v+E_0, |E_0| ≤ e^{ℓ-y/2} on [0,1].
*Proof.* With h^(ω) = ∫h(τ)e^{-iωτ}dτ: sin τ/(πτ) = (1/2π)∫1_{[-1,1]}(x)e^{ixτ}dx has the transform 1_{[-1,1]}, so χ^(ω) = ∫1_{[-1,1]}(ω-y)dη(y) = η([ω-1,ω+1]); χ^ is supported in [-5/4,5/4] and Σ_vχ^(ω-2v) = η(ℝ) = 1 (no atoms). Hence P_{b+1} = Σ_vR_v and
R_v(t) = ∫P_{b+1}(t-τ)ξχ(ξτ)e^{2ivξτ}dτ.
‖χ‖_1 ≤ 10+log M: |χ(τ)| ≤ min(1/π, 1/(π|τ|)); for |τ| ≥ τ_0 = Hκ²M/64 = 2^15M the exponent of b_M is ≤ -(1/2)(M|τ|/H)^{1/2}, and this tail contributes ≤ (4/π)∫_{κM/8}^∞e^{-x/2}dx/x ≤ 2 (κM ≥ 8, as M ≥ Y_0).
*R_v on T*.* Let u∈T*. The part |τ| ≤ δ_2 of R_v(u) is ≤ ‖χ‖_1e^{ℓ-0.9y} by Lemma 3. For |τ| = sδ_2, s ≥ 1: ξδ_2 = e^{q/4}M, and by Lemma 1 and (F3)
|P_{b+1}(u-τ)|·ξ|χ(ξτ)| ≤ (1/(π|τ|))exp{ℓ+C_{10}DMs^{1/4}+κM/16-Me^{q/8}H^{-1/2}s^{1/2}} ≤ (1/(π|τ|))e^{ℓ-2DMs^{1/2}} (e^{q/8} ≥ H^{1/2}(C_{10}D+2D+1)),
so this part is ≤ e^{ℓ-2DM} ≤ e^{ℓ-2y}. Since log(11+log M) ≤ 0.01y: |R_v(u)| ≤ e^{ℓ-0.88y} for all v∈ℤ, u∈T*. (3.3)
*Counting.* For v ≠ 0 the frequencies of R_v satisfy |ω| ≥ (3/4)ξ, and |ω| < w_{b+2} by (P1). If b ≥ 1, (3/4)e^{-q/2}w_b > 2w_{b-1}, so they are among the frequencies counted by z_{b-1} or z_b; by (3.2) their number is ≤ (DM/C_0)(3+e) ≤ 4.2DM.
If b = 0, their number is ≤ n ≤ DM by (G). Every frequency lies in at most two windows (2v-5/4,2v+5/4)ξ. So with z^(v) = number of frequencies of R_v: Σ_{v≠0}z^(v) ≤ 9DM. Let z* = 0.2y/C_0 and Rel = {v ≠ 0 : z^(v) > z*}.
|Rel| ≤ 9DM/z* = 45C_0DM/y ≤ 90C_0D/σ_0 ≤ m_0. If v ≠ 0, v∉Rel, R_v ≢ 0, then (N) on [0,1] with the set T* (|T*| ≥ 3/4, log(4A/3) ≤ C_0) and (3.3) give |R_v| ≤ e^{C_0z*+ℓ-0.88y} = e^{ℓ-0.68y} on [0,1]. There are ≤ 9DM such v, so
|E_0| ≤ 9DMe^{ℓ-0.68y} ≤ e^{ℓ-y/2}. ∎

**Lemma 5.** Let (LS) hold, η_0 = C_2e^{-5q/4}, r ≤ r' ≤ 2r, Y ⊂ [r',1-r'] measurable, u_b > ℓ on Y. Then Y' = {t∈[r'-η_0,1-r'+η_0] : u_{b+1}(t) > ℓ-κM} satisfies |Y'| ≥ (1-2eps)|Y|.
*Proof.* Claim: every t∈Y is the centre of an interval I_t of half-length ≤ η_0 such that u_{b+1} > ℓ-κM on a part ≥ 1-eps of I_t.
(1) t not regular: Lemma 2 gives this with half-length δ_l ≤ C_2e^{-3q} ≤ η_0.
(2) t regular. Put d_0 = e^{q/8}M/w (≤ C_2e^{-15q/8} ≤ η_0, d_0 ≤ δ_*).
(a) *Peak:* sup_{|τ|≤d_0}|P_{b+1}(t+τ)| ≥ e^{ℓ-κM/4}. Otherwise, since P_b = P_{b+1}∗ν_b, ‖ν_b‖_1 ≤ 2, and by Lemma 1 and the bound of ν_b (with |τ| = sd_0, s ≥ 1: (Mw|τ|/H)^{1/2} = Me^{q/16}H^{-1/2}s^{1/2}):
|P_b(t)| ≤ 2e^{ℓ-κM/4}+‖φ‖_1 sup_{s≥1}exp{ℓ+C_{10}DMs^{1/4}+κM/16-Me^{q/16}H^{-1/2}s^{1/2}} ≤ 2e^{ℓ-κM/4}+2e^{ℓ-2M} < e^ℓ, because e^{q/16} ≥ H^{1/2}(C_{10}D+3) and κM is large. This contradicts u_b(t) > ℓ.
(b) *Growth of R_v* (v∈Rel∪{0}): log|R_v(t+τ)| ≤ ℓ+κM/50+C_{10}DM·max(1,|τ|/δ_*)^{1/4} for all τ. By Lemma 1 and max(1,a+b)^{1/4} ≤ max(1,a)^{1/4}+b^{1/4} it suffices that I := ∫|χ(s)|exp{C_{10}DM(|s|/(ξδ_*))^{1/4}}ds ≤ e^{κM/50}, ξδ_* = e^{3q/8}M.
For |s| ≤ s_1 = Hκ²M/16 = 2^17M the exponent is ≤ C_{10}DM(2^17e^{-3q/8})^{1/4} ≤ κM/100. For |s| ≥ s_1 let x = (M|s|/H)^{1/2} ≥ κM/4: |χ(s)| ≤ (1/(π|s|))e^{κM/16-x} ≤ (1/(π|s|))e^{-3x/4}, and the exponent is
C_{10}De^{-3q/32}H^{1/4}M^{1/2}x^{1/2} ≤ 2C_{10}De^{-3q/32}H^{1/4}κ^{-1/2}x ≤ x/4. So this part of I is ≤ (4/π)∫_{κM/4}^∞e^{-x/2}dx/x ≤ 1, and I ≤ e^{κM/100}(11+log M) ≤ e^{κM/50}.
(c) *Local form of R_v.* Lemma A for F = R_v at t: ω' = 2vξ, W = (5/4)ξ, δ = e^{3q/8}M/w (≤ δ_*, Wδ ≤ M), a = ℓ+κM/50, X = C_{10}DM, θ = e^{-q/4} (θδ = d_0). With N = ⌈(4/q)((C_7C_{10}+2)DM+M+2)⌉ ≤ C_{13}DM/q
(DM/q ≥ c·l_0Q²L⁵l_0³/(QL⁴l_0³) ≥ 1) there are polynomials T_v, deg T_v < N, with |R_v(t+τ)-e^{2ivξτ}T_v(τ)| ≤ 2e^{ℓ+κM+C_7C_{10}DM+M}e^{-qN/4} ≤ e^{ℓ-DM} for |τ| ≤ d_0.
(d) *End of case (2).* By Lemma 4, for |τ| ≤ d_0: P_{b+1}(t+τ) = g_1(τ)+e(τ), g_1 = Σ_{v∈Rel∪{0}}e^{2ivξτ}T_v(τ) ∈ E*_{m_1}, m_1 = (m_0+1)N, |e| ≤ (m_0+1)e^{ℓ-DM}+e^{ℓ-y/2} ≤ 2e^{ℓ-2κM} (y/2 ≥ σ_0M/4 = 2κM by (M)).
By (a), sup_{|τ|≤d_0}|g_1| ≥ (1/2)e^{ℓ-κM/4}. By (N') with ε = eps, |g_1| ≥ (1/4)(eps/A)^{m_1-1}e^{ℓ-κM/4} on a part ≥ 1-eps of [-d_0,d_0], and (m_1-1)log(A/eps) ≤ C(m_0+1)DM·l_0/q ≤ CM/(QL) ≤ κM/4,
since m_0D l_0 ≤ CL³l_0³ and q ≥ QL⁴l_0³. So on this part |P_{b+1}(t+τ)| ≥ (1/4)e^{ℓ-κM/2}-2e^{ℓ-2κM} > e^{ℓ-κM}. Take I_t = [t-d_0,t+d_0].
*Covering.* Let Y_0 ⊂ Y be compact. Finitely many of the open intervals int I_t, t∈Y_0, cover Y_0; if three of them have a common point, one is contained in the union of the other two and is omitted. We get I_1,...,I_k
covering Y_0 with no point in three of them. All I_i ⊂ [r'-η_0,1-r'+η_0], so |I_i∖Y'| ≤ eps|I_i| and |∪I_i∖Y'| ≤ eps Σ|I_i| ≤ 2eps|∪I_i|. Hence |Y'| ≥ (1-2eps)|∪I_i| ≥ (1-2eps)|Y_0|; take the supremum over Y_0. ∎
(The two new points compared with Lemma 4.1 of the paper: the scale ratio is e^q with q ~ QL⁴l_0³, so that the few relevant windows R_v are polynomials of total degree << κM/l_0 near t,
and the windows with few frequencies are small on all of [0,1] by (N), because they are small on the big set T* where (R) works.)

## 4. The early stage in one shot (only use of (B))
Assume λ_0 ≥ βn, and let μ, j_*, S_b, y_b be as in the level lemma. b_1 = the smallest b∈(j_*,J] with S_b ≥ n_0 (if it exists). a = b_1-1 if b_1 exists and M_{b_1-1} ≥ Y_0; a = b_1 if b_1 exists and M_{b_1-1} < Y_0;
a = J if b_1 does not exist. Then j_* ≤ a ≤ J and S_a ≤ 2n_0: S_{b_1-1} < n_0; in the second case S_{b_1} = S_{b_1-1}+M_{b_1-1} < n_0+Y_0 ≤ 2n_0 (b_1-1 is active since S increases there); in the third S_J < n_0.
**If a > j_*:** M_{j_*} ≤ S_a ≤ 2n_0. (iii) with b = j_*, i = 0..: n ≤ DM_{j_*}e^{j_*} ≤ 2Dn_0e^{j_*}, and n > 2eDn_0, so **j_* ≥ 2**. Moreover
(4.1) Θ_{j_*-i} ≤ μ+DM'e^i for 0 ≤ i ≤ j_*, j_*-i active, and n ≤ DM'e^{j_*} (since M_{j_*} ≤ 2n_0 ≤ M'); Θ_i ≤ μ+C_0S_a ≤ μ+2C_0n_0 for j_* < i < a active (λ_i ≤ μ, z_i ≤ M_i ≤ S_a).
Hence |P_a-P_{j_*-l}| ≤ Σ_{i=j_*-l}^{a-1}e^{Θ_i} ≤ (l+1)e^{μ+DM'e^l}+2n_0e^{μ+2C_0n_0} ≤ (l+2)e^{μ+DM'e^l} on [0,1] (at most S_a ≤ 2n_0 active steps in (j_*,a); 2C_0n_0+log(2n_0) ≤ DM' as M' ≥ Q n_0/C).
So (3.1), and with it the proofs of Lemmas 1 and 2, hold with b = j_*, ℓ = μ, w = w_{j_*}, M' in place of M and P_a in place of P_{b+1} (l+2 instead of l+1 terms does not matter). The proofs used M ≤ C_2n only for
the sizes of δ_l, δ_*, and M' ≤ C_2n holds for n ≥ n(β). Here δ_l = e^{(l-1)q-q/4}M'/w, δ_* = e^{7q/8}M'/w, "regular": sup_{|τ|≤δ_l}|P_{j_*-l}(t+τ)| ≤ e^{μ+4DM'e^l} for 2 ≤ l ≤ j_*. We use:
Lemma 1': t regular ⇒ u_a(t+τ), u_{j_*-2}(t+τ) ≤ μ+C_{10}DM'max(1,|τ|/δ_*)^{1/4} for all τ. Lemma 2': t∈[r/2,1-r/2] not regular ⇒ u_a > μ on a part ≥ 1-eps of [t-δ_l,t+δ_l] for some 2 ≤ l ≤ j_*.

**Lemma 6.** If a > j_*, then |{t∈[3r/2,1-3r/2] : u_a(t) > μ-Y_1}| ≥ (v_2/6)ρ. If a = j_*, then |{t∈Ω : u_a(t) > μ}| > ρ (level lemma).
*Proof.* Let a > j_*, B_a = {t∈[3r/2,1-3r/2] : u_a(t) > μ-Y_1}, and suppose |B_a| < (v_2/6)ρ. For t∈Ω let J_t = [t-δ_2,t+δ_2], δ_2 = e^{3q/4}M'/w ≤ C_2e^{-5q/4} ≤ r/2, so J_t ⊂ [3r/2,1-3r/2].
Bad points of Ω: (α) t not regular: by Lemma 2' [t-δ_l,t+δ_l] (⊂ [3r/2,1-3r/2]) has B_a-density ≥ 1-eps; by (F2) these t have measure ≤ 2|B_a|/(1-eps) ≤ ρ/2. (β) |B_a∩J_t| > v_2|J_t|: measure ≤ (2/v_2)|B_a| < ρ/3.
As |{t∈Ω : u_{j_*}(t) > μ}| > ρ, there is t∈Ω with u_{j_*}(t) > μ, t regular, |B_a∩J_t| ≤ v_2|J_t|.
*A sum with few terms.* As in the proof of Lemma 3, Lemma A (Lemma 1' for P_{j_*-2}, δ = δ_*, θ = e^{-q/8}, W = w_{j_*-1}) gives a polynomial T of degree < N ≤ CDM'/q+1 with |P_{j_*-2}-T(·-t)| ≤ e^{μ-DM'} on J_t. So P_a = g+e, |e| ≤ e^{μ-DM'}
on J_t, g = (P_a-P_{j_*-2})+T(·-t) ∈ E*_m, m ≤ Σ_{i=j_*-2}^{a-1}z_i+N. Here Σ_{j_*≤i<a}z_i ≤ S_a ≤ 2n_0, and for i = 1, 2, j_*-i active: C_0z_{j_*-i} = Θ_{j_*-i}-λ_{j_*-i} ≤ (D/2)M_{j_*}e^i (λ_{j_*-i} ≥ λ_{j_*} > μ, (iii)), so
m ≤ 2n_0+(e+e²)Dn_0/C_0+CDM'/q+1 ≤ C Q²L⁷l_0⁵+C M'/(QL³l_0²) ≤ M' (Q large).
*Use of (B).* J = J_t, J'_t = [t-d_1,t+d_1], d_1 = δ_2/5 (length |J_t|/5), exceptional set B_a∩J_t of measure ≤ v_2|J_t|, v_2 ≤ 1/100. On J_t∖B_a: |g| ≤ e^{μ-Y_1}+e^{μ-DM'} ≤ 2e^{μ-Y_1}. (B) (valid for E*_m) with m ≤ M', mv_2 ≤ 1/Q:
sup_{J'_t}|g| ≤ 2exp{C(1+1/Q)log^17(eM')}e^{μ-Y_1}. Now log(eM') ≤ C(log Q+l_0) and l_0^17 ≤ C L^{1/2} (absolute constant), so C(1+1/Q)log^17(eM') ≤ C(log^17Q+L^{1/2}) ≤ Y_1/2 = QL/2 for Q large.
Hence sup_{J'_t}|P_a| ≤ 2e^{μ-Y_1/2}+e^{μ-DM'} ≤ e^μ/8.
*Contradiction.* By (P1) P_{j_*} = P_a∗ν_{j_*} (j_* active, a > j_*). The part |τ| ≤ d_1 contributes ≤ 2·e^μ/8 to |P_{j_*}(t)|. For |τ| = sd_1, s ≥ 1: wd_1 = e^{3q/4}M'/5, M_{j_*} ≥ 1, κM_{j_*}/16 ≤ M', and by Lemma 1'
|ν_{j_*}(τ)||P_a(t-τ)| ≤ w|φ(wτ)|exp{μ+M'(C_{10}D+1)s^{1/4}-(e^{3q/4}M'/(5H))^{1/2}s^{1/2}} ≤ w|φ(wτ)|e^{μ-M'}, since e^{3q/8} ≥ (5HM')^{1/2}(C_{10}D+2) (q ≥ QL⁴; M', H, D are polynomial in Q, L).
So this part is ≤ 2e^{μ-M'} ≤ e^μ/4 and |P_{j_*}(t)| < e^μ, a contradiction to u_{j_*}(t) > μ. ∎

## 5. Total loss of measure, coarsest scale, end of the proof
**Proposition 7.** n ≥ n(β), |G| ≤ x(β) ⇒ λ_0 < βn for every centre.
*Proof.* Suppose λ_0 ≥ βn; take μ, j_*, b_1, a as above. Let r_a = 3r/2. If a > j_*: ℓ_a = μ-Y_1, Y_a = the set of Lemma 6 (⊂ [3r/2,1-3r/2]); if a = j_*: ℓ_a = μ, Y_a = {t∈Ω : u_a(t) > μ}. For b = a,...,J-1: b inactive: nothing changes;
b active, not critical: ℓ_{b+1} = ℓ_b-2e^{-y_b/2}, r_{b+1} = r_b, Y_{b+1} = Y_b; b critical: ℓ_{b+1} = ℓ_b-κM_b, r_{b+1} = r_b-η_0, Y_{b+1} = the set Y' of Lemma 5 for ℓ = ℓ_b, r' = r_b, Y = Y_b. Put H_b = μ-ℓ_b.
(i) *H_a ≤ Y_1, and H_b ≤ y_b/4 for b ≥ b_1.* The critical losses up to b are ≤ κS_b ≤ (κ/σ_0)y_b = y_b/8 (level lemma (i)). A non-critical active i∈[a,b) has i > j_*, y_i ≥ σ_0S_i and y_i > C_4M_i ≥ C_4, so
2e^{-y_i/2} ≤ 2e^{-C_4/4}e^{-σ_0S_i/4} ≤ 2(σ_0/8)²e^{-σ_0S_i/4}; S_i increases by ≥ 1 at each active step, so these losses sum to ≤ 2(σ_0/8)²/(1-e^{-σ_0/4}) ≤ σ_0/4 ≤ 1. So H_b ≤ Y_1+1+y_b/8, and for b ≥ b_1
y_b ≥ σ_0S_b ≥ σ_0n_0 = C_4Y_0 ≥ 8(Y_1+1), hence H_b ≤ y_b/4.
(ii) *Every critical b∈[a,J) has M_b ≥ Y_0 and satisfies (LS) with ℓ = ℓ_b.* If b ≥ b_1, then b > j_* and C_4M_b ≥ y_b ≥ σ_0S_b ≥ C_4Y_0. If b < b_1, then b = a = b_1-1 and M_b ≥ Y_0 by the definition of a.
ℓ_b ≥ 0: H_b ≤ max(Y_1, y_b/4) ≤ max(Y_1, μ/4) ≤ μ (μ ≥ βn/2). (G): by (iii) Θ_{b-i} ≤ μ+(D/2)M_be^i = ℓ_b+H_b+(D/2)M_be^i, and H_b ≤ (D/2)M_b: for b ≥ b_1, H_b ≤ y_b/4 ≤ C_4M_b/4; for b = b_1-1, H_b ≤ Y_1 ≤ Y_0 ≤ M_b. n ≤ DM_be^b by (iii).
(M): y = ℓ_b-λ_{b+1} = y_{b+1}-H_b. Upper bound: y ≤ y_{b+1} = y_b+λ_b-λ_{b+1} ≤ (C_4+1)M_b ≤ DM_b if b > j_*; for b = j_*, y ≤ λ_{j_*}-λ_{j_*+1} ≤ M_b. Lower bound: y_{b+1} ≥ σ_0S_{b+1} ≥ σ_0(S_b+M_b) ≥ σ_0M_b. If b ≥ b_1,
H_b ≤ y_b/4 ≤ y_{b+1}/4 and y ≥ (3/4)σ_0M_b. If b = b_1-1 > j_*, H_b = Y_1 = QL ≤ σ_0Y_0/2 ≤ σ_0M_b/2. If b = j_* = b_1-1 = a, H_b = 0. In all cases y ≥ σ_0M_b/2.
(iii) *The construction works.* At most 1+N_0 steps are critical, (1+N_0)η_0 ≤ r/2, so r ≤ r_b ≤ 3r/2 ≤ 2r, and Lemma 5 applies at every critical step (Y_b ⊂ [r_b,1-r_b]). Claim: u_b > ℓ_b on Y_b for b = a,...,J. True for b = a. At a critical step it is Lemma 5.
At a non-critical active b∈[a,J): b > j_*, so C_0z_b ≤ C_0M_b < y_b/4 (C_4 ≥ 4C_0), Θ_b ≤ μ-3y_b/4, and H_b ≤ y_b/4 (by (i) if b ≥ b_1; if b = a = b_1-1, then H_a ≤ Y_1 and y_a > C_4M_a ≥ C_4Y_0 ≥ 8(Y_1+1)).
So Θ_b ≤ ℓ_b-y_b/2, and on Y_b by (P4) |P_{b+1}| ≥ e^{ℓ_b}(1-e^{-y_b/2}) ≥ e^{ℓ_b-2e^{-y_b/2}} (y_b ≥ C_4 ≥ 2 log 2). For inactive b nothing changes.
(iv) *Contradiction.* The measure changes only at critical steps, by a factor ≥ 1-2eps each, and (1-2eps)^{1+N_0} ≥ 1-(1+N_0)/(4(N_0+2)) ≥ 3/4. |Y_a| ≥ min(ρ, v_2ρ/6) = v_2ρ/6 (Lemma 6). So |Y_J| ≥ v_2ρ/8 > x(β).
ℓ_J ≥ 0: if b_1 exists, H_J ≤ y_J/4 = μ/4 (λ_J = 0); otherwise a = J and H_J ≤ Y_1 ≤ μ. So |f| = |P_J| > 1 on Y_J ⊂ [0,1], i.e. Y_J ⊂ G and |G| > x(β). Contradiction. ∎

**Lemma 8.** n ≥ n(β), |G| ≤ x(β) ⇒ |P_0| ≤ e^{2βn} on [3r,1-3r], for every centre.
*Proof.* By Proposition 7 and (P3) |{t∈Ω : u_0(t) > βn}| ≤ ρ. J = [5r/2,1-5r/2] ⊂ Ω, S' = {t∈J : u_0(t) > 1.5βn}, W = w_1 = ne^{3q} (P_0 has its frequencies in [-w_1,w_1]), R = βe^{-3q}/8 (WR/2 = βn/16).
Let s∈S'. (F1) and (P2): 1.5βn < βn/16+βn+∫_{A_s}k_R·C_1n dv+∫_{|v|≥r/2}k_R(v)(C_1n+n log(1+|v|))dv, where A_s = {v : s+v∈Ω, u_0(s+v) > βn} (for s+v∉Ω, |v| ≥ r/2). The last integral is ≤ CRn/r ≤ βn/16. So ∫_{A_s}k_R ≥ β/(4C_1).
With B = 16C_1/β: ∫_{|v|≥BR}k_R ≤ 2/B = β/(8C_1), so |A_s∩[-BR,BR]| ≥ βR/(8C_1), and in (s-2BR,s+2BR) (which contains [s-R,s+R]) the set {u_0 > βn}∩Ω has density ≥ β²/(512C_1²). By (F2) |S'+[-R,R]| ≤ CL²ρ.
Lemma B for e^{-1.5βn}P_0 (m = n), J, κ_0 = r/2 (dist(t,∂J) ≥ r/2 ≥ κ_0|J| on [3r,1-3r]), h = R/3, v = CL²ρ < 1, Λ = log(3|J|/R) ≤ log(24Le^{3q}) ≤ 4q:
log|P_0| ≤ 1.5βn+C(1+2nvΛ/r)Λ+C log(en). Here CΛ+C log(en) ≤ 0.2βn (n ≥ n(β)), and CnvΛ²/r ≤ CnL²·L²ρ·q² ≤ CnL⁴·Q^-4L^-14l_0^-9·Q²L⁸l_0⁶ = CQ^-2L^-2l_0^-3 n ≤ 0.2βn. ∎

**End of the proof of Theorem P.** Let n ≥ n(β), |G| ≤ x(β), f an n-term sum. If sup_{I∖G}|f| = 0, then f = 0 by (N). Otherwise normalize sup_{I∖G}|f| = 1. (As in Section 7 of the paper.)
Let χ_0 = Φ_1b_n (Fejér kernel Φ_1). Its transform χ_0^ is an average of (1-|·-x|)_+, x∈[-1/4,1/4], so it is supported in (-5/4,5/4) and Σ_{v∈ℤ}χ_0^(ω-v) = 1. Put f^[v](t) = Σ_ωc_ωχ_0^(ω/w_0-v)e^{iωt}. Then f = Σ_vf^[v],
and at most 3n of the f^[v] are ≠ 0 (each frequency lies in ≤ 3 windows). Fix v and let P_0 be the coarsest sum for the centre vw_0 (i.e. constructed from e^{-ivw_0t}f). If χ_0^(ω/w_0-v) ≠ 0, then |ω-vw_0| < 2w_0, so by (P1)
e^{-ivw_0t}f^[v](t) = ∫w_0Φ_1(w_0τ)b_n(w_0τ)P_0(t-τ)dτ. Let t∈[4r,1-4r]. For |τ| < r: |P_0(t-τ)| ≤ e^{2βn} (Lemma 8); for |τ| ≥ r: |b_n(w_0τ)P_0(t-τ)| ≤ 1 by (P2), (1.1) (w_0 = Kn). As Φ_1 ≥ 0, ∫Φ_1 = 1:
|f^[v](t)| ≤ e^{2βn}+1. Hence |f| ≤ 6ne^{2βn} on [4r,1-4r].
Ends: for 0 ≤ t < 4r apply (H) to φ(s) = f(t+(1-8r)s) with a = (4r-t)/(1-8r) ≤ 8r: [a,a+1] is mapped onto [4r,1-4r], and √(8r) = β/12, so |f(t)| ≤ 30n²e^{6n√a}·6ne^{2βn} ≤ 180n³e^{βn/2+2βn} ≤ e^{4βn} (n ≥ n(β)).
For 1-4r < t ≤ 1 use f(1-t). So sup_I|f| ≤ e^{4βn} = e^{4βn}sup_{I∖G}|f|.
With c = Q^-9 and C = C(Q) this is Theorem P (even with 4β instead of 5β), because x(β) = Q^-9β^21log^-14(e/β) and n(β) = C(Q)β^-8. ∎

**Corollary P.** B_∞(x) ≤ Cx^{1/21}log^{2/3}(e/x) for 0 < x ≤ 1/2.
*Proof.* Let ψ(β) = cβ^21log^-14(e/β) on (0,1/2]; ψ is continuous and increasing (d/dβ log ψ = 21/β+14/(β log(e/β)) > 0). Let x_0 = ψ(1/2). For 0 < x ≤ x_0 let β = ψ^{-1}(x). For n ≥ Cβ^-8 Theorem P (with |G| ≤ x = ψ(β)) gives
(1/n)log sup{...} ≤ 5β, so B_∞(x) ≤ 5β. From β^21 = (x/c)log^14(e/β) ≥ x/c (log(e/β) ≥ 1) we get β ≥ (x/c)^{1/21}, so log(e/β) ≤ 1+log(c/x)/21 ≤ C log(e/x), and β ≤ C x^{1/21}log^{14/21}(e/x).
For x_0 < x ≤ 1/2, (N) with |I∖G| ≥ 1/2 gives B_∞(x) ≤ log(2A), and x^{1/21}log^{2/3}(e/x) is bounded below on [x_0,1/2]. ∎

## 6. Verdict (level 2)
Theorem P: **PROVED** (with the powers of the statement, even e^{4βn}). Corollary P: **PROVED**.
Lemmas A, B, 1, 2, |T*| ≥ 3/4, 3, 4, 5, Level lemma, Lemma 6, Proposition 7, Lemma 8: PROVED as stated. Small deviations, none of which matters: M_j = max(z_j, λ_j-λ_{j+1}) (exact, as in the paper);
Lemma B for all g ∈ E*_m; Lemma 3 with m ≤ 12DM (statement: 26DM); Lemma 4 with |Rel| ≤ 90C_0D/σ_0 (statement: 500C_0D/σ_0); Lemma 6 with m ≤ M' (statement: 2M').
Level: 2. Not used: any audit, constructor text or sheet.
