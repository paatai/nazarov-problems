Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): scalar pointwise sparse domination implies convex body domination

Level 1: only the hypotheses and the claimed conclusions were used. Files read: the common rules, the statements file, the
paragraph "Blind reconstructor" of `targets/ROLES.md`. A first version with complete proofs was saved on 21 December 2026 at 19:37 PT,
before any literature search. This version simplifies Section 2 and adds Sections 4 to 6.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Proposition 2 | **VALID**, complete proof (also for non-dyadic W ⊂ P, and with ℝ^N in place of 3P) | Section 2 |
| Theorem 1 | **VALID**, complete proof, same J lattices, C′ = c(C, η, N, J)·d², η′ = ½·18^{-N} | Section 3 |
| Corrections to the statements | none; Section 1 only fixes conventions | Section 1 |
| Not trivially true, not false | Proposition 2 fails without (sub)linearity; families for the components of f do not prove Theorem 1 | Section 4 |
| Literature | neither claim found in the sources checked; one excluded preprint was not opened, so no novelty statement | Section 5 |

**Route.** (a) Take bad cubes W_i with disjoint 3W_i. Cut g into the pieces g1_{3W_i} and the rest. If A and A* are complementary sets of
pieces, both without the piece i, then g_A + g_{A*} = g1_{3P∖3W_i}. So |Tg_A| > λ/2 or |Tg_{A*}| > λ/2 at a bad point of W_i. By counting, ONE
set A works for a quarter of the total mass Σ|W_i|. The scalar hypothesis for the ONE function g_A gives ONE collection of sparse families. As
g_A = 0 on 3W_i, the sparse operator sees only cubes larger than W_i, so it is large on a set of measure ≥ |W_i|, not only at the bad point. Its
weak type (1,1) finishes the proof. (b) With the weak type (1,1) of T and M_{T,P}, run a stopping time argument in coordinates adapted to
the convex body ⟨⟨f⟩⟩_{3P}.

## 1. Conventions and elementary lemmas

Cubes are half-open, Q = ∏[a_k, a_k+ℓ), ℓ = ℓ(Q), and tQ is the concentric cube of side tℓ(Q). D(P) is the family of dyadic subcubes of P,
including P. "W ⊂ P dyadic" means W ∈ D(P). ⟨h⟩_Q = |Q|^{-1}∫_Q h. As we may, we assume C > 0. (With closed cubes nothing changes up to null
sets.) Of the lattices D_j only the following standard facts are used.

(i) Two cubes of D_j are disjoint or one contains the other.
(ii) There is ℓ_j > 0 such that all side lengths in D_j have the form 2^m ℓ_j, m ∈ ℤ, and for each m the cubes of D_j of side 2^m ℓ_j
form a partition of ℝ^N. (So every Q ∈ D_j has a parent in D_j, of measure 2^N|Q|.)

Linearity means T(αg+βh) = αTg+βTh almost everywhere. For f = (f_1,…,f_d) put Tf := (T⊗I_d)f = (Tf_1,…,Tf_d). Thus T(gv) = (Tg)v for
scalar g ∈ L^∞_c and v ∈ 𝔽^d. A set K ⊂ 𝔽^d is circled if cK ⊂ K for all c ∈ 𝔽 with |c| ≤ 1. The body ⟨⟨f⟩⟩_Q is compact and convex, because it is
the image of the weak-* compact convex unit ball of L^∞(Q) under the weak-* continuous map φ ↦ ⟨φf⟩_Q, and it is clearly circled. A
countable Minkowski sum ΣK_n of such sets is the set of absolutely convergent sums Σv_n, v_n ∈ K_n. It contains all finite partial
sums, because 0 ∈ K_n. The memberships proved below are memberships in finite partial sums.

**Lemma 1.** Let W, Q be cubes and y ∈ W ∩ Q. (a) If ℓ(Q) ≤ ℓ(W), then Q ⊂ 3W. (b) If ℓ(Q) ≥ ℓ(W), then |Q ∩ 3W| ≥ |W|.

Proof. Let W = ∏[a_k, a_k+ℓ). Then (y_k−ℓ, y_k+ℓ) ⊂ [a_k−ℓ, a_k+2ℓ), so V = ∏(y_k−ℓ, y_k+ℓ) is contained in 3W. (a) If z ∈ Q, then
|z_k−y_k| < ℓ(Q) ≤ ℓ, so z ∈ V. (b) The k-th side of Q is [b_k, b_k+ℓ(Q)) ∋ y_k. It meets (y_k−ℓ, y_k+ℓ) in length
min(y_k−b_k, ℓ) + min(b_k+ℓ(Q)−y_k, ℓ) ≥ min(ℓ(Q), ℓ) = ℓ. Multiply over k. ∎

**Lemma 2 (sparse operators are of weak type (1,1)).** Let S be an η-sparse family in one of the lattices D = D_j and 0 ≤ h ∈ L^1(ℝ^N).
Then |{A_S h > λ}| ≤ (w/λ)‖h‖_1 for all λ > 0, with w = w(N, η) = (1+2^{N+4})/η.

Proof. Let M_D u(x) = sup_{x∈Q∈D}⟨|u|⟩_Q. First, ‖M_D u‖_2 ≤ 2‖u‖_2. By monotone convergence it is enough to take u ≥ 0 bounded with compact
support. For t > 0 the set {M_D u > t} is the union of the maximal cubes R ∈ D with ⟨u⟩_R > t. They exist since |R| < ‖u‖_1/t, and they are
disjoint. So t|{M_D u > t}| ≤ ∫_{{M_D u>t}} u. Hence ‖M_D u‖_2² = ∫_0^∞ 2t|{M_D u>t}|dt ≤ 2∫u·M_D u ≤ 2‖u‖_2‖M_D u‖_2, and ‖M_D u‖_2 is finite since
M_D u ≤ ‖u‖_∞ and |{M_D u > t}| ≤ ‖u‖_1/t.

Put κ = ηλ. Let R_k be the maximal cubes R ∈ D with ⟨h⟩_R > κ. As above they exist and are disjoint, and Ω = ∪R_k has
|Ω| ≤ ‖h‖_1/κ = ‖h‖_1/(ηλ). Let h̃ = h outside Ω and h̃ = ⟨h⟩_{R_k} on R_k. Then ‖h̃‖_1 = ‖h‖_1. By maximality the parent of R_k has average
≤ κ, so ⟨h⟩_{R_k} ≤ 2^N κ. By Lebesgue's differentiation theorem h ≤ κ a.e. outside Ω. So h̃ ≤ 2^N κ a.e. If x ∉ Ω and x ∈ Q ∈ D, then Q is
contained in no R_k, so by (i) each R_k is contained in Q or disjoint from Q, and ⟨h⟩_Q = ⟨h̃⟩_Q. Hence A_S h = A_S h̃ outside Ω. For 0 ≤ u ∈ L²

    ∫ (A_S h̃) u = Σ_{Q∈S} ⟨h̃⟩_Q ⟨u⟩_Q |Q| ≤ η^{-1} Σ_{Q∈S} ∫_{E_Q} (M_D h̃)(M_D u) ≤ η^{-1} ∫ (M_D h̃)(M_D u) ≤ 4η^{-1} ‖h̃‖_2 ‖u‖_2.

So ‖A_S h̃‖_2² ≤ 16η^{-2}‖h̃‖_2² ≤ 16η^{-2}·2^N κ·‖h‖_1, and |{x ∉ Ω : A_S h > λ}| ≤ λ^{-2}·16η^{-2}·2^N·ηλ·‖h‖_1 = 2^{N+4}‖h‖_1/(ηλ). ∎

**Corollary 3.** Under the hypothesis, |{|Tg| > λ}| ≤ (C_1/λ)‖g‖_1 for all g ∈ L^∞_c and λ > 0, with C_1 = CJ²w.

Proof. If |Tg| > λ at a point where the sparse bound holds, then A_{S_j}|g| > λ/(CJ) for some j. Apply Lemma 2 to each j. ∎

## 2. Proof of Proposition 2

**Proposition 2′.** Assume the hypothesis. Let G ⊂ ℝ^N be measurable, g ∈ L^∞_c, λ > 0, and let 𝒲 be a finite family of cubes W with
3W ⊂ G and ess sup_{y∈W} |T(g1_{G∖3W})(y)| > λ. Then |∪_{W∈𝒲} W| ≤ (C″/λ)∫_G |g|, where C″ = 8·9^N C J² w.

Proposition 2 is the case G = 3P. Indeed W ⊂ P implies 3W ⊂ 3P, and {x ∈ P : M_{T,P}g(x) > λ} is the union of the countably many
W ∈ D(P) with ess sup_W |T(g1_{3P∖3W})| > λ. Exhaust this countable family by finite ones. (The cubes W in Proposition 2′ are arbitrary. So the
result does not depend on the meaning of "dyadic", for instance W ∈ ∪D_j, W ⊂ P, is also covered.)

Proof. *Step 1 (selection).* Go through 𝒲 in the order of decreasing side length and select W whenever 3W is disjoint from 3W′ for all
previously selected W′. We get W_1, …, W_n with 3W_i pairwise disjoint, and for each W ∈ 𝒲 there is i with 3W ∩ 3W_i ≠ ∅ and
ℓ(W) ≤ ℓ(W_i). By Lemma 1(a), applied to the cubes 3W_i and 3W, W ⊂ 3W ⊂ 9W_i. So |∪𝒲| ≤ 9^N Σ_i |W_i|.

*Step 2 (one good set of pieces).* Put U_i = 3W_i for i = 1, …, n and U_0 = G∖∪_{i≥1}U_i. These n+1 sets form a partition of G. For
A ⊂ {0, 1, …, n} let g_A = Σ_{k∈A} g1_{U_k} ∈ L^∞_c. Fix a null set Z such that at every point outside Z, for all these finitely many A and B,

    |T g_A| ≤ C Σ_j A_{S_j(g_A)}|g_A|,    and    |T(g_A + g_B)| ≤ |T g_A| + |T g_B|  if A ∩ B = ∅.      (1)

The second relation holds a.e. because T is linear. This is the only use of linearity in this section. For each i ≥ 1 choose a point
y_i ∈ W_i∖Z with |T(g1_{G∖3W_i})(y_i)| > λ.

Call A *good for i* if i ∉ A and |T g_A(y_i)| > λ/2. For i ∉ A put A* = {0, …, n}∖(A ∪ {i}). Then g_A + g_{A*} = g1_{G∖3W_i}, so by (1) at least one of
A, A* is good for i. The map A ↦ A* is an involution without fixed points of the 2^n sets A with i ∉ A. So at least 2^{n-1} sets, a quarter of all
2^{n+1} sets, are good for i. Therefore

    Σ_A Σ_{i : A good for i} |W_i| = Σ_i |W_i|·#{A : A good for i} ≥ ¼·2^{n+1}·Σ_i |W_i|,

and there is one set A, fixed from now on, such that I = {i ≥ 1 : A is good for i} satisfies Σ_{i∈I} |W_i| ≥ ¼ Σ_{i=1}^n |W_i|.

*Step 3 (one collection of sparse families).* Let h = |g_A|, S_j = S_j(g_A), μ = λ/(2CJ). Let i ∈ I. Since λ/2 < |T g_A(y_i)| ≤ C Σ_j A_{S_j}h(y_i), there
is j = j(i) with A_{S_j}h(y_i) > μ. As i ∉ A, h = 0 on 3W_i. By Lemma 1(a) a cube Q ∋ y_i with ℓ(Q) ≤ ℓ(W_i) lies in 3W_i, so only cubes Q ∈ S_j
with y_i ∈ Q and ℓ(Q) > ℓ(W_i) contribute to A_{S_j}h(y_i). There is at least one such cube. Let Q_i be the smallest one (it exists by (ii)).
By (i) all the others contain Q_i. Hence A_{S_j}h ≥ A_{S_j}h(y_i) > μ on the whole cube Q_i, and Lemma 1(b) gives
|{A_{S_j}h > μ} ∩ 3W_i| ≥ |Q_i ∩ 3W_i| ≥ |W_i|. The sets 3W_i are disjoint, so by Lemma 2

    Σ_{i∈I} |W_i| ≤ Σ_{j=1}^J |{A_{S_j}h > μ}| ≤ J (w/μ) ‖h‖_1 ≤ (2CJ²w/λ) ∫_G |g|.

Together, |∪𝒲| ≤ 9^N·4·(2CJ²w/λ)∫_G|g|. ∎

**Remarks (not needed for the claims).** (a) Only |T(u+v)| ≤ |Tu|+|Tv| a.e. was used, so Propositions 2 and 2′ hold for subadditive T. (b) The
proof is the same with αW, α ≥ 3, in place of 3W; then 9^N becomes (3α)^N. (c) For G = ℝ^N one gets the weak type (1,1) on L^∞_c of the full grand
maximal truncated operator M_T g(x) = sup_{W∋x} ess sup_W |T(g1_{ℝ^N∖3W})|, W any cube. Indeed, by Lindelöf's theorem the union of the interiors of
the bad cubes is a countable union, so its measure is at most (C″/λ)‖g‖_1. The rest E of the union of the bad cubes is a null set by the density
theorem: a point of E lies in a bad cube W, and int W, which is disjoint from E, fills at least the proportion 2^{-N} of all small cubes centred
at this point. (d) *Second proof of Steps 2 and 3.* Average |T(g1_{G∖3W_i})(y_i)| ≤ |Tg_A(y_i)|+|Tg_{A*}(y_i)| over the sets A with i ∉ A. This gives the bound
4C Σ_j Σ_{Q∈D_j, Q∋y_i, ℓ(Q)>ℓ(W_i)} a_Q^j ⟨|g|1_G⟩_Q, where a_Q^j is the proportion of the 2^{n+1} sets A with Q ∈ S_j(g_A). Since each S_j(g_A) is
η-sparse, Σ_{Q⊂R} a_Q^j|Q| ≤ η^{-1}|R| for R ∈ D_j. So Σ_Q a_Q^j⟨·⟩_Q1_Q is of weak type (1,1), by the proof of Lemma 2 with Carleson's embedding theorem
in place of the sets E_Q, and one finishes as in Step 3.

## 3. Proof of Theorem 1

**Lemma 4 (Auerbach basis).** Let K ⊂ 𝔽^d be compact, convex, circled, V = span K, m = dim V ≥ 1. There is a basis e_1, …, e_m of V with
e_i ∈ K and {Σc_i e_i : Σ|c_i| ≤ 1} ⊂ K ⊂ {Σc_i e_i : max|c_i| ≤ 1}.

Proof. Identify V with 𝔽^m and let (e_1,…,e_m) maximize |det(v_1,…,v_m)| over K^m. The maximum is positive since K spans V. If
v = Σc_k e_k ∈ K, then replacing e_i by v multiplies the determinant by c_i, so |c_i| ≤ 1. The first inclusion holds because K is convex and
circled. ∎

**Lemma 5 (one step).** Let f ∈ L^∞_c(ℝ^N; 𝔽^d), P a cube, Λ = 2^{N+2}3^N (C_1+C″) d². There are disjoint P_k ∈ D(P)∖{P} with
Σ|P_k| ≤ ½|P| and, for a.e. x ∈ P,

    T(f1_{3P})(x) ∈ Λ⟨⟨f⟩⟩_{3P} + Σ_k 1_{P_k}(x) T(f1_{3P_k})(x).

Proof. Let K = ⟨⟨f⟩⟩_{3P}, V = span K, m = dim V ≤ d. If ψ is a linear functional on 𝔽^d vanishing on V, choose φ with |φ| ≤ 1 and
φψ(f) = |ψ(f)|. Then 0 = ψ(⟨φf⟩_{3P}) = ⟨|ψ(f)|⟩_{3P}. Applying this to finitely many ψ which define V, we get f(y) ∈ V for a.e. y ∈ 3P. If m = 0,
then f1_{3P} = 0 a.e., T(f1_{3P}) = 0 a.e., and we take no P_k. Let m ≥ 1 and take e_1,…,e_m from Lemma 4. Then f1_{3P} = Σ_{i≤m} f_i e_i with
scalar f_i ∈ L^∞_c supported in 3P. Choosing φ with |φ| ≤ 1 and φf_i = |f_i| we see that the i-th coordinate of ⟨φf⟩_{3P} ∈ K is ⟨|f_i|⟩_{3P}. So
⟨|f_i|⟩_{3P} ≤ 1 by Lemma 4.

Let Λ_0 = Λ/d and E = {x ∈ P : |Tf_i(x)| > Λ_0 or M_{T,P}f_i(x) > Λ_0 for some i ≤ m}. By Corollary 3 and Proposition 2

    |E| ≤ Σ_{i≤m} (C_1+C″)Λ_0^{-1} ∫_{3P}|f_i| ≤ d(C_1+C″)3^N|P|/Λ_0 = 2^{-N-2}|P|.

Let P_k be the maximal cubes Q ∈ D(P) with |Q∩E| > 2^{-N-1}|Q|. P itself does not have this property. So the parent of P_k in D(P) fails
it, and |P_k∩E| ≤ 2^{-N-1}·2^N|P_k| = ½|P_k|. Further Σ|P_k| ≤ 2^{N+1}|E| ≤ ½|P|, and a.e. point of E lies in ∪P_k by Lebesgue's theorem.

For a.e. x ∈ P∖∪P_k we have x ∉ E, so |Tf_i(x)| ≤ Λ_0 for all i, and T(f1_{3P})(x) = ΣTf_i(x)e_i ∈ mΛ_0 K ⊂ ΛK by Lemma 4. For each k the
set P_k∖E is not empty. Let z be one of its points. Then for each i, ess sup_{y∈P_k}|T(f_i1_{3P∖3P_k})(y)| ≤ M_{T,P}f_i(z) ≤ Λ_0. As before
T(f1_{3P∖3P_k})(y) ∈ ΛK for a.e. y ∈ P_k. Since 3P_k ⊂ 3P, T(f1_{3P}) = T(f1_{3P∖3P_k}) + T(f1_{3P_k}) a.e. ∎

**Iteration.** Fix f and a cube R. Let F_0 = {R}, and let F_{m+1} consist of all cubes Q_k obtained from Lemma 5 for P = Q, Q ∈ F_m. Each F_m is a
disjoint family and |∪F_m| ≤ 2^{-m}|R|. Put F(R) = ∪_m F_m ⊂ D(R) and E_Q = Q∖∪_k Q_k for Q ∈ F(R). Then |E_Q| ≥ ½|Q|. For Q ∈ F_m we have
E_Q = Q∖∪F_{m+1}, so the sets E_Q, Q ∈ F(R), are disjoint. For a.e. x ∈ R the cubes of F(R) containing x form a finite chain
R = Q^0 ⊋ Q^1 ⊋ … ⊋ Q^M, Q^m ∈ F_m. Apply Lemma 5 successively to Q^0, …, Q^M at the point x:

    T(f1_{3R})(x) ∈ Λ Σ_{Q∈F(R), Q∋x} ⟨⟨f⟩⟩_{3Q}    for a.e. x ∈ R (finite sum).      (2)

**From R to ℝ^N.** Let P_0 be a cube containing the support of f. Let 𝓡 consist of P_0 and of the cubes 3^kP_0 + 3^kℓ(P_0)v,
v ∈ {−1,0,1}^N∖{0}, k = 0, 1, 2, … This is a partition of ℝ^N, because 3^{k+1}P_0 is the disjoint union of the cubes 3^kP_0 + 3^kℓ(P_0)v,
v ∈ {−1,0,1}^N. Also P_0 ⊂ 3^kP_0 ⊂ 3R for R = 3^kP_0 + 3^kℓ(P_0)v. So Tf = T(f1_{3R}) a.e. on each R ∈ 𝓡. Let F = ∪_{R∈𝓡}F(R). By (2)

    Tf(x) ∈ Λ Σ_{Q∈F, Q∋x} ⟨⟨f⟩⟩_{3Q}    for a.e. x ∈ ℝ^N (finite sum),      (3)

and the sets E_Q ⊂ Q, Q ∈ F, are disjoint with |E_Q| ≥ ½|Q|.

**From 3Q to the lattices D_j.** For Q ∈ F choose j(Q) and Q̃ ∈ D_{j(Q)} with 3Q ⊂ Q̃ and ℓ(Q̃) ≤ 6ℓ(3Q) = 18ℓ(Q). Extending φ by 0 we get
⟨⟨f⟩⟩_{3Q} ⊂ (|Q̃|/|3Q|)⟨⟨f⟩⟩_{Q̃} ⊂ 6^N⟨⟨f⟩⟩_{Q̃}. Let S′_j = {Q̃ : Q ∈ F, j(Q) = j} ⊂ D_j.

*Multiplicity.* Let S ∈ S′_j and x ∈ S. The cubes Q ∈ F with x ∈ Q, j(Q) = j and Q̃ = S all belong to D(R) for the only R ∈ 𝓡 that contains x,
there is at most one of them for each side length 2^{-m}ℓ(R), and ℓ(S)/18 ≤ ℓ(Q) ≤ ℓ(S)/3. As 6 < 2³, there are at most 3 of them. With (3) and
sK + tK = (s+t)K for convex K, for a.e. x

    Tf(x) ∈ 3·6^N Λ Σ_{j=1}^J L_{S′_j} f(x).

*Sparseness.* For S ∈ S′_j choose one Q(S) ∈ F with j(Q(S)) = j and Q̃(S) = S. Different S give different Q(S). So the sets E′_S = E_{Q(S)} ⊂ S are
disjoint, and |E′_S| ≥ ½|Q(S)| ≥ ½·18^{-N}|S|. Theorem 1 holds with C′ = 3·6^N Λ and η′ = ½·18^{-N}. ∎

Section 3 uses about T only its linearity and the two weak type bounds of Corollary 3 and Proposition 2.

## 4. Tests: special cases, non-triviality, role of the hypotheses

1. *d = 1.* Here ⟨⟨f⟩⟩_Q = {z ∈ 𝔽 : |z| ≤ ⟨|f|⟩_Q}, so Theorem 1 for d = 1 is the hypothesis itself.
2. *Dual form.* max{|θ·v| : v ∈ ⟨⟨f⟩⟩_Q} = ⟨|θ·f|⟩_Q. By Hahn–Banach, Theorem 1 says: for a.e. x and ALL θ ∈ 𝔽^d simultaneously
   |T(θ·f)(x)| ≤ C′ Σ_j A_{S′_j}|θ·f|(x). So one choice of sparse families serves the whole d-dimensional space spanned by f_1, …, f_d, while the
   hypothesis gives a choice for each single function.
3. *The families of the components are not enough.* Let N = 1, T = Id, u = 1_{[0,1)}, v = 1_A with A ⊂ [0,1), 0 < |A| small, f = (u, u+δv), 0 < δ ≤ 1. Take
   Q_0 ∈ ∪D_j with [0,1) ⊂ Q_0, ℓ(Q_0) ≤ 6. The family {Q_0} is admissible for both components (constant 12). But for θ = (−1, 1) we have
   θ·f = δv, which is δ on A, while A_{{Q_0}}(δv) ≤ δ|A|. The quotient is at least 1/|A|. So Theorem 1 needs a new choice of the families.
4. *T = Id or Tg = bg with b ∈ L^∞.* Then M_{T,P} = 0, because g1_{3P∖3W} = 0 on W, and T is of weak type (1,1). Section 3 proves the domination
   for these T, so they satisfy the hypothesis and the conclusion. This includes the elementary fact f(x) ∈ C′Σ_j L_{S′_j}f(x).
5. *Degenerate bodies.* f may take values in a proper subspace on 3P, or vanish there. This is the case m < d in Lemma 5.
6. *Proposition 2 is false without subadditivity.* Let N = 1, [0,1) ∈ D_1. For W ∈ D([0,1)) with ℓ(W) = 2^{-m}, m ≥ 2, let g_W = 1_{[0,1)∖3W}. The set
   3W ∩ [0,1) is an interval of length 3·2^{-m} with middle third W, or an interval of length 2·2^{-m} at an end point of [0,1) with outer half W. So it
   determines W, and the g_W are different functions. Put Tg_W = A_{S_W}g_W with S_W = {Q ∈ D_1 : W ⊂ Q ⊂ [0,1)}, and Tg = 0 for all other g. S_W is ½-sparse
   (E_Q = Q minus its child containing W, E_W = W), so the hypothesis holds with C = 1, η = ½. On W, Tg_W ≥ Σ_{k=2}^m (1−3·2^{-k}) ≥ m − 5/2. For P = [0,1)
   and g = 1_P we have g1_{3P∖3W} = g_W, so M_{T,P}g = ∞ on P. Hence the existence of a sparse family for each single function does not
   control M_{T,P}; the relations between the values Tg for different g are essential.
7. *Rough homogeneous singular integrals T_Ω, Ω ∈ L^∞.* By Remark (c) in Section 2, pointwise sparse domination of T_Ω with L^1 averages would imply
   the weak type (1,1) of M_{T_Ω}, which is called a difficult open question in [L19]. The hypothesis would also give an L²(w) bound linear in
   [w]_{A_2}, and [L19] states that no improvement of the quadratic bound is known. So there is no conflict with the results quoted there.
8. *Numerical check* (`code_blind_A/check.py`, output in `code_blind_A/output.txt`; N = 1, n = 2^5, …, 2^11 cells). (A) The weak type quotient of M_{T,P}
   for the Hilbert kernel and for a(x)·(random Haar multiplier)·b(y) with random signs a, b, which has no kernel regularity, stays below 3 without
   growth in n. For the operator of item 6 it grows by 1 each time n doubles (2.6, …, 8.5). (B) The proportion of good A among the A without i is
   ≥ 0.5, as proved. (C) The construction of Section 3 for d = 2, 3, 4 and thin bodies gives bounded quotients (at most d·max Λ_0 in every run,
   maximum 163). For very thin bodies (δ = 10^{-3}, 10^{-5}) the union of the families of the components gives quotients of order n (up to 2059 for
   n = 2048).

## 5. Literature

The sources were opened in their arXiv versions on 21 December 2026. The proofs above import nothing from them.

* [L16] A. K. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349, arXiv:1512.07247. Defines M_T and M_{T,P}.
  Theorem 4.2: if T is sublinear of weak type (q,q) and M_T is of weak type (r,r), 1 ≤ q ≤ r < ∞, then |Tf| ≤ K A_{r,S}|f| for compactly supported f ∈ L^r.
  Only this direction is stated. Proposition 2′ is the converse for q = r = 1. So for sublinear T on L^∞_c, pointwise sparse domination with L^1
  averages is equivalent to the weak type (1,1) of T and M_T (Theorem 4.2 and the passage to the lattices D_j at the end of Section 3;
  Corollary 3 and Remarks (a), (c) of Section 2).
* [L19] A. K. Lerner, *A weak type estimate for rough singular integrals*, Rev. Mat. Iberoam. 35 (2019), 1583–1602, arXiv:1705.07397. The introduction says
  that the weak type (1,1) of M_T leads to the best possible sparse domination of T, and that for M_{T_Ω} it is a difficult open question. No converse.
* [LO] A. K. Lerner, S. Ombrosi, *Some remarks on the pointwise sparse domination*, J. Geom. Anal. 30 (2020), 1011–1027, arXiv:1901.00195. Theorem 1.1 is
  the sufficiency with weaker hypotheses (a local condition on T and an oscillation version of M_T). No necessity statement for M_T.
* Convex body domination of concrete operators, by going through the scalar proofs: F. Nazarov, S. Petermichl, S. Treil, A. Volberg, Adv. Math. 318
  (2017), 279–306, arXiv:1701.01907 (Theorems 3.4 and 3.7); A. Culiuc, F. Di Plinio, Y. Ou, Math. Res. Lett. 25 (2018), 21–42, arXiv:1610.01958.
* General principles whose hypotheses are weak type bounds or a one-cube estimate, not the scalar sparse bound: P. A. Muller, I. P. Rivera-Ríos,
  J. Math. Anal. Appl. 509 (2022), 125939, arXiv:2103.13345 (Theorem 11, sparse forms); T. P. Hytönen, J. Math. Anal. Appl. 529 (2024), 127565,
  arXiv:2301.00617 (Corollary 5.4, Example 5.11, sparse forms); G. Claro, P. Muller, L. Nowak, A. Perini, I. P. Rivera-Ríos, Rend. Circ. Mat. Palermo (2) 75
  (2026), arXiv:2511.07839 (Theorem 1: local weak type conditions on T and on the oscillation version of M_T with αW in place of 3W imply pointwise
  convex body domination). So step (b), Section 3, is known in substance. The new input needed for Theorem 1 is Proposition 2.
* T. P. Hytönen, *Reduced inequalities for vector-valued functions*, Oper. Theory Adv. Appl. (2025), 335–359, arXiv:2402.10630, Section 1: "It is an outstanding
  open problem whether sparse domination of a given operator always implies convex body domination." There sparse domination means domination of
  bilinear forms. Theorem 1 gives a positive answer for pointwise domination with L^1 averages. The argument of Section 2 does not
  apply to forms: it uses the a.e. pointwise bound at single points y_i, that is, on arbitrarily small sets.

**Verdict on the literature.** Neither Proposition 2 nor Theorem 1 was found in these sources, nor in arXiv title and abstract searches (convex body
domination, matrix weights, grand maximal operators, necessity in sparse domination). The preprint of Laukkarinen and Lorist, excluded by the
statements file, was not opened. Its title, *Sparse domination implies convex body domination*, suggests an overlap with Theorem 1. So no novelty
is claimed here, and Theorem 1 and Proposition 2 have to be compared with that preprint by someone who may read it.

## 6. Disclosure

The searches were run with a filter that removed the excluded preprint. Its title became visible in the bibliography of another paper
(arXiv:2610.40820), and the abstract of that paper mentions a "lifting method" of the preprint without describing it. This happened after the
first complete version (19:37 PT) and after the simplification of Step 2. Nothing else of the preprint was seen. No other file of the target
folder, no forbidden folder and no git history was opened.
