# Blind reconstruction — statements only (target rademacher-exponent, problem N080)

Allowed reading: `NOTE.md` §§1–3 only (source, definitions of L²_RF, Q, μ, D(μ), random constants, the precise problem and known results), the
source `data/src/P090/` (Nazarov–Nishry–Sodin, St. Petersburg Math. J. 25 (2014) 467–494, arXiv:1301.0529; "NNS") — you may read and use NNS's
proofs in full — and published literature with precise references (download to /tmp only). You may use the Hanson–Wright inequality (e.g.
Rudelson–Vershynin, Electron. Commun. Probab. 18 (2013), Thm 1.1) as given. Forbidden: `NOTE.md` §4 and later, `constructor_A.md`, every audit
file, and `AUDIT.md`.

Notation (as in NNS §2.1 and `NOTE.md` §2). L²_RF is the closed span of the functions φ_k(ω, t) = ξ_k(ω)e(kt) (Rademacher Fourier series) inside
L²(Q, μ), Q = Ω × 𝕋, μ = P ⊗ dt. For measurable E ⊂ Q let T_E = P_RF M_{1_E}|_{L²_RF} (so ⟨T_E g, g⟩ = ∫_E |g|², 0 ≤ T_E ≤ I). D(μ) is the best constant
in ‖f‖²_2 ≤ D ∫_E |f − b|² dμ over μ(E) ≥ μ, f ∈ L²_RF and random constants b ∈ L^∞(Ω) with ‖b‖_∞ < ‖f‖_2/20. κ* is the infimum of κ for which
log D(μ) ≤ C log^κ(2/μ) for small μ. NNS prove κ* ≤ 6; the example in NNS (or `NOTE.md`) gives κ* ≥ 2.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (dimension lemma).** There is an absolute c_0 > 0 such that for every measurable E ⊂ Q with ν = μ(E) > 0, the spectral subspace of T_E for
the interval [0, ν/2) has dimension < c_0^{−1} log(6/ν). (NNS have a bound of order log²(2/ν) for the corresponding bad subspace.)

**R2 (sharpness).** The bound in R1 is sharp up to the constant: there are sets E with μ(E) = ν → 0 for which this spectral subspace has dimension
≳ log(1/ν).

**R3 (κ* ≤ 4).** There is an absolute C such that for all f ∈ L²_RF, all random constants b with ‖b‖_∞ < ‖f‖_2/20 and all measurable E ⊂ Q with
μ(E) > 0: ∫_Q |f|² dμ ≤ exp(C log⁴(2/μ(E))) ∫_E |f − b|² dμ. Hence κ* ≤ 4, μ{|f − b| < e^{−λ}‖f‖_2} ≤ 2e^{−cλ^{1/4}}, and ∫|log|f − b||^p dμ ≤ (Cp)^{4p}
for ‖f‖_2 = 1, ‖b‖_∞ < 1/20, p ≥ 1. (Suggested check: in the NNS proof, replace their bound n ≍ log²(1/μ) for the dimension of the bad subspace by
n ≍ log(1/μ) from R1, and verify every other step — small shifts, approximate spectrum, local approximation, spreading via the Turán-type lemma,
the choice of τ, the iteration over doublings — with this n; determine the resulting exponent.)

**R4 (few frequencies).** If f ∈ L²_RF has at most N ≤ C log(1/μ) nonzero coefficients, then the inequality of R3 holds for f with exp(C′ log²(2/μ(E)))
in place of exp(C log⁴(2/μ(E))) (exponent 2).

## Output
Write `targets/rademacher-exponent/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per
claim, with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
