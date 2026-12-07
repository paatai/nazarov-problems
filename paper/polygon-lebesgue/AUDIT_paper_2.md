# Paper audit 2 — `paper/polygon-lebesgue/` (independent)

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 53a871c29da705fddd0ffb13862d63a1 (945 lines), `main.pdf` md5 5b7a63464e81863e5b5f6cfe1c710917 (20 pp.).
Started 2026-12-07 06:00 UTC.

## Status of this report
IN PROGRESS. Sections are filled as the audit proceeds.

## Summary
(pending)

## FINAL VERDICT
(pending)

## Part 2(a). Own derivation of Proposition 4.1 for arbitrary phases and windows (written BEFORE reading the proof in §4)

Read so far: §1–§3 and the statement of Proposition 4.1 (lines 1–308). Notation as in the paper: F_N(τ) = |sin πNτ / sin πτ|,
x_k = {kp/q} (k ∈ K_q), |b_k| = |w_k| ∈ [1/(2π|k|), min(1/(4|k|), 1/(2π|k|) + 1/(2q))], L = log q + 2, (S_c): ‖dp/q‖ ≥ c/|d| for 0<|d|<q.

**Step 0 (windows reduce to phases).** E_{M,M′}(t − x_k) = e(M(t − x_k)) D_{N−1}(t − x_k), so P(t) = e(Mt) Σ_k b′_k D_{N−1}(t − x_k) with
b′_k = b_k e(−Mx_k), |b′_k| = |b_k|. Hence the window [M, M′] is the window [0, N−1] with other unimodular phases; the statement for
arbitrary phases on [0, N−1] implies the one for all windows. Only |E_{M,M′}| = F_N enters, except in the weak-type step, which is
valid for complex coefficients (Lemma 2.3(b)).

**Step 1 (trivial regime).** c ≤ ‖p/q‖ ≤ 1/2, so log(1/c) ≥ log 2, and log L ≥ log(2 + log 2) > 0.98: the factor
(log L + log(1/c)) is ≥ 1.67, so every O(L + log N) error is admissible. If log(1/c) ≥ L the claim is trivial: ‖P‖₁ ≤ Λ_q(1 + log N)
≤ L(1 + log N)/2 and 0 ≤ T_q(N) ≤ (4/π³)·log q·log N, so |‖P‖₁ − T_q(N)| ≤ C L (L + log N) ≤ C (L + log N) log(1/c).
So assume log(1/c) < L. Also q = 2 is trivial (one peak, ‖P‖₁ = (1/4)‖F_N‖₁ = (1/π²)log N + O(1), T_2(N) = O(log N)); assume q ≥ 3,
so L² > 8.

**Step 2 (windows).** ρ_k = c/(|k|L²) ≤ 1/16, I_k = [x_k − ρ_k, x_k + ρ_k]. Dyadic blocks B_m = {k ∈ K_q : 2^m ≤ |k| < 2^{m+1}}:
two indices of B_m differ by less than 2^{m+2} < q·(something) and by (S_c) their points are c/2^{m+2}-separated. For j ≠ k:
‖x_j − x_k‖ ≥ c/|j − k| ≥ c/(|j| + |k|).

*Points inside a window.* If j ≠ k and ‖x_j − x_k‖ ≤ 2ρ_k, then |j − k| ≥ |k|L²/2, so |j| ≥ |k|(L²/2 − 1). An arc of length 4ρ_k
contains at most 4ρ_k·2^{m+2}/c + 1 points of B_m, so
Σ_{j ≠ k, ‖x_j − x_k‖ ≤ 2ρ_k} |b_j| ≤ Σ_{m ≤ log₂q} (4/(|k|L²) + 2^{−m−2}·1[2^{m+1} > |k|(L²/2 − 1)]) ≤ C/(|k|L).   (W)

*Disjoint "good" windows.* Call j bad if x_j ∈ 2I_k for some k ≠ j with |k| ≤ |j| (|k| = |j| is impossible: ‖2jp/q‖ ≥ c/(2|j|) >
2ρ_j). If |j| ≥ |k| and I_j ∩ I_k ≠ ∅ then ‖x_j − x_k‖ ≤ ρ_j + ρ_k ≤ 2ρ_k, so j is bad: the good windows are pairwise disjoint.
By (W), Σ_{bad j} |b_j| ≤ Σ_k C/(|k|L) ≤ C.

**Step 3 (main term).** By Lemma 2.2 (ρ_k ≤ 1/2): |b_k|∫_{I_k} F_N(t − x_k) dt = |w_k|((4/π²)log⁺(Nρ_k) + O(1)). With
|w_k| = 1/(2π|k|) + O(1/q), Λ_q ≤ L/2, X = Nc/L², K = ⌊q/2⌋ (each |k| < q/2 occurs twice in K_q, |k| = q/2 once):
Σ_k |w_k|∫_{I_k}F_N(t − x_k) = (4/π³) Σ_{k ≤ K} k^{−1} log⁺(X/k) + O(L + log N).
For X > 1, K′ = min(K, X): Σ_{k ≤ K′} k^{−1}log(X/k) = log X log K′ − ½log²K′ + O(1 + log X) (monotone pieces of u ↦ log(X/u)/u),
which is ½log²X if K′ = X and ½(log²X − log²(X/K)) if K′ = K. Hence the main term is (2/π³)(log²X − (log⁺(X/K))²) + O(L + log N).
Since 0 ≤ log N − log X = log(L²/c) = O(log L + log(1/c)) and |log(q/K) − log 2| ≤ 1, comparing with T_q(N) costs
O((min(log N, L) + 1)(log L + log(1/c))) + O((log L + log(1/c))²), and the last term is ≤ C L (log L + log(1/c)) because log(1/c) < L.
Bad windows: Σ_{bad k}|b_k|∫F_N ≤ C(1 + log N).

**Step 4 (interaction).** On I_k write P = b_k E_{M,M′}(· − x_k) + R_k. Then Σ_k ∫_{I_k}|R_k| ≤ Σ_k Σ_{j ≠ k}|b_j|∫_{I_k}F_N(t − x_j)dt.
(i) Pairs with ‖x_j − x_k‖ ≤ 2ρ_k: ∫_{I_k}F_N(· − x_j) ≤ 1 + log N, and by (W) the sum is ≤ (1 + log N)Σ_k C/(|k|L) ≤ C(1 + log N).
(ii) Pairs with ‖x_j − x_k‖ > 2ρ_k: on I_k, ‖t − x_j‖ ≥ ‖x_j − x_k‖/2, so ∫_{I_k}F_N(· − x_j) ≤ 2ρ_k/‖x_j − x_k‖ and the term is
≤ (1/(2L²))·c/(|j||k|‖x_j − x_k‖). For j ∈ B_a, k ∈ B_b with b ≤ a, Lemma 2.4(b) (separation c/2^{a+2}, nearest distance
≥ c/(2^{a+1} + 2^{b+1})) gives Σ_{j ∈ B_a} 1/‖x_j − x_k‖ ≤ (2(2^{a+1} + 2^{b+1}) + 2^{a+3}(a+1)log 2)/c, hence
Σ_{k ∈ B_b}Σ_{j ∈ B_a} c/(|j||k|‖x_j − x_k‖) ≤ C(a + 1); for b > a sum first over k ∈ B_b with j fixed: ≤ C(b + 1). Summing over
a, b ≤ log₂ q: Σ_{j≠k} c/(|j||k|‖x_j − x_k‖) ≤ C log³q, so (ii) ≤ C L. (The order of summation matters: summing over j first
for all blocks produces a spurious q/L² from the nearest point.)
So Σ_k ∫_{I_k}|R_k| ≤ C(L + log N).

**Step 5 (off the windows).** U = ∪_k I_k. For t ∉ U and each block B_m, t is at distance ≥ c/(2^{m+1}L²) from every point of
B_m, so by Lemma 2.4(b) Σ_{k ∈ B_m}|b_k|F_N(t − x_k) ≤ (1/(2^{m+3}))Σ 1/‖t − x_k‖ ≤ L²/(2c) + (m + 1)/c, and
Y := sup_{T∖U}|P| ≤ C L³/c. Layer cake with Lemma 2.3(b) (B = Λ_q ∈ [1/(2π), L/2]):
∫_{T∖U}|P| ≤ ∫_0^Y min(1, 15B/y)dy ≤ 15B(1 + log⁺(Y/(15B))) ≤ C L(log L + log(1/c)).

**Step 6 (conclusion).** Upper bound: ‖P‖₁ ≤ Σ_{all k}∫_{I_k}|P| + ∫_{T∖U}|P| (overlaps only help).
Lower bound: ‖P‖₁ ≥ Σ_{good k}∫_{I_k}|P| ≥ Σ_{good k}(|b_k|∫_{I_k}F_N(· − x_k) − ∫_{I_k}|R_k|). Steps 3–5 give
|‖P‖₁ − T_q(N)| ≤ C(log N + L)(log L + log(1/c)). Only |b_k| and the separation entered, apart from Lemma 2.3(b).

*Peak structure / factor 2.* The k-th peak is kept only on a window of radius ≍ c/|k| (up to the L² loss), so it contributes
(4/π²)|w_k| log(N/|k|) instead of (4/π²)|w_k| log N; Σ_{k ≤ q/2} (1/k)log(N/k) ≈ ½log²N for q ≈ N, while the triangle inequality
gives Σ(1/k)log N ≈ log q log N: the factor 2. The tails 1/‖t − x_k‖ beyond the windows are controlled collectively by Lemma 2.3(b).

**Verdict on statement 1 of STATUS.md (Proposition 4.1, arbitrary phases |b_k| = |w_k| and windows [M, M′]), own derivation:
the statement is true.** (Comparison with the paper's proof: below.)
