Curated by Paata Ivanisvili

# Credits added to three older papers (A)

Monday 21 December 2026, 23:00 to 23:40 PT. Papers: `paper/cww-constant` (N033, N034), `paper/sphere-skeletons` (N069), `paper/spherical-harmonic-components` (N089).

Only status and credit sentences were changed, together with the version number, the date and the acknowledgment. No theorem, proof, computation or table entry was changed. The numbers of all sections, statements, equations, figures and tables are the same as before (the label tables of the old and new builds agree: 56, 93 and 58 labels). All three papers compile without warnings, undefined references, overfull or underfull boxes. The new sentences were not read by the paper auditors.

| Paper | Version | Pages | md5 of `main.tex` | md5 of `main.pdf` |
|---|---|---|---|---|
| cww-constant | 1 → 1.1 | 17 → 18 | `c0769d8f6f81997d8321eaab2377efe6` | `b5d7d6f2f2e40cb6758d73323b8a917f` |
| sphere-skeletons | 2 → 2.1 | 34 | `1b3e96fe8ac357b976d45b2a1213bb2e` | `cab661f8554c5822f2b34371cc2fc433` |
| spherical-harmonic-components | 1 → 1.1 | 22 → 23 | `333df31b5515f96588efdbf7353b0ab1` | `b0da10a69d1b33ffef52b15cad4e2cc0` |

In all three papers: `\date` now gives version and date; "This work was done with …" → "The proofs in this paper were generated using Grok Bot using Grok Build." The author line was already correct.

## 1. cww-constant

Sources read in full: S. G. Bobkov, F. Götze, C. Houdré, Bernoulli 7 (2001), 439–451 (Section 4); V. K. Bentkus, D. Dzindzalieta, Bernoulli 21 (2015), 1231–1237. For I. Pinelis, Ann. Statist. 22 (1994), 357–368, only the bibliographic data and the statement as quoted in the other two papers.

| Place | Old | New | Why |
|---|---|---|---|
| Abstract | "Their results and the Chang–Wilson–Wolff inequality give 1.2572 ≤ c ≤ 2.1382." | "Their results, the Chang–Wilson–Wolff inequality and a known example for sums of independent random signs give 1.2681 ≤ c ≤ 2.1382." | (ε₁+ε₂)/√2 is an admissible function; it gives 𝔹(√2) ≥ 1/4, so c ≥ 1/(4Φ(√2)) = 1.26810… |
| §1.2, last sentence | "We are not aware of other bounds in the literature." | Paragraph "Constant coefficients": 𝔹(x) is the supremum of P{Σvᵢεᵢ ≥ x} over coefficients vᵢ that depend on ε₁, …, εᵢ₋₁ with Σvᵢ² ≤ 1; for constant vᵢ the comparison with the Gaussian tail is due to Pinelis, the short induction to Bobkov–Götze–Houdré, the best constant c_* = 3.1786… to Bentkus–Dzindzalieta; c ≥ 1.26810 follows, constant coefficients give no better bound, and their theorem does not extend to 𝔹. Then: "We are not aware of other bounds for c stated in the literature." | the old sentence overlooked this literature |
| §1.2, end | – | Paragraph "What is contained in [BGH, BD15]" (see the table below) | requested comparison |
| §2.2, (N6) | "For x ≥ √3 and τ ∈ (−1,1), the function Φ satisfies (2)." | adds "(this inequality is already in [BGH, proof of Theorem 4.2])" | credit |
| §3, first paragraph, end | "(For Φ itself, this computation is the one in [NVV, §2.6] …)" | adds "The violation for 0 < x < √3 also follows from the computation in [BGH, proof of Theorem 4.2], where the sign of τ²(1+x²)+x²−3 decides." | credit |
| References | – | [BD15], [BGH], [Pin94] | |

**Which statements of the paper are contained in the two papers**

| Statement | Contained? |
|---|---|
| (N6), Bellman inequality for Φ, x ≥ √3 (quoted from Nazarov–Vasyunin–Volberg) | yes: proof of Theorem 4.2 in the paper of 2001; (1.2) in the paper of 2015 |
| 𝔹 = cΦ on [√3, ∞) | no; there only upper bounds for constant coefficients |
| Lemma 2.3 for ε = 0 (sign of h′ for small τ) | in substance, in the proof of Theorem 4.2; not for ε > 0 (the dilation) |
| Proposition B (no interval with 𝔹 = αΦ+β; √3 is the least threshold) | no; its proof uses the previous line |
| Theorem A (c ≥ 1.286112477243) | no; the bound implicit there is 1.26810. Since c√(2π) ≥ 3.2238 > c_*, it cannot follow from constant coefficients |
| Theorem C (conditional upper bound) | no; the upper bound of 2015 is for constant coefficients, and by Theorem A it is false for 𝔹 |
| Lemma 6.1 (chains) | no; the example of 2015 is the chain m = 2, y₂ = 3 without the term with Φ(3) |

## 2. sphere-skeletons

Sources read: N. A. Tyurin, arXiv:1508.06804 (Section 3) and arXiv:2104.12461 (Section 4) in full text; the published version of the Example (Izv. Math. 87 (2023), 595–615); the passages on ℂP¹ of the survey Russian Math. Surveys 80 (2025), 299–334.

| Place | Old | New | Why |
|---|---|---|---|
| §1.4, after the first paragraph | – | New paragraph: the skeleton is the Weinstein skeleton of ℂP¹ minus the N points; for a Morse–Smale configuration the two definitions agree; Tyurin describes it for N = 2 and for N ≥ 3 equally spaced points on a great circle (two vertices joined by N edges); his statement that for a generic section of O(3) it is the theta graph holds only for a part of the configurations, by Theorem 1.8(c) | the object was known under another name |
| §1.4, novelty | "… part (f) of Theorem 1.4, Theorem 1.8(c) and Theorem 1.9 are new." | "… are new, apart from the examples of Tyurin mentioned above." | Theorem 1.8(b), the theta graph in 1.8(c) and the dipole in 1.9(a) are his examples; that they occur with positive probability follows from Proposition 1.6 |
| §7.1 | "Let N ≥ 3, r > 0 and A = …" | first: "For equally spaced points on the equator the following description of the skeleton is due to Tyurin [Tyu15, Section 3]." | credit at the proof |
| References | – | [Tyu15], [Tyu23], [Tyu25] | |

The example with N equally spaced points was not in the sweep report; I found it when I read the preprint of 2015. The sheet N069 has the same correction.

## 3. spherical-harmonic-components

Sources read: V. N. Karpushkin, Russian Math. Surveys 57 (2002), 1228–1229, in the Russian original (Corollary, n ≥ 2); A. Eremenko, D. Jakobson, N. Nadirashvili 2007, Remark 1.2; P. Bérard, B. Helffer 2016, Theorem 4. The list of 1989 and Karpushkin 1989 are cited through these papers and Leydold 1996.

| Place | Old | New | Why |
|---|---|---|---|
| §1.1, end | – | "The corresponding question for nodal domains, how many domains the zeros of a spherical harmonic of degree n can cut out of the sphere, is older; it is Problem 1 of the list [Arn89], posed by V. I. Arnold …" | origin of the question |
| §1.2, upper bounds | "… this gives N(g) ≤ n². As recorded in …" | inserted: "For n ≥ 2 Karpushkin improved this to D(g) ≤ n²−2n+4 if n is even and to D(g) ≤ (n−1)²+4 if n is odd …, which gives N(g) ≤ n²−2n+2 and N(g) ≤ (n−1)²+3, respectively [EJN07, Remark 1.2]; these bounds are still n²+O(n)." | missing refereed bounds; the asymptotic bounds of the paper are not affected |
| References | – | [Arn89], [Kar89], [Kar02] | |

## 4. For the coordinator

1. **An unconditional upper bound for c, not in the paper.** The moment comparison of Eaton and Pinelis works for 𝔹 and gives c ≤ 1.4432 without a computer-assisted identity (the paper has 2.1382 unconditionally and Theorem C conditionally). *Proof.* (i) E(y+ε)₊³ ≤ E(y+η)₊³ for all real y, ε a random sign, η standard normal: let D(y) be the difference, right minus left. If y ≤ −1 the left side is 0; if y ≥ 1 it is y³+3y = E(y+η)³. On (−1,1), D‴ = 6P{η ≤ y}−3 is odd and D′(0) = 0, so D is even; D″ is even and increasing on (0,1), with D″(0) < 0 < D″(1); with D′(0) = 0 > D′(1) this gives D′ < 0 on (0,1), and D(1) > 0; so D > 0. (ii) For a dyadic f with mean zero and Sf ≤ 1, apply (i) with y = (fₙ+(1−Sₙ²−a²)^{1/2}η′−t)/|a| at each step: E(fₙ+(1−Sₙ²)^{1/2}η−t)₊³ does not increase with n, so ∫(f−t)₊³ ≤ E(η−t)₊³. (iii) Hence 𝔹(√3) ≤ min_t E(η−t)₊³/(√3−t)³ = 0.150601 (t ≈ 0.2416), and c = 𝔹(√3)/Φ(√3) ≤ 1.4432. The last number is a floating-point value. I did not find the bound stated in the literature. It is more than a credit sentence, so I left it out; it could become a remark in the next version after one independent check.
2. **N068**, item "Averaged information only", still calls the identities of N065 and N067 open; both are settled in this collection. Left to the recorder of N068.
