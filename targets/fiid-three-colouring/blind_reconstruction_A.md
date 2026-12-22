Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — factor-of-IID colourings of regular trees

Only the statements file `blind_statements_A.md` was read. All proofs below were found from it alone.
Times are Pacific time. First version: 21 December 2026, 22:35.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, upper bound: exact Aut(T_4)-FIID proper 3-colouring of T_4 | **VALID** (complete proof) | Theorem A (Section 2) + Section 3 |
| Theorem 1, lower bound: no Γ-FIID proper 2-colouring | **VALID** | Theorem 2 with k = 2: 2·(1/2)² = 1/2 < 1 |
| Theorem 1, the statement on the free part of F₂ ↷ [0,1]^{F₂} | **VALID** | Section 6 |
| Theorem 2, inequality k(1−1/k)^{d/2} ≥ 1 | **VALID** (complete proof) | Section 5 |
| Theorem 2, consequences for d ≥ 6, 10, 15 | **VALID** (integer arithmetic) | Section 5.4 |
| Theorem 3, χ_IID(T_6) = 4 | **VALID** (complete proof) | Theorem A + Section 3, Theorem 2 |
| Theorem 3, χ_IID(T_5) ≤ 4 | **VALID** (two proofs) | Section 3; Section 4 |

None of the black boxes of the statements file is used. No numerical statement is used except polynomial
identities and inequalities with rational coefficients, all proved by hand in Section 3 and re-checked in exact arithmetic
(`code_blind_A/verify_exact.py`).

**Route in five lines.** Give every vertex v a uniform time U_v. At time U_v, if v is still uncoloured, v takes a uniformly random
colour not used by its coloured neighbours; then every uncoloured vertex that has only one colour left is coloured at once, and this is
iterated. On a tree this never creates a conflict. Seen from a neighbour that has not reacted yet, the probability x(t) that a vertex is still
uncoloured at time t solves the closed equation x = (1−t)g(x) with an explicit polynomial g. The rule is well defined on the infinite tree
(all chains of forced colourings are finite, at all times t < 1) as soon as x·g′(x) < g(x) on (0,1]. For (d,k) = (4,3) this
is 1 − 12x² + 20x³ > 0, whose minimum on x ≥ 0 is 9/25.

## 1. Notation

[k] = {1,…,k}; S_k is the symmetric group. u ~ v means that u, v are adjacent. For u ~ v let B(u→v) be the set of vertices w such that the
path from u to w passes through v (the component of T_d − u that contains v). For fixed v the sets B(v→w), w ~ v, are disjoint and do not contain v;
and B(u→v), B(v→u) are disjoint.

For x ∈ [0,1] and an integer m ≥ 0 let C_1,…,C_m be independent, each equal to "∅" with probability x and to each colour c ∈ [k] with
probability (1−x)/k. Let N_m(x) be the random set of colours that occur among C_1,…,C_m. For d ≥ 3, k ≥ 3 put

  g(x) = g_{d,k}(x) = P(|N_{d−1}(x)| ≤ k−2).

g is a polynomial, 0 ≤ g ≤ 1, g(1) = 1, g(0) > 0. It is multi-affine in the separate probabilities x_1,…,x_{d−1} of the d−1 children, and
the derivative in x_i is P(|N| ≤ k−2 given that child i shows ∅) − P(|N| ≤ k−2 given that child i shows a uniform colour), that is, the
probability that the other d−2 children show exactly k−2 colours and that a uniform colour is new. Hence

(1)  g′(x) = (d−1)·(2/k)·P(|N_{d−2}(x)| = k−2) ≥ 0.

## 2. The main theorem

**Theorem A.** Let d ≥ 3, k ≥ 3 and suppose

(H)  x·g′(x) < g(x) for all x ∈ (0,1], where g = g_{d,k}.

Then T_d has an Aut(T_d)-factor-of-IID proper k-colouring.

### 2.1 Labels and the local rule

[0,1] with Lebesgue measure is isomorphic (mod 0) to [0,1] × S_k with the product of Lebesgue measure and the uniform measure. So we may
write ω_v = (U_v, π_v), all independent, U_v uniform on [0,1], π_v uniform on S_k. Let Ω₀ be the event that all U_v lie in (0,1) and are
different from each other. P(Ω₀) = 1. We work on Ω₀.

An *event* is a pair (t,c) ∈ (0,1) × [k] (time, colour). Let E be a finite set of events with different times, and let U ∈ (0,1) be
different from these times, π ∈ S_k. Put N_E(t) = {c : (s,c) ∈ E for some s ≤ t} and S_E = inf{t : |N_E(t)| ≥ k−1} (= ∞ if there is no such t).
At each time N_E grows by at most one element, so |N_E(t)| ≤ k−2 for t < S_E, and |N_E(S_E)| = k−1 if S_E < ∞. Define the rule

  Ψ(U,π;E) = (τ,κ), τ = min(U,S_E),
  κ = the first colour in the list π(1),…,π(k) that is not in N_E(U), if U < S_E;
  κ = the only colour that is not in N_E(S_E), if S_E < U.

Properties, all immediate:

(R1) κ ∉ N_E(τ), and τ ≤ U.
(R2) (locality in time) If E and E′ contain the same events with times ≤ t, then either both outputs have time > t, or the two outputs are equal.
(R3) Ψ(U,ρπ;ρE) = (τ,ρκ) for ρ ∈ S_k, where ρ acts on the colours of the events.

### 2.2 The messages

For each ordered pair (u,v) with u ~ v define Z_0(u→v) = ∅ and, for n ≥ 1,

(2)  Z_n(u→v) = Ψ(U_v, π_v; {Z_{n−1}(v→w) : w ~ v, w ≠ u}) (the messages equal to ∅ are omitted).

(Meaning: Z_n(u→v) is the time and the colour that v gets when u never reacts and the vertices at distance ≥ n from v in B(u→v) never react.
This interpretation is not used in the proof.) By induction on n:

(M1) for n ≥ 1, Z_n(u→v) is an event whose time is one of the numbers U_w, w ∈ B(u→v), and it is ≤ U_v < 1;
(M2) Z_n(u→v) is a function of the labels ω_w, w ∈ B(u→v), at distance < n from v.

Since the sets B(v→w), w ~ v, are disjoint and do not contain v, (M1) shows that on Ω₀ the times which occur in (2) are all different and different from
U_v, so the rule can be applied. The messages Z_{n−1}(v→w), w ~ v, are independent and independent of ω_v.

**Law of the messages.** The recursion has the same form for all ordered pairs, so the law of Z_n(u→v) depends only on n. The law of the labels is
invariant under (π_v)_v ↦ (ρπ_v)_v, ρ ∈ S_k; by (R3) and induction this changes the colour κ of Z_n(u→v) to ρκ and keeps the time. So the
colour of Z_n(u→v) is uniform on [k] and independent of the time. Let τ_n be the time of Z_n(u→v) (τ_0 = ∞) and x_n(t) = P(τ_n > t), 0 ≤ t < 1.
By definition of Ψ, {τ_n > t} = {U_v > t} ∩ {|N_E(t)| ≤ k−2} where E is the set of the d−1 incoming messages; each incoming message has time ≤ t with probability
1 − x_{n−1}(t), and then has a uniform colour. Hence, for each fixed t,

(3)  x_0(t) = 1, x_n(t) = (1−t)·g(x_{n−1}(t)).

### 2.3 Lemma 1 (the law converges)

**Lemma 1.** Assume (H) and let 0 < T < 1.
(a) For t ∈ [0,T] the equation x = (1−t)g(x) has exactly one solution x(t) ∈ [0,1]; it is positive and x_n → x uniformly on [0,T].
(b) There are M < 1 and n_0 such that (1−t)g′(x_n(t)) ≤ M for all t ∈ [0,T], n ≥ n_0.
(c) There is L ≥ 1 such that |x_n(t) − x_n(s)| ≤ L|t−s| for all n ≥ 0 and s,t ∈ [0,T].

*Proof.* R(x) = x/g(x) has R′ = (g − xg′)/g² > 0 on (0,1] and R(0) = 0, R(1) = 1. So R is an increasing homeomorphism of [0,1], and the only
solution is x(t) = R^{−1}(1−t), which is continuous and positive for t < 1. As g is nondecreasing and x_1 ≤ 1 = x_0, induction in (3) gives x_n ≤ x_{n−1};
as x_0 ≥ x(t), induction gives x_n(t) ≥ x(t). So x_n(t) decreases to a solution of the equation, that is, to x(t). The functions are continuous and [0,T] is compact,
so by Dini's theorem the convergence is uniform. (b) By (a), (1−t)g′(x_n(t)) → (1−t)g′(x(t)) = x(t)g′(x(t))/g(x(t)) uniformly on [0,T]. The limit is continuous and, by (H),
smaller than 1 at each t ∈ [0,T]; so its maximum is smaller than 1. (c) x_n is a polynomial in t. Let λ_n = sup_{[0,T]}|x_n′| < ∞. By (3),
x_n′ = −g(x_{n−1}) + (1−t)g′(x_{n−1})x_{n−1}′, so λ_n ≤ 1 + Mλ_{n−1} for n > n_0. Hence sup_n λ_n < ∞. ∎

### 2.4 Lemma 2 (the messages converge almost surely)

Fix (u,v) and write Z_n = Z_n(u→v) = (τ_n,κ_n). For t ∈ [0,1) put

  ρ_n(t) = P(τ_n ≤ t, Z_n ≠ Z_{n+1}) + P(τ_{n+1} ≤ t, Z_n ≠ Z_{n+1}).

It does not depend on (u,v), it is nondecreasing in t, and ρ_n(0) = 0.

**Lemma 2.** Assume (H). Then Σ_n ρ_n(T) < ∞ for each T < 1.

*Proof.* Fix T and take M, n_0, L from Lemma 1.

*Step 1: a recursive inequality.* Let M_n = max{(1−s)g′(x_j(s)) : s ∈ [0,T], j ∈ {n−1,n}}, K_1 = 2(d−1)(1+(d−2)L), K_2 = (d−1)(d−2). We show for n ≥ 1, t ∈ [0,T]:

(4)  ρ_n(t) ≤ M_n ρ_{n−1}(t) + K_1 ∫_0^t ρ_{n−1}(s) ds + K_2 ρ_{n−1}(t)².

Let w_1,…,w_{d−1} be the neighbours of v other than u. Let copy A be the rule (2) for Z_n(u→v), with inputs Z_i^A = Z_{n−1}(v→w_i), and copy B the rule for Z_{n+1}(u→v), with
inputs Z_i^B = Z_n(v→w_i). Both use the same (U_v,π_v). Write Z_i^A = (τ_i^A,κ_i^A), etc., and Z^A = (τ^A,κ^A), Z^B = (τ^B,κ^B) for the outputs. The pairs (Z_i^A,Z_i^B), i = 1,…,d−1, are independent
and identically distributed, and independent of (U_v,π_v). Let D_i = min(τ_i^A,τ_i^B) if Z_i^A ≠ Z_i^B and D_i = ∞ otherwise. Then P(D_i ≤ t) ≤ ρ_{n−1}(t). Put

  X = 1{τ^A ≤ t, Z^A ≠ Z^B} + 1{τ^B ≤ t, Z^A ≠ Z^B}, so ρ_n(t) = E X and X ≤ 2.

*No D_i ≤ t.* Then the inputs of A and B contain the same events with times ≤ t, and X = 0 by (R2).

*At least two D_i ≤ t.* This has probability at most C(d−1,2)ρ_{n−1}(t)², and X ≤ 2. This gives the last term in (4).

*Exactly one D_i ≤ t.* Write s = D_i. For j ≠ i the inputs of A and B from w_j have the same events with times ≤ t. For r ≤ t let N(r) be the set of the colours of the events
with times ≤ r from the inputs j ≠ i. Let Q_i be the event that U_v ∈ (s,t] or τ_j^A ∈ (s,t] for some j ≠ i. The variables U_v and Z_j^A (j ≠ i) are independent of the pair (Z_i^A,Z_i^B),
so by Lemma 1(c) the conditional probability of Q_i given this pair is at most (1+(d−2)L)(t−s) on {D_i ≤ t}. So the part of E X from {D_i ≤ t} ∩ Q_i is at most

  2(1+(d−2)L)·E[(t−D_i)⁺] = 2(1+(d−2)L)∫_0^t P(D_i ≤ s)ds ≤ 2(1+(d−2)L)∫_0^t ρ_{n−1}(s)ds,

and the sum over i gives the second term in (4). Now suppose that exactly D_i ≤ t and that Q_i does not occur. By (M1), s is a label of a vertex of B(v→w_i), so s ≠ U_v and s ≠ τ_j^A for j ≠ i.
So N is constant on [s,t], no event from an input j ≠ i has time s, and either U_v < s or U_v > t.

 – If U_v < s, or if |N(s)| ≥ k−1, then the output times of both copies are < s (in the second case |N| reaches k−1 before the time s). The inputs of A and B have the same events with
 times < s, so Z^A = Z^B and X = 0.
 – If U_v > t and |N(s)| ≤ k−2, then τ^A ≤ t if and only if τ_i^A ≤ t and |N(s) ∪ {κ_i^A}| ≥ k−1, that is, if and only if τ_i^A ≤ t, |N(τ_i^A)| = k−2 and κ_i^A ∉ N(τ_i^A). The same
 holds for B.

So in this case X ≤ 1(F_i^A) + 1(F_i^B), where

  F_i^A = {Z_i^A ≠ Z_i^B, τ_i^A ≤ t, U_v > τ_i^A, |N_{(i)}^A(τ_i^A)| = k−2, κ_i^A ∉ N_{(i)}^A(τ_i^A)},

N_{(i)}^A(r) is the set of colours of the events with times ≤ r from the inputs j ≠ i of copy A, and F_i^B is defined in the same way. Given the pair (Z_i^A,Z_i^B) with τ_i^A = r ≤ t, the set N_{(i)}^A(r)
has the law of N_{d−2}(x_{n−1}(r)) and is independent of U_v. This law is invariant under permutations of the colours. So the conditional probability of the last three conditions is

  (1−r)·P(|N_{d−2}(x_{n−1}(r))| = k−2)·(2/k) = (1−r)g′(x_{n−1}(r))/(d−1) ≤ M_n/(d−1)

by (1). Hence P(F_i^A) ≤ (M_n/(d−1))·P(τ_i^A ≤ t, Z_i^A ≠ Z_i^B), and in the same way P(F_i^B) ≤ (M_n/(d−1))·P(τ_i^B ≤ t, Z_i^A ≠ Z_i^B). The sum over i = 1,…,d−1 of the two bounds is M_nρ_{n−1}(t). This proves (4).

*Step 2: conclusion.* Put q = (1+M)/2 < 1, λ = 4K_1/(1−M), η = (1−M)/(4K_2).

(5) *If t ∈ [0,T] and ρ_n(t) ≤ η for all large n, then ρ_n(t) → 0 geometrically.*

Indeed let ‖ρ‖ = sup_{s≤t} e^{−λs}ρ(s). For all large n we have M_n ≤ M and ρ_{n−1}(s) ≤ ρ_{n−1}(t) ≤ η for s ≤ t, so (4) gives for s ≤ t

  e^{−λs}ρ_n(s) ≤ M‖ρ_{n−1}‖ + (K_1/λ)‖ρ_{n−1}‖ + K_2η‖ρ_{n−1}‖ = q‖ρ_{n−1}‖.

So ‖ρ_n‖ ≤ q‖ρ_{n−1}‖ for all large n, which proves (5).

Let ε = η/(4L). Suppose that ρ_n(t) → 0 for some t ∈ [0,T] and let t′ = min(t+ε,T). By Lemma 1(c)

  ρ_n(t′) ≤ ρ_n(t) + P(t < τ_n ≤ t′) + P(t < τ_{n+1} ≤ t′) ≤ ρ_n(t) + 2Lε = ρ_n(t) + η/2 ≤ η

for all large n, so ρ_n(t′) → 0 geometrically by (5). We start with t = 0, where ρ_n(0) = 0, and reach T after at most ⌈T/ε⌉ steps. ∎

**Corollary.** Assume (H). Almost surely, for all ordered pairs (u,v), u ~ v, the sequence Z_n(u→v) is constant for all large n.

*Proof.* Let T_j = 1−1/j. By Lemma 2 and the Borel–Cantelli lemma, almost surely for all j and all (u,v) there are only finitely many n with τ_n ≤ T_j and Z_n(u→v) ≠ Z_{n+1}(u→v). By (M1), τ_n ≤ U_v < 1 for n ≥ 1.
Take j with U_v ≤ T_j. ∎

### 2.5 The colouring

Let Ω₁ ⊂ Ω₀ be the event of probability one on which all limits Z(u→v) = lim_n Z_n(u→v) exist (in the sense of the Corollary). On Ω₁, passing to large n in (2),

(6)  Z(u→v) = Ψ(U_v,π_v; {Z(v→w) : w ~ v, w ≠ u}),

and the time of Z(u→v) is one of the numbers U_w, w ∈ B(u→v). Define the colour φ(v) by

(7)  (τ_v,φ(v)) = Ψ(U_v,π_v; {Z(v→w) : w ~ v}) (all d neighbours).

**φ is a proper colouring on Ω₁.** Every vertex gets a colour. Let u ~ v, Z(u→v) = (a,α), Z(v→u) = (b,β). Since B(u→v) and B(v→u) are disjoint, a ≠ b. By symmetry let a < b.

*The colour of v is α.* The inputs in (7) and in (6) for v differ only by the event (b,β), whose time is larger than a. The output of (6) is (a,α). By (R2) with t = a the output of (7) is also (a,α).

*The colour of u is not α.* Let E = {Z(u→w) : w ~ u, w ≠ v}. By (6), Ψ(U_u,π_u;E) = (b,β), so U_u ≥ b > a and |N_E(t)| ≤ k−2 for all t < b. The input of (7) for u is E ∪ {(a,α)}. For t < a it has the same events
with times ≤ t as E. So the time τ_u of the output is at least a. Hence α belongs to the set of colours of the events with times ≤ τ_u, and φ(u) ≠ α by (R1). ∎

**Equivariance and measurability.** For γ ∈ Aut(T_d) let (γω)_v = ω_{γ^{−1}v}. The rule Ψ depends on the set of the incoming events only, so by induction Z_n(u→v)(γω) = Z_n(γ^{−1}u→γ^{−1}v)(ω). So Ω₁ is
invariant and φ(γω)(v) = φ(ω)(γ^{−1}v). Each Z_n(u→v) is a measurable function of finitely many labels, so φ is measurable. This completes the proof of Theorem A. ∎

**Remarks.** (i) No approximation enters: φ is an exact proper colouring for almost every ω. (ii) On a finite tree (2), (7) describe the sequential rule of Section 0, and m(x) = xg′(x)/g(x) is the mean number of offspring in the exploration of the
forced colourings at the time t with x(t) = x. (H) says that this branching process is subcritical at all times; the largest value of m for (d,k) = (4,3) is less than 0.93. (iii) The rule is not a finite-range rule.

## 3. The polynomial inequality (H) for (d,k) = (4,3), (5,4), (6,4)

**(4,3).** Three children, at most one colour: g(x) = x³ + 3x²(1−x) + 3x(1−x)²·(1/3) + (1−x)³·(1/9) = (1 + 6x + 12x² − 10x³)/9. So

  9(g − xg′) = 1 − 12x² + 20x³ = 9/25 + 20(x − 2/5)²(x + 1/5) ≥ 9/25 for x ≥ 0.

So (H) holds. **Theorem A gives an exact Aut(T_4)-FIID proper 3-colouring of T_4.**

**k = 4.** For S ⊂ [4] with |S| = i let h_i = P(N_{d−1}(x) ⊂ S) = (x + (1−x)i/4)^{d−1}. Counting the 2-subsets, 1-subsets and the empty subset that contain a given set of at most two colours gives
P(|N_{d−1}| ≤ 2) = 6h_2 − 8h_1 + 3h_0 (check: |N| = 2: 6h_2 counts it once; |N| = 1: 3 − 2 = 1; |N| = 0: 6 − 8 + 3 = 1). Hence

  g_{d,4}(x) = 6((1+x)/2)^{d−1} − 8((1+3x)/4)^{d−1} + 3x^{d−1}.

*(6,4).* Expansion gives 128(g − xg′) = P(x) := 23 − 150x² + 60x³ + 855x⁴ − 660x⁵, and

  P(x) = 660x⁴(1−x) + 60(x − 3/5)²(x + 3/10) + 195(x² − 16/65)² + 1529/325 > 0 on [0,1].

*(5,4).* 32(g − xg′) = 11 − 18x² + 120x³ − 81x⁴ ≥ 11 − 18x² + 39x³ on [0,1] (as x⁴ ≤ x³), and 39x³ ≥ 0, 18x² ≤ 18·(1/2) = 9 for x² ≤ 1/2, while for x² ≥ 1/2, 39x³ ≥ 39x²/√2 > 27x². So it is ≥ 2 > 0 on [0,1].

So (H) holds in both cases: **T_6 and T_5 have Aut-FIID proper 4-colourings.**

## 4. Monotonicity in d (second proof of χ_IID(T_5) ≤ 4)

**Lemma 3.** χ_IID(T_{d−1}) ≤ χ_IID(T_d) for d ≥ 4.

*Proof.* Let H be the rooted tree in which every vertex has d−1 children. Join each vertex v of T_{d−1} by an edge to the root of its own copy H_v of H. All degrees of the new tree T̂ are d, so T̂ is a copy of T_d. By a measure isomorphism
[0,1] → [0,1]^{{v}∪V(H)} the label ω_v gives independent uniform labels for v and for the vertices of H_v; let ω̂ be the labelling of T̂. Each γ ∈ Aut(T_{d−1}) extends to γ̂ ∈ Aut(T̂) which maps H_v to H_{γv} by the identity of H, and the labelling of γω is γ̂ω̂.
If φ is an Aut(T̂)-FIID proper k-colouring of T̂, then ω ↦ φ(ω̂) restricted to V(T_{d−1}) is an Aut(T_{d−1})-FIID proper k-colouring. ∎

## 5. Theorem 2

### 5.1 Setting

Γ acts simply transitively on V. Fix o ∈ V and let S = {s ∈ Γ : so ~ o}. Then |S| = d, S = S^{−1}, and γo ~ γ′o iff γ^{−1}γ′ ∈ S. We identify V with Γ by γ ↦ γo; the edges are {γ,γs}, s ∈ S. Let t_1,…,t_a be the elements of S with t² = 1 and choose
s_1,…,s_b such that S = {t_1,…,t_a,s_1^{±1},…,s_b^{±1}}; a+2b = d. Since T_d is connected and has no cycles, S generates Γ and no nonempty reduced word in S (consecutive letters s, s′ with s′ ≠ s^{−1}) is trivial in Γ. So Γ is the free product of the groups ⟨t_j⟩ ≅ ℤ/2 and ⟨s_i⟩ ≅ ℤ,
and any choice of b permutations and a involutions of a finite set gives a right action of Γ on it.

Let δ > 0 and let φ = φ_δ be as in the definition of approximate colourings, f(ω) = φ(ω)_o. With (γω)_β = ω_{γ^{−1}β}, equivariance gives φ(ω)_γ = f(ω(γ·)), where ω(γ·) is the labelling β ↦ ω_{γβ}. Let B_r be the ball of radius r in Γ. By the martingale convergence theorem there are r and a
measurable F: [0,1]^{B_r} → [k] with P(F(ω|B_r) ≠ f(ω)) < δ. Hence for each s ∈ S

(8)  P(F(ω|B_r) = F(ω(s·)|B_r)) < 3δ.

### 5.2 Finite models

Let n be even. Let p_1,…,p_b be uniform random permutations and q_1,…,q_a uniform random fixed-point-free involutions of [n], all independent. They define a right action of Γ on [n]: y·s_i = p_i(y), y·t_j = q_j(y). Let ζ_y (y ∈ [n]) be independent uniform labels, independent of the action, and

  ψ(y) = F((ζ_{y·β})_{β∈B_r}).

Let Y be the set of all y for which β ↦ y·β is injective on B_{r+1}.

*Claim: E|[n]∖Y| = o(n).* If y·β = y·β′ with β ≠ β′ in B_{r+1}, then y′ = y·β is fixed by w = β^{−1}β′ ≠ 1, |w| ≤ 2r+2, and for given β, β′ the map y ↦ y′ is a bijection of [n]. So it is enough to show P(1·w = 1) → 0 for each fixed reduced word w = σ_1…σ_m, σ_i ∈ S, m ≥ 1 (the expected number of fixed points of w is nP(1·w = 1)).
Let y_0 = 1, y_i = y_{i−1}·σ_i. If y_m = y_0, there is a first i ≥ 1 with y_i ∈ {y_0,…,y_{i−1}}. We reveal y_1,y_2,… one after another. Before step i the points y_0,…,y_{i−1} are different, and the value y_{i−1}·σ_i has not been revealed: the known values are y_{j−1}·σ_j = y_j and y_j·σ_j^{−1} = y_{j−1} for j ≤ i−1, and
the only one which starts at y_{i−1} is y_{i−1}·σ_{i−1}^{−1}, but σ_i ≠ σ_{i−1}^{−1}. So, given the past, y_i is uniform on a set of at least n − 2m − 1 points, and P(y_i ∈ {y_0,…,y_{i−1}} | past) ≤ m/(n−2m−1). So P(1·w = 1) ≤ m²/(n−2m−1) → 0. ∎

For y ∈ Y and s ∈ S the labels (ζ_{y·β})_{β∈B_{r+1}} are independent and uniform given the action, and ψ(y·s) = F((ζ_{y·sβ})_{β∈B_r}). So P(ψ(y) = ψ(y·s) | action) < 3δ by (8). For ψ: [n] → [k] let

  W(ψ) = Σ_{i≤b} #{y : ψ(p_i(y)) = ψ(y)} + Σ_{j≤a} #{y : ψ(q_j(y)) = ψ(y)}.

Then E W(ψ) ≤ d(3δn + E|[n]∖Y|) ≤ 4dδn for all large n. By Markov's inequality, with η = 8dδ,

(9)  P(there is ψ: [n] → [k] with W(ψ) ≤ ηn) ≥ 1/2 for all large even n.

### 5.3 First moment

Let θ > 0 and z = 1−e^{−θ}. Fix a map ψ: [n] → [k] with n_c = np_c points of colour c; Σ_c p_c² ≥ 1/k. Let C_1,C_2,… be independent with P(C = c) = p_c. The probability that C_1,…,C_n contains each c exactly n_c times is at least (n+1)^{−k}: there are at most (n+1)^k types (m_c), and the type (n_c)
has the largest probability, because the ratio of the probabilities of (m_c) and (n_c) is Π_c (n_c!/m_c!)p_c^{m_c−n_c} ≤ Π_c n_c^{n_c−m_c}(n_c/n)^{m_c−n_c} = 1. Given this event, (C_1,…,C_n) is a uniform arrangement.

– *Permutation p.* (ψ(p(y)))_{y} is a uniform arrangement. So
 E e^{−θ#{y : ψ(p(y)) = ψ(y)}} ≤ (n+1)^k Π_y (1 − z p_{ψ(y)}) ≤ (n+1)^k (1 − zΣ_c p_c²)^n ≤ (n+1)^k (1−z/k)^n
 by the inequality of the arithmetic and geometric means (the mean of p_{ψ(y)} over y is Σp_c²).
– *Fixed-point-free involution q.* q pairs e(2i−1) with e(2i), i ≤ n/2, for a uniform bijection e of [n], and (ψ(e(1)),…,ψ(e(n))) is a uniform arrangement. The number of y with ψ(q(y)) = ψ(y) is twice the number of monochromatic pairs. So
 E e^{−θ#{y : ψ(q(y)) = ψ(y)}} ≤ (n+1)^k (1 − (1−e^{−2θ})Σp_c²)^{n/2} ≤ (n+1)^k (1−z/k)^{n/2}.

By Markov's inequality P(W(ψ) ≤ ηn) ≤ e^{θηn}E e^{−θW(ψ)}. Summing over the k^n maps ψ and using (9), b + a/2 = d/2, we get

  1/2 ≤ k^n (n+1)^{kd} e^{θηn} (1−z/k)^{nd/2} for all large even n.

The n-th root for n → ∞ gives 1 ≤ k·e^{8dδθ}(1 − (1−e^{−θ})/k)^{d/2}. This holds for all δ > 0; let δ → 0 and then θ → ∞: k(1−1/k)^{d/2} ≥ 1. ∎

### 5.4 Consequences

k(1−1/k)^{d/2} is nondecreasing in k and decreasing in d (k ≥ 2; for k = 1 it is 0). So it is enough to check:

- k = 3, d = 6: 3·(2/3)³ = 8/9 < 1. So χ ≥ 4 for d ≥ 6.
- k = 4, d = 10: 4·(3/4)⁵ = 243/256 < 1. So χ ≥ 5 for d ≥ 10.
- k = 5, d = 15: (5·(4/5)^{15/2})² = 4^{15}/5^{13} = 1073741824/1220703125 < 1. So χ ≥ 6 for d ≥ 15.
- k = 2, d = 4: 2·(1/2)² = 1/2 < 1. So χ_IID^Γ(T_4) ≥ 3 (and there are not even approximate 2-colourings).

(An exact colouring is an approximate colouring for each δ.) The values d = 6, 10, 15 are the best that this inequality gives: for (d,k) = (5,3), (9,4), (14,5) the squares are 32/27, 3^9/4^7 = 19683/16384 and (4^7/5^6)² with 4^7/5^6 = 16384/15625, all > 1.

## 6. Conclusions

*Theorem 1.* By Theorem A and Section 3, χ_IID(T_4) ≤ 3. By 5.4, χ_IID^Γ(T_4) ≥ 3 for each Γ. As χ_IID^Γ ≤ χ_IID, both are 3. For the Schreier graph: let Γ = F₂ and c(ω) = φ(ω)_e. For a free generator or its inverse s, c(sω) = φ(sω)_e = φ(ω)_{s^{−1}} and s^{−1} is adjacent to e in
the Cayley graph, so c(sω) ≠ c(ω) for almost every ω. This is a measurable proper 3-colouring almost everywhere. ∎

*Theorem 3.* χ_IID(T_6) ≤ 4 by Section 3 and ≥ 4 by 5.4. χ_IID(T_5) ≤ 4 by Section 3 (or by Lemma 3). ∎

## 7. Test of the construction against Theorem 2

If Theorem 2 forbids (d,k), then (H) must fail, because (H) gives an exact colouring. Direct check, independent of Theorem A:

- k = 3, all d ≥ 5: g_{d,3}(x) = 3((1+2x)/3)^{d−1} − 2x^{d−1}, and at x = 1/3, with n = d−1 ≥ 4,
 g − xg′ = −(5/9)^{n−1}(2n−5)/3 + 2(n−1)/3^n < 0, because (5/3)^{n−1}(2n−5) > 2(n−1) for n ≥ 4 (n = 4: 125/9 > 6, and the ratio of the two sides increases). So the rule fails for three colours and d ≥ 5; Theorem 2 forbids three colours for d ≥ 6.
- All 310 pairs 3 ≤ k ≤ d ≤ 60 with k(1−1/k)^{d/2} < 1: g − xg′ < 0 at a point j/60 (exact rational arithmetic, `verify_exact.py`).

What goes wrong in the proof: when (H) fails, x/g(x) is not monotone, the solution x(t) of x = (1−t)g(x) jumps at some time t_c < 1, Lemma 1(b) fails at t_c, and the chains of forced colourings become infinite.

## 8. Numerical sanity checks (not used in the proofs)

`sim_regular_graph.cpp` runs the sequential rule on random d-regular graphs with 10⁶ vertices. For (4,3), (6,4), (5,4) the density of the uncoloured vertices agrees with (1−t)P(|N_d(x(t))| ≤ k−2) to about 10^{−3} at all times, the largest forced cluster has 709, 127 and 38 vertices, and 4, 5 and 2 edges
are monochromatic (short cycles, loops). For (5,3) and (6,3) one forced cluster contains 73 % and 87 % of the vertices, and 2.8 % and 6.9 % of the edges are monochromatic.

## 9. Literature

To be completed.
