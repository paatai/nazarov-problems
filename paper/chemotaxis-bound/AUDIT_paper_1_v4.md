# Paper audit 1 — version 4 of `paper/chemotaxis-bound/`

Audited: `main.tex` md5 `192361144ae937205873ca1946e4f400` (commit `d8871b2b`); working-tree `main.pdf` md5
`586945d6c2b1d78b2634352c11829611`, 36 pages, text identical (pdftotext) to a fresh build of this `main.tex`.
Change against version 3: `git diff e492dcb8 d8871b2b -- paper/chemotaxis-bound/main.tex`.
Sources: `STATUS.md` (section "Version 4"), and in `targets/chemotaxis-bound/`: `constructor_D.md`, `audit_hostile_D.md`,
`blind_statements_D.md`, `blind_reconstruction_D.md`, `AUDIT.md` (coordinator's verdict, fourth pass); for the question on
Lemma 8.16 also `blind_reconstruction_C.md` and `constructor_C.md`.
Script: `code_audit1_v4/check_v4.py`, output `code_audit1_v4/check_v4_out.txt` (ALL CHECKS PASSED).

## Verdict: PASS WITH FIXES

The mathematics of Section 9 is correct, and every proof in it is complete. I checked every inequality, quantifier and
cited hypothesis of Lemma 9.1 (including the writer's own measurability argument), Lemma 9.2, Theorem 9.3, Theorem K,
Lemma 9.4, Theorem L, Corollary M, Remark 9.6, Corollary 9.7, the additions to Remark 5.2 and Remark 12.8. In the proof of
Theorem L, the near-field step (from the write-up) and the far-field steps (from the blind reconstruction) fit together.
Their start regions cover every start z ≠ 0, the hypotheses match, and there is no circularity. All seven hostile
fixes F1–F7 are applied. (M2D) is presented as false, and the two conditional statements are marked as such.

Four required fixes:

- **R1.** The remark after Lemma 9.1 contains a false sentence: for s = 0 < t the inequality does not fail.
- **R2.** In the introduction, the angle is a Brownian motion run with the clock 2𝒜_t, not 𝒜_t.
- **R3.** The abstract states the general-data bound without γ ≥ 100. As written it is false for small γ.
- **R4.** The sentence on the use of Lemma 8.16 claims more than the checks support.
  - The weak form A(γ) ≤ Cγ^{1/2} is **not** covered by two passes at levels a < 1 < r_0, and Steps 5(c) and 5(d) of the
    proof of Theorem L use exactly those levels.
  - The gap is easy to close. There the density bound enters only through √(Ap) with p ≤ e^{−r_0²/21}, so the cruder
    bound M̄ ≤ 0.0915γ², which was checked by two passes, suffices.
  - Variant A (recommended) adds this as a short ‡ paragraph and rewrites the sentence; Theorem L and Corollary M then
    need no dagger. Variant B marks Theorem L and Corollary M with †.

Each fix is given as an exact Old/New pair below. Each Old occurs exactly once in `main.tex`, and still exactly once when
the fixes are applied in the order listed. Four copies were built in fresh directories under `/tmp`, with four pdflatex
passes each: `main.tex` itself, R1–R3 with variant A, R1–R3 with variant B, and variant A together with the optional
suggestions O1–O6. Every build gave 0 errors, 0 warnings, no undefined references, no bad boxes and no "??"; the page
counts were 36, 36, 36 and 37. I read the patched passages in the `pdftotext` output.

## Decision on the dependence on Lemma 8.16

**The weak form is not covered by two passes as a whole.** The proof of Lemma 8.16 has three cases:

| case | argument | checked by |
|---|---|---|
| (i) a < 1, r_0 ≤ 1 | Proposition 8.12, absolute-constant form | two passes: the third-pass blind proved it for a ∈ [r_1, 1), r_0 ∈ (a, 1], with a constant ≤ 570 |
| (ii) a ≥ 1 | Corollary 8.7(b), from Theorem J | two passes: the third-pass blind's Step 2 derives exactly this |
| (iii) a < 1 < r_0 | τ_a = τ_1 + σ, Corollary 8.7(a) for τ_1, Proposition 8.12 at r_0 = 1 for σ | one pass, audit C only |

In case (iii) the third-pass blind used the same decomposition, but only to bound J = E[(t − τ_a)^{−1/2}; τ_a < t] (its
Step 5(ii)), not a density. The fourth-pass blind took constructor C's Lemma 4.5 (= Lemma 8.16) as a black box (its BB6),
and audit D listed it as a cited result. All three fourth-pass documents (audit D, blind D, `AUDIT.md`) reasoned that
"the blind's ≤ 570 gives Cγ^{1/2}". That is true for case (i) only. The value 51.4 is not the issue; the issue is the
case-(iii) argument, which is correct (I re-checked it) but was checked by one pass.

**Where Theorem L uses which case.** Throughout Steps 2–6, r_0 > 4γ^{1/2} ≥ 40.

- Step 5(b) uses levels r ≥ r_0/4 > 10. This is case (ii).
- Step 5(c) uses levels r ∈ [a_1, r_0/4). This is case (ii) for r ≥ 1 and case (iii) for r < 1.
- Step 5(d) uses the level a_1 < 1 < r_0. This is case (iii).
- Case (i) is never used.

So the paper's sentence ("only in the form A(γ) ≤ Cγ^{1/2} …, which does not depend on the value 51.4") does not
establish two-pass status.

**The dependence is removable.** In (c) and (d), Lemma 8.16 enters only through Lemma 9.4, as the term 2√(Ap) with
p ≤ e^{−r_0²/21}.

- The first step of the proof of Proposition 8.12 holds for every a ≥ r_1 and r_0 > a, since Lemmas 8.9 and 8.10 are
  stated for every a ≥ r_1. That step is the Markov property at t − ℓ, then Lemma 8.9 at R_{t−ℓ} > a, then Lemma 8.10.
  It gives a density ≤ M̄ ≤ 0.0915γ² for τ_a under P_{r_0} on [1/4, ∞).
- The third-pass blind re-derived this bound for every a ≥ r_1 (its Step 3, display (4.2)), so it is two-pass.
- With √M̄ ≤ 0.3025γ and γ < r_0²/16:
  - (c) becomes 1.8r_0(24e^{−r_0²/21} + 0.214r_0²e^{−r_0²/42});
  - (d) becomes 1.8e^{1/4}r_0(52.1e^{−r_0²/21} + 0.322r_0²e^{−r_0²/42}).
  - Both are ≤ 0.75·r_0³e^{−r_0²/42}, and at most 1.4·10⁻¹² for r_0 ≥ 40 (`check_v4.py`, part 2).
- So (1 + √π r_0)D_2(r_0, r) is bounded by an absolute constant there, better than the C γ^{1/4} needed.
- Remark 9.6 (‡, 1 < T ≤ 2) uses the density bound on [T − 1/2, T) ⊂ [1/2, ∞), which is also covered by M̄.

**What the paper must say.** Either:

- **(A, recommended)** add the ‡ paragraph R4b after Step 5 and rewrite the credits sentence as in R4a. Theorem L and
  Corollary M then carry no marker. The credits then state which part of Lemma 8.16 is one-pass, and that the proofs of
  Theorem L and Corollary M avoid it; they still use (22) = (eq:globalkernel), whose statement the third-pass blind proved
  independently.
- **(B)** keep the proof, and mark Theorem L and Corollary M with † (pairs B1–B3), with the reason in the credits. This
  would put the first marker into the introduction's main statements.

In either variant the results built on Theorem L need no new marker: Corollary 9.7 is already marked †, and the
1 < T ≤ 2 part of Remark 9.6 is already marked ‡.

Theorem K does not use Lemma 8.16. It uses only (eq:Kgamma), that is, the statement of (eq:globalkernel), which is
two-pass. It needs no marker.

## Required fixes

**R1. Remark after Lemma 9.1 (line 1215).**

Take 0 = s < t, with the convention 0·∞ = 0. The right side is +∞ unless ∫f(R_t e^{iθ})dθ = 0 a.s. In that case the
right side is 0, but the left side is ≤ E[(ϑ(𝒜_t)/2π)∫f(R_t e^{iθ})dθ] = 0 too, because 𝒜_t > 0 for t > 0. So the
inequality holds. It fails only at t = s = 0, which is what the fourth-pass blind found (its §1.4). The paper's choice
s > 0 is fine; the sentence is false.

Old:
```
For $s=0$ the inequality fails, since $\vartheta(\cA_0)=\vartheta(0)=\infty$, and with the convention $0\cdot\infty=0$ it fails at $t=s=0$ for $f=\one_{\{x\}}$.
```
New:
```
For $s=0$ the right side contains $\vartheta(\cA_0)=\vartheta(0)=\infty$. With the convention $0\cdot\infty=0$ the inequality still holds for $s=0<t$, since $w_{\cA_t}\le\vartheta(\cA_t)/(2\pi)<\infty$, but it fails at $t=s=0$ for $f=\one_{\{x\}}$.
```

**R2. Introduction, §1.7 (line 328).**

Lemma 9.1 gives Θ_t − θ_x ~ N(0, 2𝒜_t) given the radial path (dΘ = √2R^{−1}dβ′), that is, a standard Brownian motion
at the time 2𝒜_t.

Old:
```
given the radial path, the angle is a Brownian motion run with the clock $\cA_t=\int_0^t|X_u|^{-2}\,du$.
```
New:
```
given the radial path, the angle is a Brownian motion run with the clock $2\cA_t$, where $\cA_t:=\int_0^t|X_u|^{-2}\,du$.
```

**R3. Abstract (line 49).**

As γ → 0 the flow tends to the heat flow, and ‖P_2‖_{1→∞} → 1/(8π), which is not ≤ Cγ^{3/4}. Theorems K and L assume
γ ≥ 100 and t ≥ 2. The new wording also puts the disk bound under "t ≥ 2"; until now its time range was left implicit.

Old:
```
For general data we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for $t\ge2$,
```
New:
```
For general data, $\gamma\ge100$ and $t\ge2$ we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$,
```

**R4. Dependence on Lemma 8.16 (variant A, recommended): R4a and R4b together.**

R4a, credits (§1.10, line 347):

Old:
```
The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya}, as do both checks of the fourth pass, but only in the form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$, which does not depend on the value $51.4$.
```
New:
```
The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya}, as do both checks of the fourth pass, but only in the form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$, which does not depend on the value $51.4$. For levels $a\ge1$ this form is Corollary~\ref{cor:arrivaldensity}(b), which was checked by two passes; for levels $a<1<r_0$ its proof uses the decomposition $\tau_a=\tau_1+\sigma$, which only the audit of the third pass checked. The proof of Theorem~\ref{thm:L} uses such levels only in Steps~5(c) and~5(d), where a cruder bound from Lemmas~\ref{lem:Girsanov} and~\ref{lem:lag} suffices (the paragraph marked~\newinpaper{} after Step~5). With it, the proofs of Theorem~\ref{thm:L} and Corollary~\ref{cor:M} use no statement marked~\onepass; they use~\eqref{eq:globalkernel}, whose proof uses Lemma~\ref{lem:densitya} but whose statement was proved independently by the blind reconstruction of the third pass.
```

R4b, proof of Theorem L, end of Step 5 (lines 1291–1292). Old (two lines, with the final line break):
```
As in (c), $(1+\sqrt\pi r_0)D_2(r_0,r)\le C\gamma^{1/4}$.
\end{enumerate}
```
New (three lines, with the final line break):
```
As in (c), $(1+\sqrt\pi r_0)D_2(r_0,r)\le C\gamma^{1/4}$.
\end{enumerate}
\newinpaper{} In (b)--(d), Lemma~\ref{lem:densitya} is used at levels $a\ge1$, where it is Corollary~\ref{cor:arrivaldensity}(b), and, in (c) and (d), at levels $a\in[a_1,1)$. For the latter a cruder bound suffices: as in the first step of the proof of Proposition~\ref{prop:iii}, which uses only the Markov property and Lemmas~\ref{lem:Girsanov} and~\ref{lem:lag} and holds for every $a\ge r_1$ and $r_0>a$, the law of $\tau_a$ under $\P_{r_0}$, restricted to $[\frac14,\infty)$, has a density at most $\bar M\le0.0915\gamma^2$. With $\bar M$ in place of $A$, and $\gamma<r_0^2/16$, the bounds in (c) and (d) become at most $Cr_0^3e^{-r_0^2/42}\le C'$ with absolute constants.
```

**R4, variant B (alternative to R4a and R4b): B1–B3 together.**

B1: Old = the Old of R4a. New:
```
The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya}, as do both checks of the fourth pass, but only in the form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$, which does not depend on the value $51.4$. For levels $a\ge1$ this form is Corollary~\ref{cor:arrivaldensity}(b), which was checked by two passes; for levels $a<1<r_0$, which Steps~5(c) and~5(d) of the proof of Theorem~\ref{thm:L} use, its proof uses the decomposition $\tau_a=\tau_1+\sigma$, which only the audit of the third pass checked. Theorem~\ref{thm:L} and Corollary~\ref{cor:M} are therefore marked~\onepass{} (the lower bound in Corollary~\ref{cor:M} is Corollary~\ref{cor:B}(a)).
```
B2 (Theorem L). Old:
```
There is an absolute constant $C$ such that $\|P_t\|_{1\to\infty}\le C\gamma^{3/4}$ for all $\gamma\ge100$ and $t\ge2$.
```
New:
```
\onepass{} There is an absolute constant $C$ such that $\|P_t\|_{1\to\infty}\le C\gamma^{3/4}$ for all $\gamma\ge100$ and $t\ge2$.
```
B3 (Corollary M; two lines). Old:
```
\begin{maincor}\label{cor:M}
Let $N(\gamma,T)
```
New:
```
\begin{maincor}\label{cor:M}
\onepass{} Let $N(\gamma,T)
```

## What was verified

**Build and formalities.** I ran four pdflatex passes in fresh directories (`/tmp/audit1v4_build`, and the four builds
of the script).

- The final pass has 0 errors and 0 warnings, with no undefined references or citations, no "??" in the PDF text, no
  overfull or underfull boxes, and 36 pages. The PDF author is "Curated by Paata Ivanisvili", and the creator and
  producer fields are empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 43) and `pdfauthor={Curated by Paata Ivanisvili}` (line 6)
  are present.
- The prescribed acknowledgment sentence (owner directive in `targets/ROLES.md`) occurs exactly once, verbatim
  (line 1530), and the two names in it occur nowhere else.
- There are no e-mails, affiliations, `\thanks`, `\address`, `http` or `\url`. The text contains only arXiv identifiers
  (as in version 3), a `\nolinkurl` path to the code directory, and "NIST" in the DLMF title.
- I checked the new references [Ga] (Z. Wahrscheinlichkeitstheorie verw. Gebiete 1 (1963) 359–378) and [PR] (Contemp.
  Math. 73 (1988) 237–262) against zbMATH, MathSciNet and the author's list. Both are correct.

**Section 9 preamble.** e^{−l²a} ≤ ∫_{l−1}^{l}e^{−w²a}dw gives ϑ(a) ≤ 1 + √(π/a), and ϑ is decreasing. (eq:Kgamma)
follows from (eq:globalkernel), since 2π·10.7 = 67.23 ≥ 66.9, 2π·9.7 = 60.95 ≥ 60.9 and 2π·320 = 640π. Also
k_γ ≤ 101.2γ^{1/4} for γ ≥ 100 (320/100^{1/4} = 101.19).

**Lemma 9.1.**

- *Measurability (the writer's own argument): correct.*
  - b_n is bounded and Lipschitz, so R^n is a strong solution adapted to the completed filtration of β (RY IX.2), and
    a fixed functional of (|x|, β).
  - Up to the exit time σ_n of R from (1/n, n), both processes solve the same equation driven by the same β. The noise
    terms cancel, and pathwise Gronwall gives R = R^n on [0, σ_n]; that R^n may leave (1/n, n) later is irrelevant.
  - σ_n → ∞ because R does not hit 0 (Lemma 2.1(f), hostile fix F4) and does not explode (Lemma 2.1(a)).
  - Hence R and 𝒜 are 𝒢_0-measurable, and their law depends only on |x|.
- *Conditional law: correct.*
  - β′ is a (𝒢_t)-Brownian motion by independence, and R^{−1} is continuous and 𝒢_0-measurable.
  - The stochastic integral is the same in both filtrations (Riemann sums, RY IV.2).
  - exp(iλ(Θ_u − θ_x) + λ²𝒜_u) is a (𝒢_u)-local martingale. Multiplied by 1{𝒜_t ≤ K} ∈ 𝒢_0 and stopped at t, it is
    bounded by e^{λ²K}, hence a martingale. Letting K → ∞ gives the conditional characteristic function. The passage
    from it to a conditional law is standard (optional O5).
- *The formula: correct.* Disintegration over 𝒢_0 gives the identity. The wrapped normal has Fourier coefficients
  e^{−l²a} > 0, so 0 ≤ w_a ≤ ϑ(a)/2π, and w_{𝒜_t} ≤ ϑ(𝒜_s)/2π for 0 < s ≤ t.
- The remark after the lemma is fixed by R1.

**Lemma 9.2.**

- d(R²) = (4 + 2RH′)dt + d𝒩 with H′ ≤ 0. Doob in L² for the stopped martingale (⟨𝒩⟩ ≤ 8sn²) gives
  m_n ≤ r² + 4s + 2√(8s m_n), which yields √m_n ≤ √(8s) + √(r² + 12s).
- Monotone convergence applies: sup_{u≤s∧σ_n}R² increases in n, and σ_n → ∞.
- The constants: 2√2 + 2√3 = 6.2925 ≤ 6.3, 1 + 6.3√π = 12.166 ≤ 12.2 and √π ≤ 1.78. 𝒜_s ≥ s/(R*_s)².

**Theorem 9.3.**

- The Markov property of X at s, with Lemma 2.1(e),(f) and (D1), gives E[g(R_t)|ℱ_s] = ∫g q_{t−s}(R_s, ·)m.
- Truncating ϑ ∧ n, then Tonelli and polar coordinates with m = re^H, give the first inequality for all Borel E, and so
  a.e. in y, for every γ > 0 and 0 < s < t.
- The second inequality uses (eq:Kgamma) with t − s ≥ 1; the third is Lemma 9.2.

**Theorem K.**

- s = t − 1 ≥ 1 gives 1.78|x|/√s ≤ 1.78ϱ.
- The duality step (F2) is written out: Tonelli, and {0} is null. Signed data are handled by |P_tρ_0| ≤ P_t|ρ_0| and
  the definition P_tρ_0 := P_tρ_0⁺ − P_tρ_0⁻.
- k_γ(12.2 + 1.78ϱ) ≤ 101.2·12.2·γ^{1/4}(1 + ϱ).

**Lemma 9.4.** The integrand is ≤ √2 on {τ < t − 1/2}. The bathtub bound for mass m ≤ P with density ≤ A on (0, 1/2]
is ∫_0^{m/A}Aw^{−1/2}dw = 2√(Am); if m/A > 1/2 the bound only gets weaker, so the bound holds in general.

**Theorem L: every step, and how the two parts fit.**

- *Step 0.*
  - For t > 2, the law of X^x_{t−2} is absolutely continuous, so X^x_{t−2} ≠ 0 a.s., and the Markov property applies.
  - For t = 2, only z ≠ 0 is needed, since {0} is null in the duality step.
- *Step 1 (0 < |z| ≤ 4γ^{1/2}; the write-up's near field).* Theorem 9.3 with s = 1, t = 2 applies: 1.78·4 = 7.12,
  12.2 ≤ 1.22γ^{1/2} and 1.22 + 7.12 ≤ 8.4.
- *Far field: r_0 := |z| > 4γ^{1/2}, hence r_0 > 40 and γ < r_0²/16.* The near field ends exactly where the far field
  begins, so every start z ≠ 0 is covered.
- *Step 2.* The Markov property gives p_2(z, ·) = P_1ρ_1 with ρ_1 = p_1(z, ·), the law of X_1 (F3). Proposition C at time
  1 ≥ δ² = 1/8 with δ = r_1/2 gives 40δ^{−2} = 320 on B_{r_1/2}.
- *Step 3.*
  - If R*_1 > r_0, σ is the last time at level r_0 before the time u* of the maximum. On (σ, u*], R > r_0 > 1 and b < 0,
    so R*_1 − r_0 ≤ √2(β_{u*} − β_σ) ≤ √2Δ. The case R*_1 ≤ r_0 is trivial.
  - EΔ ≤ 2E sup|β| ≤ 4 (Doob). The Δ-term is bounded with (eq:Kgamma).
  - Chapman–Kolmogorov gives E D_1(R_1, r) = D_2(r_0, r), which yields (eq:farsplit).
- *Step 4.*
  - Before τ_{r_0/4}, b = (1 − γ/4)/R > −γ/r_0 > −r_0/16, so on {τ < 2}, √2 β_τ ≤ −5r_0/8.
  - The reflection principle and Lemma 2.2(a) give p ≤ e^{−25r_0²/512}, and 25/512 = 0.0488 ≥ 1/21.
- *Step 5.*
  - 1 + √π r_0 ≤ 1.8r_0, which needs r_0 ≥ 36.3.
  - (a) Corollary 8.13, second bound, with (z, y) = (r, r_0) (valid since r_0 ≤ r) and the symmetry of q give
    1.8(8/40 + 2√2) = 5.45 ≤ 5.5.
  - (b) r ≥ r_0/4 > γ^{1/2} ≥ 10 > a_1. Lemma 8.14 (target) and Lemma 8.15 (bathtub) apply on [3/2, 2) ⊂ [1/2, ∞).
  - (c) Paths from r_0 pass r_0/4 before r, so P(τ_r < 2) ≤ p. Since 8/r² ≤ 16 and 4/r ≤ 4√2 for r ≥ a_1 > r_1, the
    bound is 16p + 4√2(√2p + 2√(Ap)) = 24p + 8√2√(Ap).
  - (d) (eq:firstpassage) at a_1 < r_0/4, with the Case 6 bound e^{H(y)}q_v(a_1, y) ≤ e^{1/4}(40 + 8.5v^{−1/2}). Case 6
    uses only Corollary 8.13 and Theorem F, not Lemma 8.16. Then Lemma 9.4, and continuity (D1) from a.e. r to every r.
  - The four target ranges partition [r_1/2, ∞), since a_1 < r_0/4.
- *Step 6.* Combine (eq:farsplit), Step 5, Step 2 on B_{r_1/2}, and Step 1, so M ≤ C′γ^{3/4}.
- *No circularity.* Section 9 uses only results stated in Sections 1–8. No proof in Sections 1–8 uses a result of
  Section 9; Remark 5.2 mentions Theorem L and Corollary 9.7, but only as part of a conditional statement.
- *Provenance.* Steps 0 and 2–6 are the blind's far-field argument; I verified it independently. Audit D checked the
  write-up's different far-field argument (tail bounds and Dambis–Dubins–Schwarz; Remark 9.5(a)), not this one; the
  current text only implies this (optional O4).

**Corollary M.** 2 ≤ 10⁻⁴γ^{1/2} if and only if γ ≥ 4·10⁸ (F1). Corollary B(a) at T = 2 gives
4.5·10⁻⁴γ^{1/2}/2 = 2.25·10⁻⁴γ^{1/2}. The exponents are stated with lim inf ≥ 1/2 and lim sup ≤ 3/4.

**Remark 9.5.**

- (a) The constants of the write-up's route match `code/general_data_indep/constants_D_out.txt`; the script recomputes
  the maximum ratio 908.8 ≤ 10³ on [10², 10¹⁴] and bounds the tail for γ ≥ 10⁶. 1 + 2√(3π) = 7.140 ≤ 7.15. The √π
  sharpness follows by Fatou.
- (b) The diagnosis is consistent with the proof.
- (c) [Numerical.] I checked every quoted number against `code/general_data/out_fourier_100.txt`, `out_fourier_400.txt`
  and `out_fourier_400_refine.txt`: 0.5731, 1.0786, 4.0978, 12.1065, 12.6958, and the values ≈ 0.04 for
  |x| ≥ 1.3γ^{1/2}.

**Remark 9.6.**

- The ‡ part (1 < T ≤ 2) is correct.
  - The factor s^{−1/2} enters Steps 1 and 3. Since EΔ_s ≤ 4√s, the Δ-term does not depend on s.
  - Proposition C at time 1/2 applies to p_{T−1/2}(z, ·), and Step 4 holds for T ≤ 2.
  - The density bounds are used on [T − 1/2, T) ⊂ [1/2, ∞), with Lemmas 8.15 and 9.4 at T ≥ 1. This also holds with
    R4b.
- The † part is an explicitly conditional reduction ("if … held for t ≥ 1/2"), and is correct as such.

**Corollary 9.7 and Remark 5.2.**

- Both are explicitly conditional: they "grant" Remark 5.2 with the start time 2 (F6), and the clause on (M2D) is
  deleted.
- I checked the coefficients: K_* = Cγ^{3/4} gives (3/2)log γ, and K_* = Cγ^{1/4}(1 + ϱ) gives (1/2)log γ + 2log(1 + ϱ).
- log(π/2) + 2log(2.25·10⁻⁴) = −16.35 ≥ −17.
- Corollary 9.7 is marked †. The new sentences of Remark 5.2 carry no marker, but they are conditional and refer to
  Corollary 9.7.

**Remark 12.8 ((M2D), F7).** It is presented as a failed lemma: false for every γ, with the conditional bound called
vacuous. Every step checks:

- |∇H| ≤ γ/4 (line 356), and u ≤ γ^{−2} gives γu/4 ≤ √u/4.
- 1 − e^{−9/64} = 0.13118 ≥ 0.1311.
- Reversibility e^{H(w)}p_u(w, y) = e^{H(y)}p_u(y, w), and |H(w) − H(y)| ≤ 1/4.
- Cauchy–Schwarz gives e^{−1/4}(0.1311)²/π = 0.00426 ≥ 0.004, hence p_v(y, y) ≥ 0.008/v.
- ∫p_u(ae^{iφ}, y)dφ = D_u(a, |y|) = O(u^{−1/2}) by the second bound of Corollary 8.13, for 0 < |y| ≤ a. Citing
  (eq:inward) there is unnecessary (optional O6).
- The secondary slips that audit D found in the write-up's derivation from (M2D) are not reproduced.

**Hostile fixes F1–F7: all applied.**

- F1: γ ≥ 4·10⁸, and the exponents with lim inf and lim sup (Corollary M and its proof, Remark 5.2, the proof of
  Corollary 9.7).
- F2: the duality step (proof of Theorem K, Step 0).
- F3: Step 2 uses the law of X_1.
- F4: Lemma 2.1(f) is cited in Lemma 9.1.
- F5: Remark 9.6.
- F6: Remark 5.2 and Corollary 9.7 use the start time 2, without the (M2D) clause.
- F7: Remark 12.8.

**Markers.**

Occurrences in the source, counting the macro definition and the credits text; version 3 in parentheses:

- † (`\onepass`, 21; 18): new on Remark 9.6 (the conditional part), Corollary 9.7 and Remark 12.8.
- ‡ (`\newinpaper`, 6; 5): new on Remark 9.6 (the 1 < T ≤ 2 part).
- [Numerical.] (`\numerical`, 11; 9): new on Remark 9.5(c) and the §12.5 paragraph. Its claim γ^{0.57} matches §11(c).
- The introduction carries no markers, as in version 3.
- Apart from R4, the markers are consistent with the sources.

**Credits (§1.10, version-4 paragraph).** The paragraph is accurate on the six minor fixes and on the seventh. It is
accurate on what the blind was given, and on its results (C ≤ 723, C ≤ 790, the constants 1 + 2√(3π) and √π). For small
inaccuracies see O2–O4.

## Optional suggestions

Each Old below occurs exactly once in `main.tex`. Applied together with R1–R3 and variant A, they build cleanly (37 pages).

- **O1** (introduction, line 328). "is an artifact" asserts something that is not proved: Corollary M leaves [1/2, 3/4]
  open.
  - Old: `The exponent $\frac34$ is an artifact of the decoupling, which multiplies the angular concentration, of order $\gamma^{1/2}$, by the radial burst, of order $\gamma^{1/4}$, and ignores that the angle keeps spreading after the mass has reached the rim.`
  - New: `The exponent $\frac34$ comes from the decoupling, which multiplies the angular concentration, of order $\gamma^{1/2}$, by the radial burst, of order $\gamma^{1/4}$, and ignores that the angle keeps spreading after the mass has reached the rim; we expect it to be an artifact of this method.`
- **O2** (credits, line 345). Remark 9.5 reports the blind's numerics, not the audit's simulations.
  - Old: `by a simulation of the radial process (Remark~\ref{rem:Lconst}), and repeated`
  - New: `by a simulation of the radial process, and repeated`
- **O3** (credits). `blind_statements_D.md` quoted the write-up's constants, "any absolute constants suffice".
  - Old: `with unspecified absolute constants,`
  - New: `with absolute constants (the values of the write-up were quoted, with the remark that any absolute constants suffice),`
- **O4** (credits). Disclose that the far-field argument followed in the paper was not seen by audit D.
  - Old: `and we follow it in the proof of Theorem~\ref{thm:L};`
  - New: `and we follow it in the proof of Theorem~\ref{thm:L} (the audit of the fourth pass checked the treatment of the write-up, not this one);`
- **O5** (proof of Lemma 9.1). Spell out the passage from the characteristic function to the conditional law.
  - Old: `gives $\E[e^{i\lambda(\Theta_t-\theta_x)}\mid\mathcal G_0]=e^{-\lambda^2\cA_t}$.`
  - New: `gives $\E[e^{i\lambda(\Theta_t-\theta_x)}\mid\mathcal G_0]=e^{-\lambda^2\cA_t}$ a.s.; taking a regular conditional law and rational $\lambda$, and using the continuity of characteristic functions, we identify the conditional law.`
- **O6** (Remark 12.8). (eq:inward) is not needed, since |y| ≤ a.
  - Old: `by Lemma~\ref{lem:radial}, \eqref{eq:inward} and Corollary~\ref{cor:offdiag}.`
  - New: `by Lemma~\ref{lem:radial} and the second bound of Corollary~\ref{cor:offdiag}, since $0<|y|\le a$.`
- Without pairs:
  - The credits say "the bound for 1 < T < 2", while Remark 9.6 says 1 < T ≤ 2. This is harmless.
  - Remark 9.5(c) says the angular modes are nonnegative "by Lemma 9.1". Their nonnegativity comes from the
    Feynman–Kac form E[e^{−l²𝒜_t}; R_t ∈ dr], which Lemma 9.1's formula exhibits. This is acceptable.

## Confirmation of revision 1

**PASS.** Checked: `main.tex` md5 `8936145834ab813a69397615a93b3916` (commit `0fbbd660`; the working tree equals the
commit); working-tree `main.pdf` md5 `52f097e19b33bddb0e163e6c5b09d279`, 37 pages. Script
`code_audit1_v4/confirm_rev1.py`, output `code_audit1_v4/confirm_rev1_out.txt` (ALL CHECKS PASSED).

**(a) My fixes are in place.**

- R1, R2, R4a and R4b (variant A) were applied verbatim: the script takes the pairs from `check_v4.py`.
- R3 is in place in substance. The abstract now reads "For $\gamma\ge100$ we prove … for general data and $t\ge2$,",
  and γ ≥ 100 now governs both bounds of the sentence. The time range of the disk bound is still implicit, but the
  sentence states "t ≥ 2" twice just before it. That is acceptable for an abstract.

**(b) The other auditor's changes are correct.**

- "for data supported in $\{|x|\le\varrho\}$" is a genuine correction, which I had missed.
  - Theorem K assumes ρ_0 = 0 outside the centred disk $\overline{B_\varrho}$.
  - A disk of radius ϱ centred at distance of order γ^{1/2} would contradict the lower bound γ^{1/2}/T of Theorem A(i)
    for small ϱ.
  - The remaining "data in a fixed disk" (lines 886, 1499, 1508) are fine, because a fixed disk lies in some
    {|x| ≤ ϱ} with ϱ independent of γ.
- "(neither simulation is reproduced here)" is accurate. The audit's simulation scripts were not copied into `code/`
  (`STATUS.md`, code inventory), and the old reference to Remark 9.5 was misplaced (my O2).
- "comes from the decoupling" matches Remark 9.5(b) and no longer asserts an unproved claim (my O1).
- "which did not contain Sections 7, 8 and 9" is correct (`sec:kernel`, `sec:global`, `sec:nonradial`): version 1 had
  none of them.

**(c) Nothing else changed.** The audited source (commit `d8871b2b`) with exactly these nine replacements is
byte-identical to revision 1. The nine are:

- the other auditor's R1a, R1b, R3, R4 and R5;
- my R1, R2, R4a and R4b.

Each Old occurred exactly once.

**(d) Fresh build.** Four pdflatex passes in `/tmp/audit1v4_confirm_rev1` gave 37 pages, 0 errors, 0 warnings, no
undefined references, no bad boxes and no "??". The PDF author is "Curated by Paata Ivanisvili", and the creator and
producer fields are empty. Its `pdftotext` output equals that of the working-tree `main.pdf`. I read the changed passages
in the rendered text.
