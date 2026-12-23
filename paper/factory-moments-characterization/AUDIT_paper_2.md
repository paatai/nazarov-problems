Curated by Paata Ivanisvili

# Paper audit 2 — `paper/factory-moments-characterization`, draft 1 (N186)

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 5.

I derived every step again. All theorems, corollaries, propositions, lemmas and remarks are correct as printed, and all proofs are complete and correct. The fixes concern credit (three places where a result is contained in Long's preprint and the text does not say so), one sentence that makes the claim about Besov spaces complete, and one precision.

| | |
|---|---|
| audited `main.tex` | md5 `df96965d509e37187744af788a8f2657`, 1098 lines, 24 pages. The md5 in the task (`49ab7e4e…`) belongs to an earlier state; the file was replaced at 06:24 PT, before I read it, and `STATUS.md` has the new md5 |
| fixes | `code_audit2/fixes.diff` (`patch -p1` inside the paper folder); the patched copy compiles in three runs without warnings, undefined references or overfull lines, 24 pages |
| control | `code_audit2/check_constants.py/.txt` |
| optional addition | `code_audit2/optional_critical_exponent.diff` (apply after `fixes.diff`; 25 pages, no warnings), control `check_critical_exponent.py/.txt`. Section 4 |

I did not open `AUDIT_paper_1.md`. I read the hostile audit of the target after my own pass through the proofs.

## 1. Statements and proofs

"New" means: not in the blind statements of the target, so the paper audits have to check it.

| Statement | Result |
|---|---|
| (2.1)–(2.3), (a)–(e) | correct |
| Lemma 2.1 | (a) K(t) ≤ (1+e²)tD ≤ 9tD; (b) tilted mean z and factor (1+h²/v)^{n/2}: **complete and correct** |
| Lemma 2.2 | both cases, also p = 0, 1; \|z\|/s stays within 3ϱ of p, s^N ≤ e^{64}: **complete and correct** |
| (2.4)–(2.6), Lemma 2.3 | correct; credit for Lemma 2.3: I2 |
| Lemma 3.1, Lemma 3.2, Prop. 3.3 | **complete and correct**. Step 2 of Lemma 3.2: the iteration ends at n_k ≥ 1/v, and (nv)^{γθ} ≤ (16^k c_A)^{γ2^{−k}} is bounded, so the bound is uniform as p → 0. Step 3 needs the exponent γ+1 for ρ′, as written |
| Lemma 3.4 | **complete and correct**. Case 1, also p = 0: L ≤ 24D and L ≤ 36D from the two integrals. Case 2: tW ≥ 1/(4e), \|p_t−p\| ≤ CΔ_k(p); ζ is chosen after the constant of (R2). Case 3: (R2) at time n |
| Section 4, (1) ⇒ (2) | **complete and correct**, end points included |
| Lemma 5.1 | **complete and correct**. On a level K_l all i in (5.5) satisfy i, 2i ∈ K_l, so the loss is at most log 2, whatever the number of scales |
| (2) ⇒ (3), (3) ⇔ (4) | **complete and correct**; no circularity in the independence of c |
| Lemmas 6.2, 6.3 | **complete and correct**; 6.2(a) is uniform in B ≥ 2 |
| Theorem 6.1 | **complete and correct**. Order of the parameters B, ε, λ, K, κ without circularity; exponent of B in the first range ≤ −(q′+1)/(8γ) + 1/2 ≤ −3/2, factor B^{−10} in the second; no dyadic k between 2k_* and 4k_*; t ≥ 324 is exactly what the inclusion of the windows needs (36²/648 = 2) |
| Lemma 7.1 | **complete and correct**, all four parts of (a), the choice of p_0, L, N_0, and (b) |
| Lemma 7.2 | **complete and correct**. (b) uses α > 1 in the sum of 2^{j(1−α)}; Step 4: q′+1−(q−α) > α absorbs the logarithm |
| Lemma 7.3 | **complete and correct**; (T3) needs no monotonicity of the widths, only s ≥ (log 4)^{1/2} |
| Section 7.4, Theorems 1.1 and 1.4 | **complete and correct**, for (U) and (P) and every α > 0 |
| Theorem 1.2 (Section 8) | **complete and correct**. One function for all systems of widths; only the point p depends on the system |
| Cor. 1.5, 1.6, 1.7, 1.8 | **complete and correct** |
| Prop. 1.9 (a), (b), (c) | **complete and correct**. The ranking is one-to-one, n ≤ n_* in both cases; in the second statement the exceptional set has measure ≤ ¾d_k. The example K_k^{2α} ~ k log k (log log k)^{1+α/2} behaves as claimed |
| Remark 7.4 (new) | **complete and correct** |
| Remark 9.1 (new) | **complete and correct**, also the derivation of (E_α) from y = 0, for all α |
| Remark 9.2 (a) | correct |
| Remark 9.2 (b) (new) | **correct**; credit: I1 |
| Remark 9.2 (c) (new) | **complete and correct**: both ranges y ≥ p/4 and y < p/4, and the failure of (E_α) for x^α, α < 1, and for x log(e/x), α = 1 |
| Prop. 10.1 (new) | **complete and correct**: compactness, monotonicity in F, quasi-norm with the constant 2, null space |

**Does the paper answer the question of the source?** Yes, for f:[0,1] → (0,1), every α > 0 and both readings. The free choice of the rankings is stated in the abstract, in the theorem and in Section 10, and the paper says that the criterion is not a classical Besov condition. No claim goes beyond the theorems.

## 2. Issues and exact replacements

All replacements are in `fixes.diff`; every old text occurs exactly once.

### I1 (MINOR, credit): the one-sided cusp is due to Long

[Lon, Proposition 2.8] treats f_0(x) = 1/2 + c_0(x−1/2)_+^{2α} for every α > 0: every factory has an infinite α-th moment at 1/2, and E_k(f_0) is of the exact order k^{−2α}. Remark 9.2(b) credits only the two-sided cusp to Long, and Section 1.5 cites nothing.

1. Section 1.5, second item. Old: `but not sufficient, not even for \Pcond; see Remark~\ref{rem:examples}(b).` New: `but not sufficient, not even for \Pcond{} \cite[Proposition~2.8]{Lon}; see also Remark~\ref{rem:examples}(b).`
2. Remark 9.2(b). Old: `By Jackson's theorem $E_k(f)=O(k^{-2\alpha})$. If $\alpha\notin\N$, the same is true for $\frac12+c_0|x-\frac12|^{2\alpha}$; this case is due to Long \cite[Theorem~2.1]{Lon}.` New: `By Jackson's theorem $E_k(f)=O(k^{-2\alpha})$. This example is due to Long \cite[Proposition~2.8]{Lon}; for $2\alpha\notin\N$ see also the archive of machine-checked proofs that is quoted in \cite[Section~1]{FM}. If $\alpha\notin\N$, the same is true for $\frac12+c_0|x-\frac12|^{2\alpha}$ \cite[Theorem~2.1]{Lon}.`

The archive (first commits of 12 October 2026) has a lower bound of logarithmic size for the critical moment of algorithms for functions with a one-sided power singularity of non-integer order. I looked at its statements, not at its proofs. It contains no criterion.

### I2 (MINOR, credit): Lemma 2.3 and the random path

Lemma 2.3 is contained in [Lon, Section 1.1, "Counting fair tosses or forbidding them"], with the same proof (multiply by 2^n·C(n,k), round down, inherited counts are doubled) and the same error 2^{1−n}. The random path with weights x_{t,j}^{−1} in Section 8 is that of his proof of Theorem 2.5.

1. After Lemma 2.3. Old: `So \Ucond{} and \Pcond{} are the same in both models.` New: the same sentence, then `This lemma, with the same proof, is contained in \cite[Section~1.1]{Lon}; for the rounding see also \cite[p.~4]{HNP}.`
2. Section 1.6. Old: `The tree of Section~\ref{sec:tree} is a variant of his tree, and a step in the proof of Lemma~\ref{lem:compare} is a variant of his absorption argument.` New: `The tree of Section~\ref{sec:tree} and the choice of a random path in it are variants of his, Lemma~\ref{lem:fair} is contained in \cite[Section~1.1]{Lon}, and a step in the proof of Lemma~\ref{lem:compare} is a variant of his absorption argument.`

### I3 (MINOR): (U) and (P) are different properties

The paper treats two properties and never says that they differ. [Lon, Proposition 1.2] shows it. Section 1.2, after `So we assume that $f$ is continuous.` add: `The two properties are different: by \cite[Proposition~1.2]{Lon} there is a function with a factory for which $\E_pN^\alpha<\infty$ for all $\alpha>0$ and all $p\in[0,1]$, while no factory for this function has a uniformly bounded moment of any positive order.`

### I4 (MINOR): "none of the classical conditions of order 2α"

Section 1.5 discusses B^{2α}_{∞,1}, B^{2α}_{∞,∞} and F^{2α}_{∞,1}. One sentence for the other values of the third index makes the claim in the abstract complete.

1. First item, after `see also Remark~\ref{rem:examples}(a).` add: `For the functions there $E_k(f)$ has the exact order $k^{-2\alpha}$, so the conditions $\sum_kk^{-1}(k^{2\alpha}E_k(f))^r<\infty$ with $1<r<\infty$ (the spaces $B^{2\alpha}_{\infty,r}$) are not necessary either.`
2. Third item. Old: `which is of the type of the Triebel--Lizorkin space $F^{2\alpha}_{\infty,1}$.` New: `which is of the type of the Triebel--Lizorkin space $F^{2\alpha}_{\infty,1}$, and the conditions for $F^{2\alpha}_{\infty,r}$ with $r>1$ are weaker still.`

### I5 (MINOR): (2.3) for y ∈ {0,1}

(2.3) is stated after "For 0 < y < 1", but Lemmas 6.2 and 6.3 use the second inequality also for y = 0, 1. Old: `By Chernoff's bound, for $S\subset[0,1]$, $n\ge1$ and $s\ge0$,` New: `By Chernoff's bound, for $S\subset[0,1]$, $n\ge1$ and $s\ge0$ (the second inequality holds also for $y\in\{0,1\}$, where $X_n=y$),`

## 3. Sources, data, form

- Opened and compared: Holtz–Nazarov–Peres, arXiv v3 (the quotation on p. 28 word for word, the model with one fair toss per round, Theorems 8 and 13, Result 11, p. 4); Nacu–Peres (Propositions 22, 23, Question 3); Taylor (Theorem 1.1, Propositions 3.3, 4.3); Long (Theorems 1.1, 2.1, 2.2, 2.5, Propositions 1.2, 2.4, 2.7, 2.8); Łatuszyński and others (Lemma 2.1); Koskela and others; `paper/factory-moments` (Theorems A, B, 7.6, Proposition 7.9, Remark 7.10: numbers from a fresh compilation). The statements agree with their use.
- Not opened by me: Berk, Farrell, Le Cam, Lorentz (used through Result 11 of Holtz–Nazarov–Peres), Micchelli, McLeish, Rhee–Glynn, Mendo, Keane–O'Brien, DeVore–Lorentz, [An], [Oc]. What the paper says about Berk, Farrell, Le Cam and [An] agrees with `paper/factory-moments`. No proof depends on these works, except on standard facts (Whitney, Jackson, Markov).
- All 13 references with a DOI agree with Crossref (authors, volume, number, pages, year; Crossref has no pages for McLeish).
- arXiv, 22 December 2026: the 40 titles with "Bernoulli factory", and those with "new coins from old" and "dice enterprise", contain no earlier characterization.
- Form: author line, `pdfauthor`, acknowledgment as required; no internal words; no warnings.
- Control at 2,000,000 random points (many close to 0, 1 and 1/2): no violation of (2.1), (2.2), (a), (b), of the constants of Lemma 2.1(a), of s^N ≤ e^{64} and the factor 3 in Lemma 2.2, of L ≤ 36D (largest quotient 5.2), and of the inequality for |1−z| in Lemma 7.1(b).

## 4. Optional: the critical exponent κ = 2α

The paper leaves out Theorem C of `catalog/recheck/deep_check_N186_B.md`, because it had one check only: condition (1.9) with κ = 2α is sufficient. `paper/factory-moments` calls this case open. I derived it again, and it is correct. So it now has two checks.

`optional_critical_exponent.diff` replaces Remark 9.1 by

> **Proposition 9.1.** Let q+1 > 2α and let f:[0,1] → (0,1) be continuous. If (1.9) holds for some κ ∈ (0, 2α], then f has (U_α). If for κ = 2α the sum in (1.9) is finite for every p ∈ [0,1], then f has (P_α). If κ > 2α, then the functions of Theorem 1.2 satisfy (1.9), but they do not have (P_α).

So 2α is the largest exponent for which (1.9) is sufficient. By Proposition 1.9(c) the condition is not necessary for any κ ≤ 2α.

- *Difference from the source:* the proof constructs widths and uses (3) ⇒ (1) of Theorem 1.4 in place of a stopping rule. This removes Step 4 and the discussion of the end points for α ≥ 1. The charging argument (Step 3) is that of the source.
- *New, one check only:* the statement for κ > 2α in this form. The proof has six lines and uses only (1.3) and the estimate for one atom.
- The diff also changes three sentences in Sections 1.4 and 1.6. The numbering of all statements stays the same. There are two new equations (9.3) and (9.4), so the old (9.3) becomes (9.5).
- *For the reader:* the constants λ_0 and J_0 are chosen in this order, λ_0 from (1.4), then J_0 from L_n ≤ j_n, 2^{j_n} ≥ H_n and the comparison of 2^{2αh} with exp(2^h/C).
- *Control:* the quotient in Step 3 for random and adversarial families on 13, 25 and 49 scales shows no growth with the number of scales (α = 1/2, 1, 2); the sums in (1.4) stay below 0.03.
