# Blind reconstruction E — `packing-cantor-sums`, fixed-pair claims E1–E4

- Role: blind reconstructor E. **Level 2**: the coordinator supplied the statements of E1–E4 (copied below), not their proofs.
- Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only (lines 1–104); the source paragraph in `data/src/P058/main.tex` (lines 1110–1118).
- Not opened: `constructor_A.md`, `constructor_B.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, any `code_*`
  folder other than `code_blindE/`, PROGRESS/STATE/REPORT, problems.yaml entries for N191, `NOTE.md` §4 onward.
- So no comparison with the written proofs was made here (blindness instruction); the coordinator can compare.
- Date: 2026-12-08.

## Verdict summary

| Claim | Verdict | What had to change |
|---|---|---|
| E1 | **VALID** | The support statement for Γ must be read for λ ≥ 0. It is false for some λ < 0 when ρ ≥ 1−2a (explicit example in §1.4); only λ > 0 is ever used. A sharper remainder bound holds: R(r) < 3/(2(1−2b)) + 1/(2(1−2a)(1−2b)), valid for every r > 0. |
| E2 | **VALID** | Nothing. Sharper: λ^{d_b} g(λ,ρ) ≥ 4^{−s} > 1/4 and g(λ,ρ) > 1/9, using only 0 < ρ ≤ 1/4. The bounds ρ ≤ 4a and ρ ≤ b are not needed. |
| E3 | **VALID** | Nothing. Sharper: E(r) ≥ N(r)/32. The condition a^j ≥ 2r in N(r) is redundant, since r/a^j ≤ ρ_* ≤ 1/4. |
| E4 | **VALID** | Nothing. The proof uses only E3, density of an irrational rotation orbit, and one q with ‖qα‖ ≤ (c/2M)·a^{L+Mq}. |

## Setting (as given)

0 < a, b < 1/2, d_a = log 2/log(1/a), s = d_a + d_b < 1. Hence a^{d_a} = b^{d_b} = 1/2, so

    2^{-j} = (a^j)^{d_a},   2^{-k} = (b^k)^{d_b}.                                           (0.1)

μ_a is the law of (1−a)Σ_{j≥0} ω_j a^j with fair bits. ν = μ_a ∗ μ_b, C_ν(r) = (ν×ν){|x−y| ≤ r}, E(r) = r^{−s}C_ν(r).
A = (1−a)Σ ε_j a^j and B = (1−b)Σ ε'_j b^j, with ε, ε' i.i.d., P(±1) = 1/4, P(0) = 1/2. A_1, B_1 are independent copies of A, B.
X̃ = (1−a) + aA_1 ∈ [1−2a, 1], Ỹ = (1−b) − bB_1 ∈ [1−2b, 1], Γ(λ,ρ) = P(|X̃ − λỸ| ≤ ρ), g = ρ^{−s}Γ.
λ_{jk} = b^k/a^j, λ_* = (1−a)/(1−b), ρ_* = min(4a, b, 1/4), α = log(1/a)/log(1/b), ℓ_a = log(1/a), ℓ_b = log(1/b).

---

## 0. Elementary facts used throughout

**F1 (difference variables).** Let X, X' ~ μ_a and Y, Y' ~ μ_b be independent. Then x = X+Y and y = X'+Y' are independent
with law ν, and x − y = (X−X') + (Y−Y'). Here X − X' = (1−a)Σ_j (ω_j − ω'_j) a^j. The ε_j := ω_j − ω'_j are i.i.d. with
P(ε_j = 1) = P(ω_j=1, ω'_j=0) = 1/4, P(ε_j = −1) = 1/4 and P(ε_j = 0) = 1/2. So C_ν(r) = P(|A+B| ≤ r) with A ⊥ B.
Since ε ↦ −ε preserves the law of the digit sequence, **A and B are symmetric**. Also |A| ≤ (1−a)Σ a^j = 1 and |B| ≤ 1, so
X̃ ∈ [1−2a, 1] and Ỹ ∈ [1−2b, 1]; in particular X̃, Ỹ > 0.

**F2 (small balls).** For every integer m ≥ 0, P(|A| ≤ a^m) ≥ 2^{−m}. On the event {ε_0 = … = ε_{m−1} = 0}, which has
probability 2^{−m}, we have |A| ≤ (1−a)Σ_{i≥m} a^i = a^m. The same holds for B with b.

**F3 (geometric tails).** Let 0 < c < 1, d = log 2/log(1/c), t > 0, and let S be either {j ≥ 0 : c^j ≤ t} or
{j ≥ 0 : c^j < t}. Then Σ_{j∈S} 2^{−j} ≤ 2t^d.
*Proof.* S is nonempty (c^j → 0) and upward closed, so S = {j ≥ j_0} with j_0 = min S. Then
Σ_{j∈S} 2^{−j} = 2^{1−j_0} = 2(c^{j_0})^d ≤ 2t^d, because c^{j_0} ≤ t (j_0 ∈ S) and d > 0. No case distinction on t is needed. ∎

**F4 (location of λ_*).** Since 1−a and 1−b lie in (1/2, 1), λ_* ∈ (1/2, 2). If 0 < ρ ≤ 1/4 then ρ/(2(1−b)) < ρ ≤ 1/4,
because 2(1−b) > 1. Hence |λ − λ_*| ≤ ρ/(2(1−b)) implies λ ∈ (1/4, 9/4).

**F5 (first non-zero digit).** Let J := min{j ≥ 0 : ε_j ≠ 0}, with J = ∞ if there is none; P(J = ∞) = lim_m 2^{−m} = 0, and
P(J = j) = 2^{−j}·(1/2) = 2^{−j−1}. Conditionally on {J = j}, A has the law of a^j σ X̃, where σ is a fair sign independent
of X̃ = (1−a) + aA_1.

*Proof.* On {J = j} we have A = (1−a)ε_j a^j + a^{j+1}A^{(j)}, where A^{(j)} := (1−a)Σ_{t≥0} ε_{j+1+t} a^t.
A^{(j)} is a function of (ε_i)_{i>j}. So it is independent of (ε_0,…,ε_j), hence of the event {J = j} and of ε_j, and it has
the law of A. Conditionally on {J = j}, ε_j is uniform on {±1}. On {J = j},
A = a^j ε_j [(1−a) + a ε_j A^{(j)}]. For bounded measurable f, by symmetry of A,
E[f(ε_j, ε_j A^{(j)}) | J = j] = ½E f(1, A) + ½E f(−1, −A) = ½E f(1, A) + ½E f(−1, A).
So conditionally on {J = j}, (ε_j, ε_jA^{(j)}) has the law of (σ, A_1) with σ ⊥ A_1, and A has the law of a^jσX̃. ∎

The same argument applies to B. Let K := min{k : ε'_k ≠ 0}; then P(K = k) = 2^{−k−1}. Conditionally on {K = k}, B has
the law of b^kσ'Ỹ⁺ with Ỹ⁺ = (1−b) + bB_1. By symmetry of B_1, Ỹ⁺ has the same law as Ỹ = (1−b) − bB_1.
The A-digits and B-digits are independent families. Therefore, conditionally on {J = j, K = k}, A and B are independent
with these laws. This gives the **master formula** (σ, σ', X̃, Ỹ independent, σ and σ' fair signs):

    C_ν(r) = Σ_{j,k≥0} 2^{-j-k-2} P(|a^jσX̃ + b^kσ'Ỹ| ≤ r).                                   (0.2)

Condition on the four equally likely values of (σ, σ'). Since X̃, Ỹ > 0:
σσ' = −1 gives |a^jX̃ − b^kỸ|, and σσ' = +1 gives a^jX̃ + b^kỸ. Moreover
P(|a^jX̃ − b^kỸ| ≤ r) = P(|X̃ − λ_{jk}Ỹ| ≤ r/a^j) = Γ(λ_{jk}, r/a^j). Hence

    C_ν(r) = (1/8) Σ_{j,k≥0} 2^{-j-k} [ Γ(λ_{jk}, r/a^j) + P(a^jX̃ + b^kỸ ≤ r) ].             (0.3)

---

## 1. E1 (exact decomposition) — VALID

**Statement.** For r ∈ (0, 1/2]:
E(r) = R(r) + (1/8) Σ_{j≥0: a^j≥2r} Σ_{k≥0} λ_{jk}^{d_b} g(λ_{jk}, r/a^j),
with 0 ≤ R(r) ≤ 2/((1−2a)(1−2b)) + 3/(1−2b). All terms are ≥ 0, and Γ(λ,ρ) = 0 unless
λ ∈ [1−2a−ρ, (1+ρ)/(1−2b)] (for λ ≥ 0; see 1.4).

### 1.1 The identity
Multiply (0.3) by r^{−s}. Write ρ_j := r/a^j. By (0.1),

    r^{-s} 2^{-j-k} Γ(λ_{jk}, ρ_j) = r^{-s} a^{j d_a} b^{k d_b} ρ_j^{s} g(λ_{jk}, ρ_j)
                                   = a^{j d_a - j s} b^{k d_b} g(λ_{jk}, ρ_j)
                                   = (b^k/a^j)^{d_b} g(λ_{jk}, ρ_j) = λ_{jk}^{d_b} g(λ_{jk}, ρ_j).

Therefore E(r) = (1/8)Σ_{j: a^j ≥ 2r} Σ_k λ_{jk}^{d_b} g(λ_{jk}, ρ_j) + R(r), where R := T_1 + T_2 with

    T_1(r) := (1/8) Σ_{j: a^j < 2r} Σ_k λ_{jk}^{d_b} g(λ_{jk}, ρ_j) = (1/8) r^{-s} Σ_{j: a^j<2r} Σ_k 2^{-j-k} Γ(λ_{jk}, ρ_j),
    T_2(r) := (1/8) r^{-s} Σ_{j,k≥0} 2^{-j-k} P(a^jX̃ + b^kỸ ≤ r).

Every term in these series is ≥ 0, since λ_{jk} > 0 and Γ, P ≥ 0. The grand total is E(r) ≤ r^{−s} < ∞. So splitting and
regrouping the double series is legitimate (Tonelli for counting measure), every partial sum is finite, and **R(r) ≥ 0**.

### 1.2 Support of Γ (λ ≥ 0)
Let λ ≥ 0 and ρ > 0, and suppose |X̃ − λỸ| ≤ ρ at some sample point. Since Ỹ ≤ 1 and λ ≥ 0,
λ ≥ λỸ ≥ X̃ − ρ ≥ 1−2a−ρ. Since Ỹ ≥ 1−2b, (1−2b)λ ≤ λỸ ≤ X̃ + ρ ≤ 1+ρ.
Hence **Γ(λ,ρ) = 0 for λ ≥ 0 outside [1−2a−ρ, (1+ρ)/(1−2b)]**.

### 1.3 The remainder bound
*T_2.* Both summands of a^jX̃ + b^kỸ are ≥ 0, with X̃ ≥ 1−2a and Ỹ ≥ 1−2b. So P(a^jX̃ + b^kỸ ≤ r) = 0 unless
a^j ≤ r/(1−2a) and b^k ≤ r/(1−2b). Using P ≤ 1 and F3,

    T_2 ≤ (1/8) r^{-s} (Σ_{j: a^j ≤ r/(1−2a)} 2^{-j}) (Σ_{k: b^k ≤ r/(1−2b)} 2^{-k})
        ≤ (1/8) r^{-s} · 2 (r/(1−2a))^{d_a} · 2 (r/(1−2b))^{d_b}
        = ½ (1−2a)^{-d_a} (1−2b)^{-d_b} ≤ 1/(2(1−2a)(1−2b)),

since 0 < 1−2a, 1−2b < 1 and 0 < d_a, d_b < 1.

*T_1.* Take j with a^j < 2r and any k. If Γ(λ_{jk}, ρ_j) > 0, then 1.2 (λ_{jk} > 0) gives
b^k/a^j ≤ (1 + r/a^j)/(1−2b), i.e. b^k ≤ (a^j + r)/(1−2b) < 3r/(1−2b). Using Γ ≤ 1 and F3,

    T_1 ≤ (1/8) r^{-s} (Σ_{j: a^j < 2r} 2^{-j}) (Σ_{k: b^k < 3r/(1−2b)} 2^{-k})
        ≤ (1/8) r^{-s} · 2 (2r)^{d_a} · 2 (3r/(1−2b))^{d_b}
        = ½ · 2^{d_a} 3^{d_b} (1−2b)^{-d_b} < 3/(2(1−2b)),

because 2^{d_a}3^{d_b} ≤ 3^s < 3 and (1−2b)^{−d_b} ≤ (1−2b)^{−1}.

Hence, **for every r > 0**,
0 ≤ R(r) < 3/(2(1−2b)) + 1/(2(1−2a)(1−2b)) ≤ 3/(1−2b) + 2/((1−2a)(1−2b)).
This is the stated bound with room to spare. The hypothesis r ≤ 1/2 is not needed for E1. ∎

### 1.4 Remark: the support statement needs λ ≥ 0
For λ < 0 and ρ < 1−2a the statement is true: X̃ − λỸ ≥ X̃ ≥ 1−2a > ρ, so Γ = 0. For λ < 0 and ρ ≥ 1−2a it can fail.
Take a = b = 1/5 (s = 2 log 2/log 5 ≈ 0.861 < 1), λ = −3/2 and ρ = 2. Then 1−2a−ρ = −1.4 > λ, so λ lies outside the interval.
But on the event {first two digits of A_1 equal −1, first two digits of B_1 equal +1}, which has probability 4^{−4},
we get A_1 ≤ −0.8(1 + 0.2) + 0.2^2 = −0.92 and B_1 ≥ 0.92. So X̃ ≤ 0.616 and Ỹ ≤ 0.616, hence
X̃ − λỸ = X̃ + 1.5Ỹ ≤ 1.54 ≤ ρ. Thus Γ(−3/2, 2) ≥ 1/256 > 0.
This does not matter anywhere: E1–E4 only evaluate Γ at λ_{jk} > 0, at λ near λ_* > 0, or integrate over λ > 0.

---

## 2. E2 (corner spike) — VALID

**Statement.** If ρ ≤ ρ_* and |λ − λ_*| ≤ ρ/(2(1−b)), then g(λ,ρ) ≥ 1/36. Also ∫_0^∞ Γ(λ,ρ) dλ ≤ 2ρ/(1−2b).
(ρ > 0 is implicit.)

**Proof.** We only use 0 < ρ ≤ 1/4, which follows from ρ ≤ ρ_*. By F4, λ ∈ (1/4, 9/4). Since (1−a) − λ(1−b) = (1−b)(λ_* − λ),

    X̃ − λỸ = (1−b)(λ_* − λ) + aA_1 + λbB_1,        |(1−b)(λ_* − λ)| ≤ ρ/2.                   (2.1)

Let m := min{m ≥ 0 : a^{m+1} ≤ ρ/4} and n := min{n ≥ 0 : λb^{n+1} ≤ ρ/4}; both exist because a, b < 1.
Let F be the event that the first m digits of A_1 and the first n digits of B_1 all vanish. By independence
P(F) = 2^{−m}·2^{−n}. On F, F2 gives |A_1| ≤ a^m and |B_1| ≤ b^n, so by (2.1)

    |X̃ − λỸ| ≤ ρ/2 + a^{m+1} + λ b^{n+1} ≤ ρ/2 + ρ/4 + ρ/4 = ρ.

Hence Γ(λ,ρ) ≥ 2^{−m−n}. Lower bounds on the two factors:
- If m ≥ 1, minimality gives a^m > ρ/4, so 2^{−m} = (a^m)^{d_a} > (ρ/4)^{d_a}. If m = 0, then 2^{−m} = 1 ≥ (ρ/4)^{d_a},
  since ρ/4 < 1.
- If n ≥ 1, minimality gives λb^n > ρ/4, so 2^{−n} = (b^n)^{d_b} > (ρ/(4λ))^{d_b}. If n = 0, then 2^{−n} = 1 ≥ (ρ/(4λ))^{d_b},
  since 4λ > 1 ≥ ρ.

Therefore

    Γ(λ,ρ) ≥ (ρ/4)^{d_a} (ρ/(4λ))^{d_b} = 4^{-s} λ^{-d_b} ρ^s,   i.e.   λ^{d_b} g(λ,ρ) ≥ 4^{-s} > 1/4.     (2.2)

Since λ < 9/4 and 0 < d_b < 1, λ^{−d_b} ≥ min(1, λ^{−1}) > 4/9. So **g(λ,ρ) > (1/4)(4/9) = 1/9 ≥ 1/36.**

*Integral.* (λ, ω) ↦ 1{|X̃ − λỸ| ≤ ρ} is jointly Borel. By Tonelli,

    ∫_0^∞ Γ(λ,ρ) dλ = E[ Leb{λ ≥ 0 : |λ − X̃/Ỹ| ≤ ρ/Ỹ} ] ≤ E[2ρ/Ỹ] ≤ 2ρ/(1−2b). ∎

*Remark.* The bounds ρ ≤ 4a and ρ ≤ b in ρ_* only guarantee m ≥ 1 and n ≥ 1, i.e. that the "minimality" branch is the one
taken. The argument above does not need that.

---

## 3. E3 (shrinking-target lower bound) — VALID

**Statement.** For r ≤ 1/2, E(r) ≥ N(r)/1152, where
N(r) = #{j ≥ 0 : a^j ≥ 2r, r/a^j ≤ ρ_*, ∃k ≥ 0 with |λ_{jk} − λ_*| ≤ r/(2(1−b)a^j)}.

**Proof.** Let 0 < r ≤ 1/2 and let 𝒥 be the set counted by N(r). It is finite, since a^j ≥ 2r holds for only finitely many j.
For each j ∈ 𝒥 pick k_j ≥ 0 with |λ_{jk_j} − λ_*| ≤ ρ_j/(2(1−b)), where ρ_j := r/a^j ≤ ρ_*. These are exactly the hypotheses
of E2 with (λ, ρ) = (λ_{jk_j}, ρ_j). So (2.2) gives λ_{jk_j}^{d_b} g(λ_{jk_j}, ρ_j) > 1/4.

By E1, R(r) ≥ 0 and all terms of the main double sum are ≥ 0. Each pair (j, k_j), j ∈ 𝒥, is a term of that sum (a^j ≥ 2r),
and distinct j give distinct terms. Hence

    E(r) ≥ (1/8) Σ_{j∈𝒥} λ_{jk_j}^{d_b} g(λ_{jk_j}, ρ_j) ≥ N(r)/32 ≥ N(r)/1152.

With only the stated constants the same chain gives exactly 1/1152: g ≥ 1/36 by E2, and λ_{jk_j}^{d_b} ≥ (1/4)^{d_b} ≥ 1/4
because λ_{jk_j} > 1/4 (F4). That is 1/(8·4·36) = 1/1152. ∎

*Remark.* r/a^j ≤ ρ_* ≤ 1/4 already forces a^j ≥ 4r, so the condition a^j ≥ 2r in N(r) is redundant.

---

## 4. E4 (very Liouville ratios) — VALID

**Statement.** Assume α is irrational and limsup_{q→∞} q^{−1} log(1/‖qα‖) = ∞. Then sup_n E(a^n) = ∞.

**Constants.** L := min{ℓ ≥ 0 : a^ℓ ≤ ρ_*}; L ≥ 1 because ρ_* ≤ 1/4 < 1 = a^0. Further c := 1/(8ℓ_b),
x_* := log λ_*/ℓ_b, and j_0 := ⌈(|x_*| + 2)/α⌉ ≥ 1 (α > 0).

**Step 1 (from the rotation to the ratios).** Let j ≥ 0, k and n be integers with n − j ≥ L and |jα − k − x_*| ≤ c a^{n−j}.
Then |λ_{jk} − λ_*| ≤ a^{n−j}/(2(1−b)).

*Proof.* log λ_{jk} = k log b − j log a = jℓ_a − kℓ_b. So Δ := log λ_{jk} − log λ_* = ℓ_b(jα − k − x_*), and
|Δ| ≤ ℓ_b c a^{n−j} = a^{n−j}/8 ≤ 1/32, using a^{n−j} ≤ a^L ≤ ρ_* ≤ 1/4. By the mean value theorem
|e^Δ − 1| ≤ |Δ|e^{|Δ|}. With λ_* < 2 (F4):
|λ_{jk} − λ_*| = λ_*|e^Δ − 1| < 2·e^{1/32}·a^{n−j}/8 < 0.26·a^{n−j} < a^{n−j}/2 < a^{n−j}/(2(1−b)). ∎

**Step 2 (a good denominator q).** Fix an integer M ≥ 1. The hypothesis says: for every T and Q there is q ≥ Q with
log(1/‖qα‖) ≥ Tq. Take T := Mℓ_a + 1, and Q so large that e^{−Q} ≤ c a^L/(2M). Then

    ‖qα‖ ≤ e^{-Tq} = a^{Mq} e^{-q} ≤ (c/(2M)) a^{L+Mq}.                                        (4.1)

Let p be an integer nearest to qα and η := qα − p. Then |η| = ‖qα‖ > 0 (α is irrational), and p ≥ 0 (qα > 0).

**Step 3 (a good starting index, on the progression j_0 + tq).** Let τ := (c/2) a^{L+(M−1)q}. By (4.1), |η| ≤ τ.
Since (j_0 + tq)α = j_0α + tp + tη, consider the reals y_t := j_0α + tη, t = 0, 1, …, ⌈1/|η|⌉. They form an arithmetic
progression with step |η| that spans an interval of length ≥ 1. So that interval contains x_* + m for some m ∈ ℤ, and some
t satisfies |y_t − x_* − m| ≤ |η|/2. Put j_b := j_0 + tq and k_b := tp + m. Then j_bα − k_b − x_* = y_t − x_* − m, hence

    |j_bα − k_b − x_*| ≤ |η|/2 ≤ τ.

Moreover j_b ≥ j_0 ≥ 1, so j_bα ≥ |x_*| + 2. Hence k_b ≥ j_bα − x_* − τ ≥ 2 − τ > 0, i.e. **k_b ≥ 1**.
(Kronecker density of {jα mod 1 : j ≥ j_0} would serve equally well here.)

**Step 4 (M good indices at one scale).** Let n := j_b + (M−1)q + L and r := a^n. Since n ≥ L ≥ 1, r ≤ a < 1/2.
For i = 0, …, M−1 let j_i := j_b + iq and k_i := k_b + ip ≥ k_b ≥ 1. Then
j_iα − k_i − x_* = (j_bα − k_b − x_*) + i(qα − p) = (j_bα − k_b − x_*) + iη. By Step 3 and (4.1),

    |j_iα − k_i − x_*| ≤ τ + (M−1)|η| ≤ (c/2)a^{L+(M−1)q} + (c/2)a^{L+Mq} ≤ c a^{L+(M−1)q} ≤ c a^{n−j_i},

because n − j_i = L + (M−1−i)q ≤ L + (M−1)q and a < 1. Also n − j_i ≥ L. Therefore:
- r/a^{j_i} = a^{n−j_i} ≤ a^L ≤ ρ_*;
- a^{j_i} = r·a^{−(n−j_i)} ≥ r/ρ_* ≥ 4r ≥ 2r;
- by Step 1, |λ_{j_ik_i} − λ_*| ≤ a^{n−j_i}/(2(1−b)) = r/(2(1−b)a^{j_i}), with k_i ≥ 0.

The j_i are pairwise distinct (q ≥ 1). So N(a^n) ≥ M, and E3 gives E(a^n) ≥ M/1152.

M is arbitrary, so **sup_n E(a^n) = ∞**. Each fixed n has E(a^n) ≤ a^{−ns} < ∞, so in fact limsup_{n→∞} E(a^n) = ∞. ∎

**Where the hypothesis enters.** Only in (4.1). Keeping M points j_b, j_b+q, …, j_b+(M−1)q inside their targets at one scale
r = a^n requires the drift (M−1)‖qα‖ to stay below the smallest tolerance, which is ≍ a^{(M−1)q}. So one needs
q^{−1}log(1/‖qα‖) ≳ Mℓ_a. Quantitative by-product (my remark, not one of the claims): if
limsup_q q^{−1}log(1/‖qα‖) = κ ∈ (0, ∞], replace T by any κ' ∈ (Mℓ_a, κ). The same proof then gives sup_n E(a^n) ≥ M/32
for every integer M < κ/ℓ_a.

---

## 5. Numerics (evidence only; code and outputs in `code_blindE/`)

1. **Exact check of the master formula (0.2)–(0.3)** (`check_E1_exact_truncated.py`, `out_exact_truncated.txt`).
   Truncate the digit sequences at depth D. The same first-non-zero-digit decomposition then holds exactly, with X̃, Ỹ
   truncated at depth D−j−1 and D−k−1, plus the atoms J = ∞ and K = ∞. Both sides were computed by exact enumeration
   (D = 9) for (a,b) ∈ {(0.3,0.1), (0.25,0.2), (0.2,0.15), (0.4,0.05), (0.45,0.35)} and r ∈ {0.3, 0.03, 0.003, 0.0007}.
   They agree to machine precision (difference 0) in 19 of 20 cases. The 20th case (a = 0.3, b = 0.1, r = 0.3) differs
   by 2.7·10^{−7}; this is a boundary tie (an atom exactly at distance r), since r = 0.3 ± 10^{−12} gives difference 0.
2. **Monte Carlo check of E1 for the untruncated laws** (`check_E1_E2_E3.py`, `out_*.txt`; product-sample estimators,
   2·10^6 × 2·10^5 samples). C_ν(r) computed directly and via (0.3) agree within 0.65% for 6 parameter pairs and
   r ∈ [0.003, 0.3]. With 10× the samples and 3 seeds (`check_E1_bigsample.py`) the gap is 0.03–0.4%, consistent with
   noise. The remainder R(r) was observed in [0.45, 0.94], against my bound 2.66–4.44 and the stated bound 6.9–14.4.
3. **E2.** On a grid ρ ∈ {ρ_*, ρ_*/3, …, ρ_*/100} × five λ across the window, the minimum of g is 2.50–4.29, against the
   claim 1/36 and my bound 1/9. The minimum of λ^{d_b}g is ≥ 2.45, against 4^{−s} ≤ 0.44. The integral bound holds with
   room (e.g. 0.357 ≤ 0.429).
4. **E3.** Resonant pairs a = b ∈ {0.1, 0.2} (λ_{jj} = λ_* = 1): N(a^n) grows to 7 by n = 8, and E(a^n) grows from 1.25
   to 21.3, far above N/32. Pair (0.3, 0.06756), where λ_{21} = λ_* exactly: N = 1 for n ≥ 5 and E ≈ 1.4–1.5 ≥ 1/32.
5. **E4 construction trace** (`check_E4_construction.py`, `out_E4.txt`; 60-digit arithmetic). Take a = 0.2,
   α = 1 + √2·10^{−6}, b = a^{1/α}, M = 3, q = 1. Then (4.1) holds, and Step 3 gives j_b = 707107, k_b = 707108 with
   |error| = 4.4·10^{−8} ≤ τ = 3.1·10^{−4}. Step 4 gives n = 707110, and all three indices j_b, j_b+1, j_b+2 satisfy the
   N(a^n) conditions; N(a^n) = 6 ≥ 3 (counting n−j ≤ L+40).

None of this is proof; the proofs are §§0–4.

## 6. Summary of changes relative to the statements as given

- **E1:** read the support statement "Γ(λ,ρ) = 0 unless λ ∈ [1−2a−ρ, (1+ρ)/(1−2b)]" for λ ≥ 0. For λ < 0 it is true when
  ρ < 1−2a and can fail when ρ ≥ 1−2a (§1.4). Not used anywhere. The remainder bound holds in the sharper form
  R(r) < 3/(2(1−2b)) + 1/(2(1−2a)(1−2b)), for every r > 0.
- **E2:** as stated. Sharper: λ^{d_b}g(λ,ρ) ≥ 4^{−s}, g > 1/9; only ρ ≤ 1/4 is needed.
- **E3:** as stated. Sharper constant 1/32; the condition a^j ≥ 2r is implied by r/a^j ≤ ρ_*.
- **E4:** as stated. The proof needs α irrational only to have ‖qα‖ > 0, so that the progression in Step 3 has a nonzero
  step.

**Final verdicts (level 2): E1 VALID, E2 VALID, E3 VALID, E4 VALID.**
