Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): lacunary series and the power of the logarithm

Statements file: `targets/hadamard-log-power/blind_statements_A.md` (only file of the folder read; read at 01:02 PT, Tuesday 22 December 2026).
Started 01:02 PT. **First version** (work in progress).

## Verdict table (first version)

| Claim | Verdict so far |
|---|---|
| Theorem 1, E an arc, or a finite union of arcs of length ≥ |E|^C | proved here (Section 2) |
| Theorem 1, E an arbitrary measurable set | NOT YET RECONSTRUCTED; equivalent to a small-ball estimate (Section 3) |
| Corollary 2 | VALID, given Theorem 1 (Section 4) |
| Remark 3 | VALID (Section 5) |
| Proposition 4 | not yet; what is proved so far is in Section 6 |

Notation: L = log(2/|E|), ‖·‖ = ‖·‖_{L²(T)}, X = {f ∈ L²(T) : spec f ⊂ Λ₀}. C, c depend on q only and may change. If f = Σ_{n∈Λ₀} c_n e_n then ‖f‖² = Σ|c_n|².

## 1. Facts used

(F1) *Turán–Nazarov inequality* (statements file): sup_I|p| ≤ (C|I|/|E|)^{n−1} sup_E|p| for p(t) = Σ_{k=1}^n c_k e^{iλ_kt}, λ_k real, E ⊂ I measurable. L² form: with E' = {t ∈ E : |p(t)|² ≤ 2|E|^{−1}∫_E|p|²}, |E'| ≥ |E|/2, so
 sup_I|p|² ≤ 2(2C|I|/|E|)^{2(n−1)} |E|^{−1}∫_E|p|².  (1.1)
(F2) *Representations of differences.* There is R = R(q) such that every integer d ≠ 0 has at most R representations d = n − m with n, m ∈ Λ₀. (Proof: if n > m > 0 then d ≥ (1−1/q)n, so n ∈ [d, dq/(q−1)]; if n > 0 > m then max(n,|m|) ∈ [d/2,d]; similarly for negative elements; and at most 2 representations involve 0. Each of these ranges contains at most 1 + log_q(range ratio) elements of Λ₀.) Moreover, if |n| ≤ N < |n'|, n, n' ∈ Λ₀ and n' ≠ −n... then |n − n'| ≥ (1−1/q)|n'|.

## 2. Theorem 1 for sets that are unions of not too short arcs

**Proposition 2.1.** Let E be a disjoint union of finitely many arcs of length ≥ ℓ, |E| = δ, and Λ := log(2/ℓ). Then for all f ∈ X
 ∫_T|f|² ≤ exp(C(q)·L·(L+Λ)) ∫_E|f|².
In particular Theorem 1 holds for every E that contains an arc of length ≥ |E|^{C₁} (constant C(q)(1+C₁)²), e.g. for every arc.

*Proof.* We may assume that every arc has length in [ℓ,2ℓ) (cut the longer ones). Let J₁,…,J_M be the arcs, centred at θ_i, |J_i| = 2h_i, h_i ∈ [ℓ/2,ℓ).
*The weight.* Let r ∈ N and let ψ_i be the r-fold convolution of the probability density on [−h_i/(4r),h_i/(4r)] that is constant; ψ_i ≥ 0 is supported in [−h_i/4,h_i/4]. Put w_i = 1_{[θ_i−3h_i/4,θ_i+3h_i/4]}*ψ_i and w = Σ_iw_i. Then 0 ≤ w ≤ 1_E, w = 1 on J_i' := [θ_i−h_i/2,θ_i+h_i/2], ŵ(0) ≥ δ/2, and since |sin x/x| ≤ min(1,1/|x|), for |m| ≥ D := 8r/ℓ (so that 2π(h_i/(4r))|m| ≥ 2π)
 |ŵ(m)| ≤ Σ_i(1/(π|m|))·(2π)^{−r} ≤ (2ℓ)^{−1}2^{−r}|m|^{−1}.  (2.1)
(M ≤ 1/ℓ.)
*Splitting.* Let N = ⌈Dq/(q−1)⌉, P = Σ_{n∈Λ₀,|n|≤N}c_ne_n, h = f−P. If n, n' ∈ Λ₀, n ≠ n', and max(|n|,|n'|) > N, then |n−n'| ≥ (1−1/q)N ≥ D: for elements of the same sign |n| ≤ |n'|/q if |n| < |n'|; for opposite signs |n−n'| = |n|+|n'|; and if one of them is 0 this is trivial. So by (F2) and (2.1) the matrices W = (ŵ(n'−n))_{n≠n',|n|,|n'|>N} and W' = (ŵ(n'−n))_{|n|≤N<|n'|} satisfy
 ‖W‖²_{HS}, ‖W'‖²_{HS} ≤ RΣ_{|d|≥D}|ŵ(d)|² ≤ Rℓ^{−2}4^{−r}Σ_{d≥D}d^{−2} ≤ Rℓ^{−1}4^{−r} =: κ².
Hence ∫w|h|² ≥ ŵ(0)‖h‖²−κ‖h‖² and |∫wPh̄| ≤ κ‖P‖‖h‖.
*The low part.* P has at most M_P := 2(1+log_qN)+1 terms. By (1.1) with I = [θ_1−1/2,θ_1+1/2] (an interval of length 1) and the set ∪_iJ_i' of measure ≥ δ/2,
 ∫w|P|² ≥ ∫_{∪J_i'}|P|² ≥ (δ/4)(4C/δ)^{−2M_P}sup_T|P|² ≥ ε‖P‖², ε := exp(−C'(1+M_P)L).
*Conclusion.* Since ∫w|f|² = ∫w|P|²+∫w|h|²+2Re∫wPh̄, if κ ≤ δ/8 and 2κ² ≤ εδ/8 we get
 ∫_E|f|² ≥ ∫w|f|² ≥ ε‖P‖²+(3δ/8)‖h‖²−2κ‖P‖‖h‖ ≥ (ε/2)‖P‖²+(δ/8)‖h‖² ≥ min(ε/2,δ/8)‖f‖².
Now M_P ≤ C(q)(Λ+log r), so ε ≥ exp(−C(q)(Λ+log r)L), and 4^{−r}R/ℓ ≤ εδ/16 holds for r = ⌈C''(q)L(L+Λ)⌉ if C''(q) is large (then log r ≤ C(q)(L+Λ) and ε ≥ exp(−C(q)L(L+Λ))). ∎

*Remark.* For E a union of arcs of length ≥ ℓ the loss is exp(−CL(L+log(1/ℓ))): it is of the right order if ℓ ≥ |E|^{C₁}, but for very short arcs the number of frequencies |n| ≤ 1/ℓ that must be treated by the Turán inequality is too large. This is the difficulty for general E.

## 3. Theorem 1 is equivalent to a small-ball estimate

Let m_f(t) = |{θ : |f(θ)| < t‖f‖}|. Theorem 1 holds for all measurable E if and only if m_f(t) ≤ C₁exp(−c₁(log(1/t))^{1/2}) for all f ∈ X∖{0}, 0 < t ≤ 1, with C₁, c₁ > 0 depending on q only.
*Proof.* (⇒) Let ‖f‖ = 1 and E = {|f| < t}, |E| > 0. Theorem 1 gives 1 ≤ exp(CL²)t²|E| ≤ exp(CL²)t², so L ≥ (2log(1/t)/C)^{1/2}.
(⇐) Let ‖f‖ = 1, η = |E|^{−1}∫_E|f|². Then |{θ∈E : |f|² ≥ 2η}| ≤ |E|/2, so |{|f| < (2η)^{1/2}}| ≥ |E|/2. If 2η ≥ 1 there is nothing to prove; otherwise |E|/2 ≤ C₁exp(−c₁(½log(1/(2η)))^{1/2}), so log(1/(2η)) ≤ 2c₁^{−2}log²(2C₁/|E|), and η ≥ ½exp(−CL²). ∎
So it is enough to consider the sublevel sets of f itself.

## 4. Corollary 2 (given Theorem 1)

Let ‖f‖ = 1. By Section 3, |{log(1/|f|) > s}| ≤ 2exp(−c s^{1/2}) for s ≥ 0, c = (2/C(q))^{1/2} (this also shows f ≠ 0 a.e.). So for p ≥ 1
 ∫(log^+(1/|f|))^p = ∫_0^∞ps^{p−1}|{log(1/|f|) > s}|ds ≤ 2p∫_0^∞s^{p−1}e^{−c√s}ds = 4p Γ(2p)c^{−2p} = 2Γ(2p+1)c^{−2p} ≤ 2(2p/c)^{2p}.
For y = log x ≥ 0, y^p ≤ (p/(2e))^pe^{2y}; so ∫(log^+|f|)^p ≤ (p/(2e))^p∫|f|² ≤ p^{2p}. Hence ∫|log|f||^p ≤ 2(2p/c)^{2p}+p^{2p} ≤ (C'(q)p)^{2p}. ∎

## 5. Remark 3 (the power 2 is necessary, for arcs)

Let K ≥ 2, x_j = 2^j (1 ≤ j ≤ K), a_j = ∏_{l≠j}(x_j−x_l)^{−1}, f(θ) = Σ_{j=1}^Ka_je(2^jθ); spec f ⊂ {2^k : k ≥ 1}. For r ≥ 0, Σ_ja_jx_j^r equals 0 if r ≤ K−2 and h_{r−K+1}(x₁,…,x_K) if r ≥ K−1 (divided differences of x^r; h_s is the complete homogeneous symmetric polynomial), and h_s ≤ binom(s+K−1,K−1)2^{Ks}. So for |θ| ≤ 2^{−K}
 |f(θ)| = |Σ_{r≥K−1}(2πiθ)^r h_{r−K+1}(x)/r!| ≤ 2^{−K(K−1)}Σ_{r≥K−1}(2π)^r binom(r,K−1)/r! = 2^{−K(K−1)}(2π)^{K−1}e^{2π}/(K−1)!.
On the other hand ‖f‖ ≥ |a₁| = ∏_{l=2}^K(2^l−2)^{−1} ≥ 2^{−(K(K+1)/2−1)}. For the arc E = [−2^{−K},2^{−K}], |E| = 2^{1−K}, log(2/|E|) = K log 2, and
 ∫_E|f|² / ∫_T|f|² ≤ 2^{1−K}·2^{−2K(K−1)}(2π)^{2K−2}e^{4π}((K−1)!)^{−2}·2^{K(K+1)−2} = 2^{−K²+2K−1}(2π)^{2K−2}e^{4π}((K−1)!)^{−2} ≤ 2^{−K²/2}
for K ≥ K₀. So if ∫_T|f|² ≤ exp(C log^κ(2/|E|))∫_E|f|² held for all arcs, then K²/2·log 2 ≤ C(K log 2)^κ for all K ≥ K₀, and κ ≥ 2. ∎

## 6. Proposition 4: what is proved so far

Let A be the compression of multiplication by 1_E to X: ⟨Af,f⟩ = ∫_E|f|². In the basis (e_n)_{n∈Λ₀} its matrix is (\hat 1_E(n−m)). A − |E|·Id is Hilbert–Schmidt: by (F2) its HS norm squared is ≤ RΣ_{d≠0}|\hat 1_E(d)|² ≤ R|E|. So below |E| the spectrum of A consists of eigenvalues, and V := the span of the eigenvectors with eigenvalues < |E|/2 is finite-dimensional, with ∫_E|g|² ≥ ½|E|‖g‖² for g ⊥ V, and dim V ≤ 4R/|E|. The claim is dim V ≤ D log(2/|E|). (In progress: a bound by a power of the logarithm follows from the Λ(p) property of the difference set Λ₀ − Λ₀ with a constant that is polynomial in p.)

## 7. Numerical tests (evidence only)

`code_blind_B/product_sets.py` (120 digits): Λ₀ = {2^k : 1 ≤ k ≤ K}, E = {θ : the binary digits ω_p of θ are 0 for p ∈ P}, |E| = 2^{−|P|}. The smallest eigenvalue λ of the Gram matrix (∫_E e_{n−m}) satisfies −log(λ/|E|)/L² ≈ 1.18 for an arc of length 2^{−8}, 1.52 for the union of 16 arcs of length 2^{−12} at the points j/16 (this is an arc in the variable 16θ), 0.52 for two separated runs of 4 constrained digits, and it tends to 0 when the constrained digits are pairwise non-adjacent. So the loss looks like exp(−c Σ(length of a run)²), and consecutive constrained scales (arcs) are the worst case.
`code_blind_B/search_worst_set.py` (double precision): alternating minimisation over sets E that are unions of 2^{J−m} dyadic intervals of length 2^{−J} (J ≤ 10, m ≤ 4), started from arcs, periodic arrangements and random sets, found no set with −log(λ/|E|)/L² > 1.31; the worst sets found are periodic arrangements of arcs. No indication of a counterexample to Theorem 1.

## 8. Level 2 (hints opened at 03:02:08 PT)

At 03:02 PT (two hours after the start) the case of arbitrary measurable E was still open, and `targets/hadamard-log-power/blind_hints.md` was opened (03:02:08 PT). It states three lemmas (A = Proposition 4, B, C), a step, and the order of the argument, without proofs. Everything below is my own proof of those statements, except where it says otherwise. Result: **Theorem 1 follows from Proposition 4** (Sections 8.1–8.4, complete proofs). I did not prove Proposition 4 with a bound linear in log(2/|E|) (Section 9).

Constants: C_T is the absolute constant of the Turán–Nazarov inequality (F1). R = R(q) is from (F2). D ≥ 1 is the constant of Proposition 4. Put η₀ := 1/(256D). For |E| > 0 put L = log(2/|E|) and n = n(E) := ⌈2D(L+8)⌉, so n ≥ 17.

### 8.1 Lemma C (approximate spectrum); this does not use lacunarity

**Lemma C.** Let f = Σ_{m∈ℤ}a_me_m ∈ L²(𝕋), n ≥ 1, τ > 0, ε > 0, and let 𝒯 ⊂ (τ/2,τ) be measurable with |𝒯| ≥ 3τ/8. Suppose that for every t ∈ 𝒯 there is a unit vector c ∈ ℂ^{n+1} with ‖Σ_{k=0}^n c_kf(·+kt)‖ < ε. Then there is Λ ⊂ ℤ with |Λ| ≤ 2n+1 such that, with φ(d) := min{1,τ|d|}:
 (1) Σ_m|a_m|²∏_{λ∈Λ}φ(m−λ)² ≤ e^{143n}ε²;
 (2) for every A ≥ 1, with W := Anτ and ‖u‖²_W := W^{−1}∫_0^W|u(s)|²ds:
  ∫_𝕋 dist_W(f(x+·), span{e_λ : λ∈Λ})² dx ≤ 4e^{4πAn+143n}ε².

*Proof of (1).* Put μ_m = |a_m|². Since f(x+kt) = Σ_ma_me_m(x)e(mkt), the hypothesis says: for t ∈ 𝒯 there is a polynomial Q_t(z) = Σ_{k=0}^n c_kz^k with Σ|c_k|² = 1 and Σ_mμ_m|Q_t(e(mt))|² < ε². If at most 2n+1 of the μ_m are non-zero, take Λ ⊇ {m : μ_m > 0}; then the left side of (1) is 0. Otherwise, for a finite set Y ⊂ ℤ put
 w(Y) = ∏_{y∈Y}μ_y ∏_{{y,y'}⊂Y, y≠y'}φ(y−y')²,  S_k = Σ_{|Y|=k}w(Y) ≤ (Σμ)^k/k! < ∞.
Then S_{2n+1} > 0, since 2n+1 integers with μ > 0 have w > 0. For |Y| = 2n+1 let Φ(Y) = Σ_mμ_m∏_{y∈Y}φ(m−y)². The terms with m ∈ Y vanish (φ(0) = 0), and w(Y∪{m}) = w(Y)μ_m∏_{y∈Y}φ(m−y)² for m ∉ Y. Every set of 2n+2 elements arises from exactly 2n+2 pairs (Y,m), so Σ_{|Y|=2n+1}w(Y)Φ(Y) = (2n+2)S_{2n+2}. Hence some Y with w(Y) > 0 has Φ(Y) ≤ (2n+2)S_{2n+2}/S_{2n+1}, and (1) follows with Λ = Y from

 (C1) S_{2n+2} ≤ 2e^{140n}ε²S_{2n+1}.  (Then (2n+2)·2e^{140n} ≤ e^{143n}.)

*Good nodes.* Let Z ⊂ ℤ, |Z| = 2n+2. For distinct z, y ∈ Z and t ∈ (τ/2,τ) put ρ_{zy}(t) = log_+(φ(z−y)/|e(zt)−e(yt)|).
Claim: (2/τ)∫_{τ/2}^τρ_{zy}(t)dt ≤ 5/2. Let d = z−y. Then |e(zt)−e(yt)| = 2|sin πdt| ≥ 4‖dt‖ (distance to ℤ).
– If |d|τ ≤ 1: u = |d|t is uniform on (|d|τ/2,|d|τ] ⊂ (0,1], with density 2/(|d|τ). If ‖u‖ = u, then φ/(4‖u‖) = τ/(4t) < 1, so ρ = 0. Otherwise v = 1−u ∈ [0,1), and the mean is at most (2/(|d|τ))∫_0^1log_+(|d|τ/(4v))dv = ½∫_0^{4/(|d|τ)}log_+(1/w)dw ≤ ½.
– If |d|τ > 1: φ = 1, and dt runs over an interval of length |d|τ/2 > ½. The mean is at most (2/(|d|τ))(|d|τ/2+2)∫_0^1log_+(1/(4‖u‖))du ≤ 5·½ = 5/2, because ∫_0^1log_+(1/(4‖u‖))du = 2∫_0^{1/4}log(1/(4x))dx = ½.
Let X_z(t) = Σ_{y∈Z∖{z}}ρ_{zy}(t). Then the mean over t of |Z|^{−1}Σ_zX_z is ≤ (5/2)(2n+1). By Markov's inequality, the set G(Z) of t ∈ (τ/2,τ) with |Z|^{−1}Σ_zX_z(t) ≤ 10(2n+1) has measure ≥ (3/4)(τ/2) = 3τ/8. For t ∈ G(Z), fewer than n+1 points z have X_z(t) > 20(2n+1), so there is N ⊂ Z with |N| = n+1 and X_z(t) ≤ 20(2n+1) for z ∈ N. Moreover |𝒯∩G(Z)| ≥ 3τ/8−τ/8 = τ/4.
*Interpolation.* Let t ∈ 𝒯∩G(Z) with e(zt) pairwise distinct for z ∈ Z (this excludes a countable set of t), N as above, ζ_i = e(z_it). Since deg Q_t ≤ n, Q_t = Σ_{i∈N}Q_t(ζ_i)ℓ_i with ℓ_i(z) = ∏_{j∈N∖i}(z−ζ_j)/(ζ_i−ζ_j). The coefficient vector of ∏_{j∈N∖i}(z−ζ_j) has ℓ¹ norm ≤ 2^n. So
 1 = ‖c‖ ≤ Σ_{i∈N}|Q_t(ζ_i)|2^n/∏_{j∈N∖i}|ζ_i−ζ_j| ≤ Σ_{i∈N}|Q_t(ζ_i)|2^ne^{20(2n+1)}/∏_{j∈N∖i}φ(z_i−z_j).
Hence there is i ∈ N with |Q_t(ζ_i)| ≥ e^{−70n}∏_{j∈N∖i}φ(z_i−z_j) ≥ e^{−70n}∏_{y∈Z∖z_i}φ(z_i−y) (φ ≤ 1; (n+1)2^ne^{20(2n+1)} ≤ e^{70n} for n ≥ 1). Multiplying the square by μ_{z_i}w(Z∖{z_i}) and using w(Z) = w(Z∖{z})μ_z∏_{y∈Z∖z}φ(z−y)² gives
 e^{−140n}w(Z)1_{G(Z)}(t) ≤ Σ_{z∈Z}μ_z|Q_t(e(zt))|²w(Z∖{z})  for all t ∈ 𝒯 outside a null set.
Summing over Z: the right side is Σ_{|Y|=2n+1}w(Y)Σ_{m∉Y}μ_m|Q_t(e(mt))|² < ε²S_{2n+1}. The left side is measurable in t. Integrating over 𝒯 gives e^{−140n}(τ/4)S_{2n+2} ≤ (τ/2)ε²S_{2n+1}, which is (C1). ∎(1)

*Proof of (2).* Let m ∈ ℤ and Λ_m = {λ ∈ Λ : |m−λ| < 1/τ}, k = |Λ_m|. If k = 0 put r_m(s) = e_m(s); then |r_m| = 1 = ∏_λφ(m−λ). Otherwise let λ_1,…,λ_k be the elements of Λ_m and let ℓ_i be the Lagrange polynomials for the nodes λ_i. For fixed s apply interpolation to F(μ) = e^{2πiμs} in the real variable μ. Use the divided-difference remainder for the real and the imaginary part:
 |e_m(s) − Σ_iℓ_i(m)e_{λ_i}(s)| ≤ 2∏_i|m−λ_i|·sup|F^{(k)}|/k! ≤ 2∏_i(τ|m−λ_i|)(2πAn)^k/k! ≤ 2e^{2πAn}∏_{λ∈Λ}φ(m−λ)
for 0 < s < W = Anτ. Call the left side |r_m(s)|. Only the finitely many m with Λ_m ≠ ∅ contribute to p_x(s) := Σ_{m:Λ_m≠∅}a_me_m(x)Σ_iℓ_i(m)e_{λ_i}(s) ∈ span{e_λ}, and f(x+s)−p_x(s) = Σ_ma_me_m(x)r_m(s). By Parseval in x for fixed s and Fubini,
 ∫_𝕋‖f(x+·)−p_x‖²_Wdx = W^{−1}∫_0^WΣ_m|a_m|²|r_m(s)|²ds ≤ 4e^{4πAn}Σ_m|a_m|²∏_λφ(m−λ)²,
and (1) gives (2). ∎

### 8.2 Lemma B (relations between shifts), assuming Proposition 4

**Lemma B.** Assume Proposition 4 with the constant D. Let |E| > 0, n = n(E), δ ∈ (0,1], τ = δ/n, and suppose that E' := {x ∈ E : |E∩(x,x+s)| ≥ (1−η₀)s for all s ∈ (0,δ]} has |E'| ≥ |E|/2. Let f ∈ X and J₀ ≥ ∫_E|f|². Put B(x,t) = {k ∈ {1,…,n} : x+kt ∉ E} and 𝒯 = {t ∈ (τ/2,τ) : ∫_{E'}|B(x,t)|dx ≤ 8η₀n|E'|}. Then |𝒯| ≥ 3τ/8, and for every t ∈ 𝒯 there is a unit vector c ∈ ℂ^{n+1} with ‖Σ_{k=0}^nc_kf(·+kt)‖² ≤ 8(n+1)17^{16η₀n}e^{n}J₀ ≤ e^{4n}J₀.

*Proof.* (a) For x ∈ E' and 1 ≤ k ≤ n, the set {t ∈ (τ/2,τ) : x+kt ∉ E} has measure k^{−1}|(x+kτ/2,x+kτ)∖E| ≤ k^{−1}|(x,x+kτ)∖E| ≤ η₀τ, since kτ ≤ δ. Hence ∫_{τ/2}^τ∫_{E'}|B(x,t)|dxdt ≤ nη₀τ|E'|. By Markov's inequality the complement of 𝒯 in (τ/2,τ) has measure ≤ τ/8.
(b) Fix t ∈ 𝒯 and let E'' = {x ∈ E' : |B(x,t)| ≤ 16η₀n}. By Markov's inequality |E''| ≥ |E'|/2 ≥ |E|/4. Let s = n+1−⌈n/8⌉ and let S be a uniformly random subset of {0,…,n} with s elements. For x ∈ E'', b := |B(x,t)| ≤ 16η₀n ≤ n/16, and
 P(S∩B(x,t) = ∅) = ∏_{i=0}^{b−1}(n+1−s−i)/(n+1−i) ≥ ((n/8−n/16)/(n+1))^b ≥ 17^{−b} ≥ 17^{−16η₀n}  (n ≥ 16).
By Fubini there is S with |F| ≥ 17^{−16η₀n}|E|/4, where F := {x ∈ E'' : S∩B(x,t) = ∅}. For x ∈ F and k ∈ S we have x+kt ∈ E (k = 0 because F ⊂ E).
(c) Proposition 4 for F gives V_F with dim V_F ≤ D log(2/|F|) ≤ D(L+log 4)+16Dη₀n log 17 ≤ n/2+0.18n < 7n/8 ≤ |S|. The linear map ℂ^S → V_F, c ↦ P_{V_F}Σ_{k∈S}c_kf(·+kt), therefore has a non-zero kernel; let c be a unit vector in it, extended by 0. Then g := Σ_kc_kf(·+kt) ∈ X (X is translation invariant) is orthogonal to V_F. By Proposition 4 and Cauchy–Schwarz,
 ½|F|‖g‖² ≤ ∫_F|g|² ≤ Σ_{k∈S}∫_F|f(x+kt)|²dx = Σ_{k∈S}∫_{F+kt}|f|² ≤ (n+1)J₀,
and 1/|F| ≤ 4·17^{16η₀n}e^L ≤ 4·17^{16η₀n}e^{n}. ∎
(Only "∫_F|g|² ≥ c_A|F|‖g‖² for g ⊥ V_F" with some c_A > 0 is used; ½ is not essential.)

### 8.3 The enlargement step, assuming Proposition 4

**Step.** Assume Proposition 4. There are c₁ ∈ (0,1) and C_s < ∞, depending only on q, with the following property. Let f ∈ X, ‖f‖ = 1, |E| > 0, and J > 0 with ∫_E|f|² ≤ J. Then at least one of the following holds:
 (i) 1 ≤ e^{C_sL}J;
 (ii) there is an open set U ⊂ 𝕋 with |U| ≥ (1+c₁)|E| and ∫_U|f|² ≤ e^{C_sL}J.

*Proof.* Write n = n(E). *Density scales.* For x ∈ E let δ(x) be the supremum of all δ' ∈ (0,1] with |E∩(x,x+s)| ≥ (1−η₀)s for all s ∈ (0,δ'], and δ(x) = 0 if there is none.
– By Lebesgue's density theorem (one-sided densities), δ(x) > 0 for almost every x ∈ E.
– If δ(x) > 0, the inequality holds for all s ∈ (0,δ(x)], by continuity of s ↦ |E∩(x,x+s)|.
– x ↦ δ(x) is measurable: it is enough to test rational s, and x ↦ |E∩(x,x+s)| is continuous.
Let δ_* := sup{δ' ∈ (0,1] : |{x ∈ E : δ(x) ≥ δ'}| ≥ |E|/2}. Then δ_* > 0, |{δ(x) ≥ δ_*}| ≥ |E|/2, and |{δ(x) ≤ δ_*}| ≥ |E|/2.
*Common frequencies.* Lemma B applies with δ = δ_*: the set E' there contains {x ∈ E : δ(x) ≥ δ_*}. Let τ = δ_*/n and ε² = 2e^{4n}J. Lemma C gives Λ with |Λ| ≤ 2n+1 such that for every A ≥ 1, with W = Aδ_*,
 (S1) ∫_𝕋d_A(x)²dx ≤ 8e^{4πAn+147n}J, where d_A(x) := dist_W(f(x+·), span{e_λ : λ∈Λ}).

*Case δ_* ≥ ¼.* Take A = 1/δ_* ≤ 4, so W = 1. Choose x with d_A(x)² ≤ 8e^{(16π+147)n}J. Let p be the best approximation and P(θ) = p(θ−x). P is 1-periodic because Λ ⊂ ℤ, so ‖f−P‖² ≤ 8e^{(16π+147)n}J. If x' ∈ E has δ(x') ≥ δ_*, then |E| ≥ |E∩(x',x'+¼)| ≥ (1−η₀)/4 ≥ 1/5. By (F1) in the form (1.1) on an interval of length 1, sup|P|² ≤ 10(10C_T)^{4n}∫_E|P|². Hence
 1 = ‖f‖² ≤ 2sup|P|²+2‖f−P‖² ≤ 40(10C_T)^{4n}(∫_E|f|²+‖f−P‖²)+2‖f−P‖² ≤ e^{Cn}J,
which is (i), because n ≤ 2D(L+8)+1 and L ≥ log 2.

*Case δ_* < ¼.* Let 𝒜 be the family of all open arcs I with |I| ≤ 2δ_* and |E∩I| > |I|/2, and let U = ⋃𝒜.
*|U| ≥ (1+c₁)|E|.* Every point of E at which E has two-sided density 1 lies in U; so |E∖U| = 0. Let y ∈ E with 0 < δ(y) ≤ δ_*. The inequality fails for some s ∈ (δ(y),(1+η₀)δ(y)], by the definition of δ(y); call it s_y. Then
 (1−η₀)s_y/(1+η₀) ≤ (1−η₀)δ(y) ≤ |E∩(y,y+s_y)| < (1−η₀)s_y.
Since (1−η₀)/(1+η₀) > ½, for small ρ > 0 the arc I_y := (y−ρ,y+s_y) belongs to 𝒜 and |I_y∖E| ≥ (η₀/2)|I_y|. The arcs I_y cover {y ∈ E : 0 < δ(y) ≤ δ_*}, a set of measure ≥ |E|/2. By Vitali's covering lemma (applied to finite subfamilies covering compact subsets; all arcs have length < ½) there are disjoint arcs among them of total length ≥ |E|/7. So |U∖E| ≥ (η₀/2)|E|/7, and |U| ≥ (1+c₁)|E| with c₁ := η₀/14.
*∫_U|f|² ≤ e^{Cn}J.* Let K ⊂ U be compact. K is covered by finitely many arcs of 𝒜, and a minimal such subcover J_1,…,J_N has multiplicity ≤ 2: if three arcs of length ≤ ½ have a common point, one of them is contained in the union of the other two (lift to ℝ near that point). Take A = 4, W = 4δ_* < 1. For x ∈ 𝕋 let p_x be the best approximation in (S1), and P_x(θ) = p_x(θ−x). If J_i ⊂ (x,x+W), (1.1) on J_i with E∩J_i (more than half of J_i) gives ∫_{J_i}|P_x|² ≤ K_n∫_{E∩J_i}|P_x|² with K_n := 4(4C_T)^{4n}. So
 ∫_{J_i}|f|² ≤ 2∫_{J_i}|P_x|²+2∫_{J_i}|f−P_x|² ≤ 4K_n∫_{E∩J_i}|f|²+6K_n∫_{J_i}|f−P_x|².
Sum over all i with J_i ⊂ (x,x+W) and use multiplicity ≤ 2:
 Σ_{i:J_i⊂(x,x+W)}∫_{J_i}|f|² ≤ 4K_nΣ_{i:J_i⊂(x,x+W)}∫_{E∩J_i}|f|²+12K_nWd_4(x)².
Integrate over x ∈ 𝕋. For each i the set of x with J_i ⊂ (x,x+W) has measure W−|J_i| ∈ [W/2,W], since |J_i| ≤ 2δ_* = W/2. Therefore
 (W/2)Σ_i∫_{J_i}|f|² ≤ 4K_nW·2∫_E|f|²+12K_nW·8e^{(16π+147)n}J,
and ∫_K|f|² ≤ Σ_i∫_{J_i}|f|² ≤ e^{Cn}J. Taking K ↑ U gives (ii), with n ≤ 2D(L+8)+1 absorbed as above. ∎

### 8.4 Theorem 1, assuming Proposition 4

**Theorem 8.1.** If Proposition 4 holds for Λ₀, then Theorem 1 holds for Λ₀.
*Proof.* Let ‖f‖ = 1, |E| > 0, L = log(2/|E|), and let J > 0 with J ≥ ∫_E|f|². Put E_0 = E, J_0 = J. Given E_j and J_j ≥ ∫_{E_j}|f|², J_j > 0, apply the Step to E_j with J_j; note that log(2/|E_j|) ≤ L. If (ii) holds, put E_{j+1} = U and J_{j+1} = e^{C_sL}J_j. Since |E_j| ≥ (1+c₁)^j|E| and |E_j| ≤ 1, this happens at most j₀ := ⌊log(1/|E|)/log(1+c₁)⌋ times. So (i) holds for some E_j with j ≤ j₀, and
 1 ≤ e^{C_sL}J_j ≤ e^{C_sL(j₀+1)}J ≤ e^{C(q)L²}J.
Let J ↓ ∫_E|f|². (If ∫_E|f|² = 0, this would give 1 ≤ 0; so f does not vanish on a set of positive measure.) ∎

*Remarks.* (1) If Proposition 4 is known only with a bound dim V ≤ D(log(2/|E|))^κ, κ ≥ 1, the same argument works with η₀ and c₁ of order L^{1−κ}. It then gives Theorem 1 with the power 2κ in place of 2. The linear bound is what gives the power 2.
(2) Lemma B needs Proposition 4 only for the sets F that occur in its proof, and it uses only that A_F has fewer than 7n/8 eigenvalues below c_A|F|.
