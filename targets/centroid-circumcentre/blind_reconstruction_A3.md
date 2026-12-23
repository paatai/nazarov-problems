Curated by Paata Ivanisvili

# N121, supplement A3: blind reconstruction (level 1)

**Statement:** `blind_statements_A3.md` (md5 `3ee21e0bba592671a0ebd35cb7a62baf`), Theorem 10.
**Files read:** the statement file, `blind_statements_A.md` (the statement refers to it), `RULES_BLIND2.md`. No hints file was opened. `blind_statements_A2.md` was not opened for this task; I know its content from my earlier reconstruction A2.
**Not opened:** constructor files, sketches, audits, the sheet N121, git history. No literature search was made.

## Verdict

| Statement | Verdict | Level |
|---|---|---|
| Theorem 10, |g−o| < c_d R for **every** convex body, d ≥ 3 | **NOT RECONSTRUCTED** (not decided). No counterexample found; partial results below | 1 |
| Theorem 10, c_d cannot be replaced by a smaller constant | follows from Theorem 3 of `blind_statements_A.md` (black box) | – |

**What is proved here** (Sections 2–5; "tilt" is defined in 2):
- (P1) Every d: if the tilt is 0, then ⟨g−o,v⟩ ≤ c_dR (short new proof of a case of Theorem 3).
- (P2) Computer-assisted, exact arithmetic: |g−o| < c_dR for every convex body whose squared tilt, for some choice of the contact weights, satisfies s² ≥ 7/250 if d = 3, and s² ≥ 1/10 if d = 4.
- (P3) Computer-assisted, exact arithmetic: |g−o| < 0.601R for **every** convex body in ℝ³ and |g−o| < 0.696R for **every** convex body in ℝ⁴. (Theorem 4 gives √(1/2)R = 0.7071…R and √(3/5)R = 0.7745…R; the claim is c_3 = 0.59708… and c_4 = 0.68964….)

**What is missing:** bodies with small nonzero tilt, 0 < s² < 7/250 for d = 3 and 0 < s² < 1/10 for d = 4; and all tilts s ≠ 0 for d ≥ 5.

## 1. Setting

o = 0, R = 1, B = B(0,1), v = g/|g| (if g = 0 there is nothing to prove), x = (t,z), t = ⟨x,v⟩, z ⊥ v. P = {p_1,…,p_m} ⊂ K∩∂B, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0 (such P exist). The claim |g| < γ is equivalent to ∫_K(t−γ)dx < 0. h = (d+1)γ/d. h_K is the support function, n the outer unit normal of K.

## 2. Reduction to an ellipsoid of trace one

**Lemma 1.** Let 𝓜 = Σλ_jp_jp_jᵀ. Then 𝓜 ⪰ 0, tr 𝓜 = 1 and 𝓜B ⊂ conv P ⊂ K. So h_K(n) ≥ |𝓜n| for all n.
*Proof.* tr 𝓜 = Σλ_j|p_j|² = 1. For |c| ≤ 1 the numbers λ_j(1+⟨c,p_j⟩) are nonnegative with sum 1+⟨c,Σλ_jp_j⟩ = 1, and Σλ_j(1+⟨c,p_j⟩)p_j = 𝓜c. ∎

The **squared tilt** of K (with respect to v and the chosen contact weights) is s² = ⟨𝓜v,v⟩ = Σλ_j⟨p_j−o,v⟩²/R² ∈ [0,1]. It is 0 iff all contact points in P lie in o+v^⊥. If K has several systems of contact points or weights, every one of them may be used below.

**Lemma 2 (equal heights).** 𝓜 = Σμ_iq_iq_iᵀ with μ_i > 0, Σμ_i = 1, |q_i| = 1 and ⟨q_i,v⟩² = s² for all i.
*Proof.* Write 𝓜 = ΣX_iX_iᵀ and 𝒢(x) = ⟨x,v⟩²−s²|x|². Then Σ𝒢(X_i) = s²−s² tr 𝓜 = 0. If 𝒢(X_1) > 0 > 𝒢(X_2), replace X_1, X_2 by cosθX_1+sinθX_2, −sinθX_1+cosθX_2. The sum of the two dyads does not change, and for some θ the first vector has 𝒢 = 0. After finitely many steps all 𝒢(X_i) = 0. Put μ_i = |X_i|², q_i = X_i/|X_i|. ∎

**Lemma 3 (certificate).** Let 0 ≤ s_1 ≤ s_2 ≤ 1, γ > 0, and let α (scalar) and β (vector field) be C¹ near B with |β| ≤ α on B and

(2.1) ⟨q,Dβ(x)q⟩ − div(αx) > t−γ for all x ∈ B and all unit vectors q with s_1² ≤ ⟨q,v⟩² ≤ s_2².

Then ∫_K(t−γ)dx < 0 for every convex body K with 𝓜B ⊂ K ⊂ B, 𝓜 ⪰ 0, tr 𝓜 = 1, s_1² ≤ ⟨𝓜v,v⟩ ≤ s_2².
*Proof.* By Lemma 2, div(𝓜β) = tr(𝓜Dβ) = Σμ_i⟨q_i,Dβq_i⟩, so div(𝓜β−αx) > t−γ on B. On ∂K, ⟨x,n⟩ = h_K(n) and ⟨𝓜β,n⟩−α⟨x,n⟩ ≤ |β||𝓜n|−αh_K(n) ≤ 0 by Lemma 1. So ∫_K(t−γ)dx < ∫_{∂K}⟨𝓜β−αx,n⟩dS ≤ 0. ∎

For fixed s_1 = s_2 = s and rotation invariant fields this is a convex (cone) problem in two variables. By Lemma 1, a certificate for all s with γ = c_d would prove Theorem 10.

## 3. Tilt zero, every d (P1)

Let 𝓜v = 0. As div(((h−t)/(d+1))x) = γ−t and h_K(n) ≥ |𝓜n|, for every field c with |c| ≤ 1

∫_{K∩{t<h}}(γ−t)dx = ∫_{∂K∩{t<h}}((h−t)/(d+1))h_K(n)dS ≥ ∫_{∂K∩{t<h}}((h−t)/(d+1))⟨𝓜c,n⟩dS = ∫_{K∩{t<h}}((h−t)/(d+1))div(𝓜c)dx.

(The terms on {t = h} vanish, and ⟨𝓜c,v⟩ = 0.) Take c = κ(h|z|/t)z/|z| for t > 0 and c = z/|z| for t ≤ 0, where κ(0) = 0, κ is increasing and concave on [0,ρ], ρ = √(1−h²), and κ = 1 on [ρ,∞). Since tr 𝓜 = 1 and κ(r)/r ≥ κ′(r), div(𝓜c) ≥ (h/t)κ′(h|z|/t) for t > 0, and div(𝓜c) ≥ 0 for t ≤ 0. K contains the cone with vertex 0 over K_h = K∩{t = h}, and K∩{t > h} lies in B and in the cone over K_h. Put Ψ(T) = T^d(T−h)/(d+1), so ∫_h^T(t−γ)t^{d−1}dt = Ψ(T). Then

∫_K(t−γ)dx ≤ ∫_{K_h}{h^{1−d}Ψ(h/√(h²+|z|²)) − (h²/((d−1)d(d+1)))κ′(|z|)}dz.

Choose κ′ so that the bracket is 0; κ′ is decreasing on [0,ρ] because Ψ is increasing on [h,1]. With T = h/√(h²+r²) the condition κ(ρ) = 1 becomes ∫_h^1(T−γ)T^{d−2}√(1−T²)dT = h^d/((d−1)d(d+1)), that is γ = c_d. So ∫_K(t−c_d)dx ≤ 0. ∎

## 4. Certificates for d = 3 and d = 4 (P2, P3)

**Form of the fields.** With w = |z|² let α = α(t,w), β = β_1(t,w)v+b(t,w)z, all polynomials. For q = sv+c̃u, u ⊥ v, |u| = 1, s²+c̃² = 1, ⟨u,z⟩ = c′|z|,

⟨q,Dβq⟩−div(αx)−(t−γ) = s²P+s(c̃c′)X+(c̃c′)²Y+c̃²(1−c′²)W+b_0,

P = ∂_tβ_1, X = |z|(2∂_wβ_1+∂_tb), Y = b+2w∂_wb, W = b, b_0 = −dα−t∂_tα−2w∂_wα−t+γ.

Let λ_1, λ_2 ≥ 0 be two more polynomials, and E = b_0+s_1²λ_1−s_2²λ_2, P′ = P−λ_1+λ_2. As s²+(c̃c′)²+c̃²(1−c′²) = 1, the left side equals

s²(P′+E)+s(c̃c′)X+(c̃c′)²(Y+E)+c̃²(1−c′²)(W+E) + λ_1(s²−s_1²)+λ_2(s_2²−s²).

So (2.1) and |β| ≤ α follow from the polynomial inequalities, on {t²+w ≤ 1, w ≥ 0}:

(4.1) α > 0, α²−β_1²−wb² > 0, λ_1 ≥ 0, λ_2 ≥ 0, W+E > 0, P′+Y+2E > 0, 4(P′+E)(Y+E)−X² > 0.

**Computation.** `code_blind_A3/fit_certificates.py` searches such polynomials with a floating point cone program; this is not part of the proof. The coefficients are rounded to multiples of 2^{−30} and stored in `code_blind_A3/certificates.json`. `code_blind_A3/verify_certificates.py` proves (4.1) for them in *exact* integer and rational arithmetic: a polynomial in (t,w) is positive on a box if all its Bernstein coefficients on the box are positive; boxes are halved until this holds or the box lies outside t²+w ≤ 1. The program terminates with success for each of the following certificates (output `verify_output.txt`):

| d | γ | range of s² | degree | use |
|---|---|---|---|---|
| 3 | 0.597 | [81/400, 1] | 8 | (P2) |
| 3 | 0.597 | [1/10, 81/400] | 9 | (P2) |
| 3 | 0.597 | [3/50, 1/10] | 10 | (P2) |
| 3 | 0.597 | [1/25, 3/50] | 11 | (P2) |
| 3 | 0.597 | [7/250, 1/25] | 12 | (P2) |
| 3 | 0.601 | [0, 7/250] | 11 | (P3) |
| 4 | 0.689 | [81/400, 1] | 8 | (P2) |
| 4 | 0.689 | [1/10, 81/400] | 9 | (P2) |
| 4 | 0.696 | [0, 1/10] | 9 | (P3) |

*Exactly this is proved by the computation:* the inequalities (4.1) for the listed polynomials, hence (2.1) for the listed γ and ranges of s². (4.1) has two variables, t and w; the parameter s is removed by the multipliers λ_1, λ_2.

**Consequences.** By Lemmas 1 and 3, |g−o| < 0.597R if d = 3 and s² ≥ 7/250, and |g−o| < 0.689R if d = 4 and s² ≥ 1/10. Moreover c_3 > 0.597 and c_4 > 0.689: the function Φ_d(γ) = ∫_h^1(t−γ)t^{d−2}√(1−t²)dt−h^d/((d−1)d(d+1)), h = (d+1)γ/d, has exactly one zero c_d in (0,d/(d+1)) and is positive for small γ; ball arithmetic gives Φ_3(0.597) > 0 > Φ_3(0.5971) and Φ_4(0.689) > 0 > Φ_4(0.6897) (`code_blind_A3/bracket_c3.py`, output `bracket_output.txt`). This proves (P2). For each d the ranges of s² in the table cover [0,1], so the largest γ in the table is a bound for all bodies. This proves (P3). ∎

`code_blind_A3/check_fields.py` is an independent floating point check of (2.1) and |β| ≤ α at 200000 random pairs (x,q) for each certificate, directly in ℝ^d with difference quotients: the minima are positive (output `check_fields_output.txt`).

## 5. What I know about the missing range

1. *Numerics (d = 3), not a proof.* For single values of s the cone problem of Lemma 3 was discretized on polar grids up to 48×96, with γ as the variable to be minimized. The minimal γ is 0.5967 for s = 0.1, 0.5956 (0.15), 0.5939 (0.2), 0.5885 (0.3), 0.5708 (0.5), 0.544 (0.7), 0.514 (0.9), always below c_3 = 0.59708. For s ≤ 0.07 the values on the grids are between 0.596 and 0.5971, that is, equal to c_3 up to the discretization error. So this gives no counterexample, and it indicates that Theorem 10 is true for d = 3 for s ≥ 0.1. For smaller s, rotation invariant certificates that depend on s only leave no visible room; the method of Section 4 alone will not close the gap.
2. *Why one certificate is not enough.* One field pair for all s ∈ [0,1] cannot give γ = c_3 in this numerical model: the best value is about 0.603 (d = 3) and 0.694 (d = 4, c_4 = 0.68964).
3. *A better adapted form for small tilt.* If s > 0, then 𝓜 = π_1q̂q̂ᵀ+(1−π_1)𝒱 with q̂ = 𝓜v/|𝓜v|, π_1 = |𝓜v|²/s², 𝒱 ⪰ 0, tr 𝒱 = 1, 𝒱v = 0 (Schur complement). So 𝓜 is a mixture of one tilted diameter (the case diam K = 2R of Theorem 7) and of the case of tilt zero. For a field A(ξ) = (τ,e) = 𝓜c(ξ), |c| ≤ 1, on the plane {t = 1} (rays x = t(1,ξ) from o) the claim follows if

 div_ξ[(h−τ/d)^d(e−τξ)] ≥ d(d−1)T^d(T−h) where T = (1+|ξ|²)^{−1/2} ≥ h−τ/d,

 together with a sign condition on the other rays. For one diameter this is an ordinary differential equation that can be integrated explicitly, and it gives one explicit function of s for each d. I did not find a field c that works for all mixtures with small s. This is the gap. The formula in this item is not used in Sections 2–4.

## 6. Time line (22 December 2026, Pacific time)

- 06:17 statement read. 06:45–07:05 Lemmas 1–3, Section 3. 07:10 first version. 07:15–07:47 certificates, exact verification, final text. FINAL. No hints, no literature search.
