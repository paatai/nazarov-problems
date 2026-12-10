Curated by Paata Ivanisvili

# constructor_A — Is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β? (N139 / P014-Q1)

STATUS (2026-12-10, first pass complete): nothing here is audited. (Q) is NOT settled. Proved: §1–§4, §6, conditional
Corollary 3.4 and Theorem 7.1. Numerics (§5) refute the hypotheses (M) and (B_⊥) for the natural lifted functionals.
Notation and hypotheses (B), (N_β) as in `NOTE.md` §2.
Mechanism chosen: (a) the source's Bang route, analysed and optimized (§2); then a new route (§3–§5): a **lifting** of U^∞ to
"bounded functions in a closed subspace" of an L²-space, which makes the verified inf-projection machinery of the N140 paper
(`paper/hinf-large/main.tex`, cited as [HL]) available for U. The lifted machinery is proved to produce functions with bounded
partial sums; the coefficient lower bound is reduced to lower bounds for lifted Bregman terms, which follow from one a priori
moment estimate (M) for the lifted minimizers. (M) turns out to be false numerically (fiber concentration, §5), so the
missing lemma is formulated in §6 as a non-concentration statement at sign maximizers. Results of [HL] are cited by their LaTeX
labels.

---------------------------------------------------------------------------------------------------------------------------

## §0. Summary of results (tags)

| # | Statement | Tag |
|---|---|---|
| 1.1 | U^∞-ball L²-closed; Poisson dilations; L²-form of Kislyakov's theorem with \|g\| ≤ 1 | [proved] (standard) |
| 1.2 | ‖ψ‖_{U*} ≍ ‖ψ‖_1 up to log; the dual condition (D_c) holds for U with c ≳ β²/log(e/β) | [proved] (easy; likely known in substance) |
| 1.3 | U large ⟺ U κ-large for every unbounded nonincreasing κ | [proved] |
| 1.4 | Sharpness of the log in Kislyakov's theorem via ‖P_+g‖_∞ ≤ ‖g‖_U (f = sgn) | [proved] (elementary; the sharpness itself is Kislyakov's) |
| 1.5 | Finite systems ⟺ uniform solvability in trigonometric polynomial models | [proved] |
| 2.1 | The source's route with optimal weights: loss κ(a) = 16β^{−2}/W(log(32e/(β²a²))) for every nonincreasing integrable W, W(0) = 1 (e.g. κ ≍ L(log L)^{1+η}) | [proved]; a minor sharpening of the source's Proposition (the source says such gains are "hardly noticeable") |
| 2.2 | Within that route the loss is never O(log 1/a) (λW(λ) → 0) | [proved] (statement about the route) |
| 3.1–3.3 | Lifting: Ω = 𝕋×ℤ×{±}, Γ isometry, ‖ΓF‖_{L^∞(Ω)} ≤ ‖F‖_U ≤ 2‖ΓF‖_{L^∞(Ω)}; the [HL] inf-projection machinery on (Ω, R = ΓL²) gives F* ∈ U^∞ with ‖F*‖_U ≤ 2M and ε̄_jRe(F*,ψ_j) ≥ Br_j/(2a_j) | [proved] |
| 3.4 | Moment hypothesis (M) ⟹ U^∞ large (countable systems), U large (finite systems) | [conditional on (M)] |
| 4.1–4.2 | No nonconstant multipliers of R; one-fiber concentration defeats every test function | [proved] |
| 5.1–5.3 | (M) fails; Bregman constants collapse; the lifted construction itself loses the coefficient on an orthonormal pair | [numerical] |
| 6.1 | U is large for orthonormal systems with sup‖ψ_j‖_p ≤ M_0, some p > 2 (explicit constant) | [proved] (probably folklore) |
| 7.1 | Missing lemma (B_⊥) ⟹ U^∞ large for orthonormal systems with (N_β); (B_⊥) is numerically false for the natural lifted functionals | [conditional]; [numerical] |

Full ledger: §8. The question (Q) itself remains open.

---------------------------------------------------------------------------------------------------------------------------

## §1. Preliminaries

Throughout, ‖f‖_U := sup_{m≤n}‖S_{m,n}f‖_∞ ∈ [0,∞] for f ∈ L²(𝕋); U^∞ = {f: ‖f‖_U < ∞}; U = closure of trigonometric
polynomials in ‖·‖_U. P_{≥m} (resp. P_{<m}) is the orthogonal projection of L²(𝕋) onto span{z^k : k ≥ m} (resp. k < m).

**Lemma 1.1.** (a) For s > 0 the set B_s = {f ∈ L² : ‖f‖_U ≤ s} is convex and closed in L², and B_s ⊂ sB_{L^∞}.
(b) For f ∈ U^∞ and 0 < r < 1 let f_r = P_r * f (f̂_r(k) = r^{|k|}f̂(k)). Then f_r ∈ U, ‖f_r‖_U ≤ ‖f‖_U, ‖f_r‖_∞ ≤ ‖f‖_∞, and
‖f_r − f‖_2 → 0 (r → 1). Hence the L²-closure of {g ∈ U : ‖g‖_U ≤ s} is B_s.
(c) (L²-form of Kislyakov's theorem.) There is an absolute constant C' such that for every f ∈ L^∞ with ‖f‖_∞ ≤ 1 and every
δ ∈ (0,1] there is g ∈ U with ‖g‖_∞ ≤ 1, ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ C'(1 + log(1/δ)); g is real if f is real.

*Proof.* (a) Convexity is clear. If f_i → f in L² then for fixed m ≤ n, S_{m,n}f_i → S_{m,n}f uniformly (finitely many
coefficients, each moving by at most ‖f_i − f‖_2), so ‖S_{m,n}f‖_∞ ≤ s. Since S_{−n,n}f → f in L², a subsequence converges a.e.,
so |f| ≤ s a.e.
(b) S_{m,n}f_r = P_r * S_{m,n}f, and P_r ≥ 0, ∫P_r dμ = 1, so ‖S_{m,n}f_r‖_∞ ≤ ‖S_{m,n}f‖_∞; likewise ‖f_r‖_∞ ≤ ‖f‖_∞. Since
Σ_k|f̂_r(k)| ≤ ‖f‖_2Σ_k r^{|k|} < ∞, the Fourier series of f_r converges absolutely, so S_{m,n}f_r → f_r uniformly as m → −∞,
n → +∞ independently, i.e. f_r ∈ U. ‖f_r − f‖_2² = Σ_k(1 − r^{|k|})²|f̂(k)|² → 0 by dominated convergence. The last claim
follows from (a) and (b).
(c) Kislyakov [Ki95] (*A sharp correction theorem*, Studia Math. 113 (1995) 177–196, abstract): for f ∈ L^∞, ‖f‖_∞ ≤ 1, and
ε > 0 there is φ, 0 ≤ φ ≤ 1, with φf ∈ U^∞, mes{φ ≠ 1} ≤ ε‖f‖_1, ‖φf‖_U ≤ C_K(1 + log ε^{−1}); here U^∞ is the space of
functions with uniformly bounded Fourier sums Σ_{m≤k≤n}. Apply it with ε = δ²/4: since 0 ≤ 1 − φ ≤ 1 and ‖f‖_∞ ≤ 1,
‖f − φf‖_2 ≤ mes{φ ≠ 1}^{1/2} ≤ δ/2, and |φf| ≤ |f| ≤ 1. By (b) choose r with ‖(φf)_r − φf‖_2 ≤ δ/2 and put g = (φf)_r:
g ∈ U, ‖g‖_∞ ≤ 1, ‖g‖_U ≤ ‖φf‖_U ≤ C_K(1 + log 4 + 2 log δ^{−1}), and ‖f − g‖_2 ≤ δ. If f is real, φf and g are real. ∎

(The 1979 and 1994 versions recorded in `NOTE.md` §3.4 give the same conclusion with other constants; only (c) is used below.)

**Lemma 1.2.** (a) For real ψ ∈ L² with ‖ψ‖_2 ≤ 1 and b = ‖ψ‖_1 > 0,
‖ψ‖_{U*} := sup{|(g,ψ)| : g ∈ U, ‖g‖_U ≤ 1} satisfies b ≥ ‖ψ‖_{U*} ≥ b/(2C'(1 + log(2/b))).
(b) Under (B) + (N_β), for every b ∈ ℓ²(J), b_j ≥ 0, Σb_j² = 1, there is real g ∈ U with ‖g‖_U ≤ 1 and
Σ_j b_j|(g,ψ_j)| ≥ c_β := (2/(3π))β²/(2C'(1 + log(3π/β²))).

*Proof.* (a) |(g,ψ)| ≤ ‖g‖_∞‖ψ‖_1 ≤ ‖g‖_U b. For the lower bound apply Lemma 1.1(c) to f = sgn ψ with δ = b/2: (g,ψ) ≥
(f,ψ) − ‖f − g‖_2‖ψ‖_2 ≥ b/2, and divide g by ‖g‖_U ≤ C'(1 + log(2/b)).
(b) Nazarov's L^∞ theorem (Part 2, src L325–333, p = ∞) with targets b_j gives F with ‖F‖_∞ ≤ (3π/2)β^{−2} and |(F,ψ_j)| ≥ b_j.
Let σ_j = sgn(F,ψ_j) and h = Σ_jσ_jb_jψ_j (convergent in L² by (B), ‖h‖_2 ≤ 1). Then (F,h) = Σ_jb_j|(F,ψ_j)| ≥ 1, so
‖h‖_1 ≥ 1/‖F‖_∞ ≥ (2/(3π))β². By (a) there is real g, ‖g‖_U ≤ 1, with (g,h) ≥ ‖h‖_1/(2C'(1 + log(2/‖h‖_1))), and
Σ_jb_j|(g,ψ_j)| ≥ Σ_jσ_jb_j(g,ψ_j) = (g,h). Since x ↦ x/(1 + log(2/x)) is increasing on (0,1], the bound follows. ∎

So the dual problem of the source's conjecture (Part 1, L70–96) is solvable for U; by `targets/large-spaces` (Q3 ⟺ FD-Q3 ∧ Q4)
this alone does not give largeness.

**Lemma 1.3 (κ-reduction).** Call U *κ-large* (κ: (0,1] → [1,∞) nonincreasing) if for every a with a_j > 0, Σa_j² ≤ 1, there
is F ∈ U with |(F,ψ_j)| ≥ a_j/κ(a_j) ∀ j. If U is κ-large for every unbounded nonincreasing κ, then U is large.

*Proof.* Let b_j > 0, Σb_j² = 1. The function t ↦ τ(t) := Σ_{j: b_j ≤ t}b_j² is nondecreasing and τ(t) → 0 as t ↓ 0 (dominated
convergence, every b_j > 0). Choose 1 = t_0 > t_1 > ⋯ ↓ 0 with τ(t_k) ≤ 4^{−k} and put κ_0(a) = (3/2)^k for a ∈ (t_{k+1}, t_k].
Then κ_0 is nonincreasing, unbounded, κ_0 ≥ 1, and Σ_jb_j²κ_0(b_j)² ≤ Σ_k(9/4)^kτ(t_k) ≤ Σ_k(9/16)^k = 16/7. Let A = (16/7)^{1/2},
a_j = b_jκ_0(b_j)/A (so Σa_j² ≤ 1, a_j ≥ b_j/A), and κ(a) = κ_0(Aa) for a ≤ 1/A, κ(a) = 1 for a > 1/A; κ is nonincreasing and
unbounded. By hypothesis there is F ∈ U with |(F,ψ_j)| ≥ a_j/κ(a_j). Since Aa_j ≥ b_j, κ(a_j) ≤ κ_0(b_j), hence
|(AF,ψ_j)| ≥ Aa_j/κ_0(b_j) = b_j. ∎

(The "Σa_j² ≤ 1" form of κ-largeness is equivalent to the "= 1" form: rescaling a ↦ a/‖a‖ increases each a_j/κ(a_j).)

**Lemma 1.4 (why Kislyakov's log is forced for single functions).** For g ∈ U^∞, ‖P_+g‖_∞ ≤ ‖g‖_U. For f = sgn(sin θ),
P_+f = ±½ − (i/π)log|cot(θ/2)|; hence if ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ M with M ≥ 1, then M ≥ (2π)^{−1}log(1/(πδ²)).

*Proof.* P_+g = L²-lim_{n→∞}S_{0,n}g and |S_{0,n}g| ≤ ‖g‖_U, so |P_+g| ≤ ‖g‖_U a.e. Since f = (4/π)Σ_{k≥0}sin((2k+1)θ)/(2k+1),
P_+f = (2/(iπ))Σ_{n>0 odd}z^n/n = (1/(iπ))log((1+z)/(1−z)), and (1+z)/(1−z) = i cot(θ/2) on 𝕋, which gives the formula. For
|θ| ≤ 1, |cot(θ/2)| ≥ 1/|θ|, so |P_+f| ≥ π^{−1}log(1/|θ|). On E = {|θ| ≤ e^{−2πM}} (μ(E) = e^{−2πM}/π) we get
|P_+(f − g)| ≥ 2M − M = M, so δ² ≥ ‖P_+(f−g)‖_2² ≥ M²e^{−2πM}/π ≥ e^{−2πM}/π. ∎

This is the mechanism behind the sharpness statement in Kislyakov's 1979 paper; it shows that any argument which must
approximate *every* truncation P_Bf_ε within δ in L² by functions of U-norm o(log 1/δ) fails (`NOTE.md` F1).

**Lemma 1.5 (polynomial models).** Let 𝒫_N = span{z^k : |k| ≤ N}. (a) For F ∈ 𝒫_N, ‖F‖_U = sup_{−N≤m≤n≤N}‖S_{m,n}F‖_∞.
(b) Let J be finite, {ψ_j}_{j∈J} with (B) + (N_β). For N large, {S_{−N,N}ψ_j} satisfies (B) and (N_{β/2}); if F ∈ 𝒫_N solves
the coefficient problem for {S_{−N,N}ψ_j} then (F,ψ_j) = (F,S_{−N,N}ψ_j), so F solves it for {ψ_j}. Hence: *U is C(β)-large
for all finite systems* ⟸ *every system in every 𝒫_N with (B) + (N_{β/2}) admits solutions in 𝒫_N with ‖F‖_U ≤ C(β/2)*
(and conversely, with the roles of β, β/2 exchanged, by projecting a solution: ‖S_{−N,N}F‖_U ≤ ‖F‖_U).
(c) If U^∞ is C-large for all finite subsystems of a countable system, it is C-large for the system (B_C L²-closed; weak limits;
`targets/large-spaces` C5). For U itself the passage from finite to countable systems is not automatic (P014-Q4).

*Proof.* (a) S_{m,n}F = S_{max(m,−N),min(n,N)}F. (b) ‖S_{−N,N}ψ_j − ψ_j‖_2 → 0 for each of the finitely many j, so
∫|S_{−N,N}ψ_j| ≥ β/2 for N large; ‖Σc_jS_{−N,N}ψ_j‖_2 ≤ ‖Σc_jψ_j‖_2 ≤ ‖c‖. For F ∈ 𝒫_N, (F,ψ_j) = (F,S_{−N,N}ψ_j) by Parseval.
For the converse direction, S_{m,n}S_{−N,N}F = S_{m',n'}F. (c) As in `targets/large-spaces` (Prop. 5.1 of its paper). ∎

---------------------------------------------------------------------------------------------------------------------------

## §2. The source's route, optimized, and its limit

Setting of the source (Part 3, src L575–766): s = 4/β, B = sB_{L^∞} (truncation), f_ε = Σ_jε_ja_jψ_j, and for δ > 0 a standard
set B(δ) = conv{0, g_1, …, g_N} where the g_m are Kislyakov approximants (Lemma 1.1(c), applied to h_m/s) of a finite δ/2-net
{h_m} of the compact set K = {P_Bf_ε}. Then B(δ) ⊂ B (since |g_m| ≤ s), every P_Bf_ε is within δ of B(δ), and every element of
B(δ) has ‖·‖_U ≤ C's(1 + log(2s/δ)) (convexity of the norm).

**Proposition 2.1.** Let W: [0,∞) → [0,1] be nonincreasing with W(0) = 1 and ∫_0^∞W(λ)dλ < ∞. Under (B) + (N_β), for every
a with a_j > 0, Σa_j² = 1, there is real F ∈ U with
‖F‖_U ≤ (4C'/β)(1 + log(8/β) + ∫_0^∞W)   and   |(F,ψ_j)| ≥ (β²/16)·a_j·W(log(32e/(β²a_j²)))   for every j.

*Proof.* Let δ_k = e^{−k} and w_k = W(k) − W(k+1) ≥ 0 (k ≥ 0), so Σ_kw_k = W(0) − lim W = 1 − W(∞); since ∫W < ∞, W(∞) = 0.
Put Φ = Σ_kw_kΦ_{B(δ_k)} (Bang functionals, src L518–523; 0 ≤ Φ_{B'}(f) ≤ ‖f‖² for standard B', so the series converges
uniformly on the unit ball, and Φ is continuous). As in the source (L545–552), ε ↦ Φ(f_ε) attains its maximum at some ε̄;
f = f_ε̄, f'_j = f − 2ε̄_ja_jψ_j. Summing Bang's Property (L524–538) with weights w_k gives
0 ≤ Φ(f) − Φ(f'_j) ≤ 4ε̄_ja_j(F,ψ_j) − Σ_kw_k‖P_{B(δ_k)}f − P_{B(δ_k)}f'_j‖²,   F := Σ_kw_kP_{B(δ_k)}f.
By the L^∞ computation (L597–616) ‖P_Bf − P_Bf'_j‖ ≥ βa_j, and by the source's Lemma 2 (L495–518; hypotheses: P_{B(δ)}g ∈ B and
P_Bg ∈ B(δ) + δB_{L²} for g ∈ {f, f'_j}, ‖g‖_2 ≤ 1) ‖P_{B(δ)}g − P_Bg‖ ≤ (2δ)^{1/2}; so for δ_k ≤ β²a_j²/32,
‖P_{B(δ_k)}f − P_{B(δ_k)}f'_j‖ ≥ βa_j/2. Hence ε̄_j(F,ψ_j) ≥ (β²a_j/16)Σ_{k≥k_j}w_k = (β²a_j/16)W(k_j), where
k_j = ⌈log(32/(β²a_j²))⌉ ≤ log(32e/(β²a_j²)), and W(k_j) ≥ W(log(32e/(β²a_j²))). Finally
‖F‖_U ≤ Σ_kw_kC's(1 + log(2s) + k) = C's(1 + log(8/β) + Σ_{k≥1}W(k)) ≤ C's(1 + log(8/β) + ∫_0^∞W), using
Σ_kkw_k = Σ_{k≥1}W(k) (Abel summation; all terms ≥ 0) and W(k) ≤ ∫_{k−1}^kW. The series defining F converges absolutely in the
Banach space U, so F ∈ U; F is real since all g_m are real. ∎

**Examples.** W(λ) = min(1, λ^{−γ/2}) (γ > 2) recovers the source's loss |log a|^{γ/2}; W(λ) = min(1, 1/(λ(log λ)^{1+η}))
(η > 0, λ ≥ e) gives κ(a) ≍_β log(1/a)·(log log(1/a))^{1+η}, i.e. F ∈ U with |(F,ψ_j)| ≥ a_j whenever
Σ_ja_j²log²(1/a_j)(log log(1/a_j))^{2+2η} < ∞. This is the "better choice" the source calls hardly noticeable (L755–757); it is
recorded only to fix the exact class of losses of the route.

**Proposition 2.2 (limit of the route).** In Proposition 2.1 the loss κ(a) := 16β^{−2}/W(log(32e/(β²a²))) always satisfies
κ(a)/log(1/a) → ∞ as a → 0. More generally, for any weights w_k ≥ 0 and scales δ_k used in the source's functional, the gain at
level a is G(a) = Σ_{k: δ_k ≤ β²a²/32}w_k and the U-bound used is Σ_kw_k log(1/δ_k) ≥ log(32/(β²a²))·G(a) (Markov); finiteness of
the bound forces G(a)log(1/a) → 0.

*Proof.* The Markov inequality is immediate; and Σ_{k: log(1/δ_k) ≥ λ}w_k log(1/δ_k) → 0 as λ → ∞ (tail of a convergent series),
so λ·G(·) → 0. For Proposition 2.1, ∫W < ∞ and monotonicity give (λ/2)W(λ) ≤ ∫_{λ/2}^λW → 0. ∎

So with the U-norm estimated by the triangle inequality over the scales, the source's architecture cannot reach loss O(log 1/a)
(γ = 2), let alone the full answer. The heuristic reason (not a theorem): if the truncations P_Bf_ε share a jump, the
approximants at precision δ_k all have conjugates ≈ π^{−1}log(1/δ_k) near the jump (Lemma 1.4), and these add up in P_+F.
**A different architecture is needed: the U-norm control must come from the functional itself, not from approximating
L^∞-truncations.** This is what §3 does.

---------------------------------------------------------------------------------------------------------------------------

## §3. Lifting U^∞ to bounded functions in a closed subspace, and the inf-projection construction

Fix a probability ν = (ν_m)_{m∈ℤ} with ν_m > 0 for all m. Let Ω = 𝕋 × ℤ × {+,−}, ρ = μ ⊗ ν ⊗ (counting measure on {±}), so
ρ(Ω) = 2, and H = L²(Ω, ρ) (complex). Points of Ω are written (θ, m, ±) and functions u ∈ H as families (u_{m,+}, u_{m,−})_m of
functions on 𝕋, ‖u‖_H² = Σ_m ν_m(‖u_{m,+}‖_2² + ‖u_{m,−}‖_2²). For F ∈ L²(𝕋) put

  (ΓF)_{m,+} = P_{≥m}F,   (ΓF)_{m,−} = P_{<m}F.

**Lemma 3.1 (lifting).** (a) Γ: L²(𝕋) → H is a linear isometry, R := ΓL²(𝕋) is a closed subspace, Γ*u = Σ_mν_m(P_{≥m}u_{m,+} +
P_{<m}u_{m,−}) (convergent in L²(𝕋)), Γ*Γ = I, P_R = ΓΓ* and R^⊥ = ker Γ*.
(b) For every F ∈ L²(𝕋): ‖ΓF‖_{L^∞(Ω)} ≤ ‖F‖_U ≤ 2‖ΓF‖_{L^∞(Ω)} (values in [0,∞]). In particular F ∈ U^∞ iff ΓF ∈ L^∞(Ω).
(c) Γ ∘ (Poisson dilation) = (fiberwise Poisson dilation) ∘ Γ, and |(ΓF)_{m,±}| ≤ ‖F‖_U pointwise for F ∈ U.

*Proof.* (a) ‖ΓF‖_H² = Σ_mν_m(‖P_{≥m}F‖² + ‖P_{<m}F‖²) = Σ_mν_m‖F‖² = ‖F‖². For u ∈ H and a finite set A ⊂ ℤ,
‖Σ_{m∈A}ν_m(P_{≥m}u_{m,+} + P_{<m}u_{m,−})‖ ≤ Σ_{m∈A}ν_m(‖u_{m,+}‖ + ‖u_{m,−}‖) ≤ (2Σ_{m∈A}ν_m)^{1/2}(Σ_{m∈A}ν_m(‖u_{m,+}‖² +
‖u_{m,−}‖²))^{1/2}, so the series converges, and ⟨ΓF, u⟩_H = ⟨F, Γ*u⟩ term by term. An isometry has closed range,
Γ*Γ = I, ΓΓ* is the orthogonal projection onto the range, and R^⊥ = ker Γ*.
(b) Let s = ‖F‖_U < ∞. For fixed m, S_{m,n}F → P_{≥m}F in L² as n → ∞ and |S_{m,n}F| ≤ s, so (a.e. convergent subsequence)
|P_{≥m}F| ≤ s a.e.; likewise P_{<m}F = lim_n S_{−n,m−1}F. Hence |ΓF| ≤ s ρ-a.e. Conversely, if |ΓF| ≤ t ρ-a.e., then since every
fiber has positive weight, |P_{≥m}F| ≤ t a.e. on 𝕋 for every m, and S_{m,n}F = P_{≥m}F − P_{≥n+1}F gives ‖S_{m,n}F‖_∞ ≤ 2t.
(c) Both sides multiply the k-th Fourier coefficient by r^{|k|}; the inequality is (b). ∎

So U^∞ is, up to the factor 2, the space of *bounded* elements of the closed subspace R of an L²-space of finite measure — the
same structure as H^∞ ⊂ H² ⊂ L²(𝕋) in the N140 problem (one fiber, R = H²), but with infinitely many fibers.

**Setting for the rest of §3.** Fix 1/2 < α ≤ 1, s > 0, and let Φ = Φ_{α,s}, φ = φ_{α,s}, ω = ω_{α,s}(r) = (1 + r²/s²)^{−α},
M = s·m_α, m_α = ∫_0^∞(1+t²)^{−α}dt, be as in [HL, lem:phialpha] (Φ_{1,1}(z) = |z|arctan|z| − ½log(1+|z|²),
M = π/2). Quoted properties ([HL] lem:phialpha (i)–(v), verified there): Φ ∈ C^∞(ℝ²) radial and convex, |∇Φ(z)| < M,
|∇Φ(z)| ≤ |z|; 0 ≤ Φ(z) ≤ |z|²/2; |Φ(z) − Φ(w)| ≤ M|z − w|; ∇Φ is 1-Lipschitz; for the pointwise Bregman divergence
D_Φ(z', z) = Φ(z') − Φ(z) − Re(∇Φ(z) \bar{(z' − z)}):
  ½|z' − z|²ω((|z|² + |z'|²)^{1/2}) ≤ D_Φ(z', z) ≤ ½|z' − z|²;    and φ(r) = s²q_α(r/s) ≥ s²q_α(1)min(r/s, r²/s²).
For g ∈ H let I(g) = ∫_Ω Φ(g)dρ and Br(g', g) = I(g') − I(g) − Re⟨∇Φ(g), g' − g⟩_H = ∫_Ω D_Φ(g', g)dρ.

**Lemma 3.2 (the [HL] inf-projection machinery on (H, R, R^⊥)).** Let λ > 0.
(a) I is convex, 0 ≤ I(g) ≤ ½‖g‖_H², |I(g) − I(h)| ≤ M√2‖g − h‖_H, and d/dt I(g + th)|_{t=0} = Re⟨∇Φ(g), h⟩_H.
(b) For f ∈ H, J_f(k) = I(f + k) + (λ/2)‖k‖² has a unique minimizer k = k_λ(f) on R^⊥. With Ψ_λ(f) = J_f(k), g = f + k,
G = ∇Φ(g): G + λk ∈ R (i.e. P_{R^⊥}G = −λk); I(g) ≤ Ψ_λ(f) ≤ I(f) ≤ ½‖f‖²; |G| < M on Ω; ‖P_{R^⊥}G‖ = λ‖k‖ ≤ √λ‖f‖.
(c) (Splitting.) For f, f' ∈ R, with k, k', g, g' as in (b) and F_λ := P_RG = G + λk:
  Ψ_λ(f) − Ψ_λ(f') = Re⟨F_λ, f − f'⟩ − Br(g', g) − (λ/2)‖k' − k‖².
(d) (Signs.) Let ψ_1, …, ψ_n be real with (B), a_j ≥ 0, Σa_j² ≤ 1, f_ε = Σ_jε_ja_jΓψ_j ∈ R (‖f_ε‖ ≤ 1 by (B) and (a) of
Lemma 3.1). If ε̄ is a *single-flip local maximum* of ε ↦ Ψ_λ(f_ε) (in particular a global maximum), f = f_ε̄ and
f'_j = f − 2ε̄_ja_jΓψ_j, then 2a_jε̄_jRe⟨F_λ, Γψ_j⟩ ≥ Br(g'_j, g) for every j.
(e) (Test functions.) If g' − g = −tΓψ + h with t ∈ ℝ, ψ ∈ L²(𝕋), h ∈ R^⊥, and V = (|g|² + |g'|²)^{1/2}, then for every
τ ∈ R ∩ L^∞(Ω), τ ≠ 0:  Br(g', g) ≥ (t²/2)|⟨τ, Γψ⟩|² / ∫_Ω|τ|²ω(V)^{−1}dρ.

*Proof.* This is [HL] lem:I, lem:partial, lem:split, lem:signs, lem:test (transferred to Φ_{α,s} by [HL] lem:transfer)
with (L²(𝕋), H², \bar{H²_0}) replaced by (H, R, R^⊥); we repeat the steps. (a) Pointwise from the
quoted properties; for the Lipschitz bound ∫|g − h|dρ ≤ ρ(Ω)^{1/2}‖g − h‖; the difference quotients of t ↦ Φ(g + th) are
dominated by M|h| ∈ L¹(ρ) (ρ finite). (b) J_f is continuous, convex, and λ-strongly convex on R^⊥ (parallelogram law), so a
minimizing sequence is Cauchy and the minimizer is unique. Differentiating t ↦ J_f(k + th), h ∈ R^⊥, and replacing h by ih:
⟨G + λk, h⟩ = 0 ∀ h ∈ R^⊥. The inequalities: I(g) ≤ J_f(k) ≤ J_f(0) = I(f) ≤ ½‖f‖², (λ/2)‖k‖² ≤ J_f(k) ≤ ½‖f‖².
(c) I(g) − I(g') = −Re⟨G, g' − g⟩ − Br(g', g), g' − g = (f' − f) + (k' − k); ⟨G, f − f'⟩ = ⟨F_λ, f − f'⟩ as f − f' ∈ R;
Re⟨G, k' − k⟩ = −λRe⟨k, k' − k⟩ as k' − k ∈ R^⊥ and G = F_λ − λk; and λRe⟨k, k' − k⟩ + (λ/2)(‖k‖² − ‖k'‖²) = −(λ/2)‖k' − k‖².
(d) f'_j = f_ε for ε = ε̄ with the j-th sign flipped, so Ψ_λ(f) ≥ Ψ_λ(f'_j); apply (c) with f − f'_j = 2ε̄_ja_jΓψ_j.
(e) ⟨τ, h⟩ = 0, so t⟨τ, Γψ⟩ = −⟨τ, g' − g⟩, and by Cauchy–Schwarz and the lower bound for D_Φ,
t²|⟨τ,Γψ⟩|² ≤ ∫|τ|²ω(V)^{−1}dρ · ∫|g' − g|²ω(V)dρ ≤ ∫|τ|²ω(V)^{−1}dρ · 2Br(g', g); the first integral is finite because
ω(V)^{−1} ≤ 1 + V²/s² and V ∈ L²(ρ). ∎

**Theorem 3.3 (lifted construction, finite systems).** Let ψ_1, …, ψ_n be real with (B), a_j ≥ 0, Σa_j² ≤ 1. For λ_i = 1/i
let ε̄^{(i)} be a single-flip local maximum of Ψ_{λ_i}(f_ε) and g^{(i)}, g'^{(i)}_j the corresponding functions. Then there are
ε̄ ∈ {±1}^n, a subsequence (i_l) with ε̄^{(i_l)} = ε̄, and F* ∈ U^∞ with ‖F*‖_U ≤ 2M such that
  ε̄_j Re(F*, ψ_j) ≥ limsup_l Br(g'^{(i_l)}_j, g^{(i_l)}) / (2a_j)   for every j with a_j > 0.
F* = Γ*G*, where G* is a weak limit of ∇Φ(g^{(i_l)}); Re F* ∈ U^∞ has the same properties (‖Re F*‖_U ≤ ‖F*‖_U, NOTE A1).

*Proof.* There are finitely many sign vectors, so some ε̄ occurs for infinitely many i. Along these i, G_i = ∇Φ(g^{(i)})
satisfies |G_i| ≤ M, hence ‖G_i‖_H ≤ M√2; pass to a weakly convergent subsequence, G_i ⇀ G*. The set {u : |u| ≤ M ρ-a.e.} is
convex and closed, hence weakly closed, so |G*| ≤ M. P_{R^⊥} is weakly continuous and ‖P_{R^⊥}G_i‖ ≤ √λ_i → 0, so
P_{R^⊥}G* = 0: G* = ΓF* with F* = Γ*G*. By Lemma 3.1(b), ‖F*‖_U ≤ 2‖G*‖_∞ ≤ 2M. Since Γψ_j ∈ R,
⟨F_{λ_i}, Γψ_j⟩ = ⟨G_i, Γψ_j⟩ → ⟨G*, Γψ_j⟩ = ⟨F*, ψ_j⟩ = (F*, ψ_j) (ψ_j real), and Lemma 3.2(d) passes to the limit. ∎

So **the lifted construction produces functions with bounded partial sums for free**; everything is reduced to lower bounds
for the lifted Bregman terms. For finite systems F* can be replaced by an element of U (dilation, Lemma 1.1(b)).

**Corollary 3.4 (conditional theorem).** Hypothesis **(M) = (M_{α,s,ν}; K)**: for every f ∈ R with ‖f‖_H ≤ 1 and every
λ ∈ (0,1], the function g = f + k_λ(f) satisfies ∫_Ω Υ_α(|g|/s)dρ ≤ K, where Υ_α(x) = (1 + x²)^α − 1.
If (M) holds, then for every finite real system with (B) + (N_β) and every a with Σa_j² ≤ 1 there is real F ∈ U^∞ with
  ‖F‖_U ≤ 16·M·L_β²·(1 + K)·β^{−2},  L_β := C'(1 + log(2/β)),  and |(F, ψ_j)| ≥ a_j for all j.
Consequently U^∞ is C-large (C = the bound above) for every countable system with (B) + (N_β) (Lemma 1.5(c)), and U is
(1+η)C-large for every finite system and every η > 0 (Lemma 1.1(b)). [conditional on (M)]

*Proof.* Fix j with a_j > 0. By the proof of Lemma 1.2(a) (b = ‖ψ_j‖_1 ≥ β, ‖ψ_j‖_2 ≤ 1) there is real T ∈ U with
‖T‖_U ≤ C'(1 + log(2/b)) ≤ L_β and (T, ψ_j) ≥ β/2. Put τ = ΓT: τ ∈ R, |τ| ≤ L_β (Lemma 3.1(b)), ⟨τ, Γψ_j⟩ = (T, ψ_j) ≥ β/2.
For λ = λ_i, g'_j − g = −2ε̄_ja_jΓψ_j + (k'_j − k) with k'_j − k ∈ R^⊥, so Lemma 3.2(e) applies with t = 2ε̄_ja_j. Since
y ↦ (1 + y)^α − 1 is concave and vanishes at 0, it is subadditive on [0,∞), so ω(V)^{−1} = 1 + Υ_α(V/s) ≤ 1 + Υ_α(|g|/s) +
Υ_α(|g'_j|/s); (M) applied to f and f'_j (both of norm ≤ 1) gives ∫|τ|²ω(V)^{−1}dρ ≤ L_β²(2 + 2K). Hence
Br(g'_j, g) ≥ 2a_j²(β/2)²/(2L_β²(1+K)) = a_j²β²/(4L_β²(1+K)), and Theorem 3.3 gives ε̄_jRe(F*, ψ_j) ≥ a_jβ²/(8L_β²(1+K)).
F = 8L_β²(1+K)β^{−2}·Re F* has the stated properties (ψ_j real, so (Re F*, ψ_j) = Re(F*, ψ_j)). ∎

*Remarks.* (1) (M) is the exact analogue of the a priori estimate of [HL] (lem:keyalpha: ∫_𝕋Υ_α(|g|/s)dm ≤ s^{−2}σ_α for all
f ∈ H², ‖f‖ ≤ 1), which there is proved from the Euler–Lagrange identity tested against multiples of g by bounded analytic
functions (module structure of H²). (2) What holds unconditionally is only L¹-type control: from I(g) ≤ ½ and
φ(r) ≥ s²q_α(1)min(r/s, r²/s²), ∫_Ω min(|g|/s, |g|²/s²)dρ ≤ (2s²q_α(1))^{−1} = A_α/s². Since Υ_α(x) ≍ x^{2α} with 2α > 1, this
is not enough, and §4–§5 show that the gap is real. (3) The constants in Corollary 3.4 are not optimized.

---------------------------------------------------------------------------------------------------------------------------

## §4. Two obstructions (rigorous)

**Lemma 4.1 (R has no nonconstant multipliers).** If w ∈ L^∞(Ω) and wR ⊂ R, then w is ρ-a.e. constant.

*Proof.* Fix K ∈ ℤ. Γz^K equals z^K on the fibers (m,+), m ≤ K, and (m,−), m > K, and 0 elsewhere. Let wΓz^K = ΓG. On (m,+),
m > K, we get P_{≥m}G = 0, so P_{>K}G = 0; on (m,−), m ≤ K, P_{<m}G = 0, so P_{<K}G = 0. Hence G = c_Kz^K, and then
w_{m,+}z^K = P_{≥m}(c_Kz^K) = c_Kz^K for m ≤ K and w_{m,−}z^K = c_Kz^K for m > K, i.e. w_{m,+} = c_K (m ≤ K) and w_{m,−} = c_K
(m > K). For K, K' ≥ m both c_K and c_{K'} equal w_{m,+}, so c_K = c is independent of K, and w ≡ c. ∎

So the step of [HL] that produces the a priori bound (testing the Euler–Lagrange equation G + λk ∈ H² against wg, w ∈ H^∞, which
uses H^∞·H² ⊂ H²) has no analogue for R: the only admissible multipliers are constants, which give back the L¹ bound of
Remark (2).

**Lemma 4.2 (concentration on one fiber defeats every test function).** Let ψ ∈ L²(𝕋), m_0 ∈ ℤ, R_0 ≥ 0, and let V ≥ 0 be
measurable on Ω with V ≥ R_0 on the whole fiber {m_0} × 𝕋 × {±}. Then for every 1/2 < α ≤ 1 and τ ∈ R ∩ L^∞(Ω), τ ≠ 0,
  |⟨τ, Γψ⟩|² / ∫_Ω|τ|²ω(V)^{−1}dρ ≤ ‖ψ‖_2²·ω(R_0)/ν_{m_0} = ‖ψ‖_2² / (ν_{m_0}(1 + R_0²/s²)^α).

*Proof.* Let u ∈ H be ν_{m_0}^{−1}(P_{≥m_0}ψ, P_{<m_0}ψ) on the fiber m_0 and 0 elsewhere. Then Γ*u = ψ = Γ*Γψ, so
Γψ − u ∈ R^⊥ and ⟨τ, Γψ⟩ = ⟨τ, u⟩ for τ ∈ R. By Cauchy–Schwarz, |⟨τ,u⟩|² ≤ ∫|τ|²ω(V)^{−1}dρ · ∫|u|²ω(V)dρ, and
∫|u|²ω(V)dρ ≤ ω(R_0)ν_{m_0}^{−2}·ν_{m_0}(‖P_{≥m_0}ψ‖² + ‖P_{<m_0}ψ‖²) = ω(R_0)‖ψ‖²/ν_{m_0}. ∎

*Consequence.* Take V = R_0·1_{fiber m_0} with R_0 = s/ν_{m_0}. Then ∫_Ω min(V/s, V²/s²)dρ = 2 (the only kind of control that
holds unconditionally, Remark (2) of §3), while the best test-function bound in Lemma 3.2(e) is ≤ ‖ψ‖²ν_{m_0}^{2α−1} → 0 as
ν_{m_0} → 0. Since ν is summable, light fibers always exist. Hence: *no lower bound for the lifted Bregman terms can follow
from L¹-type information on the minimizers; one needs to exclude concentration of minimizers on light fibers.* In the one-fiber
case of [HL] the outer-function test (lem:outer, lem:key) needs only L¹/weak-L² information; Lemma 4.2 shows that this has no
lifted analogue. [proved]

---------------------------------------------------------------------------------------------------------------------------

## §5. Numerical evidence on the lifted construction (evidence only)

**Setup** (`code_A/lifted.py`; checks in `code_A/check_lifted.py`). Polynomial models: f ∈ 𝒫_N real, dual variable
F ∈ 𝒫_{Np} (Np ≥ N), fibers m ∈ [−Np, Np+1] with the tails of ν merged into the two end fibers, circle discretized by
8–32·(2Np+1) points. Functional Φ = Φ_{1,1} (arctan; M = π/2), λ = 0 (exact constraint Γ*g = f). By convex duality the
partial minimizer is g = ∇Φ*(ΓF) = tan|ΓF|·ΓF/|ΓF|, where F maximizes the concave dual Re⟨F, f⟩ − ∫_Ω −log cos|ΓF| dρ
(Newton–CG). Validation: adjoint identity and Γ*Γ = I to 1e−17, gradient and Hessian by finite differences (relative error
2e−11), constraint residual ‖Γ*g − f‖ ≤ 1e−11 (≤ 1e−9 in §5.4), primal value = dual value to 1e−16. Fiber weights: geometric ν_m ∝ θ^{|m−1/2|}
(θ = 0.8, 0.9), Cauchy ν_m ∝ (1 + (m − ½)²)^{−1}, uniform on [−Np, Np+1]. Test functions: f_0 = D_N/‖D_N‖ (normalized
Dirichlet kernel), or modulated f_0 ∝ 2cos(Kθ)D_N (spectrum near ±K, where the fibers are light). Raw outputs: `code_A/out_*.txt`.

**5.1. The moment hypothesis (M) fails** (`exp_moments.py`; ∫_Ω|g|²dρ is (M) for α = 1, s = 1). [numerical]

| ν | f_0 | N | Np | K | ∫_Ω\|g\|² | max\|g\| | mass share of heaviest fiber |
|---|---|---|---|---|---|---|---|
| geometric 0.9 | Dirichlet | 8 | 32 | 0 | 2.03 | 40 | 0.28 |
| geometric 0.9 | modulated | 8 | 32 | 24 | 96.2 | 1339 | 0.50 |
| geometric 0.9 | modulated | 16 | 32 | 16 | 201.6 | 2466 | 0.50 |
| uniform | Dirichlet | 32 | 64 | 0 | 48.6 | 1429 | 0.50 |
| uniform | modulated | 32 | 64 | 32 | 537.4 | 8488 | 0.50 |
| Cauchy | Dirichlet | 16 | 32 | 0 | 936.2 | 10861 | 0.50 |

For comparison, g = Γf_0 has ∫|Γf_0|² = 1. Refinement (`exp_hessian.py refine`, geometric 0.9, N = 4, K = 12): grid 8/16/32·(2Np+1)
at Np = 16 gives 4.36/4.27/4.17; window Np = 16/20/24/32 gives 4.27/44.7/50.9/42.7 (at Np = 16 the transition fibers are
merged with a heavy tail fiber; from Np = 20 on they are individual light fibers, and the value stabilizes near 45). The
weighted L² mass sits on one fiber (and its conjugation-symmetric partner): this is the fiber concentration of Lemma 4.2.

*Mechanism* [heuristic]: in the dual, the barrier ν_m·(−log cos|(ΓF)_{m,±}|) on a light fiber acts almost as the hard constraint
|P_{≥m}F|, |P_{<m}F| < π/2; the dual optimum (close to an arctan-type function of f on the heavy fibers) has partial sums
overshooting π/2 near the peak of f, so the constraint is active on light transition fibers. The multiplier there has total
mass O(1) but density ≍ 1/ν_m, so g stays bounded in L¹ (Remark (2) of §3) but not in L^q for any q > 1. Since ν is summable,
modulating f to light fibers should make (M) fail for every ν and every α > 1/2.

**5.2. The infinitesimal Bregman constant degenerates, also orthogonally to f** (`exp_qmin.py`). [numerical]
At λ = 0, Br(g', g) is the Bregman divergence of the convex inf-projection Ψ_0(f) = min{I(g) : Γ*g = f}, with gradient F and
(in the models) Hessian H^{−1}, H = Γ*∇²Φ*(ΓF)Γ ≥ I. So for f' = f − tψ, Br = (t²/2)q(ψ) + o(t²), q(ψ) = ⟨H^{−1}ψ, ψ⟩.
q_all := min over real unit ψ (= 1/λ_max(H)); q_⊥ := min over real unit ψ ⊥ f; ‖·‖_1 of the minimizing ψ in brackets.

| ν | N | Np | K | q_all | q_⊥ (‖ψ‖_1) |
|---|---|---|---|---|---|
| geometric 0.8 | 4 | 8 | 0 | 1.0e−1 | 0.24 (0.55) |
| geometric 0.8 | 4 | 12 | 4 | 7.2e−3 | 0.20 (0.51) |
| geometric 0.8 | 4 | 16 | 8 | 2.4e−4 | 0.13 (0.56) |
| geometric 0.8 | 4 | 20 | 12 | 9.6e−5 | 4.2e−4 (0.45) |
| Cauchy | 2, 4, 6, 8 | 2N | 0 | 2.0e−1 … 1.0e−3 | 0.41, 0.24, 0.12, 0.038 (0.69 … 0.50) |
| uniform | 4 | 8, 16, 24 | 0, 8, 16 | 1.1e−1 … 2.6e−3 | 0.25, 0.15, 0.012 (0.53, 0.54, 0.37) |

The q_all-direction is essentially f itself (in the linear regime of Φ the functional is nearly positively homogeneous along
rays). q_⊥ is the relevant constant for sign flips (§7); it also collapses, with admissible minimizers (‖ψ‖_1 ≥ 0.37).

**5.3. The construction itself fails on two-element orthonormal systems** (`exp_pair_qperp2.py`). [numerical]
System {ψ_1 = f_0, ψ_2}, ψ_2 the minimizer of q over real unit ψ ⊥ {f_0, F_0} (F_0 = dual optimum at f = a_1f_0, so that the
"base correlation" (F_0, ψ_2) vanishes); a_2 = 0.05, a_1 = (1 − a_2²)^{1/2}. The construction takes the sign pattern maximizing
Ψ_0(f_ε) and outputs F (‖F‖_U ≤ 2max|ΓF| < π). Printed: the coefficient ratios and Br/a_2² (computed from dual values,
Br = Ψ_0(f') − Ψ_0(f) − Re(F, f' − f)).

| ν | N | Np | K | q | ‖ψ_2‖_1 | (F,ψ_1)/a_1 | ε̄_2(F,ψ_2)/a_2 | Br/a_2² |
|---|---|---|---|---|---|---|---|---|
| Cauchy | 4 | 8 | 0 | 0.243 | 0.57 | 0.571 | 0.243 | 0.486 |
| Cauchy | 6 | 12 | 0 | 0.122 | 0.53 | 0.498 | 0.124 | 0.247 |
| Cauchy | 8 | 16 | 0 | 0.038 | 0.50 | 0.448 | 0.041 | 0.083 |
| geometric 0.8 | 4 | 12 | 4 | 0.200 | 0.51 | 0.457 | 0.200 | 0.400 |
| geometric 0.8 | 4 | 16 | 8 | 0.173 | 0.41 | 0.487 | 0.176 | 0.352 |
| geometric 0.8 | 4 | 20 | 12 | 6.4e−4 | 0.41 | 0.479 | 7.1e−4 | 1.4e−3 |

Refinement of the last row (`exp_pair_qperp2_refine.py`): grid 32·(2Np+1) points gives q = 4.1e−4, ratio 4.6e−4,
Br/a_2² = 9.3e−4; window Np = 24 gives q = 5.7e−4, ratio 6.3e−4, Br/a_2² = 1.3e−3. One step further (K = 16, Np = 24):
q = 1.7e−4, ‖ψ_2‖_1 = 0.40, ratio 1.8e−4, Br/a_2² = 3.7e−4 — the decay continues, roughly like the weight of the transition
fibers (θ^K).
In every row ε̄_2(F,ψ_2)/a_2 ≈ q and Br/a_2² ≈ 2q (linear response). In the last row the construction delivers
|(F,ψ_2)| ≈ 7·10^{−4}a_2 with ‖F‖_U < π, for an orthonormal pair with ∫|ψ_j| ≥ 0.4, whose coefficient problem is trivially
solvable with ‖F‖_U = O(1). When the base correlation is not removed (`exp_pair_qperp.py`), the coefficient is often rescued
by it (e.g. uniform, K = 16: ratio 0.60 with Br/a_2² = 0.023), which is luck, not a mechanism.

**5.4. Full construction on small adversarial orthonormal systems** (`exp_system.py`): ψ_j ∝ 2cos(7jθ)D_3 (disjoint spectra,
common peak), single-flip local maximum of the signs: min_j ε̄_j(F,ψ_j)/a_j = 0.47/0.51 (n = 3, geometric 0.8, flat/geometric
a), 0.44/0.51 (n = 4, geometric 0.8), 0.43 (n = 4, uniform, flat a), 0.45 (n = 4, Cauchy, flat a). These generic systems are
harmless; the failure in 5.3 needs a direction adapted to the minimizer. [numerical]

**Conclusion of §5.** The lifted construction produces bounded-partial-sum functions as proved (Theorem 3.3), but with a
fixed fiber measure and the arctan functional its coefficient bound degrades on systems placed at light fibers. (M) fails,
and so does the orthogonal Bregman bound (B_⊥) of §7. The route needs a new non-concentration device.

---------------------------------------------------------------------------------------------------------------------------

## §6. An unconditional subclass result: orthonormal systems bounded in some L^p, p > 2

The source records (src L92–94) that U is large for orthonormal systems with sup_j‖ψ_j‖_∞ < ∞. The same minor-corrections
scheme (de Leeuw–Kahane–Katznelson, src L101–203), fed with Kislyakov's theorem in the L²-form of Lemma 1.1(c) and with
truncation at a growing level, needs only a uniform L^p bound with p > 2.

**Theorem 6.1.** Let p > 2, M_0 ≥ 1, and let {ψ_j}_{j∈J} (J countable) be a real orthonormal system with ‖ψ_j‖_p ≤ M_0 for all
j. Put K_0 = (p−1)^{1/2}M_0, η = (p−2)/4, Λ = max{1, (8(1 + K_0^{p/2}))^{2/(p−2)}}, and
  C(p, M_0) = exp(1/(1 − 2^{−η})) · 2C'Λ [ (1 + (p/2)log Λ)/(1 − 2^{−1/2}) + (p/4)(log 2)·2^{−1/2}/(1 − 2^{−1/2})² ].
Then for every (a_j), a_j ≥ 0, Σa_j² ≤ 1, there is real F ∈ U with ‖F‖_U ≤ C(p, M_0) and |(F, ψ_j)| ≥ a_j for every j.
(Such systems satisfy (N_β) with β = M_0^{−p/(p−2)}, by ‖ψ‖_2 ≤ ‖ψ‖_1^{(p−2)/(2(p−1))}‖ψ‖_p^{p/(2(p−1))}; so this is a subclass of
(Q) containing systems that are not uniformly bounded.) [proved]

*Proof.* **Step 0 (random signs).** Let K ⊂ J and real (c_j)_{j∈K} with Σc_j² ≤ b². Then E_ε‖Σ_{j∈K}ε_jc_jψ_j‖_p^p ≤ (K_0b)^p,
so some choice of signs gives ‖Σ_Kε_jc_jψ_j‖_p ≤ K_0b. Indeed, for finitely many terms and fixed θ, Khinchine's inequality with
the hypercontractive constant (Bonami: ‖Σε_jx_j‖_{L^p(ε)} ≤ (p−1)^{1/2}(Σx_j²)^{1/2}, p ≥ 2) gives
E|Σε_jc_jψ_j(θ)|^p ≤ (p−1)^{p/2}(Σc_j²ψ_j(θ)²)^{p/2}; integrate in θ and use Minkowski's inequality in L^{p/2}:
‖Σc_j²ψ_j²‖_{p/2} ≤ Σc_j²‖ψ_j‖_p² ≤ M_0²b². For infinite K the series converges in L²(𝕋 × {±1}^K) (orthonormality), and Fatou's
lemma along an a.e. convergent subsequence of partial sums gives the same bound.
**Step 1 (decomposition).** Let f be real with ‖f‖_p ≤ K_0b (b > 0) and λ ≥ 1. Then f = g + h with g ∈ U real,
‖g‖_U ≤ bA(λ), A(λ) := C'λ(1 + (p/2)log λ), and ‖h‖_2 ≤ bΔ(λ), Δ(λ) := λ^{1−p/2}(1 + K_0^{p/2}). Indeed,
‖f1_{|f|>bλ}‖_2² ≤ (bλ)^{2−p}‖f‖_p^p ≤ b²λ^{2−p}K_0^p; and Lemma 1.1(c), applied to f1_{|f|≤bλ}/(bλ) with δ = λ^{−p/2} ∈ (0,1],
gives real g_0 ∈ U with ‖g_0‖_U ≤ C'(1 + (p/2)log λ) and ‖f1_{|f|≤bλ}/(bλ) − g_0‖_2 ≤ λ^{−p/2}; take g = bλg_0.
**Step 2 (iteration).** Let b_k = 2^{−k}, λ_k = Λ2^{k/2}, A_k = A(λ_k), Δ_k = Δ(λ_k), c_k = 4Δ_k (k ≥ 0). By the choice of Λ,
c_0 = 4Λ^{1−p/2}(1 + K_0^{p/2}) ≤ ½ and c_k = c_02^{−kη}, so c_k ≤ ½ and Σ_kc_k ≤ ½(1 − 2^{−η})^{−1}. We construct real
F_k ∈ U such that J_k := {j : |(F_k, ψ_j)| < a_j} satisfies Σ_{j∈J_k}a_j² ≤ b_k² and
‖F_{k+1}‖_U ≤ (‖F_k‖_U + 2b_kA_k)/(1 − c_k). Start with F_0 = 0. Given F_k, Step 0 (K = J_k, c_j = a_j, b = b_k) gives signs
with f := Σ_{j∈J_k}ε_ja_jψ_j, ‖f‖_p ≤ K_0b_k, and Step 1 with λ = λ_k gives f = g + h. Put F_{k+1} = (F_k + 2g)/(1 − c_k).
By orthonormality (f, ψ_j) = ε_ja_j for j ∈ J_k and (f, ψ_j) = 0 otherwise, so |(F_k + 2f, ψ_j)| ≥ a_j for every j (for
j ∈ J_k: ≥ 2a_j − |(F_k,ψ_j)| > a_j; for j ∉ J_k: = |(F_k, ψ_j)| ≥ a_j). If j ∈ J_{k+1}, then
(1 − c_k)a_j > |(F_k + 2g, ψ_j)| ≥ a_j − 2|(h, ψ_j)|, i.e. 2|(h,ψ_j)| > c_ka_j; by Bessel's inequality
Σ_{j∈J_{k+1}}a_j² ≤ 4c_k^{−2}Σ_j|(h,ψ_j)|² ≤ 4c_k^{−2}b_k²Δ_k² = b_k²/4 = b_{k+1}².
**Step 3 (limit).** Inductively ‖F_k‖_U ≤ P·S with P = Π_i(1 − c_i)^{−1} ≤ exp(2Σ_ic_i) ≤ exp(1/(1 − 2^{−η})) and
S = Σ_{i≥0}2b_iA_i = 2C'Λ[(1 + (p/2)log Λ)Σ_i2^{−i/2} + (p/4)(log 2)Σ_ii2^{−i/2}], which is the bracket in C(p, M_0). Since
‖F_{k+1} − F_k‖_U ≤ 2(c_kPS + 2b_kA_k) is summable, F_k → F in U and ‖F‖_U ≤ PS = C(p, M_0). If a_j > 0 and j ∈ J_k then
a_j² ≤ 4^{−k}; so for k > log_4(1/a_j²), |(F_k, ψ_j)| ≥ a_j, and in the limit |(F, ψ_j)| ≥ a_j. ∎

*Remarks.* (1) Orthonormality is used only in "(f, ψ_j) = ε_ja_j1_{J_k}(j)"; for Bessel systems this step fails (`NOTE.md` F3),
and Bang's device is needed. (2) Novelty: a routine extension of the bounded case quoted in the source; we did not find it stated
(literature not searched systematically), so treat it as probably folklore. (3) The open part of (Q) for orthonormal systems is
the systems with (N_β) that are not uniformly bounded in any L^p, p > 2 (an L² mass that can concentrate on small sets);
Bessel systems are not covered by the known results of `NOTE.md` §3 even under uniform boundedness (case S3b).

---------------------------------------------------------------------------------------------------------------------------

## §7. The missing lemma

Everything in §3 works for any family of convex functions Φ_m (one per fiber) with sup_m sup_z|∇Φ_m(z)| ≤ M and the two-sided
Bregman bounds of §3 (the proofs of Lemma 3.2 and Theorem 3.3 use only these properties fiberwise). For such a *lifted
functional* L = (ν, (Φ_m)) write Ψ^L_λ, k_λ, Br as in Lemma 3.2.

**Lemma (B_⊥) [missing].** There are a lifted functional L and constants c_0, γ_0 ∈ (0,1] depending only on β such that for
all λ ∈ (0,1], all f, f' ∈ R with ‖f‖_H, ‖f'‖_H ≤ 1 and f − f' = tΓψ, where t ∈ ℝ, ψ is real, ‖ψ‖_2 ≤ 1, ‖ψ‖_1 ≥ β and
|⟨f, Γψ⟩| ≤ γ_0:
  Br(f' + k_λ(f'), f + k_λ(f)) ≥ c_0t².

**Theorem 7.1 ((B_⊥) suffices for orthonormal systems).** If (B_⊥) holds, then for every finite real orthonormal system with
(N_β) and every a with Σa_j² ≤ 1 there is real F ∈ U^∞ with ‖F‖_U ≤ M/(c_0γ_0) and |(F, ψ_j)| ≥ a_j for all j. Hence U^∞ is
M/(c_0γ_0)-large for every countable orthonormal system with (N_β) (Lemma 1.5(c)), and U is large for every finite one
(Lemma 1.1(b)). [proved, conditional on (B_⊥)]

*Proof.* Apply Lemma 3.2(d) and Theorem 3.3 to a'_j = γ_0a_j (Σa'_j² ≤ γ_0² ≤ 1). With f = Σ_iε̄_ia'_iΓψ_i and
f'_j = f − 2ε̄_ja'_jΓψ_j (both of norm ≤ 1), orthonormality gives ⟨f, Γψ_j⟩ = ⟨Σ_iε̄_ia'_iψ_i, ψ_j⟩ = ε̄_ja'_j, so
|⟨f, Γψ_j⟩| ≤ γ_0, and (B_⊥) with t = 2ε̄_ja'_j gives Br(g'_j, g) ≥ 4c_0a'_j². Theorem 3.3 gives
ε̄_jRe(F*, ψ_j) ≥ 2c_0a'_j = 2c_0γ_0a_j with ‖F*‖_U ≤ 2M; take F = Re F*/(2c_0γ_0). ∎

For Bessel systems the same argument covers every j with |⟨f, Γψ_j⟩| ≤ γ_0. Since Σ_j|⟨f, Γψ_j⟩|² ≤ ‖f‖² ≤ 1 (analysis form of
(B)), at most γ_0^{−2} indices are exceptional, but they depend on the sign maximizer, and handling them needs a further idea.

**Why the near-orthogonality condition.** Without it the statement is false already infinitesimally: along the ray through f
the lifted functional is nearly positively homogeneous, and q_all (§5.2) is down to 1e−4 with admissible directions.

**Status of (B_⊥).** At λ = 0 its infinitesimal form is q_⊥ ≥ 2c_0 (§5.2). For L = (ν, Φ_{1,1}) with ν geometric, Cauchy or
uniform, q_⊥ falls to 4·10^{−4}, 3.8·10^{−2} and 1.2·10^{−2} on the test families, and the construction itself loses the
coefficient (§5.3: ratio 7·10^{−4}; with the grid refined to 32·(2Np+1) points, 4.6·10^{−4}; window Np = 24, 6.3·10^{−4};
K = 16, 1.8·10^{−4}).
So **(B_⊥) is numerically false for the natural lifted functionals**. The cause is the light-fiber saturation of §5.1 together
with Lemma 4.2. A proof along these lines therefore needs a lifted functional whose minimizers do not saturate on light
fibers. With a fiber-independent gradient bound this seems hard, because the dual constraint |ΓF| ≤ M is the same on every
fiber, while the primal cost of using a fiber is proportional to its weight. We do not know such a functional.

**What remains open, in order of size.**
1. (Smallest, within the lifting framework) a lifted functional satisfying (B_⊥); by Theorem 7.1 this closes the orthonormal
   case for U^∞ (all countable systems) and U (finite systems).
2. The exceptional indices for Bessel systems (at most γ_0^{−2} per sign maximizer).
3. Countable systems for U itself (P014-Q4 issue; the source's C(T) trick is available once uniform finite bounds exist in a
   form that is stable under the trick).

---------------------------------------------------------------------------------------------------------------------------

## §8. Final claims ledger (this file)

| # | Claim | Tag |
|---|---|---|
| 1.1–1.5 | Preliminaries: L²-closed U^∞-ball, dilations, L²-Kislyakov with ‖g‖_∞ ≤ 1; ‖ψ‖_{U*} ≍ ‖ψ‖_1 up to log and (D_c) for U; κ-reduction; sharpness mechanism; polynomial models | [proved] |
| 2.1 | Bang + Kislyakov with optimal weights: loss κ(a) = 16β^{−2}/W(log(32e/(β²a²))), any nonincreasing integrable W (e.g. log(1/a)(log log(1/a))^{1+η}) | [proved] (minor sharpening of the source) |
| 2.2 | That route never reaches loss O(log 1/a) | [proved] (statement about the route) |
| 3.1 | Lifting: Γ isometry, ‖ΓF‖_∞ ≤ ‖F‖_U ≤ 2‖ΓF‖_∞; U^∞ = bounded elements of a closed subspace R ⊂ L²(Ω) | [proved] |
| 3.2–3.3 | Inf-projection machinery on (Ω, R): automatic F* ∈ U^∞, ‖F*‖_U ≤ 2M, ε̄_jRe(F*,ψ_j) ≥ Br_j/(2a_j) | [proved] |
| 3.4 | Under the moment hypothesis (M): U^∞ large (countable systems), U large (finite systems), ‖F‖_U ≤ 16ML_β²(1+K)β^{−2} | [conditional on (M)] |
| 4.1 | R has no nonconstant bounded multipliers (the [HL] a priori estimate has no analogue) | [proved] |
| 4.2 | Concentration on one fiber defeats every test function; L¹ control cannot give Bregman bounds | [proved] |
| 5.1 | (M) fails for geometric, Cauchy, uniform fiber weights (∫\|g\|² up to 936; fiber concentration) | [numerical] |
| 5.2 | Infinitesimal Bregman constants q_all, q_⊥ collapse (to 1e−4 and 4e−4) with admissible directions | [numerical] |
| 5.3 | The lifted construction loses the coefficient on an orthonormal pair (ratio 7e−4, robust under refinement) | [numerical] |
| 6.1 | U is C(p,M_0)-large for real orthonormal systems with sup‖ψ_j‖_p ≤ M_0, p > 2 (explicit C) | [proved] (probably folklore) |
| 7.1 | (B_⊥) ⟹ U^∞ large for orthonormal systems with (N_β) | [proved, conditional on (B_⊥)] |
| (B_⊥) | Near-orthogonal Bregman lower bound for some lifted functional | [to prove]; numerically false for the natural functionals |
| (Q) | U large for Bessel systems with (N_β) | open (not proved, not disproved) |
