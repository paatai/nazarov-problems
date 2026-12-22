Curated by Paata Ivanisvili

# Paper audit 2: `paper/bumps-for-measures` (problem N019), draft 1

Final version, 22 December 2026, 04:09 PT. Audited: `main.tex` md5 `0defab31ca602c30a0960071da03ed80`, `main.pdf` md5 `aa2fa58ca255d966ca89b72a02d7e532`, 18 pages; both files are unchanged at the end of the audit. I did not open the files of the other auditor, and I did not change `main.tex`.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 2, MINOR 12. Every theorem, proposition, lemma, corollary, remark and example is correct as printed, and every proof is complete. Both MAJOR findings concern the description of the literature. Each is repaired by one or two sentences.

- **MAJOR 1 (abstract; C1).** "The known bump conditions use Orlicz norms of densities, and they make no sense for singular measures" is false. The conditions with ψ(⟨μ⟩_Q) of Rahm–Spencer and Lerner are known bump conditions and use no densities, and Rahm says that his results "apply to general measures". The paper says this itself in Section 1.4. Replace "known" by "classical".
- **MAJOR 2 (Section 1.4; C2a–C2d).** Missing: J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079 (19 December 2026, unrefereed). By its Theorem 1.1 the vector of the Riesz transforms is bounded from L²(μ) to L²(ν) if and only if the two testing conditions on cubes hold, for all pairs of Radon measures, also with common atoms. The paragraphs "General measures" and "Doubling measures" and the remark on common atoms describe the state before this preprint.

`code_audit2/fixes.diff` (md5 `b293c682196e2ffb342be2cb94cc866a`, `patch -p1`) contains all fixes (20 replacements). Tested on a copy of the audited file, three runs: no errors, no warnings, no undefined references, no overfull or underfull boxes, 18 pages. No fix changes a statement or a proof.

## 1. Does the paper answer the question of the source?

Yes, in the sense of the restatement on the sheet N019. The quotation agrees word for word with p. 22 of arXiv:1202.2406 (Section 5.2). The source asks "how one can bump general measures?" and fixes no notion of bump; the paper says so. Condition (1.8) of the paper is defined for all pairs of locally finite measures, implies the A₂ condition, and gives the boundedness of T_μ for every Calderón–Zygmund operator T, in the sense of the source (smooth truncations, uniformly). It holds for all densities with the Orlicz condition (1.2). The sheet asks for a condition that "reduces to" an Orlicz bump for densities. The paper claims less, and correctly: (1.8) *contains* (1.2). Condition (1.4) has the first three properties and is simpler, but does not contain (1.2) (Example 6.1).

The claims agree with the sheet. Sections 7 and 8 go beyond it. Proposition 7.1(b) also answers a second question of the source for bumps by averages; the paper does not say so (C3).

## 2. Proofs

I read all proofs line by line, twice, and checked every estimate. "Correct" means: the statement is correct as printed and the proof is complete.

**Statements that had not been checked twice before.** According to `STATUS.md` these are (1.5), Lemma 2.2, Lemma 2.5 for p ≠ 2, Remark 3.2, Theorem 1.4(a) for all ν with ν({0}) = 0, Section 6.3, Examples 6.1 and 6.3, Remark 6.4, all of Section 7 and all of Section 8. **For each of them: proof complete and correct.** For Remark 7.4 this holds under the assumption that the theorem of Pavlov, which it quotes, is true.

| Statement | Result, and what I checked in particular |
|---|---|
| (1.5) and its equivalence with (1.4) | correct; all sign cases of \|log a\| + \|log b\| ≤ \|log ab\| + 2 log⁺max{a,b} |
| Lemma 2.1 | correct; the shifted intervals are nested; endpoints of the two kinds have distance ≥ 2^(−k)/3 ≥ h |
| Lemmas 2.2, 2.3, 2.4, (2.1), (2.2) | correct; in 2.2 a point of U lies in m cubes strictly inside Q (at least m−1 between, and the cube of the class itself) |
| Lemma 2.5 (all 1 < p < ∞) | correct; a stopping cube has one parent, the sets E′_R are disjoint, h_R is constant on the cubes of ch(R), and ch(R) ⊂ 𝓕₁ gives Σ‖g_R‖^p′ ≤ 1 + 2(p′)^p |
| Lemma 3.1 | correct; the kernel estimate with 2^(n+3)‖χ′‖_∞C_K t, uniform continuity, comparison of K_δ with the kernel of φ_δ∗T(φ_δ∗·), Schur's test |
| Theorem 1.3 | correct; the duality step, the regularization, Q ⊂ Q^♯ ⊂ R_Q in both cases, the constant 18ⁿ/η, at most three generations in [3κ, 18κ); the constant does not depend on p |
| Remark 3.2 | correct; see W8 for the theorem on entropy bumps |
| Theorem 1.1(a) | correct; at most 2.9X_m + 2 ≤ 5X_m values of i, constants 20, 80, 160 |
| Lemmas 5.1, 5.2, 5.3, Theorem 1.2 | correct; no doubling condition is used |
| Theorem 1.4(a)–(d), Theorem 1.1(b) | correct; in (b) each value 1/θ_k is taken at exactly n powers of 2 |
| Section 6.3 | correct; singular measures (all cases of X and Y) and densities (v is not in L log L; Φ(t) ≥ ct log t) |
| Examples 6.1–6.3 | correct, also the last paragraph of 6.1 |
| Remark 6.4 | correct, if "dilation" means the image of the measure under x ↦ tx (W4) |
| Proposition 7.3 | correct. i(F) increases strictly along the chain of principal cubes, so Σ_(F∋x) m_(i(F)−j) ≤ 2H_ψ. Inside a class ⟨μ⟩_Q varies by a factor < 2 and ⟨ν⟩_Q by a factor < 2^p. The two cases for N_F and Hölder's inequality with the weights ρ_i. ν(P ∩ {N_F ≥ q}) ≤ 2^(p+1−q)ν(P). 2^(1−j)⟨μ⟩_F ≤ 4⟨μ⟩_P. The sum over j and s converges. This proves the inequality (6.4) that Lerner conjectured, for all measures |
| Proposition 7.1(a), (b) | correct. In (b): a^(p−1)b ≤ M/ψ(a) gives b^r a ≤ M^r/ψ(a), because r ≥ 1 and ψ ≥ 1; the monotonicity of ψ̃, the convergence of Σ1/ψ̃(2^k), and the four cases for b^r a ψ̃(b) ≤ M^r |
| Proposition 7.2 | correct in both directions |
| Remark 7.4 | correct, given Theorem 1.2 of Pavlov (unrefereed). In his proof the bump condition enters only through (23), for cubes of the sparse family, and the second weight only through its masses on these cubes |
| Proposition 8.1 | correct; C_(T_S) ≤ C(n) (L² bound with the maximal operator, kernel bounds by summation over the generations), gluing with Σ2^(−j)T_(S_j), Fatou's lemma; the diagonal has measure 0 because there are no common atoms |
| Corollary 8.2 | correct; the proof does not mention that it uses Proposition 8.1 (W5) |
| Cantor measure (Section 8.1) | correct; σ(I) = (9/5)(2/9)^k, the product of the averages is 9/5, every generation contributes 9/5, so N₂ = ∞ for every choice of the points z_I |
| Proposition 8.3 and the sentence after it | correct; 1 + 1 + 4 = 6 |
| Section 8.3 (1) | correct; the last claim needs "without common atoms" (W6) |

**The six points of `STATUS.md`, "What a referee should check first".** 1. Proposition 7.1(b): ψ̃ and (7.6) are correct, and I did not find the statement in the literature (Section 5). 2. Proposition 7.3: correct. 3. Proposition 7.2: correct; it can be extended to all p (Section 7). 4. Proposition 8.1: correct. 5. Section 3.3: correct. 6. Section 1.4: two corrections are necessary (C1, C2), and some credits can be more precise (C3, C4, M3, M4, W2, W7, W8).

*Numerical check (evidence only).* `check_prop73.py`, `check_prop73.txt`: random finite trees, ν as large as the condition allows. The quotient of the left side of (7.3) and H_ψM₁μ(R) was at most 0.16 for p = 1.1, 1.5 and 2, 0.41 for p = 3 and 2.8 for p = 4. For ψ̃ there was no violation in 200,000 samples.

## 3. Findings

The exact old and new texts are in the appendix, under the labels in brackets.

**FATAL:** none. **MAJOR:** C1; C2 (C2a, C2b, C2c, C2d). See above.

**MINOR**
1. **C3 (Section 7; C3a–C3c).** The source also asks (Section 5.1): "can one 'bump' only one weight to get the two weight estimate?" For p = 2 and bumps by the averages Proposition 7.1(b) says yes. For Orlicz bumps the answer is no, by the example that follows it. I added this, an example with two densities (1 on [0,1)ⁿ and (1+|x|)ⁿ), and a reference to the companion paper that contains the negative answer for weights.
2. **C4 (Section 1.4).** Zhou also outlines the case without the doubling condition (his Section 8, and his abstract).
3. **M3 (Section 1.4; in C2a).** The post on MathOverflow itself points out that the factorization leads to many bump conditions. Say so.
4. **M4 (Section 8.2; in C2c).** Liaw and Treil also treat common atoms (their Section 3.3). Add the reference.
5. **W1 (Section 1.1).** "but it is not sufficient" has no reference; Theorem 1.1(b) proves it.
6. **W2 (Section 1.4).** Wu proves that no estimate with a constant independent of the weights is possible. So what fails with the sum Λ_Q(μ) + Λ_Q(ν) is the *estimate* in Theorem 1.2(a). Say this.
7. **W3 (W3, W3b, W3c).** The numbers of theorems in other papers are those of the arXiv versions. This is said for two papers only; say it once for all.
8. **W4 (Remark 6.4; W4a, W4b).** Define the dilation of a measure. For densities one often uses w(x/t), and then the averages do not change.
9. **W5 (Corollary 8.2).** The converse needs Proposition 8.1; mention it in the proof.
10. **W6 (Section 8.3 (1)).** Add "without common atoms".
11. **W7 ("What is new").** "the bounds for T_μ and measures with a singular part" is too broad, because of the T1 theorems. New is the sufficiency of bumps by the averages.
12. **W8 (Remark 3.2).** Theorem 1.2 of Rahm is about entropy bumps. These are infinite for measures with a singular part, so for them only his Theorem 1.3 says something.

## 4. Citations

*Opened, and the quoted statements compared with the original* (arXiv versions; Pavlov: the version of 20 December 2026): NRTV (Theorem 1.2, §§5.1, 5.2); Liaw–Treil (Proposition 2.12, Theorems 3.4, 5.1, §3.3); Lerner 2013 (abstract, Theorems 1.1–1.3); Lerner 2016 (Theorem 3.1); Lerner 2022 (Propositions 3.1–3.3, Theorem 4.1, §§5, 6, (6.4)); Rahm–Spencer (Theorem 1.2); Rahm (Section 1, Theorems 1.2, 1.3, Section 2, Conjecture 2.1); Li (Theorem 5.5, Remark 5.7); Cruz-Uribe–Reznikov–Volberg (Conjecture 1); Nazarov–Reznikov–Volberg (condition (5) and the conjecture after it); Lacey 2016 (Theorem D); Treil–Volberg 2016 (abstract, Section 1); Lacey–Spencer (abstract, Section 1); Wu (Theorem 1.5); Zhou (abstract, Section 8); Pavlov (Theorem 1.2 and its proof); Hänninen–Hytönen–Li (Theorem 1.2); Lacey–Sawyer–Uriarte-Tuero (§§1, 10); Lacey–Wick (Theorem 1.4, Proposition 1.8); Alexis–Sawyer–Uriarte-Tuero, version 5 (Theorem 2); Alexis–Luna-Garcia–Sawyer–Uriarte-Tuero, version 6 (§7.3); Kakaroumpas–Treil (Theorem 1.4); Hytönen (abstract); the post on MathOverflow. All quotations and numbers are right. The attributions are right, apart from the findings above. In particular:
- For densities Theorem 1.1(a) follows from Lerner's Theorem 4.1, as the paper says.
- (6.4) is his conjecture. He says that Theorem 4.1 proves it for the cubes with average > 1; the paper describes this correctly.
- Proposition 7.1(a) for sparse operators is Rahm's Conjecture 2.1 with α = 0.
- The papers of Rahm–Spencer, Lerner and Rahm cite NRTV, but do not mention its question on general measures, as the paper says.

*Checked by title or abstract only* (they are quoted without a theorem number): Lacey–Sawyer–Shen–Uriarte-Tuero, Lacey 2014, Lacey–Sawyer–Uriarte-Tuero 2009, Nazarov–Treil–Volberg 2010, Treil 2015. *Not opened, bibliographic data only:* Nazarov–Treil–Volberg 1999, Pérez, Zygmund (that Chapter V, §7 treats Riesz products is from memory).

The data of all references with a DOI agree with Crossref or DataCite. For Lacey–Spencer the registry has no page numbers.

## 5. Novelty

Searches on 22 December 2026:
- arXiv, 14 queries (bumps, two-weight inequalities, general or singular measures, sparse operators), and all postings of November and December 2026 in a local list; DataCite, 8 queries (Zenodo and other repositories; Zenodo itself was not contacted); HAL, 5; zbMATH, 6; Crossref, 4.
- The works that cite the source (34), Rahm–Spencer (11), Lerner 2022 (9), Li (38) and Rahm (3), according to a citation index.
- Lists of the servers hexagonmath.org and aixiv.online.
- World Research State: its texts by Z. He, by titles and descriptions in our local catalogue. The site has no search function.

I found no bump condition for T_μ that covers singular measures, no one-sided condition by averages as in Proposition 7.1(b), no exact condition as in Proposition 7.2, and no proof of Lerner's inequality (6.4). Nearest: two notes of Z. He of 4 December 2026 on separated bumps for fractional operators, and the T1 theorem of MAJOR 2, which is a characterization by testing and not a bump condition. So "as far as we know, the following is new" is justified, with the wording of W7.

*Note for the coordination of the two papers.* The draft `paper/separated-bumps` proves the inequality of Proposition 7.3 for weights by another method and lists it as new. The present paper cites it. That draft does not cite the present paper; one sentence there would be useful.

## 6. House style

In order. The author line and the PDF author are exactly "Curated by Paata Ivanisvili"; PDF creator and producer are empty. The Acknowledgments consist of the prescribed sentence, which occurs exactly once. No other product, company, model or assistant is named, and there is no e-mail address. No internal jargon. The text is clear and short. In the draft the last page contains a single reference; after the fixes it contains five.

## 7. Optional extension: open point (2) has an answer

`code_audit2/optional_1.diff` (md5 `a1da05a1eccd05b2ed165bd539215721`) extends Proposition 7.2 to all exponents and deletes open point (2). It applies after `fixes.diff` and also to the audited file; compiled without warnings. **It needs a second check before it is used.**

*Statement.* Let 1 < p < ∞, q = max{1, p−1}, and let θ ≥ 1 be nondecreasing. The following are equivalent: (i) ∫₁^∞ dt/(t θ(t)^(1/q)) < ∞; (ii) for all μ, ν with sup_Q ⟨μ⟩_Q^(p−1)⟨ν⟩_Q θ(max{⟨μ⟩_Q, ⟨ν⟩_Q}) < ∞ all T_μ are bounded from L^p(μ) to L^p(ν).

*Idea of the proof (complete in the diff).* If p > 2, the power 1/(p−1) = p′−1 of the condition is the condition for the adjoint, for p′ and θ^(1/(p−1)). Let p ≤ 2. Put ψ = θ on (1,∞) and ψ(t) = min{θ(t^(−s)), t^(−s)} on (0,1], s = (p−1)/2. Then ⟨μ⟩^(p−1)⟨ν⟩ψ(⟨μ⟩) is bounded, and Proposition 7.1(b) applies. If (i) fails, take μ = δ₀ and the sum ν of the point masses 2^(−knp)/θ(2^(kn)) at 2^(−k)e₁: the condition holds with the constant 2, but the first Riesz transform is unbounded.

The diff also contains a remark: for p < 2 the finiteness of M₂ alone is not sufficient. So in Proposition 7.1(b) it matters which of the two measures is bumped.

## 8. Recommendation

`STATUS.md` proposes to make Proposition 7.2 and the case p = 2 of Proposition 7.1(b) the main result if both audits confirm Section 7. I confirm it. Both statements are stronger than Theorem 1.1, and I suggest to state them as a theorem in Section 1.3 and in the abstract, and to supplement the sheet N019 in the same way.

## 9. Limits

The proofs of the quoted theorems were not checked. The main results use only one of them: Lerner's sparse domination theorem (2016, published). Pavlov's preprint is used only in Remark 7.4.

## Appendix: exact replacements

Every old text occurs exactly once in the audited `main.tex`.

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
