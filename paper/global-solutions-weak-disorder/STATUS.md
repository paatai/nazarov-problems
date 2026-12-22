Curated by Paata Ivanisvili

# STATUS — paper/global-solutions-weak-disorder

**Status: draft 1, before the paper audits** (22 December 2026, 03:30 PT).

- Title: "One force, one solution in weak disorder: global solutions of the random Hamilton–Jacobi equation in dimensions three and higher". 19 pages, `amsart`.
- Target: `targets/polymer-uniqueness-weak-disorder` (problem N214). Verdict of both checks: `targets/polymer-uniqueness-weak-disorder/AUDIT.md` (md5 36208638fb03a060f14af54bb5b9e9ab), VERIFIED.
- Files:

| File | md5 |
|---|---|
| `main.tex` (760 lines) | 88484f9aa789c6062d1587f9d00fdb3f |
| `main.pdf` (19 pages) | 370aa3701aa6041bb97fadd4b98dcaf1 |

- Compilation: `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, warnings, undefined references, overfull or underfull boxes. Auxiliary files removed.

## Theorems

| Paper | Content | Range |
|---|---|---|
| Theorem 1 | On one event of probability one, for all velocities at once: (i) existence, (ii) limits of the kernels, (iii) all positive solutions are mixtures of the K_v, (iv) uniqueness, (v) attraction from the remote past, (vi) attraction as t → ∞ for \|Ψ\| ≤ A(1+\|x\|)^σ, σ < 1, (vii) one-sided polymers | φ ≥ 0, 0 ≤ β < β_c |
| Theorem 2 | Almost sure attraction as t → ∞ fails for some Ψ with ∇Ψ → 0 | φ ≥ 0, 0 < β < β_c |
| Theorem 3 | (W1) moment of order p > 1 of the point-to-point function, (W2) factorization in L¹ with a polynomial rate, (W3) all negative moments | φ ≥ 0, 0 ≤ β < β_c |
| Remarks 7.1–7.3 | outlines only: φ of any sign and small β; parabolic Anderson model on ℤ^d in the L² region; Poissonian forcing in the interior of the L² region, integer times | |

## Sources (md5)

| File in the target folder | md5 |
|---|---|
| `constructor_A2.md` (Theorem 1, main text) | 45eabf0996dc5261c88fbe6a6d3aa616 |
| `constructor_A3.md` (all β < β_c) | d829cc1716f478f9e08ce228b35d78c4 |
| `constructor_A4.md` (ℤ^d) | ba4e8b214b78a3dfdf12ca5260a11ed6 |
| `constructor_A5.md` (Poisson) | ea66aac15406354c6e0e47633bef0e6e |
| `blind_reconstruction_A.md` | 9c49c0733e5f6ddb45c7cc5acfcf3652 |
| `blind_reconstruction_A2.md` | aa183c1fd32d3ff0c99c5e64bd82d34d |
| `audit_hostile_B.md` | f7240d6c3237c1c5e71d44b50b17b77d |
| `targets/global-solutions-she/audit_hostile_A.md`, Section 5, S3 (Theorem 2 in the L² region) | 481b1fb68176c3d069fccf27dd9cca54 |

Which proof is used:

| Step of the paper | Proof |
|---|---|
| Section 3.1 (p* ≥ 1 + 2/d) | blind report A2 (size-biased path), not the proof on the sheet |
| Section 3.2 (W1) | common to both; after Junk and Lacoin |
| Section 3.3 (W2) | common to both |
| Section 3.4 (W3) | common to both (inequality G² ≤ CγG', isoperimetry) |
| Section 4 (main step) | blind report A2 (dyadic Markov chain, coupling), not the levels T^{1/4+j/(4N)} of the sheet |
| Section 5 | blind report A2, Sections 4.4 and 4.5; (iii) and (vii) also constructor A2 and blind report A |
| Section 6 | new Step 1 (see below); Steps 2, 3 of the audit of `global-solutions-she` |

All fixes F1–F8 of `AUDIT.md` that concern these statements are respected (β < β_c instead of "all of weak disorder"; one small β for all σ < 1 if φ has any sign; integer times in the Poisson case; credits).

## Deviations from the verified reports — to be checked by the paper audits

1. **Theorem 2 is stated for all 0 < β < β_c.** The two checks and the sheet (Proposition "prop:fail") cover only the interior of the L² region. The extension needs a new proof that the fluctuations are unbounded (Lemma 6.1: Cameron–Martin shift in a short time interval, a cross ratio, density of the functions φ∗h in C_0). The proof is complete in the paper but was seen by no second reader. If it fails, restrict Theorem 2 to the L² region.
2. Theorem 1 contains the bound in (i) with one constant m = m(d) and C(ω) for all (v, y, t), as on the sheet; the proof is Lemma 5.4.
3. The remarks of Section 7 are outlines of results with two checks (sheet, Theorems 1 (last sentence), 2 and 3); they are called outlines in the text.
4. In Section 1.3, (vii) is called an analogue of Conjecture 2 (1)–(3) of Bakhtin and Khanin (one-sided minimisers). This remark is not on the sheet.

## What a referee should check first

1. Section 4.2: the multiplication of the small conditional probabilities in (4.4), the order of the constants C_*, δ, q, i_0, T_1, and Step 4 (coupling without an assumption on the overlap at bad levels).
2. Section 3.1, Steps 5–7: independence of the events G_j under the size-biased law; ε does not depend on m.
3. Section 3.4: G(β_1) ≤ C from the values of G on [β_1, β'].
4. Lemmas 5.3 and 5.4 (all x at once; growth in v), because (iii) for solutions that anticipate the noise depends on them.
5. Section 6 (see item 1 above).

## References

All journal data checked against Crossref (22 December 2026); arXiv numbers as on the sheets N214 and N215. Unrefereed: Chen; He (two); Hurth–Khanin–Navarro Lameda 2026; Joseph–Khoshnevisan–Kim–Mueller; Junk–Lacoin 2026 (two); Li; Rassoul-Agha–Sweeney. They are called preprints (unrefereed) in the text or in the list.

## Not mentioned in the paper

Forcing that is correlated in time is listed as open, as on the sheet. The report `targets/factorization-coloured-noise` (N215) is not verified yet.
