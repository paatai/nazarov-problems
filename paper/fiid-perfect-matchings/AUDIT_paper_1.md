Curated by Paata Ivanisvili

# Paper audit 1 — `paper/fiid-perfect-matchings`

Tuesday 22 December 2026, 00:09–00:50 PT.

| File | md5 | |
|---|---|---|
| `main.tex` (start and end) | c2e87f7e3587f7f137460d8fe8976bb4 | 880 lines, 21 pages |
| `main.pdf` | fbebd151f1e382c4897b7b48037f28bb | same text as my own build |
| `code_audit1/fixes.diff` | 168e95492bb40e99fbfa85e6ee170d1d | tested, see Section 4 |
| `code_audit1/optional_remark_kfactors.diff` | a07bf734b383ea6915ae8eabd7eff1c6 | optional, needs a second check |

## 1. Verdict

**ACCEPT WITH FIXES. Fatal: 0. Major: 0. Medium: 1. Minor: 6.**

- All proofs of the paper are complete and correct. Every one was read line by line, Sections 3–6, 8 and the appendix twice. No theorem, lemma or remark has to be changed.
- The medium point is about credit, not about a proof. The paper says that Theorem 4 (k-factors) is new as far as we know. A part of it follows from earlier work that is not cited: Bowen, Conley and Weilacher, *Measurable regular subgraphs*, arXiv:2408.09597 (August 2024).
- The answer to the question of Lyons and Nazarov and to Question 1.5 of Bowen, Kun and Sabok (Theorems 1 and 2) is not touched by this. My search found no earlier or parallel solution.

## 2. Status of each statement

"Correct" means: proof complete and correct, checked by me without gap.

**Statements that no earlier check covered**

| Statement | Result |
|---|---|
| **Theorem 4**, with (6.1), (6.2), Prop. 6.1 and the rounding step | **correct** |
| **Prop. 8.2** | **correct** |
| **Lemma 8.3** | **correct** |
| **Lemma 8.4** | **correct**, both cases |
| **Remark 5.4** | **correct** (bipartite components rest on [BKS, Cor. 1.2], a preprint, as the paper says) |
| **Remark 8.5** | **correct** |
| **Remark 10.1** | **correct** |

**All other statements**

| Statement | Result |
|---|---|
| (2.1)–(2.3), Theorem A as quoted | correct; (b) agrees with Schrijver, Theorem 33.2 |
| Lemma 3.1, Lemma 3.2, Cor. 3.3 | correct |
| Prop. 4.1, 4.2, 4.3, Theorem 2 | correct |
| Lemma 5.1, Prop. 5.2, Theorem 3 | correct |
| Lemma 5.3 | correct after half a sentence is added (minor point 1) |
| Prop. 7.1, Cor. 5, Cor. 6 | correct |
| Prop. 8.1, Prop. 8.6, Section 9, Theorem 1 | correct |
| Remarks 10.2–10.4 | correct |
| Lemmas A.2–A.5, Prop. A.1 | correct |

**What was checked in the new parts**

*Theorem 4.*
- Reduction to 2 ≤ k ≤ d/2 by complements. The case k = 1 is Theorem 2.
- (6.1): the smaller one of k/d and 1−k/d is k/d, and |∂A| ≥ d, so Ψ ≥ k ≥ 2. The condition (4.1) is not needed.
- (6.2): |F∩(∂A∖I)| + |I∖F| ≡ |F∩∂A| + |I|, and this is ≡ k|A| + |I| if A∩U = ∅.
- Prop. 6.1: |η| ≤ d/R and |z−z₀| ≤ bd/(2R). With R ≥ bd²/δ this gives (6.3), also the upper bound, because 1−z₀ ≥ t(1−k/d) ≥ δ/2 ≥ δ/d.
- Additivity of Ψ over the components of G[A], and parity of the parts.
- Case A∩U = ∅: Ψ(z_τ) ≥ (1−τ)+2τ. The error is at most j(D+1+bd/2)/R ≤ δ ≤ τ.
- Case A∩U ≠ ∅: Ψ(z) ≥ 2−j(D+bd/2)/R ≥ 1.
- (iii): 2kδ+δ/2 ≤ 4kδ = ε.
- Rounding: 2z(E(A))+2z(I) = k|A|+|I|−Ψ, which is exactly the condition in Theorem A(b). The bounds 2kκ and 2β+3κ are right.
- ν = ε/(8d b_R) does not depend on η, and β ≤ ε/8+ε/8.

*Lemma 8.4.*
- (a): the parity step gives |𝒞| ≥ |Y|+2, and (8.2) follows from the count of the edges at Y.
- The three alternatives cover all windows that meet Y. If they fail, G[W] is bipartite, against Lemma 8.3.
- The count uses n−d ≥ n/(d+1) for n ≥ d+1. So fewer than (d+1)β windows meet Y, and there is a free window.
- Odd components on each side are matched into Y₁ and Y₂ by the perfect matchings of G[T] and G[Γ∖gT]. Hence |𝒞| ≤ |Y|+1, a contradiction.
- (b): n₃ ≥ N ≥ dβ, or there is a window that misses Y or satisfies W∩V₁ ⊂ Y. The second case goes to the complement Y′ = K₂∖N_K(Y), which misses c−2R ≥ 2R levels.

*Prop. 8.2 and Remark 8.5.*
- d ≥ 3, the homomorphism σ, both choices of T (with r = 1), and the two perfect matchings of each coset.
- The sum of σ over T∖gT is 0 for even and for odd ℓ.
- Marked levels, partition into the sets g_iT∖g_{i+1}T, equivariance.
- The cocycle λ, bounded degree of the auxiliary graph, gaps between ℓ₀ and 2ℓ₀.

*Remark 5.4.* The degree, the odd girth and the alternative in Lemma 3.1(b) take countably many values and are Borel. The two alternatives exclude each other. For w = c = 1/d the three conditions of Theorem 3 hold.

*Remark 10.1.* The label of an edge does not depend on the choice of its first endpoint, also if s has order 2. Every ω_s(x) is used once.

**Cross-check of the constants in Prop. 4.1 with the blind reconstruction (its Lemma 3, with c = 1/d)**

| | Paper | Blind reconstruction |
|---|---|---|
| Background weight of 1/d far from U | δ | β |
| Boundaries called large | \|∂A\| ≥ 2d/δ | \|∂A\| ≥ 2d/β |
| Lower bound for z | δ/(2d) | β/(2d) |
| Slack for \|A\| ≥ 3 | 1/d | 1/d |
| M∩∂A = ∅ | A meets U, and diam A ≤ D_k, so t ≥ 1−D/R on ∂A | a sparse join J of the unmatched points meets ∂A |
| Decay of the weight | linear, additive error 1/R | exponential, multiplicative error |

- The linear decay has an additive error. So R must also beat 1/δ, and (4.3) contains this.
- R ≥ dk(2D+2+b/2)/δ would be enough in all steps, so (4.3) is correct with room.
- The order ε → δ → k → D → R is right, and R depends only on G and ε. The two constructions agree.

## 3. Sources

The sources were opened at the statement that is cited. Exceptions are named in the table.

| Citation | Result |
|---|---|
| [LN] quotation in Section 1.1, Thms 1.1 and 2.4, Remark 2.5 | correct, quotation exact |
| [CL] Thm 1.1, Cor. 1.3, Lemmas 2.3 and 2.6, Cor. 2.7 | correct, numbers checked in the publisher's file |
| [BKS] v2: Thms 1.1, 1.4, Cor. 1.2, Questions 1.5 and 1.6, Example 3.1, Cor. 3.7, Lemma 4.2, Prop. 5.2, Lemma 5.3, Prop. 6.2, Thm 6.4, Lemma 9.1, Prop. 9.7 | correct, quotation exact; no journal version found |
| [BPZ] Thm 4.7, Cor. 4.8; [Kun] Question 5.1 | correct |
| [We] Thm 2, Prop. 1 | correct; for Cor. 1 and 2 see minor point 4 |
| [KM] Section 14, Problem 14.5 (version of 9 October 2020) | correct |
| [HST] Section 7; [KL]; [Mu]; [BHT] | correct |
| [Ti2] Thm 1.1 (journal version); [CGMT] Lemma 2.10 (v3) | correct |
| [KST] Prop. 4.2 and 4.6 (seen only as quoted word by word in later sources) | 4.6 correct; 4.2 needs 4.5 as well (minor point 2) |
| [Sch] Cor. 25.1a, Thm 33.2 | correct |
| Bibliographic data | agree with Crossref and arXiv |
| Not opened: [Ed], [Tu], [Ha], [Ke], [Ph], [St], [SW], [Ek], [SoW], [BLPS], [AL], [OW], [CFW] | standard theorems, used in their usual form |

Search for missed work: besides arXiv:2408.09597 I looked at 2501.07352 (fractional matchings only), 2606.11558 (unbalanced bipartite graphs), 2512.17071 (treeings) and a 2025 thesis with a survey of the field. None of them touches Theorems 1–3.

House style: author line, pdfauthor and the acknowledgment are as prescribed. There are no unused references, no broken links, no overfull or underfull lines, no compiler warnings.

## 4. Issues

`fixes.diff` contains all of them (10 replacements). Every old text occurs exactly once. The diff applies with `patch -p1` in the paper folder. The result compiles without warnings and has 21 pages.

### Medium

**M1. Theorem 4 is partly known, and a relevant paper is not cited.** Section 1.3 says that Theorem 4 is new as far as we know. Earlier results already give a part of it:

- By [BKS, Cor. 3.8] every hyperfinite one-ended graphing with even degrees has a measurable balanced orientation, bipartite or not.
- If d = 2m, the oriented edges define an m-regular bipartite hyperfinite graph on two copies of X. By Theorem 1.1 of arXiv:2408.09597 it has a measurable j-factor if j is even or m is odd.
- A j-factor there is a 2j-factor of the original graphing.
- So Theorem 4 was available for d ≡ 2 (mod 4) and all even k, and for 4 | d and 4 | k, even without transitivity. Corollary 1.2 of that paper states the cases k = 2 and k = 4.
- New in Theorem 4 are: all odd k, all odd d, and k ≡ 2 (mod 4) if 4 | d.
- Question 1 of that paper asks for measurable 2-factors in hyperfinite graphs of even degree. Theorem 4 answers it for the graphings in Theorem 2. This is worth saying.

Old text (a):
```
Regular bipartite hyperfinite one-ended graphings also have $k$-factors \cite[Corollary~3.7]{BKS}.
```
New text (a):
```
Regular bipartite hyperfinite one-ended graphings also have $k$-factors \cite[Corollary~3.7]{BKS}. For $d$-regular bipartite hyperfinite graphs the assumption of one end is not needed if $k$ is even or $d$ is odd \cite[Theorem~1.1]{BCW} (unrefereed preprint).
```
Old text (b):
```
see the proof of Proposition~\ref{prop:dihedral}. The Schreier graphs
```
New text (b):
```
see the proof of Proposition~\ref{prop:dihedral}. A hyperfinite one-ended graphing whose degrees are even has a measurable orientation with equal in- and outdegrees \cite[Corollary~3.8]{BKS}. Bowen, Conley and Weilacher deduced that it has a measurable $2$-factor if it is $d$-regular with $d\equiv2\pmod4$, and a measurable $4$-factor if $d\equiv0\pmod4$ \cite[Corollary~1.2]{BCW}. They asked whether all hyperfinite regular graphs of even degree have measurable $2$-factors \cite[Question~1]{BCW}; Theorem~\ref{thm:factor} shows this for graphings as in Theorem~\ref{thm:transitive}. The Schreier graphs
```
Old text (c):
```
As far as we know, Theorems~\ref{thm:transitive}, \ref{thm:general} and~\ref{thm:factor} are new. The same holds for Theorem~\ref{thm:main} in the case
```
New text (c):
```
If $d\equiv2\pmod4$ and $k$ is even, or if $d$ and $k$ are divisible by $4$, then Theorem~\ref{thm:factor} follows from \cite[Corollary~3.8]{BKS} and \cite[Theorem~1.1]{BCW} as in the proof of \cite[Corollary~1.2]{BCW}, also for graphings that are not transitive. As far as we know, the other cases of Theorem~\ref{thm:factor} and Theorems~\ref{thm:transitive} and~\ref{thm:general} are new. The same holds for Theorem~\ref{thm:main} in the case
```
Old text (d): `\bibitem{BKS}`. New text (d):
```
\bibitem{BCW}
M.~Bowen, C.~T.~Conley and F.~Weilacher, \emph{Measurable regular subgraphs}, preprint, arXiv:2408.09597.

\bibitem{BKS}
```

### Minor

**1. Lemma 5.3, proof.** The maps f_i are not defined for i > |C_x|. The next step needs f_i(x) in the component of x for all i.

Old: `such that $C_x=\{f_i(x):1\le i\le|C_x|\}$ for every $x$.`
New: `such that, for every $x$, $C_x=\{f_i(x):1\le i\le|C_x|\}$ and $f_i(x)=x$ for $i>|C_x|$.`

**2. Remark 8.5, citation.** Proposition 4.2 of [KST] assumes a countable Borel chromatic number. For locally finite graphs this is Proposition 4.5.

Old: `\cite[Proposition~4.2]{KST}`
New: `\cite[Propositions~4.2 and~4.5]{KST}`

**3. Section 1.5, first question.** For abelian groups the answer is known: by [We, Theorem 2] the Borel edge chromatic number is |S| for all free Borel actions if the rank is at least 2, and each colour class is a perfect matching at every point.

Old: `We do not know whether, for free Borel actions of the groups in Corollary~\ref{cor:actions}, there are Borel perfect matchings that cover every point.`
New: `For free Borel actions of one-ended abelian groups there are Borel perfect matchings that cover every point, by \cite[Theorem~2]{We}. We do not know whether this holds for all groups in Corollary~\ref{cor:actions}.`

**4. Section 1.3, scope of [We].** Corollary 1 gives |S|+1 colours, so no perfect matching. Corollary 2 is not limited to finite extensions of abelian groups. Under conditions on S it covers all free Borel actions with Borel asymptotic separation index 1, for instance of groups of polynomial growth.

Old: `Some finite extensions of abelian groups are treated in \cite[Corollaries~1 and~2]{We}.`
New: `Borel edge colourings with $|S|$ colours are also constructed there for some other groups, for instance of polynomial growth, if $S$ contains suitable elements of a finite normal subgroup \cite[Corollary~2]{We}.`

**5. Section 1.3, finite groups.** The sentence is false for finite groups of odd order.

Old: `Every Cayley graph has a random perfect matching whose law`
New: `Every infinite Cayley graph has a random perfect matching whose law`

**6. Section 1.1, credit.** Bowen, Kun and Sabok write before Question 1.5: "We expect that this holds for amenable one-ended Cayley graphs."

Old: `For graphs that are not bipartite they asked \cite[Question~1.5]{BKS}:`
New: `For graphs that are not bipartite they expected a positive answer and asked \cite[Question~1.5]{BKS}:`

## 5. Optional (not counted, needs a second check before use)

`optional_remark_kfactors.diff` is applied after `fixes.diff`; the result compiles without warnings (21 pages). It adds Remark 6.2 with a complete proof: k-factors for graphings that are **not transitive**.

- Let 2 ≤ k ≤ d/2, and let 𝒢 be hyperfinite, d-regular and one-ended, with odd closed walks of bounded length through every vertex. If Ψ_{A,I}(k/d) ≥ 1+c for all finite nonempty A with k|A|+|I| odd, then 𝒢 has a measurable k-factor.
- The condition holds if |∂A| > d/k for all finite nonempty A.
- If d and k are even, it holds as soon as |∂A| ≥ 3 for all finite nonempty A. For k = 2 and 4 | d this is a partial answer to Question 1 of arXiv:2408.09597.
- The proof is Section 6 with the distance ϱ of Section 5, and with a reduction to bond sets for pairs (A, I).

## 6. Computations (`code_audit1/`, one process, output in `output.txt`)

They test statements on examples and are no part of a proof.

| Script | Test | Result |
|---|---|---|
| `check_polytope.py` | Theorem A(b), k = 1, 2, 3: linear program against brute force on random graphs with 4–6 vertices | 900 objectives, no difference; the odd inequalities were needed in 75 |
| `check_correction.py` | z of Prop. 4.1 and 6.1 on tori (kagome, triangular lattice), k = 1, 2, 3; exact minimum over all odd sets, or all pairs (A, I), with a cut tree | minimum 1 in all 8 cases in which z > 0 (and z < 1 for k ≥ 2); if R is too small, it drops to 0.88, so a lower bound for R is needed |
| `check_pieces.py` | Lemma 8.4 and Prop. 8.2: 700 random Cayley graphs of Δ⋊ℤ with \|Δ\| even (ℤ/2, ℤ/4, (ℤ/2)², S₃, ℤ/6, Q₈, A₄) | all pieces of length 11–14 have perfect matchings; in 120 more bipartite graphs, lengths up to 36, no piece longer than 6 fails |

The radii in the second test are much smaller than in (4.3). It tests the construction, not the constants.

## 7. What was not checked

- The black boxes themselves: Csóka–Lippner Theorem 1.1, Timár's theorem, Ornstein–Weiss, Stallings, Tutte, Hall, Edmonds, Choquet, Ekeland.
- Bowen–Conley–Weilacher, Theorem 1.1: read, but not verified in detail.
- The other auditor's files were not opened.
