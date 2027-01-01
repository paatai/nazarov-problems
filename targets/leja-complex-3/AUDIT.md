Curated by Paata Ivanisvili

# AUDIT — target `leja-complex-3` (problem N162; December 2026, PT)

This target has two results. **Part A2** (22 December, 05:30 PT): a Key Lemma on convex arcs with corners, and polynomial Lebesgue constants on their subsets. **Part A** (22 December, 01:30 PT): most of the fundamental polynomials for general K. N162 stays PARTIAL.

---

# Part A2. Convex arcs of small turning, corners allowed

## Verdict (22 December 2026, 05:30 PT): VERIFIED for turning at most arctan(1/6); the form for turning at most π/4, which is on the sheet, has one proof and one check (see "Evidence")
A *convex arc of turning at most θ* is, up to a rigid motion, the graph of a convex function on a compact interval whose chord directions lie in an interval of length at most θ. I_τ is the quotient of Andrievskii–Nazarov, (3.1).
1. **Key Lemma.** Let 0 < Δ ≤ D. If x_0, …, x_q lie on such an arc, x_j ≠ x_0, |x_j−x_0| ≤ D for 1 ≤ j ≤ q and |x_j−x_0| ≥ Δ for 1 ≤ j ≤ q−1, then I_τ is at most a power of D/Δ:
   - turning ≤ arctan(1/6): I_τ ≤ C_0τ^{−3}(D/Δ)^{C_0+15 log(1/τ)} with an absolute constant C_0 (`constructor_A2.md`);
   - turning ≤ π/4: I_τ ≤ 4τ^{−2}(D/Δ)^{7.52+15 log(1/τ)} (`blind_reconstruction_A2.md`). This contains the first form.
2. **Lebesgue constants.** For regular compact K on such an arc, every τ-Leja sequence of K, every starting point, n ≥ 2, δ > 0: Λ_n ≤ 4nτ^{−2}[diam(K)e^{nG(δ)}/(τδ)]^{8+15 log(1/τ)}. If K is uniformly perfect: Λ_n ≤ Cn^C and |w_n'(x_k)| ≥ ‖w_n‖_K/(Cn^C), C = C(K,τ).
3. **Examples.** [e^{iβ},0] ∪ [0,1] and 𝒞 ∪ e^{iβ}𝒞 (𝒞 the middle-third Cantor set) with π−β at most the allowed turning; uniformly perfect subsets of convex polygonal arcs, and of arcs with a dense set of corners.

**What this does not give.** Nothing for larger turning, in particular not for closed curves with corners (the boundary of a square), and nothing for general uniformly perfect K. "Sets with corners" without "convex arc of turning at most π/4" would be an overstatement.

## Evidence
| Statement | Proofs | Checks |
|---|---|---|
| turning ≤ arctan(1/6) | two independent ones: `constructor_A2.md`; `blind_reconstruction_A2.md` (level 1) | hostile audit of the first proof, line by line; three independent programs |
| turning ≤ π/4 | one: `blind_reconstruction_A2.md`, Sections 0–5 | read line by line by the recorder, who is also the hostile auditor; own numerical test `code_audit_A2/stronger_form_check.py`. **There is no second independent proof.** A further independent reading would be useful; the proof is complete on the sheet (one page) *(Added on 31 December 2026: there have been two further readings, line by line, by the two auditors of `paper/leja-plane`, where it is Theorem 2: complete and correct)* |

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A2.md` | a069774fa8d819722de7a6246a197673 (05:04 PT); ab11e6fcf3e3bd4b017bb7a41549a819 (05:07 PT, frozen; audited); 4eb2e9d87dc4b8b0fdfd2a0cfd2285ca (now) | Theorems A, B, Corollary with proofs. Since the audit only the section "Errata after the audit" was added at the end |
| `audit_hostile_A2.md` | 4644b3436a4f9fb6ddee1c3a15f87eff | hostile audit, fixes F1–F5, accepted wording (for turning ≤ arctan(1/6)) |
| `blind_statements_A2.md` | d0dd8389f5cd64f0a585fe8bc44dbe6c | statements given to the blind reader |
| `blind_reconstruction_A2.md` | 25d72eb5d93ceed82cbd1cd7840e4bdd | own complete proofs, stronger form |

`code_A2/`, `code_audit_A2/`, `code_blind_A2/`: numerical checks (evidence only).

## Checks
- **Hostile audit A2** (05:02–05:20 PT; final before a blind file was opened): all claims VALID. The step named as weakest by the constructor, Lemma 2(i), case A, is right and has a margin. The constructor replaced the file during the audit (05:07 PT); the two versions differ only in the wording of the proof of Lemma 0, in two lines of the Corollary and in remarks; every changed passage was checked.
- **Blind reconstruction A2** (level 1; final 05:15 PT): all claims VALID, own complete proofs, no correction. Different weights (distances to x_0 instead of abscissas along a supporting line); the comparison inequality follows from the concavity of log|x−p| on the segment between the two references and from |x−Z| ≤ |x| for the foot Z of the bisector. The reader discloses that he had printed the first part of the sheet N162 in an earlier task and used nothing from it.
- **Third reading** (recorder, 05:20–05:30 PT): Sections 0–5 of the blind reconstruction step by step; no error. In particular: 1/e < 2.76·2/15; e^{e^{2/15}}·0.217 < 1; the concavity needs the angle π/4 exactly, and the inequality is false beyond it (numerically positive at 0.26π); T ≤ (D/Δ)² also if x_q is closer to x_0 than all other points; at most 1 + 15 log(D/Δ) changes of the reference.

## Fixes of the audit
F1 (credit: random formulation of the switching argument, Pouchol 2026, Section 3.1), F2 (scope of a sentence), F3 (a remark), F4 (sheet text), F5 (a number in the description of a script): listed in `constructor_A2.md`, "Errata after the audit"; F1, F2 and F4 are applied on the sheet.

## Known and new
- *Known.* The scheme: switching strategy, averaging over the choices, reduction of Λ_n to I_τ, separation of the nodes (Andrievskii–Nazarov 2022); random formulation (Pouchol 2026). Subexponential growth for all nonpolar K (Totik 2023; piecewise C² outer boundaries: Taylor–Totik 2010).
- *New as far as we can tell.* The inequality for two references and points in convex position; polynomial growth for Leja sequences on sets with corners. Nearest result: numerical values of order log² n for other nodes on an arc of two segments (Chui–Zhong 2021).

## What stays open
Larger turning (bent segments with 0 < β < 3π/4, the boundary of a square), cusps, general uniformly perfect K. For larger turning the inequality for two references fails; whether the Key Lemma or polynomial growth fails is not known. `NOTE.md` is partly outdated: Section 3, item 3 (small slopes: in convex position the first-order cost has a sign) and Section 4, items 3, 5 and 6 (each settled for convex arcs of turning at most π/4).

## Record
Sheet N162: new item (a) with complete proof; the older items are now (b)–(g); "Previous results", "Still open", "Audit records" and the head line adapted. Literature status PARTIALLY SOLVED and progress partial are unchanged. Openness file `catalog/openness/E2_approx_fourier.md` (P129-Q1), index entry N162.
Earlier paper: `paper/leja-complex/main.tex`, Problem 10.3 (lines 794–797: a Key Lemma for separated points on an analytic curve or arc, "We do not know whether it holds on a single analytic curve"), is answered positively for analytic convex arcs of turning at most π/4. The paper was not changed; the sheet says so.

---

# Part A. Most of the fundamental polynomials, general K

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
Sheet N162 (letters of the version of 01:42 PT; since 05:30 PT the result of this part is item (e)): new result (d) with proof, a paragraph on Leja polynomials off K, "Still open" completed, head line; the proof of the norm bound in (c) is replaced by the shorter one of the blind reader (averages over windows that end at n; checked by the recorder); the constant in (c) no longer depends on diam K. Progress partial and literature status PARTIALLY SOLVED are unchanged. Openness file `catalog/openness/E2_approx_fourier.md` (P129-Q1), index entry N162. No statement in an earlier paper of the project becomes outdated by this target.

**Added on 30 December 2026, 10:09 PT.** The general question for uniformly perfect K has the answer no (`targets/leja-general-2/constructor_A2_up.md`, Theorem 12). Record: `targets/leja-general-2/AUDIT_U.md`. For connected K it is open.
