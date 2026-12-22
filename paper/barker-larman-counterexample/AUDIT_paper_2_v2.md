Curated by Paata Ivanisvili

# Paper audit 2 of version 2 — `paper/barker-larman-counterexample`

22 December 2026, 03:32 – 04:15 PT. Audited: `main.tex` md5 f2a4716ca0840132d61f1596fdb6ad52 (1289 lines, 28 pages), the same at the start and at the end. I did not open `AUDIT_paper_1_v2.md`. My verdict on Section 11 and Remark 12.4 was fixed before I opened the two proofs in `targets/barker-larman-analytic`.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 8.** All fixes concern wording, notation and one credit; no step of a proof changes. `code_audit2_v2/fixes.diff` (md5 362c355b584118a11924e767cf0ec3fb) applies with `patch -p1` and compiles without warnings or bad boxes (28 pages).

| Part | Verdict |
|---|---|
| Theorem 3, formula (1.4) | correct as printed; proof complete |
| Section 11 (Prop. 11.1, Lemmas 11.2–11.5, Prop. 11.6, Lemma 11.7) | **complete and correct**, read line by line, every estimate derived again |
| Remark 12.4 | **proof complete and correct**; the attribution to Ushiki is right |
| Sentence after Theorem 3 (Theorem 1 and Corollary 1 with "real-analytic") | correct |
| Abstract, Sections 1.2–1.5, new references | correct; see M4–M6 |
| Sections 2–10 | byte for byte the text of version 1 (compared) |

## 2. Section 11, step by step

- **11.1.** s = u+g(R(u)), θ = s⁻¹(u), (11.1); e'(0) = 1 and ϰ = tan β/N; −D[R](u) = 𝓔[T](Nu/2)/(N cos²β), so period π in ϑ is period ϖ in u. The point of ∂K on each half-line is unique by the proof of Lemma 2.1, so R(ϖ/2) ≠ R(3ϖ/2) gives Rot K ≠ K. The equation φ = u+β+q/N is solved by contraction in |Im u| ≤ (3/2)ρ₀/N; the expansion gives (1.4) with the constant sec β tan β/N.
- **11.2.** (11.4), (11.5), double zeros of Ψ, X₂. The term X₁X_{M+1} is the only one of order M+2. In (11.6) the part ½ε² sin 2ϑ cancels in w̄, so w̄ = O(ε²²), and the double zeros give (11.7).
- **11.3.** (11.10) and 𝓛₁[−S] = −𝓛₂[S] give 𝓔[T] = w on all of ℝ. Lemma 11.3: (a) by the contraction ζ = εG(νx+ζ); (b) from (11.12), where the exponent is −min{|Re ξ|, |Re ξ'|}; (c) V₂−V₁ = ϰ₁ε² sin²ϑ(1+O(ε)), because the odd part of V drops out. (11.16): 5−2−O(ε) ≥ 2 in both cases, for all heights that occur later (|h−H_i*| ≤ 5/4).
- **11.4.** Step 1: orientation and sign of the residue term; for the own arc the term is exactly a_{lk}, for the other arc at most ‖a‖e^{−2πk(H_l+2)}. The pole x_* lies in 𝒟₁ also for i ≠ l, since −Im x_* ≤ H_l+C. Step 2: both functions have the same poles and residues, so D is holomorphic; the logarithmic derivative needs υ_l up to order 4, which is what (11.17) gives; ν²·C/ν = Cν. The bounds do not depend on ϱ. The real-linear map differs from the identity by at most 1/5; the odd part removes the constants c_l and keeps α_l. Bounds: distance (7/8−1/2)ϱ, and ω(x') ≥ c.
- **11.5.** Two formulas for 𝗉 by (11.18); τ(x+1)−τ(x) = 𝗁; oddness of τ; the identity before (11.24). R ≥ 2 follows from 𝗆 ≤ ν⁶ϱ³. The disc |μ| ≤ R is exactly the range in which |μτ| ≤ ϱ/8, and |G_μ| ≤ Cϱν²ω² there; so the quadratic remainder is CZ²ϱ⁻¹ν⁻⁴ω² = C𝗆²ν⁻⁶ϱ⁻⁵ω². No bound for derivatives of w is used.
- **Prop. 11.6.** Exponents: ν³³2^{5−15n} ≤ ν²⁰2^{−10n−10}; |τ⁽ⁿ⁾| ≤ 4ν¹⁵2^{−8n}; four derivatives cost 2^{4n}; (9/16)2^{−n} > (1/16)2^{−n} for the inclusion of the strips; |z⁽ⁿ⁾| ≤ ν¹⁸2^{−8n}. Every z⁽ⁿ⁾ is one function off finitely many arcs, so w is single valued on the union of the domains.
- **11.6.** (11.26) on both intervals; inverse on 𝔻 because (1+0.8ν)e^{−ν/2} > 1; factor (1+Cν²)(1+0.7ν)⁻¹(1+0.8ν)⁻² ≤ 1−ν, and with one power of (1+0.8ν) for q₁−q⁰, which is also ≤ 1−ν. The argument for q₁ uses only the derivative of q⁰. The union of the discs and lenses contains a strip independent of ε.

**Uniformity.** All constants depend on e only (η₀, ξ₁, c₀, r₁ are fixed before ε); none depends on ϱ, 𝗆, n or on the position of the arcs.

## 3. Remark 12.4

A(Z_{n−1},Z_n) = iS_n; the map is birational; trace > 2 at both points because f'(0) = f'(ϖ) < 0. A composition of the rational map with a nonconstant germ extends over points of indeterminacy, and it stays nonconstant because it is so near the fixed point. The arc lies in both invariant manifolds, so both maps ℂ → ℙ¹×ℙ¹ lift to the same component 𝒮. Automorphisms of ℂ, ℂ∖{0} and tori have no two fixed points with multipliers λ^{±1}, 0 < λ < 1. A depends only on Z'/Z, so each term has degree ≤ 2m, and N deg G ≤ 4. A Möbius map that is real on the unit circle has a pole there. Correct for all N ≥ 4. *Source:* the statement and the definition of a connection in Ushiki's paper were compared with his English text (RIMS Kôkyûroku 439 (1981), 47–53, Theorem 1).

## 4. Comparison with the two proofs in the target

The printed proof is the blind reconstruction with two changes: S_i = S_i⁰∘(id+υ_i) (four derivatives instead of six and an extra condition on differences), and a change of time τ_i instead of a change of ζ_i, which removes an implicit equation. Both changes are correct (Section 2 above, 11.4 and 11.5). The time shift ϰ₁(ϑ−π/2) is the constant (2/3)tan β(u−ϖ/2) of the constructor. The two corrections in the errata of `constructor_A.md` do not concern this text.

## 5. Tests (`code_audit2_v2/`, own code, no proof uses them)

| Test | Result |
|---|---|
| Lemma 11.2, exact rational arithmetic, three functions e | all properties for X₁,…,X₆ |
| (11.15), (11.16) | shift with error ≤ 0.8ε; distances 1.24–1.25, predicted 1.2546 (ϰ = 3/2) |
| Lemma 11.4 with poles 1/4 below the strips | operator r: norm 4·10⁻⁴; defect of (11.18) 4·10⁻¹³, without z 10⁻⁴ |
| Lemma 11.5 | new error = 1.4·10² (1.6·10²) × (old error)², constant over three decades |
| Bodies, N = 4, ε = 0.6, chords measured on the curve | ℓ(v+π/2) = ℓ(v) up to 2·10⁻¹¹, ℓ varies by 3·10⁻²; the splitting of the formal solution is about 7·10⁻⁸ |
| (1.4) | remainder/ε² = 0.084–0.093 for ε = 0.15, 0.3, 0.6 |

For ε = 0.9 my iteration did not converge from the formal solution; this says nothing about the theorem.

## 6. Novelty and references

Searched on 22 December 2026: arXiv, Crossref, zbMATH, HAL, DataCite (with Zenodo), the index of World Research State (12195 works), Hexagon. No planar pair with equal tangent chords was found, smooth or analytic. "As far as we know … new" is justified. [Ber23]: data correct (DOI 10.5802/jep.224); Corollary B: an analytic symplectic map of the disc with four "heteroclinic bi-links". [Ush80]: data correct. arXiv:2610.10229 is still version 1.

The abstract and the introduction claim what is proved: real-analytic boundary, positive curvature, central symmetry for 4 | N, the two bodies differ by a rotation and are not equal. They are congruent, and the paper says so ("a rotation of K").

House style: author line, pdfauthor, first lines of `STATUS.md` and `REVISIONS.md` correct; the disclosure sentence occurs once; no other product, company or assistant names, no e-mail addresses.

## 7. Minor issues (exact texts in `fixes.diff`)

- **M1**, proof of Lemma 11.2. The coefficient of ε⁰ in T_V^{±1}(ϑ) is ϑ, not a trigonometric polynomial. → T_V^{±1}(ϑ)−ϑ, and the domain |Im ϑ| ≤ h.
- **M2**, (11.16). The point x is meant in 𝒟₂. → "For small ε, 0 ≤ t ≤ 1 and x ∈ 𝒟₂".
- **M3**, proof of Lemma 11.7. e⁻¹ (inverse function) next to e^{−ν/2} (exponential). → "where e⁻¹ is the inverse function of e near 0".
- **M4**, Section 1.4, "The pendulum". "one cannot expect that … coincide", "It is not zero": the gap vanishes at homoclinic points, and Remark 12.4 proves that the curves do not coincide. → one sentence.
- **M5**, Section 1.4, credit. For the constant twist g(S) = S one explicit real-analytic function closes both separatrices: the integrable standard maps of Suris (1989); Lomelí and Meiss (Phys. Lett. A 269 (2000), 309–318) state the two connections explicitly. The sentence on Berger should say that his curves bound a region of positive entropy; without this, integrable maps are trivial examples. → two sentences, two references.
- **M6**, Section 1.3 and Remark 12.2. The statements hold for the bodies of Theorem 3 too: q > 0 on (0,π) and q < 0 on (−π,0), and the rotation number of the chord map is p/N. → "Theorems 1 and 3".
- **M7**, Remark 12.4, first sentence. It does not say which f. → "The functions f = D[R] that belong to the bodies of Theorems 1 and 3 are not trigonometric polynomials." (For Theorem 3: f'(0) = −(λ+λ⁻¹−2)/(2cos²β) < 0, λ = T'(0) > 1.)
- **M8**, after (11.16), optional. For odd e (so ϰ = 0) the time-one map of ε sin ϑ d/dϑ is already a solution. → one sentence in brackets, with the reason.

Optional, not in the diff: Gorkavyy and Kalinin, Results Math. 68 (2015), 519–525, prove uniqueness for convex polygons in the hyperbolic plane; this could be added after [XMC08], [Yas11].
