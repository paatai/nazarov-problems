STATUS (2026-12-08 02:35 UTC, hostile auditor, FINAL): line-by-line audit of `constructor_A.md` (version "2026-12-08 01:45
UTC") is complete. **No fatal error found.**
- The Main Theorem (§4; NOTE C6), and with it the WAT conjecture (N166) and Shapiro's question (N228), is **VALID**. Every
  step of the main chain was checked against the exact hypotheses of the cited theorems: §1.1, Thm 1, Lemmas 2.1–2.4, Thm 2,
  Lemmas 3.1–3.2, Thm 3 and §4.
- The document as a whole is **VALID WITH FIXES**: three required minor fixes and one recommended fix, none affecting the
  logic of the main chain, plus four optional presentational fixes.
  - Required: Remark 3.3; ledger wording A14/N1; the wording "locally bounded density" in Thm 3.
  - Recommended: Remark 2.5.
- The coordinator's level-1 blind reconstruction (W1–W3 VALID, W4 VALID WITH FIXES for the same Thm 3 wording) agrees.
  I read it only after this audit was finished.
- **Literature:** both problems are open in the literature, with explicit "open" statements in 2007, 2010, 2012 and 2019.
  The result is NEW AS FAR AS WE CAN TELL.
- **ROLES.md.** The hostile audit and the blind reconstruction both rate the main claim VALID. The claim can be marked final
  once R1, R3 and R4 are applied; that decision belongs to the coordinator.

# wat-conjecture — Hostile audit (with literature check) of constructor A

**Audited version.** `constructor_A.md` with the status line "2026-12-08 01:45 UTC, constructor A, complete first pass
§0–§8", together with `code_A/lowner_check.py` and its output.

**Checked against.**
- The Nazarov–Shapiro preprint `data/pdf/P044.txt`, pp. 7–11 (WAT Conjecture, Thm 2.2, remark on p. 10, Prop. 2.3,
  Cor. 2.4).
- `NOTE.md` (version "2026-12-08 01:50 UTC").
- The standard statements of the cited theorems (see §3.1).

**Auditor's code.** `code_audit/` contains four single-threaded scripts with their outputs, about 22 KB in total; see §5.

**Abbreviations.**
- JC = Julia–Carathéodory theorem, (F2) of the constructor.
- LP = Lusin–Privalov uniqueness theorem, (F3).
- NS = Nazarov–Shapiro.
- J = Julia quotient; β = unrestricted liminf of J; O_> = {β > 1}.

---------------------------------------------------------------------------------------------------------------------------

## 1. Verdict table

| Item | Claim (short) | Verdict | Fix |
|------|---------------|---------|-----|
| §0 (F1)–(F6) | Cited facts | VALID | optional O1 (reflection detail in (F5)(b)), O2 (theorem numbers for (F3)) |
| §1.1 | \widehat{φ^n}(n−k) = λ̂_k(−n) + o(1) | VALID | — |
| Thm 1 | Shapiro(φ) ⟺ λ_0 Rajchman ⟺ WAT(φ), map by map | VALID | — |
| Remark 1.2 | Quote from Abi-Khuzam, p. 2 | VALID (quote verified verbatim) | — |
| Lemma 2.1 | β Borel; E_fin ⊂ E; φ, φ' Borel on E_fin | VALID | — |
| Lemma 2.2 | m{β = 1} = 0 for non-rotations (JC + LP) | VALID | optional O2 (apply LP to the holomorphic G = zφ' − φ) |
| Lemma 2.3 | Relative differentiability on Lusin–Egorov compacts | VALID | — |
| Lemma 2.4 | Lower-Lipschitz criterion ⇒ f_*(m\|_K) ≪ m | VALID | — |
| Thm 2 | ψ_*(m\|_{E_fin}) ≪ m for non-rotations | VALID | — |
| Remark 2.5 | Nevanlinna-class φ'; Blaschke products with Σ(1−\|z_n\|)^α < ∞, α < 1/2 | VALID WITH FIXES (claims true, proofs not written) | R2 (recommended) |
| Lemma 3.1 | β(ζ_1) > 1 ⇒ \|φ(z)\| < \|z\| on a polar box | VALID | — |
| Lemma 3.2 | Local Löwner: ψ_*(m\|_{E∩I'}) ≤ C·m | VALID | optional O3 (C can be astronomically large; only finiteness is used) |
| Thm 3 | ψ_*(m\|_{E∩O_>}) ≪ m for every φ | VALID (proof); the phrase "locally bounded density" needs a wording fix | **R4 (required, wording)** |
| Remark 3.3 | O_> = 𝕋 when φ(0) = 0 | VALID WITH FIXES (conclusion true, justification is a non sequitur; not used elsewhere) | **R1 (required)** |
| **Main Theorem (i)** | **λ_0 ≪ m for every non-rotation φ** | **VALID** | — |
| Main Theorem (ii) | λ_k ≪ m | VALID | — |
| Main Theorem (iii) | WAT conjecture | VALID | optional O4 (state the monomial-to-WOT step) |
| Main Theorem (iv) | Shapiro's question | VALID | — |
| Remark 4.1 | Tools used | VALID | — |
| Prop 5.1 | Lacunary rate \|c_n\| ≤ exp(−N_Kτ_K) | VALID | — |
| Ex. 5.1′ | Inner B with singular set 𝕋, β ≡ ∞, explicit rate | VALID | — |
| Prop 5.2 | Σc_nw^n = 1/(1−Θ); Clark measure σ = conj_*λ_0 + (a.c.) | VALID (the identity (b) is classical Lagrange inversion; see §6.3) | — |
| Remark 5.2′ | σ ≪ m ⟺ λ_0 ≪ m | VALID | — |
| Remark 5.3 | φ(0) = 0: λ_0 ≤ ((1+\|φ'(0)\|)/(1−\|φ'(0)\|))m | VALID | — |
| Remark 6.1 | Density bounded uniformly in K for truncated lacunary products | VALID (the annulus 0.8 < \|z\| < 1 is verified numerically) | — |
| §6 numerics | Histograms, Prop 5.1 ratio 0.738, decay | VALID as evidence (reproduced independently) | **R3 (required, wording)** |
| §7 | Checklist; β_rad = β | VALID | — |
| NOTE C1–C4, C6–C9, M1 | Ledger entries mirroring A1–A13 | VALID | — |
| NOTE C5 / constructor A8 and Summary | "with locally bounded density" | VALID WITH FIXES | **R4 (required, wording)** |
| NOTE N1 / constructor A14 | "Bounded densities ... random-zero Blaschke products" | VALID WITH FIXES | **R3 (required, wording)** |

Fix labels: R = required or recommended (§7.1); O = optional (§7.2).

---------------------------------------------------------------------------------------------------------------------------

## 2. Fatal errors

**None found.**

Any counterexample would have to break one of three steps:
- Lemma 2.2: the critical set is null;
- the bi-Lipschitz pieces of Theorem 2;
- Lemma 3.2: subordination on a box.

Each step rests on classical theorems whose hypotheses I checked exactly:
- Lemma 2.2 rests on JC and LP. JC gives genuine nontangential limits of φ and φ' at **every** point of Z, not merely
  a.e.
- Theorem 2 rests on JC at the points of a Lusin–Egorov compact set, plus a lower-Lipschitz criterion.
- Lemma 3.2 rests on Löwner's subordination argument. It needs only V* ≥ 0 on the three sides of the box that lie inside
  𝔻, so no information on φ there is required.

The decomposition E ⊂ E_fin ∪ (E ∩ O_>) is a tautology: β ≤ 1 implies β < ∞, and β = ∞ implies β > 1. "Not a rotation"
enters only through Lemma 2.2, as it must: for rotations Z = 𝕋 and O_> = ∅.

**A short proof of a long-open problem is a red flag, so I looked for a hidden hard step.** I found none. The new
ingredient is the dichotomy by the unrestricted Julia quotient:
- Where J takes values ≤ 1 arbitrarily close to ζ, the angular derivative is finite automatically. This puts ζ in the
  Julia–Carathéodory regime, where Lusin–Privalov excludes the degenerate value β = 1.
- Where J > 1 on a full neighbourhood, φ/z is a holomorphic self-map of a box. There Löwner's lemma works locally, even
  though φ/z has a pole at 0 when φ(0) ≠ 0.

Neither half needs any regularity of φ on 𝕋. Earlier approaches did need it:
- NS used analytic continuation;
- Shayya and Abi-Khuzam used Fourier and measure methods on averages.

---------------------------------------------------------------------------------------------------------------------------

## 3. Detailed checks

### 3.1 §0, cited facts

- **(F1) Fatou.** Standard.
- **(F2) JC.** The statement matches the standard one (Cowen–MacCluer, Thm 2.44). The theorem is stated there with the
  **unrestricted** liminf d = liminf_{z→ζ}(1−|φ(z)|)/(1−|z|). If d < ∞, then:
  - φ has a nontangential limit η with |η| = 1;
  - (η − φ(z))/(ζ − z) → ηζ̄d nontangentially;
  - φ'(z) → ηζ̄d nontangentially.

  So φ'(ζ) = βφ(ζ)ζ̄ and ζφ'(ζ)/φ(ζ) = β, as used.
- **Julia's lemma bound.** β ≥ (1−|φ(0)|)/(1+|φ(0)|) holds pointwise in 𝔻: by Schwarz–Pick,
  1−|φ(z)| ≥ (1−|z|)(1−|φ(0)|)/(1+|z||φ(0)|).
- **(F3) LP.** True as stated, for meromorphic G with angular limit 0 on a set of positive measure. The proof passes to a
  Privalov sawtooth domain over a compact subset where the convergence is uniform. There G has no poles and is bounded,
  and one concludes with the uniqueness theorem for bounded functions after a conformal map. The constructor correctly
  notes (and NOTE §5 repeats) that the theorem fails for radial limits.
- **(F4) Lusin, Egorov.** Applied to Borel functions on a Borel subset of 𝕋, with inner regularity of m to get compact
  sets. Correct.
- **(F5)(a) Carathéodory.** Correct: R is a Jordan domain.
- **(F5)(b) Reflection.** Correct.
  - Reflect F^{−1}: R → 𝔻 across the open arc I in the circle 𝕋 (z ↦ 1/z̄). This extends F^{−1} holomorphically to
    R ∪ I ∪ R*, where R* is the mirror image of R.
  - The extension is injective, since R → 𝔻, R* → ℂ∖𝔻̄ and I → γ bijectively. So (F^{−1})' ≠ 0 on I.
  - Hence F is holomorphic and injective near γ.

  The text says only "Schwarz reflection across 𝕋 on both sides"; fix O1 (optional) spells this out.
- **(F5)(c)** is the Poisson representation of bounded harmonic functions. Correct.
- **(F6)** Riemann–Lebesgue. Correct.

### 3.2 §1: reduction, the contribution of 𝕋∖E, Theorem 1

- **§1.1.** \widehat{φ^n}(n−k) = ∫φ^n ζ̄^{n−k} dm = ∫ψ^n ζ^k dm. This is correct.
  - 𝕋∖E is, up to a null set, the set where the radial limit has modulus < 1. So ∫_{𝕋∖E} ψ^n ζ^k dm → 0 by bounded
    convergence.
  - ∫_E ψ^n ζ^k dm = ∫w^n dλ_k = λ̂_k(−n), with λ̂(j) = ∫w̄^j dλ.
- **Theorem 1.**
  - (i) ⟺ (ii) uses that λ_0 is positive, so λ̂_0(n) is the conjugate of λ̂_0(−n). Correct.
  - (ii) ⇒ (iii): |λ_k|(A) ≤ λ_0(A) because |ζ^k| = 1. Radon–Nikodym gives h_k with |h_k| ≤ 1.
  - Trigonometric polynomials are dense in L¹(λ_0), since λ_0 is a finite Borel measure on 𝕋.
  - |λ̂_k(j) − (pλ_0)^(j)| ≤ ‖h_k − p‖_{L¹(λ_0)}, and (pλ_0)^(j) = Σ_i a_i λ̂_0(j−i).
  - This is the classical band property of Rajchman measures, proved by Rajchman (1928–29) and Milicer-Grużewska (1928);
    see R. Lyons, *Seventy years of Rajchman measures*, J. Fourier Anal. Appl. (1995) 363–377, §2. Correct.
- **Rotations.** λ_0 = δ_ω. Consistent.

### 3.3 Lemma 2.1

- g_j(ζ) = inf over z ∈ Q with |z−ζ| < 1/j of J(z).
  - For fixed z, ζ ↦ [J(z) on the open set {|z−ζ| < 1/j}, +∞ elsewhere] is upper semicontinuous.
  - A countable infimum of upper semicontinuous functions is upper semicontinuous, so each g_j is Borel.
  - g_j ↑ β, so β is Borel.
- E_fin ⊂ E and φ'(ζ) = βφ(ζ)ζ̄ on E_fin follow from JC.
- φ and φ' on E_fin are pointwise limits of continuous functions, hence Borel.
- Correct.

### 3.4 Lemma 2.2 (the critical set is null): the specific questions

- **Is the function meromorphic or holomorphic, with angular limits at the right points?** Yes, at **every** point of Z.
  - φ is not constant: a constant c has |c| < 1, so E = ∅. Hence F = zφ'/φ is meromorphic in 𝔻.
  - At ζ ∈ Z, JC gives φ(z) → φ(ζ) with |φ(ζ)| = 1, and φ'(z) → φ'(ζ) = φ(ζ)ζ̄, nontangentially.
  - So φ has no zeros in Γ_M(ζ) near ζ, and F(z) → ζ·φ(ζ)ζ̄/φ(ζ) = 1 nontangentially.
  - Z = E_fin ∩ {β = 1} is Borel, so m(Z) makes sense.
- **Does JC give angular limits of φ' where β < ∞?** Yes: this is the Carathéodory half of (F2); see §3.1.
- **Simpler route (optional fix O2).** G := zφ' − φ is holomorphic and has angular limit (β(ζ) − 1)φ(ζ) = 0 at every
  ζ ∈ Z. LP for holomorphic functions then gives G ≡ 0. This needs no meromorphic version of LP.
- **Conclusion.** (φ/z)' = G/z² ≡ 0, so φ = cz.
  - |c| = 1 would make φ a rotation, which is excluded.
  - If |c| < 1, then E = ∅, which contradicts m(Z) > 0.

  Correct.
- **Counterexample attempts.**
  - φ = zg gives J_φ = 1 + |z|J_g ≥ 1 + (1−|g(0)|)/(1+|g(0)|) near 𝕋, so β > 1 everywhere.
  - Automorphisms: Z consists of two points, which is null.
  - Singular inner functions with finitely many atoms: {β = 1} is a level set of a nonconstant real-analytic function off
    the atoms, hence null. With infinitely many dense atoms, only LP excludes a fat set.

  Nothing breaks the lemma, and LP forbids it in general.

### 3.5 Lemma 2.3 (Egorov/Lusin uniformity)

- **Measurability.** ω_j(ζ) = sup over 1−1/j ≤ r < 1 of |φ'(rζ) − φ'(ζ)|.
  - The sup may be taken over rational r, because r ↦ φ'(rζ) is continuous. So ω_j is Borel.
  - ω_j is finite, because φ' is bounded on the radius (its radial limit exists).
  - ω_j ↓ 0 on E_fin.
- **Uniformity.** Egorov, Lusin and inner regularity give a compact K with φ|_K, φ'|_K continuous and ω_j → 0 uniformly
  on K. Then Ω(h) ≤ sup_K ω_j for h ≤ 1/j, so Ω(h) → 0. Correct.
- **Geometry.** |ζ−ζ_0| ≤ h ≤ (π/2)|ζ−ζ_0|. For z = (1−h)ζ, |z−ζ_0| ≤ 2h = 2(1−|z|), so z ∈ Γ_3(ζ_0). Correct.
- **(2.1).** JC at ζ_0 gives φ(z) − φ(ζ_0) − φ'(ζ_0)(z−ζ_0) = o(|z−ζ_0|) = o(h). Correct.
- **(2.2).** φ(ζ) − φ(z) − φ'(ζ_0)(ζ−z) = ∫_{1−h}^1 (φ'(rζ) − φ'(ζ_0))ζ dr. This is bounded by
  h(Ω(h) + |φ'(ζ) − φ'(ζ_0)|) = o(h), using continuity of φ' on K. Correct.
- **Sum.** The two error terms add up to φ(ζ) − φ(ζ_0) − φ'(ζ_0)(ζ−ζ_0) = o(h) = o(|ζ−ζ_0|). Correct.

### 3.6 Lemma 2.4

- **K_j is closed.** Correct: take limits in the defining inequality, using continuity of f on K.
- **Lipschitz inverses.** On K_j ∩ J, where J is an arc of chordal diameter < 1/j, the inequality
  |f(ζ) − f(ζ')| ≥ |ζ−ζ'|/j holds because ζ' ∈ K_j and ζ ∈ K. So f is injective there, with a j-Lipschitz inverse g.
  - A Lipschitz map sends null subsets of 𝕋 to null sets.
  - K_j ∩ J ∩ f^{−1}(A) = g(A ∩ f(K_j ∩ J)) is therefore null.
- **Conclusion.** m(K ∩ f^{−1}A) ≤ m(K∖∪_j K_j) = 0. Correct.

### 3.7 Theorem 2

- ψ(ζ) − ψ(ζ_0) = [φ(ζ) − φ(ζ_0)]/ζ − φ(ζ_0)(ζ−ζ_0)/(ζζ_0) = (ζ−ζ_0)φ(ζ_0)(β_0−1)/(ζζ_0) + o(|ζ−ζ_0|). Checked.
- Lemma 2.2 gives β_0 ≠ 1 a.e., so Lemma 2.4 applies with c = |β_0−1|/2.
- Exhaustion by K_i with m(E_fin∖K_i) < 1/i finishes the proof. Correct.
- Theorem 2 needs no regularity of φ on 𝕋 beyond JC at the points of K.

### 3.8 Lemma 3.1: does the unrestricted liminf agree with the JC quantity?

- **Yes.** β in §0 is the unrestricted liminf, which is exactly the quantity in the hypothesis of JC (see §3.1).
- Moreover β_rad = β at every ζ (§7, item 2, checked). If β < ∞, then along the radius
  φ(rζ) = φ(ζ)(1 − β(1−r)) + o(1−r), so J(rζ) → β. If β = ∞, then β_rad ≥ β.
- **Box.** β(ζ_1) > 1 gives ρ with inf{J(z) : |z−ζ_1| < ρ} > 1. This is the definition of liminf; if β = ∞ any bound
  works.
  - For z = rη in the closed box, |z−ζ_1| ≤ (1−r) + |η−ζ_1| ≤ ρ/4 + ρ/4.
  - J(z) > 1 is equivalent to |φ(z)| < |z|.

  Correct.
- **Lower semicontinuity.** β is lower semicontinuous, so O_> is open. This is used only implicitly: Theorem 3 needs
  only a countable subcover, by Lindelöf.

### 3.9 Lemma 3.2 (local Löwner lemma): the specific questions

- **Setup.** R̄ ⊂ {|z| ≥ 7/8}, so ψ = φ/z is holomorphic near R̄ ∩ 𝔻, and |ψ| < 1 on R by Lemma 3.1. Correct.
- **Harmonic-measure subordination.**
  - For continuous f ≥ 0 and u = P[f], U = u∘ψ is harmonic on R with 0 ≤ U ≤ ‖f‖_∞.
  - V = U∘F is bounded and harmonic on 𝔻, so U(z_0) = V(0) = ∫V* dm ≥ ∫_γ V* dm.
  - Only V* ≥ 0 is used on 𝕋∖γ, which is the preimage of the three sides of the box inside 𝔻.

  This is exactly Löwner's argument, localized. Correct.
- **Boundary values.** Let η ∈ γ with ζ = F(η) ∉ N_0, the Fatou-exceptional null set.
  - V(rη) = u(ψ(F(rη))) → u(φ(ζ)/ζ), because F(rη) → ζ nontangentially (next point), φ has a nontangential limit at ζ,
    and u is continuous on 𝔻̄.
  - For ζ ∈ E, φ(ζ)/ζ ∈ 𝕋 and u = f there.
  - F^{−1}(N_0) is null, because F|_γ is a diffeomorphism.

  So V* = f∘ψ∘F a.e. on F^{−1}(E ∩ I). Correct.
- **Tangential approach.** It does not occur. F is conformal at η and maps 𝕋 to 𝕋 near η, sending the inside to the
  inside, so ηF'(η) = |F'(η)|ζ. Hence F(rη) = ζ(1 − κ(1−r)) + O((1−r)²), which is asymptotically radial and lies in
  Γ_2(ζ) for r near 1. Correct.
- **From open to Borel sets.**
  - Continuous f_n ↑ 1_O gives μ_1(O) ≤ μ_2(O) by monotone convergence.
  - For Borel A, μ_1(A) ≤ inf over open O ⊃ A of μ_1(O) ≤ inf over open O ⊃ A of μ_2(O) = μ_2(A), by outer regularity of
    μ_2 = Cm.

  Correct.
- **Comparability with arc length.** |(F^{−1})'| is continuous and nonzero on the compact I' ⊂ I, by the reflection
  argument of (F5)(b). So c = min over I' of |(F^{−1})'| > 0, and the change of variables
  dm(η) = |(F^{−1})'(ζ)| dm(ζ) is valid. Correct.
- **Reflection step.** Correct; see §3.1, (F5)(b).
- **The constant.** C = (1+|ψ(z_0)|)/(c(1−|ψ(z_0)|)) is finite, but it can be astronomically large when I' is far from
  z_0 in the conformal geometry of R.
  - On the annulus analogue, the harmonic-measure density at the far side is ~1e−15 (`code_audit/lowner_sharp.py`).
  - Only finiteness is used, so this is harmless; see optional note O3.
  - On compact subarcs near z_0 the constant is valid with a large margin: the density is at most 0.025–0.037·C(I') in
    the tests.

### 3.10 Theorem 3

- For each ζ_1 ∈ O_>, Lemma 3.1 gives an arc I(ζ_1).
- By Lindelöf, countably many such arcs cover O_>, and each is a countable union of compact subarcs I'_{il}.
- For Borel A with m(A) = 0, m(E ∩ O_> ∩ ψ^{−1}A) ≤ Σ C_{il}·m(A) = 0. The set is Borel because O_> is open and ψ is Borel
  on E. Correct.
- Theorem 3 holds for every φ: for rotations O_> = ∅. It uses neither φ(0) ≠ 0 nor Lemma 2.2.
- **Wording ("the density is locally bounded on each box").** What is proved is local in the **source**:
  ψ_*(m|_{E∩I'}) ≤ C(I')·m for each compact I'.
  - Read in the target variable, the statement "the density of ψ_*(m|_{E∩O_>}) is locally bounded" is false.
  - For an automorphism, O_> is an arc whose endpoints are the two critical points of arg ψ (where β = 1). There the
    push-forward has fold singularities ~|θ − θ_c|^{−1/2}: integrable but unbounded.
  - Fix R4. The blind reconstruction (W4) flags the same point.

### 3.11 Main Theorem: the cover

- **Cover.** E = E_fin ∪ E_∞ and E_∞ ⊂ E ∩ O_>, so λ_0(A) ≤ m(E_fin ∩ ψ^{−1}A) + m(E ∩ O_> ∩ ψ^{−1}A). The overlap is
  harmless (subadditivity).
- **(ii)** |λ_k| ≤ λ_0.
- **(iii)** Use §1.1 and Riemann–Lebesgue. Then ⟨S^{*n}C_φS^n z^α, z^β⟩ = \widehat{φ^{n+α}}(n+β) → 0 for all α, β ≥ 0.
  - The bound ‖S^{*n}C_φS^n‖ ≤ ‖C_φ‖ upgrades this to WOT convergence to 0 by density (NS Remark (a), p. 7).
  - The constructor's "That is" leaves this step implicit; optional fix O4 states it.
- **(iv)** A holomorphic f: 𝔻 → 𝔻̄ is either a self-map of 𝔻 or a unimodular constant. Correct.
- **Verdict:** VALID.

### 3.12 §5 side results

- **Prop 5.1.** All steps checked.
  - (G_k − G_k(0))/2 is a self-map of 𝔻 vanishing at 0, so |G_k(w) − G_k(0)| ≤ 2|w|.
  - Q(z) = q(z^{N_{K+1}}). Only j = 0 survives in the coefficient sum, because n < N_{K+1}.
  - |[z^n]P| ≤ ‖P‖_{H²} ≤ 1, and log x ≤ x − 1.
  - Numerically, the identity c_n = [z^n]P·q(0) holds to 9e−11 relative, and the ratio is 0.7383 (§5).
- **Ex. 5.1′.** Checked.
  - Inner: ∫log|R_K| ≥ log R_K(0) → 0.
  - The zeros accumulate at every point of 𝕋.
  - β ≡ ∞, from 1−|M_s(w)| ≥ (1−s)(1−|w|²)/(2(1+s)) and 1−|z|^{2N} ≥ 2N|z|^{2N−1}(1−|z|). This gives
    β ≥ 2^{k−1}/k² for every k.
  - The rate exp(−n/(2log_2(2n))) follows from τ_K ≥ 1/(K+1).
- **Prop 5.2.**
  - (a) Rouché; every fixed point satisfies |z| ≤ |w|; Schwarz–Pick at an interior fixed point of the non-surjective map
    wφ gives |Θ| < 1.
  - (b) Residue computation.
  - (c) Herglotz with Θ(0) = 0. Positive measures with equal Fourier coefficients for n ≥ 0 are equal. Masses: σ(𝕋) = 1
    and λ_0(𝕋) + ν(𝔻) = m(E) + m(𝕋∖E) = 1.
  - (d) is immediate.
  - All correct. The identity in (b) is a classical form of Lagrange inversion; see §6.3.
- **Remark 5.2′.** σ ≪ m implies conj_*λ_0 ≤ σ ≪ m. Correct.
- **Remark 5.3.** This is Lemma 3.2 with R = 𝔻, F = id and c = 1. Correct; it recovers classical Löwner for φ/z.
- **Remark 6.1.**
  - 4/7 + 8/17 + 16/31 = 1.558 > 1.55. Checked.
  - |G(z)| < |z| on {0.8 < |z| < 1}: max over |z| = 0.8 of |G| is 0.736 < 0.8, then apply the maximum principle to G/z.
  - The boxes, base points z_0 and constants c are independent of K, so the bound is uniform. Correct.

### 3.13 Remarks 2.5, 3.3 and the ledger

- **Remark 3.3, second bullet: a non sequitur.** The claim is "|φ(z)| < |z| on 𝔻∖{0} by Schwarz, so O_> = 𝕋". But the
  pointwise inequality J > 1 does not give liminf J > 1.
  - The conclusion is true: J_φ(z) = 1 + |z|J_g(z) with g = φ/z, and Julia's lemma for g gives
    β_φ ≥ 1 + (1−|φ'(0)|)/(1+|φ'(0)|) > 1.
  - It is not used anywhere: Remark 5.3 proves the φ(0) = 0 case directly.
  - Fix R1.
- **Remark 2.5.** Both claims are true, but the proofs are not written; the constructor says so explicitly, and NOTE C3
  records it.
  - The constant 8 is correct: 1−|B(rζ)|² ≤ Σ_n(1−|b_n(rζ)|²) and |1 − z̄_n rζ| = |ζ − rz_n| ≥ |ζ−z_n|/2 give
    J(rζ) ≤ 8Σ(1−|z_n|²)/|ζ−z_n|².
  - For the α < 1/2 claim: by subadditivity of x^α and ∫|ζ−z|^{−2α} dm ≤ C_α (α < 1/2),
    ∫(Σ_n(1−|z_n|²)/|ζ−z_n|²)^α dm ≤ C_α Σ(1−|z_n|²)^α.
  - Fix R2 (recommended).
- **§6 / A14 / N1.** The "density max/min" values are 512-bin histogram averages.
  - For the lacunary products they agree with the exact densities to ≤ 0.2% (§5).
  - For the random-zero products, the constructor's own §6(2) says the exact density may have integrable fold
    singularities. So "bounded densities" in A14 and NOTE N1 overstates the evidence.
  - Fix R3.

---------------------------------------------------------------------------------------------------------------------------

## 4. Counterexample attempts (each step), all unsuccessful

1. **Rotations** (sanity check). J ≡ 1, β ≡ 1, Z = 𝕋, O_> = ∅. Lemma 2.2's hypothesis fails exactly here, and the theorem
   correctly excludes them; λ_0 = δ_ω.
2. **Making {β = 1} fat** (attack on Lemma 2.2). This would require zφ'/φ → 1 nontangentially on a set of positive measure,
   which LP forbids. Concrete families fail as well:
   - φ = zg: β ≥ 1 + (1−|g(0)|)/(1+|g(0)|);
   - automorphisms: two critical points;
   - finite-atom singular inner functions: real-analytic level sets.
3. **Cantor-staircase collapse on E_fin** (attack on Theorem 2). Collapsing a positive-measure subset onto a null set
   forces a zero relative derivative a.e. on it, i.e. β = 1 a.e. there, which item 2 excludes.
4. **Collapse inside a box** (attack on Lemma 3.2). Subordination forbids it. The numerical negative control shows that the
   test is sensitive to the hypothesis:
   - for an automorphism, where |φ| < |z| fails on part of the annulus, the sharp inequality fails (ratio 1.798);
   - wherever the hypothesis holds, it holds (ratios ≤ 0.82).
5. **β ≡ ∞ on E, singular set 𝕋** (Ex. 5.1′, truncated B_K). Theorem 2 is vacuous here and Theorem 3 does all the work.
   The exact densities are bounded uniformly in K (1.94 → 1.44 for K = 4 → 12), as Remark 6.1 predicts.
6. **E of positive but not full measure, φ(0) ≠ 0, ψ winding infinitely often:** φ = B_K·O_C.
   - E = C, three arcs with m(C) = 0.6658.
   - The exact density of ψ_*(m|_C) is bounded (≤ 1.54).
   - The sharp local Löwner inequality holds (ratio ≤ 0.79).
7. **Singular inner functions with dense atoms and φ(0) ≠ 0.**
   - Atoms at a Kronecker sequence with summable weights: β < ∞ a.e., so Theorem 2 applies; β < 1 on about 12% of 𝕋.
     Numerically c_n decays roughly like n^{−0.6}, up to n = 32768.
   - Weights j^{−2}: by Kurzweil's theorem, β = ∞ a.e. Then O_> has full measure and Theorem 3 applies. No contradiction:
     the boxes may be small and the constants large, but only finiteness is used.
8. **Does the argument prove too much?**
   - It cannot reach rotations (item 1).
   - It gives only absolute continuity, not boundedness, of the density. This is consistent with automorphisms, whose
     densities have integrable fold singularities at the two critical points.
   - It says nothing about the adjoint, so it is consistent with Čučković–Nikpour (adjoint SAT fails).
   - The same proof applied to φ/b, with b a finite Blaschke product, needs the analogous exclusion φ ≠ cb. That is
     consistent: for φ = b the push-forward is δ_1.
9. **Θ inner?** Prop 5.2 and the Main Theorem imply that Θ is never inner, since a Clark measure of an inner function is
   singular. This can be checked independently:
   - If φ(0) ≠ 0 and φ is not an automorphism:
     - |φ| > |z| near 0, and |φ(z)| < |z| somewhere. Otherwise z/φ would be a self-map vanishing at 0, and Schwarz would
       give |φ| ≥ 1.
     - So some e^{iθ}φ has an interior fixed point. It persists under small changes of θ, and Schwarz–Pick gives
       |Θ| < 1 on an arc of 𝕋.
   - If φ is an automorphism:
     - ψ = φ/ζ is real-analytic on 𝕋, with exactly two nondegenerate critical points, where cos(t − arg a) = |a|.
     - So λ_0 = ψ_*m ≪ m directly, and σ = conj_*λ_0 is absolutely continuous.
   - If φ(0) = 0, then Θ(w) = wφ'(0).

   Consistent.

---------------------------------------------------------------------------------------------------------------------------

## 5. Independent numerics (evidence only, not proof)

All scripts are in `code_audit/`, single-threaded (`OMP_NUM_THREADS=1`); outputs are in the matching `*_out.txt` files.
They use methods different from `code_A`:
- exact push-forward densities via the monotone inverse of the continuous lift F(t) = arg ψ(e^{it}), instead of
  histograms;
- harmonic measure of an annulus by its series, P_A(s,θ) = L + 2Σ w_n cos nθ.

**(a) `lowner_sharp.py`, Remark 6.1 and Lemma 3.2.**
- Part A: the annulus {0.8 < |z| < 1} satisfies |G(z)| < |z| (max over |z| = 0.8 of |G| is 0.736).
- Part B: exact densities of ψ_*m for B_K. Newton residual ≤ 9e−10 rad; mass 1.000000.

  | K | deg ψ | exact max | exact min | sharp ratio max ρ_{z0}/P_𝔻(ψ(z0),·) | density of ψ_*(m\|_{I'}) / C(I') |
  |---|-------|-----------|-----------|--------------------------------------|----------------------------------|
  | 4 | 27 | 1.9391 | 0.4701 | 0.8228 | 0.0372 |
  | 6 | 123 | 1.5881 | 0.5687 | 0.8009 | 0.0296 |
  | 8 | 507 | 1.5022 | 0.6155 | 0.7928 | 0.0272 |
  | 10 | 2043 | 1.4629 | 0.6425 | 0.7878 | 0.0260 |
  | 12 | 8187 | 1.4370 | 0.6601 | 0.7845 | 0.0252 |

  - These agree with code_A's 512-bin histograms to ≤ 0.2%. At K = 8 the histogram shows 1.504 against the exact 1.5022.
    A 16× finer θ grid gives the same exact values, and 512-bin averages of the exact density give 1.5022. The 1e−3
    difference is the histogram's equispaced-sample quadrature noise (about 500 preimages per bin).
  - Base points: z0 = s·e^{iα} with s ∈ {0.85, 0.9} and α ∈ {0, 0.7, 2.1, 4.0}, 8 points in all. Each uses the arc
    I' = {|t − α| ≤ π/8}. The table shows the worst case over the 8 points.
- Part C (negative control): φ = (a−z)/(1−az) with a = 0.5, on the annulus r0 = 0.9. The density is a weighted histogram
  with 2^22 samples and 720 bins.
  - max over |z| = r0 of |φ|/|z| is 1.0728 > 1, so the hypothesis fails.
  - At z0 = 0.95e^{i} = 0.513+0.799i the sharp ratio is 1.798 > 1.

  So the test can detect a failure of the hypothesis.

**(b) `lowner_noninner.py`, Lemma 3.2 with E ≠ 𝕋.**
- φ = B_K·O_C, where O_C is outer with |O_C| = 1 on C (three arcs, m(C) = 0.665775) and 1/2 off C. Then φ(0) ≠ 0 and
  |φ| ≤ |B_K| < |z| on the annulus.
- arg ψ winds infinitely often near ∂C, since d/dt arg O_C ~ (log 2/π)/|t − endpoint|.
- Bracketed Newton converges, with residual ≤ 1.1e−5 rad, and the mass of ψ_*(m|_C) equals m(C) to 6 digits.
- Density max: 1.538 (K = 4), 1.260 (K = 6), 1.163 (K = 8).
- Sharp local Löwner ratio, over 4 base points and 3 values of K: max 0.7903 (< 1).

**(c) `genfun_decay.py`, Prop 5.2(b) and decay.**
- For φ = M_{0.6}(z²M_{0.3}(z)) and n ≤ 80: max |[w^n]1/(1−Θ) − c_n| = 4.4e−10, and |Θ| ≤ 0.757 on |w| = 0.95.
- Singular inner S_J with J = 40 atoms at Kronecker points (S(0) = 0.6065; β < 1 on 12.1% of 𝕋): |c_n| = 0.186, 0.0644,
  0.0337, 0.0083, 0.0022, 0.0013 at n = 8, 32, 512, 2048, 16384, 32768. The decay is non-monotone, roughly n^{−0.6}. These
  values certify the infinite product only for n ≤ 1024 (tail bound 1e−3).

**(d) `prop51_check.py`, Prop 5.1.**
- Sampling differs from code_A: N = 2^17, r = 1 − 20/N.
- max |c_n|/bound = 0.7383 for K = 6 and K = 8, matching code_A's 0.738.
- The proof identity c_n = [z^n]P·q(0) holds to ≤ 9e−11 relative.

**What the numerics do not show.** Truncated products are rational, with finitely many preimages, so absolute continuity
for the infinite product cannot be tested directly. The tests check the *inequalities the proof uses*: Lemma 3.2 in sharp
form, the uniformity of Remark 6.1, and the side results. All of them pass.

---------------------------------------------------------------------------------------------------------------------------

## 6. Literature

### 6.1 Has WAT or Shapiro's question been proved or disproved since 2007? No resolution found.

- **Nazarov–Shapiro**, Complex Var. Elliptic Equ. 52 (2007) 193–210 (preprint p. 8). They pose the WAT Conjecture; their
  p. 10 remark says absolute continuity of νψ^{−1} suffices.
- **J. H. Shapiro**, J. Math. Anal. Appl. 333 (2007) 523–529: "it is still not known—this time for ϕ not a rotation—if the
  un-transformed sequence always converges weakly."
- **J. H. Shapiro**, *Composition operators ♥ Toeplitz operators*, Contemp. Math. 525 (2010) 117–139, p. 137: "I conjecture
  that in this result the requirement that ϕ fix the origin can be dropped, i.e., that every composition operator not
  induced by a (non-identity) rotation is weakly asymptotically Toeplitz, with 'weak asymptotic symbol' equal to zero. This
  proble[m], too, appears to be open."
- **J. H. Shapiro**, *Notes on oscillatory integrals* (dated February 9, 2012; author's web page), p. 11: "Open Problem
  [2, page 8]: If ϕ is not a rotation, do the diagonals of [Cϕ] converge to zero?" The notes derive O(n^{−1/2}) for the
  unit singular function by van der Corput.
- **B. Shayya**, *The WAT conjecture on the torus*, Proc. AMS 139 (2011) 3633–3643. The abstract states the conjecture as
  open and proves averaged bounds.
- **F. Abi-Khuzam**, arXiv:1909.06634 (2019), p. 2, verified verbatim from the arXiv text:
  - "At present, it is not known if (1.1) is true, even when k = 0."
  - "This measure, obtained as an application of Herglotz's theorem, is only available when k = 0." This confirms the
    constructor's Remark 1.2.
- **Čučković–Nikpour**, J. Math. Anal. Appl. 408 (2013). The adjoint route is closed.
- **Matache**, Oper. Matrices 9 (2015) 277–303, Thm 4 (citing his earlier work). C_φ*C_φ is always WAT, with symbol
  dm_{φ^{−1}}/dm. This concerns a different operator and implies nothing for C_φ.
- **OpenAlex, checked 2026-12-08.**
  - NS = W2134736558 has 21 citing works (2007–2026). Titles were screened, and the abstracts of the 2017–2026 items were
    checked where available. None claims the conjecture or its k = 0 case.
  - The three 2026 items concern other settings:
    - weighted composition operators on weighted Bergman spaces (abstract: Toeplitz iff multiplication operator);
    - Toeplitzness on Fock spaces (abstract not retrievable; title indicates a different space);
    - asymptotic Toeplitzness of inner (Beurling) projections and Cuntz-algebra words (abstract checked).
  - Shayya 2011 (W2070632935) is cited only by the two Abi-Khuzam papers (W2903788103, W2972452733), which have no citing
    works.
- **Searches with no relevant hit:**
  - the phrases "WAT conjecture" together with solved/proof/counterexample, 2020–2026;
  - "diagonals of the matrix of a composition operator" together with converge;
  - "[z^n]φ^n" / "Maclaurin coefficient of φ^n" together with tends to zero;
  - Löwner lemma or harmonic-measure subordination for φ(z)/z on subdomains;
  - Clark measure together with Rajchman and composition operator.

### 6.2 Is absolute continuity of ψ_*(m|_E) known beyond the classes of NS? Partly known; the general case is new.

- **Known:**
  - m(E) = 0 (trivial);
  - φ(0) = 0 — NS Prop 2.1 proves WAT by weak convergence. Absolute continuity with bounded density is implicit in the
    classical Löwner lemma for φ/z; for inner φ with φ(0) = 0, ψ_*m = P_{ψ(0)}m exactly;
  - φ continuous across an open V with |φ| = 1 on V and |φ| < 1 a.e. off V (NS Prop 2.3, read as in NOTE §3);
  - inner φ with null singular set (NS Cor 2.4).
- **Averaged results** (Shayya, Abi-Khuzam): bounds of order 1/log N and 1/(log N log log N) on Cesàro averages of |c_n|².
  These do not give pointwise decay.
- **Not found anywhere:**
  - absolute continuity on the finite-angular-derivative part (Theorem 2);
  - the local Löwner lemma on {β > 1} (Theorem 3);
  - the general statement (Main Theorem).

### 6.3 Verdicts by claim

| Claim | Literature verdict |
|-------|--------------------|
| Main Theorem (A9/C6), Theorems 2 and 3 (A5, A8), Lemma 2.2 (A3), Lemma 3.2 (A7) | NEW AS FAR AS WE CAN TELL |
| Thm 1 (k = 0 ⇒ all k) | NEW AS FAR AS WE CAN TELL. Elementary: the band property of Rajchman measures is classical (Lyons 1995 survey), and Abi-Khuzam notes that the k = 0 method does not extend. |
| Prop 5.1 / Ex. 5.1′ (rate for lacunary products) | NEW AS FAR AS WE CAN TELL (elementary) |
| Prop 5.2(b), Σ[z^n]φ^n w^n = 1/(1 − wφ'(z(w))) | KNOWN: a classical form of Lagrange inversion, [x^n] ψ(f)/(1 − xR'(f)) = [t^n] ψ(t)R(t)^n with f = xR(f). Take ψ ≡ 1 and R = φ (I. M. Gessel, *Lagrange inversion*, arXiv:1609.05988, formula (2.1.4); analytic version: Whittaker–Watson §7.32). The Clark-measure reading (c), (d) is NEW AS FAR AS WE CAN TELL. |
| Remark 5.3 (φ(0) = 0) | KNOWN in substance (classical Löwner lemma applied to φ/z) |

---------------------------------------------------------------------------------------------------------------------------

## 7. Fixes

### 7.1 Required or recommended (minor and fully specified)

- **R1 (required; Remark 3.3, second bullet).** Replace "|φ(z)| < |z| on all of 𝔻∖{0} by Schwarz, so O_> = 𝕋" with:

  > Write φ = zg with g a holomorphic self-map of 𝔻 (Schwarz). Then 1 − |φ(z)| = (1 − |z|) + |z|(1 − |g(z)|), so
  > J_φ(z) = 1 + |z|J_g(z). Julia's lemma for g gives J_g(z) ≥ (1−|g(0)|)/(1+|g(0)|). Hence
  > β_φ ≥ 1 + (1−|φ'(0)|)/(1+|φ'(0)|) > 1 on 𝕋, and O_> = 𝕋.
- **R2 (recommended; Remark 2.5).** Either tag the two bullets "[remark; not used]", or add these proofs.
  - (i) Nevanlinna class: φ' has finite radial limits a.e. The displayed inequality then bounds the radial liminf of J,
    and β ≤ β_rad.
  - (ii) Blaschke products:
    - 1−|B|² ≤ Σ_n(1−|b_n|²);
    - |1 − z̄_n rζ| = |ζ − rz_n| ≥ |ζ−z_n|/2;
    - together these give β(ζ) ≤ 8Σ_n(1−|z_n|²)/|ζ−z_n|²;
    - for α < 1/2, ∫(Σ_n(1−|z_n|²)/|ζ−z_n|²)^α dm ≤ C_α Σ_n(1−|z_n|²)^α < ∞.
- **R3 (required; §6 table, ledger A14, NOTE N1).** Label "density max/min" as "512-bin histogram averages". In A14 and
  N1, replace "Bounded densities ... random-zero Blaschke products" with:

  > histogram maxima ≈ 2.8–3.6 for random-zero products (bin averages; the exact density may have integrable fold
  > singularities at critical points of arg ψ)

  For the lacunary products, the exact values in §5(a) of this audit may be cited instead.
- **R4 (required, wording; Thm 3, the Summary line for Thm 3, ledger A8, NOTE C5).** Replace "and the density is locally
  bounded on each box" and "with locally bounded density" with:

  > and ψ_*(m|_{E∩I'}) ≤ C(I')·m for every compact subarc I' of the outer side of each box. This bound is local in the
  > source; the density of ψ_*(m|_{E∩O_>}) itself can be unbounded, e.g. near the images of the two critical points of an
  > automorphism.

### 7.2 Optional (presentation only; no effect on validity)

- **O1 ((F5)(b)).** Spell out the reflection: F^{−1} extends to R ∪ I ∪ R* by z ↦ 1/\overline{F^{−1}(1/z̄)}. The extension
  is injective, so (F^{−1})' ≠ 0 on I.
- **O2 ((F3), Lemma 2.2).** Apply LP to the holomorphic G = zφ' − φ, whose angular limit on Z is (β−1)φ(ζ) = 0. Give a
  theorem number for LP from one of the cited books.
- **O3 (Lemma 3.2 / Theorem 3).** Add one sentence: C = C(I') can be astronomically large, and only finiteness is used.
  Any quantitative use, such as the rates or L^p bounds of NOTE O1, must control it.
- **O4 (Main Theorem (iii)).** Add: matrix entries are \widehat{φ^{n+α}}(n+β) (k = α − β), and the bound
  ‖S^{*n}C_φS^n‖ ≤ ‖C_φ‖ gives WOT convergence to 0 (NS Remark (a), p. 7).

---------------------------------------------------------------------------------------------------------------------------

## 8. Residual risk and what remains

- I found no gap after checking every line of §0–§6 against the standard statements of JC, LP, Egorov/Lusin,
  Carathéodory/Schwarz reflection and the Poisson representation. The independent numerics agree with every quantitative
  statement they can test.
- **Remaining risk.** The literature search cannot exclude an unpublished resolution or a counterexample that is not
  indexed. No resolution or counterexample was found in any of the searches of §6.
- **Status against ROLES.md.**
  - `AUDIT.md` records a level-1 blind reconstruction (`blind_reconstruction.md`): W1 VALID, W2 VALID, W3 VALID, W4 VALID
    WITH FIXES (the wording of R4). I read it only after this audit was complete; its independent route agrees with this
    audit at every step.
  - The ROLES.md standard (hostile audit plus blind reconstruction, both VALID) is therefore met once R1, R3 and R4 are
    applied. R2 should be applied as well.
- **Suggested next steps.**
  - Apply R1, R3 and R4 (and R2) in `constructor_A.md` and `NOTE.md`.
  - A write-up can then rely on the verified main chain: the dichotomy β ≤ 1 versus β > 1, Lemma 2.2 via G = zφ' − φ, and
    the local subordination of Lemma 3.2, which is the only step not taken from a textbook.
  - The natural open follow-up is NOTE O1 (rates; L^p bounds for dλ_0/dm). There note O3 applies: the size of C(I') must
    be controlled.
