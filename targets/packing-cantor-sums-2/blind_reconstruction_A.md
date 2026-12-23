Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — packing measure of C_a + λC_b (packing-cantor-sums-2)

Protocol. From the target folder only `blind_statements_A.md` was read. The project paper `paper/packing-cantor-sums/main.pdf` (below: [P], version 1.1 of 21 December 2026) was read, as the statements file allows; the results of [P] that are used are listed in Section 0.2. A listing of the paper's folder also showed the names of other files there; none of them was opened.
Times are Pacific time, 22 December 2026. First version with all proofs: 01:22 PT. Literature search after that, between 01:22 and 01:28 PT; the references were checked again at 02:02 PT. No text from a public copy of the repository was seen. Final version: 02:07 PT. Changes since the first version: 4.1 now contains proofs of the facts taken from [P, §5]; the remark at the end of Section 3 (which hypotheses are used where) was wrong for rational α and is corrected; Section 6 is revised; Sections 7 and 8 are new.

## 0. Verdicts

| Claim | Verdict | Main tool |
|---|---|---|
| R1 (density formula) | **VALID** (complete proof) | lower bound of ν^λ(B(z,r)) at every point of K_λ + density theorem |
| R2 (typical points) | **VALID** (complete proof) | R1 + comparison of M_n with ν(B(z,a^n)) |
| R3 (almost every dilation) | **VALID** (complete proof) | monotonicity of λ^{d_b}Θ_* under the two shifts + mixing + irrational translation |
| R4 (Baire category) | **VALID** (complete proof) | localised version of the transversality estimate of [P, Theorem 5.1] |
| R5 (Liouville ratios) | **VALID** (complete proof) | R4 + [P, Proposition 6.4] |

No correction of the statements is needed. Remarks:

- The bound in R1 holds at *every* point of K_λ, not only almost everywhere.
- R1 and R2 hold without the hypothesis s ≤ 1 (for s > 1, P^s = 0 and both sides of R2 hold).
- In R3 the positivity P^s(K_λ) > 0 for a.e. λ is known (Peres–Simon–Solomyak, see [P, Remark 5.8]). The new content is that the density is constant and that F* does not depend on λ.
- In R3 the irrationality of α = log a/log b is needed only for the independence of F* from λ and for the last assertion ("empty or dense"). For every a, b with s < 1 and a.e. λ, P^s restricted to K_λ is a constant multiple of ν^λ (Section 3.6). For a = b < 1/9 the exceptional set is neither empty nor dense (Section 6), so the hypothesis cannot be dropped there.

### 0.1 Conventions

Digits: ω = (ω_j)_{j≥0} ∈ {0,1}^ℕ gives x(ω) = (1−a)Σω_ja^j ∈ C_a, τ gives y(τ) = (1−b)Στ_jb^j ∈ C_b; σ is the shift. η is also written for the product of the two fair Bernoulli measures on pairs (ω,τ); it is the law of (x,y) used in the statements. a^{d_a} = b^{d_b} = 1/2, 2^{−n} = (a^n)^{d_a}, 2^{−k} = (b^k)^{d_b}. ℓ_a = log(1/a), ℓ_b = log(1/b). For the difference of two independent copies, A = X − X′ and B = Y − Y′ (as in [P, §2.2]): C_{ν^λ}(r) = P(|A+λB| ≤ r). Let N_A = min{j : ε_j ≠ 0} be the first index where the digits of X and X′ differ, N_B the same for Y, Y′. Then P(N_A = j) = 2^{−j−1}, P(N_A ≥ j) = 2^{−j}, N_A and N_B are independent, and

(F)  (1−2a)a^{N_A} ≤ |A| ≤ a^{N_A}, (1−2b)b^{N_B} ≤ |B| ≤ b^{N_B}, P(|A| ≤ t) ≤ (t/(1−2a))^{d_a} for t > 0.

(The last bound: |A| ≤ t implies a^{N_A} ≤ t/(1−2a); if j₀ is minimal with a^{j₀} ≤ t/(1−2a), the probability is ≤ 2^{−j₀} = (a^{j₀})^{d_a} ≤ (t/(1−2a))^{d_a}.)

### 0.2 Results of [P] used

[P, Lemma 2.3]: if μ is a finite Borel measure on ℝ and Θ^s_*(μ,x) < L for every x ∈ F, then μ*(F) ≤ L·P^s(F). [P, Lemma 4.1(i)]: if ν ≠ 0 is a finite Borel measure and liminf_{r→0} r^{−s}C_ν(r) < ∞, then P^s(supp ν) > 0. [P, (4.2)]: since C_ν is nondecreasing, liminf over r → 0 of r^{−s}C_ν(r) is finite iff it is finite along r = c^n. [P, (4.3)]: ν(B(Π(p),a^n)) ≤ a^{ns}M_n(p) and ν(B(Π(p),3a^n)) ≥ ½a^{ns}M_n(p), where Π(x,y) = x+y. [P, Lemmas 5.3, 5.4, 5.5] (transversality for C_a + b^mC_b and the count of leading indices; restated and proved again in Section 4). [P, Proposition B]: P^1(C_a+C_b) = 0 if s = 1; [P, Proposition 3.2 and Remark 3.4]: P^s(C_a+C_b) = 0 if α ∈ ℚ (both only in remarks and tests). [P, Proposition 6.4]: if α = log a/log b is irrational and limsup_{q→∞} q^{−1}log(1/‖qα‖) = ∞, then sup_n a^{−ns}C_ν(a^n) = ∞.

The proofs of [P, Lemma 2.3, Lemma 4.1(i), (4.2), (4.3), Lemmas 6.1–6.2(b), Propositions 6.3 and 6.4] were read line by line; they are complete, and their hypotheses hold where they are used below.

### 0.3 The other half of the density theorem (proof included)

**Lemma 0.** Let μ be a finite Borel measure on ℝ, t > 0, and let E be a Borel set with Θ^s_*(μ,x) ≥ t for every x ∈ E. Then P^s(E) ≤ μ(E)/t.

*Proof.* Let 0 < t′ < t and let E_m be the set of x ∈ E with μ(B(x,r)) ≥ t′(2r)^s for all r ∈ (0,1/m). Since r ↦ μ(B(x,r)) is right-continuous, it is enough to test rational r, and {x : μ(B(x,r)) ≥ t′(2r)^s} is closed (upper semicontinuity of x ↦ μ(B(x,r))). So E_m is Borel, and E_m ↑ E. Let ε > 0 and let U ⊃ E_m be open with μ(U) ≤ μ(E_m)+ε. Let E_{m,j} = {x ∈ E_m : dist(x,ℝ∖U) ≥ 1/j}; E_{m,j} ↑ E_m. If (B(x_i,r_i)) are disjoint balls with centres in E_{m,j} and 2r_i < min(1/m,1/j), they lie in U and Σ(2r_i)^s ≤ Σμ(B(x_i,r_i))/t′ ≤ μ(U)/t′. So P^s(E_{m,j}) ≤ P^s_0(E_{m,j}) ≤ (μ(E_m)+ε)/t′. P^s is a measure on the Borel sets, so j → ∞ gives P^s(E_m) ≤ (μ(E_m)+ε)/t′; let ε → 0, m → ∞ and t′ → t. ∎

## 1. R1

**Lower bound at every point.** Let z = x+λy with x ∈ C_a, y ∈ C_b, and r > 0 small. If |x′−x| ≤ r/2 and |y′−y| ≤ r/(2λ), then |x′+λy′−z| ≤ r. Hence ν^λ(B(z,r)) ≥ μ_a(B(x,r/2))·μ_b(B(y,r/(2λ))). For x ∈ C_a and 0 < ρ < 1 let n ≥ 1 be minimal with a^n ≤ ρ. The interval of generation n that contains x has length a^n ≤ ρ, so it lies in B(x,ρ), and μ_a(B(x,ρ)) ≥ 2^{−n} = (a^n)^{d_a} = ½(a^{n−1})^{d_a} > ½ρ^{d_a}. In the same way μ_b(B(y,ρ)) > ½ρ^{d_b} for y ∈ C_b and ρ < 1. So for small r

  ν^λ(B(z,r)) ≥ ¼(r/2)^{d_a}(r/(2λ))^{d_b} = 4^{−1−s}λ^{−d_b}(2r)^s,

and Θ^s_*(ν^λ,z) ≥ t₀ := 4^{−1−s}λ^{−d_b} for every z ∈ K_λ. This is the second claim of R1.

**Measurability.** (λ,z) ↦ ν^λ(B(z,r)) = η{(x′,y′) : |x′+λy′−z| ≤ r} is upper semicontinuous, because the set {(λ,z,x′,y′) : |x′+λy′−z| ≤ r} is closed. By right-continuity in r the lower limit may be taken over rational r. So Θ^s_*(ν^λ,z) is a Borel function of (λ,z).

**The formula.** Fix λ and write ν = ν^λ, Θ = Θ^s_*(ν,·). Let B be Borel, ε > 0, t_j = (1+ε)^jt₀ and E_j = {z ∈ K_λ∩B : t_j ≤ Θ(z) < t_{j+1}}, j ≥ 0, E_∞ = {z ∈ K_λ∩B : Θ(z) = ∞}. These are disjoint Borel sets with union K_λ∩B. By Lemma 0, P^s(E_j) ≤ ν(E_j)/t_j, and P^s(E_∞) ≤ ν(E_∞)/t for every t > 0, so P^s(E_∞) = 0. By [P, Lemma 2.3], ν(E_j) ≤ t_{j+1}P^s(E_j). So P^s(E_j) and ∫_{E_j}dν/Θ both lie in [ν(E_j)/t_{j+1}, ν(E_j)/t_j]; they both vanish if ν(E_j) = 0, and otherwise their quotient is between (1+ε)^{−1} and 1+ε. Summation over j, countable additivity of P^s on Borel sets and ν(ℝ∖K_λ) = 0 give

  (1+ε)^{−1}∫_B dν/Θ ≤ P^s(K_λ∩B) ≤ (1+ε)∫_B dν/Θ.

Let ε → 0. In particular P^s(K_λ) = ∫dν^λ/Θ > 0 if and only if ν^λ{Θ < ∞} > 0. **R1 is valid** (for every s > 0, no hypothesis on s is used). ∎

## 2. R2

By R1 with λ = 1, P^s(C_a+C_b) = 0 if and only if Θ^s_*(ν,z) = ∞ for ν-almost every z, i.e. if and only if Θ^s_*(ν,Π(p)) = ∞ for η-almost every p. It is therefore enough to show for each p:

(2.1)  Θ^s_*(ν,Π(p)) = ∞ ⟺ lim_{n→∞}M_n(p) = ∞.

If Θ^s_* = ∞, then ν(B(Π(p),a^n))/(2a^n)^s → ∞, and M_n(p) ≥ a^{−ns}ν(B(Π(p),a^n)) → ∞ by [P, (4.3)]. Conversely let M_n(p) → ∞. For 3a^n ≤ r ≤ 3a^{n−1}, ν(B(Π(p),r))/(2r)^s ≥ ν(B(Π(p),3a^n))/(6a^{n−1})^s ≥ a^s·½M_n(p)/6^s → ∞. ∎

(The proof of (4.3): a rectangle Q ∈ 𝒬_n has mass 2^{−n−k(n)} = (a^n)^{d_a}(b^{k(n)})^{d_b} ∈ (½a^{ns},a^{ns}], because ba^n < b^{k(n)} ≤ a^n; and Π(Q) is an interval of length ≤ 2a^n. If Π(Q) meets B(Π(p),a^n), it is counted in M_n(p), so ν(B(Π(p),a^n)) ≤ a^{ns}M_n(p). If Q is counted, Π(Q) ⊂ B(Π(p),3a^n), so ν(B(Π(p),3a^n)) ≥ ½a^{ns}M_n(p).) For s = 1 both sides of R2 hold, because P^1(C_a+C_b) = 0 by [P, Proposition B]. **R2 is valid.**

## 3. R3

Assume s < 1 and α = log a/log b ∉ ℚ. For λ > 0 and a pair (ω,τ) of digit sequences put

  h(λ,ω,τ) = λ^{d_b}·Θ^s_*(ν^λ, x(ω)+λy(τ)) ∈ [4^{−1−s}, ∞].

h is Borel on (0,∞)×{0,1}^ℕ×{0,1}^ℕ (Section 1). By R1, for a given λ: P^s⌊K_λ = c·ν^λ with a constant c ∈ (0,∞) if and only if h(λ,·) = λ^{d_b}/c for η-almost every (ω,τ). So the first part of R3 is equivalent to: **h is almost everywhere equal to a constant H* ∈ [4^{−1−s},∞)** (with respect to dλ⊗η); then F* = 1/H*.

### 3.1 Finiteness for almost every λ

**Lemma 1.** For 0 < λ₁ < λ₂ there is C < ∞ with ∫_{λ₁}^{λ₂}C_{ν^λ}(r)dλ ≤ Cr^s for 0 < r ≤ 1.

*Proof.* By Tonelli's theorem the integral is E[|{λ ∈ [λ₁,λ₂] : |A+λB| ≤ r}|]. B ≠ 0 almost surely, and for B ≠ 0 the set is an interval of length ≤ min(λ₂−λ₁, 2r/|B|), which is empty unless |A| ≤ r+λ₂|B|. Conditioning on N_B = k and using (F) for B and for A (A is independent of N_B), the integral is at most

  Σ_{k≥0} 2^{−k−1}·min(λ₂−λ₁, 2r/((1−2b)b^k))·((r+λ₂b^k)/(1−2a))^{d_a}.

Let k_r = min{k : b^k ≤ r}. For k ≥ k_r the k-th term is ≤ 2^{−k−1}(λ₂−λ₁)((1+λ₂)r/(1−2a))^{d_a}, and Σ_{k≥k_r}2^{−k−1} = 2^{−k_r} = (b^{k_r})^{d_b} ≤ r^{d_b}; so these terms add up to ≤ Cr^s. For k < k_r we have b^k > r, and the term is ≤ C·2^{−k}rb^{−k}(b^k)^{d_a} = C·r·b^{−k(1−s)}, since 2^{−k} = b^{kd_b}. As s < 1 and b^{k_r−1} > r, Σ_{k<k_r}b^{−k(1−s)} ≤ r^{−(1−s)}/(1−b^{1−s}). So these terms add up to ≤ Cr^s. ∎

By Fatou's lemma ∫_{λ₁}^{λ₂} liminf_i 2^{is}C_{ν^λ}(2^{−i})dλ < ∞ (λ ↦ C_{ν^λ}(r) is upper semicontinuous, so measurable). So for almost every λ, liminf_i 2^{is}C_{ν^λ}(2^{−i}) < ∞, and by Fatou's lemma again

  ∫Θ^s_*(ν^λ,z)dν^λ(z) ≤ liminf_i ∫ν^λ(B(z,2^{−i}))(2^{1−i})^{−s}dν^λ(z) = 2^{−s}liminf_i 2^{is}C_{ν^λ}(2^{−i}) < ∞.

Hence **for almost every λ, h(λ,·) < ∞ η-almost everywhere.** (With R1: P^s(K_λ) > 0 for almost every λ; this is the projection theorem of Peres, Simon and Solomyak in this case, [P, Remark 5.8].)

### 3.2 h decreases along the two shifts

**Lemma 2.** For all λ, ω, τ: h(λ,ω,τ) ≥ h(λ/a,σω,τ) and h(λ,ω,τ) ≥ h(λb,ω,στ).

*Proof.* Let z = x(ω)+λy(τ). Since X = (1−a)ω₀+aX₁ with X₁ ~ μ_a independent of ω₀, X+λY = (1−a)ω₀+a(X₁+(λ/a)Y), so ν^λ = ½Σ_{i=0,1}T_iν^{λ/a} with T_i(w) = (1−a)i+aw. The point z′ = x(σω)+(λ/a)y(τ) satisfies T_{ω₀}(z′) = z, and T_{ω₀}^{−1}B(z,r) = B(z′,r/a). So ν^λ(B(z,r)) ≥ ½ν^{λ/a}(B(z′,r/a)), and Θ^s_*(ν^λ,z) ≥ ½a^{−s}Θ^s_*(ν^{λ/a},z′). Multiply by λ^{d_b} = a^{d_b}(λ/a)^{d_b}: h(λ,ω,τ) ≥ ½a^{−s+d_b}h(λ/a,σω,τ) = h(λ/a,σω,τ), because a^{−d_a} = 2.
Similarly Y = (1−b)τ₀+bY₁, so ν^λ = ½Σ_i(ν^{λb} translated by λ(1−b)i), and z = λ(1−b)τ₀+z″ with z″ = x(ω)+λb·y(στ). So Θ^s_*(ν^λ,z) ≥ ½Θ^s_*(ν^{λb},z″) and h(λ,ω,τ) ≥ ½b^{−d_b}h(λb,ω,στ) = h(λb,ω,στ). ∎

Iterating, for all i,j ≥ 0 and all (λ,ω,τ):

(3.1)  h(λ,ω,τ) ≥ h(λb^ja^{−i}, σ^iω, σ^jτ).

### 3.3 For almost every λ, h(λ,·) is constant almost everywhere

Let m = (dλ/λ)⊗η on (0,∞)×{0,1}^ℕ×{0,1}^ℕ. Since α ∉ ℚ, there are i_n, j_n → ∞ with ρ_n := b^{j_n}a^{−i_n} → 1 (log ρ_n = i_nℓ_a−j_nℓ_b, and |i−j/α| can be made arbitrarily small with i, j arbitrarily large, by Dirichlet's theorem). Only this property is used in this subsection. Fix c ∈ ℚ, let D = {h ≥ c} and δ(λ) = η{(ω,τ) : (λ,ω,τ) ∈ D}, and let D_n = {(λ,ω,τ) : (λρ_n,σ^{i_n}ω,σ^{j_n}τ) ∈ D}. By (3.1), D_n ⊂ D.

**Claim.** 1_{D_n} → δ(λ) weakly* in L^∞(m). *Proof.* The functions 1_{D_n} are bounded by 1, so it is enough to test with 1_{I×C×C′}, where I ⊂ (0,∞) is a compact interval and C, C′ are cylinders of lengths l, l′ (finite linear combinations of these functions are dense in L¹(m)). If i_n ≥ l and j_n ≥ l′, then under η the first l digits of ω are independent of σ^{i_n}ω, which has the fair Bernoulli law, and the same holds for τ. So ∫1_{D_n}1_{I×C×C′}dm = η(C×C′)∫_Iδ(λρ_n)dλ/λ = η(C×C′)∫_{ρ_nI}δ(λ)dλ/λ → η(C×C′)∫_Iδ(λ)dλ/λ. ∎

Since 1_{D_n} ≤ 1_D, the weak* limit satisfies δ(λ) ≤ 1_D(λ,ω,τ) for m-almost every (λ,ω,τ). So for almost every λ with δ(λ) > 0, (λ,ω,τ) ∈ D for η-almost every (ω,τ), i.e. δ(λ) = 1. Hence for almost every λ and all c ∈ ℚ, η{h(λ,·) ≥ c} ∈ {0,1}; so h(λ,·) is η-almost everywhere equal to a constant H(λ). By 3.1, H(λ) < ∞ for almost every λ.

### 3.4 H is constant almost everywhere

For almost every λ, h(λ,·) = H(λ) and h(λ/a,·) = H(λ/a) η-almost everywhere. As (σω,τ) has the law η, Lemma 2 gives H(λ) ≥ H(λ/a) for almost every λ; in the same way H(λ) ≥ H(λb). With G(t) = H(e^t): G(t) ≥ G(t+iℓ_a−jℓ_b) for all i,j ≥ 0 and almost every t. The set {iℓ_a−jℓ_b : i,j ≥ 0} is dense in ℝ because ℓ_a/ℓ_b = α is irrational. Let θ ∈ ℝ and θ_n → θ with θ_n in this set. For each M, min(G,M)(· + θ_n) → min(G,M)(· + θ) in L¹_loc, so min(G,M)(t) ≥ min(G,M)(t+θ) for almost every t; let M → ∞: G(t) ≥ G(t+θ) for almost every t, for every θ ∈ ℝ. Using this for θ and −θ, G(t) = G(t+θ) for almost every t, for every θ; so G is almost everywhere equal to a constant H*. As H < ∞ almost everywhere and h ≥ 4^{−1−s}, H* ∈ [4^{−1−s},∞).

With F* = 1/H* ∈ (0,4^{1+s}], for almost every λ: Θ^s_*(ν^λ,z) = λ^{−d_b}/F* for ν^λ-almost every z (ν^λ is the image of η), and R1 gives P^s⌊K_λ = F*λ^{d_b}ν^λ and P^s(K_λ) = F*λ^{d_b}. F* depends only on a and b.

### 3.5 The exceptional set

Let N = {λ > 0 : P^s(K_λ) = 0}. |N| = 0 by the above. K_λ = ∪_{i=0,1}((1−a)i+aK_{λ/a}) and K_λ = ∪_{i=0,1}(λ(1−b)i+K_{λb}), so by monotonicity, scaling and translation invariance of P^s: a^sP^s(K_{λ/a}) ≤ P^s(K_λ) ≤ 2a^sP^s(K_{λ/a}) and P^s(K_{λb}) ≤ P^s(K_λ) ≤ 2P^s(K_{λb}). So λ ∈ N ⟺ λ/a ∈ N ⟺ λb ∈ N, and N is invariant under λ ↦ λa^ib^j, i,j ∈ ℤ. If λ₀ ∈ N, then N contains {λ₀a^ib^j}, which is dense in (0,∞) because {i log a+j log b} is dense in ℝ. So N is empty or dense. **R3 is valid.** ∎

### 3.6 Role of the hypotheses; rational α

s < 1 is used only in 3.1 (finiteness). Section 3.3 uses only that there are i_n, j_n → ∞ with b^{j_n}a^{−i_n} → 1. Such sequences exist for every α: if α = p/q in lowest terms, then a^q = b^p, and i_n = nq, j_n = np give b^{j_n}a^{−i_n} = 1. So **for all a, b with s < 1 and for almost every λ > 0 there is F(λ) ∈ (0,4^{1+s}] with P^s⌊K_λ = F(λ)λ^{d_b}ν^λ.** The irrationality of α is used in 3.4 (F does not depend on λ) and in the last step of 3.5 (N is empty or dense). For α = p/q the argument of 3.4 gives only F(λe^θ) = F(λ) for almost every λ, where θ = ℓ_a/p = ℓ_b/q, because {iℓ_a−jℓ_b : i,j ≥ 0} = θℤ in this case.

## 4. R4

Fix a ∈ (0,½). For a compact interval I = [β₁,β₂] ⊂ (0,b*) let σ₊ = d_a+d_{β₂} < 1, d₊ = d_{β₂}, c₁ = 1−2β₂, and let m ≥ 4/c₁ be an integer. For b ∈ I let ν_b = μ_a*(μ_b∘S_{b^m}^{−1}), the natural measure of C_a+b^mC_b ⊂ C_a+C_b, s(b) = d_a+d_b. As in [P, §5], C_{ν_b}(r) = P(|A+b^mB_b| ≤ r), where the digits of A and of B_b do not depend on b.

### 4.1 Transversality ([P, Lemmas 5.3 and 5.4], with proofs)

Fix digits of A and of B_b with A ≠ 0 and N_B = k < ∞, and put φ(b) = A+b^mB_b for b ∈ I.

(T1) φ is strictly monotone on I and |φ′(b)| ≥ (m+k)|b^mB_b|.

(T2) If 0 < r ≤ |A|/2, then S = {b ∈ I : |φ(b)| ≤ r} is an interval (possibly empty), |S| ≤ 4r/((m+k)|A|) ≤ 4r/(c₁(m+k)|A|), and S ⊂ T_k(A) := {b ∈ I : ½|A| ≤ b^{m+k} ≤ C₃|A|}, C₃ = 3/(2c₁).

*Proof.* b^mB_b = b^{m+k}g(b) with g(b) = (1−b)Σ_{i≥0}ε_ib^i, ε₀ = ±1 and ε_i ∈ {−1,0,1}. Hence 1 ≥ |g(b)| ≥ 1−2b ≥ c₁, g has the sign of ε₀, and |g′(b)| ≤ Σ_{i≥0}b^i+(1−b)Σ_{i≥1}ib^{i−1} = 2/(1−b), so b|g′(b)| ≤ 2. Now φ′(b) = b^{m+k−1}((m+k)g(b)+bg′(b)) and (m+k)|g(b)| ≥ mc₁ ≥ 4 ≥ 2b|g′(b)|. So the bracket has the sign of ε₀ and modulus at least ½(m+k)|g(b)|. As 2b ≤ 1, |φ′(b)| ≥ (m+k)|b^mB_b|/(2b) ≥ (m+k)|b^mB_b|. This is (T1), and it shows that S is an interval. For b ∈ S, |b^mB_b| lies between |A|−r ≥ ½|A| and |A|+r ≤ (3/2)|A|. So |φ′| ≥ ½(m+k)|A| on S, and φ(S) ⊂ [−r,r] gives |S| ≤ 4r/((m+k)|A|). Finally b^{m+k} ≥ |b^mB_b| ≥ ½|A| and c₁b^{m+k} ≤ |b^mB_b| ≤ (3/2)|A| on S. ∎

If b ∈ T_k(A), then b^k ≤ C₂|A| with C₂ = 3/(2c₁β₁^m) ≥ 1, and so, since 2^{−k} = (b^k)^{d_b} and d_b ≤ d₊,

(4.1)  2^{−k}r^{−s(b)} = r^{−d_a}(b^k/r)^{d_b} ≤ r^{−d_a}(C₂|A|/r)^{d₊} for b ∈ T_k(A), |A| ≥ 2r.

### 4.2 The local count

**Lemma 3.** There are Λ₀, C₅, C₆′ depending only on a, I, m such that for every interval J ⊂ I and every A with |A| ≤ e^{−Λ₀}, with Λ = log(1/|A|),

  Σ_{k≥0 : T_k(A)∩J ≠ ∅} 1/(m+k) ≤ C₆′|J| + C₅/Λ.

*Proof.* Let J = [γ₁,γ₂] (closing J only enlarges the sum), ℓ_i′ = log(1/γ_i), ℓ_i = log(1/β_i); ℓ₁ ≥ ℓ₁′ ≥ ℓ₂′ ≥ ℓ₂ > 0. If b ∈ T_k(A)∩J and N = m+k, then N log(1/b) ∈ [Λ−log C₃, Λ+log 2], so N₀ := (Λ−log C₃)/ℓ₁′ ≤ N ≤ N₁ := (Λ+log 2)/ℓ₂′. Take Λ₀ ≥ 2log C₃+2mℓ₁; for Λ ≥ Λ₀, N₀ ≥ Λ/(2ℓ₁) ≥ m. The sum of 1/N over the integers N in [N₀,N₁] is at most 1/N₀+log⁺(N₁/N₀). Here 1/N₀ ≤ 2ℓ₁/Λ, and

  log(N₁/N₀) = log(1+(log 2+log C₃)/(Λ−log C₃)) + log(ℓ₁′/ℓ₂′) ≤ 2log(2C₃)/Λ + (ℓ₁′−ℓ₂′)/ℓ₂′,

and ℓ₁′−ℓ₂′ = log(γ₂/γ₁) ≤ (γ₂−γ₁)/γ₁ ≤ |J|/β₁. So the claim holds with C₆′ = 1/(β₁ℓ₂) and C₅ = 2ℓ₁+2log(2C₃). ∎

(T3) *(cf. [P, Lemma 5.5])* There is C₄ = C₄(I,m) such that Σ_{k≥0 : T_k(A) ≠ ∅}1/(m+k) ≤ C₄ whenever 0 < |A| ≤ 1. For |A| ≤ e^{−Λ₀} this is Lemma 3 with J = I. For |A| > e^{−Λ₀}, T_k(A) ≠ ∅ implies β₂^{m+k} ≥ ½|A|, so (m+k)ℓ₂ ≤ Λ₀+log 2; there are boundedly many such k, and each term is ≤ 1/m.

### 4.3 The local average bound

**Proposition 4.** There is K = K(a,I,m) such that for every interval J ⊂ I with |J| > 0

  limsup_{r→0} ∫_J r^{−s(b)}C_{ν_b}(r)db ≤ K|J|.

*Proof.* By Tonelli's theorem the integral is Φ₁+Φ₂, the contributions of |A| < 2r and of |A| ≥ 2r to E∫_J1{|A+b^mB_b| ≤ r}r^{−s(b)}db.

*Φ₁.* If |A| < 2r and |A+b^mB_b| ≤ r, then b^m(1−2b)b^{N_B} ≤ b^m|B_b| < 3r. By independence and (F), for each b ∈ I the probability of this event is at most (2r/(1−2a))^{d_a}·(3r/(c₁b^m))^{d_b} (P(b^{N_B} ≤ t) ≤ t^{d_b} for t > 0, as in (F)). So Φ₁ ≤ (2/(1−2a))·(3/(c₁β₁^m))·|J| =: K₁|J| (both bases are ≥ 1 and both exponents are ≤ 1).

*Φ₂.* Fix the digits of A with |A| ≥ 2r and condition on N_B = k (probability 2^{−k−1}). By (T2) the set of b ∈ J with |A+b^mB_b| ≤ r is contained in T_k(A)∩J and has length ≤ 4r/(c₁(m+k)|A|), and (4.1) bounds 2^{−k}r^{−s(b)} there. So

  Φ₂ ≤ (2C₂^{d₊}/c₁)·E[1{|A| ≥ 2r}·r^{−d_a}(r/|A|)^{1−d₊}·Σ_J(A)], Σ_J(A) = Σ_{k : T_k(A)∩J ≠ ∅}1/(m+k).

By Lemma 3 and (T3), Σ_J(A) ≤ C₆′|J| + C₅/log(1/|A|) if |A| ≤ e^{−Λ₀}, and Σ_J(A) ≤ C₄ otherwise. Let W(r) = 1{|A| ≥ 2r}·r^{−d_a}(r/|A|)^{1−d₊}. By (F), with j = N_A and P(N_A = j) = 2^{−j−1} = ½a^{jd_a}, and since |A| ≥ 2r forces a^j ≥ 2r, i.e. j ≤ j_r := ⌊log(1/(2r))/ℓ_a⌋,

  E[W(r)·ψ] ≤ ½(1−2a)^{−1}r^{1−σ₊}Σ_{j≤j_r}q^j·sup{ψ(A) : N_A = j}, q = a^{−(1−σ₊)} > 1,

for every nonnegative function ψ of A. With ψ = 1 the sum is ≤ q^{j_r}/(1−q^{−1}) and q^{j_r} ≤ (2r)^{−(1−σ₊)}, so E[W(r)] ≤ C₇ := 1/(2(1−2a)(1−a^{1−σ₊})). With ψ = 1{|A| > e^{−Λ₀}}: only boundedly many j contribute, so the expectation is O(r^{1−σ₊}) → 0. With ψ = 1{|A| ≤ e^{−Λ₀}}/log(1/|A|): on N_A = j, log(1/|A|) ≥ jℓ_a, so ψ ≤ C/(j+1), and Σ_{j≤j_r}q^j/(j+1) ≤ Cq^{j_r}/(j_r+1) (split at j_r/2); so the expectation is O(1/log(1/r)) → 0. Therefore

  limsup_{r→0}Φ₂ ≤ (2C₂^{d₊}/c₁)·C₇·C₆′·|J|. ∎

### 4.4 Category

Let I be as above and K from Proposition 4. For n ≥ 1 let O_n = {b ∈ int I : a^{−ns(b)}C_{ν_b}(a^n) < 2K+1}. b ↦ C_{ν_b}(a^n) = P(|A+b^mB_b| ≤ a^n) is upper semicontinuous (b ↦ A+b^mB_b is continuous for every choice of digits; reverse Fatou lemma), and b ↦ a^{−ns(b)} is continuous. So O_n is open. Let U_N = ∪_{n≥N}O_n.

*U_N is dense in I.* Let J ⊂ int I be an open interval. By Proposition 4 there is n ≥ N with ∫_Ja^{−ns(b)}C_{ν_b}(a^n)db ≤ (K+½)|J|. By Chebyshev's inequality the set of b ∈ J with a^{−ns(b)}C_{ν_b}(a^n) ≥ 2K+1 has measure ≤ (K+½)|J|/(2K+1) = |J|/2 < |J|. So O_n∩J ≠ ∅.

By Baire's theorem G_I = ∩_NU_N is a dense G_δ in int I. If b ∈ G_I, then a^{−ns(b)}C_{ν_b}(a^n) < 2K+1 for infinitely many n, so liminf_{r→0}r^{−s(b)}C_{ν_b}(r) < ∞, and [P, Lemma 4.1(i)] gives P^{s(b)}(C_a+b^mC_b) > 0. Since C_a+b^mC_b ⊂ C_a+C_b, P^{s(b)}(C_a+C_b) > 0.

*All of (0,b*).* Let x_i (i ∈ ℤ) be increasing with x_i → 0 as i → −∞ and x_i → b* as i → ∞, I_i = [x_i,x_{i+1}] and m_i ≥ 4/(1−2x_{i+1}). The sets G_{I_i} ⊂ (x_i,x_{i+1}) are G_δ and dense in these disjoint intervals. If G_{I_i} = ∩_NU_{i,N} with U_{i,N} ⊂ (x_i,x_{i+1}) open, then G := ∪_iG_{I_i} = ∩_N∪_iU_{i,N} (a point of the right side lies in only one of the intervals), so G is a G_δ; it is dense in (0,b*). For b ∈ G, P^{d_a+d_b}(C_a+C_b) > 0. **R4 is valid.** ∎

*Remark.* [P, Theorem A] gives P^s(C_a+C_b) > 0 for Lebesgue-almost every b; this does not imply R4, because a set of full measure can be meagre. What is new here is the bound K|J| of Proposition 4 with K independent of J: the bound of [P, Theorem 5.1] for an interval J is not proportional to |J|. Proposition 4 also gives Theorem A of [P] again.

## 5. R5

Fix a. The map b ↦ α(b) = log a/log b = ℓ_a/log(1/b) is a homeomorphism of (0,b*) onto an open interval. The set of α ∈ ℝ∖ℚ with limsup_{q→∞}q^{−1}log(1/‖qα‖) = ∞ is a dense G_δ in ℝ: it is (ℝ∖ℚ)∩∩_{M,Q≥1}∪_{q≥Q}{α : ‖qα‖ < e^{−Mq}}; the unions are open and contain ℚ (‖qα‖ = 0 for all multiples q of the denominator), and ℝ∖ℚ is a dense G_δ. So its preimage 𝓛 ⊂ (0,b*) is a dense G_δ, and so is G∩𝓛 with G from Section 4. For b ∈ G∩𝓛: α ∉ ℚ and the limsup is ∞ by the definition of 𝓛; sup_na^{−ns}C_ν(a^n) = ∞ by [P, Proposition 6.4]; P^s(C_a+C_b) > 0 because b ∈ G. **R5 is valid.** ∎

(So for a generic b, sup_r r^{−s}C_ν(r) = ∞ for ν = μ_a*μ_b, while liminf_{r→0} r^{−s}C_{ν_b}(r) < ∞ for the natural measure ν_b of the subset C_a+b^mC_b. There is no contradiction: the two measures are different, and the positivity of P^s needs only a finite lower limit.)

## 6. Tests on special cases

Notation: Π_λ(x,y) = x+λy on C_a×C_b.

- *R1 for s > 1.* Then P^s = 0 on ℝ ([P, §2.3]), so R1 says Θ^s_*(ν^λ,z) = ∞ for ν^λ-a.e. z. This is correct: by the differentiation theorem ν^λ(B(z,r))/(2r) has a limit in (0,∞] for ν^λ-a.e. z, hence ν^λ(B(z,r))/(2r)^s → ∞.

- *R1, the convention 1/∞ = 0* is needed: P^s vanishes on {Θ^s_* = ∞}, although ν^λ may give this set full mass (for instance for λ = 1 and α ∈ ℚ).

- *R2 for rational α, checked without R1.* Let α = g/h in lowest terms and ρ = a^h = b^g. Then k(lh) = lg, and the rectangles of 𝒬_{lh} are indexed by l pairs of blocks (u_i,v_i), |u_i| = h, |v_i| = g; I+I′ is the translate of [0,2ρ^l] by Σ_iρ^{i−1}t_{u_i,v_i}. The pairs (1^h,0^g) and (0^h,1^g) have the same translation t = 1−ρ ([P, Remark 3.4]). So if N_l(p) is the number of i ≤ l for which the i-th pair of blocks of the address of p is one of these two, then M_{lh}(p) ≥ 2^{N_l(p)}, and N_l(p) → ∞ for η-a.e. p. For general n take n′ ∈ hℕ minimal with 3a^{n′} ≤ a^n; then n′−n is bounded and (4.3) gives M_n(p) ≥ a^{−ns}ν(B(Π(p),3a^{n′})) ≥ ½a^{(n′−n)s}M_{n′}(p) → ∞. So the right side of R2 holds directly, in agreement with P^s(C_a+C_b) = 0 ([P, Proposition 3.2]).

- *R3, "empty or dense" fails for some rational α.* Let a = b < 1/9, so s = 2d_a < 1. Then 1 ∈ N by [P, Proposition 3.2]. If Π_λ is not injective, then λ = (x′−x)/(y−y′) with x ≠ x′ and y ≠ y′, so λ ∈ ∪_{i∈ℤ}a^iQ, where Q = {|u/v| : u,v ∈ D₀} and D₀ is the compact set of differences of points of C_a whose first digits differ; D₀ ⊂ {1−2a ≤ |t| ≤ 1}. Q is a compact subset of [1−2a,1/(1−2a)] with upper box dimension ≤ 2log 3/log(1/a) < 1. So the union is closed in (0,∞) and has measure zero, hence it is nowhere dense. If λ is outside this union, then K_λ is the union of its four pieces (1−a)(i+λj)+aK_λ, which are disjoint; so ν^λ(B(z,r)) ≤ Cr^s for all z, r, and P^s(K_λ) > 0 by R1. Hence N contains 1 and is nowhere dense. The hypothesis α ∉ ℚ is therefore needed in the last assertion of R3.

- *R3, scaling and overlaps.* For a.e. λ, R3 gives P^s(aK_{λ/a}) = a^sF*(λ/a)^{d_b} = ½F*λ^{d_b} = ½P^s(K_λ), since 2a^{d_a} = 1. So R3 implies that for a.e. λ the two pieces (1−a)i+aK_{λ/a} of K_λ overlap in a P^s-null set. This is true for an independent reason. For fixed p = (x,y) the set of λ for which Π_λ(p) has a second preimage lies in {−(x′−x)/(y′−y) : (x′,y′) ∈ C_a×C_b, y′ ≠ y}. This is a countable union of Lipschitz images of subsets of C_a×C_b, so its dimension is ≤ s < 1 and its measure is 0. By Fubini's theorem, for a.e. λ the point Π_λ(p) has only one preimage for η-a.e. p. So the overlap is ν^λ-null, and P^s-null because P^s⌊K_λ is absolutely continuous with respect to ν^λ by R1.

- *R3, second route to the constancy (s < 1).* By the previous item, for a.e. λ the measures T_0ν^{λ/a} and T_1ν^{λ/a} in the proof of Lemma 2 are mutually singular. By the differentiation theorem the ratio T_{1−i}ν^{λ/a}(B(z,r))/T_iν^{λ/a}(B(z,r)) tends to 0 for T_iν^{λ/a}-a.e. z. So equality holds in the first inequality of Lemma 2 almost everywhere, and in the same way in the second one. Then h is invariant (a.e.) under (λ,ω,τ) ↦ (λ/a,σω,τ) and (λ,ω,τ) ↦ (λb,ω,στ), and the mixing argument of 3.3 with the translation argument of 3.4 gives again that h is constant. This confirms R3 without the use of inequalities between lower densities.

- *R3, symmetry.* K_λ = λ(C_b+λ^{−1}C_a) gives F*(a,b)λ^{d_b} = λ^sF*(b,a)λ^{−d_a}, i.e. F*(a,b) = F*(b,a). So the exponent d_b in R3 is compatible with the exchange of a and b.

- *R4 is not trivial and cannot be strengthened to an open set.* The b with α ∈ ℚ are dense in (0,b*), and P^s(C_a+C_b) = 0 for them ([P, Proposition 3.2]). So the set in R4 has empty interior. Theorem A of [P] (full measure) does not imply R4. At b = b* the statement fails (s = 1, [P, Proposition B]); in accordance with this, the constant K of Proposition 4 tends to ∞ as β₂ → b*, because C₇ contains the factor 1/(1−a^{1−σ₊}).

## 7. Numerical checks (evidence only; no proof depends on them)

One process at a time, low priority. Files in `code_blind_A/`.

1. `density_check.cpp`, output `density_check.out`. ν^λ(B(z,r)) is bracketed by enumeration of rectangles at random points of K_λ, for (a,b) = (0.1,0.13) with λ = 1, 0.6, 1.7, 3.1, 0.37 (s = 0.6408, α = 1.1286…) and for (a,b) = (1/9,1/3) with λ = 1, 1.7, 2.3 (s = 0.9464, α = 2); 508800 balls in all. There is no violation of the lower bound in R1 (smallest quotient density/bound: 1.78), of the two inequalities behind Lemma 2, or of (4.3) for λ = 1.
   Illustration of R3 for (0.1,0.13): the medians over 400 random points of λ^{d_b}·min_r ν^λ(B(z,r))/(2r)^s, r ∈ [a^{14},a^{11}], are 0.257, 0.258, 0.235, 0.227, 0.221 for the five values of λ; for r ∈ [a^8,a^5] they are 0.238, 0.263, 0.217, 0.264, 0.257. They do not grow and do not depend visibly on λ. For (1/9,1/3) and λ = 1, where the lower density is infinite almost everywhere, the medians for r ∈ [a^6,a^3], [a^9,a^6], [a^{12},a^9] are 0.52, 0.95, 1.85. For λ = 1.7 and 2.3 they are 0.55, 0.60, 0.69 and 0.43, 0.48, 0.53; these scales do not decide whether the lower density is finite there.

2. `count_check.py`, output `count_check.out`. Lemma 3: 20000 random (I,m,J,A), no violation, largest quotient sum/bound 0.961. (T1) and (T2): 5000 random configurations, no violation.

3. `local_average.cpp`, output `local_average.out`. Illustration of Proposition 4 with E_n(b) = a^{−ns(b)}C_{ν_b}(a^n), a = 0.1. At b₀ = 0.1 (α = 1, m = 7) the values E_n(b₀) for n = 8, 12, 16, 20 are 150, 759, 3844, 19462: exact overlaps. The sampled averages of E_n over intervals J centred at b₀ with |J| = 0.04, 0.01, 0.0025, 0.0006, 0.00015 all lie between 89 and 257 and do not grow with n. At b₀ = a^{2/3} (α = 3/2, m = 8, n = 8, 12, 16) the averages lie between 236 and 263.

## 8. Literature (searched after the first version)

- *R1 and R2.* Both halves of the density theorem for packing measure are classical (Taylor–Tricot; Mattila's book, Theorems 6.10 and 6.11). R1 is their standard combination for a measure whose lower density is bounded below, and R2 is R1 with an elementary count. No novelty is claimed for them.
- *R3.* Positivity for a.e. λ is the projection theorem of Y. Peres, K. Simon, B. Solomyak, *Self-similar sets of zero Hausdorff measure and positive packing measure*, Israel J. Math. 117 (2000), 353–379. For transversal one-parameter families of self-similar sets, M. Rams, *Generic behavior of iterated function systems with overlaps*, Pacific J. Math. 218 (2005), 173–186, proves for a.e. parameter that the packing measure is positive and equivalent to the natural measure. For a single central Cantor set the exact packing measure and the constant lower density are in I. Garcia, L. Zuberman, *Exact packing measure of central Cantor sets in the line*, J. Math. Anal. Appl. 386 (2012), 801–812, and in arXiv:1612.08895. None of these treats C_a+λC_b with log a/log b irrational beyond positivity. The constancy of the lower density and the formula P^s(K_λ) = F*λ^{d_b} were not found in print.
- *R4 and R5.* The statement for Lebesgue-almost every b is [P, Theorem A]. Baire category results exist for the Hausdorff measure of generic iterated function systems on the line (arXiv:2006.02412: it is zero when the first cylinders overlap), not for packing measure and not for sums of two Cantor sets. No statement like R4 or R5 was found in print.
- *Related.* The question about P^s(C_a+C_b): F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850; dimension of C_a+C_b: Y. Peres, P. Shmerkin, arXiv:0705.2628; packing measure of slices (total dimension > 1): arXiv:1309.3896 and arXiv:1502.05248.

**Literature verdict.** R1, R2: standard. R3: positivity known, the rest not found in print. R4, R5: not found in print. The search was short (web and arXiv); it cannot exclude an unnoticed source.
