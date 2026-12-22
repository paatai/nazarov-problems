Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — L^p Poincaré-type inequalities on the discrete cube, 1 ≤ p ≤ 4/3 (N207)

Source of the statements: `blind_statements_A.md` (md5 3397a329814fe71bb901bf69c14d6036). Nothing else of the target, of the sheet or of the papers was opened. Start 21 December 2026, 23:25 PT.

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 | VALID, complete proof in Section 1 |
| Theorem 2 | VALID, complete proof in Section 3; one finite identity is checked in exact rational arithmetic |
| Theorem 3 and all its consequences | VALID, complete proof in Section 2 from Theorems 1 and 2 |

No correction to the statements is needed. No published theorem is used beyond textbook facts (Fourier series, Poisson integral, Riesz–Thorin, central limit theorem).

Notation: κ = √(π/2); w_A Walsh functions; ĝ_A = E g w_A; T_j g = D_jΔ^{-1}(g − E g) = Σ_{A∋j} |A|^{-1} ĝ_A w_A.

## 1. Theorem 1

**Step 1 (kernel).** For s ∈ [−1,1] let E_s be the expectation for ξ ∈ {−1,1}^n with independent coordinates of mean s. For j ∈ A, E_s[(ξ_j − s) w_A(ξ)] = (1 − s²)s^{|A|−1}, and for j ∉ A it is 0. Since ∫_0^1 s^{|A|−1}ds = 1/|A|, for every g and every a ∈ ℝ^n

  ⟨a, Tg(𝟏)⟩ = ∫_0^1 E_s[⟨a, ξ − s𝟏⟩ g(ξ)] ds/(1 − s²).  (1.1)

The translations g ↦ g(x·) commute with all D_j, so the same holds at every point x with g replaced by g(x·). Hence max_x|Tg(x)| ≤ max|g| · sup_{|a|=1} M(a), where

  M(a) := ∫_0^1 E_s|⟨a, ξ − s𝟏⟩| ds/(1 − s²) = ½∫_{−1}^1 E_s|⟨a, ξ − s𝟏⟩| ds/(1 − s²)

(the integrand is even in s, and it is bounded by Σ|a_j|, because E_s|ξ_j − s| = 1 − s²). So Theorem 1 follows from

**Proposition A.** M(a) ≤ κ|a| for all n and all a ∈ ℝ^n.

**Step 2 (a_j ≥ 0 for all j).** Put s = cos θ, δ_j = (ξ_j − cos θ)/sin θ. With x = tan(θ/2), δ_j = x with probability 1/(1+x²) and δ_j = −1/x with probability x²/(1+x²). As ds/(1−s²) = dθ/sin θ, M(a) = ½∫_0^π E|Σa_jδ_j| dθ. From E|X| = (2/π)∫_0^∞ (1 − Re E e^{iλX}) dλ/λ²,

  M(a) = ∫_0^∞ (1 − Φ(λ)) dλ/λ², Φ(λ) = (1/π)∫_0^π Re ∏_jφ(λa_j; tan(θ/2)) dθ, φ(u;x) = (e^{iux} + x²e^{−iu/x})/(1 + x²).

Replacing x by −x conjugates φ, so Φ(λ) = ∫_ℝ ∏_jφ(λa_j;x) dx/(π(1+x²)). For u ≥ 0 the function z ↦ φ(u;z) is analytic in the upper half-plane: at z = i the numerator vanishes, and |e^{iuz}| ≤ 1, |e^{−iu/z}| ≤ 1 there. It is bounded there and continuous up to the real line except at z = 0, where it is bounded and tends to 1 (|z²e^{−iu/z}| ≤ |z|²). Hence the Poisson integral at z = i gives Φ(λ) = ∏_jφ(λa_j; i). With N(z) = e^{iuz} + z²e^{−iu/z} we have N(i) = 0 and N′(z) = iue^{iuz} + (2z + iu)e^{−iu/z}, so φ(u;i) = N′(i)/(2i) = (2iu + 2i)e^{−u}/(2i) = (1+u)e^{−u}. Thus

  M(a) = ∫_0^∞ (1 − ∏_j(1 + λa_j)e^{−λa_j}) dλ/λ²  (a_j ≥ 0).  (1.2)

For u ≥ 0, log(1+u) − u + u²/2 has derivative u²/(1+u) ≥ 0, so (1+u)e^{−u} ≥ e^{−u²/2}, and M(a) ≤ ∫_0^∞(1 − e^{−λ²|a|²/2}) dλ/λ² = κ|a|.

**Step 3 (a Fourier series with nonnegative coefficients).** For A ∈ ℝ let c_A(s) = E_s e^{iA(ξ_1−s)} = (cos A + i s sin A)e^{−isA}, s ∈ [−1,1]. Then c_A(±1) = 1, and

  c_A(s) = Σ_{k∈ℤ} w_k(A) e^{iπk(1−s)}, w_k(A) = sin²A/(πk − A)² ≥ 0, Σ_kw_k(A) = 1  (1.3)

(if A = πm: w_k(A) = 1 for k = m and 0 otherwise). Indeed, with y = πk − A, ½∫_{−1}^1 c_A(s)e^{iπks}ds = cos A·(sin y)/y + sin A·((cos y)/y − (sin y)/y²) = sin(A+y)/y − sin A sin y/y² = (−1)^k sin²A/y², because sin(A+y) = sin πk = 0 and sin y = −(−1)^k sin A. The 2-periodic extension of c_A is continuous and piecewise smooth, so the series converges absolutely; s = 1 gives the sum of the weights.

So c_A(s) = E e^{iπκ_A(1−s)} for an integer random variable κ_A with P(κ_A = k) = w_k(A). Note that κ_{−A} has the law of −κ_A.

For A ∈ ℝ^n let S(A) = ∫_{−1}^1 (1 − Re ∏_jc_{A_j}(s)) ds/(1−s²). By the formula for E|X| used above, M(a) = (1/π)∫_0^∞ S(λa) dλ/λ². Let X = Σ_jκ_{A_j} with independent summands. By (1.3), S(A) = E L(|X|) with

  L(k) = ∫_{−1}^1 (1 − cos πk(1−s)) ds/(1−s²) = ∫_0^{2πk}(1 − cos t)dt/t  (k = 0, 1, 2, …)

(cos πk(1−s) = (−1)^k cos πks is even in s; use 1/(1−s²) = ½(1/(1−s) + 1/(1+s))). So L is increasing.

**Step 4 (change of signs).** *Claim: S(A) ≤ S(|A|), where |A| = (|A_j|)_j.* Let 𝒞 be the set of all mixtures of uniform distributions on integer intervals {α, α+1, …, β} with α + β ≥ 0.

(a) If X has a law in 𝒞, then P(X = k) ≥ P(X = −k) for k ≥ 1. For one interval: if −k ∈ [α,β], then β ≥ −α ≥ k and k > −k ≥ α, so k ∈ [α,β].

(b) 𝒞 is closed under convolution. The convolution of the uniform laws on [α,β] and [α′,β′] is symmetric about (α+β+α′+β′)/2 and unimodal, so its superlevel sets are integer intervals [α″,β″] with α″ + β″ = α+β+α′+β′ ≥ 0, and it is a mixture of the uniform laws on them.

(c) For A ≥ 0 the law of κ_A is in 𝒞. If A = πm, it is the point mass at m ≥ 0. Otherwise the superlevel sets of k ↦ sin²A/(πk−A)² are the sets {k : |πk − A| ≤ r}, which are integer intervals [α,β] (if not empty) with α ≥ (A−r)/π and β > (A+r)/π − 1. So α + β > 2A/π − 1 ≥ −1, that is, α + β ≥ 0. The law is the mixture of the uniform laws on its superlevel sets.

Now split the indices into those with A_j ≥ 0 and those with A_j < 0. By Step 3, S(A) = E L(|X−Y|) and S(|A|) = E L(|X+Y|), where X = Σ_{A_j≥0}κ_{A_j} and Y = Σ_{A_j<0}κ_{|A_j|} are independent, with laws in 𝒞. The function t(k,l) = L(|k+l|) − L(|k−l|) is odd in k and odd in l, and t(k,l) ≥ 0 for k,l ≥ 1. Hence (all sums converge absolutely, since L grows logarithmically and P(|X| > r) = O(1/r))

  S(|A|) − S(A) = Σ_{k,l≥1} (P(X=k) − P(X=−k))(P(Y=l) − P(Y=−l)) t(k,l) ≥ 0. ∎

**Step 5.** By Steps 3 and 4, M(a) = (1/π)∫_0^∞S(λa)dλ/λ² ≤ (1/π)∫_0^∞S(λ|a_1|,…,λ|a_n|)dλ/λ² = M((|a_j|)_j) ≤ κ|a| by Step 2. This proves Proposition A and Theorem 1. ∎

*Remarks.* The constant is optimal (Section 2). The steps were checked numerically (`code_blind_A/check_theorem1.py`, evidence only).

## 2. Theorem 3 from Theorems 1 and 2

**Step 1 (interpolation).** *Claim: for 4 ≤ q < ∞ and every real g, |E g|^q + κ^{4−q}E|Tg|^q ≤ E|g|^q.*  (2.1)

Fix a map a: {−1,1}^n → ℝ^n with |a(x)| = 1, and let Ug = (E g, κ^{−1}⟨a(x),Tg(x)⟩), a linear operator from functions on the cube to functions on the disjoint union of a point of mass 1 and the cube with the measure κ⁴·(uniform probability). Extend U linearly to complex g.
- L^∞ → L^∞: norm ≤ 1 for real g by Theorem 1. Each component of U is an integral operator with a real kernel, for which the norm is the supremum of the L¹ norms of the kernel, for real and for complex g. So the norm is ≤ 1 for complex g.
- L⁴ → L⁴: norm ≤ 1 for real g by Theorem 2, as |⟨a,Tg⟩| ≤ |Tg|. For complex g apply this to Re(e^{iφ}g), note URe(e^{iφ}g) = Re(e^{iφ}Ug), and average over φ, using that the mean of (Re e^{iφ}z)⁴ is (3/8)|z|⁴. So the norm is ≤ 1 for complex g.

By the Riesz–Thorin theorem U has norm ≤ 1 on L^q, 4 ≤ q ≤ ∞. For a given real g take a(x) = Tg(x)/|Tg(x)| (any unit vector if Tg(x) = 0). This is (2.1). (The linearization by a(x) is needed: Theorem 1 with this constant is false for complex g and large n: for a = b + ic with b ⊥ c, |b| = |c| and Σb_j = Σc_j = 0, both spread out, the L¹ norm of the kernel tends to (π/2)(√π/2)|a| > κ|a|.)

**Step 2 (duality).** Let 1 < p ≤ 4/3, q = p/(p−1) ≥ 4, and let f be given. Put g = |f|^{p−1}sgn f, so that fg = |f|^p = |g|^q. Since E(f−E f)(g−E g) = E (f−E f)ΔΔ^{−1}(g−E g) = Σ_jE D_jf·T_jg,

  E|f|^p = E f·E g + E⟨∇f,Tg⟩ ≤ |E f||E g| + E(κ^{(q−4)/q}|∇f|)(κ^{(4−q)/q}|Tg|)
   ≤ (|E f|^p + κ^{p(q−4)/q}E|∇f|^p)^{1/p}(|E g|^q + κ^{4−q}E|Tg|^q)^{1/q} ≤ (|E f|^p + κ^{p(q−4)/q}E|∇f|^p)^{1/p}(E|f|^p)^{1/q}.

As p(q−4)/q = p − 4(p−1) = 4−3p, this is E|f|^p − |E f|^p ≤ κ^{4−3p}E|∇f|^p, with κ^{4−3p} = (π/2)^{(4−3p)/2}. For p = 1 take g = sgn f: E|f| = E f·E g + E⟨∇f,Tg⟩ ≤ |E f| + κE|∇f| by Theorem 1.

**Step 3 (constants).** So c_p ≥ (2/π)^{(4−3p)/2}. The inequality for c_p, applied to f − E f, gives T_p ≥ c_p. The function f = x_1 gives T_p ≤ 1. So c_{4/3} = T_{4/3} = 1.

For p = 1 let h(t) = tanh(t/ε) and f_n(x) = h(S), S = n^{−1/2}Σx_j. Then D_jf_n = ½(h(S) − h(S − 2x_j/√n)) = n^{−1/2}x_jh′(S) + O(n^{−1}) uniformly, so | |∇f_n| − |h′(S)| | = O(n^{−1/2}), and by the central limit theorem E|∇f_n| → E h′(G), E|f_n − E f_n| → E|h(G)|, G standard Gaussian. As ε → 0, E h′(G) → 2/√(2π) and E|h(G)| → 1. So T_1 ≤ √(2/π), and with c_1 ≥ √(2/π), c_1 = T_1 = √(2/π).

For fixed f with f ≠ E f, limsup_{p↓1} c_p ≤ limsup T_p ≤ E|∇f|/E|f − E f|; the infimum over f is T_1. With the lower bound, c_p → √(2/π) as p ↓ 1. ∎

## 3. Theorem 2

For h: {−1,1}^n → ℝ and c ∈ ℝ put u = c + Δh, v_i = D_ih and

  F(h) = E u⁴ − c⁴ − E|∇h|⁴.

With c = E g and h = Δ^{−1}(g − E g) we have u = g and ∇h = Tg, so Theorem 2 says that F(h) ≥ 0 for all n, h, c.

**Step 1 (heat flow).** Let P_t = e^{−tΔ} and G(h) = −(d/dt)F(P_th)|_{t=0}, with c fixed. (Explicitly G = 4E[u³Δu − |∇h|²⟨∇h,∇u⟩]; this is not needed.) *It suffices to prove*

  12F(h) + G(h) ≥ 0 for all n, h, c.  (3.1)

Indeed, let φ(t) = F(P_th). Then φ′(t) = −G(P_th), so (e^{−12t}φ(t))′ = −e^{−12t}(12F + G)(P_th) ≤ 0. As φ is bounded, F(h) = φ(0) ≥ lim_{t→∞}e^{−12t}φ(t) = 0.

**Step 2 (a sum of squares).** Let H_ij = D_iD_jh for i ≠ j and T_ijk = D_iD_jD_kh for distinct i, j, k. Different letters below denote different indices, and every sum runs over all indices different from the fixed ones. Define at each point x:

- α = (cΣ_av_a, Σ_{a≠b}v_av_b);
- for each i: β_i = (cv_i, v_iΣ_av_a, v_iΣ_aH_ia, Σ_av_aH_ia, Σ_aH_ia², cΣ_aH_ia + Σ_{a≠b}v_aH_ib, Σ_{a≠b}H_iaH_ib);
- for each ordered pair i ≠ j: γ_ij = (cH_ij, v_iv_j, H_ij(v_i+v_j), H_ij², H_ijΣ_av_a, H_ijΣ_a(H_ia+H_ja)) and γ′_ij = (H_ij(v_i−v_j), H_ijΣ_a(H_ia−H_ja));
- for each ordered triple (i,j,k) of distinct indices: w_1 = (v_iH_jk, v_iT_ijk, H_ijH_ik), w_2 = (v_jH_ik, v_jT_ijk, H_ijH_jk), w_3 = (v_kH_ij, v_kT_ijk, H_ikH_jk).

**Identity.** For all n, h, c

  12F(h) + G(h) = E[ α·𝐀α + Σ_iβ_i·𝐁β_i + Σ_{(i,j)}(γ_ij·𝐂γ_ij + γ′_ij·𝐄γ′_ij) + Σ_{(i,j,k)}( Σ_lw_l·𝐃w_l + Σ_{l≠m}w_l·𝐎w_m ) ],  (3.2)

with the symmetric rational matrices

```
A = [ 15   3  ]     E = [ 271/48  19/3 ]     D = [ 31/6  -5/2   0    ]     O = [ -91/48   0     0   ]
    [ 3    2/3]         [ 19/3    15/2 ]         [ -5/2  20/9   0    ]         [   0     5/4    0   ]
                                                 [  0     0    47/18 ]         [   0      0   -5/4  ]

B = [  69   39   -31    76    -52    26   -15   ]     C = [  29    8     0     0      22    -10   ]
    [  39  167/6 -22    52    -36    18   -10   ]         [   8   17/6   0     0     15/2    -3   ]
    [ -31  -22   61/3  -41     30   -14   26/3  ]         [   0    0    17     0       0    15/2  ]
    [  76   52   -41  787/8   -68    34   -19   ]         [   0    0     0   283/24    0      0   ]
    [ -52  -36    30   -68   119/2  -23    15   ]         [  22   15/2   0     0      22     -9   ]
    [  26   18   -14    34    -23    12    -7   ]         [ -10   -3   15/2    0      -9    15/2  ]
    [ -15  -10   26/3  -19     15    -7     6   ]
```

**Step 3 (positivity).** 𝐀, 𝐁, 𝐂, 𝐄, 𝐃+2𝐎 and 𝐃−𝐎 are positive definite. All pivots of the exact LDL^T decompositions are positive rationals (listed in `verify_theorem2.out`). With W = w_1+w_2+w_3,

  Σ_lw_l·𝐃w_l + Σ_{l≠m}w_l·𝐎w_m = ⅓W·(𝐃+2𝐎)W + Σ_l(w_l − W/3)·(𝐃−𝐎)(w_l − W/3),

so the right-hand side of (3.2) is nonnegative. This is (3.1), and Theorem 2 follows from (3.2).

**Step 4 (proof of the identity; reduction to n = 5).** Write h = Σ_Az_Aw_A over A ≠ ∅ (the mean of h plays no role) and z_∅ = c. Both sides of (3.2) are quartic forms in z. For a quadruple (A_1,…,A_4) of subsets of [n], E w_{A_1}w_{A_2}w_{A_3}w_{A_4} = 1 if A_1△A_2△A_3△A_4 = ∅ and 0 otherwise. Fix which of the four factors are c; the other sets are nonempty. Every i ∈ [n] lies in an even number of the A_l. So the position of the sets is described by the numbers of elements in all four sets, in exactly two given sets (six numbers), and in none; call the first seven numbers the *counts* (if some factors are c, some counts are 0 by definition).

- *Left side.* The flow multiplies the coefficient of z_{A_1}⋯z_{A_4} by e^{−tσ}, σ = Σ_l|A_l|. So the coefficient (before symmetrization over the order of the four sets) is (12+σ)(Π_l|A_l| − |A_1∩A_2||A_3∩A_4|), where |A_l| is replaced by 1 for a factor c, the second product is absent if a factor c occurs, and the term c⁴ cancels. The sizes are linear in the counts, so this is a polynomial of degree ≤ 5 in the counts.
- *Right side.* D_Sw_A = w_A if S ⊂ A, and 0 otherwise. Each product of two entries of the vectors above is a sum, over tuples of indices, of products of four factors c, v, H, T. Splitting the sums according to coincidences of the summation indices of the two entries gives sums over tuples of at most 5 *distinct* indices (one fixed index and two summation indices in each of the two entries of β_i; at most 4 indices for α and γ; 3 for the w_l). Each index occurs in some D_S, so it has to lie in at least one of the sets and is of one of the seven kinds. The number of tuples of distinct indices satisfying prescribed inclusions is therefore a sum of products of falling factorials of the counts, a polynomial of degree ≤ 5.

Two polynomials of degree ≤ 5 in seven (or fewer) variables are equal if they agree at all points with nonnegative integer coordinates of sum ≤ 5. All these points occur for subsets of [5]. At points where one of the sets different from c would be empty, both polynomials vanish (each D_S with S ≠ ∅ needs an element; Π|A_l| = 0 and |A_1∩A_2||A_3∩A_4| = 0). Hence **(3.2) for n = 5 implies (3.2) for all n.**

For n = 5, (3.2) is a finite identity between two quartic forms in 32 variables with rational coefficients. The program `code_blind_A/verify_theorem2.py` compares, for all 1768 multisets {A_1,…,A_4} ⊂ 2^{[5]} with A_1△A_2△A_3△A_4 = ∅, the coefficients of both sides, symmetrized over the 24 orders. It works in integers (all matrices are multiplied by 144). All coefficients agree. The same program checks Step 3 with exact fractions. ∎

*Cross-checks (not needed for the proof).* The exact comparison was also made for n = 1, …, 4 and 6 (12496 coefficients). The identity in the form (3.2) was evaluated pointwise in floating point for random h and n ≤ 7 (`sanity_theorem2.py`). Equality in Theorem 2 holds for constants and for g = ±t x_i; for g = t x_i all vectors in (3.2) vanish.

*How the identity was found (not part of the proof).* By a small semidefinite program for forms with few indices, followed by rounding. Numerically, there is no such certificate with at most 4 indices without the term G, and every factor between 7 and 20 in place of 12 works. (Neither statement is used.)

## 4. Tests of the statements

- Theorem 1 with n = 1: |Tg| ≤ max|g|; the kernel norm M(a) for a = e_1 is 1 < κ. For a = (1,1)/√2 it is 3/(2√2) = 1.0607, for a = (1,−1)/√2 it is 1/√2. Random a with n = 6 give at most 1.12. The constant κ cannot be improved: a smaller one would give c_1 > √(2/π) by Section 2, Step 2, against Section 2, Step 3.
- The kernel estimate is false for fixed s (for s = 0 and a = e_1 one has E_0|⟨a,ξ⟩| = 1 > √(2/π)); the integration over s is essential.
- The statement for the L⁴ norm is not a consequence of interpolation between L² (norm 1) and L^∞ (norm κ), which gives only the constant κ^{1/2} > 1 at L⁴. So Theorem 2 needs its own proof.
- Theorem 3 at p = 4/3 and f = x_1: equality. Theorem 3 at p = 1: the constant is attained asymptotically by f = h(n^{−1/2}Σx_j).

## 5. Literature (searched 01:24–01:27 PT, after Sections 1–4 were on file)

- **Theorem 1 and c_1 = T_1 = √(2/π): known, in two preprints (not refereed, as far as we can see).** B.-X. Han, Y.-H. Wang, arXiv:2611.09620 (Theorem 1.1, Corollary 6.1), and T. S. Tomar, *The L¹ Poincaré constant of the Hamming cube*, preprint of 12 November 2026, doi:10.5281/zenodo.23715900 (abstract; its result is also stated to be formalized). By their own descriptions both use the mechanism of Section 1: an exact formula for coefficients of one sign, and a comparison of signs through the distributions sin²A/(πk−A)². Section 1 was found independently, but it should not be called new. The question was asked by Ivanisvili, Li, van Handel and Volberg, arXiv:1811.05584.
- **Theorem 2 and Theorem 3 for 1 < p ≤ 4/3, in particular c_{4/3} = T_{4/3} = 1: not found.** Ivanisvili, Nazarov and Volberg, arXiv:1706.01930, Section 3.5, define c_p for real-valued f. Their Theorem 1.1 gives c_p ≥ s^p, s the smallest positive zero of ₁F₁(−p′/2; 1/2; x²/2), p′ = p/(p−1); for p = 4/3 this is (3−√6)^{2/3} ≈ 0.672 < 1. Durcik, Ivanisvili and Roos, arXiv:2407.12674, Section 1.5, write that the best L^p constant (for the norms, complex-valued f) is unknown except for p = 2; they obtain the constant 1 for Boolean-valued f. Recent work on ∇Δ^{−1/p} in L^p (arXiv:2609.03993, 2609.09040) and on the Riesz transforms for p ≥ 2 (arXiv:2606.20289) has no sharp constants. This was a short search, not a complete one.

## 6. Disclosure

Files read in the repository: `blind_statements_A.md` only (and the rules file outside the repository). The names of the files in the target folder were displayed twice by a directory listing; none of these files was opened. Sections 1–4 were on file before any literature search. In the first search (01:24 PT) the result list contained one entry from a personal page connected with this project, on the sharp L¹ inequality, with about two lines of text (the statement of the L¹ inequality). It was not opened, and nothing was changed because of it.

Finished 22 December 2026, about 01:30 PT.
