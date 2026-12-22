Curated by Paata Ivanisvili

# Status — paper/leja-plane

**Status: draft 1, before the paper audits.** Written 22 December 2026, 06:28–06:41 PT.

- Title: "Lebesgue constants of Leja points in the plane: the disc, convex arcs and general compact sets", 15 pages, amsart.
- Problem N162 (after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2). Targets: `targets/leja-complex-2` (parts B, C and the disc for all τ) and `targets/leja-complex-3` (part A: most fundamental polynomials, criterion, asymptotics off K; part A2: convex arcs). A separate paper: `paper/leja-complex` (final, four audits) is not changed; it is cited as [9].
- md5 of `main.tex`: aaabc9fd8bd8e3ea91f68e2d02e72a20; of `main.pdf`: 2b60b2946150d2301450d566798f56ec.
- Build: pdflatex, three runs, TZ=America/Los_Angeles, in /tmp; no errors, warnings, undefined references or overfull boxes.

## Theorems
1. (disc) T ⊂ K ⊂ closed unit disc: Λ_n ≤ n^{C_τ} for every τ-Leja sequence, every τ ∈ (0,1], every starting point, nodes allowed inside.
2. (convex arcs, corners allowed, turning ≤ π/4) Key Lemma I_τ ≤ (4/τ²)(D/Δ)^{8+15 log(1/τ)}; Λ_n ≤ (4n/τ²)[diam(K)e^{nG(δ)}/(τδ)]^{8+15 log(1/τ)}; polynomial growth for uniformly perfect K.
3. (general K with Hölder continuous Green function) c^m ≤ ‖w_m‖ ≤ c^m exp(C log² m); Λ_n ≤ exp(C√n log n); C depends only on A, b, τ, c.
4. (same K) geometric mean of ‖L_{k,n}‖ over k < n equals ‖w_n‖/c^n up to factors n^{±C}; all but εN² pairs k < n ≤ N have ‖L_{k,n}‖ ≤ N^{C/ε}.
Propositions 5 (criterion for polynomial growth; necessary norm bound) and 6 (asymptotics off K, power sums); Proposition 7 is the main estimate for Theorem 1.

## Sources and which proof is used
| Statement | Proof in the paper | Source (md5) | Checks of the result |
|---|---|---|---|
| Theorem 1 | constructor's proof, Section 6 | `leja-complex-2/constructor_A.md` (cc7965a500fd99ddf66e74f697ae0e51) | hostile audit; blind reconstruction with a different proof |
| Theorem 2 | blind reader's proof (turning ≤ π/4) | `leja-complex-3/blind_reconstruction_A2.md` (25d72eb5d93ceed82cbd1cd7840e4bdd) | for turning ≤ arctan(1/6): two independent proofs; for ≤ π/4: this proof, read line by line by the recorder, and numerics |
| Theorem 3, norms | averages over windows that end at n | `leja-complex-3/blind_reconstruction_A.md` (ff220d46203512d00dc9f9c2970a0124), and the sheet | audit and blind reconstruction of `leja-complex-2` |
| Theorem 3, Λ_n | circles instead of points, Cauchy–Schwarz for the energy | `leja-complex-2/blind_reconstruction_A.md` (93766e237884f3a62dfe7ec1405c844e), and the sheet | audit and blind reconstruction of `leja-complex-2` |
| Theorem 4 | constructor's proof with the two-sided form of the audit | `leja-complex-3/constructor_A.md` (99d81bdc9ee8a1792cd14c28ce4c4780) | audit and blind reconstruction of `leja-complex-3` |
| Propositions 5, 6 | constructor's proofs; for 6 the shorter proof by Harnack's inequality (audit, F2) | same | same |

Sheet N162 (md5 786ca3c540c7d25bc2836cabdd7e9264) was used for wording and credits. The paper claims nothing beyond the sheet.

## Corrections from the checks that are included
- `leja-complex-2`, F1: both bounds in (5.7) are required for the same path, and Section 5.7 proves both. F2: (b) in Section 5.1 treats m = 0 and uses ℓ > 0 only for τ < 1. F3: credits to Pritsker, Steinerberger, Białas-Cież–Calvi.
- `leja-complex-3`, part A: F1 (credit for the product formula, Pouchol (12)), F2 (Harnack; power sums known with a weaker error), F3 (no new bound for Λ_n from Theorem 4, said after the theorem). Part A2: F1 (the averaging over choices is from [AN]; Section 1.4), F2–F4 in the wording of the limits.

## Deviations from the sources
- Section 5.6: the states are written [q] and [−a,b] (in the report S(c), P(−a,b)), to avoid a clash with the polynomial P. (F6) is proved with the sharper bound y²/s².
- The proof of Theorem 1 uses n^{−4} for the cut-off in the sum over interior nodes, as in the report.
- Section 4 has its own proof of the reduction to I_τ (Lemma 4.1), also for k = 0.

## Not in the paper
- The theorem for sets whose outer boundary is a finite union of disjoint smooth curves and arcs (`targets/leja-smooth-curves`). The list of open questions therefore names only sets that are open according to the sheet, and says nothing about smooth boundaries.
- Anything on larger turning, corners of closed curves, cusps, general uniformly perfect K beyond Theorems 3 and 4.

## What a referee should check first
1. Lemma 4.3, case |x| > |Q| (concavity needs turning ≤ π/4; convexity enters through (4.1)), and in Section 4.3 the law of the reference point after a change of the pair.
2. (3.3) ⇒ (1.6): the recursion for the means over windows that end at n.
3. Lemma 5.4 (sum of the comparison function over kept nodes), case a > 512b, and Section 5.7 (expectation = cost; both bounds in (5.7) for one path).
4. Section 5.8, Case 2: the density 2/h < 2n³ and the sum over interior nodes.
5. The citations of [AN] (Elementary Inequality 1, Lemma 1), Saff–Totik Lemma I.1.8, Carleson–Totik Theorem 1.7 and pp. 562–563, Siciak (2.12), Pritsker Theorem 2.2 and Corollaries 2.3, 2.5.
