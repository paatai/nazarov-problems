Curated by Paata Ivanisvili

# STATUS: `paper/almost-centered-lower-bounds`

Status: DRAFT 1, waits for two paper audits

- Title: *Lower bounds for almost centered maximal operators that do not decay with the dimension*. 14 pages, `amsart`.
- Problem N029 (questions (a) and (b)); targets `targets/almost-centered-lambda` and, for Theorem 2, `targets/uncentered-balls-sharp`.
- 05:43 PT, Tuesday 22 December 2026.

| file | md5 |
|---|---|
| `main.tex` | `048f4cdd04b91f1baa986ca92ab1a00a` |
| `main.pdf` (14 pages) | `8fb632415a2dd69e71e9883bbd103266` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The md5 of the PDF changes with every build. No git command that writes was run.

## Statements and their checks

| Paper | Statement | Checks before the paper audits |
|---|---|---|
| Theorem 1 | all n, K, 0 < λ ≤ 1, 1 < p < ∞: ‖M_λf‖_p^p ≥ (1+c_p λ^(2max(p,3)))‖f‖_p^p; for p ≥ 3 also ‖M_λf−f‖_p ≥ c_p λ²‖f‖_p | two independent proofs; hostile audit of both, line by line: VALID |
| Theorem 2 | all n, K: inf ‖M_1f‖_p^p/‖f‖_p^p ≤ p/(p−1), so ε*_K(p,λ) ≤ (p/(p−1))^(1/p) − 1 | constructor and blind reconstruction of `uncentered-balls-sharp`, audit there |
| Theorem 3(a) | all K: ‖M_λf‖_p^p ≥ (1+c(n,p)λ²)‖f‖_p^p | hostile audit and blind reconstruction |
| Theorem 3(b) | if ε*_K(p,0) = 0, then ε*_K(p,λ) ≤ (1+λ)^n − 1 | elementary; for balls and p = n/(n−2) both checks; for general K two lines, **new in the paper** |
| Theorem 3(c) | Euclidean balls, n ≥ 3, p > n/(n−2): ε*_K(p,λ) ≤ C(n,p)λ² | hostile audit and blind reconstruction |
| Theorem 4 | Theorem 1 with μ = min(1, λϱ_K) in place of λ, ϱ_K the inradius of K in normal position | the case ϱ_K = 1 as Theorem 1; the inradius: **one check only** (`audit_hostile_A3.md`, Section 8) |
| Proposition 8.1, Lemma 8.2 | Euclidean balls, p ≥ 3, p > n/(n−2): inf ‖M_λf−f‖_p/‖f‖_p is of the order min(1, nλ²) with constants that depend only on p | **not checked by a second reader**; new proof with explicit dependence on n; numerical test see below |
| Remark 5.1 | (a), (c): remarks of the blind reconstruction; (b): example on the line | (b) and (c) are two-line computations; to be read by the auditors |

## Sources

| file | md5 | used for |
|---|---|---|
| `targets/almost-centered-lambda/constructor_A3.md` | d60b0017c9ba31b3e5611780227d19e7 | Theorem 1: first proof (p ≥ 4 and p < 4) |
| `targets/almost-centered-lambda/blind_reconstruction_A3.md` | f072f0deea86882e6c51880692c18ef5 | Theorem 1: **the proof used in the paper** (p ≥ 3); remarks in its Section 6 |
| `targets/almost-centered-lambda/audit_hostile_A3.md` | 53803989e2fe7b60e0aa40b377e70928 | audit of both proofs; Section 8: the inradius, Euclidean balls |
| `targets/almost-centered-lambda/constructor_A.md` | 69b2b2d989201ca1b0866fe9699d1fbf | Theorem 3(a): **proof used** (its Sections 3, 4) |
| `targets/almost-centered-lambda/blind_reconstruction_A.md` | 0856a143f4ceba0744a13f61ea265c67 | Theorem 3(c) and the case p = n/(n−2): **proofs used** (its Sections 4, 5) |
| `targets/almost-centered-lambda/audit_hostile_A.md` | 8a1c8e808784e80befe6c9905ea6d54e | audit of `constructor_A.md` |
| `targets/almost-centered-lambda/AUDIT.md` | 7fcc2933645a236c6416590466b93806 | record of the target |
| `targets/uncentered-balls-sharp/blind_reconstruction_A.md` | 38370c24ffc346e43ee2f6b65c3b75a5 | Theorem 2: **proof used** (its Section 5, Lemmas 4–6) |
| `targets/almost-centered-lambda/constructor_A4.md` | ea1641d0172aafbf69b53a937e2ee4a0 | other bodies: NOT used in this version |
| `targets/almost-centered-lambda/audit_hostile_A4.md` | cd81ce2760cf92b8a0bcd52581743323 | audit of the last file: all claims VALID |

## The marked place

Three comments in `main.tex` ("PLACE FOR THE RESULT ON OTHER BODIES", parts 1–3) mark where the result of `constructor_A4.md` goes: for p > p_0(K) the upper bound Cλ² if ∂K is of class C³, and Cλ² log(2/λ) if K is a polytope. It is not in the paper, because only one of its two checks is there (hostile audit: all claims VALID, two fixes of wording W1, W2; the blind reconstruction is still running). The section is written in the notation of the paper and can be put in when the second check is positive.

## Deviations from the reports

1. *Stein's maximal theorem and the square function* (Lemma 2.4): proved with Brownian motion (Rota's argument with reversed time), not only cited; the constant in (i) is p/(p−1).
2. *Decay of the Fourier transform* (Lemma 2.2): own lemma with a complete proof, constant absolute.
3. *Proposition 3.1*: the shift has the length μr instead of λr; with ϱ_K = 1 it is the text of the report. The case h ∉ L^p is trivial; so no maximal theorem is needed for Theorem 1.
4. *Theorem 3(b)*: stated for every K; the reports have it for balls.
5. *Lemma 8.2*: the proof of Lemma 7.2 with explicit dependence on n (moment bound for the Poisson kernel instead of its second-order expansion).
6. Constants are not computed. The explicit constants for balls and cross-polytopes at fixed λ < 1 are in `paper/uncentered-maximal-dimension` (Theorem F, Section 8) and are only cited.

## Points to check first

1. Proposition 3.1: the symmetrized formula for I_1 (this is where a factor n is avoided), and the use of a shift v that depends on x and t.
2. Proposition 4.1, Step 1 (the reversed Doob inequality and the limit T → ∞) and Step 4 (norm of R_σ on L^2 and on L^(2p), interpolation, summation over k).
3. Section 6: the sets are cut by slabs in one direction only, and this suffices for every K; Lemma 6.1(ii).
4. Theorem 3(a): the choice of κ and the two uses of Vitali's lemma.
5. Lemma 8.2: the term J_3 (radii between 2ρ and √n ρ).
6. Section 1.3: credits; numbers of theorems in the four companion texts.

## Numerical evidence

For Lemma 8.2 with u = |y−z|^(2−n) and u = (1+|y|²)^(−(n−2)/2), α = 5/6 and 7/8, n = 3, 5, 10, 40, 160: the supremum of M_λ(u^α)/u^α − 1, divided by nλ², is between 0.9 and 5.3 for 0.001 ≤ nλ² ≤ 0.2 (quadrature over a finite set of centers and radii; evidence only; not mentioned in the paper). The tests for Theorems 1 and 3 are in the code folders of the target.

## References

Bibliographic data checked with Crossref, zbMATH or arXiv, except Korry (Collect. Math. 52 (2001)): not found in Crossref, taken from `paper/centered-lerner-inequality`. Seen in the original or on arXiv: Ivanisvili–Jaye–Nazarov, Zbarsky, Deleaval–Guédon–Maurey (the passages on Bourgain's proof). Not opened for this paper: the books and papers cited for tools (Borell, Burkholder–Davis–Gundy, Stein 1970) and the other papers on upper bounds, which are quoted as in the survey of Deleaval, Guédon and Maurey.

## Related change

`paper/uncentered-maximal-dimension`: version 5.3 (dated notes; no change of its results); see its `REVISIONS.md`. Its notes cite this paper without numbers of theorems.
