Curated by Paata Ivanisvili

# AUDIT — target `leja-complex-3` (problem N162; December 2026, PT)

**Subject.** N162 asks for polynomial growth of the Lebesgue constants Λ_n of Leja and τ-Leja sequences on uniformly perfect compact sets K ⊂ ℂ (after Andrievskii–Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607). For general K the best bound is Λ_n ≤ exp(C√n log n) (`targets/leja-complex-2`). This target contains what can be said for general K about most of the fundamental Lagrange polynomials L_{k,n}, and about the nodal polynomials w_n off K.

## Verdict (22 December 2026, 01:30 PT): VERIFIED — N162 stays PARTIAL, and the main question stays open
Notation: c = cap K, M_n = log(‖w_n‖_K/c^n), g the Green function. (H): g(z) ≤ A·dist(z,K)^b if dist(z,K) ≤ 1. Every uniformly perfect K satisfies (H). Constants depend only on A, b, τ, c.
1. **Theorem D.** Under (H), for every τ-Leja sequence: the geometric mean G_n of ‖L_{k,n}‖_K over k < n satisfies n^{−C}e^{M_n} ≤ G_n ≤ n^C e^{M_n} ≤ exp(C log² n) for every n ≥ 2 (the lower bound was added in the two checks); the mean over n ≤ N of its logarithm is at most C log N; for ε ∈ (0,1) and N ≥ 2, all but εN² of the pairs k < n ≤ N satisfy ‖L_{k,n}‖_K ≤ N^{C/ε}.
2. **Theorem E.** Under (H), log|w_n| = n(g + log c) + O(log² n) uniformly on compact subsets of the unbounded component of ℂ∖K; Σ_{j<n}x_j^m = n∫t^m dμ + O(log² n) for every fixed m; a statement on potentials of measures λ with |λ| ≤ Bμ.
3. **Proposition F.** Under (H), polynomial growth of Λ_n is equivalent to |w_n'(x_k)| ≥ n^{−C}‖w_n‖_K for all n ≥ 2 and k < n, and it implies ‖w_n‖_K ≤ c^n n^C.

**What this does not give.** No new bound for Λ_n, for any K or n: a bound for a mean over k does not bound the maximum.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 0d591730c0c7c94a93d67f59f37d445b (audited); 99d81bdc9ee8a1792cd14c28ce4c4780 (now) | Theorems D, E, Proposition F with proofs. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 9a6a77c793b63156b0f9b91e8110c622 | hostile audit, fixes F1–F4, accepted wording |
| `blind_statements_A.md` | 9f4c08e4127d46517ec313021c4384c6 | statements given to the blind reader |
| `blind_reconstruction_A.md` | ff220d46203512d00dc9f9c2970a0124 | D, E, F, level 1, own complete proofs |
| `NOTE.md`, `SKETCH.md` | — | the obstruction and the list of open cases (not part of the claims; the auditor re-derived (2.1)–(2.3) and (2.5)(ii) of `NOTE.md`, the other items were not checked) |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical checks (evidence only; no proof depends on them).

## Checks
- **Hostile audit A** (22 December, 01:00–01:13 PT; final before the blind file was opened): D, E, F VALID, every line checked; no lossy step in the summation over n; the number of components of K plays no role.
- **Blind reconstruction A** (level 1; proofs on file 01:12 PT, final with literature 01:27 PT): D, E, F VALID, own complete proofs, no correction that affects a claim. Two new points: a proof of ‖w_n‖_K ≤ c^n exp(C log² n) by averages over windows that end at n, shorter than both earlier proofs and without diam K; and |log G_n − M_n| ≤ C log n.
- **The two-sided bound for G_n** was not among the claims. It has two different proofs by two readers: the auditor's ((R1) in `audit_hostile_A.md`, Section 4, on file 01:12 PT) and the blind reader's ((4.1), (4.2), in the final version; the version of 01:13 PT did not have the lower bound, and I do not know whether the blind reader had been told the statement). The sheet has the blind reader's proof of the lower bound, which does not use diam K.
- **Third reading** (recorder, 22 December): I checked Sections 1–6 of the blind reconstruction step by step, before writing the sheet; no error. The proof of this result on the sheet (item (d) since 01:42 PT) is complete.

## Fixes of the audit
F1 (credit: product formula, Pouchol 2026, (12)), F2 (E.1 is Theorem C of `leja-complex-2` inserted in Siciak 1967, (2.12); power sums with a weaker error: Pritsker 2011, Corollary 2.5), F3 (no new bound for Λ_n; said in every text). Listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet.
F4 (recommended: the two-sided form) is applied on the sheet.

## Known and new
- *Known.* The product formula Π_k|w_n'(x_k)| = Π_j|w_j(x_j)|² (classical; for values of the L_{k,n} in Pouchol 2026); Harnack's inequality for Leja-type polynomials (Siciak 1967); error O(√n log n) off K for Leja points (Pritsker 2011); on the disc with τ = 1 and a start on the circle all ‖L_{k,n}‖_K are bounded, and most are close to 1 for n = 2^p − 1 (Irigoyen 2017).
- *Context.* Small discrete energy of the nodes alone cannot give more than ‖w_n‖_K ≤ c^n exp(C√(n log n)) (Pritsker 2011, Example 2.8); so the τ-Leja property has to be used in all windows. Where Λ_n is polynomial (line, circle, disc), M_n = O(log n) and G_n is polynomial for all n.
- *New as far as we can tell:* Theorem D as a statement, and the rate in Theorem E. Weight: corollaries of the bound ‖w_n‖_K ≤ c^n exp(C log² n) of `leja-complex-2`.

## What stays open
Polynomial growth of Λ_n for general uniformly perfect K ⊂ ℂ; Λ_n ≤ exp(C log^C n) for these K; ‖w_n‖_K ≤ c^n n^C for these K, which is necessary for polynomial growth of Λ_n.

## Record
Sheet N162 (letters of the version of 01:42 PT, in which the result of `targets/leja-smooth-curves` is item (a)): new result (d) with proof, a paragraph on Leja polynomials off K, "Still open" completed, head line; the proof of the norm bound in (c) is replaced by the shorter one of the blind reader (averages over windows that end at n; checked by the recorder); the constant in (c) no longer depends on diam K. Progress partial and literature status PARTIALLY SOLVED are unchanged. Openness file `catalog/openness/E2_approx_fourier.md` (P129-Q1), index entry N162. No statement in an earlier paper of the project becomes outdated by this target.
