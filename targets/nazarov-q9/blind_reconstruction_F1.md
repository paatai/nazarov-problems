# nazarov-q9 — blind reconstruction of claim F1 (level 1)

Role: blind reconstructor, **level 1**. I received the hypotheses and the claimed conclusion, and was allowed to use the verified
results of `constructor_A.md` as black boxes. Phase 1 below was written and saved **before** I opened `audit_hostile.md`,
`audit_hostile_F1.md`, `blind_reconstruction.md` or `AUDIT.md`. I did not open `NOTE.md` at any point during Phase 1.

Tags: [proved] = complete proof in this file (black boxes listed in §1); [numerical] = evidence only.

## 0. Claim and Phase 1 outcome

Setting. f_k ≥ 0 are integrable on R, λ_k > 0, A(f,x,h) is the average of f over (x−h, x+h), and
M(x) = sup_{t>0} Σ_k A(f_k, x, λ_k t). C(K) is the best constant in |{M > y}| ≤ (C/y) Σ_k ‖f_k‖₁ over configurations with at
most K nonzero f_k. C_span(Λ) is the best constant over configurations whose λ_k all lie in some [λ_*, Λλ_*].

- **F1.** There are absolute constants c > 0 and C′ with C(K) ≥ c ln K − C′ for all K ≥ 1. Together with the verified upper
  bound C(K) ≤ C_HL(1 + (4/3) ln 4K), this gives C(K) ≍ log K.
- **F1′.** C_span(Λ) ≍ log log Λ as Λ → ∞.

**Phase 1 outcome:**
- F1 **[proved]**: C(K) ≥ 5.7·10⁻⁸ ln K − 1.4·10⁻⁶ for every K ≥ 1 (§6).
- F1′ **[proved]**: C_span(Λ) ≥ 5.7·10⁻⁸ ln ln Λ − 1.4·10⁻⁶ for every Λ > 1, and C_span(Λ) ≤ 2C_HL(1 + (4/3) ln(4⌊log₂Λ⌋ + 4)) (§7).

The partition is exactly the one in `constructor_A.md` §3.1. The only change is the choice of the diagonal: for each point x it is
chosen **with hindsight**, as the endpoint a*(x) of the relative-position walk at the end of the m phases. This is legitimate
because 𝒮(x), and hence M(x), is a supremum taken separately at each point x. With this choice, each phase, taken alone, is
good with probability ≥ 0.08, for every k and every m. Linearity of expectation then shows that a positive fraction of the
m ≍ log K phases contribute on a set of positive measure. This replaces the longest run of consecutive good phases (≍ log m).
No independence between phases is used.

## 1. Black boxes from `constructor_A.md` (verified results, used exactly as stated there)

- **(B1) Transfer (Lemma 1.1).** Let E_t (t ∈ Z) be measurable sets of finite measure, finitely many of them nonempty, and put
  f_t = 1_{E_t} and λ_t = 2^{−t}. Then for every x ∈ [0,1), M(x) ≥ ½ 𝒮(x), where 𝒮(x) := sup_{a∈Z} Σ_{j≥0} dens(E_{j−a}, D_j(x)).
- **(B2) The partition (§3.1)**, for an integer m ≥ 1:
  - η = 1/100 and s_k = 1000·2^{2m−k} (1 ≤ k ≤ m). Phase k has n_k = s_k² digits of weight 2s_k.
  - The tail has L = (18 s_1)² digits of weight 1.
  - Indices: J_1 = 0, J_{k+1} = J_k + n_k, D = J_{m+1} + L. The weights w_i are as in §3.1.
  - Labels and sets: τ(x) = Σ_{i≤D} w_i b_i(x), T = Σ_i w_i, E_t = {τ = t}.
  - The E_t partition [0,1) into finite unions of dyadic intervals, so Σ_t ‖1_{E_t}‖₁ = 1.
  - (3.0): T + 1 ≤ 2^{6m+29}.
- **(B3) (3.1)–(3.2).** Put μ_j(x) = Σ_{i≤j} w_i b_i(x) and R_j = Σ_{j<i≤D} w_i β_i (β_i i.i.d. fair bits), and let π_j be the law
  of R_j, with m_j = E R_j and V_j = Var R_j. Then for **every** x ∈ [0,1) and **every** a ∈ Z,
  𝒮(x) ≥ Σ_{j=0}^{D} π_j(j − a − μ_j(x)).
- **(B4) (3.4).** For j = J_k + i with 0 ≤ i ≤ ηn_k: 0.994 n_k ≤ √V_j ≤ 1.033 n_k.
- **(B5) Lemma 3.1.** For the same j, π_j(z) ≥ 1/(32√V_j) for every integer z with |z − m_j| ≤ √V_j.
- **(B6) Upper bounds (Propositions 2.1, 2.2).**
  - C(K) ≤ C_HL(1 + (4/3) ln 4K).
  - C_span(Λ) ≤ 2C(N) with N := ⌊log₂Λ⌋ + 1.

(B3)–(B5) are statements about deterministic quantities. They hold at every point and for every integer a, with no measurability
requirement on a. I re-ran `code_A/verify_constants.py`, which reports ALL OK.

**Standard theorems used.**
- *Kolmogorov's maximal inequality.*
  - Hypotheses: X_1,…,X_N independent, mean zero, square integrable, with partial sums Z_i (Z_0 = 0).
  - Conclusion: Pr[max_{0≤i≤N} |Z_i| ≥ λ] ≤ Var(Z_N)/λ² for every λ > 0.
- *Berry–Esseen for non-identically distributed summands.*
  - Hypotheses: X_1,…,X_N independent, E X_i = 0, σ² = Σ E X_i² > 0, ρ = Σ E|X_i|³ < ∞.
  - Conclusion: Δ := sup_x |Pr[Σ X_i ≤ xσ] − Φ(x)| ≤ C₀ρ/σ³, with C₀ ≤ 0.7975 (van Beek 1972).
  - Consequence used: by taking left limits, Pr[ασ ≤ Σ X_i ≤ βσ] ≥ Φ(β) − Φ(α) − 2Δ.

## 2. The hindsight diagonal

**Walk.** Fix m ≥ 1. For x ∈ [0,1) and 0 ≤ j ≤ D put Y_j(x) := j − μ_j(x) − m_j. Then constructor A's relative position is
y_j(a) = j − a − μ_j − m_j = Y_j − a.
- For 1 ≤ i ≤ D put ξ_i(x) := w_i(½ − b_i(x)).
- Since μ_j − μ_{j′} = Σ_{j′<i≤j} w_i b_i and m_{j′} − m_j = ½ Σ_{j′<i≤j} w_i, we get for j′ ≤ j:
  **(2.0)** Y_j − Y_{j′} = Σ_{j′<i≤j} (1 + ξ_i).
- In phase k (J_k < i ≤ J_{k+1}), ξ_i = s_k(1 − 2b_i) ∈ {±s_k}.
- Under Lebesgue measure, ξ_1,…,ξ_{J_{m+1}} are independent and symmetric.

**Hindsight diagonal.** a*(x) := Y_{J_{m+1}}(x).
- It is an integer: J_{m+1} and μ_{J_{m+1}} are integers, and m_{J_{m+1}} = L/2 is an integer because 18s_1 is even.
- It depends on b_1,…,b_{J_{m+1}}, so it is *not* adapted to the filtration at the start of any phase. Nothing below requires
  that: (B3) is applied pointwise with a = a*(x).

**Per-phase notation** (1 ≤ k ≤ m):
- S_k := J_{m+1} − J_k = Σ_{k′=k}^{m} n_{k′} (deterministic);
- Z^{(k)} := Σ_{J_k<i≤J_{m+1}} ξ_i;
- Z^{(k)}_i := Σ_{J_k<i′≤J_k+i} ξ_{i′} for 0 ≤ i ≤ n_k.

**(2.1)** For 0 ≤ i ≤ n_k: y_{J_k+i}(a*) = −(S_k + Z^{(k)}) + i + Z^{(k)}_i.

*Proof.* By (2.0), y_{J_k+i}(a*) = Y_{J_k+i} − Y_{J_{m+1}} = −Σ_{J_k+i<i′≤J_{m+1}} (1 + ξ_{i′}) = −(S_k − i) − (Z^{(k)} − Z^{(k)}_i). ∎

**Good phases.** A_k := {x ∈ [0,1) : max_{0≤i≤ηn_k} |y_{J_k+i}(a*(x))(x)| ≤ 0.91 n_k}, and G(x) := #{1 ≤ k ≤ m : x ∈ A_k}.
A_k and G depend only on b_1,…,b_{J_{m+1}}, so they are finite unions of dyadic intervals.

## 3. Pointwise gain

**Lemma P** [proved]. Let x ∈ [0,1), a ∈ Z and 1 ≤ k ≤ m, and suppose max_{0≤i≤ηn_k} |y_{J_k+i}(a)(x)| ≤ 0.91 n_k. Then
Σ_{i=0}^{ηn_k} π_{J_k+i}(J_k + i − a − μ_{J_k+i}(x)) ≥ γ := 3·10⁻⁴.

*Proof.*
- Let j = J_k + i and z := j − a − μ_j(x). Then z is an integer and z − m_j = y_j(a)(x).
- By (B4), |z − m_j| ≤ 0.91 n_k ≤ 0.994 n_k ≤ √V_j.
- By (B5) and (B4), π_j(z) ≥ 1/(32·1.033 n_k) ≥ 1/(33.06 n_k).
- There are ηn_k + 1 terms (ηn_k is an integer because 100 | n_k), so the sum is ≥ η/33.06 > 3.02·10⁻⁴. ∎

This is constructor A's Lemma 3.2(i). Its proof uses neither the event G of that lemma nor any measurability of a.

**Corollary 3.1** [proved]. 𝒮(x) ≥ γ G(x) for every x ∈ [0,1).

*Proof.*
- Apply (B3) with a = a*(x) ∈ Z.
- The index ranges [J_k, J_k + ηn_k] (1 ≤ k ≤ m) are pairwise disjoint, because ηn_k < n_k = J_{k+1} − J_k.
- All terms are ≥ 0, and by Lemma P each k with x ∈ A_k contributes ≥ γ. ∎

## 4. Each phase is good with probability ≥ 0.08

**Lemma Q** [proved]. For every m ≥ 1 and every 1 ≤ k ≤ m, |A_k| > 0.0816.

*Proof.* Put U_k := {|S_k + Z^{(k)}| ≤ 0.6 n_k} and V_k := {max_{0≤i≤ηn_k} |Z^{(k)}_i| ≥ 0.3 n_k}.

(a) *Inclusion A_k ⊇ U_k ∖ V_k.* On U_k ∖ V_k, for every 0 ≤ i ≤ ηn_k, (2.1) gives
|y_{J_k+i}(a*)| ≤ |S_k + Z^{(k)}| + i + |Z^{(k)}_i| < 0.6 n_k + 0.01 n_k + 0.3 n_k = 0.91 n_k.

(b) *|V_k| ≤ 1/9.* Apply Kolmogorov's inequality to the ηn_k i.i.d. steps ξ_{J_k+1},…,ξ_{J_k+ηn_k}, which have mean 0 and
variance s_k². Since n_k = s_k², |V_k| ≤ ηn_k s_k²/(0.3 n_k)² = η/0.09 = 1/9.

(c) *|U_k| > 0.19280.* Z^{(k)} is a sum of independent mean-zero terms: for each k ≤ k′ ≤ m, there are n_{k′} terms ±s_{k′}.
- Variance: σ_k² := Var Z^{(k)} = Σ_{k′=k}^m n_{k′} s_{k′}² = Σ_{k′} n_{k′}². Since n_{k′+1} = n_{k′}/4, this equals
  n_k² Σ_{q=0}^{m−k} 16^{−q} ∈ [n_k², (16/15) n_k²).
- Third moments: ρ_k := Σ_{k′} n_{k′} s_{k′}³ = Σ_{k′} s_{k′}⁵ = s_k⁵ Σ_{q=0}^{m−k} 32^{−q} < (32/31) s_k⁵.
- Berry–Esseen: since s_k ≥ s_m = 1000·2^m ≥ 2000,
  Δ_k ≤ 0.7975 ρ_k/σ_k³ ≤ 0.7975·(32/31)·s_k⁵/s_k⁶ ≤ 0.7975·(32/31)/2000 < 0.000412.
- Window: U_k = {α_k σ_k ≤ Z^{(k)} ≤ β_k σ_k} with α_k := −(S_k + 0.6n_k)/σ_k and β_k := −(S_k − 0.6n_k)/σ_k. Hence
  |U_k| ≥ Φ(β_k) − Φ(α_k) − 2Δ_k.
- Since S_k = n_k Σ_{q=0}^{m−k} 4^{−q} ∈ [n_k, (4/3) n_k) and n_k ≤ σ_k < √(16/15) n_k:
  - α_k > −(4/3 + 0.6) =: α_0 = −1.93333…;
  - β_k ≤ −0.4 n_k/σ_k < −0.38729;
  - ℓ_k := β_k − α_k = 1.2 n_k/σ_k > 1.2·√(15/16) =: ℓ_0 = 1.161895….
- Monotonicity: g(u) := Φ(u + ℓ_0) − Φ(u) has g′(u) = φ(u + ℓ_0) − φ(u) ≥ 0 for u ≤ −ℓ_0/2. Also
  α_0 < α_k = β_k − ℓ_k < −0.38729 − 1.16189 < −ℓ_0/2. Hence
  Φ(β_k) − Φ(α_k) ≥ g(α_k) ≥ g(α_0) = Φ(−0.771438…) − Φ(−1.933333…) = 0.193626… (mpmath, 40 digits).
- So |U_k| ≥ 0.193626 − 0.000824 > 0.19280.

(d) |A_k| ≥ |U_k| − |V_k| > 0.19280 − 0.11112 > 0.0816. ∎

**Dependence.** U_k involves phases k,…,m, V_k involves only phase k, and A_k involves a*, which depends on all phases. So the
events A_1,…,A_m are dependent. Lemma Q is a union bound for a single k, and §5 uses only linearity of expectation. No
independence, conditioning or filtration argument is used anywhere.

## 5. Dyadic statement

**Proposition R** [proved]. For every m ≥ 1, |{x ∈ [0,1) : 𝒮(x) ≥ 1.2·10⁻⁵ m}| ≥ 0.04.

*Proof.*
- By Lemma Q and linearity, ∫_0^1 G = Σ_{k=1}^m |A_k| > 0.0816 m.
- Since 0 ≤ G ≤ m, ∫ G ≤ m·|{G ≥ 0.04m}| + 0.04m. Hence |{G ≥ 0.04m}| > 0.0816 − 0.04 > 0.04.
- On {G ≥ 0.04m}, Corollary 3.1 gives 𝒮 ≥ 0.04 γ m = 1.2·10⁻⁵ m. ∎

## 6. Proof of F1

**Theorem F1** [proved]. C(K) ≥ 5.7·10⁻⁸ ln K − 1.4·10⁻⁶ for every integer K ≥ 1.

*Proof.*
1. *Configuration.* Fix m ≥ 1 and take f_t = 1_{E_t}, λ_t = 2^{−t} for 0 ≤ t ≤ T, and f = 0 for all other indices.
   - Then Σ_t ‖f_t‖₁ = 1.
   - There are at most T + 1 ≤ 2^{6m+29} nonzero functions, by (B2).
2. *Transfer.* By (B1) and Proposition R, |{M ≥ 6·10⁻⁶ m}| ≥ |{𝒮 ≥ 1.2·10⁻⁵ m}| ≥ 0.04.
3. *Weak-type ratio.* For every 0 < y < 6·10⁻⁶ m, |{M > y}| ≥ 0.04. The definition of C gives 0.04 ≤ C(T+1)/y.
   - Letting y ↑ 6·10⁻⁶ m gives C(T+1) ≥ 2.4·10⁻⁷ m.
   - C(·) is nondecreasing, so C(2^{6m+29}) ≥ 2.4·10⁻⁷ m.
4. *Choice of m when K ≥ 2^{35}.* Let m := ⌊(log₂K − 29)/6⌋.
   - Then m ≥ 1, 2^{6m+29} ≤ K, and m > (log₂K − 35)/6.
   - Hence C(K) ≥ 4·10⁻⁸ (log₂K − 35) = (4·10⁻⁸/ln 2) ln K − 1.4·10⁻⁶ ≥ 5.77·10⁻⁸ ln K − 1.4·10⁻⁶.
5. *Small K.* For 1 ≤ K < 2^{35}, 5.77·10⁻⁸ ln K < 5.77·10⁻⁸ · 35 ln 2 < 1.39999·10⁻⁶. So the right-hand side is negative and
   the bound is trivial. ∎

**Comparison with the upper bound.** C(K) ≤ C_HL(1 + (4/3) ln 4K) by (B6), and C(K) ≥ 1 because the single function 1_{[−1,1]}
already gives weak ratio → 1. Together with Theorem F1, C(K) ≍ log K for K ≥ 2. For example,
C(K) ≥ 2.8·10⁻⁸ ln K for all K ≥ 2:
- when ln K ≥ 50, Theorem F1 gives 5.7·10⁻⁸ ln K − 1.4·10⁻⁶ ≥ 2.8·10⁻⁸ ln K;
- when ln K < 50, C(K) ≥ 1 > 2.8·10⁻⁸ ln K.

**Relation between K and the depth.**
- K counts labels: T + 1 ≤ 2^{6m+29}, so m ≍ log K.
- The digit depth D = J_{m+1} + L ≍ 16^m and the dyadic depth of the sets play no role in K.
- The gain is collected only on the phase levels j ≤ J_{m+1}. The tail only smooths π_j, inside (B5).

## 7. Proof of F1′

**Theorem F1′** [proved]. For every Λ > 1,
5.7·10⁻⁸ ln ln Λ − 1.4·10⁻⁶ ≤ C_span(Λ) ≤ 2C_HL(1 + (4/3) ln 4N), with N = ⌊log₂Λ⌋ + 1.
Hence C_span(Λ) ≍ log log Λ for Λ ≥ 16; for intermediate Λ the lower side also uses C_span ≥ 1.

*Proof.*
- *Upper bound.* This is (B6).
- *Lower bound, case N ≥ 2^{35}.*
  - Let m := ⌊(log₂N − 29)/6⌋ ≥ 1. Then T ≤ 2^{6m+29} − 1 ≤ N − 1 = ⌊log₂Λ⌋.
  - The configuration of §6 uses λ_t = 2^{−t} for 0 ≤ t ≤ T, so all its λ lie in [2^{−T}, 1], with ratio 2^T ≤ Λ. (Some E_t
    may be empty, which only removes λ's.)
  - By §6 step 3, C_span(Λ) ≥ 2.4·10⁻⁷ m > 4·10⁻⁸ (log₂N − 35) ≥ 4·10⁻⁸ log₂log₂Λ − 1.4·10⁻⁶.
  - Finally log₂log₂Λ = (ln ln Λ − ln ln 2)/ln 2 ≥ ln ln Λ/ln 2, which gives ≥ 5.77·10⁻⁸ ln ln Λ − 1.4·10⁻⁶.
- *Lower bound, case N < 2^{35}.* Then log₂Λ < 2^{35}, so ln ln Λ < 35 ln 2 + ln ln 2 < 23.9, and the left-hand side is
  negative. ∎

This also sharpens the remark after Proposition 2.2 of `constructor_A.md`: the span bound O(log log Λ) is sharp, not merely
"not improvable beyond Ω(log log log Λ)".

## 8. Why constructor A's cap at log log K does not apply

- In `constructor_A.md` §3.5 the diagonal a_r is measurable with respect to the digits before block r.
  - An adapted diagonal that misses one phase is typically, at every later phase k′, at distance ≍ n_k ≫ n_{k′} from the walk.
  - It is then essentially never recaptured, and only runs of consecutive successes count, giving ≍ log m.
  - The [heuristic] in §4.1 ("this mechanism cannot give more than O(log log K)") is correct for adapted diagonals only.
- The hindsight diagonal is the endpoint of the walk. From the start of phase k the remaining displacement is S_k + Z^{(k)}.
  - Its drift S_k ∈ [n_k, 4n_k/3) and its spread σ_k ∈ [n_k, 1.033 n_k] are both at the window scale √V_j ≍ n_k of phase k.
  - So each phase, taken alone, is good with probability ≥ 0.08 (Lemma Q). A failure in one phase does not spoil the later
    phases, because the target a* sits at the right distance at every scale.
  - The relevant statistic becomes the *number* of good phases, not the longest run. Its expectation is ≥ 0.08 m, by
    linearity alone.
- The "smallest missing lemma" of `constructor_A.md` §7 (recapture after a failure) is therefore not needed. The single diagonal
  a*(x) gains ≥ γ in a positive fraction of the m ≍ log K phases, on a set of measure ≥ 0.04.

## 9. Numerics [numerical — evidence only, not used in the proofs]

Scratch scripts are in `/tmp/f1/` and are not saved in the repository.

*Constants* (`constants_f1.py`, mpmath, 40 digits). All inequalities of §4–§7 check out (272 checks, ALL OK), including:
- the exact window mass Φ(β_k) − Φ(α_k) for m ∈ {1,2,3,5,10,40} and every k: minimum 0.20823 at large m − k, and 0.28978 at
  k = m; all ≥ the worst-case bound 0.193626;
- the Berry–Esseen ratio ρ_k/σ_k³ ≤ (32/31)/s_k;
- m_{J_{m+1}} = L/2 ∈ Z, and ηn_k ∈ Z.

*Exact-step walk* (`hindsight_mc.py`). Digit-level ±s_k steps, toy scale s_m = 10 (the proof needs s_m ≥ 2000 only through the
Berry–Esseen error), 2000 paths. The last column approximates the diagonal sum by Gaussian densities and is not rigorous.

| m | Pr[A_k], k = 1..m | Pr[U_k ∖ V_k] | mean G/m | Gaussian-approx diagonal sum / m |
|---|---|---|---|---|
| 2 | .338 .426 | .242 .334 | 0.382 | 0.411 |
| 3 | .304 .329 .425 | .211 .246 .326 | 0.353 | 0.384 |
| 4 | .292 .312 .343 .430 | .198 .214 .240 .344 | 0.344 | 0.368 |
| 5 | .294 .300 .306 .344 .410 | .196 .220 .220 .244 .325 | 0.331 | 0.356 |

*Brownian scaling* (`hindsight_bm.py`, 4000 paths; each phase in units of n_k, early window on a grid of 100 points).

| m | mean G/m | sd(G)/m | Pr[G ≥ 0.2m] |
|---|---|---|---|
| 5 | 0.324 | 0.228 | 0.829 |
| 10 | 0.315 | 0.165 | 0.844 |
| 20 | 0.306 | 0.116 | 0.875 |
| 40 | 0.303 | 0.084 | 0.920 |
| 80 | 0.299 | 0.059 | 0.968 |
| 160 | 0.299 | 0.041 | 0.995 |

Reading:
- The true per-phase probability is ≈ 0.3, against the proved 0.0816.
- The fraction of good phases does not decay with m.
- sd(G)/m ≈ m^{−1/2}, which suggests that the measure of {𝒮 ≥ c m} tends to 1. I did not prove that (it would need covariance
  bounds between A_k and A_{k′}), and F1 does not need it.

## 10. Phase 1 verdict (before comparison)

- **F1: [proved]**, with C(K) ≥ 5.7·10⁻⁸ ln K − 1.4·10⁻⁶.
- **F1′: [proved]**, with C_span(Λ) ≍ log log Λ.
- Ingredients: the black boxes (B1)–(B6), plus a new choice of diagonal, two classical inequalities (Kolmogorov, Berry–Esseen)
  and linearity of expectation.

---

# Phase 2 — comparison with the original proof (`audit_hostile.md` §6)

Phase 1 was saved before this section was written. In Phase 2 I read only `audit_hostile.md` §6 ("Finding F1"); to locate it I
listed that file's section headings. I did not open `audit_hostile_F1.md`, `blind_reconstruction.md`, `AUDIT.md` or `NOTE.md`.

## 11. Step-by-step comparison

| Step | Original (`audit_hostile.md` §6) | This reconstruction | Agreement |
|---|---|---|---|
| Diagonal | a* = J_{m+1} − μ_{J_{m+1}} − m_{J_{m+1}}, an integer since L/2 ∈ Z | a* = Y_{J_{m+1}}, the same integer | identical |
| Gain | on G_k (max over [J_k, h_k] of \|y_j(a*)\| ≤ 0.91n_k), gain ≥ γ by Lemma 3.1 and (3.4); pointwise use of (3.2) | Lemma P and Corollary 3.1 | identical |
| One phase | split at h_k = J_k + ηn_k into E¹_k = {\|d_k + Q_k\| ≤ 0.5n_k} and E²_k = {max\|Z_i\| < 0.2n_k}; independent (disjoint digits); P(G_k) ≥ 0.75·0.07158 ≥ 0.0536 | split at J_k into U_k = {\|S_k + Z^{(k)}\| ≤ 0.6n_k} and V_k; union bound; \|A_k\| > 0.193626 − 0.000824 − 1/9 > 0.0816 | different decomposition, same mechanism; both valid |
| Counting | E N ≥ pm, 0 ≤ N ≤ m ⇒ P(N ≥ pm/2) ≥ p/2, with p = 0.05 | the same, with p = 0.08 and θ = 0.04 | identical |
| F1 constants | C(K) ≥ γp²m/8 = 9.375·10⁻⁸ m; m ≥ log₂K/7 when log₂K ≥ 245; C(K) ≥ 1.93·10⁻⁸ ln K − 10⁻⁵ | C(K) ≥ 2.4·10⁻⁷ m; C(K) ≥ 5.7·10⁻⁸ ln K − 1.4·10⁻⁶ | both valid |
| F1′ | one line: "with Λ = 2^T and K = T + 1 … ≥ c ln ln Λ − C′" | §7: explicit choice of m for each Λ, explicit constants | agree; the original is compressed |

The two arguments are the same proof up to the choice of decomposition in the one-phase estimate. Both treat the dependence
between phases the same way: no independence across phases is used, only linearity of expectation and 0 ≤ N ≤ m.

## 12. Line-by-line check of the original (mpmath, scratch in `/tmp/f1/`)

Every claim of the original §6 holds:
- **Decomposition.** y_j(a*) = −d_k − Q_k − (ηn_k − i) − (Z_{ηn_k} − Z_i), and on E¹_k ∩ E²_k,
  |y_j(a*)| < 0.5n_k + 0.01n_k + 0.2n_k + 0.2n_k = 0.91n_k.
- **Independence.** E¹_k uses the digits in (h_k, J_{m+1}] and E²_k uses the digits in (J_k, h_k].
- **Kolmogorov.** P(E²_k) ≥ 1 − η/0.04 = 0.75.
- **Moments and window.**
  - Var Q_k < (0.99 + 1/15) n_k² = 1.05667 n_k², and d_k < (0.99 + 1/3) n_k.
  - Window length > 0.9728166, and the far endpoint is < 1.8325190 ≤ 1.8326.
- **Berry–Esseen.** ρ ≤ s_k Var Q_k gives 2Δ ≤ 2C₀/(√0.99 s_k) = 0.00080152 ≤ 0.000802.
- **Counting and constants.**
  - P(G_k) ≥ 0.75·0.07158 = 0.053685 > 0.05.
  - γp²/8 = 9.375·10⁻⁸, and m > (log₂K − 35)/6 ≥ log₂K/7 for log₂K ≥ 245.
  - 9.375·10⁻⁸/(7 ln 2) = 1.932·10⁻⁸.
  - For log₂K < 245, 1.93·10⁻⁸ ln K < 3.28·10⁻⁶ ≤ 10⁻⁵.
- **Independent checks agree.** The original reports exact P(E¹_k) ∈ [0.178, 0.244] at m = 1..3; I get 0.2441, 0.1904, 0.1777.
  Its Monte Carlo frequencies of G_k (0.25–0.47) match my 0.29–0.43.

## 13. Issues found (none affects validity)

1. **Rounding, cosmetic.**
   - The original writes "0.97281·φ(1.8326) = 0.072388"; the exact product is 0.07238788, so 0.072388 rounds up in the sixth
     digit.
   - With the printed interval Var Q_k ≤ 1.0567 n_k², the length bound would be 1/√1.0567 = 0.972801 < 0.97281. The claimed
     0.97281 needs the exact bound 0.99 + 1/15.
   - Neither affects the stated result: even 0.972801·φ(1.8326) − 0.000802 = 0.0715851 ≥ 0.07158, so P(E¹_k) ≥ 0.07158 and
     P(G_k) ≥ 0.0536 stand.
   - Fix: write "≥ 0.072387" and "Var Q_k < (0.99 + 1/15) n_k²".
2. **F1′ is only sketched.** The phrase "with Λ = 2^T and K = T + 1" gives the bound only for the particular values Λ = 2^T
   produced by the construction. Two facts are left implicit:
   - C_span is nondecreasing in Λ;
   - for a given Λ one takes the largest m with 2^{6m+29} − 1 ≤ log₂Λ, so that m ≍ log log Λ.
   Both are routine. §7 above writes them out: C_span(Λ) ≥ 5.7·10⁻⁸ ln ln Λ − 1.4·10⁻⁶ for all Λ > 1, and with Prop. 2.2,
   C_span(Λ) ≍ log log Λ.
3. **Knock-on corrections** (already listed in the original §6). Some statements of `constructor_A.md` are false as written and
   should be corrected:
   - the [heuristic] after Corollary 4.1 ("cannot give more than O(log log K)");
   - the last bullet of Remark 3.7;
   - the first bullet of §7;
   - the remark after Proposition 2.2 ("cannot be improved beyond Ω(log log log Λ)").
   They hold only for adapted diagonals, not for 𝒮.

No gap was found. The independent reconstruction of Phase 1 reached the same theorem by the same mechanism, with slightly better
constants.

## 14. Verdicts (level 1)

- **F1: VALID.** C(K) ≥ c ln K − C′ with absolute constants. The original gives c = 1.93·10⁻⁸, C′ = 10⁻⁵; this file gives
  c = 5.7·10⁻⁸, C′ = 1.4·10⁻⁶. Together with C(K) ≤ C_HL(1 + (4/3) ln 4K), C(K) ≍ log K.
- **F1′: VALID.** C_span(Λ) ≍ log log Λ. The original's one-line derivation is correct but compressed (issue 2); the complete
  argument is in §7.
