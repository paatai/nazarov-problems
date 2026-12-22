Curated by Paata Ivanisvili

# Paper audit 1 — `paper/large-nodal-components-lower/main.tex` (N091; Theorem 6 from N093(a))

22 December 2026, 08:55–09:23 PT. Final version.

**Audited version.** md5 `ddb3d7dc4558f168a6412a1c1a456213`, 14 pages, 27 references, the version named in the task; unchanged at the end of the audit. It compiles without warnings and without overfull boxes.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 2, MINOR 7. All statements are correct and all proofs are complete and correct as printed, including those that had been checked once or not at all. Both MAJOR issues concern what the text says about the status and the history of the questions, not the mathematics.

`code_audit1/fixes.diff` contains all replacements (`patch -p1` in the paper folder). After the patch: md5 `33fba31cbf5a9645c4ce8b362a909a1d`, 15 pages, 31 references, no warnings, no overfull or underfull boxes.

## 2. MAJOR

**MAJOR 1. For two of the conditional statements the paper does not say that the hypothesis is unknown.**

| Statement | Hypothesis | Does the text say that it is not known? |
|---|---|---|
| Theorem 1 | circuits, f_n | yes (sentence after the theorem; abstract) |
| Theorem 2, second part; Corollary 3(a) | four arcs, f_n | only in the abstract. The comment after the theorem says only that it "is what one expects" |
| Theorem 6(b) | four arcs, plane | **no**, neither there nor in the abstract, which names the random plane wave as the main example |
| Remark 1.2 | circuits, random plane wave | **no** |
| Remark 1.1(b), (c), Corollary 3(b), Theorems 4, 6(a), 6(c), Propositions 5, 7 | none, or only an implication | not needed |

*Fix:* one clause in the abstract ("for the random plane wave this condition is not known either"), one sentence after Theorem 2 ("For f_n it is not known for any τ"), one sentence after Theorem 6, one sentence at the end of Remark 1.2.

**MAJOR 2. History of the question on bounded nodal domains (Sections 1.5, 1.6).**
- *Wrong citation.* "Planar Gaussian fields without positive correlations whose nodal domains are bounded are described in [MRV23, Mui22, NDB]". [MRV23] describes no such field; its abstract says that the "result does not settle the boundedness of zero level lines". Muirhead writes in [Mui22, Remark 1.3] that his fields are "the first examples of smooth non-positively-correlated Gaussian fields for which the boundedness of the nodal domains has been established". *Fix:* [Mui22, NDB], and "Smooth planar".
- *Missing credit.* K. S. Alexander, Ann. Probab. 24 (1996), 1653–1674: for stationary planar Gaussian fields with a nonnegative covariance that tends to 0 all level lines are bounded. This is the basic theorem on the question of Theorem 6. [BG17] (before Corollary 1.4), [MRV23, Section 1.5.1], [Mui22] and the companion paper [NDB] all name it.
- *The question is not quoted correctly.* [NS16, Section 1.1.3] asks whether the volume of the nodal domain of the origin is finite almost surely, not whether nodal domains are bounded. In the plane the two are equivalent, but this needs a reference ([NDB, Section 1.1], from Alexander).
- *Missing sources of the questions.* For the random plane wave the boundedness is Question 5 in Sodin's lecture notes; the question on large components for stationary fields is Question 3 there.

*Fix:* the sentences are corrected; references [Ale96] and [Sod16] are added.

## 3. MINOR

| | Place | Issue and fix |
|---|---|---|
| 1 | abstract | "come close to almost every point of the sphere": Theorem 4(a) gives this up to a small proportion of the points, not up to a null set. → "to most points" |
| 2 | after Theorem 1; Section 1.6 | Positive association and symmetry alone do not bound the probability of a circuit from below (subcritical percolation). → "For *critical* models …"; in Section 1.6 the sentence is restricted to the fields in [BG17, RV19, BMW21], and "the hypothesis of Theorem 1 holds" → "corresponds to" (Theorem 1 is about f_n only) |
| 3 | Section 1.6 | "also without positive association [Pis96, AP96]" sounds as if these papers treated such models. → "[Pis96, AP96]; it does not need positive association" |
| 4 | Section 1.1 | The length bound Cn has no reference. → [NS10, Theorem 5.3]; the sharp bound 2πn is Theorem 3 of V. M. Gichev, St. Petersburg Math. J. 20 (2009), 553–567 (opened: arXiv:0705.2547v3, (19), (22)). A companion paper on the number of nodal components already credits him |
| 5 | Section 1.8 | The example with a spanning tree and its dual tree is close to the "treelike" fields of Alexander, the only alternative to bounded level lines in his theorem. → credit |
| 6 | Sections 1.3, 1.6 | Relation to the companion papers: the upper bound for arcs in the plane ([NDB, Theorem 8]) belongs next to the lower bound of Theorem 4(b); the variance bound for averages of few modes is also in [IvU, Lemma 2.4], for functionals that are invariant under rotations. → two sentences, one reference |
| 7 | after Remark 1.1 | "at least r^{-2} times the probability of a circuit" omits the factor 7/(8K²). → "up to a constant factor and a logarithm …" |

*Not in the diff.* Section 10 (Proposition 7) is not used, as the text says. It is correct. It can stay as a complement or be deleted together with one sentence in Section 1.7.

## 4. Proof check

I read every line and derived every estimate again from the text of the paper. At the start I had read `STATUS.md` and the two `AUDIT.md`; the hostile audit of `large-components-lower` I opened only after this check; the constructor files and the blind reconstructions I did not read. "Correct" means: complete and correct as printed.

| Statement | Result, and what I looked at |
|---|---|
| Lemma 2.1, Section 2.2 | Correct. Boundary points of the set W on the inner circle; the conformal image of a circle stays in A; the number of crossing arcs is 2q. |
| Lemma 2.2 | Correct. k ≥ 1: (sin θ·W)′, integration by parts, W and W/Q monotone. k = 0: reversed monotonicity, n = 1 separately. (d): the terms are at most e^{−2k}. |
| Lemma 2.3 | Correct. The flow is tangent to ∂A; ρ₂ ≤ π/2 and ρ₁ ≥ 1/n are used for the curvature of the circles. |
| Lemma 3.1, Proposition 3.2 | Correct. One variable of each kernel is enough. The constant does not depend on the observable; its size q enters only the truncation error. |
| Lemma 4.1 | Correct. Discs D_γ are disjoint or nested; paths along ∂D_j stay in B(y, λr); λ ≥ 8 would be enough. |
| Lemma 4.2, Theorem 4 | Correct. The arcs in (b) lie in disjoint discs. |
| **Theorem 1** (form without the factor K) | Correct. Lemma 4.2 is applied at the scale ρ₀ = ηr/C₁ with λ = C₁/η. Order of the constants: first C₁, then C. The observable G has size Cη^{−2}, compensated by e^{−nKr}, since η^{−1} ≤ nr. |
| **Corollary 3** (simpler hypothesis on four arcs) | Correct. In (b) 2/η ≤ 2n^α is used, and it holds because r ≤ 1. |
| Lemma 7.1, Theorem 2 | Correct. b_j and a_{j+1} lie in A_j′, each piece in a convex disc that contains neither x nor −x; winding number one. Union bound with m events of each kind. |
| Theorem 6 | Correct. Stationarity is enough for (a). Fatou's inequality and ergodicity for the circuits; (b) for all levels u at the same time. |
| Proposition 5 | Correct. Four zeros by Sturm, two extrema of opposite sign, Cameron–Martin with cosh ≥ 1, the correlation inequality for k ≤ CR convex symmetric events. The component lies between the two circles. |
| **Remark 1.1, Lemma 9.1, (9.1)** (one reader before) | **Correct.** Itô's formula, \|a\|² ≤ ϑΣ\|∇u_i\|² from ϑΣΠ_i ≤ I, bounded supermartingale. (9.1) is Hoeffding's inequality with M/Λ. In (b) η ≥ n^{−10} gives log(2/η) ≤ 11 log n, and nρ₀ ≥ (C/121C₁) log(2/η). |
| **Remark 1.2** (not checked before) | **Correct.** (7/8)(6/7) = 3/4. By Skorokhod's theorem f_n → F in C¹ on compact sets almost surely; the zero set of F is regular and transversal to the circle, so for infinitely many n a component of f_n in the disc is close to a component of F; diameters pass to the limit in a closed interval. For the version of Theorem 4(a) the complementary event is open. The density 3η/(16K²R²) comes from a square lattice of discs. |
| **Proposition 7** (form for events new) | Correct. T commutes with the rotations about o and is symmetric, so it is a multiple of the identity on each space of order k. |
| Section 1.8, exponents 3x/(2+x), x/(2+x) | Correct. |

*Constants.* `check_constants.py` verifies all explicit constants (Sections 2, 6, 7, 8), among them m ≤ 26.2τ, 0.88, 1/(300τ), 4τ+3 ≤ 7τ, and the barrier: the extrema in Section 8 are at least 0.40·R^{−1/2} for n = 200, 1000, 5000, against the claimed 0.12. `check_modes.py`: 0.31 ≤ μ_k(R)/R ≤ 0.59 for n ≤ 240 in the ranges of (2.2), against 1/16 and 3; the tail in Lemma 2.2(d) is at most e^{−3.5m}, against e^{−2m}. These programs are evidence only.

## 5. Quoted theorems

| Source | Result |
|---|---|
| Nazarov–Sodin 2010 | Question 6.2 quoted word for word; §6.3.2 is the bound Cn/r. |
| Nazarov–Sodin 2016 | see MAJOR 2. |
| Beffara–Gayet; Rivera–Vanneuville; Beliaev–Muirhead–Wigman; Köhler-Schindler–Tassion | Correct as cited; the last one compares crossings in the two directions, see MINOR 2. |
| Muirhead–Rivera–Vanneuville | Theorem 1.3 and Conjecture 1.11 correct (both are stated for the random plane wave); the use of the box lemma of [GKR88] is in the proof of Theorem 1.3. Third citation wrong, see MAJOR 2. |
| Beliaev–Wigman, Theorem 1.1; Eremenko–Jakobson–Nadirashvili, Section 1 | Correct: strictly increasing beyond the smallest value; exactly one invariant component for odd n, none for even n. |
| Smirnov–Werner | Theorem 4 and (9): exponent (j²−1)/12 = 5/4 for j = 4. |
| Latała–Matlak, Theorem 1; Barthe, Theorem 6 (the inequality for projections) | Correct. |
| Gass–Peccati–Stecconi; Beliaev–Hegde; Muirhead–Wigman | Exist, content as described. |
| Kac–Rice [AW09, Theorem 6.4], Bulinskaya | Used correctly: weighted zeros of ∇f, the weight is the indicator of the value (limit of continuous weights), (f, ∇f) is non-degenerate. I did not open the book, so the number is not verified. |
| Gichev | Was not cited, see MINOR 4. |

I could not open Alexander's paper; its theorem is taken from the abstract of the publisher and from the four papers named in MAJOR 2, so it is cited without a number. Bibliographic data of the journal articles agree with Crossref; Royen's article was not found there; the books and Sodin's lecture notes were not looked up there. Ten searches on arXiv (large nodal components, percolation without positive association, four arms, unbounded nodal domains; four of them without any result): no earlier lower bound found.

## 6. Relation to the other papers of the project

- No statement of this paper is contained in another one, and none contradicts one. [N091] is cited for the upper bound and for the averages; the sheet says the same (items (1), (4)–(6)).
- `nodal-domains-bounded` [NDB]: same assumptions (1.2); its Section 1.6 names the same open question. Theorem 6 is a new criterion for it, not an answer.
- `nodal-count-variance-upper` [IvU]: same averaging tool (MINOR 6). The papers on the concentration and on the variance of the number of all components say nothing on lower bounds for large ones.

## 7. Status sentences and house style

The abstract claims nothing beyond the theorems; "partial" is visible in it and in Section 1.8. Author line and `pdfauthor` are exactly as required; the disclosure sentence occurs exactly once; no internal jargon.

## 8. Optional: `code_audit1/optional.diff` (after `fixes.diff`; needs a second check)

The proof of Remark 1.1(b) gives more than is stated, without a new step: for K > 1, 0 < η ≤ p_n(r, Kr), r ≤ 1/(CK) and nr ≥ C log²(2/η)

  𝔼 N_n[ r/(C log(2/η)), 2Kr ] ≥ (7η/(8K²)) r^{−2}.

So the loss in the lower end of the diameters is log(2/η) and not 1/η, and η may be as small as e^{−c√(nr)}. The diff states this, makes Remark 1.1 a theorem (STATUS.md proposes this if both audits confirm the proof), and uses it in the abstract. It compiles without warnings (15 pages, md5 after both diffs `b462e9faca8c8a94b2be68dc1c17a499`). The numbers of the later theorems grow by one.

## 9. Files

| File in `code_audit1/` | md5 |
|---|---|
| `fixes.diff` | e87a7a3d541e0d96d21573886958b911 |
| `optional.diff` | ae5ba673d677c733a2ec7865bfa748d5 |
| `check_constants.py`, `check_constants.txt` | 18a8309518ceb7c4a924c40b455f45b9, 0600a61af1902522537c8997709fc7ff |
| `check_modes.py`, `check_modes.txt` | 01d3affedb95e4f243ef3626f26e4a1e, f43ec532fb2b6acd9f2f37865aa207d3 |

No file of the second auditor was opened.
