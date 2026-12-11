# Paper audit 2, version 17 draft — reflectionless-products (N060)

Curated by Paata Ivanisvili

Audited: `paper/reflectionless-products/v17_draft/main.tex` (md5 59549777220570dfa8596817a09eb71b, verified), against version 16 FINAL
`paper/reflectionless-products/main.tex` (md5 b28c06d7b543bbd1530a3aa6708d6e8d, verified unchanged). `AUDIT_paper_1_v17.md` not opened.

## Verdict: PASS WITH FIXES (two wording fixes, no mathematical change)

## 1. The new theorem (thm:halfgrowth, lem:logeq), read as a referee
- **Statement.** ν ≠ 0 is in the hypotheses (line 4551), so the blind's correction is applied. (i) reduces to (ii) correctly: o ⇒ O, and the lower bound in (ii) contradicts o. The closing dichotomy follows: either limsup N/R^{1+β/2} < ∞, and then (ii) applies, or it is ∞.
- **Reduction.** For the translate ν(·−1), the distribution function is N(R−1) ≤ N(R), so the upper bound carries over and the lower bound transfers back. Enlarging C is legitimate because N is finite on bounded sets. Theorem K (hypotheses ν ≠ 0, supp ⊂ [0,∞), checked) gives Φ = ∞ and an unbounded support.
- **lem:logeq.** In Steps 1–2 of thm:powergrowth, eq:logeq and the integrability bound use (H1) (Cor. H1all), Lemma pointwise and the tail ∫τ^{-1-β}dν < ∞. They use κ only through t^{-α-κ} ≤ 1. Correct for κ = 1+β/2. Minor wording point: Step 2 also defines B and c₂, which do use the bounds for N (Fix 1).
- **Step 1.** b_m ≤ Ce^κ is correct. The signs of 𝒢 are correct: 𝒢(u) > e^{-αu} for u > 0, and 𝒢 < 0 for u < 0. The bounds |𝒢| ≤ C₃e^{σu} (u ≤ −1) and |𝒢| ≤ C₃|u|^{-β} (−1 ≤ u < 0) hold because 1−α = σ.
- **Step 2.** κ = 1+β/2 lies in (β, 1+β), so lem:kernelG applies. Ĝ_e(ξ) = Re 𝓑(κ+iξ), which is 0 at ξ = 0 by lem:symbol(b) and > 0 for ξ ≠ 0 by lem:symbol(d). Since Ĝ_e ≥ 0, the Gaussian-regularization argument with monotone convergence gives Ĝ_e ∈ L¹. Pointwise Fourier inversion and Fubini for finite μ then give energy ≥ 0. Correct.
- **Step 3 (eq:leftcut).** The splitting is absolutely convergent by lem:logeq with L = T. Main_W ≥ 0. X_L ≥ Φ(T₁)J_W because x − y > 0 on W × [0,T₁). X_R ≤ 0. The inequality follows. Correct.
- **Step 4 (eq:outer).** The double-sum bound C₃e^σS₋S₊ is correct: for y − x ≥ 1, y − x ≥ q − p − 1, and the indices are i = n − p, j = q − n. The localisation x ∈ (n−1, n+1], y ∈ (n, n+2) holds, and ∫_n^{n+1}Y_T dT ≤ ε_n uses (y−x)^{1−β} ≤ 1. T_n exists, including when ε_n = 0 or Y = ∞. Since T_n ≥ n > T₁, the window is nonempty.
- **Step 5.** With T₁ = s − ½, j₀ > 0 because s is interior to [T₁, T₁+1], and Φ(T₁) ≥ Φ(T₀) by monotonicity. The bounds S_± ≤ (m_n + Be^{-σJ})/(1−e^{-σ}) and ε_n ≤ 4m_n² (J ≥ 1, n ≥ J) hold. With the choices of J and η, each term is < j₀/2, which gives the contradiction. The final count n = ⌊log R⌋ − J − 1 gives N(R) > ηe^{-κ(2J+2)}R^κ. Correct. Implicitly T₀ ≥ 0, which Step 3 needs for T₁ ≥ 0 (Fix 2, optional).
- **Scope paragraph.** Checked:
  - Proposition G: Φ = ∫t^{-1-β/2}dt < ∞.
  - Theorem L: growth R^{κ'} with κ' > 1+β/2 gives b_m → ∞.
  - Theorem J: only C = (2−β)/(2β) is admitted, the atom is at −1, so the translate by 1 lies in [0,∞) with growth R^{1+β/2}.
  - For κ > 1+β/2, 𝓑(κ) < 0 by lem:symbol(b), so the need for an upper bound is stated correctly.
- **rem:blindS (†)** matches `blind_reconstruction_S.md` (translates, c₁(a) → −∞, window identity without a left cut, ν ≠ 0).

## 2. Record, markers, §1.13, open problems
- **§1.13 "Results added in version 17"** matches `AUDIT.md`:
  - Hostile S: valid with fixes, presentational; Φ → ∞; the six-digit quadrature is tagged \numerical; consistency with t₊^σ, Theorem L and Proposition G.
  - Blind S: level 1, R1 and R2 proved with ν ≠ 0, own route.
  - The blind's black boxes (definitions §1.2, rem:dilation, thm:K, cor:H1all, lem:pointwise, lem:kernelG, lem:symbol(b),(d)) and "constructor_R / blind_reconstruction_R not needed and not opened" match the file's lines 4–10.
  - The audit asked for κ ∈ [β, 1+β); the paper's lemma only needs κ ≤ 1+β/2, which is sufficient.
- **Markers.** thm:halfgrowth and lem:logeq are unmarked; both checks support this. rem:blindS carries †. The Markers sentence reads "versions 4 to 17". The subsection intro cites only unmarked results. "Nineteen passes" and "tenth to nineteenth" are correct.
- **Open problems.** prob:growth is marked "answered"; conj:growth reads "[Proved; Theorem thm:halfgrowth]".
  - Still open: the stronger question when limsup = ∞, the index 1+β, which measures have growth ≍ R^{1+β/2}, and an explicit description.
  - This is consistent with the coordinator's verdict (N060 stays PARTIAL). The Scope, results and Organization sentences are consistent.
  - No overclaim found.
- **Formalities unchanged.** Abstract, bibliography and title are identical to v16 (diff). The author line and pdfauthor are "Curated by Paata Ivanisvili". The acknowledgment sentence occurs once. Page 1 text is identical to v16.

## 3. Build
- Fresh `/tmp/a2v17.kE5z`, four passes of pdflatex with SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1; all exits 0.
- 0 errors, 0 warnings (the only "warning" match is the `infwarerr` package banner), 0 overfull/underfull boxes, no undefined references, 0 "??" in the text, 154 pages.
- **PDF md5 03c5539de176d02e9e79b1ab04f5ac99 = v17_draft/main.pdf.**

## Fixes (each old string occurs exactly once)
1. old: `These steps use neither the bounds for $N$ nor $\kappa<1+\frac\beta2$;`
   new: `The parts of these steps that give \eqref{eq:logeq} and the integrability bound use neither the bounds for $N$ nor $\kappa<1+\frac\beta2$;`
2. (optional) old: `there are $T_0$ with $\Phi(T_0)\ge c_1+1$`
   new: `there are $T_0\ge0$ with $\Phi(T_0)\ge c_1+1$`

## Confirmation of revision 1

**PASS.** Revision 1 is commit fdbcaf5e. `v17_draft/main.tex` md5 is 03aa8ebaa3a769bb9db14455abbf6b3e (verified).

- **The change.** I compared the revision with the original draft I audited (md5 59549777220570dfa8596817a09eb71b, copy kept in /tmp). Exactly one line changes, line 4547 in the proof of lem:logeq. It is Fix 1, applied verbatim. Nothing else changes. Optional Fix 2 was not adopted, which is acceptable: T₀ ≥ 0 is implicit, because Φ(T) is defined only for T ≥ 0. The new sentence reads correctly with the following "So they apply for $\kappa=1+\frac\beta2$ as well."
- **Build.**
  - Fresh `/tmp/a2v17r1.xHg6`, four passes of pdflatex with SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1; all exits 0.
  - 0 errors, 0 warnings (apart from the `infwarerr` package banner), 0 overfull/underfull boxes, no undefined or multiply defined references, 0 "??" in the text.
  - 154 pages, and the text of page 1 is identical to version 16.
  - **PDF md5 06380be5df0abb01736959f91e5a217c = v17_draft/main.pdf.**
