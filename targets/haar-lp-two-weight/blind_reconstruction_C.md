# Blind reconstruction C — level 1

Role: independent referee (BLIND RECONSTRUCTOR, level 1). Started 2026-12-07 12:30 UTC.
Blindness: no file of `targets/haar-lp-two-weight/` other than this one (and my own scratch folder `code_blindC/`) was opened,
listed or grepped; `STATE.md`, `PROGRESS.md` and git history of this target were not read. Sources allowed: `targets/ROLES.md`,
`problems/N004-*/problem.tex`, `data/src/P011/`, the literature.

## Setting (as given)
- 𝒟 = dyadic intervals of ℝ; I± the halves; ⟨f⟩_I = |I|^{-1}∫_I f; v, w locally integrable, positive a.e.
- Δ_I f = ⟨f⟩_{I−} − ⟨f⟩_{I+}; p_I = Δ_I v/⟨v⟩_I, q_I = Δ_I w/⟨w⟩_I; w(E) = ∫_E w; p > 2, p′ = p/(p−1).
- (B1) ⟨v⟩_J⟨w⟩_J^{p−1} ≤ C_{B1};
- (B3) ∫_J (Σ_{I⊆J} |Δ_I v|² χ_I)^{p′/2} w ≤ C_{B3} v(J);
- (B5) ∫_J (Σ_{I⊆J} |p_I q_I| ⟨v⟩_I χ_I)^{p′} w ≤ C_{B5} v(J); all J ∈ 𝒟.
- C_LT = sup_J (1/v(J)) ∫_J (Σ_{I⊆J} ¼|Δ_I w|² (⟨v⟩_I/⟨w⟩_I) χ_I)^{p/(p−2)} w.

## Claim (level 1)
For every p > 2 there is Φ_p, finite on finite arguments, with C_LT ≤ Φ_p(C_{B1}, C_{B3}, C_{B5}).

## Log of completed steps
(appended below as work proceeds)

### Step 1 (12:30–12:33). Sources read
`targets/ROLES.md`; `problems/N004-*/problem.tex`; `data/src/P011/main.tex` (NTV 1999: Theorems 0.1–0.3, the four-sum
decomposition with disbalanced Haar functions, the operator T_0 with α_I = |p_I||q_I||I|). Notation used below:
a_I = ½Δ_I v, b_I = ½Δ_I w (so ⟨v⟩_{I−} = ⟨v⟩_I + a_I, ⟨v⟩_{I+} = ⟨v⟩_I − a_I, and the same for w),
V_I = ⟨v⟩_I, W_I = ⟨w⟩_I, p_I = 2a_I/V_I, q_I = 2b_I/W_I ∈ [−2,2], r = p/(p−2) > 1, r′ = p/2.
The summand of C_LT is β_I := ¼|Δ_I w|² V_I/W_I = b_I² V_I/W_I = ¼ q_I² V_I W_I.

### Step 2 (12:33–12:42). Probabilistic reformulation and heuristics (evidence only)
- On (J, dx/|J|) the maps x ↦ V_n(x), W_n(x) (averages over the generation-n dyadic interval containing x) are martingales.
  Under the w-measure Q = (w/w(J))dx one has Q(I−|I) = (1+q_I/2)/2, so V has Q-drift a_I b_I/W_I = ¼ p_I q_I V_I,
  i.e. **(B5) is exactly the L^{p′}(Q) control of the total variation of the Q-drift of V**, and (B3) controls the square
  function of the Q-martingale part of V. Also V/W is a Q-martingale.
- Scaling: v→λv, w→μw multiplies C_B1 by λμ^{p−1}, C_B3 and C_B5 by (λμ^{p−1})^{1/(p−1)}, C_LT by (λμ^{p−1})^{2/(p−2)}.
- Consistency checks: the single term I = J of C_LT is ≤ 4^{-r}|q_J|^{2r} C_B1^{2/(p−2)}; for v ≡ const the claim reduces to a
  bounded-submartingale estimate and holds with C_LT ≲ C_B1^{2/(p−2)}; a "chain" example (⟨v⟩ ×λ^{p−1}, ⟨w⟩ ×λ^{−1} per level,
  N levels) makes C_LT ~ N but also C_B3 ~ N, so it is not a counterexample. Key algebraic fact: (VW)^r = V^{p′}(VW^{p−1})^{r/(p−1)},
  so along paths with bounded A_p ratio the growth of the C_LT summands is the growth of V^{p′}, which is controlled by a
  maximal-function testing condition. This suggested the proof route below.

### Step 3 (12:42). Proof route found (to be verified numerically and written in full)
(a) (B1)+(B3)+(B5) ⇒ maximal testing ∫_J (M_J v)^{p′} w ≤ C_M v(J) [Doob decomposition of V under Q + Burkholder].
(b) (B1)+(B5)+(a) ⇒ Carleson estimate Σ_{I⊆J} q_I² Φ_I |I| ≤ K v(J), Φ_I = V_I^{1+2/p} W_I^{2−2/p}
    [discrete second difference of Φ(V,W) = V^{1+2/p}W^{2−2/p}; the cross term is handled by Hölder(p′,p) between (B5) and (a)].
(c) (b)+(B1) ⇒ C_LT ≤ ((r/4)K)^r [expansion (Σu)^r ≤ rΣ u (tail)^{r−1}, Hölder, bootstrap on truncated trees].

### Step 4 (12:43–12:50). Numerical check of every link (evidence only; code in `code_blindC/`)
`constants.py` computes, for piecewise-constant v, w on the 2^N cells of [0,1), the exact values of C_B1, C_B3, C_B5, C_LT,
the maximal testing constant C_M, the Carleson constant K of (b) and the cross-term constant KX of Lemma C below (suprema over
all dyadic J ⊆ [0,1)), and the explicit right-hand sides of the proof. `check_random.py` (300 random pairs: log-normal,
multiplicative cascades, sparse spikes, correlated pairs w = v^γ·noise; N = 3..9; p ∈ {2.2, 2.5, 3, 4, 6, 10}) and
`adversarial.py` (hill climbing on log v, log w, N = 6, 6 restarts × 1500 moves, maximizing each ratio) found
max(C_M / bound) = 0.57, max(KX / bound) = 0.999998 (approached from below; equality case of Hölder when one interval carries
everything and (B1) is attained there), max(K / bound) = 0.18, max(C_LT / ((r/4)K)^r) = 0.80 (random, p = 10) and 0.66
(adversarial, p = 6). No violation of any inequality of the chain. These numbers are only a check of the algebra and constants.

### Step 5 (12:50–12:55). Full proof written (below); `bruteforce_check.py` re-implements C_B1, C_B3, C_B5, C_LT with naive
loops and agrees with `constants.py` to relative error 7·10^{−16} (40 random trees, N ≤ 4); chain example run (see check (3)).

### Step 6 (12:55–12:58). Line-by-line re-check of the written proof (constants c1, c2, the exponent identities
1/r′ = 2/p, 1/r = (p−2)/p, (p′−1)p = p′, 2/p − (p−2)/(p(p−1)) = p′−1, α+β = 3, and the simplification of (r/4)K in §6;
the closed form of §6 was also compared numerically with the composition of the bounds of Lemmas A, C, D for 10⁴ random
(p, C1, C3, C5): agreement to relative error 5·10^{−13}); scope/caveats and verdict added.

---------------------------------------------------------------------------------------------------------------------------

## Reconstructed proof (complete)

### 0. Notation and conventions
Fix p > 2, p′ = p/(p−1) ∈ (1,2), r = p/(p−2) > 1, r′ = r/(r−1) = p/2. For I ∈ 𝒟 write V_I = ⟨v⟩_I > 0, W_I = ⟨w⟩_I > 0
(positivity a.e. of v, w), a_I = ½Δ_I v, b_I = ½Δ_I w, s_I = a_I/V_I = p_I/2, t_I = b_I/W_I = q_I/2. Since
V_{I−} = V_I + a_I = V_I(1+s_I), V_{I+} = V_I − a_I = V_I(1−s_I) and both are ≥ 0, we have |s_I| ≤ 1, |t_I| ≤ 1.
C1 := C_{B1}, C3 := C_{B3}, C5 := C_{B5} (assumed finite; otherwise there is nothing to prove). Identities used throughout:
 |Δ_I v|² = 4a_I², ¼|Δ_I w|² V_I/W_I = b_I² V_I/W_I = ¼ q_I² V_I W_I =: β_I, |p_I q_I| V_I = 4|a_I b_I|/W_I.
Elementary consequence of (B1): for every I, (i) V_I^{p′} ≤ C1^{1/(p−1)} V_I/W_I; (ii) V_I^{2/p} W_I^{(p−2)/p} ≤ C1^{(p−2)/(p(p−1))} V_I^{p′−1}
[from W_I ≤ C1^{1/(p−1)} V_I^{−1/(p−1)} and 2/p − (p−2)/(p(p−1)) = 1/(p−1) = p′−1]; (iii) Φ_I := V_I^{1+2/p} W_I^{2−2/p}
= V_I (V_I W_I^{p−1})^{2/p} ≤ C1^{2/p} V_I.

### 1. Cited theorems (exact hypotheses)
- **Doob's maximal inequality.** If (M_n)_{n=0}^N is a martingale on a probability space and 1 < q < ∞, then
  ‖max_{n≤N}|M_n|‖_q ≤ q′ ‖M_N‖_q.
- **Burkholder's square-function inequality.** If (M_n)_{n=0}^N is a real martingale (any filtration) with M_0 = 0 and
  differences D_k = M_{k+1} − M_k, and 1 < q < ∞, then ‖M_N‖_q ≤ c_q ‖(Σ_{k<N} D_k²)^{1/2}‖_q with c_q depending only on q
  (D. L. Burkholder, Martingale transforms, Ann. Math. Statist. 37 (1966) 1494–1504); the sharp value c_q = q*−1,
  q* = max(q, q′), is due to Burkholder, Boundary value problems and sharp inequalities for martingale transforms, Ann. Probab.
  12 (1984) 647–702. With q = p′ ∈ (1,2): q′ = p, q* − 1 = p − 1, hence (with Doob)
  E max_{n≤N}|M_n|^{p′} ≤ (p(p−1))^{p′} E (Σ_{k<N} D_k²)^{p′/2}. (If one prefers not to use the sharp value, replace (p(p−1))^{p′}
  by (p c_{p′})^{p′} everywhere below; the conclusion is unchanged.)
Nothing else is cited (no Sawyer/NTV/Lai–Treil theorem is used).

### 2. Lemma A (maximal testing). For every J ∈ 𝒟,
 ∫_J (M_J v)^{p′} w ≤ C_M v(J),  M_J v(x) := sup{V_I : x ∈ I ⊆ J, I ∈ 𝒟},
 C_M := 3^{1/(p−1)} [ C1^{1/(p−1)} + (p(p−1))^{p′} C3 + 4^{−p′} C5 ].

*Proof.* Fix J and N ≥ 1. For x ∈ J and 0 ≤ n ≤ N let I_n(x) be the dyadic interval of length 2^{−n}|J| containing x,
V_n(x) = V_{I_n(x)}, W_n, a_n, b_n, t_n, p_n, q_n likewise, and ε_n(x) = +1 if x lies in the left half of I_n(x), −1 otherwise.
Then pointwise V_{n+1} = V_n + ε_n a_n. Let Q be the probability dx·w/w(J) on J and F_n the σ-algebra generated by the
intervals of length 2^{−n}|J|. For I = I_n(x): Q(I−)/Q(I) = w(I−)/w(I) = W_{I−}/(2W_I) = (1+t_I)/2, so E_Q[ε_n | F_n] = t_n.
Put D_n := a_n(ε_n − t_n), M_n := Σ_{k<n} D_k. Then (M_n)_{n≤N} is a Q-martingale (finitely many atoms, so all moments are
finite), M_0 = 0, and V_n = V_0 + M_n + Σ_{k<n} a_k t_k with |a_k t_k| = |a_k b_k|/W_k = ¼|p_k q_k| V_k. Hence
 max_{n≤N} V_n ≤ V_0 + max_{n≤N}|M_n| + ¼ Σ_{k<N} |p_k q_k| V_k,
and by (x+y+z)^{p′} ≤ 3^{p′−1}(x^{p′}+y^{p′}+z^{p′}):
 E_Q max_{n≤N} V_n^{p′} ≤ 3^{p′−1} [ V_0^{p′} + E_Q max_{n≤N}|M_n|^{p′} + 4^{−p′} E_Q (Σ_{k<N}|p_k q_k| V_k)^{p′} ].
- V_0^{p′} ≤ C1^{1/(p−1)} V_0/W_0 = C1^{1/(p−1)} v(J)/w(J) by 0(i).
- |ε_k − t_k| ≤ 1 + |t_k| ≤ 2, so D_k² ≤ 4a_k² = |Δ_{I_k}v|². By §1 and (B3):
  E_Q max|M_n|^{p′} ≤ (p(p−1))^{p′} E_Q(Σ_{k<N} |Δ_{I_k} v|²)^{p′/2} ≤ (p(p−1))^{p′} w(J)^{−1} ∫_J (Σ_{I⊆J} |Δ_I v|² χ_I)^{p′/2} w
  ≤ (p(p−1))^{p′} C3 v(J)/w(J).
- Σ_{k<N}|p_k q_k| V_k(x) ≤ Σ_{x∈I⊆J} |p_I q_I| V_I, so by (B5) E_Q(Σ_{k<N}|p_k q_k|V_k)^{p′} ≤ C5 v(J)/w(J).
Multiplying by w(J): ∫_J max_{n≤N} V_n^{p′} w ≤ C_M v(J) (note 3^{p′−1} = 3^{1/(p−1)}). As N → ∞, max_{n≤N} V_n ↑ M_J v pointwise;
monotone convergence gives the claim. ∎

### 3. Lemma B (two-variable inequality). Let α = 1 + 2/p, β = 2 − 2/p (so α, β ∈ (1,2), α + β = 3) and
F(s,t) := ½[(1+s)^α(1+t)^β + (1−s)^α(1−t)^β] − 1 on [−1,1]². Then
 F(s,t) ≥ c1 t² − c2 |s||t|,  c1 := β(β−1)2^{β−3} = (p−1)(p−2) 2^{−2/p}/p²,  c2 := 2αβ = 4(p+2)(p−1)/p².

*Proof.* F is continuous on the closed square and C^∞ inside. (1) F(s,0) = ½[(1+s)^α + (1−s)^α] − 1 ≥ 0 by convexity of
x ↦ x^α. (2) g(t) := (1+t)^β + (1−t)^β − 2 is even, g(0) = g′(0) = 0 and for 0 ≤ t < 1,
g″(t) = β(β−1)[(1+t)^{β−2} + (1−t)^{β−2}] ≥ β(β−1)[2^{β−2} + 1] ≥ β(β−1)2^{β−1} (β − 2 < 0); hence g(t) ≥ β(β−1)2^{β−2}t²
on [−1,1] (continuity at ±1) and F(0,t) = g(t)/2 ≥ c1 t². (3) G := F(s,t) − F(s,0) − F(0,t) vanishes on the axes and
G(s,t) = ∫_0^s∫_0^t ∂_σ∂_τ F, where ∂_σ∂_τF = ½αβ[(1+σ)^{α−1}(1+τ)^{β−1} + (1−σ)^{α−1}(1−τ)^{β−1}] ∈ [0, αβ 2^{α+β−2}] = [0, 2αβ]
(exponents α−1, β−1 > 0). So G ≥ −2αβ|s||t| and F = F(s,0) + F(0,t) + G ≥ c1 t² − c2|s||t|. ∎

### 4. Lemma C (Carleson estimate). For every J ∈ 𝒟,
 Σ_{I⊆J} q_I² Φ_I |I| ≤ K v(J),  K := (4/c1) C1^{2/p} + (c2/c1) · KX,  KX := C1^{(p−2)/(p(p−1))} C5^{1/p′} C_M^{1/p}.

*Proof.* Let Φ(x,y) = x^α y^β. By homogeneity, for every I,
 ½[Φ(V_{I−},W_{I−}) + Φ(V_{I+},W_{I+})] − Φ(V_I,W_I) = Φ_I F(s_I,t_I) ≥ Φ_I (c1 q_I²/4 − c2 |p_I q_I|/4)   (Lemma B).
Multiply by |I| and sum over I ⊆ J with |I| ≥ 2^{−N}|J|; since |I±| = |I|/2 the left side telescopes:
 Σ_{I} |I| Φ_I F(s_I,t_I) = Σ_{I′⊆J, |I′| = 2^{−N−1}|J|} |I′| Φ_{I′} − |J|Φ_J ≤ C1^{2/p} Σ_{I′} |I′| V_{I′} = C1^{2/p} v(J)   (0(iii)).
Hence (c1/4) Σ_I q_I² Φ_I |I| ≤ C1^{2/p} v(J) + (c2/4) Σ_I |p_I q_I| Φ_I |I|. For the cross term, using W_I|I| = w(I) and 0(ii):
 |p_I q_I| Φ_I |I| = (|p_I q_I| V_I) · V_I^{2/p} W_I^{(p−2)/p} · w(I) ≤ C1^{(p−2)/(p(p−1))} (|p_I q_I| V_I) V_I^{p′−1} w(I),
and since V_I ≤ M_J v(x) for x ∈ I ⊆ J, by Hölder with exponents (p′, p), (p′−1)p = p′, (B5) and Lemma A,
 Σ_{I⊆J} (|p_I q_I| V_I) V_I^{p′−1} w(I) = ∫_J Σ_{I⊆J} |p_I q_I| V_I V_I^{p′−1} χ_I w ≤ ∫_J (Σ_{I⊆J} |p_I q_I| V_I χ_I)(M_J v)^{p′−1} w
 ≤ (C5 v(J))^{1/p′} (C_M v(J))^{1/p} = C5^{1/p′} C_M^{1/p} v(J).
So (c1/4) Σ_{|I|≥2^{−N}|J|} q_I² Φ_I |I| ≤ C1^{2/p} v(J) + (c2/4) KX v(J); let N → ∞. ∎

### 5. Lemma D (bootstrap). C_LT ≤ ((r/4) K)^r.

*Proof.* Fix J_0 ∈ 𝒟 and N; let 𝒯 = {I ∈ 𝒟 : I ⊆ J_0, |I| ≥ 2^{−N}|J_0|} (finite). For I ∈ 𝒯 put S_I := Σ_{K∈𝒯, K⊆I} β_K χ_K
and X(I) := ∫_I S_I^r w. Each X(I) is finite (finitely many finite β_K, w ∈ L¹(J_0)) and v(I) > 0, so
Λ := max_{I∈𝒯} X(I)/v(I) < ∞.
(i) Expansion. For x ∈ I let I = K_0 ⊋ K_1 ⊋ … ⊋ K_m be the intervals of 𝒯 containing x and contained in I, u_j = β_{K_j},
T_j = Σ_{i≥j} u_i (so T_j = S_{K_j}(x), T_{m+1} = 0). Since r > 1, T_j^r − T_{j+1}^r ≤ r u_j T_j^{r−1} (mean value theorem), so
S_I(x)^r ≤ r Σ_{K∈𝒯, x∈K⊆I} β_K S_K(x)^{r−1}. Integrating against w over I:
 X(I) ≤ r Σ_{K∈𝒯, K⊆I} β_K ∫_K S_K^{r−1} w ≤ r Σ_K β_K X(K)^{1/r′} w(K)^{1/r}   (Hölder, exponents r′ = r/(r−1) and r)
 ≤ r Λ^{1/r′} Σ_{K⊆I} β_K v(K)^{1/r′} w(K)^{1/r}.
(ii) Algebra. With 1/r′ = 2/p and 1/r = (p−2)/p:
 β_K v(K)^{1/r′} w(K)^{1/r} = ¼ q_K² V_K W_K · |K| V_K^{2/p} W_K^{(p−2)/p} = ¼ q_K² Φ_K |K|.
(iii) By Lemma C, X(I) ≤ (r/4) Λ^{1/r′} K v(I) for every I ∈ 𝒯, so Λ ≤ (r/4) K Λ^{1−1/r}, i.e. Λ ≤ ((r/4)K)^r (trivial if Λ = 0).
Hence ∫_{J_0} (Σ_{K∈𝒯} β_K χ_K)^r w ≤ ((r/4)K)^r v(J_0) for all N; monotone convergence in N gives
(1/v(J_0)) ∫_{J_0} (Σ_{I⊆J_0} β_I χ_I)^r w ≤ ((r/4)K)^r. Take the supremum over J_0. ∎

### 6. Theorem (the claim, with explicit Φ_p). For every p > 2,
 C_LT ≤ Φ_p(C_{B1}, C_{B3}, C_{B5}) := [ (2^{2/p} p/(p−2)²) · ( (p²/(p−1)) C1^{2/p} + (p+2) C1^{(p−2)/(p(p−1))} C5^{(p−1)/p} M_p^{1/p} ) ]^{p/(p−2)},
 M_p := 3^{1/(p−1)} [ C1^{1/(p−1)} + (p(p−1))^{p/(p−1)} C3 + 4^{−p/(p−1)} C5 ].
*Proof.* Lemmas A, C, D, and (r/4)(4/c1) = p³2^{2/p}/((p−1)(p−2)²), (r/4)(c2/c1) = p(p+2)2^{2/p}/(p−2)². Φ_p is finite and
increasing in each argument. ∎

**Consistency checks.** (1) Homogeneity: under v → λv, w → μw both sides scale by (λμ^{p−1})^{2/(p−2)} (C1 by λμ^{p−1};
C3, C5, C_M by (λμ^{p−1})^{1/(p−1)}; K by (λμ^{p−1})^{2/p}). (2) Only the "v-side" data (B3), (B5) and (B1) enter; (B3) enters only
through the maximal testing constant C_M, so in fact C_LT ≤ ((r/4)K)^r with K depending on (C1, C5, C_M) only.
(3) Numerical evidence that (B1) alone does not bound C_LT [`code_blindC/chain_example.py`, output `chain_example_out.txt`]: nested
J_k = [0,2^{−k}), ⟨v⟩_{J_k} = (2θ)^k, ⟨w⟩_{J_k} = (2θ)^{−k/(p−1)}, v, w constant on the rings J_k∖J_{k+1}, p = 3. Then C_B1 = 1
for all θ, K, while (K = 320) θ = 0.8: C_LT = 0.008, C_M = 3.0, C_B3 = 5.2, C_B5 = 3.2; θ = 0.95: C_LT = 0.21, C_M = 12.7,
C_B3 = 38.7, C_B5 = 35.7; θ = 0.99: C_LT = 1.43, C_M = 61.9, C_B3 = 211, C_B5 = 212 (C_LT keeps growing as θ → 1, in line with
the heuristic C_LT ≍ number of effective levels ≍ (1−θ)^{−1} of Step 2). So some control of the growth of ⟨v⟩ seen from w is
indispensable; in the proof it enters exactly once, through the Hölder pairing (B5) × C_M of the mixed term of the potential
Φ = V^{1+2/p}W^{2−2/p}.

**Mechanism in one sentence.** The bootstrap (Lemma D) converts the L^{p/(p−2)}(w)-testing condition into the linear Carleson
sum Σ q_I² V_I^{1+2/p} W_I^{2−2/p} |I|, which is the second-difference budget of the potential V^{1+2/p}W^{2−2/p} ≤ C1^{2/p}V; its only
negative (mixed) part is |p_I q_I| times the same potential, and that is bounded by Hölder between (B5) and the maximal-function
testing condition, which in turn follows from (B3)+(B5)+(B1) by the Doob decomposition of ⟨v⟩_I under the w-measure.

## Scope and caveats
- What is verified is exactly the stated implication C_LT ≤ Φ_p(C_B1, C_B3, C_B5), with C_LT as defined in the task (weights χ_I).
  If the condition (M2) used elsewhere in the project carries the squares of the v-adapted Haar functions
  H_I = V_I^{−1}(V_{I+}χ_{I−} − V_{I−}χ_{I+}) instead of χ_I (which is what the second sum of the NTV four-sum decomposition
  produces), it is also controlled, because H_I² ≤ 4χ_I gives that version ≤ 4^r C_LT. Whether (M2) is one of these two forms was
  not checked (blindness rule).
- No comparison with the project's written proof was made: under the blindness rule I opened no other file of this target. The
  coordinator should compare this route (maximal testing → Carleson estimate for V^{1+2/p}W^{2−2/p} → bootstrap) with the written one.
- Relation to the literature. The lemma is a statement about real-variable conditions only and does not by itself contradict
  the 1999 remark of NTV (no proof given), Nazarov's unpublished example (a single operator related to Haar multipliers, as
  reported by Vuorinen 2016) or the Hilbert-transform counterexample of Alexis–Sawyer–Uriarte-Tuero, which concern other
  operators or single-operator testing. However, combined with the project's characterization (ii) and implication (iii) of
  `problem.tex`, it would give a Sawyer-type characterization of sup_σ‖T_σ‖ for every p > 2 (and, by duality, for p < 2). That
  would conflict with the NTV remark if that remark is read as being about the uniform family {T_σ}. This downstream combination is
  outside the level-1 claim and was not audited here; a separate hostile audit of (ii), and of the identification of (M2) with C_LT,
  is recommended before any such conclusion is stated.
- Numerics (Steps 4–5 and check (3)) are evidence only; none of them is used in the proof.

## Verdict (level 1)
**VALID.** I reconstructed independently a complete proof of the claim from the hypotheses (B1), (B3), (B5) alone:
C_LT ≤ Φ_p(C_B1, C_B3, C_B5) with the explicit Φ_p of §6, namely
 Φ_p = [ (2^{2/p}p/(p−2)²)·( (p²/(p−1))·C_B1^{2/p} + (p+2)·C_B1^{(p−2)/(p(p−1))}·C_B5^{(p−1)/p}·M_p^{1/p} ) ]^{p/(p−2)},
 M_p = 3^{1/(p−1)}[ C_B1^{1/(p−1)} + (p(p−1))^{p/(p−1)} C_B3 + 4^{−p/(p−1)} C_B5 ]  (bound for the maximal testing constant).
Cited theorems: Doob's maximal inequality and Burkholder's square-function inequality (any finite constant suffices; sharp
constant q*−1 used for explicitness). The comparison with the project's written proof is still to be done (blindness rule).
Finished 12:58 UTC (about 30 minutes of the 3.5-hour box used; the remaining time was not needed).
