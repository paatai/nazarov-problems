Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; two minor and two cosmetic necessary changes (Section 4). Object: `main.tex` of two-weight-quadratic-tests-line, version 0.9, md5 7ee221316a5f23594905f14702ad395b (661 lines, 14 pages). Started 30 December 2026, 1:13 AM PST; finished 1:27 AM PST.

# Paper audit 1: two-weight-quadratic-tests-line (N017), version 0.9

## 1. Summary

- Every step of Sections 1–8 was derived again. Theorems 1.1 and 1.2 and all lemmas and propositions are correct as printed.
- The only input from outside is Theorem 2.4 ← [GK, Theorem 1.1] of the companion paper. Its hypotheses are satisfied. I did not audit its proof here; so both theorems of this paper depend on the audits of the companion paper.
- One sentence of the paper is stronger than what is proved: in Section 8.1 "For p ≠ 2 this is false". A change of one exponent in Proposition 8.1 makes it true for all p ≠ 2 (issue 1). Theorems 1.1 and 1.2 do not use it.
- The credits agree with the opened sources, with one inexact sentence in Section 1.1 (issue 2).
- I did not open the blind report or the report of the second auditor.

## 2. Statements and steps (every step derived again; equation numbers of the PDF)

| Place | What I checked | Result |
|---|---|---|
| Lemma 2.1 | smallest dyadic interval, \|S_1\|+\|y−c_{S_1}\| ≤ 5\|S\|/4 ≤ 2\|S\|; 32Σ2^{−j} = 64 | VALID |
| Lemma 2.2 | (a) shrinking intervals at an atom z; (b) factor 2^{−i}·8𝒜·2^{i+2}; (c) \|I\|+d ≤ 3d, S(t)W⁺(t) ≤ B², both one-dimensional facts with atoms, w-a.e. W(d(x)) > 0; (d) symmetry; the four parts cover all x ≠ y | VALID |
| Lemma 2.3 | far part with 3 points z; 3/128 < 1/40; J ⊂ I, J ∩ Z = ∅; sup_J\|q\| ≤ 2 inf_J\|q\|; overlap 3·6 | VALID |
| Theorem 2.4 | κ_{a/2,2b} = κ; use of the companion theorem: see Section 3 | VALID, given [GK, Theorem 1.1] |
| Lemma 3.1 | thresholds 64, 65, 255, 256; derivatives of φ_ρ in (x,ρ) are O(ρ^{1−i}); (c): 63ρ, 62ρ > 2ρ | VALID |
| Lemma 3.2 | (3.1): parent gives φ < 2^{13}\|J\|+2\|J\|; 2\|J\| ≤ φ(x)/2^{11}; ρ < 2^{14}\|J\|/63 < 2^9\|J\|; J* contains y; φ on J* between 3071\|J\| and 17409\|J\| | VALID |
| (R), restriction to intervals | one-point intersections, C_R ≥ 1 | VALID |
| Lemma 4.1 | countable subfamily, overlap 2; ω ∈ Lip; (4.6); (4.7) monotone and scaling; Case 1: e ≤ M^{−1−δ}X^{2+δ}, e² ≤ M^{−δ}X^{2+δ}, α_1(A) ≥ ½Dα(A); Case 2: 256, 257; Step 4; order ε, (λ,t), M; C_* is used for α_1, β_1, φ_1 with the same value | VALID |
| Proposition 4.2 | first application with 𝔅 = {(β,1)}, second one for κ′ with 𝔅 = {(α,g) with (R)}; g ∈ L²(α) from (R); ψ = 0 and Lemma 3.2 | VALID |
| Lemma 5.1 | Marcinkiewicz, iteration; b may be ∞ on a null set | VALID |
| Lemma 5.2 | all constants; ϑ = δ/(1+δ); t > c_1 trivial | VALID |
| Lemma 5.3 | exponents (2−p′)/p′ = 1/r, r = (p/2)′; Sion's theorem; continuity of u ↦ ∫A²(u+ε)^{−1}dσ; compactness for infinitely many pairs and all ε | VALID |
| Theorem 1.1 (Section 6) | reductions, symmetry p ↔ p′, factor 2K, Lemma 6.1 (p′ < r), end of the proof | VALID |
| (7.1), Lemma 7.1 | (1−1/(2Λ))^{−2}/2 < 1 for Λ ≥ 5; one pair (a,b) for a finite family; four intervals S, one-point cases | VALID |
| Lemma 7.2 | (7.3) from (7.2), (5.2), (5.3); N = 10Λ, (4Λ+1)/(10Λ) ≤ ½; limit of Π(I^{(l)}); tails: (a) at most q+1 indices, (b) R_i ⊂ E(I_{s_n},I_{i*}), w(I_{i*}) ≤ 2w(I_{s_n}); second half with σ and ϑ = 1 | VALID |
| Theorem 1.2 | p = 2 and p > 2, vector-valued kernels by components | VALID |
| Proposition 8.1 | p(p′−1) = p′, telescoping sum, comparison of ℓ² and ℓ^p | VALID; the sentence before it is too strong, see the issues |

## 3. Quoted results and credits, compared with the sources

| Quotation | Source opened | Result |
|---|---|---|
| Theorem 2.4 ← [GK, Theorem 1.1], n = 1 | companion paper, version 0.91, md5 3cba0d8b… | hypotheses agree (derivatives up to order 2, no mixed ones; common atoms; one fixed pair a, b; tests on p·1_I, degree ≤ 1). Its 𝒜 is ≤ √2 times 𝒜(σ,w) of (2.1). Correct |
| [GK, Theorem 1.2(b), 1.3(ii), 1.4, Proposition 8.2] | same | correct. In Theorem 1.4 of [GK] the example exists on every ℝ^n, so also for n = 1 |
| [LSSW]: Theorem 1.1, (2.1), Theorem 2.1, Lemmas 3.1, 3.2, Lemma 2.2, (2.6)–(2.8), Sections 2.3, 2.5, 3.1, Corollary 5.5 | arXiv:2612.37913v1 | numbers and contents correct; the suppressed kernels are the same functions ζ, ξ with 65, 255; the identity (x−y)K(x−y) = 1 is used in Section 2.3 there |
| [HV, Conjecture 4.2, (4.8), (4.10)] | arXiv:1608.07199 | correct; denominator \|x−c_i\|, factor ≤ 3 |
| [Sa, Lemma 3, Theorem 2, Corollary 4] | arXiv:2302.13920v14 | correct: decomposition 1_{Q′}σ = 1_Iσ−1_Qσ for adjacent intervals |
| [LSSW, Corollary 5.5] for κ ∈ 𝒦_* real | hypotheses (5.1) of its Theorem 5.1 for n = 1: affine approximation with error C_0s²R^{−3} | satisfied by (1.1), so the sentence "for real kernels Corollary 5.5" is correct |
| [LSVW, Section 10] | arXiv:2612.32079v1 | the case n = 1 with the zero of an affine function is there. Correct |
| [SW, Theorem 2, Remark 3] | arXiv:2211.01920 | correct (output on 3I_i; "if we assume the classical pivotal condition" for Stein elliptic kernels) |
| [SW27] | arXiv:2308.10733v2, abstract | correct |
| quotation from [NRTV] | arXiv:1202.2406v3, Section 1.1 | verbatim: "original (still open) question about two weight estimates for the singular integral operators" |
| DOIs of [AST25], [AST26], [HV], [MZ], [Mu], [NRTV], [SW25], [SW27] | resolved | correct |
| [GCRF], [L], [LSSUT], [Hy], [NTV], [Si] | not opened | textbook facts or background; used in their standard form |
| [AST25], [AST26], [MZ], [Mu] | only the bibliographic record | title and pages agree; text not opened |

Small attacks by program: Lemma 2.1 and Lemma 2.2 on 60 random pairs of atomic measures with common atoms and atoms at z: M(I)/(𝒜²|I|²) ≤ 0.05 (bound 64), norm/𝒜 ≤ 1.3. No contradiction.

## 3a. Comparison with the sheet (problem.tex, md5 839f04a0…)

| sheet | paper | result |
|---|---|---|
| Theorem 4(i), constant depends on p, m, C_0, c_0, χ | Theorem 1.2 | same statement, same dependence |
| Theorem 4(ii), 𝓜_p, 𝓜*_{p′}, fixed a, b | Theorem 1.1 with (1.4) | same statement; C depends on p, m, C_0, χ in both |
| tests with complex or real c_i, bounded intervals | (1.3) | same constants |
| "one interval at a time does not suffice" [AST25] | Section 1.3 | same |
| outline of the proof (lines 293–313) | Sections 4–7 | agrees, step by step |
| credits (lines 320–336) | Section 1.4 | agree; the sheet names Sawyer and Wick, the paper does not (issue 2) |
| "What remains open": other kernels for n ≥ 2, p ≠ 2 | Section 8.1 | agree |

No false sentence was found on the sheet. After the two audits line 103 ("both are drafts, paper audit pending") has to be updated.

## 3b. Formal points

14 pages; pdfauthor "Curated by Paata Ivanisvili"; the sentence on the origin of the proofs is in the acknowledgments and such names occur nowhere else; no e-mail address; no undefined reference; Figure 1 is correct (grey: near the diagonal of J_j × J_j; ω ≤ half the length of J_j). All sentences of the introduction that say what is proved here and what is taken from [LSSW], [GK], [Sa] were compared with the sources.

## 4. Necessary changes (line numbers of main.tex, md5 7ee22131…)

No fatal and no major issue. Issues 1 and 2 are minor, 3 and 4 cosmetic. Every old text below occurs exactly once in the file.

**1. (minor; a sentence is stronger than its proof) Section 8.1, lines 621–630.** "For p ≠ 2 this is false" is claimed for every p ≠ 2, but Proposition 8.1 excludes p′−1 ∈ {0,…,N}. For p′−1 = l ∈ {2,…,N}, for example p = 3/2 and N = 2, the example really gives nothing: q(x) = x^l has F_m = 1 for all m, and the test on q·1_S sees the whole norm (M+1)^{1/p′}. The gap can be closed: take the functional with x^a instead of x, a = 1 for p > 2 and a = N for p < 2. Then the proposition holds for **all** p ≠ 2 with the same proof, and line 621 can stay.

1a. Old: `Let $1<p<\infty$, $N\ge1$, $p'-1\notin\{0,1,\dots,N\}$, $\sigma_M=\sum_{m=0}^M2^{mp'}\delta_{2^{-m}}$ and $\ell(f)=\int f(x)\,x\,d\sigma_M(x)$.`
New: `Let $1<p<\infty$, $p\ne2$ and $N\ge1$. Let $a=1$ if $p>2$ and $a=N$ if $p<2$, and let $\sigma_M=\sum_{m=0}^M2^{map'}\delta_{2^{-m}}$ and $\ell(f)=\int f(x)\,x^a\,d\sigma_M(x)$.`

1b. Old: `For a function $f$ let $F_m=2^{m(p'-1)}f(2^{-m})$, $0\le m\le M$.`
New: `Let $s=a(p'-1)$. If $p>2$, then $0<s<1$, and if $p<2$, then $s>N$; so $s\notin\{0,1,\dots,N\}$. For a function $f$ let $F_m=2^{ms}f(2^{-m})$, $0\le m\le M$.`

1c. Old: `$F_m=\sum_{l=0}^Nc_l2^{m(p'-1-l)}$`
New: `$F_m=\sum_{l=0}^Nc_l2^{m(s-l)}$`

1d. Old: `$P(\tau)=\prod_{l=0}^N(\tau-2^{p'-1-l})$. By assumption $P(1)\ne0$.`
New: `$P(\tau)=\prod_{l=0}^N(\tau-2^{s-l})$. Then $P(1)\ne0$.`

(Checked: |F_m|^p = 2^{map′}|f(2^{-m})|^p because p(p′−1) = p′; Σ F_m = ℓ(f); the rest of the proof and the sentence on the quotient stay. By program: for p = 3/2, N = 2 the largest |ΣF_m|/‖F‖_2 over intervals of length ≤ 400 is 20 = √400 with a = 1 and 2.02 with a = 2; for p = 5/4, N = 4: 20 and 2.24.)

**2. (minor; credit) Section 1.1, line 57.** In [LSSUT, L, Hy] the answer consists of a condition of Muckenhoupt type **and** the tests. That the tests alone are enough is [Sa, Corollary 4], and the main step there (Theorem 2) is by Sawyer and Wick. The sheet has the correct wording (lines 80 and 320).
Old: `For the Hilbert transform and $p=2$ the answer is given by tests on indicators of intervals \cite{LSSUT,L,Hy,S26}.`
New: `For the Hilbert transform and $p=2$ the answer is given by a condition of Muckenhoupt type and tests on indicators of intervals \cite{LSSUT,L,Hy}; the tests alone are enough (Sawyer and Wick, see \cite[Corollary~4]{S26}).`

**3. (cosmetic; values of b) Lemma 5.1, line 399.** The iterated maximal functions can be infinite on an η-null set, and (5.1) is used at every point. So b must be allowed to be +∞ on a null set (then u^{−1} = 0 there; nothing else changes).
Old: `There is a function $b\ge b_0+\eps_1$ with`
New: `There is a Borel function $b\colon\R\to(0,\infty]$, finite $\eta$-almost everywhere, with $b\ge b_0+\eps_1$ and`

**4. (cosmetic; the case p = 2) Lemma 7.2, line 571.** The proof uses (5.2) and (5.3) again in Steps 1 and 2, but Section 5 treats p > 2 only.
Old: `For $u=v=1$ this is \eqref{eq:hypE} itself.`
New: `For $u=v=1$ this is \eqref{eq:hypE} itself, and \eqref{eq:mu} and \eqref{eq:nu} are trivial with $C=\vartheta=1$; so the proof below includes the case $p=2$.`

## 5. Optional improvements

1. Line 109 (what is new): after "for every non-degenerate kernel." add `(For $\sigma,w$ themselves and $p=2$ this is contained in \cite[Theorem~1.3(i)]{GK}, with a different proof.)`
2. Line 301: one reason for "countably many": the interiors have a countable subcover, and at most countably many end points remain.
3. Line 619: "An affine function has only one zero" → "A nonconstant affine function has only one zero".
4. Line 109: the case p = 2 of Theorem 1.2 for all non-degenerate kernels is [GK, Theorem 1.2(b)]; this is said in line 100 and could be repeated here.
