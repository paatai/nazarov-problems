# Revisions — paper/schwartz-interpolation

This file is the reviser's response to the two referee reports, `AUDIT_paper_1.md` and `AUDIT_paper_2.md`. Both reports are
PASS WITH MINOR REVISIONS and find every proof correct. Revisions done 2026-12-07, 04:30–04:41 PT.

Line numbers:
- "Old" refers to `main.tex` md5 9390415e68e3c63ea84512611eef34ff, and "new" to `main.tex` md5 3fd4b061f80db89b2baa4704ecdea1f5.
- Audit 1 cites the paragraphs at old lines 106 and 117 as "l. 105" and "l. 116". Every other line number in both reports matches
  the file.
- All edits before the new Remark 8.2 stay on the same lines, so their old and new line numbers agree. The insertions shift the
  later lines by 12 (after old line 845) and by 15 (after old line 942).

## Flagged strengthening, for both referees: Remark 8.2 (audit 1, R4 option (b))

New text:
- **Remark 8.2** (`rem:i-implies-iii`, new lines 846–856). For a separated supercritical pair, clause (i) of Theorem 1.1 implies
  clause (iii).
- **Pointer** in the paragraph after Theorem 1.2 (line 106): "For separated pairs, (i) already implies (iii) (Remark 8.2), so
  Theorem 1.2 is also equivalent to the existence of a_λ, b_μ ∈ 𝒮 with (i) alone."

As a result, the abstract's sentence (clause (i) alone is equivalent to complementedness for separated pairs) is now proved in the
body, and the abstract is unchanged. Remark 8.2 is the only new mathematical result in the revision; the sentence added for
audit 1's O2 only restates Definition 4.4 in Pisier's terms. Remark 8.2 needs confirmation by both referees: audit 2 has not seen
it, and audit 1 proposed it.

The argument follows audit 1's text, written out in full. I checked every step.
1. **Closed graph.** Let ρ be a continuous seminorm on 𝒮. By (i), f ↦ ((f(λ)ρ(a_λ))_λ, (f̂(μ)ρ(b_μ))_μ) is a linear map
   𝒮 → ℓ¹(Γ). If f_n → f in 𝒮 and the images converge in ℓ¹, the limit is the image of f coordinatewise, because the maps
   f ↦ f(λ) and f ↦ f̂(μ) are continuous on 𝒮. So the graph is closed, and the map is continuous.
2. **Bound by one H_k norm.** By Lemma 3.4 (the norms ‖·‖_{H_s} define the topology of 𝒮) and Lemma 3.2(b) (they increase up to
   the factor √2), there are k ≥ s₀ and C with Σ|f(λ)|ρ(a_λ) + Σ|f̂(μ)|ρ(b_μ) ≤ C‖f‖_{H_k} for f ∈ 𝒮.
3. **First test function.** For f = e^{−π(·−λ)²}, ‖f‖²_{H_k} = ∫(1+|y+λ|^{2pk})e^{−2πy²}dy + ∫(1+|ξ|^{2qk})e^{−2πξ²}dξ.
   - Using |y+λ|^{2pk} ≤ 2^{2pk}(|y|^{2pk} + |λ|^{2pk}), this is at most C′²(1+|λ|)^{2pk}.
   - Since f(λ) = 1, ρ(a_λ) ≤ CC′(1+|λ|)^{pk}.
4. **Second test function.** f = e^{2πiμ·}e^{−π·²} has f̂ = e^{−π(·−μ)²}. So ‖f‖_{H_k} ≤ C′(1+|μ|)^{qk}, and f̂(μ) = 1 gives
   ρ(b_μ) ≤ CC′(1+|μ|)^{qk}.
5. **Summation.** Write (1+|λ|)^{pk}|x_λ| = (1+|λ|)^{−2p}·(1+|λ|)^{p(k+2)}|x_λ|, and similarly for μ with q. Summing gives
   Σ|x_λ|ρ(a_λ) + Σ|y_μ|ρ(b_μ) ≤ CC′σ_Γ sup_γ(1+|γ|)^{max(p,q)(k+2)}|z_γ|, with σ_Γ < ∞ by Lemma 3.10(a).
   - Separation is used only here.
   - The right-hand side is a continuous seminorm of z = (x,y) ∈ 𝔯(Γ).
6. **Conclusion.** 𝒮 is complete, so the series R(x,y) converges absolutely in 𝒮, and ρ(R(x,y)) is bounded by the seminorm of
   step 5. So R is continuous, which is (iii).

Consistency with the Cassese–Ramos footnote ([CR] TeX lines 981–983). The footnote says that existence of expansion functions
gives complementedness only if the functions are "particularly well behaved", for instance a Bessel sequence. Their Corollary 4.2
(TeX lines 1032–1046) asks only for convergence of the formula in 𝒮. Clause (i) asks for absolute convergence, and steps 1–5
show that this forces the good behaviour (iii). So the remark does not contradict the footnote.

The new remark is placed after Remark 8.1, so no existing number changes. The proof is a remark in §8 rather than inline at
line 106, as audit 1 had suggested, to keep the introduction short; the content is audit 1's.

## Audit 1 (`AUDIT_paper_1.md`)

### Required
- **R1** (line 196, proof of Lemma 2.2). Applied with the referee's text: "for y ∈ F′, ‖y∘A‖^* computed with respect to ‖A·‖_k
  equals ‖y‖_k^*".
  - I added "since every element of G′ has the form y∘A", because (Ω) on G quantifies over all of G′.
  - Check: for A: G → F an isomorphism and y ∈ F′, sup{|y(Ag)| : ‖Ag‖_k ≤ 1} = sup{|y(x)| : ‖x‖_k ≤ 1}, since A is onto; and
    z = (z∘A^{−1})∘A for z ∈ G′.
- **R2** (line 232, after Theorem 2.5). Applied with the referee's text, verbatim.
  - Old text: "goes back to Vogt and Wagner [VW] (see also [V77]), who proved it under the assumption that one of the spaces is
    nuclear".
  - New text: for exact sequences of nuclear Fréchet spaces the theorem goes back to Vogt and Wagner; it follows from their
    lifting theorem [VW, Satz 1.4] together with the characterization in [V77] of the nuclear Fréchet spaces with (DN) as the
    spaces isomorphic to subspaces of 𝔰.
  - Check: if the quotient E has (DN), then by [V77] there are a subspace H ⊂ 𝔰 and an isomorphism φ: H → E. Satz 1.4 gives
    ψ: H → G with π∘ψ = φ, and ρ = ψ∘φ^{−1} is a continuous right inverse of π.
  - Satz 1.4 assumes that all three spaces are nuclear and that the kernel has (Ω); both hold in the application (Lemma 3.10(b),
    Lemma 4.3).
- **R3** (line 117; the referee's "l. 116"). Applied with the referee's text, verbatim. The paraphrase of [CR, Corollary 4.2] now
  reads "the existence of functions a_λ, b_μ ∈ 𝒮 with properties (i) and (iii) of Theorem 1.1".
  - Check against the CR TeX, lines 1032–1046. Their two conditions are equivalent to (i) and (iii) together.
  - Their conditions imply (i), because Tf ∈ 𝔰⊕𝔰 makes the formula absolutely convergent.
  - They also imply (iii): R is the pointwise limit of continuous finite partial sums on a Fréchet space, so it is continuous by
    Banach–Steinhaus.
  - The converse implication is trivial.
- **R4** (abstract, line 44). Done by option (b): the abstract is kept, and the argument is added as Remark 8.2 with a pointer at
  line 106. This is the flagged strengthening above.

### Optional
- **O1** (STATUS.md lines 60 and 107). Applied: N = ((2s′−1)max(p,q)+1)/2, without the ceiling, as in Theorem 1.1(ii) (line 85)
  and Proposition 4.2(ii). This is the same change as audit 2's R2.
- **O2** (after Definition 4.4, line 470). Applied. New sentence: "Since T maps H_s isomorphically onto X_s (Theorem 3.7 and
  Lemma 4.1(b)), (k₀,m)-K-closedness means, up to constants, that the couple (X_{k₀},X_m) is K-closed in (ℓ_{k₀},ℓ_m) in the
  sense of Pisier [Pi]." New bibliography entry [Pi] at lines 956–957.
  - Check of the equivalence: T is injective on H_{k₀}, X_m = T(H_m), and c_s‖g‖² ≤ ‖Tg‖² ≤ C_s‖g‖². So K(τ,Tu;X_{k₀},X_m) and
    K(τ,u;H_{k₀},H_m) agree up to the factors max(C_{k₀},C_m)^{1/2} and max(c_{k₀}^{−1},c_m^{−1})^{1/2}.
  - Pisier's setting S_j = S ∩ A_j holds here with S = X_{k₀}, because X_{k₀} ∩ ℓ_m = X_m (Lemma 4.1(c)).
  - Source check: bibliographic data from Crossref (doi:10.2140/pjm.1992.155.341, Pacific J. Math. 155 (1992), no. 2, 341–368).
  - In the paper's text on the publisher's site, Pisier calls (S₀,S₁) K-closed relative to (A₀,A₁) if
    K_t(x;S₀,S₁) ≤ C K_t(x;A₀,A₁) for all t > 0 and x ∈ S₀+S₁.
  - Janson, Ark. Mat. 31 (1993), Remark 2.1, credits the term to Pisier.
  - No text from third-party sources was saved in the repository.

## Audit 2 (`AUDIT_paper_2.md`)

### Required
- **R1** (line 650, Remark 5.5). Applied with the referee's text, verbatim. Old lead sentence: "Three changes make the constants
  uniform over the whole class 𝔠_θ." New: "Changes (1) and (2) below make the constants uniform over the whole class 𝔠_θ;
  change (3) is not needed for uniformity, since [KNS, Claim 6.1] already holds uniformly over 𝔠_θ (its proof uses only convexity
  and (P3))."
  - Check against the KNS source, `data/src/P138/main.tex` lines 1549–1573 (Claim `claim:aux`). The proof uses only that Φ_T′ is
    non-decreasing and that Φ_T′(t) ≤ θΦ_T(t)/t.
  - For every Φ ∈ 𝔠_θ and t′ < t, this gives Φ(t) − Φ(t′) ≤ (t−t′)Φ′(t) ≤ θ(1 − t′/t)Φ(t), hence
    ε₁ = θ(1−(1−K^{−1})^{2(p−1)}), uniformly in Φ.
  - The list in the remark is typeset with the labels (1)–(3), which match the new sentence (checked in the PDF).
- **R2** (STATUS.md lines 60 and 107). Applied; see audit 1's O1.

### Optional
- **O1** (line 884, now line 896). Applied in part.
  - "shows that their K-functional is computed by a cutoff in phase space" now reads "shows that their K-functional is bounded,
    up to a constant, by the cutoff quantity N_τ(u)". Theorem 6.2 proves only this upper bound.
  - Declined: the second half, which adds N_τ(u) ≤ 2^{(1+max(p,q)m)/2}K(τ,u;H_{k₀},H_m). I checked it: it follows from
    min(W₀,τ²W₁)|u₀+u₁|² ≤ 2W₀|u₀|² + 2τ²W₁|u₁|² and (1.5). It is declined only because it would add a new statement, and this
    revision adds none apart from the flagged R4.
- **O2** (line 333). Applied with the referee's text: "Combined with Lemma 3.4, and with Lemma 3.6 for pairs that are not
  separated, it gives [KNS, Corollary 2.1]".
  - Check: if the values on Λ and M are rapidly decreasing, so are the values on the separated sub-pair (Λ′,M′). Its weighted
    sums are finite at every level, because its counting function is polynomial (Lemma 3.10(a)).
  - The regularity clause for (Λ′,M′) and Lemma 3.4 then give f ∈ 𝒮. The converse is trivial.
- **O3** (line 64). Applied: "Right after this corollary they write" now reads "In the discussion following this corollary they
  write". The quoted sentence is the second paragraph after the statement of KNS Corollary 2.2.
- **O4** (line 232). Superseded by audit 1's R2. That change replaces the unverified attribution "who proved it under the
  assumption that one of the spaces is nuclear" with text that audit 1 checked against the original of [VW].

## Build and checks
- **Build.** `main.tex` was copied to `/tmp/rev_schwartz/build/` and run through three `pdflatex -interaction=nonstopmode`
  passes, all with exit code 0.
  - The final log has 0 matches for `LaTeX Warning|Package .* Warning|Overfull|Underfull|undefined`, so there are no warnings, no
    undefined references or citations, and no over- or underfull boxes.
  - The output has 20 pages. The new PDF was copied to the paper directory; no auxiliary files were created there.
- **Metadata** (`pdfinfo main.pdf`): Author "Curated by Paata Ivanisvili"; Creator and Producer empty; Title unchanged.
- **Unchanged lines.** The author line (line 39) and the acknowledgment subsection (now lines 930–931) are unchanged.
- **Names.** The edits add no company or product names.
- **Text diff.** A word diff of `pdftotext -layout` output (old PDF against new PDF) shows only the changes listed above, plus
  line reflow.
- **Code.** `code/` is unchanged, since none of the statements it checks was modified.
- **Git.** No git write command was run. Only `main.tex`, `main.pdf`, `STATUS.md` and this file were written; the audit reports
  were not edited.

## Checksums

| File | Old md5 | New md5 |
|---|---|---|
| `main.tex` | 9390415e68e3c63ea84512611eef34ff | 3fd4b061f80db89b2baa4704ecdea1f5 |
| `main.pdf` (20 pp. → 20 pp.) | 9ccda7cb32ce3cac9aecbebf48350344 | 0b39d05307f189723c2973d69e16b929 |
| `STATUS.md` | 949b8d5103a0245493efa73476b27131 | ced46c0b8915a70b24e74c6f52fe4b87 |
