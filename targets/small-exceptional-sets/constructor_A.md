Curated by Paata Ivanisvili

# N234: Turán's lemma with exponent B(|G|)n, B(0+) = 0 (constructor A of the nineteenth pass)

Problem N234 (F. Nazarov, "Unsolved problems", problem 6). Started 29 December 2026, 11:33 AM PT; proof complete on paper 2:33 PM PT; written out and
re-checked line by line 2:40 – 3:15 PM PT (times in the section "Ideas tested" are corrected clock times). The coordinator's idea file and `targets/turan-exact-l2/` were
read only after the proof was complete on paper; nothing from them is used.

**Status line: PROVED (constructor's claim; not yet audited). The answer to Problem N234 is YES**, for all real frequencies, all complex coefficients and all
measurable exceptional sets, with an error o(n) that is uniform in the sum and in the set. The proof is complete and uses two published theorems, Nazarov's
Turán lemma for measurable sets (only with some absolute constant A) and, for the two ends of I only, Halász's theorem of 1983. The function B obtained is
B(x) = C (log log(1/x)/log(1/x))^{1/2}; it tends to 0, but it is far from the lower bound 2√x, and the true order of B stays open.

## Claims
I = [0,1]; an n-term sum is P(t) = Σ_{k≤n} c_k e^{iρ_kt}, ρ_k ∈ ℝ, c_k ∈ ℂ; |·| is Lebesgue measure.

**Theorem 1.** For every β ∈ (0,1) there are x(β) > 0 and n(β) such that for n ≥ n(β), every n-term sum P and every measurable G ⊂ I with |G| ≤ x(β):
 sup_I|P| ≤ e^{5βn} sup_{I∖G}|P|.

**Theorem 2 (answer to N234).** There are a function B : (0,1) → (0,∞), nondecreasing, B(x) → 0 (x → 0+), and numbers ε_n → 0 such that for all n, all n-term sums P and all
measurable G ⊂ I, 0 < |G| < 1: sup_{I∖G}|P| ≥ e^{−B(|G|)n − ε_nn} sup_I|P|. (For |G| = 0 the two suprema are equal.)

**Corollary 3 (L^q form).** For every q ∈ (0,∞) there are ε_{n,q} → 0 (n → ∞) such that for all n-term sums P and all measurable G ⊂ I with 0 < |G| < 1/2:
 ‖P‖_{L^q(I)} ≤ e^{B(2|G|)n + ε_{n,q}n} ‖P‖_{L^q(I∖G)}.

**Remark (rate).** The proof gives x(β) ≥ exp(−Cβ^{−2}log(e/β)), i.e. limsup_n (1/n) log(sup_I|P|/sup_{I∖G}|P|) ≤ C(log log(1/x)/log(1/x))^{1/2} for |G| ≤ x ≤ 1/10 (supremum over P and G).

## Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1, Theorem 2 | [proved] (P0–P9), using (N) = Nazarov 1993, Theorem 1.5 and (H) = Halász 1983, Theorem 1 |
| Corollary 3 | [proved] (P10), using in addition the Nikolskii inequality for exponential sums (Erdélyi 2017) |
| Remark on the rate | [proved] (P10); no attempt to optimize |
| Lemma 1, 1′ (mean value inequality), Lemma 2 (kernels), Lemma 3 (filters), Lemma 4 (step), Lemma 5 (level), Prop. 6, Lemma 7 | [proved] |
| Constants of P3 satisfy all inequalities used; bounds of Lemmas 1, 2 | [proved]; also [numerical] sanity check, `code_A/check_lemmas.py`, output `code_A/check_lemmas_output.txt` |
| Cascades of frequencies over many dyadic scales do not increase the gain (`code_A/cascade.py`) | [numerical], only motivation |
| Ideas 1, 1b, 1c, 3 below | [failed] or superseded, see the notes there |
| Order of the optimal B (is it √x?) | open |

## Ideas tested

### Idea 1 [not completed; superseded by Idea 5]: reduction of the order by local shifts (11:33–12:10 PT)
Let |f| ≤ 1 on I, |f| ≤ e^{−cn} off a set G' that is stable under shifts by |τ| ≤ h_1 (G' = neighbourhood of a level set,
|G'| ≤ C|G|/η(c), h_1 = ηh, h = n/Λ; this is the "dense spots" step of `turan-small-sets-3`). Take the shifts iδ, 0 ≤ i ≤ m, mδ ≤ h_1.
If g = Σ a_i f(·+iδ), ‖a‖ = 1, has ‖g‖_{L²(I)} ≥ C√m e^{−cn}, then g is concentrated on G'. The dimension of a space of functions in H
that are concentrated on G' is at most 2∫_{G'}K(t,t)dt ≤ εn, ε → 0 as |G| → 0. So for m ≥ εn there is a polynomial Q, deg Q ≤ m, ‖Q‖ = 1, with
‖Q(S_δ)f‖_{L²} ≤ e^{−c'n}: f satisfies a recurrence of order εn ≪ n up to e^{−c'n}. Solving the inhomogeneous recurrence on an interval
costs (C/(εh))^{m}, then Turán's lemma of order m costs only A^{m} = e^{Cεn}. This gives N234 for Λ ≤ n·exp(c/√|G|)-type spreads.
Loss per scale: ε·log(ratio of the scales); the open point is to avoid the factor log(Λ/n).

### Idea 1b (12:20 PM PT) [failed]: iterate the reduction, the orders decrease geometrically
After the first reduction f is, on windows J of length d_1 = h·e^{c/ε}, equal to an exact solution of a recurrence of order m_1 = εn plus an error
e^{−c'n}. On such windows the relevant space has dimension m_1, not n. So a second reduction (shifts up to ηd_1) should give order
m_2 ≤ ε m_1, a third one m_3 ≤ ε m_2, ... The loss at stage j is m_j·log(d_{j+1}/d_j); as m_j decays geometrically the allowed ratios
d_{j+1}/d_j grow very fast and the total loss is ≤ c n Σ 2^{−j}. To check: the trace bound for functions that satisfy the recurrence only
approximately; choice of windows with small density of the bad set.
*Result of the check:* the geometric decay fails in general (at larger scales the clusters split and the order can return to εn).

### Idea 1c (extremality + clean splitting) [not completed; superseded]
Let β* = lim_{x→0} limsup_n (1/n) log M_n(x) and suppose β* > 0. For a nearly extremal pair (f, G) a splitting f = f_1 + f_2 with n_1, n_2 ≥ κn
that costs ≤ κβ*n/2 (f_i = short combination of local shifts of f, bad set still of small measure) is impossible. Cheap splitting: smooth kernels of
length C n/w separate frequencies across a gap w at cost polylog n, if the bad set is stable under shifts of this length; the few frequencies
in the transition zone are annihilated. Small scales can be filled in one step with Turán's lemma: on windows J of length h'e^{−σ} (h' = n/Λ', Λ' =
length of an interval that contains all but κ_1 n frequencies) f is an exponential sum of order (κ_1 + C/σ)n up to e^{−bn}.
Remaining case: "slow growth" (the number of frequencies outside the main cluster grows slowly over a very long range of scales).

### Idea 2 (12:53 PM PT): cut the frequency set, scale by scale, with short kernels
A sum f_v with spectrum in an interval of length w_v is an entire function of exponential type w_v/2. If |f_v| ≤ E off a set G, then on a component
W of G |f_v| ≤ E e^{C w_v|W|}; so when the spectrum is cut into smaller pieces, the excess on W goes down like w_v. Cut v = L ∪ R by a kernel of
length K/w_v (cost O(1) or 1 + small, the few frequencies in the transition zone are annihilated). The region near W where the cut is spoiled has
radius C|W| for all w_v (the excess w_v|W| and the length 1/w_v compensate each other). Balanced cuts: order n_v halves; this reproves the
periodic theorem in the form n_v·|G_v| ≤ Cn|G|. Unbalanced cuts (main cluster + few outliers): cost proportional to the number of outliers.
Expected total cost: C|G|n plus small·n. Point to check: the influence of many scales of components at once (Beurling–Malliavin type sum
Σ |W_i|/dist(t, W_i)); a first estimate says that the mean over t of the total cost is ≤ C|G|n.

### Structure of nearly extremal sums (1:26 PM PT; heuristic, not used)
Let λ(s) be the typical value of log|f_{M_s}|, M_s = {ω ∈ F: |ω − ω_0| ≤ Kn/s}, s ∈ (0, 1]. By the definition of β*, applied on typical windows
of length s, λ(s) ≤ log E + β*(N_out(s) + κn) off a set of measure ≤ C√x, for every s at once from the original G (no growth of the bad set).
Since the total gain is β*n, all these inequalities are nearly equalities. If κ_2 n frequencies lie in a bounded range of scales, the known
result for bounded spread (or the reduction of Idea 1, cost √y·log(range)) gives a strictly smaller increment, a contradiction. So nearly
extremal sums have "slow growth": every κ_2 n frequencies (ordered by the distance from ω_0) fill at least S_0(x) → ∞ dyadic scales. What is
missing: no accumulation of the gains over unboundedly many scales. In the limit of infinite gaps between the scales this is true
(F(t, θ) = p(t) + g(θ): the gains do not add up, because g cannot follow the changes of p).

### Idea 3 (1:36 PM PT): persistence of high level sets. [failed as written: the main part is not small on high level sets; repaired in Idea 5]
Fix a centre ω_0 and let F_T be the part of f with |ω − ω_0| ≤ e^{−T} (T = log of the time scale), u_T = log|F_T|, F_0 = f. Fix a small quantile ρ_1 and let
L_T be the level with |{u_T > L_T}| = ρ_1. (No growth of measures: the same ρ_1 for all T.)
1. Kill the frequencies with |ω − ω_0| ≤ e^{−T−σ} by r-th differences of step ~ e^{T}/r, r = r_T = max_i (L_{T+i} − L_T)/i, i ≥ σ. What remains lies in
 the span of the n(T, T+σ) frequencies of the next σ scales; its local shifts are concentrated on {u_T > L_T}, so their span has dimension
 ≤ e_T = C√ρ_1 · n(T, T+σ) (trace bound). Hence F_T satisfies on all of I a recurrence of order r_T + e_T with error C^{r}e^{L_T} at the scale e^{T}.
2. So where u_T ≥ L_T + C(r_T + e_T), F_T is close to a polynomial of degree r_T (plus few exponentials) on windows much longer than e^{T}, and
 therefore F_{T+1} = F_T(1 + tiny) there. High level sets do not move: |{u_T > μ − tiny}| ≥ |{u_{T+1} > μ}|.
3. Go back from the first time T_1 at which L_T attains its maximum μ. Then r_T ≤ (μ − L_T)/σ, so step 2 applies for all T < T_1 unless
 μ − L_T ≤ C e_T. If it applies down to T = 0, then |{log|f| > μ − C}| ≥ ρ_1/C > |G|, so μ ≤ log E + C. Otherwise restart at T. The total loss is
 ≤ C Σ_T e_T ≤ C√ρ_1 σ n.
4. At the last scale (spread ≤ K n/|I|) use the known theorem for bounded spread; sum over the ≤ n clusters.
*Check (first pass):* step 1 is not correct as written (the main part is not small on the high level sets, so r has to be compared with the top level).

### Idea 4: an amortized potential [correct as far as stated, not used in the proof]
F_T = low-pass part of f at the frequency e^{−T}, u_T = log|F_T|, Φ_T(λ) = ∫(u_T − λ)_+ dt. At the start Φ(log E) ≤ C|G|n.
* If D = F_T − F_{T'} satisfies |D| ≤ e^λ everywhere, then pointwise (u_{T'} − λ − log 2)_+ ≤ (u_T − λ)_+, so Φ_{T'}(λ + log 2) ≤ Φ_T(λ).
* Amortization: keep |{u_T > λ}| ≤ ρ by raising λ. Raising λ by h while the measure is ≥ ρ lowers Φ by ≥ ρh. So all these raises together cost
 at most Φ_start/ρ ≤ C(|G|/ρ)n, whatever the number of scales is. No growth of measures.
* D is a sum with only n(T,T') terms, small off a set of measure ≤ Cρ. If n(T,T') ≤ n_b (a constant) and ρ ≤ c n_b^{−2}, the Nikolskii inequality
 sup|D| ≤ C n_b ‖D‖_2 gives |D| ≤ C n_b e^λ everywhere: cost log(C n_b) for n_b frequencies, any range of scales.
Consequence (to be checked): "sparse" frequency sets (≤ n_b per dyadic scale around every centre) are fine; total cost n·log(n_b)/n_b + C|G|n/ρ.
Open: dyadic scales with more than n_b frequencies (many of them). For single-scale blocks one needs excess(D) ≤ small·n_T.

### Idea 5 [this became the proof below]: high level sets cannot grow, except in boundedly many steps
Let D_T = F_T − F_{T+1} have n_T terms (Σ n_T ≤ 2n) and let L_T be the quantile level (measure ρ) of log|F_T|. Nazarov's lemma for D_T:
|D_T| ≤ C^{n_T} e^{max(L_T, L_{T+1})} on the whole window. So for every level μ ≥ max(L_T, L_{T+1}) + C n_T + 1 the set {log|F_{T+1}| > μ} is contained
in {log|F_T| > μ − 2e^{−gap}}: no growth, for arbitrarily many steps. A step T is "bad" for μ only if max(L_T, L_{T+1}) ∈ [μ − C n_T − 1, μ]; the
average over μ of the number of bad steps is ≤ C n/Γ = C/β, if the total gain is Γ = βn. So N234 follows if one bad step costs only
a constant factor c(β) in measure and a level loss that is small compared with n_T (the loss κn with bounded factor is easy, by the
known theorem for bounded spread on windows of length K n e^{T}, but this is not enough when n_T ≪ n).
Smallest missing lemma ("local step lemma"): |{log|F_T| > μ − κ n_T − C_κ}| ≥ c(κ) |{log|F_{T+1}| > μ}| with C_κ, c(κ) independent of n.

### Plan for the local step lemma and the choice of the level (2:06 PM PT; superseded by P5, P6)
* F_{T+1} = F_T ∗ ν. If |F_{T+1}(t)| > e^μ, there is s with log|F_T(s)| ≥ μ − C + ψ(w|t − s|)/2 (w = e^{−T}, e^{−ψ} = decay of the kernel). Around a maximal
 such s the set {log|F_T| > μ − κ n_T} has length ≥ cA/w, A = excess at s (type bound). The spoiled radius is ψ^{−1}(2A)/w.
* κ n_T ≤ A ≤ C n_T: only log(C/κ) scales matter, so a kernel with linear decay ψ(u) = c_κ u in this range exists: ratio ≥ c(κ).
* A ≥ C n_T: such levels persist for the next steps, so F_T = F_{T+l} there up to small errors, and the sets have length ≥ cA e^{l}/w; l ≥ 2 log log A is
 enough. This needs that L and n do not grow faster than doubly exponentially after T; true for most levels μ by an averaging argument.
* Level choice: for most μ (a) μ − L_j ≥ (β/4)·(number of frequencies between j_*(μ) and j) for all later j; (b) at most C/β steps have
 C n_j + 2 ≥ (μ − L_j)/4. Then the total number of bad steps along the path is ≤ C/β, and the good steps lose only a convergent sum.
If this is right, N234 has the answer YES. To do: exact definitions, group sparse scales into blocks with ≥ K_0(β) terms, boundary of I, last scale.

### Corrections to the plan (2:11 PM PT)
* No grouping is needed: use cut-offs w_j = K n e^{qj} with a large ratio e^q; the filter kernel then has L¹-norm ≤ 1 + C/q ≤ e^{κ}, so a step with
 n_j ≥ 1 terms loses at most κ n_j.
* Levels: Λ_j = max over the finer indices of the quantile levels (monotone). A step may have a jump J_j = Λ_j − Λ_{j+1} ≫ n_j. Use M_j = n_j + J_j
 (Σ M_j ≤ C n) in place of n_j: bad intervals of length C M_j, level loss κ M_j, kernel ψ_j(u) ≈ c u/log²(2 + u/M_j) for u ≥ C M_j.
* Growth condition for a bad step: Λ_{j−i} + C n_{j−i} − μ ≤ D M_j e^{i} for 0 ≤ i ≤ j, and n ≤ D M_j e^{j}. The levels μ where some bad step violates it have
 total length ≤ C n/D.
* Extra factor in the kernel (the same product with n in place of M_j), so that the part of ℝ outside I does not matter.
* PROBLEM (2:24 PM PT): the filter with M_j = n_j + J_j depends on the jump J_j, which depends on the filter. With filters that depend only on n_j the
 step lemma loses a factor of size (log(J_j/n_j))² (Beurling–Malliavin effect: a band-limited function can imitate −c e^{iωt}, ω outside its band, off a
 set of density ~ 1/log log n that has structure at many scales). So a mixture of zones with very different n_j is not covered yet.
* SOLUTION of this problem (2:29 PM PT): choose the filters recursively from fine to coarse. Given P_{j+1} and the noise level λ_{j+1} (maximum of the
 finer quantile levels), there is a continuous family of filters (convex combinations of the filters with parameters M, 2M, 4M, …, M ≥ n_j) and the
 quantile level of P_j depends continuously on the parameter. So one can choose it such that the jump satisfies J_j ≤ M_j ≤ max(n_j, J_j). Then
 Σ M_j ≤ C n and all jumps are ≤ M_j, and the plan above (level choice (i) not flat, (ii) few large steps, (iii) growth condition) works with M_j.
* Numerics (`code_A/cascade_output.txt`): for log-uniform frequency sets (m frequencies in each of S dyadic scales) the best gain found does not grow
 with S (m = 4, density 0.1: 3.68 for S = 5, 3.59 for S = 7), in agreement with "the gains of different scales do not add up".
* STATUS 2:33 PM PT: the whole argument now closes on paper (level choice by averaging, step lemma with the penalty p(X) = M(X/(HM))^{1/2}, path
 with ≤ C(β) bad steps, last scale by the mean value inequality, ends of I by Halász's theorem). A complete write-up follows in Section "Proofs";
 every constant has to be re-checked there.
* Also useful: area bound. Φ_{j}(μ) ≤ Φ_{f}(μ) + 2ρ Σ_{i ≥ j} [(Θ_i − μ)_+ + e^{−(μ−Θ_i)_+}], Θ_i = Λ_i + C n_i (all i finer than j, Λ_i ≤ μ). For most μ this
 gives |{log|P_j| > μ + A}| ≤ Cρ n_loc/(βA), which beats every power of log(A/n_loc).

## Proofs

### Overview
Fix a centre ω_0 in the frequency axis and filter f to the bands |ω−ω_0| ≲ w_j = Kne^{qj}, j = J, J−1, …, 0 (P_J = f, P_0 has bandwidth ≤ C(β)n). Consecutive
P_j's differ by a sum Q_j with few terms (z_j, Σz_j ≤ 2n), and by Nazarov's lemma |Q_j| ≤ e^{λ_j+Cz_j} on all of I, where λ_j is the largest quantile level
(at measure ρ) of log|P_i|, i ≥ j. (1) *High level sets persist:* if |P_j| > e^μ with μ well above λ_j + Cz_j, then |P_{j+1}| > e^{μ−tiny} at the same points. (2) *A step where this
fails* (μ − λ_j ≤ C M_j, M_j = size of the step, ΣM_j ≤ Cn) costs only a bounded factor c in the measure of the level set and a loss κM_j in the level (Lemma 4).
(3) For most μ ∈ [βn/2, βn] at most C(β) steps are of the second kind (Lemma 5). So if λ_0 ≥ βn, then {|f| > 1} has measure ≥ c^{C(β)}ρ = 2x(β), which is
impossible when |G| ≤ x(β). Hence |P_0| ≤ e^{βn} off a small set, for every centre, and P_0 is of exponential type C(β)n, so |P_0| ≤ e^{2βn} in the interior of I.
Finally f is a sum of ≤ 2n such pieces, and Halász's theorem covers the ends of I.

### P0. Statement and conventions
**Theorem 1.** For every β ∈ (0,1) there are x(β) > 0 and n(β) such that for all n ≥ n(β), all f(t) = Σ_{ω∈F} c_ω e^{iωt} with F ⊂ ℝ, |F| ≤ n, c_ω ∈ ℂ, and
all measurable G ⊂ I = [0,1] with |G| ≤ x(β): sup_I|f| ≤ e^{5βn} sup_{I∖G}|f|.

*Cited facts.* **(N)** (Nazarov 1993, Theorem 1.5) There is an absolute constant A ≥ 2: for m-term sums p with real frequencies, an interval J and a
measurable E ⊂ J, |E| > 0, sup_J|p| ≤ (A|J|/|E|)^{m−1} sup_E|p|. **(H)** (Halász 1983, Theorem 1) For f(x) = Σ_{j≤n} b_j e^{λ_jx}, Re λ_j ≥ 0, 0 < a ≤ 1:
|f(0)| ≤ 30n²e^{6n√a} max_{[a,a+1]}|f|.

*Conventions.* n ≥ 2, all c_ω ≠ 0, sup_{I∖G}|f| ≤ 1 (homogeneity; if the supremum is 0, then f = 0 by (N)), |G| ≤ 1/4. C_0, C_1, … are absolute constants ≥ 1.
|E| is Lebesgue measure. *A priori bound:* (N) on [−T, T+1], T ≥ 1, with E = I∖G, |E| ≥ 3/4, gives |f(t)| ≤ (4A(1+|t|))^n for all t ∈ ℝ. (0.1)

### P1. A mean value inequality
**Lemma 1.** Let F ≢ 0 be a finite sum Σ a_k e^{iω_kz}, ω_k ∈ [−W, W]. For s ∈ ℝ, R > 0: log|F(s)| ≤ WR/2 + ∫ k_R(v) log|F(s+v)| dv, where k_R ≥ 0,
∫k_R = 1 and k_R(v) ≤ min{1/R, 4R/v²}. Moreover ∫ k_R(v)|v|^{1/2}dv ≤ 16R^{1/2} and ∫_{|v|>32R} k_R ≤ 1/4.

*Proof.* e^{iWz}F(z) is bounded and holomorphic in Im z > 0 and continuous up to ℝ, so log|e^{iWz}F| is at most the Poisson integral of its boundary values
(and log|F| ∈ L¹(dv/(1+v²))). With P_y(v) = y/(π(y²+v²)) this gives log|F(x+iy)| ≤ W|y| + ∫P_{|y|}(v) log|F(x+v)| dv for y > 0; for y < 0 use e^{−iWz}F. As log|F| is
subharmonic, log|F(s)| is at most the mean of log|F| over the disc |z−s| < R. The mean of W|y| over the disc is 4WR/(3π) ≤ WR/2. The rest is the integral
against k_R(v) = (πR²)^{−1}∫_{x²+y²<R²} P_{|y|}(v−x)dxdy (Tonelli). Clearly k_R ≥ 0, ∫k_R = 1, and k_R ≤ (πR²)^{−1}·2R ≤ 1/R, because ∫P_{|y|}(v−x)dx ≤ 1. If |v| ≥ 2R, then
|v−x| ≥ |v|/2 and P_{|y|}(v−x) ≤ 4|y|/(πv²), so k_R(v) ≤ (4/(πv²))·4R/(3π) ≤ R/v². For |v| < 2R, 1/R ≤ 4R/v². Finally
∫k_R|v|^{1/2} ≤ (2/R)∫_0^{2R}v^{1/2}dv + 8R∫_{2R}^∞v^{−3/2}dv ≤ (3.8 + 11.4)R^{1/2}, and ∫_{|v|>32R}k_R ≤ 8R/(32R). ∎
(For the first sentence of the proof: with g = e^{iWz}F the function log max(|g|, ε) is bounded, subharmonic and continuous up to ℝ, hence at most the Poisson
integral of its boundary values; let ε → 0.) For 0 < r ≤ 1 we also have, from k_R ≤ 4R/v²,
  ∫_{|v|≥r/2} k_R(v)(1+|v|^{1/2}) dv ≤ 8R(2/r + 2(2/r)^{1/2}) ≤ 48R/r. (1.1)

**Lemma 1′ (a maximum with a slowly growing majorant produces a large set).** Let 0 < r ≤ 1, s ∈ [r/2, 1−r/2], F a finite sum with frequencies in [−W,W],
F(s) ≠ 0, E ⊂ [0,1] measurable, a > 0 and b, h, T ≥ 0 such that
 (α) log|F(s′)| ≤ log|F(s)| + b + h|s′−s|^{1/2} for s′ ∈ E; (β) log|F(s′)| ≤ log|F(s)| − a for s′ ∈ [0,1]∖E;
 (γ) log|F(s′)| ≤ log|F(s)| + T(1+|s′−s|^{1/2}) for s′ ∈ ℝ∖[0,1].
If R > 0 satisfies WR/2 ≤ a/16, b ≤ a/16, 16hR^{1/2} ≤ a/16, 48TR/r ≤ a/16, 48R/r ≤ 1/4, then |E ∩ [s−32R, s+32R]| ≥ R/4.

*Proof.* Lemma 1 and (α), (β), (γ), (1.1) give 0 ≤ WR/2 + b + 16hR^{1/2} + 48TR/r − a∫_{s+v∈[0,1]∖E}k_R(v)dv ≤ a/4 − a∫_{s+v∈[0,1]∖E}k_R. So the last integral is ≤ 1/4;
the integral of k_R over {s+v ∉ [0,1]} is ≤ 48R/r ≤ 1/4. Hence ∫_{E−s}k_R ≥ 1/2 and ∫_{(E−s)∩[−32R,32R]}k_R ≥ 1/4. Use k_R ≤ 1/R. ∎

### P2. Kernels
Symbol of an integrable ν: ν̂(ω) = ∫ν(τ)e^{−iωτ}dτ; so (Σc_ωe^{iωt}) ∗ ν = Σc_ων̂(ω)e^{iωt}.

**Lemma 2.** (i) There is an absolute constant C_6 and for every integer q ≥ 4 an even φ ∈ L¹(ℝ) with 0 ≤ φ̂ ≤ 1, φ̂ = 1 on [−e, e], φ̂ = 0 for |ω| ≥ e^{q−1},
‖φ‖_1 ≤ 1 + C_6/(q−3). (ii) For M ∈ {1, 2, 4, …} there is a real even function b_M, |b_M| ≤ 1, which is the characteristic function of a probability
law β_M on [−1/4, 1/4], such that for every κ ∈ (0,1), with H = 2^{21}κ^{−2}: |b_M(u)| ≤ exp(κM/32 − (2M|u|/H)^{1/2}) for all u ∈ ℝ. (2.1)

*Proof.* (i) Take η even with η̂ ∈ C_c^∞, 0 ≤ η̂ ≤ 1, η̂ = 1 on [−1,1], η̂ = 0 off [−e,e], and φ̂(ω) = (q−3)^{−1}∫_1^{q−2}η̂(e^{−s}ω)ds. The first statements are clear.
φ(τ) = (q−3)^{−1}∫_1^{q−2}e^sη(e^sτ)ds = ((q−3)|τ|)^{−1}∫_{e|τ|}^{e^{q−2}|τ|}η(u)du. Since ∫_0^∞η = ½ and η is bounded and rapidly decreasing, the inner integral is in modulus
≤ C/τ for τ ≥ e^{−1}; ≤ Ce^{q−2}τ for 0 < τ ≤ e^{−(q−2)}; ≤ ½ + Cτ + C/(e^{q−2}τ) in between. Integrate against 2dτ/((q−3)τ): the term ½ gives 1, the others give C/(q−3).

(ii) b_M(u) = Π_{i≥0}[sin(a_iu)/(a_iu)]^{N_i}, N_i = 2^iM, a_i = 2^{−i}/(8M(i+1)²). Here sin(au)/(au) is the characteristic function of the uniform law on [−a,a] and
Σa_iN_i = π²/48 < 1/4. Let v = |u|/M ≥ 8e, and let i be the largest index with a_i|u| ≥ e (i = 0 is admissible). Then |b_M(u)| ≤ (a_i|u|)^{−N_i} ≤ e^{−2^iM}, while
2^i ≤ v/(8e), so i+2 ≤ log_2v, and a_{i+1}|u| < e gives 2^i > v/(16e(i+2)²) ≥ v/(16e log_2²v). So |b_M(u)| ≤ exp(−Mv/(16e log_2²v)) for v ≥ 8e.
Now (2.1) is trivial if (2v/H)^{1/2} ≤ κ/32, i.e. v ≤ κ²H/2048 = 1024. For v > 1024 we use log_2²v ≤ 19v^{1/4}: v/(16e log_2²v) ≥ v^{3/4}/827 ≥ v^{1/2}/827 ≥ (2v/H)^{1/2}, because
H ≥ 2^{21} > 2·827². ∎

### P3. The constants, in the order of their choice
Fix β ∈ (0,1). Absolute: A from (N), C_0 = log(2A), C_1 = log(32A), C_2 = C_1 + 4, C_3 = C_1 + C_2 + 1, C_6 from Lemma 2 (so 1 < C_0 ≤ C_1). Then
 r = β²/1152; σ_0 = β/(32C_2); κ = σ_0/8; H = 2^{21}κ^{−2}; C_4 = max{4C_0, 8 log(8/σ_0)}; N_0 = 16C_2C_4/β; D = 240C_1(1+C_4)/β; D_1 = 60C_3D;
 q = an integer ≥ 4 + log(C_3HD) with 1 + C_6/(q−3) ≤ e^{κ/16}; K = 800HDC_3²(C_2+1)²/r; C_5 = 2^{18} + 8e^{2q}HD_1 + 32; c = 1/(40C_5);
 R_0 = min{β/(8Ke^q), rβ²/(2^{17}C_3²)}; ρ = min{1/8, R_0/5}; x(β) = c^{1+N_0}ρ/2.
Finally n(β) is so large that the four inequalities marked (n1)–(n4) below hold for n ≥ n(β). All these numbers depend on β only.

Let n ≥ n(β), f as in P0 with sup_{I∖G}|f| ≤ 1 and |G| ≤ x(β). N denotes the power of 2 in [n, 2n).

*Tail estimate.* For w ≥ Kn and |τ| ≥ r: |b_N(wτ)|·(16A(2+|τ|))^n ≤ e^{−7n}(2+|τ|)^{−2}. (3.1)
Indeed by (2.1) |b_N(wτ)| ≤ exp(n/16·κ − n(2K|τ|/H)^{1/2}), and K ≥ 2H(C_2+1)²/r gives (2K|τ|/H)^{1/2} ≥ 2(C_2+1)(|τ|/r)^{1/2} ≥ 2(log(32A) + 4) + 2(|τ|/r)^{1/2} ≥
2 log(16A) + 2 log(2+|τ|) + 8 (we used log(2+|τ|) ≤ log 2 + |τ|^{1/2}); and (2+|τ|)^{−n} ≤ (2+|τ|)^{−2}.

### P4. Filtered sums and levels
Fix a centre ω_0 ∈ ℝ. Multiplying f by e^{−iω_0t} we may and do assume ω_0 = 0 in P4–P7 (this changes neither |f| nor n). Put w_j = Kne^{qj} (j ≥ 0) and let J ≥ 0 be
such that w_J ≥ max|ω| over the frequencies of f. Let Ω = [2r, 1−2r].

*Quantiles.* For a measurable u : Ω → [−∞,∞) let L(u) = inf{λ ∈ ℝ : |{t ∈ Ω : u(t) > λ}| ≤ ρ} (∈ [−∞,∞) if u is bounded above). Then |{t ∈ Ω : u > L(u)}| ≤ ρ and |{t ∈ Ω : u > λ}| > ρ for
λ < L(u). If v, v′ ≥ 0 are bounded on Ω, then |e^{L(log v)} − e^{L(log v′)}| ≤ sup_Ω|v − v′| (e^{L(log v)} is the smallest m ≥ 0 with |{v > m}| ≤ ρ). (4.1)

*Kernels.* For j ≥ 0, a power of 2 called M_0 and s = i + θ (i ∈ {0,1,…}, 0 ≤ θ < 1) let
 ν_{j,M_0}^{[s]}(τ) = w_j·φ(w_jτ) b_N(w_jτ)·[(1−θ) b_{2^iM_0}(w_jτ) + θ b_{2^{i+1}M_0}(w_jτ)].
Its symbol at ω is an average of φ̂ over a probability law on [ω/w_j − ½, ω/w_j + ½], so (as e − ½ > 2 and e^{q−1} + ½ < e^q)
 symbol ∈ [0,1], = 1 for |ω| ≤ 2w_j, = 0 for |ω| ≥ e^qw_j = w_{j+1}. (4.2)
With M := 2^sM_0 both 2^iM_0 and 2^{i+1}M_0 lie in [M/2, 2M], so by (2.1), with **p_M(X) := (MX/H)^{1/2}** (X ≥ 0; increasing, subadditive),
 |ν_{j,M_0}^{[s]}(τ)| ≤ w_j|φ(w_jτ)||b_N(w_jτ)| exp(κM/16 − p_M(w_j|τ|)), and ‖ν_{j,M_0}^{[s]}‖_1 ≤ ‖φ‖_1 ≤ e^{κ/16} ≤ 2. (4.3)

*Construction, from fine to coarse.* P_J = f, λ_J = 0. Let 0 ≤ j < J, and let P_{j+1}, λ_{j+1} be defined. Let z_j be the number of frequencies ω of f with
2w_j < |ω| < w_{j+2}. 
 – If z_j = 0: P_j = P_{j+1}, λ_j = λ_{j+1}.
 – If z_j ≥ 1: let M_{j,0} be the power of 2 in [z_j, 2z_j), and h_j(s) = L(log|P_{j+1} ∗ ν_{j,M_{j,0}}^{[s]}|) − λ_{j+1} − 2^sM_{j,0} for s ≥ 0. By (4.1) and since
s ↦ P_{j+1} ∗ ν^{[s]} is continuous into C(Ω) and bounded there, h_j : [0,∞) → [−∞,∞) is continuous and h_j(s) → −∞ (s → ∞). If h_j(0) ≤ 0 let s_j = 0, otherwise let s_j be the
smallest zero of h_j. Put M_j = 2^{s_j}M_{j,0}, P_j = P_{j+1} ∗ ν_{j,M_{j,0}}^{[s_j]}, L_j = L(log|P_j|), λ_j = max(λ_{j+1}, L_j).
We write u_j = log|P_j| for all j ≤ J.

**Lemma 3.** (i) P_j = Σc_ωm_j(ω)e^{iωt} with m_j(ω) ∈ [0,1], m_j(ω) = 1 for |ω| ≤ 2w_j, m_j(ω) = 0 for |ω| ≥ w_{j+1} (ω running through the frequencies of f).
|P_j(t)| ≤ (16A(1+|t|))^n for all t ∈ ℝ; in particular |P_j| ≤ e^{C_1n} on [0,1].
(ii) |{t ∈ Ω : u_j > λ_j}| ≤ ρ for all j, and 0 = λ_J ≤ λ_{J−1} ≤ … ≤ λ_0 ≤ C_1n. If z_j ≥ 1, then M_j ≥ z_j ≥ 1 and λ_j − λ_{j+1} ≤ M_j ≤ 2z_j + (λ_j − λ_{j+1}).
Moreover Σ_jz_j ≤ 2n and Σ_{j: z_j≥1}M_j ≤ C_2n.
(iii) If z_j ≥ 1, then |P_{j+1} − P_j| ≤ e^{Θ_j} on [0,1], where Θ_j := λ_j + C_0z_j. (If z_j = 0, then P_{j+1} = P_j.)

*Proof.* (i) For j = J it is clear (m_J = 1; (0.1)). Let it be true for j+1. If z_j ≥ 1, then m_j = m_{j+1}·(symbol of the kernel ν_j used at step j), and by (4.2) and the
induction hypothesis m_j has the stated properties and even m_j = symbol of ν_j on the frequencies of f, because m_{j+1} = 1 where this symbol is ≠ 0. So P_j = f ∗ ν_j, and by (0.1)
|P_j(t)| ≤ (4A(1+|t|))^n ∫w_j|φ(w_jτ)||b_N(w_jτ)|(1+|τ|)^ndτ. Here |b_N(w_jτ)|(1+|τ|)^n ≤ 2^n for |τ| ≤ r, and ≤ 1 for |τ| ≥ r by (3.1); and ‖φ‖_1 ≤ 2 ≤ 2^n. If z_j = 0, no frequency
of f lies in 2w_j < |ω| < w_{j+2}; so |ω| ≤ 2w_j or |ω| ≥ w_{j+2} for each of them, and m_j = m_{j+1} has the stated properties.

(ii) {t ∈ Ω : u_J > 0} ⊂ G and |G| ≤ x(β) ≤ ρ. If z_j ≥ 1, use |{u_j > L_j}| ≤ ρ and λ_j ≥ L_j; if z_j = 0, nothing changes. λ_0 is 0 or one of the L_j, and L_j ≤ sup_Ωu_j ≤ C_1n.
Let z_j ≥ 1. M_j ≥ M_{j,0} ≥ z_j ≥ 1. If h_j(0) ≤ 0, then L_j − λ_{j+1} ≤ M_{j,0} = M_j < 2z_j. Otherwise L_j − λ_{j+1} = M_j > 0, so λ_j = L_j and M_j = λ_j − λ_{j+1}. This gives the
inequalities for M_j. For a given ω the condition 2w_j < |ω| < e^{2q}w_j restricts j to an open interval of length < 2, so ω is counted at most twice in Σz_j. Finally
ΣM_j ≤ 4n + λ_0 − λ_J ≤ (4 + C_1)n.

(iii) By (i) P_{j+1} − P_j contains only frequencies with 2w_j < |ω| < w_{j+2}, so it has at most z_j terms. By (ii) |P_{j+1} − P_j| ≤ e^{λ_{j+1}} + e^{λ_j} ≤ 2e^{λ_j} on Ω off a set of
measure ≤ 2ρ, i.e. on a subset of [0,1] of measure ≥ 1 − 4r − 2ρ ≥ ½. By (N), |P_{j+1} − P_j| ≤ (2A)^{z_j−1}·2e^{λ_j} ≤ e^{C_0z_j+λ_j} on [0,1]. ∎

### P5. The step from scale j to the finer scale j+1
**Lemma 4.** Let 0 ≤ j < J, z_j ≥ 1, M = M_j, w = w_j, and let ℓ ≥ 0 satisfy the growth condition
 (G) Θ_{j−i} ≤ ℓ + DMe^i for all 0 ≤ i ≤ j with z_{j−i} ≥ 1, and n ≤ DMe^j.
Put η_j = (r/8)e^{−(q−1)j}. Let r ≤ r′ ≤ 2r and let Y ⊂ [r′, 1−r′] be measurable with u_j > ℓ on Y. Then the set
 Y′ = {t ∈ [r′−η_j, 1−r′+η_j] : u_{j+1}(t) > ℓ − κM} satisfies |Y′| ≥ c|Y|.

*Proof.* Let p = p_M, p(X) = (MX/H)^{1/2}. Assume Y ≠ ∅ and let t ∈ Y; then P_j(t) ≠ 0, so P_{j+1} ≢ 0.

**(a) There is s ∈ [0,1] with u_{j+1}(s) ≥ ℓ − κM/4 + p(w|t−s|).** Suppose not. In P_j(t) = ∫ν_j(τ)P_{j+1}(t−τ)dτ the part with t−τ ∈ [0,1] is by (4.3) at most
∫w|φ(wτ)| exp(κM/16 − p(w|τ|) + ℓ − κM/4 + p(w|τ|))dτ ≤ e^{κ/16}e^{ℓ−3κM/16} ≤ e^{ℓ−κM/8}. If t−τ ∉ [0,1], then |τ| ≥ r (as t ∈ [r, 1−r]), |P_{j+1}(t−τ)| ≤ (16A(2+|τ|))^n, and by (3.1) this part
is at most ‖φ‖_1e^{−7n} ≤ 2e^{−7n}. Since M ≥ 1 and ℓ ≥ 0, |P_j(t)| ≤ e^ℓ(e^{−κ/8} + 2e^{−7n}) ≤ e^ℓ, because 1 − e^{−κ/8} ≥ κ/16 ≥ 2e^{−7n} **(n1)**. This contradicts u_j(t) > ℓ.

**(b) A penalized maximum.** The upper semicontinuous function s ↦ u_{j+1}(s) − p(w|t−s|) attains its maximum over [0,1] at some s = s(t). Put A = u_{j+1}(s) − ℓ + κM/4. By (a)
A ≥ p(w|t−s|) ≥ 0, i.e. |t−s| ≤ HA²/(Mw). As p is increasing and subadditive,
 u_{j+1}(s′) ≤ u_{j+1}(s) + p(w|s−s′|) for all s′ ∈ [0,1]. (5.1)
By Lemma 3, A ≤ C_1n + κM/4 ≤ C_3n, and so by (G) A/M ≤ C_3De^j. As w = Kne^{qj} and K ≥ 800HDC_3²/r, we get |t−s| ≤ (r/800)e^{−(q−1)j}; in particular s ∈ [r/2, 1−r/2].
Let E = {s′ ∈ [0,1] : u_{j+1}(s′) > ℓ − κM}. *Claim:* there is R > 0 with
 |E ∩ [s−32R, s+32R]| ≥ R/4, |t−s| + 32R ≤ C_5R, |t−s| + 32R ≤ η_j. (5.2)

**(c) Proof of the claim if A ≤ D_1M.** Use Lemma 1′ with F = P_{j+1}, W = w_{j+2} = e^{2q}w (Lemma 3(i)), a = A + 3κM/4, b = 0, h = (Mw/H)^{1/2}, T = C_3n and R = e^{−2q}a/(8w).
(α) is (5.1). (β): off E, u_{j+1} ≤ ℓ − κM = u_{j+1}(s) − a. (γ): log|F(s′)| ≤ n(log(16A) + log(2+|s′−s|)) ≤ C_1n + n|s′−s|^{1/2} (here A is the constant of (N)) and
u_{j+1}(s) ≥ ℓ − κM/4 ≥ −C_2n. Conditions on R: WR/2 = a/16. 16hR^{1/2} = 16(Me^{−2q}a/(8H))^{1/2} ≤ a/16 since M ≤ 4a/(3κ) and κH ≥ 2^{21}. 48TR/r ≤ 6C_3na/(rKn) ≤ a/16 since
K ≥ 96C_3/r. 48R/r ≤ 6a/(rKn) ≤ 12C_3/(rK) ≤ ¼ (a ≤ 2C_3n). So the first part of (5.2) holds. |t−s| ≤ HA²/(Mw) ≤ HD_1a/w = 8e^{2q}HD_1R gives the second part. The third: 32R ≤ 4a/(e^{2q}w) ≤ 8C_3e^{−qj}/K.

**(d) Proof of the claim if A > D_1M.** Let l = min{j, ⌊log(A/(8DM))⌋}. *First, l ≥ 2:* A/(8DM) > D_1/(8D) = 7.5C_3 ≥ e², and C_3De^j ≥ A/M > D_1 = 60C_3D gives j > 4. 
[C_3 = 2 log(32A) + 5 ≥ 13.] For 0 ≤ i ≤ l with z_{j−i} ≥ 1 we have Θ_{j−i} ≤ ℓ + DMe^l ≤ ℓ + A/8, so by Lemma 3(iii)
 |P_{j+1} − P_{j−l}| ≤ (l+1)e^{ℓ+A/8} ≤ e^{ℓ+3A/16} on [0,1], (5.3)
as l + 1 ≤ A/(8DM) ≤ A/16 ≤ e^{A/16}. Use Lemma 1′ with F = P_{j−l}, W = w_{j−l+1} = e^{q(1−l)}w, a = A/2, b = 2 log 2, h = (Mw/H)^{1/2}, T = C_3n and R = HA²/(2^{18}Mw).
Note A > D_1M ≥ 60, κM/4 ≤ A/60, u_{j+1}(s) = ℓ + A − κM/4. By (5.3) |F(s)| ≥ e^{u_{j+1}(s)} − e^{ℓ+3A/16} ≥ ½e^{u_{j+1}(s)}.
(α): by (5.1), (5.3) |F(s′)| ≤ 2 exp(u_{j+1}(s) + p(w|s−s′|)) ≤ 4|F(s)| exp(h|s−s′|^{1/2}) on [0,1]. (β): on [0,1]∖E, |F| ≤ e^ℓ + e^{ℓ+3A/16} ≤ 2e^{ℓ+3A/16}, so log|F(s′)| − log|F(s)| ≤
2 log 2 + κM/4 − 13A/16 ≤ −A/2. (γ) as in (c), with log|F(s)| ≥ 0. Conditions on R: b = 2 log 2 ≤ A/32. 16hR^{1/2} = 16A/512 = a/16. WR/2 ≤ A/32 means
 e^{q(l−1)} ≥ HA/(2^{14}M). (5.4)
If l < j, or l = j = ⌊log(A/(8DM))⌋, then A/M ≤ 8De^{l+1}; if l = j, then A/M ≤ C_3De^l. In both cases A/M ≤ 22C_3De^l, and e^{q(l−1)} ≥ e^{(q−2)}·e^{2(l−1)}
≥ e^{q−2}·e^{l} ≥ C_3HDe^{l} (l ≥ 2), so (5.4) holds. 48TR/r = 48C_3nHA²/(2^{18}rMw) ≤ A·48C_3²HD e^{j−qj}/(2^{18}rK) ≤ A/32, and 48R/r ≤ 48HC_3²De^{j−qj}/(2^{18}rK) ≤ ¼. So the
first part of (5.2) holds, and |t−s| ≤ HA²/(Mw) = 2^{18}R gives the second part; the third follows from |t−s| ≤ (r/800)e^{−(q−1)j}.

**(e) Covering.** By (5.2), for every t ∈ Y the interval I_t = [t−C_5R_t, t+C_5R_t] satisfies |Y′ ∩ I_t| ≥ R_t/4 = |I_t|/(8C_5): the points of E ∩ [s−32R, s+32R] have distance ≤ η_j from
t ∈ [r′, 1−r′], so they belong to Y′. The lengths |I_t| are bounded, and by Vitali's covering lemma there are disjoint I_{t_1}, I_{t_2}, … with |Y| ≤ 5Σ|I_{t_k}| ≤ 40C_5Σ|Y′ ∩ I_{t_k}| ≤ 40C_5|Y′|. ∎

### P6. The choice of the level μ
From now on in P6 and P7 we assume, for a contradiction, that **λ_0 ≥ βn**. (Then J ≥ 1, since λ_J = 0.) Let X = [βn/2, βn). For μ ∈ X let
 j_* = j_*(μ) = max{j : λ_j > μ}; so 0 ≤ j_* < J, λ_{j_*} > μ ≥ λ_{j_*+1}; hence z_{j_*} ≥ 1, L_{j_*} = λ_{j_*} > μ and |{t ∈ Ω : u_{j_*}(t) > μ}| > ρ. (6.1)
For j_* < b ≤ J put y_b = y_b(μ) = μ − λ_b (≥ 0) and S_b = S_b(μ) = Σ_{j_*≤i<b, z_i≥1}M_i; S_b ≥ M_{j_*} ≥ 1, and S_b is nondecreasing in b.
Call b ∈ {j_*, …, J−1} with z_b ≥ 1 *bad for μ* if b = j_*, or b > j_* and y_b ≤ C_4M_b; the other b > j_*, b < J, with z_b ≥ 1 are *good for μ* (then y_b > C_4M_b).

**Lemma 5.** There is μ ∈ X such that
 (i) y_b ≥ σ_0S_b for all j_* < b ≤ J;
 (ii) at most 1 + N_0 indices are bad for μ;
 (iii) if b is bad for μ, then λ_{b−i} + C_0z_{b−i} ≤ μ + (D/2)M_be^i for all 0 ≤ i ≤ b with z_{b−i} ≥ 1, and n ≤ DM_be^b.

*Proof.* We show that each condition fails only for μ in a set of measure ≤ βn/16; as 3βn/16 < βn/2 = |X|, this suffices.

(i) Let m = Σ_{i: z_i≥1}M_iδ_{λ_{i+1}}, a measure on [0,∞) of total mass ≤ C_2n. If j_* ≤ i < b, then λ_b ≤ λ_{i+1} ≤ λ_{j_*+1} ≤ μ; so S_b ≤ m([λ_b, μ]). If (i) fails for μ, then there is λ ≤ μ with
m([λ, μ]) > (μ−λ)/σ_0. By the maximal theorem for the finite measure m (every compact subset of the set of these μ is covered by finitely many intervals I with m(I) > |I|/σ_0,
slightly enlarged; choose a subfamily with the same union and multiplicity ≤ 2) the set of these μ has measure ≤ 2σ_0m([0,∞)) ≤ 2σ_0C_2n = βn/16.

(ii) For fixed b with z_b ≥ 1 the set of μ with b > j_*(μ) and y_b(μ) ≤ C_4M_b is contained in [λ_b, λ_b + C_4M_b]. So ∫_X#{b > j_*(μ) : b bad for μ}dμ ≤ C_4ΣM_b ≤ C_2C_4n, and
the set where this number is > N_0 has measure ≤ C_2C_4n/N_0 = βn/16.

(iii) If b is bad for μ, then μ ∈ X_b := [λ_{b+1}, λ_b + C_4M_b] (for b = j_* because λ_{b+1} ≤ μ < λ_b), and |X_b| ≤ (1+C_4)M_b by Lemma 3(ii). For 0 ≤ i ≤ b let
E_{b,i} = λ_{b−i} − λ_{b+1} + C_0z_{b−i}. Call b (with z_b ≥ 1) *poor* if M_b < (2/D)e^{−i}E_{b,i} for some 0 ≤ i ≤ b, or M_b < e^{−b}n/D. By telescoping, Σ_{b≥i}(λ_{b−i} − λ_{b+1}) ≤ (i+1)λ_0 ≤ (i+1)C_1n, so
 Σ_{b poor}M_b ≤ (2/D)Σ_ie^{−i}((i+1)C_1n + 2C_0n) + (n/D)Σ_be^{−b} ≤ (n/D)(5.1C_1 + 6.4C_0 + 1.6) ≤ 15C_1n/D.
So the μ that lie in X_b for some poor b form a set of measure ≤ (1+C_4)·15C_1n/D = βn/16. For the other μ every bad b is not poor, and as μ ≥ λ_{b+1}, for z_{b−i} ≥ 1:
λ_{b−i} + C_0z_{b−i} − μ ≤ E_{b,i} ≤ (D/2)M_be^i, and n ≤ DM_be^b. ∎

### P7. The path from coarse to fine; λ_0 < βn
**Proposition 6.** For n ≥ n(β), every f as in P3 and every centre ω_0: λ_0 < βn.

*Proof.* Suppose λ_0 ≥ βn and take μ from Lemma 5. We define for b = j_*, j_*+1, …, J numbers ℓ_b, r_b and measurable sets Y_b ⊂ [r_b, 1−r_b] with
 u_b > ℓ_b on Y_b. (7.1)
Start: ℓ_{j_*} = μ, r_{j_*} = 2r, Y_{j_*} = {t ∈ Ω : u_{j_*}(t) > μ}; |Y_{j_*}| > ρ by (6.1). Let (ℓ_b, r_b, Y_b) be defined, b < J, and put H_b = μ − ℓ_b. The induction hypothesis is
 H_b ≤ y_b/4 if b > j_*, (H_{j_*} = 0), and r ≤ r_b ≤ 2r. (7.2)
By (7.2) ℓ_b ≥ μ − μ/4 > 0 (as y_b ≤ μ).
 – *z_b = 0:* P_{b+1} = P_b; put ℓ_{b+1} = ℓ_b, r_{b+1} = r_b, Y_{b+1} = Y_b.
 – *b good:* Θ_b = λ_b + C_0z_b ≤ μ − y_b + C_0M_b ≤ μ − ¾y_b, because C_0M_b < C_0y_b/C_4 ≤ y_b/4; so Θ_b ≤ ℓ_b + H_b − ¾y_b ≤ ℓ_b − y_b/2. On Y_b
 |P_{b+1}| ≥ |P_b| − e^{Θ_b} > e^{ℓ_b}(1 − e^{−y_b/2}) ≥ exp(ℓ_b − 2e^{−y_b/2}), as y_b > C_4 ≥ 4. Put ℓ_{b+1} = ℓ_b − 2e^{−y_b/2}, r_{b+1} = r_b, Y_{b+1} = Y_b.
 – *b bad:* Lemma 4 applies with j = b, ℓ = ℓ_b, r′ = r_b, Y = Y_b. Indeed by Lemma 5(iii) Θ_{b−i} ≤ μ + (D/2)M_be^i = ℓ_b + H_b + (D/2)M_be^i ≤ ℓ_b + DM_be^i, because H_b = 0 or H_b ≤ y_b/4 ≤ C_4M_b/4 ≤
 (D/2)M_b; and n ≤ DM_be^b. Put ℓ_{b+1} = ℓ_b − κM_b, r_{b+1} = r_b − η_b and let Y_{b+1} = Y′ be the set of Lemma 4; |Y_{b+1}| ≥ c|Y_b|.
In all cases (7.1) holds for b+1. r_{b+1} ≥ 2r − Σ_jη_j ≥ 2r − (r/8)/(1 − e^{−3}) ≥ r. It remains to see that H_{b+1} ≤ y_{b+1}/4. The bad steps before b+1 contribute at most
κS_{b+1} ≤ (κ/σ_0)y_{b+1} = y_{b+1}/8 by Lemma 5(i). The good steps i < b+1 contribute Σ2e^{−y_i/2}. For the k-th good index i (k = 1, 2, …) y_i > C_4M_i ≥ C_4 and y_i ≥ σ_0S_i ≥ σ_0k (S_i contains
M_{j_*} and the M's of the k−1 earlier good indices, all ≥ 1); so y_i ≥ (C_4 + σ_0k)/2 and the contribution is at most
2e^{−C_4/4}Σ_{k≥1}e^{−σ_0k/4} ≤ (8/σ_0)e^{−C_4/4} ≤ σ_0/8 ≤ σ_0S_{b+1}/8 ≤ y_{b+1}/8, since C_4 ≥ 8 log(8/σ_0). Together H_{b+1} ≤ y_{b+1}/4, and the induction is complete.

At b = J we have |f| = |P_J| > e^{ℓ_J} > 1 on Y_J ⊂ [r, 1−r], so Y_J ⊂ G. The set was changed only at bad indices, whose number is ≤ 1 + N_0. So |G| ≥ |Y_J| ≥ c^{1+N_0}ρ = 2x(β),
which contradicts |G| ≤ x(β). ∎

### P8. The coarsest scale, all centres, the ends of I: end of the proof of Theorem 1
**Lemma 7.** For every centre ω_0: |P_0| ≤ e^{2βn} on [3r, 1−3r].

*Proof.* Suppose u_0(t) > 2βn for some t ∈ [3r, 1−3r]. Let h = C_1n(2/r)^{1/2} and let s maximize u_0(s) − h|s−t|^{1/2} over [0,1]. Then h|s−t|^{1/2} ≤ u_0(s) − u_0(t) < C_1n, so
|s−t| < r/2 and s ∈ [5r/2, 1−5r/2]; u_0(s) > 2βn; and u_0(s′) ≤ u_0(s) + h|s−s′|^{1/2} for s′ ∈ [0,1]. Let E = {s′ ∈ [0,1] : |s′−s| ≥ r/2 or u_0(s′) > βn}. Apply Lemma 1′ with
F = P_0, W = w_1 = Ke^qn, a = βn, b = 0, T = C_3n (as in (c) above) and R = R_0. The conditions hold: WR_0/2 ≤ βn/16; 16hR_0^{1/2} = 16C_1n(2R_0/r)^{1/2} ≤ 16C_1nβ/(2^8C_3) ≤ βn/16;
48C_3nR_0/r ≤ 48β²n/(2^{17}C_3) ≤ βn/16; 48R_0/r ≤ ¼. As 32R_0 < r/2, the set E ∩ [s−32R_0, s+32R_0] lies in {s′ ∈ Ω : u_0(s′) > βn}, which by Proposition 6 (βn > λ_0) and
Lemma 3(ii) has measure ≤ ρ ≤ R_0/5. But Lemma 1′ gives ≥ R_0/4. Contradiction. ∎

**All centres.** Let χ(τ) = (sin τ/(πτ))·b_N(τ). Its symbol is χ̂ = 1_{[−1,1]} ∗ β_N; it is supported in [−5/4, 5/4], and Σ_{v∈ℤ}χ̂(ω − 2v) = 1 for all ω (β_N has a bounded density, so χ̂ is
continuous and the endpoints of the intervals do not matter). |χ| ≤ min(1, 1/|τ|)|b_N|, and by (2.1) with M = N
 ‖χ‖_1 ≤ 2 + 2∫_1^{HN}dτ/τ + 2∫_{HN}^∞exp(κN/32 − (2Nτ/H)^{1/2})dτ/τ ≤ 6 + 2 log(2Hn). (8.1)
(In the last integral put τ = HNy², y ≥ 1; it is 4∫_1^∞exp(N(κ/32 − √2y))dy/y ≤ 4.) With w_0 = Kn let f^{[v]}(t) = Σ_ωc_ωχ̂(ω/w_0 − 2v)e^{iωt}. Then f = Σ_vf^{[v]}, and at most 2n of the f^{[v]}
are not identically zero, because each ω lies in at most two of the intervals 2vw_0 + [−5w_0/4, 5w_0/4]. Fix v and take the centre ω_0 = 2vw_0 in P4. By Lemma 3(i) m_0(ω−ω_0) = 1 where
χ̂((ω−ω_0)/w_0) ≠ 0, so e^{−iω_0t}f^{[v]}(t) = ∫w_0χ(w_0τ)P_0(t−τ)dτ. For t ∈ [4r, 1−4r] the part |τ| < r is at most ‖χ‖_1e^{2βn} by Lemma 7, and the part |τ| ≥ r is by Lemma 3(i) and
(3.1) at most ∫w_0e^{−7n}(2+|τ|)^{−2}dτ ≤ Kne^{−7n} ≤ 1 **(n2)**. Summing over v,
 sup_{[4r,1−4r]}|f| ≤ 2n((6 + 2 log(2Hn))e^{2βn} + 1) ≤ e^{3βn} **(n3)**. (8.2)

**The ends.** Let 0 ≤ t < 4r. The function g(y) = f(t + (1−8r)y) is a sum of n exponentials with imaginary exponents, and with a = (4r−t)/(1−8r) ∈ (0, 8r] ⊂ (0,1] the interval [a, a+1]
corresponds to [4r, 1−4r]. (H) and (8.2) give |f(t)| = |g(0)| ≤ 30n²e^{6n√(8r)}e^{3βn}. By reflection the same holds for 1−4r < t ≤ 1. As 6√(8r) = β/2 and 30n² ≤ e^{βn/2} **(n4)**,
 sup_I|f| ≤ e^{4βn}. This proves Theorem 1 (even with 4β in place of 5β). ∎

### P9. Problem N234
**Theorem 2.** There are a function B : (0,1) → (0,∞) with B(x) → 0 as x → 0+ and a sequence ε_n → 0 such that for all n ≥ 1, all P(t) = Σ_{k≤n}c_ke^{iρ_kt} (ρ_k ∈ ℝ, c_k ∈ ℂ) and all
measurable G ⊂ I with 0 < |G| < 1: sup_{I∖G}|P| ≥ e^{−B(|G|)n − ε_nn} sup_I|P|.

*Proof.* Let a_n(x) = sup log(sup_I|P|/sup_{I∖G}|P|) over all P ≢ 0 with at most n terms and all measurable G ⊂ I with |G| ≤ x; by (N) 0 ≤ a_n(x) ≤ n log(A/(1−x)), and a_n is nondecreasing in x. Let β_k = 2^{−k}, x_k = x(β_k), n_k = n(β_k), k ≥ 1; making x_k smaller and n_k larger we may assume 1 > x_1 > x_2 > … → 0 and
n_1 < n_2 < …, and A ≥ e^5 in (N), so that the following B is nondecreasing. Put B(x) = 5β_k for x_{k+1} < x ≤ x_k, and B(x) = log(A/(1−x)) for x_1 < x < 1. Let k(n) = max{k : n_k ≤ n} for n ≥ n_1, ε_n = 5β_{k(n)} for n ≥ n_1 and ε_n = log(A/(1−x_1)) for
n < n_1. Then ε_n → 0. Let x_{k+1} < x ≤ x_k. If n ≥ n_k, then a_n(x) ≤ 5β_kn = B(x)n. If n_1 ≤ n < n_k, then k(n) < k, so x ≤ x_{k(n)} and a_n(x) ≤ 5β_{k(n)}n = ε_nn. If n < n_1, then
a_n(x) ≤ a_n(x_1) ≤ ε_nn. For x > x_1 use (N). So a_n(x) ≤ (B(x) + ε_n)n in all cases. ∎

### P10. The L^q form and the rate
*Proof of Corollary 3.* For n-term sums sup_I|P| ≤ (πn/2)‖P‖_{L²(I)} (**(Ni)**: Erdélyi 2017, Theorem 2.1.3). By Hölder (|I| = 1) if q ≥ 2, and by ‖P‖_2² ≤ sup_I|P|^{2−q}‖P‖_q^q if q < 2, we get
sup_I|P| ≤ N_q‖P‖_{L^q(I)} with N_q = (πn/2)^{max(1,2/q)}. Let |G| < 1/2. If |G| ≤ 1/(2N_q^q), then ∫_G|P|^q ≤ |G|N_q^q∫_I|P|^q ≤ ½∫_I|P|^q, so ‖P‖_{L^q(I)} ≤ 2^{1/q}‖P‖_{L^q(I∖G)}. Otherwise
put m = ‖P‖_{L^q(I∖G)} and G′ = {t ∈ I∖G : |P(t)| > |G|^{−1/q}m}; then |G′| ≤ |G| and |P| ≤ |G|^{−1/q}m off G ∪ G′. Theorem 2 (B is nondecreasing) gives
‖P‖_{L^q(I)} ≤ sup_I|P| ≤ e^{B(2|G|)n+ε_nn}|G|^{−1/q}m ≤ e^{B(2|G|)n+ε_nn}·2^{1/q}N_q·m, and log(2^{1/q}N_q) = o(n). ∎

*Rate.* As β → 0, the constants of P3 satisfy: 1/σ_0, 1/κ ≤ C/β; H, D, D_1 are ≤ Cβ^{−C}; C_4 ≤ C log(e/β); N_0 ≤ Cβ^{−1}log(e/β); q ≤ C/β (the condition 1 + C_6/(q−3) ≤ e^{κ/16} is the
decisive one); log K ≤ C log(e/β); log(1/c) = log(40C_5) ≤ C/β; log(1/ρ) ≤ C/β. So log(1/x(β)) = (1+N_0)log(1/c) + log(2/ρ) ≤ Cβ^{−2}log(e/β). Solving for β gives the Remark. ∎

## What stays open (bearing on the sheet)
* The question of the sheet N234 is answered: YES. Theorem 2 is the "precise restatement" on the sheet with ε_n replaced by ε_nn; no restriction on the frequencies, on the
 structure of E or on the relation between |E|, n and the spread. All cases (i)–(viii) of the sheet are contained in it as far as the existence of B is concerned; their better
 rates (B ≍ √x for one interval, Cx in the middle of I, powers of |E| for spread o(n/|E|²)) are not.
* Open: the order of the best B. Known: B(x) ≥ 2√x(1+o(1)) (Chebyshev polynomials) and now B(x) ≤ C(log log(1/x)/log(1/x))^{1/2}. The conjecture on the sheet, B ≍ √x, is not
 touched. The loss comes from the number C log(1/β)/β of bad steps, each of which costs a factor e^{−C/β} in measure.
* Corollary 3 is the L^q form asked for in the closing remark (i) of Nazarov's 1995 preprint (sets close to the whole interval, arbitrary real frequencies), with B(2|G|) in place of C|G|.
* Problem N129 (sharp constant A) is not affected.
* Complex exponents: the proof uses real frequencies in Lemma 1 and in the filters; the case Re λ_j ≠ 0 was not studied.

## Literature
*Sources used.* F. L. Nazarov, Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type, St. Petersburg Math. J. 5
(1994), 663–717 (Russian original 1993), Theorem 1.5. G. Halász, On the first and second main theorem in Turán's theory of power sums, in: Studies in Pure Mathematics, Birkhäuser 1983,
259–269, Theorem 1. T. Erdélyi, Inequalities for exponential sums, Sb. Math. 208 (2017), 433–464, Theorem 2.1.3 (only for Corollary 3). All three are quoted from the sheet N234 and
from earlier files of this project, where the statements were compared with the originals; the originals were not opened again today.

*Search for an earlier solution* (29 December 2026; web search and the arXiv interface; terms: Turán lemma, Turán–Nazarov, Remez + exponential sums, exponential polynomials + measurable
or small measure, sparse Fourier + outliers, "variant of Turan's lemma"): nothing with B(0+) = 0 for general sets. Closest: O. Friedland, arXiv:2606.24823 (constant C in place of 316, no gain
for small exceptional sets); J. Yu, S. Huang, arXiv:2607.17505 (sets of small Hausdorff content); R. Zhang, arXiv:2607.10501, and Halász 1983 (exceptional interval); P. Borwein, T. Erdélyi,
Math. Ann. 316 (2000) (real exponents, exponent Cns at the centre); X. Chen, A. De, arXiv:1907.04274 (outliers); F. Nazarov 2000 (circle). The sweeps of this project
(`catalog/recheck/sweep_2026_12_29_older/notes_A.md` and earlier ones) also report nothing.

**Verdict:** no earlier solution found; the result appears to be new. *Credit.* The question, the measurable Turán lemma and the periodic theorem are Nazarov's; the end-point estimate is Halász's.
The ingredients of the proof (de la Vallée-Poussin type filters, products of sinc functions as in constructions around the Beurling–Malliavin theorem, penalized maximal points, area
means of subharmonic functions, covering lemma) are standard; the scheme "high level sets persist except in C(β) steps" with recursively chosen filters is the new part.

## Steps to attack (hardest first)
1. **Lemma 4, part (d)** (the maximum of |P_{j+1}| near t is much higher than the level): comparison with the coarser sum P_{j−l}, the choice of l, inequality (5.4), the case l = j, where the
 second half of (G), n ≤ DM_je^j, is needed.
2. **Lemma 4, part (a):** the same number M_j occurs in the decay of the filter ν_j, in the penalty p and in the loss κM_j. This is why M_j must be ≥ the jump λ_j − λ_{j+1} and why it is chosen
 by the intermediate value theorem in P4 (the jump depends on the filter). Check the continuity of the quantile, (4.1), and ΣM_j ≤ C_2n.
3. **Order of the constants (P3):** c must not depend on ρ, J, n, f, ω_0; q and K are chosen before ρ. In particular C_5 depends on q, but N_0 does not depend on q, K, c, ρ.
4. **Lemma 5:** (i) maximal theorem for the measure m; (iii) telescoping and "poor" indices. The three exceptional sets of levels must have total measure < |X| = βn/2.
5. **Induction (7.2)**, H_b ≤ y_b/4: bad steps through (i), good steps through y_i ≥ max(C_4, σ_0k).
6. **Lemma 3(iii):** P_{j+1} − P_j has ≤ z_j terms and is ≤ 2e^{λ_j} off a set of measure 2ρ; then (N) on the whole of [0,1].
7. **P8:** Lemma 7 (type w_1 = Ke^qn against the measure ρ < R_0/4), the decomposition into ≤ 2n pieces, and (H) at the ends.
8. The a priori growth (4A(1+|t|))^n outside I and the tail estimate (3.1) (this is what forces w_0 = Kn with large K).

## Proposed sheet text
```latex
\textbf{Answer: yes} (claimed, audit pending).
\begin{theorem*}
For every $\beta\in(0,1)$ there are $x(\beta)>0$ and $n(\beta)$ such that for all $n\ge n(\beta)$, all $P(t)=\sum_{k=1}^nc_ke^{i\rho_kt}$ with
$c_k\in\C$, $\rho_k\in\R$, and all measurable $E\subset I=[0,1]$ with $|E|\le x(\beta)$,
\[ \sup_I|P|\ \le\ e^{5\beta n}\,\sup_{I\setminus E}|P| . \]
Consequently there are a nondecreasing function $B:(0,1)\to(0,\infty)$ with $B(0+)=0$ and a sequence $\epsilon_n=o(n)$, independent of $P$ and $E$, with
$\sup_{I\setminus E}|P|\ge e^{-B(|E|)n-\epsilon_n}\sup_I|P|$ for all $n$, $P$ and all measurable $E\subset I$ with $|E|<1$. The proof gives
$\limsup_{n\to\infty}\frac1n\log\sup\frac{\sup_I|P|}{\sup_{I\setminus E}|P|}\le C\bigl(\frac{\log\log(1/x)}{\log(1/x)}\bigr)^{1/2}$ for $|E|\le x\le\frac1{10}$. The same holds with
$L^q$ norms, $0<q<\infty$, with $B(2|E|)$ in place of $B(|E|)$.
\end{theorem*}
\noindent\emph{Idea of the proof.} Let $\sup_{I\setminus E}|P|=1$. Fix a centre on the frequency axis and let $P_j$ be the part of $P$ with frequencies at
distance at most about $w_j=Kne^{qj}$ from it, obtained successively, from fine to coarse, by convolution with filters whose $L^1$ norm is close to $1$. Let $\lambda_j$ be the
largest of the levels that $\log|P_i|$, $i\ge j$, exceeds only on a set of a fixed small measure $\varrho$. Then $P_{j+1}-P_j$ has $z_j$ terms, $\sum z_j\le2n$, and by
Nazarov's lemma it is at most $e^{\lambda_j+Cz_j}$ on all of $I$. So the set where $|P_j|>e^\mu$ passes to the next finer scale almost unchanged if $\mu\ge\lambda_j+CM_j$; here
$M_j$ is the maximum, up to constants, of $z_j$ and $\lambda_j-\lambda_{j+1}$, and $\sum M_j\le Cn$. If this is not so, a local lemma (filters with decay adapted to $M_j$, penalized maximal points, the
mean value inequality for $\log|P_j|$) shows that the set keeps at least a fixed proportion of its measure while the level drops by $\kappa M_j$. By averaging over $\mu$, for most
$\mu\in[\frac{\beta n}2,\beta n]$ this second case occurs at most $C(\beta)$ times. If $\lambda_0\ge\beta n$, it follows that $\{|P|>1\}$ has measure at least $x(\beta)$, a contradiction
for $|E|<x(\beta)$. So $\lambda_0<\beta n$; since $P_0$ has exponential type $C(\beta)n$, it is at most $e^{2\beta n}$ inside $I$, for every centre. $P$ is a combination of at most $2n$
such pieces, and at the ends of $I$ the theorem of Hal\'asz \cite[Theorem~1]{Hal83} is used.

\noindent\emph{Open:} the order of the best $B$; the lower bound is $B(x)\ge2\sqrt x\,(1+o(1))$.
```
