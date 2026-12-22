Curated by Paata Ivanisvili

# STATUS — paper/jacobi-higher-order-szego

Status: draft 1, before the paper audits; the results are under check (07:45 PT, 22 December 2026).

- Title: "A Jacobi counterpart of Simon's higher-order Szegő conjecture". 23 pages, `amsart`, 20 references.
- Problem: N149 (stays partial). Targets: `jacobi-simon-counterpart`, `-2`, `-3`. Nothing is taken from `jacobi-higher-order-criterion`: that folder has statements for a blind check, but no audit and no reconstruction.
- No older paper of this collection treats this problem (search for sum rules, Killip–Simon, Verblunsky coefficients, higher-order Szegő in `paper/`), so this is a new paper.

| File | md5 |
|---|---|
| `main.tex` (1150 lines) | 8921fe9f5256b7a3716352ece6083cfa |
| `main.pdf` (23 pages) | 082c222b3a9b8be84bdda80bd87e8f1e |
| `code/kdv_certificate.py` (exact; part of the proof of Lemma 4.3), output in `.txt` | d27bd7788b77fb71cc647883ef16abff |
| `code/check_formulas.py` (numerical evidence only), output in `.txt` | be6d7ba2178ef48730ced67594cd4b66 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Sources

| Source | md5 |
|---|---|
| sheet N149, `problem.tex` | 17ad34e70020ad6568d8f5cb7abb401b |
| target 1: `constructor_A.md` (C1) | 07c879ecbf486530619fbbb2c9e431ed |
| target 1: `audit_hostile_A.md` (H1), `blind_reconstruction_A.md` (B1) | f59edea02d1f238884b9e4a4172ee819, 1f14db79fd3dad10cb115a683d8a1f99 |
| target 2: `constructor_A.md` (C2) | dde3ab42d8d810e0675428d8380e2bcc |
| target 2: `audit_hostile_A.md` (H2), `blind_reconstruction_A.md` (B2a), `blind_reconstruction_B.md` (B2b) | 9f5344d0308f36a4dc4c9c131a233292, 58d7b1cd97ff2bcbf35c6657098f287d, 92c62ae4de22c4c090dc6a2cb8775074 |
| target 3: `constructor_A.md` (C3) | 53fdd1a230e770597e8efd4aae4de2db |
| target 3: `audit_hostile_A.md` (H3), `blind_reconstruction_A.md` (B3) | 8976e35d70f849c161217cd5876bb5c0, d3b7cbabb51f4a2a8a0fda1a5734a262 |

## Map: statements of the paper, the sheet, and the proofs

| Paper | Sheet N149 | Proof in the paper |
|---|---|---|
| Theorem 1(a) (a priori ℓ⁴) | Theorem 1 | B1 §§3–4, with a new derivation of the cubic symbol (Lemma 2.6) |
| Theorem 1(b) (double zeros, also at ±2) | Theorem 2 | B1 §10 (amplitudes, cubic part, localization); the quartic form by a new, shorter argument (Lemma 4.2); the inequality at ±2 as in C1 Lemma 11.2 with a new exact certificate (Lemma 4.3) |
| Theorem 2 (multiplicity ≥ 4: no exponent) | Theorem 3 | C1 §9 in outline; new: Q_A = 0 by energies of periodic matrices (Lemma 5.1); J' is the matrix J(α) (remark in H1, Section 5) |
| Theorem 3 (multiplicity 4 at 0) | Theorem 8 | B2b, Sections 1–3 |
| Theorem 4 (bounded variation modulo a period) | Theorem 6 | C2 §§4, 6 and B2a §§1, 2, 4 |
| Theorem 5 (cubic term) | Theorem 11, first part and (a) | B3 §§4–6, reduction to periodic matrices by Theorem 4 (as in C3) |
| Theorem 6 (failure in both directions) | Theorem 10 and 11(b) | B3 §7 |
| Proposition 7.2 (first differences in ℓ²) | Theorem 5 | B2a §3 |
| Proposition 7.3 (no exponent, exceptional case) | Theorem 7, first part | C2 §7 |

The fixes of the three hostile audits are in the text: credits (Kupin 2004 and 2005, Laptev–Naboko–Safronov, Safronov, Golinskii–Zlatoš, Lukic 2011, 2013 and 2016, Yan 2026 with rotation *and* constant phase), "in general false" instead of "false for every A", a condition on α for matrices with spectrum [−2,2] only, no claim for multiplicities larger than 6.

## Deviations from the reports (new arguments; please check them line by line)

1. **Lemma 2.6** (cubic symbol). The formula is C1 Lemma 4.2 = B1 Proposition 4 (both proved by long computations). Here it follows from three facts: J(α) and J(−α) have the same discriminant (Lemma 2.4); the energy of a periodic matrix depends only on the discriminant (Lemma 2.2); the expansion of the Geronimus relations to second order (2.16).
2. **Lemma 4.2** (lower bound for the quartic form). C1 uses test sequences and the growth of solutions, B1 an identity for a constant background. Here: energies of periodic matrices to leading order for roots of unity, and an approximation of the angles that keeps all resonances of length at most 4.
3. **Lemma 4.3** (coercivity at ±2). Same method as C1 Lemma 11.2, but with another auxiliary function; the inequality becomes the positivity of one polynomial of degree 10 on [−1,1] with integer coefficients, which is visible from its Bernstein coefficients.
4. **Lemma 5.1(a)** (Q_A(η) = 0 for multiplicity ≥ 4). Replaces the computer algebra identity in C1 Lemma 9.1 and the curve argument in B1 Proposition 11.
5. **Theorem 2(b)**: J' = J(α) with α a decaying wave; so J' has the spectrum [−2,2].
6. **Theorem 6** is stated for every angle in πℚ and with no upper bound for the multiplicities. C3 has this generality only for the angles π/4 and π/3 (Corollary 2 there assumes multiplicities ≤ 3 on the circle); B3 proves it without a bound and says so. So the general form has one full proof (B3) and the proof here.

Points 1–5 concern proofs only; the statements are those that were checked twice.

## What a referee should check first

1. Lemma 2.6 and Lemma 2.7 (the values of the symbol at zeros of a, in particular when a frequency is 1 or −1).
2. Lemma 4.2, Step 2; Lemma 4.5 (the ideals in the cases (i)–(iii) and the constants in T_res); Section 4.4 (order of the choices: ε, then δ).
3. Lemma 5.1(a) and the sums in the proof of Theorem 2.
4. Lemma 6.3 and Proposition 6.5, Step 2 (sign of the cubic terms).
5. Lemma 8.1 (cancellation of the terms that shift the gap); Proposition 8.3 (use of multiplicities ≤ 3 on the circle).
6. Proof of Theorem 5, Step 1 (critical points that are not multiples of π/N).

`code/check_formulas.py` tests (2.7), (2.16), (4.1) (there is equality to leading order), the cross term of Lemma 4.5, Lemma 6.4 and Lemma 8.1 numerically.

## Not in the paper

- Sheet Theorem 4 (circle, all multiplicities 1) and Theorem 9 (circle, multiplicities 2 and 1 at opposite points): they concern the circle only. The proof of Theorem 9 is short with Lemmas 6.1–6.3 for complex m_n (B2b, Section 4). They could be added (about 3 pages) or go into a separate note.
- Second part of sheet Theorem 7 (equal multiplicities, bounded variation modulo a period: the condition is dj ∈ ℓ^{μ+2}).
- The example of H3 (F4) for multiplicity 8, and the version of Theorem 5 for complex coefficients on the circle: only one check each.

## What the paper calls open

The condition for all J of the class when A has a zero of multiplicity at least 4 in [−2,2] and is not as in Theorem 3, even for one zero of multiplicity 4 at a point different from 0 (Sections 1.6 and 10). Also: whether (1.10) is right for all α → 0; a formulation in p_n and q_n; multiplicities larger than 6; the exceptional case with equal multiplicities; zeros at ±2 for general J.

## Bibliography

Data of all journal papers checked against Crossref (22 December 2026), preprints against arXiv. Opened at the statements used: Nazarov–Peherstorfer–Volberg–Yuditskii (version 3 on arXiv: Theorem 1.4, formulas (9)–(11), Corollary 2.3, Theorem 6.4, Lemma 6.8, Section 6.3), Lukic 2011 (Theorem 1.2), Lukic 2013, Lukic 2016 (Theorem 1.1), Breuer–Simon–Zeitouni (Theorem 9.1), Golinskii–Zlatoš (Theorem 1.4), Yan 2026. Numbers taken from the hostile audits, whose authors opened the papers: Kupin 2004 (Theorem 0.1), Kupin 2005 (Theorem 3, Corollary 4), Laptev–Naboko–Safronov (Theorem 1.2), Safronov 2004 (Theorem 0.1), Denisov 2004. Not opened: Simon's books (Section 2.8; Theorem 13.1.7 as on the sheet), Teschl's book (standard facts on periodic matrices), Denisov–Kupin, Gamboa–Nagel–Rouault, Simon–Zlatoš, Yan 2018 (as in the audits).
