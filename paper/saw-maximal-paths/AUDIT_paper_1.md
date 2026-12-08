# Paper audit 1 — paper/saw-maximal-paths

Audited files: `main.tex` (md5 5c31c733159e8ee905f95747d78e1606), `main.pdf` (md5 618825c75d409b6e9ddd50380af7bc6a), 19 pp.
Scratch: `code_audit1/`.

**Status: in progress.**

## Line-by-line notes (running)

### §1
- Normalisation, deficit identity (1.1), M_n ≤ n+1 with equality iff N_n ≥ 1: correct.
- Corollary 1.3: immediate from Theorem B(b); correct.
- Borel–Cantelli sentence after Theorem C: correct (Σ e^{−n/400} < ∞).

### §2
- (2.2) binomial bounds: both proofs correct.
- Lemma 2.4 (multi-valued map principle): proof correct, hypotheses (S finite nonempty, E ≠ ∅, ε > 0) stated.
- Lemma 2.7 (BFS encoding, a(s) ≤ C(8s, s−1) ≤ e(8e)^{s−1}, P(|K(x)| ≥ s) ≤ λ^s/8): correct.
- Lemma 2.9 (i)–(iv), Corollary 2.10: correct, including Σ_{ℓ≥r} ℓλ^ℓ = λ^r(r(1−λ)+λ)/(1−λ)^2 and the monotonicity of (t+1)λ^t for λ < 1/e.
- Lemma 2.11 (BK for decreasing events; A □ C decreasing): correct.

### §3
- Lemma 3.8: E maps into E′ (injection of open paths of ω′ into Π_max(ω)), ε = 1/max(1, ((1−q)/q)^{K_u}), |A_π| ≤ K_u, counting: all correct. For q ≥ 1/2, (1−q)/q ≤ 1 and K_u ≥ 0, so the max equals 1.
- Corollary 3.9: exponent bookkeeping correct ((n+1)H(s) ≤ 2nH(s); K_u < 2δn/c_Θ for n ≥ 1/δ; δ_2 = min(δ, δ_1/2)).

### §4
- Theorem 4.1, Steps 1–3, Claims 1–2: correct. Theorem B(b): correct.
- Lemma 4.2: numerics rechecked (ep λ^3(2−λ)/(1−λ)^2 = 0.00081376 at p = 0.01; 1/92 = 0.0108696).

### §5
- Lemma 5.1 (Claims 1–2, τ+1 ≤ n−2), Remark 5.2 (N_12 = 7 by hand: 5 paths with j = 4, 2 with j = 6), Lemma 5.3, Lemmas 5.4–5.5 (numerics rechecked), the axis walk (validity (a)–(e)), Lemmas 5.6–5.7: correct.
- Theorem C(a): constants rechecked (ℓ ≥ 0.096n − 4.1, N_2 ≥ 0.101n − 1.1, the four exponents, #clean ≥ 0.02075n − 3.775, k ≥ n/100 for n ≥ 5067). Correct for n ≥ 10^4.
- Theorem C(b), (c): correct.
