Curated by Paata Ivanisvili

# density-zero-spectrum-3 — Constructor A: N161 has a positive answer

STATUS: **PROVED** (22 December 2026, Pacific time; not yet audited). There is a nonzero F ∈ L¹(ℝ) ∩ L^∞(ℝ) that vanishes outside a set of finite measure and whose spectrum has uniform density zero. This answers the question of Nazarov and Olevskii (Remark at the end of §2 of *A function with support of finite measure and "small" spectrum*) in the affirmative. The construction gives general functions, not indicators. The indicator version stays open.

## 0. Claims

For F ∈ L¹(ℝ) the *spectrum* is Q = closure of {ξ : F̂(ξ) ≠ 0}. Its *uniform density* is D*(Q) = lim_{R→∞} sup_{x∈ℝ} |Q ∩ (x−R, x+R)|/(2R). The limit exists by Fekete's lemma, and D* is invariant under dilations and translations.

**Theorem 1.** *There are a function F ∈ L¹(ℝ) ∩ L^∞(ℝ), F ≢ 0, and a measurable set S ⊂ ℝ with |S| < ∞ such that F = 0 almost everywhere on ℝ∖S and D*(spec F) = 0. One can take F real-valued. One can also arrange spec F ∩ (−X, X) = ∅ for some X > 0.*

Since L¹ ∩ L^∞ ⊂ L², F is an example in the sense of the question.

**Lemma 3 (one stage, the core).** Stated in Section 4: given a compactly supported smooth G, a frequency cut-off θ and the error ê = Ĝ(1−θ), it constructs finitely many pulse trains P_k, supported on a set of small measure, such that G − ΣP_k has a much smaller error outside an explicit set of "copies". The copies are unit intervals with small density at every scale.

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1 | Lemma 1 (pulse trains: transform formula, support, norms) | [proved] |
| L2 | Lemma 2 (time tails of a band-limited piece of a compactly supported function) | [proved] |
| L3 | Lemma 3 (one stage) | [proved] |
| L4 | Lemma 4 (geometry of the copies; uniform density) | [proved] |
| T1 | Theorem 1 | [proved] |
| N1 | Numerical illustration of the copy structure and of the uniform smallness of the tails (`code_A/check_encoding.py`) | [numerical] |
| O1 | Indicator version; D*(spec 1_S) < 1 for some 0 < \|S\| < ∞ | [open], not touched |

## 1. Conventions

**Fourier transform.** In the proofs f̂(x) = ∫ f(t)e^{−itx}dt, so (fg)^ = (1/2π) f̂ * ĝ. In the normalization F̂(ξ) = ∫F(t)e^{−2πitξ}dt used in the source, the spectrum is our spectrum divided by 2π. Dilations do not change D*.

**Fixed functions.**
- ψ ∈ C_c^∞(−1,1): even, ψ ≥ 0, ∫ψ = 1.
- ρ ∈ C_c^∞(−1,1): 0 ≤ ρ ≤ 1, ρ = 1 on [−½,½].
- χ ∈ C_c^∞(−1,1): 0 ≤ χ ≤ 1, Σ_{i∈ℤ}χ(x−i) = 1 for all x. (At most two terms are nonzero at each x.)
- η ∈ C^∞(ℝ): 0 ≤ η ≤ 1, η = 0 on (−∞,0], η = 1 on [1,∞).

For a compact interval I = [a,b] and 0 ≤ u < v put
Φ_{I;u,v}(x) = η((x−a+v)/(v−u)) · η((b+v−x)/(v−u)).
Then Φ_{I;u,v} = 1 on [a−u, b+u] and Φ_{I;u,v} = 0 outside (a−v, b+v), and |Φ_{I;u,v}^{(q)}| ≤ C_q (v−u)^{−q} for every q ≥ 0.

**Constants.** Fix an integer r ≥ 2 (in Section 6, r = 130). C denotes positive constants that depend only on r and on the fixed functions; C may change from line to line.

Elementary facts:
(1.1) ψ̂ is real, |ψ̂| ≤ 1, |1 − ψ̂(u)| ≤ u²/2, |ψ̂(u)| ≤ C(1+|u|)^{−r}, |ρ̂(u)| ≤ C(1+|u|)^{−r}.
The second one: ψ is even, so 1 − ψ̂(u) = ∫ψ(t)(1−cos tu)dt ≤ u²∫ψ(t)t²/2 dt ≤ u²/2. The last two are integrations by parts.

## 2. Pulse trains

**Lemma 1.** *Let λ > 0, 0 < w < π/λ, H ∈ C_c^∞(ℝ), t_n = 2πn/λ (n ∈ ℤ). Put μ = Σ_n (2π/λ) H(t_n) δ_{t_n} (a finite sum), ψ_w(t) = w^{−1}ψ(t/w), and P = μ * ψ_w.*
- (i) P̂(x) = ψ̂(wx) Σ_{m∈ℤ} Ĥ(x−λm) *for all x ∈ ℝ; the series converges absolutely.*
- (ii) *P vanishes outside the union of the intervals (t_n−w, t_n+w) with H(t_n) ≠ 0. If H = 0 off [−T,T] and λT ≥ 2π, then |{P ≠ 0}| ≤ 4wλT/π, and the total variation satisfies ‖μ‖ ≤ 4T‖H‖_∞.*
- (iii) ‖P‖_1 ≤ ‖μ‖, |μ̂| ≤ ‖μ‖ *everywhere, and* ‖P‖_∞ ≤ (2π/λ)‖H‖_∞‖ψ‖_∞/w.

*Proof.* (i) For K ∈ C_c^∞(ℝ) and a > 0 the Poisson summation formula reads Σ_n K(na) = a^{−1}Σ_m K̂(2πm/a). Take K(t) = H(t)e^{−itx} and a = 2π/λ. Then K̂(ζ) = Ĥ(ζ+x) and
μ̂(x) = Σ_n (2π/λ)H(t_n)e^{−it_nx} = Σ_m Ĥ(x+λm) = Σ_m Ĥ(x−λm).
Ĥ is a Schwartz function, so the series converges absolutely. Finally P̂ = μ̂·ψ̂_w and ψ̂_w(x) = ψ̂(wx).
(ii) The first statement is clear. The number of n with |t_n| ≤ T is at most λT/π + 1 ≤ 2λT/π, since λT/π ≥ 2. Every pulse has length 2w, and ‖μ‖ ≤ (2π/λ)(2λT/π)‖H‖_∞.
(iii) ψ_w ≥ 0 and ∫ψ_w = 1 give the first two bounds. The pulses are disjoint, because t_{n+1}−t_n = 2π/λ > 2w. So |P| ≤ max_n (2π/λ)|H(t_n)| ‖ψ‖_∞/w. ∎

## 3. Time tails of a piece

**Lemma 2.** *Let G ∈ L¹(ℝ), G = 0 off [−T′,T′]. Let 𝔪 ∈ C^∞(ℝ) be supported in an interval of length 2 with |𝔪^{(r)}| ≤ B. Put g(t) = (1/2π)∫Ĝ(x)𝔪(x)e^{itx}dx. If T ≥ 4T′, then ∫_{|t|≥T/2}|g(t)|dt ≤ C B ‖G‖_1 T^{1−r}.*

*Proof.* g = G * h with h(s) = (1/2π)∫𝔪(x)e^{isx}dx. After r integrations by parts, |h(s)| ≤ (1/2π)|s|^{−r}∫|𝔪^{(r)}| ≤ (B/π)|s|^{−r}. If |t| ≥ T/2 ≥ 2T′ and |u| ≤ T′, then |t−u| ≥ |t|/2. Hence |g(t)| ≤ ‖G‖_1(B/π)(|t|/2)^{−r}. Integrate over |t| ≥ T/2 and use r ≥ 2. ∎
