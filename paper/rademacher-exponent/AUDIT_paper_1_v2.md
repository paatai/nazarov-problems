# Paper audit 1 (version 2) — paper/rademacher-exponent

- Paper: `paper/rademacher-exponent/main.tex` / `main.pdf`, version 2 ("An improved exponent in the distributional inequality for Rademacher Fourier series"), 25 pp., commit 6a96aff8.
- md5 checked at the start and again at the end: `main.tex` 2fa9321438611ef2c8d406a0de8077cb, `main.pdf` 8262ebf09d4d20726eaa3783f892bed7. Both match `STATUS.md`.
- Version 1 for comparison: commit ac22af1f (`main.tex` md5 c574e09b60128e598950c026fe1cf650).
- Independent of paper audit 2 v2 (not read).
- Status: COMPLETE
- Scratch directory: `code_audit1_v2/` (`check_gain.py`/`.txt`, `search.py`/`.txt`, `search2.py`/`.txt`, `build.txt`).

## Verdict: PASS WITH FIXES

The new main result holds. I checked line by line the proofs of Theorem 1.4 and Corollary 1.5(a)–(c), and of everything they use: Lemmas 4.6, 8.1 and 8.3, Propositions 8.4 and 8.5, and Corollary 8.6. I re-derived every explicit constant: x_*, K_C, K_S, C₅, C₆, A₁, the C of Theorem 1.4, c, A₂ and C′ = 2A₂. The same holds for Theorem 9.1 (C₇, 39A²C₇) and Corollary 9.2 (C₈, 2AC₈).

- **Writer's own write-ups.** Lemma 4.6 (the restatement of [NNS, Lemma C.1]), the proof of Corollary 8.6 and Remark 8.2(a) are correct.
- **Unaudited remarks.** Remark 8.9 is correct, holds for b = 0 only, and is labelled so. Remark 9.3(c) is a complete argument, and nothing depends on it.
- **Hostile-audit fixes.** F1–F6 are all in the text. The hypothesis on the random constant b is stated wherever it is needed.
- **Version 1.** All 58 labels of version 1 survive. Problem 8.1 of version 1 is marked as answered. The doubling lemma (Problem 7.4) in its exact form and (DI₃) are stated as open. The abstract and introduction do not overclaim.
- **Credits and novelty.** The credits to [NNS] and to Nazarov's 1993 paper are accurate. My own search found no earlier improvement of the exponent. The new reference [Na00] is correct.
- **Build and code.** The paper builds cleanly, and the rebuilt PDF is identical to the committed one up to the dates and /ID. `check_v2.py` (24 checks) and `check_constants.py` (30 checks) reproduce their committed outputs byte for byte. My own exact check of Lemma 8.1, for odd and even N, passes.

There is one required fix. One sentence in §10 states as a fact something that is only a heuristic about the schemes of this paper.

## Required fixes

1. **§10, the paragraph after Problem 10.1 (`main.tex` l. 1089; PDF p. 24), third sentence.**
   - Old: `A power below $3$ requires steps with a larger relative gain.`
   - New: `Within the spreading schemes of this paper, a power below $3$ would require steps with a larger relative gain.`
   - Reason: as written, this is an unconditional claim about κ\*, and nothing in the paper proves it. The next sentences only explain it for the schemes of the paper:
     - inside the scheme, the order n cannot be lowered;
     - Turán-type steps cost at least e^{cn} each;
     - one doubling takes about g⁻¹ steps.
     
     `STATUS.md` (flagged item 3) calls this part of the discussion heuristic. In the paragraph, the sufficiency direction is marked "Heuristically", but this necessity sentence is not, so it reads like a theorem.

## Optional suggestions

(a) **"Not extremal" against "the extremal example".** Remark 8.9 (l. 1021) applies its bound to "the extremal example of §1.4", which also has the power 2. So, in the three places below, "not extremal" really means "cannot give a power larger than 2". The paragraph after Heuristic 7.7 (l. 794) already uses the clear form ("they satisfy the inequality with the power 2"). Suggested replacements:
   - l. 164 (p. 4): `they are hard for the method, not extremal for the inequality with $b=0$.` → `they are hard for the method, but with $b=0$ they cannot give a power larger than $2$.`
   - l. 1013 (p. 22): `but for $b=0$ they are not extremal for the inequality when` → `but for $b=0$ they satisfy the inequality with the power $2$ when`
   - l. 1089 (p. 24): `not extremal for the inequality (Remark~\ref{rem:atom}).` → `satisfy the inequality with the power $2$ (Remark~\ref{rem:atom}).`

(b) **l. 459 (p. 10).** [NNS] use Lemma C.2 only in the first of the two cases of their proof of Lemma 2.3 (the case M₁τ ≤ 1). In the second case there is one interval, and they bound μ(W∖E) directly. Suggested: `and bound $\mu(W_\gamma\setminus E)$ from below by \cite[Lemma~C.2]{NNS};` → `and, in the first of their two cases, bound $\mu(W_\gamma\setminus E)$ from below by \cite[Lemma~C.2]{NNS};`.

(c) **Remark 8.2(a) (l. 832, p. 18).** The equality example is given for even N, but the conclusion "cannot be omitted when N ≥ 2" is stated for every N ≥ 2. A one-line example covers every N ≥ 2: take E = Ω × J₀ and γ = β = 1. Then Δ_s(E) = s = (sN/β)μ(E), and the other three terms vanish. I checked this exactly for every divisor 2 ≤ N ≤ 360 of 720 (`check_gain.txt`, item [5]). Suggested addition before "So the last term": `For every $N\ge2$, the set $E=\Omega\times J_0$ with $\gamma=\beta=1$ also gives equality.`

(d) **Remark 8.2(b) (l. 834, p. 18).** "it forces γ ≤ Δ/8 and M ≥ 8n/Δ" is right only up to constants, and only in the first case: the constants 8 are the choice made by [NNS], and in the second case they take γ = Δ/2. Suggested: `it forces $\gamma\le\frac\Delta8$ and $M\ge\frac{8n}\Delta$` → `it leads \cite{NNS} to take $\gamma=\frac\Delta8$ and $M\ge\frac{8n}\Delta$`.

(e) **The paragraph after Heuristic 7.7 (l. 794, p. 17).** "much shorter than nτ/Δ = 2n²τ/μ(E)" means 8n³μ(E) ≪ 1. Since n ≍ log(1/μ(E)), this holds only for small μ(E). For example, at μ(E) = x_* = 4.5·10⁻⁷ with B = 2000, we have n = 34,198 and 8n³x_* ≈ 1.4·10⁸. Suggested: `much shorter than` → `for small $\mu(E)$ much shorter than`.

(f) **Remark 9.3(c) (l. 1077).** To make the use of Corollary 9.2 explicit, one could add: "the sections of $\bigcup_i\Omega_i\times I_i$ are finite unions of closed arcs of length at least $\min_i m(I_i)$."

## 1. New and changed statements and proofs

**Scope.** I compared version 2 with version 1 as text (19 hunks). The new or changed material is:
- the abstract;
- §1.2 (Theorem 1.4, Corollary 1.5, and the paragraphs after them);
- §1.3 (the budget computation), §1.4, and the Tools, Applications and Organization paragraphs;
- in §4, the white and black intervals and Lemma 4.6;
- in §7, the title and introduction, the paragraph after Problem 7.4, Proposition 7.5(a), Remark 7.6(ii), and the paragraph after Heuristic 7.7;
- all of §8 and §9 (new);
- §10, which was §8 (Problem 10.1 is revised, the discussion after it is new, and Problem 10.2 is revised).

All other text is unchanged.

### 1.1 §4: white and black intervals; Lemma 4.6 (flagged item 5)
- W_γ and B_γ are measurable, because ω ↦ m(E_ω ∩ J) is measurable (Fubini). For N = 1 we have W_γ = {m(E_ω) ≥ γ} × T. Correct.
- I compared Lemma 4.6 with the source of [NNS, Appendix C]. The statement there has the factor M^{2n+1}, and the proof gives M^{2n}. The paper uses the weaker printed factor, which is valid because M > 1. The last term comes from ∫_W Φ² ≤ ‖Φ‖² ≤ (C₂n)^{4n}ε² (Lemma 4.3). C_W ≥ 1 may be assumed, because enlarging C_W weakens the lemma.
- The proof in [NNS] imposes no relation between n, τ, γ, M and μ(E). The trivial partition (N = 1, M = 1/τ) is therefore allowed; [NNS] use it themselves in the second case of their spreading-lemma proof.
- The description of the proof is accurate: Lemma 4.3, then Theorem 2.6 applied to p^J − b (at most n + 1 frequencies) on each white interval, then the triangle inequality.
- l. 459: see optional suggestion (b).

### 1.2 Lemma 8.1 and Remark 8.2 (flagged items 6 and 7)
- The proof is correct line by line:
  - the splitting of (G + s) ∖ G into the parts in W and in B;
  - for a black J = [a, a + 1/N): (G + s) ∩ J = (G ∩ [a − s, a + 1/N − s)) + s, and [a − s, a) ⊂ J_{i−1} because s ≤ 1/N;
  - i ↦ i − 1 is injective modulo N;
  - at most N·m(G)/β indices satisfy m(G ∩ J_i) ≥ β/N, and all other intervals are black for the threshold β.
  
  The N = 1 form is also correct: if T is black, the sum equals m(G) = m(G ∩ B); if T is white, the sum is empty.
- **Independent exact check** (`code_audit1_v2/check_gain.py`). I replaced T by Z/720, so that N runs over all divisors of 720, odd and even, and used exact rational arithmetic. I tested 12,000 random fibres (random sets, unions of blocks, interval-adapted sets, sparse sets), with thresholds that include 1 and exact ties. The largest value of LHS − RHS was 0, so the inequality holds and equality is attained. The N = 1 form passed on 3,000 more fibres with 0 ≤ s ≤ 1. Random fibres needed the last term for every N ≥ 2 and never for N = 1, which matches the lemma.
- **Remark 8.2(a).** Both examples are exact equalities. For N = 1, E = Ω × [0, ½), s = ½ and γ ≤ ½, both sides equal ½. For even N, E is the union of the even-numbered intervals, γ = β = 1, and Δ_s(E) = sN/2. For odd N, see optional suggestion (c).
- **Remark 8.2(b).** The bound of [NNS, Lemma C.2] is (γ + n/M)·m(B) ≤ γ + n/M. In Lemma 5.3 we have Δ = μ(E)/(2n). With s = nτ and N = 1/(Mτ), the last term of Lemma 8.1 is n/(βM)·μ(E). All correct; see optional suggestion (d).
- **Remark 8.2(c).** It matches [Na, Ch. III, Lemma 3.4] as reproduced in `data/pdf/arch_paper.tex`:
  - an interval is black if m(J ∖ E) < γ·m(J);
  - the bound is m(E ∖ (E + t)) ≤ m(E_w) + (2γ + 2n/M)·m(E) for |t| ≤ nτ and γ < ½.
  
  The statement that [NNS] call their Lemma C.2 "very similar" to it is also accurate. "Dual form" is a fair description.

### 1.3 x_*, K_C, K_S and Lemma 8.3
- **x_*.** The function xL(x) is increasing (its derivative is L − 1 > 0). With B = 2000 and x = 4.5·10⁻⁷, we get L = 17.10 and 64Bx·L = 0.985 ≤ 1; also L ≥ 2e. Then (8.1) follows from n ≤ 2BL (property (N4)). The writer's script gives 4.57·10⁻⁷ as the limit, and the hostile audit gave the same value.
- **Scale and partition.** Both cases (M_nτ ≤ 1 and M_nτ > 1) are correct. In each, 1 < M ≤ 16n⁵, N = 1/(Mτ) is an integer, 1/N = Mτ ≥ 2nτ > s₀, and either N = 1 or M ≥ M_n. When N = 1 we have M = 1/τ ≥ 2n, because τ ≤ 1/(2n).
- **(8.2).** Correct: the set Ẽ does not depend on ε, and the bound follows by letting ε ↓ ε₀.
- **Case (C).** Apply Lemma 8.1 with s = s₀ ≤ 1/N and β = γ = n⁻³. When N ≥ 2, the last term is n⁴/M ≤ 1/(8n), because M ≥ 8n⁵. The gain is at least x/(2n) − x/(8n) − x/(8n) = x/(4n). Correct.
- **Case (S).** Correct:
  - β_E ≤ n⁻³ holds for every ω;
  - x² ≥ n⁻³ is impossible, because 32nx ≤ 1 gives x² ≤ x/(32n) < β_E;
  - intervals with x² ≤ ρ < n⁻³ are white for the threshold x², and m(J ∖ E_ω) ≥ (n³ − 1)·m(E_ω ∩ J) on them;
  - m(E_ω ∩ (B_{x²})_ω) < x² for every ω;
  - the gain is at least (n³ − 1)x/(32n) ≥ x, because n ≥ 6.
- **C₅, re-derived by counting coefficients.**
  - The terms with log(2B) contribute (25 + 8 + 15)B = 48B; the terms with log L contribute 48B as well.
  - 5B·log 16 < 14B.
  - log(12BL) ≤ (log 12B + 1)·L log L, and L ≤ L log L.
  - Together with log 4 and log 12B + log 4 = log 48B, this gives exactly C₅ = B(5 log C_W + 8 log C₂ + 48 log(2B) + 62) + log(48B) + 2.
  - For K_S, the same count with 5BL(log C_W + 2L) and L log L ≤ L² stays below C₅L².
- **Comparison with the numerics.** With C_W = C₂ = 1 and B = 2000, C₅ ≈ 9.2·10⁵. This is above the empirical range 1.5–1.8·10⁵ in the hostile audit's numerical re-check.

### 1.4 Propositions 8.4 and 8.5, Corollary 8.6 (flagged item 8), Theorem 1.4, Corollary 1.5
- **Proposition 8.4.** Correct. If y > x_*, the bound is D(x_*). If (C_E) fails, Lemma 5.4 applies with y < 9/10. Otherwise Lemma 8.3 applies. Each case uses the monotonicity of K_C, K_S, ψ and D.
- **Proposition 8.5.** The supremum argument is correct: x > x^#/q gives ψ(x) ≥ qx > x^#, and points above x^# are not in S. It also handles D(x) = ∞. I re-derived all numerical margins:
  - in (iii): (L − 0.01)² ≥ 0.99L² for L ≥ 2; log(1 − 0.01/L) ≥ −0.002 for L ≥ 2e; 3·0.99² ≥ 2.9; 1/(4n) − 1/(32n²) ≥ 1/(5n);
  - in (iv): L − log 2 ≥ 0.87L for L ≥ 5.33; log 0.87 ≥ −0.14; 3·0.87²·0.86 ≥ 1.9; 1.9·log 2 ≥ 1.3;
  - C₆ = max{1, BC₅/0.29} ≥ C₅.
  
  With C_W = C₂ = 1, C₆ ≈ 6.35·10⁹. This is above the minimal admissible value ≈ 3.8·10⁸ that the hostile audit found numerically.
- **Corollary 8.6** (the writer's own proof). The induction is correct in every branch:
  - the case x ≥ 2νq^{−j} uses the claim for j;
  - x > x_* gives Λ_* ≤ T;
  - otherwise Proposition 8.4 applies, with log(3/x) ≤ T, K_C(x) ≤ K_C(ν), and ψ(x) ≥ qx ≥ 2νq^{−j} because n(x) ≤ n(ν);
  - the sparse step enters once, through a′ = log K_S(ν), and D(2x) ≤ D(2ν).
  
  The count J ≤ 4n is correct: log 2 / log q ≤ 4n·log 2/(1 − 1/(8n)) ≤ 4n − 1. The final bound is correct: T + 4na + a′ ≤ Λ_* + L + 8BC₅L² log L + C₅L² ≤ (Λ_* + 1 + 9BC₅)L² log L. Also L ≤ 3.6y and log L ≤ 2 max{1, log y} (because y ≥ log 200 > 3.6), 2·3.6² = 25.92 ≤ 26, and the case ν > x_* gives the first entry Λ_*(log 2)⁻² of A₁. "At most one sparse step per doubling" (Remark 8.7) is exactly how a′ enters the induction.
- **Theorem 1.4.** C = Λ_*(log 2)⁻³ + 94C₆ is correct (2·3.6³ = 93.3). The triple is admissible under the stated hypotheses (b a random constant, ‖b‖_∞ < ‖f‖/20).
- **Corollary 1.5.**
  - (a) is correct: C′_κ is finite for κ > 3; (E, f, 0) is admissible; κ\* ≥ 2 comes from [NNS, §4]. The text right after the corollary (l. 147) says that (DI₃) is open.
  - (b) is correct with c = min{log 2, C^{−1/3}}. When λ < 1, 2e^{−cu} ≥ 1. When λ ≥ 1, Λ < cu leads to CΛ³ log(e + Λ) < Cc³u³ log(e + λ) ≤ λ < 2λ, a contradiction.
  - (c) is correct (fix F6 is in place). I checked: the choice of A₂; e + λ_p ≤ (e + A₂³)(e + p)⁴; the lower bound for R; that log(e + λ)/√λ is decreasing (the sign of 2(w − e) − w log w); the substitution λ = λ_p v⁶; 6pΓ(6p) ≤ (12p)^{6p}; and 3λ_p^p + p^p ≤ (2A₂p)^{3p} log^p(e + p). So C′ = 2A₂.
- **§1.2: Theorem 1.4 and Corollary 1.5 imply Theorem 1.1 and Corollary 1.2, with other constants** (flagged item 12). This is elementary: log log ≤ log; the bound for small λ is trivial once the constant is enlarged; and (C′p)^{3p} log^p(e + p) ≤ (C″p)^{4p}.

### 1.5 Remarks 8.7 and 8.9, Heuristic 8.8 (flagged items 1, 9 and 10)
- **Remark 8.7.** The accounting matches the proof. The text says "In this sense ... built into the present recursion" and "suggests ... neither is known", so it does not claim a lower bound. The statement of [Na00] matches the catalogue entry (P017): integer frequencies, m(e) ≥ 1/3, 0 ≤ q ≤ 2, normalized norms, and the factor e^{A′(n−1)m(T∖e)}. The restriction to integer frequencies (fix F5) and "no such bound is known to us" are hedged correctly.
- **Heuristic 8.8.** It is labelled "a heuristic discussion, not a proof" and concludes "If this is correct". Its internal numbers are consistent: Mτ ≤ 16n⁵τ; about L/(2η) steps when m(G) = √μ; and exp(Θ(nL log n/η)) = exp(Θ(L³)) for η ≍ (log n)/n.
- **Remark 8.9** (hostile audit only). The proof is correct:
  - X is an atom of σ(ξ_j : j ∈ S), with P(X) = 2^{−s};
  - for almost every θ, r(·, θ) is independent of X and has mean 0 and second moment ‖r‖², so the cross term vanishes and ∫_E |f|² = 2^{−s}(∫_G |p|² + m(G)‖r‖²);
  - Theorem 2.6 on [0, 1) with e = G gives the exponent 2s + 1, which also covers s = 0; and m(G) ≥ (m(G)/A)^{2s+1};
  - then ‖f‖² = ‖P‖² + ‖r‖² ≤ 2^s (A/m(G))^{2s+1} ∫_E |f|², with s ≤ log₂(1/μ) and m(G) ≥ μ.
  
  The remark is labelled "for b = 0" (title and hypotheses, fix F3). It explains why a random constant b breaks the argument, and it says it is not used elsewhere. For the wording "not extremal", see optional suggestion (a).

### 1.6 §9 (flagged items 2, 4 and 11)
- **Theorem 9.1.** The proof is correct:
  - Lemma 7.1(i) gives f ∈ Exp(n, τ, ε) for ε > ε₁;
  - Lemma 4.6 is applied with N = 1, M = 1/τ > 1 and γ = μ/2 ∈ (0, 1);
  - P(Ω_W) ≥ μ/2;
  - "for almost every ω" is in place (fix F1), with ‖f(ω,·) − b(ω)‖ ≥ (19/20)‖f‖.
  
  I re-derived C₇ = 5B log(2C_W) + 8B log C₂ + 8B log(2B) + 18B + log(12B) + 5. Both steps have slack: 13B would do in place of 18B, and log(12B) + 3.5 in place of log(12B) + 5. In the "in particular" bound, Z ≤ 3AL and 3·3.6² = 38.88 < 39.
- **Corollary 9.2.** Correct:
  - each component is a closed arc of length ℓ′ ≥ ℓ, or T;
  - nt ≤ ℓ/2 and ℓ′ − nt ≥ ℓ′/2;
  - log(2n) ≤ log(4B) + log L ≤ log₂(4B)·y + L, using y ≥ log 2;
  - C₈ = 3.6C₇(8.2 + log₂(4B)), and w ≤ 2Ay when ℓ ≥ μ^A.
- **Remark 9.3.**
  - (a) is accurate: Corollary 9.2 needs a lower bound ℓ but no separation, while Lemma 7.3 needs separated arcs of comparable lengths but no lower bound on ℓ. So the corollary complements the lemma (fix F2); this is the scope point raised about Corollary B4′.
  - (b) is correct: μ(E_N) = 2^{−(2N+1)}·2e^{−CN} ≤ ℓ = 2e^{−CN}, and the sections off X_N are empty unions.
  - (c) comes from the blind reconstruction only. It is a complete and correct argument: finite unions of rectangles Ω_i × I_i with closed arcs I_i are dense in the measure algebra of the product; the sections of such a union are finite unions of closed arcs of length at least min_i m(I_i); E ↦ ∫_E |f − b|² is absolutely continuous; and μ ↦ exp(C log²(2/μ)) is continuous on (0, 1). It is stated as a remark and nothing depends on it, so it needs no further label (optional suggestion (f)).
- **Remark 9.4.** Correct. It uses s₀ of Lemma 5.3 and Lemma 5.4. The two consequences, for s₀ ≥ exp(−L²) and for s₀ ≥ μ^A, follow from C₇L(L + log(n/s₀)) with log n ≤ log(2B) + log L. **Remark 7.6(ii)** uses Corollary 9.2 correctly for the sets of Lemma 7.3 with ℓ ≥ μ^A.

### 1.7 §7 and §10
- **§7.** Proposition 7.5(a) no longer claims κ\* ≤ 3. The paragraph after Problem 7.4 says the doubling lemma holds up to the factor max{1, log log}, by Corollary 8.6, and its exact form remains open. The paragraph after Heuristic 7.7 says "sidesteps the heuristic rather than refuting it" (fix F4); see optional suggestion (e).
- **§10.**
  - Problem 10.1 asks for κ\*, for (DI₃), and whether κ\* < 3.
  - The discussion after it (flagged item 3) has one unlabelled necessity claim: required fix 1. The sufficiency direction is labelled "Heuristically". The appeal to Heuristic 8.8 is attributed to that heuristic.
  - Problem 10.2 is updated correctly with Corollary 9.2 and Remark 9.4.
  - Problem 10.3 is unchanged.

### 1.8 The hostile-audit fixes and the random-constant hypothesis
- **F1.** C₂ ≥ 1 is assumed at the start of §8 (l. 798). "For almost every ω" appears in the proof of Theorem 9.1. In §8, N is the number of intervals, and l. 798 notes that Lemma 4.3 calls this number ℓ; ℓ is the arc length in Corollary 9.2. Present.
- **F2.** Remark 9.3(a) and (b). Present.
- **F3.** Remark 8.9 is stated for b = 0 only: title, hypotheses, and the sentence on why b ≠ 0 fails. §1.4, the paragraph after Heuristic 7.7 and the discussion after Problem 10.1 all say b = 0. Present.
- **F4.** "sidesteps the heuristic rather than refuting it" (l. 794). Present.
- **F5.** The small-exceptional-set Turán lemma is stated for integer frequencies only (Remark 8.7). Present.
- **F6.** The final sum of Corollary 1.5(c) is written out. Present.
- **Random constants.**
  - Theorem 1.4 and the abstract require a random constant b with ‖b‖_∞ < ‖f‖/20.
  - Corollary 1.5(b) refers to "f and b as in Theorem 1.4", and Corollary 1.5(c) requires ‖b‖_∞ < 1/20 when ‖f‖ = 1.
  - Lemma 8.3, Propositions 8.4 and 8.5, Corollary 8.6, Theorem 9.1 and Corollary 9.2 assume admissible triples, which include the hypothesis on b.
  - Lemma 4.6 holds for every b ∈ L²(Ω).
  - Remark 8.9 is restricted to b = 0.

## 2. Consistency with version 1
- **Numbering.** I built both versions in /tmp and compared their `.aux` files. All 58 labels of version 1 are present in version 2. Only the open-problems section changes number: §8 becomes §10, and Problems 8.1–8.3 become 10.1–10.3. There are 20 new labels: 1.4, 1.5, 4.6, §8 with 8.1–8.9 and equations (8.1)–(8.2), and §9 with 9.1–9.4. This agrees with the numbering map in `STATUS.md`. The final PDF has no unresolved references ("??").
- **Problem 8.1 of version 1.** In version 1 it read "Is κ\* ≤ 3? By Proposition 7.5(a), a positive answer to Problem 7.4 would suffice." Version 2 marks it as answered by Corollary 1.5(a), at l. 125 and l. 1089, and both references to "Problem 8.1 of the first version" are correct.
- **What remains open.** The doubling lemma (Problem 7.4) in its exact form is open; Corollary 8.6 proves it only up to max{1, log log}. (DI₃) is open (l. 147 and Problem 10.1).
- **No overclaiming.**
  - The abstract says "whether the power 3 itself is admissible, and the exact value of κ\*, remain open".
  - §1.2 credits the scheme to [NNS], which is modelled on Nazarov's treatment of lacunary series [Na].
  - §1.3 is labelled informal ("up to constants") and points to Propositions 5.5 and 8.5 for the precise versions.
- **Theorem 1.1 and Corollary 1.2** are kept, and the text correctly says they follow from the new results.

## 3. Credits and novelty
- **My own searches** (`code_audit1_v2/search.py` → `search.txt`, `search2.py` → `search2.txt`).
  - OpenAlex lists 20 works citing [NNS] (2013–2026). All are about zeros, growth or value distribution of random analytic functions, or about Remez-type inequalities.
  - I ran 16 arXiv queries, newest first ("Rademacher Fourier series", log-integrability, distributional inequality, spreading lemma, Rademacher with Turán or Remez, the three authors' names, small ball, and others). They found nothing relevant beyond [NNS] and [NNS16].
  - The three citing works from 2026 are about strong natural boundaries, local universality for roots of Kac polynomials, and the radial distribution of zeros (Erdős Problem #522). None concerns the exponent in the distributional inequality.
- **Credits.** The paper credits [NNS] for the scheme, Lemmas 2.2, 2.3, C.1 and C.2, and the extremal example, and Nazarov's 1993 paper for the Turán lemma, the small-shifts technique and Ch. III, Lemma 3.4. These credits are accurate, and the use of the printed form of Lemma C.1 is explained.
- **Novelty claims.** Lemma 8.1 is presented as "elementary" and as a dual form of Nazarov's lemma, and "we have not found it in this form, or the dichotomy of Lemma 8.3 that it yields". This is hedged properly and consistent with my search. [Na00] is credited correctly in Remark 8.7.
- **"About thirty" citing works** (§1.4, unchanged from version 1). OpenAlex now lists 20. The sentence begins "As far as we can tell", so it needs no change.

## 4. Bibliography
- The only change from version 1 is the new entry [Na00]. Crossref confirms its title, the book (*Complex Analysis, Operators, and Related Topics*), the editors (V. P. Havin and N. K. Nikolski), Birkhäuser, Basel, 2000, pp. 239–246, and the DOI 10.1007/978-3-0348-8378-8_20. The series and volume (Oper. Theory Adv. Appl. 113) agree with the catalogue entry P017; Crossref has no series field for this chapter.
- I re-checked the [NNS] DOI on Crossref: St. Petersburg Math. J. 25 (2014), no. 3, 467–494.
- All 12 entries are cited, and there are no uncited entries.

## 5. Author line, acknowledgment, writing rule
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 44), with the same text in `pdfauthor`. It appears on the title page and in the running heads. In the PDF, Creator and Producer are empty and there is no metadata stream.
- **Acknowledgment.** The line at l. 1100 is identical to the one in version 1, and it is the last line before the bibliography. A case-insensitive grep of `main.tex` and of the PDF text finds no other mention of software tools or companies. The word "numerical" does not occur in the paper.
- **E-mail addresses.** No `@` occurs in `main.tex`.
- **Writing rule.** No company names appear in the mathematical text, and heuristics are labelled as such, apart from the sentence in required fix 1. My report and scratch files contain no company names and no e-mail addresses.

## 6. Compilation and code
**Build** (fresh copy in /tmp, nice 10, timeout 600; summary in `code_audit1_v2/build.txt`).
- Four pdflatex passes, each with exit code 0. LaTeX warnings per pass: 422, 0, 0, 0. The first pass has only the expected undefined references.
- Final log: no warnings, no overfull or underfull boxes, and no undefined references or citations. The only match for "Rerun" is the banner line of the package rerunfilecheck. The PDF text contains no "??".
- pdfinfo: 25 pages, letter size. The Title is as in `\hypersetup`, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and there is no metadata stream.
- The rebuilt PDF has the same size as the committed one (611,783 bytes). The two files differ in 64 bytes, and they are identical once the CreationDate, ModDate and /ID entries are blanked. So the committed PDF is current. I did not diff the PDF itself.

**Code reruns** (copies of `code/` in /tmp, one core, nice 10).

| script | result | output vs committed |
|---|---|---|
| `check_v2.py` (md5 b873a946…) | 24 PASS, "ALL PASS", about 4 s | byte-identical to `check_v2.txt` (md5 7f961327…) |
| `check_constants.py` | 30 PASS | byte-identical to `check_constants.txt` (md5 3e21a3b8…) |
| `code_audit1_v2/check_gain.py` (mine) | [1]–[5] PASS; [6] last term needed exactly for N ≥ 2 | `check_gain.txt` |

`check_v2.py` covers x_* (4.57·10⁻⁷ for B = 2000), the inequalities behind C₅, C₆, A₁, C, c, A₂, C₇ and C₈, J ≤ 4n, Lemma 8.1 on Z/512, and the equality example for even N. My hand derivations in section 1 agree with all of these. My `check_gain.py` adds Lemma 8.1 for odd N and the single-interval equality example for every N ≥ 2.

## Confirmation round (version 2, revision 1)

- Revision checked: commit dfc458fd. md5 checked at the start and again at the end: `main.tex` c2fb6b8d4793636ee68cb312408c185e, `main.pdf` a88c8d663f00a04fd5f0dcfdc85d7c0d (both match `REVISIONS.md`). Also checked: `code/check_v2.py` 63e4a77d5fe4141b8e1cff67e19a8ef9, `code/check_v2.txt` edb75a4f0b490d3ab1cf643141b21028.
- Read: `REVISIONS.md`, section "Version 2, revision 1", and the text diffs `git diff 6a96aff8 dfc458fd` of `main.tex`, `code/` and `STATUS.md`. The other auditor's report was read only as far as `REVISIONS.md` quotes it.

### Verdict: PASS

All fixes are applied correctly. None of the changes introduces an error or an overclaim. The build is clean, and `check_v2.py` reproduces its committed output.

**(1) My required fix and suggestions.**
- **Required fix** (§10, after Problem 10.1, now l. 1090). The merged sentence reads: "Within spreading schemes of the kind used in this paper, a power below $3$ would require steps with a larger relative gain."
  - It limits the claim to a class of schemes and puts it in the conditional, which is what my fix asked for.
  - "Of the kind used in this paper" is a little wider than my "of this paper". It is still a scheme-internal statement, and it matches "the schemes above" and "In such a scheme" in the next two sentences.
  - The fix is applied.
- **(a)** All three places are applied in my wording: §1.4 (l. 165), Remark 8.9 (l. 1014), and §10 (l. 1090). Remark 8.9 no longer conflicts with its own phrase "the extremal example". In §1.4 the sentence now says "power 2" twice ("they satisfy the inequality with b = 0 and the power 2 (Remark 8.9): ... but with b = 0 they cannot give a power larger than 2"). This is repetitive but correct, and needs no action.
- **(b)** Applied (l. 459). I checked it against the [NNS] source: Lemma C.2 is used only in the first case.
- **(e)** Applied (l. 796): "for small μ(E) much shorter than".
- **(f)** Applied (l. 1077), as the middle item of the sentence "Indeed, ...". With it, the use of Corollary 9.2 is explicit: the sections of the union are the unions of the I_i with ω ∈ Ω_i.
- **(c) and (d)** are covered by the other audit's texts:
  - (c): the new sentence in Remark 8.2(a) (l. 833) has my example with "0 ≤ s ≤ 1/N" added.
  - (d): Remark 8.2(b) (l. 835) now reads "it forces γ and n/M to be at most of order Δ ([NNS] take γ = Δ/8 and M ≥ 8n/Δ)". This states the constraint up to constants and gives the constants as the choice made in [NNS]; together with l. 459, it refers to the first case.
- My report cited l. 459, l. 794 and l. 1077 for (b), (e) and (f). The correct version-2 lines are 458, 795 and 1076. The reviser located the passages correctly.

**(2) The other changes.**
- **The odd-N example in Remark 8.2(a)** is correct, by hand. Take E = Ω × J₀ and γ = β = 1. Then J₀ is the only white interval, so W₁ = E, and μ(W₁∖E) = μ(E ∩ B₁) = μ(E ∩ B_β) = 0. The last term is sN·μ(E) = s. Since s + 1/N ≤ 2/N ≤ 1 for N ≥ 2, (J₀ + s)∖J₀ = [1/N, 1/N + s), so Δ_s(E) = s. "So the last term cannot be omitted when N ≥ 2" now follows for every N ≥ 2. This agrees with my `check_gain.txt`, item [5].
- **The new check** `check_remark82_single` is correct:
  - the interval routines are exact (Fraction endpoints, wrap-around in the shift, merging in the normalisation);
  - white and black intervals are computed from the densities;
  - there are 13 shifts in [0, 1/N] for each 2 ≤ N ≤ 200, which gives 199·13 = 2587 cases;
  - it tests both that the first three terms vanish and that Δ_s(E) = s = (sN/β)μ(E).
- **"Explains why" → "suggests that"** (§1.4, l. 165). This hedges the reference to a labelled heuristic further.
- **The "Tools" sentence** (l. 170) now calls the dimension bound (Theorem 1.3) the first new ingredient, resting on Lemma 3.1, the lower-tail estimate. This is consistent with the abstract and with "The second new ingredient, Lemma 8.1" in §1.2.
- **`\pdfsuppressptexinfo=-1`** (new l. 1) only removes the PTEX entries of the PDF Info dictionary.
- **Nothing else changed in `main.tex`.** The diff has 10 insertions and 9 deletions, which are exactly items 1–12 of `REVISIONS.md`. No statement, proof, constant or citation changed. The 78 labels keep their numbers; only Corollary 8.6 (now p. 21) and Problem 10.3 (now p. 25) move to the next page.
- **The `STATUS.md` changes** (md5s, 25 checks, the summary of the audits and of the merge) are accurate.

**(3) Build, metadata and code** (fresh copy in /tmp, nice 10, timeout 600).
- **Passes.** Four pdflatex passes, each with exit code 0. LaTeX warnings per pass: 424, 0, 0, 0; the first pass has only the expected undefined references.
- **Log.** The final log has no warnings, no overfull or underfull boxes, and no undefined references or citations; the only match for "Rerun" is the banner line of the package rerunfilecheck. The PDF text contains no "??", and all new sentences appear in it.
- **pdfinfo.**
  - 25 pages, letter size.
  - The Title is unchanged, and the Author is "Curated by Paata Ivanisvili" (also at `\author`, l. 45).
  - Creator and Producer are empty.
  - There is no metadata stream, and "Custom Metadata: no" (no PTEX entries).
- **PDF comparison.** The rebuilt PDF has the same size as the committed one (612,522 bytes). It differs in 58 bytes and is identical after blanking CreationDate, ModDate and /ID. No diff of the PDF was made.
- **Acknowledgment.** It is unchanged (now l. 1101, shifted by the new first line) and is still the last line before the bibliography. A case-insensitive scan of `main.tex` and of the PDF text finds no other mention of companies or software tools, and `main.tex` contains no `@`.
- **Code.**
  - `code/check_v2.py`: 25 PASS, "ALL PASS", 4.4 s on one core. Its output is byte-identical to `code/check_v2.txt` (md5 edb75a4f…).
  - `code/check_constants.py` is unchanged. Its rerun is byte-identical to `code/check_constants.txt`.
