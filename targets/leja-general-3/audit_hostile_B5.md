Curated by Paata Ivanisvili

# N162, constructor_B5 (leja-general-3): hostile audit

Target: `n162_B5_audit_version.md`, md5 9d8ac50042abfcac0ed6fd4baf1af0a5. Started: Wed 30 December 2026, 07:12 PT. No blind report was opened.

STATUS: FINAL, 07:23 PT, 30 December 2026. No fatal error.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 2** (a), (b): the bound is false for an arbitrary continuous field h ≥ 0 | **VALID** |
| **Theorem 3**: Δ ≤ C(A)(1+ℓ)m^{1/2}log m for all greedy chains in the plane | **VALID** |
| **Proposition 4**: finite stage increments imply the polynomial bound | **VALID** |
| **Theorem 1**: compact subsets of a finite union of segments, nodes on any edge | **VALID WITH FIXES**: the four changes to B2 are correct and complete; needed are the three local repairs of the audit of B2 (Fix 1) and one line for bounded faces (Fix 2) |
| Used parts of `constructor_B2.md` (Sections 4 to 10) | **VALID WITH THE SAME FIXES**, also for inner edges |
| Remark on (S_e) in Section 1 | VALID |
| Sections 6.2 to 6.4, 7 | heuristics, not claims; not audited |

## 2. Theorem 2 (attacked first)

*The three questions of the task.*
- **Is h continuous and ≥ 0?** Yes. h = max(0, max_{1≤k≤N}(log|w_k|−g_k)) is a maximum of finitely many functions that are continuous with values in [−∞,∞), and one of them is the constant 0 (k = 0: w_0 = 1, g_0 = 0). All g_k are finite, because the points are distinct.
- **Is h(x_0) = 0?** Yes: w_k(x_0) = 0 for k ≥ 1, so all other terms are −∞ there.
- **Does the maximum condition hold for every compact K that contains the points?** Yes, and even on all of ℂ: log|w_k|−h ≤ g_k everywhere by the definition of h. Equality at x_k needs h(x_k) = log|w_k(x_k)|−g_k, that is log|w_i(x_k)|−g_i ≤ log|w_k(x_k)|−g_k for i < k (this is g_k ≤ g_i+Σ_{i≤l<k}log|x_k−x_l|, a path through i), and w_i(x_k) = 0 for i > k. So the maximum over K is e^{g_k} and is attained at x_k, whatever K is.

| Step | What I checked | Result |
|---|---|---|
| (4.1) | g_N−Σ_{1≤l<N}log\|x_0−x_l\|, each l < N belongs to one path step | correct |
| 4.2 | n_s ≤ 128s; N ≤ 64R(R+1) ≤ 96R² for R ≥ 2; distances ≥ 4s/n_s ≥ 1/32 | correct |
| Lemma 1(a), (4.2) | binary digits; ζ_{m_{i−1}}^{2^{a_i}} = −ζ_m^{2^{a_i}} | correct |
| (b) | reduction to \|u\| = 1+1/s; \|u−1\|∏_{a<k}f_a = \|u^{2^k}−1\|/2^k ≥ 1/s; omitted factors ≤ e²; f_k ≥ 1/2, f_a ≥ 3/2 for a > k | correct (on a grid the best constant is 1, claimed e^{−2}/2) |
| (c) | rev(q)+rev(n−1−q) = 1−1/n; \|z−ω ζ̄\| = \|ω z̄−ζ\| | correct |
| 4.3 | the index n(l) in each case; telescoping of b(y_i); T_s ≥ log(32e^{−2}) = 1.47 > 1; last ring ≥ 0; first term log\|x_{n(0)}\| ≥ 0 | correct; D(path) ≥ R−1 ≥ R/2 |
| 4.4 | all points in K_∘ (angle 0 is on [0,1], the other angles are ≥ 2π/n > 4^{−s}); K_∘ compact, connected, empty interior, complement connected through the gaps, so K_∘ = outer boundary; length ≤ Cr; distances ≥ 4·2^{−3p}; D ≥ (p−1)log(c_02^p)−2p log 2 | correct |

*Exact computation* (`check_rings.py`, dynamic programming over all paths): (a) min D = 9.01, 13.87, 18.31, 23.17, 27.80, 32.24 for R = 2,…,7, the values of the text; (b) min D/p² = 0.23, 0.35, 0.42, 0.46, 0.50, 0.52, 0.54 for p = 3,…,9. h ≥ 0, h(x_0) = 0, and |w_k|e^{−h} ≤ e^{g_k} at 3000 further random points, with equality at x_k (errors ≤ 2·10^{−12}).

*Is the interpretation right?* Yes: with c_k = g_k the points form a greedy chain with ℓ = 0, h_k = g_k+h−log|w_k| ≥ 0 and h_k(x_k) = 0. This is everything that the criteria of B, B2, B3, B4 use. So such a proof cannot work for all uniformly perfect sets. It is not a counterexample to the conjecture, as the text says.

## 3. Theorem 3 and Proposition 4

| Step | What I checked | Result |
|---|---|---|
| (5.1) | {l: W(l) = l} is the path; for l < m the next path index is W(l+1); first piece from 1 to s_1; at most one ℓ per path node | correct |
| one term | log\|·−X_l\|+G(·,X_l)−g is bounded and harmonic off F_{l+1}; discs disjoint (κ < δ/2); G(y,X_l) = E[G(B_{T_l},X_l); W(l) = l] | correct |
| (5.2) | formula for C∖D_m; \|κ²−ab\| ≤ 1+2κ+2κ²; 2log(1/κ)+3κ+2κ² ≤ 2λ, since κ ≤ 1/8 | correct |
| (5.3) | κ/(δ−κ) = 1/(4m−1), sum ≤ 1; −g ≤ 0 | correct |
| (5.4) | I(π_l)−I(π_{l+1}) = ⟨β−β',π_l+π_{l+1}⟩ = ∫G^βd(π_l+π_{l+1}); G^β = 0 on F_{l+1}, so only ∫G^βdβ remains; D_m ⊂ F_{l+1} is needed for the potentials; all energies are finite (β_l has a bounded density on ∂D_l) | correct |
| lower bound | the disc B(X_l,(4m−1)κ) does not meet F_{l+1}; (r²−κ²)/(2κr) = 4m(2m−1)/(4m−1) ≥ 2m−1 | correct |
| (5.5) | I(π_m) = 0; I(π_1) ≤ ∫G_Ω(·,y)dπ_1 ≤ 2λ; Cauchy–Schwarz | correct |
| Prop. 4, step (A) | r_1 = d, t_1 = last index with \|y−X_l\| < 2r_1; all earlier distances are ≥ r_1 | correct |
| step (B) | r_{i+1} = min_{l>t_i}\|y−X_l\| ≥ 2r_i, so t_{i+1} > t_i; \|y−X_{t_i}\| ∈ [r_i,2r_i) ⊂ [0,r_{i+1}); the number in (B) plus log(r_{i+1}/\|y−X_{t_i}\|) | correct |
| sum | r_i ≤ L because the index m is > t_i; at most 1+log₂(L/d) steps; log₂x ≤ 2log x; parts of a greedy chain are greedy chains; similarity invariance of (A), (B) | correct |

*Test* (`check_thm3.py`): exact hitting probabilities p_l for the rings (R = 2, 3) and for three random point sets with 288 points: Δ ≤ (5.1) ≤ (5.3) ≤ Theorem 3 in all cases; Σp_l² = 0.68 to 0.75, bound (5.5): 3.6 to 3.7.

*Remarks.* (1) The remark on (S_e) in Section 1 is correct; the constant Γ(1+e)/Γ(1+e/2)² is the mean of |1−e^{iθ}|^e. The same obstruction is already in Section 4 of `n162_B4_audit_hostile.md`, there also for re-entrant corners and the T. (2) H = ∞ for the class of the sets similar to K_∘ follows from Theorem 2(b) and Proposition 4: otherwise the loss would be ≤ C p.

## 4. Theorem 1, with the parts of constructor_B2.md that it uses

**4-1. Status of B2.** The status lines of the target and of the task ("no audit") are out of date: the same file (md5 134ccfba01b170d33c3c72be92546fcd) was audited today, `n162_B2_audit_hostile.md`, Part 1: Theorem 1 of B2 VALID WITH FIXES (Issues 1 to 3 are local repairs in the proof, Issue 4 concerns x_0 outside of F and is **not needed here**, since all nodes lie on Γ). For this audit I read Sections 4 to 10 of B2 again with an inner edge in mind.

**4-2. The four changes: are they correct, and is the list complete?**

| Part of B2 | Where μ, Ω or P > 0 enters; what I checked for inner edges | Result |
|---|---|---|
| Lemma 1 (reduction) | used only to have μ' > 0; may be omitted | correct |
| Section 4, Lemma 2 | h_i is evaluated at nodes only; h_i ≥ 0 on K by the definition of M_i; no Green function, no regularity of K is needed; packing Ct/δ | correct |
| Lemma 4 | (a) for X, z on any edges: Hf_X = log\|·−X\| in every bounded face, also if X is not on its boundary; on inner edges both sides are 0; (b), (c) for any Γ | correct |
| Lemma 5 (a)–(d), (f) | one pair of sides at a time; a face may be bounded and multiply connected | correct |
| Lemma 5(e) | empty sum on inner edges, μ' = 0 | correct |
| Lemma 5(g) | termwise; second claim for a **bounded** face: Fix 2 below | correct with one line |
| Lemma 6 | first claim 0 ≤ 0; second claim: the pairs (side of e(z), side of w) are the same for all points of e(z) | correct |
| **Change 1**, Lemma 7 | (ii): ∫q_zdμ = 0, because the equilibrium potential is constant on Γ and supp μ (the closed outer edges) has positive distance from the open inner edge; S_z and 1−χ_z live on e(z), so ∫R_zdμ = 0 for every a_z. (iii) needs only a_z ≥ 1/(2c_\*²). (iv): ∫log\|X−ζ\|dω_{w'}(X) = log\|w'−ζ\| (−g(w') in Ω) for every ζ ∈ Γ, on ∂D or not | correct |
| **Change 2** | if P(z,w) = 0, then w ∉ e(z) and all three parts of ψ_z(w) are 0; k_u(w) = 0 by (7.2), since P(s,w) = 0 for all s ∈ e(z); so J ~ P~ in the form 0 = 0 | correct |
| **Change 3** | the sphere minus V is connected, a path in general position crosses edges only; J ≥ c(δ_1) on neighbouring edges in Γ_0; only "T < ∞ almost surely" is used later | correct |
| **Change 4** | removing J_r joins the two faces at z; if the new component is bounded, the mean of f_X is exact (0 instead of −g); for \|X−z\| < 2ρ the Green function of this component has the same bound; the same for re-entrances | correct |
| Lemma 9 | adjacent rays border a common sector, whatever face it belongs to | correct |
| Lemmas 10, 11 | local at v, (SM), Lemma 5(g), T < ∞ | correct with the repair of Lemma 10 (Fix 1) |
| Section 9, 10 | (G), (SM), J ~ P~; "P~(z,·) is constant on I_i up to C" is true also if it is 0; slack S_z on the ray of z; regions as before | correct with Fix 1 |

So the list of changes is **complete**, up to Fix 1 and Fix 2. The constant in D(j,N) ≤ C log(1/δ) depends on Γ and ℓ only, not on K; this is the reason why gaps in K do no harm.

**4-3. Second part and example.** For uniformly perfect K the separation δ ≥ cN^{−A} has constants that depend only on τ, diam K and the constant of uniform perfectness; so the polynomial bound has the constant claimed in Theorem 1. The example K_δ is correct: Γ is the full closed square with the segment, K_δ ⊂ Γ for every δ. The line "R ≤ 3" needs a better reason (Fix 6).

**4-4. Own test** (`check_thm1.py`; Γ = square with a segment inside, x_0 on the inner segment). (A) *Worst external field*, exact minimum over all paths: for equilibrium points in van der Corput order, N up to 4096, in four orders (outer edges only, outer first, inner first, mixed), and for sparse dyadic shells around x_0, D ≤ 0.83 log(1/δ); in the four orders the ratio decreases with N, for the sparse shells it is at most 0.03. For the rings of Theorem 2(b) the same ratio grows from 0.03 (p = 3) to 2.22 (p = 9). (B) *τ-Leja sequences* on K_δ, 300 nodes, τ = 1 and τ = 0.3 with four choices (random; next to the gap; next to x_0; inner edge preferred): max D(j,n)/log n ≤ 1.41, and no growth when the gap shrinks from 0.3 to 0.0003. This is a test of the statement, not of the proof.

## 5. Fixes

**Fatal:** none.

**Fix 1 (to be fixed in constructor_B2.md; Theorem 1 depends on it).** The three local repairs of the audit of B2, copied from there. I checked that they hold word by word for inner edges: in (1a) the disc B(v,2δ_1) lies in one component of the complement of Γ∖B(v,2δ_1), so all faces at v are joined, and the sum over all rays at v contains each of these faces; (1b) and (1c) are local at v.

**(1a) Density of a re-entrance (after (SM), and "Entrance density" in Section 9).** The bound "≤ Cδ_1P(z_1,w)" with one point z_1 is false at a branch point: in a cross let z be on the ray 1 and w on the opposite ray 3 with δ_1 ≪ |w−v| = b ≪ 1; then P(z_1,w) ~ δ_1b (only through Ω at the scale 1), but from v the process also sees the rays 2 and 4, and the density is ~ δ_1·δ_1b^{−3}. *Replace the sentence by:*
> For every z ∈ Γ with |z−v| ≤ δ_1 the density of e_z at w, |w−v| ≥ 3δ_1, is comparable to δ_1Σ_eP(z_e,w), where e runs through all rays at v and z_e ∈ e, |z_e−v| = δ_1. (Use (7.2) with Γ∩B(v,2δ_1) in place of J_r, Lemma 5(a) for s ↦ P(s,w) on each ray, and c ≤ g(z,s) ≤ C(1+log(2δ_1/|s−z|)) for |s−v| ≤ 3δ_1/2.) Lemma 5(g) holds for each z_e, hence for re-entrances. Moreover e_z gives a probability ≥ c to {w ∈ e: 2δ_1 ≤ |w−v| ≤ 5δ_1/2} for every ray e.

*In Section 9 replace "After a re-entrance … ∫_{|z−v|<3δ_1}G(z)dz" by:*
> After a re-entrance at v, for every ray e at v, Z stays with probability ≥ c for a time ≥ cδ_1 in {z ∈ e: δ_1 < |z−v| < 3δ_1}, where it does not meet E_{i+1}. So the expected number n_v of re-entrances at v satisfies n_vδ_1 ≤ C∫_{z∈e, |z−v|<3δ_1}G(z)dz for every ray e, and n_vδ_1Σ_eP(z_e,w) ≤ C∫_{|z−v|<3δ_1}G(z)P~(z,w)dz.

**(1b) Lemma 10: the number of upward crossings of one level is infinite for a diffusion.** *Replace the text from "After tau the process crosses" to the end by:*
> If o ≥ log r_0−C the lemma is trivial, since L ≤ 0. Let τ_0 = τ (τ_0 = 0 if L(z) ≤ o), σ_k = inf{u ≥ τ_k: L(Z_u) ≥ o+1}, τ_{k+1} = inf{u ≥ σ_k: L(Z_u) ≤ o}, and let N be the number of the k ≥ 0 with σ_k < T. If τ_k ≤ T ≤ σ_k, then (L(Z_T)−o)^+ ≤ 1, or T = σ_k and the overshoot has a mean ≤ C. By the overshoot estimate E[(L(Z_{σ_k})−o)^+ | F_{τ_k}, σ_k < T] ≤ C, and by the first part, applied at σ_k, E[(L(Z_T)−o)^+; T < τ_{k+1} | F_{σ_k}] ≤ (L(Z_{σ_k})−o)+C. So E(L(Z_T)−o)^+ ≤ (L(z)−o)^+ + C + C E N. Given σ_k < T, we have L(Z_{σ_k}) ≤ o+C with probability ≥ ½. From there Z reaches with probability ≥ c, by at most k(v)+1 jumps and always staying in {L > o}, a point w on the ray of e_0 with o+1/8 ≤ L(w) ≤ o+1/4 (proof of Lemma 9(a)), and then runs through e_0 before its next jump (Lemma 9(b), since |w−e_0| ≤ |w−v|/4). Since L(e_0) = o, this gives T ≤ τ_{k+1}. So P(N > k+1 | N > k) ≤ 1−c/2, and E N ≤ C. QED

**(1c) Lemma 15, definition of an attempt.** *Replace "Call the part of the path between … an attempt" and the next sentence by:*
> An attempt begins at a time θ_m with Z_{θ_m} ∈ W_N such that m = 0 or Z_{θ_{m−1}} ∉ W_N. It ends at the first θ_l, l > m, with Z_{θ_l} ∉ W_N, or earlier at T_i, at the first good event, or at the first jump into U. (So an exit from W_N inside of a step is ignored; during the steps of an attempt the path stays in W_{N+C_1'} except at the end of a step.) By (1), with probability ≥ c_9 the first step of an attempt contains T_i, a good event or a jump into U. So the mean number of attempts before the first of these events is ≤ 1/c_9.


**Fix 2 (small; Lemma 5(g), second claim, for bounded faces).** *Add:*
> If s ≤ r_0, the rays of S contribute at least c a^{κ_S−1}s^{−κ_S} to P(z,{|w−v| ≥ s}), because they have length ≥ 8r_0. If s > r_0 and us ≤ 1, then u ≤ 1/r_0, and P(z,{|w−v| ≥ us}) ≤ P(z,{|w−v| ≥ s}) ≤ r_0^{−κ_min}u^{−κ_min}P(z,{|w−v| ≥ s}); both sides may be 0, if the face of S is small.

**Fix 3 (status lines).** "constructor_B2.md, which is not audited" (Status, Ledger 1, Section 3) → "constructor_B2.md with the repairs of its audit". Ledger 2 (C⁴ arcs) depends on the audited addendum with its fixes C1 to C3 (`n162_B2_audit_hostile.md`, Part 2).

**Fix 4 (cosmetic).** 4.1: "h is continuous, as the maximum of finitely many continuous functions with values in [−∞,∞), one of which is 0; all g_k are finite, because the points are distinct." After Theorem 2 add: "The sequences are finite, and h depends on N; the theorem gives no single infinite weighted Leja sequence with superpolynomial loss."

**Fix 5 (cosmetic).** Section 5: "β_l has a bounded density on ∂D_l, so all energies in (5.4) are finite."

**Fix 6 (cosmetic; the example K_δ).** *Replace "In the first case … R/r ≤ C." by:*
> In the first case the disc |z−a| ≤ r contains the four corners, so the whole square, and the annulus separates nothing. In the second case some p ∈ L satisfies |p−a| ≤ r. One pair of opposite sides is complete, so dist(p,Q) ≤ 1 and R ≤ r+1. If L lies in |z−a| ≤ r, then r ≥ diam(I)/2 and R/r ≤ 1+2/diam(I). Otherwise the annulus separates L; then L is the Cantor set, and R/r ≤ C.

## 6. The question of the sheet; novelty; not checked

(1) **The question N162 stays open; the status "partial" does not change.** New positive part (Theorem 1): all compact subsets of a finite union of segments, with nodes on any edge, also inside of a polygon, for every τ ∈ (0,1], and constants that do not see gaps in K. New negative part (Theorem 2): a proof that uses only h_j ≥ 0 on K and h_j(x_j) ≤ ℓ cannot give the polynomial bound for all uniformly perfect sets, not even for Ahlfors regular continua; in the plane such a proof gives at best exp(cN^{1/2}) (Theorems 2(a) and 3 agree up to a logarithm). Together with Section 4 of `n162_B4_audit_hostile.md` this explains why the criteria of B to B4 stop. It is no counterexample to the conjecture: the fields of real Leja sequences are special. Still open: cusps, quasicircles, general uniformly perfect K, points in the interior of K with two-dimensional freedom (τ < 1).

(2) **Novelty.** Weighted Leja sequences: subexponential growth is known for the weights exp(−|x|^α) on the line (Jantsch–Webster–Zhang, arXiv 1606.07093); for general weights the growth was stated as unknown (Narayan–Jakeman, arXiv 1404.5663). A short search (30 December 2026) found no example of the kind of Theorem 2 and no bound like Theorem 3. The product formula for van der Corput points is known, as the text says.

(3) **Not checked.** Sections 6.2 to 6.4 and 7 of the target (sketches and heuristics; the text marks them so), the constructor's programs, the version for C⁴ arcs beyond the audit of the addendum, and the known facts "uniformly perfect ⇒ Hölder continuous Green function with controlled constants" and the separation lemma (derived in the first audit).
