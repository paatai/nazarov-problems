Curated by Paata Ivanisvili

# N161, indicator version: two rigidity theorems. The tree does not help for indicators (version 2)

Question (Nazarov–Olevskii, indicator form): is there a set S, 0 < |S| < ∞, such that the
spectrum of 1_S has uniform density zero?

**This file does not answer the question.** It answers the question of the coordinator: does the
tree construction (pieces of unit bandwidth, own frequency for every piece, frequencies chosen
last) help for F = 1_S? The answer is no, by Theorem 1. Theorem 2 is a second, more general
obstruction; it contains the theorem on separated skeletons of `paper/density-zero-spectrum`
(with a weaker hypothesis and a proof of half a page). What remains open is in
`NOTE_indicators.md`.

Notation: f̂(x) = ∫ f(t) e^{−itx} dt. H¹ = H¹(ℝ) is the Sobolev space, ‖f‖²_{H¹} = ‖f‖₂² + ‖f′‖₂²;
functions in H¹ are continuous, tend to 0 at infinity, and ‖f‖_∞ ≤ ‖f‖_{H¹}. ℤ^{(∞)} is the set of
integer sequences N = (N_1, N_2, …) with finitely many nonzero terms, and
N·λ = Σ N_i λ_i for λ ∈ ℝ^ℕ.

## 1. Free frequencies never give an indicator function

*Correction to the first version.* In the first version Theorem 1 was stated for Σ‖B_N‖_{H¹} < ∞. That
statement is true but trivial: then every F_k is a uniformly convergent sum of continuous functions, so
it is continuous and cannot have finitely many values unless it is 0. For the same trivial reason the
function of `blind_reconstruction_A.md` is not an indicator function: the sup norms of the pieces are
summable. The statement with content is the one for convergence in L², where the limit may be
discontinuous. It is the following theorem.

**Theorem 1.** Let B_N ∈ H¹(ℝ), N ∈ ℤ^{(∞)}, with Σ_N ‖B_N‖²_{H¹} < ∞. Let λ^{(k)} ∈ ℝ^ℕ, k = 1, 2, …, be
such that

 (a) |N·λ^{(k)}| → ∞ as k → ∞ for every fixed N ≠ 0;
 (b) for every k the numbers N·λ^{(k)}, over the N with B_N ≠ 0, have mutual distances at least 1.

Then the series F_k(t) = Σ_N B_N(t)e^{i(N·λ^{(k)})t} converge in L²(ℝ). If every F_k is {0,1}-valued
(almost everywhere), then B_N = 0 for all N.

*Proof.* *Convergence.* Let 𝒩 be a finite set of indices, x_N = N·λ^{(k)}. By Plancherel and Cauchy–Schwarz

  ‖Σ_{N∈𝒩} B_N e^{ix_N t}‖₂² = (1/2π)∫ |Σ_{N∈𝒩} B̂_N(x−x_N)|² dx
   ≤ (1/2π)∫ (Σ_N (1+(x−x_N)²)|B̂_N(x−x_N)|²)(Σ_N (1+(x−x_N)²)^{−1}) dx ≤ C Σ_{N∈𝒩} ‖B_N‖²_{H¹},

because the x_N are 1-separated. So the series converges in L², and the tails are small uniformly in k:
if F_k^𝒩 is the partial sum over 𝒩 and ε(𝒩)² = C Σ_{N∉𝒩}‖B_N‖²_{H¹}, then ‖F_k − F_k^𝒩‖₂ ≤ ε(𝒩) for all k.

*The equation.* Let M ∈ ℤ^{(∞)}, g ∈ C_c(ℝ), M ∈ 𝒩. As F_k² = F_k,

  |∫ g e^{−i(M·λ^{(k)})t}((F_k^𝒩)² − F_k^𝒩) dt| ≤ C_g ε(𝒩)

with C_g independent of k and 𝒩. The left side contains finitely many terms. By (a) and the
Riemann–Lebesgue lemma we get for k → ∞

  |∫ g (Σ_{N+N′=M; N,N′∈𝒩} B_N B_{N′} − B_M) dt| ≤ C_g ε(𝒩).

The series Σ_{N+N′=M} B_N B_{N′} converges absolutely in L¹ (Cauchy–Schwarz). Let 𝒩 increase to
ℤ^{(∞)}; g is arbitrary, so

  B_M = Σ_{N+N′=M} B_N B_{N′} a.e., for every M ∈ ℤ^{(∞)}.

*Conclusion.* Let Φ(t,ω) = Σ_N B_N(t)e^{iN·ω} ∈ L²(ℝ×𝕋^∞), 𝕋^∞ with its Haar measure. For a.e. t we have
Σ|B_N(t)|² < ∞, Φ(t,·) ∈ L²(𝕋^∞), and by the last equation the functions Φ(t,·)² ∈ L¹(𝕋^∞) and Φ(t,·) have
the same Fourier coefficients. So Φ² = Φ a.e. Since Σ‖B_N‖²_{H¹} < ∞, we have Φ(·,ω) ∈ H¹(ℝ) for a.e. ω. A
function in H¹(ℝ) is continuous and tends to 0 at infinity; if it is {0,1}-valued, it is 0. So Φ = 0 and
all B_N = 0. ∎

**What it means for the tree.** The two main features of the tree are

 (1) pieces of bounded bandwidth: here only Σ‖B_N‖²_{H¹} < ∞ is used, no bound for the sup norms;
 (2) frequencies that can be chosen freely, as sparse as we like, after all other data.

By Theorem 1 no scheme with these two features gives an indicator function, even if one asks only for
convergence in L². (In the tree itself all sizes are fixed first; for λ_p ∈ 2πℤ the phases there are 1, and
F_λ = Σ_N B_N(t)e^{iN·λt} with B_N independent of λ.) The feature that makes the tree work for the linear
problem (own free frequency for every piece) is exactly what is forbidden for indicators. In the
construction of Nazarov and Olevskii for indicators the frequencies are free, but the bandwidths double
at every step; Theorem 1 does not apply.

## 2. A rigidity theorem for the spectrum of an indicator function

**Theorem 2.** Let S ⊂ ℝ, 0 < |S| < ∞, F = 1_S, Q = {x : F̂(x) ≠ 0}. Let α: Q → ℝ be a measurable
function with α(0) = 0 and

(2.1)  α(x) + α(y) = α(x′) + α(y′) whenever x, y, x′, y′ ∈ Q and x + y = x′ + y′.

If

(2.2)  ∫_Q |x − α(x)| |F̂(x)|² dx < ∞,

then α(x) = x for almost every x ∈ Q.

(F̂ is continuous, Q is open and symmetric, and 0 ∈ Q as F̂(0) = |S|.)

*Proof.* Step 1. Taking y′ = 0 in (2.1): α(x+y) = α(x)+α(y) if x, y, x+y ∈ Q; in particular
α(−x) = −α(x). For s ∈ ℝ let F_s ∈ L² be the function with F̂_s = e^{isα}F̂ on Q and F̂_s = 0 off Q.
It is real, since F̂_s(−x) is the complex conjugate of F̂_s(x). We claim that F_s² = F_s a.e. For every z

  (F_s²)^(z) = (1/2π) ∫ F̂_s(y) F̂_s(z−y) dy.

The integrand vanishes unless y ∈ Q and z−y ∈ Q. By (2.1) the number α(y)+α(z−y) is the same for all
these y; call it α₂(z). So (F_s²)^(z) = e^{isα₂(z)} (F²)^(z) = e^{isα₂(z)} F̂(z) if z ∈ Q+Q, and
(F_s²)^(z) = 0 = F̂(z) if z ∉ Q+Q. If z ∈ Q, then z = z+0 gives α₂(z) = α(z). If z ∉ Q, then
F̂(z) = 0. In all cases (F_s²)^(z) = F̂_s(z). This proves the claim: F_s is {0,1}-valued.

Step 2. Put β(x) = x − α(x), and let G_s ∈ L² be the function with Ĝ_s = e^{isβ}F̂. As
e^{isβ(x)} = e^{isx} e^{−isα(x)}, we have G_s(t) = F_{−s}(t+s), so every G_s is {0,1}-valued. For a
difference of two {0,1}-valued functions the L¹ norm is the square of the L² norm. Hence

  ∫|G_s − G_r| dt = ∫|G_s − G_r|² dt = (1/2π) ∫_Q |e^{i(s−r)β(x)} − 1|² |F̂(x)|² dx =: v(s−r).

The triangle inequality in L¹ along the points 0, s/n, 2s/n, …, s gives v(s) ≤ n v(s/n).

Step 3. |e^{iu} − 1|² ≤ min(4, u²) ≤ 2|u|. So v(r)/|r| is at most (1/2π) times the integral of
min(4/|r|, |r|β²)|F̂|². The integrand is at most 2|β||F̂|², which is integrable by (2.2), and tends to 0
as r → 0. So v(r)/|r| → 0. By Step 2, v(s) ≤ |s| · v(s/n)/(|s|/n) → 0 as n → ∞. So v(s) = 0 for all
s. With s = 1 and s = √2 we get β(x) ∈ 2πℤ and √2 β(x) ∈ 2πℤ for a.e. x ∈ Q, that is, β = 0 a.e. ∎

**Corollary 3** (the theorem on separated skeletons, with a weaker hypothesis). Let W > 0 and
Λ ⊂ ℝ be such that any two distinct elements of Λ+Λ differ by more than 4W. If |S| < ∞ and
spec 1_S ⊂ Λ + [−W,W], then |S| = 0.

*Proof.* Let |S| > 0. As 0 ∈ Q, there is λ_0 ∈ Λ with |λ_0| ≤ W. Distinct elements of Λ differ by more
than 4W (add λ_0). So every x ∈ Q is x = λ(x) + r(x) with unique λ(x) ∈ Λ, |r(x)| ≤ W, and λ(0) = λ_0.
Put α(x) = λ(x) − λ_0. If x+y = x′+y′ in Q, then |λ(x)+λ(y)−λ(x′)−λ(y′)| ≤ 4W, so
λ(x)+λ(y) = λ(x′)+λ(y′), and (2.1) holds. |x−α(x)| = |r(x)+λ_0| ≤ 2W, so (2.2) holds. By Theorem 2,
x = λ(x) − λ_0 for a.e. x ∈ Q. This is a countable set of x (Λ is discrete), but |Q| > 0. ∎

(In `paper/density-zero-spectrum`, Theorem 1, the set Λ ∪ (Λ+Λ) is assumed to be 4W-separated.)

**Remarks.**
1. α = 0 is always allowed in (2.1). Then Theorem 2 is the known fact that no nontrivial indicator
   function is in H^{1/2}. In general (2.2) is the H^{1/2} condition for the part x − α(x) of the
   frequency.
2. If α satisfies (2.1) and is not the identity a.e. on Q, then v is not identically 0. As v is
   continuous and v(s) ≤ n v(s/n), there is c > 0 with v(r) ≥ c|r| for all small r. For α = 0 this is
   the trivial bound |S Δ (S+r)| ≥ c|r|. So the part x − α(x) of the frequency carries at least as much
   energy as the frequencies of a function with one jump, for every admissible α.
3. On an interval J ⊂ Q condition (2.1) makes α affine, and the slope is the same on all components of
   Q (compare with the component of 0). So every admissible α is α(x) = cx + d(x) with a constant c and
   a step function d that is constant on every component of Q, vanishes on the component of 0 and is
   again admissible: d respects the addition of the components.
4. The same proof works for functions with values in a finite set D ∋ 0, if (2.1) is assumed for sums
   of m = |D| terms.

## 3. Consequence for constructions

By Theorem 2 a construction of an indicator function with components of bounded length must create
near-coincidences λ + λ′ ≈ λ″ (or λ+λ′ ≈ λ″+λ‴) between its frequencies, with offsets
λ+λ′−λ″ that are not bounded and that cannot be removed by any additive correction of finite energy
(2.2). Rapidly increasing frequencies are excluded. See `NOTE_indicators.md`.

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was 6f2236ec843005b53e631b2275573eff). Items 1–6 are the fixes F1–F6 of
`audit_hostile_A2.md`; item 7 comes from `blind_reconstruction_A2.md`. No theorem and no proof changes.

1. (Header; Section 1, title and "What it means for the tree".) Theorem 1 says that not all F_k are indicator
   functions; in fact at most finitely many are, since one can pass to a subsequence. It says nothing about a single
   function F_λ: every F = 1_S with |S| < ∞ has this form, with λ_1 = 1, N = (n,0,0,…) and
   B̂_n(x) = F̂(x+n)1_{[−1/2,1/2)}(x). So read "no scheme with these two features gives an indicator function" as
   "no scheme with these two features gives an indicator function for all admissible frequencies". Exact form: for given
   pieces B_N, not all 0, with Σ‖B_N‖²_{H¹} < ∞ there are a finite set 𝒩 ⊂ ℤ^{(∞)}∖{0} and K < ∞ such that F_λ is not an
   indicator function if (b) holds and |N·λ| ≥ K for all N ∈ 𝒩.
2. (Credits.) (2.1) says that α is a Freiman homomorphism of order 2. Step 1 of Theorem 2 is a variant of Proposition 2.7,
   and Remark 3 is Lemma 2.1, of Ph. Jaming, M. N. Kolountzakis, *Reconstruction of functions from their triple
   correlations*, New York J. Math. 9 (2003), 149–164: F_s and 1_S have the same triple correlation. Their Problem 2(b)
   (is a set of finite measure determined up to translation by its triple correlation?) seems to be open; a set S with
   a non-linear α as in (2.1) would be a counterexample. Remark 1: the known fact is Theorem B.1 of J. Bourgain,
   H. Brezis, P. Mironescu, J. Anal. Math. 80 (2000), 37–86 (before them R. Hardt, D. Kinderlehrer, F.-H. Lin, 1988).
   Steps 2 and 3 use the mechanism of Steps 2 and 3 in the proof of Theorem 1 of `paper/density-zero-spectrum`.
3. (Corollary 3; also the header.) "With a weaker hypothesis" is only formally true: Corollary 3 is equivalent to Theorem 1
   of `paper/density-zero-spectrum`. As Q = −Q, one gets λ(x)+λ(−x) = 2λ_0, hence Q ⊂ (Λ−λ_0)+[−W′,W′] with
   W′ = W−|λ_0|, and Λ′ = Λ−λ_0 contains 0, so Λ′∪(Λ′+Λ′) = Λ′+Λ′ is 4W-separated. New is only the short proof.
4. (Section 3.) "With offsets λ+λ′−λ″ that are not bounded" is wrong as written: in Λ+[−W,W] the offsets of the relations
   between components are at most 4W. Correct: by Corollary 3, for every V > 0 and every Λ_0 with spec 1_S ⊂ Λ_0+[−V,V]
   there are two distinct elements of Λ_0+Λ_0 at distance at most 4V; by Theorem 2, for every α ≠ id as in (2.1) the
   deviation x−α(x) has infinite energy, so it is unbounded.
5. (Remark 4.) The hypotheses are incomplete, since ∫F = 0 is possible. Complete: F ∈ L²(ℝ) has values in a finite set
   D ∋ 0, |D| = m; α is measurable on Q_0 = {F̂ ≠ 0}∪{0}, α(0) = 0, and Σ_{i≤m}α(x_i) = Σ_{i≤m}α(x_i′) whenever
   x_i, x_i′ ∈ Q_0 have equal sums. Proofs: `audit_hostile_A2.md`, F5, and (for ∫F ≠ 0) `blind_reconstruction_A2.md`, 2.1(6).
6. (Small additions.) In Corollary 3, α is constant on each of the disjoint intervals λ+[−W,W], hence measurable. In
   Theorem 1, (b) also restricts the set {N : B_N ≠ 0}; it is used only for the convergence in L², uniformly in k.
7. (Improvements.) In Theorem 2 the conclusion holds for every x ∈ Q, and liminf_{r→0} v(r)/|r| = 0 is enough in place of
   (2.2). In Corollary 3 "at least 4W" is enough. In Theorem 1 the set {0,1} can be replaced by any fixed finite set.
