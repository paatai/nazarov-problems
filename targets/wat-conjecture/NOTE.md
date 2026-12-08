STATUS (2026-12-08, note-writer + constructor A; audit pending): conjecture OPEN. Constructor A claims, audit pending:
(i) Shapiro's question (k = 0) is equivalent to the full WAT conjecture, map by map;
(ii) WAT holds whenever the angular derivative of φ is finite at a.e. point of E = {|φ| = 1};
(iii) a lacunary class of inner φ with infinite angular derivative everywhere satisfies WAT.
The conjecture is thereby reduced to the part of E where the angular derivative is infinite. See §6.

# wat-conjecture — the WAT conjecture of Nazarov–Shapiro (N166 = P044-Q1) and Shapiro's question (N228 = W001-Q10)

## 1. Source

**N166 / P044-Q1.** F. Nazarov, J. H. Shapiro, *On the Toeplitzness of composition operators*, Complex Var. Elliptic Equ.
**52** (2007), no. 2–3, 193–210, DOI 10.1080/17476930601065342 (no arXiv version). The text used is the author preprint
"toeplitzness5", dated December 1, 2005, 21 pp. (`data/pdf/P044.txt`). Page numbers below are those of the preprint.
Catalogue: `catalog/papers/P044.md`; openness block `catalog/openness/F_operators_pde.md` (P044-Q1, STILL OPEN, 2026-12-06).
Notation of the paper: U is the unit disc, m is normalized arc length on ∂U, S is the forward shift on H², C_φ f = f∘φ.

- Abstract, p. 1:
  > Composition operators on H² cannot—except trivially—be Toeplitz, or even "Toeplitz plus compact." However there are
  > natural ways in which they can be "asymptotically Toeplitz." We show here that the study of such phenomena leads to
  > surprising results and interesting open problems.
- Introduction, outline paragraph, p. 2:
  > Section 2, by contrast, raises the possibility that all composition operators, except those induced by rotations, may
  > be weakly asymptotically Toeplitz. While we cannot as yet prove this, we are able to show that for every composition
  > operator C_φ the arithmetic means of the sequence {S^{*n} C_φ S^n} converge in the weak operator topology (Theorem 2.2).
- §2 "Weak Asymptotic Toeplitzness", statement after Proposition 2.1, p. 8:
  > **WAT Conjecture.** If φ is neither a rotation nor the identity map, then C_φ is weakly asymptotically Toeplitz with
  > asymptotic symbol ≡ 0.
  >
  > We already know the conjecture holds (trivially) for maps φ that induce compact composition operators, and by
  > Proposition 2.1 it holds also for maps that fix the origin. At the end of this section, and in the next one, we'll show
  > that it holds for many maps φ that neither fix the origin nor induce compact composition operators.
- Remark after the proof of Theorem 2.2, p. 10. Here ψ(ζ) := ζ̄φ(ζ) on ∂U (eq. (10)), dμ = ζ^{α−β} dm (eq. (11)),
  E = {ζ ∈ ∂U : |φ(ζ)| = 1}, ν = μ|_E:
  > Note that if we can prove νψ^{−1} to be absolutely continuous with respect to Lebesgue measure, then, by the
  > Riemann-Lebesgue Lemma, we will have established the truth of the WAT Conjecture.

**N228 / W001-Q10.** F. Nazarov, "Unsolved problems" web page, University of Wisconsin–Madison (archived 2006–2010),
https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html, problem 10 (anchor #pr10),
credited to Joel H. Shapiro. Catalogue: `catalog/openness/W001_unsolved_page.md`, block W001-Q10 (STILL OPEN). Verbatim:
> 10) Joel Shapiro's question about an analytic function in the unit disk
>
> Let f be an analytic function in the unit disk such that |f(z)| ≤ 1 for all z in the unit disk and f is not the identity
> function. Is it true that the integrals of f(z)^n z^{−n} over the unit circumference with respect to the Lebesgue measure
> tend to 0 as n tends to infinity?

The page excludes only the identity. A rotation f(z) = ωz with ω ≠ 1 gives ∫ f^n z^{−n} dm = ω^n, which does not tend to 0.
So all rotations must be excluded, as in the published conjecture. A constant f with |f| = 1 gives 0 for n ≥ 1, which is
harmless.

## 2. Precise statements

Notation:
- 𝔻 is the unit disc, 𝕋 = ∂𝔻, m is normalized Lebesgue measure on 𝕋.
- φ: 𝔻 → 𝔻 is holomorphic, and φ(ζ) is its radial limit, which exists for m-a.e. ζ.
- A *rotation* is z ↦ ωz with |ω| = 1. The identity is a rotation.
- E = {ζ ∈ 𝕋 : |φ(ζ)| = 1}, and ψ(ζ) = ζ̄ φ(ζ) for ζ ∈ 𝕋.
- For a finite Borel measure λ on 𝕋, λ̂(j) = ∫ w̄^j dλ(w). λ is *Rajchman* if λ̂(j) → 0 as |j| → ∞.
- Matrix entries: ⟨S^{*n}C_φS^n z^α, z^β⟩ = \widehat{φ^{n+α}}(n+β).

**WAT(φ)** (N166). For every fixed k ∈ ℤ, \widehat{φ^n}(n−k) = ∫_𝕋 φ(ζ)^n ζ̄^{n−k} dm(ζ) → 0 as n → ∞. Equivalently, S^{*n}C_φS^n → 0
in the weak operator topology. Here k = α − β.

**Shapiro(φ)** (N228). The case k = 0: c_n(φ) := \widehat{φ^n}(n) = [z^n] φ(z)^n → 0.

**Conjecture.** WAT(φ), and hence Shapiro(φ), holds for every holomorphic φ: 𝔻 → 𝔻 that is not a rotation.

**Reformulation** (Nazarov–Shapiro, proof of Thm 2.2):
\widehat{φ^n}(n−k) = ∫_𝕋 ψ^n ζ^k dm = ∫_E ψ^n ζ^k dm + o(1). The o(1) term is ∫_{𝕋∖E}, which tends to 0 by bounded
convergence because |ψ| < 1 there. Put λ_k := ψ_*(ζ^k 1_E dm), i.e. λ_k(A) = ∫_{E∩ψ^{−1}A} ζ^k dm. Then
∫_E ψ^n ζ^k dm = λ̂_k(−n). So WAT(φ) ⟺ λ̂_k(−n) → 0 (n → +∞) for every k. Absolute continuity of λ_0 is sufficient.
Rajchman is exactly what is needed (see §6, C1).

The following quantities are used throughout:
- **Angular derivative.** β(ζ) := liminf_{z→ζ} (1−|φ(z)|)/(1−|z|) ∈ (0, ∞]. If β(ζ) < ∞, then by the Julia–Carathéodory
  theorem φ and φ' have nontangential limits at ζ, |φ(ζ)| = 1, and ζφ'(ζ)/φ(ζ) = β(ζ).
- E_fin = {ζ : β(ζ) < ∞}, which is contained in E, and E_∞ = E ∖ E_fin.

## 3. Known results (exact statements; NS = Nazarov–Shapiro preprint pages)

- **Rotations** (NS Remark (c), p. 7). For φ = ωz with ω ≠ 1, C_φ is not WAT, since ⟨S^{*n}C_φS^nf, g⟩ = ω^n⟨f∘φ, g⟩.
- **φ(0) = 0** (NS Prop. 2.1, p. 7). If φ fixes the origin and is neither the identity nor a rotation, then C_φ is WAT with
  symbol 0. The proof uses ψ = φ/z, a nonconstant self-map, so ψ^n(f∘φ) → 0 weakly in H². In particular
  c_n(φ) = φ'(0)^n.
- **Uniformly asymptotically Toeplitz** (NS Thm 1.1, p. 4). C_φ is uniformly asymptotically Toeplitz iff it is compact or
  the identity. Compact C_φ is trivially WAT with symbol 0.
- **Mean version** (NS Thm 2.2, p. 8). Every C_φ is MWAT: the Cesàro means of S^{*n}C_φS^n converge weakly, with symbol ≡ 0
  except for the identity. The mechanism is that λ_k has no atoms (boundary uniqueness: m{φ = ωζ} = 0), together with
  Wiener's theorem.
- **(C, α) means** (J. H. Shapiro, J. Math. Anal. Appl. 333 (2007) 523–529). Convergence holds in the (C, α) sense for
  every α > 0.
- **Open arc set** (NS Prop. 2.3, p. 10). Suppose φ is not the identity or a rotation, |φ| = 1 on an open V ⊂ ∂U, and
  |φ| < 1 a.e. on ∂U∖V. Then C_φ is WAT with symbol 0. *Reading:* the proof uses that "φ extends by reflection analytically
  over V" (p. 11). This needs more than radial limits of modulus 1 on V: a singular inner factor with mass on V has
  |φ| = 1 a.e. on V and does not continue. The hypothesis should therefore be read as "φ extends continuously to U ∪ V with
  |φ| = 1 on V".
- **Inner, small singular set** (NS Cor. 2.4, p. 11). An inner φ, not the identity or a rotation, whose singular set
  (closure of the accumulation points of zeros plus the support of the singular measure) has measure 0 is WAT with symbol 0.
- **|φ| < 1 a.e.** (NS Prop. 3.1, p. 12). Then C_φ is SAT (hence WAT) with symbol 0. This includes every compact C_φ.
- **Shayya** (Proc. AMS 139 (2011) 3633–3643, Thm 1). Work on 𝕋^d, with f ∈ L^∞, ‖f‖_∞ ≤ 1, f̂ = 0 on a half-space S of
  lattice points, ν ∈ −S, and c_n = ∫ f^n e^{−2πinν·x} g dx.
  - (i) Σ_n |c_n|²/n ≤ log(e⁴/|f̂(0)|²)‖g‖²_∞ + π²‖g‖²_1.
  - (v) For g = 1_A with A ⊂ {|f| = 1}: (1/N) Σ_{n=M}^{M+N} |c_n|² ≤ C/log N for M ≥ 1, N ≥ 2, with C depending only on |f̂(0)|.
  - For k = 0 the proof uses a positive measure with Fourier coefficients |b_{n,n}|².
- **Abi-Khuzam** (arXiv:1909.06634, Thm 1 and §3; Anal. Math. Phys. 9 (2019) 1753–1760). With
  b_{n,n−k} = ∫_E φ^n z^{k−n} dz/(2πiz) and C = log(16/|φ(0)|⁴):
  - Σ_{m≠N} |b_{m,m−k}|²/|m−N| ≤ C;
  - (1/(N+3)) Σ_{n=M}^{M+N} |b_{n,n−k}|² ≤ (C/(1−1/log 3)) / (log(N+3)·[log log(N+4) − log log 4]), uniformly in k ∈ ℤ.
  - Quote (p. 2): "At present, it is not known if (1.1) is true, even when k = 0."
- **Adjoint route closed** (Čučković–Nikpour, J. Math. Anal. Appl. 408 (2013) 541–546). For automorphisms
  φ_α(z) = (α−z)/(1−ᾱz), α ≠ 0, C*_{φ_α} is not SAT. So "C*_φ SAT for all non-rotations", which would imply WAT, is false.
- **Openness.** Checked 2026-12-06 (catalogue): none of the 21 works citing NS claims the conjecture or its k = 0 case.

## 4. Case split

1. **Settled cases.** φ(0) = 0 (Prop. 2.1); m(E) = 0 (bounded convergence; includes compact C_φ and |φ| < 1 a.e.).
   **The only open case is φ(0) ≠ 0 and m(E) > 0.**
2. **Inner vs. non-inner.**
   - Inner: E = 𝕋 a.e.; λ_0 = ψ_* m; Aleksandrov–Clark/Löwner structure is available (φ_* m = P_{φ(0)} m).
   - Non-inner: only E matters. If m(𝕋∖E) > 0, then modulo the off-E part λ_0 is the boundary measure of a Clark-type
     object (see constructor A, Prop. 4).
3. **Regularity of φ on E.**
   - (a) Analytic across E except a closed null set: Prop. 2.3 / Cor. 2.4.
   - (b) φ' ∈ H^1, C^{1+ε}, φ' in the Nevanlinna class N, etc.
   - (c) Only measurable boundary behaviour.
   Constructor A shows that only the angular derivative matters, not smoothness of φ on 𝕋.
4. **The angular derivative.** Split E = E_fin ∪ E_∞.
   - On E_fin the push-forward is absolutely continuous (constructor A, Thm 2, audit pending).
   - The open core is φ(0) ≠ 0 and m(E_∞) > 0. Via Clark theory this means the singular continuous parts of the Clark
     measures μ_α of φ are nonzero for a set of α of positive measure (constructor A, Remark 2.6).
   - Within this core, the lacunary case is settled (constructor A, Prop. 3).
   - Natural open test class: Blaschke products with B(0) ≠ 0 whose zeros are dense near every point of 𝕋 at a rate making
     β ≡ ∞, without lacunary structure (e.g. non-equally-spaced or random zero sets per level).

## 5. Forbidden / false routes

- **Absence of atoms is not enough.** λ_0 has no atoms (NS), and Wiener's theorem gives only Cesàro convergence. Continuous
  non-Rajchman measures exist (Cantor measure, Riesz products). Pointwise decay needs Rajchman, e.g. via absolute continuity.
- **Adjoint SAT** implies WAT but is false in general (Čučković–Nikpour 2013). Do not try to prove "C*_φ SAT".
- **Prop. 2.3 with only "radial limits of modulus 1 on V" is not proved by NS** (see §3). Singular inner factors living on V
  break the reflection argument.
- **Radial-limit uniqueness is false.** There are nonzero holomorphic functions with radial limit 0 a.e. (Lusin–Privalov
  examples). Uniqueness arguments must use **nontangential** limits (Lusin–Privalov theorem) or bounded type.
- **Excluding only the identity is wrong.** All rotations must be excluded (c_n = ω^n).
- **Smoothness of φ on 𝕋 is a red herring.** Inner functions with singular set 𝕋 are never continuous on any arc meeting the
  singular set in positive measure. The relevant regularity is the angular derivative on E (Julia–Carathéodory), which
  needs no continuity of the boundary map.
- **SAT-type quantitative mean bounds do not give pointwise decay.** Shayya/Abi-Khuzam bounds of order 1/(log N log log N)
  on averages of |b|² cannot exclude a sparse sequence of n with |b_{n,n}| ≥ c.

## 6. Claim ledger

Tags: [proved] means a complete written proof by constructor A in `constructor_A.md`; per ROLES.md, hostile audit and blind
reconstruction are pending, so no claim is final. Other tags: [conditional on X], [numerical], [failed], [open].

| # | Claim | Tag | Pointer |
|---|-------|-----|---------|
| K1 | Known cases of §3 (φ(0) = 0; m(E) = 0; Prop. 2.3 with continuity on V; Cor. 2.4; MWAT; (C,α)) | literature | §3 |
| C1 | For every φ: Shapiro(φ) ⟺ λ_0 Rajchman ⟺ WAT(φ). k = 0 implies all k because λ_k ≪ λ_0 and Rajchman measures form a band. So N228 ⟺ N166, map by map. | [proved] | constructor_A §1, Thm 1 |
| C2 | Critical set is null: for φ not a rotation, m{ζ ∈ E_fin : β(ζ) = 1} = 0 (Julia–Carathéodory + Lusin–Privalov applied to zφ'/φ − 1). | [proved] | constructor_A Lemma 2.1 |
| C3 | Angular-derivative criterion: ψ_*(m\|_{E_fin}) ≪ m for every non-rotation φ. Hence WAT(φ) holds whenever β < ∞ a.e. on E, and in general WAT(φ) ⟺ ψ_*(m\|_{E_∞}) Rajchman. | [proved] | constructor_A Thm 2 |
| C4 | Corollaries of C3: WAT holds if φ' ∈ N (in particular φ' ∈ H^p for some p > 0, φ ∈ A^1, φ Lipschitz on 𝕋); for E a fat Cantor set with φ smooth; for Blaschke/inner B·S_σ with Σ(1−\|z_n\|)^α < ∞ (some α < 1/2) and σ = Σc_jδ_{ξ_j}, Σc_j^p < ∞ (some p < 1/2), including singular set = 𝕋. | [proved] | constructor_A Cor 2.4–2.5 |
| C5 | Lacunary products φ = Π G_k(z^{N_k}) (N_k \| N_{k+1}, G_k(0) ∈ (0,1), Σ(1−G_k(0)) < ∞): \|c_n\| ≤ exp(−N_Kτ_K) for N_K ≤ n < N_{K+1}, τ_K = Σ_{k>K}(1−G_k(0)). Hence WAT if N_Kτ_K → ∞. Explicit inner example with singular set 𝕋 and β ≡ ∞ (not covered by NS or C3). | [proved] | constructor_A Prop 3 |
| C6 | Generating function: Σ_n c_n w^n = 1/(1−Θ(w)), Θ(w) = wφ'(z(w)), z(w) = fixed point of wφ. Shapiro(φ) ⟺ the Clark measure σ of Θ at 1 is Rajchman; σ = conj_*λ_0 + (a.c.). | [proved] | constructor_A Prop 4 |
| C7 | Clark-measure form of the open core: m(E_∞) = ∫ ‖(μ_α)_{sc}‖ dm(α), so β < ∞ a.e. on E ⟺ (μ_α)_s purely atomic for a.e. α. | [proved modulo cited Aleksandrov disintegration] | constructor_A Remark 2.6 |
| M1 | Missing lemma: φ(0) ≠ 0, m(E_∞) > 0 ⇒ ψ_*(m\|_{E_∞}) Rajchman. By C3 this is equivalent to the conjecture. Heuristic support: β = ∞ is "transversal" (fibres of φ move infinitely slowly relative to α). | [open] | constructor_A §4 |
| F1 | Attempt to get absolute continuity on E_∞ by local constancy of ζ̄ on arcs of length ≪ 1/n: circular (reproduces the Clark identity). | [failed] | constructor_A §5 |
