Curated by Paata Ivanisvili

# Second independent reading: N199, N200, N201, N202 (persistence, permanence, global attractor conjecture)

**Verdict (first version, 21 December 2026): all four SOLVED (preprint).** I read the complete human-readable proofs line by line, re-derived them (Section 3), and found no gap. No formalization was used as an argument.

| sheet | answer | proof that was read |
|---|---|---|
| N199 persistence, weakly reversible, constant rates | yes; also permanence, also for rates that vary in time | [M1] Theorem 1.1; [M2] Theorem 1.1; variable rates: [Mi] or [Co] |
| N200 persistence, endotactic, variable rates | yes, with permanence | [M1] §2 + [Mi] §§2–5; independently [Co] §§2–5 |
| N201 permanence, endotactic, variable rates; footnote: power-law | yes, also for real exponents of any sign | as N200; real exponents of any sign: [Co] Proposition 6.1, or [Mi] with fix F1 |
| N202 global attractor conjecture | yes | [M1] Theorem 1.1 + classical entropy argument (Section 4) |

*Independence.* Report A was not opened before this verdict was written. I had read the block N199–N202 of `sweep2_G.md` for an earlier task (it contains no reading of these proofs), and the sheets in their state of 21 December, 22:15 PT; later edits of the sheets were not read before the verdict.

## 1. Sources (all unrefereed)

- **[M1]** *Boundedness and persistence of weakly reversible mass-action systems*, manuscript without named human authors, 25 September 2026, DOI 10.83295/uqxj-jw3d. PDF md5 9f488ab6…; read from the TeX source, all three sections.
- **[M2]** *Uniform permanence in weakly reversible mass-action systems*, manuscript without named human authors, 5 October 2026, DOI 10.83295/22ah-eh9h. PDF md5 1db8f22e…; read completely (TeX).
- **[Mi]** M. Mislan, *Endotactic permanence and quantitative recovery with vanishing reverse rates*, 17 October 2026, version 1.0, DOI 10.5281/zenodo.23442568 (record 23442569). PDF md5 f1f1064f…; Part I read completely (TeX). Extensive automated assistance disclosed.
- **[Co]** T. Correia, *Constructive quantitative permanence, …*, 13 December 2026, version 1.0, DOI 10.5281/zenodo.25154257 (record 25154258). PDF md5 64d5b683…; Sections 1.2, 2–5 and Proposition 6.1 read (TeX). Automated assistance disclosed; one named human author.
- **[Cr]** G. Craciun, arXiv:1501.02860v3, 23 September 2026: used for comparison only.

[M2] and [Mi] use the affine lemma of [M1] (Lemma 2.1, Corollary 2.2); [M2] reproves it. [Co] is self-contained and constructs the same kind of barrier in a different, explicit way. So there are two independent proofs of the decisive step.

## 2. What is proved

**Theorem.** Let E be a finite set of reactions e = (y_e, v_e), y_e, v_e ∈ ℝ^d, S = span{v_e}, 0 < k₋ ≤ k₊. Assume that the network is endotactic:
(W) if w ∈ ℝ^d and w·v_e < 0, then there is j ∈ E with w·v_j > 0 and w·y_j < w·y_e.
Let c ∈ ℝ^d_{>0} and P = (c+S) ∩ ℝ^d_{>0}. Then there is a compact convex set K ⊂ P such that for every measurable κ: [0,∞) → [k₋,k₊]^E every solution of
(∗) x′ = Σ_e κ_e(t) x^{y_e} v_e, x(0) ∈ P,
is unique, exists for all t ≥ 0, does not leave K after it has entered it, and is in K for all t ≥ T; T depends only on the network, k₋, k₊, P and a compact subset of P that contains x(0).

*(W) is the definition of the sheets.* Definition 4.3 of the source says: no reaction whose source minimizes w·y over R_w = {e : w·v_e ≠ 0} has w·v_e < 0. If this holds and w·v_e < 0, then w·y_e is not minimal over R_w, and a minimizer j has w·v_j > 0, w·y_j < w·y_e. Conversely a minimizer with w·v_e < 0 would have no j as in (W). *Weakly reversible networks satisfy (W):* on a directed path from y′_e (level < w·y_e) back to y_e the first step that changes the level upwards has a source of level < w·y_e.

## 3. Re-derivation of the proof

Notation: h ∈ (0,1); h^p = (h^{p_1},…,h^{p_m}); μ(p) = min_i p_i; 𝟏 = (1,…,1). A *label* is a pair (r,c), r ∈ ℝ^m, c = c(h). For a finite set Λ of labels, (r,c) is *active* at x if r·x+c(h) = min_Λ(r′·x+c′(h)).

**Lemma A** ([M1] Lemma 2.1). *Let a < b and let E: [a,b]^m → (0,∞) be an arbitrary function. There is a finite set Λ of labels with r ∈ [a,b]^m and c(h) = −Σ h^γ (finite sum, all γ > a) such that: (★) if h_ν → 0, p^ν → p ∈ [a,b]^m (p^ν ∈ ℝ^m) and a fixed (r,c) ∈ Λ is active at h_ν^{p^ν} for all ν, then |p−r|_∞ < E(r).*

*Proof.* Induction on m.
(a) *Local families.* Let t ∈ [a,b]. If m = 1 or t = b, Λ_t = {(t𝟏,0)}. Otherwise start with (t𝟏,0) (type 0) and for k = 1,…,m−1 choose β_k with t < β_k < b, β_k < β_{k−1}, β_k−t < E(r) for the finitely many slopes r of type k−1. For every U with |U| = k apply the lemma in dimension k to [β_k,b]^U with tolerance s ↦ E(r(s)), r(s) = s on U, t off U; every label (s,d) obtained gives the label (r(s), −h^{β_k}+d(h)) of type k.
(b) *Choose ρ_t > 0 smaller than all E(r), r a slope of Λ_t, and smaller than all β_k−t. Then (★) holds for Λ_t for all p with |μ(p)−t| < ρ_t.* (This explicit choice is mine; [M1] gets ρ_t from a compactness argument, which is also correct.) If m = 1, p = μ(p). If t = b, all p_i are in (b−ρ_t,b]. Otherwise let (r,c) be active along the sequence, U = {i : r_i ≠ t}, k = |U|.
 – k ≥ 1: comparison with (t𝟏,0) gives Σ_U(r_i−t)x_i ≤ (1+o(1))h^{β_k} with r_i−t ≥ β_k−t > 0. If p_i < β_k for some i ∈ U, then x_i/h^{β_k} → ∞, a contradiction. So p_i ≥ β_k on U. The labels with the same U differ only in (s,d), so (s,d) is active at x_U in the k-dimensional family, and p_U ∈ [β_k,b]^U; hence |p_i−r_i| < E(r) on U.
 – k ≤ m−2, i ∉ U: suppose p_i > β_{k+1}. All limits on U∪{i} are > β_{k+1}. A type k+1 label with raised set U∪{i} has value −(1+o(1))h^{β_{k+1}} relative to (t𝟏,0), the active one has a value ≥ −(1+o(1))h^{β_k} (or 0 if k = 0), which is larger, a contradiction. So −ρ_t < μ(p)−t ≤ p_i−t ≤ β_{k+1}−t < E(r).
 – k = m−1: for the only i ∉ U, μ(p) < t+ρ_t < β_k ≤ p_l for l ∈ U; so p_i = μ(p) and |p_i−t| < ρ_t < E(r).
(c) *Gluing.* Cover [a,b] by finitely many I_t = (t−ρ_t,t+ρ_t), none contained in another, with centres t_1 < … < t_N. Both end points of the intervals then increase with j, consecutive intervals overlap, and one can choose q_j ∈ I_{t_j}∩I_{t_{j+1}}, t_j < q_j < t_{j+1}. With q_0 = a, q_N = b: [q_{j−1},q_j] ⊂ I_{t_j}. Let Λ be the union of the Λ_{t_j}, with −Σ_{l<j}h^{q_l} added to the offsets of level j. Let (r,c) of level j (local offset c) be active along a sequence. If μ(p) > q_j, compare with (t_{j+1}𝟏,0): the difference is (r−t_{j+1}𝟏)·x+c(h)+h^{q_j} = (1+o(1))h^{q_j} > 0, since all exponents in c are > t_j+ρ_{t_j} > q_j; contradiction. If μ(p) < q_{j−1}, compare with (t_{j−1}𝟏,0): the difference is (r−t_{j−1}𝟏)·x+c(h)−h^{q_{j−1}}, all coefficients are ≥ t_j−t_{j−1} > 0, one x_i/h^{q_{j−1}} → ∞, and c(h) = o(h^{q_{j−1}}); contradiction. So μ(p) ∈ [q_{j−1},q_j] ⊂ I_{t_j} (closed cell in an open interval: equality at a cut is harmless), and (b) applies, since activity in Λ implies activity in the family of level j. ∎

**Corollary** ([M1] Corollary 2.2). *There is h₁ > 0 such that for all 0 < h < h₁, p ∈ [a,b]^m and all labels active at h^p: |p−r|_∞ < E(r).* Otherwise take h_ν → 0, p^ν ∈ [a,b]^m with |p^ν−r_ν| ≥ E(r_ν); pass to a constant label and p^ν → p; (★) is violated. (E is evaluated at one fixed slope, so no continuity is needed.)

**Order of the choices.** V := {e_1,…,e_d} ∪ {y_e−y_{e′} ≠ 0}, E(r) := min({½} ∪ {|r·v|/(2|v|₁) : v ∈ V, r·v ≠ 0}) → Λ (Lemma A on [−1,1]^d) → H := min({1} ∪ {½|r·v| : (r,c) ∈ Λ, v ∈ V, r·v ≠ 0}) > 0 → h₁ → (rates) h₂ → (class) h_c → h₀. H depends on Λ only, not on h.

For 0 < h < h₁, x = h^p ∈ B_h := [h,1/h]^d, (r,c) active at x and v ∈ V with r·v ≠ 0: |(p−r)·v| < E(r)|v|₁ ≤ ½|r·v|. Hence
(3.1) sgn(p·v) = sgn(r·v), |p·v| ≥ H; in particular r·y_j < r·y_e implies x^{y_e} ≤ h^H x^{y_j}, and |p_i| < H implies r_i = 0.

**Drift.** Let F_h(x) = min_Λ(r·x+c(h)). For r not orthogonal to S let j be the reaction of (W) for the adverse reaction (r·v_e < 0) with the lowest source; if there is no adverse reaction, any j with r·v_j > 0. If such an r is active at x ∈ B_h, then for all κ ∈ [k₋,k₊]^E, by (3.1),
(3.2) r·Σκ_ex^{y_e}v_e ≥ x^{y_j}(k₋ r·v_j − h^H k₊Σ_{r·v_e<0}|r·v_e|) ≥ ½k₋(r·v_j)h^{|y_j|₁} ≥ δ_h > 0 for h < h₂,
because x^{y} = h^{p·y} ≥ h^{|y|₁}, exponents of any sign. If r ⊥ S the left side is 0.

**Plateau.** Let |log c/log h|_∞ < H for 0 < h ≤ h_c. By (3.1) all labels active at c have r = 0. So M_h := F_h(c) is the value of a constant label, F_h ≤ M_h on ℝ^d, and C_h := {F_h = M_h} = ⋂_Λ{r·x+c(h) ≥ M_h} is closed and convex. If x = h^p ∈ C_h∩B_h, the constant label is active at x and |p|_∞ < E(0) = ½. So C_h∩∂B_h = ∅, and by convexity (c ∈ int B_h) C_h ⊂ int B_{√h}: compact. If x ∈ P∩B_h∖C_h, no label with r ⊥ S is active at x, since it is constant on c+S with value ≥ F_h(c) = M_h > F_h(x).

**Invariance and existence.** On compact subsets of ℝ^d_{>0} the right side of (∗) is measurable in t, bounded and Lipschitz in x uniformly in t: local existence and uniqueness (Carathéodory), continuation as long as x stays in a compact subset, x(t) ∈ c+S. Let x(t) ∈ B_h on an interval; g(t) = F_h(x(t)) is locally absolutely continuous. At almost every interior t the functions x, g and all r·x+c are differentiable and (∗) holds; if (r,c) is active at such a t, the function r·x+c−g is ≥ 0 and vanishes at t, so g′(t) = r·x′(t). By (3.2) g′ ≥ 0 a.e., and g′ ≥ δ_h a.e. where x(t) ∈ P∖C_h. If x(t₀) ∈ C_h∩P, then g = M_h as long as x stays in B_h; a first point on ∂B_h would be in C_h∩∂B_h = ∅. So x stays in the compact set C_h∩(c+S) for all later times.

**Descent.** Fix h₀ < min(h₁,h₂,h_c), h_n = h₀^{2^n}. C_{h_{n+1}} ⊂ B_{h_n}. A solution in C_{h_{n+1}}∩P stays there, hence in B_{h_n}, and g = F_{h_n}(x(t)) grows at rate ≥ δ_{h_n} until x ∈ C_{h_n}; since F_{h_n} is bounded on B_{h_n}, this takes at most a time D_n that depends only on n. If Q ⊂ P is compact, there is N with |log x/log h_N|_∞ < H on Q; then all labels active at x at scale h_N are constant, so F_{h_N}(x) = M_{h_N} (a constant label has a value ≥ M, and F ≤ M), i.e. Q ⊂ C_{h_N}. So every solution from Q is in K := C_{h₀}∩(c+S) for t ≥ D_0+…+D_{N−1}. K is compact, convex, contained in P and invariant. ∎

For constant rates and weakly reversible networks [M1], [M2] prove (3.2) with the return path instead of (W): order the values of r·y, consider the cut between two consecutive values; if an edge goes down through the cut, its return path contains an edge that goes up, whose source has a lower level than all sources of descending edges; so one ascending flux dominates the sum of all descending ones if h^HΣκ < min κ. Summation over the cuts gives r·f ≥ 0, and > 0 if r is not orthogonal to S.

## 4. From persistence to the global attractor conjecture (N202)

Let x* > 0 be a complex-balanced equilibrium and w_{y→y′} = κ_{y→y′}x*^y.
1. *Weak reversibility.* w is a positive circulation. If an edge u → u′ had no return path, let R be the set of vertices reachable from u′; no edge leaves R, u → u′ enters it, so the net flux into R is positive, a contradiction.
2. *Entropy.* V(x) = Σ(x_i log(x_i/x*_i)−x_i+x*_i), u = log(x/x*). Since e^α(β−α) ≤ e^β−e^α, with equality only for α = β, V̇ = Σw_{y→y′}e^{u·y}u·(y′−y) ≤ Σw_{y→y′}(e^{u·y′}−e^{u·y}) = 0 by complex balance; equality if and only if u ⊥ S.
3. *Uniqueness.* If x, x̃ are in one positive class and log(x/x*), log(x̃/x*) ⊥ S, then Σ(x_i−x̃_i)(log x_i−log x̃_i) = 0, so x = x̃.
4. *Convergence.* By [M1], Theorem 1.1 (or Section 3), the trajectory stays in a compact subset of ℝ^d_{>0}. Its ω-limit set is non-empty, invariant and contained in the class; V is constant on it, so V̇ = 0 there, and by 3 it is one point. By 2 this point is an equilibrium: on every linkage class e^{u·y} is constant, and Σw(y′−y) = 0 over the class. So every trajectory in the class converges to the same point c_Σ. This also gives the existence of c_Σ. ∎

## 5. Exact match with the sheets

- **N199.** Asked: "Any weakly reversible mass-action system is persistent", complexes in ℤ^d_{≥0}, constant rates, lim inf c_i(t) > 0 for every positive trajectory. [M1] Theorem 1.1: for every d, every finite weakly reversible network, all positive constant rates and every x⁰ > 0 the solution is global and ε ≤ x_i(t) ≤ 1/ε for all t ≥ 0. This is more than what is asked. The stronger "natural strengthening" on the sheet (permanence on every class) is [M2] Theorem 1.1 for constant rates and [Mi] Theorem 2.2 for rates in a fixed interval. **Everything is answered.**
- **N200.** Asked: every endotactic κ-variable system with κ piecewise differentiable, values in (η,1/η), is persistent. Contained in the Theorem (κ measurable, values in [η,1/η]). **Everything is answered.**
- **N201.** Asked: permanence for the same systems, on every stoichiometric compatibility class; "Same for power-law", i.e. sources in ℝ^d with real exponents and arbitrary reaction vectors. The Theorem covers this, with a compact convex invariant absorbing set. For exponents ≥ 0 this is [Mi] Theorem 2.2, for all real exponents [Co] Proposition 6.1. **Everything is answered.**
- **N202.** Asked: c_Σ attracts int(Σ) for every complex-balanced system and every class. Section 4. **Everything is answered.**

## 6. Table of the proofs in the sources

*(first version; to be completed)*

| statement | verdict | what was checked |
|---|---|---|
| [M1] Lemma 2.1 | VALID | Section 3, Lemma A; closedness of A_λ by a diagonal choice of points; compactness of B_t; my explicit ρ_t confirms the result without it |
| [M1] Corollary 2.2 | VALID | Section 3 |
| [M1] Lemma 3.1 (cuts) | VALID | every source of a descending edge is above the cut, the source of the chosen ascending edge is below; summation by parts over the gaps |
| [M1] Lemma 3.2 (right derivative) | VALID | inactive branches keep a gap; g+ετ cannot have its maximum before the end |
| [M1] Proposition 3.3, Theorem 1.1 | VALID | Section 3 (plateau, first exit) |
| [M1] Corollary 3.4, Remark 3.5 | VALID | Brouwer for φ_{1/n}; Section 4 |
| [M2] §2 | VALID | same lemma, same proof as [M1] §2 |
| [M2] Propositions 3.1, 3.2, Lemma 3.3 | VALID | constant label has the least constant value; strictness if r is not ⊥ S, because some reaction crosses a cut; uniform δ_h by compactness of {x ∈ B_h : label active} |
| [M2] §4 | VALID | h_{j+1} = min(√h_j, h_P) reaches h_P after finitely many steps; no nesting of the plateaux is used |
| [Mi] Definition 2.1 | VALID | equivalent to Definition 4.3 of the source, Section 2 |
| [Mi] Lemma 3.1 | VALID | quoted from [M1] with correct hypotheses |
| [Mi] Lemmas 4.1, 4.2, (drift), (margin) | VALID | Section 3; exponents ≥ 0 are used only in x^y ≥ h^{D_*} |
| [Mi] §5, Theorem 2.2 | VALID | measurable rates: a.e. derivative of the envelope; h_n = h₀^{2^n}; uniform T_Q |
| [Co] Lemma 2.2 | VALID | both competitors are leaves; lost offsets; swap of coordinates; margins ≥ η_b |
| [Co] §3 (Farey tree) | VALID | unimodular neighbours, \|q−t\| = 1/(P_i(d₀+d₁)), separation ≥ 1/(8R²), error < 1/(2LP_n) |
| [Co] §§4, 5, Theorem 1.2 | VALID | b^M = C^{2R}, b^{MH} = C; (2T)^R ≤ T^{2R}; geometric series |
| [Co] Proposition 6.1 | VALID | compactness on [u,1] with radii below E(r), below the first later cut and below the distances to the end points |

**Fixes (none concerns a gap).** F1. [Mi] treats exponents ≥ 0 in the conventional proof and refers to a formalization for signed real exponents. The proof covers them if D_* is replaced by max_e|y_e|₁ and V contains the differences of the sources; see (3.2). F2. [Co] quotes Gopalkrishnan–Miller–Shiu with wrong bibliographic data (correct: SIAM J. Appl. Dyn. Syst. 13 (2014) 758–797).

## 7. Attempts to refute

*(in progress)*

## 8. Provenance, objections, later versions

*(in progress)*

## 9. Proposed text for the sheets

*(in progress)*

## 10. Comparison with report A

*(to be written after the verdict)*
