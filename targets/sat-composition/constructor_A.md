STATUS (2026-12-08 03:20 UTC, constructor A, complete §0–§9 after self-check, which corrected Lemma 2.2's index argument and Remark 4.4
and added Remark 5.3 and Prop. 6.3′; AUDIT PENDING): claims a complete solution of N167.
For every holomorphic self-map φ of 𝔻 other than the identity, C_φ is strongly asymptotically Toeplitz on H² iff β < 1 a.e.
on E = {|φ| = 1}, where β is the angular derivative (unrestricted lim inf of the Julia quotient) (Theorem B). This follows from
an exact limit formula (Theorem A): lim_n ‖S^{*n}C_φS^n f‖² = ∫_{E∩{β>1}} |f∘φ|² dm for every non-rotation φ and every f ∈ H².
"[proved]" means a complete written proof here; hostile audit and blind reconstruction are pending (ROLES.md).

# sat-composition — Constructor A

Target: `NOTE.md` §2 (N167 = P044-Q2). Mechanism (A): split E by the sign of β − 1. On the open set {β > 1} the map φ/z is
a holomorphic self-map of a full box, so ψ^n g is the boundary value of a bounded analytic function in a region touching 𝕋
(it stays in H² asymptotically). On {β < 1} the map z/φ is a holomorphic self-map of a Privalov sawtooth region, so ψ^n is
the conjugate of such a boundary value (it leaves H² asymptotically). One Cauchy-theorem-plus-Carleson-embedding lemma
(Lemma 2.2) handles both. The critical set {β = 1} is null for non-rotations (WAT Lemma 2.2, verified in this repository).

## Summary

- **Theorem A [proved].** Let φ: 𝔻 → 𝔻 be holomorphic and not a rotation. For every g ∈ H²,
  ‖P_+(ψ^n g) − 1_{E∩O_>} ψ^n g‖_2 → 0, hence lim_n ‖P_+(ψ^n g)‖_2² = ∫_{E∩O_>} |g|² dm.
  With g = f∘φ: lim_n ‖S^{*n}C_φS^n f‖² = ∫_{E∩O_>} |f∘φ|² dm. The same holds for every g ∈ L²(𝕋) (Remark 5.3).
- **Theorem B [proved] (answer to N167).** For φ ≠ id the following are equivalent:
  - (a) C_φ is SAT;
  - (b) m(E ∩ {β ≥ 1}) = 0;
  - (c) at m-a.e. ζ ∈ E, φ has a finite angular derivative φ′(ζ) with |φ′(ζ)| < 1;
  - (d) at m-a.e. ζ ∈ E, lim_{r→1} φ′(rζ) exists and has modulus < 1.
  When they hold, the asymptotic symbol is 0. The identity is SAT with symbol 1. Rotations z ↦ ωz, ω ≠ 1, satisfy none of
  (a)–(d).
- **Corollaries [proved].**
  - 6.1: φ(0) = 0 recovers NS Props 3.1–3.2.
  - 6.2: a sharp form of NS Thm 3.4. If φ is continuous on 𝔻 ∪ V (V an open arc set), |φ| = 1 on V and |φ| < 1 a.e. off V,
    then C_φ is SAT iff |φ′| ≤ 1 on V.
  - 6.3: inner functions. lim ‖S^{*n}φ^n‖² = m{β > 1} ≥ arccos(|φ(0)|)/π. For an automorphism with φ(0) = a, the limit is
    exactly arccos(|a|)/π. This is a quantitative form of NS Thm 3.3. Prop. 6.3′ proves the bound on m{β > 1} directly,
    by the chain rule for the Julia quotient and Löwner's lemma.
  - 6.4: φ is not SAT if its angular derivative is infinite on a subset of E of positive measure.
  - 6.5: the explicit outer family φ_w = exp(−w(χ + iχ̃)), χ = cos²t on |t| < π/2. Here m(E) = 1/2, and C_{φ_w} is SAT iff
    w ≤ 2. Numerically sup_𝔻|φ_w′| > 1 for 1.42 < w ≤ 2, so NS Thm 3.4 as stated does not apply there [numerical].
- **Numerics (§7) [numerical].** For automorphisms, degree-2 Blaschke products and the family φ_w, the computed tails
  Σ_{k≥n}|\widehat{φ^n}(k)|² converge to the predicted m(E ∩ {β > 1}), to 4–5 digits.

---------------------------------------------------------------------------------------------------------------------------

## §0. Notation and cited facts

**Notation.**
- 𝔻 is the unit disc, 𝕋 = ∂𝔻, m is normalized arc length (dm = dt/2π for ζ = e^{it}).
- ⟨u, v⟩ = ∫ u v̄ dm. P_+: L²(𝕋) → H² is the orthogonal projection, P_− = I − P_+. 𝒫 is the set of polynomials and
  z𝒫 = {p ∈ 𝒫 : p(0) = 0}.
- φ: 𝔻 → 𝔻 is holomorphic, and φ(ζ) := lim_{r→1} φ(rζ) where this radial limit exists (m-a.e.). A *rotation* is z ↦ ωz
  with |ω| = 1; the identity counts as one.
- E := {ζ ∈ 𝕋 : φ(ζ) exists and |φ(ζ)| = 1}, a Borel set.
- ψ(z) := φ(z)/z on 𝔻∖{0} (holomorphic), with boundary function ψ(ζ) = ζ̄φ(ζ) a.e. on 𝕋. So |ψ| = 1 on E and |ψ| < 1
  a.e. on 𝕋∖E.
- J(z) := (1 − |φ(z)|)/(1 − |z|) on 𝔻; β(ζ) := liminf_{z→ζ, z∈𝔻} J(z) ∈ [0, ∞] (unrestricted lim inf).
- E_fin := {ζ : β(ζ) < ∞}, O_> := {ζ ∈ 𝕋 : β(ζ) > 1}, E_< := E ∩ {β < 1}, Z := E ∩ {β = 1}.
- Stolz angles Γ_M(ζ) := {z ∈ 𝔻 : |z − ζ| < M(1 − |z|)} (M > 1). "Nontangential limit" means a limit within every Γ_M(ζ).
- T_n := S^{*n}C_φS^n on H².
- For angles, |t − s| denotes the distance in ℝ/2πℤ (the representative of modulus ≤ π), and |e^{it} − e^{is}| ≤ |t − s|.

**β is lower semicontinuous [proved].** If β(ζ) > c, there is ρ > 0 with J > c on 𝔻 ∩ D(ζ, ρ). For |ζ′ − ζ| < ρ/2 we have
𝔻 ∩ D(ζ′, ρ/2) ⊂ 𝔻 ∩ D(ζ, ρ), so β(ζ′) ≥ c. Hence {β > c} is open for each c. In particular O_> is open and β is Borel.

**Cited facts.**
- **(F1) Fatou.** Every f ∈ H^∞ (indeed every f ∈ H²) has a nontangential limit at m-a.e. point of 𝕋; for f ∈ H² this is
  the boundary function in L².
- **(F2) Julia–Carathéodory** (Cowen–MacCluer, *Composition operators on spaces of analytic functions*, CRC 1995, Thm 2.44;
  stated there with the unrestricted lim inf). If β(ζ) < ∞, then φ has a nontangential limit φ(ζ) ∈ 𝕋 at ζ, and
  (φ(z) − φ(ζ))/(z − ζ) → φ′(ζ) := β(ζ)φ(ζ)ζ̄ and φ′(z) → φ′(ζ) as z → ζ nontangentially. In particular E_fin ⊂ E and
  |φ′(ζ)| = β(ζ). Julia's lemma also gives β ≥ (1 − |φ(0)|)/(1 + |φ(0)|) > 0.
- **(F3) The critical set is null** (`targets/wat-conjecture/constructor_A.md` Lemma 2.2; VALID in `AUDIT.md`, by
  hostile audit and blind reconstruction). If φ is not a rotation, then m(Z) = 0. There Z is defined as
  {ζ ∈ E_fin : β(ζ) = 1}, which is our Z because β = 1 < ∞ forces ζ ∈ E_fin ⊂ E. (Proof there: at every ζ ∈ Z, zφ′ − φ has
  nontangential limit 0 by (F2), and the Lusin–Privalov uniqueness theorem gives φ = cz with |c| = 1.)
- **(F4) Lusin, Egorov, inner regularity** of m on Borel subsets of 𝕋.
- **(F5) Carleson's embedding theorem** (P. L. Duren, *Theory of H^p spaces*, 1970, Thm 9.3; J. B. Garnett, *Bounded
  analytic functions*, Ch. I, Thm 5.6). Let σ be a finite positive Borel measure on 𝔻 with σ(S(I)) ≤ N|I| for every arc
  I ⊂ 𝕋. Here |I| is the angular length and S(I) := {re^{it} : e^{it} ∈ I, 1 − |I| ≤ r < 1}. Then there is
  C_σ = C(N) < ∞ with ∫_𝔻 |p|² dσ ≤ C_σ ‖p‖²_{H²} for all p ∈ H².
- **(F6) Cauchy's theorem for rectifiable cycles.** Let U be open, F holomorphic on U, and Γ a cycle made of closed
  rectifiable (here Lipschitz) curves in U with Ind_Γ(a) = 0 for every a ∉ U. Then ∫_Γ F dz = 0.
  - Rudin, *Real and complex analysis*, 3rd ed., Thm 10.35, proves this for piecewise C¹ paths.
  - Rectifiable curves reduce to that case through inscribed polygons. These converge uniformly and the integrals of F along
    them converge. The indices at points of ℂ∖U are unchanged once the approximation is closer than dist(Γ, ℂ∖U) > 0.
- **(F7) NS Theorem 2.2** (preprint p. 8). Every C_φ is MWAT; except for the identity, the asymptotic symbol is ≡ 0. That
  is, (N+1)^{−1}Σ_{n≤N} T_n → 0 in the weak operator topology when φ ≠ id.
- **(F8) Littlewood subordination.** C_φ is bounded on H². NS (17), p. 13, uses Littlewood, *Lectures on the theory of
  functions* (1944), Thm 215, p. 168: if ω: 𝔻 → 𝔻 is holomorphic with ω(0) = 0 and F ∈ H², then
  Σ_{k=0}^{N} |\widehat{F∘ω}(k)|² ≤ Σ_{k=0}^{N} |\hat F(k)|² for every N ≥ 0.

---------------------------------------------------------------------------------------------------------------------------

## §1. Reductions

**Lemma 1.1 (the formula) [proved].** For f ∈ H², put g := C_φ f ∈ H². Then T_n f = P_+(ψ^n g) and

  ‖T_n f‖² = Σ_{k≥n} |\widehat{φ^n g}(k)|² = ‖P_+(1_E ψ^n g)‖² + o(1)   (n → ∞).

*Proof.*
- S^n f = z^n f, so C_φ S^n f = φ^n·(f∘φ) = φ^n g. For u ∈ H², S^{*n}u = P_+(ζ̄^n u), since S^* is the Toeplitz operator
  with symbol ζ̄.
- On 𝕋, ζ̄^nφ^n = ψ^n a.e. Hence T_n f = P_+(ψ^n g), whose Fourier coefficients are \widehat{φ^n g}(k + n), k ≥ 0.
- ψ^n g = 1_Eψ^n g + 1_{𝕋∖E}ψ^n g. The second term has modulus ≤ |g| ∈ L² and tends to 0 a.e., so it tends to 0 in L² by
  dominated convergence. Finally ‖P_+‖ ≤ 1. ∎

**Lemma 1.2 (the meaning of SAT) [proved].** Let φ ≠ id. Then C_φ is SAT iff T_n f → 0 for every f ∈ H². In that case
the limit operator (asymptotic symbol) is 0.

*Proof.*
- If T_n f → 0 for all f, then T_n → 0 strongly.
- Conversely, suppose T_n → A strongly. Then the Cesàro means (N+1)^{−1}Σ_{n≤N}T_n → A strongly, hence weakly.
- By (F7) they converge weakly to 0, so A = 0. ∎

**Lemma 1.3 (dual norms) [proved].** For u ∈ L²(𝕋):
- ‖P_+u‖_2 = sup{|⟨u, p⟩| : p ∈ 𝒫, ‖p‖_2 ≤ 1};
- ‖P_−u‖_2 = sup{|∫ u p dm| : p ∈ z𝒫, ‖p‖_2 ≤ 1}.

*Proof.*
- ⟨u, p⟩ = ⟨P_+u, p⟩ for p ∈ H², and 𝒫 is dense in H².
- ∫ u p dm = ⟨u, p̄⟩ = ⟨P_−u, p̄⟩ for p ∈ z𝒫, since p̄ lies in the range of P_−. The set {p̄ : p ∈ z𝒫} is dense in
  P_−L² = closed span of {ζ^k : k < 0}. ∎

---------------------------------------------------------------------------------------------------------------------------

## §2. Sawtooth regions and the Cauchy–Carleson lemma

**Definition.**
- Let K ⊂ 𝕋 be compact and nonempty, viewed also as a closed subset of ℝ/2πℤ. Put d_K(t) := min_{s∈K} |t − s|, which is
  1-Lipschitz.
- For 0 < h ≤ 1/2 define the sawtooth region

  Ω = Ω(K, h) := {re^{it} : d_K(t) < 1 − r < h}.

- Put V := {t : d_K(t) < h} (open), and γ(t) := (1 − d_K(t))e^{it}.
- Let σ = σ(K, h) be the finite measure on 𝔻 given by

  σ(B) := ∫_{\{0<d_K<h\}} 1_B(γ(t)) |γ′(t)| dt + ∫_V 1_B((1−h)e^{it}) (1−h) dt,

  i.e. arc length on Γ := ∂Ω ∩ 𝔻 (the graph part plus the bottom arcs). Here |γ′(t)|² = d_K′(t)² + (1 − d_K(t))² ≤ 2 a.e.

**Lemma 2.1 (geometry) [proved].**
- (a) Ω̄ ∩ 𝔻 ⊂ {re^{it} : d_K(t) ≤ 1 − r ≤ h, r < 1} ⊂ {1 − h ≤ |z| < 1}, and Ω̄ ∩ 𝕋 = K.
- (b) For every z ∈ Ω̄ ∩ 𝔻 there is ζ_0 ∈ K with |z − ζ_0| ≤ 2(1 − |z|) and |z − ζ_0| ≤ 2h. In particular z ∈ Γ_3(ζ_0).
- (c) Each component of V has length ≥ 2h, so V has at most π/h components. σ(𝔻) ≤ 2π(1 + √2), and
  σ(S(I)) ≤ (1 + √2)|I| for every arc I. So σ is a Carleson measure (F5).

*Proof.*
- (a) If re^{it} ∈ Ω̄ ∩ 𝔻, pass to the limit in d_K(t_k) < 1 − r_k < h, using continuity of d_K. A point e^{it} ∈ Ω̄ has
  d_K(t) ≤ 0, so t ∈ K. Conversely, for t_0 ∈ K the points (1 − s)e^{it_0}, 0 < s < h, lie in Ω and tend to e^{it_0}.
- (b) Let z = re^{it} and pick t_0 ∈ K with |t − t_0| = d_K(t) ≤ 1 − r. Then
  |z − e^{it_0}| ≤ |re^{it} − e^{it}| + |e^{it} − e^{it_0}| ≤ (1 − r) + d_K(t) ≤ 2(1 − r) ≤ 2h.
  Since 1 − r > 0, also |z − e^{it_0}| < 3(1 − |z|).
- (c) Components and total mass.
  - If t_0 ∈ K, then (t_0 − h, t_0 + h) ⊂ V. Every component of V contains a point of K, since d_K attains values < h only
    within distance h of K. So each component has length ≥ 2h.
  - σ(𝔻) ≤ √2·2π + 2π.
- (c) Carleson bound.
  - If γ(t) ∈ S(I) then e^{it} ∈ I, so the graph part contributes ≤ √2|I|.
  - A bottom point (1−h)e^{it} lies in S(I) only if |I| ≥ h, and then contributes ≤ (1−h)|I| ≤ |I|. ∎

**Lemma 2.2 (Cauchy–Carleson) [proved].** Let K, h, Ω, σ be as above.
Let F be holomorphic on an open set U ⊃ Ω̄ ∩ 𝔻 with sup_{Ω̄∩𝔻} |F| =: M_F < ∞, and suppose that the radial limit
F(ζ) = lim_{r→1}F(rζ) exists for m-a.e. ζ ∈ K. Then for every p ∈ 𝒫:

  |∫_K F(ζ) p(ζ) ζ dm(ζ)| ≤ (1/2π) ∫ |F||p| dσ ≤ C_1 (∫ |F|² dσ)^{1/2} ‖p‖_2,   C_1 := C_σ^{1/2}/(2π),

where C_σ is the Carleson constant of σ from (F5). C_σ depends only on the bound 1 + √2 in Lemma 2.1(c).

*Proof.*
- **Truncated regions.**
  - Fix s ∈ (1 − h, 1) and put Ω_s := Ω ∩ {|z| < s} and u_s(t) := min(s, 1 − d_K(t)) for t ∈ V. Then
    Ω_s = {re^{it} : t ∈ V, 1 − h < r < u_s(t)}, and Ω̄_s ⊂ Ω̄ ∩ {|z| ≤ s} ⊂ U.
  - Let K_s := {t : d_K(t) ≤ 1 − s}. On K_s we have u_s = s; on V∖K_s we have u_s(t)e^{it} = γ(t).
  - u_s is Lipschitz, so u_s′ = 0 a.e. on the level set K_s.
- **Case V ≠ ℝ/2πℤ.**
  - V is a union of finitely many disjoint open arcs (a, b) (Lemma 2.1(c)), with d_K(a) = d_K(b) = h, so u_s(a) = u_s(b) = 1 − h.
    Possibly b − a = 2π.
  - For each such arc, let γ_{a,b} be the closed Lipschitz curve that runs along t ↦ u_s(t)e^{it}, t ∈ [a, b], and then back
    along (1 − h)e^{it} from t = b to t = a.
  - D̄_{a,b} := {re^{it} : a ≤ t ≤ b, 1 − h ≤ r ≤ u_s(t)} is the closure of the part of Ω_s over (a, b), so D̄_{a,b} ⊂ Ω̄_s ⊂ U.
  - **Index.** For λ ∈ [0, 1] let γ^λ run along t ↦ ((1 − h) + λ(u_s(t) − (1 − h)))e^{it}, t ∈ [a, b], and then back along
    the same inner arc.
    - Every γ^λ lies in D̄_{a,b}, and γ^1 = γ_{a,b}.
    - γ^0 traverses the inner arc forward and then backward, so ∫_{γ^0} dz/(z − a′) = 0.
    - Hence, by homotopy invariance of the index in ℂ∖{a′}, Ind_{γ_{a,b}}(a′) = 0 for every a′ ∉ D̄_{a,b}, in particular for
      every a′ ∉ U.
  - By (F6), ∫_{γ_{a,b}} F p dz = 0.
- **Case V = ℝ/2πℤ.**
  - The cycle is the closed curve t ↦ u_s(t)e^{it}, t ∈ [0, 2π], minus the circle |z| = 1 − h.
  - The same radial homotopy deforms the outer curve to that circle inside the closed region
    {1 − h ≤ r ≤ u_s(t)} = Ω̄_s ⊂ U. So the two indices agree at every a′ ∉ U, the cycle has index 0 there, and (F6) gives
    ∫ F p dz = 0 over the cycle.
- **Splitting the identity.** Summing over components and splitting the outer curves into the parts over K_s and over
  V∖K_s:

    0 = ∫_{K_s} F(se^{it}) p(se^{it}) i s e^{it} dt + ∫_{V∖K_s} F(γ(t)) p(γ(t)) γ′(t) dt
        − ∫_V F((1−h)e^{it}) p((1−h)e^{it}) i(1−h) e^{it} dt.                                                  (2.1)

- **Letting s ↑ 1.**
  - K_s decreases to {d_K = 0} = K.
  - The first integrand converges for a.e. t to 1_K(t)F(e^{it})p(e^{it})ie^{it}. On K this uses the radial limits; off K,
    t ∉ K_s for s close to 1. The integrand is bounded by M_F‖p‖_{L^∞(𝔻̄)}.
  - The second integrand converges to 1_{V∖K}(t)F(γ(t))p(γ(t))γ′(t). It is bounded by √2 M_F‖p‖_∞.
  - Dominated convergence in (2.1) gives

    2πi ∫_K F(ζ)p(ζ) ζ dm(ζ) = ∫_K F(e^{it})p(e^{it}) i e^{it} dt
        = −∫_{V∖K} F(γ)p(γ)γ′ dt + ∫_V F((1−h)e^{it}) p((1−h)e^{it}) i(1−h)e^{it} dt.

- **Bounds.**
  - V∖K = {0 < d_K < h}, so the modulus of the right side is ≤ ∫|F||p| dσ.
  - Cauchy–Schwarz and (F5) (via Lemma 2.1(c)) give ∫|F||p| dσ ≤ (∫|F|²dσ)^{1/2} C_σ^{1/2}‖p‖_2. ∎

*Remark 2.3.* Only the identity at s ↑ 1 needs radial limits on K. No continuity of F up to K is needed, and K may be
nowhere dense (a fat Cantor set). Lemma 2.2 is Privalov's sawtooth device, made quantitative by Carleson's theorem.

---------------------------------------------------------------------------------------------------------------------------

## §3. The forward part: β > 1

**Lemma 3.1 (forward boxes) [proved].** Let ζ_1 = e^{it_1} ∈ O_>. There is ρ ∈ (0, 1] with J(z) > 1 on 𝔻 ∩ D(ζ_1, ρ).
Put I_1 := {e^{it} : |t − t_1| ≤ ρ/4} and h_1 := ρ/4. Then for every compact K ⊂ I_1,

  |φ(z)| < |z|   for all z ∈ Ω̄(K, h_1) ∩ 𝔻.

*Proof.*
- β(ζ_1) > 1 means sup_ρ inf{J(z) : z ∈ 𝔻 ∩ D(ζ_1, ρ)} > 1. So some ρ, which we may take ≤ 1, has J > 1 on 𝔻 ∩ D(ζ_1, ρ).
- For z ∈ Ω̄(K, h_1) ∩ 𝔻, Lemma 2.1(b) gives ζ_0 ∈ K with |z − ζ_0| ≤ 2h_1. Hence
  |z − ζ_1| ≤ 2h_1 + |ζ_0 − ζ_1| ≤ ρ/2 + ρ/4 < ρ.
- So J(z) > 1, i.e. 1 − |φ(z)| > 1 − |z|. ∎

**Proposition 3.2 (the forward part stays in H²) [proved].** Let K ⊂ 𝕋 be compact and h ∈ (0, 1/2] with |φ(z)| < |z|
for all z ∈ Ω̄(K, h) ∩ 𝔻. Then:
- for g ∈ H^∞: ‖P_−(1_Kψ^n g)‖_2 ≤ 2C_1‖g‖_∞ (∫ |ψ|^{2n} dσ)^{1/2} → 0, with σ = σ(K, h);
- for every g ∈ H²: ‖P_−(1_Kψ^n g)‖_2 → 0.

*Proof.*
- **Bounded g.** Let g ∈ H^∞ and p ∈ z𝒫. Put F(z) := ψ(z)^n g(z)/z = φ(z)^n g(z) z^{−n−1}.
  - F is holomorphic on U := {1/4 < |z| < 1} ⊃ Ω̄ ∩ 𝔻 (Lemma 2.1(a)).
  - |F| ≤ 2‖g‖_∞ on Ω̄ ∩ 𝔻, since |ψ| < 1 there and |z| ≥ 1/2.
  - F has radial limits ψ(ζ)^n g(ζ) ζ̄ a.e. on 𝕋 (F1).
  - On 𝕋, ψ^n g p = F p ζ. Lemma 2.2 gives |∫_K ψ^n g p dm| ≤ 2C_1‖g‖_∞ (∫|ψ|^{2n}dσ)^{1/2}‖p‖_2.
  - Take the sup over p (Lemma 1.3).
  - Since σ is supported in Ω̄ ∩ 𝔻, where |ψ| < 1 pointwise, and σ is finite, ∫|ψ|^{2n}dσ → 0 by dominated convergence.
- **General g ∈ H².** Choose g_j ∈ 𝒫 with g_j → g in H². Then ‖P_−(1_Kψ^n(g − g_j))‖ ≤ ‖g − g_j‖_2 for all n, since
  |ψ| ≤ 1 a.e. ∎

---------------------------------------------------------------------------------------------------------------------------

## §4. The backward part: β < 1

**Lemma 4.1 (nontangential Julia quotient) [proved].** If ζ ∈ E_fin, then J(z) → β(ζ) as z → ζ within Γ_M(ζ), for every
M > 1.

*Proof.*
- **Setup.** Let β := β(ζ) < ∞ and λ := φ(ζ) ∈ 𝕋 (F2). Write z = ζ(1 − w), so ζ̄(z − ζ) = −w and |z − ζ| = |w|.
- **Expansion of φ.** By (F2), φ(z) = λ + λβζ̄(z − ζ) + ε(z)|w| = λ(1 − βw + ε′(z)|w|), with |ε′(z)| = |ε(z)| → 0 as z → ζ
  in Γ_M(ζ).
- **An elementary bound.** For |x| ≤ 1/2,

    0 ≤ |1 − x| − (1 − Re x) = (Im x)²/(|1 − x| + 1 − Re x) ≤ 2|x|².

- **The two moduli.** With x = βw − ε′|w| and x = w respectively, as w → 0,
  - 1 − |φ(z)| = βRe w + o(|w|);
  - 1 − |z| = Re w + O(|w|²).
- **The quotient.** In Γ_M(ζ), |w| < M(1 − |z|), so o(|w|)/(1 − |z|) → 0 and Re w = (1 − |z|)(1 + O(M|w|)). Hence
  J(z) = (βRe w + o(|w|))/(1 − |z|) = β(1 + O(M|w|)) + o(1) → β. ∎

**Lemma 4.2 (good backward compacta) [proved].** Let η ∈ (0, 1/2) and E_η := {ζ ∈ E : β(ζ) ≤ 1 − 2η} (Borel, ⊂ E_fin).
For every ε > 0 there are:
- a compact K ⊂ E_η with m(E_η ∖ K) < ε, and
- h ∈ (0, 1/4] such that J(z) < 1 − η for every z ∈ Ω̄(K, h) ∩ 𝔻.

*Proof.*
- **The moduli of convergence.** For ζ ∈ E_fin and j ≥ 1 let
  ω_j(ζ) := sup{|J(z) − β(ζ)| : z ∈ 𝔻, |z − ζ| < 3(1 − |z|), |z − ζ| < 1/j}.
  - The admissible set of z is open and nonempty, and J is continuous. So the sup may be taken over z in a fixed countable
    dense set Q ⊂ 𝔻.
  - For fixed z the set {ζ : |z − ζ| < 3(1 − |z|), |z − ζ| < 1/j} is open. So ω_j is a countable supremum of Borel
    functions, hence Borel.
  - ω_j decreases in j, and ω_j(ζ) → 0 for each ζ ∈ E_fin by Lemma 4.1 with M = 3.
- **Choice of K.** By Egorov and inner regularity (F4) there is a compact K ⊂ E_η with m(E_η∖K) < ε on which ω_j → 0
  uniformly. (If m(E_η) = 0, take K = ∅ and there is nothing to prove.) Choose j with sup_K ω_j < η, and put h := 1/(4j).
- **The bound on J.** For z ∈ Ω̄(K, h) ∩ 𝔻, Lemma 2.1(b) gives ζ_0 ∈ K with |z − ζ_0| < 3(1 − |z|) and
  |z − ζ_0| ≤ 2h < 1/j. Hence J(z) ≤ β(ζ_0) + ω_j(ζ_0) < 1 − 2η + η. ∎

**Proposition 4.3 (the backward part leaves H²) [proved].** Let K ⊂ E be compact and h ∈ (0, 1/2], η ∈ (0, 1) with
J(z) ≤ 1 − η for every z ∈ Ω̄(K, h) ∩ 𝔻. Then:
- for j ≥ 0: ‖P_+(1_Kψ^nζ^j)‖_2 ≤ 2^{j+1}C_1 (∫ |z/φ|^{2n} dσ)^{1/2} → 0, with σ = σ(K, h);
- for every g ∈ H²: ‖P_+(1_Kψ^n g)‖_2 → 0.

*Proof.*
- **The map z/φ.** On Ω̄ ∩ 𝔻 we have 1 − |φ(z)| ≤ (1 − η)(1 − |z|) < 1 − |z|, so |φ(z)| > |z| ≥ 1/2.
  - By continuity there is an open U ⊃ Ω̄ ∩ 𝔻 with U ⊂ {1/4 < |z| < 1} on which φ ≠ 0.
  - G := z/φ is holomorphic on U, and |G(z)| = |z|/|φ(z)| < 1 on Ω̄ ∩ 𝔻.
  - At every ζ ∈ K ⊂ E the radial limit is G(ζ) = ζ/φ(ζ) = 1/ψ(ζ), and 1/ψ(ζ) = \overline{ψ(ζ)} because |ψ(ζ)| = 1.
- **Monomials.** Fix j ≥ 0 and p ∈ 𝒫. Then

    \overline{⟨1_Kψ^nζ^j, p⟩} = ∫_K \overline{ψ}^n ζ^{−j} p dm = ∫_K G^n ζ^{−j−1} p ζ dm.

  - Apply Lemma 2.2 to F := G^n z^{−j−1}. It is holomorphic on U, and |F| ≤ 2^{j+1} on Ω̄ ∩ 𝔻.
  - This gives |⟨1_Kψ^nζ^j, p⟩| ≤ 2^{j+1}C_1(∫|G|^{2n}dσ)^{1/2}‖p‖_2. Take the sup over p (Lemma 1.3).
  - |G| < 1 pointwise on the support of σ and σ is finite, so the bound tends to 0.
- **General g.** For g ∈ 𝒫 use linearity. For g ∈ H², approximate by polynomials as in Prop. 3.2, using
  ‖P_+(1_Kψ^n(g − g_j))‖ ≤ ‖g − g_j‖_2. ∎

*Remark 4.4 (g need not be analytic) [proved].* Props 3.2 and 4.3 hold for every g ∈ L²(𝕋).
- The proofs work verbatim for every Laurent monomial g = ζ^j, j ∈ ℤ, because z^j is holomorphic on U ⊂ {1/4 < |z| < 1}:
  - in Prop 3.2 take F := φ^n z^{j−n−1}, so |F| = |ψ|^n|z|^{j−1} ≤ 2^{max(1−j, 0)} on Ω̄ ∩ 𝔻;
  - in Prop 4.3 take F := G^n z^{−j−1}, so |F| ≤ 2^{max(j+1, 0)} on Ω̄ ∩ 𝔻.
- Linearity gives trigonometric polynomials. Density in L²(𝕋), with the n-uniform bound ‖P_∓(1_Kψ^n u)‖_2 ≤ ‖u‖_2,
  gives all g ∈ L²(𝕋).
- So analyticity of g plays no role in either part. Only the choice g = f∘φ in (★) uses that g ∈ H².

---------------------------------------------------------------------------------------------------------------------------

## §5. Main theorems

**Theorem A [proved].** Let φ: 𝔻 → 𝔻 be holomorphic and not a rotation. For every g ∈ H²:
- (i) ‖P_−(1_{E∩O_>}ψ^n g)‖_2 → 0;
- (ii) ‖P_+(1_{E∖O_>}ψ^n g)‖_2 → 0;
- (iii) ‖P_+(ψ^n g) − 1_{E∩O_>}ψ^n g‖_2 → 0, and therefore lim_n ‖P_+(ψ^n g)‖_2² = ∫_{E∩O_>} |g|² dm.

In particular, for every f ∈ H², with f∘φ the boundary function of C_φf:

  S^{*n}C_φS^n f − 1_{E∩O_>}ψ^n·(f∘φ) → 0 in L²,   lim_{n→∞} ‖S^{*n}C_φS^n f‖² = ∫_{E∩O_>} |f∘φ|² dm.        (★)

*Proof.* Fix g ∈ H² and ε > 0. Since |g|² ∈ L¹, there is δ > 0 with ∫_B |g|² dm < ε² whenever m(B) < δ.

- **Forward approximation.**
  - O_> is open (§0). So there is a compact A_0 ⊂ O_>, a finite union of closed arcs, with m(O_>∖A_0) < δ.
  - For each ζ_1 ∈ A_0, Lemma 3.1 gives I_1(ζ_1) and h_1(ζ_1). Finitely many interiors int I_1(ζ^{(i)}) cover A_0.
  - With a Lebesgue number of this cover, cut A_0 into finitely many closed arcs A^{(1)}, …, A^{(q)} with pairwise
    disjoint interiors, each inside some I_1(ζ^{(i_l)}).
  - By Lemma 3.1, Proposition 3.2 applies to K = A^{(l)}, h = h_1(ζ^{(i_l)}).
  - Hence ‖P_−(1_{A_0}ψ^n g)‖ ≤ Σ_l ‖P_−(1_{A^{(l)}}ψ^n g)‖ → 0. The arcs overlap only in finitely many points.
- **Backward approximation.**
  - E_< = ∪_{η>0} E_η is an increasing union. Choose η with m(E_< ∖ E_η) < δ/2.
  - Then Lemma 4.2 (with δ/2) gives K ⊂ E_η and h. Thus m(E_<∖K) < δ, and Proposition 4.3 gives ‖P_+(1_Kψ^n g)‖ → 0.
- **(i).**
  - 1_{E∩O_>} = 1_{A_0} − 1_{A_0∖E} + 1_{(E∩O_>)∖A_0}, so

    ‖P_−(1_{E∩O_>}ψ^n g)‖ ≤ ‖P_−(1_{A_0}ψ^n g)‖ + ‖1_{A_0∖E}ψ^n g‖ + ‖1_{(E∩O_>)∖A_0} g‖.

  - The first term tends to 0. The second tends to 0 by dominated convergence (|ψ| < 1 a.e. off E). The third is < ε.
- **(ii).**
  - E∖O_> = E_< ∪ Z, with m(Z) = 0 by (F3). This is the only place where "not a rotation" is used.
  - So ‖P_+(1_{E∖O_>}ψ^n g)‖ ≤ ‖P_+(1_Kψ^n g)‖ + ‖1_{E_<∖K} g‖. The first term tends to 0 and the second is < ε.
- **(iii).**
  - P_+(ψ^n g) = 1_{E∩O_>}ψ^n g − P_−(1_{E∩O_>}ψ^n g) + P_+(1_{E∖O_>}ψ^n g) + P_+(1_{𝕋∖E}ψ^n g).
  - The last term is bounded by ‖1_{𝕋∖E}ψ^n g‖ → 0 (dominated convergence).
  - Since ε was arbitrary, (i) and (ii) give the first claim of (iii). Also ‖1_{E∩O_>}ψ^n g‖² = ∫_{E∩O_>}|g|² for every n,
    because |ψ| = 1 on E.
- **(★).** Apply (iii) with g = C_φ f and use Lemma 1.1. ∎

**Theorem B (characterization; answer to N167) [proved].** Let φ: 𝔻 → 𝔻 be holomorphic, φ ≠ id. The following are
equivalent:
- (a) C_φ is strongly asymptotically Toeplitz on H²;
- (b) m(E ∩ {β ≥ 1}) = 0, i.e. β < 1 a.e. on E;
- (b′) φ is not a rotation and m(E ∩ O_>) = 0;
- (c) for m-a.e. ζ ∈ E, φ has a finite angular derivative φ′(ζ) (in the sense of (F2)) with |φ′(ζ)| < 1;
- (d) for m-a.e. ζ ∈ E, the radial limit lim_{r→1}φ′(rζ) exists and has modulus < 1.

When these hold, the asymptotic symbol is 0. Moreover, for a non-rotation φ that is not SAT, lim_n‖S^{*n}C_φS^n1‖² =
m(E ∩ O_>) > 0.

*Proof.*
- **Rotations.** For φ = ωz with ω ≠ 1: T_n = ω^n C_φ does not converge strongly, so (a) fails. Also E = 𝕋 and J ≡ 1, so
  β ≡ 1 and |φ′| ≡ 1. Hence (b), (b′), (c), (d) all fail. From now on φ is not a rotation.
- **(a) ⟺ (b′).** Use Lemma 1.2.
  - If (b′) holds, (★) gives T_n f → 0 for every f.
  - If (b′) fails, (★) with f = 1 gives ‖T_n1‖² → m(E ∩ O_>) > 0.
- **(b) ⟺ (b′).** E ∩ {β ≥ 1} = (E ∩ O_>) ∪ Z, and m(Z) = 0 (F3).
- **(b) ⟺ (c).**
  - If β(ζ) < 1, then β(ζ) < ∞, and (F2) gives the angular derivative with |φ′(ζ)| = β(ζ) < 1.
  - Conversely, a finite angular derivative at ζ (nontangential limit φ(ζ) ∈ 𝕋 and finite nontangential limit of
    (φ(z) − φ(ζ))/(z − ζ)) gives liminf_{r→1}J(rζ) ≤ |φ′(ζ)| < ∞.
    - This is because 1 − |φ(rζ)| ≤ |φ(ζ) − φ(rζ)|.
    - So β(ζ) < ∞, and by (F2) β(ζ) = |φ′(ζ)|.
- **(b) ⟺ (d).**
  - If β(ζ) < 1, (F2) gives φ′(rζ) → φ′(ζ) with |φ′(ζ)| = β(ζ).
  - Conversely, let ζ ∈ E and φ′(rζ) → L with |L| < 1. Then φ′ is bounded on [r_0, 1)ζ, so φ(ζ) − φ(rζ) = ∫_r^1 φ′(sζ)ζ ds.
  - Hence 1 − |φ(rζ)| ≤ |φ(ζ) − φ(rζ)| ≤ (1 − r) sup_{[r,1)}|φ′(·ζ)|. So β(ζ) ≤ liminf_{r→1} J(rζ) ≤ |L| < 1. ∎

*Remark 5.1 (reading of the answer).*
- SAT depends only on the set E and on β|_E. The open set O_> = {β > 1} is where C_φ "keeps" mass. SAT means |φ| < 1 a.e.
  on O_>.
- On the closed set {β ≤ 1}, every point is a Julia–Carathéodory point with |φ′| = β ≤ 1.
- By Julia's lemma, β ≥ (1 − |φ(0)|)/(1 + |φ(0)|). So when m(E) > 0, condition (b) can only hold if φ(0) ≠ 0. This
  matches NS Remark (a), p. 15.
- The heuristic "local frequency n(β − 1)" is thus correct without any smoothness of φ.

*Remark 5.2 (operator form) [proved].* Let T_u be the Toeplitz operator with symbol u ∈ L^∞. For a non-rotation φ,
S^{*n}T_{φ^n} = T_{ψ^n}, and Theorem A(iii) with polarization says T_{ψ^n}^*T_{ψ^n} → T_{1_{E∩O_>}} in the weak operator
topology.
- Indeed ⟨T_{ψ^n}^*T_{ψ^n}g, g⟩ = ‖P_+(ψ^ng)‖² → ∫_{E∩O_>}|g|² = ⟨T_{1_{E∩O_>}}g, g⟩.
- Since T_{|ψ|^{2n}} → T_{1_E} strongly, the Hankel part H_{ψ^n}^*H_{ψ^n} = T_{|ψ|^{2n}} − T_{ψ^n}^*T_{ψ^n} tends weakly to
  T_{1_{E∖O_>}}.

*Remark 5.3 (L² form) [proved].* Theorem A(i)–(iii) hold for every g ∈ L²(𝕋), not only for g ∈ H².
- Run the proof of Theorem A with Props 3.2 and 4.3 in the L² form of Remark 4.4. The remaining steps use only
  |g|² ∈ L¹ and dominated convergence.
- Equivalently, with M_u the multiplication operator on L²(𝕋), P_+M_{ψ^n} − M_{1_{E∩O_>}ψ^n} → 0 strongly on L²(𝕋).

---------------------------------------------------------------------------------------------------------------------------

## §6. Corollaries and examples

**Corollary 6.1 (φ(0) = 0; NS Props 3.1–3.2) [proved].** If φ(0) = 0 and φ is not a rotation, then by Schwarz |φ(z)| ≤ |z|,
so J ≥ 1 and β ≥ 1 on 𝕋. Since m(Z) = 0, E ∩ O_> = E a.e., and (★) reads lim‖T_nf‖² = ∫_E |f∘φ|² dm. So C_φ is SAT iff
m(E) = 0.
- This can be checked directly: T_nf = (φ/z)^n(f∘φ), since φ/z ∈ H^∞.
- Prop 3.1 (m(E) = 0 ⇒ SAT) is the case E ∩ O_> = ∅ a.e. of Theorem B, for any φ.

**Corollary 6.2 (sharp form of NS Theorem 3.4) [proved].** Let V ⊂ 𝕋 be open. Suppose φ extends continuously to 𝔻 ∪ V,
|φ| = 1 on V, |φ| < 1 a.e. on 𝕋∖V, and φ is not a rotation. Then:
- φ extends analytically across V;
- lim‖S^{*n}C_φS^nf‖² = ∫_{V∩{|φ′|>1}} |f∘φ|² dm;
- C_φ is SAT iff |φ′| ≤ 1 everywhere on V.

*Proof.*
- **Reflection.** φ(z) := 1/\overline{φ(1/z̄)} for |z| > 1 near V gives a continuous extension across V, holomorphic off V.
  By Morera it is holomorphic across V.
- **β on V.** At ζ ∈ V, φ is holomorphic with |φ(ζ)| = 1. So 1 − |φ(rζ)| ≤ |φ(ζ) − φ(rζ)| = O(1 − r), hence β(ζ) < ∞,
  and (F2) gives β(ζ) = |φ′(ζ)|.
- **The formula.** E = V up to a null set. Since V ∩ O_> = V ∩ {|φ′| > 1}, (★) gives the limit formula.
- **SAT.** The set V ∩ {|φ′| > 1} is open, so it is null iff it is empty. Theorem B(b′) gives the criterion. ∎

NS Thm 3.4 assumes sup_𝔻|φ′| < 1; Corollary 6.2 needs |φ′| ≤ 1 only on the arc, and shows this is also necessary. Thus, in
the arc setting, "|φ′| > 1 somewhere on J" disqualifies SAT.

**Corollary 6.3 (inner functions; quantitative NS Theorem 3.3) [proved].** Let φ be inner and not a rotation, with
a := φ(0).
- (i) lim_n Σ_{k≥n}|\widehat{φ^n}(k)|² = lim_n ‖S^{*n}C_φS^n1‖² = m(O_>).
- (ii) If φ = τ is an automorphism, then O_> = {|τ′| > 1}, and m(O_>) = arccos(|a|)/π.
- (iii) In general m(O_>) ≥ arccos(|a|)/π > 0. In particular C_φ is not SAT (NS Thm 3.3), with the explicit lower bound
  liminf_n ‖S^{*n}C_φS^n1‖² ≥ arccos(|φ(0)|)/π.

*Proof.*
- **(i)** E = 𝕋 a.e.; apply (★) with f = 1.
- **(ii)** τ is analytic across 𝕋 with |τ| = 1 there. As in Cor. 6.2, β = |τ′| on 𝕋.
  - Every automorphism has the form τ(z) = λ(z − b)/(1 − b̄z) with |λ| = 1 and b ∈ 𝔻. Here τ(0) = −λb = a, so |b| = |a|,
    and a ≠ 0 since τ is not a rotation.
  - |τ′(ζ)| = (1 − |b|²)/|1 − b̄ζ|² on 𝕋. With ζ = e^{i(t + arg b)} we get |1 − b̄ζ|² = 1 − 2|a|cos t + |a|². So
    |τ′(ζ)| > 1 ⟺ 2|a|cos t > 2|a|² ⟺ cos t > |a|.
  - The measure of this set is 2arccos(|a|)/(2π).
- **(iii)** Let τ be the automorphism τ(z) = (a − z)/(1 − āz), so τ(0) = a, and put ω := τ^{−1}∘φ = τ∘φ. Then ω is inner
  with ω(0) = 0, and φ = τ∘ω.
  - (F8) with F = τ^n, N = n − 1: Σ_{k<n}|\widehat{φ^n}(k)|² ≤ Σ_{k<n}|\widehat{τ^n}(k)|².
  - Since ‖φ^n‖_2 = ‖τ^n‖_2 = 1 (both inner): Σ_{k≥n}|\widehat{φ^n}(k)|² ≥ Σ_{k≥n}|\widehat{τ^n}(k)|². This is NS (17).
  - If a = 0, (i) and Cor. 6.1 give m(O_>) = 1 ≥ 1/2.
  - If a ≠ 0, τ is not a rotation. Letting n → ∞ and using (i) for φ and (ii) for τ gives m(O_>(φ)) ≥ arccos(|a|)/π. ∎

*Remark.* The lower bound in (iii) is attained by automorphisms. It is a purely function-theoretic statement: every inner
non-rotation φ has angular derivative > 1, or infinite, on a set of measure ≥ arccos(|φ(0)|)/π. The proof above goes
through operator theory (Littlewood subordination plus Theorem A). Proposition 6.3′ gives a direct proof.

**Proposition 6.3′ (direct proof of the inner bound) [proved].** Let φ be inner with a := φ(0) ≠ 0. Put
τ(z) := (a − z)/(1 − āz) and ω := τ∘φ, so that ω is inner, ω(0) = 0 and φ = τ∘ω. Then for m-a.e. ζ ∈ 𝕋:
- β_φ(ζ) = |τ′(ω(ζ))|·β_ω(ζ) if β_ω(ζ) < ∞, and β_φ(ζ) = ∞ if β_ω(ζ) = ∞;
- consequently m{β_φ > 1} ≥ m(ω^{−1}{|τ′| > 1}) = m{|τ′| > 1} = arccos(|a|)/π.

(For a = 0 and φ not a rotation, m{β_φ > 1} = 1 by Cor. 6.1.) This uses neither (F8) nor Theorem A.

*Proof.*
- **Factorization of J.** For w ∈ 𝔻, 1 − |τ(w)|² = (1 − |a|²)(1 − |w|²)/|1 − āw|². So, with w = ω(z),

    J_φ(z) = Q(ω(z))·J_ω(z),   Q(w) := (1 − |τ(w)|)/(1 − |w|) = [(1 − |a|²)/|1 − āw|²]·(1 + |w|)/(1 + |τ(w)|).

  - Q extends continuously to 𝔻̄, with Q(η) = (1 − |a|²)/|1 − āη|² = |τ′(η)| for η ∈ 𝕋.
  - Q ≥ q_0 := (1 − |a|)/(2(1 + |a|)) > 0 on 𝔻.
- **Infinite case.** Let ζ be a point where the radial limits of ω and φ exist and |ω(ζ)| = 1 (m-a.e. ζ). If
  β_ω(ζ) = ∞, then J_ω(z) → ∞ as z → ζ, so J_φ ≥ q_0J_ω → ∞ and β_φ(ζ) = ∞.
- **Finite case.** If β_ω(ζ) < ∞, Lemma 4.1 for ω gives J_ω(rζ) → β_ω(ζ). Also ω(rζ) → ω(ζ) ∈ 𝕋, so
  J_φ(rζ) → L := |τ′(ω(ζ))|β_ω(ζ) < ∞.
  - Hence β_φ(ζ) ≤ L < ∞.
  - Lemma 4.1 for φ then gives J_φ(rζ) → β_φ(ζ), so β_φ(ζ) = L.
- **Inclusion.** Since ω(0) = 0, Schwarz gives |ω(z)| ≤ |z|, so J_ω ≥ 1 and β_ω ≥ 1. Thus ω(ζ) ∈ {|τ′| > 1} implies
  β_φ(ζ) > 1, for m-a.e. ζ.
- **Löwner's lemma** (inner ω with ω(0) = 0 preserves m). Let ν := ω_*m, a probability measure on 𝕋 since |ω| = 1 a.e.
  - For k ≥ 1, ∫η^k dν = ∫ω^k dm = ω(0)^k = 0, and ∫η̄^k dν is its conjugate.
  - So ν has the Fourier coefficients of m, hence ν = m, i.e. m(ω^{−1}(B)) = m(B) for Borel B.
- **The measure.** m{|τ′| > 1} = arccos(|a|)/π by the computation in Cor. 6.3(ii); τ is not a rotation since a ≠ 0. ∎

**Corollary 6.4 (infinite angular derivative) [proved].** If m(E ∖ E_fin) > 0, then C_φ is not SAT, since E∖E_fin ⊂ O_>.
For example this holds for the inner function of WAT Example 5.1′ (singular set 𝕋, β ≡ ∞), where moreover
lim‖S^{*n}φ^n‖² = 1.

**Example 6.5 (an explicit outer family) [proved].**
- **Definition.** Let χ(e^{it}) := cos²t for |t| < π/2 and χ := 0 on E_0 := {e^{is} : π/2 ≤ s ≤ 3π/2}. For w > 0 let
  H(z) := ∫ (ξ + z)/(ξ − z) χ(ξ) dm(ξ) and φ_w := exp(−wH).
- **Basic properties.**
  - φ_w is outer with |φ_w| = e^{−wχ} a.e. on 𝕋, and φ_w(0) = e^{−w/4}. So φ_w: 𝔻 → 𝔻 and E = E_0 up to a null set
    (m(E) = 1/2).
  - Re H = P[χ] vanishes on int E_0. By reflection H, hence φ_w, is analytic across int E_0.
  - By Cor. 6.2, β = |φ_w′| there, and
    β(ζ) = −wζH′(ζ) = 2w∫ χ(ξ)/|ξ − ζ|² dm(ξ), using ξζ/(ξ − ζ)² = −1/|ξ − ζ|² for ξ, ζ ∈ 𝕋.
- **Closed form.** Evaluating the integral (substitute u = τ − s and use sin²u/(1 − cos u) = 1 + cos u,
  sin u/(1 − cos u) = cot(u/2), ∫du/(1 − cos u) = −cot(u/2)): for s = π/2 + x, x ∈ (0, π),

    β(e^{is}) = (w/2π)·g(x),   g(x) = 4 sin x + π cos 2x + 2 sin 2x·log tan(x/2),

  with g(π − x) = g(x), g(0+) = π, g(π/2) = 4 − π. (Checked against quadrature to 2e−14: `code_A/closed_form_check.py`.)
- **Claim: g(x) < π on (0, π).**
  - By symmetry take x ∈ (0, π/2]. g(x) − π = 2 sin x·k(x) with k(x) = 2 − π sin x + 2cos x·log tan(x/2).
  - Since cos x ≥ 0 and log y ≤ y − 1: sin x·k(x) ≤ 2 sin x − π sin²x + 2cos x(1 − cos x) − 2 sin x cos x =: q(x), using
    sin x·tan(x/2) = 1 − cos x.
  - q(x) = 2(sin x + cos x)(1 − cos x) − π sin²x = 4 sin²(x/2)[(sin x + cos x) − (π/2)(1 + cos x)] < 0, because
    sin x + cos x ≤ √2 < π/2 ≤ (π/2)(1 + cos x).
- **Consequences.**
  - sup_{E_0} β = w/2, approached only at the two endpoints. Hence C_{φ_w} is SAT iff w ≤ 2 (Cor. 6.2).
  - For w > 2, lim‖S^{*n}φ_w^n‖² = m{ζ ∈ E_0 : β(ζ) > 1} ∈ (0, 1/2].
  - Numerically min g = g(π/2) = 4 − π, so the limit is 1/2 iff w ≥ 2π/(4 − π) ≈ 7.32 [numerical; the location of the
    minimum of g is not proved].
- **Relation to NS Thm 3.4 [numerical].**
  - On 𝕋, |φ_w′| = w|ζH′(ζ)|e^{−wχ}, and sup_𝔻|φ_w′| = sup_𝕋|φ_w′| by the maximum principle (φ_w′ extends continuously
    to 𝔻̄ because χ′ is Lipschitz).
  - On the grid w = 1.0, 1.1, …, 2.0, sup_𝕋|φ_w′| increases from 0.736 to 1.357 and crosses 1 at w* ≈ 1.418
    (`code_A/sup_scan_out.txt`). The maximum is attained off E_0.
  - So for w ∈ (w*, 2], C_{φ_w} is SAT although NS Theorem 3.4, whose hypothesis is ‖φ′‖_∞ = sup_𝔻|φ′| < 1 (p. 15), does
    not apply as stated.
  - Its proof does cover all w < 2, since that proof only uses max_{J_1}|θ′| < 1 on a compact subarc J_1 of int J. The
    endpoint w = 2 (sup_{E_0} β = 1, not attained) is covered only by Cor. 6.2.

---------------------------------------------------------------------------------------------------------------------------

## §7. Numerics (evidence only) [numerical]

Scripts are in `code_A/`, with outputs in the `*_out.txt` files. They are single-threaded (numpy pocketfft); each runs in
under 5 s.

**Method.**
- S_n := Σ_{k≥n}|\widehat{φ^n}(k)|² = ∫|φ|^{2n}dm − Σ_{k<n}|\widehat{φ^n}(k)|².
- The low coefficients are computed on |z| = r = 1 − 30/M as c_k r^k = mean_t φ(re^{it})^n e^{−ikt}. Every coefficient has
  modulus ≤ 1, so the aliasing error is ≤ e^{−30}/(1 − e^{−30}). The factor r^{−k} ≤ e^{30n/M} is harmless for n ≪ M.

**(1) Automorphisms φ_a(z) = (a − z)/(1 − az)**, prediction arccos(a)/π (Cor. 6.3(ii)), `sat_check.py`:

| a | n = 50 | n = 200 | n = 800 | n = 3200 | prediction |
|---|--------|---------|---------|----------|-----------|
| 0.2 | 0.449425 | 0.436635 | 0.436335 | 0.436137 | 0.435906 |
| 0.5 | 0.334514 | 0.333626 | 0.333406 | 0.333352 | 0.333333 |
| 0.8 | 0.207511 | 0.204890 | 0.204993 | 0.204837 | 0.204833 |

**(2) Degree-2 Blaschke products**, prediction m{|B′| > 1}:
- zeros (0.5, −0.5): S_n = 1.000000 (prediction 1);
- zeros (0.7, 0.6): S_1600 = 0.433957 (prediction 0.433826);
- zeros (0.9, 0.3i): S_1600 = 0.583906 (prediction 0.583891).
- The lower bound arccos(|B(0)|)/π of Prop. 6.3′ is 0.419569, 0.362030 and 0.412976 respectively. Each is below the
  corresponding prediction, as it must be.

**(3) The outer family φ_w of Example 6.5**, `outer_check.py`.
- The off-E mass ∫_{𝕋∖E}|φ|^{2n}dm decays like n^{−1/2}, so S_n converges slowly.
- D_n := S_n − (off-E mass) isolates the E-part. It is not a quantity in the theorem, only a diagnostic.

| w | prediction m(E∩{β>1}) | S_4096 | D_4096 |
|---|----------------------|--------|--------|
| 1 (SAT) | 0 | 0.00000 | (negative: the off-E part is also projected out) |
| 3 | 0.04569 | 0.04751 | 0.04571 |
| 4 | 0.10652 | 0.10814 | 0.10658 |
| 5 | 0.17620 | 0.17767 | 0.17627 |
| 10 | 0.5 | 0.50099 | 0.50000 |

S_n − prediction is ≈ +0.0016 at n = 4096 and halves when n quadruples (n^{−1/2}), as expected from the off-E mass.

**(4) sup_𝕋|φ_w′| for the family φ_w**, `sup_scan.py`: 0.736 (w = 1.0), 0.989 (1.4), 1.051 (1.5), 1.236 (1.8),
1.357 (2.0). It increases on the grid w = 1.0, 1.1, …, 2.0 and crosses 1 at w* ≈ 1.4178. This only concerns the hypothesis
of NS Thm 3.4, not (★).

**What the numerics do not show.** They test only maps that are smooth on E. The theorem's content for nowhere-dense E_< or
E with infinite angular derivative is not tested numerically. No rate is claimed.

---------------------------------------------------------------------------------------------------------------------------

## §8. Checklist for the hostile audit

Risk points, in order:
1. **Lemma 2.2: Cauchy on Ω_s and the limit s ↑ 1.**
   - Ω_s is a finite union of polar-graph regions over the components of V (possibly one region over an arc of length 2π,
     pinched at one point), or one polar-graph annulus. Its closure is in U.
   - The index argument is the radial homotopy γ^λ inside D̄_{a,b} ⊂ U. No Jordan curve theorem is needed, and the
     pinched case is covered.
   - u_s′ = 0 a.e. on {u_s = s}.
   - The dominated convergence uses only radial limits on K and boundedness of F on Ω̄ ∩ 𝔻.
2. **Carleson constant of σ** (Lemma 2.1(c)). Only finiteness matters; the constant is never needed uniformly.
3. **Lemma 4.1.** The two-sided expansion |1 − x| = 1 − Re x + O(|x|²), and Re w ≍ 1 − |z| in Stolz angles.
4. **Lemma 4.2 measurability.** ω_j is a countable sup over a dense set because the admissible z-set is open and J is
   continuous.
5. **Prop 4.3 boundary values.** At ζ ∈ K ⊂ E the radial limit of z/φ is ζ/φ(ζ) = \overline{ψ(ζ)}. This needs only the
   existence of the radial limit φ(ζ) with |φ(ζ)| = 1 (the definition of E). No nontangential limit at the points of K
   is needed, because Lemma 2.2 uses only radial limits.
6. **The only use of "not a rotation"** is m(Z) = 0 in Theorem A(ii) (F3). For rotations Theorem A(ii) is false (ψ ≡ ω).
7. **Lemma 1.2** uses NS Thm 2.2 (published) rather than the repository's WAT theorem, so Theorem B does not depend on
   the WAT result. Theorem A depends on WAT only through Lemma 2.2 there (F3), which is a self-contained classical argument.
8. **Cor. 6.3(iii)** uses NS (17) via Littlewood's Thm 215. Check that the partial-sum form holds for every N, in
   particular N = n − 1. Prop. 6.3′ is an independent proof of the same bound, using only Lemma 4.1, Schwarz and
   Löwner's lemma, so (iii) does not depend on (F8).

**What is not claimed.** No rate of convergence in (★); no uniformity in φ; nothing about other spaces or weighted
composition operators.

---------------------------------------------------------------------------------------------------------------------------

## §9. Claim ledger (constructor A)

"[proved]" = complete written proof above; hostile audit and blind reconstruction pending (ROLES.md).

| # | Claim | Tag | Where |
|---|-------|-----|-------|
| A1 | T_nf = P_+(ψ^n·(f∘φ)); for φ ≠ id, SAT ⟺ T_nf → 0 ∀f (symbol 0) | [proved] | Lemmas 1.1, 1.2 |
| A2 | Sawtooth geometry; Cauchy–Carleson lemma: \|∫_K F p ζ dm\| ≤ C_1(∫\|F\|²dσ)^{1/2}‖p‖_2 | [proved] | Lemmas 2.1, 2.2 |
| A3 | Forward boxes: β(ζ_1) > 1 ⇒ \|φ(z)\| < \|z\| on Ω̄(K, h_1) ∩ 𝔻, K ⊂ I_1 | [proved] | Lemma 3.1 |
| A4 | Forward part stays in H²: ‖P_−(1_Kψ^ng)‖ → 0 | [proved] | Prop 3.2 |
| A5 | J → β nontangentially at points of E_fin | [proved] | Lemma 4.1 |
| A6 | Good backward compacta with J ≤ 1 − η on a sawtooth | [proved] | Lemma 4.2 |
| A7 | Backward part leaves H²: ‖P_+(1_Kψ^ng)‖ → 0 | [proved] | Prop 4.3 |
| **A8** | **Theorem A: ‖P_+(ψ^ng) − 1_{E∩O_>}ψ^ng‖ → 0; lim‖S^{*n}C_φS^nf‖² = ∫_{E∩O_>}\|f∘φ\|²dm (φ not a rotation)** | **[proved]** | §5 |
| **A9** | **Theorem B: for φ ≠ id, C_φ SAT ⟺ β < 1 a.e. on E ⟺ \|φ′\| < 1 (angular/radial) a.e. on E** | **[proved]** | §5 |
| A10 | T_{ψ^n}^*T_{ψ^n} → T_{1_{E∩O_>}} (WOT) | [proved] | Remark 5.2 |
| A11 | φ(0) = 0: recovers NS Props 3.1–3.2 | [proved] | Cor 6.1 |
| A12 | Arc setting: SAT ⟺ \|φ′\| ≤ 1 on V (sharp NS Thm 3.4, with converse) | [proved] | Cor 6.2 |
| A13 | Inner: lim‖S^{*n}φ^n‖² = m{β>1} ≥ arccos\|φ(0)\|/π, equality for automorphisms | [proved] (the bound has two proofs: NS (17), or Prop 6.3′) | Cor 6.3, Prop 6.3′ |
| A14 | m(E∖E_fin) > 0 ⇒ not SAT | [proved] | Cor 6.4 |
| A15 | Outer family φ_w: SAT ⟺ w ≤ 2 (m(E) = 1/2) [proved]; sup_𝔻\|φ_w′\| > 1 for w ∈ (1.418, 2] [numerical] | [proved] / [numerical] | Ex 6.5; `code_A/sup_scan.py` |
| A16 | Numerics: automorphisms, Blaschke, φ_w agree with (★) to 4–5 digits | [numerical] | §7 |
| A17 | Direct function-theoretic proof of m{β>1} ≥ arccos\|φ(0)\|/π for inner φ (β_{τ∘ω} = \|τ′∘ω\|β_ω, Löwner's lemma) | [proved] | Prop 6.3′ |
| A18 | Props 3.2, 4.3 and Theorem A(i)–(iii) hold for every g ∈ L²(𝕋): P_+M_{ψ^n} − M_{1_{E∩O_>}ψ^n} → 0 strongly on L² | [proved] | Remarks 4.4, 5.3 |
| A19 | Rates of convergence in (★); uniformity in φ | [open] | §8 |
