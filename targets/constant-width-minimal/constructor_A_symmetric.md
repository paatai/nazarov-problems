Curated by Paata Ivanisvili

# N122, second result: the exact exponential rate among symmetric bodies of constant width

Constructor A. Problem N122 (Blaschke–Lebesgue problem, n ≥ 3), item (4), symmetric subclasses. 22 December 2026, first complete version 04:01 PT. Companion of `constructor_A.md` (existence of the limit r_∞); independent of it except for Lemma 1.

**Status: PROVED.** Arman, Bondarenko, Nazarov, Prymak and Radchenko (2025) constructed bodies M_n ⊂ R^n of constant width 2 with volume (0.89071…+o(1))^n Vol(B^n). M_n is invariant under permutations of the coordinates; its projection U_n (Arman, Bondarenko, Prymak, Radchenko 2025) has the symmetries of a regular simplex. We prove that no body of constant width 2 with one of these symmetries has an exponentially smaller volume: 0.89071… is the exact rate in both classes. It is enough that K is invariant under permutations inside blocks of coordinates, if the number of blocks is o(n/log n). There is also an exact statement in every fixed dimension: M_n minimizes the maximum over K of the product of the consecutive gaps of the ordered coordinates. Question 1.3 of Arman, Bondarenko, Prymak and Radchenko asks whether U_n has the least volume among the bodies of constant width with the symmetries of a regular simplex. According to unrefereed texts of 2026 the answer is yes for n = 3 and no for every fixed n ≥ 4 (it is yes for n = 2). Theorem 5 (c) below says that on the exponential scale the answer is yes. Not claimed: that M_n minimizes the volume in its class in a fixed dimension, or anything about bodies without symmetry.

## 1. Claims

> **Definitions.** B^n is the unit ball, κ_n its volume. For v ∈ R^n let v_+ and v_− be the vectors of the positive and negative parts of the coordinates, v = v_+ − v_−. Let
> M_n = {v ∈ R^n : |v_+|² + (|v_−| + √2)² ≤ 4}.
> (By Arman et al. this is a body of constant width 2.) Let r_0 = max{½(a^{2/3} + b^{2/3})^{3/2} : a, b ≥ 0, a² + (b+√2)² ≤ 4} = 0.89071….
> Let the set {1,…,n} be divided into k blocks of sizes n_1,…,n_k, and let G ≅ S_{n_1} × … × S_{n_k} be the group of all permutations of the coordinates that preserve every block (k = 1: G = S_n). For x ∈ R^n let gap_G(x) be the product, over all blocks b, of the n_b − 1 differences of consecutive numbers in the ordered list of the coordinates of x in the block b. For a compact set K let Φ_G(K) = max_{x∈K} gap_G(x).
>
> **Theorem 5.** (a) Let K ⊂ R^n be a G-invariant body of constant width 2. Then Φ_G(K) ≥ Φ_G(M_n). (Every n, every G.)
> (b) Let G_n have k_n blocks, k_n (log n)/n → 0. Then Vol K ≥ e^{−o(n)} Vol M_n for all G_n-invariant bodies K ⊂ R^n of constant width 2, where o(n) does not depend on K. So the smallest effective radius in this class tends to r_0.
> (c) The smallest effective radius of a body of constant width 2 in R^n with the symmetries of a regular n-simplex tends to r_0. So the bodies U_n are asymptotically optimal, in the exponential sense, in this class.

## 2. Ledger

| claim | tag |
|---|---|
| Theorem 5 (a) | [proved] Section 4 |
| Lemma 7 (volume and gaps) | [proved] Section 5 |
| Theorem 5 (b), (c) | [proved] Section 6; uses from the literature only that M_n has constant width 2 and the bound limsup r(M_n) ≤ 0.89071… |
| checks by computer: `code_A/check_symmetric.py` (the vector Q for 8000 random data; Theorem 5 (a) for nine bodies in R^3) | not part of the proofs |
| the same for bodies of symmetric matrices invariant under conjugation, with the cone of positive semidefinite matrices in place of the orthant (rate about 0.912) | [remark, proof only indicated] Section 7 |

## 3. Facts used

**Lemma 1 (from `constructor_A.md`).** Let K have constant width 2. Then |x−y| ≤ 2 for x, y ∈ K. For every unit vector u there is exactly one p(u) ∈ K with ⟨p(u),u⟩ = h_K(u), and p(−u) = p(u) − 2u. If the smallest ball containing K has centre 0, then K ⊂ √2·B^n and (2−√2)B^n ⊂ K.
(Last inclusion: if |x| ≤ 2−√2 then |x−q| ≤ 2 for all q ∈ K, and K = {x : |x−q| ≤ 2 for all q ∈ K}.)

**Lemma 6 (extension; classical).** Let S ⊂ R be finite and a: S → R with |a(s)−a(s')| ≤ |s−s'|. Then a extends to a function A: R → R with |A(t)−A(t')| ≤ |t−t'|. (A(t) = min_{s∈S}(a(s)+|t−s|).)

## 4. Proof of Theorem 5 (a)

Order the coordinates in each block b; write x^b_1,…,x^b_{n_b}. Let C be the open set of x with x^b_1 < … < x^b_{n_b} for every b. On C let
E(x) = log gap_G(x) = Σ_b Σ_{i<n_b} log(x^b_{i+1} − x^b_i),
a concave function. If all n_b = 1, there is nothing to prove.

*Step 1: a maximizer and its antipode.* K has interior points and is G-invariant, so K∩C ≠ ∅. E is bounded above on K∩C and tends to −∞ when a point of K∩C approaches the boundary of C, so E attains its maximum over K∩C at some X ∈ K∩C, and E(X) = log Φ_G(K). Let N = ∇E(X). For x ∈ K the points X + t(x−X) with small t > 0 are in K∩C, so ⟨N, x−X⟩ ≤ 0. Let G^b_i = X^b_{i+1} − X^b_i. For every x ∈ R^n
⟨N,x⟩ = Σ_b Σ_{i<n_b} (x^b_{i+1} − x^b_i)/G^b_i. (4.1)
So ⟨N,X⟩ = n − k > 0 and N ≠ 0. Let w = N/|N|. Then X = p(w), and Z := X − 2w = p(−w) ∈ K.
Let i < j be two indices in the same block and let τ be the transposition of these coordinates. From τX ∈ K we get ⟨X−τX,w⟩ ≥ 0, i.e. (X_i−X_j)(w_i−w_j) ≥ 0, so w_i ≤ w_j. From τZ ∈ K we get ⟨Z−τZ,−w⟩ ≥ 0, i.e. (Z_i−Z_j)(w_i−w_j) ≤ 0. So Z_i ≥ Z_j if w_i < w_j. If w_i = w_j, then ⟨τZ,−w⟩ = ⟨Z,−w⟩ and τZ = Z by uniqueness, so Z_i = Z_j. Hence P := −Z is nondecreasing in every block, and
X + P = 2w. (4.2)
Let rev ∈ G be the reversal of the order in every block. Since rev Z ∈ K,
|P − rev P| = |Z − rev Z| ≤ 2. (4.3)

*Step 2: a comparison principle.* Let Q ∈ C and |P+Q| ≤ 2. Then E(Q) ≤ E(X). Indeed ⟨P+Q,w⟩ ≤ 2 and ⟨P,w⟩ = 2 − ⟨X,w⟩ by (4.2), so ⟨Q,w⟩ ≤ ⟨X,w⟩, that is ⟨N,Q−X⟩ ≤ 0, and E is concave on C.

*Step 3: choice of Q.* Let y ∈ M_n∩C be arbitrary. We construct Q ∈ C with E(Q) ≥ E(y) and |P+Q| ≤ 2. By Step 2 this gives E(y) ≤ E(X), and since y is arbitrary, Φ_G(M_n) ≤ Φ_G(K).
We work in one block b and omit b; let ν = n_b and ℓ = ⌊ν/2⌋. For 1 ≤ j ≤ ℓ let up(j) = ν−ℓ+j and lo(j) = ν+1−up(j) = ℓ+1−j. If ν is odd, the remaining index is mid = ℓ+1. Put
s_j = (P_{up(j)} − P_{lo(j)})/2 ≥ 0, a_j = (P_{up(j)} + P_{lo(j)})/2,
σ_j = (y_{up(j)} − y_{lo(j)})/2 > 0, α_j = (y_{up(j)} + y_{lo(j)})/2,
and, if ν is odd, s_0 = 0, a_0 = P_mid, σ_0 = 0, α_0 = y_mid. Let i < j. Since P is nondecreasing, (a_j−a_i)+(s_j−s_i) = P_{up(j)} − P_{up(i)} ≥ 0 and (a_j−a_i)−(s_j−s_i) = P_{lo(j)} − P_{lo(i)} ≤ 0 (with up(0) = lo(0) = mid). So |a_j − a_i| ≤ s_j − s_i, and by Lemma 6 there is A: R → R with |A(t)−A(t')| ≤ |t−t'| and a_j = A(s_j) for all j. In the same way, now with strict inequalities,
|α_j − α_i| < σ_j − σ_i for i < j. (4.4)
Define
**Q_{up(j)} = σ_j − A(α_j), Q_{lo(j)} = −σ_j − A(α_j)**, and Q_mid = −A(α_0) if ν is odd.

*Q is increasing and E(Q) ≥ E(y).* For consecutive j, j+1 (j ≥ 1, or j ≥ 0 if ν is odd) let Δσ = σ_{j+1}−σ_j > 0, Δα = α_{j+1}−α_j, ΔA = A(α_{j+1})−A(α_j); by (4.4) |ΔA| ≤ |Δα| < Δσ. The gap of Q between up(j) and up(j+1) is Δσ − ΔA > 0 and the gap between lo(j+1) and lo(j) is Δσ + ΔA > 0; for y these gaps are Δσ + Δα and Δσ − Δα. So the product of the two gaps is (Δσ)² − (ΔA)² ≥ (Δσ)² − (Δα)². If ν is even there is one more gap, between lo(1) and up(1); it is 2σ_1 for Q and for y. So the product of all gaps of Q is at least that of y.

*|P+Q| ≤ 2.* We have
P_{up(j)} + Q_{up(j)} = (s_j+σ_j) + (A(s_j)−A(α_j)), P_{lo(j)} + Q_{lo(j)} = −(s_j+σ_j) + (A(s_j)−A(α_j)),
and P_mid + Q_mid = A(0) − A(α_0). The mixed terms cancel:
Σ_{i in block} (P_i+Q_i)² ≤ Σ_{j=1}^ℓ [2(s_j+σ_j)² + 2(s_j−α_j)²] + α_0² (last term only if ν is odd)
 = Σ_{i in block} y_i² + 4Σ_j s_j² + 4Σ_j s_j(σ_j−α_j),
and σ_j − α_j = −y_{lo(j)} ≤ (y_{lo(j)})_−. Now sum over the blocks. Let |s|² be the sum of all s_j². By (4.3), 4 ≥ |P−rev P|² = 2Σ(2s_j)² = 8|s|², so |s|² ≤ ½. By the Cauchy–Schwarz inequality
|P+Q|² ≤ |y|² + 4|s|² + 4|s||y_−| ≤ |y|² + 2 + 2√2|y_−| = |y_+|² + (|y_−|+√2)² ≤ 4,
because y ∈ M_n. ∎

*Remark.* The point is the choice −A(α_j) instead of −α_j: the body K prescribes a 1-Lipschitz function A, the distances to P do not increase if α is replaced by A(α), and the gaps can only grow in the mean. For K = M_n one has A(t) = t for t ≥ 0.

## 5. Volume and gaps

**Lemma 7.** Let 0 < ρ < R' and let G_n be as above with k_n blocks, k_n(log n)/n → 0. For all G_n-invariant convex bodies K with ρB^n ⊂ K ⊂ R'B^n
Vol K = e^{n+o(n)} (∏_b n_b!) Φ_G(K), with o(n) depending only on n, (k_n), ρ and R'.

*Proof.* Let X, G^b_i, N be as in Step 1 of Section 4 (only convexity and G-invariance were used for them and for (4.1)). Vol K = (∏ n_b!) Vol(K∩C).
*Upper bound.* For x ∈ K∩C, (4.1) and ⟨N,x⟩ ≤ ⟨N,X⟩ give Σ_bΣ_i (x^b_{i+1}−x^b_i)/G^b_i ≤ n−k. In the coordinates x^b_1 ∈ [−R',R'] and g^b_i = x^b_{i+1}−x^b_i (determinant 1) this set lies in the product of a cube of side 2R' and a simplex, so Vol(K∩C) ≤ (2R')^k ((n−k)^{n−k}/(n−k)!) ∏G^b_i ≤ (2R')^k e^{n−k} Φ_G(K), and k = o(n).
*Lower bound.* Let c = max(√2·R',1). Σ_b (X^b_{n_b} − X^b_1) ≤ Σ_b √2|X^b| ≤ √(2k)|X| ≤ c√k. Fix an integer m ≥ 1 and ε ∈ (0,1], and let η = ε/(m c√k) ≤ 1. In every block b form the groups J = {(q−1)m+1,…,qm}, 1 ≤ q ≤ ⌊(n_b−1)/m⌋, with the intervals I_J = [X^b_{(q−1)m+1}, X^b_{qm+1}] of length ℓ_J = Σ_{i∈J} G^b_i. Call J short if ℓ_J ≤ η. All indices that are not in a short group are called single: the at most m last indices of each block, and those in the at most c√k/η groups that are not short. Their number s satisfies s ≤ m(k + c√k/η) = m(k + c²km/ε) ≤ 2c²m²k/ε. To a single index i of the block b assign the interval [X^b_i, X^b_i+τ], τ = min(G^b_i,η) if i < n_b, τ = η if i = n_b. In each block these intervals, and the I_J of the short groups, have disjoint interiors.
Let T be the set of all y ∈ R^n such that in every block each I_J with J short contains exactly m coordinates of the block, and each interval of a single index exactly one. Then
Vol T = ∏_b n_b! · ∏_{J short} (ℓ_J^m/m!) · ∏_{single} τ.
By the inequality between the means ℓ_J^m ≥ m^m ∏_{i∈J}G^b_i, and m^m/m! ≥ e^m/(e√m). Since G^b_i ≤ c√k, τ ≥ G^b_i η/(c√k) for i < n_b, and τ ≥ η/(c√k) for i = n_b. The short groups contain n−s indices, and there are at most n/m of them. So
Vol T ≥ ∏_b n_b! · Φ_G(K) · e^{n−s} (e√m)^{−n/m} (η/(c√k))^s. (5.1)
For y ∈ T let y* be the vector with the coordinates of y in increasing order in each block. Then
|y*−X|² ≤ Σ_{J short} mℓ_J² + sη² ≤ mηc√k + sη² ≤ ε + 2c²m²kη²/ε = ε + 2ε = 3ε.
K is G-invariant, so dist(y,K) = dist(y*,K) ≤ √(3ε), and T ⊂ K + √(3ε)B^n ⊂ (1+√(3ε)/ρ)K. Therefore
log( Vol K / (e^n ∏n_b! Φ_G(K)) ) ≥ −n√(3ε)/ρ − (n/m)log(e√m) − s(1 + log(c√k/η)),
where s(1+log(c√k/η)) ≤ (2c²m²k/ε)(1+log(c²km/ε)) = o(n) for fixed m and ε. Divide by n, let n → ∞, then ε → 0 and m → ∞. ∎

## 6. Proof of Theorem 5 (b), (c)

**The rate of M_n.** r(M_n) → r_0. *Upper bound:* Arman et al., Section 3 and Remark 1: r(M_n) ≤ ½(n+1)^{1/n}s, where s is the least value of (α²+β²)^{1/2} over all lines a/α + b/β = 1 above the set A = {a,b ≥ 0 : a²+(b+√2)² ≤ 4}, and ½s = 0.89071…. We have ½s = r_0: if a/α+b/β ≤ 1, Hölder's inequality gives (a^{2/3}+b^{2/3})^{3/2} ≤ (α²+β²)^{1/2}; and f(a,b) = (a^{2/3}+b^{2/3})^{3/2} is concave on the quadrant, so the convex sets A and {f ≥ 2r_0} are separated by a line, for which there is equality at the common point. *Lower bound:* let (a,b) ∈ A be the point where f = 2r_0, λ = a^{2/3}/(a^{2/3}+b^{2/3}), j = ⌈λn⌉. The part of M_n in the orthants with exactly j positive coordinates contains the vectors with |v_+| ≤ a, |v_−| ≤ b and has volume at least binom(n,j) 2^{−n} a^jκ_j b^{n−j}κ_{n−j}. By Stirling's formula κ_jκ_{n−j}/κ_n = e^{nH(λ)/2+o(n)}, H(λ) = −λ log λ −(1−λ)log(1−λ). So log r(M_n) ≥ (3/2)H(λ) − log 2 + λ log a + (1−λ)log b + o(1) = log r_0 + o(1).

**(b)** Let K be G_n-invariant. The centre of the smallest ball containing K is fixed by G_n; after a translation by this vector, which commutes with G_n and does not change Φ_G, it is 0. By Lemma 1, Lemma 7 applies to K with ρ = 2−√2, R' = √2. It also applies to M_n (|v| ≤ √2 on M_n; and (2−√2)B^n ⊂ M_n, because |v_+|²+(|v_−|+√2)² = |v|²+2+2√2|v_−| ≤ (|v|+√2)²). With Theorem 5 (a)
Vol K = e^{n+o(n)}∏n_b! Φ_G(K) ≥ e^{n+o(n)}∏n_b! Φ_G(M_n) = e^{o(n)} Vol M_n.
Since M_n belongs to the class, the smallest effective radius tends to r_0.

**(c)** Realize R^n as H = {x ∈ R^{n+1} : Σx_i = 0} and the simplex as the convex hull of the projections of the unit vectors to H. Its symmetry group is S_{n+1}, acting by permutations of the coordinates. Let K ⊂ H be an S_{n+1}-invariant body of constant width 2 in H. The proof of (a) works in H for the group S_{n+1} acting on R^{n+1}: E is invariant under translations by e = (1,…,1), so N, w, Z, P ∈ H; for y ∈ M_{n+1} the vector Q ∈ R^{n+1} of Step 3 satisfies |P+Q| ≤ 2, so ⟨N,Q−X⟩ ≤ 0 and E(y) ≤ E(Q) ≤ E(X), since E is concave on the open set C ⊂ R^{n+1}. So Φ(K) ≥ Φ(M_{n+1}).
Let K' = K + [−1,1]e/√(n+1) ⊂ R^{n+1}. This is an S_{n+1}-invariant convex body, Vol_{n+1}K' = 2Vol_nK, Φ(K') = Φ(K), and (2−√2)B^{n+1} ⊂ K' ⊂ √3B^{n+1} (the smallest ball containing K has centre 0). By Lemma 7 for K' and M_{n+1}, Vol_nK ≥ e^{−o(n)}Vol_{n+1}M_{n+1}, and κ_{n+1}/κ_n is subexponential. So the effective radius of K is at least r_0 − o(1). The body U_n (the projection of M_{n+1} to H) has constant width 2 and the symmetries of the simplex, and its effective radius is at most r_0 + o(1) (Arman, Bondarenko, Prymak, Radchenko, SIGMA 21 (2025), 109, Theorem 1.4 and the remark after it). ∎

## 7. Remarks

1. *Consequence for the general problem.* An example with a rate below 0.89071… must have almost no symmetry of this kind: permutations inside blocks of average size much larger than log n are already excluded. For general bodies we only know the lower bound 0.7919 (`constructor_A.md`).
2. *Fixed dimension; Question 1.3 of Arman, Bondarenko, Prymak and Radchenko.* "Is U_n the minimizer of the volume among all bodies of constant width in E^n having symmetries of a regular simplex?" U_2 is the Reuleaux triangle. For n = 3 the answer is yes (note curated by A. Prymak, Hexagon 2612.02994, Theorem 1), and for every fixed n ≥ 4 it is no, U_n is not even a local minimizer in this class (H. Wang, Hexagon 2610.00650, for n = 4; Appendix A there, by A. Prymak, for n ≥ 4). All these texts of 2026 are unrefereed. By Theorem 5 (c) the possible improvement of U_n is only subexponential: Vol K ≥ e^{−o(n)} Vol U_n in this class.
3. *Symmetric matrices.* The proof of (a) uses only the chamber, the concavity of E and the pairing of gaps. It also works for bodies of constant width 2 in the space of real symmetric (or Hermitian) m×m matrices that are invariant under conjugation, with ordered eigenvalues instead of ordered coordinates and with ∏_{i<j}|x_i−x_j| instead of the product of the gaps. The extremal body is then {X : |X_+|² + (|X_−|+√2)² ≤ 4}, with the positive and negative parts of the matrix X. Its rate is about 0.912 (numerical), so it does not improve the upper bound. This remark is not part of the claims.

## 8. Literature

- A. Arman, A. Bondarenko, F. Nazarov, A. Prymak, D. Radchenko, *Small volume bodies of constant width*, IMRN 2025, rnaf020, arXiv:2405.18501v2 (read completely): M_n has constant width 2 (Claims 2, 3), upper bound for its volume (Section 3, Remark 1).
- A. Arman, A. Bondarenko, A. Prymak, D. Radchenko, *Small volume bodies of constant width with tetrahedral symmetries*, SIGMA 21 (2025), 109, arXiv:2406.18428v2: U_n, Theorems 1.1 and 1.4, Question 1.3 (in the published version).
- H. Wang, Hexagon 2610.00650v2 and 2612.03774v1; note curated by A. Prymak, Hexagon 2612.02994v1 (all unrefereed, 2026): dimensions 3 and 4, simplex symmetry, and the failure of local minimality of U_n for every n ≥ 4. No asymptotic statement for n → ∞.
- A. Hall, A. Prymak, C. Sujsuntinukul, arXiv:2606.30960v2: upper bounds on the sphere by the analogous construction; optimality is not discussed.

Searched on 22 December 2026, 02:25–04:03 PT (see `constructor_A.md`, Section 9; in addition one web search on symmetric bodies and the status pages "Blaschke–Lebesgue problem in higher dimensions", "spherical Blaschke–Lebesgue problem" and "Arman–Bondarenko–Prymak–Radchenko question" of the server aixiv.online, which list no asymptotic result except the known bounds). **Verdict: NEW AS FAR AS WE CAN TELL.** The extremal bodies are due to the authors named above.

## 9. What an auditor should attack first

1. Section 4, Step 1: the ordering of Z, in particular the case w_i = w_j (uniqueness of p(−w)).
2. Section 4, Step 3: the identity for |P+Q|², the role of the middle index for odd block sizes, and the sign in σ_j − α_j = −y_{lo(j)}.
3. The logic: Q need not belong to K. Only |P+Q| ≤ 2 for the single point P = −Z is used, together with concavity.
4. Lemma 7, lower bound: disjointness of the intervals, the count s of single indices, and the uniformity in K.
5. Section 6 (c): translation invariance, and the passage from H to R^{n+1}.

## 10. Proposed sheet text (LaTeX)

```latex
\subsection*{Symmetric bodies: the exact exponential rate}
Let $M_n$ be the body of constant width $2$ of \cite{ABNPR25}, with $\mathrm{Vol}(M_n)=(r_0+o(1))^n\mathrm{Vol}(\mathbb B^n)$, $r_0=0.89071\ldots$
\begin{theorem*}[this project]
Every body $K\subset\R^n$ of constant width $2$ that is invariant under all permutations of the coordinates satisfies
$\mathrm{Vol}(K)\ge e^{-o(n)}\mathrm{Vol}(M_n)$, with $o(n)$ independent of $K$. The same holds, with the bodies $U_n$ of \cite{ABPR25}, for bodies with the symmetries of a regular
simplex (so on the exponential scale the answer to \cite[Question~1.3]{ABPR25} is yes), and for bodies that are invariant only under permutations inside $k_n=o(n/\log n)$ blocks of coordinates.
\end{theorem*}
\noindent\emph{Proof in brief.} Let $X\in K$ maximize the product of the gaps $x_{i+1}-x_i$ of the ordered coordinates, let $w$ be the unit normal of $K$
at $X$ and $Z=X-2w\in K$ the opposite point. If an increasing vector $Q$ satisfies $|Q-Z|\le2$, then $\langle Q,w\rangle\le\langle X,w\rangle$, and
by concavity the product of the gaps of $Q$ is at most that of $X$. Write the coordinates of $-Z$ in pairs, $A(s_j)\pm s_j$; here $A$ is
$1$-Lipschitz because $-Z$ is increasing, and $\sum s_j^2\le\frac12$ because $K$ is invariant and has diameter $2$. For an increasing $y\in M_n$ with pairs
$\alpha_j\pm\sigma_j$ let $Q$ have the pairs $-A(\alpha_j)\pm\sigma_j$. Then $|Q-Z|\le2$, and the product of the gaps of $Q$ is at least that of $y$. So the
maximal product is smallest for $M_n$, in every dimension. Finally the volume of an invariant convex body is $e^{n+o(n)}n!$ times this maximal
product.
```

## 11. Additions after the audit (22 December 2026, 04:16 PT; added by the recorder)

No statement and no proof changes.

1. Section 6 (c), upper bound for U_n: it follows also without a citation. The projection to H changes no gap, so Φ(U_n) = Φ(M_{n+1}), and Lemma 7 for U_n + [−1,1]e/√(n+1) gives r(U_n) → r_0.
2. Section 7, item 2: Arman, Bondarenko, Prymak and Radchenko (Section 1) also recall a conjecture of Danzer: a minimizer among all bodies of constant width has the symmetry group of a regular simplex. For n = 3 it is false (M. Liu, preprint of 12 December 2026). If it were true for infinitely many n, then Theorem 1 of `constructor_A.md` and Theorem 5 (c) would give r_∞ = r_0.
3. A second proof of Theorem 5 is in `blind_reconstruction_A_symmetric.md`. It is dual: it works with the reciprocals of the gaps, a concave sequence, and with the support function at one vector; the volume is estimated by the convex hull of one orbit.
