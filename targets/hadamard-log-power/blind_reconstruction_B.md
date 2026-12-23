Curated by Paata Ivanisvili

# Blind reconstruction B (level 2): lacunary series and the power of the logarithm

Statements file: `targets/hadamard-log-power/blind_statements_A.md` (read at 01:02 PT, Tuesday 22 December 2026). At level 1 no other file of the folder was opened. At 03:02 PT, with the case of arbitrary measurable E still open, the level-2 hints `blind_hints.md` were opened (03:02:08 PT); they state three lemmas and the order of the argument, without proofs. So: **level 2**.
Started 01:02 PT; first version 02:38 PT; final version 04:02 PT.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (every measurable E, power 2) | **VALID** (reconstructed at level 2) | Sections 8 and 9 |
| Corollary 2 | **VALID** | Section 4 |
| Remark 3 | **VALID** | Section 5 |
| Proposition 4, with ½|E| and dim V ≤ D(q) log(2/|E|) | **VALID** (reconstructed at level 2) | Section 9 |

At level 1 alone, Theorem 1 was proved only for unions of arcs of length ≥ |E|^C (Section 2). The hints supplied the statements of Lemmas A–C and of the enlargement step, and the following schemes:
– for Lemma A: the entropy chain rule in blocks of scales, Pinsker's inequality, ν-martingale differences, and an offset chosen after g;
– for Lemma B: a fixed set of indices found by pigeonhole;
– for Lemma C: averaging over sets of 2n+1 frequencies with explicit weights, comparison with sets of 2n+2 frequencies, and interpolation at well-chosen nodes;
– for the step: the median density scale, and Turán's inequality on short arcs.
The proofs are mine. The main additions are the following:
– in Lemma A, the drift operator, which is Hilbert–Schmidt because each entropy h_k is spent only once (Lemma 9.4), and a count of the directions in which a sub-Gaussian map is large on E (Lemma 9.1);
– in Lemma C(2), divided differences in the frequency variable (the hint proposes differential equations).

*Structure of the proof of Theorem 1.* Proposition 4 (few bad directions) gives, for f small on E, many relations between n+1 ≈ CL shifts of f (Lemma B). These give one set of 2n+1 frequencies that approximates f on all arcs of the length at which E is dense near half of its points (Lemma C). The Turán–Nazarov inequality on short arcs where E has density > ½ then enlarges E by a fixed factor at the cost e^{CL} (the Step). After ≤ CL steps the set is almost the whole circle (Section 8.4).

Notation: L = log(2/|E|), ‖·‖ = ‖·‖_{L²(T)}, X = {f ∈ L²(T) : spec f ⊂ Λ₀}. C, c depend on q only and may change. If f = Σ_{n∈Λ₀} c_n e_n then ‖f‖² = Σ|c_n|².

## 1. Facts used

(F1) *Turán–Nazarov inequality* (statements file): sup_I|p| ≤ (C|I|/|E|)^{n−1} sup_E|p| for p(t) = Σ_{k=1}^n c_k e^{iλ_kt}, λ_k real, E ⊂ I measurable. L² form: with E' = {t ∈ E : |p(t)|² ≤ 2|E|^{−1}∫_E|p|²}, |E'| ≥ |E|/2, so
 sup_I|p|² ≤ 2(2C|I|/|E|)^{2(n−1)} |E|^{−1}∫_E|p|².  (1.1)
(F2) *Representations of differences.* There is R = R(q) such that every integer d ≠ 0 has at most R representations d = n − m with n, m ∈ Λ₀. (Proof: if n > m > 0 then d ≥ (1−1/q)n, so n ∈ [d, dq/(q−1)]; if n > 0 > m then max(n,|m|) ∈ [d/2,d]; similarly for negative elements; and at most 2 representations involve 0. Each of these ranges contains at most 1 + log_q(range ratio) elements of Λ₀.) Moreover, if n, n' ∈ Λ₀ and |n| < |n'|, then |n − n'| ≥ (1−1/q)|n'|: for equal signs |n| ≤ |n'|/q, for opposite signs |n − n'| = |n|+|n'|, and n = 0 is trivial.

## 2. Theorem 1 for sets that are unions of not too short arcs

**Proposition 2.1.** Let E be a disjoint union of finitely many arcs of length ≥ ℓ, |E| = δ, and Λ := log(2/ℓ). Then for all f ∈ X
 ∫_T|f|² ≤ exp(C(q)·L·(L+Λ)) ∫_E|f|².
In particular Theorem 1 holds for every E that contains an arc of length ≥ |E|^{C₁} (constant C(q)(1+C₁)²), e.g. for every arc.

*Proof.* We may assume that every arc has length in [ℓ,2ℓ) (cut the longer ones). Let J₁,…,J_M be the arcs, centred at θ_i, |J_i| = 2h_i, h_i ∈ [ℓ/2,ℓ).
*The weight.* Let r ∈ N and let ψ_i be the r-fold convolution of the probability density on [−h_i/(4r),h_i/(4r)] that is constant; ψ_i ≥ 0 is supported in [−h_i/4,h_i/4]. Put w_i = 1_{[θ_i−3h_i/4,θ_i+3h_i/4]}*ψ_i and w = Σ_iw_i. Then 0 ≤ w ≤ 1_E, w = 1 on J_i' := [θ_i−h_i/2,θ_i+h_i/2], ŵ(0) ≥ δ/2, and since |sin x/x| ≤ min(1,1/|x|), for |m| ≥ D := 8r/ℓ (so that 2π(h_i/(4r))|m| ≥ 2π)
 |ŵ(m)| ≤ Σ_i(1/(π|m|))·(2π)^{−r} ≤ (2ℓ)^{−1}2^{−r}|m|^{−1}.  (2.1)
(M ≤ 1/ℓ.)
*Splitting.* Let N = ⌈Dq/(q−1)⌉, P = Σ_{n∈Λ₀,|n|≤N}c_ne_n, h = f−P. If n, n' ∈ Λ₀, n ≠ n', and max(|n|,|n'|) > N, then |n−n'| ≥ (1−1/q)N ≥ D by (F2) (if |n| = |n'|, then n' = −n and |n−n'| = 2|n|). So by (F2) and (2.1) the matrices W = (ŵ(n'−n))_{n≠n',|n|,|n'|>N} and W' = (ŵ(n'−n))_{|n|≤N<|n'|} satisfy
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

## 6. Proposition 4: the elementary bound

Let A be the compression of multiplication by 1_E to X: ⟨Af,f⟩ = ∫_E|f|². In the basis (e_n)_{n∈Λ₀} its matrix is (\hat 1_E(n−m)). A − |E|·Id is Hilbert–Schmidt: by (F2) its HS norm squared is ≤ RΣ_{d≠0}|\hat 1_E(d)|² ≤ R|E|. So below |E| the spectrum of A consists of eigenvalues, and V := the span of the eigenvectors with eigenvalues < |E|/2 is finite-dimensional, with ∫_E|g|² ≥ ½|E|‖g‖² for g ⊥ V, and dim V ≤ 4R/|E|. The claim is dim V ≤ D log(2/|E|); it is proved in Section 9. (This section records what was available at level 1.)

## 7. Numerical tests (evidence only)

`code_blind_B/product_sets.py` (120 digits): Λ₀ = {2^k : 1 ≤ k ≤ K}, E = {θ : the binary digits ω_p of θ are 0 for p ∈ P}, |E| = 2^{−|P|}. The smallest eigenvalue λ of the Gram matrix (∫_E e_{n−m}) satisfies −log(λ/|E|)/L² ≈ 1.18 for an arc of length 2^{−8}, 1.52 for the union of 16 arcs of length 2^{−12} at the points j/16 (this is an arc in the variable 16θ), 0.52 for two separated runs of 4 constrained digits, and it tends to 0 when the constrained digits are pairwise non-adjacent. So the loss looks like exp(−c Σ(length of a run)²), and consecutive constrained scales (arcs) are the worst case.
`code_blind_B/search_worst_set.py` (double precision): alternating minimisation over sets E that are unions of 2^{J−m} dyadic intervals of length 2^{−J} (J ≤ 10, m ≤ 4), started from arcs, periodic arrangements and random sets, found no set with −log(λ/|E|)/L² > 1.31; the worst sets found are periodic arrangements of arcs. No indication of a counterexample to Theorem 1.
`code_blind_B/prop4_count.py`, a direct test of Proposition 4: r(E) = number of eigenvalues of A below ½|E|, for arcs and for sets found by an alternating search that makes r(E) large; |E| = 2^{−m}, 1 ≤ m ≤ 8. For arcs and q = 2, r grows by 2 per halving of |E|. The largest ratio r/L found is 4.33 for q = 2 (sets made of dyadic arcs of length 2^{−17}, 31 frequencies), 5.05 for q = 1.5 (2^{−16}, 47 frequencies) and 10.1 for q = 1.2 (2^{−13}, 73 frequencies). The spectra are finite, so for small |E| these are only lower bounds for the maximum: for q = 2 the grid 2^{−13} gave r = 13 at m = 4 and 17 at m = 8, the grid 2^{−17} gave 15 and 22. In this range the growth is compatible with a bound linear in L.
`code_blind_B/section9_check.py` checks the algebra of Section 9 for three random sets: Σh_k ≤ log(1/|E|), ‖M‖²_ν = Σ(‖μ_k‖²_ν−‖d_k‖²_ν), and ‖T_o‖²_{HS} ≤ 8N_BΣh_k (with much room, about 0.3 against 30; these sets are not extremal). `code_blind_B/remark3_check.py`: the example of Section 5 for K = 4, 6, 8, 10; the ratio is below 2^{−K²/2} for K = 6, 8, 10 and slightly above it for K = 4.

## 8. Theorem 1 from Proposition 4 (level 2; hints opened at 03:02:08 PT)

The hints file states three lemmas (A = Proposition 4, B, C), a step, and the order of the argument, without proofs. The proofs below are mine. Proposition 4 itself, with a bound linear in log(2/|E|), is proved in Section 9.

Subsets of 𝕋 are also regarded as 1-periodic subsets of ℝ. Constants: C_T ≥ 1 is the absolute constant of the Turán–Nazarov inequality (F1). D ≥ 1 is the constant of Proposition 4. Put η₀ := 1/(256D). For |E| > 0 put L = log(2/|E|) and n = n(E) := ⌈2D(L+8)⌉, so n ≥ 17.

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

## 9. Proof of Proposition 4 (Lemma A)

### 9.0 Tools

λ is Lebesgue measure on 𝕋 = [0,1). 𝒟_l is the σ-algebra generated by the dyadic arcs [j2^{−l},(j+1)2^{−l}). E_λ[·|𝒟_l] is the conditional expectation (the average over atoms). For |E| > 0, ν := λ(·∩E)/|E|; ‖u‖_ν := (∫|u|²dν)^{1/2}. H(P|Q) is relative entropy.
(E1) *Gibbs variational principle.* For measurable φ ≥ 0: ∫φdν ≤ H(ν|λ)+log∫e^φdλ, and H(ν|λ) = log(1/|E|). (Jensen: ∫(φ−log(dν/dλ))dν ≤ log∫_{dν/dλ>0}e^φdλ.)
(E2) *Chain rule.* For integers 0 = l_0 < l_1 < l_2 < … let 𝒢_k = 𝒟_{l_k} (𝒢_0 trivial). For an atom I of 𝒢_{k−1} with ν(I) > 0 let ν_I, λ_I be the normalized restrictions of ν, λ to I, viewed on 𝒢_k. Let H_k(I) = H(ν_I|λ_I) and h_k = Σ_Iν(I)H_k(I). Then Σ_{k≤K}h_k = H(ν|_{𝒢_K}|λ|_{𝒢_K}) ≤ H(ν|λ), so Σ_kh_k ≤ log(1/|E|).
(E3) *Pinsker.* If φ is 𝒢_k-measurable and bounded, then |∫φdν_I−∫φdλ_I| ≤ 2‖φ‖_∞TV(ν_I,λ_I) ≤ ‖φ‖_∞(2H_k(I))^{1/2}; for φ ≥ 0 even ≤ ‖φ‖_∞(H_k(I)/2)^{1/2}.
(E4) *Azuma–Hoeffding.* If (Δ_l) are complex martingale differences with ‖Δ_l‖_∞ ≤ c_l and s² := Σc_l² < ∞, then λ(|ΣΔ_l| > t) ≤ 4e^{−t²/(4s²)}. (Real and imaginary parts, each with threshold t/√2.)

Write Λ₀ = Λ₊ ∪ (−Λ₋) ∪ (possibly {0}) with Λ_± Hadamard sequences of ratio q. Every dyadic range [2^a,2^{a+B}) contains at most N_B := 2(B/log₂q+1) elements of Λ₊ ∪ Λ₋.
Put a_q := 2π(2/(1−q^{−2}))^{1/2}. For a finite set N ⊂ Λ₀ ∖ {0} with max|n| < 2^c and min|n| > 2^a:
 Σ_{n∈N}|n|² ≤ 2·4^c/(1−q^{−2}),  Σ_{n∈N}|n|^{−2} ≤ 2·4^{−a}/(1−q^{−2})  (geometric sums, two signs).  (9.1)

### 9.1 Few large directions

**Lemma 9.1.** Let H be a Hilbert space, Γ : H → L²(𝕋) bounded and linear, σ > 0, and suppose λ(|Γh| > t) ≤ 4e^{−t²/(4σ²)} for all unit vectors h ∈ H and t ≥ 0. Let |E| > 0 and let Q be the positive operator on H with ⟨Qh,h⟩ = ‖Γh‖_ν². Then the spectral projection of Q for [103σ²,∞) has rank ≤ 0.63(log(1/|E|)+1.39).
*Proof.* Let h_1,…,h_r be orthonormal in its range. Then Σ_i‖Γh_i‖²_ν ≥ 103σ²r. Put v(x) = (Γh_i(x))_{i≤r} ∈ ℂ^r and K = |v|². For a unit vector u ∈ ℂ^r, ⟨v(x),u⟩ = Γ(Σ_iū_ih_i)(x), and Σ_iū_ih_i is a unit vector. A ½-net 𝒩 of the unit sphere of ℂ^r ≅ ℝ^{2r} with |𝒩| ≤ 25^r gives |v| ≤ 2max_{u∈𝒩}|⟨v,u⟩|. Hence λ(K > 16σ²(r log 25+log 4+t)) ≤ e^{−t}, and for s = 1/(32σ²): ∫e^{sK}dλ ≤ 5^r·2·∫e^{T/2} ≤ 4·5^r, where T = (K/(16σ²)−r log 25−log 4)_+. By (E1),
 103σ²r ≤ ∫Kdν ≤ 32σ²(log(1/|E|)+log 4+r log 5),
so r(103−51.6) ≤ 32(log(1/|E|)+1.39). ∎

### 9.2 Block functions and dyadic martingales

Let b ≥ 1 and 0 = l_0 < l_1 < … be integers, and let N_k ⊂ {n ∈ Λ₀ : 2^{l_{k−1}+b} < |n| < 2^{l_k−b}} (k ≥ 1) be arbitrary subsets. For G = Σ_kg_k ∈ L², g_k ∈ X_{N_k} := span{e_n : n ∈ N_k}, put
 μ_k := E_λ[g_k|𝒟_{l_k}]−E_λ[g_k|𝒟_{l_{k−1}}],  𝒮G := G−Σ_kμ_k.

**Lemma 9.2.** (a) ‖g_k−μ_k‖_∞ ≤ 2a_q2^{−b}‖g_k‖ and ‖μ_k‖_∞ ≤ 2|N_k|^{1/2}‖g_k‖.
(b) For every atom I of 𝒟_{l_{k−1}}: ∫|μ_k|²dλ_I ≥ (1−a_q'|N_k|^{1/2}2^{−b})‖g_k‖², with a_q' depending on q only.
(c) The μ_k are martingale differences for (𝒟_{l_k}) under λ, with ‖Σμ_k‖_{L²(λ)}² = Σ‖μ_k‖²_{L²(λ)} ≤ ‖G‖², and λ(|𝒮G| > t) ≤ 4exp(−t²/(4σ_S²‖G‖²)) with σ_S² := 144a_q²4^{−b}.
*Proof.* Let g_k = Σc_ne_n.
(a) The oscillation of g_k on an arc of length 2^{−l} is ≤ 2π2^{−l}Σ|c_n||n| ≤ 2π2^{−l}‖g_k‖(Σ_{N_k}|n|²)^{1/2} ≤ a_q2^{l_k−b−l}‖g_k‖ by (9.1). The average of e_n over an arc of length 2^{−l} is ≤ (π|n|2^{−l})^{−1}, so |E_λ[g_k|𝒟_l]| ≤ 2^l‖g_k‖(Σ_{N_k}|n|^{−2})^{1/2}/π ≤ a_q2^{l−l_{k−1}−b}‖g_k‖. With l = l_k and l = l_{k−1} this gives the first bound. The second follows from |g_k| ≤ |N_k|^{1/2}‖g_k‖.
(b) ∫|g_k|²dλ_I = ‖g_k‖²+Σ_{n≠n'}c_nc̄_{n'}avg_I(e_{n−n'}). For n ≠ n' in N_k, |n−n'| ≥ (1−1/q)max(|n|,|n'|). So by (9.1) the matrix (avg_I e_{n−n'})_{n≠n'} has Hilbert–Schmidt norm ≤ (2|N_k|)^{1/2}(2^{l_{k−1}}/(π(1−1/q)))(2·4^{−l_{k−1}−b}/(1−q^{−2}))^{1/2} = a_q''|N_k|^{1/2}2^{−b}, because Σ_{n≠n'}max(|n|,|n'|)^{−2} ≤ 2|N_k|Σ_n|n|^{−2}. Now subtract ‖g_k−μ_k‖_∞ from ‖g_k‖_{L²(λ_I)}.
(c) The martingale property and orthogonality are clear; ‖μ_k‖_{L²} ≤ ‖g_k‖. Let Δ_l = E_λ[𝒮G|𝒟_l]−E_λ[𝒮G|𝒟_{l−1}] (l ≥ 1); E_λ𝒮G = 0 since 0 ∉ N_k.
– If l_{k−1} < l ≤ l_k, then E_λ[g_k−μ_k|𝒟_l] = E_λ[g_k|𝒟_{l_{k−1}}] for l_{k−1} ≤ l ≤ l_k, so block k contributes nothing to Δ_l.
– For l > l_k its contribution E_λ[g_k|𝒟_l]−E_λ[g_k|𝒟_{l−1}] is ≤ the oscillation on arcs of length 2^{1−l}, i.e. ≤ 2a_q2^{−b}2^{−(l−l_k−1)}‖g_k‖.
– For l ≤ l_{k−1} it is ≤ 2a_q2^{−b}2^{−(l_{k−1}−l)}‖g_k‖ by the bound for averages.
Let d(l,k) ≥ 0 be the distance from l to {l_{k−1}+1,…,l_k}. The block with d(l,k) = 0 contributes nothing to Δ_l, so ‖Δ_l‖_∞ ≤ 4a_q2^{−b}Σ_{k: d(l,k)≥1}2^{−d(l,k)}‖g_k‖. For fixed l the values d(l,k) ≥ 1 are distinct on each side of l; for fixed k each value d ≥ 1 is taken by at most two l. So Σ_{k: d(l,k)≥1}2^{−d(l,k)} ≤ 2 for each l, and Σ_{l: d(l,k)≥1}2^{−d(l,k)} ≤ 2 for each k. By Cauchy–Schwarz, Σ_l‖Δ_l‖²_∞ ≤ 16a_q²4^{−b}·4‖G‖² ≤ σ_S²‖G‖². Since 𝒮G = Σ_lΔ_l (dyadic martingale convergence in L² and a.e.), (E4) gives the claim. ∎

**Lemma 9.3 (lacunary functions are sub-Gaussian).** There is σ_Λ = σ_Λ(q) with λ(|f| > t) ≤ 4exp(−t²/(4σ_Λ²‖f‖²)) for all f ∈ X, t ≥ 0.
*Proof.* Let r = ⌈8 log 2/log q⌉. Split Λ₊ = {n_1 < n_2 < …} into the r sequences (n_{i+rj})_j, each of ratio ≥ q^r ≥ 2^8, and do the same for Λ₋. Let (m_j) be one of these 2r sequences; an element m_j ≤ 8 (at most one) is treated separately. For the others put l_0 = 0, l_j := ⌊log₂m_j⌋+4 and b = 3; then 2^{l_{j−1}+3} < m_j < 2^{l_j−3}. So F = Σ_jα_je_{m_j} = Σμ_j+𝒮F as in 9.2 with N_j = {m_j}. Σμ_j is a martingale with ‖μ_j‖_∞ ≤ 2|α_j|, so (E4) applies to it, and Lemma 9.2(c) applies to 𝒮F. Since λ(|X+Y| > t) ≤ λ(|X| > t/2)+λ(|Y| > t/2), every piece satisfies λ(|·| > t) ≤ C₁exp(−t²/(C₂‖f‖²)). There are at most 6r+1 pieces (for each sequence Σμ_j, 𝒮F and at most one single exponential; and the constant term), each of norm ≤ ‖f‖; for a single exponential αe_m, λ(|αe_m| > t) = 1_{t<|α|} ≤ 4e^{−t²/(4‖f‖²)}. Summing and enlarging the constant in the exponent gives the stated form. ∎

### 9.3 Parameters and the space V

σ_S² = 144a_q²4^{−b} is from Lemma 9.2 and σ_Λ from Lemma 9.3. Choose, depending on q only and in this order:
1. integers b ≥ 1 and B with
 (P1) 103σ_S² ≤ 1/400,
 (P2) B ≥ 100(2b+1) and 103σ_Λ²(2b+1)/B ≤ 1/400,
 (P3) a_q'N_B^{1/2}2^{−b} ≤ 1/40;
 this is possible: B = C(q)(2b+1) gives (P2), N_B ≤ C'(q)b, and √b·2^{−b} → 0;
2. θ ∈ (0,1) with 4N_B(θ/2)^{1/2}+8N_Bθ ≤ 1/40.
Let |E| > 0, L = log(2/|E|). For o ∈ {1,…,B} put l_0(o) = 0, l_k(o) = o+(k−1)B (k ≥ 1), 𝒢_k = 𝒟_{l_k(o)}, and let h_k(o) be the entropies of (E2). A block k ≥ 2 is *bad* (for o) if h_k(o) ≥ θ, otherwise *good*. By (E2) there are at most L/θ bad blocks. Frequencies:
 Λ_low = {n ∈ Λ₀ : |n| < 2^{B+b}};
 M(o) = {n ∈ Λ₀ : |n| ≥ 2^{B+b}, |log₂|n|−l_k(o)| ≤ b for some k ≥ 1} (margins);
 N_k(o) = {n ∈ Λ₀ : |n| ≥ 2^{B+b}, 2^{l_{k−1}(o)+b} < |n| < 2^{l_k(o)−b}}, k ≥ 2 (interiors), |N_k(o)| ≤ N_B (the condition |n| ≥ 2^{B+b} matters only for k = 2).
For every o, each n ∈ Λ₀ with |n| ≥ 2^{B+b} belongs to exactly one of the sets M(o), N_k(o) (k ≥ 2): take k ≥ 2 with l_{k−1}(o) ≤ log₂|n| < l_k(o), which exists since l_1(o) = o ≤ B. So for every o
 X = X_low ⊕ X_{M(o)} ⊕ X_bad(o) ⊕ X_good(o),
where X_bad(o), X_good(o) are the sums of X_{N_k(o)} over bad, resp. good, k. For G ∈ X_good(o) let 𝒮_oG and μ_k be as in 9.2 for the levels l_k(o), and
 T_oG := Σ_{k good}d_k, d_k := E_ν[μ_k|𝒢_{k−1}].

**Lemma 9.4.** T_o : X_good(o) → L²(ν) is Hilbert–Schmidt with ‖T_o‖²_{HS} ≤ 8N_BL, and G−𝒮_oG = M+T_oG in L²(ν) with M := Σ_{k good}(μ_k−d_k).
*Proof.* Let n ∈ N_k(o). By Lemma 9.2, μ_k(e_n) has ‖μ_k(e_n)‖_∞ ≤ 2 and ∫μ_k(e_n)dλ_I = 0 on every atom I of 𝒢_{k−1}. So on I with ν(I) > 0, by (E3), |T_oe_n| = |∫μ_k(e_n)d(ν_I−λ_I)| ≤ 2(2H_k(I))^{1/2}, hence ‖T_oe_n‖²_ν ≤ 8Σ_Iν(I)H_k(I) = 8h_k(o). Summing over the ≤ N_B elements of N_k(o) and over k, (E2) gives the bound. So T_o, defined on finite sums, extends continuously. For G = Σg_k: Σ_{k≤K}μ_k → G−𝒮_oG in L²(λ), hence in L²(ν) (dν ≤ |E|^{−1}dλ); Σ_{k≤K}d_k → T_oG in L²(ν); and M converges since its terms are ν-orthogonal martingale differences with Σ‖μ_k−d_k‖²_ν ≤ Σ‖μ_k‖²_ν ≤ 4N_BΣ‖g_k‖². ∎

Put, for each o:
– V_M(o) := spectral subspace for [103σ_Λ²,∞) of the form G ↦ ‖G‖²_ν on X_{M(o)};
– V_S(o) := spectral subspace for [103σ_S²,∞) of the form G ↦ ‖𝒮_oG‖²_ν on X_good(o);
– V_T(o) := span of the right singular vectors of T_o with singular values ≥ 1/20;
and
 V := X_low+Σ_{o=1}^B(X_bad(o)+V_M(o)+V_S(o)+V_T(o)).
*Dimension.* dim X_low ≤ N_{B+b}+1; dim X_bad(o) ≤ N_BL/θ. By Lemma 9.1, with Γ the inclusion X_{M(o)} ⊂ L²(𝕋) (Lemma 9.3) and with Γ = 𝒮_o (Lemma 9.2(c)), dim V_M(o), dim V_S(o) ≤ 0.63(L+1.39). By Lemma 9.4, dim V_T(o) ≤ 400·8N_BL. So dim V ≤ D(q)L, since L ≥ log 2.

### 9.4 Proof of Proposition 4

Let g ∈ X, g ⊥ V, ‖g‖ = 1. Then g has no frequency in Λ_low. A frequency |n| ≥ 2^{B+b} lies in M(o) for at most 2b+1 values of o ∈ {1,…,B}: the integers within distance b of log₂|n| are at most 2b+1, and every integer m ≥ 1 is l_k(o) for exactly one pair (o,k). So Σ_o‖P_{X_{M(o)}}g‖² ≤ 2b+1. Fix o with ‖g_M‖² ≤ (2b+1)/B ≤ 1/100, where g_M := P_{X_{M(o)}}g. Since g ⊥ X_low and g ⊥ X_bad(o), g = g_M+G with G := P_{X_good(o)}g = Σ_{k good}g_k and ‖G‖² ≥ 0.99. V_M(o) ⊂ X_{M(o)} and V_S(o), V_T(o) ⊂ X_good(o), so g_M ⊥ V_M(o) and G ⊥ V_S(o), V_T(o). Hence
 ‖g_M‖²_ν ≤ 103σ_Λ²(2b+1)/B ≤ 1/400,  ‖𝒮_oG‖²_ν ≤ 103σ_S² ≤ 1/400,  ‖T_oG‖_ν ≤ 1/20.
*The martingale part.* For good k, Lemma 9.2(b), (E3) for |μ_k|² ≥ 0 (which is 𝒢_k-measurable, ‖μ_k‖²_∞ ≤ 4N_B‖g_k‖²) and Jensen's inequality give
 ‖μ_k‖²_ν = Σ_Iν(I)∫|μ_k|²dν_I ≥ (1−a_q'N_B^{1/2}2^{−b})‖g_k‖²−4N_B‖g_k‖²Σ_Iν(I)(H_k(I)/2)^{1/2} ≥ (1−1/40−4N_B(θ/2)^{1/2})‖g_k‖²,
and ‖d_k‖²_ν ≤ Σ_Iν(I)‖μ_k‖²_∞2H_k(I) ≤ 8N_Bθ‖g_k‖². Since the terms μ_k−d_k are ν-orthogonal and d_k = E_ν[μ_k|𝒢_{k−1}],
 ‖M‖²_ν = Σ_{k good}(‖μ_k‖²_ν−‖d_k‖²_ν) ≥ (1−1/20)‖G‖² ≥ 0.94.
*Conclusion.* By Lemma 9.4, g = g_M+M+T_oG+𝒮_oG in L²(ν). So
 ‖g‖_ν ≥ 0.969−3/20 > 2^{−1/2}, that is ∫_E|g|² = |E|‖g‖²_ν ≥ ½|E|‖g‖². ∎

With Section 8 this proves Theorem 1, and with Section 4 Corollary 2.

*Remarks.* (1) The space V contains the exponentials of the bad blocks. It also contains the few directions in which the drift T_o, the error 𝒮_o, or the margins are large on E, and these need not be spanned by few exponentials. For example (heuristically), for E = {|g_0| < ε}, with g_0 spread over many blocks, all blocks can be good while g_0 is small on E. The drift operator is what captures such directions, and its Hilbert–Schmidt norm is ≤ (8N_BL)^{1/2} because the entropy h_k is spent only once.
(2) Only the measurability of the block functions with respect to the dyadic σ-algebra up to a small error is used. That is why the errors have to be handled by Lemma 9.1 and not just by an L^∞ bound: they accumulate over the infinitely many blocks.

## 10. Literature and disclosures (searched after the proofs were written, 03:41–04:01 PT)

Read: F. Nazarov, *Summability of large powers of logarithm of classic lacunary series and its simplest consequences*, preprint, 1995 (the whole text; TeX source from an archived public copy, snapshot of 2016, of the author's page users.math.msu.edu/users/fedja/prepr.html, file logp.tex). Consulted in part: Nazarov–Nishry–Sodin, *Log-integrability of Rademacher Fourier series, with applications to random analytic functions*, Algebra i Analiz 25 (2013), no. 3, 147–184, arXiv:1301.0529; Nishry's thesis arXiv:1310.7542, Part II; Kovrijkine's thesis *Some estimates of Fourier transforms* (2000, doi 10.7907/0p2k-ah86); arXiv:math/0212129 and arXiv:2603.21950 (Logvinenko–Sereda type theorems for lacunary spectra). Nazarov's memoir *Local estimates for exponential polynomials…*, Algebra i Analiz 5 (1993), no. 4, 3–66, I could not read: the server with the full text did not answer, and I found no archived copy. I saw only a review of it.

| Claim | Verdict |
|---|---|
| Theorem 1 with the power 2 | NEW AS FAR AS I CAN TELL. The 1995 preprint proves the power 10 and says that it "isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs E". I found no later improvement for Hadamard gaps. For spectra with sup_{r≠0}#{(k,l) : m_k−m_l = r} < ∞ the bound in the sources is exp(B/|E|^{2+ε}). |
| Corollary 2 | Follows from Theorem 1; new to the same extent. The preprint gives the integrability of every power of log|f|. For Rademacher Fourier series, arXiv:1301.0529 has (Cp)^{6p}. |
| Remark 3 | KNOWN: stated in the 1995 preprint, without proof. A similar example, (sin 2πθ)^{2N}, is in arXiv:1301.0529, Section 4. |
| Proposition 4 | NEW AS FAR AS I CAN TELL. The bound C/|E| of Section 6 is KNOWN: it is the Hilbert–Schmidt argument behind Zygmund's theorem (e.g. Kovrijkine's thesis, (1.55)–(1.58), which follows Nazarov). |

*The imported theorem.* (F1) is the only imported theorem that is not textbook material. I compared it with its statement in arXiv:1301.0529, Section 2.3.1 (quoted there from Chapter I of the memoir, with Nazarov as a coauthor), and in arXiv:2606.24823, Corollary 1.3 (a preprint of 2026 with another proof, which I did not check): real frequencies, any interval, any measurable subset of positive measure, exponent (number of terms) − 1, absolute constant.

*Comparison with the 1995 preprint.* Its main lemma enlarges E by the factor 1+1/(4n) at the cost (An⁵/μ(E)²)^{3n}, where n is determined by a Hilbert–Schmidt sum. Iterating gives about exp(Cn²L²). My reading, not written out there, is that n ≈ L⁴ for Hadamard gaps, which gives the power 10. Here n ≈ L by Proposition 4, the factor 1+c₁ is fixed, and one step costs only e^{CL}. The Turán-type inequality and the technique of small shifts are Nazarov's.

*What I knew before.* I knew of arXiv:1301.0529 from memory, but not the power in it (it is 6; the authors show that it cannot be less than 2). That this project has a theorem with the power 2 for Rademacher Fourier series I know only from the folder names in the task and in the statements file, and from a commit title that a `git log` printed at about 00:05 PT, in my previous task and before this one was assigned: "N019 and N080 solved (…; exponent 2 attained)". I have not seen its statement or its proof, and nothing here uses it.

*Other disclosures.* In the target folder I opened only the statements file, the hints file (after checking once, at 02:57 PT, that it exists) and my own files. No search result came from a copy of this repository. Two automatic search summaries made claims close to ours, with references: one the power 2 for lacunary series, one a bound O(log(1/|E|)) for the number of small eigenvalues. I searched the texts they cite for these two claims and did not find such statements; the summaries repeat the wording of my queries. I do not count them as sources.

*Corrections to the statements:* none.

## 11. Steps to attack hardest

1. Lemma 9.2(c): inside its own range of levels a block contributes nothing to Δ_l (otherwise the B levels of a block would add up); the geometric decay outside; Azuma for infinitely many levels.
2. Lemma 9.1: the net, the constant s, and the direction of the Gibbs inequality.
3. Section 9.4: orthogonality of g to V passes to g_M and G for the chosen offset o, and g = g_M+M+T_oG+𝒮_oG in L²(ν).
4. Lemma 9.4: T_o is a sum over blocks, so each h_k(o) enters once. This is what makes dim V linear in log(2/|E|).
5. Lemma C(1): the good set G(Z) depends on Z, and the integration over t ∈ 𝒯 happens after summing over Z.
6. Lemma B(b)–(c): the loss 17^{−16η₀n} in |F| must be compared with dim V_F ≤ D log(2/|F|). A bound for dim V that is not linear in log(2/|F|) would give a worse power.
7. The Step: the case δ_* ≥ ¼, and the minimal cover of multiplicity ≤ 2 in the case δ_* < ¼.
