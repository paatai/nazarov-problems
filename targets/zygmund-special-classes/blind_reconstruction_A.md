Curated by Paata Ivanisvili

# Blind reconstruction (level 1), statements A: Zygmund-type inequalities for unions of arcs and for spectra in an interval (N133)

Version 1 (first save), Tuesday 22 December 2026, 02:55 PT. Read: `blind_statements_A.md` only. No other file of the target, no sheet, no git history was opened. No literature search yet (it will be done after the proofs, and recorded in Section 6).

## 0. Verdict table

| Claim | Verdict | Remark |
|---|---|---|
| (a) unions of K arcs, log C(E,Λ) ≤ C (R/|E|) log(2K) | **in progress** | see Section 3 |
| (b) Λ in an interval of length N, log C(E,Λ) ≤ C (R/|E|) log(2N) | **in progress** | see Section 3 |
| (c) K = 1, R = 1: log C ≥ c/ν for suitable arcs and Λ | **VALID**, complete proof | Section 2: Sidon set of size n ≈ 1/(505ν) in [0, 8n²], and a combination with n−1 vanishing moments |

## 1. Conventions and checks of the definitions

e(x) = e^{2πix}; ‖f‖² = ∫_𝕋|f|² = Σ|c_λ|² for f = Σ_{λ∈Λ} c_λ e(λt). For finite or infinite Λ, C(E,Λ)^{-1} = inf{∫_E|f|² : f ∈ L²_Λ, ‖f‖ = 1}; this infimum is the bottom of the spectrum of the positive operator G = P_Λ 1_E P_Λ on L²_Λ, whose matrix is (∫_E e((λ′−λ)t)dt)_{λ,λ′}. Finite trigonometric polynomials with spectrum in Λ are dense in L²_Λ, so C(E,Λ) = sup C(E,Λ′) over finite subsets Λ′ of Λ.

Trivial cases: |E| = 1 gives C = 1. If Λ has two elements a, b, then |f|² = |c_a|²+|c_b|²+2Re(c_a c̄_b e((a−b)t)); f may vanish at |a−b| points, and on an arc of length ν around such a point ∫_E|f|² ~ ν³, so C ~ ν^{−3}; the claims allow this, since log(1/ν) ≤ 1/ν and R = 1.

R(Λ) = 1 means that Λ is a Sidon set in the difference form: all differences λ−λ′ with λ ≠ λ′ are distinct.

## 2. Claim (c): proof

**Theorem 2.1.** For 0 < ν ≤ 1/2000 let E = [−ν/2, ν/2] (an arc with |E| = ν). There is a finite set Λ ⊂ ℤ with R(Λ) = 1 such that log C(E,Λ) ≥ 1/(400ν).

*Step 1: a dense Sidon set.* For an odd prime p let A_p = {2pk + (k² mod p) : k = 0,…,p−1}, where (m mod p) ∈ {0,…,p−1}. Then A_p ⊂ [0, 2p²) and A_p has p elements. All sums a+b (a,b ∈ A_p, unordered) are distinct: if 2pk₁+r₁+2pk₂+r₂ = 2pk₃+r₃+2pk₄+r₄ with r_i = k_i² mod p, then r₁+r₂ ≡ r₃+r₄ (mod 2p) and |r₁+r₂−r₃−r₄| < 2p, so r₁+r₂ = r₃+r₄ and k₁+k₂ = k₃+k₄ =: s. Modulo p, k₁²+k₂² ≡ k₃²+k₄², hence 2k₁k₂ = s²−(k₁²+k₂²) ≡ 2k₃k₄, and since p is odd, k₁k₂ ≡ k₃k₄. So {k₁,k₂} and {k₃,k₄} are the root multisets of the same quadratic x²−sx+k₁k₂ over 𝔽_p; they coincide mod p, hence as sets of integers in [0,p−1]. Now if a−b = c−d with a ≠ b and a,b,c,d ∈ A_p, then a+d = b+c, so {a,d} = {b,c}; a ≠ b forces a = c, b = d. So all differences of distinct elements are distinct. Every subset of A_p with at least two elements therefore has R = 1.

For n ≥ 3 let p be a prime with n ≤ p < 2n (Bertrand; p is odd). Any n-element subset Λ = {λ₁,…,λ_n} of A_p satisfies R(Λ) = 1 and Λ ⊂ [0, 8n²).

*Step 2: a combination with vanishing moments.* The n−1 homogeneous linear conditions Σ_k c_k λ_k^j = 0, j = 0,…,n−2, in n unknowns have a non-trivial solution; normalize Σ|c_k|² = 1. Put f(t) = Σ_k c_k e(λ_k t). Then ‖f‖ = 1 (the λ_k are distinct integers). For |t| ≤ ν/2, expanding e(λ_k t) = Σ_j (2πiλ_k t)^j/j! (absolutely convergent) and using the moment conditions,

|f(t)| = |Σ_{j≥n−1} (2πit)^j/j! · Σ_k c_kλ_k^j| ≤ Σ_{j≥n−1} (2π|t|)^j (8n²)^j/j! · Σ_k|c_k| ≤ √n Σ_{j≥n−1} x^j/j!,  x := 8πνn².

*Step 3: choice of n.* Let n = ⌊1/(8πe³ν)⌋; for ν ≤ 1/2000 we have n ≥ 3, and x ≤ n/e³. For j ≥ n−1, j!/(n−1)! ≥ n^{j−n+1}, so Σ_{j≥n−1} x^j/j! ≤ (x^{n−1}/(n−1)!) Σ_{i≥0}(x/n)^i ≤ 2x^{n−1}/(n−1)! ≤ 2(ex/(n−1))^{n−1} ≤ 2(2e^{−2})^{n−1}, because m! ≥ (m/e)^m and n/(n−1) ≤ 2. Hence |f| ≤ 2√n(2e^{−2})^{n−1} on E and

∫_E|f|² ≤ 4νn(4e^{−4})^{n−1}.

Since 4νn ≤ 4/(8πe³) < 1 and −log(4e^{−4}) = 4−2log2 > 2.6, C(E,Λ) ≥ 1/∫_E|f|² ≥ e^{2.6(n−1)}, and 2.6(n−1) ≥ 2.6(1/(8πe³ν)−2) ≥ 1/(400ν) for ν ≤ 1/2000 (8πe³ = 504.8…). ∎

So for R = 1 and K = 1 the bound (R/|E|)·log(2K) in (a) cannot be improved except for the constant, if (a) holds. The proof also shows where the number 1/ν comes from: a Sidon set of n points fits into [0, 8n²], and n−1 vanishing moments make f small on an arc as long as the arc length times n² is a small multiple of n.

## 3. Claims (a) and (b)

(in progress)

## 4. General facts used or found

(in progress)

## 5. Is the factor log(2K) needed?

(in progress)

## 6. Literature

Not searched yet.
