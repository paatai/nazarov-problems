# Blind reconstruction C — packing-cantor-sums (N191, badly approximable ratios)

**Mode.** Blind reconstruction, level 1 (statements only). Written 2026-12-20 (Pacific).

**Sources used.**
- `targets/packing-cantor-sums/blind_statements_C.md` (the brief).
- The N191 sheet `problems/N191-packing-measure-of-c-a-c-b-in-the-subcritical-ca/problem.tex`.
- `paper/packing-cantor-sums/main.tex`, only these parts: the preamble (macros, lines 1–49); §2.1–§2.3 (lines 153–200:
  notation, difference variables with facts (F1)–(F3), definition of packing measure); lines 269–434, which are §4 from
  Lemma 4.1 to Lemma 4.4 and §5 in full (Theorem 5.1 with its proof, Lemmas 5.3–5.5, §5.4, Remarks 5.7–5.8). All results
  there are used as proved.
  Numbering: theorems share the equation counter. So the brief's "Lemmas 4.1–4.2" are `lem:criterion` = Lemma 4.1 and
  `lem:tight` = Lemma 4.4; `lem:transv`, `lem:interval` and `lem:count` are Lemmas 5.3, 5.4 and 5.5. I cite them by label.
- Published literature, downloaded to /tmp only (§8).

**Files not opened.** `constructor_A.md`, `constructor_B.md`, `constructor_C.md`, `code_A/`, `code_B/`, `code_C/`, every audit
file, every blind file other than `blind_statements_C.md`, `AUDIT.md` and `NOTE.md` in `targets/packing-cantor-sums/`. No other
part of `main.tex` was read: lines 50–152 (§1), 201–268 and 435 onward (§6 on) were not opened.

**Code.** `code_blind_C/dim_E3_lower_bound.py` uses exact rational arithmetic to certify dim_H E₃ ≥ 3/5 (Lemma G).

## Verdicts

| Claim | Verdict | Where, and what it rests on |
|---|---|---|
| R1 | VALID | §2. Lemmas A–D. (L) enters only through the box-counting bound N(supp π, ρ) ≲ ρ^{−β}. |
| R2(a) | VALID | §5. R1 applied to images of H^{δ_K} under α ↦ a^{1/α}. The case a = 1/8, K = 3 needs δ₃ > 0.5971; Lemma G proves δ₃ ≥ 3/5. |
| R2(b) | VALID | §6. R2(a) for large K, Jarník's dim_H Bad = 1, and the bi-Lipschitz map α ↦ a^{1/α}. |
| R3 | VALID WITH FIXES | §7. Needs the hypothesis (H): E_K ∩ (0, δ_K/d_a − 1) ≠ ∅. (H) holds for a = 1/8, K = 3, and for every a once K is large. Without (H) the claim can fail: for a = 49/100, K = 2, every α ∈ E₂ gives s > 1, so P^s ≡ 0. |
| R4 | VALID | §3. Single-scale estimate (Proposition Q). |

No claim is NOT RECONSTRUCTED.

---

## 0. Setting, notation, inputs

**Standing setting (S).**
- 0 < a < 1/2, and I = [b₁, b₂] ⊂ (0, b*(a)), so that σ₊ = d_a + d_{b₂} < 1 and b₂ < 1/2.
- c₁ = 1 − 2b₂, and m ≥ 4/c₁ is an integer.
- ℓ_i = log(1/b_i), so that ℓ₁ ≥ ℓ₂ > log 2.
- d₊ = d_{b₂}, C₂ = 3/(2c₁b₁^m) and C₃ = 3/(2c₁) > 1.
- β ∈ (σ₊, 1].

"A constant" means a finite positive number that depends only on (a, b₁, b₂, m, β). B(x, ρ) = [x − ρ, x + ρ] is the closed
ball, as in the paper. N(E, ρ) is the least number of intervals of length ρ that cover E.

For b ∈ I and r > 0 put F_r(b) = r^{−s(b)} 𝒞_{ν_b}(r). For a finite Borel measure π carried by I put
Φ_π(r) = ∫_I F_r dπ.

**Difference variables** (paper §2.2).
- A = (1−a) Σ_{j≥0} ε_j a^j and B_b = (1−b) Σ_{j≥0} ε'_j b^j, where ε and ε' are independent i.i.d. sequences with
  P(ε_j = ±1) = 1/4 and P(ε_j = 0) = 1/2.
- J and K are the leading indices, with P(J = j) = 2^{−j−1}, and the same law for K.
- By (`eq:corrAB`), 𝒞_{ν_b}(r) = P(|A + b^m B_b| ≤ r).

**Inputs used as proved.**
- (I1) Facts (F1)–(F3) of §2.2.
- (I2) Lemma 4.1(i) (`lem:criterion`).
- (I3) Lemma 5.4 (`lem:interval`), which rests on Lemma 5.3 (`lem:transv`). Fix ε, ε' with K = k < ∞, and let r > 0 with
  |A| ≥ 2r. Then S = {b ∈ I : |A + b^m B_b| ≤ r} is a closed interval of length ≤ 4r/(c₁(m+k)|A|), and S is contained in
  T_k(A) = {b ∈ I : |A|/2 ≤ b^{m+k} ≤ C₃|A|}.
- (I4) Three facts from §5.3–5.4, each re-derived in one line.
  - (i) If |A| ≥ 2r and b ∈ T_k(A), then 2^{−k} r^{−s(b)} ≤ r^{−d_a}(C₂|A|/r)^{d₊}.
    On T_k(A) we have b^k ≤ C₃|A|/b^m ≤ C₂|A|, and 2^{−k} = (b^k)^{d_b}. Moreover C₂|A|/r ≥ 2C₂ ≥ 1 and d_b ≤ d₊.
  - (ii) For b ∈ I and r > 0, P(|A| < 2r, |A + b^m B_b| ≤ r) ≤ K₁ r^{s(b)} with K₁ = 6/((1−2a)c₁b₁^m).
    On this event |b^m B_b| < 3r. So a^J < 2r/(1−2a) by (F1), and c₁ b^{m+K} < 3r by (F3). Now use independence and (F2)
    for both variables. The bases 2/(1−2a) and 3/(c₁b^m) are ≥ 1, and the exponents are ≤ 1.
  - (iii) b ↦ 𝒞_{ν_b}(r) is upper semicontinuous on I (reverse Fatou, §5.4), so F_r is Borel. Also
    supp ν_b = C_a + b^m C_b ⊂ C_a + C_b.
- (I5) **Fatou step.** Let r_i ↓ 0 with sup_i Φ_π(r_i) < ∞. Then ∫ liminf_i F_{r_i} dπ < ∞, so liminf_i F_{r_i}(b) < ∞
  for π-a.e. b. For each such b, Lemma 4.1(i) applied to the probability measure ν_b gives
  P^{s(b)}(C_a + C_b) ≥ P^{s(b)}(C_a + b^m C_b) > 0. The exceptional set is contained in the Borel π-null set
  {b ∈ I : liminf_i F_{r_i}(b) = ∞}.

---

## 1. Four lemmas for a general parameter measure

Throughout this section π is a finite Borel measure carried by I and E = supp π ⊂ I. Condition (U) means:
π(B(x, ρ)) ≤ C_U ρ^β for all x ∈ R and ρ > 0. For 0 < |A| ≤ 1 define
- 𝒦_E(A) = {k ≥ 0 : T_k(A) ∩ E ≠ ∅};
- Σ_E(A) = Σ_{k ∈ 𝒦_E(A)} (m+k)^{−β}.

Each condition T_k(A) ∩ E ≠ ∅ defines a closed set of values of |A|. So Σ_E(A) is a Borel function of |A|.

**Lemma A (reduction).** Assume (U). Then for 0 < r ≤ 1/2,

  Φ_π(r) ≤ K₁ π(I) + K₅ C_U r^{−d_a} 𝔼[(r/|A|)^{β−d₊} Σ_E(A) ; |A| ≥ 2r],  where K₅ = ½ (2/c₁)^β C₂^{d₊}.

*Proof.* The integrand 1{|A + b^m B_b| ≤ r} r^{−s(b)} is Borel in (b, ε, ε') (§5.3). By Tonelli,
Φ_π(r) = 𝔼 ∫_I 1{|A + b^m B_b| ≤ r} r^{−s(b)} dπ(b). Split into Φ₁ (where |A| < 2r) and Φ₂ (where |A| ≥ 2r).

By (I4)(ii), Φ₁ = ∫_I r^{−s(b)} P(|A| < 2r, |A + b^m B_b| ≤ r) dπ(b) ≤ K₁ π(I).

For Φ₂, fix ε with |A| ≥ 2r, so that 0 < |A| ≤ 1, and fix ε' with K = k.
- By (I3), S(ε') = {b ∈ I : |A + b^m B_b| ≤ r} is an interval of length ≤ 4r/(c₁(m+k)|A|) inside T_k(A).
- Hence S(ε') lies in a closed ball of radius 2r/(c₁(m+k)|A|), and π(S(ε')) ≤ C_U (2r/(c₁(m+k)|A|))^β.
- If k ∉ 𝒦_E(A), then S(ε') ∩ E = ∅, and π(S(ε')) = 0 because π(R \ E) = 0.
- By (I4)(i), ∫_{S(ε')} r^{−s(b)} dπ ≤ 2^k r^{−d_a}(C₂|A|/r)^{d₊} · C_U (2r/(c₁(m+k)|A|))^β · 1[k ∈ 𝒦_E(A)].

Multiply by P(K = k) = 2^{−k−1} and sum over k. This gives, for the expectation over ε',
𝔼_{ε'} ∫_I 1{…} r^{−s(b)} dπ ≤ K₅ C_U r^{−d_a} (r/|A|)^{β−d₊} Σ_E(A). Finally take the expectation over ε. ∎

**Lemma D (averages over ε).** Let 0 < r ≤ 1/2 and 2r ≤ t ≤ 1. Then

  𝔼[(r/|A|)^{β−d₊} ; |A| ≥ t] ≤ K_D r^{d_a} (r/t)^{β−σ₊},  where K_D = 1/(2(1−2a)(1 − a^{β−σ₊})).

*Proof.*
- On the event {J = j, |A| ≥ t}, (F1) gives a^j ≥ |A| ≥ max(t, (1−2a)a^j). So j ≤ j_t := max{j : a^j ≥ t}.
- Since 0 < β − d₊ ≤ 1, on this event (r/|A|)^{β−d₊} ≤ (1−2a)^{−1}(r/a^j)^{β−d₊}.
- Use P(J = j) = ½ a^{j d_a} and β − d₊ = d_a + (β − σ₊). The expectation is at most
  (r^{β−d₊}/(2(1−2a))) Σ_{j=0}^{j_t} a^{−j(β−σ₊)}.
- This is a geometric sum with ratio a^{−(β−σ₊)} > 1, so it is ≤ a^{−j_t(β−σ₊)}/(1 − a^{β−σ₊}) ≤ t^{−(β−σ₊)}/(1 − a^{β−σ₊}).
- Since r^{β−d₊} t^{−(β−σ₊)} = r^{d_a}(r/t)^{β−σ₊}, the bound follows. ∎

**Lemma C (counting the admissible leading indices against E).** Let E ⊂ I be closed and 0 < |A| ≤ 1. Put Λ = log(1/|A|),
N₀ = max(m, (Λ − log C₃)/ℓ₁) and N₁ = (Λ + log 2)/ℓ₂.

- (a) Every k ∈ 𝒦_E(A) satisfies N₀ ≤ m + k ≤ N₁. Moreover N₁/N₀ ≤ C₄' := (ℓ₁/ℓ₂)(1 + log(2C₃)/(mℓ₁)).
- (b) For every ρ > 0,
  #𝒦_E(A) ≤ N(E, ρ) · (1 + (log(2C₃) + N₁ρ/b₁)/ℓ₂),
  and therefore Σ_E(A) ≤ N(E, ρ) · (1 + (log(2C₃) + N₁ρ/b₁)/ℓ₂) · N₀^{−β}.

*Proof.* For k ∈ 𝒦_E(A), pick x_k ∈ T_k(A) ∩ E. Put N_k = m + k and u_k = log(1/x_k) ∈ [ℓ₂, ℓ₁]. By the definition of
T_k(A),

  Λ − log C₃ ≤ N_k u_k ≤ Λ + log 2.   (∗)

(a) Combining (∗) with ℓ₂ ≤ u_k ≤ ℓ₁ gives N₀ ≤ N_k ≤ N₁. For the ratio there are two cases.
- If (Λ − log C₃)/ℓ₁ ≥ m, then N₁/N₀ = (ℓ₁/ℓ₂)(1 + log(2C₃)/(Λ − log C₃)) ≤ C₄'.
- Otherwise N₀ = m and Λ < log C₃ + mℓ₁, so N₁/m < (ℓ₁/ℓ₂)(1 + log(2C₃)/(mℓ₁)).

This is the computation in the proof of `lem:count`.

(b) Let k < k' both lie in 𝒦_E(A). By (∗) and u_{k'} ≥ ℓ₂,

  N_k(u_k − u_{k'}) = N_k u_k − N_{k'} u_{k'} + (N_{k'} − N_k) u_{k'} ≥ (N_{k'} − N_k) ℓ₂ − log(2C₃).

The mean value theorem gives |u_k − u_{k'}| ≤ |x_k − x_{k'}|/b₁, because x_k, x_{k'} ∈ I. Hence

  (N_{k'} − N_k) ℓ₂ ≤ log(2C₃) + N₁ |x_k − x_{k'}|/b₁.

Now cover E by N(E, ρ) intervals Q_l of length ρ. Any two indices k < k' with x_k, x_{k'} in the same Q_l satisfy
k' − k ≤ (log(2C₃) + N₁ρ/b₁)/ℓ₂. So each Q_l receives at most 1 + (log(2C₃) + N₁ρ/b₁)/ℓ₂ indices. The bound on Σ_E(A)
follows from (a), since each term is ≤ N₀^{−β}. ∎

The point of (b) is this: as k grows, the admissible window T_k(A) moves at a definite speed, as long as N₁ρ ≲ 1. So a set
that is covered by few intervals cannot meet many windows.

**Lemma B (box counting from lower mass bounds).** Let λ be a finite Borel measure on R, G ⊂ R, and c̄, t₀ > 0 with
λ(B(x, t)) ≥ c̄ t^β for x ∈ G and 0 < t ≤ t₀.
- (a) For X ⊂ G and 0 < ρ ≤ 4t₀: N(X, ρ) ≤ 4^β λ(R) c̄^{−1} ρ^{−β}.
- (b) Suppose also λ(B(y, t)) ≤ C̄ t^β for all y and t > 0. Then for X ⊂ G with D = diam X > 0 and 0 < ρ ≤ min(D, 4t₀):
  N(X, ρ) ≤ (C̄/c̄)(8D/ρ)^β.

*Proof.* Put t = ρ/4. Any subset of X whose points are pairwise more than 2t apart has disjoint balls B(x_i, t) of mass
≥ c̄ t^β each. So it has at most λ(R)/(c̄ t^β) points, and a maximal such subset {x₁, …, x_n} exists.

By maximality, X ⊂ ∪ B(x_i, 2t), and these are intervals of length ρ. So N(X, ρ) ≤ n.
- (a) n c̄ t^β ≤ λ(R).
- (b) All the balls B(x_i, t) lie in B(x₁, D + t) ⊂ B(x₁, 2D). So n c̄ t^β ≤ C̄(2D)^β. ∎

---

## 2. R1 — VALID

**Theorem R1.** Assume (S), and let π ≤ π̄ be finite Borel measures with π carried by I, satisfying (U) and (L). Then
sup_{0<r≤1/2} Φ_π(r) < ∞. Consequently P^{s(b)}(C_a + C_b) > 0 for π-a.e. b ∈ I.

*Proof.* Let E = supp π.

1. Apply Lemma B(a) with λ = π̄, G = E and t₀ = b₁/2. This gives N(E, ρ) ≤ C_L ρ^{−β} for 0 < ρ ≤ 2b₁, where
   C_L = 4^β π̄(R)/c.
2. Fix A with 0 < |A| ≤ 1 and 𝒦_E(A) ≠ ∅. Apply Lemma C(b) with ρ = b₁/N₀, which is ≤ b₁/m < 2b₁. Using N₁/N₀ ≤ C₄':
   Σ_E(A) ≤ C_L (N₀/b₁)^β (1 + (log(2C₃) + C₄')/ℓ₂) N₀^{−β} = C_L b₁^{−β}(1 + (log(2C₃) + C₄')/ℓ₂) =: Σ*.
3. Σ* does not depend on A. By Lemma A and Lemma D with t = 2r:
   Φ_π(r) ≤ K₁ π(I) + K₅ K_D C_U Σ* for every 0 < r ≤ 1/2.

The almost-everywhere statement is (I5) with r_i = 2^{−i}. ∎

**Remarks.**
1. *What the proof uses.* It uses (U) and the bound N(supp π, ρ) ≤ C'ρ^{−β} for 0 < ρ ≤ ρ₀. For the second, take
   ρ = min(b₁, mρ₀)/N₀ in Lemma C. The hypothesis π ≤ π̄ is used only to have π̄ finite. No lower bound on π itself is used.
2. *Lebesgue measure.* Take π = Leb|_I, π̄ = Leb|_{[b₁/2, b₂ + b₁/2]}, β = 1 and C = c = 2. Then R1 is Theorem 5.1, with a
   different constant.
   For β = 1, (L) is not needed at all. Lemma C(a) alone gives Σ_E(A) ≤ Σ_{N₀ ≤ N ≤ N₁} 1/N ≤ (N₁+1)/N₀, which is bounded
   as in `lem:count`.
   For β < 1 the same trivial count gives only Σ_E(A) ≲ Λ^{1−β}, hence Φ_π(r) ≲ (log 1/r)^{1−β}. That loss is why (L), or
   a box-counting bound as in R4, is needed.
3. *Example.* Let Z ⊂ I be a compact Ahlfors β-regular set with β > σ₊. Then H^β-a.e. b ∈ Z has
   P^{s(b)}(C_a + C_b) > 0 (take π = π̄ = H^β|_Z).

---

## 3. R4 — VALID

**Proposition Q (single-scale estimate).** Assume (S), and let π be a finite Borel measure carried by I with (U). Put
r₀ = min(1/2, C₃^{−4}) and ρ_r = 1/log(1/r). There are constants K₇ and K₈ such that for 0 < r ≤ r₀

  Φ_π(r) ≤ K₁ π(I) + K₇ C_U r^{(β−σ₊)/2} log(1/r) + K₈ C_U N(supp π, ρ_r) ρ_r^β.

*Proof.* By Lemma A it suffices to bound 𝔼[(r/|A|)^{β−d₊} Σ_E(A) ; |A| ≥ 2r]. Split at |A| = r^{1/2}.

(a) The part |A| ≥ r^{1/2}.
- Here Λ ≤ log(1/(2r)), so N₁ ≤ log(1/r)/ℓ₂.
- By Lemma C(a), the numbers m + k with k ∈ 𝒦_E(A) are integers in [N₀, N₁], and each term of Σ_E(A) is ≤ 1. So
  Σ_E(A) ≤ N₁ + 1 ≤ K₆ log(1/r), with K₆ = 1/ℓ₂ + 1/log 2.
- By Lemma D with t = r^{1/2}, this part is ≤ K₆ log(1/r) · K_D r^{d_a} r^{(β−σ₊)/2}.

(b) The part 2r ≤ |A| < r^{1/2}.
- Here ½ log(1/r) < Λ ≤ log(1/(2r)), so N₁ρ_r ≤ 1/ℓ₂.
- Since r ≤ C₃^{−4}, N₀ ≥ (Λ − log C₃)/ℓ₁ ≥ log(1/r)/(4ℓ₁). That is, N₀^{−β} ≤ (4ℓ₁ρ_r)^β.
- Lemma C(b) with ρ = ρ_r gives Σ_E(A) ≤ K₈' N(E, ρ_r) ρ_r^β, where K₈' = (4ℓ₁)^β(1 + (log(2C₃) + 1/(ℓ₂b₁))/ℓ₂).
- By Lemma D with t = 2r, this part is ≤ K₈' N(E, ρ_r) ρ_r^β · K_D r^{d_a}.

Multiply both parts by K₅ C_U r^{−d_a}. This gives the claim with K₇ = K₅K₆K_D and K₈ = K₅K₈'K_D. ∎

**Theorem R4.** Assume (S), and let π be a finite Borel measure carried by I with (U). Suppose
N(supp π, ρ_i) ≤ C_N ρ_i^{−β} along a sequence ρ_i ↓ 0, and put r_i = e^{−1/ρ_i}. Then sup_i Φ_π(r_i) < ∞, and
P^{s(b)}(C_a + C_b) > 0 for π-a.e. b.

*Proof.* We have ρ_{r_i} = ρ_i.
- For r_i ≤ r₀, Proposition Q gives
  Φ_π(r_i) ≤ K₁ π(I) + K₇ C_U sup_{0<r≤1/2} r^{(β−σ₊)/2} log(1/r) + K₈ C_U C_N.
- Only finitely many i have r_i > r₀. For those, F_{r_i} ≤ max(1, 1/r_i) ≤ 1/r₀, because 𝒞 ≤ 1 and 0 < s(b) < 1.

So sup_i Φ_π(r_i) < ∞. Conclude with (I5). ∎

**Remarks.**
1. Only log(1/r_i) ≍ 1/ρ_i matters. Changing ρ_r by a bounded factor changes only the constants, because
   N(E, ρ) ≤ (1 + ρ'/ρ) N(E, ρ').
2. *Consequence for the exceptional set* Z_a = {b ∈ (0, b*(a)) : P^{s(b)}(C_a + C_b) = 0}. Let I be as in (S) and
   β ∈ (σ₊, 1]. Then Z_a ∩ I contains no compact set Z' with H^β(Z') > 0 and liminf_{ρ→0} ρ^β N(Z', ρ) < ∞.
   Indeed, Frostman's lemma (Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, Theorem 8.8) gives π ≠ 0 on Z'
   satisfying (U), and then R4 applies.
   This does not bound dim_H Z_a, since box counting along a sequence of scales is not implied by Hausdorff dimension.

---

## 4. Continued-fraction preliminaries

Write δ = δ_K.

**Cylinders.** For a word w = c₁⋯c_n ∈ {1, …, K}^n let φ_w = φ_{c₁} ∘ ⋯ ∘ φ_{c_n}, where φ_c(x) = 1/(c + x).
- With p_k/q_k the convergents of [0; c₁, …, c_n], φ_w(x) = (p_n + x p_{n−1})/(q_n + x q_{n−1}).
- |φ_w'(x)| = (q_n + x q_{n−1})^{−2} ∈ [1/(4q_n²), 1/q_n²] for x ∈ [0, 1].
- R(w) = φ_w([0, 1]) is the closed interval with rational endpoints p_n/q_n and (p_n + p_{n−1})/(q_n + q_{n−1}).
  Its length is ≤ q_n^{−2}, and q_n ≥ 2^{(n−1)/2}.
- E_K(w) := φ_w(E_K) = E_K ∩ R(w). These are the points of E_K whose expansion begins with w; the endpoints of R(w) are
  rational, and E_K consists of irrationals.
- E_K is compact and E_K = ⊔_{c=1}^K φ_c(E_K).
- [0; c₁, c₂, …] decreases in c₁, increases in c₂, and so on. So max E_K = [0; 1, K, 1, K, …] and
  min E_K = [0; K, 1, K, 1, …].

**(AR) Ahlfors regularity** (allowed without proof). There are c_K, C_K, t_K > 0 such that
c_K t^δ ≤ H^δ(E_K ∩ B(x, t)) ≤ C_K t^δ for x ∈ E_K and 0 < t ≤ t_K. In particular 0 < H^δ(E_K) < ∞.

Reference: Mauldin–Urbański, *Dimensions and measures in infinite iterated function systems*, Proc. London Math. Soc. (3) 73
(1996) 105–154, Lemma 3.14. That lemma gives the two-sided bounds for the δ-conformal measure of a finite conformal IFS. The
density theorem (Mattila, Theorem 6.9) then makes that measure comparable with H^δ|_{E_K}.

A consequence for all centres and radii: H^δ(E_K ∩ B(y, t)) ≤ C_K' t^δ for all y ∈ R and t > 0, with
C_K' = 2^δ max(C_K, H^δ(E_K) t_K^{−δ}). Indeed, if x ∈ E_K ∩ B(y, t), then B(y, t) ⊂ B(x, 2t).

**Lemma E (cylinders are fat).** H^δ(E_K(w)) ≥ 4^{−δ} H^δ(E_K) (diam E_K(w))^δ for every word w.

*Proof.* φ_w^{−1} : R(w) → [0, 1] is 4q_n²-Lipschitz, so H^δ(E_K) ≤ (4q_n²)^δ H^δ(E_K(w)). Also
diam E_K(w) ≤ |R(w)| ≤ q_n^{−2}. ∎

**The map Ψ(α) = a^{1/α}.**
- Ψ is smooth and increasing on (0, ∞), with Ψ' = Ψ ℓ_a/α² > 0.
- d_{Ψ(α)} = α d_a, s(Ψ(α)) = d_a(1 + α) and log a/log Ψ(α) = α.
- Ψ(α) < b*(a) if and only if α < 1/d_a − 1.
- For a compact interval L ⊂ (0, ∞) put λ₁(L) = min_L Ψ' > 0 and λ₂(L) = max_L Ψ' < ∞.

**Lemma F (transfer through Ψ).** Let n ≥ 0, Y = n + E_K and L = n + [1/(K+1), 1] ⊃ Y, and write λ_i = λ_i(L). Let X ⊂ Y
be Borel, π_X = Ψ_*(H^δ|_X) and π̄ = Ψ_*(H^δ|_Y). Then:
- (i) π_X(B(y, t)) ≤ π̄(B(y, t)) ≤ C_K' λ₁^{−δ} t^δ for all y ∈ R and t > 0;
- (ii) π̄(B(x, t)) ≥ c_K min(1/λ₂, t_K)^δ t^δ for x ∈ Ψ(Y) and 0 < t ≤ 1.

*Proof.*
- (i) Ψ^{−1}(B(y, t)) ∩ L is an interval [α, α'] with λ₁(α' − α) ≤ Ψ(α') − Ψ(α) ≤ 2t. So it lies in a ball of radius
  t/λ₁. Apply the all-centres bound to the translate Y.
- (ii) Let x = Ψ(α) with α ∈ Y. Then Y ∩ B(α, t/λ₂) ⊂ L, and Ψ maps it into B(x, t). So
  π̄(B(x, t)) ≥ H^δ(Y ∩ B(α, t/λ₂)) ≥ c_K min(t/λ₂, t_K)^δ ≥ c_K min(1/λ₂, t_K)^δ t^δ. ∎

---

## 5. R2(a) — VALID

**Theorem R2(a).** Let 0 < a < 1/2 and K ≥ 2 with δ = δ_K > d_a. For H^δ-a.e. α ∈ F_K ∩ (0, δ/d_a − 1), the pair
(a, b) = (a, a^{1/α}) satisfies log a/log b = α, s(b) < 1 and P^{s(b)}(C_a + C_b) > 0.

*Proof.* Let α be in this range and b = Ψ(α). Then log a/log b = α, and s(b) = d_a(1 + α) < δ < 1, so b < b*(a).

It remains to prove positivity. For n ≥ 0 and p ≥ 1 let J_{n,p} = [n, n+1] ∩ [1/p, δ/d_a − 1 − 1/p] and
X_{n,p} = (n + E_K) ∩ J_{n,p}. These countably many sets cover F_K ∩ (0, δ/d_a − 1). So it suffices to fix (n, p) with
J := J_{n,p} = [α₁, α₂] ≠ ∅ and X := X_{n,p}, and to show that the bad α ∈ X form an H^δ-null set.

1. Put I = Ψ(J) = [b₁, b₂]. Then σ₊ = d_a(1 + α₂) < δ, so I ⊂ (0, b*(a)) and β := δ ∈ (σ₊, 1]. Fix an integer
   m ≥ 4/(1 − 2b₂).
2. Let π = Ψ_*(H^δ|_X) and π̄ = Ψ_*(H^δ|_{n+E_K}). By Lemma F, with L = n + [1/(K+1), 1] ⊃ X:
   - π ≤ π̄, both are finite, and π is carried by Ψ(X) ⊂ I;
   - (U) holds;
   - (L) holds at every x ∈ supp π ⊂ Ψ(n + E_K) for 0 < t ≤ b₁/2 (note b₁/2 < 1).
3. By R1 and (I5), there is a Borel set Z ⊂ I with π(Z) = 0 such that P^{s(b)}(C_a + C_b) > 0 for every b ∈ I \ Z.
4. The bad α ∈ X lie in X ∩ Ψ^{−1}(Z), and H^δ(X ∩ Ψ^{−1}(Z)) = π(Z) = 0. ∎

**The case a = 1/8, K = 3.** Here d_a = 1/3, and δ₃ ≥ 3/5 by Lemma G below. So δ₃ > d_a and
δ₃/d_a − 1 = 3δ₃ − 1 ≥ 4/5.

Moreover E₃ ⊂ [min E₃, max E₃] = [(√21 − 3)/6, (√21 − 3)/2] ⊂ (1/4, 4/5). This uses max E₃ = [0; 1, 3, 1, 3, …], which is
the positive root of x² + 3x − 3 = 0, and min E₃ = 1/(3 + max E₃). The inclusion is the exact inequality 4.5² < 21 < 4.6².

Hence E₃ ⊂ F₃ ∩ (0, 3δ₃ − 1), and the theorem covers H^{δ₃}-a.e. α ∈ E₃. (The threshold is δ₃ > (1 + max E₃)/3 ≈ 0.5971.)

**Lemma G.** δ₃ = dim_H E₃ ≥ 3/5.

*Proof.* Apply Falconer, *Fractal Geometry*, 2nd ed., Proposition 9.7 (lower bound for IFS with disjoint images; Example 9.8
there is the continued-fraction case).
- Take the nine maps φ_w, w = c₁c₂ ∈ {1, 2, 3}², on the closed set D = [0, 1].
- They map D into D, and |φ_w'(x)| = (c₁c₂ + 1 + c₁x)^{−2} ≤ 1/4.
- E₃ = ⊔_w φ_w(E₃), and the union is disjoint.
- The lower Lipschitz constants on the interval D are b_w = t_w^{−2}, where t_w = c₁c₂ + 1 + c₁.

The script `code_blind_C/dim_E3_lower_bound.py` checks with exact rationals that Σ_w b_w^{3/5} = Σ_w t_w^{−6/5} ≥ 1.1213 > 1.
For each t_w it uses a rational u ≥ t_w^{1/5}, certified by u⁵ ≥ t_w, and t^{−6/5} ≥ 1/(t u). So the root of Σ_w b_w^s = 1
exceeds 3/5, and δ₃ ≥ 3/5.

For reference, the float value of the level-2 root is ≈ 0.6354, and the published value is δ₃ ≈ 0.7057 (§8). ∎

---

## 6. R2(b) — VALID

**Theorem R2(b).** For every a ∈ (0, 1/2), the set

  G_a = {b ∈ (0, b*(a)) : log a/log b is badly approximable and P^{s(b)}(C_a + C_b) > 0}

has Hausdorff dimension 1.

*Proof.* The upper bound is trivial. For the lower bound:
1. A real number is badly approximable if and only if it is irrational with bounded partial quotients. So
   Bad ∩ (0, 1) = ∪_K E_K, an increasing union.
2. By Jarník's theorem dim_H Bad = 1, and countable stability gives δ_K ↑ 1.
3. Choose K with δ_K > d_a(1 + 1/K). Then φ_K(E_K) ⊂ [1/(K+1), 1/K] ⊂ (0, δ_K/d_a − 1).
4. H^{δ_K}(φ_K(E_K)) > 0, by (AR) and because φ_K is bi-Lipschitz on [0, 1].
5. By R2(a), the good α form a set G' ⊂ φ_K(E_K) of full H^{δ_K}-measure. So H^{δ_K}(G') > 0 and dim_H G' ≥ δ_K.
6. Ψ is bi-Lipschitz on [1/(K+1), 1/K], so dim_H Ψ(G') ≥ δ_K.
7. Ψ(G') ⊂ G_a: each α ∈ G' lies in E_K, hence is badly approximable, and s < 1.

Letting K → ∞ gives dim_H G_a ≥ 1. ∎

References: Jarník, *Zur metrischen Theorie der diophantischen Approximationen*, Prace Mat.-Fiz. 36 (1928–29) 91–106.
Dodson and Kristensen state it as Theorem 4.3 (Jarník) in *Hausdorff dimension and Diophantine approximation*, Proc. Sympos.
Pure Math. 72, Part 1 (2004) 305–347, arXiv:math/0305399. Their §4.1 also recalls Jarník's bound
1 − 4/(N log 2) ≤ δ_N for N ≥ 8, and the characterization of badly approximable numbers by bounded partial quotients.

---

## 7. R3 — VALID WITH FIXES

**The statement needs a hypothesis.** For a = 49/100 and K = 2:
- d_a = log 2/log(100/49) ≈ 0.9717 and min E₂ = (√3 − 1)/2 ≈ 0.366.
- So every α ∈ E₂ gives s = d_a(1 + α) ≥ 1.327 > 1, while b = a^{1/α} < 1/2.
- P^s vanishes on all subsets of R when s > 1 (paper §2.3).

So no α ∈ E₂ works, and the literal claim "for rational a" fails without a condition on K.

Also, for a = 1/4 and K = 2, hypothesis (H) below fails although s < 1 on E₂: here δ₂/d_a − 1 ≈ 2(0.5313) − 1 < min E₂.
The present method does not decide that case.

**Theorem R3'.** Let a ∈ (0, 1/2) be rational and K ≥ 2, and assume

  (H) E_K ∩ (0, δ_K/d_a − 1) ≠ ∅.

Then there is a computable irrational α ∈ E_K such that P^{d_a+d_b}(C_a + C_b) > 0 for b = a^{1/α}: an algorithm outputs
its partial quotients, all ≤ K.

(H) holds for a = 1/8, K = 3, by §5. It holds for every a once K is large: choose δ_K > d_a(1 + 1/K) as in §6.

### 7.1 Data

Write δ = δ_K, and fix the following data.
- By (H) there is α' ∈ E_K ∩ (0, δ/d_a − 1). Since R(w) shrinks to α' along its prefixes, some finite prefix w₀ has
  J₀ := R(w₀) = [α₁, α₂] ⊂ (0, δ/d_a − 1). For a = 1/8 and K = 3 take w₀ = (2), so J₀ = [1/3, 1/2].
- I = Ψ(J₀) = [b₁, b₂], with σ₊ = d_a(1 + α₂) < δ. For a = 1/8 this is σ₊ = 1/2 < 3/5.
- β = δ, and an integer m ≥ 4/(1 − 2b₂).

For a word w extending w₀ put μ_w = H^δ(E_K(w)) > 0 and π_w = Ψ_*(H^δ|_{E_K(w)}). Each π_w is carried by
Ψ(R(w)) ⊂ I.

### 7.2 A uniform estimate on cylinders

**Lemma H.** There is M₀ < ∞ such that every word w extending w₀ has some r_w > 0 with
∫ F_r dπ_w ≤ M₀ μ_w for 0 < r ≤ r_w.

*Proof.* Use Lemma F with n = 0, Y = E_K and L = [1/(K+1), 1] ⊃ R(w₀).

1. π_w ≤ π_{w₀}, so (U) holds with C_U = C_K' λ₁^{−δ}, independent of w.
2. Proposition Q gives, for r ≤ r₀:
   ∫ F_r dπ_w ≤ K₁ μ_w + K₇ C_U r^{(β−σ₊)/2} log(1/r) + K₈ C_U N(Ψ(E_K(w)), ρ_r) ρ_r^δ.
3. Let D_w = diam Ψ(E_K(w)) > 0. Apply Lemma B(b) to λ = π̄ = Ψ_*(H^δ|_{E_K}), G = Ψ(E_K) and t₀ = 1, with the bounds of
   Lemma F. This gives N(Ψ(E_K(w)), ρ) ≤ C_box (D_w/ρ)^δ for 0 < ρ ≤ D_w.
4. By Lemma E and D_w ≤ λ₂ diam E_K(w), D_w^δ ≤ (4λ₂)^δ μ_w / H^δ(E_K).
5. Hence for r ≤ e^{−1/D_w} (so that ρ_r ≤ D_w), the last term is ≤ K₉ μ_w, with
   K₉ = K₈ C_U C_box (4λ₂)^δ / H^δ(E_K).
6. The function r ↦ r^γ log(1/r) increases on (0, e^{−1/γ}]. So we can choose
   r_w ≤ min(r₀, e^{−1/D_w}, e^{−2/(β−σ₊)}) with K₇ C_U r_w^{(β−σ₊)/2} log(1/r_w) ≤ μ_w.

Put M₀ = K₁ + 1 + K₉. ∎

### 7.3 Finite certificates

For n ≥ 1 and e, e' ∈ {−1, 0, 1}^n put:
- A_n(e) = (1−a) Σ_{j<n} e_j a^j and B_{x,n}(e') = (1−x) Σ_{j<n} e'_j x^j;
- wt(e) = Π_{j<n} P(ε_j = e_j), which equals 4^{−#nonzero} 2^{−#zero}.

For 0 < q₁ ≤ q₂ ≤ 1/2 and r > 0 let η = a^n + q₂^{m+n} + 6(q₂ − q₁) and

  P_n(q₁, q₂, r) = Σ_{e,e'} wt(e) wt(e') 1{|A_n(e) + q₁^m B_{q₁,n}(e')| ≤ r + η}.

This is a rational number when a, q₁, q₂, r are rational.

**Lemma S.** For every b ∈ [q₁, q₂], 𝒞_{ν_b}(r) ≤ P_n(q₁, q₂, r) ≤ 𝒞_{ν_b}(r + 2η).

*Proof.* For the infinite sequences, three bounds hold:
- |A − A_n| ≤ a^n;
- |b^m B_b − b^m B_{b,n}| ≤ b^{m+n} ≤ q₂^{m+n};
- |b^m B_{b,n} − q₁^m B_{q₁,n}| ≤ 6(b − q₁), since g(x) = x^m B_{x,n}(e') has
  |g'(x)| ≤ x^m/(1−x) + Σ_{N≥1} N x^{N−1} ≤ 1 + 4 on (0, 1/2].

So |(A + b^m B_b) − (A_n + q₁^m B_{q₁,n})| ≤ η. The first n digits have law wt ⊗ wt. ∎

### 7.4 The algorithm 𝒜_M (M a positive integer; the data a, K, w₀, m are fixed)

Stage i ≥ 1 starts from w_{i−1} and j_{i−1}, with j₀ = 0. It enumerates, in a fixed effective order, all tuples
τ = (w', j, n, p) with w' ⊋ w_{i−1} a word over {1, …, K}, j > j_{i−1}, and n, p ≥ 1. For each τ it does the following,
in exact rational arithmetic.

1. Let u₁ < u₂ be the endpoints of R(w'), written in lowest terms as u₁ = P₁/Q₁ and u₂ = P₂/Q₂.
2. Let q₁ be the largest multiple of 2^{−p−2} with q₁^{P₁} ≤ a^{Q₁}, i.e. q₁ ≤ Ψ(u₁) = a^{Q₁/P₁}. Let q₂ be the smallest
   multiple of 2^{−p−2} with q₂^{P₂} ≥ a^{Q₂}, i.e. q₂ ≥ Ψ(u₂). Then q₂ − q₁ ≤ Ψ(u₂) − Ψ(u₁) + 2^{−p−1}. Reject τ unless
   0 < q₁ and q₂ ≤ 1/2.
3. Let σ_a be the least k/2^p with 2^{2^p} ≤ (1/a)^k, i.e. σ_a ≥ d_a. Let σ_b be the least k/2^p with
   2^{2^p} ≤ (1/q₂)^k, i.e. σ_b ≥ d_{q₂}. Put s̄ = σ_a + σ_b.
4. Compute P = P_n(q₁, q₂, 2^{−j}), a sum of 9^n terms.
5. Accept τ if 2^{j s̄} P < M. This is checked exactly as 2^{jS₁} P^{S₂} < M^{S₂}, where s̄ = S₁/S₂.

At the first accepted τ, set w_i = w' and j_i = j, print the new partial quotients of w_i, and go to stage i + 1.

**Soundness.** If τ is accepted, then F_{2^{−j}}(b) < M for every b ∈ Ψ(R(w')).

*Proof.* Such b lie in [Ψ(u₁), Ψ(u₂)] ⊂ [q₁, q₂]. Lemma S gives 𝒞_{ν_b}(2^{−j}) ≤ P. Also s(b) ≤ s(q₂) ≤ s̄, so
(2^{−j})^{−s(b)} ≤ 2^{j s̄}. ∎

**Completeness.** If M > 2eM₀, every stage accepts some tuple.

*Proof.* Let w = w_{i−1}.
1. Choose j > j_{i−1} with 2^{1−j} ≤ r_w, and put r = 2^{−j}.
2. By Lemma H at radius 2r, ∫ F_{2r} dπ_w ≤ M₀ μ_w. Since π_w has mass μ_w > 0 and is carried by Ψ(E_K(w)), some
   b' ∈ Ψ(E_K(w)) has F_{2r}(b') ≤ M₀.
3. Let α' = Ψ^{−1}(b') ∈ E_K(w). Take a prefix w' of α' that strictly extends w, and choose its length, n and p large
   enough that:
   - (i) 2η ≤ r;
   - (ii) j(s̄ − s(b')) ≤ log₂ e.
   This is possible because η ≤ a^n + q₂^{m+n} + 6(λ₂|R(w')| + 2^{−p−1}) and s̄ − s(b') ≤ 2^{1−p} + (d_{q₂} − d_{q₁}).
   Both tend to 0, since [q₁, q₂] shrinks to {b'}. For the same reason q₁ > 0 and q₂ < 1/2 once p is large, so τ passes
   step 2.
4. Lemma S then gives P ≤ 𝒞_{ν_{b'}}(2r). So
   2^{j s̄} P ≤ 2^{j(s̄ − s(b'))} · 2^{s(b')} · (2r)^{−s(b')} 𝒞_{ν_{b'}}(2r) ≤ 2e M₀ < M.

Hence τ is accepted, unless an earlier tuple was. ∎

### 7.5 Conclusion

Fix an integer M > 2eM₀. Then 𝒜_M runs forever and produces w₀ ⊊ w₁ ⊊ ⋯ and j₁ < j₂ < ⋯.
- Let α* = [0; lim w_i]. It is irrational, lies in E_K(w₀) ⊂ E_K, and is computable, since 𝒜_M prints its partial
  quotients.
- For every i, α* ∈ R(w_i), so b* = Ψ(α*) ∈ Ψ(R(w_i)). By soundness, F_{2^{−j_i}}(b*) < M.
- Since j_i → ∞, liminf_{r→0} F_r(b*) ≤ M.
- Lemma 4.1(i) gives P^{s(b*)}(C_a + b*^m C_{b*}) ≥ 2^{s−2}/M > 0. Hence P^{s(b*)}(C_a + C_{b*}) > 0, and
  log a/log b* = α*. ∎

**Remarks.**
1. The proof shows that 𝒜_M succeeds for every M > 2eM₀. It does not compute M₀. An explicit M₀ would follow from explicit
   Ahlfors constants for E_K; that was not pursued.
2. Rationality of a is used only to make the arithmetic exact. A computable a works the same way with interval arithmetic.
3. This is an effective nested-cylinder (Baire-type) construction. It does not certify any *given* number, such as a
   quadratic irrational. That remains open here, together with the general fixed-pair question.

---

## 8. Literature findings

I found **no earlier positivity result for P^{d_a+d_b}(C_a + C_b) for any specific pair**, with a badly approximable ratio or
otherwise. I also found nothing that proves R1–R4.

Searches (December 2026): arXiv listing queries on "packing measure" with "Cantor sets", "badly approximable", "projections"
and "sum of two Cantor sets"; web searches; and the reference lists of the papers below.

- **Nazarov–Peres–Shmerkin**, *Convolutions of Cantor measures without resonance*, Israel J. Math. 187 (2012) 93–116,
  arXiv:0905.3850. In §5 "Remarks and open questions", paragraph "Natural measures on C_a + C_b", they ask whether
  P^{d_a+d_b}(C_a + C_b) > 0 when log b/log a is irrational, and note that it is finite. They prove no positivity.
- **Eroğlu**, Nonlinearity 20 (2007) 1145–1161: H^{d_a+d_b}(C_a + C_b) = 0 when d_a + d_b ≤ 1.
  **Peres–Shmerkin**, Ergodic Theory Dynam. Systems 29 (2009) 201–221: dim_H(C_a + λC_b) = min(1, d_a + d_b) for all λ ≠ 0
  when the ratio is irrational. Neither treats packing measure.
- **Peres–Simon–Solomyak**, *Self-similar sets of zero Hausdorff measure and positive packing measure*, Israel J. Math. 117
  (2000) 353–379, **Proposition 1.3**. Let K ⊂ R² be analytic with H^γ(K) > 0, 0 < γ ≤ 1. Then
  dim_H{e ∈ S¹ : P^γ(K_e) = 0} ≤ γ. (The numbering is confirmed by Orponen's citation "[PSS, Proposition 1.3]", eq. (1.11) of
  the paper listed below; the original is not freely available.)
  - Applied to K = C_a × C_b, which has H^s(K) > 0 because η is Ahlfors s-regular (NPS §2.1, as in the paper's Remark 5.8),
    it gives the following. **For every pair with s ≤ 1, including badly approximable ratios, P^s(C_a + λC_b) > 0 for all
    λ > 0 outside a set of Hausdorff dimension ≤ s.** This is the closest earlier result I found.
  - It says nothing about λ = 1, so it is not a positivity result for a given pair. (The paper's Remark 5.8 notes that the
    full-measure set of good λ need not contain 1.)
  - Its mechanism, Frostman measures on the parameter set plus transversality, is the one behind R1 and R4. But the PSS
    theorem for parametrized families does not cover b ↦ C_a + b^m C_b. It needs a symbolic metric that changes by a power
    as the parameter moves, and here only one of the two contraction ratios moves. (Exposition of that theorem: T. Pöyhtäri,
    master's thesis, Univ. Oulu 2013, Ch. 4.)
- **Orponen**, *On the packing measure of self-similar sets*, Nonlinearity 26 (2013) 2929–2934, arXiv:1212.4813. He gives an
  explicit self-similar set K_u (maps x/4, (x+1)/4, (x+u)/4, suitable irrational u) with dim_H K_u = log 3/log 4 =: s and
  P^s(K_u) = 0. The key density estimate is Theorem 4.2. This shows that positivity can fail at specific parameters in
  related families. It is not about C_a + C_b.
- **Orponen**, *On the packing dimension and category of exceptional sets of orthogonal projections*, Ann. Mat. Pura Appl.
  194 (2015), arXiv:1204.2121. It bounds packing dimensions of exceptional sets (Theorem 1.12), and it is the source of the
  PSS numbering above. It contains no measure positivity for a fixed projection.
- Used as tools:
  - Mauldin–Urbański 1996, Lemma 3.14 (AR);
  - Falconer, *Fractal Geometry*, 2nd ed., Proposition 9.7 and Example 9.8 (Lemma G);
  - Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, Theorems 6.9 and 8.8;
  - Jarník 1928–29 and Dodson–Kristensen, Theorem 4.3 (R2(b)).
- Published values of δ₃ ≈ 0.7057, informational only; Lemma G is all that is used: O. Jenkinson, Stoch. Dyn. 4 (2004)
  63–76; rigorous high-precision values in O. Jenkinson and M. Pollicott, Adv. Math. 325 (2018) 87–115.

---

## 9. Code

`code_blind_C/dim_E3_lower_bound.py` (exact rationals). Run `python3 code_blind_C/dim_E3_lower_bound.py`. Output:

```
certified lower bound for sum_w t_w^(-6/5): 1.121308128727984
hence dim_H E_3 >= 3/5 (Falconer, Prop. 9.7)
sup E_3 < 4/5 <= 3*dim_H(E_3) - 1 and inf E_3 > 1/4: checked exactly
(float, information only) level-2 root on [0,1]: 0.6353934985356324
```
