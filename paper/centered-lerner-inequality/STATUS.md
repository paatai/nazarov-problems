Curated by Paata Ivanisvili

# STATUS: `paper/centered-lerner-inequality`

**Title:** Lerner's inequality for the centered maximal function
**Pages:** 12 (15 references)
**Target:** `targets/centered-lerner-inequality/`, problem N023
**Status: draft 1, before the paper audits** (22:09 PT, Monday 21 December 2026)

| file | md5 |
|---|---|
| `main.tex` | `e0f2f53ac5cd7ba731a76cc012db224a` |
| `main.pdf` | `61f1037d450bf5eac141236c702e8982` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The md5 of the PDF changes with every build. No git command that writes was run.

## Sources (read only)

| file | md5 |
|---|---|
| `targets/centered-lerner-inequality/constructor_A.md` ("C") | `e2deacdf0179d8086d08aee151eef621`; since 21:51 PT `c0449f2a79e620d19ed15ebe2be7abb2` (errata appended by the recorder, nothing else changed) |
| `targets/centered-lerner-inequality/constructor_A2.md` ("C2") | `7ede316cf8f14b9b45417c6c9f6b222d` |
| `targets/centered-lerner-inequality/audit_hostile_A.md` ("H", Part I for C, Part II for C2) | `6692f5cbd383a1b18ed940a92c7930d7` |
| `targets/centered-lerner-inequality/blind_reconstruction_A.md` ("R", level 1, for C only) | `ced91866585560d8e819ee69f79b8289` |
| `targets/centered-lerner-inequality/AUDIT.md` (record of the verdicts) | `562563f7c91a17a78f6ca945e5ab20f4` |

## Which checks cover what

| paper | source | state |
|---|---|---|
| Theorem 1 (all K, n >= 3 and p < n/(n-2); n = 1, 2 and all p; constant independent of K) | C Theorems 1, 2; R Theorems 1, 2 | both checks: H VALID, R VALID |
| Theorem 2 (failure for p >= n/(n-2), ellipsoids) | C Section 9; R 5.4 | both checks |
| Section 1.2, operators with parameter lambda | `AUDIT.md`, By-products (sheet N029, item (v)) | immediate from Theorem 1, since M_{K,lambda}f >= M_K f |
| Theorem 3 (sets, all n >= 1) | C Lemma (sets) and proof of Theorem 2(b); R (6.1) | both checks |
| Proposition 4(a) (monotonicity in p, p_0 <= q_0) | C2 Theorem 1 | **one check before the paper audits** (H) |
| Proposition 4(b) (p_0 > n/(n-2) iff q_0 > n/(n-2)) | C2 Theorem 3(c), (2) and (3) | **one check before the paper audits** (H), for the statement only; **the printed proof is new and has not been checked by anybody else** |
| Proposition 5 (products) | C2 Proposition 5 | **one check before the paper audits** (H); same argument, now with one integral |
| Proposition 6 (cylinder, p_0 < q_0) | C2 Theorem 4 | **one check before the paper audits** (H), for the statement with n >= 20000; here only "n large"; **the printed proof is a shortened variant that has not been checked by anybody else** |
| Remark 7.1 (best constant tends to infinity) | R Section 7, item 3 | found by R, checked by the recorder (`AUDIT.md`, By-products); not in H |
| Remark 7.2 (heat maximal function) | R Section 7, item 8, for n >= 3 | for n >= 3 found by R, checked by the recorder (`AUDIT.md`, By-products), not in H; **the case n <= 2 is new here and has not been checked by anybody else** |
| After Theorem 3: N <= C(n) Lambda^{2/n}; the exponent is best possible for balls | C, Claims; R Section 7, item 1 | the first part in C (H), the second part in R |

All these propositions and remarks have complete proofs in the paper. Theorems 1 to 3 do not use them. If one of them fails in a paper audit, it can be removed without a change in Sections 2 to 7 (for Propositions 4 to 6 delete Sections 1.3 and 8 and the corresponding sentences in the abstract and in Sections 1.4 and 1.6).

## Where the proofs differ from the reports

1. **Lemma 4.1** (convolution powers of the uniform density). C puts K in a normal position, R makes the covariance the identity. The printed proof needs no normalization: the level set L of the j-th power is compared with K by second moments in every direction, which gives sqrt(j)K/a in L in a sqrt(j)K. Same ingredients as in C and R (log-concavity by Brunn-Minkowski, exponential decay off L), but the comparison is new in this form. Theorems 1 and 3 depend on it.
2. **Lemma 5.2** is the covering argument of R (compact subset, factor 3, density 1/(2 Lambda)), stated so that it also serves Proposition 4(b). There is no special case for small Lambda as in C.
3. **Lemma 3.1, Proposition 5.1, Lemma 6.1**: common to C and R.
4. **Theorem 2**: the truncation of C and R; all exponents (n-1)/(n-2) <= p <= n/(n-2) are treated together as in R, for Remark 7.1.
5. **Proposition 4(b)**. C2 proves the stronger inequality p_0 >= 1 + (2/n) q_0 by an induction on scales and a discrete maximum principle. Here: if q_0(K) > n/(n-2), then the smallest fixed point v_K is not O(|x|^{2-n}) (sup R^{n-2} a(R) = infinity). So a set of density delta in K either has density >= eta in a small copy of K (then one uses the slower decay of v_K), or it is so spread out that the walk with step eta s does better by the factor eta^{-(n-2)/n}. No exponential bound and no maximum principle are needed.
6. **Proposition 6**. Instead of a mollification of the fixed point there is a comparison lemma for lower semicontinuous functions (Lemma 8.2); the three facts about a uniform point of a ball through the origin come from one formula; the scales are multiplied by the supermultiplicativity (iii); no explicit n_0.

## Corrections demanded by the hostile audit

F1, G1 (stray line numbers in the reports): do not concern the paper. F2: "ellipsoids" instead of "balls" (Theorem 2, Sections 1.3 and 1.6). F3: Korry is credited for fixed points only; the iteration is credited to Kinnunen and Martio (who name Koosis) and to Zbarsky (Section 1.4). F4, G3: arXiv:2612.32660 is cited (Section 1.4). F5: complex-valued f (Section 1.1); independence of K is trivial for n = 1 (Section 1.4). F6: concerns the sheet. G2: the smallest fixed point is credited to Zbarsky, Section 2 (Section 8.1). G4: q_0(K) = infinity if there is no fixed point (Section 1.3); "we do not know" instead of "is open" (Section 1.6). G5: concerns the sheet. The blind reconstruction demands no correction; its reading note (no "only if" for general K) is respected.

## Points that a referee should check first

1. Lemma 3.1 (everything rests on it) and Lemma 4.1 (uniformity in K and j).
2. Proposition 5.1: the choice s = delta^{1/n} and the two sums; Lemma 5.2(a).
3. Section 8.3, Step 2: the two cases, the exponents of eta, the order of the choices (first eta, then s), N independent of E.
4. Section 8.5: Lemma 8.3 (all inequalities and the numbers 0.93, 1.2), fact (iv), and the final equivalence with (n-1) log 1.01 / log Gamma > 2.
5. Section 8.4: the integral over t.
6. Credits in Sections 1.1, 1.3 and 1.4, in particular the statement of Zbarsky's Theorem 3 and the endpoint p = n/(n-2).

## Not in the paper, on purpose

- From C2: the inequality 1 + (2/n) q_0(K) <= p_0(K), the formula q_0(K) = n/alpha(K) and the five equivalent conditions (long proofs, one check); Proposition 2 on indicator functions; the explicit bound n >= 20000; the numerical evidence for n >= 13.
- From C: the second proof with the Dirichlet form (Section 10), lacunary radii (Remark 8.1), all numerical tables.
- From R: the remark that N must grow with Lambda.

## Literature

Read for this version: the poster of 2013 (archived copy; quotation and Remark 1 compared), Korry (full text), Kinnunen and Martio (text of an online copy; Remark 2.3, Theorem 2.5, Remark 2.6), arXiv:1602.05895, 1807.04399, 1908.08425, 1908.08487 (theorem numbers are those of the arXiv versions), Martin and Soria, arXiv:math/0409017, Theorem 3.5, Ball, inequality (5.1), Lovasz and Vempala, Theorem 5.14 (authors' version; the number was not compared with the journal), arXiv:2609.12440, and the introductions of arXiv:2610.10247 and 2612.32660. Not read: Lerner's paper of 2010 (its result is quoted after arXiv:1602.05895 and 1908.08425), Fiorenza (cited through Kinnunen and Martio), the journal versions of the arXiv papers. Bibliographic data were checked in Crossref where a DOI exists; the page range of Kinnunen and Martio is 157-169 in the authors' list and 157-168 in the database of their university.

Numerical sanity checks for this version (floating point; not in the paper and not used): the formula for the law of |y'| in Lemma 8.3 (d = 3, 4, 6), the exterior Poisson kernel, the inclusions of Lemma 4.1 for four polygons and j <= 12, the constants in Lemma 8.3 for n up to 10^6, and the inequality in Section 8.4 for d = k = 1. No contradiction.

## Relation to other files

- `paper/mini-observations`, Proposition 3.1, is cited for the endpoint p = n/(n-2) (Section 1.2). The endpoint is proved again in Section 7, so nothing here depends on that paper. If its numbering changes, the citation has to be adapted.
- That paper cites the problem sheet N023 for Theorem 1; it could cite this paper instead.
