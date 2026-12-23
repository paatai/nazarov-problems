Curated by Paata Ivanisvili

# Hostile audit B: audit of `blind_reconstruction_A.md` (target `burkholder-heat-flow`, remark on sheet N016)

Written: 23:20 PT, 21 December 2026. File: `blind_reconstruction_A.md` (md5 2e5982bd5d1ded4a1950189469f4d17e), read after `audit_hostile_A.md` (md5 85868f72bf064f48a6c3e01d336cb72c) had been written and saved. Sources opened: Guerra, arXiv:2608.23388v1 (Section 4); Bruno–Pasqualotto, arXiv:2608.06367v1 (Section 2); [AAB], [BMS] as in audit A.

## Verdict

**VALID**, no required fix. The proof is complete and does not use the black box. It proves more than the claim: one Lipschitz function f, the same for all p, with I(0) = 0, I(t) > 0 for **every** t > 0, and I(t) → 0 (1 < p < ∞, p ≠ 2).
The method is different from that of `constructor_A.md` (counting of local minima and analyticity, instead of the maximum points of |g|+|h| and the inequality of [AAB]). So the non-monotonicity has two independent proofs. The form "for every t > 0, one f for all p" has this proof only, audited here.

## Step by step

1. **§1.** k(s) = min(4s, 1/(16s)) is continuous (k(1/8) = 1/2, k(1/4) = 1/4); the pieces of f agree on |z| = 1 and on |ζ| = 1/4. ∂f = 4, 0, 1, 0 and |∂̄f| = 0, 1/(16|ζ|²), 0, |z|⁻² as stated; |∂̄f| ≤ 4. So f is Lipschitz, Df ∈ L^q for 1 < q ≤ ∞.
   I(0): outside +π; each disc −4^pπ/64 + π(4^p/64 − 1/16) = −π/16; the rest −(π − π/8); sum 0 (also symbolically). For p < 2 the integrand is −1/(p−1) times the one for p > 2, because everywhere ∂f = 0 or ∂̄f = 0. **Correct.** The function is of the type of [BMS, §6] (packed discs, |g′| = g/r inside them).
2. **§2.** (a) Real-analytic: f is bounded and the Gauss kernel is entire. The bounds O((1+|z|)⁻¹), O((1+|z|)⁻²) survive by 1+|z| ≤ (1+|z−w|)(1+|w|). (b) Im ∂f_t = ½curl f_t = 0, so f_t = ∇U_t, and D²U_t has the eigenvalues u_t ± |∂̄f_t|; u_t > 0. (c) e^{tΔ} is injective on L² and commutes with rotations; u is not radial. **Correct.**
3. **Lemma 1.** Both Mellin formulas and constants agree with audit A, item 11. **Lemma 2.** Fubini with C_p|Df_t|^p ∈ L¹; ∫det Df_t = 0 by the boundary integral O(R⁻²). For p < 2 the formula with L is used and then ∫L(Df_t/s) = E_t(s) for each s. **Correct.**
4. **Lemma 3** (counting formula). On {λ₁ > s}: L(A/s) − det(A/s) = −(1−λ₁/s)(1−λ₂/s) = −det DT; here u_t > 0 is used. {λ₁ > s} is bounded. T − id is bounded, so T is proper of degree 1; Sard; at a regular value the preimage is finite and the signs add up to 1; points with λ₁ < s have a positive definite Hessian and sign +1.
   The area formula gives E_t(s) = ∫(N_s(w) − 1)dw, and N_s ≥ 1 because of the global minimum. **Correct.** Consequence: E_t(s) ≥ 0 for all s, so [AAB] is not needed.
5. **§4, Step 1.** 0 ∉ Z_s because D²Ψ_s(0) has the eigenvalue s − s₀ < 0. If the compact set Z_s is not connected, it is the union of two disjoint non-empty compact sets; the comparison of the minima with the values on ∂O and on |z| = R is right (η < 1/3), and it gives two local minima of Ψ_{s,w} for all small w,
   non-degenerate for a.e. w. So E_t(s) ≥ πw₀² > 0. **Correct.**
6. **§4, Step 2.** On Z_s one has f_t(z) = sz, so W = ∂_θU_t = 0 and Λ = s. M is concave and finite, hence continuous, and Z is the intersection of an open set with a relatively closed one, so it is σ-compact; its image P is σ-compact, so it is a Borel set (the text does not say this). Slices: connected subset of the circle with two antipodal points, length ≥ π. So |P| ≥ πs₀,
   |Z| > 0, W ≡ 0 by analyticity, U_t radial: contradiction. **Correct.**
7. **§5.** Standard. **Correct.** **§6.** Remark 1 checked (B_p·r is an exact derivative for radial maps with |g′| ≤ g/r). Remark 2 is correct (gradient fields with ΔU > 0; the general gradient case is Guerra's theorem).
8. **§8.** Lemma 3 is, in substance, Lemma 4.3 of Guerra (arXiv:2608.23388), stated there for functions that are quadratic outside a compact set; the version needed here (decay at infinity) is proved in the text. The credit is right and must be on the sheet.

## A shorter form of Step 2 (used on the sheet)

W is real-analytic and W ≢ 0 because U_t is not radial; so {W = 0} is a null set, and so is its image under the locally Lipschitz map z ↦ (Λ(z), z/|z|), z ≠ 0 (the set is σ-compact, so the image is a Borel set). By Fubini, for a.e. s the set {z/|z| : z ≠ 0, W(z) = 0, Λ(z) = s} has length zero. For 0 < s < s₀ it contains {z/|z| : z ∈ Z_s},
which contains two antipodal points. If Z_s were connected, this would be an arc of length ≥ π. So Z_s is not connected, and E_t(s) > 0, **for almost every s ∈ (0, s₀)**. This is the same argument, without the assumption "E_t = 0 a.e." and without the concavity of M.

**More general.** The proof uses only: u = ∂f ≥ 0 is even, not radial, in L², with compact support, and f = (1/(πz̄))∗u is bounded. So I(t) > 0 for every t > 0 for all such f with Df ∈ L^p. In particular this holds for the function of `constructor_A.md`, for which the first proof gives large t only.

## Numerics (own programs)

- I(t) for the function of §1, two resolutions; they differ by less than 3·10⁻¹² (by less than 10⁻¹⁴ for t ≤ 0.003 and t ≥ 0.3):

| t | p = 1.2 | p = 1.5 | p = 3 | p = 4 | p = 6 |
|---|---|---|---|---|---|
| 0.0015 | 2.65e−11 | 2.07e−11 | 1.66e−10 | 6.62e−10 | 3.32e−9 |
| 0.003 | 1.746e−8 | 1.366e−8 | 1.102e−7 | 4.432e−7 | 2.242e−6 |
| 0.03 | 2.085e−5 | 1.607e−5 | 1.208e−4 | 4.653e−4 | 2.179e−3 |
| 0.1 | 2.206e−6 | 1.585e−6 | 8.543e−6 | 2.681e−5 | 8.570e−5 |
| 1 | 4.673e−10 | 2.051e−10 | 9.927e−11 | 6.488e−11 | 9.578e−12 |

  They agree with `code_blind_A/results.txt` (up to rounding errors at t = 4).
- Counting formula, direct test: for each w on a 41 × 41 grid all critical points of Ψ_{s,w} were computed by Newton's method and the local minima counted. t = 0.06: s = 0.8: E_t(s) = 3.544e−5, ∫(N−1)dw = 3.66e−5; s = 0.95: 1.086e−4 and 1.106e−4; s = 0.6: 3.387e−6 and 3.55e−6; t = 0.15, s = 0.4: 7.385e−7 and 7.57e−7
  (the difference is the error of the grid count at the caustic). N = 1 outside the caustic and N = 2 for w near 0 in all these cases, as the proof says.

## Accepted statement for the sheet

"Let k(s) = min{4s, 1/(16s)} and let f(z) = 1/z̄ for |z| ≥ 1, f(z) = ±½ + k(|ζ|)ζ/|ζ| for ζ = z ∓ ½, |ζ| < ¼, and f(z) = z in the rest of the unit disc. Then Df ∈ L^q for all q > 1, and for all 1 < p < ∞, p ≠ 2, the function I(t) = ∫_ℂB_p(De^{tΔ}f)dA satisfies I(0) = 0, I(t) > 0 for every t > 0, and I(t) → 0 as t → ∞. So it is not monotone."
Credits: extremal functions [BMS, §6] (observation of Iwaniec); counting formula [Guerra, Lemma 4.3]; the method that is excluded: Bruno–Pasqualotto, arXiv:2608.06367. Novelty as in audit A: new as far as I can tell; a remark. The status of N016 does not change.
