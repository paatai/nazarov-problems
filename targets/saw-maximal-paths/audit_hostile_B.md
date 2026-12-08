# Hostile audit B — constructor B's attack on (ML-Sat) (`constructor_B.md`, version of 2026-12-08 05:22 PT = 13:22 UTC)

Auditor: hostile auditor B. 2026-12-08 05:24–05:50 PT. Written incrementally. Scratch code in `code_hostileB/`.
Material audited: A0, B3, B4, B5, B6, B7, Theorem B1, Corollary B2, Proposition B8, Lemmas B9, B11, Theorem B10 (all of
`constructor_B.md` §§1–3), the §4 numbers (spot check), and a literature check. Not read: `blind_reconstruction_D.md`.

**Bottom line.** I found no fatal error. Every proof was checked line by line, and every deterministic step was also tested
numerically (about 34,000 random instances, no failure). Items A0, B3, B4, B5, B6, B7, B1, B2, B8, B9 and B11 are **VALID**.
B10 is **VALID WITH FIXES**: two cosmetic fixes (F1, F2), with the conclusion unchanged. One more cosmetic fix (F3) concerns a
rate stated in §5. Overall verdict: **VALID WITH FIXES**. Novelty: B1, B2 and B10 are **NEW AS FAR AS WE CAN TELL**, but modest.
B1 combines known tools; B2 adds a classical cluster-size bound to B1; B10 combines B2 with the verified S5, S8 and S14(a).
Nothing here proves Q1, (ML-Sat) or (ML-Conf). (ML-NM) is correctly marked open.

## 1. Cited results: exact statements checked

- **DKNPS Thm 1** (TeX line 236, read in `data/src/P121/`): "If (ω_x) are iid random variables taking values in a finite set
  Θ ⊂ ℝ, then there exists δ > 0 such that for every n large enough, P(|Π⃗^{(n)}_max| ≤ 2^{δn}) ≤ exp(−δn)." A directed path is
  (x = π_1, …, π_k = y) with steps in {e_1, …, e_d}; its length is its number of sites; Π⃗^{(n)}_max is the set of directed paths
  of length n from 0 that maximise W_π = Σ_{x∈π} ω_x. The paper notes that the degenerate case is trivial and that δ depends on
  the law. Constructor B quotes the theorem verbatim, and the length convention (number of sites) matches its Open_k(x) (k sites).
  OK.
- **Timár, Proc. AMS 141 (2013)** (arXiv:0711.1713; source downloaded to /tmp, not kept). The statements appear in the order
  Lemma 1 (minimal edge cuts), Lemma 2 (l.DP), Theorem 3 (t.DP), Theorem 4 (t.K), so the citations "Lemma 2" and "Thm 4" are
  right.
  - Lemma 2, ℤ^d case: "any finite connected subset of ℤ^d has a *-connected exterior ℤ^d-boundary". The *exterior* part of the
    outer boundary is "the set of vertices in the boundary that are starting points of some infinite path with no interior
    vertex in H".
  - Theorem 4, second paragraph: "if C ⊂ ℤ^d is finite and *-connected, then the subset of its exterior outer boundary in ℤ^{d*}
    that is accessible by an infinite path in ℤ^d ∖ C is ℤ^d-connected."
  - Both match constructor B's paraphrases, with O(C) = the infinite nn-component of ℤ² ∖ C. OK.
  - Numerical check (`code_hostileB/check_boundaries.py`). 6842 random finite nn-connected sets (Eden growth with and without
    holes, finite percolation clusters): the outer boundary was always *-connected and of size ≥ 2·max(#columns, #rows).
    6385 random finite *-connected sets: ∂^ext_* K was always nn-connected with |∂^ext_* K| ≤ 8|K|. No failure. The negative
    control (two points that are not *-adjacent) fails the conclusion in 854/2000 cases, so the test is sensitive.
- **Unicoherence of S², Euler's theorem for balanced connected digraphs**: classical, correctly stated. OK.

## 2. Item-by-item verdicts

### A0 (animal bound a(k) ≤ (8e)^k) — VALID
- Encoding: run breadth-first search from the given site; each of the k processed sites gets an 8-bit word. The 1-bits mark
  exactly the k − 1 non-root members, each once, when it is first discovered. Decoding replays the search, so the string
  determines the set.
- Hence a(k) ≤ C(8k, k−1) ≤ (8ek/(k−1))^{k−1} = (8e)^{k−1}(1 + 1/(k−1))^{k−1} ≤ e(8e)^{k−1} ≤ (8e)^k.
- x_* = 8ep ≤ 8e/100 = 0.21746 < 0.2175.

### B3 (directed input) — VALID
- Setting: Θ = {0,1}, ω_z = 1{z open}, i.i.d. Bernoulli(q) with q ∈ [0.99, 1). This law is non-degenerate and Θ is finite, so
  DKNPS Thm 1 applies with some δ_D = δ_D(q) > 0.
- On {Open_k(0) ≠ ∅}, the maximum of W over directed paths with k sites is k (all weights are ≤ 1, and one path has all
  weights 1). The maximisers are exactly the paths with all weights 1, so Π⃗^{(k)}_max = Open_k(0).
- Hence {Open_k(0) ≠ ∅, |Open_k(0)| ≤ 2^{δ_D k}} ⊂ {|Π⃗^{(k)}_max| ≤ 2^{δ_D k}}.
- Translation: Open_k(x)(ω) = x + Open_k(0)(τ_x ω), where (τ_x ω)_z = ω_{x+z} has the same law. So the bound is uniform in x.

### B4 (gluing) — VALID
- For j ≥ 1, f(γ_j) = f(b) + j > f(b) ≥ f(P_i), so γ_j ∉ P.
- f is strictly increasing along γ, so the γ_j are distinct.
- b = P_ℓ = γ_0 is adjacent to γ_1, and all sites are open.
- γ is read off from the last m sites, so the map is injective.

### B5 (entering a half-plane) — VALID
- max_i f(Q_i) ≥ f(Q_ℓ) = f(a) gives t ≥ 1. f(Q_i) ≤ f(a) + (ℓ − i) gives t ≤ ℓ + 1 ≤ M, so b = γ_t exists.
- Sites of Q have f ≤ f(a) + t − 1 < f(b); the sites γ_j with j ≤ t have f ≤ f(b).
- The chronological loop erasure of Q ⊕ (γ_1, …, γ_t) is a SAW from 0 to b on a subset of these open sites, of length
  ≤ ℓ + t ≤ 2ℓ + 1.
- The case ℓ = 0 (a = 0, t = 1) is included.

### B6 (short open path to distance R) — VALID
(a) Counting.
- Distinct clusters of 𝒦 are disjoint and have distinct first axis sites ρ_j, j ∈ [0, R]. So |𝒦| ≤ R + 1 ≤ 2R.
- On Bad_1 one can therefore choose sizes 1 ≤ k_j ≤ |K_j| with Σ k_j = 2R exactly. An infinite cluster contains *-connected
  finite subsets of every size through ρ_j. Removing a leaf ≠ ρ_j of a spanning tree keeps *-connectedness.
- Number of choices: ≤ 2^{R+1} sets J; C(2R−1, |J|−1) ≤ 2^{2R−1} compositions of 2R into |J| positive parts; ≤ Π_j a(k_j) ≤
  (8e)^{2R} tuples of pairwise disjoint *-animals. Each tuple is closed with probability p^{2R} (disjointness).
- Total: 2^{3R}(8ep)^{2R} = (8x_*²)^R, and 8·0.21746² = 0.3783 < 0.379. Correct.

(b) Construction.
- No K ∈ 𝒦 surrounds 0. On Bad_1^c every K ∈ 𝒦 is finite with |K| < 2R. If K surrounded 0, then C(0) ∩ O(K) = ∅, since C(0) is
  nn-connected, avoids K, and 0 ∉ O(K). Take z ∈ C(0) with |z_1| ≥ R. An open path from 0 to z meets each of the ≥ R + 1 columns
  between 0 and z_1 at some w ∉ O(K). Both vertical rays from w must meet K: a ray avoiding K is an infinite connected subset of
  ℤ² ∖ K, hence lies in O(K). That gives 2 distinct K-sites per column, so |K| ≥ 2R + 2, a contradiction.
- Construction steps: ρ_t ∈ ∂^ext_* K, because it is open, nn-adjacent to ρ_{t+1} ∈ K, and joined to 0 ∈ O(K) by the open
  path built so far. ρ_{t'} ∈ ∂^ext_* K, because it is not in K, is *-adjacent to K (hence open by maximality of the closed
  *-cluster), and the ray beyond it avoids K.
- Timár's Thm 4 gives a nn-path inside ∂^ext_* K, of at most 8|K| − 1 steps, made of open sites.
- t' − 1 = max axis index of K over all s ≥ 0, so each K is used once.
- Length: axis steps ≤ R, detours < 16R, total < 17R. Correct.
- Cosmetic: "ρ_t is open" holds by induction (it is 0, the target of an axis step, or the end of a detour); this is implicit in
  the text.

Numerics (`check_B6_B1.py`): 292 stress runs of the construction on {0 ↔ ∂B_R} ∖ Bad_1 (closed densities 0.01–0.2,
R = 60–200, 2580 detours in total), plus the 138 runs inside the B1 chain below (R = 1–3). Every assertion held:
- no K ∈ 𝒦 surrounds 0;
- ρ_t and ρ_{t'} lie in the outer *-boundary;
- the outer *-boundary contains no closed site and is nn-connected between them, with detour ≤ 8|K| − 1;
- no cluster is used twice;
- the path is open and nn;
- it ends at ρ_t with t ≥ R and has length < 17R. The worst ratio length/R was 1.8 in the stress runs and 4.0 for R = 1.

### B7 (oriented contour) — VALID
I checked every geometric step: (i) balance, (ii) ∂U = ∪E with unicoherence, (iii) Euler circuit without reversal, (iv)
length, (v) root, (vi) closed sites, (vii) counting. Details:
- Balance. Two non-F diamonds that share an edge are joined through its relative interior, which avoids W. So a diamond
  sharing an edge with an outer one is F or outer. At a vertex v, an E-edge points into v iff its F-diamond precedes its outer
  diamond in counterclockwise order. I checked this from the orientation: travelling inward along an edge at angle θ has the
  sector (θ − 90°, θ) on its left. At the other endpoint the order of the two diamonds is reversed, so the orientation is
  consistent. Each maximal run of outer diamonds around v gives one in-edge and one out-edge.
- Euler circuit. Each segment appears in E with one orientation only, so the circuit never reverses.
- Length. A horizontal line s = c + ½ meets the F-diamond containing its leftmost W-point in a segment of length 1, so the
  leftmost and rightmost points differ and lie on distinct edges. Each edge meets only one such line. So
  L ≥ 2(max_W s − min_W s) ≥ 2(|z_1 + z_2| + 2), likewise for u, and L ≥ 2(R + 2).
- Root. (0, s*) is a vertex: points of edges with u = 0 are endpoints. 1 − L/2 ≤ s* ≤ −1.
- Closed sites. Exactly L/2 edges are upper edges (Σ Δu = 0). The forward neighbour across an upper edge is outside F, hence
  closed. Each outer diamond has two lower edges, so |S(E)| ≥ L/4. S(E) is a function of E alone (the right-hand diamond of each
  edge with Δu = −1).
- Union bound: Σ_{L≥2R+4} (L/2)·4·3^{L−1} p^{L/4} = (2/3) Σ L β^L.
- Tail: Σ_{L≥L_0} L β^L = β^{L_0}(L_0/(1−β) + β/(1−β)²) (an identity). With 1/(1−β) ≤ 19.487 < 19.5 this gives
  (2/3)(19.5(2R+4) + 0.9487·19.5²) = 26R + 292.5 ≤ 26R + 300. β < 1 ⟺ p < 1/81. Correct.

Combinatorial restatement (useful for the reconstructor): the outer diamonds are exactly the sites of O(F), and L is the number
of nn-pairs (z, w) ∈ F × O(F). "Up-pairs = down-pairs" also follows row by row: each gap between F-runs lies in a single
component of the complement.

Numerics (`check_contour.py`): 4000 random animals with holes, and 9037 finite forward closures F(A) from oriented site
percolation (closed density 0.3–0.6). All twelve claims held in every case: balance, each segment once, connectivity, Euler
circuit, no reversal, both length bounds, root on the contour, root range, upper half, |S| ≥ L/4, and S(E) closed.

### Theorem B1 ((ML-Sat) on {0 ↔ ∂B_{⌊n/136⌋}}) — VALID
- Step 1: B6(b), with 17R ≤ n/8 since R = ⌊n/136⌋.
- Step 2: A = sites of Q* is finite, nn-connected, open, contains 0 and ρ_t with t ≥ R. Off Bad_2, F(A) is infinite. Then some
  F_a (reachable from a single a ∈ A) is infinite. Each level set of a + ℤ_+² is finite, so F_a reaches level f(a) + 2n, and the
  open NE path from a to that site has exactly f(w) − f(a) ≥ 2n steps. Truncate it to M = 2n steps.
- Step 3: Q = Q* up to the first visit of a, with ℓ < n/8, so M ≥ ℓ + 1 and B5 applies: |P| ≤ 2ℓ + 1 < n/4 + 1. The remaining
  NE path from b has 2n − t ≥ 2n − ℓ − 1 > n steps. Also b ≠ 0, since f(b) > max f(Q) ≥ 0.
- Step 4: m = n − |P| ∈ (3n/4 − 1, n − 1], so k = m + 1 ∈ (3n/4, n]. ‖b‖_1 ≤ |P| < n/4 + 1, so b and k are in the range of Bad_3,
  and |Open_{m+1}(b)| > 2^{δ_D(m+1)} > 2^{(3/4)δ_D n}.
- Step 5: B4 applies (f ≤ f(b) on P). The glued walks P ⊕ γ' have |P| + m = n steps, are self-avoiding and open, and are
  pairwise distinct.
- P(Bad_3) ≤ (n/2+3)²(n/4+2)e^{−(3/4)δ_D n}: the box count covers the ℓ¹-ball, there are ≤ n/4 + 2 values of k, and B3 needs
  3n/4 ≥ n_D.
- Constants: 0.379^R ≤ 2.64e^{−0.00713n}; β^{2R+4} ≤ 0.9^{R+2} ≤ 0.9^{n/136+1}, and ln(1/0.9)/136 = 0.000775. With
  δ_1 = min(δ_D/2, 1/2000), each of the three terms is ≤ e^{−δ_1 n}/3 for large n, and 2^{δ_1 n} ≤ 2^{(3/4)δ_D n}.
- The failure event is exactly Bad_1 ∪ Bad_2 ∪ Bad_3, and the proof is deterministic off this union. Correct.
- The Remark's thresholds are right: B7 needs p < 1/81. B6 needs 8x_*² < 1, i.e. p < 0.0163, which is weaker.

Numerics (`check_B6_B1.py`, full chain with the proof's constants: n = 136R, R = 1, 2, 3, closed density 0.01, 0.05, 0.1;
138 configurations). Every step's assertions held:
- a ∈ A with a 2n-step open NE path existed in all 138 cases;
- 1 ≤ t ≤ ℓ + 1;
- P is a SAW from 0 to b with f ≤ f(b), |P| ≤ 2ℓ + 1 and |P| < n/4 + 1;
- m is in range;
- 40,200 sampled glued walks were open SAWs of exactly n steps;
- the exact count log₂|Open_{m+1}(b)|/(m+1) was ≥ 0.80 in every run (minimum 0.809, at closed density 0.1).

### Corollary B2 (P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ e^{−2√n}) — VALID
- N_n ≥ 1 ⇒ |C(0)| ≥ n + 1. If {0 ↔ ∂B_R} fails, then C(0) ⊂ B_{R−1}, which is finite.
- Γ_0 is *-connected by Timár's Lemma 2 (C(0) is finite and nn-connected). Its sites are closed: they are nn-adjacent to C(0)
  and not in it.
- Γ_0 surrounds 0: on any infinite path from 0, the first site after the last visit to C(0) is in Γ_0.
- |Γ_0| ≥ 2·max(#columns, #rows) ≥ 2√(n+1): the sites just beyond the extreme C(0)-sites of each column and row are in O(C(0)).
- Γ_0 contains some ρ_k with 1 ≤ k ≤ |Γ_0| − 1: a *-path from ρ_{−k'} to ρ_k needs ≥ k + k' steps.
- Sum: Σ_{ℓ≥ℓ_0} ℓ x_*^ℓ = x_*^{ℓ_0}(ℓ_0/(1−x_*) + x_*/(1−x_*)²) ≤ (1.278ℓ_0 + 0.355) x_*^{ℓ_0} ≤ 1.64 ℓ_0 x_*^{ℓ_0}, and
  ln(1/x_*) ≥ 1.5257.
- So the second term is ≤ e^{−3.04√(n+1)+O(ln n)}, and the total is ≤ e^{−2√n} for large n. Correct.

### Proposition B8 (reductions) — VALID
- (i): {1 ≤ N_n ≤ 2^{δn}} ⊂ ({0 ↔ ∂B_R} ∩ {N_n ≤ 2^{δn}}) ∪ ({C(0) finite} ∩ {1 ≤ N_n ≤ 2^{δn}}).
- (ii), on {Γ_0 = Γ}:
  - C(0) ⊂ I(Γ), which is finite because Γ is finite and surrounds 0.
  - N_n = N^{I(Γ)}_n, a function of the sites of I(Γ) only.
  - {Γ_0 = Γ} ∩ {1 ≤ N_n ≤ 2^{δn}} ⊂ {Γ all closed} ∩ {1 ≤ N^{I(Γ)}_n ≤ 2^{δn}}. These two events are independent (disjoint site
    sets), which justifies the factor p^{|Γ|}. The event {Γ_0 = Γ} itself also depends on I(Γ), but only the inclusion is used.
  - Σ_Γ p^{|Γ|} ≤ Σ_ℓ (ℓ−1)a(ℓ)p^ℓ ≤ x_*/(1−x_*)² = 0.355 < 0.36.
- (iii): the tail Σ_{ℓ>ηn} ℓ x_*^ℓ ≤ e^{−ηn} for large n; |Γ_0| ≥ 2√(n+1); Γ_0 ⊂ B_R off {0 ↔ ∂B_R}.
- Sanity checks (a)–(c) are correct. (a): in an induced tree a SAW is determined by its endpoint, so N ≤ (2n+1)² and
  P(N ≥ 1) ≤ (2n+1)² q^{n+1}. (b): for the corridor, P(N = 1) = q^{n+1}, so δ_F ≤ −ln q is necessary. (c) follows from (a).

### Lemma B9 (switches and bumps) — VALID
- Disjoint supports give index gaps ≥ 3 between switches, and no overlap of a switch's {k−1, k, k+1} with a bump's {i, i+1}. So
  every π^T is an open SAW with n + 2·#bumps ≤ 3n/2 steps.
- For T ≠ T', the first differing move acts at the same index in both walks (the earlier common bumps shift both equally). That
  index is ≤ ⌊n/2⌋ + 2(k'−1) ≤ n, and there one walk is off π and the other on π. So τ(T) ≠ τ(T').

Numerics (`check_B9_B11.py`): 4000 random instances (n = 4–40, k' up to 9). All 2^{k'} truncated walks were distinct open SAWs
of n steps, and the exact count gave N_n ≥ 2^{k'} for n ≤ 12.

### Lemma B11 (U-turn shortcuts) — VALID
- Gaps i_{j+1} ≥ i_j + 3 make the deleted pairs {i_j+1, i_j+2} disjoint from each other and from all kept corners W_{i_j}, W_{i_j+3}
  (this also holds when i_{j+1} = i_j + 3). Since W_{i_j} ~ W_{i_j+3}, each W^T is an open SAW with L − 2|T| ≥ n steps.
- At the least element j of T Δ T', both walks sit at W_{i_j} with the same index ≤ n − 1, and their next sites differ.

Numerics: 3000 random instances. All truncated walks were distinct and of the right length.

### Theorem B10 (weak Q1) — VALID WITH FIXES (F1, F2; both cosmetic, conclusion unchanged)
The S8 mechanism does not use δ constant, and with δ = t_n/n every step goes through:
- On ℰ_n, n + 1 − M_n < t_n + 1, so |S_π| < s_n = (t_n + 1)/c_Θ.
- Π_max(ω') = {σ ∈ Π_max(ω) : S_π ⊂ σ}, by the global comparison W'_σ ≤ M_n + Σ_{S}(1 − ω_z) = n + 1, with equality iff W_σ = M_n
  and S ⊂ σ. Hence ω' ∈ ℰ'_n and π ∈ Π_max(ω').
- ε = p_1^{s_n}: the preimages of (ω', F) agree with ω' off S, and ω' ≡ 1 on S.
- |𝒮| ≥ 1 and |𝒯(ω')| ≤ 2^{t_n} Σ_{j≤s_n} C(n+1, j).

Asymptotics:
- ln(e(n+1)/s_n) ≤ 1 + ln(n+1) − ln(√n/ln n) ≤ ½ ln n + ln ln n + 2, so s_n ln(e(n+1)/s_n) ≤ ½√n + √n(ln ln n + 2)/ln n + O(ln n)
  = ½√n + o(√n). t_n ln 2 and s_n ln(1/p_1) are o(√n).
- ℰ'_n ⊂ {1 ≤ N_n ≤ 2^{δ_1 n}} once t_n ≤ δ_1 n (on 𝒜_n, Π_max = the set of open SAWs).
- The B2 bound gives e^{−δ_1 n} + 1.64ℓ_0 x_*^{ℓ_0} ≤ 2e^{−3√n} (ℓ ↦ ℓx_*^ℓ is decreasing for ℓ ≥ 1). Hence
  P(ℰ_n) ≤ e^{(½+o(1))√n − 3√n + ln 2} ≤ e^{−2√n}.
- S14(a) with m = ⌊t_n⌋ + 1 gives n + 1 − m ≥ n − t_n, so P(M_n ≤ n − t_n) ≤ 40^{−⌊t_n⌋}.
- {|Π_max| ≤ 2^{t_n}} ⊂ ℰ_n ∪ {M_n ≤ n − t_n}.
- Final step: ln 40 = 3.689, so 40^{−⌊t_n⌋} ≤ e^{−3.689(t_n−1)} ≤ ½e^{−3t_n} once 0.689t_n ≥ 4.38; and e^{−2√n} ≤ ½e^{−3t_n} since
  t_n = o(√n). Correct.

Numerics (`check_B10.py`, c_Θ = 1, p_1 = 0.99, exact binomial sums up to n = 10^6):
- The ratio s_n ln(e(n+1)/s_n)/(½√n) is 2.18, 1.54, 1.43, 1.21 at n = 10³, 10⁶, 10⁸, 10²⁰. So the o(√n) term decays slowly
  (like (ln ln n + 2)/(½ ln n)), but the proof only needs the total S5 cost below √n − ln 2, which holds from n ≈ 10⁴.
- The binding threshold is e^{−δ_1 n} ≤ e^{−3√n}, i.e. n ≥ 9/δ_1² ≥ 3.6·10⁷ (much larger if δ_D is small). The statement is
  asymptotic, so this is harmless.

Fixes:
- **F1.** The bound Σ_{j≤s} C(N, j) ≤ (eN/s)^s (0 < s ≤ N) is true, but the justification given ("C(N, j) ≤ (eN/j)^j and
  s ↦ (eN/s)^s increases") only yields (⌊s⌋ + 1)(eN/s)^s. Replace it by the standard proof:
  Σ_{j≤s} C(N,j)(s/N)^s ≤ Σ_j C(N,j)(s/N)^j ≤ (1 + s/N)^N ≤ e^s, applied at ⌊s⌋, then use monotonicity of x ↦ (eN/x)^x on (0, N].
  Alternatively keep the extra factor e^{O(ln n)}, which is absorbed in o(√n).
- **F2.** Write the normalisation as min Θ = 0, max Θ = 1, not only "max Θ = 1". S14(a) uses ω ≥ 0 (W_π ≥ n + 1 − #closed sites),
  and the constant c_Θ in t_n refers to this scaling. NOTE §2 already fixes this normalisation, so this is wording only.

### Remaining text checked
- §5, "[proved] (ML-Fat) ⇒ (ML-Conf) ⇒ (ML-Sat), with rate min(δ, η)/2". **F3** (cosmetic): for (ML-Sat) the rate must also
  include B1's δ_1, i.e. min(δ, η, δ_1)/2, with threshold 2^{min(δ, δ_1)n}. The rate min(δ, η)/2 is right for (ML-Conf).
- §3.1 heuristic (rate √n is what the method gives), §3.3 "Use" paragraph, and §5 slack and near-maximal cases: correctly tagged
  [heuristic] or open. No overclaim.
- §4 numbers, spot-checked with an independent unpruned enumeration (`check_numerics_B.py`). All agree:
  - corner Hamiltonian counts 8, 52, 824 (3×3, 4×4, 5×5);
  - 5×5 centre: 456;
  - forcing example (5×5, holes (2,0), (1,4)): L_max = 22, N_22, N_21, N_20 = 1, 14, 140;
  - ladders 2×4 and 2×8: (N_{L_max}, N_{L_max−1}, N_{L_max−2}) = (4, 7, 10) and (8, 29, 70).

## 3. Literature / novelty check (searches run 2026-12-08; complements `audit_hostile.md` §Literature)

Searches:
- Web searches: (1) number of open SAWs in supercritical percolation, lower tail / large deviations; (2) Lacoin 2014; (3)
  Garet–Gouéré–Marchand "number of open paths"; (4) Fukushima–Junk 2022; (5) stretched-exponential bounds for open-SAW counts;
  (6) greedy lattice paths, number of maximisers; (7) quenched connective constant with lower-tail bounds; (8) recent
  non-directed extensions of DKNPS.
- arXiv API over https (the http endpoint returns empty pages; raw output in `/tmp/arxiv_hostileB.txt`, not kept):
  - "self-avoiding" ∧ "percolation cluster": 32 hits, almost all physics scaling studies at criticality or in disordered
    media, plus Lacoin 1203.6051;
  - "open self-avoiding": 0;
  - "self-avoiding" ∧ "supercritical percolation": 2 (Lacoin; a copolymer model);
  - "connective constant" ∧ percolation: 9 (Lacoin ×2; two Grimmett / Grimmett–Li papers on connective constants of
    graphs; 5 unrelated; none on lower tails);
  - "number of open paths": 4 (oriented ρ-percolation, Fukushima–Junk, trees, linear systems);
  - "open paths" ∧ "large deviation": 1 (chemical distance, Garet–Marchand 2004);
  - "maximal paths" ∧ "self-avoiding": 0; "greedy lattice path": 1; "self-avoiding" ∧ "last passage": 2 (complete graph;
    Chang–Zheng).

Findings:
- Lacoin, PTRF 159 (2014) 777–808 and J. Stat. Phys. 154 (2014). Main statements: lim sup Z_N^{1/N} is a.s. non-random on the
  infinite cluster (Prop. 1.1) and strictly below the annealed value in d = 2 (Thm 1.4). The paper also covers site percolation.
  These are upper bounds on the growth rate only. The existence of lim Z_N^{1/N} is left as a conjecture (Remark 1.2), and there
  is no lower-tail probability estimate.
- Garet–Gouéré–Marchand, Ann. Probab. 45 (2017): a.s. and L¹ convergence of (1/n) log N_n for *oriented* percolation on the
  survival event; no lower-tail estimate.
- Fukushima–Junk, PTRF 2022: concentration of log N_n (oriented) around its conditional mean at scale n^{1/2+δ} with probability
  ≤ c n^{−r} (Thm 3.1). This is polynomial, not exponential, and directed.
- DKNPS Thm 1 with Θ = {0,1} is exactly the directed input B3. The published version notes that δ depends only on the
  probabilities of min and max.
- No paper found that treats non-directed maximal paths (confirms `audit_hostile.md`).

Verdicts:
- **B1** (exponential lower-tail bound for the number of open n-step SAWs from 0, on {0 ↔ ∂B_{n/136}}, site percolation on ℤ²
  with q ≥ 0.99): **NEW AS FAR AS WE CAN TELL**. The method is a short combination of known tools: DKNPS Thm 1 (Bernoulli
  case), Durrett's oriented-percolation contour argument (Ann. Probab. 1984, adapted to sites), a detour argument around closed
  *-clusters (Timár/Kesten), and loop erasure plus gluing. An expert would regard it as a natural lemma.
- **B2** (rate e^{−2√n}): **NEW AS FAR AS WE CAN TELL** as a statement, but immediate from B1 and the classical e^{−c√n} bound
  on large finite clusters in 2D.
- **B10** (weak Q1: ≥ 2^{c_Θ√n/ln n} maximal SAWs except with probability e^{−3c_Θ√n/ln n}, d = 2, ν({max Θ}) ≥ 0.99): **NEW AS
  FAR AS WE CAN TELL**. It is the first unconditional statement towards the counting of maximal SAWs that we know of, but it is
  much weaker than Q1.
- B8, B9, B11: elementary reductions and local moves; new as statements, no independent weight.
- Q1, (ML-Sat), (ML-Conf), (ML-NM): open, unchanged.

## 4. Overall verdict

| Item | Verdict |
|---|---|
| A0 | VALID |
| B3 | VALID |
| B4 | VALID |
| B5 | VALID |
| B6 | VALID (cosmetic: say explicitly that the current axis position is open) |
| B7 | VALID |
| B1 | VALID |
| B2 | VALID |
| B8 | VALID |
| B9 | VALID |
| B11 | VALID |
| B10 | VALID WITH FIXES (F1 binomial-sum justification; F2 normalisation min Θ = 0, max Θ = 1) |
| §5 rate remark | F3: rate min(δ, η, δ_1)/2 for (ML-Sat) |

**Overall: VALID WITH FIXES.** All fixes are minor, fully specified above, and leave every conclusion unchanged. No
counterexample was found in any numerical test (scripts in `code_hostileB/`; all ran without assertion failure).

What this does and does not establish:
- Established: (ML-Sat) holds with exponential rate on {0 ↔ ∂B_{⌊n/136⌋}} (B1), and with rate e^{−2√n} unconditionally (B2).
- Established: Q1 holds in the weak form of B10 for every finite law with ν({max Θ}) ≥ 0.99 in d = 2.
- Not established: the exponential-rate statements (ML-Conf), (ML-Sat) and Q1. The confined, near-maximal case (ML-NM) remains
  the smallest missing piece, as constructor B states.

Novelty: B1, B2 and B10 are NEW AS FAR AS WE CAN TELL, but modest.
