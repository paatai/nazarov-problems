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

## 5. Work in progress: (N2) and (N3)

(to be filled)
