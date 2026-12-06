# Audit #2 — "Parseval's identity for functions with disjoint spectra fails: an answer to a question of F. Nazarov"

Paper: `paper/nazarov-q11/main.tex` / `main.pdf` (12 pages). Audited on its own merits, using only the paper and the cited literature (AUDIT_paper_1.md and `targets/` not read).

## VERDICT: PASS WITH MINOR REVISIONS

No mathematical error was found. Every proof was checked line by line, and every explicit construction was verified independently with high-precision arithmetic. Nazarov's question is quoted verbatim, all ten citations are accurate, the writing rules are met, and the paper compiles cleanly. The revisions concern only the literature discussion and wording.

Minor revisions:

1. **(Recommended) Acknowledge [PRY, Theorem 3.7].** PRY characterize woven completeness of {φe_n}_{n∈J} ∪ {ψe_n}_{n∉J} by the non-existence of a nonzero p ∈ L² for which pφ and pψ have complementary spectra. Through the unitary picture of Remark 6.6, with φ = w^{1/2} and ψ = w^{-1/2}, this is the same mechanism as Lemma 6.2 and the first half of the proof of Theorem 6.3. That half gives the "only if" direction of Theorem C, in its contrapositive form: a non-hereditarily-complete admissible weight yields a counterexample. One sentence in §1.1 or Remark 6.6 would make the novelty claim for §6 precise. The converse construction w = (1+|g|)/(1+|f|) is not in PRY.
2. **(Recommended) Mention [PRY, Remark 3.18(c)] next to Theorem 4.1.** PRY note that σ(f) and −σ(1/f) = σ(1/f̄) cannot be disjoint when f is a non-vanishing function with absolutely summable Fourier series. This is a special case of Theorem 4.3(i), and Theorem 4.1 (g = 1/f̄ with spec g ∩ spec f = ∅) is exactly the counterpoint once f, 1/f are only in L^p, L^q with 1/p + 1/q > 1.
3. **(Optional) Remark 6.6: be explicit about [PRY, Remark 3.8].** That remark is stated for L² functions with f ḡ > 0 and asserts the conclusion of [PRY, Prop. 3.4], which is proved only for L^∞. Theorem 6.4(a), with φ = w₁^{1/2} and ψ = w₁^{-1/2}, shows this conclusion fails in the L² generality. The current wording, "compare [PRY, Remark 3.8]", is correct but easy to miss.
4. **(Optional) Notation and wording.**
   - Remark 3.5 uses `w = r²e^{2it}`, while `w` denotes weights in §6.
   - The proof of Corollary 7.9(c) calls the third residue class `t`, which is also the variable on T.
   - Remark 3.2 says "f, g ∉ L² … in accordance with Theorem 4.3". Theorem 4.3(i) only rules out f ∈ L^p, g ∈ L^{p'} simultaneously, so "consistent with" would be more accurate.

---

## 1. Compilation (item 6)

- I ran `cp -r` of the paper directory to `/tmp/audit2_nazarov`, deleted the copied PDF and aux files, and ran `latexmk -pdf`. Exit status was 0 and the output is 12 pages.
- `main.log`: no warnings, no undefined references or citations, no overfull or underfull boxes.
- `pdftotext` of the rebuilt PDF is **identical** to that of the shipped `main.pdf`.
- PDF metadata: Author = "Paata Ivanisvili", Title correct, Creator and Producer empty. The single URI annotation points to the working archive URL.
- Every `\ref` resolves and every `\cite` key has a bibitem (and vice versa). There are no leftover `%` comments, TODOs or doubled words; the only `%` is the `%7E` inside the URL.

## 2. Nazarov's question (item 2)

I fetched the archived URL given in [Naz] (`https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html`) and extracted Problem 11 by stripping the HTML. The paper's quote matches it **character for character** (programmatic comparison: `True`), and so does the title "Product of two integrable functions with disjoint spectra".

The Wayback CDX index shows three captures (2006-09-02, 2008-08-28, 2010-06-16) with the same content digest, so the cited 2008 copy is representative. "(undated)" is accurate.

## 3. Mathematics, line by line (item 1)

Numerical work used mpmath at 30–50 digits; the scripts were temporary, in `/tmp`, and not committed. Key figures are below.

| Check | Result |
|---|---|
| Thm 3.1: Φ against its explicit form (2\|cos t\|)^{-1/2}e^{-iτ/2}, 4000 random t | max error 5e-47 |
| Thm 3.1: key identity e^{it}Φ² = 1/(2cos t); e^{-it}Φ̄ = sgn(cos t)Φ | 6e-45; 1e-46 |
| Thm 3.1(c): **f ḡ = 1 + sgn(cos t)** | **max error 1.2e-44** |
| Thm 3.1(d): piecewise formulas for f and g | 9e-48; 1e-46 |
| Thm 3.1(b): f̂(n), ĝ(n) for \|n\| ≤ 24 by tanh-sinh quadrature against predicted c_k pattern | max error 3e-22 |
| Thm 3.1(b): closed form f̂(n) = √π / (Γ((1−n)/2) Γ(1+n/2)), from ∫cos^ν t e^{ibt}dt | exact. Zeros are exactly n ∈ {1,3,5,…} ∪ {−2,−4,…} = ℤ∖A⋆, so spec f = A⋆ for **all** n; agrees with c_k to 5e-32 |
| ∫ f ḡ dm by quadrature | 1.0000000000000000001 |
| Integrability: ‖f‖_p^p, ‖g‖_p^p finite for p = 1.9, 1.99; ∫\|f\|² over (−π/2+ε, π/2−ε) | grows like log(1/ε), so f ∉ L² (likewise g ∉ L²) |
| Cor 3.3: f₂, g₂ real (\|Im\| ≤ 4e-40) and even (7e-40); f₂g₂ = 1 + sgn cos 2t (2e-35); explicit f₂ (5e-38); Abel sum of 2Σc_k cos((4k+1)t) at t = 0.3 equals f₂(0.3) | all confirmed |
| Prop 3.4: ψ = h_{1/2}(2θ+π) (2e-36); \|ψ\| = (2\|sin θ\|)^{-1/2}; **f ḡ = −1** | 1e-32 |
| Prop 3.4: coefficients for \|n\| ≤ 13 against predicted e^{±iπ/4}β_k pattern (5.6e-14); β_k > 0; spec f = A⋆ and spec g ⊂ ℤ∖A⋆ on [−60, 60] | confirmed |
| Rem 3.5: series formulas for f_r, g_r; u_r = 1 − P_{r²}(2t−π); f_r ḡ_r = u_r + v_r; \|v_r\| = r; ∫ f_r ḡ_r = 0 (r = 0.9, 0.99) | errors ≤ 4e-29; integrals ~1e-33 |
| Thm 4.1 for every admissible (N, s) with 3 ≤ N ≤ 9, two choices of λ each (38 cases): ∏_j f̄(t_j) = D; polyphase formula (4.1) computed from the definition of g = 1/f̄; \|g_ρ\| = \|1+ζ\|^{α−1}; formulas for ḡ₀ and g_s; f ≠ 0 | polyphase, modulus, ḡ₀ and g_s identities ≤ 5e-24. ∏f̄(t_j) = D to absolute error ≤ 5e-14, where \|D\| reaches ~10³⁰, so the relative error is negligible. f ḡ = 1 to 1e-31 |
| Thm 4.1: ĝ(n) for n ∈ A_{N,s} ∩ [−2N−1, 2N+1] (8 cases, including α = 1/9). Used a singularity-adapted substitution u = v^q and exact rational phase reduction (naive quadrature was inaccurate for small α) | **≤ 1.6e-31** (vanish); f̂ against binom(−α, j) pattern: ≤ 3.6e-31 |
| Ex 4.2: g = e^{it}a² + e^{−3it}ā² − e^{−it}\|a\|² and f̄g = 2Re(ζ/(1+ζ)) = 1 | algebra checked by hand; N = 3 case also numerically above |
| Thm 4.3(ii): choice of prime N and j, s, α for 20 000 random (p, q), including q = 1 | 0 failures |
| Thm 5.1: φ̂(ξ) = 8π(1−4\|ξ\|)₊ at ξ = 0.1, 0.2, 0.3, 0.6 | 12 digits (the standard Fejér-kernel transform) |
| Thm 6.4(a): ∫\|f\|²w₁ = 1.6693, ∫\|g\|²/w₁ = 1.8756, so dist ≥ 0.7302; w₁ ∉ A₂ (averages ~ε^{−1/2}) | confirmed |
| Rem 6.5: S_n = e_{−n}P₊e_n − e_{n+1}P₊e_{−n−1}; P₊ = (h + ih̃ + ĥ(0))/2 | exact on random coefficient vectors |
| Prop 7.6 inequality \|u\| ≤ 2\|u+v̄\| + √2\|uv\|^{1/2}, 2e5 adversarial samples | max ratio 0.7071 ≤ 1 |
| Rem 7.5: F₀ = G₁ = h_{1/2}, Ḡ₀ = F̄₁ = ζh_{1/2}, U = V = ζ/(1+ζ), 𝒯 = 1 | 2e-26 |
| §7 combinatorics (exhaustive): Lemma 7.7 set identity (N ≤ 15); Thm 7.8 identity dA_{N',u} = … (N ≤ 24); Cor 7.9(a) C = {r, s}; Cor 7.9(b) N = 2; Cor 7.9(c): the non-nested N = 3 patterns not covered by Thm 7.8 are exactly the 6 claimed, forming one orbit of A_III under translation and complementation; Rem 7.10 (period 3k, k ≤ 40); N = 4 example in Problem 2 (period 4k, k ≤ 30) | all confirmed |

Hand verification, section by section:

- **§2.** (H1)–(H3) are standard. Duren's Thm 2.11 is indeed Smirnov's theorem (N⁺ with L^p boundary values implies H^p), and H^{1/2} ⊂ N⁺. Lemma 2.1: the bound |1+z|² = (1−ρ)² + 4ρcos²(θ/2) gives an integrable majorant, then dominated convergence; correct. Lemma 2.2 is correct, including Ĥ(Nk) = e^{ikc}ĥ(k). Lemma 2.3 (i)–(iii) are correct. In (iii), T_j is an identity of measurable functions a.e., and T_j ∈ L¹ as a unimodular average of translates of f ḡ.
- **§3.** Thm 3.1: the coefficient bookkeeping for e^{±it}Φ, e^{−it}Φ̄ and e^{−2it}Φ̄ is correct. The deduction e^{it}Φ = σΦ̄ from (3.1) and the computation f ḡ = (1+σ)(e^{−it} + σe^{it})|Φ|² are correct, as are the two branches of (d). Cor 3.3: the phase identity e^{i(t−τ/2)} = (−1)^l = sgn(cos t) holds. Prop 3.4: the expansion f ḡ = 2Re(z²ab) + 2Re(z̄ab̄) holds, Re(1/(1−ζ)) = 1/2, and z̄ab̄ = 2i cos t |ψ|² is imaginary. Rem 3.5: u_r = 1 − P_{r²}(2t−π) holds; the weak limit loses mass −1 at ±π/2, consistent with ∫ f_r ḡ_r = 0.
- **§4.** Thm 4.1:
  - x^N = ζ^k(1+ζ)^{−k} and (−y)^N = −ζ^{N−s}(1+ζ)^{−k}, using (−1)^Nλ^N = −1.
  - N − s − k = 1 gives D = ζ^k(1+ζ)^{1−k}.
  - ∏_η(x + ηy) = x^N − (−y)^N.
  - In the partial-fraction identity, (−u)^N = (−y)^N.
  - m(ρ) is unique because gcd(s, N) = 1.
  - The exponents give |g_ρ| = |1+ζ|^{α−1}.
  - The cases ρ = 0 (m = 0) and ρ = s (m = N−1, N−1−k = s) are correct, as is the spectral conclusion through Lemma 2.3(ii).

  Thm 4.3(i): Fejér means and Hölder, including the p = ∞ case. Thm 4.3(ii): J = (1−1/q, 1/p) ⊂ (0,1); a prime N with N|J| > 2 gives j, j+1 ∈ NJ, hence 1 ≤ j ≤ N−2, s = N−1−j coprime to N, and α = j/N ∈ J.
- **§5.** S(φ) < ∞ since φ ≤ min(1, 64/x²). (σ_n f)φ → F in L¹(ℝ), so the transforms converge uniformly. The support of F̂ lies in spec f + [−1/4, 1/4], and the two neighbourhoods are at distance ≥ 1/2. Rem 5.2: Fourier inversion and Fubini are valid since Ĝ ∈ L¹.
- **§6.** Lemma 6.1: X_J ⊂ M_J; the orthogonal complement of the mixed system is M_J ⊖ X_J; (a)⇔(b)⇔(c) is correct and matches BBB's definition. Lemma 6.2: the Cauchy–Schwarz bound; completeness (w > 0 a.e. since 1/w ∈ L¹); biorthogonal system {e_n/w}; ⟨h, e_n/w⟩_w = ĥ(n); the converse via k̄w = 1. Thm 6.3: both directions verified, including |f|²w ≤ |f| + |fg| and |g|²/w ≤ |g| + |fg|. Thm 6.4(a, b): all integrals are finite, Λ(f) = 1 (respectively |Λ(f)| = 1), and the distance bound follows. Rem 6.5: HMW gives boundedness of P₊ on L²(w); the S_n identity and density of trigonometric polynomials give E_A(w) = L²_A(w) for every A₂ weight. Rem 6.6: the unitary map is correct.
- **§7.** Lemma 7.1 (i)–(v) are correct, including the trigonometric-polynomial correction in (iv). Table (7.1) is correct, using that ρ + Nj ≥ 0 iff j ≥ 0. Formula (7.2) and U(0) = V(0) = 0 are correct. Thm 7.3 is correct. Cor 7.4 (a)–(c) are correct. Prop 7.6: T_{s−r} = f_s ḡ_r and T_{r−s} = f_r ḡ_s hold exactly when 2(s−r) ≢ 0; the AM–GM step and the elementary inequality are correct, then (H3). Lemma 7.7: A_{N,u} ∩ uℤ = uA_{N,1}. Thm 7.8: both the "neither" case and the "both" case (by complementation) are correct. Cor 7.9 and Rem 7.10 are correct (3 | s−r contradicts 3 | r, 3 ∤ s).
- **Abstract, introduction and Theorems A–D** are consistent with the body. Thm A = Thm 3.1, B = Thm 4.3, C = Thm 6.3 + 6.4(a), D = Thm 7.3 + Cor 7.4 + Cor 7.9. The single-cut positive case (H^{1/2} plus Smirnov) and the periodic case quoted in the introduction are correct.

## 4. Novelty statement (item 3)

§1.1 says: "We have not found Nazarov's question, its answer, or the examples above in the literature … we cannot rule out that some of them are known in some form." It also discloses that [Kaz] (review only) and [Ni] (table of contents only) were consulted only in part. This is honest and appropriately hedged.

My own searches (general web, MathOverflow, the Wayback captures of Nazarov's page) found no prior answer to Problem 11. The closest work is [PRY] (August 2026), which is cited. However, the paper does not mention PRY's Theorem 3.7 or Remark 3.18(c), which are directly related to Thm 6.3/Thm C and Thm 4.1 respectively; see revisions 1–2.

## 5. Citations (item 4)

| Key | Verified against | Status |
|---|---|---|
| BBB | Crossref (Adv. Math. 235 (2013) 525–554) and arXiv:1112.5551 source | Correct. Thm 1.1 (defect ≤ 1), Thm 1.2 (complete if the biorthogonal part has D₊ > 0), Thm 1.3 (defect occurs) are as described. §1.1 contains the history and "any nonhereditarily complete system … is not a summation basis". |
| Du | Duren 1970, Pure Appl. Math. 38; Thm 2.11 = Smirnov | Correct |
| HMW | Crossref, Trans. AMS 176 (1973) | Correct |
| Ka | Katznelson, 3rd ed., CML 2004 | Correct |
| Kaz | Crossref and zbMATH Zbl 0676.42029 (Anal. Math. 13 (1987), no. 3, 173–197) | Correct; the description matches the review exactly (A-bases {M(x)e^{inx}}, N consecutive frequencies removed, Muckenhoupt-type condition) |
| Ma | Crossref and mathnet.ru (Izv. 34:3 from p. 662; Math. USSR-Izv. 4:3, 670–696) | Correct (start page and translation pages confirmed; the page count matches 662–688) |
| Naz | Archived URL fetched | Correct; quote verbatim |
| Ni | Cambridge Core TOC (CSAM 179, 2019; French original 2012) | Correct; Ch. 4 "An Introduction to Weighted Fourier Analysis" contains 4.1.1 Minimal Sequences, 4.1.2 Bases, 4.6 Exponential Bases in L²(T, μ) |
| PRY | arXiv:2608.14393 source (R. Pai, I. Rocha, P.-T. Yu, 14 Aug 2026), compiled | Correct. Prop 3.4 is the L^∞, f ḡ > 0 sufficient condition; Remark 3.8 is as cited; PRY work on [0, 1] |
| Se | arXiv:2503.18131 (Andrei V. Semenov, 2025; v. 2026-09-29) | Correct. The abstract matches (w ≍ (π−\|t\|)^α, 0 < α < 1), and "Question 1" (finite defect?) exists |

## 6. Writing rules (item 5)

- The author is "Paata Ivanisvili" only, in both `\author` and the PDF metadata.
- The only company or AI-related names are in the final acknowledgment line, verbatim: "This work was done with Grok Bot and Cursor agents."
- The bibliography names no publishers. "Cambridge" appears only as a place and in series titles, "University of Wisconsin–Madison" is an institution, and `web.archive.org` appears only inside the required URL.
- Creator and Producer metadata are blank.
