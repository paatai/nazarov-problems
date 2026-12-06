# nazarov-q9 — constructor A: the fancy maximal function is not of weak type (1,1)

Problem W001-Q9 (statement and interpretation in `NOTE.md` §1–2). Notation:
- A(f,x,h) = (2h)^{−1}∫_{x−h}^{x+h} f.
- M(x) = sup_{t>0} Σ_k A(f_k, x, λ_k t).
- C(K) is the best constant in |{M > y}| ≤ (C/y) Σ_k ‖f_k‖₁ over configurations with at most K nonzero f_k.

Tags: [proved] = full proof here (hostile audit and blind reconstruction pending); [numerical] = evidence only;
[to prove] = open.

## 0. Results

**Theorem A** [proved — §3]. For every A > 0 there are an integer T ≥ 1 and a partition [0,1) = E_0 ⊔ E_1 ⊔ … ⊔ E_T,
each E_t a finite union of dyadic intervals, with the following property. With f_t = 1_{E_t} and λ_t = 2^{−t}
(t = 0,…,T), and f = 0 for all other indices,
  |{x ∈ [0,1) : M(x) > A}| ≥ 1/2,  while  Σ_t ‖f_t‖₁ = 1.
Hence there is no absolute constant in Nazarov's question: **the answer is NO**.

**Corollaries** [proved — §4]:
- (a) C(K) ≥ 6·10⁻⁶ ln ln K − C′ for an absolute C′.
- (b) Theorem A also holds for λ_t = 2^{−Lt} (any integer L ≥ 1), and for any family {λ_k} that contains
  c·{1, 2, 4, …, 2^T} for arbitrarily large T (for example λ_k = k).
- (c) The family above has Σ_t f_t = 1_{[0,1)}. So no bound L^p(ℓ¹) → L^{p,∞} with a constant independent of K holds,
  for any 1 ≤ p ≤ ∞.

**Upper bounds** [proved — §2]:
- C(K) ≤ C_HL(1 + (4/3) ln 4K), where C_HL is the weak (1,1) constant of the centred Hardy–Littlewood operator.
- If λ_max/λ_min ≤ Λ, the best constant is ≤ 2 C(⌊log₂Λ⌋ + 1).

## 1. Notation and the dyadic transfer

- |·| is Lebesgue measure.
- For x ∈ [0,1) and j ≥ 0, D_j(x) is the dyadic interval [k2^{−j}, (k+1)2^{−j}) that contains x.
- b_i(x) ∈ {0,1} is the i-th binary digit of x, in the expansion that does not end in 1's. Then
  D_j(x) = {x′ ∈ [0,1) : b_i(x′) = b_i(x) for i ≤ j}.
- Under Lebesgue measure on [0,1), b_1, b_2, … are i.i.d. fair bits. Under normalised Lebesgue measure on D_j(x), the
  digits b_{j+1}, b_{j+2}, … are again i.i.d. fair bits.
- 𝓕_j = σ(b_1,…,b_j). Its atoms are the dyadic intervals of length 2^{−j}.
- dens(E, I) = |E ∩ I|/|I|.

**Lemma 1.1 (transfer)** [proved]. Let E_t ⊂ R (t ∈ Z) be measurable sets of finite measure, only finitely many of them
nonempty. Put f_t = 1_{E_t} and λ_t = 2^{−t}. Then for every x ∈ [0,1),
  M(x) ≥ ½ 𝒮(x),  where  𝒮(x) := sup_{a∈Z} Σ_{j≥0} dens(E_{j−a}, D_j(x)).

*Proof.* Fix a ∈ Z and take the dilation parameter 2^{−a}. Then f_t is averaged over the interval of radius
r_t := λ_t 2^{−a} = 2^{−(t+a)} centred at x.
- If t + a ≥ 0, the interval D_{t+a}(x) = [c, c + r_t) contains x, so x − r_t < c and c + r_t ≤ x + r_t. Hence
  D_{t+a}(x) ⊂ (x − r_t, x + r_t).
- It follows that A(f_t, x, r_t) = |E_t ∩ (x−r_t, x+r_t)|/(2r_t) ≥ |E_t ∩ D_{t+a}(x)|/(2|D_{t+a}(x)|)
  = ½ dens(E_t, D_{t+a}(x)).
- Sum over t with t + a ≥ 0 and drop the other (nonnegative) terms. Writing j = t + a,
  M(x) ≥ Σ_t A(f_t, x, r_t) ≥ ½ Σ_{j≥0} dens(E_{j−a}, D_j(x)).
- Take the supremum over a. ∎

In words: "diagonal a" pairs dyadic level j with label j − a, and 𝒮 is the best diagonal sum of the densities. Lemma 1.1
uses only the dilations t ∈ 2^Z.

## 2. Upper bounds (context)

**Proposition 2.1** [proved]. C(K) ≤ C_HL(1 + (4/3) ln(4K)).
- Here C_HL = sup ‖M_HL‖_{L¹→L^{1,∞}} for M_HL f(x) = sup_{h>0} A(|f|, x, h).
- C_HL = (11+√61)/12 by A. D. Melas, Ann. of Math. 157 (2003) 647–688. Only C_HL < ∞ is needed here.

*Proof.*
- Let f_1,…,f_K ≥ 0, a_k = ‖f_k‖₁ and g_k = M_HL f_k. Then M ≤ Σ_k g_k pointwise, and |{g_k > s}| ≤ C_HL a_k / s for all s > 0.
- Fix y > 0 and put δ = y/(4K). Since g ≤ δ + (g − δ)_+,
  {Σ_k g_k > y} ⊂ ⋃_k {g_k > y} ∪ {Σ_k min((g_k − δ)_+, y − δ) > y − Kδ = 3y/4}.
  This holds because off ⋃_k{g_k > y}, every g_k ≤ y, and then (g_k − δ)_+ = min((g_k−δ)_+, y−δ).
- The first set has measure ≤ C_HL Σ a_k / y.
- For the second set, ∫ min((g_k−δ)_+, y−δ) = ∫_δ^y |{g_k > s}| ds ≤ C_HL a_k ln(y/δ) = C_HL a_k ln(4K). By Chebyshev,
  its measure is ≤ (4/(3y)) C_HL ln(4K) Σ a_k.
- Adding the two bounds gives the claim. ∎

**Proposition 2.2 (span)** [proved]. Suppose λ_k ∈ [λ_*, Λλ_*] for all k, with Λ ≥ 1, and put N = ⌊log₂Λ⌋ + 1. Then
|{M > y}| ≤ (2C(N)/y) Σ_k ‖f_k‖₁. Hence the constant is ≤ 2C_HL(1 + (4/3) ln 4N) = O(log log Λ).

*Proof.*
- Classes: class q contains the k with λ_k ∈ [2^q λ_*, 2^{q+1} λ_*), for 0 ≤ q < N.
- If λ_k is in class q, then λ_k t ≤ Λ_q t := 2^{q+1} λ_* t ≤ 2 λ_k t. Hence
  A(f_k, x, λ_k t) ≤ (Λ_q t/(λ_k t)) A(f_k, x, Λ_q t) ≤ 2 A(f_k, x, Λ_q t).
- Put F_q = Σ_{k∈q} f_k ∈ L¹ (monotone convergence if the class is infinite). Then M(x) ≤ 2 sup_t Σ_q A(F_q, x, Λ_q t).
- The right-hand side is a fancy maximal function with at most N functions, so the definition of C(N) applies. ∎

Remark. Taking K = T + 1 = log₂Λ + 1 in Corollary (a) shows that the span bound O(log log Λ) cannot be improved beyond
Ω(log log log Λ).

## 3. The counterexample

### 3.1 Parameters and the partition

Fix an integer m ≥ 1 (the number of phases) and set ε := 1/10, η := 1/100.
- s_k := 1000·2^{2m−k} for 1 ≤ k ≤ m. Thus s_k = 2s_{k+1}, s_m = 1000·2^m ≥ 2000, s_1 = 1000·2^{2m−1}, and 10 | s_k.
- Phase k has n_k := s_k² digits, each of weight u_k := 2s_k.
  - n_{k+1} = n_k/4; set n_{m+1} := n_m/4.
  - 100 | n_k, so ηn_k is an integer.
- The tail has L := (18 s_1)² digits of weight 1. L is even and √L = 18 s_1 = 9000·4^m.
- Indices: J_1 := 0, J_{k+1} := J_k + n_k for 1 ≤ k ≤ m, and D := J_{m+1} + L.
- Weights: w_i := u_k for J_k < i ≤ J_{k+1}, and w_i := 1 for J_{m+1} < i ≤ D. The weights are nonincreasing in i.
- Labels: τ(x) := Σ_{i=1}^D w_i b_i(x) and T := Σ_{i=1}^D w_i.
- Sets: E_t := {x ∈ [0,1) : τ(x) = t} for 0 ≤ t ≤ T.

Each E_t is a union of dyadic intervals of length 2^{−D}. The E_t partition [0,1), so Σ_t ‖1_{E_t}‖₁ = 1.

Size of T:
- T = Σ_k 2s_k³ + 324 s_1².
- Σ_k s_k³ ≤ s_1³ Σ_{q≥0} 8^{−q} = (8/7) s_1³, and 324 ≤ s_1.
- Hence T < 4 s_1³ = 5·10⁸·2^{6m}, and
  (3.0) T + 1 ≤ 2^{6m+29}.

### 3.2 Conditional laws and the relative position

Definitions, for 0 ≤ j ≤ D:
- μ_j(x) := Σ_{i≤j} w_i b_i(x), which is 𝓕_j-measurable.
- On an auxiliary probability space, β_1, β_2, … are i.i.d. fair bits, and R_j := Σ_{j<i≤D} w_i β_i.
- π_j(z) := Pr[R_j = z] for z ∈ Z.
- m_j := E R_j = ½ Σ_{i>j} w_i and V_j := Var R_j = ¼ Σ_{i>j} w_i².

**(3.1)** dens(E_t, D_j(x)) = π_j(t − μ_j(x)) for 0 ≤ j ≤ D and t ∈ Z.

Reason: under normalised Lebesgue measure on D_j(x), the digits b_1,…,b_j are fixed and b_{j+1},…,b_D are i.i.d. fair.
So τ has the law of μ_j(x) + R_j.

**(3.2)** Keep only the levels j ≤ D in the definition of 𝒮. For every x ∈ [0,1) and every a ∈ Z,
  𝒮(x) ≥ Σ_{j=0}^{D} π_j(j − a − μ_j(x)).

**Relative position.** Put y_j(a) := j − a − μ_j − m_j, so that the argument in (3.2) equals m_j + y_j(a). Since
m_j − m_{j+1} = w_{j+1}/2,
**(3.3)** y_{j+1}(a) − y_j(a) = 1 − w_{j+1}(b_{j+1} − ½).
- In phase k (J_k ≤ j < J_{k+1}) the increment is 1 + ξ_{j+1}, with ξ_{j+1} := s_k(1 − 2b_{j+1}) ∈ {±s_k}.
- Under Lebesgue measure, ξ_{j+1} is independent of 𝓕_j and symmetric, with E ξ² = s_k².

**Variances in phase k.** For j = J_k + i with 0 ≤ i ≤ n_k:
- V_j = s_k²(n_k − i) + Σ_{k′>k} s_{k′}² n_{k′} + L/4 = n_k(n_k − i) + Σ_{k′>k} n_{k′}² + L/4.
- Put V′_j := V_j − L/4.

**(3.4)** For 0 ≤ i ≤ ηn_k: 0.994 n_k ≤ √V′_j ≤ √V_j ≤ 1.033 n_k.
- Lower bound: V′_j ≥ n_k(n_k − ηn_k) = 0.99 n_k², and √0.99 > 0.99499.
- Upper bound: Σ_{k′>k} n_{k′}² ≤ n_k² Σ_{q≥1} 16^{−q} = n_k²/15.
- Also L/4 = 81 s_1² = 2.025·10⁷·16^m and n_k² ≥ n_m² = 10^{12}·16^m, so L/4 ≤ 2.1·10⁻⁵ n_k².
- Hence V_j ≤ 1.0667 n_k², and √1.0667 < 1.0329 < 1.033.

**(3.5)** √L/√V′_j ≤ 9000·4^m/(0.994·10⁶·4^m) < 0.0091, because n_m = s_m² = 10⁶·4^m.

### 3.3 Local lower bound

**Lemma 3.1** [proved]. Let 1 ≤ k ≤ m and j = J_k + i with 0 ≤ i ≤ ηn_k. Then π_j(z) ≥ c_*/√V_j, with c_* := 1/32, for
every integer z with |z − m_j| ≤ √V_j.

*Proof.* Split R_j = W_j + B with independent parts:
- W_j := Σ_{j<i′≤J_{m+1}} w_{i′}β_{i′}, with Var W_j = V′_j;
- B := Σ_{J_{m+1}<i′≤D} β_{i′} ~ Bin(L, ½), with E B = L/2.

*Step 1 (binomial local bound).* Claim: Pr[B = v] ≥ 1/(4√L) for every integer v with |v − L/2| ≤ √L/2.
- Let n := L/2. Then Pr[B = n] = P_n := Π_{i=1}^n (2i−1)/(2i) ≥ 1/(2√n) = 1/√(2L).
  - Induction: P_1 = ½.
  - P_{n+1} = P_n (2n+1)/(2n+2) ≥ 1/(2√(n+1)), because (2n+1)²(n+1) ≥ 4n(n+1)² reduces to 4n²+4n+1 ≥ 4n²+4n.
- Take 0 ≤ d ≤ √L/2 = √(n/2) and x := 2/√L.
  - Pr[B = n ± d]/Pr[B = n] = Π_{i=1}^d (n−i+1)/(n+i).
  - Each factor is ≥ (n−d)/(n+d) ≥ 1 − 2d/n ≥ 1 − x, since 2d/n ≤ √2/√n = x.
  - So the ratio is ≥ (1 − x)^{√L/2}.
- Since ln(1−x) ≥ −x − x² on [0, ½] (the derivative of ln(1−x) + x + x² is x(1−2x)/(1−x) ≥ 0), the ratio is
  ≥ exp(−(√L/2)(x + x²)) = exp(−1 − 2/√L).
- As √L ≥ 36000, Pr[B = v] ≥ e^{−1.0001}/√(2L) ≥ 0.26/√L.

*Step 2 (Berry–Esseen).* We use the following theorem.
- Hypotheses: X_1,…,X_N are independent, E X_i = 0, E|X_i|³ < ∞ and σ² := Σ E X_i² > 0.
- Conclusion: sup_x |Pr[Σ X_i ≤ xσ] − Φ(x)| ≤ C₀ σ^{−3} Σ E|X_i|³.
- Constant: C₀ ≤ 0.7975 (P. van Beek, Z. Wahrsch. verw. Gebiete 23 (1972) 187–196). Later improved to 0.5600
  (I. G. Shevtsova, Dokl. Math. 82 (2010) 862–864); only C₀ ≤ 0.7975 is used here.

Apply it to X_{i′} := w_{i′}(β_{i′} − ½) for j < i′ ≤ J_{m+1}. Since w_{i′} ≤ u_k,
Σ E|X_{i′}|³ = Σ w_{i′}³/8 ≤ (u_k/8)·4V′_j. Hence the Kolmogorov distance satisfies Δ ≤ C₀ u_k/(2√V′_j).

*Step 3.* Put c := z − L/2 and σ′ := √V′_j.
- By Step 1, π_j(z) ≥ Σ_{|v−L/2|≤√L/2} Pr[B = v] Pr[W_j = z − v] ≥ (1/(4√L)) Pr[|W_j − c| ≤ √L/2].
- |c − E W_j| = |z − m_j| ≤ √V_j ≤ σ′ + √L/2.
- Standardised endpoints: α′ := (c − √L/2 − E W_j)/σ′ and β′ := (c + √L/2 − E W_j)/σ′.
  - β′ − α′ = √L/σ′.
  - |α′|, |β′| ≤ 1 + √L/σ′ < 1.0091, by (3.5).
- By Step 2, Pr[|W_j − c| ≤ √L/2] ≥ Φ(β′) − Φ(α′) − 2Δ.
  - Gaussian part: Φ(β′) − Φ(α′) ≥ (√L/σ′) φ(1.0091) ≥ 0.2397 √L/σ′.
  - Error: 2Δ ≤ C₀ u_k/σ′ ≤ 0.7975·2s_1/σ′ = (0.7975/9) √L/σ′ ≤ 0.0887 √L/σ′.
- Hence π_j(z) ≥ (0.2397 − 0.0887)/(4σ′) ≥ 0.0377/√V_j ≥ 1/(32√V_j). ∎

Any Berry–Esseen constant C₀ ≤ 1 suffices: (0.2397 − 1/9)/4 > 1/32.

### 3.4 One phase

**Lemma 3.2** [proved]. Let 1 ≤ k ≤ m, let a be an 𝓕_{J_k}-measurable integer-valued function, and let G ∈ 𝓕_{J_k} be
an event on which |y_{J_k}(a)| ≤ εn_k. Write y_j for y_j(a), and define
- A_k := {max_{0≤i≤ηn_k} |y_{J_k+i}| ≤ 0.91 n_k};
- B_k := {|y_{J_{k+1}}| ≤ εn_{k+1}}.

Then:
- (i) on G ∩ A_k, Σ_{i=0}^{ηn_k} π_{J_k+i}(J_k + i − a − μ_{J_k+i}) ≥ γ := 3·10⁻⁴;
- (ii) on G, Pr[A_k | 𝓕_{J_k}] ≥ 1 − η/0.64 = 0.984375;
- (iii) on G, Pr[A_k ∩ B_k | 𝓕_{J_k}] ≥ q₀ := 1/450.

*Proof.* Work on one atom of 𝓕_{J_k} inside G. There a is a fixed integer, and b_{J_k+1}, b_{J_k+2}, … are i.i.d. fair
under normalised measure.

(i) Take 0 ≤ i ≤ ηn_k and j = J_k + i.
- The argument of π_j is m_j + y_j, and on A_k, |y_j| ≤ 0.91 n_k ≤ √V_j by (3.4).
- Lemma 3.1 gives π_j(·) ≥ 1/(32√V_j) ≥ 1/(33.06 n_k).
- There are ηn_k + 1 terms, so the sum is ≥ 0.01/33.06 > 3.02·10⁻⁴.

(ii) Put Z_i := Σ_{i′=1}^{i} ξ_{J_k+i′}.
- By (3.3), y_{J_k+i} = y_{J_k} + i + Z_i. So for i ≤ ηn_k, |y_{J_k+i}| ≤ 0.11 n_k + |Z_i|, and
  A_k^c ⊂ {max_{i≤ηn_k} |Z_i| ≥ 0.8 n_k}.
- Kolmogorov's maximal inequality: for independent, mean-zero, square-integrable summands,
  Pr[max_{i≤N}|Z_i| ≥ λ] ≤ Var(Z_N)/λ².
- It gives Pr[A_k^c] ≤ ηn_k s_k²/(0.64 n_k²) = η/0.64 = 0.015625.

(iii) Put h := J_k + ηn_k and n′ := 0.99 n_k. Note A_k ∈ 𝓕_h. Fix an atom of 𝓕_h inside A_k.
- There y_h is fixed with |y_h| ≤ 0.91 n_k, and y_{J_{k+1}} = y_h + n′ + N′.
- Here N′ := Σ_{h<i′≤J_{k+1}} ξ_{i′} is a sum of n′ i.i.d. symmetric ±s_k steps, with standard deviation
  σ_N := s_k√n′ = √0.99·n_k.
- So B_k = {N′ ∈ [c′ − 0.025 n_k, c′ + 0.025 n_k]}, with c′ := −y_h − n′ and |c′| ≤ 1.9 n_k. (Note εn_{k+1} = 0.025 n_k.)
- Standardised window: centre of modulus ≤ 1.9/√0.99 < 1.909574, half-width 0.025/√0.99 ∈ (0.025125, 0.025126).
  - The farthest point from 0 is < 1.9347, and φ is decreasing on [0,∞).
  - Gaussian mass ≥ 2·0.025125·φ(1.9347) ≥ 0.05025·0.061392 > 0.003084.
- Berry–Esseen (Step 2 of Lemma 3.1) with σ^{−3}Σ E|X|³ = 1/√n′, where √n′ = √0.99·s_k ≥ 1989.9:
  2Δ ≤ 1.595/1989.9 < 0.000802.
- So Pr[B_k | 𝓕_h] ≥ 0.002282 on A_k.
- Therefore Pr[A_k ∩ B_k | 𝓕_{J_k}] = E[1_{A_k} Pr[B_k | 𝓕_h] | 𝓕_{J_k}] ≥ 0.984375·0.002282 > 0.002246 > 1/450. ∎

### 3.5 Runs of good phases

**Lemma 3.3** [proved]. For integers 1 ≤ ℓ ≤ m: |{x ∈ [0,1) : 𝒮(x) ≥ γℓ}| ≥ 1 − (1 − q₀^ℓ)^{⌊m/ℓ⌋}.

*Proof.* Put ρ := ⌊m/ℓ⌋.
- Blocks: for 1 ≤ r ≤ ρ, block r consists of phases k_r, …, k_r + ℓ − 1, where k_r := (r−1)ℓ + 1.
- Diagonal: a_r(x) is the integer a that minimises |y_{J_{k_r}}(a)(x)|, taking the smallest one in case of ties.
  - a_r is 𝓕_{J_{k_r}}-measurable.
  - |y_{J_{k_r}}(a_r)| ≤ ½ ≤ εn_{k_r}.
- Good event: G_r := ⋂_{k=k_r}^{k_r+ℓ−1} (A_k(a_r) ∩ B_k(a_r)).

*Claim 1: Pr[G_r | 𝓕_{J_{k_r}}] ≥ q₀^ℓ.*
- Put H_k := ⋂_{k_r≤k′<k} (A_{k′}(a_r) ∩ B_{k′}(a_r)), which lies in 𝓕_{J_k} (and H_{k_r} is the whole space).
- On H_k, |y_{J_k}(a_r)| ≤ εn_k: for k = k_r by the choice of a_r, and for k > k_r by B_{k−1}(a_r).
- Lemma 3.2(iii) with G = H_k gives Pr[H_{k+1} | 𝓕_{J_k}] ≥ q₀ 1_{H_k}.
- Iterating with the tower property gives Claim 1.

*Claim 2: on G_r, 𝒮 ≥ γℓ.*
- On G_r, every phase k of the block satisfies H_k and A_k(a_r).
- Apply (3.2) with a = a_r(x), and Lemma 3.2(i) to each phase of the block. The index ranges [J_k, J_k + ηn_k] are
  disjoint, so the contributions add.

*Conclusion.*
- G_{r′} ∈ 𝓕_{J_{k_{r′+1}}}, so G_1^c ∩ … ∩ G_{r−1}^c ∈ 𝓕_{J_{k_r}}.
- Conditioning successively with Claim 1 gives Pr[⋂_{r≤ρ} G_r^c] ≤ (1 − q₀^ℓ)^ρ.
- By Claim 2, 𝒮 ≥ γℓ on ⋃_r G_r. ∎

### 3.6 Proof of Theorem A
1. Given A > 0, let ℓ := ⌊2A/γ⌋ + 1, so that γℓ/2 > A.
2. Choose m ≥ ℓ with (1 − q₀^ℓ)^{⌊m/ℓ⌋} ≤ ½, and build E_0, …, E_T as in §3.1.
3. By Lemma 3.3, 𝒮 ≥ γℓ on a subset of [0,1) of measure ≥ ½.
4. By Lemma 1.1, M ≥ 𝒮/2 ≥ γℓ/2 > A on that subset.
5. The E_t partition [0,1) into finite unions of dyadic intervals, so Σ_t ‖1_{E_t}‖₁ = 1. ∎

**Remark 3.7 (mechanism).**
- Spread: in phase k, the conditional law of τ given 𝓕_j has standard deviation ≍ n_k.
- Drift: the chosen diagonal drifts relative to the conditional mean at speed 1 per level, plus martingale noise ±s_k
  per level.
- Gain: during the first ηn_k levels the diagonal stays within one standard deviation (Kolmogorov), so it collects
  ≍ η of density.
- Hand-over: by the end of the phase the accumulated noise s_k√n_k = n_k is comparable to the spread. So with
  probability ≥ q₀ the walk lands in the next window, which is 4 times narrower.
- Only one diagonal counts in 𝒮, so the gain is the length of the longest run of successful phases, which is ≍ log m.
- Smoothing: the unit-weight tail makes π_j comparable to its Gaussian approximation at integer resolution (Lemma 3.1).

## 4. Consequences

### 4.1 Quantitative lower bound

**Corollary 4.1** [proved]. C(K) ≥ 6·10⁻⁶ ln ln K − C′ for all K ≥ 3, with an absolute constant C′.

*Proof.* Take K so large that the m below satisfies ℓ ≥ 1; for smaller K the claim holds once C′ is large enough.
- Choice of m: the largest integer with 2^{6m+29} ≤ K. Then m ≥ log₂K/7 for log₂K ≥ 245, so ln m ≥ ln ln K − 2.
- Choice of ℓ: ℓ := ⌊ln m/(2 ln 450)⌋. Then q₀^ℓ ≥ m^{−1/2} and ⌊m/ℓ⌋ ≥ m/(2ℓ).
- Hence q₀^ℓ ⌊m/ℓ⌋ ≥ √m ln 450/ln m ≥ ln 2, and (1 − q₀^ℓ)^{⌊m/ℓ⌋} ≤ exp(−q₀^ℓ⌊m/ℓ⌋) ≤ ½.
- By (3.0), the configuration of §3.1 uses T + 1 ≤ K functions.
- By Lemmas 1.1 and 3.3, |{M > y}| ≥ ½ for every y < γℓ/2, while Σ‖f_t‖₁ = 1. So C(K) ≥ γℓ/4.
- Finally γℓ/4 ≥ 7.5·10⁻⁵ (ln m/12.22 − 1) ≥ 6.1·10⁻⁶ ln ln K − 10⁻⁴. ∎

The bound is non-vacuous only for m ≥ 450², that is, K ≥ 2^{6·450²}. The constants have not been optimised.

[heuristic] Better constants change only c. The gain is the longest run of good phases among ≍ log K phases, so this
mechanism cannot give more than O(log log K).

### 4.2 Other families of λ

**Corollary 4.2** [proved].
- (a) Theorem A holds with λ_t = 2^{−Lt}, for every integer L ≥ 1.
- (b) Suppose that for arbitrarily large T the sequence (λ_k) contains numbers c_T 2^{T−t} (0 ≤ t ≤ T), for some
  c_T > 0. Then no constant independent of (f_k) exists. Example: λ_k = k, with c_T = 1.

*Proof of (a).*
- Digits: write x = Σ_i d_i(x) 2^{−Li}, with base-2^L digits d_i ∈ {0,…,2^L−1}.
- Map: Ψ(x) := Σ_i ⌊d_i(x)/2^{L−1}⌋ 2^{−i}, which keeps the leading bit of each base-2^L digit.
- Ψ preserves measure: the leading bits are i.i.d. fair bits under Lebesgue measure.
- Let D^{(L)}_j(x) be the 2^L-adic interval of length 2^{−Lj} containing x. Under normalised Lebesgue measure on
  D^{(L)}_j(x), Ψ is distributed as normalised Lebesgue measure on D_j(Ψx). Indeed, the first j bits of Ψ are fixed, and
  the later ones are i.i.d. fair.
- Hence E′_t := Ψ^{−1}(E_t) satisfies dens(E′_t, D^{(L)}_j(x)) = dens(E_t, D_j(Ψx)).
- Repeat the proof of Lemma 1.1 with dilation 2^{−La}, using D^{(L)}_{t+a}(x) ⊂ (x − 2^{−L(t+a)}, x + 2^{−L(t+a)}).
  It gives M(x) ≥ ½ sup_a Σ_{j≥0} dens(E′_{j−a}, D^{(L)}_j(x)) = ½ 𝒮(Ψx).
- Since Ψ preserves measure, |{M > A}| ≥ |{𝒮 > 2A}|. With ℓ chosen so that γℓ > 2A, this is ≥ ½ as in §3.6.
- The E′_t are finite unions of 2^L-adic intervals and partition [0,1). ∎

*Proof of (b).*
- For each t choose one k with λ_k = c_T 2^{T−t}, put f_k := 1_{E_t}, and set all other f_k to 0.
- Then Σ_k A(f_k, x, λ_k s) = Σ_t A(1_{E_t}, x, 2^{−t} s′) with s′ = c_T 2^T s.
- As s ranges over (0,∞) so does s′. So M is exactly the function of Theorem A. ∎

### 4.3 Bounded data

**Corollary 4.3** [proved]. Put ‖F‖_{L^p(ℓ¹)} := ‖Σ_k |f_k|‖_p. For every 1 ≤ p ≤ ∞, the ratio
‖M‖_{L^{p,∞}}/‖F‖_{L^p(ℓ¹)} is unbounded over finite configurations.

*Proof.* In Theorem A, Σ_t f_t = 1_{[0,1)}, so ‖F‖_{L^p(ℓ¹)} = 1, while ‖M‖_{L^{p,∞}} ≥ A·2^{−1/p}. ∎

In particular, Nazarov's inequality fails even when it is restricted to indicators of pairwise disjoint sets, and even in
the restricted-weak-type sense.

## 5. A soft criterion (how the construction was found)

The statements below are [proved]; they are not needed for Theorem A.
- Let Q be a dyadic interval of level q (length 2^{−q}) and let (E_t) be a labelled partition of Q: disjoint, measurable,
  finitely many nonempty, with union Q.
- Put 𝒮_Q(p) := sup_a Σ_{j≥q} dens(E_{j−a}, D_j(p)) for p ∈ Q.
- Put W(s) := sup |{p ∈ Q : 𝒮_Q(p) > s}|/|Q|, over all Q and all labelled partitions of Q.
- By affine rescaling of Q onto [0,1) (relabel a ↦ a − q), W is unchanged if one takes only Q = [0,1).

**Proposition 5.1** [proved]. W(s + 1 + t) ≤ W(s) W(t) for all s, t ≥ 0. Consequently exactly one of the following holds:
- (α) W(s₁) < 1 for some s₁. Then W decays exponentially, and sup_{Q,(E_t)} ⨍_Q 𝒮_Q < ∞.
- (β) W ≡ 1 on [0, ∞).

*Proof.* Fix a labelled partition of [0,1).
- Partial sums: V_J(p) := sup_a Σ_{j=0}^{J} dens(E_{j−a}, D_j(p)).
  - V_J is 𝓕_J-measurable and nondecreasing in J, and V_J ↑ 𝒮 (the two suprema commute).
  - V_J ≤ V_{J−1} + 1 (put V_{−1} := 0), because each new term is ≤ 1.
- Stopping intervals: let J*(p) be the first J with V_J(p) > s.
  - The intervals D_{J*(p)}(p) form a disjoint family 𝒬 with ⋃𝒬 = {𝒮 > s}, so Σ_{Q∈𝒬} |Q| ≤ W(s).
- Bound inside a stopping interval: let Q = D_{J*}(p) ∈ 𝒬 and p′ ∈ Q.
  - 𝒮(p′) ≤ V_{J*}(p′) + sup_a Σ_{j>J*} dens(E_{j−a}, D_j(p′)) ≤ s + 1 + 𝒮_Q(p′).
  - Here V_{J*} ≤ V_{J*−1} + 1 ≤ s + 1. Also dens(E_t, D_j(p′)) = dens(E_t ∩ Q, D_j(p′)) for D_j(p′) ⊂ Q, and adding
    the level j = J* only increases the sum.
  - Hence |{p′ ∈ Q : 𝒮 > s+1+t}| ≤ W(t)|Q|.
- Summing over 𝒬 and taking the supremum over partitions gives the inequality.
- If W(s₁) < 1, iterating gives W(n s₁ + n − 1) ≤ W(s₁)^n, and ⨍ 𝒮_Q ≤ ∫_0^∞ W(s) ds < ∞. ∎

By Lemma 3.3 (the probability tends to 1 as m → ∞), alternative (β) holds. Proposition 5.1 also shows that a
counterexample follows from unboundedness of ⨍ 𝒮 alone. This is what the Monte Carlo of §6 measured first.

## 6. Numerics [numerical]
All scripts are in `code_A/`. These results are evidence only and are not used in any proof.

**Exact dyadic linear programs** (`dyadic_lp.py`, `search2.py`, `search3.py`; HiGHS).
- Model: the dyadic fancy maximal function at depth D, max_n Σ_{a=0}^{D} 2^{n+a} μ_a(D_{n+a}(x)), for nonnegative masses
  μ_a that are constant on the leaves.
  - For a fixed "time" function n = τ(x), a linear program minimises Σ_a μ_a([0,1)) subject to coverage ≥ 1 at every
    leaf.
  - This alternates with τ := argmax, from many initialisations; the true weak ratio of each LP optimum is recorded.
- Best weak-type ratios found for the dyadic model: 1.691 (D=6), 1.748 (D=8), 1.800 (D=10, three seeds: 1.7997, 1.8003,
  1.7973).
- These depths are far too small to see the log log growth. Compare the openness check's continuous point-mass maximum of
  1.52.

**Square-root cascade** (`cascade_mc.py`).
- Labels: τ = round(Σ_{i≤N} w_i ε_i) with ε_i = ±1 and w_i = c√((N−i+1)/2), on a grid of mesh 1/8.
- Each path computes 𝒮 exactly, including the levels beyond the leaf.
- Validated against exhaustive enumeration of all 2^N leaves (`check_mc.py`):
  - N=8, c=1: 1.6156 (exhaustive) vs 1.6118 ± 0.0063 (MC);
  - N=10, c=0.5: 1.5734 vs 1.5646 ± 0.0058;
  - N=10, c=2: 1.6252 vs 1.6136 ± 0.0051.
- Mean of 𝒮 (± standard error):

| N | c = 1 | c = 2 |
|---|---|---|
| 64 | 2.094 ± 0.032 | — |
| 128 | 2.224 ± 0.042 | 2.180 |
| 256 | 2.359 ± 0.046 | 2.330 |
| 512 | 2.572 ± 0.047 | 2.503 ± 0.031 |
| 1024 | 2.693 ± 0.060 | 2.651 ± 0.039 |

- At N=1024 the empirical P(𝒮 > 2) is 0.79 (c=1) and 0.91 (c=2). P(𝒮 > 2.5) is 0.58 and 0.65.
- The increase per doubling of N stays roughly constant (≈ 0.12–0.2). This is consistent with growth like log N ≍ log K
  rather than log log K, but the range is far too short to tell.

**Phase construction at toy size** (`block_mc.py`, s = (32,16,8), tail L = 256, 120 paths).
- Mean 𝒮 = 2.09.
- Per-phase occupation of the central diagonal ≈ 0.34.
- Frequency of landing in the next window: 0.017–0.075, against the proved lower bound q₀ = 1/450.

## 7. What remains open
- **C(K) between log log K and log K** [to prove]. The longest-run mechanism of §3 caps at log log K: one diagonal
  survives only ≍ log m consecutive phases. An ω(log log K) lower bound needs a single diagonal that gains ≳ γ in a
  positive fraction of ≍ log K phases.
  - Smallest concrete missing lemma (lower side): a construction in which, after a failed phase, the chosen diagonal can
    be re-captured with probability bounded below, independently of the number of past failures.
  - A natural candidate is past-dependent weights w_{i+1} = w_{i+1}(b_1,…,b_i). These still define a partition through
    τ = Σ w_i b_i. The open point is whether such feedback can recentre the conditional law onto the diagonal, given that
    the conditional mean is a martingale.
- **Upper side** [to prove]. Any o(log K) bound would be new.
  - What is known [proved, from §2 and §5]. Let W_K(s) be defined like W(s) but over partitions with at most K nonempty
    labels; this class is closed under restriction to subintervals, so Proposition 5.1 holds for W_K. Also
    𝒮 ≤ Σ_t M^d 1_{E_t}, where M^d is the dyadic maximal operator (weak (1,1) constant 1), because j ↦ j − a is injective.
    The proof of Proposition 2.1 then gives W_K(s) ≤ (1 + (4/3) ln 4K)/s. Hence W_K(s₁) ≤ ½ for s₁ := 2 + (8/3) ln 4K,
    and |{𝒮 > s}| ≤ 2·2^{−s/(s₁+1)}.
  - Dyadic form of the gap: is sup ⨍_{[0,1)} 𝒮 = O(log log K) over partitions with K labels?
  - Even a positive answer would bound C(K) only after a reverse transfer from M to dyadic models, handling shifted grids
    and λ ratios that are not powers of 2. That transfer is not established.
- **Other λ** [to prove]: lacunary λ_k = θ^{−k} with θ not a power of 2, and generic λ. Expected to fail as well, via
  θ-adic analogues of the digit construction (biased or non-binary digits). Not written.
