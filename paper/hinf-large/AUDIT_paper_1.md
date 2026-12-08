# AUDIT_paper_1 — paper/hinf-large (problem N140)

**STATUS: PASS WITH FIXES** (paper auditor 1, 2026-12-08, completed 02:40 UTC)

The main results are correct with all constants: Theorems 1.2, 1.3, 1.4, Corollary 1.5 (for countable J), Propositions
1.6 and 1.7(a),(c), and Remarks 6.2, 9.2, 9.5. No error affects any of them.

Required fixes:
- four local mathematical slips (M1–M4);
- one sub-claim, Proposition 1.7(b) for n = 1, is false and must be restricted to n ≥ 2;
- the unproved 121.7β⁻⁴ remark must be reworded (S1);
- two heuristic statements in §1.5 must be labelled (S2, S3).

The bibliography is correct; no citation fix is required. Hygiene is clean.

Audited:
- `main.tex`: md5 27a3b64ef478e2bf1ef8c52288ccc326, 680 lines;
- `main.pdf`: md5 4edc9258bd2255a510e5d24b8c6a179f, 15 pp.;
- `STATUS.md`.

They were checked against:
- the verified scope in `targets/hinf-large/AUDIT.md`;
- `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `blind_statements.md`;
- Nazarov's source `data/pdf/arch_coe.tex`.

`AUDIT_paper_2.md` and `code_audit2/` exist but were not opened.

Conventions:
- Line numbers are those of `main.tex`; theorem and section numbers are those of the compiled PDF.
- The exact old → new strings are given in code blocks under each table, so that markdown does not alter the LaTeX `|` characters.

---

## Required fixes

### Mathematical

| # | Location | Problem | Fix |
|---|---|---|---|
| M1 | Prop. 1.7(b): statement line 148, proof line 563 | For n = 1, α₁ = π gives ψ₁ = −√2, so ‖ψ₁‖₂ = √2 > 1 and (B_ℝ) **fails**. The phrase "(for n=1 it is obvious)" is false. The frame identity Σu_ju_jᵀ = (n/2)I holds only for n ≥ 2, and then the whole of (b) is correct. `code_audit1/check_audit1.py` gives Gram eigenvalues {0, 2} for n = 1 and {1, 1} for n = 2,…,8. | Restrict to n ≥ 2 and delete the n = 1 parenthesis. |
| M2 | Proof of Thm 4.1: (4.2) at line 416 and the sentence at line 418 | (4.2) is asserted for all j, "trivial if a_jb_j = 0". This is true when b_j = 0, since then ψ_j = 0. It is false in general when a_j = 0 < b_j: ε_j then does not enter f, so the sign of ε̄_j Re⟨F_λ,ψ_j⟩ is not controlled. Later steps use only \|Re⟨F_λ,ψ_j⟩\| ≥ a_jb_j⁴/K₀, which is trivial when a_jb_j = 0, so no result is affected. | Restrict (4.2) to a_jb_j > 0 and state the trivial case separately. |
| M3 | Remark 6.2, line 513 | ⟨z^n,ψ⟩ = ∫z^n ψ̄ dm is the complex conjugate of ψ̂(n). The conclusion is unaffected. | Add the conjugation bar. |
| M4 | Corollary 1.5, line 128 | J is not assumed countable. For uncountable J there is no admissible (a_j), so "large" holds vacuously. Meanwhile (B_ℝ) gives Σ_j\|⟨f,ψ_j⟩\|² ≤ 2‖f‖², and H² is separable, so all but countably many ψ_j vanish and inf_j‖ψ_j‖_* = 0. The stated equivalence then fails. Question 1.1 and Theorems 1.2–1.4 all assume J countable; (A5) does not cover a statement that has no J at all. | Add "J countable". |

M1, line 148:
```
old: $\alpha_j=\pi j/n$, $1\le j\le n$, satisfies $(B_\R)$
new: $\alpha_j=\pi j/n$, $1\le j\le n$, with $n\ge2$, satisfies $(B_\R)$
```
M1, line 563:
```
old: which is $(B_\R)$ (for $n=1$ it is obvious).
new: which is $(B_\R)$.
```
M2, line 416. The display's final comma becomes a period:
```
old: \bar\eps_j\Re\ip{F_\lambda}{\psi_j}\ge\frac{a_jb_j^4}{K_0}\qquad(1\le j\le n),
new: \bar\eps_j\Re\ip{F_\lambda}{\psi_j}\ge\frac{a_jb_j^4}{K_0}\qquad(1\le j\le n,\ a_jb_j>0).
```
M2, line 418:
```
old: and this is trivial if $a_jb_j=0$.
new: For $j$ with $a_jb_j=0$ we use only the trivial inequality $|\Re\ip{F_\lambda}{\psi_j}|\ge0=a_jb_j^4/K_0$.
```
M3, line 513:
```
old: would force $\hat\psi(n)=\ip{z^n}\psi=0$ for all $n$
new: would force $\overline{\hat\psi(n)}=\ip{z^n}\psi=0$ for all $n$
```
M4, line 128:
```
old: Let $\{\psi_j\}$ be a system in $H^2$ that satisfies $(B_\R)$.
new: Let $J$ be a countable set and let $\{\psi_j\}_{j\in J}$ be a system in $H^2$ that satisfies $(B_\R)$.
```

### Scope

| # | Location | Problem | Fix |
|---|---|---|---|
| S1 | Remark 4.11, line 440, from "In a variant of the argument," to the end of the remark | The remark states the constants 77.47 and 121.7β⁻⁴ as results ("This variant gives …") but gives no proof. The scope rule requires the wording "an independent argument, not reproduced here, gives …", or removal. Also, for Theorem 1.3 the correct form is "every C > …", not "the bound". | Reword as an unproved remark, using the text below (or delete the remark). |
| S2 | §1.5 item (2), line 166 | Two unproved statements are presented as facts. The Lagrange-multiplier description of P_B is only formal: for the constraint \|g\| ≤ s in L^∞, a multiplier *function* is not known to exist. The sentence "the estimates we found lose a factor …" refers to estimates that are not shown. | Label both as formal / not included. |
| S3 | §1.5 item (3), line 167 | "neither the metric projection … nor the gradient of a convex functional (its derivative is not self-adjoint)" is asserted without proof. It is true numerically; see `code_audit1/analytic_truncation_symmetry.py`, described in the details section. Non-self-adjointness implies both claims, because P_B = ∇(½‖f‖² − ½dist(f,B)²). | Label it as a numerical observation and give the one-line reason why it excludes P_B. |

S1, line 440:
```
old: In a variant of the argument, the anti-analytic correction ranges over anti-analytic polynomials of bounded degree, so that the infimum is attained, and the Bregman term is bounded from below by weak duality, through the convex conjugate $\Phi^*(w)=-\log\cos|w|$, $|w|<\pi/2$, with a dual test function obtained by perturbing the gradient by a bounded analytic function with an outer cutoff of the single minimizer. This variant gives the constant $K=16(1+8c_2^2/e)/(1-\tan^2(e/(32c_2^2)))\approx77.47$ in place of $K_0$ in Theorem~\ref{thm:nonuniform}, and hence the bound $\frac\pi2K\beta^{-4}\approx121.7\,\beta^{-4}$ in Theorems~\ref{thm:main} and~\ref{thm:disc}. We do not include the details, and we do not use these constants.
new: An independent argument, not reproduced here, gives a smaller constant. In it the anti-analytic correction ranges over anti-analytic polynomials of bounded degree, so that the infimum is attained, and the Bregman term is bounded from below by weak duality, through the convex conjugate $\Phi^*(w)=-\log\cos|w|$, $|w|<\pi/2$, with a dual test function obtained by perturbing the gradient by a bounded analytic function with an outer cutoff of the single minimizer. That argument gives the constant $K=16(1+8c_2^2/e)/(1-\tan^2(e/(32c_2^2)))\approx77.47$ in place of $K_0$ in Theorem~\ref{thm:nonuniform}, and hence the bound $\frac\pi2K\beta^{-4}\approx121.7\,\beta^{-4}$ in Theorem~\ref{thm:main} and every $C>\frac\pi2K\beta^{-4}$ in Theorem~\ref{thm:disc}. Since the argument is not reproduced, these constants are not results of this paper, and nothing in the paper depends on them.
```
S2, line 166, first change:
```
old: the metric projection has no explicit form: it is described only by a variational inequality, with a Lagrange multiplier supported on the set where $|P_Bf|=s$.
new: we know no explicit form of the metric projection: it is characterized by a variational inequality, and formally by a Lagrange multiplier supported on the set where $|P_Bf|=s$.
```
S2, line 166, second change:
```
old: the estimates we found lose a factor that grows as $\min_ja_j\to0$.
new: the estimates we tried, which are not included here, lose a factor that grows as $\min_ja_j\to0$.
```
S3, line 167:
```
old: But it is neither the metric projection onto $sB_{H^\infty}$ nor the gradient of a convex functional (its derivative is not self-adjoint), so Bang's inequality
new: But a numerical check, not reproduced here, shows that its derivative is in general not self-adjoint, so it is not the gradient of a functional on $H^2$; in particular, it is not the metric projection onto $sB_{H^\infty}$, which is the gradient of the convex functional $\frac12\|f\|_2^2-\frac12\operatorname{dist}(f,sB_{H^\infty})^2$. So Bang's inequality
```
The rest of the sentence ("$\Phi_B(f)-\Phi_B(f')\le\dots$ \cite[…]{Na} is not available for it.") is unchanged.

### Citation

No fix is required: all 12 entries and every cited statement were verified (see the details section). Two optional improvements:

| # | Location | Problem | Fix (optional) |
|---|---|---|---|
| C1 | [Ki2], line 670 | The DOI is missing (zbMATH 0607.42004). | Add the DOI. |
| C2 | [Bg], line 649 | The issue number is missing. | Add "no. 6". |

C1:
```
old: Ann. Inst. Fourier (Grenoble) \textbf{38} (1988), no.~2, 147--183.
new: Ann. Inst. Fourier (Grenoble) \textbf{38} (1988), no.~2, 147--183, \href{https://doi.org/10.5802/aif.1138}{doi:10.5802/aif.1138}.
```
C2:
```
old: Proc. Amer. Math. Soc. \textbf{2} (1951), 990--993,
new: Proc. Amer. Math. Soc. \textbf{2} (1951), no.~6, 990--993,
```

### Presentation (recommended, not blocking)

| # | Location | Problem | Fix |
|---|---|---|---|
| P1 | First use of U(𝕋): the quote at line 66; also line 155 and Remark 9.4 | U(𝕋) is never defined. | Insert the definition (Nazarov's own, source lines 714–718) at the start of line 68, right after `\end{quote}`. |
| P2 | §6, line 496 | The upper bound does not contain a_j, so the comparison "loses the factor" is only correct relative to a_j times the bound. | Reword. |
| P3 | Remark 7.2, line 555 | "that is" asserts an equivalence, but the exact threshold is p = π/arcsin(1/3) = 9.2444…, not 9.24. | Give the exact value. |
| P4 | §5, Steps 0–2 (lines 463–480) | b_j = (1−2θ)^{1/2}a_j/T_{k(j)} clashes with b_j = ‖ψ_j‖_* in §4 and with b = ‖ψ‖_* in Lemma 4.8, which line 478 uses in the same sentence. Also, k is both the scale index and the correction map k_λ (line 472). | Rename b_j → \tilde a_j in lines 463–480; optionally rename the scale index k → l. |
| P5 | Remark 9.5, line 618 | "Theorem 1.2 … in the form with \|Re⟨F,ψ_j⟩\|": that form is not in the statement of Theorem 1.2; it is proved at line 432 (Subsection 4.9). | Add a pointer to the proof. |
| P6 | §1.4, line 162 | "the cutoff height must be R ≍ β⁻²" is heuristic. | Point to Remark 9.2. |

P1, inserted at the start of line 68:
```
new: Here $U(\T)$ is the space of functions on $\T$ whose Fourier series converges uniformly, with the norm defined as the supremum of the $L^\infty$-norms of the partial sums (lines 714--718).
```
P2, line 496:
```
old: compared with the trivial upper bound $|\ip F{\psi_j}|\le\|F\|_\infty\nst{\psi_j}$, it loses the factor $2\nst{\psi_j}^3/(\pi K_0)$.
new: compared with $a_j$ times the trivial upper bound $|\ip F{\psi_j}|\le\|F\|_\infty\nst{\psi_j}\le\frac\pi2\nst{\psi_j}$, it loses the factor $2\nst{\psi_j}^3/(\pi K_0)$.
```
P3, line 555:
```
old: that is, for $2\le p\le9.24$.
new: that is, for $2\le p\le\pi/\arcsin(1/3)=9.244\ldots$.
```
P5, line 618:
```
old: in the form with $|\Re\ip F{\psi_j}|$, gives
new: in the form with $|\Re\ip F{\psi_j}|$ obtained in its proof (Section~\ref{sec:main}), gives
```
P6, line 162:
```
old: so the cutoff height must be $R\asymp\beta^{-2}$;
new: so we take the cutoff height $R\asymp\beta^{-2}$ (by Remark~\ref{rem:limits}, with only this information the test-function bound cannot be improved by more than a logarithm);
```

Test application of the fixes:
- Every `old:` string above occurs exactly once in `main.tex`.
- I applied all 16 replacements and the P1 insertion to a copy in `/tmp/audit1_hinf/fixed`; the paper itself was not touched.
- The copy compiles cleanly in three pdflatex passes: no warnings, no undefined references, no overfull or underfull boxes, 15 pp.

Not a problem (no change needed):
- Subsection 4.8 and Lemma 4.8 share the number 4.8, but both references say "Subsection~\ref{ssec:limit}", which is unambiguous.
- The text calls the theorem "de Leeuw, Kahane and Katznelson" while the bibliography lists the authors as de Leeuw, Katznelson, Kahane. Both are standard: the bibliography follows the original paper (zbMATH 0372.42004), and the text uses the usual name of the theorem.

---

## Details

### 1. Hygiene (check 5): PASS

- **md5.** Both values match `STATUS.md` line 23. They were rechecked at the end of the audit and are unchanged.
- **Compilation.** Three pdflatex passes in a /tmp copy (`/tmp/audit1_hinf`) give:
  - no LaTeX or package warnings;
  - no undefined references or citations;
  - no overfull or underfull boxes;
  - 15 pages.
- **Author.** Line 38 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. There is no `\address`, `\email` or `\thanks`.
- **PDF metadata.** `pdfauthor={Curated by Paata Ivanisvili}`, and the PDF Author field reads exactly that. Creator and Producer are empty.
- **[CP] entry.** It uses the same author string.
- **Acknowledgment.** The final acknowledgment (line 638) is exactly the prescribed sentence. Apart from that prescribed sentence, there are no company, product or AI-lab names in `main.tex`, the PDF text, `STATUS.md` or `code/`.
- **Script rerun.** `code/constants.py` reruns with byte-identical output. Its Remark 9.2 ratios are 0.0115–0.0483, and all asserts pass.

### 2. Proofs and constants (check 1): correct, apart from M1–M4

Independent recomputation (`code_audit1/check_audit1.py`):

| Quantity | Value |
|---|---|
| c₁ = π/4 − ½log 2 (= φ(1)) | 0.4388245731 |
| c₂ | 1.139407478 |
| K₀ | 90.45470161 |
| (π/2)K₀ | 142.085913 < 143 |
| 16√2c₂/e | 9.48461 > 9 |

The identities 4√2c₂/(eR) = b²/4 and 4(1 + 2c₂R₀) = K₀, with R₀ = 16√2c₂/e, hold exactly.

- **Lemma 2.1 (a)–(d).**
  - Duality: ‖ψ‖_* = dist_{L¹}(ψ̄, H¹₀), the predual L¹/H¹₀, and the norm is attained.
  - The same supremum is obtained over the unit ball of A, by dilation.
  - ‖ψ‖_* ≤ ‖ψ‖₁ ≤ ‖ψ‖₂.
- **Lemma 2.2** (reduction to H²).
- **Remark 2.3** (necessity of (N_β), also for A).
- **(F1) and (F2).**
- **Lemma 3.1 (i)–(v).**
  - φ' = arctan and φ(r) = r·arctan r − ½log(1+r²).
  - The radial Hessian has eigenvalues 1/(1+r²) and arctan(r)/r.
  - \|∇Φ\| < π/2.
- **Lemma 3.2 (i)–(iv).**
  - I is π/2-Lipschitz, convex and C¹.
  - The Bregman lower bound ∫\|g'−g\|²/(2(1+\|g\|²+\|g'\|²)).
  - I(g) ≤ ½ implies 𝒜(\|g\|) ≤ c₂.
- **Partial minimization, Lemma 4.2 (λ > 0).**
  - Strong convexity.
  - A Cauchy minimizing sequence, giving existence and uniqueness of k_λ(f).
  - The complex-subspace step.
  - The first-order condition P₋G = −λk, with ‖P₋G‖₂ = λ‖k‖₂ ≤ √λ‖f‖₂.
- **Lemma 4.3.** The splitting identity Ψ_λ(f) − Ψ_λ(f') = Re⟨F_λ, f−f'⟩ − B(g',g) − (λ/2)‖k'−k‖², re-derived term by term.
- **Lemma 4.4.** Sign maximization over {±1}ⁿ gives 2a_j ε̄_j Re⟨F_λ,ψ_j⟩ ≥ B(g'_j, g).
- **Lemma 4.5.** The Bregman term is tested on H^∞; the anti-analytic difference is orthogonal to τ ∈ H^∞. The Cauchy–Schwarz step with weight 1+V² is correct.
- **Lemmas 4.6–4.7.**
  - Outer test function: τ = ν_ψ O, \|O\| = min(1, R/V).
  - The three cases of the integral bounds; M > 1 on {√2M > R}.
  - ∫\|τ\|²(1+V²) ≤ 1 + 2c₂R and ‖O−1‖₂² ≤ 4√2c₂/(eR).
- **Lemma 4.8.**
  - R = 16√2c₂/(eb²) ≥ 9.48 ≥ √2.
  - ‖O−1‖² ≤ b²/4, so \|⟨τ,ψ⟩\| ≥ b/2.
  - ∫\|τ\|²(1+V²) ≤ (K₀/4)b⁻².
  - Conclusion: B ≥ t²b⁴/(2K₀).
- **Theorem 4.1 (λ → 0).**
  - \|G_i\| ≤ π/2 and ‖P₋G_i‖₂ ≤ λ_i^{1/2} → 0.
  - The weak L² limit F* lies in the closed convex set {\|G\| ≤ π/2} and satisfies P₋F* = 0, so F* ∈ H^∞ with ‖F*‖ ≤ π/2.
  - \|Re⟨F*,ψ_j⟩\| = lim\|Re⟨G_i,ψ_j⟩\|.
  - No analyticity is claimed at λ = 0. Line 302 and Remark 4.10 attribute boundedness and analyticity only to weak limits.
- **Lemma 4.9** (countable limit via weak compactness of C·B_{H^∞}).
- **Proof of Theorems 1.2 and 1.4** (line 432), including the real-part form.
- **Theorem 5.1 (disc algebra).** All steps are correct, and Theorem 1.3 follows as θ, η → 0:
  - r ↦ ‖D_rψ‖_* is nondecreasing and tends to ‖ψ‖_*;
  - k(j) is well defined;
  - Σb_j² ≤ 1;
  - Θ is continuous on {±1}^J;
  - the series H_λ converges;
  - Lemma 4.8 applies at scales k ≥ k(j), with t = 2ε̄_jb_j;
  - there is a diagonal subsequence λ_i → 0 at every scale;
  - H ∈ A, by norm convergence of Σw_k D_{r_k} G_*^{(k)};
  - the limit of ⟨H_i,ψ_j⟩ follows by dominated convergence.
- **Proposition 7.1 / 1.6.**
  - Complex L^∞ with πβ⁻²; P₊; the Garsia-norm orthogonal decomposition; the (H¹)* bound.
  - Hollenbeck–Verbitsky gives 1/sin(π/p), and sin(π/p) ≥ 2/p for p ≥ 2.
- **Remark 7.2.** Fatou closedness and the weak limit are correct; for the 9.24 threshold see P3.
- **Proposition 1.7.**
  - (a) Schwarz–Pick gives (1+√5)/(2√2) = 1.1441228.
  - (b) Correct for n ≥ 2: (N_β) with β = n^{-1/2} by testing with 1 and z, Nazarov's sign argument giving \|x\| ≥ √2n/π, and (1+iz)/√2 with norm √2. Fix M1 covers n = 1.
  - (c) Ball's theorem in 𝒫_k, plus compactness for infinite J.

### 3. Real-part form (check 2): PASS

The theorems in §1 are stated with \|⟨F,ψ_j⟩\| ≥ a_j. The stronger form \|Re⟨F,ψ_j⟩\| ≥ a_j is actually proved:
- Theorem 4.1 (line 272);
- Lemma 4.9 (line 424);
- the proof of Theorems 1.2 and 1.4 (line 432: "even with \|Re⟨F,ψ_j⟩\| in place of \|⟨F,ψ_j⟩\|");
- Theorem 5.1 (line 452).

Remark 9.5 uses this form legitimately (P5 only adds a pointer).

### 4. Items beyond the verified list (check 3)

| Item | Verdict |
|---|---|
| Remark 9.2 (limits of the Bregman estimate) | **Fully proved.** I re-derived every inequality: the Szegő-kernel example; Q ≤ (1+2H²)^{−ω}; 1−ω ≤ (1−r²)/(4rℓ) < 1/L; ℓ < 0.24; ℓ^{−2/L} ≤ e²; ε ≤ b² ≤ 2ε; 2e²π² = 145.85 < 146. The scope is honest ("for such data"; "We do not know whether functions like u can occur as minimizers"), and the numerics are labelled. |
| Remark 9.5 (Ball's question) | **Proved**, given Bourgain's theorem (source verified, §6 below). The real dual of Z = L¹/H¹₀ is H^∞ via Re∫Fu. z_j = ψ̄_j + H¹₀ are unit vectors with an upper 2-estimate with constant 1 (real coefficients, as in Ball's setting). The strict inequality \|φ(z_j)\| > w_j comes from rescaling by 143/142.086 = 1.0064. The open part is stated as open. |
| Remark 6.2 (L¹ condition) | **Proved:** Kolmogorov weak (1,1); ∫min(1, κ/s, 1/s²) = 2κ(1+log(1/κ)); δ ≳ β/log(e/β). The only slip is the conjugation typo (M3). |
| Corollary 1.5 | **Proved** for countable J (M4). |
| Real-part strengthening | **Proved** (§3 above). |
| Remark 6.1 (a)–(c) | **Proved or correctly cited.** Normalized reproducing kernels are trivial. The Kislyakov attribution in (c) is verified (§6). |
| Remark 4.11 (77.47, 121.7β⁻⁴) | **Not proved in the paper**, so it must be reworded (S1). It does match blind_reconstruction H3: K = 77.465305, (π/2)K = 121.68222, and the Appendix numerics (max\|F\| ≤ 1.44, ratio 92). |
| Remark 9.3 (conditional exponent 2) | **Correct as a conditional statement.** "We do not know whether such an S exists." |
| Remark 9.4 (U(𝕋)) | **Discussion only; honest.** P1 adds the missing definition. |
| §1.5 items (2), (3) | **Heuristic.** Must be labelled (S2, S3). |
| §1.6, "Proposition 1.6 is known in substance … improves the constant from 3π to π" | **Acceptable.** The 3π derivation (realification on 𝕋×{1,2} plus Nazarov's p = ∞ theorem) is in the verified record (constructor_A Prop. 1.3; audit_hostile; blind H4). |
| Appendix A | **Labelled** "evidence only; no statement of the paper depends on them". Every number matches its source file (constructor_A §6.1/§6.3, audit_hostile §5.1/§5.2, blind §5). The paragraph "Pipeline at λ = 0" concerns the discrete finite-dimensional analogue, where the infimum is attained, and is labelled as such. |

### 5. Scope and interpretations (check 4): PASS (after S1–S3)

- **SOLVED.** The abstract, §1.3 "Scope" and §9 state an affirmative answer with a uniform constant.
- **Open exponent.** It is stated as open, with 1.144β⁻¹ < C_*(β) < 143β⁻⁴ (Problem 9.1).
- **No exponent-2 reading.** There is no sentence suggesting exponent 2. Remark 9.3 is explicitly conditional, and the Appendix numerics are evidence only.
- **H^p bounds** show their p-dependence:
  - Prop. 1.6: πβ⁻²/sin(π/p) ≤ (p/2)πβ⁻².
  - Line 141 and Remark 7.2: "not uniform in p … we do not prove that 3πβ⁻² is an admissible constant".
- **Interpretations (A1)–(A7)** are faithful to Nazarov's text:

  | Interpretation | Source support |
  |---|---|
  | (A1) real-coefficient Bessel condition | src 303–306; complex Bessel ⇒ (B_ℝ) ⇒ complex with √2 |
  | (A2) sesquilinear pairing | the bilinear pairing ∫Fψ_j dm = F(0)ψ_j(0) is degenerate on H² |
  | (A3) ‖ψ_j‖_{X*} ≥ β | src 313–321 |
  | (A4) "large" and C-large | src 48–53 and 58–68; [CP, Lemma 2.1], whose proof uses only linearity of F ↦ ⟨F,ψ_j⟩ and so applies to complex coefficients |
  | (A5)–(A7) | correct |

  The quoted question (src 888–897) is verbatim.
- **Novelty is hedged.** "As far as we can tell …"; Kislyakov 1981 is credited for ψ_j = z^j; Proposition 1.6 is "known in substance"; the ingredients are called classical.
- **U(𝕋)** is explicitly not addressed.

### 6. References (check 4b): PASS

Sources used:
- DOI registry metadata;
- zbMATH Open;
- arXiv;
- the open-access Numdam copy of [Ki2];
- the archived files cited in the paper.

All downloads were saved under `/tmp/audit1_hinf` only.

| Entry | Checked against | Result |
|---|---|---|
| [Ba1] Ball, *The complex plank problem*, BLMS 33 (2001), no. 4, 433–442 | DOI 10.1017/S002460930100813X; zbMATH 1030.46008 | ✓. The statement used in the proof of Prop. 1.7(c) (unit vectors v_j, t_j ≥ 0, Σt_j² = 1 ⇒ unit w with \|⟨w,v_j⟩\| ≥ t_j) is the reviewed theorem. |
| [Ba2] Ball, *Convex geometry and functional analysis*, Handbook GBS Vol. I (2001), 161–194 | DOI 10.1016/S1874-5849(01)80006-1 (pp. 161–194, 2001); the archived URL in the entry returns HTTP 200 (40-page PDF) | ✓. §3.4 "Related results and open problems" contains the question as used in Remark 9.5 and [CP, §6], including "A natural guess would be 'Spaces of cotype 2.'" |
| [Bg] Bang, PAMS 2 (1951), 990–993 | DOI 10.1090/S0002-9939-1951-0046672-4 | ✓ (issue no. 6 is optional, C2) |
| [Bo] Bourgain, Acta Math. 152 (1984), 1–48 | DOI 10.1007/BF02392189; abstract of Pisier, arXiv:math/9201228: "This implies Bourgain's result that L_1/H^1 is of cotype 2." | ✓. L¹/H¹ ≅ L¹/H¹₀ (codimension one), and cotype 2 passes to the underlying real space. |
| [CP] companion preprint | `paper/large-spaces/main.pdf` | ✓. The title matches. Lemma 2.1 ("a large normed space X is C-large for some C") and §6 "A question of K. Ball" are as cited. |
| [dLKK] C. R. Acad. Sci. Paris Sér. A 285 (1977), no. 16, A1001–A1003 | zbMATH 0372.42004 (author order de Leeuw, Katznelson, Kahane); [Ki2] bibliography (N° 16) | ✓ |
| [Ga] Garnett, GTM 236, revised 1st ed., 2007 | DOI 10.1007/0-387-49763-3 | ✓. The chapter pointers are the standard locations: II (outer functions), III (Kolmogorov's weak-type theorem), IV (duality), VI (BMO / Garsia norm). |
| [HV] JFA 175 (2000), no. 2, 370–392 | DOI 10.1006/jfan.2000.3616 | ✓. The norm 1/sin(π/p) of P₊ is their theorem. |
| [Ki1] Trudy MIAN 155 (1981), 77–94; Zbl 0506.42006 | zbMATH 0506.42006: title, journal, pages. Content: the introduction of [Ki2], whose ref. [7] is this paper, says "It was proved in [7] … that if a_n = 0 for n < 0 then the function f … can be chosen in such a way that its Fourier coefficients corresponding to the negative integers vanish", i.e. ℤ₊ is C(𝕋)-massive with ‖f‖ ≤ K‖a‖₂. | ✓. This is exactly the disc-algebra statement attributed in §1.6 and Remark 6.1(c). |
| [Ki2] Ann. Inst. Fourier 38 (1988), no. 2, 147–183 | zbMATH 0607.42004; Numdam AIF_1988__38_2_147_0; DOI 10.5802/aif.1138 | ✓. The review confirms majorization of ℓ² sequences by \|f̂\| for continuous f with spectrum in E, for many E (the DOI is optional, C1). |
| [Na] Algebra i Analiz 9 (1997), no. 2, 272–287; St. Petersburg Math. J. 9 (1998), no. 2, 407–419 | zbMATH 0908.42002; the archived coe.tex URL returns HTTP 200 with md5 c3402904982be7cf9e50b36405998875, identical to `data/pdf/arch_coe.tex` | ✓. Every quote and line locator is verbatim and correct (list below). |
| [Ve] BLMS 58 (2026), no. 1, e70230; arXiv:2203.05540 | DOI 10.1112/blms.70230 (online 9 Nov 2025, print Jan 2026); arXiv v1 10 Mar 2022, v2 22 Oct 2025; v2 source | ✓. In v2, §5.3 "Applications in harmonic analysis" presents Nazarov's theorem. Neither "Hardy", H^∞ nor Kislyakov occurs anywhere in the survey. |
| Gluskin, Kashin | not cited by the paper, and not mentioned in Nazarov's coe.tex | Nothing to check; no omission. |

Nazarov locators verified in coe.tex:
- Part 1: 48–53, 58–68, 205–248 (quote at 247–248), 288–295.
- Part 2: 303–306, 313–321, 326–334, 335–370, 353–370.
- Part 3: 518–620 (functional at 518–523), 524–538, 621–709, 639–709.
- Part 5: 888–897.
- The U(𝕋) definition, needed for P1, is at 714–718.

No invented references were found.

### 7. Audit scripts (`paper/hinf-large/code_audit1/`, 12 KB, single-threaded)

- `check_audit1.py` (pure Python) checks:
  - the constants in §2 above, and the blind K = 77.465305 with (π/2)K = 121.68222;
  - (1+√5)/(2√2) = 1.1441228;
  - p* = π/arcsin(1/3) = 9.24441;
  - the Remark 9.5 margin 143/((π/2)K₀) = 1.00643;
  - the Gram eigenvalues of the Prop. 1.7(b) system: (B_ℝ) fails for n = 1 and holds for n = 2,…,8.
- `analytic_truncation_symmetry.py` (numpy FFT, 1 thread) tests S3:
  - Setup: T(f) = f·O_f with \|O_f\| = min(1, s/\|f\|), on a 4096-point grid, at f = 1.2 + 0.9z + 0.4iz² with s = 1 (\|f\| > s on 76% of 𝕋).
  - Result: for random analytic polynomials h and k, Re⟨DT h, k⟩ and Re⟨h, DT k⟩ differ by up to 154% in relative terms (sometimes with opposite signs).
  - Control: where \|f\| < s everywhere, the asymmetry is 1.6·10⁻¹³.

---

## Re-review of revision 1

**VERDICT: PASS** (paper auditor 1, 2026-12-08, 02:45 UTC). No required fix remains.

One typographical regression was introduced; it is non-blocking (see "Other changes" below).

What was reviewed:
- `main.tex`, md5 35372423875ff14f355fbd6e0308062b, 679 lines;
- `main.pdf`, md5 8abef5bca30b4ecd47936b904e8122f9, 15 pp.;
- `REVISIONS.md`.

Method:
- I diffed the revised source, line by line and word by word, against my saved copy of the audited version (md5 27a3b64e…, re-verified).
- There are 32 changed regions, covering 35 lines of the audited version and 34 of revision 1. Every change is listed in `REVISIONS.md`, except the one regression noted below.
- `AUDIT_paper_2.md` was not opened.
- Work files are in `/tmp/hinf_paper1_rereview_RNRYjf`. That is a fresh directory, because another process reused the name `/tmp/audit1_rev1`.

### Required fixes of this audit: all correctly applied

| Fix | Revised text | Check |
|---|---|---|
| M1 | Prop. 1.7(b) reads "…, $1\le j\le n$, with $n\ge2$, satisfies $(B_\R)$ …". In the proof, "(for $n=1$ it is obvious)" is deleted. | ✓ The proof already uses n ≥ 2 for Σu_ju_jᵀ = (n/2)I. |
| M2 | (4.2) now carries "(1≤j≤n, a_jb_j>0)." and is followed by "For $j$ with $a_jb_j=0$ we use only the trivial inequality $\lvert\Re\ip{F_\lambda}{\psi_j}\rvert\ge0=a_jb_j^4/K_0$." | ✓ The final limit sentence (\|Re⟨F*,ψ_j⟩\| ≥ a_jb_j⁴/K₀) is now justified for every j. |
| M3 | Remark 6.2 reads "$\overline{\hat\psi(n)}=\ip{z^n}\psi=0$ for all $n\ge0$, that is, $\psi=0$". | ✓ Correct, since ψ ∈ H²; and ψ ≠ 0 because ‖ψ‖₁ ≥ β. |
| M4 | Corollary 1.5 begins "Let $J$ be a countable set and let $\{\psi_j\}_{j\in J}$ …". | ✓ |
| S1 | Remark 4.11 has my text, with the final sentence strengthened to "Since the argument is not reproduced and we have not verified it in full, these constants are not claimed in this paper, and nothing in the paper depends on them." The Appendix paragraph on the variant adds "which is not proved in this paper". | ✓ The constants 77.47 and 121.7 are worded as unproved, and Theorem 1.3 has "every C > …". |
| S2 | §1.5 item (2) now has both of my replacement texts. | ✓ |
| S3 | §1.5 item (3) has my text. | ✓ The characterization of P_B as the gradient of ½‖f‖² − ½dist(f,B)² is correct. |

### Other changes: no error introduced

- **Abstract.** It now speaks of "corrections by anti-analytic functions obtained from a regularized partial minimization, so that the gradient stays bounded and becomes analytic in the limit as the regularization is removed".
  - This matches §4: \|G\| ≤ π/2 for every λ > 0, and the weak limits as λ → 0 lie in H^∞.
  - No λ = 0 minimizer is presupposed.
  - The numbers 143, 91 and 1.144 are unchanged.
- **Appendix A, "Pipeline at λ = 0 (discrete model only)".** It is correctly labelled. "No negative discrete frequencies" is the discrete first-order condition, and the paragraph points to Remark 4.10. All numbers are unchanged.
- **Real-part sentence after Theorem 1.4.** The sentence is "The proofs give Theorems 1.2–1.4 in a stronger real-part form … (Theorems 4.1 and 5.1); this form is used in Remark 9.5." It is true:
  - for Theorems 1.2 and 1.4, by line 432 (Theorem 4.1 together with Lemma 4.9);
  - for Theorem 1.3, by Theorem 5.1.
  The next sentence, "Together with the necessity of (N_β), Theorems 1.2 and 1.3 give a characterization", is also correct.
- **Bibliographic identifiers.** All are correct, and the links compile:
  - [Ba2]: doi:10.1016/S1874-5849(01)80006-1, checked against DOI metadata (pp. 161–194, 2001);
  - [Bg]: no. 6;
  - [Bo]: Zbl 0574.46039, checked now on zbMATH (Bourgain, Acta Math. 152, 1–48);
  - [dLKK]: Zbl 0372.42004;
  - [Ki2]: doi:10.5802/aif.1138;
  - [Na]: Zbl 0908.42002.
- **Optional items taken.**
  - These are correct as worded: P1 (the U(𝕋) definition, after the quotation), P2, P3, P5, P6.
  - P4: the rename b_j → ã_j is complete in Steps 0–2 of the proof of Theorem 5.1 (lines 463–480). No stale b_j is left, and every inequality is unchanged after the rename (e.g. ã_jT_{k(j)} = (1−2θ)^{1/2}a_j).
  - §1.6: the realification (√2 Re ψ_j, √2 Im ψ_j) on 𝕋×{1,2} is correct. With the uniform probability measure on {1,2} it preserves (B_ℝ), has L¹ norms ≥ β/√2, and gives 3πβ⁻². This agrees with the verified record.
  - Prop. 1.7(a): the pointer to `code/constants.py` is deleted.
- **Typographical regression (non-blocking).** The deletion in the proof of Prop. 1.7(a) also removed the blank line that separated parts (a) and (b), so "(b) Let $u_j=\dots$" now runs on in the same paragraph as (a) in the PDF. No content changes.
  - Fix: insert an empty line between lines 561 and 562 of revision 1, before `(b) Let $u_j=(\cos\alpha_j,\sin\alpha_j)\in\R^2$.`.

### Nothing else changed

- No theorem, lemma or proposition statement changed outside M1 and M4.
- No constant changed.
- The theorem and section numbering is unchanged: all 51 labels have the same numbers in the two builds, and only some page positions shift.
- The author line, `\hypersetup` (PDF metadata) and the acknowledgment line are byte-identical to the audited version, and no names were introduced.

### Build and md5

- **Build.** A /tmp copy of the revised `main.tex` was compiled with four pdflatex passes:
  - no LaTeX or package warnings;
  - no undefined references or citations;
  - no overfull or underfull boxes;
  - 15 pp., PDF Author "Curated by Paata Ivanisvili".
- **Shipped PDF.** Its extracted text is identical to that of this build, so `main.pdf` was built from this `main.tex`.
- **md5.** The values for revision 1 in `STATUS.md` (line 23) and in `REVISIONS.md` match the files.

---

## Confirmation of revision 2

**VERDICT: PASS** (paper auditor 1, 2026-12-08, 02:46 UTC).

**Only the two declared changes.** `git diff 55bfce5 -- paper/hinf-large/main.tex` was run read-only; commit 55bfce5 holds revision 1, with `main.tex` md5 35372423…. It shows exactly two hunks:
1. The proof of Proposition 1.7 gets an empty line before "(b) Let $u_j=\dots$". This restores the paragraph break; the text is unchanged.
2. In Remark 4.11, a word-level diff shows only "gives" → "would give", twice: "would give a smaller constant" and "That argument would give the constant". Nothing else in the remark changed.

No other line differs, so no statement, proof or constant changed.

**Build.** A copy in `/tmp/hinf_paper1_rev2_WSNIfs` (`main.tex` md5 df07c301…) was compiled with four pdflatex passes:
- no warnings;
- no undefined references;
- no overfull or underfull boxes;
- 15 pp., PDF Author "Curated by Paata Ivanisvili".

The shipped `main.pdf` has extracted text identical to this build. Part (b) now starts its own paragraph.

**md5.** The revision-2 values in `STATUS.md` (lines 24–25) and `REVISIONS.md` match the files: `main.tex` df07c301bc917646a219f4cb878d718e (680 lines) and `main.pdf` 7eb603f0c08e91eb52ebacb10092415d.
