Curated by Paata Ivanisvili

# Blind reconstruction (level 1), statements A: Zygmund-type inequalities for unions of arcs and for spectra in an interval (N133)

Tuesday 22 December 2026. Read: `blind_statements_A.md` only. No other file of the target, no sheet, no git history was opened. No literature search yet (it will be done after the proofs, and recorded in Section 6).

## 0. Verdict table

| Claim | Verdict | Remark |
|---|---|---|
| (a) unions of K arcs, log C(E,Λ) ≤ C (R/|E|) log(2K) | **NOT RECONSTRUCTED** | proved in ranges; reduced to a Remez-type inequality on a space of dimension ≤ 4R/|E| (Section 3) |
| (b) Λ in an interval of length N, log C(E,Λ) ≤ C (R/|E|) log(2N) | **NOT RECONSTRUCTED** | proved for N ≤ R/(|E| log(2A/|E|))² and for large |E|; same reduction (Section 3) |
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

## 3. Claims (a) and (b): what is proved here, and the missing step

I could not reconstruct complete proofs of (a) and (b), and I found no counterexample. This section states exactly what is proved, isolates the missing step, and records why the natural decomposition argument fails.

Throughout ν = |E|, R = R(Λ), and f = Σ_{λ∈Λ} c_λ e(λt), so that |f|² = Σ_r a_r e(rt) with a_r = Σ_{λ−λ′=r} c_λ c̄_{λ′}. By Cauchy–Schwarz over the at most R representations of r,

(3.1) Σ_{r≠0} |a_r|² ≤ R Σ_{λ≠λ′} |c_λ|²|c_{λ′}|² ≤ R‖f‖⁴.

**Lemma 3.1 (large sets).** ∫_E|f|² ≥ (ν − √(Rν(1−ν)))‖f‖². So if ν ≥ 4R/(4R+1), then C(E,Λ) ≤ 2/ν, and (a), (b) hold there with constants independent of K and N.
*Proof.* ∫_E|f|² = ν‖f‖² + Σ_{r≠0} a_r ∫_E e(rt)dt, and |Σ_{r≠0}…| ≤ √R‖f‖²(Σ_{r≠0}|1̂_E(r)|²)^{1/2} = √R‖f‖²(ν−ν²)^{1/2} by (3.1) and Parseval. If 4R(1−ν) ≤ ν, the right side is ≤ ν‖f‖²/2. ∎

**Lemma 3.2 (few bad directions; any measurable E).** Let G = P_Λ1_EP_Λ on L²_Λ. Then G − νI is a Hilbert–Schmidt operator with ‖G−νI‖²_HS ≤ Rν(1−ν). Hence G has at most 4R(1−ν)/ν eigenvalues below ν/2 (with multiplicity); the corresponding spectral subspace W ⊂ L²_Λ has dim W ≤ 4R/|E|, ∫_E|f|² ≥ (ν/2)‖f‖² for f ⊥ W, and

C(E,Λ) = max{ sup_{f⊥W} ‖f‖²/∫_E|f|², sup_{w∈W} ‖w‖²/∫_E|w|² } ≤ max{ 2/ν, sup_{0≠w∈W} ‖w‖²/∫_E|w|² }.

*Proof.* In the basis (e(λt)) the matrix of G−νI has zero diagonal and entries ∫_E e((λ′−λ)t)dt for λ ≠ λ′; each value r = λ′−λ occurs at most R times, so the Hilbert–Schmidt norm squared is ≤ R Σ_{r≠0}|1̂_E(r)|² = R(ν−ν²). An eigenvalue of G below ν/2 is an eigenvalue of G−νI below −ν/2, and Σβ_i² ≥ m(ν/2)² for m such eigenvalues. G commutes with its spectral projection, so W and W^⊥ are G-orthogonal and ∫_E|f|² = ⟨Gf,f⟩ splits. ∎

So both claims are equivalent, up to the factor 2/ν, to a Remez-type inequality on a space of dimension at most 4R/|E|:

(3.2) ∫_E|w|² ≥ exp(−C(R/|E|)·log(2K)) ‖w‖² for all w ∈ W (resp. with log(2N)).

This is exactly the shape of the Turán–Nazarov lemma with n−1 replaced by dim W and A|I|/|F| replaced by a constant multiple of K (resp. N). **The missing step is (3.2)**: W is spanned by eigenfunctions, not by few exponentials, so the Turán–Nazarov lemma does not apply to it, and I did not find a substitute.

**Lemma 3.3 (L² form of the Turán–Nazarov lemma).** If Λ is finite with n elements, then ‖f‖² ≤ (2/ν)(2A/ν)^{2(n−1)} ∫_E|f|², so log C(E,Λ) ≤ 2(n−1)log(2A/ν)+log(2/ν).
*Proof.* Let F = {t ∈ E : |f(t)|² ≤ (2/ν)∫_E|f|²}. By Chebyshev |E∖F| ≤ ν/2, so |F| ≥ ν/2. The Turán–Nazarov lemma on I = [0,1) gives sup_𝕋|f| ≤ (2A/ν)^{n−1} sup_F|f|, and ‖f‖ ≤ sup|f|. ∎

**Consequences.** (i) If Λ lies in an interval of length N, then n(n−1) ≤ 2RN (differences r with 1 ≤ |r| ≤ N, each represented ≤ R times), so n ≤ 1+√(2RN) and log C(E,Λ) ≤ 2√(2RN)·log(2A/ν)+log(2/ν). This proves (b) in every case in which √(2RN)·log(2A/ν) ≤ C₀(R/ν)·log(2N), for example for N ≤ R/(ν log(2A/ν))². In that range Turán alone is stronger than (b). (ii) In the same way (a) holds for finite Λ with at most 1+C₀(R/ν)log(2K)/log(2A/ν) elements. For large or infinite Λ, Lemma 3.3 gives nothing, and one has to use (3.1).

**Lemma 3.4 (determinants).** For finite Λ with n ≥ 2 elements let D = det(∫_E e((λ′−λ)t)dt / ν)_{λ,λ′∈Λ}. Then C(E,Λ) ≤ e/(νD).
*Proof.* The matrix G/ν has trace n and positive eigenvalues μ₁ ≤ … ≤ μ_n. By AM–GM Π_{i≥2}μ_i ≤ (n/(n−1))^{n−1} < e, so μ₁ ≥ D/e. ∎
This is not sharp when many eigenvalues are small at the same time. For Λ = {0,…,m} and an arc of length ν with mν small, D is about ν^{m(m+1)}, whereas log C(E,Λ) is about 2m log(1/ν).

**Why the decomposition into close and isolated frequencies does not finish the proof.** For L > 0 call λ ∈ Λ *close* if 0 < |λ−λ′| ≤ L for some λ′ ∈ Λ; there are at most 4RL close frequencies, because at most 2RL ordered pairs have difference in [−L,L]∖{0}. For an arc E and L = A₀/ν the isolated frequencies form a Riesz sequence on E (with a smooth weight supported in E), and the close ones are only O(R/ν) many. That is the right count, and with bounded ratios |I|/|F| in the Turán–Nazarov lemma, applied over dyadic scales from ν to 1, it would give exactly C·R/ν. But the coupling between the two groups on E is only small like a power of 1/A₀ (or like exp(−c√A₀) with Gevrey weights), while the close group can be exponentially ill-conditioned: its smallest Gram eigenvalue on E can be e^{−cR/ν}, as in Section 2. To make the coupling smaller than that, L must grow, and then the number 4RL of close frequencies grows as well. This circle is what (3.2) would have to break. For general measurable E the isolated frequencies are not even nearly orthogonal on E, so the scale L would depend on the fine structure of E; this is where K or N enters.

## 4. Numerical evidence for the case of an arc (evidence only, not used in any proof)

Smallest eigenvalues of the Gram matrices (sin πν(λ−λ′)/π(λ−λ′)), computed in high precision; R(Λ) = 1 throughout. Scripts were run outside the repository.

| Λ | 1/ν | largest ν·log C over the sizes tried |
|---|---|---|
| Erdős–Turán sets A_p (n ≤ 32) | 10, 20, 40, 80, 160 | 0.36, 0.41, 0.42, 0.42, 0.43 |
| optimal Golomb rulers, n = 8,…,16 | 40, 80 | 0.97, 0.84 |
| greedy search: start {0,1,4}, add the integer in a window that increases C most, keep R = 1 | 20, 40 | 1.63, 1.47 |

In the greedy search ν·log C saturates: after about 15 to 20 points, further points far away change it by less than 0.01. So the numerics agree with (a) for K = 1 and R = 1, and show no growth like log(1/ν). I did not test K ≥ 2 or R ≥ 2 numerically.

## 5. Is the factor log(2K) needed?

No answer. Two observations: (i) If E is a union of K equally spaced arcs of length ν/K and Λ ⊂ Kℤ, then t ↦ Kt reduces the problem to a single arc of length ν with the set Λ/K, whose R is the same. So this family gives no lower bound beyond R/ν. (ii) By Lemma 3.2 the number of bad directions is at most 4R/|E| for every measurable E, whatever K is; K can only enter through the size of the smallest eigenvalues on W.

## 6. Summary of the verdicts

| Claim | Verdict | What is proved |
|---|---|---|
| (a) | **NOT RECONSTRUCTED** (no counterexample) | true for |E| ≥ 4R/(4R+1) (Lemma 3.1), and for finite Λ with at most 1+C₀(R/|E|)log(2K)/log(2A/|E|) elements (Lemma 3.3); in general reduced to (3.2) on a space of dimension ≤ 4R/|E| |
| (b) | **NOT RECONSTRUCTED** (no counterexample) | true for |E| ≥ 4R/(4R+1), and for N ≤ R/(|E| log(2A/|E|))² (Lemma 3.3 with n ≤ 1+√(2RN)); in general reduced to (3.2) |
| (c) | **VALID** | Theorem 2.1, complete proof, with c = 1/400 for ν ≤ 1/2000 |

## 7. Literature

Not searched yet.
