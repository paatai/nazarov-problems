Curated by Paata Ivanisvili

# STATUS: paper/heat-smoothing-duality-functional

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"An entropy inequality for the Schrödinger group and a duality functional for heat smoothing". Version 1.0, 30 December 2026, 12:50 PT. Problem N213 (stays PARTIAL). Target `targets/heat-smoothing-7P`.

| | |
|---|---|
| Pages | 11, 18 references, `amsart` |
| `main.tex` | md5 `4099c182acb35d0a607db049eba7df9a` |
| `main.pdf` | md5 `b089104f9602c29ae7c45edfea0ca5c2` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `bf430be6c1f5287a6eb821aa1d754f55`; fatal 0, major 0, minor 1, cosmetic 1 (programs: `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `d092f3ae9f10c2a5dd38f21db81f8247`; fatal 0, major 0, minor 1, cosmetic 0 |
| Sources | `targets/heat-smoothing-7P/constructor_P_v2.md` md5 `be00c43ec99715d3ec3c854322b0abd4`; `audit_hostile_P.md` md5 `897554aa21831d653c8ce6da8f12ed39`; `blind_reconstruction_P.md` md5 `8ee06515a476d0dc26d293fe240b06ce` |

Both auditors derived all statements again, also the parts that had fewer than two readers in version 0.9, and found no gap. No number of a theorem, lemma or equation has changed. Exact texts of all changes: `REVISIONS.md`. The merger is auditor 1.

## Results
1. Theorem 1.1. For ‖R‖₂ = 1 the mean of the entropy S_τ of |e^{iτΔ}R|² with the weight σ/(π(σ²+τ²)) is at most S_0 + n log(1+4σ‖∇R‖₂²/n); equality for R(x) = c·exp(−|x|²/4v), v > 0. Theorem 1.2: the Wehrl entropy, as a function of the complex width z of the coherent states, plus (n/2)log Re z is superharmonic. Corollary 1.3: the form in Gauss space.
2. Theorem 1.4. The functional M_f of p > 2 on the cube, whose convexity would imply the heat smoothing conjecture with the best constant 2/p: convex for f ≥ 0; M_f″(0) ≥ 0; not convex for f = x_1⋯x_m for every p > 2 and large m (p = 4: m = 6; p ≥ 6: all m ≥ 5); for these f no exponential decay with a fixed rate.
3. Proposition 1.5. A weak decay of M_f is equivalent to the conjecture.

**What stays open:** the conjecture for every p > 2, and inequality (1.5). Both auditors searched for a counterexample to (1.5) with programs (general functions on cubes of dimension at most 7, symmetric functions up to dimension 40; `code_audit1/search_SC_*.py`) and found none. This is numerical evidence only.

## The fixes
| Audit, issue | Kind | Place in version 1.0 |
|---|---|---|
| 1, issue 1 | minor | abstract and item 1 above: the case of equality in Theorem 1.1. The old wording ("centred real Gaussian functions") was false for n ≥ 2 if the variances differ. Theorem 1.1 itself was right |
| 2, F1 | minor, credit | Section 1.1, references: Bužek, Keitel and Knight (1995) for the entropy with squeezed states |
| 1, issue 2 | cosmetic | references [Gra81], [Gra86], [Weh79]: issue numbers |
| 2, O1 | optional | Theorem 1.4(c), end of Section 3.5: five variables are enough for every p ≥ 6 |
| 2, O2 | optional | abstract, Theorem 1.4(d), Section 3.6: all m, not only even m |
| 2, O3 | optional | Section 1.3: (1.5) would remove the logarithms from the main estimate of Cortooms |

**Small changes by the merger, consequences of O1:** Section 1.2, sentence on small dimensions: "for p = 4" stands at its beginning now, since the proof of (c) has two functions u. New paragraph at the end of Section 3.5: the first sentence, the words "with d = m", and the last sentence (M_f is not convex, by Proposition 3.2(a)).

**New statements, not in version 0.9:** Theorem 1.4(c) for p ≥ 6 and m ≥ 5; Theorem 1.4(d) for odd m; the last two sentences of Section 1.3. The proofs are by auditor 2; auditor 1 derived them again. Numerical check of the first one: `code_audit1/five_variables.py`.

**Not applied:**
- Audit 2, O4 (equality in Theorem 1.2 only for Gaussian functions if n = 1): the report has a sketch of the proof, not a complete proof.
- Audit 1, 4.1 (other centred real Gaussian functions give a strict inequality for n ≥ 2): not needed; the abstract and Theorem 1.1 name the functions with equality exactly.
- Audit 1, 4.2 (a word on the inequality of Stroock and Varopoulos): optional, only in one report; the paper has a complete proof of (3.1).

## Who read what
Target (hostile audit and blind reconstruction): Theorem 1.1, Corollary 1.3, Proposition 3.2, Theorem 1.4(a), (b), (c). Read by fewer than two readers before version 0.9, and now by both paper auditors: Lemma 2.4 in its new arrangement, Theorem 1.2 with its constants (Section 2.6), Section 2.7, Theorem 1.4(d) for even m, Proposition 1.5, L_m → ∞ in Proposition 3.6, Remark 3.3. Sources of every proof: table in `targets/heat-smoothing-7P/AUDIT.md`.

## Sources
Opened by the auditors: Cortooms (Theorems 1 and 5, estimate (3)), Mendel–Naor (Remark 5.5), Heilman–Mossel–Oleszkiewicz (Conjecture 1.1), Heilman–Ivanisvili (abstract), Garbaczewski, Bužek–Keitel–Knight (pages 2581–2589; the merger read pages 2582 and 2586), and the companion papers [GS] and [HSG]. Opened by the integrator: the arXiv version of Frank. Not opened: Beckner, Carlen, Costa, Grabowski, Gross, Hirschman, Lieb, Wehrl (of some only the abstract); no proof uses them, Costa's theorem only in Remark 2.5(2). The data of the journal papers were compared with the Crossref data base.

Numerical checks: `code_audit1/` and `targets/heat-smoothing-7P/code_integrator/` (no proof uses them; the values L_m in Section 3.5 come from `table_L.py`, rational arithmetic).

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## Earlier version
Version 0.9 (draft), 30 December 2026, 11:58 PT, 10 pages, 17 references, `main.tex` md5 `911870d52b2502d7726788d02f530c05`. This is the text that both auditors read.
