# Paper audit 2 — paper/reflectionless-growth

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 6e4c3e22eac31e30c8460d3b9045794f, `main.pdf` md5 864eec0e054cf1ddd17f3717bf3d01a9
("Isolated clusters and gaps in reflectionless measures for Riesz transforms", 13 pp., revision 0).
Sources read: `targets/ROLES.md`, the paper in full, `STATUS.md`, `targets/reflectionless-growth/{AUDIT,NOTE,constructor_A,
audit_hostile,blind_reconstruction}.md`, [JN2] TeX `data/src/P104/main.tex` and arXiv v1 PDF text `data/pdf/P104.txt`.
Scratch code: `paper/reflectionless-growth/code_audit2/` (numerics are evidence only).

Status: COMPLETE.

## Verdict
**PASS WITH FIXES.** Every result stated as proved is correct, and its proof in the paper is complete. I re-derived all of
them independently:
- the splitting formula and the matrix virial identity 𝐄 = −2𝐍;
- the cluster bound with c₄ = s(s+1)2^{2s+1};
- the flatness theorem via the trace argument and tr(DK(w)𝐏) ≥ (k−s−1)|w|^{−s−1}, with the printed c₅;
- the lacunary-shell corollary;
- the cut-off identity (7.2) and inequality (7.3);
- Corollaries 7.6, 7.7 and 7.9 (threshold η₀ ≍ D(p,ρ)/Λ);
- Theorem E with a₀ ≤ 1/2.

I also checked these numerically on flat and atomic configurations. Fixes F1–F5 and S1 are applied, the definitions match
JN2 §§2.1 and 2.3, and Question 10.4 is quoted verbatim, located correctly and declared open. The credits to JN2 are
accurate, the bibliography is correct, and the author line, metadata and acknowledgment are as prescribed. The PDF builds
from main.tex without warnings and matches STATUS.md.

Four local text fixes are required (§6):
1. abstract: "the same conclusion holds" overstates the light-annulus constant;
2. §1.5: false sentence "A nice measure has infinite energy unless it is zero";
3. §1.5: the [CLL] description omits CLL's standing L²-boundedness condition;
4. §6: "D(p,t) < D_j" should be "≤".

## 1. Question, definitions, scope

**Question 10.4 (verbatim, location, openness): correct.** Compared with the [JN2] TeX (l. 1153–1158) and the arXiv v1 PDF
text (the arXiv stamp in `data/pdf/P104.txt` reads `arXiv:1507.08329v1`; the printed date "October 3, 2018" is the `\today`
of the arXiv rebuild). The quote in §1.1 is word for word, including the sentence "We would be especially interested if one
could answer this question with ε = s/2", which in [JN2] follows the `ques` environment (the paper puts it inside the quote
block; harmless). Location "§10 Behaviour at Infinity, p. 28" is right. The question is declared open in the abstract, §1.1,
§1.6 and §9.

**Cited locations in [JN2] v1 (all checked in the PDF text):** p. 25 (first sentence of §10, the hope about Question 1.2,
Lemma 10.1, (10.1), (10.2), "Any Λ-reasonable measure is also uniformly diffuse at infinity"); p. 27 (Proposition 10.2 and the
start of its proof "Let us suppose that µ is a finite reflectionless measure satisfying (10.2)"); pp. 27–28 (coordinate test
x_j, the vector identity, summation over j); p. 28 (Remark 10.3, Question 10.4); §1.1, p. 2 ("every measure of this form
[cH^s|_L] is reflectionless for any s-dimensional CZO"); §1.3, p. 5 ("infinite energy" bullet; §1.3 runs pp. 3–5); §2.1,
p. 5 (measure, Λ-nice); §2.3, pp. 7–8 (diffuse, pairing, restricted growth, reflectionless); Lemma 9.3, p. 24 (uses the
divergence of the Riesz field, positive for s < d−1). [JN1] v1 (`data/src/P097`): §3 bilinear forms, §4 reflectionless
measures, §5 nice measures, §8 weak convergence (uniformly diffuse, uniformly restricted growth; "any sequence of Λ-nice
measures is uniformly diffuse with uniformly restricted growth"). The description in §9.1(c) is accurate.

**Definitions (§1.2) versus [JN2, §§2.1, 2.3]: identical.** Measure = non-negative locally finite Borel; Λ-nice
µ(B(x,r)) ≤ Λr^s for every (open) ball; diffuse |x−y|^{1−s} ∈ L¹_loc(µ×µ); restricted growth ∫_{|x|≥1}|x|^{−s−α}dµ < ∞ with
α = 1 for the Riesz kernel (|x|^{s+1}K(x) = x is Lipschitz); pairing with H_{f,φ} = ½[f(y)φ(x) − φ(y)f(x)]; extension
⟨R(fµ),1⟩_µ = ⟨R(fµ),ψ⟩_µ + ∫R(fµ)(1−ψ)dµ with ψ ∈ Lip_0, ψ ≡ 1 on a neighbourhood of supp f; reflectionless = this vanishes
for every f ∈ Lip_0 with ∫f dµ = 0; no L²(µ)-boundedness. The ψ-independence argument in §1.2 is correct (χ = ψ − ψ' vanishes
on a neighbourhood V of supp f, so supp χ ⊂ ℝ^d∖V, the two halves are separately integrable, and the swap gives
⟨R(fµ),χ⟩_µ = ∫R(fµ)χ dµ).

**Precise form (§1.3) and scope (§1.6): correct and not overclaiming.** (Q_JN) ⇔ "∃ε > 0, µ(B(0,R)) ≥ R^{s/2+ε} for large R"
is right (take ε = (a − s/2)/2). Reading ε = s/2 as the scale-invariant (Q_s) is stated as a reading, with the reason
(µ ↦ cµ). Implications (Q_s) ⇒ (Q_JN) ⇒ (P) ⇒ (P′) and the change of centre are right. The paper proves none of these, says so
in the abstract, §1.3, §1.6, after Theorem E, Remark 8.2 and §9, and the only unconditional growth statement is
µ(ℝ^d) = ∞, credited as known.

## 2. Correctness (independent re-derivations)

Every statement presented as proved was re-derived from the paper's hypotheses (I did not follow the target files'
arguments). Unless a problem is stated, the verdict for each item is: correct as stated, proof complete. The constant
arithmetic was re-checked symbolically (`code_audit2/constants_sympy.py`, all ratios exactly 1).

**Preliminaries (§2).** Closed balls, absence of atoms, µ(ℝ^d∖supp µ) = 0: correct. (M1): layer cake gives
Λr + Λ(s−1)r = sΛr exactly; s = 1 separately. (M2), (M3): correct. (K1): eigenvalues |w|^{−s−1} (multiplicity d−1) and
−s|w|^{−s−1}, so ‖DK‖ = s|w|^{−s−1} uses s ≥ 1. (K2): the formula for D²K(w)[h,h] is right; φ(t) = 1 + 2(1−s)t +
(s+3)(s−1)t² is convex with φ(0) = 1, φ(1) = s², so the constant s(s+1) holds and is sharp (attained for h ∥ w; numerically
the supremum ratio approaches 1). (K3): from (K1) and |Pŵ|² ≤ 1. (K4): immediate. Lemma 2.1: integrate (M1). Remark 2.2: the
hypotheses of [JN2, Lemma 10.1] are (10.1) and uniform diffuseness at infinity, the latter supplied by Lemma 2.1; (10.1) under
µ(B(0,R)) = O(R^a), a < s, by the layer cake formula. Lemma 2.4: 𝓔(µ) ≤ (sΛ + µ(ℝ^d))µ(ℝ^d), then [JN2, Prop. 10.2], whose
written proof is for finite measures, which is the case here (the paper says so).

**Lemma 3.1 (splitting formula (3.2)).** Correct. On Ω^c×Ω, H = ½f(y)θ(x), nonzero only for |x−y| ≥ η₁; the Ω×Ω^c part
equals the Ω^c×Ω part after the swap x ↔ y; the sum is ∫_{Ω^c}θR(fµ)dµ; adding ∫(1−θ)R(fµ)dµ gives (3.2). Integrability of
R(fµ) on Ω^c: bounded near supp f, and |R(fµ)(x)| ≤ s2^{s+1}|x|^{−s−1}∫|y||f|dµ for |x| ≥ 2r_f + η₁ (mean zero), then (M2).
The ψ-independence in §1.2 is the same swap.

**Proposition A (𝐄 = −2𝐍).** Correct. With ε = (ρ₂−ρ₁)/3: θ₁ = θ₂ = 𝟏_C µ-a.e. by the gap; f_k = (x−m)_kθ₁ has mean zero;
U = B(p,ρ₁+2ε) ⊃ supp f_k; µ|_Ω = µ_C and µ|_{Ω^c} = µ_far. The first term of (3.2) has j-th component
½∬K_j(x−y)(y_k−x_k) = −½𝐄_jk. In the second, subtracting K(x−m) (allowed by ∫_C(y−m)_k dµ = 0) gives
−[K(y−x)−K(m−x)], dominated by s2^{s+3}ρ₁²|x−p|^{−s−1}, and Fubini gives −𝐍_jk. Symmetry of 𝐍 is a genuine consequence of
reflectionlessness: for non-reflectionless atomic measures with a gap, 𝐍 is far from symmetric (§3). Remark 3.3: (a) is what
the proof shows; (b) correct. Remark 3.4 (flagged item 4): correct; ψ = θ₂ is identically one on supp θ₁ ⊂ B̄(p,ρ₁+ε), as
[JN2, p. 25] requires; ⟨R(θ₁µ),θ₂⟩_µ = 0 because θ₁ = θ₂ = 𝟏_C µ-a.e.; the remaining term is −∫_C R(µ_far)dµ, absolutely
convergent under (10.1).

**Theorem B.** Correct. (2ρ₁)^{1−s}µ(C)² ≤ 𝓔(µ_C) = −2 tr 𝐍 ≤ 2·s2^{s+1}Iρ₁²µ(C) (using |G(y)| ≤ s2^{s+1}I|y−m| and
∫_C|y−m|² ≤ ρ₁²µ(C)), hence µ(C) ≤ s2^{2s+1}ρ₁^{s+1}I ≤ c₄ρ₁^{s+1}S(p,ρ₂)/ρ₂ with c₄ = s(s+1)2^{2s+1}. Remark 4.1: correct.

**Theorem C (trace argument with rank-k divergence positivity).** Correct, with the stated constant. 𝐍 = 𝐀𝐌 + 𝐐, where (K2)
on the segment {z−x : z ∈ [m,y]} (distance ≥ ½|x−p| from 0) and (M2) give |q(y)| ≤ s(s+1)2^{s+1}(I/ρ₂)|y−m|². With
𝐘 = Σ_{i≤k}λ_i^{−1}e_ie_i^T: 𝐌𝐘 = 𝐏, ‖𝐘‖ = λ_k^{−1}; 𝐄 ⪰ 0 gives tr(𝐘𝐄) ≥ 0, so tr(𝐘𝐍) ≤ 0 by (1.3); tr(𝐘𝐀𝐌) = tr(𝐀𝐏) by
cyclicity; hence tr(𝐀𝐏) ≤ |tr(𝐘𝐐)|. (K3) and |m−x| ≤ (3/2)|x−p| give tr(𝐀𝐏) ≥ (k−s−1)(2/3)^{s+1}I, and
|tr(𝐘𝐐)| ≤ λ_k^{−1}·s(s+1)2^{s+2}(I/ρ₂)ρ₁³µ(C) (|y−m| ≤ 2ρ₁). Dividing by I > 0 (Theorem B) gives λ_k ≤ c₅(ρ₁/ρ₂)ρ₁²µ(C)
with c₅(s,k) = s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1), exactly as printed (flagged item 2). Summed form (F1): k = ⌊s⌋+2 satisfies
s+1 < k ≤ d iff s < d−1, and Σ_{i>r}λ_i ≤ (d−r)λ_{r+1}. Remark 5.1 (flagged item 3): correct; tr(𝐘𝐌) = k,
∫_C|y−m|⁴ ≤ 4ρ₁⁴µ(C), giving λ_k ≤ k c₅²(ρ₁/ρ₂)²ρ₁²µ(C), better iff ρ₂/ρ₁ > k c₅. Remark 5.2: correct.

**Corollary D, Example 6.1.** (i) Correct: constancy of t ↦ µ(B̄(p,t)) on [ρ,Γρ) ⇔ the open annulus is µ-null ⇔ (1.2).
(ii) Correct, with one false inequality in the proof: for t ∈ (b_j, a_{j+1}) the proof says D(p,t) < D_j, which fails when
D_j = 0 (then D(p,t) = D_j = 0); D(p,t) ≤ D_j is true and is all that is used (**Fix 4**). The rest is right: Θ > c₄β^s ≥ 16;
b_k > 0 for k ≥ 2 (F2: only k ≥ 2 is used); Theorem B with ρ₁ = b_k, ρ₂ = a_{k+1} ≥ 2b_k; S(p,a_{k+1}) ≤ β^s sup_{j>k}D_j;
σ_k ≤ qσ_k with σ_k ≤ Λ < ∞ forces σ_k = 0. Example 6.1: correct (spheres of radii Θ^l > Θ^k > r are (2/3)Θ^l > 2r apart;
one sphere contributes ≤ c_d r^s because s ≤ d−1; Λ = c_d + (1−Θ^{−s})^{−1}; growth ≍ R^a or ≍ log R).

**Proposition 7.1 (cut-off identity and inequality).** Correct. Lemma 3.1 applies ({θ = 1} = Ω and θ = 1 on
B(p,ρ₂/2) ⊃ B̄(p,2ρ)). The identity (a−b)·(ψ_x a − ψ_y b) = ½|a−b|²(ψ_x+ψ_y) + ½(|a|²−|b|²)(ψ_x−ψ_y) checks by expansion, and
K(x−y)·(F(y)−F(x)) = −|x−y|^{−s−1}(a−b)·(ψ_x a − ψ_y b), so (7.2) holds with the printed signs. In (7.3): the first term is
≥ ½𝓔(µ|B̄(p,ρ)); if ψ(y) > ψ(x) then |b| < 4ρ and |(|a|²−|b|²)(ψ_x−ψ_y)| ≤ (|x−y|² + 8ρ|x−y|)min{1,|x−y|/ρ} ≤ 9|x−y|² (both
cases |x−y| ≷ ρ); the far term is ≤ s2^{s+3}ρ²µ(B̄(p,2ρ))I(p,ρ₂/2) ≤ s(s+1)2^{s+4}ρ²µ(B̄(p,2ρ))S′/ρ₂ (m minimizes the
ψ-weighted second moment; (M3) with r = 2ρ; (M2)). Constant s(s+1)2^{s+4} as printed (flagged item 2).

**Remark 7.4 (flagged item 5).** Correct. Pairs with ρ < |x−p| < 2ρ and 4ρ ≤ |y−p| ≤ ρ₂/2 have ψ(x) ∈ (0,1), ψ(y) = 0 and
|x−y| ≤ (3/2)|y−p|; polar coordinates give the first bound; ρ₂/2 − 4ρ ≥ ρ₂/4 iff ρ₂ ≥ 16ρ; ½𝓔(µ|B̄(p,ρ)) ≤ sω_s²ρ^{s+1} by
(M1) on B̄(x,2ρ). At s = 2, ρ = 1 the bound reads X ≥ π²ρ₂; the exact X is 7.0, 7.5 and 7.8 times larger for ρ₂ = 16, 32, 64
(§3), so the bound is valid and, as intended, only an order-of-magnitude statement.

**(7.5), Corollaries 7.6, 7.7, 7.9, Remarks 7.8, 7.10.** Correct. (7.5): ψ = 1 on B̄(p,ρ), so every counted pair has a point
in 𝒜. Cor. 7.6: Ω ⊂ B̄(x,ρ₂), X ≤ 2sΛρ₂µ(𝒜) ≤ (2^{1−s}/18)ρDµ₁, (9/4)X ≤ ¼·2^{−s}ρDµ₁, µ(𝒜) ≤ µ₁/288, constant
(289/108)s(s+1)2^{2s+3} ≤ c₇. Cor. 7.7: (9/4)X ≤ (κ/(κ+1))·½·2^{−s}ρDµ₁, µ(B̄(p,2ρ)) ≤ (19/18)µ₁, constant
(19/18)s(s+1)2^{2s+5} ≤ c₇. Remark 7.8 (F4): correct, because the hypothesis of Cor. 7.7 is imposed at every point of 𝒜,
including the points with ρ < |x−p| < 2ρ. **Corollary 7.9 (flagged item 1; the strengthening S1, threshold ≍ D(p,ρ)/Λ):
correct and fully proved in the paper.** For x ∈ 𝒜, (M1) on B̄(x,ρ) and |x−y|^{1−s} ≤ ρ^{1−s} outside it give
∫_Ω|x−y|^{1−s}dµ ≤ ρD(sΛ/D + 1 + µ(𝒜)/µ₁); since η₀ ≤ 1, Cor. 7.7 applies with κ = sΛ/D + 2, and its threshold
2^{1−s}/(18(κ+1)) equals η₀ identically (sympy: difference 0); η₀ ≥ 2^{−s}D/(9(s+3)Λ) from D ≤ Λ. Remark 7.10: (a) correct
(ρ/ρ₂ ≤ 1/8 and 144s ≥ 9(s+3) for s ≥ 1); (b) a correct explanation of why the argument of §8 does not close.

**Remark 8.1, Theorem E (conditional theorem, exponent ≤ 1/2), Remark 8.2.** Correct. Remark 8.1: (a) ρ₂ = λρ/2 ≥ 4ρ gives
C_* = 2c₄; (b) Cor. 7.9 with ρ₂ = λρ ≥ 8ρ; (c) Cor. 7.7, 7.6 with ρ/ρ₂ = 1/λ. Theorem E: a₀ ∈ (0,½] because η ≤ 1 and
λ/2 ≥ 4; a heavy annulus gives t = λρ/2 with (λ/2)^{a₀} = 1+η; a light one gives, via (LAL) and λ > C_*,
S(p,λρ/2) > D(p,ρ), hence some t ≥ λρ/2 with µ(B̄(p,t)) > (t/ρ)^sµ(B̄(p,ρ)) ≥ (t/ρ)^{a₀}µ(B̄(p,ρ)); the iteration has
t_{i+1} ≥ 4t_i and telescopes; the lim sup statement follows. Only (P′) with a₀ ≤ ½ < s/2 is claimed, everywhere (F5).
Remark 8.2(b): (A−h²)/(B−h²) ≥ A/B for A ≥ B > h² gives a mass ratio ≥ (λ/2)^s ≥ 4. Remark 8.2(c): correct.

**§9.** Problems 1–2 are stated accurately; the paragraph after Problem 1 is labelled heuristic; §9.1(b)
(𝓔(µ|B(0,R)) ≤ 2sΛRµ(B(0,R)) by (M1) with r = 2R) and §9.1(c) (scaling of blow-downs; [JN1, §8] hypotheses) are correct.

**Abstract and §1 versus the theorems.** The quantitative claims match the theorems, with two exceptions. (1) The abstract
says that for light annuli "the same conclusion holds"; Corollary 7.9 gives it only with c₇ = s(s+1)2^{2s+6} in place of
s(s+1)2^{2s+1} (and S(p,ρ₂/2) in place of S(p,ρ₂)), so the explicit constant of the preceding sentence is not proved
(**Fix 1**). (2) In §1.5 the sentence "A nice measure has infinite energy unless it is zero" is false: Lebesgue measure on a
unit square in a 2-plane is π-nice for s = 2 and has finite energy. The intended statement (nonzero nice **reflectionless**
measures have infinite energy) is true (**Fix 2**).

## 3. Numerical checks (evidence only)

**Independent scripts** (`code_audit2/`, written from the statements in the paper, not from `code/`; outputs saved next to
each script):
- `virial_and_kernel_checks.py`. (1) For random atomic measures with a gap, (d,s) = (3,1.0), (3,1.5), (4,2.0), (5,2.7),
  (7,4.2), the pairing computed from definition (1.1) with two different cut-offs ψ equals −½𝐄 − 𝐍 (Remark 3.3(a)) up to a
  relative error of at most 1.0e−16; 𝐍 is not symmetric for these non-reflectionless measures (asymmetry 0.15–0.48), so the
  symmetry in Proposition A has content. (2) (K2): largest ratio 0.99997 (sharp constant); (K3): smallest slack −3.8e−15
  (rounding). (3) The chain in the proof of Theorem C on random far fields: tr(𝐀𝐏) ≥ (k−s−1)(2/3)^{s+1}I (smallest ratio
  2.24), the bound for |q| (largest ratio 0.05), the bound for |G| (largest ratio 0.20), tr(𝐘𝐀𝐌) = tr(𝐀𝐏) (relative error
  1.3e−12). (4) The bound by 9|x−y|² in the proof of Proposition 7.1: largest ratio found 7.46.
- `flat_identity_semianalytic.py`. The identity (7.2) for a flat measure at distance h = ½ (ρ = 1, ρ₂ = 10), computed by
  one-dimensional reductions that differ from the paper's quadratures (s = 1: closed-form logarithms; s = 2: the potential
  of a uniform disk, 4L·E(r/L), with complete elliptic integrals). Sides agree to 8.9e−16 (s = 1) and 7.6e−11 (s = 2); the
  terms are 14.0310051354 and −13.1532743330 (s = 1) and 101.0112544489 and −95.8087530613 (s = 2), identical to §9.2(b) to
  all printed digits. The exact cross energy X for the plane (s = 2, p on the plane, ρ = 1), from disk-disk interaction
  energies: X/ρ₂ = 57.556, 68.910, 74.090, 76.562 for ρ₂ = 8, 16, 32, 64 (limit 8π² ≈ 78.96). The paper's Monte Carlo values
  (57.34, 69.01, 74.26, 76.47, printed as "≈57, 69, 74, 76") agree within 0.4%. Left side of (7.3): π²/4.
- `constants_sympy.py`. Theorems B and C, Remark 5.1, Proposition 7.1, Remark 7.4 (= π² at s = 2), Corollaries 7.6, 7.7, 7.9
  (threshold equals η₀ at κ = sΛ/D + 2), Remark 7.10(a), log 2/log 4 = ½: all as printed.

**The paper's scripts** (`code/`): re-run from a /tmp copy. All three outputs are identical to the shipped
`*_output.txt`, and the numbers quoted in §9.2 and in STATUS.md match them (relative error 1.54e−14 < 2·10⁻¹⁴; 57, 69, 74, 76;
1.67e−15 and 8.15e−12; 14.031, −13.153, 101.011, −95.809; largest ratio 7.95). §9.2 correctly says that the numerics are
evidence only, and no proof uses them.

## 4. Literature, credits, bibliography

**Credits (§1.5): accurate, apart from Fix 3.**
- The trace identity 𝓔(µ) = 0 for reflectionless measures with finite energy is credited to [JN2, Prop. 10.2] ("more
  precisely, its proof"). This is right: the proof (pp. 27–28) tests x_j and sums over j. The vector identities are the
  columns of 𝐄 = 0, so "the full matrix version follows from the same argument" is a fair credit.
- Infinite mass (Lemma 2.4) is credited as known, following at once from [JN2, Prop. 10.2]. Infinite energy is attributed to
  [JN2, §1.3, p. 5], whose bullet says that reflectionless measures for the s-Riesz transform satisfying the growth condition
  have "infinite energy". Both credits are accurate.
- The positivity of div K for s < d−1 is linked to [JN2, Lemma 9.3] (p. 24); checked.
- Proposition A, Theorems B, C and Corollary D are called "new as far as we can tell" and "short derivations from the virial
  mechanism of [JN2, §10]"; the routine items are called routine. This is appropriately modest and consistent with what I
  found.
- **[CLL]** (arXiv:2609.32179v1, checked in the PDF, kept in /tmp). Title, authors (Lu Chen, Haolin Liu, Hongyu Liu) and date
  (2026-09-26) are right. Theorem 1.1's hypotheses are an integer n, µ(B(U,r)) ≤ A₀rⁿ (1.2), µ(B(O,r)) ≥ a₀rⁿ for r ≥ R_*
  (1.3), and finite orthogonal energy (1.4) for an n-plane P, with conclusion supp µ ⊂ b + P. The sentence "The proof uses the
  coordinate tests and normalized cutoff functions of [7, Section 10]", where [7] is JN2, is described correctly. **One
  inaccuracy:** CLL Definition 2.1 calls µ reflectionless only if the symmetric truncations of the Riesz transform are
  uniformly bounded on L²(µ), in addition to the Jaye–Nazarov identity ("The operator bound is an additional standing
  condition specifying the class considered here"). The paper defines "reflectionless" without L² boundedness ("No
  L²(µ)-boundedness is assumed", §1.2) and then says that CLL's theorem holds for "a reflectionless measure". That states a
  stronger theorem than CLL prove (**Fix 3**). STATUS.md item 7 notes the omission; I consider it a required correction,
  because the task asks for an accurate description and the omission changes the scope of the cited theorem.
- **"No work on Question 10.4" (§1.3, §1.5).** Independent check: a citation index lists 15 works citing JN2 (the same count
  as hostile §N). An arXiv title search for "reflectionless" (the 50 most recent of 139 hits, 2021–2026) finds only two
  mathematics papers on measures: [CLL], and one on Jacobi-matrix (spectral) reflectionless measures on Widom sets, which is
  a different notion. Nothing addresses Question 10.4 or lower growth bounds. JN2 has only arXiv v1. The claim is consistent
  with what I found.

**Bibliography: correct.** Three entries.
- [JN1]: J. Anal. Math. 135 (2018), no. 2, 599–638, doi:10.1007/s11854-018-0047-6 (Crossref, exact; the title "general
  theory" matches both Crossref and the arXiv v1 title page).
- [JN2]: J. Eur. Math. Soc. 21 (2019), no. 2, 549–583, doi:10.4171/JEMS/844 (Crossref, exact; the Crossref issue date is
  2018-11-02, and volume 21 is the 2019 volume).
- [CLL]: as above, cited as a preprint with its version.
- The arXiv versions are named, and the entries say that all cited numbers refer to them; I checked those numbers (§1 above).

## 5. Form: author line, metadata, acknowledgment, compilation

- **Author line:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no affiliation, address or e-mail.
  `\NoCaseChange` compiles (kernel command). In the PDF text the line appears on p. 1 and in the six even-page running heads.
  **PDF metadata** (pdfinfo, shipped and rebuilt PDFs): Author "Curated by Paata Ivanisvili", Title = the paper title,
  Creator and Producer empty. Correct.
- **Acknowledgment:** an unnumbered "Acknowledgments" subsection immediately before the bibliography, consisting of exactly
  the prescribed sentence (verified character by character in main.tex and in the PDF text). A case-insensitive search of
  main.tex, the PDF text and `code/` for company, product and lab names, and for "agent" and "bot", finds only this sentence.
  Correct; it is the only such mention.
- **Compilation:** I copied main.tex alone to /tmp/audit2_rg/build and ran four pdflatex passes (nonstopmode,
  halt-on-error). Every pass exited 0. The log has no LaTeX or package warnings (the only match for "warning" is the package
  name infwarerr), no undefined references or citations, and no over- or underfull boxes. The PDF has 13 pages. Its
  pdftotext output is identical to that of the shipped main.pdf, the byte sizes are equal (421351), and the files differ only
  in /CreationDate, /ModDate and /ID.
- **Agreement with STATUS.md:** the md5 sums of main.tex (6e4c3e22…) and main.pdf (864eec0e…), the page count, title, short
  title, author line, metadata, structure, numbering map, the applied fixes F1–F5 and S1, and the reproducibility section
  all agree with STATUS.md.

## 6. Required fixes

All four are local text edits. None changes a theorem statement or a proof's logic. Line numbers refer to main.tex with
md5 6e4c3e22eac31e30c8460d3b9045794f. Each "Replace" string occurs exactly once. I applied all four to a /tmp copy: four
pdflatex passes give no warnings and no over- or underfull boxes, and the paper still has 13 pages.

**Fix 1 (abstract, l. 61, second-to-last sentence).** The light-annulus result is proved only with a worse constant.
- Replace: `If the annulus is light rather than empty, the same conclusion holds as long as the annulus carries at most a
  fraction of order $D/\Lambda$ of the mass of the inner ball, where $D$ is the density of the inner ball.`
- By: `If the annulus is light rather than empty, a similar conclusion, with a worse constant, holds as long as the annulus
  carries at most a fraction of order $D/\Lambda$ of the mass of the inner ball, where $D$ is the density of the inner ball.`

**Fix 2 (§1.5 "Method and relation to earlier work", l. 200, fourth sentence).** The current sentence is false for
non-reflectionless measures.
- Replace: `A nice measure has infinite energy unless it is zero, and the coordinate functions cannot be used globally.`
- By: `A nonzero nice reflectionless measure has infinite mass (Lemma~\ref{lem:infinite}) and infinite energy
  \cite[\S1.3, p.~5]{JN2}, so the coordinate functions cannot be used globally.`
- (The new sentence is true for all nonzero Λ-nice reflectionless µ, finite or not. If 𝓔(µ) < ∞, letting ρ₂ → ∞ in (7.2)
  gives ½𝓔(µ|B̄(p,ρ)) ≤ (9/2)∫_{|x−p|>ρ}∫|x−y|^{1−s}dµ(y)dµ(x): the integrands are dominated by 9|x−y|^{1−s}, and the right
  side of (7.2) is O(1/ρ₂). Letting ρ → ∞ then gives 𝓔(µ) = 0.)

**Fix 3 (§1.5, l. 202, description of [CLL]).** CLL's notion of reflectionless includes an L² bound that the paper's notion
does not.
- Insert, between `... its proof uses the coordinate tests and cut-off functions of \cite[\S10]{JN2}.` and `That theorem
  assumes a lower bound of the kind asked for in Question~10.4 rather than proving one;`, the sentence: `In \cite{CLL},
  reflectionless measures are in addition required to have uniformly $L^2(\mu)$-bounded truncated Riesz transforms
  \cite[Definition~2.1]{CLL}, a condition not assumed here.`
- STATUS.md item 7 and its Credits paragraph should then be updated to match.

**Fix 4 (§6, proof of Corollary D(ii), l. 417).** The strict inequality fails when D_j = 0.
- Replace: `then $\mu(\bB(p,t))=\mu(\bB(p,b_j))$ and $D(p,t)<D_j$.`
- By: `then $\mu(\bB(p,t))=\mu(\bB(p,b_j))$ and $D(p,t)\le D_j$.`

## 7. Optional suggestions (not required)

1. §1.4, paragraph after Corollary D (l. 172): "are nice and can have any growth rate" could read "are nice and can have any
   growth rate up to $R^s$, for instance $R^a$ with $0<a\le s$, or $\log R$". Example 6.1 shows exactly this, and nice
   measures cannot grow faster than R^s.
2. Lemma 2.4 or §1.5: the argument in the note to Fix 2 (Proposition 7.1 with ρ₂ → ∞, then ρ → ∞) shows directly that a
   nonzero Λ-nice reflectionless measure has infinite energy. It does not rely on the written, finite-measure proof of
   [JN2, Prop. 10.2]. It could be added as a two-line remark if wanted.
3. §9.2(a): the exact values X/ρ₂ = 57.56, 68.91, 74.09, 76.56 (limit 8π² ≈ 78.96), computed from disk interaction energies,
   could accompany the Monte Carlo values, which agree with them within 0.4%.

## Re-review of revision 1

Reviewed: `main.tex` md5 00953388ee6fb597b30dcfd38bf2bc40 and `main.pdf` md5 d2919194a3e6cec8b537f4f8e3b6e2ad (13 pp.),
against the audited draft in commit efbbcda (`main.tex` 6e4c3e22…). I read `REVISIONS.md` but not `AUDIT_paper_1.md`.

**Verdict: PASS.**

- **Only the five documented edits changed.** `git diff efbbcda -- main.tex` touches exactly five lines (61, 200, 202, 417,
  548). Applying the five replacements listed in `REVISIONS.md` to the draft reproduces revision 1 byte for byte (60870
  characters). So no statement, constant, label, number or other text changed, and the numbering is unchanged.
- **Fix 1 (abstract, l. 61): correctly applied, with the other auditor's wording.** The revision reads "a similar
  conclusion, with a larger constant, holds" instead of my "with a worse constant". This wording is correct and at least as
  precise. The only explicit constant in the abstract is s(s+1)2^{2s+1}. It multiplies the bound for the cluster mass and
  divides the density factor Γ/(s(s+1)2^{2s+1}), so a larger constant weakens both statements, and the weaker statement is
  what is proved:
  - for Γ ≥ 4: Corollary 7.9 with ρ₂ = 2Γρ gives S(p,Γρ) ≥ Γ/(s(s+1)2^{2s+5})·D(p,ρ) whenever
    µ(B̄(p,Γρ)∖B̄(p,ρ)) ≤ η₀µ(B̄(p,ρ));
  - for 2 ≤ Γ < 4: the same bound holds trivially, because S(p,Γρ) ≥ Γ^{−s}D(p,ρ) and Γ^{s+1} < 2^{2s+2} ≤ s(s+1)2^{2s+5}.
- **Fix 2 (§1.5, l. 200): my text, verbatim.** The citation is accurate. [JN2, (1.1)] is µ(B(x,r)) ≤ r^s, and [JN2, §1.3]
  states that reflectionless measures satisfying (1.1) have infinite energy. Since µ ↦ µ/Λ preserves reflectionlessness, this
  covers every nonzero Λ-nice reflectionless measure. The argument in the note to Fix 2 in §6 also proves it directly.
- **Fix 3 (§1.5, l. 202): my text, verbatim,** inserted at the specified place: after the sentence on the proof of
  [CLL, Theorem 1.1] and before "That theorem assumes …". It renders as "[CLL, Definition 2.1]".
- **Fix 4 (§6, proof of Corollary D(ii), l. 417): applied exactly** ("D(p,t) ≤ D_j").
- **Additional change in Remark 8.2(a) (l. 548): correct; it introduces no error.** The text "is at most ½ < s/2" became "is
  at most ½, which is less than s/2 for s > 1". Indeed a₀ ≤ ½ (Theorem E), and ½ < s/2 holds exactly when s > 1. §8 allows
  s = 1, where the old strict inequality failed. The following sentence is unchanged and still correct.
- **Observation (no change needed).** The chain "a₀ ≤ ½ < s/2" still appears after Theorem E (l. 197) and in §1.6 (l. 205).
  Both refer to (P′) and Question 10.4, which §1.3 states for 1 < s < d−1, so both are correct as they stand.
- **Compilation.** I copied main.tex alone to /tmp/audit2_rg/rev1 and ran four pdflatex passes. Each exited 0. There are no
  warnings, no undefined references or citations, and no over- or underfull boxes. The PDF has 13 pages, and its metadata are
  correct: the paper title, Author "Curated by Paata Ivanisvili", empty Creator and Producer.
- **Agreement with the shipped PDF.** The pdftotext output of my build is identical to that of the shipped main.pdf, and the
  byte sizes are equal (421839). Pages 6–13 begin as in revision 0; p. 5 absorbs the two added lines. The author line and the
  acknowledgment are unchanged, since they lie outside the five edited lines.
- **STATUS.md.** The md5 values it records for revision 1 (main.tex 00953388ee6fb597b30dcfd38bf2bc40, main.pdf
  d2919194a3e6cec8b537f4f8e3b6e2ad) match the files, and the revision-0 values are recorded correctly. STATUS.md and
  REVISIONS.md give this report's md5 as 8fca69463c754c1ee408c8eab3e964b4, its value before this section was appended.
