# nazarov-q9 — hostile audit, with literature duty

Auditor: hostile auditor (fresh agent), 2026-12-06.

Version audited:
- `constructor_A.md` (415 lines, md5 838e12bdf66722dbb38d2e161e61dee8);
- `NOTE.md` (123 lines, md5 eec1e6baaebeeb334f12d62814bb581b), ledger §6;
- `code_A/verify_constants.py` (md5 ce7e80efafb638bcead11087f98ece47).

My independent code is in `/tmp/q9audit/` and is not part of the repository (described in §8). Nothing in `code_A/` was modified.

## 0. Verdict

**No fatal error found. The negative answer to Nazarov's question (C3) stands.**

| Claim | Verdict |
|---|---|
| C1 transfer M ≥ 𝒮/2 | VALID |
| C2 upper bounds (Prop. 2.1, 2.2) | VALID |
| C3 main theorem (Theorem A) | VALID |
| C4 C(K) ≥ 6·10⁻⁶ ln ln K − C′ | VALID, but far from sharp: see finding F1 |
| C5 other λ (2^{−Lt}; families containing dilates of {1,…,2^T}) | VALID WITH FIXES (one-line padding fix in (b), §5) |
| C6 no L^p(ℓ¹) → L^{p,∞} bound | VALID |
| C7 submultiplicativity / dichotomy; K-label tail bound | VALID |
| C8 numerics | reproduced in part (block Monte Carlo agrees, §8) |

Two points matter for the ledger.

- **Finding F1 (significant, not fatal).** The same construction gives **C(K) ≥ c ln K − C′** with c = 1.9·10⁻⁸ (proof in §6). Together with C2 this gives **C(K) ≍ log K**. For the span version (λ_max/λ_min ≤ Λ) the order is **log log Λ**.
  - This contradicts the constructor's heuristic that "this mechanism cannot give more than O(log log K)" (after Cor. 4.1, Remark 3.7, §7). It also contradicts the open items in NOTE (status bullet, §4(c), §4(e), §5, C9).
  - The fix is to choose the diagonal with hindsight: the "terminal" diagonal a* = J_{m+1} − μ_{J_{m+1}} − L/2. It gains ≥ γ in a positive fraction of **all** m phases, not only along runs of consecutive successful phases.
  - The proof in §6 is short and uses only Lemma 3.1, Kolmogorov's inequality and Berry–Esseen. Numerics support it strongly (§8).
  - Per ROLES.md, F1 needs its own hostile audit and blind reconstruction before it enters the ledger as [proved].
- **Novelty: NEW AS FAR AS WE CAN TELL.** This covers the negative answer, the construction and the order log K. Searches are listed in §9.

## 1. C1 (Lemma 1.1, transfer): VALID

I re-derived every line.
- Fix a ∈ Z and the single dilation t′ = 2^{−a}. Label t gets radius r_t = λ_t t′ = 2^{−(t+a)}.
- For t + a ≥ 0, write D_{t+a}(x) = [c, c + r_t) with c ≤ x < c + r_t. Then c > x − r_t and c + r_t ≤ x + r_t. The interval is half-open on the right, so D_{t+a}(x) ⊂ (x − r_t, x + r_t) (open interval, as in Nazarov's definition).
- Since |D_{t+a}(x)| = r_t, we get A(1_{E_t}, x, r_t) ≥ |E_t ∩ D_{t+a}(x)|/(2r_t) = ½ dens(E_t, D_{t+a}(x)).
- Drop the terms with t + a < 0 (they are ≥ 0) and set j = t + a. As t runs over Z, j covers every j ≥ 0 exactly once. Hence M(x) ≥ ½ Σ_{j≥0} dens(E_{j−a}, D_j(x)).
- Each a is matched by its own single t′ = 2^{−a}. So sup_a of the right side is ≤ sup_{t′} of the left side.
- Boundary effects: none. For x ∈ [0,1) and j ≥ 0 we have D_j(x) ⊂ [0,1), and the inequality is pointwise for every x ∈ [0,1).
- Indexing: Nazarov indexes k ≥ 1 and does not require the λ_k to be ordered. Put f_{t+1} = 1_{E_t} and λ_{t+1} = 2^{−t}, and set f_k = 0 for the other k.

The factor ½ is sharp for this argument and is harmless.

Numerical check (§8, item 1): I computed the original continuous M exactly on 8 families of explicit partitions, at 60 random points each. Everywhere min(M − 𝒮/2) ≥ 0.18, and M/𝒮 ∈ [0.60, 1.76].

## 2. C2 (Propositions 2.1, 2.2): VALID

**Prop. 2.1.**
- M ≤ Σ_k M_HL f_k pointwise.
- Off ⋃_k{g_k > y}, each (g_k − δ)_+ ≤ y − δ, and Σ g_k ≤ Kδ + Σ(g_k − δ)_+ = y/4 + Σ min((g_k−δ)_+, y−δ).
- Layer cake: ∫ min((g_k−δ)_+, y−δ) = ∫_δ^y |{g_k > s}| ds ≤ C_HL a_k ln(y/δ).
- Chebyshev at level 3y/4. All steps check out.
- Melas (Ann. of Math. 157 (2003) 647–688) is cited correctly. Only C_HL < ∞ is used.

**Prop. 2.2.**
- N = ⌊log₂Λ⌋ + 1 > log₂Λ, so the N classes [2^qλ_*, 2^{q+1}λ_*) cover [λ_*, Λλ_*].
- A(f,x,h) ≤ (H/h)A(f,x,H) for h ≤ H, with H/h ≤ 2.
- The merged functions F_q give a fancy maximal function with ≤ N nonzero functions. Correct.

## 3. C3 (Theorem A): VALID

I read §3.1–3.6 line by line and re-derived every identity and inequality. Details follow.

**§3.1 (parameters).**
- s_k = 1000·2^{2m−k} gives s_k = 2s_{k+1}, s_m ≥ 2000 and 10 | s_k.
- n_k = s_k² = 10⁶·4^{2m−k}, so 100 | n_k; ηn_k and n′ = 0.99n_k are integers.
- √L = 18s_1 = 9000·4^m, and L is even.
- T = Σ 2s_k³ + 324 s_1² ≤ (16/7)s_1³ + s_1³ < 4s_1³ = 5·10⁸·2^{6m} < 2^{6m+29}. This holds for all m, not only for the m sampled by the checker.
- E_t = {τ = t} depends on b_1..b_D only. So each E_t is a finite union of dyadic intervals of length 2^{−D}, the E_t partition [0,1), and Σ‖1_{E_t}‖₁ = 1.
- D and T are finite, so the construction is finite.

**§3.2 (identities).**
- (3.1): under normalised measure on D_j(x), b_{j+1}..b_D are i.i.d. fair, so τ ~ μ_j(x) + R_j. I also verified this by brute force on all dyadic intervals of a depth-10 digit-sum labelling (§8, item 2).
- (3.2): the dropped terms j > D are ≥ 0.
- (3.3): y_{j+1} − y_j = 1 − w_{j+1}b_{j+1} + w_{j+1}/2. In phase k this is 1 + ξ, with ξ = s_k(1 − 2b) symmetric, independent of 𝓕_j, and Eξ² = s_k².
- Variance formula: V_j = n_k(n_k − i) + Σ_{k′>k} n_{k′}² + L/4, using s_k² = n_k.
- (3.4), for general m: V′_j ≥ 0.99n_k². Also Σ_{k′>k} n_{k′}² ≤ n_k²/15 and L/4 = 2.025·10⁷·16^m ≤ 2.025·10⁻⁵ n_k². So V_j ≤ 1.06669 n_k² and √V_j < 1.0329 n_k.
- (3.5): 9000/(0.994·10⁶) = 0.009054 < 0.0091.

**Lemma 3.1 (local lower bound).**
- Step 1.
  - P_n = Π(2i−1)/(2i) ≥ 1/(2√n). The induction step reduces to 4n² + 4n + 1 ≥ 4n² + 4n.
  - Ratio of binomial probabilities: Π_{i≤d}(n−i+1)/(n+i) ≥ (1 − 2d/n)^d with 2d/n ≤ √2/√n = 2/√L.
  - ln(1−x) ≥ −x − x² on [0,½] (I checked the derivative x(1−2x)/(1−x) ≥ 0). Then exp(−1 − 2/√L)/√(2L) ≥ 0.2601/√L ≥ 1/(4√L).
- Step 2. Berry–Esseen for independent, non-identically distributed, mean-zero summands with finite third moments, with C₀ ≤ 0.7975 (van Beek 1972; also Shevtsova 2010, 0.5600). The hypotheses hold: the summands are bounded and independent, and σ > 0. The bound Σw³/8 ≤ (u_k/8)·4V′_j uses w_{i′} ≤ u_k for i′ > j ≥ J_k. Correct.
- Step 3.
  - Convolution: π_j(z) ≥ (1/(4√L)) Pr[|W_j − c| ≤ √L/2].
  - |c − EW_j| = |z − m_j| ≤ √V_j ≤ σ′ + √L/2, so the standardised endpoints satisfy |·| ≤ 1 + √L/σ′ < 1.0091.
  - The two-sided Kolmogorov error is 2Δ. This is valid for closed windows because Φ is continuous.
  - Gaussian part ≥ (√L/σ′)φ(1.0091) and error ≤ (0.7975/9)√L/σ′, using u_k ≤ 2s_1 = √L/9.
  - Result: π_j ≥ 0.03775/σ′ ≥ 1/(32√V_j).
- Lattice structure: W_j lives on 2s_m Z. This is irrelevant: Berry–Esseen does not need smoothness, and the window √L contains about 4.5·2^m lattice points.
- Exact check at the real parameters, m = 1, 2, 3, every phase k, i ∈ {0, ηn_k/2, ηn_k}, 200 points z each: min π_j(z)√V_j = 0.2420 (≈ φ(1)), against the claimed 1/32 (§8, item 3).

**Lemma 3.2.**
- (i) On A_k, |y_j| ≤ 0.91n_k ≤ 0.994n_k ≤ √V_j, so Lemma 3.1 applies. The argument j − a − μ_j is an integer. The sum is ≥ (ηn_k + 1)/(33.06 n_k) > 3.02·10⁻⁴.
- (ii) On an atom of 𝓕_{J_k} inside G, a and y_{J_k} are fixed and the ξ's are i.i.d. Then |y_{J_k+i}| ≤ 0.1n_k + 0.01n_k + |Z_i|. Kolmogorov's maximal inequality (hypotheses: independent, mean zero, L²) gives ≤ ηn_k·s_k²/(0.8n_k)² = η/0.64. Correct.
- (iii)
  - A_k ∈ 𝓕_h. On an atom of 𝓕_h inside A_k, y_{J_{k+1}} = y_h + n′ + N′, where N′ is a sum of n′ i.i.d. ±s_k steps and Var N′ = 0.99n_k².
  - B_k = {N′ ∈ c′ ± 0.025n_k} with c′ ∈ [−1.9n_k, −0.08n_k].
  - Standardised window ⊂ [−1.9347, 1.9347], with width 0.05025. Mass ≥ 0.003084, and the Berry–Esseen error 2Δ ≤ 2C₀/√n′ < 0.000802.
  - The tower step uses (ii). Result: q₀ = 1/450 is valid.
  - Exact worst-case probabilities at the real parameters for m = 1..3 are 0.00324–0.00330, against the 0.002282 used (§8, item 3).
- Remark: for k = m, B_m uses n_{m+1} := n_m/4. This is consistent and only makes events smaller.

**Lemma 3.3 (runs).**
- a_r is 𝓕_{J_{k_r}}-measurable, and |y_{J_{k_r}}(a_r)| ≤ ½, because y(a) runs over a translate of Z as a varies.
- H_k ∈ 𝓕_{J_k}. On H_k, |y_{J_k}(a_r)| ≤ εn_k: at k = k_r by the choice of a_r, and afterwards by B_{k−1} (εn_k = 0.025n_{k−1}).
- Lemma 3.2(iii) with G = H_k gives Pr[H_{k+1} | 𝓕_{J_k}] ≥ q₀1_{H_k}. The tower property gives q₀^ℓ.
- Claim 2: the ranges [J_k, J_k + ηn_k] are disjoint, so on G_r the gains of the single diagonal a_r(x) add up to ≥ γℓ. Then (3.2) with the integer a = a_r(x) gives 𝒮(x) ≥ γℓ.
- Conclusion: G_{r′} ∈ 𝓕_{J_{k_{r′+1}}}, so conditioning block by block gives (1 − q₀^ℓ)^ρ. Blocks are disjoint, and later blocks use fresh diagonals. Only one block needs to succeed, because 𝒮 is a supremum over a.
- I found no independence assumption hidden beyond what conditioning on atoms provides.

**§3.6.**
- ℓ = ⌊2A/γ⌋ + 1 gives γℓ > 2A. For fixed ℓ, (1 − q₀^ℓ)^{⌊m/ℓ⌋} → 0 as m → ∞.
- The result is M ≥ 𝒮/2 ≥ γℓ/2 > A on a set of measure ≥ ½, with Σ‖f_t‖₁ = 1.
- Quantifiers: for every A there is a finite configuration. All configurations use the **same** sequence λ_t = 2^{−t}, with extra f's equal to 0. So the answer is NO even if C were allowed to depend on (λ_k). This is a robustness point worth stating in NOTE.

**Arithmetic.**
- I re-ran `code_A/verify_constants.py`: 371 OK, 0 FAIL, "ALL OK".
- The checker samples only m ∈ {1, 2, 3, 10, 50}. The m-dependent inequalities (3.0), (3.4) and (3.5) are proved for all m in the text, and I re-derived them for general m (above).
- I re-checked by hand: (3.0), (3.4), (3.5); 0.26 in Step 1; φ(1.0091) = 0.23977; 0.7975/9 = 0.08861; (0.2397 − 0.0887)/4 = 0.03775; 32·1.033 = 33.056; 0.01/33.06; η/0.64; 1.9/√0.99 = 1.909572; 0.025/√0.99 = 0.0251259; φ(1.9347) = 0.0613923; 2·0.025125·0.061392 = 0.003085; 1.595/1989.9 = 0.000802; 0.984375·0.002282 = 0.002246 > 1/450; and the constants of Corollary 4.1.

**Side remark, not an error.**
- NOTE C3 says "any C₀ ≤ 1 suffices for the local bound". This is true for Lemma 3.1 only.
- In Lemma 3.2(iii), C₀ = 1 would give 0.984375·(0.003084 − 2/1989.9) = 0.002046 < 1/450. One would then need a larger s_m or a smaller q₀.
- The text uses C₀ = 0.7975, a published value, so nothing needs fixing.

## 4. C4 (Corollary 4.1): VALID, but superseded by F1

- m ≥ log₂K/7 for log₂K ≥ 245.
- ln m ≥ ln ln K − (ln 7 + ln ln 2) = ln ln K − 1.579.
- q₀^ℓ ≥ m^{−1/2} and ⌊m/ℓ⌋ ≥ m/(2ℓ).
- (1 − q₀^ℓ)^{⌊m/ℓ⌋} ≤ e^{−ln 2}.
- C(K) ≥ γℓ/4, from |{M > y}| ≥ ½ for all y < γℓ/2.
- Constants: 7.5·10⁻⁵/12.22 ≥ 6.1·10⁻⁶.

All correct. However, the true order is log K (F1, §6).

## 5. C5 (Corollary 4.2): VALID WITH FIXES

- (a) Valid.
  - Ψ keeps the leading bit of each base-2^L digit. It preserves measure.
  - Conditioned on a 2^L-adic interval of level j, Ψ is uniform on D_j(Ψx). Hence dens(Ψ^{−1}E_t, D^{(L)}_j(x)) = dens(E_t, D_j(Ψx)) for all j ≥ 0.
  - Containment: D^{(L)}_{t+a}(x) ⊂ (x − 2^{−L(t+a)}, x + 2^{−L(t+a)}). The E′_t are finite unions of 2^L-adic intervals and partition [0,1).
- (b) Valid after one fully specified minor fix.
  - Theorem A, for a given A, fixes T = T(A), while the hypothesis provides the numbers c_{T′}2^{T′−t} for some T′ ≥ T(A).
  - **Fix:** use the Theorem A partition E_0..E_{T(A)} and set E_t := ∅ for T(A) < t ≤ T′.
  - Then Σ_t A(1_{E_t}, x, c_{T′}2^{T′−t}s) = Σ_{t≤T(A)} A(1_{E_t}, x, 2^{−t}s′) with s′ = c_{T′}2^{T′}s, which is the function of Theorem A.
  - Equivalently, use the subfamily c_{T′}2^{T′−T(A)}·{2^{T(A)−t}}.

## 6. Finding F1: the same construction gives C(K) ≥ c ln K

**The error in the heuristic.**
- Remark 3.7 says "only one diagonal counts in 𝒮, so the gain is the length of the longest run of successful phases, ≍ log m". The heuristic after Cor. 4.1 and NOTE C9 repeat this.
- This conflates the *adapted* diagonal a_r, chosen from the first J_{k_r} digits, with the supremum in 𝒮, which is taken **pathwise**. For each x one may use any integer a = a(x), including one that depends on all the digits of x.
- The terminal diagonal is automatically re-captured in every phase. After phase k, the displacement that remains is a sum over phases ≥ k, and n_k shrinks by 4 per phase, so it is dominated geometrically by phase k itself.

**Proposition F1** [auditor's proof; needs its own audit and blind reconstruction].
- Statement: in the configuration of §3.1, for every m ≥ 1, |{x ∈ [0,1) : 𝒮(x) ≥ γpm/2}| ≥ p/2, with p = 0.05 and γ = 3·10⁻⁴.
- Consequence: C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵ for all K ≥ 2. With C2, **C(K) ≍ log K**.
- Span consequence: with Λ = 2^T and K = T + 1, the configuration shows that the span constant is ≥ c ln ln Λ − C′. With Prop. 2.2 the span order is therefore **log log Λ**.

*Proof.*
- **Step 0 (diagonal).** Put a*(x) := J_{m+1} − μ_{J_{m+1}}(x) − m_{J_{m+1}}.
  - Since m_{J_{m+1}} = L/2 ∈ Z, a* is an integer, and y_{J_{m+1}}(a*) = 0.
  - By (3.3), for j ≤ J_{m+1}: y_j(a*) = −(J_{m+1} − j) − Σ_{j<i′≤J_{m+1}} ξ_{i′}.
- **Step 1 (deterministic gain).** For 1 ≤ k ≤ m put h_k := J_k + ηn_k and G_k := {max_{J_k≤j≤h_k} |y_j(a*)| ≤ 0.91n_k}.
  - On G_k, at every level j ∈ [J_k, h_k], the integer z = j − a* − μ_j satisfies |z − m_j| = |y_j(a*)| ≤ 0.91n_k ≤ √V_j, by (3.4).
  - So Lemma 3.1 gives π_j(z) ≥ 1/(33.06 n_k), and, exactly as in Lemma 3.2(i), the gain over [J_k, h_k] is ≥ γ.
  - Lemma 3.1 is a statement about the numbers π_j(z) only, and (3.1)–(3.2) hold for every integer a. So it does not matter that a* depends on later digits.
  - The ranges [J_k, h_k] are disjoint. By (3.2) with a = a*(x): 𝒮(x) ≥ γN(x), where N := Σ_{k≤m} 1_{G_k}.
- **Step 2 (P(G_k) ≥ 0.0536).** Fix k.
  - Let Z_i := Σ_{J_k<i′≤J_k+i} ξ_{i′} for 0 ≤ i ≤ ηn_k, and Q_k := Σ_{h_k<i′≤J_{m+1}} ξ_{i′}.
  - Decomposition: for j = J_k + i, y_j(a*) = −d_k − Q_k − (ηn_k − i) − (Z_{ηn_k} − Z_i), where d_k := J_{m+1} − h_k.
  - Hence G_k ⊃ E¹_k ∩ E²_k, with E¹_k := {|d_k + Q_k| ≤ 0.5n_k} and E²_k := {max_{i≤ηn_k}|Z_i| < 0.2n_k}. On both, |y_j(a*)| ≤ 0.5n_k + 0.01n_k + 0.4n_k.
  - E¹_k and E²_k depend on disjoint sets of digits, so they are independent.
  - Kolmogorov: P(E²_k) ≥ 1 − ηn_k s_k²/(0.2n_k)² = 0.75.
  - For E¹_k:
    - Var Q_k = 0.99n_k² + Σ_{k′>k} n_{k′}² ∈ [0.99, 1.0567]·n_k², and d_k = 0.99n_k + Σ_{k′>k} n_{k′} ∈ [0.99, 1.3234]·n_k.
    - The standardised window has length ≥ 0.97281 and lies in [−1.8326, 1.8326], so its Gaussian mass is ≥ 0.97281·φ(1.8326) = 0.072388.
    - Berry–Esseen: Σ E|ξ|³ ≤ s_k·Var Q_k, so 2Δ ≤ 2C₀/(√0.99·s_k) ≤ 0.000802.
    - So P(E¹_k) ≥ 0.07158, and P(G_k) ≥ 0.75·0.07158 ≥ 0.0536 > p.
- **Step 3 (bounded counts).** EN ≥ pm and 0 ≤ N ≤ m. So EN ≤ pm/2 + m·P(N ≥ pm/2), and hence P(N ≥ pm/2) ≥ p/2.
- **Step 4 (conclusion).**
  - |{𝒮 ≥ γpm/2}| ≥ p/2. By C1, |{M ≥ γpm/4}| ≥ p/2, with Σ‖f_t‖₁ = 1 and T + 1 ≤ 2^{6m+29} functions.
  - So C(K) ≥ γp²m/8 = 9.375·10⁻⁸·m. With m chosen as in Cor. 4.1 (m ≥ log₂K/7 for log₂K ≥ 245), C(K) ≥ 1.34·10⁻⁸ log₂K = 1.93·10⁻⁸ ln K.
  - For smaller K, 1.93·10⁻⁸ ln K ≤ 3.3·10⁻⁶, so C′ = 10⁻⁵ covers them. ∎

**Checks of F1.**
- Constants machine-checked with mpmath (§8, item 7).
- At the real parameters, m = 1..3: exact P(E¹_k) ∈ [0.178, 0.244], against the bound 0.0716. Monte Carlo with exact walks gives P(G_k) ∈ [0.32, 0.47], against 0.0537.
- Exact toy model (s = (64,32,16,8,4), and others): a* gains on average ≈ 0.32 in **every** phase, and G_k occurs with frequency 0.25–0.45 in every phase.
- Scale-free Gaussian model of the phase dynamics, up to m = 128 phases:
  - mean 𝒮 ≈ 0.32·m (41.1 at m = 128);
  - the terminal diagonal alone collects 0.320·m;
  - P(gain(a*) ≥ 0.1m) ≈ 1.
  - So in this construction 𝒮 ≍ m ≍ log K, with concentration.
- Not proved (and not needed for the order): a decorrelation argument (G_k depends on phases ≥ k + r only through an error O(4^{−r}n_k)) should give |{𝒮 ≥ cm}| → 1, i.e. the stronger "measure ≥ ½" form.

**Consequences for the ledger, if F1 survives its audit.**
- C4 should be upgraded to c ln K − C′ ≤ C(K) ≤ C_HL(1 + (4/3)ln 4K).
- The span order becomes Θ(log log Λ).
- C9 (lower side) becomes resolved. The "smallest missing lemma" of C9 and §7 (re-capture after a failed phase) is supplied by the terminal diagonal.
- These statements should be corrected: the NOTE status bullet ("c log log K … Open: the true order"); §4(c); §4(e), first two items; §5, second bullet ("a log log K effect, driven by the longest run"); constructor_A Remark 3.7 (last two bullets); the [heuristic] after Cor. 4.1; and §7, first bullet.
- The C8 remark that the Monte Carlo "looks more like log K" is consistent with F1.

## 7. C6 and C7: VALID

**C6 (Cor. 4.3).**
- Σ_t f_t = 1_{[0,1)}, so ‖F‖_{L^p(ℓ¹)} = 1, while ‖M‖_{L^{p,∞}} ≥ A·2^{−1/p}.
- For p = ∞, ‖M‖_∞ ≥ A.

**C7 (Prop. 5.1).**
- V_J is 𝓕_J-measurable and nondecreasing, and V_J ↑ 𝒮 (the suprema commute). V_J ≤ V_{J−1} + 1.
- The stopping intervals D_{J*}(p) are disjoint, and their union is {𝒮 > s} (using V_J ↑ 𝒮).
- Inside a stopping interval Q: 𝒮 ≤ V_{J*} + sup_a Σ_{j>J*}(…) ≤ s + 1 + 𝒮_Q.
  - The restriction (E_t ∩ Q) is a labelled partition of Q with no more labels.
  - Rescaling Q to [0,1) with a ↦ a − q leaves 𝒮_Q unchanged.
- Iteration gives W(ns₁ + n − 1) ≤ W(s₁)^n.
- Theorem A gives W ≡ 1, since {𝒮 ≥ γℓ} ⊂ {𝒮 > s} for s < γℓ.

**K-label bound (§7 of constructor_A).**
- 𝒮 ≤ Σ_t M^d 1_{E_t}, because j ↦ j − a is injective. M^d has weak (1,1) constant 1. The argument of Prop. 2.1 then gives W_K(s) ≤ (1 + (4/3)ln 4K)/s.
- With s₁ = 2 + (8/3)ln 4K and n = ⌊(s+1)/(s₁+1)⌋: |{𝒮 > s}| ≤ 2^{−n} ≤ 2·2^{−s/(s₁+1)}.
- Correct, and consistent with F1, since 𝒮 ≍ log K on a set of positive measure is allowed.

## 8. Independent numerics (evidence only), code in `/tmp/q9audit/`

1. **`transfer_check.py`: the original continuous M, computed exactly.**
   - Method: for E_t unions of leaves of depth D and λ_t = 2^{−t}, the sum is continuous in s and equal to A/s + B between consecutive breakpoints (where some x ± 2^{−t}s hits a grid point). So M(x) = max(1, max over breakpoints).
   - Validated against a 4·10⁵-point scan in s: the scan never exceeds the exact value, and the maximal gap is 3.7·10⁻⁶.
   - Instances: random labels (D = 6, 8, 10); digit-sum labels with nonincreasing weights, as in the construction (D = 8, 10, 12, T up to 57); block-constant labels. 60 random points each.
   - Result: min(M − 𝒮/2) ∈ [0.18, 0.43] for every family. The dyadic-dilation lower bound max_a Σ_t A(f_t, x, 2^{−t−a}) alone already exceeds 𝒮/2. M/𝒮 ∈ [0.60, 1.76].
2. **`sanity_bruteforce.py`:** formula (3.1) holds exactly on all dyadic intervals (depth 10, weights (6,6,6,3,3,3,1,1,1,1)).
3. **`lemma_exact.py`: real parameters, m = 1, 2, 3.**
   - Exact π_j via the law of the phase part (FFT convolution of scaled binomials) plus Bin(L, ½).
   - Lemma 3.1: min π_j(z)√V_j = 0.2420 in every case (claim ≥ 0.03125).
   - Lemma 3.2(iii): exact worst-case Pr[B_k | 𝓕_h] over |y_h| ≤ 0.91n_k is 0.00324–0.00330 (proof uses 0.002282).
4. **`phase_toy.py`: independent exact 𝒮 for scaled-down phase constructions.**
   - This includes the levels j > D.
   - For s = (32,16,8) and L = 256 (the constructor's toy):
     - mean 𝒮 = 2.083 ± 0.027 (constructor: 2.09);
     - per-phase gain of the central diagonal 0.340 / 0.325 / 0.350 (constructor: ≈ 0.34);
     - success frequencies 0.033–0.080 (constructor: 0.017–0.075).
   - 𝒮 never falls below any single-diagonal run sum (0 violations).
5. **`terminal_diag_toy.py`:** exact toy, terminal diagonal a*.
   - Per-phase mean gains: 0.32 / 0.32 / 0.32 / 0.34 / 0.26 for s = (64,32,16,8,4).
   - G_k frequencies: 0.30 / 0.30 / 0.30 / 0.33 / 0.35.
   - Every phase contributes, not only runs.
6. **`gauss_phase_model.py`, `gauss_terminal.py`: scale-free Gaussian model.**
   - Model: π_j replaced by its local-CLT density; the walk in phase k replaced by n_k(θ + W(θ)) with Brownian W; window rescaled by 4 per phase; tail levels ignored (they only add).
   - Mean 𝒮_model for m = 1, 2, 4, …, 128: 0.56, 0.96, 1.59, 2.91, 5.48, 10.46, 20.63, 41.13. Linear in m.
   - The gain of a* is 0.320·m for m ≥ 64.
7. **`terminal_exact.py`, plus an mpmath check of the F1 constants:** see §6.

These numerics do not prove anything. They support C1, Lemmas 3.1–3.2 at the real parameters, the constructor's toy numbers, and F1.

## 9. Literature: NEW AS FAR AS WE CAN TELL

**Question.** Is the negative answer to Nazarov's problem 9, or a construction of this type, or the order log K, already known?

**Problem source.** The verbatim statement was confirmed against the archived page in the repository (`data/pdf/W001/unsolvedbody_20100616.html`, lines 151–163). The live page timed out.

**Searches, all on 2026-12-06** (logs in `/tmp/q9audit/litsearch_out.txt`). These add to those already recorded in `catalog/openness/W001_unsolved_page.md` for W001-Q9.

- **OpenAlex**: titles of the top 8 results checked per query.
  - "fancy maximal function" → 0;
  - "maximal function" "sum of averages" → 21;
  - "maximal function" "different dilations" → 9;
  - "maximal operator" "different dilations" weak type → 3;
  - "sum of maximal functions" weak type → 9;
  - "Stein-Weiss" lemma "weak L1" sum logarithmic sharp → 0;
  - "weak L^1" "sum of functions" logarithm sharp Stein Weiss → 0;
  - "maximal function" "several functions" dilations weak type (1,1) → 1;
  - Nazarov unsolved problems maximal function → 112 (top results: problem books, a lacunary maximal-function survey; none relevant);
  - "vector-valued maximal" "different scales" weak type → 3;
  - "multi-scale" maximal function sum averages weak type counterexample → 251;
  - "maximal function" "lambda_k t" → 0;
  - "weak type (1,1)" maximal "sum over k" averages "dilation parameter" → 0.
  - None of these is relevant.
- **arXiv API**:
  - all:"fancy maximal" → 0;
  - abs:"sum of averages" AND abs:maximal → 5 (unrelated fields);
  - abs:"different dilations" AND abs:maximal AND abs:weak → 0;
  - abs:"Stein-Weiss" AND abs:"weak L" → 0;
  - abs:Nazarov AND abs:"maximal function" AND abs:problem → 0;
  - abs:"maximal function" AND abs:sum AND abs:dilations AND abs:"weak type (1,1)" → 0;
  - abs:"sums of maximal" AND abs:weak → 12 (unrelated);
  - abs:dyadic AND abs:maximal AND abs:labels → 2 (unrelated).
- **General web search (9 queries)**, covering the problem name, the formula, "sum of averages, different scales, weak type", "Fefferman–Stein ℓ¹ single parameter", "2026 Nazarov problem disproof", and "covering lemma, weak type, Nazarov". What came back:
  - Lacunary spherical and hypersurface maximal functions: L log log L (Seeger–Tao–Wright), H¹ → L^{1,∞} (Christ, Seeger–Wright), and the 2025 problem survey arXiv:2511.11283. These concern sup over dilates of **one** function and one measure, a different operator.
  - An unrefereed 2026 preprint, arXiv:2610.23563, disproving Wright's Problems 14–15 for dyadic convolution maximal operators. It also uses digit constructions, but the operator is sup_k |f ∗ μ_k| for one fixed measure, and Nazarov is not mentioned.
  - P. Hagelstein, F. Nazarov, B. Radillo-Murguia, arXiv:2610.30327 (Oct 2026). It characterises weak type for **geometric** maximal operators M_𝓑 f = sup_{R∋x} ⨍_R f by covering properties. Nazarov's M is a sum of averages of *different* functions with one coupled parameter, not of the form M_𝓑, so there is no implication.
  - Vector-valued Fefferman–Stein inequalities (exponent q > 1). The classical failure at q = 1 concerns Σ_k M_HL f_k (one dilation per k). That quantity is ≥ ½ ln K on [0,1) for the partition of [0,1) into K equal intervals. Nazarov's single-parameter M is much smaller, and the fact that it still has weak constant ≍ log K is not found anywhere.
  - Ivanisvili–Jaye–Nazarov (lower bounds for uncentred maximal functions) and Melas; unrelated.

**Verdict.** NEW AS FAR AS WE CAN TELL, for:
- the negative answer (C3);
- the digit-sum-label construction and the dyadic transfer (C1, C3);
- the order C(K) ≍ log K (F1 + C2), and the span order log log Λ.

No source states the problem as solved, and no source contains a construction of this type for sums of averages.

## 10. Issues list (for the coordinator)

1. **(Significant, ledger.)** The log log K "cap" is wrong. The same construction gives C(K) ≥ c ln K (F1, §6). Have F1 audited and blind-reconstructed, then update C4, C9, the status bullet, §4(c), §4(e), §5, Remark 3.7, the heuristic after Cor. 4.1, and §7.
2. **(Minor, C5(b).)** Pad with E_t = ∅ for T(A) < t ≤ T′ (§5).
3. **(Minor, NOTE §3, not a claim.)** "Equal f_k: … so M ≤ M_HL f" should read M ≤ K·M_HL f, where K is the number of nonzero terms. This still gives the constant C_HL, because Σ‖f_k‖₁ = K‖f‖₁.
4. **(Remark, NOTE C3 bullet.)** "Any C₀ ≤ 1 suffices" applies to Lemma 3.1 only. Lemma 3.2(iii) with q₀ = 1/450 needs 0.984375·(0.003084 − 2C₀/1989.9) > 1/450, i.e. C₀ < 0.822 at s_m = 2000. This is satisfied by the cited 0.7975.
5. **(Cosmetic.)** Lemma 3.1, Step 1 reuses the letter x for 2/√L.
6. **(Robustness worth recording in NOTE.)** The counterexample uses one fixed sequence λ_t = 2^{−t} for every A. So no constant exists even if C may depend on (λ_k).
