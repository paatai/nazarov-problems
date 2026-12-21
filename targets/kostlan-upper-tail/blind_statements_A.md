# Blind reconstruction A — statements-only brief (target `kostlan-upper-tail`, problem N095(b), upper tail)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute the claims below
independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex` (items (1)–(8) of "Our progress" are verified);
- the verified files behind those items, which you may cite by section after checking that their hypotheses hold in
  your setting:
  - `targets/nodal-concentration-bf/` (the Bargmann–Fock field: the lower tail, the upper tail at speed R (item (5)), large
    components at speed R² (item (6)), the conditional route through Lemma U (item (4)); constructors, audits, blind
    reconstructions);
  - `targets/kostlan-lower-tail/` (Kostlan's ensemble: the white-noise representation, the finite-range cut-off, charts,
    cells, the uniform Bulinskaya estimate and the Bargmann–Fock coupling behind item (8));
- the literature, in particular NS16 (arXiv:1507.02017), Basu–Dembo–Feldheim–Zeitouni (BDFZ20), Diatta–Lerario
  (arXiv:1812.10137), Gayet–Welschinger, Ancona (arXiv:2009.11951), Aguirre–Nguyen–Wang (arXiv:2402.08773), Fulton's
  *Intersection Theory*, and anything else in print.

**Forbidden:**
- every other file in `targets/kostlan-upper-tail/` (constructor report, code, audits);
- `targets/analytic-upper-tail/` (a related target running in parallel);
- `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history
  (`git log`, `git show`) of these files and of `targets/kostlan-upper-tail/`.

Write only `targets/kostlan-upper-tail/blind_reconstruction_A.md` and code in `targets/kostlan-upper-tail/code_blind_A/`.

## Setting
Let m ≥ 2. Kostlan's ensemble f_n on 𝕊^m is f_n(x) = Σ_{|α|=n} (n!/α!)^{1/2} ξ_α x^α with i.i.d. N(0,1) coefficients, so that
E f_n(x) f_n(y) = (x·y)^n. N(f_n) is the number of connected components of Z(f_n) = {x ∈ 𝕊^m : f_n(x) = 0}. ν = ν_BF is the
Nazarov–Sodin constant of the Bargmann–Fock field on ℝ^m (covariance e^{−|x−y|²/2}), and V_n = vol(𝕊^m) n^{m/2}, so that
E N(f_n) = (ν + o(1)) V_n. For δ > 0, N^{≥δ}(f_n) is the number of components of Z(f_n) of geodesic diameter at least δ/√n.
The lower tail P{N(f_n) < (ν − ε)V_n} ≤ Ce^{−cn^{m/2}} is verified (sheet item (8)); the sheet lists the upper tail for
Kostlan's ensemble at any exponential speed as open.

## Claims
In each claim, ε > 0 and δ ∈ (0, 1] are fixed, and c > 0, C < ∞ depend only on m, ε (and δ).
- **U1 (m = 2, the upper tail at speed √n).** P{N(f_n) > (ν + ε) 4πn} ≤ C e^{−c√n} for all n ≥ 1. With item (8), this gives
  two-sided concentration P{|N(f_n) − ν4πn| > ε4πn} ≤ Ce^{−c√n}.
- **U2 (m = 2, large components at full speed).** P{N^{≥δ}(f_n) > (ν + ε) 4πn} ≤ C e^{−cn} for all n ≥ 1.
- **U3 (every m ≥ 2, the upper tail at speed √n).** P{N(f_n) > (ν + ε) V_n} ≤ C e^{−c√n} for all n ≥ 1.
- **U4 (m ≥ 3, large components at a reduced speed).** P{N^{≥δ}(f_n) > (ν + ε) V_n} ≤ C exp(−c n^{m/(2(m−1))}) for all
  n ≥ 1 (for m = 3, speed n^{3/4}).
- **U5 (novelty).** No exponential or stretched-exponential upper-tail bound for N(f_n) near ν V_n was previously known for
  m ≥ 2 (the rarefaction results of Gayet–Welschinger, Diatta–Lerario and Ancona concern counts of the order of the maximal
  count). Report KNOWN (citation) or NEW AS FAR AS WE CAN TELL (searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (the
  precise missing step). Record that this is a level-1 reconstruction. Priority order: U1 and U2, then U3, then U4. If a
  claim does not close after a serious attempt, say exactly which lemma you are missing; the coordinator may then give
  level-2 statements.
- If you transplant a step from the verified Bargmann–Fock proofs, state exactly which statement you use and what replaces
  stationarity and the planar geometry here: uniformity in n of every local estimate (in suitable charts), the antipodal
  symmetry f_n(−x) = (−1)^n f_n(x), the analytic continuation of f_n and bounds for its complexified covariance, and, for
  m ≥ 3, any higher-dimensional replacement of a planar counting step.
- Constants are not to be chased.
- A literature check for U5.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`, files < 1 MB).
