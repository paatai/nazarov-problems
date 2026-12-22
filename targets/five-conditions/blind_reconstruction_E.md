Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_E.md` (five conditions, arbitrary coefficients)

Reader: blind reconstructor. Read only `blind_statements_E.md` and the rules file; no other file of the target and no
forbidden file was opened. Started 15:46 PT, 22 December 2026. First version 16:08 PT.

## Verdict table (first version; brute-force checks are being added in `code_blind_E/`)

| Statement | My answer | Status |
|---|---|---|
| E1, condition (1) | does NOT follow from the other four | proved (trivial example; also an example with all a_J = 1) |
| E1, (2_w) [and (2_v) by symmetry] | does NOT follow from the other four | proved (v ≡ 1, a_J² = 1/⟨w⟩_J) |
| E1, (S_w) [and (S_v) by symmetry] | does NOT follow from the other four | proved (one chain of dyadic intervals; the constant grows like log N) |
| E2 | the answer changes for (2_w), (2_v): for a_J = 1 they follow (known); (1) still does not follow (example with a_J = 1); (S_w) for a_J = 1: see Section 5 | partly reconstructed |
| E2, families | the implication (1)+(S_w) ⇒ (2_w) survives if 0 < inf a_J ≤ sup a_J < ∞; it fails for a_J = |J|^{1/2} on [0,1) | proved; exact characterization NOT RECONSTRUCTED |
| E3 | NO: the square-function testing conditions do not imply the uniform bound | proved (w = v ≡ 1, a_J unbounded) |

## Notation

Chain: I_k = [0,2^{-k}), G_k = I_k \ I_{k+1} = [2^{-k-1},2^{-k}). If w, v are constant on every G_k (and on the bottom
interval I_N when the chain is finite), then Δ_J w = Δ_J v = 0 for every dyadic J that is not one of the I_k, so only the
chain intervals contribute to (2_w), (2_v), (S_w), (S_v), and the coefficients a_J off the chain matter only in (1).
With masses g_k = w(G_k), W_k = w(I_k), h_k = v(G_k), V_k = v(I_k), and α_k = a_{I_k}2^k:
⟨w⟩_{I_k} = 2^kW_k, Δ_{I_k}w = 2^k(g_k − W_{k+1}), A^w_k := A^w_{I_k} = (g_k − W_{k+1})/W_k, and
 (1) α_k²W_kV_k ≤ C;
 (2_w) at I_m: Σ_{k≥m} α_k²(A^w_k)²W_k²V_k ≤ C W_m;   (2_v): Σ_{k≥m} α_k²(A^v_k)²V_k²W_k ≤ C V_m;
 (S_w) at I_m: Σ_{j≥m} h_j (Σ_{k=m}^{min(j,N−1)} t_kW_k)² ≤ C W_m;   (S_v): Σ_{j≥m} g_j (Σ_{k=m}^{min(j,N−1)} t_kV_k)² ≤ C V_m,
with t_k = α_k|A^w_kA^v_k| (the index j = N stands for the bottom interval). The factors 2^k cancel.

## 1. (1) alone

w = v ≡ 1 on ℝ: all Δ_J vanish, so (2_w), (2_v), (S_w), (S_v) hold with constant 0, and (1) has the constant sup a_J²,
which is arbitrary (one large coefficient) or infinite (a_J unbounded). With all a_J = 1: w = v = ⌊log₂(1/x)⌋ on (0,1),
0 elsewhere: ⟨w⟩_{I_k} = k+1, so (1) has an infinite constant, and the other four hold (Section 4).

## 2. (2_w) alone

v ≡ 1, w = 2^n χ_{[0,2^{-n})} on [0,1) (extended as in Section 6), a_J² = 1/⟨w⟩_J if ⟨w⟩_J > 0, a_J = 1 otherwise.
Then A^v ≡ 0, so (S_w), (S_v), (2_v) are 0, and (1) holds with C = 1. On the chain, ⟨w⟩_{I_k} = 2^k, |Δ_{I_k}w| = 2^k for
k < n, so Σ_{J⊂[0,1)} a_J²|Δ_Jw|²⟨v⟩_J|J| = Σ_{k<n} 2^{-k}·2^{2k}·2^{-k} = n, while w([0,1)) = 1: the constant of (2_w) is n.

## 3. (S_w) alone

Finite chain of length N. w: all its mass at the bottom, w = 2^N on I_N (W_k = 1, A^w_k = −1). v: mass 1/N on each G_j,
j < N, none at the bottom (V_k = s/N with s = N−k, A^v_k = (2−s)/s). Coefficients α_k = N^{1/2}s^{-3/2} on the chain, a_J = 1
off the chain. Then:
 (1): α_k²W_kV_k = s^{-2} ≤ 1.
 (2_w) at I_m: Σ_{s≤N−m} N s^{-3}(s/N) = Σ s^{-2} ≤ 2 = 2W_m.
 (2_v) at I_m (x = N−m): (1/N)Σ_{s≤x}(s−2)²s^{-3} ≤ (1+log x)/N ≤ 2·V_m.
 (S_v) at I_m: g_j = 0 for j < N, g_N = 1: (Σ_{k≥m} t_kV_k)² with t_kV_k = N^{-1/2}|s−2|s^{-3/2} ≤ N^{-1/2}s^{-1/2}: ≤ 4x/N = 4V_m.
 (S_w) at I_0: (1/N)Σ_{j<N}(Σ_{k≤j} t_k)² with t_k = N^{1/2}|s−2|s^{-5/2} ≥ ½N^{1/2}s^{-3/2} (s ≥ 4); for y = N−j ∈ [4,N/4],
 Σ_{k≤j}t_k ≥ ½N^{1/2}·2(y^{-1/2} − (N+1)^{-1/2}) ≥ 0.29N^{1/2}y^{-1/2}, so the left side is ≥ 0.08 Σ_{y=4}^{N/4} 1/y ≥ c log N,
 against W_0 = 1. Off the chain every test interval gives 0. So (S_w) has a constant ≥ c log N, the others are bounded.
(S_v) alone: exchange w and v.

## 4. The example with a_J = 1 for (1)

w = v = k on G_k (k ≥ 0), i.e. ⌊log₂(1/x)⌋ on (0,1). Then ⟨w⟩_{I_k} = k+1, Δ_{I_k}w = −1, A^w_k = −1/(k+1).
(2_w) at I_m: Σ_{k≥m}(k+1)2^{-k} = 2(m+2)2^{-m} ≤ 4 w(I_m) (w(I_m) = (m+1)2^{-m}). (S_w) at I_m: τ_k = (k+1)^{-2},
Σ_{j≥m} j2^{-j-1}(Σ_{k=m}^j 1/(k+1))² ≤ C(m+1)2^{-m}. Symmetric for v. (1): (k+1)² → ∞.

## 5. E2 (status at 16:08)

For a_J = 1: (2_w), (2_v) follow from the others (given). (1) still does not (Section 4). Whether (S_w) follows from
(1), (2_w), (2_v), (S_v) when a_J = 1: open in this report so far.
*Families.* If 0 < c ≤ a_J ≤ C' for all J, then (1) and (S_w) for (a_J) give (1) and (S_w) for a_J ≡ c (the left sides
are increasing in a_J), hence (2_w) for a_J ≡ 1 with constant ≤ F(C/c²), hence (2_w) for (a_J) with constant ≤ C'²F.
For a_J = |J|^{1/2} on [0,1) the implication fails: v ≡ 1 and w = 2^nχ_{[0,2^{-n})} give a_J²⟨w⟩_J ≤ 1, (S_w) = 0, and
(2_w) = n against w([0,1)) = 1.

## 6. E3

Interpretation: the square-function testing conditions are ∫_I(Σ_{J⊂I}a_J²|Δ_Jw|²χ_J)^{p/2}v ≤ C w(I) and
∫_I(Σ_{J⊂I}a_J²|Δ_Jv|²χ_J)^{p'/2}w ≤ C v(I). For w = v ≡ 1 both left sides vanish, but T_σh_J = σ_Ja_Jh_J, so the norm of
T_σ on L^p is at least sup a_J, which is infinite for an unbounded family. Answer: no.
