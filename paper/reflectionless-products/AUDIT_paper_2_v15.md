# Paper audit 2, version 15 (reflectionless-products, N060)

Curated by Paata Ivanisvili

Auditor: paper auditor 2 (independent; `AUDIT_paper_1_v15.md` not opened). No git write command was run. Scratch: `code_audit2_v15/`
(`v14.tex` = `git show 29f16c3b:paper/reflectionless-products/main.tex`, md5 49d68b493ea3774895ab0252c0a82914; `builddir.txt`).

Audited: commit b5db91a2, `main.tex` md5 c90695567c25a9e0cbcb30cdda9c23fc, `main.pdf` md5 9e5a97eafdb97207717e6aaae3f87822, 148 pp.
Record (md5 as in STATUS): `constructor_Q.md` 0c15cdbe8adfa7a22b73a1f8bba756c1, `audit_hostile_Q.md` c1aa46258142f4898561e3e83e7271c0,
`blind_reconstruction_Q.md` 10a37ead1a96a74e1134d08231075c7b, `blind_statements_Q.md` e38d03940a984b855e714e9b2748aa1d, `AUDIT.md`
5b45d495e6a82484568e198c00f8afd2, `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5.

## Verdict: PASS WITH FIXES

The mathematics of Section 22 is correct and complete; no gap was found. Three minor fixes are required: one marker, one notational slip
in a proof, and one degenerate case in a † remark. Build, formalities and the record all check.

## 1. Section 22 read as a referee

- **Lemma 22.1** (`lem:goodwindowRG`). (a): the proof of `lem:goodwindow`(a) (dyadic shells; Lebesgue–Besicovitch) uses only local finiteness. Correct.
  (b): the split of τ ∉ [a,b] into (a−1,a), (b,b+1), the bounded rest (|κ| ≤ 2, since |t−τ| ≥ 1) and |τ| ≥ R covers everything, because
  (a−1,b+1) ⊂ {|τ| < R}. The mean value bound β|t|(|τ|/2)^{−1−β} holds since |t| ≤ R/2 − 1. Monotonicity, and the criterion for strict
  monotonicity, are correct (k is strictly decreasing on each half-line). The absolute convergence of Γ_Ω and the finiteness of 𝒥^{(c)}_Ω are
  correct. U^{(c)} ∈ C¹ follows from the continuity of W^Ω. Hostile F2 is applied.
- **Lemma 22.2** (`lem:ellGamma`). `lem:local`(b) applies with J = (a,b). J×J and Ω×Ω differ by a null set because ν({b}) = 0. The bound
  eq:farbound with the variables exchanged needs |τ| < R − 1 and |t| ≥ R, and both hold. Fubini, the cancellation of the ∫g dν terms and the
  oddness of k give ∫_Ω gW^Ω dν = −E, so Γ_Ω(g) = −I − E = −ℓ_ν(g). The signs are correct. Hostile F1 is applied ("of Section 3", "bound").
- **Lemma 22.3** (`lem:firstvar`). Since g ≠ 0, L > 0. ε₀ gives monotonicity (slope ≥ ½) and T_ε(Ω) ⊂ [a,b]. The bound
  |k(z+εh)h| ≤ 2^β L|z|^{1−β} is correct, so dominated convergence applies. The derivative is −(first term of Γ) + ∫(c − W^Ω)g dν =
  c∫g dν − Γ_Ω(g). Correct.
- **Theorem 22.4** (`thm:varchar`).
  - (b)⇒(a) and (c)⇒(a): correct, via Lemmas 22.1(a), 22.2 and 22.3. Only directions supported inside (a,b) are used.
  - (a)⇒(b) and (a)⇒(c): Proposition WI is used for good windows, its doubly checked case. `thm:windowmin`'s standing hypotheses are matched;
    𝒥^{(c)} = 𝒥_Ω when ν(Ω) > 0, and 𝒥 ≡ 0 when ν(Ω) = 0.
  - Single atom, checked directly. For p ∈ (a,b), W^Ω ≡ wk(p)1_{|p|>1} = W_ν(p) and 𝒥^{(c)}(T) = w[(c−c₀)T(p) + c₀a]. For p ∉ [a,b],
    everything vanishes; p ∈ {a,b} is impossible.
  - Constants: the test function g = min{1,(2/δ)dist(·, ℝ∖(a+δ/2, b−δ/2))} is Lipschitz, supported in (a,b), and has ∫g dν ≥
    ν([a+δ,b−δ]) > 0. So the constants in (b) and (c) are unique and equal. Correct.
  - The sentence after the theorem (single atoms included) is correct. The † product sentence follows from Theorem A, which holds for every
    locally finite ν.
- **Remark 22.5** (†).
  - (a): the weak forms are correct, with the quantifier "there are good windows" (hostile F3).
  - (b): correct, except that "only ε ≥ 0" fails when g(a) = g(b) = 0, since then both signs are admissible (Fix 3).
  - (c): the splitting computation (w²/4)V_β(2h) + (w/2)[Φ(p+h) + Φ(p−h) − 2Φ(p)] is correct. Φ is C² near p by Theorem IP\* and
    W^Ω ∈ C^∞(a,b).
- **Lemma 22.6** (†, `lem:farfield`). The binomial coefficients a_n = (β)_n/n! lie in (0,1]. The tail bound 2|σ|ρ^{N+1}/t holds for
  t ≥ 2ρ. Moment uniqueness gives N. The limit at −∞ is −(−1)^N a_N M_N. Correct.
- **Corollary 22.7** (`cor:rigidity`).
  - If ν′ were 0 or a single atom, ν would be finite, and Theorem F gives a contradiction. Hence ν(ℝ) = ∞, and ν({|t|>T}) = ∞ for every T.
  - Good windows in D for ν are good windows for ν′ (finite upper density is local).
  - W_ν − W_ν′ = F_σ − C(σ) on [a₁,b₁]. The D∖Ω₁ parts coincide and converge absolutely; κ(t,·) is bounded on [a,b].
  - From ∫gh dν = 0 for all Lipschitz g, density gives h = 0 ν-a.e. on Ω₁. A countable cover then gives h = 0 ν-a.e. on D.
  - Points t_n → ∞ with h(t_n) = 0 and F_σ(t_n) → 0 give C(σ) + c − c′ = 0. Lemma 22.6 then gives a contradiction unless σ = 0. Correct.
  - Example δ_{±0.1}: correct (Proposition B covers cδ_p, the constant is 0 since |p| < 1, and (−1,1] is good).
  - Paragraph after the corollary: correct. The exceptional case is "both are 0 or single atoms", and 0 vs δ₀ shows that ν ≠ 0 is needed.
  - Notational slip: "c∫g dν" for g that is defined only on [a₁,b₁] (Fix 2).
- **Remark 22.8** (†). The blind's route is correctly summarized. Mean zero for ν′ is automatic. h = γ on supp ν∖K (continuity). G is
  analytic, G(1/t_j) = γt_j^β, so γ = 0 and G ≡ 0.
- **Corollary 22.9** (`cor:rigidityRd`).
  - The rotation, `rem:reduction`(b),(c) (local finiteness) and Theorem A give products. O^{−1}(A×B) misses the slab because
    |⟨x,n⟩| > |t₀| + R + 1.
  - The cases ν = 0 (Theorem F) and ν = wδ_p (hyperplane {⟨x,n⟩ = p} ∥ L; ν′ finite, so it is 0 or an atom) are correct.
  - The exceptional case "the other one is 0 or a weighted hyperplane" is correct. The hostile's optional "equivalently both" would be
    false (μ′ = 0), and the paper rightly does not use it.
  - The necessity paragraph and the "determined by its restriction" sentence are correct.

## 2. Markers and the record

- The markers in Section 22 match §1.13, the STATUS table and the record:
  - Unmarked: Lemmas 22.1–22.3, Theorem 22.4 and Corollaries 22.7 and 22.9. The blind covers them through P1, P2, P3, its two-sided first
    variation in (c)⇒(a), and R1–R3.
  - †: the product sentence, Remark 22.5, Lemma 22.6 and Remark 22.8.
  - Lemma 22.6 is used, but the corollary is unmarked because the blind proved it without the lemma. This follows the stated convention
    and is acceptable.
  - The cited results (subsec:defs, Lemma local(b), eq:farbound, Proposition WI for good windows, Theorems A, F, windowmin and IP\*,
    Proposition B, Remark reduction(b),(c)) carry no marker in the form used.
- **Marker inconsistency (Fix 1).** The new first paragraph of Section 23 restates the product characterization ("by Theorems A and 22.4,
  m_{d−1}⊗ν … is reflectionless iff …"), which §1.13 and the sentence after Theorem 22.4 mark as checked by the audit only. It carries no
  †, although it is a passage of another section added in version 15. The v14 precedent in §1.10 marks the analogous step:
  "\onepass\ by Theorem~\ref{thm:A}, so does the second factor …".
- **§1.13 against the record.**
  - Hostile Q: VALID WITH FIXES; no fatal, serious or moderate error; F1–F5 all applied as listed. Its numerics for Lemmas Q.1, Q.2 and
    Q.7 are marked [numerical].
  - Blind Q: level 1, R1–R3 proved. Its files were ROLES.md (role), blind_statements_Q.md (statements), paper v14, and
    constructor_N/blind_reconstruction_N (the fourteenth pass, AUDIT.md l. 506), which it reports not to have opened.
  - The blind's observations (single atoms, ν ≠ 0, 0 vs δ₀) and its black boxes match.
  - Coordinator's verdict, seventeenth pass: VERIFIED; N060 PARTIAL; NEW AS FAR AS WE CAN TELL. This matches "new as far as we can tell".
- **Consistency elsewhere.**
  - §1.10, §1.12, Organization and Section 23 agree with Section 22: "an explicit description … remains open", "our answer to the
    problem of [JNRT] is partial", and N060 is not written.
- **Abstract.**
  - v14 claims: the deleted clause "they show that (H1) holds away from the accumulation hyperplanes" is implied by the retained "every
    reflectionless product measure satisfies the local integrability condition". The other cuts are descriptions of methods. No claim
    is lost.
  - The new sentence is correct; for ν = 0 it holds trivially.

## 3. Formalities

- The title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are identical to v14.
- `pdfinfo` gives Author "Curated by Paata Ivanisvili".
- The acknowledgment subsection contains the single sentence, unchanged, and it occurs once.
- There are no URLs other than doi.org, no e-mail addresses, and no company or model names outside that sentence.

## 4. Build

- Fresh `/tmp/refl_v15_audit2_1797004711/`, four passes of
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, all with exit code 0.
- 0 errors and 0 warnings (the only match is the package name `infwarerr`).
- 0 overfull/underfull boxes, no undefined or multiply defined references, and 0 `??` in `pdftotext`. 148 pages.
- `main.pdf` md5 9e5a97eafdb97207717e6aaae3f87822, byte-identical to the committed PDF.

## 5. Required fixes (each old string occurs exactly once in `main.tex`)

**Fix 1 (marker, Section 23, first paragraph).**
- old: `now hold: by Theorems~\ref{thm:A} and~\ref{thm:varchar}, $m_{d-1}\otimes\nu$`
- new: `now hold: \onepass\ by Theorems~\ref{thm:A} and~\ref{thm:varchar}, $m_{d-1}\otimes\nu$`

**Fix 2 (proof of Corollary 22.7: the window identity is over Ω₁).**
- old: `$\Gamma^\nu_{\Omega_1}(g)=c\int g\dd\nu$ and $\Gamma^{\nu'}_{\Omega_1}(g)=c'\int g\dd\nu$`
- new: `$\Gamma^\nu_{\Omega_1}(g)=c\int_{\Omega_1}g\dd\nu$ and $\Gamma^{\nu'}_{\Omega_1}(g)=c'\int_{\Omega_1}g\dd\nu$`

**Fix 3 (Remark 22.5(b): if g(a) = g(b) = 0, both signs are admissible).**
- old: `If $g(a)\ge0\ge g(b)$, only $\eps\ge0$ is admissible`
- new: `If $g(a)\ge0\ge g(b)$ and $g(a)>g(b)$, only $\eps\ge0$ is admissible`

After applying them, rebuild four times; page 1 is untouched.

Optional (not required, since page 1 is full): in the abstract, "with the same hyperplanes" means "invariant under translations parallel to
the same hyperplane". §1.10 states this precisely.

## Confirmation of revision 1

**PASS.** Revision 1 (commit c450f155): `main.tex` md5 ce0d3c53e5850bbda567d054a64f8dc4, `main.pdf` md5 07da709cf5c6f7fc459b4a1d89f50ae3, 148 pages.
The working tree equals the committed files.

- **Changes.** Applying exactly Fixes 1–3 above, verbatim, to the audited draft (b5db91a2, md5 c90695567c25a9e0cbcb30cdda9c23fc)
  reproduces the revised `main.tex` byte for byte (+46 bytes). Nothing else changed.
  - Each old string now occurs 0 times and each new string once.
  - In the PDF: "now hold: (†) by Theorems A and 22.4"; "Γ_{Ω1}(g) = c∫_{Ω1} g dν and Γ_{Ω1}(g) = c′∫_{Ω1} g dν"; "and g(a) > g(b), only".
- **Build.** Fresh `/tmp/refl_v15r1_audit2_1797005219/`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex`,
  all with exit code 0.
  - 0 errors, 0 warnings (only the package name `infwarerr`), 0 overfull/underfull boxes, no undefined or multiply defined references,
    0 `??`.
  - 148 pages; Author "Curated by Paata Ivanisvili".
  - The rebuilt `main.pdf` md5 07da709cf5c6f7fc459b4a1d89f50ae3 is byte-identical to the committed PDF.
