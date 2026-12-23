Curated by Paata Ivanisvili

# STATUS: `paper/almost-centered-lower-bounds`

Status: FINAL, version 2 (version 1: both paper audits ACCEPT WITH FIXES; version 2: second reading of the new Section 10 and of all changed lines, ACCEPT WITH FIXES; all fixes applied)

**Version 2** (Tuesday 22 December 2026, 12:30 PT). It adds Section 10 with Theorem 6 (Euclidean balls, the critical exponent p = n/(n−2): the order in λ is exactly λ). No theorem, proof, constant, or number of a statement or equation of version 1 has changed; "Open problems" is now Section 11. The draft (11:42 PT, `main.tex` b2fb23b79098f1193018d68163934dbb) was read by a second reader, whose four small fixes are applied. `REVISIONS.md` lists every change with old and new text.

**Version 1** (07:24 PT, 18 pages) is kept as `main_v1.tex`, `main_v1.pdf`. Its draft 1 (06:48 PT, `main.tex` f7157c844c52eacd46ab63b4855bbe1e) is the text that both paper audits read.

- Title: *Lower bounds for almost centered maximal operators that do not decay with the dimension*. 26 pages, `amsart`.
- Problem N029 (questions (a) and (b)); targets `targets/almost-centered-lambda` and, for Theorem 2, `targets/uncentered-balls-sharp`.
- Sheet: `problems/N029-*`, items (ix) (upper bound for every K), (xii), (xiv), (xvi), (xvii).
- **Not included:** item (xv) of the sheet (`targets/almost-centered-lambda/constructor_A5.md`: a quantitative form of Korry's theorem at the exponent p = n/(n−2) for all f). Its Step 1 is in the proof of Lemma 10.1. Version 1 named this item in its open problem (2); version 2 does not mention it.

| file | md5 |
|---|---|
| `main.tex` | `948c8af9454ddfb83addc4a506f440ac` |
| `main.pdf` (26 pages) | `27140725be00b2a63a29953a9dccb73a` |
| `main_v1.tex` (version 1) | `845b7d02c2ee5dffd0579b05c841b990` |
| `main_v1.pdf` (18 pages) | `dca9bb9f756ab38bd98cc5458530dccd` |
| `AUDIT_paper_1.md` (version 1; ACCEPT WITH FIXES: 0 fatal, 0 major, 6 minor) | `7fa8f1dab269953233692762c0dbb299` |
| `code_audit1/fixes.diff` | `1a39e89300b5008e64f9b85c07bbbeb2` |
| `AUDIT_paper_2.md` (version 1; ACCEPT WITH FIXES: 0 fatal, 0 major, 4 minor) | `18f1dd79b372ddd0b60c1a7280a04ba0` |
| `code_audit2/fixes.diff` | `5169e2b21d8ff4dd3317a0d46e904995` |
| `AUDIT_paper_3.md` (version 2, second reading; ACCEPT WITH FIXES: 0 fatal, 0 major, 4 minor) | `7e2ef7f7201c629fc59f3f910d920448` |
| `code_audit3/fixes.diff` | `0ed8eda83408609a30dff65ec910023b` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The md5 of the PDF changes with every build. No git command that writes was run.

## Paper audits and merge

- *Version 2.* Section 10 was written by the hostile auditor of part 7 of the target. The second reader, who had no part in this target, derived every step again (`AUDIT_paper_3.md`): all statements correct, all proofs complete. In particular Lemma 10.4, a variant of the audited lemma, and its use in Lemma 10.5 have been checked by the second reader. The merged paper was read once from the beginning to the end.
- *Version 1.* Both auditors derived all proofs again, line by line, and found every statement correct and every proof complete, also the statements that had one check or none before (table below).
- Deviations from the audits: none in substance. Where both audits propose a text for the same point (contents of the problem sheet; item (xv)), the text of audit 2 is used, because it contains the other one. "nor for" in place of "and for" in the sentence on products. In the credit to Rota Section 2.1 of the survey is added.
- Compared with the sources at the merge: Proposition 5 of `paper/centered-lerner-inequality`; the survey of Deleaval, Guédon and Maurey, Sections 1.3, 1.4, 2.1 and 8; Section 1 of Ivanisvili–Zbarsky and of Zbarsky.

## Statements and their checks

| Paper | Statement | Checks before the paper audits (each statement of version 1 was then checked by both paper audits) |
|---|---|---|
| Theorem 1 | all n, K, 0 < λ ≤ 1, 1 < p < ∞: ‖M_λf‖_p^p ≥ (1+c_p λ^(2max(p,3)))‖f‖_p^p; for p ≥ 3 also ‖M_λf−f‖_p ≥ c_p λ²‖f‖_p | two independent proofs; hostile audit of both, line by line: VALID |
| Theorem 2 | all n, K: inf ‖M_1f‖_p^p/‖f‖_p^p ≤ p/(p−1), so ε*_K(p,λ) ≤ (p/(p−1))^(1/p) − 1 | constructor and blind reconstruction of `uncentered-balls-sharp`, audit there |
| Theorem 3(a) | all K: ‖M_λf‖_p^p ≥ (1+c(n,p)λ²)‖f‖_p^p | hostile audit and blind reconstruction |
| Theorem 3(b) | if ε*_K(p,0) = 0, then ε*_K(p,λ) ≤ (1+λ)^n − 1 | elementary; for balls and p = n/(n−2) both checks; for general K two lines, **new in the paper** |
| Theorem 3(c) | Euclidean balls, n ≥ 3, p > n/(n−2): ε*_K(p,λ) ≤ C(n,p)λ² | hostile audit and blind reconstruction |
| Theorem 4 | p > p_0(K): ε*_K(p,λ) ≤ Cλ² if ∂K is of class C³, ≤ Cλ² log(2/λ) if K is a polytope | hostile audit A4 (VALID) and blind reconstruction A4 (VALID, all claims; another proof: it starts from (1−2λ)K, so that all boundary speeds are comparable with λ, and it treats almost fixed points by weak limits of measures) |
| Remark 8.6 | p_0(K) < ∞ for bodies close to a ball | **one check only** (written by the hostile auditor, A2); complete proof in the remark |
| Theorem 5 | Theorem 1 with μ = min(1, λϱ_K) in place of λ, ϱ_K the inradius of K in normal position | the case ϱ_K = 1 as Theorem 1; the inradius: **one check only** (`audit_hostile_A3.md`, Section 8) |
| Proposition 9.1, Lemma 9.2 | Euclidean balls, p ≥ 3, p > n/(n−2): inf ‖M_λf−f‖_p/‖f‖_p is of the order min(1, nλ²) with constants that depend only on p | **not checked by a second reader**; new proof with explicit dependence on n; numerical test see below |
| Remark 5.1 | (a), (c): remarks of the blind reconstruction; (b): example on the line | (b) and (c) are two-line computations |
| **Theorem 6** (version 2) | Euclidean balls, n ≥ 3, p = n/(n−2): ‖M_λf‖_p^p ≥ (1+c_nλ)‖f‖_p^p for all f; so c_n′λ ≤ ε*_K(p,λ) ≤ (1+λ)^n − 1 | hostile audit A7 (VALID) and blind reconstruction A7 (VALID; the two inequalities for random walks at level 1, the theorem at level 2); the text of the paper: second reading |
| Lemmas 10.1–10.3, 10.6, 10.7, Section 10.5 (version 2) | growth of the flux, visits, peaks, chains, selection, sum over the chains | as Theorem 6 |
| Lemma 10.4 (version 2) | additivity of the fluxes, with one jump of radius Λt near the points of Y | **variant of the audited lemma** (there two jumps); one check besides the writer: the second reader |

## Sources

| file | md5 | used for |
|---|---|---|
| `targets/almost-centered-lambda/constructor_A3.md` | d60b0017c9ba31b3e5611780227d19e7 | Theorem 1: first proof (p ≥ 4 and p < 4) |
| `targets/almost-centered-lambda/blind_reconstruction_A3.md` | f072f0deea86882e6c51880692c18ef5 | Theorem 1: **the proof used in the paper** (p ≥ 3); remarks in its Section 6 |
| `targets/almost-centered-lambda/audit_hostile_A3.md` | 53803989e2fe7b60e0aa40b377e70928 | audit of both proofs; Section 8: the inradius, Euclidean balls |
| `targets/almost-centered-lambda/constructor_A.md` | 69b2b2d989201ca1b0866fe9699d1fbf | Theorem 3(a): **proof used** (its Sections 3, 4) |
| `targets/almost-centered-lambda/blind_reconstruction_A.md` | 0856a143f4ceba0744a13f61ea265c67 | Theorem 3(c) and the case p = n/(n−2): **proofs used** (its Sections 4, 5) |
| `targets/almost-centered-lambda/audit_hostile_A.md` | 8a1c8e808784e80befe6c9905ea6d54e | audit of `constructor_A.md` |
| `targets/almost-centered-lambda/constructor_A4.md` | ea1641d0172aafbf69b53a937e2ee4a0; since 06:53 PT with errata at the end (wording only), 4460088d6bce4118b809ee8c16002331 | Theorem 4: **proof used** |
| `targets/almost-centered-lambda/audit_hostile_A4.md` | cd81ce2760cf92b8a0bcd52581743323 | audit of `constructor_A4.md`; its Section 4, A2: Remark 8.6 |
| `targets/almost-centered-lambda/blind_reconstruction_A4.md` | read as 5796fba2f64003be544c13c2fca43651; final (06:48 PT) 36c071e417c33377c25db4029ee4360b | Theorem 4: second proof |
| `targets/almost-centered-lambda/AUDIT.md` | 97b17cb2e54b91e45967fad921d93fdc | record of the target, Parts 1–5 |
| `targets/almost-centered-lambda/constructor_A7.md` | audited 49e4e871a1845f16c71b81de3a4d41d0; now c5ba5d73c1d0bce38d76f43d49651b68 (errata appended) | Theorem 6: idea of the proof; Lemmas 10.2, 10.3 |
| `targets/almost-centered-lambda/blind_reconstruction_A7.md` | d2e07de7ccaf7c9dd7887a55fb172c9a | Theorem 6: **proof used** (its Sections 3, 4) |
| `targets/almost-centered-lambda/audit_hostile_A7.md` | c330041947894b283e6e743f20c35641 | audit of `constructor_A7.md` |
| `targets/almost-centered-lambda/constructor_A5.md` | audited 517fba90e3e18bc59567064b1558daa2; now 256d344576c72dc54600d7a35d55368a (errata appended) | Lemma 10.1: **proof used** (its Theorem 1) |
| `targets/uncentered-balls-sharp/blind_reconstruction_A.md` | 38370c24ffc346e43ee2f6b65c3b75a5 | Theorem 2: **proof used** (its Section 5, Lemmas 4–6) |

## Deviations from the reports

1. *Stein's maximal theorem and the square function* (Lemma 2.4): proved with Brownian motion (Rota's argument with reversed time), not only cited; the constant in (i) is p/(p−1).
2. *Decay of the Fourier transform* (Lemma 2.2): own lemma with a complete proof, constant absolute.
3. *Proposition 3.1*: the shift has the length μr instead of λr; with ϱ_K = 1 it is the text of the report. The case h ∉ L^p is trivial; so no maximal theorem is needed for Theorem 1.
4. *Theorem 3(b)*: stated for every K; the reports have it for balls.
5. *Lemma 8.4* (part of a polytope near the faces of dimension n−2): the domination principle of the report is replaced by an elementary comparison of two potentials; the bound for the potential is written as a one-dimensional integral.
6. *Lemma 9.2*: the proof of Lemma 7.2 with explicit dependence on n (moment bound for the Poisson kernel instead of its second-order expansion).
7. Fixes of `audit_hostile_A4.md`: W1 (the case p_0(K) = ∞; the value of p_0(K) is not known in general) is in Section 1.2; W2 (sources for p < p_0(K)): [CLI, Proposition 4] is quoted, and nothing is claimed for p = p_0(K) except Theorem 3; O1: references for the distance function, the regularized distance and Hoffman's theorem; O3: c(n,p) does not depend on K.
8. *Section 10 (version 2)*: one jump of radius Λt in Lemma 10.4 in place of two; the other small differences are in the table of `REVISIONS.md`.
9. Constants are not computed. The explicit constants for balls and cross-polytopes at fixed λ < 1 are in `paper/uncentered-maximal-dimension` (Theorem F, Section 8) and are only cited.

## Points that both paper audits checked first (version 1; for version 2 see Section 2 of `AUDIT_paper_3.md`)

1. Proposition 3.1: the symmetrized formula for I_1 (this is where a factor n is avoided), and the use of a shift v that depends on x and t.
2. Proposition 4.1, Step 1 (the reversed Doob inequality and the limit T → ∞) and Step 4 (norm of R_σ on L^2 and on L^(2p), interpolation, summation over k).
3. Section 6: the sets are cut by slabs in one direction only, and this suffices for every K; Lemma 6.1(ii).
4. Theorem 3(a): the choice of κ and the two uses of Vitali's lemma.
5. Section 8: Lemma 8.2 (sign of Ψ_t, no singular part of ΔΨ_t on the faces of dimension n−2), Lemma 8.4, and the compactness argument in Section 8.4.
6. Lemma 9.2: the term J_3 (radii between 2ρ and √n ρ).
7. Section 1.3: credits; numbers of theorems in the four companion texts.

## Numerical evidence

For Lemma 9.2 with u = |y−z|^(2−n) and u = (1+|y|²)^(−(n−2)/2), α = 5/6 and 7/8, n = 3, 5, 10, 40, 160: the supremum of M_λ(u^α)/u^α − 1, divided by nλ², is between 0.9 and 5.3 for 0.001 ≤ nλ² ≤ 0.2 (quadrature over a finite set of centers and radii; evidence only; not mentioned in the paper). The tests for Theorems 1, 3 and 4 are in the code folders of the target. Both paper audits repeated the test of Lemma 9.2 with their own code (bounded in n); audit 1 also tested Proposition 8.5 for the cube in ℝ³. The walk of Lemma 10.4 was simulated in the second reading of version 2 (`code_audit3/`); tests for Theorem 6 are in the code folders of the target.

## References

Bibliographic data checked with Crossref, zbMATH or arXiv, except Korry (Collect. Math. 52 (2001)): not found in Crossref, taken from `paper/centered-lerner-inequality`. Seen in the original or on arXiv: Ivanisvili–Jaye–Nazarov, Zbarsky, Deleaval–Guédon–Maurey (the passages on Bourgain's proof). Gilbarg–Trudinger, Lemma 14.16: read in the text of the book. Stein, Chapter VI, Theorem 2: as quoted in two later papers. The section numbers of the survey are those of the arXiv version. Not opened for this paper: the other works cited for tools (Borell, Burkholder–Davis–Gundy, Hoffman, Stein's book on Littlewood–Paley theory) and the other papers on upper bounds, which are quoted as in the survey of Deleaval, Guédon and Maurey.

## Related change

`paper/uncentered-maximal-dimension`: version 5.3 (dated notes; no change of its results); see its `REVISIONS.md`. Its notes cite this paper without numbers of theorems; its `STATUS.md` still calls this paper a first draft.
