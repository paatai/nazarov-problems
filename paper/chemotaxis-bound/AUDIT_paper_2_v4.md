# Paper audit 2, version 4: `paper/chemotaxis-bound/` (problem N178)

*On γ-uniform L^∞ bounds for a Fokker–Planck flow arising in chemotaxis-enhanced reactions*

Audited files:

| file | md5 | note |
|---|---|---|
| `main.tex` | `192361144ae937205873ca1946e4f400` | commit d8871b2b, 1596 lines; matches the task |
| `main.pdf` (working tree) | `586945d6c2b1d78b2634352c11829611` | 36 pages; matches the task |
| `STATUS.md` | `a2b19da99a46e330d0d81dff793c502d` | top section "Version 4" |
| `code/README.txt` | `7d44e89acd162ad93d96b040509cb668` | |
| `targets/chemotaxis-bound/AUDIT.md` | `3d016d55…` | fourth pass and coordinator's verdict |

Sources read: `constructor_D.md`, `audit_hostile_D.md`, `blind_statements_D.md`, `blind_reconstruction_D.md`, `AUDIT.md`, `code_hostile_D/`, `code_blind_D/` (`code_D/` does not exist, as the task says). I wrote only this report and `code_audit2_v4/` (`check_fixes.py` and its output `check_fixes_out.txt`, both < 4 kB). I ran no git write command.

## Verdict: PASS WITH FIXES

Section 9 is correct at referee level. Every number in Section 9 and Remark 12.8 traces to a proof or to a stored output, and every stored output of `code/general_data/` and `code/general_data_indep/` reproduces exactly on one thread. The literature entries [Ga] and [PR] are correct, and the credits match `AUDIT.md`. The build is clean.

Six required fixes, all short:

- Two in the abstract, which as written states Theorems K and L more generally than they are proved. In one case the statement contradicts Theorem A(i).
- One in the remark after Lemma 9.1, which claims a failure that does not occur.
- Three in the credit and summary text.

## Required fixes

Each Old string occurs exactly once in `main.tex`. This was checked by `code_audit2_v4/check_fixes.py`, whose output is in `code_audit2_v4/check_fixes_out.txt`. The fixes are independent of each other.

### R1a. Abstract: Theorem L needs γ ≥ 100

The new sentence of the abstract gives no range of γ. Theorem L (and Theorem K) are stated and proved for γ ≥ 100 only. For small γ the claim is false: as γ → 0 the flow tends to the heat flow, whose norm at t = 2 is 1/(8π), whereas Cγ^{3/4} → 0. The radial sentence of the same abstract already says "for γ ≥ 100". Placing the condition at the head of the sentence makes it cover both clauses (Theorems L and K).

Old:
```latex
For general data we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for $t\ge2$,
```
New:
```latex
For $\gamma\ge100$ we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for general data and $t\ge2$,
```

### R1b. Abstract: Theorem K needs the disk centred at the origin

Theorem K assumes that ρ₀ vanishes outside the closed disk centred at the origin. "A disk of radius ϱ" allows any centre, and then the claim contradicts Theorem A(i). Take γ ≥ 4·10⁸ and T = 2. Every probability density supported in the small disk B_δ((R₀,0)) has ‖P₂ρ₀‖_∞ ≥ 2.25·10⁻⁴γ^{1/2}, which exceeds Cγ^{1/4}(1+δ) once γ is large. The set notation also keeps page 1 free of an overfull box; the wording "the disk of radius ϱ centred at the origin" gives an overfull vbox of 1.05 pt on page 1.

Old:
```latex
for data supported in a disk of radius $\varrho$, using
```
New:
```latex
for data supported in $\{|x|\le\varrho\}$, using
```

### R2. After Lemma 9.1: the inequality does not fail for s = 0 and t > 0

The current sentence says "For s=0 the inequality fails, since ϑ(𝒜₀) = ∞". But with the convention 0·∞ = 0 that the sentence itself invokes, the inequality with s = 0 and t > 0 holds trivially: the right side is +∞ whenever the left side is positive. It fails only at t = s = 0, as the sentence's second half says. This matches the blind reconstruction, which proved the lemma for t > 0 (`blind_reconstruction_D.md`, R1). The two halves of the sentence currently contradict each other.

Old:
```latex
For $s=0$ the inequality fails, since $\vartheta(\cA_0)=\vartheta(0)=\infty$, and with the convention $0\cdot\infty=0$ it fails at $t=s=0$ for $f=\one_{\{x\}}$.
```
New:
```latex
For $s=0$ the right side contains the factor $\vartheta(\cA_0)=\vartheta(0)=\infty$; with the convention $0\cdot\infty=0$ the inequality still holds for $t>0$, but it fails at $t=s=0$ for $f=\one_{\{x\}}$.
```

### R3. Credits: the audit's simulations are not in Remark 9.5

The fourth-pass credit text says that the audit tested Theorem 9.3 "by a simulation of the radial process (Remark 9.5)". Version 4 dropped the audit's simulation numbers (4.30, 13.2, 37.3, the exponents 0.81 and 0.75, and 1.744) from Remark 9.5(c). Remark 9.5(c) now reports only the angular-mode computation of the *blind reconstruction* (`code/general_data/`, copies of `code_blind_D/`), as the last sentence of the same credit paragraph says. The cross-reference therefore attributes to the audit a computation that is not the audit's. A reader would also look in vain for code: neither simulation is in `code/` (STATUS.md, code inventory).

Old:
```latex
by a simulation of the radial process (Remark~\ref{rem:Lconst}), and repeated the literature search.
```
New:
```latex
by a simulation of the radial process (neither simulation is reproduced here), and repeated the literature search.
```

### R4. §1.7: "artifact" is not established

The paper does not know that the true exponent is below 3/4. Corollary M brackets it in [1/2, 3/4], and Problem 12.7 asks whether N(γ,2) = γ^{1/2+o(1)}; Conjecture 12.1 is only a conjecture. The numerics (Remark 9.5(c), §12.5) only *indicate* 1/2. Calling 3/4 "an artifact" states the conjecture as a fact. The rest of the sentence already explains the mechanism, which is the decoupling that multiplies γ^{1/2} by γ^{1/4}.

Old:
```latex
The exponent $\frac34$ is an artifact of the decoupling, which multiplies
```
New:
```latex
The exponent $\frac34$ comes from the decoupling, which multiplies
```

### R5. Credits: Section 9 was not in the first version either

The first-pass sentence lists the sections that the first version did not contain as "Sections 7 and 8". Version 4 added Section 9 (`sec:nonradial`), which was not in the first version either. As written, the sentence now implies that Section 9 passed the first two paper audits. Rendered: "which did not contain Sections 7, 8 and 9, then passed two independent paper audits."

Old:
```latex
which did not contain Sections~\ref{sec:kernel} and~\ref{sec:global}, then passed
```
New:
```latex
which did not contain Sections~\ref{sec:kernel}, \ref{sec:global} and~\ref{sec:nonradial}, then passed
```

### Check of the fixes

`python3 code_audit2_v4/check_fixes.py main.tex` did the following:

- It confirmed that each Old occurs once and each New occurs zero times in `main.tex` (md5 `1923611…`).
- It applied all six fixes to a copy in a fresh `/tmp/chemo_a2v4_fixed_*` directory (patched md5 `47bc6171e763a4dc29192189c70a2edd`).
- It ran four pdflatex passes there, all with exit code 0.

The patched build has 0 errors, 0 warnings, 0 overfull or underfull boxes, no "undefined", no "??" in the text, and 36 pages; `pdfauthor` is unchanged. I also checked how the fixes render in the patched PDF: the abstract sentence, the remark after Lemma 9.1, §1.7, and the credits for the first and fourth passes.

## Optional suggestions (not required)

1. **Credits, blind disclosure.** "Before starting it also saw, in the audit record, a summary …": the blind's disclosure does not say *when* it saw the summary. Suggest "It also saw, in the audit record, …". The summary also named a failed route besides (M2D); this could be added: "…, the name of the proposed lemma and a route that had failed, …".
2. **Credits, "with unspecified absolute constants".** `blind_statements_D.md` (R2, R4) quotes the write-up's constants 12.2, 1.78 and 10³ parenthetically, with "any absolute constants suffice". Suggest "with absolute constants left free (the write-up's values were quoted for comparison)".
3. **Credits, far field.** The hostile audit checked the write-up's treatment of far starts, which Remark 9.5(a) summarizes. The printed treatment, Steps 2–6 of the proof of Theorem L, is the blind's. A half-sentence saying that the hostile audit did not see the printed Steps 2–6 would make this explicit. No marker is needed, because the statement of Theorem L was checked by both passes.
4. **Credits, "(whence the condition s>0)".** The blind's restriction was t > 0. With R2 applied, "(the paper states it for s>0)" is more accurate.
5. **Remark 9.5(c).** The γ = 100 grid of starts is also coarse: the starts near the maximum are 7, 8.5 and 10, and the blind notes "the γ=100 grid in |x| is coarse". The upper end γ^{0.82} therefore compares a coarse γ = 100 value (4.10) with a refined γ = 400 value (12.7). Refining at γ = 100 can only raise 4.10 and so lower both exponents. Suggest "is $4.10$ for $\gamma=100$ (on a coarse grid of starts)", or one sentence of caveat.
6. **§12.5.** "gives sup_{x,y} p₂(x,y) ≈ 0.057γ^{1/2} and 0.054γ^{1/2}": these are maxima over the tested starts, as Remark 9.5(c) correctly says, not sup over x. Suggest "the maximum over the tested starts of sup_y p₂(x,y) is about …".
7. **Remark 12.8.** "let p be the continuous version of the kernel": the paper does not establish a jointly continuous version for nonradial arguments. A one-line justification (smooth bounded drift, so standard parabolic regularity) or a citation would do.
8. **Bibliography (style only; the entries are correct).**
   - [Ga]: add "no.~4" and `doi:10.1007/BF00533411`.
   - [PR]: add "(R. Durrett and M. A. Pinsky, eds.), Amer. Math. Soc." and `doi:10.1090/conm/073/954643`.
   - Pinpoint [IM] in the credits as `\cite[\S7.15]{IM}` (skew products; pp. 269–274 of the 1965 edition).

## What was verified

### 1. Consistency after the change

- **Abstract.** It is consistent with Theorems K and L and Corollary M except for R1a and R1b. The exponent bracket [1/2, 3/4] is correct: Corollary M gives liminf ≥ 1/2 and limsup ≤ 3/4 of log N(γ,2)/log γ. The numerical sentence ("growth like γ^{1/2}") is unchanged and still accurate.
- **§1.7 (l.302–328).**
  - The statements match Section 9: Theorem K = Theorem 9.3 with s = t−1 (using (23) and Lemma 9.2), plus k_γ ≤ 101.2γ^{1/4}; Theorem L = Steps 0–6; Corollary M = Theorem L + Corollary B(a) at t = 2. Corollary M's range γ ≥ 4·10⁸ is exactly 2 ≤ 10⁻⁴γ^{1/2}.
  - The sketch "p_t(x,y) ≤ k_γ E ϑ(𝒜_{t−1}) ≤ k_γ(12.2+1.78|x|)" is consistent, since s = t−1 ≥ 1.
  - "Data in a fixed disk" is used correctly elsewhere (§1.7, Remarks 7.16 and 9.5(b), §12): a fixed disk lies in some B_ϱ(0). Only the abstract's ϱ-dependent bound for "a disk of radius ϱ" is wrong (R1b).
  - The sentence on 1 < T < 2 matches Remark 9.6, with the (T−1)^{−1/2} factor.
  - The only issue in §1.7 is the "artifact" wording (R4).
- **Remark 5.2 (l.530–536).**
  - The start time is 2, and the clause on (M2D) is deleted (F6).
  - The coefficient 3/2 of log γ comes via Corollary 9.7: K_* = Cγ^{3/4} gives log K_*² = (3/2)log γ.
  - The lower constant −17 checks: log((π/2)(2.25·10⁻⁴)²) = −16.35.
- **Open problems.**
  - The paragraph after Conjecture 12.1 now lists the general-data upper bounds: Cγ^{3/4} for t ≥ 2, C(T−1)^{−1/2}γ^{3/4} for t ≥ T ∈ (1,2], and Cγ for t ≥ 1.
  - Problem 12.6 (old 11.6, τ_C without radial symmetry) is unchanged; the paragraph after it is revised to cite Corollary M and Theorem K.
  - Problem 12.7 asks whether N(γ,2) = γ^{1/2+o(1)} and whether sup_{t≥1}‖P_t‖ ≤ Cγ^{3/4}. This is consistent with Remark 9.6, which proves the bound only for t ≥ T > 1 with a factor (T−1)^{−1/2}.
  - Remark 12.8 (†) shows (M2D) false. I recomputed it: e^{−1/4}·0.1311²/π = 0.004261 ≥ 0.004, hence p_v(y,y) ≥ 0.008/v for 0 < v ≤ 2γ^{−2}. The paper's 0.1311 rounds the audit script's 0.1311849 *down*, the correct direction for a lower bound; the audit's prose had 0.1312. Replacing the script's e^{−1} by e^{−1/4} follows the audit's own §6.3 text.
- **No superseded v3 statement left.** I searched the text for v3 claims about general data: open exponent, "only Cγ" for nonradial data, start time 1 in Remark 5.2, old Problem 11.6. All are revised except the first-pass credit sentence (R5).
- **Numbering and cross-references.** Sections 1–12 match STATUS.md's numbering map. All `\ref`/`\eqref` resolve after four passes, and there is no "??". The markers (†, ‡, [Numerical.]) on new items are consistent with §1.10. Remark 12.8 is † because only the hostile audit checked (M2D)'s falsity.

### 2. Credits and markers against `AUDIT.md`

- **"Results added in version 4" (l.345).** It names:
  - the fourth write-up;
  - the hostile audit (re-derived, recomputed, simulated, repeated the literature search);
  - the blind reconstruction from statements only. Its sight of the claims-only summary is disclosed, with its statement that the proofs do not use it.
- **What each check verified.** The audit found Lemma 9.1, Theorem 9.3 and the lemmas behind them valid. It found Theorems K and L, Corollary M, the 1 < T < 2 bound and the delay bound valid with six minor changes, F1–F6, all incorporated. F7 is the failed lemma (M2D), reported as a failed attempt in Remark 12.8, with the conditional bound D3 not presented as a result. The blind proved all five statements, with the constants 1+2√(3π) and √π and C ≤ 723 and 790. All of this matches `AUDIT.md`'s fourth-pass verdict (l.104–140) and the source files.
- **Far field.** The treatment of far starts in Theorem L (Steps 2–6) is credited to the blind in three places: §1.10, the sentence before the proof, and Remark 9.5(a). The write-up's own argument and its constant 10³γ^{3/4} are summarized in Remark 9.5(a).
- **Novelty.** The skew-product technique is described as known [Ga, IM, PR, RY]. Its use here, and Theorems K and L and Corollary M, are "new as far as we can tell". This matches the hostile audit (§8) and the coordinator.
- **† dependency (l.347).** Theorem L uses Lemma 8.16 (†) only as A(γ) ≤ Cγ^{1/2}. This agrees with the blind's remark that the third-pass blind's bound 570 gives C_A ≤ 60.

### 3. Literature

- **[Ga]** A. R. Galmarino, *Representation of an isotropic diffusion as a skew product*, Z. Wahrscheinlichkeitstheorie verw. Gebiete 1 (1963), 359–378. Correct: Crossref `10.1007/BF00533411` (vol. 1, issue 4, pp. 359–378, 1963) and zbMATH Zbl 0109.36303. It is the exact setting of Lemma 9.1: isotropic, i.e. rotation-invariant, diffusions in ℝⁿ.
- **[PR]** E. J. Pauwels and L. C. G. Rogers, *Skew-product decompositions of Brownian motions*, in: Geometry of Random Motion (Ithaca, NY, 1987), Contemp. Math. 73, AMS, Providence, RI, 1988, 237–262. Correct: Crossref `10.1090/conm/073/954643`, zbMATH Zbl 0656.58034; the volume (Zbl 0649.00018) is edited by R. Durrett and M. A. Pinsky. It is a general reference: Brownian motions on warped products, not specifically weighted Laplacians. It is cited together with [Ga], which covers the case at hand, so this is fine.
- **[IM]** Itô–McKean, §7.15 treats skew products of spherical Brownian motion and radial motion; it is cited in the credits.
- **[RY], Ch. V, §2.** Conformal martingales and planar Brownian motion, including the skew-product representation of planar BM. The citation "for planar Brownian motion" is correct.
- **Other references.** There are no other new references in v4. All 20 `\bibitem` keys are cited, and every cited key exists (checked by a script).

### 4. Mathematics of Section 9 (referee level)

I read every step and recomputed every numerical inequality. No mathematical error was found.

**Lemma 9.1 (skew product).**
- *Measurability.* R and 𝒜 are 𝒢₀-measurable. The proof uses strong solutions R^n for Lipschitz truncations b_n of b (adapted to the completed filtration of β, [RY, IX §2]), which agree with R up to the exit time σ_n by Gronwall's inequality; σ_n → ∞ because R neither hits 0 nor explodes (Lemma 2.1(a),(f)).
- *Conditional law.* β′ is a (𝒢_t)-Brownian motion, and the stochastic integral √2∫R⁻¹dβ′ is the same in both filtrations (Riemann sums, [RY, IV §2]). The exponential local martingale times the 𝒢₀-measurable indicator of {𝒜_t ≤ K} is bounded, which gives E[e^{iλ(Θ_t−θ_x)} | 𝒢₀] = e^{−λ²𝒜_t}, i.e. the normal law with variance 2𝒜_t.
- *Wrapped density.* w_a has the positive, summable Fourier coefficients e^{−l²a}, so 0 ≤ w_a ≤ w_a(0) = ϑ(a)/(2π).
- *Bounds.* The bound ϑ(a) ≤ 1+√(π/a) is correct, and since 𝒜 is nondecreasing and ϑ decreasing, w_{𝒜_t} ≤ ϑ(𝒜_s)/(2π) for 0 < s ≤ t.

The lemma is correct as stated, for s > 0; see R2 for the remark after it.

**Lemma 9.2.**
- d(R²) = (4+2RH′(R))dt + d𝒩 with ⟨𝒩⟩_t = 8∫R², and H′ ≤ 0.
- Doob's L² inequality for the stopped martingale gives m_n ≤ r²+4s+2√(8s)√m_n, hence √m_n ≤ √(8s)+√(r²+12s).
- 2√2+2√3 = 6.292 ≤ 6.3. From 𝒜_s ≥ s/(R*_s)²: 1+6.3√π = 12.17 ≤ 12.2 and √π = 1.7725 ≤ 1.78.

**Theorem 9.3.**
- Lemma 9.1 with f = 1_E gives the first bound.
- Then the Markov property at s, with E[g(R_t) | ℱ_s] = ∫g q_{t−s}(R_s,·)m. This is applied to ϑ(𝒜_s) ∧ n with monotone convergence. Polar coordinates with m(r) = re^{H(r)} turn ∫g_E q m into ∫_E D_{t−s}(R_s,|y|)dy. Tonelli (D_{t−s} continuous) gives the a.e. bound.
- (23) gives D_{t−s} ≤ 2πk_γ for t−s ≥ 1, and Lemma 9.2 gives the third bound.
- (23) itself checks: 66.9 ≤ 2π·10.7 = 67.2 and 60.9 ≤ 2π·9.7 = 60.95.

**Theorem K.**
- s = t−1 ≥ 1 and |x| ≤ ϱ give 12.2+1.78ϱ.
- The passage to P_tρ₀ is via Lemma 2.1(b),(c) and Tonelli, with {0} null.
- k_γ ≤ 101.2γ^{1/4} for γ ≥ 100: 320/100^{1/4} = 101.19.

**Theorem L.**
- *Step 0.* The reduction to t = 2 uses the Markov property, with X_{t−2} ≠ 0 a.s.
- *Step 1.* 1.78·4 = 7.12, and 12.2 ≤ 1.22γ^{1/2}, so 1.22+7.12 ≤ 8.4.
- *Step 2.* Proposition C with δ = r₁/2 gives 40δ⁻² = 320, applied to the law of X₁, not to a point mass.
- *Step 3.* Last-passage argument: b < 0 for R > 1, so R*₁−r₀ ≤ √2Δ. E Δ ≤ 4 by Doob. Chapman–Kolmogorov gives E D₁(R₁,r) = D₂(r₀,r), and (eq:farsplit) follows.
- *Step 4.* b > −γ/r₀ > −r₀/16 before τ_{r₀/4}, so min β ≤ −5r₀/(8√2), and p ≤ e^{−25r₀²/512} ≤ e^{−r₀²/21} (25/512 = 0.0488 ≥ 0.0476).
- *Step 5.*
  - (a) Symmetry of q and the second bound of Corollary 8.13 with (z,y) = (r,r₀), y ≤ z: e^{H(r)}q₂(r,r₀) ≤ 8/(rr₀)+2√2/r₀; 1.8(8/40+2√2) = 5.45 ≤ 5.5.
  - (b) 8/r² ≤ 128/r₀² and 4/r ≤ 16/r₀ for r ≥ r₀/4; 128/40 = 3.2.
  - (c) 16p + 4√2(√2p+2√(Ap)) = 24p + 8√2√(Ap). The factor r₀e^{−r₀²/42} is bounded and √A ≤ 2.79γ^{1/4}.
  - (d) First passage at a₁ < r₀/4, the Case 6 bound e^{1/4}(40+8.5v^{−1/2}), and Lemma 9.4 with P = p ≥ P(τ_{a₁} < 2).
  - The lemma density bound is used on [3/2, 2) ⊂ [1/2, ∞). Also 1+√π r₀ ≤ 1.8r₀ for r₀ > 40.
- *Step 6.* M = max{8.4k_γγ^{1/2}, 320, Cγ^{1/4}} ≤ C′γ^{3/4}.

**Corollary M.** Corollary B(a) at t = 2 needs 2 ≤ 10⁻⁴γ^{1/2}, i.e. γ ≥ 4·10⁸. Then 4.5·10⁻⁴/2 = 2.25·10⁻⁴.

**Remark 9.5(a).** The claim that √π cannot be lowered is correct: R*_s/|x| → 1 and min R/|x| → 1 in probability as |x| → ∞.

**Remark 9.6.** The modified Steps 1–5 are correct:
- Step 3: E Δ_s ≤ 4√s by scaling, and D_{T−s} = D₁;
- Step 2: Proposition C at time ½;
- Step 5: the density window [T−½, T) ⊂ [½, ∞).

**Corollary 9.7.** It follows from Remark 5.2 with start time 2, using log K_*² with K_* = Cγ^{3/4}, respectively k_γ(12.2+1.78ϱ).

### 5. Code

- **Inventory.** The md5s and sizes of all 70 files under `code/` match the STATUS.md inventory, including the new `general_data/` and `general_data_indep/`. The largest file is `code/README.txt` (24 630 bytes), and no file in the paper directory is ≥ 1 MB.
- **Reruns.** Run in `/tmp/a2v4_rerun/` on one thread (`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`), with a 300 s timeout each and the README's commands (l.160–167). None ran longer than 5 minutes, so no run was skipped.

| command | wall time | result |
|---|---|---|
| `general_data_indep/constants_D.py` | < 1 s | `constants_D_out.txt` byte-identical |
| `radial_modes.py far` | ≈ 2 s | `out_far.txt` byte-identical |
| `radial_modes.py fourier 100` | ≈ 34 s | `out_fourier_100.txt`: identical except the "(Ns)" run-time stamps |
| `radial_modes.py fourier 400` | ≈ 141 s | `out_fourier_400.txt`: identical except time stamps |
| `fourier(400,[18,…,22])` (refine) | ≈ 7 s | `out_fourier_400_refine.txt`: identical except time stamps |

`constants_D_out.txt` has 26 OK lines and one FAIL line. The FAIL line is documented in the README: it is the write-up's hypothesis γ ≥ 10⁸ at T = 2, corrected to γ ≥ 4·10⁸ in Corollary M. The output also has the (M2D) lines 0.1311849437 and 0.002015225417 (the latter with the script's e^{−1}).

**Traceability of printed numbers.**

- Remark 9.5(a): 790γ^{3/4}, 104.3, 1+2√(3π) ≤ 7.15, √π trace to `blind_reconstruction_D.md` (proved). The write-up's 10³γ^{3/4} traces to `constructor_D.md` l.157.
- Remark 9.5(c) and §12.5 (blind's computation), from `out_fourier_100.txt`, `out_fourier_400.txt` and `out_fourier_400_refine.txt`:
  - printed 0.573 and 1.079 = stored 0.5731 (r₀ = 8.5, target 0.7137) and 1.0786 (r₀ = 19, target 0.7112, refined);
  - printed 0.057γ^{1/2} and 0.054γ^{1/2} = stored 0.0573 and 0.0539;
  - "about 0.04 for |x| ≥ 1.3γ^{1/2}" = stored ≈ 0.040 for r₀ ≥ 13 and r₀ ≥ 26;
  - intermediate bound printed 4.10, 12.1, 12.7 = stored 4.0978, 12.1065 (coarse), 12.6958 (refined);
  - "γ^{0.78} to γ^{0.82}": log(12.1065/4.0978)/log 4 = 0.781 and log(12.6958/4.0978)/log 4 = 0.816.
  The README map (l.300–310) is correct.
- Remark 12.8: from `constants_D_out.txt` and proof arithmetic, recomputed above.
- The hostile audit's simulation numbers are absent from Section 9, as intended (but see R3).

### 6. Build and formalities

- **Build.** Four pdflatex passes of the unmodified `main.tex` in a fresh `/tmp/a2v4_build_145411/` give 0 errors, 0 warnings, no undefined references or citations, no "??", and no overfull or underfull boxes. The output has 36 pages, and its `pdftotext` is identical to that of the stored `main.pdf`.
- **Author fields.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is present, and `pdfauthor` = "Curated by Paata Ivanisvili".
- **Acknowledgment.** "This work was done with Grok Bot and Cursor agents." occurs exactly once.
- **Forbidden content.** There are no company names, e-mail addresses, affiliations or URLs other than DOIs and arXiv identifiers. "NIST" appears only in the DLMF title.

## Confirmation of revision 1

Checked: commit `0fbbd660`; `main.tex` md5 `8936145834ab813a69397615a93b3916`; working-tree `main.pdf` md5 `52f097e19b33bddb0e163e6c5b09d279`, 37 pages. I compared it with the audited `d8871b2b` (`git diff d8871b2b 0fbbd660 -- paper/chemotaxis-bound/main.tex`). I ran no git write command and edited only this report.

**Verdict: PASS.**

### (a) My fixes

- **R1a, R1b, R3, R4, R5.** Applied verbatim.
- **R2.** Applied in substance, in the other auditor's wording: "For s=0 the right side contains ϑ(𝒜₀)=ϑ(0)=∞. With the convention 0·∞=0 the inequality still holds for s=0<t, since w_{𝒜_t} ≤ ϑ(𝒜_t)/(2π) < ∞, but it fails at t=s=0 for f=1_{x}." This is correct, and the justification is the right one:
  - For t > 0, w_{𝒜_t} is bounded.
  - Where ∫f(R_te^{iθ})dθ = 0, the left integrand f·w_{𝒜_t} therefore vanishes a.e.
  - Elsewhere the right side is +∞.
  - At t = s = 0 the inequality reads 1 ≤ ∞·0 = 0.

### (b) The other changes

**§1.7, "the clock 2𝒜_t, where 𝒜_t := ∫₀ᵗ|X_u|⁻²du".** Correct. In Lemma 9.1, Θ_t − θ_x = √2∫R⁻¹dβ′ has quadratic variation 2𝒜_t, and its conditional law is normal with variance 2𝒜_t. This matches the Fourier coefficients e^{−l²a} of w_a used in the next sentence.

**The new ‡ paragraph after Step 5 of the proof of Theorem L.** The mathematics is correct.

- *Levels.*
  - Step 5(b) uses the level r ≥ r₀/4 > γ^{1/2} ≥ 10. There Lemma 8.16 is Corollary 8.7(b): the density is at most C_Fγ^{1/2}/s ≤ 0.437γ^{1/2} on [3/2, 2).
  - Step 5(c) uses the levels r ∈ [a₁, r₀/4), which include [a₁, 1).
  - Step 5(d) uses a₁ = r₁ + γ^{−1/2} ≤ 0.807 < 1.
  - No other step uses Lemma 8.16 directly.
- *The bound M̄.* The first step of the proof of Proposition 8.12 uses only:
  - the Markov property at the fixed time t−ℓ, where ℓ = 16γ⁻² ≤ 0.0016, so t−ℓ > 0 for t ≥ ¼;
  - Lemma 8.9 at the point R_{t−ℓ} > a, which needs γ ≥ 4, a ≥ r₁ and x > a;
  - Lemma 8.10, which needs γ ≥ 100 and a ≥ r₁, for every z > a.

  The hypothesis r₀ ≤ 1 of Proposition 8.12 enters only through Lemma 8.11, in the second step. Hence, for every a ≥ r₁ and r₀ > a, the law of τ_a under P_{r₀}, restricted to [¼, ∞), has density at most M̄·P(τ_a > t−ℓ) ≤ M̄ ≤ 0.0915γ². Since [3/2, 2) ⊂ [¼, ∞), Lemma 9.4 applies with M̄ in place of A.
- *Substitution.* Steps 2–6 assume r₀ > 4γ^{1/2}, so γ < r₀²/16 holds there. Then √M̄ ≤ 0.3025γ < 0.0189r₀², and p ≤ e^{−r₀²/21}.
  - In (c), (1+√π r₀)D₂ ≤ 1.8r₀(24p + 8√2√(M̄p)) ≤ 43.2r₀e^{−r₀²/21} + 0.385r₀³e^{−r₀²/42}.
  - In (d), (1+√π r₀)D₂ ≤ 1.8e^{1/4}r₀(40p + 8.5√2p + 17√(M̄p)) ≤ 120.3r₀e^{−r₀²/21} + 0.743r₀³e^{−r₀²/42}.
  - Both are at most Cr₀³e^{−r₀²/42}, and sup_{r₀} r₀³e^{−r₀²/42} = 63^{3/2}e^{−3/2} = 111.6 (for r₀ > 40 the value is below 2·10⁻¹²).
  - This bound is even better than the Cγ^{1/4} needed in Step 6.
- *Independent support.* The third-pass blind reconstruction proved Lemma 8.9 (its Step 3). Its bound (4.2) is the same lag-type density bound: density at most B_γ·P(τ_a > s−w₀) on [s, ∞), for every a ≥ r₁ and x > a, with B_γ ≤ 0.042γ².

**The credits sentence after "… value $51.4$."** Accurate.

- Corollary 8.7(b) was checked by two passes: Step 2 of the third-pass blind is exactly Corollary 8.7(b), from Theorem J.
- For a < 1 < r₀, Lemma 8.16's proof derives the density bound through τ_a = τ₁ + σ, using Corollary 8.7(a) and Proposition 8.12 at r₀ = 1. Only the third-pass audit checked that argument.
- "No statement marked †": I listed every † in `main.tex`. These are:
  - Theorems 7.5 and 7.13, Lemmas 7.6, 7.7, 7.8 and 7.11, Propositions 7.9 and 7.12, and Corollary 7.15;
  - Lemma 8.11, the explicit ε(γ) of Proposition 8.12, and Lemma 8.16;
  - Corollary 9.7 and Remarks 12.3 and 12.8.

  With the ‡ paragraph, the proofs of Theorem L and Corollary M use only:
  - Proposition C, Theorem F, Theorem J through Corollary 8.7(b), and Corollary 8.13;
  - Lemmas 8.9, 8.10, 8.14, 8.15 and 9.1–9.4, Theorem 9.3, and (18);
  - the intermediate bound of Case 6, which uses only Corollary 8.13 and Theorem F;
  - the statement of (22), and Corollary B(a).

  None of these is marked †. The proof of Lemma 8.9 cites Steps 1–2 of the proof of Lemma 7.6, which is marked †. But Lemma 8.9 itself is unmarked, and the third-pass blind re-proved it (its Step 3; `AUDIT.md`, third pass), so the claim stands.
- The statement of (22) was proved by the third-pass blind (its Step 6), in a stronger form: sup D_t ≤ max{640π, K_γ} with K_γ ≤ 2π(4.46+3.10γ^{1/4}) ≤ 28.1+19.5γ^{1/4}.
- *Optional precision (not required).* The third-pass blind also used the decomposition τ_a = τ₁ + σ itself (its Step 5(ii)), but only for E[(t−τ_a)^{−1/2}; τ_a < t], not for a density. So "which only the audit of the third pass checked" is accurate for the density argument, not for the decomposition as such. If wanted: Old `for levels $a<1<r_0$ its proof uses the decomposition $\tau_a=\tau_1+\sigma$, which only the audit of the third pass checked.` New `for levels $a<1<r_0$ its proof derives the density bound from the decomposition $\tau_a=\tau_1+\sigma$, a step that only the audit of the third pass checked.` The Old occurs once, and the patched copy builds with 37 pages and 0 errors, warnings or boxes.

### (c) Nothing else changed

- A token-level diff of `main.tex` between `d8871b2b` and `0fbbd660` has exactly nine changed regions, the nine replacements listed in STATUS.md.
- `code/` is unchanged: there is no diff since `d8871b2b`, and the working tree is clean.
- STATUS.md only gains the "Version 4, revision 1" section.
- The formalities are intact: the author line, `pdfauthor`, and the acknowledgment sentence exactly once.

### (d) Build

Four pdflatex passes in a fresh `/tmp/a2v4r1_build_152632` give 0 errors, 0 warnings, 0 overfull or underfull boxes, no undefined references and no "??". The output has 37 pages, and its `pdftotext` is byte-identical to that of the working-tree `main.pdf`. `pdfauthor` is "Curated by Paata Ivanisvili".
