Curated by Paata Ivanisvili

# Second look at the sheet N054 (problem_P.tex), places 1 to 5

30 December 2026, 15:17 to 15:22 PT. Read: problem_P.tex (sha256 92cffedf...; the file was rebuilt at 15:20 PT, sha256 8940438a..., and I read the five places again: the only change that I see there is "in general" in the box, and all findings apply to the new file), only the five places that were named, and (B), (H)(b), (M) for comparison. The texts constructor_1, _2, B1, B2, B3 are the same files as in my first report. [C1], [C2], [B2], [B3] as there. "Printed" is the exact text of the sheet.

**Result: OK AFTER FIXES. 1 ERROR, 4 INEXACT.** My findings 1 to 14 are worked in correctly (one remark to finding 1: number 5 below). The two-line proof on finitely many atoms is correct; the sentence after it is not.

## Findings

**1. ERROR. "The positions are open ... for atoms together with densities" contradicts (H)(b).** Place: "What is open", item "The positions of the atoms", last sentence.

Printed:
```latex
So for complex masses the positions are open only for infinitely many atoms and for atoms together with densities.
```
What is wrong: by (H)(b) every finite set of points, with every choice of positive masses, is the set of atoms of a solution if a small density is added ("no condition at all on finitely many atoms if a small density is allowed"); (3), "Which atoms occur?", says the same. So for finitely many atoms together with densities the positions are not open.

New:
```latex
So for complex masses the positions of finitely many atoms are known: for purely atomic solutions by this condition, and if a small density is added, every finite set of points occurs, (H)(b). They are open for infinitely many atoms.
```
The remark itself is right. The equation at $z_j$ is $\sum_{k\ne j}m_k/(z_j-z_k)=0$, that is $Am=0$; the $k$-th column is a combination of the others if and only if a vector in the kernel has $m_k\ne0$; a complex vector space is not a finite union of proper subspaces. It is also right for $n=1$ (empty combination) and $n=2$ (no solution).

**2. INEXACT. "Given exactly by" without the factor $e^{i\theta}$.** Place: page 1, "Our progress", second sentence.

Printed:
```latex
the finite measures without atoms with this property are given exactly by a planar flat surface with a half-turn and at most one end,
```
What is wrong: by Theorem 2(c) the data give $e^{i\theta}\nu$, for $\theta$ outside of a countable set. For positive and for real $\nu$ the direction $\theta=0$ is always excluded; so a positive $\nu$ itself is never given by such data, and the sentence says "exactly" and "for positive and for complex measures".

New:
```latex
the finite measures without atoms with this property are given, up to a factor $e^{i\theta}$, exactly by a planar flat surface with a half-turn and at most one end,
```

**3. INEXACT. "This gap begins with two ends" without its condition.** Place: page 1, box, paragraph on Theorem 2.

Printed:
```latex
\emph{With atoms} the equation itself is left at every atom; this gap begins with two ends. [(d)]
```
What is wrong: with one end it is true only if the sign has no jumps near the end, as the two other places say ("What is not decided"; first item of "What is open"). If the jumps accumulate at the end, the limit in (d) can fail to exist: [C2], 4.1, example (i), applied to a solution with one isolated atom and $\nu(\C)=0$, has one end, the same surface and embedding, and no limit.

New:
```latex
\emph{With atoms} the equation itself is left at every atom; for a connected surface with exactly one end, near which the sign has no jumps, it can always be satisfied, so in this sense the gap begins with two ends. [(d)]
```

**4. INEXACT. The limits in (d) are in the wrong item, and "in general" is missing.** Place: "What is open", first and second item.

(i) The second item has the title "Limits of Theorem 2 that do not concern the atoms alone", but its second entry is the existence of the limits in (d), which concerns only the atoms. It belongs to the first item, also because of one end with accumulating jumps (finding 3). (ii) The first item says that for two or more ends no condition is known, and in its last sentence that the condition is known if the embedding is unique; the item "Combs with atoms" has such a case, too.

Printed (first item, two places; second item):
```latex
For two or more ends there is no condition on the surface and the branch alone
```
```latex
and the limits in~(d) have to exist after this point has been sent to~$\infty$.
```
```latex
which surfaces have a branch of finite variation; when the limits in~(d) exist, in terms of the surface; all embeddings of a surface that has several,
```
New, in the same order:
```latex
For two or more ends there is in general no condition on the surface and the branch alone
```
```latex
and the limits in~(d) have to exist after this point has been sent to~$\infty$. When these limits exist is not known in terms of the surface and the branch; this concerns also a single end, if the jumps of the branch accumulate there.
```
```latex
which surfaces have a branch of finite variation; all embeddings of a surface that has several,
```

**5. INEXACT. Who has compared the density with (B).** Place: audit records, target -9, "Exception".

Printed:
```latex
it is contained in~(B), but so far only the editor of the folder has compared this)
```
What is wrong: audit_hostile_B3.md has checked it, too, in the table on Section 4, row 4.3: "density by (B) (the inverse of a motion of size d is a motion of size d/(1-d))", OK. I have compared it now as well: the motions of (B) and (M) are motions in the sense of Section 9 of the reconstruction, a positive elementary solution without atoms fills finitely many disjoint arcs, and if $\|\Psi_*\nu'-\nu\|<d$, then $\|\nu'-(\Psi^{-1})_*\nu\|<d$. So (10.1) holds for the topology of (M); this topology has fewer motions than the one in the reconstruction, so his open sets are open in it, and Baire's theorem for it is in (M). The rest of the "Exception" agrees with the verdict table and with 10.1 of the reconstruction, and page 1 agrees with it.

New:
```latex
it follows from~(B), because the inverse of a motion of size $d$ is a motion of size $d/(1-d)$; this was checked in the hostile audit, by the editor of the folder and by a reader of this sheet)
```

## Verdict

**OK AFTER FIXES.** 1 ERROR (1), 4 INEXACT (2 to 5). Theorem 2, (a) to (f), "What is not decided" and "Special cases" have no sentence that is false or stronger than the sources. The only contradiction between two places is in finding 1; findings 3 and 4 are places that do not fit together exactly. Not checked: the numbers of the votes in the paragraph on the label.
