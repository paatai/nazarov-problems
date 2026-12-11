# Blind statements J — reflectionless-products (N060), tenth pass

Level 1: hypotheses and conclusions only. Work only from the isolated packet: `AUDIT_upto_pass9.md` (the audit record through the ninth pass),
`NOTE.md`, `paper_v7_main.tex` (the final paper, version 7: its verified results may be used as black boxes within their exact hypotheses; results
marked (†) may not be used), `ROLES.md`, and the published literature. Owner directive: do not optimize constants.

**Setting.** β ∈ (0,1), k(t) = sign(t)|t|^{−β}, k(0) = 0. ν ≠ 0 is a positive locally finite Borel measure on ℝ with restricted growth
∫(1+|t|)^{−1−β}dν < ∞; ℓ_ν is the antisymmetrized pairing of the paper (defined without any energy condition), and ν is k-reflectionless iff
ℓ_ν(g) = 0 for every Lipschitz compactly supported g with ∫g dν = 0. S = supp ν, A = set of atoms, A′ = Ā∖A, A″ = the set of points of A′ that
are limits of atoms from both sides. Statement (NS) of the paper (§15): ν(A″) = 0 for every k-reflectionless ν.

**R1 ((NS) is false).** There exists a k-reflectionless measure ν with ν(A″) > 0.

**R2 (periodic examples with nowhere dense support).** For every β ∈ (0,1) there exists a 1-periodic k-reflectionless measure ν whose support has
empty interior and whose non-atomic part has positive mass in each period.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R2. Numerics allowed as evidence only (one thread, each run under 10 minutes).
