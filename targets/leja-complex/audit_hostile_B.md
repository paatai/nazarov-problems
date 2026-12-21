STATUS: v1 (2026-12-20 22:18 PT). The main result survives: under (H), CKL_sep fails for every τ. Verdict on the target: VALID WITH FIXES, with one INVALID side claim ("(P) holds on D̄ / CKL_sep is strictly stronger than (P)").

# N162 — Hostile audit B of `constructor_B.md` (concentric golden rings)

Role: hostile auditor B, target N162 (`targets/leja-complex/`). Written 2026-12-20 (Pacific).

**Target.**
- `targets/leja-complex/constructor_B.md`, commit e0131aab, md5 `0f43b510441ad15bb08b0bd9142a4b83`, 226 lines.
- The md5 was re-checked at the end of the audit and is unchanged.
- The target's code is in `targets/leja-complex/code_B/`.

**Reference.** The verified paper `paper/leja-complex/main.tex`. It is relied on, as instructed.

**Independent code.** `targets/leja-complex/code_hostile_B/`.
- It was written from scratch and imports nothing from `code_B/`.
- Phases {aα} are computed from a 256-bit integer representation of α. They are exact to about 2^{-60} for every offset used, instead of floating-point `a*alpha mod 1`.
- Outputs are quoted below. Section 10 says how to rerun them.

**Conventions.**
- PF(1)=1, PF(2)=2 is the paper's F_k, equal to the target's F'_k.
- SF(1)=SF(2)=1 is the standard Fibonacci sequence, the target's F_k in §2. So PF(m) = SF(m+1).
- α = (√5−1)/2 and φ = 1/α.
- Line numbers refer to `constructor_B.md`.

---

## 0. Verdict table

| # | Claim in `constructor_B.md` | Verdict |
|---|---|---|
| 1a | Lemma C-B3(i): I_τ ≥ I_1 for τ ∈ (0,1] | **VALID** (in fact I_τ ≥ I_1/τ) |
| 1b | Lemma C-B3(ii): I_τ is invariant under similarities | **VALID** (already stated in the paper after `eq:Xj`) |
| 1c | Target-map reformulation (1) of I_τ | **VALID WITH FIXES** (F4: the parametrisation is misstated; harmless for the proofs once corrected) |
| 2 | Lemma C-B2: Δ = 3, D = 3^{L+1}, D/Δ = 3^L, m_i ≥ 2i; ‖F_kα‖ = α^k; best approximation; indexing | **VALID** (cosmetic fixes F10; no off-by-one in §2) |
| 3 | Lemma C-B1 (unconditional): I_1(y^{(L)}) ≥ 3^{−L} ∏_i g(N_i) | **VALID WITH FIXES** (expository, F5: straddling blocks are covered but not mentioned) |
| 4 | Lemma C-B4 under (H): B(F'_m) ≥ cm and log I_1 ≥ c′L² − L log 3 | **VALID WITH FIXES** (F2: z(F'_m−1) = ⌊m/2⌋, not ⌊(m+1)/2⌋, and the bound survives; F3: "proved ρ_H" and "certified proof" are overclaims; F6: the Θ in the exponent is unproved) |
| 5a | Theorem C-B5: CKL_sep(τ;A,C) fails on C for every τ, A, C, so `prob:ckl` has the answer "no" | **VALID, conditional on (H)** |
| 5b | Corollary C-B5′: failure on D̄ | **VALID, conditional on (H)**. It is equivalent to C-B5 by similarity, not a strengthening (F8). A genuine strengthening is available for free (§5.2). |
| 5c | Corollary C-B6(1): the route "CKL_sep ⇒ (P)" is blocked | **VALID WITH FIXES** (wording, F7) |
| 5d | Corollary C-B6(2): G1 (CKL_sep for every uniformly perfect K) is impossible | **VALID, conditional on (H)** |
| 5e | Corollary C-B6(3), with the same claim in §0 (line 28) and §9: "(P) holds on D̄ … CKL_sep is strictly stronger than (P)" | **INVALID as stated** (F1). (P) on D̄ is not proved: Theorem C is τ = 1 only, with constants that blow up as \|x_0\| → 1, and τ < 1 is the open `prob:disc`. A precise replacement is in §5.5. |
| 6 | (H) is the paper's `eq:H`, used in the same form, with no hidden hypothesis | **VALID** |
| 7 | C-B7 numerics | **VALID WITH FIXES** (attribution F9, F10). Reproduced independently to every printed digit. |
| N | Novelty of the negative answer to `prob:ckl` via multi-scale golden rings | **New as far as we can tell** (§8) |

**Bottom line.**
- The main theorem survives every attack: under (H), CKL_sep(τ;A,C) fails on C for every τ ∈ (0,1] and all A, C. Hence it also fails on D̄ and on every set containing similar copies of the rings, and Problem `prob:ckl` has a negative answer.
- No link of the chain C-B2 → C-B1 → C-B4 → C-B5 is broken.
- The defects are:
  - an F-versus-F′ off-by-one in a Zeckendorf formula, absorbed by slack in the next line;
  - a misstated equivalence in reformulation (1);
  - one unmentioned case (straddling blocks), which the argument handles;
  - four overclaims:
    - "(P) holds on D̄" and "CKL_sep is strictly stronger than (P)";
    - "the proved value ρ_H ≈ 1.13";
    - "a certified proof that the exponent is unbounded";
    - an unproved Θ in "(D/Δ)^{Θ(log(D/Δ))}".

---

## 1. Claim 1: Lemma C-B3 and the target-map reformulation (1)

**Definition checked against.** The paper's `eq:Itau` reads:
- R_n(y) = ∏_{l<m} ∏_{n_l ≤ j < n_{l+1}} |y_{n_{l+1}} − y_j| / ∏_{j=1}^q |y_0 − y_j|;
- I_τ(y) = min_n τ^{−m(n)} R_n(y), over 0 = n_0 < … < n_m = q.

The target's display in §1 (lines 50–53) is identical.

**Attack 1.1 (C-B3(i)).**
- Every term satisfies τ^{−m}R_n ≥ R_n, because m ≥ 1 and τ ≤ 1. The proof is correct.
- It even gives I_τ ≥ τ^{−1} I_1, since τ^{−m} ≥ τ^{−1}.
- `cb3_check.py` tested 400 random configurations (1 ≤ q ≤ 10) with τ ∈ {1, 0.7, 0.3}: no violation of I_τ ≥ I_1/τ. The exact values come from brute force over all switching sequences, which agrees with my dynamic program to 1.8e−15.
- **VALID.**

**Attack 1.2 (C-B3(ii)).**
- The numerator has Σ_l (n_{l+1}−n_l) = q factors and the denominator has q factors. Each factor scales by |λ|, and translations cancel. The proof is correct.
- The paper states the same invariance right after `eq:Xj`.
- On the same 400 configurations with random (λ, c), |λ| ranging from 10^{−3} to 10^3, max |log I_τ(y) − log I_τ(λy+c)| = 3.0e−11.
- **VALID.**

**Attack 1.3 (reformulation (1), lines 55–59).** The text says: "A switching sequence is equivalent to the non-decreasing target map t: {0,…,q−1} → {1,…,q}". Then (1) is written as a minimum over t.
- The map n ↦ t_n is injective, but its image is **not** the set of all non-decreasing t with t(j) > j.
- Counts from `indexing_and_targetmap.py`:

  | q | 3 | 4 | 5 | 6 | 7 |
  |---|---|---|---|---|---|
  | switching sequences (2^{q−1}) | 4 | 8 | 16 | 32 | 64 |
  | non-decreasing maps with t(j) > j (Catalan numbers) | 5 | 14 | 42 | 132 | 429 |

- The maps of the form t_n are exactly those with t(j) = min(t({0,…,q−1}) ∩ (j,q]) for every j. This was checked by enumeration for q ≤ 7, and it is immediate since image(t_n) = {n_1,…,n_m}.
- Counterexample. Take q = 3 and t = (2,3,3). It is non-decreasing with t(j) > j, but it is no t_n: 2 lies in the image and 1 < 2 < 3 = t(1).
  - For y = (0, 10, 1, 10.5), the true value is I_1 = 0.452381 (the minimum over the 4 switching sequences).
  - The minimum of the right-hand side of (1) over all non-decreasing t with t(j) > j is 0.045238, attained at t = (2,3,3).
  - So (1), read with the stated parametrisation, defines a different and smaller quantity.
- **Impact on the rest of the note: none, provided "target map" means "t_n for a switching sequence n".**
  - (a) The proof of C-B1 starts "fix any target map t (equivalently any switching sequence)" and then works with "switching blocks". Its internal-cost step uses the switching-sequence property that the points sharing the target n_{l+1} form the run [n_l, n_{l+1}), which ends immediately before its target.
    - This property holds for t_n and fails for general t. For t = (2,3,3), point 0 has target 2 but point 1 does not.
    - Without it, a group's product would be a shifted Sudler product rather than P_ℓ.
    - So C-B1 is proved for switching sequences, which is all that is needed. It is not proved for arbitrary non-decreasing t.
  - (b) `code_B/itau.py` minimises over switching sequences: its dynamic program matches my brute force. The numerics are therefore unaffected.

**Result.** C-B3(i) and (ii) are **VALID**. The reformulation (1) is **VALID WITH FIXES** (F4).

---

## 2. Claim 2: Lemma C-B2 (separation, diameter, m_i ≥ 2i, continued fractions, indexing)

**Attack 2.1 (the integers m_i).**
- `rings_exact.py` computes m_i exactly: it decides 3^i ≥ φ^m in 60-digit arithmetic and asserts a margin.
- For i = 1..12 it gives m_i = 2, 4, 6, 9, 11, 13, 15, 18, 20, 22, 25, 27, exactly as stated.
- The two definitions of m_i agree: "min{m : 3^iα^{m+1} < 1}" and "the largest m with 3^iα^m ≥ 1".
- The tightest case is i = 7, where 3^7α^{16} = 0.991 < 1.
- m_i ≥ 2i holds because 3α² = 1.14590 > 1.
- Typo (line 76): log 3/log φ = 2.28301…, not 2.28320…. It has no effect.

**Attack 2.2 (continued fractions; F versus F′ versus the paper's F_k).**
- ‖SF(k)α‖ = α^k holds exactly for every k ≥ 2 and fails only at k = 1, where ‖α‖ = α². This was checked for k ≤ 39 in 60 digits. Equivalently, ‖PF(k)α‖ = α^{k+1} for all k ≥ 1.
- The Binet step uses (1+α²)/√5 = α, which is correct.
- The minimiser of ‖dα‖ over 1 ≤ d < SF(m+1) is d = SF(m), uniquely. This was checked for m = 2..25. It is the classical best-approximation property of the convergent denominators SF(k+1) of [0;1,1,…].
- Ring i has N_i = PF(m_i) = SF(m_i+1) points, so the offset differences are d ∈ [1, N_i−1]. The minimum is at d = SF(m_i) = PF(m_i−1), with value α^{m_i}, as the target says.
- §2 uses SF for "F" and states F'_m = SF(m+1). **There is no off-by-one in §2.** The only indexing slip in the note is in §4 (Claim 4).
- The indexing in §2 is tight. With PF(m_i+1) points per ring, the minimum would be α^{m_i+1}, and since 3^iα^{m_i+1} < 1 the chord could drop below 3.

**Attack 2.3 (the sine bound).** The bound sin x ≥ (2/π)x is used at x = πα^{m_i}. It needs x ≤ π/2, i.e. m_i ≥ 2. This holds since m_i ≥ 2i ≥ 2, but it is not stated.

**Attack 2.4 (brute-force geometry).**
- For L ≤ 8 (q ≤ 5765), `rings_exact.py` computes all pairwise distances among y_0..y_{q−1}.
- The minimum is exactly 3.000000000, attained between the centre and ring 1.
- The within-ring minimal chords for i = 1..12 are 5.59, 7.96, 9.41, 6.69, 7.67, 8.79, 10.07, 7.13, 8.18, 9.37, 6.63 and 7.60. All exceed 4, as the proof says.
- D = 3^{L+1} and D/Δ = 3^L exactly.
- y_q is distinct from all other points and, as the definition allows, not separated.
- q ≤ 9(D/Δ)² is the paper's `prop:packing`.

**Attack 2.5 (code).** `code_B/separation.py` line 48 prints "Claim: within-ring chord … >= 4/alpha = 6.47 > 3". This is false: the chord is 5.59 at i = 1 and 6.63 at i = 11. What the `.md` proves, and what holds, is "≥ 4". This is cosmetic.

**Result.** **VALID** (cosmetic fixes F10).

---

## 3. Claim 3: Lemma C-B1 (the unconditional reduction)

**Independent exact I_1.**
- My dynamic program is V[k] = min_{p<k} (V[p] + Σ_{j=p}^{k−1} log|y_k − y_j| + log(1/τ)), with log I_τ = V[q] − Σ_{j≥1} log|y_0 − y_j|.
- Checks against brute force over all 2^{q−1} switching sequences:
  - L = 1, 2, 3 (q = 3, 8, 21; the last case has 1,048,576 sequences): differences exactly 0.
  - 40-digit dynamic program for L ≤ 5: differences at most 3.6e−13.

**Test harness (`reduction_check.py`).** For each switching sequence it forms t_n and asserts the following:
- (a) identity (2), against direct evaluation of log R_n;
- (b) the escapes of each ring form a nonempty suffix;
- (c) the internal points of each ring are grouped by target, and each group is a run of consecutive offsets ending immediately before its target, with product P_len(α);
- (d) the group lengths form a composition of N_i − e_i;
- (e) every escape has c_j ≥ 2;
- (f) Σ_{j∈ring i} log c_j ≥ log f_α(N_i−e_i) + e_i log 2 ≥ log g(N_i).

For L = 1..6 it ran 321 switching sequences per L, 1926 in total. They were:
- random sequences at six switch densities;
- sequences whose switch points avoid entire rings, which forces blocks to straddle between 2 and L rings;
- per-ring Zeckendorf sequences;
- the dynamic-program optimum.

**Every assertion held.**

**Attack 3.1 (identity (2)).**
- The denominator is ∏_i (3^i)^{N_i} · 3^{L+1}.
- The numerator splits as |y_{t(0)}| times the products over the rings.
- Verified on all 1926 sequences.

**Attack 3.2 (escapes form a suffix).**
- t_n is non-decreasing, so {j ∈ B_i : t(j) > max B_i} is an up-set of B_i, i.e. a suffix.
- The last index of B_i escapes, since t(j) ≥ j+1. **Correct.**

**Attack 3.3 (blocks straddling two or more rings).**
- A block [n_l, n_{l+1}) whose reference n_{l+1} lies in ring i may start in an earlier ring, or at j = 0.
  - Its points in earlier rings have targets beyond their own ring. They are therefore escapes of their own rings and are charged ≥ 2 there.
  - Its ring-i points are the offsets 0,…,b−1, where b is the offset of n_{l+1}. This run ends immediately before its reference, so its product is P_b, which is the target's formula with a = 0.
- So the argument covers straddling blocks, but the text never says so. Lines 128–130 treat only "a block consisting of the ℓ consecutive internal points at ring-offsets a, …, a+ℓ−1".
- In the tests, 2064 ring-groups came from straddling blocks, 635 of them from blocks spanning three or more rings. All assertions held.
- **Correct; add one sentence (F5).**

**Attack 3.4 (internal cost is a Sudler composition of N_i − e_i).**
- The internal prefix of ring i has length N_i − e_i. It is partitioned into runs, each ending immediately before its reference, which is a ring-i point (possibly the first escape point).
- Each run contributes P_ℓ, and the lengths add up to N_i − e_i.
- **Correct.** As noted in Attack 1.3, this step uses the structure of switching sequences.

**Attack 3.5 (escape cost c_j ≥ 2).**
- An escape to ring i′ ≥ i+1 is at distance ≥ 3^{i′} − 3^i ≥ 2·3^i.
- An escape to y_q is at distance ≥ 3^{L+1} − 3^i ≥ 2·3^i.
- **Correct.** For i′ = i+1, c_j ∈ [2, 4].

**Attack 3.6 (the j = 0 term).**
- t(0) ≥ 1 gives |y_{t(0)}| ≥ 3, so |y_{t(0)}|/3^{L+1} ≥ 3^{−L}.
- This is the only source of the −L log 3 term, which comes from the denominator factor 3^{L+1} of y_q.
- **Correct.**

**Attack 3.7 (definition of g).** e ranges over [1, N], and e = N gives f_α(0)·2^N with f_α(0) = 1. In the dynamic-program optimum, e_i = 1 in every ring for every L ≤ 9.

**Attack 3.8 (exact I_1 against the bound; `reduction_check.py`, `large_L.py`).**

| L | q | exact log I_1 | reduction bound −L log 3 + Σ log g(N_i) | gap |
|---:|---:|---:|---:|---:|
| 1 | 3 | 0.8586 | 0.2173 | 0.641 |
| 2 | 8 | 1.9262 | 1.2359 | 0.690 |
| 3 | 21 | 3.8410 | 3.1072 | 0.734 |
| 4 | 76 | 7.1903 | 6.3101 | 0.880 |
| 5 | 220 | 11.3850 | 10.3934 | 0.992 |
| 6 | 597 | 16.4628 | 15.3560 | 1.107 |
| 7 | 1584 | 22.4211 | 21.1973 | 1.224 |
| 8 | 5765 | 29.7139 | 28.3244 | 1.390 |
| 9 | 16711 | 37.8841 | 36.3298 | 1.554 |
| 10 | 45368 | 46.9327 | 45.2137 | 1.719 |
| 11 | 166761 | 57.2844 | 55.4474 | 1.837 |

The bound is never violated. The gap grows slowly, so the target's "tight to ≤1.6 in log" (line 135) holds through L = 9 only (F10).

**Result.** **VALID WITH FIXES** (expository: F5; read "target map" as in F4).

---

## 4. Claim 4: Lemma C-B4 under (H)

**Attack 4.1 (f_α(M) ≥ ρ^{z(M)}).** This is exactly the argument in the proof of the paper's `prop:unbounded`: concatenate the Zeckendorf representations of the parts, then apply `lem:zeck` and (H). **Correct.**

**Attack 4.2 (the formula for z(F'_m − 1); indexing).**
- Line 149 says "z(F'_m−1) = z(F_{m+1}−1) = ⌊(m+1)/2⌋ (by `lem:zeck`)". **This is false for every odd m.**
- The correct value is z(PF(m) − 1) = ⌊m/2⌋. The proof of `prop:unbounded` shows that F_m − 1 = F_{m−1} + F_{m−3} + ⋯, in paper indexing, is the Zeckendorf representation.
- Enumeration for m ≤ 30 (`indexing_and_targetmap.py`): z = ⌊m/2⌋ every time, while ⌊(m+1)/2⌋ is wrong for all odd m. For example, PF(3) − 1 = 2 = PF(2), so z = 1, not 2.
- Origin of the slip: the paper's formula z(F_k − 1) = ⌊k/2⌋ is in paper indexing, and the target applied it with the standard index k = m+1.
- The citation is also off. `lem:zeck` contains only subadditivity; the formula is in the proof of `prop:unbounded`.
- **Impact: none on the conclusion.** With the correct value, z(F'_m − e) ≥ ⌊m/2⌋ − z(e−1) ≥ ⌊m/2⌋ − m/4 − 1 ≥ m/4 − 3/2. So the target's next bound "≥ m/4 − 2" (line 150) still holds; the target had slack. (F2)

**Attack 4.3 (the crude bound z(e−1) ≤ log_φ e + 1 for e ≤ φ^{m/4}).**
- True. Even z(n) ≤ (log_φ n)/2 + 1 holds for 1 ≤ n ≤ 2·10^5 (checked), with z(0) = 0.
- Hence z(e−1) ≤ m/4 + 1. **Correct.**

**Attack 4.4 (large e).**
- For e > φ^{m/4}, the bracket is ≥ e log 2 > φ^{m/4} log 2 ≥ (m/4) log ρ once m ≥ m_0.
- So B(F'_m) ≥ (m/4 − 2) log ρ ≥ (log ρ/8)·m for m ≥ max(m_0, 16). **Correct.**
- Numerically, B(PF(m)) = ⌊m/2⌋ log ρ + log 2 with minimiser e = 1, for every m tested (m = 4, 8, …, 28), both at ρ = 1.13 and at ρ = P_1(α). For example, at m = 28 and ρ = 1.13, B = 2.404 against the proof's bound of 0.611.

**Attack 4.5 (summation over rings).**
- m_i ≥ 2i, B ≥ 0, and the rings with i < m_0/2 are dropped.
- Σ_{i=⌈m_0/2⌉}^{L} 2i = L(L+1) − O(1).
- With C-B1, log I_1 ≥ −L log 3 + Σ_i B(N_i) ≥ c′L² − L log 3 − O(1). **Correct.**

**Attack 4.6 (super-polynomial growth in D/Δ = 3^L).** The algebra on lines 159–162 is correct.

**Attack 4.7 ("quasi-polynomial (D/Δ)^{Θ(log(D/Δ))}", line 24; "(D/Δ)^{Θ(log(D/Δ))}" in §9).** Only the lower bound is proved. The matching upper bound log I_1 = O(L²) is true but not in the note. Here is a short proof:
- In ring i, take as blocks the Zeckendorf parts of N_i − 1, which are PF(m_i−1), PF(m_i−3), …, and let the last ring point switch to the first point of the next ring (or to y_q).
- The escape factor is then ≤ 4 and the j = 0 factor is ≤ 1.
- The Sudler products at Fibonacci lengths are bounded, P_{PF(k)}(α) ≤ C_0 for all k (they converge at the golden rotation number; Mestel–Verschueren).
- Hence log I_1 ≤ Σ_i (⌊m_i/2⌋ log C_0 + log 4) = O(L²).
- Either add this or write "at least (D/Δ)^{c log(D/Δ)}" (F6).

**Attack 4.8 (the parenthetical on line 164).** It reads: "With the **proved** value ρ_H≈1.13 of (H) argued from Hauke in the paper … tabulates the certified bound … a certified, (H)-conditional proof that the exponent is unbounded even with the weak ρ_H." This contains two overclaims.
- (a) Remark `rem:H` says that (H) "as far as we can tell" follows from Hauke. ρ_H ≈ 1.13 is "a numerical evaluation" inside a computer-assisted argument that the paper has "not re-verified". It is not "proved".
- (b) Nine computed values cannot establish that an exponent is unbounded. That is the content of the argument of C-B4.
- The tabulated values themselves reproduce. For example, at L = 1: log 2 + ⌊2/2⌋ log 1.13 − log 3 = −0.283.
- (F3)

**Result.** **VALID WITH FIXES** (F2, F3, F6).

---

## 5. Claim 5: Theorem C-B5, Corollaries C-B5′ and C-B6

### 5.1 Theorem C-B5

**The chain.**
1. By C-B2, the rings are admissible with D/Δ = 3^L.
2. By C-B1 and C-B4, under (H), log I_1 ≥ c′L² − L log 3 − O(1), which exceeds log C + A·L log 3 for large L.
3. By C-B3(i), this transfers to every τ ∈ (0,1].

**Attack (fine print of `def:ckl`).** Every requirement is met:
- q ≥ 1;
- D ≥ Δ > 0;
- the points are pairwise distinct;
- separation is required only among y_0..y_{q−1};
- |y_i − y_0| ≤ D for 1 ≤ i ≤ q.

**Conclusion.** `prob:ckl` asks whether CKL_sep(τ;A_τ,C_τ) holds for every τ with some A_τ, C_τ. The answer is no; in fact it holds for no τ. **VALID, conditional on (H).**

### 5.2 Corollary C-B5′ (the disc)

- The rescaling by 3^{−(L+1)} is correct. But by similarity invariance, CKL_sep on D̄ is equivalent to CKL_sep on C, since every finite configuration can be scaled into D̄. The same holds for every set with nonempty interior.
- So C-B5′ restates C-B5; it does not strengthen it. **VALID, conditional on (H).** (F8, optional)
- **A genuine strengthening is available for free.** The rescaled rings lie in K_∞ := {0} ∪ ⋃_{k≥0} 3^{−k}𝕋. This set:
  - is compact and has empty interior;
  - is uniformly perfect in the sense of the paper (Beardon–Pommerenke, line 73 of `main.tex`) with constant γ = 1/3. I checked this by hand: for x = 0, use the circle of radius 3^{−k} ∈ (r/3, r]; for x on a circle of radius s, use its own circle when r ≤ 2s and otherwise the largest radius R ≤ r. I also checked it numerically, with no violation;
  - is therefore regular.
- So, under (H), CKL_sep fails on a countable union of circles plus a point, with no interior. This is the cleanest form of C-B6(2).

### 5.3 Corollary C-B6(1) (the route is blocked)

**What is correct.**
- Under (H), `prop:ckl-P` cannot be applied with E = C, with E = D̄, with E = K_∞, or with any E containing similar copies of the rings.
- It can still be applied with E a line or a circle (done in the paper), and possibly with E a finite union of circles or an analytic curve (`prob:2c`, `prob:curve`). The note correctly says these are untouched.

**What needs rewording.**
- "Any sufficient condition for (P) must be strictly weaker than CKL_sep" (lines 27 and 179) is imprecise.
- The accurate statement: a proof of `q:main` for general regular K cannot go through the reductions (R1)–(R2) of [AN] plus a Key Lemma for arbitrary mutually separated planar configurations. It must use more of the Leja property, or a Key Lemma restricted to configurations that τ-Leja sequences can produce, or a restricted geometry. (F7)

**Related consequence, not stated by the target.**
- The paper's remark after `prob:curve` (`main.tex` line 636) asks for a "localization principle, with a bounded cost for each dyadic scale around y_0".
- Such a principle would give I_τ ≤ C^{O(log(D/Δ))} = poly(D/Δ) in the plane, so under (H) it is false in the plane.
- Indeed, ring i alone costs log g(N_i) ≈ 0.45·m_i ≈ i, which is unbounded. From the §3 table, log g(N_11) ≈ 11.3.
- The principle can only hold under geometric restrictions such as a curve or finitely many circles.

**Verdict.** **VALID WITH FIXES.**

### 5.4 Corollary C-B6(2) (G1 is impossible)

D̄ is uniformly perfect and regular, and CKL_sep fails on it. K_∞ shows that it fails even on uniformly perfect sets with empty interior. **VALID, conditional on (H).**

### 5.5 Corollary C-B6(3) and its echoes: what is and is not implied for the disc

**The claim.**
- Line 181: "On D̄, (P) **holds** (Constructor A's Theorem C: τ=1 Leja sequences of D̄ started at an interior point have polynomial Lebesgue constants), while CKL_sep **fails** … So CKL_sep ⟹ (P) but not conversely."
- The same claim appears on line 28 ("In fact (P) holds on D̄ … a clean demonstration that CKL_sep is strictly stronger than what N162 needs") and on line 226 ("(P) … [on] the disc with interior start (Thm C)").

**What the paper proves for D̄.** The paper itself states the result as "an exponent A that depends on the starting point".
- (a) Theorem C covers **τ = 1 only** and x_0 = a with |a| < 1. It gives Λ_n ≤ (1+τ_a^{−1})(2c_a)^{1/τ_a} n^{(1+2κ_a)/τ_a}, where τ_a = (1−|a|)/(1+|a|).
  - The constant and the exponent both tend to ∞ as |a| → 1.
- (b) If x_0 ∈ 𝕋, the sequence lies on 𝕋 and Λ_n ≤ n [Ou].
- (c) For **τ < 1, nothing is known.** This is `prob:disc`, which says "Our method would need a two-dimensional version of CKL_sep here".

**What (P) requires** (NOTE.md §2; `q:main`): for each τ ∈ (0,1], constants A_τ, C_τ such that **every** τ-Leja sequence in K obeys the bound.
- For K = D̄, the case τ < 1 is open.
- For τ = 1, no bound uniform in the starting point is proved.
- So **"(P) holds on D̄" is false as a statement of what is known.**

**The logical form of "strictly stronger".**
- `prop:ckl-P` reads: CKL_sep on E ⇒ (P) for every regular compact K ⊂ E.
- Refuting the converse for E = D̄ needs (P) for every regular compact K ⊂ D̄.
- τ-Leja sequences, Lebesgue constants and regularity are all invariant under similarities. So this is (P) for every regular compact K ⊂ C, i.e. a positive answer to `q:main`, the open problem itself.
- Even for the single set K = D̄ it is open, as above.
- No compact set is known on which (P) holds and CKL_sep fails: on lines and circles both hold.
- **The claimed separation "CKL_sep ⊋ (P)" is therefore not established.** **INVALID as stated.**

**Precise replacement** (all items conditional on (H) where marked):
- (i) *(Under (H).)* CKL_sep(τ;A,C) fails on D̄, on C and on K_∞, for every τ, A, C.
- (ii) *(Unconditional.)* For τ = 1, each individual Leja sequence of D̄ satisfies Λ_n ≤ C(x_0)·n^{A(x_0)}: by Theorem C if |x_0| < 1, and by [Ou] if |x_0| = 1.
  - These proofs never use CKL_sep on D̄. Theorem C(i) puts every point after x_0 on 𝕋, and the rest reduces to Theorem B on 𝕋 by a Poisson-kernel estimate.
  - Hence, under (H), polynomial growth of individual Leja sequences (τ = 1) of D̄ holds although the two-dimensional CKL_sep(1;·) fails. CKL_sep on a set is not necessary for such bounds on that set.
- (iii) *(Not implied.)* None of the following follows:
  - (P) for D̄, in either case: τ < 1 (`prob:disc`) or τ = 1 uniformly in x_0;
  - that CKL_sep is strictly stronger than (P);
  - anything at all about (P) for general uniformly perfect K.
- (iv) *(Under (H).)* The route to `prob:disc` suggested by the paper (a two-dimensional CKL_sep) is closed. A proof for τ-Leja sequences of D̄ with τ < 1 must use the τ-Leja property beyond (R1)–(R2).

(F1)

### 5.6 The rest of §5 and §7

- The caveat paragraph (line 183) is accurate. The rings are an arbitrary separated configuration, not a τ-Leja sequence, and nothing about (P) follows.
- §7's remark that a fixed finite union of circles "supports only O(1) independent scales, so the L² mechanism collapses" is a heuristic. It should be labelled as one (F11).
- §7's statement that `prob:2c` and `prob:curve` are not refuted is correct.

---

## 6. Claim 6: is (H) the paper's hypothesis, used in the same form?

**Statement.**
- The paper's `eq:H` reads: ∃ρ > 1 with P_N((√5−1)/2) ≥ ρ^{z(N)} for all N ≥ 1, where z is the Zeckendorf length with F_1 = 1, F_2 = 2.
- The target's statement (lines 20 and 141) is identical.
- z(N) does not depend on the indexing convention, because the Zeckendorf representation is a set of Fibonacci numbers. Only formulas such as z(F_k − 1) depend on the indexing; that is where the slip of Attack 4.2 came from.

**Use.**
- (H) is used only to get f_α(M) ≥ ρ^{z(M)} for M = N_i − e_i, exactly as in the proof of `prop:unbounded`.
- The same α, the same unshifted products P_N and the same z are used.
- No uniformity in α, no shifted products and no independence or equidistribution across rings is needed. The rotation by the same α on every ring is harmless, because the rings interact only through escapes, which cost ≥ 2 each by geometry.

**Other inputs** (all unconditional):
- classical continued-fraction facts for α (checked in §2);
- the paper's `lem:zeck`, which is proved;
- the block computation of `prop:sudler`, re-done inline;
- elementary geometry.

**No hidden hypothesis.**

**Numerical sanity check** (`H_check.py`, exact phases, N ≤ 10^6).
- min_N log P_N/z(N) = log P_1(α) = 0.6227595, so P_1 = 1.8640648, attained at N = 1.
- The next smallest ratios are at N = 6, 27, 116, 493, 2090, with values 0.6855 to 0.7089.
- This is consistent with the paper's `rem:golden-num` (N ≤ 10^5, double precision) and with Hauke's Theorem 2(ii), min_N P_N = P_1.

**Status of (H).**
- (H) is not proved in the paper. `rem:H` derives it from Hauke's computer-assisted argument with ρ_H ≈ 1.13, which was not re-verified.
- The target correctly flags C-B4 and C-B5 as conditional (the STATUS line and the ledger), except for line 164 (F3).
- The ledger's "(H) holds numerically … for N≤10^5" (line 41) reports the paper's computation. The target's own run (line 203) went to N ≤ 17711 (F9).

**Result.** **VALID.**

---

## 7. Claim C-B7: reproduction of the numerics

- My exact values (§3 table) agree with the target's table (lines 193–201) to every printed digit for L = 1, 3, 5, 7, 9, 10, 11:
  - log I_1 = 0.8586, 3.8410, 11.3850, 22.4211, 37.8841, 46.9327, 57.2844;
  - the q values match.
- The L = 11 dynamic program (q = 166761) took 134 s here.
- The quadratic fit through L ≤ 9 is 0.505L² − 0.416L + 0.727, matching the stated 0.50L² − 0.42L + 0.73.
- log I_1/log(D/Δ) runs from 0.78 to 4.74. log I_1/L² stays between 0.43 and 0.47 for 3 ≤ L ≤ 11 (it is 0.86 at L = 1). Both are as stated.
- The closed form I_1 = (3/2)^{q−1} for (0, 1, −2, 4, …) [AN, Po] is reproduced by my dynamic program to 12 digits (q = 5, 10, 20, 40).
- These are numerical evidence only, as the target says.

**Result.** **VALID WITH FIXES** (F9; the "≤1.6" wording in F10).

---

## 8. Novelty, and how the N162 sheet should describe the result

**Sources checked.**
- **Andrievskii–Nazarov** (arXiv:2111.04607; J. Approx. Theory 275 (2022)).
  - The real Key Lemma assumes separation from y_0 only.
  - The remark that it "fails for complex points" comes without an example and without a mutual-separation variant.
  - Their exponentially growing real example has D/Δ exponential in q, so it is polynomial in D/Δ.
- **Pouchol** (2026 preprint, real line).
  - Improved Key Lemma exponent; Remark 1.1 gives the configuration (−2)^{j−1}, with I_1 = (3/2)^{q−1} = (D/Δ)^{log₂(3/2)}, polynomial in D/Δ.
  - Localised separation estimates on R.
  - He writes that the complex case "requires significantly new ideas".
  - No planar configurations.
- **Białas-Cież–Calvi**, *Pseudo Leja sequences* (Ann. Mat. Pura Appl. 191 (2012)).
  - Pseudo-Leja sequences, interpolation of analytic functions, multivariate product sets, and the structure of disc Leja sequences.
  - No quotient I_τ and no separated configurations.
- **Taylor–Totik** (IMA J. Numer. Anal. 30 (2010)) and Totik.
  - Subexponential growth by potential theory.
  - No Key-Lemma quotient. I consulted the abstracts and the paper's and NOTE.md's summaries, not the full texts.
- **Disc literature** (Calvi–Phung, Chkifa, Irigoyen, Ounaïes): the binary structure of Leja sequences started on 𝕋. No general configurations.
- **arXiv listing searches** (this audit, December 2026), downloaded to /tmp:
  - "Leja", 60 hits; "Leja points/sequences", 40 hits; "Sudler", 15 hits.
  - The only recent Leja–Lebesgue items are Pouchol and arXiv:2610.40177 (October 2026), on multivariate lower grids built from disc Leja sequences and their conformal images. Neither considers a planar Key Lemma.
- **Sudler-product literature** (Erdős–Szekeres, Sudler, Wright, Lubinsky, Mestel–Verschueren, Grepstad–Kaltenböck–Neumüller, Aistleitner–Technau–Zafeiropoulos, Aistleitner–Borda, Hauke, and the 15 abstracts above).
  - All of it concerns a single product P_N(α), possibly shifted or perturbed: order of magnitude, extreme values, metric and Hausdorff-dimension results, subsequences, Ostrowski expansions, quantum invariants, coefficients of (q;q)_m.
  - None of it considers the composition minimum f_α, which appears to originate in the paper's `prop:sudler`, or products spread over several geometric scales.

**Conclusion.**
- `prob:ckl` and CKL_sep are defined only in the in-repo paper and in NOTE.md/`constructor_A.md`. We found no prior negative or positive result on a separated Key Lemma in the plane.
- The concentric-golden-rings configuration and the resulting negative answer to `prob:ckl` (under (H)) are **new as far as we can tell**.
- The ingredients come from the paper (`prop:sudler`, `lem:zeck`, `prop:unbounded`, (H)) or are classical (continued fractions of α).
- The new idea is to restore mutual separation by spreading the Sudler mass over L geometric scales. The price is a factor 3^{−L} from the j = 0 term, i.e. only O(L) in the logarithm, while the escapes cost a factor ≥ 2 each.
  - The ring sizes PF(m_i) are what make each ring's internal composition a composition of F'_m − e, whose Zeckendorf length is ≈ m/2, instead of F'_m, whose Zeckendorf length is 1.
- The target's §8 says essentially this, correctly.

**Earlier repo statements now superseded.**
- `constructor_A.md` §6.4 and §7 ("Evidence for CKL_sep … Evidence against: none found") and NOTE.md C6 ("[numerical] evidence for it") should be marked superseded.
- That lattice search had D ≤ 8 and at most 196 points, far from the ring regime (D/Δ = 3^L, golden rotations on geometrically growing circles).

**Suggested description on the N162 sheet** (`problems/N162-*/problem.tex`). The status stays "partial"; the disc stays half.
- **Top "Our progress" line.** Clarify the disc clause so that it cannot be read as covering τ-Leja points on the disc:
  > "… on every regular compact subset of a circle, and for Leja points (τ = 1) on the disc with any interior starting point (exponent depending on the start) …"
- **The "Discs." paragraph** is accurate as it stands. Do not upgrade it to (P) on the disc.
- **Add after "The obstruction."** (conditional on (H), the same cited computer-assisted Sudler estimate):
  > "**The separated Key Lemma fails as well.** Under the same Sudler-product hypothesis, no bound C(D/Δ)^A holds for I_τ even for mutually separated configurations, for any τ ∈ (0,1]. Take y_0 = 0, then L concentric circles of radii 3, 9, …, 3^L carrying F_{m_i} golden-rotation points each (m_i maximal with 3^iα^{m_i} ≥ 1), then one point of modulus 3^{L+1}. These configurations are mutually 3-separated with D/Δ = 3^L, and log I_1 ≥ c(log(D/Δ))²; numerically log I_1 ≈ 0.47L² for L ≤ 11. This concerns arbitrary separated configurations, not Leja sequences. It shows that polynomial growth for general uniformly perfect K cannot come from the reductions of [AN] plus a planar Key Lemma alone. It does not affect the circle and disc results above, or the cases of two circles and of analytic curves."
- **Replace "Still open:" by:**
  > "polynomial growth for general uniformly perfect K ⊂ C, and for τ-Leja points (τ < 1) on the disc. A Key Lemma for mutually separated points is proved on lines and circles, is false in the whole plane under the Sudler-product hypothesis, and is open on two circles and on analytic curves."

---

## 9. Required fixes (to `constructor_B.md`)

**Mandatory.**
- **F1 (C-B6(3); lines 28, 181, 226).**
  - Delete "(P) holds on D̄", "CKL_sep is strictly stronger than (P)" and "CKL_sep ⟹ (P) but not conversely".
  - Replace them with the precise statement (i)–(iv) of §5.5.
  - On line 226, replace "(P) on circles (Thm A/B) and the disc with interior start (Thm C)" by "polynomial bounds for τ-Leja sequences on subsets of circles (Theorems A, B) and for Leja sequences (τ = 1) of the disc with an interior start (Theorem C, constants depending on the start)".
  - Rename "Constructor A's Theorem C" to "the paper's Theorem C".
- **F2 (line 149; also line 70).**
  - Replace the formula by "z(F'_m − 1) = ⌊m/2⌋ (proof of Proposition `prop:unbounded`; F'_m is the paper's F_m)".
  - Replace the computation on line 150 by "z(F'_m − e) ≥ ⌊m/2⌋ − m/4 − 1 ≥ m/4 − 3/2"; the bound m/4 − 2 then follows.
  - On line 70, attribute only subadditivity to `lem:zeck`.
- **F3 (line 164).**
  - Replace "the **proved** value ρ_H≈1.13" by "the value ρ_H ≈ 1.13 that Remark `rem:H` extracts from Hauke's computer-assisted argument (not re-verified)".
  - Replace "a certified, (H)-conditional proof that the exponent is unbounded" by "an illustration, for L ≤ 9, of the bound of Lemma C-B4 (which proves the unboundedness)".
- **F4 (lines 55–59).**
  - Replace "A switching sequence is equivalent to the non-decreasing target map" by: "A switching sequence n determines its target map t_n(j) = min{n_k : n_k > j}. The maps arising this way are exactly the non-decreasing t with t(j) > j and t(j) = min(t({0,…,q−1}) ∩ (j,q]), and (1) is the minimum over these maps."
  - Optionally add the counterexample y = (0, 10, 1, 10.5), t = (2,3,3), showing that the minimum over all non-decreasing t is smaller.

**Recommended.**
- **F5 (§3, lines 128–130).** Add: "If the block [n_l, n_{l+1}) with n_{l+1} in ring i begins in an earlier ring or at j = 0, its points outside ring i are escapes of their own rings and are charged there. Its ring-i points are the offsets 0, …, b−1, where b is the offset of n_{l+1}, and they contribute P_b (the case a = 0)."
- **F6 (lines 24 and 226).** Either add the O(L²) upper bound of Attack 4.7, citing the boundedness of P_{F_n} at the golden rotation number, or replace "(D/Δ)^{Θ(log(D/Δ))}" by "at least (D/Δ)^{c·log(D/Δ)}".
- **F7 (lines 27 and 179).** Replace "any sufficient condition for (P) must be strictly weaker than CKL_sep" by the precise statement of §5.3. Optionally add that the paper's localization principle (line 636 of `main.tex`) is false in the plane under (H).

**Optional or minor.**
- **F8 (C-B5′).** Say that it is equivalent to C-B5 by similarity invariance. Optionally add failure on the uniformly perfect set K_∞ = {0} ∪ ⋃_{k≥0} 3^{−k}𝕋, which has empty interior (§5.2).
- **F9 (line 41).** Change "(H) holds numerically … for N≤10^5" to "the paper reports (H) numerically for N ≤ 10^5 (double precision, `rem:golden-num`); our run: N ≤ 17711 (50 digits)".
- **F10 (cosmetic).**
  - log 3/log φ = 2.28301 (line 76).
  - `code_B/separation.py` line 48: "≥ 4/alpha = 6.47" is false; use "≥ 4" (observed minimum 5.59).
  - "tight to ≤1.6 in log" (line 135) holds only through L = 9; the gap is 1.72 at L = 10 and 1.84 at L = 11.
  - State m_i ≥ 2 where sin x ≥ (2/π)x is used.
  - Line 226, "the disc, where the number of scales is bounded", should read "Leja sequences (τ = 1) of the disc, all of whose points after x_0 lie on 𝕋".
- **F11 (§7).** Label "the L² mechanism collapses" for finitely many circles as a heuristic.

**Downstream, outside the target and not required of the constructor.** If the result is recorded:
- the paper's paragraph after `prob:ckl` and the localization remark after `prob:curve` should be updated;
- NOTE.md C6 and `constructor_A.md` §6.4/§7 should be marked superseded;
- the N162 sheet should be worded as in §8.

---

## 10. Files used

**Audited.** `targets/leja-complex/constructor_B.md`, commit e0131aab, md5 `0f43b510441ad15bb08b0bd9142a4b83`, 226 lines.

**Repository, read only.**
- `paper/leja-complex/main.tex`:
  - `q:main` and Theorems A, B, C (with the proof of Theorem C and `rem:C`);
  - `eq:Itau`, `eq:Xj`, `def:ckl`;
  - `prop:ckl-P`, `prop:packing`, `prop:ckl-known`, `prop:sudler`, `cor:q3`;
  - `eq:H`, `lem:zeck`, `prop:unbounded`, `rem:H`, `rem:golden-num`;
  - `prob:ckl`, `prob:2c`, `prob:curve` (with the localization remark), `prob:disc`;
  - the definition of uniformly perfect.
- `targets/leja-complex/NOTE.md` (§2, the definition of (P); claim C6), `AUDIT.md`, `constructor_A.md` (§6.4, §7), `blind_statements_B.md` (statement list only). `code_blind_B/` was not opened.
- `problems/N162-lebesgue-constants-of-leja-points-in-the-complex/problem.tex`.
- `targets/leja-complex/code_B/` (`itau.py`, `separation.py`, `analyze.py`): read to check claims, never imported.

**Independent code (new): `targets/leja-complex/code_hostile_B/`.** Single-threaded. Run with `cd targets/leja-complex/code_hostile_B && python3 <script> [args]`.
- `common.py`: exact phases, PF/SF, Zeckendorf length, exact m_i, ring configurations, Sudler tables, f_α and g, the block dynamic program for I_τ, and direct evaluation of R_n.
- `rings_exact.py [Lmax]`: m_i table, structural and brute-force separation, D/Δ, exact log I_1, the dynamic program against brute force (L ≤ 3) and against the 40-digit dynamic program (L ≤ 5).
- `reduction_check.py [Lmax]`: assertions (a)–(f) of §3 on 1926 switching sequences, and the table of exact values against the bound.
- `indexing_and_targetmap.py`: ‖Fα‖ identities, best approximation, z(PF(m)−1), the crude z bound, the B(PF(m)) table, target-map counts and the counterexample.
- `large_L.py L…`: exact log I_1 and the reduction bound for large L. `python3 large_L.py 9 10 11` takes a few minutes; the L = 11 dynamic program alone takes 134 s.
- `H_check.py [Nmax]`: min log P_N/z(N) up to N = 10^6.
- `cb3_check.py`: monotonicity in τ and similarity invariance on 400 random configurations.

**Literature (downloaded or cached in /tmp; nothing third-party was added to the repository).**
- Andrievskii–Nazarov, arXiv:2111.04607 (source).
- Pouchol 2026 preprint (source).
- Hauke (PDF and text; the passage on ρ_H ≈ 1.13 and Theorem 2(ii)).
- Białas-Cież–Calvi, *Pseudo Leja sequences* (full text).
- arXiv listing results for "Leja", "Leja points/sequences" and "Sudler".

---

## Confirmation of version 2

STATUS: 2026-12-20 23:00 PT.
- Checked: `constructor_B.md` at commit 9eee1bda (md5 92caeecc230176fd89818759dbd8aafb, 233 lines; the working copy is identical).
- Diffed against e0131aab (md5 0f43b510441ad15bb08b0bd9142a4b83, the version audited above).
- The commit changes only `constructor_B.md`, in 13 hunks. Every hunk maps to one of F1–F11 or to the new STATUS line.

**Verdict: version 2 CONFIRMED.**
- F1–F4 are applied correctly.
- Every other change is one of F5–F11. No other mathematical statement changed.
- Version 2 introduces two small wording slips, (s1) and (s2) below, each fixable in one line. Neither affects a claim.
- The new unconditional O(L²) upper bound is VALID.

**Mandatory fixes.**
- **F1 applied.**
  - "(P) holds on D̄", "strictly stronger" and "not conversely" are gone from lines 28, 41, 184–188 and 233 (checked by grep).
  - "Constructor A's Theorem C" is now "the paper's Theorem C".
  - C-B6(3) is items (i)–(iv) of §5.5 above, plus the similarity argument that refuting the converse of `prop:ckl-P` on D̄ amounts to a positive answer to `q:main`.
  - §9 states Theorem C for τ = 1, with constants depending on the start.
- **F2 applied.**
  - Line 150 credits z(F'_m−1) = ⌊m/2⌋ to the proof of `prop:unbounded`.
  - Line 151 uses ⌊m/2⌋ − m/4 − 1 ≥ m/4 − 3/2.
  - Line 71 credits only subadditivity to `lem:zeck`.
- **F3 applied** (line 167).
  - ρ_H ≈ 1.13 is now described as extracted by `rem:H` from a computer-assisted argument, not re-verified.
  - The table is now "an illustration, for L ≤ 9, of the bound of Lemma C-B4", no longer a certified proof.
- **F4 applied** (lines 56–60). T_q is characterised correctly (t(j) > j, non-decreasing, and t(j) = t(j+1) unless t(j) = j+1), and (1) is a minimum over T_q.

**Recommended and optional fixes.** All are applied except one item of F10.
- F5: straddling blocks (line 131).
- F6: both options. Line 25 now says "at least", and a matching upper bound is added (Remark, line 165).
- F7: lines 28 and 182, including the remark that the localization principle is false in the plane under (H).
- F8: C-B5′ with K_∞. I re-checked uniform perfectness with γ = 1/3.
- F9: ledger and §6.
- F10:
  - Applied: 2.28301, m_i ≥ 2, the gap sequence 0.64 → 1.84, and the §9 wording.
  - **Not applied:** the false printed claim "≥ 4/alpha = 6.47" in `code_B/separation.py` (line 48). The commit does not touch `code_B/`. This is cosmetic.
- F11: §7 heuristic label.

**Two slips new in version 2 (one-line fixes, recommended).**
- (s1) Line 182, C-B6(1), misdescribes the reductions. It says "(R1) … via the equilibrium/Green estimates, (R2) the reduction of I_1 to a Key Lemma …".
  - In `NOTE.md` and main.tex, (R1) is the algebraic bound |L_{k,n}(x)| ≤ I_τ(x_k,…,x_{n−1},x) of `lem:R1`, with no Green function.
  - (R2) is the separation |x_i − x_j| ≥ τδe^{−nG(δ)} of `lem:R2`.
  - Replace the two glosses by these statements. The conclusion of C-B6(1) is unaffected.
- (s2) Line 60 says that minimising (1) over all non-decreasing t "gives a strictly smaller quantity (e.g. q=3, t=(2,3,3)∉T_q)".
  - It should say "can give", and it should name a configuration.
  - For y = (0, 10, 1, 10.5), t = (2,3,3) gives 4.75/105, against min over T_q = 47.5/105 = I_1.

**The O(L²) upper bound (Remark, lines 165–166): VALID.**
- The strategy is a legal switching sequence. In ring i, the switching points sit at offsets 0 = o_0 < … < o_z = N_i − 1, whose gaps are the Zeckendorf parts of N_i − 1. These parts are Fibonacci numbers, and there are z(F'_{m_i} − 1) = ⌊m_i/2⌋ of them.
- After the radius 3^i is divided out, a block of length ℓ contributes the Sudler product P_ℓ(α), because the golden points are translation-invariant along the ring.
- P_{F_n}(α) converges to 2.407… [Verschueren–Mestel, *Growth of the Sudler product of sines at the golden rotation number*, J. Math. Anal. Appl. 433 (2016) 200–226, arXiv:1411.2252, Theorem 3.1]. So C_0 := sup_k P_{F'_k}(α) < ∞. Numerically, C_0 = P_2(α) = 2.5183 and the limit is 2.40711.
- The last point of ring i escapes to the first point of ring i+1 (or to y_q) at a factor ≤ (3^{i+1} + 3^i)/3^i = 4. The j = 0 factor is ≤ 1.
- Hence log I_1 ≤ Σ_{i≤L} (⌊m_i/2⌋ log C_0 + log 4) = O(L²), unconditionally. Together with Lemma C-B4, log I_1 = Θ(L²) under (H).
- Numerics: `code_hostile_B/v2_upper_bound_check.py`, output in `.txt`, runs in under 1 s.
  - For L ≤ 8: exact log I_1 ≤ log R(strategy) ≤ bound. At L = 8 these are 29.71 ≤ 33.52 ≤ 45.26.
  - z(N_i − 1) = ⌊m_i/2⌋ holds in every ring.
  - The exact values agree with the table of version 2.
- Cosmetic: the citation should get a reference entry with the authors in the published order (Verschueren, Mestel), as above.
