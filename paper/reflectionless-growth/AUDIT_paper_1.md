# Paper audit 1 — paper/reflectionless-growth

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read).
Audited version: `main.tex` md5 6e4c3e22eac31e30c8460d3b9045794f, `main.pdf` md5 864eec0e054cf1ddd17f3717bf3d01a9
(13 pp., revision 0), "Isolated clusters and gaps in reflectionless measures for Riesz transforms".
Read: `targets/ROLES.md`, the paper in full, `STATUS.md`, `targets/reflectionless-growth/{AUDIT,NOTE,constructor_A,
audit_hostile,blind_reconstruction}.md`, the source TeX/PDF text of [JN2] (`data/src/P104/main.tex`, `data/pdf/P104.txt`)
and [JN1] (`data/src/P097/main.tex`, `data/pdf/P097.txt`), and arXiv:2609.32179v1 (downloaded to /tmp only).
Scratch: `code_audit1/check_constants.py` (+ output). Status: COMPLETE.

## Verdict: PASS WITH FIXES

Every statement and proof was checked line by line, constants included, and no mathematical error affects a result.
Question 10.4 is correctly stated to be open, the credits are right, and the definitions match [JN2, §2]. The PDF is
reproduced byte for byte from `main.tex`. Five minor fixes are required: one false sentence, one inaccurate summary of
the 2026 preprint, two edge-case slips and one overstatement in the abstract. None of them changes a theorem.

## Required fixes (exact location and replacement text)

**R1 — §1.5, first paragraph (`main.tex` l. 200).** Replace
"A nice measure has infinite energy unless it is zero, and the coordinate functions cannot be used globally."
by
"A nice reflectionless measure has infinite energy unless it is zero, and the coordinate functions cannot be used globally."
*Reason:* as written the sentence is false (every compactly supported nice measure, e.g. H^s restricted to a unit s-disc,
has finite energy by (M1)); the intended fact is [JN2, Prop. 10.2].

**R2 — §1.5, second paragraph, summary of [CLL, Theorem 1.1] (`main.tex` l. 202).** Replace
"is supported in a translate of $P$; according to \cite{CLL}, its proof uses"
by
"is supported in a translate of $P$ (in \cite{CLL} the definition of a reflectionless measure includes, as a standing
condition, the uniform $L^2(\mu)$-boundedness of the truncated Riesz transforms, which the definition in
\S\ref{subsec:defs} does not require); according to \cite{CLL}, its proof uses"
*Reason:* [CLL, Definition 2.1] (arXiv v1, pp. 6–7) requires uniformly L²(µ)-bounded symmetric truncations and adds
"The operator bound is an additional standing condition specifying the class considered here." The paper defines
"reflectionless" without L²-boundedness (§1.2: "No L²(µ)-boundedness is assumed"). Without the parenthesis the
summary states their theorem under weaker hypotheses than they assume. The rest of the summary is accurate (checked
against arXiv v1: hypotheses (1.2)–(1.4), conclusion (1.5), the sentence "The proof uses the coordinate tests and
normalized cutoff functions of [7, Section 10]", where [7] = JN2).

**R3 — proof of Corollary D(ii) (`main.tex` l. 417).** In "then $\mu(\bB(p,t))=\mu(\bB(p,b_j))$ and $D(p,t)<D_j$."
replace "$D(p,t)<D_j$" by "$D(p,t)\le D_j$".
*Reason:* if µ(B̄(p,b_j)) = 0 both sides are 0, and the argument concludes that this always happens. The next line,
S(p,a_{k+1}) ≤ β^s sup_{j>k} D_j, is unaffected.

**R4 — Remark 8.2(a) (`main.tex` l. 548).** Replace
"(a) The exponent $a_0=\log(1+\eta)/\log(\lambda/2)$ is at most $\frac12<\frac s2$."
by
"(a) The exponent $a_0=\log(1+\eta)/\log(\lambda/2)$ is at most $\frac12$, which is less than $\frac s2$ for $s>1$."
*Reason:* §8 works under 1 ≤ s < d (the standing hypothesis of §§2–8; Theorem E is stated for 1 ≤ s < d), and for s = 1
we have ½ = s/2. The same chain "a₀ ≤ ½ < s/2" at l. 197 (after Theorem E, which refers to (P′) of §1.3, where
1 < s < d−1) and at l. 205 (§1.6, in the setting of Question 10.4) is fine as it stands.

**R5 — abstract, penultimate sentence (`main.tex` l. 61).** Replace
"If the annulus is light rather than empty, the same conclusion holds as long as"
by
"If the annulus is light rather than empty, a similar conclusion, with a larger constant, holds as long as"
*Reason:* the preceding sentence fixes the factor Γ/(s(s+1)2^{2s+1}) and Γ ≥ 2. For a light annulus, Corollary 7.9 with
Γ = ρ₂/(2ρ) gives S(p,Γρ) ≥ Γ/(s(s+1)2^{2s+5})·D(p,ρ), and only for Γ ≥ 4, because Proposition 7.1 needs ρ₂ ≥ 8ρ. So "the same conclusion" overstates the result
by the factor 16 (and in the range of Γ). The introduction (l. 180) displays c₇ just before "the conclusion of
Theorem B survives a light annulus", so it is fine.

Test: R1–R5 were applied verbatim to a /tmp copy of `main.tex`. Four pdflatex passes gave no warnings, no undefined
references and no over- or underfull boxes, the page count stayed at 13, and the reference in R2 renders as "§1.2".
After applying R1–R5 to the paper, recompile and update the two md5 values in `STATUS.md`.

## Optional suggestions (not required)
- O1. "proportional to" in l. 180 ("the admissible fraction $\eta_0$ is proportional to the relative density"), in
  Remark 8.1(b) (l. 536) and in the title of Corollary 7.9. Since η₀ = 2^{−s}D/(9(sΛ+3D)) lies between
  2^{−s}D/(9(s+3)Λ) and 2^{−s}D/(9sΛ), "comparable to" would be exact, as already written with ≍ in Problem 1 and
  "of order" in the abstract.
- O2. l. 174: "can have any growth rate (Example~\ref{ex:shells})" could read "can have any growth rate $R^a$,
  $0<a\le s$, or $\log R$ (Example~\ref{ex:shells})". Growth faster than R^s is impossible for nice measures.
- O3. l. 200: "All proofs use one mechanism" could read "All the main proofs use one mechanism". Lemma 2.1 and
  Example 6.1 do not use the mechanism.

---------------------------------------------------------------------------------------------------------------------

## (1) Statements and proofs, line by line

**§1.1 (the question).** The quotation of Question 10.4 together with the sentence after it is verbatim (JN2 TeX
l. 1153–1158; arXiv v1 p. 28). The p. 25 quotation "The growth of a reflectionless measure at infinity is something we do
not yet understand particularly well" is exact (TeX l. 1057). The "hope … shed some light on" clause is nearly verbatim
reported speech from the same sentence, and is faithful. Question 1.2 is JN2's rigidity question (p. 4). Proposition 10.2 is on p. 27.

**§1.2 (definitions).** See (4) below. The ψ-independence argument is correct. The two halves of K·H_{f,χ} are bounded
on compact supports because |x−y| ≥ dist(supp f, ℝ^d∖V) > 0 there, and the swap x ↔ y gives ∫R(fµ)χ dµ. The absolute
convergence of the last integral in (1.1) for an arbitrary admissible ψ follows from the second paragraph of the proof of
Lemma 3.1, which only uses dist(x, supp f) ≥ η₁ off the neighbourhood. The claim that |H_{f,φ}| ≤ C|x−y| vanishes off the
compact set (supp f ∪ supp φ)² holds, by the identity f(y)φ(x) − φ(y)f(x) = (f(y)−f(x))φ(x) + f(x)(φ(x)−φ(y)).

**§1.3 (precise form).** The equivalence of (Q_JN) with the ε-form holds: choose ε = (a − s/2)/2. The chain
(Q_s) ⇒ (Q_JN) ⇒ (P) ⇒ (P′) and the change of centre are correct. The scale-invariant reading of ε = s/2 as (Q_s) is
the interpretation fixed in NOTE §2. The flat measures cH^s|_L are nice and reflectionless ([JN2, §1.1, p. 2]: "every
measure of this form is reflectionless for any s-dimensional CZO T"). The sentence "none of … has been proved" rests on
hostile §N, and I found nothing contradicting it (the 2026 preprint assumes a lower bound; see (5)).

**(M1)–(M3), (K1)–(K4).** All re-derived.
- (M1): the layer cake gives Λr + Λ(s−1)r = sΛr.
- (M2): (s+1)∫_t^∞ D(p,τ)τ^{−2}dτ ≤ (s+1)S/t.
- (M3): the factors ½ and 3/2, and ‖DK‖ ≤ s2^{s+1}|x−p|^{−s−1}.
- (K1): eigenvalues 1 and −s, so ‖DK‖ = s|w|^{−s−1} for s ≥ 1.
- (K2): differentiating DK(w)h gives exactly the displayed formula, and the vector equals
  |w|[(1−(s+1)c²)ŵ + 2c√(1−c²)v]. Then φ(t) = 1 + 2(1−s)t + (s+3)(s−1)t² is convex for s ≥ 1 with max(φ(0), φ(1)) = s²,
  so |D²K[h,h]| ≤ s(s+1)|w|^{−s−2}. The Taylor remainder bound gives ½s(s+1)r₀^{−s−2}|a−b|². Random check in
  `code_audit1`: largest ratio 0.99995.
- (K3) and (K4): immediate.

**Lemma 2.1, Remark 2.2, Lemma 2.4.** Correct.
- Lemma 2.1: the bound sΛδ follows from (M1), and δ = ε/(2sΛ) gives ε/2 < ε.
- Remark 2.2: the hypotheses of [JN2, Lemma 10.1] (TeX l. 1061–1070) are a reflectionless measure for a CZO, uniform
  diffuseness at infinity and (10.1). Lemma 2.1 supplies the second. The extended pairing is exactly JN2 l. 1072–1073,
  with ψ ≡ 1 on supp φ. The claim "(10.1) if µ(B(0,R)) = O(R^a), a < s" follows by dyadic summation.
- Lemma 2.4: E(µ) ≤ (sΛ + µ(ℝ^d))µ(ℝ^d). The proof of [JN2, Prop. 10.2] begins "Let us suppose that µ is a finite
  reflectionless measure satisfying (10.2)" (TeX l. 1124), as the paper says.

**Lemma 3.1 (splitting formula).** Correct.
- On the four regions, H_{f,θ} is ½(f(y)−f(x)), ½f(y)θ(x), −½θ(y)f(x) and 0. The cross terms are bounded by
  ½‖f‖_∞η₁^{−s} on supp θ × supp θ, and the swap shows that they are equal.
- Integrability of R(fµ) off Ω uses the bound η₁^{−s}‖f‖_{L¹(µ)} on the bounded part. On |x| ≥ 2r_f + η₁ it uses the
  mean-zero difference: the segment [x−y, x] stays at distance ≥ |x|/2 from 0, so |R(fµ)(x)| ≤ s2^{s+1}|x|^{−s−1}∫|y||f|dµ.
  This also covers the hostile auditor's "minor precision".

**Proposition A.** Correct.
- m ∈ C by convexity.
- With ε = (ρ₂−ρ₁)/3: {θ₂ = 1} = B̄(p,ρ₁+2ε), supp θ₁ = B̄(p,ρ₁+ε) ⊂ U = B(p,ρ₁+2ε), θ₁ = θ₂ = 1_C µ-a.e.,
  µ|_Ω = µ_C and µ|_{Ω^c} = µ_far.
- First term: ½∬_{C×C}K_j(x−y)(y_k−x_k) = −½𝐄_{jk}.
- Second term: the mean-zero substitution K(x−y) − K(x−m) = −[K(y−x) − K(m−x)], the integrable majorant
  s2^{s+3}ρ₁²|x−p|^{−s−1} and Fubini give −𝐍_{jk}.
- tr 𝐄 = 𝓔(µ_C), and 𝐍 is symmetric because 𝐄 is.

**Remarks 3.3–3.4 (3.4 flagged).**
- 3.3(a) is read off the proof.
- 3.3(b): ρ₁ ⊃ supp µ gives µ_far = 0, hence 𝓔(µ) = 0, hence µ = 0 (no atoms).
- 3.4 is correct and complete. Under (2.3), R(µ_far) converges absolutely on C, since |y−x| ≥ ½|x−p| and
  |x−p| ≥ c(1+|x|) for |x−p| ≥ ρ₂. With φ = θ₁ and ψ = θ₂ (equal to 1 on a neighbourhood of supp θ₁), the first term
  vanishes µ×µ-a.e. because H = ½[1_C(y)1_C(x) − 1_C(y)1_C(x)] = 0. The second term is
  ∫_C∫K(x−y)dµ_far dµ = −∫_C R(µ_far)dµ. It is used nowhere else.

**Theorem B.** Correct, c₄ = s(s+1)2^{2s+1}.
- |G(y)| ≤ s2^{s+1}I|y−m| and ∫_C|y−m|² = ∫_C|y−p|² − µ(C)|m−p|² ≤ ρ₁²µ(C).
- 𝓔(µ_C) ≥ (2ρ₁)^{1−s}µ(C)², so µ(C) ≤ s2^{s+2}·2^{s−1}ρ₁^{s+1}I = s2^{2s+1}ρ₁^{s+1}I.
- (M2) gives c₄. The case µ(C) = 0 is trivial.
- Remark 4.1: c₄(1) = 16, and I > 0 when µ(C) > 0.

**Theorem C (constant from the blind reconstruction).** Correct, c₅(s,k) = s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1).
- I > 0 by Theorem B.
- 𝐀 converges absolutely. |q(y)| ≤ ½s(s+1)2^{s+2}|y−m|²∫|x−p|^{−s−2}dµ_far ≤ s(s+1)2^{s+1}(I/ρ₂)|y−m|², by (K2) on
  {z−x : z ∈ [m,y]} with r₀ = ½|x−p|.
- 𝐍 = 𝐀𝐌 + 𝐐, 𝐌𝐘 = 𝐏, ‖𝐘‖ = λ_k^{−1}, and tr(𝐘𝐄) = tr(𝐘^{1/2}𝐄𝐘^{1/2}) ≥ 0. Hence tr(𝐀𝐏) = tr(𝐘𝐍) − tr(𝐘𝐐)
  ≤ |tr(𝐘𝐐)|.
- (K3) with k − s − 1 > 0 and |m−x| ≤ (3/2)|x−p| gives tr(𝐀𝐏) ≥ (k−s−1)(2/3)^{s+1}I.
- |tr(𝐘𝐐)| ≤ λ_k^{−1}∫|y−m||q| ≤ s(s+1)2^{s+2}λ_k^{−1}(I/ρ₂)ρ₁³µ(C), using |y−m| ≤ 2ρ₁. Dividing by I gives c₅ exactly
  (sympy check in `code_audit1`).
- Summed form: Σ_{i>r}λ_i ≤ (d−r)λ_{r+1} with r = ⌊s⌋+1, and k = ⌊s⌋+2 satisfies s+1 < k ≤ d iff s < d−1. F1 is
  correctly applied.

**Remark 5.1 (flagged).** Correct.
- Cauchy–Schwarz in the semi-inner product of 𝐘 ⪰ 0, then in L²(µ_C).
- tr(𝐘𝐌) = tr 𝐏 = k, ∫q^T𝐘q ≤ λ_k^{−1}∫|q|², and ∫|y−m|⁴ ≤ 4ρ₁²∫|y−m|² ≤ 4ρ₁⁴µ(C).
- These give |tr(𝐘𝐐)| ≤ √k λ_k^{−1/2}s(s+1)2^{s+2}(I/ρ₂)ρ₁²µ(C)^{1/2}, hence λ_k ≤ k c₅²(ρ₁/ρ₂)²ρ₁²µ(C).
- "Better when ρ₂/ρ₁ > k c₅" is right. It is not used.

**Remark 5.2.** Correct.
- (a): for k = d, (K3) is div K = (d−s−1)|w|^{−s−1}.
- (b): a covering argument shows that planes of dimension < s carry no mass of a nice measure.

**Corollary D.** Correct apart from R3.
- (i): constancy on [ρ,Γρ) is equivalent to the open annulus being µ-null, hence to (1.2). Then apply Theorem B.
- (ii): Θ > c₄β^s ≥ 16, the annuli {b_k < |x−p| < a_{k+1}} miss supp µ, and D_k ≤ (c₄/Θ)S(p,a_{k+1}). Every
  t ≥ a_{k+1} lies in some [a_j,b_j] or (b_j,a_{j+1}) with j ≥ k+1 (b_j → ∞). This gives S ≤ β^s sup_{j>k}D_j, using
  b_j ≤ βa_j for j ≥ 3. Finally σ_k ≤ qσ_k with q < 1 and σ_k ≤ Λ < ∞, so σ_k = 0. F2 is correctly applied: only k ≥ 2
  is used.

**Example 6.1.** Correct.
- Spheres of radius ≤ r contribute ≤ r^s/(1−Θ^{−s}).
- Two spheres of radii Θ^l > Θ^k > r are at distance ≥ Θ^l(1−1/Θ) ≥ (2/3)Θ^l > 2r, using Θ^l ≥ Θ·Θ^k > 3r.
- One large sphere contributes ≤ c_dr^{d−1}Θ^{k(s−d+1)} ≤ c_dr^s, since s ≤ d−1.
- Growth ≍ R^a or ≍ log R. Corollary D(ii) applies with β = 1 and Θ > c₄.

**Proposition 7.1.** Correct, with the constant s(s+1)2^{s+4} from the blind reconstruction.
- |m−p| ≤ 2ρ and ∫F dµ = 0. θ has {θ = 1} = Ω and θ ≡ 1 on B(p,ρ₂/2) ⊃ B̄(p,2ρ).
- The algebraic identity (a−b)·(ψ_xa − ψ_yb) = ½|a−b|²(ψ_x+ψ_y) + ½(|a|²−|b|²)(ψ_x−ψ_y) was re-expanded. The sign
  K·(F(y)−F(x)) = −|x−y|^{−s−1}(a−b)·(ψ_xa−ψ_yb) is right.
- Bound 9|x−y|²: (|x−y|² + 8ρ|x−y|)·min{1,|x−y|/ρ}.
- Far term: (M3) with r = 2ρ, ∫|y−m|²ψ ≤ 4ρ²µ(B̄(p,2ρ)) and I(p,ρ₂/2) ≤ 2(s+1)S′/ρ₂ give s2^{s+3}·2(s+1) = s(s+1)2^{s+4}.

**Remark 7.4 (flagged explicit bound).** Correct for ρ₂ ≥ 16ρ.
- The pairs with ρ < |x−p| < 2ρ (ψ ∈ (0,1)) and 4ρ ≤ |y−p| ≤ ρ₂/2 (ψ = 0) lie in Ω×Ω with ψ(x) ≠ ψ(y), and
  |x−y| ≤ 2ρ + |y−p| ≤ (3/2)|y−p|.
- µ(ρ < |x−p| < 2ρ) = ω_s(2^s−1)ρ^s, and ∫_{4ρ}^{ρ₂/2} r^{1−s}·sω_s r^{s−1}dr = sω_s(ρ₂/2 − 4ρ) ≥ sω_sρ₂/4.
- ½𝓔(µ|_{B̄(p,ρ)}) ≤ ½·ω_sρ^s·sω_s·2ρ by (M1) with Λ = ω_s.
- For s = 2 the bound is π²ρ₂ ≈ 9.87ρ₂, consistent with the Monte Carlo value X/ρ₂ ≈ 69 at ρ₂ = 16.
- F3 is correctly applied: no "balanced" claim remains.

**(7.5), Corollaries 7.6 and 7.7 (constants from the blind reconstruction).** Correct.
- (7.5): ψ ≡ 1 on B̄(p,ρ), so every counted pair meets 𝒜.
- 7.6: X ≤ 2sΛρ₂µ(𝒜) ≤ (2^{1−s}/18)ρDµ₁, so (9/4)X ≤ ¼2^{−s}ρDµ₁. Also µ(𝒜) ≤ µ₁/288. Dividing by ¾2^{−s}ρµ₁ gives
  (289/108)s(s+1)2^{2s+3}.
- 7.7: (9/4)X ≤ ½2^{−s}ρDµ₁ and µ(B̄(p,2ρ)) ≤ (19/18)µ₁ give (19/18)s(s+1)2^{2s+5}.
- Both are ≤ c₇ = s(s+1)2^{2s+6} (symbolic checks in `code_audit1`).
- Remark 7.8 (F4, correctly applied): for ρ < |x−p| < 2ρ the inner ball gives ≥ (3ρ)^{1−s}µ₁. The hypothesis of
  Corollary 7.7 is for every point of 𝒜, so it forces κ ≥ 3^{1−s}.

**Corollary 7.9 (S1; flagged as not blind-reconstructed): proof checked completely, and independently reconstructed.**
- For x ∈ 𝒜 (in fact for every x), split Ω at |x−y| = ρ. (M1) gives sΛρ, and the rest is ≤ ρ^{1−s}µ(Ω) =
  ρD(1 + µ(𝒜)/µ₁), using µ(Ω) = µ₁ + µ(𝒜).
- η₀ ≤ 1 gives µ(𝒜) ≤ µ₁, so the potential bound holds with κ = sΛ/D + 2.
- The threshold of Corollary 7.7 is then 2^{1−s}/(18(sΛ/D+3)) = 2^{−s}/(9(sΛ/D+3)) = η₀, and its conclusion
  (19/18)s(s+1)2^{2s+5}(ρ/ρ₂)S′ ≤ c₇(ρ/ρ₂)S′.
- The lower bound for η₀ follows from sΛ/D + 3 ≤ (s+3)Λ/D.
- The constant c₇ = s(s+1)2^{2s+6} rests only on Corollary 7.7 and (7.3) as proved in the paper. The hostile S1 had the
  constructor's 2^{2s+8}, and the change is justified.
- Remark 7.10(a): (2^{1−s}/(36s))(1/8) = 2^{−s}/(144s) ≤ 2^{−s}/(9(s+3)) iff 144s ≥ 9(s+3). True, so Corollary 7.9
  contains Corollary 7.6 with the constant c₇. (b) is a heuristic explanation and correct.

**Remark 8.1 and Theorem E.** Correct (F5 correctly applied).
- 8.1(a): the open annulus is µ-null, so Theorem B with ρ₂ = λρ/2 gives 2c₄/λ.
- 8.1(b) and (c): Corollaries 7.9, 7.7 and 7.6 with ρ₂ = λρ.
- Theorem E: a₀ ≤ log 2/log 4 = ½. Case 1 gives the factor (1+η) = (λ/2)^{a₀}. In case 2, S(p,λρ/2) > D(p,ρ) yields
  t ≥ λρ/2 with D(p,t) > D(p,ρ), and (t/ρ)^s ≥ (t/ρ)^{a₀}. Then t_{i+1} ≥ 4t_i, the product telescopes, and
  B̄(p,t_i) ⊂ B(0,t_i+|p|+1).
- Remark 8.2(b): ((λρ/2)² − h²)/(ρ² − h²) ≥ (λ/2)², so the annulus carries ≥ (4^s − 1)µ₁ ≥ 3µ₁. (a): see R4.
  (c): correct.

**§9.** Problems 1–2 and their comments are accurate, and the heuristic is labelled as such.
- §9.1(b): 𝓔(µ|_{B(0,R)}) ≤ 2sΛRµ(B(0,R)) by (M1) with radius 2R.
- §9.1(c): blow-down scalings are correct. The description of [JN1, §8] matches JN1 TeX l. 918 ff. (uniformly diffuse,
  uniformly restricted growth; "any sequence of Λ-nice measures" has both).
- §9.2: the three scripts in `code/` were re-run from a /tmp copy. Their outputs are identical to the committed outputs,
  and every number quoted in §9.2(a)–(c) matches: 1.54e−14 < 2e−14; X/ρ₂ = 57.340, 69.014, 74.263, 76.466; π²/4 = 2.467;
  differences 1.67e−15 and 8.15e−12; terms 14.031/−13.153 and 101.011/−95.809; ratio 7.945; tr identity 8.6e−12. They
  are presented as evidence only.

## (2) Status of every result stated as proved
| Result | Verification | Fully proved in the paper (checked here) |
|---|---|---|
| (M1)–(M3), (K1)–(K4) | hostile VALID + blind §0 (its standing facts) | yes ((K2) sharp form as in the blind reconstruction) |
| Lemma 2.1, Remark 2.2 | hostile §2 + blind W1 | yes (JN2 Lemma 10.1 hypotheses checked) |
| Lemma 2.4 | hostile §3 + blind W1(c); KNOWN, credited | yes (via JN2 Prop. 10.2) |
| Lemma 3.1, Prop. A, Thm B | hostile + blind (W2–W4) | yes |
| Remark 3.3 | read off the proof / one line | yes |
| Remark 3.4 | hostile §14 only | yes (complete, see above) |
| Thm C | hostile §7 (F1) + blind W5 (constant) | yes |
| Remark 5.1 | blind only | yes (complete, see above) |
| Remark 5.2, Remark 4.1 | elementary | yes |
| Cor. D | hostile §§8–9 (F2) + blind W6 | yes (R3 typo) |
| Example 6.1 | hostile §9; explicit Λ and log variant elementary | yes |
| Prop. 7.1, Cor. 7.6, 7.7 | hostile §§10–12 + blind W7 (constants) | yes |
| Remark 7.4 bound | F3 order; explicit bound is the paper's own | yes |
| Cor. 7.9 | hostile S1 + coordinator; not blind | yes (complete, independently reconstructed) |
| Remarks 7.8, 7.10, 8.1 | F4 / elementary / immediate | yes |
| Thm E | hostile §13 (F5) + blind W8, conditional on LAL | yes |
Nothing beyond these is claimed. No growth lower bound is asserted, and the scope statements (abstract, §1.1, §1.6, §9)
match the coordinator's verdict (N055 PARTIAL, modest).

## (3) Fixes F1–F5 — all applied correctly
- F1: Theorem C, second display, has c₅(s,⌊s⌋+2), the factor d−⌊s⌋−1 and the hypothesis s < d−1, and the last sentence
  of the proof checks s+1 < k ≤ d.
- F2: Corollary D(ii) requires b_k ≤ βa_k only for k ≥ 2, and D_k and σ_k are used only for k ≥ 2.
- F3: the "balanced" remark is gone, replaced by Remark 7.4 (searched for "balanced").
- F4: Remark 7.8 is restricted to ρ < |x−p| < 2ρ.
- F5: Theorem E states a₀ ∈ (0,½], and there is no "JN exponent" sentence (searched). Remark 8.2(a) and the text after
  Theorem E explain that a > s/2 would need η ≈ (λ/2)^a − 1. The abstract says a ≤ ½. The only blemish is the s = 1
  edge case in Remark 8.2(a) (R4).

## (4) Definitions versus [JN2, §2] — PASS
- Λ-nice: JN2 l. 236, §2.1 "General notation", p. 5.
- Diffuse: l. 297.
- Pairing and H_{f,φ}: l. 298–301.
- Restricted growth at infinity: l. 303, α = 1.
- Extended pairing with ψ ≡ 1 on a neighbourhood of supp f: l. 303–304.
- Reflectionless: l. 307–309, statement on p. 8, without L²(µ)-boundedness.
All match §1.2 exactly. Printed page numbers equal PDF page numbers in arXiv v1, so §2.1 is on p. 5 and §2.3 on
pp. 7–8, as cited. The JN1 section numbers (§§3–5, §8) match arXiv:1409.8556v1.

## (5) Scope and credit — PASS after R2
- Question 10.4 is said to be open in the abstract (second sentence), §1.1 (last paragraph), §1.6 and §9 (first
  sentence).
- Lemma 2.4 (infinite mass) is credited as known, via [JN2, Prop. 10.2] and the "infinite energy" statement in
  [JN2, §1.3, p. 5] (§1.3 runs from p. 3 to p. 5; checked).
- The trace virial identity is credited to [JN2, Prop. 10.2] (its proof). The description of that proof (vector identity
  for x_j, its j-th component, summed over j; pp. 27–28) matches TeX l. 1124–1148.
- Prop. A, Theorems B and C and Corollary D are called "new as far as we can tell" and "short derivations from the virial
  mechanism of [JN2, §10]", and the routine items are labelled routine. The [JN2, Lemma 9.3] pointer for the divergence
  positivity is right (p. 24).
- The 2026 preprint is described neutrally ("we have not checked its proof and do not use it"). Title, authors, date
  (v1, 2026-09-26), Theorem 1.1 and the JN2 §10 sentence are accurate. The one inaccuracy, the omitted L²-boundedness in
  their definition, is fixed by R2. It does assume a lower bound rather than prove one (checked).

## (6) Bibliography — PASS
- [CLL]: title, authors (Lu Chen, Haolin Liu, Hongyu Liu) and "preprint, 2026, arXiv:2609.32179v1" match the arXiv
  abstract page.
- [JN1]: J. Anal. Math. 135 (2018), no. 2, 599–638, doi:10.1007/s11854-018-0047-6, the published title "general theory"
  (= arXiv v1 PDF title).
- [JN2]: J. Eur. Math. Soc. 21 (2019), no. 2, 549–583, doi:10.4171/JEMS/844.
These match the DOI registry metadata. The registry dates JN2 2018-11-02, but it is in volume 21, the 2019 volume, so
"(2019)" is the standard citation. All three items are cited in the text, and nothing else is cited.

## (7) Author line and acknowledgment — PASS
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders uncapitalized on p. 1, and
  `pdfauthor={Curated by Paata Ivanisvili}`. PDF Author = "Curated by Paata Ivanisvili", Creator and Producer empty, no
  affiliation, address or e-mail.
- The acknowledgment (unnumbered subsection before the bibliography) is exactly the sentence required by the task. A
  search of `main.tex`, the PDF text and `code/` for company, product and lab names finds no other occurrence.

## (8) Compilation and md5 — PASS
- `main.tex` alone, copied to `/tmp/audit1_build`, built with four pdflatex passes: exit 0, no warnings, no undefined
  references, no over- or underfull boxes (the only "warning" match in the log is the package name `infwarerr`).
  13 pages.
- A plain rebuild differs from `main.pdf` only in `/CreationDate`, `/ModDate` and the derived `/ID` (byte comparison,
  same length 421351).
- With `SOURCE_DATE_EPOCH=1796738136` (the committed CreationDate, 2026-12-08 13:55:36 UTC) and `FORCE_SOURCE_DATE=1` the
  rebuild has md5 **864eec0e054cf1ddd17f3717bf3d01a9**, identical to `main.pdf` and to `STATUS.md`. The md5 of `main.tex`
  (6e4c3e22…) also matches.

## Scratch
- `code_audit1/check_constants.py` (output `check_constants_output.txt`, under 1 s): symbolic checks of the constants of
  Theorems B and C, Remark 5.1, (7.3), Corollaries 7.6, 7.7 and 7.9, Remark 7.10(a), c₇ dominance, the Remark 7.4 bound
  for s = 2, a random (K2) check, Example 6.1 and a₀ ≤ ½. All PASS. Evidence only.
- The [CLL] PDF and the reruns of `code/` were kept in /tmp only.

## Re-review of revision 1

**Verdict: PASS.** All five required fixes are correctly applied, nothing else in the paper changed, and the PDF is
reproduced byte for byte from `main.tex`.

Re-reviewed: `main.tex` md5 00953388ee6fb597b30dcfd38bf2bc40 and `main.pdf` md5 d2919194a3e6cec8b537f4f8e3b6e2ad, 13 pp.,
against the audited draft in commit efbbcda, whose `main.tex` md5 is 6e4c3e22eac31e30c8460d3b9045794f as audited above. Read:
`REVISIONS.md`, `STATUS.md` and the diff. `AUDIT_paper_2.md` was not read; its texts were seen only as quoted in
`REVISIONS.md`. The sections above are unchanged; `REVISIONS.md` records their md5, 6172f2c28adb23bcfd6efe59061fcbf6.

**Scope of the diff.** `git diff efbbcda -- paper/reflectionless-growth/main.tex` changes exactly five lines (5 insertions,
5 deletions): l. 61, 200, 202, 417 and 548. The word diff shows only the five edits below. No statement or constant changed
otherwise, the numbering is unchanged, the author line and acknowledgment are untouched, and `code/` is unchanged.

**The five fixes.**
- R5 (abstract, l. 61) is applied with my text verbatim: "a similar conclusion, with a larger constant, holds as long as".
- R1 (§1.5, l. 200) uses the other auditor's text: "A nonzero nice reflectionless measure has infinite mass
  (Lemma~\ref{lem:infinite}) and infinite energy \cite[\S1.3, p.~5]{JN2}, so the coordinate functions cannot be used
  globally." It is correct and at least as precise as mine, since it names and sources both properties that the
  argument of [JN2, Prop. 10.2], described just before, needs.
  - Infinite mass is Lemma 2.4. It is stated under the standing range 1 ≤ s < d of §§2–8 and rests on
    [JN2, Prop. 10.2], which holds for s ∈ (0,d).
  - Infinite energy is what JN2 state on p. 5 of arXiv v1: "for any s ∈ (0,d), a reflectionless measure for the s-Riesz
    transform satisfying (1.1) has … infinite energy … (Section 10)". Here (1.1) is µ(B(x,r)) ≤ r^s (JN2 TeX l. 129),
    and scaling extends the statement to every Λ-nice measure.
  - JN2's proof of Prop. 10.2 is written for finite measures, but the statement holds as stated. If E(µ) < ∞, pick a point
    y₀ with finite potential. Then ∫(1+|x|)^{1−s}dµ ≤ (1+|y₀|)^{s−1}∫|x−y₀|^{1−s}dµ < ∞, so (10.1) holds,
    [JN2, Lemma 10.1] applies, and the dominated-convergence step uses only the energy integrand.
  - The paper only cites this statement and uses it in no proof. It also matches the credits paragraph (l. 202).
- R2 (§1.5, l. 202) uses the other auditor's text, inserted after the sentence on the proof of [CLL, Theorem 1.1]: "In
  \cite{CLL}, reflectionless measures are in addition required to have uniformly $L^2(\mu)$-bounded truncated Riesz
  transforms \cite[Definition~2.1]{CLL}, a condition not assumed here." It has the same content as my parenthesis plus
  the exact source, so it is at least as precise.
  - The source is checked against arXiv v1, pp. 6–7, "Definition 2.1 (Reflectionless measures)". It is the only
    Definition 2.1 in the preprint; the mention on p. 1 is a forward reference to it.
  - The next sentence ("That theorem assumes a lower bound …") still refers unambiguously to [CLL, Theorem 1.1].
- R3 (proof of Corollary D(ii), l. 417) is applied verbatim: "$D(p,t)\le D_j$".
- R4 (Remark 8.2(a), l. 548) is applied verbatim: "is at most $\frac12$, which is less than $\frac s2$ for $s>1$." The
  following sentence is unchanged.
- The optional suggestions O1–O3 were not applied. That is acceptable, since they were optional.

**Build.** `main.tex` alone was copied to `/tmp/audit1_rr`.
- Four pdflatex passes, each with exit code 0. No warnings (the only "warning" match in the log is the package name
  `infwarerr`), no undefined references, no over- or underfull boxes, 13 pp.
- Metadata are unchanged: Author "Curated by Paata Ivanisvili", Creator and Producer empty. All five edits render
  correctly in the PDF text.
- With `SOURCE_DATE_EPOCH=1796740365` (the committed CreationDate, 2026-12-08 14:32:45 UTC) and `FORCE_SOURCE_DATE=1`, the
  rebuild has md5 d2919194a3e6cec8b537f4f8e3b6e2ad and is byte-identical to `main.pdf` (`cmp`).

**md5 values.** `STATUS.md` lists `main.tex` 00953388ee6fb597b30dcfd38bf2bc40 and `main.pdf`
d2919194a3e6cec8b537f4f8e3b6e2ad, and so does `REVISIONS.md`. Both match the files and the rebuild.
