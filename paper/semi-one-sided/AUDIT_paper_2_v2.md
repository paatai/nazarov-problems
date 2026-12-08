# Paper audit 2 (version 2) — semi-one-sided

**Status: PASS WITH FIXES.** Section 9 is mathematically correct: Lemma 9.1, Theorem E(i) and (ii), Theorem F, Corollary F.1,
Remarks 9.3–9.4, Proposition 9.5 and Proposition 9.6 were re-derived independently from the paper alone, with no gap and no wrong
constant. The required fixes are all minor: three scope qualifiers (the abstract, §1.6 and §10 say that (L\*) is proved "when F contains
an arc" without saying that the constants depend on the length of the arc), one citation verb (Egidi–Veselić state Kovrijkine's lemma,
they do not prove it), and one wording slip ("slightly shorter arc" should say half the length). There are no mathematical fixes.

- Audited object: version 2 of `paper/semi-one-sided/main.tex` (commit `fba5abd`; md5 1d83ab3d4714d534e0fc1d85f93cc9db, 912 lines)
  and `main.pdf` (md5 74098e9a249de70b89de21c2c4fddfc6, 21 pp.). Both are unchanged in the working tree. Version 1 (FINAL) is commit
  `e1a545c`. Audit date: 2026-12-08.
- Order of work, as instructed: Section 9 first, from the paper alone; then numerics; only afterwards the verified scope
  (`targets/semi-one-sided/AUDIT.md`, the coordinator's verdict "on the second pass", and `constructor_B.md`, `audit_hostile_B.md`,
  `blind_reconstruction_B.md`). `AUDIT_paper_1_v2.md` was not read.
- Numbering below is that of the compiled PDF: Lemma 2.2 is the periodization lemma, Lemma 2.4 the Jensen bound, Lemma 2.6 the
  reduction, Proposition 8.1 the reduction (L\*) ⇒ Problem Q, Remark 8.2 the lacunary test case, Remark 8.3 "one step loses a logarithm".
- My code: `code_audit2_v2/check_audit2_v2.py`, with output in `code_audit2_v2/check_audit2_v2_output.txt` (single-threaded, 56 s,
  24 KB in total; 0 failures). Third-party sources were read in `/tmp/a2v2` only.

## Required fixes

### Mathematical
None.

### Scope
Reason for S1–S3. Statement (L\*) has absolute constants and gets weaker when F is enlarged. Take any F with |F| ≥ ½ and any admissible
h. Then F ∪ I_ε, where I_ε is an arc of length ε, contains an arc, and ∫_{F∪I_ε}|h|² → ∫_F|h|² as ε → 0 (if ρ = 1 the bound is trivial).
So (L\*) with uniform constants for all F that contain *some* arc is equivalent to the full (L\*). "We prove (L\*) when F contains an arc"
is therefore true only with constants depending on the length ℓ, as Theorem E(i) has them (C = √2e/ℓ, ϑ = ℓ/2). The precise places
(the sentence after Theorem E, the last bullet of §8, the end of §9.4, and open question (1) in §10) already say "of length bounded
below". Three summary sentences do not, and read literally they claim the open statement.

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| S1 | Abstract (`main.tex` l. 58) | "we prove this lemma for every pattern of earlier coefficients when $F$ contains an arc or a comb of equally spaced arcs" claims, read literally, the full lemma (see above). | Replace `when $F$ contains an arc or a comb of equally spaced arcs;` by `when $F$ contains an arc of fixed length (with constants depending on its length) or a comb of equally spaced arcs (with absolute constants);` |
| S2 | §1.6, first sentences (l. 238) | "which remains open in general; we prove it when $F$ contains an arc or a comb." Same issue. | Replace by `which remains open in general; we prove it when $F$ contains a comb, and when $F$ contains an arc of length bounded below, with constants depending on that bound (Theorem~E).` |
| S3 | §10, end of first paragraph (l. 851) | "…(Proposition~\ref{prop:Lstar}), which holds for every head when $F$ contains an arc or a comb (Theorem~E)." Same issue. | Replace `which holds for every head when $F$ contains an arc or a comb (Theorem~E).` by `which holds for every head when $F$ contains a comb, and when $F$ contains an arc of length bounded below, with constants depending on that bound (Theorem~E).` |

### Citation

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| C1 | Remark 9.4, second sentence (l. 792) | "Egidi and Veselić [EV, Theorem 4.1 and Remark 4.2] prove this inequality with $(12/|A|)^{2\log Y/\log2}$". In [EV] (arXiv:1609.07020v6, §4) the result is introduced by "The following result is formulated in Lemma 1 (and its proof) of [Kovrijkine's thesis] and [Kovrijkine 2001] where we refer for a proof". Remark 4.2(3) says that Kovrijkine's exponent is log M/log 2 and "We were only able to reproduce the proof with this extra factor of two". So EV state the inequality; they do not prove it. | Replace `prove this inequality with $(12/|A|)^{2\log Y/\log2}$ on the right.` by `state this inequality with $(12/|A|)^{2\log Y/\log2}$ on the right, referring to \cite{Ko} for the proof; they remark that they could reproduce the proof only with the factor $2$ in the exponent.` |

### Presentation

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| P1 | §1.3, paragraph after Theorem E (l. 208) | "small rotations, which preserve smallness on a slightly shorter arc": the proof uses an arc I′ of length ℓ/2, which is half the length, not slightly shorter. | Replace `which preserve smallness on a slightly shorter arc.` by `which preserve smallness on an arc of half the length.` |

### Optional (not required)
- O1. Lemma 2.6: add to the statement that 𝕋 ∖ F is contained in the image of ωE in 𝕋. The proof of Theorem F would then not need
  to cite the proofs of Lemmas 2.2(b) and 2.6, and §1.3 already uses this fact. As written, the citation of proof internals is
  correct: both facts are stated explicitly in those proofs.
- O2. Remark 9.4, after "applied to $\phi/\phi(x_0)$": add "(if $\phi$ vanishes identically on $J$, there is nothing to prove)".
- O3. End of §9.4 (l. 847): "the open case consists of functions…" → "the open case consists, roughly, of functions…". The known
  cases (Theorem F, Corollary D.2) have constants that depend on q and q₀, so the dividing line is not sharp.
- O4. Consequence of Proposition 9.5: R_k = 18b_k/π² gives w ≥ ⅙ − o(1), 2a_kR_k = 36a_kb_k/π², and every C > 432/π² ≈ 43.8, which
  is optimal for this Cauchy–Schwarz route (checked numerically). The bathtub bound in place of Cauchy–Schwarz gives about 22.3, as in
  the blind file. Open question (3) would change accordingly. The current 512/π² is correct.
- O5. [EV]: add arXiv:1609.07020. The numbering Theorem 4.1 / Remark 4.2 was verified in arXiv v6 (29 Sep 2020; shared counter,
  §4). The published version is not openly accessible.
- O6. Remark 8.2, last sentence (l. 720): "when $F$ contains an arc or a comb" → "when $F$ contains a comb or an arc of length bounded
  below", for consistency with S1–S3. The sentence is not wrong as it stands, since "covers this head" allows ℓ-dependent constants.

## Details

### 1. Section 9 re-derived from the paper alone

**§9.1 conventions.** For T_μh = Σc_s h(e^{2πit_s}·) the coefficients are μ̂(k)ĥ(k); |μ̂| ≤ ‖μ‖; convolution multiplies transforms
and norms are submultiplicative. All correct.

**Lemma 9.1 — correct.** μ̂_j(k) = ½(1 − e^{2πi(k−k_j)ε_j}) vanishes at k_j, and |μ̂_j(N)| = |sin(πm_jε_j)|. Every atom is a subset sum of
the ε_j ≤ ℓ/(2n), so it lies in [0, ℓ/2]. Coinciding atoms only lower ‖μ‖ ≤ ∏‖μ_j‖ = 1. With X = n/ℓ ≥ n:
- if m_j ≥ X, the factor is sin(π/2) = 1;
- if m_j < X, then πm_jε_j = πm_j/(2X) ∈ (0, π/2), and Jordan's inequality gives a factor ≥ m_j/X.

The m_j < X are s ≤ n distinct positive integers, so their product is ≥ s!. Then X^s/s! ≤ X^n/n!, because ∏_{i=s+1}^{n}(X/i) ≥ 1, and
n! ≥ (n/e)^n gives (e/ℓ)^n.

**Theorem E(i) — correct.** Positions k_j < N give distinct m_j ∈ [1, N]. The bound increases in n because e/ℓ > 1. Then:
- e^{2πit}I′ ⊂ I for t ∈ [0, ℓ/2].
- h̃ = T_μh has no coefficients below N: head coefficients are killed by μ̂(k_j) = 0, the others are already 0. Also ‖h̃‖₂ ≤ ‖h‖₂ and
  B̃(0) = μ̂(N)ĥ(N).
- Minkowski in L²(I′) and |I∖F| = 0 give ‖B̃‖_{L²(I′)} ≤ ‖μ‖·‖h‖_{L²(I)} ≤ ρ.
- Jensen on I′ (ν = ℓ/2) and on its complement gives ∫log|B̃|² ≤ ν log ρ² + H(ν) ≤ ν log ρ² + log 2, so G(B̃) ≤ √2ρ^{ℓ/2}.
- (H1) gives |B̃(0)| ≤ G(B̃). If B̃ ≡ 0, then ĥ(N) = 0 because μ̂(N) ≠ 0. Dividing by |μ̂(N)| ≥ (ℓ/e)^n gives the claim.
- n = 0 (μ = δ₀) and N = 0 are covered; ℓ = 1 is allowed.

The derived constants "C = √2e/ℓ, ϑ = ℓ/2" in (L\*) are correct, using √2 ≤ √2^n for n ≥ 1.

**Theorem E(ii) — correct.**
- cos 2π(Ms − α) = Re(e^{−2πiα}z^M), so A_{M,α} is the preimage of A_{1,α} (an open arc of length ½) under z ↦ z^M, and it is invariant
  under M-th roots of unity.
- h^♯(w) = Σ_k ĥ(r + kM)w^k has ‖h^♯‖ ≤ ‖h‖ and ĥ^♯(N′) = ĥ(N). Its coefficients below N′ are coefficients of h below N, so there are at
  most n nonzero ones.
- The identity z^r h^♯(z^M) = M^{−1}Σ_ζ ζ^{−r}h(ζz) holds coefficientwise. Cauchy–Schwarz holds a.e. on 𝕋.
- z ↦ z^M preserves the normalized measure, and ζA = A, which gives ∫_{A_{1,α}}|h^♯|² ≤ ∫_A|h|² ≤ ρ².
- Part (i) with F := A_{1,α} and ℓ = ½ gives √2(2e)^nρ^{1/4}, uniformly in M.

**Remark 9.2 — correct.** The example of Remark 8.3 (A₀ a half circle, head {0}, N = 1) has |ĥ(1)| ≍ ρ^{1/2}log(1/ρ), so ϑ < ½ is
necessary. "Terms at distance ≥ n/ℓ cost nothing" matches the proof of Lemma 9.1.

**Theorem F — correct; constant 128q log(2eq) confirmed.**
- Choice of E_k: the infimum α^{(q)} may not be attained, and the slack e^{−2Ca_kb_k} is harmless. Also δ_k ≤ ½ and
  log δ_k ≤ −Ca_kb_k for large k.
- The far parts for λ ≥ 0 and λ < 0 lie in ℝ₋, have measure ≤ b_k + |λ|, and their smallness integral is ≤ β_f(b_k). This is the
  same bookkeeping as Proposition 8.1(c), rechecked.
- Lemma 2.6 with Λ = 0 and u = u₃ = ¼ (2u + u₃ ≤ 1) gives L = 0, s ≤ 16a_k(b_k + |λ|), ĥ(D) = B̂(0), and ρ² = (5/3)δ_k ≤ 1.
- **Arc claim (as asked).** The proof of Lemma 2.6 sets F = {g = 0}. The proof of Lemma 2.2 states that {g ≠ 0} lies in the image of
  ωE in 𝕋. For E_k a union of ≤ q intervals with ω|E_k| ≤ ωa_k ≤ ½, the image is a union of p ≤ q arcs of total length ≤ ½. Its
  complement is a union of ≤ p gaps of total length ≥ ½, so one gap has length ≥ 1/(2p) ≥ 1/(2q). If E_k = ∅, the whole circle is
  free. Hence F contains (up to null sets) an open arc of length 1/(2q).
- Theorem E(i) with ℓ = 1/(2q) gives √2(2eq)^sρ^{1/(4q)}.
- The bound |f̂_{E_k}(λ)| ≤ 2√(9.6a_k)|B̂(0)| holds by Lemma 2.6.
- Exponent: (1/(4q))·½·log((5/3)δ_k) ≤ O(1) − Ca_kb_k/(8q). It beats 16 log(2eq)a_kb_k iff C > 128q log(2eq). The terms
  16 log(2eq)a_k|λ| and ½ log a_k are o(a_kb_k).
- Lemma 2.3 concludes, since δ_{E_k} → 0.

**Corollary F.1 — correct.** E = [x₀ − a/2, x₀ + a/2] gives α^{(1)}_f(a) ≤ 2∫_{a/2}^∞Φ². The statement includes f ∈ L² (the hostile-B fix).

**Remark 9.3 — correct.**
- Theorem A with Φ = f* (so Φ_a² = α_f(a) by Lemma 2.1(ii)) and Λ = b_k.
- Theorem C with κ = 2, η = ½: if inf Σ_k = −T ≤ −2b_k, then Σ_k ⊂ [−T, −T + b_k] ⊂ [−T, −T/2], with Λ_k = 0 ∈ [0, 2b_k]; otherwise
  Σ_k ⊂ [−2b_k, 0) and Λ_k = 2b_k. The constant is 96·2·log 2 + 384 log 384 = 192 log 2 + 384 log 384 ≈ 2418.1.

**Remark 9.4 — correct, modulo C1.** Kovrijkine's Lemma 1 is quoted accurately (see §4). The rest checks out:
- After translation, |φ(ξ + iy)| ≤ √a e^{πa|y|}.
- ∫_S|φ|² ≤ 2δ on S = [−2b, 0)∖Σ by (2.1), with |S| ≥ b. Chebyshev gives A ⊂ S with |A| ≥ b/2 and |φ|² ≤ 4δ/b on A.
- J = [−2b, |λ|] ∋ λ has |J| ≤ 3b. Rescaling gives |A|/|J| ≥ ⅙ and Y ≤ √a e^{4πa|J|}/X ≤ √a e^{12πab}/X.
- The lemma gives |φ(x₀)| ≤ (6c_K)^{log₂Y}·2(δ/b)^{1/2} ≤ Y^κ·2δ^{1/2}, hence X^{1+κ} ≤ (√a e^{12πab})^κ·2δ^{1/2}, hence
  X ≤ 2√a e^{12πab}δ^{1/(2+2κ)}.
- The threshold C > 24π(1 + κ) is correct, and with EV's constants κ = 2 log₂72 ≈ 12.34 it gives ≈ 1005.8.
- The only uncovered case is φ ≡ 0 on J (O2).

**Proposition 9.5 — correct.**
- Paley–Wiener (support in [−a/2, a/2]): ψ_± = e^{±πiaξ}φ is the Fourier–Laplace transform of a function supported in [0, a] (resp.
  [−a, 0]), so ψ_± ∈ H²(ℂ_±).
- The Poisson majorant of log|ψ_±| and Jensen with Q_ξχ_S/w and Q_ξχ_{ℝ∖S}/(1 − w) give
  log|φ(ξ)| ≤ πay + ½w log δ − ½ log(πy) + ½ log 2. Here Q_ξ ≤ 1/(πy) and the entropy term is ≤ log 2.
- Subharmonic averaging over |ξ − λ| = R uses the averages 2/π and −log 2, which gives 2aR + log(2/√(πR)) + (w̄/2) log δ.
- The Fubini kernel is K(σ) = (1/π²)∫_{−1}^{1}du/(1 + σ² − 2σu) = (π²σ)^{−1}log|(1+σ)/(1−σ)|, and ∫K = 1.
- (S − λ)/R = (−∞, −λ/R) ∖ (Σ − λ)/R.
- ‖K‖₂² = (2/π⁴)·4(π²/6 + π²/12) = 2/π², using the substitutions tanh and coth (checked by hand and numerically).
- Consequence: R_k = 32b_k/π² gives the margin ¼ and the threshold 512/π². Corollary F.1 follows.

**Proposition 9.6 and the paragraph before it — correct.**
- ‖e^{−W}h‖₂² ≤ ρ^{−2}∫_F|h|² + ∫_{𝕋∖F}|h|² ≤ 2.
- Re(1 + e^{it})² = 2 cos t(1 + cos t), so Re W ≥ −log(1/ρ) on 𝕋 and Re W ≥ 0 off A_{1,α}.
- min_{|w|≤½}Re(1 + w)² = ¼, attained at w = −½.
- Proof of the proposition: m₀ = min_𝕋 Re W; density of int(𝕋∖F) gives an arc U ⊂ 𝕋∖F inside {Re W < m₀ + ε}. The functions
  v_r = z^N(1 − r²)^{1/2}/(1 − r ζ̄₀z) satisfy |v_r|² = P_{rζ₀}, have no head, and give ∫_F|v_r|² → 0. They are admissible because
  ρ > 0. Then ‖e^{−W}v_r‖² → e^{−2Re W(ζ₀)}, and sup_{|z|≤r₀}Re W ≥ Re W(0) ≥ m₀.
- The remark on ρ = 0 is correct. For nowhere dense F, int(𝕋∖F) ⊃ 𝕋∖F̄ is dense.

**The remaining case and §10 (1)–(2).** These are consistent with Theorem E and §8. "Not thick by arcs at any single scale" (all M and c)
is equivalent to "contains no arc", since M = 1 is allowed. Such sets are indeed in the open case.

### 2. Numerics (evidence only; `code_audit2_v2/`)

| Check | Result |
|---|---|
| Lemma 9.1, 400 random heads (dense, lacunary, random; ℓ ∈ {1, ½, ¼, 0.1, 0.01}; n ≤ 12) | atoms in [0, ℓ/2]; ‖μ‖ ≤ 1; max \|μ̂(k_j)\| = 5e−14; min \|μ̂(N)\|/(ℓ/e)^n = 2.72 |
| Theorem E(i): extremal \|ĥ(N)\| over polynomial h (head + 36 tail terms), in 60-digit arithmetic (the arc Gram matrices have eigenvalues down to 1e−29) | feasible lower bounds never exceed √2(e/ℓ)^nρ^{ℓ/2}; maximal ratio 0.69 (ℓ ∈ {½, ¼}; lacunary and dense heads, n ≤ 4; ρ down to 1e−10); optimizer sanity check at n = 0 against the exact two-constants extremal |
| Theorem E(ii): combs, M ∈ {1, 2, 3, 5}, lacunary heads | maximal ratio 0.058; heads outside the residue class of N mod M decouple, as the proof predicts |
| Theorem F arc claim, 20 000 random unions of ≤ 8 intervals, random ω ∈ [1/(4a), 1/(2a)] | min (largest gap)·2q = 1.008 ≥ 1 |
| Proposition 9.5: K closed form vs definition; ∫K; ‖K‖₂²; the two integrals; circle averages | errors ≤ 1e−8 |
| Proposition 9.5 inequality for modulated C^∞ bumps (a ∈ {1, 2}, 3 shifts, b ∈ {½, 1, 2}, 4 values of λ, 4 values of R; 288 cases; δ ∈ [2.5e−8, 4.8e−3]) | holds; minimal margin 1.69 |
| §9.4 weight facts; constants 128 log(2e) = 216.72, 512/π² = 51.88, 2418.1, κ_EV = 12.34 | pass |

The writer's own `code/check_v2.py`, rerun from a `/tmp` copy, passes 28/28 with output identical to `code/check_v2_output.txt`.

### 3. `git diff e1a545c -- main.tex` outside Section 9
- No changed line lies in v1 lines 201–671, which hold Sections 2–7 and Proposition 8.1 with its proof, so these are unchanged.
- Changes outside Section 9:
  - the theorem environments thmE/thmF/corF1;
  - the abstract (new sentences on the Turán-type lemma, arcs and combs, and Theorem F; "main new tool" became "main tool for these
    results");
  - §1.3 (statements of Theorems E and F and Corollary F.1, the definition of α_f^{(q)}, the discussion; the (L\*) paragraph now says
    "For every F … it is open for general F");
  - §1.4 (one sentence), §1.5 (one new credit paragraph), §1.6 (scope sentence; organization);
  - §8 (one phrase, one bullet, two sentences in Remark 8.2);
  - §10 (first paragraph; open questions (1)–(3));
  - bibliography items [EV], [Ko], [PW].
- All of these are statements of the new results or consistency updates. None changes a version-1 result. Fixes S1–S3 and P1 concern
  this text.

### 4. References and cited statements
- **[Ko]** Kovrijkine, *Some results related to the Logvinenko–Sereda theorem*, Proc. Amer. Math. Soc. 129 (2001), no. 10,
  3037–3047, doi:10.1090/S0002-9939-01-05926-3. I read an archived copy of the publisher's PDF. Lemma 1 (p. 3040) reads:
  "Let φ(z) be analytic in D(0, 5) and let I be an interval of length 1 such that 0 ∈ I and let E ⊂ I be a measurable set of positive
  measure. If |φ(0)| ≥ 1 and M = max_{|z|≤4}|φ(z)|, then sup_{x∈I}|φ(x)| ≤ (C/|E|)^{ln M/ln 2} sup_{x∈E}|φ(x)|."
  - Remark 9.4 quotes this accurately, translated to x₀.
  - §1.5's "concerns analytic functions without a head" is accurate.
  - The writer could not access this text (STATUS.md); it has now been checked.
- **[EV]** Egidi–Veselić, Ann. Henri Poincaré 21 (2020), no. 12, 3757–3790, doi:10.1007/s00023-020-00957-7 (arXiv:1609.07020).
  - Theorem 4.1 is Kovrijkine's lemma for z₀ ∈ ℝ with (12/|A|)^{2 log M/log 2}, introduced as "formulated in Lemma 1 (and its proof)
    of [Kovrijkine's thesis] and [Kovrijkine 2001] where we refer for a proof".
  - Remark 4.2(3) is quoted in C1.
  - The numbering is confirmed: shared counter, §4. Only the verb "prove" is wrong (C1).
- **[PW]** Paley–Wiener, Amer. Math. Soc. Colloq. Publ. 19 (1934), doi:10.1090/coll/019. Standard use.
- **[Na]**: the new pointer Theorem 1.5 (Turán lemma), l. 1237–1246, is exact in `data/pdf/arch_paper.tex` (md5 347f6f8b…).
- Bibliographic data of [EV], [Ko] and [PW] agree with the DOI registration metadata (authors, title, journal, volume, issue, pages,
  year).

### 5. Credits and the open case
- §1.5 says that Theorem E and Theorem F for q ≥ 2 are new as far as we can tell, and that the arc case "may be known to experts". It
  says that the averaging device is not claimed as new, and that q = 1 and Corollary F.1 are "partly known" via Paley–Wiener and
  [Ko, Lemma 1], with the classical pointwise analogue recalled.
- This matches the second-pass verdict and hostile audit B §4.
- My own brief search found no earlier statement of a Turán-type lemma with a sparse head and an arbitrary H² tail on an arc or a
  comb. It found only Turán/Nazarov-type results for finite sums and subarc results for polynomials with bounded coefficients.
- The open case is stated correctly and consistently in three places: the end of §9.4, §10 (1)–(2), and Remark 8.2. It is heads
  spread over unboundedly many scales, with F containing neither a comb nor an arc of length bounded below; the first open case is the
  lacunary head with a nowhere dense F.
- The abstract, §1.6 and §10 keep "partial answer; Problem Q open".

### 6. Hygiene
- Clean build in a `/tmp` copy: three pdflatex runs, exit 0, no warnings, no undefined references, no over- or underfull boxes,
  21 pp. The rebuilt PDF text is identical to the repository PDF's text; the md5 differs only through timestamps.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. PDF Author is "Curated by Paata Ivanisvili"; Creator, Producer, Subject and
  Keywords are empty.
- The acknowledgment is exactly the mandated sentence.
- A scan of `main.tex` and the PDF text for company or lab names finds only the mandated acknowledgment.
- The STATUS.md version-2 md5 values (main.tex 1d83ab3d…, main.pdf 74098e9a…, 912 lines, 21 pp.) match the files.

### 7. Comparison with the verified scope (done last)
The coordinator's second-pass verdict lists as VERIFIED: constructor B's Theorem 1 (combs / half circle, √2·51200^nρ^{1/32}),
Corollary 4.3 (arcs), Theorem 2 (q intervals), Corollary 5.2 (with f ∈ L²) and Proposition 6.1 (with ρ > 0). It flags the blind's
stronger constants (√2(2e)^nρ^{1/4}, √2(e/ℓ)^nρ^{ℓ/2}, C > 128q log(2eq)) as single-verified, usable only with complete proofs.

Version 2 uses exactly these stronger constants, and the proofs in the paper are complete. This audit re-derived them independently,
and they imply the verified weaker forms, since 2e < 51200 and ρ^{1/4} ≤ ρ^{1/32}. The items beyond the verified list in STATUS.md
(Remark 9.3, Remark 9.4, Proposition 9.5 with 512/π², the §9.4 weight facts, the proof of Proposition 9.6) are all checked in §1
above.

The paper's claims stay within the verified scope plus these checked items. The only overreach is the literal wording of S1–S3, and
the precise statements in the paper are within scope. The hostile-B fixes (f ∈ L² in Corollary F.1; Remark 9.3 citing Theorems A and
C; the classical argument with S ⊂ ℝ₋ and E translated; ρ > 0 in Proposition 9.6; W independent of h) are all applied.

## Re-review of version 2, revision 1

**Verdict: PASS.** All required fixes of this audit are applied correctly, the other auditor's change in §9.3 is correct, nothing
else in `main.tex` changed, the paper builds cleanly, and the STATUS.md values match.

- Object: commit `41b2fce` (HEAD; no later commit touches the paper). `main.tex` has md5 5082bc3013f94738230855b9a402ee97 and 912 lines;
  `main.pdf` has md5 c3139111112bf76b69a04c44754cb357 and 21 pp. The working tree is unchanged. `AUDIT_paper_1_v2.md` was not read.
- Changed passages: `git diff -U0 fba5abd 41b2fce -- paper/semi-one-sided/main.tex` (the first v2 draft has md5 1d83ab3d…) has exactly
  six one-line hunks. They are at l. 58 (abstract), l. 208 (§1.3), l. 238 (§1.6), l. 789 (§9.3, first sentence), l. 792 (Remark 9.4) and
  l. 851 (§10). These are the six rows of `REVISIONS.md` ("Version 2, revision 1"). No theorem statement or constant changed.
- S1, S2, S3 and P1: the new text is, word for word, the replacement text in my table above. The abstract now says "an arc of fixed
  length (with constants depending on its length) or a comb of equally spaced arcs (with absolute constants)". §1.6 and §10 say "a comb,
  and … an arc of length bounded below, with constants depending on that bound (Theorem E)". §1.3 says "an arc of half the length".
- C1: the new text is "state this inequality with (12/|A|)^{2 log Y/log 2} on the right, referring to Kovrijkine's work [Ko] for the
  proof; they remark that they could reproduce the proof only with this extra factor 2 in the exponent". It differs from my wording
  only in "Kovrijkine's work [Ko]" and "this extra factor 2". Both are accurate: Egidi–Veselić refer to Kovrijkine's thesis and his
  2001 paper, and their own words are "this extra factor of two".
- The other auditor's change in §9.3 ("we may assume, after translating f, that E ⊂ [−a/2, a/2]") is correct.
  - Translating f multiplies f̂ and f̂_E by a unimodular factor. So |f̂| on ℝ₋, the concentration of f on intervals, and |f̂_E(λ)| are
    unchanged.
  - For E ⊂ [−a/2, a/2], the Paley–Wiener theorem makes f̂_E entire of exponential type πa: |f̂_E(ξ + iy)| ≤ √a e^{πa|y|} when ‖f‖₂ = 1.
  - Without the translation, the type claim fails for intervals not centred at 0, so this is a genuine correction.
  - The change agrees with Remark 9.4 and with the proof of Proposition 9.5, which already translate.
- Build: three pdflatex runs on a /tmp copy of `main.tex` all exit 0 and give 21 pp. The final pass has no warnings, no undefined
  references, and no overfull or underfull boxes. The rebuilt PDF has the same size (526 077 bytes) and the same text as the repository
  PDF; its md5 differs only through timestamps. PDF Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- Hygiene: the author line and the mandated acknowledgment are outside the diff and unchanged. No other company or lab names occur.
- STATUS.md (l. 368–369) records `main.tex` md5 5082bc30…, `main.pdf` md5 c3139111… and 21 pp., which match the files.
- The optional items O1–O6 were not applied. That is acceptable; O6 (Remark 8.2 wording) remains a possible polish, not a requirement.
