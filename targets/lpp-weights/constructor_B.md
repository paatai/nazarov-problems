# Constructor B (second pass) — lpp-weights, N211: Lemma (M) under a heavy lower tail

Status: complete written proofs of (M) and (M′) (sections 2–6), hence of (T1) and (T2) under the hypotheses of Question
q:lower (section 7). Nothing here is audited yet. Numerical checks are in section 8; claims ledger in section 10.

References to the paper are to `paper/lpp-weights/main.tex` (labels lem:chernoff, rem:reduction, cor:turns, …).
Notation is that of the paper: ‖·‖ is the ℓ¹ norm, C_β = {x ∈ ℤ_+^d : x_i ≤ (1−β)‖x‖ ∀i}, Π^{(x)}_max, Π^{(n)}_max,
turn_π, H(s) = −s ln s − (1−s) ln(1−s), and Σ_{k ≤ sM} C(M,k) ≤ e^{M H(s)} for 0 < s ≤ ½.

## 0. Openness re-check (Step 0, 2026-12-08)

- Web search ("number of maximal paths directed last-passage percolation countable unbounded weights", "maximal paths
  last-passage percolation exponentially many heavy-tailed weights"): only DKNPS itself and unrelated papers
  (Hambly–Martin heavy tails; a November 2026 preprint on the LPP shape function).
- OpenAlex, works citing DKNPS (W2783902639): 6 works (FPP shape fluctuations 2020; paths in oriented percolation 2022;
  shortest paths in graphs 2023; Kesten's work 2021; continuum directed FPP 2021; adsorption transition 2021). None treats
  countable or unbounded weights or the lower tail.
- arXiv API (abstract contains "maximal paths" and "percolation", newest first): nothing relevant after 2018.

Verdict: still open as far as these searches show; nothing newer than 2026-12-06. Proceeding.

## 1. Results (summary)

Standing hypotheses of sections 2–6 (**H**): d ≥ 2; (ω_z)_{z∈ℤ^d} i.i.d. with a non-degenerate law,
E e^{t_0 ω_0^+} < ∞ for some t_0 > 0, and E ω_0^- < ∞. *Atomicity is not used in sections 2–6.*

- **Theorem 5.1 = Lemma (M)** [proved, §5]. Under (H), for every β ∈ (0,1) there are κ ∈ (0,½] and n_0 such that
  P(∃ π ∈ Π^{(x)}_max with |turn_π| < κ‖x‖) ≤ e^{−κ‖x‖} for all x ∈ C_β with ‖x‖ ≥ n_0.
- **Theorem 6.1 = (M′)** [proved, §6]. Under (H), there are β ∈ (0, 1/8] and n_0 such that
  P(some π ∈ Π^{(n)}_max ends outside C_β) ≤ e^{−βn} for n ≥ n_0.
- **Corollary 7.1** [proved, §7; uses Remark rem:reduction of the paper, whose inspection claim I re-checked line by line in
  §7]. If moreover the law is purely atomic, then (T1) and (T2) hold. **So Question q:lower has a positive answer.**
- **Corollary 7.2** [proved, §7]. For purely atomic non-degenerate laws with E|ω_0| < ∞, each of (T1), (T2) holds if and
  only if E e^{t ω_0^+} < ∞ for some t > 0 (the lower exponential moment in Corollary cor:iff can be dropped).

**Mechanism.** Fix a path π with few turns (union bound over such paths at the end). Partition the directions into
A = {i_0} and B = the rest and look at the *profile* g(h) = #A-steps − #B-steps among the first h steps of π. Every
horizontal chord of the graph of g (two times s < t with g(s) = g(t) = w and g on one side of w in between) carries a
*zigzag family*: the 2^{L/2−1} paths from π_s to π_t that interleave the B-steps and A-steps of π[s,t] alternately, with an
independent switch at every other turn. These paths avoid π, the families of chords whose heights are congruent mod 3 are
pairwise disjoint, and each family beats the corresponding portion of π by about (Δ/2)·(length) on average, where
Δ = ½E|ω_0 − ω_0′|. The heavy lower tail is handled family by family with Markov's inequality on the truncated deficit
(−K − ω)^+, which only needs E ω^- < ∞. So, given the weights on π, each family loses independently with probability at most
a small constant η, and the number of usable chords is at least c(β)‖x‖ no matter how few turns π has. This gives
P(π maximal) ≤ e^{−c(β)‖x‖} with c(β) independent of κ, which beats the e^{H(κ)‖x‖} paths with κ‖x‖ turns.

**Why the recorded obstruction is bypassed.** The recorded local comparison used straight parallel detours, which have the
same mean weight as the run and give only a persistence probability ≈ ℓ^{−1/2} per run. Here the competitors are zigzags,
with a positive mean advantage per site. A straight run of length ℓ in π crosses about ℓ heights of g, so it lies under or
above about ℓ chords, and its cost is about η^{cℓ}: exponential in the run length, as the obstruction requires. The comparison
is relative: only the weights on π and on sites off π enter, never an absolute lower bound for W^{(x)}_max (which is false
under heavy lower tails).

## 2. The profile of a path; chords and zigzag families (deterministic)

Let π = (π_0, …, π_N) be a directed path, u_h = π_h − π_{h−1} ∈ {e_1, …, e_d} (1 ≤ h ≤ N) its steps, and
turn_π = {π_h : 0 < h < N, u_{h+1} ≠ u_h}. Fix a partition {1,…,d} = A ⊔ B with A, B ≠ ∅, write "u ∈ A" if u = e_i
with i ∈ A, and put
  φ(z) = Σ_{i∈A} z_i − Σ_{i∈B} z_i,   g(h) = φ(π_h) − φ(π_0)   (0 ≤ h ≤ N).
Then g(0) = 0 and g(h) − g(h−1) = +1 if u_h ∈ A, −1 if u_h ∈ B. Let a, b be the numbers of A-steps and B-steps (a + b = N).
Two sites on the same level ‖·‖ with different values of φ are distinct; sites on different levels are distinct.

**Definition 2.0 (chords).** A *lower chord* is a pair (s,t), 0 ≤ s < t ≤ N, with g(s) = g(t) =: w and g(h) > w for all
s < h < t; an *upper chord* is the same with g(h) < w. The integer w is its *height*, L = t − s its *length*. Since g moves by
±1, L is even and L ≥ 2; for a lower chord u_{s+1} ∈ A and u_t ∈ B, for an upper chord u_{s+1} ∈ B and u_t ∈ A.

**Lemma 2.1 (number of chords).** (a) Distinct chords (lower or upper) have distinct right ends t.
(b) The number of chords is N − (max g − min g) ≥ min(a, b).

*Proof.* (a) If (s,t) is a lower chord then u_t ∈ B; if it is an upper chord then u_t ∈ A; so t determines the type. Given t
and the type, w = g(t), and s = max{h < t : g(h) = w} because g ≠ w on (s,t). So t determines the chord.
(b) Let t be such that u_t ∈ B and put w = g(t), so g(t−1) = w+1. *Claim: t is the right end of a lower chord iff
w ≥ min_{h ≤ t−1} g(h).* If w ≥ min_{h≤t−1} g(h), the values of g on {0,…,t−1} form an integer interval (±1 steps) that
contains min_{h≤t−1} g ≤ w and g(t−1) = w+1, so S = {h ≤ t−1 : g(h) = w} ≠ ∅; let s = max S. For s < h ≤ t−1 we have
g(h) ≠ w, and if g(h) < w for such an h, the ±1 walk from h to t−1 (where g = w+1) would take the value w after s, a
contradiction; so g > w on (s,t) and (s,t) is a lower chord. Conversely, the left end s < t of a lower chord ending at t has
g(s) = w, so w ≥ min_{h≤t−1} g. The B-steps with w < min_{h≤t−1} g(h) are exactly the steps at which the running minimum
r_t = min_{h≤t} g(h) decreases; it then decreases by exactly 1, and r_0 = 0, r_N = min g, so there are −min g of them. By (a)
and the claim, the number of lower chords is b + min g. Symmetrically the number of upper chords is a − max g, and the total
is N − (max g − min g). Finally, if min g is attained at h_1 and max g at h_2, then max g − min g = |g(h_2) − g(h_1)| is at
most the number of A-steps (if h_1 < h_2) or of B-steps (if h_2 < h_1) between them, so max g − min g ≤ max(a,b), and
N − max(a,b) = min(a,b). ∎

**Lemma 2.2 (short chords).** For every integer m ≥ 2 the number of chords of length < m is at most ⌊(m−1)/2⌋·|turn_π|.

*Proof.* Let (s,t) be a lower chord of height w and length L < m, and let h be the smallest index in [s,t] at which g
attains max_{[s,t]} g. Then s < h < t (as g(s) = g(t) = w < max), g(h−1) < g(h) (by minimality of h, or because h−1 = s), and
g(h+1) ≤ g(h); with ±1 steps, u_h ∈ A and u_{h+1} ∈ B. So u_h ≠ u_{h+1}, π_h ∈ turn_π, and h is a strict local maximum of g.
Assign (s,t) to h. If two lower chords (s,t), (s′,t′) of the same height w both contain h in their open intervals and s < s′,
then s < s′ < h < t, so g(s′) > w, contradicting g(s′) = w; hence s = s′, and then t = t′ = min{h′ > s : g(h′) = w}. So the
lower chords assigned to h have distinct heights, and these satisfy 1 ≤ g(h) − w ≤ min(h−s, t−h) ≤ L/2 ≤ (m−1)/2. Hence at
most ⌊(m−1)/2⌋ short lower chords are assigned to h. Upper chords are assigned in the same way to strict local minima of g. A
turn is a strict local maximum, a strict local minimum, or neither, so it receives chords of at most one type. ∎

**Definition 2.3 (zigzag families).** Let (s,t) be a lower chord of height w and length L. Let α_1, …, α_{L/2} be the
A-steps and β_1, …, β_{L/2} the B-steps among u_{s+1}, …, u_t, each in their order (there are L/2 of each since
g(t) = g(s)). Put σ_0 = π_s and, for 1 ≤ k ≤ L,
  σ_k = σ_{k−1} + β_{(k+1)/2} (k odd),   σ_k = σ_{k−1} + α_{k/2} (k even),
so that the steps of σ are β_1, α_1, β_2, α_2, …, β_{L/2}, α_{L/2}. Let J = {2, 4, …, L−2} and, for k ∈ J,
σ_k^* = σ_{k−1} + β_{k/2+1} = σ_{k−1} + σ_{k+1} − σ_k. The *family* 𝓕(s,t) is the set of the 2^{|J|} sequences obtained from
(σ_0, …, σ_L) by replacing σ_k with σ_k^* for k in an arbitrary subset of J, and the *site set* is
  F(s,t) = {σ_1, …, σ_{L−1}} ∪ {σ_k^* : k ∈ J},   |F(s,t)| = (L−1) + (L/2 − 1) = 3L/2 − 2.
For an upper chord the definition is the same with the roles of A and B exchanged (the steps are α_1, β_1, α_2, β_2, …).

**Lemma 2.4 (properties of the families).** Let (s,t) be a lower chord of height w and length L.
(a) Every member of 𝓕(s,t) is a directed path from π_s to π_t with L steps. Replacing π_{s+1}, …, π_{t−1} in π by the
interior sites of a member gives a directed path with the same endpoints as π.
(b) ‖σ_k‖ = ‖σ_k^*‖ = ‖π_s‖ + k; φ(σ_k) − φ(π_0) equals w − 1 for odd k and w for even k, and φ(σ_k^*) − φ(π_0) = w − 2.
Hence the 3L/2 − 2 sites of F(s,t) are pairwise distinct, they lie on the levels of π_{s+1}, …, π_{t−1}, and
F(s,t) ∩ π = ∅.
(c) If (s′,t′) ≠ (s,t) is another chord (lower or upper) whose height w′ satisfies w′ ≡ w (mod 3), then
F(s,t) ∩ F(s′,t′) = ∅.
For an upper chord the same holds with w − 1, w − 2 replaced by w + 1, w + 2.

*Proof.* (a) Σ_k α_k + Σ_k β_k = π_t − π_s, so σ is a directed path from π_s to π_t. For k ∈ J,
σ_k^* − σ_{k−1} = β_{k/2+1} and σ_{k+1} − σ_k^* = σ_{k+1} − σ_{k−1} − β_{k/2+1} = α_{k/2} are unit steps. Elements of J are even,
so the neighbours σ_{k±1} (odd indices) of a replaced site are never replaced, and every member is a directed path from π_s
to π_t. Splicing it into π between π_s and π_t gives a directed path with the endpoints of π.
(b) φ(β_k) = −1 and φ(α_k) = +1, and φ(σ_0) − φ(π_0) = g(s) = w; the values alternate w−1, w, …; for k ∈ J,
φ(σ_k^*) = φ(σ_{k−1}) − 1. Sites on different levels are distinct; on level ‖π_s‖ + k with k even the two sites σ_k, σ_k^*
have φ-values w and w−2. The sites of F(s,t) lie on the levels ‖π_0‖ + h with s < h < t, where π_h has
φ(π_h) − φ(π_0) = g(h) ≥ w+1 > w; so none of them is a site of π.
(c) F(s,t) lies on the levels ‖π_0‖ + h with h ∈ I = {s+1,…,t−1}, with relative φ-values in V = {w−2, w−1, w}; F(s′,t′)
lies on the levels from I′ = {s′+1,…,t′−1}, with relative φ-values in V′ = {w′−2, w′−1, w′} (lower) or {w′, w′+1, w′+2}
(upper). If I ∩ I′ = ∅ the level sets are disjoint. Let h ∈ I ∩ I′. If (s′,t′) is lower, then w′ ≠ w: otherwise the argument
of Lemma 2.2 (two lower chords of the same height whose open intervals meet coincide) gives (s′,t′) = (s,t). So |w − w′| ≥ 3
and V ∩ V′ = ∅. If (s′,t′) is upper, then w + 1 ≤ g(h) ≤ w′ − 1, so max V = w < w′ = min V′. ∎

**Definition 2.5 (half-chords, for point-to-anywhere paths).** Let A = {i}, B = {1,…,d}∖{i}, fix j ≠ i, and assume
g(N) ≥ 1. For an integer w with 0 ≤ w ≤ g(N) − 1 put s_w = max{h ≤ N : g(h) = w} (it exists because g(0) = 0 ≤ w < g(N)
and g moves by ±1) and L_w = N − s_w. Let σ_0 = π_{s_w} and σ_k = σ_{k−1} + e_j for odd k, σ_k = σ_{k−1} + e_i for even k
(1 ≤ k ≤ L_w); for k ∈ J_w = {even k : 2 ≤ k ≤ L_w − 1} let σ_k^* = σ_{k−1} + e_j. The family 𝓗(w) consists of the sequences
obtained by replacing σ_k with σ_k^* for k in any subset of J_w, and H(w) = {σ_1, …, σ_{L_w}} ∪ {σ_k^* : k ∈ J_w},
|H(w)| = L_w + ⌊(L_w − 1)/2⌋ ≤ 3L_w/2.

**Lemma 2.6 (half-chords).** (a) g(h) > w for s_w < h ≤ N; L_w ≥ g(N) − w; w ↦ s_w is injective.
(b) Every member of 𝓗(w) is a directed path with L_w steps starting at π_{s_w}, and (π_0, …, π_{s_w}) followed by its
sites σ_1, …, σ_{L_w} is a directed path with N steps starting at π_0.
(c) H(w) ∩ π = ∅, and H(w) ∩ H(w′) = ∅ whenever w ≠ w′ and w ≡ w′ (mod 3).

*Proof.* (a) If g(h) ≤ w for some h ∈ (s_w, N], then g(h) < w (by maximality of s_w), and the walk from h to N, where
g(N) > w, would take the value w after s_w. L_w = N − s_w ≥ g(N) − g(s_w). Injectivity: g(s_w) = w.
(b) As in Lemma 2.4(a) (e_i ≠ e_j, the switches swap two consecutive steps e_j, e_i, and elements of J_w are even).
(c) Relative φ-values of H(w) lie in {w−2, w−1, w} (φ(e_j) = −1, φ(e_i) = +1), on the levels of π_h, s_w < h ≤ N, where
g(h) ≥ w+1. Different w ≡ w′ (mod 3) give disjoint φ-ranges. ∎

All statements of this section were also machine-checked on random paths (section 8, N1).

## 3. One fixed path: atypical intervals are sparse

**Lemma 3.1 (Chernoff; paper, Lemma lem:chernoff).** (i) If E e^{t_0ξ^+} < ∞ and E|ξ| < ∞, then for every τ > 0 there
is c_+(τ) > 0 such that, for i.i.d. copies ξ_1, ξ_2, … of ξ and every k ≥ 1, P(Σ_{i=1}^k (ξ_i − Eξ) ≥ τk) ≤ e^{−c_+(τ)k}.
(ii) If E e^{t_0|ξ|} < ∞, then for every τ > 0 there is c(τ) > 0, depending only on τ and the law of ξ, such that for every
k ≥ 1 and independent X_1, …, X_k, each distributed as ξ or as max(ξ, ξ′) (ξ′ an independent copy),
P(Σ_{i=1}^k (X_i − EX_i) ≤ −τk) ≤ e^{−c(τ)k}.
*Source.* (i) is the last statement of lem:chernoff and (ii) is its second bound, both applied with the law of ξ in place
of the law of ω_0. Both proofs are non-asymptotic (Markov's inequality at one fixed λ > 0), so the bounds hold for every
k ≥ 1.

**Lemma 3.2 (sparse atypical intervals).** Let ξ_1, …, ξ_M be i.i.d. copies of ξ as in Lemma 3.1(i), let τ > 0 and
c_+ = c_+(τ). Call a non-empty integer interval I ⊂ {1, …, M} *atypical* if Σ_{i∈I} ξ_i ≥ (Eξ + τ)|I|. Let ε ∈ (0,1] and let
m ≥ 2 be an integer with H(1/m) ≤ c_+ε/8. Let U be the union of all atypical intervals of length at least m. Then for every
M ≥ 1,
  P(|U| ≥ εM) ≤ e^{−c_+εM/4}.

*Proof.* *Disjoint subfamily.* Suppose |U| ≥ εM. Let 𝓘′ be a minimal subfamily of the (finite) family of atypical intervals
of length ≥ m with the same union U. No interval of 𝓘′ contains another, so we can list 𝓘′ as I_1 = [a_1,b_1], I_2, … with
a_1 < a_2 < … and b_1 < b_2 < …. If I_j ∩ I_{j+2} ≠ ∅, i.e. a_{j+2} ≤ b_j, then I_j ∪ I_{j+2} = [a_j, b_{j+2}] ⊃ I_{j+1},
which contradicts minimality. Hence I_j ∩ I_{j′} = ∅ whenever j′ ≥ j+2 (as a_{j′} ≥ a_{j+2} > b_j). So the intervals with
odd index are pairwise disjoint, and so are those with even index; together they cover U, so one of the two subfamilies
has total length ≥ |U|/2 ≥ εM/2. We obtain disjoint atypical intervals I′_1, …, I′_r of length ≥ m with
Σ_l |I′_l| ≥ εM/2; then r ≤ M/m.
*Counting.* A collection of r pairwise disjoint intervals is determined by the set of its left endpoints and the set of
its right endpoints, i.e. by a subset of size 2r of {1,…,M} × {left, right}. As 2r ≤ 2M/m and 1/m ≤ ½, the number of
collections with r ≤ M/m is at most Σ_{k ≤ (1/m)(2M)} C(2M, k) ≤ e^{2M H(1/m)}.
*Probability.* For a fixed collection of disjoint intervals of length ≥ m with total length ≥ εM/2, the sums over its
intervals are independent, so by Lemma 3.1(i) the probability that all of them are atypical is at most
Π_l e^{−c_+|I′_l|} ≤ e^{−c_+εM/2}.
*Conclusion.* By the union bound over these collections,
P(|U| ≥ εM) ≤ e^{2MH(1/m) − c_+εM/2} ≤ e^{c_+εM/4 − c_+εM/2} = e^{−c_+εM/4}. ∎

## 4. A single zigzag family loses only with small probability

Assume (H). Put Δ = ½E|ω_0 − ω_0′| = E max(ω_0, ω_0′) − Eω_0 (ω_0′ an independent copy); Δ > 0 by non-degeneracy. Put
  τ = Δ/24.
For K ≥ 0 let ω̃ = max(ω, −K) and D = ω̃ − ω = (−K − ω)^+ ≥ 0 (sitewise), ε_K = E D_0 = ∫_K^∞ P(ω_0 < −u) du and
Δ̃_K = ½E|ω̃_0 − ω̃_0′|. Then:
- ε_K → 0 as K → ∞, because E ω_0^- = ∫_0^∞ P(ω_0 < −u) du < ∞;
- Δ̃_K → Δ as K → ∞, by dominated convergence: x ↦ max(x, −K) is 1-Lipschitz, so |ω̃_0 − ω̃_0′| ≤ |ω_0 − ω_0′|, which is
  integrable, and |ω̃_0 − ω̃_0′| → |ω_0 − ω_0′| pointwise. Fix K_1 with Δ̃_K ≥ Δ/2 for all K ≥ K_1;
- E e^{t_0|ω̃_0|} ≤ e^{t_0K} + E e^{t_0ω_0^+} < ∞, so Lemma 3.1(ii) applies to ξ = ω̃_0, with a constant c_K(τ) > 0;
- Eω̃_0 ≥ Eω_0, since ω̃ ≥ ω.

For a chord (s,t) of length L of some directed path π, and for a half-chord w of length L_w, put
  Y(s,t) = max_{σ ∈ 𝓕(s,t)} Σ_{k=1}^{L−1} ω_{σ_k},   Y_H(w) = max_{σ ∈ 𝓗(w)} Σ_{k=1}^{L_w} ω_{σ_k}
(σ_k denotes the k-th site of the member σ). These are the best weights of the competitors, without the common endpoint
π_s, π_t (respectively π_{s_w}).

**Lemma 4.1 (family loss).** Assume (H). For every η ∈ (0,1) there are K = K(η) ≥ K_1 and an integer m_2 = m_2(η) ≥ 4,
depending only on η and the law, such that for every directed path π (with any partition A ⊔ B):
(a) every chord (s,t) of length L ≥ m_2 satisfies P(Y(s,t) ≤ (Eω_0 + τ)(L−1)) ≤ η;
(b) every half-chord w of length L_w ≥ m_2 satisfies P(Y_H(w) ≤ (Eω_0 + τ)L_w) ≤ η.

*Proof.* Choose K ≥ K_1 with 3ε_K/(2τ) ≤ η/2, then m_2 ≥ 4 with e^{−c_K(τ)(m_2−1)} ≤ η/2.
(a) The members of 𝓕(s,t) are obtained by choosing, independently for each k ∈ J, the site σ_k or σ_k^*, the other sites
σ_k (k ∉ J, 1 ≤ k ≤ L−1) being common to all members. Hence
  Y(s,t) = Σ_{1≤k≤L−1, k∉J} ω_{σ_k} + Σ_{k∈J} max(ω_{σ_k}, ω_{σ_k^*}).
For p, r ∈ ℝ and q, v ≥ 0 we have max(p − q, r − v) ≥ max(p, r) − q − v. With ω = ω̃ − D this gives Y(s,t) ≥ Ỹ − Σ_{z∈F(s,t)} D_z,
where Ỹ is the same expression with ω̃ in place of ω. By Lemma 2.4(b) the sites of F(s,t) are distinct, so Ỹ is a sum of
L − 1 independent terms: L/2 distributed as ω̃_0 (the odd k) and |J| = L/2 − 1 distributed as max(ω̃_0, ω̃_0′). Thus
  E Ỹ = (L−1)Eω̃_0 + (L/2 − 1)Δ̃_K ≥ (L−1)Eω_0 + (L−2)Δ/4 ≥ (L−1)Eω_0 + (L−1)Δ/8 = (L−1)(Eω_0 + 3τ),
where (L−2)/4 ≥ (L−1)/8 because L ≥ 3. So E Ỹ − 2τ(L−1) ≥ (Eω_0 + τ)(L−1), and
  {Y(s,t) ≤ (Eω_0 + τ)(L−1)} ⊂ {Ỹ ≤ EỸ − τ(L−1)} ∪ {Σ_{z∈F(s,t)} D_z ≥ τ(L−1)}.
By Lemma 3.1(ii) for ω̃ the first event has probability ≤ e^{−c_K(τ)(L−1)} ≤ η/2. By Markov's inequality and
|F(s,t)| = 3L/2 − 2 ≤ 3(L−1)/2, the second has probability ≤ (3(L−1)/2)ε_K/(τ(L−1)) = 3ε_K/(2τ) ≤ η/2.
(b) Likewise Y_H(w) ≥ Ỹ_H − Σ_{z∈H(w)} D_z, where Ỹ_H is a sum of L_w independent terms: L_w − |J_w| distributed as ω̃_0 and
|J_w| = ⌊(L_w−1)/2⌋ ≥ (L_w − 2)/2 distributed as max(ω̃_0, ω̃_0′). So E Ỹ_H ≥ L_wEω_0 + (L_w − 2)Δ/4 ≥ L_w(Eω_0 + 3τ),
because (L_w−2)/4 ≥ L_w/8 for L_w ≥ 4. As in (a), with |H(w)| ≤ 3L_w/2:
P(Y_H(w) ≤ (Eω_0+τ)L_w) ≤ e^{−c_K(τ)L_w} + 3ε_K/(2τ) ≤ η. ∎

*Remark.* This is the only place where the lower tail enters, and it enters only through ε_K → 0, i.e. E ω_0^- < ∞. The
bound η does not improve with L; this does not matter, because sections 5–6 use a number of independent families that is
linear in ‖x‖.

## 5. Proof of Lemma (M)

**Theorem 5.1.** Assume (H). For every β ∈ (0,1) there are κ ∈ (0,½] and n_0 such that for all x ∈ C_β with
n = ‖x‖ ≥ n_0,
  P(∃ π ∈ Π^{(x)}_max with |turn_π| < κn) ≤ e^{−κn}.

*Constants, chosen in this order.* β′ = min(β, 1/d); τ = Δ/24; c_+ = c_+(τ) from Lemma 3.1(i) for ξ = ω_0 (which has
E e^{t_0ξ^+} < ∞ and E|ξ| < ∞); ε = β′/4; η = e^{−1}; K = K(η) and m_2 = m_2(η) from Lemma 4.1; m_1 ≥ 2 with
H(1/m_1) ≤ c_+ε/8; m = max(m_1 + 1, m_2); c_* = min(c_+ε/4, β′/6); finally κ ∈ (0, ½] with
  κ ≤ β′/(2m),  κ ≤ c_*/4,  H(κ) + κ ln(d−1) ≤ c_*/2.
None of these depends on n, on x or on a path.

*Step 1 (one fixed path).* Fix x ∈ C_β, n = ‖x‖ ≥ 2, and a directed path π = (π_0, …, π_n) from 0 to x with
|turn_π| < κn. **Claim:** P(π ∈ Π^{(x)}_max) ≤ e^{−c_+ε(n−1)/4} + e^{−β′n/6}.

(i) *Many long chords.* Let i_0 be an index with x_{i_0} = max_i x_i, A = {i_0}, B = {1,…,d}∖{i_0}. Then a = x_{i_0} ≥ n/d
and b = n − x_{i_0} ≥ βn (as x ∈ C_β), so min(a,b) ≥ β′n, and by Lemma 2.1 π has at least β′n chords. By Lemma 2.2, at most
⌊(m−1)/2⌋·κn ≤ mκn/2 ≤ β′n/4 of them have length < m. So the set 𝒞 of chords of length ≥ m has |𝒞| ≥ 3β′n/4.

(ii) *Typical chords.* For a chord (s,t) put P(s,t) = {π_{s+1}, …, π_{t−1}} (the portion of π replaced by a competitor);
its index set I(s,t) = {s+1, …, t−1} ⊂ {1, …, n−1} has length L − 1. Let ξ_h = ω_{π_h} for 1 ≤ h ≤ n−1; the sites of π are
distinct, so these are i.i.d. copies of ω_0. Let U be the union of the atypical intervals (Lemma 3.2 with M = n − 1, this τ)
of length ≥ m_1, and Reg = {|U| < εn}. By Lemma 3.2, P(Reg^c) ≤ P(|U| ≥ ε(n−1)) ≤ e^{−c_+ε(n−1)/4}. Call (s,t) ∈ 𝒞 *typical*
if I(s,t) is not atypical, i.e. W_{P(s,t)} < (Eω_0 + τ)(L−1). If (s,t) ∈ 𝒞 is not typical, then I(s,t) is an atypical
interval of length L − 1 ≥ m − 1 ≥ m_1, so t − 1 ∈ I(s,t) ⊂ U; by Lemma 2.1(a) the map (s,t) ↦ t − 1 is injective. Hence
on Reg at most |U| < εn = β′n/4 chords of 𝒞 are not typical, and at least β′n/2 are typical. Let r ∈ {0,1,2} be the smallest
residue that maximizes the number of typical chords of 𝒞 with height ≡ r (mod 3), and let 𝒯 be the set of these chords.
On Reg, |𝒯| ≥ β′n/6. The set 𝒯 and the event Reg are functions of (ω_{π_h})_{0≤h≤n} only, because the chords depend only on
the (fixed) geometry of π.

(iii) *Competitors.* If π ∈ Π^{(x)}_max, then for every chord (s,t) and every σ ∈ 𝓕(s,t), the path obtained by splicing σ
into π (Lemma 2.4(a)) goes from 0 to x and has weight W_π − W_{P(s,t)} + Σ_{k=1}^{L−1} ω_{σ_k} ≤ W_π. Hence
Y(s,t) ≤ W_{P(s,t)}, and for (s,t) ∈ 𝒯 this gives Y(s,t) < (Eω_0 + τ)(L−1).

(iv) *Independence.* Let T be a deterministic set of chords of 𝒞 whose heights are congruent mod 3. By Lemma 2.4(b),(c),
the sets F(s,t), (s,t) ∈ T, are pairwise disjoint and disjoint from π. Hence the variables Y(s,t), (s,t) ∈ T, which are
functions of the weights on F(s,t), are independent of each other and of the σ-field 𝒢 generated by (ω_{π_h})_{0≤h≤n}.
Since Reg ∩ {𝒯 = T} ∈ 𝒢, (iii) and Lemma 4.1(a) (L ≥ m ≥ m_2) give
  P({π ∈ Π^{(x)}_max} ∩ Reg ∩ {𝒯 = T}) ≤ P(Reg ∩ {𝒯 = T} ∩ ⋂_{(s,t)∈T} {Y(s,t) ≤ (Eω_0+τ)(L−1)})
   = P(Reg ∩ {𝒯 = T}) · Π_{(s,t)∈T} P(Y(s,t) ≤ (Eω_0+τ)(L−1)) ≤ P(Reg ∩ {𝒯 = T}) · η^{|T|}.
Summing over the finitely many T with |T| ≥ β′n/6 (on Reg, |𝒯| ≥ β′n/6) and using η = e^{−1}:
P({π ∈ Π^{(x)}_max} ∩ Reg) ≤ e^{−β′n/6}. Together with (ii) this proves the claim.

*Step 2 (union bound).* A directed path from 0 to x with j turns is determined by its first step and by the positions and
new directions of its turns, so there are at most d(d−1)^j C(n−1, j) of them, and at most d(d−1)^{κn} e^{nH(κ)} with fewer
than κn turns (κ ≤ ½). By Step 1, each of them is maximal with probability at most
e^{−c_+ε(n−1)/4} + e^{−β′n/6} ≤ 2e^{−c_*(n−1)}. Hence
  P(∃ π ∈ Π^{(x)}_max with |turn_π| < κn) ≤ 2d e^{c_*} · e^{n(H(κ) + κ ln(d−1)) − c_*n} ≤ 2d e^{c_*} e^{−c_*n/2} ≤ e^{−κn}
for n ≥ n_0(d, c_*), since κ ≤ c_*/4. ∎

*Remarks.* (1) The rate is uniform: n_0 and κ depend only on β, d and the law. (2) Atomicity is not used. (3) The proof
gives more than (M): every fixed path π from 0 to x with |turn_π| < κ‖x‖ and min(a,b) ≥ β′‖x‖ (for some partition A ⊔ B) is
maximal with probability at most 2e^{−c_*(‖x‖−1)}.

## 6. Proof of (M′)

**Theorem 6.1.** Assume (H). There are β ∈ (0, 1/8] and n_0 such that for all n ≥ n_0,
  P(some π ∈ Π^{(n)}_max ends outside C_β) ≤ e^{−βn}.

*Constants.* τ, c_+ as in §5; η = e^{−1}; K, m_2 from Lemma 4.1; m_1 ≥ 2 with H(1/m_1) ≤ c_+/64; m = max(m_1, m_2);
c_♯ = min(c_+/32, 1/6); β ∈ (0, 1/8] with β ≤ c_♯/4 and H(β) + β ln(d−1) ≤ c_♯/2.

*Step 1 (one fixed path).* Let N = n − 1 ≥ 8m and let π = (π_0, …, π_N) be a directed path from 0 whose endpoint x
satisfies x_i > (1−β)N for some i, i.e. x ∉ C_β. **Claim:** P(π ∈ Π^{(n)}_max) ≤ e^{−c_+N/32} + e^{−N/6}.
Take A = {i}, B = the rest, and fix j ≠ i. Then g(N) = x_i − (N − x_i) > (1 − 2β)N ≥ 3N/4. For each integer
w ∈ [0, g(N) − m] the half-chord w has L_w ≥ g(N) − w ≥ m (Lemma 2.6(a)); there are at least g(N) − m + 1 > 3N/4 − m such w.
Put P_H(w) = {π_{s_w+1}, …, π_N}, with index interval I_H(w) = {s_w+1, …, N} of length L_w. With ξ_h = ω_{π_h} (1 ≤ h ≤ N),
U the union of the atypical intervals of length ≥ m_1, and Reg = {|U| < N/8}, Lemma 3.2 (ε = 1/8, M = N) gives
P(Reg^c) ≤ e^{−c_+N/32}. If I_H(w) is atypical then s_w + 1 ∈ U, and w ↦ s_w + 1 is injective (Lemma 2.6(a)); so on Reg at
least 3N/4 − m − N/8 ≥ N/2 of these w are typical (W_{P_H(w)} < (Eω_0 + τ)L_w), and a residue class mod 3 contains a set 𝒯
of at least N/6 of them, chosen as a function of (ω_{π_h})_h. If π ∈ Π^{(n)}_max, splicing (Lemma 2.6(b)) gives
Y_H(w) ≤ W_{P_H(w)} < (Eω_0 + τ)L_w for w ∈ 𝒯. By Lemma 2.6(c) the sets H(w), w ∈ 𝒯, are pairwise disjoint and disjoint
from π, and Lemma 4.1(b) applies (L_w ≥ m ≥ m_2). Exactly as in Step 1(iv) of §5, P({π ∈ Π^{(n)}_max} ∩ Reg) ≤ η^{N/6}.

*Step 2 (union bound).* If a path of length n from 0 ends at x with x_i > (1−β)N, it has fewer than βN steps different
from e_i. So there are at most d Σ_{k<βN} C(N,k)(d−1)^k ≤ d(d−1)^{βN} e^{NH(β)} paths of length n from 0 that end outside C_β,
and
  P(some π ∈ Π^{(n)}_max ends outside C_β) ≤ d e^{N(H(β)+β ln(d−1))} · 2e^{−c_♯N} ≤ 2d e^{−c_♯N/2} ≤ e^{−βn}
for n ≥ n_0, since β ≤ c_♯/4. ∎

## 7. Consequences: Question q:lower

**Corollary 7.1.** Let d ≥ 2 and let the law of ω_0 be purely atomic and non-degenerate, with E e^{t_0ω_0^+} < ∞ for some
t_0 > 0 and E ω_0^- < ∞. Then (T1) and (T2) hold.

*Proof.* (T2): by Theorem 5.1, (M) holds, and Remark rem:reduction of the paper states that (M) implies (T2) for purely
atomic non-degenerate laws with E e^{t_0ω_0^+} < ∞. I re-checked that claim against the proof of Theorem A in the paper.
Corollary cor:turns is used in exactly these places, and in each one the conclusion of (M) is what is used:
- Lemma lem:goodI (event G_1);
- Lemma lem:9 (the constant κ and the event ℰ);
- Lemma lem:10 (through Lemma lem:9 at the cone C_{β_*});
- Lemma lem:12 (event G_1).

No other moment property of the law is used in these proofs or in Lemma lem:surgery, Theorems thm:caseI and thm:caseII:
- Lemma lem:surgery is combinatorial (Lemmas lem:principle, lem:cost, lem:local and Claim claim:local);
- the chain bounds (Lemma lem:chain) need only P(ω_0 > a), P(ω_0 < −K) or P(1−η < ω_0 < 1) to be small, which holds for
  every law;
- Lemma lem:10(i) uses only ρ_0 = P(ω_0 > 1 − η_0) < 1.

The affine normalisation of Case II (max Θ = 1) preserves the hypotheses (with t_0 replaced by t_0/α) and does not change
the maximal paths. Lemma lem:chernoff and Proposition prop:mu enter only through Corollary cor:turns and Proposition prop:T1,
and both are avoided here.
(T1): let β_1 be given by Theorem 6.1, and let δ′ = δ(β_1) be given by (T2) for the cone C_{β_1}; put δ = δ′/2. Suppose
|Π^{(n)}_max| ≤ 2^{δn}. Either some maximal path of length n ends outside C_{β_1}, which has probability ≤ e^{−β_1n}; or a
maximal path ends at some x ∈ C_{β_1} with ‖x‖ = n − 1. In the latter case Π^{(x)}_max ⊂ Π^{(n)}_max: every π′ ∈ Π^{(x)}_max is
a path of length n with W_{π′} = W^{(x)}_max ≥ W^{(n)}_max. So |Π^{(x)}_max| ≤ 2^{δn} ≤ 2^{δ′(n−1)} for n ≥ 2. There are at
most C(n+d−2, d−1) ≤ n^{d−1} sites at level n − 1, so by (T2),
P(|Π^{(n)}_max| ≤ 2^{δn}) ≤ e^{−β_1n} + n^{d−1}e^{−δ′(n−1)} ≤ e^{−δ″n} for n large, with δ″ = ½min(β_1, δ′, δ). So (T1) holds
with min(δ, δ″). ∎

**Corollary 7.2 (dichotomy without a lower exponential moment).** Let the law of ω_0 be purely atomic and non-degenerate
with E|ω_0| < ∞. Then each of (T1) and (T2) holds if and only if E e^{tω_0^+} < ∞ for some t > 0.
*Proof.* "If": Corollary 7.1 (E ω_0^- ≤ E|ω_0| < ∞). "Only if": Proposition prop:B, which assumes only E|ω_0| < ∞ and
E e^{tω_0^+} = ∞ for every t > 0. ∎

This replaces Corollary cor:iff, whose hypothesis E e^{tω_0^-} < ∞ becomes unnecessary, and answers Question q:lower.

## 8. Numerical checks [numerical] (evidence only; no proof above depends on them)

Code and outputs are in `targets/lpp-weights/code_B/` (all files < 10 kB). Laws used in N2–N4, integer-valued so that
ties are exact:
- `heavy15`: P(ω = 1) = P(ω = 0) = 0.45 and P(ω = −k) = 0.1·(k^{−1.5} − (k+1)^{−1.5}) for k ≥ 1;
- `heavy11`: the same with exponent 1.1;
- `bern`: fair {0,1} (light-tailed reference).

`heavy15` and `heavy11` satisfy the hypotheses of Question q:lower (purely atomic, bounded above, E ω^- < ∞) but have no
lower exponential moment: E(ω^-)^p < ∞ iff p < 1.5, resp. p < 1.1. Exact values: E ω = 0.45 − 0.1ζ(α) and
E max(ω,ω′) = 0.6975 − 0.01ζ(2α), so Δ = 0.49672 (`heavy15`) and Δ = 1.29104 (`heavy11`). The Monte Carlo mean of `heavy11`
from 4·10^6 draws was −0.34 instead of −0.608 (infinite variance), so N4 uses the exact series values.

**N1 (deterministic lemmas; `chord_check.py`, seed 20261208, `out_chord_check.txt`).** Random directed paths with
d ∈ {2,3,4} and N ∈ {20, 60, 150}, in two modes: "few" (few long runs) and "free" (i.i.d. uniform steps). Each path gets a
random partition A ⊔ B and m ∈ {2,4,6,10}; 300 paths per configuration, 5400 paths in all. The script checks:
- Lemma 2.1: the chord count equals N − (max g − min g) ≥ min(a,b), and chord ↦ t is injective;
- Lemma 2.2: the short-chord bound;
- Lemma 2.4(a),(b): levels and φ-values of all family sites, F ∩ π = ∅, partners as claimed, and a random member spliced
  into π is a directed path with the same endpoints;
- Lemma 2.4(c): disjointness of the site sets of all pairs of chords with congruent heights;
- Lemma 2.6: half-chords with A = {i}, i the dominant final direction. This check is non-vacuous (g(N) ≥ m) in 2285 of the
  5400 paths, almost all in the "few" mode.

No violation of any check.

**N2 (minimal number of turns and number of maximal paths; `heavy_lower.py turns`, seed 11, `out_turns.txt`).** Here d = 2,
x = (n/2, n/2), and an exact dynamic programme over B independent environments computes MT, the minimum number of turns over
all maximal paths, and C, the number of maximal paths.

| law | n | B | MT/n mean | MT/n 1% quantile | MT/n min | log₂C/n mean | log₂C/n 1% quantile |
|---|---|---|---|---|---|---|---|
| heavy15 | 50 | 2000 | 0.298 | 0.160 | 0.100 | 0.210 | 0.060 |
| heavy15 | 100 | 2000 | 0.300 | 0.210 | 0.150 | 0.205 | 0.096 |
| heavy15 | 200 | 1000 | 0.302 | 0.230 | 0.215 | 0.204 | 0.129 |
| heavy15 | 400 | 500 | 0.305 | 0.258 | 0.238 | 0.203 | 0.148 |
| heavy11 | 50 | 2000 | 0.297 | 0.160 | 0.120 | 0.211 | 0.072 |
| heavy11 | 100 | 2000 | 0.302 | 0.200 | 0.170 | 0.205 | 0.101 |
| heavy11 | 200 | 1000 | 0.303 | 0.235 | 0.215 | 0.202 | 0.127 |
| heavy11 | 400 | 500 | 0.305 | 0.253 | 0.240 | 0.202 | 0.152 |
| bern | 50 | 2000 | 0.278 | 0.140 | 0.100 | 0.246 | 0.088 |
| bern | 100 | 2000 | 0.280 | 0.190 | 0.160 | 0.241 | 0.127 |
| bern | 200 | 1000 | 0.284 | 0.210 | 0.195 | 0.236 | 0.157 |
| bern | 400 | 500 | 0.285 | 0.235 | 0.225 | 0.233 | 0.182 |

MT/n concentrates near 0.30 and log₂C/n near 0.20, with lower quantiles increasing in n. No environment with n ≥ 100 had
log₂C ≤ 0.02n. The heavy lower tail makes no visible difference. This is consistent with (M) and (T2); the κ produced by
the proof of Theorem 5.1 is far smaller than these values.

**N3 (one straight run is expensive; `heavy_lower.py lpath`, seed 13, `out_lpath.txt`).** The estimated quantity is
p(a) = P(the one-turn path (0,0) → (a,0) → (a,a) is a maximal path from (0,0) to (a,a)), from 4·10^5 samples per value of a.

| a | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|
| heavy15: −ln p(a)/a | 0.46 | 0.55 | 0.59 | 0.61 | 0.63 | 0.64 | 0.64 | 0.67 |
| heavy11: −ln p(a)/a | 0.47 | 0.55 | 0.59 | 0.61 | 0.63 | 0.64 | 0.64 | 0.63 |
| bern: −ln p(a)/a | 0.40 | 0.49 | 0.53 | 0.56 | 0.58 | 0.59 | 0.60 | 0.61 |

At a = 16 the estimate rests on 9 to 25 hits. Even under a heavy lower tail, the cost of a straight run decays exponentially in
its length, as the recorded obstruction requires. The mechanism of §5 explains this. With A = {1}, the profile of this path rises
from 0 to a and falls back, so it has the a nested lower chords (w, 2a − w), 0 ≤ w < a, and the families of about a/3 of
them are pairwise disjoint. Remark (3) after Theorem 5.1 (one turn, min(a,b) = a = ‖x‖/2) gives
p(a) ≤ 2e^{−c_*(2a−1)}, with a small constant c_* > 0 that depends on the law. The proof's rate is far below the observed ≈ 0.6.

**N4 (one family; `heavy_lower.py family`, seed 7, `out_family.txt`).** The estimated quantity is
η(L) = P(Y ≤ (Eω + τ)(L−1)) for one zigzag family, i.e. Y = (sum of L/2 copies of ω) + (sum of L/2 − 1 copies of
max(ω,ω′)), with τ = Δ/24, from 4·10^4 samples per value of L.

| L | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|---|
| heavy15 | 0.169 | 0.130 | 0.077 | 0.058 | 0.042 | 0.029 | 0.020 |
| heavy11 | 0.049 | 0.042 | 0.037 | 0.037 | 0.033 | 0.033 | 0.031 |
| bern | 0.270 | 0.170 | 0.077 | 0.036 | 0.0031 | 3·10^{−5} | 0 |

Under light tails η(L) decays exponentially in L. Under the heavy lower tails it decays only polynomially, and for
`heavy11` it barely decreases, consistent with P(one site < −τL) ≈ L^{1−α}. So a single family does not improve with its
length, as the Remark after Lemma 4.1 says. The proof needs only η ≤ e^{−1} ≈ 0.368 for L ≥ m_2, which holds here already
at L = 8. The exponential gain comes from the linear number of independent families, not from their lengths.

## 9. Scope, delicate points, and what remains open

**9.1 Scope.** Theorems 5.1 and 6.1 use only (H): d ≥ 2, a non-degenerate law, E e^{t_0ω^+} < ∞ and E ω^- < ∞. Atomicity is
not used. The only external input is the paper's Lemma lem:chernoff, with the hypotheses checked in Lemma 3.1 and §4.
Corollary 7.1 also uses Remark rem:reduction, i.e. the proof of Theorem A in the paper. I re-checked the reduction by
inspection (§7) but did not re-prove Theorem A.

**9.2 Points for the hostile audit** (where an error would most likely sit):
1. Lemma 2.4(c), mixed case (lower versus upper chord) and the use of the uniqueness argument of Lemma 2.2 for two lower
   chords of the same height.
2. Lemma 2.2, the assignment of short chords to strict local extrema, at most ⌊(m−1)/2⌋ per turn.
3. Lemma 3.2: the minimal subcover splits into two disjoint subfamilies, and the 2M-slot entropy count.
4. §5 Step 1(ii)–(iv): 𝒯 is 𝒢-measurable, the family weights are independent of 𝒢 and of each other, and the conditioning
   identity.
5. Lemma 4.1: the inequality max(p − q, r − v) ≥ max(p, r) − q − v for q, v ≥ 0; the use of distinct sites in Markov's
   inequality; and Lemma lem:chernoff(ii) applied to ω̃ with a constant c_K(τ) depending on K.
6. The bookkeeping m ≥ m_1 + 1, so that an atypical chord interior (length L − 1 ≥ m_1) lies in U.
7. Corollary 7.1: the claim that Theorem A's proof uses the exponential moment only through Corollary cor:turns.

**9.3 Not covered.**
- E ω^- = ∞ (with E e^{t_0ω^+} < ∞). Lemma 4.1 fails as written (ε_K = ∞), and then E ω = −∞, outside Corollary 7.2.
  Whether (M) holds there is not addressed. Question q:lower does not ask it.
- Question "polynomial moments without a rate". Not addressed. Lemma 3.2 needs the exponential upper moment, and the union
  bound in Step 2 needs per-path bounds that are exponentially small.
- Question "laws with a continuous part". Not addressed. Remark: Theorems 5.1 and 6.1 hold for such laws too, e.g. for
  ½δ_0 + ½Unif[1,2], so a reduction of that question to (M) and (M′), like Remark rem:reduction for atomic laws, could use
  them. The surgery of Theorem A, however, needs atoms.
- Constants. The κ of Theorem 5.1 is explicit but tiny (it goes through H(1/m_1) ≤ c_+ε/8), far below the numerical ≈ 0.3
  of N2. No attempt was made to optimise it.

**9.4 Smallest missing lemma.** For Question q:lower as stated: none, if §§2–7 survive audit. The recorded "smallest missing
lemma" (M) is Theorem 5.1, and (M′) is Theorem 6.1.

## 10. Claims ledger

| # | Claim | Tag |
|---|---|---|
| 0 | Openness re-check, 2026-12-08: no newer work found (web, citing works, arXiv). | literature check, not a mathematical claim |
| 1 | Lemma 2.1: distinct chords have distinct right ends; #chords = N − (max g − min g) ≥ min(a,b). | [proved]; N1 |
| 2 | Lemma 2.2: at most ⌊(m−1)/2⌋·\|turn_π\| chords of length < m. | [proved]; N1 |
| 3 | Lemma 2.4: zigzag families are directed paths, can be spliced in, avoid π, and are pairwise disjoint within a height class mod 3. | [proved]; N1 |
| 4 | Lemma 2.6: the same for half-chords (point-to-anywhere). | [proved]; N1 |
| 5 | Lemma 3.1: Chernoff bounds (i), (ii), non-asymptotic. | [proved in the paper, lem:chernoff; hypotheses checked] |
| 6 | Lemma 3.2: P(\|U\| ≥ εM) ≤ e^{−c_+εM/4} for the union of long atypical intervals. | [proved] |
| 7 | Lemma 4.1: one family loses with probability ≤ η for L ≥ m_2(η), using only E ω^- < ∞ for the lower tail. | [proved]; N4 |
| 8 | Theorem 5.1 = Lemma (M), under (H), without atomicity. | [proved] (not yet audited) |
| 9 | Theorem 6.1 = (M′), under (H), without atomicity. | [proved] (not yet audited) |
| 10 | Corollary 7.1: (T1) and (T2) for purely atomic non-degenerate laws with E e^{t_0ω^+} < ∞ and E ω^- < ∞, i.e. Question q:lower has a positive answer. | [conditional on Remark rem:reduction of the paper (re-checked by inspection, §7)] + items 8, 9 |
| 11 | Corollary 7.2: dichotomy for purely atomic laws with E\|ω\| < ∞: (T1) ⇔ (T2) ⇔ E e^{tω^+} < ∞ for some t > 0. | [conditional on Remark rem:reduction] + item 10 + Proposition prop:B |
| 12 | Under heavy lower tails (d = 2), maximal paths have ≈ 0.3n turns and ≈ 2^{0.2n} maximal paths. | [numerical] N2 |
| 13 | A one-turn path is maximal with probability ≈ e^{−0.6a} even under heavy lower tails. | [numerical] N3 |
| 14 | The single-family loss probability decays only polynomially in L under heavy lower tails, but stays < 0.17 for L ≥ 8. | [numerical] N4 |
| 15 | The recorded obstruction (cost ℓ^{−1/2} per run) is an artefact of straight parallel detours; zigzag competitors give a cost exponential in the run length. | [proved] as part of item 8 (the mechanism); N3 |
| 16 | (M) when E ω^- = ∞; Question "polynomial moments without a rate"; Question "laws with a continuous part". | not attempted |

Nothing above counts as proved under the protocol until a hostile audit and a blind reconstruction have been done.
