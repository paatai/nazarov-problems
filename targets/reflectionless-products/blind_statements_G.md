# Blind statements G — reflectionless-products (N060), seventh pass

Level 1: hypotheses and conclusions only. Work only from the isolated packet: `AUDIT_upto_pass6.md` (the audit record through the sixth
pass), `NOTE.md`, `paper_v6_main.tex` (the final paper, version 6), `ROLES.md`, and the published literature.

**Setting.** β ∈ (0,1), k(t) = sign(t)|t|^{−β}, k(0) = 0. ν ≠ 0 is a locally finite positive Borel measure on ℝ with restricted growth
∫(1+|t|)^{−1−β}dν < ∞. ℓ_ν is the antisymmetrized pairing of the paper (defined for g ∈ Lip₀(ℝ) without any energy condition), and ν is
k-reflectionless iff ℓ_ν(g) = 0 for every g ∈ Lip₀(ℝ) with ∫g dν = 0. **The energy condition (H1) is NOT assumed in any statement below.**
S = supp ν, A = set of atoms, A′ = Ā∖A. You may use the verified results of the paper that do not depend on (H1) (check this for each result
you use: in particular `lem:pointwise` assumes (H1)); results marked (†) may not be used.

**R1 (isolated atoms).** Every atom of a k-reflectionless ν is an isolated point of S.

**R2 (gaps; Problem prob:gaps).** Every bounded component of ℝ∖S has an atom of ν at one of its endpoints.

**R3 (intervals of the support).** If J ⊂ S is an open interval, then J contains no atom and ν|_J = ρ dt with ρ continuous and positive on J.

**R4 (Problem prob:full).** If S = ℝ, then ν = b·m₁ for some b > 0.

**R5 (half-lines).** If S = [0,∞), then ν = b·t_+^{β/2}dt for some b > 0.

**R6 (energy away from the accumulation set of atoms).** ∬_{K×K}|k(t−τ)|dν(t)dν(τ) < ∞ for every compact K ⊂ ℝ∖A′.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R4, R2, R3, R5, R6. Numerics allowed as evidence only (one thread, each run under 10 minutes).
