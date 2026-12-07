# Paper audit 2 — paper/zygmund-union

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 d7cbbd2c0620040a1cebfb286aaf6c9e (630 lines), `main.pdf` md5 e5bccf15bc70e7ee86bf7c10f446f8c7 (15 pp.);
both files were unchanged at the end of the audit.
Nazarov's draft: `paper.tex` fetched into `/tmp` from the 2022 and the 22 March 2023 archive snapshots; both identical
(md5 347f6f8b717c4c5e0c658726c2e49bb3, 5506 lines). Nazarov's 1995 preprint `logp.tex` ([Na2], md5 facde7aa6ce56eca03532fe066ad1608)
fetched from the archived URL given in the paper. Line numbers below refer to the draft ("draft l. N") and to `main.tex` ("l. N").

Status: COMPLETE (2026-12-07).

## Summary

The paper does not claim to answer Nazarov's question, and it says so clearly (abstract l. 49; l. 73; l. 88; §1.5 l. 151–152;
§9 l. 590; §10 l. 594). Everything it does claim is correct. I re-derived every proof from the paper's own definitions and lemmas:
Lemmas 2.1–2.5, Remark 2.6, Proposition 3.4, Theorem 1.1 with Lemma 4.1, Theorem 1.2 with Lemma 5.1, Theorem 1.3, Corollary 1.4 (direct
proof), Corollary 5.3, Example 5.4, Remark 5.5, Theorem 1.6 with Lemma 6.1 and Remarks 6.2–6.3, Theorem 1.5 (all steps, all constants),
Theorem 1.7 (all implications, both forms of (b), the extremal-set statement) and Remark 8.1. I found no mathematical error, no wrong
constant and no quantifier problem. The three results taken from Nazarov's paper (Theorem 1.4; Corollary 3.5′, together with the
white-arc statement extracted from its proof; Theorem 3.6) match the draft, and their hypotheses are met at every use. For Corollary 1.4
and Remark 5.5 I wrote my own derivation from the definitions (section "Item 2" below); it agrees with the paper, with slightly sharper
constants.

The quotation of Nazarov's remark is verbatim (checked character by character against draft l. 3778–3784). The novelty claims are
phrased "as far as we can tell" and agree with the target audit: fixed shifts are known from Kovrijkine's thesis, and the expansion
scheme is credited to Nazarov. The references check out. Three pdflatex passes give a clean build, and the committed PDF is current.
The metadata and the acknowledgment follow the rules, and both scripts in `code/` reproduce their committed output exactly.

The only error is one rounded number in §9. At l. 586 the value for the five-term progression is printed as 3.4·10⁻⁶; the computed
value is 3.348·10⁻⁶, which rounds to 3.3·10⁻⁶. No statement depends on it.

## FINAL VERDICT

**PASS WITH MINOR REVISIONS.** There is one required change (R1: one digit at l. 586). Everything else below is optional.

## Detailed checks

### D1. Item 1 — the core results

Method: every step was re-derived from the paper's definitions and lemmas. The only external inputs are Nazarov's Theorem 1.4,
Corollary 3.5′ (with Lemma 3.3 extracted from its proof) and Theorem 3.6; for each use I checked the hypotheses against the draft.

**Preliminaries (§2, l. 157–239).**
- Lemma 2.1(a)–(d): correct. In (c), the functions in L²_{DΛ′+c} are exactly e_c(x)g(Dx) with g ∈ L²_{Λ′}, and N_{DΛ′+c}(Dr) = N_{Λ′}(r).
- Lemma 2.2: correct. For r ≠ 0, Cauchy–Schwarz over at most R terms gives |b_r|² ≤ R·Σ|c_γ|²|c_γ′|², hence ‖g‖₄⁴ ≤ (1+R)‖g‖⁴.
  Part (b) with J = 2 gives μ_R = 1 − 1/(16(1+R)).
- Lemma 2.3: correct. The bathtub argument is right, and x − sin x ≥ x³/6 − x⁵/120 ≥ x³/12 for 0 < x < π gives β(m) ≥ π²m³/12.
- Lemma 2.4: correct. The Chebyshev set e has μ(e) ≥ m/2. Nazarov's Theorem 1.4 (draft l. 1114–1127) has constant 16e/π ≤ 14, with μ
  normalized by μ(𝕋) = 1 (draft l. 516–518). This gives c_J(m) = (m/2)(m/28)^{2J−2}. The monotonicity claims hold, since
  c₃(m) = m⁵/(2·28⁴) ≤ π²m³/12.
- Lemma 2.5: correct.
- Remark 2.6: correct. Mikheev's hypothesis, as stated at draft l. 3724–3735, follows from Hölder's inequality and Lemma 2.2.

**Proposition 3.4 (l. 272–310).** Correct. Checked in turn:
- ψ is continuous, and both symmetry identities hold.
- ∫₀¹ψ = m_j − m_j² > m_j/(2n), because n ≥ 1/(2(1−μ_*)). So σ exists, and τ = σ/n ≤ 1.
- μ(G_t) > m_j/2. Choosing E′ ⊂ G_t with μ(E′) = m/2 exactly is the reason only N(m/2) and K(m/2) enter; no monotonicity of N, K is needed.
- Since n + 1 > dim V, some normalized combination of the n + 1 translates is orthogonal to V. Moreover |g|² ≤ Σ|f_i|² pointwise, and
  ∫_{G_t}|f_i|² ≤ ∫_G|f|² because G_t + it ⊂ G.
- Hypotheses of Corollary 3.5′ (draft l. 3889–3900; the periodic corrections a), b) are at draft l. 3827–3833): n ∈ ℕ; 0 < τ ≤ 1;
  κ̃² ≥ η > 0; κ > 0; 0 < μ(Ẽ) < 1 (because m ≤ m_j < μ_* < 1); ν = ψ(σ) = m_j/(2n) > 0. All are met.
- Constant: A‴n³μ(Ẽ)²/ν² ≤ 4A‴n⁵/m_j² ≤ 4A‴n⁵/m². Number of steps: J ≤ ⌈4n/m⌉, because the process stops before the measure reaches 1.

Remark 3.5 is also correct: the Hilbert–Schmidt identity, N(m′) ≤ 4R(1−m′)/m′, and N = 0 for m′ > 4R/(4R+1). Its attribution matches
draft l. 3911–4011 and l. 4017–4262, and the "Main lemma" of [Na2] (`logp.tex` l. 94–117) is indeed the expansion step with the
Hilbert–Schmidt count as hypothesis.

**Theorem 1.1 with Lemma 4.1 (l. 320–334).** Correct.
- Lemma 4.1: the blocks D_jA_j lie in [D_j, D_jL_j], with D_iL_i < D_j/2 for i < j. Every r > 0 lies in (D_j/2, D_jL_j] for a unique j,
  and D_j | r holds exactly for pairs inside the block. For a cross pair, first a, then i, then a′ are determined. Hence
  R(Λ) ≤ max{R, 1} = R.
- Theorem 1.1:
  - Near-extremal finite configurations come from Lemma 2.1(a),(b),(d).
  - Multiplying by a character shifts the spectrum into [1, L_j] without changing |p_j| or R(A^i_j).
  - Dilation by D_j uses Lemma 2.1(c); disjointness and the measure m₀ are preserved.
  - The equivalence (W) ⇔ (S) follows.

**Theorem 1.2 with Lemma 5.1 (l. 340–368).** Correct.
- Lemma 5.1: Y ≥ c. By Parseval, ‖Q‖²_HS = Σ_{r≠0}N′(r)|ĉ_{E′}(r)|² ≤ R′m′(1−m′). Then apply Lemma 2.5 with η = c/2.
- Theorem 1.2:
  - #C_γ ≤ J, and N′(r) ≤ J²R, because γ − γ′ = r − s_j + s_{j′} ≠ 0.
  - Condition (N1) follows from Lemma 2.2(b) with μ_* = 1 − 1/(4J²(1+R)); then ⌈1/(2(1−μ_*))⌉ = 2J²(1+R), as in the displayed n.
  - The uniformity in the shifts is genuine, because c_J depends only on J and m.
- Remark 5.2(2): N(m/2) ≤ 73728R/(π⁴m⁵) = 756.9·R/m⁵ and 8(1+R) ≤ 757R/m⁵. So n ≤ 757R/m⁵ and log F_{R,2}(m) ≤ BR²m⁻¹¹log(2R/m).
- Remark 5.2(1): true, but only for J ≥ 3 (see O3).
- Remark 5.2(3): consistent with the thesis record of [Ko] (D4).

**Theorem 1.3 (l. 370–378).** Correct.
- R(C_λ) ≤ R + 2, because adding one point creates at most two new representations of each r ≠ 0.
- N′(r) ≤ 2R + 2K.
- c_* is a minimum over ρ ∈ {1, …, R+2}, so nothing about how B depends on ρ is needed; this implements fix F2 of the target audit.
- Nazarov states Theorem 3.6 (draft l. 3754–3764) "for an arbitrarily small ε > 0". Using it with ε = 1 is legitimate: μ(E′) ≤ 1
  makes μ(E′)^{−2−ε} nondecreasing in ε (see O5).

**Theorem 1.5 (l. 457–509).** Correct, including every constant.
- Step 0: on E = {Dx ∈ F} the residue classes mod D are orthogonal, so C(E, Λ) = max_ρ C(F, Λ′_ρ).
- Step 1: Lemma 6.1(b),(c), with the chosen L, gives ∫_{E′}|g|² ≥ ½β(m/2)‖g‖² for E′ ∈ 𝒜_k with μ(E′) ≥ m/2 and g ⊥ V.
- Step 2:
  - ψ_G(s) ≤ ks.
  - The average of ψ_G over [0, s₀] is at least ν_*. This uses 1 − sinc x ≥ min{x², 1}/12 (alternating series for |x| ≤ π, and
    1 − 1/π for |x| > π) and m_G(1−m_G) ≥ m/(16(1+R)).
- Step 3:
  - Inner sets: G^♭_t ∈ 𝒜_k, G^♭_t + it ⊂ G, and μ(G^♭_t) > m_G − ks ≥ m_G/2.
  - Parameters: γ ∈ [ν/8, 1/8] and M₀ ≤ 8n/ν. The case P = ⌊1/(M₀τ)⌋ gives M′ ≤ 16n/ν; the case P = k gives M′ = n/(ks) ≤ n/ν.
    In both, A″n²M′/γ ≤ 128A″n³/ν².
  - Measure: μ(G∖W) ≤ γμ(Ẽ)/(1−γ) ≤ ν/7, so μ(W) ≥ m_G + 5ν/14 ≥ m_G + ν_*/4.
- Step 4: at most ⌈4/ν_*⌉ steps.

Lemma 3.3 is correctly extracted from draft l. 3521–3609. The relevant pieces are inequality (**) at l. 3591, Lemma 3.4 at
l. 3611–3637, correction c) at l. 3840–3846, and the case Mτ > 1 at l. 3848–3876. That argument uses only M > 1, M ≥ M₀ and
1/(Mτ) ∈ ℕ, so the free partition size 1 ≤ P ≤ 1/(M₀τ) in (ii) is justified. The misprint the paper notes at draft l. 3876
("E′ = ℝ∖E" for "E′ = E") is real.

**Theorem 1.6 with Lemma 6.1 and Remarks 6.2–6.3 (l. 410–453).** Correct.
- Lemma 6.1: #B ≤ 8LR. The pairs in Λ⁰ at distance at most L form a matching, and |φ̂(r)| ≤ s(E). The tail term is controlled by
  ‖g‖₄² ≤ 2(1+R)^{1/2}‖g‖². Part (c) follows from |ĉ_E(r)| ≤ k/(π|r|).
- Theorem 1.6: the reduction to Λ⁰ is a finite-rank perturbation, so Weyl's theorem applies. The spectrum of the compression lies in
  its numerical range, and ε_L → 0. The bound ‖X_E‖_ess ≤ s(E) follows from Y² = X*X ⊕ XX* and the compactness of Q.
- Remark 6.2: |sin(πrm)| ≤ |r| sin(πm) and ∫_E|g^±_j|² = m ± s(E). The orthonormal-sequence argument then puts both endpoints in
  σ_ess, so Φ_R(m) ≥ 1/β(m).
- Remark 6.3: correct.

**Theorem 1.7 and Remark 8.1 (l. 513–548).** Correct in all directions.
- The two forms of (b) are equivalent.
- (a) ⇒ (b) is trivial, and (b) ⇒ (a) goes through Proposition 3.4.
- (c) ⇒ (a): with N(m′) = N′_R(m′) + ⌊8Rm′/δ²⌋ and K = 2/δ.
- (a) ⇒ (c): the polar-decomposition construction f = g − Ug works, since U is isometric on H₊ (there |X_E| ≥ m − δ > 0). It gives
  δ_R = 1/(4Φ_R) and N′_R = ⌊32Rm(1−m)Φ_R²⌋, and Remark 6.2 gives δ_R ≤ β/4.
- (a) ⇔ (d): correct. The reduction to finite sets is Lemma 2.1(b).
- Extremal sets in 𝒜_N: u − c has at most 2N zeros counted with multiplicity. Each component of {u ≤ c} of positive length is a proper
  closed arc whose two distinct endpoints are zeros. Ψ is Lipschitz on the unit sphere.
- (a) ⇔ (e): correct.
- Remark 8.1: correct, via Lemma 2.2 and Hölder's inequality; dim V = 8LR grows like k².

### D2. Item 2 — statements beyond the verified list of the target audit

The verified list (verdict of `targets/zygmund-union/AUDIT.md`) covers:
(1) (W) ⇔ (S);
(2) J translates;
(3) anchored unions, including two lacunary sequences, modulo N93 Theorem 3.6;
(4) unions of arcs and their preimages;
(5) σ_ess(T_E) ⊂ [μ − s, 1], where the blind reconstruction gave min(1, μ + s) as the upper end;
(6) the reformulations, including the extremal sets.

The statements in the paper that go beyond this list are below. I checked all of them; details are in D1 and in section "Item 2".
1. Corollary 1.4 by a direct proof that avoids Theorem 3.6 (only Corollary 3.5′ is used, through Proposition 3.4). Correct; I wrote my
   derivation before comparing.
2. Remark 5.5: nearest-point anchoring gives K_φ ≤ 1 + log((3q₀−1)/(q₀−1))/log q₀; also R({4^k} ∪ {4^k+1}) = ∞. Correct.
3. Corollary 5.3 (boundedly many heavy differences give K_φ ≤ K + RT). Correct.
4. Example 5.4: an anchored union with K_φ ≤ 1 and R(Λ₁ ∪ Λ₂) = ∞ that is not contained in finitely many translates of any Γ with
   R(Γ) < ∞. Correct. This is the respecified example asked for by fix F3.
5. Theorem 1.6: the upper endpoint μ + s and the bound ‖X_E‖_ess ≤ s(E); Remark 6.2 (both endpoints are attained, so Φ_R ≥ 1/β);
   Remark 6.3. Correct.
6. Remark 5.2(1)–(3), including the explicit n ≤ 757R/m⁵ and log F_{R,2} ≤ BR²m⁻¹¹log(2R/m). Correct; (1) needs J ≥ 3 (see O3).
7. Lemma 6.1 in its specific form: #B ≤ 8LR, the two-sided bound with ε_L, and ε_L ≤ 4k(1+R)^{1/2}/(π√L) on 𝒜_k. Correct.
8. Theorem 1.5's explicit constants (L, n = 8LR, ν_*, 𝒲, and F^arc = 2𝒲^{⌈4/ν_*⌉}), the inner sets G^♭_t, and Lemma 3.3(ii) with a free
   partition size P. Correct.
9. Proposition 3.4's explicit n and 𝒲, and the choice E′ ⊂ G_t with μ(E′) = m/2 exactly, which avoids any monotonicity of N and K.
   Correct.
10. Theorem 1.7(b) in two forms; the explicit constants in (a) ⇒ (c); the remark δ_R ≤ β/4; Remark 8.1. Correct.
11. Section 9:
    - Bullet 1: if i takes at most J − 1 values, then A ∪ B lies in J translates of A.
    - Bullet 2: K_φ ≤ #i(A) for the anchoring a + i(a) ↦ a. For fixed r and d there is at most one pair (a′, a) with
      a′ − a = r + d ≠ 0.
    - Bullet 3: Theorem 1.5 applies to every A and i.
    - A negative answer to Question 9.1 would give a single bad pair, via Theorem 1.1.
    - A counterexample needs R(A ∪ B) → ∞ (by (1.3)) and min_φ K_φ → ∞ (by Theorem 1.3).
    - The numerical statements: see D6.

    All correct apart from R1.

### D3. Item 3 — statement of the problem, openness, novelty

- **Quotation.** The quotation at l. 70–72 is identical to draft l. 3778–3784. I compared them programmatically after normalizing the
  TeX macros; Nazarov's wording "original Zygmund's proof" is kept. The location ("immediately after this theorem and its
  Corollary 3.7, in §3.4") is right: Theorem 3.6 is at draft l. 3754, Corollary 3.7 at l. 3766, and the remark at l. 3778.
- **Weak and strong forms.** (W) and (S) at l. 81–83 are faithful readings of "a union of two spectra, each of them satisfying (3.1)"
  with a constant "depending only on the measure of E": (W) is per pair, (S) is uniform for each R. Theorem 1.1 proves them equivalent.
- **Openness.** The paper says the question is open in the abstract (l. 49: "This question remains open, and we do not settle it"),
  in §1.1 (l. 73), at the start of §1.3 (l. 88), in §1.5 (l. 151–152), in §9 (l. 590) and in §10 (l. 594). This is clear and repeated.
- **Novelty.** The attributions are:
  - l. 145 credits Proposition 3.4 to Nazarov: it is the proof of his Theorem 3.6 and the "Main lemma" of [Na2].
  - l. 147 says the mechanism of Theorem 1.2 is that of Nazarov's §3.5, and that fixed shifts are known from Kovrijkine's thesis. It
    claims only the uniformity in the translations as new, "as far as we can tell".
  - l. 149 says "As far as we can tell, Theorems 1.1, 1.3, 1.5, 1.6 and 1.7 and Corollary 1.4 are new". It credits the proof of
    Theorem 1.6 as a quantitative variant of Zygmund's argument as presented in [BD].

  This matches the novelty bullet of the target audit: Proposition A2 is known; for A3 the mechanism is known and the uniformity new as
  far as we can tell; A1.3, A4, A5, A6 and A7.1 are new as far as we can tell.
- **Draft line references.** Every draft line reference in the paper points to the stated content: 3778–3784, 3911–4011, 1114–1127,
  2916–2927, 3879–3885, 3889–3900, 3639–3690, 3795–3876, 3827–3834, 3521–3609, 3591, 3491–3502, 3611–3637, 3840–3846, 3848–3876, 3876,
  4017–4262, 3724–3735 and 3737–3744. Condition (3.4) of Nazarov's §3.5 (draft l. 4307) is indeed a partition into pieces of bounded
  measure with bounded cross-multiplicity, as described at l. 147.

### D4. Item 4 — references

- **[Na1]:** zbMATH 0801.42001 (Algebra i Analiz 5 (1993), no. 4, 3–66) and 0822.42001 (St. Petersburg Math. J. 5 (1994), no. 4,
  663–717). The archive URL serves the file used.
- **[Zy]:** zbMATH 0032.06301 (Ann. Soc. Polon. Math. 21 (1948), 52–69).
- **[BD]:** zbMATH 1107.30021 (Collect. Math. 2006, Vol. Extra, 1–36).
- **[ET]:** Crossref 10.1112/jlms/s1-16.4.212 (16 (1941), no. 4, 212–215).
- **[HJ]:** Crossref 10.1007/978-3-642-78377-7 (Ergebnisse (3) 28, 1994).
- **[Sa]:** Crossref 10.1007/s00220-023-04752-3 (Comm. Math. Phys. 402 (2023), no. 2, 1513–1549). In the arXiv source (v3),
  Theorem 4.3 is "Theorem (Nazarov)" from [Na2], and Appendix A ("Log-integrability") contains its proof, as cited at l. 149.
- **[Mi]:** Crossref 10.1070/SM1975v027n04ABEH002525 ("On lacunary series", Math. USSR-Sb. 27 (1975), no. 4, 481–502). The Russian
  data agree with Nazarov's bibliography (draft l. 5409–5418).
- **[Ko]:** the CaltechTHESIS record (DOI 10.7907/0p2k-ah86) confirms author, title, Ph.D. dissertation and year 2000. Its abstract
  ("We generalize the Zygmund theorem for lacunary series whose Fourier coefficients are replaced with polynomials of uniformly bounded
  degree") matches l. 147 and Remark 5.2(3). The thesis PDF did not download within the time limit. For the exact location (§1.4.3,
  Lemma 5) I therefore rely on the target audit's literature check.
- **[Na2]:** the archive URL serves `logp.tex`; the "Main lemma" is at its l. 94–117.

The bibliography contains no company names.

### D5. Item 5 — build and repository rules

- **Build.** Three pdflatex passes in `/tmp/audit2/build` on a copy of `main.tex`. The final log has no warnings (the only match for
  "warning" is the banner of the `infwarerr` package), no undefined references or citations, no overfull or underfull boxes, and no
  rerun request.
- **PDF current.** The `pdftotext -layout` output of the fresh build is identical to that of the committed `main.pdf`, which has
  15 pages.
- **Metadata of the committed PDF.** Author is exactly "Curated by Paata Ivanisvili"; Creator and Producer are empty. The title page
  and the running heads print the same author line (l. 43 uses `\NoCaseChange`).
- **Acknowledgment.** The last text line before the bibliography is the prescribed acknowledgment sentence (l. 597). It is followed
  by a blank line and `\begin{thebibliography}` (l. 599), and it is the only line under "Acknowledgments".
- **No other mentions.** A case-insensitive search of `main.tex`, of the PDF text and of `code/` for company, lab, product and agent
  names finds only l. 597. Third-party sources are not in the repository: the draft, the preprint and the other sources are in
  `/tmp`, and `code/` contains only the two scripts and their outputs.

### D6. Item 6 — code

- **`code/smallest_case.py`.** Rerun takes 96 s. The output is byte-identical to `code/smallest_case.txt`.
- **`code/checks.py`.** Rerun output is identical to `code/checks.txt`; all checks pass.
- **Table 1.** I reran with five significant digits (`/tmp/audit2/smallest_case_digits.py`, which changes only the print format) and
  compared all 72 entries of Table 1 (8 rows × 9 columns): all are correctly rounded.
- **Text of §9.** Correct, except as noted:
  - l. 586: the l = 2 value 2.49209·10⁻² equals β(1/4) = 2.492092·10⁻² to six digits. The value 7.3·10⁻⁵ occurs three times in the
    table (7.26275, 7.26423, 7.26466·10⁻⁵) and agrees to three digits with the four-term progression (7.26275·10⁻⁵).
  - l. 586: the progression values are right except the l = 5 value, 3.34778·10⁻⁶, printed as 3.4·10⁻⁶ (R1).
  - l. 588: the range "1.6·10⁻⁵ to 7.3·10⁻⁵" is right (1.59474·10⁻⁵ to 7.26497·10⁻⁵), and so are "four or five frequencies"
    (t = 4, 5, 4) and R(A_p ∪ B) ≤ 7.
  - l. 588: "except for p = 7" is right. For p = 7, 2.22·10⁻⁶ < 3.35·10⁻⁶ (R = 4). All other searched values exceed the progression
    with the same R.
  - l. 588, the m = 1/2 intervals: three of the five contain all values. For the Sidon sets and the single sets, the endpoints are
    rounded inward (the extremes are 0.124834, 0.141442 and 0.015707, 0.068002; see O1).
  - l. 588: the progression values at m = 1/2 are right.

## Item 2: my own derivation (Corollary 1.4, Remark 5.5, Corollary 5.3, Example 5.4)

**Disclosure.** I read `main.tex` from top to bottom in sequential chunks before starting item 2, so I had seen the paper's
proofs of Corollary 1.4 and Remark 5.5 before writing this. The derivation below was written from the definitions only. It uses a
different, sharper count: the sign of the difference fixes which element is the larger one. I compared it with the paper afterwards
(comparison at the end of this section).

Notation: S ⊂ ℕ is *q0-lacunary* if λ' ≥ q0·λ for consecutive elements λ < λ' of S. Subsets of q0-lacunary sets are
q0-lacunary (the next element of the subset is ≥ the next element of S). Throughout, q0 > 1.

**(L0) Counting in a window.** If 0 < a < b and x_1 < … < x_N are the elements of S in (a, b], then
b ≥ x_N ≥ q0^{N−1} x_1 > q0^{N−1} a, so N − 1 < t := log(b/a)/log q0, hence N ≤ ⌈t⌉ ≤ 1 + t.
If two elements x < y of S lie in an open interval (a, b) with b/a ≤ q0, then y ≥ q0x > q0a ≥ b, a contradiction: such an
interval contains at most one element of S.

**(L1) R(Λ_i).** Let λ − λ'' = r > 0 with λ, λ'' ∈ Λ_i. Then λ'' ≤ λ/q0 (λ'' is at most the predecessor of λ), so
r ≥ λ(1 − 1/q0), i.e. λ ≤ rq0/(q0 − 1); and λ > r because λ'' ≥ 1. λ determines λ'' = λ − r. By (L0),
N_{Λ_i}(r) ≤ ⌈log(q0/(q0−1))/log q0⌉ ≤ ⌊1 + log(q0/(q0−1))/log q0⌋ = R_0. This R_0 is the paper's; my bound is sharper, e.g. 1
instead of 2 for q0 = 2. Negative r follow by symmetry.

**(L2) Clusters.** Put θ = √q0 and call (λ, λ') ∈ Λ1 × Λ2 *close* if max/min < θ. For fixed λ, a close λ' lies in the open
interval (λ/θ, λθ) of endpoint ratio θ² = q0, so by (L0) there is at most one; symmetrically for fixed λ'. So the close pairs
form a (partial) matching. The clusters are the close pairs and the remaining singletons, so every cluster has at most 2 elements.
For a 2-element cluster {λ, λ'} and g = a e_λ + b e_λ',
∫_{E'}|g|² = ∫_{E'}|a + b e_{λ'−λ}|² ≥ (m' − s(E'))(|a|² + |b|²) ≥ β(m')‖g‖², where m' = μ(E'), by Lemma 2.3(a),(c). For singletons
the constant is m' ≥ β(m'). So c = β(m') works for all clusters, uniformly.

**(L3) Cross multiplicity.** Fix r ≠ 0 and count pairs (ν, ν') ∈ Λ² with ν − ν' = r lying in different clusters.
(i) ν, ν' in the same Λ_i: such pairs are always in different clusters, since a cluster has at most one element of each Λ_i. There are
at most R_0 for each i, so at most 2R_0 in total.
(ii) ν ∈ Λ1, ν' ∈ Λ2: a close pair is a matched pair, hence in one cluster; so only non-close pairs count. For them
M := max(ν, ν') ≥ θ·min, so |r| = M − min ≥ M(1 − 1/θ), i.e. M ≤ |r|θ/(θ − 1); and M > |r| since min ≥ 1. The sign of r
decides which of ν, ν' is M (M = ν if r > 0, M = ν' if r < 0), and M determines the pair. By (L0) there are at most
k(q0) := ⌈log(θ/(θ−1))/log q0⌉ = ⌈log(√q0/(√q0 − 1))/log q0⌉ such pairs.
(iii) ν ∈ Λ2, ν' ∈ Λ1: the same bound k(q0).
Hence N'(r) ≤ 2R_0 + 2k(q0) for every r ≠ 0.

**(L4) Conclusion.** Apply Lemma 5.1 (the clusters lemma) with R' = 2R_0 + 2k(q0) and c = β(m'). It gives (N2) with
N(m') = ⌊4R'm'(1 − m')/β(m')²⌋ and K(m') = 2/β(m'). Since Λ1 ∪ Λ2 ∈ 𝒰_{R_0}, Lemma 2.2 gives (N1) with μ_* = μ_{R_0} and
K_* = 2. Proposition 3.4 then gives C(E, Λ1 ∪ Λ2) ≤ H_{q0}(μ(E)). The reduction to disjoint sets (replace Λ2 by Λ2 \ Λ1, which is
still q0-lacunary) is Lemma 2.1(d). The only input from N93 is Corollary 3.5′ inside Proposition 3.4. N93 Theorem 3.6 and Theorem 1.4
are not used: clusters have at most 2 elements, so Lemma 2.4 is only needed for J ≤ 2, where it reduces to Lemma 2.3.
**Corollary 1.4 is correct.**

**Remark 5.5 (nearest-point anchoring).** Let Λ1 ≠ ∅, let φ(λ') be a nearest point of Λ1 to λ' (any tie-breaking), and let
(λ, λ') ∈ Λ1 × Λ2 be unanchored with λ − λ' = r (the convention of (1.5)); put ρ := |r|. Since |φ(λ') − λ'| ≤ ρ, the points λ and
φ(λ') are distinct elements of Λ1 with |λ − φ(λ')| ≤ 2ρ. Let u < w be these two points; w ≥ q0u gives
w − u ≥ w(1 − 1/q0), so λ ≤ w ≤ 2ρq0/(q0 − 1) =: Y.
- r > 0 (λ > λ'): λ ∈ Λ1 ∩ (ρ, Y] (λ > ρ because λ' ≥ 1), at most ⌈log(2q0/(q0−1))/log q0⌉ choices, each determining the pair.
- r < 0 (λ' > λ): λ' = λ + ρ ∈ Λ2 ∩ (ρ, Y + ρ], at most ⌈log((3q0−1)/(q0−1))/log q0⌉ choices, each determining the pair.

Hence K_φ ≤ ⌈log((3q0−1)/(q0−1))/log q0⌉ ≤ 1 + log((3q0−1)/(q0−1))/log q0. **Remark 5.5 is correct.** Together with Theorem 1.3
for R = R_0 and K = ⌊1 + log((3q0−1)/(q0−1))/log q0⌋, it reproves Corollary 1.4 via N93 Theorem 3.6.

"R({4^k} ∪ {4^k + 1}) = ∞": the difference 1 has infinitely many representations, and both sets are q0-lacunary for some q0 > 1
(e.g. q0 = 2.5 for k ≥ 0). Correct.

**Corollary 5.3.** Let H = {r : ρ12(r) > K}, so #H ≤ T. Take φ as in the paper: subtract the least r ∈ H with λ' − r ∈ Λ1, if there
is one. Fix r and count the unanchored pairs (λ' − r, λ').
- If r ∉ H, there are at most ρ12(r) ≤ K pairs at all.
- If r ∈ H, then r ∈ H(λ'), so r_0 = min H(λ') ∈ H \ {r} (the pair is unanchored), and (λ' − r_0, λ' − r) ∈ Λ1² has difference
  r − r_0 ≠ 0. For each of the at most T − 1 values of r_0 there are at most R values of λ'.

So K_φ ≤ max{K, R(T − 1)} ≤ K + RT. The sign convention (λ' − λ here, λ − λ' in (1.5)) does not matter, because K_φ is a sup over
all r. Exchanging Λ1 and Λ2 (needed when Λ1 = ∅) maps ρ12(r) to ρ12(−r) and keeps #H. **Correct.**

**Example 5.4.** Put M_k = N_k + j_k.
- Lacunarity: N_{k+1}/N_k > 4 and M_{k+1} > N_{k+1} > 4M_k, so both sets are strictly 4-lacunary.
- R(Λ_i) ≤ 1: for l < k, N_l < N_k/4, so N_k − N_l ∈ (3N_k/4, N_k), and these intervals are disjoint (3N_{k+1}/4 > 3N_k). The same
  holds for (M_k).
- Disjointness: M_k ≠ N_k (j_k ≥ 1); N_l > 4M_k for l > k; N_l < N_k < M_k for l < k.
- R(Λ1 ∪ Λ2) = ∞, since every j occurs as M_k − N_k infinitely often.
- K_φ ≤ 1. The unanchored pairs are (N_l, M_k) with l ≠ k, with difference N_l − M_k.
  - For l > k the difference lies in (3N_l/4, N_l), as M_k < N_{k+1}/4 ≤ N_l/4.
  - For l < k it lies in (−M_k, −M_k + N_k/4) ⊂ (−5N_k/4, −3N_k/4), as j_k < N_k/4 and 1 ≤ N_l < N_k/4.
  - The positive intervals are pairwise disjoint, and so are the negative ones (N_{k+1} > 5N_k/3). So each r determines one index
    and then the other.
- Not contained in J translates of any Γ with R(Γ) < ∞: pick j ∈ ℕ outside the finite set {s_b − s_a}. By pigeonhole over the
  infinitely many k with j_k = j, one pair (a, b) has N_k − s_a ∈ Γ and N_k + j − s_b ∈ Γ for infinitely many k. Then
  N_Γ(j + s_a − s_b) = ∞ with j + s_a − s_b ≠ 0.
- Such sequences exist: enumerate ℕ with infinite repetition and let N_k grow fast enough.

**Correct.**

**Comparison with the paper (after the derivation).** The paper's proof of Corollary 1.4 (l. 392–402) uses the threshold
|λ − λ'| < max/K_0 with K_0 = 1 + ⌈1/(√q0 − 1)⌉. This ensures (K_0/(K_0−1))² ≤ q0; I checked that K_0 − 1 ≥ 1/(√q0 − 1) is
equivalent to K_0/(K_0−1) ≤ √q0. The paper does not use the sign of r, so it gets N'(r) ≤ 2R_0 + 4(1 + log K_0/log q0) instead of my
2R_0 + 2k(q0). Both are valid; the paper's constants are larger, but every step is correct. The paper's Remark 5.5 uses r = λ' − λ,
the opposite sign to (1.5). Its two cases match mine with the signs exchanged, and the bound is the same. Corollary 5.3 and Example 5.4
match my derivations.

**Numerics (evidence only; `/tmp/audit2/lac_check.py`, `/tmp/audit2/kphi_search.py`).** I tested random and adversarial q0-lacunary
pairs for q0 ∈ {1.02, 1.05, 1.1, 1.25, 1.3, 1.5, 2, 3, 4, 10}, with up to 60 elements each and integers up to 10^12. The close pairs
always formed a matching. The maxima of R(Λ_i), of N'(r) and of K_φ (nearest-point anchoring, worst tie-breaking in the search)
always stayed below R_0, R'(q0) and 1 + log((3q0−1)/(q0−1))/log q0 respectively. For example, for q0 = 2: R ≤ 1 vs R_0 = 2,
N' ≤ 4 vs R' = 16, K_φ ≤ 2 vs 3.32. For q0 = 1.05: R ≤ 35 vs 63, N' ≤ 46 vs 436, K_φ ≤ 14 vs 78.

## Required changes

**R1 (l. 586).** Replace `\sci{3.4}{6}` (the fourth value in the list "for l = 2, …, 8") by `\sci{3.3}{6}`.
The computed value for the progression {0, 1, 2, 3, 4} at m = 1/4 is 3.34778·10⁻⁶ (rerun with five significant digits,
`/tmp/audit2/smallest_digits.txt`). The committed output prints 3.35e-06, so 3.4 comes from rounding twice. Nothing else changes; in
particular the comparison "except for p = 7" at l. 588 stays true (2.22·10⁻⁶ < 3.35·10⁻⁶).

There are no other required changes.

## Optional suggestions

**O1 (l. 588).** "the values found lie in [0.125,0.141] for the Sidon sets … and in [0.016,0.068] for the single sets": the extremes
are 0.124834, 0.141442, 0.015707 and 0.068002, so these two intervals do not literally contain all values. Use [0.124,0.142] and
[0.015,0.069], or write "approximately". The other three intervals are fine. Printing four or five digits in `code/smallest_case.py`
would avoid this kind of double rounding (cf. R1).

**O2 (l. 381 and l. 405).** ρ₁₂ in Corollary 5.3 and r in Remark 5.5 use λ′ − λ, while (1.5) uses λ − λ′. This is harmless, since
K_φ is a sup over all r and the hypothesis of Corollary 5.3 is invariant under r ↦ −r. Using λ − λ′ throughout would read more
smoothly; in Remark 5.5 the two cases r > 0 and r < 0 would then swap.

**O3 (l. 367, Remark 5.2(1)).** Add "for J ≥ 3" and an example. For J ≤ 2, Λ ⊂ (Γ+s₁) ∪ (Γ+s₂) always lies in 𝒰_R. For J = 3, take
Γ = {4^j} and Λ = Γ ∪ (Γ+1) ∪ (Γ+2). In any splitting Λ = Λ₁ ∪ Λ₂, for each j two of 4^j, 4^j+1, 4^j+2 lie in the same Λ_i, with
difference 1 or 2. By pigeonhole, one N_{Λ_i}(d) is infinite, so Λ ∉ 𝒰_{R′} for every R′.

**O4 (l. 65 and abstract l. 49).** "Zygmund [Zy] proved that C(E,Λ) < ∞ … whenever R(Λ) < ∞". Nazarov himself notes (draft
l. 4280–4281) that "Zygmund himself proved his theorem for Fourier series with the Hadamard gaps". The paper already says "we use the
formulation of [Na1, §3.4]"; one more clause would remove any doubt, e.g. "Zygmund [Zy] proved this for Hadamard lacunary Λ; the
formulation with R(Λ) < ∞ is the one in [Na1, §3.4]".

**O5 (l. 371).** "By [Na1, Theorem 3.6] with ε = 1": Nazarov states the theorem "for an arbitrarily small ε > 0" (draft
l. 3755–3756). Add "(since μ(E′) ≤ 1, the bound for any ε ∈ (0, 1] implies the one with exponent 3)". The same monotonicity justifies
"for every ε > 0" before (1.3) at l. 65.

**O6 (l. 147).** "estimating each fibre by a Turán-type lemma": in [Na1, §3.5] the fibres are sets of bounded measure on the line.
They are estimated by the Chapter 2 bound ∫_E|f_j|² ≤ (1 − e^{−Aμ(E)μ(Σ_j)})‖f_j‖² (draft l. 4333–4338), which rests on the Turán-type
local estimates. A more precise wording would be "by Nazarov's estimate for spectra of finite measure ([Na1, Ch. 2]), itself based on
a Turán-type lemma".

**O7 (l. 141).** "By Theorem 1.5, every 𝒞_{R,k}(m) is finite": add the one-line reason. If E ∈ 𝒜_k and μ(E) ≥ m, shrinking one arc
gives E′ ⊂ E in 𝒜_k with μ(E′) = m, so 𝒞_{R,k}(m) ≤ F^arc_{R,k}(m) by Lemma 2.1(a).

**O8 (l. 395 and l. 399).** Sharper constants are available, though not needed. One can take R₀ = ⌈log(q₀/(q₀−1))/log q₀⌉. Using the
sign of r gives N′(r) ≤ 2R₀ + 2⌈log(√q₀/(√q₀−1))/log q₀⌉ (section "Item 2", (L1)–(L3)).

**O9 (bibliography).** [Ko]: add DOI 10.7907/0p2k-ah86 and the first name (Oleg E. Kovrijkine). [Mi]: add "no. 4" for the English
translation.

**O10 (abstract l. 49).** "where s(E) is the largest modulus of a nonzero Fourier coefficient of χ_E" can be read as including the
zeroth coefficient. "the largest modulus of a Fourier coefficient of χ_E with nonzero index" says what is meant (the definition at
l. 122 is unambiguous).

## Re-review (round 1)

Date: 2026-12-07. Re-reviewer: paper auditor 2. For this round I read `REVISIONS.md` and `AUDIT_paper_1.md`.

Version checked (working tree; no file changed during the re-review):
- `main.tex` md5 5e65a45150ef6251c5442830b5aab737 (630 lines); `main.pdf` md5 db06364575676a77654b59f9cbed1f46 (16 pp.).
- `code/smallest_case.py` md5 dbb99684e2915a30502d2a61fbcc194c (394 lines); `code/smallest_case.txt` md5 d9a31e68e8fc7f915443b26b493dc154
  (188 lines).
- `code/checks.py` md5 8b430c47449dc4638d9866e0749b576f; `code/checks.txt` md5 06ba677cb04489fd6bf7a86cc0f9fe42.

Compared with the audited `main.tex` (md5 d7cbbd2c…), exactly 26 lines differ, all at unchanged line numbers: 49, 65, 128, 142, 147,
367, 371, 381, 385, 405, 448, 566, 575–582 (Table 1), 586, 588, 590, 594, 611, 614. Every one of them is covered by an entry of
`REVISIONS.md`.

### Verdict (round 1)

**PASS.**
- The required changes of both audits are applied correctly.
- The optional changes taken from my list are correct.
- The regenerated numerics reproduce exactly and respect the provable progression bounds.
- No new mathematical claim was added.
- Build, metadata and writing rule are in order.

No changes are required. One optional remark is at the end.

### Task 1 — my R1 and the optional changes taken from my list

- **R1 (l. 586): applied correctly.** The fourth value is now `\sci{3.3}{6}`, and the output gives v₅ = 3.3478·10⁻⁶. The script now
  rounds the list from the doubles (output line "progressions at m = 0.25, rounded"). All seven values at m = 1/4 and all seven at
  m = 1/2 (l. 588) agree with it.
- **O1 (l. 588): applied correctly.** The script prints the m = 1/2 ranges rounded outward (floor and ceiling at three decimals),
  together with the five-digit extremes, and the text says "(endpoints rounded outward)". The intervals in the text equal the printed
  ones and contain all values:
  - Sidon: [0.124, 0.141], extremes 0.12483 and 0.14066;
  - A_p ∪ (A_p+1): [0.011, 0.049], extremes 0.011336 and 0.048200;
  - random: [0.011, 0.048], extremes 0.011336 and 0.047519;
  - searched: [0.011, 0.044], extremes 0.011336 and 0.043998;
  - single: [0.015, 0.050], extremes 0.015707 and 0.049842.
- **O2 (l. 381, 385, 405): applied correctly.** ρ₁₂(r) now counts the pairs with λ − λ′ = r, as in (1.5).
  - Proof of Corollary 5.3. Exchanging Λ₁ and Λ₂ replaces ρ₁₂(r) by ρ₁₂(−r), which preserves the hypothesis. With
    H(λ′) = {r ∈ H : λ′ + r ∈ Λ₁} and φ(λ′) = λ′ + min H(λ′), the counted pairs (λ′ + r, λ′) are exactly the pairs of (1.5) with
    difference r. For r ∉ H there are at most K of them. For r ∈ H, r₀ = min H(λ′) lies in H∖{r}. For each of the at most T − 1
    values of r₀, the pair (λ′ + r₀, λ′ + r) ∈ Λ₁² has the fixed difference r₀ − r ≠ 0, so at most R values of λ′ occur. Hence
    K_φ ≤ K + RT, as stated.
  - Remark 5.5, now with r = λ − λ′. If r < 0, then λ′ = λ + |r| ∈ (|r|, Y + |r|]. If r > 0, then λ = λ′ + r ∈ (r, Y]. The two cases
    are swapped correctly, and the bound 1 + log((3q₀−1)/(q₀−1))/log q₀ is unchanged.
- **O3 (l. 367, Remark 5.2(1)): applied correctly.**
  - J ≤ 2: Λ ⊂ (Γ+s₁) ∪ (Γ+s₂) is the union of Λ ∩ (Γ+s₁) and Λ∖(Γ+s₁). Each part lies in a translate of Γ, so Λ ∈ 𝒰_R. For
    Γ = {4^j}, R(Γ ∪ (Γ+1)) = ∞, because the difference 1 has infinitely many representations.
  - J ≥ 3: the example Γ ∪ (Γ+1) ∪ (Γ+2) lies in three translates, so it serves for every J ≥ 3. The pigeonhole argument is correct
    and does not need Λ₁ and Λ₂ to be disjoint. For every j, two of 4^j, 4^j+1, 4^j+2 lie in a common Λ_i at distance 1 or 2, so one
    of the four counts N_{Λ_i}(1), N_{Λ_i}(2), i = 1, 2, is infinite.
- **O4 (l. 49 and l. 65): applied correctly.** l. 65 now credits Zygmund with the Hadamard-lacunary case, citing draft l. 4280–4281.
  It credits [Na1, §3.4] with the formulation for R(Λ) < ∞. The abstract says "By Zygmund's theorem, in the form given by Nazarov".
- **O5 (l. 371): applied correctly.** The factor in (1.3) is μ(E)^{−2−ε}. Since μ(E′) ≤ 1, μ(E′)^{−2−ε} ≤ μ(E′)^{−3} for
  ε ∈ (0, 1], so the theorem for any such ε gives the bound with exponent 3.
- **O6 (l. 147): applied correctly.** I checked the new sentence against the draft.
  - Draft l. 4333–4338 is the Chapter 2 bound ∫_E|f_j|² ≤ (1 − e^{−Aμ(E)μ(Σ_j)})‖f_j‖², used for the fibres in §3.5.
  - Its proof in §2.2 invokes the Turán lemma (draft l. 2037).
  - The form "(lines 4333--4338)" follows the paper's convention for [Na1] (l. 65, 145, 221, 237, 255, 269, 313). The bibliography
    entry of [Na1] identifies the source file.
- **O7 (l. 142; cited as l. 141 in my audit): applied correctly.** 𝒞_{R,k}(m) (l. 137) is a supremum over μ(E) ≥ m. Shrinking the
  arcs gives E′ ⊂ E in 𝒜_k with μ(E′) = m. Lemma 2.1(a) gives C(E,Λ) ≤ C(E′,Λ), and Theorem 1.5 with D = 1 gives
  C(E′,Λ) ≤ F^arc_{R,k}(m).
- **O9 (l. 611 and l. 614): applied correctly.** [Ko] has the middle initial and the DOI of the thesis; [Mi] has "no. 4" for the
  translation.
- **O10 (l. 49): applied correctly.** The abstract now reads "a Fourier coefficient of χ_E with nonzero index".
- **O8: declined.** It was optional and concerned sharper constants that the paper does not need.

### Task 2 — audit 1's items as applied; the regenerated numerics

- **Code (audit 1, R1(a)).** I diffed the new script against the audited one (my copy from round 1).
  - What changed:
    - periodized-arc starts for the ten best positive differences d, each as a grid version with d = 1 and as the exact arc
      within {x : dx ∈ F};
    - descent within one residue class mod d for d > 1;
    - the same starts in the calibration;
    - the reported value min(search, v_l);
    - labels, outward rounding and the printed configurations.
  - What did not change: the seeds (2026 and 1) and the local searches (150 proposals).
  - The periodized starts draw no random numbers, and the local searches run without them. This explains why the configurations did
    not change.
- **Reproduction.** A fresh run of `code/smallest_case.py` in /tmp reproduces `code/smallest_case.txt` byte for byte (286 s on a
  heavily loaded machine). `code/checks.py` reproduces `code/checks.txt`.
- **Table 1 (l. 575–582).** The eight rows are byte-identical to the LaTeX rows printed by the script. The configuration columns
  R(A_p ∪ B), #i(A_p), K_φ and R(S) are unchanged. 31 of the 40 values changed, and none increased.
- **Provable bounds.** For all 80 sets (both values of m), the reported value is at most β(m) and at most v_l for the longest
  progression in the set.
  - I rebuilt the sets from the printed configurations: Sidon prefixes, A_p ∪ (A_p+1), A_p ∪ B with the printed displacements, and
    the printed single sets.
  - Brute-force longest progressions agree with the output for all 80 sets.
  - The configurations satisfy B ∩ A_p = ∅, R(B) ≤ 2, displacements in {1, …, 2p} and R(S) ≤ R(A_p ∪ B). They reproduce the columns
    R(A_p ∪ B), #i(A_p), K_φ and R(S).
  - The 13 annotations "(v_l smaller by the factor 1.000000000)" agree with "never exceeded this v_l by a factor larger than
    1 + 10⁻⁹" (l. 586).
- **Independent spot-check of the values.** I recomputed smallest eigenvalues with closed-form arc coefficients (no grid, no FFT):
  - for the 50 sets (both m) whose set found is {x : dx ∈ I} with a single arc I;
  - for the best periodized arc of all 80 sets.

  All agree with the output to the printed five digits. The largest relative deviation, 3.3·10⁻⁵, is within the rounding of the
  printed values.
- **§9 text (l. 566–590), claim by claim.** Every claim is correct against the code and the output:
  - Method (l. 566): the description matches the code.
  - Bounds (l. 586): (B1) and (B2) follow from Lemma 2.1(a),(c) and Remark 6.2, with the correct quantifiers. v₂ = 2.4921·10⁻² agrees
    with β(1/4) = 2.492092·10⁻².
  - Progressions in A_p ∪ (A_p+1): 0, 16, 32 (p = 7) and the four-term progressions 36, 206, 376, 546 (p = 17), 81, 196, 311, 426
    (p = 19) and 128, 378, 628, 878 (p = 31) lie in these sets. Their longest progressions have length 3 for p = 7, 11, 13, 23, 29 and
    4 for p = 17, 19, 31.
  - 7.3·10⁻⁵: the value occurs eight times. Each time the set contains a four-term progression and the value is 7.2627·10⁻⁵ = v₄.
  - Row minima: the searched displacements give the minimum for p = 7, 11, 17 (2.2·10⁻⁶, 2.6·10⁻⁶, 3.0·10⁻⁷), the three smallest values
    in the table. Otherwise the minimum is A_p ∪ (A_p+1) or random; for p = 23, searched equals random to five digits.
  - The three smallest cases: d = 10, 30, 40, each with one arc; t = 4, 5, 4; values on the main frequencies 7.2627·10⁻⁵,
    1.5942·10⁻⁵, 7.2627·10⁻⁵.
  - "except for p = 7": 2.22·10⁻⁶ < v₅ = 3.35·10⁻⁶. For the other primes the searched value exceeds v_{R+1}.
  - The count at l. 590 is 32 + 6 + 2:
    - 32 values attained by single periodized arcs: 31 sets found with one arc, plus the p = 7 single set, attained by the exact
      periodized arc with d = 32;
    - 6 values attained with F a union of two or three arcs;
    - 2 exceptions: A_7 ∪ (A_7+1) with 21 arcs, and the p = 11 single set with 488 arcs.
    This is as `REVISIONS.md` says.
- **No conclusion depends on the old values.**
  - The trend sentence on A_p ∪ (A_p+1) (old l. 588), which is false for the new values, is deleted.
  - The comparisons are restated from the new output.
  - The conclusion at l. 590 ("They do not point to a counterexample") now rests on the count of values attained by sets covered by
    Theorem 1.5.
  - The only other mention of the experiments (l. 152) is qualitative and still holds.
- **R2 (l. 594): applied correctly.** The new sentence is the one audit 1 suggested. It is consistent with l. 371: the constants B_ρ of
  [Na1, Theorem 3.6] are not explicit.
- **Audit 1's optional items.**
  - Applied correctly:
    - O1 (l. 448): "by Lemma 2.3(a)", which gives s(E) ≤ sin(πm)/π;
    - O3 (l. 128): "neither endpoint of the interval can be removed", supported by Remark 6.2, where both endpoints lie in σ_ess;
    - O6 (l. 586): the v_l for l ≥ 3 are labelled as search values, that is, upper bounds.
  - O2 was declined, and neither of its two claims appears in the paper.
  - O4 required no change.
  - The [BD] volume (O5) was not added; that item was optional.
  - R1(g): `STATUS.md` now describes the new starting sets.

### Task 3 — no new mathematical claims

No theorem, proposition, lemma or corollary was added. The only change in a statement is the sign convention of ρ₁₂ in Corollary 5.3,
which gives an equivalent statement.

The new mathematical text consists of:
- the corrected Remark 5.2(1), an elementary example with complete proof;
- the justifications at l. 142 and l. 371;
- the citation at l. 448 and the rewording at l. 128;
- the elementary progression bounds at l. 586, from Lemma 2.1 and Remark 6.2;
- the direct application of Theorem 1.5 at l. 590.

Audit 1's O2 was not added.

### Task 4 — build, metadata, writing rule

- **Build.** Three pdflatex passes of the revised `main.tex` in /tmp exit with code 0. The log has no warnings, no undefined references
  and no overfull or underfull boxes. The PDF has 16 pages.
- **Committed PDF is current.** Its text (pdftotext -layout) is identical to that of the fresh build. A rebuild with SOURCE_DATE_EPOCH
  set to its creation date (2026-12-07 04:08:02 UTC) is byte-identical to it (md5 db06364575676a77654b59f9cbed1f46).
- **Metadata.** The committed PDF has Author exactly "Curated by Paata Ivanisvili" and empty Creator and Producer.
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are as prescribed.
- **Writing rule.** I found no company, product or lab names and no e-mail domains in `main.tex`, the PDF text, `code/`,
  `REVISIONS.md`, `STATUS.md` or either audit report. The only exception is the prescribed acknowledgment sentence (l. 597), which is
  unchanged and is the last line before the bibliography.

### Note on my round-1 audit

My D6 checked that the numerics reproduce and are rounded correctly. It did not check the elementary upper bounds (B1) and (B2) given
by two-element subsets and progressions. Audit 1's R1 found Table 1 entries above these bounds. The revised table satisfies them for
all 80 sets (Task 2).

### Optional (not required)

- **l. 566 and l. 586.** The values v_l are searched with more effort than l. 566 states:
  - code l. 306: ten starting sets (an arc, a random set and eight sublevel sets), plus the periodized arcs, with at most sixty
    alternations; the calibration header of the output says the same;
  - l. 566: six starting sets and at most forty alternations.

  One could add "(for the progressions {0, …, l−1}: ten starting sets and at most sixty alternations)". Nothing depends on this,
  because each v_l is the exact value of an explicit set.

### Final verdict (round 1)

**PASS.** No required changes remain.
