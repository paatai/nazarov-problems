Curated by Paata Ivanisvili

# Deep check A — claimed solution of N218: Z. He, *Pinned p-mean relaxation on finite graphs*

**Object:** version 1.0, dated 21 December 2026, 9 pages, https://worldresearchstate.com/research/papers/WRS-P011775/v/1/ (PDF md5 bbce647a3bb55d1545e821042bda2656; the copy that I read is identical with the file online). **Times:** 22 December 2026, 02:30 PT to 02:46 PT (first version 02:44 PT; this is the final version).

**Independence.** I have not seen the report of the other reader, and I did not open `catalog/recheck/sweep2_*`, `catalog/recheck/sweep3_G_he.md` or `catalog/openness/*` for this problem. I am not a neutral reader in one respect: I made paper audit 1 of our own proof (`paper/p-harmonic-relaxation-times`) and know the sheet N218 and the `AUDIT.md` of the target. The proof checked here uses a different method. Disclosure: after all steps had been checked, and before this file was written, a search for places that need an update showed me two lines of the revised `paper/p-harmonic-relaxation-times/main.tex` that cite this manuscript.

## 1. Verdict

**The proof of the main result (Sections 2 and 3 of the manuscript) is complete and correct. I found no gap.** The text is very short, but every compressed step can be written out in one to three lines; this is done in Section 4 below. No repair is needed. Sections 4 and 5 of the manuscript are correct too.

- **It answers the printed Question 6.2 of Amir, Nazarov and Peres,** including the conjecture for p > 2, with the range 0 < ε ≤ 1/2. The printed range "every ε > 0" is impossible; (0,1/2] is the range that the source uses in its own theorems.
- With a second positive reading, N218 is **SOLVED (manuscript, not refereed)** by He, 21 December 2026.
- Items (4), (5), (6) of our sheet and the dependence on the average degree in (1), (2) are **not** in the manuscript (Section 6).

## 2. Which exact statement is proved

Let 1 < p < ∞, β = max{2p/(p−1), 3}. There are C_p, c_p > 0 and n_p, depending only on p, such that the following holds. G is any finite simple connected graph, I the set of its inner vertices, n = |I|, B ≠ ∅ arbitrary (no bound on |B|), f_0: V → [0,1] arbitrary; the updated vertex is uniform in I and independent of the past.

- **Upper bound: all n ≥ 1, all 0 < ε ≤ 1/2.** 𝔼τ_p(ε) ≤ C_p n^β log(1/ε) if p ≥ 2, and 𝔼τ_p(ε) ≤ C_p n^β ε^{−(2−p)/(p−1)} if p < 2. For p ≥ 2 and 0 < ε < 1 the bound holds with 1 + log(1/ε).
- **Lower bound: n ≥ n_p, all 0 < ε ≤ 1/2.** There are a graph with exactly n inner vertices and an f_0 with the reverse inequality (c_p instead of C_p), for every order of the updates. For p ≥ 2 one graph and one f_0 serve all ε ∈ (0,1/2]. For p < 2 this is Gan–Peres–Zuo, Theorem 4.8, and f_0 depends on ε.
- The constants are effective but not given. The ones that come out of the proof tend to infinity as p ↓ 1, as p ↑ 2 (geometric series in 4.2(d)) and as p → ∞ (geometric series in 4.6).

## 3. Match with the question

*Printed question (arXiv:2508.19411v1, p. 41):* "**Question 6.2.** Given 1 < p < ∞, what can be said about the asymptotics of τ*_p(ε)? For p > 2, we expect that there are absolute constants C_p, β*_p such that for every connected graph G = (V∪B, E) with |V| = n inner vertices, every initial profile f_0: V∪B → [0,1] and every ε > 0, 𝔼[τ*_p(ε)] < C_p n^{β*_p} log(1/ε); we conjecture that this holds with β*_p = β_p."

*Printed theorem (Section 2, (1)):* "Let n be the number of **interior** vertices. There may be arbitrarily many frozen vertices. […] Let 𝒯_p(n,ε) be the supremum of the mean first entry time in ANP (133) over finite simple connected graphs with this interior size and nonempty boundary, and all initial values in [0,1]. […] For all sufficiently large n and uniformly in 0 < ε ≤ 1/2, 𝒯_p(n,ε) ≍_p n^β·{ε^{−(2−p)/(p−1)}, 1 < p < 2; log(1/ε), 2 ≤ p < ∞}. (1) The upper bounds hold for all n ≥ 1."

| Source | Manuscript |
|---|---|
| constants C_p that depend on p only | the same |
| every connected graph (simple, as everywhere in the source), n inner vertices, any B | the same |
| every f_0 with values in [0,1] | the same |
| every ε > 0 | 0 < ε ≤ 1/2. The literal range is impossible, and the author says so (f_0 = 1 on I, 0 on B) |
| exponent β_p, factor log(1/ε), no log n | the same |
| "what can be said about the asymptotics", 1 < p < ∞ | order of the worst case for large n and ε ≤ 1/2. For a given graph see Section 5 |

## 4. The proof, step by step

Notation: U(s) = |s|^{p−2}s, q = p−1, 𝓜f(i) = the p-mean at i, g = f−h, M = max g, r_i = f_i − 𝓜f(i), w_{ij} = |f_i−f_j|^{p−2} (w = 1 for p = 2), D_if = Σ_{j∼i}U(f_i−f_j). C, c depend on p only.

| Step in the manuscript | Verdict |
|---|---|
| 2.1 Reduction to the process that starts with 1 on I | VALID |
| 2.2, (2), path estimate, drift of A, summation: upper bound for p < 2 | VALID |
| 2.3, (3), (4) | VALID |
| 2.3.1, (5) flow across a level | VALID |
| 2.3.2, (6) and (7) | VALID |
| 2.3.3, (8), first sweep, summation: upper bound for p ≥ 2 | VALID |
| 3, lower bound for p < 2 | VALID, with Gan–Peres–Zuo, Theorem 4.8 (whose proof I read) |
| 3, lower bounds for 2 ≤ p ≤ 3 and p ≥ 3, all ε ≤ 1/2 | VALID |

**4.1 Reduction.** 𝓜 is monotone. So f^− ≤ f ≤ f^+, where f^± start with 1 and 0 on I and use the same updates. The functions max(f^+−h) and max(h−f^−) are nonincreasing in time. Hence τ ≤ max(τ^+, τ^−) ≤ τ^+ + τ^−, and 1−f^− is a process of the first kind for the boundary values 1−b. f^+ is superharmonic (D_if ≥ 0) and decreasing, with values in [0,1], and 0 ≤ r_i ≤ g_i because 𝓜f ≥ 𝓜h = h.

**4.2 The case p < 2.**
(a) *Kept edges:* all inner edges and, for each i with neighbours in B, one edge to a neighbour with the smallest value. So d'_i ≤ n. We have Σ_j[U(f_i−r_i−f_j) − U(h_i−h_j)] = 0, and the terms with j ∈ B are ≥ 0 since f_i−r_i ≥ h_i and f_j = h_j. So the sum over the kept j is ≤ 0. With |U(x)−U(y)| ≤ 2^{1−q}|x−y|^q this gives Σ_kept[U(f_i−f_j) − U(h_i−h_j)] ≤ 2^{1−q}d'_ir_i^q. Multiply by g_i ≥ 0 and sum over i: every inner edge is kept at both ends and g = 0 on B, so the left side is Σ dg·[U(df)−U(dh)] over the kept edges. Finally dg·[U(df)−U(dh)] = |dg|²∫_0^1 q|dh+s·dg|^{q−1}ds ≥ q|dg|²(|df|+|dg|)^{q−1}. This is (2).
(b) *Path.* If i ∈ I has no strictly lower neighbour, then D_if ≥ 0 forces f_j = f_i for all neighbours. A set of inner vertices with equal values, connected, without a lower neighbour and without a neighbour in B would be a whole component of the graph, which is impossible. So from a maximum of g one reaches B along a path on which f does not increase; it has at most n edges, and its last edge can be replaced by the kept one. There Σ|df| ≤ 1 and Σ|dg| ≥ M. If the edges with |dg| ≥ |df| carry M/2, Hölder gives Σ|dg|^{1+q} ≥ (M/2)^{1+q}n^{−q}; otherwise Cauchy–Schwarz and Σ|df|^{1−q} ≤ n^q give (M/2)²n^{−q}. As M ≤ 1, both are ≥ cM²n^{−q}, so Σd'_ir_i^q ≥ cMn^{−q}.
(c) *Drift.* A = (Σd'_ig_i^q)^{1/q}. An update at i lowers A^q by δ_i = d'_i[g_i^q−(g_i−r_i)^q], and A by at least A^{1−q}δ_i, because (1−u)^{1/q} ≤ 1−u. The reverse Minkowski inequality for 0 < q < 1 gives ‖g−r‖ ≤ A−‖r‖, hence Σδ_i ≥ A^q−(A−‖r‖)^q ≥ qA^{q−1}‖r‖. So the mean decrease is ≥ (q/n)(Σd'_ir_i^q)^{1/q} ≥ cn^{−2}M^{1/q}.
(d) *Sum.* M is nonincreasing. While s < M ≤ 2s we have A ≤ 2sn^{2/q}, so the expected time there is ≤ Cn^{2+2/q}s^{1−1/q}. Here 2+2/q = β and 1−1/q = −(2−p)/(p−1) < 0. The sum over s = 2^{−k} ≥ ε/2 is geometric. ∎

**4.3 (3) and (4), p ≥ 2.** Let R(x,y) = |y|^p−|x|^p−pU(x)(y−x) ≍ |y−x|²(|x|^{p−2}+|y−x|^{p−2}).
- H = E(f)−E(h) = ΣR(dh,df), since Σ_ig_iΣ_jU(h_i−h_j) = 0; and |dh|^{p−2}+|dg|^{p−2} ≍ w+|dg|^{p−2} because df = dh+dg. So H ≍ Y = Σ(w|dg|²+|dg|^p).
- The drop at i is Σ_jR(f_i−r_i−f_j, f_i−f_j) ≍ r_i²Σ_jw_{ij}+d_ir_i^p.
- H ≤ pΣ_ig_iD_if by convexity, and D_if = Σ_j[U(f_i−f_j)−U(f_i−r_i−f_j)] ≤ C(r_iΣ_jw_{ij}+d_ir_i^{p−1}). Cauchy–Schwarz and Hölder give the third part of (3), with W = Σw(g_i²+g_j²) = Σ_ig_i²Σ_{j∼i}w_{ij}.
- (4): M^p ≤ n^{p−1}Y along a path to B; the edges to B contribute at most Σ|dg|^p ≤ Y to Σd_ig_i^p, and the inner degrees at most n²M^p.

**4.4 (5).** Let S ⊂ I, F(S) = Σ_{∂S}|df|^{p−1}. Number S by increasing f. Then 0 ≤ Σ_{i∈S}(k+1−i)D_if ≤ −Σ_{ij⊂S}(j−i)b_{ij}+kF(S), b = |df|^{p−1}. For the l_i later neighbours of i the numbers j−i and b_{ij} both increase along the list and the m-th distance is ≥ m, so Chebyshev gives Σl_ib_{ij} ≤ 2nF(S). As w = b^α with α = (p−2)/(p−1), Hölder gives Σ_{ij⊂S}w ≤ (2nF(S))^α(Σ_{l_i>0}l_i^{3−p})^{1−α}. The last sum is ≤ n^{4−p} if p ≤ 3 and ≤ n if p ≥ 3. In both cases the result is ≤ 2^αn^aF(S)^α, a = max{1, 2/q}. (Ties are harmless; here the graph must be simple.)

**4.5 (6) and (7).**
- (6): F(S)^α ≤ Σ_{∂S}w by subadditivity; for p = 2 this says 1 ≤ |∂S|, which holds since S is joined to B. So Σ_{i∈S}Σ_{j∼i}w_{ij} ≤ Cn^aΣ_{∂S}w. Order I by decreasing g, with drops u_k and initial segments S_k. Then g_i² ≤ nΣ_{k≥i}u_k², and W ≤ Cn^{1+a}Σ_ku_k²Σ_{∂S_k}w ≤ Cn^{1+a}Σw|dg|², since the drops crossed by an edge add up to |dg|.
- (7): Σ_i(1−f_i)g_i²D_if ≥ 0 and the product rule give P := Σ(mean of g²)|df|^p ≤ Σ|df|^{p−1}|d(g²)|, because 0 ≤ 1−f ≤ 1. As |g_i+g_j| ≤ 2(mean of g²)^{1/2}, the right side is ≤ 2(PY)^{1/2}. So P ≤ 4Y, and the right side is ≤ 4Y. It equals ∫_0^1 2sF({g>s})ds. Now g_i²+g_j² ≤ 2|dg|²+3min(g_i,g_j)², and min(g_i,g_j)² = ∫_0^1 2s·1[i,j ∈ {g>s}]ds. So (5) and Jensen's inequality for the density 2s give W ≤ C(Y+n^aY^α).

**4.6 (8) and the end.** If the first term in (3) is at least half of the bound, then H/Z ≤ CW/H; otherwise H/Z ≤ C(Σd_ig_i^p/H)^{1/q}. By (6), (7), (4) and α−1 = −1/q both are ≤ C·min{n^{1+a}, 1+n^aH^{−1/q}} (use (n²·n^{p−1})^{1/q} = n^{1+2/q} and 2/q ≤ a).
- *First sweep.* After every inner vertex has been updated (expected time nΣ_{k≤n}1/k), the two balance equations at the last update of i give Σ_{b∈B}[U(x−f_b)−U(h_i−f_b)] = Σ_{j∈I}[U(h_i−h_j)−U(x−f_j)] ≤ 2n. Multiplied by x−h_i ≤ 1 this bounds the part of Y at the edges from i to B by Cn, however many there are, and this part changes only when i is updated again. So H ≤ Cn² from then on.
- *Sum.* While s < H ≤ 2s the mean decrease of H is ≥ cs/(n·min{n^{1+a}, 1+n^as^{−1/q}}). For n^{−q} ≤ s ≤ Cn² the second term gives total time C(n·log(en)+n^{1+a}Σs^{−1/q}) ≤ Cn^{2+a}, a geometric sum. **This is where the factor log n disappears.** For c_pε^pn^{−q} ≤ s ≤ n^{−q} there are C·log(1/ε) dyadic steps, each costs Cn^{2+a}. At the end M^p ≤ n^qY ≤ ε^p. And 2+a = β. ∎

**4.7 Lower bounds.**
- *p < 2.* Gan–Peres–Zuo, Theorem 4.8, with N = D = n. I have read its proof (Lemma 4.5 with Claim 4.6) and, for ε > 1/16, Theorem 4.2 and the proof of Amir–Nazarov–Peres, Theorem 5.9; no error. Additional inner leaves at a boundary vertex, with its value, do not move, and updates there are wasted. So there are graphs with exactly n inner vertices.
- *2 ≤ p ≤ 3.* n = L+k−1 is right. E(v) = L^{1−p}. Two clique vertices differ by at most E^{1/p}, so if one value is ≤ 1/2, all k values have moved by ≥ 1/4. Each move s costs ≥ c(k−1)s^p, and Hölder gives t ≥ cn^{2p/(p−1)}, for every order.
- *p ≥ 3.* Tent on a path, quadratic energy 4/L, a move s costs 2s². If the middle value is ≤ 1/2, the at least L/256 sites near it are ≤ 5/8 and have moved by ≥ 1/3; so t ≥ cL³.
- *All ε ≤ 1/2.* Choose b = ⌊c_pn^β⌋ so small that these events do not occur within b updates. Then the profile stays > v/2 where v > 0 (on the path by concavity). By monotonicity and homogeneity it is > 2^{−j}v after jb updates. With j = ⌊log_2(1/ε)⌋ this gives τ > jb ≥ ½b·log_2(1/ε). ∎

**What is only sketched in print:** the constants in (2); the passage from |dh|^{p−2} to w in (3); the two cases before (8); the choice of b in Section 3; "for large n". All of it is supplied above. Nothing is missing.

## 5. Sections 4 and 5 of the manuscript

| Statement | Verdict | Checked |
|---|---|---|
| Section 5: sup 𝔼τ_p ≥ cN³, sup 𝔼τ_2 ≤ CN·log N on the same trees at the same ε (p > 2) | **VALID** | see below |
| **Gan–Peres–Zuo, Question 6.1** (T_{p_2} ≤ C·T_{p_1} on every graph) | **answer: no** (p_1 = 2, any p_2 > 2) | ε = N^{−1−2/(p−2)}/4 tends to 0 with N; the question allows this. For fixed ε nothing is claimed |
| 4.3: the bound C·\|I\|·\|E\|·Diam(G)·log(\|V\|/ε) of **Question 6.2** for p > 2 | **false for every p > 2** | edges inside B reduce the diameter to ≤ 4 and change nothing else; N³ against N²·log N |
| 4.1: U, d, (G1) | VALID | compactness; energy killed at entry; E ≤ \|J\| on [0,1]^V |
| 4.2: F_L ≤ T ≤ F_L/(1−η), H_L ≤ T ≤ 2H_L/(1−η) | VALID | see below |

*Section 5.* The function i/N with equal values on the leaves is p-harmonic. All deviations stay in [0,δ]. For an update, F(a) = a^{p−1} and F' ≥ (p−1)Q^{p−2} with Q ≥ 1/(2N) (the quantity called q there), so 0 ≤ a−z ≤ a(2Nδ)^{p−2} = a/N². Hence the vector of expectations dominates [(1−1/m)Id+(1−N^{−2})A/m]^tx(0), and 1−(1−N^{−2})cos(π/N) ≤ 6/N². At t = ⌊mN²/24⌋ the mean in the middle is ≥ 3δ/4, so P(τ > t) ≥ 1/2. The bound for p = 2 is quoted from Gan–Peres–Zuo, Proposition 1.6. It has a two-line proof here: an update replaces the deviation by one third of the sum of two neighbours, so 𝔼Σ|x_i(t)| ≤ m·e^{−t/(3m)}, and 𝔼τ_2(ε) ≤ 3m·log(m/ε)+3m+2 for all data. So Section 5 does not depend on the quoted proposition.

*Section 4.2.* F_L is exactly max_x 𝔼_x[min(τ,L)], and H_L is the same for the start with 1 on I. The inequalities are correct, but they evaluate the truncated expectation by listing all update sequences of length < L (up to |I|^L of them). They are not bounds in terms of properties of the graph, and the author makes no such claim ("They do not assert a comparably precise formula in terms of ordinary random walk alone"). His remark that distances to B cannot replace this information is right: in the tree of Section 5 every inner vertex has distance 1 from B. **In my reading the first part of Gan–Peres–Zuo, Question 6.2 ("precise graph-dependent bounds") stays open.**

## 6. What of our sheet N218 is not contained in it

| Item of the sheet | In the manuscript? |
|---|---|
| (1) p ≥ 2: ≤ C_pn^{β_p}log(1/ε) | **yes** |
| (1) refinement C_pn³D^{θ_p}log(1/ε) | **not stated**; his proof gives it (Section 7) |
| (2) p < 2: ≤ C_pn^{2p/(p−1)}ε^{−(2−p)/(p−1)} | **yes** |
| (2) refinement with D | **not stated**; his proof gives it (Section 7) |
| p < 2, constant boundary values: log(1/ε) | not stated; follows by rescaling from ε = 1/2 |
| (3) p ≥ 2: n^{β_p}log(1/ε) attained jointly in n and ε | **yes for ε ≤ 1/2**, one graph for all ε, and for every order of the updates; **no for 1/2 < ε < 1** |
| (3) p < 2 | yes (quoted from Gan–Peres–Zuo) |
| (4) p = 2, given graph: n(t_B·log(1/ε)+log n) | **no** |
| (5) every order of the updates, cyclic order (upper bounds) | **no**; the energy argument needs the uniform random choice |
| (6) no boundary, consensus without log n | **no**; the proof uses superharmonic profiles |

Conversely, the sheet does not contain the results of Section 5 above (Questions 6.1 and 6.2 of Gan–Peres–Zuo).

## 7. The dependence on the average degree follows from his proof

Let D = max{1, 2|E_I|/n}, θ_p = max{0, (3−p)/(p−1)}. Changes (complete):
- *p ≥ 2.* In (5) use Σl_i ≤ |E_I| ≤ nD: for 2 < p < 3, Σl_i^{3−p} ≤ n^{p−2}(nD)^{3−p} = nD^{3−p}, so n^a may be replaced by nD^{θ_p}; for p = 2 the number of edges is ≤ nD; for p ≥ 3 nothing changes (a = 1, θ_p = 0). In (4) replace n² by nD. Then (6), (7) hold with nD^{θ_p} for n^a, and (8) becomes H/Z ≤ C·min{n²D^{θ_p}, 1+nD^{θ_p}H^{−1/q}}, because (nD)^{1/q} ≤ nD^{θ_p} for D ≤ n. The summation gives **𝔼τ_p(ε) ≤ C_pn³D^{θ_p}log(1/ε)**.
- *p < 2.* Σd'_i ≤ n+2|E_I| ≤ 2nD, so A ≤ 2s(2nD)^{1/q}, and the summation gives **C_pn^{(2p−1)/(p−1)}D^{1/(p−1)}ε^{−(2−p)/(p−1)}**.

So (1) and (2) of the sheet are corollaries of his argument. (4), (5), (6) are not. (Numerical test of the changed inequalities on graphs with small D, 2 ≤ p ≤ 4: (4) ≤ 0.97, (5) ≤ 0.55, (8) ≤ 0.6.)

## 8. The weakest points, and why they hold

1. *Unbounded initial energy.* H(f_0) can be of the order |B|. The first sweep removes this; the bound 2n uses only the inner neighbours.
2. *No log n.* It depends on (7), which needs f superharmonic with values in [0,1]. Both hold for the process f^+ only; hence the reduction 4.1 is essential, and it is correct.
3. *p < 2, many boundary neighbours.* Dropping their terms needs the right sign (𝓜f ≥ h and frozen neighbours). It is right for f^+.
4. *(5) for all p ≥ 2,* also at p = 2 (α = 0) and p = 3 (exponent 3−p changes sign). Checked separately.
5. *Lower bound for p < 2* rests on an unrefereed preprint. I read that proof. Independently, Theorem 3(c) of our own paper gives the same bound.

*Attempts to refute:* n = 1; stars; vertices with many frozen neighbours of values 0 and 1; coupon collector (n log n ≤ n^β); the lower bounds of Amir–Nazarov–Peres and Gan–Peres–Zuo; the slow tree of Section 5 (N³log N is allowed). No contradiction.

*Numerical tests (own programs, evidence only).* (3)–(8) along the process f^+ on paths, cliques with paths and random graphs, with up to 300 additional frozen neighbours, p = 2, 2.3, 3, 4.5: all quotients bounded, (4) ≤ 0.4, (5) ≤ 0.55 (proved: 1 and 2^α). For p = 1.25, 1.5, 1.8 (up to 200 additional frozen neighbours): right side of (2) ≤ 0.8·MΣd'_ir_i^q; Σd'_ir_i^q ≥ 2.2·Mn^{−q}; mean decrease of A ≥ 3.3·n^{−2}M^{1/q}. Section 5: mean τ_p/N³ = 0.125–0.136 for p = 2.5, 3, 4, 6 and N = 8, 16, 32. (G2) on K_4 with two inner vertices; a second graph did not finish in the time limit.

## 9. Provenance and reception

- One named author with an affiliation (University of Glasgow). Not refereed, not on arXiv. No list of references; sources are cited in the text by number and theorem, and the citations that I compared are right. The manuscript contains no statement on the use of automated assistance. The same online library lists 12,195 manuscripts of this author (22 December 2026), 238 of them first dated 21 December 2026.
- *Date.* The page says "First published 21 December 2026", without a time. The PDF was made on 21 December, 02:23 UTC (20 December, 18:23 PT). The manuscript is the 11th of that day in the library. I found no independent copy (web archive). Our proof is first in the repository on 21 December, 21:48 PT.
- No later version, erratum, objection or published human check found (site, arXiv, two web searches).

## 10. Proposed text for the sheet (Previous results; status SOLVED if the other reading agrees)

```latex
\item \textbf{Solution (21 December 2026).} Z.~He \cite{He} (manuscript, not refereed; proof checked independently twice by this project) proves the
conjecture. For every $1<p<\infty$ there is $C_p$ such that for all graphs with $n\ge1$ inner vertices, all $B\ne\emptyset$, all $f_0$ with values in $[0,1]$
and all $\epsilon\in(0,\frac12]$ one has $\E[\tau_p^*(\epsilon)]\le C_pn^{\beta_p}\log\frac1\epsilon$ if $p\ge2$ and
$\E[\tau_p^*(\epsilon)]\le C_pn^{\beta_p}\epsilon^{-(2-p)/(p-1)}$ if $p<2$. For large $n$ these orders are attained for all $\epsilon\in(0,\frac12]$, for $p<2$ by
\cite[Theorem~4.8]{GPZ}. The proof estimates the decrease of the $\ell^p$-energy; a second estimate at high energies removes the factor $\log n$.
He also shows that the answer to \cite[Question~6.1]{GPZ} is no, and that for every $p>2$ the bound with the diameter asked for in \cite[Question~6.2]{GPZ} is false.
\bibitem{He} Z.~He, \emph{Pinned $p$-mean relaxation on finite graphs}, manuscript WRS-P011775, version~1.0, 21 December 2026,
\url{https://worldresearchstate.com/research/papers/WRS-P011775/v/1/}.
```

Our own results then stand as an independent proof by a different method, with these additions: the degree D, (4), (5), (6), and the lower bound for 1/2 < ε < 1.

**Other places.** N217, item "Boundary analogue": Question 6.1 of Gan, Peres and Zuo has the answer no (He, Section 5). `paper/p-harmonic-relaxation-times`: credit for Theorems 1–3 and the open question on the diameter.

## 11. Where I am least sure

- The proof for p ≥ 2 has many constants that depend on p. I checked that each depends on p only, not their size.
- "Not contained" for (5) and (6) means: not stated, and I see no short way to get it from his argument.
- The date rests on the statement of the site.
- Comparison with the other reading: not made. I have not opened that report, as instructed.
