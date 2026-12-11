# Paper audit 1, version 10: `paper/reflectionless-products/` (N060)

Audited: version 10, commit bc1f9bbf, `main.tex` md5 49c5e905f8ab0be936400ea15d3c1428, `main.pdf` md5 bbb52d39d1e56129b34311b9dc88a8db, 114 pages. Compared with version 9 (FINAL, commit 96affaad) through `git diff 96affaad bc1f9bbf -- paper/reflectionless-products/main.tex`, and with the record of the twelfth pass: `targets/reflectionless-products/constructor_L.md`, `audit_hostile_L.md` (fixes 1 to 5), `blind_reconstruction_L.md`, `blind_statements_L.md`, and the twelfth-pass verdict at the end of `targets/reflectionless-products/AUDIT.md` together with the correction appended after it.

## Verdict: PASS WITH FIXES

The mathematics of Section 17 is complete and correct. I found no gap in any proof, and the main theorem, that (NS) fails under (H1), follows from Corollary 17.17 and Theorem 16.12(a) exactly as written. The build reproduces the committed PDF byte for byte, and two stored scripts reproduce their stored outputs byte for byte. The fixes concern two things:

1. **Markers.** The coordinator's correction says the comparison principle (L.1), the pinned barriers (L.1a) and the two-row lemma (L.H2) were checked, as statements, by the adversarial audit only. In version 10 they carry no marker, §1.13 lists them among the statements confirmed by both checks, and §1.10 and the paragraph after Corollary 17.4 say the same thing implicitly. Fixes F1 to F6 correct this.
2. **Abstract.** The gap law in the abstract is stated without the period normalization, which makes it false for periods smaller than 1. Fix F7 corrects this.

## Required fixes

Each old string below occurs exactly once in `main.tex`. I checked this with Python `str.count` in `code_audit1_v10/check_fixes.py`. All seven fixes applied together give a file that builds in four passes with 0 errors, 0 warnings, no overfull or underfull boxes, no undefined references and no "??", still at 114 pages; the daggers render as "(†)" at the start of Lemma 17.2, Corollary 17.3 and Lemma 17.11.

**F1. Lemma 17.2 (comparison principle) needs †.** It is L.1, single pass by the correction.

Old:
```
Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence.
```
New:
```
\onepass\ Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence.
```

**F2. Corollary 17.3 (pinned barriers) needs †.** It is L.1a, single pass by the correction.

Old:
```
Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$.
```
New:
```
\onepass\ Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$.
```

**F3. Lemma 17.11 (two rows) needs †.** It is L.H2, single pass by the correction.

Old:
```
Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$
```
New:
```
\onepass\ Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$
```

**F4. §1.13: the two-pass list wrongly includes L.1, L.1a and L.H2.** The new sentences also explain why Corollary 17.4, Lemma 17.8, Theorem 17.12 and the results after them carry no marker, even though the proofs given in the paper use the three marked tools. Without this explanation, the rule "Statements that rest on marked statements carry the same qualification" would appear to require a marker on them.

Old:
```
So Lemma~\ref{lem:equilibria}, the comparison principle with Corollaries~\ref{cor:barrier} and~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging}, \ref{lem:logconvex} and~\ref{lem:tworows}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks.
```
New:
```
So Lemma~\ref{lem:equilibria}, Corollary~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging} and~\ref{lem:logconvex}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks. The comparison principle, Corollary~\ref{cor:barrier} and Lemma~\ref{lem:tworows} were checked in full by the audit only. They are used in the proofs given here of Corollary~\ref{cor:uniqueness}, Lemma~\ref{lem:merging} and Theorem~\ref{thm:HM}, and through these in the proofs of the later results; the reconstruction proved all the results listed above by routes that avoid them, so these results carry no marker.
```
The record supports both claims. The reconstruction proved existence and uniqueness by convexity, Lemma 17.8 from Theorem 17.14 and the balance of forces at the neighbour, and Theorem 17.12 by the four-point inequality. Its Theorems 17.14 and 17.16 rest on these proofs, and it used none of L.1, L.1a and L.H2.

**F5. Paragraph after Corollary 17.4.** The proof given in the paper uses the comparison principle and was checked by the audit only. The reconstruction proved the statements by convexity. So both checks confirmed the statements, not one proof.

Old:
```
and by dilation for every $P$, with a proof confirmed by both checks of the twelfth pass; the blind reconstruction proved them by convexity, as in the proof of Theorem~\ref{thm:discreteunique}.
```
New:
```
and by dilation for every $P$; both checks of the twelfth pass confirmed these statements, the audit with the proof above and the blind reconstruction by convexity, as in the proof of Theorem~\ref{thm:discreteunique}.
```

**F6. §1.10: the comparison principle needs † where the introduction states it as a result.** The introduction marks single-pass results sentence by sentence.

Old:
```
exist and are unique up to translation, and a comparison principle holds (Lemmas~\ref{lem:equilibria} and~\ref{lem:comparison} and Corollary~\ref{cor:uniqueness}).
```
New:
```
exist and are unique up to translation (Lemma~\ref{lem:equilibria} and Corollary~\ref{cor:uniqueness}). \onepass\ A comparison principle holds (Lemma~\ref{lem:comparison}).
```

**F7. Abstract: the gap law is missing the period.** Corollary 17.17 is stated for period 1. For period P, dilation gives a gap of at least κ_β² · P · (c_r + c_{r+1}) / Σc. The abstract does not fix the period, and as written its bound fails for small periods. For example, with two equal weights and period P < 2κ_β², every gap equals P/2, which is less than κ_β² · 2c/2c = κ_β².

Old:
```
each gap is at least $(1-\beta)^{2/\beta}$ times the sum of the weights of its two hyperplanes divided by the total weight per period.
```
New:
```
each gap, divided by the period, is at least $(1-\beta)^{2/\beta}$ times the sum of the weights of its two hyperplanes divided by the total weight per period.
```

## Optional suggestions

Each old string below occurs exactly once (checked in `code_audit1_v10/check_optional.py`).

- **O1. Sharpness of κ_β.** The sharpness is single pass: §1.13 lists it, and the remark after Lemma 17.7 carries †. Two mentions are unmarked.
  - §1.10 has `with the sharp constant $\kappa_\beta$ (Lemma~\ref{lem:riemann})`. One option is `with the constant $\kappa_\beta$ (Lemma~\ref{lem:riemann}; \onepass\ it is sharp)`.
  - The end of §17.7 has `Lemma~\ref{lem:riemann} is elementary, with a sharp constant.` One option is `Lemma~\ref{lem:riemann} is elementary; \onepass\ its constant is sharp.`
  - Alternatively, leave both and rely on the general rule.
- **O2. Remark 17.19.** It has `a linear lower bound $\kappa_\beta\nu(\{a\})$ for both gaps`.
  - This does not follow, even heuristically, from Corollary 17.17 and a limit argument. The limit argument gives κ_β²ν({a})/M⋆, and the constant κ_β comes from Theorem 17.16(ii), which covers only atom–unit gaps and uses normalized weights.
  - §18 phrases it correctly: "by a fixed multiple of its weight". Suggested replacement: `a lower bound by a fixed multiple of $\nu(\{a\})$ for both gaps`.
  - Whether the bound κ_β²ν({a})/M⋆ already follows from Corollary 17.17, the convergence T_n(p) → T(p) and the vague lower semicontinuity on open intervals deserves a look. Writing "not proved here" is in any case not an overclaim.
- **O3. Remark 17.13.** `the strict convexity and the symmetry $\psi(1-z)=\psi(z)$ of $\log\psi$` reads oddly. Suggested: `the strict convexity of $\log\psi$ and the symmetry $\psi(1-z)=\psi(z)$`. I checked the four-point inequality: with the symmetry, the derivative of log ψ(z) − log ψ(d − z) equals (log ψ)′(z) − (log ψ)′(z + 1 − d), which is negative.
- **O4. §1.11.** `a continuity argument in the configuration.` should read `a continuity argument in the configuration and the weights.` The open–closed argument of Theorem 17.12 runs over Ω_n × (0,∞)^n, and its base point uses small weights.
- **O5. Paragraph before Section 17 (line 3220).** `A proof of \eqref{eq:LG} has to quantify this depletion` is contradicted by the next sentence, "Section 17 proves (LG) by another route". Suggested: `A proof of \eqref{eq:LG} along these lines would have to quantify this depletion`.
- **O6. Abstract.** `whether the mass on these hyperplanes can be singular with respect to the Lebesgue measure` asks a narrower question than the open problem in Remark 17.19 and §18 ("can have a nonzero singular part"). Suggested: `whether the mass on these hyperplanes can have a part that is singular with respect to the Lebesgue measure`.
- **O7. Section 17 introduction.** The list of earlier results ("none of these carries a marker") omits Lemma 15.10 (`lem:unique`). That lemma is used, with †, in the paragraph after Theorem 17.18. The paragraph is correctly marked, so no change is needed, but a mention would make the list complete.

## Checks performed

### (a) Section 17 at referee level

I read every statement and proof against `constructor_L.md`, `audit_hostile_L.md` and `blind_reconstruction_L.md`.

- **Lemma 17.1.**
  - (a): from Corollary 3.7 with P = 1, the common field value e is 0 by oddness.
  - (b): uses a minimizer of the interaction energy for equally spaced atoms, Proposition 15.6 (minimizers are reflectionless) and Lemma 15.7 (no merging). These are all unmarked; the ‡ steps in the proofs of Lemmas 15.1 and 15.4 are disclosed in the Section 17 introduction.
- **Lemma 17.2 (comparison).**
  - For s < σ < s + n, ρ_s < ρ_σ < ρ_s + 1, because ρ_s is simple and ρ_{s+n−1} = ρ_{s−1} + 1. Also q_s < q_σ < q_s + 1.
  - So u_σ = ρ_s − ρ_σ and v_σ = q_s − q_σ lie in (−1, 0), with u_σ − v_σ = D_s − D_σ ≥ 0. Monotonicity of Φ₁ on (−1, 0) gives termwise inequalities, strict where D_σ < D_s.
  - The σ ≡ s term vanishes because Φ₁(0) = 0. The index ranges are correct.
- **Corollaries 17.3 and 17.4.** The maximum of D is attained at r ≢ s when it is positive, so D is not constant and the inequality is strict, which contradicts E_ρ(ρ_r) ≥ 0. For uniqueness, 0 ≤ 0 forces D to be constant.
- **Corollary 17.6 (†).**
  - E_ρ = E_{q*}, because the block sits at y_p = q*_a with the same total weight.
  - D decreases strictly on B from Γ to 0. Strict comparison at an exterior extremum is impossible, which gives 0 < D_σ < Γ outside B and both gap inequalities.
- **Lemma 17.7 (Riemann inequality).**
  - The Tonelli identity WF(g) − ∫F = ∫wψ holds with the stated w, and the endpoint integrability holds.
  - ψ_R(t + u) is nondecreasing and ∫w = ((W − g)² − g²)/2 ≥ 0, since g = κW < W/2.
  - I(0) = W^{1−β}[(κ^{−β} − 1)/β − 1/(1 − β)] ≥ 0 if and only if κ ≤ κ_β. I(a) ≥ h(g)I(0) follows from the single sign change of w, and the termwise summation over j is justified.
  - Sharpness (†): the j ≥ 1 terms and the ψ_R terms are O(W²), against a leading term of order W^{1−β}.
  - The reconstruction's route (Jensen for the power part, concavity of F₀) is correctly summarized.
- **Lemma 17.8 (merging).**
  - The barrier position ζ = y_p + ℓ − κ_β pℓ gives ρ ∈ Ω_{n−p+1}.
  - The field identity uses only the exterior equilibrium equations. For x in [x_{b+p}, x_{b+n−1}], which lies in (y_p, y_1 + 1), x − ζ lies in (0, 1).
  - The Riemann sum is valid because every cell lies in [θ, θ + pℓ] ⊂ [0, 1). Lemma 17.7 with W = pℓ and t = θ gives exactly Φ₁(x − ζ), so E_ρ ≥ 0 at the exterior particles.
  - Corollary 17.3, pinned at a (n − p + 1 ≥ 2), gives ρ ≤ q*. Part (ii) follows by reflection (Corollary 17.5, †; the reconstruction proved (ii) by its own route).
  - The reconstruction's route, through Theorem 17.14 and the equilibrium equation at b + p, has correct signs: pmΦ₁(gap) = Σc_σΦ₁(w*_σ) ≤ Σc_σΦ₁(w_σ).
- **§17.4 (definition of η) and Lemma 17.10 (log-convexity).**
  - The harmonic function η exists, is unique and is continuous, because the reduced Laplacian is an irreducible M-matrix after removing the two Dirichlet nodes.
  - Log-convexity of each term β(z + i)^{−1−β}, together with the closure of log-convex functions under sums, gives strict log-convexity, and hence that R_δ is strictly decreasing.
- **Lemma 17.11 (two rows).** The choice of θ between ρ_{τ₀+1} and ρ_{τ₀} gives Σ a_τ(ρ_τ − θ)h_τ = 0 with all terms ≥ 0, so h = 0. The edge cases τ₀ = 0 and τ₀ = M are handled.
- **Theorem 17.12 (monotone harmonic measure, open–closed argument).**
  - The set C is convex. The set G is open by continuity of η, using the strict chain and the fixed endpoint values.
  - G is nonempty: with small interior weights, the limit system is diagonal, and the limit η_σ = ψ(q_σ − q_{r+1})/(ψ(q_σ − q_r) + ψ(q_σ − q_{r+1})) is strictly decreasing by strict monotonicity of R_δ.
  - G is closed in C. At a limit point, η is nonincreasing. A plateau η_σ = η_{σ+1} leads to a contradiction: the endpoint cases σ = r + 1 and σ + 1 = r + n use the average argument, and the interior case uses Lemma 17.11 applied to the two harmonic equations, after the ratio substitution through R_δ. The bookkeeping of the signs is correct.
- **Theorem 17.14 (merging and the other gaps).**
  - (a)–(c): uniqueness of the constrained minimizer comes from strict convexity along segments on which a difference varies. The minimizer is not at the boundary, by the cusp −wδ^{1−β}/(1 − β); for pairs near 1, V(1 − δ) = V(δ) is used (hostile fix 3). Interior minimizers are exactly the solutions of the constrained field equations.
  - (d): q(0) = q*. The diagonal terms of U_n and of the merged energy agree. An end point of a coinciding block other than the merged particle is moved (hostile fix 2). The field at a vanishes by the weighted-sum identity.
  - (e): continuity at t = 0 uses the stated piecewise linear maps.
  - (f): smoothness and dq/dt = η come from the implicit function theorem with an invertible ∂_x G; the branch stays in Ω_n and so is q(s) by (c).
  - (g): by Theorem 17.12 the interior gaps strictly decrease in t on (0, γ**]. Letting t → 0 gives the claim, and blocks are handled one merge at a time.
- **Theorem 17.16 (gap theorem).**
  - The equally spaced configuration is an equilibrium (pairing l with N − l, and Φ₁(½) = 0).
  - (i): the split chain c^(0), …, c^(A); consecutive units stay outside every merged block.
  - (ii): split the atom and use (i), then Lemma 17.8 with ℓ = m; p ≥ 2 because atoms have weight at least 2m.
  - (iii): Lemma 17.8(ii) with ℓ = min(m, κ_β W), and symmetrically. Since κ_β < ½ and W, W′ ≥ 2m, min(1, κ_β W/m) ≥ 2κ_β, so the bound is at least 2κ_β² max(W, W′).
  - Ratios: 1, then 2pκ_β/(p + 1) ≥ (4/3)κ_β, then 2κ_β².
- **Corollary 17.17 (density extension).**
  - Rational approximations c^k with common denominator N_k ≥ n ≥ 2 give a uniform positive lower bound on the gaps, so a subsequence converges in Ω_n.
  - The fields converge because Φ₁ is continuous off ℤ, and uniqueness identifies the limit. Ratios are continuous.
  - The remark on Theorem 16.12(b) is correct: the normalized weights are multiples of 1/(2^{n+1} − 1).
- **Theorem 17.18 (main theorem, via Theorem 16.12(a)).**
  - Each ν_n is a k-reflectionless configuration with finitely many atoms per period, distinct modulo 1, by the proof of Theorem 16.12(a). So by Lemma 17.1(a) and Corollary 17.17 it satisfies (DG_{2κ_β²}).
  - Theorem 16.12(a) with κ = 2κ_β² gives PLG(2M⋆/κ_β²), (H1), ν(A″ ∩ [0,1)) = μ([0,1)) > 0, ν_na ≤ (2M⋆/κ_β²)m₁ and |S ∩ [0,1)| ≥ κ_β²μ([0,1))/(2M⋆). All constants check.
  - (NS) asserts ν(A″) = 0 under (H1), so it is false.
  - Example: M⋆ = 2, so the density is at most 4/κ_β² and the length is at least κ_β²/4.
- **The ‡ paragraph (product measures in ℝ^d via Theorem A).**
  - It is correct: Theorem A with β = s − d + 1; Theorem ND(iv) for the empty interior and isolated atoms; ND(v) for ν|_{A″} = ν_na; the density of m_{d−1} ⊗ ν_na with respect to m_d is at most 2M⋆/κ_β², and its mass is infinite.
  - ‡ is the right marker: it is not in the write-up of the twelfth pass (L.11 is a statement on the line), so neither check saw it. It is marked in both places where it appears (§1.10 and after Theorem 17.18). The abstract carries no markers, as elsewhere in the paper.
- **Literature paragraph.** It is consistent with the audit's verdict ("new as far as we can tell").

### (b) Markers

- **Statements that should carry no marker.** These are exactly R1–R6: L.2 = Lemma 17.7; existence and uniqueness L.1b = Lemma 17.1(b) and Corollary 17.4; L.3 = Lemma 17.8; L.H1 = Lemma 17.10; L.H = Theorem 17.12; L.9 = Theorem 17.14; L.10 and L.10′ = Theorem 17.16 and Corollary 17.17; L.11 = Theorem 17.18. All of them are unmarked.
- **Single-pass items that already carry †.** L.1c = Corollary 17.5; L.1d = Corollary 17.6; the sharpness remark after Lemma 17.7; the direct proof of the one-atom case and the reconstruction's routes after Lemma 17.8; Remark 17.13 (four-point inequality); Remark 17.15 (stronger form, R4); and the use of Lemma 15.10 (`lem:unique`) after Theorem 17.18.
- **Missing †.** L.1 = Lemma 17.2, L.1a = Corollary 17.3 and L.H2 = Lemma 17.11 (F1–F3), together with the §1.13 list, the paragraph after Corollary 17.4 and §1.10 (F4–F6).
- **The questions put to me.**
  - Corollary 17.3 and the comparison principle both need †.
  - The ‡ on the ℝ^d consequence is correct and correctly placed.
  - The upgrade of Theorem 15.12 (`discreteunique`) is handled correctly: only its first statement is now confirmed by both checks, and it keeps its † for the real-analytic dependence.
  - The numerical remark 17.20 carries the numerical marker.

### (c) Nothing still says (NS) or (LG) is open; no overclaim

I grepped every mention of (NS), (LG) and the gap law near "open", "remains", "unknown" or "conjecture".

- §1.13 says (NS) under (H1) "was then open" and "is refuted". The introduction of Section 18 says (LG) "was open after the ninth version, is proved in Section 17". The (LG) paragraph in §18 says only that its continuum form is not proved.
- The abstract, §§1.8–1.14, §15, Section 16 and Section 18 contain no other such claim.
- What remains open is stated correctly in the abstract, in Remark 17.19 and in §18: the full description, (H1-loc) in general, and singular non-atomic parts. N060 stays partial, and the paper says the full description remains open.
- No overclaim found. The abstract's "Some of these measures" is conservative; by Lemma 15.10 (`lem:unique`, †) every minimizer gives a translate, and this is stated with †.
- The only defect in this area is the missing period normalization in the abstract (F7).

### (d) Hostile fixes of `audit_hostile_L.md`

All five are applied:

1. Lemmas 16.5–16.8 and Theorem 16.12 are used as two-pass; there is no "unverified" wording left.
2. In step (d) of Theorem 17.14, an end point of the block other than the merged particle is moved.
3. In step (b), V(1 − δ) = V(δ) is used for pairs whose difference is close to 1.
4. The comparison principle and Corollary 17.4 credit [GK], in the paragraph after Corollary 17.4 and in the literature paragraph.
5. Remark 17.20 states that double precision is unreliable in extreme ranges and that the extreme case n = 173 (+0.28) was not rechecked.

### (e) Formalities

- The title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, the `pdfauthor` entry (`Curated by Paata Ivanisvili`, with empty creator and producer) and the single permitted acknowledgment sentence (line 3633, occurring once) are byte-identical to version 9.
- There are 28 URLs, all `https://doi.org`, the same count as in version 9. There are no `\url` commands and no e-mail addresses.
- A grep for a list of company and model names finds only the two names in the permitted acknowledgment sentence.
- `pdfinfo` reports Author "Curated by Paata Ivanisvili" and 114 pages.

### (f) Clean build

- `code_audit1_v10/build.sh` copied `main.tex` (md5 49c5e905…) to the fresh directory `/tmp/refl_v10_audit1_build_1796978897`. It ran four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`; every pass exited 0.
- The log has 0 errors, 0 warnings (the only match for "warning" is the `infwarerr` package banner), 0 overfull or underfull boxes, 0 undefined references and 0 multiply defined labels. The `pdftotext` output contains no "??".
- The output has 114 pages, md5 **bbb52d39d1e56129b34311b9dc88a8db**, identical to the committed `main.pdf`.
- The file with all seven required fixes applied also builds cleanly in four passes, with 114 pages (`/tmp/refl_v10_audit1_fixed2_1796979413`).

### (g) Numerics

- All 16 twelfth-pass files in `code/` have the md5s listed in `STATUS.md` and are byte-identical (`cmp`) to `targets/reflectionless-products/code_L/`.
- `code_audit1_v10/rerun.sh` copied scripts to fresh `/tmp` directories and ran them with 2 threads at nice 10.
  - `hm_test.py` (3000 random configurations plus equilibria with atoms; 4 s): stdout is byte-identical to `code/hm_test.txt` (md5 61c4bc078e3afb658879f739e6cccbde). This is a different script from the writer's rerun of `check_L2.py`.
  - `hm_check4.py` (4000 extreme cases with n ≤ 60, of which 12 were recomputed with 60 digits; 32 s): stdout is byte-identical to `code/hm_check4.txt` (md5 e557562488cb115520a48c08164de58b).
- Against the text of Remark 17.20:
  - "3000 random configurations with fewer than 60 particles and weights between e^{−6} and e^6": the script uses n in [3, 59] and weights e^{U(−6,6)}. The largest apparent increase is +1.3·10^{−11}, against +1.282e−11.
  - "−8·10^{−26} with 50 digits": `hm_check2.txt` gives −8.1646e−26.
  - "2000 clustered configurations with cluster widths at least 10^{−2}": `hm_check3.py` uses widths 10^{U(−2,0)}, and the largest apparent increase is +7.528e−11.
  - "+0.28 at n = 173": +2.757e−01.
  - "18 of 4000 … the 12 … are all negative": matches `hm_check4.txt`.

### Scratch files (`code_audit1_v10/`)

`build.sh` and `build_log.txt`; `rerun.sh`, `rerun_log.txt` and `rerun_log2.txt`; `check_fixes.py`, which holds the exact strings of F1–F7, checks that each occurs once and writes a patched copy; and `check_optional.py`.

## Confirmation of revision 1

Revision audited: commit 9dd3a79c, `main.tex` md5 876f828f23c7676eb7471dbf3188748c, `main.pdf` md5 de6c77b2fe9338d1571cd9f06a1e9184, 114 pages. Against the pre-revision commit bc1f9bbf, `git diff` shows exactly the 13 replacements listed in the new top section of `STATUS.md`, on 10 source lines, and nothing else. The title, author line, `pdfauthor` and acknowledgment are untouched.

### Verdict: FAIL, on one stray comma introduced by change (9); everything else passes

**Remaining fix.** Change (9), the † on the sharpness in §1.10, replaced "…$0\le t\le1-W$, with the sharp constant $\kappa_\beta$ (Lemma~\ref{lem:riemann}), shows…" but kept the comma before "with". The PDF now reads "0 ≤ t ≤ 1 − W , (Lemma 17.7; (†) the constant κβ is sharp), shows that merging…". The old string below occurs exactly once (`code_audit1_v10/check_fix_r1.py`).

Old:
```
for $0<W\le1$ and $0\le t\le1-W$, (Lemma~\ref{lem:riemann}; \onepass\ the constant $\kappa_\beta$ is sharp), shows
```
New:
```
for $0<W\le1$ and $0\le t\le1-W$ (Lemma~\ref{lem:riemann}; \onepass\ the constant $\kappa_\beta$ is sharp), shows
```
With this fix applied, four passes in `/tmp/refl_v10r1_audit1_fixed_1796979936` give 0 errors, 0 warnings, no overfull or underfull boxes, no undefined references, no "??", and 114 pages. Once it is applied, I confirm PASS.

### (a) My required fixes

- **F1, F2, F5, F6, F7:** applied verbatim. Each new string occurs once, and the replaced parts of F5–F7 no longer occur.
- **F3:** applied, with the other auditor's old string ending in " with"; the result is the same.
- **F4:** applied in the other auditor's wording, which is correct and complete.
  - The two-pass list is now exactly R1–R6: Lemma 17.1, Corollary 17.4, Lemmas 17.7, 17.8 and 17.10, Theorems 17.12, 17.14 and 17.16, Corollary 17.17 and Theorem 17.18.
  - The comparison principle, Corollary 17.3 and Lemma 17.11 are now in the single-pass list "as stated".
  - The explanation covers every case. The only proofs of two-pass statements that cite the three tools directly are those of Corollary 17.4 (comparison principle), Lemma 17.8 (Corollary 17.3) and Theorem 17.12 (Lemma 17.11). The later results rest on the tools only through these three unmarked statements.
  - The reconstruction proved those three without the tools: by convexity, by Theorem 17.14 and the balance of forces, and by the four-point inequality.
  - "These three statements" can only mean Corollary 17.4, Lemma 17.8 and Theorem 17.12, since the tools cannot be proved "without them".

### (b) The other changes: no error and no overclaim apart from the comma

- **(8) Remark 17.19.** κ_β²ν({a})/M⋆ is the limit of the Corollary 17.17 bound for the discretizations, κ_β²(c_r + c_{r+1})/M_n ≥ κ_β²ν({a})/M_n. Here M_n → M⋆ by Lemma 16.7: the dropped atoms have mass tending to 0, and μ_n([0,1)) → μ([0,1)). The remark still says "plausible … not proved here", so there is no overclaim.
- **(9) and (10).** † on the sharpness of κ_β is the right marker: the sharpness is single pass, as in the §1.13 list and the remark after Lemma 17.7. Change (9) contains the stray comma above; change (10) is correct.
- **(11) §1.13, "the worst and a sample of the other suspicious double-precision values with 40 to 80 digits".** This matches §2 of `audit_hostile_L.md`.
  - §2(b): "the 25 first flagged cases and the 12 worst apparent violations … recomputed with 50 and 80 digits", plus large extreme cases at 50 digits.
  - §2(c): "the 6 most negative cases recomputed by Newton in 40 digits".
  - The old "every" followed the audit's own summary sentence, which overstates its §2.
  - The new wording is consistent with Remark 17.20 ("every case it recomputed … has the predicted sign").
- **(12) and (13).** ‡ on the extension of Theorem 17.18 to every minimizer, † on Lemma 15.10, and the §1.13 entry are all correct.
  - `constructor_L.md` lists "Theorem discreteunique, Lemma unique | uniqueness | single-pass; **not used**", and the reconstruction was given only R1–R6. So neither check saw the extension.
  - Lemma 15.10 is single pass ("checked by the audit only" in the version-8 paragraph of §1.13).
  - The mathematics is correct. Theorem ND provides the measure for some minimizer, Lemma 15.10 makes every minimizer's measure a translate of ν, and every conclusion of Theorem 17.18 is translation-invariant.
- **(1)–(7)** are my F1–F7, discussed above.
- **Marker counts:** † went from 130 to 136 and ‡ from 21 to 22, as expected from the 13 changes.

### (c) Clean build

- `code_audit1_v10/build.sh` ran in the fresh directory `/tmp/refl_v10_audit1_build_1796979772` (log: `code_audit1_v10/build_log_r1.txt`). It made four passes with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error`; all exited 0.
- The log has 0 errors and 0 warnings (the only match for "warning" is the `infwarerr` package banner), 0 overfull or underfull boxes, 0 undefined references and 0 multiply defined labels. There is no "??" in the `pdftotext` output.
- The output has 114 pages, Author "Curated by Paata Ivanisvili", and md5 **de6c77b2fe9338d1571cd9f06a1e9184**, identical to the committed `main.pdf`.

## Confirmation of revision 2

### Verdict: PASS

Revision audited: commit 55b28811, `main.tex` md5 934dcd478bc98261a6501cae65e02b57, `main.pdf` md5 4c69a685f6f3427589957031d43e88f8, 114 pages.

- **The change.** Against revision 1 (commit 9dd3a79c), `git diff` of `main.tex` shows one changed line: the stray comma in §1.10 is removed ("…$0\le t\le1-W$ (Lemma~\ref{lem:riemann}; \onepass\ the constant $\kappa_\beta$ is sharp), shows…"). Nothing else changed.
  - This is my remaining fix verbatim. `code_audit1_v10/check_fix_r1.py` now finds the old string 0 times and the new string once.
  - The new `main.tex` is byte-identical (`cmp`) to the patched copy I built while confirming revision 1.
  - The PDF now reads "0 ≤ t ≤ 1 − W (Lemma 17.7; (†) the constant κβ is sharp), shows that merging…".
- **Clean build.** `code_audit1_v10/build.sh` ran in the fresh directory `/tmp/refl_v10_audit1_build_1796980076` (log: `code_audit1_v10/build_log_r2.txt`). It made four passes with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error`; all exited 0.
  - The log has 0 errors and 0 warnings (the only match for "warning" is the `infwarerr` package banner), 0 overfull or underfull boxes, 0 undefined references and 0 multiply defined labels. There is no "??" in the `pdftotext` output.
  - The output has 114 pages, Author "Curated by Paata Ivanisvili", and md5 **4c69a685f6f3427589957031d43e88f8**, identical to the committed `main.pdf`.
- **Conclusion.** Every finding of this audit is now resolved: F1–F7, the review of revision 1, and the remaining fix. This confirms version 10.
