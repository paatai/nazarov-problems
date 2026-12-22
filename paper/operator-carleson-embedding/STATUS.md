Curated by Paata Ivanisvili

# STATUS: `paper/operator-carleson-embedding`

**Status: draft 1, before the paper audits** (22 December 2026, 08:38 PT)

- **Title:** Testing conditions for the Carleson embedding of vector-valued Hardy spaces
- **Pages:** 17 (18 references)
- **Problem:** N010 (Nazarov, Treil and Volberg 1997, Section 4, question 4). The problem stays partial: the paper gives no characterization, and it says so.
- **Target:** `targets/operator-carleson-embedding-2/`

| file | md5 |
|---|---|
| `main.tex` | `2b9c3c112cbec65a8ec8740cec0f006a` |
| `main.pdf` | `7535056c9b8627badd7d00b802d1ed3b` |
| `targets/operator-carleson-embedding-2/constructor_A.md` with errata W1 to W7 (audited version: `049c143bf4ea36f4ee51d04d2bb9bbe5`) | `c4e68ee0b5a9e5995b0ee93651e805b1` |
| `targets/operator-carleson-embedding-2/audit_hostile_A.md` | `5e5ac8bf9ed97f4e3171b74727716ee4` |
| `targets/operator-carleson-embedding-2/blind_reconstruction_A.md` | `682ba820c59ea4d9c72c8c25601b8175` |
| `targets/operator-carleson-embedding-2/AUDIT.md` | `e9e19c2d7f3c78e8debd389321dbbe73` |
| `problems/N010-characterize-the-measures-that-embed-analytic-ve/problem.tex` | `62ae03a0f077d0fb7c22abfb017ad8b9` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

## State of the results
Every numbered theorem passed the hostile audit and the blind reconstruction of the target (S1 to S7 and S10 of `blind_statements_A.md`; partly level 2, see `AUDIT.md` there).

| paper | target | sheet N010 |
|---|---|---|
| Theorem 1 (all bounded analytic functions on boxes suffice) | S1 | Theorem 2(a) |
| Theorem 2 (small families of test functions lose log^2 d) | S2 | Theorem 2(b) |
| Theorem 3 (families of operator functions, N columns) | S3 | Theorem 2(c) |
| Corollary 4 (a) low McMillan degree, products z^N; (b) dim H infinite | S4, S5 | Theorem 2(c), (d) |
| Theorem 5 (conditions with a symmetry lose log^2 d) | S6 | Theorem 3 |
| Theorem 6 (adjoint test on boxes loses exactly log d) | S7 | Theorem 4 |
| Theorem 7 (bidisc: adjoint test on rectangles is not sufficient) | S10 | Theorem 5 |

**Left out, because only the hostile audit covers them:** S8 and S9, that is, Theorem 4(ii), Theorem 5(i) and Corollary 5A of `constructor_A.md`. The paper does not mention them.

**Not covered by both checks, therefore with a complete proof in the paper; the paper auditors should check these line by line:**
1. Appendix A, the known upper bound C(mu) <= C log^2(d+1) Int(mu) for H^2. The theorem is known (Nazarov, Treil and Volberg; Katz); the proof was checked in the hostile audit only. The proofs of Theorems 3 and 6 use it.
2. Lemma 7.4 and Lemma 8.1 (add a multiple of arc length on a circle or torus; the loss of the adjoint test is at least the square root of the loss of the box condition). Lemma 7.4 was found in the hostile audit; the blind proof of S10 uses the same argument.
3. Remark 5.2 (covering number of the normalized kernels). It is a comparison only; no proof uses it.
4. The constant 10 in Theorem 5(b) (target and sheet: an absolute constant). It comes from the parameters chosen in (6.1); a numerical check for d <= 30 gave values below 4.
5. The proof of Lemma 8.3 (rectangles) is shorter than the two proofs of the target.
6. The text after Theorem 5 on the quantities that have the first or the second symmetry.

## Corrections from the two checks that are in the text
- W1 (scalar factor h): Corollary 4(a) applies Theorem 3 with N = 1 to the family without the factor h.
- W2 (sharpness of the factor log(d+1) from the square-root lemma): Lemmas 7.4 and 8.1.
- W3 (credits to Ma, Hanninen, Scurry), W4 ("without the labels e"), W5 (constants that depend on epsilon): done.
- W6 (found while writing): traces and eigenvalues of noncommutative polynomials of the operators mu(E) are only complex conjugate for mu and its transpose. The paper speaks of eigenvalues and traces of real linear combinations and of norms and singular values of polynomials. The sheet and the errata of the target were corrected in the same way on 22 December 2026, 08:29 PT.
- W7 (credit, found while writing): the measures are modelled on the example in Goldberg's paper of 2002 (weights of rank one, Hilbert's matrix, Rademacher functions), which goes back to Nazarov, Treil and Volberg; the paragraph "The examples" in Section 1.3 says what is taken from there and what is changed. Also on the sheet and in the errata.
- Credits asked for by the audit: Rydhe (Theorem 5(d)), Blasco and Pott (dyadic analogue of Theorem 6), Hanninen (test on all bounded functions for positive dyadic operators), Chalmoukis and Dayan (symmetrization), Limani, Perfekt and Rydhe (tree with two depth-first orders), Treil and Page (criteria with an auxiliary function).

## Deviations from the reports
- Theorems 2 and 3, Corollary 4: the construction of the blind reconstruction (one random measure, Section 4) with Fejer's kernel.
- Theorem 5 and Theorem 6: the proofs of the constructor; Lemma 7.2 (the estimate for the d-bar equation) from the blind reconstruction.
- Theorem 7: the measure of the blind reconstruction, with the new proof of Lemma 8.3.
- The criteria with an auxiliary function (Theorem 1 of the sheet, target `operator-carleson-curvature`) are not part of the paper; Section 1.3 mentions only the known criterion of Treil and Page.

## Points that a referee should check first
1. Lemma 4.3 (one function and one arc): the matrix G in (4.5) that dominates all generations, and the exponential estimate (4.6). This is the only place where the independence of F from the random vectors is used.
2. Proposition 7.3 (gradient of the potential on boxes): the identity (7.9), the projection argument before (7.10), and the far part.
3. Lemma 8.3: the determined vertices form a path from the root, and the other conditions are independent on I_0 x J_0.
4. Appendix A: the differential inequality in Step 1 and the harmonic measure in Step 2.
5. The normalizations of Section 7.2 (dA has mass 1, dv = 2 log(1/|z|) dA). They were also checked numerically: (7.9) for point masses, the integral in (7.7), Green's function.
6. Lemma 8.3 and (8.2) were checked by exact enumeration for n <= 3.

## Literature
All references were compared with Crossref, arXiv or the publisher's data. Opened and compared with the text of the paper: [NTV] (complete, with the sketch of the proof that Appendix A transfers to H^2); [Go] (complete, author's version); [Ry1, Definition 1.2, Corollary 1.11]; [Ry2, Proposition 1.2]; [BP, Theorem 2.4]; [CD, Introduction]; [LPR, abstract, Introduction and the section on the tree]; the abstracts of [Ha] and [Ma]; [Ga, Theorem I.5.6]. [Tr] was read for the target `operator-carleson-curvature` (Section 2 there: the embedding operator "is in essence a Hankel operator"). Not opened: [Ca] (cited through [CD]); [Po] (Potapov's factorization of rational inner functions; the proof of Corollary 4(a) uses it); [Pa] and [DP] (cited through [Ry1]); [Ka] and [NPTV] (cited through [NTV], [Go], [Ry2] and [BP]); [Ch] (cited through [CD]).
