Curated by Paata Ivanisvili

# Third reading (recorder) of the target `riesz-square-function`

Written: 22 December 2026, 00:03 PT. Read completely: `constructor_A.md` (md5 267d8152812c8b2f0ca3ec6e19e51d28), `constructor_A2.md` (md5 304690596c789f0bf0359966102f2e5d), `audit_hostile_A.md` (md5 1aa40edf1d254ce954de44605d535f6c), `blind_reconstruction_A.md` (md5 2aa85dfdb6e7827ad206c94375d3c495), `blind_statements_A.md`. Notation of `constructor_A.md`.
Sources opened for this reading: [JNT18] arXiv:1612.04754 (Sections 1–3), [AT15] arXiv:1501.01572v2 (Theorems 1.1, 7.1), [ENV25] arXiv:1612.08052v3 (Definitions 2.1, 2.5, Theorems 2.6, 2.11, 2.19, proof of 2.11 U)), [GS19] arXiv:1505.07264v2 (Theorem 1), [ENV10] arXiv:0801.1855 (Section 5, (5.3); Section 11), [JNV13] arXiv:1204.2135 ((1.3), Section 7), [MV09] arXiv:0906.2664.

**Result.** I found no error. The identity, the sign of the multipliers for good pairs and the use of the theorems of Jaye–Nazarov–Tolsa are correct. Propositions A.1, A.2 and Lemma A.4, which only the auditor had seen, are confirmed by the complete derivations of Section 4; with this they have two checks.

## 1. Identity and multiplier (Theorem 2)

- *Algebra.* p^{-s-1}(r^{1-s} - q^{1-s}) changes its sign under x <-> y, q^{-s-1}(r^{1-s} - p^{1-s}) under x <-> z; the two products give ∫|R^sμ|^2dμ each. So the factor is 2(s-1). Test on random finite point sets (all ordered triples of distinct points, d = 2, 4, 5, 12): ratio 1 to 12 digits.
- *Multiplier.* With U = |.|^{1-s} * μ, so that ∇U = (1-s)R^sμ, the form is 2∫|y|^{-s-1}[U(y) - U(0) - y.∇U(y)]dμ(y). On |z|^{-b}Y_l dz, b = d-s-ζ, the potential is κ|y|^{1+ζ}Y_l, and 1 - y.∇ multiplies it by -ζ. The classical composition formula with α = d+1-s gives
  κ = π^{d/2}Γ(α/2)/Γ((d-α)/2) · Γ((l+b-α)/2)Γ((l+d-b)/2)/[Γ((l+b)/2)Γ((l+d+α-b)/2)] = C_1K_l(ζ). For l = 0 the subtraction of U(0) is exactly what is needed to pass the pole at ζ = -1; for l = 1 the pole at ζ = 0 is cancelled by the factor ζ. So b_l(τ) = (C_1/π) τ Im k_l(τ).
- *Numerical control, own program (direct quadrature of the three-point kernel on the cylinder, no Gamma function used):* (d,s) = (3,1.5), (3,2), (4,2), (4,2.7), (5,2.5), (6,3.4), (7,3), (9,4.2), (11,5.5), (12,6), l = 0,1,2,3,4,6, τ = 0.3, 0.5, 2, 5: relative differences at most 7e-6. b_0(0.3) = +0.0501 for (11,5.5) and -0.0054 for (12,6).

## 2. Sign (Theorem 1)

- θ_l = ∫_a^{a+N}[A'(u) - A'(u+M)]du > 0: termwise (u+n)^2 < (u+n+M)^2, because 2(u+n)+M > -1+1. Correct for l = 0 as well.
- π - θ_l = [π - T((l-1)/2) - T((l+1)/2)] + E_l, bracket 0 for l = 0 and positive for l >= 1. Correct.
- Lemma 3.4 (A'_η(.+c)/Ψ' is increasing): the ratio is η times a mean of g(u+n) with weights (u+n)^{-2}; g is increasing and the weight ratios increase with n; Chebyshev. Correct. With (G) it gives E_l > 0 for all l and η.
- g(11) = 4log 2 - π + 199/420 = 0.10480..., g(12) = -0.01616...; g is decreasing in d. Own test of (G) against the sign of Im k_l: 399 random pairs, d < 30, no mismatch. s_12 = 5.3547, s_13 = 4.5847, s_14 = 4.2760, s_15 = 4.0836, s_16 = 3.9475. Good integer pairs with d >= 12 and min(n,d-n) >= 4: (4,12), (5,12), (4,13), (4,14), (4,15) and their mirror images, no others up to d = 60.
- *What the blind reconstruction covers.* It proves "good" for d <= 11 and for min(s,d-s) <= 3, and all integer pairs. The exact criterion (G) for real s and d >= 12 is proved in `constructor_A.md` only; it was checked by the auditor and here.

## 3. Use of the quoted theorems

- **[JNT18], Theorems 3.1 and 3.2.** Quotation exact: "there are constants C > 0 and A > 0 such that for any measure μ satisfying sup_Q D_μ(Q) < ∞" (measure = non-negative, locally finite, Borel). No operator is assumed to be bounded. For a finite measure with growth Λ: D_μ(Q) <= CΛ. The right side Σ_QS^A_μ(Q) is at most C(A)∫∫|∫(x-y)t^{-s-1}φ(|x-y|/t)dμ(y)|^2(dt/t)dμ(x) by bounded overlap, for every finite μ.
  Their φ is C^∞ on [0,∞), 1 on [0,1), supported in [0,2), non-negative, non-increasing; ψ(u) = uφ(|u|) is of the second class of Theorem 3 (degree 1, no moment condition). So Theorem 3 bounds the right side. (2.2), (2.3) hold for finite measures. β_μ(B)^2(μ(B)/r^n)^2 = β_{μ,2}^2μ(B)/r^n: the energy (c) is the Jones energy (1.5). Correct.
- **[GS19]**, in the form of [JNT18, Theorem D]: growth and the energy condition for all cubes give all SIOs with smooth odd kernels. Correct for Theorem 5(c), sufficiency.
- **[AT15]**: Theorem 1.1 (upper density in (0,∞), ∫_0^1β_{μ,2}^2dr/r < ∞ a.e.) with full proof; Theorem 7.1 (weight Θ^p) with a sketch. With Lemma A.4 only Theorem 1.1 is needed.
- **[ENV25, Theorem 2.11 U)]**: quotation exact; ε_β = 0 is allowed (Remark 2.2). Its proof applies Theorem 2.6 with radii down to r_x/50; there β(x,r)^2 <= 100^{n+2}β(x,R)^2 for r_x/50 <= r <= r_x <= R <= 2r_x, so M changes by a constant factor only.
- **Non-homogeneous T1 theorem** in the form of [ENV10, (5.3)]: growth and ||R_εχ_Q||^2_{L^2(η|Q)} <= Cη(Q) for all cubes and all ε. This is what Theorem 6 uses. Correct.
- **Definition of γ_{s,+}**: [ENV10, Section 11] and [JNV13, Section 7], positive measures, ||R^sμ||_∞ <= 1. Correct.

Also re-derived line by line: 5.2 (error term), 5.4 (Plancherel, |φ~|^2 <= Cb_l), 6.1 (rigidity), 6.3–6.4 (compactness, absorption), 6.5 (growth with constant 2^s||R||), 7.1–7.3 (capacity).

## 4. Complete derivations (second check of A.1, A.2, A.4)

**A.1.** Fix y, N(u) = ν(closed B(y,u)), θ(u) = N(u)u^{-s} <= Λ. *Triples with p/q in [1/e,e]:* |B_x| <= Cp^{-s-1}r^{1-s}, r <= 4p. Integration by parts (uθ(u) -> 0 as u -> 0) gives ∫_{r<=R}r^{1-s}dν = Rθ(R)+(s-1)∫_0^Rθ <= C∫_0^{2R}θ(u)du, since N(u) >= N(R) on [R,2R]. Also ∫_{p>=v}p^{-s-1}dν <= (s+1)∫_v^∞θ(w)w^{-2}dw.
So the integral over these triples is at most C∫dν(y)∫_0^∞∫_{u/8}^∞θ(u)θ(w)w^{-2}dwdu. In logarithmic variables the kernel is e^{a-b} on b >= a-log 8; both marginals are 8. Schur: <= C∫W^νdν. *Other triples:* |B_x| <= C(pq)^{-s}min(p/q,q/p); with θ_j = 2^{-js}ν(2^j <= |x-y| < 2^{j+1}) the integral over y, z is at most CΣ2^{-|j-k|}θ_jθ_k <= CΣθ_j^2 <= CW^ν(x).
With Theorem 2' the bound for sup_δ∫|R^s_δν|^2dν follows, and with Theorem 4(a) the two-sided estimate. **Confirmed.**

**A.2.** By A.1, monotone convergence and the absence of atoms, B is ν^3-integrable. By 5.2, ∫Q_{x,δ}dν - 2(s-1)∫|R^s_δν|^2dν = ∭_{E_δ}B - 2(s-1)∭_{E_δ}K(x-y).K(x-z), E_δ = {p > δ, q > δ, r <= δ}. The first term tends to 0 by dominated convergence (r > 0 a.e.).
The second one is at most C∫ν(closed B(y,δ))∫_{p>δ}p^{-2s}dν(x)dν(y) <= C∫θ(y,δ)∫_δ^∞(δ/w)^sθ(y,w)dw/w dν(y) <= CΛ∫θ(y,δ)dν(y). If W^ν(y) < ∞, then θ(y,δ)^2 <= C∫_δ^{2δ}θ^2du/u -> 0; θ <= Λ; so the limit is 0. The left integral tends to ∭B dν^3. **Confirmed.**

**A.4.** Suppose liminf θ(x,r) = 0 on a set of positive measure. Choose a_0 > 0 and a compact F_0, μ(F_0) > 0, with limsup θ > a_0 on F_0 and ∫_0^ϱβ^2θ^pdr/r -> 0 uniformly on F_0. Choose κ < min(1,200^{-n}a_0) with 2^{n+1}c(d)κ < 100^{-n}a_0/3, then r_* with ∫_0^{r_*}β^2θ^pdr/r <= κ^{p+1} on F_0, a density point x_0 and r_0 <= r_*/200 with θ(x_0,r_0) > a_0 and μ(F_0∩B(x_0,r_0)) >= μ(B(x_0,r_0))/2; F_1 ⊂ F_0∩B(x_0,r_0) compact, μ(F_1) >= a_0r_0^n/3; R = 100r_0.
For x in F_1 and 2r_0 <= r <= 2R, B(x_0,r_0) ⊂ B(x,r), so θ(x,r) >= 200^{-n}a_0 > κ. So ϱ(x) = sup{r <= 2R: θ(x,r) <= κ} lies in (0,2r_0], θ(x,ϱ(x)) <= κ (open balls), and θ > κ on (ϱ(x),2R], which gives ∫_{ϱ(x)}^{2R}β^2dr/r <= κ^{-p}κ^{p+1} = κ. Rescale F_1 to the unit ball by x_0 and R; put r_z = 25ϱ(x)/R <= 1/2.
Restriction decreases β, so M = κ and Γ = 0; ν(closed B(z,r_z/50)) <= R^{-n}μ(B(x,ϱ(x))) <= κ(ϱ(x)/R)^n = 2^nκ(r_z/50)^n, so b = 2^nκ. Hence 100^{-n}a_0/3 <= ν(B_1) <= c(d)(2^n+1)κ, a contradiction. **Confirmed.** For μ = H^n|_E take p = 1.

## 5. Remarks for the sheets

1. The theorem on N050 and the energy form on N037 give more than N046 for good pairs (no lower regularity). For the other pairs N046 (solved in the literature for all pairs) still gives the AD-regular case. By the Main Lemma of Nazarov–Tolsa–Volberg (Publ. Mat. 2014) the open part of N050 is then the case of vanishing lower density.
2. Theorem 5(a) is an independent proof of N046 for good pairs. The sentence "There is no result of this project" on the sheet N046 is therefore outdated. That sheet is not changed here; proposal in the report of the recorder.
