Curated by Paata Ivanisvili

# N054, new part of the sheet (page 1, Theorem 3): report of an independent reader

Read: `sheet/problem_neutral.tex` (version of 02:22 UTC, 31 December 2026) and the sources named in the task. The proofs were not checked. All quotes were compared with the tex file by a program.

**Verdict: OK AFTER FIXES.** No ERROR. 11 INEXACT (1 to 11), 11 OPTIONAL (12 to 22). All fixes are changes of single sentences; no statement of Theorem 3 is lost.

**State of the sheet of 02:30 UTC** (md5 6620ee77c5435765d6f545a866c98519; its changed sentences were read, too). Earlier states of this report have been used: the INEXACT findings 1 to 10 and the OPTIONAL ones 12 to 20 are carried out there, and the new sentences are right (18 in other words, also right). *Still open: 11 (INEXACT), 21 and 22 (OPTIONAL).* The findings below are written for the version of 02:22.

## INEXACT

**1. Theorem 3(b), "bounded J" (literally false).**
Quote: `The same is true if only combs with bounded $J$ are considered, that is, measures with compact support.`
A comb with atoms never has a bounded J, because J = -oo on the sets A_j x A_j, which have positive measure. So "combs with bounded J" have no atoms, every embedding of them is balanced, and the sentence is false for them. Meant is Theorem 1(e): J bounded from above.
Replace by: `The same is true if only combs are considered for which $J$ is bounded from above, that is, measures with compact support.`

**2. Page 1, (ii), and first lines of Theorem 3: (T*) is missing.**
Quote (page 1): `So a surface with a sign, or a folded comb, belongs to a solution if and only if it has a balanced embedding.`
Quote (Theorem 3): `By Theorem~2(d) and Theorem~1(b) a surface with a branch, or a folded comb, belongs to a solution if and only if it has an embedding that satisfies one equation at every atom.`
False for combs without (T*). The sheet has the example itself ("What cannot be left out"): tau(v) = -v, H = k|v|, J = k max(|v|,|w|); the rules hold, there is an embedding, there are no atoms, and the measure is no solution.
Replace by: `So a surface with a sign, or a folded comb with~(T$^*$), belongs to a solution if and only if it has a balanced embedding.` and `By Theorem~2(d) and Theorem~1(b) a surface with a branch, or a folded comb with~(T$^*$), belongs to a solution if and only if it has an embedding that satisfies one equation at every atom.`

**3. "What is open", first item: one end (contradicts page 1 and Theorem 3).**
Quotes: `A connected surface with exactly one end, near which the branch has no jumps, always has an embedding that satisfies the equation at this end; so the question begins with two ends.` and `this concerns also a single end, if the jumps of the branch accumulate there.`
Page 1 (v), Theorem 3 ("Cases with a known answer") and "What is not decided" say: every connected surface with exactly one end has a balanced embedding, send the end to oo. The condition on the jumps is needed only for an end point different from oo (n054_C4_audit_hostile.md, Fix 4(c); carried out in the other places, not here).
Replace the first one by: `A connected surface with a branch and with exactly one end always has a balanced embedding: send the end to~$\infty$; if the branch has no jumps near the end, there is also one whose end point is not~$\infty$. So the question begins with two ends.` and the second one by: `this concerns also a single end whose end point is not~$\infty$, if the jumps of the branch accumulate there.`

**4. Page 1, (v) against (iii): isolated atoms.**
Quote (v): `for finitely many atoms with a density, for atoms that are isolated in the support, and for special surfaces a criterion is not excluded.`
But (iii) excludes it `not even for bounded sequences of isolated points on the real line`, and the atoms there are all isolated in the support. The limit is true only for surfaces and combs; Section 3 says it correctly ("in~(a) and~(b) also for atoms that are isolated points of the support").
Replace by: `for finitely many atoms with a density, for surfaces and combs whose atoms are all isolated in the support, and for special surfaces a criterion is not excluded.`

**5. "What is excluded, and what is not", last item: a limit is missing (real measures in (a)).**
Quote: `\item \emph{Not treated} are positive point charges without a density, and in~(c) the surfaces of the measures: (c) is on the positions.`
The measures nu_T in (a) are neither positive nor real. So for the surfaces of Theorem 2 that belong to real measures, positive ones included, nothing is proved; (b) is on combs, where oo is fixed. Named in constructor_C1_v2.md, Section 10 ("Not claimed"), constructor_C2.md, 9.3 (4), n054_NB_audit_hostile_2.md, Section 5 ("The same is true for real measures"), and AUDIT.md of the folder -10; the sheet has it nowhere.
Replace by: `\item \emph{Not treated} are positive point charges without a density; in~(a) the surfaces of real measures, positive ones included (the measures $\nu_T$ are not real, and (b) is on the combs); and in~(c) the surfaces of the measures: (c) is on the positions.`

**6. "Definitions", balanced: surfaces that are not connected.**
Quote: `An embedding of a surface with a branch is \emph{balanced} if the measure that it gives is a solution, that is, if the equation in Theorem~2(d) holds at every end point $x_j\ne\infty$.`
That every other embedding of the surface gives a measure is known only for connected surfaces (condition (N_e); constructor_2.md, 5.1). In (a) all surfaces are connected, but the remark after (c) is on all nu in U. Three audit reports asked for this correction (n054_NB_audit_hostile.md, Fix 1; n054_NB_audit_hostile_2.md, F2; n054_C4_audit_hostile.md, Fix 2); the corrected sources have it, the sheet does not.
Replace by: `An embedding $Z$ of a surface with a branch is \emph{balanced} if there is a solution~$\nu$ with the two equations in Theorem~2(a). For connected surfaces, where every embedding gives a measure, this means that this measure is a solution, that is, that the equation in Theorem~2(d) holds at every end point $x_j\ne\infty$.`

**7. "Definitions", trees: the space of all trees has no topology.**
Quotes: `The trees with an infinite path are not a Borel set in the space of all trees` and, in (a), `from the space of all trees into $\mathcal U$, continuous for the distance`.
"Borel set" and "continuous" need it; the sources have it (closed subset of {0,1}^(N^{<oo})).
Insert before `The trees with an infinite path`: `The space of all trees has the topology of pointwise convergence: $T_n\to T$ if every finite sequence in~$T$ belongs to $T_n$ for all large~$n$, and every finite sequence not in~$T$ does not belong to $T_n$ for all large~$n$; it is compact and metrizable.`

**8. The remark after (c): in which topology?**
Quote: `The set in~(a) is a complete analytic set, too: the measures $\nu\in\mathcal U$ for which the surface of $e^{i\theta}\nu$ with its branch has a balanced embedding for almost every~$\theta$.`
The space (i) has two topologies on the sheet. With the distance it is not separable, and "complete analytic" has no usual meaning there; Theorem C3 is stated and proved with the weak-* topology (constructor_C1_addendum_v2.md, Section 1).
Replace by: `In the space~(i) with the weak-$*$ topology the set that belongs to~(a) is a complete analytic set, too: the measures $\nu\in\mathcal U$ for which the surface of $e^{i\theta}\nu$ with its branch has a balanced embedding for almost every~$\theta$.`

**9. "Idea of the proof", (a): the two copies are missing.**
Quote: `at the root the left side is~$1$. So the number~$1$ has to be passed on for ever, and this is possible if and only if the tree has an infinite path.`
As written the "only if" is not true: an embedding may send the atom of the root to oo, and no equation is asked there. For the tree that consists of the root only this would give a balanced embedding, although there is no infinite path. Therefore nu_T consists of two copies of the configuration (constructor_C1_v2.md, Section 10, Remark (1); n054_NB_audit_hostile_2.md, Section 4, first item).
Replace by: `at the root the left side is~$1$. (The measure contains this configuration twice, because an embedding may send an atom of one copy to~$\infty$, where no equation is asked.) So in one of the copies the number~$1$ has to be passed on for ever, and this is possible if and only if the tree has an infinite path.`

**10. Page 1, "Our progress": the box is not made of Theorems 1, 2, 3 only.**
Quote: `The answer is in the box; it is made of Theorems~1, 2 and~3.`
Point (iv) of the box is (4) and (I)(d), as the box says itself; so the next sentence, on the checks of the three theorems, does not cover it.
Replace by: `The answer is in the box; it is made of Theorems~1, 2 and~3 and, for~(iv), of (4) and~(I)(d) in Section~\ref{sec:progress}.`

**11. Page 1, (v), last sentence: the embedding cannot be chosen.**
Quote: `The list in~(i) is a parametrization, not a test: the embeddings are not described if there are several, and it is not decided which surfaces have a sign of finite variation, nor which surfaces with several components have an embedding.`
The next paragraph explains a list as "objects that one can choose". The last subsection says of both theorems that they are not lists by free data in the strict sense, because one cannot choose the embedding, and "What is not decided" says that the embedding contains the measure. Page 1 names a limit only for the case of several embeddings.
Replace by: `The list in~(i) is a parametrization, not a test. One cannot choose the embedding, which contains the measure; if there are several, they are not described. It is not decided which surfaces have a sign of finite variation, or, with several components, an embedding.`
(Tested on a private copy of the version of 02:30: no error, and the box still ends on page 1.)

## OPTIONAL

**12 (recommended). Audit records, Theorem 3(b): who read the corrected text.** The record for (a), (c) says that the corrected texts were compared with the reports (by a second reader); for (b) it says nothing. AUDIT.md of the folder -11: 17 changes of single sentences, mostly texts of the auditors, compared and read by the editor.
After `in the other one a part is only sketched` add: `; the corrections after the audits, 17 single sentences, mostly texts of the auditors, were read by the editor of the folder only`

**13 (recommended). Page 1, (iii): positive point charges.** Named in Theorem 3 and in "What is open", but not on page 1; positive measures are the class of the source, and (iii) has only the words "real or complex".
Quote: `\emph{Point charges only, real or complex:} no Borel condition`
Replace by: `\emph{Point charges only, real or complex} (for positive ones this is not decided)\emph{:} no Borel condition`

**14. Page 1, (iii), last sentence: "infinite tree".** Quote: `the question contains the question whether an arbitrary infinite tree has an infinite path.` An infinite tree with finitely many children at every node always has an infinite path (Koenig).
Replace by: `the question contains the question whether an arbitrary tree, in which a node may have infinitely many children, has an infinite path.`

**15. Page 1, (iv): the reference (4).** Quote: `[(4), (I)(d)]`. Item (4) of the list on page 2 is "What is not known"; meant is (4) of the earlier results.
Replace by: `[(4) of the earlier results in Section~\ref{sec:progress}; (I)(d)]`

**16. Page 1, (i): "sign" is called "branch" in Theorems 2 and 3.** Quote: `a sign of finite variation on it,`
Replace by: `a sign of finite variation on it (called a \emph{branch} in Section~\ref{sec:progress}),`

**17. "The spaces", (iii): tau on the atoms.** Quote: `(iii)~The combs $(H,\tau,J)$ of mass~$1$ with convergence in measure.` In Theorem 1 tau is defined only off A; the source puts tau(v) = v on A.
Replace by: `(iii)~The combs $(H,\tau,J)$ of mass~$1$, with $\tau(v)=v$ for $v\in A$, with convergence in measure.`

**18. "Idea of the proof", (a): the number y_v.** Quote: `and at each hole such a function has one number $y_v\in[0,2]$ that can be chosen.` For an arbitrary embedding y_v is a bounded complex number, and the function has more freedom at a hole; only y_v matters in the equations, up to small errors.
Replace by: `and at each hole only one number $y_v$ of such a function matters, up to small errors; every value in $[0,2]$ occurs.`

**19. "What is open", first item: the open cases (goes with 5).** Quote: `finitely many atoms together with a density, and atoms that are isolated points of the support. A connected surface`
Replace by: `finitely many atoms together with a density, atoms that are isolated points of the support, and the surfaces of real measures and of measures that consist only of atoms. A connected surface` (then finding 3).

**20. Older sentences with the slip of finding 1.** `So for every comb with (T$^*$) and bounded $J$` ("Not free: the embedding") and `If $J$ is bounded and $P=Q$ in~(f)` (item on combs with atoms).
Replace by: `So for every comb with (T$^*$) and with $J$ bounded from above` and `If $J$ is bounded from above and $P=Q$ in~(f)`

**21. "Cases with a known answer": P = Q.** The item on combs with atoms after Theorem 1 has a further known case. After `and the balance is one complex equation for every atom.` (Theorem 3) add: `If $J$ is bounded from above and $P=Q$ in Theorem~1(f), the comb has a balanced embedding if and only if $P$ is balanced.`

**22. "Definitions", trees (new sentence of the version of 02:30, wording from an earlier state of this report).** Quote: `$T_n\to T$ if every finite sequence that belongs to~$T$ belongs to $T_n$ for all large~$n$, and every other one does not belong to $T_n$ for all large~$n$;` The words "does not belong to $T_n$ for all large $n$" can be read in two ways.
Replace by: `$T_n\to T$ if for every finite sequence $s$ and all large~$n$ we have $s\in T_n$ if and only if $s\in T$;`

## Answers to the questions

* *Stronger than the source?* Theorem 3(a) and (c), the first sentence of (b), "What is excluded" and the sentences in "What is answered" and "What is open" that name Theorem 3 agree with the sources, except for findings 1 and 8. The restriction to connected surfaces in (a) is right (all surfaces of the nu_T are connected; constructor_C1_v2.md, 9.2 (4)).
* *Missing limits:* 5, 11, 13 (and 12 for the checks). All other limits of the sources and auditors are on the sheet: infinitely many atoms, atoms that are limits of atoms, finitely many or isolated atoms, criteria that are not Borel, other lists, a given measure can be tested, positions and not surfaces in (c), positive point charges.
* *Definitions:* Borel condition, the four spaces and trees agree with the sources after 7 and 17; balanced after 6.
* *Page 1:* the complete answer is there, and it agrees with Theorems 1, 2, 3 after 2, 4, 10, 11.
* *Contradictions:* 3 and 4; the idea of the proof, 9.
* *Checks:* true as written. Compared with the verdict tables: (a) two hostile audits, reconstruction at level 1 with another construction; (c) one hostile audit, reconstruction at level 1; (b) two hostile audits of one half each, the ten claims S1 to S10 proved at level 2 by two readers, own constructions partly only indicated or sketched; the set is analytic: hostile audit only. The papers on Theorem 2: four audit reports, fatal 0, major 0. Omission: 12.
* *Novelty paragraph:* agrees with the reports; the method with trees does occur in (E)(a).

**Verdict: OK AFTER FIXES.**
