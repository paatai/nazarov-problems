# Paper audit 1 — paper/flotation-homothety

Auditor: paper auditor 1. Started 2026-12-08 17:06 UTC, finished 17:39 UTC (system clock).

Audited version: `main.tex` md5 4e5ed65a249a6401f3552b3717a6ce6a (607 lines), `main.pdf` md5
487fa72627ae46d7a65dc917c5d7dd69 (checked at the start and again at the end; unchanged). Line numbers below refer to this
`main.tex`. Scratch: `code_audit1/check_remark61_and_c3.py` with output `code_audit1/check_remark61_and_c3_output.txt`.
Third-party texts were read in /tmp only. `AUDIT_paper_2.md` was not read.

## Verdict: PASS WITH FIXES

The mathematics is correct and complete. Theorem 1.1, Corollaries 1.2–1.4 and every supporting statement were checked
line by line, and so were all flagged items (R2 proof, explicit constants, general Corollary 1.4, Example 4.5, Remark 6.1).
Fixes F1–F3 and simplifications R1, R2 are applied. The question is quoted verbatim with its location and the scope is
stated correctly. Credits and bibliography are accurate; the Radon 1916 conflict is resolved in favour of the paper's
entry. The author line, metadata and acknowledgment are as required. The PDF rebuilds byte-identically without warnings.

The five required fixes are text-level. One is a wrong file name. One labels the regularity of the numerical body (a
flagged item that is currently unlabelled). Two remove overstatements in the open-problems paragraph. One supplies the
missing one-paragraph proof of a conditional claim there. No proof in the paper is affected.

## Required fixes (exact text)

After applying them, rebuild with the STATUS.md recipe (four passes, same `SOURCE_DATE_EPOCH`) and update the md5 values in
STATUS.md.

**Fix A — §6.4, line 536 (file name).** The folder `code/` contains `test_radon_output.txt`, not `test_radon.out`
(renamed by the coordinator; see the last line of STATUS.md).
- Replace `output in \texttt{code/test\_radon.out}`
- by `output in \texttt{code/test\_radon\_output.txt}`.

**Fix B — §6.4, line 536 (regularity of the numerical body; flagged item 9).** The body is not covered by Example 4.5,
whose hypothesis is that h_1 ≡ 1 near 0 and π/2. The paper does not say what regularity the body has. I checked
symbolically and with 40-digit one-sided derivatives (scratch output, part (b)) that the support function is C³ and not
C⁴: derivatives 0–3 agree at both junctions, and the fourth derivatives are 5.76 vs −32.64 at π/2 and −5.76 vs 32.64 at
0 ≡ π. Lemmas 3.3 and 4.2 need only C².
- Replace
  `builds the Radon body of Example~\ref{ex:radon} from the quarter arc with support function $h_1(s)=1+0.05\sin^4(2s)(1+0.7\cos2s)$, $s\in[0,\frac\pi2]$. Here $h_1-1$ vanishes to fourth order at $0$ and $\frac\pi2$ instead of near them, and $\min\rc_1\approx0.0817$.`
- by
  `builds, by the construction of Example~\ref{ex:radon}, a Radon body $K$ with constant $1$ from the quarter arc with support function $h_1(s)=1+0.05\sin^4(2s)(1+0.7\cos2s)$, $s\in[0,\frac\pi2]$. Here $h_1-1$ vanishes to fourth order at $0$ and $\frac\pi2$ instead of near them, and $\min\rc_1\approx0.0817$. The proof in Example~\ref{ex:radon} applies except at the junctions $0$ and $\frac\pi2$ (mod~$\pi$). There the two expressions for $h_K$ are $1+1.36t^4+O(t^6)$ and $1-0.24t^4+O(t^6)$ near $0$, and $1+0.24t^4+O(t^6)$ and $1-1.36t^4+O(t^6)$ near $\frac\pi2$, with $t$ the distance to the junction; the two expressions for $1/\rho$ are the same functions shifted by $\frac\pi2$. So $h_K$ is of class $C^3$ but not $C^4$, which suffices for Lemmas~\ref{lem:expansion} and~\ref{lem:radon}. That $K$ is not an ellipse is seen from the values of $k$ below.`

**Fix C — §6.5, line 547 (overstatement).** In mathematical usage, "these [Hausdorff limit points of solutions] need not
have C² support functions. Examples are the affine images of the regular (4n+2)-gons, …" asserts that some limit of
solutions is not C², and offers the hexagon as such a limit. This is not known; the paper itself lists it as open in the
same paragraph and in §1.6. What is known is that many Radon bodies are not C².
- Replace `but these need not have $C^2$ support functions. Examples are the affine images of the regular $(4n+2)$-gons,`
- by `but our arguments do not show that these limits have $C^2$ support functions, and many Radon bodies do not have them. Examples of the latter are the affine images of the regular $(4n+2)$-gons,`

**Fix D — §6.5, line 547 (logic).** A positive answer to Problem 6.3 with some m > 2 excludes only non-elliptic solutions
that converge to an ellipse in C^m (modulo GL(2)), not those that converge only in C².
- Replace `the last possibility would be excluded by a positive answer to Problem~\ref{prob:local}.`
- by `the last possibility would be excluded by a positive answer to Problem~\ref{prob:local} with $m=2$.`

**Fix E — §6.5, line 545 (unproved implication; flagged item 5).** The claim that a positive answer to Problem 6.3 plus
Corollary 1.4 gives rigidity in every class 𝒞 is correct. Its proof, however, needs a C^m bound for the change of
variables that is uniform over 𝒞, and the paper does not give one. I checked the argument below: h_{AL}(u) = h_L(Aᵀu);
for symmetric T one has (T⁻¹)ᵀ = T⁻¹; and h_{T⁻¹E} = h_B = 1.
- After `every $K\in\mathcal C$ with $K^D=\lambda K$ and $D\in(\frac12-\varepsilon,\frac12)$ is an ellipse.` insert:
  `Indeed, let $m$, $\gamma$ and $\varepsilon_0$ be as in a positive answer. Apply Corollary~\ref{cor:compact} with $\eta<\min\{\frac r2,\gamma/C\}$, where $C=C(m,r,R)$ is the constant below, and let $\varepsilon$ be the smaller of $\varepsilon_0$ and the value given by the corollary. Write the ellipse given by the corollary as $E=TB$ with $T$ symmetric positive definite. Since $h_E(\theta)=|Te(\theta)|$ and $r\le h_K\le R$, the eigenvalues of $T$ lie in $[\frac r2,2R]$. Moreover, $h_{T^{-1}K}(\theta)-1=|T^{-1}e(\theta)|\,(h_K-h_E)(\theta_T)$, where $\theta_T$ is the polar angle of $T^{-1}e(\theta)$. Hence $\nrm{h_{T^{-1}K}-1}_{C^m}\le C\nrm{h_K-h_E}_{C^m}<\gamma$, with $C$ depending only on $m$, $r$ and $R$, and $K$ is an ellipse.`

## Optional fixes

- **O1 — §1.2, line 90.** [ANRSY, Theorem 1.1] is stated for D in a compact subinterval I ⊂ (0, ½) (p. 94). Remark
  6.1 shows that the constant c(α) of its proof degenerates. It does not show that no uniform neighbourhood exists.
  Suggested: replace `because its neighbourhood of the disc is not uniform as $D\to\frac12$ (Remark~\ref{rem:multipliers})`
  by `because it is stated for $D$ in compact subintervals of $(0,\frac12)$ and its proof does not give a neighbourhood of the disc that is uniform as $D\to\frac12$ (Remark~\ref{rem:multipliers})`.
- **O2 — standard results without citation.** John's theorem (lines 103, 119), Blaschke's selection theorem (line 547),
  the Arzelà–Ascoli theorem (proof of Corollary 1.4) and Danskin's theorem (§6.1, heuristic only). A citation such as
  R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed. (2014), would do for the first two. Theorem numbers
  should be given only after checking them. The classical curvature and tangent-distance formulas in Example 4.5 are
  fine without a citation.

## (1) Statements and proofs, line by line

All statements below were checked line by line and are correct as printed.
- §2:
  - Lemma 2.1 (reflected cap), Lemma 2.2 and Proposition 2.3 (planar Meyer–Reisner), proved for all origin-symmetric
    bodies.
  - The fact "ℓ even and concave ⟹ non-increasing on [0, h]" is stated and used in Proposition 2.6(a).
  - Proposition 2.4 (includes "λ < 1"; blind note G1) and Remark 2.5.
  - Proposition 2.6:
    - (a): ℓ(λv) ≥ (1 − λv/h)ℓ(0) gives λhℓ(0)/4 = (λ/2)Φ_0 ≤ λR²/2.
    - (b): c ≥ (1 − λ/2)Φ_0 ≥ r²/2 and c ≤ R²; ½ − D = 2λc/|K| ∈ [λr²/(πR²), 2λR²/(πr²)].
    - (c), including (2.3) from L' ⊂ L + εB ⊂ (1 + ε/r)L.
  - Definition 2.7.
  - Remark 2.8: the A^{−T} identity, JB = B = B°, and JH = (√3/2)H° for the regular hexagon (checked by hand); IK = 2JK in
    the plane.
- §3:
  - Facts (S1)–(S3) and (K1)–(K3), with φ' = hϱ/|x|² ∈ [ϱ_−r/R², ϱ_+R/r²] and sin(ψ − θ) ≥ r/R.
  - Lemma 3.1: G' = −ϱ(β)sin(β − θ); ∂_uβ_+, ∂_ub = −cot, ∂²_ub = −1/(ϱ sin³). The bound sin(β_+ − θ) ≥ r/(2R) for
    |u| ≤ r/2 follows from r ≤ h(β_+) ≤ |u| + R sin(β_+ − θ).
  - Lemma 3.2: Ψ_2 = h³∂²_uℓ(θ,0)/12 = −F³/(6(ϱh³)∘ψ), π-periodic.
  - Lemma 3.3: the Taylor remainder is ≤ u²ω(|u|), so the error is ≤ ½∫_0^h λ²v²ω(λv)dv ≤ (R³/6)λ²ω(Rλ), with
    λv ≤ λR ≤ r/2.
  - Lemma 3.4:
    - (a), (b) by uniform convergence and φ_0' ≥ ϱ_−r/R².
    - (c): |∂_ϱΞ| = 1/(ϱ²σ³) ≤ (2R/r)³ϱ_−⁻² = L_1, |∂_σΞ| = 3/(ϱσ⁴) ≤ 3(2R/r)⁴ϱ_−⁻¹ = L_2 and
      |∂_uβ_+| ≤ 2R/(ϱ_−r) = L_β, on the convex rectangle [ϱ_−, ϱ_+] × [r/(2R), 1]. Hence
      ω(s) = L_1ω_ϱ(L_βs) + L_2L_βs is non-decreasing and tends to 0.
- §4:
  - Lemma 4.1: det(y, p) ≤ ρ(θ + π/2)h(θ + π) = F, with equality at −x(θ).
  - Lemma 4.2:
    - (i): y' = −(c/h²)x; the normal is unique, Jx/|x| = e(ψ); h(ψ) = c/|x|.
    - (ii): ψ∘ψ = id + π, using ψ(α) ∈ (α, α + π).
    - (iii), the flagged proof of R2: |y'| = (c/h²)|x| = ϱ(ψ)·hϱ/|x|² gives ϱ·ϱ∘ψ = c|x|³/h³ > 0. Hence ϱ > 0,
      K ∈ 𝒦(min h, max h, min ϱ, max ϱ), and ψ = ψ_K by uniqueness of the normal in (θ, θ + π). The proof is complete for
      h ∈ C².
    - (iv), (v).
  - Remark 4.3: dt/dθ = ϱh, X' = e'/h, X'' = −x/(ϱh³), X∘σ = cX', σ∘σ = id + |K|, σ' = c²k(X).
  - Lemma 4.4: d/dθ(h'² + h² + c²h⁻²) = 0, u'' = 2E − 4u, u = ⟨Me, e⟩, h = |M^{1/2}e|.
  - Example 4.5:
    - ε‖g‖, ε‖g + g''‖ < ½ give h_1 ≥ ½ and ϱ_1 > ½; φ_1' > 0.
    - Curvature formula: (u + u'')(φ_1) = ρ_1³/(ϱ_1h_1³).
    - (S3) gives convexity; z' = −x_1/h_1², det(x_1, z) = 1, h_K(φ_1 + π/2) = 1/|x_1|, Φ_0 ≡ 1.
    - Non-ellipse: two distinct conics meet in at most four points.
- §5:
  - Theorem 1.1, Steps 1–6. Step 4's bound −(R³/3)ω(Rλ_n) is twice Lemma 3.3's bound. Step 5 uses π-periodicity of
    Ψ_2 and ψ∘ψ = id + π.
  - Corollary 1.2 (constant sequence).
  - Corollary 1.3 (negation with η = ε = 1/j; F2 wording).
  - Corollary 1.4, general m ≥ 2 and C^{m,α}: a C^{m,α}-bounded family is precompact in C^m (Arzelà–Ascoli). The limit
    is a support function with rB ⊂ K_0 ⊂ RB. Convergence in C^m with m ≥ 2 gives the hypothesis of Theorem 1.1 with
    A_j = id, hence the contradiction. The proof is complete. The John-position remark after it is correct (B ⊂ AK ⊂ √2B
    in the plane, unique up to O(2), and the norm is O(2)-invariant).
- §6:
  - §6.1 heuristic (evidence only).
  - Remark 6.1:
    - Hand Taylor expansion: k ≡ 2 (mod 4) gives (k² − 4)β³/6, since −1/6 − 1/2 = −4/6; k ≡ 0 (mod 4) gives 2β.
      μ_6² = (256/9)β⁶(1 + O(β²)), μ_2 ≡ 0, ½ − D = (β + sin β cos β)/π.
    - Numerically, for 2 ≤ k ≤ 200 and kβ ≤ 1, the remainders are ≤ 0.0084·k⁴β⁵ and ≤ 0.167·k²β³, so the constants are
      absolute.
    - μ_6²/((256/9)β⁶) = 0.970, 0.9997, 0.999997 at β = 10⁻¹, 10⁻², 10⁻³, consistent with 1 − 3β².
  - Remark 6.2: marked "not used"; its estimate |y'| = |y|²/h(ψ) ≥ |y| ≥ r is correct.
  - §6.4 and §6.5: see Fixes A–E.

## Flagged items (STATUS.md, "Items beyond the verified list")

| # | Item | Result |
|---|------|--------|
| 1 | Lemma 4.2(iii), proof of R2 | Complete and correct (see (1)). |
| 2 | Lemmas 3.1, 3.4: explicit modulus and L_1, L_2, L_β | Correct. |
| 3 | R³/6 in Lemma 3.3; −(R³/3)ω(Rλ_n) in Step 4 | Correct. |
| 4 | Proposition 2.6 and (2.3) | Correct. |
| 5 | Corollary 1.4 (m ≥ 2, C^{m,α}); John remark; paragraph after Problem 6.3 | Proof complete. John: citation optional (O2). Paragraph: Fix E. |
| 6 | Example 4.5 | Correct; the classical formulas need no citation. |
| 7 | Lemma 4.4 | Correct. |
| 8 | Remark 6.1 | Correct (by hand and numerically). |
| 9 | §6.4: body only C³; numbers; methods | Rerun in /tmp is byte-identical to `code/test_radon_output.txt`. Every quoted number matches. Methods (Brent, 48-point Gauss–Legendre, central differences with step 10⁻⁵) match `geom.py`. Code md5s match STATUS. C³ but not C⁴ confirmed. Fixes A, B. |
| 10 | [BMT] Theorems 5.4, 5.5 (arXiv numbering) and the c = 1 reading | Correct (see (4)). |
| 11 | Remark 2.8(ii) | Correct. |
| 12 | ℓ_p/ℓ_q curves (§6.5) | Radon by [MS] (quadrant convention as in [MS]). Curvature (p − 1)\|ξ₂\|^{p−2} on one side and (q − 1)\|ξ₂\|^{q−2} on the other side of (1, 0), so 0 and ∞ (p ≠ 2); C¹ and strictly convex; not C². The introducing sentence needs Fix C. |
| 13 | Zawalski numbering | Correct (printed numbers; see (4)). |
| 14 | Radon 1916 | Conflict resolved; the paper's entry is correct (see (5)). |
| 15 | Rodriguez Marcondes–Stancu, abstract only | Record and quote verified; draft read, no overlap (see (4)). |
| 16 | Results without citation | Optional (O2). |
| 17 | Writer's text (abstract, title, §1.2–§1.6, paragraph after Thm 1.1, §6.5) | Read in full. Fixes C, D, E; O1. The rest is accurate. In §1.6, "limits … that may be non-smooth" is epistemic and fine. |

## (2) Fixes F1–F3 and simplifications R1, R2

- **F1** (uniform slope bound) is moot. Proposition 2.3 is proved for every origin-symmetric body, and the monotonicity of
  ℓ is stated and used in Proposition 2.6(a).
- **F2** is applied. Corollary 1.3 reads "There exist η > 0 and ε > 0 such that no origin-symmetric convex body K …".
- **F3** ("fails in the C² topology") is applied in three places: the abstract, the end of §1.2, and the paragraph after
  Corollary 1.3 ("(modulo GL(2))").
- **R1** is applied. Only F ≥ F∘ψ and ψ∘ψ = id + π are used; the quadratic defect estimate is Remark 6.2, marked as not
  used, with a sentence after the proof of Theorem 1.1.
- **R2** is applied. Theorem 1.1 assumes only h ∈ C², and positivity of ϱ_0 comes from Lemma 4.2(iii).
- The hostile note on the ℓ_p/ℓ_q curves (no corners, no segments) is respected: §6.5 says "C¹ and strictly convex".

## (3) Question, location, scope

- The §1.1 quote is verbatim from [ANRSY, p. 94] (journal version, `data/pdf/P144.txt`), from "The homothety conjecture
  in R² says" to "and/or λ.". There "[5]" is Schütt–Werner 1994 (= [SW2]).
- Definitions (p. 93), Theorems 1.1 and 1.2 (p. 94), c(α) (p. 101) and μ_k(α) (p. 103) are cited correctly and match the
  printed text.
- Scope is stated in the last sentence of the abstract, in §1.6 (line 133) and in §6.5 (lines 539, 547). These are the
  symmetric case for a single D (open), local rigidity uniform as D → ½ (open, Problem 6.3), and non-smooth Radon limits
  such as the affine-regular hexagon (open). Numerics are marked as evidence only.

## (4) Credits

Third-party texts were read in /tmp only.
- **[Za]**, arXiv:2507.11850v1. I compiled the source in /tmp to read the printed numbers, because equations, figures
  and tables share the theorem counter.
  - The title matches.
  - §3.3, "Limiting cases for centrally symmetric body": "It is not difficult to see that lim d_H(ε⁻¹F_δ(K), I*K) = 0",
    where δ = ½vol_n(K) − ε, followed by a short argument. So "showed" (§1.5) is fair.
  - Theorem 4.17 (buoyancy; symmetric, C² boundary, δ = ½vol₂) is described correctly in §1.5.
  - The Remark after Theorem 4.19 (BP Problem 5; Radon curves; "the answer to the limiting case … is negative") is
    cited correctly in §1.2, §1.5 and Remark 2.8(i).
- **[MR]** is credited for Proposition 2.3 (in its title, after its proof, and in §1.5).
- **[BMT]**:
  - In the arXiv v1 source, the theorem counter is numbered within sections, and §5 ("An approach to Hill's
    equation") has Theorems 5.1–5.5.
  - Theorem 5.4: Radon ⟺ there is g with u'(t) = u(t + g(t)) for all solutions; its proof gives g = m.
  - Theorem 5.5: Radon ⟺ m(t) + m(t + m(t)) is constant, and then it equals l(∂B_a)/2, half the period.
  - BMT's Hill coefficient ω(φ, φ') with φ = ψ' and ω(ψ, ψ') = 1 is det(X', X'') = k. The c = 1 reading in Remark 4.3 is
    correct.
  - The paper proves the identity itself and words the credit as "follows in one line …; we did not find it stated
    explicitly". This is appropriate.
- **[MS]** (arXiv source), §"Radon curves", supports Remark 2.8(iii) and the §6.5 examples. It says that Radon
  constructed the norms with symmetric normality and that his construction gives all of them, and that Birkhoff and Day
  gave later constructions via polarity and a 90° rotation. Its examples are ellipses, regular (4n+2)-gons and
  ‖·‖_{p,q} with ℓ_p where αβ ≥ 0.
- **[FRSY]** (arXiv:2610.10229v1, compiled in /tmp):
  - The authors (Fish, Ryabogin, Sun, Yaskin) and the title match.
  - Theorem 5.1 (n ≥ 3; origin-symmetric, infinitely smooth; every δ ∈ (δ_0, vol_n/2)) and Theorem 5.2 (planar,
    0 ∈ int K, an open interval of δ) are as stated. The proof of 5.2 uses the Dupin property (Remark 2.5).
  - "Not comparable" (§1.5) is correct.
- **[RMS]** (repository record, eprint 997132):
  - Authors Joao Rodriguez Marcondes and Alina Stancu; the title matches; dated 11 February 2026; "Unpublished";
    "Refereed: No".
  - The §1.5 quote is verbatim from the abstract.
  - The public draft concerns the small-δ regime and says the conjecture remains open for centrally symmetric bodies. It
    does not overlap with this paper.
- **Radon 1916** is credited for the construction (Remark 2.8(iii), Example 4.5) and for symmetric orthogonality.
- **[Iv]**:
  - The title is identical to that of `paper/flotation-continuum/main.tex` (status FINAL), and the author line is
    "Curated by Paata Ivanisvili".
  - The §1.1 description (for each l = 4k + 1 ≥ 5 a continuous curve of pairwise affinely non-equivalent bodies, not
    origin-symmetric) matches the companion's Theorem 1.1(ii)–(iv).

## (5) Bibliography

- **Radon 1916 (conflict resolved).**
  - zbMATH/JFM 46.1114.08: "Über eine besondere Art ebener konvexer Kurven", Leipz. Ber. 68, 123–128 (1916), reviewed by
    Blaschke.
  - JFM 46.1111.01 places Blaschke's paper in the same volume at 129–136. So Zawalski's 131–134 is impossible, and [MS]'s
    23–28 drops a leading 1.
  - The record of the Saxon Academy archive reads S. 123–128 (session of 19 June 1916). The page itself returned 503;
    its text was read in a search extract.
  - The paper's entry is correct.
- **DOI metadata**, checked on 2026-12-08, agrees with the entries:
  - [ANRSY]: Vol. 69, No. 1, 2026, 93–108 (journal header), DOI matches.
  - [BP]: Math. Scand. 4 (1956), from p. 88, DOI matches.
  - [Day]: Trans. AMS 62 (1947), 320–337, DOI matches.
  - [MR]: Geom. Dedicata 37 (1991) no. 3, DOI matches.
  - [MS]: Aequationes Math. 72 (2006) no. 1–2, 110–138, DOI matches.
  - [BMT]: Monatsh. Math. 190 (2019) no. 2, 213–236, journal title "…view…"; arXiv title "…viewpoint…".
  - [BL]: Mathematika 35 (1988) no. 2, 274–291.
  - [St]: Bull. LMS 38 (2006) no. 5, 839–846.
  - [SW1]: Math. Scand. 66 (1990), from p. 275 (June issue).
  - [SW2]: Geom. Dedicata 49 (1994) no. 3, 335–348.
  - [WY]: Indiana Univ. Math. J. 60 (2011) no. 1, 1–20.
- **Preprints and the manuscript:** [Za], [FRSY], [RMS] and [Iv] were checked as in (4).

## (6) Author line, metadata, acknowledgment

- Line 41 reads `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the PDF shows it in mixed case.
- `pdfinfo` gives Author "Curated by Paata Ivanisvili" and the correct Title (with "C²"); Subject, Keywords, Creator and
  Producer are empty.
- The acknowledgment (unnumbered subsection, line 550) is exactly the required line. A whole-word search of `main.tex`
  and of the PDF text finds no other mention of such names (one occurrence each). The names are not repeated in this
  report, by the writing rule.

## (7) Build

- I copied `main.tex` alone to /tmp and ran four `pdflatex -interaction=nonstopmode -halt-on-error` passes (pdfTeX
  1.40.25, TeX Live 2023) with `SOURCE_DATE_EPOCH=1796748884` and `FORCE_SOURCE_DATE=1`. All passes exit 0.
- The md5 of the result is 487fa72627ae46d7a65dc917c5d7dd69, identical to the repository PDF and to STATUS.md. The paper
  has 13 pages.
- The final log has no warnings, no undefined references or citations, and no over- or underfull boxes. The only "warn"
  string is the `infwarerr` package banner.

## Re-review of revision 1

**Verdict: PASS.** Re-reviewed 2026-12-08, 17:46–17:50 UTC.

The audited version is commit fd9acd3 (`main.tex` 4e5ed65a…, `main.pdf` 487fa726…). Revision 1 has `main.tex`
fc13e059a9ea1c62dd4c1ab99892e919 (607 lines) and `main.pdf` 0e79ef47eaa0e0cfceb559ba99c8df5d (13 pp.). I read
`REVISIONS.md` but not `AUDIT_paper_2.md`.

- **Only the listed passages changed.**
  - `git diff fd9acd3` changes lines 90, 536, 545 and 547 only.
  - `code_audit1/check_revision1.py` (output in `check_revision1_output.txt`) starts from the audited `main.tex`. It
    applies fixes A–E with the replacement strings read directly from this report, plus the line-90 sentence quoted in
    `REVISIONS.md`. The result is identical, character for character, to the revised `main.tex`.
  - Hence no other statement, proof, constant or number changed. The acknowledgment line is untouched.
- **Fixes A–E are applied verbatim.**
  - A: §6.4 now names `code/test_radon_output.txt`. The file exists, and its md5 261cb282… is unchanged.
  - B: the C³-not-C⁴ labelling is in place. Its expansions match my earlier check in `check_remark61_and_c3_output.txt`.
  - C and D: the §6.5 wording ("our arguments do not show …", "with $m=2$") is in place.
- **Fix E, the proof of the "would show" claim, checked completely.**
  - Setup:
    - A positive answer gives m, γ and ε_0. The class 𝒞 has the same m, together with α, r, R and M.
    - The constant C = C(m, r, R) is fixed first. Then η < min{r/2, γ/C}, and ε = min(ε_0, ε_1), where ε_1 is
      supplied by Corollary 1.4 for this η. The order of choices is not circular.
  - The ellipse:
    - Every origin-centred ellipse SB equals TB with T = (SSᵀ)^{1/2} symmetric positive definite (polar
      decomposition). Then h_E(θ) = |Te(θ)|, with range [λ_min(T), λ_max(T)].
    - The paper's norm satisfies ‖·‖ ≤ ‖·‖_{C^m}, so ‖h_K − h_E‖ < η < r/2. Together with r ≤ h_K ≤ R this gives
      spec T ⊂ (r/2, R + r/2) ⊂ [r/2, 2R].
  - The identity:
    - h_{AL}(u) = h_L(Aᵀu), and (T⁻¹)ᵀ = T⁻¹. By 1-homogeneity, h_{T⁻¹K}(θ) = |T⁻¹e(θ)| h_K(θ_T).
    - In the same way h_{T⁻¹E} = h_B = 1 = |T⁻¹e(θ)| h_E(θ_T). Subtracting gives the displayed formula.
  - The constant:
    - θ ↦ θ_T is a smooth increasing lift with θ_T' = det T⁻¹/|T⁻¹e|² > 0. The function θ ↦ |T⁻¹e(θ)| is smooth and
      positive.
    - By the Leibniz and Faà di Bruno formulas, ‖a·(g∘θ_T)‖_{C^m} ≤ C(T, m)‖g‖_{C^m}, with C(T, m) continuous in T.
    - The supremum over the compact set {T symmetric : spec T ⊂ [r/2, 2R]} is C(m, r, R) < ∞.
  - Conclusion:
    - ‖h_{T⁻¹K} − 1‖_{C^m} < Cη < γ, K is origin-symmetric, and D ∈ (½ − ε, ½) ⊂ (½ − ε_0, ½).
    - The positive answer, with A = T⁻¹, shows that K is an ellipse.
  - The proof is complete and correct.
- **The other auditor's change, §1.2 line 90, is correct.** The sentence now reads: "[ANRSY, Theorem 1.1] does not
  exclude this: it concerns densities in a fixed compact subinterval of (0, ½), and its proof does not give a
  neighbourhood of the disc that is uniform as D → ½ (Remark 6.1)."
  - [ANRSY, Theorem 1.1] (p. 94) is stated for D in a compact interval I ⊂ (0, ½), with γ depending on I.
  - Remark 6.1 shows that the constant of the proof satisfies c(α) ≤ μ_6² → 0, and the Remark itself concludes that the
    argument "does not give a neighbourhood of the disc that is uniform as D → ½".
  - The sentence is consistent with the abstract and with line 81. It covers my optional O1.
  - O2 was not adopted; it was optional.
- **Build.**
  - I copied `main.tex` alone to /tmp and ran four pdflatex passes with `SOURCE_DATE_EPOCH=1796751699` and
    `FORCE_SOURCE_DATE=1`. All passes exit 0.
  - The md5 of the result is 0e79ef47eaa0e0cfceb559ba99c8df5d, identical to the repository PDF. The paper has 13 pages.
  - The final log has no warnings, no undefined references or citations, and no over- or underfull boxes; the only
    "warn" string is the `infwarerr` banner. The PDF text contains no "??".
  - `pdfinfo` gives Author "Curated by Paata Ivanisvili" and the same Title; the other fields are empty.
- **STATUS.md.** The md5 values (lines 32–33 and 404) are `main.tex` fc13e059a9ea1c62dd4c1ab99892e919 and `main.pdf`
  0e79ef47eaa0e0cfceb559ba99c8df5d, which match. The recorded epoch reproduces the PDF, and the code section names
  `code/test_radon_output.txt`.
