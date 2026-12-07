# Blind reconstruction B — target dilation-lifting (N104), claims D1–D6

Curated by Paata Ivanisvili. Blind reconstructor, **level 1** (statements only). Read: `targets/ROLES.md`,
`blind_statements_B.md`, `NOTE.md` §§1–5, `data/pdf/P051_bobkov.txt` (Bobkov–Nazarov, cited [BN]). Not read: `NOTE.md` §§6–7,
constructor files, audit/blind files, other code folders. No comparison with a written proof was made (the written proofs are
forbidden reading for this task); the comparison is left to the coordinator.

**Status: COMPLETE (level 1).** I reconstructed all six claims with my own proofs. D1, D2, D3, D4 are VALID. D4(i): yes.
D4(ii): no. D5 and D6 are VALID WITH FIXES: D5(b) holds only for the normalized measure μ = V^{−(m+1)}/N; D6(c) is true, but
the case b < 0 is not covered by D5(b) and needs one extra (elementary) certificate. Nothing is INVALID or INCONCLUSIVE.

## Verdict table

| Claim | Verdict | Key idea |
|---|---|---|
| D1 | VALID | The test set B′ = (0, δb] gives val = φ_κ(S(b)) − (three nonnegative deficits). Zero deficit forces every ρ to avoid (δb, b): on the bounded interval (0, 1/κ) the only equality cases of (F1) are ρ ⊂ (0, δb] and ρ ⊂ [b, 1/κ), because an exponential piece cannot be completed log-concavely inside a bounded interval (Lemma L2). Then λ_inc = ν_κ on (δb, b), impossible (nondecreasing vs strictly decreasing density). Attainment: compactness (Helly for λ_inc; weak compactness of w on P([0, 1/κ]); weak closedness of log-concave laws including Dirac masses, Lemma L3; upper semicontinuity of ρ ↦ ρ([b, 1/κ])^δ; no mass at the endpoints because the mixture is ≤ ν_κ). |
| D2 | VALID | (a) ν_κ is the Gamma(m, rate m) mixture of exponential laws; the value is the Laplace transform at δb, i.e. S(δb) = φ_κ(S(b)); B′ = (0, δb] gives the matching upper bound. (b) Write λ_0 as a mixture of Dirac masses and apply Jensen to t ↦ t^δ; then the strict power-mean inequality for κ > 0. |
| D3 | VALID | (F2) for λ_inc, homogeneity of M_κ, and ∂_y M_κ(G, y; δ) = (1 − δ)(M_κ/y)^{1−κ} ≤ 1 − δ for y ≥ G when κ ≤ 1. |
| D4 | VALID; (i) yes; (ii) no | ρ_s has density sΨ′e^{−s(Ψ−1)}, log-concave; the Gamma(m,1) integral of e^{−s(Ψ−1)} is Ψ^{−m} = G; (F1) and the same Laplace transform give exactly 1 − φ_κ(G(b)). (i) Borell's inequality applied to half-lines gives Ψ = G^κ convex. (ii) log Ψ′ = log q + O(1) tends to −∞ only logarithmically, while a concave function tending to −∞ at −∞ does so at least linearly. |
| D5 | VALID WITH FIXES | (a) VALID: min(p, c) is nondecreasing on J because p ≥ p(b) ≥ c on [x_m, b]; V_c = h∘V with h(v) = (v^{−(m+1)} − c)^{−1/(m+1)} convex increasing; Gamma integral. (b) VALID once μ is normalized (μ = V^{−(m+1)}/N, N = (ε + a)/(mεa); then the mixing law is Gamma(m,1)); the inequality reduces to t^δ(1 + δy) < δt(1 + y) + 1 − δ, t = θ^{−1/m} > 1, y = ab ≥ 0. |
| D6 | VALID WITH FIXES | (a) VALID: concavity of φ_κ (κ ≤ 1) gives 1 − φ_κ(ZG + 1 − Z) ≤ Z(1 − φ_κ(G)). (b) VALID: affine convex extension of V beyond β_k, Borell's lemma, (a), and the limit k → ∞. (c) Conclusion true, but D5(b) covers only b ≥ 0; for b < 0 add the certificate λ_inc = μ|_J (density increasing on (−∞, 0)), value 1 − δμ(J) ≥ φ_κ(G(b)). |

Statements flagged as not correct as written (with corrected versions):
- **D5(b)**: with V = max(1 − εx, 1 + ax), V^{−(m+1)} has total mass N = (ε + a)/(mεa), which is 1 only when 1/ε + 1/a = m.
  Corrected: μ = μ_{ε,a} = V^{−(m+1)}/N, and the mixing measure of (a) is divided by N (it becomes Gamma(m,1)). Without the
  normalization, the formulas of (a) give the value N·θ^δ(1 + δab)^{−m}.
- **D6(c)**: "combining (a) with D5(b)" proves the claim only for 0 ≤ b < R. Corrected: for b < 0 use the monotone certificate
  of §6(c); then the conclusion holds for every b < R, every R ∈ ℝ, every δ ∈ (0,1).
- Range of κ (not errors, but necessary): D1 fails at κ = 1 (§1, remarks); the "hence" of D2(b) needs κ > 0; D3 and D6(a)
  use κ ≤ 1 exactly once (∂_y M_κ ≤ 1 − δ, resp. concavity of φ_κ).

Hypotheses checklist:
- Dirac masses in the log-concave class. D1: the proof handles them, and the conclusion (no certificate reaches the target;
  the supremum is attained) is the same with or without them (§1, remarks). D2(b): the bound val ≤ G^δ holds with or without
  them (Hölder variant in §2). D2(a), D4, D5 use only non-degenerate laws.
- Compactness and limits. D1, Step 3: Helly (λ_inc), weak compactness on P([0, 1/κ]) (w), Lemma L3 (closedness of the class,
  proved here in one dimension), upper semicontinuity of the value, no mass at the endpoints. D6(b): limit β_k ↑ β, using
  continuity of φ_κ at G(b) ∈ (0, 1). D2(a), D4, D5: Gamma/Laplace identities by Tonelli (nonnegative integrands).
- Range of κ: D1 needs 0 < κ < 1; D2(a), D4, D5, D6(b), D6(c) are for κ = −1/m, m > 0 real; D2(b) is for all κ (bound) and
  κ > 0 (conclusion); D3 and D6(a) for κ ≤ 1.

---

## 0. Conventions and preliminary lemmas

**0.1 Conventions.** K = (α, β); μ is a probability with density p > 0 on K; b ∈ K; J = (α, b); G = G(b) = μ([b, β)). Since
J and [b, β) partition K, μ(J) = 1 − G, so χ_κ(μ(J)) = 1 − φ_κ(G); and 0 < G < 1 because p > 0. LC(K) denotes the log-concave
probabilities on K in the sense of the task: Dirac masses δ_x, x ∈ K, and probabilities with a density f that is > 0 and
log-concave on an open subinterval I ⊂ K and 0 outside I (such f agrees a.e. with e^{−U}, U convex and finite on I; we always
use this continuous version). LC(ℝ), LC([0, c]) are defined in the same way. P(X) is the set of Borel probabilities on X with
the weak topology. M_κ(x, y; δ) is as in the task for x, y > 0; at x = 0 we use the continuous extensions
M_κ(0, y; δ) = (1 − δ)^{1/κ}y (κ > 0) and 0 (κ ≤ 0), so φ_κ(u) = M_κ(u, 1; δ) is defined and continuous on [0, 1].

**0.2 The certificate bound.** For a (Mix⁺) certificate, comparing total masses gives 1 = w(LC) + λ_inc(J) + λ_0(K), with
w(LC) = ∫1 dw. For B′ ∈ 𝓑_b, (F1), (F2) and λ_0(B′) ≤ λ_0(J) give

  μ(B′) ≤ ∫(1 − ρ([b, β))^δ) w(dρ) + δλ_inc(J) + λ_0(J) = 1 − val,

because λ_0(K) − λ_0(J) = λ_0([b, β)). (For every Borel E, ρ ↦ ρ(E) is Borel on P(K): it is lower semicontinuous for open E,
and the class of E for which it is Borel is a Dynkin system containing the π-system of open sets.) So a certificate with
val ≥ φ_κ(G) proves (BG_κ) for (μ, b, δ).

**0.3 The test set.** If α > −∞, then B′_* := (α, α + δ(b − α)] ∈ 𝓑_b: for y ∈ (α, b), |B′_* ∩ [y, b]| =
(α + δ(b − α) − y)_+, and when this is positive, α + δ(b − α) − y − δ(b − y) = (1 − δ)(α − y) < 0. For the models (α = 0):
B′_* = (0, δb].

**0.4 Power means.**
- (P3) For x, y > 0, κ ↦ M_κ(x, y; δ) is nondecreasing on ℝ, strictly increasing if x ≠ y [Hardy–Littlewood–Pólya,
  *Inequalities*, Thm. 16], and min(x, y) ≤ M_κ ≤ max(x, y). Hence for 0 < u < 1: φ_κ(u) > u^δ if κ > 0, φ_κ(u) < u^δ if κ < 0,
  and φ_κ(u) ≤ φ_1(u) = δu + 1 − δ if κ ≤ 1.
- (P4) For x, y > 0: ∂_y M_κ(x, y; δ) = (1 − δ)(M_κ(x, y; δ)/y)^{1−κ}. (κ ≠ 0: ∂_y M = (1/κ)(δx^κ + (1 − δ)y^κ)^{1/κ−1}
  (1 − δ)κy^{κ−1} = (1 − δ)M^{1−κ}y^{κ−1}; κ = 0: ∂_y x^δy^{1−δ} = (1 − δ)x^δy^{−δ} = (1 − δ)M_0/y.)
- (P4a) If κ ≤ 1 and 0 < x ≤ y, then M_κ ≤ y, hence 0 < ∂_y M_κ(x, y; δ) ≤ 1 − δ.
- (P4b) If κ ≤ 1, φ_κ is concave on [0, 1]. Indeed φ_κ(u) = M_κ(1, u; 1 − δ), so φ_κ′(u) = δ(φ_κ(u)/u)^{1−κ} on (0, 1], and
  φ_κ(u)/u = (δ + (1 − δ)u^{−κ})^{1/κ} = M_κ(1, 1/u; δ) (κ = 0: u^{δ−1}) is nonincreasing in u because M_κ is nondecreasing
  in each argument. With 1 − κ ≥ 0, φ_κ′ is nonincreasing on (0, 1]; so φ_κ is concave on (0, 1], and on [0, 1] by continuity.

**0.5 The two inputs.**
- (F1) is allowed without proof; check of the reduction: put A = K ∖ B′. If x ∈ [b, β) and Δ = [a_1, a_2] ⊂ K contains x,
  then B′ ∩ Δ ⊂ [a_1, b] (empty if a_1 ≥ b), so |B′ ∩ Δ| ≤ δ(b − a_1) ≤ δ|Δ| since a_2 ≥ x ≥ b. Thus [b, β) ⊂ A_δ, and (LC)
  gives 1 − ρ(B′) = ρ(A) ≥ ρ(A_δ)^δ ≥ ρ([b, β))^δ. For ρ log-concave on a subinterval K_ρ ⊂ K apply (LC) in K_ρ to A ∩ K_ρ
  (the core relative to K_ρ is larger). For a Dirac mass, δ_x(B′) ≤ 1 − δ_x([b, β)) because B′ ⊂ J. The only instance of (F1)
  on which the negative claim D1 rests is re-proved, with its equality cases, in Lemma L2.
- (F2), check: if f ≥ 0 is nondecreasing on J and integrable, then for t > 0 the set {f > t} is an interval with right end b
  and left end y_t ≥ α (y_t > −∞ by integrability), so |B′ ∩ {f > t}| ≤ |B′ ∩ [y_t, b]| ≤ δ(b − y_t) = δ|{f > t}|
  (for y_t = α use y ↓ α). Integrate in t (layer cake, Tonelli): λ(B′) ≤ δλ(J).

**0.6 Three lemmas on log-concave laws.**

**Lemma L1 (tails).** Let ρ have log-concave density f = e^{−U} on (u_1, u_2) and T(x) = ρ((x, ∞)). Then log T is concave on
(−∞, u_2).

*Proof.* On (u_1, u_2), T is C¹ with T′ = −f and T(x)/f(x) = ∫_0^{u_2−x} e^{−[U(x+t)−U(x)]} dt. For fixed t > 0,
x ↦ U(x + t) − U(x) is nondecreasing (U convex) and u_2 − x decreases, so T/f is nonincreasing; hence (log T)′ = −f/T is
nonincreasing and ≤ 0 on (u_1, u_2). On (−∞, u_1] (if u_1 > −∞) log T ≡ 0. Since log T is continuous at u_1, has derivative 0
on the left and a nonincreasing derivative ≤ 0 on the right, it is concave on (−∞, u_2). ∎

**Lemma L2 (equality cases on a bounded interval).** Let 0 < c < ∞, K = (0, c), b ∈ (0, c), δ ∈ (0, 1), ρ ∈ LC(K). Then

  ρ((δb, c)) ≥ ρ([b, c))^δ,

with equality if and only if ρ((0, δb]) = 1 or ρ([b, c)) = 1. In particular, equality implies ρ((δb, b)) = 0.

*Proof.* Dirac mass δ_x: if x ≤ δb both sides are 0; if δb < x < b the left side is 1 and the right side 0; if x ≥ b both
are 1. Now let ρ have log-concave density f on I = (u_1, u_2) ⊂ (0, c), and T(x) = ρ((x, ∞)). Then ρ has no atoms, T(0) = 1,
and the claim reads T(δb) ≥ T(b)^δ.
- If T(b) = 0, the inequality is trivial, and equality holds iff T(δb) = 0, i.e. ρ((0, δb]) = 1.
- If T(b) > 0, then b < u_2 and h := log T is concave and finite on (−∞, b] (Lemma L1). As δb = δ·b + (1 − δ)·0,
  h(δb) ≥ δh(b) + (1 − δ)h(0) = δh(b): the inequality. Suppose equality. A concave function on [0, b] that meets its chord at
  an interior point equals the chord on [0, b] (if h exceeded the chord at some x_1 ∈ (0, δb), concavity on [x_1, b] would
  put h(δb) strictly above the chord; similarly for x_1 ∈ (δb, b)). So h(x) = −sx on [0, b], s = −h(b)/b ≥ 0.
  - s = 0: T(b) = 1, i.e. ρ([b, c)) = 1.
  - s > 0: T(x) = e^{−sx} is strictly decreasing on [0, b], so f > 0 a.e. on (0, b), u_1 = 0, and f = −T′ = se^{−sx} on
    (0, b), i.e. U(x) = sx − log s there. U is convex on (0, u_2) with left derivative s at b, so U(x) ≥ U(b) + s(x − b) =
    sx − log s, i.e. f(x) ≤ se^{−sx}, for x ∈ (b, u_2). Hence T(b) = ∫_b^{u_2} f ≤ e^{−sb} − e^{−su_2} < e^{−sb}, because
    u_2 ≤ c < ∞. This contradicts T(b) = e^{−sb}; so s > 0 is impossible. ∎

(For c = ∞ the case s > 0 is realized by the exponential law; this is the mechanism behind D2(a) for κ < 0 versus D1 for κ > 0.)

**Lemma L3 (weak closedness, Dirac masses included).** If ρ_n ∈ LC(ℝ) and ρ_n → ρ weakly, ρ a probability on ℝ, then
ρ ∈ LC(ℝ). Consequently LC([0, c]) = LC(ℝ) ∩ P([0, c]) is closed in P([0, c]).

*Proof.* (i) If ρ_n = δ_{a_n} for infinitely many n, then along them (a_n) is bounded (tightness) and for a limit point a,
ρ = δ_a. So we may assume that every ρ_n has a log-concave density f_n = e^{−U_n} on an open interval I_n. Each
M_n := sup f_n is finite (U_n is bounded below: on a bounded interval a convex function is bounded below, and if U_n were
unbounded below near an infinite end it would tend to −∞ linearly there, making e^{−U_n} non-integrable).

(ii) Concentration. Let f = e^{−U} be a log-concave probability density on I, M = sup f, x* ∈ I with f(x*) ≥ M/2, k ≥ 2,
r = 2k/M. Then ρ({|x − x*| > r}) ≤ 2/(e^{k−1} − 1). Right side: if x* + r ∉ I the right tail is 0; otherwise put
θ = U(x* + r) − U(x*). If θ ≤ 0, then
U ≤ U(x*) on [x*, x* + r] (convexity), so ρ([x*, x* + r]) ≥ rM/2 = k > 1, impossible; so θ > 0. Convexity gives
U(x* + u) ≤ U(x*) + θu/r on [0, r] and ≥ on [r, ∞) ∩ (I − x*). Hence 1 ≥ ρ([x*, x* + r]) ≥ f(x*)r(1 − e^{−θ})/θ ≥
k(1 − e^{−θ})/θ ≥ k/(1 + θ) (using e^θ ≥ 1 + θ), so θ ≥ k − 1; and ρ((x* + r, ∞)) ≤ f(x*)re^{−θ}/θ ≤ 1/(e^θ − 1) ≤
1/(e^{k−1} − 1). The left side is symmetric.

(iii) If limsup M_n = ∞, then ρ is a Dirac mass. Along a subsequence M_n → ∞; take x_n* with f_n(x_n*) ≥ M_n/2. Choose k_0
with 2/(e^{k_0−1} − 1) ≤ 1/4 and R with ρ_n(ℝ ∖ [−R, R]) < 1/4 for all n (tightness). When 2k_0/M_n ≤ 1,
ρ_n([x_n* − 1, x_n* + 1]) ≥ 3/4, so |x_n*| ≤ R + 1; pass to x_n* → x*. For k ≥ 2, η > 0 and n large,
[x_n* − 2k/M_n, x_n* + 2k/M_n] ⊂ [x* − η, x* + η], so ρ([x* − η, x* + η]) ≥ limsup ρ_n([x* − η, x* + η]) ≥
1 − 2/(e^{k−1} − 1). Let η ↓ 0, then k → ∞: ρ = δ_{x*}.

(iv) Now let ρ not be a Dirac mass. By (iii), M := sup_{n≥n_0} M_n < ∞. For open intervals O, ρ(O) ≤ liminf ρ_n(O) ≤ M|O|;
hence ρ(O) ≤ M|O| for open sets and, by outer regularity, ρ ≤ M·Leb. So ρ has a density bounded by M.

(v) Let I = (u_1, u_2) be the interior of the convex hull of supp ρ; I ≠ ∅ and ρ(ℝ ∖ I) = 0 (ρ has a density). Fix
[y_1, y_2] ⊂ I and finite a′ < a < y_1, y_2 < b′ < b″ with a, b′ ∈ I, ρ((a′, a)) > 0, ρ((b′, b″)) > 0 (possible since
u_1 = inf supp ρ, u_2 = sup supp ρ). Let q = ½ min(ρ((a′, a)), ρ((b′, b″))). By the portmanteau theorem, for n ≥ n_1,
ρ_n((a′, a)) ≥ q and ρ_n((b′, b″)) ≥ q, so there are α_n ∈ (a′, a) ∩ I_n, β_n ∈ (b′, b″) ∩ I_n with
f_n(α_n), f_n(β_n) ≥ q_* := q/max(a − a′, b″ − b′). Log-concave functions are quasi-concave, so f_n ≥ q_* on
[α_n, β_n] ⊃ [a, b′]. Thus |U_n| ≤ C := max(|log M|, |log q_*|) on [a, b′], and a convex function bounded by C on [a, b′] is
Lipschitz on [y_1, y_2] with constant 2C/min(y_1 − a, b′ − y_2). Exhausting I by countably many [y_1, y_2], Arzelà–Ascoli
and a diagonal argument give a subsequence with U_n → U locally uniformly on I, U convex and finite on I. For φ ∈ C_c(I),
∫φ dρ = lim ∫φ f_n = ∫φ e^{−U}. Hence ρ = e^{−U}dx on I, and since ρ(ℝ ∖ I) = 0, ρ ∈ LC(ℝ).

For the consequence: weak convergence in P([0, c]) implies weak convergence in P(ℝ), the limit stays supported in [0, c],
and an element of LC(ℝ) supported in [0, c] is a Dirac mass at a point of [0, c] or has a log-concave density on an open
subinterval of (0, c). ∎

---

## 1. D1 — VALID

Setting: 0 < κ < 1, c = 1/κ, ν = ν_κ on K = (0, c) with density p(x) = (1 − κx)^{1/κ−1}, which is continuous and strictly
decreasing (exponent 1/κ − 1 > 0) with 0 < p ≤ 1; S(x) = (1 − κx)^{1/κ}; b ∈ (0, c), δ ∈ (0, 1). Target:
φ_κ(S(b)) = (δ(1 − κb) + 1 − δ)^{1/κ} = (1 − κδb)^{1/κ} = S(δb) = ν((δb, c)) = ν([δb, c)) (the note in D1 is correct).

**Step 1 (every certificate has val ≤ target; deficit identity).** Let (w, λ_inc, λ_0) be a (Mix⁺) certificate. Using
S(δb) = ν((δb, c)) = ∫ρ((δb, c)) w(dρ) + λ_inc((δb, b)) + λ_0((δb, c)) and λ_0((δb, c)) − λ_0([b, c)) = λ_0((δb, b)):

  S(δb) − val = D_w + D_inc + D_0,
  D_w = ∫[ρ((δb, c)) − ρ([b, c))^δ] w(dρ),  D_inc = λ_inc((δb, b)) − (1 − δ)λ_inc(J),  D_0 = λ_0((δb, b)).

D_w ≥ 0 pointwise in ρ by Lemma L2; D_inc ≥ 0 is (F2) for B′_* = (0, δb] ∈ 𝓑_b (0.3); D_0 ≥ 0 trivially. So val ≤ S(δb) =
φ_κ(S(b)).

**Step 2 (no certificate reaches the target).** If val = S(δb), then D_w = D_inc = D_0 = 0. Since the integrand of D_w is
≥ 0, ρ((δb, c)) = ρ([b, c))^δ for w-a.e. ρ, hence ρ((δb, b)) = 0 for w-a.e. ρ (Lemma L2), and (∫ρ w(dρ))((δb, b)) = 0
(Tonelli). D_0 = 0 says λ_0((δb, b)) = 0. Therefore ν = λ_inc on (δb, b), i.e. the nondecreasing density g of λ_inc equals p
a.e. on (δb, b). Pick x_1 in the left half and x_2 in the right half of (δb, b), both in the full-measure set {g = p}; then
g(x_1) = p(x_1) > p(x_2) = g(x_2), contradicting monotonicity. Hence val < φ_κ(S(b)) for every (Mix⁺) certificate.

**Step 3 (Φ⁺ is attained).** Certificates exist (λ_0 = ν gives val = S(b)). Let (w_n, λ_inc,n, λ_0,n) be certificates with
val_n → Φ⁺. Work on the compact metric spaces [0, c] and 𝒫 := P([0, c]) ⊃ LC(K); pass to subsequences as needed.
- (a) λ_inc,n ≤ ν (the other parts are ≥ 0), so its nondecreasing density g_n satisfies g_n(x) ≤ g_n(y) ≤ p(y) for a.e.
  y ∈ (x, b), whence 0 ≤ g_n ≤ p(b) on J (p continuous, decreasing). By Helly's selection theorem g_n → g pointwise on J,
  g nondecreasing, 0 ≤ g ≤ p(b); by dominated convergence (J bounded) λ_inc,n → λ_inc := g dx in total variation, and
  λ_inc,n(J) → λ_inc(J).
- (b) λ_0,n ≤ ν, so λ_0,n has density ≤ p ≤ 1. Subsequence: λ_0,n → λ_0 weakly on [0, c]; testing with nonnegative continuous
  functions gives λ_0 ≤ ν, so λ_0 has density ≤ 1 and no atoms. The boundary of [b, c] in [0, c] is {b}, λ_0-null, so
  λ_0,n([b, c)) = λ_0,n([b, c]) → λ_0([b, c]) = λ_0([b, c)).
- (c) Extend w_n by 0 to Borel measures on 𝒫. (LC(K) is Borel in 𝒫: LC([0, c]) is closed by Lemma L3, and
  LC(K) = LC([0, c]) ∩ {ρ({0}) = 0} ∩ {ρ({c}) = 0}, where ρ ↦ ρ({0}), ρ ↦ ρ({c}) are upper semicontinuous, so these sets are
  G_δ. On {ρ ∈ 𝒫 : ρ(K) = 1} the Borel σ-algebra of the weak topology of P(K) and the trace of that of 𝒫 coincide: both are
  generated by the maps ρ ↦ ρ(E), E ⊂ K Borel. So the extension is legitimate and the integrands are unchanged.) Masses
  w_n(𝒫) ≤ 1, 𝒫 compact metric: a subsequence w_n → w weakly, and w is concentrated on the closed set LC([0, c]).
  For φ ∈ C([0, c]), ρ ↦ ∫φ dρ is continuous on 𝒫, so the mixtures ∫ρ w_n(dρ) converge weakly on [0, c] to ∫ρ w(dρ).
- (d) Passing to the limit in ν = ∫ρ w_n(dρ) + λ_inc,n + λ_0,n (measures on [0, c]) gives ν = ∫ρ w(dρ) + λ_inc + λ_0. Hence
  ∫ρ w(dρ) ≤ ν, so ∫ρ({0, c}) w(dρ) = 0: w-a.e. ρ is a Dirac mass at a point of (0, c) or has a log-concave density on an open
  subinterval of (0, c). Thus w is concentrated on LC(K), and (w, λ_inc, λ_0) is a (Mix⁺) certificate.
- (e) Λ(ρ) := ρ([b, c])^δ is upper semicontinuous and bounded on 𝒫 (portmanteau for the closed set [b, c], then the continuous
  nondecreasing t ↦ t^δ). Writing Λ as a decreasing limit of continuous functions (Baire) gives limsup ∫Λ dw_n ≤ ∫Λ dw. Since
  ρ({c}) = 0 for w_n-a.e. and w-a.e. ρ, ∫Λ dw_n = ∫ρ([b, c))^δ w_n(dρ) and likewise for w. With (a) and (b),
  val(w, λ_inc, λ_0) ≥ limsup val_n = Φ⁺.

So Φ⁺(ν_κ, b, δ) is attained, and by Step 2, Φ⁺(ν_κ, b, δ) < φ_κ(S(b)). ∎

**Remarks on hypotheses (D1).**
- Dirac masses: the proof covers them (Lemma L2 treats them; Step 3 needs them in the class because weak limits of
  non-degenerate log-concave laws can be Dirac masses, Lemma L3). They do not change the answer: a Dirac component δ_x of w
  contributes 1_{[b,c)}(x) to val, exactly like the same mass placed in λ_0, and in the limit of Step 3 the Dirac part of w has
  an absolutely continuous mixture (it is ≤ ν), so it can be moved into λ_0 without changing val. Hence D1 holds verbatim
  whether or not Dirac masses are admitted.
- κ < 1 is necessary: at κ = 1 (uniform law on (0, 1)) the certificate λ_inc = 1_{(0,b)}dx, w = (1 − b)·δ_{Unif[b,1)} has
  val = (1 − b) + (1 − δ)b = 1 − δb = φ_1(S(b)). In the proof, κ < 1 enters only through the strict decrease of p (Step 2) and
  κ > 0 only through c < ∞ (Lemma L2).
- The gap φ_κ(S(b)) − Φ⁺ > 0 is not quantified by this argument (compactness).

## 2. D2 — VALID

**(a)** κ = −1/m (m > 0 real), ν = ν_κ on (0, ∞), S(ξ) = (1 + ξ/m)^{−m}. Let π = Gamma(shape m, rate m),
π(ds) = m^m s^{m−1}e^{−ms}/Γ(m) ds; then ∫e^{−sξ}π(ds) = m^m/(m + ξ)^m = S(ξ) for ξ ≥ 0. Let E_s be the exponential law of rate
s on (0, ∞) (density se^{−sx}, log-concave, E_s ∈ LC(K)); s ↦ E_s is weakly continuous, so w := (s ↦ E_s)_#π is a Borel
probability on LC(K). The tail of ∫E_s π(ds) is ∫e^{−sξ}π(ds) = S(ξ), so ν = ∫E_s π(ds) and (w, 0, 0) is a (Mix) certificate
with val = ∫(e^{−sb})^δ π(ds) = S(δb). Since S(b)^κ = 1 + b/m, φ_κ(S(b)) = (δ(1 + b/m) + 1 − δ)^{−m} = (1 + δb/m)^{−m} = S(δb).
So Φ⁺ ≥ φ_κ(S(b)). Conversely, every certificate has val ≤ 1 − ν(B′_*) with B′_* = (0, δb] ∈ 𝓑_b (0.2, 0.3), and
1 − ν((0, δb]) = S(δb). Hence Φ⁺(ν_κ, b, δ) = φ_κ(S(b)), attained by the (Mix) certificate w. ∎

**(b)** Let μ = ∫ρ w(dρ) + λ_0 be a (Mix) certificate, and w̃ := w + (x ↦ δ_x)_#λ_0 (x ↦ δ_x is continuous; Dirac masses are
in LC(K)). Then w̃ has mass w(LC) + λ_0(K) = μ(K) = 1, ∫ρ w̃(dρ) = μ, and ∫ρ([b, β))^δ w̃(dρ) = ∫ρ([b, β))^δ w(dρ) +
λ_0([b, β)) = val. Jensen's inequality for the concave t ↦ t^δ and the probability w̃ gives

  val ≤ (∫ρ([b, β)) w̃(dρ))^δ = μ([b, β))^δ = G(b)^δ.

If κ > 0 and 0 < G(b) < 1, then G(b)^δ < φ_κ(G(b)) by (P3): no (Mix) certificate reaches the target. ∎
(For κ = 0 the target equals G^δ, reachable only with equality in Jensen; for κ < 0 the bound G^δ lies above the target and
gives no obstruction, consistent with (a). In the setting 0 < G(b) < 1 always holds. The bound does not depend on Dirac
masses being admitted: without them, with W = w(LC), g = ∫ρ([b, β)) w(dρ) and h = λ_0([b, β)), Jensen gives
∫ρ([b, β))^δ w(dρ) ≤ W^{1−δ}g^δ, and W ≤ 1 − h, so val ≤ (1 − h)^{1−δ}g^δ + h^{1−δ}h^δ ≤ (g + h)^δ = G(b)^δ by Hölder.)

## 3. D3 — VALID

Let r = ν(K), so λ_inc(J) = 1 − r, and G = G(b). For B′ ∈ 𝓑_b, (F2) and the hypothesis give

  μ(B′) = λ_inc(B′) + ν(B′) ≤ δ(1 − r) + r − M_κ(G, r; δ).

It suffices that this is ≤ 1 − φ_κ(G) = 1 − M_κ(G, 1; δ), i.e. F(1) − F(r) ≤ (1 − δ)(1 − r) for F(y) := M_κ(G, y; δ). Here
0 < G = ν([b, β)) ≤ ν(K) = r ≤ 1, and by (P4a) 0 < F′(y) ≤ 1 − δ on [G, 1] when κ ≤ 1; the mean value theorem concludes. ∎
(The hypothesis is (BG_κ) for ν/r by homogeneity: rφ_κ(G/r) = M_κ(G, r; δ). κ ≤ 1 is used only in F′ ≤ 1 − δ; for κ > 1 one
has F′ ≥ 1 − δ and the argument reverses.)

## 4. D4 — VALID; (i) yes; (ii) no

**Main claim.** q is continuous and > 0, so G is C¹ and strictly decreasing with G(α+) = 1, G(β−) = 0; Ψ = G^{−1/m} is C¹
with Ψ′ = (1/m)G^{−1/m−1}q > 0, Ψ(α+) = 1, Ψ(β−) = ∞. For s > 0, T_s := exp(−s(Ψ − 1)) decreases from 1 to 0 on K, so ρ_s
(tail T_s) is a probability on K with density f_s = sΨ′exp(−s(Ψ − 1)) > 0, and log f_s = log s + log Ψ′ − s(Ψ − 1) is concave
(log Ψ′ concave, Ψ convex): ρ_s ∈ LC(K). For x ∈ K,

  ∫_0^∞ T_s(x) s^{m−1}e^{−s}/Γ(m) ds = ∫_0^∞ s^{m−1}e^{−sΨ(x)} ds/Γ(m) = Ψ(x)^{−m} = G(x),

so the probability ∫ρ_s Γ(m,1)(ds) has the tail function of ν and equals ν. For B′ ∈ 𝓑_b, by (F1),

  ν(B′) = ∫ρ_s(B′) Γ(m,1)(ds) ≤ 1 − ∫e^{−sδ(Ψ(b)−1)} Γ(m,1)(ds) = 1 − (1 + δ(Ψ(b) − 1))^{−m},

and φ_κ(G(b)) = (δG(b)^κ + 1 − δ)^{1/κ} = (δΨ(b) + 1 − δ)^{−m} because G^κ = G^{−1/m} = Ψ. So ν(B′) ≤ 1 − φ_κ(G(b)). ∎
(This is a (Mix) certificate with val = φ_κ(G(b)) exactly; for ν = ν_κ, Ψ = 1 + ξ/m and D4 reduces to D2(a).)

**(i) Yes.** If ν is κ-concave, κ = −1/m, i.e. ν(tX + (1 − t)Y) ≥ M_κ(ν(X), ν(Y); t), apply this to X = (x, β), Y = (y, β):
tX + (1 − t)Y = (tx + (1 − t)y, β), so G(tx + (1 − t)y) ≥ (tG(x)^κ + (1 − t)G(y)^κ)^{1/κ}; raising to the negative power κ
reverses the inequality: Ψ(tx + (1 − t)y) ≤ tΨ(x) + (1 − t)Ψ(y). (Equivalently, via Borell's lemma [BN Lemma 3.1], this holds
for every density V^{−(m+1)} with V convex.) So only "Ψ′ log-concave" is an extra hypothesis.

**(ii) No.** Let α = −∞ and q(x) ~ C|x|^{−(m+1)} as x → −∞. Since G(x) → 1,
log Ψ′(x) = log q(x) − log m − (1 + 1/m) log G(x) = log C − log m − (m + 1) log|x| + o(1). So h := log Ψ′ tends to −∞ at −∞,
but h(x) ≥ −(m + 2) log|x| for x ≤ −x_0. A concave h on a half-line (−∞, x_0′) with h → −∞ at −∞ decays at least linearly:
pick x_1 < x_2 with h(x_1) < h(x_2) and σ := (h(x_2) − h(x_1))/(x_2 − x_1) > 0; concavity gives h(x) ≤ h(x_1) − σ(x_1 − x) for
x < x_1. This contradicts the logarithmic lower bound. So Ψ′ is not log-concave on any left half-line: the hypothesis of D4
fails for every density with a power-type left tail (no derivative asymptotics are needed for this). With the derivative
asymptotics (q′ ~ C(m + 1)|x|^{−(m+2)}, q″ ~ C(m + 1)(m + 2)|x|^{−(m+3)}) one sees more: (log q)″ = q″/q − (q′/q)² ~ (m + 1)/x²,
while (1 + 1/m)(−log G)″ = (1 + 1/m)(q′/G + q²/G²) = O(|x|^{−(m+2)} + |x|^{−2(m+1)}) = o(x^{−2}); so (log Ψ′)″ ~ (m + 1)/x² > 0,
i.e. log Ψ′ is strictly convex near −∞. More generally, Ψ′ log-concave on (−∞, x_0) together with q → 0 forces
q(x) = O(e^{−σ|x|}) for some σ > 0: D4 covers only laws with α > −∞ or an exponentially light left tail. In particular
μ_{ε,a} of D5(b) (left tail ~ (ε|x|)^{−(m+1)}/N) is not covered by D4.

## 5. D5 — VALID WITH FIXES ((a) VALID; (b) needs the normalization)

**(a)** Let k := m + 1, p = V^{−k} a probability density on K, V > 0 convex, x_m a minimum point of V, b > x_m,
0 ≤ c ≤ p(b).
- Monotonicity. For x_m ≤ x < y, x is a convex combination of x_m and y, so V(x) ≤ max(V(x_m), V(y)) = V(y): V is
  nondecreasing on [x_m, β), and similarly nonincreasing on (α, x_m]. Hence p is nondecreasing on (α, x_m], nonincreasing on
  [x_m, β), p ≥ p(b) on [x_m, b] and p ≤ p(b) on [b, β).
- Decomposition. p = min(p, c) + (p − c)_+ and min(p, c)1_J + min(p, c)1_{[b,β)} = min(p, c), so μ = λ_inc + λ_0 + ν_c, all
  parts ≥ 0.
- λ_inc has a nondecreasing density on J: min(p, c) is nondecreasing on (α, x_m], and on [x_m, b) we have p ≥ p(b) ≥ c, so
  min(p, c) = c there, which dominates min(p, c) on (α, x_m].
- V_c is convex. K_c = {p > c} = {V < c^{−1/k}} is an interval (sublevel set of a convex function; K_0 = K). On K_c,
  V_c = h(V) with h(v) = (v^{−k} − c)^{−1/k} = v(1 − cv^k)^{−1/k}, v ∈ (0, c^{−1/k}), and
  h′(v) = (v^{−k} − c)^{−(k+1)/k}v^{−(k+1)} = (1 − cv^k)^{−(k+1)/k}, positive and nondecreasing in v. So h is convex and
  increasing and h∘V is convex on K_c.
- Mixture. For v > 0, ∫_0^∞ s^m e^{−sv} ds = Γ(m + 1)v^{−(m+1)}; with v = V_c(x), x ∈ K_c:
  (p − c)_+(x) = V_c(x)^{−k} = Γ(m + 1)^{−1}∫_0^∞ s^m e^{−sV_c(x)} ds. Z_c(s) < ∞ for s > 0: if K_c is bounded this is clear.
  If K extends to +∞ (or −∞), then V → ∞ at that end (if V stayed bounded on a half-line, p would be bounded below there,
  contradicting integrability); hence p → 0 there, K_c is bounded for c > 0, and for c = 0 the convex V grows at least
  linearly at that end, so e^{−sV} is integrable. By Tonelli, ν_c = ∫_0^∞ ρ_{c,s} W_c(ds) with
  ρ_{c,s} = e^{−sV_c}1_{K_c}/Z_c(s) ∈ LC(K) and W_c(ds) = Γ(m + 1)^{−1}s^m Z_c(s) ds, of total mass ν_c(K) ≤ 1; s ↦ ρ_{c,s} is
  weakly continuous. So (w = (s ↦ ρ_{c,s})_#W_c, λ_inc, λ_0) is a (Mix⁺) certificate. (If K_c = ∅, i.e. c = max p, ν_c = 0.)
- Value at c = p(b). K_c ⊂ (α, b) because p ≤ p(b) on [b, β); so ρ_{c,s}([b, β)) = 0 for all s and, with G(b) = 1 − μ(J),

  val = (1 − δ)∫_J min(p, p(b)) + ∫_{[b,β)} min(p, p(b)) = (1 − δ)[μ(J) − ∫_J (p − p(b))_+] + G(b)
      = 1 − δμ(J) − (1 − δ)∫_J (p − p(b))_+.  ∎

**(b)** *Fix (normalization).* For V = max(1 − εx, 1 + ax), ∫_ℝ V^{−(m+1)} = 1/(mε) + 1/(ma) =: N = (ε + a)/(mεa), which is
1 only if 1/ε + 1/a = m. One must take μ = μ_{ε,a} := V^{−(m+1)}/N (as D6(c) does with "∝") and divide W_0 by N. (Taken
literally without normalization, the formulas of (a) return N·θ^δ(1 + δab)^{−m}.) With this fix:

*Computation.* V = 1 − εx on (−∞, 0], V = 1 + ax on [0, ∞), x_m = 0. For c = 0: λ_inc = λ_0 = 0, ν_0 = μ, ρ_s ∝ e^{−sV} on ℝ,
Z(s) = e^{−s}/(sε) + e^{−s}/(sa) = e^{−s}(ε + a)/(sεa), and W(ds) = s^m Z(s) ds/(Γ(m + 1)N) = s^{m−1}e^{−s}/Γ(m) ds = Gamma(m, 1).
For b ≥ 0, ρ_s([b, ∞)) = (e^{−s}e^{−sab}/(sa))/Z(s) = θe^{−sab} with θ = ε/(ε + a). Hence

  val = θ^δ∫e^{−sδab} Gamma(m,1)(ds) = θ^δ(1 + δab)^{−m},   G(b) = θ∫e^{−sab} Gamma(m,1)(ds) = θ(1 + ab)^{−m}.

(b = 0 is allowed although (a) asks b > x_m: for c = 0 the certificate has no monotone part.)

*Inequality.* With t := θ^{−1/m} > 1 and y := ab ≥ 0: φ_κ(G(b)) = (δG(b)^{−1/m} + 1 − δ)^{−m} = (δt(1 + y) + 1 − δ)^{−m} and
θ^δ(1 + δab)^{−m} = (t^δ(1 + δy))^{−m}. Since z ↦ z^{−m} is decreasing, the claim is t^δ(1 + δy) < δt(1 + y) + 1 − δ, which
follows from t^δ < δt + 1 − δ (strict weighted AM–GM, t ≠ 1) and δyt^δ ≤ δyt (t > 1). ∎

## 6. D6 — VALID WITH FIXES ((a), (b) VALID; (c) needs the case b < 0)

**(a)** κ ≤ 1. Let G̃ = μ̃([b, β̃)), G = μ([b, β)) = μ̃([b, β))/Z; since μ̃((α, β)) = Z, μ̃([β, β̃)) = 1 − Z and
G̃ = ZG + (1 − Z). J = (α, b) and 𝓑_b are the same for μ and μ̃ (b < β). Let ψ = 1 − φ_κ, convex on [0, 1] by (P4b), ψ(1) = 0.
For B′ ∈ 𝓑_b:

  μ(B′) = μ̃(B′)/Z ≤ ψ(ZG + (1 − Z)·1)/Z ≤ (Zψ(G) + (1 − Z)ψ(1))/Z = ψ(G) = 1 − φ_κ(G).  ∎

(κ ≤ 1 enters only through the concavity of φ_κ. In the standing setting G > 0; G = 0 is covered by the continuous extension
of 0.1.)

**(b)** κ = −1/m. Let μ be κ-concave with support interval (α, β), β < ∞. By Borell's lemma [BN Lemma 3.1, n = 1,
κ/(1 − κ) = −1/(m + 1)], μ has a density p > 0 on (α, β) with V := p^{−1/(m+1)} convex. Fix β_k ∈ (α, β) and let
L_k := max(V′_+(β_k), 1) (finite, β_k interior). Define Ṽ_k = V on (α, β_k] and Ṽ_k(x) = V(β_k) + L_k(x − β_k) for x > β_k.
Ṽ_k is continuous, convex on each piece, with right slope L_k ≥ V′_+(β_k) ≥ V′_−(β_k) at β_k, hence convex on (α, ∞); it is
positive; ∫_α^{β_k} Ṽ_k^{−(m+1)} ≤ 1 and ∫_{β_k}^∞ Ṽ_k^{−(m+1)} = V(β_k)^{−m}/(mL_k) < ∞. So μ̃_k := Ṽ_k^{−(m+1)}dx/N_k is a
probability on (α, ∞) whose density has convex (−1/(m+1))-th power, hence κ-concave by Borell's lemma; its normalized
restriction to (α, β_k) has density ∝ V^{−(m+1)} = p, i.e. it is the normalized restriction μ_k of μ. (Restriction is
needed: V may blow up at β, e.g. p ∝ (β − x)^{m+1}, V ∝ (β − x)^{−1}, which has no finite convex extension past β.)

*Consequence.* Assume (BG_κ) for all κ-concave probabilities on all half-lines (α, ∞) (all b, δ). Given μ as above,
b ∈ (α, β), δ, B′ ∈ 𝓑_b, take β_k ↑ β with β_k > b. μ̃_k satisfies (BG_κ) at (b, δ); by (a) (κ ≤ 1, β̃ = ∞) so does μ_k:
μ(B′)/μ((α, β_k)) ≤ 1 − φ_κ(μ([b, β_k))/μ((α, β_k))). As k → ∞, μ((α, β_k)) → 1 and μ([b, β_k)) → G(b); φ_κ is continuous,
so μ(B′) ≤ 1 − φ_κ(G(b)). Intervals with β = ∞ are half-lines already. ∎ (A κ-concave law whose support K′ is a proper
subinterval of K reduces to K′: for b ∈ K′, B′ ∩ K′ is admissible relative to K′; for b ∉ K′ the inequality is trivial.)

**(c)** Let μ_{ε,a} = V^{−(m+1)}/N (normalized, V = max(1 − εx, 1 + ax)), R ∈ ℝ, b < R, δ ∈ (0, 1).
- b ≥ 0: D5(b) gives a certificate with val > φ_κ(G(b)), so μ_{ε,a} satisfies (BG_κ) at (b, δ) by 0.2; (a) with α = −∞,
  β = R, β̃ = ∞ transfers it to the normalized restriction to (−∞, R).
- b < 0 (not covered by D5(b), which assumes b ≥ 0): on J = (−∞, b) the density (1 − εx)^{−(m+1)}/N is increasing. The
  certificate w = 0, λ_inc = μ|_J, λ_0 = μ|_{[b,∞)} has val = (1 − δ)μ(J) + G(b) = 1 − δ(1 − G(b)) = φ_1(G(b)) ≥ φ_κ(G(b))
  by (P3). So (BG_κ) holds at (b, δ) and (a) transfers it (or apply the same certificate directly to the restriction, whose
  density on J is the same up to the factor 1/Z).

So the conclusion of D6(c) is true for every R, every b < R and every δ, but "(a) with D5(b)" alone proves it only for
0 ≤ b < R (and gives nothing when R ≤ 0). Verdict: VALID WITH FIX. (The same monotone certificate shows, for any μ and any
κ ≤ 1, that (BG_κ) holds at every b such that p is nondecreasing on (α, b).)

---

## 7. Numerical evidence (evidence only, not proof)

Code in `code_blindB/` (28 KB, single-threaded: `OMP_NUM_THREADS=1 taskset -c 0`): `checks.py` (output `checks_output.txt`)
and `d1_lp.py` (output `d1_lp_output.txt`).

**Checks of the analytic steps** (`checks.py`):
- (P4b), D6(a): concavity of φ_κ on (0, 1]. The largest second difference is 3.3·10^{−16} over κ ∈ {−5, −1, −0.3, 0, 0.3, 0.7, 1}
  and δ ∈ {0.05, 0.3, 0.5, 0.8, 0.95}.
- D3: the largest value of F(1) − F(r) − (1 − δ)(1 − r) on the same grid (G ≤ r ≤ 1) is 1.7·10^{−16}. For κ = 2 it reaches
  +0.088, so κ ≤ 1 is really used.
- Lemma L2: for truncated exponential laws on (0, 2), b = 1, δ = 1/2, the deficit ρ((δb, c)) − ρ([b, c))^δ is positive for
  every rate s. Its ratio to ρ((δb, b)) tends to 0 (about 10^{−9} at s = 20). So no fixed linear test function yields a
  uniform gap in D1, which is why Step 3 of D1 uses compactness.
- D5(b): quadrature agrees with the closed forms for val, G(b) and the mixing mass (error 2.8·10^{−11}). Over 40 random
  (m, ε, a, b ≥ 0, δ), the smallest value of val − φ_κ(G(b)) is 4.8·10^{−5} > 0.
- D4: for Ψ = 1 + x + x²/2 on (0, ∞) (convex, Ψ′ log-concave), the mixture identity holds to 1.2·10^{−12}, and the margins of
  (BG_κ) at B′ = (0, δb] are positive.
- D4(ii): for μ_{1,1}, m = 1, the numerical (log Ψ′)″ at x = −10, −100, −1000 is 1.81·10^{−2}, 1.98·10^{−4}, 2.00·10^{−6},
  against (m + 1)/x² = 2·10^{−2}, 2·10^{−4}, 2·10^{−6}. So log Ψ′ is convex far left.
- D5(a): for V = λ√(1 + x²), m = 2, V_c is convex, the mixture identity holds, and the value formula for c = p(b) agrees with a
  direct computation (6 digits). Side observation, not part of any claim: this certificate exceeds the target at b = 0.5
  (0.7203 > 0.6194) but not at b = 2 (0.2150 < 0.2486).

**D1, approximate Φ⁺** (`d1_lp.py`). The LP maximizes the certificate value over a finite dictionary of log-concave laws
(truncated exponentials on grid subintervals, two-piece log-linear laws) plus all grid-monotone λ_inc, with the decomposition
imposed cellwise. The restricted dictionary and the cellwise relaxation pull in opposite directions, so the LP value is an
approximation of Φ⁺, not a bound. Sanity check: at κ = 1, b = 0.5, δ = 0.5 the LP returns the target 0.75 exactly. Results
(finest grid, N = 400 cells):

| κ | b | δ | G = S(b) | G^δ (bound for (Mix), D2(b)) | LP value | target φ_κ(S(b)) | gap |
|---|---|---|---|---|---|---|---|
| 0.5 | 1.0 | 0.5 | 0.2500 | 0.5000 | 0.5325 | 0.5625 | 0.030 |
| 0.5 | 1.5 | 0.3 | 0.0625 | 0.4353 | 0.4634 | 0.6006 | 0.137 |
| 0.9 | 0.5 | 0.5 | 0.5147 | 0.7174 | 0.7510 | 0.7534 | 0.0023 |
| 0.2 | 2.0 | 0.5 | 0.0778 | 0.2789 | 0.2831 | 0.3277 | 0.045 |

The gaps are stable under refinement (N = 100, 200, 400, see `d1_lp_output.txt`). This is consistent with D1. The LP values
exceed G^δ only through the monotone part, which is consistent with D2(b).

## 8. What was not done

- No comparison with the written proofs: `constructor_B.md` and the audit files are forbidden reading for this task. Points
  worth checking in such a comparison: (1) whether the written proof of D1 shows that the limit certificate is admissible,
  i.e. that weak limits of log-concave laws are log-concave or Dirac (Lemma L3) and that no mass sits at the endpoints 0 and
  1/κ; (2) the normalization in D5(b); (3) the case b < 0 in D6(c).
- The strict gap in D1 is not quantified (compactness); the LP above only suggests its size.
