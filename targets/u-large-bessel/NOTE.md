STATUS (2026-12-10): locked note v1 (note-writer = constructor A). §1–§5 final; §6 ledger updated after the first
constructor_A pass. (Q) remains open. Nothing in this target has been audited yet.

Curated by Paata Ivanisvili

# NOTE — Is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β? (catalogue P014-Q1 / problem N139)

Local inputs: `catalog/papers/P014.md` (block P014-Q1), `catalog/openness/E1_uncertainty.md` (block "### P014-Q1", lines 338–352:
STILL OPEN, checked 2026-12-06), `problems/N139-is-u-large-for-bessel-systems-with-j/problem.tex`, the related targets
`targets/large-spaces/` (N141–N142) and `targets/hinf-large/` (N140) and their papers `paper/large-spaces/main.tex`,
`paper/hinf-large/main.tex` (N140 is solved there; audited and blind-reconstructed). The source was read in full from the archived
AMS-TeX draft `coe.tex` (989 lines), downloaded to `/tmp` only; "src Lxx" = line xx of that file.

---------------------------------------------------------------------------------------------------------------------------

## §1. Source (verbatim, exact locations)

F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287 (Russian); English
transl. St. Petersburg Math. J. 9 (1998), no. 2, 407–419. No arXiv version. Locations = part + line of `coe.tex`.

**The question** (Part 5, "Concluding remarks (written a year later)", src L888–896):
> "This paper was written about a year ago. I intentionally delayed with its publication hoping that someone would be able to
> combine Bang's approach with some other idea (say, with the classical Kahane--Katznelson--de-Leeuw technique) and to get the
> result that $U(\T)$ is large with respect to a system $\{\psi_j\}$ satisfying the same a priori assumption
> $\|\sum_ja_j\psi_j\|_2\le\bigl(\sum_ja_j^2\bigr)^{1/2}$ and the trivial necessary condition $\int_\T|\psi_j| d\mu\ge\b>0$.
> Despite the paper has got quite famous during that year and despite all my own efforts, this has not happened yet."

**Part 3, "How about $U(\T)$ ?"** (src L711–722):
> "For a while I thought that I knew how to get the result that the space $U(\T)$ (i.e. the space of functions defined on the
> unit circumference $\T$ for which their Fourier series with respect to the standard base $z^j$ converges uniformly with norm
> defined as the supremum of $L^\infty$-norms of partial sums) is large under the same assumptions about $\psi_j$ as before,
> but then I discovered that I made quite rough (though very hard to notice) mistake in my reasoning. Nevertheless, the
> ``simple'' part of what I was doing has survived and gives the following result which is only a little weaker:"

**Proposition** (src L724–731): "Suppose that a sequence of numbers $a_j\in(0,\frac12)$, say, satisfies the condition
$\sum_ja_j^2|\log a_j|^\gamma<\infty$ with some $\g>2$. Then there is a function $F\in U(\T)$ for which $|(F,\psi_j)|\ge a_j$
for every $j$." Proof (src L733–766): the $C(T)$ construction with Kislyakov's theorem; "$B(\d)\subset B+\d B_{L^2(\T)}$ and the
$U(\T)$-norms of all elements in $B(\d)$ do not exceed $Cs\log\frac s\d$" (L748–749); convergence of
$\sum_k\frac1{k(k+1)}P_{B(\d_k)}f$ in $U$ needs $\sum_k\frac1{k(k+1)}\log\frac1{\d_k}<\infty$ (L752–753); $\d_k=\exp\{-k^{2/\g}\}$,
"any further advance which we could gain from a better choice is hardly noticable compared to the distance to the desired result
that $U(\T)$ is large" (L755–757); conclusion $|(F,\psi_j)|\ge a_j/|\log a_j|^{\g/2}$ (L761–764).

**Kislyakov's theorem as quoted in the source** (src L739–743): "If $||f||_{L^\infty(\T)}\le1$, then for every
$\d\in(0,\frac12)$, say, there exists $g\in U(\T)$ such that $||f-g||_{L^2(\T)}\le\d$ while $||g||_{U(\T)}\le C\log\frac1\d$
($C>0$ is some absolute constant)."

**Definition of U** (Part 1, src L87–96): "$X=U(T)$ of the functions defined on the unit circumference $\T$ with uniform
convergent Fourier series with respect to the standard base $\{z^k\}_{k=-\infty}^\infty$ (the norm in $U(\T)$ is defined by
$||f||_U(\T)\ed\sup_{n,m\in\Bbb Z}||S_{n,m}f(z)||_\infty$ where $S_{n,m}f(z)\ed\sum_{k=n}^m\hat f(k)z^k$). It is known that $U(T)$
is large with respect to any orthonormal system $\{\psi_j\}$ satisfying $\sup_j||\psi_j||_\infty<+\infty$, say, but to check
solvability of the dual problem for this space is only a very little bit easier then to solve the coefficient problem itself."

**Definition of "large"** (src L48–53): "We will call the space $X$ large (with respect to the system $\{\psi_j\}$) if for every
sequence $\{a_j\}$ of positive numbers satisfying $\sum_ja_j^2=1$ there exists a function $F\in X$ such that $|(F,\psi_j)|\ge a_j$
for every $j$." Uniformity (src L58–68): if $X$ is large, solutions exist with $\|F\|_X\le C$, $C$ independent of $(a_j)$.
A priori assumption (src L289–294, real coefficients L303–306); trivial necessary condition $\|\psi_j\|_{X^*}\ge\b$ (L313–314).

---------------------------------------------------------------------------------------------------------------------------

## §2. Precise statement, notation, ambiguities fixed

**Notation.** 𝕋 = unit circle, μ = normalized arc length, (F,ψ) = ∫_𝕋 Fψ dμ (bilinear; ψ real). f̂(k) = ∫ f z̄^k dμ,
S_{m,n}f = Σ_{k=m}^{n} f̂(k)z^k (m ≤ n). P_+ = Riesz projection (k ≥ 0), P_- = I − P_+.
- ‖f‖_U := sup_{m≤n} ‖S_{m,n}f‖_∞ (the source's norm; = Kislyakov's norm sup_{m<n,|ξ|=1}|Σ_{m≤j<n} f̂(j)ξ^j|).
- U = U(𝕋) := closure of trigonometric polynomials in ‖·‖_U = {f ∈ C(𝕋): S_{m,n}f → f uniformly as m → −∞, n → +∞
  independently} = {f : Σ_{k≥0} f̂(k)z^k and Σ_{k<0} f̂(k)z^k both converge uniformly} (Kislyakov 1979's definition).
- U^∞ := {f ∈ L^∞ : ‖f‖_U < ∞} (bounded partial sums; Kislyakov 1995's "functions with uniformly bounded Fourier sums").
  Facts used everywhere ([proved], constructor_A §1): the ball {‖f‖_U ≤ s} of U^∞ is closed in L²; for f ∈ U^∞ and 0 < r < 1
  the Poisson dilation f_r = P_r * f is in U with ‖f_r‖_U ≤ ‖f‖_U and f_r → f in L²; hence the L²-closure of sB_U is sB_{U^∞}.
- U_sym := {f ∈ C : symmetric sums S_{−N,N}f → f uniformly}, ‖f‖ = sup_N‖S_{−N,N}f‖_∞ — a strictly weaker norm (e.g.
  Σ_{n≥2} sin(nθ)/(n log n) ∈ U_sym ∖ U). NOT the space of the question.

**Hypotheses on the system** (index set J countable; ψ_j ∈ L²(𝕋) real):
- (B) ‖Σ_j c_jψ_j‖_2 ≤ (Σ_j c_j²)^{1/2} for all finitely supported real (c_j);
- (N_β) ∫_𝕋 |ψ_j| dμ ≥ β > 0 for all j. (Automatically β ≤ ‖ψ_j‖_2 ≤ 1.)

**Problem (Q) (N139).** Under (B) + (N_β): for every (a_j), a_j > 0, Σa_j² = 1, is there F ∈ U with |(F,ψ_j)| ≥ a_j ∀ j?
**(Q_C)**: the same with ‖F‖_U ≤ C(β) depending only on β.

**Loss formulation.** For a nonincreasing κ: (0,1] → [1,∞) say that *U is κ-large* (w.r.t. the system) if for every (a_j) as
above there is F ∈ U, ‖F‖_U ≤ C (C = C(β,κ)), with |(F,ψ_j)| ≥ a_j/κ(a_j) ∀ j. Known (source): κ(a) = log(e/a)^{γ/2}, any γ > 2
(and, by the same proof with optimal weights, any κ with ∫^∞ dλ/κ(e^{-λ}) < ∞, e.g. κ(a) = L(log L)^{1+ε}, L = log(e/a)).
**Reduction (to prove, constructor_A Lemma 1.3):** U is large ⟺ U is κ-large for every unbounded nonincreasing κ (this is the
source's remark L703–708 for C(T)). So the target is: *beat every slowly growing loss*; intermediate milestones: κ = L^θ with
θ < 1 (i.e. "γ < 2"), κ = (log L)^θ, ...

**Ambiguities fixed.**
- (A1) Real vs complex F: real F suffices and costs nothing (‖Re F‖_U ≤ ‖F‖_U and |(ReF,ψ_j)| ≤ |(F,ψ_j)| for real ψ_j).
- (A2) Σa_j² = 1 vs ≤ 1: equivalent. Positive vs nonnegative a_j: equivalent.
- (A3) The norm: the source's sup over all m ≤ n (two-sided, independent ends). Results for U_sym are recorded as weaker.
- (A4) Index set countable; (B) with real coefficients (src L303–306).
- (A5) The trivial necessary condition for X = U is ‖ψ_j‖_{U*} ≥ β'. It is equivalent to (N_β) up to a log: ‖ψ‖_{U*} ≤ ‖ψ‖_1 and
  ‖ψ‖_{U*} ≥ c‖ψ‖_1/log(e/‖ψ‖_1) for ‖ψ‖_2 ≤ 1 (from Kislyakov's theorem; constructor_A Lemma 1.2). So (N_β) is the right hypothesis.
- (A6) U vs U^∞: for finite systems the two questions coincide (dilations); for countable systems U^∞ (L²-closed ball) follows
  from uniform finite-system bounds by weak compactness, U does not automatically (P014-Q4 issue; the source's C(T) trick is
  needed).

---------------------------------------------------------------------------------------------------------------------------

## §3. Known results (exact forms)

1. **Nazarov, L^p** (Part 2 Theorem, src L325–333): (B) + ‖ψ_j‖_q ≥ β ⟹ F with ‖F‖_p ≤ (3π/2)^{1−2/p}β^{−2} ≤ 5β^{−2},
   |(F,ψ_j)| ≥ a_j. Sharp up to constants (T = {1,2} example, src L336–370). For p = ∞: ‖F‖_∞ ≤ (3π/2)β^{−2} under (N_β).
2. **Bang's functional** (Part 3, src L464–573): B ⊂ H closed convex, 0 ∈ B ("standard"), P_B metric projection (1-Lipschitz,
   Lemma 1); Lemma 2: if P_{B'}f ∈ B + δB_H and P_Bf ∈ B' + δB_H then ‖P_Bf − P_{B'}f‖ ≤ (2‖f‖δ)^{1/2}. Φ_B(f) = ‖f‖² −
   ‖f − P_Bf‖²; Property: Φ_B(f) − Φ_B(f') ≤ 2(P_Bf, f − f') − ‖P_Bf − P_Bf'‖². Observation: at a sign-maximizer of Φ_B(f_ε),
   f_ε = Σε_ja_jψ_j, one has |(P_Bf,ψ_j)| ≥ ‖P_Bf − P_Bf'_j‖²/(4a_j), f'_j = f − 2ε̄_ja_jψ_j.
   **L^∞ case** (src L575–620): B = sB_{L^∞}, P_B = truncation, ‖P_Bf − P_Bf'‖² ≥ 4a_j²∫_Eψ_j², E = {|f|,|f'| ≤ s},
   μ(T∖E) ≤ 2/s²; s = 4/β gives |(P_Bf,ψ_j)| ≥ β²a_j/4, ‖F‖_∞ ≤ 16β^{−3}.
   **C(T) case** (src L621–709): B(δ) = conv{0, g_1..g_N} ⊂ sB_C, every P_Bf_ε within δ of B(δ); weights 1/(k(k+1)); result
   |(F,ψ_j)| ≥ (β²/16)a_j/k(a_j), k(a) = min{k : δ_k ≤ β²a²/32} arbitrary slowly growing ⟹ C(T) large.
3. **Nazarov, U(𝕋)** (Proposition, src L724–766): loss κ(a) = |log a|^{γ/2}, γ > 2 (see §1).
4. **Kislyakov's correction theorems** (exact statements, from the published abstracts):
   - S. V. Kislyakov, *Quantitative aspect of correction theorems*, Zap. Nauchn. Sem. LOMI 92 (1979), 182–191: for f ∈ L^∞(𝕋)
     and 0 < ε < 1 there is g ∈ U with mes{f ≠ g} ≤ Cε (abstract: "≤ C_ε") and ‖g‖_U ≤ C log(1/ε)·‖f‖_∞; **the factor log(1/ε)
     is best possible**; the scheme rests on a weak type (1,1) inequality for elements of U* (S. A. Vinogradov, via
     Carleson–Hunt).
   - Kislyakov, *Quantitative aspect of correction theorems. II*, Zap. Nauchn. Sem. POMI 217 (1994), 83–91: for 0 < ε ≤ 1,
     F ∈ C(𝕋), E = {F ≠ 0}, δ > 0 there is G ∈ U with |G| + |F − G| ≤ (1+δ)|F|, m{F ≠ G} ≤ ε·mE,
     ‖G‖_U ≤ const·‖F‖_∞(1 + log ε^{−1}).
   - Kislyakov, *A sharp correction theorem*, Studia Math. 113 (1995), 177–196: for ‖f‖_∞ ≤ 1 there is φ, 0 ≤ φ ≤ 1, with
     φf ∈ X, mes{φ ≠ 1} ≤ ε‖f‖_1, ‖φf‖_X ≤ const(1 + log ε^{−1}); X may be U^∞ (uniformly bounded Fourier sums).
   - L²-form used in the source: ‖f‖_∞ ≤ 1, δ ∈ (0,½) ⟹ g ∈ U, ‖f − g‖_2 ≤ δ, ‖g‖_U ≤ C log(1/δ) (from the 1994 form after
     replacing f by a continuous approximation; constructor_A Lemma 1.1).
   - **Sharpness mechanism** (elementary, constructor_A Lemma 1.4): ‖P_+g‖_∞ ≤ ‖g‖_U; for f = sgn(θ) the analytic projection has
     |P_+f| ≥ (1/π)log(1/|θ|) − C near 0, hence ‖g − f‖_2 ≤ δ forces ‖g‖_U ≥ c log(1/δ).
5. **Men'shov's correction theorem** (D. E. Men'shov, early 1940s; cited from memory, exact reference not re-checked, not used in
   proofs): every a.e. finite measurable f becomes, after a change on a set of arbitrarily small measure, a continuous function
   with uniformly convergent Fourier series.
6. **de Leeuw–Kahane–Katznelson** (C. R. Acad. Sci. Paris 285 (1977), A1001–A1003; general form in src L101–203): for
   orthonormal systems, if f_ε = Σε_ja_jψ_j admits (with positive probability) f_ε = g_A + h_A with ‖g_A‖_X ≤ A, ‖h_A‖_2 ≤ Δ(A)
   and ∫^∞ Δ(A)/A dA < ∞, then X is large ("minor corrections" iteration). Fails for non-orthogonal systems (src L236–248).
   For the trigonometric system and X = C(𝕋): every ℓ² sequence is dominated by |f̂(n)|, f continuous.
7. **U large for orthonormal systems with sup‖ψ_j‖_∞ = M < ∞** (src L92–94). Mechanism (reconstructed): Khinchine gives
   ‖f_ε‖_{exp L²} ≲ M, truncation at λ + Kislyakov with log(1/ε) = λ gives Δ(A) ≲ exp(−c√A), and item 6 applies.
8. **Ball's ℓ¹ plank theorem** (Invent. Math. 104 (1991) 535–543; src L902–913): any Banach X, ‖ψ_j‖_{X*} = 1, Σa_j < 1 ⟹
   ∃ f ∈ B_X with |(f,ψ_j)| ≥ a_j. For U this gives the ℓ¹ version of (Q) (constant ≲ log(e/β)/β by (A5)).
9. **Project results (verified: audit + blind reconstruction).** N140: H^∞(𝔻) is large in H² under (B_ℝ) + ‖ψ_j‖_* ≥ β with
   ‖F‖_∞ < 143β^{−4}, also in the real-part form |Re⟨F,ψ_j⟩| ≥ a_j; the disc algebra is large (paper/hinf-large Thms 1.2, 1.3).
   Consequence for this target: the space {F : F, F̃ ∈ C(𝕋)} (conjugate function continuous) is large under (B) + (N_β) — the
   "one conjugation" part of the U-norm is under control; U needs all modulated conjugations z^m P_+(z^{−m}·) at once.
   N141/N142 (paper/large-spaces): large ⟺ C-large; (D_c) ⟸ C-large; Q3 ⟺ FD-Q3 ∧ Q4; sections principle.
10. **Literature status:** STILL OPEN (openness check 2026-12-06; Verreault's survey, Bull. LMS 58 (2026) e70230, §5.3, reports
   no progress).

---------------------------------------------------------------------------------------------------------------------------

## §4. Case split / sub-questions (tractability)

- **(S1) Loss improvement** (main line of attack). U κ-large for κ = L^θ, θ < 1; or for κ = (log L)^θ; or for every unbounded κ
  (= full answer by the reduction in §2). The source's loss comes from a Markov-type constraint on the weights (cost
  Σw_k log(1/δ_k) < ∞ vs gain Σ_{k: δ_k ≲ a²} w_k), so any improvement must reduce the *cost* of the U-approximation, not the
  weights. Tractability: medium-low.
- **(S2) U^∞ (bounded partial sums) version.** Is U^∞ large? Its ball is L²-closed, so a Bang argument with a standard set
  B ⊂ C·B_{U^∞} would give U^∞-large, and the source's C(T) trick then gives U-large *without loss* (dilations are L²-dense in
  sB_{U^∞} with no norm loss). **Missing:** a lower bound ‖P_Bf − P_Bf'‖ ≳ a for the metric projection onto such B (the analogue of
  the truncation computation). Tractability: low (no explicit projection; same obstruction as F4 of hinf-large).
- **(S3) Subclasses of systems.** (a) orthonormal + bounded: known (item 7); orthonormal + sup‖ψ_j‖_p < ∞ for some p > 2:
  proved by the same scheme (constructor_A Theorem 6.1; probably folklore). (b) Bessel (non-orthogonal) + sup‖ψ_j‖_∞ ≤ M.
  (c) Bessel + sup‖ψ_j‖_p ≤ M for some p > 2. (d) spectral structure: ψ_j with pairwise disjoint frequency supports, or supported
  in lacunary/dyadic blocks, or trigonometric polynomials of controlled degree. (e) finite systems with constants independent
  of the number n of functions. Tractability: medium for (b)–(d).
- **(S4) Weaker norms.** U_sym (symmetric sums), U^∞ ∩ C, F ∈ U with ‖F‖_U ≤ C log-type bounds in n. Recorded only as weaker.
- **(S5) Negative direction.** A counterexample must defeat the known positive mechanisms: it needs non-orthogonal ψ_j that are
  not uniformly bounded (else (S3b) may apply), and must force every bounded solution to be L²-close (at precision a_j²) to
  functions with log-singular modulated conjugates at infinitely many scales. No candidate yet. Tractability: unclear.

---------------------------------------------------------------------------------------------------------------------------

## §5. Forbidden / false routes

- **(F1) Uniform approximation of the whole set of truncations.** Any argument that needs *every* truncation P_Bf_ε to lie
  within δ_j ≈ a_j² (in L²) of a fixed U-ball of radius o(log 1/a_j) fails: for single bounded functions (f = sgn θ) the cost
  log(1/δ) is necessary (Kislyakov sharpness, §3.4). The source's B(δ)-route therefore cannot give better than the
  Markov-type loss κ with ∫^∞dλ/κ(e^{−λ}) < ∞ (constructor_A Propositions 2.1–2.2).
- **(F2) Better weights** in Σ_k w_kP_{B(δ_k)}f with the triangle inequality for ‖·‖_U: loss ≥ that of (F1) (Markov); only
  log log improvements of γ > 2 ("hardly noticeable", src L755–757). Not a new result.
- **(F3) de Leeuw–Kahane–Katznelson minor corrections** for non-orthogonal systems: adding f_ε = Σ_{j∈J}ε_ja_jψ_j changes all
  coefficients (src L236–248). Must be combined with a Bang-type device, not used alone.
- **(F4) Projecting bounded solutions:** P_+ of an L^∞ solution is only BMOA; Riesz/partial-sum projections are unbounded on
  L^∞ and on C. Even the verified H^∞/disc-algebra solutions (one conjugation) need not have bounded partial sums.
- **(F5) U_sym results** do not answer the question as posed (A3).
- **(F6) Numerics** (finite systems, small n): evidence only, never proof; cannot detect slowly growing losses.
- **(F7) Lifted inf-projection with a fixed fiber measure** (constructor_A §3–§5): it gives functions with bounded partial sums
  for free, but its minimizers saturate on light fibers. The moment bound (M) and the near-orthogonal Bregman bound (B_⊥) fail
  numerically, and the construction loses the coefficient on an orthonormal pair (ratio about 5·10^{−4}). Do not try to prove
  (M) or (B_⊥) for (ν fixed, Φ_{α,s}).

---------------------------------------------------------------------------------------------------------------------------

## §6. Claims ledger (tags: [proved] with pointer / [conditional on X] / [numerical] / [failed] / [to prove])

After the first constructor_A pass (unaudited):

| # | Claim | Tag | Pointer |
|---|---|---|---|
| C1 | Basic facts: U^∞-ball L²-closed; dilations; real F suffices; L²-form of Kislyakov with ‖g‖_∞ ≤ 1; ‖ψ‖_{U*} ≍ ‖ψ‖_1 up to log; (D_c) holds for U | [proved] | constructor_A Lemmas 1.1, 1.2; A1 |
| C2 | Reduction: U large ⟺ κ-large for every unbounded nonincreasing κ | [proved] | constructor_A Lemma 1.3 |
| C3 | The source's route with optimal weights (loss 16β^{−2}/W(log(32e/(β²a²))), W integrable) and its barrier (never O(log 1/a)) | [proved] | constructor_A Props 2.1–2.2 |
| C4 | Transfer principle: a standard set B ⊂ M·B_{U^∞} with Bang increments ‖P_Bf − P_Bf'_j‖ ≥ c a_j ⟹ U^∞ (4M/c²)-large | [proved] (immediate from Bang's Observation, §3.2: \|(P_Bf,ψ_j)\| ≥ c²a_j/4); no such B is known (S2) | — |
| C5a | Subclass: U is C(p,M_0)-large for real orthonormal systems with sup‖ψ_j‖_p ≤ M_0, p > 2 | [proved] (probably folklore) | constructor_A Thm 6.1 |
| C5b | Loss improvement (S1) beyond log log factors | [failed] in this pass | constructor_A §2 |
| C6a | Lifting: ‖ΓF‖_∞ ≤ ‖F‖_U ≤ 2‖ΓF‖_∞; lifted inf-projection gives F* ∈ U^∞, ‖F*‖_U ≤ 2M, ε̄_jRe(F*,ψ_j) ≥ Br_j/(2a_j) | [proved] | constructor_A Lemma 3.1, 3.2, Thm 3.3 |
| C6b | Moment hypothesis (M) ⟹ U^∞ large (countable), U large (finite) | [conditional on (M)] | constructor_A Cor 3.4 |
| C6c | Obstructions: no nonconstant multipliers of R; one-fiber concentration defeats test functions | [proved] | constructor_A Lemmas 4.1, 4.2 |
| C6d | (M) and (B_⊥) fail for natural lifted functionals; the construction loses the coefficient on an orthonormal pair | [numerical] | constructor_A §5 |
| C6e | Missing lemma (B_⊥) for some lifted functional ⟹ U^∞ large for orthonormal systems with (N_β) | [conditional on (B_⊥)] | constructor_A Thm 7.1, §7 |
| Q | U large for Bessel systems with (N_β) | open | — |
