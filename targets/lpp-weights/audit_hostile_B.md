# Hostile audit B (second pass) — lpp-weights, N211: constructor_B.md (Lemma (M), (M′), Question q:lower)

Auditor: fresh hostile referee (second pass). Started 2026-12-08 21:10 UTC. Written incrementally.

## 0. Version audited

- File: `targets/lpp-weights/constructor_B.md`, commit c45cae75, md5 `56aec431211536e5203c424ac7978060` (verified at the start
  with `md5sum`; it matches the task message).
- Reference: the published paper `paper/lpp-weights/main.tex` (791 lines; Question q:lower and Remark rem:reduction at lines
  701–717, Theorem A, Corollary cor:turns at 310–316, Lemma lem:surgery at 355–400, Lemmas lem:goodI 410–431, lem:9 454–472,
  lem:10 475–503, lem:12 509–534, Proposition prop:T1 550–562, Corollary cor:iff 104–110).
- Code rerun: `targets/lpp-weights/code_B/` (unchanged); my own scratch code in `targets/lpp-weights/code_hostile_B/`.
- No existing file was edited; no git write command was run.

## 1. Summary of the claims audited

Under (H): d ≥ 2, i.i.d. non-degenerate weights with E e^{t_0 ω^+} < ∞ and E ω^- < ∞ (no atomicity):
- Theorem 5.1 = (M): for every β there are κ, n_0 with P(∃ π ∈ Π^{(x)}_max, |turn_π| < κ‖x‖) ≤ e^{−κ‖x‖}, x ∈ C_β, ‖x‖ ≥ n_0.
- Theorem 6.1 = (M′): there are β, n_0 with P(some π ∈ Π^{(n)}_max ends outside C_β) ≤ e^{−βn}, n ≥ n_0.
- Corollary 7.1: for purely atomic laws in addition, (T1) and (T2) hold (positive answer to Question q:lower), via Remark
  rem:reduction of the paper.
- Corollary 7.2: dichotomy for purely atomic non-degenerate laws with E|ω_0| < ∞: (T1) ⇔ (T2) ⇔ E e^{tω^+} < ∞ for some t > 0.

**Bottom line** (details in §12): every result is VALID; overall VALID, with five cosmetic fixes (§11). (M), (M′) and the
positive answer to Question q:lower are NEW AS FAR AS WE CAN TELL (§10). A blind reconstruction is still required by the
protocol before N211 is updated.

## 2. Section 2 of constructor_B (deterministic combinatorics)

I re-derived every statement from the definitions and then checked them by an independent program (written from the text,
not from `code_B/`; chords found by brute force over all pairs (s,t)).

**Definitions.** turn_π = {π_h : 0 < h < N, u_{h+1} ≠ u_h} is exactly the paper's definition (main.tex l. 144:
π_k with π_{k+1} − π_k ≠ π_k − π_{k−1}). g(h) − g(h−1) = φ(u_h) = ±1. Lower/upper chords: L = t − s is even and ≥ 2 because
g moves by ±1 and g(s) = g(t); u_{s+1} ∈ A, u_t ∈ B for a lower chord (g(s+1) = w+1 = g(t−1)). Correct.

**Lemma 2.1.** (a) The type is read off from u_t, w = g(t), and s = max{h < t : g(h) = w}. Correct.
(b) Checked step by step: for a B-step t, "t is a right end of a lower chord ⇔ g(t) ≥ min_{h ≤ t−1} g(h)" (both directions
are right: the ±1 walk from g(t−1) = w+1 cannot go below w after the last visit s to w without revisiting w). The B-steps
with g(t) < min_{h≤t−1} g are exactly the strict decreases of the running minimum r_t, each by exactly 1 (since then
r_{t−1} = g(t−1)), so there are r_0 − r_N = −min g of them; lower chords = b + min g, upper chords = a − max g, total
N − (max g − min g); and max g − min g ≤ max(a,b) because between the times of the minimum and the maximum g moves
monotonically only through A-steps (or only through B-steps) in net. **VALID.**

**Lemma 2.2.** The first maximiser h of g on [s,t] satisfies s < h < t, u_h ∈ A, u_{h+1} ∈ B, so π_h is a turn (0 < h < N) and a
strict local maximum of g. Two lower chords of the same height whose open intervals contain h coincide (s < s′ < h < t would
force g(s′) > w); heights of the chords assigned to h are distinct with 1 ≤ g(h) − w ≤ min(h−s, t−h) ≤ L/2 ≤ (m−1)/2. A turn
is a strict local max, a strict local min, or neither (two different B-directions, or two different A-directions), so it
receives chords of at most one type. **VALID.** (For m = 2 the bound is 0, consistent with L ≥ 2.)

**Definition 2.3 / Lemma 2.4.** σ_k^* = σ_{k−1} + β_{k/2+1} = σ_{k−1} + σ_{k+1} − σ_k (checked: σ_{k+1} − σ_k = β_{k/2+1} for k
even). (a) σ_{k+1} − σ_k^* = α_{k/2}; replaced indices are even, hence never adjacent; correct. (b) relative φ-values: odd k
→ w − 1, even k → w, partners → w − 2 (lower chord); on the levels s < h < t the path has g(h) ≥ w + 1, so F(s,t) ∩ π = ∅;
|F| = (L − 1) + (L/2 − 1) = 3L/2 − 2 distinct sites. Correct. (c) Lower–lower with a common level h: equal heights force the
chords to coincide (argument of Lemma 2.2), so w ≡ w′ (mod 3), w ≠ w′ gives |w − w′| ≥ 3 and disjoint φ-ranges
{w−2,w−1,w}, {w′−2,w′−1,w′}. Lower–upper with a common level h: w + 1 ≤ g(h) ≤ w′ − 1, so max V = w < w + 2 ≤ w′ = min V′ (the
congruence is not even needed). Upper–upper and upper–lower are symmetric. Without a common level the level sets are
disjoint. **VALID.**

**Definition 2.5 / Lemma 2.6 (half-chords).** s_w exists (g(0) = 0 ≤ w < g(N), ±1 steps); (a) maximality of s_w gives g > w
after s_w, L_w ≥ g(N) − w by the 1-Lipschitz property, injectivity by g(s_w) = w; (b) the switch at even k ≤ L_w − 1 swaps
e_j, e_i and σ_{k+1} exists; the spliced sequence has N steps from π_0; (c) relative φ-values in {w−2, w−1, w} on levels where
g ≥ w + 1; |J_w| = ⌊(L_w − 1)/2⌋, |H(w)| = L_w + ⌊(L_w−1)/2⌋ ≤ 3L_w/2. **VALID.**

**The counts used later.** "Each family has 2^{L/2−1} members": |J| = L/2 − 1, and distinct subsets give distinct paths
(σ_k ≠ σ_k^*); correct, although only the product structure of Y(s,t) is used, not the number of members.
"At least c(β)n long chords regardless of the number of turns": by Lemma 2.1, #chords ≥ min(a,b) ≥ β′n for every path from 0
to x ∈ C_β (with A = {i_0}), and by Lemma 2.2 at most ⌊(m−1)/2⌋·|turn_π| of them are short; so #long chords ≥
β′n − ⌊(m−1)/2⌋|turn_π|. The phrase "regardless of the number of turns" is right in the regime used (|turn_π| < κn with
κ ≤ β′/(2m)), which is the only regime in which it is used. Correct.

**Independent machine check** (`code_hostile_B/check_sec2.py`, outputs `out_sec2_exhaustive.txt`, `out_sec2_random.txt`).
Exhaustive over **all** directed paths with d = 2, N ≤ 12; d = 3, N ≤ 7; d = 4, N ≤ 5, for **every** partition A ⊔ B with
A, B ≠ ∅ (not only A = {i_0}), every chord, **every** member of every family (all 2^{L/2−1} members when L ≤ 14), every
direction pair (i, j) for half-chords: Lemma 2.1 (including the separate formulas b + min g and a − max g), Lemma 2.2 for every
m ∈ {2, …, N+1}, Lemma 2.4(a)(b)(c) (splicing included), Lemma 2.6(a)(b)(c), and the long-chord count. Then 60 random paths for
each (d, N) ∈ {2,3,4,5} × {40, 100, 200} (runs, i.i.d. and biased steps). **No violation.** The program also counts pairs of
distinct chords whose heights differ by 1 or 2 and whose site sets intersect: there are many (e.g. 19,892 such pairs over
all paths with d = 2, N = 12), so the congruence mod 3 in Lemma 2.4(c) is genuinely needed and cannot be dropped.

## 3. Section 3 of constructor_B (Chernoff; sparse atypical intervals)

**Lemma 3.1.** (i) is the last statement of lem:chernoff (main.tex l. 196, proof l. 202): hypotheses E e^{t_0ω^+} < ∞ and
E|ω| < ∞, all X_i distributed as ω_0, upper deviation only. Under (H) both hypotheses hold (E ω^+ < ∞ from the exponential
moment, E ω^- < ∞ assumed). The proof fixes one λ ∈ (0, t_0/2] with ln E e^{λω} ≤ λ(Eω + τ/2) (dominated convergence with
dominating function |ω|1_{ω≤0} + (2/t_0)e^{t_0ω^+}; then ln(1+u) ≤ u) and applies Markov's inequality, so the bound holds for
**every** k ≥ 1, as claimed. (ii) is the second bound of lem:chernoff with the law of ω̃ in place of that of ω_0; its proof uses
only E e^{t_0|X|} < ∞ for the two laws involved (C = ½ max E[Y²e^{t_0|Y|/4}], one fixed λ = min(τ/(2C), t_0/4)), so it is
non-asymptotic as well and c depends only on τ and the law of ξ. Applied in §4 to ξ = ω̃ = max(ω, −K): |ω̃| ≤ max(ω^+, K), so
E e^{t_0|ω̃|} ≤ e^{t_0K} + E e^{t_0ω^+} < ∞; the variables max(ω̃, ω̃′) are of the second type. **VALID.**

**Lemma 3.2.** Minimal subfamily 𝓘′ (finite family, so it exists); no containment, hence strictly increasing left and right
ends; I_j ∩ I_{j+2} ≠ ∅ would give I_{j+1} ⊂ I_j ∪ I_{j+2} (a_j < a_{j+1}, b_{j+1} < b_{j+2}, and I_j ∪ I_{j+2} is an interval),
contradicting minimality; so odd-indexed and even-indexed members are pairwise disjoint, one class has total length
≥ |U|/2 ≥ εM/2, and r ≤ M/m. Counting: a collection of r disjoint intervals is determined by its left-end set and right-end
set, i.e. by a 2r-subset of {1,…,M} × {left, right} (the product is needed because an interval of length 1 has equal ends;
here length ≥ m ≥ 2 anyway); number ≤ Σ_{k ≤ 2M/m} C(2M, k) ≤ e^{2MH(1/m)} (1/m ≤ ½). Probability for a fixed collection:
independent disjoint sums, Lemma 3.1(i) on each, product ≤ e^{−c_+εM/2}. Union bound and H(1/m) ≤ c_+ε/8 give
e^{−c_+εM/4}, for every M ≥ 1. **VALID.**

## 4. Section 4 of constructor_B (Lemma 4.1, one family loses with probability ≤ η)

- Δ = ½E|ω − ω′| = E max(ω, ω′) − Eω (max(u,v) = (u + v + |u − v|)/2; finite because E|ω| < ∞ under (H)); Δ > 0 by
  non-degeneracy. τ = Δ/24.
- D = ω̃ − ω = (−K − ω)^+ ≥ 0; ε_K = E D_0 = ∫_0^∞ P(ω < −K − v) dv = ∫_K^∞ P(ω < −u) du → 0 because
  E ω^- = ∫_0^∞ P(ω < −u) du < ∞. Correct, and this is the only property of the lower tail used here.
- Δ̃_K → Δ: x ↦ max(x, −K) is 1-Lipschitz, so |ω̃ − ω̃′| ≤ |ω − ω′| (integrable) and the convergence is pointwise; dominated
  convergence. K_1 exists. E ω̃ ≥ E ω. Correct.
- Product structure: the choices at k ∈ J are independent and the other sites are common, so
  Y(s,t) = Σ_{k∉J} ω_{σ_k} + Σ_{k∈J} max(ω_{σ_k}, ω_{σ_k^*}). Correct.
- max(p − q, r − v) ≥ max(p − q − v, r − q − v) = max(p, r) − q − v for q, v ≥ 0. Hence Y ≥ Ỹ − Σ_{z∈F} D_z. Correct.
- Ỹ is a sum of L − 1 independent terms because the 3L/2 − 2 sites of F are distinct (Lemma 2.4(b)): L/2 terms (odd k) of
  law ω̃ and L/2 − 1 terms of law max(ω̃, ω̃′). E Ỹ = (L−1)Eω̃ + (L/2 − 1)Δ̃_K ≥ (L−1)Eω + (L−2)Δ/4, and
  (L−2)/4 ≥ (L−1)/8 ⇔ L ≥ 3 (L is even and ≥ m_2 ≥ 4). So E Ỹ ≥ (L−1)(Eω + 3τ). Correct.
- Inclusion {Y ≤ (Eω+τ)(L−1)} ⊂ {Ỹ ≤ EỸ − τ(L−1)} ∪ {Σ_F D ≥ τ(L−1)}: if both fail, Y > EỸ − 2τ(L−1) ≥ (Eω+τ)(L−1). Correct.
- First event: Lemma 3.1(ii) for ω̃ with k = L − 1, ≤ e^{−c_K(τ)(L−1)} ≤ e^{−c_K(τ)(m_2−1)} ≤ η/2. Correct.
- Second event: Markov, E Σ_F D = |F|ε_K (linearity; distinctness of the sites is not even needed here), |F| = 3L/2 − 2 ≤
  3(L−1)/2, so ≤ 3ε_K/(2τ) ≤ η/2. Correct.
- (b): |J_w| = ⌊(L_w−1)/2⌋ ≥ (L_w−2)/2, (L_w−2)/4 ≥ L_w/8 ⇔ L_w ≥ 4, |H(w)| ≤ 3L_w/2, Lemma 3.1(ii) with k = L_w. Correct.
- The constants K(η), m_2(η) depend only on η and the law (c_K(τ) depends on K, which depends on η). Correct.

"The positive mean advantage Δ/2 per site": untruncated, a family beats a straight segment of the same length by
(L/2 − 1)Δ ≈ (Δ/2)·L in mean (the summary in §1 of constructor_B); after truncation the proof uses (L/2 − 1)Δ̃_K ≥ (L−2)Δ/4 and
then only 3τ = Δ/8 per site. Consistent.

"Conditional independence of different families given the weights on π" is used in §5 Step 1(iv) and §6; it holds because,
for a fixed path π and a fixed set T of chords with congruent heights, the sets F(s,t), (s,t) ∈ T, and the site set of π are
pairwise disjoint finite sets (Lemma 2.4(b),(c)), so the σ-fields σ(ω_z : z ∈ F(s,t)), (s,t) ∈ T, and 𝒢 = σ(ω_z : z ∈ π) are
independent (i.i.d. weights). The probability in Lemma 4.1 is unconditional, and by this independence it equals the
conditional probability given 𝒢. Correct.

**Lemma 4.1: VALID.** One wording issue (cosmetic, fix F1 below): the Remark after Lemma 4.1 says "This is the only place where
the lower tail enters". The hypothesis E ω^- < ∞ also enters through E|ω_0| < ∞, which is needed for Eω_0 and Δ to be finite
and is a hypothesis of Lemma 3.1(i) (the paper's lem:chernoff, last statement). Since ε_K → 0 is itself equivalent to
E ω^- < ∞, nothing changes mathematically.

## 5. Section 5 of constructor_B (Theorem 5.1 = Lemma (M))

**Statement versus (M).** (M) (main.tex l. 708): for every β > 0 there is κ > 0 with
P(∃ π ∈ Π^{(x)}_max : |turn_π| < κ‖x‖) ≤ e^{−κ‖x‖} for x ∈ C_β, ‖x‖ large. Theorem 5.1 gives this for β ∈ (0,1) with n_0
depending only on β, d and the law (never on x), which is the paper's convention for "‖x‖ large" (l. 152). For β ≥ 1,
C_β = {0} and (M) is vacuous. Same statement. ✓

**Constants.** β′ = min(β, 1/d), τ = Δ/24, c_+ = c_+(τ) (Lemma 3.1(i) for ω_0), ε = β′/4, η = e^{−1}, K(η), m_2(η),
m_1 with H(1/m_1) ≤ c_+ε/8, m = max(m_1 + 1, m_2), c_* = min(c_+ε/4, β′/6), and only then κ ≤ min(½, β′/(2m), c_*/4) with
H(κ) + κ ln(d−1) ≤ c_*/2. I checked that **none of c_+, ε, η, K, m_1, m_2, m, c_* depends on κ**: the per-path rate c_* is fixed
before κ, and κ enters Step 1 only through the bound on short chords. This is the crux of the proof and it holds.

**Step 1(i).** All paths from 0 to x have a = x_{i_0} ≥ n/d A-steps and b = n − x_{i_0} ≥ βn B-steps, so min(a,b) ≥ β′n
and π has ≥ β′n chords (Lemma 2.1, N = n). Short chords: ≤ ⌊(m−1)/2⌋·|turn_π| < (m/2)·κn ≤ β′n/4. So |𝒞| ≥ 3β′n/4. ✓

**Step 1(ii).** ξ_h = ω_{π_h}, 1 ≤ h ≤ n − 1 (the endpoints 0 and x are excluded, so a very negative ω_0 or ω_x plays no
role; this is exactly the relative comparison Remark rem:reduction asked for). P(Reg^c) = P(|U| ≥ εn) ≤ P(|U| ≥ ε(n−1)) ≤
e^{−c_+ε(n−1)/4} (Lemma 3.2 with M = n − 1, m_1). A non-typical (s,t) ∈ 𝒞 has an atypical interior I(s,t) of length
L − 1 ≥ m − 1 ≥ m_1, hence I(s,t) ⊂ U and t − 1 ∈ U; (s,t) ↦ t − 1 is injective (Lemma 2.1(a)); so on Reg fewer than
εn = β′n/4 chords of 𝒞 are non-typical, at least β′n/2 are typical, and the best residue class mod 3 (heights may be
negative; any fixed convention for residues works) has |𝒯| ≥ β′n/6. 𝒯 and Reg are functions of (ω_{π_h})_{0≤h≤n} because the
chord set depends only on the fixed geometry of π and on x. ✓

**Step 1(iii).** Maximality of π and splicing (Lemma 2.4(a)): W_π − W_{P(s,t)} + Σ_k ω_{σ_k} ≤ W_π for every member, so
Y(s,t) ≤ W_{P(s,t)} < (Eω_0 + τ)(L−1) on {π maximal} ∩ {(s,t) ∈ 𝒯}. Ties are allowed (≤). ✓

**Step 1(iv).** For deterministic T (a set of chords of 𝒞 with congruent heights), F(s,t), (s,t) ∈ T, are pairwise disjoint
and disjoint from π (Lemma 2.4(b),(c)), so the Y(s,t) are independent of each other and of 𝒢; Reg ∩ {𝒯 = T} ∈ 𝒢; hence
P({π max} ∩ Reg ∩ {𝒯 = T}) ≤ P(Reg ∩ {𝒯=T}) Π_{(s,t)∈T} P(Y(s,t) ≤ (Eω_0+τ)(L−1)) ≤ P(Reg ∩ {𝒯 = T}) η^{|T|}, using Lemma 4.1(a)
(L ≥ m ≥ m_2). The events {𝒯 = T} are disjoint and on Reg only T with |T| ≥ β′n/6 occur, so P({π max} ∩ Reg) ≤ e^{−β′n/6}.
The conditioning identity is correct (independence of a 𝒢-event and of the family σ-fields; no conditioning on a
null event, no circularity: 𝒯 is chosen from the weights on π only, never from the weights of the competitors). ✓

**Step 2.** A path with j turns is determined by its first step, the positions of its turns among {1, …, n−1} and the new
directions: ≤ d(d−1)^j C(n−1, j). Paths with fewer than κn turns: ≤ d(d−1)^{κn} Σ_{j<κn} C(n,j) ≤ d(d−1)^{κn}e^{nH(κ)} (κ ≤ ½;
C(n−1,j) ≤ C(n,j)). Per path ≤ e^{−c_+ε(n−1)/4} + e^{−β′n/6} ≤ 2e^{−c_*(n−1)}. Total ≤ 2de^{c_*}e^{n(H(κ)+κ ln(d−1)) − c_*n} ≤
2de^{c_*}e^{−c_*n/2} ≤ e^{−κn} as soon as n ≥ (4/c_*) ln(2de^{c_*}) (because c_*/2 − κ ≥ c_*/4). ✓

**Remarks after Theorem 5.1.** (1), (2) correct. (3) is correct as stated (for every partition with min(a,b) ≥ β′‖x‖ the
proof runs verbatim, and x ∈ C_β is then not needed), for ‖x‖ ≥ n_0 and |turn_π| < κ‖x‖.

**Hostile special cases tried.** (a) Two-point law P(ω = 0) = 1 − p, P(ω = −M) = p with M huge (E ω^- = pM < ∞): a fixed
L-shaped path is maximal at least when it carries no hole, probability (1−p)^{2a+1} = e^{−2ap(1+o(1))}; exponentially small,
as (M) requires, with a rate that degenerates as p → 0, which the proof allows (c_* depends on the law through Δ = p(1−p)M and
c_+). No contradiction. (b) Weights with a heavy upper tail (Hambly–Martin) have maximal paths built of long straight pieces
between huge weights, but they violate E e^{t_0ω^+} < ∞, i.e. are outside (H); Proposition prop:B already shows that (T1)/(T2)
fail there. (c) Degenerate law: excluded (Δ = 0). (d) d ≥ 3: Lemmas 2.1–2.4 hold for every partition (exhaustive check §2);
the choice A = {i_0} is used. Nothing breaks.

**Theorem 5.1: VALID.**

## 6. Section 6 of constructor_B (Theorem 6.1 = (M′))

**Statement versus (M′).** (M′) (l. 712): there is β > 0 with P(some π ∈ Π^{(n)}_max ends outside C_β) ≤ e^{−βn} for large n.
Theorem 6.1 gives exactly this, with β ∈ (0, 1/8]. ✓

**Step 1.** N = n − 1 ≥ 8m; x ∉ C_β means x_i > (1−β)N for some i (‖x‖ = N); A = {i}, j ≠ i;
g(N) = 2x_i − N > (1 − 2β)N ≥ 3N/4. For every integer w ∈ [0, g(N) − m] ⊂ [0, g(N) − 1], L_w ≥ g(N) − w ≥ m; there are
g(N) − m + 1 > 3N/4 − m such w. Reg = {|U| < N/8} with U built from ξ_h = ω_{π_h}, 1 ≤ h ≤ N, and atypical intervals of length
≥ m_1 (H(1/m_1) ≤ c_+/64 = c_+ε/8 with ε = 1/8): P(Reg^c) ≤ e^{−c_+N/32}. If I_H(w) = {s_w+1, …, N} (length L_w ≥ m ≥ m_1)
is atypical, s_w + 1 ∈ U, and w ↦ s_w + 1 is injective; so on Reg at least 3N/4 − m − N/8 ≥ N/2 values of w are typical
(N ≥ 8m), and a residue class contains |𝒯| ≥ N/6 of them, chosen from the weights on π. Splicing (Lemma 2.6(b)) gives a
competitor with N steps from 0 (it ends elsewhere, which is allowed in Π^{(n)}), so maximality gives Y_H(w) ≤ W_{P_H(w)} <
(Eω_0+τ)L_w. Disjointness (Lemma 2.6(c)) and Lemma 4.1(b) (L_w ≥ m ≥ m_2), exactly as in §5 Step 1(iv): P({π max} ∩ Reg) ≤
e^{−N/6}. Here the excluded site is π_0 = 0; the last site π_N is included in the comparison, which is right for
point-to-anywhere paths. ✓

**Step 2.** Paths of length n from 0 ending outside C_β have fewer than βN steps different from e_i for the (unique,
β ≤ 1/8) dominant i: ≤ d Σ_{k<βN} C(N,k)(d−1)^k ≤ d(d−1)^{βN}e^{NH(β)}. Per path ≤ 2e^{−c_♯N} with c_♯ = min(c_+/32, 1/6).
Total ≤ 2de^{−c_♯N/2} ≤ e^{−βn} for n ≥ n_0 since β ≤ c_♯/4. ✓

**Theorem 6.1: VALID.**

## 7. Section 7 of constructor_B (Corollaries 7.1, 7.2) and my own check of Remark rem:reduction

**Every use of the moment-dependent results in the proof of Theorem A** (grep of main.tex for `cor:turns`, `prop:mu`,
`prop:fewturns`, `lem:chernoff`, `prop:T1`, `t_0`, `\E`):
- `lem:chernoff` is used only in prop:mu (l. 296) and prop:fewturns (l. 307);
- `prop:mu` and `prop:fewturns` are used only in cor:turns (l. 315) and prop:T1 (l. 555, 561);
- `cor:turns` is used only in lem:goodI (l. 411, event G_1 at l. 420), lem:9 (l. 462: κ, the event ℰ, the final bound
  l. 470) and lem:12 (l. 519, event G_1 at l. 531); lem:10 depends on it only through δ_1(β_*) of lem:9 (l. 483), i.e. (M) at
  the cone C_{β_*}; thm:caseI and thm:caseII depend on it only through lem:goodI and lem:12;
- the standing hypothesis E e^{t_0|ω_0|} < ∞ of the paper's sections sec:caseI and sec:caseII (l. 408, 450) is not used
  anywhere else in those sections.
  The other properties of the law that are used: P(ω_0 < −K) → 0 (choice of K in lem:goodI and lem:12, event G_3);
  P(ω_0 > s) → 0 as s ↑ s* when s* is not an atom (choice of a_0 in lem:goodI); existence of atoms a < b < s* (Case I) and
  of an atom a < 1 (Case II); ρ_0 = P(ω_0 > 1 − η_0) < 1 and P(1 − η < ω_0 < 1) → 0 (lem:10); ω ≤ 1 in Case II. All hold for
  every purely atomic non-degenerate law.
- lem:surgery, lem:principle, lem:cost, lem:local, claim:local, lem:chain, lem:geom use no moment.

So Remark rem:reduction is **correct**: (M) (for every β, with n_0 uniform in x) implies (T2) for every purely atomic,
non-degenerate law; the upper exponential moment is not even needed for this implication (it is needed to prove (M)).
The κ of (M) only has to be positive: it enters through ε = min(κ/20, 1/(4d)) in lem:goodI (l. 411), δ_3 = κ/2 in
thm:caseI (l. 438), δ = κp_*^{2d−1}/(64e²) in lem:9 (l. 462) and ε = min(κ/8, 1/(4d)), δ_3 = min(κ/8, δ_2κ/32, …) in lem:12
(l. 519); any κ ∈ (0, ½] will do. The affine
normalisation max Θ = 1 of Case II is harmless because (M) is a statement about Π_max, which is affine invariant (and (H) is
preserved by affine maps anyway).

**(T1).** The second half of Remark rem:reduction and Corollary 7.1: if |Π^{(n)}_max| ≤ 2^{δn} with δ = δ′/2 and no maximal
path ends outside C_{β_1}, the endpoint x ∈ C_{β_1} (‖x‖ = n − 1) of any maximal path has W^{(x)}_max = W^{(n)}_max, hence
Π^{(x)}_max ⊂ Π^{(n)}_max and |Π^{(x)}_max| ≤ 2^{δ′(n−1)} (n ≥ 2); there are C(n+d−2, d−1) ≤ n^{d−1} sites at level n − 1
(each factor (n−1+i)/i ≤ n); so P(|Π^{(n)}_max| ≤ 2^{δn}) ≤ e^{−β_1n} + n^{d−1}e^{−δ′(n−1)} ≤ e^{−δ″n}. ✓

**Corollary 7.1: VALID.** **Corollary 7.2: VALID** ("if": Corollary 7.1 with E ω^- ≤ E|ω| < ∞; "only if": Proposition
prop:B, whose hypotheses are E|ω_0| < ∞ and E e^{tω^+} = ∞ for all t > 0, and which makes (T1) fail and (T2) fail for every
β ∈ (0, 1 − 1/d)).

**How the gap named in Remark rem:reduction is closed.** The remark (l. 717) says that comparing a straight run of length ℓ
with its parallel shifted detours costs only ≈ ℓ^{−1/2} per run, which cannot beat the e^{H(κ)n} paths with κn turns. Constructor
B does not compare runs with detours. It compares the path π along each long chord of its profile with a whole zigzag family
attached to that chord. The family's best member gains ≈ (Δ/2)·L over a typical stretch of π (a linear gain, from the
L/2 − 1 independent binary switches), so each family loses with probability ≤ η = 1/e. A path with few turns has linearly
many long chords, and a third of them carry pairwise disjoint families. The per-path bound e^{−c_*n} therefore has a rate
fixed before κ, and the union bound closes. The lower tail enters only through Markov's inequality on the truncated
deficit, which needs nothing beyond E ω^- < ∞. I found no flaw in this mechanism.

## 8. Numerics

**Rerun of `code_B/`** (at `nice -n 10`, outputs in `code_hostile_B/rerun_codeB_*.txt`): all four tasks (`chord_check.py`;
`heavy_lower.py family 7`, `lpath 13`, `turns 11`) reproduce the constructor's outputs **byte for byte**. The only difference
is the final sentinel line (`LPATH_DONE`, `TURNS_DONE`) in the constructor's files, which the scripts do not print. I checked
every entry of tables N2, N3 and N4 of constructor_B against these outputs, and the N1 count (2285 of 5400 non-vacuous
half-chord cases). All agree.

**My own checks** (`code_hostile_B/`, all written from the text, not from `code_B/`):
- `check_sec2.py` (§2 above): exhaustive check over all directed paths with (d, N) ≤ (2, 12), (3, 7), (4, 5) and all
  partitions: 55,150 (path, partition) cases, 197,516 chord families, 453,690 members spliced, 124,612 congruent pairs, and
  11,614 half-chord cases. Random check, d ∈ {2,3,4,5}, N ∈ {40,100,200}, 60 paths each (all partitions for d ≤ 4; for d = 5,
  A = {1} and A = {1,2}): 228,860 families, 5,976,220 members, 3,398,403 congruent pairs. **Zero violations** of Lemmas 2.1,
  2.2, 2.4, 2.6 and of the long-chord count. There are 257,631 intersecting pairs with non-congruent heights, so the mod-3
  restriction is necessary.
- `lemma41.py`: exact constants of Lemma 4.1 for four laws with heavy lower tails, of the form P(ω = 1) = p_1, P(ω = 0) = p_0,
  P(ω = −k) = q(k^{−α} − (k+1)^{−α}): tail index α = 1.5, 1.1, 1.02 with p_1 = p_0 = 0.45, and α = 1.2 with a rare top value
  (p_1 = 0.05, p_0 = 0.85). τ = Δ/24 ∈ [0.0207, 0.2204]. The smallest K with 3ε_K/(2τ) ≤ 1/(2e) is K ≈ 6.2·10³ (index 1.5),
  6.4·10²¹ (index 1.1), 2.3·10^{113} (index 1.02). These are finite, as the lemma needs, but astronomically large. The full
  constant chain of Theorem 5.1 for `heavy15`, d = 2, β′ = ½: c_K(τ) ≈ 4.2·10^{−6}, m_2 ≈ 4.1·10⁵, c_+ ≈ 1.1·10^{−5},
  m_1 ≈ 1.1·10⁸, c_* ≈ 3.4·10^{−7}, κ ≈ 2.2·10^{−9}. All are positive, so the proof is effective, but the constants have no
  numerical relevance (see N2: the true minimal turn density is ≈ 0.3). Monte Carlo of the single-family loss probability
  η(L) up to L = 2048 for the four laws (2·10⁴ samples per entry): always ≤ 0.17, and decaying only polynomially. For
  α = 1.5 and 1.1 the decay from L = 8 to L = 2048 (factor 0.066, resp. 0.61) matches the rate L^{1−α} (0.0625, resp. 0.57)
  predicted by a single large negative weight; for α = 1.02 it is flat within noise. This agrees with N4. The proof only needs
  η ≤ 1/e at one length m_2.
- `turns_d3.py` (validated against brute-force enumeration of all paths on 300 random small boxes, zero mismatches): d = 3,
  x = (n/3, n/3, n/3), n up to 150. Under `heavy15`, the minimal number of turns among maximal paths per unit length has
  mean ≈ 0.43, with 1% quantile 0.27 → 0.35 and minimum 0.20 → 0.33 as n grows from 30 to 150. log₂(#maximal paths)/n has
  mean ≈ 0.33 and 1% quantile rising from 0.09 to 0.22. No sample with n ≥ 60 has log₂C ≤ 0.02n. The behaviour is the same
  as for Bernoulli weights. This is consistent with (M) and (T2) in d = 3, where constructor_B had no numerics.

Numerics are evidence only; none of the verdicts below depends on them.

## 9. The seven "points for the hostile audit" of constructor_B §9.2

1. Lemma 2.4(c), mixed case and the uniqueness argument: correct (§2 above; the mixed case does not even need the
   congruence; the uniqueness for equal heights is the first-maximiser argument). Exhaustively confirmed.
2. Lemma 2.2: correct; each short chord is assigned to a strict local extremum of g that is a turn, with ≤ ⌊(m−1)/2⌋ chords
   (distinct heights 1, …, ⌊(m−1)/2⌋ below or above it) per turn. Exhaustively confirmed for every m.
3. Lemma 3.2: correct (minimal subcover, alternate members disjoint, 2M-slot count with the product {1..M} × {left, right}).
4. §5 Step 1(ii)–(iv): 𝒯 and Reg are 𝒢-measurable; the families of a deterministic congruent set T are independent of 𝒢 and
   of each other; the conditioning identity is a plain product formula. Correct.
5. Lemma 4.1: the max inequality is correct; Markov's inequality uses only linearity of expectation (distinct sites are needed
   only for the independence of the terms of Ỹ, where they are available); lem:chernoff applies to ω̃ with c_K(τ). Correct.
6. Bookkeeping: m ≥ m_1 + 1 gives L − 1 ≥ m_1 for chords (§5), and L_w ≥ m ≥ m_1 for half-chords (§6). Correct.
7. Corollary 7.1: verified independently (§7 above, with line numbers). Correct, and slightly stronger than stated: (M) ⇒ (T2)
   needs no moment assumption at all.

## 10. Novelty

Searches made during this audit (2026-12-08):
- **Citing works of DKNPS** (OpenAlex, work W2783902639, Ann. Probab. 48 (2020) 2176–2188; filter `cites:`): 6 works.
  Nakajima, *Divergence of shape fluctuation for general distributions in FPP* (AIHP 2020); Fukushima–Junk, *Number of paths
  in oriented percolation as zero temperature limit of directed polymer* (PTRF 2022); Benjamini–Tzalik, *On the number of
  shortest paths in graphs* (2023); Grimmett, *Harry Kesten's work in probability theory* (PTRF 2021); Fukushima, *maximal
  jump size in a continuum model of directed FPP* (2021); Legrand, thesis on polymer adsorption (2021). None concerns
  maximal paths of last-passage percolation with unbounded or heavy-tailed weights.
- **arXiv API** (counts are total hits): `all:"maximal paths" AND all:"last-passage percolation"` (12: DKNPS 1801.05777v1 and
  works on Brownian/exactly solvable LPP geometry), the same with "last passage" (12, same), `abs:"number of maximal paths"`
  (2: DKNPS, and an unrelated Cayley-graph paper), `abs:"number of geodesics" AND abs:"last passage"` (0),
  `abs:"exponentially many" AND abs:percolation AND abs:paths` (0), `abs:"number of optimal paths" AND abs:percolation`
  (2: Nakajima 1709.03647, Zhang 1905.12819, both FPP), `abs:"last-passage percolation" AND heavy AND tail AND paths`
  (3: Hambly–Martin, Berger–Torri, a long-range LPP paper; none counts maximal paths), `abs:"last passage percolation" AND
  abs:"lower tail" AND abs:geodesic` (3: KPZ large-deviation papers), `all:Duminil-Copin AND all:Kesten AND all:Nazarov`
  (1: DKNPS, still at v1), `abs:"directed last-passage percolation" AND abs:turns` (0).
- **Web searches** (4): "maximal paths" "last-passage percolation" exponentially many unbounded weights heavy lower tail;
  DKNPS authors + "number of maximal paths" countable values moment assumptions extension; number of geodesics directed
  LPP discrete weights exponential growth turns bifurcations 2025 2026; geodesics "positive density of turns" percolation
  heavy-tailed weights exponentially many optimal paths atom; plus one restricted to 2024–2026 arXiv. Only DKNPS
  (arXiv v1, journal version, authors' copies, MaRDI entry), Hambly–Martin, KPZ geodesic papers and Nakajima were found.
  Every source repeats the DKNPS remark that the extension "may" hold and leaves it unproved.
- **Closest known result**: Nakajima, J. Stat. Phys. 174 (2019) 259–275, arXiv:1709.03647, Theorem 1. In first-passage
  percolation on Z^d with a "useful" law (only E τ_e < ∞ on the bad tail) that has an atom, liminf N^{−1} log #𝕆_N > c
  almost surely, proved by van den Berg–Kesten resampling. It already appears in the paper's introduction ([Nak]). It is a
  different model (undirected FPP, where large passage times repel geodesics, as very negative weights repel maximal paths
  here), and its conclusion is almost-sure, with no exponentially small exceptional probability. Its method (time-constant
  comparison) gives no bound of the form (M) or (T2). So it does not anticipate the results. It does show that "only a first
  moment of the repelling tail" is a natural threshold.
- The constructor's own openness re-check (constructor_B §0: 6 citing works, nothing newer) matches mine.

**Verdicts.**
- Lemma (M) under (H) (Theorem 5.1): **NEW AS FAR AS WE CAN TELL.** The absolute version (cor:turns, DKNPS Cor. 5) is
  known under two-sided exponential moments. The relative chord/zigzag-family comparison that removes the lower exponential
  moment does not appear in any source found.
- (M′) under (H) (Theorem 6.1): **NEW AS FAR AS WE CAN TELL** (the known version, DKNPS §2.2 / prop:T1, uses prop:mu and
  hence the lower exponential moment).
- Positive answer to Question q:lower, and the dichotomy Corollary 7.2: **NEW AS FAR AS WE CAN TELL.**

## 11. Fixes (all cosmetic; none changes a statement or a proof)

- **F1** (Remark after Lemma 4.1, l. 221). Replace "This is the only place where the lower tail enters" by "This is the only
  place where the lower tail enters beyond the integrability E|ω_0| < ∞ (which is also used in Lemma 3.1(i) and for the
  finiteness of Eω_0 and Δ)". Also replace "The bound η does not improve with L" by "The bound 3ε_K/(2τ) does not improve
  with L (the true loss probability decays only polynomially, N4)".
- **F2** (Theorem 5.1, Step 2). Add the one-line justification Σ_{j<κn} C(n−1, j) ≤ Σ_{j≤κn} C(n, j) ≤ e^{nH(κ)} for κ ≤ ½.
- **F3** (§7, list of uses). Add thm:caseI (δ_3 = κ/2) and thm:caseII (through lem:12) as indirect users of κ, and optionally
  note that (M) ⇒ (T2) holds for every purely atomic non-degenerate law, with no moment assumption.
- **F4** (§8 N3, l. 403). "p(a) ≤ 2e^{−c_*(2a−1)}" holds for a ≥ a_0, with a_0 of order m/β′ (≈ 10⁸ for `heavy15` by my
  computation). Say "for a large".
- **F5** (§10, ledger item 15). The proved form of "zigzag competitors give a cost exponential in the run length" is
  Remark (3) after Theorem 5.1 (whole paths with fewer than κ‖x‖ turns, e.g. one-turn paths), not a per-run statement
  inside an arbitrary path. Rephrase accordingly.

## 12. Verdicts and recommendation

| Result (constructor_B) | Verdict |
|---|---|
| Lemma 2.1 (chord count, injectivity) | VALID |
| Lemma 2.2 (short chords ≤ ⌊(m−1)/2⌋·\|turn_π\|) | VALID |
| Lemma 2.4 (zigzag families: splicing, avoidance of π, mod-3 disjointness) | VALID |
| Lemma 2.6 (half-chords) | VALID |
| Lemma 3.1 (Chernoff, from lem:chernoff) | VALID |
| Lemma 3.2 (sparse atypical intervals) | VALID |
| Lemma 4.1 (one family loses with probability ≤ η, only E ω^- < ∞) | VALID (cosmetic F1 to the Remark after it) |
| Theorem 5.1 = Lemma (M) under (H) | VALID |
| Theorem 6.1 = (M′) under (H) | VALID |
| Corollary 7.1 (positive answer to Question q:lower), with Remark rem:reduction re-verified | VALID |
| Corollary 7.2 (dichotomy for integrable purely atomic laws) | VALID |

**Overall verdict: VALID** (cosmetic fixes F1–F5 recommended; no gap found). Novelty: (M), (M′) and the answer to
Question q:lower are NEW AS FAR AS WE CAN TELL.

**Does this answer Question q:lower?** Yes, completely and positively, as stated. For every purely atomic non-degenerate law
with E e^{t_0ω^+} < ∞ and E ω^- < ∞, (T1) and (T2) hold. Hence, for integrable purely atomic non-degenerate laws,
(T1) ⇔ (T2) ⇔ E e^{tω^+} < ∞ for some t > 0. The answer rests on Theorems 5.1 and 6.1 and on the paper's own proof of
Theorem A through Remark rem:reduction, which I re-verified line by line (§7).

**Meaning for N211** (`problems.yaml`: literature_status STILL OPEN; our_status "… lower-tail condition open; paper final";
progress partial; result partial):
1. Per the protocol, a **blind reconstruction** of Theorem 5.1 (and 6.1) is still required before the status changes. Level 1:
   give hypotheses (H) and the statement of (M); level 2 if needed: the statements of Lemmas 2.1, 2.2, 2.4 and 4.1. (A file
   `blind_reconstruction_B.md` and a folder `code_blind_B/` from a separate run appeared in this target folder while I was
   writing this audit. I did not read them, so this audit is independent of them.)
2. If it succeeds, the clause "lower-tail condition open" in our_status is obsolete. A suitable replacement: "for purely
   atomic non-degenerate laws with E|ω| < ∞, (T1) ⇔ (T2) ⇔ E e^{tω^+} < ∞ (lower tail: integrability suffices)". The
   literature status stays STILL OPEN, since nothing in the literature does this.
3. What remains open in the scope of N211: laws with E ω^- = ∞ (non-integrable lower tail; Question q:lower does not ask
   it), laws with atoms and a continuous part (Theorems 5.1 and 6.1 hold for them, but the surgery of Theorem A needs a
   purely atomic law), and the "polynomial moments without a rate" question. For integrable purely atomic laws, the natural
   reading of the DKNPS remark ("countable sets Θ … unbounded random variables under mild moment assumptions"), the
   answer is now sharp. Whether progress/result move from "partial" is the coordinator's decision. In my view the
   main part of the original remark that stays open is the case of laws with atoms and a continuous part. Non-integrable
   lower tails arguably fall outside "mild moment assumptions".
4. The published paper `paper/lpp-weights/` then needs a revision or addendum: Question q:lower, Remark rem:reduction, the
   sentence after Corollary cor:iff (l. 112), Remark rem:lowertail and the abstract's open-question sentence become
   outdated. Corollary cor:iff can be replaced by Corollary 7.2, and Theorem A's hypothesis E e^{t_0|ω_0|} < ∞ weakened to
   E e^{t_0ω_0^+} < ∞, E ω_0^- < ∞.

Audit completed 2026-12-08 (UTC). No existing file was edited; no git write command was run; scratch code and outputs
are in `targets/lpp-weights/code_hostile_B/` (all files < 15 kB).
