Curated by Paata Ivanisvili

# STATUS: paper/fiid-two-phase-colourings

Status: draft 1, before the paper audits. **It waits for the target checks** (hostile audit and blind reconstruction of `targets/fiid-colouring-2` are running). Nothing in this draft counts as verified before both checks are finished.

- Title: *Factor of i.i.d. colourings of the regular trees of degree 7 and 10*. Problem N193.
- 15 pages, 16 references. Version of 06:52 PT, 22 December 2026 (first version 05:17 PT; since then two clarifications: the round in which a scripted vertex leaves, in Section 2.2, and the exact treatment of 0 in the interval arithmetic, in Section 5.2).
- Target: `targets/fiid-colouring-2`. Source: `constructor_A.md`, md5 d5fbecb97a1cf4ae9f67ac4c3200f703.

| file | md5 |
|---|---|
| `main.tex` | d5da459501dd2bca76713a83376aa5f6 |
| `main.pdf` | 1be36c22b10bf6c48f48ea1299c4bc32 |
| `code/certificate.cpp` | ca482c484f0e23e4e13ba1eb3b820b90 |
| `code/phase1.py` | 1131ebc30d1f82e858209c7a6635c059 |
| `code/second_check.py` | fa1607228c882716a3b25da963c98d90 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build.

## Results in the paper
1. Theorem 1.1: four colours are the least number for d = 7, five colours for d = 10, for all automorphisms and for every group that acts simply transitively on the vertices.
2. Corollary 1.2: the Bernoulli shifts of the free group with five generators have measurable chromatic number 5, and approximate measurable chromatic number 5.
3. Theorem 3.2: the criterion for the two-phase rule (spectral radius less than 1 along the largest solution of x = G(x,t)); proof without computer.
4. Proposition 5.1: the hypothesis of the criterion holds for (d,q) = (7,3) and (10,4); finite computation with interval arithmetic.

## Programs (folder `code`)
Commands, for d = 7 (for d = 10 replace 7 by 10 and 3 by 4):

    g++ -O2 -ffp-contract=off -o certificate certificate.cpp
    python3 phase1.py 7 thresholds_7.txt enclosures_7.txt
    ./certificate 7 3 thresholds_7.txt enclosures_7.txt grid_7.txt
    OPENBLAS_NUM_THREADS=1 python3 second_check.py 7 3 thresholds_7.txt grid_7.txt

The outputs of the last two commands are in `certificate_7.out` and `second_check_7.out`. `certificate.cpp` and `second_check.py` are new versions of the programs of the target folder: same formulas, notation of the paper, the grid is now an input, and condition (a) of Lemma 5.2 is checked with the upper bounds of the paper. Both were run again for both degrees, with the result "verified". Both programs come from the same author. An independent program is part of the hostile audit of the target.

## Deviations from the report
1. Other names: the types a_n, b_n, c_n, d_n, L of the report are r_n, b_n, c_n, s_n, e in the paper; the numbers phi_n are nu_n; the polynomials B_n(i) are R_n(i); the thresholds c_n are theta_n.
2. Lemma 2.1 of the paper is only the half of Lemma 2 of the report that the proof needs: if an edge of F has the type kappa, then the event V_kappa occurs and the process on one side is the standard one. The converse, that is, the independence of the two sides of an edge, is not used. The proof is now a comparison of "scripts" for the outer vertex and is shorter.
3. The proof of Lemma 2.2 (law of the types) is rewritten: the event V_kappa is decomposed into finitely many events of product form.
4. Lemma 5.2 (Lemma 8 of the report) has one family of upper bounds instead of two.
5. The condition of the criterion is stated with the spectral radius; the equivalence with the form in the report is proved after Theorem 3.2.
6. The simulations of the report are not in the paper.

## What a referee should check first
1. Lemma 2.1, in particular the types r_n and s_n, and the application to the edges (v,w) inside a process on one side of an edge.
2. Lemma 2.2, Step 4: the contributions, in particular the case that w remains available while v leaves; Step 5: no circularity in the definition of nu_n.
3. Lemma 4.2, Case 1: the times U_v depend on the degree in F, so all estimates are made given the types.
4. Lemma 5.2 and the evaluation on boxes (5.1); the rounding in the programs.
5. The citation of [C, Theorem 1.5] for the lower bound (companion paper, final).

## Bibliography
Checked with Crossref or arXiv on 22 December 2026: Wormald 1995; Duckworth and Zito 2009; Hoppen and Wormald 2018 (Table 8.1 read in arXiv:1308.0266); Kemkes, Pérez-Giménez and Wormald 2010 (Theorem 1 read in arXiv:0812.2937); Shi and Wormald 2007. The other entries are copied from the final companion paper.

## Disclosure
While looking at the list of files of the target folder at 04:39 PT I also saw the last six lines of the output file `code_audit_A/formulas_check.txt` of the running hostile audit (a comparison of formulas with a simulation, no error reported). Nothing from it was used.
