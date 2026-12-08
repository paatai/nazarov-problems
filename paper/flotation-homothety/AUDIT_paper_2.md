# Paper audit 2 — `paper/flotation-homothety/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Started 2026-12-08 17:06 UTC.
Version audited: `main.tex` md5 4e5ed65a249a6401f3552b3717a6ce6a (607 lines), `main.pdf` md5 487fa72627ae46d7a65dc917c5d7dd69 (13 pp.).
Scratch: `paper/flotation-homothety/code_audit2/` (own code, written from scratch). No git write commands; no file other than this
report and the scratch folder was written.

Status: FINAL, 2026-12-08 17:33 UTC.

**Verdict: PASS WITH FIXES.** Three fixes are required, all small and fully specified in §7: a stale file name in §6.4, one sentence
in §1.2 that says more about [ANRSY] than is proved, and a missing "with m = 2" in §6.5. The mathematics is correct. I re-derived
every step by hand and confirmed the core identities numerically with independent code. Every citation is accurate.

## 1. Build, metadata, author line, acknowledgment

- Fresh copy of `main.tex` in `/tmp/audit2_build`, four `pdflatex` passes with `SOURCE_DATE_EPOCH=1796748884`, `FORCE_SOURCE_DATE=1`:
  exit 0 each; the log has no `LaTeX Warning`, no package warning, no undefined reference/citation, no over- or underfull box.
  The resulting PDF has md5 **487fa72627ae46d7a65dc917c5d7dd69**, identical to the committed `main.pdf` and to STATUS.md; 13 pages.
- `pdfinfo`: Title "Symmetric planar bodies homothetic to their convex bodies of flotation: C² limits as the density tends to one half
  are ellipses"; Author "Curated by Paata Ivanisvili"; Subject, Keywords, Creator, Producer empty; no software strings in the PDF.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no affiliation/address/e-mail; the running head on even pages reads
  "Curated by Paata Ivanisvili"; the self-citation [Iv] uses exactly "Curated by Paata Ivanisvili".
- The acknowledgment sentence (unnumbered "Acknowledgments", last item before the bibliography) is, character for character, the
  sentence required by the task. A case-insensitive search of `main.tex` and of the PDF text for company, lab and product names finds
  it once (tex line 550, PDF text once) and nowhere else.
- With the three fixes of §7 applied to a copy in `/tmp/audit2_fixtest`, the same four pinned passes again give exit 0, no warning, no
  over- or underfull box, 13 pages.

## 2. Literature, quotations and attributions against the sources

- [ANRSY] journal text `data/pdf/P144.txt`:
  - §1.1 quote ("The homothety conjecture in R² says … and/or λ.") is verbatim (P144.txt lines 64–70, p. 94). "[5]" of [ANRSY] is
    Schütt–Werner, *Homothetic floating bodies* (line 890), so "Here [5] is [SW2] in our list" is right.
  - Definitions of body, W^±, t(θ), K^D, and "K^D = ∅ for all D ∈ (½, 1)": p. 93, verbatim in substance. K_δ = K^D: p. 94.
  - Theorems 1.1 and 1.2: p. 94, verbatim.
  - c(α) = min_{k≥4, k even}(cos α − sin(kα)/(k sin α))² > 0: p. 101 (proof sketch of Thm 1.1, (3.1)). Correct page.
  - μ_k(α) = cos α − sin(kα)/(k sin α) as the multiplier of the quasi-differential of F_α(ρ) = cos α ρ − ρ_δ: p. 103. Correct page.
  - The abstract and §1.1 ("[ANRSY, Theorem 1.1] answers (Q) affirmatively for bodies close to the disc and densities in a fixed
    compact subinterval of (0, ½)") describe Theorem 1.1 exactly. The one imprecise sentence is in §1.2 (Fix 2).
- [Za] (arXiv:2507.11850v1 source, compiled in /tmp to get the numbering; equations and figures share the theorem counter there):
  - §3.3 is "Limiting cases for centrally symmetric body": for origin-symmetric K ⊂ Rⁿ and δ = ½Vol_n(K) − ε, "It is not difficult
    to see that lim d_H(ε⁻¹F_δ(K), I*K) = 0", with a short argument. The paper's "showed", "for origin-symmetric K ⊂ Rⁿ", "rescaled
    by ε⁻¹", "polar intersection body" are accurate. (Zawalski's F_δ is the body bounded by the envelope of the cutting lines; for
    symmetric K it is the convex floating body by Meyer–Reisner, so "floating bodies" is fine.)
  - Theorem 4.17 (compiled numbering confirmed): symmetric, boundary of class C², δ_* = ½vol₂(K), Γ_{δ*}(K) (curve of buoyancy)
    homothetic to I*K ⟹ ellipse. Exactly as in §1.5.
  - Theorem 4.19 is Petty's Lemma 8.1 (class 𝓕₂); the unnumbered Remark after it says: limiting case = K homothetic to I*K =
    [BP, Problem 5]; "K is homothetic to I*K if and only if its boundary is a Radon curve [Radon]. Hence, the answer to the limiting
    case of Question 1 is negative". This supports every use of "[Za, Remark after Theorem 4.19]" in §1.2, §1.5 and Remark 2.8(i).
- [BMT] (arXiv:1809.02975v1 source): each environment has its own counter numbered within sections; §5 "An approach to Hill's
  equation" has Theorems 5.1–5.5. Theorem 5.4: the Hill equation is associated to a Radon plane iff u'(t) = u(t + g(t)) for all
  solutions; its proof (norm = anti-norm) gives u'(t) = u(t + m(t)). Theorem 5.5: Radon iff m(t) + m(t + m(t)) is constant, "the
  constant value … is l(∂B_a)/2". The parametrisation is by twice the sector area (ω(ψ, ψ') = 1), so l(∂B_a) is the period, and the
  normalisation "norm = anti-norm" is JK = K°, i.e. c = 1 in the paper. Remark 4.3's reading is correct, and "follows in one line"
  and "we did not find it stated explicitly" are fair. Crossref: Monatsh. Math. 190 (2019), no. 2, 213–236, title "A new geometric
  view on Sturm–Liouville eigenvalue problems" — matches the bibliography.
- [FRSY] (arXiv:2610.10229v1 source): §5 contains exactly two numbered environments. Theorem 5.1: n ≥ 3, origin-symmetric,
  infinitely smooth, K_δ homothetic to K for every δ ∈ (δ₀, ½vol_n(K)) ⟹ ellipsoid. Theorem 5.2: planar, 0 ∈ int K,
  K_δ = λ(δ)K for every δ in a non-empty open interval ⟹ ellipse; its proof uses "the Dupin property of the floating body"
  (contact point = chord midpoint). §1.1, §1.5 and Remark 2.5 describe these correctly; "not comparable" with Corollary 1.2 is right.
- [MR91]: zbMATH 0731.52002 review: "A main result is that the flotation surface of a symmetric convex body is the boundary of a
  convex body", i.e. the Dupin floating body of a symmetric body is convex and equals K_δ; Proposition 2.3 is its planar case.
  Crossref: Geom. Dedicata 37 (1991), no. 3. Credit is correct.
- [Ra16]: JFM 46.1114.08 review (Blaschke): curves invariant under polarity in a circle composed with a right-angle rotation;
  conjugate diameters; ellipses as special case. [MS06] (arXiv source, line 359): "Radon constructed norms for which normality is
  symmetric and proved that his construction gives all such norms … Later Birkhoff and Day also gave constructions … all formulated
  in terms of polarity and a 90° rotation". Remark 2.8(iii) is accurate. [MS06] line 428–430: regular (4n+2)-gons and the mixed
  ℓ_p-ℓ_q norm, ℓ_p where αβ ≥ 0 and ℓ_q where αβ ≤ 0 — as in §6.5.
- Crossref also confirms [ANRSY] (pp. 93–108, online 9 Dec 2025), [BP] (Math. Scand. 4, from p. 88), [Day] (Trans. AMS 62,
  320–337), [MS] (Aequationes Math. 72, no. 1–2, 110–138).
- [SW2] (Schütt–Werner 1994). The publisher's abstract reads: "We show that a convex body K in ℝⁿ is homothetic to an ellipsoid if
  there is a sequence {δ_k} converging to 0 so that K is homothetic to its floating bodies K_{δ_k}". Werner–Ye (arXiv:0911.0642,
  §1) state the hypothesis as "for all k ∈ ℕ (with respect to the same center of homothety)". So the paper's "with a common center of
  homothety, along a sequence δ_k → 0" is exact. Crossref: Geom. Dedicata 49 (1994), no. 3, 335–348. Matches the bibliography.
- [St] (Stancu 2006). The abstract reads: "Let K be a convex body with boundary of class C^{≥4}. We prove that, for a sufficiently
  small δ, the floating body K_δ is homothetic to K if and only if K is an ellipsoid". This matches "proved the conjecture for bodies
  with boundary of class C^{≥4} and sufficiently small δ". Crossref: Bull. London Math. Soc. 38 (2006), no. 5, 839–846.
- [WY] (Werner–Ye 2011). The abstract and Theorem 2 of arXiv:0911.0642 give two results. First, (B_p^n)_δ = cB_p^n if and only if
  p = 2. Second, for every convex body K there is δ(K) > 0 such that K_δ homothetic to K for some δ ≤ δ(K) holds if and only if K is
  an ellipsoid. This matches "for every convex body and δ ≤ δ(K), and for the unit balls of ℓ_p^n and all δ". Crossref: Indiana Univ.
  Math. J. 60 (2011), no. 1, 1–20.
- [SW1], [BL]: Crossref gives Math. Scand. 66 (1990), from p. 275, and Mathematika 35 (1988), no. 2, 274–291. Both are cited only
  for the convex floating body.
- [RMS]: the repository record (Concordia University, eprint 997132) gives the title, the authors, the date 11 February 2026 and
  "(Unpublished)". Its abstract begins "We prove new results in which the homothety between a smooth convex body with positive Gauss
  curvature and certain small parameter deformation of it implies that the convex body is an ellipsoid." The paper's quotation, from
  "prove" to "ellipsoid", is verbatim and nothing more is claimed.
- [Iv]: the title is identical to that of `paper/flotation-continuum/main.tex`. That paper's abstract and Theorem 1.1 give, for every
  l = 4k + 1 ≥ 5, bodies K_s that are Lipschitz in s for the Hausdorff metric, pairwise affinely non-equivalent, have the symmetries
  of the regular l-gon, and are "neither an ellipse nor centrally symmetric". The paper's description, "for each admissible symmetry
  order, a continuous curve of pairwise affinely non-equivalent bodies. These bodies are not origin-symmetric", is exact and claims
  no more. The author field is "Curated by Paata Ivanisvili".
- Credits in §1.5 and elsewhere:
  - "planar case of a theorem of Meyer and Reisner" (Proposition 2.3);
  - "known in substance … only the explicit bounds … are added" (Proposition 2.6);
  - "classical" (Lemma 4.2(i)–(ii), Lemma 4.4);
  - "follows in one line from Theorems 5.4 and 5.5 of [BMT] …; we did not find it stated explicitly" (Lemma 4.2(iv));
  - "new as far as we can tell" (Theorem 1.1, Corollaries 1.2–1.4).

  All are accurate. I know of no earlier source for Theorem 1.1. Each source is cited for exactly what it proves, apart from the
  §1.2 sentence on [ANRSY] (Fix 2).

## 3. Scope: nothing about the global single-D case

- The last sentence of the abstract, §1.6 and the first and last paragraphs of §6.5 say what remains open:
  - the symmetric case for a single density without closeness to the disc;
  - local rigidity near ellipses, uniform as D → ½;
  - solutions with non-smooth Radon limits.
- Theorem 1.1 and Corollaries 1.3 and 1.4 need D_n → ½ and C² convergence (C^{m,α}-boundedness for 1.4), and Corollary 1.2 needs a
  sequence of densities. No sentence claims anything for a single D.
- §1.2, tex line 90: "[ANRSY, Theorem 1.1] does not exclude this, because its neighbourhood of the disc is not uniform as D → ½
  (Remark 6.1)". This asserts that the neighbourhood of [ANRSY, Theorem 1.1] is non-uniform. The theorem only concerns compact
  I ⊂ (0, ½), and Remark 6.1 proves only that the *argument* degenerates: c(α) ≤ μ_6² → 0. Remark 6.1 itself says "the argument of
  [ANRSY] does not give a neighbourhood of the disc that is uniform". Whether a uniform neighbourhood exists is Problem 6.3, which
  §1.6 declares open. The sentence must say only what is proved → **Fix 2**.
- §6.5, tex line 547: "… or about non-elliptic solutions that converge in C² to an ellipse; the last possibility would be excluded
  by a positive answer to Problem 6.3". Problem 6.3 asks whether there are m ≥ 2, γ, ε. A positive answer with some m ≥ 3 says
  nothing about solutions that converge to an ellipse only in C². The implication needs m = 2 → **Fix 3**. The paragraph after
  Problem 6.3 already handles m correctly ("with the same m").

## 4. Independent re-derivation of the core (by hand)

Notation as in the paper: h = h_K, ρ = ρ_K, ℓ(θ, u) is the chord length at level u, A(θ, t) = ∫_t^h ℓ(θ, u)du is the cap area, and
𝗋 = h + h''.

- **Cap-area reformulation (Proposition 2.4).**
  - A(θ, 0) = |K|/2 by symmetry. Substituting u = λv gives Φ_λ = (1/2λ)∫_0^{λh}ℓ du = (|K|/2 − A(θ, λh))/(2λ).
  - If K^D = λK, then Proposition 2.3 gives t_δ = h_{K_δ} = λh. Since t_δ < h, λ < 1. Then A(θ, λh) = δ, i.e.
    Φ_λ ≡ (½ − D)|K|/(2λ).
  - Conversely, A(θ, λh) = δ for all θ means t_δ = λh by uniqueness, so K_δ = ∩W^−(θ, λh(θ)) = λK.
  - The "λ < 1" in the statement is needed and present.
- **Midpoint characterisation (Lemmas 2.1–2.2, Proposition 2.3).**
  - Lemma 2.1: the point reflection of the cap through the chord midpoint m stays in K. With sections a(u) ≤ w ≤ b(u), K = −K gives
    a(u) = −b(−u). The two required inequalities, b(t) − b(t − s) ≤ b(−t) − b(−t − s) and b(s − t) − b(−t) ≥ b(t + s) − b(t),
    hold because the increments of the concave function b are non-increasing. Checked line by line.
  - Lemma 2.2: hence every half-plane H with m ∈ ∂H contains the cap or its reflection, so |K ∩ H| ≥ δ.
  - Proposition 2.3: if ⟨m, e(φ)⟩ > t_δ(φ) for some φ, then |K ∩ H| = A(φ, ⟨m, e(φ)⟩) < δ, because A(φ, ·) is strictly
    decreasing. So m ∈ K_δ and h_{K_δ} = t_δ. Correct.
  - Remark 2.5 (Dupin property) follows for strictly convex K, and is not used.
- **The limit D → ½ (Proposition 2.6, Definition 2.7, Remark 2.8).**
  - ℓ(θ, ·) is even and concave, hence non-increasing on [0, h], which gives Φ_λ ≤ Φ_0.
  - Concavity gives ℓ(λv) ≥ (1 − λv/h)ℓ(0), hence Φ_λ ≥ (1 − λ/2)Φ_0. Together: 0 ≤ Φ_0 − Φ_λ ≤ (λ/2)Φ_0 ≤ λR²/2.
  - (b) follows: c = (½ − D)|K|/(2λ) ∈ [r²/2, R²] gives the two-sided bound between λ and ½ − D.
  - (c) follows from (b) and the radial bound (2.3), which comes from L' ⊂ L + εB ⊂ (1 + ε/r)L.
  - Φ_0 ≡ c is equivalent to JK = cK°, i.e. ρ(θ + π/2) = c/h(θ). It is also equivalent to IK = 2JK, since
    ρ_{IK}(θ + π/2) = 2ρ(θ).
  - Hexagon: JH = (√3/2)H°. GL(2) invariance follows from A^{−T} = (det A)^{−1}JAJ^{−1}, with constant c|det A|.
- **Second-order expansion (Lemmas 3.1–3.4), Ψ₂ = −h³κ_y/(6a³).**
  - Let the chord endpoint at level u be x(β) with ⟨x(β), e(θ)⟩ = u. Then du/dβ = −𝗋 sin(β − θ) and
    db/dβ = 𝗋 cos(β − θ), so ∂_u b = −cot(β − θ) and ∂²_u b = −1/(𝗋(β) sin³(β − θ)).
  - At u = 0, β = ψ(θ). By symmetry ℓ(u) = b(u) + b(−u), so ℓ'(0) = 0 and ℓ''(0) = −2/(𝗋(ψ) sin³(ψ − θ)).
  - Taylor's formula in v under ½∫_0^h gives Ψ₂ = h³ℓ''(0)/12 = −h³/(6𝗋(ψ) sin³(ψ − θ)).
  - Since sin(ψ − θ) = h(ψ)/|y| and F = h|y|, this is −F³/(6(𝗋h³)∘ψ). It equals the task's −h³κ_y/(6a³), with κ_y = 1/𝗋(ψ) and
    a = sin(ψ − θ) (a = h(ψ)/|y|, the sine of the angle between the chord and the tangent at y).
  - Remainder: |ℓ(u) − ℓ(0) − ½u²ℓ''(0)| ≤ u²ω(|u|), where ω is a modulus of ∂²_u b. This gives
    ‖Φ_λ − Φ_0 − λ²Ψ₂‖ ≤ ½∫_0^h λ²v²ω(λv)dv ≤ (R³/6)λ²ω(Rλ), the constant of Lemma 3.3.
  - The restriction λ ≤ r/(2R) keeps |u| = λv ≤ r/2, where Lemma 3.1 gives sin(β − θ) ≥ r/(2R).
  - The explicit common modulus of Lemma 3.4(c), ω(s) = L₁ω_𝗋(L_βs) + L₂L_βs, is right. Write Ξ(ϱ, σ) = −1/(ϱσ³) on
    [𝗋₋, 𝗋₊] × [r/(2R), 1].
    - |∂_ϱΞ| = 1/(ϱ²σ³) ≤ (2R/r)³𝗋₋^{−2} = L₁, and |∂_σΞ| = 3/(ϱσ⁴) ≤ 3(2R/r)⁴𝗋₋^{−1} = L₂.
    - |∂_uβ₊| = 1/(𝗋 sin) ≤ 2R/(𝗋₋r) = L_β, and |sin(β − θ) − sin(β' − θ)| ≤ |β − β'|.
    - Lemma 3.1 gives sin ≥ r/(2R) for |u| ≤ r/2, from r ≤ |u| + R sin.
- **Lemma 4.1: F ≥ F∘ψ.**
  - F(θ) = h(θ)ρ(θ + π/2) = max_{p∈K} det(y(θ), p), the maximum attained at p = x(θ + π) = −x(θ).
  - F(ψ(θ)) = det(x(ψ(θ)), y(ψ(θ))) = det(y(θ), y(ψ(θ))), and y(ψ(θ)) ∈ K, so F(ψ(θ)) ≤ F(θ).
  - This holds for every body of the class; no Radon assumption is used.
- **Conjugacy on Radon bodies (Lemma 4.2), and k(x)k(x*) = c^{−4}.**
  - Φ_0 ≡ c gives y = (c/h)e' and y' = −(c/h²)x. So the tangent at y is parallel to x, x(ψ) = y and h(ψ) = c/|x|.
  - y(ψ(θ)) = −x(θ), and ψ∘ψ = id + π, because ψ(α) ∈ (α, α + π).
  - (iii): compare |y'| = c|x|/h² with |y'| = 𝗋(ψ)ψ', where ψ' = h𝗋/|x|². This gives 𝗋 · 𝗋∘ψ = c|x|³/h³. The right-hand side is
    positive, so 𝗋 > 0 without any C²₊ hypothesis. This is the R2 step, correct for h ∈ C² only.
  - (iv): q∘ψ = 𝗋(ψ)h(ψ)³ = 𝗋(ψ)c³/|x|³, so q · q∘ψ = c⁴. With k = 1/q (Remark 4.3: k = κ/⟨x, n⟩³ = 1/(𝗋h³)) this is
    c⁴k(x)k(x*) = 1.
  - (v): Lemma 3.2 with F ≡ c gives Ψ₂ = −c³/(6q∘ψ) = −q/(6c) and Ψ₂∘ψ = −c³/(6q). These are equal iff q ≡ c².
  - Remark 4.3 (BMT one-liner): parametrise with det(X, X') = 1, so dt/dθ = 𝗋h, X' = e'/h and X'' = −x/(𝗋h³) = −kX. From
    X∘σ = cX' and X'∘σ = −c^{−1}X, differentiation gives σ' = c²k(X). Then (σ∘σ)' = 1 gives c⁴k(X∘σ)k(X) = 1. Correct, and
    consistent with BMT's normalisation c = 1.
- **Lemma 4.4 (ellipses).** h'' + h = c²h^{−3} has the first integral h'² + h² + c²h^{−2} = E. Then u = h² satisfies
  u'' = 2E − 4u, so u = ⟨Me, e⟩ with M = [[E/2 + A, B], [B, E/2 − A]]. M is positive definite because u > 0, so h = |M^{1/2}e| and
  K = M^{1/2}B. Correct.
- **Example 4.5.**
  - (u + u'')(φ₁(s)) = ρ₁³/(𝗋₁h₁³) comes from the curvature formula for φ ↦ e(φ)/u(φ). Together with u + u'' = 𝗋₁(· − π/2) on
    [π/2, π], this shows that K = L° is convex.
  - det(x₁, z) = 1 and z' = −x₁/h₁² give the normal at z(s) and h_K(φ₁(s) + π/2) = 1/|x₁(s)|. Hence Φ_0 ≡ 1 on both quarters.
  - K is not an ellipse: it contains a unit-circle arc, an ellipse containing such an arc is B, and K ≠ B. Correct.
- **Theorem 1.1 (Steps 1–6) and Corollaries 1.2–1.4.**
  - Step 1: r = ½ min h₀ and R = 2 max h₀; Proposition 2.6(c) gives λ_n → 0, c_n → c₀ and Φ_0(K₀) ≡ c₀.
  - Step 2: Lemma 4.2(iii) gives 𝗋₀ > 0; then K₀, K_n ∈ 𝒦.
  - Step 3: Lemma 3.3 with the common ω of Lemma 3.4(c).
  - Step 4: F_n ≥ F_n∘ψ_n gives λ_n²(Ψ₂∘ψ_n − Ψ₂) ≥ ε_n − ε_n∘ψ_n ≥ −2‖ε_n‖ ≥ −(R³/3)λ_n²ω(Rλ_n).
  - Step 5: Lemma 3.4(b) gives f∘ψ₀ ≥ f. Then f(θ) = f(ψ₀(ψ₀(θ))) ≥ f(ψ₀(θ)) ≥ f(θ), using that f is π-periodic.
  - Step 6: Lemmas 4.2(v) and 4.4.
  - The reduction to A_n = id uses (AK)^D = A(K^D) and that A_nK_n is symmetric. Corollary 1.2 is the constant sequence.
  - Corollary 1.3 argues by contradiction, in the F2 form; the existence claim is Example 4.5.
  - Corollary 1.4 uses Arzelà–Ascoli in C^{m,α} ⊂⊂ C^m with m ≥ 2, then Theorem 1.1.
  - All correct. No gap was found.
- **§6.1, Remark 6.1, Remark 6.2.**
  - §6.1 is a labelled heuristic. The envelope formula ∂_sρ_{K_s}(θ + π/2) = ρ(θ + π/2)v(ψ)/h(ψ) is consistent with (3.2) and
    (K3), and gives d/ds Φ_0 = c(g + g∘ψ).
  - Remark 6.1: sin β − sin(kβ)/(k cos β) = (k² − 4)β³/6 + O(k⁴β⁵) for k ≡ 2 (mod 4), and 2β + O(k²β³) for k ≡ 0 (mod 4).
  - μ₆ ≈ (16/3)β³, so μ₆² ≈ (256/9)β⁶. ½ − D = (β + sin β cos β)/π, and μ₂ ≡ 0.
  - Remark 6.2: the three estimates and C_* are correct. They use (3.1), (K2) with |γ − β| ≤ L|Δ|, and |F'| ≥ c₁r²|Δ|.

## 5. Numerical checks

- **Paper's own script.** `code/test_radon.py` (with `geom.py`) was re-run in /tmp. Its output is byte-identical to
  `code/test_radon_output.txt` (md5 261cb2823850c5972aba6899c0dee9c5). Every number in §6.4 is in that file:
  - min 𝗋₁ = 0.08165703;
  - 2.22e-16, 2.22e-15 and 9.95e-11, quoted as 1.0·10⁻¹⁰;
  - k ∈ [0.157046, 10.486895] at 200 points;
  - max|Ψ₂ − Ψ₂∘ψ| = 1.10756 on the 23-angle grid;
  - at θ = 0.3: −0.26988627, −0.27185274, −0.27234686, −0.27247053, and Ψ₂ = −0.27251177.

  The methods stated in §6.4 (Brent's method, 48-point Gauss–Legendre, central differences, 23 angles, 200 points) are those of
  the code.
- **Own independent code.** `code_audit2/audit2_checks.py` (md5 76b66f1b580e568061df60f5e4486fea), output
  `code_audit2/audit2_checks_output.txt` (md5 9226e5cacd8e739f844d56d4856bade9). It is deterministic, runs in about 7 s, and shares
  no code with `code/`.
  - **A. Smooth non-elliptic, non-Radon body,** h = 1 + 0.05 cos 2θ + 0.02 cos 4θ + 0.01 sin 6θ.
    - Body data: min 𝗋 = 0.325, and Φ_0 ranges over [0.9553, 1.0358].
    - Method: cap areas by Green's formula with Brent roots and composite 40-point Gauss–Legendre.
    - The three closed forms of Ψ₂ agree to 1.1e-16. The finite-difference h³ℓ''(0)/12 agrees to ≤ 1e-6, the error of the
      differences.
    - (Φ_λ − Φ_0)/λ² for λ = 0.2 … 0.0125, after Richardson extrapolation, equals Ψ₂ to 5e-9 – 2.6e-7 at five angles. For example,
      at θ = 0.7: −0.143943, −0.143270, −0.143087, −0.143040, −0.143028, giving −0.1430241 against Ψ₂ = −0.1430241.
    - Proposition 2.6(a), λ ∈ {0.05, 0.2, 0.5, 0.8, 0.999}: min(Φ_0 − Φ_λ) = 2.4e-4 ≥ 0, and
      max (Φ_0 − Φ_λ)/((λ/2)Φ_0) = 0.495 ≤ 1.
    - Lemma 4.1: min(F − F∘ψ) = 3.7e-8 ≥ 0.
    - Remark 6.2: max (F − F∘ψ)/F'² = 1.52 ≤ C_* = 19.7.
  - **B. Radon body of Example 4.5,** with g the normalised C^∞ bump exp(−1/((s − π/8)(3π/8 − s))) and ε = 0.005415, so that
    ε‖g‖, ε‖g + g''‖ ≤ 0.45.
    - Construction: the closed curve x₁, z = e'/h₁, −x₁, −z. h_K is computed by maximising ⟨p, e(θ)⟩ and ρ by polar-angle root
      finding; k = det(p', p'')/det(p, p')³ is computed by 5-point differences of the parametrisation. None of this uses the
      support-function formulas.
    - max|h_K(θ)ρ(θ + π/2) − 1| = 4.4e-16 at 37 angles.
    - Conjugates are computed as the boundary point in the tangent direction: max|x** + x| = 7.4e-10, and
      **max|c⁴k(x)k(x*) − 1| = 3.1e-9** at 73 points, with c = 1.
    - k ∈ [0.559, 1.788], so the body is not an ellipse.
    - Lemma 4.2(iii), 𝗋 · 𝗋∘ψ = c|x|³/h³: relative error 3.1e-9.
    - Lemma 4.2(v): the finite-difference h³ℓ''(0)/12 agrees with −q/(6c), and at ψ(θ) with −c³/(6q), to ≤ 2e-6. The
      obstruction Ψ₂ − Ψ₂∘ψ is −0.092 at θ = 0.6 and +0.083 at θ = 2.5, and 0 where the body is a circular arc.
    - Expansion: (Φ_λ − 1)/λ² extrapolates to Ψ₂. For example, at θ = 0.6: −0.2190078 against −0.219007 / −0.219009.
  - **C. Remark 6.1.**
    - For kβ ≤ 1, 2 ≤ k ≤ 402 and β ≥ 1e-4: max|μ_k − (k² − 4)β³/6|/(k⁴β⁵) = 5.72 (k ≡ 2 mod 4), and
      max|μ_k − 2β|/(k²β³) = 0.167 (k ≡ 0 mod 4). So the constants are absolute.
    - μ₆²/((256/9)β⁶) = 0.9704, 0.9973 and 0.9997 at β = 0.1, 0.03 and 0.01.
    - c(α) equals μ₆² (minimum over even k ≤ 4000). ½ − D matches (β + sin β cos β)/π to 1e-12, and μ₂ = 0.
  - **D. Proposition 2.3 on polygons.**
    - On a random origin-symmetric hexagon with D ∈ {0.05, 0.25, 0.45}, max_{θ,φ}(⟨m(θ), e(φ)⟩ − t_δ(φ)) ≤ 7.4e-16: every
      δ-chord midpoint lies in K_δ.
    - Control: a triangle gives +2.0e-3, +7.2e-2 and +2.6e-1, so symmetry is needed and the test is not vacuous.
- §6.4 body. With h₁ − 1 = 0.05 sin⁴(2s)(1 + 0.7 cos 2s), the support function across each junction is 1 + 0.24t⁴ on one side and
  1 − 1.36t⁴ on the other, up to O(t⁵). So the completed body has a C³ support function, not C⁴. This confirms the writer's count
  (STATUS item 9); C² suffices for Lemma 4.2. §6.4 does not say so; an optional addition is given in §7.

## 6. STATUS.md flagged items

1. Lemma 4.2(iii), the R2 proof: correct by hand (§4), and numerically to 3.1e-9 (§5B).
2. Lemmas 3.1 and 3.4, the explicit common modulus: correct, including L₁, L₂, L_β and sin(β₊ − θ) ≥ r/(2R) for |u| ≤ r/2.
3. The constant R³/6 and −(R³/3)ω(Rλ_n) in Step 4: correct (§4).
4. Proposition 2.6 constants, (c) with general r ≤ R, and (2.3): correct. (a) was checked numerically for λ up to 0.999.
5. Corollary 1.4 in general form: correct. John's theorem is used without citation, which is acceptable for a standard fact. The
   implication after Problem 6.3 is worded as "would show" and handles m correctly.
6. Example 4.5: the verification is correct. It was reproduced numerically with a C^∞ bump (§5B). The classical curvature formulas
   are used without citation, which is acceptable.
7. Lemma 4.4: correct (Ermakov–Pinney).
8. Remark 6.1: expansions, constants, c(α) ≤ μ₆² and the [ANRSY] page attributions are correct (§2, §4, §5C).
9. §6.4: the numbers are reproduced byte for byte and the methods match. The file name cited in §6.4, `code/test_radon.out`, no
   longer exists (renamed to `code/test_radon_output.txt`) → **Fix 1**. The C³ count is right (§5).
10. [BMT] numbering and reading: confirmed in the arXiv source (§2).
11. Remark 2.8(ii): JH = (√3/2)H° and the GL(2) invariance are correct (§4).
12. ℓ_p/ℓ_q curves: as in [MS]. The curvature claim (0 on one side, ∞ on the other, since q < 2 iff p > 2) is correct.
13. Zawalski citations: confirmed (§2).
14. Radon 1916: the bibliography follows JFM 46.1114.08. The page discrepancies in secondary sources are recorded in STATUS; this is
    acceptable, and the claims rest on JFM and [MS].
15. Rodriguez Marcondes–Stancu: the quotation is verbatim; I checked it on the repository record.
16. Uncited standard facts (Blaschke selection, Arzelà–Ascoli, John, Danskin): acceptable. Busemann–Petty Problem 5 is identified
    with Φ_0 ≡ const, consistent with [Za].
17. Text: read in full. Apart from Fixes 2 and 3, no overclaim, and nothing about the single-D case.

STATUS.md itself is not part of the paper. After the coordinator's rename it is internally inconsistent:
- line 231 cites `code/test_radon_output.txt`;
- lines 359–360 still give the md5 and the reproduction for `test_radon.out`;
- lines 366–367 say that `test_radon_output.txt` "matches the `*.out` rule".

This is for the coordinator to tidy. It does not affect the verdict.

## 7. Fixes

Required (each is a single replacement in `main.tex`; the fixed copy compiles cleanly, 13 pp., see §1):

- **Fix 1** — §6.4, tex line 535, first paragraph. The cited output file does not exist.
  Replace `output in \texttt{code/test\_radon.out}`
  with `output in \texttt{code/test\_radon\_output.txt}`.
- **Fix 2** — §1.2, tex line 90, the last paragraph's second sentence. As written, it attributes to [ANRSY] a non-uniformity that
  is proved only for its argument.
  Replace
  `\cite[Theorem~1.1]{ANRSY} does not exclude this, because its neighbourhood of the disc is not uniform as $D\to\frac12$ (Remark~\ref{rem:multipliers}).`
  with
  `\cite[Theorem~1.1]{ANRSY} does not exclude this: it concerns densities in a fixed compact subinterval of $(0,\frac12)$, and its proof does not give a neighbourhood of the disc that is uniform as $D\to\frac12$ (Remark~\ref{rem:multipliers}).`
- **Fix 3** — §6.5, tex line 547, third paragraph. As written, the implication fails for m ≥ 3.
  Replace
  `the last possibility would be excluded by a positive answer to Problem~\ref{prob:local}.`
  with
  `the last possibility would be excluded by a positive answer to Problem~\ref{prob:local} with $m=2$.`

After the fixes, rebuild with the pinned four passes and update the md5s in STATUS.md.

Optional (not required):
- §6.4, tex line 535. Replace `instead of near them, and $\min\rc_1\approx0.0817$.`
  with `instead of near them, so the completed body has a support function of class $C^3$ (not $C^4$), which suffices for Lemma~\ref{lem:radon}; $\min\rc_1\approx0.0817$.`

## 8. Verdict

**PASS WITH FIXES** (Fixes 1–3 of §7).

## Re-review of revision 1

Re-review finished 2026-12-08 17:52 UTC. `REVISIONS.md` was read; `AUDIT_paper_1.md` was not. No git write commands were run.
Only this section and two scratch files were written: `code_audit2/rereview1_checks.py` (md5 ed3da44098f08da33bde1304b2286a21) and
its output `code_audit2/rereview1_checks_output.txt` (md5 a9cfb6b6daf24363816986ef3f504735).

**Verdict: PASS.**

Versions compared:
- Audited draft: commit fd9acd3, `main.tex` md5 4e5ed65a249a6401f3552b3717a6ce6a.
- Revision 1: `main.tex` md5 fc13e059a9ea1c62dd4c1ab99892e919 and `main.pdf` md5 0e79ef47eaa0e0cfceb559ba99c8df5d, 13 pp. These are
  the values recorded in STATUS.md (lines 32–33 and 404) and in `REVISIONS.md`.

**Scope of the diff.** `git diff fd9acd3 -- paper/flotation-homothety/main.tex` changes four source lines, 90, 536, 545 and 547.
This was also confirmed by a line-by-line comparison; the line count is unchanged. The word diff contains exactly the six changes
listed in `REVISIONS.md` and nothing else. No other statement, proof, number or constant changed. The acknowledgment line (550) is
unchanged, and the added text contains no company or product names.

**My three fixes.** Each is applied with my exact replacement text, and the old text no longer occurs (checked by string matching):
- Fix 1, the file name `code/test\_radon\_output.txt` in §6.4. The paragraph is on line 536; my report said 535, but the replacement
  text identifies the place unambiguously.
- Fix 2, the §1.2 sentence on [ANRSY, Theorem 1.1], line 90.
- Fix 3, "Problem~\ref{prob:local} with $m=2$" in §6.5, line 547.

**The other auditor's changes.**
- **§6.4, regularity of the numerical body (line 536).** The new text says that the body is built by the construction of Example 4.5
  and is a Radon body with constant 1. It says the proof of Example 4.5 applies except at the junctions, gives the four junction
  expansions, and concludes that h_K is C³ but not C⁴, which suffices for Lemmas 3.3 and 4.2. Non-ellipticity is seen from the values
  of k. All of this is correct.
  - A symbolic computation, including the inverse series of φ₁ for 1/ρ₁, gives the four expressions for h_K at the junctions:

    | junction | side | expression |
    |---|---|---|
    | 0 | h₁(t) | 1 + (34/25)t⁴ + O(t⁶) |
    | 0 | 1/ρ₁(π/2 − t) | 1 − (6/25)t⁴ + O(t⁶) |
    | π/2 | h₁(π/2 − t) | 1 + (6/25)t⁴ + O(t⁶) |
    | π/2 | 1/ρ₁(t) | 1 − (34/25)t⁴ + O(t⁶) |

  - These are exactly 1 ± 1.36t⁴ and 1 ± 0.24t⁴ as stated. The coefficients of t, t², t³ and t⁵ vanish on every side, so h_K ∈ C³.
    The t⁴ coefficients differ, so h_K ∉ C⁴. A direct numerical inversion of φ₁ agrees with the series to the expected O(t⁸).
  - "The two expressions for 1/ρ are the same functions shifted by π/2" is the Radon relation 1/ρ(φ) = h_K(φ − π/2). So u = 1/ρ is C³
    across the junctions and (S3) still applies. That is the one place where the proof of Example 4.5 used "identically 1 near the
    junctions" for smoothness; the other was the unit-circle-arc argument against an ellipse, which the new text replaces.
  - The replacement of the non-ellipse argument by the k-values is evidence, consistent with the section's status. Non-ellipticity
    also follows rigorously from h_K ∉ C⁴. Lemmas 3.3 and 4.2 need only h ∈ C² with 𝗋 > 0, so "suffices" is right. All references
    resolve correctly (Lemma 3.3, Lemma 4.2, Example 4.5).
- **§6.5, non-C² limits (line 547).** "But these need not have C² support functions" became "but our arguments do not show that these
  limits have C² support functions, and many Radon bodies do not have them. Examples of the latter …". This removes an unproved claim
  that such limits occur. The new statement is true: the (4n+2)-gons and the mixed ℓ_p-ℓ_q circles, and their affine images, are
  Radon bodies without C² support functions. It is consistent with the abstract, §1.6 and the summary sentence of §6.5.
  - Cosmetic only: "the latter" now occurs in two consecutive sentences with different referents ("Examples of the latter", "The
    latter curves"). It is still readable, and no fix is needed.
- **§6.5, the added proof after Problem 6.3 (line 545).** I checked it completely, and it is correct.
  1. m, γ and ε₀ come from the positive answer. C = C(m, r, R) is fixed before η, so there is no circularity. ε = min(ε₀, ε(η)) is
     the corollary's value for the class 𝒞 with the same m.
  2. E = TB with T symmetric positive definite, by polar decomposition of the GL(2) map in the definition of an ellipse centred at
     the origin.
  3. h_E(θ) = |Te(θ)|. From ‖h_K − h_E‖ ≤ ‖h_K − h_E‖_{C^m} < η < r/2 (the paper's C^m norm contains the sup norm) and r ≤ h_K ≤ R,
     the eigenvalues min|Te| and max|Te| lie in (r/2, R + r/2) ⊂ [r/2, 2R]. The sentence uses ‖h_K − h_E‖ < r/2 implicitly, through
     the choice η < r/2.
  4. Since T is symmetric, h_{T⁻¹K}(v) = h_K(T⁻¹v). With 1-homogeneity and h_{T⁻¹E} = h_B = 1 this gives the identity
     h_{T⁻¹K}(θ) − 1 = |T⁻¹e(θ)|(h_K − h_E)(θ_T). Numerically, with T having eigenvalues 0.7 and 1.6 and the trigonometric body of
     §5A, the identity holds to 1.9e-11 at 40 angles.
  5. θ ↦ θ_T is a smooth circle diffeomorphism with θ_T' = det(T⁻¹)/|T⁻¹e|². The derivatives up to order m of θ_T and of |T⁻¹e(θ)|
     are bounded on the compact set of T with eigenvalues in [r/2, 2R]. The Leibniz and Faà di Bruno formulas then give
     ‖h_{T⁻¹K} − 1‖_{C^m} ≤ C(m, r, R)‖h_K − h_E‖_{C^m} < Cη < γ.
  6. K ∈ 𝒞 is origin-symmetric, h_{T⁻¹K} ∈ C^m, and D ∈ (½ − ε, ½) ⊂ (½ − ε₀, ½). The positive answer with A = T⁻¹ gives that K is an
     ellipse.

  The conditional "would show" sentence before it is unchanged and is now proved.

**Build.** A copy of the revised `main.tex` in `/tmp/audit2_rev1` was built with four pdflatex passes, `SOURCE_DATE_EPOCH=1796751699`
and `FORCE_SOURCE_DATE=1`.
- Every pass exits 0, and the log has no warning, no undefined reference or citation, and no over- or underfull box.
- The PDF has md5 0e79ef47eaa0e0cfceb559ba99c8df5d, byte-identical to the committed `main.pdf`, with 13 pages.
- The metadata is unchanged: Title as before, Author "Curated by Paata Ivanisvili", Subject, Keywords, Creator and Producer empty,
  and CreationDate 2026-12-08 17:41:39 UTC.

**STATUS.md.** Its md5 values match the files. The inconsistencies about the output file name that I noted in §6 are resolved: the
code section names `code/test_radon_output.txt` throughout, and `code/test_radon_output.txt` still has md5
261cb2823850c5972aba6899c0dee9c5.
