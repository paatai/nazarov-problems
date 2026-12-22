Curated by Paata Ivanisvili

# Paper audit 2 of version 3: `paper/dilation-transport` (N105)

22 December 2026, 02:13–03:01 PT. Audited: `main.tex` md5 edcae6a4830b5f27ff35aaf742467f41 (31 pp., unchanged at the end). The report of the first auditor was not opened.

## 1. Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 6 MINOR)

All statements that are new in version 3 are correct as printed, and their proofs are complete. The six fixes concern scope and wording (`code_audit2_v3/fixes.diff`, 7 replacements, tested: 31 pp., no warnings).
Apart from this: **Problem 11.3 has an easy answer** (Section 5). For every κ and every measure on the line the whole segments do not suffice, and to first order they give nothing. A complete proof is in a separate optional diff; it needs a second reader before it is used.

## 2. Statements that were not checked twice before

| Statement | Proof complete and correct? |
|---|---|
| Theorem 1.5 (i), printed proof (Sections 9.1–9.3, 9.5) | **yes** |
| Theorem 1.5 (ii), disc, square, products, printed proof (Sections 9.4, 9.5) | **yes** |
| Corollary 1.6 | **yes** |
| Proposition 9.6 (before: hostile audit only) | **yes** |
| (I_T) ⟹ (H_T), whole segments for n ≥ 2 | **yes** (one line) |
| Lemmas 9.1–9.5 | **yes** |

## 3. Section 9, line by line

The seven points of `STATUS.md` ("where a referee should look first"):
1. *Lemma 9.1(a).* p_x(t) = Ψ(X,t)+(0,σ). The height above the boundary of C₀ is at least σ−2t', so τ(t) ≥ min(t,σ/2), and τ(t) ≥ ½σt for σ ≤ 2, t ≤ 1. The Lipschitz constant of g in z is (3/2)(8/3) = 4. The three terms are a(X)(t²−t) ≤ 0, ¼τ and 4σt ≤ 8τ. So 9τ(t) holds for every t. (b): ∫aV' = −1/32, ∫(2λ−1)(1−λ) = −1/6, product 1/192, and 1/1728 = 4c. The fundamental domain Ψ([0,1]²) may be used because of the periodicity.
2. *Lemma 9.2.* B⁺ is closed (the fractional part is lower semicontinuous). Step 2: for t < ½ρ_ω nothing is met; for t ≥ ½ρ_ω the error o(1) is absorbed by ωδt. Step 3: t_k > 0 automatically, x_k bounded, t > 0 because dist(B₀,C₀) > 0; the reverse Fatou lemma for indicator functions on [0,1] and t_k → t are used correctly. T₀ is continuous on C₀ and commutes with the integer shifts.
3. *Lemma 9.3.* If the segment meets B, then 0 ≤ X ≤ N³; so h has the periodic form at x₁. The error is η+η+4η (I get 1.7η for the last term). T^σ: the section of C^σ is [h,1−σ], since h ≥ σ on [σ,1−σ]; 𝒜 is a fixed affine map when σ → 0.
4. *Lemma 9.4.* A continuous function that is C² up to the lines has a gradient jump normal to the line, so the derivative along a crossing segment jumps by a nonnegative number. T∘S = id gives injectivity; |C| = s|K| and the push-forward follow. Uniqueness of the Brenier map: McCann.
5. *Section 9.4.* w ≤ b ≤ η² holds for N ≥ 8. det D²Φ = s: checked by hand. Jump at y₁ = e: Γℓ² − ½·2Γ·ℓ² ≥ 0; at y₂ = 2kℓ: 2ℓ(1−1/L) ≥ 0. Image in the disc: in the cells with |y₁| ≤ b the map is (sy₁,y₂); in the others the gain ½wy₁ ≥ ½w² beats 3ℓ; so the points near the highest point make no difficulty. The order N, then P, then ς is consistent: #E and Γ depend on N only, r on δ only.
   *Lemma 9.5.* k depends only on y; p₂ is within 5ℓ/4 of 2kℓ and points of B are within ℓ/4 of their line, so the line is the right one. Parts of [x,y] with p₁ < 2b do no harm (the lemma gives an upper bound). Errors 2η+4η+η.
6. *Proposition 9.6(1).* The numerator is at least (1−2η)·⅞η − ½η(1+η) > 0 for η ≤ ⅛; so x₂ is a strictly decreasing function of λ on vertical lines, and Φ is a bijection onto U.
7. *Section 1.5* claims nothing about other maps or about proofs with more information. See F3 and F6.

Products (n ≥ 3), the passage from (−1,1)² to (0,1)² and Corollary 1.6: correct. The absolute constant is c/2 = 1/13824.

## 4. Fixes (all MINOR; exact texts in `fixes.diff`)

- **F1 (Section 1.3, last sentence).** There C is any Borel set, but Theorem 1.2 is proved for relatively closed C. Say so. (The hypothesis can be dropped, see 5.2.)
- **F2 (Section 1.5, "A positive result in the plane").** Proposition 8.10 needs less than the text says: only the density on the *whole* segments from the boundary points. It also needs the orientation of the parameter; refer to the proposition for the hypotheses.
- **F3 (Problem 11.1).** "Two possibilities remain" is too exclusive: proofs through maps from a model measure, as in Theorem 1.7, are not excluded either.
- **F4 (Section 8.6).** "lie on lines" says nothing; "are parallel".
- **F5 (Section 1.1).** "The known proofs use localization": "All proofs that we know …", as in version 2.
- **F6 (Section 1.5 and Remark 8.12; two replacements).** The paper now asks *for which maps* the implication (1.6) is true, but it does not say that there is such a map for n ≥ 2: the plans on Klartag's needles form one map from μ_C to μ, and (1.6) holds for it by Theorem 1.2 on each needle. The sheet N105, item (d), says this. Without it the reader gets the impression that no such map is known.

## 5. Optional additions (each needs a second reader)

**5.1 `optional_whole_segments.diff`: answer to Problem 11.3 (32 pp. with it, no warnings).**
*Proposition.* Let μ be a probability measure on an open interval K with a continuous positive density, δ, q ∈ (0,1). For every η > 0 there are a relatively closed C ⊂ K with 1−η < μ(C) < 1 and A ⊃ C such that (H_T) holds for the increasing map at every point of C and 1−μ(A) ≥ q(1−μ(C)). Hence for every κ ≤ 1 and every κ-concave μ on the line that is not a point mass, (H_T) does not imply μ(A) ≥ φ_{κ,δ}(μ(C)).
*Idea.* Near the median, on the scale ε, T is a translation by εD, where D drops from ½ to −½ across the gaps of C. A gap of length εδ'|D|, next to which the displacement is ε|D|, may be filled by B completely. Take k gaps from each side with geometrically decreasing lengths; only the middle gap, of relative length (1−δ')^k, remains free.
*Simplest case, for a quick check:* μ uniform on (0,1), s ∈ (0,1), a = s², b = a/(1−δ(1−s)), c = s+b−a, C = (0,a]∪[b,c], B = (a,b)∪(1−δ(1−c),1). Then μ(C) = s, (H_T) holds everywhere on C, and μ(B) = δ(1−s)(1+(1−δ)b) > δ(1−s).
Numerical test for κ = 1, ½, 0, −1: `check_HT_every_kappa.py`. If this is accepted, the two-page proof of Theorem 1.4 (one gap, κ = 0) could be shortened or dropped, and item (b) of the sheet N105 can be strengthened.

**5.2 `optional_borel_C.diff`:** Theorem 1.2 for every Borel set C with 0 < μ(C) < 1 (one paragraph; the proof of Theorem 1.2 works for the gaps of the closure).

The three diffs are independent of each other and were also tested together.

## 6. Old sections

Compared with version 2 (md5 001e140d…): Sections 2–5 and 10 are identical, Section 6 up to the number in its title. The changes in Sections 7 and 8 are those listed in `REVISIONS.md`; all are correct. The hard-coded numbers in the titles of sections (Theorems 1.2, 1.4, 1.5, 1.7, Corollary 1.6, Proposition 8.10) agree with the `.aux` file.

## 7. Credits and literature

The quotation from Bobkov–Nazarov (p. 56) is verbatim. Bibliographic data of [BN], [CGS], [Fra], [Kla], [McC], [Bre], [FG], [Bor74], [Bor75], [Tsu], [LS], [Kno], [Bou] agree with Crossref ([Bob03], [Bob07] and [NSV] were not checked again). [CGS] is described correctly. Fradelizi [Fra, introduction] remarks that the results obtained with the Knothe map "are not optimal"; this may be cited, but it is not necessary.
Searches (eight arXiv queries, two web searches, 22 December 2026): no other work on the question. The list of works citing [BN] (21 in OpenAlex) was not available to me (rate limit); the two reports of the target have it. "As far as we know" is justified.

## 8. Numerics (evidence only)

- `check_section9.py`: Lemma 9.1(b) exactly; (a) on 900 segments; the continuous density of Lemma 9.2 for the *actual* Knothe map (N = 10⁶, 10⁷; δ = 0.1, 0.5, 0.9): the condition holds with room on all segments, while the mass exceeds δ by 5·10⁻⁵, 2.5·10⁻⁴, 4.5·10⁻⁵.
- `check_potential.py`: own implementation of Φ in extended precision (N = 8; disc and square): y is the maximum point of ⟨x,·⟩−(1−ς)Φ for x = (1−ς)S(y), and S(y) lies in K̄. (In double precision the test fails by rounding.)
- The programs `p7_check.py`, `h2_vt_recheck.py`, `h7_plane_check.py` of the paper were rerun: output identical.

## 9. Style

Author line, pdfauthor and acknowledgment are as prescribed; no other mention of tools; no jargon. Three runs of pdflatex: no warnings. The abstract claims nothing beyond the theorems.
