STATUS (2026-12-07 17:35 UTC): COMPLETE. Every item of constructor_A.md checked line by line; literature search done; numerical
spot checks done. No fatal error found. Verdicts in §0. Required fixes: none for correctness; tag and literature corrections in §7.

# polymer-tails — hostile audit (with literature check) of constructor_A.md

Role: hostile auditor plus literature check (ROLES.md). Date: 2026-12-07.

Audited versions:
- `constructor_A.md`: 32029 bytes, mtime 2026-12-07 17:02:45 UTC, md5 7c7e3c317ed479b9f1375b158645cd98 (all of §0–§8).
- `NOTE.md`: 11289 bytes, mtime 16:58:13 UTC, md5 74e01234793a011a49d42c66c233ed72 (statements (L), (R), (M), §3, ledger).
- `code_A/collisions.py`: 2543 bytes, mtime 17:00:06 UTC, md5 a04145f90c93abaa4aef80d9c3f19a1b (read, not re-run; replaced by
  an independent implementation, §8).
- Source: HKLN arXiv TeX `data/src/P131/Factorization_discrete_v2.tex` (md5 556a819ac1bbc66baeee0f114a7b4552): concluding remark 3
  (lines 386–391) and the model (lines 436–540). The conventions of NOTE.md §2 agree with the TeX: starting site included in the
  action, normalisation c(β)^{−(t−s+1)}, α_d = Σ_t Σ_z (q_t^z)², λ = c(2β)/c(β)² − 1.

Independence and files: I did not read `AUDIT.md`, `blind_reconstruction_*.md` or `code_blind*/`. I read
`blind_statements_A.md` and `blind_statements_B.md`, which contain statements only. Repository files written: this file and
`code_audit/checks.py` (about 10 kB, single-threaded). Scratch output: `/tmp/pt_host/`. Downloaded paper texts: outside the
repository.

## 0. Verdicts

| Item | Where | Verdict | Literature status |
|---|---|---|---|
| F4 + Lemma T | §1 | **VALID** | Known: Caravenna–Toninelli–Torri 2017, Lemma 3.3 + Prop. 3.4 (restated as Theorem E in Junk–Nakajima 2025). F4 = Talagrand 1995, Thm 4.1.1 plus a standard remark. |
| Thm A | §2 | **VALID** | Infinite-horizon statement: new as far as we can tell (elementary). Finite-horizon form: partly known (the easy half of the speed-T^{1+d} lower-tail large deviations, Cranston–Gauthier–Mountford 2009, Ben-Ari 2009). |
| Prop C | §3 | **VALID** | Known in sharper form (Junk–Lacoin 2025, Thm 2.1), as the constructor says. |
| Thm B | §4 | **VALID** | New as far as we can tell (exponent d). Superseded by Thm D. Exponent 2 is known (§7). |
| Thm B′ | §4 | **VALID** | Partly known (Ben-Ari 2009 Cor. 1 and introduction; CGM 2009). Superseded by Thm D, Remark 1. |
| Lemma D2 | §5.3 | **VALID** | New ingredient (no precedent found). |
| Lemma D3 | §5.4 | **VALID** | Standard renewal argument. |
| Thm D (incl. Remark 1) | §5 | **VALID** | New as far as we can tell. |
| (R) = A + D | — | **VALID** in the stated regime | New as far as we can tell. The regime is tail probabilities on the log scale, ξ ∈ [a,b], α_dλ < 1. |

- **Fatal errors:** none.
- **Fixes:** none needed for correctness. Optional presentation clarifications P-1 to P-5 are in §6. Tag and literature
  corrections for constructor_A.md and NOTE.md (L-1 to L-6) are in §7.

## 1. Standing facts F1–F4 and Lemma T

- F1: finite sum over ‖y‖_1 ≤ n, so the limit T → ∞ is legitimate. ✓
- F2: Fubini on a non-negative integrand; ⟨w(x,j)w(x′,j)⟩ = 1 (x ≠ x′) or 1+λ (x = x′); independence across j. Valid for any
  finite measure Π on paths, in particular for the mixtures Π, Π̃ of §5. ✓
  M = Σ_k (1+λ)^k π_d^k (1−π_d): γ_t − γ′_t has the law of γ_{2t}, and the number of returns is geometric. ✓
- F3(i): Doob plus Hoeffding: ⟨e^{θΔ}⟩ ≤ e^{θ²/2}, θ = m/k. The bound applies to max_j |γ^{(i)}_j| (two-sided, factor 2). ✓
- F3(ii) (LCLT sup bound): standard. Numerically C_d ≈ 0.652 for t ≤ 60 (d = 3), versus the LCLT limit
  2(d/2π)^{d/2} ≈ 0.660 (§8).
- F3(iii): ✓ (exact counts, §8).
- F3(iv): the split N = N_1 + N_2 with N_1 ≥ N/4 and N_2 ≥ N/2 ≥ N/4 is correct. Each half is
  ≤ C_d(N/4)^{−d/2} · 2d e^{−‖x‖²_∞/(8N)} (F3(i) with m = ‖x‖_∞/2 and k ≤ N). The constant is 2 halves × 2d × 2^d C_d = 4d·2^d C_d. ✓
  Numerically the ratio to the bound is ≤ 1.04·10^{−2} (§8).
- F4: Talagrand, Publ. Math. IHES 81 (1995), Thm 4.1.1 states ∫ exp(f_c(A,x)²/4) dP ≤ 1/P(A) (checked in the text). Hence
  P(A)·P(f_c ≥ r) ≤ e^{−r²/4}. For x ∈ [0,1]^I the Euclidean distance to conv(A) is ≤ f_c(A,x) (standard; this is how Ledoux,
  *The concentration of measure phenomenon*, AMS 2001, derives his Cor. 4.10, the convex-Lipschitz concentration on [0,1]^n).
  For convex A, rescaling [a,b] → [0,1] gives exp(−r²/(4(b−a)²)). ✓
- Lemma T: A = {f ≤ m − s} is convex because f is convex. For ξ ∈ G and ξ′ ∈ A the supporting-hyperplane inequality gives
  ‖ξ′ − ξ‖ ≥ s/K, so G ⊂ {dist(·, A) ≥ s/K}. Only the gradient at points of G is used; no global Lipschitz bound is needed.
  This is the key point that a naive Lipschitz argument (constant β√(T−n)) misses. ✓

## 2. Theorem A — VALID

Checked:
- Existence of δ: if Q(w < 1) = 0 then w ≥ 1 a.s., and ⟨w⟩ = 1 forces w ≡ 1, contradicting non-degeneracy. ✓
- On E, w ≤ w̃ everywhere, since w ≤ e^{−δ} < 1 = w̃ on B and w = w̃ off B. ✓
- σ = min(τ_L, T) is a stopping time. Before σ the path is in B (σ factors e^{−δ}, j = 0, …, σ−1), and (γ_σ, σ) ∉ B, so
  w̃(γ_σ, σ) = w(γ_σ, σ). Possible values of (γ_σ, σ): either ‖γ_σ‖_∞ = L+1 with σ ≤ T, or σ = T with ‖γ_T‖_∞ ≤ L. Both lie in
  ∂B, and |∂B| ≤ T(2L+3)^d. ✓
- Strong Markov at σ (σ ≤ T ≤ t) gives Z^t ≤ E[e^{−δσ} Ŵ_t(γ_σ, σ)]. ✓
- Ŵ_t(y,s) is a mean-one martingale because w̃ is independent with mean 1. Fatou gives ⟨Ŵ⟩ ≤ 1. Ŵ is measurable with respect
  to ξ off B, hence independent of E. ✓
- Escape estimate:
  - Abel summation: E e^{−δτ} = Σ_k P(τ ≤ k)(e^{−δk} − e^{−δ(k+1)}), with e^{−δk}(1 − e^{−δ}) ≤ δe^{−δk}.
  - AM–GM: L²/(2k) + δk/2 ≥ L√δ.
  - Σ_{k≥1} e^{−δk/2} = 1/(e^{δ/2} − 1) ≤ 2/δ.
  - Hence E e^{−δτ_L} ≤ 4d e^{−L√δ} ≤ e^{−3u} for L ≥ (3u + ln 4d)/√δ, and e^{−δT} ≤ e^{−3u}. ✓
- On E ∩ {max Ŵ ≤ e^u}: Z ≤ 2e^{−2u} < e^{−u} for u > ln 2. Markov plus a union bound (no independence among the Ŵ needed)
  gives Q(max Ŵ > e^u) ≤ T(2L+3)^d e^{−u} ≤ ½ for large u. ✓
- Sizes: T ≤ 4u/δ for u ≥ δ, and 2L+1 ≤ 9u/√δ for u ≥ (2 ln 4d + 3√δ)/3. Hence |B| ≤ 4·9^d u^{1+d}/δ^{1+d/2}. ✓
- Finite horizon (N ≥ T): Ŵ_N replaces Ŵ, and ⟨Ŵ_N⟩ = 1. ✓
- Remark 2: δ = βt_0 is admissible, since w ≤ e^{−βt_0} whenever ξ ≤ ⟨ξ⟩ − 2t_0 and ln c(β) ≥ β⟨ξ⟩ (Jensen). ✓

No hypothesis beyond c(β) < ∞ and non-degeneracy is used. In strong disorder the statement is trivial. Verdict: **VALID**.

## 3. Proposition C — VALID

Checked:
- φ(x) = ∏ cos(πx_i/(2R+2)) vanishes on ‖x‖_∞ = R+1. So for x ∈ Λ_R the killed operator equals the free averaging operator,
  and the one-dimensional identity gives P_Rφ = cos(π/(2R+2)) φ. Hence P(S_m) ≥ E[φ(γ_m); S_m] = cos^m(·). ✓
- −ln cos x ≤ x² on [0,1]. ✓
- On F, F1 restricted to S_m (all terms non-negative) gives Z ≥ e^{η(m+1)} P(S_m) X_m ≥ e^{(η−θ_R)m} X_m. ✓
- X_m depends on times > m, so it is independent of F. ✓
- Uniform integrability:
  - ⟨W⟩ = 1 in weak disorder, because weak disorder ⟺ uniform integrability (standard).
  - de la Vallée-Poussin plus Jensen give a uniform bound on ⟨φ_0(X_m)⟩.
  - The splitting 1 = ⟨X_m⟩ ≤ ¼ + K·Q(X_m ≥ ¼) + ¼ gives Q(X_m ≥ ¼) ≥ 1/(2K). ✓
- The choice of m gives ¼ e^{ηm/2} > e^u, and the exponent bookkeeping gives C_C = 2(2R+1)^d ln(1/p′)/η. ✓
- Moments: ⟨Z^l⟩ ≥ e^{lu} Q(Z > e^u). ✓

Verdict: **VALID**. Literature: known in sharper form (Junk–Lacoin, Comm. Math. Phys. 406 (2025), Thm 2.1:
Q(W > u) ≍ u^{−p*(β)}, p* ∈ [1+2/d, ∞); checked in their text). The constructor's tag is correct.

## 4. Theorems B and B′ — VALID

Theorem B checked:
- Step 1: w ≥ e^{−D} and q_n^y ≥ (2d)^{−n} on Λ_n give Z ≥ e^{−D(n+1)}(2d)^{−n}|Λ_n| Ā_n ≥ e^{−D−Hn} Ā_n. ✓
- Step 2:
  - Renewal at τ gives V_n = P(τ<∞)((1+λ)M − 1). ✓
  - P(τ<∞) ≤ Σ_s min(1/|Λ_n|, C_d(2s)^{−d/2}) ≤ κ_d n^{2−d}, recomputed with the split at s = n². ✓
  - Overlap identity: A(x,t) includes the weight at time t, and Y_T(x,t) excludes it, so they are independent. Hence
    ⟨Ā²O⟩ ≤ M·E Σ_{k=1}^{L}(1+λ)^k = M(1+λ)V/λ (on the k-th collision, L_{(n,t]} = k). ✓
- Step 3: 1/(1−e^{−1})² = 2.503 ≤ 2.51. Chebyshev and Markov give Q(G) ≥ ½. Lemma T then gives the bound uniformly in T.
  Fatou is applied to the open event {ln Ā < c}. ✓
- Step 4: n = ⌊u/(2H)⌋ ≥ u/(4H) for u ≥ 4H, and u/2 − D − 1 ≥ u/4 for u ≥ 4(D+1). This gives c_B = [64(b−a)² C (4H)^{d−2}]^{−1}. ✓

Theorem B′ checked:
- P(τ ≤ N) ≤ (N−n)/|Λ_n| ≤ 2·d! K_0 u n^{−d}.
- (1+λ)^{L_{(n,N]}} − 1 vanishes on {τ > N}, which gives K² ≤ C′K_0 u^{1−d} with C′ independent of K_0.
- The good-set conditions hold for u ≥ u_B independently of K_0, because the horizon-N variance and overlap are bounded by the
  infinite-horizon ones.
- The final bound 2exp(−c u^{1+d}/K_0) follows. ✓ (Clarification P-2.)

Verdicts: **Thm B VALID**, **Thm B′ VALID**. Literature: §7 (L-3, L-4).

## 5. Theorem D — VALID

### 5.1 Parameters, (D0), Step 1
- ε_0 > 0 and (1+λ)ρ = (1 + (1+λ)π_d)/2 < 1. ✓
- t_0 exists because the left side tends to 0. ✓
- v̄ ≤ 1/(2d) gives dv ≤ ½. Then p^{ω,v} ≥ (1 − dv)/(2d) ≥ 1/(4d), the mean is vω, and the decomposition
  p^{ω,v} = (1−dv)p_0 + dv·q^ω holds, with q^ω ≥ 0 since |ω_i| ≤ 1. ✓
- Step 1 is as in Thm B, with n = ⌊u/(4H)⌋. ✓

### 5.2 Step 2 (change of measure)
- p^{ω,v} > 0 on E, so P ≪ P^ω on the first S steps, with density exp(−Σ ℓ_s). ✓
- With x = dv_sω_i ∈ [−½, ½]: E^ω ℓ_s = (1/2d) Σ_i g(x) ≤ (2d/3) v_s², using g(x) ≤ (4/3)x² (g″ ≤ 8/3). Also
  |ℓ_s| = |ln(1 ± x)| ≤ 2|x| ≤ 2dv_s, so Var ℓ_s ≤ 4d²v_s². Both inequalities were also checked numerically on [−½, ½] (§8). ✓
- Σ_2 ≤ v̄² s_*(d+2)/(d−2) = v̄ n(d+2)/(d−2), by integral comparison for a decreasing integrand. ✓
- Chebyshev: P^ω(G_ω^c) ≤ Var/(4dΣ_2^{1/2})² ≤ 4d²Σ_2/(16d²Σ_2) = ¼. This uses independence of the ℓ_s under P^ω_{y,n}; they are
  functions of independent steps (P-1). ✓
- The cost Γ is deterministic: it does not depend on ω, y or ξ. ✓
- **Π, Π̃ do not depend on ξ.** G_ω is defined through the ℓ_s only, which are functions of the steps and ω. This is the crucial
  point for convexity in Step 4, and it holds. ✓
- Markov property at n+S: the finite-sum limit argument is the same as in F1. ✓
- Integration over (y, ω): Ā_n ≥ e^{−Γ} F̄, and Π(1) ≥ ¾ because P^ω_{y,n}(G_ω) ≥ ¾ for every (ω, y). ✓
- F̄_T → F̄: after time n+S, Π is SRW conditionally on the first S steps (G_ω depends on those steps only), and γ_{n+S} ranges
  over a finite set. ✓
- Budget: (2d(d+2)/(3(d−2))) v̄ n ≤ (2d(d+2)/(3(d−2)))·v_1·u/(4H) = u/8 exactly, by the definition of v_1. Also
  4d(v̄n(d+2)/(d−2))^{1/2} ≤ u/8 iff u ≥ 256 d²(d+2)/(H(d−2)) = u_1 (using v̄ ≤ 1). Hence (D1): Φ ≤ D + u/4 + u/4 − ln F̄. ✓

### 5.3 Lemma D2 — VALID
Each of (a)–(g) checked:
- (a) y − y′ is independent of (S − S′), since (y, y′) is independent of (ω, ω′, steps) under Π̃⊗Π̃. max ν_n = 1/|Λ_n|. ✓
- (b) Conditioning on (B, B′, ε^q, ε′^q) handles the dependence between N and U. Given that, S′_s − S_s − U is a sum of N
  i.i.d. p_0-steps (p_0 symmetric, so the sign of the γ-steps is immaterial).
  - Hoeffding with means 1 − dv_r ≥ ½: P(N < s/2) ≤ exp(−2(s/2)²/(2s)) = e^{−s/4}. The exact binomial check (p = ½ is the
    worst case) gives ratio ≤ 0.13.
  - On {N ≥ s/2}: 2 ≤ N ≤ 2s, so F3(iv) gives C_1 2^{d/2} s^{−d/2} exp(−‖z−U‖²_∞/(16s)).
  - EU = (ω′−ω)R(s). Each coordinate of U − EU is a sum of 2s independent terms of range ≤ 2, so
    P(|(U−EU)_i| ≥ t) ≤ 2e^{−t²/(4s)}.
  - Splitting at ‖U − EU‖_∞ = ‖z − EU‖_∞/2 gives the factor (1+2d) and the exponent /(64s). ✓
- (c) The density of ω′ − ω is ≤ ‖1_𝔹/|𝔹|‖_∞ = 1/|𝔹| (convolution). ‖·‖²_∞ ≥ ‖·‖²_2/d. The Gaussian integral gives
  (64πds)^{d/2}, so C_3 R^{−d}. The term e^{−s/4} is uniform in (ω, ω′). ✓
- (d) R(s) ≥ ρ(s) − v̄, since v is decreasing and R(s) ≥ ∫_1^{s+1} v.
  - y^a − 1 ≥ (1 − 2^{−a})y^a for y ≥ 2.
  - c_4 ≥ ½ ln 2: c_4 → ln 2 as d → ∞, and the minimum over d ≤ 199 is 0.6054.
  - For n ≥ 6: R(s) ≥ (n/6)(s/s_*)^{2/(d+2)}.
  - R(S) ≥ (n/6)·6n^{1/(d−2)} = n^{(d−1)/(d−2)}. ✓
- (e) Time ranges:
  - s ≤ 3 < s_*: trivial bound.
  - s ≤ s_*: ⌊s_*⌋ · 2·d! n^{−d}.
  - s_* < s ≤ S: min(A, B + C) ≤ B + min(A, C), with b = 2d/(d+2) > 1 ⟺ d > 2, and Σ_{s>s_*}(s/s_*)^{−b} ≤ 1 + s_*/(b−1).
  - The e^{−s/4} sum, split at 4d ln n, gives (8d·d! ln n + 5)n^{−d}, using 1/(1 − e^{−1/4}) = 4.52 ≤ 5. ✓
- (f) After n+S both walks are SRW, and ε − ε′ has the law of a two-step SRW increment, so γ_t − γ′_t = (state at n+S) + an
  independent copy of γ_{2r}. Hence P ≤ min(m_S, C_d r^{−d/2}).
  - m_S ≤ C_3 n^{−d(d−1)/(d−2)} + e^{−n/4} ≤ 2C_3 n^{−d(d−1)/(d−2)} for large n (also m_S ≤ 1).
  - The split at r_0 = ⌈m^{−2/d}⌉ is stated explicitly. r_0·m ≤ 2m^{1−2/d}, and the tail is ≤ 2C_d m^{1−2/d}/(d−2).
    Checked numerically with an exact Hurwitz-zeta tail: max ratio 0.75.
  - (2C_3)^{1−2/d} · n^{−d(d−1)/(d−2)·(d−2)/d} = (2C_3)^{1−2/d} n^{1−d}. ✓
- (g) Union bound over t; n_2 is defined so that the log term is ≤ n^{1−d}. ✓

The v̄-dependence is explicit: only the first two terms of (e) carry 1/v̄, and 1/v̄ ≥ 1 absorbs the remaining terms into C_7.

### 5.4 Lemma D3 — VALID
- Given F_ϑ, (y, ω, y′, ω′) are known, and the future steps are independent with laws p^{ω, v_{j−n}} or p_0. ✓
- Coupling step by step with SRW steps (mismatch probability ≤ dv̄ per step). The coupled difference walk has the law of
  (γ_{2r}), which returns with probability π_d. So P(return within t_0) ≤ π_d + 2t_0 d v̄ ≤ π_d + ε_0/2. ✓
- r > t_0: Hoeffding gives N_r ≥ r/2 except with probability e^{−r/4}. Conditionally on everything except the N_r SRW steps,
  P(X_r = 0) ≤ C_d N_r^{−d/2}.
  - Σ_{r>t_0} C_d(r/2)^{−d/2} ≤ C_d 2^{d/2}(2/(d−2)) t_0^{1−d/2}.
  - Σ_{r>t_0} e^{−r/4} = e^{−t_0/4}/(e^{1/4} − 1) ≤ 3.6 e^{−t_0/4}. ✓
- Iteration at successive collision times gives P(L′ ≥ k | F_τ) ≤ ρ^k. The layer-cake formula for non-decreasing g yields
  M_1 = (1+λ)/(1−(1+λ)ρ) and M_2 = (1+λ)/(1−(1+λ)ρ)², since Σ_k (1+k)x^k = 1/(1−x)². ✓

### 5.5 Steps 4–5 and constants — VALID
- Step 4: Var F̄_T = E_{Π⊗Π}[(1+λ)^{L_{(n,T]}}] − Π(1)² = E_{Π⊗Π}[(1+λ)^{L_{(n,T]}} − 1] ≤ M_1 P(τ<∞), using Π ≤ Π̃ and a
  non-negative integrand. ✓
- Convexity: ln F̄_T is the log of Σ_γ Π(γ) c(β)^{−(T−n)} exp(β Σ_j ξ(γ_j, j)), whose coefficients do not depend on ξ, so it is
  convex and smooth. The gradient is β·(one-time marginals of μ_T). ✓
- Overlap: F̄_T²O_T = Σ_{t,x}(E_Π[∏w; γ_t = x])², and ⟨·⟩ = E_{Π⊗Π}[L_{(n,T]}(1+λ)^{L_{(n,T]}}] ≤ M_2 P(τ<∞). ✓
- Step 5:
  - F̄_T < ¼ and ⟨F̄_T⟩ ≥ ¾ imply |F̄_T − ⟨F̄_T⟩| > ½, so Chebyshev gives ≤ 4Var ≤ ¼.
  - On F̄_T ≥ ¼, β²O_T > K² implies F̄_T²O_T > K²/(16β²), and Markov gives ¼.
  - Q(G) ≥ ½, Lemma T, then Fatou (open event). ✓
- Constants:
  - s = u/2 − D − ln 4 ≥ u/4.
  - n ≥ u/(8H) for u ≥ 8H.
  - s²/(4K²(b−a)²) ≥ u²/(64K²(b−a)²) ≥ v̄u^{1+d}/(4096 β² M_2 C_7 (b−a)² (8H)^{d−1}) = c_D u^{1+d}.
  - u_D contains u_1, 4(D + ln 4), 8H and 4H(n_D+1). ✓
- Remark 1 (finite horizon):
  - N ≤ n: D(n+1) < u.
  - n < N < n+S: E_{y,n}[X] = E^ω_{y,n}[X e^{−Σ_{s≤S}ℓ_s}] for X a function of the first N−n ≤ S steps, so the same lower
    bound holds with F̄_N.
  - Step 5 holds at T = N without a limit. ✓
- Remarks 2–4: the Gaussian counterexample is correct (W is independent of ξ(0,0) and ⟨W⟩ ≤ 1). The profile constraints
  κ ∈ (½, 1 − 1/d) were rechecked. ✓

### 5.6 Attacks that failed (for the record)
1. "The good event G_ω depends on ξ, so convexity fails": no. G_ω uses only the path steps and ω.
2. "The Lipschitz constant of ln F̄_T is β√(T−n), useless": Lemma T needs the gradient bound only on G, and Q(G) ≥ ½ comes from
   the second-moment bound on F̄_T²O_T.
3. "Chebyshev for G_ω needs independence": the ℓ_s are independent under P^ω_{y,n} (P-1).
4. "Π is a mixture over ω, so F2 does not apply": F2 holds for any finite measure on paths. Mixing is absorbed into Π⊗Π, and D2
   and D3 are proved for the mixture (independent ω, ω′).
5. "Collisions at times s ≤ 3 or s > S are not covered": (e) handles s ≤ 3; (f) handles s > S via m_S.
6. "D3's renewal needs ρ(1+λ) < 1 uniformly over the starting time ϑ": yes, and it holds because v_s ≤ v̄ for every s.
7. "The infinite-horizon limit is not justified": Z ≥ e^{−D−Hn}Ā_n a.s., Ā_n ≥ e^{−Γ}F̄ a.s., and F̄_T → F̄ a.s. All are
   pathwise or finite-sum statements.
8. "Hidden dependence of u_D on u": none. n_2, n_3 depend on (d, β, law ξ) only.
9. Consistency with Thm A: A gives a lower bound with C_A ≍ δ^{−1−d/2} ln(1/p_δ). D gives c_D (tiny). No contradiction.
10. Consistency with the Gaussian obstruction (Remark 2): D uses w ≥ e^{−D} in Step 1 only, which is exactly where the Gaussian
    case fails.

## 6. Optional clarifications (not required for validity)
- **P-1 (Thm D, Step 2):** say explicitly that ℓ_1, …, ℓ_S are independent under P^ω_{y,n}. This is what the Chebyshev bound
  with variance ≤ 4d²Σ_2 uses.
- **P-2 (Thm B′):** u_B′ can be taken as u_B, independent of K_0, and c does not depend on K_0. The horizon-N variance and
  overlap are bounded by the infinite-horizon ones, so the good-set conditions hold for u ≥ u_B.
- **P-3 (Lemma D2(c)):** the max{1, ·} in the definition of C_3 is harmless but unnecessary.
- **P-4 (Lemma T):** replace "[proved; standard argument]" by a citation (L-3 below).
- **P-5 (§8 numerics):** the drifted counts are also truncated at T = 20s_*. For s ≫ s_* the collision probability decays like
  R(s)^{−d} ∝ (s/s_*)^{−2d/(d+2)}, i.e. (s/s_*)^{−1.2} for d = 3, a slow decay. So the omitted tail is an n-independent fraction
  of E[L]. Extrapolating that power law from the last window of §8 gives roughly a third. This changes constants, not the
  n^{1−d} scaling.

## 7. Literature

### 7.1 Searches (web search engine and an open scholarly citation index, 2026-12-07; query strings paraphrased)
1. Lower tail of the directed-polymer partition function with exponent d+1 (and "optimal exponent d+1 uniformly in n",
   2025–2026). Result: nothing for W_∞ or uniform in n. One engine summary claiming the opposite was an artefact of the query
   wording; it was checked against the actual papers and discarded.
2. Junk, negative moments in bounded environments: S. Junk, Comm. Math. Phys. (2022), arXiv:2105.03107, Thm 1.1(ii):
   sup_n ⟨W_n^{−ε}⟩ < ∞ for some ε > 0 (ξ bounded below, weak disorder). No tail exponent.
3. Junk–Lacoin, upper tail: Comm. Math. Phys. 406 (2025), Paper No. 48, arXiv:2405.04335, Thm 2.1 (read). Also H. Lacoin,
   "The localization transition for the directed polymer in a random environment is smooth", Publ. Math. IHÉS (2025):
   Q(sup_n W_n ≥ u) ≍ u^{−1−2/d} at β_c. Nothing on small values.
4. Ben-Ari, Ann. Inst. H. Poincaré Probab. Statist. 45 (2009) 770–792 (read):
   - R_ε(T) = −ln Q(Z(T) ≤ e^{(λ−ε)T}).
   - Cor. 1 and the Example: R_ε(T) ≍ T^{1+d} when the negative tail of the weights is light. The introduction states that for
     weights bounded below the zero-temperature analogue is ≍ T^{1+d}.
   - Lemma 4: a family of ballistically spreading paths with bounded multiplicities.
5. Cranston–Gauthier–Mountford, Ann. Appl. Probab. 19 (2009) 826–862, Thm 1.1 (as quoted by Ben-Ari): speed-T^{1+d}
   lower-tail large deviations for the zero-temperature model iff Σ f(2^n)^{−1/d} < ∞.
6. Small values of W_∞ / negative moments of all orders / concentration of log W (exponent-2 bounds):
   - P. Carmona, Y. Hu, PTRF 124 (2002), Thm 1.5 (author's revised text read): Gaussian ξ, d ≥ 3, β in the L² region,
     Q(log Z_n ≤ nβ²/2 − u) ≤ C_1 e^{−u²/C_1} for all n, u.
   - G. Moreno Flores, J. Theoret. Probab. 23 (2010), arXiv:0807.1685, Prop. 1 (read): bounded ξ, L² region,
     Q(log Z_N ≤ Nλ − u) ≤ C exp(−u²/(16Cβ²)) for all N ≥ 1, u > 0.
   - D. Lygkonis, N. Zygouras, arXiv:2005.12706, Prop. 4.1 (read): L² region,
     Q(log Z^Λ_{N,β}(x) ≤ −t) ≤ c_β exp(−t^γ/c_β), uniformly in N and Λ.
   - S. Junk, S. Nakajima, Probab. Math. Phys. 6 (2025) 819–856, arXiv:2410.06801, Thm 1.2 (read): under a concentration
     hypothesis (γ = 2 for bounded ξ) and p*(β) > 1 + 2/d, Q(Z_n ≤ 1/u) ≤ C exp(−(log u)^γ/C) for all u ≥ 1, n. They attribute
     the L²-regime case to Ben-Ari 2009; I could not locate such a statement in Ben-Ari's text.
7. Liu–Watbled (Stoch. Proc. Appl. 2009, arXiv:0812.1719); Watbled, ALEA 9 (2012); Comets–Shiga–Yoshida: concentration of
   (1/n)ln W_n at scale n (variance ∝ n). No uniform-in-n small-value bound.
8. Comets, *Directed polymers in random environments*, Saint-Flour 2016, LNM 2175 (2017): §3.6 "Concentration revisited"
   (table of contents only; content not checked).
9. Semi-discrete model (both by HKLN co-authors):
   - T. Hurth, K. Khanin, B. Navarro Lameda, arXiv:2605.09377 (2026), Thm 2.5, and arXiv:2605.23222 (2026), Thm 5 (both read):
     Gaussian noise, small β, Q(Z_0^{y,t} < e^{−u}) < c e^{−u²/c}. Exponent 2 only.
   - Neither paper restates or revises the tail conjecture of HKLN remark 3.
10. Fukushima–Junk, arXiv:2303.01918; Bates–Chatterjee, arXiv:1612.03443; Comets–Cosco–Mukherjee, arXiv:1807.03902;
    Junk–Lacoin, arXiv:2611.02998 (local limit theorem, cites HKLN); Gu–Tsai (2026). No lower-tail bound with exponent > 2.
11. Concentration tools:
    - Talagrand, Publ. Math. IHES 81 (1995), Thm 4.1.1 (read).
    - Ledoux 2001, Cor. 4.10 (statement confirmed via citing works).
    - Caravenna–Toninelli–Torri, Ann. Probab. 45 (2017) 2154–2209, Lemma 3.3 + Prop. 3.4 = Lemma T. Source: Junk–Nakajima
      write "taken directly from [CTT17, Lemma 3.3 and Proposition 3.4]".
12. Forward citations (titles screened, abstracts where relevant): HKLN (3 citing works: arXiv:2605.09377, 2605.23222,
    2611.02998); Junk–Lacoin 2025 (12); Junk 2022 (20); Moreno Flores 2010 (7); Ben-Ari 2009 (12); CGM 2009 (19);
    Carmona–Hu 2002 (151). None gives an exp(−c u^{1+d}) or exp(−c u^d) bound for the infinite-horizon W_∞, nor uniformly in n.

### 7.2 Conclusions per claim
- **Thm D (and (R) in the stated regime): new as far as we can tell.**
  - Every lower-tail bound found for W_∞, or uniform in n, has exponent ≤ 2.
  - The idea of forcing ballistic spreading of paths to reach speed T^{1+d} has a finite-horizon precedent (CGM 2009; Ben-Ari
    2009, Lemma 4).
  - The combination used here (worst-case spreading, a decaying random drift paid for by a change of measure on walk paths,
    second-moment and overlap control, Lemma T) was not found.
- **Thm B: new as far as we can tell** (exponent d). Superseded. Same method as Junk–Nakajima's proof of their Thm 1.2, plus the
  spread-out initial measure.
- **Thm B′: partly known** (order T^{1+d} at fixed ε: Ben-Ari 2009; CGM 2009). The uniform form for N ≤ K_0u was not found.
  Superseded.
- **Thm A: partly known / new.** The finite-horizon box construction is classical: it is the easy half of R_ε(T) ≍ T^{1+d}.
  The infinite-horizon statement (exit-point downstream factors controlled by Markov) is new as far as we can tell, but elementary.
- **Prop C: known in sharper form** (Junk–Lacoin 2025, Thm 2.1).
- **Lemma D2, D3:** D2 has no precedent found. D3 is a standard renewal bound.
- **Lemma T / F4: known** (CTT 2017, Lemma 3.3 + Prop. 3.4; Talagrand 1995, Thm 4.1.1).

### 7.3 Corrections to make (tags and citations; no proof changes)
- **L-1 (NOTE.md §3):** Carmona–Hu Thm 1.5 is now verified. Statement: Gaussian ξ, d ≥ 3, β² < log(1/π_d),
  Q(log Z_n ≤ nβ²/2 − u) ≤ C_1 e^{−u²/C_1} for all n ≥ 1, u > 0. Remove "not verified by us".
- **L-2 (NOTE.md §3):** "we know no explicit reference" for exp(−c u²) with compactly supported ξ is wrong. Cite Moreno Flores
  2010, Prop. 1 (L² region, uniform in N); Lygkonis–Zygouras, Prop. 4.1; and Junk–Nakajima 2025, Thm 1.2 (beyond the L² region,
  p* > 1+2/d). By Fatou all three pass to W_∞.
- **L-3 (constructor_A.md §1, NOTE ledger):** Lemma T is CTT 2017, Lemma 3.3 + Prop. 3.4 (restated as Junk–Nakajima, Thm E).
- **L-4 (constructor_A.md §0/§6; NOTE A1, A3):** the tags "new" for Thm B′ and for the finite-horizon part of Thm A should read
  "partly known (Ben-Ari 2009, Cor. 1 and introduction; CGM 2009)". Tags for Thm A (infinite horizon), B and D: "new as far as
  we can tell".
- **L-5 (constructor_A.md §7 G5):** replace "a further check is needed" by the conclusions of §7.2.
- **L-6 (NOTE.md §3):** the semi-discrete lower-tail theorem originates in arXiv:2605.09377 (Thm 2.5). arXiv:2605.23222, Thm 5,
  restates it. Neither revisits the tail conjecture.

## 8. Numerical spot checks — evidence only (`code_audit/checks.py`; outputs in `/tmp/pt_host/`)

Elementary inequalities (`python3 checks.py 1`):
- F3(iii): min over d = 3..6, n ≤ 40 of |Λ_n|/(n^d/(2·d!)) = 8.62 ≥ 1. Exact counts.
- c_4: min over d = 3..199 = 0.6054 ≥ 1/3.
- g(x) ≤ (4/3)x² and |ln(1±x)| ≤ 2|x| hold on [−½, ½] (grid of 2·10^5 points).
- D2(f): Σ_r min(m, C r^{−d/2}) ≤ (2 + 2C/(d−2)) m^{1−2/d}. Max ratio 0.75 over d ∈ {3,4,5}, C ∈ {0.2, 0.66, 1, 5}, m ∈ [10^{−12}, 1],
  computed with an exact Hurwitz-zeta tail. An earlier run of mine reported 5.89; that was an error in my own crude tail
  estimate, not in the claim.
- Exact binomial check: P(Bin(2s, ½) < s/2) ≤ e^{−s/4}, max ratio 0.132 over s ≤ 200.

Walk kernels, d = 3 (`python3 checks.py 2`):
- Exact q_t for t ≤ 60.
- C_d estimate: max_{t≤60} t^{3/2} max_z q_t^z = 0.652, against the LCLT limit 0.660.
- F3(iv): max_{N≤60, x} q_N^x / (4d·2^dC_d N^{−3/2}e^{−‖x‖²_∞/(8N)}) = 1.04·10^{−2} ≤ 1.

Lemma D2 scaling (d = 3, v̄ = 1/6 unless stated, horizon T = 20s_*):
- Independent implementation: only the difference walk is simulated, and the initial offset y − y′ is integrated out exactly
  (its law is computed by FFT for Λ_n, or in closed form for a cube). E[L_T] = Σ_s E μ(−X_s).
- The quantity reported is the normalised count E[L_T]·n²·v̄, which should be bounded if D2's n^{1−d}/v̄ scaling holds.

| start | n | E[L_T]·n²·v̄ (drift) | local slope of E[L_T] |
|---|---|---|---|
| uniform on Λ_n | 8 | 0.519 | — |
| uniform on Λ_n | 16 | 0.741 | 1.49 |
| uniform on Λ_n | 32 | 0.956 | 1.63 |
| uniform on Λ_n | 64 | 1.110 | 1.78 |
| uniform on Λ_n | 128 | 1.173 | 1.92 |
| uniform on cube ‖y‖_∞ ≤ n | 16 | 0.158 | — |
| uniform on cube | 32 | 0.185 | 1.77 |
| uniform on cube | 64 | 0.203 | 1.87 |
| uniform on cube | 128 | 0.210 | 1.95 |
| uniform on cube | 256 | 0.217 | 1.95 |

Notes on these runs:
- Relative standard errors are 1.3–2.3 %, with 2000–4000 walker pairs per row.
- Plain SRW on Λ_n gives E[L_T]·n ≈ 0.61, 0.60, 0.56 for n = 8, 16, 32, i.e. the n^{2−d} rate (truncated).
- Λ_n start with v̄ = 1/12 at n = 32: E[L_T]·n²·v̄ = 0.784, comparable to 0.956 at v̄ = 1/6.
- The normalised drifted counts saturate. Slopes approach d−1 = 2; the cube start, with its wider offsets, converges faster.
- Window decomposition, cube start, n = 256 (fractions of E[L_T]):

  | s ≤ s_* | s_* < s ≤ 5s_* | 5s_* < s ≤ 20s_* |
  |---|---|---|
  | 0.40 | 0.42 | 0.18 |

  Hence the truncation effect noted in P-5.
- Agreement with the constructor's §8: n = 32 drift, 0.0050 ± 0.0003 (theirs) versus 0.00560 ± 0.00008 (mine), about 1.9σ.
- These runs are consistent with Lemma D2; they are not part of any proof.
