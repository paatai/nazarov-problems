Curated by Paata Ivanisvili

# Reader's report: the new part of the sheet N054 (Theorem 2), statements compared with the sources

30 December 2026. Read: EX/sheet/problem_neutral.tex as built at 14:27 PT (sha256 bec2767c...). Sources: [C1], [C2] = constructor_1.md, constructor_2.md of target -8; [B1], [B2], [B3] = the texts of target -9; AUDIT-8, AUDIT-9 = the two files AUDIT.md. Proofs were not checked. "Printed" is the exact text of the sheet, "New" the text to put in its place.

**Classes.** ERROR: as printed the sentence is false, or not covered by the sources or the records, and a reader is misled about what is known. INEXACT: the intended statement is right, but a restriction or a convention is missing, and this matters. OPTIONAL: wording, or an addition that helps.

**Result: OK AFTER FIXES. 2 ERROR, 12 INEXACT, 8 OPTIONAL.** The statements (a) to (f) of Theorem 2 agree with the sources in class, quantifiers, factor and signs, once the conventions in findings 3 to 5 are written down. Both ERRORs are on page 1 (one of them also in the audit records), not in the theorem.

## 1. Findings

### ERROR

**1. ERROR. The statements on the checks do not agree with AUDIT-9.** Places: page 1, "Our progress"; first item of the audit records.

Printed:
```latex
Every part of both theorems has a hostile audit and a blind reconstruction.
```
```latex
and the criterion for a unique embedding in~(f), and typical solutions: for each of them one hostile audit and one independent reconstruction)
```
What is wrong: for Theorems B3, B3+ and B3e, that is, for the two statements on typical measures at the end of (f), AUDIT-9 and STATUS.md of target -9 say "independent reconstruction: RUNNING since 14:01 PT", and the folder has no reconstruction of B3. (The report in work, as saved at 14:30 PT, has B3 and B3e as PROVED, level 1, and B3+, the positive measures, as "in work".)

New, as long as the table says RUNNING:
```latex
Every part of both theorems has a hostile audit, and every part has a blind reconstruction except the two statements on typical measures at the end of Theorem~2(f), for which it is not finished.
```
```latex
and the criterion for a unique embedding in~(f): for each of them one hostile audit and one independent reconstruction; the two statements on typical measures in~(f): one hostile audit, the independent reconstruction is not finished)
```
If only B3+ is still open when the sheet is printed, write "the last sentence of Theorem~2(f), on typical positive solutions," for "the two statements on typical measures at the end of Theorem~2(f)", and the same in the second place. If all three are finished and AUDIT.md and STATUS.md say so, the printed text can stay. The words "passed hostile audit and blind reconstruction" at the beginning of "Our progress" on page 1 and of Section 3 cover these two statements only from then on.

**2. ERROR. "Exactly the surfaces with at most one end occur."** Place: page 1, box, Theorem 2.

Printed:
```latex
\emph{Without atoms} the list is complete: exactly the surfaces with at most one end occur, with any sign of finite variation and any embedding that sends the end to~$\infty$; every connected surface has an embedding. [(c), (e)]
```
What is wrong: a surface occurs only if it has a sign of finite variation (and, if it is not connected, an embedding). [C1], first page: the surface is free "as far as it has (N) and at least one branch of finite variation". The Corollary in [C2] assumes the branch. Which surfaces have one is not decided (AUDIT-8, and the sheet itself). The audit R5, Step 9, has an example of a connected surface with (S), (P), (N) and finite area without such a sign (his own example, not read by a second person).

New:
```latex
\emph{Without atoms} the list is complete: its items are exactly the surfaces with at most one end, together with a sign of finite variation and an embedding that sends the end to~$\infty$; every such sign and every such embedding is allowed. Every connected surface has an embedding; it is not decided which surfaces have such a sign. [(c), (e)]
```

### INEXACT

**3. INEXACT. The factor $1/4\pi$ is right only if a jump counts as $\pm2$.** Place: Theorem 2(a).

Printed:
```latex
The rest of $\nu$ is the image under $Z$ of the jumps of $\varepsilon$, divided by $4\pi$; jumps along $\psi$ get the factor~$i$.
```
What is wrong: the source has $\int f\,d\nu_c=\frac1{2\pi}(D_\varphi+iD_\psi)1_{M_+}(f\circ Z)$, and $1_{M_+}=(1+\varepsilon)/2$. So $1/4\pi$ and $i$ are right for jumps of $\varepsilon$ with their value, $+2$ or $-2$. In item 2 of the data jumps are numbers, each counts 1. With this reading (a) gives half of the measure and no sign ([C1], 3.10: the number of jumps along $\varphi$ is $2\pi\int|\operatorname{Re}g|\,ds$).

New:
```latex
The rest of $\nu$ is the image under $Z$ of the jumps of $\varepsilon$, divided by $4\pi$, where a jump from $-1$ to $1$ in the direction of the flow counts as $+2$ and a jump from $1$ to $-1$ as $-2$; jumps along $\psi$ get the factor~$i$. In a formula, for bounded continuous $f$,
\[\int f\,d\nu=\sum_{x_j\ne\infty}m_jf(x_j)+\frac1{4\pi}\int_M\Bigl(\sum_{0<s\le1}[\varepsilon]^\varphi_s(x)\,f(Z(\varphi_sx))+i\sum_{0<t\le1}[\varepsilon]^\psi_t(x)\,f(Z(\psi_tx))\Bigr)d\mu(x),\]
where $[\varepsilon]^\varphi_s(x)$ is the jump of $\varepsilon(\varphi_\cdot x)$ at the time $s$ and $[\varepsilon]^\psi_t(x)$ that of $\varepsilon(\psi_\cdot x)$ at the time~$t$.
```
(The first sentence is enough; the formula is a help.)

**4. INEXACT. Ends: counted twice, sign of the residue open, only asymptotically cylinders.** Place: condition (N).

Printed:
```latex
There are at most countably many \emph{ends}, half-infinite cylinders $A_j\subset M$, whose circumference and direction are given by a complex number $m_j\ne0$, the \emph{residue}. Up to loops around them, of finite total length, $M$ is exhausted by
```
What is wrong: with $A_j$ also $\iota A_j$ is such a set in $M$, with the residue $-m_j$. So, as printed, "exactly one end" in (c) is never true for $M$ (there are two cylinders), and the sign of the mass $m_j$ in (a) is not fixed. In the source an end is a subset of $M_+=\{\varepsilon=1\}$ (Definition 5), so the branch fixes the sign, and (N$_{\rm e}$) is a condition on the surface together with the branch ([C2], 5.1). In general an end is a cylinder only asymptotically: the source has "look like half-infinite cylinders", with errors that tend to 0 (it is an exact cylinder, for instance, if its end point is isolated in the support).

New:
```latex
There are at most countably many \emph{ends}. An end is a pair $A_j,\iota A_j$ of sets in $M$ that look, far out, more and more like half-infinite cylinders. The circumference $2\pi|m_j|$ and the direction of $A_j$ are given by a complex number $m_j\ne0$, the \emph{residue}; $\iota A_j$ has the residue $-m_j$. If a branch (see~2.) is given, $A_j$ is the one of the two sets on which it is~$1$; this fixes the sign of $m_j$. Up to loops around the ends, of finite total length, $M$ is exhausted by
```

**5. INEXACT. The balance point mixes $\nu$ and $e^{i\theta}\nu$.** Place: Theorem 2(d).

Printed:
```latex
$e^{i\theta}\nu$ is given as in (a) and $\lim_{r\to0}\int_{|w-x_j|>r}\frac{d\nu(w)}{x_j-w}=0$ at every end point $x_j\ne\infty$. This is $C(\nu)(x_j)=0$; it says that the embedding is \emph{balanced} at the atom: the limit exists, and the \emph{balance point} $a_j=x_j+m_j/\beta_j$ of the end is~$\infty$, where $\beta_j$ is the limit of the means of the integrals over $r\in(\rho,2\rho)$. (If $x_j$ is isolated and a M\"obius map
```
What is wrong: by (a), $m_j$ is the mass of $e^{i\theta}\nu$ at $x_j$, but the integrals are those of $\nu$. So $m_j/\beta_j$ has a false factor $e^{i\theta}$, and with this $a_j$ the sentence on the centre $L(a_j)$ is false if $\theta\ne0$ and $\beta_j\ne0$. In (0.3) of [C2] both belong to the same measure. The equation itself is not affected. Also missing: $\rho\to0$; $a_j=\infty$ for $\beta_j=0$; "isolated" means isolated in the support, not only among the atoms ([C2], 4.2).

New:
```latex
$\nu_\theta=e^{i\theta}\nu$ is given as in (a) and $\lim_{r\to0}\int_{|w-x_j|>r}\frac{d\nu_\theta(w)}{x_j-w}=0$ at every end point $x_j\ne\infty$. This is $C(\nu)(x_j)=0$; it says that the embedding is \emph{balanced} at the atom: the limit exists, and the \emph{balance point} $a_j=x_j+m_j/\beta_j$ of the end is~$\infty$. Here $m_j=\nu_\theta(\{x_j\})$, and $\beta_j$ is the limit, as $\rho\to0$, of the means of these integrals over $r\in(\rho,2\rho)$, if it exists; $a_j=\infty$ if $\beta_j=0$. (If $x_j$ is an isolated point of $\operatorname{supp}\nu$ and a M\"obius map
```

**6. INEXACT. The atoms are not jumps, and the square sees them.** Places: page 1, box; Theorem 2, "In words".

Printed (box, two sentences; "In words", two sentences):
```latex
The square $(\mathcal C\nu)^2$ does not see the set that carries a solution~$\nu$.
```
```latex
A solution is given by such a surface, a sign on it, whose jumps are the measure, and a conformal map of it into the sphere.
```
```latex
$(\mathcal C\nu)^2$ does not see the set that carries $\nu$, because $\mathcal C\nu$ changes its sign across it.
```
```latex
$\nu$ is given by this surface, a sign on it, whose jumps are the measure, and a conformal map of it into the sphere.
```
What is wrong: this is the text of [C1], which is on measures without atoms. An isolated atom is a double pole of the square, and the atoms are ends of the surface and not jumps of the sign ([C2], first page, and (a) of the sheet).

New, in the same order:
```latex
Off the atoms the square $(\mathcal C\nu)^2$ does not see the set that carries a solution~$\nu$.
```
```latex
A solution is given by such a surface, whose ends are the atoms (and the point~$\infty$ if $\nu(\C)\ne0$), a sign on it, whose jumps are the rest of the measure, and a conformal map of it into the sphere.
```
```latex
Off the atoms $(\mathcal C\nu)^2$ does not see the set that carries $\nu$, because $\mathcal C\nu$ changes its sign across it.
```
```latex
$\nu$ is given by this surface, whose ends are the atoms (and the point~$\infty$ if $\nu(\C)\ne0$), a sign on it, whose jumps are the rest of the measure, and a conformal map of it into the sphere.
```

**7. INEXACT. "Cannot be read off from the surface" is true only in general.** Places: page 1, "Our progress"; last subsection, (2).

Printed:
```latex
it is a list up to one equation at every atom, which cannot be read off from the surface.
```
```latex
For solutions with atoms the embedding has to be balanced, and the surface does not decide this, (d).
```
What is wrong: Theorem 5(d) in [C2] says "In general it is not" a condition on the surface with its branch; if the embedding is unique up to Möbius maps, it is one ([C2], first page and 4.3; [B2], Section 5, item 4).

New:
```latex
it is a list up to one equation at every atom, which in general cannot be read off from the surface and its sign.
```
```latex
For solutions with atoms the embedding has to be balanced, and in general the surface and the branch do not decide this, (d).
```

**8. INEXACT. The list of what is not decided is shorter than in the sources.** Place: Theorem 2, paragraph "What is not decided". Page 1 sends the reader to this paragraph (twice), so it should be complete.

Missing, compared with AUDIT-8, AUDIT-9, [C2] 5.5, [B2] Section 5, [B3] Section 5: when the limits in (d) exist; a geometric condition for a unique embedding; the excluded directions (for real $\nu$ they contain $\theta=0$); typical solutions with atoms; the relation to the folded comb; that the surfaces are given by conditions on almost all orbits and not by explicit data (AUDIT-8). The first three are in the last subsection of the sheet, the others are not said, or only in part. "Which sets carry solutions" is answered for complex solutions; for positive ones see (E)(a).

Printed: the whole paragraph, from "Theorem~2 is a parametrization, not a test" to "not by Theorem~2." New:
```latex
Theorem~2 is a parametrization, not a test, and it is less explicit than the lists for positive measures: one can choose the surface and, if there is one, the branch, but the embedding contains the measure. The surfaces are given by conditions on almost all finite systems of orbits; explicit examples are those that are glued from polygons. Not known are: a test which surfaces have a branch of finite variation; which surfaces with ends have a balanced embedding, and when the limits in~(d) exist; all embeddings if there are several, and a geometric condition for a unique embedding; for a surface with several components, whether they have embeddings with disjoint images; the countable set of the directions $\theta$ that are excluded in~(b) (for real $\nu$ it contains $\theta=0$). Typical \emph{solutions} with atoms are not treated. For positive measures the folded comb of Theorem~1 is not derived from Theorem~2: it belongs to the excluded direction $\theta=0$, and it is not proved that the comb and the surfaces of Theorem~2 have the same embeddings. Which sets carry complex solutions, and when the equation forces $\nu=0$, is answered in~(4) and~(I)(d), not by Theorem~2; a test for a given measure is~(I)(a).
```

**9. INEXACT. Uniqueness of the data for every direction.** Place: last subsection, (3), first item.

Printed:
```latex
In Theorem~2, for a fixed direction $\theta$, only isomorphic data give the same measure, (b).
```
What is wrong: the sources claim uniqueness only for $\theta$ outside of the countable set (Theorem 2 in [C1], Theorem 5(b) in [C2]). For an excluded $\theta$ for which data exist nothing is said.

New:
```latex
In Theorem~2, for a fixed direction $\theta$ outside of the countable set in~(b), only isomorphic data give the same measure.
```

**10. INEXACT. "Images of each other under Möbius maps", and "uncountably many embeddings".** Place: the next sentence there.

Printed:
```latex
all solutions with the same connected surface and the same branch are images of each other under M\"obius maps; otherwise the surface has uncountably many embeddings, (f).
```
What is wrong: (i) [B2] proves this for solutions without atoms and with $\nu(\C)=0$; in general it is true for $\nu-\nu(\C)\delta_\infty$ on the sphere ([C2], Lemma 11). Example: a surface with one isolated end belongs to a solution without atoms with $\nu(\C)=-m_1$ and to one with an atom of mass $m_1$ and total mass 0 ([C2], Theorem 5(c), 5.2(ii)); as measures on $\C$ they are not images of each other. (ii) Every surface with an embedding $Z$ has uncountably many, namely all $L\circ Z$; what is meant is the statement in (f).

New:
```latex
all solutions with the same connected surface and the same branch are images of each other under M\"obius maps (this is meant for the measures $\nu-\nu(\C)\delta_\infty$ on the sphere); otherwise the surface has uncountably many embeddings that do not differ by M\"obius maps, (f).
```

**11. INEXACT. The condition for balance without the limits.** Place: last subsection, "What is open", item "Complex measures".

Printed:
```latex
this is a condition on the surface and the branch: one point has to be the balance point of all ends, except of an end that lies at this point)
```
What is wrong: this is not sufficient. The limits in (d) have to exist, too, after the point has been sent to $\infty$ ([C2], Theorem 5(c), with the examples in 4.1; [B2], Section 5, item 4). The checks S1, S4 and the last reading of B2 asked for this clause.

New:
```latex
both together are a condition on the surface and the branch: one point has to be the balance point of all ends, except of an end that lies at this point, and the limits in~(d) have to exist after this point has been sent to~$\infty$)
```

**12. INEXACT. Wrong pointer for complex measures on a line.** Place: last subsection, (1), last lines (an older sentence that now names Theorem 2).

Printed:
```latex
For complex measures there are more explicit lists on a line and on a Lipschitz graph, (C), (D), and for the solutions that fill finite unions of arcs, (J)(a);
```
What is wrong: (C) is on positive measures only ("Let $\nu\ge0$ be a measure on $\R$"). Complex measures on a line are the case $\Gamma=\R$ of (D), and (D) is on bounded sets.

New:
```latex
For complex measures there are more explicit lists on bounded subsets of a Lipschitz graph, lines included, (D), and for the solutions that fill finite unions of arcs, (J)(a);
```

**13. INEXACT. "Typical": the spaces are right, two things are not said.** Place: Theorem 2(f), end.

Printed:
```latex
with the distance $\|\nu-\nu'\|$. For typical positive solutions without atoms, in the sense of~(M), the comb of Theorem~1 determines $\nu$ up to $z\mapsto az+b$.
```
What is wrong: the two complex spaces are those of Theorem B3e. But "all measures in (b)" are not the solutions with atoms, and [B3] and AUDIT-9 say openly that typical *solutions* with atoms are not covered; the sheet does not. (M) has two spaces, $\mathcal S$ and $\mathcal S(B)$. Theorem B3+ is proved for both, a typical property in one does not give it in the other, and the sheet quotes (f) in (M) for $\mathcal S(B)$.

New:
```latex
with the distance $\|\nu-\nu'\|$; nothing is said on typical \emph{solutions} with atoms. For typical $\nu$ in $\mathcal S$, and for typical $\nu$ in $\mathcal S(B)$, the spaces of positive solutions without atoms in~(M), the comb of Theorem~1 determines $\nu$ up to $z\mapsto az+b$.
```

**14. INEXACT. The statement on positive measures is not proved in the sources.** Place: "Special cases of Theorem 2", last sentence.

Printed:
```latex
(This is a remark; $\theta=0$ is excluded in~(b) here, because the level lines of the potential are closed.)
```
What is wrong: [C1], first page, (iii): "a remark, not proved here"; AUDIT-8: the comb "is not derived from Theorem 5". The heading of the paragraph ("one hostile audit") lets the reader think that it is a checked statement.

New:
```latex
(The statement on positive $\nu$ is a remark and is not proved in the two texts. For real $\nu$ the direction $\theta=0$ is always excluded in~(b), because the level lines of the potential are closed.)
```

### OPTIONAL

**15. OPTIONAL. Short form of (S) and (P); pointer.** Place: "The data". (S): Definition 1 counts only orbits that meet the lines for a set of parameters of positive measure; the printed form is the older, stronger one (by AUDIT-8 the surfaces of solutions satisfy both). (P): finitely many crossings, and almost every length, are not said. The exact form of (N) is the condition (N$_{\rm e}$), which has no number.

Printed:
```latex
all other orbits in the strip have together a flux $o(r)$
```
```latex
and pieces of the orbits through almost any finitely many points form in $X$ a graph that can be drawn on the sphere
```
```latex
with all quantifiers: Definitions 1 to 5 in
```
New:
```latex
the other orbits that meet the lines $s\mapsto\varphi_s\psi_tx$ or $t\mapsto\psi_t\varphi_sx$ for a set of $t$, or of $s$, of positive measure have together a flux $o(r)$
```
```latex
and pieces, of almost every length, of the orbits through almost any finitely many points have in $X$ only finitely many crossings and form a graph that can be drawn on the sphere
```
```latex
with all quantifiers: Definitions 1 to 5 and the condition (N$_{\mathrm e}$) in
```

**16. OPTIONAL. Two conventions.** Places: (b), and (a) after the display. "Isomorphism" includes $Z$ and $\varepsilon$; $Z(M)$ is defined only up to area 0 ([C1], (1.6)).

Printed:
```latex
and these are unique up to isomorphism.
```
```latex
and $C(\nu)=0$ at $|\nu|$-almost every point without mass. The atoms of $\nu$ are the end points
```
New:
```latex
and these are unique up to isomorphism, that is, up to isomorphisms of $(M,\mu)$ that respect $\varphi$, $\psi$, $\iota$, $\varepsilon$ and $Z$ almost everywhere.
```
```latex
and $C(\nu)=0$ at $|\nu|$-almost every point without mass. ($Z(M)$ is the set, unique up to area~$0$, on which the image of $|\partial_\varphi Z|^2\mu$ has the density~$2$.) The atoms of $\nu$ are the end points
```

**17. OPTIONAL. Polygons: $X$ and $M$, and the branch.** Place: "Special cases". The glued sphere is $X$, the surface $M$ is its double cover; the star of arcs belongs to one branch.

Printed:
```latex
these are the surfaces of all solutions without atoms, with $\nu(\C)=0$ and rational $(\mathcal C\nu)^2$; the embedding is unique up to M\"obius maps, and the branch is arbitrary. So every polygon with all sides folded gives a solution on a star of arcs.
```
New:
```latex
these spheres are the quotients $X=M/\iota$ of the surfaces of all solutions without atoms, with $\nu(\C)=0$ and rational $(\mathcal C\nu)^2$; the embedding is unique up to M\"obius maps, and every branch of finite variation is allowed. So every polygon with all sides folded gives, with the sign $1$ on the polygon, a solution on a star of arcs.
```

**18. OPTIONAL. What the readers of the reconstructions had.** Place: audit records, target -8. AUDIT-8 says that the statement files belong to version 1 of the definitions, and that the reader of 2a used his own reconstruction of the existence theorem. The nine audits are by five auditors.

Printed:
```latex
nine hostile audits, each of one part of the two texts,
```
```latex
five of them from the statements alone (level~1).
```
New:
```latex
nine hostile audits by five auditors, each of one part of the two texts,
```
```latex
five of them from the statements alone (level~1; the statements had the definitions of the first version, the differences are listed in \texttt{AUDIT.md}, and one of these readers used also his own reconstruction of~(e)).
```

**19. OPTIONAL. Pointer for sets.** Place: "What is open", item "Complex measures". (4) is on solutions without atoms.

Printed:
```latex
and for a given set the answer is in~(4).
```
New:
```latex
and for a given set the answer is in~(4) and, for solutions with atoms, in~(I)(d).
```

**20. OPTIONAL. What an item is.** Place: page 1, "Our progress". The end, its place and the rotation are not named.

Printed:
```latex
an item consists of a planar flat surface with a half-turn, a sign of finite variation on it, and a conformal embedding into the sphere.
```
New:
```latex
an item consists of a planar flat surface with a half-turn and with at most one end, a sign of finite variation on it, and a conformal embedding into the sphere that sends the end to~$\infty$; it describes $e^{i\theta}\nu$, where all $\theta$ outside of a countable set are allowed.
```

**21. OPTIONAL. Two additions in (f).** (i) "All branches occur" is right for the measures in (b), but not for solutions with atoms ([C2], 4.1, example (i)). (ii) The map $f$ may take the value $\infty$ ([C1], Theorem 4(b)).

Printed:
```latex
all branches of finite variation occur.
```
```latex
every other embedding of the surface is $f\circ Z$ with a map $f$ that is conformal and injective
```
New:
```latex
all branches of finite variation occur. (With atoms this is a statement on the measures in~(b): a change of the branch can destroy the limit in~(d).)
```
```latex
every other embedding of the surface is $f\circ Z$ with a map $f$ into $\C\cup\{\infty\}$ that is conformal and injective
```

**22. OPTIONAL. Credits.** Place: "Novelty and credit for Theorem 2". AUDIT-9 and [B2] name two more sources for plane domains, and AUDIT-9 has a sentence on typical solutions.

Printed:
```latex
For plane domains the criterion for a unique embedding in~(f) is due to Ahlfors and Beurling \cite{AB50};
```
```latex
and no earlier theorem on surfaces of this kind, which need not contain an open set.
```
New:
```latex
For plane domains the criterion for a unique embedding in~(f) is due to Ahlfors and Beurling \cite{AB50}, see also Ahlfors and Sario, \emph{Riemann Surfaces}, Chapter~IV, and Vodopyanov and Goldstein (1977);
```
```latex
no earlier theorem on surfaces of this kind, which need not contain an open set, and no earlier statement on typical solutions.
```

## 2. The points that were asked

* *Factors $1/4\pi$ and $i$ in (a).* Right, with jumps of $\varepsilon$ counted as $\pm2$ (finding 3).
* *Signs and masses at the end points.* As in Theorem 5(a): atoms at $x_j\ne\infty$ with masses $m_j$; $\nu(\C)=-m_j$ if $x_j=\infty$, otherwise $0$. The sign of $m_j$ itself needs the branch (finding 4).
* *"For some $\theta$, and then for all $\theta$ outside of a countable set."* The same words as in the Corollary and in the last sentence of Theorem 5; right in (b), (c), (d). The restriction is lost in the last subsection (finding 9).
* *The class in (c) and (d).* Right: (c) all finite complex $\nu\ne0$ without atoms, of any total mass; (d) all finite complex $\nu\ne0$.
* *Balance point in (d).* Right after finding 5.
* *(f), branches and embeddings.* Agrees with Theorem 4(a), (b), (c), Theorem 5(d) and Theorem B2, including "for a common $\theta$", "connected" and "where $\mathcal C\nu\not\equiv0$". See finding 21.
* *"Typical".* The spaces are right (finding 13).
* *Short form of (S), (P), (N).* Fair for (S) and (P), as the sheet names the place of the exact definitions; for (N) finding 4 is needed. What is lost:
  * (S): the order of the quantifiers (for $x$, $l$ and an error $\omega$ there is $r_0$; for every $r<r_0$ there are sets of good $t$ and good $s$, which may depend on $r$); that "measure $o(r)$" means sets of times, also on every single good line, and not sets of pairs $(s,t)$; that the length of the "short intervals" depends on $x$ and $l$ but not on $r$; the restriction in the flux condition (finding 15).
  * (P): almost every length; finitely many crossings, each an inner point of one piece of $\varphi$ and one of $\psi$ (finding 15).
  * (N): ends lie in $\{\varepsilon=1\}$ and are defined by half-orbits of $\varphi$ of positive flux and by loops, so $\operatorname{Re}m_j\ne0$; the formula for $m_j$ and its sign; ends are pairwise disjoint; the bounds for the loops are summable over the ends and the same for all exhausting sets; the condition is written with the end points of an embedding, and [C2], 5.1, shows for connected $M$ that it does not depend on the embedding.
  * Branch and embedding: nothing of weight is lost.
* *What is not decided.* Not complete in the paragraph after (f) (finding 8); the item "Complex measures" at the end of the sheet is nearly complete (findings 11, 19).
* *Statements about the checks.* For target -8 they agree with AUDIT-8: nine audits, a second round by the same auditors, six reconstructions, five at level 1, the parts at level 2, the second proof of uniqueness, special cases with the audit only, last corrections with one more reader. For target -9 they do not agree for typical solutions (finding 1).
* *Older text.* I searched it for sentences on what is open or not known. No sentence is left that calls the complex case open, or that says that something is not known which Theorem 2 answers. One wrong pointer: finding 12.

## 3. Not checked

Proofs; the older parts of the sheet beyond the search just named; the bibliography. The new texts above were compared with the sources, but not compiled.

## 4. Verdict

**OK AFTER FIXES.** 2 ERROR (1, 2), 12 INEXACT (3 to 14), 8 OPTIONAL (15 to 22).
