Curated by Paata Ivanisvili

# Revisions — paper/congruent-convex-pieces

## Version 1 (22 December 2026): answers to the two paper audits of draft 1

Draft 1: `main.tex` md5 3594244884de32b9406f15f6fdda5c44, `main.pdf` md5 559de7ae6ece66d4a462f7a4e65704f7, 26 pages, 23 references. Audit 1: `AUDIT_paper_1.md` (0 fatal, 1 major, 6 minor); audit 2: `AUDIT_paper_2.md` (0 fatal, 0 major, 2 minor); both ACCEPT WITH FIXES. Both auditors found all statements correct and all proofs complete.

Version 1: `main.tex` md5 0d33d6f98fb3823c10b1bc9fc89163ea, `main.pdf` md5 3e8fb1442ff3e969ce20100e1961de12, 26 pages, 25 references.

**No theorem, no proof and no number of a statement, equation or section changed.** All changes are credits, literature and wording.

| Item | Place | Change |
|---|---|---|
| 1-M1 (major, credit) | abstract, Sections 1.3, 1.4, 3.2 | The main tool, the sum of χ(direction)·length over the boundaries, is a function of Laczkovich (2012), Section 4, formula (14). New paragraph "The additive function" in Section 1.3, which also names the theorem of Harries, and short references in the three other places. At the merge "Sections 3–10" was made precise: "Sections 3 and 7–10", because Sections 4–6 do not use the function. |
| 1-1 | abstract, Section 1.3 | Z. He settled the complete case n = 5, not only quadrilaterals. |
| 1-2 | Section 1.3 | Known dissections: the conjecture of M. Reid and its proof on the sheet N230, so that nj² occurs for every n and all large j, also for n = p and n = 2p; Laczkovich (2020) on elliptic curves; "with automated assistance" for the result reported for T. Chow. |
| 1-3 | Section 1.3 | The smallest number of convex pentagons in a triangle is already studied in Mahlo's dissertation (1908). The audit said "according to a review"; the review is now cited exactly (Jahrbuch über die Fortschritte der Mathematik, JFM 39.0551.01). |
| 1-4 and 2-m1 (same point) | Section 1.3, "Other polygons" | Rao, Ren and Wang, Theorem 1.1: no congruent convex k-gons with k ≥ 6 in a rectangle; k = 5 announced. Text and place of audit 1. |
| 1-5 | Section 1.3 | "The following is new as far as we can tell" |
| 1-6 | Section 5, after (5.1) | The remark holds for every k; it is also used in Sections 6 and 9. |
| 2-m2 | bibliography, [CPI] | Where the companion paper can be found. |
| merge | Section 1.2 | "We do not know whether the other angles in (b) occur" → "We do not decide whether …". Reason: the second blind reconstruction of part 2 (`blind_reconstruction_B2.md`, 3.3 (e)) shows that {30,45,120,165} never occurs; see below. |
| merge | Section 1.3, "Other polygons" | One sentence: the general case of the conjecture for squares, also for rectangles, is a theorem on the sheet N230 (target `odd-congruent-rectangle`: hostile audit VALID, blind reconstruction VALID). Without it the paragraph would present a settled question as open. |
| merge | bibliography | `\enlargethispage`, so that the last entry does not stand alone on page 27. Layout only. |

New entries in the bibliography: [N230], [Lac3]. The two sentences marked "merge" were not read by audit 1.

### Read at the source during the merge

Laczkovich 2012 (archived copy of the publisher's page): Theorem 3.3 is quoted exactly, and Section 4, formula (14), is what the new paragraph says, including the behaviour under rotations. Laczkovich 2020 (abstract). Z. He's manuscript (Theorem 1, and the use of Beeson–Roşu, Theorem 3). The review of Mahlo's dissertation. For audit 2 the text of Laczkovich 2012 had not been accessible; this reservation is settled.

### Optional proposal that was not used

Both audits (`code_audit1/optional.diff`, `code_audit2/optional.diff`) propose a remark in Section 8.2: for every n ≡ 2 (mod 4) the angles (60,θ,120,180−θ), θ ∉ {30,60,80,90,100,120,150}, and triangles with irrational angles do not occur. It is correct and has both checks of the target (Statement 6(b)). It is left out only because the order for the merge does not name it.

### Not in the paper

`blind_reconstruction_B2.md`, 3.3 (e): the angles {30,45,120,165} do not occur for any n. With this the list in Theorem 1(b) would have three sets instead of four, and in Section 10.3 the two orders of these angles would not be needed. The proof (half a page, elementary) was read line by line during the merge and is correct. It is a new result and was not part of the order; so it stays out of this version.

## 29 December 2026, 15:19 PT: every multiple of 3 is possible with pieces that are not convex (others); two references

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 3 (N230).

1. Section 1.3, pieces that are not convex (line 109 of the text before)
   Old:
```tex
$n=5$ is possible with disconnected pieces \cite{Pat}, and $n=7$ is open.
```
   New:
```tex
$n=5$ is possible with disconnected pieces \cite{Pat}, and so is every multiple of $3$ by unrefereed texts of December 2026 \cite{Lib,DTQ} (note added on 29~December 2026); $n=7$ is open.
```

2. new references (line 1034 of the text before)
   Inserted before
```tex
\end{thebibliography}
```
   the text
```tex
\bibitem{Lib} yingqi-z20 (name of the account), \emph{Dividing an equilateral triangle into $3q$ congruent parts, and all multiples of $3$} and \emph{An equilateral triangle can be divided into $3$ times any positive integer of congruent parts} (in Chinese; titles translated), unrefereed manuscripts, 27~December 2026, \url{https://github.com/yingqi-z20/congruent-polygon-dissections}, commit 3aafb5bd.

\bibitem{DTQ} dtq1997 (name of the account), \emph{Congruent dissections of polygons}, 27~December 2026, \url{https://github.com/dtq1997/polygon-dissection}, commit f634e4a2; the proof was checked by a proof assistant according to the author.
```

md5 before: `main.tex` 0d33d6f98fb3823c10b1bc9fc89163ea; after: `main.tex` e40304a8bb2955dd9e5a711d62b2ba86, `main.pdf` f053d1b9e83817106387dc3250670211, 27 pages. Every old string occurred exactly once.
