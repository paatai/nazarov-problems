# Blind reconstruction (level 1) — five-conditions (P011-Q2)

Role: blind reconstructor, **level 1** (only the hypotheses, the claimed conclusions, and the level-1 hint
"v = w, a function of the dyadic level near a point" for (N1)).
Read before Phase 1: `targets/ROLES.md`, `NOTE.md` §§1–2 only, source TeX `data/src/P011/main.tex`
(Thm 0.2, Thm 0.3, §1 displays (1.1)–(1.3), concluding remark 2).
Not opened before Phase 1 was saved: `constructor_A.md`, `code_A/`, `audit_hostile.md`, `NOTE.md` §§3–6.
Scratch code: `/tmp/br_fc/` (not part of the repository; exact `fractions.Fraction` arithmetic throughout).

---

## PHASE 1 — independent reconstruction

### 0. Conventions, a localization lemma, chain formulas

Dyadic grid 𝒟 of ℝ, ⟨f⟩_I = |I|^{-1}∫_I f, Δ_I f = ⟨f⟩_{I_-} − ⟨f⟩_{I_+} (TeX l. 312, 340, 480). For J ∈ 𝒟 put

- R₁₁(J) = ⟨v⟩_J⟨w⟩_J;
- R₁₂(J) = Σ_{I⊆J} |Δ_I w|² ⟨v⟩_I |I| / (|J|⟨w⟩_J);
- R₁₃(J) = Σ_{I⊆J} |Δ_I v|² ⟨w⟩_I |I| / (|J|⟨v⟩_J);
- R₀₁(J) = ∫_J (F¹_J)² v / (|J|⟨w⟩_J), F¹_J := Σ_{I⊆J} χ_I |Δ_I v||Δ_I w| / ⟨v⟩_I  (= Σ |I|^{-1}χ_I⟨w⟩_Iα_I);
- R₀₂(J) = ∫_J (F²_J)² w / (|J|⟨v⟩_J), F²_J := Σ_{I⊆J} χ_I |Δ_I v||Δ_I w| / ⟨w⟩_I  (= Σ |I|^{-1}χ_I⟨v⟩_Iα_I).

The best constant of a condition is C = sup_{J∈𝒟} R(J); the condition holds iff C < ∞. R^s denotes the same
quantity with I ⊊ J (strict reading, as written in Thm 0.3 / TeX l. 480). All terms are ≥ 0 and F^{i,s}_J ≤ F^i_J
pointwise, so R^s ≤ R. **Reading policy:** every condition claimed to *hold* is verified for ⊆ (hence also for ⊊);
every condition claimed to *fail* is verified for ⊊ (hence also for ⊆).

Notation: shells E_k = [2^{-k-1}, 2^{-k}) (k ≥ 0); chain I_k = [0, 2^{-k}) (k ∈ ℤ). For k ≥ 0, I_k has left half
I_{k+1} and right half E_k; for k = −M ≤ −1, I_{−M} = [0,2^M) has left half I_{−M+1} and right half [2^{M−1}, 2^M).

**Lemma 0 (localization).** (a) A dyadic interval contains 0 iff it is I_k for some k ∈ ℤ.
(b) If f is constant on every shell E_k (k ≥ 0), then f is constant on every dyadic I ⊆ [0,1) other than the I_k
(k ≥ 0); in particular Δ_I f = 0 for such I.
(c) Every dyadic I satisfies exactly one of: I ⊆ (−∞,0); I ⊆ [0,1); I ⊆ [1,∞); I = I_k with k ≤ −1.

*Proof.* (a) [m2^j,(m+1)2^j) ∋ 0 iff m ≤ 0 < m+1 iff m = 0. (b) Let I = [m2^{-j},(m+1)2^{-j}) ⊆ [0,1), m ≥ 1, and
a = m2^{-j} ∈ (0,1); let k be the index with a ∈ E_k. From 2^{-j} ≤ a < 2^{-k} we get j > k, so 2^{-k} is a multiple of
2^{-j}; since a is a multiple of 2^{-j} and a < 2^{-k}, a + 2^{-j} ≤ 2^{-k}, i.e. I ⊆ E_k. (c) Dyadic intervals are
nested or disjoint; if I meets [0,1) then I ⊆ [0,1) or I ⊋ [0,1) (then I = [0,2^M), M ≥ 1, by (a)); if I misses
[0,1), being an interval it lies in (−∞,0) or in [1,∞). ∎

**Chain identities.** If f = f_k on E_k and F_k := ⟨f⟩_{I_k}, then F_k = (F_{k+1}+f_k)/2 and
Δ_{I_k} f = F_{k+1} − f_k = 2(F_{k+1} − F_k).

**Chain formulas.** Let v = b_k, w = a_k on E_k (k ≥ 0), V_k = ⟨v⟩_{I_k}, W_k = ⟨w⟩_{I_k}, δv_k = Δ_{I_k}v,
δw_k = Δ_{I_k}w, γ¹_k = |δv_k||δw_k|/V_k, γ²_k = |δv_k||δw_k|/W_k. A point x ∈ E_n lies in I_k iff k ≤ n (and {0} is
null). By Lemma 0(b), for m ≥ 0:

- R₁₁(I_m) = V_m W_m;  R₁₂(I_m) = 2^m Σ_{k≥m} δw_k² V_k 2^{-k} / W_m;  R₁₃(I_m) = 2^m Σ_{k≥m} δv_k² W_k 2^{-k} / V_m;
- R₀₁(I_m) = 2^m Σ_{n≥m} 2^{-n-1} b_n (Σ_{k=m}^{n} γ¹_k)² / W_m;  R₀₂(I_m) = 2^m Σ_{n≥m} 2^{-n-1} a_n (Σ_{k=m}^{n} γ²_k)² / V_m;
- strict versions: drop k = m (inner sums start at k = m+1);
- for J ⊆ E_k: v, w are constant on J, so R₁₂ = R₁₃ = R₀₁ = R₀₂ = 0 and R₁₁(J) = a_k b_k.

---

### 1. (N1): (1.2)+(1.3)+(T0-1)+(T0-2) ⇏ (1.1)  — **[proved]**

**Example.** v = w, with w(x) = k+1 for x ∈ E_k (k ≥ 0) and w(x) = 1 for x ∉ [0,1).
(Equivalently w = 1 + ⌊log₂(1/x)⌋ on (0,1) up to null sets.) Admissible: 1 ≤ w ≤ 1 + log₂(1/x) near 0, so w is
locally integrable and 1 ≤ ⟨w⟩_I < ∞ for all I.

**Active intervals.** w is constant on (−∞,0), on [1,∞), and on each E_k. By Lemma 0(b),(c), Δ_I w = 0 unless I = I_k
for some k ∈ ℤ. Consequently, if 0 ∉ J then no I ⊆ J is active (Lemma 0(a)), and R₁₂ = R₁₃ = R₀₁ = R₀₂ = 0 at J.

**Chain data.** For k ≥ 0: ∫_{I_k} w = Σ_{j≥k}(j+1)2^{-j-1} = 2^{-k}[(k+1)Σ_{i≥0}2^{-i-1} + Σ_{i≥0} i2^{-i-1}]
= (k+2)2^{-k}, so W_k = k+2. For M ≥ 0: W_{−M} = (∫_0^1 w + 2^M − 1)/2^M = 1 + 2^{-M}.
D_k := Δ_{I_k}w = W_{k+1} − (k+1) = 2 for k ≥ 0, and D_{−M} = W_{−M+1} − 1 = 2^{1−M} for M ≥ 1.

**(1.1) fails:** R₁₁(I_k) = W_k² = (k+2)² → ∞ (k → ∞).

**(1.2) = (1.3)** (they coincide when v = w). Only J = I_m matter.
- m ≥ 0: Σ_{I⊆I_m} D_I²⟨w⟩_I|I| = Σ_{k≥m} 4(k+2)2^{-k} = 2^{-m}·4[2(m+2)+2] = 2^{-m}(8m+24); dividing by
  |I_m|W_m = 2^{-m}(m+2): **R₁₂(I_m) = 8 + 8/(m+2)** (strict: 4 + 8/(m+2)).
- m = −M ≤ −1: the sum is X_M := 24 + Σ_{j=1}^{M} 4^{1−j}(1+2^{-j})2^{j} = 24 + 4(1−2^{-M}) + (4/3)(1−4^{-M}) < 88/3, and
  |J|⟨w⟩_J = 2^M + 1, so **R₁₂(I_{−M}) = X_M/(2^M+1)** (= 9 for M = 1; ≤ 88/9 < 12 for all M ≥ 1).
- Hence C₁₂ = C₁₃ = **12**, attained at J = [0,1).

**(T0-1) = (T0-2)** (they coincide when v = w): γ_k := D_k²/W_k = 4/(k+2) (k ≥ 0), 4^{1−M}/(1+2^{-M}) (k = −M).
- m ≥ 0: for x ∈ E_n (n ≥ m), F_{I_m}(x) = S_m(n) := Σ_{k=m}^{n} 4/(k+2) = 4(H_{n+2} − H_{m+1}), so
  **R₀₁(I_m) = (2^m/(m+2)) Σ_{n≥m} (n+1)2^{-n-1}·16(H_{n+2} − H_{m+1})²**.
  Bound: S_m(n) ≤ 4(n−m+1)/(m+2); writing n = m+i and using m+i+1 ≤ (m+2)(i+1),
  2^m(n+1)2^{-n-1}S_m(n)² ≤ 2^{-i-1}(m+2)(i+1)·16(i+1)²/(m+2)² = 16·2^{-i-1}(i+1)³/(m+2). Since
  Σ_{i≥0}2^{-i-1}(i+1)³ = Σ_{j≥1} j³2^{-j} = 26, the series is ≤ 416/(m+2), so **R₀₁(I_m) ≤ 416/(m+2)² ≤ 104**.
- m = −M ≤ −1: for x ∈ E_n, F(x) = G_M + 4(H_{n+2} − 1) with G_M = Σ_{j=1}^{M} 4^{1−j}/(1+2^{-j}) < 4/3; for
  x ∈ [2^{i−1},2^i) (1 ≤ i ≤ M) the chain intervals containing x inside J are I_k, −M ≤ k ≤ −i, so
  F(x) = Σ_{j=i}^{M} 4^{1−j}/(1+2^{-j}) ≤ (4/3)4^{1−i} and w(x) = 1. Hence
  R₀₁(I_{−M}) = [Σ_{n≥0}(n+1)2^{-n-1}(G_M + 4(H_{n+2}−1))² + Σ_{i=1}^{M} 2^{i−1}(Σ_{j=i}^{M}4^{1−j}/(1+2^{-j}))²]/(2^M+1).
  Using (a+b)² ≤ 2a²+2b², Σ(n+1)2^{-n-1} = 2 and Σ(n+1)2^{-n-1}16(H_{n+2}−1)² = 2R₀₁(I_0) ≤ 208:
  numerator ≤ 64/9 + 416 + (16/9)(8/7) = 26784/63 < 426, so **R₀₁(I_{−M}) ≤ 426/3 < 142**.
- Hence C₀₁ = C₀₂ < 142 (rigorous); moreover **C₀₁ = C₀₂ = R₀₁(I_0) = 18.5421293338…**: for m ≥ 4,
  R₀₁(I_m) ≤ 416/36 < 11.6; for M ≥ 5, R₀₁(I_{−M}) ≤ 426/33 < 13; the remaining J = I_1, I_2, I_3, I_{−1},…,I_{−4}
  have rigorous rational enclosures (§3) below R₀₁(I_0).

**Conclusion (N1).** v = w as above satisfies (1.2), (1.3) (C = 12) and (T0-1), (T0-2) (C < 142; numerically
18.542…), under both readings of ⊆, while sup_J⟨v⟩_J⟨w⟩_J = ∞. **[proved]**

---

### 2. (P): (1.1)+(1.3)+(T0-2) ⇏ (1.2) and ⇏ (T0-1)  — **[proved]** (one pair violates both)

#### 2.1 The block B_N (N ≥ 1), on [0,1)
- v_N = b_k := (3/2)·2^{-k} on E_k (k ≥ 0) ("dyadic step version of 2x");
- w_N = a_k := 1/2 on E_k for k < N, and w_N = (1+2^N)/2 on [0, 2^{-N}) (a_k = (1+2^N)/2 for k ≥ N).

Means: ∫_0^1 v_N = (3/4)Σ_k 4^{-k} = 1, ∫_0^1 w_N = 1/2 + 1/2 = 1. Positivity: v_N > 0, w_N ≥ 1/2.

**Chain data.** ∫_{I_k} v_N = (3/4)Σ_{j≥k}4^{-j} = 4^{-k} ⇒ **V_k = 2^{-k}**, δv_k = 2^{-k-1} − (3/2)2^{-k} = **−2^{-k}**.
∫_{I_k} w_N = (2^{-k}+1)/2 for k ≤ N ⇒ **W_k = (1+2^{min(k,N)})/2**; **δw_k = 2^k** for 0 ≤ k ≤ N−1
((1+2^{k+1})/2 − 1/2), and δw_k = 0 for k ≥ N (w_N constant on I_N).
So γ¹_k = 2^k and γ²_k = 2/(1+2^k) for k ≤ N−1, and γ¹_k = γ²_k = 0 for k ≥ N.

**Local values (all dyadic J ⊆ [0,1)), from the chain formulas:**
- J ⊆ E_k: R₁₁ = a_k b_k = (3/4)2^{-k} (k < N) or (3/4)(1+2^N)2^{-k} ≤ (3/4)(1+2^{-N}) (k ≥ N); so **R₁₁ ≤ 9/8**,
  equality only for N = 1, J ⊆ E_1. The other four ratios vanish.
- R₁₁(I_m) = 2^{-m}(1+2^{min(m,N)})/2 ≤ 1 (= 1 only at m = 0).
- **R₁₃(I_m)** = 4^m Σ_{k≥m} 8^{-k}W_k = **2/3 + (4/7)2^{-m} − (2/21)4^{m−N}** for 0 ≤ m ≤ N, and (4/7)(1+2^N)2^{-m} for
  m ≥ N. Hence R₁₃ ≤ 26/21 − (2/21)4^{-N} **< 26/21** (max at m = 0).
- **R₀₂(I_m)** = 0 for m ≥ N; for m < N, 0 ≤ F²_{I_m} ≤ Σ_{k=m}^{N−1} 2/(1+2^k) < Σ_{k≥m}2^{1−k} = 2^{2−m}, so
  ∫_{I_m}(F²)²w < 4^{2−m}∫_{I_m}w = 4^{2−m}(2^{-m}+1)/2, and R₀₂(I_m) = 4^m∫_{I_m}(F²)²w **< 8(1+2^{-m}) ≤ 16**.
  Exact form: R₀₂(I_m) = 4^m[(1/4)Σ_{n=m}^{N−1}2^{-n}s_m(n)² + ((1+2^{-N})/2)s_m(N−1)²], s_m(n) = Σ_{k=m}^{n} 2/(1+2^k).
- **R₁₂(I_m)** = Σ_{k=m}^{N−1}4^k·2^{-k}·2^{-k} / (2^{-m}W_m) = **2^{m+1}(N−m)/(1+2^m)** (m < N; 0 for m ≥ N);
  strict: 2^{m+1}(N−m−1)/(1+2^m). At J = [0,1): **R₁₂ = N, R₁₂^s = N−1.**
- **R₀₁(I_m)**: F¹ on E_n equals t_m(n) = Σ_{k=m}^{min(n,N−1)}2^k = 2^{min(n,N−1)+1} − 2^m and 2^{-n-1}b_n = (3/4)4^{-n}, so
  R₀₁(I_m) = (3/4)2^m[Σ_{n=m}^{N−1}(2 − 2^{m−n})² + (4/3)4^{-N}(2^N − 2^m)²]/W_m. At J = [0,1) (W_0 = 1):
  **R₀₁ = 3N − 4 + 2^{2−N}, R₀₁^s = 3N − 7 + 2^{3−N}** (simple lower bound: t_0(n) ≥ 2^n for n ≤ N−1 gives ≥ 3N/4).

So uniformly in N, inside the block: C₁₁ ≤ 9/8, C₁₃ < 26/21, C₀₂ < 16; while R₁₂^s, R₀₁^s at [0,1) grow linearly in N.

Mechanism: v_N is "Lipschitz at the dyadic level" (|Δ_I v| = |I|·const on the chain, ⟨v⟩_{I_m} = |I_m|), so (1.1),
(1.3), (T0-2) are all controlled by the bounded mass ∫_{I_m} w ≤ 1; but the w-mass sits at the point 0 at N scales, so
the packing sum Σ_k (∫_{I_{k+1}}w)² in (1.2) and the chain sum in (T0-1) grow like N.

#### 2.2 Gluing lemma (stated and proved)

**Lemma G.** Let (v_N, w_N), N ∈ 𝒩 ⊆ {1,2,…}, be weights on [0,1) with ⟨v_N⟩_{[0,1)} = ⟨w_N⟩_{[0,1)} = 1. Put
v(x) = v_N(x−N), w(x) = w_N(x−N) on [N,N+1) for N ∈ 𝒩, and v = w = 1 on every other unit interval [j,j+1).
For each of the five ratios let ρ(N) := sup_{J⊆[0,1)} R(J; v_N, w_N) (local constant). Then, for (1.2), (1.3),
(T0-1), (T0-2): C(v,w) = sup_{N∈𝒩} ρ(N) (⊆ reading), and for (1.1): C(v,w) = max(1, sup_N ρ(N)). Moreover
R(J; v,w) ≥ R(J−N; v_N, w_N) for J ⊆ [N,N+1) (equality), in both readings.

*Proof.* (i) Every dyadic I with |I| ≥ 1 is a union of unit intervals, each with v- and w-mean 1, so
⟨v⟩_I = ⟨w⟩_I = 1; hence Δ_I v = Δ_I w = 0 whenever |I| ≥ 2 (both halves have means 1), and those I contribute
nothing to any sum or to F¹, F². (ii) If |J| ≤ 1, J lies in a single unit interval and every quantity at J involves
only v, w on J: it equals the translated block quantity, or (background) all oscillations vanish and R₁₁ = 1.
Integer translation preserves 𝒟 at scales ≤ 1. (iii) If |J| = 2^M ≥ 2, let U_1,…,U_{2^M} be its unit dyadic
subintervals. Then R₁₁(J) = 1; by (i), Σ_{I⊆J}|Δ_I w|²⟨v⟩_I|I| = Σ_i Σ_{I⊆U_i}(…) = Σ_i R₁₂(U_i)|U_i|⟨w⟩_{U_i}
= Σ_i R₁₂(U_i), so R₁₂(J) = 2^{-M}Σ_i R₁₂(U_i) ≤ max_i R₁₂(U_i); identically for R₁₃. For T0: c_I = 0 for |I| ≥ 2,
so F¹_J = F¹_{U_i} on U_i and ∫_J(F¹_J)²v = Σ_i R₀₁(U_i), hence R₀₁(J) = 2^{-M}Σ_i R₀₁(U_i); same for R₀₂.
(Under the strict reading the big-J ratio is the average of the *non-strict* unit ratios, still ≤ sup ρ.) ∎

(Normalization is free: (v,w) → (λv, μw) multiplies all five ratios by λμ; our blocks already have means 1.)

#### 2.3 Theorem P
Glue all blocks B_N, N = 1,2,3,… (block N on [N,N+1), v = w = 1 elsewhere). Then:
- (1.1) holds with C₁₁ = 9/8; (1.3) holds with C₁₃ = 26/21 (sup, not attained); (T0-2) holds with C₀₂ ≤ 16
  (numerically sup = 8, not attained); valid for both readings.
- (1.2) fails: R₁₂^s([N,N+1)) = N − 1 → ∞ (R₁₂ = N).
- (T0-1) fails: R₀₁^s([N,N+1)) = 3N − 7 + 2^{3−N} → ∞ (R₀₁ = 3N − 4 + 2^{2−N}).
v is bounded (≤ 3/2), w > 1/2 is unbounded but locally integrable. Hence {(1.1),(1.3),(T0-2)} ⇏ (1.2) and
{(1.1),(1.3),(T0-2)} ⇏ (T0-1). **[proved]**

Remark (scope): this single pair violates (1.2) **and** (T0-1), so it says nothing about (N2) (which needs (T0-1)
to hold) or (N3) (which needs (1.2) to hold). In the block, R₀₁ ≈ 3·R₁₂ at J = [0,1) — both fail together.

---

### 3. Exact rational numerics (evidence; code in /tmp/br_fc)

- `dyadic_bf.py`: brute force over **every** dyadic J in a window [0,2^M) for step weights at resolution 2^{-L}; all
  ten ratios (five conditions × two readings) in exact rationals. `chain.py`: the chain formulas of §0 (independent code).
- `n1_check.py` ((N1), weight truncated at level L by putting w = W_L on [0,2^{-L}), which leaves all averages over
  dyadic intervals of length ≥ 2^{-L} unchanged): windows (M,L) = (3,10), (4,9), (2,11). Brute force = chain formulas
  on every chain interval; every non-chain J has all four sums = 0. Sup R₁₂ = 11.949, 11.906, 11.973 (→ 12);
  sup R₀₁ = 18.475, 18.414, 18.508 (→ 18.542); all at J = [0,1); R₁₁ = (L+2)² at the core.
- `p_check.py` ((P), window [0,8): background on [0,1), blocks N = 1..7 on [N,N+1), truncated at L = 10 by v = V_L on
  the core): brute force = chain formulas in every block; all non-chain J inside blocks have zero sums; **the gluing
  identity of Lemma G (iii) holds exactly for every dyadic J with |J| ≥ 2**; means of all |I| ≥ 1 equal 1 and Δ_I = 0
  for |I| ≥ 2. Window sups: R₁₁ = 9/8 (block 1, J = E_1), R₁₃ = 1.23809 (< 26/21), R₀₂ = 6.34; unit values at
  [N,N+1): R₁₂ = N, R₁₂^s = N−1, R₀₁ = 1, 3, 5.5, 8.25, 11.125, 14.0625, 17.03 (= 3N−4+2^{2−N} up to truncation).
- `exact_infinite.py` (untruncated weights):
  - (N1), exact: R₁₂(I_m) = 8 + 8/(m+2) checked for 0 ≤ m < 200; R₁₂(I_{−M}) = X_M/(2^M+1) checked for 1 ≤ M < 80
    (values 9, 113/20, 461/144, 1861/1088, …, decreasing). T0 ratio, rigorous enclosure (exact partial sums to
    n = m+240 plus explicit tail bound; width < 10^{-64}):

    | J | I_{−4} | I_{−3} | I_{−2} | I_{−1} | I_0 | I_1 | I_2 | I_3 | I_7 | I_20 | I_50 |
    |---|---|---|---|---|---|---|---|---|---|---|---|
    | R₀₁ = R₀₂ | 3.2280 | 6.0594 | 10.6569 | 16.3614 | **18.5421293338** | 8.7228 | 5.0843 | 3.3348 | 1.0841 | 0.1904 | 0.0349 |
    | R₁₂ = R₁₃ | 1861/1088 | 461/144 | 113/20 | 9 | **12** | 32/3 | 10 | 48/5 | 80/9 | 92/11 | 106/13 |
    | R₁₁ | 1.129 | 1.266 | 1.5625 | 2.25 | 4 | 9 | 16 | 25 | 81 | 484 | 2704 |
  - (P), exact rationals for every N ≤ 120 and every chain J: identities R₁₃(I_m) = 2/3 + (4/7)2^{-m} − (2/21)4^{m−N},
    R₁₂(I_m) = 2^{m+1}(N−m)/(1+2^m), R₀₁(I_0) = 3N−4+2^{2−N}, R₀₁^s(I_0) = 3N−7+2^{3−N}, R₀₂(I_m) < 8(1+2^{-m}) all
    asserted exactly (N < 60). sup R₁₃ = 26/21 − (2/21)4^{-N} < 26/21; sup R₀₂ over N ≤ 120 equals 8 − 1.9·10^{-17}
    (never ≥ 8); sup R₁₁ = 9/8 (N = 1, J = E_1).

### 4. Phase 1 tags
- **(N1) [proved]** — explicit v = w = 1 + ⌊log₂(1/x)⌋ on (0,1), 1 elsewhere; C₁₂ = C₁₃ = 12, C_{T0-1} = C_{T0-2} < 142
  (≈ 18.542), ⟨v⟩⟨w⟩ unbounded.
- **(P) [proved]**, both parts, by one glued pair (Lemma G) satisfying (1.1) (9/8), (1.3) (26/21), (T0-2) (≤ 16) and
  violating (1.2) and (T0-1) (ratios N−1 and 3N−7+2^{3−N} on [N,N+1), strict reading).

*Phase 1 saved before any constructor/audit file was opened.*

---

## PHASE 2 — comparison with `constructor_A.md`

Version compared: `constructor_A.md` dated 2026-12-06 17:50 UTC (sha256 prefix 891bff11bf37974d); ledger items C1, C2, C5
of NOTE §6 (read only after Phase 1). `audit_hostile.md` did not exist at the time. I did not run `code_A/`; A's numbers
were re-evaluated with the Phase-1 evaluators (`/tmp/br_fc/cmp_A.py`).

### (N1) vs A, Theorem 2.1
- **Same mechanism, same weight on [0,1)** (W = k+1 on R_k = E_k). Only difference: A puts W = 2 off (0,1), I put 1.
  With 2, ⟨W⟩_{[0,2^n)} = 2 and the big intervals have zero jump; with 1 they carry jumps 2^{1−M}, which I summed
  (the terms X_M and G_M). Both choices work.
- Line by line: (a) averages ⟨W⟩_{J_k} = k+2 and jumps 2 match my chain data; the "only the J_k are active" argument is
  the same as my Lemma 0(b) (same multiple-of-2^{-j} argument). (b) 8(n+3) ≤ 12(n+2) is the same as my
  R₁₂(I_m) = 8 + 8/(m+2). A's big-J chain "24·2^{-n} ≤ 12 ≤ 12⟨W⟩_J" is correct but loose: the true ratio is
  12·2^{-n} ≤ 6. (c) Same bound 416/(n+2), from n+1+i ≤ (n+2)(i+1) and Σj³2^{-j} = 26. A's big-J step
  2^{-n}·208 ≤ 104 ≤ 104⟨W⟩_J is correct. (d) Same.
- Constants: (1.2)/(1.3) = 12 in both, sharp, attained at J = [0,1). For (T0-1)/(T0-2) A states 104, which is a valid
  but not sharp upper bound. The sharp value is 18.5421293338… at J = [0,1) for **both** versions, since the weights agree
  on [0,1). Brute force of A's variant (window [0,8), truncation L = 11): sup R₁₂ = 11.973 and sup R₀₁ = 18.508, both at
  [0,1); big J give 5.99, 2.99, 1.50 for (1.2) and 9.25, 4.63, 2.31 for (T0-1).
- **Discrepancies: none of substance.**

### Gluing: A, Lemma 3.1 vs my Lemma G
Same statement (mean-1 blocks on [j,j+1), background 1, and C = sup of the block constants, or max(1, ·) for (1.1)) and the
same proof (Δ_I = 0 for |I| ≥ 2; big-J sums split over unit blocks). A writes it for the ⊆ reading only. Under ⊊, the
ratio at a big J is the average of the *non-strict* unit ratios, so it is still bounded by the sup; nothing changes.
**No discrepancy.**

### (P) vs A, Proposition 4.1 / Corollary 4.2
- **Different block, same mechanism.** A's block is a one-parameter "leaky spine": ⟨v⟩_{J_k}⟨w⟩_{J_k} = 1 exactly along
  the spine, ⟨w⟩_{J_k} = (2−η)^k, a w-leak of ηb_k into each ring, and η = 1/L. My block takes v = (3/2)2^{-k} on the
  rings and w equal to a point-like mass 2^{N−1} on [0,2^{-N}) on top of a uniform 1/2. In both, v decays
  dyadic-linearly along the spine (|p| ≈ 1) and the w-mass is conserved over about L (resp. N) generations, so (1.2) and
  (T0-1) grow linearly while (1.1), (1.3), (T0-2) stay controlled by the bounded w-mass. This matches A's remark that on
  spines (1.2) and (T0-1) fail together, and my scope remark in §2.3.
- Line by line: averages (b_{k+1}+ηb_k)/2 = b_k and the analogous identity for a_k check out. Jumps 2(1−η)b_k and
  −2(1−η)a_k/(2−η) check out. (1.1) = 1, with ring products η(3−2η)/(2−η) ≤ 1, checks out. The (1.2) closed form
  8(1−η)²(1−(1−η/2)^{L−n})/η checks out (reproduced exactly: 7.4487, 19.7607, 32.2613, 44.8076 for L = 4, 8, 12, 16).
  (1.3) ≤ 8/3 checks out. (T0-2) ≤ 16 via G ≤ 4(1−η)a_n checks out. The (T0-1) diagonal argument checks out, and the
  exact R₀₁(J_0) = 11.80, 44.41, 80.50, 117.44 are reproduced.
- **Slip 1 (harmless, factor 2):** A's (T0-1) display shows 8(1−η)⁴(3−2η)(2−η)^{−3}Σ_{m<L}(1−η/2)^m "which is the
  stated bound". But Σ_{m<L}(1−η/2)^m = 2(1−(1−η/2)^L)/η, so the computed sum is **twice** the stated bound. The stated
  bound is therefore true but weaker than what was computed (at L = 4: stated 1.954, diagonal 3.909, exact 11.80).
  "≥ 0.30L" could read "≥ 0.61L". No effect on the claim.
- **Omission (minor, easily fixed):** A does not verify the strict reading I ⊊ J for the two *failing* conditions; the
  remark "(i) left sides only decrease" in Thm 2.1 covers only conditions that hold. Fix: removing the J_0 term costs at
  most 4(1−η)² in (1.2) and the m = 0 diagonal term in (T0-1), and both stay linear in L. Evaluated:
  R₁₂^s(J_0) = 5.20, 16.70, 28.90, 41.29 and R₀₁^s(J_0) = 7.25, 36.45, 71.28, 107.56 (L = 4, 8, 12, 16).
- **Slip 2 (cosmetic):** the parenthetical "(1.3) ≤ 1.26": the exact sup at L = 16 is 1.2623 > 1.26, a rounding slip.
  The proven bound is 8/3. The other parenthetical values ((1.1) = 1, (T0-2) ≤ 13.31) are reproduced exactly.
- Constants side by side. A: (1.1) 1, (1.3) 8/3 (numerically ≤ 1.27), (T0-2) 16 (numerically ≤ 13.31); (1.2) ≥ L and
  (T0-1) ≥ 0.3L. Mine: (1.1) 9/8, (1.3) 26/21, (T0-2) < 16 (numerically < 8); (1.2) and (T0-1) on [N,N+1) equal
  N−1 and 3N−7+2^{3−N} (strict, exact).
- Corollary 4.2's mirror statement ({(1.1),(1.2),(T0-1)} ⇏ (1.3),(T0-2)) follows from the v ↔ w symmetry. **No
  discrepancy affecting the claim.**

### Verdicts (level 1)
- **(N1): VALID.** My independent reconstruction succeeded and agrees with A, Thm 2.1. A's constants 12 (sharp) and
  104 (valid, not sharp; the sharp value is 18.5421…) are correct.
- **(P): VALID.** My independent reconstruction, with a different block, succeeded. A's Prop. 4.1, Cor. 4.2 and Lemma 3.1
  were checked line by line and numerically and are correct. The remarks to record are two harmless slips (the factor-2
  in the (T0-1) lower bound and the "≤ 1.26" rounding) and one minor omission (the strict reading for the failing
  conditions, fixed above).
- Out of scope, not audited: A §1, §5, §6 beyond the gluing union-closure. The {1.1} normalized-block family used in A §6
  (truncated W/2) is consistent with my truncated (N1) numerics: constants divided by 4, and (1.1) = (L+2)²/4.
