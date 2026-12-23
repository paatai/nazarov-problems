Curated by Paata Ivanisvili

# Calculus of the Bang degree and its behaviour under real-analytic changes of variables (problems N144 and N145)

Target `bang-degree-2`, constructor A. Work started 22:55 PT, main version complete 23:12 PT, Monday 21 December 2026. The claims were formulated by a colleague (21 December, 22:00 PT); this file contains complete proofs of all of them, and some stronger or additional statements, marked (+).
Source: F. Nazarov, M. Sodin, A. Volberg, *Lower bounds for quasianalytic functions, I. How to control smooth functions?*, Math. Scand. 95 (2004), 59–79, arXiv:math/0208233 = [NSV] (numbers of the arXiv version).

**STATUS: all claims of `blind_statements_A.md` are PROVED (Theorems 1–11).**
*N144.* The source asks for estimates of the Bang degree of linear combinations, products, quotients and derivatives. There is now a rule for each of the four operations: products in every regular class, with the Bang degree exactly as defined in the source (Theorem 4); quotients in every class that is closed under division
(Theorem 5; for the other classes no rule of this kind is possible); derivatives in both directions (Theorem 6); linear combinations in terms of the Wronskian (Theorem 11). The examples on the sheet show that the additional data (lower bound of the denominator, oscillation, Wronskian) are necessary.
*N145.* A linear bound n_{f∘φ} ≤ C n_f + C' holds for algebra weights if and only if A(j)/j is bounded (Theorem 7). For general log-convex weights this equivalence is false for every φ (Theorem 10), but there is never a linear bound if A(j)/j is unbounded and stays above a constant C_1(φ) (Theorem 9).
Not claimed: that N ≤ n_f ([NSV], Theorem A) fails or holds for an interior maximum; a criterion for all log-convex weights in N145; good constants.

---

## 1. Definitions and claims

- ‖·‖ is the sup norm on [0,1]. A: {1,2,…} → (0,∞) is nondecreasing, M_0 = 1, M_j = A(1)⋯A(j). C_A is the set of real f ∈ C^∞[0,1] with ‖f^{(j)}‖ ≤ M_j for all j ≥ 0.
- S_A(l,N) = Σ_{l<j≤N}1/A(j) (j integer, l ≥ 0 real, N ≥ 0 integer; empty sum 0). For θ > 0, 0 < ε ≤ 1, N_A^{(θ)}(ε) is the largest integer N ≥ 0 with S_A(log(1/ε),N) < θ (+∞ if there is none), N_A = N_A^{(e)}.
- Bang degree of f ∈ C_A, f ≢ 0: n_f = N_A(‖f‖). A is *quasianalytic* if Σ1/A(j) = ∞. A is *regular with constant g ≥ 0* if A(j) ≤ (j/i)^gA(i) for 1 ≤ i ≤ j. C_{λA} is the class with the weight λA (M_j replaced by λ^jM_j); the Bang degree in it is n^{(λA)}_h = N_A^{(λe)}(‖h‖).
- φ is a real-analytic diffeomorphism of [0,1] onto itself, κ = max|φ'|; κ > 1 unless φ is x or 1−x. A nondecreasing A' with products M'_j is *admissible* for (A,φ) if f∘φ ∈ C_{A'} for all f ∈ C_A. *Linear bound* for (A,φ,A'): N_{A'}(ε) ≤ C N_A(ε)+C' for all ε ∈ (0,1].

**Elementary remarks.** (R1) S_A(l,N) depends only on [l] (the integer part) and N, and is nonincreasing in l. So N_A^{(θ)}(ε) is nonincreasing in ε. (R2) S_A(l,[l]) = 0, hence n_f ≥ [log(1/‖f‖)] > log(1/‖f‖)−1, i.e. ‖f‖ > e^{−(n_f+1)}. (R3) M_iM_j ≤ M_{i+j}, and M_j^{1/j} is nondecreasing and ≤ A(j), because A is nondecreasing.
(R4) If n_f is finite, then S_A(log(1/‖f‖),n_f+1) ≥ e. (R5) The constants f ≡ ε, 0 < ε ≤ 1, are in C_A; so a linear bound is equivalent to n_{f∘φ} ≤ Cn_f+C' for all f ∈ C_A, f ≢ 0, with n_{f∘φ} computed in C_{A'}.

### Part I (N144)

**Theorem 1 (flat points).** Let N ≥ 1, f ∈ C_A, y ∈ [0,1], f^{(j)}(y) = 0 for 0 ≤ j < N, h_i = (1/e)Σ_{i<j≤N}1/A(j). Then for k = 1,…,N: |f(x)| ≤ e^{−k} for all x ∈ [0,1] with |x−y| ≤ h_{k−1}. The conclusion remains true if the hypothesis f^{(j)}(y) = 0 (0 ≤ j < N) is replaced by:
A(j+1) ≤ LA(j) for 1 ≤ j ≤ N, L ≥ 1, and |f^{(j)}(y)| ≤ (6L)^{−1}e^{j−N}M_j for 0 ≤ j ≤ N.

**Theorem 2 (zeros).** Let f ∈ C_A, f ≢ 0, l = log(1/‖f‖), |f(x_0)| = ‖f‖, d = min(x_0,1−x_0), and let f have N < ∞ zeros in [0,1], counted with multiplicity. (a) S_A(l,N) < (1+d)e; in particular N ≤ n_f if |f| attains its maximum at 0 or at 1. (b) The multiplicity of each zero is at most n_f. (c) N ≤ n_f+[l] ≤ 2n_f.

**Theorem 3 (Remez inequality).** For every g ≥ 0 there is C = C(g) such that for every A that is regular with constant g, every f ∈ C_A, f ≢ 0, with n_f finite, every interval I ⊂ [0,1] and every measurable E ⊂ I with |E| > 0: ‖f‖_I ≤ (C|I|/|E|)^{2(n_f+C)}‖f‖_E.

**Theorem 4 (products).** For every g ≥ 0 there is C = C(g) such that for A regular with constant g and nonzero f, h ∈ C_A with n_f, n_h finite: fh ∈ C_{2A}, fh ≢ 0 and log(1/‖fh‖) ≤ C(n_f+n_h+1). Hence n^{(2A)}_{fh} ≤ N_A^{(2e)}(e^{−C(n_f+n_h+1)}).

**Theorem 5 (quotients).** Let f, h ∈ C_A, f ≢ 0, |h| ≥ b on [0,1], 0 < b ≤ 1.
(a) Let a_j := A(j)/j be nondecreasing, a_j → ∞, Q_b = 2/b+Σ_{m≥1}(2/b)^{m+1}a_1^m/(a_1a_2⋯a_m) < ∞. Then f/(Q_bh) ∈ C_{2A}, and its Bang degree there is at most N_A^{(2e)}(e^{−(n_f+1)}/Q_b).
(b) Let A(j) = j/r, 0 < r ≤ 1. There is an absolute constant C such that for r' = br/C, bf/(Ch) ∈ C_{A'} with A'(j) = j/r', and its Bang degree there is at most e^{e/r'}(n_f+log(1/b)+C).
(c) The lower bound for |h| cannot be omitted: for A(j) = j, f = 1/2 and h_t = (x²+t²)/4, 0 < t < 1, are in C_A with Bang degrees bounded independently of t, but for every nondecreasing A' such that q_t = (f/h_t)/‖f/h_t‖ is in C_{A'} the Bang degree of q_t in C_{A'} is at least exp(c/t), 0 < t < t_0, with absolute c, t_0 > 0.
(d) (+) *All classes closed under division.* Suppose (M_i/i!)^{1/i} ≤ H(M_k/k!)^{1/k} for 1 ≤ i ≤ k, H ≥ 1. Then bf/(2h) ∈ C_{λA} with λ = 2H/b, and its Bang degree there is at most N_A^{(λe)}((b/2)e^{−(n_f+1)}). For an arbitrary A the same holds with H = 1 and A replaced by A^↑(j) = j max_{i≤j}A(i)/i in the class C_{λA^↑} (n_f computed in C_A).

**Theorem 6 (derivatives).** (a) Let f ∈ C_A, f' ≢ 0, and let n be the Bang degree of f'/A(1) in the class of the shifted weight A(·+1), n finite. Then n_f ≤ N_A(e^{−l}), l = max{0, 2(n+1)+log(4A(2)/A(1)), n+1+log(8/A(1))}.
(b) (+) Let f ∈ C_A be nonconstant and ω = max f−min f. Then the Bang degree of f'/A(1) in the class of the weight A(·+1) is at most N_A(e^{−l})−1 with l = 1+log^+A(1)+log^+(1/ω). (If f has a zero in [0,1], then ω ≥ ‖f‖ and log(1/ω) < n_f+1.)

**Theorem 11 (linear combinations) (+).** Let m ≥ 2, f_1,…,f_m ∈ C_A, and let W = det(f_i^{(j−1)})_{1≤i,j≤m} be their Wronskian, ‖W‖ > 0. There are constants C, c > 0 depending only on m and A(1),…,A(m) such that for all real c_1,…,c_m with Σ|c_i| = 1 the function g = Σc_if_i is in C_A and

  log(1/‖g‖) ≤ 2^{m−1}(log^+(1/‖W‖)+C), hence n_g ≤ N_A(exp(−2^{m−1}(log^+(1/‖W‖)+C))).

So min{‖Σc_if_i‖ : Σ|c_i| = 1} ≥ c min(1,‖W‖)^{2^{m−1}}. Conversely, ‖W‖ ≤ C(min{‖Σc_if_i‖ : Σ|c_i| = 1})^{2^{1−m}}.

### Part II (N145). φ is not x and not 1−x.

**Theorem 7 (algebra weights).** Let A be quasianalytic and M_{i+j}/(i+j)! ≥ (M_i/i!)(M_j/j!) for all i, j ≥ 0. Then the following are equivalent: some admissible A' has a linear bound; sup_jA(j)/j < ∞; sup_k(M_k/k!)^{1/k} < ∞.

**Theorem 8 (a lower bound for every weight).** Let M = (M_j) be any sequence of positive numbers and φ a C^∞ diffeomorphism of [0,1], not x or 1−x, κ = max|φ'|. For every 0 < q < κ and every C there is j ≥ 0 with
sup{‖(f∘φ)^{(j)}‖ : f ∈ C^∞[0,1], ‖f^{(i)}‖ ≤ M_i for all i} > Cq^jM_j.
(+) If M_j = A(1)⋯A(j) with A nondecreasing, this supremum is at least (κ/e)^jM_j for every j ≥ 0.

**Theorem 9 (large weights).** (a) For every φ there is C_1 = C_1(φ) such that: if A is quasianalytic, A(j) ≥ C_1j for all large j and sup_jA(j)/j = ∞, then no admissible A' has a linear bound.
(b) (+) If A is quasianalytic, A(j) ≥ cj for all large j with some c > 0, sup_jA(j)/j = ∞, and κ > e+1/c, then no admissible A' has a linear bound.

**Theorem 10 (no dichotomy for general log-convex weights).** (a) (+) For every φ there is a quasianalytic A with sup_k(M_k/k!)^{1/k} = ∞ (so sup_jA(j)/j = ∞) for which some admissible A' has a linear bound.
(b) There are φ (not x, 1−x) and a quasianalytic A with sup_k(M_k/k!)^{1/k} = ∞ and 0 < liminf_jA(j)/j < ∞ for which some admissible A' has a linear bound. One can take φ(x) = x+x(1−x)/10.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemma 1 (recursion lemma), Theorem 1, Lemma 2 (path version), Theorem 2 | [proved]; the recursion was also tested numerically (Section 9) |
| Theorems 3, 4 | [proved]; the argument is that of [NSV], Section 4, with Theorem 1 in place of [NSV], Corollary 2.3. External input: V. A. Markov's inequality at the centre |
| Theorem 5 (a)–(d), Theorem 6 (a), (b), Theorem 11 | [proved], elementary |
| Theorems 7, 8 | [proved]; external input: Fekete's lemma |
| Lemma 6 (lower bound for compositions), Lemma 7 (window lemma), Theorem 9 | [proved]; external input: Jensen's formula for polynomials |
| Theorem 10 (a), (b) | [proved] |

---

## 3. Flat points and zeros

**Lemma 1 (recursion lemma).** Let N ≥ 1, let A(1) ≤ … ≤ A(N) be positive, h_i = (1/e)Σ_{i<j≤N}1/A(j) (0 ≤ i ≤ N), and let φ_0,…,φ_N: [0,h_0] → [0,1] be nondecreasing functions with

  φ_j(h') ≤ φ_j(h)+A(j+1)∫_h^{h'}φ_{j+1}(v)dv, 0 ≤ h ≤ h' ≤ h_0, 0 ≤ j < N.  (3.1)

(i) If φ_j(0) = 0 for 0 ≤ j < N, then φ_0(h_{k−1}) ≤ e^{−k} for k = 1,…,N.
(ii) The same conclusion holds if there are A(N+1) ≥ A(N) and L ≥ 1 with A(j+1) ≤ LA(j) for 1 ≤ j ≤ N, φ_N(h) ≤ φ_N(0)+A(N+1)h, and φ_j(0) ≤ δe^{j−N} for 0 ≤ j ≤ N, where δ = 1/(6L).

*Proof.* We have 0 = h_N < h_{N−1} < … < h_0. For 0 ≤ j ≤ N−1 define Ψ_j on [0,h_j] by

  Ψ_j(h) = exp(−(i−j)+eA(i)(h−h_i)) for h_i ≤ h ≤ h_{i−1}, j+1 ≤ i ≤ N.

As h_{i−1}−h_i = 1/(eA(i)), Ψ_j is continuous, Ψ_j(h_i) = e^{−(i−j)} for j ≤ i ≤ N, and Ψ_j = e^{−1}Ψ_{j+1} on [0,h_{j+1}] if j ≤ N−2. We prove by downward induction on j

  φ_j ≤ e^{−1}Ψ_j on [0,h_j], j = N−1,…,0.  (3.2)

For j = 0 this gives φ_0(h_{k−1}) ≤ e^{−1}e^{−(k−1)} = e^{−k}, the assertion.

*Start, j = N−1.* Let h = x/(eA(N)), 0 ≤ x ≤ 1; then e^{−1}Ψ_{N−1}(h) = e^{x−2}. In case (i) φ_{N−1}(h) ≤ A(N)h = x/e ≤ e^{x−2}, because x ≤ e^{x−1}. In case (ii), φ_N(v) ≤ min(1,δ+LA(N)v), so

  φ_{N−1}(h) ≤ δ/e+(1/e)∫_0^xmin(1,δ+Lv/e)dv = e^{−1}[δ+x−D(x)], D(x) = ∫_0^x(1−min(1,δ+Lv/e))dv,

and we need δ ≤ (e^{x−1}−x)+D(x). Note e^{x−1}−x ≥ 0 and D ≥ 0. The integrand of D is nonincreasing, so D is concave, D(0) = 0 and D(x) ≥ xD(1). *Claim:* D(1) ≥ 5δ/2. Let v_0 = (1−δ)e/L be the zero of 1−δ−Lv/e. If v_0 ≤ 1, then D(1) = (1−δ)v_0/2 = (1−δ)²e/(2L) ≥ (25/36)(e/2)/L > 0.9/L > 5δ/2.
If v_0 > 1, then L/e < 1−δ and D(1) = 1−δ−L/(2e) > (1−δ)/2 ≥ 5/12 = (5/2)(1/6) ≥ 5δ/2. So D(x) ≥ δ for x ≥ 2/5. For x ≤ 2/5, D(x) ≥ 5δx/2, and since e^{x−1}−x is decreasing on [0,1]: for x ≤ 1/3, e^{x−1}−x ≥ e^{−2/3}−1/3 > 0.18 > 1/6 ≥ δ; for 1/3 ≤ x ≤ 2/5, (e^{x−1}−x)+D(x) ≥ e^{−3/5}−2/5+5δ/6 > 0.14+5δ/6 ≥ δ. So (3.2) holds for j = N−1.

*Step from j+1 to j, 0 ≤ j ≤ N−2.* Let r = A(j+1)/A(j+2) ∈ (0,1].
(α) On [0,h_{j+1}]. For h_i ≤ h ≤ h_{i−1}, i ≥ j+2, (e^{−1}Ψ_j)' = A(i)Ψ_j = A(i)e^{−1}Ψ_{j+1} ≥ A(j+2)e^{−1}Ψ_{j+1} ≥ A(j+2)φ_{j+1}. So A(j+1)φ_{j+1} ≤ r(e^{−1}Ψ_j)', and (3.1) with h = 0 gives

  φ_j(h) ≤ φ_j(0)+re^{−1}(Ψ_j(h)−Ψ_j(0)), Ψ_j(0) = e^{−(N−j)}.

In case (i) φ_j(0) = 0; in case (ii) φ_j(0) ≤ e^{j−N}/(6L) ≤ e^{j−N}r/6 ≤ re^{−1}Ψ_j(0), because r ≥ 1/L. In both cases φ_j ≤ re^{−1}Ψ_j ≤ e^{−1}Ψ_j on [0,h_{j+1}], and φ_j(h_{j+1}) ≤ re^{−2}.
(β) On [h_{j+1},h_j]. Let h = h_{j+1}+x/(eA(j+1)), 0 ≤ x ≤ 1; then e^{−1}Ψ_j(h) = e^{x−2}. By the induction hypothesis φ_{j+1}(h_{j+1}) ≤ e^{−1}Ψ_{j+1}(h_{j+1}) = e^{−1}, and by (3.1) for j+1 and φ_{j+2} ≤ 1, φ_{j+1}(h_{j+1}+v/(eA(j+1))) ≤ e^{−1}+A(j+2)v/(eA(j+1)) = e^{−1}(1+v/r); also φ_{j+1} ≤ 1. By (3.1)

  φ_j(h) ≤ re^{−2}+(1/e)∫_0^xe^{−1}min(e,1+v/r)dv = e^{−2}G(r,x), G(r,x) = r+∫_0^xmin(e,1+v/r)dv.

*Claim:* G(r,x) ≤ e^x for 0 < r ≤ 1, 0 ≤ x ≤ 1. If x ≥ (e−1)r, then ∫_0^x = (e−1)r+(e−1)²r/2+e(x−(e−1)r) = ex−(e−1)²r/2, so G = ex−((e−1)²/2−1)r ≤ ex ≤ e^x, since (e−1)²/2 > 1. If x ≤ (e−1)r, then G = r+x+x²/(2r) is a convex function of r on [x/(e−1),1] (for x > 0; the case x = 0 is trivial). At r = x/(e−1) it is at most ex ≤ e^x by the first case,
at r = 1 it is 1+x+x²/2 ≤ e^x. So φ_j(h) ≤ e^{x−2} = e^{−1}Ψ_j(h). ∎

**Proof of Theorem 1.** Put φ_j(h) = sup{|f^{(j)}(x)|/M_j : x ∈ [0,1], |x−y| ≤ h}, 0 ≤ j ≤ N. These functions are nondecreasing with values in [0,1]. If h < |x−y| ≤ h', let x' be the point between y and x with |x'−y| = h; then |f^{(j)}(x)| ≤ |f^{(j)}(x')|+∫|f^{(j+1)}| over the segment from x' to x, and at the point of this segment at distance v from y, |f^{(j+1)}| ≤ M_{j+1}φ_{j+1}(v). This is (3.1), for h_0
replaced by any number. In the same way φ_N(h) ≤ φ_N(0)+A(N+1)h. Now φ_j(0) = |f^{(j)}(y)|/M_j, and Lemma 1 applies. ∎

**Lemma 2 (path version).** Let N ≥ 1, f ∈ C_A, H ≥ 0, let γ: [0,H] → [0,1] be piecewise linear with |γ'| = 1, and let 0 ≤ τ_{N−1} ≤ τ_{N−2} ≤ … ≤ τ_0 ≤ H with f^{(j)}(γ(τ_j)) = 0 for 0 ≤ j < N. If 1 ≤ k ≤ N and H ≤ h_{k−1} = (1/e)Σ_{k−1<j≤N}1/A(j), then |f(γ(H))| ≤ e^{−k}.

*Proof.* We may assume H > 0. For 0 ≤ j < N let φ_j(h) = sup{|f^{(j)}(γ(u))|/M_j : τ_j ≤ u ≤ h} for τ_j ≤ h ≤ H, φ_j(h) = 0 for h < τ_j, and φ_N = 1. For h > H put φ_j(h) = φ_j(H). These functions are nondecreasing with values in [0,1], and φ_j(0) = 0 for j < N (if τ_j = 0, then φ_j(0) = |f^{(j)}(γ(0))|/M_j = 0). To prove (3.1) let h < h' ≤ H and
τ_j ≤ h' (otherwise φ_j(h') = 0). For u ∈ [τ_j,h'] with u > h let u_0 = max(h,τ_j). Then |f^{(j)}(γ(u_0))| ≤ M_jφ_j(h) (for u_0 = τ_j > h both sides are 0) and |f^{(j)}(γ(u))| ≤ |f^{(j)}(γ(u_0))|+∫_{u_0}^u|f^{(j+1)}(γ(v))|dv. For v ≥ u_0 ≥ τ_j ≥ τ_{j+1} the integrand is at most M_{j+1}φ_{j+1}(v) (for j = N−1 trivially, φ_N = 1). This gives (3.1). By Lemma 1 (i),
|f(γ(H))| ≤ φ_0(H) ≤ φ_0(h_{k−1}) ≤ e^{−k}. (If H > h_0, then H ≤ h_{k−1} is impossible.) ∎

**Rolle's theorem in the form used below.** Let f have (at least) n ≥ 1 zeros ξ_1 ≤ … ≤ ξ_n in an interval J, counted with multiplicity. Then f^{(j)}, 0 ≤ j < n, has zeros ξ_1^{(j)} ≤ … ≤ ξ_{n−j}^{(j)} in J with ξ_i^{(0)} = ξ_i and ξ_i^{(j)} ≤ ξ_i^{(j+1)} ≤ ξ_{i+1}^{(j)}. In particular the points ξ_1^{(j)}, j = 0,…,n−1, form a nondecreasing sequence starting at ξ_1,
and the points ξ_{n−j}^{(j)}, j = 0,…,n−1, form a nonincreasing sequence starting at ξ_n; the j-th point is a zero of f^{(j)}.

**Proof of Theorem 2.** Let K = [l]. So e^{−(K+1)} < e^{−l} = |f(x_0)| ≤ e^{−K}, and S_A(l,N) = Σ_{K<j≤N}1/A(j). If N ≤ K, then S_A(l,N) = 0 and (a) is trivial. Suppose that N ≥ K+1 and that there is a path of length H from x_0 which meets successively a zero of f, a zero of f', …, a zero of f^{(N−1)} (in this order, coincidences allowed), and ends at the last one. Run backwards it satisfies the
hypotheses of Lemma 2. If H ≤ h_K = (1/e)S_A(l,N), then Lemma 2 with k = K+1 gives |f(x_0)| ≤ e^{−(K+1)}, a contradiction. So

  *if there is such a path of length H, then S_A(l,N) < eH*  (N ≥ K+1).  (3.3)

(b) If y is a zero of multiplicity ≥ N, take the segment from x_0 to y. So S_A(l,N) < e|x_0−y| ≤ e (also if N ≤ K), and N ≤ n_f by the definition of n_f (if f had a zero of infinite order, this would hold for all N and n_f = ∞).

(a) By the reflection x → 1−x we may assume d = 1−x_0. As f(x_0) ≠ 0, let f have N_1 zeros in [0,x_0) and N_2 in (x_0,1], N_1+N_2 = N. If N_2 ≥ 1, let P_0 ≤ … ≤ P_{N_2−1} be points of (x_0,1] with f^{(j)}(P_j) = 0 (Rolle, zeros of f in (x_0,1]). If N_1 ≥ 1, apply Rolle's theorem to all N zeros in [0,1]: f^{(N_2)} has at least N_1 zeros in [0,1], and from
these we get points Z_0 ≥ Z_1 ≥ … ≥ Z_{N_1−1} in [0,1] with f^{(N_2+i)}(Z_i) = 0. Let R be the largest of the numbers x_0, P_{N_2−1} (if N_2 ≥ 1), Z_0 (if N_1 ≥ 1). The path goes from x_0 to the right up to R and then, if N_1 ≥ 1, to the left down to Z_{N_1−1}. It meets P_0,…,P_{N_2−1} on the way to the right, then (at the turning point or later) Z_0, …, Z_{N_1−1}. If N_1 = 0 we stop at P_{N_2−1}.
Its length is at most (1−x_0)+1 = 1+d. If N ≥ K+1, (3.3) gives (a). If d = 0, then S_A(l,N) < e and N ≤ n_f.

(c) Paths that stay on one side of x_0 give, as in (a), S_A(l,N_1) < e x_0 if N_1 ≥ 1 and S_A(l,N_2) < e(1−x_0) if N_2 ≥ 1 (lengths ≤ x_0 and ≤ 1−x_0; for N_i ≤ K the left side is 0 and the inequality holds because N_i ≥ 1 implies that this side has positive length). So N_1, N_2 ≤ n_f, and S_A(l,N_1)+S_A(l,N_2) < e. If N_2 ≤ K, then N ≤ n_f+K; similarly if N_1 ≤ K. If N_1, N_2 > K, then, since A is nondecreasing,

  S_A(l,N−K) = Σ_{K<j≤N_1}1/A(j)+Σ_{N_1<j≤N_1+(N_2−K)}1/A(j) ≤ Σ_{K<j≤N_1}1/A(j)+Σ_{K<j≤N_2}1/A(j) < e,

so N−K ≤ n_f. Finally K ≤ n_f by (R2). ∎

*Remark.* The proof of [NSV], Theorem A, is complete if |f| (or the function B_f used there) attains its maximum at an endpoint and l is an integer. In general its last inequality replaces Σ_{K<j≤N_2} (N_2−K terms) by Σ_{N_1<j≤N_1+N_2} (N_2 terms). Theorem 2 is what I can prove in general; with the endpoint condition it is exactly the statement of the source, with n_f as defined there.

---

## 4. The Remez inequality and products

**Lemma 3 (well-spaced points; [NSV], (4.1)).** Let I be an interval, E ⊂ I measurable, |E| > 0, n ≥ 1, f ∈ C^{n+1}(I), |f^{(n+1)}| ≤ (n+1)!μ on I. Then ‖f‖_I ≤ (2e|I|/|E|)^n‖f‖_E+μ|I|^{n+1}.

*Proof.* We may assume that E is compact (replace E by compact subsets of measure tending to |E|). Let F(x) = |E∩(−∞,x]| and x_i = min{x ∈ E : F(x) ≥ (i−1)|E|/n}, i = 1,…,n+1; as F is continuous and is constant on the components of the complement of E, F(x_i) = (i−1)|E|/n, so x_{i+1}−x_i ≥ F(x_{i+1})−F(x_i) = |E|/n. Let Q(x) = ∏(x−x_i). By Lagrange interpolation, for x ∈ I,
f(x) = Σ_if(x_i)Q(x)/(Q'(x_i)(x−x_i))+f^{(n+1)}(ξ)Q(x)/(n+1)!. Here |Q(x)| ≤ |I|^{n+1}, |Q(x)/(x−x_i)| ≤ |I|^n, |Q'(x_i)| ≥ (i−1)!(n+1−i)!(|E|/n)^n, and Σ_i1/((i−1)!(n+1−i)!) = 2^n/n!. As n^n/n! ≤ e^n, Σ1/|Q'(x_i)| ≤ (2e/|E|)^n. ∎

**Proof of Theorem 3.** Let n = n_f, l = log(1/‖f‖), L = 2^g ≥ 1; then A(j+1) ≤ ((j+1)/j)^gA(j) ≤ LA(j).

*Step 1.* *For every y ∈ [0,1] there is j ∈ {0,…,n+1} with |f^{(j)}(y)| > (6L)^{−1}e^{j−(n+1)}M_j.* Otherwise the second part of Theorem 1 applies with N = n+1. By (R2) k := [l]+1 ≤ n+1 = N, and by (R4) h_{k−1} = (1/e)S_A(l,n+1) ≥ 1. So |f| ≤ e^{−([l]+1)} < e^{−l} on [0,1], a contradiction.
Let p = n+1+⌈log(6L)⌉ (≥ 3) and μ_k = M_k/k!. Then for every y ∈ [0,1] there is k ∈ {0,…,p} with

  |f^{(k)}(y)| > e^{k−p}M_k.  (4.1)

*Step 2 (short intervals).* Let g_1 = max(g−1,0), σ = 4+g_1. Call I short if μ_{2p}|I|^{2p} ≤ e^{−2pσ}. *Claim 1: if I is short, then μ_{2p}|I|^{2p} ≤ e^{−4p}μ_k|I|^k for 0 ≤ k ≤ p.* Since |I| ≤ e^{−σ}μ_{2p}^{−1/(2p)}, μ_{2p}|I|^{2p−k} ≤ e^{−σ(2p−k)}μ_{2p}^{k/(2p)}. It remains to show μ_{2p}^{k/(2p)} ≤ e^{g_1(2p−k)}μ_k; then
μ_{2p}|I|^{2p−k} ≤ e^{−4(2p−k)}μ_k ≤ e^{−4p}μ_k. For k = 0 this is trivial. Let k ≥ 1 and a_j = A(j)/j, so μ_k = a_1⋯a_k, and a_j ≤ (j/i)^{g−1}a_i ≤ (j/i)^{g_1}a_i for i ≤ j. Then

  log(μ_{2p}^{k/(2p)}/μ_k) = (k/2p)Σ_{j≤2p}log a_j−Σ_{i≤k}log a_i = (k(2p−k)/(2p))[mean_{k<j≤2p}log a_j−mean_{i≤k}log a_i] ≤ (k(2p−k)/(2p))g_1[log(2p)−(1/k)log k!] ≤ (2p−k)g_1·(k/2p)(1+log(2p/k)) ≤ (2p−k)g_1,

because k! ≥ (k/e)^k and t(1+log(1/t)) ≤ 1 for 0 < t ≤ 1.

*Claim 2: if I is short, then X := μ_{2p}|I|^{2p} ≤ ½‖f‖_I.* Let c be the centre of I and P the Taylor polynomial of f at c of degree 2p−1. Then ‖P‖_I ≤ ‖f‖_I+μ_{2p}(|I|/2)^{2p} = ‖f‖_I+4^{−p}X. V. A. Markov's inequality at the centre, |P^{(k)}(c)| ≤ (2/|I|)^k(2p−1)^k‖P‖_I, holds for 0 ≤ k ≤ 2p−1. Take k ≤ p from (4.1) with y = c; as f^{(k)}(c) = P^{(k)}(c),

  e^{k−p}k!μ_k < (2/|I|)^k(2p)^k(‖f‖_I+4^{−p}X), so μ_k|I|^k ≤ 2^ke^p((2p/e)^k/k!)(‖f‖_I+4^{−p}X) ≤ exp(p(log 2+1+2/e))(‖f‖_I+X/4).

By Claim 1 X ≤ e^{−4p}μ_k|I|^k ≤ e^{−1.5p}(‖f‖_I+X/4) (log 2+1+2/e−4 < −1.5), and since e^{−1.5} < 0.23, X ≤ 0.23(‖f‖_I+X/4), so X < ½‖f‖_I.

By Lemma 3 with n = 2p−1 and Claim 2, for short I: ‖f‖_I ≤ (2e|I|/|E|)^{2p−1}‖f‖_E+½‖f‖_I, hence

  ‖f‖_I ≤ 2(2e|I|/|E|)^{2p−1}‖f‖_E ≤ (2e|I|/|E|)^{2p}‖f‖_E.  (4.2)

*Step 3 (all intervals).* Let I not be short. Halve I repeatedly, each time keeping a half in which the density of E is not smaller; let I_1 be the first short interval obtained. Then |E∩I_1|/|I_1| ≥ |E|/|I|, and the parent of I_1 is not short: μ_{2p}(2|I_1|)^{2p} > e^{−2pσ}. By Claim 2 and (4.2) for I_1,

  1 < (2e^σ)^{2p}μ_{2p}|I_1|^{2p} ≤ (2e^σ)^{2p}‖f‖_{I_1} ≤ (2e^σ)^{2p}(2e|I_1|/|E∩I_1|)^{2p}‖f‖_E ≤ (4e^{σ+1}|I|/|E|)^{2p}‖f‖_E,

and ‖f‖_I ≤ 1. In both cases ‖f‖_I ≤ (4e^{σ+1}|I|/|E|)^{2p}‖f‖_E, and p ≤ n_f+2+log 6+g log 2. This is the assertion with C = max{4e^{5+g}, 4+g}. ∎

*Remark on V. A. Markov's inequality.* For a polynomial S of degree ≤ D with |S| ≤ 1 on [−1,1], |S^{(k)}(0)| ≤ max(|T_D^{(k)}(0)|,|T_{D−1}^{(k)}(0)|) ≤ D^k; the last inequality follows from (1−x²)T_D''−xT_D'+D²T_D = 0, which gives T_D^{(k+2)}(0) = (k²−D²)T_D^{(k)}(0), and |T_D(0)| ≤ 1, |T_D'(0)| ≤ D.

**Proof of Theorem 4.** Leibniz' rule and (R3) give |(fh)^{(j)}| ≤ Σ_ibinom(j,i)M_iM_{j−i} ≤ 2^jM_j, so fh ∈ C_{2A}. Let C_3 = C(g) ≥ 1 be the constant of Theorem 3, τ_f = (4C_3)^{−2(n_f+C_3)}, E_f = {x ∈ [0,1] : |f(x)| ≤ τ_f‖f‖}. If |E_f| ≥ 1/3, Theorem 3 with I = [0,1] gives ‖f‖ ≤ (3C_3)^{2(n_f+C_3)}τ_f‖f‖ < ‖f‖, a contradiction. So |E_f| < 1/3, and also |E_h| < 1/3.
There is x ∉ E_f∪E_h, and ‖fh‖ ≥ |f(x)h(x)| > τ_fτ_h‖f‖‖h‖. With (R2), log(1/‖fh‖) ≤ 2(n_f+n_h+2C_3)log(4C_3)+n_f+n_h+2 ≤ C(n_f+n_h+1). The last assertion follows from n^{(2A)}_{fh} = N_A^{(2e)}(‖fh‖) and (R1). ∎

---

## 5. Quotients, derivatives, linear combinations

**Lemma 4.** Let h ∈ C^∞[0,1], |h| ≥ b > 0, ‖h^{(i)}‖ ≤ i!μ_i for i ≥ 1. Then for k ≥ 1: ‖(1/h)^{(k)}‖/k! ≤ Σ_{m=1}^kb^{−m−1}Σ_{l_1+…+l_m = k, l_i ≥ 1}μ_{l_1}⋯μ_{l_m}. The inner sum has binom(k−1,m−1) terms.

*Proof.* Fix x and let h_l = h^{(l)}(x)/l!. As formal power series in t, 1/(h_0+Σ_{l≥1}h_lt^l) = Σ_{m≥0}(−1)^mh_0^{−m−1}(Σ_{l≥1}h_lt^l)^m, and the coefficient of t^k on the left is (1/h)^{(k)}(x)/k!. ∎

**Proof of Theorem 5.** Let μ_k = M_k/k!. In all parts ‖f/h‖ ≥ ‖f‖ > e^{−(n_f+1)}, because |h| ≤ 1; also b ≤ 1.

(a) Now μ_k = a_1⋯a_k, a nondecreasing. *Claim: for l_i ≥ 1, l_1+…+l_m = k, μ_{l_1}⋯μ_{l_m} ≤ μ_ka_1^m/(a_1⋯a_m).* The left side is a_1^m times the product of the k−m numbers a_r, 2 ≤ r ≤ l_i, 1 ≤ i ≤ m. Let r_1 ≤ r_2 ≤ … ≤ r_{k−m} be these indices in increasing order. If r_s = r, then r ≤ l_i for some i, and the indices 2,…,r−1 of the same block are smaller than r, so s−1 ≥ r−2, that is r_s ≤ s+1 ≤ s+m.
So the product is at most a_{m+1}⋯a_k = μ_k/(a_1⋯a_m). ∎(Claim) As μ_iμ_{k−i} ≤ μ_k, Lemma 4 and Leibniz' rule give, with W = Σ_{m≥1}b^{−m−1}a_1^m/(a_1⋯a_m),

  ‖(f/h)^{(k)}‖/k! ≤ μ_k/b+Σ_{i<k}μ_iμ_{k−i}2^{k−i−1}W ≤ μ_k(1/b+2^kW) ≤ 2^kμ_kQ_b (k ≥ 0).

So f/(Q_bh) ∈ C_{2A}. Its norm is at least e^{−(n_f+1)}/Q_b; use (R1). (The series converges because a_m → ∞.)

(d) Let μ_i^{1/i} ≤ Hμ_k^{1/k} for 1 ≤ i ≤ k. If l_1+…+l_m = k' ≤ k and i = k−k', then μ_iμ_{l_1}⋯μ_{l_m} ≤ (Hμ_k^{1/k})^{i+l_1+…+l_m} = H^kμ_k. By Lemma 4 and Leibniz' rule, for k ≥ 1,

  ‖(f/h)^{(k)}‖/k! ≤ H^kμ_k[1/b+Σ_{k'=1}^kΣ_{m=1}^{k'}b^{−m−1}binom(k'−1,m−1)] = H^kμ_k[1/b+Σ_{k'=1}^kb^{−2}(1+1/b)^{k'−1}] ≤ H^kμ_k(1/b)Σ_{k'=0}^k(2/b)^{k'} ≤ (2/b)(2H/b)^kμ_k,

since b^{−2}(1+1/b)^{k'−1} ≤ b^{−1}(2/b)^{k'} and Σ_{k'≤k}(2/b)^{k'} ≤ (2/b)^k/(1−b/2) ≤ 2(2/b)^k. For k = 0, |f/h| ≤ 1/b. So bf/(2h) ∈ C_{λA}, λ = 2H/b, and its norm is at least (b/2)e^{−(n_f+1)}. For arbitrary A, A^↑ is nondecreasing, A ≤ A^↑, so f, h ∈ C_{A^↑}, and A^↑(j)/j is nondecreasing, so (∏_{i≤k}A^↑(i)/i)^{1/k} is nondecreasing in k and the first part applies with H = 1.

(b) This is (d) with H = 1 and λA(j) = 2j/(br); if C ≥ 2, then bf/(Ch) ∈ C_{A'} for A'(j) = Cj/(br). Let l' = log(1/‖bf/(Ch)‖) ≤ n_f+1+log(1/b)+log C. If S_{A'}(l',N) < e, N > l', then e > r'Σ_{[l']<j≤N}1/j ≥ r'log((N+1)/([l']+1)), so N < e^{e/r'}(l'+1). With C = 4, l'+1 ≤ n_f+log(1/b)+2+log 4 ≤ n_f+log(1/b)+C.

(c) ‖h_t‖ ≤ 1/2, ‖h_t'‖ = 1/2 ≤ M_1, ‖h_t''‖ = 1/2 ≤ M_2 = 2, h_t''' = 0; so h_t, f ∈ C_A, and since ‖h_t‖ ≥ 1/4, ‖f‖ = 1/2, their Bang degrees are at most N_A(1/4), an absolute constant. Here f/h_t = 2/(x²+t²), q_t = t²/(x²+t²) = Σ_k(−1)^k(x/t)^{2k} for |x| < t, so |q_t^{(2k)}(0)| = (2k)!t^{−2k}, and |q_t'(t/√3)| = 3√3/(8t) > 0.6/t. Let q_t ∈ C_{A'}. By (R3), A'(2k) ≥ (M'_{2k})^{1/(2k)} ≥ ((2k)!)^{1/(2k)}/t ≥ 2k/(et);
A'(2k+1) ≥ A'(2k) ≥ (2/3)(2k+1)/(et), k ≥ 1; A'(1) = M'_1 > 0.6/t. So 1/A'(j) ≤ 5t/j for all j ≥ 1 and S_{A'}(0,N) ≤ 5t(1+log N) < e if 1+log N < e/(5t). As ‖q_t‖ = 1, the Bang degree of q_t is at least exp(e/(5t)−1)−1 ≥ exp(1/(4t)) for small t. ∎

*Remark (what is optimal in (d)).* By a theorem of Siddiqi (Proc. Amer. Math. Soc. 109 (1990), 357–367, Theorem 3; for non-quasianalytic classes Rudin 1962, Boman–Hörmander 1962; sufficiency Malliavin 1959) a Carleman class given by a log-convex sequence is closed under division by functions bounded away from 0 if and only if (M_k/k!)^{1/k} is almost increasing, which is the hypothesis of (d).
So for the remaining classes no rule "f/h ∈ const·C_{λA}" exists, and one has to pass to a larger class such as C_{λA^↑}.

**Lemma 5 (Landau's inequality).** Let u ∈ C²[0,1], ‖u''‖ ≤ K, K > 0. Then ‖u‖ ≥ min{‖u'‖²/(4K), ‖u'‖/8}; consequently ‖u'‖ ≤ max{(4K‖u‖)^{1/2}, 8‖u‖}.

*Proof.* Let p = ‖u'‖ = |u'(x_1)|, and let s ∈ (0,1/2]; one of the points x_1±s is in [0,1], and |u(x_1±s)−u(x_1)| ≥ ps−Ks²/2. If p/K ≤ 1/2, take s = p/K: 2‖u‖ ≥ p²/(2K). If p/K > 1/2, take s = 1/2: 2‖u‖ ≥ p/2−K/8 ≥ p/4. ∎

**Proof of Theorem 6.** (a) The products of the shifted weight are A(2)⋯A(j+1) = M_{j+1}/A(1), so f'/A(1) is in its class. By (R2) ‖f'‖ > A(1)e^{−(n+1)}. By Lemma 5 with K = M_2 = A(1)A(2), ‖f‖ ≥ min{A(1)e^{−2(n+1)}/(4A(2)), A(1)e^{−(n+1)}/8} ≥ e^{−l}. Use (R1).
(b) Let l' = log(A(1)/‖f'‖) ≥ 0. For the shifted weight S(l',N) = Σ_{l'<j≤N}1/A(j+1) = S_A(l'+1,N+1), so the Bang degree in question is N_A(e^{−(l'+1)})−1 (note N_A(e^{−(l'+1)}) ≥ 1). By the mean value theorem ‖f'‖ ≥ ω, so l' ≤ log^+A(1)+log^+(1/ω). If f vanishes somewhere, ω ≥ ‖f‖ > e^{−(n_f+1)}. ∎

**Proof of Theorem 11.** g ∈ C_A since Σ|c_i| = 1. Let x_* be a point with |W(x_*)| = ‖W‖ =: w, F_{ij} = f_i^{(j)}(x_*) (1 ≤ i ≤ m, 0 ≤ j ≤ m−1), v_j = g^{(j)}(x_*) = Σ_ic_iF_{ij}, Π = M_0M_1⋯M_{m−1}. By Cramer's rule c_i det F = Σ_jv_jC_{ij} with the cofactors C_{ij}, |C_{ij}| ≤ (m−1)!Π/M_j. Summing over i, w ≤ m!Π Σ_j|v_j|/M_j. So there is j ≤ m−1 with
‖g^{(j)}‖ ≥ |v_j| ≥ wM_j/(m·m!Π). In particular g ≢ 0. Let E_i = log^+(1/‖g^{(i)}‖). Lemma 5 with u = g^{(i)}, K = M_{i+2}, gives E_i ≤ 2E_{i+1}+c_0, c_0 = log 8+max_{2≤i≤m}log^+M_i, for 0 ≤ i < j (‖g^{(i+1)}‖ > 0 for these i, because g^{(j)} ≢ 0). Hence E_0 ≤ 2^jE_j+(2^j−1)c_0 ≤ 2^{m−1}(log^+(1/w)+C). The bound for n_g follows from (R1).
Conversely let Σ|c_i| = 1 and |c_{i_0}| ≥ 1/m. Replacing f_{i_0} by g multiplies W by c_{i_0}, so w ≤ m·m!Π max_j‖g^{(j)}‖/M_j, and by Lemma 5 ‖g^{(i+1)}‖ ≤ C‖g^{(i)}‖^{1/2} (as ‖g^{(i)}‖ ≤ M_i), so ‖g^{(j)}‖ ≤ C‖g‖^{2^{−j}} ≤ C‖g‖^{2^{1−m}} (‖g‖ ≤ 1). ∎

---

## 6. Compositions: lower bounds valid for all weights

**Proof of Theorem 8.** *First part.* The map f ↦ f(1−·) preserves the class, so if φ is decreasing we may replace φ by 1−φ. Let φ be increasing, φ(0) = 0, φ(1) = 1, φ(x) ≢ x; then κ > 1. *There is x_0 ∈ [0,1] with φ'(x_0) = κ, φ(x_0) < κx_0 if x_0 > 0, and 1−φ(x_0) < κ(1−x_0) if x_0 < 1.* Indeed, let φ'(x_1) = κ. We have φ(x_1) ≤ κx_1, 1−φ(x_1) ≤ κ(1−x_1). If x_1 > 0 and
φ(x_1) = κx_1, then φ' = κ on [0,x_1], and x_0 = 0 works (1−φ(0) = 1 < κ). If x_1 < 1 and 1−φ(x_1) = κ(1−x_1), then φ' = κ on [x_1,1], and x_0 = 1 works. Otherwise x_0 = x_1 works. Let q_0 be the largest of 1, φ(x_0)/x_0 (if x_0 > 0), (1−φ(x_0))/(1−x_0) (if x_0 < 1); q_0 < κ. It suffices to prove the assertion for q ∈ (q_0,κ), because it becomes weaker when q decreases.
The translation p(y) = y+qx_0−φ(x_0) maps [0,1] into [0,q], since qx_0 ≥ φ(x_0) and 1−φ(x_0) ≤ q(1−x_0). Let 𝒞 = {f ∈ C^∞[0,q] : ‖f^{(i)}‖_{[0,q]} ≤ M_i ∀i}. Suppose that for some C ≥ 1 the supremum in the theorem is ≤ Cq^jM_j for all j. For f ∈ 𝒞, f∘p is in the class on [0,1], so (Tf)(y) := f(p(φ(y/q))), y ∈ [0,q], satisfies ‖(Tf)^{(j)}‖_{[0,q]} ≤ q^{−j}·Cq^jM_j = CM_j. So T
maps 𝒞 into C𝒞, and T^n maps 𝒞 into C^n𝒞. Here T^nf = f∘Θ^n, Θ(y) = p(φ(y/q)): [0,q] → [0,q], and Θ has the fixed point y_0 = qx_0 with Θ'(y_0) = κ/q =: t > 1. Fix j with t^j > C and let f(y) = c(y−y_0)^j with c > 0 so small that f ∈ 𝒞 (only finitely many conditions, M_i > 0). As Θ^n(y)−y_0 = t^n(y−y_0)+O((y−y_0)²), (T^nf)^{(j)}(y_0) = cj!t^{nj}. So cj!t^{nj} ≤ C^nM_j for all n, which is false for large n.

*Second part.* For j = 0 take f ≡ 1. Let |φ'(x_0)| = κ, y_0 = φ(x_0), j ≥ 1, B = A(j), f(y) = M_jB^{−j}sin^j(B(y−y_0)/j). Since sin^ju = Σ_kc_ke^{i(j−2k)u} with Σ|c_k| = 1, |f^{(i)}| ≤ M_jB^{−j}B^i. For i ≤ j, M_j/M_i = A(i+1)⋯A(j) ≤ B^{j−i}, for i > j, M_i/M_j ≥ B^{i−j}; so f ∈ C_A. As f(φ(x)) = M_jB^{−j}(Bφ'(x_0)(x−x_0)/j)^j+O((x−x_0)^{j+1}), |(f∘φ)^{(j)}(x_0)| = M_jj!κ^j/j^j ≥ (κ/e)^jM_j. ∎

**Lemma 6 (sharper lower bound for large A(j)).** Let φ be a real-analytic diffeomorphism of [0,1], κ = max|φ'|. For every 0 < q < κ there are C_1, j_1, depending only on φ and q, such that for every nondecreasing A, every admissible A' and every j ≥ j_1 with A(j) ≥ C_1j: M'_j ≥ q^jM_j.

*Proof.* As above we may assume that φ is increasing. Let φ'(x_0) = κ. Choose t_0 > 0 and C_φ such that φ is analytic in |z−x_0| ≤ t_0 and |φ(x_0+z)−φ(x_0)| ≤ κ|z|+C_φ|z|² for |z| ≤ t_0. For l ≥ 1 let P_l(B) be the coefficient of z^l in exp(iB(φ(x_0+z)−φ(x_0))). This is a polynomial in B of degree l with leading coefficient (iκ)^l/l!. Let ζ_1,…,ζ_l be its zeros.

*Step 1: for K ≥ 1/(κt_0), Σ_{|ζ_i|>Kl}log(|ζ_i|/(Kl)) ≤ C_φl/(κ²K)+½log l+1.* Let R = Kl, t = l/(κR) = 1/(κK) ≤ t_0. For |B| = R Cauchy's estimate on |z| = t gives |P_l(B)| ≤ t^{−l}exp(R(κt+C_φt²)) = (κR/l)^lexp(l+C_φl/(κ²K)). Jensen's formula gives
(1/2π)∫_0^{2π}log|P_l(Re^{iω})|dω = log(κ^l/l!)+Σ_ilog max(R,|ζ_i|) = log(κ^lR^l/l!)+Σ_{|ζ_i|>R}log(|ζ_i|/R). Hence the sum is at most log l!−l log l+l+C_φl/(κ²K), and l! ≤ e l^{1/2}(l/e)^l.

*Step 2: choice of the constants.* Let η = log(κ/q). Choose ε ∈ (0,1/4) with −log(1−2ε) ≤ η/3, then K ≥ 1/(κt_0) with C_φ(κ²K)^{−1}(1+log(2/ε)) ≤ η/3, put C_1 = eK/ε, and choose j_1 with (½log j+1)(1+log(2/ε)) ≤ (η/3)j for j ≥ j_1.

*Step 3.* Let j ≥ j_1, B = A(j) ≥ C_1j. For B' ∈ [(1−ε)B,B] let f(y) = M_jB^{−j}e^{iB'y}; |f^{(i)}| ≤ M_jB^{−j}B^i ≤ M_i as in the proof of Theorem 8. So Re(e^{iω}f) ∈ C_A for all real ω, hence |(f∘φ)^{(j)}(x_0)| = max_ω Re(e^{iω}(f∘φ)^{(j)}(x_0)) ≤ M'_j, that is

  M'_j ≥ M_jB^{−j}j!|P_j(B')| = M_jB^{−j}κ^j∏_i|B'−ζ_i|, (1−ε)B ≤ B' ≤ B.  (6.1)

By Step 1 (l = j) the number ν of zeros with |ζ_i| > eKj is at most C_φj/(κ²K)+½log j+1. For the other zeros |B'−ζ_i| ≥ (1−ε)B−eKj ≥ (1−2ε)B, because eKj = εC_1j ≤ εB. For a complex number ζ the mean of log|B'−ζ| over B' ∈ [(1−ε)B,B] is at least the mean of log|B'−Re ζ|, and this is smallest when Re ζ is the midpoint, where it is log(εB/2)−1. So for some B' the sum of log|B'−ζ_i| over the
ν far zeros is at least ν(log(εB/2)−1). For this B', (6.1) gives

  log(M'_j/M_j) ≥ j log κ+(j−ν)log(1−2ε)−ν(1+log(2/ε)) ≥ j log κ−η j/3−η j/3−η j/3 = j log q. ∎

**Lemma 7 (window lemma).** Let A, A' be nondecreasing, q > 0, D ≥ 0, and log(q^jM_j/M'_j) ≤ D for all j ≥ 0. Then for integers 1 ≤ L < N: S_{A'}(L,N) ≤ q^{−1}S_A(L,N)+e^{D/L}L/(eqM_L^{1/L}).

*Proof.* Let D_j = log(q^jM_j/M'_j) and u_j = log(A'(j)/(qA(j))), so D_j−D_{j−1} = −u_j. From e^u ≥ 1+u we get e^{−u} ≤ 1−ue^{−u}, hence 1/A'(j) = e^{−u_j}/(qA(j)) ≤ 1/(qA(j))−u_j/A'(j) = 1/(qA(j))+(D_j−D_{j−1})/A'(j). Sum over L < j ≤ N and use summation by parts, D_j ≤ D and the monotonicity of 1/A':

  Σ_{L<j≤N}(D_j−D_{j−1})/A'(j) = D_N/A'(N)−D_L/A'(L+1)+Σ_{L<j<N}D_j(1/A'(j)−1/A'(j+1)) ≤ (D−D_L)/A'(L+1).

Let y = A'(L+1). By (R3) M'_L ≤ y^L, so D−D_L = D−log(q^LM_L)+log M'_L ≤ α+L log y, α = D−log(q^LM_L). The function (α+L log y)/y on (0,∞) has its maximum at log y = 1−α/L, with the value L/y = (L/e)e^{α/L} = (L/e)e^{D/L}/(qM_L^{1/L}). ∎

---

## 7. Theorems 9 and 7

**Proposition 8.** Let A be quasianalytic, sup_jA(j)/j = ∞, A(j) ≥ cj for all large j (c > 0), and let A' be nondecreasing with log(q^jM_j/M'_j) ≤ D for all j ≥ 0, where D ≥ 0 and q > 1+1/(ec). Then (A,A') has no linear bound: for no C, C' does N_{A'}(ε) ≤ CN_A(ε)+C' hold for all ε ∈ (0,1].

*Proof.* There is c_A ∈ (0,1] with M_j ≥ c_Ac^jj! for all j, so M_j ≥ c_A(cj/e)^j and liminf_jM_j^{1/j}/(cj/e) ≥ 1. Since sup_jA(j)/j = ∞, there are integers N_0 → ∞ with Y := A(N_0+1)/N_0 → ∞. All limits below are for N_0 → ∞ along this sequence; o(1) refers to it.

*The window.* Since Σ1/A(j) = ∞, for large N_0 there is a largest integer L ≥ 0 with S_A(L,N_0) ≥ e, and L → ∞ (S_A(L_0,N_0) ≥ e for fixed L_0 and large N_0). Then N_A(e^{−L}) < N_0 because S_A(L,N) ≥ e for N ≥ N_0, and S_A(L,N_0) < e+1/A(L+1) = e+o(1) because S_A(L+1,N_0) < e. By Lemma 7

  S_{A'}(L,N_0) ≤ (e+o(1))/q+(1+o(1))/(qc) → (e+1/c)/q < e.

So there is δ_0 > 0, independent of N_0, with S_{A'}(L,N_0) ≤ e−3δ_0 for large N_0.

*After the window.* For N ≥ N_0+1, M'_N ≥ e^{−D}q^NM_N ≥ e^{−D}q^NM_{N_0}A(N_0+1)^{N−N_0}, so by (R3), with c_1 = e^{−D}q c_A min(1,c/e) (note q > 1),

  A'(N) ≥ (M'_N)^{1/N} ≥ c_1N_0^{N_0/N}(YN_0)^{(N−N_0)/N} = c_1N_0Y^{(N−N_0)/N}.

Let ρ = min(1,c_1δ_0) and N_1 = [(1+ρ)N_0]. As A'(j) ≥ A'(N_0+1) ≥ c_1N_0 for j > N_0 (Y ≥ 1), S_{A'}(N_0,N_1) ≤ ρN_0/(c_1N_0) ≤ δ_0. For j > N_1, j ≥ (1+ρ)N_0, so (j−N_0)/j ≥ ρ/(1+ρ) ≥ ρ/2 and A'(j) ≥ c_1N_0Y^{ρ/2}. So with Z = c_1δ_0Y^{ρ/2}, S_{A'}(N_1,N_1+[ZN_0]) ≤ δ_0. Altogether S_{A'}(L,N_1+[ZN_0]) ≤ e−δ_0 < e and

  N_{A'}(e^{−L}) ≥ N_1+[ZN_0] ≥ ZN_0, while N_A(e^{−L}) < N_0, and Z → ∞, N_0 → ∞.

This contradicts every linear bound. ∎

**Proof of Theorem 9.** Let A' be admissible. (a) Let q = (1+κ)/2 ∈ (1,κ), take C_1 from Lemma 6 and enlarge it so that C_1 ≥ 1/(q−1). If A(j) ≥ C_1j for all large j, then M'_j ≥ q^jM_j for all large j, so log(q^jM_j/M'_j) ≤ D for all j ≥ 0 with some D ≥ 0. Moreover 1+1/(eC_1) ≤ 1+(q−1)/e < q. Apply Proposition 8 with c = C_1.
(b) By the second part of Theorem 8, M'_j ≥ q^jM_j for all j with q = κ/e, and q > 1+1/(ec). Apply Proposition 8 with D = 0. ∎

**Lemma 9.** Let α = sup_k(M_k/k!)^{1/k} < ∞. Then some admissible A' has a linear bound (for every real-analytic φ).

*Proof.* Let φ be analytic with |φ(x+z)−φ(x)| ≤ (κ+1)|z| for x ∈ [0,1], |z| ≤ ρ_0. Let f ∈ C_A. As |f^{(k)}| ≤ α^kk!, f extends analytically to {w : dist(w,[0,1]) < 1/α} with |f(w)| ≤ Σ_k(α|w−y|)^k ≤ 2 if |w−y| ≤ 1/(2α), y ∈ [0,1]. So f∘φ is analytic and bounded by 2 in {dist(w,[0,1]) ≤ ρ}, ρ = min(ρ_0,1/(2α(κ+1))), and by Cauchy's estimate ‖(f∘φ)^{(j)}‖ ≤ 2j!ρ^{−j} ≤ j!(2/ρ)^j for j ≥ 1. So A'(j) = 2j/ρ is admissible.
If S_{A'}(l,N) < e, N > l, then (ρ/2)log((N+1)/([l]+1)) < e, so N_{A'}(e^{−l}) ≤ e^{2e/ρ}(l+1) ≤ e^{2e/ρ}(N_A(e^{−l})+2). ∎

**Proof of Theorem 7.** Let μ_k = M_k/k!; the hypothesis is μ_{i+j} ≥ μ_iμ_j. By Fekete's lemma lim μ_k^{1/k} = sup_kμ_k^{1/k} = α ∈ (0,∞]. *sup A(j)/j < ∞ ⟹ α < ∞:* trivial. *α < ∞ ⟹ sup A(j)/j < ∞:* M_n ≥ n!M_1^n, and A(n)^nM_n ≤ A(n+1)⋯A(2n)M_n = M_{2n} ≤ α^{2n}(2n)!, so A(n) ≤ (α²/A(1))((2n)!/n!)^{1/n} ≤ 2α²n/A(1). *α < ∞ ⟹ linear bound:* Lemma 9.
*α = ∞ ⟹ no linear bound:* A(n) ≥ M_n^{1/n} = (n!)^{1/n}μ_n^{1/n} ≥ (n/e)μ_n^{1/n}, so A(n)/n → ∞, and Theorem 9 (a) applies. ∎

---

## 8. Theorem 10: weights with a linear bound although A(j)/j is unbounded

**Upper bound for compositions.** Let φ be analytic in a neighbourhood of {w : dist(w,[0,1]) ≤ s}, s > 0, and m = max{|φ(x+z)−φ(x)| : x ∈ [0,1], |z| = s} > 0. Then for every weight and all j ≥ 0

  Γ_j := sup{‖(f∘φ)^{(j)}‖ : f ∈ C_A} ≤ j!s^{−j}Σ_{l=0}^j(M_l/l!)m^l.  (8.1)

*Proof.* Let x ∈ [0,1], y = φ(x), T(w) = Σ_{l≤j}f^{(l)}(y)(w−y)^l/l!. By the chain rule (f∘φ)^{(j)}(x) depends only on f^{(l)}(y), l ≤ j, so it is equal to (T∘φ)^{(j)}(x). T∘φ is analytic near |w−x| ≤ s and bounded by Σ_{l≤j}(M_l/l!)m^l on |w−x| = s. Use Cauchy's estimate. ∎

**Proof of (a).** Fix s ∈ (0,1] as above and m = m(s). Put s' = s/2, ρ = e^{e/s'}, R = ⌈ρ⌉ ≥ 2, and let C_2 be an integer ≥ 2m+4. We construct integers N_0 = 0 < L_1 < N_1 < L_2 < N_2 < … and α_1 = 1. Given N_{i−1} and α_i ≥ 1, choose L_i > N_{i−1} so large that

  L_i ≥ (C_2+4)α_i+N_{i−1}, L_i ≥ 2iα_i, (R−1)L_i/(2α_i) ≥ e^{(R−1)m/2}, and (R−1)L_i is even;  (8.2)

then put N_i = RL_i, A_i = (N_i−L_i)/2 = (R−1)L_i/2, α_{i+1} = N_i³. Define

  A(j) = α_i for N_{i−1} < j ≤ L_i, A(j) = A_i for L_i < j ≤ N_i.

A is nondecreasing: α_i ≤ A_i ≤ N_i ≤ α_{i+1}. All values are integers ≥ 1. *A is quasianalytic:* Σ1/A(j) ≥ Σ_i(L_i−N_{i−1})/α_i = ∞. *sup_k(M_k/k!)^{1/k} = ∞:* for k = 2N_i (≤ L_{i+1}, since L_{i+1} ≥ α_{i+1}+N_i and α_{i+1} = N_i³), M_k ≥ α_{i+1}^{N_i} = N_i^{3N_i} and k! ≤ (2N_i)^{2N_i}, so (M_k/k!)^{1/k} ≥ N_i^{1/2}/2 → ∞.

*Sizes.* (S1) Σ_{l≤L_i}(M_l/l!)m^l ≤ e^{α_im}, because M_l ≤ α_i^l for l ≤ L_i. (S2) For L_i < l ≤ N_i, M_l ≤ α_i^{L_i}A_i^{l−L_i}, so Σ_{L_i<l≤N_i}(M_l/l!)m^l ≤ (α_i/A_i)^{L_i}e^{A_im} ≤ 1, because by (8.2) log(A_i/α_i) ≥ (R−1)m/2 = A_im/L_i. In particular (M_{N_i}/N_i!)m^{N_i} ≤ 1. (S3) By (S1), (S2), Σ_{l≤j}(M_l/l!)m^l ≤ 2e^{α_im} for j ≤ N_i.

*The class A'.* Put A'(j) = C_2α_i/s' for N_{i−1} < j ≤ C_2α_i and A'(j) = j/s' for C_2α_i < j ≤ N_i (i = 1,2,…). Since N_{i−1} ≤ α_i ≤ C_2α_i < L_i (for i ≥ 2, α_i = N_{i−1}³), this is well defined and A' is nondecreasing. Also A'(j) ≥ j/s' for all j, so M'_j ≥ j!s'^{−j} = 2^jj!s^{−j}.

*A' is admissible, that is Γ_j ≤ M'_j for all j.* For j = 0, Γ_0 = 1 = M'_0. If C_2α_i ≤ j ≤ N_i, then by (8.1), (S3) Γ_j ≤ j!s^{−j}2e^{α_im} ≤ j!s^{−j}2^j ≤ M'_j, because j log 2 ≥ (2m+4)α_ilog 2 ≥ α_im+log 2. Let N := N_{i−1} < j < C_2α_i, j = N+t, t ≥ 1. By (8.1), with (S3) for i−1 (the terms l ≤ N; for i = 1 only l = 0) and M_l = M_Nα_i^{l−N}, (M_N/N!)m^N ≤ 1 for l > N,

  Γ_j ≤ j!s^{−j}[E+Σ_{r=1}^t(α_im)^rN!/(N+r)!], E = 2e^{α_{i−1}m} if i ≥ 2, E = 1 if i = 1,

while M'_j = M'_N(C_2α_i/s')^t ≥ N!s'^{−N}(C_2α_i/s')^t = 2^jN!(C_2α_i)^ts^{−j}. Now j!/(N+r)! ≤ (C_2α_i)^{t−r} and m ≤ C_2, so for 0 ≤ r ≤ t, j!(α_im)^rN!/(N+r)! ≤ N!(C_2α_i)^t. Hence Γ_j ≤ N!(C_2α_i)^ts^{−j}(E+t). It remains to check E+t ≤ 2^j. For i = 1: 1+t = 1+j ≤ 2^j. For i ≥ 2: t ≤ j ≤ 2^{j−1}, and E ≤ 2^{j−1} because j > N_{i−1} ≥ L_{i−1} ≥ (2m+8)α_{i−1} and
(2m+8)α_{i−1}log 2 ≥ α_{i−1}m+2log 2. So A' is admissible.

*Linear bound.* By (R1) it suffices to consider ε = e^{−L}, L ≥ 0 an integer. Every L ≥ 0 lies in one of the following ranges for exactly one i ≥ 1.
 (II) C_2α_i ≤ L < L_i. For L < N ≤ N_i, S_{A'}(L,N) = s'Σ_{L<j≤N}1/j ≥ s'log((N+1)/(L+1)). Take N = ⌈ρ(L+1)⌉−1; then L < N < ρ(L+1) ≤ RL_i = N_i and N+1 ≥ ρ(L+1), so S_{A'}(L,N) ≥ s'log ρ = e. (N > L because ρ ≥ e^{2e}.) So N_{A'}(e^{−L}) < N ≤ ρ(L+1) ≤ ρ(N_A(e^{−L})+1).
 (I) N_{i−1} ≤ L < C_2α_i. Then S_A(L,L+2α_i) = 2 < e (L+2α_i ≤ L_i), so N_A(e^{−L}) ≥ 2α_i. By (R1) and (II) for the integer C_2α_i, N_{A'}(e^{−L}) ≤ N_{A'}(e^{−C_2α_i}) ≤ ρ(C_2α_i+1) ≤ ρ(C_2+1)N_A(e^{−L}).
 (III) L_i ≤ L < N_i. S_A(L,N_i) ≤ S_A(L_i,N_i) = 2, so for N = N_i+⌊α_{i+1}/2⌋ ≤ L_{i+1}, S_A(L,N) ≤ 2.5 < e and N_A(e^{−L}) ≥ α_{i+1}/2. By (R1) and (I) for i+1 and L = N_i, N_{A'}(e^{−L}) ≤ N_{A'}(e^{−N_i}) ≤ ρ(C_2α_{i+1}+1) ≤ 2ρ(C_2+1)N_A(e^{−L}).
So N_{A'}(ε) ≤ 2ρ(C_2+1)(N_A(ε)+1) for all ε ∈ (0,1]. ∎

**Proof of (b).** *Sufficient condition.* Let φ be analytic in a neighbourhood of {dist(w,[0,1]) ≤ s_0}, m = m(s_0) as above, and suppose

  1/s_0+exp(−e/m) < 1.  (8.3)

We construct A with liminf A(j)/j = 1/m. For φ(x) = x+x(1−x)/10, φ(x+z)−φ(x) = z(1+(1−2x)/10)−z²/10, so m(2) ≤ 2·1.1+4/10 = 2.6 and (8.3) holds with s_0 = 2: 1/2+exp(−e/2.6) < 0.852. (φ is a diffeomorphism of [0,1], because φ' = 1+(1−2x)/10 ≥ 0.9.)

*Constants.* Let C = 1/m, κ_1 = m/s_0, y = Ce; so κ_1C = 1/s_0 < 1−e^{−y}. For 0 < u < 1 let G(u) = 1+u log u/(1−u); G(u) → 1 as u → 0. Choose κ_2 > κ_1, then u ∈ (0,e^{−y}) and λ ∈ (e^{−y},1) such that

  (1−λ)e^{G(u)} > eκ_2C.  (8.4)

This is possible, because for κ_2 = κ_1, u → 0, λ = e^{−y} the inequality reads e(1−e^{−y}) > e/s_0.

*The weight.* Choose integers 0 = K_0 < k_1 < K_1 < k_2 < K_2 < … with K_i/k_i → ∞, k_{i+1}/K_i → ∞, uk_i ≥ K_{i−1}+1, and let

  A(j) = Cj for K_{i−1} < j ≤ k_i, A(j) = CK_i for k_i < j ≤ K_i.

A is nondecreasing, A(j) ≥ Cj for all j, liminf A(j)/j = C, A(k_i+1)/(k_i+1) → ∞, and A is quasianalytic (Σ_{K_{i−1}<j≤k_i}1/(Cj) → ∞). For k = 2k_i, (M_k/k!)^{1/k} ≥ C(∏_{k_i<j≤2k_i}K_i/j)^{1/k} ≥ C(K_i/(2k_i))^{1/2} → ∞.

*Admissible class.* By (8.1), since (M_l/l!)m^l = ∏_{i≤l}A(i)/(Ci) is nondecreasing in l, Γ_j ≤ (j+1)j!s_0^{−j}(M_j/j!)m^j = (j+1)κ_1^jM_j. Let I_i be the set of integers in (uk_i,k_i] and X_i the geometric mean of the numbers κ_2Cl, l ∈ I_i. Let A'(j) = X_i for j ∈ I_i and A'(j) = κ_2A(j) for all other j. A' is nondecreasing: κ_2C(min I_i) ≤ X_i ≤ κ_2Ck_i ≤ κ_2CK_i. The products satisfy M'_j ≥ κ_2^jM_j for all j, with
equality outside the blocks I_i, because the partial geometric means of an increasing sequence do not exceed the total one. Let J be such that (j+1)κ_1^j ≤ κ_2^j for j ≥ J, let Λ > 0 be such that Λ^j ≥ Γ_j for 1 ≤ j < J, and let A''(j) = max(A'(j),Λ). Then M''_j ≥ Γ_j for all j (for j < J, M''_j ≥ Λ^j; for j ≥ J, M''_j ≥ M'_j), so A'' is admissible. There is j_* with A''(j) = A'(j) for j > j_*. A'' is quasianalytic.

*Linear bound.* As in (a) let ε = e^{−L}, L an integer. N_{A''}(e^{−L}) < ∞ for each L, so it suffices to find a constant C_3 with N_{A''}(e^{−L}) ≤ C_3(N_A(e^{−L})+1) for all L ≥ L_*; let L_* ≥ j_*, so that S_{A''}(L,·) = S_{A'}(L,·). Below i is large. We use N_A(e^{−L}) ≥ L.
 (1) *If K_{i−1} ≤ L < k_i and L < N ≤ k_i, then S_{A'}(L,N) ≥ (u/(κ_2C))log((N+1)/(L+1))*, because A'(j) ≤ κ_2Cj/u for K_{i−1} < j ≤ k_i (for j ∈ I_i, X_i ≤ κ_2Ck_i ≤ κ_2Cj/u). Let C_4 = e^{eκ_2C/u}. If C_4(L+1) ≤ k_i, then N = ⌈C_4(L+1)⌉−1 gives S_{A'}(L,N) ≥ e, so N_{A'}(e^{−L}) < C_4(L+1).
 (2) *If K_{i−1} < L ≤ λk_i, then N_{A'}(e^{−L}) < k_i.* Since (1/|I_i|)Σ_{l∈I_i}log l = log k_i−G(u)+o(1) (Riemann sums, ∫_u^1log x dx/(1−u) = −G(u)), X_i = (1+o(1))κ_2Ck_ie^{−G(u)}. For L ≤ λk_i, as u < λ, S_{A'}(L,k_i) ≥ S_{A'}([λk_i],k_i) ≥ (1−λ)k_i/X_i → (1−λ)e^{G(u)}/(κ_2C) > e by (8.4).
 So for K_{i−1} < L ≤ λk_i: N_{A'}(e^{−L}) ≤ C_4(L+1) ≤ C_4(N_A(e^{−L})+1), by (1) if C_4(L+1) ≤ k_i and by (2) otherwise.
 (3) *Let λk_i < L ≤ K_i.* S_A(L,k_i) ≤ (1/C)Σ_{λk_i<j≤k_i}1/j ≤ (1/C)(log(1/λ)+o(1)) ≤ e−2γ for some γ > 0 and large i, since log(1/λ) < y = Ce. So for k_i < N ≤ K_i with N−k_i ≤ γCK_i, S_A(L,N) ≤ e−2γ+γ < e, hence N_A(e^{−L}) ≥ min(K_i,k_i+[γCK_i]) ≥ c_5K_i with c_5 > 0. By (R1) and (1) for i+1 and L = K_i (C_4(K_i+1) ≤ k_{i+1} for large i), N_{A'}(e^{−L}) ≤ N_{A'}(e^{−K_i}) ≤ C_4(K_i+1) ≤ (2C_4/c_5)N_A(e^{−L}).
All L > L_* are covered. ∎

*Remarks.* 1. In (a) liminf A(j)/j = 0; by Theorem 9 (b) this cannot be avoided for all φ: if liminf A(j)/j = c > 0 and sup A(j)/j = ∞, there is no linear bound for the φ with κ > e+1/c.
2. The mechanism in (a): before the critical window (L_i,N_i] the weight is so small that M_j is much smaller than j!. So the functions of C_A are there "more than analytic", composition with φ costs only j!s^{−j}, and since the window (L_i,N_i] is long (N_i/L_i = R), the Bang sum of j/s' over it exceeds e.

---

## 9. Tests

- Lemma 1: 1200 random weights (N ≤ 13, four types of growth), both cases: the maximum of e^kφ_0(h_{k−1}) for the extremal recursion is 1.0000000 (attained for N = k = 1), never larger. This is an independent program; the colleague's test gave the same.
- Lemma 6: for φ = x+x(1−x)/10, x_0 = 0, the largest zero of P_l, divided by l, is 0.27, 0.39, 0.48, 0.54 for l = 5, 10, 20, 40.
- Theorem 5 (c): for t = 0.1 the bound says Bang degree ≥ e^{4.4}; Theorem 8 with φ(x) = x²: not a diffeomorphism, so not covered (as it should be).
- Theorem 2 for f = Chebyshev polynomial T_N(2x−1), normalized: maximum at an endpoint, N zeros, consistent with N ≤ n_f.
- Theorem 10 (a) with s small: ρ = e^{2e/s} is large but finite; the ranges (I), (II), (III) cover [0,∞) without gaps: [N_{i−1},C_2α_i), [C_2α_i,L_i), [L_i,N_i).

---

## 10. How the results bear on the questions of the sheets

**N144, verbatim:** "Recently, N. Roytvarf and D. Novikov and S. Yakovenko obtained useful estimates for the Bernstein degree of linear combinations, products, (analytic) quotients and derivatives of given functions. It seems to be interesting to get results in that spirit for the Bang degree."
- *Products:* Theorem 4 gives the estimate in terms of n_f, n_h as defined in the source, in all regular classes. It settles the first item under "What remains open" on the sheet (there the rounded degrees were needed). Theorem 3 is [NSV], Theorem B, in the stated normalization (with n_f+C in the exponent; for n_f = 0 the printed form is false).
- *Quotients:* Theorem 5 (d) covers every class that is closed under division, in particular all classes with A(j)/j nondecreasing and all Cauchy classes; for the other classes a larger class is unavoidable. This settles the third item. Part (c): a lower bound for the denominator is necessary.
- *Derivatives:* Theorem 6, both directions. Without a lower bound for the oscillation of f no estimate of n_{f'} is possible (sheet, Section 2).
- *Linear combinations:* Theorem 11. Without further information no estimate is possible (sheet: f = x, h = −x+εx²). The additional quantity is the norm of the Wronskian, and it is the right one, by the converse inequality.
In this sense the question, which has no precise form in the source, is answered: every operation named there has a rule, with natural and necessary additional data. *Open:* products in classes that are not regular; sharp constants; [NSV], Theorem A, for an interior maximum (Theorem 2 gives S_A(l,N) < 3e/2 and N ≤ 2n_f).

**N145, verbatim:** "At last, it looks probable, that Bang's degree has a certain invariance under real analytic diffeomorphisms of the interval [0,1]." Reading of the sheet: is there an admissible class with n_{f∘φ} ≤ C(φ)n_f+C'(φ)?
- For algebra weights (this contains all weights with A(j)/j nondecreasing) the answer is complete: yes if and only if A(j)/j is bounded (Theorem 7).
- For the case left open on the sheet (sup_k(M_k/k!)^{1/k} = ∞, liminf A(j)/j < ∞) both behaviours occur, and for every φ: no linear bound if A(j) ≥ C_1(φ)j (Theorem 9), a linear bound for the weights of Theorem 10 (a). So no condition in terms of sup A(j)/j or sup_k(M_k/k!)^{1/k} characterizes the linear bound for general log-convex weights, for any φ ≠ x, 1−x.
*Open:* a criterion for general log-convex weights with liminf A(j)/j < C_1(φ).

---

## 11. Literature and credit

- Bang's lemma and Theorem A: Th. Bang, Math. Scand. 1 (1953), 137–152; [NSV], Section 2–3. The improvement by the factor e in Theorem 1 (e^{−k} instead of e^{−k+1}) and the path version are NEW AS FAR AS WE CAN TELL.
- Theorem 3: [NSV], Theorem B and its proof; A. Rainer, arXiv:2606.08183, Theorem B.1, has it with the rounded degree. New: n_f+C(g) with n_f as in the source.
- Theorem 5 (a): follows also from K. Gröchenig, A. Klotz, Math. Nachr. 287 (2014), 917–937, arXiv:1211.2974, Theorem 2.14; the direct proof here is self-contained. (d): the convergence argument is Malliavin's (Bull. SMF 87 (1959), 181–186); W. Rudin, J. Math. Mech. 11 (1962), 797–809; J. Bruna, Studia Math. 69 (1980), 61–67; J. A. Siddiqi, Proc. AMS 109 (1990), 357–367. New: the statement for Bang degrees.
- Theorem 6 (b) generalizes the project's rule for functions with a zero; the shift N_{A(·+1)}(ε) = N_A(ε/e)−1 is Rainer's Lemma 2.8 (compare Bang 1953, (25)).
- Theorem 11: estimates of linear combinations through Wronskians are standard for the Bernstein degree (Novikov–Yakovenko, J. London Math. Soc. 56 (1997), 305–319); for the Bang degree not found.
- Theorem 8, first part, for algebra weights: J. F. Feinstein, H. Kamowitz, J. London Math. Soc. (2) 69 (2004), 489–502, arXiv:math/0205020, Theorem 1.2 (composition operators on Dales–Davie algebras; the iteration of a map with a repelling fixed point is their idea). Without the algebra condition, and the second part: NEW AS FAR AS WE CAN TELL.
- Lemma 7 is the window lemma of the project (target `bang-degree`), here with an explicit error term and a shorter proof. Lemma 6: the use of Jensen's formula for the polynomials P_l is due to the blind reconstruction of that target; the form with a lower bound for A(j)/j only is new.
- Theorems 7, 9, 10: NEW AS FAR AS WE CAN TELL.
Searches: colleague's list in catalog/recheck/sweep2_E2.md (blocks N144, N145), 21 December 2026, and a web search for inverse-closed Carleman classes, 21 December 2026, 23:20 PT.

---

## 12. Steps an auditor should attack hardest

1. Lemma 1: the claim G(r,x) ≤ e^x, and in case (ii) the start j = N−1.
2. Lemma 2 and the path in Theorem 2 (a): order of the zeros along the path; the point Z_0 may lie to the right or to the left of P_{N_2−1}.
3. Theorem 3, Step 1 (k = [l]+1 ≤ N and h_{k−1} ≥ 1 with the unrounded definition) and Claim 1.
4. Theorem 8: choice of x_0, and that the bound is assumed for all j when T is iterated.
5. Lemma 6: Step 1 (Jensen) and the order of the constants ε, K, C_1, j_1; none of them depends on A or A'.
6. Lemma 7: only the upper bound D_j ≤ D is used; M'_L ≤ A'(L+1)^L.
7. Theorem 10 (a): admissibility for N_{i−1} < j < C_2α_i, and the three ranges for the linear bound.
8. Theorem 10 (b): (8.4) and the claim M'_j ≥ κ_2^jM_j.

---

## 13. Proposed sheet text

N144, "Our progress" (new version of the results):

```latex
\begin{itemize}
\item[(1)] \emph{Remez inequality and products.} Let $\mathcal C_A$ be regular. There is $C=C(\gamma)$ such that for all nonzero $f,g\in\mathcal C_A$
with finite Bang degrees, every interval $I\subset[0,1]$ and measurable $E\subset I$, $|E|>0$,
\[
\|f\|_I\le\Bigl(\frac{C|I|}{|E|}\Bigr)^{2(\mathfrak n_f+C)}\|f\|_E ,\qquad
\log\frac1{\|fg\|}\le C(\mathfrak n_f+\mathfrak n_g+1),\qquad
\mathfrak n^{(2A)}_{fg}\le N_A^{(2e)}\bigl(e^{-C(\mathfrak n_f+\mathfrak n_g+1)}\bigr).
\]
\item[(2)] \emph{Quotients.} Suppose $(M_i/i!)^{1/i}\le H(M_k/k!)^{1/k}$ for $i\le k$ (by Siddiqi \cite{Sid} these are exactly the
classes closed under division). If $f,g\in\mathcal C_A$, $f\not\equiv0$, $|g|\ge b>0$, then $\frac b2f/g\in\mathcal C_{\lambda A}$ with
$\lambda=2H/b$, and its Bang degree there is at most $N_A^{(\lambda e)}(\frac b2e^{-(\mathfrak n_f+1)})$.
\item[(3)] \emph{Derivatives.} If $\omega=\max f-\min f>0$, the Bang degree of $f'/A(1)$ in the class of $A(\cdot+1)$ is at most
$N_A(e^{-l})-1$, $l=1+\log^+A(1)+\log^+\frac1\omega$. If $n$ is this Bang degree, then $\mathfrak n_f\le N_A(e^{-l'})$,
$l'=\max\{0,2(n+1)+\log\frac{4A(2)}{A(1)},n+1+\log\frac8{A(1)}\}$.
\item[(4)] \emph{Linear combinations.} Let $W$ be the Wronskian of $f_1,\dots,f_m\in\mathcal C_A$, $W\not\equiv0$. For $\sum|c_i|=1$
and $g=\sum c_if_i$, $\log\frac1{\|g\|}\le2^{m-1}\bigl(\log^+\frac1{\|W\|}+C\bigr)$ with $C$ depending on $m,A(1),\dots,A(m)$; and
$\|W\|\le C\min_c\|g\|^{2^{1-m}}$.
\item[(5)] \emph{Zeros.} The number of zeros of $f$ in $[0,1]$ is at most $\mathfrak n_f$ if $|f|$ attains its maximum at an end-point, and at most
$2\mathfrak n_f$ in general; every single zero has multiplicity at most $\mathfrak n_f$.
\end{itemize}
```

N145, "Our progress" (additional items; replaces "What remains"):

```latex
\begin{itemize}
\item[(5)] \emph{Algebra weights.} If $\sum1/A(j)=\infty$, $\varphi\notin\{x,1-x\}$ and
$\frac{M_{i+j}}{(i+j)!}\ge\frac{M_i}{i!}\frac{M_j}{j!}$ for all $i,j$, then a linear bound holds in some admissible class iff
$\sup_jA(j)/j<\infty$.
\item[(6)] \emph{Large weights.} There is $C_1(\varphi)$ such that no admissible class has a linear bound if $\sum1/A(j)=\infty$,
$\sup_jA(j)/j=\infty$ and $A(j)\ge C_1(\varphi)j$ for large $j$. The same holds if $A(j)\ge cj$ for large $j$ and $\kappa>e+1/c$.
\item[(7)] \emph{No dichotomy in general.} For every $\varphi$ there is a quasianalytic logarithmically convex class with
$\sup_k(M_k/k!)^{1/k}=\infty$ for which some admissible class has a linear bound. For $\varphi(x)=x+x(1-x)/10$ there is such a class
with $\liminf_jA(j)/j>0$.
\end{itemize}
\noindent\emph{What remains.} A criterion for general logarithmically convex weights with $\liminf_jA(j)/j<C_1(\varphi)$.
```

New bibliography entry: `\bibitem{Sid} J.~A.~Siddiqi, \emph{Inverse-closed Carleman algebras of infinitely differentiable functions}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{109} (1990), no.~2, 357--367, DOI 10.1090/S0002-9939-1990-1007512-4.`

---

## 14. Errata after the audit (22 December 2026)

From `audit_hostile_A.md`, Section 3; the text above is unchanged. No proof is affected.
- **E1 (Theorem 11).** Delete the sentence "Conversely, ‖W‖ ≤ C(min …)^{2^{1−m}}", the last paragraph of the proof, and in Section 10 the clause "and it is the right one, by the converse inequality". The second inequality is the first one rewritten, not a converse. What is true: in a quasianalytic class W ≢ 0 if and only if f_1, …, f_m are linearly independent, so the theorem applies to every linearly independent system. In the sheet text (4) delete "and ‖W‖ ≤ C min_c‖g‖^{2^{1−m}}".
- **E2 (Theorem 5 (d), arbitrary A).** The class C_{λA^↑} can be non-quasianalytic although C_A is quasianalytic; then the bound may be +∞ (example in the audit, F2). So Section 10 should say: the third item is settled for all classes closed under division; for the others the quotient need not lie in a multiple of any C_{λA}.
- **E3 (scope of the quotient rule).** The rule is for denominators bounded away from 0 on [0,1]; quotients in which zeros of the denominator cancel (the "(analytic) quotients" of the source) are not covered. A reduction by dividing out the zeros is sketched in the audit (F3).
- **E4 (credits).** Theorem 6 (a): in the usual regular classes a bound of n_f by the Bang degree of f′ follows also from A. Rainer, arXiv:2606.08183, Corollary 1.15 (inequality of Markov type). The counterparts of Theorems 4, 5, 6, 11 for the Bernstein degree are in D. Novikov, S. Yakovenko, J. London Math. Soc. 56 (1997), Lemmas 3, 4, Theorems 4, 4′. Bruna's paper is Studia Math. 69 (1981), 59–68. Siddiqi's theorem is cited without a number (the paper was not accessible); the auditor checked its necessity part for the classes used here.
- **E5 (wording).** Section 9, third bullet: the remark on φ(x) = x² belongs to the tests of Theorem 8. Section 10, N144: necessity of the additional data is shown by examples for the denominators, for the oscillation and for sums.
- **E6 (stronger constants, from the blind reconstruction and checked by the auditor).** Theorem 8 (+): the supremum is at least 2(κ/2)^jM_j for j ≥ 1 (functions M_jA(j)^{−j}cos(σy+τ), |σ| ≤ A(j), and Chebyshev's theorem for the polynomial in σ given by the j-th derivative of e^{iσφ}). With q = κ/2 in Proposition 8, Theorem 9 (b) holds for κ > 2+2/(ec).
- **E7 (a bound in every class).** For every nondecreasing A and every φ the weight K·max(A(j),j), K = K(φ), is admissible (blind reconstruction, Section 8.1; audit, F7), and it is quasianalytic if A is (condensation test). So n_{f∘φ} is bounded by a function of n_f in every quasianalytic class.
