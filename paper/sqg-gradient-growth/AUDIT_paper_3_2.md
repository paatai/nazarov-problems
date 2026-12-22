Curated by Paata Ivanisvili

# Paper audit 2 of `paper/sqg-gradient-growth`, version 3 (draft 2)

Audited text: `main.tex`, md5 `9fbc012852d9a26f7630fbd94134977d`, 22 pages (the same file at the start, 09:26 PT, and at the end, 09:47 PT, 22 December 2026).

## 1. Verdict

**ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 10 MINOR.**

Theorems 1 and 2 (every exponent below 2/3) are correct as printed, and their proofs are complete. One intermediate formula, (6.12), is false as printed for small times; the bound that is used after it is right, and the repair is a minimum with 1. The other findings concern a condition that is not verified in the text (it holds), clarity, one clash of notation, and credit. All fixes are in `code_audit_v3_2/fixes.diff` (md5 60ab3ecd66e37f165b2c1ac42d10db36; `patch -p1` in the folder of the paper). With them the paper compiles without warnings and has 22 pages.

## 2. Line-by-line check of the statements

Every step was derived again. "Yes" means: the statement is correct as printed, and the printed proof is complete and correct.

| Statement | Result | What was recomputed |
|---|---|---|
| Theorem 2 (viscosity κ) | yes | the chain below; scaling from the periods 8π/3, 4π to 2π |
| Theorem 1 | yes | choice of κ = C₀/M; lower bound on the plane from Theorem 3; upper bounds are cited and known |
| Theorem 3 (torus and plane) | yes | the text is that of version 2; compared by `diff`, read once more |
| Prop. 3.1 | yes | transport of p; the convexity identity with a set D; the term with ℝ²∖D |
| Lemmas 3.2, 3.3 | yes | conjugate Poisson kernel; all cases of (a)–(d); the condition Z ≥ 2δ in (d) |
| Lemma 4.1 | yes, with M4 | projection of the equation; Schauder; ψ^e = O(b); both cases m = 1 and m < 1 in (c) |
| (4.5)–(4.12) | yes | Taylor expansions with the parities; directions of the flow at all four hyperbolic points |
| Lemma 5.1 | yes | identity (i) with all signs; the pairs across the jump of σ in (ii) |
| Lemma 5.2 | yes | list of the frequencies below 3/2; both Jacobians; cancellation of α₁β₁; the constant 0.179 |
| Lemma 5.3 | yes | the four fields; the logarithmic Hölder step; the third term in (ii) near y ∈ 2πℤ |
| Prop. 5.4 | yes, with M3 | 𝒢(Θ₀) = ℓ(0); every comparison of powers; that the constants in front of s are absolute; both rounds of the bootstrap |
| Lemma 6.1, (6.1) | yes | the envelope argument; the error Cκ^{3/2} ≤ κ inside the disc of radius κ⁴ |
| (6.2)–(6.9) | yes, with M2 | formula for u₂ on periodic functions; λ₀ = −∫K₁Θ_c; the value of w at t = 0 |
| Lemma 6.2 | yes | the sign of each term of D_tχ, in particular the three terms that are killed by (1−χ_j); x₁(t) ≤ κ^{27ε} |
| Lemma 6.3 | yes | all contributions of A, B, C in (i)–(iii) |
| Lemma 6.4 | yes, with M1, M5 | support of χ near (0,π); D_tχ ≤ 0; the list of the contributions to I |
| Lemma 7.1, Props. 7.2, 7.3 | yes | I₁–I₅ (antisymmetry and folding in I₃, Schur's test); all sizes; the recursion with N = 2m, m ≥ 7/ε |
| Section 7.3 | yes | the lower bound cbρκ² against Cκ^{2ε}bρκ² |

Constants: N, s, r₁ and C₂ depend only on ε, so all constants C do. The order of the choices (ε, then s, then r₁, then N, then κ) is consistent.

The draft differs from the proof in the target folder only by the changes that `STATUS.md` lists and by small changes of wording and added references; I compared the two texts token by token after undoing the renamings. None of these changes affects an estimate.

## 3. Findings (all MINOR)

**M1. Formula (6.12) is false for small t₁.** There A = (1+ε)t₁ − τ(4Y) + 1 is negative and e^{−(1+ε/4)λ₀A} is of the order 1/Y, while π−|y| ≤ π. For |y| ≥ π/2 the inequality is right, and for |y| ≤ π/2 one has π−|y| ≥ π/2. So one needs min{1, ·} in the two middle terms. The last bound κ^{1/3−18ε}, the only one that is used, holds.

**M2. The condition 7/10 ≤ λ ≤ 1 of Section 3.2 is not verified** where B is defined (after (6.8)). It follows from (6.7) and |λ₀−3/4| ≤ Cs^{1/4}. One clause is added.

**M3. (5.14): the constant in front of √P must be absolute.** Otherwise "for small s we obtain 0.1795" does not follow, because s would depend on a constant that depends on s. It is absolute, by the sentence before it; the fix says so.

**M4. Lemma 4.1, existence:** P′ acts on 𝒳, so one needs g(e+φ) ∈ 𝒳. This holds because g is odd. One sentence is added.

**M5. Lemma 6.4(ii):** χ_b is given only "for y > 0", but its value 0 for y ≤ 0 is used in the paragraph "The square". The formula gives 0 there; the fix says it.

**M6. Clash of notation in the proof of Theorem 1:** α is the exponent there, and at the end "(1.4) with α = ν = 1" means another α.

**M7. Credit for p.** The text says "up to the sign … in the form given by McIntyre and Shepherd". In fact p is exactly formula (5.15) of Killworth and McIntyre, with the same sign, and their (5.14) is the inviscid identity in Section 3.1. McIntyre and Shepherd's (7.11) is −p, which they interpret as a pseudomomentum. I read both formulas in the articles.

**M8. A missing predecessor.** To put a perturbation, small in L², at a hyperbolic point of a steady state that is stable in a symmetry class, and to deduce growth of the gradient, is the method of Denisov (2009) for the Euler equation on the torus (steady state cos x + cos y). Jeong, Yao and Zhou (2025) describe it in this way and extend it. One sentence and two references are added.

**M9. Energy–Casimir functionals.** "In their standard form such functionals give the stability of flows whose frequency is the lowest one" is true for sinusoidal flows, not for general steady states. The fix restricts the sentence to these.

**M10. House style:** "new as far as we know" → "new as far as we can tell".

## 4. Computations (evidence, not used in the paper)

All scripts are in `code_audit_v3_2/`; they were written for this audit, with their outputs.

- `exponents_audit.py`: all comparisons of powers in Sections 5–7 in exact arithmetic on (0,1/500], and the numerical constants of Lemma 5.2 with rational bounds: 0 failures.
- `two_modes_audit.py`: the formula for P′ holds for 300 random perturbations up to 2·10^{−14}. The norm of the bilinear form is 2.30122 (bound used: √5.2964 = 2.30139), the growth rate is 0.17889a (used: 0.179a).
- `fronts_and_cutoffs_audit.py`: the constants of Lemmas 3.2 and 3.3 stay between 0.12 and 4 for h/κ from 10^{−3} to 10^6; −∫K₁Θ gives 0.7500000000 for the pure mode; the cut-offs of Lemmas 6.2 and 6.4 satisfy D_tχ ≤ 0 at all 90 931 and 237 122 sample points with the worst perturbation of size bℒ. A control run with an inadmissible Y < bℒ² violates the sign, so the test can detect an error.
- `steady_state_audit.py`: numerical solutions of (4.4) for s between 0.1 and 0.00125. ‖ψ^e‖_∞/b lies between 3.3 and 3.5; (3/4−λ₀)/√s tends to 1.32, so the strain tends to 3/4, as Lemma 4.1(c) says, but slowly: the s of the proof is very small (about 10^{−6} for ε = 1/500). This does no harm, because s is fixed before κ. The identity of Lemma 5.1(i) holds up to 2·10^{−11}.

## 5. Literature and form

- Data of the six new references compared with Crossref: correct (Constantin–Majda–Tabak, Dritschel, Holm et al., Killworth–McIntyre, McIntyre–Shepherd, Wang–Zuo). Opened: Killworth–McIntyre (p. 478), McIntyre–Shepherd (Section 7), Wang–Zuo, He–Kiselev, Denisov, Jeong–Yao–Zhou; abstract only: Dritschel; bibliographic data only: Holm et al. The descriptions in the paper are right, apart from M7 and M9.
- The paragraphs "Upper bounds", "Lower bounds", "The inviscid equation" and the quotation are those of version 2, which two audits have checked; not opened again.
- Five searches on 22 December 2026 for lower bounds of this kind found no lower bound for G by a power of M.
- Abstract and introduction claim nothing beyond the theorems. The section on open questions says clearly that 2/3 is the limit of this construction only; its two reasons are correct heuristics.
- Author line, metadata and acknowledgment are as required. No undefined or unused references, no overfull lines.

## 6. For the merge

1. Replace the date line by "Version 3, 22 December 2026".
2. Remark 1.1 quotes three results from version 2 whose proofs are not in version 3 (the bound c(M/log M)^{1/2} for the multiples of one fixed function, and the two facts about small and moderate M). They are not used. So `main_v2.pdf` has to stay available, and the problem sheet should link it.

## 7. Disclosure

I wrote the blind reconstruction of the previous target (`sqg-gradient-growth-3`, exponents below 3/5, by another method). Between 09:08 and 09:16 PT, before this draft existed, I read the proof in `sqg-gradient-growth-4` and reported M1, the content of M7 and the second reference of M8 to the coordinator. No part of the audited text is mine. I did not open the report of the other auditor.
