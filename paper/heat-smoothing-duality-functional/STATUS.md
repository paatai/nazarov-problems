Curated by Paata Ivanisvili

# STATUS: paper/heat-smoothing-duality-functional

**Status: DRAFT, paper audit pending**

"An entropy inequality for the Schrödinger group and a duality functional for heat smoothing". Version 0.9, 30 December 2026, 11:58 PT. Problem N213 (stays PARTIAL). Target `targets/heat-smoothing-7P`.

| | |
|---|---|
| Pages | 10, 17 references, `amsart` |
| `main.tex` | md5 `911870d52b2502d7726788d02f530c05` |
| `main.pdf` | md5 `bdcba642a39b447eae0d7acf4216594f` (contains a time stamp, changes with every build) |
| Sources | `targets/heat-smoothing-7P/constructor_P_v2.md` md5 `be00c43ec99715d3ec3c854322b0abd4`; `audit_hostile_P.md` md5 `897554aa21831d653c8ce6da8f12ed39`; `blind_reconstruction_P.md` md5 `8ee06515a476d0dc26d293fe240b06ce` |

## Results
1. Theorem 1.1. For ‖R‖₂ = 1 the mean of the entropy S_τ of |e^{iτΔ}R|² with the weight σ/(π(σ²+τ²)) is at most S_0 + n log(1+4σ‖∇R‖₂²/n); equality for centred real Gaussians. Theorem 1.2: the Wehrl entropy, as a function of the complex width z of the coherent states, plus (n/2)log Re z is superharmonic. Corollary 1.3: the form in Gauss space.
2. Theorem 1.4. The functional M_f of p > 2 on the cube, whose convexity would imply the heat smoothing conjecture with the best constant 2/p: convex for f ≥ 0; M_f″(0) ≥ 0; not convex for f = x_1⋯x_m for every p > 2 and large m (p = 4: m = 6); for these f no exponential decay with a fixed rate.
3. Proposition 1.5. A weak decay of M_f is equivalent to the conjecture.

**What stays open:** the conjecture for every p > 2, and inequality (1.5).

## What is new for the auditors
Passed the hostile audit and the blind reconstruction of the target: Theorem 1.1, Corollary 1.3 (as Prop. 4.A of the blind report), Proposition 3.2, Theorem 1.4(a), (b), (c).
**Read by fewer readers; please derive again:**
- Lemma 2.4 (upper bound on the real axis): new arrangement by the integrator (a mixture of both proofs); it replaces the entropy power inequality.
- Theorem 1.2 with its constants, Section 2.6 (change of variables for complex width): integrator.
- Section 2.7: derivation of Corollary 1.3 from Theorem 1.1: integrator (the blind reader has the direct proof).
- Theorem 1.4(d), Section 3.6: hostile auditor, derived again by the integrator.
- Proposition 1.5, Section 3.2: hostile auditor, derived again by the integrator.
- L_m → ∞ in Proposition 3.6 (dominated convergence): integrator; the blind reader used Darboux' method.
- Remark 3.3 ((1.5) is true in Gauss space): integrator; it uses Theorem 1.1(b) of `paper/heat-smoothing-gauss-space`.

Points to attack: exchange of limits ε → 0 in Lemmas 2.2 to 2.4, in particular near σ = 0; the minimum principle in Lemma 2.3; the approximation at the end of Sections 2.5 and 2.6; uniqueness of the maximizing pair in Proposition 3.5; signs in (3.4) for m ≡ 2 mod 4; credits for Theorems 1.1 and 1.2.

## Sources
Opened: arXiv versions of Frank and of Garbaczewski; abstract pages of Lieb, Carlen, Costa, Grabowski 1981. The papers of Wehrl, Hirschman, Beckner, Gross and Grabowski 1986 were not opened; their data were compared with the Crossref data base. The entries for Mendel–Naor, Heilman–Mossel–Oleszkiewicz, Heilman–Ivanisvili and Cortooms are those of `paper/heat-smoothing-gauss-space` (final).

Numerical checks: `targets/heat-smoothing-7P/code_integrator/` (no proof uses them; the values L_m in Section 3.5 come from `table_L.py`, rational arithmetic).

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.
