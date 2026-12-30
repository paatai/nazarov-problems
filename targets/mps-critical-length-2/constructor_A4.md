Curated by Paata Ivanisvili

# N138: a sufficient condition for the inequality at the critical length; finitely many cosets of ℤ, gaps 5/3 (Constructor A, third theorem)

Time: written 17:43–17:49 PT, Tuesday 29 December 2026. Companion of `constructor_A.md` (counterexample in general) and `constructor_A3.md` (cosets ℤ and ½+ℤ with rank weights).

**Status line: PROVED (complete proof below).** The inequality at the critical length holds if for some n ≥ 1 the residues mod 1 of nλ_1, …, nλ_N lie in one arc of length < ½. This contains every set that is contained in m cosets of ℤ
(constant depending only on m), in particular runs in ℤ, ⅔+ℤ, ⅓+ℤ with all gaps 5/3 (the second undecided example of the sheet), and Theorem F of the sheet (n = 1). Weights: 1/(1+λ_j−λ_1); these are the rank weights up to a factor if λ_j−λ_1 ≤ Qj.

## 1. Claims

e(x) = e^{2πix}, I = [−½,½]. "1-separated": λ_{j+1}−λ_j ≥ 1.

**Theorem 5.** Let n ≥ 1 be an integer and 0 ≤ ω < ½. There is c = c(n,ω) > 0 with the following property. Let λ_1 < … < λ_N be 1-separated real numbers such that the residues mod 1 of nλ_1, …, nλ_N lie in one arc of ℝ/ℤ of length ω. Then for all a_j ∈ ℂ
  ∫_I |Σ_j a_j e(λ_j t)| dt ≥ c Σ_j |a_j|/(1+λ_j−λ_1).
If moreover λ_j−λ_1 ≤ Qj for all j, then ∫_I |Σ_j a_j e(λ_j t)| dt ≥ (c/(1+Q)) Σ_j |a_j|/j.

**Corollary 6.** For every m there is c(m) > 0 such that the conclusion of Theorem 5 holds with c = c(m) for all 1-separated λ_1 < … < λ_N that are contained in a union of m cosets of ℤ. (The cosets are arbitrary.)

**Theorem 7 (coefficients at the critical length).** Under the hypothesis of Theorem 5, with q = 2n and 1/q+1/q' = 1:  (Σ_j|a_j|^q)^{1/q} ≤ C(n,ω)(∫_I|Σ_j a_je(λ_jt)|^{q'}dt)^{1/q'}.
(n = 1: a lower L² bound of the type of Kadec's ¼-theorem.)

*Proof of Corollary 6.* We may assume that one of the cosets is ℤ; let ϑ_1 = 0, ϑ_2, …, ϑ_m be the cosets. By Dirichlet's theorem there is 1 ≤ n ≤ 5^{m−1} with dist(nϑ_i,ℤ) ≤ 1/5 for all i. So the residues of the nλ_j lie in an arc of length 2/5. Take c(m) = min{c(n,2/5): n ≤ 5^{m−1}}. ∎

## 2. Notation

As in `constructor_A.md`, §4, we replace I by (0,1). Let Λ ⊂ ℝ be finite and 1-separated, f(τ) = Σ_{λ∈Λ}a_λe(λτ), φ(ξ) = ∫_0^1f(τ)e(−ξτ)dτ (ξ ∈ ℂ),
  R(ξ) = Σ_λ a_λ/(ξ−λ),  R_ε(ξ) = Σ_λ e(λ)a_λ/(ξ−λ).
Since ∫_0^1e((λ−ξ)τ)dτ = (1−e(λ)e(−ξ))/(2πi(ξ−λ)),
  2πiφ(ξ) = R(ξ)−e(−ξ)R_ε(ξ), that is, R_ε(ξ) = e(ξ)(R(ξ)−2πiφ(ξ)).   (1)
Fix b = 2/3. For η ≥ 1 and x ∈ ℝ let h_+(x) = R(x+iη), h_−(x) = R_ε(x−iη),
  N(x) = sup{(|R(x'+iy)|+|R_ε(x'−iy)|)(1+|x'−x|/y)^{−b}: x' ∈ ℝ, y ≥ 2η},  M(x) = N(x)+|h_+(x)|+|h_−(x)|,
  φ*(x) = Σ_{l∈ℤ}(1+l²)^{−1}sup{|φ(ξ)|: ξ ∈ ℂ, |ξ−x−l| ≤ 2η+2}.
𝓜 is the Hardy–Littlewood maximal operator, P_t(x) = t/(π(x²+t²)). C(·) denotes constants that depend only on the quantities in brackets.

**Lemma 1.** Let 2 ≤ q < ∞. (a) ‖M‖_{L^q} ≤ C(q)(‖h_+‖_{L^q}+‖h_−‖_{L^q}), and C(q) does not depend on η. (b) ‖φ*‖_{L^q(ℝ)} ≤ C(q,η)‖φ‖_{L^q(ℝ)} ≤ C(q,η)‖f‖_{L^{q'}(0,1)}. (c) ‖a‖_{ℓ^q(Λ)} ≤ C(q,η)‖R(·+iη)−R(·−iη)‖_{L^q(ℝ)}.

*Proof.* (a) R is analytic for Im ξ > 0 and O(1/|ξ|) at ∞. So for y ≥ 2η, t = y−η ≥ y/2: |R(x'+iy)|^{1/b} ≤ (P_t∗|h_+|^{1/b})(x') ≤ C(1+|x'−x|/t)𝓜(|h_+|^{1/b})(x), because an interval with centre x' and length 2r ≥ 2t is contained in one with centre x and length 2(r+|x'−x|).
Hence N ≤ C(𝓜|h_+|^{3/2})^{2/3}+C(𝓜|h_−|^{3/2})^{2/3}, and 𝓜 is bounded in L^{2q/3}, 2q/3 > 1.
(b) φ is the Fourier transform of a function supported in [0,1]; so Σ_l sup_{|ξ−x−l|≤2η+2}|φ|^q ≤ C(q,η)‖φ‖_q^q for every x (Plancherel–Pólya), and the weights (1+l²)^{−1} are summable. The second inequality is the Hausdorff–Young inequality.
(c) We have R(x+iη)−R(x−iη) = −2πi(P_η∗μ)(x) with μ = Σa_λδ_λ. Let k(x) = (sin πx/(πx))², k̂(τ) = (1−|τ|)_+. For fixed λ, Σ_{λ'≠λ}k(λ−λ') ≤ 2Σ_{j≥1}(πj)^{−2} = 1/3. By Schur's test ‖a‖_q ≤ (3/2)‖((μ∗k)(λ))_{λ∈Λ}‖_{ℓ^q}. Now μ∗k = (P_η∗μ)∗k_η, where k_η has the Fourier transform
(1−|τ|)_+e^{2πη|τ|}, so |k_η(x)| ≤ C(η)(1+x²)^{−1}. The function g = |P_η∗μ|∗(1+x²)^{−1} satisfies g(x) ≤ Cg(x') for |x−x'| ≤ ½. So ‖(μ∗k)|_Λ‖_{ℓ^q} ≤ C(η)‖g‖_{L^q} ≤ C(η)‖P_η∗μ‖_{L^q}. ∎

## 3. The local lemma (for all 1-separated sets)

**Lemma 2.** For all η ≥ 1 and κ > 0 there is C = C(η,κ) such that for every finite 1-separated Λ ≠ ∅, all a and all x ∈ ℝ, with an element λ(x) ∈ Λ nearest to x,
  |h_−(x)+e(λ(x))h_+(x)| ≤ (κ+e^{−2πη})M(x)+Cφ*(x).

*Proof.* Let α(x) = R(x+iη)−R(x−iη), β(x) = R_ε(x+iη)−R_ε(x−iη). By (1), |R_ε(x+iη)| ≤ e^{−2πη}(|h_+(x)|+2π|φ(x+iη)|) and |R(x−iη)| ≤ 2π|φ(x−iη)|+e^{−2πη}|h_−(x)|. As h_−+e(λ(x))h_+ = −(β−e(λ(x))α)+R_ε(x+iη)+e(λ(x))R(x−iη), it is enough to prove
  |β(x)−e(λ(x))α(x)| ≤ κM(x)+Cφ*(x).   (2)
Suppose that (2) is false for some η, κ and every C. By translation there are Λ_j, a_j (with R_j, R_{ε,j}, φ_j, …) for j = 1, 2, … such that (2) fails at x = 0 with C = j, and we can normalize: |β_j(0)−e(λ_j(0))α_j(0)| = 1. Then M_j(0) < 1/κ and φ_j*(0) < 1/j. So
  |R_j(x'+iy)|+|R_{ε,j}(x'−iy)| ≤ κ^{−1}(1+|x'|/y)^b (x' ∈ ℝ, y ≥ 2η),  |φ_j(ξ)| ≤ C(1+|ξ|²)/j (|Im ξ| ≤ 2η).   (3)
φ_j is bounded in the lower half-plane, and e(ξ)φ_j(ξ) is bounded in the upper half-plane. By the Phragmén–Lindelöf principle (3) gives |φ_j(ξ)| ≤ C(1+|ξ|²)/j for Im ξ ≤ −2η and |e(ξ)φ_j(ξ)| ≤ C(1+|ξ|²)/j for Im ξ ≥ 2η. In particular φ_j → 0 locally uniformly in ℂ.

*Limits.* For k ∈ ℤ the interval [k,k+1) contains at most one element of Λ_j. Let γ_{j,k} be this element, or γ_{j,k} = k if there is none; δ_{j,k} = γ_{j,k}−k ∈ [0,1), and δ_{j,k} = 0 for all but finitely many k. Let
  S_j(ξ) = π^{−1}sin(πξ)·(1−δ_{j,0}/ξ)·∏_{k≠0}(1−δ_{j,k}/(ξ−k))e^{−δ_{j,k}/k}.
S_j is entire and vanishes on Λ_j. For |Im ξ| ≥ 1 the logarithm of the modulus of the k-th factor is δ_{j,k}Re(1/(k−ξ)−1/k)+O(|ξ−k|^{−2}+k^{−2}), and Σ_{k≠0}|ξ|/(|k||k−ξ|) ≤ C log(2+|ξ|). So with an absolute constant C_0
  (2+|ξ|)^{−C_0}e^{π|Im ξ|} ≤ |S_j(ξ)| for |Im ξ| ≥ 1,  |S_j(ξ)| ≤ C(2+|ξ|)^{C_0}e^{π|Im ξ|} for all ξ.   (4)
(The upper bound for |Im ξ| < 1 follows in the same way from log|1−w| ≤ −Re w+|w|²/2, because sin(πξ)/(ξ−k) is bounded there for the integer k nearest to Re ξ.) Passing to a subsequence we have δ_{j,k} → δ_k ∈ [0,1] for all k; then S_j → S_∞ locally uniformly, S_∞ satisfies (4), and its zeros are real. Moreover the sets Λ_j converge locally to a 1-separated set Λ_∞ (finite, infinite or empty).
Q_j = R_jS_j is entire. By (3), (1) and (4), |Q_j(ξ)| ≤ C(η,κ)(2+|ξ|)^{C_0+3}e^{π|Im ξ|} for |Im ξ| ≥ 2η, and by the Phragmén–Lindelöf principle in the strip |Im ξ| ≤ 2η the same holds for all ξ. By Montel's theorem Q_j → Q_∞ locally uniformly for a subsequence. So R_j → R_∞ := Q_∞/S_∞ and
R_{ε,j} = e(ξ)(R_j−2πiφ_j) → R_{ε,∞} := e(ξ)R_∞, locally uniformly outside of the zeros of S_∞. Near a real point z_0 the function R_j has at most one pole, it is simple and it lies in Λ_j; multiplying R_j by ξ−λ_j and using the maximum principle on a small disc around z_0 we see that R_∞ has only simple poles, and they lie in Λ_∞. By (3)
  |R_∞(x'+iy)|+|R_{ε,∞}(x'−iy)| ≤ κ^{−1}(1+|x'|/y)^b for y ≥ 2η.   (5)
Finally |β_∞(0)−ε_0α_∞(0)| = 1, where α_∞(0) = R_∞(iη)−R_∞(−iη), β_∞(0) = R_{ε,∞}(iη)−R_{ε,∞}(−iη), and ε_0 is a limit of e(λ_j(0)); if Λ_∞ ≠ ∅, then ε_0 = e(λ) for some λ ∈ Λ_∞.

*Case 1: Λ_∞ = θ+ℤ.* Then ε_0 = e(θ). The function H = R_{ε,∞}−e(θ)R_∞ = (e(ξ)−e(θ))R_∞ is entire. By (5) and R_{ε,∞} = e(ξ)R_∞ we have |H(x'+iy)| ≤ 2κ^{−1}(1+|x'|/|y|)^b for |y| ≥ 2η. H is a quotient of entire functions of order ≤ 1, so its order is ≤ 1, and by the Phragmén–Lindelöf principle in the strip
|Im ξ| ≤ 2η H is polynomially bounded. So H is a polynomial, it is bounded on the imaginary axis, and it is constant. Hence β_∞(0)−e(θ)α_∞(0) = H(iη)−H(−iη) = 0, a contradiction.

*Case 2: Λ_∞ is not of the form θ+ℤ.* Since Λ_∞ is 1-separated, there are o ∈ ℝ and ρ > 0 such that Λ_∞ has no elements in (o−½−ρ, o+½+ρ). For k ≥ 1 the interval [o+k−½+ρ, o+k+½+ρ) contains at most one element of Λ_∞; let o+s_k be this element, or the left end point of the interval if there is none. In the same way let
o−s'_k ∈ (o−k−½−ρ, o−k+½−ρ] be the element of Λ_∞ in this interval, or its right end point. Then Λ_∞ ⊂ {o+s_k}∪{o−s'_k} and s_k, s'_k ∈ [k−½+ρ, k+½+ρ]. The product S(ξ) = ∏_{k≥1}(1−(ξ−o)/s_k)(1+(ξ−o)/s'_k) converges, S vanishes on Λ_∞, and as in (4)
|S(ξ)| ≤ C(2+|ξ|)^{C}e^{π|Im ξ|} for all ξ. On the line o+iℝ we have
  |S(o+iy)| ≤ ∏_{k≥1}(1+y²/(k−½+ρ)²) = Γ(½+ρ)²/|Γ(½+ρ+iy)|² ≤ C|y|^{−2ρ}e^{π|y|} (|y| ≥ 1).
Let W(ξ) = S(ξ)R_∞(ξ)e^{iπ(ξ−o)}; this is an entire function of order ≤ 1. By (5) and |R_∞(x'−iy)| = e^{−2πy}|R_{ε,∞}(x'−iy)| it is polynomially bounded for |Im ξ| ≥ 2η, hence everywhere, so W is a polynomial. For y → ∞
  |W(o+iy)| ≤ Cy^{−2ρ}e^{πy}·C·e^{−πy} → 0.
So W = 0, R_∞ = 0 and α_∞(0) = β_∞(0) = 0, a contradiction. ∎

## 4. Proof of Theorem 7

Let q = 2n. It is enough to prove
  ‖a‖_{ℓ^q(Λ)} ≤ C(n,ω)‖φ‖_{L^q(ℝ)},   (6)
since ‖φ‖_{L^q(ℝ)} ≤ ‖f‖_{L^{q'}(0,1)} by the Hausdorff–Young inequality. By hypothesis there is c_0 ∈ ℂ, |c_0| = 1, with Re(c_0e(nλ)) ≥ cos πω =: δ > 0 for all λ ∈ Λ. We use Lemmas 1 and 2 with parameters η ≥ 1 and κ > 0 that will be chosen at the end and depend only on n and ω.
Constants C_1, C_2, … depend only on n and ω, and not on η, κ; constants C(η,κ) may also depend on η and κ. All norms are norms of L^q(ℝ) or L²(ℝ). Let X = ‖h_+‖_q+‖h_−‖_q and Y = ‖φ‖_q.

*Orthogonality.* R(·+iη) is analytic and bounded for Im ξ ≥ 0 and O(1/|ξ|) at ∞. So h_+^n is the boundary function of a function of the Hardy space H² of the upper half-plane, and h_−^n is the boundary function of a function of H² of the lower half-plane. Hence ∫_ℝ h_−^n·conj(h_+^n)dx = 0.

*The relation between h_− and h_+.* By Lemma 2, h_−(x) = −e(λ(x))h_+(x)+r(x) with |r| ≤ κ_1M+C(η,κ)φ*, κ_1 = κ+e^{−2πη}. By Lemma 1, ‖M‖_q ≤ C_1X and
  ‖r‖_q ≤ C_1κ_1X+C(η,κ)Y.   (7)
We have h_−^n = (−1)^ne(nλ(x))h_+^n+r', |r'| ≤ n(M+|r|)^{n−1}|r|, and by Hölder's inequality ‖r'‖_2 ≤ n(‖M‖_q+‖r‖_q)^{n−1}‖r‖_q. Therefore
  0 = Re((−1)^nc_0∫h_−^n conj(h_+^n)) ≥ δ‖h_+^n‖_2²−‖r'‖_2‖h_+^n‖_2,
so ‖h_+^n‖_2 ≤ δ^{−1}‖r'‖_2 and ‖h_−^n‖_2 ≤ ‖h_+^n‖_2+‖r'‖_2 ≤ 2δ^{−1}‖r'‖_2. As ‖h_±‖_q^n = ‖h_±^n‖_2, we get
  X^n ≤ 2^{n−1}(‖h_+^n‖_2+‖h_−^n‖_2) ≤ C_2(X+‖r‖_q)^{n−1}‖r‖_q.
If ‖r‖_q ≤ X, this gives X^n ≤ C_22^{n−1}X^{n−1}‖r‖_q, hence X ≤ C_3‖r‖_q; if ‖r‖_q > X, this is trivial (C_3 ≥ 1). So in all cases by (7) X ≤ C_3C_1κ_1X+C(η,κ)Y. Now choose η and then κ such that C_3C_1(κ+e^{−2πη}) ≤ ½. We obtain X ≤ C(n,ω)Y.

*End.* R(x+iη)−R(x−iη) = h_+(x)−R(x−iη) and |R(x−iη)| ≤ 2π|φ(x−iη)|+|h_−(x)| by (1). So the L^q norm of the difference is ≤ X+C(η)Y ≤ C(n,ω)Y, and Lemma 1(c) gives (6). ∎

## 5. A criterion: one exponent q < ∞ is enough

**Proposition 3.** Let 2 ≤ q < ∞, 1/q+1/s = 1, A ≥ 1. Let Λ ⊂ [1,∞) be finite and 1-separated, Λ_1 = Λ∪{0,−1,−2,…}, and suppose that
  (Σ_{λ∈Λ_1}|a_λ|^q)^{1/q} ≤ A‖Σ_{λ∈Λ_1}a_λe(λ·)‖_{L^s(0,1)}   (8)
for all finite sums. Then Σ_{λ∈Λ}|a_λ|/λ ≤ C(q,A)∫_0^1|Σ_{λ∈Λ}a_λe(λτ)|dτ for all a.

(For q = ∞, s = 1 the hypothesis (8) holds for all 1-separated sets with A = 2, by Ingham. The counterexample in `constructor_A.md` shows that q = ∞ is not enough for the conclusion.)

*Proof of Theorem 5 from Proposition 3.* Multiplication of f by e(−(λ_1−1)τ) shows that we may assume λ_1 = 1. Then the arc of the residues of nλ_j contains n·1 ≡ 0, and nk ≡ 0 for all integers k ≤ 0. So all finite subsets of Λ_1 satisfy the hypothesis of Theorem 7 with the same n and ω, and (8) holds with q = 2n and
A = C(n,ω). By Proposition 3 ∫_0^1|f| ≥ cΣ|a_j|/λ_j, and λ_j is the number 1+λ_j−λ_1 of the original sequence. If λ_j−λ_1 ≤ Qj, then 1+λ_j−λ_1 ≤ (1+Q)j. ∎

*Notation for the proof of Proposition 3.* C denotes constants that depend only on q and A. For U ∈ L¹(0,1) let Û(y) = ∫_0^1U(τ)e(yτ)dτ. For k ≥ 0 let 𝒳_k be the set of all χ ∈ C³(ℝ) with support in [2^{k−1},2^{k+1}] and |χ^{(i)}| ≤ 2^{−ki} for 0 ≤ i ≤ 3. For f = Σ_{λ∈Λ_1}a_λe(λ·) (finite sum) let f_χ = Σχ(λ)a_λe(λ·).

**Lemma 4.** ‖f_χ‖_{L^s(0,1)} ≤ C‖f‖_{L^s(0,1)} for all k ≥ 0, χ ∈ 𝒳_k and all finite sums f with frequencies in Λ_1.

*Proof.* Let D = 2^k, F(u) = Σa_λe(λu) for u ∈ ℝ, K(v) = ∫χ(y)e(yv)dy. Then f_χ(τ) = ∫_ℝK(τ−u)F(u)du, and |K^{(i)}(v)| ≤ CD^{1+i}(1+D|v|)^{−3} for i ≤ 2. Let τ ∈ (0,1), d = min(τ,1−τ).
If d ≤ 1/D, then |f_χ(τ)| ≤ Σ_{D/2≤λ≤2D}|a_λ| ≤ CD^{1/s}‖a‖_{ℓ^q} by Hölder's inequality. The L^s norm of f_χ over this set of τ is ≤ C‖a‖_{ℓ^q}.
Let d > 1/D. Let ζ ∈ C_c^∞(−½,½), ζ = 1 on [−¼,¼]. We write K(v) = K(v)ζ(v/d)+K_d(v). The first part gives an integral over |u−τ| < d/2, where F = f; it is at most C𝓜(f1_{(0,1)})(τ). The second part gives Σa_λm(λ)e(λτ) with m(λ) = ∫K_d(v)e(−λv)dv. As K_d = 0 for |v| < d/4 and 1/d < D,
|K_d^{(i)}(v)| ≤ CD^{1+i}(D|v|)^{−3} for i ≤ 2, and two integrations by parts give |m(λ)| ≤ C(Dd)^{−2}(1+|λ|/D)^{−2}. So the second part is at most C(Dd)^{−2}‖a‖_{ℓ^q}(Σ_{λ∈Λ_1}(1+|λ|/D)^{−2s})^{1/s} ≤ C(Dd)^{−2}D^{1/s}‖a‖_{ℓ^q}, and its L^s norm over {d > 1/D} is ≤ C‖a‖_{ℓ^q}.
Altogether ‖f_χ‖_s ≤ C(‖f‖_s+‖a‖_{ℓ^q}) ≤ C‖f‖_s by the maximal theorem (s > 1) and (8). ∎

## 6. Proof of Proposition 3

*A norm for data.* For b: Λ → ℂ and k ≥ 0 let N_k(b) be the supremum of |Σ_{λ∈Λ}χ(λ)a_λb_λ| over all χ ∈ 𝒳_k and all finite sums f = Σ_{λ∈Λ_1}a_λe(λ·) with ‖f‖_{L^s(0,1)} ≤ 1, and ‖b‖_X = sup_{k≥0}2^{k/q}N_k(b).

(D1) If |b_λ| ≤ 1/λ for all λ ∈ Λ, then ‖b‖_X ≤ C. Indeed Σ_{2^{k−1}≤λ≤2^{k+1}}|a_λ|/λ ≤ 2^{1−k}(3·2^k)^{1/s}‖a‖_{ℓ^q} ≤ C2^{−k/q}‖f‖_s by (8).
(D2) If U ∈ L^q(0,1) and b = Û|_Λ, then N_k(b) ≤ C‖U‖_{L^q}. Indeed Σχ(λ)a_λÛ(λ) = ∫_0^1f_χU dτ (χ = 0 on (−∞,0]); use Lemma 4.
(D3) For every b and χ ∈ 𝒳_k there is S ∈ L^q(0,1) with ‖S‖_{L^q} ≤ N_k(b), Ŝ(λ) = χ(λ)b_λ for λ ∈ Λ, and Ŝ(−i) = 0 for i = 0, 1, 2, …. Indeed, by (8) the functional f ↦ Σ_{λ∈Λ}χ(λ)a_λb_λ is well defined on the span of the e(λ·), λ ∈ Λ_1, in L^s(0,1), and its norm is ≤ N_k(b).
By the Hahn–Banach theorem it is given by f ↦ ∫_0^1fS dτ; take f = e(λ·), λ ∈ Λ_1.

*Smoothing operators.* Let D = 2^k, w_i = 1−|i|/D for integers |i| < D, F_D(v) = Σ_{|i|<D}w_ie(iv) = D^{−1}(sin πDv/sin πv)² ≥ 0. So ∫_0^1F_D = 1, F_D ≤ D and ‖F_D‖_{L^s(0,1)} ≤ D^{1/q}. For g = 2 and g = 5 let
  V_g(y) = Σ_{|i|<D}w_i/(y+gD+i),  (𝓥_gS)(τ) = −2πi∫_0^τS(u)e(gD(τ−u))F_D(τ−u)du (0 < τ < 1), S ∈ L^q(0,1).
If Ŝ(−j) = 0 for the integers j = gD+i, |i| < D, then (𝓥_gS)^(y) = V_g(y)Ŝ(y) for all real y that are not poles of V_g. Indeed, for Z(τ) = ∫_0^τS(u)e(j(τ−u))du we have Z' = 2πijZ+S, Z(0) = 0, Z(1) = Ŝ(−j) = 0, and integration of Z'e(y·) by parts gives Ŝ(y) = −2πi(y+j)Ẑ(y).
By Young's inequality ‖𝓥_gS‖_{L^q} ≤ 2π‖S‖_{L^q} and ‖𝓥_gS‖_∞ ≤ 2πD^{1/q}‖S‖_{L^q}.
For y ∈ [D/2,2D] we have 1/8 ≤ V_g(y) ≤ 1 and |V_g^{(i)}(y)| ≤ CD^{−i}, i ≤ 3.

*Block functions.* Let ψ_k ∈ C^∞(ℝ), k ≥ 0, supp ψ_k ⊂ [2^{k−1},2^{k+1}], |ψ_k^{(i)}| ≤ C2^{−ki} for i ≤ 3, Σ_{k≥0}ψ_k = 1 on [1,∞). With a suitable absolute constant c_3 ∈ (0,1], χ_k = c_3ψ_k/(V_2V_5) is in 𝒳_k (V_2, V_5 formed with D = 2^k).
Let ‖b‖_X ≤ 1. Let S_k be the function of (D3) for b and χ_k; so ‖S_k‖_q ≤ 2^{−k/q} (S_k = 0 if ψ_k = 0 on Λ; so only finitely many S_k are ≠ 0). Let S'_k = 𝓥_5S_k and T_k = 𝓥_2S'_k. This is allowed: Ŝ_k = 0 at the integers ≤ 0, and Ŝ'_k = V_5Ŝ_k vanishes at the integers −j, D < j < 3D, because
these are not poles of V_5 (the poles are in (−6D,−4D)). Hence, with B = (2π)²,
  T̂_k(λ) = c_3ψ_k(λ)b_λ (λ ∈ Λ),  T̂_k(y) = V_2(y)Ŝ'_k(y) (y > 0),  |S'_k| ≤ B, |T_k| ≤ B,  ‖S'_k‖_{L^{2q}}, ‖T_k‖_{L^{2q}} ≤ C2^{−k/(2q)}.   (9)
(‖S'_k‖_q, ‖T_k‖_q ≤ B2^{−k/q}, ‖S'_k‖_∞ ≤ 2π, ‖T_k‖_∞ ≤ 2πD^{1/q}·2π2^{−k/q}; then interpolate between L^q and L^∞.)

*Damping.* Let 0 < ε ≤ 1, x_k = |T_k|/B, let h_k be the function on ℝ/ℤ with real part x_k whose Fourier series contains only e(iτ), i ≥ 0, and has a real constant term, G_k = exp(−εΣ_{l>k}h_l), Φ = Σ_kT_kG_k. As in `constructor_A3.md`, §6 (or in the proof of Theorem A of the sheet), |Φ| ≤ 2B/ε, |G_k| ≤ 1,
G_k−1 = Σ_{i≥0}γ_{k,i}e(iτ), and by M. Riesz' theorem in L^{2q}
  ‖G_k−1‖_{L^{2q}} ≤ εΣ_{l>k}‖h_l‖_{L^{2q}} ≤ Cε2^{−k/(2q)}.   (10)
Since Σψ_k = 1 on Λ, we have Φ̂(λ)−c_3b_λ = Σ_kd_k(λ) for λ ∈ Λ, d_k(λ) = ∫_0^1T_k(G_k−1)e(λτ)dτ. We estimate N_m(d_k).
 *k ≥ m−1.* By (D2), (9), (10): N_m(d_k) ≤ C‖T_k(G_k−1)‖_q ≤ C‖T_k‖_{2q}‖G_k−1‖_{2q} ≤ Cε2^{−k/q}.
 *k < m−1.* For y > 0 we have V_2(y) = ∫_0^∞w(t)e^{−yt}dt with w(t) = Σ_{|i|<D}w_ie^{−(2D+i)t}, 0 ≤ w(t) ≤ D = 2^k. So for λ ∈ Λ
  d_k(λ) = Σ_{i≥0}γ_{k,i}T̂_k(λ+i) = Σ_{i≥0}γ_{k,i}∫_0^∞w(t)e^{−(λ+i)t}dt Ŝ'_k(λ+i) = ∫_0^∞w(t)e^{−λt}Û_t(λ)dt,  U_t = S'_k·Σ_{i≥0}γ_{k,i}e^{−it}e(i·).
 (Σ_i|γ_{k,i}||Ŝ'_k(λ+i)| < ∞ by the Cauchy–Schwarz inequality.) The second factor of U_t is a Poisson mean of G_k−1; so ‖U_t‖_q ≤ ‖S'_k‖_{2q}‖G_k−1‖_{2q} ≤ Cε2^{−k/q}. If χ ∈ 𝒳_m, then e^{2^{m−2}t}χ(y)e^{−yt} is C times an element of 𝒳_m, with C independent of t ≥ 0.
 So by (D2) |Σ_λχ(λ)a_λd_k(λ)| ≤ ∫_0^∞w(t)Ce^{−2^{m−2}t}‖U_t‖_qdt·‖f‖_s ≤ C2^{k−m}ε2^{−k/q}‖f‖_s, that is N_m(d_k) ≤ Cε2^{k−m}2^{−k/q}.
Altogether 2^{m/q}Σ_kN_m(d_k) ≤ Cε[Σ_{k≥m−1}2^{−(k−m)/q}+Σ_{k<m−1}2^{−(m−k)(1−1/q)}] ≤ C_4ε, i.e. ‖c_3b−Φ̂|_Λ‖_X ≤ C_4ε.

*Iteration and conclusion.* Let ε = min{1, c_3/(2C_4)}. For every b with ‖b‖_X ≤ 1 we have found Φ_b = c_3^{−1}Φ ∈ L^∞(0,1) with ‖Φ_b‖_∞ ≤ C and ‖b−Φ̂_b|_Λ‖_X ≤ ½. Iterating (b^{(0)} = b, b^{(i+1)} = b^{(i)}−Φ̂_{b^{(i)}}|_Λ) and adding up we get for every b with ‖b‖_X ≤ 1 a function Φ ∈ L^∞(0,1) with Φ̂ = b on Λ and ‖Φ‖_∞ ≤ C.
By (D1) this applies, up to a constant factor, to b_λ = conj(a_λ)/(|a_λ|λ) (b_λ = 1/λ if a_λ = 0). Hence Σ_{λ∈Λ}|a_λ|/λ = Σa_λb_λ = ∫_0^1fΦ dτ ≤ C∫_0^1|f|dτ. ∎

## 7. Remarks

1. *Mechanism in one paragraph.* If f = 0 on (0,1), then h_+ = R(·+iη) and −h_− = −R_ε(·−iη) are smoothed versions of the measures Σa_λδ_λ and Σe(λ)a_λδ_λ, up to factors; one is analytic in the upper and the other in the lower half-plane. Locally h_− ≈ −e(λ(x))h_+, also near the ends of the
runs, because there both functions are small compared with their maximal functions (Lemma 2; this is the only place where 1-separation is used). The factor e(λ(x)) jumps, but its n-th power stays in a half-plane; h_+^n and h_−^n are orthogonal in L², so both vanish. All this is quantitative in L^{2n}.
2. *Comparison with the counterexample.* In `constructor_A.md` the residues of the k-th block are −ia_k, 0 ≤ i ≤ 4n_k−4, a_k = α/k. For every fixed n the residues of nλ fill the circle when k is large. So Theorem 5 does not apply, and c(n,ω) cannot be replaced by a constant that is independent of n.
3. *Special cases.* n = 1: Theorem F of the sheet. n = 2, ω = 0: subsets of ½ℤ, with the weights 1/(1+λ_j−λ_1); Theorem 3 (`constructor_A3.md`) has rank weights there. n = 3, ω = 0: runs with gaps 5/3 or 4/3. n arbitrary, ω small: all sets whose residues lie in short arcs around the points of (1/n)ℤ.
4. *Not decided here:* for n ≥ 3, rank weights 1/j without the condition λ_j−λ_1 ≤ Qj.
5. *The hypothesis of Proposition 3* with q = 2 is the lower L² bound (Ingham at the critical length); then the conclusion is close to Theorem F. With q → ∞ it becomes Ingham's L¹ inequality of 1950, which always holds. So the counterexample shows that an exponent q < ∞ is needed.

## 8. Claim ledger

| Claim | Status |
|---|---|
| Lemma 1, Lemma 2 (local lemma for all 1-separated sets) | [proved], Sections 2, 3 |
| Theorem 7 (ℓ^{2n} bound for the coefficients at the critical length) | [proved], Section 4 |
| Lemma 4, Proposition 3 (criterion) | [proved], Sections 5, 6 |
| Theorem 5, Corollary 6 | [proved] from Theorem 7 and Proposition 3 |
| For runs with gaps 5/3 the quotient ‖a‖_6/‖(φ(m))‖_{ℓ⁶} stays near 2, the ℓ² quotient grows | [numerical], `code_A/theorem7_check.py` (up to 9 runs, 192 frequencies) |
Standard facts used: maximal theorem, M. Riesz' theorem, Hausdorff–Young, Plancherel–Pólya, Paley–Wiener spaces, Montel, Phragmén–Lindelöf, "an entire quotient of two entire functions of order ≤ 1 has order ≤ 1", Hahn–Banach, Dirichlet's theorem on simultaneous approximation, orthogonality of the Hardy spaces H² of the two half-planes.

## 9. Literature

The hypothesis for n = 1 and q = 2 belongs to the theory of exponential Riesz sequences (Ingham 1936, Kadec 1964). The n-th power trick is related to the invertibility of Toeplitz operators with piecewise constant symbols in H^p; we did not find it used for exponential sums at the critical length. The damping factors are those of McGehee, Pigno and Smith.
Searches of 29 December 2026 (see `constructor_A.md`, §8) found no result for the L¹ norm at the critical length besides Ingham's inequality for the maximum of the coefficients. Verdict: Theorems 5, 7 and Proposition 3 are NEW AS FAR AS WE CAN TELL.

## 10. Steps that an auditor should attack hardest

1. Lemma 2, compactness: uniform bounds for Q_j = R_jS_j near the real axis (Phragmén–Lindelöf in the strip), simple poles of the limit only in Λ_∞.
2. Lemma 2, Case 2: the zeros of S are moved outwards by ρ, so |S(o+iy)| ≤ C|y|^{−2ρ}e^{π|y|}; W is entire and polynomially bounded.
3. Section 4: C_1, C_2, C_3 do not depend on η and κ (Lemma 1(a) is scale invariant); the order of the choices η, then κ.
4. Section 6: T_k = 𝓥_2𝓥_5S_k is supported in (0,1) because Ŝ_k vanishes at the integers ≤ 0; ‖T_k‖_∞ ≤ B.
5. Section 6, k < m−1: the Laplace representation of V_2 and the multipliers e^{−λt}.

## 11. Proposed sheet text (LaTeX)

```latex
\begin{theoremH}
Let $n\ge1$ and $0\le\omega<\frac12$. There is $c=c(n,\omega)>0$ such that for all $1$-separated $\lambda_1<\dots<\lambda_N$ for which the residues modulo $1$ of $n\lambda_1,\dots,n\lambda_N$ lie in one arc of length $\omega$, and all $a_j\in\C$,
\[\int_{-1/2}^{1/2}\Bigl|\sum_ja_je(\lambda_jt)\Bigr|\,dt\ge c\sum_j\frac{|a_j|}{1+\lambda_j-\lambda_1}.\]
In particular the inequality of the question holds with a constant $c(m,Q)$ for all $1$-separated subsets of a union of $m$ cosets of $\Z$ with $\lambda_j-\lambda_1\le Qj$, for instance for runs with all gaps equal to $\frac53$. For subsets of $\theta+\frac12\Z$ it holds with an absolute constant and without the condition $\lambda_j-\lambda_1\le Qj$ (Theorem~I).
\end{theoremH}
\noindent\emph{Idea of the proof.} Let $R(\xi)=\sum_ja_j/(\xi-\lambda_j)$ and $R_\varepsilon(\xi)=\sum_je(\lambda_j)a_j/(\xi-\lambda_j)$. If $f$ is small on $(0,1)$, then $h_+=R(\cdot+i\eta)$ and $h_-=R_\varepsilon(\cdot-i\eta)$ satisfy $h_-(x)\approx-e(\lambda(x))h_+(x)$, where $\lambda(x)$ is the
frequency nearest to $x$; the error is small compared with the maximal functions, also at the ends of the runs (compactness and a Liouville argument, for all $1$-separated sets). Since $e(n\lambda(x))$ stays in a half-plane and $h_+^n\perp h_-^n$ in $L^2(\R)$, both functions are small in $L^{2n}$. This gives
$(\sum|a_j|^{2n})^{1/2n}\le C\|f\|_{L^{2n/(2n-1)}}$. A bound of this type for one finite exponent implies the $L^1$ inequality, by the method of McGehee, Pigno and Smith with block functions in $L^{2n}$.
```
