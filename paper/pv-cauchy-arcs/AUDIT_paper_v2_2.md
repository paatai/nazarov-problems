Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 3 minor and 2 cosmetic ones. Theorem 1.12, Corollary 1.13 and Lemma 8.1 are correct, also the new proof of the uniqueness in Section 8.2. Read: `paper/pv-cauchy-arcs/main.tex`, version 2, md5 d8f6b8c25ccf9396526559e64fafe4b4, 28 pages (commit 467cfd55d; unchanged at ed8edce63). Audit from 04:29 to 04:42 PT, 30 December 2026. The report of auditor 1 was not opened.

# Paper audit 2 of the new parts of `paper/pv-cauchy-arcs`, version 2 (N054)

Scope: abstract, Section 1 (as far as it changed), Sections 1.7, 1.8, 8, 9; Sections 5 and 7 as far as they are used. A comparison of the two versions shows: only the lines named in REVISIONS.md changed; Sections 2 to 7 are identical in versions 1.1 and 2.

## 1. Table of the new statements

| Statement | Verdict |
|---|---|
| Definition 1.11, the paragraph after it | VALID |
| Theorem 1.12(a), existence | VALID |
| Theorem 1.12(a), uniqueness | VALID; one half sentence is missing in the case of a tip (issue 3) |
| Theorem 1.12(b) | VALID WITH FIX: "is nu_T" must be "is the image of nu_T under z -> az+b" (issue 1) |
| The paragraph after Theorem 1.12 | VALID (O2) |
| Corollary 1.13 | VALID |
| Lemma 8.1 | VALID |
| Abstract, Section 1.8, Section 1.9 (new sentences) | correct |
| Section 1.1, last sentence (new wording) | too strong (issue 2) |

## 2. What I derived

**Section 9.** (T1)–(T5) for the tree with the vertices c, y_1, y_2 and four tips; (H1), since only finitely many spikes are higher than a given s; (H2) by Borel–Cantelli and s_k/|t_k-t| <= s_k^{1/2}. Own walk around the tree: the passages give theta_1, ..., theta_4 as printed, modulo 2(l_1+l_2); the differences 2l_1 and 2l_2 are irrational multiples of 2 pi m. Proposition 1.10 applies, because the arcs e_a in (7.3) are exactly the four folded edges. "No segment": the two reflections would give theta_1 = theta_2. "No set p^{-1}(I)": at most one I' can give a solution that charges both arcs, so some I' gives a solution on one arc, which would be a segment. Correct.

**Section 8.3.** Critical points in a gap of a good set: only the type -Re zeta^2, at most one. Step 1: only finitely many gaps are removed, each with finitely many critical points; D(E) = D(E_0) plus the removed gaps; no arc becomes a point. Step 2: (8.3); equality of H on both passages; first up, then down over one v_i; levels, (H1), (T1), (T2), (T3), (T5). Step 3: the path has one or two vertical edges; the reflection in the arc fixes the only line that ends at x_1; the enlarged set is good and has fewer arcs. Step 5: a common point of the gaps gives gamma = gamma'; a' and b' are ends of arcs of E' because K accumulates there from the other side; (T4) gives a further line lambda; lambda is a complete line of C minus E and belongs to D(E), against the goodness of E. Correct.

**Section 8.2.** Existence: segments over v_i and accessible boundary points; charts at inner points, at vertices with two folded edges (angles pi(1+2b), equal by (T5)), with one folded edge, with level -infinity; factor 1/pi for the measure; no mass at vertices; opposite boundary values. Uniqueness: D' = D(E') as in Section 5.4. Facts (i), (ii) are right. Formula (8.2): "<=" by (i) along e, ">=" by upper semicontinuity. New step, end that is not a tip: U(p) = U(x) by (8.2), (H1), (a), (i); so the top over v lies strictly between x and p, and the line v ends there with t = 0 at a level above u(x)+u_0, against (a). Here the case t = 0 of (a) is really needed. New step, tip: see issue 3. Conclusion: H' = H + u_0 on J, the extension to X is conformal. Correct.

**Lemma 8.1.** Borel set (sup is lower semicontinuous), compact A, Lipschitz majorant h_1, F. and M. Riesz in N_1, limits along radii, |A'| > 0; reflection of G minus the logarithmic integral; Lindelöf type theorem; union of two sectors has the opening pi+|b|-2eps > pi; c s^{pi/alpha} <= 2s/|kappa| is impossible. Correct.

**Numerical check.** For the two arcs of Figure 1 (end points and Re z_0 as printed) the period condition gives Im z_0 = 0.02955, the arcs have pi times the masses 1.543859 and 1.597733 (printed: 1.2253+0.3186 and 0.3320+1.2657), and equation (1.2) holds for nu with an error of 1e-10. The dimension of N(E) cannot be read off numerically: the equation is of the first kind with an analytic kernel.

## 3. Issues (old and new text; every old text occurs exactly once; the paper compiles with all changes, 28 pages, no warning)

Fatal: none. Major: none.

**1.** Minor. Theorem 1.12(b), line 234. nu_T is one fixed measure for every T in (a). So (b) is false as printed: a dilated copy of nu_T is in the class, but it is not nu_T. Theorem 1.5(c) has the right form.

Old:

```latex
\item[(b)] Every measure in $\mathcal A$ is $\nu_T$ for exactly one decorated plane tree $T$.
```

New:

```latex
\item[(b)] For every $\nu\in\mathcal A$ there is exactly one decorated plane tree $T$ such that $\nu$ is the image of $\nu_T$ under a map $z\mapsto az+b$, $a\ne0$.
```

**2.** Minor. Section 1.1, last sentence, line 59 (changed in version 2). An arc is of class C^1 there. Solutions with infinitely many gaps on arcs that meet, or on arcs that are not analytic, are not described; Section 1.8 says so.

Old:

```latex
Here we give such a description for the positive solutions on finite unions of arcs.
```

New:

```latex
Here we give such a description for the positive solutions that fill finite unions of arcs, and for all positive solutions on finite unions of disjoint real-analytic arcs.
```

**3.** Minor. Section 8.2, uniqueness, case of a tip, line 787. "It continues along e down to p" needs that there is no critical point between x and p. Strict monotonicity of U along e alone does not exclude one (example: Re zeta^3 on the real line). It is excluded because a line outside E' would go down from it, and no line of D(E') = D' ends at an inner point of e. The same fact is used in Step 5 of Section 8.3 ("this changes neither ... nor the vertical edges").

Old:

```latex
No line of $D(E')=D'$ ends at $x$. Hence $x$ is not a critical point, because otherwise a line outside $E'$ would go down from $x$. So exactly one line outside $E'$ ends at $x$; it comes down from infinity, and by (ii) it continues along $e$ down to $p$.
```

New:

```latex
No line of $D(E')=D'$ ends at $x$ or at an inner point of $e$. Hence $x$ is not a critical point, because otherwise a line outside $E'$ would go down from $x$. So exactly one line outside $E'$ ends at $x$; it comes down from infinity, and by (ii) $U$ is strictly decreasing along $e$ from $x$ to $p$. There is no critical point between $x$ and $p$, because from such a point, too, a line outside $E'$ would go down. So the line continues along $e$ down to $p$.
```

**4.** Cosmetic. Section 8.3, Step 2, line 804. Lemma 7.4 is stated in Section 7.3 and 7.4 for a pair of solutions nu_1, nu_2.

Old:

```latex
and (H2) is Lemma~\ref{lem:T}.
```

New:

```latex
and (H2) is the first statement of Lemma~\ref{lem:T}, whose proof uses only one solution.
```

**5.** Cosmetic. Section 8.2, vertices with two folded edges, line 765.

Old:

```latex
then $\mathcal N^\pm$ is a piece of $O$.)
```

New:

```latex
then $\mathcal N^\pm$ is a piece of $O$, or two such pieces that are glued along this up-edge.)
```

## 4. Optional

**O1.** Line 749: exact place; Theorem 2 of that paper is what is used.

Old:

```latex
so by a theorem of Lehto and Virtanen \cite{LV}
```

New:

```latex
so by a theorem of Lehto and Virtanen \cite[Theorem~2]{LV}
```

**O2.** Line 238: "can be chosen freely" with the one restriction of Definition 1.11.

Old:

```latex
a finite pattern, finitely many lengths and levels, and on every folded edge
```

New:

```latex
a finite pattern, finitely many lengths and levels (on a vertical edge the upper end has the higher level), and on every folded edge
```

**O3.** Lemma 8.1, Step 3, line 751: the function Y needs a positive lower bound on the arc |W-P| = delta. This holds after the angle and the radius are made a little smaller.

Old:

```latex
We compare it in this sector with
```

New:

```latex
We may assume that the closed sector without $P$ lies in $N$. We compare $Y$ in this sector with
```

## 5. Sources, credits, sheet, form

- [Ran, Theorem 3.8.3] (connected sets with more than one point are not thin at the points of their closure) and [LV, Theorem 2] (an asymptotic value of a normal function is an angular limit; univalent functions are normal) say what is used. I saw the text of [LV]; for [Ran] I saw only two papers that quote this theorem with number and page (79). Data of both entries are correct.
- (H2) agrees with the condition (T) in part (C)(b) of the sheet N054.
- Sheet N054, items (L)(e), (f), the outline and the list of papers: compared with Section 1.7, sentence by sentence; they agree. (L)(e) already has the right form of issue 1 ("up to maps z -> az+b"). After the merge the sentence on version 2 ("the paper audit of these sections is pending", line 472) has to be changed.
- Formal points: first page and author field are right; the acknowledgments sentence is there; no other names of companies or products, no e-mail address, no "??"; my build gives the same text as main.pdf; 28 references, all cited.
- STATUS.md: its description of the new parts is correct.

## 6. Limits

Version 1.1 was not audited again. From Sections 2, 5 and 7 I used Lemma 2.2, Sections 5.1 to 5.4, Lemmas 7.1, 7.2, 7.4, 7.5(b) (first part), (7.3), (7.4) and the proofs of Corollary 1.9 and Proposition 1.10; I read them, but not as a hostile auditor. I read neither the constructor's text nor the earlier audits and blind reports.
