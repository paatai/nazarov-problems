# Paper audit 2 (independent) — paper/centers-mean-width

**Status: DONE (2026-12-07, last saved 19:09 UTC). Verdict: PASS WITH MINOR REVISIONS — four required changes (R1–R4,
exact text below), nine optional ones (O1–O9).**

Audited version: `main.tex` md5 303a5e5b47353d2ece54295897500d4a, `main.pdf` md5 62f705d4b325b4028dbcdb87172316ef (both
re-checked; they agree with `STATUS.md`). `AUDIT_paper_1.md` was not read. Scratch: `/tmp/cmw_paper_audit2_x7/` only. No
git write command was run, and no other repository file was written.

Summary. I found no mathematical error. Every theorem, proposition, lemma and corollary is either on the verified list of
`targets/centers-mean-width/AUDIT.md` (as tabulated in `STATUS.md`), one of the 11 "beyond" items (all valid, see Duty 2), or
standard. Every use of the unrefereed preprint (MRTY) for d ≥ 3 is labelled conditional in the statement itself. Fixes F1–F3
are applied. Numerics rerun byte-identically, and the build is clean. The required changes are:
- R1: the abstract sentence on bodies of revolution says more than Theorem 1.3 proves;
- R2: a one-line justification is missing in Proposition 7.3 (f_d(ℓ) ≥ 0);
- R3: the novelty claim for Lemma 4.1 drops the "likely folklore" caveat of the hostile audit;
- R4: one citation sentence attributes the characterization of the Steiner point to sources and sections that do not (or
  cannot be shown to) contain it.

## Duty 1 — statements and proofs

**Scope and conditional labels.**
- Nothing in the paper exceeds the verified list plus the 11 "beyond" items. The paper also does not claim anything that
  `STATUS.md` lists as not claimed: a value of B_d for d ≥ 3, an answer to Problem 6.4, whether B_d < (d−1)/d + D_d, or an
  unconditional M_d for d ≥ 3.
- MRTY is used only through (H_d) and (H'_d), which are defined in §1.3. Every statement that uses them for some d ≥ 3 carries
  the label in the statement itself:
  - Theorem 1.2(iii): "(Conditional on (H_d).)";
  - Theorem 1.4(ii): "(Conditional on (H'_d) if d ≥ 3; unconditional for d = 2.)";
  - Proposition 7.4(a),(b): "upper bound conditional on (H'_d) if d ≥ 3";
  - the remarks after Theorems 1.2 and 1.4, the sentence after the proof of Theorem 1.4, §8 ("equals M_d under (H'_d)"), §9
    Problems 1–2, and the abstract.
- (H_d) ⟹ (H'_d) is correct (take u along c(∂K) − c(K) and use w_K(u) ≤ diam K). (H_2) is the published NRY theorem since
  D_2 = 1/6.
- The lower bounds come from the unconditional computation in Proposition 7.3, so M_d ≥ D_d/γ_d is unconditional, as stated.

**Definition of T** (§1.4, lines 150–157).
- T is defined with the widths w_ω(t) = w_{K_t}(ω), not with support functions; Remark 4.4(a) shows why. This matches §8.1 of
  `blind_reconstruction_A.md`.
- τ(ω) is the *smallest* maximizer, T = sup τ and T⁺ = sup τ⁺. This matches the T_S/T_L remark of `AUDIT.md`:
  - Proposition 3.4 (Steiner half) is proved with T = T_S, which is the stronger form;
  - Proposition 4.3 (centroid half) holds for *every* maximizer, hence for both T_S and T_L.
- The abstract's "the supremum of the times at which the widths … stop increasing" is the same T.

**Steiner half (§3).**
- Theorem 3.1 and Corollary 3.2 are on the verified list. The planar check s₁(W_n) = ½ + (1/π) arctan n is correct, since
  Φ_2(a) = ½ + arctan(a)/π.
- Lemma 3.3 is correct.
- Proposition 3.4 is correct, including strictness:
  - Ψ < 1 on E, so the first inequality is strict when μ(E) > 0;
  - if μ(E) = 0, then s₁ ≤ ½ < (1+T)/2 for T > 0;
  - the inclusion E ⊂ {t ≤ τ(ω)} uses the smallest maximizer, as it should.

**Centroid half (§4).**
- Lemma 4.1 is correct. The width domination bounds every chord of K parallel to e = (q−p)/|q−p| by |q−p|. The prism formula
  and the inclusion (1−λ)K + λL ⊇ λp + (1−λ)K + [0, λ|q−p|e] then give the bound. The equality example ([0,1]^n and the edge
  [0,e₁]) is right.
- Corollary 4.2 and Proposition 4.3 are correct for every maximizer τ ∈ (0,1]. The Chebyshev step is valid because
  A = m·(τ−t)^{d−2} is bounded, even though m may be unbounded near τ.
- Remark 4.4 is correct:
  - (a) For the oblique cone, all widths decrease, while the support-function peak time is 1 and c₁ = 1/(d+1) < 1/d.
  - (b) The wedges give c₁ → 1/d.
  - (c) See Duty 2, item 4.

**Theorem 1.1 (§5).**
- The upper bound is strict in both cases:
  - if T > 0, by Proposition 3.4;
  - if T = 0, because s₁ ≤ ½ and c₁ > 0.
- Wedges W_n:
  - T(W_n) = 1 via ω = e_d;
  - β(θ) > 0 when |θ_d| > 2/n, since |θ₁| + |θ_y| ≤ √2;
  - s₁ ≥ σ{|θ_d| > 2/n} → 1 and c₁ → 1/d.
- Hence S_d = (d−1)/d, and the supremum is not attained.

**Theorem 1.3.**
- The proof is correct. For bodies of revolution τ(ω) = τ₀ and τ⁺(ω) = τ₁ for every ω, and A = κ r^{d−1} is nondecreasing on
  [0, τ₁], so c₁ ≥ τ₁/2.
- Since s(K) and c(K) lie on the axis, |⟨s − c, u⟩| = |s₁ − c₁||u₁| < ½|u₁| ≤ ½w_K(u).
- The frusta F_n give s₁ → 1 and c₁ → ½, for u along the axis only.
- The theorem as stated ("cannot be decreased, already for u parallel to the axis") is right. The abstract overstates it
  (R1): for u ⊥ axis the left side is 0, and for oblique u no sharpness is proved.

**§6, the boundary centroid.**
- Lemma 6.1 (cutting at a level) is correct: the projection onto {x₁ = τ} is 1-Lipschitz and covers the section, and b₁ > 0.
- Lemma 6.2: see Duty 2, item 2.
- Theorem 1.2(i) is correct:
  - T = τ(e₂) is the smallest maximizer of the concave chord length f, so f is nondecreasing on [0, T];
  - the scaling identity ∫_{∂Q}(x₁ − T/2) = T²∫_{∂Q'}(x₁ − ½) holds, and Lemma 6.1 with β = T/2 ≤ τ = T gives b₁ ≥ T/2;
  - strictness for T = 0 uses b₁ > 0;
  - for the trapezoids, b₁(W_n) = (2n² + 2n + √(1+n²))/(4n² + 2n + 2√(1+n²)) → ½ (recomputed), so B₂ = ½ and it is not
    attained.
- Proposition 6.3 is correct:
  - β(θ) > 0 when |θ_d| > (n+1)/n²;
  - the three boundary pieces and their limits 2 and 1/(d−1) were recomputed, so b₁(V_n) → 1/(2(d−1)).
- Theorem 1.2(ii) and (iii) are correct:
  - (ii): B_d ≤ 1 holds because s₁ < 1 and b₁ ≥ 0.
  - (iii) is conditional on (H_d), with strict inequality for each body and only "≤" for B_d.
  - The value is B₃ ≤ 5/3 − √(2/3) = 0.8501701… (checked against the code output 0.850170086). "≤" is used in Theorem 1.2,
    in the remark after it, in §6.2 ("The strict inequality for each body gives only '≤' for the supremum") and in §9.
- Problem 6.4 is clearly stated as open.
- Proposition 6.5 and Theorem 1.2(iv) are correct:
  - Q' = T⁻¹Q has peak times τ(ω)/T, hence T(Q') = 1; the scaling factor is T^d ≥ 0;
  - Lemma 6.1 applies with β = T/(2(d−1)) ≤ T;
  - the bound ½ + (d−2)T/(2(d−1)) ≤ (2d−3)/(2d−2) is strict for T > 0, and the T = 0 case is handled.
- Remark 6.6 is fine: (a) holds, (b) is a heuristic (Duty 2, item 11), and (c) is numerical evidence.

**§7, the mean width.**
- Lemma 7.1: (7.1) is strict, since equality forces K = S. For the γ_d formula and bounds see Duty 2, item 7.
- Lemma 7.2 is correct. Recomputed: I₀ = ½, I₁ = (1+λ)/6, I₂ = (1+2λ)/12, and f₃ = 1 − 1/(2μ) − μ/3 with maximum
  1 − √(2/3) at λ* = √(3/2) − 1 = 0.224745 (the code gives lambda* = 0.224745).
- Proposition 7.3 is correct, with one gap.
  - The bodies, the centroid formulae and all boundary pieces were recomputed.
  - Gap: the proof shows ⟨c(K_ε) − c(∂K_ε), e₁⟩ → I₂/I₁ − I₁/I₀ = f_d(ℓ), so |c(K_ε) − c(∂K_ε)| → |f_d(ℓ)|. The stated limit
    f_d(ℓ) needs f_d(ℓ) ≥ 0, which is true (I₁² ≤ I₀I₂ by Cauchy–Schwarz) but not said (R2).
  - All applications use a maximizer ℓ with f_d(ℓ) = D_d ≥ 1/6 > 0, or λ = 0 with f₃ = 1/6, so no result is affected.
- The proof of Theorem C (Minkowski–Radon) is correct (cone comparison; ∫₀^w s(w−s)^{d−1}/∫₀^w (w−s)^{d−1} = w/(d+1)).
- Theorem 1.4:
  - (i) is unconditional.
  - (ii) is unconditional for d = 2 (NRY diameter bound) and conditional on (H'_d) for d ≥ 3; strictness comes from (7.1);
    M₂ = π/12, and M₃ = 2 − (2/3)√6 conditionally.
  - (iii) is unconditional (Theorem C and (7.1)); the outer bounds are Duty 2, item 7.
- Proposition 7.4 is correct:
  - (a) diam ≤ 2R and R(K_ε) → ½;
  - (b) the dominated-convergence majorants are right for −1 < p < 0, p = 0 and p > 0;
  - (c) the cones C_ε give c₁ = d/(d+1) and b₁ → (d−1)/d (recomputed); w_min ≤ 2ε, r ≤ ε, V_k → 0 for k ≥ 2, and monotone
    convergence works for p ≤ −1; the surface area appears only for d ≥ 3 (F1).
- Proposition 7.5 is correct:
  - (b) recomputed: c₁ = (2β+1)/4 and b₁ → (1+β)/3;
  - (d): Duty 2, item 9.

## Duty 2 — the 11 statements beyond the verified list (blind check)

1. **Remark 3.5 — VALID.**
   - For each ω, the slice {t : (ω,t) ∈ E} differs from (0, τ(ω)) by a countable set. On (0, τ) a derivative w'_ω = 0 would
     contradict strict increase, and on (τ, 1) w'_ω ≤ 0.
   - E is Borel: G_ω(t) is jointly continuous on S_⊥ × (0,1), and one-sided derivatives are limits of continuous quotients.
     Tonelli then gives μ(E) = ∫τ dσ_⊥ and measurability of τ.
   - For d = 2, τ(e₂) = τ(−e₂) = T.
   - The example K = conv(B_r ∪ (e₁ + [−e₂,e₂])) works:
     - K_t = (1−t)B_r + t[−e₂,e₂] and w_ω(t) = 2(1−t)r + 2t|ω₂|;
     - τ(ω) = 1 if |ω₂| > r and 0 otherwise, so T = 1;
     - ∫τ dσ_⊥ = σ_⊥{|ω₂| > r} → 0 as r → 1, since d ≥ 3.
2. **Lemma 6.2, the new proof — VALID.**
   - χ = ρ − f' = (√(1+G'²) − G') + (√(1+g'²) + g') is nondecreasing.
   - ρ and f' are in L¹, and ∫₀¹ f' = f(1) − f(0): f is monotone, continuous, and locally Lipschitz inside.
   - ∫(t−½)χ = ∫(t−½)(χ(t) − χ(½)) ≥ 0, hence ∫_{∂Q}(x₁−½) ≥ ½∫f' + ∫(t−½)f' = ∫t f' ≥ 0. No boundary terms arise.
3. **Closed forms for d = 3 — VALID** (rederived by hand).
   - Φ₃(a) = ½(1 + a/√(1+a²)). For W_n, a = n|sin φ| − |cos φ| = r sin(φ−φ₀) with r = √(1+n²); averaging with the
     antiderivative −arcsin(r cos θ/√(1+r²)) gives (5.2).
   - For V_n: r cos φ₀ = n², r sin φ₀ = n and √(1+r²) = √(1+n²+n⁴).
   - c₁(W_n) = ((2n+1)/12)/((3n+1)/6) = (2n+1)/(6n+2).
   - The b₁(V_n) formula equals (moment)/(area) from the three pieces with κ₁ = 2:
     - base 4n⁴;
     - lateral area 4√(1+n²)(n³ + n²/2), moment 4√(1+n²)(n³/2 + n²/3);
     - facets: area 2n√(1+n⁴), moment (2/3)n√(1+n⁴).
   - The code also checks these forms against exact polytope computations to 8.9·10⁻¹⁶.
4. **Remark 4.4(c) — VALID.** Proposition 4.3 gives c₁ ≥ T⁺/d. Theorem C with u = e₁, w = 1 and min = 0 gives c₁ ≥ 1/(d+1).
5. **The bound of Theorem 1.2(iii) is ≥ 1 for d ≥ 6 — VALID.** (d−1)/d + D_d ≥ (d−1)/d + 1/6 ≥ 1 if and only if d ≥ 6. The
   values 0.9393… and 0.9923… are 3/4 + 0.189345672 and 4/5 + 0.192332375 from the code output, and they are presented as
   numerical.
6. **T = 1 iff for all 0 ≤ s < r < 1 some width of K_r exceeds that of K_s — VALID.**
   - (⟹) Pick ω with τ(ω) > r; w_ω is strictly increasing on [0, τ(ω)].
   - (⟸, by contraposition) If T < 1, every w_ω is nonincreasing on [T, 1]; take s = T.
7. **Lemma 7.1 bounds and the outer bounds of Theorem 1.4(iii) — VALID.**
   - The density of u₁ gives γ_d = 2c_d/(d−1).
   - Cauchy–Schwarz gives γ_d < d^{−1/2}, strictly.
   - Strict log-convexity of Γ gives Γ(x+½)/Γ(x) < √x and Γ(x+1)/Γ(x+½) < √(x+½). With x = d/2, these yield
     √(2/(πd)) < γ_d < √(2/(πd))·√((d+1)/d), hence γ_d√d → √(2/π).
   - Then √d/6 < 1/(6γ_d), and d/((d+1)γ_d) < (d/(d+1))√(πd/2) < √(πd/2).
8. **Proposition 7.3, explicit error bounds — VALID** (recomputed).
   - Bottom 2ⁿεⁿI₀ and top ×√(1+ε⁴). End: (2εℓ(1))ⁿε².
   - Lateral facets: area nερJ₁ after normalization, with ρ ≤ √2 and J₁ ≤ ½.
   - |I₀E₁ − I₁E₀| ≤ I₀E₀ and denominator ≥ 2I₀², so the error is ≤ (ε² + (d−2)ε/√2)/(2I₀).
   - δ_ε = (nε² + ε⁴)^{1/2}, and h_S ≤ h_{K_ε} ≤ h_S + δ_ε gives the width, diameter and circumradius bounds.
   - The only gap is the sign of f_d (R2).
9. **Proposition 7.5(d), tetrahedron bound — VALID.**
   - c(∂T) = (V − Σμᵢvᵢ)/3, so ⟨c(T) − c(∂T), u⟩ = −t̄/12 + (1/3)Σμᵢtᵢ.
   - Σaᵢnᵢ = 0 gives μᵢ ≤ ½. With weights in [0, ½] summing to 1, (t₍₁₎+t₍₂₎)/2 ≤ Σμᵢtᵢ ≤ (t₍₃₎+t₍₄₎)/2.
   - Hence |⋯| ≤ (t₍₃₎ + t₍₄₎ − t₍₁₎ − t₍₂₎)/12 ≤ (t₍₄₎ − t₍₁₎)/6.
   - q(T) < 1/3 follows from (7.1).
   - T_ε is K_ε with d = 3 and λ = 0, and f₃(ℓ₀) = 1/6.
10. **§9 Problem 1, the θ-version — VALID.**
    - Replace 1/(2(d−1)) by θ in the proof of Proposition 6.5: β = θT ≤ T, so b₁ ≥ θT.
    - s₁ − b₁ ≤ ½ + (½ − θ)T ≤ 1 − θ, since θ ≤ ½. If T = 0, s₁ − b₁ < ½ ≤ 1 − θ.
    - Reflection gives B_d ≤ 1 − θ.
    - Remark: by V_n, the hypothesis can hold only for θ ≤ 1/(2(d−1)). This is harmless.
11. **Remark 6.6(b) — VALID as a heuristic.**
    - For bodies whose sections have smooth boundaries, the outer normal of ∂K at the support point of K_t in direction ν
      is ∝ (−∂_t h_{K_t}(ν), ν).
    - The coarea formula for x₁ on the lateral boundary gives the density ∫ √(1 + (∂_t h_{K_t}(ν))²) dS_{K_t}(ν).
    - ∂_t h_{K_t}(ν) is nonincreasing in t because G_ν is concave.
    - The remark is worded as an explanation, not a claim, and is qualified "(for smooth enough bodies)". Nothing depends on
      it.

## Duty 3 — citations and bibliographic data

All sources were consulted from /tmp (downloads in `/tmp/cmw_paper_audit2_x7/refs/`):
- metadata from Crossref and from zbMATH Open, including the JFM record for Radon;
- the publisher's preview of Schneider's 2nd edition (front matter and §1.7, pp. 44–51);
- the arXiv PDF of NRY and the arXiv abstract page of 2611.11635;
- the NRY TeX in `data/src/P139` and the MRTY TeX;
- the journal abstract page of Sch71 and the journal landing page of Sh66;
- independent published quotations of Rockafellar's Theorem 25.5 and of the Minkowski–Radon attribution.

| Ref | Bibliographic data | Pinpoints / use in the paper | Verdict |
|---|---|---|---|
| [CFG] | Springer-Verlag, New York, 1991, Problem Books in Mathematics (as in NRY's bibliography) | only as quoted by NRY | OK |
| [Eg] | Compositio Math. 21 (1969), 125–136 (zbMATH 0179.27401) | planar centroid/circumcentre | OK |
| [Ga] | Bull. Amer. Math. Soc. (N.S.) 39 (2002), no. 3, 355–405 (zbMATH 1019.26008; Crossref lists 355–406, probably counting a blank page) | Brunn–Minkowski in the proof of Theorem C | OK |
| [Gr] | Proc. Sympos. Pure Math. 7 (Convexity), AMS, 1963, 233–270 (zbMATH 0142.20503; DOI 10.1090/pspum/007/0156259) | "see also [Gr]" for Minkowski–Radon; a 2016 paper on Grünbaum's inequality cites Grünbaum's §6.1 for it | OK |
| [KLS] | Discrete Comput. Geom. 13 (1995), 541–559 | MRTY's localization lemma | OK |
| [MRTY] | Title and four authors as in the paper; arXiv:2611.11635, **v1 only** (submitted 8 Nov 2026), unrefereed | Theorem 1.1, §1 (MTY description, D_n increasing, D₂, D₃, lim D_n = 0.2016…) and §4 (extremal bodies) checked in the TeX | OK |
| [MTY] | Math. Ann. 390 (2024), 1155–1169 | D_d, lim D_d | OK |
| [NRY] | Discrete Comput. Geom. 73 (2025), no. 4, 1016–1036, DOI 10.1007/s00454-024-00650-0; arXiv:2305.15646 | quotations verbatim (TeX lines 70, 72, 706–707). "§1, p. 1" is correct. "§7, p. 18 of the arXiv version" is correct: the arXiv PDF has 18 pages, and §7 "Concluding remarks", with the quoted passage and the D_n conjecture, is on p. 18. [NRY, §§1–2] for Theorem A is correct. | OK |
| [Ra] | S.-B. Akad. Wiss. Wien (Math.-nat. Kl., Abt. IIa) 125 (1916), 241–258 (JFM 46.0412.01) | Minkowski–Radon. The attribution (Minkowski d = 2, 3; Radon general d) is the standard one. The JFM review mentions only the application to similarly layered bodies and Brunn's theorem; I could not inspect the original. | OK. Title spelling: see O6 |
| [Ro] | Princeton University Press, 1970 (Princeton Mathematical Series 28; zbMATH 0193.18401) | Theorem 25.5 is correct: a proper convex f is differentiable on a dense subset of int(dom f) whose complement there has measure zero, and ∇f is continuous on it (three independent quotations). Used for h_K, which is finite on ℝ^d. | OK |
| [Sch] | *Convex Bodies: The Brunn–Minkowski Theory*, Second Expanded Edition, Encyclopedia of Mathematics and its Applications 151, CUP, 2014 (zbMATH 1287.52001; title page verso "Second Edition 2014") | See the bullets after the table. | OK except line 81 (R4) |
| [Sch71] | Israel J. Math. 9 (1971), 241–249, DOI 10.1007/BF02771589 | Abstract: a map from convex bodies to E^d that is Minkowski additive, equivariant under proper motions and continuous is the Steiner point. This is exactly the characterization. "Rigid motions" in the paper is harmless: equivariance under a larger group is a stronger hypothesis, so the paper's statement follows from Sch71's. | OK |
| [Sc] | Quart. J. Math. Oxford Ser. (2) 40 (1989), 111–117 (as in NRY's bibliography) | planar centroid/circumcentre | OK |
| [Sh66] | Canad. J. Math. 18 (1966), 1294–1300, DOI 10.4153/CJM-1966-128-4 | The paper is on the Steiner point of polytopes; the full text was not accessible. The characterization for all convex bodies is Sch71's theorem, and Shephard's planar characterization is a different paper (J. London Math. Soc. 43 (1968)). | data OK; content claim not verifiable (R4) |

[Sch] pinpoints:
- Corollary 1.7.3 is verbatim right: "h_K is differentiable at u if and only if F(K,u) contains only one point x. In this
  case, x = ∇h_K(u)."
- §1.7 ("Functions representing convex sets"):
  - defines s(K) = κ_n⁻¹∫h(K,u)u du, which equals the paper's d∫h_K u dσ;
  - states Minkowski additivity, rigid-motion equivariance and s(K) ∈ relint K;
  - refers to §5.4 for the interpretation as a centroid of a boundary measure.
- §5.4 is "Moment vectors, curvature centroids, Minkowski tensors".
- §4.2 is "Steiner formula and support measures", in Chapter 4 "Support measures and intrinsic volumes". This is consistent
  with its use for intrinsic volumes and their continuity (checked by title; the text was not accessible; see O9).
- The characterization is not in §1.7 or §5.4: additive maps are §3.3 of the 2nd edition. So "see [Sch, Sections 1.7 and
  5.4] for these facts" (line 81) is imprecise (R4).

## Duty 4 — fixes F1–F3 and novelty

- **F1 applied.** Proposition 7.4(c) excludes the surface area for d = 2 ("for d ≥ 3, none in terms of the surface area"). The
  remark after it, and the remark after Theorem 1.4, recall the sharp perimeter bound of NRY for d = 2. The proof uses
  "surface area is 2V_{d−1} with 2 ≤ d−1 ≤ d".
- **F2 applied.** Theorem 1.2(iii) claims "<" for each body and only "B_d ≤ (d−1)/d + D_d" for the supremum. B₃ is given as
  "≤ 0.8501701…" in Theorem 1.2(iii), in the remark after it, in §6.2 and in §9 (the abstract does not mention B₃). The explicit sentence "The strict inequality
  for each body gives only '≤' for the supremum B_d in (iii)" is present.
- **F3 applied.** §8 gives 0.6666584 and 0.6666658 (W_n, n = 10⁵, 10⁶) and 0.7492384 (V_n, n = 10³), matching the code output.
- **Novelty.**
  - §1.6 says "As far as we can tell, the following results are new". §1.3 says "As far as we can tell, the sharp constants
    for pairs of centres that involve the Steiner point have not been studied".
  - Theorem 1.4 and Proposition 7.4 are "immediate consequences of known results … we have not found them stated", (7.1) is
    "classical", and Proposition 7.5 is "elementary computations".
  - This matches audit_hostile §4 for B1–B4, B6, B8 and A1–A5.
  - **One discrepancy:** audit_hostile §4 calls B5 = Lemma 4.1 "new as far as we can tell; **likely folklore**". The paper
    lists Lemma 4.1 among the new results without this caveat (R3).
  - Minor: "parts (i), (ii) and (iv) of Theorem 1.2" also counts the trivial upper bound B_d ≤ 1 in (ii) as new (O4).

## Duty 5 — numerics (done)
- `code/numerics.py` was copied to scratch and run with `OMP_NUM_THREADS=1 python3 -B numerics.py` (seed 2026). It took
  35.8 s wall time, single-threaded. The output file it writes is **byte-identical** to the committed
  `code/numerics_output.txt` (md5 03073c88e78e509e3c4739ef2806963d for both).
- Every number in §8 agrees with that output:
  - the table of D_d and D_d/γ_d (8 columns), 0.2016193, 0.2526923, 0.2516 and 0.2521;
  - the wedge values s₁ − c₁ = 0.5850020 … 0.6666658 and s₁ − b₁ = 0.6738765 … 0.7499992;
  - the closed-form check 8.88·10⁻¹⁶ (< 10⁻¹⁵);
  - polygons: 8·10⁻¹², 0.0006, 0.0251, 0.0049, 0.296, 0.217;
  - polytopes: 2·10⁻¹², 0.046, 0.098, 0.214;
  - MLB: 763, 0.329, 0.250001.

  The sample descriptions (3 to 11 points, 5 to 12 points, scales e^{±3}, 12 Nelder–Mead starts, 1500 bodies of two kinds)
  match the code.
- The exact computation of T for polytopes is sound. On each slab between vertex levels, t ↦ h_{K_t}(ω) is both convex (a
  maximum of affine functions) and concave (Lemma 2.4(iii)), hence affine. So T is the last vertex level at which some width
  increases on the slab below it, which is what `peak_times` computes.
- Cosmetic, outside the paper: the docstring of `numerics.py` says "about one minute"; `STATUS.md` says about 38 s (O8).

## Duty 6 — build, PDF, metadata, names (done)
- Three pdflatex passes in a scratch copy: exit 0 each time. The final log has no warnings, no undefined references or
  citations, and no overfull or underfull boxes. The first two passes show only the usual undefined-reference and "Rerun"
  messages.
- The fresh PDF has 18 pages and differs from the committed `main.pdf` in exactly 72 bytes: the CreationDate, ModDate and /ID
  entries. The extracted text (`pdftotext -layout`) is identical, so the committed PDF matches the source.
- Metadata (`pdfinfo`): Title as in the paper, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no affiliation, address or e-mail.
- The prescribed one-sentence acknowledgment line is present verbatim, under `\subsection*{Acknowledgments}`, directly before
  `\begin{thebibliography}`. It is not quoted here because of the writing rule.
- A case-insensitive search of `main.tex` and of the PDF text for company, laboratory, product and agent names (and for "@" and
  for names of software packages and databases) finds only that line.

## Duty 7 — writing quality

The paper is written in precise, plain mathematical English. Hypotheses and conditional status are stated where they are
used, and the open parts are marked as open. I found one overclaim, in the abstract (R1). The rest are small clarity points:
- Remark 3.5, last sentence (O1);
- t̄ for a sum (O2);
- "extremal bodies" for a supremum that is not attained (O3);
- "restatement" for what is the strict form of the NRY perimeter bound (O5).

`STATUS.md` repeats the abstract's phrasing ("the sharp constant for s − c is 1/2, in every direction"). It should follow R1.

## Required changes

**R1 (abstract, line 48).** Replace
> For bodies of revolution the sharp constant for the Steiner point and the centroid is $\frac12$ in every direction.

by
> For bodies of revolution the inequality for the Steiner point and the centroid holds with the constant $\frac12$ in every direction, and this constant cannot be decreased.

Reason: Theorem 1.3 proves the bound for all u, with sharpness only along the axis. For u orthogonal to the axis the left
side vanishes, so "the sharp constant is ½ in every direction" is false as written.

**R2 (proof of Proposition 7.3, line 706).** Replace
> The limits follow: $|c(K_\eps)-c(\partial K_\eps)|$ differs from $|\ip{c(K_\eps)-c(\partial K_\eps)}{e_1}|$ by at most $\eps^2$, and $\wb(K_\eps)\to\int|u_1|\dd\sigma=\gamma_d$.

by
> The limits follow: $|c(K_\eps)-c(\partial K_\eps)|$ differs from $|\ip{c(K_\eps)-c(\partial K_\eps)}{e_1}|$ by at most $\eps^2$, the latter tends to $|f_d(\ell)|$, and $|f_d(\ell)|=f_d(\ell)$ because $I_1^2\le I_0I_2$ by the Cauchy--Schwarz inequality; finally $\wb(K_\eps)\to\int|u_1|\dd\sigma=\gamma_d$.

**R3 (§1.6, line 216).** Replace
> Lemma~\ref{lem:minkowski} and the reduction in Proposition~\ref{prop:reduction}.

by
> Lemma~\ref{lem:minkowski} (an elementary estimate of Brunn--Minkowski type, which may well be folklore) and the reduction in Proposition~\ref{prop:reduction}.

**R4 (§1.2, line 81).** Replace
> and it is characterized by these three properties \cite{Sh66,Sch71}; see \cite[Sections~1.7 and~5.4]{Sch} for these facts and for its interpretation as a curvature centroid.

by
> and Schneider \cite{Sch71} proved that it is characterized by these three properties (see also \cite{Sh66}); see \cite[Section~1.7]{Sch} for its definition, additivity and equivariance, and \cite[Section~5.4]{Sch} for its interpretation as a curvature centroid.

Each old string occurs exactly once in `main.tex`. I applied R1–R4 to a scratch copy, and three pdflatex passes stay clean:
exit 0, no warnings, undefined references or boxes, still 18 pages, and the same metadata. After the changes, rebuild with
three passes, refresh `main.pdf` and the md5s in `STATUS.md`, and apply R1's wording to `STATUS.md`.

## Optional changes

- **O1** (Remark 3.5, last sentence). Replace "involves the largest peak time, so we do not use this refinement." by "involves
  the supremum of the peak times over all directions, not their average, so we do not use this refinement."
- **O2** (Proposition 7.5(d) proof). Replace "$\bar t=\sum_it_i$" by "$t_\Sigma=\sum_it_i$", and "$-\frac{\bar t}{12}$" in
  the display by "$-\frac{t_\Sigma}{12}$". A bar suggests a mean.
- **O3** (line 785). Replace "the extremal bodies of Theorem~\ref{thm:mw} have two scales" by "the bodies that approach the
  supremum in Theorem~\ref{thm:mw} have two scales".
- **O4** (line 216). Replace "parts (i), (ii) and (iv) of Theorem~\ref{thm:boundary}" by "parts (i) and (iv) and the lower
  bound in (ii) of Theorem~\ref{thm:boundary}".
- **O5** (line 212). Replace "is a restatement of the perimeter bound of Theorem~\ref{thm:NRY}" by "is the perimeter bound of
  Theorem~\ref{thm:NRY}, in strict form".
- **O6** ([Ra]). JFM 46.0412.01 and Funk's 1958 list of Radon's papers spell the title "Über eine Erweiterung des Begriffes der
  konvexen Funktionen mit einer Anwendung auf die Theorie der konvexen Körper". Later citations also use "Begriffs …,
  mit". Either form is acceptable; "Begriffes" follows the contemporary record.
- **O7** ([Ro]). Add "Princeton Mathematical Series 28" before the publisher.
- **O8** (code, outside the paper). Change "about one minute" in the docstring of `numerics.py` to "under a minute", or to
  about 40 s.
- **O9** ([Sch, Section 4.2], twice). If the authors cannot confirm in the book that §4.2 contains the continuity of the
  intrinsic volumes, cite "\cite[Chapter~4]{Sch}" ("Support measures and intrinsic volumes") instead. I checked only the
  section title, which supports §4.2.

## Verdict

**PASS WITH MINOR REVISIONS** — required: R1 (abstract, bodies of revolution), R2 (f_d(ℓ) ≥ 0 in Proposition 7.3), R3
(folklore caveat for Lemma 4.1), R4 (citation sentence for the characterization of the Steiner point). Optional: O1–O9. No
mathematical error found. All 11 "beyond" items are valid. Conditional labels, F1–F3, numerics and the build all pass.

## Re-review (round 1)

Checked 2026-12-07 19:15 UTC against `REVISIONS.md`, Round 1.
- Pre-round source: /tmp/cmw_before_rev.tex, md5 303a5e5b47353d2ece54295897500d4a.
- New files (md5s confirmed): `main.tex` 9533aa7797033bf5b4ed049f94cb81bc and `main.pdf` d36da2c1c73c5c8b0f3c8ac5d0af05c8.
- `AUDIT_paper_1.md` was not read.

**Diff against the pre-round source.** Only lines 48, 81, 157, 213, 216, 356, 377, 706, 772, 774 and 785 change, plus the new
entry `\bibitem{Sh68}`. Nothing else changes.

**Merges.**
1. Abstract, line 48 (auditor 1's R1). Correct: Theorem 1.3 gives the inequality for every u and sharpness along the axis
   (frusta F_n). This resolves my R1. "We reduce the question whether …" is also fine.
2. §1.6, line 216 (auditor 1's R2 with my O4). Lemma 4.1 is moved out of the list of new results with "we have not found it in
   the literature, but it may well be known". This is consistent with audit_hostile §4 ("likely folklore") and resolves my R3.
   O4 is applied verbatim.
3. §1.2, line 81 (auditor 1's R3 instead of my R4). **Confirmed, no objection.** It is more accurate than my R4, which it
   supersedes.
   - [Sh66, formula (5)]: checked in the text of Shephard's paper. Lemma (4), formula (5), is s(P) = Σ_j v_j ψ(F_j°, P),
     where ψ is the external angle at the vertex (the normalized measure of the unit normals of the supporting hyperplanes
     that meet P exactly at that vertex). This is the paper's s(P) = Σ_v σ(N(P,v)) v.
   - [Sh68]: J. London Math. Soc. 43 (1968), no. 1, 439–444 (Crossref, DOI 10.1112/jlms/s1-43.1.439; zbMATH 0162.25801);
     the entry matches. On content, Schneider's introduction to *Equivariant endomorphisms of the space of convex bodies*
     (Trans. Amer. Math. Soc. 194 (1974)) says: "If f … is an additive, continuous, and motion-equivariant map, then f = s.
     This has been proved, for d = 2, by Shephard [this paper], and for general d by Schneider [Sch71]." So [Sh68, Sch71] is
     the right attribution.
   - [Sch, Section 1.7] and [Sch, Section 5.4] cite only what those sections contain (checked in round 0).
4. Proof of Proposition 7.3, line 706: my R2 verbatim.

**Optional changes.** All are accurate, and no "largest peak time" or "\bar t" is left:
- my O1 (line 377), O2 (lines 772 and 774) and O3 (line 785) verbatim;
- my O5 merged with auditor 1's O3 (line 213, "in strict form");
- auditor 1's O1 (abstract);
- auditor 1's O2 (line 157 and the title of Proposition 3.4), consistent with T = sup τ(ω).

**Build.**
- Three pdflatex passes in a fresh scratch copy: exit 0. The final log has no warnings, no undefined references or citations
  and no overfull or underfull boxes. 18 pages.
- The fresh PDF has the same size as the committed one (477367 bytes). After the CreationDate, ModDate and /ID entries are
  removed, the two files are byte-identical. The extracted text is identical, so the committed `main.pdf` matches the source.

**Metadata, author line, acknowledgment.**
- Unchanged: Title, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are unchanged.
- The prescribed acknowledgment line is unchanged and still directly before the bibliography. The PDF text names no other
  company, product or agent.

**Verdict (round 1): PASS.**
