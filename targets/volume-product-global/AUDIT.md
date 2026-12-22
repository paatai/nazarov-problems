Curated by Paata Ivanisvili

# AUDIT: target `volume-product-global` (N112 = the fifth Busemann–Petty problem in high dimensions; 22 December 2026, PT)

**Result on record.** There are absolute constants n₀ and C₀ such that for every n ≥ n₀:
- **Theorem 1.** Every origin-symmetric convex body K ⊂ ℝⁿ for which h_K(u)·|K∩u^⊥| does not depend on u is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed.
- **Theorem 2.** |IK||(IK)°| ≥ (1−C₀(log n)²/n)·κ_n² for every origin-symmetric convex body K ⊂ ℝⁿ.

n₀ is not computed. **N112 stays partial:** open for 3 ≤ n < n₀.

*Not recorded here:* `constructor_A2.md` (the eighth problem in high dimensions, N113) with its statements, hints and audits. It is in checks.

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
