Curated by Paata Ivanisvili

# Paper audit 1 of version 4: "Lebesgue constants of dilates of non-convex sets and a conjecture of Nazarov"

Audited file: `main.tex`, md5 `5a6855e9db6bddc210e50eb44a061dbd` (14 pages), unchanged at the end of the audit. Times: 04:50–05:17 PT, 22 December 2026. The report and the files of audit 2 of this version were not opened. The earlier audits (versions 1–3) were used only for the sources.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1, MINOR 13. **All theorems, lemmas and proofs are complete and correct as printed.** All findings concern credit, the description of the literature and of version 3, and wording. `code_audit1_v4/fixes.diff` contains all fixes; it was tested (15 pages, no warnings, no number of a statement changes).

- **MAJOR 1 (credit).** The bound for planar sets that agree with an angle near one point was stated by Travaglini in 1993. Version 3.2 said so, version 4 does not, and it lists Theorem 1.4 as new outside of the "cases named above". Its example, the square with exponentially thin cusps, is a case of his remark.

## 1. Statements and proofs

I read every line and derived each step again. "OK" means: the statement is correct as printed, all hypotheses are there, the proof is complete.

| Statement | Result | What was checked in particular |
|---|---|---|
| Conjecture 1.1, reading | OK | Quotation compared word by word with the survey, Section 4.2, p. 38. Conjectured is the lower bound ln^nN; the only stated assumption is a ball in the set. The source does not say whether N is an integer. The paper takes the weakest reading (integers N ≥ N_0(W)) for the conjecture and proves real N and all translations. By Theorem 1.11 both readings are equivalent. See MINOR 12 |
| L_N([0,1)^n) ≤ (1+ln N)^n | OK | For integers N: the Dirichlet kernel is at most min(N, 1/(2∣x∣)) |
| Lemma 2.2 | OK | (2), new in this form: the points with m_1 < t belong to the first children of the root, so places and weights agree in both trees |
| Lemmas 2.3, 2.4 | OK | Characters of ℤ^n/Aℤ^n; sign of the phases; (3/4)^n on ∣v∣ ≤ r/4; Fejér kernels in (2) |
| Theorem 3.1 | OK | Exponents: σ_1+…+σ_i ≤ γσ_{i+1}/7, so the poor nodes in 𝒦_i have weight O(λ^{−5γσ_{i+1}/14}); λ_0 depends only on n, γ, C, r; (T1) is used for the n−1 values δ_i only |
| Remark 3.2 (one check before) | OK | Section over k < N/ln N is {0}; both sums; concavity of e^{−1/x} at x = 1, so q = (1,1/e) is exposed |
| Lemma 4.1 | OK | The small cube is half-open, so it lies in the open ball; η depends only on d and c |
| Lemma 4.2 (form of the blind reconstruction) | OK | Case a_l = 0; case s_1 ≥ h; the factor ∣a_l∣ cancels in Fubini's theorem |
| Lemma 4.3, Theorem 1.2 | OK | Constants do not depend on N, b, nor on the directions ν_l |
| Remark 4.4 (one check before) | OK | The radius in (T2) is also controlled by the listed numbers |
| Corollary 1.3 | OK | John domains: both cases for the length of the curve. Hölder graphs: M∣w'∣^α < s/2. Unions of convex sets: ∣w'/ϑ∣ < t. Closure: same index l for a subsequence |
| Theorem 1.4 | OK | ξ ≠ 0 follows from the hypothesis; det A ≠ 0; (Am−b)/N = T^{−1}p_m because λ² = N; U_y = (V_*)_y or empty for i ≥ 1; corkscrews with c/4; horns with 2^{−1−1/α}c_0; radius in (T2) independent of N, b; V = complement gives the summand 1 |
| Theorem 1.5, Corollary 1.6 | OK | Q^n > N^{n−ε}; the hypotheses of Theorem 1.4 depend only on the part in B(q,r_1) after r_0, h_0 are decreased |
| Theorem 1.7(1) | OK | Constant c(n)(4n)^{−n}. No hypothesis on vertices, convexity, connectedness |
| Lemmas 6.1, 6.2, Theorem 1.7(2) | OK | The exceptional heights h are uniformly finitely many; m(s) ≥ c_1s^M on all of (0,1); 1/N ≤ δ is used; the grid may have any position. Only the lower bound for functions of one variable uses polynomial boundedness |
| Theorem 1.8 | OK | K_δ is compact (lower semicontinuity of ρ); every node of level 1 is good or lies over J, so the j-th good node has a place ≤ j+2ηN |
| Theorem 1.9 | OK | Differentiability of v ↦ μ_i((v,∞)); Vitali covering for the second claim |
| Theorem 1.10 | OK | Discrepancy N^{−2β} with 2β = 1/(2(s+1)); S_a = ℤ^n∩λU_a (tested point by point); g_i and μ_i depend on N, the constants and t_0 do not; one level u_* serves all dyadic t; αβ/2 < 2β |
| Theorem 1.11 | OK | Negation of (3); primes in (N/2, N]; ln N ≤ 2 ln p_i; at most (4C+1)^n exceptional points |
| **Proposition 9.1** (one check before) | OK, complete | If ∣x_0+Qm∣ < M ≤ N/2, then x_0+Qm ∈ R exactly if all coordinates are ≥ 0; the children in the tree of the support are consecutive integers from ⌈b_i⌉; ∣m_i−b_i∣ < place; μ ≥ ½N^{ε²/n}. The last sentence after the proof needs a precise form (MINOR 9) |

**Upper bounds.** The paper proves only the one for the cube and quotes the order ln^nN for polyhedra. Both are correct. No upper bound is claimed for the new classes, and none of the order ln^nN holds there: for a ball the order is N^{(n−1)/2}.

**What remains open** agrees with the sheet N223. (4) is a real question: it does not follow from the conjecture by Theorem 1.11, because the constant there depends on C. For (3) see MINOR 5.

**Not more than the sheet:** the theorems are items (ii)–(viii) of N223 and item (i). Beyond the sheet are Proposition 9.1 and Remarks 3.2, 4.4; their proofs in the paper are complete.

## 2. Findings

The exact old and new texts are in Section 5 and in `fixes.diff`.

**MAJOR**

1. *Section 1.4, "Methods", and the example after Theorem 1.4: credit to Travaglini.* [Tr, p. 110], "More general Dirichlet kernels": he takes a compact V ⊂ ℝ², the closure of an open set, with the origin in its interior and a boundary of finite upper Minkowski measure, that coincides with an angle on a disc B(a,ε) about its vertex a, and writes: "The Lebesgue constants of D_N range from log²(N) to N^{1/2} (see the proof of Theorem 1 and [18])". So for one angle in the plane and integers N the bound of Theorem 1.4 is known in substance, also for the square with cusps. Fix: a paragraph in Section 1.4 and a reference after the example.

**MINOR**

1. *Section 1.4: "the real dilations … are new" is wrong in the plane.* Nazarov and Podkorytov recall c(W) log²λ ≤ L_λ ≤ C(W) log²λ for every closed bounded polygon, "neither convex, nor connected", for λ → +∞ through the reals ([NP], §0, item 1). New are the constant c(n) for non-convex polyhedra and the translations.
2. *Section 1.4, [Li, (6.1)].* The survey writes "there exist two positive constants C_1 and C_2 … such that for each polyhedron E". Read literally, this would contain the constant c(n) that the paper claims as new. For C_2 it is false: by [NP, §0, item 2] the constant for polygons grows with the number of sides. One sentence added.
3. *Section 1.4, Lebedev.* Hölder's inequality alone does not give a power of R. One also needs that the integral of the square of the transform over ∣x∣ > R is O(1/R), which holds for C¹ boundaries. With it the claim is correct: for p = 1+(n−1)α/(n+α) and κ < (p−1)/(2−p) the L¹ norm over ∣x∣ < R is not O(R^κ).
4. *Section 1.4, [Als].* The step from the inverse theorem to L_N(W)/ln N → ∞ is not obvious, and nothing is said about it. The derivation on the sheet is correct; the hint of version 3.2 (integers k_1+Mk_2 on a planar section) is put back.
5. *Section 1.5(3).* "n ≥ 3" says silently that the case n = 2 is known, but no proof and no reference is given. Version 3 (Corollary 7.8(c)) covers sets bounded by finitely many C² arcs. The fix says this. A complete proof for n = 2 is in the optional patch (Section 3).
6. *Section 1.6: version 3 is not described correctly.* The list is introduced by "all for n = 2". Not contained in version 4 and not for n = 2 only: the explicit constants of Theorem 1.7 of version 3, in every dimension. Theorem 1.5 of version 3 loses more than its constant: it covers sets without interior points. Also missing is the lower bound of order N for random sets (Theorem 11.9). New text for the list. The other items are described correctly. (Not in the patch: the text sends the reader to version 3, so it should be available together with version 4.)
7. *Theorem 1.5.* `REVISIONS.md` says that it contains Theorem 1.8 of version 3 (protrusions on p hyperplanes). As stated it does so only for p ≤ N^{1−ε}. The proof gives the general form: fewer than Q^n changed points imply ‖R‖ ≥ c_1 ln^n(N/Q). One sentence after the proof.
8. *Section 7.* "A node of level 1 is an integer κ with t ∈ π(W)" reads like a definition; not every such integer is a node. Reworded. The proof uses only the correct direction.
9. *End of Section 9.* "if the sets R violate (3)" has no precise meaning for a single R. Reformulated for a sequence. Also a credit: for sets R with nonnegative coordinates the bound follows from Hardy's inequality on the polydisc, as in the proof of Theorem 4.2 of Kolomoitsev and Lomako (Trans. AMS 370 (2018)); version 3.2 had this reference.
10. *"Hölder domain"* is used after Theorem 1.4 and in the abstract, but never defined; in the literature the term also has another meaning. Defined in Corollary 1.3(2).
11. *Theorem 1.9.* If F is of class C^n, n ≥ 2, then for almost every u much more is known: Sard's theorem and [Li, Theorem 1.3] give the order N^{(n−1)/2} at least. This is on the sheet and should be said.
12. *Section 1.1.* Boundedness and the dependence of the constant on W are implicit in the source. One sentence.
13. *Wording and one reference:* "the danger are fibres"; "outside of the cases"; [Li, Lemma 4.2] for localization by windows; in Section 8, Step 4, one should say that g_i and μ_i depend on N and that the constants do not (Step 5 chooses t_0 independent of N).

## 3. Optional patch (needs a second check before it is used)

`optional_after_fixes.diff`, to be applied after `fixes.diff`:
(a) **Proposition: in the plane every bounded set with interior points that is definable in some o-minimal expansion of the real field, polynomially bounded or not, satisfies (N)**, with a complete proof (one-sided strictly convex boundary arc → Theorem 1.4 for W or its complement; otherwise a polyhedron up to finitely many lines). It answers the question behind MINOR 5.
(b) One remark: (3) of Theorem 1.11 is false for functions with values in [0,1]. This is Proposition 10.2 of version 3, with the proof of Lemma 2.4(2).

## 4. Sources opened, numerics, build

- *Opened:* Liflyand 2006 (Sections 1.2, 4.2, 4.3, 6.1, bibliography); Travaglini 1993 (pp. 103–110); Nazarov–Podkorytov (§0, author's file); Baiborodov 1982 (p. 895: theorem and corollary, real dilations); Ash–De Carli 2009 (Sections 1.2, 1.3; the quoted sentence is there, without proof or reference); Hanson (Theorems 1.1–1.3); Petridis (introduction); Lebedev (arXiv version: Corollaries 1, 2, 4); Dencker–Erb–Kolomoitsev–Lomako ((1.10)); Kolomoitsev–Lomako (Theorem 4.2); Alsalem (Theorem 3.15). All are quoted correctly except for the points above. *Not opened:* [KN], [vdD], [DM], [Yu], [Be], [Po], [LRZ], [MPS], [Ko] (standard, or cited after [Li] and [Tr]).
- *Credit list of the order:* Liflyand, Belinsky, Podkorytov, Baiborodov, Yudin: correct with MINOR 1 and 2. A. A. Yudin and V. A. Yudin (1985) give an upper bound for polygons with a given number of sides, quoted in [DEKL, (1.9)]; the paper does not need it. The survey names nothing by Carbery and Soria, or by Brandolini and Travaglini, on lower bounds; Brandolini (1990, 1993) concerns curved boundaries, which [Li, Theorem 1.3] covers. No further citation is needed.
- *Bibliography:* 11 entries compared with Crossref, all correct. 19 entries, all cited.
- *Search:* arXiv listings (new postings on Lebesgue constants up to 20 December 2026): nothing on dilates of non-convex sets.
- *Numerics* (evidence only): `check_proofs.py`, output `check_proofs.txt`, about 20 s of computing time: window and tree inequality, the matrix and the change of variables in Theorem 1.4 for W and for the complement, places in Theorem 1.8, S_a in Theorem 1.10 (9084 points, no difference), the set Z in Theorem 1.11, Proposition 9.1 (120 cases, n ≤ 3), Lemmas 4.1 and 4.2. No violation. The author's `code/check_v4.py` was rerun: identical output.
- *Build:* no warnings, 14 pages; author line, `pdfauthor` and acknowledgment as prescribed.

## 5. Exact replacements

Each old text occurs exactly once in `main.tex`.

**MAJOR 1 and MINOR 1 (Section 1.4)**

Old:
```
for polygons see \cite{NP}. In Theorem~\ref{t:tame}(1) the constant $c(n)$ for polyhedra that are not convex, the real dilations and the translations are new as far as we know.
```
New:
```
for polygons, convex or not, and real dilations see \cite[\S0]{NP}. In Theorem~\ref{t:tame}(1) the constant $c(n)$ for polyhedra that are not convex and the uniformity in the translations are new as far as we know.

\emph{Sets that agree with a polygon near one point.} Travaglini calls a compact set $V\subset\R^2$ partially polygonal if it is the closure of an open set, contains the origin in its interior, has a boundary of finite upper Minkowski measure, and agrees with an angle in some disc about the vertex of this angle. He writes that the Lebesgue constants of these sets range from $\ln^2N$ to $N^{1/2}$, with reference to the proof of his theorem \cite[p.~110]{Tr}. So for one angle in the plane and integers $N$ the bound in Theorem~\ref{t:exposed} is known in substance. This includes the square with cusps mentioned after that theorem.
```

**MAJOR 1 (after Theorem 1.4)**

Old:
```
but Theorem~\ref{t:exposed} does, with a corner of the square as the point $q$.
```
New:
```
but Theorem~\ref{t:exposed} does, with a corner of the square as the point $q$; see also Section~\ref{s:known}.
```

**MINOR 13 (Section 1.4, Methods)**

Old:
```
Restriction to cosets of sublattices and localization by windows are standard; localization at a vertex of a polyhedron is in \cite{Tr}.
```
New:
```
Restriction to cosets of sublattices and localization by windows are standard \cite[Lemma~4.2]{Li}; localization at a vertex of a polyhedron is in \cite{Tr}.
```

**MINOR 13 (Section 1.4, Methods)**

Old:
```
Theorems~\ref{t:main}, \ref{t:exposed} and~\ref{t:tame}(2) outside of the cases named above
```
New:
```
Theorems~\ref{t:main}, \ref{t:exposed} and~\ref{t:tame}(2) outside the cases named above
```

**MINOR 2**

Old:
```
is stated in \cite[(6.1)]{Li} with reference to Belinsky \cite{Be}.
```
New:
```
is stated in \cite[(6.1)]{Li} with reference to Belinsky \cite{Be}. (The wording there suggests constants that do not depend on the polyhedron. For the upper bound this is impossible: for polygons with rational slopes and without parallel sides $L_N(W)/\ln^2N$ tends to a fixed multiple of the number of sides \cite[\S0]{NP}.)
```

**MINOR 3**

Old:
```
By H\"older's inequality this implies that the $L^1$ norm of this Fourier transform over the ball $\abs x<R$ exceeds a fixed power of $R$ for arbitrarily large $R$.
```
New:
```
The integral of its square over $\abs x>R$ is at most $C/R$. So by H\"older's inequality its $L^1$ norm over the ball $\abs x<R$ exceeds a fixed power of $R$ for arbitrarily large $R$.
```

**MINOR 4**

Old:
```
then $L_N(W)/\ln N\to\infty$ for every bounded $W\subset\R^n$, $n\ge2$, that contains a ball. For domains
```
New:
```
then $L_N(W)/\ln N\to\infty$ for every bounded $W\subset\R^n$, $n\ge2$, that contains a ball; one applies it to the integers $k_1+Mk_2$, where $k$ runs over the lattice points of a planar section of $NW$ and $M$ is large. For domains
```

**MINOR 5**

Old:
```
\item Bounded sets that are definable in o-minimal structures which are not polynomially bounded, $n\ge3$.
```
New:
```
\item Bounded sets with interior points that are definable in o-minimal structures which are not polynomially bounded. (In the plane, sets that are bounded by finitely many regular arcs of class $C^2$ satisfy \eqref{e:N}; this is in version~3, see Section~\ref{s:versions}.)
```

**MINOR 6**

Old:
```
The following results of version~3, all for $n=2$, are not contained in it, and we refer to version~3 for them: bounds with explicit constants for finite sets of lattice points that have one clean corner or one convex cap; explicit constants under a condition on the sections of $W$ by the lines $\xi\cdot x=\inf_W\xi\cdot x+s$, $\xi\in\Z^2$, for small $s$, where $W$ need not contain a ball; bounds that are uniform for all unions of at most $m$ convex sets and for all rectilinear sets with at most $m$ cuts per axis; a multiscale perturbation theorem for corners; quasi-periodic sets with concave profiles; and a negative answer to a question on dyadic frequency boxes.
```
New:
```
The following results of version~3 are not contained in it, and we refer to version~3 for them. In every dimension: explicit constants for sets that are convex near an extreme point. For $n=2$: the bound $c\ln^2N$, with an explicit constant $c$, for all bounded sets $W$ whose sections by the lines $\xi\cdot x=\inf_W\xi\cdot x+s$, $\xi\in\Z^2$, contain segments of length $\kappa s^\gamma$ for small $s>0$, where $W$ need not contain a ball; bounds with explicit constants for finite sets of lattice points that have one clean corner or one convex cap; bounds that are uniform for all unions of at most $m$ convex sets and for all rectilinear sets with at most $m$ cuts per axis; a multiscale perturbation theorem for corners; quasi-periodic sets with concave profiles that may depend on $N$; a lower bound of order $N$ for certain random sets of lattice points; and a negative answer to a question on dyadic frequency boxes.
```

**MINOR 7**

Old:
```
we have $N/Q\ge\frac12N^{\eps/n}\ge N^{\eps/2n}$ for $N\ge4^{n/\eps}$.
\end{proof}
```
New:
```
we have $N/Q\ge\frac12N^{\eps/n}\ge N^{\eps/2n}$ for $N\ge4^{n/\eps}$.
\end{proof}

The proof gives more. If $Q\ge1$ is an integer, if $N/Q$ is large enough for \eqref{e:N}, and if $R$ and $\Z^n\cap(NW_0+b)$ differ in fewer than $Q^n$ points, then $\norm R\ge c_1\ln^n(N/Q)$.
```

**MINOR 8**

Old:
```
A node of level $1$ is an integer $\kappa$ with $t=(\kappa-b_1)/N\in\pi(W)$.
```
New:
```
For an integer $\kappa$ let $t=(\kappa-b_1)/N$. If $\kappa$ is a node of level $1$, then $t\in\pi(W)$.
```

**MINOR 9**

Old:
```
So if the sets $R$ violate (3), then for every fixed $\eps>0$ and large $N$ every ball $B(v,M)$ with a vertex $v$ and $N^\eps\le M\le\frac N2$ contains more than $M^{n-\eps}$ points of $R\setminus Q_N$.
```
New:
```
Suppose that (3) fails, that is, there are integers $N_j\to\infty$ and sets $R_j$ with $Q_{N_j}\subset R_j\subset[-CN_j,CN_j]^n$ and $\norm{R_j}/\ln^nN_j\to0$. Then for every $\eps>0$ and all large $j$ every ball $B(v,M)$ with a vertex $v$ of $[0,N_j-1]^n$ and $N_j^\eps\le M\le\frac12N_j$ contains more than $M^{n-\eps}$ points of $R_j\setminus Q_{N_j}$. If all points of $R$ have nonnegative coordinates, then the bound $\norm R\ge c(n)\ln^nN$ is known: it follows from Hardy's inequality on the polydisc, as in the proof of \cite[Theorem~4.2]{KL}.
```

**MINOR 9 (bibliography)**

Old:
```
\bibitem{Ko}
S.~V.~Konyagin,
```
New:
```
\bibitem{KL}
Yu.~Kolomoitsev and T.~Lomako, \emph{On the growth of Lebesgue constants for convex polyhedra}, Trans. Amer. Math. Soc. \textbf{370} (2018), no.~10, 6909--6932; arXiv:1801.00608.

\bibitem{Ko}
S.~V.~Konyagin,
```

**MINOR 10**

Old:
```
\item Bounded open sets that are, near every boundary point and in suitable orthonormal coordinates, the region above the graph of a H\"older continuous function with exponent $\alpha$; the constant depends only on $n$ and $\alpha$. In particular bounded Lipschitz domains, with a constant that depends only on $n$.
```
New:
```
\item Bounded H\"older domains, that is, bounded open sets that are, near every boundary point and in suitable orthonormal coordinates, the region above the graph of a H\"older continuous function with exponent $\alpha$; the constant depends only on $n$ and $\alpha$. For $\alpha=1$ these are the bounded Lipschitz domains, and the constant depends only on $n$.
```

**MINOR 11**

Old:
```
For all $u\in(0,\max F)$ outside a set of Hausdorff dimension $0$ it satisfies \eqref{e:N} with some constant.
\end{theorem}
```
New:
```
For all $u\in(0,\max F)$ outside a set of Hausdorff dimension $0$ it satisfies \eqref{e:N} with some constant.
\end{theorem}

If $n\ge2$ and $F$ is of class $C^n$, then more is known for almost every $u$: by Sard's theorem $\{F=u\}$ is a compact hypersurface of class $C^n$, all principal curvatures are nonzero at one of its points, and $L_N(W_u)\ge c(u)N^{(n-1)/2}$ for large $N$ by \cite[Theorem~1.3]{Li}.
```

**MINOR 12**

Old:
```
We read the conjecture as follows.
```
New:
```
That the set is bounded, so that the sums are finite, and that the constant may depend on the set is implicit there. We read the conjecture as follows.
```

**MINOR 13 (Section 1.3)**

Old:
```
the danger are fibres that are nonempty but small.
```
New:
```
the danger lies in fibres that are nonempty but small.
```

**MINOR 13 (Section 8, Step 4)**

Old:
```
let $\mu_i(I)=\abs{\{y:g_i(y)>0,\ g_i(y)\in I\}}$ for intervals $I$.
```
New:
```
let $\mu_i(I)=\abs{\{y:g_i(y)>0,\ g_i(y)\in I\}}$ for intervals $I$. These functions and measures depend on $N$, the constants below do not.
```

## 6. Files

| File | md5 |
|---|---|
| `code_audit1_v4/check_proofs.py` | `a68cd5ceec0081433fd6708f250c73d6` |
| `code_audit1_v4/check_proofs.txt` | `973f182a1731d77fe82c21fe02a8e9e4` |
| `code_audit1_v4/fixes.diff` | `99a12a5d3e4650680236ccd4f9280eb7` |
| `code_audit1_v4/optional_after_fixes.diff` | `44820d8311982b316d6ff20d85064ff3` |

`main.tex` at the end of the audit: `5a6855e9db6bddc210e50eb44a061dbd`. No git command that writes was run.
