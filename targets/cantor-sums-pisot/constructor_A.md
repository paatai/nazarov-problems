Curated by Paata Ivanisvili

# N190(b): Lebesgue null sums C_a + λC_b for Pisot numbers 1/a, 1/b that are not both integers

## Claims

**Notation.** For 0 < a < 1/2 let C_a = {(1−a)Σ_{j≥0} ω_j a^j : ω_j ∈ {0,1}} ⊂ [0,1] and d_a = log 2/log(1/a) = dim_H C_a. Leb is Lebesgue measure on R. A *Pisot number* is a real algebraic integer θ > 1 all of whose other conjugates have modulus < 1 (every integer ≥ 2 is one). The minimal polynomial P ∈ Z[x] of a Pisot number is monic and has no zero on |z| = 1; write 1/P(z) = Σ_{n∈Z} p_n zⁿ for |z| = 1 (absolutely convergent) and
 Λ(P) = Σ_{n∈Z} |p_n|.

**Theorem 1.** Let a, b ∈ (0,1/2), let 1/a and 1/b be Pisot numbers with minimal polynomials P_1, P_2, and let log a/log b be irrational. If
 (1) Λ(P_1) + Λ(P_2) < 1,
then {λ ∈ R∖{0} : Leb(C_a + λC_b) = 0} is a dense G_δ subset of R∖{0}.

**Theorem 1′ (integer digit sets).** Let θ_1, θ_2 > 1 be Pisot numbers with minimal polynomials P_1, P_2 and log θ_1/log θ_2 irrational. Let D_1, D_2 ⊂ Z be finite sets with at least two elements, w_i = max D_i − min D_i, K_i = {Σ_{j≥0} d_jθ_i^{−j} : d_j ∈ D_i}. If w_1Λ(P_1) + w_2Λ(P_2) < 1, then {λ ∈ R∖{0} : Leb(K_1 + λK_2) = 0} is a dense G_δ subset of R∖{0}.

**Theorem 2 (values of Λ).** In (i) and (ii), P is the minimal polynomial of a Pisot number θ.
(i) If all conjugates of θ other than θ are positive real numbers (in particular if θ is an integer), then Λ(P) = 1/|P(1)|. For θ = N ∈ Z this is 1/(N−1).
(ii) If P = x² − Ax − B with integers A, B ≥ 1, then Λ(P) = A/(Δ(Δ−B−1)), Δ = (A²+4B)^{1/2}.
(iii) Let D ≥ 2, let A, a_0, …, a_{D−2} be integers, a_0 ≠ 0, s = |a_0|+…+|a_{D−2}| and A > 1+s. Then Q = x^D − Ax^{D−1} + a_{D−2}x^{D−2} + … + a_0 is the minimal polynomial of a Pisot number of degree D. If θ denotes this number, then |θ−A| ≤ s/θ. Moreover Λ(Q) ≤ 1/(A−1−s), with equality if all a_j ≥ 0.

**Corollary 3 (examples for N190(b)).** In each of the following cases 1/a, 1/b are Pisot numbers, log a/log b is irrational, d_a + d_b > 1, and Leb(C_a + λC_b) = 0 for a dense G_δ set of λ ∈ R∖{0}. (A polynomial below has exactly one root > 1; that root is meant.)
(i) 1/a = 3 and 1/b the root > 1 of x^D − 5x^{D−1} + 1 or of x^D − 5x^{D−1} − 1, for every D ≥ 2.
(ii) 1/a = 4 and 1/b the root > 1 of x^D − 4x^{D−1} + 1, for every D ≥ 2 (D = 2: 1/b = 2+√3).
(iii) Neither number an integer: 1/a = (3+√13)/2 and 1/b = 2+√5; or 1/a = (3+√13)/2 and 1/b the root > 1 of x^D − 5x^{D−1} + 1, for every D ≥ 2.
(iv) {1/a, 1/b} = {3,4}, {3,5}, {3,6}, which are all pairs of multiplicatively independent integers ≥ 3 with d_a + d_b > 1. (KNOWN: J. Branch, see Section 8.)

**Corollary 4 (every pair of independent Pisot numbers, larger digit sets).** Let θ_1, θ_2 > 1 be Pisot numbers with log θ_1/log θ_2 irrational and ε > 0. Then there are n, m_1, m_2 ∈ N such that K_i = {Σ_{j≥0} d_jθ_i^{−nj} : d_j ∈ {0,1,…,m_i}} (i = 1,2) satisfy dim_H K_1 + dim_H K_2 > 2 − ε and Leb(K_1 + λK_2) = 0 for a dense G_δ set of λ ∈ R∖{0}.

**Theorem 5 (opposite case; KNOWN in substance: Newhouse, Astels).** Let a, b ∈ (0,1/2) (no arithmetic hypothesis) with a/(1−a) + b/(1−b) ≥ 1, equivalently (1/a−2)(1/b−2) ≤ 1. Then for every λ ≠ 0 the set C_a + λC_b is a finite union of non-degenerate compact intervals. This applies to the Pisot numbers 1/a = 1+√2, 1/b = (3+√5)/2, for which log a/log b is irrational and d_a+d_b > 1.

**Consequence for N190(b)** ("if d_a+d_b > 1, log b/log a ∉ Q and 1/a, 1/b are Pisot, is there λ ≠ 0 with Leb(C_a+λC_b) = 0?"). The answer depends on the pair: it is *yes*, for generic λ, under (1), in particular for infinitely many pairs of non-integers, and *no* for the pairs of Theorem 5.

**Not claimed.** (a) A decision for all Pisot pairs: pairs with (1/a−2)(1/b−2) > 1 for which neither (1) nor, as far as numerics show, its variant in Remark 2 holds stay open, for instance 1/a = 1+√2, 1/b = 5. (b) Anything about λ = 1, that is N190(a); the method cannot reach any algebraic λ (Remark 3). (c) An explicit λ. (d) Novelty of Corollary 3(iv) and of Theorem 5.

---

**Problem id:** N190, part (b) (F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance*, Section 5). **Role:** constructor A, seventeenth pass. **Started** 15:43 PT, target fixed 15:48 PT, 21 Dec 2026. Folder `targets/cantor-sums-pisot/`.

**Status:** Theorems 1, 1′, 2, 5 and Corollaries 3, 4: proved below, complete and self-contained (the only quoted facts are the density of the multiples of an irrational number modulo 1, Baire's theorem, Lebesgue's density theorem, Rouché's theorem, Gauss's lemma, and the dimension formula for self-similar sets with strong separation).

### Claim ledger

| item | status |
|---|---|
| Lemmas 1–3, Theorems 1, 1′, 2, Corollaries 3, 4 | [proved] |
| Theorem 5 | [proved], known in substance |
| Remark 2 (criterion with Λ*) | [proved] |
| Remark 3 (all λ found are transcendental) | [proved] from Baker's theorem |
| Table in Section 7 | [numerical], used for nothing |
| the pairs left over, λ = 1 | open |

## 1. The residues of cθⁿ modulo 1

**Lemma 1.** Let θ be a Pisot number of degree D with minimal polynomial P and conjugates θ = θ^{(1)}, θ^{(2)}, …, θ^{(D)}. Put c = 1/P′(θ) and
 g_n = cθⁿ for n < 0, g_n = −Σ_{j=2}^{D} (θ^{(j)})ⁿ/P′(θ^{(j)}) for n ≥ 0 (an empty sum is 0).
Then c > 0; e_n := cθⁿ − g_n is an integer for every n ∈ Z, and e_n = 0 for n < 0; and Σ_{n∈Z} |g_n| = Λ(P) < ∞.

*Proof.* P is irreducible over Q, so its roots are simple. θ is its largest real root and P(x) → +∞ as x → +∞; hence P′(θ) > 0. Partial fractions give
 1/P(z) = Σ_{j=1}^{D} 1/(P′(θ^{(j)})(z−θ^{(j)})).
*Integrality.* For n < 0, e_n = 0 by definition. For n ≥ 0, e_n = Σ_{j=1}^{D} (θ^{(j)})ⁿ/P′(θ^{(j)}). For |z| > θ expand 1/(z−θ^{(j)}) = Σ_{n≥0} (θ^{(j)})ⁿz^{−n−1}; so 1/P(z) = Σ_{n≥0} e_n z^{−n−1} there. On the other hand P(z) = z^D(1−q(1/z)) with q ∈ Z[w], q(0) = 0, so for large |z| we have 1/P(z) = z^{−D}Σ_{m≥0} q(1/z)^m, a power series in 1/z with integer coefficients. By uniqueness of the coefficients e_n ∈ Z.
*Norm.* On |z| = 1 we have 1/(z−θ) = −Σ_{m≥0} θ^{−m−1}z^m = −Σ_{n<0} θⁿz^{−n−1}, and for j ≥ 2, 1/(z−θ^{(j)}) = Σ_{n≥0} (θ^{(j)})ⁿz^{−n−1}. Hence 1/P(z) = −Σ_{n∈Z} g_nz^{−n−1} on |z| = 1, that is p_{−n−1} = −g_n, and Σ|g_n| = Λ(P). The sum is finite because g_n decays geometrically in both directions. ∎

**Lemma 2.** Let θ_1, θ_2 > 1 with log θ_1/log θ_2 irrational. For every N the set {θ_2^lθ_1^{−k} : k, l ≥ N} is dense in (0,∞).

*Proof.* Put α = log θ_2, β = log θ_1. Let y ∈ R, δ > 0. Since α/β is irrational, there are arbitrarily large l such that the fractional part of (lα−y)/β is < δ/β. Let k be the integer part of (lα−y)/β; if l is large, then k, l ≥ N. Then 0 ≤ lα − kβ − y < δ. ∎

## 2. Proof of Theorems 1 and 1′

Theorem 1 follows from Theorem 1′ with D_1 = D_2 = {0,1}: then C_a = (1−a)K_1, C_b = (1−b)K_2, so C_a+λC_b = (1−a)(K_1 + λ′K_2) with λ′ = λ(1−b)/(1−a), and λ ↦ λ′ is a homeomorphism of R∖{0}.

*Proof of Theorem 1′.* Subtracting min D_i from the digits translates K_i, hence translates K_1+λK_2. So let min D_i = 0, max D_i = w_i. Then K_i ⊂ [0,M_i], M_i = w_iΣ_{j≥0}θ_i^{−j}. Let c_i, g_n^{(i)}, e_n^{(i)} be the objects of Lemma 1 for θ_i, let Λ_i = Λ(P_i), and G_i^± = Σ_{n∈Z} max(±g_n^{(i)},0), so that G_i^+ + G_i^- = Λ_i.

**Step 1 (one set, one scale).** *For i = 1, 2, every k ≥ 0 and every x ∈ K_i,*
 c_iθ_i^k x ∈ [−w_iG_i^-, w_iG_i^+] + Z.
Indeed let x = Σ_{j≥0} d_jθ_i^{−j}, 0 ≤ d_j ≤ w_i, d_j ∈ Z. All series below converge absolutely, and
 c_iθ_i^k x = Σ_{j≥0} d_j c_iθ_i^{k−j} = Σ_{j≥0} d_jg^{(i)}_{k−j} + Σ_{j=0}^{k} d_je^{(i)}_{k−j},
because e^{(i)}_{k−j} = 0 for j > k. The last sum is an integer, and the first one lies in [−w_iG_i^-, w_iG_i^+].

**Step 2 (good parameters).** Let L = w_1Λ_1+w_2Λ_2 < 1, η = (1−L)/4 > 0, t_k = c_1θ_1^k, s_l = c_2θ_2^l. For ς ∈ {1,−1} and k, l ≥ 0 let
 V^ς_{k,l} = {λ ∈ R : ςλ > 0, |t_kλ − ςs_l| < η/M_2}.
If λ ∈ V^ς_{k,l}, x ∈ K_1, y ∈ K_2, then t_k(x+λy) = t_kx + ςs_ly + (t_kλ−ςs_l)y. Here t_kx lies modulo 1 in an interval of length w_1Λ_1, ςs_ly lies modulo 1 in an interval of length w_2Λ_2 (Step 1), both intervals depending only on ς, and the last term has modulus < η. Hence
 (2) t_k(K_1+λK_2) ⊂ J_ς + Z for an interval J_ς of length L+2η = (1+L)/2 < 1.

The set U_N = ⋃_{ς=±1} ⋃_{k,l≥N} V^ς_{k,l} is open. It is dense in R∖{0}: V^ς_{k,l} contains ςs_l/t_k = ς(c_2/c_1)θ_2^lθ_1^{−k}, and these numbers with k, l ≥ N are dense in ς(0,∞) by Lemma 2. By Baire's theorem U = ⋂_{N≥1} U_N is a dense G_δ subset of R∖{0}.

**Step 3 (null sums).** Let λ ∈ U and S = K_1+λK_2, a compact set. There are ς ∈ {1,−1} (the sign of λ) and k_1 < k_2 < … such that (2) holds for k = k_m, m ≥ 1. Suppose Leb(S) > 0 and let u be a Lebesgue density point of S. Put h_m = 1/t_{k_m} → 0 and I_m = [u,u+h_m). The map z ↦ t_{k_m}z sends I_m onto a half-open interval of length 1, whose intersection with J_ς+Z has measure |J_ς| (as |J_ς| < 1). By (2), Leb(S∩I_m) ≤ |J_ς|h_m, so Leb(I_m∖S) ≥ (1−|J_ς|)h_m for all m. This contradicts Leb([u−h,u+h]∖S) = o(h) as h → 0. So Leb(S) = 0 for every λ ∈ U.

**Step 4 (the whole null set is a G_δ).** The function f(λ) = Leb(K_1+λK_2) is upper semicontinuous: if O is open and contains the compact set K_1+λ_0K_2, then K_1+λK_2 ⊂ O for λ near λ_0; take Leb(O) close to f(λ_0). So {λ ≠ 0 : f(λ) = 0} = ⋂_n {λ ≠ 0 : f(λ) < 1/n} is a G_δ set, and it contains the dense set U. ∎

**Remark 1 (integers).** For θ_i = p_i ∈ Z and D_i = {0,…,d_i} the condition is d_1/(p_1−1)+d_2/(p_2−1) < 1. This is exactly the first half of Branch's theorem (Section 8), so Theorem 1′ is an extension of it from integers to Pisot numbers.

**Remark 2 (a weaker sufficient condition).** For a Pisot number θ let ‖·‖ be the distance to the nearest integer and Λ*(θ) = inf_{c>0} Σ_{n∈Z} ‖cθⁿ‖. By Lemma 1, Λ*(θ) ≤ Λ(P). *Theorems 1 and 1′ hold with Λ(P_i) replaced by Λ*(θ_i).* Proof: choose c_i > 0 with w_1Σ‖c_1θ_1ⁿ‖+w_2Σ‖c_2θ_2ⁿ‖ < 1 and let g_n^{(i)} be c_iθ_iⁿ minus its nearest integer e_n^{(i)}. There is n_0 with e_n^{(i)} = 0 for n ≤ −n_0. In Step 1 the correction Σ_{0≤j<k+n_0} d_je_{k−j} is again a finite sum of integers; nothing else changes. By a theorem of Pisot, Σ_n‖cθⁿ‖² < ∞ with θ > 1, c ≠ 0 forces θ to be a Pisot number and c ∈ Q(θ), so this mechanism is confined to Pisot numbers.

**Remark 3 (the λ found are transcendental).** If λ ∈ U then |t_k|λ| − s_l| < η/M_2 for infinitely many pairs (k,l) with k, l → ∞. If λ were algebraic, then the linear form log(|λ|c_1/c_2)+k log θ_1 − l log θ_2 in logarithms of algebraic numbers would be O(θ_2^{−l}) for these pairs; by Baker's theorem it would vanish for all large ones, and two different pairs would give a multiplicative relation between θ_1 and θ_2. So the method says nothing about λ = 1.

## 3. Proof of Theorem 2

(i) On |z| = 1 the series −1/(z−θ) = Σ_{m≥0} θ^{−m−1}z^m and 1/(z−θ^{(j)}) = Σ_{n≥0} (θ^{(j)})ⁿz^{−n−1}, j ≥ 2, have non-negative coefficients and converge absolutely. So has their product −1/P(z). The sum of its coefficients is its value at z = 1, −1/P(1) = 1/|P(1)|. For P = x−N this is 1/(N−1).

(ii) The roots are θ = (A+Δ)/2 and θ′ = (A−Δ)/2 < 0, and P′(θ) = Δ, P′(θ′) = −Δ. In Lemma 1, g_n = θⁿ/Δ for n < 0 and g_n = θ′ⁿ/Δ for n ≥ 0. As −1 < θ′ < 0,
 Λ(P) = (1/Δ)(1/(θ−1) + 1/(1+θ′)) = (1/Δ)·(θ+θ′)/((θ−1)(1+θ′)) = A/(Δ(Δ−B−1)),
since (θ−1)(1+θ′) = θθ′ + θ − θ′ − 1 = −B+Δ−1.

(iii) *Location of the roots.* On |z| = 1, |Q(z)+Az^{D−1}| ≤ 1+s < A = |Az^{D−1}|. By Rouché's theorem Q has D−1 zeros in |z| < 1, none on |z| = 1, and so exactly one zero θ with |θ| > 1. It is real, because Q is real; and Q(1) ≤ 1−A+s < 0 while Q(x) → +∞, so θ > 1. *Irreducibility.* Let Q = FG with non-constant monic F, G ∈ Z[x] (Gauss's lemma). One factor, say F, does not vanish at θ; all its zeros have modulus < 1, so the integer F(0) has modulus < 1, F(0) = 0 and a_0 = Q(0) = 0, a contradiction. So Q is the minimal polynomial of θ and θ is a Pisot number. *Position.* Q(θ) = 0 gives θ−A = −Σ_{j≤D−2} a_jθ^{j−D+1}, so |θ−A| ≤ s/θ. *Norm.* On |z| = 1 write Q(z) = −Az^{D−1}(1−R(z)) with R(z) = (z+Σ_{j≤D−2} a_jz^{j−D+1})/A. The sum of the moduli of the coefficients of R is (1+s)/A < 1, and this norm is submultiplicative, so 1/Q = −A^{−1}z^{1−D}Σ_{m≥0} R^m has norm at most A^{−1}(1−(1+s)/A)^{−1} = 1/(A−1−s). If all a_j ≥ 0, then all coefficients of −1/Q are ≥ 0 and their sum is −1/Q(1) = 1/(A−1−s). ∎

**Remark 4.** For two Pisot numbers as in Theorem 2(i), condition (1) is very simple: the positive integers |P_1(1)|, |P_2(1)| are ≥ 2 and not both equal to 2.

## 4. Proof of Corollary 3

**Lemma 3.** (a) If θ is a Pisot number and n ≥ 1, then Q(θⁿ) = Q(θ), and θⁿ is a Pisot number whose conjugates are the n-th powers of the conjugates of θ, each occurring once. (b) If θ_1, θ_2 are Pisot numbers with Q(θ_1) ≠ Q(θ_2), then log θ_1/log θ_2 is irrational.

*Proof.* (a) Let σ run through the embeddings of Q(θ) into C. If σ(θⁿ) = θⁿ then |σ(θ)| = θ > 1, so σ(θ) = θ. Hence θⁿ has as many conjugates as θ, namely the σ(θ)ⁿ. (b) Otherwise θ_1^m = θ_2^n with m, n ≥ 1, and (a) gives Q(θ_1) = Q(θ_1^m) = Q(θ_2^n) = Q(θ_2). ∎

By Theorem 2: Λ = 1/2, 1/3 for θ = 3, 4; Λ = 1/3 for x^D−5x^{D−1}+1 and Λ ≤ 1/3 for x^D−5x^{D−1}−1; Λ = 1/2 for x^D−4x^{D−1}+1 (all for every D ≥ 2, with s = 1); Λ = 3/(13−2√13) = (13+2√13)/39 < 0.5183 for x²−3x−1, root (3+√13)/2; Λ = 4/(20−4√5) = (5+√5)/20 < 0.3619 for x²−4x−1, root 2+√5.

All numbers used are > 2, so that a, b < 1/2: 3, 4, (3+√13)/2 > 3, 2+√5 > 4, and by |θ−A| ≤ 1/θ < 1 the roots of x^D−5x^{D−1}±1 are > 4 and those of x^D−4x^{D−1}+1 are > 3.

(i) The sum in (1) is ≤ 1/2+1/3 < 1. The degree of θ_2 = 1/b is D ≥ 2, so Q(θ_2) ≠ Q and Lemma 3 applies. For the sign +, Q(x) = x^{D−1}(x−5)+1 > 0 for x ≥ 5, so θ_2 < 5. For the sign −, θ_2−5 = θ_2^{1−D} > 0 and so θ_2−5 < 1/5. Hence d_b > log 2/log 5.2 > 0.42, d_a = log 2/log 3 > 0.63.

(ii) The sum in (1) is 1/3+1/2 < 1; Lemma 3 as before. Q(x) = x^{D−1}(x−4)+1 > 0 for x ≥ 4, so θ_2 < 4, d_b > 1/2 = d_a.

(iii) The sum in (1) is < 0.5183+0.3619 < 1, respectively < 0.5183+0.3334 < 1. *Independence.* Q(√13) ≠ Q(√5). In the second family, if D ≥ 3 the degrees 2 and D differ, and if D = 2 then 1/b = (5+√21)/2 and Q(√21) ≠ Q(√13); so Lemma 3 applies. *Dimensions.* (3+√13)/2 < 3.3028 gives d_a > 0.58 (0.58·log 3.3028 < 0.69297 < log 2). For 2+√5 < 4.2361, d_b > 0.48 (0.48·log 4.2361 < 0.69296). For the family θ_2 < 5 as in (i), and d_b > log 2/log 5 > 0.43. So d_a+d_b > 1.01.

(iv) 1/2+1/3, 1/2+1/4, 1/2+1/5 are < 1, and 3 is multiplicatively independent of 4, 5, 6. Dimension sums: 1.130…, 1.061…, 1.017…. If 3 ≤ M < N are integers with log 2/log M+log 2/log N > 1, then M = 3 (for M ≥ 4 the sum is < 1) and log N < log 2/(1−log_3 2) < 1.879, so N ≤ 6. ∎

## 5. Proof of Corollary 4

By Lemma 3(a), θ_iⁿ is a Pisot number whose minimal polynomial P_i^{(n)} has the roots (θ_i^{(j)})ⁿ. Since the norm Σ|p_n| is submultiplicative and 1/(z−w) has norm 1/(|w|−1) for |w| > 1 and 1/(1−|w|) for |w| < 1,
 Λ(P_i^{(n)}) ≤ (θ_iⁿ−1)^{−1} Π_{j≥2} (1−|θ_i^{(j)}|ⁿ)^{−1} = θ_i^{−n}(1+o(1)) (n → ∞).
Let m_i = ⌊θ_iⁿ/3⌋. Then m_1Λ(P_1^{(n)})+m_2Λ(P_2^{(n)}) ≤ 2/3+o(1) < 1 for large n, and log θ_1ⁿ/log θ_2ⁿ is irrational. Theorem 1′ for the bases θ_1ⁿ, θ_2ⁿ and the digit sets {0,…,m_i} gives the null sums. Moreover K_i ⊂ [0,ρ_i], ρ_i = m_i/(1−θ_i^{−n}), and K_i = ⋃_{d=0}^{m_i} (d+θ_i^{−n}K_i), where θ_i^{−n}K_i ⊂ [0,m_i/(θ_iⁿ−1)] and m_i/(θ_iⁿ−1) < 1 for large n. So the pieces are disjoint and dim_H K_i = log(m_i+1)/(n log θ_i) → 1. ∎

## 6. Proof of Theorem 5

Put α = a/(1−a), β = b/(1−b); α+β ≥ 1. (With p = 1/a, q = 1/b: 1/(p−1)+1/(q−1) ≥ 1 ⟺ (p−1)(q−1) ≤ (p−1)+(q−1) ⟺ (p−2)(q−2) ≤ 1.) Since C_b = 1−C_b, C_a−λC_b = (C_a+λC_b)−λ, so let λ > 0. C_a+λC_b is the set of all subsums of the family u_i = (1−a)a^i, v_j = λ(1−b)b^j (i, j ≥ 0). Note Σ_{i′>i}u_{i′} = αu_i and Σ_{j′>j}v_{j′} = βv_j. Arrange the family in a non-increasing sequence w_1 ≥ w_2 ≥ …, and let R_n = Σ_{m>n}w_m.

*Tail estimate: R_n ≥ w_n for all large n.* Let w_n = u_i with u_i ≤ v_0. All u_{i′}, i′ > i, come after w_n and contribute αu_i. Let j_0 be the least j with v_j < u_i; then j_0 ≥ 1, v_{j_0−1} ≥ u_i, and all v_j with j ≥ j_0 come after w_n because they are strictly smaller. They contribute βv_{j_0−1} ≥ βu_i. So R_n ≥ (α+β)u_i ≥ w_n. The case w_n = v_j ≤ u_0 is the same with the roles exchanged. Only finitely many n are excluded.

*Kakeya's lemma.* Let n_0 be such that R_n ≥ w_n for n > n_0. Then the subsums of (w_n)_{n>n_0} fill [0,R_{n_0}]: given x_{n_0} ∈ [0,R_{n_0}], put x_n = x_{n−1}−w_n if x_{n−1} ≥ w_n and x_n = x_{n−1} otherwise. By induction 0 ≤ x_n ≤ R_n: in the first case x_n ≤ R_{n−1}−w_n = R_n, in the second x_n < w_n ≤ R_n. As R_n → 0, x_{n_0} is the sum of the w_n that were subtracted.

So C_a+λC_b is the union of the 2^{n_0} translates of [0,R_{n_0}] by the subsums of w_1, …, w_{n_0}, and R_{n_0} > 0.

*Example.* 1+√2 (root of x²−2x−1) and (3+√5)/2 (root of x²−3x+1) are Pisot numbers, both > 2; (√2−1)((√5−1)/2) = 0.255… ≤ 1; Q(√2) ≠ Q(√5) and Lemma 3 gives the irrationality; d_a+d_b = 0.786…+0.720… > 1. ∎

**Remark 5.** For the pairs of Theorem 5 that are Pisot and independent, Theorem 4.1 of the source still gives a dense G_δ of λ for which the natural measure on C_a+λC_b is singular, although its support is a finite union of intervals. So singularity of the natural measures and null supports are different phenomena within the class of Pisot pairs.

## 7. What this means for N190 and what stays open

* The sheet lists as open "part (b) for pairs of Pisot numbers 1/a, 1/b that are not both integers". Corollary 3(i)–(iii) gives infinitely many such pairs with a positive answer, Theorem 5 gives pairs with a negative answer. For supercritical pairs the null sums of Corollary 3 still have Hausdorff dimension 1 (Peres–Shmerkin, Theorem 2, applied to C_a and λC_b), and the null set of λ, although a dense G_δ, has Hausdorff dimension 0 (Shmerkin–Solomyak, Theorem E).
* **Range of the criteria** [numerical, floating point; `code_A/check_pisot.py`]. Among the pairs of Pisot numbers > 2 of degree ≤ 2 that are independent with d_a+d_b > 1 (both numbers are then < 26) the count is as follows.

| pairs {1/a,1/b}, degrees ≤ 2 | number |
|---|---|
| all independent pairs with d_a+d_b > 1 | 888 |
| null for generic λ by Theorem 1 | 373 (337 with no integer, 33 with one integer, 3 with two) |
| null for generic λ by Remark 2, not by Theorem 1 | 159 |
| intervals for every λ by Theorem 5 | 18 |
| left over | 338 |

* **Open:** the remaining Pisot pairs. A natural test case is 1/a = 1+√2, 1/b = 5: here (1/a−2)(1/b−2) = 1.24… > 1, Λ(x²−2x−1)+Λ(x−5) = 0.853…+0.25 > 1, and no better multiplier c was found. For integers the two conditions Λ_1+Λ_2 < 1 and (1/a−2)(1/b−2) ≤ 1 are complementary; for general Pisot numbers they are not. The exact statement that the method needs is this: for some c_i > 0 with Σ_n‖c_iθ_iⁿ‖ < ∞ the set S_1+S_2, S_i = {Σ_n ω_ng_n^{(i)} : ω ∈ {0,1}^Z}, is not all of R/Z. Condition (1) is the case where S_1+S_2 lies in an arc shorter than the circle. For the 338 pairs left over no gap of S_1+S_2 was seen for the four smallest multipliers of each number [numerical, resolution 10^{−4}]; so for these pairs a new idea seems to be needed, in one direction or the other.
* **Open:** N190(a), λ = 1 (see Remark 3).

## 8. Literature and credit

*Read (statements checked in the texts):* Nazarov–Peres–Shmerkin, arXiv:0905.3850 (Theorem 4.1, Lemma 4.2, Section 5); Shmerkin–Solomyak, arXiv:1406.0204 (Theorems D, E); Shmerkin, arXiv:1303.3992 (Theorem 1.3 and the remark that the exceptional set contains the reciprocals of Pisot numbers); Peres–Shmerkin, arXiv:0705.2628; J. Branch, *Zero-length projections of independent Cantor sets*, preprint, version 1.0.1, 1 Dec 2026 (unrefereed, public repository); Anonymous, *Zero-length projections of multiplicatively invariant sets*, preprint 2612.02339, 7 Dec 2026 (unrefereed); Y. Miwa, arXiv:2609.03400 (Theorem 1.1); A. Rapaport, arXiv:1502.05248 (Theorem 6: slices of C_a×C_b for Pisot pairs; it uses the singular measures and does not discuss null sums).

*Credit.*
- **Integers.** Branch, Theorem 1: for K_{p,d} = {Σ_{i≥1}a_ip^{−i} : 0 ≤ a_i ≤ d}, s = d/(p−1), t = e/(q−1): if s+t < 1 and p, q are independent, then K_{p,d}+λK_{q,e} is null for a dense G_δ of λ > 0; if s+t ≥ 1 it is a finite union of intervals for every λ > 0. This contains Corollary 3(iv) and suggests the shape of Theorems 1′ and 5; its Section 3 (examples with dimension arbitrarily close to two) contains the integer case of Corollary 4, up to the choice of digits. The anonymous preprint (Theorem 3.2) treats compact A, B with aA ⊂ A+Z, bB ⊂ B+Z, a, b integers. In both papers multiplication by the integer base maps the set into itself modulo 1. For a non-integer Pisot number this is false, and Lemma 1 replaces it.
- **Generic λ.** The choice of λ by Baire's theorem from near coincidences λ ≈ s_l/t_k is Lemma 4.2 of the source (there with λa^{−n} ≈ b^{−m}; here the constant c_2/c_1 is inserted).
- **Pisot numbers.** That cθⁿ is summably close to integers for c ∈ Q(θ) suitable is classical (Pisot, Salem) and is the way in which C_a is shown to be a set of uniqueness (Salem–Zygmund, Pyatetskii-Shapiro).
- **Theorem 5.** (1/a−2)(1/b−2) ≤ 1 says that the product of the thicknesses 1/(1/a−2), 1/(1/b−2) is ≥ 1; the conclusion is known from Newhouse's gap lemma and Astels's theorem. The proof is included for completeness.

*New, to the best of my knowledge:* Theorem 1, Theorem 1′ for non-integer Pisot numbers, Theorem 2 in this context, Corollary 3(i)–(iii), Corollary 4, and the observation that the answer to (b) depends on the Pisot pair.

*Searched (Dec 2026):* the citation lists of the source (two citation indexes, 14 and 40 entries), keyword scans of 46 papers from these lists for "Pisot", 18 web queries (Pisot, sums of Cantor sets, zero measure, dense G_δ, H-sets, uniqueness sets, quadratic Pisot numbers). No statement about null sums for non-integer Pisot pairs was found. *Not opened:* journal versions of Pourbarat's papers on sums of affine Cantor sets, Moreira–Yoccoz, and part of one citation list.

## 9. Steps an auditor should attack hardest

1. **Lemma 1:** index and sign conventions; e_n = 0 for n < 0 and e_n ∈ Z for n ≥ 0; the identity p_{−n−1} = −g_n; the case D = 1.
2. **Step 1 of the proof of Theorem 1′:** splitting the infinite sum into Σd_jg_{k−j} and a finite sum of integers. Together with Lemma 1 this is the only place where the Pisot property enters.
3. **Step 3:** the same λ must satisfy (2) for infinitely many k; a fixed gap of proportion (1−L)/2 at each of these scales next to a density point.
4. **Corollary 3(iii):** independence by fields (Lemma 3) and the numerical inequalities d_a > 0.58, d_b > 0.43.
5. **Theorem 2(iii):** irreducibility (uses a_0 ≠ 0) and the norm bound.
6. **Theorem 5:** ties in the ordering, and the exclusion of the first terms with u_i > v_0 or v_j > u_0.
7. **Novelty:** a statement about non-integer Pisot pairs in a source that I did not find.

## 10. Proposed text for the sheet

Changes: (1) add `\newtheorem*{theorem*}{Theorem}` to the preamble; (2) replace the line "Our progress" in the header; (3) replace the section "Our progress"; (4) add two bibliography entries, and in the entry of Branch replace "cited from [An26]" by "text of version 1.0.1 read on 21 December 2026". In "Previous results" the item on integers can now cite Branch directly (the text of version 1.0.1 was located in a public repository and read on 21 Dec 2026); its Theorem 1 also says that C_{1/p}+λC_{1/q} is a finite union of intervals for every λ > 0 if 1/(p−1)+1/(q−1) ≥ 1. In "What remains open" the last clause becomes: "and part (b) for the pairs of Pisot numbers that are not covered by the theorem of the next section". The text below was compiled with the present preamble (no errors, no warnings).

```latex
% header
\textbf{Our progress:} Partial. For Pisot numbers $1/a$, $1/b$ that are not both integers the answer to (b) depends on the pair: positive for infinitely many pairs, negative for others (December 2026, not refereed).

\section{Our progress}
\emph{December 2026, not refereed. Part (b) for pairs that are not both integers: the answer depends on the pair.} For a Pisot number $\theta$ with minimal polynomial $P$ write $1/P(z)=\sum_{n\in\Z}p_nz^n$ on $|z|=1$ and put $\Lambda(\theta)=\sum_{n\in\Z}|p_n|<\infty$.
\begin{theorem*}
Let $0<a,b<1/2$.
\begin{itemize}
\item[(i)] If $1/a$, $1/b$ are Pisot numbers, $\log b/\log a\notin\mathbb Q$ and $\Lambda(1/a)+\Lambda(1/b)<1$, then $\{\lambda\neq0:\mathrm{Leb}(C_a+\lambda C_b)=0\}$ is a dense $G_\delta$ subset of $\R\setminus\{0\}$.
\item[(ii)] \textup{(Known: Newhouse \cite{New}, Astels \cite{Ast}.)} If $(1/a-2)(1/b-2)\le1$, then $C_a+\lambda C_b$ is a finite union of nondegenerate intervals for every $\lambda\neq0$.
\end{itemize}
\end{theorem*}
\noindent\textbf{Values and examples.} $\Lambda(N)=1/(N-1)$ for integers. If all conjugates of $\theta$ except $\theta$ are positive, then $\Lambda(\theta)=1/|P(1)|$. If $P=x^2-Ax-B$ with integers $A,B\ge1$, then $\Lambda(\theta)=A/(\Delta(\Delta-B-1))$, $\Delta=\sqrt{A^2+4B}$. If $P=x^D-Ax^{D-1}+\sum_{j\le D-2}a_jx^j$ with integers $a_j$, $a_0\neq0$, $A>1+s$, $s=\sum|a_j|$, then $P$ is the minimal polynomial of a Pisot number $\theta$ and $\Lambda(\theta)\le1/(A-1-s)$. So (i) applies, with $d_a+d_b>1$, to the pairs $(1/a,1/b)$
\begin{itemize}
\item $(3,\theta)$ with $\theta^D-5\theta^{D-1}\pm1=0$, and $(4,\theta)$ with $\theta^D-4\theta^{D-1}+1=0$, $\theta>1$, for every $D\ge2$; for instance $(4,2+\sqrt3)$;
\item $\bigl(\tfrac{3+\sqrt{13}}2,2+\sqrt5\bigr)$ and $\bigl(\tfrac{3+\sqrt{13}}2,\theta\bigr)$ with $\theta^D-5\theta^{D-1}+1=0$, $\theta>1$, for every $D\ge2$ (no integers).
\end{itemize}
Part (ii) applies to the Pisot pair $\bigl(1+\sqrt2,\tfrac{3+\sqrt5}2\bigr)$, for which $d_a+d_b>1$ and $\log b/\log a\notin\mathbb Q$. So (b) has a positive answer for some pairs of Pisot numbers and a negative one for others.

\noindent\textbf{Proof of (i).} Let $\theta=1/a$ have the conjugates $\theta,\theta^{(2)},\dots,\theta^{(D)}$, $c=1/P'(\theta)>0$, $g_n=c\theta^n$ for $n<0$ and $g_n=-\sum_{j\ge2}(\theta^{(j)})^n/P'(\theta^{(j)})$ for $n\ge0$. By partial fractions $1/P(z)=-\sum_{n\in\Z}g_nz^{-n-1}$ on $|z|=1$, so $\sum_n|g_n|=\Lambda(\theta)$; and for $n\ge0$ the number $c\theta^n-g_n$ is the coefficient of $z^{-n-1}$ in the expansion of $1/P$ at infinity, hence an integer. If $t_k=c\theta^k/(1-a)$ and $x=(1-a)\sum_{j\ge0}\omega_ja^j\in C_a$, then $t_kx=\sum_j\omega_jc\theta^{k-j}\in\sum_j\omega_jg_{k-j}+\Z$, so $t_kC_a$ lies modulo $1$ in an interval of length $\Lambda(1/a)$, for every $k\ge0$. Let $s_l$ be the analogous numbers for $b$, so that $s_lC_b$ lies modulo $1$ in an interval of length $\Lambda(1/b)$. Let $L=\Lambda(1/a)+\Lambda(1/b)$ and $\eta=(1-L)/4$. If $|t_k\lambda-s_l|<\eta$, then $t_k(x+\lambda y)=t_kx+s_ly+(t_k\lambda-s_l)y$ shows that $t_k(C_a+\lambda C_b)$ lies modulo $1$ in an interval of length $(1+L)/2<1$. By Baire's theorem and the density of $\{(1/b)^l(1/a)^{-k}:k,l\ge N\}$ in $(0,\infty)$, for a dense $G_\delta$ set of $\lambda>0$ this happens for infinitely many $k$. For such $\lambda$ the set $C_a+\lambda C_b$ misses a fixed proportion of every interval of length $1/t_k$, for infinitely many $k$, and so it has no density point. Negative $\lambda$ reduce to positive ones since $C_b=1-C_b$, and the whole null set is $G_\delta$ because $\lambda\mapsto\mathrm{Leb}(C_a+\lambda C_b)$ is upper semicontinuous.

\noindent\textbf{Every independent pair, larger digit sets.} The same proof gives: if $\theta_1,\theta_2$ are Pisot numbers with $\log\theta_1/\log\theta_2\notin\mathbb Q$ and $\varepsilon>0$, then for suitable $n,m_1,m_2$ the sets $K_i=\{\sum_{j\ge0}d_j\theta_i^{-nj}:0\le d_j\le m_i\}$ satisfy $\dim_HK_1+\dim_HK_2>2-\varepsilon$ and $\mathrm{Leb}(K_1+\lambda K_2)=0$ for a dense $G_\delta$ set of $\lambda$. For integers this is due to Branch \cite{Bra26}.

\noindent\textbf{What remains open.} Part (b) for the other Pisot pairs with $d_a+d_b>1$, $\log b/\log a\notin\mathbb Q$, for example $(1+\sqrt2,5)$. The method says nothing about $\lambda=1$: by Baker's theorem every $\lambda$ that it produces is transcendental.

% bibliography
\bibitem{New} S.~E.~Newhouse, \emph{The abundance of wild hyperbolic sets and nonsmooth stable sets for diffeomorphisms}, Publ.\ Math.\ IH\'ES \textbf{50} (1979), 101--151.
\bibitem{Ast} S.~Astels, \emph{Thickness measures for Cantor sets}, Electron.\ Res.\ Announc.\ Amer.\ Math.\ Soc.\ \textbf{5} (1999), 108--111.
```

## 11. Log (PT, 21 Dec 2026)

- 15:43 read the brief; 15:48 target fixed, folder created; exploration of the pairs of degree ≤ 2.
- 15:49 first version of this file (box "Claims" only).
- 15:52 `code_A/check_pisot.py`: values of Λ, containment (2) for random points in 300-digit arithmetic, first table.
- 15:55 statements of the cited papers checked in the texts; Rapaport's Theorem 6 read (slices, no overlap).
- 15:58 full version with general digit sets (Theorem 1′, Corollary 4); constants of Section 4 recomputed.
- 16:00 script extended (counts for Theorem 1 and Remark 2 separately, search for gaps in the pairs left over); sheet text compiled.
- 16:05 all proofs reread against the sources; wording of "Not claimed" and of the credit for Corollary 4 made precise.
- 16:10 small clarifications (Theorem 2(iii), all numbers in Corollary 3 are > 2, quoted facts), sheet text recompiled.

## 12. Corrections after the audits (21 December 2026; credits and wording only)

No proof was changed. The texts below replace the corresponding sentences of Sections 2, 7, 8 and of the claims.

1. *Pisot numbers.* Step 1 for one set is classical. Salem (Trans. AMS 63 (1948), 595–598) writes λθ^m = c_m+δ_m with integers c_m, where λ = T(θ)/P′(θ), T ∈ Z[z], and shows that the set of the points Σ_{j≥1} ε_jθ^{−j} is of type H, so that C_a is a set of uniqueness, if (1) Σ_{m≥0}|δ_m| + λ/(θ−1) < 1. For T = 1 this is Λ(P) < 1; for general T it implies Σ_n‖cθⁿ‖ < 1 with c = λ, the one-set form of the condition in Remark 2. His final remark (large powers of θ) is the one-set form of the step θ → θⁿ in Corollary 4. That C_a is a set of uniqueness for every Pisot number 1/a is due to Salem and Zygmund (1955).
2. *Integers.* The anonymous preprint (Theorem 3.2) treats all compact A, B with aA ⊂ A+Z, bB ⊂ B+Z (a, b independent integers) for which A+B does not cover R/Z; this contains Theorem 1′ for integer bases and arbitrary digit sets. In both papers multiplication by the integer base maps the set into itself modulo 1. For a non-integer Pisot number this is false, and Lemma 1 replaces it.
3. *New as far as we can tell:* Theorems 1 and 1′ for pairs that are not both integers, Corollary 3(i)–(iii), Corollary 4 for pairs that are not both integers. The irreducibility in Theorem 2(iii) is Perron's criterion (J. reine angew. Math. 132 (1907)).
4. *Theorem 5.* After cutting C_a and λC_b into pieces of comparable size this is Astels, Trans. AMS 352 (2000), Theorem 2.2(1); part of it goes back to Newhouse.
5. *Remark 3, last sentence.* The method says nothing about algebraic λ.
6. *Section 10* is replaced by the text on the sheet N190.

