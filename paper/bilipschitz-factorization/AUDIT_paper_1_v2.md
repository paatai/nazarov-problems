# Paper audit 1, version 2 — paper/bilipschitz-factorization

- Paper: `main.tex` / `main.pdf`, "The quasiconformal factorization of Nazarov–Polterovich–Sodin is not uniformly
  Lipschitz", version 2, 20 pp., commit b7d631c3 (problem N082).
- md5 checked at the start and at the end of this audit: `main.tex` 1747e5d02915d454606c7013f72b28a9, working-tree
  `main.pdf` 06328fe93cf4e38238aa1f54df8db511. Both are as given and unchanged.
- Read in full: `main.tex`, its diff against version 1 (commit 95558b34), the "Version 2" section of `STATUS.md`, and,
  under `targets/bilipschitz-factorization/`, `constructor_B.md`, `audit_hostile_B.md`, `blind_statements_B.md`,
  `blind_reconstruction_B.md` and the second-pass verdict in `AUDIT.md`. Paper audit 2 was not read.
- Script and output: `code_audit1_v2/check_fixes.py` and `code_audit1_v2/check_fixes_output.txt`. All builds and reruns
  were done in fresh directories under `/tmp`. Nothing else was written.
- Status: **COMPLETE**

## Verdict: PASS WITH FIXES

Every new statement (Lemmas 8.2 and 8.4, Proposition 8.6, Theorems G and H, Remark 8.11, Corollary 9.2) is correct
as stated, and every proof is complete at the level of detail of a research paper. I re-derived every displayed
inequality and constant in §8 and checked every quantifier and every cited hypothesis. The writer's ‡ step in the
proof of Theorem H is a correct negation of the conclusion, and the argument that follows needs only what it
provides. The new title is accurate and not overstated. The build is clean and the formalities are met.

There are three required fixes. None changes a statement or a proof.

1. **R1, R2.** Two maxima in §10(e) are misreported: 0.96 and 1.16 should be 0.95 and 1.15. The stored output
   `code/out_lemmaC_indep.txt` gives 0.951 and 1.153, and my rerun reproduced it byte for byte.
2. **R3.** Remark 7.6 (version 2 addition) says that the proof of Theorem H, like the two proofs of Theorem A, uses
   only that μ_F = m·\overline{u_z}/u_z with a fixed *continuous* m that is real and non-zero at z\*. The proof of
   Theorem H also needs m to be Lipschitz near z\*. Step 5 of Lemma 8.4 uses |m(z) − m(z\*)| ≤ Λ_φ|z − z\*|. If m is
   only continuous, the error in Lemma 8.4 need not be summable over dyadic scales, and Proposition 8.6 cannot be
   applied.

## Required fixes

### R1. §10(e) (`main.tex` l. 762), proved range of Lemma 8.4

Old:

```latex
the maxima are $0.85$ and $0.96$
```

New:

```latex
the maxima are $0.85$ and $0.95$
```

Reason: on C₁δ ≤ r ≤ r₁, the largest value of max|η|/(δ/r + r) in `code/out_lemmaC_indep.txt` is 0.847, and the
largest value of maxQ is 0.951 (λ = −1, N = 2). No row of the file gives 0.96.

### R2. §10(e) (`main.tex` l. 762), wide range 2δ ≤ r ≤ 1/4

Old:

```latex
they are $1.99$ and $1.16$
```

New:

```latex
they are $1.99$ and $1.15$
```

Reason: on the wide range the largest values in the same file are 1.992 and 1.153 (maxQ at λ = −1, N = 100).

### R3. Remark 7.6 (`main.tex` l. 497)

Old:

```latex
that is real and non-zero at $z^*$; so does the proof of Theorem~\ref{thm:H}.
```

New:

```latex
that is real and non-zero at $z^*$; so does the proof of Theorem~\ref{thm:H}, which uses in addition that $m$ is Lipschitz near $z^*$ (Lemma~\ref{lem:coeff}).
```

Reason: the two proofs of Theorem A use only m(z\* + δζ) → m(z\*), so continuity is enough for them. The proof of
Theorem H goes through Theorem G. That proof needs the bound A(δ/r + r) of Lemma 8.4 on all scales C₁δ ≤ r ≤ r₁,
and the "+ r" part of that bound is the Lipschitz bound on m. Dini continuity of m at z\* would also suffice, but the
paper uses the Lipschitz bound.

### Check of the fixes (`code_audit1_v2/check_fixes.py`)

- Each Old string occurs exactly once in `main.tex`: R1 and R2 at l. 762, R3 at l. 497. Each still occurs exactly
  once when the fixes are applied in order, and no New string occurs in the original.
- The unchanged copy and the patched copy were each built with four `pdflatex` passes, in separate fresh directories
  under `/tmp`. Both builds give:
  - exit code 0 for every pass and 20 pages;
  - 0 errors, 0 warnings, 0 "undefined", 0 overfull and 0 underfull boxes;
  - no rerun request in the final log, and no "??" in the `pdftotext` output.
- The `pdftotext` diff between the two builds consists of exactly the three intended changes. The R3 change lengthens
  one paragraph by one line and does not change the page count.

## What I verified

### 1. Build and formalities

- **Fresh build.** Four `pdflatex` passes in a fresh `/tmp` directory, all with exit code 0, give 20 pages. The log
  has 0 errors, 0 warnings, no undefined references or citations, and no overfull or underfull boxes. There is no
  "??". The `pdftotext` output of the fresh PDF is identical to that of the working-tree `main.pdf`.
- **Author and metadata.**
  - `main.tex` l. 48 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
  - In `\hypersetup` (l. 5), `pdfauthor={Curated by Paata Ivanisvili}`, and `pdftitle` is the new title.
  - `pdfinfo` reports Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- **Acknowledgment and names.**
  - The prescribed acknowledgment sentence occurs exactly once (l. 767), with no other occurrence of those names.
  - There are no e-mail addresses, affiliations, `\address` or `\thanks`, and no comments in the source.
  - All 16 `\href` links are `https://doi.org/` links.

### 2. Lemma 8.2 (Belinskiĭ's modulus inequality, credited as known)

- **Statement.** The hypotheses are adequate: Ω ⊃ \overline{D(0,ρ₂)} (an open neighbourhood), κ is measurable on
  (ρ₁, ρ₂) and K_f ≤ κ(|w|) a.e. on the annulus. d₁ is a max over the closed disc and d₂ a min over the circle.
- **Proof.** I checked it line by line.
  - Absolute continuity of t ↦ f(te^{iθ}) for a.e. θ follows from the ACL property of f∘exp on strips of height 2π,
    which is legitimate because \overline{D(0,ρ₂e^ε)} ⊂ Ω for some ε > 0.
  - The pointwise bound |σ′| ≤ |f_z| + |f_{z̄}| = √(K_f J_f) holds a.e., including where f_z = f_{z̄} = 0.
  - The choice of t₀ and t₁ gives d₁ < φ < d₂ on (t₀, t₁), so ϱ(σ) = 1/φ there.
  - Cauchy–Schwarz is applied with weights (ϱ²J_f t)·(K_f/t), and ∫κ dt/t = I.
  - The change of variables uses (S6). The final integral over A′ equals 2π log(d₂/d₁).
- **Reference.** The paper cites "[LV, p. 222]", following the hostile audit, which also cites Gutlyanskiĭ–Sugawa
  (2001), Cor. 2.11–2.14. I could not open [LV].
  - A research article found by web search attributes the inequality M(fΓ) ≤ ∬K_f ϱ² for qc f to [LV, p. 221].
  - A second article cites the Teichmüller–Wittich–Belinskiĭ theorem as [LV, Ch. V, Theorem 6.1].
  - So p. 222 is plausible (the ring form follows the curve-family form), but I did not verify it against the book.
- **Wording.** Lemma 8.2 is not literally the upper Belinskiĭ inequality mod f(A) ≤ (1/2π)∬_A K_f|z|^{−2} dA (with
  mod A(0;r,R) = log(R/r)). It is that inequality combined with monotonicity of the modulus, since A(w₀; d₁, d₂) ⊂ f(A)
  separates the boundary components. See optional O1.

### 3. Lemma 8.4 (coefficient near z\*, uniformly in N)

- **Constants (8.3).** C₁ ≥ 4a ≥ 16. r ≤ r₁ ≤ 1/(4a) ≤ 1/16. 3Λ_λ r ≤ 3Λ_λ/(1 + 3Λ_λ) < 1, so 3Λ_λr² ≤ r. Finally
  a(δ/r + r) ≤ a(1/C₁ + r₁) ≤ ½.
- **Lemma 7.2 with T = r².** |E_j − 1| ≤ Λ_λ r² and |E_j′| ≤ Λ_λ.
- **Step 1.** The formulas for ∂_z𝓔_j and ∂_z\overline{𝓔_j} are correct (E_j real), and so is the factorisation
  2∂_zF_δ = e^{iα}δ^{−N}ζ^{N−1}(1 + 𝓡). Each term j < N carries (δ/ζ)^{N−j}, because j p_j = e^{iα}.
  |𝓡| ≤ 3Λ_λr² + 2(1 + 3Λ_λr²)δ/r ≤ r + 4δ/r ≤ ½, with no N.
- **Step 2.** 1/(N − k) ≤ (k + 1)/N for 0 ≤ k ≤ N − 1. Σ(k + 1)x^{−k} = (1 − 1/x)^{−2} ≤ 4 for x ≥ 16. These give
  |F_δ| ≤ 8x^N/N and |∂_zF_δ| ≥ x^N/(4r).
- **Step 3.** |𝓢| ≤ 16Λ_φ r. |η| ≤ |𝓡| + |𝓢|(1 + |𝓡|) ≤ 4(δ/r + r) + 24Λ_φ r ≤ a(δ/r + r) ≤ ½.
- **Step 4.** |(1 + η̄)/(1 + η) − 1| = 2|Im η|/|1 + η| ≤ 4|η|.
- **Step 5.**
  - ∇m = −4φ∇φ/(1 + φ²)², and 4φ² ≤ (1 + φ²)², so |∇m| ≤ |∇φ|/φ ≤ Λ_φ on the convex set \overline{D(z\*, s/2)}.
  - The final chain Λ_φ r + 4a(δ/r + r) ≤ A(δ/r + r) ≤ A(1/C₁ + r₁) ≤ (1 − k_φ²)/2 holds.
- **Uniformity and non-constancy.** No constant depends on N, α or δ. u_δ is non-constant because
  ∂_zu_δ(z\*) = e^{iα}/(2δφ(z\*)) ≠ 0.
- The hostile audit's independent 80-digit test (`code/out_lemmaC_indep.txt`) supports this. So does the closed-formula
  test (`code/out_check_lemmaC.txt`: finite-difference agreement ≤ 1.53·10⁻⁹, Q ≤ 0.698, |m(z\*)| ≤ 0.108).

### 4. Proposition 8.6 (†, classical method)

- **Model map.** h₀(D(z\*, ρ)) ⊃ D(0, (1 − |b|)ρ) follows from (8.5), since h₀ is a homeomorphism with h₀(z\*) = 0.
  The inclusion \overline{D(0,ρ₂)} ⊂ h₀(𝔻) holds, and ρ₁ ≤ t_a < ρ₂ (C ≥ 1 and the hypothesis).
- **Dilatation via (8.1).**
  - |μ_{h̃}| ≤ (k + |b|)/(1 + k|b|), so K_{h̃} ≤ K_kL_b with L_b = (1 + |b|)/(1 − |b|) (l. 157).
  - For t_a ≤ |w| ≤ ρ₂ the preimage radius lies in [|w|/(1 + |b|), |w|/(1 − |b|)] ⊂ [Cδ, r₁]. Hence |μ_{h̃}| ≤ ε(|w|),
    using |1 − \overline{μ_{h₀}}μ_h| ≥ 1 − k|b|, and the a.e. statement transfers because h₀ preserves null sets.
  - ε ≤ ½ gives K ≤ 1 + 4ε.
- **Modulus step.** ∫_{t_a}^{ρ₂} ε dt/t ≤ (A′/(1 − k|b|))(1/C + r₁) ≤ ½. Lemma 8.2 applies to f = h̃ on h₀(𝔻), and
  the rearrangement to d₁/ρ₁ ≥ e^{−2}(ρ₁/t_a)^{K′−1} d₂/ρ₂ is correct.
- **Top and bottom scales.** Mori's lower bound (S6) for the K_k-qc self-map h of 𝔻 with h(0) = 0 is correct, and
  h₀^{−1}(\overline{D(0,ρ₁)}) ⊂ \overline{D(z\*,δ)}. Collecting the powers of (1 ± |b|) gives exactly (8.8).
- The hypotheses are used as stated, and no derivative bound on h is used.

### 5. Theorem G

- δ₀ < r₁ ≤ s/2 < 1 − |z\*|, so λ_δ is defined for δ < δ₀.
- The hypotheses of Proposition 8.6 hold:
  - (1 + β)C₁δ < (1 + k_φ)C₁δ₀ = (1 − k_φ)r₁ ≤ (1 − β)r₁;
  - A/(1 − k_φβ)·(1/C₁ + r₁) ≤ (A/(1 − k_φ²))·2(1 − k_φ²)/(4A) = ½;
  - μ_{h_δ} = μ_{F_δ} a.e.
- The right side of (8.8) is nonincreasing in |b| ∈ [0, k_φ]: the base (1 − |b|)/((1 + |b|)C₁) < 1 decreases, and the
  exponent K L_b − 1 increases. At |b| = k_φ it equals c₀, since K′ = K L_{k_φ} = K².
- c₀ and δ₀ depend only on λ, k_φ, s and Λ_φ, as stated; they are uniform in N ≥ 1, α and δ < δ₀. φ(z\*) ≠ 1 is not
  used, as the remark after Theorem G says.

### 6. Theorem H, including the ‡ step

- **The ‡ step (l. 650).** N is fixed by (8.10) before the contradiction hypothesis. For this N, the negation of
  "∃α ∃δ₁ > 0 ∀δ ∈ (0, δ₁): the bound fails" is "∀α ∀δ₁ > 0 ∃δ ∈ (0, δ₁): |Dh_δ| ≤ L a.e. in D(z\*, s)". That is
  exactly the sentence in the paper ("for every α there are arbitrarily small δ"). Choosing δ_i → 0 below
  min{δ₀, s/8} is therefore legitimate.
- **Why the step is enough.** The rest of the proof uses the bound only along that sequence, for each γ separately:
  steps (a)–(e) for a fixed γ, then (f) over all γ. So it refutes the negation and gives the conclusion for all small
  δ.
- **α ↔ b.** The choice of α with m(z\*)e^{−2iα} = βe^{iγ} is always possible. The blind reconstruction used the same
  contradiction hypothesis, so the ‡ marking is conservative.
- **(a)** H̃_i is L/λ_{δ_i}-Lipschitz on the convex set D(0, s/δ_i) ⊃ D(0, 8), hence L/c₀-Lipschitz by Theorem G
  (δ_i < δ₀). Arzelà–Ascoli and a diagonal argument apply, and the normalisation max_{|ζ|≤1}|H̃| = 1 passes to the
  limit.
- **(b)** m(z\*)\overline{P′}/P′ = m(z\*)e^{−2iα}ν_N = bν_N off Z(G_N), by Lemma 7.3(a).
- **(c)**
  - The compact-set argument for Q ⊂ Φ^{(i)}(D(0, 4)) is correct, and so is the two-term estimate, using the Lipschitz
    bound of H̃_i on D(0, 8) ⊃ \overline{D(0, 4)}.
  - Hurwitz on an exhaustion gives g injective or constant. It is not constant, by the normalisation.
- **(d)**
  - d₀ ≤ |Φ_b(4) − Φ_b(0)| ≤ 4 + 2C(β, 4) by (S3), and k_{D(0,4)}(0, ζ₁) ≤ log(4/3).
  - Gehring–Osgood gives k_{Ω_b}(w₀, w₁) ≤ C_{K_β}/4 < κ, and d is 1-Lipschitz.
  - |g″/g′| ≤ 4/d (Bieberbach), and the length of Γ is at most κe^κd₀.
  - These combine to |g′(w₀)| ≥ (κe^{5κ}(4 + 2C(β, 4)))^{−1}.
- **(e)**
  - ν_N𝟏_{D(0,4)} is smooth in D(1, sin(π/N)) ⊂ D(0, 4), and Lemma 2.2(b) gives Φ_b C^∞ near 1 with ∂_zΦ_b ≠ 0.
  - |DH̃(1)| = (1 + β)|g′(Φ_b(1))||∂_zΦ_b(1)| ≤ L/c₀, and Lemma 2.1 then gives the bound M₁.
  - M₁ does not depend on N or α.
- **(f)**
  - The maximum principle for Re f₁ is applied first.
  - ω = f₁(βt)/(2M − f₁(βt)) maps 𝔻 to 𝔻 with ω(0) = 0, and ω′(0) = βf₁′(0)/(2M).
  - Schwarz then gives H_N − 1 ≤ 2M₁′/β, which contradicts the strict inequality (8.10).

### 7. Remark 8.11 (†, the blind reconstruction's two ring-theorem steps)

- **(i)** R = D(0, T) \ (E ∪ E′) is doubly connected, with complementary components E and E′ ∪ (Ĉ \ D(0, T)).
  - For large i, \overline{D(0, T)} lies in the domain of H̃_i, so H̃_i(R) separates {H̃_i(ζ₁), H̃_i(ζ₃)} from
    {H̃_i(ζ₂), ∞}, with modulus at least mod R/K.
  - Teichmüller's bound with a₁ = H̃_i(ζ₁), a₂ = H̃_i(ζ₃), b₁ = H̃_i(ζ₂) and Ψ(0+) = 1 gives the contradiction.
  - μ_{H̃_i} → bν_N a.e. on all of ℂ, so Lemma 2.3 and invariance of domain give a K_β-qc limit, and (S2) applies.
- **(ii)**
  - The modulus of H̃(A(0; 1, 4)) is at least log 4/(2πK_β). Ψ(D₁) ≥ 4^{1/K_β} gives D₁ ≥ Ψ^{−1}(4^{1/K_β}) > 0
    (Ψ increases from 1 to ∞).
  - Koebe (S5), applied to ζ ↦ g^{−1}(D₁ζ), gives D₁/(4|g′(w₀)|) ≤ d₀ and hence the stated bound.
- Theorem H does not depend on this remark, as §1.5 says.

### 8. Corollary 9.2 and Problem 2

- **The hypothesis c₁|λ| < 1.** It gives 0 < 1 − c₁|λ| ≤ φ ≤ 1. This is the bound that [NPS, Lemma 3.3] provides for
  φ = ψ/‖ψ‖ (checked against `data/src/P034/main.tex`). So inf φ > 0 and sup φ < ∞, and Theorems G and H apply.
- **Choice of z\* and s.** Δφ = −λφ ≠ 0 gives z\* ∈ D(0, ¼) with φ(z\*) ≠ 1. With s = ¼, D(z\*, s) ⊂ ½𝔻.
- **Conclusion.** F/φ is non-constant by Lemma 8.4. Theorem H gives, for each L, an F with ess sup_{½𝔻}|Dh_F| > L.
- **The quantifiers of Problem 2.** These are "∃ε₁ ∃L ∀q (‖q‖ ≤ ε₁) ∀F". They are refuted by taking q ≡ λ with
  |λ| ≤ ε₁, as the last line of the proof does.
- The normalisation used, h_F(𝔻) = 𝔻 and h_F(0) = 0, is that of [NPS, Lemma 3.4] and Definition 1.3. The remaining
  rotation does not affect |Dh_F|.

### 9. Title, scope, Remark 8.9

- **Title.** "… is not uniformly Lipschitz" is exactly Corollary 9.2 for the NPS map. Theorem H gives non-uniformity
  even on ½𝔻 and for every φ bounded above and below.
- **Scope.** The title says "the quasiconformal factorization of NPS", that is, their construction.
  - The abstract ("we do not answer the question"), §1.3 (l. 191), §1.4 and §9 (after Corollary 9.2: "it does not
    decide (Lip), (BL) or (C¹)") state that the question for adapted factorisations remains open.
  - That question is (Lip)/(BL)/(C¹), or (Q2-int) in the source files. The title does not overstate the result. The
    change from "bi-Lipschitz" to "Lipschitz" makes it stronger and is supported by Theorem H.
- **Remark 8.9, "roughly like N^{−b}".** This is acceptable under [Numerical.], with the following detail.
  - The §10(f) values give local exponents d log|∂_zΦ(1)|/d log N of −0.28 and −0.28 for b = 0.3 (N = 4 → 16 → 32),
    and of +0.58 and +0.59 for b = −0.6.
  - The first-order formula gives |∂_zΦ_b(1)| ≈ e^{(1−γ)b}N^{−b} for small real b.
  - The remark no longer claims that the drift follows from Theorem C, which was the hostile audit's correction. For
    two imprecisions see O3.

### 10. Markers

- **†.** The marked items are Theorem B, Propositions F, 8.6 and 9.1, Lemma 7.5, the second proof of Theorem A and
  Remark 8.11. They match the marker paragraph (l. 209) and the source files: Proposition 8.6 was isolated only
  by the hostile audit, and Remark 8.11 comes from the blind reconstruction only.
- **‡.** It appears once (l. 650), at the writer's quantifier step.
- **[Numerical.].** It is attached to Remark 8.9 and §10(d), (e), (f). No proof uses these items: Theorem G uses
  only Lemma 8.4 and Proposition 8.6.

### 11. Numerical statements of §10(e), (f)

- **§10(e).** I reran `code/lemmaC_indep.py` in `/tmp`, single core, 30 s, and its output is byte-identical to
  `code/out_lemmaC_indep.txt`. All parameters stated in §10(e) match the script:
  - 80 digits, central differences, random radius, angle and α;
  - λ ∈ {1, −1, 3}, k_φ = 0.6, |m(z\*)| ∈ {0.549, 0.584};
  - the N list, δ = 10⁻³ on the wide range, a ≥ 10.54 and A ≥ 42.42.
  The only discrepancies are R1 and R2. The closed-formula sentence of §10(e) matches `code/out_check_lemmaC.txt`.
- **§10(f).** Every number agrees with `code/out_fft_scale.txt`: L(1) ∈ [1.359, 1.538], |∂_zΦ(0)| ∈ [0.977, 1.218],
  the six values of |∂_zΦ(1)|, and the stretch factors 0.60, 0.55, 0.55 and 1.34, 1.36, 1.37.

### 12. Other new text

- §1.2–§1.5 are consistent with §8–§9 and with the sources, apart from O6:
  - the definition of F_{N,α,δ};
  - λ_δ is independent of the rotation;
  - the remark after Theorem G;
  - the credits, with the hostile audit's single required change (c₁|λ| < 1) incorporated;
  - the literature-search sentence, which matches §8 of `audit_hostile_B.md`.
- The new paragraph after Problem 1 and the sentence after Corollary 9.2 are accurate.
- In §1.2, the condition ‖q‖ < ε₀ is now also listed for Corollary 9.2, which is correct.

## Optional suggestions

- **O1 (l. 203, Lemma 8.2 credit).** Say "is a consequence of the upper half of Belinskiĭ's modulus inequality".
  Consider "[LV, pp. 221–222]" or "[LV, Ch. V, §6]" if the page cannot be checked against the book.
- **O2 (l. 191).** "For the NPS-type maps A∘h_F a one-sided bound can be forced by shrinking A" presumes that h_F is
  Lipschitz on ½𝔻 for the given F. This is true for the F_{N,α,δ}, by local regularity near the isolated critical
  points, but it is not proved in the paper. A safer wording: "the bound depends on the normalization, since
  |D(εh_F)| = ε|Dh_F|".
- **O3 (Remark 8.9).**
  - The §10(f) runs use μ = bν_Nχ_R with a smooth cutoff, R ∈ {2, 4, 8, 16}, not the Φ_b of §6 with 𝟏_{D(0,4)}.
    Write "for the analogous maps with a smooth radial cutoff" (stability in R makes the transfer plausible, but it is
    not a computation of the §6 maps).
  - "Stays close to 1" covers values up to 1.218 (N = 4, b = −0.6). Writing "lies in [0.97, 1.22]" would be more
    precise.
- **O4 (l. 177, definition of λ_δ).** Add "for 0 < δ < 1 − |z\*|". The theorems only use δ < δ₀ < 1 − |z\*|.
- **O5 (after the proof of Theorem H).** In N ≈ (L/c₀)^{2/β}e^{O(1/β)}, the implied constant depends on β through
  C_{K_β} and C(β, 4), and is bounded only for β bounded away from 1. Say so.
- **O6 (l. 207).** The blind reconstruction was given Theorem H in the weaker form with δ_i → 0 (see
  `blind_statements_B.md`, R3). "was given … the statements of … Theorem H" could read "a weaker form of Theorem H
  (failure along a sequence δ_i → 0)". The next sentence already says that it proved the stronger form.

## Confirmation of revision 1

**Result: PASS.**

- **Files checked (2026-12-10 14:25 UTC).** Revision 1 is commit c2c50642. `main.tex` md5 is
  32bc6b4c55918e38a077b5c42eff19e0, identical to `git show c2c50642:…/main.tex`. The working-tree `main.pdf` md5 is
  13e9d8ab329c9b579292197e852f49b4, with 20 pages.
- **(a) My fixes are in place, exactly.** For each of R1, R2 and R3, the Old string now occurs 0 times and the New
  string exactly once (l. 762, l. 762, l. 497).
- **(b) The other changes are correct.**
  - **Marker paragraph (l. 209).** It now adds "parts (i)(b) and (ii) of Theorem D by the hostile audit of the first
    pass (the blind reconstruction of the first pass checked only the form (c) of μ_h)". This agrees with `AUDIT.md`
    l. 22–24: the blind H1 is "nearly a tautology", and the constraint on c was left to the hostile audit. It also
    agrees with version 1's record in `STATUS.md` l. 401–402.
  - **Unmarked parts of Theorem D.** Leaving (i)(a), (i)(c) and (iii) unmarked is right. (a) is equivalent to |κ| ≤ k,
    which is part of the form (c) that the blind checked, and (iii) is algebra.
  - **New markers in Theorem D (l. 146, l. 149).** `\onepass{}` is now at the start of items (b) and (ii). The fresh
    PDF renders them as "(b) (†) …" and "(ii) (†) Conversely, …", matching the paragraph.
  - **Novelty of Lemma 8.4 (l. 203).** "Lemma 8.4 is elementary and new as far as we can tell" agrees with the
    second-pass verdict in `AUDIT.md` l. 87, which lists Lemma C as new as far as we can tell.
- **(c) Nothing else changed.** `git diff b7d631c3 c2c50642 -- paper/bilipschitz-factorization/main.tex` has exactly
  six changed lines: l. 146, 149, 203, 209, 497 and 762. They hold the seven replacements listed in `STATUS.md`
  ("Version 2, revision 1"): R1 and R2 are both on l. 762.
  - There are 10 uses of `\onepass{}` (the paragraph plus nine statements) and 2 of `\newinpaper{}`.
  - The author line and the single acknowledgment are unchanged.
- **(d) Fresh build.** Four `pdflatex` passes in `/tmp/audit1v2_rev1_bVfQ` give:
  - exit code 0 for every pass, and 20 pages;
  - 0 errors and 0 warnings;
  - 0 undefined references, 0 overfull and 0 underfull boxes, and no rerun request;
  - no "??" in the text.
  The `pdftotext -layout` output is byte-identical to that of the working-tree `main.pdf`. The PDF md5s differ only
  through build timestamps. Author and title metadata are as before, with Creator and Producer empty.
