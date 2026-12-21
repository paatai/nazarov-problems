# Constructor B (coordinator, continuation run, 2026-12-20 ~19:30 PT) — factory-moments / N186

Status: CLAIMS UNDER AUDIT (hostile audit + blind reconstruction not yet done). Nothing here is verified.

Goal: the items listed as open in the N186 sheet ("the pointwise version (P), even for the cusp with 0 < α < 1"; the local
characterization conjecture). Main tool: an elementary "tilt inequality" for Bernoulli factories (Theorem 3), proved by writing
the stopping probabilities in the exponential-family (logistic) coordinate and applying Jensen's inequality. It replaces the
Lorentz-inequality argument of constructor A's Proposition C and needs no uniformity in p.

## 0. Model and notation

A *factory* for f: [0,1] → (0,1) is an algorithm that tosses the p-coin sequentially, may use auxiliary randomness whose law
does not depend on p (fair coins, uniform variables), stops at a stopping time N (N = number of p-coin tosses used) and outputs
Y ∈ {0,1}, with P_p(N < ∞) = 1 and P_p(Y = 1) = f(p) for all p ∈ (0,1). HNP's model (each round = one p-toss and one fair
toss, N = number of rounds) is a special case. Fix x0 ∈ (0,1) and put

- θ0 = log(x0/(1−x0)), ψ(θ) = log(1+e^θ) (so ψ' = logistic, 0 < ψ'' = p(1−p) ≤ 1/4);
- x_v = e^{θ0+v}/(1+e^{θ0+v}) = x0 e^v/(x0 e^v + 1 − x0) for v ∈ R (so x_0 = x0);
- F(v) = f(x_v), G(v) = F(v) − F(0);
- T(n) = P_{x0}(N > n), M_n = E_{x0}[N 1{N ≤ n}] ≤ E_{x0}[N ∧ n] = Σ_{m=0}^{n−1} T(m);
- R(v) = ψ(θ0+v) − ψ(θ0) − ψ'(θ0) v = ∫_0^v (v−s) ψ''(θ0+s) ds ∈ [0, v²/8].

## 1. Positive pieces

**Lemma 1.** For m ≥ 0 and b ∈ {0,1}, q_m^b(p) := P_p(N = m, Y = b) = Σ_{k=0}^m c^b_{m,k} p^k (1−p)^{m−k} with all c^b_{m,k} ≥ 0.

Proof. Condition on the first m p-tosses ε ∈ {0,1}^m: P_p(N = m, Y = b) = Σ_ε π_b(ε) p^{|ε|}(1−p)^{m−|ε|}, where π_b(ε) ∈ [0,1] is the
probability, over the auxiliary randomness only, that the algorithm fed with ε stops exactly after the m-th p-toss with output b.
π_b does not depend on p. ∎

**Lemma 2 (tilt inequality for positive pieces).** Let q(p) = Σ_{k=0}^m c_k p^k(1−p)^{m−k} with c_k ≥ 0, and let μ be a
probability measure on R with ∫|v| dμ < ∞, ∫ v dμ = 0 and ∫ v² dμ = σ² < ∞. Then

  ∫ q(x_v) dμ(v) ≥ e^{−mσ²/8} q(x0) ≥ (1 − mσ²/8) q(x0).

Proof. x_v^k (1−x_v)^{m−k} = exp(k(θ0+v) − mψ(θ0+v)) = x0^k(1−x0)^{m−k} · exp(v(k − m x0) − mR(v)), using ψ'(θ0) = x0.
By Jensen (exp is convex), with s = k − m x0: ∫ exp(vs − mR(v)) dμ(v) ≥ exp(s ∫v dμ − m ∫R dμ) ≥ exp(−mσ²/8).
Multiply by c_k x0^k(1−x0)^{m−k} ≥ 0 and sum over k. ∎

## 2. The tilt inequality for factories

**Theorem 3.** For every factory for f, every x0 ∈ (0,1), every n ≥ 0 and every μ as in Lemma 2,

  |∫ F(v) dμ(v) − F(0)| ≤ T(n) + (σ²/8) M_n.

Proof. Let Ψ_n = Σ_{m≤n} q_m^0, i.e. Ψ_n(p) = P_p(N ≤ n, Y = 0). By Lemma 2 applied to each q_m^0,
∫ Ψ_n(x_v) dμ ≥ Ψ_n(x0) − (σ²/8) Σ_{m≤n} m q_m^0(x0) ≥ Ψ_n(x0) − (σ²/8) M_n.
Now Ψ_n ≤ P_p(Y = 0) = 1 − f(p) for every p, and Ψ_n(x0) = 1 − f(x0) − P_{x0}(N > n, Y = 0) ≥ 1 − f(x0) − T(n). Hence
∫ (1 − F) dμ ≥ 1 − F(0) − T(n) − (σ²/8) M_n, i.e. ∫ F dμ − F(0) ≤ T(n) + (σ²/8)M_n. The same argument with
Φ_n(p) = P_p(N ≤ n, Y = 1) ≤ f(p) and Φ_n(x0) ≥ f(x0) − T(n) gives F(0) − ∫F dμ ≤ T(n) + (σ²/8)M_n. ∎

Special case μ = ½(δ_v + δ_{−v}): |f(x_v) + f(x_{−v}) − 2f(x0)| ≤ 2T(n) + (v²/4) M_n.

## 3. Local linear approximation at x0

For σ > 0 let e(f; x0; σ) := inf_{a∈R} sup_{v∈R} |G(v) − a v| / (1 + v²/σ²).

**Corollary 4.** For every factory, x0 ∈ (0,1), σ > 0, n ≥ 0: e(f; x0; σ) ≤ 6 B, where B := T(n) + (σ²/8) M_n.

Proof. For v, w > 0 with vw ≤ σ², the two-point measure μ = (w δ_v + v δ_{−w})/(v+w) has mean 0 and variance vw ≤ σ², so
Theorem 3 gives |w G(v) + v G(−w)| ≤ (v+w) B. With S(u) := G(u)/u (u ≠ 0) this reads |S(v) − S(−w)| ≤ B(1/v + 1/w)  (†).
Put a := S(σ); (†) with (σ,σ) gives |a − S(−σ)| ≤ 2B/σ.
(i) 0 < v ≤ σ: (†) with (v,σ): |S(v) − S(−σ)| ≤ B(1/v + 1/σ), so |G(v) − av| = v|S(v) − a| ≤ B(1 + 3v/σ) ≤ 4B.
(ii) v ≥ σ: (†) with (v, σ²/v) and with (σ, σ²/v) (allowed since σ·σ²/v ≤ σ²): |S(v) − a| ≤ B(1/v + 1/σ + 2v/σ²) ≤ 4Bv/σ²,
so |G(v) − av| ≤ 4B v²/σ².
(iii) 0 < w ≤ σ: (†) with (σ, w): |S(−w) − a| ≤ B(1/σ + 1/w), so |G(−w) + aw| ≤ B(w/σ + 1) ≤ 2B.
(iv) w ≥ σ: (†) with (σ²/w, w), with (σ²/w, σ), and |a − S(−σ)| ≤ 2B/σ: |S(−w) − a| ≤ B(2w/σ² + 1/w + 3/σ) ≤ 6Bw/σ²,
so |G(−w) + aw| ≤ 6B w²/σ².
In all cases |G(v) − av| ≤ 6B(1 + v²/σ²). ∎

## 4. Moments: 0 < α < 1

**Corollary 5 (pointwise necessary condition).** Let 0 < α < 1. There is C_α such that for every factory and every x0 ∈ (0,1):

  Σ_{j≥0} 2^{jα} e(f; x0; 2^{−j/2}) ≤ C_α (1 + E_{x0} N^α).

Proof. Corollary 4 with n = 2^j, σ² = 2^{−j}: e(f;x0;2^{−j/2}) ≤ 6T(2^j) + (3/4) 2^{−j} M_{2^j}. Since T is nonincreasing and
α < 1, 2^{jα} T(2^j) ≤ 2 Σ_{2^{j−1} ≤ m < 2^j} m^{α−1} T(m) for j ≥ 1, so Σ_j 2^{jα}T(2^j) ≤ 1 + 2Σ_{m≥1} m^{α−1}T(m).
Also Σ_j 2^{j(α−1)} M_{2^j} ≤ Σ_j 2^{j(α−1)} Σ_{m<2^j} T(m) = Σ_m T(m) Σ_{j: 2^j>m} 2^{−j(1−α)} ≤ C'_α Σ_m (m+1)^{α−1} T(m).
Finally E N^α = Σ_{m≥0} ((m+1)^α − m^α) T(m) ≥ α Σ_m (m+1)^{α−1} T(m), and m^{α−1} ≤ 2(m+1)^{α−1} for m ≥ 1. ∎

**Corollary 6 (uniform version).** Let 0 < α < 1. For every factory, sup_{x0∈(0,1)} Σ_j 2^{jα} e(f;x0;2^{−j/2}) ≤
C_α(1 + sup_p E_p N^α). (The constant in Corollary 5 does not depend on x0, because R(v) ≤ v²/8 for every θ0.)

**Corollary 7 (cusps fail even the pointwise version).** Let 0 < α < 1, x0 ∈ (0,1), and let f be a factory function with
f(x) = A + c|x − x0|^{2α} for |x − x0| ≤ r (some A ∈ (0,1), c ≠ 0, r > 0) [even cusp], or f(x) = A + c|x−x0|^{2α} sign(x−x0) for
|x−x0| ≤ r with 2α ≠ 1 [odd cusp]. Then every factory for f has E_{x0} N^α = ∞. In particular f_0(x) = ½ + c|x−½|^{2α}
(0 < c < 2^{2α−1}) fails (P_α), not only (U_α) — the open item "(P) even for the cusp with 0 < α < 1" of the N186 sheet.

Proof. Even cusp: for any a, sup over v = ±σ gives e(f;x0;σ) ≥ |G(σ) + G(−σ)|/4 (since |G(σ) − aσ| + |G(−σ) + aσ| ≥
|G(σ) + G(−σ)| and the weight is 1/2 at v = ±σ). For small σ, x_{±σ} − x0 = ±x0(1−x0)σ + O(σ²), so
G(σ) + G(−σ) = c(|x_σ − x0|^{2α} + |x_{−σ} − x0|^{2α}) ≥ |c| (x0(1−x0))^{2α} σ^{2α} for σ ≤ σ_0, and the series of Corollary 5
diverges. Odd cusp: put g(s) = |s|^{2α} sign s. For s ∈ [−2,2] and σ small, G(σs) = c(x0(1−x0))^{2α} σ^{2α} (g(s) + O(σ))
uniformly; κ := inf_{b∈R} max_{s∈[−2,2]} |g(s) − bs|/(1+s²) > 0 because g is not linear on [−2,2] when 2α ≠ 1 (the inf over b
is attained on a compact set of b, since the max → ∞ as |b| → ∞). Hence e(f;x0;σ) ≥ (|c|(x0(1−x0))^{2α}κ/2) σ^{2α} for small σ,
and the series diverges. ∎

**Corollary 8 (characterisations by approximation numbers fail for (P) too).** For 0 < α < 1 the function f_1 of item (2) of
the sheet satisfies (U_α), hence (P_α); f_0 of Corollary 7 (c small) fails (P_α); and E_k(f_0) ≤ E_k(f_1), E_k(f_0) ≍ E_k(f_1) ≍
k^{−2α}. So item (4) of the sheet holds with (P) in place of (U).

## 5. The "only if" half of the local-characterization conjecture for 0 < α < 1 (away from the endpoints)

The sheet's conjecture: fix q ≥ 1 with q + 1 > 2α, M = 2q+2,
e_n(f;p) = min_{deg P ≤ q} sup_{y∈[0,1]} |f(y) − P(y)| (1 + |y−p|/Δ_n(p))^{−M}; then (U) ⟺ sup_p Σ_ℓ 2^{ℓα} e_{2^ℓ}(f;p) < ∞.

**Corollary 9.** Let 0 < α < 1, q ≥ 1, M ≥ 2. (a) If some factory has E_{x0}N^α < ∞ at x0 ∈ (0,1), then
Σ_ℓ 2^{ℓα} e_{2^ℓ}(f; x0) < ∞. (b) If some factory has sup_p E_p N^α < ∞ then sup_{p∈[δ,1−δ]} Σ_ℓ 2^{ℓα} e_{2^ℓ}(f;p) < ∞ for
every δ ∈ (0,1/2). So the "only if" half of the conjecture holds for 0 < α < 1 on every compact subinterval of (0,1), and its
pointwise analogue holds for (P). (The endpoints are not covered.)

Proof sketch (to be checked in full by the audit). Use q = 1 (larger q only decreases e_n). Fix p = x0 ∈ [δ, 1−δ], σ_ℓ = 2^{−ℓ/2},
E_ℓ := e(f; p; σ_ℓ) and slopes a_ℓ with |G(v) − a_ℓ v| ≤ E_ℓ(1 + v²/σ_ℓ²) for all v (the infimum defining e is attained: the
map a ↦ sup_v |G(v) − av|/(1+v²/σ²) is convex, finite and tends to ∞ as |a| → ∞).
(i) Slopes: comparing ℓ and ℓ+1 at v = σ_{ℓ+1} gives |a_ℓ − a_{ℓ+1}| σ_{ℓ+1} ≤ (3/2)E_ℓ + 2E_{ℓ+1}; |a_0| ≤ 1 + 2E_0 (v = 1, |G| ≤ 1).
Hence |a_ℓ| ≤ C(1 + Σ_{i≤ℓ+1} 2^{i/2} E_i) ≤ C(1 + K 2^{ℓ(1/2−α)_+}) where K = Σ_i 2^{iα}E_i < ∞ (Corollary 5).
(ii) Test polynomial P(y) = f(p) + a_ℓ (y − p)/(p(1−p)), and v = θ(y) − θ0. For |y − p| ≤ p(1−p)/2 (say), |v| ≤ C_δ|y−p| and
|v − (y−p)/(p(1−p))| ≤ C_δ (y−p)², so |f(y) − P(y)| ≤ E_ℓ(1 + C_δ(y−p)²/σ_ℓ²) + C_δ|a_ℓ|(y−p)². For the remaining y,
|f(y) − P(y)| ≤ 1 + C_δ|a_ℓ| and (1 + |y−p|/Δ)^{−M} ≤ C_δ Δ^M ≤ C_δ 2^{−ℓM/2}. With Δ = Δ_{2^ℓ}(p) ≍_δ σ_ℓ (ℓ large):
e_{2^ℓ}(f;p) ≤ C_δ (E_ℓ + |a_ℓ| Δ² + (1 + |a_ℓ|) 2^{−ℓM/2}).
(iii) Σ_ℓ 2^{ℓα}(|a_ℓ|2^{−ℓ} + (1+|a_ℓ|)2^{−ℓ}) < ∞ by (i) since α < 1 and M ≥ 2: the terms are O(2^{ℓ(α−1)} + K 2^{−ℓ/2}). With
Corollary 5 (pointwise) resp. Corollary 6 (uniform; all constants depend only on δ) this gives (a) and (b). ∎

## 6. α ≥ 1: what the tilt inequality gives

**Corollary 10.** If E_{x0} N < ∞ then |∫F dμ − F(0)| ≤ (σ²/8) E_{x0}N for every μ as in Lemma 2 (let n → ∞ in Theorem 3;
T(n) → 0, M_n → E N); in particular |f(x_v) + f(x_{−v}) − 2f(x0)| ≤ (v²/4) E_{x0} N. If K := sup_p E_p N < ∞, then
Φ(θ) := f(e^θ/(1+e^θ)) has |Φ(θ+v) + Φ(θ−v) − 2Φ(θ)| ≤ K v²/4 for all θ, v ∈ R, hence Φ ∈ C^{1,1}(R) with Lip(Φ') ≤ K/4
(mollify: Φ_ε = Φ * ρ_ε inherits the second-difference bound, so |Φ_ε''| ≤ K/4; let ε → 0).
So (U_1) forces f ∈ C^{1,1} on compact subintervals of (0,1). This is consistent with, and at α = 1 slightly sharper in form than,
the HNP necessity theorems (rate Δ_n^2 ⇒ Zygmund-type smoothness); for α ≥ 1 the cusp |x−½|^{2α} is C^{1,1}, so the tilt
inequality alone does not decide the cusp for α ≥ 1 (positive mixtures only control second-order behaviour).

**Remark (a kink is critical at α = 1/2).** For a function with a kink at x0 (e.g. f(x) = A + c|x − x0| near x0) Corollary 7's
proof with 2α = 1 (even case) gives E_{x0} N^{1/2} = ∞ for every factory, while HNP's Theorem 8 (f Lipschitz ⇒ f ∈ C^β for β < 1)
gives factories with E_p N^{α} < ∞ for all α < 1/2 uniformly.

## 7. Credit and novelty (to be checked by the literature part of the audit)

The elementary tilt inequality (Theorem 3) and Corollaries 4–10 were found by the coordinator of the continuation run and have not
been seen in the Bernoulli-factory literature known to us (HNP, Nacu–Peres, Taylor arXiv:2610.38964, Łatuszyński et al., Mendo,
Huber, Morina–Łatuszyński–Nayar–Wendland, the nonadaptive manuscript of issue #1). It is the exponential-family convexity of
P_θ(A) for events A determined by finitely many tosses; similar convexity is classical in statistics (Le Cam-type two-point
arguments), so the inequality itself may be folklore. Novelty of the consequences for α-th moments is to be checked.
