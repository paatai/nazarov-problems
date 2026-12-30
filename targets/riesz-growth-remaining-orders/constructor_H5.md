Curated by Paata Ivanisvili

# N055, all non-integer s > 5 in all dimensions: no planar pieces in nice reflectionless measures (constructor H, fifth report)

30 December 2026. [H2], [H3], [H4] = `constructor_H2.md`, `constructor_H3.md`, `constructor_H4.md` in this folder; [G] = `targets/riesz-growth-all-radii/constructor_G.md`; [R4] = `targets/riesz-growth-integers/constructor_R4.md`; [Ref] = `targets/reflectionless-square-function/constructor_A.md`; [V] = `paper/reflectionless-all-dimensions/main.tex`. The condition (C) is not assumed.

**Status: complete; the whole text was re-read once by the author. Not audited. It depends on [H4] and [R4] (thinness), which are not audited either.**

## 1. Claims

s > 3 is not an integer; m = ⌊s⌋, k = m+1, γ = s-m ∈ (0,1). θ_ν(x,r) = r^{-s}ν(B(x,r)); E_ν(B) = ∬_{B×B}|x-y|^{1-s}dνdν; K(x) = x|x|^{-s-1}; 𝓡 is the set of all nice reflectionless measures μ ≠ 0 on ℝ^d (with any constant of niceness).

**Theorem W (weighted form of Theorem H5 of [H4]).** See Section 3.

**Theorem H8 (no planar pairs in thin clusters).** For C_0 >= 1 and c_0 ∈ (0,1) there are δ_1, ω_0 ∈ (0,1) and T_0 >= 1, depending on d, s, c_0, C_0, with the following property. Let μ ∈ 𝓡, θ_μ <= 1, x_0 ∈ supp μ, r_0 > 0, T >= T_0, θ_μ(x_0,r_0) >= T^{-C_0}, and suppose that there are a k-dimensional subspace L, N = L^⊥, and b ∈ N with |(z-x_0)_N-b| <= T^{-c_0}r_0 for all z ∈ supp μ with |z-x_0| <= T^{c_0/4}r_0. Then the pair (x_0,r_0) is not (δ_1,ω_0)-planar for μ (definition in Section 4; roughly: at this scale μ is not close to a multiple of the m-dimensional Hausdorff measure on an m-plane).

**Theorem H9.** Let s > 5 be not an integer, d > s+1, and let μ ≠ 0 be a nice reflectionless measure for the s-Riesz transform in ℝ^d. Then lim_{R→∞}R^{-g}μ(B(0,R)) = ∞ for every g < s/2+3/(2(s-2)).

With [H2], [H3] (3 < s <= 5) and [H4] (integers) the answer to Question 10.4 of Jaye and Nazarov is YES for all s in (3,d-1), in all dimensions.

## 2. Claim ledger

| No. | Statement | Status |
|---|---|---|
| H5.1 | Theorem W (Section 3) | [proof written], uses [H4, Proposition 3.1] |
| H5.2 | flat and planar measures, weak limits, no small masses off the plane (Section 4) | [proof written], uses Theorem W, [H4, Theorem H5, 3.1] |
| H5.3 | the heights improve at uniform scales (Section 5) | [proof written], uses [H3, 6.1] (Steps 1–3, 5), Theorem W |
| H5.4 | blocks of scales, Theorem H8 (Section 6) | [proof written], uses [H3, 7.1–7.4, 8.1] |
| H5.5 | growth on flat scales, Liouville theorem for their limits (Section 7) | [proof written], uses Theorem H8, [H3, 9.2], [H4, 5.1], [G, 7.1] |
| H5.6 | Theorem H9 (Section 8) | [proof written], uses [R4, Theorem B], [H4, 5.2, 6.1, 6.2] |

## 3. No concentration of energy: the weighted theorem

In this section s > 3 is any real number, n is an integer with s-1 < n <= s+1, n <= d, L is an n-dimensional subspace of ℝ^d, N = L^⊥, x = x_L+x_N. 𝓛_n and β(n,s) are the class and the number of [H4, Section 3]. For a measure ν let U_r(x) = ∫_{|x-y|<=r}|x-y|^{1-s}dν(y).

**Theorem W.** *Let C_0 >= 1, c_0 > 0. There are ζ = ζ(n,s,C_0,c_0) ∈ (0,1/16] and C_1 = C_1(d,s,n,C_0,c_0) with the following property. Let T >= 1, let ν be a measure on ℝ^d with sup θ_ν < ∞, let Ω ⊂ ℝ^d be open and φ >= 0 a Lipschitz function with compact support in Ω. Suppose*
(w0) θ_ν(x,r) <= T^{C_0} if φ(x) > 0, 0 < r <= 2;
(w1) there is a field G on supp ν∩Ω with ½∬_{|x-y|<=1}K(x-y)·(X(x)-X(y))dν(x)dν(y) = -∫G·X dν for all X ∈ Lip_0(Ω;ℝ^d);
(w2) ∫φ²(1+U_2+|G|)dν <= 1;
(w3) ∬_{|x-y|<=1}|φ(x)-φ(y)|²|x-y|^{-s-1}dν(x)dν(y) <= 1;
(w4) ∬_{|x-y|<=1}φ(x)²|x_N-y_N|²|x-y|^{-s-1}dν(x)dν(y) <= T^{-c_0}.
*Then ∫φ²U_rdν <= C_1r^ζ for 0 < r <= 1.*

The Lipschitz constant of φ and the size of its support do not enter. If the left sides of (w2), (w3) are <= 𝒩, and that of (w4) is <= 𝒩T^{-c_0}, then ∫φ²U_rdν <= C_1r^ζ𝒩 (replace φ by 𝒩^{-1/2}φ). This homogeneous form is used below. (For φ = a cut-off function one gets Theorem H5 of [H4] again.)

*Proof.* Let ζ = min{β(n,s)/8, 1/16, c_0/(8(C_0+1))} and suppose that the theorem is false for this ζ. Then there are T_j, ν_j, φ_j, G_j as above with S_j := sup_{0<r<=1}r^{-ζ}𝒢_j(r) → ∞, 𝒢_j(r) := ∫φ_j²U_rdν_j (U_r belongs to ν_j). We omit the index j at φ, G, ν if no confusion is possible. By (w2) 𝒢_j(r) <= 1 for r <= 2.

**3.1. Extremal scale.** By (w0) U_r(x) <= CT_j^{C_0}r if φ(x) > 0, r <= 1, so r^{-ζ}𝒢_j(r) <= CT_j^{C_0}r^{1-ζ}. As in [H4, 4.1]: T_j → ∞; there is r_j ∈ (0,1] with r_j^{-ζ}𝒢_j(r_j) >= ½S_j, and with g_j = 𝒢_j(r_j), for large j,
(3.1) r_j → 0, g_j >= r_j^ζ, r_j >= T_j^{-2C_0}, 𝒢_j(Rr_j) <= 2R^ζg_j for 0 < R <= 2/r_j.

**3.2. Typical points.** Let u = U_{r_j}, N(x) = ∫_{|x-y|<=1}|x_N-y_N|²|x-y|^{-s-1}dν(y), J(x) = ∫_{|x-y|<=1}|φ(x)-φ(y)|²|x-y|^{-s-1}dν(y). dm_j = g_j^{-1}φ²u dν_j is a probability measure on {φ > 0}. *There are Λ = Λ(d,ζ) and, for large j, points x_j ∈ supp ν_j with φ(x_j) > 0, 0 < u_j := u(x_j) < ∞ such that, with B_R = B(x_j,Rr_j),*
(T1) U_{Rr_j}(x_j) <= Λmax(R^{2ζ},R^{ζ/2})u_j for R = 2^i <= 2/r_j, i ∈ ℤ;
(T2) ∫_{B_R}φ²U_{ϱr_j}dν <= ΛR^{2ζ}(ϱ/R)^{ζ/2}φ(x_j)²u_jν(B_R) for R = 2^i, i >= 0, ϱ = 2^l, l <= i+1, ϱr_j <= 1;
(T3) ∫_{B_R}φ²N dν <= RT_j^{-c_0/4}φ(x_j)²u_jν(B_R) for R = 2^i, i >= 0;
(T4) ∫_{B_R}(J+φ²|G|)dν <= Rr_j^{-2ζ}φ(x_j)²u_jν(B_R) for R = 2^i, i >= 0, and J(x_j) <= r_j^{-2ζ}φ(x_j)²u_j.
*Proof.* For H >= 0 and ϱ > 0 the covering inequality ∫_{B(y,ϱ)}ν(B(x,ϱ))^{-1}dν(x) <= C_d gives
(3.2) ∫[φ(x)²u(x)ν(B(x,ϱ))]^{-1}∫_{B(x,ϱ)}H dν dm_j(x) <= C_dg_j^{-1}∫H dν.
(T1), (T2): by Chebyshev's inequality, (3.1) and (3.2) with H = φ²U_{ϱr_j}, exactly as in [H4, 4.2], the m_j-measure of the set where (T1) or (T2) fails is <= C_{d,ζ}/Λ <= 1/2. (T3): by (3.2) with H = φ²N and (w4) it fails on a set of measure <= CΣ_i2^{-i}T_j^{c_0/4-c_0}r_j^{-ζ} <= CT_j^{-3c_0/4+2C_0ζ} → 0. (T4): by (3.2) with H = J+φ²|G|, (w2), (w3), and by ∫(J/(φ²u))dm_j <= g_j^{-1}∫J dν, it fails on a set of measure <= CΣ_i2^{-i}r_j^{2ζ}r_j^{-ζ} → 0. ∎

**3.3. Blow-up.** Let ν̃_j(F) = (u_jr_j^{s-1})^{-1}ν_j(x_j+r_jF), φ̃_j(y) = φ_j(x_j+r_jy)/φ_j(x_j), Ũ_R(y) = ∫_{|y-z|<=R}|y-z|^{1-s}dν̃_j(z) = U_{Rr_j}(x_j+r_jy)/u_j, G̃_j(y) = (r_j/u_j)G_j(x_j+r_jy). Then, for dyadic R >= 1 (R <= 2/r_j in (3.3)) and dyadic ϱ,
(3.3) Ũ_1(0) = 1, Ũ_ϱ(0) <= Λϱ^{ζ/2} (ϱ <= 1), Ũ_R(0) <= ΛR^{2ζ}, ν̃_j(B(0,R)) <= ΛR^{s-1+2ζ};
(3.4) ∫_{B(0,R)}φ̃_j²Ũ_ϱdν̃_j <= Λ²R^{s-1+4ζ}(ϱ/R)^{ζ/2} (ϱ <= 2R);
(3.5) ∬_{y∈B(0,R),|y-z|<=1/r_j}{φ̃_j(y)²|y_N-z_N|²+|φ̃_j(y)-φ̃_j(z)|²}|y-z|^{-s-1}dν̃_jdν̃_j → 0, ∫_{B(0,R)}φ̃_j²|G̃_j|dν̃_j → 0;
(3.6) ∫_{|z|<=1/r_j}|1-φ̃_j(z)|²|z|^{-s-1}dν̃_j(z) → 0.
For instance J(x_j+r_jy) = φ(x_j)²u_jr_j^{-2}∫_{|y-z|<=1/r_j}|φ̃_j(y)-φ̃_j(z)|²|y-z|^{-s-1}dν̃_j(z), so (T4) gives the bounds Rr_j^{2-2ζ}ν̃_j(B(0,R)) and r_j^{2-2ζ} for the second part of the first integral in (3.5) and for (3.6); and ∫_{B_R}φ²|G|dν = φ(x_j)²(u_j/r_j)(u_jr_j^{s-1})∫_{B(0,R)}φ̃_j²|G̃_j|dν̃_j gives the bound Rr_j^{1-2ζ}ν̃_j(B(0,R)) for the last integral in (3.5).
By (3.6), for every R,
(3.7) ν̃_j({z ∈ B(0,R): |φ̃_j(z)-1| >= ½}) → 0.
A subsequence of ν̃_j converges weakly to a measure λ on ℝ^d. Let Θ: [0,∞) → [0,1] be Lipschitz with constant 4, Θ = 0 on [0,¼], Θ = 1 on [½,∞), and Θ_j = Θ(φ̃_j). So Θ_j <= 16φ̃_j², and by (3.7) also Θ_jν̃_j → λ weakly.

**3.4. The limit has zero field.** Let X̃ ∈ Lip_0(B(0,R);ℝ^d), R' >= 4R. The field X(x) = X̃(y)Θ_j(y), y = (x-x_j)/r_j, is Lipschitz, and its support lies in {φ_j > 0} ⊂ Ω. (w1), multiplied by r_j^s(u_jr_j^{s-1})^{-2}, becomes
(3.8) ½∬_{|y-z|<=1/r_j}K(y-z)·(X̃(y)Θ_j(y)-X̃(z)Θ_j(z))dν̃_jdν̃_j = -∫G̃_j·X̃Θ_jdν̃_j.
The right side tends to 0 by (3.5), since Θ_j <= 16φ̃_j². On the left side:
- *Pairs with |y-z| > R'.* One of the points, say y, lies in B(0,R), and |z| >= R'/2, |z| <= 2/r_j. By (3.3) ∫_{R'/2<=|z|<=2/r_j}|z|^{-s}dν̃_j <= CΣ_{i>=0}(2^iR')^{-1}Ũ_{2^iR'}(0) <= CR'^{2ζ-1} (radii <= 2/r_j). So they contribute <= C_{X̃}R'^{2ζ-1}.
- *Pairs with |y-z| <= R'.* Write X̃(y)Θ_j(y)-X̃(z)Θ_j(z) = ½(Θ_j(y)+Θ_j(z))(X̃(y)-X̃(z))+½(Θ_j(y)-Θ_j(z))(X̃(y)+X̃(z)). The second term vanishes unless max(φ̃_j(y),φ̃_j(z)) >= ¼ and one of the points lies in B(0,R); by the Cauchy–Schwarz inequality it contributes at most
 C_{X̃}(∬_{y∈B(0,R),|y-z|<=R'}|φ̃_j(y)-φ̃_j(z)|²|y-z|^{-s-1})^{1/2}(∬_{y∈B(0,2R'),|y-z|<=R'}φ̃_j(y)²|y-z|^{1-s})^{1/2} → 0
by (3.5) and (3.4). In the first term the pairs with |y-z| < ϱ contribute <= C_{X̃}∫_{B(0,2R)}φ̃_j²Ũ_ϱdν̃_j <= C_{X̃}ϱ^{ζ/2} by (3.4); in the other pairs we can pass to the limit, because Θ_j ν̃_j → λ and (1-Θ_j)ν̃_j → 0 on bounded sets.
So |½∬_{ϱ<=|y-z|<=R'}K(y-z)·(X̃(y)-X̃(z))dλdλ| <= C_{X̃}(ϱ^{ζ/2}+R'^{2ζ-1}) for all ϱ < 1, R' >= 4R outside countable sets.

**3.5. End.** By (3.4) and lower semicontinuity (for the measures Θ_jν̃_j), for R >= 1, 0 < ϱ <= 2R, ∬_{B(0,R)²,|y-z|<=ϱ}|y-z|^{1-s}dλdλ <= CR^{s-1+4ζ}(ϱ/R)^{ζ/2}, and by (3.3) λ(B(0,R)) <= CR^{s-1+2ζ}. So the double integral ½∬K(y-z)·(X̃(y)-X̃(z))dλdλ converges absolutely, and by 3.4 it is 0. By (3.5), ∬Θ_j(y)Θ_j(z)|y_N-z_N|²|y-z|^{-s-1} → 0 on bounded sets, so y_N = z_N for λ×λ-almost all (y,z), and λ lives on an affine plane 𝐛+L. As in [H4, 4.4], 1 = Ũ_1(0) and Ũ_ϱ(0) <= Λϱ^{ζ/2} give λ(closure of B(0,1)) > 0, so |𝐛| <= 1. Hence λ, as a measure on ℝ^n with the origin 𝐛, belongs to 𝓛_n (Q = 0), λ ≠ 0, and 𝔇_𝐛(R) <= CR^{-1+2ζ} for R >= 1. As 2ζ < β(n,s), [H4, Proposition 3.1] gives λ = 0, a contradiction. ∎

## 4. Flat measures, planar measures, small masses off the plane

From now on s > 3 is not an integer; m, k, γ as in Section 1. Put α_1 = γ/4, α_2 = γ/2, α_4 = γ/8. β = β(k,s), and h, κ_R = 2-2e, 𝓛_n, χ are as in [H4, Section 3]. For ν ∈ 𝓡 and n_0 > 0 there is Q = Q_ν(n_0) ∈ ℝ^d with ([H3, (3.4)])
(4.1) ½∬_{B(0,n_0)²}K(x-y)·(X(x)-X(y))dνdν = -∫(Q+F)·X dν, F(x) = ∫_{|y|>=n_0}[K(x-y)-K(-y)]dν(y), X ∈ Lip_0(B(0,n_0/2);ℝ^d).

**4.1. Flat measures.** Let c_0 ∈ (0,1), C_0 >= 1, T >= 1. ν ∈ 𝓡 is called *T-flat* (for (c_0,C_0)) if sup θ_ν <= T^{C_0} and if there are a k-dimensional subspace L, N = L^⊥, and b ∈ N with |x_N-b| <= T^{-c_0} for all x ∈ supp ν, |x| <= T^{c_0/4}.

**Lemma 4.1 (how Theorem W is used).** *Let ϱ_u ∈ (0,1]. There are ζ ∈ (0,1), C_1, T_3, depending on d, s, c_0, C_0, ϱ_u (ζ not on ϱ_u), such that the following holds for T >= T_3. Let ν be T-flat, Ω ⊂ B(0,½T^{c_0/4}) open, and G a field on supp ν∩Ω with*
(4.2) ½∬_{|x-y|<=ϱ_u}K(x-y)·(X(x)-X(y))dνdν = -∫G·X dν for all X ∈ Lip_0(Ω;ℝ^d).
*Let φ >= 0 be Lipschitz with compact support in Ω and 𝒩 = ∫φ²(1+U_{2ϱ_u}+|G|)dν+∬_{|x-y|<=ϱ_u}|φ(x)-φ(y)|²|x-y|^{-s-1}dνdν. Then ∫φ²U_rdν <= C_1r^ζ𝒩 for 0 < r <= ϱ_u.*
*Proof.* Let ϱ_u = 1 (in general dilate by ϱ_u; for large T the dilated measure is T-flat for (c_0/2,C_0+1)). Only (w4) has to be checked, with n = k and T^{-c_0/2}. Let η(x) = x_N-b, so |η| <= T^{-c_0} at the points that occur. Use X = φ²η in (4.2). As (x-y)·v = (η(x)-η(y))·v for v ∈ N and (η(x)-η(y))·(φ(x)²η(x)-φ(y)²η(y)) = |φ(x)η(x)-φ(y)η(y)|²-(φ(x)-φ(y))²η(x)·η(y),
 ∬_{|x-y|<=1}|φ(x)η(x)-φ(y)η(y)|²|x-y|^{-s-1}dνdν <= T^{-2c_0}𝒩+2T^{-c_0}𝒩,
and φ(x)²|η(x)-η(y)|² <= 2|φ(x)η(x)-φ(y)η(y)|²+2(φ(x)-φ(y))²|η(y)|². So the left side of (w4) is <= 8T^{-c_0}𝒩 <= T^{-c_0/2}𝒩 for large T. ∎

**Lemma 4.2 (weak limits).** *Let a″ ∈ (0,1), A' >= 1, and let ν_j ∈ 𝓡 be T_j-flat (for fixed (c_0,C_0)), T_j → ∞, 0 ∈ supp ν_j. Suppose that there are integers I_j → ∞ with, for 0 <= i <= I_j,*
(4.3) ν_j(B(0,2^i)) <= A'2^{i(s-a″)}, E_{ν_j}(B(0,2^i)) <= A'2^{i(s+1-2a″)}, and lim_j∫_{|y|>=2^{I_j}}|y|^{-s-1}dν_j(y) = 0.
*(a) There are ζ > 0 and C (depending on d, s, c_0, C_0, a″, A') with ∬_{B(0,ρ)²,|x-y|<=r}|x-y|^{1-s}dν_jdν_j <= Cρ^{s+1-2a″}(r/ρ)^ζ for dyadic ρ >= 1, 0 < r <= ρ, j >= j(ρ).*
*(b) After rotations L_j = L, and a subsequence converges weakly to a measure ν with supp ν ⊂ L ≅ ℝ^k. E_{ν_j}(B) → E_ν(B) for all balls B with ν(∂B) = 0. If ν ≠ 0, then ν ∈ 𝓛_k, Q = 0 in [H4, (3.3)], and limsup_j|Q_{ν_j}(n_0)| → 0 for n_0 → ∞.*
*(c) With C_* = C_*(s): for p ∈ L, 0 < r <= R, 𝔇_p(R) = Σ_{i>=0}2^{-i}θ_ν(p,2^iR):*
(4.4) θ_ν(p,r) <= C_*𝔇_p(R)(R/r)^{1-β}, E_ν(B(p,R)) <= C_*𝔇_p(R)²R^{s+1}, h(χ_{p,R}ν) <= C_*𝔇_p(R)³R^{s+κ_R}.
*Proof.* This is the argument of [H4, 5.1, (a)–(d)]. For dyadic n_0 >= 4 and j >= j(n_0), the field F_j in (4.1) satisfies |F_j(x)| <= C|x|∫_{|y|>=n_0}|y|^{-s-1}dν_j <= C|x|(n_0^{-1-a″}+ϵ_j), ϵ_j → 0, and |Q_{ν_j}(n_0)-Q_{ν_j}(n_0')| <= Cn_0^{-a″} for n_0 <= n_0' <= 2^{I_j}. (4.1) with n_0 = 8ρ and X = f𝐞, f = 1 on B(0,2ρ), f = 0 off B(0,4ρ), gives |Q_{ν_j}(8ρ)|ν_j(B(0,2ρ)) <= C{ρ^{-1}E_{ν_j}(B(0,8ρ))+ρ^{-a″}ν_j(B(0,4ρ))} <= Cρ^{s-2a″} for j >= j(ρ). As in Lemma 4.1 (with a cut-off function in place of φ, and pairs at all distances) the N-energy of ν_j on B(0,8ρ) is <= C_ρT_j^{-c_0} <= T_j^{-c_0/2}. So Theorem H5 of [H4] can be applied to ρ^{a″-s}ν_j(ρ·) with n = k, C_0+1, c_0/2 and a Λ_0 independent of ρ, j; this is (a). (b): as |b_j| <= T_j^{-c_0} (0 ∈ supp ν_j), the limit lives on L. By (a) the pairs with small |x-y| are uniformly negligible, so energies converge, and the equations (4.1) converge; ν satisfies (3.1), (3.2) of [H4] by (4.3), (a), and (3.3) with Q = lim_{n_0}lim_jQ_{ν_j}(n_0). By [H4, Proposition 3.1] Q = 0 if ν ≠ 0. (c): the first and the third bound are [H4, (3.4)]; the second one follows by integrating the first one: ∫_{|x-y|<2R}|x-y|^{1-s}dν(y) <= CR𝔇_x(2R) <= CR𝔇_p(R) for |x-p| < R. ∎

**4.3. Planar measures.** For an m-dimensional subspace P let H_P be the m-dimensional Hausdorff measure on P; x_⊥, x_P are the components of x orthogonal to P and in P. δ-closeness is defined as in [H3, Section 5]; if λ_j → λ weakly, then λ_j is δ-close to λ for large j. The field of H_P is c_s|x_⊥|^{-γ-1}x_⊥ for x ∉ P, c_s > 0, and E_{H_P}(B(0,R)) = e_mR^{m+1-γ}, e_m = e(s) (note 2m-(s-1) = m+1-γ).
**Definition.** Let A >= 1, δ, ω ∈ (0,1). ν ∈ 𝓡 with 0 ∈ supp ν is *(δ,ω)-planar along P* if
(a) ν is δ-close to H_P;
(b) |x_⊥| <= ω2^{i(1+α_2)} for all x ∈ supp ν with |x| <= 2^i, i = 0, 1, 2, …;
(c) there is I ∈ ℕ with 2^{Iα_2} >= 1/ω such that ν(B(0,2^i)) <= A2^{i(m+α_4)} and E_ν(B(0,2^i)) <= A2^{i(m+1-γ+2α_4)} for 0 <= i <= I, and ∫_{|y|>=2^I}|y|^{-s-1}dν(y) <= ω².
For μ ∈ 𝓡, x ∈ supp μ, r, c > 0 let μ^{x,r,c}(F) = c^{-1}r^{-m}μ(x+rF) ∈ 𝓡. The pair (x,r) is (δ,ω)-planar for μ if μ^{x,r,c} is (δ,ω)-planar along some P for some c > 0.
(The definition is that of [H3], with the bound of the energy added in (c).) The constant A is fixed in 6.1; it depends only on s, and A >= 2^{m+1}(ω_m+1)+2e_m (ω_m = volume of the unit ball of ℝ^m). If δ <= δ_*(m), then (a) gives
(4.5) c_m <= ν(B(0,1/2)), ν(B(0,3)) <= C_m, with c_m, C_m > 0 depending only on m.
Since m+α_4 = s-(γ-α_4) and m+1-γ+2α_4 = s+1-2(γ-α_4), a sequence of T_j-flat, (δ_j,ω_j)-planar measures along the same P with T_j → ∞, δ_j <= δ_*, ω_j → 0 satisfies the hypotheses of 4.2 with a″ = γ-α_4, A' = A; by (b), (4.5) its weak limits live on P and are not 0.

**Lemma 4.3 (no small masses off the plane).** *Let ν_j satisfy the hypotheses of Lemma 4.2 and let ν_j → cH_P weakly, c > 0. Then sup{|x_⊥| : x ∈ supp ν_j, |x| <= R} → 0 for every R > 0.*
*Proof.* Let c = 1 (multiply by a constant; this changes C_0 to C_0+1). Otherwise, after passing to a subsequence, there are y_j ∈ supp ν_j, y_j → y, y ∉ P. Let 𝐞 = y_⊥/|y_⊥|, ϱ = min(1,|y_⊥|/4), B_* = B(y,2ϱ), so dist(B_*,P) >= 2ϱ. C_y, c_y denote positive constants that may depend on y (and on d, s, c_0, C_0, a″, A' and the number n_0 below), but not on j and i.
*(1) The field.* For x ∈ B(y,ϱ) let G_j(x) = Q_{ν_j}(n_0)+F_j(x)+∫_{B(0,n_0)∖B_*}K(x-z)dν_j(z). By Lemma 4.2(b), (4.3) and the weak convergence, lim_{n_0→∞}limsup_jsup_{B(y,ϱ)}|G_j(x)-c_s|x_⊥|^{-γ-1}x_⊥| = 0, as in [H3, Lemma 5.1]. So for a suitable n_0 and large j, 𝐞·G_j >= E_0 = c_y > 0 and |G_j| <= C_y on B(y,ϱ). By (4.1)
(4.6) ½∬_{B_*²}K(x-z)·(X(x)-X(z))dν_jdν_j = -∫G_j·X dν_j for X ∈ Lip_0(B(y,ϱ);ℝ^d).
*(2) Notation.* ϱ_i = ϱ(½+2^{-i-1}), B_i = B(y,ϱ_i) (i >= 0), B_{-1} = B_*; M_i = ν_j(B_i), Z_i = ∬_{B_i²}|x-z|^{1-s}dν_jdν_j, A_i = M_i+Z_i (i >= 0), S_i = Σ_{l=0}^i2^{l(s+1)}M_{l-1}. φ_i = 1 on B_{i+1}, φ_i = 0 off B(y,(ϱ_i+ϱ_{i+1})/2), 0 <= φ_i <= 1, with Lipschitz constant 2^{i+3}/ϱ. If x ∈ supp φ_i and z ∈ B_{l-1}∖B_l, 0 <= l <= i, then |x-z| >= 2^{-l-3}ϱ.
*(3) First inequality.* (4.6) with X = φ_i²𝐞 gives E_0M_{i+1} <= 2∫_{supp φ_i}∫_{B_*}|x-z|^{-s}min(1,2^{i+4}|x-z|/ϱ)dν_j(z)dν_j(x). The points z ∈ B_i contribute <= C_y2^iZ_i, those in B_{l-1}∖B_l contribute <= C_y2^{ls}M_{l-1}M_i. So
(4.7) M_{i+1} <= C_y{2^iZ_i+S_iM_i}.
*(4) Second inequality.* Apply Lemma 4.1 to φ_i with ϱ_u = ϱ/2, Ω = B(y,ϱ), and the field G_j(x)+∫_{B_*,|x-z|>ϱ_u}K(x-z)dν_j(z), which is bounded by C_y. The number 𝒩_i belonging to φ_i is <= C_y{4^iZ_i+(1+S_i)M_i}: in the double integral with |φ_i(x)-φ_i(z)|² <= min(1,4^{i+3}|x-z|²/ϱ²) the pairs in B_i² give <= C_y4^iZ_i and the pairs (x,z) ∈ supp φ_i×(B_{l-1}∖B_l) give <= C_y2^{l(s+1)}M_{l-1}M_i; similarly for U_{2ϱ_u}. Hence for 0 < r <= 1
(4.8) Z_{i+1} <= ∫_{B_{i+1}}U_{rϱ_u}dν_j+C_yr^{1-s}M_{i+1}² <= C_yr^ζ{4^iZ_i+(1+S_i)M_i}+C_yr^{1-s}M_{i+1}².
*(5) Iteration.* Suppose A_i <= 1 and S_{i+1} <= 1. Take r = A_i^{1/s} in (4.8): Z_{i+1} <= C_y4^iA_i^{1+ζ/s}. Insert this in (4.7) for i+1, and use Z_{i+2} <= Z_{i+1}, M_{i+1} <= A_i:
(4.9) A_{i+2} <= C_y{8^iA_i^{ζ/s}+S_{i+1}}A_i.
Let Λ_2 = 3s/ζ+s+2. *There is κ > 0, independent of j, such that M_{-1}+A_0 <= κ implies A_i <= κ2^{Λ_2(1-i)} for all i >= 0.* For i = 0, 1 this is clear. If it holds up to i+1, then S_{i+1} <= M_{-1}+Σ_{l>=1}2^{l(s+1)}κ2^{Λ_2(2-l)} <= C(s,ζ)κ, and 8^iA_i^{ζ/s} <= (κ2^{Λ_2})^{ζ/s}, as Λ_2ζ/s >= 3. So for small κ the factor of A_i in (4.9) is <= 2^{-2Λ_2}.
*(6) End.* As closure(B_*)∩P = ∅, M_{-1} → 0 for j → ∞, and Z_0 <= ∬_{B_*²,|x-z|<=r}|x-z|^{1-s}+r^{1-s}M_{-1}² is small for large j by Lemma 4.2(a). So M_i → 0 for i → ∞, that is, ν_j(B(y,ϱ/2)) = 0 for large j, against y_j ∈ supp ν_j, y_j → y. ∎

**Corollary 4.4.** *Let δ_1, ω_0 ∈ (0,1), A_0 >= 1. There are δ_2 ∈ (0,1), I_0 ∈ ℕ, T_4 (depending on d, s, c_0, C_0, δ_1, ω_0, A_0) with the following property. Let ν be T-flat, T >= T_4, 0 ∈ supp ν, let ν be δ_2-close to H_P, and suppose that for some I' >= I_0*
 ν(B(0,2^i)) <= A_02^{i(m+α_4/2)}, E_ν(B(0,2^i)) <= A_02^{i(m+1-γ+α_4)} (0 <= i <= I'), ∫_{|y|>=2^{I'}}|y|^{-s-1}dν <= δ_2.
*Then ν is (δ_1,ω_0)-planar along P.*
*Proof.* Otherwise there are ν_j with these properties for δ_2 = 1/j, I_0 = j, T_4 = j, not (δ_1,ω_0)-planar; rotate so that P is fixed. Lemma 4.2 applies with a″ = γ-α_4/2, and ν_j → H_P. (a) holds for j > 1/δ_1. The bounds in (c) hold for all 0 <= i <= I'_j and large j: for i >= i(A_0) because 2^{iα_4/2} >= A_0/A, and for the finitely many other i because ν_j(B(0,2^i)) → ω_m2^{im} and E_{ν_j}(B(0,2^i)) → e_m2^{i(m+1-γ)} (Lemma 4.2(b)) and A > ω_m, e_m. Fix I with 2^{Iα_2} >= 1/ω_0 and CA_02^{-I(1+γ-α_4/2)} <= ω_0²/2; then ∫_{|y|>=2^I}|y|^{-s-1}dν_j <= ω_0²/2+1/j <= ω_0² for large j. (b) is trivial if 2^{iα_2} >= 1/ω_0, and for the finitely many other i it holds for large j by Lemma 4.3. So ν_j is (δ_1,ω_0)-planar for large j, a contradiction. ∎

## 5. The heights improve at uniform scales

**Lemma 5.1.** *There are δ_0 ∈ (0,δ_*], ω_1 ∈ (0,1), T_5 >= 1 and C_7, depending on d, s, c_0, C_0 (and A), such that the following holds. Let ν ∈ 𝓡 be T-flat, T >= T_5, and (δ_0,ω)-planar along P, 0 < ω <= ω_1. Then there is an m-dimensional subspace P', whose distance from P (as projections) is <= C_7ω, such that, with ⊥' for P',*
(5.1) |x_{⊥'}| <= ½·2^{-α_1}ω2^{i(1+α_2)} for all x ∈ supp ν with |x| <= 2^{i-1}, i = 0, 1, 2, ….

*Proof.* This is [H3, Lemma 6.1]; there (3.3) of [H3] was used, which is not available here. Suppose the lemma is false. Then there are T_n-flat, (1/n,ω_n)-planar measures ν_n along the same P (after rotations), T_n >= n, ω_n <= 1/n, for which no P' with distance <= C_7ω_n works (C_7 is chosen in Step 5). By 4.3, Lemma 4.2 applies (a″ = γ-α_4), ν_n → H_P, and Q_n(n_0) := Q_{ν_n}(n_0) → 0 in the sense stated there. Let u_n(x) = x_⊥/ω_n; |u_n(x)| <= 2^{i(1+α_2)} for x ∈ supp ν_n, |x| <= 2^i.

*Steps 1–3* are those of [H3, 6.1], with two changes: in Step 1 the bound ∬_{B(0,8R)²}|x-y|^{1-s}dν_ndν_n <= C_R comes from (c) in 4.3 (instead of (3.3) there); in Step 3 the pairs with |x-y| < τ contribute <= C(∬_{B(0,n_0)²}|u_n(x)-u_n(y)|²|x-y|^{-s-1})^{1/2}(∬_{B(0,n_0)²,|x-y|<τ}|x-y|^{1-s})^{1/2} <= Cτ^{ζ/2} by Lemma 4.2(a). In Step 2 the mass ν_n(B(x,τ)) >= cτ^m for x ∈ supp ν_n∩B(0,R), n >= n(τ,R), follows from (b) in 4.3 and ν_n → H_P. The results are:
(5.2) for R = 2^i >= 4: ∬_{B(0,R)²}|u_n(x)-u_n(y)|²|x-y|^{-s-1}dν_ndν_n <= C_R, and |Q_n(8R)|+|F_n(x)| <= C_R, |Q_n(8R)_⊥|+|F_n(x)_⊥| <= C_Rω_n for |x| <= 2R (F_n = F for n_0 = 8R);
(5.3) there are a_0 ∈ P^⊥ and a linear map B: P → P^⊥, |a_0|, |B| <= C, such that for a subsequence ν_n({x ∈ B(0,R): |u_n(x)-a_0-Bx_P| > η}) → 0 for all η, R > 0.

*Step 4 (uniform convergence). For every R: sup{|u_n(x)-a_0-Bx_P| : x ∈ supp ν_n, |x| <= R} → 0.* As 0 ∈ supp ν_n and u_n(0) = 0, this gives a_0 = 0.
Suppose not. Then (subsequence) there are η_2 ∈ (0,1), unit vectors 𝐞_n ⊥ P and y_n ∈ supp ν_n∩B(0,R) with v_n(y_n) >= η_2, v_n(x) := 𝐞_n·(x_⊥/ω_n-a_0-Bx_P), and
(5.4) (x-z)·𝐞_n' = ω_n(v_n(x)-v_n(z)), 𝐞_n' = 𝐞_n-ω_nB^T𝐞_n.
Fix n_0 = 8R', R' >= 2(R+2) a power of 2, and let E_n = supp ν_n∩B(0,n_0). In this step C, c do not depend on n and on the index i below; they may depend on R, n_0, η_2. We have |v_n| <= C on E_n. Fix C_6 larger than this C and put Ψ(x) = v_n(x)-C_6|x-y_n|². So Ψ < 0 on E_n∖B(y_n,1). Let
 c_{-1} = η_2/8, c_i = η_2(½-2^{-i-2}) (i >= 0), O_i = {x ∈ E_n: Ψ(x) > c_i} ⊂ B(y_n,1) (i >= -1), g_i = (Ψ-c_i)_+ (i >= 0).
So c_{i+1}-c_i >= η_22^{-i-3} for i >= 0, c_0-c_{-1} = η_2/8. On E_n the functions g_i coincide with Lipschitz functions supported in B(y_n,2).
*(i) The identity.* Let p(x) = ∫_{B(0,n_0)}|x-z|^{1-s}dν_n(z), a = x-y_n, b = z-y_n. By (5.4), the left side of (4.1) for X = g_i𝐞_n' is (ω_n/2)∬|x-z|^{-s-1}(v_n(x)-v_n(z))(g_i(x)-g_i(z)), v_n = Ψ+C_6|a|², and
 (|a|²-|b|²)(g_i(x)-g_i(z)) = 2(a-b)·(g_i(x)a-g_i(z)b)-|a-b|²(g_i(x)+g_i(z)).
With (4.1) for X = g_i(x)(x-y_n) this gives, for D_i := ½∬_{B(0,n_0)²}|x-z|^{-s-1}(Ψ(x)-Ψ(z))(g_i(x)-g_i(z))dν_ndν_n >= 0,
(5.5) D_i = C_6∫g_ip dν_n+2C_6∫(Q_n+F_n)·(x-y_n)g_idν_n-ω_n^{-1}∫(Q_n+F_n)·𝐞_n'g_idν_n <= C_6∫g_ip dν_n+C∫g_idν_n,
by (5.2).
*(ii) Low points do no harm.* Let x ∈ O_i. If z ∈ O_{l-1}∖O_l with 0 <= l <= i-1, then Ψ(x)-Ψ(z) >= c_{l+1}-c_l >= η_22^{-l-3}; if z ∈ E_n∖O_{-1}, then Ψ(x)-Ψ(z) >= η_2/8. So with r_l = (η_22^{-l-6}/C_6)^{1/2}: C_6|x-z|^{1-s} <= ⅛(Ψ(x)-Ψ(z))|x-z|^{-s-1} if |x-z| <= r_l, and C_6|x-z|^{1-s} <= C2^{l(s-1)/2} if |x-z| > r_l (with l = 0 for z ∈ E_n∖O_{-1}). The pairs (x,z) ∈ O_i×(E_n∖O_i) and their mirror images contribute ∫g_i(x)∫_{E_n∖O_i}(Ψ(x)-Ψ(z))|x-z|^{-s-1}dν_n(z)dν_n(x) to D_i. Hence
(5.6) C_6∫g_ip dν_n <= C_6W_i+⅛D_i+C(1+S_i)∫g_idν_n, W_i := ∫g_i(x)∫_{O_{i-1}}|x-z|^{1-s}dν_n(z)dν_n(x), S_i := Σ_{l=0}^{i-1}2^{l(s-1)/2}ν_n(O_{l-1}).
*(iii) Coercivity.* Let 0 < τ_0 < 1/4. For n >= n(τ_0) and x ∈ E_n∩B(y_n,1), ν_n({z: τ_0 < |x-z| < 2τ_0}) >= cτ_0^m, because x has a distance <= Cω_n from P and ν_n → H_P; and ν_n({z ∈ B(0,R+4): Ψ(z) > η_2/8}) <= ν_n({z ∈ B(0,R+4): v_n(z) > η_2/8}) → 0 by (5.3). So D_i >= cη_2τ_0^{-1-γ}∫g_idν_n for n >= n(τ_0), all i. Fix τ_0 so small that this and (5.5), (5.6) give, for n >= n_1 (independent of i) and as long as S_i <= 1,
(5.7) D_i+∫g_i(1+p)dν_n <= CW_i.
*(iv) Theorem W.* Let φ_i = min(1,g_i/(c_{i+1}-c_i)); φ_i = 1 on O_{i+1}. Since |φ_i(x)-φ_i(z)|² <= (c_{i+1}-c_i)^{-2}(Ψ(x)-Ψ(z))(g_i(x)-g_i(z)) and φ_i² <= g_i/(c_{i+1}-c_i), the number 𝒩 of Lemma 4.1 for φ_i, ϱ_u = 1 and the field Q_n+F_n+∫_{|x-z|>1,|z|<n_0}K(x-z)dν_n(z) (bounded by C) is <= C4^iD_i+C2^i∫g_i(1+p)dν_n <= C4^iW_i. So ∫_{O_{i+1}}U_rdν_n <= Cr^ζ4^iW_i for 0 < r <= 1. As g_{i+1} <= C,
 W_{i+1} <= C∫_{O_{i+1}}{U_r+r^{1-s}ν_n(O_i)}dν_n <= C{r^ζ4^iW_i+r^{1-s}ν_n(O_i)ν_n(O_{i+1})}.
By (5.7) ν_n(O_{i+1}) <= (c_{i+1}-c_i)^{-1}∫g_idν_n <= C2^iW_i for i >= 0. So for i >= 1, if W_{i-1} <= 1, the choice r = W_{i-1}^{1/s} gives
(5.8) W_{i+1} <= C4^iW_{i-1}^{ζ/s}W_i.
*(v) Iteration.* W_i is non-increasing in i. Let Λ_3 = 2s/ζ+s+3. *There is κ > 0, independent of n, such that W_0+ν_n(O_{-1}) <= κ implies W_i <= κ2^{Λ_3(1-i)} for all i >= 0 (n >= n_1).* Clear for i = 0, 1. If it holds up to i >= 1, then S_i <= C{ν_n(O_{-1})+Σ_{l>=2}2^{l(s-1)/2}2^{l}κ2^{Λ_3(3-l)}} <= Cκ <= 1, and similarly for smaller indices, so (5.7), (5.8) can be used, and C4^iW_{i-1}^{ζ/s} <= C(κ2^{2Λ_3})^{ζ/s} <= 2^{-Λ_3}, as Λ_3ζ/s >= 2.
For n → ∞, ν_n(O_{-1}) → 0 by (5.3), and W_0 <= C∬_{O_{-1}²}|x-z|^{1-s}dν_ndν_n → 0 by Lemma 4.2(a). So for large n, W_i → 0 and ν_n(O_i) <= C2^iW_{i-1} → 0 for i → ∞, that is, ν_n({x ∈ B(0,n_0): Ψ(x) >= η_2/2}) = 0. But Ψ(y_n) = v_n(y_n) >= η_2 and y_n ∈ supp ν_n, a contradiction.

*Step 5 (end)* is that of [H3, 6.1]: P'_n = {y+ω_nBy : y ∈ P}, the distance from P is <= C_7ω_n with C_7 = C_7(|B|); by Step 4 |x_{⊥'}| = o(ω_n) uniformly for x ∈ supp ν_n, |x| <= R, which gives (5.1) for i <= i_1, and for i > i_1 (b) gives |x_{⊥'}| <= ω_n2^{i(1+α_2)}{2^{-1-α_2}+C2^{-iα_2}}(1+Cω_n), which is <= ½2^{-α_1}ω_n2^{i(1+α_2)} if i_1 is large, since α_1 < α_2. So P'_n works for large n, a contradiction. ∎

## 6. Blocks of scales; proof of Theorem H8

**6.1. Limits on the plane, and the constant A.** Let 𝓜_A be the set of all weak limits ν of sequences ν_j that are T_j-flat (for some fixed (c_0,C_0)) and (δ_*,ω_j)-planar along P, with T_j → ∞, ω_j → 0. By 4.3 supp ν ⊂ P; we regard ν as a measure on ℝ^m. By Lemma 4.2, (4.5) and (c) in 4.3, ν satisfies (4.4), the zero field equation, (4.5), and ν(B(0,2^i)) <= A2^{i(m+α_4)} for all i >= 0. So it has the properties (4.2), (4.3), (5.3) of [H3] with a″ = γ-α_4, which are all that is used in [H3, Section 7]. (κ_R = 2-2e is now the number of [H4, Section 3]; s-1+e < m, as needed in [H3, 7.1].) Hence Lemmas 7.1–7.4 of [H3] hold for 𝓜_A, with constants that depend only on s and A.
*Choice of A.* Let c_m be the constant in (4.5) and η = c_mα_1/64. Let A_1 >= 1, λ_0 ∈ (0,1) be the numbers of [H3, Lemma 7.4] for this η; they depend only on m, γ. Fix
 A = 2ω_mA_1+2^{m+1}(ω_m+1)+2e_m+2^{3s+4}C_*ω_m²A_1², C_* = C_*(s) from (4.4).
For the reader's convenience: [H3, 7.4] says that for δ ∈ (0,1) there is N_0 = N_0(s,δ) with Σ_{i=0}^Nν(B(0,1)∖G_i) <= ηN for ν ∈ 𝓜_A, N >= N_0, where G_i is the set of the y ∈ supp ν∩B(0,1) with
(G1) ν(closure of B(y,2^{l-i})) <= A_12^{l(m+α_4)}ν(B(y,2^{-i})) for 0 <= l <= i; (G2) ν(B(y,2^{-i})) >= λ_02^{-im};
(G3) ν^{y,2^{-i},c} is δ-close to H_P for c = 2^{im}ν(B(y,2^{-i}))/ω_m.

**Lemma 6.1 (one block).** *Let (c_0,C_0) be given, and let δ_1 = δ_1(d,s,c_0,C_0) be the number δ_0 of Lemma 5.1 for (c_0/2,C_0+1). For every δ' ∈ (0,δ_1] there are N ∈ ℕ, ω_0 ∈ (0,1), T_6 >= 1 (depending on d, s, c_0, C_0, δ') such that: if T >= T_6, 0 < ω <= ω_0, and ν ∈ 𝓡 is T-flat for (c_0,C_0) and (δ_1,ω)-planar, then there are x ∈ supp ν, |x| <= 1, and 1 <= i <= N such that the pair (x,2^{-i}) is (δ',ω/2)-planar for ν and θ_ν(x,2^{-i}) >= 2θ_ν(0,1).*
*Proof.* i_2 denotes a large integer that depends only on s; N >= N_0(s,δ'/2) is chosen large, depending on i_2. Suppose the claim is false for this N and all ω_0, T_6. Then there are ω_n → 0, T_n → ∞ and T_n-flat ν_n, (δ_1,ω_n)-planar along the same P, without such x, i; and ν_n → ν ∈ 𝓜_A for a subsequence.
*Choice of y and i* as in [H3, 8.1], with δ = δ'/2 in (G3): there are y ∈ supp ν∩B(0,1/2) and i ∈ [N/2,N] with y ∈ G_i, such that at most α_1i/32 numbers i' < i have y ∉ G_{i'}. Take x_n ∈ supp ν_n, x_n → y.
*Good scales.* Call i' ∈ [i_2,i] good if y ∈ G_{i'}. Let c_{i'} = 2^{i'm}ν(B(y,2^{-i'}))/ω_m >= λ_0/ω_m and ν_{n,i'} = ν_n^{x_n,2^{-i'},c_{i'}}. *For every good i', all planes P^{(n)} → P and all large n:*
(A) ν_{n,i'} is δ'-close to H_{P^{(n)}};
(B) ν_{n,i'} satisfies (c) of 4.3 for every ω' ∈ [8·2^{-α_1i'}ω_n,1);
(C) ν_{n,i'} is T_n-flat for (c_0/2,C_0+1).
(A) follows from (G3) and ν_{n,i'} → ν^{y,2^{-i'},c_{i'}}. (C): sup θ_{ν_{n,i'}} = c_{i'}^{-1}2^{-i'γ}sup θ_{ν_n} <= (ω_m/λ_0)T_n^{C_0}; and if z ∈ supp ν_{n,i'}, |z| <= T_n^{c_0/8}, then x_n+2^{-i'}z ∈ supp ν_n∩B(0,T_n^{c_0/4}), so the N-component of z differs from a fixed vector by at most 2^NT_n^{-c_0} <= T_n^{-c_0/2}. (B): the bounds for the masses and for the tail are proved in [H3, 8.1]. *The energies.* Let I_n be the number I for ν_n and I' = I_n+i'-1. We have E_{ν_{n,i'}}(B(0,2^l)) = c_{i'}^{-2}2^{i'(m+1-γ)}E_{ν_n}(B(x_n,2^{l-i'})) (as 2m-(s-1) = m+1-γ).
 - 0 <= l <= i'. By Lemma 4.2(b) the upper limit for n → ∞ is <= c_{i'}^{-2}2^{i'(m+1-γ)}E_ν(B(y,R)), R = 2^{l-i'+1}. By (G1), θ_ν(y,2^jR) <= 2^sA_1ω_mc_{i'}2^{i'γ}2^{-(l+j)(γ-α_4)} if l+j+1 <= i' (note ν(B(y,2^{-i'})) = ω_mc_{i'}2^{-i'm}), and the same bound holds for the other j, because then θ_ν(y,2^jR) <= CA2^{-(l+j-i')(γ-α_4)} and CA2^{-i'α_4} <= A_1λ_0 for i' >= i_2. So 𝔇_y(R) <= 2^{s+1}A_1ω_mc_{i'}2^{i'γ-l(γ-α_4)}, and by (4.4) the upper limit is <= C_*(2^{s+1}A_1ω_m)²2^{s+1}2^{2i'γ-2l(γ-α_4)}2^{(l-i')(s+1)}2^{i'(m+1-γ)} = C_*2^{3s+3}ω_m²A_1²2^{l(m+1-γ+2α_4)}.
 - i' < l <= I'. E_{ν_n}(B(x_n,2^{l-i'})) <= E_{ν_n}(B(0,2^{l-i'+1})) <= A2^{(l-i'+1)(m+1-γ+2α_4)}, so E_{ν_{n,i'}}(B(0,2^l)) <= (ω_m/λ_0)²2^{m+2}2^{-2i'α_4}A2^{l(m+1-γ+2α_4)} <= A2^{l(m+1-γ+2α_4)} for i' >= i_2.
*Heights.* Let Ω_0 = 8ω_n, and for 0 <= i' < i let Ω_{i'+1} = 2^{-α_1}Ω_{i'} if i' is good, Ω_{i'+1} = 2Ω_{i'} otherwise. For large n and each i' <= i there is a plane P_{i'}^{(n)}, P_{i'}^{(n)} → P, such that ν_n^{x_n,2^{-i'},1} satisfies (b) of 4.3 along P_{i'}^{(n)} with Ω_{i'}. This is the induction in [H3, 8.1]: at a good i' the measure ν_{n,i'} is (δ_0,Ω_{i'})-planar along P_{i'}^{(n)} by (A), (B) (Ω_{i'} >= 8·2^{-α_1i'}ω_n), it is T_n-flat for (c_0/2,C_0+1) by (C), and Ω_{i'} <= 8·2^Nω_n is small for large n; so Lemma 5.1 gives the step.
The number of i' < i that are not good is <= i_2+α_1i/32, so Ω_i <= ω_n2^{3+2i_2+α_1i/16-α_1i} <= ω_n/2, if N is large.
*End.* i is good and ω_n/2 >= 8·2^{-α_1i}ω_n for large N. So ν_{n,i} is (δ',ω_n/2)-planar along P_i^{(n)} for large n, |x_n| <= 1, and liminf_nθ_{ν_n}(x_n,2^{-i}) >= 2^{is}ν(B(y,2^{-i})) >= λ_02^{iγ} by (G2), while θ_{ν_n}(0,1) <= C_m. For large N this contradicts the choice of ν_n. ∎

**6.2. Proof of Theorem H8.** Note that for μ ∈ 𝓡
(6.1) θ_{μ^{x,r,c}}(z,ϱ) = c^{-1}r^γθ_μ(x+rz,rϱ), and c^{-1}r^γθ_μ(x,r) = μ^{x,r,c}(B(0,1)) <= C_m if the pair (x,r) is planar with this c (δ <= δ_*).
So if θ_μ <= 1, then sup θ_{μ^{x,r,c}} <= C_m/θ_μ(x,r).
*The constants.* Let C_1 = C_0+1, c_1 = c_0/2; let δ_1^{(1)} be the number δ_1 of Lemma 6.1 for (c_1,C_1), and N_1, ω_0^{(1)}, T_6^{(1)} those of Lemma 6.1 for (c_1,C_1), δ' = δ_1^{(1)}. Put c_3 = c_0/(3N_1), c_2 = c_3/2. Let δ_1^{(2)}, N_2, ω_0^{(2)}, T_6^{(2)} be the numbers for (c_2,C_1), δ' = δ_1^{(2)}, and N_3, ω_0^{(3)}, T_6^{(3)} those for (c_1,C_1), δ' = min(δ_1^{(1)},δ_1^{(2)}). In the theorem take δ_1 = δ_1^{(1)}, ω_0 = min(ω_0^{(1)},ω_0^{(3)}), and T_0 large.
Suppose that μ, (x_0,r_0), T, L, b are as in the theorem and that (x_0,r_0) is (δ_1,ω_0)-planar.
*First regime.* Let (x,r) be a planar pair of μ with |x-x_0| <= 2r_0, T^{-c_0/2}r_0 <= r <= r_0, θ_μ(x,r) >= θ_μ(x_0,r_0). Then μ^{x,r,c} is T-flat for (c_1,C_1): the bound of θ follows from (6.1) and C_mT^{C_0} <= T^{C_1}; and if z ∈ supp μ^{x,r,c}, |z| <= T^{c_0/8}, then |x+rz-x_0| <= T^{c_0/4}r_0, so the N-component of z differs from a fixed vector by at most T^{-c_0}r_0/r <= T^{-c_0/2}. So we can apply Lemma 6.1 repeatedly and get pairs (x_l,r_l), l = 1, …, l_1 := ⌊c_0log_2T/(2N_1)⌋, with x_l ∈ supp μ, |x_l-x_{l-1}| <= r_{l-1}, 2^{-N_1}r_{l-1} <= r_l <= ½r_{l-1}, (δ_1,2^{-l}ω_0)-planar, θ_μ(x_l,r_l) >= 2^lθ_μ(x_0,r_0). (r_l >= 2^{-N_1l}r_0 >= T^{-c_0/2}r_0 and |x_l-x_0| <= 2r_0.) As 2^{-l_1} <= 2T^{-c_0/(2N_1)} <= T^{-c_3}, the last pair is (δ_1,T^{-c_3})-planar. One more application of Lemma 6.1, with δ' = min(δ_1^{(1)},δ_1^{(2)}), gives a (δ_1^{(2)},T^{-c_3})-planar pair (x',r') with θ_μ(x',r') >= θ_μ(x_0,r_0).
*Second regime.* Let (x,r) be a (δ_1^{(2)},ω)-planar pair, along P, with ω <= T^{-c_3} and θ_μ(x,r) >= θ_μ(x_0,r_0). Then μ^{x,r,c} is T-flat for (c_2,C_1): take any k-dimensional subspace containing P, and b = 0; by (b) in 4.3, for z in the support with |z| <= T^{c_2/4}, |z_⊥| <= ω(2T^{c_2/4})^{1+α_2} <= 4T^{-2c_2+c_2/2} <= T^{-c_2}. So Lemma 6.1 for (c_2,C_1), δ' = δ_1^{(2)}, can be applied to (x',r') and then again and again: ω is halved in each step, and θ_μ is at least doubled. We get pairs with θ_μ(x_l,r_l) >= 2^lθ_μ(x',r') for all l, in contradiction to θ_μ <= 1. ∎

## 7. Growth on flat scales for non-integer s

**Proposition 7.1.** *Let s > 3 be not an integer and k = ⌈s⌉. For n = k and the basic example q' = q, 𝔣(r) = C_0ar, the conclusion of [H4, Proposition 5.1] holds for every b ∈ (0,1).* That is: let μ ≠ 0 be a nice reflectionless measure, θ_μ <= 1, 0 ∈ supp μ, 𝐅 as in [H4, 5.1], ε, ε_4 > 0, b ∈ (0,1), and let 1 <= h_* <= t_* <= T^{1-ε} be such that all scales in [h_*,t_*] are ε-flat over a subspace L of dimension <= k. Then 𝐅(h_*) <= T^{ε_4}𝐅(t_*)(t_*/h_*)^b for all large T.

*Proof.* Suppose not. We use the proof of [H4, 5.1], (a)–(d), with its notation: T = T_j → ∞, r_j ∈ [h_*,t_*], J_j = t_*/r_j → ∞, 𝐅_j = 𝐅(r_j), μ_j(B) = μ(r_jB)/(r_j^s𝐅_j) ∈ 𝓡, μ_j → ν weakly, ν ≠ 0, ν ∈ 𝓛_k with Q = 0, supp ν ⊂ L ≅ ℝ^k. We write a' for b. By [H4, (5.3), 3.1], with a constant C_1 = C_1(d,s,a'),
(L1) ν(B(p,r)) <= C_1ρ^{-a'}(ρ/r)^{1-β}r^s (|p| <= ρ, 0 < r <= ρ, ρ >= 1); (L2⁻) h(χ_ρν) <= C_1ρ^{s+κ_R-3a'} (ρ >= 1); (L3) ½∬K(x-y)·(X(x)-X(y))dνdν = 0 for X ∈ Lip_0(ℝ^k;ℝ^k).
The measures ν^ρ(F) = ρ^{a'-s}ν(ρF), ρ >= 1, are of the same kind with the same constants (replace r_j by ρr_j). We show that ν = 0.
*Tails of μ_j.* For n_0 <= J_j, by [H4, (5.3)], and because ∫_{|w|>=t_*}|w|^{-s-1}dμ(w) <= C{t_*^{-1}𝔇_T(0,t_*)+a} <= Ct_*^{-1}𝐅(t_*),
(7.1) ∫_{|y|>=n_0}|y|^{-s-1}dμ_j(y) <= Cn_0^{-1-a'}+C(r_j/t_*)𝐅(t_*)/𝐅_j <= Cn_0^{-1-a'}+CJ_j^{-1}.
*Flatness of μ_j.* sup θ_{μ_j} <= 1/𝐅_j <= T_j^{s+2}, and by the ε-flatness of the scale r_j, |x_N-b_0/r_j| <= T_j^{-ε} for x ∈ supp μ_j, |x| <= T_j^{ε/4}. So μ_j is T_j-flat for (ε,s+2).

**Lemma 7.2.** *For every A_0 >= 1 there are δ_3, r_3 ∈ (0,1) (depending on d, s, ε, a', A_0) such that for x ∈ supp ν, |x| <= 2, 0 < r <= r_3 and c >= r^{1/2} the following two statements are not both true: (i) ν^{x,r,c} is δ_3-close to H_{L'} for an m-dimensional subspace L' of ℝ^k; (ii) ν(B(x,t)) <= A_0cr^m(t/r)^{m+α_4/2} for r <= t <= 2.*
*Proof.* Let c_0 = ε/2, C_0 = s+4; let δ_1, ω_0, T_0 be the numbers of Theorem H8, and δ_2, I_0, T_4 those of Corollary 4.4 for these δ_1, ω_0 and A_0' := 2^{2s+10}C_*A_0² in place of A_0; δ_3 = δ_2/2. Suppose that (i), (ii) hold. Take x_j ∈ supp μ_j, x_j → x, and put ν'_j = μ_j^{x_j,r,c}, I' = ⌊½log_2(1/r)⌋. We check the hypotheses of 4.4 for ν'_j and large j, if r_3 is small. It is δ_2-close to H_{L'}.
*Masses:* limsup_jν'_j(B(0,2^i)) <= c^{-1}r^{-m}ν(B(x,2^{i+1}r)) <= A_02^{(i+1)(m+α_4/2)} for 0 <= i <= I'.
*Energies:* by Lemma 4.2(b) limsup_jE_{ν'_j}(B(0,2^i)) <= c^{-2}r^{-(m+1-γ)}E_ν(B(x,R)), R = 2^{i+1}r <= 2r^{1/2}. By (ii), θ_ν(x,2^lR) <= A_0cr^{-α_4/2}(2^lR)^{-γ+α_4/2} if 2^lR <= 2; for 2^lR > 2, θ_ν(x,2^lR) <= CC_1. So 𝔇_x(R) <= 2A_0cr^{-α_4/2}R^{-γ+α_4/2}+CC_1R, and the last term is <= A_0cr^{-α_4/2}R^{-γ+α_4/2} for small r, because R^{1+γ-α_4/2} <= 4r^{(1+γ-α_4/2)/2} and (1+γ-α_4/2)/2 > 1/2-α_4/2, c >= r^{1/2}. By (4.4), E_ν(B(x,R)) <= 9C_*A_0²c²r^{-α_4}R^{s+1-2γ+α_4}, and s+1-2γ = m+1-γ; so the upper limit is <= 9C_*A_0²2^{(i+1)(m+1-γ+α_4)}.
*Tail:* ∫_{|y|>=2^{I'}}|y|^{-s-1}dν'_j = c^{-1}r^{1+γ}∫_{|w-x_j|>=2^{I'}r}|w-x_j|^{-s-1}dμ_j(w). By (ii) the points with |w-x_j| <= 1 contribute in the limit <= CA_02^{-I'(1+γ-α_4/2)}, by (7.1) the others contribute <= CC_1c^{-1}r^{1+γ} <= CC_1r^{1/2}. For r <= r_3 the sum is < δ_2, and I' >= I_0.
*Flatness:* sup θ_{ν'_j} = c^{-1}r^γsup θ_{μ_j} <= T_j^{s+3} for large j, and the N-components of the points of supp ν'_j∩B(0,T_j^{ε/8}) differ from a fixed vector by at most T_j^{-ε}/r <= T_j^{-ε/2}. So ν'_j is T_j-flat for (c_0,C_0).
By 4.4, ν'_j is (δ_1,ω_0)-planar for large j; that is, the pair (r_jx_j,r_jr) is (δ_1,ω_0)-planar for μ. We apply Theorem H8 to μ at this pair: θ_μ(r_jx_j,r_jr) = 𝐅_jθ_{μ_j}(x_j,r) >= T_j^{-s-2}c_mcr^{-γ} >= T_j^{-C_0} by (4.5), and the required flatness holds as above. So such a pair does not exist for T_j >= T_0, a contradiction. ∎

**Lemma 7.3 (bootstrap).** *For every κ with -κ_R < κ < 2(k-s) there is C with h_κ(χ_ρν) <= Cρ^{s-κ-3a'} for all ρ >= 1.*
*Proof.* This is [H3, Lemma 9.2]. Its proof uses (L1), (L2⁻), (L3), the scaling ν ↦ ν^ρ, the forms in ℝ^{k+1} (where (C) holds), and [H3, Lemma 9.1], which excludes the pairs that look like m-planes. Lemma 7.2 replaces [H3, Lemma 9.1]; it is used there with δ_3 = δ_3(A_0') for a number A_0' that depends only on s (and on κ_e), and the choice r_4 <= r_3 is made at the end; so the order of the choices is not changed. ∎

*End of the proof of 7.1.* If ν ≠ 0, then (L1), (L3) and Lemma 7.3 (for κ close to 2(k-s)) are the hypotheses of [G, Proposition 7.1], which gives ν = 0. This is a contradiction. ∎

## 8. Proof of Theorem H9

Let s > 5 be not an integer, k = ⌈s⌉, g < s/2+3/(2(s-2)), and suppose that μ(B(0,T)) <= C_*T^g for a sequence T → ∞; θ_μ <= 1, 0 ∈ supp μ. As g < s/2+1/2, [H4, Lemma 6.2] gives a > 0 and t < T^{1-ε_0}, ε_0 = 1/(s+4), for large T. σ denotes small positive numbers as in [H4, Section 7]. By [R4, Theorem B] (there k = ⌊s⌋+1 = ⌈s⌉) there are a subspace L_0 of dimension <= k, N_0 = L_0^⊥ and b_0 ∈ N_0 with |x_{N_0}-b_0| <= CT^{ε_1-1}r² for x ∈ supp μ, |x| <= r, T^{ε_1}t <= r <= T^{1-ε_1}. As in [H4, 7.1], all scales r ∈ [h_1,T^{1-3ε_1}], h_1 = max(1,T^{7ε_1-1}t²), are ε_1-flat over L_0. We use the basic example; 𝔇^e(t) <= C(Mt^{-s}+at) <= Cat. By [H4, Lemma 5.2] with t_* = t
 𝐅(t) <= T^σat, |Q_{R'}| <= T^σat+C(log T)sup_{R'<=r<=t}θ(0,4r) (1 <= R' <= t).
By Proposition 7.1 with small b, 𝐅(r) <= T^σat for all r ∈ [h_1,t]. So with R = max(1,h_1/4), 𝐅(4R)+|Q_R| <= T^σat, and [H4, Lemma 6.1] gives
(8.1) at h_1^{(s-3)/2} >= cT^{-σ}.
If h_1 = 1, then t² <= T, but at >= cT^{-σ} and a <= C/T give t >= cT^{1-σ}, a contradiction. So h_1 = T^{7ε_1-1}t². Write a = T^{-1-x}, t = T^τ, x >= -σ. (8.1) reads -1-x+τ+((s-3)/2)(2τ-1) >= -σ, that is (s-2)τ >= (s-1)/2+x-σ. Hence
 log M/log T = (s+1)τ-1-x >= (s+1)(s-1)/(2(s-2))-1+3x/(s-2)-σ >= (s²-2s+3)/(2(s-2))-σ = s/2+3/(2(s-2))-σ.
For small σ this contradicts M <= C_*T^g. ∎

## 9. Remarks

1. *What is new compared with [H3].* In [H3] the condition (C) gave the bound (3.3) for the density at EVERY point of the support. In high dimension there may be rare points of very high density. Theorem W replaces this bound: for every weight φ² with finite J-energy the energy ∫φ²U_rdν is controlled by its value at the unit scale, without loss of powers of T. The consequence that is used in 4.3 and in Step 4 of 5.1: a set of small mass has a small potential on the average, so it cannot resist the field of the plane.
2. *Two regimes.* Theorem W needs that the measure is flat over a k-plane up to a power of T. Above the thickness of the cluster this is given by the k-plane L of the thinness theorem. Below the thickness the m-plane P itself takes this role, because by then the heights over P have become smaller than a power of T.
3. *All s.* With [H2], [H3], [H4], Theorem H9 gives a positive answer to Question 10.4 for all s in (3,d-1). The bound s/2+3/(2(s-2)) is equal to (2s-1)/3 (the bound of [H3]) for s = 5.
4. For s ∈ (3,5) Theorem H8 is not stronger than [H3, Theorem H4], which has no thinness hypothesis but needs (C).

## 10. Steps an auditor should attack

1. Section 3: (T4) and (3.6), (3.7) (φ is almost constant at the scale of concentration); the test field X̃Θ(φ̃_j) and the two terms in 3.4; pairs at distances up to 1/r_j.
2. Lemma 4.3: the constants C_y do not depend on i; the masses between B_{l-1} and B_l; the exponents in (5).
3. Lemma 5.1, Step 4: the identity (5.5); (ii) (low points at small distance are harmless, with the loss 2^{l(s-1)/2} for the shells); (iii) that τ_0 and n_1 do not depend on i; (iv) the J-energy of φ_i.
4. Section 6: the bounds of the energies at good scales; the order of the constants (A_1, λ_0, A, δ_1, N, ω_0) and in 6.2 (N_1, c_3, c_2, δ_1^{(2)}, N_3).
5. Lemma 7.2: the choice I' = ⌊½log_2(1/r)⌋ and the bound of the energy; the application of Theorem H8 to μ at the pair (r_jx_j,r_jr).
