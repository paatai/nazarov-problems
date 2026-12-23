Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `invariant-colouring-gap`, problem N194

**Statement of blindness.** I read only `targets/ROLES.md`, the brief `blind_statements_A.md`, the problem sheet `problems/N194-*/problem.tex`
and printed/online literature. I did not list or open any other file of `targets/invariant-colouring-gap/`, any other target folder, `STATE.md`,
`PROGRESS.md` or any planning note, and I did not use the git history. All proofs below are my own; I do not know the original ones.

STATUS OF THIS FILE: complete (C1–C8).

## Verdict table

| Claim | Verdict |
|---|---|
| C1 | **VALID** (complete proof, Section 1) |
| C2 | **VALID** (complete proof, Section 2) |
| C3 | **VALID** (complete proof, Section 4) |
| C4 | **VALID** (complete proof, Section 3) |
| C5 | **VALID** (complete proof, Section 5) |
| C6 | **VALID** (complete proof, Section 6) |
| C7 | **VALID**, both (a) and (b) (complete proofs, Section 7) |
| C8 | **VALID** (checked, Section 8), with two additions: the nearest known results to C6 and to C4(d) should be cited |

**Route in short.** *Lower bounds for χ_inv:* if S contains β^jv for 1 ≤ j ≤ m, then in every invariant colouring with c colours P(f(g) = f(gv)) ≤ c/(m+1) (Lemma 1, a pigeonhole argument along the β-line; in C4 it becomes Poincaré recurrence for β). So the "virtual" edges v can be forced with probability close to 1 although v ∉ S. In C2 the
virtual edges are a^δ, 2 ≤ δ ≤ K−1, with β_δ = a^{−δ²}b^Ka^{δ²}; together with the edge a they force 1, a, …, a^{K−1} to have K different colours with positive probability. *Upper bounds for χ:* a single colouring is built coset by coset along the tree of F_2 (Lemma 4); the conjugations by a^{δ²} put the constraints for different δ at different, well separated places of the a-line, where
they can be met one at a time with 3 colours. *Upper bounds for χ_inv:* finite quotients (Lemma 2). C3–C5 are consequences; C6 encodes a bounded displacement 2-to-1 map by 3-colourings; C7(a) uses the same principles in F × ℤ^n; C7(b) compares the frequency of f(g) = f(gz), z central, on the two kinds of cosets in ℤ *_ℤ ℤ.

## 0. Conventions and general lemmas

Γ is a countable group, S = S^{−1} ⊂ Γ∖{1}. The edges of Cay(Γ, S) are {g, gs}, g ∈ Γ, s ∈ S. Since {g, gs^{−1}} = {g's, g'} with g' = gs^{−1}, a map f is a
proper colouring as soon as f(g) ≠ f(gs) for all g ∈ Γ and for one element s of each pair {s, s^{−1}} ⊂ S. Γ acts on maps by (γf)(x) = f(γ^{−1}x). A random map f is
*invariant* if γf has the law of f for every γ; equivalently (f(γx_1), …, f(γx_n)) and (f(x_1), …, f(x_n)) have the same law for all γ, x_1, …, x_n ∈ Γ. In particular
P(f(g) = f(gv)) does not depend on g. [k] is a set of k colours.

**Lemma 1 (forcing).** Let f: Γ → C be an invariant random map, |C| = c < ∞. Let β, v ∈ Γ and m ≥ 1 be such that almost surely f(g) ≠ f(gβ^jv) for all g ∈ Γ and
1 ≤ j ≤ m. Then P(f(g) = f(gv)) ≤ c/(m+1) for every g.

*Proof.* Put g_i = gβ^i and E_i = {f(g_i) = f(g_iv)}, 0 ≤ i ≤ m. Let 0 ≤ i < i' ≤ m. The hypothesis for g_i and j = i'−i gives f(g_i) ≠ f(g_iβ^{i'−i}v) = f(g_{i'}v). So on E_{i'} we have
f(g_{i'}) = f(g_{i'}v) ≠ f(g_i). Hence the colours f(g_i), i running over the indices for which E_i occurs, are pairwise distinct, and Σ_i 1_{E_i} ≤ c. By invariance all P(E_i) are equal to
P(f(g) = f(gv)). Take expectations: (m+1)·P(f(g) = f(gv)) ≤ c. ∎

**Lemma 2 (finite quotients).** Let φ: Γ → Q be a homomorphism to a finite group and κ: Q → [c] a map with κ(q) ≠ κ(qφ(s)) for all q ∈ Q, s ∈ S. Then χ_inv(Γ, S) ≤ c. In particular
χ_inv(Γ, S) ≤ |Q| if 1 ∉ φ(S).

*Proof.* Let U be uniform on Q and f(g) = κ(Uφ(g)). Then f(gs) = κ(Uφ(g)φ(s)) ≠ f(g), and (γf)(g) = κ(Uφ(γ)^{−1}φ(g)), where Uφ(γ)^{−1} is again uniform on Q. For the last sentence take κ injective. ∎

**Lemma 3 (subgroups, quotients).** (a) If H ≤ Γ and S' = S'^{−1} ⊂ S ∩ H, then χ(Γ, S) ≥ χ(H, S') and χ_inv(Γ, S) ≥ χ_inv(H, S'). (b) If π: Γ → Λ is a homomorphism and 1 ∉ π(S) ⊂ T = T^{−1} ∌ 1, then
χ(Γ, S) ≤ χ(Λ, T) and χ_inv(Γ, S) ≤ χ_inv(Λ, T). (c) If S ⊂ H ≤ Γ, then χ(Γ, S) = χ(H, S).

*Proof.* (a) Restrict f to H: properness for S' is inherited, and for η ∈ H, (ηf)|_H = η(f|_H), so the law of f|_H is H-invariant. (b) Use f∘π: f(π(g)π(s)) ≠ f(π(g)), and (γ(f∘π))(g) = f(π(γ)^{−1}π(g)) = ((π(γ)f)∘π)(g).
(c) "≥" is (a). For "≤" choose a left transversal, Γ = ⊔ t_iH, and put f(t_ih) = f_0(h) for a proper colouring f_0 of Cay(H, S); every edge {g, gs} lies in one left coset gH. ∎

**Lemma 4 (extension along the tree of a-cosets of F_2).** Let P be a non-empty set of maps c: ℤ → [k], invariant under all shifts c ↦ c(· + n), and let E ⊂ (ℤ∖{0}) × ℤ × ℤ. Assume

(Ext) for every c_0 ∈ P there are c_i ∈ P, i ∈ ℤ∖{0}, such that c_i(n) ≠ c_{i+r}(n') for **all** i ∈ ℤ and all (r, n, n') ∈ E.

Then there is f: F_2 → [k] such that (1) for every g ∈ F_2 the map n ↦ f(ga^n) lies in P; (2) f(ga^n) ≠ f(gb^ra^{n'}) for all g ∈ F_2 and (r, n, n') ∈ E.

*Proof.* Elements of F_2 are reduced words. Let W be the set of reduced words that do not end in a^{±1} and 𝒰 the set of reduced words that do not end in b^{±1} (both contain the empty word 1).
Every g is uniquely wa^n with w ∈ W, n ∈ ℤ (strip the last a-syllable), so W is a transversal of the cosets g⟨a⟩. Every g is uniquely ub^i with u ∈ 𝒰, i ∈ ℤ (strip the last b-syllable); for u ∈ 𝒰
and i ≠ 0 the word ub^i is reduced and belongs to W∖{1}, and every element of W∖{1} is of this form for exactly one pair (u, i), i ≠ 0. Let |g|_b be the number of b-syllables of the reduced word g. Then
|wa^n|_b = |w|_b for w ∈ W and |ub^i|_b = |u|_b + 1 for u ∈ 𝒰, i ≠ 0.

Define f on the cosets w⟨a⟩ by recursion on |w|_b, keeping (1). For w = 1 let f(a^n) = c(n) with any c ∈ P. Let f be defined, with (1), on all cosets w'⟨a⟩ with |w'|_b ≤ ℓ, and let w ∈ W, |w|_b = ℓ+1.
Write w = ub^i, u ∈ 𝒰, i ≠ 0. Then |u|_b = ℓ, so f is defined on u⟨a⟩ and c^u_0(n) := f(ua^n) is in P by (1). Fix, for every such u, one family (c^u_i)_{i≠0} as in (Ext) for c_0 = c_0^u, and put f(ub^ia^n) = c_i^u(n) for all n.
Since (u, i) is determined by w, this is well defined. The map n ↦ f(wa^n) is in P, and by shift invariance so is n ↦ f(wa^{e+n}) for every e, which is (1) on the new coset.

Proof of (2): let g ∈ F_2, (r, n, n') ∈ E, and write g = ub^i with u ∈ 𝒰, i ∈ ℤ. Then ga^n = ub^ia^n and gb^ra^{n'} = ub^{i+r}a^{n'}, so f(ga^n) = c_i^u(n) and f(gb^ra^{n'}) = c^u_{i+r}(n') (also when i = 0 or i+r = 0,
by the definition of c_0^u). They differ by (Ext). ∎

**Lemma 5.** Let k ≥ 3 and x, y ∈ [k]. There are p ≠ q in [k] with p ≠ y and q ≠ x.

*Proof.* If x ≠ y take p = x, q = y. If x = y take two distinct colours different from x. ∎

**Lemma 6.** Let k ≥ 3 and let Z ⊂ ℤ be a set any two distinct elements of which differ by at least 2. Every map Z → [k] extends to a map c: ℤ → [k] with c(n) ≠ c(n+1) for all n.

*Proof.* Between two consecutive elements z < z' of Z colour z+1, …, z'−1 from left to right, each point avoiding the colour of its left neighbour and z'−1 avoiding also the colour of z'; at most two colours are forbidden. If Z has a largest (smallest)
element colour greedily to the right (left) of it; Z = ∅ is trivial. ∎

## 1. Claim C1 — VALID

S_0 = {a^{±1}, a^{±3}} ∪ {(b^ja²)^{±1} : j = ±1, ±2, ±3}. The words a, a³, b^ja² are reduced and non-empty, 1 ∉ S_0, S_0 is symmetric with 4 + 12 = 16 elements (b^ja² begins with b^{±1}, its inverse a^{−2}b^{−j} with a^{−1}).

**S_0 generates F_2:** b = (ba²)a^{−1}a^{−1}.

**χ ≥ 3:** 1, ba², ba, b, b²a² is a 5-cycle: the successive quotients g^{−1}g' are ba², a^{−1}, a^{−1}, ba² (since b·ba² = b²a²), and finally (b²a²)^{−1}; all are in S_0.

**χ ≤ 3.** Apply Lemma 4 with k = 3, P = {c: ℤ → [3] : c(n) ≠ c(n+1) and c(n) ≠ c(n+3) for all n} (shift invariant) and E = {(j, 0, 2) : j = ±1, ±2, ±3}. Check of (Ext): let c_0 ∈ P, x = c_0(0), y = c_0(2). Take p, q
from Lemma 5 and let r be the third colour. For every i ≠ 0 let c_i(n) = r for n odd, c_i(n) = p for n ≡ 0 (mod 4), c_i(n) = q for n ≡ 2 (mod 4). As n+1 and n+3 have the other parity than n, c_i ∈ P (so P is also non-empty). We need
c_i(0) ≠ c_{i+j}(2) for j ≠ 0: if i = 0 this is x ≠ q; if i + j = 0 it is p ≠ y; if i ≠ 0 ≠ i+j it is p ≠ q. All hold. Lemma 4 gives f: F_2 → [3] with f(g) ≠ f(ga), f(g) ≠ f(ga³) (by (1) and the definition of P) and f(g) ≠ f(gb^ja²)
for all g (by (2)). So f is a proper 3-colouring.

**χ_inv ≥ 4.** Let f be an invariant random proper 3-colouring (a colouring with fewer colours is a special case), and q = P(f(g) = f(ga²)), independent of g.

*(i) 2q ≥ 1.* Put u_j = f(a^j), j = 0, 1, 2, 3. The edges a^{±1}, a^{±3} give u_0 ≠ u_1, u_1 ≠ u_2, u_2 ≠ u_3, u_0 ≠ u_3. If also u_0 ≠ u_2 and u_1 ≠ u_3, then four values are pairwise distinct, impossible with 3 colours. So
always 1{f(1) = f(a²)} + 1{f(a) = f(a·a²)} ≥ 1; take expectations and use invariance.

*(ii) 4q ≤ 1.* Put g_i = b^i, x_i = f(g_i), y_i = f(g_ia²), 0 ≤ i ≤ 3. For i ≠ i' we have i'−i ∈ {±1, ±2, ±3}, so g_ib^{i'−i}a² = g_{i'}a² is a neighbour of g_i and x_i ≠ y_{i'}. I claim that x_i = y_i for at most one i. Suppose x_i = y_i = α and
x_{i'} = y_{i'} = β with i ≠ i'. Then α = x_i ≠ y_{i'} = β. Let l be one of the two other indices: x_l ≠ y_i = α, x_l ≠ y_{i'} = β, y_l ≠ x_i = α, y_l ≠ x_{i'} = β, so x_l = y_l = γ, the third colour. This holds for both remaining indices l ≠ l',
so x_l = γ = y_{l'}, contradicting x_l ≠ y_{l'}. Taking expectations of Σ_i 1{x_i = y_i} ≤ 1 and using invariance gives 4q ≤ 1.

(i) and (ii) contradict each other.

**χ_inv ≤ 4.** φ: F_2 → ℤ/4, φ(a) = 1, φ(b) = 0. Then φ(a^{±1}) = ±1, φ(a^{±3}) = ±3, φ((b^ja²)^{±1}) = 2, none of which is 0. Lemma 2 with Q = ℤ/4. ∎

So χ(F_2, S_0) = 3 < 4 = χ_inv(F_2, S_0).

## 2. Claim C2 — VALID

Let 3 ≤ k ≤ K, m = K³ and S = S_{k,K}. The words s_{δ,j} = a^{−δ²}b^{Kj}a^{δ²+δ} are reduced and non-empty; S is finite and symmetric, 1 ∉ S, and a, b ∈ S (as k ≥ 2), so S generates F_2.

**χ ≥ k:** 1, b, …, b^{k−1} are pairwise adjacent, since b^{i'−i} ∈ S for 0 ≤ i < i' ≤ k−1.

**χ ≤ k.** Apply Lemma 4 with the colour set ℤ/k, P = {c: ℤ → ℤ/k : c(n) ≠ c(n+1) for all n} and
E = {(r, 0, 0) : 1 ≤ r ≤ k−1} ∪ {(Kj, δ², δ²+δ) : 2 ≤ δ ≤ K−1, j ≥ 1} (more j than needed).
Check of (Ext): let c_0 ∈ P. For δ ≥ 2 let p_δ ≠ q_δ be the colours of Lemma 5 for x = x_δ = c_0(δ²), y = y_δ = c_0(δ²+δ); so p_δ ≠ y_δ and q_δ ≠ x_δ. For i ≠ 0 let c_i ∈ P be a map with

c_i(0) = c_0(0) + i,  c_i(δ²) = p_δ,  c_i(δ²+δ) = q_δ (2 ≤ δ ≤ K−1).

It exists by Lemma 6: the prescribed positions are 0 < 4 < 6 < 9 < 12 < …, i.e. 0 and δ² < δ²+δ < (δ+1)², with gaps 4, δ ≥ 2 and δ+1 ≥ 3. Now verify the constraints for all i ∈ ℤ. For (r, 0, 0): c_i(0) = c_0(0) + i holds for all i ∈ ℤ, so
c_{i+r}(0) − c_i(0) = r ≠ 0 in ℤ/k. For (Kj, δ², δ²+δ): we need c_i(δ²) ≠ c_{i+Kj}(δ²+δ). If i = 0 this is x_δ ≠ q_δ; if i + Kj = 0 it is p_δ ≠ y_δ; otherwise it is p_δ ≠ q_δ. All hold.
Lemma 4 gives f with f(g) ≠ f(ga), f(g) ≠ f(gb^r) (1 ≤ r ≤ k−1) and f(ga^{δ²}) ≠ f(gb^{Kj}a^{δ²+δ}) for all g. Replacing g by ga^{−δ²} the last relation is f(g) ≠ f(ga^{−δ²}b^{Kj}a^{δ²+δ}) = f(gs_{δ,j}). So f is a proper k-colouring.

**χ_inv ≥ K.** Suppose f is an invariant random proper colouring with c ≤ K−1 colours. For 2 ≤ δ ≤ K−1 put β_δ = a^{−δ²}b^Ka^{δ²}. Then β_δ^j a^δ = a^{−δ²}b^{Kj}a^{δ²}a^δ = s_{δ,j} ∈ S for 1 ≤ j ≤ m, so f(g) ≠ f(gβ_δ^ja^δ) for all g and Lemma 1
gives P(f(g) = f(ga^δ)) ≤ c/(m+1) < K/K³ = K^{−2}. For δ = 1 this probability is 0. By the union bound over the K(K−1)/2 pairs 0 ≤ i < i' ≤ K−1 (with g = a^i, δ = i'−i ∈ {1, …, K−1}),

P(f(a^i) = f(a^{i'}) for some 0 ≤ i < i' ≤ K−1) ≤ (K(K−1)/2)·K^{−2} < 1/2.

So with positive probability f(1), f(a), …, f(a^{K−1}) are K different colours, contradicting c ≤ K−1.

**χ_inv ≤ K.** φ: F_2 → ℤ/K, φ(a) = φ(b) = 1. Then φ(a) = 1, φ(b^j) = j with 1 ≤ j ≤ k−1 ≤ K−1, φ(s_{δ,j}) = −δ² + Kj + δ² + δ = δ with 2 ≤ δ ≤ K−1; none is 0 in ℤ/K. Lemma 2.

**All pairs.** Let S be any finite symmetric generating set of F_2, 1 ∉ S. F_2 is residually finite, so there is a homomorphism φ to a finite group with φ(s) ≠ 1 for all s ∈ S; by Lemma 2 χ_inv(F_2, S) < ∞. Clearly χ ≤ χ_inv, and χ ≥ 2 since S ≠ ∅.
If χ = 2, then, Cay(F_2, S) being connected, it has exactly two proper 2-colourings with values in {1, 2}, exchanged by swapping the colours; F_2 permutes them, so the uniform measure on them is invariant and χ_inv = 2. Hence every pair lies in {(2, 2)} ∪ {(k, K) : 3 ≤ k ≤ K}.
(2, 2) is attained by {a^{±1}, b^{±1}} (a tree) and (k, K) by S_{k,K}. ∎

*Remark (why it works).* An invariant colouring cannot see where on the a-line a constraint sits: the generators s_{δ,j} = β_δ^ja^δ force f(g) ≠ f(ga^δ) with probability close to 1 at every g, so the a-line behaves as if all distances 1, …, K−1 were forbidden. A single
colouring can treat the constraints one at a time, because for different δ they sit at different, well separated places δ², δ²+δ of the line.

## 3. Claim C4 — VALID

S_∞ = {a^{±1}} ∪ {t_{δ,j}^{±1} : δ ≥ 2, j ≥ 1}, t_{δ,j} = a^{−δ²}b^ja^{δ²+δ} = β_δ^ja^δ with β_δ := a^{−δ²}ba^{δ²}.

**(a)** Let F_2 act on (X, μ) by measure preserving maps and μ(A) > 0. *Recurrence for one element:* if g ∈ F_2, μ(B) > 0 and N·μ(B) > 1, the sets B, gB, …, g^{N−1}B cannot be pairwise disjoint up to null sets, so μ(g^iB ∩ g^{i'}B) > 0 for some
i < i' and μ(B ∩ g^{i'−i}B) > 0 with i'−i ≥ 1. Apply this to g = a², B = A: there is an even δ ≥ 2 with μ(A ∩ a^δA) > 0. Put B = A ∩ a^δA and apply it to g = β_δ: there is j ≥ 1 with μ(B ∩ β_δ^jB) > 0. Now B ⊂ A and
β_δ^jB ⊂ β_δ^ja^δA = t_{δ,j}A. Hence μ(A ∩ t_{δ,j}A) > 0.

**(b)** Suppose f is an invariant random proper colouring of Cay(F_2, S_∞) with values in a countable set C, and let μ be its law on X = C^{F_2}; F_2 acts on X preserving μ. Some colour c has P(f(1) = c) > 0; let A = {f ∈ X : f(1) = c}. For s ∈ F_2,
f ∈ sA iff (s^{−1}f)(1) = f(s) = c. By (a) there is s ∈ S_∞ with P(f(1) = c = f(s)) > 0; but 1 and s are adjacent. Contradiction.

**(c)** *χ ≤ 3:* Lemma 4 with k = 3, P = {c: ℤ → [3] : c(n) ≠ c(n+1) for all n}, E = {(j, δ², δ²+δ) : δ ≥ 2, j ≥ 1}. Given c_0 ∈ P choose p_δ ≠ q_δ (δ ≥ 2) from Lemma 5 for x_δ = c_0(δ²), y_δ = c_0(δ²+δ), and by Lemma 6 one c_* ∈ P with c_*(δ²) = p_δ,
c_*(δ²+δ) = q_δ for all δ ≥ 2 (positions 4 < 6 < 9 < 12 < …, all gaps ≥ 2). Put c_i = c_* for all i ≠ 0. The constraint c_i(δ²) ≠ c_{i+j}(δ²+δ) reads x_δ ≠ q_δ if i = 0, p_δ ≠ y_δ if i+j = 0, and p_δ ≠ q_δ otherwise. So (Ext) holds, and Lemma 4 gives f with
f(g) ≠ f(ga) and f(ga^{δ²}) ≠ f(gb^ja^{δ²+δ}), i.e. f(g) ≠ f(gt_{δ,j}), for all g.
*χ ≥ 3:* t_{2,1}a^{−2}t_{2,1} = a^{−4}ba^6·a^{−2}·a^{−4}ba^6 = a^{−4}b²a^6 = t_{2,2}. So 1, t_{2,1}, t_{2,1}a^{−1}, t_{2,1}a^{−2}, t_{2,2} is a closed walk of length 5 (last step t_{2,2}^{−1}), an odd closed walk.

**(d)** Let Γ be a countable group with a non-abelian free subgroup; it contains a free subgroup F with basis a, b. Let S = S_∞ ⊂ F, formed with these a, b. For a measure preserving Γ-action, (a) applied to its restriction to F gives s ∈ S with μ(A ∩ sA) > 0, so S is a set of
measurable recurrence in Γ. By Lemma 3(c) and (c), χ(Γ, S) = χ(F, S) = 3.

*Conventions of Bergelson–McCutcheon* (read in the authors' version of the paper, 19 pages). Definition 1.1(a): R ⊂ S (S a countable semigroup) is a set of measurable recurrence if for every measure preserving S-action {T_g} on a probability space and every A with μ(A) > 0,
μ(A ∩ T_g^{−1}A) > 0 for some g ∈ R. Definition 1.2: R is a set of chromatic recurrence if for every S-action by continuous self-maps of a compact metric space and every open cover U_1, …, U_r there are i and g ∈ R with U_i ∩ T_g^{−1}U_i ≠ ∅.
Theorem 2.5: this holds iff for every partition S = A_1 ∪ … ∪ A_r there are i and g ∈ R with A_i ∩ g^{−1}A_i ≠ ∅, i.e. y, gy ∈ A_i for some y. Question 4.3 C: "Does there exist an example of a countable semigroup S and a set R ⊂ S which is a set of measurable recurrence but is
not a set of chromatic recurrence?" (The authors guess "yes".) Their remark after Definition 1.2 notes that {e} is trivially a set of recurrence; here 1 ∉ S.
Our set fits: since S = S^{−1}, T_{s}A = T_{s^{−1}}^{−1}A, so (a) is their property for R = S. (If a group action is allowed to have T_e ≠ id, then U_e: ξ ↦ ξ∘T_e is an isometry of L²(μ) with U_e² = U_e, so U_e(U_eξ − ξ) = 0 and U_e = id; T_e^{−1}A = A up to null sets, and the argument of (a) runs in the
measure algebra.) Let A_1, A_2, A_3 be the colour classes of a proper 3-colouring of Cay(Γ, S) and A_i' = {x^{−1} : x ∈ A_i}. If y, sy ∈ A_i' with s ∈ S, then y^{−1} ∈ A_i and y^{−1}s^{−1} ∈ A_i are adjacent, a contradiction. So A_i' ∩ s^{−1}A_i' = ∅ for all i and s ∈ S, and by Theorem 2.5
S is not a set of chromatic recurrence. This answers Question 4.3 C with "yes", in every countable group with a non-abelian free subgroup. ∎

## 4. Claim C3 — VALID

**Lemma 7 (χ_inv is finite).** For every countable group Γ and finite S = S^{−1} ∌ 1, χ_inv(Γ, S) ≤ |S| + 1. (Schramm; recorded in Lyons–Nazarov, Section 5.)

*Proof.* Let (U_g)_{g∈Γ} be i.i.d. uniform on [0, 1]; almost surely they are pairwise distinct. For fixed g_0 and n the expected number of paths g_0, g_1, …, g_n with g_{i+1} ∈ g_iS and U_{g_0} > … > U_{g_n} is at most |S|^n/(n+1)! → 0. Hence almost surely there is no
infinite path with decreasing labels, that is, the relation "h ∈ gS and U_h < U_g" is well-founded. Define by well-founded recursion f(g) = min({1, …, |S|+1} ∖ {f(h) : h ∈ gS, U_h < U_g}). Of two neighbours the one with the larger label avoids the colour of the other,
so f is proper. f is a measurable function of U (the set of vertices reached from g by decreasing paths is finite by König's lemma and determines f(g)) and it commutes with left translations: f_{γU} = γf_U. The law of U is Γ-invariant, hence so is the law of f. ∎

**(a)** Let Γ be generated by g_1, …, g_r and let π: Γ → F_2 be a surjective homomorphism. As F_2 is free, there is a homomorphism σ: F_2 → Γ with π∘σ = id. Put n_i = g_iσ(π(g_i))^{−1} ∈ ker π. Let T be any finite symmetric generating set of F_2 with a ∈ T ∌ 1, and

S = σ(T) ∪ {(n_iσ(a))^{±1} : 1 ≤ i ≤ r}.

S is finite and symmetric; π(S) = T (as π(n_iσ(a)) = a), so 1 ∉ S; S generates Γ, because ⟨S⟩ contains σ(F_2), hence every n_i and every g_i = n_iσ(π(g_i)). By Lemma 3(b), χ(Γ, S) ≤ χ(F_2, T) and χ_inv(Γ, S) ≤ χ_inv(F_2, T). By Lemma 3(a) for H = σ(F_2), S' = σ(T), and
since σ is an isomorphism of F_2 onto H, the reverse inequalities hold. So (χ, χ_inv)(Γ, S) = (χ, χ_inv)(F_2, T). With T = {a^{±1}, b^{±1}} and T = S_{k,K} (both contain a) all pairs of C2 occur for Γ.

No others occur: let S ∌ 1 be a finite symmetric generating set of Γ. Γ is infinite, so S ≠ ∅ and χ ≥ 2; χ ≤ χ_inv < ∞ by Lemma 7; if χ = 2, connectedness of Cay(Γ, S) gives exactly two proper 2-colourings, permuted by Γ, and the uniform measure on them shows χ_inv = 2.

**(b)** Let F ≤ Γ be free with basis a, b, and S_{3,K} ⊂ F as in C2. Put S = U ∪ S_{3,K}. S is finite and symmetric, contains U, generates Γ, and 1 ∉ S. If f_1 is a proper colouring of Cay(Γ, U) with χ(Γ, U) colours and f_2 a proper 3-colouring of Cay(Γ, S_{3,K}), which exists by Lemma 3(c) and C2,
then (f_1, f_2) is a proper colouring of Cay(Γ, S); so χ(Γ, S) ≤ 3χ(Γ, U). By Lemma 3(a) and C2, χ_inv(Γ, S) ≥ χ_inv(F, S_{3,K}) = K.

**(c)** *Amenable ⇒ equality.* Let Γ be amenable, S ∌ 1 finite symmetric, χ = χ(Γ, S). The set X ⊂ [χ]^Γ of proper χ-colourings is non-empty, closed, hence compact, and Γ-invariant. An amenable (discrete) group acting by homeomorphisms on a non-empty compact Hausdorff space preserves a regular Borel probability
measure on it. So χ_inv = χ (≥ is trivial). *Equality ⇒ amenable, for groups in the stated class.* If Γ is not amenable, then by assumption it contains a non-abelian free subgroup. Take any finite symmetric generating set U ∌ 1 (Γ ≠ 1) and K = 3χ(Γ, U) + 1 ≥ 3 in (b): S ⊃ U generates Γ
and χ_inv(Γ, S) ≥ K > χ(Γ, S). (A group with a non-abelian free subgroup is not amenable, so the class is the disjoint union of the two cases.)

**(d)** F_2 × ℤ maps onto F_2. It is torsion-free, being a product of torsion-free groups, and residually finite, being a product of residually finite groups. It is one-ended by the following lemma with z a generator of ℤ.

**Lemma 8 (one end).** Let Γ be a finitely generated group with a central element z of infinite order such that Γ/⟨z⟩ is infinite. Then Γ is one-ended.

*Proof.* The number of ends does not depend on the finite generating set; let S be one with z ∈ S, and let B ⊂ Γ be finite. For x ∈ Γ write x̄ for its image in Γ/⟨z⟩. The coset x⟨z⟩ is a line in Cay(Γ, S), and it misses B if x̄ ∉ B̄. Fix g_0 with ḡ_0 ∉ B̄ (B̄ is finite, the quotient is infinite). For x ∈ Γ choose
s_1, …, s_n ∈ S with x s_1⋯s_n ∈ g_0⟨z⟩. As z is central, the path from xz^k spelled by s_1⋯s_n has the vertices (xs_1⋯s_i)z^k; since z has infinite order and B is finite, it misses B if |k| is large, and it ends on the line g_0⟨z⟩, which misses B.
If x̄ ∉ B̄, then x is joined to all xz^k outside B, hence to g_0⟨z⟩ outside B. If x̄ ∈ B̄, write x = yz^k with y in a fixed finite set of representatives of B̄; using for x the word chosen for y, we see that x is joined to g_0⟨z⟩ outside B as soon as |k| ≥ k_0, with k_0 independent of x. So all but finitely many vertices
of Γ∖B lie in one component of Γ∖B, and Γ∖B has exactly one infinite component. ∎

## 5. Claim C5 — VALID

Definition read in arXiv:2411.01951v3, Section 2: a vertex colouring of a graph G is periodic if the subgroup of all automorphisms of G preserving it acts with finitely many orbits on V(G). Problem 4.9 there reads: "Is there a function f such that every locally finite graph G with a periodic proper
vertex-colouring has a periodic proper vertex-colouring with f(χ(G)) colours?" (numbering of v3 checked in the PDF).

Fix K ≥ 3, Γ = F_2, S = S_{3,K}, and let s_1, …, s_N be a list containing exactly one element of each pair {s, s^{−1}} ⊂ S; F_2 has no element of order 2, so |S| = 2N; N ≥ 3 (a, b, b² are in S and lie in different pairs).

**The graph G.** A *hair of length ℓ* at a vertex x is a path of ℓ new vertices whose first vertex is joined to x. Start with Cay(Γ, S). For every g ∈ Γ and 1 ≤ i ≤ N add new vertices u_{g,i}, v_{g,i} and the edges g u_{g,i}, u_{g,i}v_{g,i}, v_{g,i}(gs_i); attach to u_{g,i} hairs of lengths 1, 2, …, i, one of each, and to v_{g,i} hairs
of lengths 1, 2, …, N+i, one of each. G is connected (S generates Γ), and locally finite. Degrees: 1 or 2 for hair vertices; deg u_{g,i} = 2 + i ∈ [3, N+2]; deg v_{g,i} = 2 + N + i ∈ [N+3, 2N+2]; deg g = 2N + 2N = 4N for g ∈ Γ (2N Cayley edges, the edges to u_{g,i} and to v_{gs_i^{−1},i}). As N ≥ 2, 4N > 2N+2.

**Aut(G) = Γ, acting freely.** Left translation by γ, i.e. g ↦ γg, u_{g,i} ↦ u_{γg,i}, v_{g,i} ↦ v_{γg,i}, and correspondingly on hairs, is an automorphism; this action of Γ on V(G) is free. Conversely let α ∈ Aut(G). By the degrees α preserves Γ, each class U_i = {u_{g,i} : g ∈ Γ}, each class V_i = {v_{g,i} : g ∈ Γ}, and the set of hair vertices. The vertex g
has exactly one neighbour in U_i, namely u_{g,i}; so α(u_{g,i}) = u_{α(g),i}. The vertex u_{g,i} has exactly one neighbour in V_i, namely v_{g,i}; so α(v_{g,i}) = v_{α(g),i}. The vertex v_{g,i} has exactly one neighbour in Γ, namely gs_i; so α(gs_i) = α(g)s_i. This holds for all g, hence also α(gs_i^{−1}) = α(g)s_i^{−1}, and as S generates Γ,
α(g) = α(1)g for all g ∈ Γ. So α agrees with the translation by α(1) on Γ and on all u_{g,i}, v_{g,i}. The hairs at a vertex x are the components of the graph induced on hair vertices that are joined to x; α maps the hairs at x onto the hairs at α(x) preserving their lengths and their first vertices, and at each vertex there is at most one hair of each length; so α agrees with the translation on hairs too.

**χ(G) = 3.** χ(G) ≥ χ(Γ, S) = 3 by C2. Let f be a proper 3-colouring of Cay(Γ, S). By Lemma 5 (for x = f(gs_i), y = f(g)) there are colours p ≠ q with p ≠ f(g), q ≠ f(gs_i); put p on u_{g,i} and q on v_{g,i}. Colour the hairs greedily. This is a proper 3-colouring of G.

**G has a periodic proper colouring (with K colours).** Let φ: F_2 → ℤ/K be the homomorphism of C2, φ(a) = φ(b) = 1, with 0 ∉ φ(S), and N_0 = ker φ. Colour g ∈ Γ by φ(g). Colour u_{g,i}, v_{g,i} and their hairs by the rule above with choices that depend only on i and φ(g) (this is possible because φ(g) and φ(gs_i) = φ(g) + φ(s_i) are determined by these data; K ≥ 3 colours suffice).
The colouring is preserved by N_0, which has finite index in Γ and therefore finitely many orbits on V(G) (Γ has finitely many: |V(G)/Γ| < ∞).

**Every periodic proper colouring of G uses at least K colours.** Let c be one, with a finite colour set C (finitely many orbits, so finitely many colours), and let H ≤ Aut(G) = Γ be its stabiliser. H has finitely many orbits on V(G), in particular on Γ ⊂ V(G), where the orbits are the cosets Hg; so H has finite index in Γ. Hence the orbit Γ·c of c, where
(γc)(x) = c(γ^{−1}x), is finite. Let c' be a uniformly random element of Γ·c and f = c'|_Γ. The law of c' is Γ-invariant, so f is an invariant random proper colouring of Cay(Γ, S) ⊂ G with |C| colours. By C2, |C| ≥ χ_inv(F_2, S_{3,K}) = K.

**Conclusion.** For every K ≥ 3 there is a connected locally finite graph with χ = 3 and with a periodic proper colouring, whose periodic proper colourings need at least K (in fact exactly K) colours. So no function f as in Problem 4.9 exists: f(3) would be at least every K. ∎

## 6. Claim C6 — VALID

Idea: a non-amenable group carries a "2-to-1 bounded displacement" structure which is described by finitely many local rules and which no invariant random object can satisfy (mass transport). The local rules are encoded in 3-colourings by finite gadgets, with a separate palette at each group element.

**Step 1 (an injection).** Let Σ be a finite symmetric generating set of Γ with 1 ∈ Σ. Følner's theorem: a countable group is amenable iff for every finite E and ε > 0 there is a finite non-empty A ⊂ Γ with |AE∖A| ≤ ε|A|. Since Γ is non-amenable and generated by Σ, there is ε > 0 with |AΣ| ≥ (1+ε)|A| for all finite A ⊂ Γ
(if for each ε some A had |AΣ| < (1+ε)|A|, then |AE∖A| would be small relative to |A| for each E ⊂ Σ^n, since A∖Ae^{−1} for e = σ_1⋯σ_n is contained in the union of the sets {x ∈ A : xσ_1⋯σ_{l−1} ∈ A, xσ_1⋯σ_l ∉ A}, each of size at most |AΣ∖A|). Iterating, |AΣ^n| ≥ (1+ε)^n|A|. Fix n with (1+ε)^n ≥ 2 and put D = Σ^n = {t_1, …, t_d}, a finite set
with |AD| ≥ 2|A| for all finite A. M. Hall's theorem: a family of finite sets (N(x))_{x∈X} has an injective choice function iff |⋃_{x∈Y} N(x)| ≥ |Y| for every finite Y ⊂ X. Apply it to X = Γ × {1, 2}, N(g, i) = gD: if Y is finite and A is its projection to Γ, then |Y| ≤ 2|A| ≤ |AD| = |⋃_Y N|. So there is an injective map

ψ: Γ × {1, 2} → Γ with ψ(g, i) ∈ gD.

**Step 2 (a gadget).** *Lemma 9.* Let w_1, …, w_L be a cycle of odd length L ≥ 3 and let R_l ⊂ {1, 2, 3}, |R_l| = 2. There is a proper colouring c of the cycle with c(w_l) ∈ R_l for all l if and only if R_1, …, R_L are not all equal.
*Proof.* If all are equal this would be a 2-colouring of an odd cycle. If not, number the cycle so that R_1 ≠ R_2 and choose c(w_1) ∈ R_1∖R_2. Going w_L, w_{L−1}, …, w_3 choose c(w_l) ∈ R_l different from the colour of the neighbour coloured before (w_1 for l = L, w_{l+1} otherwise). Finally choose c(w_2) ∈ R_2∖{c(w_3)}; it differs from c(w_1) ∉ R_2. ∎
Consequently, if each w_l has exactly one neighbour w_l' outside the cycle, a colouring of w_1', …, w_L' with colours in {1, 2, 3} extends properly to the cycle if and only if w_1', …, w_L' do not all have the same colour (R_l is the complement of the colour of w_l').

**Step 3 (the graph).** Let Σ_0 ∌ 1 be a finite generating set of Γ and L > d an odd number, L ≥ 3. The vertices, for all g, h ∈ Γ, are:
- the palette 𝗍_g, 𝖿_g, 𝗇_g ("true", "false", "neutral");
- e_{g,σ,Z,1}, e_{g,σ,Z,2} for σ ∈ Σ_0, Z ∈ {𝗍, 𝖿, 𝗇};
- x_{g,i,t}, x̄_{g,i,t} for i ∈ {1, 2}, t ∈ D (x_{g,i,t} stands for the statement ψ(g, i) = gt);
- w_{g,i,l} for i ∈ {1, 2}, 1 ≤ l ≤ L;
- z_{h,P,1}, z_{h,P,2}, z_{h,P,3} for every unordered pair P = {(i, t), (i', t')} of distinct elements of {1, 2} × D, with a fixed order of its two elements.

The edges are:
1. 𝗍_g, 𝖿_g, 𝗇_g are pairwise adjacent;
2. e_{g,σ,Z,1} ~ e_{g,σ,Z,2}, and both are adjacent to Z_g and to Z_{gσ};
3. x_{g,i,t} ~ x̄_{g,i,t}, and both are adjacent to 𝗇_g;
4. w_{g,i,1}, …, w_{g,i,L} is a cycle; w_{g,i,l} ~ x_{g,i,t_l} for l ≤ d and w_{g,i,l} ~ 𝖿_g for d < l ≤ L;
5. z_{h,P,1}, z_{h,P,2}, z_{h,P,3} is a triangle; z_{h,P,1} ~ x̄_{ht^{−1},i,t}, z_{h,P,2} ~ x̄_{ht'^{−1},i',t'}, z_{h,P,3} ~ 𝖿_h.

The vertex set is Γ × V_0 with V_0 finite, and all edges are of the form (g, v) ~ (gη, v') with (v, v', η) in a finite set. So G is locally finite, and γ·(g, v) = (γg, v) defines an action of Γ on G by automorphisms, free on V(G), with |V_0| < ∞ orbits. G is connected: every vertex is joined by a path to a palette, the palettes of g and gσ are joined
by the vertices of item 2, and Σ_0 generates Γ. (If σ² = 1 the pairs for (g, σ) and (gσ, σ) are different vertices, so the action stays free.)

**Step 4 (what 3-colourings of G say).** Let f be a proper 3-colouring of G. By item 1, f(𝗍_g), f(𝖿_g), f(𝗇_g) are the three colours. By item 2 the two different colours of e_{g,σ,Z,1}, e_{g,σ,Z,2} are both different from f(Z_g) and from f(Z_{gσ}), so f(Z_g) = f(Z_{gσ}); as Σ_0 generates Γ, f(Z_g) =: Z^f does not depend on g.
By item 3 {f(x_{g,i,t}), f(x̄_{g,i,t})} = {𝗍^f, 𝖿^f}. By item 4 and Lemma 9, the outer neighbours of the cycle do not all have the same colour; one of them is 𝖿_g because L > d; so not all x_{g,i,t}, t ∈ D, have the colour 𝖿^f, and

(A) for all g, i there is t ∈ D with f(x_{g,i,t}) = 𝗍^f.

By item 5 and Lemma 9 (L = 3), x̄_{ht^{−1},i,t} and x̄_{ht'^{−1},i',t'} do not both have the colour 𝖿^f, i.e.

(B) for every h there is at most one (i, t) ∈ {1, 2} × D with f(x_{ht^{−1},i,t}) = 𝗍^f.

**Step 5 (χ(G) = 3).** G contains triangles. A proper 3-colouring with colours 𝗍, 𝖿, 𝗇: f(Z_g) = Z; f(x_{g,i,t}) = 𝗍 if ψ(g, i) = gt and 𝖿 otherwise; f(x̄_{g,i,t}) the other one of 𝗍, 𝖿; e_{g,σ,Z,1}, e_{g,σ,Z,2} get the two colours different from Z. The cycle w_{g,i,·}: one of its outer neighbours has colour 𝗍 (the t with ψ(g, i) = gt) and one, 𝖿_g, has colour 𝖿; so it can be
coloured by Lemma 9. The triangle z_{h,P,·}: if both x̄_{ht^{−1},i,t} and x̄_{ht'^{−1},i',t'} had colour 𝖿, then ψ(ht^{−1}, i) = h = ψ(ht'^{−1}, i'), so i = i', t = t' by injectivity, contradicting (i, t) ≠ (i', t'); so an outer neighbour has colour 𝗍, while 𝖿_h has colour 𝖿, and Lemma 9 applies. The vertices w and z have no other neighbours, so all these choices are independent.

**Step 6 (no invariant measure).** Let μ be a Γ-invariant probability measure on the proper 3-colourings of G. The event {f(x_{g,i,t}) = f(𝗍_g)} is the translate by g of {f(x_{1,i,t}) = f(𝗍_1)}, so its probability ρ(i, t) does not depend on g. Taking expectations in (A) for g = 1 and i = 1, 2: Σ_{i,t} ρ(i, t) ≥ 2. Taking expectations in (B) for h = 1 (recall f(𝗍_{t^{−1}}) = 𝗍^f):
Σ_{i,t} ρ(i, t) ≤ 1. Contradiction. ∎

*Remark.* For amenable Γ every such G has an invariant random proper χ(G)-colouring (fixed point property), so C6 gives a characterisation of amenability among finitely generated groups.

## 7. Claim C7 — VALID

### 7(a)
Γ = F × ℤ^n, n ≥ 2, S = {(b_h^j, h)^{±1} : h ∈ D, 1 ≤ j ≤ m}, m ≥ 8^n. S is finite and symmetric, 1 ∉ S.

**S generates Γ.** (1, h) = (b_h, h)(b_h², h)^{−1}(b_h, h) ∈ ⟨S⟩ for h ∈ D (first coordinate b_hb_h^{−2}b_h = 1, second h − h + h). D contains e_l or −e_l for each unit vector, so {1} × ℤ^n ⊂ ⟨S⟩, and (b_h, 0) = (b_h, h)(1, h)^{−1} ∈ ⟨S⟩.

**χ ≥ 3.** There are signs with ε_1h_1 + ε_2h_2 = ε_3h_3, where h_1, h_2, h_3 ∈ D are ±e_1, ±e_2, ±(e_1+e_2) (n ≥ 2). So (1, h_1)^{ε_1}(1, h_2)^{ε_2}(1, h_3)^{−ε_3} = 1, and by the formula above the left side is a product of 9 elements of S: a closed walk of odd length.

**χ ≤ 3.** *Lemma 10.* Let c_0: ℤ^n → {1, 2, 3} be any map and h ∈ ℤ^n∖{0}. There are maps P, R: ℤ^n → {1, 2, 3} such that the family c_i = P (i < 0), c_0, c_i = R (i > 0) satisfies c_i(v) ≠ c_{i'}(v+h) for all integers i < i' and all v ∈ ℤ^n.
*Proof.* Put Q(v) = R(v+h). The conditions are, for all v: P(v) ≠ P(v+h) (i < i' < 0), Q(v) ≠ Q(v+h) (0 < i < i'), P(v) ≠ Q(v) (i < 0 < i'), P(v) ≠ c_0(v+h) (i' = 0), Q(v) ≠ c_0(v) (i = 0). They involve only points of one line v_0 + ℤh at a time, and k ↦ v_0 + kh is injective. Write x_k, p_k, q_k for the values of c_0, P, Q at v_0 + kh.
Call (p, q) admissible at k if p ≠ q, p ≠ x_{k+1}, q ≠ x_k. We need a sequence (p_k, q_k), k ∈ ℤ, admissible at each k, with p_k ≠ p_{k+1}, q_k ≠ q_{k+1}.
 (i) There is an admissible pair at 0, because {1,2,3}∖{x_1} and {1,2,3}∖{x_0} have two elements each.
 (ii) If (p, q) is admissible at k, there is (p', q') admissible at k+1 with p' ≠ p, q' ≠ q: we need p' ∈ A = {1,2,3}∖{p, x_{k+2}}, q' ∈ B = {1,2,3}∖{q, x_{k+1}}, p' ≠ q'. A and B are non-empty; the choice is impossible only if A = B = {ω}. Then {p, x_{k+2}} = {q, x_{k+1}} is a two-element set, and p ≠ q forces p = x_{k+1}, contradicting admissibility at k.
 (iii) If (p', q') is admissible at k+1, there is (p, q) admissible at k with p ≠ p', q ≠ q': we need p ∈ A = {1,2,3}∖{p', x_{k+1}}, q ∈ B = {1,2,3}∖{q', x_k}, p ≠ q; impossible only if {p', x_{k+1}} = {q', x_k} is a two-element set, and q' ≠ p' forces q' = x_{k+1}, contradicting admissibility at k+1.
 Start with (i) and use (ii) to the right and (iii) to the left. ∎

Now define f(w, v) = c_w(v), w ∈ F a reduced word in the letters b_h^{±1}, by recursion on the number of syllables of w. c_1 is arbitrary. A word w ≠ 1 is uniquely w = ub_h^i with h ∈ D, i ≠ 0 and u a reduced word not ending in b_h^{±1}, and u has one syllable less. For each pair (u, h), u not ending in b_h^{±1}, take P, R from Lemma 10 for c_0 = c_u and put
c_{ub_h^i} = P for i < 0 and R for i > 0. Every edge of Cay(Γ, S) is {(w, v), (wb_h^j, v+h)} with h ∈ D, 1 ≤ j ≤ m. Write w = ub_h^i with u not ending in b_h^{±1}, i ∈ ℤ; then wb_h^j = ub_h^{i+j}, and Lemma 10 with i' = i+j > i gives c_w(v) ≠ c_{wb_h^j}(v+h). So f is a proper 3-colouring.

**χ_inv ≥ 2^n.** Let f be an invariant random proper colouring with c < 2^n colours. For h ∈ D put β = (b_h, 0), v = (1, h): β^jv = (b_h^j, h) ∈ S for 1 ≤ j ≤ m. Lemma 1: P(f(g) = f(g(1, h))) ≤ c/(m+1) < 2^n/8^n = 4^{−n}, for every g. With g(1, −h) in place of g the same bound holds for −h. So it holds for all h ∈ {−1,0,1}^n∖{0}. Two different points v, v' of {0,1}^n have
v'−v ∈ {−1,0,1}^n∖{0}. By the union bound over fewer than 4^n/2 pairs, P(f(1, v) = f(1, v') for some v ≠ v' in {0,1}^n) < 1/2. So with positive probability 2^n different colours occur, a contradiction.

**χ_inv ≤ 2^n.** φ: Γ → (ℤ/2)^n, φ(w, v) = v mod 2. For h ∈ {−1,0,1}^n∖{0}, h mod 2 ≠ 0, so 1 ∉ φ(S). Lemma 2. ∎

### 7(b)
m ≥ 7 odd, Γ_m = ⟨a, b | a^5 = b^m⟩, z = a^5 = b^m, S = {a^{±1}, a^{±4}, a^{±6}, a^{±9}} ∪ S_b, S_b = {b^j : j odd, m ∤ j, |j| ≤ 2m−1}.

**Structure used.** Γ_m = A *_C B with A = ⟨a⟩ ≅ ℤ, B = ⟨b⟩ ≅ ℤ, C = ⟨z⟩ (normal form theorem for amalgams: A, B embed and A ∩ B = C); z is central. The graph 𝒯 with vertices the cosets gA and gB (g ∈ Γ_m) and edges gC joining gA and gB is a tree (Serre); gA ∩ g'B is empty or one coset of C. a, b ∈ S (1 is odd and m ∤ 1), so S generates Γ_m; 1 ∉ S; S is symmetric.

*Torsion-free:* an element of finite order fixes a vertex of 𝒯, so it is conjugate into A or B, which are torsion-free. *One-ended:* z is central of infinite order and Γ_m/⟨z⟩ = C_5 * C_m is infinite, so Lemma 8 applies.

**χ ≥ 3:** 1, a, a², a³, a⁴ is a 5-cycle (a⁴·a^{−4} = 1).

**χ ≤ 3.** Call a colouring of a coset gC *constant* if f(gz^k) does not depend on k, and *alternating* if f(gz^k) takes two different values according to the parity of k (this does not depend on the choice of g in the coset). Claim: a constant or alternating colouring of gC with colours {1, 2, 3} extends to a colouring of gA, proper for the edges with s ∈ S ∩ A, and to a colouring of gB,
proper for the edges with s ∈ S_b, such that all C-cosets in gA (resp. gB) are constant or alternating.

*In gA* = {ga^i}, gC = {ga^i : 5 | i}. All exponents ±1, ±4, ±6, ±9 are ≡ ±1 (mod 5). If f = α on gC, let α, β, γ be the three colours and let f(ga^i) = α, β, α, β, γ for i ≡ 0, 1, 2, 3, 4 (mod 5): cyclically consecutive classes have different colours; all C-cosets are constant. If f alternates between α and β on gC, let γ be the third colour and
f(ga^i) = γ, α, β, γ for i ≡ 1, 2, 3, 4 (mod 5): the classes 0|1 and 4|0 have γ against {α, β}, and 1|2, 2|3, 3|4 have γα, αβ, βγ. The other C-cosets are constant.

*In gB* = {gb^i}, gC = {gb^i : m | i}. All exponents in S_b are odd and not divisible by m. If f = α on gC, put f(gb^i) = β for i even, γ for i odd, m ∤ i. Two adjacent points have indices of different parity, and not both divisible by m; so they get β, γ or α and one of β, γ. On a C-coset {gb^{r+mk} : k ∈ ℤ}, m ∤ r, the parity of r + mk alternates with k because m is odd, so it is alternating.
If f alternates on gC, f(gb^{mk}) = α for k even and β for k odd, then, m being odd, f(gb^i) = α for i even and β for i odd whenever m | i; use this rule for all i. All exponents in S_b are odd, so it is proper; all C-cosets are alternating.

Now define f by going through the vertices of 𝒯 in the order of their distance from A. On A use i mod 5 ↦ 1, 2, 1, 2, 3. A vertex X ≠ A at distance ℓ has exactly one neighbour X' at distance ℓ−1; X ∩ X' is a C-coset on which f is already defined (constant or alternating), and the elements of X∖X' lie, besides X, only in vertices at distance ℓ+1, so f is not yet defined there; extend f to X by the claim.
Every edge {g, gs} of the Cayley graph lies in one coset gA or gB. So f is a proper 3-colouring.

**χ_inv ≥ 5.** Let f be an invariant random proper 4-colouring and q = P(f(g) = f(gz)), independent of g.

*5q ≥ 2.* Put A_i = {f(a^i), f(a^{i+5})}, 0 ≤ i ≤ 4. The differences between elements of {i, i+5} and {i+1, i+6} are 1, 6, −4, 1 (0 ≤ i ≤ 3), and those between {4, 9} and {0, 5} are 4, −1, 9, 4; all belong to {±1, ±4, ±6, ±9}. So A_i ∩ A_{i+1} = ∅, indices mod 5. A colour therefore belongs to A_i for at most two of the five indices (independent sets of the 5-cycle), and Σ|A_i| ≤ 2·4 = 8.
As |A_i| = 1 or 2, at least two of the A_i have one element: Σ_{i=0}^4 1{f(a^i) = f(a^iz)} ≥ 2.

*mq ≤ 2.* Let M = {i ∈ {0, …, m−1} : f(b^i) = f(b^{i+m})}. Let i ≠ i' be in {0, …, m−1}, d = i'−i, so 0 < |d| < m. If d is odd, b^i ~ b^{i'} and b^{i+m} ~ b^{i'+m} (difference d, odd, m ∤ d, |d| ≤ 2m−1). If d is even, b^i ~ b^{i'+m} (difference d+m) and b^{i+m} ~ b^{i'} (difference d−m): these are odd, not divisible by m, of absolute value ≤ 2m−1. In both cases, if i ∈ M and
f(b^i) = f(b^{i+m}) = α_i, then neither b^{i'} nor b^{i'+m} has the colour α_i. So the α_i, i ∈ M, are different, |M| ≤ 4 < m, and there is i' ∉ M; its two different colours f(b^{i'}), f(b^{i'+m}) are both different from all α_i. Hence |M| + 2 ≤ 4 and Σ_{i=0}^{m−1} 1{f(b^i) = f(b^iz)} = |M| ≤ 2.

By invariance 2/5 ≤ q ≤ 2/m ≤ 2/7, a contradiction. (For fewer than 4 colours nothing changes.)

**χ_inv ≤ 5.** φ: Γ_m → ℤ/10, φ(a) = 1, φ(b) = 5; it is well defined because 5φ(a) = 5 and mφ(b) = 5m ≡ 5 (mod 10), m being odd. φ(S) = {±1, ±4, 5} (±6 ≡ ∓4, ±9 ≡ ∓1, and 5j ≡ 5 for j odd). Let κ: ℤ/10 → ℤ/5, κ(i) = 2i and κ(i+5) = 2i+1 for 0 ≤ i ≤ 4. The pair {i, i+5} gets the colours {2i, 2i+1} (mod 5). Points q, q' with q'−q ∈ {±1, ±4} lie in pairs with indices
i, i±1 (mod 5), and {2i, 2i+1} ∩ {2i+2, 2i+3} = ∅ in ℤ/5, for all i mod 5 (the formula for the colour set of the pair depends only on i mod 5). Points q, q+5 have colours 2i ≠ 2i+1. So κ is a proper 5-colouring of Cay(ℤ/10, φ(S)), and Lemma 2 gives χ_inv ≤ 5. ∎

## 8. Claim C8 (literature) — VALID, with two additions (items 5 and 6 below)

**Sources read for this check** (version and numbering as read).

1. *The question.* Lyons–Nazarov, arXiv:0911.0092 (source of the last arXiv version), Section 5: "If G is a Cayley graph of chromatic number χ, then is there a random invariant χ-coloring? It is easy to show a positive answer when G is amenable." The same question is Problem 6.66 of the Kechris–Marks survey (October 2020 version),
Question 31 of Abért's list (2 November 2010), and, in a stronger form, Question 10.5 of Aldous–Lyons (arXiv:math/0603062): for a quasi-transitive infinite graph G and *any* number c ≥ χ(G), is there an Aut(G)-invariant probability measure on the proper c-colourings of G? Schramm's positive answer for c ≥ D + 1 (D the maximal degree) is quoted there and in Lyons–Nazarov.
A 2024 question on MathOverflow (no. 483588) asks the same for c = χ and graphs of bounded valence with a cocompact automorphism group; its only answer (November 2026) points to the preprint of item 2.
2. *The only negative answer found.* A. Ferudun, "A Cayley graph with chromatic number three and no invariant random three-coloring", unrefereed preprint, 12 October 2026, DOI 10.5281/zenodo.23309993. One group, Γ = (C_5 * (C_2 × C_2)) × C_2, S = {a^{±1}, a^{±1}t, bt, ct, bct}, χ = 3, χ_inv = 4. The proof compares, for the central involution t, the frequency of
{f(g) = f(gt)} on a blown-up 5-cycle (≥ 4/5) and on K_{4,4} minus a perfect matching (≤ 1/4). I went through the whole argument (the two counting bounds, which are the 3-colour case of the counting in 7(b); the explicit 3-colouring by reduced words; the 4-colouring of the quotient C_5 □ K_4) and found no gap. It contains no other group, no torsion-free or one-ended example and no gap larger than 1. It does not imply any of C1–C7. C7(b) is close to it in
method (same two finite pictures, with z = a^5 = b^m of infinite order instead of an involution), so it should be cited there.
3. *Conley–Kechris* (Groups Geom. Dyn. 7 (2013), 127–180). Results on μ-measurable and approximate chromatic numbers of free actions: Theorem 0.4 (amenable Γ: χ^{ap}_μ(Γ, S) = χ(Cay(Γ, S))) and Theorem 0.5 (for bipartite Cayley graphs, amenability is equivalent to χ^{ap}_μ(S, a) = 2 for every free action a). No example with χ_inv > χ.
4. *Bergelson–McCutcheon* (Contemp. Math. 215 (1998), 205–222; authors' version). Definitions 1.1, 1.2, Theorem 2.5 and Question 4.3 C are as quoted in Section 3; the remark after Questions 4.3 says "Our guess is that the answers to Questions 4.3 A, B, and C should all be yes". Theorem 2.6(c): in the free group on a, b the set R = {a^k : k ∈ ℕ} is a set of measurable recurrence and of
chromatic recurrence but not of topological recurrence. So the brief's sentence on topological recurrence is correct. Theorem 2.6(d): in left amenable semigroups measurable recurrence implies topological and chromatic recurrence; Theorem 2.6(a): topological recurrence implies chromatic recurrence. Theorem 3.5 of Bergelson–Hindman–McCutcheon, Topology Proc. 23 (1998), 23–60 (a partition of F_2 into four sets A such that
no AA^{−1} is IP*) gives for each cell an IP set missing AA^{−1}, but no single IP set can miss all four, since IP sets are sets of chromatic recurrence (Examples 4.4(a) of Bergelson–McCutcheon); so it does not answer Question 4.3 C.
5. *Addition to C8 (relation of C4(d) to a conjecture).* Bergelson conjectured (Ergodic Ramsey theory — an update, 1996, conjecture after Exercise 20; again as Conjecture 11.5 in L'Enseignement Math. (2) 54 (2008), 28–30) that a countable group is amenable iff every set of measurable recurrence is a set of topological recurrence; it is quoted as open in arXiv:2603.27899 (March 2026). C4(d) and Theorem 2.6(a) give the
non-trivial direction for all countable groups with a non-abelian free subgroup. That much, however, already follows from Theorem 2.6(c): if F = ⟨a, b⟩ ≤ Γ is free, B ⊂ F the set of words beginning with b^{±1}, Λ a right transversal (Γ = ⊔ Fλ) and L = BΛ, then L is left syndetic in Γ and L ∩ a^{−k}L = (B ∩ a^{−k}B)Λ = ∅ for k ≥ 1. What is new in C4(d) is *chromatic* recurrence.
6. *Addition to C8 (nearest known result to C6).* That every finitely generated non-amenable group has a non-empty subshift of finite type without invariant probability measure is in print: the "paradoxical subshift" of Barbieri–Sablik–Salo, arXiv:2104.05141v4 (Trans. Amer. Math. Soc. 379 (2026)), Section 4: Proposition 4.3 (non-empty for a suitable finite set K), and the comment after Question 9.2 ("… constructions based on
paradoxical decompositions, which thus admit no invariant measures"); the short proof is written out in Barbieri's lecture notes "Universality of subshifts of finite type for groups", Remark 2.26. It rests on the 2-to-1 maps of bounded displacement (Ceccherini-Silberstein–Coornaert, Theorem 4.9.2), as does my proof of C6. I found no version for proper 3-colourings of a graph with a free cofinite action, so C6 as stated appears to be new, but its novelty is
the encoding by 3-colourings (standard gadgets with local palettes), and these works should be cited next to it.
7. *Periodic colourings.* Abrishami–Esperet–Giocanti–Hamann–Knappe–Möller, arXiv:2411.01951v3: definition of periodic in Sections 1 and 2; Problem 4.6 (χ(G) colours?) is answered negatively there by a graph with χ = 3 that needs 4 colours (its Remark 4.7: 3k versus 4k); Problem 4.9 (some function f(χ)?) "remains open (even for f(x) = (4/3)x + 1)". The journal version (Combinatorial Theory, 2026, DOI 10.5070/C65465671) still
lists Problem 4.9 as open. Of the two later papers citing it that I found, arXiv:2604.22705 (planar one-ended graphs; its Problem 6.2 asks for a uniform bound in that class) does not treat Problem 4.9 and the other one is on tilings.

**Searches done (21 December 2026).** arXiv abstract searches for combinations of: invariant random colo(u)ring, Cayley graph, chromatic number, nonamenable, invariant measure and proper colourings, chromatic/measurable recurrence and groups, periodic colo(u)ring and quasi-transitive; web searches for the Lyons–Schramm question, Aldous–Lyons Question 10.5, Kechris–Marks Problem 6.66, Abért's Question 31, "invariant chromatic number",
Question 4.3 C of Bergelson–McCutcheon, Bergelson's amenability conjecture, subshifts of finite type without invariant measures, Problem 4.9; the works listed in an open citation index as citing Bergelson–McCutcheon (21), Lyons–Nazarov (49), Conley–Kechris (17) and Aldous–Lyons (261), by title, and those citing arXiv:2411.01951. The colouring papers among them (measurable Brooks, Vizing and local lemma results, finitely dependent colourings of bounded degree graphs) give upper bounds in terms of
the degree; none gives a graph with χ_inv > χ. Limits: a negative search result is evidence, not proof.

**Verdict on the sentences of C8.** (i) "The plain negative answer is known only from Ferudun's unrefereed preprint (one group with torsion, χ = 3, χ_inv = 4)": confirmed. (ii) "C1–C7 are otherwise not in print": nothing found that implies any of them; the nearest results are those of items 2 (for C1, C7(b)), 4–5 (for C4), 6 (for C6) and 7 (for C5). (iii) "The statement of C4(d) for topological recurrence is known for F_2
(Bergelson–McCutcheon, Theorem 2.6(c))": confirmed.

## 9. Remarks on the statements

- No correction of C1–C7 is needed. All constants are far from tight and are not discussed (for instance the proof of C2 works for any m ≥ K³/2).
- C2 answers Question 10.5 of Aldous–Lyons (for all c ≥ χ, quasi-transitive graphs) in a strong form: an Aut(G)-invariant law is in particular Γ-invariant, so for G = Cay(F_2, S_{3,K}) there is no such law for any c with 3 ≤ c < K.
- Corollary of C4(d) and Theorem 2.6(d) of Bergelson–McCutcheon: a countable group that is amenable or contains a non-abelian free subgroup is amenable if and only if every set of measurable recurrence in it is a set of chromatic recurrence.
- In C7(b) the value m = 5 is excluded for a reason: the two bounds become 2/5 ≤ q ≤ 2/5.
- In C5 the lower bound needs that a periodic colouring has a finite orbit under Γ. For Cay(F_2, S_{3,K}) itself this could fail if its automorphism group were not discrete; the rigid gadgets remove this problem. One could also use a Cayley graph with Aut = Γ, but then the chromatic number has to be controlled.

## 10. Numerical evidence (not used in any proof)

`code_blind_A/check_free_group.py`: the colourings constructed in C1, C2 ((k, K) = (3,3), (3,4), (3,5), (4,5), (5,5), (3,6)), C4(c) (δ ≤ 7, j ≤ 12) and C7(a) (n = 2, 3) are evaluated on random reduced words against all (for C7(a): sampled) generators: about 3.8 million edges, no monochromatic one; the two finite facts behind χ_inv ≥ 4 in C1 and the local extension lemma of C7(a) are enumerated.
`code_blind_A/check_gadgets_and_amalgam.py`: the odd-cycle gadget of C6 for L = 3, 5, 7; the 3-colouring of C7(b) on random normal forms (m = 7, 9), the extreme values 2 (of 5) and 2 (of m) in the two windows with 4 colours, and the 5-colouring of the quotient ℤ/10; the rigidity gadget of C5 over two finite groups (|Aut| = 7 and 21, the orders of the groups).
`code_blind_A/check_finite_actions.py`: consistency test of χ_inv(F_2, S_0) ≥ 4. A finite action of F_2 in which no s ∈ S_0 has a fixed point and whose Schreier graph for S_0 is 3-colourable would give an invariant random proper 3-colouring. Among 400 random fixed-point-free actions on 8–24 points none is 3-colourable (control with j = ±1 only: 68 of 400 are).
