STATUS (2026-12-08 03:20 UTC, note-writer + constructor A; AUDIT PENDING): open in the literature. Constructor A claims a complete
proof of the §2 conjecture, in `constructor_A.md`. Theorem A proves (★) for every non-rotation φ, and Theorem B shows that for
φ ≠ id, C_φ is SAT iff β < 1 a.e. on E. No hostile audit or blind reconstruction has been run, so all [proved] tags in §6 are
unverified. §§1–5 are unchanged; §6 is updated.

# sat-composition — strongly asymptotically Toeplitz composition operators (N167 = P044-Q2)

## 1. Source

**N167 / P044-Q2.** F. Nazarov, J. H. Shapiro, *On the Toeplitzness of composition operators*, Complex Var. Elliptic Equ.
**52** (2007), no. 2–3, 193–210, DOI 10.1080/17476930601065342 (no arXiv version). Text used: the author preprint
"toeplitzness5", dated December 1, 2005, 21 pp. (`data/pdf/P044.txt`); page numbers below are those of the preprint.
Catalogue: `catalog/papers/P044.md` (block P044-Q2); openness: `catalog/openness/F_operators_pde.md`, block P044-Q2 (STILL OPEN,
2026-12-06); problem file `problems/N167-characterize-the-strongly-asymptotically-toeplit/problem.tex`.
Notation of the paper: U is the unit disc, m normalized arc length on ∂U, S the forward shift on H², C_φ f = f∘φ.

- Introduction, outline paragraph, p. 2:
  > Strong asymptotic toeplitzness, the original concept introduced by Barría and Halmos, is the subject of Section 3. Here
  > initial results, proved under the hypothesis φ(0) = 0, suggest that the requirement "|φ| < 1 a.e. on ∂U" might
  > characterize the strongly asymptotically Toeplitz composition operators. The extreme case (inner functions) provides
  > further support (Theorem 3.3), but, somewhat to our surprise, the conjecture turns out to be false in general (Theorem
  > 3.4), and we have no simple alternative to offer.
- §3 "Strong Asymptotic Toeplitzness", definition, p. 12:
  > To say that an operator T ∈ L(H²) is strongly asymptotically Toeplitz (henceforth: "SAT") means that the operator
  > sequence {S^{*n}TS^n} converges strongly on H², i.e. there exists a (necessarily Toeplitz) operator A on H² such that
  > lim_{n→∞} ‖S^{*n}TS^n f − Af‖ = 0 for every f ∈ H².
- §3, paragraph before Theorem 3.3, p. 13:
  > Propositions 3.1 and 3.2 lead one to suspect that the hypothesis "|φ| = 1 a.e. on a subset of ∂U having positive
  > measure" might always disqualify C_φ from being strongly asymptotically Toeplitz. The next two results show that this
  > embryonic conjecture is in part true, but in larger part false.
- §3, before Theorem 3.4, p. 15 (the meaning of ‖·‖_∞ in Theorem 3.4):
  > For convenience we use the notation ‖f‖_∞ to denote the supremum of |f(z)| over z ∈ U.

## 2. Precise statement

**Notation.**
- 𝔻 = U, 𝕋 = ∂𝔻, m normalized arc length; P_+: L² → H² the Riesz projection, P_− = I − P_+.
- φ: 𝔻 → 𝔻 holomorphic; φ(ζ) its radial limit (exists m-a.e.). A *rotation* is z ↦ ωz, |ω| = 1 (the identity is one).
- E := {ζ ∈ 𝕋 : |φ(ζ)| = 1}; ψ(ζ) := ζ̄φ(ζ) on 𝕋 (so |ψ| = 1 on E and |ψ| < 1 a.e. off E).
- Julia quotient J(z) := (1−|φ(z)|)/(1−|z|); β(ζ) := liminf_{z→ζ, z∈𝔻} J(z) ∈ (0, ∞] (**unrestricted** lim inf).
  β is lower semicontinuous, so O_> := {β > 1} is open. If β(ζ) < ∞, the Julia–Carathéodory theorem gives the angular
  derivative φ′(ζ) (nontangential limit of φ′) with |φ′(ζ)| = β(ζ); E_fin := {β < ∞} ⊂ E.
- T_n := S^{*n}C_φS^n.

**The computation.** For f ∈ H² put g := C_φf = f∘φ ∈ H² (boundary function g on 𝕋). Since S^n f = z^n f, C_φS^nf = φ^n g, and
S^{*n}u = P_+(ζ̄^n u) for u ∈ H²,

  T_n f = P_+(ζ̄^nφ^n g) = P_+(ψ^n g),   ‖T_nf‖² = Σ_{k≥n} |\widehat{φ^n g}(k)|² = ‖P_+(1_Eψ^n g)‖² + o(1),

the o(1) because ‖1_{𝕋∖E}ψ^n g‖_2 → 0 by dominated convergence (|ψ| < 1 a.e. off E, |ψ^n g| ≤ |g|).

**Meaning of SAT for φ ≠ id.** If T_n → A strongly then the Cesàro means of T_n converge weakly to A; by NS Theorem 2.2
(p. 8: every C_φ is MWAT, with asymptotic symbol ≡ 0 except for the identity), A = 0. Hence, for φ ≠ id,

  C_φ is SAT ⟺ ‖P_+(ψ^n·(f∘φ))‖_2 → 0 for every f ∈ H² ⟺ ‖P_+(1_Eψ^n·(f∘φ))‖_2 → 0 for every f ∈ H².

So SAT says: the H²-part of the unimodular-modulated function 1_Eψ^n g disappears; all of its mass |g|²1_E m must escape
to negative frequencies. Since ‖T_n‖ ≤ ‖C_φ‖, it suffices to test f in a dense set (e.g. polynomials). Given the WAT
property (now proved in this repository, `targets/wat-conjecture/`), f = 1 suffices: SAT ⟺ Σ_{k≥n}|\widehat{φ^n}(k)|² → 0
(this is NS's reduction (23), p. 16, in the proof of Theorem 3.4).

**Problem (N167).** Find a necessary and sufficient condition on φ with φ(0) ≠ 0 for C_φ to be SAT.

**Conjecture under attack (constructor A).** For φ ≠ id: C_φ is SAT ⟺ β(ζ) < 1 for m-a.e. ζ ∈ E, i.e.
m(E ∩ {β ≥ 1}) = 0; equivalently, at a.e. point of E the angular derivative exists and has modulus < 1.
Stronger quantitative form: for every non-rotation φ and every f ∈ H²,

  lim_{n→∞} ‖S^{*n}C_φS^n f‖² = ∫_{E ∩ {β>1}} |f∘φ|² dm.                                              (★)

Heuristic: where φ is smooth on E, ψ^n = e^{in(θ(t)−t)} has local frequency n(β − 1); the H² projection keeps the mass where
β > 1 and kills it where β < 1.

## 3. Known results (exact statements; NS = Nazarov–Shapiro preprint pages)

- **Rotations** (NS §2 Remark (c), p. 7): for φ(z) = ωz, ω ≠ 1, ⟨S^{*n}C_φS^nf, g⟩ = ω^n⟨f∘φ, g⟩, so C_φ is not WAT, hence not
  SAT. The identity is SAT with A = I.
- **MWAT** (NS Theorem 2.2, p. 8): "Every composition operator on H² is MWAT. Except for the identity, each has asymptotic
  symbol ≡ 0."
- **Prop 3.1** (p. 12): "Suppose |φ| < 1 a.e. on ∂U. Then C_φ is strongly asymptotically Toeplitz with asymptotic symbol ≡ 0."
  (Proof: ‖S^{*n}C_φS^nf‖² ≤ ∫|φ|^{2n}|f∘φ|² dm → 0.)
- **Prop 3.2** (p. 12): "Suppose φ, not the identity map, fixes the origin. If C_φ is strongly asymptotically Toeplitz then
  |φ| < 1 a.e. on ∂U." (Proof: ‖S^{*n}C_φS^n1‖² = ∫|φ/z|^{2n} dm ≥ m(E).)
- **Thm 3.3** (p. 13): "If φ is an inner function other than the identity map, then C_φ is not strongly asymptotically
  Toeplitz." (Proof via Littlewood subordination reducing to automorphisms, and a Fourier-tail lower bound (16).)
- **Thm 3.4** (p. 15): "Suppose φ extends continuously to a nontrivial closed arc J of ∂U which it maps into ∂U. Suppose
  further that |φ| < 1 a.e. on ∂U∖J, and that ‖φ′‖_∞ < 1. Then C_φ is strongly asymptotically Toeplitz." Here ‖φ′‖_∞ =
  sup_{z∈U}|φ′(z)| (p. 15). The proof (pp. 16–19) uses Schwarz reflection across int J, φ(e^{it}) = e^{iθ(t)}, and van der
  Corput with |nθ′(t) − k| ≥ k(1 − ‖φ′‖_∞) for k ≥ n; it uses ‖φ′‖_∞ only through sup_{J}|θ′| < 1.
  Remark (a), p. 15: ‖φ′‖_∞ < 1 forces φ(0) ≠ 0.
- **Later work** (catalogue, 2026-12-06): Čučković–Nikpour, JMAA 408 (2013) (adjoints of automorphisms are not SAT);
  Duna–Gagne–Gu–Shapiro, JMAA 410 (2014) (products with adjoints); Lindström–Miihkinen–Mleczko–Norrbo, CVEE 69 (2024; online
  2023) (UAT and MWAT characterizations for weighted composition operators; the abstract says only "We also investigate
  strong and weak asymptotic Toeplitzness"). No characterization of SAT for φ(0) ≠ 0 was found.
- **This repository (VERIFIED, `targets/wat-conjecture/AUDIT.md`):** for every non-rotation φ, ψ_*(m|_E) ≪ m, hence C_φ is
  WAT with symbol 0. Tools proved there and reused here: Lemma 2.2 (m(E ∩ {β = 1}) = 0 for non-rotations; Julia–Carathéodory
  + Lusin–Privalov), Lemma 3.1 (β(ζ_1) > 1 ⇒ |φ(z)| < |z| on a full box at ζ_1).
- **Julia's lemma:** β ≥ (1 − |φ(0)|)/(1 + |φ(0)|) everywhere. In particular φ(0) = 0 ⇒ β ≥ 1 on 𝕋, so β < 1 somewhere on E
  needs φ(0) ≠ 0 (compare NS Remark (a)).

## 4. Case split

1. **Trivial cases.** φ = id (SAT, A = I); rotations ω ≠ 1 (not SAT); m(E) = 0 (SAT, Prop 3.1).
2. **φ(0) = 0, φ not a rotation.** β ≥ 1 on 𝕋 and m(E ∩ {β = 1}) = 0, so E ∩ {β ≥ 1} = E a.e.; SAT ⟺ m(E) = 0 (Props 3.1–3.2).
   Consistent with the conjecture.
3. **The open case: φ(0) ≠ 0, m(E) > 0.** Split E (up to the null critical set {β = 1}) into
   - the *forward part* E ∩ O_>, O_> = {β > 1} open (contains E ∖ E_fin, where the angular derivative is infinite);
   - the *backward part* E ∩ {β < 1} ⊂ E_fin (a set with no interior in general: a Lusin-type set).
   The conjecture says SAT ⟺ the forward part is null.
4. **Model sub-cases.**
   - φ analytic across an open arc V with |φ| = 1 on V, |φ| < 1 a.e. off V (NS Thm 3.4 setting): β = |φ′| on V.
   - Inner φ: E = 𝕋; SAT never holds (Thm 3.3); the conjecture then predicts m{β > 1} > 0 for every inner non-rotation, and
     (★) predicts lim ‖S^{*n}φ^n‖² = m{β > 1} (for an automorphism φ_a: arccos|a|/π).
   - Outer / mixed φ with E a fat Cantor set and β crossing 1 on E: no smoothness, the stationary-phase heuristic is not
     available.

## 5. Forbidden / false routes

- "|φ| < 1 a.e. on 𝕋" is sufficient but not necessary (NS Thm 3.4); "|φ| = 1 on a set of positive measure disqualifies" is
  false (NS p. 13).
- **The image measure alone cannot decide SAT.** For every non-rotation, ψ_*(|f∘φ|² 1_E m) ≪ ψ_*(m|_E) ≪ m (WAT theorem), yet
  SAT holds for some and fails for others. The image measure forgets orientation; what matters is the sign of β − 1 (whether
  ψ moves forward or backward along 𝕋), i.e. the splitting of the *source* set E.
- **Diagonal decay (WAT) is not enough.** SAT concerns the whole tail Σ_{k≥n}|\widehat{φ^n g}(k)|², not individual
  diagonals.
- **Van der Corput / stationary phase need smoothness.** E ∩ {β < 1} may be nowhere dense and φ need not be continuous on any
  arc; oscillatory-integral bounds on arcs (NS proof of Thm 3.4) do not apply. Use boundary behaviour in approach regions
  (angular derivatives, sawtooth regions) instead.
- **Radial-limit uniqueness is false**; the critical set {β = 1} must be handled by Lusin–Privalov with nontangential limits
  (WAT Lemma 2.2).
- **‖φ′‖_∞ < 1 on all of 𝔻 is a red herring.** Only the angular derivative on E matters.
- Do not try to prove SAT through the adjoint or through UAT/compactness: UAT ⟺ compact or identity (NS Thm 1.1).

## 6. Claim ledger (after constructor A; audit pending)

Numbers A1–A19 match `constructor_A.md` §9, and pointers refer to that file. "[proved]" means a complete written proof exists
there; it has not been audited. Theorem B uses NS Thm 2.2 (published) and, through m{β = 1} = 0, WAT Lemma 2.2 (VERIFIED in
`targets/wat-conjecture/AUDIT.md`). The main audit risk is Lemma 2.2 (Cauchy's theorem on truncated sawtooth regions and the
limit s ↑ 1); see constructor_A §8.

| # | Claim | Tag | Pointer |
|---|-------|-----|---------|
| K1 | Known results of §3 | literature | §3 |
| A1 | T_nf = P_+(ψ^n·(f∘φ)); for φ ≠ id, SAT ⟺ T_nf → 0 for every f (asymptotic symbol 0) | [proved] | Lemmas 1.1, 1.2 |
| A2 | Privalov sawtooth Ω(K, h): arclength σ on ∂Ω ∩ 𝔻 is Carleson; \|∫_K F p ζ dm\| ≤ C_1(∫\|F\|²dσ)^{1/2}‖p‖_2 for F bounded holomorphic near Ω̄ ∩ 𝔻 with radial limits on K | [proved] | Lemmas 2.1, 2.2 |
| A3 | β(ζ_1) > 1 ⇒ \|φ(z)\| < \|z\| on Ω̄(K, h_1) ∩ 𝔻 for compact K near ζ_1 | [proved] | Lemma 3.1 |
| A4 | Forward part stays in H²: ‖P_−(1_Kψ^ng)‖ → 0 for such K | [proved] | Prop 3.2 |
| A5 | J → β nontangentially at every point of E_fin | [proved] | Lemma 4.1 |
| A6 | Egorov compacta K ⊂ E ∩ {β ≤ 1 − 2η}, of almost full measure, with J < 1 − η on a sawtooth over K | [proved] | Lemma 4.2 |
| A7 | Backward part leaves H²: ‖P_+(1_Kψ^ng)‖ → 0 (z/φ maps the sawtooth into 𝔻) | [proved] | Prop 4.3 |
| **A8** | **Theorem A: for φ not a rotation, P_+(ψ^ng) − 1_{E∩{β>1}}ψ^ng → 0 in L²; hence (★) lim‖S^{*n}C_φS^nf‖² = ∫_{E∩{β>1}}\|f∘φ\|²dm** | **[proved]** | §5 |
| **A9** | **Theorem B (answer to N167): for φ ≠ id, C_φ SAT ⟺ m(E ∩ {β ≥ 1}) = 0 ⟺ a.e. on E the angular derivative exists with \|φ′\| < 1 ⟺ a.e. on E, lim_{r→1}φ′(rζ) exists with modulus < 1** | **[proved]** | §5 |
| A10 | T_{ψ^n}^*T_{ψ^n} → T_{1_{E∩{β>1}}} in the weak operator topology | [proved] | Remark 5.2 |
| A11 | φ(0) = 0: recovers NS Props 3.1–3.2 | [proved] | Cor 6.1 |
| A12 | Arc setting of NS Thm 3.4 (φ continuous on 𝔻 ∪ V, \|φ\| = 1 on V, \|φ\| < 1 a.e. off V): SAT ⟺ \|φ′\| ≤ 1 on V, which gives the converse of NS Thm 3.4 | [proved] | Cor 6.2 |
| A13 | Inner non-rotation φ: lim‖S^{*n}φ^n‖² = m{β > 1} ≥ arccos\|φ(0)\|/π, with equality for automorphisms (quantitative NS Thm 3.3) | [proved] (the bound has two proofs: NS (17), or Prop 6.3′) | Cor 6.3, Prop 6.3′ |
| A14 | m(E ∖ E_fin) > 0 (infinite angular derivative on a set of positive measure) ⇒ not SAT | [proved] | Cor 6.4 |
| A15 | Outer family φ_w = exp(−wH), H the Herglotz integral of cos²t·1_{\|t\|<π/2}, m(E) = 1/2: SAT ⟺ w ≤ 2 [proved]; sup_𝔻\|φ_w′\| > 1 for w ∈ (1.418, 2] [numerical] | [proved] / [numerical] | Ex 6.5; `code_A/sup_scan.py` |
| A16 | (★) with f = 1 matches numerics: automorphisms (a = 0.2, 0.5, 0.8; error ≤ 2.4e−4 at n = 3200), degree-2 Blaschke products, φ_w (w = 1, 3, 4, 5, 10) | [numerical] | §7; `code_A/sat_check.py`, `code_A/outer_check.py` |
| A17 | Direct function-theoretic proof that m{β > 1} ≥ arccos\|φ(0)\|/π for inner φ: write φ = τ∘ω with ω(0) = 0, so β_φ = \|τ′∘ω\|β_ω ≥ \|τ′∘ω\|, then apply Löwner's lemma | [proved] | Prop 6.3′ |
| A18 | A4, A7 and Theorem A hold for every g ∈ L²(𝕋), not only g ∈ H² | [proved] | Remarks 4.4, 5.3 |
| A19 | Rates of convergence in (★); uniformity in φ | [open] | §8 |
