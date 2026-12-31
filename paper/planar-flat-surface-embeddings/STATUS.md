Curated by Paata Ivanisvili

# STATUS: paper/planar-flat-surface-embeddings

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Embeddings of planar flat surfaces, and when the surface determines the measure". Version 1.0, 30 December 2026, 18:24 PT. Problem N054 (partial since 31 December 2026, 06:30 PT; from 22:17 PT on 30 December until then it was labelled solved, as an open-ended question, for all finite measures, `targets/cauchy-transform-zero-12/AUDIT.md`; when this paper became final, the label was "partial" because of the atoms. The theorems on the atoms, Theorems 3 and 4 of the sheet, are not proved in this paper). Target `targets/cauchy-transform-zero-9`. Second of two papers; the first one is "Complex measures with vanishing Cauchy transform and planar flat surfaces" (`paper/cauchy-planar-flat-surfaces`, cited as [I]).

| | |
|---|---|
| Pages | 33, 25 references, one figure, `amsart` |
| `main.tex` | md5 `b14299f4e5af4272b6c818579605ffd6` (version 1.0 before the dated notes of 31 December 2026: `94f0c1fc5d130a3ec63845fc047c216a`; version 0.9: `a30441a485c0dd813080bf3e1c716a7c`) |
| `main.pdf` | md5 `f5cd006f6e8b90020913223b60bfded3` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `d256aab016f20d08bb7a51927d159de3`; fatal 0, major 0, minor 7, cosmetic 8 (programs: `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `92859662f1e7518e5086afd492a6b81a`; fatal 0, major 0, minor 5, cosmetic 12 |
| Sources | `constructor_B1.md`, `constructor_B2.md`, `constructor_B3.md` in the target folder; their hostile audits and independent reconstructions: `AUDIT.md` there |

**31 December 2026, 00:07 PT: dated notes on a later result.** Places: Section 1.3 ("What is not described"), Remark 9.6, and the list of references ([III]). The paper says that it is not known which surfaces with two or more ends have a balanced embedding, except if the embedding is unique. If all ends are isolated, with the branch constant near them, this is answered in the third paper, "Point masses in Nazarov's question on vanishing Cauchy transforms: isolated atoms" (`paper/cauchy-isolated-atoms`, version 1.0, FINAL). Nothing else is changed: no statement, no proof, no number (all 161 labels compared), still 33 pages. The two paper audits were made before these notes; the paper stays FINAL. Exact texts: `REVISIONS.md`.

Both auditors derived all proofs again, first the parts that nobody else had read (Lemmas 2.8 and 3.3, the short proof in 7.4, the joint treatment of three spaces in Sections 10 and 11, Section 1.4, Figure 1). They found no gap in the chain. The merger is auditor 1. Exact texts of all changes: `REVISIONS.md`.

## Results
1. Theorem 1.1. Every connected planar flat surface with a half-turn has an embedding into the sphere.
2. Theorem 1.2. The embedding is unique up to Moebius maps if and only if Stokes' formula holds for all Dirichlet functions, if and only if every holomorphic Dirichlet function is constant. Otherwise there are uncountably many embeddings that do not differ by Moebius maps.
3. Theorem 1.3. In the sense of Baire: for typical complex measures that solve the equation off their atoms (also: without atoms; also: with total mass 0) the surface is connected and the embedding is unique up to Moebius maps. For typical positive solutions without atoms the folded comb determines the measure up to z -> az+b.

**Not claimed:** a geometric condition for uniqueness; a list of the embeddings if there are several; typical *solutions* with atoms (Remark 11.4(3)); that a comb and the surfaces of the same positive measure have the same embeddings (Remark 9.5).

## The fixes ("1 F5": audit 1, issue F5; "2, 3": audit 2, issue 3; numbers of the changes as in REVISIONS.md)
| Issue | Kind | Change | Place in version 1.0 |
|---|---|---|---|
| 1 F2; 2, 1 | minor | 12, 14, 17 | Lemma 2.6(b), Section 3.3: sigma lies on orbits of typical points. Without this Lemma 3.3 is false (examples in both reports); the paper uses it only for the plates of a typical pair |
| 1 F1 | minor | 10, 11, 13 | Lemma 2.6: the case z = iota y, needed at corners of polygons in X |
| 1 F3 | minor | 15 | Section 3.1: a Jordan polygon uses every edge at most once |
| 1 F4; 2, 4 | minor | 29 | Section 9.3: Lemma 4.4 of [I] assumes a connected surface |
| 1 F5; 2, 3 | minor | 1 | abstract: the measure is determined up to Moebius maps |
| 1 F6 | minor | 7, 28 | Section 1.4, head of Section 8: zero and pole in the sense of Lemma 8.4 |
| 1 F7; 2, 5 | minor | 33, 37, 38 | Section 10.2, proof of Proposition 12.5: Lipschitz arcs are local graphs; the sources for (T2), (T3) treat graphs |
| 2, 2; 1 C2 | minor | 21, 22 | Section 6.3: what the second test says; Hilbert and Courant only |
| 2, 6; 1 C3 | cosmetic | 9 | Section 2.1: for what the rotation is needed |
| 2, 7 to 2, 10 | cosmetic | 16, 18, 20, 26 | Sections 3.2, 3.4, end of Section 5, proof of Lemma 7.4 |
| 2, 11; 1 C1 | cosmetic | 34 | head of Section 12: a comma |
| 2, 12 to 2, 15 | cosmetic | 35, 36, 39, 40 | Section 12.1, proof of Lemma 12.2(a), Section 12.4: wording, references to the combs paper |
| 2, 16 | cosmetic | 2 | Section 1.2: earlier versions of the sheet |
| 2, 17; 1 O2 | cosmetic | 4, 5 | Section 1.4 |
| 1 C4 to C8 | cosmetic | 32, 23, 24, 25, 19, 27 | head of Section 10; Example 6.4; heading of 7.1; after Lemma 5.1; Section 7.4 |
| 2, optional 1, 2, 3, 5; 1 O3 | optional | 3, 31, 30, 6, 8 | Section 1.3, Remark 9.6, Example 9.4(2), caption of Figure 1, Section 1.4: more exact words, no new statement |

**Two texts for one place.** Taken from audit 2: 9, 22, 29, 33. From audit 1: 7, 27. Combined by the merger: 1, 14, 17 (hypothesis of audit 1, reason of audit 2), 37, 38 (definition and remark of audit 2, dependence of the constant from audit 1). The combined texts were read only by the merger.

**Not applied, all optional.** 1 O1, a stronger Lemma 8.4 (the index of Z(Lambda) between 0 and oo is n_Lambda(x_1,x_2); the order of zero and pole): the proof is complete in `AUDIT_paper_1.md`, but only its author has read it. 2, optional 4 and 10: settled by the changes 7 and 33. 2, optional 7 (one line for LaTeX formats before 2022): the other papers of the project do not have it. 2, optional 8 and 9 (a place in [AS]; a sentence on Hubbard and Masur): nobody has opened these sources.

## Sources that could not be opened
See Section 7 of `AUDIT_paper_1.md` and Section 3 of `AUDIT_paper_2.md`: the books [AS], [Ahl], [Hel], and [VG], [He], [Hil] (only an excerpt), [Cou], [CH1]; of [CMM] and [MM] only the abstract and parts. What is used from them is standard. Bibliographic data: compared with Crossref, arXiv, zbMATH or EuDML, all right.

## Sheet N054
Version of 15:26 PT (md5 128e7988bde13af4f80c0b52105d6555): its Theorem 2(e) and the second part of (f) agree with Theorems 1.1, 1.2 and 1.3 (compared by auditor 2 and by the merger; auditor 1 had read the version before, which did not contain them). The space of the measures with total mass 0 is only in the paper.

## Older record (version 0.9, `PAPER_STATE.md` of the constructor, shortened)
Text written on 30 December 2026, 14:02 to 14:39 PT. Sections 2 to 6 from B1, 7 to 9 from B2, 10 to 12 from B3. B1, B2, B3 had a hostile audit and an independent reconstruction each. The reconstruction of the statement on typical combs (Theorem 1.3(b)) left one point open for the space S+: that the solutions on finitely many arcs are dense. This is Lemma 2.1 of [Glue]; it was checked in the hostile audit and in both paper audits.
