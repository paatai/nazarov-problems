# constructor_A — five-conditions (P011-Q2)

Mechanism assigned/chosen: explicit dyadic step weights ("spine" weights and glued blocks), exact identities from the Bellman
function B(a,b) = 4b(Q − ab), and tree/Markov reformulations of the T_0 testing conditions. Notation as in NOTE.md §2.

Conventions. For I ∈ 𝒟: a_I = ⟨v⟩_I, b_I = ⟨w⟩_I, s_I = a_I b_I, Δ_I f = ⟨f⟩_{I_-} − ⟨f⟩_{I_+},
p_I = Δ_I v / a_I, q_I = Δ_I w / b_I ∈ [−2, 2]. Then α_I = |p_I q_I| |I|, and

- f_I := |I|^{-1} b_I α_I = |Δ_I v||Δ_I w| / a_I = |p_I||Δ_I w|   (summand of (T0-1)),
- g_I := |I|^{-1} a_I α_I = |Δ_I v||Δ_I w| / b_I = |q_I||Δ_I v|   (summand of (T0-2)),
- X(I) := Σ_{I'⊆I} |Δ_{I'} v||Δ_{I'} w| |I'|.

"Condition k holds with constant C" means the displayed inequality of NOTE §2 with that C for all J ∈ 𝒟 (I ⊆ J).
C_k(v,w) denotes the best constant (possibly ∞).

---------------------------------------------------------------------------------------------------------------------------

## 1. Two exact reformulations

### Lemma 1.1 (T_0 testing as a Carleson condition) [proved]
For every J ∈ 𝒟 (finite or infinite sums of nonnegative terms):
  ∫_J (Σ_{I⊆J} f_I χ_I)² v = Σ_{I⊆J} f_I (2X(I) − f_I v(I)),
and f_I v(I) = |Δ_I v||Δ_I w||I| ≤ X(I). Hence
  (1/w(J)) Σ_{I⊆J} f_I X(I) ≤ LHS(T0-1)(J)/⟨w⟩_J ≤ (2/w(J)) Σ_{I⊆J} f_I X(I),
and the same with (g_I, v(J)) for (T0-2).

Proof. Expand the square: F_J² = Σ_{I,I'} f_I f_{I'} χ_I χ_{I'}; dyadic intervals are nested or disjoint, so
∫_J F_J² v = Σ_I f_I² v(I) + 2 Σ_{I'⊊I} f_I f_{I'} v(I'). For fixed I, Σ_{I'⊆I} f_{I'} v(I') = Σ_{I'⊆I}|Δv||Δw||I'| = X(I)
(because f_{I'} v(I') = |Δ_{I'}v||Δ_{I'}w| a_{I'}^{-1} a_{I'}|I'|), so Σ_{I'⊊I} f_{I'}v(I') = X(I) − f_I v(I). Substituting gives
the identity; X(I) ≥ f_I v(I) gives X(I) ≤ 2X(I) − f_I v(I) ≤ 2X(I). Divide by |J|⟨w⟩_J = w(J). ∎

Consequences: (T0-1) ⟺ Σ_{I⊆J} f_I X(I) ≤ C w(J) ∀J; the "diagonal" Σ_{I⊆J} f_I² v(I) = Σ_{I⊆J} p_I² (Δ_I w)² a_I |I|
is ≤ 4 × [(1.2)-sum], and ≤ LHS(T0-1)·|J|.

### Lemma 1.2 (B-identity) [proved]
Let Q > 0 and B(a,b) = 4b(Q − ab) = 4Qb − 4ab². For any I ∈ 𝒟,
  B(a_I,b_I) − ½[B(a_{I_-},b_{I_-}) + B(a_{I_+},b_{I_+})] = (Δ_I w)² a_I + 2 Δ_I v Δ_I w · b_I.
Proof. Write a_{I_±} = a ± s, b_{I_±} = b ± t (a = a_I, b = b_I), so Δ_I v = −2s, Δ_I w = −2t. The linear part 4Qb has
zero second difference; ½Σ_±(a±s)(b±t)² = ab² + at² + 2bst. Hence the left side is 4(at² + 2bst) = a(2t)² + 2b(2s)(2t). ∎

Summing over the first N generations of J (𝒟_k(J) = subintervals of length 2^{-k}|J|):
  Σ_{k<N} Σ_{I∈𝒟_k(J)} (Δ_I w)² a_I |I| = B(x_J)|J| − Σ_{I∈𝒟_N(J)} B(x_I)|I| − 2 Σ_{k<N}Σ_{I∈𝒟_k(J)} Δ_I v Δ_I w · b_I |I|.   (1.2.1)
If (1.1) holds with constant Q then 0 ≤ B ≤ 4Qb on all x_I, so the first two terms on the right lie in [−4Q w(J), 4Q w(J)].

### Corollary 1.3 (what (1.2) means under (1.1)) [proved]
Assume (1.1) with constant Q. Put A_w^N(J) = Σ_{k<N}Σ_{I∈𝒟_k(J)} (−Δ_I v Δ_I w) b_I |I| (signed). Then
  |(1.2)-partial sum − 2A_w^N(J)| ≤ 4Q w(J).
So (1.2) holds iff sup_{J,N} A_w^N(J)/w(J) < ∞ (weighted anticorrelation of the jumps of v and w).
Symmetrically (1.3) holds iff sup_{J,N} A_v^N(J)/v(J) < ∞ with weight a_I instead of b_I.

### Corollary 1.4 (separated oscillation cannot help) [proved]
If Δ_I v · Δ_I w = 0 for every I ∈ 𝒟 and (1.1) holds with constant Q, then (1.2) and (1.3) hold with constant 4Q
(and (T0-1), (T0-2) hold trivially since α ≡ 0). Proof: (1.2.1) with the last sum = 0, B ≥ 0, B(x_J) ≤ 4Q b_J; let N → ∞. ∎
So for (N2) one needs genuinely anticorrelated jumps (Δ_I v Δ_I w < 0) on a large w-weighted set of intervals.

### Remark 1.5 (A_∞ obstructions) [conditional on the FKP/Buckley summation inequality, as used in P011 Thm 3.1]
If w ∈ A_∞ then Σ_{I⊆J} q_I² b_I |I| ≤ C w(J) ([FKP], [B]; P011 l. 773 uses it). With (1.1):
(1.2)-sum = Σ q_I² s_I b_I |I| ≤ Q C w(J). Hence **(N2) needs w ∉ A_∞**; symmetrically v ∈ A_∞ + (1.1) ⇒ (1.3).
By P011 Thm 3.1, **(N3) needs v ∉ A_∞ and w ∉ A_∞**.

---------------------------------------------------------------------------------------------------------------------------

## 2. (N1): (1.2)+(1.3)+(T0-1)+(T0-2) ⇏ (1.1)   [proved]

### Theorem 2.1
Let R_k = [2^{-k-1}, 2^{-k}) (k ≥ 0) and define W(x) = k + 1 for x ∈ R_k, W(x) = 2 for x ∉ (0,1) (W(0) arbitrary).
Then v = w = W satisfies (1.2) and (1.3) with constant 12, (T0-1) and (T0-2) with constant 104, and (1.1) fails:
⟨v⟩_{J_k}⟨w⟩_{J_k} = (k+2)² for J_k = [0, 2^{-k}).

Proof. (a) Averages and jumps. ⟨W⟩_{J_k} = Σ_{j≥k} 2^{k−j−1}(j+1) = Σ_{i≥0} 2^{−i−1}(k+1+i) = k + 2. In particular ∫_0^1 W = 2,
so for J = [0, 2^n), n ≥ 1, ⟨W⟩_J = 2^{-n}(2 + 2(2^n − 1)) = 2. Jumps:
Δ_{J_k} W = ⟨W⟩_{J_{k+1}} − W|_{R_k} = (k+3) − (k+1) = 2 (k ≥ 0); Δ_{[0,2^n)} W = 2 − 2 = 0 (n ≥ 1).
Every other dyadic I lies in (−∞,0), in [1,∞), or in a single R_k (a dyadic [m2^{-j},(m+1)2^{-j}) with m ≥ 1 and
m2^{-j} < 1 lies inside the R_k containing its left end, since both ends are multiples of 2^{-j} and 2^{-k} is a multiple of
2^{-j}); W is constant there, so Δ_I W = 0. Thus the only intervals with nonzero jump are the J_k, k ≥ 0, and for them
p = q = 2/(k+2), α_{J_k} = 4|J_k|/(k+2)².
A dyadic J contains some J_k only if J = [0, 2^m) for some m ∈ ℤ; for every other J all left-hand sides of
(1.2),(1.3),(T0-1),(T0-2) vanish.

(b) (1.2) = (1.3). For J = J_n (n ≥ 0):
|J_n|^{-1} Σ_{k≥n} (Δ_{J_k}W)² ⟨W⟩_{J_k}|J_k| = 2^n Σ_{k≥n} 4(k+2)2^{−k} = 4Σ_{i≥0}2^{−i}(n+2+i) = 8(n+2) + 8 = 8(n+3)
≤ 12 (n+2) = 12⟨W⟩_{J_n}. For J = [0,2^n), n ≥ 1: the sum is 2^{-n}·8·3 = 24·2^{-n} ≤ 12 ≤ 12·⟨W⟩_J (= 24).

(c) (T0-1) = (T0-2). For J = J_n and x ∈ R_m (m ≥ n) the intervals I ⊆ J_n, I ∋ x with α_I ≠ 0 are J_n,…,J_m, and
f_{J_k} = |Δv||Δw|/⟨v⟩ = 4/(k+2). So F(x) = F_m := 4Σ_{k=n}^{m} 1/(k+2) ≤ 4(m−n+1)/(n+2). Then
|J_n|^{-1}∫_{J_n} F² W = 2^n Σ_{m≥n} 2^{−m−1}(m+1)F_m² ≤ Σ_{i≥0} 2^{−i−1}(n+1+i)·16(i+1)²/(n+2)²
≤ (16/(n+2)) Σ_{i≥0} 2^{−i−1}(i+1)³ = (16/(n+2))·Σ_{j≥1} j³2^{−j} = 416/(n+2),
using n+1+i ≤ (n+2)(i+1) and Σ_{j≥1} j³ 2^{−j} = 26. This is ≤ 104(n+2) = 104⟨W⟩_{J_n} (indeed ≤ 416/(n+2)² ⟨W⟩_{J_n}).
For J = [0,2^n), n ≥ 1: F = F_{J_0} on [0,1) and F = 0 on [1,2^n) (no J_k contains points ≥ 1), so the left side is
2^{-n}∫_{[0,1)}F_{J_0}²W ≤ 2^{-n}·416/2 ≤ 104 ≤ 104⟨W⟩_J.

(d) (1.1): ⟨W⟩_{J_k}² = (k+2)² → ∞. ∎

Remarks. (i) The same proof works with I ⊊ J (the left sides only decrease). (ii) W ≥ 1, W ∈ L¹_loc.
(iii) Mechanism: W is a "dyadic logarithm" at 0: its averages grow linearly in the number of generations while all jumps
stay equal to 2, so all Carleson-type sums grow like ⟨W⟩ but ⟨W⟩² is unbounded. This confirms (and makes exact) the
heuristic of the openness check (log weights).

---------------------------------------------------------------------------------------------------------------------------

## 3. Gluing lemma (quantitative ⇒ qualitative) [proved]

### Lemma 3.1
Let (v_j, w_j), j ≥ 1, be weights on [0,1) with ⟨v_j⟩_{[0,1)} = ⟨w_j⟩_{[0,1)} = 1 and let C_k(j) be the best constant of
condition k computed over dyadic J ⊆ [0,1). Define v = v_j(· − j), w = w_j(· − j) on [j, j+1) (j ≥ 1), v = w = 1 elsewhere.
Then C_k(v,w) = sup_j C_k(j) for k ∈ {(1.2),(1.3),(T0-1),(T0-2)}, and C_{(1.1)}(v,w) = max(1, sup_j C_{(1.1)}(j)).

Proof. Translations by integers preserve 𝒟. Every unit dyadic interval has ⟨v⟩ = ⟨w⟩ = 1, so any dyadic I with |I| ≥ 2
has ⟨v⟩_{I_±} = ⟨w⟩_{I_±} = 1, hence Δ_I v = Δ_I w = 0; intervals in the complement of ∪_j[j,j+1) also have zero jumps.
A dyadic J either lies in a block B_j = [j,j+1), or is a union of unit intervals (then contains every block it meets).
In the first case the conditions at J are those of block j. In the second case every interval with nonzero jump that
meets J lies inside a block B ⊆ J, so the (1.2)-sum at J equals Σ_{B⊆J} S_B ≤ sup_j C(j) Σ_{B⊆J} w(B) ≤ sup_j C(j) w(J);
the same for (1.3); for (T0-1) the inner function equals the block function F_B on each B ⊆ J and vanishes elsewhere, so
∫_J F² v = Σ_{B⊆J} ∫_B F_B² v ≤ sup_j C(j) Σ_B w(B) ≤ sup_j C(j) w(J); same for (T0-2). (1.1) at such J equals 1. ∎

So: if a family of normalized blocks has C_k(j) → ∞ while the other constants stay bounded, the glued pair witnesses the
qualitative non-implication.

---------------------------------------------------------------------------------------------------------------------------

## 4. Partial pattern from spine blocks: (1.1),(1.3),(T0-2) hold; (1.2),(T0-1) fail   [proved]

### Proposition 4.1 (spine block)
Fix L ≥ 1 and η ∈ (0, 1/2]. On [0,1) let J_k = [0,2^{-k}), R_k = J_k∖J_{k+1}. Put b_k = (2−η)^k, a_k = (2−η)^{−k}
(0 ≤ k ≤ L) and define
  w = η b_k, v = a_k (3−2η)/(2−η) on R_k (0 ≤ k < L);  w = b_L, v = a_L on J_L.
Then ⟨w⟩_{J_k} = b_k, ⟨v⟩_{J_k} = a_k (0 ≤ k ≤ L), and
- (1.1) holds with constant 1;
- (1.3) holds with constant 8/3;
- (T0-2) holds with constant 16;
- (1.2) fails at J_0 with LHS/⟨w⟩_{J_0} = 8(1−η)²(1 − (1−η/2)^L)/η;
- (T0-1) at J_0: LHS/⟨w⟩_{J_0} ≥ 8(1−η)⁴(3−2η)(2−η)^{−3}(1 − (1−η/2)^L)/η.
With η = 1/L and L ≥ 4: (1.2)/⟨w⟩ at J_0 is ≥ L and (T0-1)/⟨w⟩ at J_0 is ≥ 0.3 L, the others stay bounded, and
⟨v⟩_{[0,1)} = ⟨w⟩_{[0,1)} = 1, so by Lemma 3.1 the glued pair satisfies (1.1), (1.3), (T0-2) and violates (1.2), (T0-1).

Proof. Averages: (b_{k+1} + ηb_k)/2 = ((2−η) + η)b_k/2 = b_k, and (a_{k+1} + a_k(3−2η)/(2−η))/2 = a_k(1 + 3 − 2η)/(2(2−η)) = a_k.
Jumps (k < L): Δ_{J_k}w = b_{k+1} − ηb_k = 2(1−η)b_k, Δ_{J_k}v = a_{k+1} − a_k(3−2η)/(2−η) = −2(1−η)a_k/(2−η). All other
intervals lie in a ring or in J_L where both weights are constant. Products: a_kb_k = 1; on R_k the product is
η(3−2η)/(2−η) ≤ 1; so (1.1) holds with constant 1.
(1.2) at J_n (n < L): 2^n Σ_{k=n}^{L−1} 4(1−η)² b_k² a_k 2^{−k} / b_n = 4(1−η)² Σ_{k=n}^{L−1} (1−η/2)^{k−n}
= 8(1−η)²(1 − (1−η/2)^{L−n})/η, maximal at n = 0. (J inside rings or J_L: 0.)
(1.3) at J_n: 2^n Σ_{k≥n} 4(1−η)²(2−η)^{−2} a_k² b_k 2^{−k}/a_n = 4(1−η)²(2−η)^{−2} Σ_{k≥n} (2(2−η))^{−(k−n)}
≤ (4/2.25)·(1 − 1/3)^{−1} = 8/3 (η ≤ 1/2 gives (2−η)² ≥ 2.25 and 2(2−η) ≥ 3).
(T0-2) at J_n: g_{J_k} = |q||Δv| = 2(1−η)·2(1−η)a_k/(2−η); on R_m (m ≥ n) and on J_L the inner function is
G ≤ Σ_{k≥n} g_{J_k} ≤ 4(1−η)²(2−η)^{−1} a_n Σ_{j≥0}(2−η)^{−j} = 4(1−η)a_n ≤ 4a_n. Hence
|J_n|^{-1}∫_{J_n} G² w ≤ 16 a_n² 2^n w(J_n) = 16 a_n² b_n = 16 a_n = 16⟨v⟩_{J_n}.
(T0-1) at J_0, keeping only the diagonal term I = J_m on R_m: f_{J_m} = |p||Δw| = (2(1−η)/(2−η))·2(1−η)b_m, so
∫_{J_0}F²v ≥ Σ_{m<L} |R_m| v|_{R_m} f_{J_m}² = Σ_m 2^{−m−1} a_m (3−2η)(2−η)^{−1}·16(1−η)⁴(2−η)^{−2} b_m²
= 8(1−η)⁴(3−2η)(2−η)^{−3} Σ_{m<L}(1−η/2)^m, which is the stated bound (⟨w⟩_{J_0} = 1).
With η = 1/L: 1 − (1−1/(2L))^L ≥ 1 − e^{−1/2} > 0.39, so for L ≥ 4 (then 1−η ≥ 3/4, 3−2η ≥ 5/2, (2−η)^{−3} ≥ 1/8):
(1.2)/⟨w⟩ ≥ 8·0.39·(3/4)²·L > 1.7 L ≥ L, and (T0-1)/⟨w⟩ ≥ 8·(3/4)⁴·(5/2)·(1/8)·0.39·L > 0.30 L. ∎
(Exact values from code_A/check_examples.py, L = 4, 8, 12, 16, η = 1/L, depth N = L+2: sup (1.2) = 7.4487, 19.7607, 32.2613,
44.8076 = the closed form above; sup (T0-1) = 11.80, 44.41, 80.50, 117.44; (1.1) = 1; (1.3) ≤ 1.26; (T0-2) ≤ 13.31.)

Corollary 4.2. {(1.1),(1.3),(T0-2)} ⇏ (1.2) and {(1.1),(1.3),(T0-2)} ⇏ (T0-1); symmetrically
{(1.1),(1.2),(T0-1)} ⇏ (1.3), (T0-2). (Strengthens [N]'s "(1.1) ⇏ (1.2)".) [proved]

Why spine weights cannot do more (heuristic, recorded as a forbidden route): along a spine with w-mass conserved
(the only way (1.2) can grow linearly), (1.1) forces a_{k+1}/a_k ≈ 1/2 on average, i.e. |p| ≈ 1, and then the diagonal of
(T0-1) is comparable to the (1.2)-sum (Lemma 1.1). So (1.2) and (T0-1) fail or hold together on spines.

---------------------------------------------------------------------------------------------------------------------------

## 5. (N2) and (N3): necessary features of a witness, obstructions, evidence   [OPEN]

Notation: K_{v|w}(J) := w(J)^{-1} Σ_{I⊆J} p_I² b_I |I|, K_{v|w} := sup_J K_{v|w}(J) ("relative A_∞ sum of v seen by w";
for v = w this is the Buckley/FKP sum, finite iff w ∈ A_∞). Symmetrically K_{w|v}(J) := v(J)^{-1} Σ_{I⊆J} q_I² a_I |I|.

### Lemma 5.1 (relative A_∞ control of (1.2)) [proved]
If (1.1) holds with constant Q and K := K_{v|w} < ∞, then (1.2) holds with constant 4Q(1+√K)².
Symmetrically (1.1) + K_{w|v} < ∞ ⇒ (1.3).

Proof. Let S_N be the (1.2)-partial sum of (1.2.1) at J. Since |Δ_I v||Δ_I w| b_I = (|Δ_I w|√a_I)(|p_I| √a_I b_I),
Cauchy–Schwarz gives Σ_{gen<N} |Δ_I v||Δ_I w| b_I |I| ≤ S_N^{1/2} (Σ_I p_I² s_I b_I |I|)^{1/2} ≤ S_N^{1/2} (Q K w(J))^{1/2}.
By (1.2.1), S_N ≤ 4Q w(J) + 2 S_N^{1/2}(QKw(J))^{1/2}, so √S_N ≤ √(QKw(J)) + √(Q(K+4)w(J)) ≤ 2(1+√K)√(Qw(J)). Let N→∞. ∎

### Lemma 5.2 (relative A_∞ control of (T0-1)) [conditional on P011 Lemma 3.3, case α = 1]
P011 Lemma 3.3 (TeX l. 863–875, α = 1, rescaled from constant 1 to constant Q in (1.1)) states X(I) ≤ C(1)√Q √(a_I b_I) |I|.
Granting it: if (1.1) holds with Q, (1.2) with C_12 and K := K_{v|w} < ∞, then (T0-1) holds with constant 2C(1)√(Q C_12 K).
With Lemma 5.1: (1.1) + K_{v|w} < ∞ ⇒ (1.2) and (T0-1); (1.1) + K_{w|v} < ∞ ⇒ (1.3) and (T0-2).

Proof. Lemma 1.1: LHS(T0-1)(J)|J| ≤ 2Σ_{I⊆J} f_I X(I) ≤ 2C(1)√Q Σ_I (|Δ_I w|√(a_I|I|)) (|p_I|√(b_I|I|))
≤ 2C(1)√Q (Σ(Δ_I w)² a_I|I|)^{1/2} (Σ p_I² b_I|I|)^{1/2} ≤ 2C(1)√Q (C_12 w(J))^{1/2} (K w(J))^{1/2}. ∎

### Corollary 5.3 (what a witness must look like)
- (N2) witness: K_{v|w} = ∞ [proved, Lemma 5.1]; Buckley sum of w unbounded, so w ∉ A_∞ [Remark 1.5];
  jumps anticorrelated on a large w-weighted set [Cor. 1.3, 1.4].
- (N3) witness: K_{v|w} = ∞ [conditional on P011 Lemma 3.3]; v ∉ A_∞ and w ∉ A_∞ [P011 Thm 3.1].
So in both missing cases v must have unbounded *logarithmic* oscillation along w-typical paths while the product
⟨v⟩⟨w⟩ stays bounded.

### 5.4 Path bookkeeping [identities proved; consequences heuristic]
(i) Lebesgue identity (second difference of ab): Σ_{I⊆J, gen<N} Δ_I v Δ_I w |I| = 4(Σ_{I∈𝒟_N(J)} s_I|I| − s_J|J|).
(ii) w-weighted identity: (1.2.1).
Reading: let P_0 pick a child with probability ½ and P_w with probability w(I_±)/w(I). Then
E_0[s_child | I] = s_I(1 + p_I q_I/4),  E_w[s_child | I] = s_I(1 + q_I²/4 + p_I q_I/2),
and (I_k = level-k interval of the random path started at J):
(1.2)(J) = E_w[Σ_k q_{I_k}² s_{I_k}],  Y(J) := w(J)^{-1}Σ_{I⊆J}(−Δ_IvΔ_Iw)_+ b_I|I| = E_w[Σ_k (−p q)_+ s],
LHS(T0-1)(J)/⟨w⟩_J ∈ [1,2] · E_w[Σ_k |p q| X(I_k)/|I_k|],  X(I)/|I| = E_0[Σ_{I'⊆I} |p' q'| s' | I] ≥ |p_I q_I| s_I,
(1.3), (T0-2): same with (P_v, p ↔ q).
For (N2): (1.2) ≤ 4Q + 2Y (Cor. 1.3) must be unbounded while E_w[Σ|pq| X/|·|] stays bounded. Hence on the anticorrelated
intervals carrying Y one needs (a) |p_I q_I| → 0 and (b) X(I)/|I| ≪ s_I: the *Lebesgue*-average activity below I must be
much smaller than the *w*-average activity below I. By (i), along anticorrelated steps the Lebesgue-average activity is
4 × the Lebesgue-average loss of product, so (b) means: w concentrates (non-A_∞) on a Lebesgue-small set, and the
anticorrelated activity is switched on only on w-heavy intervals. The rule must depend on the state (b_I relative to
its ancestors), not only on the level. The (N3) heuristic is analogous with the roles of (1.2) and (T0-1) exchanged:
large E_w[Σ|pq| X/|·|] with E_w[Σ q² s] bounded and E_v[Σ|pq| X/|·|] bounded.

### 5.5 Forbidden routes
(a) Exact spines [proved, for the degenerate limit]. Suppose the only jumps are at J_k = [0,2^{-k}) ⊆ [0,1) and
|q_{J_k}| = 2 (all w-mass of J_k goes to J_{k+1}; w ≡ 0 on the rings, a limit of the weights of §4). Write s_k = s_{J_k}
and choose the sign p̃_k = ±p_{J_k} so that s_{k+1} = (2 + p̃_k) s_k. Since w(J_k) = w(J_n) for k ≥ n,
(1.2)(J_n) = 4 Σ_{k≥n} s_k,
LHS(T0-1)(J_n)/⟨w⟩ ≤ 8 Σ_{k≥n} |p_k| Σ_{m≥k} |p_m| s_m 2^{k−m} ≤ 64 Σ_{m≥n} s_m = 16·(1.2)(J_n),
LHS(T0-1)(J_n)/⟨w⟩ ≥ diagonal = 4 Σ_{k≥n} p_k² s_k.
If (1.1) holds with Q: on G = {k : p̃_k ≥ −½} one has s_k ≤ 2(s_{k+1} − s_k), and Σ_{k∈G}(s_{k+1} − s_k) ≤ Q + Σ_{k∉G} s_k
(telescoping, s_{k+1} − s_k ≥ −s_k); off G, p_k² > ¼. Hence Σ_{k≥n} s_k ≤ 2Q + 3Σ_{k∉G} s_k ≤ 2Q + 12 Σ_k p_k² s_k, i.e.
(1.2)(J_n) ≤ 8Q + 12·(T0-1)(J_n). So on exact spines (1.2) and (T0-1) hold or fail together: neither (N2) nor (N3)
can be realised there. For genuine spine weights (rings carrying w-mass, weights constant on rings) [heuristic]: w-mass
leaks at rate (1 − |q_k|/2)/2 per level, so (1.2) can only grow if |q_k| ≈ 2 on most of the w-mass, and then (1.1) forces
|p_k| ≈ 1 and the diagonal of (T0-1) is comparable to (1.2) (this is what Prop. 4.1 exhibits).
Exact v-spines [proved, degenerate limit]: if instead |p_{J_k}| = 2 (all v-mass follows the spine, v ≡ 0 on the rings),
then v(J_k) = v(J_n), a_k = 2^{k−n} a_n, and LHS(T0-1)(J_n)/⟨w⟩ = 4 s_n (Σ_{k≥n} |q_k| b_k/b_n)². Using
b_k/b_n ≤ min(2^{k−n}, (Q/s_n) 2^{n−k}) (halving, and (1.1) at J_k) one gets Σ_{k≥n}|q_k| b_k/b_n ≤ 8√(Q/s_n), so
(T0-1) ≤ 256 Q there: (1.1) alone controls (T0-1) on v-spines, and (T0-2) ≍ (1.3) up to 8Q by the mirror of the above.

(b) Level-uniform Riesz products [formulas proved; impossibility heuristic]. For v = Π_k(1 + ε_k h_k), w = Π_k(1 + δ_k h_k)
(h_k = Σ_{|I|=2^{-k}} (χ_{I_-} − χ_{I_+}), |ε_k|,|δ_k| < 1) one has p_I = 2ε_k, q_I = 2δ_k for |I| = 2^{-k}, and, for |J| = 2^{-n},
with A_j = 1+δ_j²+2ε_jδ_j, A'_j = 1+ε_j²+2ε_jδ_j, c_j = 1+ε_jδ_j, π_j = max((1+ε_j)(1+δ_j),(1−ε_j)(1−δ_j)):
max_{|J|=2^{-n}} s_J = Π_{j<n} π_j;  (1.2)(J) = 4 s_J Σ_{k≥n} δ_k² Π_{j=n}^{k−1} A_j;  (1.3)(J) = 4 s_J Σ_{k≥n} ε_k² Π_{j=n}^{k−1} A'_j;
LHS(T0-1)(J)/⟨w⟩_J ∈ [1,2]·16 s_J Σ_{k≥n} |ε_kδ_k| Π_{j=n}^{k−1} A_j Σ_{m≥k} |ε_mδ_m| Π_{j=k}^{m−1} c_j; (T0-2): A → A'.
The same per-level factors drive the w-average (A_j) and the Lebesgue average (c_j), so 5.4(b) cannot be arranged; we did
not find sequences realising (N2) or (N3) here, but did not prove impossibility in full.

(c) Self-similar constructions with finitely many states (fixed jump ratios chosen by a finite automaton) were only
explored by hand and through the optimizer below; no separation of (1.2) or (T0-1) from the other conditions was seen.
The (N1) witness needs an unbounded state (the generation counter of §2), and we expect the same for (N2)/(N3)
[heuristic].

### 5.6 Numerical evidence [numerical]
Local optimisation (not a global search) over pairs of positive step weights on 2^N dyadic cells of [0,1) (θ = (log v, log w)
∈ [−25,25]^{2^{N+1}}; smoothed log-ratio target / max(other four), annealed; L-BFGS-B; 4–6 random restarts per depth;
all five constants computed exactly over every J ⊆ [0,1) by the recursions of code_A/dyadic.py, which agree with direct
evaluation; code_A/optimize_ratio.py). Best ratios found:

| depth N | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| (1.2) / max(1.1, 1.3, T0-1, T0-2)  [N2] | 4.904 | 5.249 | 5.421 | 5.503 | 5.542 | 5.560 |
| (T0-1) / max(1.1, 1.2, 1.3, T0-2)  [N3] | 2.475 | 3.205 | 3.482 | 3.940 | 4.412 | 4.818 |
| (T0-1) / max(1.1, 1.2, 1.3)  [M3', (T0-2) free] | – | 10.586 | 10.863 | 11.404 | 11.601 | 11.749 |

For N2 the binding constraint at the optimum is (1.1), with (T0-1), (T0-2) within 15% of it; the ratio is flat from N = 6 on.
For M3' the optimum is nearly symmetric ((T0-2) ≈ (T0-1), (1.2) ≈ (1.3) ≈ 1.4·(1.1)) and the ratio also looks saturated (≈ 12).
For N3 the binding ones are (1.2) and (T0-2); (1.1) is far from binding ((1.2)/(1.1) ≈ 19 at N = 8). The N3 optimum
at N = 6 is spine-like: w is essentially a point mass on one dyadic path (w ≈ 10^{-9} elsewhere), products along that
path oscillate in [0.1, 1], v is spread over the rings (code_A/inspect_best.py). That is, the optimizer exploits the bounded
constant (≤ 16) of 5.5(a), and the slow growth is consistent with saturation below 16.
Interpretation: inconclusive. No growth mechanism appears at depth ≤ 8. Even the proven (N1) family only separates
through the number of generations, and a witness for (N2)/(N3), if it exists, needs the state-dependent multiscale
structure of 5.4, which is unlikely to be visible at depth 8. The flat N2 curve is weak evidence that either (N2) fails
(an inequality (1.2) ≤ C(Q + C_13 + C_T01 + C_T02) would hold) or the separation grows extremely slowly.

### 5.7 Smallest missing statements
By Lemma 3.1, (N2) and (N3) follow from (and in practice amount to) the following quantitative statements.
(M2) For every M there are positive step weights v, w on [0,1) with ⟨v⟩ = ⟨w⟩ = 1, (1.1) with constant 1, and (1.3),
(T0-1), (T0-2) with an absolute constant C_0, such that Σ_{I⊆[0,1)} (−Δ_I v Δ_I w) ⟨w⟩_I |I| ≥ M (Cor. 1.3).
Required features: K_{v|w} ≥ c M, w ∉ A_∞ uniformly, |p_I q_I| small and X(I)/|I| ≪ s_I on the carrying intervals (5.4).
(M3) For every M a block as above with (1.1), (1.2), (1.3), (T0-2) bounded by C_0 and Σ_{I⊆[0,1)} f_I X(I) ≥ M (Lemma 1.1).
Required: K_{v|w} large [cond.], v, w far from A_∞, not (close to) an exact spine.
(M3') (weaker, implied by (M3)): (1.1)+(1.2)+(1.3) ⇏ (T0-1), i.e. the three Carleson-type conditions do not imply
boundedness of T_0. This would already show that the Bellman-type conditions alone do not capture T_0.

---------------------------------------------------------------------------------------------------------------------------

## 6. Status of the full table

"Fail-set" of a pair = set of conditions it violates. Proved realisable fail-sets (all by explicit blocks + Lemma 3.1;
since the glued pair's constants are the sup over its blocks, realisable fail-sets are closed under unions):

| fail-set | witness |
|---|---|
| ∅ | v = w = 1 |
| {1.1} | Theorem 2.1 (truncated W/2 as normalized blocks, or W itself) |
| {1.2, T0-1} | Proposition 4.1 |
| {1.3, T0-2} | Proposition 4.1 with v ↔ w |
| {1.1,1.2,T0-1}, {1.1,1.3,T0-2}, {1.2,1.3,T0-1,T0-2}, all five | unions (glue blocks of the families above) |

So 8 of the 32 patterns are realised [proved]. The four-implies-fifth table:

| implication | status |
|---|---|
| (1.2),(1.3),(T0-1),(T0-2) ⇒ (1.1) | false [proved, Thm 2.1] |
| (1.1),(1.3),(T0-1),(T0-2) ⇒ (1.2)  (and v↔w) | OPEN = (N2); necessary features Cor. 5.3, 5.4 |
| (1.1),(1.2),(1.3),(T0-2) ⇒ (T0-1)  (and v↔w) | OPEN = (N3); necessary features Cor. 5.3 |

If (M2), (M3) and their mirror images hold, the fail-sets {1.2}, {1.3}, {T0-1}, {T0-2}, {1.1} are all realised by
normalized blocks, and by union-closure all 32 patterns occur. So, with normalized blocks, independence and strong
independence are equivalent.
