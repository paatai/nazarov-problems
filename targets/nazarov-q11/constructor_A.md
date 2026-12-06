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
  boundary function of F. H¹_0 = {F ∈ H¹ : F(0) = 0}.
- binom(−β, k) = (−β)(−β−1)⋯(−β−k+1)/k!. For β ∉ Z_{≤0} this is real and nonzero for every k ≥ 0.

Facts used. All are standard; references are to P. L. Duren, *Theory of H^p spaces*, Academic Press 1970.
- **(F1)** Let h ∈ L¹(T) with ĥ(n) = 0 for all n < 0, and let F = P[h] be its Poisson integral. Then
  F(z) = Σ_{n≥0} ĥ(n) z^n is analytic in D, sup_ρ ∫|F(ρe^{iθ})| dm ≤ ‖h‖_1 (so F ∈ H¹), and F* = h a.e. (Fatou's theorem).
  Conversely, every F ∈ H¹ has F* ∈ L¹ with F = P[F*] (Duren Thm 3.1/3.4). Hence the coefficients of F* are the Taylor
  coefficients for n ≥ 0 and 0 for n < 0, and ∫ F* dm = F(0).
- **(F2)** (Hölder on circles) If F ∈ H^p and G ∈ H^q with p, q ∈ (0,∞], then FG ∈ H^r with 1/r = 1/p + 1/q, and
  (FG)* = F*G* a.e. Each H^r is a vector space.
- **(F3)** H^p ⊂ N⁺ for every p > 0, by the canonical factorisation F = B S_μ O (Duren Thm 2.8).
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
