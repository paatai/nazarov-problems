Curated by Paata Ivanisvili

# INTEGRATION — target `cantor-sums-algebraic` (N189, N190)

Proposals for the coordinator. None of the central files was edited. Written 29 December 2026 (PT). Both problems keep `literature_status: PARTIALLY SOLVED`, `progress: partial`, `result: partial`.

## (a) `problems.yaml`, N189

**`our_status`** (complete new field):

> verified (passed hostile audit and blind reconstruction) — partial: the answer is yes for every pair of algebraic numbers. Let 0 < a, b < 1/2 be algebraic, d_a + d_b > 1 and log b/log a irrational. Then the convolution of μ_a with the λ-dilate of μ_b has a density in L^t for some t > 2, for every real algebraic λ ≠ 0, in particular for λ = 1. If 1/a or 1/b is neither an integer nor a Pisot number nor a Salem number (for example, if it is not an algebraic integer), this holds for every real λ ≠ 0. Examples: (1/a, 1/b) = (5/2, 5), (7/3, 9), (3 + √2, 3) for every real λ ≠ 0, and (2 + √3, 3), (1 + √2, q) with 5 ≤ q ≤ 25 for every algebraic λ ≠ 0. The method is that of an unrefereed preprint of S. Hokanson (22 December 2026), who proved the case of two integers, that is (a, b) = (1/3, 1/4), (1/3, 1/5), (1/3, 1/6), at every real algebraic λ ≠ 0; the case in which 1/a and 1/b have powers in the integers but are not both integers, for example (√10, 3), at every real λ ≠ 0 is in his second preprint. New as far as we can tell are the other pairs of algebraic numbers and the statement for every real λ. By a theorem of Shmerkin (Geom. Funct. Anal. 24 (2014)) the answer is also yes if a or b lies outside an exceptional set E of dimension 0, which is not explicit. So the question is open only for pairs with a and b in E of which at least one is transcendental; no explicit pair of this kind is known to us. For integers and Pisot numbers 1/a, 1/b the convolution is singular for a dense set of λ (Nazarov, Peres and Shmerkin); by the new theorem all these λ are transcendental. Earlier partial results: (A) an algorithm computes a number a* between 0.4608 and 0.4832 outside E, so for every λ ≠ 0 the convolution of μ_{a*} with the λ-dilate of μ_b has a density in L², for example for b = 1/3 and b = 1/4; (B) for the three pairs of integers an algorithm computes in every interval with positive rational end points a good λ*; (C) for every pair with log b/log a irrational the convolution is either absolutely continuous for every λ ≠ 0 or singular for a dense G_δ set of λ (zero–one law, proof under N190)

**`short_title`:** `Convolutions of two Cantor measures of total dimension above 1: absolute continuity for all pairs of algebraic contraction ratios`

**`papers`:** `cantor-sums-algebraic`, `cantor-sums`

**`target`:** `cantor-sums-algebraic` (before: `cantor-convolution-explicit-pair`)

**`status_refs`:** keep all present entries; in the first one the text can stay. Add after it:

```yaml
  - label: S. Hokanson, second unrefereed preprint of the same date (automated assistance disclosed by the author); several integer bases and arbitrary real digits; contains the pairs (a, b) for which 1/a and 1/b have powers in the integers and are not both integers, for example 1/a = √10, 1/b = 3, at every real λ ≠ 0
    url: https://github.com/shok-ing/maths-2026
    locator: papers/cantor-several-bases, commit c0dc6d1b50, Theorem 1.1
```

**`keywords`:** add `algebraic numbers`, `Subspace Theorem`, `linear forms in logarithms`, `Salem numbers`.

## (b) `problems.yaml`, N190

**`our_status`** (complete new field; the text on part (b) is the present one with small changes; the sentence on computed scalings λ* for the three pairs of integers is left out, because Hokanson's theorem contains more):

> verified (passed hostile audit and blind reconstruction) — partial. Part (a): the answer is yes for every pair of algebraic numbers. If 0 < a, b < 1/2 are algebraic, d_a + d_b > 1 and log b/log a is irrational, then C_a + λC_b has positive measure for every real algebraic λ ≠ 0, in particular for λ = 1; and for every real λ ≠ 0 if 1/a or 1/b is neither an integer nor a Pisot number nor a Salem number (proof under N189). For two integers 1/a, 1/b this is due to S. Hokanson (unrefereed preprint, 22 December 2026), whose method is used; for pairs with a or b outside an exceptional set E of dimension 0 it follows from a theorem of Shmerkin (2014). So part (a) is open only for pairs with a and b in E of which at least one is transcendental and for which Newhouse's thickness condition fails. Part (b): the answer depends on the pair of Pisot numbers. For a Pisot number θ with minimal polynomial P let Λ(θ) be the sum of the absolute values of the Laurent coefficients of 1/P on the unit circle (Λ(N) = 1/(N − 1) for integers). If 1/a and 1/b are Pisot numbers, log b/log a is irrational and Λ(1/a) + Λ(1/b) < 1, then C_a + λC_b has measure zero for a dense G_δ set of λ; by the result on part (a) all these λ are transcendental. This gives infinitely many pairs that are not both integers, also pairs without an integer, with d_a + d_b > 1, for example (3, α) with α the root > 1 of x^D − 5x^(D−1) ± 1, and ((3 + √13)/2, 2 + √5) (new as far as we can tell; for integers known from unrefereed preprints). If (1/a − 2)(1/b − 2) ≤ 1, then C_a + λC_b contains an interval for every λ ≠ 0 (Newhouse, Astels), for example for 1 + √2 and (3 + √5)/2, so the answer to (b) is negative for such pairs. It is also negative for infinitely many Pisot pairs with (1/a − 2)(1/b − 2) > 1, for example for 1/a = (3 + √17)/2 and 1/b = 2.6589… (the real root of x³ − 2x² − x − 2): there too C_a + λC_b contains an interval for every λ ≠ 0 (computer-assisted, exact arithmetic; proof in the paper, checked by both paper audits with own programs, no separate blind reconstruction). For every pair with log b/log a irrational the set of all λ ≠ 0 for which C_a + λC_b has measure zero is either empty or a dense G_δ set (a zero–one law; it combines known arguments of Pourbarat and of Peres, Schlag and Solomyak, and the statement was not found in the literature). For pairs with such a λ, for example for all multiplicatively independent integers 1/a, 1/b ≥ 3, C_a and a rescaled translate of C_b never have stable intersection. Intervals: for a = 0.2826 and b = 0.3755 the thickness condition fails, but C_a + λC_b contains an interval for every λ ≠ 0 (computer-assisted, exact arithmetic; of a kind known from a theorem of Pourbarat (2015)). Open: part (a) for the pairs named above; part (b) for the Pisot pairs covered by neither criterion, for example (1 + √2, q) with q = 5, 6, 7

**`short_title`:** `Sums C_a + λC_b of two Cantor sets: positive measure for all pairs of algebraic ratios at λ = 1; measure zero for a dense set of λ for infinitely many pairs of Pisot numbers 1/a, 1/b`

**`papers`:** `cantor-sums-algebraic`, `cantor-sums`. **`target`:** can stay `cantor-sums-pisot`, since part (b) is not changed; if one target per problem has to name the main result, take `cantor-sums-algebraic`.

**`status_refs`:** keep all; add the second preprint of S. Hokanson with the same text as under N189 (positive measure of C_a + λC_b instead of the density). **`keywords`:** add `algebraic numbers`, `Subspace Theorem`.

## (c) `catalog/openness/G_prob_comb.md` (one line for each block; the time is to be set by the coordinator)

Block of N189 (P058-Q2), after the line of 2026-12-29 (02:50 PM PT):

> - 2026-12-29 (PT): **partial result of this project: all pairs of algebraic numbers** (sheet N189, Theorem 1; hostile audit VALID and blind reconstruction of level 1, `targets/cantor-sums-algebraic/AUDIT.md`; paper `paper/cantor-sums-algebraic`, draft). For algebraic a, b with d_a + d_b > 1 and log b/log a ∉ ℚ the measure μ_a ∗ (μ_b ∘ S_λ^{−1}) has a density in L^t, t > 2, for every real algebraic λ ≠ 0, in particular λ = 1, and for every real λ ≠ 0 if 1/a or 1/b is not an integer, Pisot or Salem number. Method: S. Hokanson's preprint on integers, extended to number fields. Literature status unchanged: PARTIALLY SOLVED. Open: pairs in E × E of which at least one number is transcendental (E = the exceptional set in Shmerkin, GAFA 24 (2014), Theorem 1.3); no explicit pair of this kind is known.

Block of N190 (P058-Q3), after the line of 2026-12-29 (02:50 PM PT):

> - 2026-12-29 (PT): part (a) for all pairs of algebraic numbers (sheet N190, Theorem E; proof under N189, `targets/cantor-sums-algebraic/AUDIT.md`): Leb(C_a + λC_b) > 0 for every real algebraic λ ≠ 0. So every null scaling of a pair of algebraic numbers is transcendental. Literature status unchanged: PARTIALLY SOLVED. Open: (a) for pairs in E × E below the thickness line of which at least one number is transcendental; (b) for the Pisot pairs covered by neither criterion, for example (1 + √2, q), q = 5, 6, 7.

`OPEN_STATUS.md` contains the same blocks; it should follow from the usual script.

## (d) `PROGRESS.md` (one entry)

> - 2026-12-29 (PT) — **N189, N190 (stay partial): sums of two central Cantor sets, all pairs of algebraic ratios.** For algebraic a, b with d_a + d_b > 1 and log b/log a irrational the convolution μ_a ∗ μ_b has a density in L^t for some t > 2, and C_a + C_b has positive measure; the same for C_a + λC_b with every algebraic λ ≠ 0, and with every real λ ≠ 0 if 1/a or 1/b is not an integer, Pisot or Salem number. The proof extends S. Hokanson's method for integers (preprint of 22 December 2026) to number fields. Hostile audit VALID, blind reconstruction (level 1) complete, with a shorter proof. New paper `paper/cantor-sums-algebraic` (26 pages, draft, paper audit pending). Open: only pairs of which at least one number is transcendental, both in Shmerkin's exceptional set. `targets/cantor-sums-algebraic/AUDIT.md`.

If the panel wants a decision about the status word: the arguments for "partial" are that the question was asked for all real a and b and that the remaining pairs are not decided by a theorem. The argument for more is that no explicit pair is left. No file `header_solved.tex` was prepared, because the sheet cannot defend the word "solved" for N189 as it was asked, and for N190 part (b) is open in any case.

## (e) `paper/cantor-sums` (final of 22 December 2026): sentences that are outdated

The theorems and proofs of that paper are not affected. It was finished on 22 December before Hokanson's preprint was public. Proposed: a version 1.1 with the following replacements (line numbers of `main.tex`, md5 65c7ae9fff4eb31066e93f429989d08d) and two new references, `[CSA]` = *Sums of two central Cantor sets with algebraic ratios*, companion preprint, 2026, and `[Hok]` = S. Hokanson, *Sums of missing-digit Cantor sets in independent bases at algebraic ratios* (data as in the bibliography of the new paper).

1. **Abstract, last sentence (line 37).** Old: "The case $\lambda=1$ remains open for these three pairs." New: "For $\lambda=1$, and for every algebraic $\lambda\neq0$, positive measure and absolute continuity are now known for all pairs of algebraic numbers $a,b$, by a preprint of Hokanson for integers $1/a,1/b$ and by a companion paper in general."
2. **After (Q1)–(Q3) (line 64).** Add: "After this paper was written, (Q1) and (Q2) were answered in the affirmative for all pairs of integers $\frac1a,\frac1b$ by Hokanson \cite{Hok} (an unrefereed preprint) and, with an extension of his method, for all pairs of algebraic numbers in \cite{CSA}. We mark the places where this changes the state of knowledge."
3. **After Theorem 8 (line 139).** Old: "and Theorem~\ref{t:scaling} gives no information about $\lambda=1$." New: "and Theorem~\ref{t:scaling} gives no information about $\lambda=1$; for every algebraic $\lambda\neq0$ the measure $\nu^\lambda_{1/p,1/q}$ has a density in $L^2(\R)$ by \cite{Hok}."
4. **Section 1.3, "Null scalings for integers" (line 146).** Old: "so (Q2) for $a=\frac1p$, $b=\frac1q$ is a part of the question that stays open." New: "so (Q2) for $a=\frac1p$, $b=\frac1q$ is a part of the question; it has the answer yes by \cite{Hok}, for every algebraic $\lambda\neq0$ in place of $1$. In particular all null scalings of these pairs are transcendental."
5. **Section 7.1, first sentence (line 559).** Old: "We explain why the known methods do not reach $\lambda=1$ for the pairs of Pisot numbers with a null scaling." New: "We explain why the methods of this paper and of \cite{Sh} do not reach $\lambda=1$ for the pairs of Pisot numbers with a null scaling. The method of \cite{Hok,CSA} is different: it uses the Subspace Theorem and, for algebraic $\lambda$, lower bounds for linear forms in logarithms."
6. **Section 7.2, item 1 (line 584).** Replace the whole item by: "\emph{Questions \textup{(Q1)} and \textup{(Q2)} for transcendental ratios.} By \cite{Hok,CSA} the answers are yes for all pairs of algebraic numbers. They are not known for pairs with $a,b\in E$ of which at least one is transcendental (for \textup{(Q2)}: and for which it is not known that $C_a+C_b$ contains an interval). For the pairs in Theorem~\ref{t:pisot}(i) all null scalings are transcendental. For $(\frac13,\frac14)$, for example, the set of all sums $\sum_{j\ge1}(\omega_j3^{-j}+\omega_j'4^{-j})$, which corresponds to $\lambda=\frac23$, has positive measure; by Remark~\ref{r:quant} this is equivalent to the same statement for each of the scalings $\frac23\,4^m3^k$, $k,m\in\Z$, see also the identity in \cite[Theorem~3.7(ii)]{Web}."
7. **Section 7.2, item 2 (line 585).** Add at the end: "By \cite{CSA} every null scaling of such a pair is transcendental."
8. **Section 7.2, item 4 (line 587).** Old: "and for the pairs of Theorem~\ref{t:scaling} of no $\lambda$ in closed form for which $|C_{1/p}+\lambda C_{1/q}|>0$ is proved. (For $p=q=3$ …)" New: end the sentence after "that is proved to lie outside $E$." and add "For the pairs of Theorem~\ref{t:scaling} every algebraic $\lambda\neq0$ satisfies $|C_{1/p}+\lambda C_{1/q}|>0$ by \cite{Hok}, and for $p=q=3$ every algebraic irrational $\lambda$ does by \cite[Theorem~1.2]{JX}."

`paper/cantor-sums/STATUS.md` and `REVISIONS.md` would need the corresponding entries. Nothing of this has been carried out.

## (f) Files changed or created (all in `exchange/integration/n189/`, with the paths of the repository)

| File | Change |
|---|---|
| `problems/N189-is-a-b-absolutely-continuous-when-d-a-d-b-1-and/problem.tex`, `problem.pdf` | header, new section "The theorem for algebraic ratios" (Theorem 1, outline, credits), "What remains open" rewritten, bibliography; the literature lines of 29 December are kept |
| `problems/N190-lebesgue-measure-of-c-a-c-b-peres-shmerkin-quest/problem.tex`, `problem.pdf` | header, new part E (Theorem E and consequences), "What remains open" rewritten for part (a) |
| `paper/cantor-sums-algebraic/main.tex`, `main.pdf`, `STATUS.md`, `code/check_identities.py`, `code/check_identities_output.txt`, `code/pressure.cpp`, `code/pressure_output.txt` | new paper |
| `targets/cantor-sums-algebraic/AUDIT.md`, `INTEGRATION.md` | new |

The constructor's text, the hostile audit and the blind reconstruction are already in `targets/cantor-sums-algebraic/` (commit 258eb59d, md5 as in AUDIT.md). The two sheets and the entries N189, N190 of `problems.yaml` were not changed between commit 8e4a4ea4, from which the sheets were taken, and commit 258eb59d.

## (g) Not done

- No `header_solved.tex` (reason: section (d)).
- The central files, `README.md` and `paper/cantor-sums` were not edited.
- The new paper has not been read by a second person. The two quoted theorems (Matveev; Evertse–Ferretti) were compared with their sources, their proofs were not checked.
- The exponent t of the theorem was not optimised.
