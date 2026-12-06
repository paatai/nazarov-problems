# Referee audit of `paper/flotation-continuum/main.tex` (Paper Auditor #1)

## VERDICT: PASS WITH MINOR REVISIONS

Every statement and proof in the paper was checked line by line and found correct. That includes the four items singled out for special care:

- uniqueness of α(s) on the whole interval J₀;
- the mixed Lemma 5.1, with fixes F1–F3 incorporated;
- the crossing lemma in §8.1;
- the alternative non-equivalence argument in Remark 7.5.

Theorem 1.1 and Corollary 1.2 state exactly what is proved. All quotations from ANRSY are verbatim and correctly located. All ANRSY results are used within their hypotheses. Every reference exists, and every reference except one locator has been verified to support its claim (see R8). The writing rules are satisfied, and the paper compiles cleanly.

The required changes below are local corrections to wording and citations. None of them affects the validity of any result.

Independence: `AUDIT_paper_2.md` was not read. No git write command was run. The only file written in the repository is this one.

Sources consulted:

- `data/pdf/P144.txt`, with a page map built from its running heads (pp. 93–108);
- `targets/flotation-continuum/` (AUDIT, NOTE, constructor_A/B, audit_hostile_A/B, blind_reconstruction);
- the Werner–Ye arXiv PDF (arXiv:0911.0642);
- Crossref and OpenAlex metadata for every DOI;
- the archive.org catalogue record for Whyburn's book.

---

## Required changes

**R1. §6, line 416. The statement about where Lemma 5.1 is used is false.**
- Current text: "estimate (c) is the new information, and it is the only place where Lemma 5.1 is used."
- Problem: Lemma 5.1 is invoked in the proof of Proposition 6.1(a), for the bound ‖𝔐‖ ≤ Cs^{3/2}|α'−α''| (line 397). Part (c) uses Lemma 5.1 again, both through (a) and through Π_l𝔐. Section 8.2(1), line 550, correctly speaks of "the bound for 𝔐 in the proof of Proposition 6.1(a)", so the two passages contradict each other.
- Replace with: "estimates (a) and (c) are the new information; Lemma 5.1 is used only to bound 𝔐 in the proof of (a), and that bound is reused in (c)."

**R2. §5 Step 5, lines 359–363. The min formula is stated for too many δ.**
- Current text: "For δ∈(0,vol₂K), ρ_δ(φ)=min_{|θ−φ|<π/2} t_ρ(θ,δ)/cos(θ−φ) [p. 99], the minimum being attained because t_ρ(·,δ)>0 is continuous."
- Problem: for general δ the levels t_ρ(θ,δ) need not be positive. For δ > ½vol₂K they are negative and K_δ is empty, so neither the formula nor "t_ρ(·,δ)>0" holds. The proof only uses δ = δ(α) with α ∈ I.
- Replace with: "For δ=δ(α), α∈I, Step 2(b) gives t_ρ(·,δ) ≥ cos α^* − κΓ ≥ ½cos α^* > 0, and ρ_δ(φ)=min… [p. 99]; the minimum is attained because t_ρ(·,δ) is continuous and positive."

**R3. §5 Step 4, line 357. The C¹ claim is attributed to the wrong step.**
- Current text: "by Step 2(b) both δ↦t_ρ(θ,δ) and δ↦cos α(δ)+T_{α(δ)}(ρ−1)(θ) are C¹ on [δ'',δ']".
- Problem: Step 2(b) concerns only t_ρ, and only near each δ(α). The second function is C¹ for a different reason: the explicit formula for (d/dα)T_αf in Step 3, plus the smoothness of δ ↦ α(δ).
- Replace with: "By Step 2(b), applied at every α∈[α'',α'], δ↦t_ρ(θ,δ) is C¹ on [δ'',δ']; δ↦cos α(δ)+T_{α(δ)}(ρ−1)(θ) is C¹ by the formula for (d/dα)T_αf in Step 3."

**R4. §1.4, line 107, and (G1), line 201. The logic of uniqueness is misstated.**
- Line 107 says "Uniqueness needs strict monotonicity of E(s,·)". This is not true: uniqueness of a zero does not require monotonicity.
- Line 201 says "Uniqueness follows from strict monotonicity". This omits the second ingredient. Proposition 6.2 uses monotonicity only on J, together with |E(s,·)| ≥ (m_*−C₆√s)s on J₀∖J.
- Replace both with: "We obtain uniqueness from strict monotonicity of E(s,·) on a fixed neighbourhood J of α_l, together with a lower bound for |E(s,·)| on J₀∖J (Proposition 6.2). Monotonicity is not implied by E=μ_l s+O(s^{3/2})."

**R5. Remark 7.5, line 523. One step is unjustified.**
- The inequality (s'/s''−1)‖ρ_{s''}‖ ≥ (s'−s'')/(2s'') silently uses ‖ρ_{s''}‖ ≥ ½.
- Add: "since ‖ρ_{s''}−1‖ ≤ 2s'' ≤ ½ by Lemma 4.2, so ‖ρ_{s''}‖ ≥ ½".

**R6. Lines 95 and 107 versus line 116. The norm notation is inconsistent.**
- Theorem 1.1(iii) and §1.4 use ‖·‖_∞, but only ‖f‖ = sup|f| is defined (line 116).
- Either define ‖·‖_∞ as the sup-norm in §1.3, or write ‖·‖ throughout and note in §2.1 that ‖·‖ = ‖·‖_∞.

**R7. Line 138. The citation covers more than ANRSY states.**
- Current text: "|Π_l f| ≤ (4/π)‖f‖ and ‖P‖ ≤ 3 [p. 104]".
- Problem: ANRSY p. 104 states only "‖P‖_{C_l→C_l} ≤ 3 regardless of l", by bounding the projection by 2. The (4/π) bound is the paper's own.
- Replace with: "Then |Π_l f| ≤ (4/π)‖f‖, hence ‖P‖ ≤ 1+4/π ≤ 3 (cf. [p. 104])."

**R8. Line 539. The locator "(9.3)" in Whyburn's book must be verified by the author.**
- The book exists: Princeton University Press, 1958, xii+119 pp. (archive.org record `topologicalanaly0000whyb`).
- I could not check "(9.3)" itself. The archive.org copy is access-restricted, web search was unavailable, and the project files cite no locator (constructor_B B13; blind_reconstruction Lemma 7.2).
- The author must confirm "(9.3)" against the book, or drop the locator. The lemma as stated is used correctly: Z is compact metric, and Z∩({a}×[c,d]) and Z∩({b}×[c,d]) are disjoint closed sets.

## Optional improvements (not required)

- **O1 (line 378).** Replace "with Γ=2s and Λ=C_Λ√s" by "with Γ ≤ 2s and Λ ≤ C_Λ√s". Lemma 5.1 is stated with Γ=‖ρ−1‖ and Λ=Lip ρ. Its proof uses only these as upper bounds, and the right side of (5.1) is increasing in both, so the substitution is legitimate; saying so avoids the question.
- **O2 (§8.1, lines 535 and 545).** "Proposition 6.1(e) does not use Lemma 5.1" is true of the proof. However, the proposition is stated on [0,s₃], and s₃ is defined through the constants Γ₀, Λ₀ of Lemma 5.1. For a truly independent route, note that (b), (d) and (e) hold on [0,s₂'] for any s₂' ≤ s₂ with 2s₂' < γ₀, and choose s_* in that range.
- **O3. Notation clashes:**
  - k is both the index in l=4k+1 and the Fourier index in μ_k and T_α cos kθ;
  - δ' is both the derivative (line 122) and δ(α') (lines 349, 535);
  - α(δ) is the inverse function at line 329, but α(s) is the bifurcation angle;
  - R is the rotation, the remainder terms, and the radius in Lemma 4.1;
  - Q is the convex set in Lemma 4.1, the operator Q_σ, and the rectangle in §8.1;
  - T is both T_α and the affine maps;
  - M is M(θ), M₁ and M₂, and a matrix;
  - κ is defined twice (lines 257 and 290); the two values agree when I=J₀.
- **O4 ((G2), line 203).** "Compositions with reflections must also be allowed" is stronger than needed. K_s is symmetric with respect to the x₁-axis. So if λU with U a reflection maps K_s onto K_{s'}, then so does λUσ, where σ is that symmetry, and λUσ is a rotation followed by a dilation. ANRSY's "combination of rotation and dilation" is therefore correct as an existence statement. What it lacks is a proof that T must be a similarity, and Lemma 7.1 supplies that. Suggest rephrasing accordingly.
- **O5 (§8.2(2), line 552).** "Evenness in s is expected:" undersells the remark. The symmetry ρ_{−s,α}=ρ_{s,α}(·+π/l), E(−s,α)=−E(s,α) is fully proved by the argument given. The map V: f↦f(·+π/l) preserves C_l and B₁, commutes with F_α, S_α and P, and satisfies Π_l∘V=−Π_l. Combined with uniqueness, this gives α(−s)=α(s) for the construction extended to s<0. Suggest "This is consistent with the following exact symmetry: …".
- **O6 (line 65).** ANRSY Theorem 1.1 requires D to lie in a compact interval I⊂(0,½), with γ depending on I. Add "(for D in a fixed compact subinterval of (0,½))" after "close to the disk".
- **O7 (line 545).** "Let 0<s'<s_* with 2s'≤s_*" can simply read "Let 0<s'≤s_*/2".
- **O8 (line 539).** Add "a<b" to the crossing lemma. It is needed for M₁∩M₂=∅; the case a=b is trivial.
- **O9 (line 515).** ANRSY's intermediate-value neighbourhood is unspecified ("a small neighborhood of α_l", p. 107). Suggest "any such neighbourhood contained in J₀ (which can be arranged by shrinking it)".
- **O10 (line 592).** "Princeton Univ. Press" is a publisher name inside a bibliographic entry. That is acceptable as bibliographic data. Under a literal reading of the rule, write "Princeton, NJ, 1958" instead.

---

## 1. Mathematical correctness (line by line)

### §1 and the abstract
The abstract's claims match the body, including "locally Lipschitz" for α(·): the bound is C|Δs|/√max on (0,s₀] and C√s at 0.

The numerical values in Corollary 1.2 were recomputed for l=5:

| Quantity | Computed value |
|---|---|
| β₅ | 0.745652 |
| α₅ | 1.421666 |
| μ₅'(α₅), both closed forms of Lemma 2.4 and a finite difference | −1.652643 |
| cos α₅ | 0.148578 |
| δ(α₅)/π | 0.405761 |

All match the values in the text.

### §2
- **Definitions.** μ_k and the definitions of C_l, C_l', Π_l and P agree with ANRSY p. 104.
- **(E1)** is correct.
- **(E2)** is correct: ‖T_α‖=α/sin α ≤ π/2, and identity (2.3) was re-derived.
- **(E3)** is correct.
- **Fact 2.1** matches ANRSY Claim 2.1 (p. 96), and its consequences match pp. 99 and 102.
- **Fact 2.3** matches ANRSY Lemma 2.3 (p. 97): same hypotheses and the same Q_σ.
- **Sup-norm form (2.4).** It follows from Q_σ|f| ≤ 4σ‖f‖ and Γ‖f‖_{L¹} ≤ 2π√Γ‖f‖ (using Γ<1), with L'=L(2π+4L). It agrees with ANRSY's own form on p. 104.
- **Fact 2.2** is ANRSY Claim 4.1, quoted verbatim.
- **Choice of γ₀.** The condition πγ₀(1+γ₀) < 2 sin a₋ cos a₊ gives Fact 2.1's hypothesis for every α∈J₀ and every Γ<γ₀.
- **Lemma 2.4** is correct:
  - sin lα=cos β because l≡1 (mod 4);
  - ψ'>0 because 2β/l<π/5;
  - both expressions for μ_l'(α_l) were re-derived.

### §3
- **Lemma 3.1.**
  - Contraction constant: 3M_SL₀(s₁+r₁)^{1/2}=L₁(s₁+r₁)^{1/2} ≤ ½.
  - Starting point: ‖H(0)‖ ≤ L₁s^{3/2}, by (2.4) with Γ=s.
  - Invariance of B₁: ‖H(φ)‖ ≤ L₁s^{3/2}+½‖φ‖ ≤ r₁, and the ball of radius 2L₁s^{3/2} is also invariant.
  - Fact 2.1 applies because ‖ρ_j−1‖ ≤ s₁+r₁ < γ₀.
  - Part (b) and its converse are correct.
- **Identification with ANRSY.** ANRSY's ball has radius 2L(α,l)s^{3/2}, so it lies inside B₁ for small s, and the fixed points coincide.
- **Lemma 3.3 and (3.2)** are correct.

### §4
- **Lemma 4.1.**
  - Support line: ⟨p,n⟩ ≥ r gives cos ψ ≥ r/R.
  - Key inequality: cos(Δ−ψ) ≥ cos ψ(cos Δ−τ₀|sin Δ|).
  - Equality case: for the square, ρ'(π/4−)=√2.
- **Lemma 4.2.**
  - Γ ≤ s+2L₁s^{3/2} ≤ 2s.
  - |E| ≤ (4/π)(2+π/2)Γ, using L₀√Γ ≤ 1.
  - κΓ ≤ (cos a₊)/9.
  - (1+y)/(1−y) ≤ 1+(9/4)y ≤ 1+(8/3)y, and (1+8y/3)²−1 ≤ 6.2y ≤ 7y.
  - R=t₊ ≤ 10/9 ≤ 2.
  - The Lipschitz bound then follows from (4.1).
  - The remark after the lemma, that (4.1) holds at every fixed point and not only at zeros of E, is correct and essential.

### §5: the mixed Lemma 5.1 (special care)

**Fixes F1–F3 are incorporated.**
- **F1 (line 316).** The condition is |θ−θ₀| ≤ c'/2. Then the support of h_{θ,t} lies in I₀, since α+w+c'/2 ≤ π/2−3c'/2. Also |φ−θ| ≤ π/2−c'/2 on I₀.
- **F2 (line 304).**
  - cos(α−w) ≥ cos α+w sin(α_*/2), by the mean value theorem on (α−w,α)⊂[α_*/2,π/2).
  - (1−Γ)(cos α+2(1+2κ)Γ) ≥ cos α+(1+4κ)Γ−2(1+2κ)Γ², and this exceeds cos α+2κΓ exactly when Γ<½.
- **F3 (line 322).** The letters b± are now used, so there is no clash with the endpoints a± of J₀.

**Step 1.**
- The windows lie in [α_*/2, π/2−2c'], because C_wΓ₀ ≤ min{α_*/2, 2c'}.
- On the windows, g' ≤ Λ₀−¾ sin(α_*/2) = −c_g.
- Signs outside the windows: in the inner region, see F2 above; in the outer region, cos α−cos(α+w) ≥ w sin α_*.
- The chord length is at least sin α_*, and (c) holds.

**Step 2.**
- Cavalieri's principle gives ∂_tA=−ℓ.
- The polar formula (5.2) is correct.
- Dominated convergence gives ∂_θA=∫t²sec²tan = (ρ₊²−ρ₋²)/2.
- The implicit function theorem and the identification of its solution with t_ρ are correct.
- |ρ₊²−ρ₋²| ≤ 5Γ, and C₁=3/sin α_*.

**Step 3.** All four expansions were re-derived.
- A = ½∫ρ²−tℓ/2.
- b± = −(τ−r± cos α)/sin α+O(Γ²).
- The terms containing r± cancel exactly, and −τ(1+sin²α−cos²α)/sin α = −2τ sin α. This gives (3c).
- For (3d): (d/dα)T_αf = −cot α·T_αf+(f(θ+α)+f(θ−α))/(2 sin α) and dα/dδ = 1/(2 sin²α). The two sides of (3d) then agree term by term up to O(Γ²+ΛΓ).

**Step 4.**
- All three bounds hold.
- For the third bound: the first term of (2.3) varies by at most 2|c(α')−c(α'')|Γ|θ−φ|, and the second by at most 2c(α'')Λ|θ−φ||Δα|.
- Only the attribution needs fixing (R3).

**Step 5.**
- C₂=π²C₁/cos α^* is correct.
- This uses 1−cos d ≥ 2d²/π², and t(φ) ≥ ½cos α^* from κΓ₀ ≤ ⅛cos α^*.
- The range of δ needs fixing (R2).

**Step 6.**
- The two-sided comparison of minima is correct.
- sec x−1 ≤ x² for |x| ≤ 1.
- The conclusion follows.

**Conclusion.** Lemma 5.1 is correct, with constants depending only on I.

### §6: uniqueness of α(s) on all of J₀ (special care)
- **Proposition 6.1.** Parts (a)–(e) were re-derived.
  - The decomposition (6.1) holds.
  - P(dF_{α'}−dF_{α''})cos lθ = 0, and Π_l dF_α φ = 0 for φ∈C_l'.
  - Parts (b) and (d) use only (2.4) and (3.2).
  - Part (e) is (d) with s''=0.
- **Proposition 6.2.**
  - Monotonicity on J follows from 6.1(c) and μ_l' ≤ −c₀.
  - The signs at the endpoints follow from 6.1(e) and |μ_l(α_l∓η)| ≥ c₀η.
  - E has no zero on J₀∖J because m_*>0. This holds since α_l is the only zero of μ_l in (π/2−π/(2l), π/2) ⊃ J₀, and {α∈J₀ : |α−α_l| ≥ η} is compact and nonempty.
  - Hence E(s,·) has exactly one zero in J₀, it lies in the interior of J, and |α(s)−α_l| ≤ (C₆/c₀)√s.
  - The final assertion follows from the converse in Lemma 3.1(b).
- **Order of constants.** There is no circularity: η₀ (that is, J₀) → M_S, γ₀, L₀ → L₁ → s₁, r₁ → s₂, C_E, C_Λ → Γ₀, Λ₀, C₅ (for I=J₀) → s₃ → C₆ → c₀, η, m_* → s₀. C₆ does not depend on s₀.

### §7
- **Lemma 7.1** is correct; it uses Θ(MK)=|det M|·MΘ(K)Mᵀ.
- **Proposition 7.3.**
  - (a): (c₀/2)s'|Δα| ≤ C(√s''+√s')|Δs|.
  - (b): s'^{3/2}·|Δs|/√s' = s'|Δs|.
  - (c): vol₂ K_s ≥ π(1−2s)², and δ(a₊) < π/2.
  - (d): the l-th coefficient of ρ_s(·+π) is −s for odd l.
  - (e): truncation along rays gives the Hausdorff bound.
- **Lemma 7.4.**
  - Under a rotation, ĉ_k ↦ λe^{−ikω}ĉ_k; under a reflection, ĉ_k ↦ λe^{−2ikω}·conj(ĉ_k).
  - ĉ_l=s/2 and ĉ₀=1+m_s.
  - The algebra for ν(s')−ν(s'') was re-derived.
- **Proof of Theorem 1.1 and Corollary 1.2** is correct. Cardinality: the curve gives at least continuum many classes, and there are at most continuum many classes of planar convex bodies.
- **Remark 7.5 (special care)** is correct.
  - A reflection is reduced to a rotation using that ρ_{s''} is even.
  - e^{−ilψ}=s'/(λs'')>0 forces e^{−ilψ}=1 and λ=s'/s''.
  - Then ψ∈(2π/l)ℤ, so ρ_{s''}(·−ψ)=ρ_{s''} and ρ_{s'}=(s'/s'')ρ_{s''}.
  - This contradicts the 2-Lipschitz bound when s''<¼.
  - Only the justification of ‖ρ_{s''}‖ ≥ ½ is missing (R5).

### §8.1: topological route and crossing lemma (special care)
- **Joint continuity.**
  - The dilation identity ρ_{t²δ}=t(t^{-1}ρ)_δ is exact; it is the same as ANRSY p. 106.
  - The first term is at most 2|t−1|, by Fact 2.1 (t₊ ≤ 2).
  - The second term is at most C|t−1|, by (2.4), as long as ‖t^{-1}ρ−1‖<γ₀.
  - |t−1| ≤ C|Δα| on J₀, and subdivision handles large |Δα|.
  - Combined with (3.2) and (2.4), this gives joint Lipschitz continuity.
- **The crossing lemma is complete and correct.**
  - Z=f^{-1}(0) is a compact metric space.
  - The sets Z∩(left side) and Z∩(right side) are disjoint and closed (this needs a<b; see O8).
  - Whyburn's lemma gives Z=Z₁⊔Z₂. Nonemptiness of the two sets is not needed: if one is empty, take Z₁=∅.
  - M₁∩M₂=∅. For example, (left side)∩Z₂ ⊂ (Z∩left side)∩Z₂ ⊂ Z₁∩Z₂ = ∅.
  - g is continuous, equals −1 on M₁ and +1 on M₂.
  - Poincaré–Miranda applies to Φ=(g,−f): Φ₁ is −1 on x=a and +1 on x=b; Φ₂=−f is negative on y=c and positive on y=d. So Φ has a zero z.
  - But z∈Z⊂M₁∪M₂ forces |g(z)|=1, contradicting g(z)=0.
- **Counting.**
  - The signs on Q come from 6.1(e), provided C₆√s_*<c₀η.
  - N_l is continuous on the connected set 𝒞 by joint continuity.
  - So N_l takes every value in [s'/(1−ε), 2s'/(1+ε)].
- **Boundary-bumping sketch.** It is correct as an outline:
  - apply the crossing lemma to E/s on [0,s_*]×J;
  - at s=0 the only zero is α_l;
  - every component of 𝒵∖{(0,α_l)} accumulates at (0,α_l).

### §8.2
- The numerical values agree with `audit_hostile_A.md` (34.3s² and 0.452s²).
- Remark (1) is supported by `blind_reconstruction_A.md`, Lemma M.

## 2. Does the main theorem state exactly what is proved?

| Claim | Where it is proved | Status |
|---|---|---|
| l=4k+1 ≥ 5 fixed | Conventions; Lemma 2.4 uses l≡1 (mod 4) | ✓ |
| There exist s₀>0 and C<∞ | Prop. 6.2; s₀ is decreased in Prop. 7.3 and Lemma 7.4(c) | ✓ |
| (i) Exactly one zero in J₀; K_s^{D_s}=λ_sK_s; D_s∈(0,½) | Prop. 6.2(c), Prop. 7.3(c) | ✓ |
| (ii) Convex; l-gon symmetric; neither an ellipse nor centrally symmetric | Prop. 7.3(c),(d) | ✓ |
| (iii) \|α(s)−α_l\| ≤ C√s; ‖ρ_{s'}−ρ_{s''}‖ ≤ 2\|Δs\|; d_H ≤ 2\|Δs\|; \|Δα\| ≤ C\|Δs\|/√max | Prop. 7.3(a),(b),(e) | ✓ |
| (iv) Pairwise non-equivalent for s≠s' | Lemma 7.1(iii) and Lemma 7.4(a),(c); also Remark 7.5 | ✓ |
| Corollary 1.2 | (iii), (iv), cardinality, limits | ✓ |

The quantifiers are right. s₀ and C depend only on l and on the fixed choices (J₀ and the constants that follow), uniformly in s, s' and s''. The family is Lipschitz in the Hausdorff metric with constant 2 on [0,s₀]. Non-equivalence holds for every pair s≠s' in (0,s₀].

## 3. Quotations and use of ANRSY

Page locators were checked against the running heads of `P144.txt`.

| Item in the paper | ANRSY location | Status |
|---|---|---|
| Floating-body sentence and K^D=∅ for D∈(½,1) | p. 93 | verbatim |
| "The homothety conjecture in R² says …" | p. 94 | verbatim |
| Theorem 1.2 | p. 94 | verbatim |
| **The question:** "It is reasonable to expect … leave it to the interested reader." | p. 108; the last paragraph of §4 and of the paper | **verbatim, correctly located** |
| (G2) affine-step sentence | pp. 107–108 | verbatim |
| Claim 4.1 | p. 104 | verbatim |
| "the convex body of flotation preserves all symmetries" | p. 104 | verbatim |
| "centered at the origin and in the isotropic position" | p. 107; the isotropic-position trick is on p. 101 | ✓ |

Every other locator is correct:

- Claim 2.1 (p. 96) and Lemma 2.3 (p. 97);
- the min formula (p. 99) and the inclusions t₋B⊂K_δ⊂t₊B (p. 102);
- μ_k, β_l and α_l (p. 103);
- ‖P‖≤3, the sup-norm form, c(l)≠0, l=4k+1≥5 and C_l (p. 104);
- Claim 4.2 with radius 2L(α,l)s^{3/2} (p. 105);
- E(s,α) and the dilation identity (p. 106);
- E=μ_l s+O(s^{3/2}) and the intermediate value theorem (p. 107);
- "differing 10 times or more" and the ratio lying between s/2 and 2s (pp. 107–108);
- the disk solution λ=cos α (p. 94);
- "[CR73, Theorem 3.2]", which matches ANRSY's own "[3, Theorem 3.2, p. 171]" (p. 102).

ANRSY results are used only within their hypotheses:

- **Claim 2.1.** The hypothesis πΓ(1+Γ)/(2 sin α) < cos α holds at every use: through the choice of γ₀; through κΓ ≤ (cos a₊)/9 in Lemma 4.2; through κΓ₀ ≤ ⅛cos α^* in Lemma 5.1; and for t^{-1}ρ with t near 1 in §8.1.
- **Lemma 2.3.** Used only with I=J₀, 0<Γ<γ(J₀) and continuous radial functions (Γ=0 is trivial).
- **Claim 4.1.** Used only on J₀, which is how η₀ was chosen.
- **Claim 4.2.** Used only to identify the fixed points.
- **Min formula (p. 99).** Used only for δ=δ(α) (R2).
- **Dilation identity.** Exact, with no hypotheses.

## 4. References

All 11 entries are cited in the text, and no citation is undefined.

| Reference | Existence and bibliographic data | Support for the claim |
|---|---|---|
| ANRSY, Rev. UMA 69 (2026) no. 1, 93–108 | Crossref doi:10.33044/revuma.5089 (online 2025-12-09) ✓ | source paper ✓ |
| BL88, Mathematika 35 (1988) no. 2, 274–291 | Crossref ✓ | floating bodies, cited as in ANRSY [2] ✓ |
| CR73, ARMA 52 (1973) 161–180 | Crossref ✓ | "Theorem 3.2" is inherited from ANRSY [3, Thm 3.2, p. 171]; CR73's text was not checked |
| Ku97, AMM 104 (1997) no. 6, 545–550 | Crossref/JSTOR doi:10.2307/2975081 (starts p. 545) ✓ | proof of Poincaré–Miranda ✓ |
| Mi40, Boll. UMI (2) 3 (1940) 5–7 | no DOI; standard citation, matches constructor_B ✓ | Poincaré–Miranda ✓ |
| Ra71, JFA 7 (1971) 487–513 | Crossref ✓ | global bifurcation ("in the spirit of") ✓ |
| SW90, Math. Scand. 66 (1990) 275–290 | Crossref ✓ | convex floating body ✓ |
| SW94, Geom. Dedicata 49 (1994) no. 3, 335–348 | Crossref ✓ | sequence δ_k→0 with a common centre implies an ellipsoid ✓ (as stated in Werner–Ye p. 1); "goes back to SW94" ✓ (ANRSY p. 94: "first raised in 1994 (see [5])") |
| St06, BLMS 38 (2006) no. 5, 839–846 | Crossref ✓ | abstract (OpenAlex): "boundary of class C^{≥4} … for a sufficiently small δ, K_δ is homothetic to K iff K is an ellipsoid" ✓ |
| WY11, IUMJ 60 (2011) no. 1, 1–20 | Crossref, arXiv:0911.0642 ✓ | Thm 2: every convex body and δ≤δ(K), no smoothness ✓; Thm 1: (B_p^n)_δ=cB_p^n for 0<δ<\|B_p^n\|/2 iff p=2 ✓ |
| Wh58, Topological Analysis, Princeton UP 1958 | archive.org record ✓; the series number is not shown in the record but is standard | the lemma is standard; the locator "(9.3)" is **unverified** (R8) |

## 5. Writing rules
- The only author line is `\author{Paata Ivanisvili}`, with no address, e-mail or thanks. The PDF metadata has Author "Paata Ivanisvili" and empty Creator and Producer fields. The running heads read "PAATA IVANISVILI".
- Company names: a search of `main.tex` and of the PDF text finds "Grok" and "Cursor" only on line 557. That is the final line of the Acknowledgments, and it reads exactly "This work was done with Grok Bot and Cursor agents."
- The only other organization name is the publisher "Princeton Univ. Press" in [Wh] (see O10).

## 6. Compilation

The directory was copied with `cp -r` to `/tmp/audit_paper1` and, for a fresh rebuild, to `/tmp/audit_paper1_recheck`. Command: `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.

- latexmk exited with status 0.
- `main.log` contains no LaTeX or package warnings, no overfull or underfull boxes, and no undefined references or citations.
- The PDF has 12 pages.
- The `pdftotext` output is identical to that of the shipped `main.pdf`.

---

# Re-review of revised version

## FINAL VERDICT: PASS

All eight required changes (R1–R8) are made correctly. The new proof of the 4/π bound is correct. I found no new error in any changed passage. The revised paper compiles cleanly to 12 pages, and the shipped `main.pdf` matches the source. One optional wording suggestion is given below; it does not affect any statement.

What was reviewed:

- The revised `main.tex`, as committed in `7e43e67` and identical to the working tree. I compared it with the version of my first report (`f318abb`) and read all 31 changed passages in context.
- `REVISIONS.md`.
- ANRSY p. 104 (in `data/pdf/P144.txt`), for the ‖P‖ ≤ 3 sentence.
- The HathiTrust scan of Whyburn's book, for (9.3).

## Required changes

**R1 (line 416). Fixed.** The text now says that estimates (a) and (c) are the new information and that Lemma 5.1 is used only to bound 𝔐 in the proof of (a), a bound reused in (c). This matches the proofs: Lemma 5.1 is applied only at line 397, with its constants fixed at line 378. It also matches §8.2(1).

**R2 (Step 5, lines 359–363). Fixed.**
- The min formula is now stated only for δ = δ(α) with α ∈ I, and t = t_ρ(·, δ).
- Positivity is justified: Step 2(b) gives t ≥ cos α^* − κΓ, and κΓ₀ ≤ ⅛ cos α^* (line 292), so t ≥ ½ cos α^* > 0.
- The minimum is attained because t is continuous and positive. (The ratio t(θ)/cos(θ−φ) tends to +∞ at the ends of the interval.)
- The localization argument that follows uses the same bound t(φ) ≥ ½ cos α^* and is unchanged.

**R3 (Step 4, line 357). Fixed.**
- C¹ dependence of δ ↦ t_ρ(θ, δ) on [δ'', δ'] now comes from Step 2(b), applied at every α ∈ [α'', α'].
- The second function is C¹ by the formula for (d/dα)T_α f in Step 3 and the smoothness of α̂, which holds since dδ/dα = 2 sin²α > 0.
- The inverse of δ(·) is renamed α̂ (lines 327, 329, 347, 357). I re-derived the derivative at line 347: with dα̂/dδ = 1/(2 sin²α), the derivative in (3d) is −1/(2 sin α) − cos α T_α f/(2 sin³α) + (r₊⁰ + r₋⁰)/(4 sin³α), as stated.

**R4 (lines 107 and 201). Fixed.** Both passages now say that uniqueness comes from monotonicity on J together with a lower bound for |𝓔(s,·)| on J₀∖J. That is exactly the structure of Proposition 6.2. "Monotonicity is not implied by 𝓔 = μ_l s + O(s^{3/2})" is correct.

**R5 (Remark 7.4, lines 523–527). Fixed.**
- The new sentence is "Since s'' ≤ s₀ < γ₀ ≤ ¼, Lemma 4.2 gives ‖ρ_{s''} − 1‖ ≤ 2s'' ≤ ½, so ‖ρ_{s''}‖ ≥ ½."
- The chain checks out: s₀ ≤ s₃ ≤ s₂ ≤ s₁ (lines 421, 378, 257), s₁ < γ₀ by (3.1), and γ₀ ≤ ¼ is assumed in §2. Lemma 4.2 holds on [0, s₂] × J₀.
- The closing contradiction needs 1/(2s'') > 2, that is s'' < ¼, which is what line 527 says.

**R6. Fixed.** ‖f‖ = sup|f| is now defined in §1.3 (line 83) and recalled in §2.1 (line 116). No ‖·‖_∞ remains: the only `\infty` left in the source is in "C < ∞", "(0, ∞)" and "‖S_α‖ < ∞".

**R7 (line 138). Fixed, with a proof.** The proof is checked below. The attribution is now accurate: ANRSY p. 104 says "∥P∥_{C_l→C_l} ≤ 3 regardless of l (just because P can be written as the identity operator minus the projection to the l-th frequency, and the norm of the latter is not greater than 2)". The paper states its 4/π bound as its own and attributes only ‖P‖ ≤ 3 to ANRSY.

**R8 (line 541; bibliography, line 594). Fixed, and checked independently.**
- The citation now reads "[Wh58, Ch. I, (9.3)]".
- I read the public-domain, full-view scan at HathiTrust: item `mdp.49015000696162`, Whyburn, *Topological analysis*, Princeton, N.J., 1958, xii+119 pp. Page image 28 is book p. 12, with running head "CHAP. I INTRODUCTORY TOPOLOGY". It lies in §9, just before "10. Continua".
- Item (9.3) there reads, word for word: "If A and B are disjoint closed subsets of a compact set K such that no component of K intersects both A and B, there exists a separation K = K_a + K_b, where K_a and K_b are disjoint compact sets containing A and B, respectively."
- The paper uses it within its hypotheses: K = Z = f⁻¹(0), compact; A = Z ∩ ({a}×[c,d]) and B = Z ∩ ({b}×[c,d]), which are closed, and disjoint because a < b. The author's locator (Ch. I, §9, p. 12) is correct, so the "unverified" entry for [Wh] in §4 of my first report is resolved.

## The new proof of the 4/π bound (line 138): correct

- For f ∈ C(𝕋), |Π_l f| = (1/π)|∫_𝕋 f cos lθ dθ| ≤ (1/π)‖f‖ ∫_𝕋 |cos lθ| dθ.
- For every integer l ≥ 1, ∫₀^{2π} |cos lθ| dθ = (1/l)∫₀^{2πl} |cos u| du = 4. Hence |Π_l f| ≤ (4/π)‖f‖.
- Then ‖Pf‖ ≤ ‖f‖ + |Π_l f|·‖cos lθ‖ ≤ (1 + 4/π)‖f‖, and 1 + 4/π ≈ 2.273 < 3.
- This is consistent with ANRSY's "not greater than 2", since 4/π < 2.
- Both later uses are covered: L₁ = 3M_S L₀ in Lemma 3.1 uses ‖P‖ ≤ 3, and the bound |𝓔| ≤ (4/π)‖F_α(ρ) − F_α(1)‖ in the proof of Lemma 4.2 (line 264) uses |Π_l f| ≤ (4/π)‖f‖.

## Other changes: no new error

**New paragraph after Proposition 6.2 (line 434). Correct.**
- I recomputed the angles from (2.3): α₅ = 1.421666, α₂₅ = 1.541223, α₄₅ = 1.554370, and α₂₅ − α₅ = 0.119557. μ₂₅(α₂₅) and μ₄₅(α₄₅) vanish to machine precision.
- By (2.3), α_k = π/2 − β_k/k with β_k ∈ (0, π/2), so both angles lie in (π/2 − π/50, π/2), inside (π/2 − π/10, π/2). Since 25 = 4·6+1 and 45 = 4·11+1, Lemma 2.4 applies with l = 25 and l = 45 and gives μ₂₅(α₂₅) = μ₄₅(α₄₅) = 0.
- cos 25θ and cos 45θ lie in C₅', and dF_α cos kθ = μ_k(α) cos kθ. So dF_α has a kernel on C₅' at these angles. The conclusion of Fact 2.3 fails there, and J₀, which line 177 chooses to satisfy it, cannot contain them. Hence η₀ < α₂₅ − α₅ ≈ 0.1196.
- A sign scan of μ_{5m} for 2 ≤ m ≤ 80 on (π/2 − π/10, π/2) finds no zero below α₅; the zeros nearest α₅ are those for k = 25 and k = 45, as `REVISIONS.md` says.
- *Optional wording.* The paragraph proves that J₀ must be local, since it cannot reach α₂₅. It does not prove that zeros fail to be unique on larger intervals. "The interval J₀, and with it the uniqueness statement, is necessarily local in α" would say exactly what is proved.

**§8.1 (lines 539 and 547). Correct.**
- For s ≤ s₂ ≤ s₁, Lemmas 3.1 and 4.2 give ‖ρ_{s,α} − 1‖ ≤ min{2s, s₁ + r₁} < γ₀. So (2.5) and (3.2) apply, and the proofs of Proposition 6.1(b), (d) and (e) go through on [0, s₂] without Lemma 5.1.
- In the counting step, 0 < s' ≤ s_*/2 puts Q inside [0, s₂] × J₀, and |m_{s,α}| ≤ 2L₁(2s')^{3/2} ≤ 2L₁ s_*^{3/2} = ε on Q.

**Remaining edits, all correct:**
- Line 65 now restricts D to a compact subinterval of (0, ½). This matches ANRSY's Theorem 1.1 ("K^D = λK for some D ∈ I", with I ⊂ (0, ½) compact), and D is defined at line 59.
- Line 72 attributes the bifurcation technique to CR73 through ANRSY p. 102. That page says "the basic technique from bifurcation theory that we borrowed from [3, Theorem 3.2, p. 171]".
- (G2), line 203: composing with the symmetry of K_s in the first axis turns a similarity that includes a reflection into a rotation followed by a dilation. The missing step, that every affine bijection is a similarity, is now correctly attributed to Lemma 7.1.
- Line 122 now writes dδ/dα.
- Line 292: Γ₀ ≤ ¼ gives ρ ≥ ¾.
- Line 378: the right side of (5.1) is increasing in Γ and Λ.
- Line 517: the neighbourhood of α_l is taken inside J₀.
- Line 541: the crossing lemma now assumes a < b and c < d.
- Line 554 now reads "consistent with". The symmetry argument holds: rotation by π/l preserves C_l, commutes with F_α, S_α and P, and changes the sign of Π_l.
- The [Wh] entry (line 594) is unchanged apart from the publisher name, which was removed.

## Writing rules (re-checked)

- **Author.** The only author is "Paata Ivanisvili": `\author`, the running heads and the PDF Author field. The Creator and Producer fields are empty.
- **Company names.** In `main.tex` and in the PDF text, company names appear only in the last line of the Acknowledgments (`main.tex` line 559), which reads exactly "This work was done with Grok Bot and Cursor agents."
- **Publisher.** The publisher name has been removed from [Wh] (O10).

## Compilation

The directory was copied with `cp -r` to `/tmp/audit_paper1_rereview`, and the old build files were deleted. Command: `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.

- latexmk exited with status 0.
- `main.log` has no LaTeX or package warnings, no overfull or underfull boxes, and no undefined references or citations.
- The PDF has 12 pages.
- The `pdftotext` output is identical to that of the shipped `main.pdf` (413,745 bytes), so the shipped PDF is current.
- All 11 bibliography entries are cited, every `\ref` has a label, and no label is duplicated.

## Erratum to my first report

My first report numbered some results by their source labels rather than their compiled numbers. The correct numbers are:

- the result I called "Fact 2.3" (ANRSY Lemma 2.3) is Fact 2.2, and the one I called "Fact 2.2" (ANRSY Claim 4.1) is Fact 2.3;
- the T_α-difference identity I called "(2.3)" is (2.4), and the sup-norm form I called "(2.4)" is (2.5);
- "Lemma 3.3" should read Lemma 3.2;
- "Proposition 7.3" (also "Prop. 7.3") should read Proposition 7.2;
- "Lemma 7.4" should read Lemma 7.3;
- "Remark 7.5" should read Remark 7.4.

No finding depends on these numbers, and `REVISIONS.md` matched every item correctly.

**Independence.** I did not read `AUDIT_paper_2.md`; I read only `REVISIONS.md`, which answers both reports. I ran no git write commands. The only repository file I changed is this one, by appending this section; temporary files are under `/tmp`.
