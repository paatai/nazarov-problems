Curated by Paata Ivanisvili

# STATUS: "Turán's lemma for measurable sets: clustered frequencies and blocks of a progression", version 1.0

**Status: DRAFT, paper audit pending**

Version 1.0, 30 December 2026, 05:11 PT. Problem N129; it stays open, and the paper says so (Section 1.3).

| | |
|---|---|
| Pages | 21, `amsart`, 23 references |
| md5 | `main.tex` c70c4af82f50cb76f6729137de147c7a (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, four runs; no undefined references; two overfull boxes of 2.0 and 3.8 pt |
| Sources | `targets/turan-constant-four-M/`: `constructor_M2.md` 1e27d451d0295fe12bbcaf90a794c885, `audit_hostile_M.md` 007736c89a1d041448b81d2cc57c759b, `blind_reconstruction_M.md` fc9d1374df69a254e05812ebb6f7b2fd; `targets/turan-constant-four-P/`: `constructor_P.md` 2e60f565fbd8a3c292616623998de4e2, `audit_hostile_P.md` 4e1348f4d99735f3eebe43f21bc02506, `blind_reconstruction_P.md` b052967ba7b014b161194da5e50185a9 |
| Companion | `paper/turan-constant-four-sets` (line C2). Two papers were made, because the methods are different: determinants and zeros here, removal of frequencies there |

## Content and origin of the proofs

| Statement | In the targets | Proof taken from |
|---|---|---|
| Theorem 2.1, Propositions 2.2, 2.3 | Theorem W of M; Proposition 2.1 of P | both blind readers; coinciding zeros by density (hostile M, issue 1); polynomials as a limit of different exponents (blind P), so the case h = 0 of the quoted theorem is not needed |
| Lemma 3.1, Proposition 3.2 | Lemma J, Proposition P of M | blind M, with μ_* + Σ1/m_s + (k−1)/abs(β) |
| Theorem 1.1 | M1, M2 | blind M; one formula with the numbers 3 and 16 |
| Lemma 4.1(b), Theorem 1.2, Corollary 1.3 | Lemma R, M4, M5 | hostile M, Section 3.5 (exact constant 4), and blind M; **joined by the integrator** |
| Theorem 1.4 | M3 | hostile M, Section 3.5 (exact constant 4); elementary estimate in place of the inequality of Montgomery and Vaughan (blind M) |
| Theorem 1.5, Corollary 1.6 | Theorems L, L⁺ of P | blind P: 1.81 in Proposition 8.2, C = 15; the factor 8 became 1 |
| Theorem 1.7 | Theorem D of P | both texts; constant c_n(r) in place of (4r)^{n−1} |

**Second reading by the same reader.** When the text was complete, the integrator read Sections 4 to 9 again, line by line, with all constants. No error was found. This does not replace an independent check.

## Points that a paper auditor should attack

1. **Theorem 1.2** (Section 6): this common form of M4 and M5 is in none of the checked files. Order of the constants κ_*, θ, R, κ_1, n_0; Lemma 6.2; the step (6.2).
2. **Theorem 1.4** (Section 7): only the hostile auditor wrote the version with the exact constant 4. Choice of R and T, inequality RGτ ≥ 6k, use of Lemma 4.1(b) for δ_0/2.
3. Section 2: conventions of the quoted theorems of Mukhin, Tarasov, Varchenko and of Karp, Mukhin, Tarasov; (2.5)–(2.8); the limit in Proposition 2.3.
4. Lemma 3.1, Step 3: Schur–Weyl duality and the partial traces.
5. Section 8.3: the measure of E' in Case 2, the points w_l, the number 15; Section 8.4: (8.9), (8.10).
6. Section 9.4: the case that Z_1 is empty; Section 9.5: Pólya's factorization.
7. Section 1.3: is the list of open cases correct, and are the examples (a)–(c) really open?
8. Not verified in the original: the page numbers of [Po]; [Ra, Theorem 5.3.2] was seen through a thesis.

`code/constants.py` checks all decimal constants. `targets/turan-constant-four-M/code_integration/check_paper.py` tests (2.2), Lemma 3.1, Propositions 3.2 and 8.2 in the printed form with random data; no violation. This is evidence only.
