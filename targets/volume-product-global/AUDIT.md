Curated by Paata Ivanisvili

# AUDIT: target `volume-product-global` (the fifth and the eighth Busemann–Petty problem in high dimensions, N112 and N113; 22 December 2026, PT)

**Results on record.** Part A (Sections 1–8, N112): there are absolute constants n₀ and C₀ such that for every n ≥ n₀:
- **Theorem 1.** Every origin-symmetric convex body K ⊂ ℝⁿ for which h_K(u)·|K∩u^⊥| does not depend on u is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed.
- **Theorem 2.** |IK||(IK)°| ≥ (1−C₀(log n)²/n)·κ_n² for every origin-symmetric convex body K ⊂ ℝⁿ.

n₀ is not computed. **N112 stays partial:** open for 3 ≤ n < n₀.

Part A2 (Section 9, N113): there is an absolute constant n₀ such that for every n ≥ n₀:
- **Theorem 3.** Every origin-symmetric convex body K ⊂ ℝⁿ whose surface area measure has the density C·|K∩u^⊥|^{n+1} is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed.

**N113 stays partial:** open for 5 ≤ n < n₀ (n = 3 and n = 4: `../volume-product-intersection-body/AUDIT.md`, `../busemann-petty-8-small-n/AUDIT.md`).

*Not recorded here:* `constructor_A3.md` with its statements, hints and checks (a stronger inequality). It is in checks.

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
