Curated by Paata Ivanisvili

# Paper audit 2: `paper/bumps-for-measures` (problem N019), draft 1

Final version, 22 December 2026, 03:57 PT (first version 03:55 PT). Audited: `main.tex` md5 `0defab31ca602c30a0960071da03ed80` (unchanged at the end of the audit), `main.pdf` md5 `aa2fa58ca255d966ca89b72a02d7e532`, 18 pages. The other auditor's files were not opened. `main.tex` was not changed.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 2, MINOR 10. Every numbered statement is correct as printed, and every proof is complete. This includes Sections 7 and 8, the example of Section 6.3 with densities, the last paragraph of Example 6.1 and Remark 3.2, which only the writer had checked. Both MAJOR findings are about the description of the literature; each is repaired by one or two sentences.

- **MAJOR 1 (abstract, C1).** "The known bump conditions use Orlicz norms of densities, and they make no sense for singular measures" is false. The conditions of Rahm–Spencer and Lerner with ψ(⟨μ⟩_Q) are known bump conditions without densities, and Rahm says that such results "apply to general measures"; the paper itself says so in Section 1.4. Replace "known" by "classical".
- **MAJOR 2 (Section 1.4, C2).** Missing: J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079 (19 December 2026, unrefereed), Theorem 1.1. For all pairs of Radon measures, common atoms included, the vector of the Riesz transforms is bounded in L² if and only if the two testing conditions on cubes hold. The paragraphs "General measures" and "Doubling measures" describe the state before this preprint ("If μ and ν are doubling, more is known").

`code_audit2/fixes.diff` (md5 `b293c682196e2ffb342be2cb94cc866a`, use `patch -p1`) contains all fixes. It was applied to the frozen file and compiled three times: no errors, no warnings, no undefined references, no overfull or underfull boxes, 18 pages.

## 1. Does the paper answer the question of the source?

Yes, in the sense of the restatement on the sheet N019. I compared the quotation with p. 22 of arXiv:1202.2406; it is exact. The source asks "how one can bump general measures?" and does not say what a bump is; the paper states this. Condition (1.8) is defined for all pairs of locally finite measures, implies the A₂ condition, gives the boundedness of T_μ for every Calderón–Zygmund operator T (smooth truncations, uniformly, as in the source), and is satisfied by all densities that satisfy the Orlicz condition (1.2). The sheet asks for a condition that "reduces to" an Orlicz bump for densities; the paper correctly claims only that (1.8) *contains* (1.2). Condition (1.4) has the first three properties and is simpler, but does not contain (1.2) (Example 6.1). The paper claims nothing beyond its theorems, except for the wording in W7.

## 2. Proofs

I read all proofs line by line and derived every estimate again. "Correct" means: statement correct as printed, all hypotheses there, proof complete.

| Statement | Result, and what I checked in particular |
|---|---|
| (1.5), equivalence with (1.4) | correct; all four sign cases of \|log a\|+\|log b\| ≤ \|log ab\| + 2 log⁺max |
| Lemma 2.1 | correct; the shifted lattice is nested, and distance ≥ 2^(−k)/3 ≥ h |
| Lemmas 2.2, 2.3 | correct; a point of U lies in m cubes strictly inside Q (m−1 between, and the cube itself) |
| (2.2), Lemma 2.4 | correct |
| Lemma 2.5 (testing, 1 < p < ∞) | correct; every stopping cube has one parent, the sets E′_R are disjoint, h_R is constant on the children, Σ‖g_R‖^p′ ≤ 1+2(p′)^p |
| Lemma 3.1 | correct; kernel bound with 2^(n+3)‖χ′‖C_K t, uniform continuity, comparison of K_δ with the kernel of φ_δ∗T(φ_δ∗·), Schur's test |
| Theorem 1.3 (Section 3) | correct; duality step, regularization with the grid, Q ⊂ Q^♯ ⊂ R_Q in both cases, constants 18ⁿ/η, three generations for the small cubes, Lemma 2.2. The constant does not depend on p |
| Remark 3.2 | correct. For Theorem 1.3 of Rahm with order 0 and arbitrary measures I checked the claim independently, by the method of Proposition 7.3. His Theorem 1.2 is void for singular measures (W8) |
| Theorem 1.1(a) (Section 4) | correct; at most 2.9X_m+2 ≤ 5X_m values of i, 80 = 2·2·20, 2^(1/(1+ε)) ≤ 2 |
| Lemmas 5.1, 5.2, 5.3 | correct; no doubling condition is used |
| Theorem 1.2 | correct |
| Theorem 1.4(a)–(d), Theorem 1.1(b) | correct; also for all ν with ν({0}) = 0. In (b) ψ takes each value 1/θ_k exactly n times on the powers of 2 |
| Section 6.3 (singular measures; densities) | correct; the density of ν is not in L log L, and Φ(t) ≥ ct log t |
| Examples 6.1–6.3 | correct, also the last paragraph of 6.1 |
| Remark 6.4 | correct, if "dilation" means the image of the measure under x ↦ tx (W4) |
| **Proposition 7.3** | correct. i(F) increases strictly along the principal cubes, so Σ_(F∋x) m_(i(F)−j) ≤ 2H_ψ; within a class ⟨μ⟩_Q varies by < 2 and ⟨ν⟩_Q by < 2^p; the estimate of the sum by ρ_i; ν(N_F ≥ q) ≤ 2^(p+1−q)ν(P); the factor 2^(1−j)⟨μ⟩_F ≤ 4⟨μ⟩_P. This proves (6.4) of Lerner's paper, with the constant C(p)H_ψ, for all measures |
| **Proposition 7.1(a), (b)** | correct. (b): a^(p−1)bψ(a) ≤ M implies b^r a ≤ M^r/ψ(a) because r ≥ 1 and ψ ≥ 1; the three cases for ψ̃; Σ1/ψ̃(2^k) < ∞ |
| **Proposition 7.2** | correct in both directions |
| **Remark 7.4** | correct, if the preprint of Pavlov is. I read his Sections 3 and 4: the bump condition is used only through his (23), for cubes of the sparse family, and the second weight only through its masses on these cubes |
| **Proposition 8.1, Corollary 8.2** | correct; ‖T_S‖ ≤ C(n), kernel bounds by summing over generations, gluing Σ2^(−j)T_(S_j), Fatou's lemma. In the corollary the reference to 8.1 is missing (W5) |
| Cantor measure (Section 8.1) | correct; Σ over the generations of ω is 9/5 each, so N₂ = ∞ for every choice of the points |
| Proposition 8.3 | correct; random splitting, 1 + 1 + 4 = 6 |
| Section 8.3 (1) | correct for the three conditions; the necessary condition needs "without common atoms" (W6) |

Numerical sanity check (evidence only): `check_prop73.py`, `check_prop73.txt`. On random finite trees with extremal ν the quotient of the two sides of (7.3), without C(p), stays below 0.16 for p ≤ 2, below 0.5 for p = 3 and below 3 for p = 4; 200,000 samples of the inequality for ψ̃ show no violation.

## 3. Findings

Exact old and new texts are in the appendix; the labels are those of the appendix.

**MAJOR**: C1 and C2 (C2a–C2d), see above.

**MINOR**
1. **C3 (credit, Section 7).** The source has a second question, in §5.1: "can one 'bump' only one weight to get the two weight estimate?" Proposition 7.1(b) answers it for bumps by the averages and p = 2 (yes), and the example after it answers it for Orlicz bumps (no). The paper does not say so. I added this, an example with two densities (1 on [0,1)ⁿ and (1+|x|)ⁿ), and the companion paper that has the negative answer for weights.
2. **C4 (credit, Section 1.4).** Zhou's last section also outlines the case without the doubling condition.
3. **W1.** "but it is not sufficient": refer to Theorem 1.1(b), which proves it.
4. **W2.** Wu's theorem shows that the *estimate* fails with the sum Λ_Q(μ)+Λ_Q(ν); say so.
5. **W3.** All numbers of external theorems are those of the arXiv versions; say it once for all papers.
6. **W4 (Remark 6.4).** For densities one usually dilates by w(x/t), and then the averages, and so the bumps, are invariant. The remark is right for images of measures; define them.
7. **W5 (Corollary 8.2).** The converse uses Proposition 8.1; the proof does not mention it.
8. **W6 (Section 8.3 (1)).** "a pair without common atoms".
9. **W7 ("What is new").** "the bounds for T_μ and measures with a singular part" is too broad; it is the sufficiency of bumps by the averages.
10. **W8 (Remark 3.2).** Entropy bumps are infinite for measures with a singular part, so Theorem 1.2 of Rahm says nothing for them.

No fix changes a statement or a proof.

## 4. Citations, checked in the originals

Opened (arXiv versions, and the preprint of Pavlov): NRTV (§§1, 5.1, 5.2), Liaw–Treil (Proposition 2.12, §3.3, Theorems 3.4, 5.1), Lerner 2016 (definitions, Theorem 3.1), Lerner 2022 (complete), Rahm–Spencer (complete), Rahm (complete), Li (Theorem 5.5, Remark 5.7), Cruz-Uribe–Reznikov–Volberg (Conjectures 1, 2), Nazarov–Reznikov–Volberg (§1.2), Lacey 2016 (Theorem D), Treil–Volberg (Section 1), Wu (Theorem 1.5), Zhou (abstract, Sections 1 and 8), Pavlov (complete), Hänninen–Hytönen–Li (Theorem 1.2), Hytönen (abstract), Lacey–Sawyer–Uriarte-Tuero (§1, §10), Lacey–Wick (Theorem 1.4), Alexis–Sawyer–Uriarte-Tuero v5 (Theorem 2), Alexis–Luna-Garcia–Sawyer–Uriarte-Tuero v6 (§7.3), Kakaroumpas–Treil (Theorem 1.4), the MathOverflow post. All quotations, numbers and attributions are right, apart from the findings above. In particular: Theorem 1.1(a) for densities follows from Lerner's Theorem 4.1 (ν₂(t) ≤ C(1+|log t|)^(1+ε)); (6.4) is his conjecture; Rahm's Conjecture 2.1 with order 0 is Proposition 7.1(a) for sparse operators; the pair of densities in Section 6.3 is in Rahm's Section 2; the measures of Lacey, Sawyer and Uriarte-Tuero have the weights (2/9)^k, and the Hilbert transform is bounded for one choice of the points and unbounded for another.

All bibliographic data with a DOI agree with the registries (Crossref, DataCite). Zygmund's book was not opened; Chapter V, §7 of the second edition is the section on Riesz products.

## 5. Novelty

Searched on 22 December 2026: arXiv (14 queries on bumps, two-weight inequalities and general measures; all postings of November and December 2026 in twelve categories, locally), Crossref, zbMATH, HAL, DataCite (Zenodo and other repositories, 8 queries), the works citing Lerner 2022, Rahm–Spencer and the source, the servers hexagonmath.org and aixiv.online (complete lists), and the catalogue of the author Z. He of World Research State (all titles and all descriptions; the site itself has no search function). I found no bump condition for T_μ with singular measures, no one-sided condition by averages, no exact condition as in Proposition 7.2, and no proof of Lerner's inequality (6.4). Two titles of Z. He on separated bumps concern fractional operators. So "new as far as we know" is justified for the list in "What is new", with the wording of W7. The inequality of Proposition 7.3 was conjectured by Lerner; the paper says so.

## 6. House style

Author line and pdfauthor are exactly "Curated by Paata Ivanisvili"; PDF creator and producer are empty. The Acknowledgments contain exactly the prescribed sentence, once. No other product, company, model or assistant is named; no e-mail address. No internal jargon. The writing is clear and short. In the draft the last page has a single reference; after the fixes it has five.

## 7. Optional extension: open point (2) can be answered

`code_audit2/optional_1.diff` (md5 `a1da05a1eccd05b2ed165bd539215721`; applies to the frozen file and also after `fixes.diff`; compiled, no warnings) extends Proposition 7.2 to all exponents. **It needs a second check before it is used.**

*Statement.* Let 1 < p < ∞, q = max{1, p−1}, and let θ ≥ 1 be nondecreasing. All T_μ are bounded from L^p(μ) to L^p(ν) for all pairs with sup_Q ⟨μ⟩_Q^(p−1)⟨ν⟩_Q θ(max{⟨μ⟩_Q, ⟨ν⟩_Q}) < ∞ if and only if ∫₁^∞ dt/(t θ(t)^(1/q)) < ∞.

*Proof (complete text in the diff).* For p > 2 take the power 1/(p−1) = p′−1 of the condition and pass to the adjoint. For p ≤ 2 put ψ = θ on (1,∞) and ψ(t) = min{θ(t^(−s)), t^(−s)} on (0,1], s = (p−1)/2; then a^(p−1)bψ(a) ≤ max{M,1}, and Proposition 7.1(b) applies. Conversely take μ = δ₀ and ν = Σ_k 2^(−knp) θ(2^(kn))^(−1) δ at 2^(−k)e₁: the condition holds with the constant 2, but the first Riesz transform is unbounded. The diff also has a remark: for p < 2 the finiteness of M₂ alone is not sufficient.

**Recommendation.** The writer asks whether Proposition 7.2 and the case p = 2 of Proposition 7.1(b) should become the main result. I confirm both statements. They are stronger than Theorem 1.1, and I suggest to state them as a theorem in Section 1.3 and to mention them in the abstract; the sheet N019 could be supplemented in the same way.

## 8. Limits

I did not verify Pavlov's preprint in full; it is used only in Remark 7.4. The theorems of Lerner (2016) and the testing theorems are published; Lemma 2.5 is proved in the paper.

## Appendix: exact replacements (every old text occurs once in the frozen `main.tex`)

**C1**

Old:
```
The known bump conditions use Orlicz norms of densities, and they make no sense for singular measures.
```
New:
```
The classical bump conditions use Orlicz norms of densities, and they make no sense for singular measures.
```

**C2a**

Old:
```
after earlier work of Nazarov, Treil and Volberg \cite{NTV10} under a pivotal condition. For positive dyadic operators a post on MathOverflow \cite{Tk} describes, with a sketch of a proof, a characterization by a factorization into two Carleson sequences; \eqref{eq:joint} gives such a factorization.
```
New:
```
after earlier work of Nazarov, Treil and Volberg \cite{NTV10} under a pivotal condition. For the vector of the Riesz transforms Li, Shen, Volberg and Wick \cite[Theorem~1.1]{LSVW} (unrefereed preprint of 19~December 2026) characterize the boundedness for all pairs of measures by the two testing conditions on cubes. For positive dyadic operators a post on MathOverflow \cite{Tk} describes, with a sketch of a proof, a characterization by a factorization into two Carleson sequences, and it points out that this leads to many bump conditions; \eqref{eq:joint} gives such a factorization.
```

**C2b**

Old:
```
If $\mu$ and $\nu$ are doubling, more is known about testing conditions. Together with an $A_2$ condition with tails they characterize the boundedness of the Hilbert transform by the results of \cite{NTV10}, see \cite[\S1]{LSU}, and the boundedness of the vector of the Riesz transforms by a theorem of Lacey and Wick \cite[Theorem~1.4]{LW}.
```
New:
```
If $\mu$ and $\nu$ are doubling, characterizations by testing conditions and an $A_2$ condition with tails were known before: for the Hilbert transform by the results of \cite{NTV10}, see \cite[\S1]{LSU}, and for the vector of the Riesz transforms by a theorem of Lacey and Wick \cite[Theorem~1.4]{LW}.
```

**C2c**

Old:
```
(For the Hilbert transform, general measures with common atoms were treated by Hyt\"onen \cite{Hy}.)
```
New:
```
(See also \cite[\S3.3]{LT}. For the Hilbert transform, general measures with common atoms were treated by Hyt\"onen \cite{Hy}, and for the vector of the Riesz transforms in \cite{LSVW}.)
```

**C2d**

Old:
```
\bibitem{LT}
```
New:
```
\bibitem{LSVW}
J.~Li, C.-Y.~Shen, A.~Volberg, and B.~D.~Wick, \emph{Two-weight {$T1$} theorem for the {R}iesz transform}, unrefereed preprint (2026), arXiv:2612.32079.

\bibitem{LT}
```

**C3a**

Old:
```
Part (b) of Proposition~\ref{thm:separated} has no analogue for Orlicz bumps. If $\mu=\delta_0$ and
```
New:
```
Nazarov, Reznikov, Treil and Volberg also ask whether it is enough to bump one of the two weights \cite[\S5.1]{NRTV}. For $p=2$ and bumps by the averages this is true, by part (b) of Proposition~\ref{thm:separated}. For Orlicz bumps it is false. If $\mu=\delta_0$ and
```

**C3b**

Old:
```
because $\int|x|^{-2n}\,d\nu=\infty$. So a bump on the density of one of the two measures is not sufficient.
```
New:
```
because $\int|x|^{-2n}\,d\nu=\infty$. The densities $\one_{[0,1)^n}$ of $\mu$ and $(1+|x|)^n$ of $\nu$ have the same properties, because the first Riesz transform of $\one_{[0,1)^n}$ is at least $c|x|^{-n}$ if $2x_1\ge|x|$ and $|x|$ is large; see also \cite{Rem}. So a bump on the density of one of the two measures is not sufficient.
```

**C3c**

Old:
```
\bibitem{HHL}
```
New:
```
\bibitem{Rem}
Curated by Paata Ivanisvili, \emph{Four remarks on questions of F.~Nazarov and coauthors}, companion preprint, 2026.

\bibitem{HHL}
```

**C4**

Old:
```
proved the conjecture for $p=2$ and a class of doubling Young functions, and Pavlov
```
New:
```
proved the conjecture for $p=2$ and a class of doubling Young functions and outlined the general case, and Pavlov
```

**W1**

Old:
```
necessary for the boundedness of the vector of the Riesz transforms \cite[Theorem~5.1]{LT}, but it is not sufficient. Therefore
```
New:
```
necessary for the boundedness of the vector of the Riesz transforms \cite[Theorem~5.1]{LT}, but it is not sufficient; see Theorem~\ref{thm:onelog}(b) below. Therefore
```

**W2**

Old:
```
So, for suitable $A$, the product $\Lambda_Q(\mu)\Lambda_Q(\nu)$ in \eqref{eq:joint} cannot be replaced by the sum $\Lambda_Q(\mu)+\Lambda_Q(\nu)$.
```
New:
```
So, for suitable $A$, the estimate in Theorem~\ref{thm:joint}(a) fails if the product $\Lambda_Q(\mu)\Lambda_Q(\nu)$ in \eqref{eq:joint} is replaced by the sum $\Lambda_Q(\mu)+\Lambda_Q(\nu)$.
```

**W3**

Old:
```
Constants $C$ may change from line to line; $C(\dots)$ depends only on the quantities in the brackets.
```
New:
```
Constants $C$ may change from line to line; $C(\dots)$ depends only on the quantities in the brackets. The numbers of theorems, formulas and sections of papers that are available on arXiv refer to the arXiv versions.
```

**W3b**

Old:
```
\href{https://doi.org/10.1090/proc/15712}{doi:10.1090/proc/15712}; arXiv:2008.05866. The numbers of formulas and sections refer to the arXiv version.
```
New:
```
\href{https://doi.org/10.1090/proc/15712}{doi:10.1090/proc/15712}; arXiv:2008.05866.
```

**W3c**

Old:
```
\href{https://doi.org/10.1007/s10476-023-0204-8}{doi:10.1007/s10476-023-0204-8}; arXiv:2101.02123. The numbers of statements refer to the arXiv version.
```
New:
```
\href{https://doi.org/10.1007/s10476-023-0204-8}{doi:10.1007/s10476-023-0204-8}; arXiv:2101.02123.
```

**W4a**

Old:
```
Condition \eqref{eq:A2} is invariant under dilations, but the bumps $\psi(\ave\mu_Q)$ are not. This cannot be avoided.
```
New:
```
For $t>0$ let $\sigma_t$ be the image of the measure $\sigma$ under $x\mapsto tx$. Condition \eqref{eq:A2} holds for $\mu$ and $\nu$ if and only if it holds for $\mu_t$ and $\nu_t$, but $\ave{\mu_t}_{tQ}=t^{-n}\ave\mu_Q$, and so the bumps $\psi(\ave\mu_Q)$ depend on the scale. This cannot be avoided.
```

**W4b**

Old:
```
If $\Lambda$ is invariant under dilations, then $\Lambda_Q(\delta_0)=L$
```
New:
```
If $\Lambda_{tQ}(\sigma_t)=\Lambda_Q(\sigma)$ for all $t$, $Q$ and $\sigma$, then $\Lambda_Q(\delta_0)=L$
```

**W5**

Old:
```
and we can apply Theorem~\ref{thm:transfer}. Conversely, let $N_p(\mu,\nu)<\infty$. If we take
```
New:
```
and we can apply Theorem~\ref{thm:transfer}. Conversely, if all $T_\mu$ are bounded, then $N_p(\mu,\nu)<\infty$ by Proposition~\ref{prop:converse}. If we take
```

**W6**

Old:
```
By Corollary~\ref{cor:testing}, a pair for which all Calder\'on--Zygmund operators are bounded from $L^2(\mu)$ to $L^2(\nu)$ satisfies
```
New:
```
By Corollary~\ref{cor:testing}, a pair without common atoms for which all $T_\mu$ are bounded from $L^2(\mu)$ to $L^2(\nu)$ satisfies
```

**W7**

Old:
```
the following is new: the bounds for $T_\mu$ and measures with a singular part; the condition
```
New:
```
the following is new: the sufficiency of bumps by the averages for $T_\mu$ and measures with a singular part; the condition
```

**W8**

Old:
```
in the case of the usual sparse operators, carry over to $T_\mu$ and arbitrary measures.
\end{remark}
```
New:
```
in the case of the usual sparse operators, carry over to $T_\mu$ and arbitrary measures. (Theorem~1.2 there is about entropy bumps, which are infinite for measures with a singular part, see Section~\ref{ss:known}.)
\end{remark}
```
