Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — factor-of-IID colourings of regular trees

Protocol. From the repository only the statements file `blind_statements_A.md` was read. The proofs below were complete before any paper was opened;
after that the two papers listed in the statements file were consulted (Section 9). First version 21 December 2026, 22:10 PT; this version 21 December 2026, 22:39 PT.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, upper bound: exact Aut(T_4)-FIID proper 3-colouring of T_4 | **VALID**, complete proof | Theorem A (Section 2) and Section 3 |
| Theorem 1, lower bound: no Γ-FIID proper 2-colouring | **VALID** | Theorem 2 with k = 2: 2·(1/2)² = 1/2 < 1 |
| Theorem 1, free part of the Bernoulli shift of F₂ | **VALID** | Section 6 |
| Theorem 2, k(1−1/k)^{d/2} ≥ 1 | **VALID**, complete proof | Section 5 |
| Theorem 2, consequences for d ≥ 6, d ≥ 10, d ≥ 15 | **VALID**, integer arithmetic | Section 5.4 |
| Theorem 3, χ_IID(T_6) = 4 | **VALID**, complete proof | Theorem A, Section 3, Theorem 2 |
| Theorem 3, χ_IID(T_5) ≤ 4 | **VALID**, two proofs | Section 3; Section 4 |

No correction of the statements is needed. None of the black boxes of the statements file is needed (black box 1 is used only for a second proof of a special case, Section 5.5).
The only numerical facts are identities and inequalities for three polynomials with rational coefficients; they are proved by hand in Section 3 and
re-checked in exact arithmetic (`code_blind_A/verify_exact.py`).

**Route.** Give every vertex v a uniform time U_v. At time U_v, if v is still uncoloured, v takes a uniformly random colour that its coloured neighbours do not use. Then every uncoloured
vertex that has only one free colour left is coloured at once, and this is repeated until no such vertex is left. On a tree this never creates a conflict. Seen from a neighbour that
has not been coloured yet, the probability x(t) that a vertex is uncoloured at time t solves the closed equation x = (1−t)g(x) with an explicit polynomial g. The rule is well defined
on the infinite tree for all times t < 1 as soon as x·g′(x) < g(x) on (0,1]; this says that the chains of forced colourings are subcritical at all times. For (d,k) = (4,3) the condition is
1 − 12x² + 20x³ > 0, and the minimum of the left side on x ≥ 0 is 9/25. Every vertex is coloured at the latest at its own time U_v < 1. So no clean-up phase and no error set are needed.

## 1. Notation

[k] = {1,…,k}, S_k is the symmetric group, u ~ v means that u and v are adjacent. For u ~ v let B(u→v) be the set of vertices w such that the path from u to w passes
through v. For fixed v the sets B(v→w), w ~ v, are disjoint and do not contain v. The sets B(u→v) and B(v→u) are disjoint.

For x ∈ [0,1] and an integer m ≥ 0 let C_1,…,C_m be independent, each equal to ∅ with probability x and to each colour c ∈ [k] with probability (1−x)/k. Let N_m(x) be the random set
of colours that occur among C_1,…,C_m. For d ≥ 3, k ≥ 3 put

  g(x) = g_{d,k}(x) = P(|N_{d−1}(x)| ≤ k−2).

g is a polynomial, 0 ≤ g ≤ 1, g(1) = 1, g(0) > 0. If the d−1 "children" have separate probabilities x_1,…,x_{d−1} for ∅, the probability is affine in each x_i, and its derivative in x_i is
P(|N| ≤ k−2 | child i shows ∅) − P(|N| ≤ k−2 | child i shows a uniform colour), that is, the probability that the other d−2 children show exactly k−2 colours and that a uniform colour is new. Hence

(1)  g′(x) = (d−1)·(2/k)·P(|N_{d−2}(x)| = k−2) ≥ 0.

## 2. The main theorem

**Theorem A.** Let d ≥ 3, k ≥ 3 and suppose

(H)  x·g′(x) < g(x) for all x ∈ (0,1], where g = g_{d,k}.

Then T_d has an Aut(T_d)-factor-of-IID proper k-colouring.

### 2.1 Labels and the local rule

[0,1] with Lebesgue measure is isomorphic mod 0 to [0,1] × S_k with the product of Lebesgue measure and the uniform measure. So we may write ω_v = (U_v,π_v), where all these variables are independent,
U_v is uniform on [0,1] and π_v is uniform on S_k. Let Ω₀ be the event that all U_v lie in (0,1) and are pairwise different. P(Ω₀) = 1. We work on Ω₀.

An *event* is a pair (t,c) ∈ (0,1) × [k] (time, colour). Let E be a finite set of events with pairwise different times, let U ∈ (0,1) be different from these times, and let π ∈ S_k. Put

  N_E(t) = {c : (s,c) ∈ E for some s ≤ t}, S_E = inf{t : |N_E(t)| ≥ k−1} (∞ if there is no such t).

N_E grows by at most one element at each time. So |N_E(t)| ≤ k−2 for t < S_E, and |N_E(S_E)| = k−1 if S_E < ∞. Define the rule

  Ψ(U,π;E) = (τ,κ), τ = min(U,S_E),
  κ = the first colour in the list π(1),…,π(k) that is not in N_E(U), if U < S_E;
  κ = the only colour that is not in N_E(S_E), if S_E < U.

The following properties are immediate from the definition.

(R1) κ ∉ N_E(τ), and τ ≤ U.
(R2) (Locality in time.) Let t > 0. If E and E′ contain the same events with times ≤ t, then either both outputs Ψ(U,π;E), Ψ(U,π;E′) have times > t, or the two outputs are equal.
(R3) Ψ(U,ρπ;ρE) = (τ,ρκ) for ρ ∈ S_k, where ρ acts on the colours of the events.

### 2.2 The messages

For each ordered pair (u,v) with u ~ v define Z_0(u→v) = ∅ and, for n ≥ 1,

(2)  Z_n(u→v) = Ψ(U_v,π_v; {Z_{n−1}(v→w) : w ~ v, w ≠ u}), where messages equal to ∅ are omitted.

(Meaning, not used in the proof: Z_n(u→v) is the time and the colour that v gets by the rule of Section 0 when u and the vertices at distance ≥ n from v in B(u→v) never react.) By induction on n:

(M1) for n ≥ 1, Z_n(u→v) is an event whose time is one of the numbers U_w, w ∈ B(u→v), and this time is ≤ U_v < 1;
(M2) Z_n(u→v) is a function of the labels ω_w of the vertices w ∈ B(u→v) at distance < n from v.

The sets B(v→w), w ~ v, are disjoint and do not contain v. So by (M1) the times that occur in (2) are pairwise different and different from U_v, and the rule can be applied. By (M2) the
messages Z_{n−1}(v→w), w ~ v, are independent of each other and of ω_v.

**The law of the messages.** The recursion has the same form for all ordered pairs. So the law of Z_n(u→v), and also the joint law of (Z_n(u→v),Z_{n+1}(u→v)), does not depend on (u,v). The law of the labels is invariant under
(π_v)_v ↦ (ρπ_v)_v, ρ ∈ S_k. By (R3) and induction this map keeps the time of Z_n(u→v) and changes its colour κ to ρκ. So the colour of Z_n(u→v), n ≥ 1, is uniform on [k] and independent of the time.
Let τ_n be the time of Z_n(u→v) (τ_0 = ∞) and x_n(t) = P(τ_n > t), 0 ≤ t < 1. By the definition of Ψ, {τ_n > t} = {U_v > t} ∩ {|N_E(t)| ≤ k−2}, where E is the set of the d−1 incoming messages. Each
incoming message has time ≤ t with probability 1−x_{n−1}(t), and then it has a uniform colour. So, for each t,

(3)  x_0(t) = 1, x_n(t) = (1−t)·g(x_{n−1}(t)).

### 2.3 Lemma 1: the law converges

**Lemma 1.** Assume (H) and let 0 < T < 1.
(a) For t ∈ [0,T] the equation x = (1−t)g(x) has exactly one solution x(t) ∈ [0,1]. It is positive, and x_n → x uniformly on [0,T].
(b) There are M < 1 and n_0 such that (1−t)g′(x_n(t)) ≤ M for all t ∈ [0,T] and n ≥ n_0.
(c) There is L ≥ 1 such that |x_n(t) − x_n(s)| ≤ L|t−s| for all n ≥ 0 and s,t ∈ [0,T].

*Proof.* (a) R(x) = x/g(x) has the derivative (g−xg′)/g² > 0 on (0,1], and R(0) = 0, R(1) = 1. So R is an increasing homeomorphism of [0,1], and the only solution is x(t) = R^{−1}(1−t). It is continuous in t, and positive for
t < 1. As g is nondecreasing and x_1 ≤ 1 = x_0, induction in (3) gives x_n ≤ x_{n−1}. As x_0 ≥ x(t), induction gives x_n(t) ≥ x(t). So x_n(t) decreases to a solution of the equation in [x(t),1], that is, to x(t). All functions are
continuous on the compact interval [0,T], so by Dini's theorem the convergence is uniform. (b) By (a), (1−t)g′(x_n(t)) converges uniformly on [0,T] to (1−t)g′(x(t)) = x(t)g′(x(t))/g(x(t)). This limit is continuous in t and by (H) smaller
than 1 for each t ∈ [0,T]. So its maximum on [0,T] is smaller than 1. (c) x_n is a polynomial in t. Let λ_n = sup_{[0,T]}|x_n′| < ∞. By (3), x_n′ = −g(x_{n−1}) + (1−t)g′(x_{n−1})x_{n−1}′. So λ_n ≤ 1 + Mλ_{n−1} for n > n_0,
and sup_n λ_n < ∞. ∎

### 2.4 Lemma 2: the messages converge almost surely

Fix (u,v) and write Z_n = Z_n(u→v), with time τ_n. For t ∈ [0,1) put

  ρ_n(t) = P(τ_n ≤ t, Z_n ≠ Z_{n+1}) + P(τ_{n+1} ≤ t, Z_n ≠ Z_{n+1}).

This does not depend on (u,v), it is nondecreasing in t, and ρ_n(0) = 0.

**Lemma 2.** Assume (H). Then Σ_n ρ_n(T) < ∞ for each T < 1.

*Proof.* Fix T ∈ (0,1) and take M, n_0, L from Lemma 1.

**Step 1: a recursive inequality.** Let M_n = max{(1−s)g′(x_j(s)) : s ∈ [0,T], j ∈ {n−1,n}}, K_1 = 2(d−1)(1+(d−2)L) and K_2 = (d−1)(d−2). We show for n ≥ 1 and t ∈ [0,T]:

(4)  ρ_n(t) ≤ M_n ρ_{n−1}(t) + K_1 ∫_0^t ρ_{n−1}(s) ds + K_2 ρ_{n−1}(t)².

Let w_1,…,w_{d−1} be the neighbours of v other than u. Copy A is the rule (2) for Z_n(u→v), with inputs Z_i^A = Z_{n−1}(v→w_i). Copy B is the rule (2) for Z_{n+1}(u→v), with inputs Z_i^B = Z_n(v→w_i). Both copies use the same
(U_v,π_v). Write Z_i^A = (τ_i^A,κ_i^A) and Z_i^B = (τ_i^B,κ_i^B) (the time is ∞ for ∅), and Z^A, Z^B for the outputs, with times τ^A, τ^B. The pairs (Z_i^A,Z_i^B), i = 1,…,d−1, are independent, identically distributed, and independent of
(U_v,π_v). Let D_i = min(τ_i^A,τ_i^B) if Z_i^A ≠ Z_i^B, and D_i = ∞ otherwise. Then P(D_i ≤ t) ≤ ρ_{n−1}(t). Put

  X = 1{τ^A ≤ t, Z^A ≠ Z^B} + 1{τ^B ≤ t, Z^A ≠ Z^B}. So ρ_n(t) = E X and 0 ≤ X ≤ 2.

*Case 0: D_i > t for all i.* The inputs of A and B contain the same events with times ≤ t. So X = 0 by (R2).

*Case 2: D_i ≤ t for at least two i.* This has probability at most C(d−1,2)·ρ_{n−1}(t)², and X ≤ 2. This gives the last term of (4).

*Case 1: D_i ≤ t for exactly one i.* Write s = D_i. For j ≠ i the inputs Z_j^A and Z_j^B give the same events with times ≤ t. For r ≤ t let N(r) be the set of the colours of the events with times ≤ r from the inputs j ≠ i. Let Q_i be the event
that U_v ∈ (s,t] or τ_j^A ∈ (s,t] for some j ≠ i. The variables U_v and Z_j^A, j ≠ i, are independent of the pair (Z_i^A,Z_i^B). So by Lemma 1(c) the conditional probability of Q_i given this pair is at most (1+(d−2)L)(t−s) on {D_i ≤ t}.
Hence the part of E X that comes from {D_i ≤ t} ∩ Q_i is at most

  2(1+(d−2)L)·E[(t−D_i)⁺] = 2(1+(d−2)L)·∫_0^t P(D_i ≤ s) ds ≤ 2(1+(d−2)L)·∫_0^t ρ_{n−1}(s) ds.

The sum over i gives the second term of (4). Now suppose in Case 1 that Q_i does not occur. By (M1), s is a label of a vertex of B(v→w_i). So s ≠ U_v, and no event of an input j ≠ i has time s. Therefore N is constant on [s,t], and either U_v < s or U_v > t.

– If U_v < s or |N(s)| ≥ k−1, then both output times are < s (in the second case |N| reaches k−1 before the time s). The inputs of A and B have the same events with times < s. So Z^A = Z^B by (R2), and X = 0.
– If U_v > t and |N(s)| ≤ k−2, then τ^A ≤ t if and only if τ_i^A ≤ t and |N(s) ∪ {κ_i^A}| ≥ k−1, that is, if and only if τ_i^A ≤ t, |N(τ_i^A)| = k−2 and κ_i^A ∉ N(τ_i^A). The same holds for B.

So in Case 1 without Q_i we have X ≤ 1(F_i^A) + 1(F_i^B), where

  F_i^A = {Z_i^A ≠ Z_i^B, τ_i^A ≤ t, U_v > τ_i^A, |N_{(i)}^A(τ_i^A)| = k−2, κ_i^A ∉ N_{(i)}^A(τ_i^A)},

N_{(i)}^A(r) is the set of the colours of the events with times ≤ r from the inputs j ≠ i of copy A, and F_i^B is defined in the same way with B. Given the pair (Z_i^A,Z_i^B) with τ_i^A = r ≤ t, the set N_{(i)}^A(r) has the law of N_{d−2}(x_{n−1}(r)) and is
independent of U_v. This law is invariant under permutations of the colours. So the conditional probability of the last three conditions in F_i^A is, by (1),

  (1−r)·P(|N_{d−2}(x_{n−1}(r))| = k−2)·(2/k) = (1−r)g′(x_{n−1}(r))/(d−1) ≤ M_n/(d−1).

Hence P(F_i^A) ≤ (M_n/(d−1))·P(τ_i^A ≤ t, Z_i^A ≠ Z_i^B), and in the same way (with x_n in place of x_{n−1}) P(F_i^B) ≤ (M_n/(d−1))·P(τ_i^B ≤ t, Z_i^A ≠ Z_i^B). The sum of the two bounds over i = 1,…,d−1 is M_n·ρ_{n−1}(t). This proves (4).

**Step 2: conclusion.** Put q = (1+M)/2 < 1, λ = 4K_1/(1−M), η = (1−M)/(4K_2). We use:

(5) *If t ∈ [0,T] and ρ_n(t) ≤ η for all large n, then ρ_n(t) → 0 geometrically fast.*

Proof of (5): let ‖ρ‖ = sup_{0≤s≤t} e^{−λs}ρ(s). For all large n we have M_n ≤ M and ρ_{n−1}(s) ≤ ρ_{n−1}(t) ≤ η for s ≤ t. So (4) gives for s ≤ t

  e^{−λs}ρ_n(s) ≤ M‖ρ_{n−1}‖ + (K_1/λ)‖ρ_{n−1}‖ + K_2η‖ρ_{n−1}‖ = q‖ρ_{n−1}‖.

So ‖ρ_n‖ ≤ q‖ρ_{n−1}‖ for all large n.

Let ε = η/(4L). Suppose that ρ_n(t) → 0 for some t ∈ [0,T], and let t′ = min(t+ε,T). By Lemma 1(c)

  ρ_n(t′) ≤ ρ_n(t) + P(t < τ_n ≤ t′) + P(t < τ_{n+1} ≤ t′) ≤ ρ_n(t) + 2Lε = ρ_n(t) + η/2 ≤ η for all large n.

So ρ_n(t′) → 0 geometrically fast by (5). We start with t = 0, where ρ_n(0) = 0, and reach T after finitely many steps. ∎

**Corollary.** Assume (H). Almost surely, for all ordered pairs (u,v) with u ~ v, the sequence Z_n(u→v) is constant for all large n.

*Proof.* Let T_j = 1−1/j, j ≥ 2. By Lemma 2 and the Borel–Cantelli lemma, almost surely for all j and all (u,v) there are only finitely many n with τ_n ≤ T_j and Z_n(u→v) ≠ Z_{n+1}(u→v). By (M1), τ_n ≤ U_v < 1 for all n ≥ 1. Take j with U_v ≤ T_j. ∎

### 2.5 The colouring

Let Ω₁ ⊂ Ω₀ be the event of probability one that all sequences Z_n(u→v) are constant for large n, and let Z(u→v) be the final value. Taking n large in (2) we get on Ω₁

(6)  Z(u→v) = Ψ(U_v,π_v; {Z(v→w) : w ~ v, w ≠ u}),

and the time of Z(u→v) is one of the numbers U_w, w ∈ B(u→v). Define the colour φ(v) by

(7)  (τ_v,φ(v)) = Ψ(U_v,π_v; {Z(v→w) : w ~ v}) (all d neighbours of v).

**φ is a proper colouring on Ω₁.** Every vertex gets a colour. Let u ~ v, Z(u→v) = (a,α) and Z(v→u) = (b,β). Since B(u→v) and B(v→u) are disjoint, a ≠ b. By symmetry we may assume a < b.

*The colour of v is α.* The inputs of (6) and (7) for v differ only by the event Z(v→u) = (b,β), and b > a. The output of (6) is (a,α). By (R2) with t = a the output of (7) is also (a,α).

*The colour of u is not α.* Let E = {Z(u→w) : w ~ u, w ≠ v}. By (6), Ψ(U_u,π_u;E) = Z(v→u) has the time b > a. The input of (7) for u is E ∪ {(a,α)}. For each t < a it has the same events with times ≤ t as E. So by (R2) its output time τ_u is > t for each
t < a, that is, τ_u ≥ a. Hence α is the colour of an input event with time a ≤ τ_u, and φ(u) ≠ α by (R1). So φ(u) ≠ φ(v). ∎

**Equivariance and measurability.** For γ ∈ Aut(T_d) let (γω)_v = ω_{γ^{−1}v}. The rule Ψ depends only on the set of the incoming events. So by induction Z_n(u→v)(γω) = Z_n(γ^{−1}u→γ^{−1}v)(ω). Hence Ω₁ is invariant and φ(γω)(v) = φ(ω)(γ^{−1}v).
Each Z_n(u→v) is a measurable function of finitely many labels, so φ is measurable. This completes the proof of Theorem A. ∎

### 2.6 Remarks

(i) φ is a proper colouring for almost every ω: there is no error set and no limit in the number of rounds left.
(ii) m(x) = xg′(x)/g(x) is the mean number of children in the exploration of the forced colourings at the time t with x(t) = x. (H) says that this exploration is subcritical at all times. For (d,k) = (4,3), m(x) < 0.93 on [0,1].
(iii) φ is not a finitary factor. Given the labels in a ball around o, with smallest time m₀, there is a set of positive probability of labels outside the ball such that all vertices next to the ball are coloured before m₀ with prescribed colours. If
d−1 ≥ k−1, these colours can be chosen so that all vertices of the ball are forced, one sphere after the other, and o gets any prescribed colour. (The statements file makes no claim about finitary factors.)

## 3. The inequality (H) for (d,k) = (4,3), (5,4), (6,4)

**(4,3).** Three children, at most one colour:

  g(x) = x³ + 3x²(1−x) + 3x(1−x)²·(1/3) + (1−x)³·(1/9) = (1 + 6x + 12x² − 10x³)/9,
  9(g − xg′) = 1 − 12x² + 20x³ = 9/25 + 20(x − 2/5)²(x + 1/5) ≥ 9/25 for x ≥ 0.

So (H) holds, and **Theorem A gives an exact Aut(T_4)-FIID proper 3-colouring of T_4.**

**k = 4.** For S ⊂ [4] with |S| = i let h_i = P(N_{d−1}(x) ⊂ S) = (x + (1−x)i/4)^{d−1}. A set of 2, 1 or 0 colours is contained in 1, 3, 6 of the six 2-subsets of [4], in 0, 1, 4 of the four
1-subsets, and in 0, 0, 1 of the one empty subset. With the weights 1, −2, 3 for these three kinds of subsets the sums are 1, 3 − 2 = 1 and 6 − 8 + 3 = 1. So

  g_{d,4}(x) = 6h_2 − 8h_1 + 3h_0 = 6((1+x)/2)^{d−1} − 8((1+3x)/4)^{d−1} + 3x^{d−1}.

*(6,4).* By expansion 128(g − xg′) = 23 − 150x² + 60x³ + 855x⁴ − 660x⁵, and this is equal to

  660x⁴(1−x) + 60(x − 3/5)²(x + 3/10) + 195(x² − 16/65)² + 1529/325 > 0 on [0,1].

*(5,4).* By expansion 32(g − xg′) = 11 − 18x² + 120x³ − 81x⁴ ≥ 11 − 18x² + 39x³ on [0,1]. If x² ≤ 1/2, this is ≥ 11 − 9 = 2. If x² ≥ 1/2, then 39x³ > 27x² and it is > 11.

So (H) holds in both cases: **T_6 and T_5 have exact Aut-FIID proper 4-colourings.**

## 4. Monotonicity in d (second proof of χ_IID(T_5) ≤ 4)

**Lemma 3.** χ_IID(T_{d−1}) ≤ χ_IID(T_d) for d ≥ 4.

*Proof.* Let H be the rooted tree in which every vertex has d−1 children. Join each vertex v of T_{d−1} by an edge to the root of its own copy H_v of H. In the new tree T̂ all degrees are d, so T̂ is a copy of T_d. By a measure isomorphism between [0,1] and
[0,1]^{{v}∪V(H)} the label ω_v gives independent uniform labels for v and for the vertices of H_v. Let ω̂ be the resulting labelling of T̂. Each γ ∈ Aut(T_{d−1}) extends to γ̂ ∈ Aut(T̂), which maps H_v to H_{γv} by the identity of H, and the labelling obtained from γω is γ̂ω̂.
If φ is an Aut(T̂)-FIID proper k-colouring of T̂, then the restriction of φ(ω̂) to V(T_{d−1}) is an Aut(T_{d−1})-FIID proper k-colouring of T_{d−1}. ∎

## 5. Theorem 2

### 5.1 Setting

Γ acts simply transitively on V. Fix o ∈ V and let S = {s ∈ Γ : so ~ o}. Then |S| = d, S = S^{−1}, and γo ~ γ′o if and only if γ^{−1}γ′ ∈ S. Identify V with Γ by γ ↦ γo; the edges are {γ,γs}, s ∈ S. Let t_1,…,t_a be the elements t ∈ S with t² = 1 and choose s_1,…,s_b with
S = {t_1,…,t_a,s_1^{±1},…,s_b^{±1}}. Then a+2b = d. Since T_d is connected and has no cycles, S generates Γ, and no nonempty reduced word in S (consecutive letters s, s′ with s′ ≠ s^{−1}) is trivial in Γ. So Γ is the free product of the groups ⟨t_j⟩ ≅ ℤ/2 and ⟨s_i⟩ ≅ ℤ, and any choice of
b permutations and a involutions of a finite set gives a right action of Γ on this set.

Let δ > 0, let φ = φ_δ be as in the definition of approximate colourings, and let f(ω) = φ(ω)_e, where e ∈ Γ corresponds to o. With (γω)_β = ω_{γ^{−1}β}, equivariance gives φ(ω)_γ = f(ω(γ·)), where ω(γ·) is the labelling β ↦ ω_{γβ}. Let B_r be the ball of radius r around e in Γ. By the
martingale convergence theorem there are r and a measurable F: [0,1]^{B_r} → [k] with P(F(ω|B_r) ≠ f(ω)) < δ. Hence, for each s ∈ S,

(8)  P(F(ω|B_r) = F(ω(s·)|B_r)) < P(φ(ω)_e = φ(ω)_s) + 2δ < 3δ.

### 5.2 Finite models

Let n be even. Let p_1,…,p_b be uniformly random permutations and q_1,…,q_a uniformly random fixed-point-free involutions of [n], all independent. They define a right action of Γ on [n]: y·s_i = p_i(y), y·t_j = q_j(y). Let ζ_y (y ∈ [n]) be independent uniform labels, independent of the action, and

  ψ₀(y) = F((ζ_{y·β})_{β∈B_r}).

Let Y be the set of all y ∈ [n] for which β ↦ y·β is injective on B_{r+1}.

*Claim: E|[n]∖Y| = o(n) as n → ∞.* If y·β = y·β′ with β ≠ β′ in B_{r+1}, then y′ = y·β is a fixed point of w = β^{−1}β′ ≠ 1, |w| ≤ 2r+2, and for given β, β′ the map y ↦ y′ is a bijection of [n]. The expected number of fixed points of w is n·P(1·w = 1). So it is enough to show P(1·w = 1) → 0 for each fixed
reduced word w = σ_1…σ_m, σ_i ∈ S, m ≥ 1. Let y_0 = 1 and y_i = y_{i−1}·σ_i. If y_m = y_0, there is a first i ≥ 1 with y_i ∈ {y_0,…,y_{i−1}}. We reveal y_1, y_2, … one after another. Before step i the points y_0,…,y_{i−1} are different. The known values are y_{j−1}·σ_j = y_j and y_j·σ_j^{−1} = y_{j−1} for j ≤ i−1.
The only one of them which starts at y_{i−1} is y_{i−1}·σ_{i−1}^{−1}, and σ_i ≠ σ_{i−1}^{−1}. So y_{i−1}·σ_i is not yet known. Given the past it is uniform on a set of at least n−2m−1 points, and P(y_i ∈ {y_0,…,y_{i−1}} | past) ≤ m/(n−2m−1). Hence P(1·w = 1) ≤ m²/(n−2m−1) → 0. ∎

For y ∈ Y and s ∈ S the labels (ζ_{y·β})_{β∈B_{r+1}} are independent and uniform given the action, and ψ₀(y·s) = F((ζ_{y·sβ})_{β∈B_r}), sB_r ⊂ B_{r+1}. So P(ψ₀(y) = ψ₀(y·s) | action) < 3δ by (8). For ψ: [n] → [k] let

  W(ψ) = Σ_{i≤b} #{y : ψ(p_i(y)) = ψ(y)} + Σ_{j≤a} #{y : ψ(q_j(y)) = ψ(y)}.

Then E W(ψ₀) ≤ d(3δn + E|[n]∖Y|) ≤ 4dδn for all large even n. By Markov's inequality, with η = 8dδ,

(9)  P(there is a map ψ: [n] → [k] with W(ψ) ≤ ηn) ≥ 1/2 for all large even n.

### 5.3 First moment

Let θ > 0 and z = 1−e^{−θ}. Fix ψ: [n] → [k] with n_c = np_c points of colour c. Then Σ_c p_c² ≥ 1/k. Let C_1,…,C_n be independent with P(C_y = c) = p_c, and let G be the event that each colour c occurs exactly n_c times among them. Given G, (C_1,…,C_n) is a uniformly random arrangement.
P(G) ≥ (n+1)^{−k}: there are at most (n+1)^k possible vectors (m_c) of frequencies, and (n_c) is the most likely one, because the ratio of the probabilities of (m_c) and (n_c) is Π_c (n_c!/m_c!)p_c^{m_c−n_c} ≤ Π_c n_c^{n_c−m_c}(n_c/n)^{m_c−n_c} = Π_c n^{n_c−m_c} = 1 (products over the c with n_c > 0).

– *Permutation p.* (ψ(p(y)))_{y∈[n]} is a uniformly random arrangement. So
 E e^{−θ·#{y : ψ(p(y)) = ψ(y)}} ≤ (n+1)^k Π_y (1 − z·p_{ψ(y)}) ≤ (n+1)^k (1 − z·Σ_c p_c²)^n ≤ (n+1)^k (1−z/k)^n
 by the inequality between the arithmetic and the geometric mean (the mean of p_{ψ(y)} over y is Σ_c p_c²).
– *Fixed-point-free involution q.* q pairs h(2i−1) with h(2i), 1 ≤ i ≤ n/2, for a uniformly random bijection h of [n], and (ψ(h(1)),…,ψ(h(n))) is a uniformly random arrangement. The number of y with ψ(q(y)) = ψ(y) is twice the number of monochromatic pairs. So
 E e^{−θ·#{y : ψ(q(y)) = ψ(y)}} ≤ (n+1)^k (1 − (1−e^{−2θ})Σ_c p_c²)^{n/2} ≤ (n+1)^k (1−z/k)^{n/2}.

By Markov's inequality P(W(ψ) ≤ ηn) ≤ e^{θηn}·E e^{−θW(ψ)}, and the p_i, q_j are independent. We sum over the k^n maps ψ and use (9) and b + a/2 = d/2:

  1/2 ≤ k^n (n+1)^{kd} e^{θηn} (1−z/k)^{nd/2} for all large even n.

The n-th root for n → ∞ gives 1 ≤ k·e^{8dδθ}·(1 − (1−e^{−θ})/k)^{d/2}. This holds for all δ > 0 and θ > 0. Let δ → 0 and then θ → ∞: k(1−1/k)^{d/2} ≥ 1. ∎

### 5.4 Consequences

k(1−1/k)^{d/2} is nondecreasing in k and, for k ≥ 2, decreasing in d (for k = 1 it is 0). An exact colouring is an approximate colouring for each δ. So it is enough to check:

- k = 2, d = 4: 2·(1/2)² = 1/2 < 1. So χ_IID^Γ(T_4) ≥ 3 (there are not even approximate 2-colourings).
- k = 3, d = 6: 3·(2/3)³ = 8/9 < 1. So χ_IID^Γ(T_d) ≥ 4 for d ≥ 6.
- k = 4, d = 10: 4·(3/4)⁵ = 243/256 < 1. So χ_IID^Γ(T_d) ≥ 5 for d ≥ 10.
- k = 5, d = 15: (5·(4/5)^{15/2})² = 4^{15}/5^{13} = 1073741824/1220703125 < 1. So χ_IID^Γ(T_d) ≥ 6 for d ≥ 15.

The numbers 6, 10, 15 are the best that this inequality gives: for (d,k) = (5,3) and (9,4) the squares are 32/27 and 19683/16384, and for (14,5) the value itself is 16384/15625; all are > 1.

### 5.5 Second proof for Λ = Aut(T_d) from black box 1

Let p be the law of the colour of a vertex, μ the law of the pair of colours of an edge, and ε = μ(diagonal) < δ. Put Q = Σ_c p_c² ≥ 1/k. The relative entropy 2H(p) − H(μ) of μ with respect to p⊗p is at least the relative entropy of the images under (i,j) ↦ 1{i=j}, that is, at least
ε log(ε/Q) + (1−ε)log((1−ε)/(1−Q)) ≥ −log(1−1/k) − o(1) as ε → 0. With (d/2)H(μ) ≥ (d−1)H(p) this gives H(p) ≥ −(d/2)log(1−1/k) − o(1), and H(p) ≤ log k. So log k + (d/2)log(1−1/k) ≥ 0. This is the inequality of Theorem 2 for Aut(T_d)-factors.

## 6. Conclusions

*Theorem 1.* By Theorem A and Section 3, χ_IID(T_4) ≤ 3. By 5.4, χ_IID^Γ(T_4) ≥ 3 for each Γ. As χ_IID^Γ ≤ χ_IID, both numbers are 3. For the Schreier graph let Γ = F₂ with its free generators, V = F₂, and c(ω) = φ(ω)_e. For a generator or an inverse of a generator s we have
c(sω) = φ(sω)_e = φ(ω)_{s^{−1}}, and s^{−1} is adjacent to e in the Cayley graph. So c(sω) ≠ c(ω) for almost every ω. The function c is a measurable proper 3-colouring of the Schreier graph on an invariant set of measure one. ∎

*Theorem 3.* χ_IID(T_6) ≤ 4 by Section 3 and χ_IID(T_6) ≥ 4 by 5.4. χ_IID(T_5) ≤ 4 by Section 3, or by Lemma 3. ∎

## 7. Tests on special cases and against Theorem 2

If Theorem 2 forbids (d,k), then (H) must fail, because (H) gives an exact colouring. Direct checks, which do not use Theorem A:

- k = 3 and all d ≥ 5. Here g(x) = 3((1+2x)/3)^{n} − 2x^{n} with n = d−1 ≥ 4, and at x = 1/3
 g − xg′ = −(5/9)^{n−1}(2n−5)/3 + 2(n−1)/3^n < 0,
 because (5/3)^{n−1}(2n−5) > 2(n−1) for n = 4 (125/9 > 6) and the quotient of the two sides increases with n. So (H) fails for three colours and d ≥ 5. (Theorem 2 forbids three colours for d ≥ 6. For d = 5 nothing is claimed.)
- All 310 pairs 3 ≤ k ≤ d ≤ 60 with k(1−1/k)^{d/2} < 1: g − xg′ < 0 at a point j/60 (exact rational arithmetic, `verify_exact.py`).
- k = 2 (not allowed in Theorem A): the corresponding g is x^{d−1}, xg′ = (d−1)g ≥ g, so (H) fails, in agreement with 2·2^{−d/2} < 1 for d ≥ 3. For d = 2 the inequality of Theorem 2 is an equality for k = 2, and T_2 = ℤ has approximate 2-colourings but no exact ones.
- (d,k) = (3,3): 3(g − xg′) = 1 + 2x² > 0, so T_3 has an FIID proper 3-colouring, as it should.

Where the proof stops when xg′ > g at some point: x/g(x) is not monotone, the limit of x_n(t) (the largest solution of x = (1−t)g(x)) jumps at some time t_c < 1, and Lemma 1(b) fails. In the simulations of Section 8 a giant chain of forced colourings appears at this time.

For information only (not part of the claims): the smallest k for which (H) holds, decided by Sturm chains in rational arithmetic, is 3 for d = 3, 4; 4 for d = 5, 6; 5 for d = 7, 8, 9; 6 for d = 10, 11, 12; 7 for d = 13, 14, 15. By Theorem A these k are upper bounds for χ_IID(T_d).

## 8. Numerical sanity checks (not used in the proofs)

Outputs are in `code_blind_A/outputs.txt`.

- `finite_tree_check.py`: on finite balls of T_d the colouring (7) is proper and agrees, vertex by vertex, with the sequential rule of Section 0 (800 random samples, six pairs (d,k)).
- `step1_check.py`: the case analysis in Step 1 of Lemma 2 (Case 0 and Case 1 without Q_i), tested on 1.2·10⁶ random inputs for six pairs (d,k); no violation.
- `message_pairs.cpp`: P(Z_n ≠ Z_{n+1}) by population dynamics (10⁶ members). (4,3): 0.28 at n = 10, 0.072 at n = 100, 0.0035 at n = 200. (6,4): below 10^{−5} at n = 90. (5,4): 0 at n = 28. In the cases (5,3) and (6,3), where (H) fails, it does not tend to 0 (0.75 and 0.83 at n = 120). The values x_n(t) agree with (3).
 For large n the quotient of consecutive values comes down to about 0.95, 0.78, 0.53 in the first three cases; the maximum of m(x) = xg′(x)/g(x), which bounds the rate in (4), is 0.926, 0.780, 0.462 (`branching_mean.py`).
- `sim_regular_graph.cpp`: the sequential rule on random d-regular graphs with 10⁶ vertices. For (4,3), (6,4), (5,4) the density of the uncoloured vertices agrees with (1−t)P(|N_d(x(t))| ≤ k−2) up to 2·10^{−3} at all times, the largest forced cluster has 709, 127 and 38 vertices, and 4, 5 and 2 edges are monochromatic (loops and
 short cycles). For (5,3) and (6,3) one forced cluster contains 73 % and 87 % of the vertices, and 2.8 % and 6.9 % of the edges are monochromatic.

## 9. Literature

Consulted after the proofs were complete, both from the list in the statements file.

- R. Thornton, *Factor of iid colorings of trees*, arXiv:2402.02575 (4 February 2024; the arXiv page shows only version 1 and no journal reference). It proves: an approximate 3-colouring and an exact 4-colouring of T_4 with a small fourth colour class (Theorem 1.1), and an exact 5-colouring of T_6 with a small
 fifth colour class (Theorem 1.2), by a greedy rule with forced colours in many small rounds, with a numerical computation of an ordinary differential equation. Two chains of forced colourings can meet in the same round; this produces the error set. Problem 4.1 is quoted correctly in the statements file: "Does F2 have a measurable 3-coloring?", with the comment
 that it is unclear whether the method of the paper answers it. So the exact statements χ_IID(T_4) = 3 and χ_IID(T_6) = 4 are not in this paper.
- Á. Backhausz, B. Gerencsér, V. Harangi, *Entropy inequalities for factors of IID*, arXiv:1706.04937v2: inequality (1) of the paper is black box 1 as quoted (for Aut(T_d)-factors with a finite state space). The inequality of Theorem 2 is a standard first-moment bound; for Aut(T_d) it follows from (1) as in 5.5.
- From memory, not consulted: L. Shi and N. Wormald (Combin. Probab. Comput. 16, 2007) proved with greedy algorithms with forced colours that the random 4-regular graph has chromatic number 3 and the random 6-regular graph has chromatic number 4, asymptotically almost surely. Their finite-graph results do not give exact factor-of-IID colourings of the tree.

Verdict: in the literature that this task allows, Theorem 1 (upper bound) and χ_IID(T_6) ≤ 4 are not in print; the first is stated there as an open problem. As instructed, no search for later papers was made. What the proof adds to the known method is one random order of all vertices in place of rounds (so chains of forced colourings never meet), the closed equation
x = (1−t)g(x), which replaces the numerical computation, and Lemma 2, which gives almost sure convergence and hence an exact colouring.
