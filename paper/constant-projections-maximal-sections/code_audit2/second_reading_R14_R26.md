Curated by Paata Ivanisvili

# Second reading of the two optional sections (ℝ¹⁴ and ℝ²⁶ without closeness to the ball)

22 December 2026, 14:00–14:25 PT. Audit 1 (Section 4) asks that the second auditor reads its two sections before they are used. This is that reading; it is not a part of `audit2.md`, and **nothing of it is in the final `main.tex`**.

| Text | Result |
|---|---|
| `code_audit1/section_R14.tex`, md5 494997a8e40c32762017938b7bfa13a7 | read line by line: every step correct. All integrals, the functions f, f₂, f₄, the functional of order 4, equation (B) and the moment bounds recomputed exactly (`check_section_R14.py`) |
| `code_audit1/section_R26.tex`, md5 a661b542f81d5640dfba31b3ebd6bf08 | read line by line: every step correct; one wording to change (below). The computer algebra recomputed without `r26.py` and by another method (`check_section_R26.py`) |

**ℝ²⁶, what was checked.** *By hand:* Lemma 10.1 (the adjoint map, the action of the stabilizer on ℝ⁹, the Dirichlet law from the Laplace transform of the Riesz measure, the density with the constant 184800); formula (10.1); the term with T⁸ (triangle integral 3!3!/8!, uniform error); Lemma 10.3 (scaling of the maximum point, the coefficients N₁ to N₄); the bound C|u₂|⁸ for the term with j₁, also where α+β < |u₂|; the passage to all invariant bodies; Lemma 10.5; the integration by parts and the polynomials p₁, p₃, p₄; Lemma 10.6 (a), (b), (c); all estimates of Lemma 10.7 and of the last proof. *By computer:* the 20 integrals over the rectangle by Gauss quadrature with 60 digits, turned into rational numbers and tested at one more point; from them ψ₁ to ψ₄, H, L₁ to L₄, p₂, φ, φ″; the positivity of the quadratic, the quartic and of B − 28/(1+r); the majorants and the moment inequalities. Tests: the unit ball in all orders up to 8 and in P_K(q); the moments of order 0 to 4 of the law in Lemma 10.1 against the exact values for F₄ (1, 0, 1/26, 3/728, and the third moment is a multiple of F(u)F(x)). Everything agrees with the printed text. The final factor is at most 12.96/14 (text: 13.04/14).

**One wording (Section 10.2).** ℓ₈ is applied to P_K(u_ε), which for a general body has only a Taylor expansion at ε = 0. So "for w(ε) = … we have ℓ₈(w) = …" has to be "we put", with the remark that for functions of class C⁸ this is the number of (7.1). It is included in the patch.

**Patches for the final text** (`main.tex` md5 80af249b30506caf304edaa800ab2128; the patches of audit 1 are for an earlier state): `patch -p1 < code_audit2/optional_both_final.diff` (ℝ¹⁴ and ℝ²⁶, 34 pages; then `code_audit1/r26.py` and `r26.txt` have to be copied to `code/`), or `patch -p1 < code_audit2/optional_d14_final.diff` (only ℝ¹⁴, 30 pages). Both tested: no warnings, no overfull boxes.

**State of the results** (`targets/maximal-sections-cartan/`): hostile audits A4 (13:05 PT) and A5 (13:52 PT) VALID; blind reconstructions A4 (13:52 PT) and A5 (14:16 PT) VALID, level 1, with complete proofs. Recorded at 14:20 PT (`AUDIT.md`, Part II; sheet N110, item (vi)).
