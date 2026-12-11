# Paper audit 2, version 16 draft (reflectionless-products, N060)

Curated by Paata Ivanisvili

Audited file: `paper/reflectionless-products/v16_draft/main.tex`, md5 9bc0f95b12e9c4f7a1f115ad5dc756d8 (confirmed); draft PDF md5 5044924b54ce3804b28c180ded3dbaa9 (confirmed).
Compared with version 15 FINAL `paper/reflectionless-products/main.tex`, md5 ce0d3c53e5850bbda567d054a64f8dc4. Independent audit: `AUDIT_paper_1_v16.md` was not opened. No git write command was run.

## Verdict: PASS

There are no required fixes. One optional wording improvement is listed at the end.

## 1. Section 23 read as a referee

**Lemma 23.1 (`lem:vague`): correct and complete.**
- The local bound sup_n ν_n(Q) < ∞ holds because a convergent sequence of numbers is bounded.
- Restricted growth of ν: the test functions φ|t|^{-1-β} are continuous with compact support, so ∫_{|t|>T}|t|^{-1-β}dν ≤ ε(T) for T ≥ 1.
- Product vague convergence: the Stone–Weierstrass argument with the cutoff χ⊗χ is correct, and the error is at most the uniform error times sup_n ν_n([-M-1,M+1])².
- Correction c_n → 0: this uses ∫h dν > 0. Then g_n = g − c_n h has ν_n-mean zero, and supp g_n ⊂ supp g ∪ supp h, so the same ψ works for g_n.
- F_f is continuous with compact support (it is bounded by C|t−τ|^{1−β} and vanishes on the diagonal). Φ_f vanishes near every diagonal point: if dist(t₀, supp f) < η then ψ = 1 near t₀, and otherwise f = 0 near t₀.
- The splitting of ℓ_λ is valid (ψ = 0 where χ_T < 1, since T > M).
- Far part: |τ| ≤ A ≤ |t|/2 together with the mean-value bound gives |k(t−τ) − k(t)| ≤ β2^{1+β}A|t|^{-1-β}. With mean zero this gives C₀ as stated, and the far part is at most C₀ε(T−1) for both ν_n and ν (for ν this needs T − 1 ≥ 1, which holds since T is taken large at the end).
- The limit n → ∞ uses product vague convergence of F_g + Φ_g, which is supported in [−2T,2T]², and c_n → 0. The conclusion |ℓ_ν(g)| ≤ 2C₀ε(T−1) → 0 follows.

**Theorem 23.2 (`thm:regvar`): correct and complete.**
- κ ≥ 0 follows from monotonicity of N.
- Potter-type bounds (eq. 23.3): checked in both cases κ − ε ≥ 0 and κ − ε < 0. The lower constant 2^{-|κ−ε|} covers both; the upper bound uses κ + ε > 0.
- κ > 1 + β is excluded because R^{-1-β}N(R) → 0 by restricted growth, combined with the lower Potter bound.
- κ = 0: Potter with ε = β/2 gives N = O(R^{β/2}), and Theorem K then gives a single atom. The converse (a single atom has index 0) is clear.
- 0 < κ < 1 + β: distribution functions converge to the continuous limit x_+^κ (the atom at 0 is controlled), so ν_R → κt_+^{κ−1}dt vaguely.
- The Tonelli identity ∫_{(x,∞)}s^{-1-β}dν = (1+β)∫_x^∞u^{-2-β}ν((x,u])du and the rescaling u = Rv are correct.
- With ε = (1+β−κ)/2 the uniform tail bound 2^{κ+ε}(1+β)T^{κ+ε−1−β}/(1+β−κ−ε) is correct. Discarding the finitely many terms with R_n < R_ε does not affect the hypothesis of Lemma 23.1.
- Theorem I(iii) applies since −1 < κ − 1 < β.
- The paragraph after the theorem is correct, including these two examples:
  - R^{1+β}(log R)^{-2} has index 1 + β and restricted growth, since ∫dR/(R log²R) < ∞.
  - ν_{λ,κ} is not regularly varying, since N(R)R^{-κ} is log-periodic, nonconstant and bounded below by Lemma selfsim(a).

**Theorem 23.4 (`thm:powergrowth`): correct and complete.**
- Reduction: the translate is supported in [1,∞) with comparable bounds. ν is not a single atom (N → ∞), so Corollary H1all and Lemma pointwise apply.
- Step 1:
  - For τ > 2t, k(t−τ) + τ^{-β} = τ^{-β} − (τ−t)^{-β}, and its absolute value is at most β2^{1+β}tτ^{-1-β}.
  - V = W_ν + ν({1}) because supp ν ⊂ [1,∞).
- Step 2:
  - Change of variables: e^{-βy}[1 + k(e^{x−y} − 1)]e^{κy} = e^{αy}(⋯), giving V(e^x) = e^{αx}∫𝒢(x−y)dρ(y).
  - B < ∞, and the lower density ρ((x,x+l]) ≥ c − Ce^{-κl} ≥ c/2 holds (it uses κ > 0).
  - Fubini is justified by (H1) for τ ≤ 2e^L and by the far bound for τ > 2e^L.
- Step 3: symmetrization gives 𝒢_e. The bounds on I_L for α > 0 and α = 0 are correct.
- Step 4:
  - 𝒢(u) = O(e^{(1−α)u}) for u ≤ −1 and O(|u|^{-β}) on [−1,0).
  - The double sum over blocks converges because α < 1.
  - The straddle average satisfies ∫_M^{2M}N_L dL ≤ B²(M+2), which is better than the stated 2B²(M+2). So a good L with N_L ≤ 6B² exists in every [M,2M], M ≥ 1.
- Step 5:
  - 𝒢̂_e = Re 𝓑(κ+iξ) > 0 by Lemma symbol (b) at ξ = 0 and (d) for ξ ≠ 0. Lemma kernelG needs κ > β, which holds in this case.
  - Monotone convergence under Gaussian summability is correct: 𝒢_e is bounded and continuous, and 𝒢̂_e ≥ 0.
  - The Fejér kernel equals (2π)^{-1}(sin(u/2)/(u/2))². Its value at |u| = 1 is 0.919395/(2π) = 0.14633 ≥ 0.146, and this is its minimum on [−1,1].
  - Cauchy–Schwarz over at most L + 1 blocks gives Main_L ≥ 0.07m₀c₂²L (using L ≥ 1), while Main_L is bounded for good L. Contradiction.
- Step 5′:
  - The closed forms of 𝒢_e and of sinh(σu)/(2sinh(u/2))^β were rederived.
  - |𝒢_e − ½| ≤ C₆e^{-β|u|} holds because the correction is −e^{-βu}/2 + O(e^{-u}) and the function is bounded near 0.
  - This gives ½c₂²L² − C₇B²(L+1) ≤ |c₁|B(L+1) + C₅. Contradiction.
- Consequence: Theorem K covers 0 < κ < β and κ = 0. The case κ < 0 is impossible for nondecreasing positive N but is left implicit (optional fix O1).
- The paragraph after the theorem (it contains the case β ≤ κ < 1 + β/2 of Theorem S, and the method breaks down at 𝓑(1+β/2) = 0 and where 𝓑 < 0) is correct.

**Remark 23.7.**
- (a), marked †: correct, and its scope matches the record (constructor and hostile audit only). Without the lower bound, the good-L bound gives Σ_jρ([j,j+1))² < ∞. Young's inequality (ℓ² ∗ ℓ¹) applied to N(e^x)e^{-κx} = ∫_{[0,x]}e^{-κ(x−y)}dρ(y) gives the stated integral. Monotonicity then gives o(R^κ).
- (b): for the Conjecture (o(R^{1+β/2})) the case list is exhaustive: regularly varying growth with index exactly 1 + β/2 and l → 0; growth comparable to a power, which is settled; and irregular growth.

## 2. Consistency with the record

- **Verdict "eighteenth pass" and its correction.** R.0, R.1 and R.4 are verified by two passes, and the paper puts no marker on Lemma 23.1 or Theorems 23.2 and 23.4. R.3 is single-pass and is marked † (Remark 23.7(a)).
- **No stronger form of R.1.** Following the 16:55 correction, the paper claims no stronger single-pass form of R.1. The exclusion of index 1 + β is never claimed: see "which we cannot exclude" in §1, "does not decide" after Theorem 23.2, Remark 23.7(b), "also open" in §24, and "does not exclude κ = 1+β" in §1.13.
- **Hostile audit R** (`audit_hostile_R.md`, md5 5b9ed2cd…): "No fatal, serious or moderate issue". The fixes in §1.13 (Potter bounds with hypotheses, application along sequences, ρ on (0,∞), the κ = β justifications) match the record.
- **Blind reconstruction R.** Its file list (ROLES.md, blind_statements_R.md, paper v15 main.tex) matches §1.13: "the paper of the fifteenth version, the statements and the description of its role". The record gives level 1, R1–R3 proved including κ = β, and the conclusion κ ∈ {0, 1+σ, 1+β}; the paper states the same.
- **Open problems.** N060 stays partial. Irregular growth is stated as open in §1, Scope, Remark 23.7(b) and §24. The critical index with l → 0 is also stated as open.
- **Diff against v15.** The changed hunks are 606a, 639c, 642c, 670c, 673c (Markers: Sections gaps–growth, versions 4 to 16), 4443a (the new Section 23), 4446c and 4527c (§24). Nothing else changed, and the section numbers before Section 23 are unchanged.

## 3. Formalities

- Lines 1–75 (preamble, title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, pdfauthor, abstract) are byte-identical to v15. `pdfinfo` reports Author "Curated by Paata Ivanisvili".
- The acknowledgment sentence occurs exactly once and is unchanged. The bibliography is identical to v15.
- Every URL is a `https://doi.org/` link (0 others). There are no e-mail addresses and no company names in the new text.

## 4. Build

Four passes in the fresh directory `/tmp/refl_v16_audit2_1797008065/` with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error`:
- All four passes exited with code 0.
- The log has 0 `!` errors, and its only "warning" is the package name `infwarerr`.
- 0 overfull/underfull boxes, no undefined or multiply defined references, and 0 `??` in `pdftotext`.
- 152 pages, and the PDF md5 is **5044924b54ce3804b28c180ded3dbaa9**, identical to `v16_draft/main.pdf`.

## Required fixes

None.

## Optional fix (wording; old string occurs exactly once)

O1 (Theorem 23.4, consequence; the case κ < 0):
- old: `which excludes $0<\kappa<\beta$ and gives a single atom for $\kappa=0$.`
- new: `which excludes $0<\kappa<\beta$ and gives a single atom for $\kappa=0$; $\kappa<0$ is impossible, since $N$ is nondecreasing and positive for large $R$.`

## Confirmation of revision 1

**PASS.** Revision 1 is `v16_draft/main.tex` md5 b28c06d7b543bbd1530a3aa6708d6e8d and `v16_draft/main.pdf` md5 de870f3230111de75dc49802f366db34 (both confirmed). The other auditor's report was not opened, and no git write command was run.

**Changes.** A diff against the audited draft (md5 9bc0f95b…) shows exactly two changed lines, 672 and 4489. Nothing else changed, and optional fix O1 was not adopted, which is fine.

1. Line 4489, after Theorem 23.2. The new sentence is verbatim: "The index $1+\frac\beta2$ is also attained by the translate by $1$ of the $k$-reflectionless measure of Theorem~\ref{thm:J} and, by Theorem~\ref{thm:X}(v), by the measures of Theorem~\ref{thm:X}." It is correct:
   - Theorem J's measure lives on $[-1,\infty)$. Its translate by $1$ is $k$-reflectionless (Remark `rem:dilation`) and supported in $[0,\infty)$, and its $N(R)\sim c_\beta\frac{2-\beta}{2\beta}R^{1+\beta/2}/(1+\frac\beta2)$ is regularly varying with index $1+\frac\beta2$.
   - Theorem X(v) gives $N(R)=\frac{b}{1+\beta/2}R^{1+\beta/2}+O(R^{\beta/2})$. Here $b>0$, since otherwise Theorem K would make $\nu$ a single atom. So $N$ is regularly varying with index $1+\frac\beta2$.
2. Line 672, §1.13. The new text is verbatim: "… and Lemma~\ref{lem:vague} is applied along sequences. Its other fixes, on the normalization of $\rho$ and on two justifications in the write-up's proof of the case $\kappa=\beta$, concern parts of the write-up that are not reproduced here." It is accurate:
   - The paper's $\rho$ is the one of the blind's proof and lives on $[0,\infty)$.
   - The paper's case $\kappa=\beta$ is the blind's Step 5′, not the write-up's proof.

**Build.** Four passes in the fresh directory `/tmp/refl_v16_audit2_rev1_1797008542/` with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error`:
- All passes exited with code 0, with 0 errors. The log's only "warning" is the package name `infwarerr`.
- 0 overfull/underfull boxes, no undefined references, and 0 `??` in `pdftotext`.
- 152 pages, and `pdfinfo` reports Author "Curated by Paata Ivanisvili".
- Every URL is a doi.org link, and the acknowledgment occurs once.
- The PDF md5 is **de870f3230111de75dc49802f366db34**, identical to `v16_draft/main.pdf`.
