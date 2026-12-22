Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): FIID colourings of the 7-regular and the 10-regular tree

Statements file: `targets/fiid-colouring-2/blind_statements_A.md` (read at 04:21 PT, Tuesday 22 December 2026). No other file of the folder was opened, and no hints were used: **level 1**. The lower bound k(1−1/k)^{d/2} ≥ 1 is taken from the statements file, where it is given as known.
FIRST VERSION; the numbers of Section 8 will be updated.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (χ(7) = 4, χ(10) = 5; the same for χ^Γ, for the Bernoulli shift of F₅ and for the approximate chromatic number) | **VALID** | Section 1 (from Theorem 2, Proposition 3 and the two facts given as known) |
| Theorem 2 (a) | **VALID** | Section 4 |
| Theorem 2 (b) and the consequence for T_d | **VALID** | Sections 2, 3, 5, 6, 7 |
| Proposition 3 | **VALID** (computer-assisted, own interval program) | Section 8 |

Corrections to the statements: none.

*Idea of the proof of Theorem 2(b).* F is coloured by a sequential process in the time t ∈ [0,1). Every vertex has one clock and every edge has three clocks, all uniform on [0,1]. When a clock of a vertex rings, the vertex, if it is still uncoloured, chooses a colour that no coloured neighbour has. When a clock of an edge rings, both ends do this, one after the other. Whenever an uncoloured vertex has only one admissible colour left, it receives this colour at once (a forced move). On a finite forest this always produces a proper colouring. x_κ(t) is the probability that a vertex of class κ is still uncoloured at time t when its parent is ignored; this gives x = G(x,t). The matrix in (C) is the mean matrix of the forced moves caused at time t. So (C) says that at every time the avalanches of forced moves are subcritical. This makes the process on the infinite forest well defined, as the limit of the processes on finite pieces.

## 0. Conventions

[q] = {1,…,q}. *Directed edge* (u→v): adjacent vertices u, v of T_d. V(u→v) is the set of all vertices whose path to v passes through u (so u ∈ V(u→v), v ∉ V(u→v)). For w ∈ V(u→v), the *children* of w are the neighbours of w that are farther from v; v is the *parent* of u. "Branch of (u→v)" means V(u→v) with all labels in it.

*Labels.* From ω_v one gets independent variables: Y_{v,1},…,Y_{v,J}, U_v, ζ_v, Z_{v,1},…,Z_{v,d}, all uniform on [0,1], and a uniformly random ordering ρ_v of [q]. For an edge {u,v} let k be the rank of ζ_u among the numbers ζ_w, w a neighbour of v, and put Z_{v→u} := Z_{v,k}. Given all ζ, the Z_{v→u} are a rearrangement of independent uniform variables. So they are independent, uniform, and independent of all the other labels, and the definition is Aut(T_d)-equivariant. For an edge e = {u,v} let U_e := 1−(1−{Z_{u→v}+Z_{v→u}})^{1/3} ({·} is the fractional part), and say that u is *first* at e if Z_{u→v} < Z_{v→u}. Then the U_e are independent with P(U_e > t) = (1−t)³. Since interchanging Z_{u→v} and Z_{v→u} does not change U_e, the order at e is a fair coin independent of U_e. (U_e is the first ring of the three clocks of e.) All clocks U_v, U_e are different and lie in (0,1), almost surely. The labels Y determine I and F; the labels U_v, ρ_v, U_e and the orders are independent of them.

*I is independent.* If u ∈ I_n and v ∈ I_m were adjacent, then n = m is impossible by the definition of I_n; if n < m then v ∈ A_{m−1} ⊂ A_n, but v has a neighbour in I_n.

## 1. Theorem 1

*Upper bounds.* By Proposition 3 and Theorem 2, T_7 has an FIID 4-colouring and T_10 has an FIID 5-colouring. Aut(T_d)-equivariant maps are Γ-equivariant, so χ^Γ(d) ≤ χ(d) for all Γ, and the same upper bounds hold for the approximate numbers.
*Lower bounds.* 9(2/3)^7 = 1152/2187 < 1, so 3(2/3)^{7/2} < 1; and 4(3/4)^5 = 972/1024 < 1. A colouring with fewer colours is also one with 3 (resp. 4) colours. So by the fact given as known, there is no Γ-FIID 3-colouring of T_7 and no Γ-FIID 4-colouring of T_10, not even approximate ones. An Aut(T_d)-FIID colouring is a Γ-FIID colouring for every Γ, and such Γ exist (the free product of d groups of order 2 acts simply transitively on T_d). Hence χ(7) = χ^Γ(7) = 4 and χ(10) = χ^Γ(10) = 5.
*Bernoulli shifts of Γ = F₅.* T_10 is the Cayley graph of F₅ (g is joined to gs^{±1}, s a free generator), and F₅ acts on it simply transitively by left multiplication. For a measurable c : K^Γ → [k] put φ(x)(g) = c(g^{−1}x). This is a bijection between measurable maps c and equivariant measurable maps φ : K^Γ → [k]^Γ (modulo null sets), and c(x) ≠ c(s^{−1}x) for almost all x and all s if and only if φ(x) is a proper colouring for almost all x. So the measurable chromatic number of the Schreier graph is the least k for which there is a Γ-FIID k-colouring with labels in (K,κ). If (K,κ) is not one atom, then the shifts over (K,κ) and over [0,1] are factors of each other (given as known), and a colouring composed with a factor map is a colouring. So the number is the same as for labels in [0,1], namely 5. The set of points with nontrivial stabilizer is a null set and plays no role. The argument for approximate colourings is the same. ∎

## 2. The structure of the forest F

### 2.1 One-sided processes

The *one-sided process* of (u→v) consists of the rounds 1,…,J run on V(u→v), where v is counted as a neighbour of u in every round, but v is never activated and never removed. Its sets are denoted A'_n, R'_n, I'_n. They depend only on the labels Y in V(u→v).

(2.1) *If v ∈ A_{n−1}, then A_{n−1}∩V(u→v) = A'_{n−1} and R_n∩V(u→v) = R'_n.* Proof by induction: for n = 1 this is clear. If it holds for n and v ∈ A_n, then v ∈ A_{n−1}, v is not activated in round n and is not in I_n; so I_n∩V(u→v) = I'_n, A_n∩V(u→v) = A'_n, and then R_{n+1}∩V(u→v) = R'_{n+1}, because v ∈ A_n is counted. In the same way, for a child w of u: if u ∈ A'_{n−1}(u→v), then the one-sided processes of (u→v) and of (w→u) have the same sets A'_{n−1} and R'_n in V(w→u).

Suppose u ∈ A'_{n−1}. In round n exactly one of the following *outcomes* occurs for (u→v):
(i) u ∈ R'_n and no child of u is in R'_n;  (b) u ∈ R'_n and some child of u is in R'_n;
(a) u ∉ R'_n and some child of u has outcome (i) in round n;  (s) neither u ∈ R'_n nor (a), that is, u ∈ A'_n.
(If u ∉ R'_n, a child w of u is in I'_n exactly if w has outcome (i).)

**Lemma 2.1.** p_n(i) is the probability that u ∈ A'_n and u has exactly i neighbours in A'_n∪{v}. Given u ∈ A'_{n−1}, the probabilities of u ∈ R'_n, (i), (b), (a), (s) in round n are α_n, γ_n, β_n, δ_n, σ_n. In particular P(u ∈ A'_n) = P_n = σ_1⋯σ_n.
*Proof.* Induction on n; p_0 is clear. By (2.1), u ∈ A'_{n−1} means: u was not activated in rounds < n, and no child of u had outcome (i) in a round < n. The number of neighbours of u in A'_{n−1}∪{v} is 1 plus the number of children w with w ∈ A'_{n−1}(w→u). So the event {u ∈ A'_{n−1}, the set of children in A'_{n−1} is S} is the intersection of an event in the labels of u and of one event in each branch V(w→u), and for w ∈ S this last event is {w ∈ A'_{n−1}(w→u)}. Hence, given this event, the branches of the children w ∈ S are independent, each with the law of a branch conditioned on w ∈ A'_{n−1}(w→u), and Y_{u,n} is independent of them. (2.2)
So, given w ∈ A'_{n−1}, w has i neighbours in A'_{n−1} (its parent included) with probability l_n(i), and it is then activated with probability π_n(i) = P(Y < c_n−i). This gives α_n. Its i−1 children in A'_{n−1} are activated independently with probability α_n, which gives γ_n for (i) and α_n−γ_n for (b). If w is not activated, each of these children has outcome (i) with probability γ_n; this gives σ_n for (s), and the rest δ_n for (a). Finally, u ∈ A'_n with k neighbours means: u is not activated, and of its i−1 children in A'_{n−1} exactly k−1 have outcome (s) and the others outcome (b) or (a). This is the formula for p_n(k). Summation over k gives P_n = P_{n−1}σ_n, because σ_n+β_n+δ_n = 1−γ_n. ∎

### 2.2 Classes

For a vertex v let n(v) be the round in which v leaves (v ∈ A_{n−1}∖A_n), and n(v) = ∞ if v ∈ A_J. For adjacent u, v ∈ F the *class* of (u→v) is
– a_n if n = n(u) ≤ n(v), n < ∞, and u ∉ R_n;  – b_n if n = n(u) ≤ n(v), u ∈ R_n, v ∉ R_n;  – c_n if u, v ∈ R_n;
– d_n if n = n(v) < n(u);  – L if n(u) = n(v) = ∞.
Exactly one of these cases occurs. Define events in the branch of (u→v):
 E_{a_n}: outcome (a) in round n.  E_{b_n}: outcome (b) in round n.  E_{c_n}: u ∈ R'_n.  E_L: u ∈ A'_J.
 E_{d_n}: outcome (s) in round n, and u is not put into I when the rounds n+1,…,J are continued on V(u→v), starting from A'_n, without v.
On E_κ let F_κ(u→v) ⊂ V(u→v) be the set of the vertices that are not put into I in the following run on V(u→v). For κ = L it is the one-sided process. For κ ∈ {a_n,b_n,c_n,d_n}, v is present as in the one-sided process up to the activation in round n, u is not put into I_n (this matters only for κ = c_n), and v is absent from round n+1 on.

(2.3) *If u, v ∈ F are adjacent and (u→v) has class κ, then E_κ(u→v) occurs and F∩V(u→v) = F_κ(u→v); the classes of the directed edges in V(u→v) that point towards v are given by the same run.* Indeed, let n be the index of κ. In all cases u, v ∈ A_{n−1} (or A_J), so (2.1) applies up to R_n.
– κ = a_n: u has a neighbour in I_n; it is not v ∈ F, so it is a child, and this is outcome (a).
– κ = b_n: u ∈ R_n∖I_n and v ∉ R_n, so a child of u is activated.
– κ = c_n: clear, and u ∉ I_n since v is activated.
– κ = d_n: u ∈ A_n, so u is not activated and has no child in I_n. This is outcome (s). After round n, v is absent.
In every case v ∉ I_n and u ∉ I_n, and v has no influence on V(u→v) after round n: either u has left, or v has left.

**Lemma 2.2.** (1) H_κ(y) = E[1_{E_κ(u→v)} ∏_w y_{class(w→u)}], the product over the children w of u in F_κ(u→v). In particular H_κ(1) = P(E_κ), and φ_n = P(E_{d_n})/P_n is the conditional probability of E_{d_n} given outcome (s) in round n.
(2) Let H_κ(1) > 0 and Q_κ := P(· | E_κ(u→v)). Under Q_κ, given the set of the children w of u in F_κ(u→v) and their classes λ_w, the branches of these children are independent, the branch of w has law Q_{λ_w}, and F_κ(u→v)∩V(w→u) = F_{λ_w}(w→u).
So under Q_κ the component of u in F_κ(u→v) is a multitype Galton–Watson tree with offspring generating functions Φ_λ = H_λ/H_λ(1), started from class κ.
*Proof.* (2) Let n be the round in which u leaves in the run that defines F_κ (n = ∞ if u stays). As long as u is present, a child w evolves as in its one-sided process, by (2.1). So w has a *record*, which is one of the following:
– w leaves in a round m ≤ n with outcome (a): class a_m, record event E_{a_m}(w→u);
– w leaves with outcome (b) in a round m < n, or m = n and u ∉ R_n: class b_m, record event E_{b_m}(w→u);
– m = n, u ∈ R_n and w ∈ R'_n: class c_n, record event E_{c_n}(w→u);
– m = n, u ∉ R_n and outcome (i): w ∈ I_n, so w ∉ F;
– n < ∞ and w has outcome (s) in round n: then w continues without u; it lies in F, with class d_n, exactly on E_{d_n}(w→u);
– n = ∞ and w ∈ A'_J: class L, record event E_L(w→u).
(Outcome (i) in a round m < n is impossible, since u would leave.) The event E_κ(u→v) is determined by the labels of u and by the records of the children. The branches are independent, so, given the labels of u and all records, they are independent, and the law of each is the conditional law given its record event. This proves (2).
(1) Let W_n(k) be the expectation of 1{u ∈ A'_n, k neighbours in A'_n∪{v}} times the product of y_{class(w→u)} over the children w that have left in rounds ≤ n. By (2.2) and Lemma 2.1, W_n satisfies the recursion of the statement: u is not activated, k−1 of the i−1 children present have outcome (s), and each of the other i−k contributes δ_ny_{a_n}+β_ny_{b_n} = e_n. If u leaves in round n, a child with outcome (s) contributes σ_nh_n, because it lies in F with conditional probability φ_n and has then class d_n. If u ∉ R_n, the children contribute γ_n (outcome (i), not in F) or s_n, and outcome (a) means that at least one has outcome (i): this gives H_{a_n}. If u ∈ R_n, an activated child contributes z_n, and a child that is not activated contributes m_n. (Such a child leaves if and only if it has a child with outcome (i), since u ∉ I_n.) This gives H_{b_n} (at least one activated child) and H_{c_n} (no condition). H_L is clear.
For d_n consider u ∈ A_n after v has left, with exactly i children in A_n, whose branches are independent with the law conditioned on w ∈ A'_n(w→u). Let B_n(i) be the expectation of 1{u ∈ F} times the product of y over the children in F that were present in A_n. Then B_J(i) = y_L^i. In round n, starting from i children in A_{n−1}: u is activated with probability π_n(i), and then u ∈ F if and only if some child is activated, which gives (m_n+z_n)^i−m_n^i. If u is not activated, either some child has outcome (i) and u leaves, which gives (s_n+γ_n)^i−s_n^i, or no child has outcome (i), k children stay and the others contribute e_n each. This is the recursion for B_{n−1}. Since i neighbours of u in A'_n∪{v} mean i−1 children, H_{d_n} = Σ_iW_n(i)B_n(i−1). ∎

A class κ with H_κ(1) = 0 occurs with probability 0, and in all polynomials y_κ has a factor (δ_n, β_n, α_n or φ_n) that is 0. So these classes can be removed.

## 3. The colouring process on finite pieces

Let 𝓗 be F, or the component F(u→v) of u in F∖{v} (the edge uv is not an edge of F(u→v)). Let S be a finite set of vertices of 𝓗. *The process on S in 𝓗* colours the vertices of S. At time 0 nobody is coloured. L_t(x) is the set of the colours in [q] that are not used at time t by the coloured neighbours of x in S. Only the following happens:
– *x chooses* means: if x ∈ S is uncoloured, x gets the first colour of ρ_x in its current list. Then, as long as there is an uncoloured vertex in S whose list has only one element, such a vertex gets this colour (*forced moves*).
– At time U_x, x ∈ S, the vertex x chooses.
– At time U_e, e = {x,y} an edge of 𝓗 with at least one end in S: the first end chooses, and after the forced moves the other end chooses. An end that is not in S does nothing.

**Lemma 3.1.** Before and after every action, all uncoloured vertices have lists of size ≥ 2, and the coloured vertices are properly coloured. The result of the forced moves does not depend on their order. At time 1 all of S is coloured properly.
*Proof.* At time 0 the lists have q ≥ 3 elements. Suppose the claim holds before x chooses, and let Q be the set of the vertices coloured by this choice and the forced moves after it. Q grows by adding a neighbour y of the present Q, so Q is connected. As 𝓗 has no cycles, y has exactly one neighbour in the present Q when it is added, so its list has lost exactly one colour: it had 2 elements before and has 1 now. So y gets a colour different from the colours of all its coloured neighbours. By induction on the distance to x, Q and the colours do not depend on the order. A vertex that stays uncoloured has a list of size ≥ 2 by the stopping rule. Every x ∈ S is coloured at time U_x < 1 at the latest. ∎

**Lemma 3.2.** Let x ∈ S. For every neighbour w ∈ S of x let T_w, C_w be the time and the colour at which w is coloured in the process on S∩F(w→x) in F(w→x) (or in the component of w in 𝓗∖{x}, if 𝓗 = F(u→v)), and let L^w_t be the list of w in this process at a time t < T_w. In the process on S in 𝓗, x is coloured at the time
 T = min{U_x, min_{e∋x}U_e, T*},  T* = inf{t : |[q]∖{C_w : T_w ≤ t}| ≤ 1}  (e runs over the edges of 𝓗 at x).
Its colour is the first colour of ρ_x in the set 𝓛 = [q]∖{C_w : T_w ≤ T}, with one exception: if T = U_e, e = {x,w}, w ∈ S, w is first at e and T_w > T, then the first colour of ρ_w in L^w_T is removed from 𝓛 before.
*Proof.* Before time T, x is uncoloured and no edge at x has rung. So the components of S∖{x} do not influence each other, and in the component of w the process is the process on S∩F(w→x) in F(w→x). Hence L_t(x) = [q]∖{C_w : T_w ≤ t} for t < T. So x is coloured when its own clock or the clock of an edge at x rings, or when its list is reduced to one colour, whichever comes first. (At such a time T* the list has exactly one element, since the T_w are different, almost surely.) If the clock of e = {x,w} rings, w is first and w is uncoloured, then w takes the first colour b of ρ_w in its list, and b is removed from the list of x. If only one colour remains, x gets it by a forced move; otherwise x chooses. In both cases x gets the first colour of ρ_x in what remains. ∎

*Messages.* For a directed edge (u→v) of F and n ≥ 1 let F^n(u→v) be the set of the vertices of F(u→v) at distance < n from u. Let T^n(u→v), C^n(u→v) be the time and the colour at which u is coloured in the process on F^n(u→v) in F(u→v), and L^n_t(u→v), t < T^n, its lists. For n = 0 put T^0 = ∞ (never coloured, no list). By Lemma 3.2, for n ≥ 1 (T^n,C^n)(u→v) is given by the rule of Lemma 3.2 with x = u, w running over the children of u in F, and (T_w,C_w,L^w) = (T^{n−1},C^{n−1},L^{n−1})(w→u); the edges at u are the edges to the children. (3.1)

*Colour symmetry.* If τ is a permutation of [q] and every ρ_x is replaced by τ∘ρ_x, then all colours and lists are replaced by their images under τ, and no time changes. The law of the labels is invariant under this. (3.2)

## 4. The map G; claim (a)

**Lemma 4.1.** Let κ ∈ K, x ∈ [0,1]^K, 0 ≤ t < 1. Take a vertex u with children of random classes λ_1,…,λ_m according to Φ_κ. Independently of each other, the child i is "coloured" with probability 1−x_{λ_i}, and then its colour is uniform on [q]. Let N be the number of the colours in [q] that are not used by the children. Independently of all this, let U_u and U_1,…,U_m be the clocks of u and of the edges to the children. Then G_κ(x,t) = P(U_u > t, U_1 > t, …, U_m > t, N ≥ 2).
*Proof.* Σ_{j≥0}(−1)^jbinom(N,j) = 1{N = 0} and Σ_{j≥0}(−1)^jj·binom(N,j) = −1{N = 1}, so Σ_{j≥2}(−1)^j(j−1)binom(N,j) = 1−1{N = 0}−1{N = 1} = 1{N ≥ 2}. Given the classes, a fixed set of j colours is not used by any child with probability ∏_i(1−(j/q)(1−x_{λ_i})), so E[binom(N,j)] = binom(q,j)∏_i(1−(j/q)(1−x_{λ_i})). Multiply by P(U_u > t, all U_i > t) = (1−t)r^m and take the expectation over the classes: r^m∏_i(1−(j/q)(1−x_{λ_i})) = ∏_iy^{(j)}_{λ_i} has expectation Φ_κ(y^{(j)}). ∎

So G_κ(x,t) ∈ [0,1]. It is nondecreasing in x (if fewer children are coloured, N does not decrease) and nonincreasing in t. Put x^{(0)}(t) = (1,…,1), x^{(n)}(t) = G(x^{(n−1)}(t),t). These vectors decrease in n; the limit x(t) is a solution by continuity; and if x' ∈ [0,1]^K is any solution, then x' = G^n(x',t) ≤ x^{(n)}(t) for all n, so x' ≤ x(t). This proves (a), and x(t) is nonincreasing in t. ∎

(4.1) *Derivative.* For a fixed list of classes, P(N ≥ 2) is an affine function of x_{λ_i} for each child i, with slope (2/q)P(N_i = 2), where N_i is the number of the colours that are not used by the other children. (If N_i ≥ 3 or N_i ≤ 1, child i does not matter; if N_i = 2, colouring child i uniformly destroys {N ≥ 2} with probability 2/q.) So ∂G_κ/∂x_λ(x,t) is the expectation of Σ_{i: λ_i=λ}(1−t)r^m(2/q)P(N_i = 2 | classes). In particular it is ≥ 0.

**Lemma 4.2.** Q_κ(T^n(u→v) > t) = x^{(n)}_κ(t) for n ≥ 0, 0 ≤ t < 1. Given T^n(u→v) < ∞, C^n(u→v) is uniform on [q].
*Proof.* The second claim is (3.2). For n = 0 the first is trivial. By (3.1), T^n(u→v) > t if and only if U_u > t, U_e > t for the edges to the children, and at least 2 colours are not in {C_w : T_w ≤ t}, where (T_w,C_w) = (T^{n−1},C^{n−1})(w→u). By Lemma 2.2, given the classes of the children the pairs (T_w,C_w) are independent, P(T_w ≤ t) = 1−x^{(n−1)}_{λ_w}(t), and the colours are uniform and independent of the times. So Lemma 4.1 applies. ∎

## 5. Consequences of condition (C)

From now on (C) is assumed for all t ∈ [0,1). M(t) := (∂G_κ/∂x_λ(x(t),t)) is a matrix with entries ≥ 0. DG(z,t) denotes the matrix of the derivatives at (z,t).

**Lemma 5.1.** x(t) is continuous on [0,1).
*Proof.* x(t) is nonincreasing, and as an infimum of the continuous functions x^{(n)} it is upper semicontinuous; so it is continuous from the left. Let t_0 ∈ [0,1), a = x(t_0), and let v be the vector of (C) at t_0. By continuity of DG there are θ < 1 and η > 0 such that DG(z,t)v ≤ θv if z ∈ [0,1]^K, |z−a|_∞ ≤ η, t_0 ≤ t ≤ t_0+η. Let s > 0 be so small that s|v|_∞ ≤ η, and let t > t_0 be so close to t_0 that G(a,t) ≥ a−(1−θ)sv. Let 𝓑 = {z ∈ [0,1]^K : a−sv ≤ z ≤ a}. For z ∈ 𝓑 we have G(z,t) ≤ G(a,t_0) = a, and by the mean value theorem on the segment from z to a, G(a,t)−G(z,t) ≤ θsv, so G(z,t) ≥ a−sv. So G(·,t) maps 𝓑 into itself, the iterates of a decrease, and their limit is a solution in 𝓑. Hence x(t) ≥ a−sv. ∎

Fix ε ∈ (0,1) and put J_ε = [0,1−ε]. By (C) the spectral radius of M(t) is < 1. So v(t) := (I−M(t))^{−1}(1,…,1)^T = Σ_{k≥0}M(t)^k(1,…,1)^T exists; it is continuous on J_ε by Lemma 5.1, v(t) ≥ 1, and M(t)v(t) = v(t)−1 ≤ (1−1/v_max)v(t), where v_max is the maximum of the components of v on J_ε. The matrix DG is uniformly continuous on [0,1]^K×J_ε. So there are θ < 1 and η > 0 with DG(z,t)v(t) ≤ θv(t) whenever t ∈ J_ε, z ∈ [0,1]^K and |z−x(t)|_∞ ≤ η. By Dini's theorem x^{(n)} → x uniformly on J_ε. So there is n_0 with
 DG(x^{(n)}(t),t)v(t) ≤ θv(t) for all n ≥ n_0, t ∈ J_ε.  (5.1)
Let |f|_t := max_κ|f_κ|/v_κ(t). (5.1) says that DG(x^{(n)}(t),t) has norm ≤ θ for |·|_t.

**Lemma 5.2.** Let f^{(n)}_κ(t) = −(d/dt)x^{(n)}_κ(t) ≥ 0, the density of T^n(u→v) on [0,1) under Q_κ. There is C_ε with f^{(n)}_κ(t) ≤ C_ε for all n, κ and t ∈ J_ε.
*Proof.* x^{(n)} is a polynomial in t, and f^{(n)}(t) = DG(x^{(n−1)}(t),t)f^{(n−1)}(t)−∂_tG(x^{(n−1)}(t),t). The last term is bounded, so |f^{(n)}(t)|_t ≤ θ|f^{(n−1)}(t)|_t+C for n > n_0. The finitely many functions with n ≤ n_0 are bounded. ∎

## 6. The messages stabilize

**Proposition 6.1.** For every κ, Q_κ-almost surely the pair (T^n,C^n)(u→v) does not depend on n for all large n.
*Proof.* Call (u→v) *bad at level n* if (T^n,C^n)(u→v) ≠ (T^{n+1},C^{n+1})(u→v). Put ϑ_n(u→v) = min(T^n,T^{n+1}) in this case, and ϑ_n = ∞ otherwise. At a time s < ϑ_n, u is either uncoloured at both levels, or it has the same colour at both levels.
For j ∈ {0,1} let D^n_{κ,j} be the density on [0,1) of the measure Q_κ(T^{n+j}(u→v) ∈ dt, (u→v) is bad at level n). It exists and is ≤ f^{(n+j)}_κ. (For T^0 = ∞ it is 0.) Put D^n_κ = D^n_{κ,0}+D^n_{κ,1} and D̄^n = max_κD^n_κ. Then Q_κ(ϑ_n(u→v) < t) ≤ ∫_0^tD^n_κ(s)ds.

*Claim.* For n ≥ 1, t ∈ J_ε (almost every t) and j ∈ {0,1},
 D^{n+1}_{κ,j}(t) ≤ Σ_λ∂G_κ/∂x_λ(x^{(n+j)}(t),t)·D^n_{λ,j}(t) + C'_ε∫_0^t(D̄^n(s)+D̄^{n−1}(s))ds.  (6.1)

Let u have class κ. We compare u at the levels n+1 and n+2, so its children at the levels n and n+1, and the children of these at the levels n−1 and n. System j means: level n+1+j for u, n+j for its children. Suppose that u is coloured in system j at time t and is bad at level n+1. By (3.1) one of the following holds.
(A) *A clock at u rings at time t* (U_u or U_e for an edge e to a child). For a child w let ϑ'_w be the minimum of ϑ_n(w→u) and of ϑ_{n−1}(z→w) over the children z of w. Suppose ϑ'_w ≥ t for all children w. Then at all times s < t the children have the same states in both systems (uncoloured, or the same colour), and an uncoloured child w has the same list in both systems, since this list is determined by the states of its children z. So u has the same list and the same state in both systems before t, and at time t it gets the same colour in both, by Lemma 3.2. This contradicts badness. So ϑ'_w < t for some child w. The clocks at u are independent of the branches of the children, and the sum of their densities is ≤ 1+3(d−1). So the contribution of (A) to D^{n+1}_{κ,j}(t) is at most 3d·Σ_wP(ϑ'_w < t) ≤ 3d·d·(∫_0^tD̄^n+d∫_0^tD̄^{n−1}).
(B) *No clock at u rings up to time t, and a child w is coloured in system j at time t*; before t the list of u in system j has exactly two colours, and C_w is one of them. Almost surely only one child is coloured at time t.
 (B1) *w is bad at level n.* The times of badness and coloured states are independent for different children. Badness and the times are invariant under the colour symmetry (3.2); so, given that w is bad and T^{n+j}(w→u) = t, the colour C_w is uniform on [q], and it is independent of the other children. For a given list of classes, the density of this case is therefore at most Σ_iD^n_{λ_i,j}(t)·(1−t)r^m·P(N_i = 2)·(2/q), where N_i is the number of the colours that are not used at time t by the children other than i in system j. These children are coloured by time t independently with the probabilities 1−x^{(n+j)}_λ(t), with uniform colours. By (4.1) the expectation over the classes is the first term of (6.1).
 (B2) *w is not bad at level n.* Then w is coloured at time t in both systems with the same colour. If ϑ_n(w'→u) ≥ t for all the other children w', then u has the same lists in both systems before t. As no clock at u rings up to time t, u is uncoloured in both systems before t, and it gets the same forced colour at time t in both. This contradicts badness. So ϑ_n(w'→u) < t for some w' ≠ w. By independence the density of this case is ≤ Σ_{i≠l}f^{(n+j)}_{λ_i}(t)∫_0^tD̄^n ≤ d²C_ε∫_0^tD̄^n.
This proves the claim.

*Summation.* Let g_n(t) = |D^n_{·,0}(t)|_t+|D^n_{·,1}(t)|_t. Then D̄^n ≤ v_max g_n and g_n ≤ 2C_ε on J_ε. By (6.1) and (5.1), for n ≥ max(n_0,1),
 g_{n+1}(t) ≤ θg_n(t)+C''_ε∫_0^t(g_n(s)+g_{n−1}(s))ds.
Put S_N = Σ_{n=n_1}^Ng_n with n_1 = max(n_0,1)+1. Summing over n gives S_N(t) ≤ C+θS_N(t)+2C''_ε∫_0^tS_N(s)ds, with C independent of N. By Gronwall's inequality S_N(t) ≤ C/(1−θ)·exp(2C''_ε/(1−θ)). So Σ_ng_n is bounded on J_ε, and Σ_nQ_κ(ϑ_n(u→v) ≤ 1−ε) ≤ Σ_n∫_0^{1−ε}D^n_κ(t)dt < ∞.
By the Borel–Cantelli lemma, for ε = 1/k, k = 2, 3, …, almost surely only finitely many n have ϑ_n(u→v) ≤ 1−1/k. For n ≥ 1, T^n(u→v) ≤ U_u < 1. Choose k with U_u ≤ 1−1/k. If (u→v) is bad at level n ≥ 1, then ϑ_n(u→v) ≤ U_u ≤ 1−1/k. So this happens only for finitely many n. ∎

## 7. End of the proof of Theorem 2(b)

By (2.3), for adjacent vertices u, v of T_d the event {u, v ∈ F, class κ, the messages (T^n,C^n)(u→v) do not stabilize} is contained in the event that E_κ(u→v) occurs and the messages computed from F_κ(u→v) do not stabilize. This has probability 0 by Proposition 6.1. So almost surely (T^n,C^n)(u→v) is constant for large n, simultaneously for all directed edges of F. Then the lists L^n(u→v) are also constant for large n, since they are determined by (T^{n−1},C^{n−1})(w→u) for the finitely many children w. Denote the limits by T^∞, C^∞, L^∞.
For u ∈ F let c(u) be the colour that Lemma 3.2 gives for x = u in 𝓗 = F, when (T_w,C_w,L^w) = (T^∞,C^∞,L^∞)(w→u) for all neighbours w of u in F.
*c is a proper colouring of F.* Let u, v ∈ F be adjacent, n ≥ 1, S_n = F^n(u→v)∪F^n(v→u). This is a finite set that contains u and v. The process on S_n in F colours u and v differently, by Lemma 3.1. By Lemma 3.2 with x = u, the colour of u in this process is computed from the messages (w→u) at level n−1 for w ≠ v, and from (v→u) at level n. For large n all these messages are equal to their limits, so the colour of u is c(u). In the same way the colour of v is c(v) for large n. So c(u) ≠ c(v).
*Measurability and equivariance.* F and the processes on the sets F^n(u→v) are functions of finitely many labels, and all definitions are natural (they use only the tree and the labels). So the set of labellings where all the above limits exist is measurable, Aut(T_d)-invariant and has probability one, and the map to c is measurable and equivariant.
Giving the colour q+1 to the independent set I yields an FIID (q+1)-colouring of T_d. ∎

*Remark.* The special clocks play no role: the proof works for every continuous choice of the laws of the clocks (P(U_v > t) and P(U_e > t) with bounded densities on compact parts of [0,1)), with the corresponding map G.

## 8. Proposition 3

(to be completed)
