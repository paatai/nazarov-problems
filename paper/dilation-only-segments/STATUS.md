Curated by Paata Ivanisvili

# STATUS: "On deriving the sharp dilation inequality from the dimension-free one: other bodies do not help", version 1.0

Status: DRAFT, paper audit pending

- **Date:** 02:16 PT, 30 December 2026. **Pages:** 11, `amsart`, 9 references. **Problem:** N104 (Bobkov and Nazarov 2007, Section 1, p. 55).
- **md5:** `main.tex` 78b2502391b93af9e69b40a7f7e67d79 (the md5 of the PDF changes with every build).
- **Compilation:** `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes above 5 pt.
- **Sources:** `targets/dilation-self-improvement-2/constructor_S.md` (md5 9b5556031afbf7728d8e6db292ab3e6d); `blind_reconstruction_S.md` of the same target (md5 195f154be69987a23ab2ddac740da63a); `audit_hostile_S.md` (VALID WITH FIXES). The fixes are listed in `AUDIT.md` of the target.

## What is new (compared with paper/dilation-from-dimension-free)

Theorem 1.2: applications of the dimension-free inequality to other bodies and log-concave measures, in all dimensions, with cores found from the definition of A_delta, do not give the sharp inequality for a sector, unless some of them look on a ball T like measures on segments. Theorem 1.4: finitely many applications never suffice, also with several affine copies of A. Example in Section 6.2: the method fails for cores that depend on A.

## Where the proofs come from

| Part | Source |
|---|---|
| Theorem 1.2(a), case n = 1 (Section 3) | the same in both texts |
| Lemma 2.1 (test sets) | constructor, Lemma 4 and (3.1) |
| Lemma 2.2, first part (cutting the density) | blind reconstruction, Lemma 2 |
| Lemma 2.4 (needles, planes) | constructor, Lemma 3 |
| **inequality (2.4) for three intervals, Lemma 2.5, Section 4.1** | **new, integrator**; it replaces the lists of limit needles in both texts |
| **Section 4.2 (small values of delta')** | **new form, integrator**: the geometry is that of the constructor (Proposition 7, second case), but for points of T and not for needles |
| Section 5 | constructor, 6.1, 6.3, 6.4; Lemma 2.2 replaces his 6.2 |
| Remarks 2.3, 4.2(b) | blind reconstruction, Section 9 |
| Remark 5.2, products and example in Section 6 | hostile audit, Fixes 1 and 2 |

## Points that a paper auditor should attack

1. **Section 4.1, Step 2, and Section 4.2 as a whole**: these arguments were in neither of the two checked texts.
2. Lemma 2.2: the case in which J leaves I; the use of (1.2) after the cut; Remark 2.3.
3. Lemma 2.1(b): the equality discussion.
4. Lemma 2.5: the case in which the line through 0 and x_0 is not contained in V.
5. Section 4.2, Step 3: parameters of the limit segment; (4.6) if y_k is unbounded; the strict triangle inequality in (ii) and in Step 4.
6. Lemma 2.4 for dim E = 1, and Section 5.3 (the plane P_j(J_sigma) contains 0).
7. The wording on what is covered and what is not (Sections 1.5 and 6), compared with Definitions 1.1 and 1.3.
8. Bibliographic data; the reference to Section 6.2 of [DF].

A random test of (2.4) (piecewise exponential densities, 168,780 triples of intervals, no violation) is evidence only.
