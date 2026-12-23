Curated by Paata Ivanisvili

# AUDIT 2 — paper/fiid-three-colouring (N193)

Audited version: `main.tex`, md5 8fd20217b7ea4d0ccdc6e99b76ad5ce5 (12 pages); unchanged at the end of the audit. Work: 21 December 2026, about 23:20 PT – 22 December 2026, 00:10 PT. The verdict on Sections 1–4 was saved at 23:41 PT; the folder `targets/fiid-three-colouring` and the sheet were opened after that (from 23:42 PT). The file of the other auditor was not opened.

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 0, MINOR 7)

All theorems, propositions, lemmas, corollaries and remarks are correct as printed, and all proofs are complete. The seven minor points are four points of credit, one numerical claim without data, one missing hypothesis and one missing elementary step. The most important one is issue 1: the asymptotic bound (1+o(1)) d/log d **for the full group Aut(T_d)** is already contained in a later paper of Bernshteyn (Invent. Math. 2023, Theorem 3.9), and the text gives the impression that this case is new. The new statements (exact values for d = 4, 6, the explicit bound d ≤ 1 + k log k for every d) are not affected.

All replacements are in `code_audit2/fixes.diff` (use `patch -p1` in the paper folder). They were tested together: no warnings, no overfull lines, 13 pages (the last page has four references).

## 1. Statements that only the writer had checked

| Statement | Proof complete and correct? | What was checked |
|---|---|---|
| Lemma 3.4 | **yes** | derivative of the mixture, shift m → m+1, a_m − a_(m+1) = (2/k) P(J_m = 2), convex combination, the term m = n; tested against g − xg′ |
| Proposition 3.5, k ≥ 100 | **yes** (one elementary step is not written: issue 7) | coupling for H(m,i−1) ≥ H(m,i); (3.4) for j = 2, 3; the exponent m/(k−j−1); z ↔ 2 log z + 2 log(1/θ); minimum 0.51897 at z = √13 − 1; 2 log(1/θ) = 0.44468 at k = 100, decreasing |
| Proposition 3.5, 6 ≤ k ≤ 99 | **yes** | own exact program (`many.py`): smallest quotient 1.12615, at k = 6, d−1 = 10, m = 6. (3.3) fails for k = 3, 4, 5, which the paper treats separately |
| Remark 2.5 | **yes** | F is continuous and takes every value in (0,1]; F(t) is the largest solution; so x/g is strictly increasing |
| Remark 2.6 | **yes** (hypothesis (1.2) should be stated: issue 6) | the map h exists because d−1 ≥ k−1; the conditions at different w are independent; induction towards o |
| Corollary 1.4, approximate number | **yes** | extension by a constant gives the error 2ε; Theorem 1.5 applies |
| Corollary 1.4, general base spaces | **yes** | Bowen's Theorem 1.1 in both directions; colourings and approximate colourings are pulled back |
| Theorem 1.1 (this proof was read by one person so far) | **yes** | see Section 2 |

## 2. All other statements, re-derived from the text alone

| Statement | Result | Points checked |
|---|---|---|
| Lemma 2.1, (R1)–(R3), (M1), (M2), (2.4), (2.5) | correct | affine in each variable; case distinction t_E < U, U < t_E; disjoint branches; permutations of the colours |
| Section 1.4 | correct | the mean number of forced neighbours is exactly (1−t)g′(x(t)) = xg′/g |
| Lemma 2.2 | correct | x/g is a homeomorphism; monotone limit, Dini; the derivatives are bounded |
| Lemma 2.3, Step 1 | correct | case 1: the event Q_i, N constant on [s,t], the cases after it, F_i and F_i′, the factor (1−r)g′(x_(n−1)(r))/(d−1), the index n−1 against n in M_n; case 2 |
| Lemma 2.3, Step 2 | correct | the constants q, λ, η, h; steps in t with 2Lh = η/2 |
| Corollary 2.4, Theorem 1.1 | correct | a ≠ b because the times come from disjoint vertex sets; both uses of (R2); no exceptional edges; strict equivariance on an invariant set; measurability |
| Lemmas 3.1–3.3, the values at x = 2/5 | correct | g from the definition (Markov chain and full enumeration), both identities, all Bernstein coefficients, Sturm chains: no root in [0,1] for (4,3), (6,4), (9,5), (12,6) |
| Lemma 3.6, Theorem 1.2 | correct | strict equivariance of the extension; ⌊k log k⌋ = 3, 5, 8 for k = 3, 4, 5 |
| Theorem 1.5 | correct | the right action; martingale approximation; good vertices (the relevant value is not yet known at each step); P(G) ≥ (n+1)^(−k); permutations and involutions; order of the limits δ → 0, θ → ∞; the four numbers in Step 4 |
| Remark 4.1 | correct | mutual information ≥ log(k/(k−1)) |
| Theorem 1.3, Section 5 | correct | c(ω) = φ(ω)_e in both directions |

## 3. Tests by computer (`code_audit2/`; evidence where marked, exact otherwise)

- `messages.py` (exact comparison): on 89,350 vertices of finite trees, for eight pairs (d,k), the colours and times from the messages (2.3), (2.9) agree with the rule of Section 1.4 at every vertex; no conflict; equivariant under random automorphisms; (R1)–(R3) in 20,000 random cases.
- `sym_checks.py`, `many.py`: Section 3 in exact arithmetic. `code/check.py` was run: its output is identical to `code/check.out`.
- `simulate.cpp` (evidence). Finite balls: 2.4·10⁶ vertices for (4,3) and 2.3·10⁶ for (6,4), no error. Random regular graphs: for (4,3), (6,4), (9,5), (12,6) between 0 and 5 improper edges among 2·10⁵ to 10⁶ vertices (cycles are the only reason), longest chain below 1000; the uncoloured proportions agree with x = (1−t)g(x). For (5,3) one chain contains 72–74% of all vertices (five runs), for (7,4) about 40%.
- `popdyn.cpp` (evidence): ρ_n(0.9) decays exponentially for (4,3) (0.29, 0.091, 0.011 for n = 60, 120, 200) and (6,4) (0.0016 for n = 60); for (5,3) it stays between 1.0 and 1.6, as Remark 2.5 predicts.

Two short runs overlapped once by mistake; everything else ran one process at a time.

## 4. Sources and novelty

*Opened and compared:* Lyons–Nazarov (Section 5, quotation verbatim), Thornton (both quotations, Theorems 1.1, 1.2, 2.18, Section 4), the AIM list, Kechris–Marks (Theorem 6.60, Problem 6.61, Theorems 6.46, 6.47), Conley–Marks–Tucker-Drob (Corollary 5.4), Bernshteyn 2019 (Theorem 1.1), 2022 (Section 3), 2023 (Theorems 1.2, 3.9), Rahman–Virág (Theorem 2.1), Backhausz–Gerencsér–Harangi (Section 1.1, inequality (1)), Bowen (Theorem 1.1), Marks (Theorem 1.2), Gamarnik–Goldberg (Section 3), Shi–Wormald II (Theorems 1.1, 1.3), Aronesty (Section 1), Achlioptas–Molloy (Theorem 2), Achlioptas–Moore (introduction, algorithm, Theorems 1, 2). Shi–Wormald I was read in the abstract only. The bibliographic data of all journal papers agree with the registry.

*Novelty.* Eleven web searches, five arXiv queries (all entries since 2024 read by title), and the citation lists of seven related papers. No earlier exact FIID 3-colouring of T_4, 4-colouring of T_5 or T_6, and no earlier explicit bound for every d was found. A paper of 2026 (arXiv:2602.05185) quotes only the approximate number of F_2. The claims "as far as we know … new" are justified.

## 5. Comparison with the sheet N193 and the target records (after the verdict)

- The paper claims nothing beyond the sheet except Remarks 2.5, 2.6 and, in Corollary 1.4, the approximate number and all base spaces; these have complete proofs in the paper. The case d = 13 with 6 colours is on the sheet and not in the paper; the paper does not mention it.
- **The sheet has the same credit gap as issue 1.** In the paragraph "Credit" of `problem.tex`, "For the groups $\Gamma$ the asymptotic form $(1+o(1))\,d/\ln d$ of the bound in (3) is Bernshteyn's theorem \cite{Ber19}." should be continued: "For $\mathrm{Aut}(T_d)$ it follows from his later theorem on Borel graphs without cycles of length at most four (Invent. Math. 233 (2023), 495–542, Theorem 3.9)."

House style: author line, pdfauthor, the Acknowledgments sentence, no internal words, no undefined symbols: in order.

## 6. Issues (all MINOR) with exact replacements

**1. Credit for the asymptotic bound (Sections 1.2, 1.3).** The text says that Theorem 1.2 gives the asymptotically optimal bound "with the full symmetry group Aut(T_d)" and that "for the groups Γ this asymptotic bound is due to Bernshteyn". But A. Bernshteyn, Invent. Math. 233 (2023), Theorem 3.9(i), proves χ_μ(G) ≤ (1+ε) Δ/log Δ for every Borel graph of large maximum degree Δ without cycles of length at most 4 and every probability measure μ. Apply it to the graph of the rooted copies of T_d with pairwise different labels, up to isomorphism: it is a Borel graph, d-regular and acyclic, and a measurable colouring c gives the Aut(T_d)-equivariant colouring φ(ω)_v = c([T_d, v, ω]). (Thornton, Section 1.3, mentions this translation.) So the asymptotic bound is known for Aut(T_d) too. What remains new is the explicit condition.

Old (1a):

```latex
proved $\chiG(T_d)\le(1+o(1))\frac d{\log d}$, and the same bound for much more general actions. For $\Gamma=F_n$ these bounds give
```

New (1a):

```latex
proved $\chiG(T_d)\le(1+o(1))\frac d{\log d}$, and the same bound for much more general actions. Later he proved this bound for the measurable chromatic number, with respect to any probability measure, of every Borel graph of maximum degree $d$ without cycles of length at most four \cite[Theorem~3.9]{Ber3}. One can apply this to the graph whose vertices are the copies of $T_d$ with a root and with pairwise different labels, up to isomorphism, and whose edges move the root to a neighbour. This gives $\chif(T_d)\le(1+o(1))\frac d{\log d}$, and so $\chif(T_d)=(1+o(1))\frac d{\log d}$. For $\Gamma=F_n$ these bounds give
```

Old (1b):

```latex
So Theorem~\ref{t:all} gives the asymptotically optimal upper bound, with the full symmetry group $\Aut(T_d)$. For the groups $\Gamma$ this asymptotic bound is due to Bernshteyn. For small degrees we obtain the following values.
```

New (1b):

```latex
So Theorem~\ref{t:all} contains the asymptotically optimal upper bound, which is due to Bernshteyn (see Section~\ref{ss:known}), in an explicit form for every $d$. The number $k\log k$ plays the same role for a greedy algorithm on random graphs \cite{AMo}. For small degrees we obtain the following values.
```

Old (1c):

```latex
\bibitem{Bow}
```

New (1c):

```latex
\bibitem{Ber3}
A.~Bernshteyn, \emph{Distributed algorithms, the Lov\'asz Local Lemma, and descriptive combinatorics}, Invent. Math. \textbf{233} (2023), no.~2, 495--542; arXiv:2004.04905.

\bibitem{Bow}
```

**2. Missing credit for the greedy algorithm with forced colours (Section 1.2).** D. Achlioptas and M. Molloy (FOCS 1997) analysed it for all k before Achlioptas and Moore, who say so themselves ("Achlioptas and Molloy were the first to go beyond the 3-core lower bound … by analyzing a greedy list-coloring algorithm"). Theorem 2 of the 1997 paper has the same threshold k log k as Theorem 1.2: success for c ≤ k log k − (3/2)k, failure for c ≥ (1+ε) k log k and large k.

Old (2a):

```latex
They used a greedy algorithm with forced colours and differential equations; such an algorithm was used before by Achlioptas and Moore \cite{AM} for random graphs of average degree four. Thornton's proof is based on the same algorithm.
```

New (2a):

```latex
They used a greedy algorithm with forced colours and differential equations. Such algorithms were used before for random graphs of a given average degree $c$. Achlioptas and Molloy \cite{AMo} proved that an algorithm of this kind finds a $k$-colouring asymptotically almost surely if $c\le k\log k-\frac32k$, and that for large $k$ it fails if $c\ge(1+\eps)k\log k$. Achlioptas and Moore \cite{AM} treated the case $c=4$, $k=3$ and random $4$-regular graphs. Thornton's proof is based on the argument of \cite{AM}.
```

Old (2b):

```latex
\begin{thebibliography}{99}
```

New (2b):

```latex
\begin{thebibliography}{99}

\bibitem{AMo}
D.~Achlioptas and M.~Molloy, \emph{The analysis of a list-coloring algorithm on a random graph}, Proceedings of the 38th Annual Symposium on Foundations of Computer Science, IEEE, 1997, 204--212.
```

**3. Problem 6.61 of Kechris and Marks (Section 1.1)** asks for the measurable and for the approximate measurable chromatic number. Corollary 1.4 answers both for n = 2, 3.

Old (3):

```latex
ask for the measurable chromatic number of the shift of $F_n$ for all $n$.
```

New (3):

```latex
ask for the measurable chromatic number of the shift of $F_n$, and for its approximate version, for all $n$.
```

**4. Open questions (3), (4) (Section 1.5).** Thornton asks such questions for 5-colourings of T_6 (Problems 4.2, 4.3) and adds: "we could ask similar questions about 3-coloring T_4 or 4-coloring T_6".

Old (4):

```latex
By \cite{CMT} four colours suffice.
```

New (4):

```latex
By \cite{CMT} four colours suffice. Thornton \cite[Section~4]{Th} mentions questions of the types (3) and (4).
```

**5. Remark 2.5: a numerical claim without data.** The claim is right (five runs, see Section 3). Give the numbers. If the program should be available, copy `code_audit2/simulate.cpp` and `simulate.out` to the ancillary files.

Old (5):

```latex
(Simulations on random $5$-regular graphs with $k=3$ suggest that in this case one chain of forced colourings contains a positive proportion of all vertices.)
```

New (5):

```latex
(In simulations of the rule with $k=3$ on random $5$-regular graphs with $2\cdot10^5$ and $10^6$ vertices one chain of forced colourings contained more than $70\%$ of all vertices.)
```

**6. Remark 2.6: missing hypothesis.** φ is defined only if (1.2) holds, and Remark 2.5 treats the opposite case.

Old (6):

```latex
Let $d\ge k$. The colouring $\ph$ is not finitary.
```

New (6):

```latex
Suppose that \eqref{eq:H} holds and that $d\ge k$. The colouring $\ph$ is not finitary.
```

**7. Proposition 3.5: a missing step.** z contains the exponent 4/(k−4) and the factor k−3, while (3.4) with j = 2 gives 3/(k−3) and k−2.

Old (7):

```latex
Then \eqref{eq:ratio} gives $\P(J_m=3)\ge\frac z3\P(J_m=2)$
```

New (7):

```latex
For $j=2,3$ we have $k-j\ge k-3$ and $\frac{j+1}{k-j-1}\le\frac4{k-4}$. So \eqref{eq:ratio} gives $\P(J_m=3)\ge\frac z3\P(J_m=2)$
```

## 7. Optional: exponential speed and a shorter proof (`code_audit2/optional.diff`; complete proof; needs a second check before use)

Lemmas 2.2 and 2.3 hold on the closed interval [0,1], with the same proofs: x(1) = 0, and at t = 1 the limit (1−t)g′(x(t)) is 0, so M < 1 and L exist for T = 1. For n ≥ 1 we have ρ_n(1) = 2 P(Z_n(u,v) ≠ Z_(n+1)(u,v)). So

> P(Z_n(u,v) ≠ Z_(n+1)(u,v)) ≤ C qⁿ with some q < 1.

Advantages: the parameter T and the sequence T_j disappear, Corollary 2.4 is the Borel–Cantelli lemma, and a new remark becomes possible: the colour of a vertex can be computed from the labels in the ball of radius n with an error probability of at most C′qⁿ, and every finite d-regular graph of girth larger than 2n+2 has a k-colouring in which the proportion of improper edges is at most 2C′qⁿ. Numerical check of the closed interval: `lemma22_closed.py` (sup (1−t)g′(x_n(t)) → 0.9258 for (4,3), derivatives at most 7.8).

The diff applies before or after `fixes.diff` and also alone; each version compiles without warnings (13 pages). It adds one remark, so the numbers of Remarks 2.5, 2.6 become 2.6, 2.7.

## 8. A lead for open question (3) (NOT proved; not for the paper)

Question (3) asks for a finitary Aut(T_4)-FIID 3-colouring. It is enough to find a finitary FIID independent set A in T_4 such that T_4 ∖ A has only finite clusters: colour A with one colour and each finite cluster with the two others (parity of the distance from the vertex with the smallest label). Errors in A do no harm, in contrast to forced colours, so one can use a rule with bounded rates and a finite time horizon, which is finitary by the usual graphical construction. Necessary: density of A larger than 1/3; the greedy set in random order has density exactly 1/3 and is not good enough. Experiment (`indep_rates.cpp`): an undecided vertex with j undecided neighbours joins A at rate 10⁶ for j ≤ 1, 10³ for j = 2, 1 for j = 3 and 0.05 for j = 4. The density is 0.389, and the mean cluster size of the complement stays between 26 and 54 for random 4-regular graphs with 10⁵, 4·10⁵, 1.6·10⁶ vertices (largest clusters 414 to 1839, no growth proportional to the number of vertices). This suggests that the answer is yes. A proof needs a rigorous bound for a branching process whose parameters come from a system of differential equations. The margin is not large: with weaker priorities a giant cluster appears.

## 9. Files

`code_audit2/`: `fixes.diff` (md5 23c63ef611a730468f7811821215c392), `optional.diff` (md5 1747a1b7ac2ef603128b0adc417ce057), `messages.py`, `sym_checks.py`, `many.py`, `simulate.cpp`, `popdyn.cpp`, `lemma22_closed.py`, `indep_rates.cpp`, with outputs `*.out`.
