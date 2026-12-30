Curated by Paata Ivanisvili

# AUDIT: target `volume-product-global` (the fifth and the eighth Busemann–Petty problem in high dimensions, N112 and N113; 22 December 2026, PT)

# Parts A4 and A5: an explicit neighbourhood of the ellipsoids (N112, N113; recorded 22 December 2026, 14:24 PT)

B is the unit ball, K ⊂ ℝⁿ an origin-symmetric convex body, T a linear map. No smoothness is assumed. **Results on record**, for every n ≥ 3:
- **Theorem 6 (A4, Problem 5, N112).** If h_K(u)|K∩u^⊥| does not depend on u and B ⊂ TK ⊂ (1+1/(90n²))B for some T, then K is an ellipsoid. For n ≥ 7 the factor 1+3/(5n²) is enough; for n = 3, 4, 5, 6 the factors 1.0013, 1.0062, 1.0099, 1.0116.
- **Theorem 10 (A5, Problem 8, N113).** If the surface area measure of K has the density c|K∩u^⊥|^(n+1) and B ⊂ TK ⊂ (1+ε_n)B for some T, with ε_3 = 0.009 and ε_n = min{1/(4n(n+6)), 10/n³} for n ≥ 4, then K is an ellipsoid.
- *Remark, one proof only:* in Theorem 10 one may take ε_n = min{1/(4n(n+6)), 2.65(log n)/n³} for all n ≥ 3 (`blind_reconstruction_A5.md`, Theorem B; in the position without degree 2: Theorem A there).

**The status of both problems does not change.** That some neighbourhood without other solutions exists is the theorem of Alfonseca, Nazarov, Ryabogin and Yaskin (2021); new is its explicit size. In the dimensions in which all solutions are known to be ellipsoids (Problem 5: n ≥ n₀; Problem 8: n = 3, 4, 5 and n ≥ n₀) the statements are contained in those theorems.

## A4/A5.1. Evidence

| statement | proofs | checks |
|---|---|---|
| Theorem 6, Lemma 9 | two, written independently, with the same three inequalities and a different treatment of the quadratic form; two different proofs of Lemma 9 | hostile audit of the first proof, line by line; the second proof read line by line by the recorder |
| Theorem 10 | two independent ones with different methods | hostile audit of the first proof, line by line; both proofs read line by line by the recorder |
| stronger form of Theorem 10 | **one** (`blind_reconstruction_A5.md`) | **one** (the recorder) |

## A4/A5.2. Files

| file | md5 |
|---|---|
| `constructor_A4.md` | audited d9c3188ce37e09c6d514f30b4a0a1c32; with errata 754ea9bea8be36cc0d9fec5d942d67cf |
| `audit_hostile_A4.md` | 7666460086381a54ad0acb2ad6c5d17c |
| `blind_statements_A4.md`, `blind_hints_A4.md` (hints not opened) | 5f516ae53970057c9d21e952948206f8, 7db60514ed44bd2298808c7c7d84bb2d |
| `blind_reconstruction_A4.md` | 0d5667493b786abc939cc953e0b4bf43 |
| `constructor_A5.md` | audited 6d53bc5bcfbf4088607c143e0be0a1df; with errata 55299b61e14e60e5d4e90fbc900db048 |
| `audit_hostile_A5.md` | 7fabce14239ab886c6df0ea13c5d6932 |
| `blind_statements_A5.md`, `blind_hints_A5.md` (hints not opened) | 860bb196e27def7417f8de1eba38cedb, 5a2c66469ec82f1503708e3ae7f6fac4 |
| `blind_reconstruction_A5.md` | 4c69d0db3b0886916c3b9fff0e72de81 |

Programs that belong to the proofs: `code_A4/table.py` (interval arithmetic, 3 ≤ n ≤ 300), checked by `code_audit_A4/check_numbers.py` (exact rational arithmetic) and, for the second proof, `code_blind_A4/certificate.py` (exact; needed only for n = 3, 4, 5 in part (a) and n ≤ 7 in part (b)); `code_A5/table8.py` (interval arithmetic, n ≤ 45), checked by `code_audit_A5/numbers_iv.py`. The second proof of Theorem 10 needs no computer. All other programs are tests.

## A4/A5.3. Verdicts (22 December 2026, PT)

- **Hostile audit A4** (13:32–13:43): Theorem 6, Lemma 7, Proposition 8, Lemma 9 and all numbers VALID. Fixes: one title; wording on the sheet.
- **Blind reconstruction A4** (level 1; 13:32–13:56, proofs on file 13:46): Theorem 6 and Lemma 9 VALID with the stated numbers.
- **Hostile audit A5** (13:36–13:46, first version 13:44): Theorem 10, Lemma 11, Proposition 12, all numbers, and again Lemma 9 VALID. Fixes F1–F3: wording and references.
- **Blind reconstruction A5** (level 1; 13:36–13:58, proofs on file 13:50): Theorem 10 VALID, in a stronger form. Lemma 9 is not used; it has its own lemma on the position.
- **Third reading** (recorder, 14:18–14:21): `constructor_A5.md` (Sections 2–4) and both blind reports, every step. No error. The decisive numbers of the three proofs were evaluated again with an own program (Theorem 10 for n < 400 and for n = 10³, 10⁴, 10⁵; Theorems A and B for n < 3000 and further values up to 10⁶): all conditions hold.

*Disclosures.* The author of the blind reconstruction A4 had been hostile auditor and recorder of part A and had written the blind reconstruction A3; he opened no file on A4 except the statements. The author of the blind reconstruction A5 had written a blind reconstruction of part A and was allowed to read `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`; at the end he saw the names of the other files of the folder, and opened none. The auditor of A5 had written the blind reconstruction A2. The recorder is the hostile auditor of A2, A3 and A4.

## A4/A5.4. The proofs

| | first proof | second proof |
|---|---|---|
| Theorem 6 | 1−e^(−d) ≤ ⟨∇log h_K,∇log ρ_K⟩ with the weight r·a; the equation tested with r−1; for n ≤ 5 a bound for ∫\|∇r\|² from the convexity of the gauge; criterion with a free parameter t | the same three inequalities, the equation written with log a; one quadratic form in r whose coefficients are positive |
| position (Lemma 9) | maximum of the mean of \|Tx\|^(−1) over maps with bounded condition number; Chebyshev's inequality | the same maximum; an identity for Gaussian integrals; same constant |
| Theorem 10 | arithmetic–geometric mean inequality for the radii of curvature; total mass of the defect | Alexandrov–Fenchel inequality: V₂/V₁ ≥ V_n/V_(n−1); the degree 4 has the good sign |
| position | Lemma 9 | maximum over the maps e^H, H symmetric with trace 0 and small norm |

A test on true solutions was possible for Lemma 7 of A4: its proof works also for n = 2, where Radon curves solve the equation of Problem 5. Two readers tested it there with different programs. For n = 2 the criterion fails, as it must.

## A4/A5.5. Known and new

- *Known:* the existence of the neighbourhood (2021), for both problems, without a number; the item on the volume product near ellipsoids on the sheet N112 (compactness, no number). A deposit of December 2026 (F. de Melo, DOI 10.5281/zenodo.24842078) has a stability bound for Problem 5 near the ball in C² "with a non-effective radius" (abstract).
- *New as far as we can tell:* the explicit neighbourhoods, and both methods. Searches: Section 4 of each audit, Section 9 of `blind_reconstruction_A4.md`, Section 7 of `blind_reconstruction_A5.md`.

## A4/A5.6. What stays open

1. Problem 5 for 3 ≤ n < n₀ and Problem 8 for 6 ≤ n < n₀, outside these neighbourhoods and for bodies without the symmetries treated on the sheets.
2. The numbers are not optimal. For Problem 5 and n = 3, …, 7 they are close to the best that the three inequalities can give (`code_audit_A4/lp.py`).
3. *Not recorded:* `NOTE_explicit.md` (which dimensions the high-dimensional proof could reach with explicit constants; partly heuristic, not audited).

## A4/A5.7. Recorded

22 December 2026, 14:24 PT. Sheet N112: item (xiii), one sentence in the head, changes in "Still open" and "Credits"; `problem.tex` md5 2d40d21244deac13f199bac2e0d7f016, 16 pages. Sheet N113: item (iii) of the last subsection with the idea of the proof, one sentence in the head, changes in "Still open" and "Novelty and credits"; md5 d068fff4b6597cefb23ade7227c17cc0, 14 pages (the case n = 5 was recorded there at the same time by another recorder). Errata appended to `constructor_A4.md` and `constructor_A5.md`. `catalog/openness/D_convex.md` (two lines), `/tmp/coord/log/N112.md`, `/tmp/coord/progress/N112.md`, `/tmp/coord/yaml/N112.yaml`, `/tmp/coord/yaml/N113.yaml`.

---

# Part A3: one inequality that contains both problems (N112, N113; recorded 22 December 2026, 12:41 PT)

For origin-symmetric convex bodies let D(L) = −log(|L||L°|/κ_n²) ≥ 0 be the deficit in the Blaschke–Santaló inequality and δ(K,L) = log(V₁(K,L)ⁿ/(|K|^(n−1)|L|)) ≥ 0 the deficit in Minkowski's inequality for mixed volumes. **Results on record**, for n ≥ n₀, n₀ an absolute constant that is not computed:
- **Theorem 4.** For every origin-symmetric convex body K ⊂ ℝⁿ: D((IK)°) ≤ (C(log n)⁵/n)·δ(K,(IK)°), with equality only for ellipsoids.
- **Corollary 5.** Hence another proof of Theorem 1 (fifth problem) and of Theorem 3 (eighth problem) below, and stability for the fifth problem: if C₁ ≤ h_K(u)|K∩u^⊥| ≤ C₂ for all u, then D((IK)°) ≤ C(log n)⁵·log(C₂/C₁).

**The status of both problems does not change:** N112 is open for 3 ≤ n < n₀, N113 for 5 ≤ n < n₀. For n = 3 an inequality of this kind with a factor < 1 is false.

## A3.1. Evidence

| statement | proofs | checks |
|---|---|---|
| Theorem 4, Corollary 5 | two independent ones: `constructor_A3.md`; `blind_reconstruction_A3.md` (level 1). Both start from the results of part A, each from a different proof of them (`constructor_A.md`; `blind_reconstruction_B.md`) | hostile audit of the first proof, line by line; the second proof read line by line by the recorder |
| **stronger form:** D((IK)°) ≤ n^(−1−1/40)·δ(K,(IK)°) for n ≥ n₀ | one: `blind_reconstruction_A3.md`, Sections 1–7 | read line by line by the recorder, who is also the hostile auditor. **There is no second independent proof** |
| **small δ:** D((IK)°) ≤ (log n)^C·(δ/n²+δ²/n) if δ = δ(K,(IK)°) ≤ 1 | one: the same report, Section 9 | the same |

The sheet N112 states Theorem 4 with the factor C(log n)⁵/n, mentions the two stronger forms after it, and says that only the second proof contains them.

## A3.2. Files

| file | md5 |
|---|---|
| `constructor_A3.md` | audited c8d513d7bf719ca0458b77bfa40eb6f7; with errata d43bed5c9c4e654998c568fd11716596 |
| `audit_hostile_A3.md` | 0257050975bae24693dad5873fbf3123 (final, 12:33 PT); first version, 12:31 PT: e8354c3d3991bedfdedab6040b5484a4 |
| `blind_statements_A3.md` | ffa4e49b02fb9f2c2a24da9a8ef7933e |
| `blind_hints_A3.md` (not opened by the blind reconstruction) | 4e983c4d1bc63ac43a40c03b8ebe95f5 |
| `blind_reconstruction_A3.md` | state read by the recorder, 12:33 PT: 70294bd52bac42b31dac21f50aa24ca5; state of 12:39 PT: 6d2f3775723f603ddedcfeca90a476be (only the section on tests was changed); final version, 12:53 PT: 33714d794a9a21198c4b7d28987535ae (after 12:39 PT: status line, disclosure, one remark in Section 9 and the tests in Section 10; no statement and no proof changed) |

`code_audit_A3/`, `code_blind_A3/`: numerical tests, evidence only.

## A3.3. Verdicts

- **Hostile audit A3** (12:14–12:33 PT): Theorem 4 and Corollary 5 VALID; Lemma 9 and Propositions 10, 11 VALID. One formal gap: in Lemma 9(c) one sentence is missing (erratum 1). The verdicts were fixed before the blind report was opened.
- **Blind reconstruction A3** (level 1, from the statements alone; proofs on file at 12:30 PT): Theorem 4 and Corollary 5 VALID, in a stronger form. No correction of the statements. *Disclosure:* its author had been the hostile auditor and the recorder of part A, so he knew `constructor_A.md`, `SKETCH.md` and `blind_hints_A.md`; these files contain nothing on δ(K,(IK)°) or on transport. He had not opened `constructor_A2.md`, `constructor_A3.md`, `blind_hints_A3.md` or any audit by others.
- **Third reading** (recorder, between 12:33 and 12:39 PT): every step of Sections 1–9 of the blind report was checked: the truncated second moment of the displacement (Lemma A), the induction for the moments of trace-free tensors and the three events in Lemma B, the boundary terms in Lemma C, the powers of n in Sections 5, 6 and 9. No error. The facts (F1)–(F4) that are quoted there from `blind_reconstruction_B.md` were read in that report as well, with proofs (Lemmas 1–5, 8, 9, Proposition 7; done by 12:46 PT): correct, and quoted correctly.

## A3.4. The two proofs

| | constructor | blind reconstruction |
|---|---|---|
| common | the position of part A; the Brenier map T from K to M = const·(IK)°, \|M\| = \|K\|; E Σ(μ_i−1−log μ_i) ≤ 2δ for the eigenvalues of DT; T odd; Klartag's isoperimetric inequality; nb and S of part A | the same |
| low degrees, δ not very small | first moment E\|T(X)−X\| ≤ C(δ log n)^(1/2) and test functions with cut-offs | truncated second moment E min(\|T(X)−X\|,s)² ≤ C((log n)(δ+δ²)+(log n)^(1/2)sδ), three events |
| derivatives of harmonic polynomials on K | carried over from M to K by induction (needs δ ≤ c/log n) | Poincaré inequality and induction on K alone (works for δ ≤ n^(1/30)) |
| very small δ | δ ≤ n^(−Q): Taylor's formula and a Neumann problem on K, with a gradient bound from the heat equation, for all degrees up to max(n⁴, S^(−4/n)) | δ ≤ n^(−60): a second estimate from the boundary terms, linear in δ in all degrees |
| large δ | δ ≥ c/log n by Theorem 2 | δ ≥ n^(1/30) by Theorem 2 |
| result | C(log n)⁵/n | n^(−1−1/40) |

## A3.5. Known and new

- *Known:* the transport proof of Minkowski's inequality (Gromov, McCann) and its use for stability (Figalli–Maggi–Pratelli 2010; without loss in the dimension Eldan–Klartag 2014); stability of Minkowski's first inequality: Liu–Xiong–Yang, Adv. Math. 492 (2026), 110886 (seen only in abstracts). The inequality δ(K,(IK)°) ≤ D((IK)°)−D(K) for solutions of Problem 8 is in substance item (ii) of the sheet N113 (Lutwak 1986, Ivaki 2020).
- *New as far as we can tell:* Theorem 4, its stronger forms, Corollary 5 (c). Searches: `audit_hostile_A3.md`, Section 5; `blind_reconstruction_A3.md`, Section 11.
- *Order of magnitude.* For perturbations of the ball by harmonics of degree 4 the quotient D/δ tends to 6/((n+3)(n+4)) (both readers and the constructor, by hand; confirmed numerically). Numerical tests of the auditor (bodies of revolution, 4 ≤ n ≤ 160; the few cases in which D is below the rounding level are left out): n²D/δ ≤ 17, the largest values for the convex hull of a ball and two points at distance √n. The finished tests of the blind reader, with other programs and also for O(p)×O(q)-invariant bodies up to n = 200, give at most 7.9 and agree with the auditor's values where the bodies are the same. For n = 3 the quotient tends to 5/2 in degree 6.
- *False alarms.* Both readers first met far too large values of n²D/δ (thin slab, 93 for n = 160; double cone, about 3·10⁴ for n = 200). Both were quadrature errors, at a kink of the radial function and for a very flat position of the body; with a better quadrature the values are 0.09 and 7.5.

## A3.6. The logarithms

Every power of log n in parts A, A2 and A3 comes from Klartag's bound C log n for the Poincaré constant of isotropic log-concave measures (2023). Three preprints of October 2026 state that this constant is bounded: Z. Song, X. Zhang, arXiv:2610.01447v3; P. Bizeul, B. Klartag, J. Lehec, arXiv:2610.05474v2; K. Balasubramanian, S. Kasiviswanathan, arXiv:2610.07728v3 (unrefereed; automated assistance disclosed by the authors; not checked by us). If this is correct, |IK||(IK)°| ≥ (1−C/n)κ_n² in Theorem 2, and the logarithm in the estimate for small δ disappears. No result on record depends on these preprints.

## A3.7. What stays open

1. Both problems in the remaining dimensions; no value of n₀ is known.
2. Whether D((IK)°) ≤ (C/n²)·δ(K,(IK)°) for all K and n ≥ n₀.
3. A second, independent proof of the two stronger forms.
4. *Leads, not proved and not on the sheets* (`audit_hostile_A2.md`, Section 5, no. 7): the equations h_K^(1−p)f_K = c|K∩u^⊥|^(n+p), p ≥ 1, are linearly invariant and connect the eighth problem (p = 1) with the fifth (p → ∞).

## A3.8. Recorded

22 December 2026, 12:41 PT. Sheet N112: new subsection "One inequality that contains Problems 5 and 8" (theorem, proofs of the consequences, stronger forms, outline of the second proof, checks, credits), one sentence in the head, one clause in "Still open", seven new references; 14 pages, `problem.tex` md5 09b53ad1f9f42ad95077361d873dabc4. Sheet N113: one paragraph at the end of "All sufficiently high dimensions"; 12 pages, md5 a0b3a47db48bf858327b3ad400bb03e4. `constructor_A3.md`: errata appended. `catalog/openness/D_convex.md` (two lines), `/tmp/coord/log/N112.md`, `/tmp/coord/progress/N112.md`, `/tmp/coord/yaml/N112.yaml`, `/tmp/coord/yaml/N113.yaml`. The recorder is the hostile auditor of parts A2 and A3. No statement in the papers `busemann-petty-5` and `busemann-petty-revolution` becomes outdated by part A3 beyond the lines named in Section 8.

---

# Parts A and A2 (recorded earlier on the same day)

**Results on record.** Part A (Sections 1–8, N112): there are absolute constants n₀ and C₀ such that for every n ≥ n₀:
- **Theorem 1.** Every origin-symmetric convex body K ⊂ ℝⁿ for which h_K(u)·|K∩u^⊥| does not depend on u is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed.
- **Theorem 2.** |IK||(IK)°| ≥ (1−C₀(log n)²/n)·κ_n² for every origin-symmetric convex body K ⊂ ℝⁿ.

n₀ is not computed. **N112 stays partial:** open for 3 ≤ n < n₀.

Part A2 (Section 9, N113): there is an absolute constant n₀ such that for every n ≥ n₀:
- **Theorem 3.** Every origin-symmetric convex body K ⊂ ℝⁿ whose surface area measure has the density C·|K∩u^⊥|^{n+1} is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed.

**N113 stays partial:** open for 6 ≤ n < n₀ (n = 3: `../volume-product-intersection-body/AUDIT.md`; n = 4 and, since 14:20 PT, n = 5: `../busemann-petty-8-small-n/AUDIT.md`).

*Part A3* (`constructor_A3.md`, one inequality that contains Theorems 1 and 3) was recorded later: see the section on top.

## 1. Files

| file | md5 |
|---|---|
| `constructor_A.md` | audited cfd4a173b74eff0e8b6d00b7e181d94a; with errata 7858a6983bf5d9406e7dffcaf743bb38 |
| `audit_hostile_A.md` | b42e7892926c9eda476d052c316cb83b |
| `blind_statements_A.md` | 94b186d535f207cf6142cfe07d3f7a0c |
| `blind_hints_A.md` (six hints, used only for reconstruction B) | 277d0f44e7b6e21f467b96750b957636 |
| `blind_reconstruction_A.md` | b34a51cd4f55963acc4465f1a1916104 (state of 12:01 PT) |
| `blind_reconstruction_B.md` | 8804663e8d2ee49975f17f4512c9d51c (state of 11:54 PT) |

The recorder read both blind reports completely in the state of 11:53 PT (A: f155101f5aec18ec9ff3c100ccf75ea1, B: b3c7cefb3e2677961b37988d2e273c4d) and compared the states above with it: only notation, tests, literature and one paragraph on the idea of the proof were changed or added.

## 2. Verdicts

- **Hostile audit** (started 11:27 PT, verdict 11:53 PT, final 12:06 PT): Theorem 1 VALID, Theorem 2 VALID with the exponent 4 of the logarithm that the file claims. No gap. Three changes of citations and wording. The verdict was fixed before any blind report was opened; later only numbers of tests were corrected.
- **Blind reconstruction A** (level 1, from the statements alone; complete proofs at 11:43 PT, final 12:01 PT): both theorems VALID, with the exponent 2.
- **Blind reconstruction B** (level 2, statements and six hints; complete proofs at 11:44 PT, final 11:54 PT): both theorems VALID, with the exponent 2. All six hints are confirmed.
- **Third reading** (recorder = hostile auditor): both blind proofs are correct.

**The exponent 2 in Theorem 2** has two independent proofs (A, Proposition 2(i); B, Proposition 7(b)). The auditor checked both. The second one is a change of a few lines in Lemma 5(c) of `constructor_A.md`; see erratum E1 there.

## 3. The three proofs

| | constructor | A | B |
|---|---|---|---|
| position of K | E\|TX\|^{−1} maximal, so r₂ = 0 | isotropic; the part of degree 2 is estimated | as constructor |
| all degrees at once | two-point kernel, positive Taylor coefficients | kernel of Δ²R² minus its low degrees | as constructor |
| degree 4 | Poincaré inequality, fields F_i | Poincaré inequality, induction on the number of free indices | Poincaré inequality for two families of forms |
| polar body | 1−e^{−d} ≤ ⟨∇ψ,∇φ⟩ and integration by parts | **Jacobian of the normal map of IK**, Jensen's inequality, Bochner's formula | as constructor, with Hölder's inequality instead of a fourth moment |
| solutions | Blaschke–Santaló; δ ≤ n^{−19} in one step; then a linear problem | Blaschke–Santaló; **one contraction δ ≤ o(1)·δ**, no powers of 1/n | as constructor (δ ≤ Cn^{−20}) |
| what is needed from the Poincaré constant P | P = o(n^{1/4}) | P = o(n^{1/14}) | P = O(log n) is used |

So A is independent of the constructor's method from the third row of the proof on. For Theorem 1 any bound P = n^{o(1)} is enough; the last improvement (log n) matters only for the error in Theorem 2.

## 4. Fixes

| | content | where applied |
|---|---|---|
| 1 | n^{−2q} instead of n^{−q} in the text for the sheet | sheet; erratum E2 |
| 2 | credits: Alfonseca–Kim 2015, Hensley 1980 | sheet; erratum E3 |
| 3 | Klartag: Theorem 1.2 and (1.4) | sheet; erratum E4 |
| – | exponent 2 of the logarithm; simpler proof of Lemma 4(ii) | sheet; errata E1, E5 |

## 5. Known and new

- **Known.** Near the ball ellipsoids are the only solutions, for every n ≥ 3, in a neighbourhood that is not explicit in n (Alfonseca, Nazarov, Ryabogin, Yaskin 2021). Solutions with the symmetry O(p)×O(q), all n ≥ 3 (this project, `targets/busemann-petty-8-revolution`). For bodies of revolution I²K is close to an ellipsoid if n is large (Alfonseca, Kim 2015, Theorem 4.1). IK is within an absolute constant of an ellipsoid (Hensley 1980). Tools: Klartag's bound for the Poincaré constant (2023), the inequality of Carbery and Wright (2001), Gaussian hypercontractivity, Funk–Hecke, Blaschke–Santaló, Busemann.
- **New as far as we can tell** (three separate searches on 22 December 2026: auditor, readers A and B): Theorem 1 and Theorem 2.
- *The power of n in Theorem 2* seems to be right: for the cube a formal computation of second order gives |IK||(IK)°| ≈ (1−0.54/n)κ_n² (A and B). This is not proved and is marked as formal on the sheet.

## 6. What stays open

1. Problem 5 for 3 ≤ n < n₀, for bodies that are not linear images of bodies invariant under some O(p)×O(q). No value of n₀ is known; the proof gives a large one.
2. The inequality |IK||(IK)°| ≥ |K||K°| for all bodies. For n ≥ n₀ only bodies with |K||K°| > (1−C₀(log n)²/n)κ_n² are left; near ellipsoids it is proved for fixed n (`targets/volume-product-intersection-body/AUDIT.md`), but in a neighbourhood that is not explicit in n.

## 7. Independence and limits

- The recorder is the hostile auditor. Earlier on the same day he had written the blind reconstruction A2 of the local theorem in `targets/volume-product-intersection-body`.
- Reader A had audited that local theorem on the same day (disclosed in the report). Reader B saw in a web search one line on N112 from an older public copy of this collection; it does not concern these theorems (disclosed in the report).
- The proofs of the cited theorems were not checked, only their statements (Klartag; Carbery–Wright, Theorem 8 by the auditor, Theorem 1 by reader B).
- Numerical tests (evidence only): `code_audit_A/`, `code_blind_A/`, `code_blind_B/`, `code_A/`; bodies in dimensions up to 300. The auditor and reader B each met an apparent counterexample to an intermediate inequality; in all cases the cause was a quadrature or an expansion in the test program that was too coarse, and exact or refined computation removed it (`audit_hostile_A.md`, Section 4, no. 5; `code_blind_B/revolution.txt`).

## 8. Recorded

22 December 2026, 12:05 PT. Sheet N112: new subsection "All sufficiently high dimensions" at the beginning of "Our progress" (theorem, outline of the proof in five steps, checks, credits); head, "Previous results", items (iii) and "Still open" brought up to date; items (i)–(xi) keep their numbers; three new references; `problem.tex` md5 3ea72bf262a149bb61f8c2e0da649ced, 11 pages. `catalog/openness/D_convex.md` (one line), `/tmp/coord/log/N112.md`, `/tmp/coord/progress/N112.md`, `/tmp/coord/yaml/N112.yaml`.

*Outdated, not changed:* `paper/busemann-petty-5/main.tex`, l. 52, 1350, 1352, and `paper/busemann-petty-revolution/main.tex`, Section "What stays open" (l. 123 ff.): both say that the fifth problem is open without symmetry; this is now true only for 3 ≤ n < n₀.

## 9. Part A2: the eighth problem in high dimensions (N113)

### 9.1. Files

| file | md5 |
|---|---|
| `constructor_A2.md` | audited 7ceb5cd33c77326a36a8f3374988b6b3; with errata 0d6522a2cadeb543b926f97616f755de |
| `audit_hostile_A2.md` | 39bfddce7357e253d39a8d985d4a91de |
| `blind_statements_A2.md` | f921135e07a16b8e1c092bca7be81b5b |
| `blind_hints_A2.md` (not opened by the blind reconstruction) | 844c439f4f8eab011669ad27d404d695 |
| `blind_reconstruction_A2.md` | final version, 12:27 PT: d36a431d7204eda3870587472bd04fe4; first version, 12:20 PT: c2caa2299e6a08b5b89763d9b9c75a06 |

### 9.2. Verdicts

- **Hostile audit A2** (11:40–11:59 PT; the auditor had no earlier part in N112 or N113): Theorem 3 VALID; also all statements of `constructor_A.md` on which it rests, read independently of the audit of part A. No gap, no mathematical fix; remarks on wording (errata 1–5 of `constructor_A2.md`).
- **Blind reconstruction A2** (level 1, first version 12:20 PT, final 12:27 PT): Theorem 3 VALID, with an own complete proof. The reader was allowed to use the statements and the six hints of part A (the fifth problem), and says what he took from them: the position, the kernel of a gradient energy, and the pair of boundary points in the energy inequality; all this is proved in the report. The hints of part A2 were not opened, and no statement of part A is used as a black box.
- **A gap in the first version of the blind proof, repaired by its author.** The lemma on the position compared the covariance of K with a multiple of the identity by means of disjoint triples of large eigenvalues, and there need not be any if only one or two eigenvalues are large. The final version has a new proof: it starts from the isotropic position and shows, with Klartag's bound, that the maximum of E\|e^H X\|^(−1) over the symmetric H with trace 0 and Hilbert–Schmidt norm at most 1 is not on the boundary. The constructor's proof of his Lemma 1 (`constructor_A.md`) does not have this gap: (2.3) there covers bodies with few large eigenvalues.
- **Third reading** (recorder of N113, until 12:30 PT; he had no part in this folder before). `constructor_A2.md` was read completely. Every step of the blind proof was derived again, in particular the coefficients of the kernel in Lemma 4 (also checked in exact arithmetic for n = 10, 11, 17, 60), the bodies conv(K∪tM) and the integration over t in Lemma 7, the splitting f_s + f_L, and the powers of n in Lemma 8. *I read the first version and did not notice the gap.* I then compared the final version with it and checked the new position lemma line by line (the inequality e^(2h)−1−2h ≥ h² on [−1,1], the second order Taylor bound, the two error terms, both o(1/n), and the variation at an interior maximum): correct. Apart from this lemma only numbers, remarks, tests and literature were changed. I also checked Lemma 1 of `constructor_A.md` for the case of few large eigenvalues: correct.

### 9.3. The two proofs

| | constructor | blind reconstruction |
|---|---|---|
| position | E\|TX\|^(−1) maximal on SL(n), so r₂ = 0 | the same functional, maximal in a small neighbourhood of the isotropic position |
| size of the deviation | S = E\|∇G\|², b = E log(h_M/ρ_M) | ‖ΔG‖², m = nE D + n²E(log G)² |
| use of the equation | Minkowski's inequality for K and M = const·(IK)°, a precise form of Hölder's inequality | Minkowski's inequality for K and all bodies conv(K∪tM), t near 1 |
| K close to a ball | in volume, by the Blaschke–Santaló inequality for K°∩B; then δ ≤ n^(−19) | ρ_K^n = b₀(1+f_s+f_L) with ‖f_s‖₂² + ‖f_L‖₁ ≤ Cm |
| far points of K | upper bound for h_K by subharmonicity | f_L ≥ 0 is estimated by the positive kernel and by Carbery–Wright |
| end | S ≤ (C/n)S | ‖ΔG‖² ≤ (C/n)‖ΔG‖², in one step |

**Deep inputs of both proofs** (as in part A): Klartag's bound C log n for the Poincaré constant of isotropic log-concave measures (2023), and the inequality of Carbery and Wright for polynomials on convex bodies (2001). Any bound o(n^(1/4)) for the Poincaré constant is enough. Also used: the inequalities of Blaschke–Santaló and Minkowski, Busemann's theorem, Minkowski's uniqueness theorem, Borell's lemma, Gaussian hypercontractivity, Funk–Hecke; the constructor also uses Alexandrov's theorem on second derivatives. The number n₀ depends on the constants in these theorems and is not computed.

### 9.4. Known and new

- *Known:* near the ball (Alfonseca, Nazarov, Ryabogin and Yaskin 2021); for solutions |IK||(IK)°| ≤ |K||K°| in substance (Lutwak 1986, Ivaki 2020); bodies with the symmetry O(p)×O(q), n = 3 and n = 4 (this project).
- *New as far as we can tell:* Theorem 3 (searches: `audit_hostile_A2.md`, Section 7; `../volume-product-intersection-body/AUDIT.md`, Section 5).

### 9.5. What stays open

Problem 8 for 5 ≤ n < n₀, for bodies that are not linear images of bodies invariant under some O(p)×O(q). No value of n₀ is known.

### 9.6. Recorded

22 December 2026, 12:29 PT. Sheet N113: new subsection "All sufficiently high dimensions" (Theorem 3, outline of the second proof in four steps, how it was checked), head, credits and "Still open" brought up to date, two new references; 12 pages. Sheet N112: one sentence in item (viii) (Problem 8), so its `problem.tex` no longer has the md5 of Section 8. `catalog/openness/D_convex.md` (one line), `/tmp/coord/log/N113.md`, `/tmp/coord/progress/N113.md`, `/tmp/coord/yaml/N113.yaml`.

**Note (22 December 2026, 16:54 PT), credits and present state.** That Problems 5 and 8 have a positive answer for all n ≥ n₀ was stated before, with proposed proofs, by A. Vázquez (public repository https://github.com/aadrianvv/kiwi-math-slopdrop, 14 December 2026: `busemann-petty-fifth/HIGH.md`, commit b856d444f, 06:48 PT; `busemann-petty-eighth/HIGH.md`, commit 1c738215a, 07:02 PT); `busemann-petty-second/GENERAL.md`, commit 294d946f1, 07:00 PT, has the bound for |IK||(IK)°| with the larger error term C n^(−1/16) log n. These texts are unrefereed and were not checked by this project; they became known here only after the results of this file had been recorded. So "new as far as we can tell" stays only for the error term (log n)²/n, the inequality between the two deficits and the explicit neighbourhoods. State of the problems now: Problem 5 is open for n = 3, 4 and 13 ≤ n < n₀, Problem 8 for 7 ≤ n < n₀.

## Dated note, 2026-12-29 11:36 PT
Problem 8 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41857v1 (submitted on 24 December 2026, 23:01 PT; unrefereed), Theorem 1.1. Two readers of this project checked the whole proof independently (`catalog/recheck/deep_check_N113_all_n_A.md`, `catalog/recheck/deep_check_N113_all_n_B.md`): no gap. The range that the results of this record leave open is settled there; the results of this record are earlier (22 December), with other proofs, and they stay valid. N113 is now listed as solved in the literature.

## Dated note, 2026-12-30 05:37 PT
Problem 5 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41854v1 (submitted on 24 December 2026, 23:00 PT; unrefereed; computer-assisted), Theorem 1.1. Two readers of this project checked the proof independently, repaired one wrong constant (90 ≤ n ≤ 164) and, because the data of the computer tests are not public, the project proved n = 3, 4 and n ≥ 14 again with own certificates (`catalog/recheck/deep_check_N112_A.md`, `catalog/recheck/deep_check_N112_B.md`, `catalog/recheck/code_deep_check_N112_A/`). The theorem of this record for n ≥ n₀ (22 December) is earlier, with another proof, and stays valid. The inequality between the two deficits, the stability statement and the explicit neighbourhood are not contained in that preprint, as far as we know. N112 is now listed as solved in the literature.
