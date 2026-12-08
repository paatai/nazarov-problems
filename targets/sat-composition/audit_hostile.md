STATUS (2026-12-08 03:56 UTC, hostile auditor, FINAL): `constructor_A.md` (version
"2026-12-08 03:20 UTC") audited line by line. NO FATAL ERROR. Theorem A, Theorem B and every lemma and proposition: VALID.
Document: VALID WITH FIXES (four required wording fixes R1–R4: the Summary/ledger omit "not a rotation" in Cor. 6.2/6.3,
"converse of NS Thm 3.4" is imprecise, Example 6.5's "w = 2 is covered only by Cor. 6.2" is false, "4–5 digits" is overstated).
Literature: the characterization is NEW AS FAR AS WE CAN TELL (stated open by NS 2007 and by Shapiro 2010; nothing later found);
Cor. 6.1, the non-SAT part of Cor. 6.3 and inequality (17) are known (NS); the "if" half of Cor. 6.2 is within reach of NS's own
proof. One citing paper (Lindström–Miihkinen–Mleczko–Norrbo 2023) could only be read in abstract.

# sat-composition — Hostile audit (with literature check) of constructor A

**Audited version.** `constructor_A.md`, status line "2026-12-08 03:20 UTC, constructor A, complete §0–§9 after self-check"
(file unchanged since 03:19 UTC), with `code_A/` (four scripts and outputs) and `NOTE.md` §6 (ledger A1–A19).
**Checked against.** The NS preprint text (`data/pdf/P044.txt`: Thm 2.2 p. 8, Prop 2.3, Props 3.1–3.2, Thm 3.3 with (16)–(17),
Thm 3.4 and its proof pp. 15–18); `targets/wat-conjecture/constructor_A.md` with its `AUDIT.md` and `audit_hostile.md`.
**Auditor's code.** `code_audit/` (five single-threaded scripts with outputs, 60 KB in total). Numerics are evidence only.

---------------------------------------------------------------------------------------------------------------------------

## 1. Verdict table

| Item | Claim (short) | Verdict | Fix |
|---|---|---|---|
| §0 notation; β l.s.c. | O_> open, β Borel | VALID | O1 (one-word gap) |
| (F1)–(F7) | Fatou, JC, WAT Lemma 2.2, Egorov/Lusin, Carleson, Cauchy, NS Thm 2.2 | VALID (hypotheses match every use) | — |
| (F8) | Littlewood/Rogosinski partial-sum inequality | VALID | O2 (give the 2-line proof) |
| Lemma 1.1 | T_nf = P_+(ψ^n·f∘φ) | VALID | — |
| Lemma 1.2 | φ ≠ id: SAT ⟺ T_nf → 0 for all f | VALID | — |
| Lemma 1.3 | ‖P_±u‖ as sups over 𝒫, z𝒫 | VALID | — |
| Lemma 2.1 | sawtooth geometry; σ Carleson with N = 1 + √2 | VALID | — |
| Lemma 2.2 | Cauchy–Carleson bound, incl. index argument | VALID | O3 (remark: contour piecewise C¹ for fixed s) |
| Lemma 3.1 | β(ζ_1) > 1 ⇒ \|φ\| < \|z\| on the sawtooth over every compact K ⊂ I_1 | VALID | — |
| Prop 3.2 | ‖P_−(1_Kψ^ng)‖ → 0 on K ⊂ I_1 | VALID | — |
| Lemma 4.1 | J → β nontangentially on E_fin | VALID | — |
| Lemma 4.2 | Egorov compacta with sawtooth J < 1 − η | VALID | — |
| Prop 4.3 | ‖P_+(1_Kψ^nζ^j)‖ → 0 on K ⊂ E_< | VALID | — |
| Remark 4.4 | extension to g ∈ L² | VALID | — |
| **Theorem A** | ‖P_+(ψ^ng) − 1_{E∩O_>}ψ^ng‖ → 0; limit formula (★) | **VALID** | — |
| **Theorem B** | φ ≠ id: SAT ⟺ (b) ⟺ (b′) ⟺ (c) ⟺ (d) | **VALID** | — |
| Remarks 5.1, 5.3 | dependence on (E, β\|_E); L² version | VALID | — |
| Remark 5.2 | T_{ψ^n}^*T_{ψ^n} → T_{1_{E∩O_>}} (WOT) | VALID (true even in SOT) | O4 |
| Cor 6.1 | φ(0) = 0: SAT ⟺ m(E) = 0 (= NS Props 3.1–3.2) | VALID | — |
| Cor 6.2 (§6 statement and proof) | arc setting: limit formula; SAT ⟺ \|φ′\| ≤ 1 on V | VALID | — |
| Cor 6.2 (Summary L30–31; ledger A12; NOTE A12) | same, stated without "not a rotation" | VALID WITH FIXES (false as written for φ(z) = −z) | R1, R2 |
| Cor 6.3 (§6 statement and proof) | inner non-rotation: lim = m(O_>) ≥ arccos\|φ(0)\|/π | VALID | — |
| Cor 6.3 (Summary L32–33) | same, stated without "not a rotation"/"a ≠ 0" | VALID WITH FIXES (false as written for rotations) | R1 |
| Prop 6.3′ | direct proof of the inner bound | VALID | — |
| Cor 6.4 | m(E∖E_fin) > 0 ⇒ not SAT | VALID | — |
| Ex 6.5: definition, closed form, g < π, SAT ⟺ w ≤ 2, limit values | | VALID | — |
| Ex 6.5: sup_𝔻\|φ_w′\| > 1 for w ∈ (1.418, 2] | [numerical] | VALID as evidence (reproduced) | — |
| Ex 6.5, L520–521 | "w = 2 … is covered only by Cor. 6.2" | INVALID (minor, side remark) | R3 |
| §7 numerics | tails converge to the predictions | VALID as evidence (all four scripts reproduced bit-for-bit) | — |
| Summary L38–39, ledger A16 | "to 4–5 digits" | VALID WITH FIXES (overstated for φ_w) | R4 |
| §8 checklist, §9 ledger | | VALID after R1–R4 | — |
| **Document** | complete solution of N167 | **VALID WITH FIXES** (R1–R4, all wording; no change to any proof) | |

---------------------------------------------------------------------------------------------------------------------------

## 2. Fatal errors

**None found.** The points most likely to hide a fatal error, and how each was resolved:

1. **Lemma 2.2's index argument** (the one the constructor corrected during self-check). Checked in full, including the pinched
   component (b − a = 2π) and V = 𝕋 (§3.2). Correct.
2. **Boundedness of F on the contour near the points where ∂Ω touches 𝕋.** Not needed: every point used (se^{it} with t ∈ K_s,
   γ(t) with t ∈ V∖K, and the bottom arcs) lies in Ω̄ ∩ 𝔻, where F is bounded by hypothesis. The decay ∫|G|^{2n}dσ → 0 uses only
   |G| < 1 *pointwise* on supp σ ⊂ 𝔻 and σ(𝔻) < ∞ (dominated convergence). It does not need sup|G| < 1, which fails near
   the endpoints.
3. **Uniformity in n in Theorem A.** A_0 and K depend only on (g, ε), never on n. After the ε–δ split, finitely many
   n-dependent terms are each shown to → 0 (§3.5). Correct.
4. **The null set Z = E ∩ {β = 1}.** The only input from the WAT proof that is really used. The definitions agree exactly with
   WAT Lemma 2.2 (Z ⊂ E_fin ⊂ E), whose hypotheses ("φ not a rotation") are the ones assumed (§3.0).
5. **Points of O_> outside E** (where β = ∞ but |φ| < 1). The forward compact A_0 ⊂ O_> may contain them. The proof handles
   1_{A_0∖E}ψ^ng by dominated convergence (|ψ| < 1 a.e. off E). Correct.
6. **Necessity direction (not SAT when m(E ∩ O_>) > 0)** rests on (★) with f = 1 and on Lemma 1.2 (SAT forces symbol 0 by
   NS Thm 2.2). Both correct.

---------------------------------------------------------------------------------------------------------------------------

## 3. Detailed checks

### 3.0 Notation, cited facts, and every use of the WAT proof

- **β lower semicontinuous (L60–61).** As written, the argument gives β(ζ′) ≥ c near ζ, which alone does not show that {β > c}
  is open. Apply it with some c′ ∈ (c, β(ζ)): then β(ζ′) ≥ c′ > c for |ζ′ − ζ| < ρ/2. One-word gap (O1); the conclusion is
  correct.
- **(F2) JC.** The statement with the unrestricted lim inf (Cowen–MacCluer Thm 2.44) is the version both WAT audits checked.
  The uses are: E_fin ⊂ E; |φ′(ζ)| = β(ζ); the difference-quotient limit (Lemma 4.1); φ′(z) → φ′(ζ) nontangentially
  (Theorem B (b) ⇒ (d)). All are covered.
- **(F3) = WAT Lemma 2.2** (`targets/wat-conjecture/constructor_A.md`, rated VALID by both WAT audits). There
  Z := {ζ ∈ E_fin : β(ζ) = 1}; here Z := E ∩ {β = 1}. These are equal since β = 1 < ∞ forces ζ ∈ E_fin ⊂ E. The hypothesis "φ not
  a rotation" is imposed in Theorem A. **This is the only real dependence on the WAT proof.**
- **Other WAT material.**
  - WAT Lemma 3.1 (boxes) is *not* cited; it is re-proved as Lemma 3.1 in a sawtooth-compatible form (checked, §3.3).
  - The local Löwner lemma (WAT Lemma 3.2) is *not used*. Prop 6.3′ uses only the global Löwner lemma, proved inline (correct:
    ∫η^k dν = ω(0)^k = 0).
  - Cor 6.4 cites WAT Example 5.1′ (β ≡ ∞, singular set 𝕋), which the WAT audits verified.
  - The WAT theorem itself (λ_0 ≪ m) is not used.
- **(F5) Carleson.** It is used only with σ = arc length on ∂Ω ∩ 𝔻 and the box condition of Lemma 2.1(c). The constant depends
  only on N. Correct.
- **(F6) Cauchy.** Correct as stated. See O3: for fixed s the contour is in fact piecewise C¹, so Rudin 10.35 applies directly.
- **(F7) NS Thm 2.2.** Verified on preprint p. 8: every C_φ is MWAT, with asymptotic symbol ≡ 0 unless φ = id.
- **(F8).** The citation (Littlewood Thm 215, via NS (17)) could not be checked here. It is Rogosinski's theorem. A two-line
  proof (O2): ω(0) = 0 gives (F − F_N)∘ω = O(z^{N+1}), where F_N is the N-th partial sum. So the first N + 1 coefficients of
  F∘ω and F_N∘ω agree, and Σ_{k≤N}|\widehat{F∘ω}(k)|² ≤ ‖F_N∘ω‖² ≤ ‖F_N‖² by Littlewood subordination. Correct.

### 3.1 §1

- **Lemma 1.1.** S^{*n} = P_+M_{ζ̄^n} on H², and S^nf∘φ = φ^n·(f∘φ). Correct.
- **Lemma 1.2.**
  - If T_n → A strongly, the Cesàro means → A strongly. By (F7), A = 0 for φ ≠ id. The converse is trivial.
  - The rotation case is consistent: T_n = ω^nC_φ diverges for ω ≠ 1.
- **Lemma 1.3.** ∫u p dm = Σ_{j≥1}p_j û(−j) for p ∈ z𝒫, and ⟨u, p⟩ = Σ_{j≥0}û(j)p̄_j for p ∈ 𝒫. Taking sups over unit
  vectors gives ‖P_−u‖ and ‖P_+u‖. Correct.

### 3.2 §2: sawtooth and the Cauchy–Carleson lemma

- **Lemma 2.1(a), (b).**
  - Ω̄ ∩ 𝔻 ⊂ {d_K(t) ≤ 1 − r ≤ h}, and Ω̄ ∩ 𝕋 = K: correct.
  - (b): |z − e^{it_0}| ≤ (1 − r) + d_K(t) ≤ 2(1 − r) ≤ 2h, hence z ∈ Γ_3(ζ_0). Correct.
  - Only the forward inclusion is used. In Lemma 2.2, D̄_{a,b} ⊂ U holds because D̄_{a,b} is the closure of a subset of Ω_s.
- **Lemma 2.1(c).**
  - Every component of V = {d_K < h} contains an h-neighbourhood of a point of K, so it has length ≥ 2h. Hence there are at
    most π/h components.
  - σ(S(I)) ≤ √2|I| + |I| for the graph and bottom parts: |γ′|² = d_K′² + (1 − d_K)² ≤ 2, and the bottom arc only matters
    when |I| ≥ h.
  - So N = 1 + √2. Correct.
- **Lemma 2.2, line by line.**
  1. *Truncation.* Fix s ∈ (1 − h, 1). Set K_s = {d_K ≤ 1 − s} and u_s = min(s, 1 − d_K) on V̄. Then u_s = 1 − h on ∂V. u_s is
     Lipschitz, so u_s′ = 0 a.e. on the level set K_s. Correct.
  2. *Contour.* For each component (a, b) of V: the graph of u_s from a to b, then the bottom arc (1 − h)e^{it} back. For
     fixed s, V∖K_s = {1 − s < d_K < h} meets only the finitely many gaps of K of length > 2(1 − s), on which d_K is a tent
     function. So the contour is piecewise C¹ (O3).
  3. *Region.* Ω_s = {re^{it} : t ∈ V, 1 − h < r < u_s(t)}, since u_s(t) > 1 − h on V. Its part over (a, b) has closure
     D̄_{a,b} = {re^{it} : t ∈ [a, b], 1 − h ≤ r ≤ u_s(t)}, so D̄_{a,b} ⊂ Ω̄ ∩ {|z| ≤ s} ⊂ Ω̄ ∩ 𝔻 ⊂ U.
  4. *Index.* The radial homotopy u_s → (1 − λ)(1 − h) + λu_s gives closed curves inside D̄_{a,b}; the endpoints stay at
     radius 1 − h. At λ = 0 the curve runs along the bottom arc and back, so its index is 0 everywhere. Hence
     Ind = 0 at every point off D̄_{a,b}, in particular at 0 and at every point of ℂ∖U.
     - Pinched component (b − a = 2π): the same homotopy works.
     - V = 𝕋: the cycle is the outer curve minus the circle |z| = 1 − h, with the same homotopy inside the closed annular
       region.
     Correct; the corrected argument is sound.
  5. *Identity (2.1).* d/dt[u_s(t)e^{it}] = (u_s′ + iu_s)e^{it}, which equals ise^{it} a.e. on K_s. Cauchy's theorem gives
     (2.1). Correct.
  6. *s ↑ 1.*
     - Points se^{it} with t ∈ K_s lie on the top edge of D̄_{a,b}, hence in Ω̄ ∩ 𝔻, where |F| ≤ M_F.
     - Radial limits exist a.e. on K, and m(K_s∖K) → 0.
     - On V∖K the graph points γ(t) lie in Ω̄ ∩ 𝔻 and |γ′| ≤ √2.
     - Dominated convergence gives ∫_K Fpζ dm = (1/2πi)(bottom − graph). Correct.
  7. *Bound.* |·| ≤ (1/2π)∫|F||p|dσ ≤ (1/2π)(∫|F|²dσ)^{1/2}C_σ^{1/2}‖p‖₂. This holds for all p ∈ 𝒫, constant term included.
     Correct.
  - Sanity check: for K = 𝕋 (V = 𝕋, no graph part) the identity is Cauchy's theorem on the annulus 1 − h < |z| < 1, which
    for F ∈ H^∞ gives ∫Fpζ dm = 0 for every p. Consistent.

### 3.3 §3: forward part

- **Lemma 3.1.**
  - β(ζ_1) > 1 (including β = ∞) gives ρ ≤ 1 with J > 1 on 𝔻 ∩ D(ζ_1, ρ).
  - For z ∈ Ω̄(K, h_1) ∩ 𝔻 with K ⊂ I_1, Lemma 2.1(b) gives ζ_0 ∈ K with |z − ζ_0| ≤ 2h_1 = ρ/2, and |ζ_0 − ζ_1| ≤ ρ/4. So
    z ∈ D(ζ_1, ρ), and J(z) > 1, i.e. |φ(z)| < |z|.
  - Correct.
- **Prop 3.2.**
  - F = φ^ng z^{−n−1} is holomorphic on U = {1/4 < |z| < 1} ⊃ Ω̄ ∩ 𝔻. Since |ψ| < 1 there and |z| ≥ 1/2, |F| ≤ 2‖g‖_∞ on
    Ω̄ ∩ 𝔻.
  - On K its radial limits are ψ^ngζ̄. Lemma 2.2 with p ∈ z𝒫 written as p = zq gives ∫ψ^ng p dm = ∫F q ζ dm.
  - Since |F| ≤ |φ/z|^n|g|/|z| with |φ/z| < 1 on Ω̄ ∩ 𝔻, dominated convergence gives ∫|F|²dσ → 0.
  - The extension from g ∈ 𝒫 to g ∈ H² uses the n-uniform bound ‖P_−(1_Kψ^ng)‖ ≤ ‖g‖. Correct.

### 3.4 §4: backward part

- **Lemma 4.1.**
  - With z = ζ(1 − w): (F2) gives φ(z) = λ(1 − βw + ε′|w|) with ε′ → 0 in Γ_M(ζ), where λ = φ(ζ). The elementary bound
    0 ≤ |1 − x| − (1 − Re x) ≤ 2|x|² for |x| ≤ 1/2 then gives 1 − |φ(z)| = βRe w + o(|w|) and 1 − |z| = Re w + O(|w|²).
  - In Γ_M(ζ), |w| < M(1 − |z|), so J(z) → β.
  - Correct.
- **Lemma 4.2.**
  - E_η = {ζ ∈ E : β ≤ 1 − 2η}.
  - ω_j is Borel: for fixed ζ the admissible set of z is open and J is continuous, so the sup may be taken over a countable
    dense set.
  - ω_j is finite on E_fin: the truncated cone meets 𝕋 only at ζ, where J → β(ζ).
  - ω_j ↓ 0 on E_fin by Lemma 4.1 with M = 3.
  - Egorov plus inner regularity give a compact K ⊂ E_η with uniform convergence. Choose j with sup_K ω_j < η and h = 1/(4j).
    For z ∈ Ω̄(K, h) ∩ 𝔻, the point ζ_0 of Lemma 2.1(b) satisfies |z − ζ_0| < 3(1 − |z|) and |z − ζ_0| ≤ 2h < 1/j. So
    J(z) < 1 − 2η + η = 1 − η.
  - Correct.
- **Prop 4.3.**
  - G = z/φ is holomorphic on a neighbourhood of Ω̄ ∩ 𝔻 (no zeros of φ there, since |φ| > |z| ≥ 1/2) with |G| < 1.
  - The radial limits on K are ζ/φ(ζ) = ψ̄(ζ). This uses only ζ ∈ E.
  - Lemma 2.2 with F = G^nz^{−j−1}, together with the decomposition of ⟨1_Kψ^nζ^j, p⟩, gives the bound.
  - Dominated convergence gives the decay. The extension to g ∈ H² is by density with the n-uniform bound. Correct.
- **Remark 4.4.** Correct (trigonometric polynomials, linearity, density in L²).

### 3.5 §5: Theorems A and B

- **Theorem A.**
  - (i), forward part:
    - O_> is open, so there is a compact A_0 ⊂ O_> (finite union of closed arcs) with m(O_>∖A_0) < δ.
    - Lemma 3.1 gives a cover by open arcs int I_1(ζ); compactness and a Lebesgue number give finitely many closed
      subarcs A^{(l)}, each inside one I_1.
    - Write 1_{E∩O_>} = Σ_l 1_{A^{(l)}} − 1_{A_0∖E} + 1_{(E∩O_>)∖A_0} (a.e.). The first sum is handled by Prop 3.2 (finitely
      many terms), the second by dominated convergence, and the third is ≤ ‖1_{O_>∖A_0}g‖, which is small by absolute
      continuity, uniformly in n.
  - (ii), backward part:
    - E∖O_> = E_< ∪ Z with m(Z) = 0 (F3).
    - E_< = ∪_η E_η is an increasing union. Choose η with m(E_<∖E_η) < δ/2, then K ⊂ E_η from Lemma 4.2 with
      m(E_η∖K) < δ/2. Prop 4.3 applies to K (J < 1 − η on the sawtooth), and ‖1_{E_<∖K}g‖ < ε.
  - (iii): ψ^ng splits into its parts on E ∩ O_>, on E∖O_> and on 𝕋∖E. The last tends to 0 in L² by dominated convergence.
    Hence P_+(ψ^ng) − 1_{E∩O_>}ψ^ng = −P_−(1_{E∩O_>}ψ^ng) + P_+(1_{E∖O_>}ψ^ng) + o(1) → 0.
  - **Uniformity in n:** A_0 and K are fixed before n → ∞. Correct.
  - **The null set:** used exactly once, in (ii). For rotations (ii) fails, consistent with the hypothesis.
- **Theorem B.**
  - (a) ⟺ (b′): Lemma 1.2 plus (★) with f = 1 (‖T_n1‖² → m(E ∩ O_>)). Conversely, m(E ∩ O_>) = 0 gives ‖T_nf‖ → 0 for every f
    by (★).
  - (b′) ⟺ (b): m(Z) = 0 for non-rotations; rotations fail both.
  - (b) ⟺ (c): (F2) one way. The other way uses 1 − |φ(rζ)| ≤ |φ(ζ) − φ(rζ)|, which forces β(ζ) ≤ |φ′(ζ)| < ∞, then (F2).
  - (b) ⟺ (d): (F2) one way. Conversely, if φ′(rζ) → L with |L| < 1 at ζ ∈ E, then
    1 − |φ(rζ)| ≤ |∫_r^1 φ′(sζ)ζ ds| ≤ (1 − r)sup_{[r,1)}|φ′(·ζ)|, so β(ζ) ≤ |L| < 1. This uses |φ(ζ)| = 1.
  - Correct.
  - The identity and rotations are treated separately and correctly.
- **Remarks 5.1 and 5.3:** correct.
- **Remark 5.2:**
  - Correct as stated (WOT).
  - In fact, Theorem A(iii) gives T_{ψ^n}^*T_{ψ^n}g = P_+(ψ̄^nP_+(ψ^ng)) = P_+(1_{E∩O_>}g) + o(1) in norm, i.e. SOT (O4).
  - Likewise, H_{ψ^n}^*H_{ψ^n} → T_{1_{E∖O_>}} strongly.

### 3.6 §6: corollaries and examples

- **Cor 6.1.** Schwarz gives J ≥ 1. m(Z) = 0 gives E ∩ O_> = E a.e. This agrees with NS Props 3.1–3.2. Correct.
- **Cor 6.2.**
  - Reflection and Morera: correct.
  - β < ∞ on V: 1 − |φ(rζ)| ≤ |φ(ζ) − φ(rζ)| = O(1 − r). Then β = |φ′| by (F2).
  - E = V a.e., because E∖V ⊂ {|φ| = 1}∖V is null.
  - V ∩ {|φ′| > 1} is open, so it is null iff it is empty. Correct.
  - The hypothesis "φ not a rotation" in the §6 statement is necessary. For φ(z) = −z and V = 𝕋 all other hypotheses hold and
    |φ′| ≡ 1 ≤ 1, but C_φ is not SAT. The Summary (L30–31), the §9 ledger (L619) and NOTE A12 (L154) omit this hypothesis (R1).
- **Cor 6.3.**
  - (i): E = 𝕋 a.e.
  - (ii): τ(0) = −λb = a gives |b| = |a|, and |τ′| > 1 ⟺ cos t > |a|, a set of measure arccos|a|/π.
  - (iii): ω = τ∘φ (τ an involution), (F8) with F = τ^n and N = n − 1, plus ‖φ^n‖ = ‖τ^n‖ = 1. This is NS (17), in the same
    direction as in NS. The case a = 0 goes through Cor 6.1.
  - Correct.
  - The Summary (L32–33) omits "not a rotation" and "a ≠ 0". For a rotation the limit is 1 while m{β > 1} = 0; for an
    automorphism with a = 0 (a rotation) the formula would give 1/2 instead of 1 (R1).
- **Prop 6.3′.**
  - The factorization J_φ = Q(ω)J_ω follows from 1 − |τ(w)|² = (1 − |a|²)(1 − |w|²)/|1 − āw|². Q is continuous on 𝔻̄ with
    Q = |τ′| on 𝕋, and Q ≥ q_0 > 0.
  - Infinite case: J_φ ≥ q_0J_ω → ∞.
  - Finite case: by Lemma 4.1 twice, β_φ ≤ L and then β_φ = L.
  - Inclusion: β_ω ≥ 1 by Schwarz.
  - Löwner: correct.
  - Correct, and independent of (F8) and of Theorem A.
- **Cor 6.4.** E∖E_fin ⊂ O_> (β = ∞ > 1), then Theorem B. Correct.
- **Example 6.5.**
  - Basic facts verified: φ_w is outer, φ_w(0) = e^{−w/4}, and |φ_w| = e^{−wχ}, so E = E_0 a.e. Re H = 0 on int E_0, and
    reflection makes φ_w analytic there.
  - β = 2w∫χ/|ξ − ζ|²dm, using ξζ/(ξ − ζ)² = −1/|ξ − ζ|².
  - The closed form for g was re-derived.
  - g < π: the algebra was checked, including q(x) = 4sin²(x/2)[(sin x + cos x) − (π/2)(1 + cos x)] and
    sin x·tan(x/2) = 1 − cos x.
  - χ ∈ C^{1,1}, so φ_w′ is continuous on 𝔻̄ and the maximum principle applies.
  - SAT ⟺ w ≤ 2: correct.
  - Independent grid check (`code_audit/outer_prediction_grid.py`, 4·10⁶ points): g < π, and g is strictly decreasing on
    (0, π/2]. This supports the [numerical] location of the minimum.
  - The limit values 0.04569 / 0.10652 / 0.17620 (w = 3/4/5) are reproduced without the single-crossing assumption used in
    `code_A/outer_check.py`.
  - **L520–521 is wrong.** NS's proof of Thm 3.4 (preprint pp. 17–18) fixes ε, chooses a closed arc J_1 ⊂ int J with
    m(J∖J_1) < ε/4, and uses |θ′| ≤ ‖φ′‖_∞ < 1 only on J_1, through |nθ′ − k| ≥ k(1 − ‖φ′‖_∞) for k ≥ n and the constant
    C = 3/(1 − ‖φ′‖_∞). Replacing ‖φ′‖_∞ by max_{J_1}|θ′| changes nothing in the argument, since N_1 is allowed to depend on ε.
  - For w = 2, |θ′| = β < 1 at every point of int E_0, so max_{J_1}|θ′| < 1 for every compact J_1 ⊂ int E_0. The WAT input of
    that proof (NS Prop 2.3: |φ| = 1 on an open V, |φ| < 1 a.e. off V, φ not a rotation) holds for φ_w.
  - So NS's proof covers w = 2 too. What Cor 6.2 adds is necessity (w > 2 ⇒ not SAT) and the limit values (R3). The same
    localization of NS's proof, excising the finitely many points of each compact subarc where |θ′| = 1, gives the "if" half
    of Cor 6.2 in general (relevant for novelty, §6).

### 3.7 §7–§9 and NOTE

- **Reproduction.** All four `code_A` scripts were re-run; their outputs match the saved `*_out.txt` files **exactly**.
- **"4–5 digits" (L38–39, ledger A16).** Only partly true:
  - automorphisms: |S_n − pred| = 2.3e−4, 1.8e−5, 4.2e−6 at n = 3200 (a = 0.2, 0.5, 0.8);
  - degree-2 Blaschke products: ≤ 1.3e−4 at n = 1600;
  - φ_w: S_n − pred = +0.0018, +0.0016, +0.0015, +0.0010 at n = 4096 (w = 3, 4, 5, 10), an n^{−1/2} rate. Only the diagnostic
    D_n = S_n − (off-E mass) agrees to ≈ 1e−4.
  - NOTE A16 ("error ≤ 2.4e−4 at n = 3200", automorphisms) is accurate. The Summary and the §9 ledger overstate the agreement
    (R4).
- **§8 checklist:** accurate.
- **NOTE ledger:** A1–A11, A13–A19 consistent with the text. A12: R1 and R2.

---------------------------------------------------------------------------------------------------------------------------

## 4. Counterexample attempts (none succeeded)

1. **Rotations and the identity.** All statements in §5–§6 exclude rotations where needed. The Summary bullets for 6.2 and 6.3
   do not (R1). This is the only "counterexample" found, and it is to wording only.
2. **β < 1 on parts of E and β > 1 elsewhere, with many components** (seven-arc outer map, up to 14 components of E ∩ O_>; a
   Smith–Volterra–Cantor-type E with 64 arcs and 124 components of E ∩ O_>; φ_w for w ∈ (2, 7.33)). Theorem A predicts a
   limit strictly between 0 and m(E). The numerics agree (§5), and both halves (i) ‖P_−(1_{E∩O_>}ψ^n)‖ and
   (ii) ‖P_+(1_{E∖O_>}ψ^n)‖ decay separately.
3. **Singular inner factors.**
   - Inner S_c(z) = exp(−c(1 + z)/(1 − z)), with an essential singularity at 1 and β = c/(2sin²(t/2)): exact Laguerre
     coefficients agree with arccos(1 − c)/π to ≤ 2e−5 at n = 25600. This is clearly separated from the Prop 6.3′ lower bound
     arccos(e^{−c})/π.
   - S·φ_w with the atom **inside** E (at −1): not SAT, although β < 1 on most of E. The limit is m(E ∩ {β_S + β_w > 1}), as
     predicted to 1e−4.
   - S·φ_w with the atom **outside** E (at +1, c = 0.5, w = 1): SAT despite a singular inner factor. On int E,
     β = β_S + β_w with β_S = 2c/|1 − ζ|² ≤ c and β_w < w/2, so β < c + w/2 = 1 (sup 1 approached only at the endpoints).
     The tails → 0.
   - Both are consistent with Theorem B: only (E, β|_E) matters (Remark 5.1).
4. **Infinite angular derivative on E of positive measure.** E∖E_fin ⊂ O_> is immediate (β = ∞ > 1). WAT Example 5.1′
   (β ≡ ∞) gives lim = 1. No mechanism by which such points could escape the forward argument: Lemma 3.1 only needs
   β(ζ_1) > 1, including β = ∞.
5. **Tangency (β = 1 at isolated points, or sup_E β = 1 not attained)**: φ_w at w = 2 and the atom-off-E example. SAT is
   predicted and observed (tails ≈ off-E mass → 0 at rate n^{−1/2}).
6. **Inner maps with J < 1 near all of 𝕋** would contradict Prop 6.3′. None exist: Julia gives β ≥ (1 − |a|)/(1 + |a|), and
   Löwner forces m{β > 1} ≥ arccos|a|/π.
7. **f ≠ 1 in (★)** (automorphism, f = 1 + z): the limit ∫_{O_>}|1 + φ|²dm is matched to 1.4e−5. It is clearly different from
   m(O_>) and from ‖f∘φ‖², so the weight |f∘φ|² is confirmed.
8. **Structural attack on Lemma 2.2** (could the sawtooth bound fail when K is a Cantor set?). For fixed s the contour has
   finitely many pieces. The passage s ↑ 1 is dominated convergence with bounds independent of the number of teeth, and the
   Carleson constant 1 + √2 is independent of K. No gap.

---------------------------------------------------------------------------------------------------------------------------

## 5. Independent numerics (evidence only; `code_audit/`)

All numerics use the r-trick (coefficients on |z| = 1 − 30/M, aliasing ≤ e^{−30}·sup-norm) unless stated otherwise.
S_n := Σ_{k≥n}|\widehat{φ^n}(k)|² = ‖S^{*n}C_φS^n1‖², and P := m(E ∩ {β > 1}) is the prediction of Theorem A.

**5.1 Singular inner S_c** (`singular_inner_check.py`; exact [z^k]S_c^n = e^{−x/2}L_k^{(−1)}(x), x = 2nc, scaled recurrence;
cross-checked against 60-digit arithmetic, max deviation 6e−16, and against an FFT). P = arccos(1 − c)/π (c < 2), = 1 (c ≥ 2).

| c | P | Prop 6.3′ bound | S_n − P, n = 100 | 1600 | 25600 |
|---|---|---|---|---|---|
| 0.1 | 0.143566 | 0.139992 | −8.6e−5 | +5.8e−5 | −4.6e−8 |
| 0.3 | 0.253183 | 0.234438 | −1.6e−4 | +6.8e−5 | +3.2e−6 |
| 0.7 | 0.403013 | 0.334587 | +2.4e−3 | +1.5e−4 | +7.0e−6 |
| 1.0 | 0.500000 | 0.380084 | +3.0e−3 | +4.1e−6 | +1.2e−5 |
| 1.5 | 0.666667 | 0.428373 | +9.9e−5 | +3.3e−4 | +1.8e−5 |
| 1.9 | 0.856434 | 0.452212 | −4.5e−3 | −2.3e−4 | +1.7e−5 |
| 2.5 | 1 | 0.473842 | 0 | 0 | 0 |

**5.2 Seven-arc asymmetric outer map** (`multiarc_outer_check.py`; φ = exp(−wH[χ]), χ a C^{1,1} bump on each of 7 gaps,
m(E) = 0.65941, β by Gauss–Legendre with a node-doubling check ≤ 2e−13). Columns: S_n − P at n = 16384; off-E mass
∫_{𝕋∖E}|φ|^{2n}; ‖P_+(1_Eψ^n)‖² − P; halves (i) and (ii) at n = 256 → 16384.

| w | P | comps of E∩O_> | S_n − P | off-E mass | ‖P_+(1_Eψ^n)‖² − P | (i) | (ii) |
|---|---|---|---|---|---|---|---|
| 0.8 | 0.00446 | 6 | +0.0008 | 0.0022 | −0.0000 | 2.1e−3 → 3.8e−4 | 4.6e−3 → 3.9e−4 |
| 1.2 | 0.02028 | 10 | +0.0010 | 0.0018 | −0.0000 | 4.7e−3 → 6.6e−4 | 6.5e−3 → 6.5e−4 |
| 2.0 | 0.06323 | 14 | +0.0014 | 0.0014 | −0.0001 | 9.2e−3 → 1.2e−3 | 9.4e−3 → 1.1e−3 |
| 4.0 | 0.19582 | 14 | +0.0010 | 0.0010 | +0.0000 | 1.3e−2 → 1.7e−3 | 1.5e−2 → 1.7e−3 |
| 8.0 | 0.46331 | 12 | +0.0010 | 0.0007 | +0.0003 | 1.4e−2 → 2.1e−3 | 2.0e−2 → 2.3e−3 |

S_n − P halves per 4× n (n^{−1/2}, from the stationary points where β crosses 1 and from the off-E tail). Both halves (i)
and (ii) of Theorem A decay like n^{−1/2}.

**5.3 Cantor-like E** (`cantor_outer_check.py`; 6 Smith–Volterra–Cantor steps, 63 gaps, smallest 1.5e−3, m(E) = 0.5078;
β ≥ (w/π)(16κ/3) at every gap endpoint).
- w = 0.5: P = 6e−5 (8 tiny components). S_n = 0.0086, 0.0049, 0.0022, 0.0010 (n = 256 → 16384), → 0 like n^{−1/2}.
  This is about a fifth of the off-E mass (0.042 → 0.0047); most of that mass sits below frequency n.
- w = 1.0: P = 0.04367, with **124** components of E ∩ O_> and 61 of E∖O_>.
  - S_n − P = +0.0177, +0.0106, +0.0050, +0.0029 (n = 256, 1024, 4096, 16384); off-E mass 0.0033 at n = 16384.
  - (i) 1.7e−2 → 2.9e−3 and (ii) 2.8e−2 → 2.5e−3.

**5.4 Products, threshold, f ≠ 1** (`products_check.py`).

| case | P | S_n − P at n = 256 / 1024 / 4096 / 16384 |
|---|---|---|
| S·φ_1, atom at −1 ∈ int E, c = 0.05 | 0.10915 | +5e−4 / +2e−4 / +1e−4 / +1e−4 (off-E mass 0.0016 at 16384, mostly below frequency n) |
| S·φ_{1.5}, atom at −1, c = 0.02 | 0.07164 | +3e−4 / 0 / +1e−4 / +1e−4 |
| S·φ_1, atom at +1 ∉ E, c = 0.5 (SAT) | 0 | 0.0114 / 0.0057 / 0.0029 / 0.0015 (= off-E mass) |
| φ_w, w = 2.0 (SAT, sup β = 1 not attained) | 0 | 0.0079 / 0.0040 / 0.0020 / 0.0010 (≈ off-E mass) |
| φ_w, w = 2.2 (not SAT) | 0.00600 | 0.0086 / 0.0044 / 0.0023 / 0.0013 (≈ off-E mass) |
| automorphism a = 0.3, f = 1 + z: ‖T_nf‖² vs ∫_{O_>}\|1+φ\|² = 0.459449 | — | +6.6e−3 / +1.8e−3 / +4.9e−4 / +4.1e−5 |
| automorphism a = 0.6, f = 1 + z: vs 0.507561 | — | +1.5e−3 / +1.1e−3 / +6.0e−5 / +1.4e−5 |

In the f = 1 + z rows, m(O_>) = 0.403 and 0.295, and ‖f∘φ‖² = 2.6 and 3.2, so the weighted limit is clearly the one observed.

**5.5 Reproduction of `code_A`.** `sat_check.py`, `closed_form_check.py`, `sup_scan.py` and `outer_check.py` were re-run, and
their outputs are identical to the saved files. The outer-family predictions were recomputed on a grid without the
single-crossing assumption (`outer_prediction_grid.py`): 0.04569 / 0.10652 / 0.17620 / 0.5 for w = 3 / 4 / 5 / 10.

**Verdict on the numerics.** Every independent test agrees with (★). This includes cases the constructor did not test: an
essential singularity inside E, a singular factor off E, many-component and Cantor-like E, the threshold w = 2, and f ≠ 1.
No numerical anomaly was found.

---------------------------------------------------------------------------------------------------------------------------

## 6. Literature

**Searches** (December 2026):
- all 21 works citing NS 2007 in an open citation index (abstracts read; full texts where open);
- the arXiv API for "asymptotically Toeplitz", "Toeplitzness" and "asymptotic Toeplitz" combined with composition (no
  relevant result after 2019);
- general web searches for "strongly asymptotically Toeplitz" composition operator, "asymptotic Toeplitzness composition
  operator angular derivative", and each work named in the task.

**Findings.**
1. **Nazarov–Shapiro**, *On the Toeplitzness of composition operators*, Complex Var. Elliptic Equ. 52 (2007) 193–210.
   - SAT is characterized for φ(0) = 0 (Props 3.1–3.2); inner ⇒ not SAT (Thm 3.3, with (16), (17)); sufficient condition
     ‖φ′‖_∞ < 1 in the arc setting (Thm 3.4).
   - On the general case: "we have no simple alternative to offer" (preprint p. 2).
2. **J. H. Shapiro**, *Composition operators ♥ Toeplitz operators*, Contemp. Math. 525 (2010) 117–139: "The problem of
   characterizing those holomorphic selfmaps ϕ for which Cϕ is asymptotically Toeplitz is, as far as I know, still open."
3. **Shapiro**, J. Math. Anal. Appl. 333 (2007) 523–529 (mean asymptotic Toeplitzness): no SAT characterization.
4. **M. Nikpour** (PhD thesis, Univ. of Toledo, 2012) and **Čučković–Nikpour**, J. Math. Anal. Appl. 408 (2013): adjoints C_φ^*
   (automorphism adjoints are not SAT), and T_φC_φ only under |φ| < 1 a.e. or φ(0) = 0.
5. **Čučković–Le** (arXiv:1308.2214, Complex Var. Elliptic Equ.): several variables; automorphisms are not SAT.
6. **Duna–Gagne–Gu–Shapiro**, J. Math. Anal. Appl. 410 (2014) 577–584: products with adjoints.
7. **M. Jury** (preprint): C_φ^*T_fC_φ is always SAT. This is a different operator.
8. **M. Salehi Sarvestani**, Math. Anal. Contemp. Appl. 2 (2020) 1–8 (full text read): weighted C_{ψ,φ}. SAT results only
   under |φ| < 1 a.e. or φ(0) = 0.
9. **Lindström–Miihkinen–Mleczko–Norrbo**, Complex Var. Elliptic Equ. 69 (2024) 1195–1213 (online 2023,
   doi 10.1080/17476933.2023.2196417), weighted and Hardy–Orlicz settings.
   - The abstract claims characterizations of uniform and mean-weak asymptotic Toeplitzness, and only "investigates" strong
     and weak.
   - **The full text was not accessible**, and no preprint version was found. The open 2023 doctoral thesis of one author
     (Åbo Akademi) does not contain the article.
   - An unverifiable machine-generated search summary attributes to the article the criterion "SAT ⟺ m(E_φ) = 0". For all φ
     this would contradict NS Thm 3.4, so it can only hold under an extra hypothesis such as φ(0) = 0, as in item 8.
   - A partial SAT result there cannot be excluded; the abstract does not claim a characterization.
10. **Other works**: Yao 2017 (Dirichlet series), Mustafayev 2020 (norm convergence), Matache (S-Toeplitz; 2017/18 problem
    chapter), Abi-Khuzam, Shayya (WAT averages), and works on Bergman, Fock and other spaces or operators (2012–2026). None
    addresses SAT of C_φ on H² with φ(0) ≠ 0.
11. **Stationary phase for powers of a Blaschke factor.** Auxemery–Borichev–Zarouf (arXiv:2603.03908, 2026) give uniform
    asymptotics of \widehat{b_λ^n}(k) in the bulk k/n ∈ ((1−λ)/(1+λ), (1+λ)/(1−λ)). With control near the edges these imply
    the automorphism value arccos|a|/π, but the identity is not stated there.

**Assessment.**

| Result | Status |
|---|---|
| Theorem B (SAT ⟺ β < 1 a.e. on E, all φ ≠ id) | **NEW as far as we can tell.** Stated open by NS 2007 and Shapiro 2010; nothing later found. Caveat: item 9 read in abstract only. |
| Theorem A (limit formula (★)) | NEW as far as we can tell |
| Cor 6.1 | KNOWN (NS Props 3.1–3.2) |
| Cor 6.2 | "If" half PARTLY KNOWN: NS's proof of Thm 3.4, localized as in §3.6, gives it (not stated in NS). "Only if" half and the limit formula NEW as far as we can tell. |
| Cor 6.3 | Non-SAT for inner φ KNOWN (NS Thm 3.3); inequality (17) is NS's. The exact limit m{β > 1} and the bound arccos\|φ(0)\|/π are NEW as far as we can tell; for automorphisms the value is derivable by stationary phase (item 11). |
| Prop 6.3′ | elementary (JC chain rule plus Löwner); not found in print; possibly folklore |
| Cor 6.4, Ex 6.5 | new examples |

---------------------------------------------------------------------------------------------------------------------------

## 7. Fixes

**Required** (all wording; no proof changes):

- **R1 ("not a rotation" missing in three statements).**
  - `constructor_A.md` L30–31 (Summary 6.2): add "and φ is not a rotation".
  - L32–33 (Summary 6.3): "inner functions" → "inner non-rotations"; "an automorphism with φ(0) = a" → "… with φ(0) = a ≠ 0".
  - L619 (ledger A12) and `NOTE.md` L154 (A12): add "φ not a rotation".
  - Counterexample to each statement as written: φ(z) = −z (V = 𝕋). There |φ′| ≡ 1 ≤ 1 but C_φ is not SAT, and
    lim‖S^{*n}φ^n‖² = 1 ≠ m{β > 1} = 0.
- **R2 ("converse of NS Thm 3.4").**
  - `NOTE.md` L154: replace "which gives the converse of NS Thm 3.4" with "and |φ′| > 1 at a single point of V rules out
    SAT".
  - `constructor_A.md` L619: "(sharp NS Thm 3.4, with converse)" → "(sharp form of NS Thm 3.4; \|φ′\| ≤ 1 on V is also
    necessary)".
  - The literal converse (SAT ⇒ sup_𝔻|φ′| < 1) is false: the identity is a counterexample, and numerically so is φ_w for
    w ∈ (1.42, 2].
- **R3 (Example 6.5, L520–521).** Replace with:
  > NS's proof covers all w ≤ 2: for each ε it uses only a compact J_1 ⊂ int J with m(J∖J_1) < ε/4 and max_{J_1}|θ′| < 1
  > (NS pp. 17–18), and |θ′| = β < 1 at every point of int E_0 when w ≤ 2. What Cor. 6.2 adds is necessity (w > 2 ⇒ not SAT)
  > and the limit values.

  Optionally add that the same localization yields the "if" half of Cor 6.2 in general.
- **R4 (numerics claim).** `constructor_A.md` L38–39 and L623 (A16): replace "to 4–5 digits" with:
  > automorphisms and degree-2 Blaschke products to ≤ 2.4e−4 at the largest n; for φ_w the tails approach the prediction at
  > rate ≈ n^{−1/2} (≈ 1.5e−3 at n = 4096), while S_n minus the off-E mass agrees to ≈ 1e−4.

**Optional:**
- **O1** (L60–61): apply the l.s.c. argument with c′ ∈ (c, β(ζ)).
- **O2** (F8): add the two-line Rogosinski proof from Littlewood subordination (§3.0).
- **O3** (Lemma 2.2): note that for fixed s the contour is piecewise C¹ (finitely many gaps longer than 2(1 − s)).
- **O4** (Remark 5.2): the convergence holds in the strong operator topology.
- **O5** (literature, for the project): obtain the full text of Lindström–Miihkinen–Mleczko–Norrbo 2023 before any novelty
  claim is made public. State in the write-up that Cor 6.1, the non-SAT part of Cor 6.3, inequality (17) and the method behind
  the "if" half of Cor 6.2 are NS's.
