# Paper audit 1 — paper/semi-one-sided (N134)

**Status: PASS WITH FIXES**

I checked every proof line by line, including the constants, and found no mathematical error that affects any stated result.
Four small fixes are required:

- one false justification in the remark after Lemma 2.6 (Proposition 5.3's bound is not increasing in δ, and it is undefined at
  δ = 0);
- one sentence in §9 that reads as a stronger claim than what is proved;
- two wrong line or section pointers to Nazarov's source.

Every item beyond the coordinator's verified list (STATUS.md items 1–10) checks out, apart from that one remark. This includes
Proposition 4.3 (C > 32) and Proposition 5.4 (C > 16), which come from the blind reconstruction and were never hostile-audited; I
checked them step by step. The paper is correctly scoped as PARTIAL. All references exist and say what the paper attributes to
them. Hygiene passes.

Audited files:

- `paper/semi-one-sided/main.tex`, md5 284332af827ab2a2163b243e764045f0;
- `paper/semi-one-sided/main.pdf`, md5 35274c98e2709d6482f6c3ecb97c709f;
- `paper/semi-one-sided/STATUS.md`.

Both md5 values match STATUS.md. Scope was taken from `targets/semi-one-sided/AUDIT.md`, `NOTE.md`, `constructor_A.md`,
`audit_hostile.md` and `blind_reconstruction.md`, and the standards from `targets/ROLES.md`. The source of [Na] is
`data/pdf/arch_paper.tex` (5506 lines, md5 347f6f8b717c4c5e0c658726c2e49bb3). It is byte-identical to the archived copy cited
in the bibliography, which I downloaded to /tmp and compared. I did not open the other paper audit or its code folder.

## Required fixes

Line numbers refer to `main.tex` at the md5 above. Each replacement is exact LaTeX.

### Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1a | l. 424, statement of Proposition 5.3 | The bound contains log(1/δ), so it is undefined for δ = 0, which the statement allows. It is only ever applied with δ > 0 (Theorem B and Corollary B.1 add e^{−2Cab} to δ_k). | Replace `\le\delta\le\frac1{20}$. Then` by `\le\delta\le\frac1{20}$, $\delta>0$. Then` |
| M1b | l. 300, paragraph after Lemma 2.6 | The paragraph says the bounds of Propositions 4.1, 5.3, 6.3 and Theorem D "increase with δ". This is false for Proposition 5.3. With s = 16a·meas(Σ_far), the logarithm of that bound has derivative of the sign of 12 + 3 log(1/δ) − 12s, so the bound decreases in δ when log(1/δ) < 4s − 4. For example, with s = 10 the log-bound is 9.21 at δ = 10⁻⁶ and 6.99 at δ = 1/20 (`code_audit1/check_audit1.py`). The conclusion survives for the other three results, where the bounds are powers of δ, but the stated reason is wrong for Proposition 5.3. | Replace the whole paragraph by: `In Propositions~\ref{prop:near}, \ref{prop:far} and \ref{prop:onescale} and in Theorem~D below, the bounds are trivial if $\Sf$ has infinite measure. Proposition~\ref{prop:far} is stated only for $\delta>0$. In the other three results, if the hypothesis holds with $\delta=0$, then it holds with every $\delta\in(0,\frac12]$, and the bounds tend to $0$ as $\delta\to0$; so the case $\delta=0$ follows from the case $\delta>0$. In the proofs we assume $\delta>0$ and that $\Sf$ has finite measure.` |

### Scope

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | l. 696, §9, second sentence | "We have shown that the logarithmic factor … comes only from the part of the spectral mass … spread over many distance scales" can be read as a proved statement about where the logarithm is needed. Problem Q is open; what is proved is that the arguments of the paper need the logarithm only there. The next sentence ("More precisely, …") is accurate. | Replace `We have shown that the logarithmic factor in \cite[Theorem~2.4]{Na} comes only from the part of the spectral mass of $\hat f$ on $\Rm$ that is spread over many distance scales.` by `Our arguments need the logarithmic factor in \cite[Theorem~2.4]{Na} only for the part of the spectral mass of $\hat f$ on $\Rm$ that is spread over many distance scales.` |

### Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | l. 197, §1.5 (credit for annihilation by a polynomial) | Lines 2934–2945 of the source lie in the introduction to Chapter 3 ("Functions with nearly linear dependent small shifts and the Zygmund theorem", header at lines 2904–2908), not in §2.5, which runs from line 2673 to line 2903. The content is correct: Π(·−λ_j) annihilates the Fourier transform of an exponential polynomial (l. 2934–2937). | Replace `\cite[\S2.5, l.~2934--2945]{Na}` by `\cite[introduction to Ch.~3, l.~2934--2945]{Na}` |
| C2 | l. 663, proof of Proposition 8.1(b) | The bound used, \|c_n\| ≤ (4en)^n e ρ^{1/4}, is stated on line 2546 of the source, just outside the cited range. The corollary is at l. 2513–2526 and the remark at l. 2528–2546. | Replace `\cite[l.~2513--2545]{Na}` by `\cite[l.~2513--2546]{Na}` |

### Presentation

No presentation fix is required. The optional suggestions below are not needed for PASS.

- **P1** (l. 99, §1.2 example). The letter η is reused later as the scale ratio, and the limit is left implicit. Suggestion: write
  `$|f(x)|=\eps/(1+x^2)$` and `\frac\pi2\eps^2`, and end the sentence with `; let $\eps\to0$.`
- **P2** (l. 189). The n = 0 counterexample should name F and ρ. Suggestion:
  `for $n=0$, $N=0$, $h\equiv1$, $|F|=\frac12$ and $\rho=2^{-1/2}$ the inequality fails.`
- **P3** (l. 387). The italic quotation after "reads:" paraphrases the definition of G(f); the source has
  `$G(f)\defeq\exp\int_{\BT}\log|f|\,d\mu$ be the geometric mean of $|f|$ over the unit circumference $\BT$` (l. 2392–2394). Either
  quote it exactly or replace "reads:" by "states:".
- **P4** (l. 197). Part (B) of Morgan's theorem starts at l. 2151, and l. 2150 is blank. Suggestion: `l.~2151--2168`.
- **P5** (abstract). The abstract says "64 + ε", while Proposition 5.4 gives every C > 16. This under-claims. Proposition 5.4 is now
  verified (see Details §3), so the coordinator may write "$16+\varepsilon$" if wished.

### Follow-up in STATUS.md (not part of the paper)

- STATUS.md l. 65 and l. 153 repeat the C1 error ("§2.5 (lines 2934–2945)"). STATUS.md l. 151 repeats the C2 range (2513–2545).
- After the fixes, update the md5 values at STATUS.md l. 22 and l. 186, and the description of item 4 (the remark after Lemma 2.6).

## Details

### 1. Mathematics, proof by proof

Every proof was read against its statement, and every constant was recomputed. The paper's script `code/check_constants.py`
passes 44/44. My independent script `code_audit1/check_audit1.py` passes all of its checks.

| Item | Verdict | What was checked |
|---|---|---|
| Prop 1.1 (Gaussian threshold) | correct | f\* = e^{−πt²/4}; α_f(a) ≤ e^{−πa²/2}/(πa); β_f = τ ≤ e^{−2πb²}/(4πb); on a = 2b the sum times e^{πab} is at most 3/(4πb) → 0; the transfer to Theorem A and Cor A.1 uses Φ = f\*, Λ = b. |
| §1.2 example (no uniform inequality) | correct | Outer function in the upper half-plane with the given modulus lies in H², so the transform vanishes on R₋; ∫(1+x²)^{−2} = π/2; ‖f‖² ≥ a; the limit η → 0 is implicit (P1). |
| Lemma 2.1 | correct | (i) via d(y) ≤ t; (ii) equality sets between {\|f\| > y₀} and {\|f\| ≥ y₀}; (iii) same. |
| Lemma 2.2 | correct | Unfolding; support ≤ ωa ≤ ½; weights Σ_{x/2<m<x} 1/m ≤ 1 (source l. 1732) and x Σ m^{−2} ≤ 2; m = 0 term ≤ 3/8; 2.375 < 2.4. |
| Lemma 2.3, modulation | correct | L² convergence gives an a.e. subsequence; the transform of f^{(λ)} is the transform of f shifted by λ. |
| Lemma 2.4 | correct | Jensen on F and its complement; second claim via max(\|h\|², β²) ≤ \|h\|² + ρ² and the weighted mean 3. |
| Lemma 2.5 | correct | Poisson kernel in [⅓, 3] on \|w\| ≤ ½; ∫ log⁺\|h\| ≤ 1/(2e); e^{4/(3e)} = 1.6331. |
| Lemma 2.6 (reduction) | correct | See item 4 of §3. |
| Remark after Lemma 2.6 | conclusion correct, reason wrong | Fix M1. |
| Remark 3.1 | correct | a/b = √(B/A) gives Aa² = Bb² = √(AB)ab; AB = π²/4 for the Gaussian; min(Aa², Bb²) ≤ √(AB)ab = o(ab log ab). |
| Prop 4.1 | correct | 2√9.6 · e^{4/(3e)} · 2^{1/6} · (5/3)^{1/12} = 11.854 < 11.9; L ≤ 4aΛ. |
| Theorem A | correct | Tails τ(Λ_k) for λ ≥ 0 (window Λ_k + λ) and τ(Λ_k + \|λ\|) for λ < 0; C/12 > 4 log 2 ⟺ C > 48 log 2. |
| Cor A.1, A.2 | correct | τ(b) ≤ Ψ_b²; constant C/κ with Λ = κb. |
| Lemma 4.2, Prop 4.3 | correct | See item 1 of §3. |
| Lemma 5.1 | correct | Kernel modulus = Poisson kernel (source l. 2427–2446); the identity for log(μ_N/2) (hostile fix 1), with coefficients 1/(j(j+1)) − 1/(j2^j) ≥ 0; (iii): β chosen by continuity, ‖Φ_rφ‖₁ ≤ 2‖φ₁‖₁ ≤ 2(log(1/G) + 1/e), 1 + 2/e < 2 (source l. 2461–2505). |
| Lemma 5.2 | correct | Induction; G ≤ G′ ≤ 2(1 + log(1/G))G; μ_{K+L} ≥ 2/e because K + L ≥ 1. |
| Prop 5.3 | correct for δ > 0 | √2(5/3)^{1/4} = 1.6069 < 1.61; 1.61 · 20^{−1/4} = 0.761 ≤ 1; log(1/G_δ) ≤ ¼ log(1/δ); 2√9.6 · e^{4/(3e)} · 1.61^{1/3} = 11.861 < 12; bracket ≥ 1. Fix M1. |
| Theorem B | correct | See item 3 of §3. |
| Cor B.1 | correct | Far part of measure ≤ b_k (window λ for λ ≥ 0); loss (16/3 + o(1))ab log ab; C/12 > 16/3 ⟺ C > 64. |
| Prop 5.4 | correct | See item 2 of §3. |
| Lemma 6.1 | correct | (log⁺x)^k ≤ (k/(2e))^k x²; Cauchy in t with log(1/r) ≥ 1 − r; the kernel of θφ has L¹ norm 2ϱ/(1−ϱ²); Faà di Bruno with complete Bell polynomials; Σ over partitions with k blocks of Π(\|B\|−1)! is c(l,k); X ≥ 2i so Σ_l (i!/l!)X^l ≤ 2X^i; Ψ bound; r^{−N} ≤ e^d; p(N) ≥ (ηN)^d; 5 + 2/e = 5.736 ≤ 5.74; 6e^{4/(3e)}3^{1/6} = 11.768 < 11.8; absorption (4ℓ/d)^d ≤ (4/(eϑ))^d ρ^{−ϑ}; 5.74 < 16/e; 4√3 = 6.93 < 7. |
| Prop 6.3 | correct | Head positions in [0, (1−η)D] because \|m\|ω ≥ ηT and D ≤ T/ω; 2√9.6 · 23.6 · (5/3)^{1/24} = 149.39 < 150. |
| Theorem C | correct | λ ≥ 0: far part in [−T′, −ηT′]; λ < 0: the window Λ_k + 2\|λ\|/η forces ηT_k > 2\|λ\|, so the shifted far part lies in one (η/2)-scale; coefficient 4κ log 2 + 16 log(192/η) − C/24 gives C > 96κ log 2 + 384 log(192/η). |
| Lemma 7.1 | correct | (log(e^k + x))^k is concave on [0, ∞); Jensen gives the L^k and L¹ bounds k + log(1 + R_d) and log(1 + R_d); P_r preserves the mean and does not increase L^k norms. |
| Prop 7.2 | correct | Common shift keeps relative positions; γ_i = 1/(2e) + i − 1; 1 + R_i ≤ (3/2) · bound; log(1+y) ≤ ϑ\*y + log(1/ϑ\*); (1 + ϑ\*)^q ≤ e^{1/100}; 3qϑ\*e^{1/100} = 0.0303 ≤ 0.031; 2 + 4i ≤ 6q and 3 · 600 = 1800; 1800e = 4892.9 < 4900; 1/6 − 0.031 > 1/8; e^{4/(3e)}3^{1/6} = 1.961 < 2. |
| Theorem D | correct | Null set Z from the null pieces of Σ_far; groups ordered by decreasing i; within a group \|m\| > η\|m′\|, hence N − k_j ≥ ηD_i; n ≤ 16a·meas(Σ_far); 2√9.6 · 2 · (5/3)^{1/16} = 12.796 < 13; 3.05 · 16 = 48.8 < 49. |
| Cor D.1 | correct | Far part in [−Λ(ab)^K, −Λ) for both signs of λ; q_k = ⌊K log₂(ab)⌋ + 1 (hostile fix 6); exponent 98 − C₀/16 < 0; remark "every C₀ > 1568" correct (98 · 16 = 1568). |
| Cor D.2 | correct | A shift by λ moves each point into at most two adjacent intervals once (1−η)Λ_k ≥ \|λ\| (available since Λ_k ≥ b_k → ∞ and η < 1); far measure ≤ b_k (hostile fix 7); C > 64κ log 2 + 784 log(19600 q₀²/η). |
| Remark 7.3 | correct, informal | Theorem C is contained in Cor D.2 (enlarge the window to max(Λ_k, b_k)); the "order 16" remark is explicitly not claimed. |
| Prop 8.1 | correct | See item 9 of §3; (a) both directions with n′ = ⌊ℓ/A⌋ ≥ n; (b) uses source l. 2513–2546 (fix C2) with G(f) ≤ eρ^{1/2}. |
| Proved cases of (L\*) (list after Prop 8.1) | correct | Dense heads: 4^n ρ^{1/6} from e^{4/(3e)}2^{1/6} = 1.833 ≤ 2; one scale: C = 224/η = 7 · 32/η, ϑ = ¼; q groups: C = 2(4900q²/η)^{3.05}, ϑ = ⅛. |
| Remark 8.2 (lacunary head) | correct | p(N) = 2^{n(n+1)/2}; Π k_j ≥ (N/2)^n ≥ 2^{n²} for N ≥ 2^{n+1}; loss ≥ 2^{n(n−1)/2}. |
| Remark 8.3, Remark 8.4 | correct | See items 6 and 7 of §3. |
| Heuristic paragraph (end of §8) | labelled heuristic | Not a claim. |

### 2. Lemma 2.6 parameters (task item 2)

- Points m ≤ −L−1 satisfy |m|ω > Λ, because L + 1 > 4aΛ and ω ≥ 1/(4a).
- E X ≤ 2∫_S |transform of f_E|² ≤ 4δ, by (2.1).
- E #M′ ≤ 4a · meas(Σ_far).
- The first Markov bound is strict: 2.375/2.4 < 1. Hence the failure probability is below 2u + u₃ ≤ 1.
- δ > 0 is needed for the second Markov event. P(mω ∈ Z for some m ≠ 0) = 0 because mω has a density.
- ‖h‖² ≤ (u/2.4)(2.4/u) = 1, and ∫_F |h|² ≤ (u/2.4)(4δ/u) = (5/3)δ.
- The head positions D + m lie in [0, D−L−1].
- |f̂_E(0)| = ω^{−1/2}|ĝ(0)| ≤ 2√(2.4a/u)·|B̂(L)|. With u = u₃ = ¼ this gives 16a · meas(Σ_far) and 2√(9.6a).
- In Proposition 5.4, u = η′/(2(1+η′)) and u₃ = 1/(1+η′), so 2u + u₃ = 1.

### 3. Statements beyond the verified list (STATUS.md items 1–10)

1. **Lemma 4.2 and Proposition 4.3 (C > 32): VERIFIED.**
   - With P_z between (1−r)/(1+r) and (1+r)/(1−r), Jensen for P_zχ_F/w and P_zχ_{T∖F}/(1−w) gives
     2 log|h(z)| ≤ log P_max + w log ρ² + H(w).
   - The binary entropy satisfies H(w) ≤ log 2, and w ≥ νP_min. This gives the two-constants bound; Cauchy gives the
     coefficient bound.
   - In Proposition 4.3 the coefficient of a_kΛ_k is (1−r)/(4(1+r)) · (c(r) − C).
   - c(r) = 32 + Σ_{k≥2} 16(k−1)/(k(k+1)) · (1−r)^k. Hence c(r) > 32, c(r) → 32 and c(½) = 48 log 2. The expansion
     32 + (8/3)(1−r)² + O((1−r)³) is correct.
   - The corollaries follow with Λ = b and with C/κ.
2. **Proposition 5.4 (C > 16): VERIFIED.**
   - δ_k ≤ 2e^{−Cab log ab} for large k.
   - The far part for both signs of λ has measure ≤ b_k + |λ|, and its smallness integral is ≤ Ψ_{b_k}². L = 0.
   - s ≤ n_k = 4(1+η′)a_k(b_k + |λ|).
   - Nazarov's Lemma 2.5 applies with the list "head positions, then D, D+1, …". Zero coefficients are allowed, because the
     source proof never divides by a coefficient (checked at l. 2399–2511).
   - e^s(1+ℓ)^s G increases in s.
   - ℓ_k ≥ (C/4)ab log ab − 0.648. The function x ↦ n log(1+x) − x decreases on [n−1, ∞), and ℓ_k⁰ ≥ n_k − 1 eventually.
   - The bracket 4(1+η′) − C/4 + o(1) is negative when 16(1+η′) < C.
   - The prefactor is 2√(2.4a_k/u) = e^{O(log a_k)}.
3. **Theorem B: VERIFIED.**
   - δ_k contains e^{−2Cab}, so δ_k > 0 and log(1/δ_k) ≤ 2Cab.
   - For λ ≥ 0, the window is Λ_k + λ and the far part is Σ_far − λ. For λ < 0, the window is Λ_k and the far part is
     (Σ_far + |λ|) ∩ (−∞, −Λ_k).
   - In both cases the smallness integral is ≤ ∫ over (−∞, −Λ_k) ∖ Σ_far.
   - The loss is 16σ ab/log(ab) · (log(e/2) + ⅓ log(2 + Cab)) = (16σ/3 + o(1))ab.
   - C/12 > 4κ log 2 + 16σ/3 ⟺ C > 48κ log 2 + 64σ.
   - Corollary B.1 is proved directly from Proposition 5.3 and does not depend on Theorem B.
4. **Lemma 2.6 parametrization and the remark after it: the lemma is VERIFIED (§2 above); the remark needs fix M1.** It also says
   the bounds "are trivial if |Σ_far| = ∞". This holds for Propositions 5.3, 6.3 and Theorem D, and is vacuous for Proposition 4.1,
   which has no Σ_far.
5. **No-uniform-inequality example (§1.2): VERIFIED** (optional wording P1).
6. **Remark 8.3: VERIFIED.**
   - ‖h‖² = ½(e^{−2y} + e^{2K}) = 1, and G = e^{(K−y)/2} ranges over (0, 1).
   - h′(0) = 2h(0)∫ ζ̄ log|h|, and ∫ over A₀ of ζ̄ equals 1/π.
   - |ĥ(1)| = (2G/π)(y+K) = (4G/π)(log(1/G) + K). The ratio to e(1 + log(1/G))G tends to 4/(πe); numerically 0.46834 at
     y = 10⁴.
   - ρ² = ½e^{−2y} gives |ĥ(1)| ≍ ρ^{1/2} log(1/ρ), hence ϑ < ½.
7. **Remark 8.4: VERIFIED.**
   - ‖h‖ = 1, and G(h) = N^{−1/2} because 1 − z^N and 1 − z are outer with value 1 at 0.
   - c_{N−1} = G(h), while (C(1 + ½ log N))^{N−1}/(N−1)! → 0. This is hostile fix 4.
8. **Remark 3.1 last clause and the Morgan sharpness sentence: VERIFIED.**
   - Source l. 2158–2168: the constants b₁, b₂ are best possible.
   - In case (B), an extremal f can be chosen with f(−x) equal to the conjugate of f(x), so it decreases on both sides. This is
     the pointwise analogue of the semi-one-sided setting.
   - b₂(2) = (2π/(√2 · √2)) · sin(π/2) = π.
9. **Proposition 8.1(c): VERIFIED.**
   - The far part (Σ_k − λ) ∪ [−λ, 0) has measure ≤ b_k + λ and smallness integral equal to β_f(b_k). The case λ < 0 is
     analogous.
   - n = max(s, 1) ≤ s + 1 and C ≥ 1, so |ĥ(D)| ≤ C^{s+1}ρ^ϑ.
   - (ϑ/2)C_Q > 16 log C ⟺ C_Q > 32 log C/ϑ.
   - (L\*_A) ⇒ 64A via (a) with C = e^{2ε} and ϑ = ε/A.
10. **[Hv, §2.2] for Dzhrbashyan: VERIFIED.** Havin's survey, §2.2 "Fast decay of f and f̂ at infinity", states that
    Dzhrbashyan obtained a description of "unilaterally sufficient" pairs, those for which f = 0 follows from the inequalities if
    both (or one) of them hold only on the ray (0, +∞).

### 4. The nine hostile-audit fixes

| Fix | Status in the paper |
|---|---|
| 1. Identity for log(μ_N/2) in the step lemma | applied, Lemma 5.1(ii), l. 399–402 |
| 2. (L\*) with n ≥ 1 | applied, l. 186; the n = 0 failure is noted at l. 189 (optional P2) |
| 3. δ at or above the defining quantity | applied, Lemma 2.6 and Props 4.1, 5.3, 6.3, Thm D ("≤ δ ≤ …"); Theorem B says "δ_k is at least the defining quantity" |
| 4. 1/n! counterexample with C^{N−1} | applied, Remark 8.4 |
| 5. Wording of numerics in §8 | not needed: the paper makes no numerical claims about the head problem |
| 6. Cor D.1: q ≤ ⌊K log₂(ab)⌋ + 1, 98, 1568 | applied, l. 616–624 |
| 7. Cor D.2: far measure ≤ b_k | applied, l. 633 |
| 8. (L\*\*) with n′ | not needed: (L\*\*) is not in the paper |
| 9. Final arithmetic per proof | applied: Props 4.1, 5.3, 6.3 and Theorem D each do their own final arithmetic |

The hostile auditor's π² sketch is not claimed. The only π² in the paper is the Gaussian value AB = π²/4 in Remark 3.1, and after
Proposition 4.3 the paper says only that the best constant lies in [π, 32] and that "another method may give a better constant".
The blind file's multi-scale Lemma M (C₀ > 16) and its 8 log C/ϑ are not claimed (Remark 7.3; Prop 8.1(c) has 32 log C/ϑ).

### 5. Scope and novelty

- PARTIAL is stated in the abstract ("this paper gives a partial answer"), in §1.6 ("We do not answer Problem Q") and in §9.
  Problem Q is reduced to (L\*) in the one-directional sense "(L\*) implies Q" (Prop 8.1(c)).
- Theorem A and Cor A.1–A.2 are described as not found stated but of low novelty (l. 197), and Theorem A is "of low novelty" in
  §9. Credits are given to Morgan ([Mo]; the source at l. 2140–2168), to Dzhrbashyan ([Hv, §2.2]) and to Demange ([De, §1.6]).
  This matches the coordinator's verdict.
- Lemma 6.1, Theorems C and D and Corollaries D.1–D.2 are "new as far as we can tell". Annihilation by polynomials is credited
  as classical, and the pointer to Nazarov's use needs fix C1.
- Corollary B.1 is presented as only making the constant explicit and smaller. Nazarov's "1 + ε" is reported as unproved in [Na];
  the source gives no proof.
- The only overreaching sentence is S1.

### 6. References

The DOI metadata was retrieved from the DOI registry API and the arXiv API (`code_audit1/check_refs.py`, output in
`check_refs_output.txt`). No reference is invented.

| Key | Identifiers | Cited content |
|---|---|---|
| [Co] | doi:10.1007/978-94-010-2196-8 resolves to Comtet, *Advanced Combinatorics*, 1974 | Bell polynomials and unsigned Stirling numbers of the first kind: standard content of the book (no page check) |
| [De] | doi:10.24033/msmf.431 resolves to Demange, Mém. SMF 119 (2009); Zbl 1211.42010 matches | §1.6 "One-directional conditions": Thm 1.6.5 (one-sided Morgan, crediting Nazarov) and Thms 1.6.7–1.6.8 (one-sided Hardy) for tempered distributions. Checked in the publisher's open PDF. |
| [FBM] | doi:10.1090/bull/1729 resolves to Bull. AMS 58 (2021), no. 3, 357–375 | survey of Hardy's uncertainty principle: appropriate |
| [Ga] | doi:10.1007/0-387-49763-3 resolves to GTM 236, 2007 | Ch. II (H^p spaces) for (H1)–(H3) and the log-integral theorem: standard (no page check) |
| [Ha] | doi:10.1112/jlms/s1-8.3.227 resolves to JLMS 8 (1933), no. 3, 227–231 | Hardy's theorem |
| [HJ] | doi:10.1007/978-3-642-78377-7 resolves to Ergebnisse (3) 28, 1994 | survey |
| [Hv] | doi:10.1007/978-94-010-0662-0_1 resolves to NATO Sci. Ser. II 33, 2001, pp. 3–29 | §2.2 on Dzhrbashyan: verified (§3 item 10) |
| [Hö] | doi:10.1007/BF02384339 resolves to Ark. Mat. 29 (1991), 237–240 | Beurling's theorem |
| [Mal] | arXiv:2310.20188 matches title and author; no journal version found | spectral clumping for one-sided decay: matches the abstract |
| [Mo] | doi:10.1112/jlms/s1-9.3.187 resolves to JLMS 9 (1934), no. 3, 187–192 | Morgan's theorem |
| [Na] | Zbl 0822.42001 matches; journal data match; archived URL resolves; file identical to the repository copy | line references below |

Line references to [Na], each checked in `data/pdf/arch_paper.tex`:

| Paper's pointer | Source content | Verdict |
|---|---|---|
| §2.2, l. 2100–2111 | definition of majorizing in distribution | correct |
| Cor 2.3, l. 2116–2127 | e^{−66ab}/130 bound | correct |
| §2.3, l. 2339–2365 | quotation of Theorem 2.4 and the 1 + ε remark | verbatim |
| "§4", "§5", "Theorem 2.3" in the quotation | are §2.4, §2.5 and Corollary 2.3 | correct |
| §2.1, Lemma 2.1, Prop 2.2; l. 1732 | random periodization; Σ 1/k ≤ 1 | correct |
| §2.3, l. 2140–2168; l. 2150–2168; l. 2159–2168 | Morgan's theorem; part (B) (starts at 2151, optional P4); sharpness remark | correct |
| l. 2388–2396 | Lemma 2.5 | correct (quotation paraphrases the definition of G(f), optional P3) |
| l. 2420–2511, 2427–2446, 2461–2505 | the step, the kernel, the geometric-mean bound | correct |
| l. 2513–2545 | corollary and remark; the bound is on l. 2546 | **fix C2** |
| l. 2550–2632 | the reduction | correct |
| §2.5, l. 2934–2945 | introduction to Chapter 3, not §2.5 | **fix C1** |

### 7. Hygiene

- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, as ROLES.md requires. It appears on the title page and
  in the running heads. The PDF Author field is "Curated by Paata Ivanisvili" (pdfinfo). There is no address, e-mail or
  affiliation field.
- The final acknowledgment (l. 707; PDF p. 16) is exactly the required sentence. Apart from that sentence, no company, AI-lab or
  product name occurs in `main.tex` or in the PDF text.
- Build: I copied `main.tex` to a fresh, uniquely named /tmp directory and ran pdflatex three times; every run exited with 0. The
  log has no LaTeX or package warnings (the only match for "warning" is the package name `infwarerr`), no undefined references or
  citations, no overfull or underfull boxes and no rerun request. The PDF has 16 pages. The committed `main.pdf` has the same
  text as the fresh build (empty `pdftotext` diff).
- Both md5 values match STATUS.md (l. 22 and l. 186).
- Third-party texts (the archived [Na] file, Havin's survey, Demange's memoir, Malman's preprint) were read outside the
  repository. Nothing was added to the repository except this file and `code_audit1/`.

### 8. Scripts (`code_audit1/`, 24 KB, single-threaded, standard library only)

- `check_refs.py` with `check_refs_output.txt`: DOI and arXiv metadata for the bibliography.
- `check_audit1.py` with `check_audit1_output.txt`: independent checks. These cover the non-monotonicity of the Proposition 5.3
  bound (fix M1), c(r) > 32 and its monotonicity, the entropy step of Lemma 4.2, the offset and parameters of Proposition 5.4, the
  threshold arithmetic of Theorems B and C and Corollaries D.1 and D.2, the Section 8 constants, Remark 8.3 and the §1.2 integral.
  All pass.
- The paper's own `code/check_constants.py` passes 44/44.

## Re-review of revision 1

**Verdict: PASS.** No required fix remains.

Revision 1 is `main.tex` md5 df86c0547260a22048075401f5919e22 and `main.pdf` md5 7057deef818de5d876541f81bdec5947 (16 pp.). Both
values match STATUS.md (l. 23 and l. 232) and REVISIONS.md. I read REVISIONS.md, STATUS.md and the revised paper. I did not open the
other paper audit.

### How the revision was compared

I diffed the revised `main.tex` line by line against my saved copy of the audited draft (md5 284332af827ab2a2163b243e764045f0).
Both have 747 lines. Exactly 14 lines differ: 99, 189, 197, 300, 387, 406, 424, 537, 610, 663, 674, 681, 685 and 696. Every other
line is byte-identical.

### My required fixes

| Item | Where | Applied? |
|---|---|---|
| M1a | l. 424 | Yes, with my exact text. The statement of Proposition 5.3 now ends "≤ δ ≤ 1/20, δ > 0. Then". |
| M1b | l. 300 | Yes, with my exact text. The claim that all four bounds increase with δ is gone. Each part of the new paragraph is true: Proposition 5.3 is now stated only for δ > 0, and Propositions 4.1 and 6.3 and Theorem D have the upper limit ½ and bounds that are positive powers of δ. |
| S1 | l. 696 | Yes, with my exact text ("Our arguments need … only for …"). |
| C1 | l. 197 | Yes, with my exact text (`introduction to Ch.~3, l.~2934--2945`). |
| C2 | l. 663 | Yes, with my exact text (`l.~2513--2546`). |
| STATUS.md follow-up | STATUS.md l. 71, 169, 171, 23, 232 and item 4 (l. 139) | Yes. Both annihilation pointers now say "introduction to Ch. 3", the range is 2513–2546, the md5 values are those of revision 1, and the new description of item 4 is accurate. |

### Other changes

- **"Nazarov's Lemma 2.5" in nine places** (l. 406, 537, 610, 663 twice, 674, 681, 685 twice). Each place means Nazarov's lemma:
  the title of the block form (Lemma 5.2), Remark 6.2, the remark after Proposition 7.2, the proof of Proposition 8.1(b), the list
  after Proposition 8.1, Remark 8.2 and Remark 8.3. All 14 mentions of "Lemma~2.5" in the paper now say "Nazarov's". The paper's own
  Lemma 2.5 is cited only through `\ref{lem:half}`, in seven places. No error is introduced.
- **Optional items.** All are content-neutral and correct.
  - P1 (l. 99): ε replaces η, and the sentence ends "; let ε → 0". Here ε is a local parameter, and the bound (π/2)ε² keeps its
    form.
  - P2 (l. 189): with |F| = ½ and ρ = 2^{−1/2}, the hypothesis ∫_F |h|² ≤ ρ² holds with equality, and
    |ĥ(0)| = 1 > 2^{−ϑ/2} = C⁰ρ^ϑ. So the example is right.
  - P3 (l. 387): "states:" replaces "reads:".
  - P4 (l. 197): the pointer is now `l.~2151--2168`.
- **STATUS.md relabels** of Lemma 6.1 (l. 108) and Theorem C (l. 111), with item 11 (l. 154). They are accurate:
  - the coordinator's verified list in `targets/semi-one-sided/AUDIT.md` names neither result;
  - `audit_hostile.md` marks constructor Lemma 5.1 and Theorem C as VALID in its verdict table;
  - the proof of Lemma 7.1, which Theorem D uses, reuses Steps 2, 3 and 5 of Lemma 6.1;
  - Theorem C is contained in Corollary D.2 up to constants (Remark 7.3, checked in my first review).

  I did not check the clauses about what the other paper audit did, because I may not read that file.
- **STATUS.md "Inspected by the paper audits"** (l. 181–187): the sentence about this audit is accurate.

### No other change of statements or constants

- The only change to a statement is the added hypothesis δ > 0 in Proposition 5.3. It is used only in the proofs of Theorem B
  (l. 443) and Corollary B.1 (l. 451). There δ_k contains e^{−2Ca_kb_k} or e^{−2Ca_kb_k log(a_kb_k)}, so it is positive.
- No proof changed except the paragraph after Lemma 2.6, and no constant changed.
- All 49 labels and 11 citations, with their numbers and pages, are identical in the builds of the draft and of revision 1.
- `code/` is unchanged in the revision commit. Rerun from a /tmp copy, `check_constants.py` passes 44/44, with output identical to
  `code/check_constants_output.txt`.

### Build and hygiene

- I copied `main.tex` to a fresh, uniquely named /tmp directory and ran pdflatex three times; every run exited with 0. The log has
  no warnings (the only match for "warning" is the package name `infwarerr`), no undefined references or citations, no overfull or
  underfull boxes and no rerun request.
- The PDF has 16 pages. The PDF Author field is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The committed `main.pdf` has the same text as the fresh build. A word-level diff of the PDF text against the first draft shows
  changes of substance only at the listed passages. The other differences come from text extraction of reflowed lines (fraction
  rendering, running heads, spacing) whose source is unchanged.
- The author line and the acknowledgment line are unchanged. Apart from the mandated acknowledgment sentence in the paper, no
  company, AI-lab or product name occurs in `main.tex`, the PDF text, STATUS.md or REVISIONS.md.
