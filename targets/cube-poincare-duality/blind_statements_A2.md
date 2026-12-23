Curated by Paata Ivanisvili.

# Blind reconstruction A, level 2 — statements of the key lemmas (target `cube-poincare-duality`)

Level 1 proved C1–C4 and C6 for p ∈ [54/29, 2] in all dimensions and for p ∈ [4/3, 2] in dimensions n ≤ 6. For the missing range this file gives the statements
of the key lemmas of the constructor's proof, without proofs. The allowed and forbidden files are the same as in `blind_statements_A.md`; in addition this file may be read.

Notation as in `blind_statements_A.md`. P_t = e^{−tΔ}. For REAL g on the cube put b = Tg = ∇Δ^{−1}(g − 𝔼g) and

    F(g) = 𝔼g⁴ − (𝔼g)⁴ − 𝔼|Tg|⁴ .

**K1 (heat flow inequality).** For every n and every real g,

    𝔼 g³Δg − 𝔼|b|²⟨b, Δb⟩ + 4F(g) ≥ 0 .

(The left side is −(1/4)(d/dt)F(P_t g) at t = 0, plus 4F(g).)

**K1′ (format of a certificate, given as a hint).** Write v_∅ = 𝔼g, v_S = ĝ(S)/|S|. The left side of K1 is a sum of squares of local quadratic expressions
Σ_{A+B=U} v_A v_B φ_I(A,B), where I runs over tuples of at most three distinct indices and the entries of φ_I(A,B) are polynomials of low degree in |A|, |B|, |A∩B| (depending on which of the
sets contain the indices of I); the coefficient matrices are fixed positive definite rational matrices of size at most 4 that do not depend on n or U. The identity behind it is a polynomial identity in the numbers of
elements of the seven possible types, so finitely many configurations suffice. Pairs with one empty set need their own coordinates.

**K2 (quartic inequality).** F(g) ≥ 0 for every n and every real g, with equality if and only if g is constant or g = c x_j.

**K3 (interpolation for real functions, constant 1).** Let R be a linear map from the real functions on a finite measure space to functions on a finite measure space with values in a Euclidean space, with
‖Rg‖₂ ≤ ‖g‖₂ and ‖Rg‖₄ ≤ ‖g‖₄ for all real g. Then ‖Rg‖_q ≤ ‖g‖_q for all real g and all 2 ≤ q ≤ 4. (So the complex case of the quartic inequality is not needed for C1–C4 and C6.)

**K4.** K2 and K3 give C3 for 2 ≤ q ≤ 4 (apply K3 to g ↦ (𝔼g, Tg) on the disjoint union of a point and the cube), with the equality cases, and so C1, C2, C4 and C6 on the whole range 4/3 ≤ p ≤ 2.

## What to deliver
Prove K1–K4 (your own certificate for K1, or any other proof of K2 for real g and all n), or say precisely what fails. The finite computation must be exact, with a script in `code_blind_A/` and a statement of why finitely many
configurations suffice. Append a section "Level 2" to `blind_reconstruction_A.md` and update its verdict table (say which parts are level 1 and which are level 2).
