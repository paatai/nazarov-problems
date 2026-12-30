Curated by Paata Ivanisvili

# N191, constructor A (packing-cantor-sums-5): complete proofs of Theorems P, H and Corollaries C, D of packing-cantor-sums-4; exceptional dilations have dimension 0

Started Tue 29 Dec 2026, 21:28 PT. Sections are appended in order; the claims are in Section 1, the proofs follow.

**Status: PARTIAL.** The printed question is not answered (Section 10). Everything stated in Section 1 is proved below.
Nothing stated in `packing-cantor-sums-4` was found to be false. Its Lemma 1 is correct. Theorem P follows from Lemma 1 in a few lines.
The proof of Theorem H needs one ingredient besides the pair version of the diameter lemma: a count of the births of polylogarithmic
depth through the discrepancy of the rotation (Lemma 3). The pair lemma alone does not suffice (Remark 7.2). New here is Theorem E:
for every pair with a, b < 1/3, s < 1 and irrational ratio (in particular whenever s < log 2/log 3), the dilations λ with P^s(C_a + λC_b) = 0 form a set
of Hausdorff dimension 0.
Also new, Theorem F: for λ = 1 and the parameter b, every Ahlfors-regular parameter measure of positive dimension (for a, b < 1/3)
gives full measure to the pairs with positive packing measure (sheet item (7) needed dimension > d_a + d_b).

## 0. Setting (as in packing-cantor-sums-4)

0 < a, b < 1/2, d_a = log 2/log(1/a), d_b = log 2/log(1/b), s = d_a + d_b < 1, θ = log(1/a)/log(1/b) irrational, λ > 0; β = 1/a, γ = 1/b, so b^θ = a.
C_a = {(1-a) Σ_{i≥0} w_i a^i : w ∈ {0,1}^N}, μ_a its natural measure; K = C_a × C_b, μ = μ_a × μ_b, p ∈ K has fair independent digits w_i(p), w'_i(p).
π(x,y) = x + λy, ν = ν^λ = π_*μ, E_λ = C_a + λC_b = π(K). k(n) = ⌈nθ⌉, so b^{k(n)} ≤ a^n < b^{k(n)-1}.
Level-n cylinder Q_n(p) = {q ∈ K : w_i(q) = w_i(p) (i < n), w'_i(q) = w'_i(p) (i < k(n))}; M_n(p) = #{level-n cylinders Q : dist(π(Q), π(p)) ≤ a^n}.
U = (1-a)(1 + Σ_{i≥1} δ_i a^i), V = (1-b)(1 + Σ_{i≥1} δ'_i b^i) with independent δ_i, δ'_i ∈ {-1,0,1}, P(0) = 1/2, P(±1) = 1/4.
λ_{JK} = λ b^K/a^J; W = [w_-, w_+] = [(1-2a)/2, 2/(1-2b)]; KK(J) = {K ≥ 0 : λ_{JK} ∈ W}; N_1 = 1 + ⌊log(w_+/w_-)/log γ⌋ ≥ #KK(J).
ξ_J = frac(Jθ + log_γ λ). J_λ = min{J ≥ 0 : λa^{-J} > b w_+}; for J ≥ J_λ every integer K with λ_{JK} ∈ W is ≥ 0 (K ≤ -1 gives
λ_{JK} ≥ λa^{-J}/b > w_+), so it lies in KK(J). For m ≥ 1, φ_m(x) = Σ_{i ∈ Z, γ^{x+i} ∈ W} (1/4)(γ^{x+i}/λ)^{d_b} a^{-ms} P(|U - γ^{x+i}V| ≤ (2+λ)a^m), x ∈ R/Z.
Configurations: for m ≥ 1 put m' = ⌈mθ⌉. A configuration c of depth m is a pair of strings (δ_1..δ_m), (δ'_1..δ'_{m'}) with entries in {-1,0,1};
t_U(c), t_V(c) are the numbers of non-zero entries, t(c) = t_U + t_V; U_c, V_c are U, V with these entries and all later entries 0.
Its cylinder is the set of the points (U, V) whose first entries are those of c. c is *near-coincident at (J,K)* if its cylinder contains a point
with |U - λ_{JK}V| ≤ (2+λ)a^m. c is *M-sparse* if t_U(c) ≤ M and t_V(c) ≤ M. (J,K) is an *M-birth of depth m* if some M-sparse configuration of
depth m is near-coincident at (J,K); D(J) = sup{m : (J,K) is an M-birth of depth m for some K ∈ KK(J)} ∈ {-∞} ∪ [1,∞]. *J is alive at n* if
D(J) ≥ n - J. (Truncating a near-coincident configuration to a smaller depth keeps it near-coincident and M-sparse, so (J,K) is an M-birth of
every depth m ≤ D(J).)

## 1. Claims

**Lemma 1 (cluster decomposition; every pair).** There are c_1, N_0 (depending on a, b, λ) such that for all n and p
M_n(p) ≤ N_0 + Σ_{J < n-c_1} Σ_{K ∈ KK(J)} N_{JK}(p,n), where N_{JK}(p,n) = 0 unless w_J(p) ≠ w'_K(p), and Σ_{K ∈ KK(J)} E_p N_{JK}(p,n) ≤ φ_{n-J}(ξ_J).
Moreover φ_m is continuous for m ≥ m_1, ∫_0^1 φ_m ≤ C a^{m(1-s)}, and, for J ≥ J_λ, φ_m(ξ_J) ≤ C_λ Σ_{K ∈ KK(J)} Σ_c 2^{-t(c)}, the inner sum over the
configurations c of depth m that are near-coincident at (J,K), C_λ = (w_+/λ)^{d_b}/4. (Same as in -4, with the last sentence added; for J < J_λ
the sum defining φ_m(ξ_J) may contain terms with K < 0, which are not digit positions.)

**Theorem P (pointwise criterion; every pair).** Let H(n) ⊂ {0,...,n-c_1-1} and L(n) = Σ_{J < n-c_1, J ∉ H(n)} φ_{n-J}(ξ_J). If |H(n)| ≤ H and
L(n) ≤ Λ for infinitely many n, then P^s(C_a + λC_b) > 0.

**Lemma 2 (pair lemma; a, b algebraic).** For every M ≥ 1 and Λ_0 > 0 there are E_M and C_M such that the following holds for every λ ∈ (0, Λ_0]. If J_1 < J_2 are
alive at n (for this λ and M), and d = J_2 - J_1, then d ≤ E_M or n - J_2 < Φ_M(d) := (C_M log(2d))^{4M+1}.

**Lemma 3 (births of moderate depth; a, b algebraic).** There are η > 0 and, for every M and Λ_0 > 0, a constant C'_M such that for every λ ∈ (0, Λ_0] and all N, L ≥ 1:
#{0 ≤ J < N : D(J) ≥ L} ≤ C'_M L^{2M}(N a^L + N^{1-η}).

**Theorem H (heavy births are sparse; a, b algebraic).** Let log b/log a be irrational. For every M ≥ 1, ε ∈ (0,1) and λ > 0 there are μ_* and H
such that for every N ≥ 1 the set
H_M(n) = {0 ≤ J < n-c_1 : J < J_λ or J ≥ n-c_1-μ_* or J is alive at n}
has at most H elements for all n ∈ (N, 2N] except at most εN of them. (μ_* depends on a, b, M, ε and an upper bound for λ; H also on c_1, J_λ.)

**Corollary C (a, b algebraic).** Fix M, take ε = 1/4 in Theorem H, and let L_M(n) be L(n) of Theorem P for H(n) = H_M(n). If
liminf_{N→∞} (1/N) Σ_{N < n ≤ 2N} L_M(n) < ∞, then P^s(C_a + λC_b) > 0.

**Corollary D (a, b algebraic, a, b < 1/3).** For ρ > 0 let Med(J,m) = Σ_{K ∈ KK(J)} Σ_c 2^{-t(c)}, the inner sum over the configurations c of
depth m near-coincident at (J,K) with max(t_U,t_V) > M and t(c) < ρ(m+m'). If for some M ≥ 1 and ρ > 0
liminf_{N→∞} (1/N) Σ_{0 ≤ J < 2N} Σ_{m ≥ 1} Med(J,m) < ∞, then P^s(C_a + λC_b) > 0. (In -4 it was stated for s < log 2/log 3, which implies
a, b < 1/3; the tilted Lemma 4 gives the larger range.)

**Proposition G (shallow near-coincidences; θ of finite type).** Suppose that ||qθ|| ≥ c q^{-τ} for all integers q ≥ 1 (true for algebraic a, b,
by Lemma 5.1(b)). Let η = 1/(1+τ) and c_G = η/(2s log(1/a)). For every λ > 0 there is C (uniform for λ in compact subsets of (0,∞)) such that for every N ≥ 2
Σ_{N<n≤2N} Σ_{J<n-c_1, n-J ≤ c_G log N} φ_{n-J}(ξ_J) ≤ C N.

**Corollary G (the remaining obstacle is deep and medium).** Let 0 < a, b < 1/3, s < 1, M ≥ 1, ρ > 0. (i) If a, b are algebraic and
liminf_N N^{-1} Σ_{J<2N} Σ_{m > c_G log N} Med(J,m) < ∞, then P^s(C_a + λC_b) > 0. (ii) If θ is of finite type and
liminf_N N^{-1} Σ_{J<2N} Σ_{m > c_G log N} Non(J,m) < ∞, where Non(J,m) = Σ_{K∈KK(J)} Σ_c 2^{-t(c)} over the configurations c of depth m near-coincident
at (J,K) with t(c) < ρ(m+m'), then P^s(C_a + λC_b) > 0.

**Theorem E (exceptional dilations; every pair with a, b < 1/3).** Let 0 < a, b < 1/3 with s = d_a + d_b < 1 and log b/log a ∉ Q (this covers
all pairs with s < log 2/log 3, since then a, b < 1/3).
Then the set {λ > 0 : P^s(C_a + λC_b) = 0} has Hausdorff dimension 0.
(Known before: it has Lebesgue measure 0 and is meager (sheet item (9)), and Hausdorff dimension at most s [PSS, Prop. 1.3].)

**Theorem F (parameter b, λ = 1; regular parameter measures of any positive dimension).** Let 0 < a < 1/3, let I = [b_1, b_2] ⊂ (0, 1/3) with
d_a + d_{b_2} < 1, and let ρ be a finite Borel measure with support in I which is Ahlfors β-regular on its support for some β > 0
(c_ρ r^β ≤ ρ(B(x,r)) ≤ C_ρ r^β for x ∈ supp ρ, 0 < r ≤ 1). Then P^{d_a+d_b}(C_a + C_b) > 0 for ρ-almost every b.
(Sheet item (7) proves this under the condition β > d_a + d_{b_2}; here any β > 0 is allowed, for a, b < 1/3. Example: for
a = 1/8 and H^{δ_2}-almost every α ∈ E_2 = {[0;c_1,c_2,...] : c_i ∈ {1,2}}, δ_2 = 0.531…, the pair (1/8, 8^{-1/α}) has positive packing measure; item (7)
gives this only for α < 3δ_2 - 1 = 0.59…, while E_2 ⊂ [0.366, 0.733].)

**On the printed question (Section 10).** It is not answered. For s = 1 the answer is no (sheet item (2)). For s < 1 and a given pair, Theorems P, H,
Proposition G and Lemma 5 reduce positivity, for algebraic a, b < 1/3, to the bound of Corollary G(i) for deep medium near-coincidences (depth
> c_G log n, more than M and fewer than ρ·depth non-zero digit differences); for every pair of finite type with a, b < 1/3, such as the sheet's
example (1/8, 8^{-(1+√5)/2}), to the bound of Corollary G(ii) for deep non-dense ones. These are not controlled. The theorem
for algebraic pairs with d_a + d_b > 1 (paper cantor-sums-algebraic) does not transfer: it gives a density in L^t with some t > 2, a statement with
room, while the question asks for a bound without loss at the critical exponent.

## 2. Ledger
- Lemma 1, Theorem P: [proved], Sections 3, 4; every pair. Quoted: density theorem for packing measures (sheet item (8)) in the form
  "P_μ(liminf_n M_n(p) < ∞) > 0 ⇒ P^s(C_a + λC_b) > 0", see Section 4.
- Lemma 2: [proved], Section 5. Quoted: Lemma 3.3 of paper cantor-sums-algebraic (Matveev's theorem + Northcott), restated as Lemma 5.1.
- Lemma 3: [proved], Section 6. Quoted: Lemma 3.3(b) of cantor-sums-algebraic (finite type of θ), Erdős–Turán inequality.
- Theorem H: [proved], Section 7. Corollary C: [proved], Section 8.
- Proposition G, Corollary G: [proved], Section 8 (Koksma's inequality, Lemma 5).
- Corollary D, Theorem E: [proved], Sections 8, 9. Quoted: Shmerkin, Ann. of Math. 189 (2019), Theorem 1.11 (with its uniformity in x), the model
  of Lemma 7.1 and the verification of the hypotheses in the proof of Theorem 7.2, and Lemma 1.7; Frostman's lemma. The key input is Lemma 4, a
  uniform Frostman bound for projections of tilted three-digit measures (weights 1/(1+2^κ), 2^{κ-1}/(1+2^κ)); with κ chosen so that
  s log_2(1+2^κ) ≤ 1 it controls the configurations with many non-zero digits for every s < 1 (Lemma 5).
- Theorem F: [proved], Section 9A. Quoted in addition: Lemma 5.2 of paper packing-cantor-sums (transversality computation, redone in 9A),
  Mauldin–Urbański [MU] for the example.
- The printed question: [open]. Section 10.

## 3. Proof of Lemma 1

*Separation.* Let Q be a level-n cylinder with dist(π(Q), π(p)) ≤ a^n; fix q ∈ Q with |π(q) - π(p)| ≤ a^n. Let J_Q = min{i < n : w_i(Q) ≠ w_i(p)},
K_Q = min{i < k(n) : w'_i(Q) ≠ w'_i(p)} (min ∅ = ∞). Then π(q) - π(p) = X + λY, X = (1-a) Σ_i ε_i a^i, Y = (1-b) Σ_i ε'_i b^i, ε_i = w_i(q) - w_i(p),
ε'_i = w'_i(q) - w'_i(p). If J_Q = ∞, then |X| ≤ (1-a) Σ_{i ≥ n} a^i = a^n. Otherwise, with J = J_Q and ε = ε_J = ±1, X = ε a^J U_q, where
U_q = (1-a)(1 + Σ_{i≥1} ε ε_{J+i} a^i) ∈ [1-2a, 1]. Likewise |Y| ≤ b^{k(n)} ≤ a^n if K_Q = ∞, and Y = ε' b^K V_q, V_q ∈ [1-2b, 1], if K = K_Q < ∞.
Choose integers c_1, c_2 ≥ 1 with a^{c_1} ≤ (1-2a)/(2+2λ) and b^{c_2-1} ≤ λ(1-2b) a^{c_1}/4. Then:
(a) J < ∞ = K_Q: a^J(1-2a) ≤ |X| ≤ |X+λY| + λ|Y| ≤ (1+λ)a^n, so a^{J-n} ≤ (1+λ)/(1-2a) < a^{-c_1}, J > n - c_1.
(b) J_Q = ∞ > K: λ b^K (1-2b) ≤ λ|Y| ≤ |X+λY| + |X| ≤ 2a^n < 2b^{k(n)-1}; if K ≤ k(n)-c_2-1, then b^{K-k(n)+1} ≥ b^{-c_2} ≥ 4/(bλ(1-2b)) > 2/(λ(1-2b)),
    a contradiction. So K ≥ k(n) - c_2.
(c) both finite, ε = ε': X and λY have the same sign, so |X+λY| ≥ max(a^J(1-2a), λb^K(1-2b)); as in (a), (b): J > n - c_1, K ≥ k(n) - c_2.
(d) both finite, ε = -ε', J ≥ n - c_1: λb^K(1-2b) ≤ |X+λY| + |X| ≤ a^n + a^J ≤ 2a^{n-c_1} < 2a^{-c_1}b^{k(n)-1}; as in (b), K ≥ k(n) - c_2.
(e) both finite, ε = -ε', J < n - c_1: then a^n ≤ a^{J+c_1+1} ≤ a^J(1-2a)/2; so λb^K ≥ λb^K V_q ≥ |X| - |X+λY| ≥ a^J(1-2a)/2, and
    λb^K(1-2b) ≤ λb^K V_q ≤ |X| + |X+λY| ≤ 2a^J. Hence λ_{JK} ∈ W, i.e. K ∈ KK(J).
In cases (a)-(d) the first n - c_1 digits w_i and the first k(n) - c_2 digits w'_i of Q and p agree; these cylinders are at most N_0 = 2^{c_1+c_2}.
In case (e) ("a birth at (J,K)"), ε = 1 - 2w_J(p) and ε' = 1 - 2w'_K(p), so ε = -ε' iff w_J(p) ≠ w'_K(p). With
N_{JK}(p,n) = #{Q counted in M_n(p) of type (e) with (J_Q, K_Q) = (J,K)} we get the decomposition, N_{JK} = 0 if w_J(p) = w'_K(p), and K ∈ KK(J).
Note that J_Q, K_Q and the type depend on Q only (the choice of q does not matter for (J_Q,K_Q), and type (e) is the complement of (a)-(d)).

*Expectation.* All level-n cylinders have μ-mass 2^{-n-k(n)}, so Σ_Q f(Q) = 2^{n+k(n)} E_q f(Q_n(q)) for every function f of cylinders, q ~ μ
independent of p. If Q_n(q) is counted with a birth at (J,K), then |π(q) - π(p)| ≤ a^n + diam π(Q_n(q)) ≤ (2+λ)a^n, the first differing x-digit of p, q
is J, the first differing y-digit is K, and ε = -ε'. These three digit events have probability 2^{-J-1}·2^{-K-1}·(1/2). Given them,
π(q) - π(p) = ε(a^J U - λ b^K V) = ε a^J (U - λ_{JK}V), where U = (1-a)(1 + Σ_{i≥1} ε ε_{J+i} a^i) and V = (1-b)(1 + Σ_{i≥1} (-ε) ε'_{K+i} b^i) have the
law of Section 0 (the entries are independent differences of two fair bits, multiplied by a fixed sign). Since 2^{-n} = a^{n d_a},
2^{-k(n)} = (b^{k(n)})^{d_b} > (b a^n)^{d_b} = a^{n d_b}/2 and 2^{-J-K} = a^{J d_a} b^{K d_b} = a^{Js}(λ_{JK}/λ)^{d_b},
  E_p N_{JK}(p,n) ≤ 2^{n+k(n)} 2^{-J-K-3} P(|U - λ_{JK}V| ≤ (2+λ)a^{n-J}) ≤ (1/4)(λ_{JK}/λ)^{d_b} a^{-(n-J)s} P(|U - λ_{JK}V| ≤ (2+λ)a^{n-J}).
Finally log_γ λ_{JK} = Jθ + log_γ λ - K = ξ_J + i with i = ⌊Jθ + log_γ λ⌋ - K; distinct K give distinct i, so summing over K ∈ KK(J) gives
Σ_{K ∈ KK(J)} E_p N_{JK}(p,n) ≤ φ_{n-J}(ξ_J).

*Continuity and integral.* P(U = u) ≤ Π_i max_δ P(δ_i = δ) = 0, so U has no atoms, P(|U - μV| = r) = 0 for all μ, r, and G_r(μ) := P(|U - μV| ≤ r)
is continuous in μ (dominated convergence). G_r(μ) = 0 unless μ ∈ [1-2a-r, (1+r)/(1-2b)] (as U ∈ [1-2a,1], V ∈ [1-2b,1]); for r ≤ (1-2a)/4 this
interval lies in the interior of W. So for (2+λ)a^m ≤ (1-2a)/4 the restriction γ^{x+i} ∈ W in φ_m is irrelevant, and φ_m is a continuous function on
R/Z. With μ = γ^y: ∫_0^1 φ_m = ∫_R f_m(γ^y) dy = ∫_W f_m(μ) dμ/(μ log γ), f_m(μ) = (1/4)(μ/λ)^{d_b}a^{-ms}G_{(2+λ)a^m}(μ); and
∫_R G_r(μ) dμ = E[2r/V] ≤ 2r/(1-2b). Hence ∫_0^1 φ_m ≤ C a^{-ms} a^m = C a^{m(1-s)}.

*Configuration bound.* If (U,V) satisfies |U - λ_{JK}V| ≤ (2+λ)a^m, the configuration of depth m formed by its first m and m' entries is near-coincident
at (J,K). So P(|U - λ_{JK}V| ≤ (2+λ)a^m) ≤ Σ_c P(cylinder of c) = Σ_c 2^{-(m+m')} 2^{-t(c)}, the sum over the near-coincident c of depth m (each zero
entry has probability 1/2, each non-zero entry 1/4). As 2^{-m} = a^{m d_a} and 2^{-m'} = (b^{m'})^{d_b} ≤ (b^{mθ})^{d_b} = a^{m d_b}, we have
a^{-ms} 2^{-(m+m')} ≤ 1, and (λ_{JK}/λ)^{d_b} ≤ (w_+/λ)^{d_b}. For J ≥ J_λ the terms of φ_m(ξ_J) are indexed by the integers K = ⌊Jθ + log_γ λ⌋ - i with
λ_{JK} ∈ W, and these lie in KK(J) (Section 0). This gives the last claim. ∎

## 4. Proof of Theorem P

Let n be one of the infinitely many indices with |H(n)| ≤ H and L(n) ≤ Λ. Let A_n be the event that w_J(p) = w'_K(p) for all J ∈ H(n), K ∈ KK(J).
These are equalities between independent fair bits; if G is the graph whose vertices are the digits involved and whose edges are the pairs (J,K),
then A_n says that every connected component of G is constant, so P(A_n) = 2^{-(#vertices - #components)} ≥ 2^{-#edges} ≥ 2^{-H N_1} =: η.
On A_n the terms with J ∈ H(n) vanish (Lemma 1), so M_n(p)1_{A_n} ≤ N_0 + Σ_{J ∉ H(n)} Σ_K N_{JK}(p,n), and since N_{JK} ≥ 0,
E[M_n 1_{A_n}] ≤ N_0 + Σ_{J ∉ H(n)} Σ_K E N_{JK} ≤ N_0 + L(n) ≤ N_0 + Λ.
With T = 2(N_0 + Λ)/η, Markov's inequality gives P(A_n ∩ {M_n ≤ T}) ≥ η - (N_0+Λ)/T = η/2. As this holds for infinitely many n,
P(M_n(p) ≤ T for infinitely many n) ≥ limsup_n P(M_n(p) ≤ T) ≥ η/2 > 0.
For such p, with z = π(p): ν(B(z, a^n)) ≤ Σ_{Q counted} μ(Q) = M_n(p) 2^{-n-k(n)} ≤ M_n(p) a^{ns}, so Θ(ν,z) := liminf_{r→0}(2r)^{-s}ν(B(z,r)) ≤ T.
The set Z = {z : Θ(ν,z) < ∞} has ν(Z) ≥ η/2, and by the density theorem (sheet item (8)) P^s(C_a + λC_b) ≥ ∫_Z dν/Θ(ν,·) ≥ (η/2)/T > 0. ∎

## 5. Proof of Lemma 2 (pair lemma)

h denotes the absolute logarithmic height; h(xy) ≤ h(x) + h(y), h(x^k) = |k|h(x), h(x_1 + ... + x_N) ≤ Σ h(x_i) + log N.

**Lemma 5.1** (paper cantor-sums-algebraic, Lemma 3.3, with Lemma 3.2; proof there: Matveev's lower bound for linear forms in three logarithms, and
Northcott's theorem to exclude ζR = 1). Let β, γ > 1 be real algebraic numbers with θ = log β/log γ ∉ Q, L_0 = Q(β,γ), H ≥ 0. There are
a_0, a_1 > 0 and d_0 ≥ 1 such that for all integers d ≥ 1 and e with |e - θd| ≤ H, and R = β^d γ^{-e}:
(a) if d ≥ d_0, ζ ∈ L_0, ζ > 0, r ≥ 1 and h(ζ) ≤ r ≤ a_0 d, then |ζR - 1| ≥ exp(-a_1 r log(2d));
(b) |R - 1| ≥ exp(-a_1 log(2d)).
We apply it with β = 1/a, γ = 1/b (both > 2) and H = H_0 := log(w_+/w_-)/log γ. (In that paper the standing assumption is 2 < β < γ; the proofs of
Lemmas 3.2 and 3.3 use only that θ is irrational. If 1/a > 1/b one may also apply the lemma as stated to the bases 1/b < 1/a, to R^{-1} = (1/b)^e(1/a)^{-d}
and to ζ^{-1}: then e plays the role of d, e = θd + O(1) ≍ d, h(ζ^{-1}) = h(ζ), and |ζR - 1| ≍ |ζ^{-1}R^{-1} - 1| when either is small; the constants change.)

*Proof of Lemma 2.* Let J_1 < J_2 be alive at n. Then there are K_i ∈ KK(J_i), M-sparse configurations c_i of depth m_i = n - J_i (so m_1 > m_2) and
points (U_i, V_i) in their cylinders with |U_i - λ_{J_iK_i}V_i| ≤ (2+λ)a^{m_i}. Put d = J_2 - J_1, e = K_2 - K_1 and R = β^dγ^{-e} = λ_{J_2K_2}/λ_{J_1K_1}.
Both ratios lie in W, so |d log β - e log γ| ≤ log(w_+/w_-), i.e. |e - θd| ≤ H_0. Write λ_{J_iK_i}V_i/U_i = 1 + η_i; then |η_i| ≤ C_0 a^{m_2}
with C_0 = (2+λ)/(1-2a), and with ζ = U_1V_2/(U_2V_1) we get Rζ = (1+η_2)/(1+η_1).
*Times.* The entry of U at position j has the time j log β, the entry of V at position j the time j log γ. Put T_2 = m_2 log β. All entries of the
points (U_i,V_i) with time ≤ T_2 are entries of c_i (c_2 has depth m_2 and m_2' log γ ≥ m_2θ log γ = T_2; c_1 is deeper). For t ≥ 1 let U_i^{(t)},
V_i^{(t)} be U_i, V_i with all entries of time > t replaced by 0, and ζ^{(t)} = U_1^{(t)}V_2^{(t)}/(U_2^{(t)}V_1^{(t)}) ∈ L_0. All these numbers are
≥ min(1-2a, 1-2b) > 0. Suppose that t < T ≤ T_2 and that none of the four strings has a non-zero entry with time in (t, T]. Then
|U_i - U_i^{(t)}| ≤ (1-a)Σ_{j log β > T} a^j < e^{-T}, the same for V_i, and therefore |Rζ^{(t)} - 1| ≤ C_2(a^{m_2} + e^{-T}) ≤ 2C_2 e^{-T}, provided
m_2 ≥ m_00 (a constant that makes C_0 a^{m_2} ≤ 1/2 and the relative errors small).
*Heights.* U_i^{(t)} = (1-a)(1 + Σ_{j∈S} δ_j a^j) with |S| ≤ M and j ≤ t/log β for j ∈ S, so h(U_i^{(t)}) ≤ h(1-a) + M t h(a)/log β + log(M+1); in the
same way for V_i^{(t)}. Hence h(ζ^{(t)}) ≤ C_3 M t for t ≥ 1, C_3 depending on a, b only.
*Matveev.* If d ≥ d_0 and C_3Mt ≤ a_0 d, Lemma 5.1(a) with r = C_3Mt gives |ζ^{(t)}R - 1| ≥ exp(-a_1C_3Mt log(2d)); with the bound above,
T ≤ a_1C_3Mt log(2d) + log(2C_2). Choose C_4 with C_4Mt log(2d) > a_1C_3Mt log(2d) + log(2C_2) for all t ≥ 1, d ≥ 2, M ≥ 1. Conclusion:
(*) if t ≥ 1, C_3Mt ≤ a_0 d and C_4Mt log(2d) ≤ T_2, then one of the four strings has a non-zero entry with time in (t, C_4Mt log(2d)].
*Counting.* Let t_k = (C_4M log(2d))^k, k ≥ 0. The intervals (t_k, t_{k+1}] are disjoint, and for every k with t_{k+1} ≤ min(T_2, a_0C_4 d log(2d)/C_3)
the hypotheses of (*) hold for t = t_k. The four strings have at most 4M non-zero entries. Hence t_{4M+1} > min(T_2, a_0C_4 d log(2d)/C_3), that is
either (C_4M log(2d))^{4M+1} > (a_0C_4/C_3) d log(2d), which bounds d by a constant E'_M, or m_2 log β < (C_4M log(2d))^{4M+1}.
With E_M = max(d_0, E'_M) and C_M ≥ max(2C_4M, m_00/log 2) (so that the case m_2 < m_00 is covered and (C_4M log 2d)^{4M+1}/log β ≤ (C_M log 2d)^{4M+1})
we obtain: d ≤ E_M or n - J_2 = m_2 < (C_M log(2d))^{4M+1}. ∎
Note that λ enters only through the constant 2 + λ in the definition of near-coincidence (in C_0, C_2, m_00), so E_M, C_M are uniform for
λ ∈ (0, Λ_0]; W, hence H_0, does not depend on λ, and no arithmetic property of λ is used.

## 6. Proof of Lemma 3 (births of moderate depth)

(i) *Targets.* If D(J) ≥ L, then (J,K) is an M-birth of depth L for some K ∈ KK(J): there are an M-sparse configuration c of depth L and (U,V) in its
cylinder with |U - λ_{JK}V| ≤ (2+λ)a^L. As |U - U_c| ≤ a^{L+1} and |V - V_c| ≤ b^{L'+1} ≤ a^L (L' = ⌈Lθ⌉), |U_c - λ_{JK}V_c| ≤ (3+λ+w_+)a^L, and
since V_c ∈ [1-2b, 1], U_c ∈ [1-2a, 1], λ_{JK} ∈ W and x_c := U_c/V_c ∈ [1-2a, 1/(1-2b)] lie in a fixed compact subset of (0,∞),
|λ_{JK} - x_c| ≤ (3+λ+w_+)a^L/(1-2b) and |log_γ λ_{JK} - log_γ x_c| ≤ C_6 a^L. As log_γ λ_{JK} = Jθ + log_γλ - K, ξ_J lies in the arc I_c of R/Z of length 2C_6a^L centred at log_γ x_c.
(ii) *Number of targets.* There are at most (Σ_{t≤M} C(L,t)2^t)(Σ_{t≤M} C(L',t)2^t) ≤ C''_M L^{2M} M-sparse configurations of depth L.
(iii) *Discrepancy.* Let D_N = sup_{x∈R} sup_I |#{0 ≤ J < N : frac(Jθ + x) ∈ I} - N|I||/N, I over the arcs of R/Z. If q ≥ 1 and p is the integer
nearest to qθ, Lemma 5.1(b) (with d = q, e = p, H = 1/2) gives |q log β - p log γ| ≥ c(2q)^{-a_1}, so ||qθ|| ≥ c' q^{-a_1}. By the Erdős–Turán
inequality, for every integer H ≥ 1, D_N ≤ C(1/H + Σ_{h=1}^H h^{-1}|N^{-1}Σ_{J<N} e(hJθ)|) ≤ C(1/H + Σ_{h≤H} h^{-1}(2N||hθ||)^{-1}) ≤ C(1/H + H^{a_1}/(c'N));
with H = ⌈N^{1/(1+a_1)}⌉, D_N ≤ C''N^{-η}, η = 1/(1+a_1). The bound does not depend on x, hence not on λ.
(iv) By (i)-(iii), #{J < N : D(J) ≥ L} ≤ Σ_c #{J < N : ξ_J ∈ I_c} ≤ C''_M L^{2M}(2C_6Na^L + C''N^{1-η}). C_6 is uniform for λ ∈ (0, Λ_0]. ∎

## 7. Proof of Theorem H

Fix M, ε and λ; let E = E_M, Φ = Φ_M (Lemma 2) and C'_M, η (Lemma 3), with Λ_0 = λ. Choose μ_* ≥ 1 with 2Σ_{L ≥ μ_*} C'_M L^{2M} a^L ≤ ε/4. For N ≥ 1 put
L_N = Φ(2N) + 1 = (C_M log(4N))^{4M+1} + 1, and choose N_* such that C'_M L_N^{2M+1}(2N)^{1-η} ≤ εN/4 for all N ≥ N_* (possible since L_N is
polylogarithmic in N).
Let N ≥ N_* and n ∈ (N, 2N]. H_M(n) is contained in the union of the J_λ indices J < J_λ, the μ_* indices n-c_1-μ_* ≤ J < n-c_1 and A(n) = {J < n-c_1-μ_* : J alive at n}; every J ∈ A(n) has
depth n - J > μ_*. Write A(n) = A_1(n) ∪ A_2(n), where A_1(n) = {J ∈ A(n) : n - J < L_N}.
*A_2(n) is small at every n.* If J < J' are in A_2(n), then by Lemma 2 either J' - J ≤ E, or n - J' < Φ(J' - J) ≤ Φ(2N) < L_N; the latter contradicts
J' ∈ A_2(n). So all elements of A_2(n) lie within distance E of each other, and |A_2(n)| ≤ E + 1.
*A_1(n) is empty for most n.* Each J contributes to A_1(n) only for the n with μ_* < n - J < L_N and n - J ≤ D(J), and for each value L = n - J at most once.
Hence, by Lemma 3,
Σ_{N<n≤2N} |A_1(n)| ≤ Σ_{L=μ_*}^{L_N} #{J < 2N : D(J) ≥ L} ≤ Σ_{L≥μ_*} C'_M L^{2M}·2Na^L + L_N·C'_M L_N^{2M}(2N)^{1-η} ≤ εN/4 + εN/4.
So A_1(n) = ∅ for all n ∈ (N,2N] except at most εN/2 of them, and for these n, |H_M(n)| ≤ J_λ + μ_* + E + 1.
For N < N_* we use |H_M(n)| ≤ n ≤ 2N_*. Hence H = max(J_λ + μ_* + E + 1, 2N_*) works for every N ≥ 1. ∎

**Remark 7.1.** No property of λ is used: Lemma 2 compares two births, and λ cancels in their ratio; Lemma 3 uses the discrepancy of the rotation,
which is uniform in the starting point. The constants depend on λ only through c_1, J_λ and the constant 2 + λ.

**Remark 7.2 (why Lemma 2 alone is not enough).** At a fixed n, Lemma 2 orders the alive births: if J < J' are alive and J' - J > E, then
n - J' < Φ(J' - J) ≤ Φ(n - J). So the depths of the successive clusters (diameter ≤ E) alive at n decrease at least like D_{i+1} < Φ(D_i), and their
number is O(log* n) at every n. But Lemma 2 does not bound this number for most n. [heuristic] Consider a nested pattern of births: one immortal
birth at J = 0; inside the life of each birth J_k, consecutive births J' = J_k + g, each living about Φ(g)/2 steps and dying before the next one
starts. Births that are alive together are then ancestor and descendant, the younger depth is < Φ(gap), and the conclusion of Lemma 2 holds for every
pair; but at most n the chain of alive ancestors has about log* n members (iterate Φ from n down to μ_*). Lemma 3 excludes such patterns: the
density of the births with D(J) ≥ L is at most C L^{2M}(a^L + N^{-η}), much smaller than the density about 1/L of the births of each level of the
pattern. (The first version of this remark, written at about 21:45 PT, said "about log n alive births" for a pattern with one birth at each dyadic
depth; that pattern is in fact excluded by Lemma 2.)

## 8. Proofs of Corollaries C and D

*Corollary C.* Let H be the constant of Theorem H for M and ε = 1/4, and suppose that (1/N)Σ_{N<n≤2N} L_M(n) ≤ Λ' for infinitely many N. For each
such N, L_M(n) ≤ 4Λ' for all n ∈ (N,2N] except at most N/4 (Markov), and |H_M(n)| ≤ H except at most N/4 (Theorem H). So at least N/2 indices
n ∈ (N,2N] satisfy both; letting N → ∞ along the sequence we get infinitely many such n, and Theorem P with H(n) = H_M(n) gives P^s > 0. ∎

**Lemma 4 (uniform Frostman exponent of tilted three-digit projections).** Let 0 < a, b < 1/3, log b/log a ∉ Q, κ ∈ (0,1], and suppose
D_κ := s·log_2(1+2^κ) ≤ 1. Let P_κ be the law of independent entries δ_i, δ'_i ∈ {-1,0,1} with P(0) = 1/(1+2^κ), P(±1) = 2^{κ-1}/(1+2^κ), let
U_κ = (1-a)(1 + Σ_{i≥1} δ_i a^i), V_κ = (1-b)(1 + Σ_{i≥1} δ'_i b^i) and let η^κ_μ be the law of U_κ - μV_κ. For every compact W' ⊂ (0,∞) and ε > 0
there is C such that η^κ_μ(B(x,r)) ≤ C r^{D_κ-ε} for all μ ∈ W', x ∈ R and 0 < r ≤ 1. (For κ = 1 the entries are uniform and D_1 = s log_2 3.)
*Proof.* Let λ_1 > λ_2 be the numbers a, b in decreasing order (the statement is symmetric under exchanging the roles of a and b, after dividing by
μ), Δ the law of one entry, and η_j = ∗_{n≥0} S_{λ_j^n}Δ (Shmerkin's (7.1); S_t is x ↦ tx). The law of U_κ - μV_κ is an affine image, with a factor
bounded above and below for μ ∈ W', of η_1 ∗ S_tη_2 with t in a compact subset T' of (0,∞) (η_2 is symmetric, so the sign of t does not matter).
Shmerkin [Sh, Lemma 7.1] gives a model (X,T,Δ,λ_1) over the rotation by log λ_1/log λ_2 whose measures are μ_x = η_1 ∗ S_{t(x)}η_2, where t(x) runs
over F = [λ_2/λ_1, 1/λ_1) as x runs over X. In the proof of [Sh, Theorem 7.2] the hypotheses of [Sh, Theorem 1.11] are verified for this model;
the separation hypothesis of Theorem 7.2 holds because λ_j < 1/3: a non-zero polynomial P(x) = Σ_{i≤n} c_i x^i with c_i ∈ {-2,...,2} (the class
P_{Δ,n} of [Sh, Definition 6.1]) and lowest non-zero coefficient c_{i_0} satisfies |P(λ_j)| ≥ λ_j^{i_0}(1 - 2λ_j/(1-λ_j)) ≥ (1-3λ_j)λ_j^n/(1-λ_j)
≥ λ_1^{Rn} for a suitable R and all large n. The conclusion of Theorem 1.11 holds *uniformly in x*: for every q ∈ (1,∞),
-log Σ_{I∈D_m} μ_x(I)^q /((q-1)m log 2) → min(D(η_1,q) + D(η_2,q), 1) uniformly in x (D_m the dyadic intervals of length 2^{-m}). Since the η_j
satisfy the open set condition (λ_j < 1/3), D(η_j,q) = log(Σ_i p_i^q)/((q-1) log λ_j), where p_0 = 1/(1+2^κ) ≥ p_{±1} (κ ≤ 1); as
Σ_i p_i^q ≤ p_0^{q-1}, D(η_j,q) ≥ log(1+2^κ)/log(1/λ_j), and D(η_1,q) + D(η_2,q) ≥ log(1+2^κ)(1/log(1/a) + 1/log(1/b)) = s log_2(1+2^κ) = D_κ.
So the limit is ≥ D_κ (as D_κ ≤ 1), and for every q and ε' > 0 there is m_0 with μ_x(I) ≤ (Σ_{I'∈D_m}μ_x(I')^q)^{1/q} ≤ 2^{-m(1-1/q)(D_κ-ε')} for
all m ≥ m_0, I ∈ D_m and x ∈ X; covering a ball by two dyadic intervals as in [Sh, Lemma 1.7] gives μ_x(B(y,r)) ≤ C r^{(1-1/q)(D_κ-ε')} for all y,
r ≤ 1, x ∈ X. Take q, ε' with (1-1/q)(D_κ-ε') ≥ D_κ - ε. Transfer from F to T': if t ≥ 1/λ_1, then η_2 = ν'_j ∗ S_{λ_2^j}η_2 with
ν'_j = ∗_{l<j} S_{λ_2^l}Δ, so η_1 ∗ S_tη_2 = S_tν'_j ∗ (η_1 ∗ S_{tλ_2^j}η_2) is an average of translates of η_1 ∗ S_{t'}η_2, t' = tλ_2^j ∈ F for a
suitable j ≥ 1; if t < λ_2/λ_1, then η_1 ∗ S_tη_2 = ν_i ∗ S_{λ_1^i}(η_1 ∗ S_{tλ_1^{-i}}η_2), ν_i = ∗_{l<i}S_{λ_1^l}Δ, with tλ_1^{-i} ∈ F for a suitable i
(as λ_2/λ_1^2 < 1/λ_1). Averages of translates keep the bound, a fixed scaling S_{λ_1^i} changes the constant by λ_1^{-i(D_κ-ε)}, and i, j are
bounded on T'. ∎
**Remark 8.1.** The proof uses λ_j < 1/3 only through the separation hypothesis of [Sh, Theorem 7.2] and the formula for D(η_j,q). Under
exponential separation of the three-digit systems (for instance for algebraic a, b ∈ [1/3,1/2) that are not roots of a non-zero polynomial with
coefficients in {-2,...,2}, by Liouville's inequality), [Sh, Theorem 6.2] gives D(η_j,q) ≥ min(log(1+2^κ)/log(1/λ_j), 1), and Lemmas 4, 5,
Corollary D and Theorems E, F hold with the same proofs. We state them only for a, b < 1/3.
[Sh] P. Shmerkin, On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions, Ann. of Math. 189 (2019),
319–391 (statements checked in arXiv:1609.07802).

**Lemma 5 (dense configurations; every pair with a, b < 1/3).** Let 0 < a, b < 1/3, s < 1 and θ ∉ Q, let Λ ⊂ (0,∞) be compact and ρ > 0.
There are C_9, c_9 > 0 such that for all λ ∈ Λ, J ≥ 0, m ≥ 1:
Den(J,m) := Σ_{K∈KK(J)} Σ_c 2^{-t(c)} ≤ C_9 e^{-c_9 m}, the inner sum over the configurations c of depth m near-coincident at (J,K) with t(c) ≥ ρ(m+m').
*Proof.* Let κ = min(1, log_2(2^{1/s} - 1)); then κ ∈ (0,1] (as s < 1) and D_κ = s log_2(1+2^κ) ≤ 1, with equality unless κ = 1. Fix μ = λ_{JK} ∈ W.
If c is near-coincident at μ, then |U_c - μV_c| ≤ (2+λ)a^m + a^{m+1} + w_+b^{m'+1} ≤ C_7a^m, and every point (U,V) of the cylinder of c satisfies
|U - μV| ≤ C_8a^m. Under P_κ the cylinder of c has probability (1+2^κ)^{-(m+m')} 2^{-(1-κ)t(c)}. Hence, by Lemma 4,
Σ_{c near-coincident at μ} 2^{-(1-κ)t(c)} ≤ (1+2^κ)^{m+m'} η^κ_μ([-C_8a^m, C_8a^m]) ≤ (1+2^κ)^{m+m'} C (2C_8a^m)^{D_κ-ε}.
Now (1+2^κ)^m = a^{-m log(1+2^κ)/log(1/a)} and (1+2^κ)^{m'} ≤ (1+2^κ)^{1+mθ} = (1+2^κ) a^{-m log(1+2^κ)/log(1/b)}, so (1+2^κ)^{m+m'} ≤ 3a^{-mD_κ},
and the sum is ≤ C'_ε a^{-εm}. If t(c) ≥ ρ(m+m'), then 2^{-t(c)} ≤ 2^{-κρ(m+m')} 2^{-(1-κ)t(c)} ≤ 2^{-κρ(1+θ)m} 2^{-(1-κ)t(c)}. With
ε log(1/a) = κρ(1+θ)(log 2)/2 we get Den(J,m) ≤ N_1 C'_ε e^{-mκρ(1+θ)(log 2)/2}. ∎

*Corollary D.* Let J ∉ H_M(n), J < n - c_1, m = n - J. Then J ≥ J_λ and J is not alive at n: no M-sparse configuration of depth m is near-coincident at any
(J,K), K ∈ KK(J). By the last claim of Lemma 1, φ_m(ξ_J) ≤ C_λ(Med(J,m) + Den(J,m)), since every near-coincident configuration has max(t_U,t_V) > M
and is counted in Med (if t(c) < ρ(m+m')) or in Den. By Lemma 5 (with Λ = {λ}), L_M(n) ≤ C_λ Σ_{J<n} Med(J, n-J) + C_λ Σ_{m≥1} C_9e^{-c_9m}.
Every pair (J,m) occurs for at most one n = J + m, so (1/N)Σ_{N<n≤2N} L_M(n) ≤ C' + (C_λ/N) Σ_{J<2N} Σ_{m≥1} Med(J,m). The hypothesis and
Corollary C give P^s(C_a + λC_b) > 0. ∎

**Proof of Proposition G.** For m ≥ m_1, φ_m is continuous on R/Z, and its total variation is at most C a^{-ms}: φ_m(x) = Σ_i f_m(γ^{x+i}) with
f_m(μ) = (1/4)(μ/λ)^{d_b} a^{-ms} G_r(μ), r = (2+λ)a^m, supported in the interior of W, and G_r(μ) = P((U-r)/V ≤ μ) - P((U+r)/V < μ) is a difference of
two distribution functions, so its variation is ≤ 2. Let D_N be the discrepancy of Section 6 (iii); D_N ≤ C''N^{-η}. Koksma's inequality and
Lemma 1 give, for m ≥ m_1, Σ_{J<2N} φ_m(ξ_J) ≤ 2N ∫_0^1 φ_m + 2N·C a^{-ms} D_{2N} ≤ C N a^{m(1-s)} + C a^{-ms} N^{1-η}; for m < m_1 use φ_m ≤ C.
Each pair (J, m) occurs for at most one n = J + m. Summing over m ≤ m_N := c_G log N, where a^{-m_N s} = N^{η/2}, we get
Σ_{N<n≤2N} Σ_{n-J ≤ m_N} φ_{n-J}(ξ_J) ≤ CN + C m_N N^{1-η/2} ≤ C'N. ∎
**Proof of Corollary G.** Split the sum L_M(n) (case (i)) or L(n) with H(n) = {J < J_λ} (case (ii)) into the indices J with n - J ≤ c_G log N and the others.
The first part has bounded window averages by Proposition G. In the second part (J ≥ J_λ), φ_m(ξ_J) ≤ C_λ(Med + Den)(J,m) in case (i) (as in the proof of
Corollary D) and ≤ C_λ(Non + Den)(J,m) in case (ii); by Lemma 5 the terms Den contribute ≤ C_λ Σ_{m > c_G log N} C_9e^{-c_9m} ≤ C per n. So the
window averages are bounded along a sequence of N, and Corollary C (case (i)) or Theorem P with H(n) = {J < J_λ} and Markov's inequality (case (ii)) give
P^s(C_a + λC_b) > 0. ∎
**Remark 8.2.** So, for algebraic a, b < 1/3 and every λ (in particular λ = 1), only near-coincidences of depth m > c_G log n with more than M and
fewer than ρ(m+m') non-zero digit differences are not controlled: shallower ones are handled by the discrepancy of the rotation (Proposition G),
sparser ones by Theorem H, denser ones by Lemma 5.

## 9. Proof of Theorem E

Let 0 < a, b < 1/3, s < 1 and θ ∉ Q, and let Z = {λ > 0 : P^s(C_a + λC_b) = 0}. Z is a Borel set (Remark 9.1). Suppose that dim_H Z > σ > 0. Then
H^σ(Z ∩ Λ) > 0 for a compact interval Λ = [λ_1, λ_2] ⊂ (0,∞), and by Frostman's lemma for Borel sets (Mattila, Geometry of sets and measures in
Euclidean spaces, Theorem 8.8) there is a Borel probability measure ρ with ρ(Z ∩ Λ) = 1 and ρ(B(x,r)) ≤ C_ρ r^σ for all x, r. We show that
P^s(C_a + λC_b) > 0 for ρ-almost every λ, a contradiction.
Choose c_1, c_2 as in Section 3 with a^{c_1} ≤ (1-2a)/(2+2λ_2) and b^{c_2-1} ≤ λ_1(1-2b)a^{c_1}/4; then Lemma 1 holds for all λ ∈ Λ with the same
c_1, N_0. Let ρ' ∈ (0, 1/2] be so small that (1+θ)H(ρ') ≤ (σ/2) log(1/a), H(x) = -x log x - (1-x) log(1-x). For λ ∈ Λ, J and m let
S_λ(J,m) = Σ_{K∈KK_λ(J)} Σ_c 2^{-t(c)} (c of depth m near-coincident at (J,K) for this λ) = Den_λ(J,m) + Non_λ(J,m), where Non collects the c
with t(c) < ρ'(m+m'). By Lemma 5 (with ρ', uniformly in λ ∈ Λ), Den_λ(J,m) ≤ C_9 e^{-c_9m}.
*The non-dense part on average.* For fixed J, the K with K ∈ KK_λ(J) for some λ ∈ Λ are at most N_2 = N_1 + 1 + ⌈log(λ_2/λ_1)/log γ⌉. For fixed J, K
and c, the λ ∈ Λ for which K ∈ KK_λ(J) and c is near-coincident at (J,K) satisfy |λ b^Ka^{-J} - x_c| ≤ C_11a^m (Section 6 (i), C_11 uniform on Λ)
and a^Jb^{-K} ≤ λ_2/w_-, so they form a set of ρ-measure ≤ C_ρ(2C_11λ_2a^m/w_-)^σ = C_12a^{σm}. There are C(m+m',t)2^t configurations with
t(c) = t, so
E_ρ[Non_λ(J,m)] ≤ N_2C_12 a^{σm} Σ_{t<ρ'(m+m')} C(m+m',t) ≤ N_2C_12 a^{σm} e^{(m+m')H(ρ')} ≤ C_13 a^{σm/2}.
*Conclusion.* Let J_Λ = J_{λ_1} (≥ J_λ for λ ∈ Λ) and F_λ(n) = Σ_{J_Λ≤J<n-c_1} φ^λ_{n-J}(ξ^λ_J) (Borel in λ). By the last claim of Lemma 1,
F_λ(n) ≤ C_Λ Σ_{J<n} (Den_λ + Non_λ)(J, n-J), so E_ρ[F_λ(n)] ≤ C_Λ Σ_{m≥1}(C_9e^{-c_9m} + C_13a^{σm/2}) =: C_14 for every n. By Fatou's lemma
E_ρ[liminf_n F_λ(n)] ≤ C_14, so liminf_n F_λ(n) < ∞ for ρ-a.e. λ, and for these λ Theorem P with H(n) = {J < J_Λ} gives P^s(C_a + λC_b) > 0. ∎

**Remark 9.1 (Z is Borel).** P^s(C_a + λC_b) = P^s_0(C_a + λC_b) by [FHW], since the premeasure is finite (ν^λ(B(z,r)) ≥ c r^s for z ∈ C_a + λC_b,
r ≤ 1). For fixed δ the supremum P^s_δ of Σ(2r_j)^s over the δ-packings with centres in C_a + λC_b is lower semicontinuous in λ (move the centres of a
finite packing by O(|λ - λ'|) and shrink the radii slightly), and P^s_0 = inf_k P^s_{1/k}. So λ ↦ P^s(C_a + λC_b) is Borel. (This is the argument of
sheet item (9).)
**Remark 9.2.** Without Lemma 5 the same averaging over all configurations gives only E_ρ φ_m ≤ C a^{(σ-s)m}, i.e. the exceptional set has dimension
≤ s, which is [PSS, Prop. 1.3] in this case. Lemma 5 removes the dense configurations, and the remaining ones carry entropy H(ρ') → 0.

## 9A. Proof of Theorem F

*Set-up.* For b ∈ I, θ(b) = log(1/a)/log(1/b) increases with b; θ_1 = θ(b_1), θ_2 = θ(b_2). All b ∈ I are < 1/3, and a < 1/3. Fix m_0 ≥ 4/(1-2b_2)
and use the subset C_a + b^{m_0}C_b ⊂ C_a + C_b, i.e. λ = b^{m_0}; it suffices to show P^{s(b)}(C_a + b^{m_0}C_b) > 0 for ρ-a.e. b. Lemma 1 and
Theorem P hold for every b (no irrationality is needed there) with constants c_1, c_2, N_0, N_1 that can be taken uniform for b ∈ I, and with
W_I = [(1-2a)/2, 2/(1-2b_2)] ⊃ W_b. In this section configurations of depth m have the V-length m'' = ⌈mθ_2⌉ ≥ ⌈mθ(b)⌉ (finer cylinders); the last
claim of Lemma 1 remains true, since a^{-ms(b)}2^{-(m+m'')} ≤ a^{-ms(b)}2^{-(m+m'(b))} ≤ 1 and b^{m''} ≤ a^m. Let ρ' ∈ (0,1/2] satisfy
(1+θ_2)H(ρ') ≤ (β/2) log(1/a). Let κ = min(1, log_2(2^{1/s_I} - 1)) with s_I = d_a + d_{b_2} < 1; then κ ∈ (0,1] and
D_κ(b) := s(b) log_2(1+2^κ) ≤ 1 for all b ∈ I. Let ε > 0 with 4ε log(1/a) ≤ κρ'(1+θ_1) log 2. We may assume (cutting I into finitely many pieces,
which keeps the hypothesis on ρ for the original measure, the only form in which it is used) that δ_I := log 3 (1/log(1/b_2) - 1/log(1/b_1)) ≤ ε.
*Dense part.* For b ∈ I with θ(b) ∉ Q let C(b) be the best constant in Lemma 4 for (a,b), this κ, W' = W_I and this ε, with open balls; it is
finite, and b ↦ C(b) is lower semicontinuous (each η^{κ,(b)}_μ(B°(x,r)) r^{-(D_κ(b)-ε)} is, by weak continuity of b ↦ η^{κ,(b)}_μ), hence Borel. As in
Lemma 5, with (1+2^κ)^{m+m''} ≤ 3a^{-m log(1+2^κ)(1/log(1/a) + 1/log(1/b_2))} ≤ 3a^{-mD_κ(b) - mδ_I}, we get Σ_c 2^{-(1-κ)t(c)} ≤ C'C(b)a^{-m(δ_I + ε)}
≤ C'C(b)a^{-2εm} (sum over the configurations of depth m near-coincident at μ ∈ W_I), and the dense part (t(c) ≥ ρ'(m+m'')) satisfies
Den_b(J,m) ≤ N_1C'C(b) a^{-2εm}2^{-κρ'(1+θ_1)m} ≤ N_1C'C(b)e^{-cm} with c = κρ'(1+θ_1)(log 2)/2 > 0 (by the choice of ε). On
B_k = {b ∈ I : θ(b) ∉ Q, C(b) ≤ k} this is uniform.
*Transversality and windows.* Fix J, K and a configuration c of depth m with entries (δ_i), (δ'_j). Let V_c(b) = (1-b)(1 + Σ_{j≤m''} δ'_j b^j) and
f(b) = U_c - b^{m_0+K}a^{-J}V_c(b). If c is near-coincident at (J,K) for b and K ∈ KK_b(J), then |f(b)| ≤ (2+λ)a^m + a^{m+1} + w_+b^{m''+1} ≤ C_5a^m.
As in [packing-cantor-sums, Lemma 5.2], f'(b) = -a^{-J}b^{m_0+K-1}[(m_0+K)V_c(b) + b V_c'(b)] with |V_c| ≥ 1-2b_2 =: c_I and b|V_c'| ≤ 2, so the bracket
is positive (V_c > 0) and ≥ (m_0+K)c_I - 2 ≥ (m_0+K)c_I/2: f is strictly monotone on I. Let T_{JK} = {b ∈ I : b^{m_0+K}a^{-J} ∈ W_I}, an interval; on it
|f'(b)| ≥ w_-(m_0+K)c_I/(2b_2). Hence S_{JKc} := {b ∈ T_{JK} : |f(b)| ≤ C_5a^m} is an interval of length ≤ C_6a^m/(m_0+K). The full window
T^full_{JK} = {b > 0 : b^{m_0+K}a^{-J} ∈ W_I} has, in the variable log(1/b), length log(w_+/w_-)/(m_0+K), so its length L_{JK} in b lies between
c_7/(m_0+K) and C_7/(m_0+K). Let T*_{JK} be the interval with the same centre and length 3L_{JK}. If S_{JKc} meets supp ρ in a point x, then
B(x, L_{JK}) ⊂ T*_{JK}, so ρ(S_{JKc}) ≤ C_ρ(C_6a^m/(m_0+K))^β ≤ (C_ρ/c_ρ)(C_6a^m/c_7)^β ρ(B(x,L_{JK})) ≤ C_8 a^{βm}ρ(T*_{JK}). For fixed J, a point
b ∈ I lies in T^full_{JK} only if m_0+K is in an interval of length log(w_+/w_-)/log(1/b_2), so the intervals T*_{JK}, K ≥ 0, cover every point at
most N_3 times, and Σ_K ρ(T*_{JK}) ≤ N_3ρ(I).
*Non-dense part on average.* With E_ρ over b ∈ B_k (restriction of ρ), as in Section 9:
E_ρ[Non_b(J,m)] ≤ Σ_K Σ_{c: t(c)<ρ'(m+m'')} 2^{-t(c)} ρ(S_{JKc}) ≤ C_8a^{βm} N_3ρ(I) Σ_{t<ρ'(m+m'')} C(m+m'',t) ≤ C_9 a^{βm}e^{H(ρ')(1+θ_2)m} ≤ C_9a^{βm/2}.
*Conclusion.* Let J_I = min{J : b_1^{m_0-1}a^{-J} > 2/(1-2b_2)}; for b ∈ I and J ≥ J_I every integer K with b^{m_0+K}a^{-J} ∈ W_I is ≥ 0.
For b ∈ B_k let F_b(n) = Σ_{J_I≤J<n-c_1} φ_{n-J}(ξ_J), for (a, b, λ = b^{m_0}); it is Borel in b and F_b(n) ≤ C Σ_{J<n}(Den_b + Non_b)(J, n-J).
So ∫_{B_k} F_b(n) dρ(b) ≤ C_k for all n, Fatou's lemma gives liminf_n F_b(n) < ∞ for ρ-a.e. b ∈ B_k, and Theorem P (H(n) = {J < J_I}) gives
P^{s(b)}(C_a + b^{m_0}C_b) > 0 for these b. Finally ∪_k B_k contains all b ∈ I with θ(b) ∉ Q; the other b are countably many, and ρ has no atoms. ∎
*The example.* E_2 is the limit set of a conformal iterated function system with the open set condition, so H^{δ_2} restricted to E_2 is
Ahlfors δ_2-regular on E_2 [MU]; α ↦ 8^{-1/α} is bi-Lipschitz on [0.36, 0.74], and for α ∈ E_2, b = 8^{-1/α} ≤ 0.059 < 1/3 and s = (1+α)/3 ≤ 0.578 < 1. Apply Theorem F.

## 10. The printed question

*What is asked.* Is P^s(C_a + C_b) > 0 whenever s = d_a + d_b ≤ 1 and log b/log a ∉ Q? For s = 1 the answer is no for every pair (sheet item (2),
from Eroğlu's theorem). For s < 1 the answer is yes for almost every pair, for comeager many b, and for H^{δ_K}-almost every badly approximable ratio
(sheet items (1), (7), (10)); no explicitly given pair is known, and no pair with zero packing measure is known.

*What this text adds.* (1) For algebraic a, b and every λ > 0 (in particular λ = 1), positivity holds unless the light part L_M(n) of the
correlation sum has unbounded window averages for every M (Corollary C); for a, b < 1/3 only the medium configurations
(more than M, but fewer than ρ(m+m'), non-zero digit differences) remain (Corollary D). Example: (a,b) = (1/4, 1/5), s = 0.9306….
(2) For every pair with a, b < 1/3, s < 1 and irrational ratio, the dilations with zero packing measure form a set of Hausdorff dimension 0
(Theorem E). (3) For λ = 1 and every Ahlfors-regular parameter measure of positive dimension on b (a, b < 1/3), almost every b gives
positive packing measure (Theorem F). For the pair (1/8, 8^{-(1+√5)/2}) of the sheet (s = 0.5393…, b transcendental by Gelfond–Schneider) Theorems H, C, D
do not apply; Theorem E applies, but a single λ such as λ = 1 is not covered by a statement on dimension; Corollary G(ii) applies (θ = 2/(1+√5) is
badly approximable, τ = 1, c_G = 1/(4 s log 8) = 0.22…): positivity holds unless the near-coincidences of depth > 0.22 log n with fewer than ρ·depth
non-zero digit differences have unbounded window averages.
So the printed question has no complete answer.

*Why the theorem for algebraic pairs with d_a + d_b > 1 does not transfer.* Its conclusion (a density in L^t for some t > 2; Fourier transform in
L^{p_*} with p_* < 2) is a statement with room: the proof gains an exponential factor (the tilt) beyond the critical exponent. The analogue for
s < 1 with room is the identity dim_q ν = s for all q > 1, known for every irrational pair (Shmerkin), which gives P^{s-ε} = ∞ and nothing at the
exponent s itself. The packing question asks for liminf_r r^{-s}ν(B(z,r)) < ∞ at typical points, a bound without any loss. What can be transferred are
the arithmetic tools: Lemma 3.3 of that paper (Matveev + Northcott) gives Lemma 2 and the finite type of θ used in Lemma 3.

*The missing piece (for algebraic a, b < 1/3, λ = 1).* A bound liminf_N N^{-1} Σ_{J<2N} Σ_{m > c_G log N} Med(J,m) < ∞ (Corollary G), i.e. control of
deep (depth m > c_G log n) near-coincidences
|U_c - λ_{JK}V_c| ≲ a^m along the single orbit ξ_J for configurations c with t(c) between M and ρ(m+m'). [heuristic] The counting in the proof
of Lemma 2 works only while 4t+1 < log m/log(C t log d), i.e. for t(c) ≲ log m/log log m; Lemma 5 handles t(c) ≥ ρ(m+m'); between these, neither the
Subspace Theorem (the number of terms grows with m) nor a count (the precision a^m is far below the discrepancy of the orbit) applies. A related
discrete problem is open as well (Glasscock–Moreira–Richter, Question 5.2: finitely many integers with restricted digits in two independent bases
when the dimensions add up to less than 1).

## References
[FHW] D.-J. Feng, S. Hua, Z.-Y. Wen, Some relations between packing premeasure and packing measure, Bull. London Math. Soc. 31 (1999), 665–670.
[MU] R. D. Mauldin, M. Urbański, Dimensions and measures in infinite iterated function systems, Proc. London Math. Soc. (3) 73 (1996), 105–154.
[PSS] Y. Peres, K. Simon, B. Solomyak, Self-similar sets of zero Hausdorff measure and positive packing measure, Israel J. Math. 117 (2000), 353–379.
[Sh] P. Shmerkin, On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions, Ann. of Math. 189 (2019),
319–391; arXiv:1609.07802.
Project texts: sheet N191 (items (1)-(10)); paper packing-cantor-sums (version 1.2); paper cantor-sums-algebraic (Lemmas 3.2, 3.3);
targets/packing-cantor-sums-4 (first text of this problem).
