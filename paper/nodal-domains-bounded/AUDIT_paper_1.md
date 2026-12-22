Curated by Paata Ivanisvili

# Paper audit 1 — paper/nodal-domains-bounded

"On the boundedness of nodal domains of planar Gaussian fields", draft 1, Tuesday 22 December 2026. Final version, 04:26 PT (first version 04:17 PT).

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 1 (credit), MINOR 6. All proofs are complete and correct. The fixes concern credit and wording; no theorem, constant or proof step changes.

## 1. Object

| | md5 |
|---|---|
| `main.tex` audited (24 pages) | a59ece1e22700a293384a9b4089f7f00 |
| `code_audit1/fixes.diff` (`patch -p1` in the paper folder) | ecfbb55db8e7737c96753d284ed10a96 |
| `code_audit1/optional_1.diff` (after `fixes.diff`) | d21defbf9640ee0d493f86a63513d99e |

I read every proof line by line. The file compiles without warnings; with the fixes it has 25 pages and compiles without warnings.

## 2. The points of the order

- **Plane cut along a ray (Theorem 1).** Used are: stationarity, ergodicity (no atoms), F ~ −F and F ~ F(−·), one symmetry or the uniqueness (ii), ∇F ≠ 0 on Z(F), and the bound C R for the mean number of zeros on a circle. Nothing is used about the sign or the decay of the covariance. The spectral measure enters only through the moment of order 6, the absence of atoms, and the fact that it is not carried by a line through 0. The last fact is proved in Step 0 in both cases.
- **Trees and topological lemmas.** The graph T is connected and has no cycles; every vertex has at most two edges (planar bipartite graph with 3m edges and at most m + l vertices, so m ≤ 2l). The comparison of arguments (Lemmas 3.1, 3.2) and the direction of a side (Lemma 3.5) are correct. The directions along an infinite end of T decrease and are bounded below by L′, so the limit exists and does not depend on the first line.
- **Half-planes (Theorem 3).** Correct. The parity argument in Lemma 5.1 is complete. The constants in the mixing estimate depend only on a and b (Remark 1.3 of Beliaev–Muirhead–Rivera and its proof).
- **Criterion for boundedness (Theorem 4).** Positive association is assumed only through (1.1), that is, for the field with the spectral measure ρ₀. It is used only in Theorem 7, Step 1 (Pitt's theorem for F₁ given F₂). In the proof of Theorem 4 Theorem 7 is used at one place, Step 3, for the intersection of two decreasing events. No crossing estimate is used for Theorem 4. The uniqueness of the unbounded component is Severo's theorem.
- **Gluing of crossings (Theorem 6).** Correct. Only c₂/c₁ enters the constants; the decay enters only through the mixing estimate.
- **Appendix A (Theorem 8).** Correct, including the order in which the parameters are chosen in Lemma A.8 and the final recursion.
- **Random plane wave in the whole plane.** The abstract, Section 1.1 and Section 1.6 say that the question is open. In Section 1.1 the sentence can be made plainer (m1).
- **Nazarov–Sodin 2016, Section 1.1.3, as printed.** The quotation agrees with the printed text. Condition (ρ3) there says "linear hyperplane" (m2).

## 3. Line-by-line check

| Statement | Result |
|---|---|
| (R1)–(R4), Section 2.2 | correct |
| Lemmas 3.1–3.5, (3.1)–(3.3) | correct |
| Theorem 1, cases (i) and (ii) | correct. In case (i) a set of at most two directions cannot be invariant under a rotation by α ∉ πℤ; in case (ii) M₀ = M₀ + π |
| Corollary 2 | correct (local limit, blocking set, w ↦ w²) |
| Lemma 5.1, (5.1)–(5.7), Theorem 3 | correct |
| Theorem 7 | correct. The hypothesis of Theorem 1(ii) of Chen–Dafnis–Paouris holds with all p_i = c₁/c₂; the reduction to a non-singular K is right |
| Lemma 6.1, Remark 6.2 | correct |
| Lemma 7.1, Theorem 4, Corollary 5 | correct. The function q is continuous in the point of division; the case of the full circle is covered |
| Remark 7.2 | correct (wording: m6) |
| Lemmas 8.1–8.6, Theorem 6 (a), (b), Remark 8.7 | correct |
| Lemmas A.1–A.8, Theorem 8 | correct |

**Statements that had not been checked twice before.** For each of them the proof in the paper is complete and correct.

- *Theorem 1, case (ii).* {F > 0} and {F < 0} have exactly one unbounded component each, so T has two vertices and one edge. The class M(S⁺) is translation-invariant, hence constant, and x ↦ −x changes it by π.
- *Remark 3.6* (finitely many unbounded components). T is a finite path whose signs alternate, with equally many vertices of both signs. So exactly one end of T is positive, and the argument of case (ii) applies to it. Step 0 also works under this hypothesis: a field f(⟨x,e⟩) would have infinitely many positive strips. The remark on infinite T is correct.
- *Remark 3.7* (closed sets). V is a connected surface with boundary, so V∖Z(F) is connected and dense in V. The flow of ∇F/(1+|∇F|²) moves points by at most 1/2 in time 1, so the difference of the arguments tends to 0.
- *Remark 4.1* (sphere without a cut). The set 𝒱′_A is open; the converse direction uses only this and the convergence in law. Correct in both directions.
- *Remark 3.8* (spanning trees). Correct; the construction should be described more carefully, and there is an earlier example of Alexander (m5).

## 4. Issues

The exact replacements are in `code_audit1/fixes.diff`. Each old text occurs exactly once in `main.tex`. All replacements together compile without warnings.

**MAJOR**

- **M1. Credit for the box-crossing property (Sections 1.4 and 8, references).** The paper by L. Köhler-Schindler and V. Tassion, *Crossing probabilities for planar percolation*, Duke Math. J. 172 (2023), 809–838, is not mentioned. Its Theorem 1 gives, for every process with positive association and the symmetries of the square, a lower bound for long crossings in terms of short ones that is uniform in the scale and needs no decay of correlations; the authors say that the proof applies to level lines of random fields. So for κ ≥ 0 the box-crossing property is known without any decay, and Section 1.4, which names β > 4 as the best condition, is out of date. The list of results without positive association also lacks Beliaev–Muirhead–Wigman (Ann. Inst. Henri Poincaré Probab. Stat. 57 (2021), 2189–2218), and Theorem 1.8 of Muirhead 2022 needs two summands of the same variance. New text in both sections, two new references.

**MINOR**

- **m1. Section 1.1.** Conjecture 1.11 of Muirhead–Rivera–Vanneuville is stated for a class of fields, the plane wave being an example. "This is open" becomes "For the random plane wave this is open, and this paper does not settle it".
- **m2. Section 1.1.** (ρ3): "linear hyperplane", as in the original.
- **m3. Section 1.4.** Alexander's Example 1.1 is a stationary treelike field that is not Gaussian. It explains why the conjecture is restricted to Gaussian fields. Added.
- **m4. Section 1.4.** Muirhead–Rivera–Vanneuville also assume non-degeneracy; the numbers of their Theorem 1.3 and Conjecture 1.11 are added. Theorem 4 confirms Conjecture 1.11 for the fields of their class that satisfy (1.1) and (1.2); this deserves a sentence.
- **m5. Remark 3.8.** (i) Alexander's Example 1.1 (minimal spanning tree of a Poisson process and its dual tree) is an earlier example of the same kind, and it is isotropic. (ii) "A small neighbourhood of the tree" and its complement are not exchanged by the symmetry between the tree and its dual. If the boundary is taken half-way between the two trees, they are.
- **m6. Remark 7.2.** The letter f denotes two different functions.

## 5. Citations compared with the originals

| Reference | Result |
|---|---|
| Alexander 1996 (printed version, in the copy of the Internet Archive) | Lemma 2.5(i), Lemma 2.6, Proposition 2.7, Remark 2.10, Theorems 3.4, 3.10, Conjecture 3.11: as cited; the words "winds through every region" are literal. Example 1.1 is missing (m3, m5) |
| Nazarov–Sodin 2016 (printed version) | Section 1.1.3, Appendix B, Section C.2: as cited; (ρ3): m2 |
| Beffara–Gayet 2017; Rivera–Vanneuville 2019, Theorem 1.1 | as cited (κ ≥ 0, β > 4) |
| Beffara–Gayet 2026, version 3 | Theorem 1 and the report on Vanneuville 2024: as cited. Its related works name both papers of M1 |
| Muirhead 2022 | Theorems 1.2, 1.5: as cited; Theorem 1.8: equal variances (M1) |
| Muirhead–Rivera–Vanneuville 2023, appendix by Köhler-Schindler | Theorem 1.3, Section 4.2, Remark 4.7, Conjecture 1.11: correct, incomplete (m1, m4) |
| Köhler-Schindler–Tassion 2023 | missing (M1) |
| Tassion 2016 | the scheme and the use of the FKG inequality are described correctly |
| Muirhead–Wigman 2025, Section 1.2 | as cited |
| Duminil-Copin–Rivera–Rodriguez–Vanneuville 2023, Theorems 1.1, 1.7, 1.11 | as cited (d ≥ 3) |
| Severo 2024, Theorem 1.1 | as cited |
| Beliaev–Muirhead–Rivera 2020, Corollary 1.2, Remark 1.3 | as cited |
| Chen–Dafnis–Paouris 2015, Theorem 1(ii) | as cited |
| Klausen–Kravitz 2026, Theorem 1.2, Section 1; Timár 2026 | as cited |
| Benjamini–Lyons–Peres–Schramm 2001, Theorems 10.1, 12.2 | as cited |
| Howard–Newman 2001, Section 1.3; Chaika–Krishnan 2019, Corollary 2.14 | as cited (arXiv versions) |

The bibliographic data of the published papers agree with the DOI registry. Not read: Pitt, Borell, Burton–Keane, Rivera 2021 (its result is quoted in Duminil-Copin et al., Theorem 1.11), and the three books.

## 6. Optional: box-crossing at all scales without decay

`code_audit1/optional_1.diff` (to be applied after `fixes.diff`; both together compile without warnings, 28 pages) adds a theorem and a section of two and a half pages with its complete proof. **It needs a second check before it is used.**

*Statement.* Assume (1.1), a moment of order 6, no atoms, and the symmetries of the square. Then (a) the crossing probabilities of [0,ϱs]×[0,s] lie between c(ϱ) and 1 − c(ϱ) for **all** s > 0, where c(ϱ) depends only on ϱ and c₂/c₁; (b) almost surely all nodal domains and all level lines are bounded; (c) if |κ(x)| ≤ C|x|^{-β} with some β > 2 (and the derivatives of order at most 2 tend to 0), then P{diam G₀ > R} ≤ C′(log R)^{-c′}.

*What is gained.* Theorem 6(a) needs β > 4 and holds for large s only. In the optional theorem (a) and (b) need no decay and no density of ρ near 0, and (b) does not use Severo's theorem. New examples are additive fields g₁(x₁) + g₂(x₂) with (1.1), where g₁ and g₂ have the same law; the decay can be arbitrarily slow.

*Proof.* The method of Köhler-Schindler and Tassion with Theorem 7 in place of the FKG inequality. The exponent c₂/c₁ in Theorem 7 does not depend on the scale, and their argument uses positive association only finitely many times per scale and once more between two scales; so it goes through. The points to check first are Lemma 9.2 (corridors), Lemma 9.3 (two scales) and (9.2) (the event E is increasing). If the theorem is accepted, Lemmas 8.1–8.6 can be dropped: Theorem 6(b) follows with the scales s_i = 4^i.

## 7. House style

Author line and pdfauthor are "Curated by Paata Ivanisvili". The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. There are no other names of products, companies or project members and no e-mail addresses. All 26 references are cited. The paper claims nothing beyond the verified statements of the sheet N093, Section 3, except for the remarks named in Section 3 above, which are correct.
