Curated by Paata Ivanisvili

# Revisions: paper/boltzmann-shock-profiles

## 29 December 2026, 15:10 PT: note on two later independent proofs, two references

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 12 (N183).

1. Section 1.3, what is new (line 173 of the text before)
   Old:
```tex
As far as we know, Theorems~\ref{thm:main}--\ref{thm:every} are new.
```
   New:
```tex
As far as we know, Theorems~\ref{thm:main}--\ref{thm:every} were new when they were recorded on 22~December 2026. (Note added on 29~December 2026: for hard spheres there are two later independent proofs that a profile exists at every Mach number. Jin \cite{Jin26}, public since 24~December, also uses finite systems and an index argument. Wynter \cite{Wyn26}, public since 28~December, continues the weak shocks by Fredholm theory and gives a formal proof; he also has, for Mach numbers close to $1$, uniqueness up to translation among all profiles that converge to $M_\pm$ in a weighted supremum norm. Both texts are not refereed, and we have not checked them.)
```

2. Section 1.5, open questions (line 193 of the text before)
   Old:
```tex
We do not know whether the profile is unique up to translations,
```
   New:
```tex
We do not know whether the profile is unique up to translations (for Mach numbers close to $1$ see \cite{Wyn26} and the note in Section~\ref{ss:known}),
```

3. new reference (line 1641 of the text before)
   Inserted before
```tex
\bibitem{KP}
```
   the text
```tex
\bibitem{Jin26}
K.~Jin, \emph{Hard-sphere Boltzmann shock profiles at arbitrary Mach number}, unrefereed preprint, Hexagon 2612.07595v1, 25~December 2026.
```

4. new reference (line 1710 of the text before)
   Inserted before
```tex
\end{thebibliography}
```
   the text
```tex
\bibitem{Wyn26}
D.~Wynter, \emph{Large-amplitude shock profiles for the hard-sphere Boltzmann equation}, formal proof with a description, unrefereed, version~0.1.0, 29~December 2026, DOI 10.5281/zenodo.25736362.
```

md5 before: `main.tex` 35ac5ed83a4d203fe4a6a0a50ecfb7c5; after: `main.tex` e8a5c0d160b06400d17c607d82567d73, `main.pdf` 7326f4bb24b5e2f8c53eda478889c653, 39 pages. Every old string occurred exactly once.

## Final version (22 December 2026, 10:16 PT)

Basis: draft 3, `main.tex` md5 03a007e536143b4d3738753cb9642b74 (39 pages). Reason: the two paper audits of draft 3, both ACCEPT WITH FIXES, 0 fatal, 0 major, 3 minor. No theorem and no proof is changed; the numbers of all theorems, lemmas, propositions and formulas are those of draft 3. The bibliography has two new entries, [24] and [25]; the old [24]–[57] are now [26]–[59].

Answers to `AUDIT_paper_1_v3.md`:

| Point | Answer |
|---|---|
| m1, sentence after Theorem 5 on the number of proofs and readers | done: deleted. The status is in `STATUS.md` |
| m2, sentence before Theorem 5 | done, in the words of the audit |
| m3, Theorem 5(a), "with constants of the same kind" | done, in the words of the audit |
| optional 1 (Theorem 5 without rho in L^2_loc) | not in the paper: optional, not part of the order for the merge. Checked line by line and correct; ready to apply (`STATUS.md`, "Not in the paper") |
| optional 2 (weaker hypothesis on the energy) | the same |
| optional 3 (Proposition 10.9: lower bound, total entropy production) | the same |

Answers to `AUDIT_paper_2_v3.md`:

| Point | Answer |
|---|---|
| m1 | the same point as m1 of audit 1 |
| m2, Section 1.3, weak profiles for BGK models | done. In addition to the paper of 2010 on isentropic gas dynamics the survey of 2009 by the same authors is cited, because its Section 4 treats the BGK model of gas dynamics |
| m3, (A.13), "one checks that" | done: the proof of the audit is printed after (A.13) |
| optional (A) | the same statement as optional 1 of audit 1; same answer |
| optional (B) (no hypothesis on the entropy production) | not in the paper: optional, not part of the order for the merge. Its proof has now a second reader, VALID (`STATUS.md`) |

Both audits confirm that the fixes of the two audits of draft 1 are in the text. The last part of `AUDIT_paper_2_v3.md`, "Corrections", concerns that report, not the paper.

## Draft 3 (22 December 2026, 09:11 PT)

Basis: draft 2, `main.tex` md5 88fb1e90853cec47e1b54d451094ccc9 (33 pages; in git). Reason: the results of N183 are recorded; order of the coordinator of 08:56 PT: status sentences as verified, part (2) of the sheet with the marking of the sheet. The numbers of Sections 1–12, of Theorems 1–4 and of all lemmas, propositions and formulas of draft 2 are unchanged. The proofs in Sections 2–9, 11 and 12 are unchanged.

New:
1. **Theorem 5** (Section 1.2, page 3), the statement on every profile, as Theorem 2 of the sheet N183, with one sentence before it and three after it; the last one is the marking of the sheet: "(Theorem 5 has one proof, which was checked line by line by a second reader.)". The sentence of the sheet "We do not know whether rho in L^2_loc holds for all these solutions" is not taken over; reason in `STATUS.md`.
2. **Appendix A** (pages 32–37), the proof of Theorem 5: A.1 setting, A.2 the moment of order 5/2, A.3 the energy flux of the fast particles (Lemma A.1), A.4 all moments and the Gaussian bound, A.5 the density.
3. **Section 1.4**, new last paragraph "Every profile" (page 5).
4. **Theorem 3 and Section 10.6** (page 26): f is positive everywhere. In Theorem 3 "and positive everywhere" is added; in 10.6 the paragraph "Positivity".

Changed sentences:
5. After Theorem 3. Old: "But the estimate of Theorem 3 holds, …"; new: "But Theorem 3 holds, …", and at the end "; see also Theorem 5".
6. Remark 10.8(i). Old: "So the estimate of Theorem 3 holds for every solution with these properties"; new: "So Theorem 3 holds for every solution with these properties".
7. Section 1.3, last paragraph: "Theorems 1–4 are new" is now "Theorems 1–5 are new". Section 1.4, first sentence: Appendix A is named.
8. Section 1.5. "Theorems 2 and 3 are proved for hard spheres only" is now "Theorems 2, 3 and 5 …". New: "For the kernels (1.9) other than hard spheres we do not prove a bound of the density that is uniform in x, convergence in L^1(R^3) for every x → ±∞, Gaussian tails, smoothness or a rate of convergence." The list of kernels that are not treated begins with "Kernels that are not of the product form (1.9)".
9. Section 12.4. Old: "The product form of the kernel is not essential."; new: "We expect that the product form of the kernel is not essential, but we do not prove this." (There is only a remark in one audit on this point.)

Not changed: abstract, title, bibliography. Theorem 5 is not mentioned in the abstract because of its status.

Checks by the writer: every step of Appendix A was derived again; numerical tests of (A.10), (A.12)–(A.14), of the recursion in A.4 and of the ranges of u_±, T_± showed no violation (evidence only).

## Draft 2 (22 December 2026, 07:26 PT)

Basis: draft 1, `main.tex` md5 eaa968fa52acedb366a12fa7c5580f9f (26 pages; it is the committed version in git). Reasons: `AUDIT_paper_1.md` (ACCEPT WITH FIXES: 0 fatal, 1 major, 7 minor), `AUDIT_paper_2.md` (ACCEPT WITH FIXES: 12 minor), part A5 of the target (`constructor_A5.md`, hostile audit VALID, blind reconstruction VALID).

Numbers have moved. The new Section 10 contains the proof of the new Theorem 3. So:

| Draft 1 | Draft 2 |
|---|---|
| Theorem 3 (other kernels), Section 10, Lemmas 10.1–10.5, Proposition 10.4 | Theorem 4, Section 11, Lemmas 11.1–11.5, Proposition 11.4 |
| Section 11 (remarks), Proposition 11.1 | Section 12, Proposition 12.1 |

No proof of draft 1 was replaced. Theorems 1 and 2 and Theorem 4 (old 3) have the same content as before.

### A. Audit 1, the major point (credits)

1. Section 1.3, profiles of every amplitude: Vasseur 2001 (a kinetic scheme of isentropic gas dynamics), Kaźmierczak–Piechór 2000/2002 (index argument, four velocities) and the sentence of Golse 2005, Section 12, are added. The quotation was compared with the text of the chapter.
2. Section 1.3, large data in the slab: the variable y with dy = rho dx is credited to Krook 1955 (draft 1 cited a different paper of Krook) and Cercignani 1998; compactness from the entropy production to Arkeryd–Nouri 1995; their half-space problem (2000) is named.
3. Section 7, after (7.2): Erbar 2024, DiPerna–Lions 1991, Arkeryd 2004, Mischler–Wennberg 1999.

### B. Audit 1, minor points

4. (1) Section 1.3: the sentence on Duan–Li–Zhang says that they treat mixtures and that the method works for one gas. [ABN] has appeared.
5. (2) Section 9.4, Step 2: one sentence on the passage from z(v') to the lattice point, uniform in q and b (also audit 2, m3).
6. (3) Section 5.3: Povzner 1962.
7. (4) Section 12.3: the threshold is T_+ = 2T_-; the Mach number in Holway's paper was corrected by Weiss.
8. (5) Section 12.1: "We do not give the details, and nothing in this paper depends on this second proof."
9. (6) Section 7.3, Step 5: the bound of the entropy production is H_infinity.
10. (7) Section 12.3, Step 2: Pulvirenti–Wennberg 1997.

### C. Audit 2

11. m1, Section 8.2: "the number and the types of these intervals are constant".
12. m2, Section 8.4: the Dirac case is excluded in words.
13. m3: see item 5.
14. m4, Section 11.4: lambda is at most delta_1/(8 b_1^{1/2}) for large rho.
15. m5, Section 12.1: "a second proof of the existence of the profile, with the properties (a), (c), (d) of Theorem 1 and with (b) for s = 2".
16. m6, abstract, Section 1.2, Section 1.5: "Grad's angular cut-off and a bounded angular factor"; unbounded b is not treated.
17. m7, Theorem 1(d) and Section 8.3: the continuous representative of f(.,v).
18. m8, Section 1.1: Problem 4.3 (D. Wynter) of the list of the American Institute of Mathematics.
19. m9: reference [ABN] with doi.
20. m10, Section 1.3: Palczewski–Schneider–Bobylev 1997 and Mischler 1997 on discrete velocity approximations.
21. m11, Lemma 3.2: the hypothesis z(v)+z(v_*) in hZ x hZ.
22. m12, Lemma 9.1 and Section 9.4: the errors are nh and nh rho instead of h and h rho.

### D. New: Theorem 3 and Section 10 (part A5)

23. Theorem 3: the hard-sphere profile is in C^infinity, and it converges to M_- and M_+ exponentially with all derivatives and with a Gaussian weight. Abstract, Section 1.4 (one paragraph) and Section 12.3 (half a sentence) are adapted. The text is that of `targets/boltzmann-shock-profiles/paper_draft2_A5.diff` with these changes:
    - F1 of `audit_hostile_A5.md`: the derivatives of the gain term in x only (Proposition 10.7, (1)).
    - F2: Remark 10.8(ii), polynomial weights, with the changed step of Proposition 10.5.
    - W2: Remark 10.8(i) and one sentence after Theorem 3: the estimate holds for every solution with the listed properties.
    - W3: the sentence "for weak shocks such statements are known" is replaced by what Métivier–Zumbrun, Theorem 1.1, contains (all derivatives in x, nearly Maxwellian weight). The theorem was read in arXiv:0907.1525.
    - W4: Section 1.5.
    - Written out: the L^1 bound of the gain term in (10.2); the value of delta_M; why the boundary terms vanish in Step 2 of Proposition 10.2; why the kernel is small for bounded v_* in Step 1; the L^p norms in Section 10.4; Lemma 10.6 for functions of arbitrary sign.
    - The solution operator is called U instead of T, because T is a set of lattice points in Section 5.

### E. Other changes of the writer

24. Section 7.3, Step 3: the density f(x,v) can be chosen measurable in (x,v).
25. Section 8, first paragraph: what "dense" means for the test functions (supports in one compact set).
26. Section 9.4: c_0 is at most 1 from the beginning, so C_1 does not depend on the choice of c_0.
27. Section 1.4: first sentence, where each theorem is proved.
28. Section 1.5 is now "What is proved and what remains open". New open points: a temperature above T_+ inside the layer (asked in the list of the American Institute of Mathematics); whether for weak shocks our profile is the one of Caflisch and Nicolaenko.
29. Bibliography: 21 new entries and the corrected entry [Kr], sorted by author. The data were compared with Crossref, DataCite, Math-Net, arXiv, the page of the problem list, or (Grad 1963) the reference list of Métivier–Zumbrun.

md5 of the result: see `STATUS.md`. No git command that writes was run.
