# Paper audit 1, version 16 draft — reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: paper auditor 1. Audited: `v16_draft/main.tex` (md5 9bc0f95b12e9c4f7a1f115ad5dc756d8) against v15 FINAL `main.tex`
(md5 ce0d3c53e5850bbda567d054a64f8dc4), both md5s confirmed. Record used: `constructor_R.md` (49e90af7…), `audit_hostile_R.md` (5b9ed2cd…),
`blind_reconstruction_R.md` (5e7a39fa…), `blind_statements_R.md`, the coordinator's verdict on the eighteenth pass and the correction after it
(end of `targets/reflectionless-products/AUDIT.md`). `AUDIT_paper_2_v16.md` was not opened. No git write command was run.

## Verdict: PASS WITH FIXES

There are two required fixes. Both are wording fixes, and neither changes a statement or a proof. No mathematical error was found.

## Diff scope
The `diff` has 8 hunks: line 606a (new results paragraph in §1); line 639 (Scope: the sixteenth-version sentence and the growth parenthetical);
line 642 ("eighteen passes", "tenth to eighteenth"); line 670 → 672–674 (new paragraph "Results added in version 16"; Markers now cover
Sections gaps–growth and versions 4 to 16); line 673 (Organization sentence); line 4443a (new Section 23 `sec:growth`, lines 4448–4538); line 4446
(sentence added to the Section 24 introduction); line 4527 (the paragraph after Conjecture `conj:growth`). Nothing else changed: the preamble, title,
`\author`, `pdfauthor`, abstract, bibliography and Acknowledgments are byte-identical to v15.

## Section 23, checked line by line
- **Lemma 23.1 (`lem:vague`).** The local bound comes from a test function χ ≥ 1_Q. The tail of ν (≤ ε(T)) is obtained as the supremum over
  continuous φ ≤ 1_{T<|t|<M}, so ν has restricted growth. Product vague convergence uses Stone–Weierstrass on [−M−1,M+1]² with the cutoff χ⊗χ; the
  error is at most the uniform error times sup_n ν_n([−M−1,M+1])². The mean-zero correction g_n = g − c_n h has c_n → 0. F_f is continuous and
  vanishes on the diagonal (|F_f| ≤ C|t−τ|^{1−β}, k(0) = 0). Φ_f vanishes near the diagonal because ψ = 1 on the 2η-neighbourhood. Since
  T ≥ max(2A,M)+1, the mean value bound |k(t−τ) − k(t)| ≤ β2^{1+β}A|t|^{−1−β} holds for |t| ≥ T, and ψ = 0 in the far part. C_0 does not depend
  on T, so |ℓ_ν(g)| ≤ 2C_0 ε(T−1) → 0. Correct. Hostile fixes F1–F3 are applied: the tail is estimated only beyond twice the support, the near
  part goes through product convergence of the continuous Φ_f, and sup_n ν_n(Q) < ∞ is stated.
- **Theorem 23.2 (`thm:regvar`).** Eq. (23.3) follows from the doubling bounds and the monotonicity of N, as rechecked:
  - upper bound: N(y) ≤ N(2^{m+1}x) ≤ 2^{κ+ε}(y/x)^{κ+ε}N(x);
  - lower bound: the factor 2^{−|κ−ε|} covers both signs of κ − ε.

  Restricted growth gives R^{−1−β}N(R) → 0, which together with the lower Potter bound gives κ ≤ 1+β. A single atom gives κ = 0. Conversely,
  κ = 0 gives N = O(R^{β/2}), and Theorem K (a < β) gives a single atom. The vague limit κt_+^{κ−1}dt is determined by the distribution
  functions, and the atom at 0 vanishes in the limit. The Tonelli tail identity, the substitution u = Rv and the bound
  2^{κ+ε}(1+β)T^{κ+ε−1−β}/(1+β−κ−ε), uniform in R ≥ R_ε, are all correct. Theorem I(iii) applies because γ = κ − 1 ∈ (−1, β).

  The statement matches the two-pass record exactly: single atom, or κ = 1+β/2, or κ = 1+β. The index 1+β is **not** excluded, and no
  "κ = 1+σ only" claim appears anywhere; this is consistent with the coordinator's correction. In the remark after the theorem,
  N = R^{1+β}(log R)^{−2} is compatible with restricted growth, and t_+^β dt fails restricted growth by I(i). The measures ν_{λ,κ} are purely
  atomic, so N R^{−κ} is log-periodic and nonconstant, and therefore not regularly varying. These points are correct and agree with the hostile
  audit, §3.
- **Theorem 23.4 (`thm:powergrowth`).** These parts are correct:
  - the translation to [1,∞);
  - V = W_ν + ν({1}) (checked against eq. `eq:field`, whose cutoff is 1_{|τ|>1});
  - the logarithmic change of variables and eq. (23.5);
  - B < ∞, and the block lower bound starting at log R_0 (fix F8 in substance);
  - Fubini through the factor t^{−α−κ} ≤ 1, (H1) and the far bound;
  - I_L = Main_L + E_L, with the bounds on I_L for α > 0 and α = 0;
  - Step 4: exponential decay for u ≤ −1 with α < 1, and the averaging over the cut point (∫_M^{2M} N_L dL ≤ 2B²(M+2) is conservative; the
    sharp bound is B²(M+2)), which gives a good L with N_L ≤ 6B²;
  - Step 5: Lemma kernelG (β < κ < 1+β), Re 𝔅 > 0 by Lemma symbol(d), Ĝ_e ∈ L¹ via Gaussian summability and monotone convergence, Fejér
    φ = (2π)^{−1}(sin(u/2)/(u/2))², φ(1) = 0.14633 ≥ 0.146, Cauchy–Schwarz over at most L+1 blocks, and L²/(L+1) ≥ L/2;
  - Step 5′ (κ = β): the sinh identities, G_e(0) = 1, |G_e − ½| ≤ C_6e^{−β|u|}, and the quadratic lower bound against the linear upper bound.

  The consequence follows from Theorem K. The case κ < 0 is impossible because N is nondecreasing and eventually positive; the paper does not
  say this, which is harmless. The case κ = β has two passes: the hostile audit re-derived the write-up's κ-uniform route, and the blind proved
  it by the route used here. The remark after the theorem is accurate: Theorem S is a half-line statement, Lemma selfsim(a) gives the two-sided
  bounds, and by Lemma symbol(b) 𝔅(1+β/2) = 0 and 𝔅 < 0 on (1+β/2, 1+β).
- **Remark 23.7.** Part (a) is R.3, which only the constructor and the hostile audit checked, and it is correctly marked †. Its derivation
  from Steps 1–4 and (23.6) without the lower bound, followed by Young's inequality, is correct. Part (b) is a scope statement with no claim. It
  is consistent with `conj:growth`, the o(R^{1+β/2}) form: in the regularly varying critical case, N = o(R^{1+β/2}) holds exactly when l → 0.
- R.2 (left end) is not reproduced; the hostile audit spot-checked it only (`audit_hostile_R.md` §7). R.5 is not reproduced either.
  "New as far as we can tell" matches the verdict.

## §1, §1.13, Section 24, markers
- The new §1 paragraph, the Scope sentence and parenthetical, the Organization sentence, the Section 24 introduction and the paragraph after
  `conj:growth` all state Theorems 23.2 and 23.4 with the correct ranges. They say that index 1+β is undecided, and they keep the open cases
  open: the critical index with l → 0, irregular growth, and whether index 1+β occurs. I found no overclaim. "Comparable to a power" is correct
  with Theorem K. The † on Remark 23.7(a) is repeated in Section 24.
- The §1.13 paragraph "Results added in version 16" matches the record:
  - hostile audit: no fatal, serious or moderate error, all fixes cosmetic, no †/numerical v15 result used, and programs for 𝔅, the transform
    convention and the Fejér constant (†numerical);
  - blind reconstruction: level 1 with an isolated set of files (`blind_reconstruction_R.md` lines 5–25), the three statements as in
    `blind_statements_R.md`, all proved including κ = β, the form κ ∈ {0, 1+σ, 1+β} without excluding 1+β, and the same black boxes as its
    list (lines 13–23);
  - the conclusion: R.0, R.1 and R.4 have two passes, and R.3 has one.

  Fix 2 below concerns one clause.
- Markers: "Sections gaps–growth" and "versions 4 to 16" are correct. Section 23 carries no unwarranted marker, and the only † is on
  Remark 23.7(a). Section numbers before Section 23 are unchanged, and the open problems are now Section 24.

## Formalities and build
- Title unchanged. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` unchanged. `pdfinfo` Author: "Curated by Paata Ivanisvili".
- The Acknowledgments sentence "This work was done with Grok Bot and Cursor agents." occurs once (line 4700) and is unchanged. No other
  mention of such names.
- No URL other than doi.org (30 doi.org lines; no `\url` or `\href` elsewhere). No e-mail address.
- Build: fresh `/tmp/audit1_v16_1797008065`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode
  -halt-on-error`, all with exit code 0.
  - Log: 0 errors (`^!`); 0 warnings (the only match is the package name `infwarerr`); 0 overfull or underfull boxes; no undefined or
    multiply defined references.
  - `pdftotext` contains no `??`.
  - 152 pages. md5 of main.pdf is **5044924b54ce3804b28c180ded3dbaa9**, identical to `v16_draft/main.pdf`.

## Required fixes (in `v16_draft/main.tex`; each old string occurs exactly once)

**Fix 1 (remark after Theorem 23.2).** Theorem J's measure is supported in [−1,∞), while N and Theorem 23.2 are defined for supp ν ⊂ [0,∞).
The hostile audit (§3) says "the translated measure of thm:J".

OLD:
```
The index $1+\frac\beta2$ is also attained by the measures of Theorems~\ref{thm:J} and~\ref{thm:X}.
```
NEW:
```
The index $1+\frac\beta2$ is also attained by the translate by $1$ of the $k$-reflectionless measure of Theorem~\ref{thm:J} and, by Theorem~\ref{thm:X}(v), by the measures of Theorem~\ref{thm:X}.
```

**Fix 2 (§1.13, "Results added in version 16").** Hostile fixes F6 (ρ on (0,∞)) and F7–F8 (κ = β) concern the write-up's normalization and its
κ = β proof, which the paper does not reproduce. The current text lists them under "Its fixes are applied" and says the κ = β justifications
"are corrected", which records them as applied when they are moot.

OLD:
```
and Lemma~\ref{lem:vague} is applied along sequences; $\rho$ lives on $(0,\infty)$ in the write-up's normalization; and two justifications in the write-up's proof of the case $\kappa=\beta$, which is not reproduced here, are corrected.
```
NEW:
```
and Lemma~\ref{lem:vague} is applied along sequences. Its other fixes, on the normalization of $\rho$ and on two justifications in the write-up's proof of the case $\kappa=\beta$, concern parts of the write-up that are not reproduced here.
```

## Optional (not required)
- After Theorem 23.2: "whose exponents lie in $(1+\frac\beta2,1+\beta)$" could cite Theorem~\ref{thm:Q}, as Section 24 does.
- In the proof of Theorem 23.4, the consequence could add that κ < 0 is impossible because N is nondecreasing and eventually positive.

Neither fix changes the page count significantly; after applying them, rebuild with the four-pass procedure and record the new PDF md5.

## Confirmation of revision 1

**PASS.** Checked revision 1 (commit d5da3328) of `v16_draft/main.tex`.

- **Source.** md5 is b28c06d7b543bbd1530a3aa6708d6e8d, as stated. Compared with the audited draft (9bc0f95b…), `diff` shows two changed lines,
  672 (§1.13) and 4489 (the remark after Theorem 23.2), and nothing else. I applied Fix 1 and Fix 2 above verbatim to the audited draft, and the
  result is byte-identical to the new file (same md5 b28c06d7…). Each new string occurs once, and neither old string remains.
- **Build.** Fresh `/tmp/audit1_v16_rev1_1797008543`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 pdflatex
  -interaction=nonstopmode -halt-on-error main.tex`, all with exit code 0.
  - Log: 0 errors; 0 warnings (the only match is the package name `infwarerr`); 0 overfull or underfull boxes; no undefined or multiply defined
    references.
  - `pdftotext` contains no `??`.
  - 152 pages; `pdfinfo` Author is "Curated by Paata Ivanisvili".
  - md5 of main.pdf is **de870f3230111de75dc49802f366db34**, identical to `v16_draft/main.pdf`.
- **Formalities.** The Acknowledgments sentence occurs once. All 30 links are doi.org; there is no other URL.
