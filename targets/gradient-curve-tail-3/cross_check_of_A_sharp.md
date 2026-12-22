Curated by Paata Ivanisvili

# Hostile reading of `constructor_A_sharp.md`, and comparison with `exact_order_B.md`

December 22, 2026, 00:18–… PT. Reader: the author of `blind_reconstruction_A.md` and `exact_order_B.md`. Both files were frozen before I opened the constructor's files:
`exact_order_B.md` md5 451f73d581b0ae6a60275b39f67a4652 (00:10 PT), `blind_reconstruction_A.md` md5 1324b93fd9fab9d062e2cfe7db307999 (23:06 PT).
Read completely: `constructor_A_sharp.md` (md5 56709cb0397b53fc9f67c06cf9056f55, "A♯") and `constructor_A.md` (its Lemmas 1–10 and §8 are quoted there, "[A]"). No audit file was opened.

## 1. Verdict

**The proof in A♯ is correct. I found no gap and no wrong constant that matters.** Theorem 1 of A♯ is the same statement as Theorem E of `exact_order_B.md`. The remarks in Section 4 are editorial.

| Item | Verdict | What I checked by my own computation |
|---|---|---|
| [A] Lemma 1 (∣∇V∣² ≤ 4(b−V)) | VALID | expansion of ξ_k(z+h), index shift (2^{−k}−2^{−k−1}), Cauchy–Schwarz, Jensen; constant 2/log(4/3) = 6.96 ≤ 7, so 3.5 ≤ 4 |
| [A] Lemma 2 (≤ 120s_0² zeros) | VALID | t²/2 ≥ 2+2ϱ², (4/3)e^{−2} < ½, D(z_1,es) ⊂ D(z_0,17.5s_0), ½e²·5.5² = 111.8 |
| [A] Lemma 3 (Vitali) | VALID | |
| [A] Lemma 4 (deep curve ⇒ b−V ≥ c_1M/log M) | VALID | capacity ≥ 1/8, P_0 = log 72, p_0 = log(33/24), boundary values in the maximum principle, splitting of the sum at k_0 |
| [A] Lemma 5 (rational potentials) | VALID | degrees 2δ, 4δ, 6δ; coarea; number of arcs ≤ Cδ³; variation of a maximum |
| [A] Lemma 6 (genericity) | VALID | J = 2det(H²v,Hv) = (3/2)st+… for H = diag(−½,−3/2) |
| [A] Lemma 7 (length ≤ C(n+log R)) | VALID | Jensen, Harnack constant 7, η = R^{−30} against δ³R³ ≤ CR⁹ |
| [A] Lemmas 8, 9, 10, §8 Case 2 | VALID | also with M_1 = R^{3/5}, b = 2 log R, as A♯ needs it |
| A♯ Lemma 1 (good event) | VALID | (E5): exponent M_1R/ℒ² = R^{1.6}/ℒ² |
| A♯ §4 (slow parameters, (4.1), ∣E_3∣ ≥ R/4) | VALID | ∣F∣ ≤ R^{0.7}, two uses of the maximal inequality |
| A♯ Lemma 2 (length in a disc of radius t) | VALID | scaling t²ζ̄ in A; κ = tR^{−3}; lower bound −R³ by convexity in log u |
| A♯ Lemma 3 (harmonic measure) | VALID | hitting density ϑ^{1/2}/(πu^{1/2}(u+ϑ)), exit probability (4/π)arctan(ϑ/ρ_o)^{1/2}, sum over dyadic v |
| A♯ Lemma 4 (zero-free discs) | VALID | exponent (K_5/2+1)κ_3+4(1−ω)−(1+ω)/2000 < 0; order of constants K_5, then κ_3 |
| A♯ Lemma 5 (regularity) | VALID | 24ρ_oϑ^{−2} = 1.5R^{0.003}; (b) with loss ℒ^{−3/2}·5ℒ → 0 |
| A♯ (5.1), Lemma 6 (the curve follows the ridge) | VALID | ODE for p+iq = e^{−iα}X; cone is invariant; length ≤ 2.2R^{−0.097} |
| A♯ Lemma 7 (single passes) | VALID | flux: Φ' = 2Δ, ∣Φ∣ ≤ R^{−0.036}Δ; drop ≥ R^{−2.04} against exp(−R^{0.015}) |
| A♯ Lemma 8 (counting with Khavinson–Neumann) | VALID | the claim on four phases (K_8/11 = 19.09 > 6π = 18.85); degree ≤ n+2m ≤ 3m; winding number −1; distinctness; J ≤ 60m |
| A♯ Lemma 9 (length ≤ C_*s if few zeros) | VALID | 12 iterations: (200m)^{12}(3K_8/m)^{12} = (600K_8)^{12}; radii stay ≥ ℒ^{−32}; ∣E_2∖E_1∣ = 0 |
| A♯ Lemma 10 (all discs) | VALID | stopping radii, N_j ≤ C min(4^j,n/ℒ), Cauchy–Schwarz for t ≥ √ℒ |
| A♯ Lemma 11 (cost of a profile ϱ) | VALID | entropy 8n ≤ 32T/(C_0ℒ), cost T/100, T ≥ S_0/4 |
| A♯ Lemma 12 (Poisson–Jensen) | VALID | convexity of log max in log u, Poisson kernel ≥ 1/3 at ϱ/4 in D(0,ϱ/2) |
| A♯ Lemma 13 (comparison) | VALID | layer-cake formula, three ranges of t, two Vitali coverings |
| A♯ §8 (proof of Theorem 1), Corollary 2 | VALID | (a) e^{−R²/(4M)}, (b), (c) with M∣E_3∣ℒ^{1/2} ≥ cMRℒ^{1/2} |

## 2. Details of the points that a hostile reader should attack

(To be completed.)
