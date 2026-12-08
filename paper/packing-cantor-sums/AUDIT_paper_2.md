# Paper audit 2 — `paper/packing-cantor-sums/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: revision 0, `main.tex` md5 28eb6ace73920c8d8b934be1f24f0318 (696 lines), `main.pdf` md5
6a02727ace0f07527c1ceabfdb3d13c8 (14 pp.). Both checksums re-computed at the start of the audit and found equal.
Scratch code: `paper/packing-cantor-sums/code_audit2/`.
Started 2026-12-08 15:11 UTC. Status: COMPLETE.

Numbering below is that of the compiled paper (theorems and equations share one counter per section; e.g. Theorem 5.1,
(5.2) = the integral bound, Lemma 5.3 = transversality, Lemma 5.4 = interval lemma, Lemma 5.5 = count, (5.6) = constant).

## 0. Verdict: **PASS WITH FIXES**
The mathematics is correct. I re-derived every statement of the analytic core and found no error: the difference
representation, (F1)–(F3), the transversality lemma, the integral bound (5.2) with constant (5.6) (= 1.2512·10^7 for the
test case, recomputed), the passage to a.e. b by Fatou, upper semicontinuity and the density lemma, Theorem A(i)(ii),
Proposition B, the rational case and Remark 3.4, Lemmas 2.3, 2.4, 4.1, 4.4, and all of §6 including Proposition 6.4,
§6.4 and Remark 6.8. Independent numerics (§4) reproduce Table 1, the Theorem 5.1 averages and the Lemma 5.5 maxima, and
numerically confirm the Lemma 6.1 decomposition and the Lemma 6.2(b) spike. The question is quoted verbatim; Eroğlu's
theorem and Orponen's example are stated exactly; the fixed irrational pair is declared open; the build, metadata, author
line and acknowledgment line are as required. Three required fixes, all in §1.5 (Relation to earlier work, main.tex
line 132) plus one bibliography item, concern scope and credit.

### Required fixes
**Fix 1 (credit: what [PSo] proves).** The paper never says that Peres–Solomyak already proved the Hausdorff-dimension
version of Theorem A with the same parameter (§2 below). In §1.5, second paragraph, after the sentence
"In Theorem~\ref{thm:A} the parameter is the contraction ratio $b$ instead." insert:

    With this parameter, Peres and Solomyak \cite[Theorem~1.1(a)]{PSo} proved that $\dimH(K+C_b)=\dimH K+d_b$ for every
    compact set $K\subset\R$ and almost every $b\in(0,\frac12)$ with $\dimH K+d_b<1$; for $K=C_a$ this gives
    $\dimH(C_a+C_b)=d_a+d_b$ for every $a$ and almost every $b\in(0,b^*(a))$, as they note in their discussion of the
    sets $K_\gamma+K_\lambda$. Theorem~\ref{thm:A} is the analogue of this statement for packing measure.

**Fix 2 (scope error).** In the same paragraph, the sentence "Applied to $F=C_a\times C_b$, the projection theorem gives
$\cP^s(C_a+\lambda C_b)>0$ for almost every $\lambda>0$ and every pair (Remark~\ref{rem:lambda})" is false for
d_a+d_b ≥ 1. The projection theorem needs 0 < t < 1, Remark 5.8 itself assumes s < 1, P^s ≡ 0 on ℝ for s > 1 (§1.2),
and for s = 1 the set C_a×C_b is a purely unrectifiable 1-set, so P^1(C_a+λC_b) = 0 for a.e. λ. Replace
"for almost every $\lambda>0$ and every pair (Remark~\ref{rem:lambda})" by

    for almost every $\lambda>0$ and every pair with $d_a+d_b<1$ (Remark~\ref{rem:lambda})

**Fix 3 (credit and overclaim: the PSS theorem with the contraction ratio as parameter).** The paper cites [PSS] only for the
projection theorem and the {0,1,u} example. It then says "The one step that we did not find in those papers is the
treatment of the exponent s(b) = d_a+d_b, which varies with the parameter". But [PSS] also proved
almost-every-parameter positivity of packing measure in the exact dimension for transversal families with the contraction
ratio as parameter, where the exponent varies (§2 below, from the survey by one of its authors). The writer did not read
[PSS] (STATUS.md, item 11). Three edits:
(a) In §1.5, second paragraph, after "...has zero Hausdorff measure and positive and finite packing measure in its
dimension." insert:

    They also proved results of this kind with the contraction ratio as the parameter, so that the dimension varies with
    the parameter: for one-parameter families of homogeneous self-similar sets on the line that satisfy a transversality
    condition, the packing measure in the similarity dimension is positive and finite for almost every parameter at which
    this dimension is less than $1$; for instance, for almost every $\lambda\in(\frac14,\frac13)$ the set of all sums
    $\sum_{n\ge0}a_n\lambda^n$ with $a_n\in\{0,1,3\}$ has zero Hausdorff measure and positive and finite packing measure
    in its dimension $\log3/\log(1/\lambda)$ (see \cite[\S\S4.1, 5]{So23}).

(b) Replace the sentence "The one step that we did not find in those papers is the treatment of the exponent
$s(b)=d_a+d_b$, which varies with the parameter: the localization of the parameter in Lemma~\ref{lem:interval}, the
identity $2^{-k}=b^{kd_b}$ in \S\ref{subsec:proof51}, and the count of Lemma~\ref{lem:count}." by

    As in the families of \cite{PSS} just mentioned, the exponent $s(b)=d_a+d_b$ varies with the parameter; here this is
    handled by the localization of the parameter in Lemma~\ref{lem:interval}, the identity $2^{-k}=b^{kd_b}$ in
    \S\ref{subsec:proof51}, and the count of Lemma~\ref{lem:count}.

(c) Add to the bibliography, between [PSo] and [TT]:

    \bibitem[So23]{So23}
    B.~Solomyak, \emph{Notes on the transversality method for iterated function systems---a survey}, Math. Comput.
    Appl. \textbf{28} (2023), no.~3, Paper No.~65, \href{https://doi.org/10.3390/mca28030065}{doi:10.3390/mca28030065}.

(If the writer obtains the PSS text, citing the PSS theorem by number in (a) in addition is better, but it is not
required.) STATUS.md's "Credits" bullet ("What was not found in those papers is the treatment of the exponent s(b)…")
should be updated in the same way; and the bibliography count "Ten items" becomes eleven.

**Test of the fixes.** Fixes 1–3 were applied verbatim to a copy in `/tmp/aud2_pcs/fixtest`; each target string occurs
exactly once in `main.tex`. The copy compiles in four pdflatex passes with no warnings, no undefined references and no
over- or underfull boxes, and has **15 pages** (STATUS.md's page count and checksums must then be updated). The
`\fixedpairfalse` variant is unaffected, since all edits are outside the `\iffixedpair` blocks.

### Optional (recommended, not required)
- **O1.** §1.5: "They deduced, for instance, that" → "They showed, for instance, that" (only the packing half of the
  {0,1,u} result comes from the projection theorem; the Hausdorff half is proved separately).
- **O2.** Proof of Proposition 3.2 (line 258): "By \cite{Fa}, the Hausdorff" → "By \cite[Example~2]{Fa}, the Hausdorff".
- **O3.** The supercritical analogue (Solomyak, Indag. Math. 8 (1997) 133–141: L(C_a+C_b) > 0 for a.e. b when
  d_a+d_b > 1) could be mentioned in §1.5. It is outside the paper's range s ≤ 1.
- **O4.** Abstract, fixed-pair sentence: "exactly as a weighted sum along an orbit" → "exactly as a bounded term plus a
  weighted sum along an orbit" (as in §1.4 and Lemma 6.1).

## 1. Source and quotation
- The quoted paragraph of §1.1 was compared character by character with `data/src/P058/main.tex` lines 1110–1118 (arXiv
  0905.3850v1, `[v1]` in `data/pdf/P058.abs.html`). It is verbatim. The only differences are the Hausdorff-measure macro
  (`\mh`, defined at line 68 of the source as `\mathcal{H}`, replaced by the paper's `\cH`, also `\mathcal{H}`; the rendered
  symbol is identical) and the citation label (`\cite{Eroglu2007}` -> `\cite{Er}`), which the paper says.
- Page: the paragraph is on p. 19 of the v1 PDF (`data/pdf/P058.txt`, form-feed page 19). Correct.
- NPS pointers used by the paper, checked in the v1 text: p. 2 (Peres–Shmerkin: dim_H(C_a+λC_b) = min(d_a+d_b,1) for
  irrational θ and all λ ≠ 0); p. 5 (rational θ and d_a+d_b ≤ 1 give dim_H(C_a+C_b) < d_a+d_b, "See [9] for a proof", and
  [9] is Peres–Shmerkin 2009 in the NPS bibliography, 9th item); §2.1 p. 5 (η = μ_a×μ_b Ahlfors-regular of dimension
  d_a+d_b); Theorem 1.1 (correlation dimension of ν^λ_{a,b} = μ_a*(μ_b∘S_λ^{-1}) equals min(d_a+d_b,1) for all λ ≠ 0 when
  log b/log a is irrational; the v1 statement says "0<a,b<1", an evident slip of the source for 0<a,b<1/2; the paper only
  uses the range 0<a,b<1/2); the definition C_ν(r) = ∫ν(B(x,r))dν(x) with closed balls (TeX lines 204–212). All correct.

## 2. Literature and credit (sources read in /tmp only; nothing saved in the repository)
Sources obtained: Eroğlu arXiv:math/0610891v1 TeX (`art1-4.tex`); Orponen arXiv:1212.4813v1 PDF; the full text of
Peres–Solomyak 1998 (a public copy of the journal PDF, found by web search); the full text of Falconer 1989 (journal
page text); Mattila 2004 survey (journal PDF copy left in /tmp by the writer); the zbMATH/MaRDI review of PSS 2000 and
its published abstract; Solomyak's open-access 2023 transversality survey. The publisher pages of the AMS and of Publ.
Mat. return 403 to scripts.

- **[Er] Theorem 2.13.** Numbering re-derived from the preamble (`theorem` counter per section, shared by lemma,
  proposition, corollary; Definitions numbered separately; the Peres–Solomyak and PSS theorems quoted by Eroğlu are
  unnumbered `numarasizteo`): Thm 2.1 (Main1), Lemmas 2.2–2.6, Cor 2.7, Lemmas 2.8, 2.9, Prop 2.10, Cor 2.11, Lemma 2.12,
  **Theorem 2.13** (TeX line 448), Thms 2.14, 2.15. Statement verbatim: "Let C_λ and C_γ be two homogeneous Cantor sets in
  the real line with closed convex hull [0,1]. Assume that the maps of the iterated function systems defining these sets
  are orientation preserving. If d_λ and d_γ are the similarity dimensions ..., then H^{d_λ+d_γ}(C_λ+C_γ)=0."
  "Affine Cantor set" = attractor of an IFS of linear contractions; "homogeneous" = equal ratios. No dimension, ratio or
  separation hypothesis; the proof only needs n, m with λ^n/γ^m ∈ (e^{-ε}, e^{ε}), which exist for every pair. The paper's
  statements in §1.5 and in the proof of Proposition B are exact. CORRECT.
- **[Or].** Checked against arXiv v1: K_u generated by x/4, (x+1)/4, (x+u)/4; u = Σ_{j≥1} 4^{-λ_j} with
  λ_j ∈ {3^{3^j}, 3^{3^j}+1} and u irrational (2.1); dim_H K_u = log 3/log 4 by Theorem 1.1 "the proof of which is the same
  as [Ho, Theorem 1.6]"; P^s(K) = 0 via Claim 2.2 (Θ^s_*(μ,x) = ∞ μ-a.e.); the mechanism is the near-coincidence of the
  words (u,0,...,0) and (0,1,...,1) forced by the tail Σ_{n>k}4^{-λ_n}; answers Question 2.3 of the Peres–Solomyak survey.
  Every clause of the paper's §1.5 paragraph and of the comment after Problem 2 is accurate. CORRECT.
- **[PSo] (Peres–Solomyak 1998).** What it proves: Theorem 1.1 — for a compact K ⊂ R and an interval J on which a C¹ family
  of homogeneous self-similar sets C_λ = {Σ x_j(λ)λ^j : x_j(λ) ∈ D(λ)} satisfies strong separation, (a) for a.e. λ ∈ J with
  dim_H K + dim_H C_λ < 1, dim_H(K+C_λ) = dim_H K + dim_H C_λ, and (b) for a.e. λ with the sum > 1, L(K+C_λ) > 0. Their
  model family is K_λ = {(1−λ)Σ a_nλ^n : a_n ∈ {0,1}}, i.e. exactly this paper's C_λ, and their discussion of Figure 1
  says that in the region dim K_γ + dim K_λ < 1, Theorem 1.1(a) gives dim_H(K_γ+K_λ) = dim K_γ + dim K_λ for a.e. point of
  each horizontal and vertical line. In the proof of Theorem 1.1(a) (§2) they restrict the Bernoulli measure to a cylinder
  W of order N_I so that the transversality lemmas apply, noting supp(η*σ_λ) ⊂ K + Π_λ(W) ⊂ K + C_λ; in the proof of
  Theorem 2.1 they apply Fatou to ∫_I∫(2r)^{-1}(η*σ_λ)[B_r(x)] d(η*σ_λ)(x) dλ. So the paper's pointers "transversality
  method of [PSo]" and "the device of [PSo, §2], where the natural measure is restricted to a deep cylinder" are accurate,
  and "routine" is the right word. **But the paper never says what [PSo] proves**, and in particular that [PSo, Theorem
  1.1(a)] already gives dim_H(C_a+C_b) = d_a+d_b for every a and a.e. b with d_a+d_b < 1 (their words: "Theorem 1.1(a)
  says that in this region for a.e. point on each horizontal line, (and so by symmetry, every vertical line),
  dim_H(K_γ+K_λ) = dim_H K_γ + dim_H K_λ"). Theorem A is the packing-measure analogue of exactly that statement (not a
  strengthening: P^s > 0 does not imply dim_H ≥ s). This is a credit omission (Fix 1 in §0).
- **[PSS] (Peres–Simon–Solomyak 2000).** Published abstract: self-similar sets of zero Hausdorff and positive finite packing
  measure, e.g. sums Σ a_n4^{-n}, a_n ∈ {0,1,u}, for a.e. u ∈ [3,6]; "the Hausdorff measure result [is established] using
  special properties of self-similar sets, but the result on packing measure is obtained from a general complement to
  Marstrand's projection theorem". zbMATH review: the same for 1/5 < r < 1/3 and a.e. u in a nonempty interval. Mattila
  2004, p. 16 (§2): after "If 0 < s < m and A ⊂ R^n is a Borel set with H^s(A) > 0, then M^*_s(P_V(A)) > 0 for almost all
  V", "Peres, Simon and Solomyak have shown in [PSS1] that M^*_s can be replaced by s-dimensional packing measure", [PSS1]
  being PSS 2000. So the projection statement of §1.5 (n = 2, m = 1, 0 < t < 1) is correctly attributed, and so is the
  {0,1,u} example. One verb is slightly off: "They deduced, for instance, that ... has zero Hausdorff measure and positive
  and finite packing measure" — only the packing half is deduced from the projection theorem (optional wording O1).
- **[PS] (Peres–Shmerkin 2009).** Cited only for the results as stated in [NPS, pp. 2, 5] (every λ ≠ 0 for irrational θ;
  dimension drop for rational θ and s ≤ 1). Both pointers checked in NPS v1 (§1 above). CORRECT as cited.
- **[Fa] (Falconer 1989).** Theorem 3 (implicit theorem: a compact set with maps φ: N → F, a·d(x,y) ≤ |N|·d(φx,φy), has
  dim_H = lower box = upper box) and Example 2 "Self-similar sets", p. 550: equal Hausdorff and box dimensions for any
  self-similar set; the open set condition is used only for 0 < H^s < ∞. The paper's use ("the Hausdorff and upper box
  dimensions of a self-similar set coincide, with no separation condition") is exact. CORRECT (a pinpoint "Example 2" could
  be added; optional O2).
- **[Ma] (Mattila's book).** Not accessible. Theorem 6.11 as the density theorem "Θ^s_*(μ,x) ≤ λ on A ⇒ μ(A) ≤ λP^s(A)"
  is corroborated second-hand (Badger–Schul, arXiv:1307.0804, cite "[Mat95, Theorem 6.11]" for exactly this). Theorem 2.8
  (Vitali covering theorem for Radon measures, closed balls centred at every point of A with arbitrarily small radii,
  disjoint subfamily with μ(A \ ∪B_i) = 0) and §5.10 (packing measure with Σ d(B_i)^s, d(B_i) ≤ δ, centres in A) agree
  with my knowledge of the book but were not checked against it. The paper only uses these as stated and proves
  Lemma 2.3 itself, so nothing depends on the numbering. Acceptable.
- **[Ma04].** Checked: p. 16, §2 (quoted above). CORRECT.
- **[TT].** Cited for the introduction of packing measure and, with "cf.", for the density theorem. Standard; acceptable.
- **[NPS].** See §1. CORRECT.
- **[PSS], second point: the family theorem with the contraction ratio as parameter (not mentioned in the paper).**
  Solomyak's open-access survey (B. Solomyak, *Notes on the transversality method for iterated function systems — a
  survey*, Math. Comput. Appl. 28 (2023), no. 3, 65, doi:10.3390/mca28030065; Crossref-checked), written by one of the
  PSS authors, says in §4.1 that for Λ_λ = {Σ a_nλ^n : a_n ∈ {0,1,3}}, "with a real parameter λ ∈ (0,1) being the
  contraction coefficient", "It was shown by Y. Peres, K. Simon, and the author [29] [= PSS], using another version of
  transversality, that for Lebesgue-a.e. λ in this range [λ ∈ (1/4,1/3)] the Hausdorff measure is zero, whereas the
  packing measure is positive and finite"; and in §5: "In [29], Peres, Simon, and the author studied families of
  homogeneous self-similar IFSs with overlaps on the line. It was shown that under the transversality condition in the
  'subcritical' parameter region, the packing measure of the attractor in its dimension is positive and finite for almost
  every parameter". In those results the exponent, log 3/log(1/λ) in the example, varies with the parameter, so the PSS
  argument must already treat a parameter-dependent exponent at exactly the critical value (a fixed exponent cannot give
  positivity of P^{s(λ)}). The paper's §1.5 sentence "The one step that we did not find in those papers is the treatment
  of the exponent s(b) = d_a+d_b, which varies with the parameter" is therefore unsupported. STATUS.md says that the PSS
  PDF was not read, and the survey indicates that the sentence is very likely false as a statement about [PSS]. The
  closest precedent of Theorem A, an almost-every-contraction-ratio theorem for packing measure in the exact dimension,
  is not mentioned at all. The PSS full text is not accessible to me (publisher paywall; no preprint found on the
  authors' pages), so the fix (Fix 3) states the result as the survey reports it and cites the survey. Theorem A itself
  is not affected: for irrational θ, C_a + C_b is not one of these self-similar families, and "new as far as we can tell"
  remains defensible. Its proof is even more clearly routine.
- Related work not cited (optional O3): Solomyak, Indag. Math. 8 (1997) 133–141, proved L(C_α + C_β) > 0 for a.e. β when
  dim C_α + dim C_β > 1 (the supercritical analogue with the contraction ratio as parameter; quoted in [PSo] as the
  special case of Theorem 1.1(b) "originally obtained by Solomyak [27]").

## 3. Analytic core, re-derived independently
Everything below was re-derived from the definitions, not from the source notes. All of it is CORRECT.
- **Difference representation (2.2).** For ν = μ_a*(μ_b∘S_λ^{-1}), take X = x+λy and X' = x'+λy' independent with law ν.
  Then C_ν(r) = ∫ν(B(x,r))dν(x) = P(|X−X'| ≤ r) = P(|A+λB| ≤ r), with A = x−x' = (1−a)Σ(ω_j−ω'_j)a^j and
  ε_j = ω_j−ω'_j ∈ {−1,0,1} having probabilities 1/4, 1/2, 1/4. The same holds for B.
- **(F1)–(F3).** (F1): |τ| ≤ Σ_{i≥1}a^i = a/(1−a) gives (1−2a)a^J ≤ |A| ≤ a^J, with the sign of ε_J.
  (F2): P(J ≥ j) = 2^{-j}, so P(a^J ≤ t) ≤ t^{d_a}; the lower bound P(|A| ≤ t) ≥ ½t^{d_a} for t ≤ 1 (used in Lemma 6.2(b))
  follows from P(a^J ≤ t) ≥ ½t^{d_a}. (F3): 1−2b ≤ |h_b| ≤ 1; |∂_b h_b| ≤ 1/(1−b) + (1−b)Σ i b^{i−1} = 2/(1−b);
  termwise differentiation is justified.
- **Lemma 5.3 (transversality).** φ' = b^{m+K−1}[(m+K)h_b + b∂_bh_b]. Since |h_b| ≥ c_1, b|∂_bh_b| ≤ 2b/(1−b) < 2 and
  (m+K)c_1 ≥ 4, the bracket has the sign of h_b (constant in b, equal to sign ε'_K) and modulus ≥ (m+K)c_1/2. Also
  b^{m+K−1} ≥ |b^mB_b|/b ≥ 2|b^mB_b|. Hence |φ'| ≥ c_1(m+K)|b^mB_b|, and φ is strictly monotone for **every** pair of
  digit sequences with K < ∞. The paper's numerical minimum 7.0000 is exact: for I = [0.02,0.25], m = 8 and
  ε' = (1,−1,−1,…), h_b = 1−2b and ∂_bh_b = −2, and the ratio at b = 1/4 equals 8(1−1/(8+K)), which is 7 at K = 0.
- **Lemma 5.4.** For |A| ≥ 2r and b ∈ S, |b^mB_b| ∈ [|A|/2, 3|A|/2]. The mean value theorem gives Leb(S) ≤ 4r/(c_1(m+K)|A|),
  and (F3) gives S ⊂ T_K(A). CORRECT.
- **Lemma 5.5.** T_k ≠ ∅ ⇒ b_2^N ≥ |A|/2 and b_1^N ≤ C_3|A|, so N ∈ [N_0, N_1]. Both cases of the bound by C_4 check;
  log C_3 > 0 since C_3 = 3/(2c_1) > 3/2.
- **Proof of (5.2).** Φ_1: P(|A| < 2r, |A+b^mB_b| ≤ r) ≤ (2r/(1−2a))^{d_a}(3r/(c_1b^m))^{d_b} by (F1), (F3), (F2) and
  independence; both bases are ≥ 1 and both exponents ≤ 1, giving 6|I|/((1−2a)c_1b_1^m). Φ_2: P(K = k) = 2^{-k-1};
  2^{-k}r^{-s(b)} = r^{-d_a}(b^k/r)^{d_b} ≤ r^{-d_a}(C_2|A|/r)^{d_+} because C_2|A|/r ≥ 2C_2 ≥ 1; the ε'-average is
  ≤ (2C_2^{d_+}C_4/c_1)(r/|A|)^{1−d_+}r^{-d_a}. The ε-average uses |A| ≥ (1−2a)a^j, (1−2a)^{-(1−d_+)} ≤ (1−2a)^{-1},
  2^{-j}a^{-j(1−d_+)} = a^{-j(1−σ_+)} and the geometric sum ≤ a^{-j_r(1−σ_+)}/(1−a^{1−σ_+}) with a^{-j_r} ≤ 1/(2r).
  This gives r^{d_a}/(2(1−2a)(1−a^{1−σ_+})) (the factor 2^{-(1−σ_+)} ≤ 1 is dropped) and the second term of (5.6).
  Tonelli/Borel measurability: (b,ε,ε') ↦ A+b^mB_b is continuous for the product topology. The constant (5.6) was
  recomputed for a = 0.1, I = [0.1,0.2], m = 7: c_1 = 0.6, σ_+ = 0.731707, C_2 = 2.5·10^7, C_4 = 1.71639,
  Φ_1-term 1.25·10^7, Φ_2-term 1.19105·10^4, **C = 1.25119·10^7**, matching the paper's 1.2512·10^7 and "≈ 1.19·10^4"
  (`code_audit2/constants.py`).
- **Passage to a.e. b (§5.4).** b ↦ C_{ν_b}(r) is upper semicontinuous (limsup of indicators of a closed condition,
  reverse Fatou), so F_i is Borel. Fatou on F_i = r_i^{-s(b)}C_{ν_b}(r_i) along r_i = 2^{-i} gives ∫_I liminf F_i ≤ C;
  Lemma 4.1(i) needs only liminf_{r→0} ≤ liminf_i < ∞. supp ν_b = C_a + b^mC_b ⊂ C_a + C_b. Theorem A(i): the I_j
  cover (0,b*), c_1 = 1−2(1−1/j)b*, m_j = ⌈4/c_1⌉, σ_+ < 1. Theorem A(ii): see flagged item 4 below. CORRECT.
- **Critical line (Prop. B).** P^1(F) ≤ P^1_0(F) ≤ L(U) for every bounded open U ⊃ F, so P^1(F) ≤ L(F) = H^1(F) = 0 by
  [Er, Thm 2.13] (orientation-preserving maps f_{c,0}(x) = cx, f_{c,1}(x) = cx+1−c; hull [0,1]; similarity dimensions
  d_a, d_b). CORRECT for every pair on the line.
- **§3 and §4.** Prop. 3.1: ν(B(x,r)) > ¼(r/2)^s, hence P^s_δ ≤ 4^{1+s}. Prop. 3.2 (ρ = a^p = b^q, (3.1) self-similar,
  [Fa], [PS], Lemma 2.4), Remark 3.4, Lemmas 2.3, 2.4, 4.1, 4.4, (4.2), (4.3): see flagged items 1–3. CORRECT.
- **§6.** Lemma 6.1: P(J=j, K=k, ε_J=σ, ε'_K=σ') = 2^{-j}·2^{-k}·(1/16) is right (each leading index has P = 2^{-j}·½ and
  each sign ½). The same-sign part is ≤ ½P(a^J ≤ r/(1−2a))P(b^K ≤ r/(1−2b)) ≤ r^s/(2(1−2a)(1−2b)). The opposite-sign
  part with a^j < 2r is ≤ ½P(a^J < 2r)P(b^K < 3r/(1−2b)) ≤ 3r^s/(1−2b). For a^j ≥ 2r, A+B = σa^j[X̃ − λỸ] in law
  (the σ = −1 case by the symmetry (A_1,B_1) → (−A_1,−B_1)), and 2^{-j-k} = (a^j)^s λ_{jk}^{d_b} gives the weight
  (1/8)λ^{d_b}g. The support of Γ(λ,·) for λ > 0 is as stated. Lemma 6.2: (a) Tonelli plus Leb{λ : |X̃−λỸ| ≤ ρ} = 2ρ/Ỹ;
  (b) |λ−λ_*| ≤ ρ/(2(1−b)) ≤ ρ ≤ ¼ and λ_* ∈ (½,2) give λ ∈ [¼, 9/4], and the two (F2) bounds with t = ρ/(4a) ≤ 1 and
  t = ρ/(4λb) ≤ 1 give ¼ρ^{d_a} and (4λ)^{-d_b}ρ^{d_b} ≥ ρ^{d_b}/9; (c) c = (1−a)−λ_*(1−b) = 0 and scaling by a.
  Prop. 6.3: λ^{d_b} ≥ ¼, so (1/8)(1/4)(1/36) = 1/1152. Prop. 6.4: Step 1 (λ_{jk} < 2e^{1/2} < 4 ≤ 1/(ab) forces
  k ≥ 0; |λ−λ_*| ≤ λ_*(e^t−1) ≤ 2te^{1/2} ≤ 4t) and Step 2 (the choice of q, j_1, n = j_1+Iq+n_0, ρ_i ≥ a^{n_0}e^{−Iℓ_aq},
  t_i ≤ ρ_i/8, a^{j^{(i)}} ≥ 4r, I+1 distinct indices) both check; β(α) = ∞ is used only to get ‖qα‖ ≤ e^{−2Iℓ_aq}
  for infinitely many q. The paragraph after Prop. 6.4, §6.4 and Remark 6.8: see flagged items 6–8. CORRECT.

## 4. Independent numerics (`code_audit2/`; evidence only)
Own code written from the definitions, without reading the paper's scripts: `enum2.py` (pruned enumeration of
P(|c + Σ digits| ≤ ρ) in float64. Digits are processed in decreasing size, partial sums that cannot end in [−ρ,ρ] are
dropped, and the bracket [P(|x| ≤ ρ−τ−ε), P(|x| ≤ ρ+τ+ε)] is reported, with τ the tail bound and ε = 10^{-13} covering
rounding). Outputs are in the `*_output.txt` files of the same directory.
- **Table 1 spot checks** (`table_spot.py`, 25 radii over all nine pairs of Table 1). Every bracket lies in the range
  printed in Table 1. Several coincide with the paper's endpoints or brackets: (0.1,0.13), r = 10^{-9}: [1.0647,1.0659]
  (the paper's `bb.py` bracket, identical); (0.05,0.07), r = 0.05: upper end 0.9579 (the table's maximum);
  (0.15,0.2), r = 0.15^{10}: lower end 0.9052 (the table's minimum); (0.1,0.2), r = 10^{-8}: [1.1823,1.1842] (the table's
  maximum 1.1842). Endpoints at the last radius: (0.15,0.27), 0.15^8: [1.5673,1.5777] ⊂ [1.5572,1.5886];
  (0.01,0.1), 10^{-9}: [2.2144,2.2447] ⊂ [2.1309,2.2523]; (1/9,1/3), 3^{-12}: [3.5477,3.5726] ⊂ [3.3990,3.7032];
  (0.2,b*), 5^{-9}: [3.2898,3.3870] ⊂ [3.2596,3.4154]. First radii: 1.1608 ∈ [1.1602,1.1613], 0.9174 ∈ [0.9070,0.9194],
  0.9458 ∈ [0.9450,0.9465], 1.2398 ∈ [1.2393,1.2404]. Per-radius comparison with `code/bb_irr1/3/5_output.txt`:
  identical to 4 decimals (with slightly wider brackets at the smallest radii, from my coarser rounding allowance).
- **Monte Carlo** (`mc_baverage.py mc`, `mc_reseed.py`): sampling x, x', y, y' from 40 random binary digits (the
  difference representation itself, a method independent of the enumeration). With 4·10^7 samples and a fresh seed:
  (0.1,0.13), r = 10^{-2}: 0.8882 ± 0.0006 vs [0.8882,0.8895]; r = 10^{-3}: 0.7376 ± 0.0012 vs [0.7376,0.7383];
  (1/9,1/3), r = 3^{-4}: 1.4538 ± 0.0015 vs [1.4550,1.4575]; r = 3^{-6}: 1.8219 ± 0.0048 vs [1.8210,1.8242].
  A first run (2·10^7, one seed shared by all pairs, so correlated) was 1–2.3 s.e. low at the smallest radii; the re-run
  with a new seed removes this.
- **b-average of Theorem 5.1** (`mc_baverage.py bavg`; a = 0.1, I = [0.1,0.2], m = 7; deterministic grid of 200
  midpoints): mean of r^{-s(b)}C_{ν_b}(r) in [5.419,5.462] at r = 10^{-2} (paper, 200 random b: [5.317,5.485]),
  [29.68,29.78] at 10^{-4}, [90.57,90.72] at 10^{-6} (paper, 400 other random b: 90.847), [103.02,103.20] at 10^{-8},
  [105.57,106.09] at 10^{-10} (paper: 106.18–107.48 for 10^{-13} ≤ r ≤ 10^{-10}). |I|·mean ≤ 10.61 (paper ≈ 10.8), far
  below C = 1.25·10^7. Largest value at 10^{-10}: 185.95 at b = 0.10125, near b = a (paper: 189.91 at b = 0.10140).
  The size (~100) is the expected factor (b^m)^{-d_b} from the scales above b^m where ν_b looks like μ_a.
- **Lemma 5.5 brute force** (`constants.py`): max over Λ ∈ [0,400] (step 0.01) of Σ 1/(m+k) under the two necessary
  conditions: 0.5699, 0.3980, 0.1481, 1.7101 for ([0.1,0.2],7), ([0.3,0.4],21), ([0.45,0.49],200), ([0.001,0.25],8),
  exactly the paper's values; C_4 = 1.7164, 1.5023, 1.1595, 5.2695 recomputed.
- **Lemma 6.1, numerically** (`exact_decomp.py`). For (a,b) = (0.1,0.13), (0.2,0.3), (0.05,0.4) and r = 10^{-1},
  10^{-2}, 10^{-3}, the partition by (J, K, signs) was summed term by term in the unscaled form (j, k ≤ 44, tail
  added). It reproduces the direct bracket for ℰ(r) in all nine cases, e.g. (0.1,0.13), r = 10^{-3}: [0.7379,0.7381]
  vs [0.7376,0.7383]. The main term in the scaled form (1/8)ΣΣλ^{d_b}g agrees with the unscaled one to 4 decimals.
  R(r) ∈ [0.61,0.99] ⊂ [0, C_R]; the same-sign part is ≤ 0.40 (bound ≥ 0.84) and the a^j < 2r part ≤ 0.65
  (bound ≥ 4.05).
- **Lemma 6.2(b), numerically.** Min of the lower bracket of g(λ,ρ) over |λ−λ_*| ≤ ρ/(2(1−b)) (21 points) and
  ρ ∈ ρ_*·{1, 1/3, 1/10, 1/100, 1/1000}, for five pairs: 2.04–3.67, against the proven 1/36.

## 5. Items flagged in STATUS.md
1. **Remark 3.4** — CORRECT. t_{1^p,0^q} = (1−a)(1+…+a^{p−1}) + 0 = 1−a^p = 1−ρ = t_{0^p,1^q}, so the IFS of (3.1)
   has at most 2^{p+q}−1 distinct maps of ratio ρ with the same attractor; F ⊂ [0,2] is covered by N^l intervals of
   length 2ρ^l; log(2^{p+q}−1)/log(1/ρ) < (p+q)log2/log(1/ρ) = d_a+d_b (log(1/ρ) = pℓ_a = qℓ_b). Lemma 2.4 applies, for
   every value of d_a+d_b.
2. **Lemmas 2.3, 2.4** — CORRECT. 2.3: the reduction to ν^*(G) ≤ L·P^s_δ(G) is right (countable subadditivity, then
   δ → 0); the balls with ν(B) < L(2r)^s exist at arbitrarily small radii at each point of G; Vitali for Radon measures
   applies to arbitrary G with the outer measure; the selected balls form a δ-packing of G. 2.4: balls with
   2r_i ∈ (2^{-l-1},2^{-l}] have r_i+r_j > 2^{-l-1}, so their centres lie in distinct dyadic intervals of length
   2^{-l-1}; Σ ≤ 2^t Σ_{l≥l_0}2^{-l(s−t)} → 0.
3. **Constants of Lemmas 4.1, 4.4** — CORRECT. 4.1(i): ∫h dν ≤ M' (Fatou), ν(G) ≥ ν(ℝ)/2 (Chebyshev),
   Θ^s_* < 2^{1−s}M'/ν(ℝ) on G, hence P^s(supp ν) ≥ ν(ℝ)/(2L) = 2^{s−2}ν(ℝ)²/M'. h is Borel because x ↦ ν(B(x,r)) is
   u.s.c. 4.4: η(limsup E_n) ≥ limsup η(E_n) ≥ c; Θ^s_* ≤ 2^{-s}L on the event; Θ^s_* is Borel (right-continuity of
   r ↦ ν(B(x,r)) allows rational r); Lemma 2.3 with every L' > 2^{-s}L gives P^s ≥ 2^s c/L. (4.2) and (4.3) also check:
   ba^n < b^{k(n)} ≤ a^n, the η-masses lie in (½a^{ns}, a^{ns}], the rectangles of Q_n are disjoint since a, b < ½, and
   a^{-ns}C_ν(a^n) ≤ ∫M_n dη ≤ 2a^{-ns}C_ν(3a^n).
4. **Theorem A(ii), written form** — CORRECT. Each (a,b) ↦ 2^{i(d_a+d_b)}C_{ν^{(m)}_{a,b}}(2^{-i}) is a positive continuous
   function times an u.s.c. function, so Ψ_m (a liminf of countably many) and Z are Borel; D∖Z ⊂ {P^{d_a+d_b} > 0}
   for any m ≥ 1 (no condition on m is needed there); Z_a ⊂ ∪_j{b ∈ I_j : Ψ_{m_j}(a,b) = ∞}, each null by the second part of
   Theorem 5.1 (its F_i(b) is exactly the i-th term of the lower limit defining Ψ_{m_j}(a,b)); Tonelli on the Borel set Z.
5. **Remark 5.8** — CORRECT. C_a+λC_b = √(1+λ²)·(coordinate of the orthogonal projection of C_a×C_b on the line spanned by
   (1,λ)); λ ↦ direction is a diffeomorphism, so "a.e. direction" is "a.e. λ"; H^s(C_a×C_b) > 0 by Ahlfors regularity
   [NPS, §2.1]. Invariance: a(C_a+λC_b) ⊂ C_a+aλC_b, C_a+λC_b ⊂ C_a+(λ/b)C_b, and the converse inclusions via the two
   first-generation pieces of C_a (resp. C_b). Both directions proved; "a full-measure invariant set need not contain 1"
   is right (remove the countable orbit of 1). Note: the remark correctly assumes s < 1, but the §1.5 sentence that
   cites it drops this hypothesis (Fix 2).
6. **Paragraph after Prop. 6.4** — CORRECT. Rational α: Remark 3.4 + Lemma 4.1(ii). {α : β(α) = ∞} =
   ∩_{M,Q}∪_{q≥Q}{‖qα‖ < e^{-Mq}} is G_δ and contains ℚ, hence dense; intersected with the irrationals it is still a
   dense G_δ; it is null by Borel–Cantelli (Σ_q 2e^{-q} < ∞ already for M = 1); b ↦ ℓ_a/ℓ_b is a diffeomorphism of
   (0,b*(a)). sup_n ℰ(a^n) = ∞ with every term finite gives limsup = ∞. The consequence for proofs is correctly stated.
7. **§6.4** — CORRECT. (6.5): a^j ≥ 2a^n ⟺ n−j ≥ d_a ⟺ j ≤ n−1. Cor. 6.6 via (4.2) with c = a and Lemma 4.1(i).
   (6.7): max{t,δ}^{-s} = ∫_{max(t,δ)}^∞ su^{-s-1}du, then Tonelli. (ML-E) ⇒ (ML) and P^s = 0 ⇒ I^{(δ)}/log(1/δ) → ∞ as
   stated. Averaged form: ∫_{1/2}^∞ s u^{-s-1}du = 2^s ≤ 2 since s(b) < 1, and s(b) ≤ 1 times ∫_δ^{1/2}Φ(u)du/u
   ≤ C log(1/(2δ)), giving 2|I| + C_{a,I,m}log(1/(2δ)). The shrinking-target paragraph is descriptive and accurate.
8. **Remark 6.8** — CORRECT. |log x − log y| ≤ 4|x−y| on [¼,∞) (λ_{jk} ≥ ¼ by Lemma 6.2(b), λ_* > ½), so
   ‖jα−x_*‖ ≤ 2a^{n−j}/(ℓ_b(1−b)) = C_5a^{n−j} ≤ C_5a^{n−j'}; c_α/(j'−j) ≤ ‖(j'−j)α‖ ≤ 2C_5a^{n−j'}, hence
   d_{i+1} ≥ d_i + (c_α/(2C_5))a^{−d_i}, a tower recursion, so there are O(1 + log* n) counted indices (constant depending
   on a, b, c_α). The closing caveat (it does not prove (ML)) is accurate.
9. **Text written here** — CORRECT apart from the §1.5 points of Fixes 1–3. §1.2: P^s_δ(F) ≤ δ^{s−1}(diam F + δ) for
   s > 1. §1.4 and §1.6: consistent with §6 and with the results. §7: "P^s = 0 forces Θ^s_* = ∞ a.e." follows from
   Lemma 2.3 applied to {Θ^s_* < L} for every L. The summary "between 0.55 and 1.26 for four irrational pairs with
   s < 0.8 … down to radii between 3·10^{-12} and 10^{-27}" matches Table 1 (min 0.5599, max 1.2505; smallest radii
   0.15^14 ≈ 2.9·10^{-12}, 10^{-20}, 0.05^20 ≈ 9.5·10^{-27}, 10^{-27}). Problem 1's pair (1/10, 1/5) has irrational θ and
   s = 0.732. The fixed irrational pair is declared open in the abstract, §1.6, §7 and Problem 1.
10. **Appendix A numbers** — CORRECT. Every decimal number with ≥ 3 decimals in Appendix A (79 of them) was searched in
    `code/*_output.txt`. All are found verbatim except the θ and s columns of Table 1 (0.6902, 0.6990, 0.7565, 0.8484,
    0.8861, 0.8877, 0.895) and 1.1286 = 1/θ, which are computed values, recomputed here (`constants.py`; θ for the
    critical pair is d_a/(1−d_a) = 0.75647). The two-decimal figures (189.91, 106.18, 107.48, 132.85 = 132.8455,
    67.3% = 0.673) are in `phi_deep_output.txt` and `ld_rat2_output.txt`. My own numerics in §4 reproduce Table 1 and
    the Theorem 5.1 averages independently.
11. **Literature pointers** — see §2. [PSo, §2] verified against the text; [Fa] verified (Theorem 3 and Example 2,
    p. 550); [Ma] Theorem 6.11 corroborated second-hand, Theorem 2.8 and §5.10 not checked against the book (harmless);
    [PSS] family statement verified against the published abstract and the zbMATH review, **but the PSS
    contraction-ratio theorem is missing (Fix 3)**; [TT] acceptable.

## 6. Build, metadata, acknowledgment line, bibliography
- **Build.** `main.tex` copied to `/tmp/aud2_pcs/build`; four pdflatex passes, exit code 0 each; the log has no LaTeX
  warning, no undefined reference, no over- or underfull box. 14 pages. The rebuilt PDF has the same text
  (`pdftotext -layout` diff empty), the same size (420758 bytes), and is byte-identical to the committed `main.pdf` after
  removing CreationDate, ModDate and /ID. The committed PDF's CreationDate is 2026-12-08 15:04:02 UTC, as STATUS.md says.
- **Removal switch.** With `\fixedpairfalse` (line 48) in a separate /tmp copy: four clean passes, 11 pages, no "??".
  Matches STATUS.md.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 53); `pdfauthor={Curated by Paata
  Ivanisvili}` (line 5); pdfinfo: Author "Curated by Paata Ivanisvili", Creator and Producer empty. CORRECT.
- **Acknowledgment.** The unnumbered subsection "Acknowledgments" (line 658) consists of the required acknowledgment
  line (line 659). It is character-identical to the line in all 40 papers of the project (same md5 prefix 0901ce39,
  51 characters). A case-insensitive grep of `main.tex`, the PDF text, STATUS.md and `code/` for company, product and
  lab names finds only this line (PDF text line 1210). The other two hits in the PDF text are the math "a^i" and are
  false positives. CORRECT. (The PDF trailer contains the standard pdfTeX engine banner, as other papers of the project
  do; the writing rule does not cover it.)
- **Bibliography.** Ten items, all cited. DOI, authors, title, volume, issue, pages and year of the nine articles were
  re-checked on Crossref and agree. For [TT], Crossref lists pages "679-679"; the paper's 679–699 is the standard
  citation. [Ma] is the 1995 book. Version notes for [Er] and [NPS] (theorem numbers refer to v1) are present and
  correct. Fix 3 adds one item.

## 7. Other text checks
- Abstract and §1.5 say "routine"; §1.5 says "new as far as we can tell"; §6 results "new as far as we can tell, and
  elementary". No overclaim except the sentence addressed by Fix 3.
- Abstract, fixed-pair sentence: "we write the normalized correlation integral … exactly as a weighted sum along an orbit".
  Lemma 6.1 gives a bounded term R(r) plus that sum, as §1.4 correctly says (optional O4).
- The abstract's rational case says "d_a+d_b<1" while Proposition 3.2 has ≤ 1; both are true, no change needed.

## Re-review of revision 1
**Verdict: PASS.** Re-reviewed 2026-12-08, about 15:58 UTC. Sections 0–7 above are unchanged; before this section was
appended, the report had md5 b16a657429f0068a8ac7c1d6976cced6, the value recorded in `REVISIONS.md`.

- Files reviewed:
  - Audited draft: the copy in commit 86a49a7. `git show` gives `main.tex` md5 28eb6ace73920c8d8b934be1f24f0318.
  - Revision 1: `main.tex` md5 798c03a416d40d40a05c5cda0304e672 (699 lines) and `main.pdf` md5
    8d8248f7ee2871610428f4fa04581902, 15 pp. Both values were recomputed from the files.

### 1. The three fixes are applied exactly
- `git diff 86a49a7 -- paper/packing-cantor-sums/main.tex` has 5 insertions and 2 deletions. Only three places change:
  - line 132, the second paragraph of §1.5;
  - line 645, in Appendix A;
  - lines 690–692, the new entry [So23].
- Revision 1 is byte-identical to my own test copy of revision 0, except at line 645. That copy is `/tmp/aud2_pcs/fixtest`,
  the one whose build §0 reports, and it applies Fixes 1, 2, 3(a), 3(b) and 3(c) by exact single-occurrence replacement.
  So each of my texts is in the paper character for character and at the place I specified:
  - Fix 1: the sentence on [PSo, Theorem 1.1(a)] follows "In Theorem~\ref{thm:A} the parameter is the contraction ratio
    $b$ instead." It ends "Theorem~\ref{thm:A} is the analogue of this statement for packing measure."
  - Fix 2: "for almost every $\lambda>0$ and every pair with $d_a+d_b<1$ (Remark~\ref{rem:lambda})".
  - Fix 3(a): the sentence on the contraction-ratio results of [PSS], with the {0,1,3} example and
    `\cite[\S\S4.1, 5]{So23}`, follows "… positive and finite packing measure in its dimension."
  - Fix 3(b): the claim "The one step that we did not find in those papers …" is gone. It is replaced by "As in the
    families of \cite{PSS} just mentioned, the exponent $s(b)=d_a+d_b$ varies with the parameter; here this is handled by
    …".
  - Fix 3(c): the entry [So23] sits between [PSo] and [TT].
- The bibliographic data of [So23] were checked again on Crossref (doi:10.3390/mca28030065):
  - title "Notes on the Transversality Method for Iterated Function Systems—A Survey", sole author Boris Solomyak;
  - Mathematical and Computational Applications, volume 28, issue 3, article 65, published 2023-05-04;
  - the survey's own header reads "Math. Comput. Appl. 2023, 28, 65".
  The entry agrees, with its title in sentence case like the other entries. As the inserted sentence says, §4.1 of the
  survey has the {0,1,3} result of Peres, Simon and Solomyak, and §5 has their result on transversal families.
- The rendered PDF shows the [So23] entry correctly and contains no "??".

### 2. The Appendix A change introduces no error
- The sentence changed from "For the four irrational pairs with $s<0.8$" to "For the first four pairs of
  Table~\ref{tab:corr}, which are irrational with $s<0.8$". It renders as "Table 1".
- Rows 1–4 of Table 1 are (0.05,0.07), (0.1,0.13), (0.1,0.2) and (0.15,0.2):
  - Their values of s are 0.4920, 0.6408, 0.7317 and 0.7960, all below 0.8 (recomputed).
  - For each pair, θ = log b/log a is irrational. A relation a^p = b^q with integers p, q > 0 is impossible by unique
    factorization; for example, 0.13^q = 0.1^p would force 13^q = 10^{2q−p}.
  - Their ranges are [0.5599,0.9579], [0.6417,1.1202], [0.7912,1.1842] and [0.9052,1.2505], so "the values stay in a
    bounded range" is unchanged in content.
- The new wording is more precise than the old one. Row 6, (0.01,0.1001), is also irrational with s = 0.4517 < 0.8, and
  the same paragraph treats it separately.
- The §7 sentence "between 0.55 and 1.26 for four irrational pairs with s<0.8" says "four", not "the four". It remains
  accurate.

### 3. Nothing else changed
- The diff has no other hunks. Line 132 is prose of §1.5 and line 645 is prose of Appendix A.
- No statement, proof, constant, display or label changed.
- Lines 1–60 are unchanged: preamble, metadata, the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
  and the abstract. The acknowledgment line and §§2–7 are also unchanged.
- Apart from the required acknowledgment line (line 659), `main.tex` writes no company or product name. `REVISIONS.md`
  and `STATUS.md` write none.

### 4. Build from a fresh /tmp copy (`/tmp/aud2_pcs/rev1build`)
- Four pdflatex passes, each with exit code 0. The log has no warnings, no undefined references and no over- or underfull
  boxes.
- The PDF has 15 pp. Its Title is unchanged, its Author is "Curated by Paata Ivanisvili", and Creator and Producer are
  empty.
- The `pdftotext` output is identical to that of the committed `main.pdf`.
- A rebuild with `SOURCE_DATE_EPOCH=1796745015` and `FORCE_SOURCE_DATE=1` reproduces md5
  8d8248f7ee2871610428f4fa04581902 exactly. That epoch is 2026-12-08 15:50:15 UTC, the CreationDate of the PDF.
- With `\fixedpairfalse`, the build takes four clean passes and gives 11 pp.

### 5. md5 values in STATUS.md
- `STATUS.md` records the revision 1 values in its file list (lines 40–41) and in its Status section: `main.tex`
  798c03a416d40d40a05c5cda0304e672 (699 lines), `main.pdf` 8d8248f7ee2871610428f4fa04581902, 15 pp. These match the
  files. `REVISIONS.md` records the same values.
- Both files record the revision 0 values correctly: 28eb6ace73920c8d8b934be1f24f0318, 6a02727ace0f07527c1ceabfdb3d13c8,
  14 pp.
- The bibliography count in `STATUS.md` is updated to eleven items.

My optional suggestions O1–O4 were not applied, as `REVISIONS.md` says. None of them is required.

