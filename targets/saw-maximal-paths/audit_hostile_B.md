# Hostile audit B — constructor B's attack on (ML-Sat) (`constructor_B.md`, version of 2026-12-08 13:22 PT)

Auditor: hostile auditor B. Started 2026-12-08 05:24 PT. Written incrementally. Scratch code in `code_hostileB/`.
Material audited: A0, B3, B4, B5, B6, B7, Theorem B1, Corollary B2, Proposition B8, Lemmas B9, B11, Theorem B10 (all of
`constructor_B.md` §§1–3), plus a literature check. Not read: `blind_reconstruction_D.md`.

Status: in progress (items below are final unless marked "pending").

## 1. Cited results: exact statements checked

- **DKNPS Thm 1** (TeX line 236, read in `data/src/P121/`): "If (ω_x) are iid random variables taking values in a finite set
  Θ ⊂ ℝ, then there exists δ > 0 such that for every n large enough, P(|Π⃗^{(n)}_max| ≤ 2^{δn}) ≤ exp(−δn)." Directed path =
  (x = π_1, …, π_k = y) with steps in {e_1, …, e_d}; length = number of sites; Π⃗^{(n)}_max = directed paths of length n from 0
  maximising W_π = Σ_{x∈π} ω_x. The paper notes that the degenerate case is trivial and that δ depends on the law. Constructor
  B's quotation is verbatim and the length convention (sites) matches its Open_k(x) (k sites). OK.
- **Timár, Proc. AMS 141 (2013)** (arXiv:0711.1713, source downloaded to /tmp, not kept). Order of statements in the source:
  Lemma 1 (minimal edge cuts), Lemma 2 (l.DP), Theorem 3 (t.DP), Theorem 4 (t.K); so the numbering "Lemma 2", "Thm 4" is right.
  Lemma 2, ℤ^d case: "any finite connected subset of ℤ^d has a *-connected exterior ℤ^d-boundary", where the *exterior* part of
  the outer boundary is "the set of vertices in the boundary that are starting points of some infinite path with no interior
  vertex in H". Theorem 4, second paragraph: "if C ⊂ ℤ^d is finite and *-connected, then the subset of its exterior outer
  boundary in ℤ^{d*} that is accessible by an infinite path in ℤ^d ∖ C is ℤ^d-connected." Both match constructor B's
  paraphrases, with O(C) = the infinite nn-component of ℤ² ∖ C. OK.
  Numerical check (`code_hostileB/check_boundaries.py`): 6842 random finite nn-connected sets (Eden growth with and without
  holes, finite percolation clusters) — outer boundary always *-connected and of size ≥ 2·max(#columns, #rows); 6385 random
  finite *-connected sets — ∂^ext_* K always nn-connected and |∂^ext_* K| ≤ 8|K|. No failure. The negative control (two
  non-*-adjacent points) fails the conclusion in 854/2000 cases, so the test is sensitive.
- **Unicoherence of S², Euler's theorem for balanced connected digraphs**: classical, correctly stated. OK.

## 2. Item-by-item verdicts

### A0 (animal bound a(k) ≤ (8e)^k) — VALID
BFS encoding: the k processed sites each get an 8-bit word; the 1-bits are exactly the k − 1 non-root members (each marked once,
when first discovered); decoding replays the BFS, so the string determines the set. a(k) ≤ C(8k, k−1) ≤ (8ek/(k−1))^{k−1}
= (8e)^{k−1}(1 + 1/(k−1))^{k−1} ≤ e(8e)^{k−1} ≤ (8e)^k. x_* = 8ep ≤ 8e/100 = 0.21746 < 0.2175. Correct.

### B3 (directed input) — VALID
For Θ = {0,1}, ω_z = 1{z open}, i.i.d. Bernoulli(q), q ∈ [0.99, 1): non-degenerate, Θ finite, so DKNPS Thm 1 applies with some
δ_D = δ_D(q) > 0. On {Open_k(0) ≠ ∅} the maximum of W over directed paths with k sites is k (all weights ≤ 1, one path has all
weights 1), and the maximisers are exactly the paths with all weights 1: Π⃗^{(k)}_max = Open_k(0). So
{Open_k(0) ≠ ∅, |Open_k(0)| ≤ 2^{δ_D k}} ⊂ {|Π⃗^{(k)}_max| ≤ 2^{δ_D k}}. Translation: Open_k(x)(ω) = x + Open_k(0)(τ_x ω) with
(τ_x ω)_z = ω_{x+z}, which has the same law. The bound is uniform in x. Correct.

### B4 (gluing) — VALID
f(γ_j) = f(b) + j > f(b) ≥ f(P_i) for j ≥ 1, so γ_j ∉ P; f strictly increasing along γ, so the γ_j are distinct; b = P_ℓ = γ_0
is adjacent to γ_1; all sites open; γ is read off from the last m sites. Correct.

### B5 (entering a half-plane) — VALID
max_i f(Q_i) ≥ f(Q_ℓ) = f(a) gives t ≥ 1; f(Q_i) ≤ f(a) + (ℓ − i) gives t ≤ ℓ + 1 ≤ M, so b = γ_t exists. Sites of Q have
f ≤ f(a) + t − 1 < f(b); sites γ_j (j ≤ t) have f ≤ f(b). The chronological loop erasure of Q ⊕ (γ_1, …, γ_t) is a SAW from 0 to b
on a subset of these open sites, of length ≤ ℓ + t ≤ 2ℓ + 1. The case ℓ = 0 (a = 0, t = 1) is included. Correct.
