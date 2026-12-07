STATUS (2026-12-07 18:40 UTC): COMPLETE (level 1). Verdicts: G1 VALID; G2 VALID (sharp upper bound on P uses Seip–Wallstén, unconditional factor π/3.17 = 0.991); G3 VALID for 0 ≤ θ < 4/A₊ (literal "all θ < 4/A₊" needs θ > −4/A₋). Comparison with constructor_A not done (blindness rule).

# Blind reconstruction (level 1) — target gef-deviations (N078), claims G1–G3

Level: **1** (statements only). Inputs used: `blind_statements.md`; `NOTE.md` §§1–5 (setting, normalization, known results, case
split, forbidden routes); the ICM 2010 survey statement quoted in `NOTE.md` §1; general literature: Seip's announcement
arXiv:math/9204238 (= Bull. AMS 26 (1992) 322–328) for the exact statement of the Seip–Wallstén theorem, and Hough–Krishnapur–Peres–Virág
(HKPV), *Zeros of Gaussian analytic functions and determinantal point processes*, AMS 2009, Lemma 3.5.2. I did **not** open
`constructor_A.md`, `NOTE.md` §6, any `audit_*` file, `code_A/`, or any other agent's work on this target. Consequently the
"compare with the written proof" step of the protocol is **not** done here (blindness rule); it is left to the coordinator.

## 0. Verdicts

| claim | verdict | inputs |
|---|---|---|
| G1 | **VALID** | no interpolation theory needed (a sparse lattice with an explicit Schur-test Riesz bound suffices) |
| G2 | **VALID** | lower bound on probabilities: unconditional; upper bound on probabilities with the sharp slope 4/A_±: Seip–Wallstén (sufficiency, for lattices); unconditionally the slope is obtained up to the factor π/3.17 = 0.9910 |
| G3 | **VALID** for 0 ≤ θ < 4/A₊ (and, symmetrically, −4/A₋ < θ ≤ 0) | as G2; the r⁴ lower bound is unconditional |

Caveat (quantifier reading, G3): "Λ_r(θ) = O((r+1)²) for θ < 4/A₊" must be read for θ ≥ 0 (or θ > −4/A₋). For θ < −4/A₋ one has
Λ_r(θ) ≥ c r⁴ (apply the G3 lower bound to −h), so the literal "all θ < 4/A₊" is false for very negative θ. This is a reading issue,
not a mathematical error in the intended statement.

Key ideas.
* **Upper bounds on probabilities / exponential moments (lattice averaging).** For any lattice Λ with fundamental cell Q,
  ∫ b(z)(u(z)+γ/2) dm(z) = ∫_Q Σ_{λ∈Λ} b(x+λ)(u(x+λ)+γ/2) dm(x). Jensen for the probability measure dm/|Q| on Q gives
  E exp(∫ b(u+γ/2)) ≤ sup_x E Π_{a∈x+Λ} (|F̂(a)| e^{γ/2})^{|Q| b(a)}. The vector (F̂(a))_{a∈x+Λ} is Gaussian with covariance equal to
  the Gram matrix G of normalized Fock-space kernels. If these form a Riesz sequence (G ≥ cI), its density is at most
  (πc)^{−n} e^{−|w|²/‖G‖}, so the expectation factorizes up to e^{O(n)}, n ≍ r². Each factor E|ξ|^{β} is finite iff β > −2,
  i.e. |Q|·θA₊/(2π) < 2. Letting |Q| ↓ π (Seip–Wallstén) gives the sharp threshold θ < 4/A₊. A sparse lattice (|Q| ≈ 4 log(1/θ), G ≈ I)
  gives Λ_r(θ) ≲ r²θ² log(1/θ) and hence the κ²/log(1/κ) bound.
* **Lower bounds on probabilities (rescaled coefficients).** Translate a maximum point of −Δh to 0 and multiply the first N+1 ≈ ρ²r²
  Taylor coefficients by e^{−s}. The likelihood ratio is ≥ e^{−2s(N+1)}. The rescaled function F^{(s)} is again a centered Gaussian
  analytic function, so E log|F̂^{(s)}| = ½ log v_s − γ/2 explicitly (≈ −s on the disc |z|² < N, ≈ 0 outside), and the covariance of
  log-moduli is ¼Li₂(|corr|²), which decays off a thin annulus. Chebyshev gives 2πr² n̄ ≥ (1−o(1))(A₊−ε)πsN with probability ≥ 1/2.
  The cost 2s(N+1) then equals (1+o(1))·4r²λ/A₊.

---

## 1. Notation and reductions

* F(z) = Σ ζ_n zⁿ/√(n!), F̂(z) = F(z)e^{−|z|²/2}, u = log|F̂|; γ = Euler's constant; ξ denotes a standard complex Gaussian
  (E|ξ|² = 1, Eξ² = 0); E log|ξ| = −γ/2, Var log|ξ| = π²/24 (because |ξ|² ~ Exp(1), Var log Exp(1) = π²/6).
* h ∈ C²₀ real, h ≢ 0, supp h ⊂ D(0,R_h); M := ‖Δh‖_∞ = max(A₊, A₋).
* X_r := 2πr² n̄(r,h) = ∫ Δh(z/r)(u(z)+γ/2) dm(z) (the given identity). With λ = t/r:
  {±r n̄ > t} = {±n̄ > λ} = {±X_r > 2πr²λ}, and 4rt/A = 4r²λ/A.
* Λ_r(θ) = log E e^{θr² n̄} = log E exp((θ/2π) X_r). By Jensen, Λ_r(θ) ≥ θ r² E n̄ = 0.
* Sign reduction: n̄(r,−h) = −n̄(r,h), A₊(−h) = A₋(h). All statements for the sign "−" follow from those for "+" applied to −h.
  Below we treat "+" only.

## 2. External tools (with hypotheses)

* **(T0) Translation invariance** [NOTE §3]. For z₀ ∈ ℂ, F_{z₀}(z) := F(z+z₀) e^{−z z̄₀ − |z₀|²/2} has the same law as F (both are
  centered Gaussian analytic functions with covariance e^{z w̄}), and |F̂_{z₀}(z)| = |F̂(z+z₀)|.
* **(T1) Gaussian density.** A centered circular complex Gaussian vector W ∈ ℂⁿ with covariance Σ = E WW* > 0 has density
  (πⁿ det Σ)^{−1} exp(−w*Σ^{−1}w). If cI ≤ Σ ≤ LI, the density is ≤ (πc)^{−n} exp(−|w|²/L). Moreover
  (1/π)∫_ℂ |w|^β e^{−|w|²/L} dm(w) = L^{1+β/2} Γ(1+β/2) for β > −2.
* **(T2) Covariance of log-moduli** [HKPV, Lemma 3.5.2]. If (ξ₁, ξ₂) is a centered jointly circular complex Gaussian pair with
  E|ξ_j|² = 1 and E ξ₁ ξ̄₂ = ρ, then Cov(log|ξ₁|, log|ξ₂|) = ¼ Li₂(|ρ|²) = ¼ Σ_{k≥1} |ρ|^{2k}/k². Since Li₂ is convex on [0,1] with
  Li₂(0) = 0 and Li₂(1) = π²/6, this is ≤ (π²/24)|ρ|². (Proof sketch: the Laguerre expansion log x = −γ − Σ_{k≥1} L_k(x)/k in L²(e^{−x}dx)
  together with E L_j(|ξ₁|²) L_k(|ξ₂|²) = 1_{j=k}|ρ|^{2k}.)
* **(T3) Poisson Chernoff bounds.** With I(x) = x log x − x + 1: P(Poi(μ) ≥ k) ≤ e^{−μ I(k/μ)} for k ≥ μ, and P(Poi(μ) ≤ k) ≤ e^{−μI(k/μ)}
  for k ≤ μ. For an integer N ≥ 1 and 0 < δ ≤ 1/2, the map μ ↦ μI(N/μ) = N log(N/μ) − N + μ is decreasing on (0,N) and increasing on (N,∞), so
  Q_z := P(Poi(|z|²) > N) ≤ e^{−N(−log(1−δ)−δ)} ≤ e^{−Nδ²/2} if |z|² ≤ N(1−δ), and
  P_z := P(Poi(|z|²) ≤ N) ≤ e^{−N(δ−log(1+δ))} ≤ e^{−Nδ²/3} if |z|² ≥ N(1+δ).
  Note e^{−|z|²} Σ_{n>N} |z|^{2n}/n! = Q_z and e^{−|z|²} Σ_{n≤N} |z|^{2n}/n! = P_z.
* **(T4) Seip–Wallstén** [K. Seip, J. reine angew. Math. 429 (1992) 91–106; K. Seip and R. Wallstén, ibid. 107–113; announced in
  arXiv:math/9204238, Theorem 1.2, with the sufficiency due jointly to Seip and Wallstén]. Let α > 0 and let F²_α be the space of
  entire f with ‖f‖² = ∫|f|² (α/π) e^{−α|z|²} dm < ∞; its kernel is e^{α z̄ ζ}. A discrete set Γ = {z_j} is a *set of interpolation*
  (for every (a_j) ∈ ℓ² there is f ∈ F²_α with e^{−α|z_j|²/2} f(z_j) = a_j for all j) **iff** Γ is uniformly discrete and
  D⁺(Γ) < α/π (D⁺ = upper Beurling–Landau density). Used only with α = 1, only the sufficiency, and only for lattices
  Λ of covolume |Q| > π (then D⁺ = 1/|Q| < 1/π).
* **(T5) Schur test.** For a Hermitian matrix E: ‖E‖ ≤ max_i Σ_j |E_{ij}|.
* **(T6) Elementary.** Jensen's inequality for exp; Chebyshev and Markov inequalities; the Taylor expansion
  log Γ(1+x) = −γx + Σ_{k≥2} ζ(k)(−x)^k/k, which gives log Γ(1+x) + γx ≤ (π²/6)x² for |x| ≤ 1/2; and log(1+e) ≥ e − e² for e ≥ −1/2.

---

## 3. Upper bounds on exponential moments

For a lattice Λ ⊂ ℂ with fundamental parallelogram Q, put ε₁(Λ) := Σ_{λ∈Λ∖{0}} e^{−|λ|²/2}. For a finite set S ⊂ ℂ write
G_S := (e^{a b̄ − |a|²/2 − |b|²/2})_{a,b∈S}. By the covariance E F(z)F̄(w) = e^{z w̄}, **G_S is the covariance matrix of the
Gaussian vector (F̂(a))_{a∈S}**. It is also the Gram matrix of the normalized kernels k_a = e^{−|a|²/2} e^{ā·(·)} of F²₁, up to complex
conjugation (⟨k_a, k_b⟩ = conj(G_S)_{ab}). Moreover |(G_S)_{ab}| = e^{−|a−b|²/2}.

**Lemma 3.1 (Gram matrices of shifted lattices).** Let x ∈ ℂ and let S ⊂ x+Λ be finite.
(i) ‖G_S‖ ≤ 1 + ε₁(Λ).
(ii) If ε₁(Λ) < 1, then G_S ≥ (1 − ε₁(Λ)) I.
(iii) If |Q| > π, there is c_Λ > 0 such that G_S ≥ c_Λ I for all x and all finite S ⊂ x+Λ.

*Proof.* (i), (ii): G_S = I + E_S, where E_S is Hermitian with zero diagonal and |(E_S)_{ab}| = e^{−|a−b|²/2}. The row sums are
≤ Σ_{λ≠0} e^{−|λ|²/2} = ε₁, so ‖E_S‖ ≤ ε₁ by (T5).
(iii) Let G^{(x)} := (e^{a b̄ − |a|²/2 − |b|²/2})_{a,b∈x+Λ}, an operator on ℓ²(Λ) after the identification a = x+λ.
The identity a b̄ − |a|²/2 − |b|²/2 = −|a−b|²/2 + i Im(a b̄), with a = x+λ and b = x+μ, gives
Im(a b̄) = Im(λμ̄) + φ(λ) − φ(μ), where φ(λ) = Im(λ x̄). Hence G^{(x)} = D_x G^{(0)} D_x* with the unitary diagonal D_x = diag(e^{iφ(λ)}),
and it suffices to show that G^{(0)} ≥ c I on ℓ²(Λ).
Let T: F²₁ → ℓ²(Λ), Tf = (e^{−|a|²/2} f(a))_{a∈Λ} = (⟨f, k_a⟩)_a. T is bounded because Λ is uniformly discrete. Indeed, with q the minimal
distance, the sub-mean-value property of |f(z) e^{−āz}|² on D(a,q/2) gives
|f(a)|² e^{−|a|²} ≤ (4e^{q²/4}/(πq²)) ∫_{D(a,q/2)} |f|² e^{−|z|²} dm, and the discs are disjoint.
By (T4), Λ is a set of interpolation, i.e. T is onto ℓ². Hence T* is bounded below. Indeed, by the open mapping theorem every
y ∈ ℓ² equals Tf for some f with ‖f‖ ≤ C‖y‖, so ‖y‖² = ⟨Tf, y⟩ = ⟨f, T*y⟩ ≤ C‖y‖‖T*y‖, i.e. ‖T*y‖ ≥ c₀‖y‖ with c₀ = 1/C.
Since T*y = Σ y_a k_a and ⟨k_a,k_b⟩ = e^{āb−|a|²/2−|b|²/2} = (G^{(0)})_{ba}, we get ‖T*y‖² = Σ_{a,b} (G^{(0)})_{ba} y_a ȳ_b = ⟨G^{(0)}y, y⟩.
Hence G^{(0)} ≥ c₀² I, and so is every principal submatrix. Take c_Λ = c₀². ∎

**Lemma 3.2 (lattice averaging).** Let Λ be a lattice and assume that G_S ≥ cI and ‖G_S‖ ≤ L for all x and all finite S ⊂ x+Λ.
Let b: ℂ → ℝ be bounded and measurable, with compact support, and |Q| b > −2 everywhere. For x ∈ Q put
S_x = {a ∈ x+Λ : b(a) ≠ 0} and β_a = |Q| b(a). Then
  log E exp(∫ b(z)(u(z)+γ/2) dm(z)) ≤ sup_{x∈Q} Σ_{a∈S_x} [ log(1/c) + (1+β_a/2) log L + log Γ(1+β_a/2) + γβ_a/2 ].   (3.1)
Under the weaker hypothesis "‖G_S − I‖ ≤ 1/2", the term log(1/c) may be replaced by the total −log det G_{S_x} ≤ tr((G_{S_x}−I)²).

*Proof.* Almost surely u ∈ L¹_loc, and for Lebesgue-a.e. x none of the countably many points x+λ is a zero of F. Put
Φ(x) := Σ_λ b(x+λ)(u(x+λ)+γ/2) (a finite sum). By Fubini, ∫ b(u+γ/2) dm = ∫_Q Φ dm. By Jensen for the probability measure dm/|Q|,
exp(∫_Q Φ dm) ≤ (1/|Q|) ∫_Q e^{|Q|Φ(x)} dm(x). Taking expectations (Tonelli),
E exp(∫ b(u+γ/2)) ≤ sup_x E e^{|Q|Φ(x)} = sup_x E Π_{a∈S_x} (|F̂(a)| e^{γ/2})^{β_a}.
The vector W = (F̂(a))_{a∈S_x} is centered circular Gaussian with covariance G_{S_x}, so by (T1)
E Π|W_a|^{β_a} ≤ (det G_{S_x})^{−1} Π_a L^{1+β_a/2} Γ(1+β_a/2), and det G_{S_x} ≥ c^{#S_x}. This proves (3.1).
For the variant: if E = G_S − I has ‖E‖ ≤ 1/2, then log det(I+E) = Σ log(1+e_i) ≥ Σ (e_i − e_i²) = tr E − tr E² = −tr E² by (T6),
because tr E = 0. ∎

**Proposition 3.3 (Λ_r = O(r²) below the lattice threshold).** Let Λ satisfy the hypotheses of Lemma 3.2. For every
θ ∈ [0, 4π/(|Q|A₊)) there is C = C(h,Λ,θ) such that 0 ≤ Λ_r(θ) ≤ C(1+r)² for all r > 0. Symmetrically for θ ∈ (−4π/(|Q|A₋), 0].

*Proof.* Apply Lemma 3.2 with b(z) = (θ/2π)Δh(z/r), so that ∫ b(u+γ/2) = (θ/2π)X_r = θr² n̄. Then
β_a = |Q|θΔh(a/r)/(2π) ∈ [β₋, β₊] with β₋ = −|Q|θA₊/(2π) > −2 and β₊ = |Q|θA₋/(2π). Each bracket in (3.1) is at most
C₁ := log(1/c) + (1+β₊/2) log⁺L + max_{β∈[β₋,β₊]} (log Γ(1+β/2) + γβ/2) < ∞.
Further #S_x ≤ #{λ : x+λ ∈ D(0, rR_h)} ≤ π(rR_h + diam Q)²/|Q|. The lower bound Λ_r ≥ 0 was noted in §1. ∎

**Corollary 3.4.**
(a) (*unconditional*) Take Λ = √3.17·ℤ². Then |Q| = 3.17 and q := e^{−3.17/2} ≤ 0.20496, so
ε₁ = (Σ_{n∈ℤ} q^{n²})² − 1 ≤ (1 + 2(0.20496 + 0.001765 + 10^{−6}))² − 1 ≤ 0.99785 < 1. By Lemma 3.1(i)–(ii) the hypotheses hold
with c = 0.00215 and L = 2, hence **Λ_r(θ) = O((1+r)²) for 0 ≤ θ < 4π/(3.17 A₊)**.
(b) (*with Seip–Wallstén*) For θ ∈ [0, 4/A₊) pick |Q| ∈ (π, 4π/(θA₊)) and Λ = √|Q|·ℤ². Lemma 3.1(i),(iii) gives the hypotheses, hence
**Λ_r(θ) = O((1+r)²) for every 0 ≤ θ < 4/A₊**.

**Proposition 3.5 (small θ).** There are θ₀(h) > 0 and C(h) < ∞ such that Λ_r(θ) ≤ C(h) r² θ² log(1/θ) for 0 < θ ≤ θ₀ and
r ≥ 2√(log(1/θ)).

*Proof.* Take Λ = aℤ² with a² = 4 log(1/θ) ≥ 4 (θ ≤ e^{−1}). Then q := e^{−a²/2} = θ². For q ≤ e^{−2},
Σ_n q^{n²} ≤ 1 + 2.01q, so ε₁ ≤ (1+2.01q)² − 1 ≤ 5q = 5θ² ≤ 1/2. Use the variant of Lemma 3.2 with b = (θ/2π)Δh(·/r), so that
|β_a| ≤ β_max := a²θM/(2π) = 2θ log(1/θ) M/π ≤ 1 for θ ≤ θ₀(h). The bounds are:
−log det G_{S_x} ≤ tr(E²) = Σ_{a≠a'} e^{−|a−a'|²} ≤ #S_x · ε₁;
(1+β_a/2) log L ≤ (3/2) ε₁ (with L = 1+ε₁);
log Γ(1+β_a/2) + γβ_a/2 ≤ (π²/24) β_a² (T6).
Hence Λ_r(θ) ≤ sup_x #S_x · (2.5 ε₁ + (π²/24)β_max²). Here #S_x ≤ π(rR_h + √2 a)²/a² ≤ π(R_h+√2)² r²/a² for r ≥ a, and
β_max² = a⁴θ²M²/(4π²). Therefore
Λ_r(θ) ≤ π(R_h+√2)² r² [12.5θ²/a² + (π²/24)·a²θ²M²/(4π²)] ≤ (R_h+√2)² (10 + πM²/24) · r²θ² log(1/θ). ∎

(The logarithm comes only from the lattice spacing a² ≍ log(1/θ) needed to make G ≈ I. It is the source of the κ²/log(1/κ) in G1.)

---

## 4. Lower bounds on probabilities: the rescaled-coefficient construction

Fix ε ∈ (0, A₊/2). Choose w₀ with −Δh(w₀) = A₊ and ρ = ρ(ε) ∈ (0,1) such that −Δh(w) ≥ A₊ − ε for |w − w₀| ≤ ρ. Put
h̃ = h(· + w₀), f(z) := Δh̃(z/r), R̃ := R_h + |w₀|. Then supp f ⊂ D(0, rR̃), ‖f‖_∞ = M, and f ≤ −(A₊−ε) on D(0, ρr).

**Step 1 (translation and change of measure).** By (T0) with z₀ = rw₀, X_r has the same law as X̃ := ∫ f (u+γ/2) dm. Let s > 0 and
let N ≥ 1 be an integer. Put c_n = e^{−s} for n ≤ N and c_n = 1 for n > N, and let
F^{(s)} := Σ c_n ζ_n zⁿ/√(n!), u_s := log|F^{(s)}| − |z|²/2, Y := ∫ f (u_s+γ/2) dm.
Y is the functional X̃ evaluated at the coefficient sequence (c_n ζ_n). The laws of (ζ_n) and (c_nζ_n) differ only in the first
N+1 coordinates, and the density ratio of the former with respect to the latter is Π_{n≤N} e^{−2s} exp((e^{2s}−1)|w_n|²) ≥ e^{−2s(N+1)}.
Hence, for every λ:
  P(n̄(r,h) > λ) = P(X̃ > 2πr²λ) ≥ e^{−2s(N+1)} P(Y > 2πr²λ).   (4.1)

**Step 2 (mean).** F^{(s)} is a centered Gaussian analytic function with covariance K_s(z,w) = Σ c_n² (z w̄)ⁿ/n!. Hence F̂^{(s)}(z) is
circular complex Gaussian with variance v_s(z) = e^{−2s}(1−Q_z) + Q_z ∈ [e^{−2s}, 1] (notation of (T3)), and
  m_s(z) := E[u_s(z) + γ/2] = ½ log v_s(z) ∈ [−s, 0].
Fix δ ∈ (0,1/2] and split ℂ into D_in = {|z|² ≤ N(1−δ)}, the annulus A = {N(1−δ) < |z|² < N(1+δ)} and O = {|z|² ≥ N(1+δ)}; put
T = D_in ∪ O. By (T3):
on D_in, m_s ≤ −s + ½ log(1 + e^{2s}Q_z) ≤ −s + τ₁ with τ₁ := ½ e^{2s − Nδ²/2};
on O, m_s ≥ ½ log(1 − P_z) ≥ −P_z ≥ −τ₂ with τ₂ := e^{−Nδ²/3} (assuming τ₂ ≤ 1/2).

**Step 3 (correlations on T).** Let ρ_s(z,w) := K_s(z,w) e^{−(|z|²+|w|²)/2}/√(v_s(z)v_s(w)). Cauchy–Schwarz gives
|Σ_{n∈J} (z w̄)ⁿ/n!| ≤ e^{(|z|²+|w|²)/2} √(p_J(z) p_J(w)), with p_J = Q or P according as J = {n > N} or {n ≤ N}. This yields:
* z,w ∈ D_in: K_s = e^{−2s}e^{z w̄} + (1−e^{−2s})Σ_{n>N}, and v_s ≥ e^{−2s}, so |ρ_s| ≤ e^{−|z−w|²/2} + e^{2s}√(Q_zQ_w) ≤ e^{−|z−w|²/2} + e^{2s−Nδ²/2}.
* z,w ∈ O: K_s = e^{z w̄} − (1−e^{−2s})Σ_{n≤N}, and v_s ≥ 1 − P ≥ 1/2, so |ρ_s| ≤ 2e^{−|z−w|²/2} + 2e^{−Nδ²/3}.
* z ∈ D_in, w ∈ O: |K_s| e^{−(|z|²+|w|²)/2} ≤ e^{−2s}√P_w + √Q_z, with v_s(z) ≥ e^{−2s} and v_s(w) ≥ 1/2, so
  |ρ_s| ≤ √2 (e^{−s−Nδ²/6} + e^{s−Nδ²/4}).
Altogether |ρ_s(z,w)| ≤ 2e^{−|z−w|²/2} + τ₃ on T×T, with τ₃ := 3e^{2s − Nδ²/6}.

**Step 4 (Chebyshev and Markov).** Write Y = Y_T + Y_A with Y_T = ∫_T f(u_s+γ/2) and Y_A = ∫_A f(u_s+γ/2).
* Mean of Y_T. On D_in ∩ D(0,ρr) we have f ≤ −(A₊−ε) and m_s ≤ −(s−τ₁) ≤ 0, so f m_s ≥ (A₊−ε)(s−τ₁). On O, |f m_s| ≤ Mτ₂. Hence,
  if N ≤ ρ²r² (so that D_in ⊂ D(0,ρr)),
  E Y_T ≥ (A₊−ε)(s−τ₁)·πN(1−δ) − Mτ₂·πr²R̃².
* Variance of Y_T. By (T2) applied to F̂^{(s)}(z)/√v_s(z) (Fubini is justified since E u_s(z)² ≤ 2(π²/24 + γ²/4 + s²)),
  Var Y_T = ∫∫_{T×T} f(z)f(w) ¼Li₂(|ρ_s|²) ≤ (π²/24) M² ∫∫_{D(0,rR̃)²} (8e^{−|z−w|²} + 2τ₃²) ≤ (π²/24) M² π² r²R̃² (8 + 2τ₃² r²R̃²).
  If τ₃ ≤ 1/(rR̃+1), then Var Y_T ≤ 41 M² R̃² r².
* Annulus. E|u_s+γ/2| ≤ |m_s| + (π²/24)^{1/2} ≤ s+1, so E|Y_A| ≤ M|A|(s+1) = 2πMδN(s+1).
By Chebyshev (deviation 2·sd) and Markov (factor 4), with probability ≥ 1/2:
  Y ≥ (A₊−ε)(s−τ₁)πN(1−δ) − 8πMδN(s+1) − πMτ₂r²R̃² − 13MR̃ r.   (4.2)
The hypotheses used are: N ≤ ρ²r², τ₂ ≤ 1/2, and 3e^{2s−Nδ²/6} ≤ 1/(rR̃+1), i.e.
  Nδ²/6 ≥ 2s + log(3(rR̃+1)).   (4.3)

**Proposition 4.1 (sub-macroscopic deviations).** Let λ = λ(r) satisfy λ ≥ λ₀ > 0 and λ/r² → 0 (λ ≡ κ fixed is allowed). Then
  limsup_{r→∞} (−log P(n̄(r,h) > λ)) / (4r²λ/A₊) ≤ 1.

*Proof.* Fix η ∈ (0,1). Take N = ⌊ρ²r²⌋, s = 2λ(1+η)/(ρ²(A₊−ε)) and δ = max(r^{−1/2}, (s/N)^{1/3}); then δ → 0 since s/N ≍ λ/r² → 0.
Further Nδ² ≥ max(24s, ρ²r/2) for large r (because N/s → ∞), so Nδ²/6 ≥ 2s + ρ²r/24, which proves (4.3) for large r; it also follows that
τ₁, τ₂ → 0 faster than any power of r. Since s ≥ s₀ := 2λ₀/(ρ²A₊) > 0, (4.2) gives
Y ≥ π(A₊−ε)sN·[1 − δ − τ₁/s − 8Mδ(1+1/s₀)/(A₊−ε)] − O(r) = 2πr²λ(1+η)(1 − o(1)) − O(r),
and this exceeds 2πr²λ for large r (as r²λ ≥ λ₀r² ≫ r). By (4.1),
−log P(n̄ > λ) ≤ 2s(N+1) + log 2 ≤ 4r²λ(1+η)/(A₊−ε) + 2s + log 2, with 2s = O(λ) = o(r²λ).
Let r → ∞, then η → 0 and ε → 0 (ρ depends on ε only). ∎

**Proposition 4.2 (macroscopic deviations).** For all ε ∈ (0,A₊/2) and η ∈ (0,1) there are ν > 0 and C < ∞ such that for large r
  −log P(n̄(r,h) > ν r²) ≤ (1+η)·4r²·(νr²)/(A₊−ε) + C r².

*Proof.* Choose δ ∈ (0,1/2] with δ + 16Mδ/(A₊−ε) ≤ η/(4(1+η)), and put σ := ρ²δ²/24, s := σr², N = ⌊ρ²r²⌋. Then
Nδ²/6 − 2s = 2σr² − O(1), which proves (4.3) for large r; moreover τ₁, τ₂ = e^{−Ω(r²)} and s → ∞. Set ν := σρ²(A₊−ε)/(2(1+η)) and λ := νr².
By (4.2), Y ≥ π(A₊−ε)sρ²r²(1 − η/(4(1+η)) − o(1)) − O(r²). Since 2πr²λ = π(A₊−ε)sρ²r²/(1+η) and 1 − η/(4(1+η)) > 1/(1+η), the
margin is of order r⁴, so Y > 2πr²λ for large r. By (4.1), −log P(n̄ > λ) ≤ 2σr²(ρ²r²+1) + log 2 = 4(1+η)r²λ/(A₊−ε) + 2σr² + log 2. ∎

---

## 5. Proofs of the claims

**G1.** Fix κ > 0 and the sign "+".
* *limsup ≤ 4κ/A₊ (< ∞):* Proposition 4.1 with λ ≡ κ.
* *liminf ≥ c(h)κ²/log(1/κ) for small κ:* By Chebyshev, −log P(n̄ > κ) ≥ θr²κ − Λ_r(θ) for every θ > 0. Take θ = κ/(4C log(1/κ)), where
  C = C(h) is the constant of Proposition 3.5. For κ ≤ κ₀(h) we have θ ≤ θ₀ and θ ≥ κ², so log(1/θ) ≤ 2 log(1/κ) and
  Cθ² log(1/θ) ≤ θκ/2. Hence, for r ≥ 2√(log(1/θ)), −log P ≥ θκr²/2 = κ²r²/(8C log(1/κ)).
* *liminf > 0 for every κ:* P(n̄ > κ) is non-increasing in κ, so the liminf at κ is ≥ the liminf at min(κ,κ₀) > 0.
* The sign "−": apply the above to −h.

No interpolation theorem is used: Proposition 3.5 uses only the Schur test.

**G2.** Let t/r → ∞ and t/r³ → 0, i.e. λ = t/r → ∞ and λ/r² → 0.
* *Upper bound on the probability (sharp; uses T4):* for θ < 4/A₊, Corollary 3.4(b) and Chebyshev give
  −log P(n̄ > λ) ≥ θr²λ − C_θ(1+r)² = θr²λ(1 − o(1)), since λ → ∞. Letting θ ↑ 4/A₊ gives liminf (−log P)/(4r²λ/A₊) ≥ 1.
  Only λ → ∞ is needed here.
* *Unconditional version:* the same argument with Corollary 3.4(a) gives liminf ≥ π/3.17 = 0.99104.
* *Lower bound on the probability (sharp; unconditional):* Proposition 4.1 gives limsup ≤ 1. Only λ/r² → 0 is needed here.
* Together: log P{r n̄ > t} = −(1+o(1)) 4rt/A₊; the "−" sign is the same with A₋. Since 4rt/A → ∞,
  log(P₊ + P₋) = max(log P₊, log P₋) + O(1), which gives log P{r|n̄| > t} = −(1+o(1)) 4rt/‖Δh‖_∞.

**G3.**
* *Λ_r(θ) = O((r+1)²):* for 0 ≤ θ < 4/A₊ with T4 (Corollary 3.4(b)), and for 0 ≤ θ < 4π/(3.17A₊) unconditionally (Corollary 3.4(a)).
  The bound is two-sided because Λ_r ≥ 0.
* *Λ_r(θ) ≥ c r⁴ for θ > 4/A₊:* choose ε, η with θ > 4(1+η)/(A₊−ε). Proposition 4.2 gives
  Λ_r(θ) ≥ θr²(νr²) + log P(n̄ > νr²) ≥ νr⁴ [θ − 4(1+η)/(A₊−ε)] − Cr² ≥ c r⁴ for large r. This is unconditional.
* *Failure of Gaussian asymptotics:* in the survey's normalization, {r n̄ > tσ‖Δh‖₂} with t = Kr is {n̄ > κ}, κ = Kσ‖Δh‖₂.
  Gaussian asymptotics would force −log P = (K²/2 + o(1)) r². G1 (Proposition 4.1) gives −log P ≤ (4Kσ‖Δh‖₂/A₊ + o(1)) r², which is
  smaller than K²r²/2 when K > 8σ‖Δh‖₂/A₊. This is unconditional. (Check of σ: with (T2) for the GEF,
  Var X_r ≈ ¼ r²‖Δh‖₂² ∫Li₂(e^{−|ζ|²}) dm(ζ) = ¼ r²‖Δh‖₂² πζ(3), so Var n̄ ≈ ζ(3)‖Δh‖₂²/(16π r²), i.e. σ² = ζ(3)/(16π).)

---

## 6. Remarks

**6.1 Which inputs the sharp slope 4/A_± needs.**
* *Lower bounds on probabilities* (−log P ≤ (1+o(1))4r²λ/A₊ for λ/r² → 0; G1's limsup ≤ 4κ/A₊; G3's Λ_r ≥ cr⁴ for θ > 4/A₊; the failure
  of Gaussian asymptotics) need only (T0), the Gaussian change of measure (4.1), the log-modulus covariance lemma (T2), Poisson tails
  (T3), and Chebyshev/Markov. No lattice and no interpolation theory are involved.
* *Upper bounds on probabilities with the sharp slope* (G2 liminf ≥ 1, G3's O(r²) up to 4/A₊) need lattices of covolume |Q| ↓ π whose
  normalized Fock kernels form Riesz sequences, uniformly over shifts. This is the lattice case of Seip–Wallstén (T4). I see no way around
  some input of this type: the method's threshold is exactly "|Q|·(slope)/(2π) < 2", so any covolume above π costs a factor π/|Q|.
* *Unconditional* (Schur test only):
  - square lattice: Riesz bound for |Q| > 3.1663, i.e. factor π/3.1663 = 0.9922; the value 3.17 quoted in the claim gives π/3.17 = 0.9910
    (Corollary 3.4(a));
  - hexagonal lattice: Riesz bound for covolume > 3.1553 (nearest-neighbour distance² > 3.6435), i.e. factor 0.9956.
  So the claim's "within a factor 0.991" is confirmed, and slightly improvable by the same argument.
* Why both sides agree. In the construction, depth-s suppression on a disc of area S costs 2s per rescaled coefficient, with ≈ S/π
  coefficients, i.e. (2/π)sS in total. In the upper bound, each lattice point carries a factor E|ξ|^{−β} that is finite iff β < 2, with
  1/|Q| → 1/π points per unit area. Both give the same constant 2/π per unit depth and unit area, which becomes 4/A₊ after the
  normalization X_r = 2πr² n̄.

**6.2 Ranges.** The upper bound on P (G2) needs only λ → ∞; the lower bound on P needs only λ/r² → 0. At λ ≍ r² the construction still
gives order r⁴ (Proposition 4.2), but not the constant: the transition annulus is no longer thin. The regime t ≳ r³ is not claimed and
not treated.

**6.3 Rate function at fixed κ.** From §§3–4: J^*(κ) := limsup_r r^{−2}(−log P(n̄>κ)) ≤ 4κ/A₊ for all κ. Also J_*(κ) := liminf_r … ≥ θκ − C_θ
for every θ < 4/A₊ (Corollary 3.4(b); here T4 is used). Hence κ^{−1}J_*(κ) and κ^{−1}J^*(κ) both tend to 4/A₊ as κ → ∞; existence of
J(κ) at fixed κ is not claimed and not proved. For small κ, Tsirelson's moderate-deviation result (NOTE §3) suggests J(κ) ~ κ²/(2σ²‖Δh‖₂²),
consistent with both bounds of G1. The log(1/κ) loss in G1's lower bound is an artefact of the sparse-lattice argument (Proposition 3.5).

**6.4 Points an auditor should check (my own list of potential weak spots, all verified above).**
1. Uniformity of the Riesz bound over shifts x+Λ (Lemma 3.1(iii)). It holds by the diagonal unitary equivalence G^{(x)} = D_xG^{(0)}D_x*.
   For the Schur-test lattices it is immediate, since |G_{ab}| depends only on a−b.
2. Jensen over the cell (Lemma 3.2) needs Φ finite a.e.; this holds because the zero set is countable a.s.
3. (T2) is a lemma about pairs of jointly Gaussian variables. It applies to the non-stationary Gaussian analytic function F^{(s)} after
   normalizing by √v_s; no translation invariance is used for F^{(s)}.
4. The likelihood ratio (4.1) goes in the right direction: we need a lower bound for the density of the original law with respect to
   the rescaled law, and it is ≥ e^{−2s} per rescaled coefficient.
5. In (4.2) the annulus is handled crudely (Markov with |m_s| ≤ s). Its contribution is O(δ) relative to the main term, and δ → 0 is
   compatible with (4.3) exactly when s/N → 0, i.e. t/r³ → 0.

## 7. Numerical evidence (evidence only, not used in any proof)

Code: `code_blind/lattice_constants.py`, `code_blind/construction_check.py` (single-threaded; seconds).
* Schur-test thresholds: square lattice ε₁ = 1 at a² = 3.166287 (ε₁(3.17) = 0.997772, ε₁(3.16) = 1.003786); hexagonal lattice
  ε₁ = 1 at covolume 3.155337.
* Smallest eigenvalue of finite (2L+1)² sections of G for the square lattice aℤ², L = 3, 6, 10, 14:
  a² = 3.0: 3.1e-2, 3.5e-4, 5.7e-9, ≈0;  a² = 3.1: 6.7e-2, 1.1e-2, 6.5e-4, 8.2e-6;  a² = 3.2: 0.121, 0.0721, 0.0656, 0.0655;
  a² = 3.4: 0.264, 0.257, 0.257, 0.257. The eigenvalues stay bounded below exactly above covolume π, as (T4) predicts.
* (T2) Monte Carlo (2·10⁶ samples): |ρ| = 0.3, 0.6, 0.9 give 0.0234, 0.0990, 0.2739 against ¼Li₂(|ρ|²) = 0.0230, 0.0997, 0.2738.
* Construction, for h = (1−|w|²)³₊ (A₊ = 12, A₋ = 4), 40 samples each, grid quadrature. The sample mean of Y matches the
  predicted ∫ f m_s within sampling error:
  - unperturbed, r = 8: mean −6.5, sd 55.4 (predicted sd from σ: about 60);
  - r = 8, N = 7, s = 3: mean 440.7 vs predicted 430.6;
  - r = 10, N = 12, s = 3: mean 768.6 vs 778.8;
  - r = 10, N = 12, s = 6: mean 1179.3 vs 1180.1, sd 119.
  At such small N the ratio to the ideal gain πA₊sN is only about 0.4–0.55, because the disc is not small relative to the scale of Δh
  and the annulus is not thin. This is consistent with the asymptotic analysis, which needs ρ → 0 after r → ∞.
