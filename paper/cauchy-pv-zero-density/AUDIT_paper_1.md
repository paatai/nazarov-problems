Curated by Paata Ivanisvili

# Paper audit 1 — `paper/cauchy-pv-zero-density` (problem N054)

- Audited file: `main.tex`, md5 `3051fd27282b360789a4cde68758951c` at the start (15:31 PT) and at the end (15:56 PT), 21 December 2026. 17 pages; compiles without warnings or overfull lines; `main.pdf` has the same text as my build.
- **Verdict on the draft: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 11.** Every theorem, lemma, corollary and remark is correct as printed, up to the word "distinct" in Theorem 5 (M7). Most of the fixes concern credit and precision.
- **Verdict on the extension (blind reconstruction, Section 9): Theorems R, A and B are VALID.** The full proof is in `code_audit1/complex_measures.tex` (1.8 pages). It makes Theorem 1 true for all finite complex measures. I recommend inserting it (Section 5 below).
- Attribution asked for: **present**. Proposition 5.23 of Martínez-Finkelshtein–Rakhmanov is credited after Theorem 5 and again at the start of the uniqueness proof in Section 9.4. I read the proposition: μ finite, positive, compactly supported, (C^μ)² = R almost everywhere with R rational ⟹ μ is determined by R. This is exactly the statement in (d). No change needed.
- The other auditor's files were not opened.

## 1. Mathematics: what was re-derived

Everything below was derived again by hand; signs and constants were also tested numerically (`code_audit1/checks.py`, `checks.out`; evidence only).

| Item | Result | Points checked |
|---|---|---|
| (2.1)–(2.4) | correct | ∇V = 2∂̄V, ΔV = 4∂∂̄V, ∂̄(1/z) = πδ₀, hence ∂̄𝒞ν = πν, 2∂U = 𝒞ν, ΔU = 2πν |
| Lemma 2.1, (2.6)–(2.8) | correct | the exceptional radii form a null set; (2.8) holds for every r because the kernel mean is conj(z−w)/r² also on the circle; checked numerically |
| 2.2, 2.4 | correct | right-continuity in ε because the discs are closed; Mattila, Theorem 2.12, also for complex ν via ν = u\|ν\| |
| Lemma 3.1 | correct | gradient estimate with constant 4 (= 2·2/\|z\|); sign of the divergence identity; both limits κ → 0; Sard and coarea with degenerate critical points; the sublevel components are simply connected (the segment argument is complete); rotation index +2π for the outward normal; log R cancels. Example: uniform measure on the disc gives −1/2 on both sides |
| Remark 3.2 | correct | D²W = 0 a.e. on {∇W = 0}; Σ over saddles − Σ over minima has the right sign and agrees with formula (1.6) of Alessandrini–Magnanini and with (1.3) of the paper (the term −a is the average of log over the transition layer) |
| Corollary 3.3 | correct | min U ≤ m log 2R |
| Lemma 4.1, (4.3)–(4.5) | correct | c₁ = max(4, 8c₀/3), c₂ = 4c₁; for \|w−e\| > 4ρ the smeared kernel is exactly 1/(z−w), which gives C_{4ρ}ν(e) up to the stated error; δ = 0 with z ∉ K is legitimate |
| Lemma 4.2 | correct | mass of K stays in {d ≤ δ} |
| Section 5 (Theorem 1) | correct | Egorov on Borel sets; S < ∞; (α), (β); Re(g dz) closed because μ_δ is real; gluing: W = V for \|z\| ≤ 8/5 contains {d ≤ δ}, ΔW ≥ 0, \|∇W\| ≤ max(M₀, a); a, b, M₁ independent of δ; atoms and infinite densities outside K are harmless, and points of N are never atoms |
| Tolsa's theorem | quoted exactly | GAFA 17 (2007), Theorem 1.1, author's version: finite (positive) Radon measure, E = {z ∈ supp μ : C_*μ(z) < ∞}, zero density of σ_i at σ_i-a.e. point, kernel 1/(ξ−z). The density of σ_i is with 2r in the denominator, which does not matter for zero density |
| Lemma 6.1, Theorem 2, Corollary 1.1 | correct | passage from the density of σ_i to that of μ by differentiation; existence of C(μ)(z) gives C_*μ(z) < ∞; the three examples in (a) |
| Lemma 7.1, Theorem 3 | correct | V₊ − V₋ = 2πg n, with n = iτ; invariant under τ → −τ; [AFP, 2.83] used for the density g(x) |
| Theorem 4 | correct | bounded kernel k_h, holomorphic H, no atoms needed for the limit ε → 0 |
| Theorem 5 and Section 9 | correct | identity at fixed ζ; pole order at a ∈ F uses ν({a}) = 0; circular means for C_*ν; De Giorgi with inner normal, ν = π⁻¹ g n ℋ¹; no atoms for π⁻¹∂̄s; energy proof of uniqueness in W^{1,3}; Remark 9.1 (k = 2, \|α\| = m, monotonicity in q) |
| Section 10.1 | correct | boundary values ∓i(1−x²)^{−1/2}; density 2π⁻¹(1−x²)^{−1/2}; C(μ) = πz̄ on the disc; the liminf version |
| Proposition 10.1 | correct | superseded by the extension: statement (B) is Theorem R |

The paper contains no computer-assisted step.

## 2. The extension: Theorems R, A, B (blind reconstruction, Section 9)

**Theorem R** (f continuous in Ω, ∂̄f = πν with ν a complex measure ⟹ |ν|({f = 0}) = 0): **VALID.** Steps checked:
1. *Positive case.* If |G| ≤ |f| and ∂̄G = πμ with μ ≥ 0, then at every e ∈ E the measure μ' = μ|_{D'} has zero linear density and C(μ')(e) = H(e), where H = 𝒞μ' − G is holomorphic. So Theorem 1 gives μ(E) = 0. Theorem 1 is needed here for general h, even if one is interested in h = 0 only.
2. *Duality.* Hahn–Banach is applied in the real Banach space L¹(D) to a nonempty convex set at distance α from 0. The cone argument (ψ + tψ₀) gives a positive functional, not only a real one. So the infimum is 0.
3. *Bounded test functions.* θ_j(w) = jw/(1+jw) satisfies |θ_j| ≤ 1 and |θ_j'| ≤ j on Re w ≥ 0 only; this is why Re ψ ≥ 0 has to be built into the test class. The chain rule is right because θ_j is holomorphic.
4. *Limit.* χ_j → 1_E everywhere, |χ_j| ≤ 1, and f = 0 on E removes the last term.

There is no circularity: Theorem 1 (positive measures) ⟹ R ⟹ A ⟹ B.

**Theorem A** (Theorem 1 for finite complex ν): **VALID.** Lemma 4.1 is already stated for complex measures. With δ = 0 the smeared field extends continuously by h to K. The identity 𝒞ν₀ = f at area-almost every point of K needs only absolute convergence.

**Theorem B** (Theorem 2 for complex ν with finite upper density): **VALID.** "Without atoms" is redundant there, because an atom has infinite upper density. In my text the splitting into a rectifiable and a purely unrectifiable part is replaced by an exhaustion argument, so that only Mattila's Theorem 6.9 is quoted.

*Attempts to refute R.* (a) For the divergence alone the statement is false [APR, Example 1.1]. This is no conflict, because R assumes that divergence and curl are both measures; I added this as a remark. (b) For a Cantor set of dimension s ∈ (1,2), cancelling the field on the set by a Whitney-type correction costs a total mass of the order Σ_k 1, one unit per scale. So it diverges, but only just, which agrees with the theorem. (c) The examples of Melnikov–Poltoratski–Volberg with C(ν) = 1 or z live on curves of positive density.

*Change of presentation.* Steps 2–4 for R and B are one lemma with a weight β (β = |f|, respectively β constant).

*A shorter organization, optional.* In Step 1 one may mollify G at a constant scale and apply Lemma 3.1 directly. Then Theorem 1 for complex measures follows from Lemma 3.1, Theorem R and Lemma 4.1 with δ = 0, and the present Section 5 would shrink. I checked the idea but did not write it out; the insertion below keeps the audited text.

## 3. Citations

Opened and compared: Tolsa 2007 (Theorem 1.1, Corollary 1.2), Tolsa 2000 (abstract and introduction; the case of finite upper density), Tolsa–Verdera (Theorems 1, 2, p. 480), Melnikov–Poltoratski–Volberg (arXiv and published version; Theorems 2.1, 2.2, 5.4, Corollary 4.4, Sections 3 and 5: same numbering), Martínez-Finkelshtein–Rakhmanov (arXiv: Lemmas 5.5, 5.14, Proposition 5.23, Conjecture 5.13), Jaye–Nazarov I (quotation in Section 1.2, word for word) and II (Remark 10.3), Jones–Poltoratski (Corollary 1.5), Jones–Wolff ((0.1), Lemma 3.1), Carleson (p. 121), Cufí–Tolsa–Verdera, Alessandrini–Magnanini (Theorem 1.2), Ambrosio–Ponce–Rodiac (Theorem 1.1, Example 1.1), Rodiac 2016, Wolff 1993, Gardiner–Sjödin (which also states Radó's and Král's theorems), Mattila's book (Theorems 2.12, 6.2, 6.9), Ambrosio–Fusco–Pallara (Theorem 3.59). All statements are used with their hypotheses. The hypothesis "ω absolutely continuous", which the paper adds to [MPV, Theorem 5.4], is indeed used in the proof there.

Bibliographic data were compared with the publishers' records for all journal articles that have one; no error. Not opened (data or secondary quotations only): Stahl, Gonchar–Rakhmanov, Léger, Mattila 1995 (its theorem is quoted by Tolsa and by Jones–Poltoratski as in the paper), Bergkvist–Rullgård (Lemma 4 is described in [MFR]), Král, Radó, Volberg, Evans–Gariepy; for [AFP, Theorem 2.83] I saw only how it is used elsewhere in the book.

Missing earlier work: Tolsa's survey in the proceedings of the 2006 congress (M2, M5). It lists the question of this paper as an open problem and notes that a positive solution is the sum of a discrete part, a rectifiable part and a part of zero linear density. The new content of Theorem 2 is that the last part is zero.

Searches for the results themselves (web and arXiv, 21 December 2026: vanishing principal values, reflectionless measures, localized forms of Radó's and Král's theorems, measures and critical sets, locality of divergence and curl): I found neither Theorem 1, nor Theorem 2 without a density hypothesis, nor Theorems R, A, B. This was not a systematic search.

## 4. Issues and exact replacements (all MINOR)

Each old text occurs exactly once in `main.tex`. All replacements together are `code_audit1/fixes.diff`; the result compiles without warnings (18 pages).

**M1** — abstract: it is not said with respect to which measure $C_*\nu$ is locally integrable.

Old:

```latex
For complex measures without atoms whose maximal Cauchy transform is locally integrable off a finite set, we show
```

New:

```latex
For complex measures without atoms whose maximal Cauchy transform is, off a finite set, locally integrable with respect to the measure, we show
```

**M2** — credit: the question is Problem 4 in Section 5 of Tolsa's ICM survey (2006), which the paper does not cite.

Old:

```latex
Melnikov and Volberg asked whether such a measure has to be zero (see \cite{TV}).
```

New:

```latex
Melnikov and Volberg asked whether such a measure has to be zero (see \cite{TV}, and \cite[Section~5, Problem~4]{To3}).
```

**M3** — credit: the case of a continuous Cauchy transform and compact support was settled in Tolsa–Verdera, p. 480 (it covers the first example of Corollary 1.1(a) for $C(\mu)=0$ and compact support).

Old:

```latex
Tolsa and Verdera \cite{TV} gave a positive answer in two cases. The first case is
```

New:

```latex
Tolsa and Verdera \cite{TV} noted that the maximum principle gives a positive answer if $\nu$ has compact support and a continuous Cauchy transform, and they gave a positive answer in two further cases. The first case is
```

**M4** — the case of atoms: the proof of Theorem 2 gives $\mu=\mu_d+\mu_r$ if atoms are allowed; say so.

Old:

```latex
and is absolutely continuous with respect to arc length. Theorem~\ref{thm:struct} combines
```

New:

```latex
and is absolutely continuous with respect to arc length. If $\mu$ is allowed to have atoms, the same proof gives this representation up to a countable sum of point masses. Theorem~\ref{thm:struct} combines
```

**M5** — credit: that Tolsa's Theorem 1.1 applies to positive solutions is noted in the ICM survey.

Old:

```latex
of a measure as in Theorem~\ref{thm:struct}, and of a measure of zero linear density. Theorem~\ref{thm:zero} shows
```

New:

```latex
of a measure as in Theorem~\ref{thm:struct}, and of a measure of zero linear density. For positive solutions of $C(\mu)=0$ this was noted in \cite[Section~5, Problem~4]{To3}. Theorem~\ref{thm:zero} shows
```

**M6** — introduction: same point as M1.

Old:

```latex
for which the maximal function $C_*\nu$ is locally integrable off a finite set. For a segment
```

New:

```latex
for which the maximal function $C_*\nu$ is locally $|\nu|$-integrable off a finite set. For a segment
```

**M7** — Theorem 5: the points $a_k$ have to be distinct (the proof uses that the zeros of $Q$ are simple).

Old:

```latex
let $F=\{a_1,\dots,a_n\}$, $n\ge0$, be a finite set, and let
```

New:

```latex
let $F=\{a_1,\dots,a_n\}$ be a set of $n\ge0$ distinct points, and let
```

**M8** — outline in Section 1.4: (1.2) is for functions harmonic off a compact set, so the case described needs compact support.

Old:

```latex
Suppose that $\mu$ charges the set in Theorem~\ref{thm:zero}, with $h=0$ and $\Omega=\C$.
```

New:

```latex
Suppose that $\mu$ has compact support and charges the set in Theorem~\ref{thm:zero}, with $h=0$ and $\Omega=\C$.
```

**M8 (second place)**

Old:

```latex
For general $h$ and $\Omega$ we localize by gluing
```

New:

```latex
For general $\mu$, $h$ and $\Omega$ we localize by gluing
```

**M9** — credit: Jones and Wolff state (p. 133) that the published proof is due to Carleson.

Old:

```latex
in their work on the dimension of harmonic measure, and the identity behind it was used before by Carleson \cite{Ca}.
```

New:

```latex
in their work on the dimension of harmonic measure (the proof published there is due to Carleson), and the identity behind it was used before by Carleson \cite{Ca}.
```

**M10** — Remark 3.2: the formula for $N(t)$ is stated without a reason.

Old:

```latex
then for every regular value $t$ the number $N(t)$ is the number of minima minus the number of saddles below the level $t$, and the right side becomes
```

New:

```latex
then, by Morse theory and because the components of $\{W<t\}$ are simply connected, for every regular value $t$ the number $N(t)$ is the number of minima minus the number of saddles below the level $t$, and the right side becomes
```

**M11** — Section 10.3: Conjecture 5.13 of Martínez-Finkelshtein–Rakhmanov is the main published conjecture on the positive solutions and is not mentioned.

Old:

```latex
Many other solutions on the real line are known \cite[Section~5]{MPV}. We do not have
```

New:

```latex
Many other solutions on the real line are known \cite[Section~5]{MPV}. Mart\'inez-Finkelshtein and Rakhmanov conjecture that every positive solution of finite logarithmic energy is a critical measure in their sense, with respect to some set of zero capacity \cite[Conjecture~5.13]{MFR}. We do not have
```

**M2, M5 (reference)**

Old:

```latex
\bibitem{TV}
```

New:

```latex
\bibitem{To3}
X.~Tolsa, \emph{Analytic capacity, rectifiability, and the Cauchy integral}, Proceedings of the International Congress of Mathematicians (Madrid, 2006), Vol.~II, Eur. Math. Soc., Z\"urich, 2006, 1505--1527.

\bibitem{TV}
```

## 5. The insertion

`code_audit1/complex_measures.tex` is a new Section 10, to be placed before "Remarks and open questions". It contains Theorem 6 (Theorem 1 for complex measures), Theorem 7 (localized Radó theorem), Lemma 10.1 (duality) and Theorem 8 (rectifiability for finite upper density), with complete proofs.

`code_audit1/insert_complex.diff` does the whole insertion. It has to be applied after `fixes.diff`. It also changes the text that becomes outdated: abstract, last paragraph of Section 1.1, the sentences after Theorems 1 and 4, the paragraphs on novelty and organization, and the old Section 10.2 (Proposition 10.1 is no longer needed and is removed). It adds one reference, S. Ya. Khavinson's survey on duality for analytic capacity; I checked its data, not its text. Inside the paper folder:

```
patch -p1 < code_audit1/fixes.diff
patch -p1 < code_audit1/insert_complex.diff
```

Result: 19 pages, no warnings, no undefined references, no uncited entries.

For the coordinator to decide: (1) whether to state Theorem 6 in the introduction as the main theorem; (2) whether to drop "Positive" from the title in that case. By the rules of the project, R, A and B also need a blind reconstruction by someone other than their author; this report is the hostile audit.

What stays open: whether the condition on the upper density in Theorem 8 can be replaced by "no atoms". For positive measures this is part of Tolsa's theorem.

## 6. Files

- `code_audit1/fixes.diff`: the replacements of Section 4.
- `code_audit1/complex_measures.tex`, `code_audit1/insert_complex.diff`: the extension.
- `code_audit1/checks.py`, `checks.out`: numerical checks of (3.9), (2.6)–(2.8), the arcsine measure and the constants in Theorem 3.
