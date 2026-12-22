Curated by Paata Ivanisvili

# Hostile audit A3: constant projections, and constant maximal sections outside a set of small measure, in every dimension (N110)

**Object:** `constructor_A3.md`, md5 afbfba82b80d17f11e43f0edf3699b66; statements `blind_statements_A3.md`, md5 fadb015d61549e5ea2d67001f5ef7c96 (the same statements). Tuesday 22 December 2026, PT: start 12:07. FIRST VERSION; the final one follows by 13:05. My programs: `code_audit_A3/`.

## 1. Verdicts (first version)

| Claim | Validity |
|---|---|
| Proposition 10 (Theorem 2 of the second report for finitely many intervals) | **VALID** |
| Lemma 11 (d ≥ 7: solution of the second-order equation on finitely many intervals that fill [S₀,S₁] up to a set of small length) | **VALID** |
| Theorem 4 (every d ≥ 3: P_K constant, M_K = c₁ outside a set of measure < δ, for every c₁ in an interval (κ−δ′,κ)) | **VALID** |
| Theorem 5 (sections and projections of every dimension k, 2 ≤ k < n) | **VALID** |

No gap found. Every line of Sections 2–4 was checked. N110 stays partial; the bodies are bodies of revolution and not a step towards a counterexample.

*Evidence:* the algebra of Section 3 is exact for d = 7,…,16 (`algebra_check.py`); Step 1 of Lemma 11 for d = 7, computed exactly as in the text, gives Var g⁰(St) = 1/(1−S²) on [0.4,0.9] up to the discretization error, and the quantities that should be O(h^{1/2}) decrease at least at this rate (`step1_d7.py`); an example with d = 7 and W > 0, W < 0, W > 0 on three intervals, with bodies in ℝ⁷ for ε = 0.002, 0.001, 0.0005 (`example_d7.py`).

*Fixes so far:* wording only ("almost all directions" → "all directions outside a set of arbitrarily small measure"; the text for the sheet has to be adapted to the accepted text of `audit_hostile_A2.md`, Section 7).

*In work:* it seems that Section 3 can be replaced by a short argument which gives more: for every d ≥ 4 the quadratic term in the second-order equation has a positive kernel, so the solution with W > 0 exists on (0,1) in every dimension, and the good directions can be {a₀ ≤ |⟨u,e⟩| ≤ a₁} for all d ≥ 3. To be checked before the final version.
