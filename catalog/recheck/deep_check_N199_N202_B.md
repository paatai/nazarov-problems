Curated by Paata Ivanisvili

# Second independent reading: N199, N200, N201, N202 (persistence, permanence, global attractor conjecture)

**Verdict: all four SOLVED (preprint).** I read the complete human-readable proofs line by line, re-derived them (Sections 3, 4), and found no gap. No formalization was used as an argument. First version Monday 21 December 2026, 22:42 PT; this version 23:21 PT.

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
- **[Co]** T. Correia, *Constructive quantitative permanence, …*, 13 December 2026, version 1.0, DOI 10.5281/zenodo.25154257 (record 25154258). PDF md5 64d5b683…; Sections 1.2 (Theorem 1), 2–5 and Proposition 6.1 read (TeX, compared with the PDF). Automated assistance disclosed; one named human author.
- **[Cr]** G. Craciun, arXiv:1501.02860v3, 23 September 2026: not used for the verdict; Section 8 read afterwards for the comparison (Section 10).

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

| statement | verdict | what was checked |
|---|---|---|
| [M1] **Lemma 2.1** (affine approximation) | VALID | every step as in Section 3, Lemma A. *Step 1:* only finitely many values of E are used to choose β_k; the inner tolerance s ↦ E(r(s)) is again arbitrary, so the induction hypothesis applies. *Step 2:* no strict inequality is needed at p_i = β_k or p_i = b, because the inner sequence may approach the cube from outside. *Step 3:* the set of limits A_λ is closed (diagonal choice of actual active points), so B_t is compact and does not meet {μ = t}. *Step 4:* L_j, R_j and the centres have the same order, consecutive intervals overlap, q_j ∈ I_{t_j}∩I_{t_{j+1}}. Second proof of Step 3 with an explicit radius: Lemma A (b) |
| [M1] Corollary 2.2 (uniform in p) | VALID | the bad labels have a constant subsequence, E is evaluated at one slope |
| [M1] (3.1)–(3.9), order of choices | VALID | D → E → Λ → H, h₀ → h; H depends on the slopes only; h also depends on x⁰ and on the rates |
| [M1] Lemma 3.1 (cuts) | VALID | the source of every descending edge is above the cut, the source of the chosen ascending edge below it, so w_z ≤ δw_u for all of them, also in other linkage classes; summation by parts over the gaps α_{j+1}−α_j |
| [M1] Lemma 3.2 (right derivative of a minimum) | VALID | inactive branches keep a positive gap for a short time; g+ετ has positive right derivative, so its maximum is at the right end |
| [M1] Proposition 3.3, Theorem 1.1 | VALID | F ≤ M because a zero slope is active at x⁰; {F = M}∩∂B_h = ∅ since E(0) = ½; convexity; first exit; a bounded field gives a limit at a finite end time |
| [M1] Corollary 3.4 (equilibria) | VALID | fixed points of φ_{1/n} on K∩(x⁰+S), mean value of f along short arcs |
| [M1] Remark 3.5 (complex balance) | VALID | complete argument in Section 4 |
| [M2] Lemma 2.1, Corollary 2.2 | VALID | same statement and proof as in [M1] |
| [M2] Propositions 3.1, 3.2 | VALID | C_h ⊂ int B_{√h}; a label with r ⊥ S has on P a value ≥ F_h(c), so it is not active off the plateau; strictness: if r is not ⊥ S, some reaction crosses a cut; uniform δ_h because {x ∈ B_h : λ active} is compact |
| [M2] Lemma 3.3, §4, Theorem 1.1 | VALID | finite entry from F_h ≤ M_h; h_{j+1} = min(√h_j, h_P) reaches h_P after finitely many steps; the plateaux need not be nested |
| [Mi] Definition 2.1 | VALID | equivalent to Definition 4.3 of the source (Section 2) |
| [Mi] Lemma 3.1, (3)–(5) | VALID | quoted from [M1] with the right hypotheses (m = d, [−1,1], tolerance (2)) |
| [Mi] Lemma 4.1, (6), (7) | VALID | the witness for the lowest adverse source lies below all adverse sources; the lengths r·ν_e are kept; δ_h depends on the network and the rate box only |
| [Mi] Lemma 4.2 | VALID | as [M2] Propositions 3.1, 3.2 |
| [Mi] §5.1 (measurable rates) | VALID | Picard map with bounds uniform in the history; F_h∘x is absolutely continuous; at a.e. t *every* active branch has the derivative of the envelope, so no measurable selection is needed |
| [Mi] §§5.2–5.4, Theorem 2.2 | VALID | h_n = h₀^{2^n}, C_{n+1} ⊂ int B_{h_n}; one N for a compact set Q; T_Q does not depend on the history |
| [Co] Lemma 2 | VALID | both competitors are leaves of the tree; lost offsets at most (J+1)b^{−ℓ} and Jb^{−ℓ−1}; swap of two species; all margins exceed η_b since b ≥ 2(J+2n+1)/s |
| [Co] §3 (explicit slopes) | VALID | neighbours in a Farey sequence are unimodular; \|q−t\| = 1/(P_i(d₀+d₁)) < 1/(4LP_n); first later cut ≥ q⁺+1/(8R²), M = 16R²; error < 1/(2LP_n); \|r·v\| ≥ 1/P_n for integer exponents |
| [Co] §§4, 5, Theorem 1 | VALID | b^M = C^{2R}, b^{MH} = C; {X ≤ C} ⊂ K(C) ⊂ {X < C^R}; (2T)^R ≤ T^{2R} for T ≥ 2; geometric series for the entry time |
| [Co] Proposition 6.1 (all real exponents) | VALID | compactness on [u,1] with radii smaller than E(r) for all leaves, than the distance to the first later cut and than the distances to u and 1 (so u and 1 are centres); then M large |

**Fixes (none concerns a gap).**
F1. [Mi] writes the proof for exponents ≥ 0 and refers to a formalization for negative ones. That reference is not needed: the proof is valid for all real exponents if D_* is replaced by max_e|y_e|₁ (since |p·y| ≤ |y|₁ for p ∈ [−1,1]^d); V needs only the coordinate vectors and the differences of the sources. See (3.2).
F2. [Co] quotes Gopalkrishnan–Miller–Shiu with wrong bibliographic data; correct: SIAM J. Appl. Dyn. Syst. 13 (2014) 758–797.

## 7. Attempts to refute

1. *Known non-persistent or unbounded systems violate the hypotheses.* Lotka–Volterra A → 2A, A+B → 2B, B → 0: for w = (1,0) the reaction A+B → 2B has w·v = −1, source level 1, and the only reaction with w·v > 0 (A → 2A) has source level 1, not lower; (W) fails. 2A → 3A (blow-up): (W) fails for w = −1. Rates without a positive lower or finite upper bound (A ⇌ 2A with both rates e^{−t}; 0 ⇌ A with birth rate 1+t) are not permanent and are excluded by the rate interval.
2. *Two linkage classes where the entropy fails.* 3X ⇌ 2X+Y, X+2Y ⇌ 3Y, 4X ⇌ 4X+Y (Boros–Hofbauer 2020, Section 7.1; equilibrium at the origin; the entropy is not monotone in any neighbourhood of 0). At x = h^p with p₁ ≈ p₂ > 0 the rule (3.1) for v = (1,−1) forces r₁ = r₂ for every active slope: the four cubic reactions, whose sign is not controlled there, contribute exactly 0, and r·x′ = r₂x⁴(κ₅−κ₆y) > 0. This is the mechanism of the proof: near-ties are turned into exact ties. A smooth function with gradient p instead of r (the entropy) fails exactly here.
3. *Can the rule (3.1) be satisfied by a finite concave family at all?* I built the family of Lemma A for d = 2 with the explicit radii ρ_t (exact rational slopes, cuts and radii; own program, kept in /tmp) and tested it.
 – *Lemma A in the limit h → 0* (exact comparison of the exponents; the lemma depends on V only). V = {(1,0),(0,1),(1,2),(1,−2)}: 71 local families, 2739 labels, H = 0.0042. At 700 points p ∈ [−1,1]² (random; on the lines p·v = 0 or 10^{−2} to 10^{−9} away from them; coordinates equal or almost equal to cuts and centres) every active label satisfies |p−r|_∞ < E(r) (largest quotient 0.854) and (3.1).
 – *An endotactic network:* 0 → A, 2A → A, A+B → A+2B, A+3B → A+2B. It is not weakly reversible and not strongly endotactic (for w = (0,1) the reaction vectors of both lowest sources 0 and 2A are orthogonal to w); (√(κ₁/κ₂),0) is a boundary equilibrium. V: coordinate vectors and the differences (1,±3) between witnesses and adverse sources, which is all that (3.2) needs. 4538 labels, H = 0.0023. At h = 10^{−4000} (8000 digits), 120 points: every active label satisfies |p−r|_∞ < E(r) (0.820) and (3.1); r·x′ > 0 for the worst rates in [1/5,5]; plateau points have |p|_∞ < ½.
 – *The network of item 2.* V: coordinate vectors and (1,−1); this suffices for reversible networks, because the reverse reaction can serve as a separate witness for each adverse one. 1982 labels, H = 0.0069, h = 10^{−4000}: the same at 100 points (0.824) and at 6 points where two labels are active; no non-positive flux.
 – *Dynamics* with rates that jump between 1/5 and 5 (at random; or chosen at each step so as to drive the state outwards, or to lower the smallest coordinate), 24 starts in [10^{−3},10³]^d: after a transient the endotactic network above and the three-species network of [Mi], Section 7, stay in [0.19,5.2]^d, the network of item 2 in [0.004,160]².
4. *Constant H.* If H could only be chosen depending on h, the comparison h^H·const < 1 would fail. H is computed from the finite set of slopes, which is fixed before h (0.0042, 0.0023, 0.0069 in the examples).
5. *Scales.* The argument gives no bound that is uniform over all classes, and it must not: for 0 ⇌ X+Y the equilibrium in the class x−y = c has min(x,y) ~ 1/|c|. The statement (one K for each class) is consistent with this.

## 8. Provenance, objections, later versions

- **[M1], [M2].** Public since 6 October 2026, each in one version (1.0.0); the PDF files were not changed since then (repository history and landing pages checked on 21 December 2026). The repository marks withdrawn papers in their description files; these two carry no such notice. No named human authors, machine-generated text (disclosed), not refereed. A formalization of the theorem of [M1] exists; it was not used here.
- **[Mi].** Version 1.0 of 17 October 2026; the same text in a preprint server, 2610.00321v1, 20 October 2026. No later version. Extensive automated assistance under human direction (disclosed), not refereed.
- **[Co].** Version 1.0 of 13 December 2026, no later version. One named author, automated assistance disclosed, not refereed. It gives the priority for the qualitative theorem to [Mi] and proves everything again without using [M1], [M2], [Mi].
- **Reactions.** E. Feliu (arXiv:2610.11679, 8 October 2026): the proofs "still await validation by the mathematical community". D. Cappelletti, G. Cuniberti (arXiv:2611.32819v2, 1 December 2026; positive recurrence of weakly reversible stochastic networks) call [M2] a recently proposed proof; their Proposition 6.3 "adapts the affine approximation" of [M1], Lemma 2.1 and Corollary 2.2, with "a self-contained proof". So a variant of the decisive lemma was proved again by researchers of the field. Liu–Huang (arXiv:2612.13307, 8 December 2026) use the theorem of [M1] through its formalization and say that it is not refereed. A public list of such results (last update 16 December 2026): no expert review, no revision.
- **No objection, correction or withdrawal was found.** Searches on 21 December 2026: four web searches on objections, gaps and verification; issue search of the repository of [M1], [M2] (0 hits for "permanence" and for "mass-action"); landing pages and version lists of all four deposits; arXiv, eight queries on weakly reversible, endotactic, complex-balanced and persistent mass-action systems, all titles since 1 October 2026 read.
- **An older claim.** E. August, M. Barahona (IFAC Proceedings Volumes 43 (2010), no. 6, 42–47) stated boundedness and persistence with a wrong proof. The counterexample to their argument in [M1] is correct: for 2A ⇌ B with rates 1 at (a,b) = (T,T³), ab → ∞ but (a+b)′ = b−a² = T³−T² > 0.
- The curator of the collection is not an author of any of these texts.

## 9. Proposed text for the sheets

All four: `\textbf{Literature status:} SOLVED (preprint).` The items "why it is not counted as solved", "claimed solution (why UNCLEAR)" and "what remains open" are removed; the refereed partial results stay as history. (On the N201 sheet the sentence that nothing beyond d = 2 was known for real exponents was wrong already before: Gopalkrishnan–Miller–Shiu and Boros–Hofbauer allow real exponents.)

**Common status sentence:** *Not refereed; automated assistance disclosed by the authors (\cite{M1}, \cite{M2} have no named human authors). Proof checked independently twice by this project, line by line; no formalization was used in the check.*

**N199.**
```latex
\item \textbf{Solution: the conjecture is true.} \cite[Theorem~1.1]{M1} (25 September 2026, version~1): for every finite weakly
reversible network with any number of species, all positive constant rates and every positive initial state the solution exists for all
$t\ge0$ and $\varepsilon\le c_i(t)\le1/\varepsilon$ for some $\varepsilon\in(0,1)$. Permanence on every positive class is also true:
\cite[Theorem~1.1]{M2} for constant rates, \cite[Theorem~2.2]{Mis} and \cite[Theorem~1]{Cor26} for rates that vary in a fixed interval.
\item \textbf{Idea.} There is a concave function $F_h(x)=\min_\lambda(r_\lambda\cdot x+c_\lambda(h))$ with a fixed finite set of slopes
such that, for small $h$, every slope $r$ active at $x=(h^{p_1},\dots,h^{p_d})$, $\|p\|_\infty\le1$, satisfies: if $r\cdot(y-z)\ne0$ for
complexes $y,z$, then $p\cdot(y-z)$ has the same sign and $|p\cdot(y-z)|\ge H$, where $H>0$ does not depend on $h$; the same for the
coordinates. Weak reversibility gives $r\cdot\dot x\ge0$. So $\{F_h=\max F_h\}$, a compact convex polytope in $(0,\infty)^d$, is invariant,
and it contains any given positive point if $h$ is small.
```
**N200.**
```latex
\item \textbf{Solution: the conjecture is true, with permanence.} \cite[Theorem~2.2]{Mis} (17 October 2026), based on
\cite[Lemma~2.1, Corollary~2.2]{M1}; independently \cite[Theorem~1]{Cor26} (13 December 2026), with explicit constants. For every
endotactic network with any number of species and all measurable rates with values in $[\eta,1/\eta]$, every positive stoichiometric class
contains one compact convex set that is forward invariant and that every trajectory in the class enters; the entry time is uniform for
compact sets of initial states and for all such rates.
```
**N201.**
```latex
\item \textbf{Solution: the conjecture is true, also for power-law systems.} \cite[Theorem~2.2]{Mis} (17 October 2026), based on
\cite[Lemma~2.1, Corollary~2.2]{M1}, for real exponents $\ge0$; independently \cite[Theorem~1, Proposition~6.1]{Cor26} (13 December
2026), for all real exponents. In every positive stoichiometric class there is one compact convex set that is forward invariant and absorbs
all trajectories, uniformly for compact sets of initial states and for all measurable rates with values in $[\eta,1/\eta]$.
```
**N202.**
```latex
\item \textbf{Solution: the conjecture is true.} A complex-balanced system is weakly reversible, so by \cite[Theorem~1.1]{M1} (25 September
2026) every positive trajectory stays in a compact subset of $(0,\infty)^d$. The entropy $\sum(x_i\log(x_i/x_i^*)-x_i+x_i^*)$ of Horn and
Jackson is strictly decreasing except at equilibria, and every positive class contains exactly one positive equilibrium; hence every
trajectory in the class converges to it \cite[Remark~3.5]{M1}. A different approach is proposed in \cite{Cra} (version~3, 23 September 2026); as
written, its construction for four or more species (Section~8, Step~2) is described but not proved, and it is not used here.
```
**Bibliography.**
```latex
\bibitem{M1} \emph{Boundedness and persistence of weakly reversible mass-action systems}, manuscript without named human authors, 25 September 2026, version~1, DOI 10.83295/uqxj-jw3d.
\bibitem{M2} \emph{Uniform permanence in weakly reversible mass-action systems}, manuscript without named human authors, 5 October 2026, version~1, DOI 10.83295/22ah-eh9h.
\bibitem{Mis} M.~Mislan, \emph{Endotactic permanence and quantitative recovery with vanishing reverse rates}, 17 October 2026, version~1.0, DOI 10.5281/zenodo.23442568.
\bibitem{Cor26} T.~Correia, \emph{Constructive quantitative permanence, unbounded-pause interrupted subnetworks, global smooth convex Lyapunov functions, and toric confinement for endotactic chemical reaction networks}, 13 December 2026, version~1.0, DOI 10.5281/zenodo.25154257.
```
*Consequence for the project:* the partial result in `targets/endotactic-planar` (dim S ≤ 2) is contained in the theorem and is not new.

## 10. Comparison with report A

Report A (`deep_check_N199_N202_A.md`, version of 22:45 PT) was opened at 23:00 PT, after Sections 1–9 were written (md5 of this file at that moment: d43f0ead1a97f34e25b68182adeaf5bc; later changes: test results in Section 7, the sentence on [Cr] in the N202 text, this section, the verdict line).

- **Same verdicts for all four problems, and no gap found by either reader** in [M1], [M2], [Mi] (Part I), [Co] (Sections 2–5, Proposition 6.1).
- **Found independently by both:** the explicit radius ρ_t in Lemma A (so the affine lemma does not need the compactness step of [M1]); the extension to real exponents of any sign; the one-line estimate (3.2) for endotactic networks with variable rates; the self-contained deduction of N202.
- **Differences in presentation only:** A takes the plateau around (1,…,1), which contains {h^p : |p|_∞ < H} for all h < h₀; here it is taken around c. A proves weak reversibility of complex-balanced systems with the set of ancestors of a complex, here with the set of descendants.
- **[Cr].** A read all of it and calls the proof incomplete for four or more species. After the verdict I read Section 8 and Section 6.2.2 of [Cr]. I agree on the decisive point: in Section 8, Step 2, the passage from the tiles to a closed polyhedral hypersurface in dimension ≥ 4 is described ("filling in … in lexicographic order"), but there is no statement or proof that the faces with the prescribed normals fit together and stay near their tiles; the three-dimensional case uses Lemma 9.10, for which no higher-dimensional version is given. I did not check A's other remarks on [Cr] (Sections 5–7 and 9). This is a missing proof, not a false statement.
- **The repair is valid (checked here):** A's Theorem B′ and [Co], Proposition 6.2. If a slope r is active at x and the cone C is within distance δ of log x, then −r ∈ C for small h; so r·v ≥ 0 for all velocities of the toric differential inclusion, and the plateau argument applies. With the refereed embedding theorems this is a further derivation of N199, N200 and N202.
- **Final version of report A** (23:28 PT, md5 293e47d8…, compared at 23:42 PT): the results of the tests are filled in (a placeholder in Section 7 of the earlier version is gone), one hard case is computed by hand, and two steps in the proof of Lemma A are explained in more detail. One sentence is more exact than before, and I agree with it: only the key lemma has two independent proofs in the literature ([M1], Lemma 2.1; [Co], Lemma 2 with Section 3); the frame (minimum of affine functions, plateau, chain of scales) is common to all four texts. Verdicts and statements are unchanged; there is no difference in substance between the two reports. (The programs of report A were not run again here.)

**Conclusion.** The condition of the status policy (clarification of 21 December 2026) is met: complete human-readable proofs, no known objection, two independent line-by-line readings without a gap, no use of a formalization and no unverified computation. Proposal: N199, N200, N201, N202 → SOLVED (preprint).
