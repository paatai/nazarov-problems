Curated by Paata Ivanisvili

# Hostile audit C of N064: Part II of the blind reconstruction (second proof of the exponent 3/2)

Audited text: Part II (Sections 7–11) of `blind_reconstruction_A.md`, md5 of the file 32da113d6d123172c7a32e4b0e4a2783. **Claim (Theorem 2⁺):** P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{−5/2}) for all z ∈ ℂ and R ≥ R_0. Audit of 21 December 2026, 22:58–23:10 PT. Script: `code_audit_A/partII_check.py`.

## Verdict: VALID. No fix.
With the project's Theorem D this gives cR^{3/2}(log R)^{−5/2} ≤ Λ(R) ≤ 26R^{3/2}(log R)^{1/4}, so Λ(R) = R^{3/2+o(1)}. The proof is independent of `../gradient-curve-tail-3/constructor_A.md`: other local length estimate, other treatment of clusters of zeros, no smoothed potential, no algebraic curves. The logarithm is weaker (−5/2 against −1).

## Step by step
- **Section 7.** Γ³ is an arc of length R/2 in {U ≤ −K}∩D̄(0,R) without zeros; travel time ≤ R²/(8K) ≤ R^{3/2}, so the part with |∇U| < R^{−3} has length ≤ 1. No bound for the displacement of the curve is needed. (7.2): Cauchy–Schwarz and the fourth moment of a Poisson variable; N_8 ≤ 1.5R²+…≤ 2R². Correct.
- **Lemma 6 (thin strips).** The Hessian of U is M(F)−Id with eigenvalues −1±|F|, F = (f'/f)'; one eigenvalue is −(1+|F|) = −‖D²U‖. This is where ΔU = −2 enters. If F varies by at most a/4, a = 1+|F(z_0)|, then {|∇U| ≤ δ} has height ≤ (13/3)δ/a over intervals of length δ/a. Constants: 5.4·(1+6.75) = 41.9 ≤ 42, (3ϱa/δ)·42δ²/a = 126ϱδ; the case δ ≥ aϱ is trivial. U is monotone along Γ, so all visits together have length ≤ (2/δ)|U(W)|. Correct, elegant, and no non-degeneracy is used.
- **Lemma 7, Step 1.** log(|P|²+|FP²|) is subharmonic; upper bound on a circle that avoids the zeros (such r_1 exists: total length excluded < 0.2) by (8.1); lower bound 0 at a point where the monic polynomial P has modulus ≥ 1. The Riesz mass on D(0,3) is ≤ C(n+L). The gradient of the harmonic remainder: four terms, each checked. Correct.
- **Step 2.** For a quiet square ψ = log(1+|F|) is constant up to a small error in the mean and bounded above by almost the same constant; Schwarz–Pick (distance ≤ (½+¼)/(1+⅛) = ⅔) turns this into |F(z)−F(z')| ≤ ¼(1+|F(z')|). The case of small F is treated separately. The mass of a zero in μ_2 is 2, so a quiet square has no zero in D(z_Q,Js). Correct.
- **Steps 3, 4.** Number of squares of level k that are not quiet ≤ C(n+L)²L⁴ (Σ1/(2(j+1)²) = 0.82 < 1; each point is counted ≤ C4^j times). Every point off the zeros lies in a quiet square, since μ_2 has no atom there. The sum over levels splits at 2^k = (n+L)L² and gives C(n+L)L³. Correct.
- **Section 9.** V is connected (discs at distance ≥ 2 are disjoint). Lemma 8: v ≤ 2.71 on E, v ≥ log(1/0.56) = 0.58 on D(0,½), harmonic measure ≥ 1/5. The alternative (s), (a), (b) is exhaustive. Correct.
- **(10.1).** Covariances between coefficients of different centres: exponent |d|²(1/576+1/12−1/2) ≤ −|d|²/4; row sums ≤ 9π/(36π) = ¼ by comparison with an integral over disjoint discs; eigenvalues ≥ ¾; (4/3)^m ≤ 2^m. Correct.
- **Case (s).** Blaschke factors ≤ 2q_0/(q_0²−1) = 0.249 ≤ e^{−1} for q_0 = 3e. S²/L ≥ R^{1.9}. Correct. **Case (a).** k_i = 1 needs distances ≥ 24. Correct.
- **Case (b).** θ = 67 ≥ q_0² = 66.50. The supremum ϱ(x) is attained and < R. Vitali with decreasing radii; ν(D(x_i,7ϱ_i)) < 49θϱ_i² by maximality. Small clusters use the depth (Lemma 8), large clusters the number of their zeros; in both cases a cluster with k_i coefficients costs ≥ cKk_i/L. The sum over families of pairs converges because K/L is much larger than L. Correct.
- **Section 11.** KS/L = c_0R^{3/2}L^{−5/2} equals the time cost up to a constant. Correct.

## Numerics (evidence only)
Lemma 6: in 14652 cases |U(W)| ≤ 2 % of the bound. (10.1): smallest eigenvalue 1.0000 at the minimal distances. Constants of Lemma 8 and of the Blaschke factor confirmed.

## Remark on the record
Theorem 2⁺ was found and proved by the blind reader after he had verified the weaker claims; it is not in the statement file. So it is a second proof of the exponent 3/2, not a blind reconstruction of the bound with 1/log R.
