Curated by Paata Ivanisvili

# Errata and additions to constructor_B4.md, constructor_B5.md, constructor_CS2.md (N017, 30 December 2026)

The three files are the audited texts and stay frozen. The numbers I1 to I6 and R1 to R3 are those of `audit_hostile_B4_B5_CS2.md`; E1 was found by the integrator. No theorem and no proof is wrong; the list contains wording, references and one small gap (I2). "Paper P" is `paper/two-weight-polynomial-tests`, "paper C" is `paper/two-weight-no-finite-certificate`; in both papers everything below is carried out.

## Corrections

**I1** (`constructor_B4.md`; name; to be fixed). Carried out in paper P: Section 1.4, Remark 2.4.
- Old: "(b) The quadratic A_p condition with absolute values holds: (0.1) and its dual hold with g = 1 and with |k(x,y)| in place of k_{a,b}(x,y)."
- New: "(b) The quadratic tests on 1_R hold even for the positive operators with the kernels |k(x,y)|, |k(y,x)|. (This is weaker than the quadratic A_p condition (0.2) of Part A, which fails for this pair, since k vanishes on {x₁ = y₁}.)"

**I2** (`constructor_B5.md`; small gap; to be fixed). Carried out in paper P: Lemma 5.1 and the remark after it.
- Old: "*The regularity condition in (a)* holds for every Ω that is definable in an o-minimal expansion of the real field, in particular for all functions built from analytic functions, exp and log. Proof: such an expansion may be enlarged by exp (Speissegger, J. reine angew. Math. 508 (1999)), and"
- New: "*The regularity condition in (a)* holds for every Ω that is definable in an o-minimal expansion of the real field, for example in ℝ_{an,exp}: functions that are obtained from restricted analytic functions (analytic near a compact box, restricted to it), exp and log by finitely many algebraic operations and compositions. Proof: the Pfaffian closure of such an expansion is o-minimal (Speissegger, J. reine angew. Math. 508 (1999), 189–211); it contains exp and arctan, hence log and the restrictions of sin, cos to bounded intervals, so t ↦ log|Ω_{θ₀,e}(t)| is definable in it. Moreover"

**I3** (`constructor_B5.md`; reference; to be fixed). Carried out in paper P: Section 5.
- Old: "(a) If all zeros have finite order, this is [B], Corollary B3:"
- New: "(a) If Ω has no zero, [A], Theorem 2 applies (D = 0). If Ω has zeros and all have finite order, this is [B], Corollary B3:"

**I4(a)** (`constructor_CS2.md`; scope; to be fixed). Carried out in paper C: Theorem 1.2, Corollary 1.3; sheet, Theorem 8(iv).
- Old: "whatever finite set of singular integrals is added:"
- New: "whatever finite set of homogeneous multiplier operators is added whose symbols are smooth near one common direction in which the symbol of T is not constant:"

**I4(b)** (`constructor_CS2.md`; scope; to be fixed). Carried out in paper C: Section 1.5.
- Old: "(4) Certificates as *sufficient* conditions:"
- New: "(4) Auxiliary operators whose symbols are not smooth near any common direction. (5) Certificates as *sufficient* conditions:"

**I4(c)** (`constructor_CS2.md`; scope; to be fixed). Carried out in paper C: Theorem 1.5, Section 1.5; sheet, Theorem 8(v).
- Old: "no local expression Φ(x,f,Tf) with ∫Φ(x,f,Tf)dx = 0 for all f satisfies"
- New: "no local expression Φ(x,f,Tf) (measurable in x, continuous in the values, of polynomial growth: |Φ(x,z)| ≤ c(x)(|z|^κ+|z|^L)) with ∫Φ(x,f,Tf)dx = 0 for all f satisfies"

**I5** (`constructor_CS2.md`; not used in the proofs; to be fixed). Carried out in paper C: after Theorem 1.5, Remark 1.4(b).
- Old: "If |m| is constant and m is not (Beurling–Ahlfors), then"
- New: "If |m| is constant and m is not (for example m(ω) = e^{iω₁}; for the Beurling–Ahlfors transform, which is not a real operator, the same holds with |Tf|² = (Re Tf)²+(Im Tf)²), then"

**I6** (`constructor_B5.md`; cosmetic). Carried out in paper P: Section 3.
- Old: "h_j^{1−p}q(x_j) is one of the sequences 2^{j((n+m)(p−1)+l)} with positive exponents."
- New: "h_j^{1−p}q(x_j) is a linear combination of the sequences 2^{j((n+m)(p−1)+l)} with positive exponents."

**I6** (`constructor_B5.md`; cosmetic). Carried out in paper P: Lemma 2.3 (the same addition in B4.3).
- Old: "Choose |z_l| → ∞ inductively so fast that Σ_{l≠l′}D_{l,l′}^{−n}σ^l(ℝⁿ)^{1/p′}w^{l′}(ℝⁿ)^{1/p} ≤ 1,"
- New: "Choose |z_l| → ∞ inductively so fast that the l-th configuration lies outside the ball of radius l and Σ_{l≠l′}D_{l,l′}^{−n}σ^l(ℝⁿ)^{1/p′}w^{l′}(ℝⁿ)^{1/p} ≤ 1,"

**E1** (`constructor_CS2.md`; found by the integrator; one word, the proof does not change). Carried out in paper C: Lemma 3.1.
- Old: "+λ^{−1}E_λ, E_λ bounded in 𝒮(ℝⁿ). Let θ₁"
- New: "+λ^{−1}E_λ, |E_λ(x)| ≤ C_B(1+|x|)^{−B} for all B, uniformly in λ (the derivatives of E_λ are not bounded, and they are not used). Let θ₁"

**I6** (`constructor_B4.md`, B4.5 (1); cosmetic). The kernel for measures on a hyperplane is x₁(x₁²+|x′−y′|²)^{−(n+1)/2}, the Poisson kernel of ℝ^{n+1}_+ restricted to n−1 of the n boundary variables. The remark is not used.

## Additions
- **R1** (hostile audit; derived again by the integrator; paper C, Theorem 1.6; sheet, after Theorem 8). *The L^p form of the criterion.* Let n ≥ 2, p > 2, q = p/(p−2), T, V, ω₀, Π as in Theorem C6, ∫u(1+|x′|)^{−L}dx < ∞ for some L. If for every g ≥ 0 with ∫g^q v dx ≤ 1 there are h ≥ 0 with ∫h^q u dx ≤ 1 and a certificate for the weights hu, gv, with any finite set of auxiliary operators smooth on V and with a constant that may depend on g, then v = 0. For the Hilbert transform a condition of this form with a uniform constant is equivalent to the inequality in L^p.
- **R2** (hostile audit; paper C, Remark 2.1). The assumption ∫|N|(1+|x|)^{−L}dx < ∞ can be replaced by the integrability of ⟨NF,F⟩ for all f ∈ 𝒮_V, if u has polynomial growth in the mean.
- **R3** (hostile audit; paper C, Remark 1.4(b)). Theorem C6 covers complex operators, for example the Beurling–Ahlfors transform.
- *The gradient condition in Theorem C6 is essential* (hostile audit, 3.4; paper C, Remark 1.4(a)): for the product H₁H₂ of two Hilbert transforms, whose symbol is locally constant, there are certificates for unbounded weights with the auxiliary operator H₂.
- *Riesz transforms of higher order* (integrator; paper P, Corollary 1.5; derived again by both paper auditors: VALID): the kernel of every Riesz transform of order m ≥ 1 has a zero of order 1 on some great circle, by Hopf's lemma; so Theorem B13 gives: tests on polynomials decide if and only if p = 2.
