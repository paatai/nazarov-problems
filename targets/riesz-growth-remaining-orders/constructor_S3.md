Curated by Paata Ivanisvili

# N055, s = 3, codimension one: a stationary measure on ℝ⁴ whose density decays like r^{-3/4} is zero (constructor S3)

Started 30 December 2026, 2:14 AM PT. **Status: complete proof (version 2, 04:45 PT). Checked line by line by constructors H and R (CHECK_H_of_S3.md, CHECK_R_of_S3.md: no gap); their two one-line corrections of the proof of (H3) in 8.3 are included. No independent audit yet.**

## 1. Claims

N = 4, s = 3, **m = 1/4 throughout.** K(x) = x|x|^{-4}; B(p,r) open balls; E = supp ν; θ(y,r) = r^{-3}ν(B(y,r)); ω = 2π² = |S³|; ⨍ = mean value. χ ∈ C_c^1(B(0,2)), 0 ≤ χ ≤ 1, χ = 1 on B(0,1), χ_R = χ(·/R). F_r[ν](y) = r^{-3}∫Φ(|y-z|/r)dν(z), U_r[ν] = -r∂_rF_r[ν], Φ ∈ C_c^∞((½,4)), 0 ≤ Φ ≤ 1, Φ = 1 on [1,2] (the radial square function of [G2, Section 10]). Lip_0 = Lipschitz with compact support. C, c: constants that may change.

**Theorem S3.** Let ν be a measure (≥ 0, Radon) on ℝ⁴ such that
(i) *(stationary)* ∬K(x-z)·(X(x)-X(z))dν(x)dν(z) = 0 for all X ∈ Lip_0(ℝ⁴;ℝ⁴);
(ii) *(growth)* there are C_0 and A < 1 with ν(B(p,r)) ≤ C_0ρ^{2+m}(r/ρ)^{3-A} for |p| ≤ ρ, 0 < r ≤ ρ, ρ ≥ 1;
(iii) *(small scales, qualitative)* ∬_0^1|U_r[χ_Rν]|²(dr/r)χ_Rdν < ∞ for every R ≥ 1.
Then ν = 0.

This is the "lemma wanted" for the degenerate regime of s = 3 with a' = 3/4 (ν(B(0,ρ)) ≤ Cρ^{3-a'}). By H's count (NOTE_H_to_S3.md) every a' < 7/9 is enough: 9A_1+5A_0 = 9·(3/4)+5 = 11.75 < 12.

It is deduced in Section 8, by point picking, from

**Theorem A (all centres).** Let ν satisfy (i) and
(H1) ν(B(p,r)) ≤ C_1r^{9/4} for r ≥ 1 and ν(B(p,r)) ≤ C_1r^{3-A} for r ≤ 1, for all p ∈ ℝ⁴, with some A < 1;
(H3) ∫_{B(0,R)}θ(y,r)²dν(y) = o(log(1/r)) as r → 0, for every R.
Then ν = 0.

**Lemma 1.1.** (iii) implies (H3).
*Proof.* Let F_r, U_r be those of ν_1 = χ_{2R}ν, and G_δ(y)² = ∫_0^δ|U_τ(y)|²dτ/τ. For y ∈ B(0,R), r ≤ 1/2: θ(y,r) ≤ Σ_{l≥1}2^{-3l}F_{2^{-l}r}(y), as Φ = 1 on [1,2]; and F_{r'}(y) = F_δ(y)+∫_{r'}^δU_τ(y)dτ/τ ≤ C(δ,R)+(log(δ/r'))^{1/2}G_δ(y) for r' ≤ δ. So for r ≤ δ ≤ 1/2, ∫_{B(0,R)}θ(y,r)²dν ≤ C(δ,R)+C(1+log(1/r))∫G_δ²χ_{2R}dν, and the last integral tends to 0 as δ → 0 by (iii). ∎

**Idea of the proof of Theorem A.** Let v = ½|·|^{-2}∗ν (renormalized), P_y(r) = v(y)-⨍_{∂B(y,r)}v, p_y(r) = P_y(r)/r.
(1) *One-centre identity.* ∫|x-y|^{-4}(v(x)-v(y))dν(x) is a sum of squares; its radial part is 4∫_0^∞r p_y'(r)²dr.
(2) *Extremal point.* Choose y ∈ E and a scale R so that P_y(R)R^{-m} is almost maximal. If R = 1 is this scale, then v(x)-v(y) = P_x(K)-P_y(K)+(terms coming from masses at distance > K from x or y) ≤ K^m-P_y(K)+…, for every K ≥ 1. The linear part of the far terms drops out, because the field of ν vanishes at y.
(3) So the radial distribution of ν about y satisfies an explicit inequality. It is contradictory (Section 2); this is a computation with functions of one variable.
(4) An exact maximum need not exist and the field vanishes only in a weak sense. So everything is averaged over the almost maximal points y (Section 6); the part |x-y| ≤ 1 of the double integral of w(y)(P_x(1)-P_y(1))|x-y|^{-4}, w an increasing function of P_y(1), is ≤ 0 by antisymmetry.

**References.** [G2] riesz-growth-all-radii/constructor_G2.md; [H4] riesz-growth-large-s/constructor_H4.md (only Proposition 3.1, only in Section 8). The sections 2–7 are self-contained.

## 2. The radial lemma

**2.1. Kernels.** For 0 ≤ t < 1 let φ(t) = ½t⁴(3-2t)(1-t)^{-2} = ½Σ_{l≥2}(l+1)t^{l+2} and k = dφ/d(t²), that is k(t) = φ'(t)/(2t) = t²(3-2t)(1-t)^{-2}+½t³(2-t)(1-t)^{-3}. For 0 < a ≤ 1 ≤ b put t = a/b, t_0 = a/(1+a) and
 S(a,b) = a^{-6}φ(t) if b ≥ 1+a, S(a,b) = a^{-6}[φ(t_0)+k(t_0)(t²-t_0²)] if 1 ≤ b ≤ 1+a.
For 1 ≤ a ≤ b let S_o(a,b) = S_o(b,a) = a^{-6}S(1,b/a).

**Lemma 2.1.** (a) For fixed a, S(a,b) is a convex, increasing C¹ function of b^{-2} ∈ (0,1], and S(a,b) → 0 as b → ∞.
(b) If x, z ∈ ℝ⁴, |x| = a ∈ (0,1], |z| = b > 1, then |x|^{-4}{½min(1,|x-z|^{-2})-½|z|^{-2}-x·z|z|^{-4}} ≤ S(a,b).
(c) With u = 1+a: a²S(a,b) = ½{b^{-2}(u+2+3/u)-u^{-1}-u^{-2}-u^{-3}} for 1 ≤ b ≤ u. For fixed b ≥ 1, a²S(a,b) is non-decreasing in a ∈ (0,1]. a²S(a,1) ≤ S(1,1) = 37/16; ∂_bS(1,b)|_{b=1} = -11/2; 0 ≤ S(a,b) ≤ 37a^{-2}b^{-4}.
*Proof.* (a) As functions of σ = t², φ = ½Σ_{l≥2}(l+1)σ^{(l+2)/2} is convex and increasing; S is this function, continued by its tangent. For fixed a, σ = a²b^{-2}.
(b) Let q = |x-z|² ∈ [(b-a)²,(b+a)²]. As 2x·z = a²+b²-q, the bracket is f(q) = ½min(1,1/q)-b^{-2}-½a²b^{-4}+½qb^{-4}. f increases for q ≤ 1 and is convex for q ≥ 1. So f(q) is at most the larger one of f((b+a)²) and f(max(1,(b-a)²)). One computes a²f((b+a)²) = φ_-(t) := ½t⁴(3+2t)(1+t)^{-2} ≤ φ(t), and, for b ≥ 1+a, a²f((b-a)²) = φ(t). This is (b) for b ≥ 1+a. Let 1 < b ≤ 1+a, σ = t² ∈ [t_0²,a²], and let ℓ(σ) = φ(t_0)+k(t_0)(σ-t_0²), so S = a^{-6}ℓ. We have a²f(1) = ½a²-σ+½σ²(1-a²)/a², a convex function of σ; at σ = t_0² (b = 1+a) it equals φ(t_0) = ℓ, at σ = a² it is -½a⁴ < 0 < ℓ. So a²f(1) ≤ ℓ on the interval. Also φ_- is a convex function of σ: φ_-(t) = ½Σ_{l≥0}(l+3)(-1)^lσ^{(l+4)/2}, so d²φ_-/dσ² = ⅛Σ_{l≥0}(l+2)(l+3)(l+4)(-t)^l = ¾(1-(1+t)^{-4})/t > 0. At σ = t_0², φ_- ≤ φ(t_0) = ℓ. At σ = a², φ_-(a) = ½a⁴(1+a)^{-3}(3+5a+2a²), and by (c) ℓ(a²) = a⁶S(a,1) = ½a⁴(1+a)^{-3}(3+13a+14a²+6a³+a⁴), which is larger. So φ_- ≤ ℓ on the interval.
(c) 1-t_0 = 1/u, so φ(t_0) = ½a⁴(3+a)u^{-3} and k(t_0) = ½a²(6+4a+a²)u^{-1} = ½a²(u+2+3/u). With t² = a²b^{-2}, t_0² = a²u^{-2}: a²S(a,b) = ½(u+2)u^{-3}+½(u+2+3/u)(b^{-2}-u^{-2}), which is the formula. (For b = 1 it is ½(1+a)^{-3}(3+13a+14a²+6a³+a⁴).) *Monotonicity.* For a ≤ b-1, a²S = ½b^{-4}(3-2t)(1-t)^{-2} increases with t. For a ≥ b-1 the derivative with respect to u is ½{b^{-2}(1-3u^{-2})+u^{-2}+2u^{-3}+3u^{-4}}; this is positive if 3u^{-2} ≤ 1, and otherwise it is ≥ ½{1-2u^{-2}+2u^{-3}+3u^{-4}} = ½{(1-u^{-2})²+2u^{-3}+2u^{-4}} > 0. So a²S(a,b) ≤ S(1,b) ≤ S(1,1) = ½(11/2-½-¼-⅛) = 37/16 for all b ≥ 1. S(1,b) = φ(½)+k(½)(b^{-2}-¼) for b ≤ 2, k(½) = 11/4, so the derivative at 1 is -11/2. Finally S(1,b) ≤ 37/16 ≤ 37b^{-4} for b ≤ 2 and S(1,b) = ½b^{-4}(3-2/b)(1-1/b)^{-2} ≤ 4b^{-4} for b ≥ 2. ∎

**2.2. Radial data.** Let N^{in} be a finite measure on (0,1] and N^{out} a measure on [1,∞), finite on bounded sets. Put n = N^{in}((0,1]), N(r) = N^{in}((0,r]) for r < 1, N(r) = n+N^{out}([1,r]) for r ≥ 1, P(r) = ∫_0^rρ^{-3}N(ρ)dρ, p(r) = P(r)/r.

**Lemma 2.2 (radial lemma).** There are no such data with P(1) = 1, P(r) ≤ r^m for all r ≥ 1, and
(2.1) 4∫_0^∞r p'(r)²dr ≤ ∫_{[1,∞)}a^{-4}(a^m-P(a))dN^{out}(a)+∬S(a,b)dN^{in}(a)dN^{out}(b)+½∬S_o dN^{out}dN^{out}+½N^{out}({1})².

*Proof.* Suppose that such data exist.

*Step 0 (notation).* For r ≥ 1 let N_0(r) = mr^{2+m} (so N_0'(r) = m(m+2)r^{m+1}), D(r) = r^m-P(r) ≥ 0, Y(r) = N_0(r)-N(r) = r³D'(r) (right derivative). D(1) = 0 and D ≥ 0 give D'(1) = m-N(1) ≥ 0. So with n_1 := m-n we have 0 < n ≤ m and 0 ≤ N^{out}({1}) ≤ n_1. Put Y(1^-) := n_1; then dN^{out} = dN_0-dY on [1,∞), and for locally Lipschitz functions g with g = o(r^{-2-m}) at ∞
(2.2) ∫_{[1,∞)}g dN^{out} = ∫_1^∞gN_0'dr+g(1)n_1+∫_1^∞g'Y dr.
(3/8)r^{-2}N(r) ≤ ∫_r^{2r}ρ^{-3}N dρ ≤ (2r)^m, so N, |Y| ≤ Cr^{2+m}, |D'| ≤ Cr^{m-1}, D ≤ r^m, and the integrals I_1 = ∫_1^∞r^{m-3}D dr, I_2 = ∫_1^∞r^{-1}D'²dr, I_3 = ∫_1^∞r^{-3}D²dr are finite. In all partial integrations below the boundary terms at ∞ vanish.

*Step 1.* p = r^{m-1}-D/r for r ≥ 1, D(1) = 0. Expanding the square and integrating by parts,
(2.3) 4∫_1^∞rp'²dr = 2(1-m)+8(1-m)²I_1+4I_2-4I_3.
(4∫r(1-m)²r^{2m-4} = 2(1-m); the mixed term is 8(1-m)∫r^{m-1}(D/r)'dr = 8(1-m)²I_1; 4∫r(D'/r-D/r²)²dr = 4I_2-4∫r^{-2}(D²)'dr+4I_3 = 4I_2-4I_3.)

*Step 2.* (2.2) with g = a^{-4}D: ∫g'Y = ∫(a^{-4}D'-4a^{-5}D)a³D'da = I_2-2∫a^{-2}(D²)'da = I_2-4I_3, so
(2.4) ∫_{[1,∞)}a^{-4}D dN^{out} = m(m+2)I_1+I_2-4I_3.

*Step 3 (inner–outer).* Let g ≥ 0 be C¹ on [1,∞), convex as a function of b^{-2}, g = O(b^{-4}), g' = O(b^{-5}). Then b³g'(b) = -2dg/d(b^{-2}) is non-decreasing in b. So ∫_1^∞g'Y db = ∫b³g'D'db = -∫D d(b³g') ≤ 0, and by (2.2)
(2.5) ∫g dN^{out} ≤ ∫_1^∞gN_0'db+g(1)n_1.
For g = S(a,·) this gives ∬S dN^{in}dN^{out} ≤ ∫a^{-2}{ζ(a)+a²S(a,1)n_1}dN^{in}(a), ζ(a) = a²∫_1^∞S(a,b)N_0'(b)db. By 2.1(c), a²S(a,1) ≤ 37/16, and ζ is non-decreasing on (0,1]. With u = 1+a (b ≥ u: φ-series; b ≤ u: 2.1(c)) and N_0' = (9/16)b^{5/4}
(2.6) ζ(a) = (9/32){Σ_{l≥2}(l+1)a^{l-2}u^{1/4-l}/(l-1/4)+4(u+2+3/u)(u^{1/4}-1)-(4/9)(u^{-1}+u^{-2}+u^{-3})(u^{9/4}-1)}.

| a | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| ζ(a) | 0.5262 | 0.5745 | 0.6255 | 0.6782 | 0.7323 | 0.7874 | 0.8435 | 0.9006 | 0.9586 | 1.0175 |
| 0.6+0.9(a-0.1)² | 0.6 | 0.609 | 0.636 | 0.681 | 0.744 | 0.825 | 0.924 | 1.041 | 1.176 | 1.329 |

(values rounded up). As ζ is non-decreasing, ζ(a) ≤ 0.6+0.9a² on (0,1]; and W := ζ(1) satisfies 1 < W < 1.02. Since 1 = P(1) = ½∫(a^{-2}-1)dN^{in}, ∫a^{-2}dN^{in} = 2+n. Hence
(2.7) ∬S dN^{in}dN^{out} ≤ 0.6(2+n)+0.9n+(37/16)n_1(2+n).

*Step 4 (outer–outer).* For a ≥ 1 let J(a) = ∫_{(a,∞)}S_o(a,b)dN^{out}(b)+½S_o(a,a)N^{out}({a}). Then ½∬S_odN^{out}dN^{out} = ∫J dN^{out}. The function g = S_o(a,·) on [a,∞) is convex in b^{-2}, g(a) = (37/16)a^{-6}, g'(a) = -(11/2)a^{-7}, and by homogeneity ∫_a^∞gN_0'db = Wa^{m-4}. As in Step 3, on (a,∞): -∫_{(a,∞)}g dY = g(a)Y(a)+∫_a^∞g'Y db ≤ g(a)Y(a)-g'(a)a³D(a). Since N^{out}({a}) = Y(a^-)-Y(a), with Ȳ(a) = ½(Y(a)+Y(a^-))
(2.8) J(a) ≤ Wa^{m-4}+(37/16)a^{-6}Ȳ(a)+(11/2)a^{-4}D(a).
Integrate this with respect to N^{out}. By (2.2), ∫a^{m-4}dN^{out} = m(m+2)/(2-2m)+n_1-(4-m)∫a^{m-2}D'da = 5/8-n-(4-m)(2-m)I_1 (m = 1/4). As ȲdY = ½d(Y²),
 ∫a^{-6}ȲdN^{out} = m(m+2)∫a^{m-2}D'da-½∫_{[1,∞)}a^{-6}d(Y²) = m(m+2)(2-m)I_1+½n_1²-3I_2.
With (2.4),
(2.9) ½∬S_odN^{out}dN^{out} ≤ W(5/8-n)+(37/32)n_1²+{-(4-m)(2-m)W+(37/16)m(m+2)(2-m)+(11/2)m(m+2)}I_1+(11/2-111/16)I_2-22I_3.

*Step 5 (sum).* Let E_{in} = 4∫_0^1rp'²dr. Insert (2.3), (2.4), (2.7), (2.9) and N^{out}({1}) ≤ n_1 into (2.1):
 E_{in}+3/2+c_1I_1+c_2I_2+22I_3 ≤ A(n) := 1.2+1.5n+(37/16)n_1(2+n)+1.02(5/8-n)+(53/32)n_1², n_1 = 1/4-n,
c_1 = 8(1-m)²-m(m+2)+(4-m)(2-m)W-(37/16)m(m+2)(2-m)-(11/2)m(m+2) > 5 (use W > 1), c_2 = 71/16. So
(2.10) E_{in}+3/2 ≤ A(n), 0 < n ≤ 1/4.

*Step 6 (inner energy).* Let n ≤ n_0 ≤ 1/4. As N ≤ n_0 on (0,1), P(r) ≥ 1-½n_0(r^{-2}-1), that is p ≥ q(r) := (1+n_0/2)r^{-1}-(n_0/2)r^{-3} on (0,1], p(1) = q(1) = 1. Let r_0² = 3n_0/(2+n_0) ≤ 1/3; q'(r_0) = 0, q(r_0) = n_0r_0^{-3} > 1. By the Cauchy–Schwarz inequality
 E_{in} ≥ 4∫_{r_0}^1rp'²dr ≥ 4(n_0r_0^{-3}-1)²/log(1/r_0) = 1.006…, 1.641…, 2.984… for n_0 = 0.2, 0.15, 0.1.
For n_0 = 1/4 more is true. In the variable τ = log r let q = (9/8)e^{-τ}-(1/8)e^{-3τ}, τ_0 = log r_0 = -½log 3; q_ττ = (9/8)(e^{-τ}-e^{-3τ}) ≤ 0 for τ ≤ 0. So
 ∫_{τ_0}^0p_τ²dτ ≥ ∫(2p_τq_τ-q_τ²)dτ = 2q_τ(0)-2∫pq_ττdτ-∫q_τ²dτ ≥ 2q_τ(0)-2∫qq_ττdτ-∫q_τ²dτ = ∫_{τ_0}^0q_τ²dτ = 3/16
(q_τ(τ_0) = 0; q_τ = -(9/8)e^{-τ}+(3/8)e^{-3τ}, ∫q_τ² = (81/128)(e^{-2τ_0}-1)-(27/128)(e^{-4τ_0}-1)+(3/128)(e^{-6τ_0}-1) = (162-216+78)/128). So E_{in} ≥ 3/4 for all n ≤ 1/4.

*Step 7 (end).* A'(n) = 1.5+(37/16)(-7/4-2n)-1.02-(53/16)n_1 < 0, so A decreases. A(0.2) < 2.193, A(0.15) < 2.424, A(0.1) < 2.652, A(0) < 3.098. With Step 6:
 0.2 ≤ n ≤ 0.25: E_{in}+3/2 ≥ 2.25 > A(0.2) ≥ A(n); 0.15 ≤ n ≤ 0.2: ≥ 2.506 > A(0.15); 0.1 ≤ n ≤ 0.15: ≥ 3.14 > A(0.1); 0 < n ≤ 0.1: ≥ 4.48 > A(0).
This contradicts (2.10). ∎

## 3. The potential, the field and the stress tensor

In Sections 3–5 ν ≠ 0 satisfies (i), (H3) and (ii). (In (ii) and in (H1) A may be increased, so we may assume 3/4 ≤ A < 1; then (H1) implies (ii), because ρ^{2+m}(r/ρ)^{3-A} = ρ^{A-3/4}r^{3-A} is ≥ r^{3-A}, and ≥ r^{9/4} if r ≥ 1.) C_R denotes constants that may depend on ν and R, C_ν constants that may depend on ν. No uniformity is needed in these sections.

**3.1. Potential.** G(x) = ½|x|^{-2}, K = -∇G, -ΔG = ωδ_0. By (ii), for |p| ≤ R, R ≥ 1,
(3.1) ∫_{|z-p|<r}|z-p|^{-2}dν ≤ C_Rr^{1-A} (r ≤ 1); ∫_{|z-p|<ρ}|z-p|^{-2}dν ≤ C_νρ^{1/4} and ∫_{|z|>2ρ}|z|^{-3}dν ≤ C_νρ^{-3/4} (ρ ≥ R).
So v(x) = ∫[G(x-z)-½min(1,|z|^{-2})]dν(z) converges absolutely, and
(3.2) |v(x)-v(y)| ≤ C_R|x-y|^{1-A} for x, y ∈ B(0,R), |x-y| ≤ 1; |v(x)| ≤ C_ν(1+|x|)^{1/4}
(for |z-x| ≥ 2|x-y| the difference of the kernels is ≤ C|x-y||x-z|^{-3}). v is continuous and superharmonic, -Δv = ων, and V := -∇v = ∫K(·-z)dν(z) ∈ L¹_loc. Let τ_r(w) = ½max(|w|,r)^{-2}; this is the mean of G(·-z) over ∂B(y,r) for w = y-z. Hence with P_y(r) := v(y)-⨍_{∂B(y,r)}v dσ and v̄_r(y) := ⨍_{∂B(y,r)}v dσ
(3.3) P_y(r) = ½∫(|y-z|^{-2}-r^{-2})_+dν(z) = ∫_0^rρ^{-3}ν(B(y,ρ))dρ, v̄_r(x)-v̄_r(y) = ∫[τ_r(x-z)-τ_r(y-z)]dν(z).

**3.2. Regularization.** For 0 < r ≤ 1 let K_r(x) = x(|x|²+r²)^{-2}. Then K_r = K∗φ_r with the probability density φ_r = ω^{-1}div K_r = (4r²/ω)(|x|²+r²)^{-3}. V_r = K_r∗ν = V∗φ_r, ν_r = φ_r∗ν. Put
 ϑ_r(x) = r^{-3}∫(1+|x-z|/r)^{-4}dν(z), e_r(x) = r^{-1}∫_{|x-z|<8r}|x-z|^{-2}dν(z).
Then ϑ_r(x') ≤ 16ϑ_r(x) if |x-x'| ≤ r, and by the elementary bounds for K_r and (3.1), with absolute constants C,
(3.4) ϑ_r ≤ CΣ_{j≥0}2^{-j}θ(·,2^jr), e_r ≤ CΣ_{j≥0}2^{-j}θ(·,2^{3-j}r); re_r ≤ C_R and |V_r| ≤ C_R/r on B(0,R);
(3.5) |∇V_r|+|∂_rV_r| ≤ Cr^{-1}ϑ_r, |K-K_r|(x) ≤ C min(|x|^{-3},r²|x|^{-5}).
By (3.4), Minkowski's inequality, (H3) and Σ_{2^jr≥1}2^{-j}θ(y,2^jr) ≤ C_Rr for |y| ≤ R:
(3.6) M_R(r) := ∫_{B(0,R)}(ϑ_r²+e_r²)dν = o(log(1/r)) as r → 0, for every R.

**Lemma 3.1.** (a) V ∈ L³_loc(ℝ⁴). (b) ∫_{B(0,R)}|V|²dx ≤ C_νR^{5/2} for R ≥ 1. (c) ∫T:DX dx = 0 for all X ∈ W^{1,3}(ℝ⁴;ℝ⁴) with compact support, T := V⊗V-½|V|²I (∈ L^{3/2}_loc).
*Proof.* (a) ∫_{B(0,R)}θ(x,ρ)³dx ≤ ρ^{-9}∬_{|x-z|<ρ,|x|<R}ν(B(x,ρ))²dxdν(z) ≤ Cρ∫_{B(0,R+ρ)}θ(z,2ρ)²dν(z) ≤ C_Rρ(1+log(1/ρ)) for ρ ≤ ½ by (H3). With (3.4), ‖ϑ_r‖_{L³(B(0,R),dx)} ≤ C_Rr^{1/4}. So ∫_0^1‖∂_rV_r‖_{L³(B(0,R))}dr < ∞ by (3.5). V_1 is locally bounded and V_r → V in L¹_loc as r → 0; so V_r → V in L³_loc.
(b) The masses in B(0,4R) contribute ≤ C∬_{B(0,4R)²}|z-z'|^{-2}dνdν ≤ C_νR^{9/4}R^{1/4} (∫_{ℝ⁴}|x-z|^{-3}|x-z'|^{-3}dx = C|z-z'|^{-2}); the field of the others is ≤ C_νR^{-3/4} on B(0,R).
(c) Let X ∈ C_c^∞. V_r is smooth, a gradient, and div V_r = ων_r, so div(V_r⊗V_r-½|V_r|²I) = ων_rV_r, and
 ∫(V_r⊗V_r-½|V_r|²I):DX dx = -ω∫X·V_rν_rdx = -(ω/2)∬K(x-z)·(X(x)-X(z))ν_r(x)ν_r(z)dxdz.
The kernel on the right is continuous off the diagonal, ≤ C|x-z|^{-2} and ≤ C|x-z|^{-3}, and vanishes unless x or z ∈ supp X. As φ_r(h) ≤ Cr²(|h|+r)^{-6}, the measures ν_r satisfy (ii) with constants independent of r ≤ 1; hence the parts |x-z| < δ and |x-z| > 1/δ are small uniformly in r. As ν_r → ν weakly, the right side tends to -(ω/2)∬K(x-z)·(X(x)-X(z))dνdν = 0. The left side tends to ∫T:DX. By (a) and density the claim holds for X ∈ W^{1,3} with compact support. ∎

## 4. The one-centre inequality

Let 0 < ρ_1 < ρ_2 ≤ 1, Λ_* = log(ρ_2/ρ_1), and let ξ = ξ_{ρ_1,ρ_2}: ξ(r) = 0 for r ≤ ρ_1, ξ(r) = Λ_*^{-1}log(r/ρ_1) for ρ_1 ≤ r ≤ ρ_2, ξ(r) = 1 for r ≥ ρ_2. For y ∈ ℝ⁴ let
 h_y(r) = r^{-2}⨍_{∂B(y,r)}(v(y)-v)²dσ, H_y(ρ) = 2ρ^{-2}∫_0^ρrh_y(r)dr, p_y(r) = P_y(r)/r,
and k_y(r) = ⨍_{∂B(y,r)}|∂_ϱ((v(y)-v)/ϱ)|²dσ, ϱ = |x-y|. By (3.2), h_y(r) ≤ C_yr^{-2A} for r ≤ 1 and h_y(r) ≤ C_yr^{-3/2} for r ≥ 1; so H_y is finite.

**Proposition 4.1.** For every y ∈ ℝ⁴
(4.1) ∫ξ(|x-y|)|x-y|^{-4}(v(x)-v(y))dν(x) ≥ 4∫_{ρ_2}^∞rk_y(r)dr-(h_y(ρ_1)+H_y(ρ_1))/(2Λ_*), and k_y(r) ≥ p_y'(r)².
*Proof.* Let y = 0, r = |x|, U = v(0)-v, so ∇U = V; the index r denotes the radial derivative. Let g(r) = ξ(r)r^{-4} and b(r) = 2∫_r^∞tg(t)dt. Then b' = -2rg, b(r) = r^{-2} for r ≥ ρ_2, and b = b_0 is constant for r ≤ ρ_1.
*(1) Use of the stress tensor.* For 0 < δ < ρ_1 let β(r) = b(r)r^{-2} for r ≥ δ, β(r) = b_0δ^{-2} for r ≤ δ. For X = -βx one finds T:DX = (β+½rβ')|V|²-rβ'U_r² (U_r = V·x/r); for r > δ we have β+½rβ' = b'/(2r) = -g, -rβ' = 2b/r²+2g; for r < δ, T:DX = β|V|² ≥ 0. Use Lemma 3.1(c) with X cut off at |x| ~ R; the error is ≤ CR^{-4}∫_{B(0,2R)}|V|² ≤ C_νR^{-3/2} → 0. So ∫_{r>δ}(2b/r²+2g)U_r²dx ≤ ∫g|V|²dx, and with δ → 0
(4.2) ∫(2b/r²+2g)U_r²dx ≤ ∫g|V|²dx < ∞.
*(2) Green's formula.* v is continuous and in H¹_loc, so ω∫ψdν = ∫∇v·∇ψ dx for continuous ψ ∈ H¹ with compact support. For ψ = g(v-v(0)), cut off at |x| ~ R (error ≤ C_νR^{-5}R^{1/4}∫_{B(0,2R)}|V|dx ≤ C_νR^{-3/2}), this gives ω∫g(v-v(0))dν = ∫g|V|²dx+∫g'UU_rdx. With (4.2)
(4.3) ∫g(v-v(0))dν ≥ 𝒥 := ω^{-1}∫[(2b/r²+2g)U_r²+g'UU_r]dx.
*(3) Computation of 𝒥.* Write U = rW, h = h_0 = ⨍_{∂B_r}W², k = k_0(r) = ⨍_{∂B_r}W_r². As ⨍UU_r = r h+½r²h' and ⨍U_r² = h+rh'+r²k,
 𝒥 = ∫_0^∞{(2br+2gr³+g'r⁴)h+(2br²+2gr⁴+½g'r⁵)h'+(2br³+2gr⁵)k}dr.
Here gr⁴ = ξ, g'r⁵ = rξ'-4ξ, and rξ' = Λ_*^{-1}1_{(ρ_1,ρ_2)}. So the first coefficient is 2br-2ξ/r+ξ', the second one is 2br²+rξ'/2. Since r²h = ⨍U² → 0 for r → 0 and h → 0 for r → ∞, ∫2br²h'dr = -∫(2br²)'h dr = -∫(4br-4ξ/r)h dr. Further br² = ξ+r²∫_r^∞t^{-2}ξ'(t)dt (partial integration), so -2br+2ξ/r = -2r∫_r^∞t^{-2}ξ'dt, and ∫_0^∞(-2br+2ξ/r)h dr = -∫ξ'(t)H(t)dt with H(t) = 2t^{-2}∫_0^trh dr. As H' = (2/t)(h-H),
 𝒥 = Λ_*^{-1}∫_{ρ_1}^{ρ_2}(h-H)dt/t+[h]_{ρ_1}^{ρ_2}/(2Λ_*)+∫(2br³+2ξr)k dr = [h+H]_{ρ_1}^{ρ_2}/(2Λ_*)+∫_0^∞(2br³+2ξr)k dr.
(All integrals converge absolutely: near 0, h ≤ C_yr^{-2A}, and ∫_0r⨍U_r²dr < ∞ by (4.2), so also ∫_0r³k dr < ∞.) For r ≥ ρ_2, 2br³+2ξr = 4r, and k ≥ (⨍W_r)² = p'(r)², because ⨍_{∂B_r}U = P_0(r). This proves (4.1). ∎

## 5. Mean values over the centres, and the linear term

**Lemma 5.1.** For every R, as r → 0: ∫_{B(0,R)}{h_y(r)+⨍_{B(y,2r)}|V|²dx}dν(y) = o(log(1/r)). Consequently also ∫_{B(0,R)}H_y(r)dν(y) = o(log(1/r)).
*Proof.* *(1) ∫_{B(0,R)}|V_r|²dν ≤ C_R(1+M_{4R}(r)).* Let X = χ_R²V_r ∈ Lip_0. By oddness and (i)
 𝒴² := ∫χ_R²|V_r|²dν = ½∬K_r(x-z)·(X(x)-X(z))dνdν = ½∬(K_r-K)(x-z)·(X(x)-X(z))dνdν.
*Pairs with |x-z| ≥ r.* By (3.5) they contribute ≤ C∫χ_R²|V_r|(x)∫_{|x-z|≥r}r²|x-z|^{-5}dν(z)dν(x) ≤ C∫χ_R²|V_r|ϑ_rdν. *Pairs with |x-z| < r.* Between x and z we have |∇V_r| ≤ Cr^{-1}ϑ_r(x), |V_r| ≤ |V_r(x)|+Cϑ_r(x), χ_R ≤ χ_R(x)+Cr, so |X(x)-X(z)| ≤ C|x-z|{r^{-1}ϑ_r(x)+(χ_R(x)+r)|V_r(x)|}1_{|x|<4R}; with r|V_r| ≤ C_R, re_r ≤ C_R the contribution is ≤ C∫_{B(0,4R)}re_r{r^{-1}ϑ_r+χ_R|V_r|+C_R}dν ≤ C_R∫_{B(0,4R)}(ϑ_re_r+χ_R|V_r|+1)dν. Together 𝒴² ≤ C_R{𝒴(1+M_{4R}(r))^{1/2}+1+M_{4R}(r)}.
*(2) h_y.* Let |x-y| = r. Then
 v(y)-v(x)-V_r(y)·(x-y) = ∫[G(y-z)-G(x-z)-K_r(y-z)·(x-y)]dν(z).
The points |z-y| ≥ 2r contribute ≤ Cr²∫_{|z-y|≥2r}|y-z|^{-4}dν ≤ Crϑ_r(y) (Taylor, and (3.5) for K-K_r); the terms G(y-z) and K_r(y-z)·(x-y) with |z-y| < 2r contribute ≤ Cr(e_r+ϑ_r)(y). There remains g_y(x) = ∫_{|z-y|<2r}G(x-z)dν(z). As ⨍_{∂B(y,r)}|x-z|^{-2}|x-z'|^{-2}dσ(x) ≤ Cr^{-3}|z-z'|^{-1} for z, z' ∈ B(y,2r), and |z-z'|^{-1} ≤ 4r|z-z'|^{-2}, we get ⨍g_y²dσ ≤ Cr^{-1}∫_{B(y,2r)}e_r(z)dν(z). Hence h_y(r) ≤ C{|V_r|²+ϑ_r²+e_r²}(y)+Cr^{-3}∫_{B(y,2r)}e_rdν, and ∫_{B(0,R)}dν(y)r^{-3}∫_{B(y,2r)}e_r(z)dν(z) ≤ C∫_{B(0,3R)}e_rϑ_rdν.
*(3) |V|².* For x ∈ B(y,2r) the field of the masses outside B(y,4r) differs from V_r(y) by ≤ Cϑ_r(y); the field of the masses in B(y,4r) has a mean square ≤ Cr^{-4}∬_{B(y,4r)²}|z-z'|^{-2}dνdν ≤ Cr^{-3}∫_{B(y,4r)}e_rdν. Integrate as in (2). With (1) and (3.6) the first claim follows. The second one: ∫_{B(0,R)}H_y(ρ)dν = 2ρ^{-2}∫_0^ρr∫_{B(0,R)}h_y(r)dν dr. ∎

**Lemma 5.2 (the linear term).** Let F: ℝ×ℝ⁴ → ℝ⁴ be C¹, F(s,y) = 0 for |y| ≥ R_0, and X(y) = F(v(y),y). Then for fixed ρ_2 ∈ (0,1]
 lim_{ρ_1→0}∫X(y)·[∫ξ_{ρ_1,ρ_2}(|x-y|)(x-y)|x-y|^{-4}dν(x)]dν(y) = 0.
*Proof.* ϕ(h) = (ωΛ_*)^{-1}|h|^{-4}1_{ρ_1<|h|<ρ_2} is a probability density with ∫_{|h|<r}ϕ = ξ(r). So K∗ϕ = ξ(|·|)K, and V' := V∗ϕ = ∫ξ(|·-x|)K(·-x)dν(x). We have to show ∫X·V'dν → 0. V' is bounded and Lipschitz on compact sets, a gradient, and div V' = ων', ν' = ν∗ϕ (a bounded function on compact sets).
*(1)* With S = V⊗V'+V'⊗V-(V·V')I ∈ L^{3/2}_loc
(5.1) ∫X·V'dν+∫X·Vν'dx = -ω^{-1}∫S:DX dx.
If V, ν are replaced by V_r, ν_r and X ∈ C_c^1 this is the identity div S = ω(ν_rV'+ν'V_r); let r → 0. For X = F(v,·) put X_j = F(v∗φ_{1/j},·) ∈ C_c^1. Since v is continuous and ∇v = -V ∈ L³_loc, X_j → X uniformly and DX_j → DX in L³. So (5.1) holds for X, and X ∈ W^{1,3}.
*(2)* Let ρ_1 → 0. Then ϕ tends to the unit mass at 0 (∫_{|h|>δ}ϕ ≤ Λ_*^{-1}log(ρ_2/δ)), so V' → V in L³_loc, S → 2T in L^{3/2}_loc, and the right side of (5.1) tends to -2ω^{-1}∫T:DX = 0 by 3.1(c).
*(3)* As ϕ is even, ∫X·V'dν = ∫dν(y)∫ϕ(h)X(y)·V(y+h)dh, and ∫X·Vν'dx = ∫dν(y)∫ϕ(h)X(y+h)·V(y+h)dh. The difference is
 ≤ C∫_{B(0,R_0+1)}dν(y)∫ϕ(h)(|v(y+h)-v(y)|+|h|)|V(y+h)|dh.
Split |h| dyadically, use the Cauchy–Schwarz inequality and 5.1 (∫_{B}⨍_{r<|h|<2r}(v(y+h)-v(y))²dhdν(y) ≤ Cr²sup_{r≤r'≤2r}∫_Bh_y(r')dν): it is ≤ C_RΛ_*^{-1}Σ_{r=2^{-i}≤1}r(1+log(1/r)) ≤ C_RΛ_*^{-1} → 0. So 2∫X·V'dν → 0. ∎

## 6. Averaging over the almost maximal points

In Sections 6 and 7, ν ≠ 0 satisfies the hypotheses (i), (H1), (H3) of Theorem A.

**6.1. Normalization.** By (3.3) and (H1), P_x(K) ≤ CK^m for all x and K ≥ 1. So 𝒮 := sup{K^{-m}P_x(K): x ∈ E, K ≥ 1} is finite, and 𝒮 > 0. Let 0 < ε ≤ 1/20. Choose p ∈ E, R_0 ≥ 1 with P_p(R_0) > (1-ε)𝒮R_0^m, and replace ν by F ↦ 𝒮^{-1}R_0^{-2-m}ν(p+R_0F). This replaces P_x(K) by 𝒮^{-1}R_0^{-m}P_{p+R_0x}(R_0K). The new measure satisfies (i), (H1), (H3) with other constants, and
(6.1) 0 ∈ E, P_0(1) > 1-ε, P_x(K) ≤ K^m for all x ∈ E, K ≥ 1.
As (3/8)r^{-2}ν(B(y,r)) ≤ P_y(2r), this gives for y ∈ E, with absolute constants C_*,
(6.2) ν(B(y,r)) ≤ C_*r^{2+m} (r ≥ 1), ∫_{|x-y|≤1}|x-y|^{-2}dν(x) ≤ 2P_y(1)+C_* ≤ C_*.

**6.2. The weight.** Let 0 ≤ η ∈ C_c^∞((1,1+ε)), ∫η = 1, s_η(r) = ∫_1^rη (so s_η = 0 for r ≤ 1, = 1 for r ≥ 1+ε),
 ṽ(y) = ∫η(K)v̄_K(y)dK, Π(y) = v(y)-ṽ(y) = ∫η(K)P_y(K)dK, σ(y) = (Π(y)-1+2ε)_+.
By (3.3), ṽ(x)-ṽ(y) = ∫[τ^η(x-z)-τ^η(y-z)]dν(z), τ^η = ∫ητ_KdK, and ∇τ^η(w) = -s_η(|w|)K(w) is smooth. So ṽ ∈ C²,
 G̃(y) := ∇ṽ(y) = ∫s_η(|z-y|)(z-y)|z-y|^{-4}dν(z) ∈ C¹, |q_y(x)| ≤ C_ε|x-y|² for |x-y| ≤ 1, q_y(x) := ṽ(x)-ṽ(y)-G̃(y)·(x-y)
(C_ε uniform in y by (H1)). As P_y(K) increases with K, P_y(1) ≤ Π(y) ≤ P_y(1+ε) ≤ 1+ε for y ∈ E. Hence 0 ≤ σ ≤ 3ε < 1 on E and σ(0) > ε. σ is continuous. Let I(Λ) = ∫_{B(0,Λ)}σ²dν for Λ ≥ 1; 0 < I(Λ) ≤ CΛ^{9/4}. There are arbitrarily large Λ with
(6.3) I(4Λ) ≤ 40I(Λ),
because otherwise I(4^iΛ_0) ≥ 40^iI(Λ_0) for all i, and 4^{9/4} < 40. For such Λ let w = χ_Λ²σ², a bounded function with compact support; ∫w dν ≥ I(Λ) > 0.

**6.3. The averaged inequality.** Multiply (4.1) by w(y) and integrate with respect to ν. By 5.1 the error term tends to 0 for fixed ρ_2 and ρ_1 → 0. So
(6.4) 4∫w(y)∫_{ρ_2}^∞rk_y(r)drdν(y) ≤ liminf_{ρ_1→0}(N_1+N_2+N_3), where, with ξ = ξ(|x-y|) (= 1 for |x-y| > 1),
 N_1 = ∬_{|x-y|≤1}ξ|x-y|^{-4}w(y)(Π(x)-Π(y)), N_2 = ∬_{|x-y|≤1}ξ|x-y|^{-4}w(y)(ṽ(x)-ṽ(y)), N_3 = ∬_{|x-y|>1}|x-y|^{-4}w(y)(v(x)-v(y)) (dν(x)dν(y)).

*N_1.* For x, y ∈ E
(6.5) (w(y)-w(x))(Π(y)-Π(x)) ≥ -|χ_Λ(y)-χ_Λ(x)|²(σ(x)³+σ(y)³).
If σ(x) = σ(y) = 0 the left side is 0; if σ(y) > 0 = σ(x), then w(x) = 0, Π(y) > Π(x), and it is ≥ 0. If both are positive, let d = Π(y)-Π(x) = σ(y)-σ(x), S_1 = σ(x)+σ(y), and write χ, χ' for χ_Λ(y), χ_Λ(x). The left side is ½(χ²+χ'²)S_1d²+½(χ²-χ'²)(σ(x)²+σ(y)²)d ≥ ¼(χ+χ')²S_1d²-½|χ-χ'|(χ+χ')S_1²|d| ≥ -¼|χ-χ'|²S_1³ ≥ -|χ-χ'|²(σ(x)³+σ(y)³). So by antisymmetry, |χ_Λ(y)-χ_Λ(x)| ≤ C|x-y|/Λ, σ ≤ 1, (6.2) and (6.3)
 N_1 = -½∬_{|x-y|≤1}ξ|x-y|^{-4}(w(y)-w(x))(Π(y)-Π(x)) ≤ C_*Λ^{-2}∫_{B(0,4Λ)}σ³dν ≤ C_*Λ^{-2}∫w dν.

*N_2.* Let G_o(y) = ∫_{|x-y|>1}(x-y)|x-y|^{-4}dν(x). Then ∫_{|x-y|≤1}ξ(x-y)|x-y|^{-4}dν(x) = ∫ξ(x-y)|x-y|^{-4}dν(x)-G_o(y). Lemma 5.2 with F(s,y) = χ_Λ(y)²((s-ṽ(y)-1+2ε)_+)²G̃(y) (C¹, F(v(y),y) = w(y)G̃(y)) gives
 lim_{ρ_1→0}N_2 = ∫w(y){∫_{|x-y|≤1}|x-y|^{-4}q_y(x)dν(x)-G̃(y)·G_o(y)}dν(y).

*N_3.* Let x, y ∈ E, a = |x-y| > 1. By (3.3) and (6.1)
 v(x)-v(y) = P_x(a)-P_y(a)+v̄_a(x)-v̄_a(y) ≤ a^m-P_y(a)+∫[τ_a(x-z)-τ_a(y-z)]dν(z).

Together, and with ρ_2 → 0: ∫w(y){4∫_0^∞rk_ydr-𝓡(y)-C_*Λ^{-2}}dν(y) ≤ 0, where
(6.6) 𝓡(y) = ∫_{|x-y|>1}|x-y|^{-4}(|x-y|^m-P_y(|x-y|))dν(x)+∬_{|x-y|>1}|x-y|^{-4}[τ_{|x-y|}(x-z)-τ_{|x-y|}(y-z)]dν(z)dν(x)+∫_{|x-y|≤1}|x-y|^{-4}q_y(x)dν(x)-G̃(y)·G_o(y)
(absolutely convergent by (6.2) and (H1)). Choose Λ with (6.3) and C_*Λ^{-2} ≤ ε. Then there is a point y = y_ε ∈ E with σ(y) > 0, that is Π(y) > 1-2ε, and
(6.7) 4∫_0^∞rp_y'(r)²dr ≤ 𝓡(y)+ε.

**6.4. Estimate of 𝓡(y).** Let y = 0 (translation) and ℓ(x,z) = x·z|x|^{-4}|z|^{-4}.
(a) *|x| = a ≤ 1.* q_0(x) = ∫η(K)∫[τ_K(x-z)-τ_K(z)-1_{|z|>K}x·z|z|^{-4}]dν(z)dK. For |z| ≤ K the bracket is ≤ 0, as τ_K(z) = max τ_K. For |z| > K ≥ 1 it is ≤ ½min(1,|x-z|^{-2})-½|z|^{-2}-x·z|z|^{-4} ≤ a⁴S(a,|z|) by 2.1(b). So the third term in (6.6) is ≤ ∬_{|x|≤1<|z|}S(|x|,|z|)dνdν.
(b) *|x| = a > 1.* For |z| ≤ a the bracket τ_a(x-z)-τ_a(z) is ≤ 0. For |z| > a, 2.1(b) for the points x/a, z/a gives a^{-4}[τ_a(x-z)-τ_a(z)] ≤ S_o(a,|z|)+ℓ(x,z). Moreover ∬_{1<|x|<|z|}ℓ = ½|G_o(0)|²-½∬_{|x|=|z|>1}ℓ, and -ℓ ≤ |x|^{-6} ≤ S_o(|x|,|x|) if |x| = |z|. So the second term is ≤ ½∬_{|x|>1,|z|>1}S_o(|x|,|z|)dνdν+½|G_o(0)|².
(c) ½|G_o|²-G̃·G_o ≤ ½|G_o-G̃|² ≤ ½ν({1 < |z| < 1+ε})², since G_o-G̃ = ∫_{|z|>1}(1-s_η(|z|))z|z|^{-4}dν(z).
Let N^{in}_ε and N^{out}_ε be the images of ν|{|x-y_ε| ≤ 1} and ν|{|x-y_ε| > 1} under x ↦ |x-y_ε|, P_ε = P_{y_ε}, p_ε = P_ε/r. Then
(6.8) 4∫_0^∞rp_ε'²dr ≤ ∫a^{-4}(a^m-P_ε(a))dN^{out}_ε+∬S dN^{in}_εdN^{out}_ε+½∬S_odN^{out}_εdN^{out}_ε+½N^{out}_ε((1,1+ε))²+ε,
and P_ε(r) ≤ r^m for r ≥ 1, P_ε(1+ε) ≥ Π(y_ε) > 1-2ε.

## 7. End of the proof of Theorem A

Let ε → 0. By (6.2), N_ε(r) := ν_ε(B(y_ε,r)) ≤ C_*r^{2+m} for r ≥ 1 (ν_ε: the measure normalized in 6.1), so P_ε(1) ≥ P_ε(1+ε)-C_*ε ≥ 1-C_*ε, and ∫a^{-2}dN^{in}_ε = 2P_ε(1)+N^{in}_ε((0,1]) ≤ C_*. As S(a,b) ≤ 37a^{-2}b^{-4} and S_o(a,b) ≤ 37a^{-2}b^{-4} (a ≤ b), the right side of (6.8) is ≤ C_*. So |p_ε(r)-p_ε(1)| ≤ C_*(log(1/r))^{1/2} for r ≤ 1, P_ε(r) ≤ C_*r(1+log(1/r))^{1/2}, and
 ∫_{(0,r]}a^{-2}dN^{in}_ε ≤ 2P_ε(r)+r^{-2}N_ε(r) ≤ 5P_ε(2r) → 0 as r → 0, uniformly in ε.
For a sequence ε → 0, N^{in}_ε → N^{in} weakly on (0,1] (no mass is lost at 0) and N^{out}_ε → N^{out} weakly on [1,∞). Let N, P be formed from N^{in}, N^{out} as in 2.2. Then N_ε(r) → N(r) for almost all r, hence P_ε → P locally uniformly on (0,∞), P(1) = 1 and P(r) ≤ r^m for r ≥ 1. In (6.8) the left side is lower semicontinuous. On the right side the integrands are continuous on [1,∞), (0,1]×[1,∞), [1,∞)², converge locally uniformly, and the tails (a → ∞, a → 0) are uniformly small by the bounds just given; and limsup N^{out}_ε((1,1+ε)) ≤ N^{out}({1}). So N^{in}, N^{out} satisfy (2.1). This contradicts Lemma 2.2. Hence ν = 0. ∎

## 8. Proof of Theorem S3: from the centre 0 to all centres

Let ν satisfy (i), (ii), (iii), hence (H3) by 1.1; let 3/4 ≤ A < 1, and suppose ν ≠ 0. By point picking we construct a measure ν^♯ ≠ 0 that satisfies the hypotheses of Theorem A. This is a contradiction. Only here a result of another text is used:

[H4, Proposition 3.1], for s = 3, n = 4: there are absolute constants β ∈ (0,1/4] and C such that for every measure ν on ℝ⁴ with (i) and (ii), all p ∈ ℝ⁴ and 0 < r ≤ R,
(8.1) θ(p,r) ≤ C𝔇_p(R)(R/r)^{1-β}, 𝔇_p(R) = Σ_{i≥0}2^{-i}θ(p,2^iR).
(It is formulated there for s > 3; it holds for s = 3, n = 4 with the same proof: H, NOTE_H_to_S3_2.md; R uses it in this form in constructor_R7.md. The hypotheses (3.1)–(3.3) there follow from (i), (ii) with Q = 0, a_1 = 3/4, ζ = 1-A.)

**Lemma 8.1 (absolute form of the cubic estimate).** Let ν satisfy (i), (ii), (H3), let p ∈ ℝ⁴, B ≥ 1, and suppose that ν(B(p,4)) ≤ B, |v(x)-v(p)| ≤ B for x ∈ B(p,3), ∫_{|x-y|≤1}|x-y|^{-2}dν(x) ≤ B for y ∈ B(p,3), and ∫_{|x-y|>1}|x-y|^{-4}|v(x)-v(y)|dν(x) ≤ B for y ∈ B(p,2). Then ∫_{B(p,1)}∫_0^∞rk_y(r)drdν(y) ≤ C(B).
*Proof.* Let v_1 = v-v(p)+B+1, so 1 ≤ v_1 ≤ 2B+1 on B(p,3), and w(y) = χ(y-p)²v_1(y). Multiply (4.1) by w(y), integrate, and let ρ_1 → 0; the error tends to 0 by 5.1. In the double integral of ξ|x-y|^{-4}w(y)(v(x)-v(y)) the part |x-y| > 1 is ≤ (2B+1)B². The part |x-y| ≤ 1 is -½∬ξ|x-y|^{-4}(w(y)-w(x))(v(y)-v(x)), and with χ = χ(y-p), χ' = χ(x-p), d = v(y)-v(x)
 (w(y)-w(x))d = ½(χ²+χ'²)d²+½(χ²-χ'²)(v_1(x)+v_1(y))d ≥ ¼(χ+χ')²d²-(2B+1)|χ-χ'|(χ+χ')|d| ≥ -(4B+2)²|χ-χ'|² ≥ -C(B)|x-y|².
So this part is ≤ C(B)∬_{|x-y|≤1,x,y∈B(p,3)}|x-y|^{-2}dνdν ≤ C(B). Since w ≥ 1 on B(p,1), ρ_2 → 0 gives the claim. ∎

**8.2. Point picking.** For q ∈ ℝ⁴, R ≥ 1 let f(q,R) = R^{-2-m}ν(B(q,R)). By (ii) with ρ = max(|q|,R), f(q,R) ≤ C_0(ρ/R)^{A-3/4} ≤ C_0(1+|q|/R). Fix R^0 ≥ 1 with f_0 := f(0,R^0) > 0, and let j ≥ 2 be an integer.
*There are q_j ∈ ℝ⁴, R_j ≥ 1 with f(q_j,R_j) ≥ f_0, |q_j| ≤ C_νj(1+log j)R_j, and f(q,R) ≤ 2f(q_j,R_j) whenever |q-q_j| ≤ jR_j, R_j ≤ R ≤ jR_j.* Start with (0,R^0). If (q^i,R^i) does not have the last property, choose (q^{i+1},R^{i+1}) with f(q^{i+1},R^{i+1}) > 2f(q^i,R^i), |q^{i+1}-q^i| ≤ jR^i, R^i ≤ R^{i+1} ≤ jR^i. After i steps 2^if_0 ≤ f(q^i,R^i) and |q^i| ≤ Σ_{l<i}jR^l ≤ ijR^i, so 2^if_0 ≤ C_0(1+ij). Hence the procedure stops after at most C_ν(1+log j) steps.
Put ν_j(F) = f(q_j,R_j)^{-1}R_j^{-2-m}ν(q_j+R_jF). Then ν_j satisfies (i), (ii), (H3) (with constants depending on j), and
(8.2) ν_j(B(0,1)) = 1; ν_j(B(q,r)) ≤ 2r^{2+m} if |q| ≤ j, 1 ≤ r ≤ j; ν_j(B(q,r)) ≤ C_ν(1+log j)r^{2+m} if |q| ≤ j, r ≥ j.
(For the last bound: f(q_j+R_jq,R_jr) ≤ C_0(1+(|q_j|/R_j+j)/r) ≤ C_ν(1+log j).) Therefore, for |q| ≤ j/2 and j ≥ j_ν, 𝔇_q(1)[ν_j] ≤ Σ_{2^i≤j}2·2^{-7i/4}+C_ν(1+log j)Σ_{2^i>j}2^{-7i/4} ≤ 6, and by (8.1)
(8.3) ν_j(B(q,r)) ≤ Cr^{2+β} for |q| ≤ j/2, 0 < r ≤ 1, C absolute.

**8.3. The limit.** By (8.2), (8.3) a subsequence of ν_j converges weakly to a measure ν^♯ with ν^♯(B̄(0,1)) ≥ 1, ν^♯(B(q,r)) ≤ 2r^{9/4} (r ≥ 1), ν^♯(B(q,r)) ≤ Cr^{3-(1-β)} (r ≤ 1) for all q ∈ ℝ⁴. So (H1) holds.
*(i).* Let X ∈ Lip_0. The kernel K(x-z)·(X(x)-X(z)) is continuous off the diagonal and ≤ C_X min(|x-z|^{-2},|x-z|^{-3}), and it vanishes unless x or z ∈ supp X. By (8.2), (8.3) the integrals over |x-z| < δ and over |x-z| > 1/δ with respect to ν_j⊗ν_j are small for small δ, uniformly in large j. So (i) passes to the limit.
*(H3).* Fix p and let j be large. The potential v_j of ν_j satisfies the hypotheses of Lemma 8.1 with an absolute B if j ≥ j(ν,p). Indeed, by (8.2), (8.3), as in (3.2): |v_j(x)-v_j(y)| ≤ C for x, y ∈ B(p,4), and |v_j(x)-v_j(y)| ≤ C|x-y|^{1/4}+C_ν(1+log j)j^{-3/4}|x-y| for 1 ≤ |x-y| ≤ j/4, |x|, |y| ≤ j/4 (the second term comes from the masses at a distance > j); the second term contributes ≤ C_ν(1+log j)j^{-3/4}∫_{|x-y|>1}|x-y|^{-3}dν_j(x) ≤ 1 to the last integral in 8.1. For |x| ≥ j/4 use (8.1) with the centre x and R = |x|: by (8.2), 𝔇_x(|x|) ≤ C_ν(1+log j)|x|^{-3/4}, so ∫_{|x-z|<|x|}|x-z|^{-2}dν_j(z) ≤ C|x|𝔇_x(|x|) and |v_j(x)-v_j(y)| ≤ C_ν(1+log j)|x|^{1/4}; these points contribute ≤ C_ν(1+log j)²j^{-3/2} ≤ 1. As k_y ≥ p_y'^2, for 0 < δ < 1
 ∫_{B(p,1)}∫_δ^1r(p_{y,j}')²drdν_j(y) ≤ C, p_{y,j} = p_y for the measure ν_j.
Here p_y'(r) = r^{-2}{r^{-2}ν(B(y,r))-P_y(r)}. If y_j → y, then ν_j(B(y_j,r)) → ν^♯(B(y,r)) for all r with ν^♯(∂B(y,r)) = 0, and by (8.3) also P_{y_j}(r) converges. So the inner integrals converge locally uniformly in y, and ∫_{B(p,1/2)}∫_δ^1r(p_y^♯')²drdν^♯(y) ≤ C; let δ → 0. Now θ^♯(y,r) ≤ (8/3)r^{-1}P^♯_y(2r) = (16/3)p^♯_y(2r), and p^♯_y(2r) ≤ p^♯_y(δ)+(log(δ/2r))^{1/2}(∫_0^δϱ(p^♯_y')²dϱ)^{1/2} for 2r < δ. Hence for every bounded set B_1
 limsup_{r→0}(log(1/r))^{-1}∫_{B_1}θ^♯(y,r)²dν^♯(y) ≤ C∫_{B_1}∫_0^δϱ(p^♯_y')²dϱdν^♯(y), for every δ < 1.
The right side tends to 0 as δ → 0. So (H3) holds for ν^♯.
By Theorem A, ν^♯ = 0. This is a contradiction, and Theorem S3 is proved. ∎

## 9. Remarks

**9.1. Other exponents.** The exponent m = 1/4 enters only in Section 2 (Lemma 2.2) and through m < 1 elsewhere. With the kernels of Section 2 the maximum of (right side)-(left side) in (2.1) over radial data is, numerically, about -1.0, -0.44, +0.16 for m = 0.22, 0.25, 0.28; so this version works up to m ≈ 0.27, and 2/9 < 0.27. If in addition the parts l = 2, 3, 4 of the form (harmonics of U on the spheres ∂B(y,r), r < 1) are used, m = 1/3 can be reached (log.md). This is not needed here.

**9.2. Where the hypotheses are used.** (i): 3.1(c) (hence 4.1), 5.1 (step 1), 5.2. (H1): finiteness of 𝒮, (6.2), continuity of v. (H3): V ∈ L³_loc, 5.1; without it the error term (h_y+H_y)(ρ_1)/(2Λ_*) could survive (for a function U that is homogeneous of degree < 1 about y the identity is exactly neutral).

**9.3. Checks done.** Lemma 2.1(b) and the table (2.6) numerically (grid of 60×100 points, 20001 angles; 20 digits for the table); the formula for 𝒥 in 4.1 for a radial test function (10 digits); (2.7) and (2.9) for random radial data; 6.4(a), (b) on random discrete measures; the maximum of (right side)-(left side) in (2.1) for m = 1/4 (nonconvex quadratic programme on a grid): about -0.44.

**9.4. For the auditor.** Points to attack: (a) the sign of the terms with D in Lemma 2.2 (Steps 2–4), in particular the use of convexity in b^{-2}; (b) step (1) of 4.1 (the field X is singular at y; only an inequality is needed and it has the right direction); (c) Lemma 5.2: the linear term, where the vanishing of the field at y is used in a weak form for a weight that depends on v; (d) (6.5) and the choice of Λ in (6.3); (e) (8.1) for s = 3 (checked by H and R in their check files).

**9.5. Consequence for N055.** With constructor_R7.md (γ = 3/4) the theorem gives for s = 3, all d ≥ 5: μ(B(0,R)) ≥ R^g for large R, for every g < 41/27.

**The text is complete.**

