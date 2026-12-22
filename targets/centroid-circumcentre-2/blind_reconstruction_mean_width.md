Curated by Paata Ivanisvili

# Blind reconstruction, level 1: centroid and circumcentre relative to the mean width, d >= 4 (N121)

Statements: `blind_statements_mean_width.md`, md5 4c6b1feb1a9e4a08dda1a30ec4cffa1c. Read before the proofs were finished: this file and the rules, nothing else. The hints were **not** opened (level 1).
22 December 2026, started 11:36 PT, first version 12:16 PT, final version 12:28 PT.

## 0. Verdicts

| Statement | Verdict | Does it depend on a computer? |
|---|---|---|
| Theorem 2(a), also the sharper form with t | **VALID** | no |
| Theorem 2(b), d = 2, 3, 4, 5, 6 | **VALID** | yes: positivity of one explicit polynomial in 4 variables for each d, interval arithmetic (1 second for all d), confirmed by a second program |
| Theorem 1, all d >= 4 | **VALID** | yes: positivity of explicit functions of one variable, ball arithmetic (5 seconds for all d), and for d = 4 the bound \|g\| <= 0.71 R of the kind of Theorem 2(b) |

- For d >= 20 I do not use Theorem 11(a) of part 5; Section 6.4 has an own proof, for all d >= 20 at once.
- For d = 4 Theorem 1 needs only |g| <= 0.71 R, not the constant 0.6954. Theorem 2(b) for d = 2, 3, 5, 6 is not used for Theorem 1.
- No correction to the statements is necessary. The constant κ_d is the best possible one (thin cones, Section 7).

## 1. Notation

R = 1, o = 0, g = Gv, |v| = 1, G > 0 (for G = 0 everything is trivial). p_1,…,p_n ∈ K are unit vectors, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. E_λ is the mean with the weights λ_j. Put

τ_j = ⟨p_j,v⟩, w_j = (1−τ_j²)^{1/2}, p_j = τ_jv+w_jn_j with unit vectors n_j ⊥ v, t = −min τ_j, p_1 a point with τ_1 = −t.

So E_λτ = 0 and Σλ_jw_jn_j = 0. For p ∈ K let μ_p be the probability measure on directions ω with density proportional to ϱ(ω)^d, where ϱ is the radial function of K seen from p, and Y = ϱ(ω)ω; so p+Y ∈ ∂K. If F is homogeneous of degree k, polar coordinates give

(1.1) E_K F(x−p) = (d/(d+k)) E_{μ_p}F(Y).   In particular E_{μ_p}Y = ((d+1)/d)(g−p).

## 2. Theorem 2(a)

**(i)** *For a contact point p: E_K|x|² ≤ (d+2⟨g,p⟩)/(d+2).* From |p+Y| ≤ 1 we get |Y|² ≤ −2⟨Y,p⟩. By (1.1) E_K|x−p|² = (d/(d+2))E|Y|² ≤ −(2d/(d+2))⟨EY,p⟩ = (2(d+1)/(d+2))(1−⟨g,p⟩). Insert E_K|x−p|² = E_K|x|²−2⟨g,p⟩+1.

**(ii)** *N := d(d+2)Cov(K) satisfies N ≥ (p−g)(p−g)^T for every p ∈ K.* By (1.1) and Jensen's inequality E_K⟨x−p,e⟩² = (d/(d+2))E⟨Y,e⟩² ≥ ((d+1)²/(d(d+2)))⟨g−p,e⟩². Subtract ⟨g−p,e⟩².

**(iii)** Let T² = tr N. Since E_K|x|² = G²+T²/(d(d+2)), (i) for p_1 gives

(2.1) T² ≤ d²−2dtG−d(d+2)G².

**(iv)** *T ≥ 1+G.* More generally, for 0 ≤ κ ≤ 1 let R_κ(τ) = (1−(1−κ²)τ²)^{1/2}. Then

(2.2) E_λ[(T−G)R_κ(τ)+τR_κ(τ)+(1−κ)τ²−1] ≥ 0.

*Proof.* Let ρ = R_κ(τ)−κτ. Then ρ ≥ 0 and ρ²+2κτρ = R_κ²−κ²τ² = 1−τ² = w². So w²/ρ = ρ+2κτ if ρ > 0; if ρ = 0, then w = 0 and ρ+2κτ ≥ 0. Put c_j = −ρ_jv+w_jn_j. Points with ρ_j = 0 have c_j = 0 and are left out in the sums; they contribute 0 to E[ρ(G−τ)+w²]. By (ii) ⟨p_j−g,c_j⟩ ≤ ⟨Nc_j,c_j⟩^{1/2} ≤ ½(Tρ_j+⟨Nc_j,c_j⟩/(Tρ_j)). Here ⟨p_j−g,c_j⟩ = ρ_j(G−τ_j)+w_j², and

Σλ_jc_jc_j^T/ρ_j = E[ρ]vv^T − Σλ_jw_j(vn_j^T+n_jv^T) + Σλ_j(w_j²/ρ_j)n_jn_j^T.

The middle sum is 0. The last one is a positive matrix on v^⊥ with trace at most E[ρ+2κτ] = E[ρ]. So the matrix is at most E[ρ]·I, and summation gives E[ρ(G−τ)+w²] ≤ T·E[ρ]. As E[ρ] = E[R_κ], this is (2.2). For κ = 1 we have R_κ = 1, and (2.2) is T ≥ 1+G. ∎

(2.1) and T ≥ 1+G give d(d+2)G²+(1+G)² ≤ d²−2dtG, that is

(2.3) (d+1)²G²+2(1+dt)G ≤ d²−1.

For t ≥ 0 this implies the first formula of (a). ∎

## 3. Theorem 2(b): reduction to one polynomial

Let ℓ_1, ℓ_2 be polynomials in two variables, C > 0, and for a contact point p

f_p(x) = C−⟨x,v⟩+ℓ_1(⟨x,v⟩,|x|²−1)⟨x,p⟩+ℓ_2(⟨x,v⟩,|x|²−1)⟨p,v⟩.

**Lemma 3.1.** *Suppose that for all unit vectors p with ⟨p,v⟩ ≥ −t_0, all unit vectors p' and all q ∈ [0,1]*

Φ := d∫_0^1 f_p(p+qu(p'−p))u^{d−1}du ≥ 0. *If t ≤ t_0, then G ≤ C.*

*Proof.* K is star-shaped about p_j, and every ray from p_j leaves the ball at a point p'. So by polar coordinates about p_j ∫_Kf_{p_j}dx ≥ 0. Since Σλ_jp_j = 0, Σλ_jf_{p_j}(x) = C−⟨x,v⟩. Hence 0 ≤ ∫_K(C−⟨x,v⟩)dx = |K|(C−G). ∎

With τ = ⟨p,v⟩, η = ⟨p',v⟩, A = (1−⟨p,p'⟩)/2 the point x = p+r(p'−p) has ⟨x,v⟩ = τ+r(η−τ), |x|²−1 = −4Ar(1−r), ⟨x,p⟩ = 1−2Ar. So Φ is a polynomial in (τ,η,A,q). The domain is

τ ∈ [−t_0,1], η ∈ [−1,1], A ∈ [0,1], q ∈ [0,1], and the Gram determinant of p, p', v: γ := 4A−4A²−(τ−η)²−4τηA ≥ 0.

I take t_0 = 35/128 and ℓ_1, ℓ_2 of degree 2, with the 12 coefficients in `fields.json` (found by linear programming; rounded to 4 decimals). For t ≥ t_0 the bound G ≤ C_d follows from (2.3): the left side of (2.3) at G = C_d, t = 35/128 is 3.0237, 8.0016, 15.0015, 24.0363, 35.1678 for d = 2,…,6, and this is larger than d²−1. So Theorem 2(b) follows from

**(C1)** *Φ > 0 on the domain for C = C_d.* Proved by `verify_Cd.cpp`, see Section 8.

Numerically, the linear program gives C_d−C ≈ 0.0011 (d = 2) to 0.0028 (d = 6) for the best C of this degree; so the constants of the statement are close to what fields of degree 2 give, but not to the best constants.

## 4. A lower bound for the mean width

W := w̄(K)/(2γ_d). For a planar convex body L ⊂ ℝ^d we have w̄(L) = γ_d·per(L)/2. Let s = G(d+1)/(d−1). Then

**Theorem 1 ⟺ s < W.**

Let e = 1−1/d, h = 1+1/d, so e+h = 2, and z = ((d+1)/d)g = s·e·v. By Minkowski and Radon q_j = z−p_j/d ∈ K.

**Lemma 4.1 (two-point inequality).** *Let Z ≥ 0, X_0 = Z/e, S(M,m) = max(M,Z+m/d)+m and*

ψ(X) = max(|X|,Z+|X|/d)+|X|+h·X·log⁺(X_0/|X|), X ∈ ℝ.

*If X is a random variable with finitely many values in [−m,M], M, m ≥ 0, and EX = 0, then Eψ(X) ≤ S(M,m).*

*Proof.* The law of X is a mixture of δ_0 and of laws on two points −m' < 0 < M' with mean 0, m' ≤ m, M' ≤ M. As S is nondecreasing and ψ(0) = Z, we have to show Δ := (M+m)S(M,m)−mψ(M)−Mψ(−m) ≥ 0 for M, m > 0. If Z = 0, then ψ = 2|X|, S = M+m and Δ = (M−m)². Otherwise scale to X_0 = 1, Z = e = 2−h. Note S ≥ M+m and S ≥ 2−h+hm. We have ψ(X) = 2|X| for |X| ≥ 1, and ψ(±X) = 2−h+hX∓hX log X for 0 < X ≤ 1.
1. M, m ≤ 1: with S ≥ 2−h+hm, Δ ≥ hMm[m/M−1−log(m/M)] ≥ 0.
2. M, m ≥ 1: Δ ≥ (M+m)²−4Mm ≥ 0.
3. m ≤ 1 ≤ M: Δ ≥ D(M) := (M+m)²−2Mm−M(2−h+hm+hm log m). D(1) ≥ 0 by case 1, because 1+m ≥ 2−h+hm. D'(M) = 2M−2+h(1−m−m log m) ≥ 0, because m+m log m ≤ 1 on (0,1].
4. M ≤ 1 ≤ m: Δ ≥ D(m) := (M+m)(2−h+hm)−m(2−h+hM−hM log M)−2Mm. D(1) = h(1−M+M log M) ≥ 0, and D'(m) = 2hm−2M+hM log M ≥ 2h−2M+hM log M ≥ 2h−2 ≥ 0; the last expression decreases in M on (0,1]. ∎

The function X log⁺(X_0/|X|) is odd. It makes the inequality exact for all pairs M = m, that is, for antipodal points.

**Proposition 4.2.** *For s > 0*

(4.1) W ≥ E_λH(τ;s), H(τ;s) = h/2+(e/4)(D_−+D_+)+hΛ(τ;s), D_∓ = (1+s²∓2sτ)^{1/2},

Λ(τ;s) = ¼{τ log[(s−τ+D_−)(s+τ+D_+)]−log[(sτ−1+D_−)(1+sτ+D_+)]+2log s+(1−τ)log(1−τ²)}.

*Proof.* Let u be a unit vector, Z = ⟨z,u⟩ ≥ 0, X_j = ⟨p_j,u⟩, M = max X_j ≥ 0, m = −min X_j ≥ 0. As p_j, q_j ∈ K, h_K(u) ≥ max(M,Z+m/d) and h_K(−u) ≥ m. So w_K(u) ≥ S(M,m) ≥ Σλ_jψ(X_j) by Lemma 4.1. As w_K is even, w̄(K) ≥ Σλ_j·2∫_{⟨v,u⟩>0}ψ(⟨p_j,u⟩)dσ(u). For the even part of ψ the integral is the mean width of the trapezoid conv{±p_j, z±p_j/d}: its width in the direction u is max(|X_j|,Z+|X_j|/d)+|X_j|. The perimeter is 2+2/d+|ep_j−z|+|ep_j+z| = 2h+e(D_−+D_+). For the odd part note X_0 = s⟨v,u⟩; for a function F of (⟨p,u⟩,⟨v,u⟩), homogeneous of degree 1, ∫F dσ = (γ_d/4)∫_0^{2π}F dφ with u_φ on the unit circle of span(p,v) (test: F = |⟨e,u⟩|). With τ = cos β this gives hΛ, where

(4.2) Λ(τ;s) = ¼∫_{−π/2}^{π/2}X log⁺(s cosφ/|X|)dφ, X = cos(φ−β).

*Closed form.* The integrand is not 0 for φ_1 < φ < φ_2 with tanφ_2 = (s−τ)/w, tanφ_1 = −(s+τ)/w, w = sinβ. Integrate by parts; the boundary terms vanish, and with sin(φ−β)[tanφ−tan(φ−β)] = w·tan(φ−β)/cosφ = cosβ/cosφ−1/cos(φ−β) (principal value) we get 4Λ = τ[ℒ(φ_2)−ℒ(φ_1)]−[ℒ(φ_2−β)−ℒ(φ_1−β)], ℒ(x) = ½log((1+sin x)/(1−sin x)). Here cosφ_2 = w/D_−, cosφ_1 = w/D_+, sin(φ_2−β) = (sτ−1)/D_−, sin(φ_1−β) = −(1+sτ)/D_+. This is the formula in (4.1). For τ = ±1 use the limits, Λ(±1;s) = ±½log s for s ≥ 1. ∎

**Lemma 4.3.** *For s ≥ 1 the function s ↦ H(τ;s)−s is nonincreasing.* Indeed ∂_sD_∓ ≤ 1, and by (4.2) ∂_sΛ = (1/(4s))∫_{φ_1}^{φ_2}cos(φ−β)dφ ≤ 1/(2s). So the derivative is at most e/2+h/2−1 = 0. ∎

## 5. Proof of Theorem 1: the cases s ≤ 1 and t ≥ 0.95

**s ≤ 1.** By Linhart's theorem W ≥ 1, with equality only for segments. K is a body, so W > 1 ≥ s.

**From now on suppose that W ≤ s; so s > 1.** With ε = 1−t, (2.3) reads (d−1)s²+2(1+dt)s/(d+1) ≤ d+1, or

(5.1) (s−1)((d−1)s+d+1) ≤ 2dεs/(d+1), hence s−1 ≤ εs/(d+1), s−1 ≤ ε/(d+1−ε). In particular ε > 0.

**Lemma 5.1.** *t ≥ 0.95 is impossible.*

*Proof.* Let β = (1−t²)^{1/2} > 0. Let q_1 = ((d+1)g−p_1)/d ∈ K, L = |q_1−p_1| = ((d+1)/d)|g−p_1| ≤ 2, and ℓ the line through p_1 and q_1. It contains g, so its distance from 0 is D = Gβ/|g−p_1|, |g−p_1|² = 1+2tG+G².

For a contact point P let d_1 = |P−p_1|, d_2 = |P−q_1|. The triangle p_1q_1P lies in K; so ¼(L+d_1+d_2) ≤ W ≤ s, that is, d_1+d_2 ≤ L+E_0 with E_0 = 4s−2L.

*Claim: min(d_1,d_2) ≤ r with some r < D.* Write P = p_1+xe_1+ζ, e_1 = (q_1−p_1)/L, ζ ⊥ e_1. If x < 0, then d_2 ≥ L and d_1 ≤ E_0; if x > L, then d_2 ≤ E_0. Let 0 ≤ x ≤ L and x' = min(x,L−x). Then min(d_1,d_2) ≤ E_0+x'. Since |p_1| = 1 and |q_1| ≤ 1, |p_1+xe_1|² ≤ 1−x(L−x). The component of p_1 orthogonal to ℓ has the length D. So 1 = |P|² implies

(5.2) x'(L−x') ≤ 2D|ζ|+|ζ|².

First, |ζ|² ≤ ¼((L+E_0)²−L²) ≤ E_0+E_0²/4 (small half axis of the ellipsoid d_1+d_2 = L+E_0), and L−x' ≥ L/2; this gives a first bound of x'. Secondly, |ζ|²+x'² ≤ (E_0+x')², so |ζ|² ≤ E_0²+2E_0x', and (5.2) gives a better bound of x'; this is repeated. All quantities are powers of β times constants: E_0 ≤ aβ², x' ≤ nβ², b_−β ≤ D ≤ b_+β, b_− = (d−1)/(2d). The constants for ε ≤ 0.05 are computed in `corner.py` from (5.1), from L ≥ 2(1−ε(d²−1)/(2d²))^{1/2} (valid for s ≥ 1) and from G ≤ s(d−1)/(d+1). The result is r/β ≤ (a+n)β ≤ 0.3388 < 0.3750 = b_− for d = 4, 0.3187 < 0.4 for d = 5, …, and 0.2381 < 0.475 for all d ≥ 20. For d = 4, for example, a ≤ 0.898 and n ≤ 0.187.

*Contradiction.* Let J be the set of all j with |p_j−p_1| ≤ r; for the others |p_j−q_1| ≤ r. With λ_− = Σ_Jλ_j, λ_+ = 1−λ_−, Σλ_jp_j = 0 gives |λ_−p_1+λ_+q_1| ≤ r. This point lies on ℓ, so D ≤ r. ∎

## 6. Proof of Theorem 1: the case 0 ≤ t ≤ 0.95

**6.1.** We still assume 1 < s and W ≤ s. Let V(τ;θ) = θR_κ(τ)+τR_κ(τ)+(1−κ)τ²−1. By (2.2) E_λV(τ;T−G) ≥ 0, by (4.1) E_λH(τ;s) ≤ s, and E_λτ = 0. So we have a contradiction if there are κ ∈ [0,1], μ ≥ 0, k ∈ ℝ with

(6.1) H(τ;s)−s−kτ−μV(τ;T−G) > 0 for all τ ∈ [−t,1].

**6.2. Cells.** Let s ∈ [s_0,s_1], t ∈ [t_0,t_1]. By (2.1) T−G ≤ θ_0 := (d²−2dt_0G_0−d(d+2)G_0²)^{1/2}−G_0 with G_0 = s_0(d−1)/(d+1), V increases in θ, and by Lemma 4.3 H(τ;s)−s ≥ H(τ;s_1)−s_1. So it is enough to find (κ,μ,k) for the cell with

(6.2) F(τ) := H(τ;s_1)−s_1−kτ−μV(τ;θ_0) > 0 for all τ ∈ [−t_1,1].

This is an inequality for one explicit function of one variable.

**(C2)** *For 5 ≤ d ≤ 19 the region {0 ≤ t ≤ 0.95, s ≥ 1, (2.3)} is covered by finitely many cells with (6.2). For d = 4 the same holds with the additional condition s ≤ 0.71·5/3.* Proved by `verify_width.py`; between 5 and 80 cells for each d. For d ≥ 14 all μ are 0.

**6.3. d = 4.** The additional condition is |g| ≤ 0.71. For t ≤ 35/128 it follows from Lemma 3.1 with C = 0.71 and the field for d = 4,

**(C1')** *Φ > 0 on the domain for d = 4, C = 0.71* (`verify_Cd.cpp`, less than one second);

for t ≥ 35/128 it follows from (2.3). Without this condition the method fails for d = 4: at t = 0 (2.3) allows s = 1.2260, but H(0;s) = 1.2183.

**6.4. All d ≥ 20 at once.** By (5.1) s ≤ 1+(1−t)/(d+t) ≤ 1+(1−t_0)/(20+t_0) for t ≥ t_0. H is a linear function of x = 1/d (h = 1+x, e = 1−x; D_∓ and Λ do not depend on d). So with μ = 0 it is enough to have (6.2) for x = 0 and for x = 1/20, with a k for each of them: for x between take the convex combination. **(C3)** Three intervals of t cover [0,0.95] (`verify_width.py 20+`).

So W ≤ s is impossible, and s < W, that is, |g−o| < κ_d·w̄(K). ∎

## 7. Remarks

1. *κ_d is the best possible constant.* For a cone with apex −e_1 and a small base near e_1: G → (d−1)/(d+1), W → 1, so |g|/(κ_dw̄) → 1.
2. *Where equality is nearly attained* the argument is elementary (Lemma 5.1); a computer is only used away from it.
3. *How good are the constants C_d?* The thin wedge {|x''| ≤ δ⟨x,v⟩} ∩ B(0,1), where x'' is the component of x orthogonal to v and to a unit vector p ⊥ v, contains ±p, so o = 0 and R = 1. As δ → 0, G → (d/(d+1))·∫_0^π sin^{d−1}/∫_0^π sin^{d−2} = 0.4244, 0.5890, 0.6791, 0.7363, 0.7761 for d = 2,…,6. So C_d is at most 2.5 percent above the best constant. For d = 2 the best constant 0.4278… is known (Section 9).
4. *Quoted results.* The point o as a convex combination of contact points; Linhart's theorem, only for s ≤ 1; w̄ = γ_d·per/2 for planar bodies. The inclusion of Minkowski and Radon is (1.1).
5. *d = 3.* The method needs |g| < 0.5915 at t = 0 (solve H(0;s) = s), and wedges show that 0.5890 is possible. So there is very little room. In a numerical test, which is not a proof, certificates (6.1) with (2.3) alone exist for d = 3 at t = 0.5, 0.6, …, 0.9, and do not exist at t = 0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4; there a better bound of G is needed. I did not close this case.

## 8. The computer steps

Folder `code_blind_mean_width/`. Nothing else in the proof depends on a computer. To run: `mkdir -p /tmp/cmw; python3 make_poly.py 2 3 4 5 6 4:0.71` (writes /tmp/cmw/phi_*.txt), compile `verify_Cd.cpp` as said in its header and call it with one of these files; `python3 crosscheck_Cd.py`; `python3 verify_width.py 4 5 … 19 20+`; `python3 corner.py`. Only (C1) and (C1') were checked with a second program; (C2) and (C3) with one program.

**(C1), (C1').** `make_poly.py` computes the coefficients of Φ from `fields.json` with exact rational numbers and rounds them outwards. `verify_Cd.cpp` bisects the box [−35/128,1]×[−1,1]×[0,1]². On each box Φ and γ are expanded into Taylor polynomials at the centre, with interval coefficients and rounding upwards. A box is accepted if (1) γ < 0, or (2) Φ > 0, or (3) Φ−λγ > 0 with a constant λ ≥ 0; since γ ≥ 0 on the domain, (3) implies Φ > 0 there. Results (`verify_Cd.txt`):

| d | C | boxes | depth | smallest certified lower bound | second program: boxes |
|---|---|---|---|---|---|
| 2 | .4327 | 22263 | 33 | 5.7e-09 | 21655 |
| 3 | .6025 | 28713 | 40 | 5.2e-08 | 27551 |
| 4 | .6954 | 25507 | 33 | 1.2e-06 | 24509 |
| 5 | .7540 | 30171 | 34 | 2.1e-07 | 29159 |
| 6 | .7950 | 29499 | 34 | 1.6e-06 | 29051 |
| 4 | .71 (C1') | 9559 | 27 | 1.6e-05 | 9231 |

A self-test compares the recursion with a direct evaluation at random points of every 997th box. `crosscheck_Cd.py` is a second program (other language, own construction of Φ, breadth first, double precision with a margin of 1e−9, which is far above the possible rounding error); it confirms all six cases (`crosscheck_Cd.txt`).

**(C2), (C3).** `verify_width.py`, ball arithmetic of the library FLINT (python-flint), 64 bits. The numbers κ, μ, k are found in floating point and then rounded to rational numbers; (6.2) is then proved by bisection in τ with the mean value form, F' = (es/4)(1/D_+−1/D_−)+(h/4){log[(s−τ+D_−)(s+τ+D_+)/(1−τ²)]−s(1/D_−+1/D_+)}−k−μV'. On the last interval [1−δ,1] the term (1−τ)log(1−τ²) lies in [−δ log(1/δ),0]. A cell is empty if (2.3) fails at (s_0,t_0). Output `verify_width.txt`: all d = 4,…,19 and d ≥ 20 verified; 5 seconds.

**`corner.py`**: the constants in Lemma 5.1, ball arithmetic, output `corner.txt`.

**Tests without any role in the proof.** `check_bodies.py`: (2.2), (2.3), (4.1) and Theorem 1 on 780 random polytopes for d = 3, 4, 5 and on thin cones; no violation; thin cones reach |g|/(κ_dw̄) = 0.98. `check_pointwise.py`: Lemma 4.1 for 2 million pairs, minimum 0 up to rounding; (4.1) for planar triples of contact points, minimum 0.00003 ≥ 0; equality for antipodal pairs up to 1e−15.

## 9. Literature (searched after the proofs were written down, 12:26 PT)

- *Linhart's theorem* was checked in K. Böröczky, D. Hug, A reverse Minkowski-type inequality, Proc. Amer. Math. Soc. 148 (2020), 4907–4922, arXiv:1909.00782, Theorem 1.4(i): V_1(K) ≥ 2R(K) for every convex body of dimension at least 1, with equality only for segments; V_1 = w̄/γ_d. Original: J. Linhart, Arch. Math. 29 (1977), 558–560.
- *d = 2:* the sharp bound |g−o| ≤ 0.4278… R is due to Yu. G. Dutkevich, Mat. Zametki 19 (1976), no. 2, 161–164 (only the abstract was read). So C_2 = .4327 is true but not new and not the best; the statements do not claim that. H. G. Eggleston, Compositio Math. 21 (1969), 125–136, has the sharp bound by the diameter in the plane.
- For d ≥ 3 I found no bound of |g−o| by R or by the mean width (web search and Crossref, three queries each; not a complete search).
- No page of this project was opened.
