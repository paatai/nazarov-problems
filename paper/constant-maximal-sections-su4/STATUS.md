Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-su4`

Status: DRAFT, paper audit pending

- **Title:** Convex bodies with SU(4)-symmetry, constant maximal sections and constant projections. **Version:** draft 1, 30 December 2026, 10:02 PT. **Pages:** 10, 17 references, `amsart`.
- **Problem:** N110 (Bonnesen's question). **The question stays open**; the abstract and Sections 1.1 and 7 say so.
- **Target:** `targets/constant-maximal-sections-2/`, texts A13 (Corollary 50), A16 (Theorem 58, Corollary 62) and the blind reconstruction of A16.
- `main.tex` md5 `47dbb2680d9e5c6b8767df95b68f2486`, `main.pdf` md5 `46efadd83ac22e25c16de29cd5041fbe` (changes with every build). Built with three runs of pdflatex: no errors, no undefined references, no overfull boxes. (The build program of the collection was not available on the machine of the integrator.)
- `code/check_identities.py` md5 `e2cbc34056e6ca69db0b1e262a315fc6`: exact checks of the formulas; evidence only. No proof in this paper uses a computer. (Two quoted results, for SO(3) in [Sym] and for F₄ in [N110], are computer-assisted.)

## Statements

| Paper | Source | Comment |
|---|---|---|
| Theorem 1.1 | A16, Theorem 58 | stronger form of the blind reconstruction: P_K constant on S(E), M_K constant only on the symmetric directions (tr u³ = 0) |
| Corollary 1.2 | A16, Theorem 58 | |
| Theorem 1.3 | A13, Corollary 50 with A16, Corollary 62 | same content; the list of the open cases is written out |
| Corollary 1.4 | A16, Corollary 62 | 3 ≤ d ≤ 8 |

## The proof

The proof of Theorem 1.1 is that of the blind reconstruction (`blind_reconstruction_A16.md`), because it is much shorter than the proof in A16 and gives more. **Changed by the integrator, and so far read by nobody else:**

1. *Lemma 3.3 and Proposition 3.4.* The blind reader proves the concavity of g on the chamber with exact computer algebra (principal minors of the Hessian). Here X − g is written as a sum of functions ℓ⁴/(ℓ₁ℓ₂ℓ₃). So no computer is needed, and the case of equality is simple.
2. *Lemma 3.9.* The mean value of g is calculated by hand: J = 64/63 − 26√2/105.
3. *Lemma 4.1.* The information about the sections is used in the form "integrals against r⁵h(ϑ)"; the operator (∂²+1)(∂²+9)(∂²+25) in place of a formula for the Fourier coefficients.
4. *Section 6.* The classification behind Corollary 50 is written out with multiplicities and dimensions.

## Points to attack

1. (3.6)–(3.8): the decomposition of X − g, and that all linear forms are positive for X > Y > Z > 0; the passage to the whole chamber (Step 3) and the case of equality (Step 4).
2. Lemma 3.2: Υ is only C¹ with bounded second derivatives; V is Lipschitz up to the walls, so the divergence theorem has no terms on the walls.
3. Lemma 4.1: constant 6/5 in (4.2); q has the period π; Fourier coefficients of |sin|⁵.
4. Section 5, Step 1: the outer normal at a point of the chamber lies in the same chamber. Step 2: all integrals converge absolutely, also for F ≠ {0}.
5. Lemma 3.9: sign and value of J.
6. Theorem 1.3: definition of the irreducible factors; the list of the symmetric spaces with restricted roots of type A, D, E₆ (Helgason, Table VI); −1 in the Weyl group.
7. Quoted, not proved here: [Sym] = `paper/constant-maximal-sections-symmetry` (final), Theorems 1.1, 1.2, Corollary 1.3; [N110] = `constructor_A9.md`, Theorem 39, for Sp(3) and F₄ (audited twice; computer-assisted for F₄).
8. The sentences in Section 7 (1) and (2). The local form in (2) was proved by the hostile auditor of A16 and checked by the integrator only.

## References

All quotations were checked in this session or for the companion paper. [HC57], [IZ80], [Dad85], [CDKW14], [KZ23], [MZB17]: data base Crossref. [Hel78, Table VI] was compared with Table 1 of Berndt and Olmos (arXiv:1405.0598) and with Table 1 of arXiv:cond-mat/0205288 (same root systems and multiplicities); the dimensions were calculated again. [Bou68] was not opened; the statement about −1 is standard. One more short search on 30 December 2026 (10:02 PT) found no earlier result on bodies with SU(4)-symmetry.
