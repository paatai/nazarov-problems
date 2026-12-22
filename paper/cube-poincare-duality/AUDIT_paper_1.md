Curated by Paata Ivanisvili

# Paper audit 1: `paper/cube-poincare-duality/` (problems N207 and N205)

- Audited: `main.tex` md5 `8d922ee8f3515b0ea9e0be4a94f80827` (draft 1, 17 pages), unchanged from the start (15:31 PT) to the end (16:02 PT) of the
  audit, Monday 21 December 2026. `main.pdf` md5 `9096d7c6cd1c7b9ccceb8ea0c613abab`.
- Focus: the quartic inequality (Theorem 3) and its certificate, then Lemma 4.1 and the passage to 4/3 ≤ p ≤ 2; besides that a complete reading.
- The other paper audit was not opened. Numbers of statements and equations are those of the PDF. `main.tex` was not edited; no git command that writes.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 1, MINOR 7.** Every numbered statement is correct as printed, with all hypotheses, and every proof is complete. The certificate was
re-verified in exact arithmetic with new code written from the printed page. The MAJOR issue concerns credit only: the bound with π/2, which the
introduction attributes to a 2026 preprint as "the closest earlier form of Theorem 2", is in reference [1] of the paper (2008). All fixes are changes
of wording or notation. With all of them the paper compiles in three runs without warnings and still has 17 pages.

## 1. Theorem 3 and its certificate

**Exact checks** (code in `code_audit1/`, results in `output.txt`).

1. *Lemma 3.3 as an identity of polynomials* (`cert_poly.py`). The ten matrices are read from the displayed formula in `main.tex`; the vectors are typed
   from Table 1, (V2), (V3). The indices are grouped by regions, as in Step 1, and the difference of the two sides of (3.6) is expanded in the seven
   region counts. It is the zero polynomial in all cases: no empty set, each of the four choices of one empty set, each of the six choices of two. The
   degrees are exactly 5, 4 and 3. So the statement does not depend on the interpolation argument. That argument (Lemma 3.2, the degree bounds in
   Steps 2 and 3, the point sets (3.7) and (3.8) with 792 and 35 points) was also checked and is correct.
2. *Lemma 3.3 on sets* (`brute_sets.py`): (3.6) holds for all quadruples of subsets of {1,…,n}, n ≤ 5, and for 3000 random quadruples with up to 9
   elements and arbitrary integer names. This tests Step 1, in particular the block 3ooo, whose vectors depend on the order of the elements.
3. *The checks are not vacuous* (`sensitivity.py`): each of the 42 changes of one matrix entry by 1/288, and each of 8 changes of Table 1 or (V2), is
   detected. The middle diagonal entry of G_3ooo needs a comment: a check with one order per region pattern does not see it. It is caught by the
   condition of Step 1 (equal diagonal entries, equal off-diagonal entries), and on sets it fails at n = 3. So this sentence of Step 1 is needed.
4. *Normalisations* (`normalisation.py`). For generic g on Ω_n the function F(g) = E g⁴ − (E g)⁴ − E|Tg|⁴ was computed from point values, with Δ⁻¹ obtained
   by solving the linear system on the cube, not from (2.1). As polynomials in the 2ⁿ variables v_S: (2.1) and (3.10) hold for n ≤ 4, (3.3) (factor 1/3,
   ordered quadruples, excluded quadruple) and (3.4) for n ≤ 3. By hand for all n: correct.
5. *From (3.10) to (3.11)*. The sign and the factor 4 are right: (e^{−16t}φ)' = −4e^{−16t} S(P_t g), and φ(t) → 0. The integrated identity
   F(g) = 4∫e^{−16t} S(P_t g) dt was verified as a polynomial identity for n ≤ 3.
6. *Lemma 3.1 and Table 2*: all minors and pivots agree; all principal minors of all ten matrices are positive.
7. *Equality*. The three coordinates of the vectors z used in the proof are as printed (symbolically for n = 2, 3), and they force at most one of
   m, ĝ({1}), …, ĝ({n}) to be non-zero and ĝ(S) = 0 for |S| ≥ 2. Second variation by hand: F(x_1+εh) ≥ 4ε²E h² + O(ε³) for h orthogonal to x_1, and
   F(1+εh) = 6ε²E h² + O(ε³) for E h = 0. So the equality cases are isolated up to scaling.
8. *n = 1, 2 without the certificate* (`exact_small_n.py`). With g = m + a x_1, F = 6m²a². With g = m + a x_1 + b x_2 + c x_1x_2,
   F = (3/4)c⁴ + 4(bc+ma)² + 4(ac+mb)² + 4(ab+mc)² + 2m²(a²+b²+c²). This proves Theorem 3 with its equality cases for n ≤ 2.
9. *Programs*. The program of Appendix A, extracted from `main.tex` and from the text of `main.pdf`, runs in 2.3 s and ends with `[1419, 260, 36]`. The three
   programs of Section 3.4 were rerun on copies; all pass and do what the paper says.

**Numerical optimisation** (evidence only; `optimise.py`, `crit.py`). Maximisation of ((E g)⁴ + E|Tg|⁴)/E g⁴ with exact gradients from 20006 random and
structured starts in each of the dimensions n = 3, 4, 5: the maximum is 1 up to 2·10⁻¹⁵, attained only at constants and at c·x_j. The best other critical
value is 0.814215 for n = 3, 4, 5 and 0.653974 for n = 2. These agree with the stored logs of the project.

## 2. Lemma 4.1, Theorem 2, Theorem 1

- **Lemma 4.1** is correct for every q_1 > 2: (4.2) in both cases a ≤ t and a > t, the scaling Λ_λ(t) = t²Λ_{λt^{q_1−2}}(1), the exponent 2 + θ(q_1−2),
  0 < γ_θ < ∞, continuity in λ. Only linearity and the two endpoint inequalities for real functions are used, so no constant is lost. 60 random maps: no violation.
- **Theorem 2**: the extra point * is handled correctly; q = 2 is Parseval's identity. Equality for 2 < q < 4: the integrand vanishes for every λ, (4.5) is
  correct (tangent line of a⁴ at t, then completing the square), and λ → 0 gives equality for q = 4.
- **Theorem 1**: q = p/(p−1) maps [4/3, 2) onto (2, 4]; |ψ|^q = |f|^p = fψ; the chain (5.1), the division, and the return f = |ψ|^{q−2}ψ in the equality case are
  correct. For p = 2 the paper describes the larger equality set correctly. Searches for n ≤ 5, p ∈ [4/3, 1.98], q ∈ [2.05, 3.9]: maximum 1 up to rounding,
  attained only at constants and c·x_j.

## 3. The other sections

- **Corollary 1.2**: the error terms in Step 1 and the density argument in Step 2 are correct.
- **Proposition 1.3(a)**: follows from Theorem C(a) of [5]. Own evaluation of f_* in 40-digit arithmetic (not interval arithmetic): the gap
  E|f_*|^p − E|∇f_*|^p is at least 0.00227 at 58 points of [1, 1.1122], and the ratio is 0.99735 at p = 1.1122.
- **Lemma 7.1, (7.1), Proposition 1.3(b), Remark 7.2** (added after the audit of the target): correct. See Section 6 for a stronger form of (b).
- **Section 6.3**: correct, including the identity for the martingale field and the average over all orders.
- **Theorem 4**: Lemmas 8.1–8.4 and steps (i)–(iv) were re-derived line by line and are correct. All numerical constants were recomputed; the second
  bracket is 0.1531… at δ = 10⁻³.
- **Section 9**: the example for q = 6 is exact; the numerical statements of 9.2 agree with the stored logs. For the complex-valued search in 9.3 no program
  was stored. An own search (1590 runs, n ≤ 5, values in R², R³, R⁴) also found no violation (`optimise_complex.py`).
- **Format**: author line, Acknowledgments subsection, metadata and scope of the abstract are in order. No other names of the excluded kind, no e-mail
  addresses, no overfull lines, no undefined references, every bibliography item is cited.

## 4. Citations

All 19 entries exist with the printed data (compared with the registries). Opened, and the cited statements found with the hypotheses used: [1] (arXiv version),
[3], [5], [7], [8] (v2: Theorem 1.10, §1.5), [9] (Theorem 1.3), [10] (Theorem 2.4), [11] (§§2, 3), [12] (§4, p. 1075), [13] (§§1, 3.5, Corollary 3.5, Lemma A.1),
[14] (Corollary 3 of the published version), [15] ((12) of the arXiv version), [16] (the functional is its (0.4)), [19] (Theorem 2.5). Of [18] only the abstract
was read. For [2], [4], [6] and [17] only the bibliographic data were compared; what the paper takes from [6] and [17] is confirmed in [13], and Bonami's
inequality [4] is proved in the paper. The published versions of [1] and [15] were not accessible.

Search for missed work (arXiv, a citation registry, web, the reference lists of the works above): nothing contains Theorems 1–4. One omission was found, in [1]; see issue 1.

## 5. Issues

Every old text occurs exactly once in `main.tex`. `code_audit1/fixes.diff` contains all replacements together (`patch -p1` inside the paper folder), and
`code_audit1/apply_fixes.py` applies them with a check of uniqueness.

### Issue 1 (MAJOR, credit): the bound ‖ |Tg| ‖_q ≤ (π/2)‖g‖_q is due to Ben Efraim and Lust-Piquard

Section 1.5 says that the closest earlier form of Theorem 2 is due to Zhang and Yang (2026), and Section 7.1 says that Lemma 7.1 is due to [11, §3] (2018).
Both bounds are in reference [1] of the paper, for all 2 ≤ q ≤ ∞ at once. arXiv:math/0702233, Theorem 5.1, part 1 (p. 14), treats every 2-convex symmetric
function space E on Ω_n, "in particular" L^∞, and every exponent β > 1/2. The proof (§5.4, p. 19) shows for complex-valued f with E f = 0
‖(Σ_j|D_jN^{−β}f|²)^{1/2}‖_E ≤ k_β‖f‖_E with k_β = Γ(β)^{−1}∫_0^{π/2}(−log cos θ)^{β−1}dθ. There |D_jf| is the |D_jf| of the paper and N is its Δ.
For β = 1 and E = L^q, 2 ≤ q ≤ ∞, this is the bound with k_1 = π/2. (The displayed statement of that theorem uses ∇ and Δ with other factors, hence "in our
normalization, the proof".) No theorem of the paper is affected, but a statement on priority about Theorem 2 must be right, and the source is already in the
bibliography.

Fix 1a, old:
```
The bound $|Tg|\le\frac\pi2\|g\|_\infty$ (Lemma~\ref{lem:sup}) is in \cite[\S3]{ILHV}; by duality it implies the inequality of \cite{BELP08} for $p=1$. The closest earlier form of Theorem~\ref{thm:dual} that we know is due to Zhang and Yang \cite[Theorem~2.5]{ZY}: if $q\ge2$ and $g$ is a real or complex function with $\E g=0$, then $\|\,|Tg|\,\|_q\le\frac\pi2\|g\|_q$. They write that ``no assertion is made that $\pi/2$ is optimal''. For real $g$
```
new:
```
The closest earlier form of Theorem~\ref{thm:dual} that we know is due to Ben Efraim and Lust-Piquard: in our normalization, the proof of \cite[Theorem~5.1 in the arXiv version]{BELP08} (for $2$-convex spaces and the exponent $\beta=1$) gives $\|\,|Tg|\,\|_q\le\frac\pi2\|g\|_q$ for $2\le q\le\infty$ and all real or complex functions $g$ with $\E g=0$. Proofs without non-commutative methods are in \cite[\S3]{ILHV} for $q=\infty$ (Lemma~\ref{lem:sup}) and in \cite[Theorem~2.5]{ZY} for $2\le q<\infty$. By duality Lemma~\ref{lem:sup} implies the inequality of \cite{BELP08} for $p=1$. For real $g$
```
Fix 1b, old:
```
The following lemma is due to \cite[\S3]{ILHV}; we also need it for complex Hilbert spaces.
```
new:
```
The following lemma is due to \cite{BELP08} and, with this proof, to \cite[\S3]{ILHV}; see Section~\ref{ss:credits}. We also need it for complex Hilbert spaces.
```
Fix 1c, old:
```
Probab. Theory Related Fields \textbf{141} (2008), no.~3--4, 569--602.
```
new:
```
Probab. Theory Related Fields \textbf{141} (2008), no.~3--4, 569--602; arXiv:math/0702233.
```

### Issue 2 (MINOR, credit): what [12] and [13] dualize

These papers do not use vector fields; the duality there is a Legendre transform of Bellman functions ([13, §§2.2, 3.1]).

Fix 2, old:
```
For the martingale differences of $g$ it is the method of \cite{INV17,INV18}.
```
new:
```
For the martingale differences of $g$ it corresponds to the method of \cite{INV17,INV18}, a Legendre transform of Bellman functions.
```

### Issue 3 (MINOR, notation): T_2 has two meanings

By (1.2), T_2 is the constant T_p for p = 2 (equal to 1). In Section 8 it is an operator. Rename the operator T_{≥2}, in line with P_{≥2}.

Fix 3a, old:
```
and $T_2=\wT P_{\ge2}$. We extend $T_2$ to a complex-linear operator
```
new:
```
and $T_{\ge2}=\wT P_{\ge2}$. We extend $T_{\ge2}$ to a complex-linear operator
```
Fix 3b, old:
```
$\ \E|T_2f|^2\le\frac12\E|f|^2$ and $\ \|T_2f\|_\infty\le(1+\frac\pi2)\|f\|_\infty$.
```
new:
```
$\ \E|T_{\ge2}f|^2\le\frac12\E|f|^2$ and $\ \|T_{\ge2}f\|_\infty\le(1+\frac\pi2)\|f\|_\infty$.
```
Fix 3c, old:
```
By \eqref{eq:T}, $\E|T_2f|^2=\sum_{|S|\ge2}
```
new:
```
By \eqref{eq:T}, $\E|T_{\ge2}f|^2=\sum_{|S|\ge2}
```
Fix 3d, old:
```
note that $T_2f=(0,Tf-
```
new:
```
note that $T_{\ge2}f=(0,Tf-
```
Fix 3e, old:
```
\E\max(\alpha,|T_2f|)^\delta|T_2f|^2\le\tfrac12C_*^\delta
```
new:
```
\E\max(\alpha,|T_{\ge2}f|)^\delta|T_{\ge2}f|^2\le\tfrac12C_*^\delta
```
Fix 3f, old:
```
Let $b=T_2f$; we may assume
```
new:
```
Let $b=T_{\ge2}f$; we may assume
```
Fix 3g, old:
```
$\Theta(z)=\E\bigl[T_2f_z\cdot V^zb_0\bigr]$
```
new:
```
$\Theta(z)=\E\bigl[T_{\ge2}f_z\cdot V^zb_0\bigr]$
```
Fix 3h, old:
```
|\Theta(z)|\le\|T_2f_z\|_\infty\,\mathcal N+\|T_2f_z\|_2\,\alpha^{1+\tau}
```
new:
```
|\Theta(z)|\le\|T_{\ge2}f_z\|_\infty\,\mathcal N+\|T_{\ge2}f_z\|_2\,\alpha^{1+\tau}
```
Fix 3i, old:
```
If $s=0$, then $\wT g=T_2g$, and
```
new:
```
If $s=0$, then $\wT g=T_{\ge2}g$, and
```
Fix 3j, old:
```
$b=\wT k=T_2k$.
```
new:
```
$b=\wT k=T_{\ge2}k$.
```

### Issue 4 (MINOR): T_p is defined for 1 ≤ p ≤ 2 only

Fix 4, old:
```
implies $T_p>0$ for every $p\ge1$; see
```
new:
```
implies $T_p>0$ for $1\le p\le2$; see
```

### Issue 5 (MINOR): Lemma 3.3, Step 1

The contribution of an index also depends on the region counts, through a, b, r and |U|.

Fix 5, old:
```
that the contribution of an index $I$ to \eqref{eq:K} depends only on the regions of its entries.
```
new:
```
that, for given region counts, the contribution of an index $I$ to \eqref{eq:K} depends only on the regions of its entries.
```

### Issue 6 (MINOR): a repeated sentence in Section 9.3 (it is in Section 1.2)

Fix 6, old:
```
 For $p=1$ the value of $c_1=T_1$ is claimed in the unrefereed preprints \cite{HW,Tom}.
```
new:
```
(delete)
```

### Issue 7 (MINOR): Section 9.2 does not say where the numerical evidence can be found

Fix 7, old:
```
There is some numerical evidence, which we do not use in any proof.
```
new:
```
There is some numerical evidence, which we do not use in any proof (the programs are in the folder \path{code_A/} of Section~\ref{ss:finite}).
```

### Issue 8 (MINOR): Appendix A, `phi` also returns listed vectors that are zero (for example for A = B = {i})

Fix 8a, old:
```
returns the non-zero vectors $\by_{\beta,I}(A,B)$ of Table~\ref{tab:vectors} and (V2)
```
new:
```
returns the vectors $\by_{\beta,I}(A,B)$ listed in Table~\ref{tab:vectors} and (V2)
```
Fix 8b, old:
```
# the non-zero vectors y_{beta,I}(A,B)
```
new:
```
# the vectors y_{beta,I}(A,B) that are listed
```

## 6. Optional: a stronger Proposition 1.3(b) with the same proof (not counted as an issue)

The truncation argument also controls the mean: |E g| ≤ |E g_0| + λ, so Theorem 3 for g_0 gives (|E g|−λ)_+⁴ + E(|Tg|−(π/2)λ)_+⁴ ≤ E(|g|−λ)_+⁴. Integration in λ
gives |E g|^q + (2/π)^{q−4}E|Tg|^q ≤ E|g|^q for q ≥ 4, and Hölder's inequality as in (5.1) gives E|f|^p − |E f|^p ≤ (π/2)^{4−3p}E|∇f|^p. So **c_p** ≥ (2/π)^{4−3p}
for 1 < p ≤ 4/3, which contains the printed bound for T_p. The same statement is in the target `cube-poincare-even-exponents`; I verified the argument here
independently, and numerically (`optional_check.py`). The seven replacements are in `code_audit1/optional.diff`, to be applied after `fixes.diff`; the result
compiles without warnings, 17 pages.

## 7. Remarks for the coordinator

1. The attribution of issue 1 also stands in `targets/cube-poincare-duality/audit_hostile_A.md` (§5), `code_audit_A/constructor_A_fixes.diff` and in
   `targets/cube-poincare-even-exponents/code_audit_A/n207_text.tex`; the bibliography entry is in `code_audit_A/n207_sheet.diff`. The sheets need the same correction.
2. The target `cube-poincare-even-exponents` states Corollary 1.2 for all p ∈ [8/7, 2]. If it is accepted, the corollary and Section 9 should mention it. I did not audit it.

## 8. Files in `code_audit1/`

`fixes.diff`, `apply_fixes.py`; `optional.diff`, `apply_optional.py`; `cert_poly.py`, `normalisation.py`, `exact_small_n.py`, `brute_sets.py`, `sensitivity.py` (exact arithmetic);
`constants.py` (constants of Sections 6–9 and Remark 7.2, exact or 40 digits); `optimise.py`, `crit.py`, `optimise_complex.py`, `misc_numeric.py`, `optional_check.py` (floating
point, evidence only); `output.txt` (all outputs).
