Curated by Paata Ivanisvili

# Paper audit 1: `paper/reflectionless-first-variation`

**Audited version:** `main.tex`, draft 1, md5 `68fc8b58a04b61cd1a7a74d637ae833b` (17 pages; `main.pdf` md5 `19d4992fec9153dc53c73cb17d57a24d`; its text is identical with my own build).
**Audit:** 22 December 2026, 10:11–10:50 PT (final). The md5 of `main.tex` was the same at the start and at the end. `AUDIT_paper_2.md` and `code_audit2/` were not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 8. All eight are changes of the text; no statement, no constant and no step of a proof changes. Diff: `code_audit1/fixes.diff` (md5 `fa29c854e32c88964e1fd7204aeb050f`).

**Optional diff** `code_audit1/optional_stationary.diff` (md5 `5a997d8a1ae90f11c7a4edd9b3bf5782`, to be applied after `fixes.diff`; **needs a second check before it is used**). It strengthens Theorem 1 with a short complete proof:
- (a) holds for every Borel set G ⊂ Σ with 𝓗ⁿ(G) > 0. The assumption that the potential is constant on G is not needed. So (b) is a special case of (a).
- (d) holds if the *lower* limit of R^{1−n}|δV|(B(0,R)) is smaller than the constant c_* of (c). So for a measure that is not flat the first variation is at least c_*R^{n−1} at all large scales, also if S = ∅.

## 2. Statements that were not checked twice before

| Statement | Result of my check |
|---|---|
| List (1.6) of the pairs in Theorem 5 (Section 7.3) | **complete and correct**; also confirmed by a program for d ≤ 400 |
| Remark 6.1 (C² submanifolds) | **complete and correct** |
| Remark 6.2 (polyhedra) | **proof complete and correct** |
| Remark 6.3 (one minimal piece; minimal cones) | **proof complete and correct** |
| Section 5, junctions of the two proofs that were merged (STATUS, item 1) | **no gap**: see Section 3 |
| Section 8.1, Step 3, all τ (STATUS, item 2) | **proof complete and correct**; formula (8.3) also agrees with direct quadrature of the kernel (1.8) in 27 cases (errors below 2·10⁻⁶) |
| Lemma 7.1 (iii), affine function (STATUS, item 3) | **proof complete and correct**; it is enough for the use of [HC, Theorem 3(i)] |

## 3. What was derived again

- **Section 1.** (1.2) and its sign; first variation of a C² submanifold; (1.5); 𝖪_{s−1,−(s−1)} = 𝖡_s; the leading terms in the paragraph "Why these kernels"; the remark after Theorem 7; Corollary 4.
- **Section 2.** (2.4)–(2.6); (2.9); Lemma 2.1 with the boundary cases |x−y| = r₁, r₂ and the sign of the term with β (tested on a half-plane, defect 3·10⁻¹³); Lemma 2.2 (i) (constants 2δ^{−n−2}, geometric series) and (ii) (Jacobians, weak-∗ limits, overlaps, the null set S(μ)).
- **Section 3.** (3.1), (3.2) (tested by finite differences); (3.3); the cancellation of the mixed terms; (3.4); the boundary term is O(s₁); the two shells give a bound that does not depend on a, b; scaling of ∬φD; the lower bound for V_j(B₁); uniform tails in the passage to ν.
- **Section 4.** (b): test fields θ(u_ε)Z, dominated convergence, signed measure (div_ΣZ)V; (c), (d).
- **Section 5.** (5.1). Lemma 5.1: (i) density point of S and Lebesgue point of ξ, q(r) ≤ C + ½q(2r), 0 ∈ S(ν), S(ν) = supp λ; (ii), (iii). Lemma 5.2: antisymmetry, |∬| ≤ Crⁿλ(B_R∖B_{R−r}), choice of R that does not depend on r₁. Lemma 5.3: scaling of A_ϱ, order of the limits j, k. Lemma 5.4: no double counting on L₀, bounds for m_i(R), Σϰ_ie_i = 0. Section 5.5: dim L₀ ≥ n−1, flows on the C¹ manifold N, Θ finite, both contradictions.
- **Section 6.** Corollary 3 (three parts), Remarks 6.1–6.3.
- **Section 7.** (7.1); Lemma 7.1 (i)–(iii), in particular the absolute convergence for n ≥ 2 and the limit M → ∞, ϱ → ∞; invariance of the blow-ups; Section 7.3.
- **Section 8.** (8.1); Step 2 (Funk–Hecke, Plancherel, test functions); Step 3 (coefficients a_l, the three integrals in the continuation, position of the poles); Step 4 (signs of κ₀(0), κ₂(0)); (8.6), (8.7); Theorem 7 (a)–(c).

All proofs are complete and correct. *Numerical checks* (evidence only): `code_audit1/check_rfv.py`, output `check_rfv.txt`.

## 4. Findings (all MINOR; every old text occurs exactly once in `main.tex`)

**1. (2.1) lacks an inequality that is used.** The bound ∫_{B(x,r)}|x−y|^{1−n}dμ(y) ≤ Cr is needed for (8.7) (pairs near the diagonal) and in the proof of Lemma 7.1(ii). It is in [Flat, (2.1)].
- Old: `\mu(B(x,r))\le Cr^n,\qquad\int_{|x-y|\ge r}|x-y|^{-n-1}\,d\mu(y)\le\frac Cr,`
- New: `\mu(B(x,r))\le Cr^n,\qquad\int_{B(x,r)}|x-y|^{1-n}\,d\mu(y)\le Cr,\qquad\int_{|x-y|\ge r}|x-y|^{-n-1}\,d\mu(y)\le\frac Cr,`

**2. Section 1.1: normalization of the Hausdorff measure.** (1.5) and r^{−n}V(B(x,r)) → ω_nϖ(x) in Section 2.3 need it.
- Old: `$\cH^n\rest L$ is the $n$-dimensional Hausdorff measure on $L$, and $c>0$ is a constant.`
- New: the same text, followed by ` We normalize $\cH^k$ such that it is the Lebesgue measure on $k$-planes.`

**3. Section 2: the notation E_{μ_j}** is used in the proof of Lemma 2.2 and not introduced.
- Old: `we write $S(\mu)$ for the singular set of $\mu$, and $\Sigma_j,u_j$ for the support and the potential of $\mu_j$.`
- New: `we write $S(\mu)$ for the singular set of $\mu$, $E_\mu$ for the function $E$ in (P5) below, and $\Sigma_j,u_j$ for the support and the potential of $\mu_j$.`

**4. Lemma 5.4: bounds of the weight.** In Section 5 the bounds c₁, C₁ are fixed, but the weight in this proof has other bounds, which depend on ν. This is harmless, because Theorem 1(b) holds for all bounds; it should be said.
- Old: `This is a weight on $\supp\nu$, and by \eqref{eq:halfplane}`
- New: `This is a weight on $\supp\nu$, with bounds that depend on $\nu$, and by \eqref{eq:halfplane}`
- Old: `By Theorem~\ref{th:stat}(b) $\nu$ is flat.` (last line of this proof, before `\end{proof}`)
- New: `By Theorem~\ref{th:stat}(b), which holds for weights with arbitrary bounds $0<c_1\le C_1$, $\nu$ is flat.`

**5. Section 1.3, last paragraph: Corollary 4 is also empty** if all measures in 𝓡 are flat.
- Old: `then Theorem~\ref{th:stat}(c), Theorem~\ref{th:finite}, and Theorems~\ref{th:cone} and~\ref{th:Fx} below are empty.`
- New: `then Theorem~\ref{th:stat}(c), Theorem~\ref{th:finite}, Corollary~\ref{co:infinite}, and Theorems~\ref{th:cone} and~\ref{th:Fx} below are empty.`

**6. Section 1.1: Tolsa's question (accuracy).** In the survey a reflectionless measure has by definition a Riesz transform that is bounded in L²(μ).
**7. Section 1.1: credit for non-integer dimensions.** Part (a) of the question of Jaye and Nazarov, and the results of Prat–Tolsa (0 < s < 1) and Jaye–Nazarov (d−1 < s < d), are not mentioned, although the paper quotes part (b).
- Old: `Tolsa states the question for all measures with $\mu(B(x,r))\le Cr^n$ \cite[Question~4.10]{Tol26}.`
- New: `Tolsa states the question for all measures with $\mu(B(x,r))\le Cr^n$ whose Riesz transform is bounded in $L^2(\mu)$ \cite[Question~4.10]{Tol26}. For a non-integer dimension $s$ the question of Jaye and Nazarov is whether $\mu=0$ \cite[Question~1.2(a)]{JN19}. This is known for $0<s<1$ by Prat and Tolsa \cite{PT15}, for measures whose $s$-dimensional Riesz transform is bounded in $L^2(\mu)$, and for $d-1<s<d$ \cite[Proposition~3.3]{JN19}.`
- New entry before `\bibitem{UR26}` (data from Crossref and arXiv): `\bibitem{PT15} L.~Prat and X.~Tolsa, \emph{Non-existence of reflectionless measures for the $s$-Riesz transform when $0<s<1$}, Ann. Acad. Sci. Fenn. Math. \textbf{40} (2015), no.~2, 957--968; arXiv:1502.01483.`

**8. Abstract: dimension of the polyhedra.**
- Old: `Consequently $\mu$ is flat if $\Sigma$ is a locally finite union of convex polyhedra, or a closed`
- New: `Consequently $\mu$ is flat if $\Sigma$ is a locally finite union of $n$-dimensional convex polyhedra, or a closed`

*Test:* `patch -p1 < code_audit1/fixes.diff` in a copy of the folder, three runs of `pdflatex`: 17 pages, no warnings, no overfull or underfull boxes.

## 5. The optional diff: proof in short

*(a) without the assumption on u.* Let V = ϖ𝓗ⁿ⌞G be stationary, G ⊂ Σ∖S, 𝓗ⁿ(G) > 0. Insert the fields θ(ũ(·,ε))Z, as in the present proof of (b). Since ∇_xũ(·,ε) → 0 on Σ∖S, we get ∫θ(u)div_ΣZ dV = 0 for all bounded Borel functions θ. The manifold Σ∖S has at most countably many components, and u is constant on each of them. So 𝓗ⁿ(G ∩ {u=τ}) > 0 for some τ, and with θ = 1_{τ} the measure ϖ𝓗ⁿ⌞(G ∩ {u=τ}) is stationary. Now the present proof of (a) applies.

*(d) with the lower limit.* Let 0 ∈ Σ and let μ be not flat. Choose R_j → ∞ along which the lower limit is attained, μ_{0,R_j} → ν and V_{0,R_j} → V_ν. Every blow-up of ν at 0 is a blow-down of μ, so it is not flat by (P4), and 0 ∈ S(ν) by (P7). By (c), c_* ≤ |δV_ν|(B₁) ≤ lim R_j^{1−n}|δV|(B_{R_j}).

*Consequence* (added to Remark 6.1): μ is flat if Σ is a closed C² submanifold and lim sup |x||h(x)| is smaller than a positive constant that depends only on d, n, c₀, C₀.

The diff changes the abstract (one clause is deleted), Theorem 1 (a), (b), (d), one sentence after it, Section 1.7, the headings of Sections 3 and 4, the proofs of (a), (b), (d) in Section 4, and Remarks 6.1 and 6.3. Tested after `fixes.diff`: 18 pages, no warnings. The sheets N051 (Theorem 6(i), (ii)) and N052 (Theorem 5(i), (ii)) could be strengthened in the same way after a second check.

## 6. Comparison with the sheets and the target

| Paper | Sheet / record | Agreement |
|---|---|---|
| Theorem 1 (a)–(d) | N051 Theorem 6 (i), (ii); N052 Theorem 5 (i), (ii); `AUDIT.md`, Theorem 3 | yes; the weights are on N051 in the text after Theorem 6 |
| Theorem 2 | N051 Theorem 6 (iii); N052 Theorem 5 (ii); Theorem 4 | yes |
| Corollary 3 | N051 Theorem 6 (iv); Corollary 5 | yes; the vector measure β is only in the record |
| Corollary 4 | N051, after Theorem 6 | yes |
| Theorem 5, (1.6) | N051 Theorem 7; N052 Theorem 5 (iii); Theorem 2 | yes |
| Theorem 6 | N051, "What remains open"; Theorem 1 with erratum E1 | yes; "on all real densities" is said |
| Theorem 7 | not on the sheets; Proposition 6, checked twice | yes |

The paper claims nothing beyond this. The case 2 ≤ n ≤ d−2 is called open in the abstract and in Sections 1.1 and 1.8, as on the sheets. The items of `AUDIT.md` with one check only (3–6) are not in the paper.

## 7. Credits and references

- **[JN19]** (arXiv 1507.08329): quotation of Question 1.2(b) verbatim; Section 2.3 (pairing) and Proposition 3.1 (uniform rectifiability through the LCV condition of David and Semmes) as used. **[JN14]** (arXiv 1307.1156): Proposition 8.5 for good measures in the plane; correct. **[Tol26]**: Question 4.10 and the remark after it; correct up to finding 6. **[NToV14]**: credited for n = d−1. **Prat:** finding 7.
- **[CLL26]** Theorems 1.2, 1.3; **[EGM25]** Theorem 1.1; **[Cho90]** Lemma 2; **[DeM21]** introduction: described correctly.
- **[Flat], [HC], [RSF]:** compiled from the versions named in STATUS.md (md5 equal). All numbers of theorems, lemmas, sections and formulas that are quoted agree, and the hypotheses are satisfied at each place. In particular [HC, Lemma 5.3] holds for all 2 ≤ n < d, and [HC, Theorem 3(i)] is used for (n−1,d−1) with n−1 ≥ 2.
- Bibliographic data agree with Crossref (Federer: 767–772 there, 767–771 in the usual lists; no change needed). For [Cho90], which the query did not find, they agree with the title page of the paper.
- **Novelty:** 7 arXiv queries and one web search on 22 December 2026: no result on the first variation of the support of a reflectionless measure. "As far as we know … new" is justified.

## 8. Form

Author line and `pdfauthor` exactly `Curated by Paata Ivanisvili`; the disclosure sentence occurs exactly once, in one unnumbered Acknowledgments subsection before the bibliography; no names of companies or assistants, no e-mail addresses, no internal words. Three runs of `pdflatex`: no errors, warnings, overfull or underfull boxes. All 17 references are cited. The abstract and the introduction agree with the theorems.
