Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): sums C_a + λC_b, zero–one law for scalings

Input: `blind_statements_A.md` (md5 3246d05ff5de118e5a8f348c19bd121f) and `/tmp/work/RULES_BLIND2.md`. Nothing else of the target folder was opened, no other folder on Cantor sums, no sheet, no paper of the project, no git history. No hints file was opened. Started 22 December 2026, 04:54 PT. First version with all proofs 04:59 PT. Changes after the first version: a simpler proof of (4.3)(i), and Sections 6–8.

## 0. Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem 1 (a), (b), (c) | **VALID** | complete proof (Section 2) |
| Corollary 2 | **VALID** | complete proof (Section 3) |
| Corollary 3 | **VALID** | complete, self-contained proof (Section 4). A bit more: ν^λ has a density in L² for all λ outside a set of Hausdorff dimension 0, so N_s has dimension 0 as well. The dimension statement is known (Section 8) |
| Corollary 4 | **VALID** | complete proof (Section 5), including a short proof of the theorem that the statement quotes (null λ form a dense G_δ if 1/(p−1)+1/(q−1) < 1) |
| Statement 5 | **VALID** | complete proof (Section 2, together with Theorem 1) |

No correction of the statements is necessary. Imported facts: the theorems of Baire, Weyl (equidistribution of nα, uniform in the starting point) and Plancherel. No theorem on projections, convolutions or intersections of fractal sets is used.

---

## 1. Conventions and the basic identities

For compact nonempty A, B ⊂ ℝ and λ ∈ ℝ let D(λ) = A + λB. The map (x,y) ↦ x + λy is continuous in all three variables, so D(λ) is compact, and:

**(1.1)** *If λ_n → λ and z_n ∈ D(λ_n), z_n → z, then z ∈ D(λ).* (Choose convergent subsequences of the points x_n ∈ A, y_n ∈ B with z_n = x_n + λ_n y_n.)
**(1.2)** *If U ⊃ D(λ_0) is open, then D(λ) ⊂ U for all λ close to λ_0.* (Otherwise (1.1) gives a contradiction.)

Assume now A = ⋃_{i=1}^r (aA + u_i) and B = ⋃_{j=1}^q (bB + v_j) with 0 < a, b < 1. Then for every λ

**(1.3)** D(aλ) = ⋃_i (aA + u_i + aλB) = ⋃_i (a D(λ) + u_i),
**(1.4)** D(λ) = ⋃_j (A + λbB + λv_j) = ⋃_j (D(bλ) + λv_j).

The set C_a has this form: C_a = aC_a ∪ (aC_a + 1 − a). Moreover C_b = 1 − C_b, so D(−λ) = C_a − λC_b = D(λ) − λ for A = C_a, B = C_b.

**(1.5)** *If log b/log a ∉ ℚ, then {a^m b^n : m, n ∈ ℤ} is dense in (0,∞)*, because ℤ log a + ℤ log b is a subgroup of ℝ that is not discrete.

**(1.6) Consequence.** *Let N ⊂ (0,∞) be a set with aN = N and bN = N. If log b/log a ∉ ℚ and N ≠ ∅, then N is dense in (0,∞).* It contains λ_0 a^m b^n for one λ_0 and all m, n. The same holds in (−∞,0).

## 2. Theorem 1 and Statement 5

Let A, B be as in Statement 5 and D(λ) = A + λB, λ ∈ J.

**(a) Null sets.** The function λ ↦ Leb D(λ) is upper semicontinuous: for ε > 0 choose an open U ⊃ D(λ_0) with Leb U < Leb D(λ_0) + ε and use (1.2). So N = ⋂_k {λ ∈ J : Leb D(λ) < 1/k} is a G_δ. A finite union of sets that are similar to each other is a null set if and only if one of them is. So (1.3) gives λ ∈ N ⇔ aλ ∈ N, and (1.4) gives λ ∈ N ⇔ bλ ∈ N.

**(b) No interval.** For a closed nondegenerate interval I the set {λ ∈ J : I ⊂ D(λ)} is closed in J by (1.1). Every nondegenerate interval contains a closed one with rational ends. So J∖N_0 is a countable union of closed sets, and N_0 is a G_δ. A finite union of compact sets contains an interval if and only if one of them does (Baire: a finite union of closed sets without interior points has no interior points). The sets in (1.3), and in (1.4), are similar to D(λ), and to D(bλ). So λ ∈ N_0 ⇔ aλ ∈ N_0 ⇔ bλ ∈ N_0.

**(c) Singular measures** (A = C_a, B = C_b). *The singular probability measures on ℝ form a G_δ in the weak topology.* For k ≥ 1 let 𝒪_k be the set of the probability measures μ for which there is a finite union U of open intervals with Leb U < 2^{−k} and μ(U) > 1 − 2^{−k}. Since μ ↦ μ(U) is lower semicontinuous for open U, 𝒪_k is open. If μ is singular, it is carried by a null set E; take an open set V ⊃ E with Leb V < 2^{−k}; then μ(V) = 1, and a finite union of components of V has measure > 1 − 2^{−k}. So μ ∈ ⋂𝒪_k. Conversely let μ ∈ ⋂𝒪_k with the sets U_k. Then limsup U_k is a null set (Borel–Cantelli), and μ(limsup U_k) ≥ limsup μ(U_k) = 1. So μ is singular.
The map λ ↦ ν^λ is weakly continuous, because ∫f dν^λ = E f(X+λY) and dominated convergence applies. So N_s is a G_δ.
Invariance: write X = (1−a)ω_0 + aX' with X' ~ μ_a independent of ω_0, and Y = (1−b)ω_0' + bY'. Then X + aλY = (1−a)ω_0 + a(X'+λY), and X + λY = λ(1−b)ω_0' + (X + bλY'). So

**(2.1)** ν^{aλ} is the mean of two affine images of ν^λ, and ν^λ is the mean of two translates of ν^{bλ}.

A mean of two measures is singular if and only if both are singular, and affine bijections of ℝ preserve singularity. So λ ∈ N_s ⇔ aλ ∈ N_s ⇔ bλ ∈ N_s.

**Invariance under −1** (for C_a, C_b): D(−λ) = D(λ) − λ, and since 1 − Y ~ Y, ν^{−λ} is the translate of ν^λ by −λ. So N, N_0 and N_s are invariant.

**Conclusion.** By (1.6) each of the sets N ∩ (0,∞), N_0 ∩ (0,∞), N_s ∩ (0,∞) is empty or dense in (0,∞), and the same holds in (−∞,0). A dense set that is a G_δ is a dense G_δ. This proves Statement 5. For C_a and C_b the invariance under −1 shows that both halves are empty or both are dense. This proves Theorem 1. ∎

## 3. Corollary 2

If D(λ) contains an interval for all λ in a nonempty open U ⊂ J, then N_0 ∩ U = ∅, so N_0 is not dense, and by Theorem 1(b) N_0 = ∅. The second statement follows in the same way from Theorem 1(a). ∎

## 4. Corollary 3

By Theorem 1(a) N is empty, which is (α), or a dense G_δ; the two cases exclude each other. It remains to show that **N has Hausdorff dimension 0**. Since ν^λ(D(λ)) = 1, λ ∈ N implies λ ∈ N_s. So it suffices to prove:

> **Proposition 4.1.** Let 0 < a, b < 1/2, log b/log a ∉ ℚ and d_a + d_b > 1, where d_a = log 2/log(1/a), d_b = log 2/log(1/b). There is a set E ⊂ J of Hausdorff dimension 0 such that ν^λ has a density in L²(ℝ) for every λ ∈ J∖E.

**Splitting.** Fix an integer k ≥ 2 with (1−1/k)(d_a+d_b) > 1. Let α = a^k, β = b^k, s = (1−1/k)d_a, s' = (1−1/k)d_b; so s + s' > 1. In X = (1−a)Σ ω_j a^j we separate the indices that are divisible by k:
X = X_1 + X_2, X_1 = (1−a)Σ_{i≥0} ω_{ki} α^i, X_2 = Σ_{i≥0} α^i U_i, U_i = (1−a)Σ_{l=1}^{k−1} ω_{ki+l} a^l.
The U_i are independent and identically distributed. In the same way Y = Y_1 + Y_2, Y_2 = Σ β^i V_i. Let η_λ be the law of Z_λ = X_2 + λY_2 and ρ_λ the law of X_1 + λY_1. Then ν^λ = η_λ ∗ ρ_λ.
We show: (A) η_λ has correlation dimension 1 for *every* λ ∈ J; (B) the Fourier transform of ρ_λ has a power decay for all λ outside a set of dimension 0. Then (C) combines the two facts.

### 4.1. Step A: the correlation dimension of η_λ

For r > 0 let C_λ(r) = P(|Z_λ − Z̃_λ| ≤ r), where Z̃_λ is an independent copy of Z_λ.

> **Proposition 4.2.** For every λ ∈ J and ε > 0 there is a constant C with C_λ(r) ≤ C r^{1−ε} for 0 < r ≤ 1.

**(4.1)** *P(|X_2 − x| ≤ r) ≤ C r^s and P(|Y_2 − y| ≤ r) ≤ C r^{s'} for all x, y ∈ ℝ, r > 0.* Let two points of C_a have digit sequences that differ for the first time at the index j. Their distance is at least (1−a)a^j − (1−a)Σ_{l>j}a^l = (1−2a)a^j. So if the vectors (U_0,…,U_{n−1}) of two values of X_2 differ, then the values have distance at least (1−2a)a^{kn−1}. Hence an interval of length 2r < (1−2a)a^{kn−1} contains only values with one vector (U_0,…,U_{n−1}), and this vector has the probability 2^{−(k−1)n} = α^{ns}. Take the largest such n.

**(4.2)** *For 0 < L_1 < L_2 there is C with ∫_{L_1}^{L_2} C_λ(r) dλ ≤ C r, 0 < r ≤ 1.* Let ΔX, ΔY be the differences of two independent copies of X_2, and of Y_2. For fixed values x, y of ΔX, ΔY the set of λ ∈ [L_1,L_2] with |x+λy| ≤ r has measure at most min(L_2, 2r/|y|), and it is empty unless |x| ≤ L_2|y| + r. By independence and (4.1) the part |ΔY| ≤ r contributes at most L_2·Cr^{s'}·Cr^{s} ≤ Cr. The part 2^i r < |ΔY| ≤ 2^{i+1} r, i ≥ 0, is empty if 2^i r > 1, and it contributes at most 2^{1−i}·C(2^i r)^{s'}·C(2^i r)^s = C' r (2^i r)^{s+s'−1}. As s+s' > 1, the sum over all i with 2^i r ≤ 1 is at most C''r.

**(4.3)** *Three comparisons.* (i) P(|Z_λ − Z̃_λ − x| ≤ r) ≤ 3C_λ(r) for all x ∈ ℝ. (ii) C_λ(Kr) ≤ 3(K+1)C_λ(r) for K ≥ 1. (iii) If |λ−λ'| ≤ r, then C_λ(r) ≤ 12 C_{λ'}(r).
Proof. (i) Let I_i = [ir,(i+1)r) and I'_i = I_i − x, i ∈ ℤ, and let p_i, p'_i be the probabilities of Z_λ ∈ I_i and Z_λ ∈ I'_i. Then Σp_i² ≤ C_λ(r) and Σp'_i² ≤ C_λ(r), because two points of an interval of length r have distance at most r. If Z_λ ∈ I_i and |Z_λ − Z̃_λ − x| ≤ r, then Z̃_λ ∈ [(i−1)r−x,(i+2)r−x) = I'_{i−1} ∪ I'_i ∪ I'_{i+1}. So the probability is at most Σ_i p_i(p'_{i−1}+p'_i+p'_{i+1}) ≤ 3(Σp_i²)^{1/2}(Σp'_i²)^{1/2} ≤ 3C_λ(r). (ii) Cover [−Kr,Kr] by at most K+1 intervals of length 2r. (iii) Since 0 ≤ Y_2 ≤ 1, |Z_λ − Z_{λ'}| ≤ r. So |Z_λ−Z̃_λ| ≤ r implies |Z_{λ'}−Z̃_{λ'}| ≤ 3r, and (ii) applies with K = 3.

**(4.4)** *Submultiplicativity.* Let λ > 0, let M, M' ≥ 0 be integers and λ* = λβ^{M'}/α^M. For 0 < r ≤ 1
C_λ(α^M r) ≤ 3 C_{λ*}(r) and C_λ(α^M r) ≤ 18(2+λ*)·C_λ(α^M)·C_{λ*}(r).
Proof. We have Z_λ = W + α^M Z*, where W = Σ_{i<M}α^iU_i + λΣ_{i<M'}β^iV_i, and Z* = Σ_{i≥0}α^iU_{M+i} + λ*Σ_{i≥0}β^iV_{M'+i} is independent of W and has the law of Z_{λ*}. Take an independent copy of everything. For given W, W̃ the probability of |W − W̃ + α^M(Z*−Z̃*)| ≤ α^M r is at most 3C_{λ*}(r) by (4.3)(i). This is the first inequality. The event also implies |W−W̃| ≤ α^M(r+1+λ*) ≤ α^M(2+λ*), because Z* ∈ [0,1+λ*]. And |W−W̃| ≤ α^M(2+λ*) implies |Z_λ−Z̃_λ| ≤ α^M(3+2λ*), which has probability at most 3(4+2λ*)C_λ(α^M) by (4.3)(ii). The product is the second inequality.

**(4.5)** *The rotation.* Let Λ = [1,β^{−1}) and fix M ≥ 1. For λ ∈ Λ there is exactly one integer M' ≥ 0 with R(λ) := λα^{−M}β^{M'} ∈ Λ. In the coordinate u = log λ/log(1/β) ∈ [0,1) the map R is the rotation u ↦ u + Mϑ mod 1 with ϑ = log(1/α)/log(1/β) = log a/log b ∉ ℚ. By (4.4) and induction, with K_0 = 18(2+β^{−1}),
C_λ(α^{nM}) ≤ ∏_{i=0}^{n−1} K_0 C_{R^iλ}(α^M) for λ ∈ Λ, n ≥ 1.

*Proof of Proposition 4.2.* Let 0 < ε < 1/4. For M ≥ 1 let B = {λ ∈ Λ : C_λ(α^M) > α^{M(1−ε)}}, and let F be the union of the intervals [jα^M,(j+1)α^M), j ∈ ℤ, that meet B. If λ ∈ F, then by (4.3)(iii) C_λ(α^M) > α^{M(1−ε)}/12. So by (4.2) with L_1 = 1/2 and L_2 = 2/β (F lies in this interval, as α, β ≤ 1/4), Leb F ≤ 12α^{−M(1−ε)}·Cα^M = C_1α^{Mε}, where C_1 does not depend on M. In the coordinate u the set F ∩ Λ is a finite union of intervals of total length at most C_2α^{Mε}. We fix M so large that C_2α^{Mε} ≤ ε/2 and K_0 ≤ α^{−Mε}. By Weyl's theorem, which is uniform in the starting point, there is n_0 such that for all n ≥ n_0 and all λ ∈ Λ at most εn of the points R^iλ, 0 ≤ i < n, belong to F. For these i we use C ≤ 1, for the others C_{R^iλ}(α^M) ≤ α^{M(1−ε)}. So
C_λ(α^{nM}) ≤ K_0^n α^{M(1−ε)(1−ε)n} ≤ α^{nM(1−3ε)} (n ≥ n_0, λ ∈ Λ).
As C_λ(r) is monotone in r, this gives C_λ(r) ≤ C_ε r^{1−3ε} for 0 < r ≤ 1 and λ ∈ Λ. For any λ > 0 there are M, M' ≥ 0 with λβ^{M'}/α^M ∈ Λ, and the first inequality in (4.4) gives the claim for λ. Finally ΔY is symmetric and independent of ΔX, so C_{−λ} = C_λ. ∎

*Fourier form.* Let μ̂(ξ) = ∫e^{2πiξx}dμ(x). The function g(x) = max(0,1−|x|/r) has ĝ(ξ) = r(sin(πrξ)/(πrξ))² ≥ 0, and ĝ(ξ) ≥ 4r/π² for |ξ| ≤ 1/(2r). So C_λ(r) ≥ ∬g(x−y)dη_λ(x)dη_λ(y) = ∫ĝ|η̂_λ|² ≥ (4r/π²)∫_{|ξ|≤1/(2r)}|η̂_λ(ξ)|²dξ, and Proposition 4.2 gives

**(4.6)** ∫_{|ξ|≤T} |η̂_λ(ξ)|² dξ ≤ C_{λ,ε} T^ε for T ≥ 1 and every ε > 0, λ ∈ J.

### 4.2. Step B: decay of ρ̂_λ (the argument of Erdős and Kahane, for the slope λ)

We have |ρ̂_λ(ξ)| = ∏_{i≥0}|cos(π(1−a)α^iξ)| · ∏_{i≥0}|cos(π(1−b)β^iλξ)|. Let ‖x‖ be the distance of x from ℤ; then |cos πx| = cos(π‖x‖). Fix κ ∈ (0,1/4) with (1+α^{−1})κ < 1/2 and (1+β^{−1})κ < 1/2. For 0 < δ < 1/2 and n ≥ 0 let
A_n = {ξ ∈ [α^{−n},α^{−n−1}) : ‖(1−a)α^iξ‖ ≥ κ for at most δ(n+1) of the indices 0 ≤ i ≤ n},
B_m = {ζ ∈ [β^{−m},β^{−m−1}) : ‖(1−b)β^iζ‖ ≥ κ for at most δ(m+1) of the indices 0 ≤ i ≤ m}.

**(4.7)** *If ξ ∈ [α^{−n},α^{−n−1})∖A_n, then the first product is at most (cos πκ)^{δ(n+1)} ≤ ξ^{−τ}*, where τ = τ(δ) = δ log(1/cos πκ)/log(1/α) > 0, because ξ < α^{−(n+1)}. In the same way for ζ = λξ ∉ B_m with an exponent τ' > 0.

**(4.8)** *A_n is contained in the union of at most C e^{ω(δ)n} intervals of length 2, where ω(δ) → 0 as δ → 0; the same holds for B_m.* For ξ ∈ A_n let K_i be an integer nearest to (1−a)α^iξ and ε_i = (1−a)α^iξ − K_i. Then K_i − α^{−1}K_{i+1} = α^{−1}ε_{i+1} − ε_i. So for given K_{i+1} there are at most α^{−1}+2 possible values of K_i, and only one if |ε_i|, |ε_{i+1}| < κ. The number K_n has at most α^{−1}+2 possible values, because (1−a)α^nξ ∈ [1−a,(1−a)/α). At most 2δ(n+1) of the steps from K_{i+1} to K_i involve an index with |ε_i| ≥ κ. So for a given set of these indices there are at most (α^{−1}+2)^{1+2δ(n+1)} sequences (K_n,…,K_0), and there are at most 2^{H(δ)(n+1)} sets of at most δ(n+1) indices, where H is the binary entropy function. Finally K_0 determines (1−a)ξ up to an error 1/2, and 1/(1−a) ≤ 2.

**The exceptional set.** Fix S > 1 and let Q = [1/S,S]. Let E_δ be the set of all λ ∈ Q such that for infinitely many n there is ξ ∈ A_n with λξ ∈ ⋃_m B_m. For ξ ∈ [α^{−n},α^{−n−1}) and λ ∈ Q the number m with λξ ∈ [β^{−m},β^{−m−1}) takes at most c_1 values, all at most c_2(n+1), where c_1, c_2 depend on S, α, β only. Let I, I' be two intervals of length 2. If λ = ζ/ξ and λ' = ζ'/ξ' belong to Q with ξ, ξ' ∈ I, ζ, ζ' ∈ I' and ξ, ξ' ≥ α^{−n}, then |λ−λ'| ≤ |ζ−ζ'|/ξ + λ'|ξ'−ξ|/ξ ≤ 2(1+S)α^n. So by (4.8) the λ that belong to one n are contained in at most C e^{(ω_a(δ)+c_2ω_b(δ))n} intervals of length 2(1+S)α^n. Hence the Hausdorff dimension of E_δ is at most (ω_a(δ)+c_2ω_b(δ))/log(1/α), and this tends to 0 as δ → 0.
If λ ∈ Q∖E_δ, then by (4.7) |ρ̂_λ(ξ)| ≤ C|ξ|^{−min(τ,τ')} for all large ξ > 0, and for ξ < 0 since |ρ̂_λ| is even. Let E^S = ⋂_{l≥3} E_{1/l}; this set has dimension 0. Let E be the union of the sets E^S and −E^S, S = 2, 3, …. Since |ρ̂_{−λ}| = |ρ̂_λ|, we have shown:

**(4.9)** dim_H E = 0, and for every λ ∈ J∖E there are C, τ > 0 with |ρ̂_λ(ξ)| ≤ C|ξ|^{−τ} for |ξ| ≥ 1.

### 4.3. Step C

Let λ ∈ J∖E and let τ be as in (4.9). By (4.6) with ε = τ
∫_{|ξ|≥1}|ν̂^λ|² = ∫_{|ξ|≥1}|η̂_λ|²|ρ̂_λ|² ≤ Σ_{i≥0} C 2^{−2τi} ∫_{|ξ|≤2^{i+1}}|η̂_λ|² ≤ Σ_{i≥0} C' 2^{−τi} < ∞.
So ν̂^λ ∈ L², and by Plancherel's theorem ν^λ has a density in L². This proves Proposition 4.1 and Corollary 3. ∎

## 5. Corollary 4

*First part.* C_a ∩ (sC_b+t) ≠ ∅ if and only if t ∈ C_a − sC_b = D(−s). If L has an interior point, L contains a product U × I of open intervals with 0 ∉ U. Then D(−s) ⊃ I for all s ∈ U, so D(λ) contains an interval for all λ in the open set −U. By Corollary 2 D(λ) contains an interval for all λ ≠ 0. This contradicts Leb D(λ_0) = 0. ∎

*The existence of λ_0 for a = 1/p, b = 1/q.* Let p, q ≥ 3 be multiplicatively independent integers. Then p ≠ q, so 1/(p−1)+1/(q−1) ≤ 1/2+1/3 < 1. For completeness here is a proof that the set N is a dense G_δ in this case.
We have C_{1/p} = {(p−1)Σ_{j≥1}ω_jp^{−j}}. Let P_m = p^m/(p−1) and Q_n = q^n/(q−1). For x ∈ C_{1/p}, P_m x = Σ_{j≤m}ω_jp^{m−j} + Σ_{j>m}ω_jp^{m−j} ∈ ℤ + [0,1/(p−1)], and Q_n y ∈ ℤ + [0,1/(q−1)] for y ∈ C_{1/q}. Fix ε > 0 with θ := 1/(p−1)+1/(q−1)+2ε < 1. Let G be the set of all λ > 0 such that |λP_m − Q_n| < ε for infinitely many pairs (m,n) with m → ∞. Then G = ⋂_{m_0}⋃_{m≥m_0, n≥0}{λ > 0 : |λ − Q_n/P_m| < ε/P_m}. The numbers Q_n/P_m = ((p−1)/(q−1))·q^n p^{−m} with m ≥ m_0, n ≥ 0 are dense in (0,∞) by the irrationality of log p/log q, so G is a dense G_δ. For λ ∈ G and such a pair (m,n) every z = x + λy ∈ D(λ) satisfies P_m z = P_m x + Q_n y + (λP_m−Q_n)y ∈ ℤ + [−ε, θ−ε]. So D(λ) is contained in the set S_m = {z : P_m z ∈ ℤ+[−ε,θ−ε]} for infinitely many m. For a bounded interval I we have Leb(S_m∩I) → θ Leb I as m → ∞, and the same holds for finite unions of intervals. So we can choose a subsequence m_1 < m_2 < … with Leb(D(λ)) ≤ Leb(S_{m_1}∩…∩S_{m_i}∩[−1,1+λ]) ≤ ((1+θ)/2)^i (2+λ) for all i. Hence Leb D(λ) = 0 for all λ ∈ G. By Theorem 1 the whole set N is a dense G_δ. ∎

*Second part.* Suppose that a nonempty compact L ⊂ (0,∞)×ℝ has the property in the statement. L has interior points, since the image of a point of L lies in the interior. We show that C_a ∩ (sC_b+t) ≠ ∅ for all (s,t) ∈ L; by the first part this is a contradiction.
*Meaning of the maps.* Let P be a set x_0 + ℓC_a and Q a set x_0 + ℓ(sC_b+t), ℓ > 0; we say that the pair (P,Q) has the relative position (s,t). Since C_a = aC_a ∪ (aC_a+1−a) and C_b = bC_b ∪ (bC_b+1−b), a direct computation shows: the pairs that consist of the left or right part of P and of Q have the relative positions M_0(s,t) = (s/a,t/a) and M_1(s,t) = (s/a,(t−1+a)/a); the pairs that consist of P and of the left or right part of Q have the relative positions M_2(s,t) = (bs,t) and M_3(s,t) = (bs,t+(1−b)s).
Let (s_0,t_0) ∈ L, P_0 = C_a, Q_0 = s_0C_b+t_0. By the property of L there are nonempty compositions that map (s_0,t_0) to a point (s_1,t_1) of L, this point to a point (s_2,t_2) of L, and so on. They give nested sets P_0 ⊃ P_1 ⊃ …, Q_0 ⊃ Q_1 ⊃ …, where P_i is similar to C_a with the ratio a^{m_i}, Q_i ⊂ Q_0 is similar to C_b, and the pair (P_i,Q_i) has the relative position (s_i,t_i). We have s_i = s_0 a^{−m_i}b^{n_i}, where m_i and n_i are the numbers of the maps of the types M_0, M_1 and M_2, M_3 used so far. As m_i + n_i ≥ i and s_i stays in a compact subset of (0,∞), m_i → ∞. The set P_i lies in an interval x_i + a^{m_i}[0,1] and Q_i in x_i + a^{m_i}(t_i+s_i[0,1]). As (s_i,t_i) ∈ L is bounded, the diameters of P_i and Q_i and the distances between points of P_i and Q_i are at most C a^{m_i} → 0. So the common point of the sets P_i and the common point of the sets Q_i coincide. It belongs to C_a ∩ (s_0C_b+t_0). ∎

## 6. Special cases and checks

1. *The irrationality hypothesis is needed.* Let a = b with 1/4 < a < 1/3. Then D(1) = {(1−a)Σd_ja^j : d_j ∈ {0,1,2}} is covered by 3^n intervals of length 2a^n, so 1 ∈ N. For λ near 2 the set D(λ) is the attractor of the four maps x ↦ ax+(1−a)d, d ∈ {0,1,λ,1+λ}. If (1−a)max(1,λ−1) ≤ a(1+λ), then the images of the interval [0,1+λ] cover it, so D(λ) = [0,1+λ]. At λ = 2 this is 1−a ≤ 3a, with strict inequality. So N and N_0 are not empty and not dense.
2. *Case (α) occurs.* Let ab ≥ (1−2a)(1−2b), for instance a, b ∈ [1/3,1/2). If 1−2a ≤ λ and (1−2b)λ ≤ 1, then D(λ) = [0,1+λ]. Proof: let I, I' be intervals of the constructions of C_a and λC_b with the lengths ℓ, ℓ', and let (1−2a)ℓ ≤ ℓ' and (1−2b)ℓ' ≤ ℓ. Then I+I' is the union of the two sums that arise if I is replaced by its two parts, because their gap (1−2a)ℓ is at most ℓ'; the same holds for I'. If (1−2b)ℓ' ≤ aℓ, we split I, and the two inequalities hold for the new pairs. Otherwise bℓ' > abℓ/(1−2b) ≥ (1−2a)ℓ, and we split I'. The process never stops, the quotient of the two lengths stays bounded from above and below, and so both lengths tend to 0. Hence every point of [0,1+λ] is a sum x+λy. These λ form an interval. If log b/log a ∉ ℚ, Corollary 2 shows that D(λ) contains an interval for every λ ≠ 0. This agrees with the gap lemma of Newhouse.
3. *Case (β) occurs*, for instance for a = 1/3, b = 1/4: d_a+d_b = 1.13 > 1, and N is a dense G_δ by Section 5. So N has dimension 0, and D(λ) has positive measure for all other λ.
4. *d_a+d_b < 1:* N = N_0 = N_s = J, since D(λ) has dimension < 1. Theorem 1 is true and says nothing new.
5. *Statement 5, degenerate sets.* If A is a point, D(λ) is similar to B for all λ, and the sets are empty or everything. There is no invariance under −1 in general, so the two half-lines have to be treated separately, as in the statement.
6. *Numbers* (`code_blind_A/checks.py`, output in `checks.txt`; evidence only, no proof depends on them).
   * a = 1/3, b = 1/4, k = 12, so (1−1/k)(d_a+d_b) = 1.037, for seven values of λ: the sum of the squares of the masses that η_λ gives to the intervals [jr,(j+1)r), divided by r, grows slowly, from 1.0–2.2 at r = 3^{−3} to 1.6–4.2 at r = 3^{−11}. The largest value belongs to λ = Q_4/P_5 (notation of Section 5). This is compatible with Proposition 4.2, which allows a factor r^{−ε}; it does not test the limit.
   * The level-12 approximations of D(λ) have measure 1.52–1.80 for (1/3,1/4), still decreasing slowly, and 0.36–0.41 for (1/4,1/5), where the limit is 0 because d_a+d_b < 1. For a = b = 0.3 the measure falls from 1.31 to 0.63 for λ = 1 (levels 4 to 11) and equals 1+λ for λ = 1.97, 2, 2.03.
   * For λ = Q_n/P_m, (m,n) = (3,2), (5,4), (9,7), the numbers P_mz mod 1 of 20,000 random points z ∈ D(λ) lie in [0,5/6].
   * Section 4.2 with a = 1/3, k = 2, δ = 1/4, κ = 0.049: the set A_5 has measure about 51 in the interval [9^5,9^6) (grid of step 1/4).

## 7. Remarks

1. *What Theorem 1 uses.* Only (1.3)–(1.6) and semicontinuity. The same argument applies to every property of compact sets that is a G_δ in the Hausdorff metric, is invariant under similarities, and holds for a finite union of similar copies of one set if and only if it holds for this set. So the zero–one law holds, for example, for {λ : 𝓗^s_∞(D(λ)) = 0}, 0 < s ≤ 1.
2. *Dimension of N_s.* Under the hypothesis of Corollary 3 also N_s is empty or a dense G_δ, and it has Hausdorff dimension 0. We have N ⊂ N_s and N ⊂ N_0.
3. *Integers.* We have 1/(p−1)+1/(q−1) < 1 if and only if (p−2)(q−2) > 1, that is, if the product of the thicknesses a/(1−2a) = 1/(p−2) and b/(1−2b) = 1/(q−2) is less than 1. So Section 5 and Section 6.2 exclude each other, as they must, and for multiplicatively independent integers p, q ≥ 3 with d_a+d_b > 1 always (β) holds.
4. *Not decided by these arguments:* whether N = N_0 always holds, and which of (α), (β) holds for general a, b with a product of thicknesses less than 1. Case (α) does occur there if one accepts Theorem 2 of arXiv:1306.5879 (I have not checked its proof): it gives a pair (a_0,b_0) with such a product and with stable intersection. Stable intersection is by definition kept under small changes of both sets. So for all (a,b) near (a_0,b_0) the set D(λ) contains an interval for all λ in some open set, and if log b/log a ∉ ℚ, Corollary 2 gives an interval for every λ ≠ 0.

## 8. Literature

Search on 22 December 2026, 05:02–05:04 PT, after the first version with all proofs was on file (04:59 PT): arXiv interface (nine queries) and one web search. After that I read the relevant passages of the papers below, not the whole papers. No result came from a copy of this repository.

* F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance* (arXiv:0905.3850). Theorem 1.1: the dimension of ν^λ is min(d_a+d_b,1) for all λ ≠ 0 if log b/log a ∉ ℚ, for the correlation, Hausdorff and packing dimension. Their proof uses a submultiplicative cocycle over an irrational rotation and a subadditive ergodic theorem. Section 4.1 above has the same idea; it uses an average over λ and Weyl's theorem instead. Theorem 4.1: if 1/a and 1/b are Pisot numbers and log b/log a ∉ ℚ, then ν^λ is singular for a dense G_δ set of λ > 0. Section 5: this theorem "suggests" that D(λ) may be a null set for some λ ≠ 0 in the Pisot case, "but we do not have a proof".
* P. Shmerkin, B. Solomyak, *Absolute continuity of self-similar measures, their projections and convolutions* (arXiv:1406.0204), Theorem D and Remark 1.6(1): if the sum of the dimensions exceeds 1, then ν^λ is absolutely continuous for all λ outside a set of Hausdorff dimension 0, and so Leb(C_a+λC_b) > 0 there. **So the dimension statement in Corollary 3 is known**, and Theorem D(ii) with q = 2 contains Proposition 4.1. Section 4 above was written before the search, but it has the same structure as their proof: every k-th digit is split off, the correlation dimension is 1 for all slopes, and an Erdős–Kahane argument is applied to the slope.
* M. Pourbarat, *Topological structure of the sum of two affine Cantor sets* (arXiv:2411.14861v4), Lemmas 1 and 2 and Corollary 1: if K, K' are homogeneous with the ratios 1/p, 1/q and K − K' contains an interval, then K − q^np^{−m}K' contains an interval for all m, n ∈ ℤ. **So the invariance in Theorem 1(b) is known**, with the same proof (Baire). A remark after Lemma 4 uses log p/log q ∉ ℚ to carry a gap near the end point of K − λK' from one λ to all λ > 0. This is close to the mechanism of Corollary 2 and should be mentioned. I did not find Theorem 1 or Corollary 2 in the passages that I read.
* M. Pourbarat, *Stable intersection of middle-α Cantor sets* (arXiv:1306.5879), Theorem 2 and Proposition 3: for one pair with a product of thicknesses 0.98 there is a recurrent compact set, and C_α − λC_β contains an interval for every λ ≠ 0. There p = γ^{40}, q = γ^{31}, so log q/log p = 31/40 is rational and this is *not* a case of Corollary 2.
* C. G. Moreira, J.-C. Yoccoz, *Stable intersections of regular Cantor sets with large Hausdorff dimension*, Ann. of Math. 154 (2001), Section 2.3 (quoted from arXiv:1306.5879): relative configurations in a recurrent compact set are stably intersecting. The second part of Corollary 4 uses only that the sets intersect; this is proved in Section 5.
* Y. Peres, P. Shmerkin, *Resonance between Cantor sets* (arXiv:0705.2628), Theorem 1: dim_H(C_a+C_b) = min(1, d_a+d_b) if log b/log a ∉ ℚ.

**Verdict on novelty.** Known: the dimension 0 in Corollary 3 (Shmerkin and Solomyak, to be credited) and the invariance in Theorem 1(b) (Pourbarat, to be credited). Not found in this short search: the statement "empty or a dense G_δ" (Theorem 1, Statement 5), Corollary 2, the alternative (α)/(β), Corollary 4, and the theorem on null λ that Corollary 4 quotes (the statements file does not name its source). The proofs of the zero–one law are short and use standard steps, so specialists may know it.

*Final version: 05:10 PT, 22 December 2026.*
