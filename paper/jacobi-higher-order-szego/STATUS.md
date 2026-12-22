Curated by Paata Ivanisvili

# STATUS — paper/jacobi-higher-order-szego

Status: draft 1, before the paper audits

07:59 PT, 22 December 2026.

- Title: "A Jacobi counterpart of Simon's higher-order Szegő conjecture". 23 pages, `amsart`, 21 references. It is longer than usual, because it has six theorems with complete proofs.
- Problem: N149 (stays partial). Targets: `jacobi-simon-counterpart`, `-2`, `-3`. Nothing is taken from `jacobi-higher-order-criterion`: that folder has statements for a blind check, but no audit and no reconstruction.
- No older paper of this collection treats this problem (search for sum rules, Killip–Simon, Verblunsky coefficients, higher-order Szegő in `paper/`; the only hit, `gef-normality`, is about sum rules for zeros of an entire function). So this is a new paper.

| File | md5 |
|---|---|
| `main.tex` (1157 lines) | 155dfc95156e87b18ca1ab3b9e3814f7 |
| `main.pdf` (23 pages) | b7f2161971780026f17fb90621df4da3 |
| `code/kdv_certificate.py` (exact; part of the proof of Lemma 4.3), output in `.txt` | d27bd7788b77fb71cc647883ef16abff |
| `code/check_formulas.py` (numerical evidence only), output in `.txt` | be6d7ba2178ef48730ced67594cd4b66 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Versions of the text

Earlier versions of the draft were in this folder; from 07:44 to 07:57 PT it was `main.tex` 8921fe9f5256b7a3716352ece6083cfa. The first paper audit (folder `code_audit1/`, there since 07:54 PT) has probably started from that one. The version in the table above is in the folder since 07:58 PT and stays unchanged until the audits are done. No proof changed. All differences between the two:

1. Theorem 6: the zeros of A are now bounded as in Theorem 5 (μ(x_0) = 6 in (a), μ(2) = 2 in (b)). The form without upper bounds, which was the theorem before, is now Remark 1.1; the first sentence of Section 9 says that it is what is proved there.
2. After Theorem 6: "up to a sequence in ℓ²" added to the sentence on the correction α' − α (for general angles in (b) the cubic term also has parts at ±3θ_0 of size O(r̃_n³)).
3. Section 1.4: credits added for Laptev–Naboko–Safronov (Theorem 1.1), Kupin 2003 and the test sequences of Lukic 2016; Safronov's theorem stated for squares A = W².
4. Section 10, item 4: Theorem 5 removed from the list (it needs multiplicity at most 2 at ±2), Proposition 7.3 and the example (2−x)⁴(2+x)² added.
5. One new reference (Kupin 2003), so the numbers from [7] on are larger by 1.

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
| Theorem 6 (failure in both directions), all multiplicities bounded as in Theorem 5 | Theorem 11(b), with the sequences of Theorem 10 | B3 §7 |
| Remark 1.1 (Theorem 6 without upper bounds for the multiplicities) | Theorem 10 for the angles π/4 and π/3 only | B3 §7 |
| Proposition 7.2 (first differences in ℓ²) | Theorem 5 | B2a §3 |
| Proposition 7.3 (no exponent, exceptional case) | Theorem 7, first part | C2 §7 |

**Fixes of the hostile audits, all in the text.**

- H1: F1 (Kupin 2004 assumes that J − J_0 is compact), F2 (Laptev–Naboko–Safronov, Theorem 1.1), F3 (double zeros at rational angles follow from the case U_l²), F4 (test sequences: Lukic 2016). F5 and F6 concern the sheet and comments in code.
- H2: F1 (the density uses the mean of p_n and p_{n+1}, see Proposition 7.2), F2 ("for large k" in Theorem 4), F3 (the exceptional configuration stays open for other x_0, Section 10, item 3), F4 (Kupin 2003, 2004, 2005, Lukic 2013, 2016), F5 (N ≥ 1 in Proposition 7.3; the example (2−x)⁴(2+x)², Section 10, item 4).
- H3: F1 ("in general" false, not for every A), F2 (a condition on α, for spectrum [−2,2], proved for bounded variation modulo a period), F3 (credit to Lukic for the mechanism and exact credit to Yan), F4 (no claim for multiplicities larger than 6), F5 (rotation and a constant of modulus 1).

## Deviations from the reports (new arguments; please check them line by line)

1. **Lemma 2.6** (cubic symbol). The formula is C1 Lemma 4.2 = B1 Proposition 4 (both proved by long computations). Here it follows from three facts: J(α) and J(−α) have the same discriminant (Lemma 2.4); the energy of a periodic matrix depends only on the discriminant (Lemma 2.2); the expansion of the Geronimus relations to second order (2.16).
2. **Lemma 4.2** (lower bound for the quartic form). C1 uses test sequences and the growth of solutions, B1 an identity for a constant background. Here: energies of periodic matrices to leading order for roots of unity, and an approximation of the angles that keeps all resonances of length at most 4.
3. **Lemma 4.3** (coercivity at ±2). Same method as C1 Lemma 11.2, but with another auxiliary function; the inequality becomes the positivity of one polynomial of degree 10 on [−1,1] with integer coefficients, which is visible from its Bernstein coefficients.
4. **Lemma 5.1(a)** (Q_A(η) = 0 for multiplicity ≥ 4). Replaces the computer algebra identity in C1 Lemma 9.1 and the curve argument in B1 Proposition 11.
5. **Theorem 2(b)**: J' = J(α) with α a decaying wave; so J' has the spectrum [−2,2].
6. **Remark 1.1** is the only statement that goes beyond what both checks cover. C3 and H3 prove Theorem 6 for all angles in πℚ if the multiplicities are at most 6 in (−2,2) and at most 2 at ±2, and without these bounds only for the angles π/4 in (a) and π/3 in (b). B3 proves it for all angles without the bounds. Section 9 of the paper contains a complete proof of the general form; please check it as such.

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

The condition for all J of the class when A has a zero of multiplicity at least 4 in [−2,2] and is not as in Theorem 3, even for one zero of multiplicity 4 at a point different from 0 (Sections 1.6 and 10). Also: whether (1.10) is right for all α → 0; a formulation in p_n and q_n; multiplicities larger than 6; the exceptional case of Theorem 2 (equal multiplicities on the grid, and other positions of the zeros); zeros of multiplicity at least 4 at ±2 for general J. A result on general J for multiplicity 4, if one is found, belongs to a later version.

## Bibliography

Data of all journal papers checked against Crossref on 22 December 2026 (one difference: Crossref has 1999 for Teschl's book, the paper has 2000).

- *Opened at the statements used* (journal version, arXiv version or preprint of the authors): Nazarov–Peherstorfer–Volberg–Yuditskii (version 3: Theorem 1.4, formulas (9)–(11), Corollary 2.3, Theorem 6.4, Lemma 6.8, Section 6.3), Laptev–Naboko–Safronov (Theorems 1.1, 1.2), Safronov 2004 (Theorem 0.1, Remarks 1, 2), Golinskii–Zlatoš (Theorem 1.4), Simon–Zlatoš (Theorems 1.2–1.4, with Simon's theorem for one point), Lukic 2011 (Theorem 1.2), 2013, 2016 (Theorem 1.1 and Section 1), Yan 2018 (Theorem 4), Yan 2026, Breuer–Simon–Zeitouni (Theorem 9.1), Denisov–Kupin (introduction, Theorem 2.3), Gamboa–Nagel–Rouault (introduction).
- *Not opened by the writer; statements as in the hostile audits, whose authors opened them:* Kupin 2003, 2004 (Theorem 0.1), 2005 (Theorem 3, Corollary 4), Denisov 2004.
- *Not opened:* Simon's two books (Section 2.8; Theorem 13.1.7, as on the sheet), Teschl's book (standard facts on periodic matrices), Killip–Simon (the well-known main theorem).
