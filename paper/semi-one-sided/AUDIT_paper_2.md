# Paper audit 2: `paper/semi-one-sided/main.tex`

**Status: PASS WITH FIXES** (paper auditor 2, 2026-12-08). I re-derived every proof in the paper and found no mathematical error
and no gap. Six local text changes are required, none of which touches a statement or a proof:
- 0 mathematical;
- 2 scope, in `STATUS.md` only: two items are labelled "verified" although the coordinator's verified list does not contain them;
- 3 citation: one wrong section label in `main.tex` l. 197, repeated twice in `STATUS.md`;
- 1 presentation: "Lemma 2.5" names two different lemmas in nine places.

Two further changes are optional.

Audited files:
- `main.tex` (md5 `284332af827ab2a2163b243e764045f0`);
- `main.pdf` (md5 `35274c98e2709d6482f6c3ecb97c709f`, 16 pages);
- `STATUS.md` (md5 `a034daa31ae1a15316f36f558c395127`).

Source: Nazarov's file `data/pdf/arch_paper.tex` (5506 lines, md5 `347f6f8b717c4c5e0c658726c2e49bb3`; `data/src/P005/` does not
exist).

Independence and order of work: `AUDIT_paper_1.md` was not read.
1. I read the paper and the source first and re-derived everything from them (§2).
2. Then I ran numerical spot checks (§8, evidence only).
3. Only then did I compare with `targets/semi-one-sided/AUDIT.md`, `constructor_A.md`, `audit_hostile.md` and
   `blind_reconstruction.md`.

Scripts are in `code_audit2/` (single-threaded, 52 KB).

Conventions: "l." means a line of `main.tex`, and "[Na, l.]" a line of Nazarov's file. Numbering is the PDF numbering:
- Prop. 1.1 (Gaussian);
- Lemmas 2.1 (rearrangement), 2.2 (periodization), 2.3 (conclusion), 2.4 (geometric mean), 2.5 (two disc estimates), 2.6
  (reduction);
- Remark 3.1;
- Prop. 4.1, Lemma 4.2, Prop. 4.3;
- Lemmas 5.1 (Nazarov's step) and 5.2 (block form), Props. 5.3 and 5.4;
- Lemma 6.1 (Euler operator), Remark 6.2, Prop. 6.3;
- Lemma 7.1 (stage), Prop. 7.2, Remark 7.3;
- Prop. 8.1, Remarks 8.2 (lacunary), 8.3 (one step loses a logarithm), 8.4 (false 1/n! strengthening).

## 1. Required fixes

### 1.1 Mathematical

None.

### 1.2 Scope

The paper itself makes no claim about verification status, so only `STATUS.md` is affected. Its table says that "'Verified' refers
to `AUDIT.md`". The coordinator's verdict in `AUDIT.md` lists only these items (constructor numbering): Prop. 2.1, Thm A, Cor.
A.1–A.2, Cor. B.1, Thm D, Cor. D.1–D.2 and Prop. 6.3. Two rows of the table claim more than that.

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | `STATUS.md`, table "Contents and status of the results", Status cell of the row "Lemma 6.1" | The cell reads "verified (constructor Lemma 5.1); NEW". The lemma passed the hostile audit but had no blind reconstruction: the blind file proved Cor. D.1 with its own Lemma M. Under `targets/ROLES.md` it is therefore not "verified". | `hostile audit VALID (constructor Lemma 5.1); not named in the coordinator's verified list; its proof is reused in Theorem D (verified) through Lemma 7.1; re-derived independently in AUDIT_paper_2; NEW` |
| S2 | `STATUS.md`, same table, Status cell of the row "Thm C" | The cell reads "verified (constructor Thm C); NEW". The reason is the same as for S1. | `hostile audit VALID (constructor Thm C); not named in the coordinator's verified list; contained in Corollary D.2 (verified) up to constants, Remark 7.3; re-derived independently in AUDIT_paper_2; NEW` |

### 1.3 Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | `main.tex` l. 197 (§1.5, PDF p. 4), in "Nazarov uses $\prod_j(\cdot-\lambda_j)$ in \cite[\S2.5, l.~2934--2945]{Na}" | Lines 2934–2945 of the cited file are in the introduction to Chapter 3, not in §2.5. Chapter 3 starts at [Na, l. 2905], and §2.5 occupies [Na, l. 2673–2903]. The content is described correctly: the operator ∏(· − λ_j) annihilates exponential polynomials. | Replace `\cite[\S2.5, l.~2934--2945]{Na}` by `\cite[Ch.~3, l.~2934--2945]{Na}` |
| C2 | `STATUS.md`, bullet "Literature tags", sub-bullet on Lemma 6.1 | "cites Nazarov's ∏(· − λ_j) in §2.5 (lines 2934–2945)": the same error. | `cites Nazarov's ∏(· − λ_j) in the introduction to Ch. 3 (lines 2934–2945)` |
| C3 | `STATUS.md`, "References", list of lines used in [Na] | "the annihilation by ∏(· − λ_j) in §2.5 (2934–2945)": the same error. | `the annihilation by ∏(· − λ_j) in the introduction to Ch. 3 (2934–2945)` |

### 1.4 Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | `main.tex` l. 406, 537, 610, 663 (twice), 674, 681, 685 (twice) | Each bare "Lemma~2.5" here means Nazarov's Lemma 2.5. But the paper's own Lemma 2.5 (two estimates in the disc, `\label{lem:half}`) prints with the same number and is cited as "Lemma 2.5" at l. 334, 353, 376, 414, 523, 595 and 675. The clash is visible twice. First, the "block form of Lemma 2.5" (l. 406, PDF p. 8) is proved with "Lemma 2.5(ii)" (l. 414), which is a different lemma. Second, consecutive list items say "For fixed n, by Lemma 2.5" (Nazarov's, l. 674) and "Lemmas 2.4 and 2.5(ii)" (the paper's, l. 675). | Replace each bare `Lemma~2.5` by `Nazarov's Lemma~2.5`, that is: l. 406 `\begin{lemma}[block form of Nazarov's Lemma~2.5]`; l. 537 `the proof of Nazarov's Lemma~2.5 pays`; l. 610 `is the loss in Nazarov's Lemma~2.5.`; l. 663 `is the coefficient $c_{n'}$ in Nazarov's Lemma~2.5` and `The corollary to Nazarov's Lemma~2.5`; l. 674 `\item For fixed $n$, by Nazarov's Lemma~2.5.`; l. 681 `which is no better than Nazarov's Lemma~2.5.`; l. 685 `the factor $1+\log\frac1G$ in Nazarov's Lemma~2.5` and `the bound $e(1+\log\frac1G)G$ of Nazarov's Lemma~2.5`. Lines 189, 192, 387, 454 and 461 already say "Nazarov's Lemma~2.5". |

After C1 and P1, rebuild the PDF and update the two md5 values in `STATUS.md`.

### 1.5 Optional

| # | Location | Problem | Suggested text |
|---|---|---|---|
| O1 | `main.tex` l. 641 (Remark 7.3) | "the window in Theorem~C may be enlarged to $\Lambda_k=\max(\Lambda_k,b_k)$ without changing the hypothesis" reads as a reassignment. Corollary D.2 also needs κ ≥ 1 and η < 1, whereas Theorem C allows κ ≥ 0 and η ≤ 1. The claim "contains Theorem C up to the constants" is true. | `the hypothesis of Theorem~C remains true if $\Lambda_k$ is replaced by $\max(\Lambda_k,b_k)$, $\kappa$ by $\max(\kappa,1)$ and $\eta$ by $\min(\eta,\frac12)$` |
| O2 | `STATUS.md`, "References", bullet "Not inspected" | The texts of [Hv] and [De] have now been inspected (§6), and both pointers are correct. | Replace the first two sub-bullets by: `the text of [Hv] was inspected by paper audit 2 in the author's preprint of the lecture: §2.2 ("Fast decay of f and f̂ at infinity") describes Dzhrbashyan's "unilaterally sufficient" pairs;` and `the text of [De] was inspected by paper audit 2: §1.6 ("One-directional conditions") contains Theorems 1.6.5 (one-sided Morgan), 1.6.7 (one-sided Hardy) and 1.6.8;` |

## 2. Independent verification of the mathematics

I checked every step, inequality, quantifier and constant. The list below records what was checked and the key computations.

### 2.1 The question, the quotations and the reformulation
- **The quotation (l. 73–83).** It matches [Na, l. 2339–2365] word for word.
  - "§4" and "§5" are §2.4 (l. 2382) and §2.5 (l. 2673).
  - "Theorem 2.3" is printed as Corollary 2.3 [Na, l. 2116–2127], with the constants 130 and 66.
  - The definition of majorizing in distribution is [Na, l. 2100–2111].
  - I searched the whole file: there is no proof of the "1 + ε" remark, as the paper says (l. 85).
- **Lemma 2.1.**
  - (i): if y > Φ(t), then d(y) ≤ t, so f\* ≤ Φ.
  - (ii): E is taken between {|f| > y₀} and {|f| ≥ y₀}. |E| = a is possible because d(y₀) ≤ a ≤ |{|f| ≥ y₀}| < ∞.
  - (iii) is the same argument.
  - Consequently the hypothesis of Theorem 2.4 depends only on α_f and β_f, so Problem Q is the right reformulation.
- **The example with no uniform inequality (l. 98).**
  - The outer function in H²(ℂ₊) exists because log|f| ∈ L¹(dx/(1+x²)) and |f| ∈ L².
  - By Paley–Wiener, with the paper's convention for f̂, f̂ vanishes on ℝ₋, so β_f ≡ 0.
  - α_f(a) ≤ η²∫(1+x²)⁻² = πη²/2, and ‖f‖² ≥ a.

### 2.2 The Gaussian threshold (Prop. 1.1, Remark 3.1)
- f\*(t) = e^{−πt²/4}, so α_f(a) = ∫_a^∞ e^{−πt²/2}, and β_f(b) = τ(b) = ∫_b^∞ e^{−2πt²}.
- With the Mills bound ∫_x^∞ e^{−cs²} ≤ e^{−cx²}/(2cx), and on the ray a = 2b where πa²/2 = 2πb² = πab, one gets
  e^{πab}(α + β) ≤ 3/(4πb) → 0.
- Every C ≤ π fails, because the condition with π implies the condition with C.
- The same computation applies to Thm A (Φ = f\*, Λ = b) and to Cor. A.1 (Ψ = e^{−πt²}, with |f̂(ξ)| = Ψ(|ξ|)).
- Remark 3.1: the choice a/b = √(B/A) gives Aa² = Bb² = √(AB)·ab. For the Gaussian, A = π/4 and B = π, so AB = π²/4. The last
  clause holds because √(AB)·ab = o(ab log ab).

### 2.3 Random periodization, and the passage from distribution majorants to H² coefficients (Lemmas 2.2, 2.3, 2.6)
- **Lemma 2.2.**
  - (a) follows by unfolding: ĝ(m) = ω^{1/2} f̂_E(mω).
  - (b) holds because ω ≤ 1/(2a).
  - (d): the substitution ξ = mεv gives the density ξ/(m²ε) on [mε, 2mε]. Summed over m ≥ 1, the weight at ξ is
    x·Σ_{x/2<m<x} m⁻² ≤ 2 (x = ξ/ε), by Σ_{x/2<m<x} 1/m ≤ 1 [Na, l. 1732]. The maximum of that sum is 1, attained for x ∈ (1, 2).
  - (e) is the same computation.
  - (c): E‖g‖² ≤ 3/8 + 2 = 2.375.
- **Lemma 2.6.**
  - If m ≤ −L−1, then |m|ω ≥ |m|/(4a) > Λ.
  - E X ≤ 2∫_S|f̂_E|² ≤ 4δ, by (2.1).
  - Markov gives P(‖g‖² > 2.4/u) ≤ (2.375/2.4)u < u, so the three bad events have total probability < 2u + u₃ ≤ 1. The
    lattice-point event for the null set Z has probability 0.
  - F = {g = 0} has |F| ≥ ½, every frequency of p is ≥ −D, and ∫_F|h|² = (u/2.4)‖g − p‖² = (u/2.4)X ≤ 5δ/3.
  - The decomposition holds with B̂(L) = (u/2.4)^{1/2} ĝ(0), and the prefactor follows from ω^{−1/2} ≤ 2√a.
  - The head positions lie in [0, D−L−1].
  - The paragraph after the lemma is correct: δ = 0 follows by letting δ ↓ 0, and the bounds are infinite when |Σ_far| = ∞.
- **Lemma 2.3 and the modulation bookkeeping.**
  - Lemma 2.3: f̂_{E_k} → f̂ in L², and a subsequence converges a.e.
  - I recomputed the moved sets in every proof that uses modulation: Thm A, Prop. 4.3, Thm B, Cor. B.1, Prop. 5.4, Thm C, Cor. D.1,
    Cor. D.2 and Prop. 8.1(c).
  - For λ ≥ 0 the smallness integral is an exact translate. For λ < 0 it is taken over (−∞, −Λ_k − |λ|) ∖ Σ ⊂ (−∞, −Λ_k) ∖ Σ.
  - The far measure is preserved or decreases. The only exception is the added interval [−λ, 0) in Prop. 5.4 and Prop. 8.1(c), which
    costs |λ| = O(1).

### 2.4 Two disc estimates and Theorem A (Lemmas 2.4, 2.5, 4.2; Props. 4.1, 4.3; Thm A; Cors. A.1, A.2)
- **Lemma 2.4.** Apply Jensen on F and on T∖F; the entropy term is at most log 2. In the second claim, the weighted mean of
  1 + 1/ν and 1 + 1/(1−ν) equals 3.
- **Lemma 2.5.**
  - For |w| ≤ ½, P_w ∈ [⅓, 3].
  - ∫log⁺|h| ≤ 1/(2e), from log x ≤ x²/(2e).
  - e^{4/(3e)} = 1.63314.
- **Prop. 4.1.** The constant is 2√9.6·e^{4/(3e)}·2^{1/6}(5/3)^{1/12} = 11.854 < 11.9.
- **Where 48 log 2 comes from.** The cost is 2^{4aΛ}. The gain is δ^{1/12}: G ≤ √2ρ^{1/2} with ρ² = 5δ/3, followed by the cube
  root at radius ½. So the proof needs C/12 > 4 log 2.
- **Thm A, Cor. A.1, Cor. A.2.**
  - In Thm A the windows are Λ_k + λ (tail τ(Λ_k)) and Λ_k (tail τ(Λ_k + |λ|) ≤ τ(Λ_k)).
  - Cor. A.1 uses τ(b) ≤ Ψ_b².
  - Cor. A.2 applies Thm A with the constant C/κ, and the factor max(1, K) is harmless.
- **Lemma 4.2.** Apply Jensen to the probability measures P_zχ_F/w and P_zχ_{T∖F}/(1−w), and use w ≥ νP_min.
- **Prop. 4.3.**
  - With ν = ½ the gain is δ^{(1−r)/(4(1+r))}. The coefficient of a_kΛ_k is ((1−r)/(4(1+r)))(c(r) − C).
  - c(½) = 48 log 2, and c(r) = 16(1 + s/2 + s²/3 + …)(2 − s) = 32 + (8/3)s² + O(s³) with s = 1 − r.
  - c(r) > 32 for every r ∈ (0, 1) on a grid.

### 2.5 Nazarov's Lemma 2.5 and where the logarithm enters (Lemmas 5.1, 5.2)
- **The quoted statement.** It matches [Na, l. 2388–2396]. The remark that the list may include positions with zero coefficients is
  correct: the induction applies the step at the lowest listed position and never divides by a coefficient.
- **Lemma 5.1.**
  - (i): the kernel has modulus equal to the Poisson kernel at rz [Na, l. 2427–2446].
  - (ii): with t = 2/(N+1), μ_N/2 = (1 − t/2)(1 − t)^{1/t−1}. Re-deriving the series gives log(μ_N/2) = −1 + Σ_{j≥2} t^j
    (1/(j(j+1)) − 1/(j2^j)): the coefficient of t vanishes, and the others are ≥ 0 because 2^j ≥ j + 1. Hence μ_N ≥ 2/e, and
    μ_N → 2/e, so 2/e is sharp.
  - (iii): write Φ_r h = (Φ_r u + (Φ_rφ)u_r)e^{φ_r}. Since (1−r²)|2ζ/(ζ−rz)²| = 2P_{rz}(ζ), we get ‖Φ_rφ‖₁ ≤ 2‖φ₁‖₁, and
    ‖φ₁‖₁ = 2∫φ₁⁺ − ∫φ₁ ≤ 1/e + log(1/G).
- **Where the logarithm enters: step (iii).**
  - Removing one head term means differentiating the outer factor e^φ, with φ = 𝓗[log max(|h|, β)].
  - The L¹ norm of the derivative is proportional to ‖log max(|h|, β)‖₁, which is at least log(1/G).
  - So each step multiplies the admissible geometric mean by 2(1 + log 1/G), and n steps give (1 + log 1/G)^n.
  - With n ≍ ab head terms, beating this loss requires log(1/G) ≳ ab log ab. That is the factor log ab in Theorem 2.4.
  - Remark 8.3 shows that a single step must lose a logarithm (§2.9).
- **Lemma 5.2.** By induction: G ≤ G′ ≤ 2(1 + log 1/G)G, so log(1/G′) ≤ log(1/G). The step is applied at N = K + L ≥ 1, and the base
  case is Lemma 2.5(ii).
- **Nazarov's corollary [Na, l. 2513–2545].** It gives |c_n| ≤ (4en)^n √G for every G, and G ≤ eρ^{1/2} when |F| ≥ ½. Hence
  |c_n| ≤ (4en)^n e ρ^{1/4}; this is used in Prop. 8.1(b).

### 2.6 The far part: Prop. 5.3, Theorem B, the constant 64 + ε in Corollary B.1, and Prop. 5.4 (16 + ε)
- **Prop. 5.3.**
  - G_δ = √2(5/3)^{1/4}δ^{1/4} = 1.6069 δ^{1/4}, which is ≤ 1 for δ ≤ 0.15, hence for δ ≤ 1/20.
  - log(1/G_δ) ≤ ¼ log(1/δ).
  - The bracket is ≥ 1, so s may be replaced by 16a|Σ_far|.
  - The constant is 11.861 < 12.
- **The constant 64.**
  - Cor. B.1 has s ≤ 16ab head terms, and log(1/δ_k) ≤ 2Cab log(ab) because δ_k contains the extra term e^{−2Cab log ab}.
  - The loss is [(e/2)(2 + ½ log(1/δ))^{1/3}]^{16ab} = exp((16/3 + o(1))·ab log ab).
  - The gain is δ^{1/12} ≤ exp(−(C/12 + o(1))·ab log ab).
  - So C > 64. The window costs 2^{4a|λ|} = e^{O(a)}.
- **Theorem B.** The same computation with |Σ_far| ≤ σb/log(ab) gives a loss of (16σ/3 + o(1))ab and a window cost of
  4κ log 2·ab, hence C > 48κ log 2 + 64σ. Cor. B.1 is proved directly from Prop. 5.3 and does not use Thm B.
- **Prop. 5.4.**
  - The events are chosen with u = η′/(2(1+η′)) and u₃ = 1/(1+η′), so 2u + u₃ = 1.
  - s ≤ n_k = 4(1+η′)a(b + |λ|).
  - Nazarov's lemma is applied to the list consisting of the head followed by D, D+1, …. The bound e^s(1+ℓ)^sG increases in s.
  - ℓ_k ≥ (C/4)ab log(ab) − 0.648.
  - x ↦ n log(1+x) − x decreases on [n−1, ∞).
  - The resulting bracket is 4(1+η′) − C/4 < 0.
  - The proof is complete, and the result is not used elsewhere.
  - Why it does better than Prop. 5.3: it uses G ≍ δ^{1/4} directly, instead of the cube root at radius ½ in Lemma 5.2.

### 2.7 The Euler-operator lemma and Theorem C (Lemma 6.1, Remark 6.2, Prop. 6.3, Thm C)
- **Step 1.** (log⁺x)^k ≤ (k/(2e))^k x², from the maximum of y^k e^{−2y}. This gives ‖φ₁‖_k ≤ ℓ + k/(2e).
- **Step 2.**
  - First bound: Cauchy's estimate for t ↦ u(rze^t) on |t| < log(1/r), together with log(1/r) ≥ 1 − r.
  - Second bound: the kernel of θφ at radius ϱ has L¹ norm 2ϱ/(1−ϱ²). Then use Cauchy's integral on |t| = R = ½ log(1/r), where
    |rze^t| ≤ r^{1/2}, Minkowski's inequality with rotation invariance, and R^{1−j} ≤ (2/(1−r))^{j−1}.
- **Step 3.**
  - Faà di Bruno's formula holds for the derivation θ.
  - Hölder's inequality is applied with k factors in L^k.
  - The sum of ∏(|B|−1)! over the partitions with k blocks is c(l,k); I checked this by enumerating all set partitions for l ≤ 8.
  - Σ_k c(l,k)x^k = x(x+1)⋯(x+l−1).
  - X = 2(ℓ + (γ+1)d) ≥ 2i, so Σ_l (i!/l!)X^l ≤ 2X^i.
  - (6.4) follows because e_m ≥ 0.
- **Step 4.**
  - p(θ)h = Σ_{k≥N−L} p(k)ĥ(k)z^k, and V̂(L) = r^N p(N)B̂(L).
  - G(e^{φ_r}) = G(e^φ), by the mean value property.
  - For L = 0, use (H1) and (H3).
  - For general L, |e^{φ(rz)}| ≤ e^{4/(3e)}G(e^φ)^{1/3} and |Ψ̃(z)| ≤ 3‖Ψ‖₁ at |z| = ½.
- **Step 5.**
  - The k_j are d distinct integers below N, so N ≥ d and 1 − r = d/(2N) ≤ ½. Then r^{−N} ≤ e^d and p(N) ≥ (ηN)^d.
  - 1 + 2X/d = 5 + 2/e + 4ℓ/d ≤ 5.74 + 4ℓ/d.
  - Constants: 6e^{4/(3e)}3^{1/6} = 11.768 < 11.8 and 4√3 < 7.
  - Absorption: max_ℓ [d log(4ℓ/d) − ϑℓ] = d log(4/(eϑ)), and 5.74 < 16/e ≤ 4/(eϑ).
- **Remark 6.2 (no logarithm per head term).** log(1/ρ) enters only through ℓ/d in A_d(ℓ), and it is absorbed once at the price
  ρ^{−ϑ}.
- **Prop. 6.3.** If M ≠ ∅, then |m| > L, so D = max|m|. Also |m| ≥ ηT/ω ≥ ηD. The constant is 149.39 < 150.
- **Thm C.**
  - λ ≥ 0: Σ_far − λ ⊂ [−T′, −ηT′] with T′ = T_k + λ.
  - λ < 0: the window Λ_k + 2|λ|/η forces ηT_k > 2|λ|, and the far part then lies in [−T_k, −(η/2)T_k].
  - Constants: 384 log(192/η) = 24·16 log(192/η) and 96κ log 2 = 24·4κ log 2.

### 2.8 Multi-scale bookkeeping (Lemma 7.1, Prop. 7.2, Thm D, Cors. D.1, D.2, Remark 7.3)
- **Lemma 7.1.**
  - The new factorization is V = e^{φ′}u′, with the outer function O = exp 𝓗[log⁺|Ψ̃|].
  - φ_r = 𝓗[P_r ∗ φ₁], by the Herglotz representation and Im φ_r(0) = 0.
  - x ↦ (log(e^k + x))^k is concave on [0, ∞): its second derivative has the sign of k − 1 − log(e^k + x) < 0.
  - Jensen then gives ‖log⁺|Ψ̃|‖_k ≤ k + log(1 + R_d). The mean and the positive part are bounded in the same way.
  - So the L^k constant grows by exactly 1 per stage.
- **Prop. 7.2.**
  - Every operation maps z^k to c_k z^{k−κ} with a common shift κ, so relative positions are preserved.
  - Dividing by z^{k₁} is allowed because e^φ has no zeros.
  - Stage i is applied with N = D_i and K the first position of J_{i+1}.
  - γ_i = 1/(2e) + i − 1.
  - R_i ≤ 2(e(2+4i)/η)^{d_i}(1+y_i)^{d_i}, and 1 + R_i ≤ (3/2)·(right-hand side).
  - log(1+y) ≤ ϑ\*y + log(1/ϑ\*), and d_i y_i ≤ ℓ_i.
  - ℓ_i ≤ (1+ϑ\*)^q(ℓ₁ + S) ≤ e^{1/100}(ℓ₁ + S).
  - S ≤ q log 3 + n log(600e q²/η) ≤ n log(1800e q²/η).
  - 3Σ_R ≤ 3.05S + 0.031ℓ₁.
  - The final Cauchy estimate at radius ½ uses Lemma 2.5(i).
  - Constants: 1.9613 < 2, 1/6 − 0.031 > 1/8, 1800e = 4892.9 < 4900.
- **Thm D.**
  - The null set Z removes lattice points that fall in null pieces Σ_far ∩ I_i, so there are at most q nonempty groups.
  - The groups are ordered by increasing position.
  - Within one group |m| > η|m′|, so N − k_j ≥ ηD_i.
  - Constants: 16·3.05 = 48.8 < 49, and 4√9.6·(5/3)^{1/16} = 12.796 < 13.
- **Cor. D.1.**
  - The window b_k + max(λ, 0) keeps the far part in [−Λ(ab)^K, −Λ).
  - q_k = ⌊K log₂(ab)⌋ + 1, and log(9800q_k²) = 2 log log(ab) + O(1).
  - The threshold is C₀ > 1568, while the statement says C₀ > 1600; the line after the proof records this.
- **Cor. D.2.**
  - Once (1−η)Λ_k ≥ |λ|, each η-adic interval is moved into two consecutive ones, and null pieces stay null. So q = 2q₀.
  - Constants: 4·4900 = 19600, 16·49 = 784, and 16·4 log 2 = 64 log 2.
  - The hypothesis Λ_k ≥ b_k is what makes (1−η)Λ_k ≥ |λ| hold eventually.
- **Remark 7.3.** [−T, −ηT] has the same multiplicative length as the half-open intervals I_i, so it meets at most two of them. The
  wording is the subject of O1.

### 2.9 Section 8: Statement (L\*), Prop. 8.1, the list of known cases, Remarks 8.2–8.4
- **Statement (L\*).** It is stated for n ≥ 1, and the paper notes the counterexample at n = 0 (h ≡ 1, N = 0).
- **Prop. 8.1(a).** In the converse, n′ = ⌊ℓ/A⌋ ≥ n and e^ε ≤ e^{2εn}.
- **Prop. 8.1(b).** It uses Nazarov's corollary (§2.5) with n′ ≤ n, by monotonicity. The case ρ = 1 is trivial.
  ρ^{1/8} ≤ (4en)^{−n} is the same as log(1/ρ) ≥ 8n log(4en).
- **Prop. 8.1(c): (L\*) for n ≥ 1 implies Q5.**
  - (L\*) is applied with n = max(s, 1), and C^{max(s,1)} ≤ C^{s+1}.
  - δ_k > 0 thanks to the added e^{−2C_Qab}.
  - The proof needs (ϑ/2)C_Q > 16 log C, that is C_Q > 32 log C/ϑ, which becomes 64A via (a).
- **The list after Prop. 8.1.**
  - Fixed n: by Nazarov's lemma, with constants that depend on n.
  - Dense heads: 2^n e^{4/(3e)} 2^{1/6} ρ^{1/6} = 1.833·2^n ρ^{1/6} ≤ 4^n ρ^{1/6}.
  - One scale: 7·32/η = 224/η, with ϑ = ¼.
  - q groups: 2(4900q²/η)^{3.05}, with ϑ = ⅛.
- **Remark 8.2.** p(N) = 2^{n(n+1)/2}. Since k_j ≥ N/2 ≥ 2^n, the bound (6.4) is at least 2·2^{n²}.
- **Remark 8.3.**
  - ‖h‖² = 1 and h(0) = G.
  - h′(0) = 2h(0)∫ζ̄ log|h|, and ∫_{A₀}ζ̄ = 1/π.
  - Hence |ĥ(1)| = (4G/π)(log(1/G) + K), and the ratio to Nazarov's bound tends to 4/(πe).
  - The example forces ϑ < ½.
- **Remark 8.4.** G = N^{−1/2} because 1 − z^N and 1 − z are outer with value 1 at 0. The limit includes the factor C^{N−1}.
- **The heuristic** at the end of §8 is labelled "not a proof".

## 3. Items beyond the verified list (`STATUS.md` items 1–10 and the BEYOND rows)
| Item | Verdict |
|---|---|
| 1. Lemma 4.2, Prop. 4.3 (C > 32) | Complete proof in the paper; re-derived (§2.4). The paper labels it as not used elsewhere. |
| 2. Prop. 5.4 (C > 16) | Complete proof; re-derived (§2.6). |
| 3. Thm B | Complete proof; re-derived (§2.6). Cor. B.1 does not depend on it. |
| 4. Lemma 2.6: parameters (u, u₃, Z, \|Σ_far\| < ∞, δ > 0) and the paragraph on δ = 0 | Correct (§2.3). |
| 5. The example with no uniform inequality, π/2 | Correct (§2.1). |
| 6. Remark 8.3 and ϑ < ½ | Proved in full in the remark (§2.9). |
| 7. Remark 8.4 | Correct (§2.9). |
| 8. Remark 3.1, last clause; the sentence on the sharpness of Morgan's constant | Correct. The remark is at [Na, l. 2159–2168], and b₂(2) = 2π sin(π/2)/(√2·√2) = π from [Na, l. 2151–2155]. |
| 9. Prop. 8.1(c) with n = max(s, 1) and the extra term e^{−2C_Qab} | Correct (§2.9). |
| 10. The pointer [Hv, §2.2] | Now checked; correct (§6). |
| Thm C and Lemma 6.1 (labelled "verified" in `STATUS.md`, see S1 and S2) | Re-derived (§2.7). |

The constructor items that `STATUS.md` does not label "verified" are Lemmas 5.2 and 7.1, and Props. 5.3, 6.3 and 7.2. I re-derived
all of them.

The blind file's extra claims are not claimed in the paper:
- C₀ > 16 in Cor. D.1 (the blind's Lemmas E and M). Remark 7.3 says "we do not claim this here".
- 8 log C/ϑ in P5. Prop. 8.1(c) has 32 log C/ϑ.

## 4. The nine hostile-audit fixes (`audit_hostile.md` §6)
| Fix | Where in the paper | Status |
|---|---|---|
| 1. The identity for μ_N | Proof of Lemma 5.1(ii), l. 399–403 | Built in; re-derived. |
| 2. (L\*) for n ≥ 1 | Statement (L\*) in §1.3 and the remark after it; Prop. 8.1(c) with n = max(s, 1) | Built in. |
| 3. Every δ above the defining quantity | Props. 4.1, 5.3 (δ ≤ 1/20), 6.3, Thm D, Lemma 2.6; the paragraph on δ = 0 | Built in. |
| 4. The 1/n! claim with C^{N−1} | Remark 8.4 | Built in. |
| 5. Wording of the numerics and the caveat that A > π is needed | The paper contains no numerics. (L\*_A) is stated with an unspecified A, which is consistent with the caveat. | Not applicable. |
| 6. Cor. D.1: q ≤ K log₂(ab) + 1, and 1568 | Proof of Cor. D.1 and the line after it | Built in (no +2 is needed because the window moves with λ). |
| 7. Cor. D.2: far measure ≤ b_k | Proof of Cor. D.2 | Built in. |
| 8. (L\*\*) with n′ | (L\*\*) is not in the paper; the analogous n′ ≤ n step is in Prop. 8.1(b) | Not applicable. |
| 9. Rates other than e^{Cab} | Each proof does its own final arithmetic | Built in. |

## 5. Scope and novelty
- **Partial answer.** The abstract ("this paper gives a partial answer"), §1.6 ("We do not answer Problem Q") and §9 ("Problem Q
  remains open") all say so. No overclaim was found in the abstract, the introduction or the summary.
- **Abstract.** "Boundedly many dyadic scales" is the case η = ½ of Cor. D.2, and it is equivalent up to constants. The abstract
  states 64 + ε, the doubly verified constant. §9 also mentions C > 16 (Prop. 5.4), which is proved in full. Both are correct.
- **Theorem A.** Its low novelty is stated in §1.5 and in §9, and the classical analogues are credited:
  - Morgan's part (B), with Nazarov's sharpness remark;
  - Dzhrbashyan's one-sided theorems [Hv, §2.2];
  - Demange's one-sided Hardy and Morgan theorems [De, §1.6];
  - the half-plane log-integral theorem [Ga, Ch. II].
- **Cor. B.1** is described as only making the constant explicit and smaller.
- **Lemma 6.1 and Theorems C, D with Corollaries D.1, D.2** are claimed as "new as far as we can tell", and annihilation by
  polynomials in a differential operator is credited as classical. The pointer for that credit is fixed by C1.
- **Not claimed:**
  - the hostile auditor's sketch giving C > π² in Theorem A (the paper says only that the best constant lies in [π, 32] and "another
    method may give a better constant");
  - Nazarov's 1 + ε, which is open question 3;
  - the blind file's improved constants.
- **"No improvement of the logarithmic factor has been published".** This agrees with the openness checks in `NOTE.md`. My own web
  search found only pointwise one-sided principles (Phragmén–Lindelöf and Bargmann-transform arguments) and the 2026 lecture notes
  already listed in `NOTE.md`. None treats distribution majorants.

## 6. Citations (downloads to /tmp only)
| Ref | Identifier checked | Bibliographic data | Cited statement or pointer |
|---|---|---|---|
| [Na] | Zbl 0822.42001 (zbMATH) | Title correct. Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), no. 4, 663–717: correct. No DOI is registered for the translation (bibliographic search). The archived URL in the entry was downloaded to /tmp and is byte-identical to `data/pdf/arch_paper.tex` (md5 `347f6f8b…`). The file is dated 28/DEC/1992 (l. 330). | Correct: l. 1732; §2.1 with Lemma 2.1 and Prop. 2.2; l. 2100–2111; l. 2116–2127; l. 2140–2168, 2150–2168, 2159–2168 (Morgan, part (B), sharpness remark); l. 2339–2365 (verbatim); l. 2388–2396; l. 2420–2511, 2427–2446, 2461–2505; l. 2513–2545; l. 2550–2632. **l. 2934–2945 is in Ch. 3, not §2.5 (C1).** |
| [Mo] | doi:10.1112/jlms/s1-9.3.187 | J. London Math. Soc. 9 (1934), no. 3, 187–192: correct. | Part (B) with the sharp constant, as quoted in [Na, l. 2140–2168]: correct. |
| [Ha] | doi:10.1112/jlms/s1-8.3.227 | J. London Math. Soc. 8 (1933), no. 3, 227–231: correct. | Hardy's theorem (classical). |
| [Hö] | doi:10.1007/BF02384339 | Ark. Mat. 29 (1991), 237–240: correct. | Beurling's theorem: correct. |
| [HJ] | doi:10.1007/978-3-642-78377-7 | Ergebnisse (3) 28, 1994: correct. | Cited as a survey. |
| [FBM] | doi:10.1090/bull/1729 | Bull. Amer. Math. Soc. 58 (2021), no. 3, 357–375: correct. | Cited as a survey. |
| [Hv] | doi:10.1007/978-94-010-0662-0_1 | NATO Sci. Ser. II 33, 2001, 3–29: correct. | Correct: §2.2, "Fast decay of f and f̂ at infinity", describes Dzhrbashyan's "unilaterally sufficient" pairs. Read in the author's preprint of the lecture (open copy: https://nato-us.org/analysis2000/papers/havin.pdf); the published chapter is not openly accessible. |
| [De] | doi:10.24033/msmf.431; Zbl 1211.42010 | Mém. Soc. Math. Fr. (N.S.) 119 (2009): correct. The registry's volume field reads "1", which is a metadata artifact; zbMATH and the memoir itself give no. 119. | Correct: §1.6, "One-directional conditions", contains Thm 1.6.5 (one-sided Morgan for tempered distributions), Thm 1.6.7 (one-sided Hardy) and Thm 1.6.8 (critical case). The memoir also calls Nazarov's result "a one-sided uncertainty principle". Full text read from the open digital library copy, saved in /tmp. |
| [Ga] | doi:10.1007/0-387-49763-3 | GTM 236, revised first edition, 2007: correct. | Ch. II is "H^p Spaces" (table of contents). (H1)–(H3) and the half-plane log-integral theorem are standard material of that chapter; the text itself was not inspected. |
| [Co] | doi:10.1007/978-94-010-2196-8 | Reidel, 1974: correct. | Bell polynomials and Stirling numbers of the first kind (standard). The identity used was checked by brute force for l ≤ 8. |
| [Mal] | arXiv:2310.20188 | Title and author (B. Malman) correct; v1 31 Oct 2023, v2 26 Nov 2023. There is no journal reference, zbMATH lists it as a preprint, and no published version was found. | Spectral clumping under one-sided decay: matches the abstract. |

## 7. Hygiene
- **Build.** I built a copy in /tmp with three pdflatex passes. The log has no warnings, no undefined references and no over- or
  underfull boxes; the only matches for "warning" and "Rerun" are package descriptions. The result has 16 pages, and the text of the
  rebuilt PDF is identical to the text of the committed PDF.
- **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 49) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 5).
  pdfinfo shows Author = "Curated by Paata Ivanisvili", with Creator and Producer empty. There is no affiliation, address or e-mail.
- **Acknowledgment (l. 707).** It is identical, character for character, to the mandated sentence (not reproduced here).
- **Names.** A case-insensitive search of `main.tex`, `STATUS.md` and `code/` for company and AI-lab names finds only the mandated
  acknowledgment.
- **md5.** The values in `STATUS.md` match `main.tex` and `main.pdf`. They must be updated after C1 and P1.
- **The paper's own script.** I reran `code/check_constants.py` from a /tmp copy: 44/44 checks pass, and the output is identical to
  the committed `check_constants_output.txt`.
- **Downloads.** All third-party downloads (Nazarov's archived file, the memoir, the registry records) are in /tmp only.

## 8. Numerics (evidence only; `code_audit2/`, single-threaded)
| Script | What it checks | Result |
|---|---|---|
| `a1_constants.py` | Every explicit constant of the paper, with mpmath at 40 digits: 43 checks, including min μ_N → 2/e, c(r) > 32, the offset 0.648 and the absorption maxima. | All OK. |
| `a2_examples.py` | (1) The Gaussian on the ray a = 2b, with exact erfc, for b = 1, 2, 4, 8, 16. (2) Remark 8.3, with the outer function computed by FFT. (3) Remark 8.4 for N = 5, 50, 500. (4) ∫(1+x²)⁻² = π/2. (5) The Stirling identity, by enumerating set partitions (l ≤ 8). | (1) The bound 3/(4πb) holds. (2) ‖h‖² = 1, \|ĥ(1)\| equals the formula, and the ratio to Nazarov's bound is 0.229, 0.337, 0.405, 0.440 for y = 1, 3, 8, 20, increasing toward 4/(πe) = 0.468. (3) G = N^{−1/2}. (4) Correct. (5) Holds. |
| `a3_extremal_qcqp.py` | The maximum M(ρ) of \|ĥ(N)\| over polynomials h on the head ∪ {N, …, M_max}, subject to ‖h‖ ≤ 1 and ∫_F\|h\|² ≤ ρ², computed exactly through the two-constraint dual. F is the half circle or a random union of 16 arcs, and ρ = 10⁻², 10⁻⁶. Polynomials lie in H², so any M(ρ) above a proved bound would refute it. Compared with Lemma 6.1(i), Lemma 5.2 (L = 0), Nazarov's Lemma 2.5 with G = min(1, √2ρ^{1/2}), and Prop. 7.2 (L = 0). Also random tests of Lemmas 2.4 and 4.2. | Over 24 cases the largest ratios are 0.018, 0.353, 0.482 and 1.2·10⁻¹² (all < 1). The random tests found no violations. |
| `a4_periodization.py` | Lemma 2.2(c)–(e) by quadrature in v, for f a normalized modulated Gaussian, E = [−a/2, a/2], a = 1, 2, 4. | All pass. |

## Re-review of revision 1

**Verdict: PASS** (paper auditor 2, 2026-12-08). No required fix remains.

Reviewed: `REVISIONS.md`; the revised `main.tex` (md5 df86c0547260a22048075401f5919e22, 747 lines), `main.pdf` (md5
7057deef818de5d876541f81bdec5947, 16 pp.) and `STATUS.md` (md5 275a108eff57720688130cb79bb4c31a). The baseline is the audited first
draft: my /tmp copy of its `main.tex` (md5 284332af…) and, read from the previous commit, its `main.pdf` (md5 35274c98…) and
`STATUS.md` (md5 a034daa3…). `AUDIT_paper_1.md` was not read.

### R1. My required fixes
| Fix | Where | Finding |
|---|---|---|
| C1 | `main.tex` l. 197 | Now `\cite[introduction to Ch.~3, l.~2934--2945]{Na}`, merged with the text of audit 1. It contains "Ch.~3" and is more precise than my text: Chapter 3 begins at [Na, l. 2905] and its §3.1 at l. 3062, so l. 2934–2945 lie in the introduction of the chapter. Correct. |
| C2, C3 | `STATUS.md`, "Literature tags" and "References" | My exact replacement texts. Correct. |
| P1 | `main.tex` l. 406, 537, 610, 663 (twice), 674, 681, 685 (twice) | All nine read "Nazarov's Lemma~2.5". No bare "Lemma~2.5" is left: the 14 occurrences of "Nazarov's Lemma~2.5" are the 5 earlier ones and the 9 new ones. The paper's own Lemma 2.5 is cited only through `\ref{lem:half}`. Correct. |
| S1, S2 | `STATUS.md`, table of results, rows "Lemma 6.1" and "Thm C" | The status cells carry my exact texts ("hostile audit VALID …; not named in the coordinator's verified list; …"). The new item 11 of the list of statements beyond the verified list explains the relabelling, consistently. Correct. |
| md5 | `STATUS.md` | Updated; see R4. |

### R2. The other changes
- **Proposition 5.3 for δ > 0, and the paragraph after Lemma 2.6 (audit 1, M1a and M1b).** I confirm the error found by audit 1, which
  my first report missed (§2.3 above calls the paragraph correct). The first draft said that the bounds of Propositions 4.1, 5.3, 6.3
  and Theorem D increase with δ. For Proposition 5.3 this is false. With s = 16a|Σ_far|, the derivative in δ of the logarithm of its
  bound is (1/δ)(1/12 − s/(6(2 + ½ log(1/δ)))), which is negative for s > 1 + ¼ log(1/δ), for example for every s > 1.75 at
  δ = 1/20 (also checked numerically). No result was affected: Proposition 5.3 is applied only in Theorem B (l. 443) and Corollary
  B.1 (l. 451), with δ_k > 0, since δ_k contains e^{−2Ca_kb_k}, respectively e^{−2Ca_kb_k log(a_kb_k)}. The revision is correct.
  Proposition 5.3 now assumes δ > 0 (l. 424), and the new paragraph (l. 300) is true. In Propositions 4.1 and 6.3 and in Theorem D, a
  hypothesis that holds with δ = 0 holds with every δ ∈ (0, ½]. The bounds 12√a 2^{4aΛ}δ^{1/12},
  150√a 2^{4aΛ}(96/η)^{16a|Σ_far|}δ^{1/24} and 13√a 2^{4aΛ}(4900q²/η)^{49a|Σ_far|}δ^{1/16} tend to 0 as δ → 0. If Σ_far has infinite
  measure, the bounds of Propositions 5.3 and 6.3 and of Theorem D are infinite.
- **§9, second sentence (audit 1, S1; l. 696).** The sentence now reads "Our arguments need the logarithmic factor … only for the part
  of the spectral mass … that is spread over many distance scales". This is accurate. It claims less than the earlier "We have shown
  that … comes only from …", which suggested a lower bound that the paper does not prove. The next sentence, which is unchanged,
  lists the proved cases.
- **The range 2513–2546 (audit 1, C2; l. 663 and `STATUS.md`).** Correct. The inequality |c_n| ≤ (4en)^n eρ^{1/4} that Proposition
  8.1(b) uses is at [Na, l. 2546]. My first report accepted 2513–2545 (§2.5 and §6 above), a range that leaves out this line.
- **Optional items.** None of them changes content, and each is correct.
  - Audit 1, P1 (l. 99): η is renamed ε, and the example now ends "; let ε → 0.". The letter ε is local to the example, and
    α_f(a) ≤ (π/2)ε².
  - Audit 1, P2 (l. 189): "for n = 0, N = 0, h ≡ 1, |F| = ½ and ρ = 2^{−1/2} the inequality fails". This is true: ∫_F |h|² = ½ = ρ²,
    while |ĥ(0)| = 1 > C⁰ρ^ϑ for every ϑ > 0.
  - Audit 1, P3 (l. 387): "reads:" becomes "states:".
  - Audit 1, P4 (l. 197): the range is now 2151–2168. Line 2150 of [Na] is blank, and part (B) starts at l. 2151. The earlier range
    2150–2168, which my §6 accepted, also contained part (B).
  - My O2 (`STATUS.md`): applied with my texts.
  - My O1 (Remark 7.3) was not taken. That is acceptable: the claim of the remark is true, as stated in §1.5 above.

### R3. Nothing else changed
- The two versions of `main.tex` both have 747 lines. `diff` finds exactly 14 changed lines: 99, 189, 197, 300, 387, 406, 424, 537,
  610, 663, 674, 681, 685 and 696. All of them are listed in `REVISIONS.md`, and a word-level diff of these lines shows only the edits
  in R1 and R2.
- No statement of a theorem, lemma, proposition or corollary changes, and no constant changes, apart from the hypothesis δ > 0 in
  Proposition 5.3.
- The labels of the 28 numbered results are identical in the old and new PDF text.
- The title, the author line, the acknowledgment line (l. 707) and `code/` are unchanged.
- A word-level diff of the old and new PDF text shows only these passages, apart from artefacts of reflowed lines.

### R4. Build, md5 and hygiene
- **Build.** I built a fresh /tmp copy of `main.tex` with three pdflatex passes (exit code 0). The log has no warnings, no undefined
  references or citations, no over- or underfull boxes and no rerun request. The result has 16 pp., and the text of the rebuilt PDF
  is identical to the text of the committed `main.pdf`.
- **PDF metadata.** pdfinfo gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- **md5.** `main.tex` is df86c0547260a22048075401f5919e22 and `main.pdf` is 7057deef818de5d876541f81bdec5947. These equal the values
  in `STATUS.md`, where each appears twice, and in `REVISIONS.md`.
- **Names.** A case-insensitive search of `main.tex`, `STATUS.md` and `REVISIONS.md` for company and AI-lab names finds only the
  mandated acknowledgment (l. 707), which is unchanged.
- **Directory.** No auxiliary files are in the paper directory.

### R5. Remaining required fixes
None.

One optional bookkeeping item. `STATUS.md` l. 127–128 says that both audits found every item correct "except the justification in
the paragraph after Lemma 2.6 (item 4), which was wrong for Proposition 5.3". Only audit 1 found this. A precise version:
"…, which was wrong for Proposition 5.3 (found by audit 1; audit 2 had accepted it and confirms the correction in its re-review); it
is corrected in revision 1 (1-M1a, 1-M1b)."
