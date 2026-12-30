Curated by Paata Ivanisvili

# Hostile audit of N110, text A8 (Theorem 32)

Auditor: hostile auditor no. 1 (also integrator of N110). Started 30 December 2026, 01:45 PT.
Audited file: `n110_A8_audit_version.md` = `constructor_A8.md`, md5 0c6737e417440fd50d915f664e596980 (frozen 02:19 PT). Steps 0 and 1 were written before the text was read. The blind reconstruction was not read.

## Verdict per claim

| Claim | Verdict |
|---|---|
| Theorem 32 (a) (osc V_p ≥ C_d^{-1}L^{-C_d}(sup abs(p_L))²) | **VALID** |
| Theorem 32 (b) (every C¹ solution, every odd L ≥ 3) | **VALID** |
| Theorem 32 (c) (convex bodies near the ball) | **VALID**, given Lemma 18 of A4 for k = 0; true also with the C² norm in place of the C¹² norm (issue 1) |
| Example (lacunary series Σ l_j^{-σ}Y_j, σ > C_d + 3) and the remark on gaps | **VALID** |
| Sentence for the sheet | **VALID** |

## Steps

### Step 0. Own proof of the statements, written before the text was read

Notation: C = |C_u|, n = d−1; for x, y orthonormal let z = x − iy (z·z = 0). For F ∈ H_k the function t ↦ F(cos t x + sin t y) is a trigonometric polynomial with the coefficient 2^{−k}F(x − iy) at e^{ikt}, and components of degree < k do not contribute to e^{ikt}.

**(a1) Top component of V.** For p ∈ 𝒪_L the component of V_p in H_{2L} is that of V_{p_L}, because H_j ⊗ H_k has components of degree ≤ j + k only. H_{2L} has multiplicity 1 in H_L ⊗ H_L, and F ↦ F(z)² (z null) is the evaluation of the Cartan component. So [V_p]_{2L}(z) = λ_L p_L(z)² for all null z, with a number λ_L. For F = (θ·ζ)^L, ζ null: ∂_uF = L(u·ζ)(θ·ζ)^{L−1}, and with ζ′ = ζ − (u·ζ)u, ζ′·ζ′ = −(u·ζ)², a_m = mean of θ_1^{2m} over S^{d−2}:

V_F(u) = L² C (u·ζ)^{2L} [a_{L−1} − a_{(L−1)/2}²] for odd L. So λ_L = L² C Var(θ_1^{L−1}) > 0 for L ≥ 3.

a_m = Γ(m+½)Γ(n/2)/(√π Γ(m+n/2)) ~ m^{−(d−2)/2}; a_{(L−1)/2}²/a_{L−1} < 1 for each L ≥ 3 and → 0 (d ≥ 3: for d = 3 it is (2/πL)/(1/√(πL)) → 0). So λ_L ≥ c L^{2−(d−2)/2}.

**(a2) Sup on null vectors.** 2^{−2L}λ_L|p_L(z)|² = |coefficient of e^{2iLt} of V_p on the great circle| ≤ osc V_p. So osc V_p ≥ λ_L (2^{−L} sup_z |p_L(z)|)².

**(a3) 2^{−L} sup_z|F(z)| ≥ c L^{−C} sup_S|F| for F ∈ H_L.** The map F ↦ 2^{−L}F(x − iy) from H_L to L²(V_2(ℝ^d)) commutes with O(d), so the mean of |2^{−L}F(x−iy)|² is γ_L ‖F‖²; for F = (θ_1+iθ_2)^L the modulus is 1 at one point and ≥ ½ on a ball of radius c/√L, so γ_L ≥ cL^{−C}; finally sup|F| ≤ (dim H_L)^{1/2}‖F‖. This proves (a).

**(b)** |V_p − V_φ| ≤ C‖φ−p‖(2‖φ‖+‖φ−p‖) and sup|p_L − φ_L| ≤ cL^{C}sup|φ−p|; if ‖φ−p‖ > ‖φ‖ take p = 0. So (b) follows from (a). Not needed: φ ⟂ linear functions.

**(c)** as (b), with osc V_{f_o} ≤ C s³ (from the quoted estimate, P_K − M_K = const, sup-norm bound of f_e by Cs², and V_f = V_{f_o}+V_{f_e}).

So the statements are true. To be checked in the text: the value and the sign of λ_L, the polynomial bounds, the constants in (c), and what is claimed as a consequence.

### Step 1. Numerical test (d = 3; `n110_A8_audit_code/check_top.py`)

V_F(u) = λ_L (u·ζ)^{2L} with λ_L = 2πL²(a_{L−1} − a_{(L−1)/2}²) holds for L = 3, 5, 9, 15 with errors below 10^{−12}. For 20 random p ∈ 𝒪_L with large lower components the quotient osc V_p/(sup|p_L|)² was at least 8.0, 27, 39, 127 for L = 3, 5, 7, 9.

### Step 2 (02:22 PT). Line-by-line reading of the text

| Place | What I checked | Result |
|---|---|---|
| (1.1) | a_te_d = cosh t e_d + i sinh t e_1 = (e^t/2)iν + O(e^{-t}); i^{2L} = −1; sign and factor L²β_L | right; the same number as λ_L in Step 0, and confirmed numerically in Step 1 |
| (1.2) | Fourier coefficient on great circles; reproducing formula (1.2) of A2 with abs(ν̄_g·x) ≤ 1 | right |
| β_L | abs(S) times the variance of x_1^{L−1}; the exponents (d−2)/2 < d−2; positive for every odd L ≥ 3 | right |
| end of (a) | the H_{2L} component of V_p − const, constant = midrange; projection norm ≤ dim H_{2L} | right |
| (b) | cases E ≥ Λ and E ≤ Λ; projection to H_L in the sup norm; V quadratic | right; the hypothesis "φ orthogonal to the linear functions" is not needed |
| (c) | ∂_uf_o even and ∂_uf_e odd on C_u; f_e = O(A²s²) from P_K ≡ κ_{d−1}; E ≥ s trivial | right |
| Example | left side L^{−2σ}, right side ≤ CL^{C_d+3(1−σ)} | right |

### Issues

1. **Improvement, not an error.** With the estimate of the paper `constant-maximal-sections-analytic`, Proposition 6.15 (abs(P_K − M_K − ½V_f) ≤ C‖f‖_{C²}V_f for ‖f‖_{C²} ≤ ε₀) and its formula (6.5), the hypothesis ‖f‖_{C^{12}} ≤ As in (c) can be replaced by ‖f‖_{C²} ≤ As. The proof is unchanged. This also avoids the count of derivatives in Lemma 18 of A4.
2. **Cosmetic.** In (b) and (c) the infimum is over real or complex p; one may take real parts.

### The points that decide the validity

On the null cone the supremum of abs(Φ²) is the square of the supremum of abs(Φ), and both comparisons "null cone – sphere" lose only powers of L, because the factors 2^{2L} cancel. This is right, and it works only for the component of the highest degree: lower components of V_p mix products p_jp_k with j + k fixed. So Theorem 32 does not decide Lemma V for smooth functions: for a sequence sup abs(φ_L) that decays without gaps there is no contradiction (Remark 2 of the text says this).

### Relation to the source; novelty

The question of the source stays open; (c) only says that a counterexample near the ball has no large spectral gaps. New as far as I can tell; the tools (reproducing formula, Cartan product) are standard.
