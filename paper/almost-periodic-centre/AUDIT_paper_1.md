# Paper audit 1 — paper/almost-periodic-centre

- **Paper:** `paper/almost-periodic-centre/main.tex` / `main.pdf`, "Almost periodicity at the centre from almost
  periodicity on the circle", 15 pp., commit 62ed83a7.
- **md5 checked at start:** `main.tex` a2ca6507eda1851670be5a33d8423638 (matches), `main.pdf`
  27c3f094345ad5ffbb91c2a98c5102f4 (matches).
- **Independence:** independent of paper audit 2 (not read).
- **Status:** COMPLETE
- **Scratch files:** `code_audit1/build_and_checks.txt` (build and rerun summary), `code_audit1/doi_check_out.txt`
  (registry metadata of the 12 DOIs).

---

## Verdict: PASS WITH FIXES

I read every statement and proof line by line. Every theorem, proposition, lemma and corollary is correct as stated,
and every proof is complete.

- **Scope of Theorem A (priority).** The proofs cover the full stated generality: f_k ∈ H^∞, almost periodicity at
  almost every boundary point, conclusion at every z ∈ 𝔻, and the vector-valued part (b). No restriction to the disc
  algebra, to every boundary point or to z = 0 is needed (§1.1 below).
- **Parts with a single upstream check.** The second proof of Theorem R, the outer-function proof of Theorem A′ and
  the Nevanlinna-class example (Proposition 6.1) are correct.
- **Remaining results.** Theorems B and C, Lemma 7.3, Corollary C and Proposition 3.3 are correct, and the hostile-audit
  fixes N1–N7 are all in the text.
- **Question, credits, bibliography.** The literal question is quoted verbatim from its source. Its negative answer is
  credited to the earlier preprint of the project, and nothing is overclaimed. Credits and the hedged novelty claims are
  appropriate. All 12 DOIs resolve to the cited works, and every theorem-level citation I could check is right.
- **Compliance and reproducibility.** Author line, acknowledgment and writing rule are complied with. The PDF rebuilds
  reproducibly (15 pages, clean log, identical up to dates and /ID). `code/checks.py` reproduces its committed output
  byte for byte.

**One required fix**, in a remark of the open-questions section (not in a main result). The paper justifies the
absolutely continuous case of Question 3 "by Theorem A(b)". But Theorem A(b) gives almost periodicity only in the sense
of Definition 2.6 (relatively compact translates). Getting from there to Bohr almost periodicity of a scalar sequence
needs the converse implication, which §2 says the paper does not need. The claim itself is true and follows from the
proof of Theorem A(a). R1 replaces the sentence.

---

## Required fixes

### R1. §8, paragraph after Question 3 (`main.tex` line 572), first sentence

Old text:

```latex
For $\mu\ll m$ the answer is positive by Theorem~\ref{thm:A}(b) (approximate the density in $L^1$ by functions in $L^2$), and for discrete $\mu$ it is positive trivially.
```

New text:

```latex
For $\mu\ll m$ the answer is positive by the proof of Theorem~\ref{thm:A}(a) with $P_z\dd m$ replaced by $\mu$: the function $x\mapsto\int_\T\tilde a^\zeta(x)\dd\mu(\zeta)$ is continuous on $X_\Gamma$ and equals $\int_\T f_k\dd\mu$ at $x=\iota(k)$, so Lemma~\ref{lem:compact}(ii) applies. For discrete $\mu$ it is positive trivially.
```

**Why the old sentence has a gap.** Theorem A(b) says that k ↦ f_k^* is almost periodic in L^p in the sense of
Definition 2.6. Pairing with a density therefore gives a scalar sequence with relatively compact translates. The
paper's definition of almost periodicity for scalar sequences is Bohr's: a uniform limit of trigonometric polynomials.
To get there one needs the converse implication for scalar sequences (Bochner's criterion on ℤ). The remark after
Definition 2.6 (line 241) says "we do not need the converse", and hostile-audit fix N4 removed exactly this dependence
from the proof of Theorem A.

**Why the new sentence is correct.** It uses only what the proof of Theorem A establishes:
- the set E′ has full m-measure, hence full |μ|-measure;
- ζ ↦ ã^ζ(x) is Borel and bounded (the "Measurability" paragraph);
- continuity in x follows by dominated convergence with respect to |μ|;
- ã^ζ(ι(k)) = f_k^*(ζ) = f_k(ζ) for ζ ∈ E′, because f_k ∈ A(𝔻) in Question 3.

All macros and labels in the new text already exist in the paper. With R1, line 241 stays true.

**No change is needed to the next sentence** ("If k ↦ f_k were almost periodic in the norm of A(𝔻), the answer would be
positive for every μ"). It is correct without the converse. Relative compactness of {f_k} in C(𝕋) gives equicontinuity,
so ζ ↦ (f_k(ζ))_k is continuous from 𝕋 into the closed space of Bohr almost periodic sequences with the sup norm.
Hence (∫ f_k dμ)_k is a uniform limit of finite linear combinations of boundary sequences.

---

## Optional suggestions

- **O1 (§8, first paragraph, line 550).** The phrase "the gap between Theorem A′ and Proposition 6.1 concerns a uniform
  bound on ∫ log⁺|f_k^*| dm" can be misread. The functions of Proposition 6.1 satisfy even the majorant condition
  (|f_k^*| ≤ e^{−1}); Theorem A′ does not apply to them because they are not in N⁺. Possible wording:
  "For the integrability condition, the case left open by Theorems~\ref{thm:Aprime} and~\ref{thm:B} and
  Proposition~\ref{prop:nevanlinna} is that of functions in $H^\infty$ with only a uniform bound on
  $\int_\T\log^+|f_k^*|\dd m$, which is weaker than a bound on $\int_\T\log^+\sup_k|f_k^*|\dd m$."
- **O2 (§6.1, line 410).** The definition of N⁺ uses f^* before the text says that functions in N have radial limits.
  One could state "functions $f\in N$ have radial limits $f^*$ almost everywhere" before the definition of N⁺.
- **O3 (precise textbook citations).** The chapter-level citations are acceptable for standard facts. Where precise
  numbers are available they help the reader:
  - [Dur, Chapter 2] (line 410): N⁺ is treated in Section 2.5 of the book. Smirnov's theorem (f ∈ N⁺ and f^* ∈ L^p
    imply f ∈ H^p; used here for p = ∞) is its Theorem 2.11, as independent works cite it.
  - [Rud62, Chapters 1 and 2] (proof of Lemma 2.5): the facts used are the duality theorem and the identification of
    the dual of a quotient with the annihilator. In my recollection these are Theorems 1.7.2 and 2.1.2; please check
    against the edition cited.
  - [Kat, Chapter I] (uniqueness of Fourier–Stieltjes coefficients): Section I.7, with the same caveat.
  - Already precise and confirmed: [AFP, Theorem 2.28], [Rud87, Theorem 17.13], [dLG, Theorem 3.1] and the [Pre]
    numbers (see §4).
- **O4 ([Pre], line 622).** "preprint, 2026" gives no locator. [Pre] carries the credit for the negative answer to the
  literal question and the earlier "remains open" statements, so a version date or another stable identifier would help
  once one exists.
- **O5 (Bohr's convolution theorem, §1.4 and Corollary 2.2).** "compare [Boh1, Bes]" is adequate, because the paper
  proves the discrete version in full. A section number in [Bes] or [Boh1] would help readers who want the classical
  statement.
- **O6 (outside the paper, `code/checks.py`).** Some section headers of the script use stale numbers ("Remark 4.1",
  "Prop. 6.2", "inequality (6.1)"). The paper's numbers are Remark 4.3, Proposition 6.1 and (6.2). See §6.

---

## 1. Statements and proofs

I checked all statements and proofs line by line against `main.tex`. "Correct" below means the statement is true as
stated and the proof is complete.

### 1.1 Priority: scope of Theorem A

**What is stated (§1.3).** Assume f_k ∈ H^∞ (k ∈ ℤ), sup_k ‖f_k‖_∞ < ∞, and (f_k^*(ζ))_k is Bohr almost periodic for
almost every ζ. Then:
- (a) for every z ∈ 𝔻, (f_k(z))_k is Bohr almost periodic, with spectrum in a fixed countable set Λ₀;
- (b) k ↦ f_k^* is almost periodic in L^p (1 ≤ p < ∞), and k ↦ f_k restricted to r𝔻̄ is almost periodic in C(r𝔻̄),
  both in the sense of Definition 2.6.

The disc-algebra version (every ζ, z = 0) is the stated special case. Since the upstream verification concentrated on
that version, I checked each step where the generalisation could fail.

1. **Boundary values almost everywhere.** §3.1 fixes the Borel representative g^*(ζ) = lim_N g((1 − 1/N)ζ), set to 0
   where the limit does not exist. Fatou's theorem gives existence almost everywhere, g = P[g^*] and |g^*| ≤ ‖g‖_∞;
   for g ∈ A(𝔻), g^* = g on 𝕋 everywhere. §4 (line 323) takes a Borel set E of full measure on which all limits exist
   and the boundary sequence is almost periodic. Such an E exists because the exceptional set lies in a Borel null set,
   so the proof never needs measurability of the set of "almost periodic points". Correct.
2. **Measurability of the Bohr coefficients.** In Step 1 (line 325) the averages F_K(ζ,λ) are Borel on 𝕋 × 𝕊 and
   converge at every point to a(ζ,λ) (taken as 0 off E), so a is jointly Borel. The Borel measurability of
   ζ ↦ ρ̂_ζ(n), used in Proposition 3.3, follows. Correct.
3. **Analytic dependence.**
   - For fixed λ, Lemma 3.1 applied to the averages G_K = (2K+1)^{-1} Σ_{|k|≤K} e^{−ikλ} g_k (bounded by 1) gives
     A_λ = P[a(·,λ)] ∈ H^∞.
   - For the products, G_{K,h} = (2K+1)^{-1} Σ_{|k|≤K} g_k g_{h−k} is bounded by 1 and G_{K,h}^* → c_h on E
     (line 342). So c_h(ζ) = Σ_λ a(ζ,λ)² e^{ihλ} (Corollary 2.2) has vanishing negative Fourier coefficients.
   - Lemma 3.1 needs only bounded almost-everywhere convergence of boundary functions, which is exactly what H^∞ data
     provide.

   Correct.
4. **Fibrewise F. and M. Riesz theorem for H^∞ data.**
   - Lemma 3.2 is stated for arbitrary complex Borel measures on 𝕋 × 𝕊 whose Fourier–Stieltjes coefficients vanish
     for negative 𝕋-index. No continuity in ζ is used.
   - The conditional measures are τ-measurable ([AFP, Theorem 2.28]; fix N2). The fibre argument uses only that, for
     each n, the measure g_p dτ has all Fourier–Stieltjes coefficients zero.
   - In Proposition 3.3 the measure R is built from m and the Borel functions ζ ↦ ρ̂_ζ(n), which is exactly the H^∞
     situation.

   Correct.
5. **From z = 0 to every z, and part (b)** (proof of Theorem A, lines 388–396; fix N4).
   - For ζ in a Borel set E′ of full measure, ã^ζ ∈ C(X_Γ) and a^ζ = ã^ζ ∘ ι. The map ζ ↦ ã^ζ(x) is Borel, as a
     pointwise limit of the f^*_{k_j}.
   - G_z(x) = ∫ ã^ζ(x) P_z(ζ) dm is continuous by dominated convergence, and G_z(ι(k)) = ∫ f_k^* P_z dm = f_k(z) for
     every z ∈ 𝔻 by the Poisson representation of H^∞ functions. Lemma 2.5(ii) gives Bohr almost periodicity, and
     dominated convergence in the averages gives spectrum in Λ₀.
   - For (b): x ↦ ã^·(x) ∈ L^p is continuous on the compact group X_Γ (dominated convergence, p < ∞), hence uniformly
     continuous, and it equals f_k^* at ι(k). Relative compactness of translates follows. Composing with the Poisson
     operator gives the C(r𝔻̄) statement.

   Correct.

Conclusion: Theorem A holds as stated, and no restriction is needed.

### 1.2 Section 2 (almost periodic sequences)

- **(T) and Lemma 2.1 (means, Parseval):** correct. Fix N1 is present: \overline{c_λ(y)} notation, and "every limit
  point" for complex sequences.
- **Corollary 2.2 (discrete Bohr convolution with squares, not moduli):** correct. I checked the coefficients of the
  reflected sequence k ↦ b_{h−k}, which give the factor c_λ(a)c_λ(b)e^{ihλ}.
- **Lemma 2.4:** correct. (a) Return times are relatively dense: the cell argument works with
  ℓ = max_r n_r − min_r n_r + 1. (b) An almost periodic u with M(|u|²) = 0 vanishes: counting blocks gives
  liminf M_K(|u|²) ≥ η/(2ℓ).
- **Lemma 2.5 (X_Γ):** correct. Covers density of ι(ℤ), C(X_Γ)∘ι ⊂ AP, and the continuous extension ã when the spectrum
  lies in Γ: translates are totally bounded, subsequential limits are identified by Lemma 2.4(b), interleaving gives
  independence of the sequence, and a diagonal choice gives continuity.
- **Definition 2.6 and the remark after it (line 241):** correct for all the main proofs. Its only conflict is the
  sentence fixed by R1.

### 1.3 Section 3 (boundary values, fibrewise F. and M. Riesz)

- **Lemma 3.1:** correct (coefficients of z^p G_K, dominated convergence, Fatou).
- **Lemma 3.2:** correct.
  - The polar density and the fibre integrals are τ-measurable (N2). Uniqueness of Fourier–Stieltjes coefficients is
    applied to g_p dτ on 𝕊, and the F. and M. Riesz theorem is applied fibrewise.
  - The attribution remark is accurate: de Leeuw–Glicksberg Theorem 3.1 with ψ(j,n) = j and the one-parameter subgroup
    t ↦ (e^{it}, 0), plus Forelli and Asmar–Montgomery-Smith (fix N3).
  - I checked against the original paper. Theorem 3.1 there says that a φ-analytic measure is "absolutely continuous in
    the direction of φ". By their §2 definition, this means it annihilates every Borel set that meets each coset of
    φ(ℝ) in a set of linear measure zero, which is the paper's paraphrase. The sign convention is immaterial, since this
    class of sets is the same for φ and −φ.
- **Proposition 3.3 (no moving atoms):** correct, parts (a)–(c), including the two dominated-convergence steps in (c).
- **Remark 3.5:** correct. For the measures N^{-1} Σ_{ξ^N = ζ} δ_{arg ξ}, the coefficients are analytic in ζ for n < N
  but not for n = N, so no finite set of indices suffices.

### 1.4 Section 4: Theorem R

- **First proof:** correct. ρ_ζ = Σ_λ a(ζ,λ)² δ_λ has ‖ρ_ζ‖ ≤ 1, Borel coefficients c_h and analytic dependence (§1.1,
  items 2–3). Proposition 3.3 then concentrates ρ_ζ on its Λ₀ for almost every ζ, and this set coincides with the Λ₀ of
  Theorem R because {a² ≠ 0} = {a ≠ 0}.
- **Second proof** (from the blind reconstruction only): correct.
  - G_{K,h}(z) is written in two ways: as a double integral of the two-point averages against P_z(ζ)P_z(ξ), and as the
    integral of the diagonal averages against P_z(ζ).
  - Two-point side: for almost every pair (ζ,ξ), only frequencies common to both spectra contribute. By Tonelli, and
    because a(·,λ) = 0 almost everywhere for λ ∉ Λ₀, only λ ∈ Λ₀ survive. In the limit this side equals
    Σ_{λ∈Λ₀} A_λ(z)² e^{ihλ}.
  - Diagonal side: by analyticity A_λ² = P[a(·,λ)²], and the partial sums are bounded by 1. Comparing the two sides gives
    P[d_h] ≡ 0 for the bounded Borel function d_h = Σ_{λ∉Λ₀} a(·,λ)² e^{ihλ}.
  - Taking the mean over h (lines 375–379) then gives a(ζ,λ) = 0 for λ ∉ Λ₀ and almost every ζ.
- **Remark 4.3:** correct. Fix N7 is present: the one-sided products of z^k vanish unless ζ = ±1. For the harmonic family,
  Λ₀ = ∅ and c_{−1} = ζ̄.

### 1.5 Section 5: Theorem A; Remark 5.1

- **Theorem A:** see §1.1, item 5.
- **Remark 5.1 (no almost periodicity in the norm of H^∞, even in A(𝔻)):** correct. Checked: ψ_l = ((1 + w̄_l z)/2)^{l⁴},
  the bound cos t ≤ e^{−t²/2} for |t| ≤ π/2, limit-periodicity through S_M, and ‖f_q − f_0‖_∞ = ‖ψ_{ν(q)+1}‖_∞ = 1.

### 1.6 Section 6: Theorem A′, Proposition 6.1, Theorem B, Remark 6.3

- **Theorem A′.** The proof in the paper (division by an outer function) comes from the blind reconstruction, so it had
  a single upstream check. It is correct:
  - f^♯ = sup_k |f_k^*| is measurable and finite almost everywhere, and w = max(1, f^♯) has log w ∈ L¹.
  - The outer function O of w has |O| ≥ 1 in 𝔻 and |O^*| = w almost everywhere.
  - g_k = f_k/O ∈ N⁺ with |g_k^*| ≤ 1 almost everywhere, so ‖g_k‖_∞ ≤ 1 by Smirnov's theorem.
  - For almost every ζ, (g_k^*(ζ))_k = O^*(ζ)^{−1}(f_k^*(ζ))_k is almost periodic. The §3.1 representative agrees with
    this almost everywhere.
  - Theorem A applies to the g_k at every z, and multiplying by O(z) gives the conclusion.
- **Proposition 6.1** (example from the blind reconstruction only): correct.
  - φ_l = exp(2lz/(1 − z)) = e^{−l}/S_l, with |φ_l| = e^{−l} on 𝕋∖{1}.
  - log⁺|φ_l(rζ)| ≤ l·Re((1 + rζ)/(1 − rζ)), whose integral is l, so φ_l ∈ N (and φ_l ∉ N⁺).
  - The series f_k = Σ_l 1[k ≡ 2^{l−1} mod 2^l] φ_l converges uniformly in k for ζ ≠ 1.
  - f_k(0) = 1 − δ_{k0} is not almost periodic (Lemma 2.4(b)).

  The example satisfies even the majorant condition, so it shows exactly that N⁺ cannot be replaced by N, as the paper
  says.
- **Theorem B:** correct.
  - The choice μ_l ≤ 4^{−l} with μ_l Φ(2βl/μ_l) ≤ 2^{−l} is possible because Φ(t)/t → 0.
  - The arcs J_l are disjoint. h_l = −l + c_l ψ_l satisfies ∫ h_l = ls and h_l ≤ 2βl/μ_l.
  - φ_l = e^{F_l} ∈ A(𝔻) (absolutely convergent Fourier series), with |φ_l| = e^{h_l} on 𝕋 and φ_l(0) = e^{ls}.
  - log⁺ sup_k |f_k| ≤ Σ_l 1_{J_l}·2βl/μ_l, so the Orlicz integral is at most Φ(0) + Σ_l 2^{−l}, using monotonicity
    of Φ.
  - Boundary limit-periodicity holds with explicit 2^M-periodic approximants.
  - Centre: for s = 0, f_k(0) = 1 − δ_{k0}. For s = log 2, f_k(0) = 2^{ν(k)+1}, and the counting bound
    Σ_{k≤K} 2^{ν(k)+1} ≥ (log₂K − 3)K holds (checked with J = ⌊log₂K⌋ − 1, #{k ≤ K : ν(k) = j} ≥ K/2^{j+1} − 1 and
    2^{J+1} ≤ K). This rules out every Besicovitch almost periodic extension.
- **Remark 6.3 (non-monotone Φ via Φ^♯):** correct.

### 1.7 Section 7: Weyl and Besicovitch

- **One-sided notions:** the intrinsic notions and those of [Pre] are defined consistently.
- **Lemma 7.1:** correct. Covers bounded approximants with |Q| ≤ C + ε (truncation on the torus), means, the algebra
  property and Parseval.
- **Theorem C:** correct. It rests on the Hilbert-space structure of M(x ȳ), the bound 1 + n in Step 3, measurability
  of a(ω,λ), and the Besicovitch case with averages M_K.
- **Remark after Theorem C (line 515):** correct. The sequences (ζ^k) give δ_{k0}, which is Weyl almost periodic with
  seminorm 0 but not Bohr almost periodic.
- **Lemma 7.3:** correct, including the bookkeeping (2C+2) L_{i_K} ≤ 2^{−i_K−1} T_{i_K−1} and the bounded extension
  |a^♯| ≤ C + 1 in the Besicovitch case (fix N6).
- **Corollary C:** correct. P_z dm has the same null sets as m, bounded harmonic functions satisfy f = P[f^*], and
  Lemma 7.3 converts between the intrinsic notions and those of [Pre].

### 1.8 Section 8: Remark 8.1 and Questions 1–3

- **Remark 8.1 (Jensen reduction):** correct. Uses log⁺|a − b| ≤ log 2 + log⁺|a| + log⁺|b|, Jensen's inequality,
  Fatou's lemma, and the Cauchy property and continuity as in Lemma 2.5(iii) (fix N5).
- **Questions 1–3:** precise.
- **Comments after Question 1:** correct. Examples of the form f_k = φ_{ν(k)+1} with φ_l^* → 0 almost everywhere and
  |φ_l(0)| ≥ 1 must violate the bound, and Proposition 6.1 handles the class N.
- **Comments after Question 2:** correct. The functions z^k show the vanishing part is needed, and Corollary C gives
  Weyl almost periodicity.
- **Comments after Question 3:** first sentence, see R1. The other two sentences are correct.

### 1.9 Hostile-audit fixes

All seven fixes are present and correct:
- N1: notation in Lemma 2.1 and Corollary 2.2.
- N2: τ-measurable conditional measures in Lemma 3.2.
- N3: statement and citation of de Leeuw–Glicksberg Theorem 3.1, and Forelli.
- N4: the ℤ-replacement for the centre statement (the constructor's part (c), now Theorem A(a)), which uses G_z and
  Lemma 2.5(ii) instead of Bochner's criterion.
- N5: the Cauchy sentence in Remark 8.1.
- N6: the bounded extension in Lemma 7.3(ii).
- N7: ζ = ±1 in Remark 4.3.

R1 is the one place where the dependence removed by N4 comes back.

---

## 2. The literal question, its source, and the open questions

- **The quotation.** The quotation in §1.1 (lines 57–60) agrees verbatim with the catalogue entry
  `catalog/papers/W001.md` (problem 3), apart from the TeX markup of the formulas, which the paper mentions. It also
  agrees with the three archived captures of the page in `data/pdf/W001/`, whose problem lists are byte-identical
  (md5 c2c34084dbb3a45b258164b6d4c17050). The problem title, the opening sentence of the page, the former URL and the
  three capture dates are correct. §1.1 correctly lists the three ambiguities: index set, uniform bound, and notion of
  almost periodicity.
- **Credit for the negative answer.** The negative answer to the literal question is credited to [Pre] in the abstract,
  in §1.2 and in the table of §1.3. I checked the theorem numbers against the source of [Pre]
  (`paper/mini-observations/main.tex`; its title matches the bibliography entry):
  - Proposition 4.2: the functions z^k;
  - Theorem 4.4: the unbounded limit-periodic example with centre 1 − δ_{k0};
  - Proposition 4.5: failure of Besicovitch almost periodicity;
  - Lemma 4.3: the outer-function construction.
- **No overclaim.** The paper claims a positive answer for the natural version (Theorem A) and for the bounded
  Weyl/Besicovitch versions (Corollary C). These are exactly the cases [Pre] lists as open, and the paper reports
  [Pre]'s statements accurately.
- **Open questions.** I ran a quick literature search on almost periodic boundary sequences of analytic functions, on
  one-sided asymptotically almost periodic families, and on pairings with singular measures or weak almost periodicity
  in the disc algebra. It found nothing relevant, so Questions 1–3 appear to be open as far as I can tell. They are
  consistent with the paper's results: Question 1 sits between Theorem A′ and the examples, Question 2 is consistent
  with z^k and Corollary C, and Question 3 with Remark 5.1.

## 3. Credits and novelty

- **Bohr's convolution theorem.** Corollary 2.2 is called "a discrete form of Bohr's convolution theorem; compare
  [Boh1, Bes]" and is proved in full. Appropriate.
- **de Leeuw–Glicksberg.** I confirmed Theorem 3.1 and the definition behind it in the original paper, and the
  specialisation used is right. Forelli [For] and Asmar–Montgomery-Smith [AMS] are suitable additional references. The
  paper calls its own disintegration proof "standard", which is fair.
- **Besicovitch and Bochner.** Both are cited in the right roles: [Bes] for mean almost periodicity, and [Boc27, Boc33]
  for Bochner's definition of vector-valued almost periodicity.
- **Standard H^p facts.** Fatou's theorem, the Poisson representation, Smirnov's theorem, outer functions and Jensen's
  inequality are cited to textbooks, which is fine.
- **Novelty.** My own searches covered Nazarov's question, bounded analytic families with almost periodic boundary
  values, rigidity of boundary spectra, and averages of measurable families of Weyl/Besicovitch almost periodic
  sequences. They found no prior treatment of the problem.
  - The closest classical result, Bohr's theorem on analytic almost periodic functions in a strip [Boh3], is mentioned
    with the correct distinction.
  - Work on algebras of semi-almost-periodic functions and recent work on mean, Besicovitch and Weyl almost periodicity
    in dynamics is unrelated, or does not contain Theorem C.
  - The novelty sentence is suitably hedged: "As far as we can tell"; Theorem C and Lemma 7.3 are "elementary and may
    be folklore"; Theorem B is "a modification of [Pre, Theorem 4.4]".
  - The reduction to a common countable spectrum is credited to the openness check of the project (line 136).

## 4. Bibliography

- **DOIs.** All 17 entries are cited. Twelve carry DOIs (AFP, AMS, Boc27, Boc33, Boh1, Boh3, Bog, dLG, For, Gar, Kat,
  Rud62), and each resolves to registry metadata whose title, journal or series, volume, issue, pages, year and
  authors agree with the entry (`code_audit1/doi_check_out.txt`). The registry writes "bochner" in lower case in the
  [AMS] title; the paper's capital B is correct.
- **Entries without a DOI.** Bes (1932, reprint 1955), Dur (1970, reprint 2000), Rud87 (third edition, 1987), Naz
  (former URL plus the archived copy of 16 June 2010) and Pre (see O4) are correct as far as I checked.
- **Theorem-level citations confirmed.**
  - [AFP, Theorem 2.28]: the disintegration theorem (§2.5 of that book).
  - [Rud87, Theorem 17.13]: the F. and M. Riesz theorem.
  - [dLG, Theorem 3.1]: checked in the original.
  - [Pre]: numbers checked in its source.
- **Chapter-level citations (flagged).** [Rud62, Chapters 1 and 2], [Kat, Chapter I], [Gar, Chapters I–II],
  [Gar, Chapter I], [Gar, Chapter II], [Dur, Chapter 2], [Bog, Chapter 10] (the optional Borel choice of conditional
  measures) and "compare [Boh1, Bes]". All concern standard facts and none is wrong. Precise numbers for some are
  proposed in O3 and O5.

## 5. Author line, acknowledgment, writing rule

- **Author line.** `main.tex` line 44 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The PDF shows exactly
  "Curated by Paata Ivanisvili", and the PDF Author field is the same.
- **Acknowledgment.** The acknowledgment (line 575) is the only mention of software tools. A case-insensitive search of
  `main.tex` and of the extracted PDF text finds such names on that line only, and the PDF Creator and Producer fields
  are empty.
- **Writing rule.** The paper contains no e-mail addresses and no company names outside the acknowledgment. The
  bibliography names only authors, journals, book series and the former university web page. The project's writing
  rule (no company names; author name as prescribed) is satisfied.
- **This audit.** This report and the scratch files contain no company or tool names and no e-mail addresses.

---

## 6. Compilation and numerical checks

**Build.** Fresh copy of `main.tex` in `/tmp/audit1_build`, four passes of
`timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`; all four exit 0.

- Final log: no warning, error, overfull or underfull box, undefined or multiply defined label or citation, and no rerun
  request. The only matches of a case-insensitive grep for `warning|error|overfull|underfull|undefined|multiply|rerun`
  are the package-info lines of `infwarerr` and `rerunfilecheck` ("File `main.out` has not changed").
- Rebuilt PDF: 15 pages, 510194 bytes (same size as the committed file). `pdftotext -layout` output is identical to that
  of the committed PDF. A byte comparison finds 68 differing bytes, all inside `/CreationDate`, `/ModDate` and the
  trailer `/ID`. So the committed PDF is reproducible up to dates and /ID.
- Metadata (`pdfinfo`, rebuilt and committed alike): Title = paper title, Author = "Curated by Paata Ivanisvili",
  Creator and Producer empty, no XMP metadata stream, PDF 1.5, letter paper.

**Numerical checks.** `code/checks.py` (md5 c6c035e67d8198446db3f4aae59130fa, as in STATUS) copied to `/tmp/audit1_code`
and run as `OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 checks.py` (3.2 s, one core). Its output is byte-identical
to the committed `code/checks_out.txt` (md5 36d2ec40500d8e462f95bd37d8dceafb). I read the output against the paper.
Sections 1–7 support Corollary 2.2 (squares rather than moduli), Remark 4.3 (harmonic family), the choice (6.2) and the
construction in the proof of Theorem B, the counting bound in that proof, Proposition 6.1 and Remark 5.1. No proof uses
the numerics, and none of them disagrees with the paper. Cosmetic: the section headers of the script use stale numbers
("Remark 4.1", "Prop. 6.2", "inequality (6.1)"). In the paper these are Remark 4.3, Proposition 6.1 and (6.2). This is
outside the paper (optional suggestion O6).

A summary of the build and the rerun is in `code_audit1/build_and_checks.txt`; the DOI metadata is in
`code_audit1/doi_check_out.txt`.

---

## Confirmation round (revision 1)

**Verdict: PASS.** My required fix R1 and the adopted suggestions O1–O3 are applied correctly. Every other change of
revision 1 is correct and introduces no error or overclaim. The paper builds cleanly (16 pages), and the numerical
checks reproduce their committed output.

**md5s checked** (revision 1, commit 374e65bd). Working tree and commit agree, and each value matches the one stated in
`REVISIONS.md`:

| file | md5 |
|---|---|
| `main.tex` | 12a446493582d2457513a7a0253985e3 |
| `main.pdf` | 7a1818b8d10be502af444d99ed64ae73 |
| `code/checks.py` | 95031fb3903df9d9b9a7c96789b0f49b |
| `code/checks_out.txt` | c478c279d1d00b5604668179c4ee9c00 |

**What I read.** `REVISIONS.md`, and `git diff 62ed83a7 374e65bd` for `main.tex` and `code/` (text files only). The
diff of `main.tex` has nine changed lines (128, 148, 227, 276, 318, 410, 438, 550, 572), as listed in `REVISIONS.md`.
A script confirmed that all 50 old and new snippets quoted in `REVISIONS.md` occur on the stated lines of the revision 0
and revision 1 files. No statement of a theorem, proposition, lemma, corollary, definition or question changed. All 46
labels have the same numbers as in my revision 0 build (`.aux` comparison).

### (1) My required fix and adopted suggestions

- **R1 (line 572):** applied verbatim. The old sentence no longer occurs, and the new text begins line 572 exactly as
  written in R1. The rest of the paragraph is unchanged. The remark after Definition 2.6 ("we do not need the
  converse") is now true throughout the paper.
- **O1 (line 550):** applied verbatim. The following sentence ("The following remark reduces this case to spectral
  rigidity") now refers correctly to the H^∞ case treated in Remark 8.1.
- **O2 and O3 for Duren (line 410, merged with the other audit's S1):** f^* is now defined for f ∈ N before the
  definition of N⁺ uses it. N⁺ is cited to [Dur, Section 2.5] and Smirnov's theorem to [Dur, Theorem 2.11], both
  correct.
- **O3 for Rudin (line 227):** [Rud62, Theorems 1.7.2 and 2.1.2] is correct. Independent citing works give Theorem
  1.7.2 (p. 28) as the Pontryagin duality theorem and Theorem 2.1.2 (p. 35) as the identification of the annihilator
  of H with the dual of G/H. These are exactly the two facts used in Lemma 2.5(i).
- **O3 for Katznelson (line 276):** [Kat, Section I.7] is correct. Section I.7, "Fourier coefficients of linear
  functionals", contains "Corollary (Uniqueness theorem). If μ̂(n) = 0 for all n, then μ = 0" (checked in the text of
  the third edition).
- **O4 and O5:** not adopted. Both were optional, and the reasons given in `REVISIONS.md` (D) are acceptable.

### (2) The other changes

- **Merged S1/O2 sentence and the added citation (line 410):** correct. §3.1's formula
  f^*(ζ) = lim_N f((1 − 1/N)ζ), with value 0 where the limit does not exist, defines a Borel function for every
  f ∈ N. It agrees almost everywhere with the radial limit, which exists almost everywhere by the cited [Dur,
  Chapter 2]. The proof of Theorem A′ uses f^* only in this sense. The list of standard facts that follows is
  unchanged apart from the moved clause.
- **S4 in the reviser's wording (line 148):** "Proposition 3.3 is a short consequence of Lemma 3.2, that is, of [dLG,
  Theorem 3.1]". This is accurate: Proposition 3.3 follows from Lemma 3.2 by a brief measure-theoretic argument, and
  Lemma 3.2 is a special case of [dLG, Theorem 3.1]. The sentence lowers the novelty claim and is consistent with the
  earlier description of Lemma 3.2 in §1.4.
- **S6 in the reviser's wording (line 148):** "Almost periodic functions on locally compact abelian groups, hence on ℤ,
  and the Bohr compactification are also discussed in [Kat, Section VII.5] and [Rud62, Section 1.8]". Correct. The
  publisher's table of contents of Katznelson's third edition lists VII.5, "Almost-periodic functions and the Bohr
  compactification" (p. 229), and its text treats AP(G) for any locally compact abelian group G. Section 1.8 of Rudin
  is "The Bohr compactification". The word "also" keeps the sentence consistent with the preceding one, which says the
  classical sources treat functions on ℝ. No overclaim.
- **S8 (line 318):** correct. For an inner function θ with θ(0) = 0, the Clark measure σ_α is defined by
  P[σ_α] = Re((α + θ)/(α − θ)). For θ = z^N it equals Σ_{ξ^N=α} δ_ξ/|θ′(ξ)| = N^{−1} Σ_{ξ^N=α} δ_ξ, which is μ_α
  written in the coordinate arg.
- **S2, table row of Theorem B (line 128):** "Φ(t) = o(t) nondecreasing" matches the hypotheses of Theorem B. The cell
  is split over two lines with a top-aligned nested tabular. On page 3 of my build the first line sits on the row's
  baseline, the table fits the text width, and the log has no overfull box.
- **S3, renaming the bumps to χ_l (line 438):** all seven occurrences are renamed. χ_l occurs only on line 438, and ψ_l
  now occurs only in Remark 5.1 (line 404).
- **Script changes:** in `code/checks.py`, the variable `psi` and its printed label in section 4b become `chi`, and the
  remaining `psi` (section 7) is the ψ_l of Remark 5.1, consistent with the paper. The three corrected references
  (Remark 4.3, (6.2), Proposition 6.1) are right. In `checks_out.txt` only labels change: after undoing the three
  reference changes and the `chi`/`psi` rename, the new output is byte-identical to the revision 0 output, so every
  number is unchanged.

### (3) Build, metadata and checks

- **Build:** fresh copy of `main.tex` in `/tmp/audit1_conf/build`, four passes of
  `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`; all exit 0.
- **Log:** no warning or error, no overfull or underfull box, no undefined or multiply defined label or citation, and
  no rerun request. The only grep matches are package-information lines.
- **PDF:** 16 pages, 512387 bytes. Against the committed `main.pdf`, 68 bytes differ, all inside `/CreationDate`,
  `/ModDate` and the trailer `/ID`, and the extracted text is identical. The page count rose from 15 to 16 because
  about eight lines were added, which pushes the last bibliography entries to page 16; the layout was not compressed.
- **Metadata:** Title is the paper title, Author is "Curated by Paata Ivanisvili", Creator and Producer are empty,
  letter paper, PDF 1.5.
- **Author line and acknowledgment:** the author line is unchanged and exactly "Curated by Paata Ivanisvili"
  (line 44). The acknowledgment is unchanged (lines 574–575) and is still the only mention of software tools in
  `main.tex` and in the PDF text.
- **Numerical checks:** `code/checks.py` (md5 95031fb3…) was copied to `/tmp/audit1_conf/code` and run as
  `OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 checks.py` (exit 0, 3 s, one core). Its output is byte-identical
  to the committed `code/checks_out.txt` (md5 c478c279d1d00b5604668179c4ee9c00).

No problem remains.
