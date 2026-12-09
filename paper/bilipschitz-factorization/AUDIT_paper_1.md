# Paper audit 1 — paper/bilipschitz-factorization

- Paper: `main.tex` / `main.pdf`, "The quasiconformal factorization of Nazarov–Polterovich–Sodin is not uniformly
  bi-Lipschitz", 14 pp., commit c57f9973 (problem N082).
- md5 checked at the start (2026-12-08 22:17 UTC) and at the end (22:57 UTC) of this audit: `main.tex`
  57bb93b9808f4afaab1162b701f81289, `main.pdf` 74c974fa5ed82e2c4b7bc7e498464573. Both are as expected and unchanged.
- This audit is independent of paper audit 2 (not read). The earlier stub of this file was overwritten.
- Scratch outputs (small text files) are in `code_audit1/`: `compile_check.txt`, `reruns.txt`, `crossref_check.txt`,
  `arxiv_queries.txt`.
- Status: **COMPLETE**

## Verdict: PASS WITH FIXES

Every theorem, proposition, lemma and remark is correct as stated. Every proof is complete at the level of detail of a
research paper. I re-derived all displayed formulas and constants, including 1 − H_N and 1/N − 1/(N−1), the constant
4M/(πβ) in Theorem B, C_K, L′ with the thresholds 1/3 and 1/7, r₂, r₃, ℓ and a in Proposition 8.1, and the constant 2 in
Remark 8.2. There are four required fixes. They concern wording, credit and one quantifier; none changes a statement or
a proof.

1. **R1, R2.** The abstract and the paragraph after Theorem D say that the phase of the Beltrami coefficient of every
   admissible map is forced. This contradicts the paper's own Remark 3.3(a). The amplitude κ is complex, so writing
   μ_h = κ·\overline{u_z}/u_z restricts nothing; the content of Theorem D is the linear condition (b). As written, the
   sentence suggests that the obstruction of Theorem B applies to all admissible maps, which §1.4 and Remark 7.6
   correctly deny.
2. **R3.** §1.5 credits NPS with the observation that solutions of div(φ²∇u) = 0 give a Beltrami equation with
   coefficient m·\overline{u_z}/u_z. This is the classical stream-function and Stoilow reduction (Bers–Nirenberg,
   Bojarski), which is already used in the cited [AM].
3. **R4.** In Remark 8.2 (the missing lemma for Problem 2), the hypothesis λ_δ ≥ c₀ must hold with c₀ independent of
   N. Otherwise the stated conclusion "M₁ independent of N" does not follow.

The main result is correctly scoped. The paper refutes only (BL_NPS), says plainly that the question of NPS remains open,
and states both open problems precisely (Problem 2 after R4). The quotation of the question is verbatim and correctly
located. The bibliography is correct (15 DOIs and 6 arXiv versions checked). The writing rule is satisfied. A fresh
build is identical to the committed PDF up to dates and /ID, and the four scripts in `code/` reproduce their committed
outputs.

## Required fixes

### R1. Abstract (`main.tex` l. 51), in the sentence "We also describe all admissible factorizations for a fixed φ (…)"

Old:

```latex
(the phase of the Beltrami coefficient is forced, and its amplitude is constrained only by a linear condition)
```

New:

```latex
(they are parametrized by a complex amplitude subject to a pointwise bound and a linear condition)
```

Reason. By Theorem D(i)(c), μ_h = κ·\overline{u_z}/u_z with κ = (1−c)/(1+c̄), and κ is not real in general. Remark
3.3(a) gives c = 1 + iα and κ = −iα/(2−iα) for F = Re z, with the admissible affine map z + κz̄. Off Crit(u), every μ with
|μ| ≤ k can be written as κ·\overline{u_z}/u_z by setting κ := μ·u_z/\overline{u_z}. So the factorization by itself
forces nothing: arg μ_h = arg κ − 2 arg u_z is free pointwise. The admissible maps are restricted only by the pointwise
bound (a), which is equivalent to |κ| ≤ k, and by the linear condition (b). `STATUS.md` (flagged item 1) also records
that the "forced phase" part is "nearly a tautology". The new text agrees with §1.4 ("parametrized by an amplitude c
subject to a linear constraint").

### R2. §1.3, paragraph after Theorem D (`main.tex` l. 150)

Old:

```latex
So for a fixed $\varphi$ the Beltrami coefficient of every admissible quasiconformal map has the phase $\overline{u_z}/u_z$; only the amplitude $\kappa$ is free, subject to the linear condition (b). The phase depends on $\varphi$ through $u=F/\varphi$.
```

New:

```latex
So for a fixed $\varphi$ the Beltrami coefficient of every admissible quasiconformal map has the form $\kappa\,\overline{u_z}/u_z$, where the amplitude $\kappa$ is complex in general (Remark~\ref{rem:freedom}(a)) and is constrained only by $|\kappa|\le k$ and by condition (b), which is linear in $c$. The factor $\overline{u_z}/u_z$ depends on $\varphi$ through $u=F/\varphi$.
```

Reason: as for R1. Per the fix map in `STATUS.md`, this sentence implements the hostile audit's "for fixed φ" fix, and
Remark 3.3(a) implements the blind reconstruction's point (H1 §1.3) that κ need not be real. The two upstream fixes were
applied without being reconciled.

### R3. §1.5 (`main.tex` l. 171), credit for the Beltrami reduction

Old:

```latex
is the observation of \cite[proof of Lemma~3.4]{NPS} (see also \cite[subsection ``Quasiconformal change of variables'']{LMNN})
```

New:

```latex
is classical (see, e.g., \cite{AM}); it is used in \cite[proof of Lemma~3.4]{NPS} (see also \cite[subsection ``Quasiconformal change of variables'']{LMNN})
```

Reason. For div(σ∇u) = 0, the stream function ṽ (∇ṽ = Jσ∇u) makes f = u + iṽ a solution of f_z̄ = μ f_z + ν·\overline{f_z}.
The Stoilow representation f = F∘χ with μ_χ = μ + ν·\overline{f_z}/f_z is classical (Bers–Nirenberg 1954, Bojarski
1957). For σ = φ²I one has μ = 0, ν = (1−φ²)/(1+φ²) = m and f_z = (1+φ²)u_z, so μ_χ = m·\overline{u_z}/u_z, exactly the
coefficient in question.

[AM] (Alessandrini–Magnanini 1994, already in the bibliography) uses the stream function and the representation
u = (harmonic)∘χ to define geometric critical points. I confirmed this second-hand through Alessandrini–Nesi
(arXiv:1810.03003, §2). They cite [AM] for the stream function and call the Stoilow representation "a classical
well-known fact"; their Ann. Mat. Pura Appl. paper on globally diffeomorphic σ-harmonic mappings states the formula for
μ_χ.

NPS themselves do not claim the observation: their introduction says the reduction to harmonic functions "is borrowed
from Nadirashvili's paper". The hostile audit pointed to Bers–Nirenberg and Alessandrini–Nesi (`STATUS.md`, flagged item
6), but neither is cited. The fix keeps the citations of NPS and LMNN for the use of the reduction in this setting.

### R4. Remark 8.2 (`main.tex` l. 508), hypothesis of the missing lemma

Old:

```latex
Suppose moreover that $\lambda_\delta\ge c_0>0$ for all small $\delta$ and all choices of $\gamma$.
```

New:

```latex
Suppose moreover that $\lambda_\delta\ge c_0>0$ for all $N\ge2$, all choices of $\gamma$ and all small $\delta$, with $c_0$ independent of $N$ and $\gamma$.
```

Reason. The sketch bounds the renormalized blow-ups by L/c₀, concludes "Re log ∂_zΦ_b(1) ≤ M₁ on |b| = β, with M₁
independent of N", and then lets N → ∞ ("which fails for large N"). Since M₁ depends on L/c₀, it is independent of N only
if c₀ is. "The setting of §7.1" has a fixed N, so the hypothesis as written allows c₀ = c₀(N), and then no contradiction
follows. L is already uniform by the hypothesis of Problem 2. The threshold for δ may depend on N and γ.

## Optional suggestions

- **O1.** Abstract (l. 51): change "The proof rests on a residue formula" to "The first proof rests on a residue
  formula". The second proof (§7.3) uses neither Theorem B nor Theorem C.
- **O2.** §1.5: in addition to R3, cite Bers–Nirenberg (1954) and Bojarski (1957) directly, and mention that NPS
  attribute the reduction to Nadirashvili. After R3 the sentence cites [AM] twice, and the final "see also \cite{AM}"
  could be merged with the first.
- **O3.** Remark 8.2: the lower bound for |g′(Φ_b(0))| also uses that H̃ is K-quasiconformal on ℂ. Together with
  H̃(0) = 0 and max_{|ζ|=1}|H̃| = 1, this gives dist(0, ∂H̃(D(0,4))) ≥ c(K). A few words would make this explicit.
- **O4.** Lemma 2.2(a): because ‖B‖_{L²→L²} = 1 and all terms vanish outside D(0,R₀), the Neumann series converges in L²
  for every |b| < 1 directly. Letting p → 2 is needed only to identify σ_b with the L^p solution of (S3).
- **O5.** Remark 3.3(b): state that ε < (1−k_φ)/2, so that k = (k_φ+ε)/(1−ε) < 1.

## 1. Line-by-line mathematical checks

I read the whole paper and checked the hypotheses of every cited fact where it is used. I found no mathematical error.
Below are the checks for the priority items, followed by the rest.

### 1.1 Items checked by the hostile audit only

**Theorem B (§6).**
- The nearest zeros of G_N to 1 are at distance 2 sin(π/N). So ν_N is real-analytic in D(0,ρ) and D(1,ρ) with
  ρ = sin(π/N), and Lemma 2.2(c) applies with R₀ = 4.
- D(0,4) contains Z(G_N) ∪ {0,1}, so by Theorem C, f′(0) = B_{D(0,4)}ν_N(1) − B_{D(0,4)}ν_N(0) = 1 − H_N + 1/(N(N−1)),
  and |f′(0)| ≥ H_N − 2. For N = 2 this bound is vacuous, which is harmless.
- h_γ = g∘Φ_b by (S2). By Lemma 2.2(b), h_γ is C¹ near 0 and near 1 with |μ| = β there. Hence |Dh| = (1+β)|h_z| ≤ L and
  ℓ(Dh) = (1−β)|h_z| ≥ 1/L, which give |log|h_z|| ≤ log L.
- Lemma 2.1 gives |Re f| ≤ 2 log L + C_K = M on |b| = β, and by the maximum principle on |b| ≤ β.
- T(w) = tan(πw/(4M′)) maps {|Re w| < M′} onto 𝔻 with T(0) = 0 and T′(0) = π/(4M′). The Schwarz lemma gives
  |f′(0)| ≤ 4M/(πβ), which contradicts (1.4).
- Remark 7.4 (N ≈ L^{8/(πβ)}e^{4C_K/(πβ)}) follows from H_N = log N + O(1).

**Proposition F (§3).**
- From u_z = e^sG with G = (z−z₀)^jG₁, μ_F = m e^{−2i Im s}(\overline{G₁}/G₁)e^{−2ij arg(z−z₀)} on V∖{z₀}.
- For a C¹ orientation-preserving map with invertible differential, h_z ≠ 0 and μ_h is continuous. Equality a.e. with
  the continuous μ_F on V∖{z₀} is then equality everywhere there, and m(z₀) ≠ 0 rules out a limit at z₀.
- Existence: by Poincaré's inequality with the first Dirichlet eigenvalue j_{0,1}², ∫|∇f|² − ∫qf² ≥
  (1 − ‖q‖/j_{0,1}²)∫|∇f|². The Lax–Milgram step, the infinite-dimensional solution space, the three linear conditions,
  and non-constancy of u (u(z₀) = 0 and F ≢ 0) are all correct.
- φ ≡ 1 on ½𝔻 forces q ≡ 0 there. For q ≡ λ, F = Re 𝓔₂ works.

**Proposition 8.1 and the paragraph after it (§8).**
- Mori with K₀: |h⁻¹(w)| ≤ 16|w|^{1/K₀} < 1/2 for |w| < r₂ = 32^{−K₀}, and |h(z)| ≤ 16 r₃^{1/K₀} = r₂/2 for
  |z| ≤ r₃ = (r₂/32)^{K₀}.
- Area(h(E)) ≤ L²Area(E) on ½𝔻 (J_h ≤ |Dh|²). Also h({F>0}∩½𝔻) ⊃ {U>0} ∩ D(0,r₂), and U₂(0) = u(0) = 0.
- [NPS, Theorem 2.2] is applied within its hypotheses (statement checked in NPS arXiv v2).
- Since 2^{−ℓ}/2 ≤ r₃ for ℓ = ⌈log₂(1/(2r₃))⌉, telescoping gives β(𝔻,U₂) ≤ ℓβ(F) + log(C_*/c_*). Then
  log β*(𝔻,U₂) ≤ (1 + log(ℓ+a+3)) log β*(F) because log 3 > 1.
- The definitions of β(F) and β*(F) agree with [NPS, Theorem 3.2].
- The paragraph after the proof matches NPS: Theorem 1.4 comes from Theorem 3.2 via Lemma 5.3 and Theorem 4.1, and the
  exponent K comes from Astala's theorem (3.8) in the proof of Lemma 3.9 (NPS, PDF text). With c/log β* in place of
  Theorem 3.2, the same derivation gives a/log λ, once ρ₀ in NPS Lemma 5.3 is small enough that the rescaled potential
  has norm at most ε₁.
- A positive answer to Problem 2 gives (Lip): F(0) = 0 and F ≢ 0 force F/φ to be non-constant, and the NPS solution φ
  takes values in [1 − c₁ε₁, 1].

**Theorem D, constraint (b) and the converse (§3).**
- (i): with c = −iṽ_z̄/\overline{u_z} one gets w̃_z = (1+c̄)u_z and w̃_z̄ = (1−c)\overline{u_z}, so |1−c| = |μ_h||1+c|,
  c ≠ −1, and ∂_z(c\overline{u_z}) = −(i/4)Δṽ.
- (ii): V = 2ic\overline{u_z} satisfies ∂_zV = ½(div V + i curl V) and curl V = 4 Re ∂_z(c\overline{u_z}) = 0. The
  distributional Poincaré lemma in 𝔻 gives ṽ ∈ W^{1,2}_loc with ṽ_z̄ = ic\overline{u_z}; then (S1) and (S2) finish.
- (iii): c = (1−2κ+|κ|²)/(1−|κ|²) follows from κ(1+c̄) = 1−c and its conjugate. For c = φ², Re ∂_z(φ²u_z̄) =
  ¼ div(φ²∇u) = 0 and κ = m.
- c is determined by (U,h) because W is determined by U up to an imaginary constant, so "parametrized" is accurate.
- Remark 3.3(a): w̃ = ((2−iα)/2)(z+κz̄). Remark 3.3(b): c\overline{u_z} = φ²u_z̄ + \overline{AG}, and (a) with
  k = (k_φ+ε)/(1−ε) reduces to 1 + φ² ≥ 1 (see O5).

### 1.2 Item checked by the blind reconstruction only: second proof of Theorem A (§7.3)

- Lemma 7.5: K_n is compact with connected complement and contains \overline{D(0,½)}, so the Runge polynomials Q_n are
  non-constant for large n. ν_n → (1−w)/(1−w̄) a.e., and (S4) passes M-bi-Lipschitz bounds to the limit.
- With α = 2b/(1−b): α/(2+α) = b, and α > −1 ⇔ b > −1. The map f(w) = 1 + g_α(w−1) has f(0) = 0, f(1) = 1 and
  μ_f = b(w−1)/(w̄−1), and |f(w)−1| = |w−1|^{1+α}.
- In the proof, b = m(z*) is real, as Lemma 7.5 requires. A = H∘(f^{b\overline Q/Q})⁻¹ is affine with a₀ = 0 and
  |a₁| = |H(1)| ∈ [1/L, L], so f is L²-bi-Lipschitz, contradicting M = L².

### 1.3 Lemma 2.2 write-up and the writer's additions

**Lemma 2.2.**
- (a) is correct; it uses holomorphy into L², not into a fixed L^p (see O4).
- (b): I re-derived (I−μ₁B)(τ_tσ₁−σ₁) = (τ_tμ₁−μ₁)(1+Bτ_tσ₁). With τ = ∂_zμ₁ + μ₁Bτ, both e^ω and ∂_zΨ_b solve
  ∂_z̄X = ∂_z(μ₁X) with X − 1 ∈ L^p. Their difference Y satisfies Y = B(μ₁Y) because Y − B(μ₁Y) is entire and in L^p,
  so Y = 0 since ‖Bμ₁‖_p < 1.
- Still in (b): |ω| ≤ C_r gives Λ_r = e^{C_r}/(1−r). g_b is principal with dilatation ≤ ((1+r)/(1−r))², and its
  coefficient is supported in Ψ_b(D(0,R₁)). The discs of radius ρ/(4Λ_r) lie in V, and Cauchy's estimates give the C¹
  bounds.
- (c): the averages A_ε are holomorphic, A_ε → ∂_zΦ_b(z_*) uniformly on |b| ≤ r, and A_ε′(0) → Bν(z_*).

**Writer's additions.**
- Lemma 2.1: Bieberbach for (g(w+dζ)−g(w))/(d g′(w)) gives |g″/g′| ≤ 4/d, and k_{D(0,4)}(0,1) ≤ log(4/3).
- Lemma 2.3: correct.
- Lemma 4.1: D(0,1−ε) ⊂ Ω ⊂ D(0,1+ε); dist(x,∂Ω) ≥ (1−3ε)/2 on E; the Schwarz lemma gives |A(x)| < ρ; Koebe gives
  |f′| ≤ 4(1+ε)/(1−ρ²) on D(0,ρ). Proposition E(c) needs ε < 1/3, and 2|b|/(1−|b|) < 1/3 ⇔ |b| < 1/7.
- Remark 4.2: (g_α)_z = (1+α/2)|z|^α and (g_α)_z̄ = (α/2)|z|^α z/z̄. The heuristic integrand −(1/π)|1−w|⁻² integrates
  to −log N + O(1) over the half-annulus.
- Remark 7.6: |φ₁−1| ≤ 4C‖q‖. Remark 7.4: correct.
- Formulations of the variants: (BL) ⇒ (Lip) holds once Cε₁ < 1.
- Generality of Theorem A: z* exists in ½𝔻, and the examples I₀(√(−λ)|z|) and J₀(√λ|z|) (with √λ < j_{0,1}) are
  positive and bounded above and below on 𝔻.

### 1.4 Theorem C and Remark 5.2 (§5)

- ∂_w̄Φ = ν/(w−z₀)². On the outer circle Φ equals a rational function with all poles in D that is O(|w|⁻³) at ∞.
- On the circle around z₀, ∮ \overline{(w−z₀)}^{N₀+1}(w−z₀)^{−N₀−2}dw = i∫e^{−i(2N₀+2)θ}dθ = 0, so the contribution is
  O(δ). The circles around the other zeros contribute residue terms plus O(δ²).
- The prefactor is −(1/π)·(−1/(2i))·2πi = 1.
- Ring with a gap: G_N′(a) = N/(a(a−1)); (a−1)Σ_{m<N} m a^m = N; the orthogonality relations; the brackets −1 + l/N
  and 0; result 1 − H_N. At 0 the result is 1/N − 1/(N−1).
- Remark 5.2: the Beta integral (−1)^M a^{N+M+1}N!M!/(N+M+1)! and the residue
  (−1)^{M−1}(N+M)!/((N+1)!(M−1)!) a^{−N−M−1} give −(ā/a)^{N+M+1}M/((N+1)(N+M+1)).

### 1.5 First proof of Theorem A and Lemmas 7.2, 7.3

- Lemma 7.2: the recursion 4(k+1)(j+k+1)e_{k+1} = −λe_k, the bounds via e^x − 1 ≤ xe^x, and the Bessel form
  j!(2/√λ)^j e^{ijθ}J_j(√λ r) are correct.
- Lemma 7.3(a): the O(δ²) remainder and the O(δ) error in ∂_ζU_δ are correct.
- Lemma 7.3(b): scaling preserves L-bi-Lipschitz bounds and |μ| ≤ k_φ. Arzelà–Ascoli, invariance of domain together
  with the lower bound (H(ℂ) = ℂ), and Lemma 2.3 on D(0,T) complete the argument.
- First proof: sgn(m(z*))e^{−2iα} = e^{iγ} gives m(z*)\overline{P′}/P′ = βe^{iγ}ν_N, and the restriction to D(0,4)
  contradicts Theorem B. The K and C_K of (1.4) are the ones for β = |m(z*)|.

### 1.6 Proposition E (§4)

- (a): Θ′ = Re((1−w)/(1+w)) = (1−|w|²)/|1+w|² > 0 and |h_z| = |1+w|^{−(n−1)/n}, so |Dh| ≤ L_b and ℓ(Dh) ≥ 1/L_b.
  Uniqueness up to affine maps follows from (S2).
- (b): with E = e^{\bar Λ \bar z − Λz}, h_z = 1/(1+b′E) and h_z̄ = bE/(1+b′E). h − z is bounded, so h is proper, a
  covering map, and hence a homeomorphism.
- Natural parameter: ζ = z^n/n turns h^n = z^n + b\bar z^n into ζ ↦ ζ + bζ̄.

### 1.7 Cited analytic-dependence and distortion facts

- (S1): [AB] and [AIM, Theorem 5.3.2]. Theorem 5.3.2 is the existence and uniqueness of the principal solution for
  compactly supported μ; this is confirmed by [LMNN] and by a second work citing it. The normalized solutions f^μ are
  covered by [AB] and [Ah, Ch. V], so the joint citation is fine.
- (S2): [AIM, Theorem 5.5.1] is the Stoilow factorization for two solutions with the same coefficient, one of them a
  homeomorphism (confirmed by [LMNN] and by a second citing work).
- (S3): ‖B‖_p → 1 follows from Riesz–Thorin interpolation. The bound |𝒞f| ≤ C_{p,R}‖f‖_p follows from Hölder with
  p′ < 2. The Neumann series is standard.
- (S4): standard. The argument for the convergence of inverse maps is correct.
- Ahlfors–Bers holomorphic dependence, holomorphy into L² and the localization are handled in Lemma 2.2 (§1.3 above).
- Gehring–Osgood [GO, Theorem 3]: proper subdomains of ℝⁿ, c = c(n,K) and exponent α = K^{1/(1−n)}, which is 1/K for
  n = 2. Confirmed by three independent citing works. In the plane the qc constant is the usual maximal dilatation, so
  the exponent is right.
- Koebe in distance form [Pom, Corollary 1.4], ¼(1−|z|²)|f′(z)| ≤ d_f(z) ≤ (1−|z|²)|f′(z)|: confirmed by three citing
  works, one of which quotes it verbatim.
- Bieberbach |a₂| ≤ 2: standard.
- Mori's inequality with constant 16 is [NPS, (3.7)] (checked in the NPS PDF text).

### 1.8 Remark 8.2 (missing lemma)

- Renormalization: |D(·)| = |Dh_δ|/λ_δ ≤ L/c₀, and the maximum modulus on \overline{𝔻} is 1.
- The limit is quasiconformal on ℂ and equals g∘Φ_b on D(0,4) (Lemma 7.3(a) and Lemma 2.3). The lower bound for
  |g′(Φ_b(0))| is correct (see O3), and Lemma 2.1 then bounds |g′(Φ_b(1))| from below.
- Carathéodory's inequality |a₁| ≤ 2(A − Re a₀)/R gives the constant 2 in H_N − 1 ≤ 2M₁/β.
- ∂_b log ∂_zΦ_b(1) at b = 0 equals B_{D(0,4)}ν_N(1) = 1 − H_N.
- The only gap is the uniformity in N (R4).

## 2. Completeness, scope and open problems

- **Upstream fixes.** I checked every item of the fix map in `STATUS.md` ("Audit fixes and where they are applied", and
  the mapping of constructor, blind and hostile items) against the text. All are applied at the stated places,
  including:
  - Lemma 2.2(a)–(c) (hostile F7);
  - Lemma 2.3 (F6);
  - Lemma 2.1 and (S5) (F8);
  - M = 2 log L + C_K in (1.4);
  - φ bounded above and below with k_φ = sup|m| in Definition 1.3 and Theorem A;
  - |b| < 1/7 in Proposition E(c);
  - the existence statement in Proposition F;
  - |φ₁ − 1| ≤ 4C‖q‖ in Remark 7.6;
  - Proposition 8.1, Problem 2 and Remark 8.2 (hostile §8);
  - the second proof (blind H5).

  The one exception is the unreconciled pair hostile §1 / blind H1 §1.3 (R1, R2). The items listed as "not included" in
  `STATUS.md` are indeed absent, including the heuristic exponent that the hostile audit judged wrong.
- **Nothing beyond the verified scope.**
  - Theorem A and the abstract claim only that the NPS map, and indeed every NPS-type map, fails to be uniformly
    bi-Lipschitz, which is (BL_NPS).
  - §1.4, Remark 7.6 and the paragraph after Problem 1 say that this does not answer (BL), (C¹) or (Lip). §1.4 adds that
    "Theorem A does not show that the double logarithm … is necessary".
  - Proposition F concerns NPS-type maps only.
  - §9 says that no proof uses the numerics.
  - The only overstatement is the "forced phase" wording (R1, R2).
- **Open problems.**
  - Problem 1 is (BL) and (C¹), the interior version of the question (the "(Q2-int)" of the notes). It is stated
    precisely, with the interior restriction justified ("which suffice for the application").
  - Problem 2 is the one-sided bound |Dh_F| ≤ L on ½𝔻 for the NPS map with the NPS solution φ. It is precise, and
    Proposition 8.1 shows that it suffices (see §1.1).
  - Remark 8.2 states the missing lemma, λ_δ ≥ c₀; it is precise after R4. The heuristic for it is labelled as such
    ("We have not proved this lower bound").

## 3. The question

- The quotation in §1.1 agrees verbatim with NPS §7.1, "Quasi-conformal or C¹-smooth?" (NPS TeX and arXiv v2 PDF,
  p. 30). This includes "(or Lipschitz)", the display ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖), "Theorems 1.4 and 3.2" and "in view of
  Theorem 1.5".
- The location given ("§7.1 … p. 30 of arXiv:math/0402412v2") is correct. The bibliography entry says that section,
  result, equation and page numbers refer to arXiv v2. I did not check the numbering of the journal version.
- The p. 5 quotation ("The double logarithm term is the price we pay … only Hölder") is verbatim. So are the [LM]
  quotations, including the original "price payed", and "it depends on the auxiliary function".
- **Role.** NPS Theorem 1.4 (a/(log λ·√(log log λ))) and Theorem 1.5 (C/log λ on 𝕊²) are reported correctly. The claim
  that a Lipschitz h would remove √(log log λ) is NPS's own; the paper makes it precise with Proposition 8.1 without
  overclaiming ("We stress that neither (BL) nor (Lip) is known"; "We do not answer the question").

## 4. Credits and novelty

- **Proposition E.** (a) is credited as the local form of a Teichmüller map with quadratic differential z^{2(n−1)}dz²
  [Str], and the natural parameter is checked in §1.6. (b) is "a one-variable example". The paper says both are "known in
  substance". The uniformity of the constants in n and Λ is claimed only as "elementary, and we did not find it stated".
  This is appropriate.
- **Proposition F** is called an elementary observation. The analogy with Teichmüller maps is supported by a verbatim
  quotation from [MY, §1], which I checked in the arXiv source.
- **Other quotations.** The [MOV, §1] quotation and the description of the MOV criterion are accurate. The account of
  the Teichmüller–Wittich–Belinskiĭ and Gutlyanskiĭ–Martio theorems through [Sh] is fair.
- **Theorem D.** The parametrization by c is reasonably described as elementary and not found in the literature. The
  underlying reduction is classical (R3). The similarity principle is credited to Bers and Vekua [Ve].
- **My own literature search.**
  - Seven web searches: the NPS factorization together with bi-Lipschitz/Lipschitz/C¹; the NPS §7.1 question;
    regularity of the Stoilow factor of σ-harmonic functions at critical points; the Beurling transform of
    \overline{P′}/P′, residues and harmonic numbers; and the three locator checks of §5.
  - Thirteen arXiv API queries, two of which are control queries with non-zero counts (`code_audit1/arxiv_queries.txt`).
  - Sources and abstracts of works that cite NPS: Roy-Fortin, arXiv:1408.7101v2 (uses the factorization for
    Schrödinger equations with small potential; its TeX source contains no statement on Lipschitz or C¹ regularity of h);
    Logunov–Malinnikova [LM]; [LMNN]; Wang, arXiv:2609.11444v2 (2026; positivity sets of harmonic functions for n ≥ 3,
    not concerning the planar eigenfunction factor).
  - The σ-harmonic literature (Alessandrini–Nesi) proves C^{1,α} regularity of the Stoilow factor only where ∇u ≠ 0.
  - Result: I found no work that states that the NPS map is not bi-Lipschitz or not C¹, and none that addresses NPS
    §7.1. The novelty statement in §1.5 ("Theorems A–C are new as far as we can tell") is supported and suitably hedged.

## 5. Bibliography

- **DOIs.** All 15 DOIs in the 18 entries (all except [MY], [Ru] and [Ve]) were resolved through the Crossref API;
  results are in `code_audit1/crossref_check.txt`. Title, authors, journal or series, volume, issue, pages and year agree
  in every case. The only date differences are online dates: [AIM] 2008-12-31 online versus print year 2009 (as cited),
  and [LMNN] 2025-06-25 online versus issue 241(2), 2025 (as cited).
- **arXiv identifiers.** All six are the current versions according to the arXiv API: [LM] 1908.01639v1, [LMNN]
  2007.07034v1, [MOV] 0802.1185v2, [MY] 2607.04051v1, [NPS] math/0402412v2 and [Sh] 1802.09137v2.
- **Locators checked.**
  - [NPS]: Theorems 1.4, 1.5, 2.2, 3.2 and 4.1; Lemmas 3.3, 3.4, 3.9 and 5.3; (3.7); §3, §5 and §7.1; pp. 5 and 30.
  - [GO, Theorem 3], [Pom, Corollary 1.4], [AIM, Theorem 5.3.2] and [AIM, Theorem 5.5.1]: correct, through citing works
    (§1.7).
  - Quotations: [MOV, §1], [MY, §1], [LM], and the subsection title in [LMNN].
- **Book citations (not accessed; flagged).** [Ah, Chs. II, III, V], [AIM, Chs. 4, 5], [LV], [Ru, Ch. 13] (Runge's
  theorem), [Str], [Ve], [Pom, Ch. 1] (Bieberbach), [AB] and [Ast] are cited by chapter or without locator for standard
  facts. Each such use is a textbook statement, and the chapters are plausible. [AM] is cited for its subject; R3 adds a
  use that I confirmed through Alessandrini–Nesi.

## 6. Author line, acknowledgment, writing rule

- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 44), exactly "Curated by Paata
  Ivanisvili". The PDF metadata (fresh build and committed PDF) give Author "Curated by Paata Ivanisvili", the full
  title, and empty Creator and Producer.
- The acknowledgment (l. 534–535) is the paper's final line before the bibliography and its only mention of software
  tools. I searched `main.tex` and the PDF text for company and product names: the only other hits are "Mathematical" in
  two bibliography entries, which are false positives. There are no e-mail addresses in `main.tex`, the PDF text,
  `code/` or `STATUS.md`.
- This report and `code_audit1/` contain no company names and no e-mail addresses.

## 7. Compile and code

- **Build directory.** My first build directory in /tmp was later overwritten by an unrelated job; its PDF then carried
  another paper's title. I discarded it, and all evidence below comes from a uniquely named directory.
- **Compile.** Four LaTeX passes (nonstopmode, halt-on-error, nice 10, timeout 600) all exit with 0. `main.log`
  contains no warnings, no undefined references or citations, no overfull or underfull boxes and no rerun request (the
  one pattern match is the banner of the `rerunfilecheck` package). The PDF has 14 pages and the metadata of §6.
- **Comparison with the committed PDF.** After neutralizing the two date strings and the /ID array, the fresh PDF is
  byte-identical to the committed `main.pdf` (both are 444211 bytes), and the extracted text is identical
  (`code_audit1/compile_check.txt`).
- **Code reruns** (2 threads, nice 10, timeout 600; `code_audit1/reruns.txt`). `residue_formula.py`, `exact_models.py`,
  `pv_quadrature.py` and `beltrami_fft.py` all exit with 0. Their outputs are identical to the committed
  `*_output.txt`, except for the runtime lines; `exact_models` is byte-identical.
- **§9 numbers against the outputs.**
  - (a) Maximal deviations are 1.6·10⁻⁵⁰ (ring) and 5.6·10⁻⁵⁰ (two-level), against the stated 2·10⁻⁵⁰ and 6·10⁻⁵⁰.
  - (b) The ring values agree to about 10⁻⁶ (stated 2·10⁻⁶). The control disc D(1,0.9) gives −0.970766 (stated −0.9708).
    Two-level cases agree to ≤ 3.7·10⁻⁷ and random polynomials to ≤ 9.8·10⁻⁷ (stated 10⁻⁶).
  - (c) The bi-Lipschitz ratios lie inside [1/L_b, L_b]. The Bessel identity holds to ≤ 1.1·10⁻¹⁴ (stated 2·10⁻¹⁴) and
    the Helmholtz residual is ≤ 2.5·10⁻⁹ (stated 3·10⁻⁹).
  - (d) The linear coefficients agree to 1.3·10⁻⁴ for N ≤ 16 and 1.3·10⁻³ for N = 32, as stated. Every entry of the
    table agrees to the three printed decimals.
  - The claim that B(ν_Nχ)(z₀) equals (1.6) for radial χ follows from writing χ = ∫₃⁴(−χ′(r))𝟏_{D(0,r)}dr and the
    independence of B_{D(0,r)}ν_N(z₀) from r (Theorem C).

## Confirmation round (revision 1)

- Revision 1, commit cf5e1ae3. md5 checked at the start (2026-12-08 23:35 UTC) and at the end (23:59 UTC) of this
  round: `main.tex` bb57264343313c659bc6147d7f6b4f2d, `main.pdf` 44f71c04b8b846f7b684dd492b1e0486, both as stated, and
  the PDF has 14 pages. There is no committed change to the paper directory after cf5e1ae3.
- Read: `REVISIONS.md` and `git diff c57f9973 cf5e1ae3 -- main.tex` (18 insertions, 9 deletions). I did not read the
  second audit's report beyond what `REVISIONS.md` quotes, and I did not read `code_audit2/`.
- All scratch work of this round is in a uniquely named /tmp directory. The only file edited is this report.

### Verdict: PASS

R1–R4 are applied correctly, including the merged R3/O2 text. Every other change is correct and adds no error or
overclaim. The table is now preceded by an accurate statement of its grid dependence and is still presented as evidence
only; finer grids that I ran confirm that statement. The build, metadata, author line, acknowledgment and code reruns are
clean. No required fix remains.

### (1) Required fixes R1–R4

- **R1** (abstract, l. 51): the new parenthesis is present verbatim, and "the phase … is forced" no longer appears in
  the paper.
- **R2** (l. 150): present verbatim.
- **R3 merged with O2** (l. 171). R3's wording is kept ("is classical (…; see, e.g., [AM], …); it is used in [NPS,
  proof of Lemma 3.4] (see also [LMNN, …])"). The O2 additions are correct:
  - [BN] and [Bo] are now cited directly. The former second citation of [AM] is merged into the first and describes
    [AM] accurately (critical points of solutions of elliptic equations in divergence form in the plane).
  - The Nadirashvili sentence is accurate. On p. 4 of arXiv v2 (the sentence lies between the page-3 and page-4 markers
    of the PDF text), NPS describe how {f_λ > 0} is carried to {u > 0} by a K-quasiconformal homeomorphism and add "This
    idea is borrowed from Nadirashvili's paper [N]". Their [N] (Ann. Inst. Fourier 41 (1991), 259–265) is the new [Na].
  - The sentence on the similarity principle is split off but otherwise unchanged.
  - Bibliography. [Na] agrees with Crossref for doi:10.5802/aif.1256 (title, author, journal, volume 41, issue 1, pages
    259–265, year 1991). [BN] agrees with an independent reference list (arXiv:1004.4527, ref. [9]: Trieste 1954,
    proceedings 1955, pp. 111–140), which also attributes the reduction to Bers–Nirenberg and Bojarski. [Bo] agrees with
    MR0106324 (Mat. Sb. (N.S.) 43(85) (1957), 451–503) and with published citations of the English translation as
    Report 118 of the Department of Mathematics and Statistics, University of Jyväskylä, 2009. The three entries are in
    alphabetical order and all are cited, and the log reports no undefined citations.
- **R4** (Remark 8.2): present verbatim. The sentence is on l. 509; my R4 said l. 508, the line of `\begin{remark}`.

### (2) Other changes

- **Abstract (O1).** "The first of our two proofs rests on a residue formula" is correct: the second proof (§7.3) uses
  neither Theorem B nor Theorem C.
- **§1.2, range of q (second audit's R2).** This change is correct and fixes a real gap that I had missed. In revision 0,
  Definition 1.3 required a positive solution of (1.1), and (1.1) contains ‖q‖ < ε₀, so for |λ| ≥ ε₀ Theorem A used NPS
  maps outside their definition (e.g. I₀ for λ < 0, J₀ for λ close to j²₀,₁). I rechecked every use of q:
  - Lemma 3.1, Theorem D, Remark 3.3, Propositions E and F, Theorems A–C and the lemmas of §§6–7 need only q smooth and
    bounded.
  - Proposition F's existence clause has its own condition ‖q‖ < j²₀,₁, and Remark 7.6 has its own hypothesis
    |φ−1| ≤ C‖q‖ ≤ ½.
  - Smallness enters only through [NPS, Lemmas 3.3 and 3.4], (BL)–(C¹), Proposition 8.1, Problems 1–2 and Remark 8.2,
    which uses the φ of [NPS, Lemma 3.3].

  Theorem D and Proposition F are stated in §1.3 with "(1.1)", but the first clause of the new sentence ("is used only
  in …") makes clear that the condition is not needed there.
- **(S6), Mori (second audit's R1).** Correct. Mori's theorem gives the upper bound for K-quasiconformal self-maps of 𝔻
  that fix 0. Applied to h⁻¹, it gives |z₁−z₂| ≤ 16|h(z₁)−h(z₂)|^{1/K}, which is the stated lower bound with 16^{−K}.
  The old lower bound (1/16)|z₁−z₂|^K is false for K > 5: as z₁ = −z₂ tends to the boundary it would exceed diam 𝔻 = 2.
  The change therefore removes a false statement. Only the upper bound is ever used: Proposition 8.1 (l. 479) applies it
  to h and h⁻¹, and with r₂ = 32^{−K₀} and r₃ = (r₂/32)^{K₀} it still gives 16r₂^{1/K₀} = ½ and 16r₃^{1/K₀} = r₂/2.
- **Lemma 2.2(a) (my O4 merged with the second audit's O4).** Correct, and it proves exactly the statement (holomorphy
  into L²(ℂ) with derivative Bν at b = 0):
  - ‖νBf‖₂ ≤ ‖f‖₂ gives ‖(νB)^jν‖₂ ≤ ‖ν‖₂, so the series is an L²-valued power series of radius at least 1.
  - For p > 2 with |b|‖B‖_p < 1, the L^p sum, which is supported in D(0,R₀), equals the L² sum. This identifies σ_b
    with the function of (S3).
  - B is bounded on L², so ∂_zΦ_b − 1 = Bσ_b is holomorphic as well.
- **Remark 3.3(b) (my O5, in the second audit's text).** (k_φ+ε)/(1−ε) < 1 holds exactly when ε < (1−k_φ)/2. Correct.
- **Remark 8.2 (my O3, in the reviser's wording).** Correct.
  - The renormalized blow-ups differ from those of Lemma 7.3(b) only by the factor λ_δ⁻¹, which does not change the
    Beltrami coefficient. So the limit satisfies H̃_z̄ = bν_N H̃_z with |bν_N| = β, and it is K-quasiconformal with
    K = (1+β)/(1−β).
  - Quasisymmetry, together with H̃(0) = 0 and max_{|ζ|=1}|H̃| = 1, gives min_{|ζ|=4}|H̃| ≥ c(K).
  - Koebe's theorem, applied to g composed with a Riemann map of Φ_b(D(0,4)), together with |Φ_b(z) − z| ≤ C from
    (S3), bounds |g′(Φ_b(0))| from below.
  - The remark remains explicitly a sketch of a missing step.
- **§9(d), new sentence (from the grid script).** Its numbers agree with `code/beltrami_fft_grid_output.txt` and with my
  rerun:
  - the largest change 2048² → 4096² is 5.1·10⁻⁴ for N ≤ 16 (stated "less than 6·10⁻⁴") and 3.0·10⁻³ for N = 32
    (b = 0.3);
  - the largest change 1024² → 2048² is 6.1·10⁻² (N = 32, b = 0.6), stated as "up to 6·10⁻²", a one-digit rounding.
- **Unchanged.** Every theorem statement, every proof except Lemma 2.2(a), the table, the author line and the
  acknowledgment are as in revision 0. `REVISIONS.md` item 13 concerns only `STATUS.md`, which is not part of the paper
  and which I did not check.

### (3) Precision of the table

- The table is unchanged. Its D(b) entries are the 2048² values rounded to three decimals; I checked every entry against
  the grid output. The "first order" columns are exact values of Re(b f′(0)), with f′(0) = 1 − H_N + 1/(N(N−1)) = −1,
  −1.7, −2.3766 and −3.0575 for N = 4, 8, 16, 32.
- N ≤ 16: the 4096² values differ from the table by at most 5.1·10⁻⁴, so the third decimal is right to within one unit.
- N = 32: the grid sequence is not monotone. For b = 0.3 the values on 1024², 2048² and 4096² are −0.87434, −0.87961 and
  −0.87661. For b = −0.6 the change 2048² → 4096² (2.4·10⁻³) is larger than the change 1024² → 2048² (6.3·10⁻⁴). The
  2048²-to-4096² change alone therefore does not bound the error, so I ran finer grids myself (same solver, same box,
  2 threads):

  | b | table (2048²) | 4096² | 6144² | 8192² | largest difference from table, 4096²–8192² |
  |---|---|---|---|---|---|
  | 0.3 | −0.880 (−0.87961) | −0.87661 | −0.87695 | −0.87694 | 3.0·10⁻³ |
  | −0.3 | 0.959 (0.95929) | 0.96048 | 0.96068 | 0.96073 | 1.4·10⁻³ |
  | 0.6 | −1.688 (−1.68793) | −1.68809 | −1.68887 | −1.68769 | 9.4·10⁻⁴ |
  | −0.6 | 1.998 (1.99801) | 2.00043 | 1.99989 | 2.00006 | 2.4·10⁻³ |

  The values on the three fine grids agree to within 5.4·10⁻⁴ (1.2·10⁻³ for b = 0.6), and every N = 32 table entry is
  within 3.0·10⁻³ of all of them. So the paper's "up to 3·10⁻³ for N = 32" is representative of the actual error. The
  third decimal of the N = 32 row is off by up to 3 units, while the row rounded to two decimals agrees with the
  finer grids.
- Assessment. In revision 0, the N = 32 row carried one more digit than it supports. The paper reported only the
  1.3·10⁻³ error of the linear coefficients, not the grid dependence of D(b). Revision 1 adds, directly before the table,
  the sentence on grid dependence that the confirmation request names as a minimal fix. §9 still says that the scripts
  are evidence only and that no proof uses them, and no other passage presents the numerics as more than numerical
  checks (the outline in §1.6 only says "Section 9 lists numerical checks"). The only conclusion drawn
  from the table, that D(b) grows roughly like |b| log N as the first-order value does, is unaffected by errors of order
  10⁻² (successive rows differ by 0.2–0.4). No further fix is required.

### (4) Build, metadata, writing rule, code

- **Build.** Fresh build of `main.tex` in a new uniquely named /tmp directory: four LaTeX passes (nonstopmode,
  halt-on-error, nice 10, timeout 600), all exiting with 0. `main.log` has no errors, warnings, undefined references or
  citations, overfull or underfull boxes, or rerun requests; the only pattern match is the `rerunfilecheck` banner. The
  PDF has 14 pages and 447820 bytes. After neutralizing the two date strings and the /ID array, the fresh PDF is
  byte-identical to the committed `main.pdf`, and the extracted texts are identical.
- **Metadata.** Title "The quasiconformal factorization of Nazarov-Polterovich-Sodin is not uniformly bi-Lipschitz",
  Author "Curated by Paata Ivanisvili", Creator and Producer empty, for both the fresh and the committed PDF.
- **Author line and acknowledgment.** The author line (l. 44) is unchanged, `\author{\NoCaseChange{Curated by Paata
  Ivanisvili}}`. The acknowledgment (l. 534–535) is unchanged and is still the only mention of software tools in
  `main.tex` and in the PDF text; the only other hits of my name search are "Mathematical" in two bibliography entries.
  `main.tex` contains no at-sign, and the new text contains no company names and no e-mail addresses.
- **Code reruns** (2 threads, nice 10, timeout 600). I ran them from a copy of `code/` in /tmp, so nothing was written
  to `code/`.
  - `residue_formula.py` (6 s), `pv_quadrature.py` (45 s) and `beltrami_fft.py` (125 s) exit with 0, and their outputs
    are identical to the committed ones except for the runtime lines. `exact_models.py` (2 s) is byte-identical. These
    four scripts and their outputs are unchanged since revision 0.
  - `beltrami_fft_grid.py 4 8` (285 s) and `beltrami_fft_grid.py 16 32` (200 s), the two documented commands, exit with
    0, and their combined output is identical to `code/beltrami_fft_grid_output.txt` except for the runtime lines.
- This section names no company or product and contains no e-mail address.

## Confirmation round (revision 2)

- Revision 2, commit 95558b34. md5 checked at the start (2026-12-09 00:24 UTC) and at the end (00:35 UTC) of this
  round: `main.tex` 836602fc78c3e1695147a091c2b596ce, `main.pdf` 1090230ae9642ebdea81ae84c86503bf, both as stated, and
  the PDF has 14 pages. No later commit touches the paper directory.
- Read: the section "Revision 2" of `REVISIONS.md`, `git diff cf5e1ae3 95558b34 -- main.tex` and the same diff for
  `code/`. I did not read the second audit's report or `code_audit2/`; I used only the values that `REVISIONS.md` quotes.
- All scratch work of this round is in a new uniquely named /tmp directory. The only file edited is this report, which
  was committed unchanged (md5 4057b8f98a25edcc9fe8c7f61c1a4533) before this section was appended.

### Verdict: PASS

The rounded N = 32 entries agree with every grid from 2048² to 8192² and with the grid-dependence sentence. Nothing else
in the paper changed, and the build and code reruns are clean.

### (1) The rounded values

- The new N = 32 entries of D(b) are −0.88, 0.96, −1.69 and 2.00 for b = 0.3, −0.3, 0.6 and −0.6. Each is the
  two-decimal rounding of the 2048² value (−0.87961, 0.95929, −1.68793, 1.99801). Each is also the rounding of the
  4096², 6144² and 8192² values from my runs in the first confirmation round:

  | b | 4096² | 6144² | 8192² |
  |---|---|---|---|
  | 0.3 | −0.87661 | −0.87695 | −0.87694 |
  | −0.3 | 0.96048 | 0.96068 | 0.96073 |
  | 0.6 | −1.68809 | −1.68887 | −1.68769 |
  | −0.6 | 2.00043 | 1.99989 | 2.00006 |

  Every value from 2048² to 8192² lies at least 1.6·10⁻³ from a rounding boundary; the closest case is −0.87661
  (b = 0.3, 4096²). So the two-decimal entries do not depend on the grid.
- The entries are consistent with the grid-dependence sentence. The sentence states changes of up to 3·10⁻³ for N = 32,
  so the third decimal is not reliable, and the new clause "so for N=32 the table gives D(b) to two decimals" draws
  exactly this conclusion. The clause is true of the table: it refers only to D(b), and the first-order columns are
  exact values and rightly keep three decimals. For N ≤ 16 the stated changes are below 6·10⁻⁴, so three decimals remain
  appropriate there.
- My rerun of the revised `beltrami_fft_grid.py` prints the same rounding for the 2048² and 4096² values: "2 decimals
  -0.88 / -0.88", "+0.96 / +0.96", "-1.69 / -1.69" and "+2.00 / +2.00".
- The only conclusion drawn from the table, that D(b) grows roughly like |b| log N, is unaffected.

### (2) Nothing else changed

- **`main.tex`.** The diff changes exactly two lines and keeps the line count:
  - l. 522: the clause ", so for $N=32$ the table gives $D(b)$ to two decimals" is inserted after "by up to
    $3\cdot10^{-3}$ for $N=32$";
  - l. 530: the four N = 32 entries of D(b) change, and the first-order entries do not.

  The old values no longer occur anywhere in `main.tex`, and "decimals" occurs only on l. 522. The author line (l. 44)
  and the acknowledgment (l. 535) are unchanged.
- **`code/`.** It still has the same ten files, and only two of them changed:
  - `beltrami_fft_grid.py`: one docstring sentence, and the last printed column now rounds to three decimals for
    N ≤ 16 and to two for N = 32. The computation is unchanged.
  - `beltrami_fft_grid_output.txt`: the rounding column of the four N = 32 lines and the two runtime lines.
- **Other files.** The remaining files changed by the commit are `REVISIONS.md`, `STATUS.md`, the second audit's files and
  this report. None of them is part of the paper.

### (3) Build, metadata, code

- **Build.** Fresh build in a new uniquely named /tmp directory: four LaTeX passes (nonstopmode, halt-on-error, nice 10,
  timeout 600), all exiting with 0. `main.log` has no errors, warnings, undefined references or citations, overfull or
  underfull boxes, or rerun requests; the only pattern match is the `rerunfilecheck` banner. It reports "Output written
  on main.pdf (14 pages, 447900 bytes)".
- **Comparison with the committed PDF.** After neutralizing the two date strings and the /ID array, the fresh PDF is
  byte-identical to the committed `main.pdf`, and the extracted texts are identical. The text shows the new clause and
  the row "32 −0.88 −0.917 0.96 0.917 −1.69 −1.834 2.00 1.834".
- **Metadata.** For both the fresh and the committed PDF: Title "The quasiconformal factorization of
  Nazarov-Polterovich-Sodin is not uniformly bi-Lipschitz", Author "Curated by Paata Ivanisvili", Creator and Producer
  empty, 14 pages.
- **Writing rule.** `main.tex` has no at-sign, and the acknowledgment is still the only mention of software tools.
- **Code reruns** (2 threads, nice 10, timeout 600, from a copy of `code/` in /tmp):
  - `residue_formula.py` (6 s) and `exact_models.py` (2 s) are byte-identical to the committed outputs.
    `pv_quadrature.py` (41 s) and `beltrami_fft.py` (79 s) are identical except for the runtime lines. All exit with 0.
  - `beltrami_fft_grid.py 4 8` (184 s) and `beltrami_fft_grid.py 16 32` (200 s) exit with 0. Their combined output is
    identical to the committed `code/beltrami_fft_grid_output.txt` except for the runtime lines, including the new
    two-decimal column for N = 32.
- This section names no company or product and contains no e-mail address.
