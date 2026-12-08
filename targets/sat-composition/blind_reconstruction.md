STATUS (2026-12-08 03:54 UTC, blind reconstructor, level 1; COMPLETE): S1 VALID, S2 VALID, S3 VALID, S4 VALID WITH FIXES. As
stated, S4 is false for the rotations z ↦ ωz with ω ≠ 1 when V = 𝕋∖{point}, so they must be excluded. All proofs below are my own.
The numerics (evidence only, including a 32-arc Cantor-like E) agree with the predicted limits, to 4–7 digits in the smooth cases.

# sat-composition — blind reconstruction, level 1

**Read:**
- `blind_statements.md`;
- `NOTE.md` §§1–5 (stopped before §6);
- the verified WAT files `targets/wat-conjecture/constructor_A.md` and `targets/wat-conjecture/AUDIT.md`.

**Not read:**
- this target's `constructor_A.md` and `code_A/`;
- NOTE §6;
- any audit file of this target. A final directory listing, run for the hygiene check, showed their file names; none was opened.
  The Cantor-like test of §5 was designed before that listing;
- the Nazarov–Shapiro preprint itself (only the NOTE quotes).

**Level:** 1 (statements only). The blindness rule forbids comparing with the constructor's written proof; §7 lists the checkpoints for the coordinator.

## Verdicts

| Claim | Verdict | Key idea of my proof |
|---|---|---|
| S1 (limit formula) | **VALID** | Split 𝕋 = O_> ⊔ {β=1} ⊔ {β<1}; the middle set is null (WAT Lemma 2.2). **Forward part:** on a polar box over an arc Ī ⊂ O_>, ψ = φ/z is holomorphic with \|ψ\| < 1, so Cauchy's theorem moves ∫_I ψ^n g·ζk dm onto the inner sides Γ, where \|ψ\|^n → 0 pointwise. Carleson's embedding for arc length on Γ gives ‖P_−(1_Iψ^n g)‖ ≤ C‖ψ^n g‖_{L²(Γ)} → 0. **Backward part:** on Egorov compacta K ⊂ {β ≤ 1−1/N}, J ≤ c' < 1 on a sawtooth region over K, so \|z/φ\| ≤ e^{−(1−c')(1−\|z\|)} there. Cauchy's theorem (homotopy form on truncated piecewise-linear sawtooth curves, then a limit by dominated convergence with the radial maximal function) and Carleson give ‖P_+(1_Kψ^nζ^j)‖ ≤ C_jη_n → 0. |
| S2 (characterization) | **VALID** | S1, plus: the strong limit must be 0 (by WAT, or self-contained: (ψ−1)·A1 = 0 forces φ = id). Julia–Carathéodory: β(ζ) < 1 ⟺ the angular derivative exists with \|φ′(ζ)\| < 1. |
| S3 (inner functions) | **VALID** | S1 with f = 1 and m(E) = 1. Write φ = φ_a∘u with u inner, u(0) = 0. The chain rule for angular derivatives and Schwarz give β_φ ≥ P(a, u(·)), with β_φ = ∞ where β_u = ∞. Since u_*m = m, m(O_>) ≥ m{P(a,·) > 1} = arccos\|a\|/π. Equality for automorphisms by direct computation. |
| S4 (arcs) | **VALID WITH FIXES** | Schwarz reflection makes φ analytic across V with β = \|φ′\| on V; then apply S2. **Fix:** exclude the rotations ω ≠ 1. They satisfy every hypothesis with V = 𝕋∖{1} and \|φ′\| ≡ 1, but are not SAT. **Regularity:** only continuity of φ on 𝔻 ∪ V is used. |

---

## §0. Notation, elementary facts, cited theorems

**Notation.** As in `blind_statements.md`, and in addition:
- s := 1 − |z|, with polar coordinates w(θ, s) := (1−s)e^{iθ}.
- Γ_M(ζ) := {z ∈ 𝔻 : |z − ζ| < M(1 − |z|)} is the Stolz angle (M > 1). "Nontangentially" means within every Γ_M(ζ).
- For an arc J ⊂ 𝕋 of arc length |J| (radians), the Carleson box is S(J) := {rζ : ζ ∈ J, max(0, 1−|J|) ≤ r < 1}.
- k^*(ζ) := sup_{0≤r<1} |k(rζ)| is the radial maximal function.
- B := {ζ ∈ 𝕋 : β(ζ) < 1} and B_N := {β ≤ 1 − 1/N} for N ≥ 2.
- P(a, w) := (1−|a|²)/|w − a|² is the Poisson kernel, and φ_a(w) := (a − w)/(1 − \bar a w).
- ⟨u, v⟩ := ∫ u \bar v dm.

**Elementary facts [proved here].**
- **(E1) Lower semicontinuity.** β is lower semicontinuous, so O_> is open and each B_N is compact. Moreover, for every compact
  C ⊂ O_> there is δ > 0 with J(z) > 1 for all z ∈ 𝔻 with dist(z, C) < δ.
  - Let β(ζ) > c. Pick c'' ∈ (c, β(ζ)) and r > 0 with inf{J(z) : z ∈ 𝔻, |z−ζ| < r} > c''.
  - For ζ' ∈ 𝕋 with |ζ'−ζ| < r/2, the disc B(ζ', r/2) lies in B(ζ, r), so β(ζ') > c'' > c. Thus {β > c} is open for every c.
  - For compact C ⊂ O_>, each ζ ∈ C has r_ζ with J > 1 on B(ζ, r_ζ) ∩ 𝔻. Take a finite subcover by discs B(ζ_i, r_i/2) and put
    δ := min_i r_i/2.
  - If dist(z, C) < δ, pick ζ ∈ C with |z−ζ| < δ and i with |ζ−ζ_i| < r_i/2. Then |z − ζ_i| < r_i, so J(z) > 1.
- **(E2) Partition.** {β < ∞} ⊂ E by (T2) below. Hence B = E ∩ {β < 1} and 𝕋 = O_> ⊔ {β = 1} ⊔ B.
- **(E3) Size of ψ.** |ψ| ≤ 1 a.e. on 𝕋, |ψ| = 1 on E, and |ψ| < 1 a.e. on 𝕋∖E. Hence:
  - ‖1_{𝕋∖E}ψ^n g‖_2 → 0 for g ∈ L², by dominated convergence;
  - ‖1_Aψ^n g‖ ≤ ‖1_A g‖ for every Borel A and every n.
- **(E4) Where J < 1.** If z ∈ 𝔻 and J(z) ≤ c < 1, then |φ(z)| ≥ 1 − c > 0 and |z/φ(z)| ≤ 1 − (1−c)(1−|z|) ≤ e^{−(1−c)(1−|z|)}.
  - With s = 1 − |z|: |φ(z)| ≥ 1 − cs ≥ 1 − c, and (1 − cs)(1 − (1−c)s) = 1 − s + c(1−c)s² ≥ 1 − s = |z|.
- **(E5) Duality.** For h ∈ L²(𝕋):
  - ‖P_+h‖ = sup{|⟨h, k⟩| : k ∈ H², ‖k‖ ≤ 1};
  - ‖P_−h‖ = sup{|∫ hζk dm| : k ∈ H², ‖k‖ ≤ 1}.
  - The first is the Riesz representation for the orthogonal projection P_+.
  - For the second: ∫ hζ^{j+1} dm = ĥ(−j−1), so ∫ hζk dm = Σ_{j≥0} k̂(j)ĥ(−j−1). Its supremum over ‖k‖ ≤ 1 is
    (Σ_{j≥0}|ĥ(−j−1)|²)^{1/2} = ‖P_−h‖.

**Cited theorems (hypotheses stated).**
- **(T1) Fatou; Hardy–Littlewood maximal theorem.** If k ∈ H² (resp. H^∞), the radial limit k(ζ) exists for m-a.e. ζ, and
  ‖k^*‖_2 ≤ C_1‖k‖_2 with C_1 absolute. References: Duren, *Theory of H^p spaces*, Ch. 1; Garnett, *Bounded analytic functions*,
  Ch. I–II.
- **(T2) Julia–Carathéodory.** References: Cowen–MacCluer, *Composition operators on spaces of analytic functions*, Thm 2.44; J. H.
  Shapiro, *Composition operators and classical function theory*, Ch. 4.
  - Statement. Let φ: 𝔻 → 𝔻 be holomorphic, ζ ∈ 𝕋, and β(ζ) the **unrestricted** lim inf of J at ζ. If β(ζ) < ∞, there is η ∈ 𝕋
    such that, as z → ζ nontangentially:
    - φ(z) → η;
    - (φ(z) − η)/(z − ζ) → ηζ̄β(ζ);
    - φ′(z) → ηζ̄β(ζ).
  - The angular derivative is φ′(ζ) := ηζ̄β(ζ), and |φ′(ζ)| = β(ζ).
  - In particular the radial limit φ(ζ) = η is unimodular; this is (E2).

  Consequences [proved here]:
  - **(T2b)** If β(ζ) < ∞, then J(z) → β(ζ) as z → ζ within Γ_M(ζ), for every M > 1.
    - Put u := 1 − ζ̄z, so |u| = |z−ζ| ≤ M(1−|z|) in Γ_M(ζ). By (T2), η̄φ(z) = 1 − βu + o(|u|).
    - Since |1 − v| = 1 − Re v + O(|v|²): |φ(z)| = 1 − β Re u + o(|u|), and |z| = |1 − u| = 1 − Re u + O(|u|²).
    - Hence 1 − |φ(z)| = β(1−|z|) + o(|u|) = β(1−|z|) + o(1−|z|).
  - **(T2c) Converse.** Suppose that for some η ∈ 𝕋 the radial limit L := lim_{r→1}(φ(rζ) − η)/(rζ − ζ) exists and is finite.
    Then β(ζ) ≤ |L| < ∞, φ′(ζ) = L, and |L| = β(ζ).
    - J(rζ) = (1 − |φ(rζ)|)/(1−r) ≤ |φ(rζ) − η|/|rζ − ζ| → |L|, so β(ζ) ≤ |L|.
    - Then (T2) applies. Its η is the radial limit, i.e. ours, and its nontangential limit of the quotient equals the radial
      one, L.
  - **(T2d) Chain rule.** Let u: 𝔻 → 𝔻 be holomorphic with β_u(ζ) < ∞, and let F be an automorphism of 𝔻. Then
    β_{F∘u}(ζ) = |F′(u(ζ))|·β_u(ζ).
    - As z → ζ nontangentially, u(z) → u(ζ) ∈ 𝕋 and (F(u(z)) − F(u(ζ)))/(z − ζ) = D(u(z))·(u(z) − u(ζ))/(z − ζ).
    - Here D(w) := (F(w) − F(u(ζ)))/(w − u(ζ)), with D(u(ζ)) := F′(u(ζ)), is continuous near u(ζ).
    - So along the radius the quotient tends to F′(u(ζ))u′(ζ). Apply (T2c) with η = F(u(ζ)) ∈ 𝕋.
- **(T3) Carleson embedding.** References: Duren, Thm 9.3; Garnett, *Bounded analytic functions* (Carleson's theorem). If ν is a positive Borel measure on 𝔻 with
  ν(S(J)) ≤ A|J| for all arcs J, then ∫_𝔻 |k|² dν ≤ C_0A‖k‖²_2 for all k ∈ H², with C_0 absolute.
- **(T4) Cauchy's theorem, used only in two regular forms.**
  - (T4a) If U ⊂ ℂ is open and simply connected, f is holomorphic on U, and γ is a closed piecewise C¹ curve in U, then
    ∮_γ f dz = 0.
  - (T4b) Homotopy form (Stein–Shakarchi, *Complex analysis*, Ch. 3, Thm 5.1). Let U be open and f holomorphic on U. Let γ_0, γ_1
    be piecewise C¹ curves in U with common endpoints, homotopic in U through piecewise C¹ curves H(t, ·) with the same endpoints
    and H jointly continuous. Then ∫_{γ_0} f = ∫_{γ_1} f.
  - Cauchy's theorem is never applied to a non-smooth region or to a curve touching 𝕋. The sawtooth boundary and the boundary
    pieces on 𝕋 appear only after a limit, justified by dominated convergence with (T1).
- **(T5) Egorov plus inner regularity.** Let X ⊂ 𝕋 be Borel and f_j: X → [0, ∞) Borel with f_j → 0 pointwise on X. Then for every
  ε > 0 there is a compact K ⊂ X with m(X∖K) < ε and f_j → 0 uniformly on K. Lusin's theorem is not needed: the compact level
  sets B_N replace continuity of β.
- **(T6) Littlewood subordination; invariance of m (harmonic-measure identity u_*m = P(u(0),·)m).**
  - C_φ is bounded on H² for every φ.
  - If u is inner and u(0) = 0, then m(u^{−1}(A)) = m(A) for every Borel A ⊂ 𝕋 (u is the a.e.-defined boundary map).
  - Proof of the second claim: for h ∈ C(𝕋), P[h] is continuous on 𝔻̄. So P[h]∘u is bounded harmonic with radial limits h∘u
    a.e., and ∫ h∘u dm = P[h](u(0)) = ∫ h dm. The finite Borel measures u_*m and m agree on C(𝕋), hence on Borel sets.
- **(T7) Schwarz reflection across the circle.** Let V ⊂ 𝕋 be an open arc, and f holomorphic on 𝔻, continuous on 𝔻 ∪ V, with
  |f| = 1 on V. Then f extends holomorphically to an open set containing 𝔻 ∪ V, by f(z) := 1/\overline{f(1/\bar z)} outside.
  Reference: e.g. Rudin, *Real and complex analysis*, Thm 11.14, after a Cayley transform and a local logarithm.
- **(T8) Uniqueness.** If f ∈ H^∞ and f ≢ 0, then log|f| ∈ L¹(𝕋), so f cannot have radial limit 0 on a set of positive measure
  (Duren, Thm 2.2).
- **From the verified WAT work** (`targets/wat-conjecture/`, VERIFIED in its `AUDIT.md`):
  - (W1) Lemma 2.2: if φ is not a rotation, then m({β = 1}) = 0. Note {β = 1} ⊂ E_fin.
  - (W2) Main Theorem (iii): if φ is not a rotation, then \widehat{φ^n}(n − k) → 0 for every k ∈ ℤ.

---

## §1. S1 — the limit formula [VALID]

**Theorem S1.** Let φ be not a rotation and g ∈ H². Then ‖P_+(ψ^n g) − 1_{E∩O_>}ψ^n g‖_2 → 0. Hence
‖P_+(ψ^n g)‖² → ∫_{E∩O_>}|g|² dm, and ‖T_nf‖² → ∫_{E∩O_>}|f∘φ|² dm for every f ∈ H².

### 1.1 Reduction

By (E2) and (W1), ψ^n g = 1_{O_>}ψ^n g + 1_Bψ^n g a.e. Since P_+ = I − P_−,

  P_+(ψ^n g) − 1_{E∩O_>}ψ^n g = −P_−(1_{O_>}ψ^n g) + 1_{O_>∖E}ψ^n g + P_+(1_Bψ^n g).

The middle term tends to 0 by (E3). So Theorem S1 follows from two propositions:
- **Proposition A (forward part).** For every holomorphic φ: 𝔻 → 𝔻 and g ∈ H², ‖P_−(1_{O_>}ψ^n g)‖ → 0.
- **Proposition B (backward part).** For every holomorphic φ: 𝔻 → 𝔻 and g ∈ H², ‖P_+(1_Bψ^n g)‖ → 0.

The "hence" part:
- |‖P_+(ψ^n g)‖ − ‖1_{E∩O_>}ψ^n g‖| → 0, and ‖1_{E∩O_>}ψ^n g‖² = ∫_{E∩O_>}|g|² dm by (E3).
- For f ∈ H², g := f∘φ ∈ H² by (T6), and T_nf = S^{*n}(φ^n g) = P_+(ζ̄^nφ^n g) = P_+(ψ^n g).

The hypothesis "φ is not a rotation" enters only through (W1).

### 1.2 Proposition A: boxes where β > 1

**Lemma A1.** Let I = {e^{iθ} : θ_1 < θ < θ_2} with 0 < θ_2 − θ_1 < π and Ī ⊂ O_>. There are a curve
Γ ⊂ 𝔻 ∪ {e^{iθ_1}, e^{iθ_2}} and a constant C_Γ such that for all n ≥ 0 and g ∈ H²

  ‖P_−(1_Iψ^n g)‖ ≤ C_Γ (∫_Γ |ψ|^{2n}|g|² |dw|)^{1/2},

and the right side tends to 0 as n → ∞.

*Proof.*
- **The box.**
  - By (E1), choose δ ∈ (0, 1/2) with J(z) > 1 for every z ∈ 𝔻 with dist(z, Ī) ≤ δ.
  - Let R := {re^{iθ} : θ_1 < θ < θ_2, 1−δ < r < 1}. Every point of R̄ ∩ 𝔻 is within δ of Ī, so |φ(z)| < |z| there.
  - Hence ψ(z) := φ(z)/z, holomorphic on 𝔻∖{0}, satisfies |ψ| < 1 on R̄ ∩ 𝔻. Its radial limits equal the boundary function ζ̄φ
    wherever φ has a radial limit.
- **The inner sides.**
  - Γ := ∂R ∖ I consists of the radial segments {re^{iθ_j} : 1−δ ≤ r ≤ 1}, j = 1, 2, and the arc
    {(1−δ)e^{iθ} : θ_1 ≤ θ ≤ θ_2}.
  - Arc length ν_Γ on Γ satisfies ν_Γ(S(J)) ≤ 3|J|: each radial segment meets S(J) in a segment of length ≤ |J|, and the arc meets
    it in an arc of length ≤ |J|.
  - By (T3), ∫_Γ|k|²|dw| ≤ 3C_0‖k‖² for every k ∈ H².
- **Cauchy on truncated boxes.**
  - Fix k ∈ H² and put F := ψ^n gk, holomorphic on 𝔻∖{0}.
  - For t ∈ (1−δ, 1) let R_t := {re^{iθ} : θ_1 < θ < θ_2, 1−δ < r < t}.
  - R̄_t lies in the simply connected open set {re^{iθ} : θ_1 − ε_0 < θ < θ_2 + ε_0, 1−2δ < r < 1}, which avoids 0. Here ε_0 > 0
    is small, so the angular width stays below 2π.
  - By (T4a), ∮_{∂R_t}F dw = 0, that is,

      ∫_{θ_1}^{θ_2} F(te^{iθ}) ite^{iθ} dθ = ∫_{Γ_t} F dw,

    where Γ_t is the part of Γ in {|w| ≤ t}, suitably oriented.
- **The limit t → 1.**
  - Left side: F(te^{iθ}) → (ψ^n gk)(e^{iθ}) for a.e. θ (T1). The integrand is dominated by g^*k^*(e^{iθ}) ∈ L¹, since |ψ| ≤ 1 on
    R and by (T1) and Cauchy–Schwarz.
  - Right side: ∫_Γ|F||dw| ≤ ‖g‖_{L²(Γ)}‖k‖_{L²(Γ)} < ∞ by Carleson, so ∫_{Γ_t} → ∫_Γ.
  - Hence ∫_I ψ^n gk dζ = ∫_Γ F dw.
- **The estimate.** Since dm = dζ/(2πiζ) on 𝕋,

    |∫ 1_Iψ^n g·ζk dm| = (1/2π)|∫_I ψ^n gk dζ| ≤ (1/2π)∫_Γ |ψ|^n|g||k| |dw| ≤ ((3C_0)^{1/2}/2π)·‖ψ^n g‖_{L²(Γ)}·‖k‖.

  By (E5), ‖P_−(1_Iψ^n g)‖ ≤ C_Γ‖ψ^n g‖_{L²(Γ)} with C_Γ := (3C_0)^{1/2}/(2π), independent of n.
- **The decay.** |ψ| < 1 at every point of Γ ∩ 𝔻, the set Γ ∖ 𝔻 consists of two points (ν_Γ-null), and |g|² ∈ L¹(ν_Γ). By
  dominated convergence, ∫_Γ|ψ|^{2n}|g|²|dw| → 0. ∎

*Proof of Proposition A.*
- If O_> = ∅ there is nothing to prove.
- Otherwise O_> is open (E1), hence a countable disjoint union of open arcs, or all of 𝕋. Each such arc is an increasing union of
  finite unions of closed subarcs of length < π.
- Given ε > 0, monotone convergence gives finitely many disjoint open arcs I_1, …, I_M of length < π with Ī_j ⊂ O_> and
  ∫_{O_>∖∪I_j}|g|² dm < ε².
- By ‖P_−h‖ ≤ ‖h‖ and (E3),

    ‖P_−(1_{O_>}ψ^n g)‖ ≤ Σ_j ‖P_−(1_{I_j}ψ^n g)‖ + ε.

- Lemma A1 then gives limsup_n ‖P_−(1_{O_>}ψ^n g)‖ ≤ ε. ∎

### 1.3 Proposition B: sawtooth regions where β < 1

**Lemma B1 (uniform Stolz control).** For ζ_0 ∈ 𝕋 and h > 0 let U(ζ_0, h) := Γ_3(ζ_0) ∩ {|z − ζ_0| < h}, which is nonempty and
open. For ζ_0 ∈ B put ω_h(ζ_0) := sup{|J(z) − β(ζ_0)| : z ∈ U(ζ_0, h)}. Then ω_h is Borel on B, and ω_h(ζ_0) ↓ 0 as h ↓ 0 for
each ζ_0 ∈ B.

*Proof.*
- ω_h is monotone in h, and its limit is 0 by (T2b), because B ⊂ {β < ∞}.
- Borel measurability:
  - Let Q ⊂ 𝔻 be countable and dense. Since U(ζ_0, h) is open and J is continuous,
    ω_h(ζ_0) = sup_{q∈Q} 1[q ∈ U(ζ_0,h)]·|J(q) − β(ζ_0)|.
  - For fixed q, {ζ_0 : q ∈ U(ζ_0, h)} = {ζ_0 : |q − ζ_0| < min(h, 3(1−|q|))} is open, and β is Borel (E1).
  - A countable supremum of Borel functions is Borel. ∎

**Lemma B2 (Egorov compacta).** Let N ≥ 2 and ε > 0. There are:
- a compact K ⊂ B_N with m(B_N∖K) < ε;
- a number h_0 ∈ (0, 1/4];
- an open arc of length ℓ > 0 disjoint from K;

such that J(z) < c' := 1 − 1/(2N) for every ζ_0 ∈ K and every z ∈ U(ζ_0, h_0).

*Proof.*
- B_N is compact (E1) and contained in B.
- Apply (T5) to ω_{1/j} → 0 on B_N. This gives a compact K_1 ⊂ B_N with m(B_N∖K_1) < ε/2 on which ω_{1/j} → 0 uniformly.
- Choose j ≥ 4 with ω_{1/j} < 1/(2N) on K_1, and put h_0 := 1/j.
- For ζ_0 ∈ K_1 and z ∈ U(ζ_0, h_0): J(z) < β(ζ_0) + 1/(2N) ≤ 1 − 1/(2N).
- Remove from K_1 an open arc of measure < ε/2; what remains is K. ∎

**Lemma B3 (the sawtooth estimate).** Let K, c', h_0, ℓ be as in Lemma B2 with K ≠ ∅, and let j ≥ 0 be an integer. There are
C_j < ∞ and a sequence η_n → 0 (not depending on j) such that for all n ≥ 0

  ‖P_+(1_Kψ^nζ^j)‖ ≤ C_jη_n.

*Proof.*
- **The sawtooth region.** Fix τ with 0 < τ < min(ℓ/2, h_0/2). Let d(θ) be the arc distance from e^{iθ} to K; it is
  1-Lipschitz and vanishes exactly on K. Put

    Ω̃ := {(1−s)e^{iθ} : 0 < s ≤ τ, d(θ) ≤ s}.

- **J < c' on Ω̃.**
  - Given z = (1−s)e^{iθ} ∈ Ω̃, pick ζ_0 = e^{iθ_0} ∈ K with |θ − θ_0| = d(θ) ≤ s.
  - Then |z − ζ_0| ≤ s + d(θ) ≤ 2s < 3(1−|z|), and |z − ζ_0| ≤ 2τ < h_0. So z ∈ U(ζ_0, h_0) and J(z) < c'.
  - By (E4), on Ω̃ we have φ ≠ 0, |z| ≥ 1 − τ > 0, and |z/φ(z)| ≤ e^{−(1−c')(1−|z|)} < 1.
  - So Ω̃ ⊂ U_φ := {z ∈ 𝔻∖{0} : φ(z) ≠ 0}, an open set.
- **Combinatorics of the sawtooth.**
  - {θ : d(θ) < τ} is open. It is not the whole circle, because the midpoint of the omitted arc has d ≥ ℓ/2 > τ.
  - Each component of {d < τ} contains a point θ_0 ∈ K, and with it the interval (θ_0 − τ, θ_0 + τ). So there are finitely many
    components (α_i, β_i), i = 1, …, p, with d(α_i) = d(β_i) = τ, d < τ inside, and K ⊂ ∪_i(α_i, β_i).
  - On each gap (complementary open arc) of K with endpoints θ' < θ'', d(θ) = min(θ − θ', θ'' − θ).
  - For 0 < ε < τ put a_ε := max(d, ε). Then a_ε ≡ ε on {d ≤ ε}, which contains the ε-neighbourhood of K and every gap of length
    ≤ 2ε.
  - Only finitely many gaps are longer than 2ε, and on each of them a_ε is piecewise linear with at most four pieces.
  - Hence a_ε is piecewise linear with finitely many pieces and |a_ε'| ≤ 1. Also a_ε ≤ τ on [α_i, β_i],
    a_ε(α_i) = a_ε(β_i) = τ, and a_ε ≡ ε near every point of K.
- **Curves and homotopy.** For θ ∈ [α_i, β_i] put

    γ^ε_i(θ) := (1 − a_ε(θ))e^{iθ},   σ_i(θ) := (1−τ)e^{iθ},   H(t, θ) := (1 − [(1−t)a_ε(θ) + tτ])e^{iθ}.

  - Both curves are piecewise C¹ with the same endpoints (1−τ)e^{iα_i} and (1−τ)e^{iβ_i}.
  - H is continuous, fixes the endpoints, and each H(t, ·) is piecewise C¹.
  - The point H(t, θ) has s ∈ [max(d(θ), ε), τ], so it lies in Ω̃ ⊂ U_φ.
- **Cauchy.** Fix k ∈ H² and put F(z) := (z/φ(z))^n z^{−j−1}k(z), holomorphic on U_φ. By (T4b),
  ∫_{γ^ε_i}F dw = ∫_{σ_i}F dw.
- **The limit ε → 0.** Write ∫_{γ^ε_i}F dw = ∫_{α_i}^{β_i} F(γ^ε_i(θ))(γ^ε_i)'(θ) dθ, where (γ^ε_i)' = (−a_ε' + i(1−a_ε))e^{iθ}
  a.e. and |(γ^ε_i)'| ≤ 2.
  - For θ ∈ K: γ^ε_i(θ) = (1−ε)e^{iθ} and (γ^ε_i)'(θ) = i(1−ε)e^{iθ}. As ε → 0 the integrand tends to F^*(e^{iθ})ie^{iθ} for a.e.
    θ ∈ K, where F^*(ζ) := (ζ/φ(ζ))^nζ^{−j−1}k(ζ). This uses the radial limits φ(rζ) → φ(ζ) ∈ 𝕋 (since K ⊂ E) and
    k(rζ) → k(ζ) a.e. (T1).
  - For θ ∈ [α_i, β_i] ∖ K: d(θ) > 0, and for ε < d(θ) we have a_ε = d near θ. So the integrand equals
    F(γ^0_i(θ))(γ^0_i)'(θ), with γ^0_i(θ) := (1 − d(θ))e^{iθ}, at every θ where d is differentiable (all but countably many).
  - Domination: γ^ε_i(θ) ∈ Ω̃ lies on the radius through e^{iθ}, so |F(γ^ε_i(θ))(γ^ε_i)'(θ)| ≤ 2(1−τ)^{−j−1}k^*(e^{iθ}), which
    is in L¹ by (T1).
  - By dominated convergence,

      ∫_{K∩[α_i,β_i]} F^*(ζ) dζ = ∫_{σ_i} F dw − ∫_{L_i} F dw,

    where L_i is γ^0_i restricted to {θ ∈ [α_i, β_i] : d(θ) > 0}.
- **The estimate.**
  - Let Λ := ∪_i(σ_i ∪ L_i) ⊂ Ω̃ with its arc-length measure ν_Λ. Then ν_Λ(S(J)) ≤ (1+√2)|J|: the graph part over J has length
    ≤ ∫_J|(γ^0)'|dθ ≤ √2|J|, and the circle of radius 1−τ meets S(J) in length ≤ |J|.
  - Summing over i and using Cauchy–Schwarz and (T3),

      |∫_K F^* dζ| ≤ ∫_Λ |F||dw| ≤ (1−τ)^{−j−1}·η_n·(3C_0)^{1/2}‖k‖,   η_n := (∫_Λ |w/φ(w)|^{2n}|dw|)^{1/2}.

  - Since |w/φ(w)| < 1 at every point of Λ ⊂ Ω̃ and ν_Λ(Λ) < ∞, bounded convergence gives η_n → 0.
- **Back to ψ.**
  - On K, |φ| = 1, so ζ/φ(ζ) = \overline{ψ(ζ)}.
  - With dζ = 2πiζ dm: ∫_K F^* dζ = 2πi∫_K \overline{ψ^nζ^j} k dm = 2πi·\overline{⟨1_Kψ^nζ^j, k⟩}.
  - So |⟨1_Kψ^nζ^j, k⟩| ≤ C_jη_n‖k‖ with C_j := (3C_0)^{1/2}(1−τ)^{−j−1}/(2π), and (E5) gives the lemma. ∎

*Proof of Proposition B.*
- Let ε > 0. Since B_N ↑ B, choose N with ∫_{B∖B_N}|g|² dm < ε².
- By Lemma B2 and the absolute continuity of ∫|g|² dm, choose K ⊂ B_N with ∫_{B_N∖K}|g|² dm < ε².
- Choose a polynomial p with ‖g − p‖ < ε.
- By (E3) and ‖P_+h‖ ≤ ‖h‖,

    ‖P_+(1_Bψ^n g)‖ ≤ Σ_j |p̂(j)|·‖P_+(1_Kψ^nζ^j)‖ + ‖g − p‖ + ‖1_{B∖K}g‖ ≤ Σ_j |p̂(j)|C_jη_n + ε + √2ε.

- The finite sum tends to 0 by Lemma B3, so limsup_n ‖P_+(1_Bψ^n g)‖ ≤ 3ε. ∎

This completes the proof of Theorem S1. ∎

### 1.4 Remarks on S1

- **Uniformity in n.** The constants C_Γ and C_j do not depend on n. The approximation errors are uniform in n because |ψ| ≤ 1.
- **The two mechanisms.**
  - In Lemma A1 a full box exists because β is the **unrestricted** lim inf (E1): J > 1 on a whole neighbourhood of Ī. There ψ = φ/z
    is a bounded holomorphic function adjacent to I, so the mass of ψ^n g on I stays in H².
  - On B only Stolz control is available (T2b). This is why Egorov compacta and sawtooth regions are needed, with z/φ in place of
    φ/z; there the mass of ψ^n g leaves H².
- **Radial versus unrestricted lim inf.** By (T2b), β_rad(ζ) := liminf_{r→1}J(rζ) equals β(ζ) at every ζ ∈ 𝕋. If β(ζ) < ∞ then
  J(rζ) → β(ζ); if β(ζ) = ∞ then β_rad(ζ) ≥ β(ζ) = ∞. So O_>, B and {β = 1} are the same sets for either definition. The proof,
  however, uses the unrestricted form: the lower semicontinuity (E1) behind the openness of O_> and the full box of Lemma A1.
- **Rotations.** For φ = ωz: β ≡ 1, O_> = B = ∅, and ‖P_+(ω^n g)‖ = ‖g‖. So S1 fails, and the exclusion is necessary.
  Propositions A and B hold for every φ.
- **φ(0) = 0 (consistency with the known answer).**
  - By Schwarz, φ = zh with h a self-map of 𝔻, and J(z) = 1 + |z|J_h(z).
  - So β ≥ 1 + β_h > 1 everywhere, by Julia's lemma for h (|h(0)| < 1 for non-rotations). Hence O_> = 𝕋 and B = ∅.
  - S1 then says ‖T_nf‖² → ∫_E|f∘φ|² dm. This matches the direct computation: ψ = h ∈ H^∞, P_+(ψ^n g) = h^n g, and
    ∫|h|^{2n}|g|² → ∫_E|g|². It is the computation behind NS Prop 3.2.
- **Null sets.** The ones used are the Fatou exceptional sets of φ, g, k; the set {β = 1} (W1); arc endpoints; and the countably
  many points where d is not differentiable. Each is m-null or ν-null where it is used.
- **Rate.** None is claimed. For automorphisms, the numerics (§5) show ‖P_−(1_{O_>}ψ^n)‖² and ‖P_+(1_Bψ^n)‖² both of order n^{−1/2},
  coming from the stationary points {β = 1}.

---

## §2. S2 — the characterization [VALID]

**Theorem S2.** For φ ≠ id the following are equivalent:
- (i) C_φ is SAT;
- (ii) m(E ∩ {β ≥ 1}) = 0;
- (iii) for a.e. ζ ∈ E, φ has an angular derivative at ζ with |φ′(ζ)| < 1. "Angular derivative" means a finite nontangential
  limit of (φ(z) − η)/(z − ζ) for some η ∈ 𝕋.

*Proof.*
- **(ii) ⟺ (iii).** By (T2) and (T2c), for ζ ∈ E the angular derivative exists iff β(ζ) < ∞, and then |φ′(ζ)| = β(ζ). So
  (iii) fails exactly on E ∩ {β ≥ 1}. By (T2c), requiring only the radial limit of the difference quotient gives the same set.
- **Rotations ω ≠ 1.** E = 𝕋 and β ≡ 1, so (ii) fails. T_n = ω^nI does not converge strongly, so (i) fails too.
- **Non-rotations, (ii) ⟹ (i).** Here m(E ∩ O_>) = 0, so S1 gives ‖T_nf‖ → 0 for every f ∈ H².
- **Non-rotations, (i) ⟹ (ii).** Suppose T_n → A strongly. Two independent arguments give m(E ∩ O_>) = 0.
  - (a) Via (W2): ⟨T_nz^p, z^q⟩ = \widehat{φ^{n+p}}((n+p) − (p−q)) → 0 and ‖T_n‖ ≤ ‖C_φ‖. So T_n → 0 weakly, A = 0, and S1
    with f = 1 gives m(E ∩ O_>) = lim‖T_n1‖² = 0.
  - (b) Self-contained:
    - By S1 with g = 1, u_n := 1_{E∩O_>}ψ^n satisfies u_n → A1 in L².
    - Since u_{n+1} = ψu_n → ψ·A1, we get (ψ − 1)·A1 = 0 a.e.
    - Since |u_n| = 1_{E∩O_>}, we get |A1| = 1_{E∩O_>} a.e.
    - Hence φ(ζ) = ζ for a.e. ζ ∈ E ∩ O_>. If m(E ∩ O_>) > 0, (T8) applied to φ − z gives φ = id, a contradiction.
  - Finally, (W1) gives m(E ∩ {β ≥ 1}) = m(E ∩ O_>) = 0. ∎

*Remarks.*
- φ = id is SAT (A = I) but violates (ii), so the hypothesis φ ≠ id is needed.
- **φ(0) = 0.** β ≥ 1 on 𝕋, so (ii) ⟺ m(E) = 0, exactly as in NS Props 3.1–3.2.
- **General a = φ(0).** Julia's lemma gives β ≥ (1−|a|)/(1+|a|). So (ii) together with m(E) > 0 forces a ≠ 0 (compare NS Remark
  (a)).
- **NS Thm 3.4.** Under its hypotheses, β = |φ′| ≤ sup_𝔻|φ′| < 1 on int J and m(E∖J) = 0, so (ii) holds.

---

## §3. S3 — inner functions [VALID]

**Theorem S3.** Let φ be inner and not a rotation, and a := φ(0). Then lim_n‖T_n1‖² = m(O_>) ≥ arccos(|a|)/π, with equality when φ
is a disc automorphism.

*Proof.*
1. **The limit.** m(E) = 1, so S1 with f = 1 gives lim‖T_n1‖² = m(E ∩ O_>) = m(O_>).
2. **The case a = 0.** O_> = 𝕋 (§1.4), so m(O_>) = 1 ≥ 1/2 = arccos(0)/π. Automorphisms fixing 0 are rotations, so the equality
   clause does not arise here.
3. **The case a ≠ 0: lower bound.**
   - φ_a is an involutive automorphism with φ_a(0) = a and φ_a(a) = 0, and |φ_a'(w)| = P(a, w) for w ∈ 𝕋.
   - u := φ_a∘φ is inner with u(0) = 0, and φ = φ_a∘u.
   - By Schwarz, |u(z)| ≤ |z|, so J_u ≥ 1 and β_u ≥ 1 on 𝕋.
   - Let ζ be a point where u has a radial limit u(ζ) ∈ 𝕋 (a.e. ζ) with P(a, u(ζ)) > 1.
     - If β_u(ζ) < ∞, (T2d) gives β_φ(ζ) = P(a, u(ζ))β_u(ζ) ≥ P(a, u(ζ)) > 1.
     - If β_u(ζ) = ∞: 1 − |φ_a(w)|² = (1−|a|²)(1−|w|²)/|1−\bar a w|² ≥ c_a(1−|w|²) with c_a := (1−|a|)/(1+|a|), and
       1−x ≤ 1−x² ≤ 2(1−x) on [0,1]. So J_φ ≥ (c_a/2)J_u, and β_φ(ζ) = ∞.
   - Hence O_> ⊃ u^{−1}(A_a) up to a null set, where A_a := {w ∈ 𝕋 : P(a, w) > 1}.
   - Write a = |a|e^{iα}. Then P(a, e^{it}) > 1 ⟺ cos(t−α) > |a|, so A_a is an open arc of normalized length arccos(|a|)/π.
   - By (T6), m(u^{−1}(A_a)) = m(A_a), so m(O_>) ≥ arccos(|a|)/π.
4. **Automorphisms.**
   - φ = λφ_b with |λ| = 1, b ≠ 0 and |b| = |a|.
   - φ is analytic across 𝕋 with |φ′| = P(b, ·), and β = |φ′| on 𝕋 by (T2c).
   - So O_> = {P(b, ·) > 1}, which has measure arccos(|a|)/π. This is also step 3 with u a rotation. ∎

*Remarks.*
- S3 contains NS Thm 3.3. Rotations ≠ id are not SAT, and every other inner φ has lim‖T_n1‖² ≥ arccos|a|/π > 0.
- For automorphisms with |a| → 0 the limit tends to 1/2, while ‖T_n1‖ = 1 for rotations. The formula is discontinuous at rotations,
  consistent with their exclusion.
- The inequality can be strict. For a double zero at r ∈ (0,1), β = 2P(r, ·), and m(O_>) = arccos(max{−1, (3r²−1)/(2r)})/π.
  This exceeds arccos(r²)/π, because (3r²−1)/(2r) < r² ⟺ (r−1)²(2r+1) > 0.

---

## §4. S4 — arcs [VALID WITH FIXES]

**Hypotheses (H).**
- V ⊂ 𝕋 is an open arc;
- φ is holomorphic on 𝔻 and continuous on 𝔻 ∪ V;
- |φ| = 1 on V;
- |φ| < 1 a.e. on 𝕋∖V.

**Counterexample to S4 as stated.** Take φ(z) = ωz with ω ∈ 𝕋∖{1}, and V = 𝕋∖{1}, which is an open arc.
- (H) holds: 𝕋∖V is a single point, so "|φ| < 1 a.e. off V" is vacuous.
- |φ′| ≡ 1 ≤ 1 on V.
- But T_n = ω^nI does not converge, so C_φ is not SAT.
- The same happens with V = 𝕋, if 𝕋 counts as an open arc.
- If "open arc" is read as an arc with m(𝕋∖V) > 0, then rotations violate (H) and S4 holds as stated.

**Theorem S4 (corrected).** Assume (H).
- (a) If φ is not a rotation, the following are equivalent:
  - C_φ is SAT;
  - |φ′| ≤ 1 a.e. on V;
  - |φ′| ≤ 1 at every point of V;
  - |φ′| < 1 a.e. on V.
- (b) If φ = id, then C_φ is SAT and |φ′| ≡ 1, so "SAT ⟺ |φ′| ≤ 1 a.e. on V" holds.
- (c) If φ = ωz with ω ≠ 1 (possible only when m(𝕋∖V) = 0), then C_φ is not SAT although |φ′| ≡ 1.

*Proof.*
- **Analyticity across V.**
  - φ ≠ 0 near V by continuity, and (T7) extends φ holomorphically across V.
  - For ζ ∈ V the unrestricted difference quotient tends to φ′(ζ), so (T2c) gives β(ζ) = |φ′(ζ)| < ∞.
  - Hence β|_V = |φ′| is continuous, V ⊂ E, and m(E∖V) = 0 by (H).
- **Part (a).**
  - By S2, SAT ⟺ m(E ∩ {β ≥ 1}) = 0 ⟺ m(V ∩ {|φ′| ≥ 1}) = 0 ⟺ |φ′| < 1 a.e. on V.
  - "< 1 a.e." ⟺ "≤ 1 a.e.": by (W1), m(V ∩ {|φ′| = 1}) ≤ m({β = 1}) = 0.
  - A self-contained alternative to (W1) here:
    - q := zφ′/φ is holomorphic near V, and q = β = |φ′| on V.
    - If q = 1 on a subset of V with an accumulation point in V, then q ≡ 1. Then (φ/z)′ = φ(q−1)/z² ≡ 0, so φ = cz with
      |c| = 1, a rotation.
    - So {|φ′| = 1} ∩ V is discrete in V.
  - "≤ 1 a.e." ⟺ "≤ 1 everywhere": |φ′| is continuous on V.
- **Parts (b), (c).** Immediate. ∎

**Regularity actually needed.**
- **Used:** continuity of φ on 𝔻 ∪ V with |φ| = 1 on V. This gives analyticity across V (T7) and β = |φ′| on V.
- **Not used:**
  - any bound on φ′ inside 𝔻 (NS assume sup_𝔻|φ′| < 1);
  - continuity at the endpoints of V;
  - smoothness off V.
- **Without continuity.** If only |φ| = 1 a.e. on V is assumed, the correct condition is: φ has an angular derivative at a.e. point
  of V, and |φ′| ≤ 1 a.e. on V (S2 + W1). If angular derivatives fail on a subset of V of positive measure, then β = ∞ there and
  C_φ is not SAT.

**Relation to NS Thm 3.4.**
- The direction "|φ′| ≤ 1 on V ⟹ SAT" replaces NS's hypothesis sup_𝔻|φ′| < 1 by a condition on V alone, and allows equality.
- The direction "SAT ⟹ |φ′| ≤ 1 on V" is the asked-for converse.
- In the "jump" example of §5, |φ| drops from 1 to e^{−c} at the endpoints of V. There β = c/(π cos t) → ∞, so C_φ is never SAT,
  however small c > 0 is.
- A SAT example needs |φ′| bounded on V, e.g. the smooth outer example of §5.

---

## §5. Numerics [numerical; evidence only]

Script `code_blind/sat_numerics.py`; output `code_blind/sat_numerics_out.txt`. Single-threaded, about 35 s.

**Method.**
- Q_n(g) := ‖P_+(ψ^n g)‖² = ‖φ^n g‖² − Σ_{k<n}|\widehat{φ^n g}(k)|².
- ‖φ^n g‖² is known in closed form, or computed by quadrature.
- The coefficients are computed from samples of φ^n g on |z| = 1 − 30/N, with N = 2^21.
- Every coefficient of φ^n g has modulus ≤ sup|g|, so the aliasing error per coefficient is ≤ 2e^{−29}. This holds independently of
  the boundary smoothness of φ.

**Results.** The prediction is L(g) = ∫_{E∩O_>}|g|² dm.

| φ | β on E | predicted L(1) | Q_4096(1) | Q_16384(1) | L(1+z) / Q_16384(1+z) |
|---|---|---|---|---|---|
| automorphism, a = 0.3 | P(a,·) | arccos(0.3)/π = 0.40301 | 0.40309 | 0.40303 | 1.41332 / 1.41344 |
| automorphism, a = 0.6 | P(a,·) | 0.29517 | 0.29517 | 0.29517 | 1.09963 / 1.09967 |
| automorphism, a = 0.9 | P(a,·) | 0.14357 | 0.14355 | 0.14357 | 0.56463 / 0.56464 |
| exp(−(1+z)/(1−z)); S3 bound arccos(e^{−1})/π = 0.380 | 1/(2sin²(t/2)) | 1/2 | 0.50008 | 0.50000 | 1.63662 / 1.63667 |
| outer, \|φ\| = 1 on V = right half and e^{−c} on the left half; c = 1 | c/(π cos t) | arcsin(c/π)/π = 0.10312 | 0.10312 | 0.10312 | 0.23934 / 0.23937 |
| same, c = 2 | c/(π cos t) | 0.21967 | 0.21971 | 0.21967 | 0.58501 / 0.58503 |
| same, c = 4 (β > 1 on all of V) | c/(π cos t) | 1/2 | 0.50000 | 0.50000 | 1.63662 / 1.63662 |
| Blaschke product, zeros 0.7e^{0.4i} and 0.5e^{2.5i} | ΣP(z_k,·) | m(O_>) = 0.69277 | 0.69285 | 0.69280 | 1.39646 / 1.39650 |

**Further checks.**
- **A SAT example with m(E) = 1/2 and φ(0) ≠ 0.** Take φ = exp(−c(w + iw̃)) with w = dist(t, V)², so β = cβ_1 on V with
  β_1 ∈ [0.220, 0.693].
  - c = 0.722 (β ≤ 0.5 on E): Q_n(1) = 3.8e−5, 1.8e−7, 2.6e−9, 4.0e−11 at n = 64, 256, 1024, 4096. So C_φ is SAT, as S2 and S4
    predict.
  - c = 2.995 (β crosses 1): Q_4096(1) minus the off-E mass is 0.15201, against the predicted 0.15192.
  - c = 6.82 (β ≥ 1.5 on E): the same quantity is 0.50000.
- **The S3 bound.** On 2000 random finite Blaschke products of degree 1–5, min(m(O_>) − arccos|φ(0)|/π) = −1.5e−5, at grid
  resolution 2^{−16}. There is no violation, and equality holds in degree 1.
- **Split test (automorphism, a = 0.6, computed on 𝕋 itself).** ‖P_−(1_{O_>}ψ^n)‖² and ‖P_+(1_{𝕋∖O_>}ψ^n)‖² both tend to 0, and
  √n·(their sum) ≈ 0.147 for n = 64 … 4096. This is the n^{−1/2} rate expected from the stationary points {β = 1}.
- **Cantor-like E: both mechanisms on many small arcs** (`code_blind/cantor_check.py`, output `cantor_check_out.txt`, about 40 s).
  - E = C_5 is the depth-5 Smith–Volterra–Cantor set in [−π/2, π/2]: 32 arcs, m(E) = 0.25781, smallest gap 3.1e−3 rad.
  - φ = exp(−cA·H_G), where H_G is the Herglotz integral of the indicator of the gaps. So |φ| = 1 on E and e^{−cA} on the gaps.
  - On E, β(t) = (cA/2π)Σ_gaps[cot((a_g−t)/2) − cot((b_g−t)/2)], with a_g − t and b_g − t taken in (0, 2π). β → ∞ at every gap
    endpoint.
    - Derivation: −log|φ| = cA·P[1_G], and 1 − |φ| = cA·P[1_G](1 + o(1)) radially. For e^{it} interior to E, P(re^{it}, ζ)/(1−r)
      → 2/|ζ − e^{it}|² boundedly on G, so J(re^{it}) → cA∫_G 2|ζ − e^{it}|^{−2} dm(ζ).
    - Also ∫_a^b ds/(2sin²((s−t)/2)) = cot((a−t)/2) − cot((b−t)/2). The radial limit equals β by (T2b) and §1.4. With the single
      gap (π/2, 3π/2) this gives the value c/(π cos t) used for the jump example above.
  - cA = 0.02: m(E ∩ {β<1}) = 0.211 and the predicted limit is m(E ∩ {β>1}) = 0.04658. ‖T_n1‖² = 0.05675, 0.04613, 0.04649,
    0.04663, 0.04659 at n = 256, 1024, 4096, 16384, 65536. So P_+ removes about four fifths of the mass on E, as Proposition B
    predicts for the part on B.
  - cA = 0.1: β ≥ 0.948 on E, so a large part of E is close to the critical value; predicted 0.24688. ‖T_n1‖² = 0.23682, 0.24584,
    0.24721, 0.24622, 0.24679 at the same n. Convergence is slower and oscillating, as expected near {β = 1}: the error is −6.6e−4
    at n = 16384 and −9e−5 at n = 65536.
  - cA = 0.5: β ≥ 4.7 on E; predicted m(E) = 0.25781, and ‖T_n1‖² = 0.25781 for every n tested.

**What the numerics do not show.** The Cantor-like test still uses a finite union of 32 arcs. A genuine fat Cantor set (empty
interior, positive measure) and exotic φ are not tested; these rest on the proofs alone.

---

## §6. Checklist: what I verified, and where the risk is

1. **Julia–Carathéodory with the unrestricted lim inf.**
   - Used in (E2), in (T2b) (nontangential convergence of J to β, derived from the angular derivative), and in (T2c), (T2d).
   - The box in Lemma A1 needs the unrestricted lim inf (J > 1 on a full neighbourhood). Proposition B needs only Stolz control.
2. **Cauchy's theorem.**
   - It is applied only to closed polar rectangles inside 𝔻∖{0} (T4a), and to piecewise C¹ curves homotopic inside U_φ (T4b).
   - The truncated sawtooth curve is piecewise linear in polar coordinates with finitely many pieces, because only finitely many gaps
     of K are longer than 2ε.
   - Boundary pieces on 𝕋 enter only through the limits ε → 0 and t → 1, with dominated convergence by g^*k^* or k^* (T1). No E^p
     theory on rectifiable domains is needed.
3. **Carleson constants.** 3 for the box sides Γ; 1 + √2 for the sawtooth curve Λ, which is a 1-Lipschitz graph in (θ, s) plus a
   circle.
4. **Uniformity in n.** All constants are independent of n. The decay comes from bounded or dominated convergence on curves inside
   𝔻, where |ψ| < 1 (forward part) or |z/φ| < 1 (backward part) pointwise.
5. **Measurability.** β is lower semicontinuous, so B_N is compact. ω_h is Borel (Lemma B1). Egorov is applied on B_N.
6. **Null sets.** {β = 1} (W1), the Fatou exceptional sets, and arc endpoints. The identity 1_{O_>} = Σ1_{I_j} + 1_{rest} holds a.e.
7. **Special cases.**
   - φ(0) = 0: O_> = 𝕋, consistent with NS Props 3.1–3.2.
   - Rotations: S1 fails, S2 holds, S4 fails as stated.
   - φ = id: excluded from S2; satisfies S4.
   - Constant φ: E = ∅, and every statement is trivial.
8. **"Not a rotation" in S1** is used only through (W1). Propositions A and B hold unconditionally.

## §7. Comparison with the written proof

Not possible at level 1: `blind_statements.md` forbids reading the constructor's file. For the coordinator, the load-bearing steps
to compare are:
1. the reduction to Propositions A and B, with the null set {β = 1} from WAT Lemma 2.2;
2. how Cauchy's theorem is justified up to the boundary on boxes and on sawtooth regions (here: regular truncations, then a limit
   using the radial maximal function);
3. the Carleson bound for arc length on the inner boundary curves;
4. how uniform Stolz control on B is obtained (here: Egorov on ω_h over the compact level sets B_N);
5. the identification of the strong limit (W2, or argument (b) of §2);
6. the S3 bound via φ = φ_a∘u and u_*m = m;
7. the rotation exception in S4.
