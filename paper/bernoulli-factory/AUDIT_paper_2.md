# Paper audit 2 — `paper/bernoulli-factory/` (independent)

Audited version: `main.tex` md5 74f1f059df5602b8655a07071d4bf760 (672 lines), `main.pdf` md5 3fec4720a6747ba95c4a988cffccdf05 (14 pp.).

Status: IN PROGRESS (skeleton; sections are filled in as the audit proceeds).

## Summary

(pending)

## FINAL VERDICT

(pending)

## Detailed checks

(pending)

## Independent derivations for 2(a) and 2(b)

Procedure note. These derivations were written before reading Sections 2–7 of the paper. To find out exactly what Remarks 7.4 and
8.1 assert I had to open the two remark environments (lines 578–602), which contain their short proofs, so I had seen those proofs.
The derivations below go further than the remarks: they give the true order in 2(a), and in 2(b) they do not depend on the exact
barrier. Definitions are taken from the original HNP paper (arXiv:0808.1936v3): Δ_n(x) = max{√(x(1−x)/n), 1/n},
B_n f(x) = Σ_k f(k/n) p_{nk}(x), consistency means g_m ⪯_n g_n.

### 2(a) The Bernstein operator when f′ is Zygmund (r = 1, α = 2)

**Claim.** Let f ∈ C¹[0,1] and let g = f′ satisfy |g(y+t) − 2g(y) + g(y−t)| ≤ K t whenever y ± t ∈ [0,1]. Then for all n ≥ 1 and
x ∈ [0,1],

  |B_n f(x) − f(x)| ≤ C_f Δ_n(x)² log(e/Δ_n(x)) ≤ C_f Δ_n(x)² log(e n),  with C_f = 4 osc(g) + K + O(1)·osc(g).

This bound is sharp: for f(y) = 1/2 + c u² log|u| (u = y − 1/2) one has
(f(1/2) − B_n f(1/2)) / Δ_n(1/2)² = (c/2) log n + O(1). So the true order of sup_x |B_n f − f|/Δ_n² over this class is **log n**.
The loss is exactly one logarithm, no more and no less.

*Upper bound.* (i) Modulus of g. Take 0 < h ≤ 1/2 and y, y+h ∈ [0,1]. By reflecting y ↦ 1 − y we may assume y ≤ 1/2, so
y + 2^j h ∈ [0,1] whenever 2^j h ≤ 1/2. Put Q(h) = (g(y+h) − g(y))/h. Then
g(y+2h) − g(y) = 2(g(y+h) − g(y)) + [g(y+2h) − 2g(y+h) + g(y)], so |Q(2h) − Q(h)| ≤ K/2. Iterating up to the first j with
2^j h > 1/4 gives |Q(h)| ≤ 4 osc(g) + (K/2) log₂(1/h). Hence ω(g,h) ≤ h(4 osc g + (K/2) log₂(1/h)) ≤ C_f h log(e/h).
(ii) Since B_n reproduces affine functions, B_n f(x) − f(x) = E R_x(X/n) with X ~ Bin(n,x) and
R_x(y) = ∫_x^y (g(t) − g(x)) dt, so |R_x(y)| ≤ |y−x| ω(g,|y−x|) ≤ C_f U² log(e/|U|) with U = y − x, |U| ≤ 1.
(iii) ψ(v) = (v/2) log(e²/v) is increasing and concave on (0,1], since ψ′ = (1 + log(1/v))/2 > 0 and ψ″ = −1/(2v). Jensen's
inequality and E U² = x(1−x)/n ≤ Δ_n² ≤ 1/4 give E ψ(U²) ≤ ψ(Δ_n(x)²) = Δ_n² log(e/Δ_n). Finally Δ_n ≥ 1/n. ∎

*Lower bound (example).* f(y) = 1/2 + c u² log|u| with f(1/2) = 1/2 and 0 < c ≤ 1. We have 0 < f < 1 because u² log(1/|u|) is
increasing on (0, 1/2] (its derivative is u(2 log(1/u) − 1) > 0 for u < e^{−1/2}), so it is at most (log 2)/4 < 1/2. Also
f′ = c(2u log|u| + u), and φ(u) = u log|u| satisfies Δ_t² φ(u) = t·[φ(v+1) − 2φ(v) + φ(v−1)] with v = u/t; the log t terms
cancel because the coefficients (v+1) − 2v + (v−1) sum to 0. The bracket is continuous in v and behaves like 1/v as |v| → ∞, so it
is bounded and f′ is Zygmund. At x = 1/2, with U = X/n − 1/2 and X ~ Bin(n, 1/2), we get f(1/2) − B_n f(1/2) = c E[U² log(1/|U|)],
and every term is ≥ 0 because |U| ≤ 1/2. Writing U ≈ Z/(2√n) gives
E[U² log(1/|U|)] = (1/(4n))((1/2) log n + log 2 − E[Z² log|Z|]) + o(1/n). Since Δ_n(1/2)² = 1/(4n) for n ≥ 4, the ratio is
(c/2) log n + O(1). A non-asymptotic version uses truncation at |U| = n^{−1/4} with E U⁴ = (3n−2)/(16n³) ≤ 3/(16n²): it gives the
lower bound c log n/(32 n) = (c/8) log n · Δ_n(1/2)² for n ≥ 3, which is a quarter of the asymptotic constant. (Numerics are in
"Detailed checks, Remark 8.1".)

So for r = 1 the positive operator B_n gives at best Δ_n² log n, and this is attained. This agrees with Remark 8.1, which asserts
only the lower bound. The remark is correct as stated; adding the matching upper bound would be an optional improvement.

### 2(b) Consistency between consecutive degrees (r = 0, α = 1)

Consider any scheme g_n = f_n − D B_n φ_n with f_n = B_n f (the r = 0 case) and a barrier φ_n that is symmetric about 1/2 and
satisfies φ_n(1/2) = a n^{−1/2}(1 + O(1/n)), with φ_n smooth enough in x near 1/2 and in n. Consistency g_n ⪯_{n+1} g_{n+1} means
that every degree-(n+1) Bernstein coefficient of g_{n+1} − g_n = (f_{n+1} − f_n) + D(B_n φ_n − B_{n+1} φ_{n+1}) is ≥ 0.

Degree elevation gives coefficient_k(B_n F at degree n+1) = (k/(n+1)) F((k−1)/n) + (1 − k/(n+1)) F(k/n). Take n = 2m − 1 odd and
k = m, so k/(n+1) = 1/2, and (m−1)/n and m/n are symmetric about 1/2 at distance 1/(2n). For f(y) = 1/2 + c|y − 1/2|:
- coefficient_m(f_{n+1} − f_n) = f(1/2) − (1/2)(f((m−1)/n) + f(m/n)) = −c/(2n). This is the convexity defect at the kink.
- coefficient_m(B_n φ_n − B_{n+1} φ_{n+1}) = φ_n(m/n) − φ_{n+1}(1/2), using the symmetry of φ_n. This equals
  [φ_n(1/2) − φ_{n+1}(1/2)] + [φ_n(1/2 + 1/(2n)) − φ_n(1/2)] = (a/2) n^{−3/2}(1 + o(1)) + O(n^{−5/2}).

Consistency at this single coefficient therefore forces D ≥ (c/(2n)) / ((a/2) n^{−3/2}) (1 + o(1)) = (c/a) √n (1 + o(1)) → ∞.
With a = 1/2 (barrier ≈ Δ_n(1/2) = 1/(2√n)) this is D ≥ (2c + o(1)) √n. So for each fixed D, consecutive-degree consistency of this
form fails at the middle coefficient for all large odd n. Between n and 2n the situation differs. The middle elevation coefficient
averages f(j/n) over a hypergeometric j with spread ≍ n^{−1/2}, so the convexity defect is ≍ c n^{−1/2}; at k = n it is
≈ c·E|N(0, 1/(8n))| ≈ 0.28 c n^{−1/2}. The barrier drops by ≈ (1 − 2^{−1/2}) a n^{−1/2} ≈ 0.15 n^{−1/2}, which is the same order.
So a fixed D ≍ c suffices there, and this is why the geometric sequence of degrees is used.
This is a statement about this specific type of scheme. It does not claim that consecutive consistency is impossible in general;
by HNP Lemma 9 it is achievable by elevation.

Conclusion before reading the paper: Remark 7.4 is correct in substance, provided the paper's φ_n has φ_n(1/2) = n^{−1/2}/2 + O(n^{−3/2}),
is symmetric about 1/2, and f_n = B_n f when r = 0. These hypotheses are checked against Definition 5.1 and Section 6 below.

## Required changes

(pending)

## Optional suggestions

(pending)
