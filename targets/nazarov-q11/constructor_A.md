# nazarov-q11 — Constructor A

Target: W001-Q11, see `NOTE.md` §1–§2. Mechanism used: polyphase (residue-class) decomposition together with explicit binomial
boundary functions, which gives counterexamples, and Hardy/Smirnov-class arguments, which give positive results.

**Summary.**
- The answer to Nazarov's question is **no**.
  - Thm 1: an explicit pair f, g ∈ ∩_{p<2} L^p(T) with spec f ∩ spec g = ∅, |f||g| ≤ 2 and ∫ f ḡ dm = 1.
  - Thm G: pairs with f ḡ ≡ 1 at every exponent pair (p, q) with 1/p + 1/q > 1. This gives the complete Lebesgue-scale answer
    (Cor 2.8).
  - Thm L: the same holds on R, with spectra at distance ≥ 1/2.
- Prop E: the question is equivalent to hereditary completeness of {e^{int}} in every L²(w) with w, 1/w ∈ L¹.
- Positive and negative results for the refined question "for which A ⊂ Z does P(A) hold": Thm N, Lemma 2C, Thm F.
- Every claim is tagged. "[proved]" means a complete written proof here, by constructor A; per ROLES.md the audit and the blind
  reconstruction are pending.

---------------------------------------------------------------------------------------------------------------------------------

## §0. Conventions and cited facts

Notation:
- T = R/2πZ and dm = dt/2π; for h ∈ L¹(T), ĥ(n) = ∫ h e^{−int} dm and spec h = {n : ĥ(n) ≠ 0}.
- L¹_A = {h ∈ L¹(T) : spec h ⊂ A}.
- **P(A)**: ∫ f ḡ dm = 0 for all f ∈ L¹_A and g ∈ L¹_{Z∖A} with f ḡ ∈ L¹(T).
- D is the unit disc. Hardy spaces H^p(D), 0 < p ≤ ∞. Smirnov class N⁺ = {I·O : I inner, O outer} ∪ {0}. F* is the radial
  boundary function of F. H¹_0 = {F ∈ H¹ : F(0) = 0} and H^{1/2}_0 = {F ∈ H^{1/2} : F(0) = 0}.
- binom(−β, k) = (−β)(−β−1)⋯(−β−k+1)/k!. For β ∉ Z_{≤0} this is real and nonzero for every k ≥ 0.

Facts used. All are standard; references are to P. L. Duren, *Theory of H^p spaces*, Academic Press 1970.
- **(F1)** Let h ∈ L¹(T) with ĥ(n) = 0 for all n < 0, and let F = P[h] be its Poisson integral. Then
  F(z) = Σ_{n≥0} ĥ(n) z^n is analytic in D, sup_ρ ∫|F(ρe^{iθ})| dm ≤ ‖h‖_1 (so F ∈ H¹), and F* = h a.e. (Fatou's theorem).
  Conversely, every F ∈ H¹ has F* ∈ L¹ with F = P[F*] (Duren, Ch. 2–3: H¹ functions are Poisson integrals of their boundary
  functions). Hence the coefficients of F* are the Taylor coefficients for n ≥ 0 and 0 for n < 0, and ∫ F* dm = F(0).
- **(F2)** (Hölder on circles) If F ∈ H^p and G ∈ H^q with p, q ∈ (0,∞], then FG ∈ H^r with 1/r = 1/p + 1/q, and
  (FG)* = F*G* a.e. Each H^r is a vector space.
- **(F3)** H^p ⊂ N⁺ for every p > 0, by the canonical factorisation F = B S_μ O of H^p functions, with B Blaschke, S_μ
  singular inner and O outer (Duren, Ch. 2).
- **(F4)** (Smirnov) If F ∈ N⁺ and F* ∈ L^p(T) for some p ∈ (0,∞], then F ∈ H^p (Duren Thm 2.11).
- **(F5)** (consequence of F3 and F4) If U ∈ H^{1/2} and U* ∈ L¹(T), then U ∈ H¹, hence ∫ U* dm = U(0).

Identification. An L¹ function h with spec h ⊂ Z_{≥0} is identified with P[h] ∈ H¹ (F1). "h ∈ H¹" means exactly
spec h ⊂ Z_{≥0}, and "h ∈ H¹_0" means spec h ⊂ Z_{≥1}.

**Lemma L0 (binomial boundary functions) [proved].** Let β < 1 be real and F_β(z) = (1+z)^{−β} = exp(−β Log(1+z)), principal
branch (1+z lies in the right half-plane for z ∈ D). For θ ∈ (−π, π) put h_β(θ) = (2cos(θ/2))^{−β} e^{−iβθ/2}. Then:
- (i) |F_β(ρe^{iθ})| ≤ 2^{|β|} |cos(θ/2)|^{−max(β,0)} for 0 ≤ ρ < 1 and |θ| < π;
- (ii) F_β(ρe^{iθ}) → h_β(θ) as ρ → 1, for |θ| < π;
- (iii) h_β ∈ L¹(T), with ĥ_β(k) = binom(−β,k) for k ≥ 0 and ĥ_β(k) = 0 for k < 0; so h_β = F_β* and F_β ∈ H¹;
- (iv) |h_β| = (2cos(θ/2))^{−β}; for β > 0, h_β ∈ L^p(T) ⟺ pβ < 1.

*Proof.*
1. We have |1+ρe^{iθ}|² = (1−ρ)² + 4ρ cos²(θ/2).
   - For ρ ≥ 1/2 this gives √2|cos(θ/2)| ≤ |1+ρe^{iθ}| ≤ 2.
   - For ρ < 1/2 it gives 1/2 ≤ |1+ρe^{iθ}| ≤ 3/2.
2. Since |F_β| = |1+ρe^{iθ}|^{−β}, part (i) follows by cases.
   - β ≥ 0: the bound is (√2|cos|)^{−β} ≤ |cos|^{−β} when ρ ≥ 1/2, and 2^β when ρ < 1/2.
   - β < 0: the bound is 2^{|β|}.
3. Part (ii): for |θ| < π, 1 + e^{iθ} = 2cos(θ/2) e^{iθ/2} with cos(θ/2) > 0, so Log(1+e^{iθ}) = log(2cos(θ/2)) + iθ/2.
   Log is continuous there.
4. Part (iii): for ρ < 1, F_β(ρe^{iθ}) = Σ_{k≥0} binom(−β,k) ρ^k e^{ikθ}, an absolutely convergent series. Hence
   ∫ F_β(ρe^{iθ}) e^{−inθ} dm(θ) = binom(−β,n) ρ^n for n ≥ 0, and 0 for n < 0.
   - The majorant in (i) is integrable, because max(β,0) < 1.
   - Dominated convergence as ρ → 1 gives the coefficients.
   - F_β ∈ H¹ and F_β* = h_β then follow from (F1), or directly from (i) and (ii).
5. Part (iv): ∫|cos(θ/2)|^{−pβ} dθ < ∞ ⟺ pβ < 1. ∎

**Lemma L0' (dilation) [proved].** If h ∈ L¹(T), N ≥ 1 and H(t) = h(Nt), then:
- Ĥ(Nk) = ĥ(k), and Ĥ(n) = 0 for N ∤ n;
- ‖H‖_p = ‖h‖_p and ∫ H dm = ∫ h dm.

*Proof.* Substitute θ = Nt; t ∈ [0, 2π) covers T N times. For N ∤ n, the factor e^{−int} sums to 0 over the N preimages. ∎

---------------------------------------------------------------------------------------------------------------------------------

## §1. The basic counterexample (period 2)

Let A_★ = {0, 2, 4, …} ∪ {−1, −3, −5, …} = 2Z_{≥0} ∪ (−1 − 2Z_{≥0}). Then Z ∖ A_★ = {1, 3, 5, …} ∪ {−2, −4, …}.

**Theorem 1 [proved].** Let c_k = binom(−1/2, k) = (−1)^k (2k)!/(4^k (k!)²), for k ≥ 0. Define, for t ≢ π/2 (mod π),
  Φ(t) = (1 + e^{2it})^{−1/2} (principal branch),  f = Φ + e^{−it} Φ̄,  g = e^{it} Φ + e^{−2it} Φ̄.
Then:
- (a) f, g ∈ L^p(T) for every p < 2; in particular f, g ∈ L¹(T).
- (b) f̂(2k) = f̂(−2k−1) = c_k and ĝ(2k+1) = ĝ(−2k−2) = c_k for k ≥ 0; all other coefficients vanish. So spec f = A_★ and
  spec g = Z ∖ A_★.
- (c) f ḡ = 1 + sgn(cos t) a.e. Hence |f||g| ≤ 2, f ḡ ∈ L¹, and **∫_T f ḡ dm = 1 ≠ 0.**
- (d) Explicitly:
  - on |t| < π/2: f = √2 (cos t)^{−1/2} e^{−it/2} and g = √2 (cos t)^{1/2} e^{−it/2};
  - on π/2 < t < 3π/2: f = 0 and g = −√2 sin t |cos t|^{−1/2} e^{−it/2}.

*Proof.*
1. *Coefficients of Φ.* Φ(t) = h_{1/2}(2t), with h_{1/2} from Lemma L0 (β = 1/2). By L0 and L0' (N = 2):
   - Φ ∈ L^p for p < 2;
   - Φ̂(2k) = c_k for k ≥ 0, and Φ̂(n) = 0 for every other n (n odd, or n < 0).
2. *Coefficients of f and g.* Using (e^{−it}Φ̄)^(n) = conj(Φ̂(−n−1)) and (e^{−2it}Φ̄)^(n) = conj(Φ̂(−n−2)):
   - f̂(n) = Φ̂(n) + conj(Φ̂(−n−1)) and ĝ(n) = Φ̂(n−1) + conj(Φ̂(−n−2)).
   - In each sum at most one index is a nonnegative even integer, and c_k is real.
   - Reading off case by case (n = 2k, 2k+1, −2k−1, −2k−2) gives (b).
   - |f|, |g| ≤ 2|Φ| gives (a).
3. *Product.*
   - Expanding, f ḡ = (Φ + e^{−it}Φ̄)(e^{−it}Φ̄ + e^{2it}Φ) = 2cos t |Φ|² + 2 Re(e^{2it} Φ²).
   - For t ≢ π/2 (mod π): Φ² = 1/(1+e^{2it}), because the square of the principal root is the reciprocal. Also
     |Φ|² = 1/|1+e^{2it}| = 1/(2|cos t|).
   - So 2cos t |Φ|² = sgn(cos t).
   - With w = e^{−2it} ∈ T∖{−1}, e^{2it}Φ² = 1/(1+w) = (1+w̄)/|1+w|². Since Re(1+w̄) = 1 + Re w = |1+w|²/2, this gives
     Re(e^{2it}Φ²) = 1/2.
   - Hence f ḡ = 1 + sgn(cos t). The set {cos t > 0} has m-measure 1/2, so ∫ f ḡ dm = 1 + 0 = 1.
4. *Explicit form (d).*
   - On |t| < π/2: 1 + e^{2it} = 2cos t · e^{it} with arg = t ∈ (−π/2, π/2), so Φ = (2cos t)^{−1/2} e^{−it/2}. Substituting
     into f and g gives the stated formulas, and also f ḡ = 2 there.
   - For t = π + u with |u| < π/2: Φ(t) = Φ(u). Then f(t) = (2cos u)^{−1/2}(e^{−iu/2} − e^{−iu} e^{iu/2}) = 0, and
     g(t) = (2cos u)^{−1/2} e^{−iu/2}(e^{−iu} − e^{iu}). Rewriting in terms of t (cos u = |cos t|, sin u = −sin t,
     e^{−iu/2} = i e^{−it/2}) gives the stated formula. ∎

**Remark 1.1 (where Parseval breaks) [proved].** For 0 ≤ r < 1, let f_r, g_r be the Poisson means, and put
F(z) = (1+z)^{−1/2} and w = r²e^{2it}.
- From the coefficients, f_r = F(w) + r e^{−it} conj(F(w)) and g_r = r e^{it} F(w) + r² e^{−2it} conj(F(w)).
- Hence f_r ḡ_r = u_r + v_r with:
  - u_r = 2Re(w/(1+w)) = 1 − P_{r²}(2t − π), where P_ρ(φ) = (1−ρ²)/(1 − 2ρ cos φ + ρ²) is the Poisson kernel;
  - v_r = (r e^{−it} + r³ e^{it})/|1+w|.
- ∫ f_r ḡ_r dm = Σ_n r^{2|n|} f̂(n) conj(ĝ(n)) = 0 for every r < 1.
- The v_r part converges in L¹:
  - |r e^{−it} + r³ e^{it}| = r|(1+r²)cos t − i(1−r²) sin t| ≤ 2|cos t| + (1−r²);
  - |1+w|² = (1−r²)² + 4r² cos² t, so |1+w| ≥ max(1−r², 2r|cos t|);
  - hence |v_r| ≤ 3 for r ≥ 1/2 and |v_r| ≤ 4 for r < 1/2;
  - v_r → sgn(cos t) a.e.;
  - so v_r → sgn(cos t) in L¹ by dominated convergence, and ∫ sgn(cos t) dm = 0.
- The u_r part does not converge in L¹. u_r → 1 a.e., but u_r dm → dm − ½(δ_{π/2} + δ_{−π/2}) weak-*, because
  P_{r²}(2t−π) dm(t) is an approximate identity at the two points where e^{2it} = −1.
- So the boundary product f ḡ = 1 + sgn(cos t) misses a singular mass −1, carried by t = ±π/2. Theorem 1 is exactly this
  hidden point mass.

**Remark 1.2.** f vanishes on the half-circle {cos t < 0}, and f ∈ L^p for every p < 2. By Theorem 1, the trigonometric system
pairs badly with L¹ multiplication even when f ḡ is bounded: here |f ḡ| ≤ 2, f ∈ L^{2−} and g ∈ L^{2−}. This is the Hölder
endpoint 1/p + 1/q = 1 approached from the wrong side; see Cor 2.8.

---------------------------------------------------------------------------------------------------------------------------------

## §2. Counterexamples with f ḡ ≡ 1 (period N ≥ 3) and the Lebesgue scale

### 2.1 Polyphase decomposition

**Lemma P [proved].** Fix N ≥ 1, put ω = e^{2πi/N}, and write t_k = t + 2πk/N. For a measurable, a.e.-finite h and
ρ ∈ Z/N define

  h_ρ(t) = (1/N) Σ_{k=0}^{N−1} ω^{−ρk} h(t_k).

Then:
- (i) Pointwise, Σ_ρ h_ρ = h and h_ρ(t_k) = ω^{ρk} h_ρ(t). Hence h(t_k) = Σ_ρ ω^{ρk} h_ρ(t).
- (ii) If h ∈ L^p (p ≥ 1), then ‖h_ρ‖_p ≤ ‖h‖_p and ĥ_ρ(n) = ĥ(n)·1[n ≡ ρ (mod N)]. So spec h_ρ = spec h ∩ (ρ+NZ).
  Moreover, for the representative ρ ∈ {0,…,N−1}, h_ρ(t) = e^{iρt} H_ρ(Nt) with H_ρ ∈ L^p(T) and Ĥ_ρ(j) = ĥ(ρ + Nj).
- (iii) (twisted diagonals) For measurable, a.e.-finite f, g and every j ∈ Z/N, a.e.:

  T_j(t) := (1/N) Σ_k ω^{−jk} (f ḡ)(t_k) = Σ_{ρ∈Z/N} f_{ρ+j}(t) conj(g_ρ(t)).

  If f ḡ ∈ L¹, then every T_j ∈ L¹ with ‖T_j‖_1 ≤ ‖f ḡ‖_1, ∫ T_0 dm = ∫ f ḡ dm, and T_0 is 2π/N-periodic.
  Conversely, if every T_j ∈ L¹, then f ḡ = Σ_j T_j ∈ L¹.

*Proof.*
- (i) Σ_ρ ω^{−ρk} = N·1[k = 0]. Reindexing k gives the translation rule.
- (ii) Translation commutes with Fourier coefficients up to the factor ω^{nk}:
  ĥ_ρ(n) = (1/N) Σ_k ω^{(n−ρ)k} ĥ(n). The claim about H_ρ follows from (i) and Lemma L0'.
- (iii) Insert (i) for f and g: (1/N) Σ_k ω^{−jk} Σ_{ρ,σ} ω^{(ρ−σ)k} f_ρ conj(g_σ) = Σ_{ρ−σ≡j} f_ρ conj(g_σ).
  - The left side is an average of N translates of f ḡ times unimodular constants. This gives the norm bound and
    ∫ T_0 = ∫ f ḡ.
  - T_0 is invariant under k ↦ k+1.
  - Conversely, (f ḡ)(t) = Σ_j T_j(t) by DFT inversion. ∎

Write ζ = e^{iNt}. A function of the form H(Nt) is written H(ζ). "H(ζ) ∈ H¹" means spec H ⊂ Z_{≥0}, and so on.

### 2.2 The construction

Data:
- N ≥ 3 and s ∈ {1,…,N−2} with gcd(s,N) = 1;
- k = N−s−1 ∈ {1,…,N−2} and α = k/N ∈ [1/N, (N−2)/N] ⊂ (0,1);
- λ ∈ C with λ^N = (−1)^{N+1} (so |λ| = 1);
- a(t) = h_α(Nt) = (1+ζ)^{−α} (Lemma L0 with β = α; defined for ζ ≠ −1).

Define

  **f(t) = a(t) + λ̄ e^{i(s−N)t} conj(a(t)),  g = 1/conj(f),**

and A_{N,s} = NZ_{≥0} ∪ (s + NZ_{<0}).

The choice of λ is immaterial. For l ∈ Z, f_λ(t + 2πl/N) = f_{λω^{−sl}}(t), and λω^{−sl} runs over all admissible λ because s is a
unit mod N. So the admissible λ give translates of one function.

**Theorem G [proved].**
- (a) spec f = A_{N,s}, with f̂(Nj) = binom(−α, j) and f̂(s − N(j+1)) = λ̄ binom(−α, j) for j ≥ 0.
  f ∈ L^p(T) ⟺ p < 1/α.
- (b) f(t) ≠ 0 whenever e^{iNt} ≠ −1. So g is continuous off the N points where e^{iNt} = −1.
  g ∈ L^q(T) ⟺ q < 1/(1−α).
- (c) The polyphase components of g (Lemma P) are:
  - conj(g_0) = ζ(1+ζ)^{α−1};
  - g_s = (−1)^{N−1} λ^{N−1} e^{ist} (1+ζ)^{α−1};
  - |g_ρ| = |1+ζ|^{α−1} for every ρ ∈ Z/N.

  Consequently spec g ∩ A_{N,s} = ∅.
- (d) **f ḡ ≡ 1.** So f, g ∈ L¹(T), |f||g| = 1, spec f ∩ spec g = ∅, and ∫ f ḡ dm = 1 ≠ 0.

*Proof.*

*Step 1 (spectrum of f).*
- By L0 (β = α) and L0': a has coefficient binom(−α, j) at Nj for j ≥ 0, and 0 elsewhere.
- conj(a) has coefficient binom(−α, j) at −Nj, since the binomials are real. So e^{i(s−N)t} conj(a) has coefficient
  binom(−α, j) at s − N(j+1).
- The two index sets lie in different residue classes, since s ≢ 0. This gives the formula for f̂, and spec f = A_{N,s} because
  binom(−α, j) ≠ 0.
- |f| ≤ 2|a| = 2|1+ζ|^{−α}, so f ∈ L^p for p < 1/α (L0(iv)). The converse is in Step 6.

*Step 2 (algebra at a fixed point).*
- Fix t with ζ ≠ −1. Since e^{iNt_k} = ζ, we have a(t_k) = a(t) =: a, and e^{i(s−N)t_k} = ω^{sk} e^{i(s−N)t}.
- Put x = conj(a) and y = λ e^{−i(s−N)t} a = λ e^{−ist} ζ a. Then

  conj(f(t_k)) = x + ω^{−sk} y,  k = 0,…,N−1.   (2.1)

- k = Nα is an integer, so a^N = exp(−k Log(1+ζ)) = (1+ζ)^{−k}.
- On T, conj(1+ζ) = ζ̄(1+ζ), so x^N = conj(a^N) = ζ^k (1+ζ)^{−k}.
- Since (−1)^N λ^N = −1, (−y)^N = (−1)^N λ^N ζ^{−s} ζ^N a^N = −ζ^{N−s} (1+ζ)^{−k}.
- Hence, using N−s−k = 1,

  D := x^N − (−y)^N = ζ^k (1+ζ)^{−k} (1 + ζ^{N−s−k}) = ζ^k (1+ζ)^{1−k} ≠ 0.   (2.2)

- Since gcd(s,N) = 1, the numbers ω^{−sk} (k = 0,…,N−1) are all the N-th roots of unity η. Then
  Π_k conj(f(t_k)) = Π_η (x + ηy) = x^N − (−y)^N = D ≠ 0. So f(t_k) ≠ 0 for every k. f is continuous off {ζ = −1}, hence so
  is g. This is the first part of (b).

*Step 3 (polyphase components of g).*
- For u ∈ C with x^N ≠ (−u)^N, multiplying out (the sum telescopes) gives
  1/(x+u) = Σ_{m=0}^{N−1} x^{N−1−m} (−u)^m / (x^N − (−u)^N).
- Take u = ω^{−sk} y. Then (−u)^N = (−y)^N, and by (2.1):
  g(t_k) = Σ_{m=0}^{N−1} ω^{−skm} x^{N−1−m} (−y)^m / D.
- Averaging against ω^{−ρk} gives

  g_ρ(t) = Σ_m [x^{N−1−m}(−y)^m / D] · (1/N) Σ_k ω^{−k(ρ+sm)} = x^{N−1−m(ρ)} (−y)^{m(ρ)} / D,   (2.3)

  where m(ρ) ∈ {0,…,N−1} is the unique solution of s·m ≡ −ρ (mod N).
- All of this holds pointwise for every t with ζ ≠ −1.

*Step 4 (closed forms).*
- |x| = |y| = |1+ζ|^{−α} and |D| = |1+ζ|^{1−k}. So |g_ρ| = |1+ζ|^{−(N−1)α − 1 + k} = |1+ζ|^{α−1}.
- ρ = 0 gives m = 0:
  - g_0 = x^N/(xD) = 1/(conj(a)(1+ζ)), by (2.2);
  - conjugating, with 1/a = (1+ζ)^α and 1/conj(1+ζ) = ζ/(1+ζ) on T: conj(g_0) = ζ(1+ζ)^{α−1}.
- ρ = s gives m = N−1, since s(N−1) ≡ −s:
  - g_s = (−y)^{N−1}/D = (−1)^{N−1} λ^{N−1} e^{−is(N−1)t} ζ^{N−1} a^{N−1} / D;
  - with e^{−is(N−1)t} = e^{ist} ζ^{−s} and a^{N−1} = exp(−(N−1)α Log(1+ζ)) = (1+ζ)^{α−k}, this is
    g_s = (−1)^{N−1} λ^{N−1} e^{ist} ζ^{N−1−s−k} (1+ζ)^{α−1} = (−1)^{N−1} λ^{N−1} e^{ist} (1+ζ)^{α−1}, since N−1−s−k = 0.

*Step 5 (integrability and spectrum of g).*
- Pointwise g = Σ_ρ g_ρ (Lemma P(i)), so |g| ≤ N|1+ζ|^{α−1}.
- By L0(iv) with β = 1−α ∈ (0,1), g ∈ L^q for every q < 1/(1−α). In particular g ∈ L¹, so Lemma P(ii) applies.
- By L0 and L0', (1+ζ)^{α−1} = h_{1−α}(Nt) has spectrum in NZ_{≥0}. Hence:
  - spec conj(g_0) ⊂ NZ_{≥1}, i.e. spec g_0 ⊂ NZ_{≤−1};
  - spec g_s ⊂ s + NZ_{≥0}.
- By Lemma P(ii), ĝ(n) = ĝ_0(n) = 0 for n ∈ NZ_{≥0}, and ĝ(n) = ĝ_s(n) = 0 for n ∈ s + NZ_{<0}. This proves (c).

*Step 6.* f ḡ = f/f = 1 off the finite set {ζ = −1}, which is (d). The two "⟹" directions in (a) and (b) are Lemma G5(iii).
∎

**Lemma G5 (arc formula) [proved].** For m ∈ Z and t in the arc I_m = ((2m−1)π/N, (2m+1)π/N), put θ = Nt − 2πm ∈ (−π, π).
Then

  f(t) = (2cos(θ/2))^{−α} e^{−iαθ/2} (1 + μ_m e^{−it}),  μ_m = λ̄ e^{−2πiαm}.

Take λ = λ_0 = e^{iπ(N+1)/N}; by the remark before Thm G this is no loss.
- (i) The factor 1 + μ_m e^{−it} has no zero inside I_m. On the closed arc it vanishes:
  - at the left endpoint iff m ≡ 0 (mod N);
  - at the right endpoint iff sm ≡ 1 (mod N).

  Each such zero is simple.
- (ii) Let τ_j = (2j+1)π/N. The factor vanishes at τ_j from the left (inside I_j) iff sj ≡ 1, and from the right (inside
  I_{j+1}) iff j ≡ −1. These two residues differ, because s ≢ −1 (mod N).
- (iii) Consequences:
  - At each of the N−2 ≥ 1 points τ_j where neither happens, |f| ≍ |t−τ_j|^{−α} on both sides. Hence f ∉ L^{1/α}.
  - At τ_j with sj ≡ 1, from the left, |f| ≍ |t−τ_j|^{1−α}, so |g| = 1/|f| ≍ |t−τ_j|^{α−1}. Hence g ∉ L^{1/(1−α)}.

*Proof.*
1. On I_m, 1+ζ = 2cos(θ/2) e^{iθ/2} with cos(θ/2) > 0. So a = (2cos(θ/2))^{−α} e^{−iαθ/2} and
   conj(a) = a·e^{iαθ}.
2. Since αN = N−s−1, λ̄ e^{i(s−N)t} e^{iαθ} = λ̄ e^{−2πiαm} e^{i(s−N+αN)t} = μ_m e^{−it}. This gives the formula.
3. Zeros: 1 + μ_m e^{−it} = 0 ⟺ e^{it} = −μ_m. For λ = λ_0,
   −μ_m = exp(iπ(2(s+1)m − 1)/N + 2πi·(integer)), so the zero sits at t* ≡ (2(s+1)m − 1)π/N (mod 2π).
   - t* is an odd multiple of π/N, so it is never interior to I_m.
   - t* equals the left endpoint (2m−1)π/N ⟺ 2sm ≡ 0 (mod 2N) ⟺ m ≡ 0 (mod N).
   - t* equals the right endpoint (2m+1)π/N ⟺ 2sm ≡ 2 (mod 2N) ⟺ sm ≡ 1 (mod N).
   - The derivative −iμ_m e^{−it} is never 0, so the zeros are simple.
4. (ii) follows, since τ_j is the right endpoint of I_j and the left endpoint of I_{j+1}. If sj ≡ 1 and j ≡ −1, then s ≡ −1,
   which is excluded by s ≤ N−2.
5. (iii): near τ_j, 2cos(θ/2) = 2 sin(N|t−τ_j|/2) ≍ |t−τ_j|. Then ∫ |t−τ_j|^{−1} dt = ∞. ∎

Lemma G5 also re-proves f ≠ 0 off {ζ = −1}, and it gives a cancellation-free formula used in the numerics (§10).

### 2.3 The smallest case: N = 3, s = 1 (sanity anchor)

Here α = 1/3, k = 1, and λ = 1 is admissible. With a = (1+e^{3it})^{−1/3}:

  f = a + e^{−2it} ā,  g = e^{it} a² + e^{−3it} ā² − e^{−it} |a|².

This agrees with (2.3): x = ā, y = e^{2it} a, D = ζ, m(ρ) ≡ −ρ.

Direct check:
- Expanding conj(f)·g = (ā + e^{2it} a)(e^{it} a² + e^{−3it} ā² − e^{−it} |a|²), four of the six terms cancel in pairs.
- What remains is e^{3it} a³ + e^{−3it} ā³ = 2Re(ζ/(1+ζ)) = 1, because Re(1/(1+ζ)) = 1/2 on T.

Spectra:
- spec f = 3Z_{≥0} ∪ (1 + 3Z_{<0});
- spec g ⊂ 3Z_{<0} ∪ (1 + 3Z_{≥0}) ∪ (2 + 3Z).

f ∈ L^{3−} and g ∈ L^{3/2−}.

### 2.4 Lebesgue scale

**Corollary 2.8 [proved].** Let p, q ∈ [1, ∞].
- (i) If 1/p + 1/q ≤ 1, then for all f ∈ L^p and g ∈ L^q with spec f ∩ spec g = ∅: f ḡ ∈ L¹ and ∫ f ḡ dm = 0.
- (ii) If 1/p + 1/q > 1, there are f ∈ L^p and g ∈ L^q with spec f ∩ spec g = ∅ and f ḡ ≡ 1.

*Proof.*
- (i) Let p' be the conjugate exponent. Then 1/q ≤ 1/p', so g ∈ L^{p'}, and f ḡ ∈ L¹ by Hölder. Let σ_n be the Fejér means.
  Since σ_n g is a trigonometric polynomial, ∫ f conj(σ_n g) dm = Σ_{|j|≤n} (1 − |j|/(n+1)) f̂(j) conj(ĝ(j)) = 0.
  - If p > 1, then σ_n g → g in L^{p'}, since p' < ∞. Hölder gives ∫ f ḡ = lim ∫ f conj(σ_n g) = 0.
  - If p = 1, then q = ∞. Here σ_n g → g a.e. (Fejér–Lebesgue) with |σ_n g| ≤ ‖g‖_∞, and dominated convergence applies.
- (ii) Here p, q < ∞, and J = (1 − 1/q, 1/p) ⊂ [0,1] is a nonempty open interval.
  - Pick a prime N ≥ 3 with 4/N < |J|. Then J contains three consecutive points j/N, (j+1)/N, (j+2)/N with j ≥ 1 and
    j + 2 < N.
  - Put s = N−1−j ∈ [1, N−2]. Then gcd(s,N) = 1, because N is prime, and α = j/N ∈ J.
  - By Theorem G, f ∈ L^p (since α < 1/p) and g ∈ L^q (since 1−α < 1/q). ∎

So in the Lebesgue scale the identity holds exactly on the Hölder region 1/p + 1/q ≤ 1. The examples of Theorem G lie
arbitrarily close to the line 1/p + 1/q = 1, on the wrong side: by Lemma G5, f ∈ L^p ⟺ p < 1/α and g ∈ L^q ⟺ q < 1/(1−α).

---------------------------------------------------------------------------------------------------------------------------------

## §3. The line

Conventions on R: ĥ(ξ) = ∫_R h(x) e^{−ixξ} dx for h ∈ L¹(R). This is continuous, and spec h = supp ĥ is a closed set.

**Theorem L [proved].** Let (f, g) be the pair of Theorem 1 (or of Theorem G), extended 2π-periodically to R. Let δ = 1/4 and
φ(x) = (sin(δx/2)/(δx/2))², so that φ̂(ξ) = (2π/δ)(1 − |ξ|/δ)_+. Put F = fφ and G = gφ. Then:
- F, G ∈ L¹(R) and F Ḡ ∈ L¹(R);
- supp F̂ ⊂ spec f + [−δ, δ] and supp Ĝ ⊂ spec g + [−δ, δ], two closed sets at distance ≥ 1 − 2δ = 1/2;
- ∫_R F Ḡ dx = ∫_R (1 + sgn cos x) φ(x)² dx > 0 for the Theorem 1 pair, and ∫_R φ² dx > 0 for the Theorem G pair.

*Proof.*
1. *Periodisation bound.* Let h be 2π-periodic and locally integrable, and ψ ≥ 0 with S(ψ) := Σ_{j∈Z} sup_{|x−2πj|≤π} ψ(x) < ∞.
   Then ∫_R |h| ψ dx ≤ 2π S(ψ) ‖h‖_{L¹(T,dm)}. Since 0 ≤ φ ≤ min(1, 4/(δx)²), S(φ) < ∞.
2. *Integrability.* Step 1 gives F, G ∈ L¹(R). Also |F Ḡ| = |f ḡ| φ², which is ≤ 2φ² (Theorem 1) or = φ² (Theorem G); either
   way it is in L¹.
3. *Spectra.*
   - The Fejér means σ_M f → f in L¹(T). By Step 1, (σ_M f)φ → F in L¹(R), so the Fourier transforms converge uniformly on R.
   - The transform of (σ_M f)φ is Σ_{|n|≤M} (1 − |n|/(M+1)) f̂(n) φ̂(ξ − n). This vanishes whenever dist(ξ, spec f) ≥ δ.
   - Hence F̂(ξ) = 0 whenever dist(ξ, spec f) ≥ δ, and the same holds for G.
   - spec f and spec g are disjoint subsets of Z, so their δ-neighbourhoods are at distance ≥ 1 − 2δ.
4. *Integral.* The integrand (1 + sgn cos x)φ² is ≥ 0, and it equals 2φ² > 0 on {cos x > 0} off a discrete set. ∎

Any δ < 1/2 works. So on the line the identity fails even for spectra separated by a positive distance. The answer does not
depend on the circle/line choice or on how "disjoint" is read.

---------------------------------------------------------------------------------------------------------------------------------

## §4. Equivalent form: hereditary completeness of the trigonometric system in weighted L²

Let w ≥ 0 be measurable with w, 1/w ∈ L¹(T), and let L²(w) = L²(T, w dm).
- (a) Cauchy–Schwarz gives ∫|h| dm ≤ ‖h‖_{L²(w)} ‖1/w‖_1^{1/2}. So L²(w) ⊂ L¹(T) continuously, the coefficient maps h ↦ ĥ(n)
  are bounded on L²(w), and L²_A(w) := {h ∈ L²(w) : spec h ⊂ A} is closed.
- (b) e^{int} ∈ L²(w), because w ∈ L¹. Put E_A(w) = closed span in L²(w) of {e^{int}}_{n∈A}. Then E_A(w) ⊂ L²_A(w).

**Proposition E [proved].** For A ⊂ Z: P(A) ⟺ E_A(w) = L²_A(w) for every w ≥ 0 with w, 1/w ∈ L¹(T).

*Proof.*

(⟹) Suppose E_A(w) ≠ L²_A(w) for some admissible w.
- Take 0 ≠ h ∈ L²_A(w) orthogonal (in L²(w)) to E_A(w), and put f = h and g = hw.
- g ∈ L¹, since ∫|h| w ≤ ‖h‖_{L²(w)} ‖w‖_1^{1/2}.
- For n ∈ A: ĝ(n) = ∫ h w e^{−int} dm = conj(⟨e^{int}, h⟩_{L²(w)}) = 0. So spec g ⊂ Z ∖ A, while spec f ⊂ A.
- f ḡ = |h|² w ∈ L¹, and ∫ f ḡ = ‖h‖²_{L²(w)} > 0. So P(A) fails.

(⟸) Suppose P(A) fails: f ∈ L¹_A, g ∈ L¹_{Z∖A}, f ḡ ∈ L¹, ∫ f ḡ ≠ 0. Put w = (1+|g|)/(1+|f|).
- w ≤ 1 + |g| and 1/w ≤ 1 + |f|, so w and 1/w are integrable.
- ∫ |f|² w ≤ ∫ |f|(1+|g|) < ∞, so f ∈ L²_A(w).
- Let Λ(h) = ∫ h ḡ dm. Then |Λ(h)| ≤ ‖h‖_{L²(w)} (∫|g|²/w)^{1/2}, and ∫|g|²/w ≤ ∫|g|(1+|f|) < ∞. So Λ is bounded on L²(w).
- Λ(e^{int}) = conj(ĝ(n)) = 0 for n ∈ A, so Λ vanishes on E_A(w). But Λ(f) = ∫ f ḡ ≠ 0, so f ∉ E_A(w). ∎

**Corollary E1 [proved].** For admissible w, the system {e^{int}}_{n∈Z} is complete and minimal in L²(w), with biorthogonal system
{e^{int}/w}. The biorthogonal functions lie in L²(w) because 1/w ∈ L¹; completeness holds because trigonometric polynomials are
dense in L²(w dm). For a partition Z = A ⊔ B, the orthogonal complement of {e^{int}}_{n∈A} ∪ {e^{int}/w}_{n∈B} is
L²_A(w) ⊖ E_A(w), since ⟨h, e^{int}/w⟩_{L²(w)} = ĥ(n). Hence:

  Q holds ⟺ {e^{int}} is hereditarily complete (a strong Markushevich basis) in L²(w) for every w with w, 1/w ∈ L¹.

By Theorem 1 the right-hand side fails. Theorem 1 also gives an explicit weight:

**Corollary E2 [proved].** Let w(t) = |cos t|^{(1/2) sgn(cos t)}: w = (cos t)^{1/2} where cos t > 0, and w = |cos t|^{−1/2}
where cos t < 0. Then w, 1/w ∈ L¹(T), and E_{A_★}(w) ≠ L²_{A_★}(w). More precisely, with f, g from Theorem 1:
- f ∈ L²_{A_★}(w);
- Λ(h) = ∫ h ḡ dm is bounded on L²(w) and vanishes on E_{A_★}(w);
- Λ(f) = 1. Hence dist_{L²(w)}(f, E_{A_★}(w)) ≥ (∫ |g|²/w dm)^{−1/2} > 0.

*Proof.* By Theorem 1(d):
- on {cos t > 0}: |f|² w = 2(cos t)^{−1/2} and |g|²/w = 2(cos t)^{1/2};
- on {cos t < 0}: f = 0 and |g|²/w = 2 sin² t |cos t|^{−1/2}.

All of these are integrable, and so are w and 1/w. The rest is as in the proof of (⟸). ∎

*Remarks.*
- (i) This w is not a Muckenhoupt A_2 weight: on arcs centred at π/2 of length 2ε, the averages of w and 1/w are both ≍ ε^{−1/2}.
  It cannot be: for w ∈ A_2 the Fourier partial sums are uniformly bounded on L²(w) (Hunt–Muckenhoupt–Wheeden, Trans. AMS 176
  (1973) 227–251), so S_n h → h for every h ∈ L²_A(w), and hence E_A(w) = L²_A(w) for every A.
- (ii) Novelty of C5/E2 has **not** been checked. Known results on hereditary completeness of exponentials concern non-harmonic
  systems: Baranov–Belov–Borichev, Adv. Math. 235 (2013); Semenov, arXiv:2503.18131; Dovbysh–Nikol'skii (1981). If a weight
  making the integer system {e^{int}} non-hereditarily-complete in L²(w), w, 1/w ∈ L¹, is already in the literature, then a
  negative answer to Q follows from it via Prop E. This is for the literature role.

---------------------------------------------------------------------------------------------------------------------------------

## §5. Invariances

**Lemma I [proved].** For A ⊂ Z:
- (i) P(A) ⟺ P(Z∖A);
- (ii) P(A) ⟺ P(A+m) for m ∈ Z;
- (iii) P(A) ⟺ P(−A);
- (iv) P(A) ⟺ P(A Δ E) for every finite E ⊂ Z;
- (v) if ¬P(A), k ≥ 1 and A' ∩ kZ = kA, then ¬P(A').

*Proof.*
- (i) Swap f and g: ∫ g f̄ = conj(∫ f ḡ).
- (ii) Replace f, g by e^{imt}f and e^{imt}g. The product f ḡ is unchanged.
- (iii) Replace f, g by f(−t) and g(−t).
- (iv) Assume P(A), let A' = A Δ E, and take f ∈ L¹_{A'}, g ∈ L¹_{Z∖A'} with f ḡ ∈ L¹.
  - The sets spec f ∖ A and spec g ∩ A lie in E, so they are finite.
  - Let p = Σ_{n ∈ spec f∖A} f̂(n) e^{int} and q = Σ_{n ∈ spec g∩A} ĝ(n) e^{int}, and put f̃ = f − p, g̃ = g − q.
  - Then f̃ ∈ L¹_A and g̃ ∈ L¹_{Z∖A}. Also f̃ conj(g̃) = f ḡ − f q̄ − p ḡ + p q̄ ∈ L¹, because p and q are bounded.
  - P(A) gives ∫ f̃ conj(g̃) = 0.
  - Since f̂(n)ĝ(n) = 0 for all n, each of ∫ f q̄, ∫ p ḡ, ∫ p q̄ is a finite sum of terms f̂(n) conj(ĝ(n)), hence 0.
    So ∫ f ḡ = 0.
  - The converse direction is the same statement with A and A' exchanged, since A = A' Δ E.
- (v) Let (f, g) witness ¬P(A), and put f_k(t) = f(kt), g_k(t) = g(kt).
  - By L0', spec f_k = k spec f ⊂ kA ⊂ A'.
  - spec g_k ⊂ k(Z∖A) = kZ ∖ kA = kZ ∖ A' ⊂ Z ∖ A'.
  - f_k conj(g_k) = (f ḡ)(k·) ∈ L¹, with the same integral. ∎

**Corollary I1 [proved].** Suppose:
- f, g ∈ L¹ with f ḡ ∈ L¹, ∫ f ḡ ≠ 0 and spec f ∩ spec g = ∅;
- spec f ⊂ A ∪ E_1 and spec g ⊂ (Z∖A) ∪ E_2, with E_1, E_2 finite.

Then ¬P(A).

*Proof.* Put A' = (A ∪ spec f) ∖ spec g. Then spec f ⊂ A' and spec g ⊂ Z∖A', so ¬P(A'). Also A Δ A' ⊂ E_1 ∪ E_2. Apply (iv). ∎

---------------------------------------------------------------------------------------------------------------------------------

## §6. Positive theorem: nested end patterns

**Setting.** Let N ≥ 1. A is *eventually N-periodic* if, for some K:
- n ∈ A ⟺ n+N ∈ A for all n ≥ K;
- n ∈ A ⟺ n−N ∈ A for all n ≤ −K.

Each residue class ρ ∈ Z/N then satisfies: either all large positive n ≡ ρ lie in A, or none do; likewise at −∞. Put
- R_+ = {ρ : all large positive n ≡ ρ lie in A};
- R_− = {ρ : all large negative n ≡ ρ lie in A}.

A class is plus-only (R_+ ∖ R_−), minus-only (R_− ∖ R_+), both, or neither. With representatives ρ ∈ {0,…,N−1}, the *normal form*
is

  A^nf = ∪_{ρ∈R_+} (ρ + NZ_{≥0}) ∪ ∪_{ρ∈R_−} (ρ + NZ_{<0}).

A Δ A^nf is finite, so P(A) ⟺ P(A^nf) by Lemma I(iv).

**Theorem N [proved].** If A is eventually N-periodic and R_+ ⊆ R_− or R_− ⊆ R_+, then P(A).

*Proof.*
1. *Reduction.* Assume A = A^nf. Take f ∈ L¹_A and g ∈ L¹_{Z∖A} with f ḡ ∈ L¹. By Lemma P(ii), write f_ρ = e^{iρt} F_ρ(ζ) and
   g_ρ = e^{iρt} G_ρ(ζ), where ζ = e^{iNt}, F_ρ, G_ρ ∈ L¹(T), F̂_ρ(j) = f̂(ρ + Nj) and Ĝ_ρ(j) = ĝ(ρ + Nj).
2. *Class by class.*
   - ρ both: ρ + NZ ⊂ A, so g_ρ = 0.
   - ρ neither: ρ + NZ ⊂ Z∖A, so f_ρ = 0.
   - ρ plus-only: A ∩ (ρ+NZ) = ρ + NZ_{≥0}, so F_ρ ∈ H¹ and conj(G_ρ) ∈ H¹_0.
   - ρ minus-only: conj(F_ρ) ∈ H¹_0 and G_ρ ∈ H¹.
3. *Decomposition.* By Lemma P(iii), T_0 = Σ_ρ f_ρ conj(g_ρ) = Σ_ρ F_ρ(ζ) conj(G_ρ(ζ)) lies in L¹ and is 2π/N-periodic. So
   T_0 = 𝒯(ζ) with 𝒯 ∈ L¹(T) and ∫ 𝒯 dm = ∫ f ḡ dm (L0'). Thus 𝒯 = U* + conj(V*), where
   - U = Σ_{ρ plus-only} F_ρ · conj(G_ρ),
   - V = Σ_{ρ minus-only} conj(F_ρ) · G_ρ,

   and each factor stands for its Poisson extension (F1).
   - By (F2), U, V ∈ H^{1/2}, with boundary values given by the products above.
   - U(0) = V(0) = 0, since each term has a factor in H¹_0.
4. *Conclusion.*
   - If R_+ ⊆ R_−, there is no plus-only class, so U = 0. Then V* = conj(𝒯) ∈ L¹, (F5) gives V ∈ H¹, and
     ∫ f ḡ = conj(∫ V* dm) = conj(V(0)) = 0.
   - If R_− ⊆ R_+, then V = 0, U* = 𝒯 ∈ L¹, and ∫ f ḡ = U(0) = 0. ∎

**Corollary N1 [proved].**
- (a) (N = 1) P(A) holds whenever A is eventually constant at +∞ and at −∞. This covers:
  - every finite union of (possibly unbounded) intervals of Z ("finitely many cuts");
  - finite and cofinite sets;
  - half-lines (one cut, K2).
- (b) P(A) holds for periodic A, since then R_+ = R_− (K3).
- (c) P(A) holds for A = 2Z_{≥0} ∪ Z_{<0} (N = 2, R_+ = {0} ⊆ R_− = {0,1}). Here A and Z∖A interlace on Z_{≥0}, and none of
  K1–K3 applies.

*Comment.* The proof uses only the period-N twisted diagonal T_0. When the patterns are nested, one of the two Hardy-type parts
vanishes identically, and Smirnov's theorem does the rest.

---------------------------------------------------------------------------------------------------------------------------------

## §7. An obstruction for constructions: the two-class lemma

**Lemma 2C [proved].** Let r ≢ s (mod N) be representatives in {0,…,N−1}, with M := N/gcd(N, s−r) ≥ 3. M is the order of s−r
in Z/N, so M ≥ 3 ⟺ 2(s−r) ≢ 0 (mod N). Let f, g ∈ L¹(T) satisfy:
- spec f ⊂ (r + NZ_{≥0}) ∪ (s + NZ_{<0});
- spec g ⊂ (r + NZ_{<0}) ∪ (s + NZ_{≥0});
- f ḡ ∈ L¹.

Then ∫ f ḡ dm = 0.

*Proof.*
1. f = f_r + f_s and g = g_r + g_s, and in the notation of §6: F_r ∈ H¹, conj(F_s) ∈ H¹_0, conj(G_r) ∈ H¹_0, G_s ∈ H¹.
2. In T_j = Σ_σ f_{σ+j} conj(g_σ) the only possibly nonzero products are:
   - f_r conj(g_r) and f_s conj(g_s), for j = 0;
   - f_s conj(g_r), for j ≡ s−r;
   - f_r conj(g_s), for j ≡ r−s.
3. Since 2(s−r) ≢ 0, the residues 0, s−r and r−s are pairwise distinct. By Lemma P(iii):
   - f_s conj(g_r) = T_{s−r} ∈ L¹ and f_r conj(g_s) = T_{r−s} ∈ L¹;
   - T_0 = f_r conj(g_r) + f_s conj(g_s) ∈ L¹.
4. *Hardy parts.* In ζ-terms, |F_s G_r| ∈ L¹ and |F_r G_s| ∈ L¹. Put U = F_r conj(G_r) and V = conj(F_s) G_s. Then:
   - U, V ∈ H^{1/2} with U(0) = V(0) = 0;
   - T_0 corresponds to U* + conj(V*);
   - |U* V*|^{1/2} = (|F_r G_s| · |F_s G_r|)^{1/2} ≤ (|F_r G_s| + |F_s G_r|)/2 ∈ L¹.
5. *Elementary inequality.* For complex u, v: |u| ≤ 2|u + v̄| + √2 |uv|^{1/2}.
   - If |v| ≤ |u|/2, then |u + v̄| ≥ |u|/2.
   - Otherwise |u|² < 2|u||v|.

   The same holds with u and v exchanged, since |u + v̄| = |v + ū|.
6. *Conclusion.* Hence |U*|, |V*| ≤ 2|𝒯| + √2 |U*V*|^{1/2} ∈ L¹. By (F5), U, V ∈ H¹, so ∫ U* = U(0) = 0 and ∫ V* = 0.
   Therefore ∫ f ḡ = ∫ 𝒯 = 0. ∎

**Remark 7.1.**
- For M = 2 the lemma is false: Theorem 1 is such a pair, with N = 2, r = 0, s = 1. There both cross terms fall into the same
  diagonal T_1, and only their sum is integrable.
- For M ≥ 3, a counterexample in which f lives on a plus-only class r and a minus-only class s must give g nonzero components
  in further classes, whose diagonals then absorb the cross terms. Theorem G does exactly this: there |g_ρ| = |1+ζ|^{α−1} ≠ 0
  for all N classes.
- Lemma 2C is a statement about pairs, not about sets. It rules out a family of ansätze; it does not by itself prove P(A) for
  any A.

---------------------------------------------------------------------------------------------------------------------------------

## §8. Negative theorem: a plus-only and a minus-only class in a "clean" coset

For N' ≥ 2 and a unit u mod N' with 1 ≤ u ≤ N'−1, put B(N', u) = N'Z_{≥0} ∪ (u + N'Z_{<0}). Since 0 < u < N',
u + N'Z_{<0} = {n < 0 : n ≡ u (mod N')}.

**Lemma F0 [proved].** ¬P(B(N', u)) for every N' ≥ 2 and every unit u.

*Proof.*
- (N', u) = (2, 1): B(2,1) = A_★, and Theorem 1 applies.
- N' ≥ 3, u = 1: Theorem G with (N, s) = (N', 1) gives spec f = B(N',1) and spec g ⊂ Z ∖ B(N',1), with f ḡ ≡ 1.
- General u: take k = u, which is ≥ 1 and a unit mod N'. Write n = km.
  - n ∈ N'Z_{≥0} ⟺ m ∈ N'Z_{≥0}.
  - n ∈ u + N'Z_{<0} ⟺ (km ≡ u and m < 0) ⟺ (m ≡ 1 and m < 0).
  - So B(N',u) ∩ kZ = k·B(N',1), and Lemma I(v) gives ¬P(B(N',u)). ∎

**Theorem F [proved].** Let A be eventually N-periodic. Let r be plus-only and s minus-only. Put d = gcd(s−r, N), N' = N/d, and
let C = {ρ ∈ Z/N : ρ ≡ r (mod d)}; C contains r and s, and |C| = N'. If every class in C ∖ {r, s} is *neither*, or every class
in C ∖ {r, s} is *both*, then ¬P(A).

*Proof.*

*Neither case.* By Lemma I(iv) we may take A = A^nf.
1. Every n ≡ r (mod d) lies in a class of C. So, with representatives r, s ∈ {0,…,N−1},
   A ∩ (r + dZ) = (r + NZ_{≥0}) ∪ (s + NZ_{<0}).
2. Translating, (A − r) ∩ dZ = NZ_{≥0} ∪ ((s−r) + NZ_{<0}).
3. Let u ∈ {1,…,N'−1} with u ≡ (s−r)/d (mod N'); u is a unit mod N'. Then
   d·B(N',u) = NZ_{≥0} ∪ (du + NZ_{<0}), and du ≡ s−r (mod N).
4. So (A−r) ∩ dZ and d·B(N',u) differ by a finite set. Put A'' = ((A−r) ∖ dZ) ∪ d·B(N',u). Then A'' ∩ dZ = d·B(N',u), and
   A'' Δ (A−r) is finite.
5. By Lemma F0 and Lemma I(v), ¬P(A''). By I(iv), ¬P(A−r). By I(ii), ¬P(A).

*Both case.* Pass to Z∖A, whose patterns are the complements of R_±. There s is plus-only, r is minus-only, and the classes of
C ∖ {r,s} are neither. d and C are unchanged. Apply the neither case, then Lemma I(i). ∎

**Corollary F1 [proved].**
- (a) If some plus-only r and minus-only s satisfy 2(s−r) ≡ 0 (mod N), then ¬P(A). Here N' = 2, C = {r,s}, and the condition
  on the other classes is vacuous.
- (b) N = 2: for eventually 2-periodic A, P(A) ⟺ R_+ and R_− are nested.
  - "⟸" is Theorem N.
  - If they are not nested, then R_+ = {r} and R_− = {s} with {r,s} = {0,1}, and (a) applies.
- (c) N = 3: if R_+, R_− are not nested, then ¬P(A), unless R_+ ⊔ R_− = Z/3 with both parts nonempty.
  - Indeed, if r is plus-only and s minus-only, then d = 1 and C = Z/3. The third class is plus-only, minus-only, neither or both.
  - Theorem F covers neither and both.
  - In the remaining cases (R_+, R_−) = ({r, t}, {s}) or ({r}, {s, t}), i.e. a partition of Z/3.
  - Up to translation and complement (Lemma I) the exceptional case is the single set

    **A_III = {n ≥ 0 : 3 | n} ∪ {n < 0 : 3 ∤ n}** (R_+ = {0}, R_− = {1, 2}).

**Remark 8.1 (Theorem F never applies to A_III, at any period).**
- Regard A_III as eventually 3k-periodic. Every class mod 3k is plus-only (ρ ≡ 0 mod 3) or minus-only (ρ ≢ 0 mod 3).
- Theorem F then needs C ∖ {r,s} = ∅, i.e. N' = 2 and s − r ≡ 3k/2 (mod 3k). That forces k even.
- But then 3 | s − r, contradicting r ≡ 0 ≢ s (mod 3).

---------------------------------------------------------------------------------------------------------------------------------

## §9. Open cases and the smallest missing lemmas

### 9.1 The complementary-pattern set A_III [open]

A_III = 3Z_{≥0} ∪ (1 + 3Z_{<0}) ∪ (2 + 3Z_{<0}): class 0 is plus-only, and classes 1 and 2 are minus-only.

Neither Theorem N (the patterns are not nested) nor Theorem F (Remark 8.1) applies. With ζ = e^{3it}, a pair (f, g) for A_III has:
- F_0 ∈ H¹ and conj(F_1), conj(F_2) ∈ H¹_0;
- conj(G_0) ∈ H¹_0 and G_1, G_2 ∈ H¹.

By Lemma P(iii):
- T_0 = U + conj(V), with U = F_0 conj(G_0) and V = conj(F_1) G_1 + conj(F_2) G_2, both in H^{1/2}_0;
- T_1 = e^{it} [F_1 conj(G_0) + F_2 conj(G_1) + ζ̄ F_0 conj(G_2)];
- T_2 = e^{−it} [ζ F_2 conj(G_0) + F_0 conj(G_1) + F_1 conj(G_2)].

The task is to decide whether T_0, T_1, T_2 ∈ L¹ forces ∫ T_0 = 0.

**Positive direction: the smallest missing lemma.**
- In Lemma 2C the conclusion came from |UV|^{1/2} ∈ L¹, via the inequality of §7. That inequality applies verbatim here:
  *if |UV|^{1/2} ∈ L¹, then ∫ f ḡ = 0.*
- Expanding the product [proved, direct expansion]:

  T_1 T_2 = U·conj(V) + R,  R = ζF_1F_2 conj(G_0)² + F_1² conj(G_0 G_2) + ζF_2² conj(G_0 G_1) + F_0F_2 conj(G_1)²
                                   + F_1F_2 conj(G_1 G_2) + ζ̄F_0² conj(G_1 G_2) + ζ̄F_0F_1 conj(G_2)².

- T_1 T_2 ∈ L^{1/2}. So **"R ∈ L^{1/2}"**, or any other bound on |UV|^{1/2} in L¹, would prove P(A_III).
- Nothing in hand controls R. Each of its terms is a product of four components, with no individual integrability.

**Negative direction: a tool for an f = 1/ḡ construction.**

**Lemma 9.1 [proved, algebra as in §2 Step 3].** Let f = F_0 + e^{it} F_1 + e^{2it} F_2, with F_ρ functions of ζ = e^{3it}, and
assume 𝒩 := F_0³ + ζF_1³ + ζ²F_2³ − 3ζF_0F_1F_2 ≠ 0 a.e. Then g = 1/f̄ has polyphase components g_ρ = e^{iρt} G_ρ(ζ) with

  conj(G_0) = (F_0² − ζF_1F_2)/𝒩,  conj(G_1) = ζ(F_1² − F_0F_2)/𝒩,  conj(G_2) = ζ(ζF_2² − F_0F_1)/𝒩.

*Proof.*
1. Put X = conj(F_0), Y = e^{−it} conj(F_1), Z = e^{−2it} conj(F_2). Then conj(f(t_k)) = X + η_k Y + η_k² Z with
   η_k = ω^{−k}, and Π_k (X + η_kY + η_k²Z) = X³ + Y³ + Z³ − 3XYZ = conj(𝒩).
2. The product of the two other factors is (X² − YZ) + η(Z² − XY) + η²(Y² − XZ). Hence
   g(t_k) = [(X² − YZ) + ω^{−k}(Z² − XY) + ω^{−2k}(Y² − XZ)] / conj(𝒩).
3. Read off the ρ = 0, 2, 1 components and conjugate. ∎

*Check.* Theorem G with (N, s) = (3, 1) is the case F_0 = a, F_1 = ζ̄ā, F_2 = 0. It gives 𝒩 = ζ̄ and conj(G_2) = −ζ|a|², which
is not anti-analytic. That is why it does not serve A_III.

So a counterexample for A_III with f ḡ ≡ 1 exists iff there are F_0 ∈ H¹ and conj(F_1), conj(F_2) ∈ H¹_0 with 𝒩 ≠ 0 a.e.
such that:
- conj(G_0) = (F_0² − ζF_1F_2)/𝒩 ∈ H¹_0;
- conj(G_1) = ζ(F_1² − F_0F_2)/𝒩 and conj(G_2) = ζ(ζF_2² − F_0F_1)/𝒩 have spectra in Z_{≤0}, i.e. G_1, G_2 ∈ H¹;
- f = F_0 + e^{it}F_1 + e^{2it}F_2 and g lie in L¹.

**A failed sub-ansatz [failed; computation written out here].** Let f use only classes 0 and 2 (F_1 = 0). Take the direct
analogue of §2:
- F_0 = c ζ^n (1+ζ)^{−β} and F_2 = ζ̄·conj(d ζ^m (1+ζ)^{−β}), with n, m ≥ 0 and K = 3β ∈ Z.

Then:
- 𝒩 = (1+ζ)^{−K} (c³ζ^{3n} + conj(d)³ ζ^{K−1−3m}), which is analytic.
- The phases cancel in F_0·d·conj(ζ^m(1+ζ)^{−β}) = c conj(d) ζ^{n−m} |1+ζ|^{−2β}. Hence
  conj(G_1) = −c conj(d) ζ^{n−m} · R^β e^{3iβθ/2} / (c³ζ^{3n} + conj(d)³ζ^{K−1−3m}),
  where ζ = e^{iθ}, |θ| < π, and R = |1+ζ|.

Classify by type. A function c R^γ e^{iκθ/2}, times a rational function of ζ, is:
- of analytic type iff (κ−γ)/2 ∈ Z;
- of anti-analytic type iff (κ+γ)/2 ∈ Z.

Otherwise its singularity at θ = ±π has the wrong ratio of one-sided phases, and its spectrum is two-sided. Rational factors
(1+ζ)^{−j} preserve this classification. Here γ = β and κ = 3β:
- G_1 ∈ H¹ would need 2β ∈ Z;
- together with 3β ∈ Z this forces β ∈ Z, i.e. no singularity at all.

The case F_2 = 0 behaves the same way: there it is conj(G_2) = −F_0 conj(P)/𝒩, which contains the Theorem G case
conj(G_2) = −ζ|a|². So **pure-power analogues of §2 with f on two of the three classes and equal exponents fail for A_III.**
This is an obstruction to one ansatz only, not evidence for P(A_III).

**Status [open].**
- We have no construction, and no proof.
- Remaining natural attempts:
  - all three F_j nonzero, with exponents β_j chosen so that the four terms of 𝒩 are rational in ζ up to a common factor
    (1+ζ)^{−c} (this forces arithmetic relations among the β_j);
  - or a different singular structure (several singular points, logarithmic factors).

  A systematic search over the first family is a well-defined finite task for the computation role.

### 9.2 Mixed cosets [open]

Smallest case: N = 4, R_+ = {0}, R_− = {1}, class 2 neither, class 3 both. So A_mix = 4Z_{≥0} ∪ (1+4Z_{<0}) ∪ (3+4Z).
- Theorem N does not apply (not nested). Theorem F does not apply (d = 1, C = Z/4, and the other classes are of different types).
- Here f may use class 3 freely, while g must vanish there; g may use class 2 freely.
- Corollary F1(a) does not apply, since s − r = 1 has order 4.
- A counterexample would need a variant of Theorem G in which f also carries a full class-3 component.

### 9.3 Not eventually periodic A [open, untouched]

Examples: lacunary A, or sets defined by density conditions. The polyphase method needs some arithmetic structure. For general A
the reformulation of Prop E (hereditary completeness in L²(w)) may be the better language.

### 9.4 A question

Is P(A), for eventually periodic A, equivalent to nestedness of R_+ and R_−? For N = 2 it is (Cor F1(b)). For N = 3 the answer
hinges on A_III alone.

---------------------------------------------------------------------------------------------------------------------------------

## §10. Numerical evidence [numerical]

All scripts are in `code_A/`, use mpmath, and save their output to `*_out.txt`. Numerics are evidence only; none of the proofs
above depends on them.

- `check_N2.py` (Theorem 1, 30 digits):
  - the closed forms of (d) agree with the definitions to 1.4e−27;
  - mean of f ḡ = 1.0000000000000000001;
  - |f̂| ≈ 1e−16 on Z∖A_★ and |ĝ| ≈ 2e−16 on A_★ (quadrature limited);
  - nonzero coefficients equal binom(−1/2,k).
- `check_N3.py` (§2.3, N = 3):
  - max |f ḡ − 1| = 1.3e−28;
  - ∫|f| dm = 1.3333 and ∫|g| dm = 1.8203;
  - |ĝ| ≤ 1.7e−11 on spec f (quadrature limited), and |f̂| ≤ 1.4e−21 off it.
- `check_general.py` (Theorem G; (N,s) = (3,1), (4,1), (5,1), (5,2), (5,3), (6,1), (7,3), (7,5)):
  - the polyphase components g_ρ, computed by averaging g = 1/f̄ over the N translates, agree with the closed forms of Theorem
    G(c) to ≤ 8e−22 at 40 random points per case;
  - its direct coefficient quadrature is degraded for small α by the endpoint singularity |t−τ|^{α−1} (error ≈ 10^{−25α});
    this is superseded by the next script.
- `check_general_coeffs.py` (same 8 cases):
  - Lemma G5's arc formula, checked against the definition, has relative error ≤ 7e−30;
  - coefficients are computed by tanh-sinh in the distance to each arc endpoint, after the substitution ε = (π/N)u^k with
    k ≥ max(1/α, 1/(1−α));
  - max |ĝ(n)| over n ∈ spec f, |n| ≤ 2N+2, is ≤ 2.5e−20 in every case, against max |ĝ| ≈ 1–2.7 off spec f; this is consistent
    with the step-halving error estimates (≤ 5e−19);
  - |f̂(n) − formula of Theorem G(a)| ≤ 3e−30.

---------------------------------------------------------------------------------------------------------------------------------

## §11. Hypotheses check for cited results

- **(F1)** is used for H¹ identifications of L¹ functions with one-sided spectra, in Thm N, Lemma 2C and Thm G Step 5.
  Hypothesis: h ∈ L¹ with one-sided spectrum. Checked each time via Lemma P(ii).
- **(F2)** is used for products of an H¹ and an H¹_0 function, giving H^{1/2}, in Thm N and Lemma 2C. Hypotheses: both factors
  are in Hardy spaces. Checked.
- **(F3) and (F4)** are used only through (F5). Hypotheses: U ∈ H^{1/2} and U* ∈ L¹. In Thm N, U* = 𝒯 or V* = conj(𝒯) with
  𝒯 ∈ L¹ by Lemma P(iii). In Lemma 2C, |U*|, |V*| ≤ 2|𝒯| + √2|U*V*|^{1/2}.
- **Fejér** (Cor 2.8(i), Thm L): σ_n h → h in L^p for 1 ≤ p < ∞; a.e. and boundedly for h ∈ L^∞.
- **Hunt–Muckenhoupt–Wheeden** is used only in a remark (§4(i)) and in no proof.

---------------------------------------------------------------------------------------------------------------------------------

## §12. Claims ledger (constructor A)

All "[proved]" entries have complete written proofs above; hostile audit and blind reconstruction are pending (ROLES.md).

| id | claim | tag | where |
|----|-------|-----|-------|
| C1 | Theorem 1: explicit f, g ∈ L^{2−}(T), spec f = A_★, spec g = Z∖A_★, f ḡ = 1 + sgn cos t, ∫ f ḡ = 1 | [proved] | §1 |
| C2 | Theorem G: f ḡ ≡ 1 family; f ∈ L^p ⟺ p < 1/α, g ∈ L^q ⟺ q < 1/(1−α), α = (N−s−1)/N | [proved] | §2.2 |
| C2' | Lemma G5 (arc formula, zeros, sharpness) | [proved] | §2.2 |
| C3 | Cor 2.8: Q_{p,q} ⟺ 1/p + 1/q ≤ 1 | [proved] | §2.4 |
| C4 | Theorem L: the line, spectra at distance ≥ 1/2 | [proved] | §3 |
| C5 | Prop E / Cor E1: Q ⟺ hereditary completeness of {e^{int}} in all L²(w), w, 1/w ∈ L¹ | [proved]; novelty unchecked | §4 |
| C5' | Cor E2: explicit weight w = \|cos t\|^{(1/2)sgn cos t} | [proved] | §4 |
| C6 | Lemma I, Cor I1: invariances | [proved] | §5 |
| C7 | Theorem N: nested end patterns ⇒ P(A); Cor N1 | [proved] | §6 |
| C8 | Lemma 2C: two-class obstruction for M ≥ 3 | [proved] | §7 |
| C9 | Lemma F0, Theorem F: clean coset ⇒ ¬P(A) | [proved] | §8 |
| C10 | Cor F1: N = 2 classification; N = 3 except A_III | [proved] | §8 |
| C11 | P(A_III)? Missing lemma: \|UV\|^{1/2} ∈ L¹, e.g. via R ∈ L^{1/2} (positive); or the f = 1/ḡ system of Lemma 9.1 (negative) | [to prove / disprove] | §9.1 |
| C12 | Mixed cosets (A_mix); non-periodic A | [to prove / disprove] | §9.2–9.3 |
| C13 | Numerics for C1, C2 | [numerical] | §10 |
| F1 | N = 2 symmetric pure-power ansatz with f ḡ ≡ 1 | [failed] (forces exponent 1/2, gives C1) | — |
| F2 | General N with a = (1+ζ)^{−1/N} | [failed] (D has interior zeros for N ≥ 4) | — |
| F3 | Exponent index k = N−s+1 | [failed] (conj(G_0) does not vanish at 0) | — |
| F4 | A_III: pure-power analogue of §2 with f on two of three classes, equal exponents | [failed] (third-class component of g two-sided unless β ∈ Z) | §9.1 |
