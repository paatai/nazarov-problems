Curated by Paata Ivanisvili

# N162, B9: hostile audit of `n162_B9_audit_version/constructor_B9.md` (md5 efbc189f…)

Started Wednesday 30 December 2026, 12:31 PT. STATUS: final version. No fatal gap; five small remarks, all written out.

## 0. Verdicts (final)

| Statement | Verdict |
|---|---|
| Theorem 1 (closed analytic Jordan domains, finite e^{−6}-Leja sequences, every A) | VALID |
| Theorem 2 (one continuum, one infinite e^{−6}-Leja sequence, all A) | VALID |
| Lemmas 1–11, 14, Propositions 12, 13 | VALID; Steps 4 and 5 with the slightly smaller Harnack discs of remark 1 in Section 2 |

## 1. Table: step, what I checked, result

First pass, by hand, line by line.

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 | discs disjoint; B_c does not meet B(c_1,3d/4) in both cases d_c ≥ d, d_c < d; Harnack factor 2 at one third of the radius; log(3a/4)−2log 3 = log(a/12) | ok |
| Lemma 2 | \|(1+η)c−c′\|² = η²+(1+η)\|c−c′\|²; both cases D ≤ 2t, D > 2t; the discs used stay where U ≥ 0 | ok |
| Lemma 3 | (a) product formula with T_p; (b) derivative; (c) both bounds of Δ and π−Δ, b ≥ 3/4 | ok |
| Lemma 4 | u_S(c_1)v_S′(c_1) = P′(c_1), b^{p−1} ≥ ½ from pα² ≤ 4; monotone in \|z\| ≥ 1; P_0 absolute | ok |
| Lemma 5 | Σ_{λ″<λ}(μ−λ″) and (q_0/2)(μ²+μ) recomputed: difference f(k); 3(2k−1)(k−1) ≥ 0; (2.1) with p(μ−#layers inside)/z | ok |
| Wells, Lemma 6 | Y_c in the coordinate z = ce^η recomputed; 0.862 > 0.8; factor 8\|ξ\|/s; (2.4): 16/(3·121) = 0.044 + C(p)D_max s²; (b) in the three cases (no disc / outer well: 8j / visited well) | ok; order C_2 → D_max → s_1/s → s → ρ_0 has no circle |
| Lemma 7 | (a) log 1.5/log 1.065 = 6.44 < 8; (c) B(x,x sinα) misses K_0; number of steps ≤ C_aM log X/α | ok (cosmetic: four rays at −r_λ, see Section 2) |
| (3.1), Q, w | M^{−77/8} < M^{−8}; Grunsky with y_{iN} = NR^{−iN}; Cauchy integrals J, 𝒦_i, overlap 0.3γ_0 < g_0 < 0.4γ_0 | ok |
| Lemma 8 | Koebe for Z ↦ z; 𝓏 = Z−m+O(M²), m = M³; cap[−3,0] = 3/4; (f) | ok: K is a closed Jordan domain with analytic boundary, K_0 ⊂ K^− ⊂ K ⊂ 𝒯 |
| Lemma 9 | see Section 3 | ok |
| Lemma 10 | (b): term ≤ C·P(W hits D before T) ≤ C²P(W_T ∈ D′), D′ disjoint | ok |
| Lemma 11 | Poisson kernel bounds; iteration with d_1/ρ′ ≤ 3M^{−5}, M² steps against h ≤ e^{M²} | ok |
| Steps 1 to 5 | see Section 3 | ok |
| Prop. 13, Theorem 1 | degree n = N+pM−1, σ = ∅ at the end; ℓ(x_k) ≥ −C, log δ_k ≥ −2log N ≥ −M/8; √p ≥ 2C_aP_0A | ok |
| Lemma 14, Theorem 2 | order: removed arc, scale ϱ, p, M; prescribed start = allowed first visits; factor ϱ^{−1} from scaling; τ_j ↓ e^{−6}; Σ_{i>j}η_i ≤ 2η_{j+1} | ok (two small clarifications, Section 2) |

## 2. Issues (fatal / to be fixed / cosmetic) with fixes

Fatal: none. Cosmetic (small repairs, written out completely):
1. *Step 4 (second case) and Step 5, Harnack.* h ≥ 0 is known only on 𝒢. A disc D_l(½) of an unvisited zero with index slightly above λ+3/4 (Step 4) or λ+k_1 (Step 5) can stick into {|z| < r_λX^{3/4}} or {|z| < r″}, and h may be negative there. Fix: use Harnack in {|z| < r_λX^{5/8}} and in {|z| < X^{−1/8}r″}. As diam D_l(½) ≤ M^{−7}ϱ, these discs meet no D_l(½), l ∈ σ, and all points used (|z_0| ≤ r_λX^{1/2}, |z‴| = r_λX^{1/2}, |z_b| ≤ r_{λ+k_0+1}) stay well inside. Only constants change.
2. *Lemma 7(a), Step 2:* at −r_λ the segment [−3,0] crosses A_λ, so there are FOUR rays with right angles; three rays (π/2, π/2, π) occur only at −3. The proof is the same: in a sector of opening π/2 the distance grows with speed sin(π/4) = 0.707 ≥ 0.7 along the bisector.
3. *Lemma 14:* say that the removed arc contains none of x_0, …, x_ν (possible, finitely many points); then x̃_t → x_t for M → ∞ also literally. For ν and the points fixed, this is the first choice.
4. *Proof of Theorem 2:* η_1 is not defined; put η_1 := 1.
5. *Remark 4 (rate):* its premise "M_0(p) polynomial in p" is not true for this proof: Step 4 needs log M ≥ C_1′ ≥ C_2(p), and C_2(p) is at least of the order p²/P_0, because Ψ contains −(q_0/2)(Im L)² with |Im L| up to π/log X (numbers in Section 5). One would have to put a factor e^{C(p)} into N. It is only a remark and marked as not checked.

## 2a. Order of the constants

absolute: c_3 → P_0 → C_a (corridor) → p_0; τ_0 = e^{−6}. Then A; (Lemma 14 only: removed arc, ϱ, hence 𝒪); p even, p ≥ p_0, √p ≥ 2C_aP_0A (4C_aP_0A in Lemma 14); C(p,𝒪) → C_2 → D_max → C_*, C_** → s, s_1 = 11D_max^{1/2}s → ρ_0 → s_2 → the constants C, c of Sections 3 to 5 → k_0 → k_1 → M_0(p,𝒪,τ) → M → m = M³, γ_0, N → K, w. Every choice depends only on earlier ones. τ_0 does not depend on A.

## 3. The points that decide the validity, own derivations

### 3.1 Sum of Green functions (Lemma 9)

Q and w have the same degree N and the same leading coefficient; the zeros of Q lie in K^−, those of w outside. So S = log|Q/w| is harmonic outside K^−, except for the poles log 1/|z−x_(l)|, and S(∞) = 0. Therefore Σ_l𝔤^−(z,x_(l)) = S(z)−E_z[S(W_T)] exactly. On ∂K^−, |q| = ½ and S = log(|q|/|q−1|)+tiny ≥ log(1/3)−tiny. In U_0, S = log|q/(q−1)|+tiny ≤ log(1+1/|q−1|)+tiny. So the sum over ALL zeros is ≤ log(1+1/|q−1|)+log 4, and every partial sum is smaller, since all terms are ≥ 0. It is the only information on the unvisited zeros, and it does not depend on which of them are unvisited. In Step 1 it is used through the exact formula v(z) = E_zv(W_T)+S_σ(z)−|σ|𝔤^−(z,∞); the dropped term has the right sign.

### 3.2 Contact (Step 2): which τ is needed

Let v < ℓ−3 on ∂_1. Compare v with f_1 = ℓ+C_7ψ in U′. In D_l(3) the function f_1−v−log|𝓏−2πil| is harmonic; its value at the centre is ≥ log(1/τ) by (5.2) (no first visit was possible). If the minimum V_0 of f_1−v over the circles |𝓏−2πil| = 1 were < 3, Harnack at one third of the radius would give log(1/τ)−V_0+log 3 ≤ 2log 3, i.e. V_0 ≥ log(1/τ)−log 3. This is a contradiction as soon as log(1/τ) > 3+log 3 = 4.0986. So τ ≤ e^{−5} is enough, with room; e^{−6} is used only because Theorem 2 needs τ_j ↓ τ_0 with τ_1 = 1.5e^{−6} ≤ e^{−5}. Then ℓ−v ≥ 2 > log 2 near z_0, against v(z_0) = F(z_0) ≥ ℓ(z_0)−log 2; if z_0 ∈ D_l(1), one uses F−v ≥ 2−log(e−1) = 1.46 > 0 on ∂D_l(1). Both cases checked. The argument sees only the disc B(z_0,s_2ϱ_0), and z_0 is the maximum point of |w_t| on ALL of K, wherever it lies (arc, spine, 𝒪).

### 3.3 Why no maximum can lie far outside, and why near zeros are exhausted (Steps 3, 4)

h = H−v is ≥ 0 off the small discs and → −∞ at the unvisited zeros; so only means of h can be compared with values. Step 3: the circle means of the superharmonic v decrease in r, and near the layer λ they are ≤ y+C. If the contact point has index λ+k, then v(z_b) ≥ y+f(k)−C(1+k), so h is small there, but its mean over a ring at the same height is ≥ f(k)−C(1+k). Harnack at free points, plus Lemma 11 on the parts of the ring that cross K_0, gives f(k) ≤ C(1+k)(1+log(2+k))^8, and f is quadratic: k ≤ k_0. Step 4: if x_(l) is unvisited with index ≤ λ+k_1, then v+log|·−x_(l)| ≤ y+C+log δ_l at x_(l), so the mean of h at distance ~ϱ is ≥ log(ϱ/δ_l)−C ≥ 7log M−C, against h(z_b) ≤ C. This is where N must be large compared with e^{C_2(p)}.

### 3.4 Bookkeeping of the loss

After layer λ is complete, the wells of layer λ+1 lie at y(λ+1,∅) = −2(λ+1): the drop of exactly 2 per layer is prescribed in β_c and is compatible with the order of the visits, because the gain of a layer is ≥ 10 > 2. At 0 all factors 1−z/c are 1, so the level at 0 stays C_2+O(1). Loss = 2M−O(C(p))−2log N, while log N = a·M+O(C(p))+81log M, a ≤ C_aP_0/√p. So loss/log n → 2/a−2 at least. This is ≥ A once √p ≥ (A+2)C_aP_0/2.

## 4. The attack points of the task

1. *τ_0-Leja on the whole of K, at every step.* Yes. All nodes are zeros of w or points c′, all on ∂K. At a first visit the condition is part of the rule. At a second visit Proposition 12 gives |w_t(c′)| ≥ e^{−2}‖w_t‖_K, where ‖·‖_K is the maximum over all of K: the maximum point z_0 is arbitrary in K, and Steps 2 to 5 show that it lies in a well of the current layer. The corridor is not in K. After the last zero has been visited, v is constant and Step 5 applies directly.
2. *Quantifiers.* τ_0 = e^{−6} is absolute; only p, M and K depend on A. Order: Section 2a.
3. *Topology.* K = {|q| ≤ 1} ∩ U_0 is bounded by one analytic Jordan curve (image of Re 𝓏 = 0 under a conformal map of the collar), so K is a closed Jordan domain with connected complement. In Theorem 2, G_∞ is a Hausdorff limit of Jordan curves, hence a continuum; its polynomially convex hull has a connected complement and the same norms.
4. *Green function identity, contact lemma, weak Harnack inequality:* Sections 3.1 to 3.3; valid.
5. *Theorem 2.* The later stages change the earlier nodes and the set only by ≤ 2η_{j+1}; (7.1) is an open condition on finitely many polynomials, because τ_0 < τ_j and because of the factor 2. The start of a stage is a list of allowed first visits, since any choice is allowed at a first visit. The new labyrinth sits outside at the rightmost point, its size ϱ is fixed before p and M, and the factor ϱ^{−1} is absorbed by e^{−M/2}. The starting point is x_0 = lim x_0^{(j)}. Points are distinct, because |w_t(x_t)| ≥ τ_0‖w_t‖ > 0.
6. *e^{−6}:* reached everywhere; the proof needs only τ < e^{−4.1} (Section 3.2).
7. *τ = 1:* nothing follows, neither for all continua nor for G_∞, and nothing for τ > e^{−4.1}. The theorem concerns one sequence; other τ_0-Leja sequences of the same set may behave well. What it does show: for connected sets there is no polynomial bound with constants that depend only on (K,τ), if τ ≤ e^{−6}.

## 4a. Consistency

- *Upper bound of B8* (for continua uniform, since g ≤ C dist^{1/2} for diameter 1): loss ≤ C(τ)log²n(loglog n+1)^7. Here loss ≍ M and log n ≍ P_0M/√p. So B8 forces M ≥ p^{1−o(1)}. A version of the proof with M_0(p) ≤ p^{0.9} would contradict B8. In this proof log M ≥ C_2(p) ≥ c·p²/P_0 (Step 4), so there is no conflict; and by B8 no version of the construction can give more than (log n)^{2+o(1)}.
- *Positive theorems of `leja-planar-sets` and `leja-graphs-cantor`:* all constants depend on K or on the carrier Γ. Each K of Theorem 1 is a C^{1,1} Jordan domain, so the growth for this fixed K is polynomial; its constant grows with M ≈ √p·log n. For fixed p the skeletons lie in one self-similar set of bounded geometry, and there the loss is linear in log n with a factor ≈ √p: no conflict with a bound that depends on the geometry. The sharpest test is the criterion "hitting property ⇒ loss ≤ C(C_0)log(2/D)": by B9 the constant C_0 of these skeletons must tend to ∞ with p. This is plausible: from the centre, a node on a later layer next to the spine is reached before a node at the tip of an arc. I did not prove it.

## 5. Numerical tests

Own programs in `code_n162_B9_hostile/`. Evidence only. The constants of the proof cannot be reached (log M ≥ C_2(p)); so the inequalities are tested separately, with practical constants.

- *Lemmas 3, 4* (`gain_layer.py`): identities (a), (b) to 3·10^{−11} for p = 36, 100, 400, 900; separation ≥ 4.2·max(d,d′). Adversarial search over S (p = 36, 100, 400): the worst set found always leaves one site, with gain log(0.607·P_0): 3.09, 3.66, 4.11, 5.49 for P_0 = 36, 64, 100, 400. So the gain 10 of the text corresponds to P_0 ≈ 3.6·10^4 in practice.
- *Lemma 7(c)* (`corridor.py`, `table_A.py`, boundary elements): the harmonic measure falls per layer by e^{−a}, a·√p/P_0 between 0.42 and 0.73, below the channel value π/4 and below 1.31, the value that I get from the chain argument of the text with explicit Harnack factors.
- *Lemmas 5, 6 with the formulas of the text* (`landscape.py`; p = 36, 100, 400; (2.2) for about 95 states each, (2.4), (a), (b) at random points for about 16 of them): (2.2) holds with C_2 = 226 (p = P_0 = 36), 935 (100, 64), 18807 (400, 36): C_2 is large and grows like p²/P_0. With s, s_1, ρ_0 chosen by the conditions of the text: (2.4) ≤ 0.003, (a) ≤ 0.001, wells have their minimum at c, (b) ≥ gain−2, as the proof predicts.
- *The process itself on a connected set* (`lab_setup.py`, `dsum.cpp`, `lab_run.cpp`, `check_levels.py`): K_0 itself (spine and M arcs; not the thin Jordan domain), X = 4, α = 1, p = 8, drop 1 per layer, zeros at the quantiles of a computed charge density, τ = e^{−5}. M = 2, N = 63 682, first visits at random / lowest admissible value / outermost first; M = 3, N = 330 705, first visits at random. In all four runs the second visits (16, 16, 16, 24) came layer by layer, the loss at c′ was ≤ 0.02 (M = 3: ≤ 0.11), and at the end all zeros were visited. While no zero is unvisited, the level is y_t = y(λ,S)−0.71 ± 0.05; the prediction is −log 2 = −0.69 (q = −1 at the maximum). So the prescribed drop per layer is really there.
  One claim of Proposition 12 is not yet true at these N: at the first two to six second visits in layer 0, and at the first one (M = 2, two of three runs) or four (M = 3) in layer 1, some zeros with index ≤ λ+7/4 were still unvisited. The proposition claims this only for M ≥ M_0; the order of the second visits was right nevertheless.
  (My first runs showed a wrong order. The reason was my own mesh: a spurious bump of |w| next to a junction. After refinement there was no violation.)
- *Concrete choice for A = 1 and A = 2* (drop 2 per layer, P_0 = 64, gain 3.66):

| A | p | X | α | a | (2−log X)/a |
|---|---|---|---|---|---|
| 1 | 400 | 1.160 | 0.100 | 1.756 | 1.05 |
| 2 | 2500 | 1.026 | 0.040 | 0.870 | 2.27 |

  This is the limit of loss/log n for M → ∞, if δ_k ≈ r_0M^{−C} at 0. With the cruder bound log δ_k ≥ −2log N of the text (exponent 2/a−2) one needs p = 4900 (1.09) and p = 10000 (2.30). Step 5 needs a gain ≥ 4.1, i.e. P_0 ≈ 100; this multiplies a by 1.56 and p by 2.4. With gain 10 one gets p ≈ 2·10^8 for A = 1.

## 6. Does it answer the question; novelty and credit

(1) The source states no conjecture; it says that it is unclear how to extend its bounds, which hold for all τ ∈ (0,1] on the line, to the plane. For uniformly perfect sets polynomial growth is already known to fail (Theorem 12, totally disconnected set, τ = 1). B9 removes the objection that the counterexample is not connected, but only for τ-Leja sequences with τ ≤ e^{−6}. Open: τ = 1 (and τ near 1) for continua; quasidiscs and John domains with a bound that depends only on the geometry; a rate.

(2) Web search on 30 December 2026: only the subexponential results (Taylor–Totik, Totik) and the real-line bounds (Andrievskii–Nazarov, Pouchol) were found, no example of superpolynomial growth on a connected set. New as far as I can tell. Credit in the text is correct: wave, corridor, w = Q−J and Section 1 are from A2; new are the connected labyrinth, the analytic landscape, the rule with margin, Lemma 9, the contact lemma and Lemma 11.

## 7. Not checked, log

Not checked: `constructor_A2_up.md` (Lemmas 1–4 are proved again in the text and were checked there), Remarks 2 and 3 of Section 8, the constructor's program `rule_circle.py` (read, not run). The proof itself was checked by hand; the constants C(p), M_0(p) are astronomically large, so no test reaches the regime of the theorem. No explicit constant is claimed.
- 12:31 PT start; 12:41 first pass saved; until 13:02 numbers, simulations, own derivations; 13:04 final version.
