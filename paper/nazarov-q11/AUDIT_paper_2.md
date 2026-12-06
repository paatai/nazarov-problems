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

---

# Re-review of revised version

Revised files: `main.tex` (md5 `bc6086a8…`, 656 lines) and `main.pdf` (13 pages), with `REVISIONS.md`. I diffed the revision against the exact copy I audited, which I had kept in `/tmp`, and checked every changed passage. I also re-read PRY v1 (source compiled, to confirm its numbering), searched the literature again, and compiled a temporary copy. I did not read `AUDIT_paper_1.md` or `targets/`.

## FINAL VERDICT: PASS WITH MINOR REVISIONS

No mathematical error was found, and the revision introduces none. All of my earlier requests are addressed accurately. One wording addition is required, R1 below: it cites a 1993 paper that explicitly posed the strong M-basis question for exponentials in L^p(μ). One further wording change, R2, is optional.

### Exact wording changes

**R1 (required).** In §1.1, at the end of the second paragraph, after "…so that nothing like \cite[Theorem~1.2]{BBB} holds there.", insert:

> In connection with prediction theory, Miamee~\cite{Mi} raised the problem of finding conditions on a measure $\mu$ on $\T$ under which the exponentials form a strong M-basis of $L^p(\mu)$ (that is, are hereditarily complete; see Section~\ref{sec:hc}), called it an important open question, and obtained partial results. For $p=2$ and $\mu=w\,dm$ the exponentials form an M-basis exactly when $w$ is admissible (Lemma~\ref{lem:exact}); Theorem~\ref{thm:weights} shows that this does not imply the strong M-basis property, whereas $w\in A_2$ does (Remark~\ref{rem:A2}).

Add the following entry to the bibliography, between [Ma] and [Naz]:

> \bibitem[Mi]{Mi} A.~G. Miamee, \emph{On basicity of exponentials in $L^p(d\mu)$ and general prediction problems}, Period. Math. Hungar. \textbf{26} (1993), no.~2, 115--124.

**R2 (optional).** In Remark 6.6, second paragraph, the remark sets f = pφ = w^{1/2}p, while in the proof of Theorem 6.3 f = h = w^{−1/2}p, so the roles of f and g are swapped. Replace "This is the first half of the proof of Theorem~\ref{thm:equiv}, where $f=w^{-1/2}p$ and $g=w^{1/2}p$ with $p=w^{1/2}h$." with:

> Up to interchanging $f$ and $g$, this is the first half of the proof of Theorem~\ref{thm:equiv}, where $f=h=w^{-1/2}p$ and $g=hw=w^{1/2}p$ with $p=w^{1/2}h$.

### My earlier requests

| Request | Status |
|---|---|
| 1. Credit [PRY, Theorem 3.7] | **Done, accurate.** The PRY v1 statement says: for f, g ∈ L²[0,1], W(f, g) is wovenly complete iff f and g are nonzero a.e. and there are no p ∈ L²∖{0} and J with pf, pg in the L¹-closed spans of {e_n}_{n∈J} and {e_n}_{n∉J}. By PRY Lemma 3.6 this is the spectral form used in Remark 6.6. With φ = w^{1/2} and ψ = w^{−1/2} (both in L² for admissible w), f = pφ and g = pψ satisfy (1.1) with f ḡ = \|p\|², which gives the "only if" direction of Theorem C. Section 1.1 now says this direction "is not new", and the sentence after Theorem C is correct. |
| 2. Cite [PRY, Remark 3.18(c)] | **Done, accurate.** PRY state that there is no f with σ(f) and −σ(1/f) disjoint when f has absolutely summable coefficients and never vanishes. Since σ(1/f̄) = −σ(1/f), this is the case p = ∞ of Theorem 4.3(i), as the new paragraph after Example 4.2 says. Its claims ∫ f·conj(1/f̄) = 1 and 1/p + 1/q > 1 are correct. |
| 3. Remark 6.6 and [PRY, Remark 3.8] | **Done.** PRY Remark 3.8 is stated for nonzero L² functions with f ḡ > 0 and asserts that pf and pg never have disjoint spectra for p ∈ L². The wording is garbled, but this is its only reading. The witness p = w₁^{1/2}h is correct: p ∈ L²∖{0}, pψ = h has spectrum in A⋆, and pφ = w₁h has spectrum in ℤ∖A⋆. |
| 4. Notation | **Done.** Remark 3.5 uses ζ_r and Φ_r; I checked the formulas again, including the Abel means and \|re^{−it} + r³e^{it}\| = r\|1+ζ_r\|, and there are no clashes. The proof of Corollary 7.9(c) uses ℓ. Remark 3.2 now separates "not both in L²" from "neither in L²". |

### Novelty statement: does any source already make a counterexample implicit?

I found no source that gives an admissible weight for which {e_n} is not hereditarily complete. The narrowed novelty claim is accurate.

- **PRY.** Its only concrete incomplete weavings are those of Theorem 1.2, where f and g have disjoint spectra and p = 1. Since f, g ∈ L², Parseval gives ∫ f ḡ = 0, so no counterexample arises. The only other case is a generator that vanishes on a set of positive measure, in the proof of Theorem 3.7; this cannot happen here because w^{±1/2} > 0 almost everywhere. Example 3.16 concerns minimality, not completeness. PRY Remark 3.8 asserts the opposite of Theorem 6.4(a).
- **Literature on exponential systems:**
  - BBB §1, the Baranov–Belov–Borichev–Yakubovich survey (arXiv:1212.6014), Baranov's survey in the EMS Newsletter (2017) and Semenov v4 treat only non-integer frequencies with weight 1 or A₂.
  - The classical constructions of Hamburger, Markus, Nikolski and Dovbysh–Nikolski–Sudakov are abstract.
  - The operator-algebra M-basis examples (Larson–Wogen 1990, Azoff–Shehada 1993, Katavolos–Lambrou–Papadakis 1993, Lambrou–Longstaff 1994) are "staircase" M-bases of ℓ², not integer exponentials in L²(w).
- **Prediction theory.** Miamee, Period. Math. Hungar. 26 (1993), 115–124, explicitly calls conditions on μ for {e^{inθ}} to be a strong M-basis of L^p(dμ) "an important open question", with partial results. The zbMATH review (Zbl 0844.60019) describes only a description of the annihilator. The 9 works citing Miamee (OpenAlex) concern prediction errors and duality, and none gives such a weight. This is directly relevant prior literature, hence R1.
- **Residual risk.** The table of contents of Nikolski's book, including its exercises, shows no hereditary-completeness topic, but I could not see the full text. The paper's residual-risk sentence covers this honestly.

### Other new text (no errors)

- **Theorem 5.1.** The new L^p claim holds, since S(φ^p) ≤ S(φ) because 0 ≤ φ ≤ 1, and the bound is applied to \|f\|^p.
- **Theorem 4.1.** The rename from j to l is consistent.
- **Remark 5.2 and the cross-reference "Theorem A is Theorem 3.1(a)–(c)":** both correct.
- **"Strong M-basis".** The definition matches [LL], since hereditary completeness forces the biorthogonal system to be total.
- **Kolmogorov attribution:** correct, and consistent with Lemma 6.2.
- **New and updated references:**
  - [Ko] is verified: Zbl 0063.03291, Bull. Mosk. Gos. Univ. Mat. 2, no. 6, 1–40 (1941).
  - [LL] is verified: Crossref, J. Approx. Theory 79(2), 243–259 (1994).
  - [PRY] is v1 (14 Aug 2026, the only version), and [Se] is v4 (29 Sep 2026); both confirmed with the arXiv API.

### Compilation

- I copied `main.tex` to `/tmp/audit2_rev` and ran `latexmk -pdf`. Exit status 0, 13 pages.
- `main.log` has no warnings, no undefined references and no over- or underfull boxes.
- `pdftotext` output is identical to the shipped `main.pdf`.
- Metadata: Author "Paata Ivanisvili", Creator and Producer empty.
- Company names appear only in the final acknowledgment line, verbatim.

---

## Re-review, round 2

Files checked: `main.tex` (md5 `7f56c11f…`, 661 lines), `main.pdf` (13 pages) and `REVISIONS.md` §H. I compared `main.tex` with my kept copy of the version from the previous re-review (md5 `bc6086a8…`). The diff shows exactly the five passages and two bibliography entries listed in §H, and nothing else changed. I did not read `AUDIT_paper_1.md` or `targets/`.

### FINAL VERDICT: PASS

Every change is applied correctly, the two new references are accurate, the compile is clean, and no new error was introduced. Nothing further is required.

### The changes

- **R1 (Miamee sentence, required last round).**
  - Applied verbatim at the end of the second paragraph of §1.1.
  - All four cross-references resolve: Section 6, Lemma 6.2, Theorem 6.4, Remark 6.5.
  - The gloss "strong M-basis (that is, are hereditarily complete)" agrees with the definition at the start of Section 6.
- **R2 (Remark 6.6, optional).** Applied verbatim. It matches the proof of Theorem 6.3, which puts f = h and g = hw (line 417). With p = w^{1/2}h this gives f = w^{−1/2}p = pψ and g = w^{1/2}p = pφ, the reverse of the roles in Remark 6.6.
- **Abstract credit to PRY.** The new parenthesis reads "(one direction also follows from a characterization of woven completeness due to Pai, Rocha and Yu)". This is correct. The direction meant is "identity ⇒ hereditary completeness", which follows from [PRY, Theorem 3.7] via h ↦ w^{1/2}h, as I checked last round. The parenthesis agrees with the sentence after Theorem C and with §1.1.
- **"see also [BBB2, Section 1.6]. None of these constructions is a system of integer exponentials in a weighted space."** Both parts are accurate.
  - **The section number.** I used arXiv:1309.6915v2, revised 3 Feb 2015, the last revision before GAFA publication on 13 Mar 2015. Its §1.6 is "Strong M-bases in the general setting". It covers Markus (1970); Nikolski, Dovbysh and Sudakov; and Larson–Wogen, Azoff–Shehada and Katavolos–Lambrou–Papadakis, whose systems are tridiagonal matrices applied to the standard basis of ℓ².
  - **BBB §1.** It adds Hamburger's operator, Nikolski (1969), and exponentials e^{iλt} with non-integer frequencies in unweighted L²(−a,a).
  - **Full texts checked.** I read Dovbysh–Nikolski, Zap. Nauchn. Sem. LOMI 65 (1976), 183–188. Its two methods are an abstract projection theorem and block-matrix deformations of an orthonormal basis. I also read Dovbysh–Nikolski–Sudakov, Zap. Nauchn. Sem. LOMI 73 (1977), 52–69, which works with pairs of subspaces and uniform minimality. Neither involves exponentials.
- **"the main results of this note are new".** Accurate, and properly hedged: the PRY exception remains, and standard facts are not claimed as new.

### New bibliography entries

- **[Mi]** A. G. Miamee, *On basicity of exponentials in L^p(dμ) and general prediction problems*, Period. Math. Hungar. 26 (1993), no. 2, 115–124. Verified with Crossref (DOI 10.1007/BF01876313) and zbMATH (Zbl 0844.60019).
- **[BBB2]** A. Baranov, Yu. Belov and A. Borichev, *Spectral synthesis in de Branges spaces*, Geom. Funct. Anal. 25 (2015), no. 2, 417–452. Verified with Crossref (DOI 10.1007/s00039-015-0322-y).
- Both entries are in alphabetical order. The label [BBB2] is no wider than the declared widest label HMW, so the list alignment is unchanged.

### Compilation

- I copied `main.tex` to `/tmp/audit2_rev2` and ran `latexmk -pdf`. Exit status 0, 13 pages.
- `main.log` has no warnings, no undefined references or citations, and no over- or underfull boxes.
- `pdftotext` output is identical to the shipped `main.pdf`, and every new passage typesets correctly.
- Metadata: Author "Paata Ivanisvili", Creator and Producer empty.
- Company names appear only in the final acknowledgment line, verbatim.

---

## Re-review, round 3

Files checked: `main.tex` (md5 `bb66b732…`, 681 lines), `main.pdf` (md5 `6d630cc4…`, 14 pages) and `REVISIONS.md` §I. I compared `main.tex` with my copy of the round-2 version (md5 `7f56c11f…`). The diff has nine hunks:

- the abstract (line 57);
- the novelty paragraph (line 122);
- §1.1, where the Miamee sentence becomes its own paragraph, gains the M-basis gloss, and is followed by the new prediction-theory text (lines 124–126);
- the new Remark 6.7 (lines 455–458);
- a new sentence after the proof of Lemma 7.1 (lines 476–477);
- the four new bibliography entries [CMP], [FK], [MiP] and [Ur].

Nothing else changed. I did not read `AUDIT_paper_1.md` or anything under `targets/`, including the check file mentioned in the request. The sources I read are listed with the items below.

### FINAL VERDICT: PASS WITH MINOR REVISIONS

Remark 6.7 is correct, and it does refute the case p = 2 of [CMP, Theorem 1] as stated there. The new statements about Urbanik, Frank–Klotz and Miamee–Pourahmadi are accurate, the four new bibliography entries are correct, and the compile is clean. Two small changes are required, one about credit and one about citation locators; neither affects the mathematics.

### Required changes (exact wording)

**R1. Credit Urbanik's duality theorems in Remark 6.7.**

- **What Urbanik proved.** Write C₀ = ℤ∖{0}, Q* = C₀∖Q, and let X* be the dual sequence.
  - Urbanik [Ur, Theorem 3.2] proves σ(X,Q)σ(X*,Q*) ≥ 1 for every Q ⊂ C₀.
  - [Ur, Theorem 3.1] proves equality when Q ∈ Λ(X).
- **Why this is the remark's statement.** For an admissible weight w, the dual X* has spectral density 1/w with respect to the same normalized measure, since X*_m corresponds to e_m/w. So these two theorems are exactly:
  - the inequality σ(w,S)σ(1/w,Sᶜ) ≥ 1 derived in Remark 6.7;
  - the identity of [CMP, Theorem 1] under the extra hypothesis E_S(w) = L²_S(w).
- **The gap.** The remark derives both without attribution, although [Ur] is already in the bibliography. The new content of the remark is precisely that Urbanik's hypothesis cannot be dropped.
- **Change.** After "with equality if and only if $\hat h(0)=0$ for every $h\in\mathcal N$." insert:

  > Urbanik proved this inequality \cite[Theorem~3.2]{Ur}, and equality when $E_S(w)=L^2_S(w)$ \cite[Theorem~3.1]{Ur}; the example below shows that this hypothesis cannot be dropped.

**R2. Say which version of [FK] the numbers refer to.**

- **What is cited.** The paper cites [FK, Section 3] (three times) and [FK, Lemma 3.8, Theorem 3.9, Corollary 3.10 and Theorem 3.11]. It also cites Lemma 3.8 and Theorem 3.9 after Lemma 7.1.
- **What I checked.** All of these match arXiv:math/0106056v1, the only arXiv version (8 June 2001, journal reference Math. Nachr. 244 (2002), 64–77). The published version is behind a paywall, and I could not open it.
- **Why the numbering may differ.** Klotz and Riedel, Colloq. Math. 92 (2002), no. 2, 225–228 (received 1 October 2001), list FK as "submitted to Math. Nachr.". They cite its duality theorem as "Theorem 2.2 of [2]", but in the arXiv version it is Theorem 3.2.
- **Change.** Unless the author checks the numbers against the journal version, replace the [FK] entry by:

  > M.~Frank and L.~Klotz, \emph{A duality method in prediction theory of multivariate stationary sequences}, Math. Nachr. \textbf{244} (2002), no.~1, 64--77; arXiv:math/0106056. Section and result numbers refer to the arXiv version.

  This also adds the issue number, which is 1 according to Crossref.

### Optional suggestions

**O1. Cheng (1992) is refuted by the same example.**

- **Why it matters.** In the passage that the paper cites, Frank and Klotz flag the same unproved equality in two places: [CMP, Theorem 1], and R. Cheng, *On the prediction error for two-parameter stationary random fields*, Bull. Austral. Math. Soc. 46 (1992), no. 1, 167–175 (Crossref DOI 10.1017/S0004972700011771), Theorem 4.1.
- **What Cheng asserts.** I read Cheng's paper. Theorem 4.1 asserts ε(U, w dσ₂) = ε(U⁻¹, w⁻¹ dσ₂)⁻¹ for every U ⊂ ℤ²∖{(0,0)}, whenever w and w⁻¹ are integrable on 𝕋².
  - Here U⁻¹ is the complement of U in ℤ²∖{(0,0)}.
  - ε is the distance from 1 to the span of the exponentials indexed by the set.
  - The proof states without justification that "G^⊥ is spanned by M₀(U⁻¹)".
- **Why it fails.** Take W(s,t) = w₁(s) and U = S×{0}.
  - Then ε(U,W) = σ(w₁,S).
  - Expand a polynomial with spectrum in U⁻¹ = (Sᶜ×{0}) ∪ (ℤ×(ℤ∖{0})) in powers of e^{it}. Orthogonality in t shows that ε(U⁻¹, W⁻¹) = σ(1/w₁, Sᶜ).
  - So Cheng's Theorem 4.1 also fails, for S = (A⋆−k)∖{0}.
- **Possible addition** at the end of Remark 6.7, with a new bibliography entry [Ch]:

  > The same equality is used without proof in the two-parameter analogue \cite[Theorem~4.1]{Ch}, as Frank and Klotz also note, and that theorem fails as well: for $W(s,t)=w_1(s)$ on $\T^2$ and $U=S\times\{0\}$, both sides of its identity reduce to the one-variable quantities above.

**O2. Later literature quotes the identity without restriction.**

- **Kasahara, Pourahmadi and Inoue.** I read the arXiv version (arXiv:0708.3895, §1). It calls σ²(f,S)·σ²(f⁻¹,Sᶜ) = 1, "where Sᶜ is the complement of S in ℤ∖{0} and f⁻¹ ∈ L¹", "a fundamental duality principle (Cheng et al. (1998), Urbanik (2000))". It places no restriction on S.
  - The paper was published under a different title in Statist. Probab. Lett. 79 (2009), no. 14, 1637–1646. I did not check that version.
  - A sentence noting that Remark 6.7 also bears on such general statements would help readers from prediction theory.
- **Pourahmadi, Inoue and Kasahara.** By contrast, Proc. Amer. Math. Soc. 135 (2007), 1233–1239, eq. (2.4), states the identity only for finite modifications of the half-line. There it holds by Urbanik's results, so that paper is unaffected.

**O3. Klotz–Riedel.** Klotz and Riedel [Colloq. Math. 92 (2002), Theorem 3.6] extend Urbanik's inequality and equality to multivariate sequences. They could be cited together with R1 ("see also [KR, Theorem 3.6]").

### Remark 6.7, line by line

I compared each step with the statement and proof of [CMP, Theorem 1], taken from the published PDF.

- **Notation and statement.**
  - CMP define σ_p(w,S) as the distance in L^p(w) from 1 to the span of {e_n}_{n∈S}, for S ⊂ ℤ∖{0} and normalized Lebesgue measure. They set Sᶜ = (ℤ∖{0})∖S and s = −1/(p−1).
  - Their Theorem 1 states σ_p(w,S) = σ_q(w^s,Sᶜ)⁻¹, assuming w^s is integrable and one side is positive.
  - For p = 2 we have s = −1 and q = 2, so the hypotheses are exactly "w admissible". The identity is then the remark's σ(w,S)σ(1/w,Sᶜ) = 1, including the proviso.
- **σ(w,S) = ‖P_{E_A(w)}(1/w)‖⁻¹ ≥ ‖1/w‖_{L¹}^{−1/2}.**
  - E_S(w) + ℂ is closed and contains every polynomial with spectrum in A, so it equals E_A(w).
  - By Lemma 6.2, ĥ(0) = ⟨h,1/w⟩_w is continuous, and it vanishes on E_S(w).
  - The distance from 1 to E_S(w) is the minimal norm in the affine hyperplane {ĥ(0) = 1} of E_A(w). This equals the reciprocal of the norm of the functional on E_A(w), which is ‖P_{E_A}(1/w)‖.
  - Finally, ‖P_{E_A}(1/w)‖ ≤ ‖1/w‖_{L²(w)} = ‖1/w‖_{L¹}^{1/2}.
- **σ(1/w,Sᶜ) = ‖P_{L²_A(w)}(1/w)‖ ≥ ‖w‖_{L¹}^{−1/2}.**
  - The map g ↦ g/w is unitary from L²(1/w) onto L²(w), and sends 1 to 1/w.
  - Since Sᶜ = ℤ∖A, the orthogonal complement in L²(w) of span{e_n/w}_{n∉A} is {h : ĥ(n) = 0 for n ∉ A} = L²_A(w).
  - The lower bound uses 1 ∈ L²_A(w), ⟨1/w,1⟩_w = 1 and ‖1‖_{L²(w)} = ‖w‖_{L¹}^{1/2}.
  - So both factors are positive, and the proviso of CMP is automatic for p = 2.
- **The product, and when equality holds.** Write 𝒩 = L²_A(w) ⊖ E_A(w).
  - Then σ(1/w,Sᶜ)² = σ(w,S)⁻² + ‖P_𝒩(1/w)‖².
  - So the product is at least 1, with equality if and only if ĥ(0) = ⟨h,1/w⟩_w = 0 for every h ∈ 𝒩.
- **The counterexample.**
  - Theorem 6.4(a) gives h ≠ 0 in L²_{A⋆}(w₁) ⊖ E_{A⋆}(w₁). Since h ∈ L¹, some ĥ(k) ≠ 0, and k ∈ A⋆ because spec h ⊂ A⋆; hence 0 ∈ A⋆−k.
  - Multiplication by e_{−k} is unitary on L²(w₁). It maps E_{A⋆} onto E_{A⋆−k} and L²_{A⋆} onto L²_{A⋆−k}, so e_{−k}h lies in the corresponding 𝒩, with coefficient ĥ(k) ≠ 0 at 0.
  - So the identity fails for w₁ and S = (A⋆−k)∖{0}.
- **The equivalence with Nazarov's question.**
  - If the identity holds for all S, then the shift argument gives 𝒩 = {0} for every A, so the exponentials are hereditarily complete by Lemma 6.1.
  - Conversely, hereditary completeness gives 𝒩 = {0} for every A.
  - With Theorem 6.3, the case p = 2 of [CMP, Theorem 1] is therefore equivalent to a positive answer to Nazarov's question.
- **The gap in CMP's proof.** CMP's proof identifies the annihilator with the closed span of {e_n}_{n∈Sᶜ} in L^q(w^s) without proof. Frank and Klotz (arXiv version, §3) write that in "the proofs of [C, Thm. 4.1] and of [CMiP, Thm. 1] the equality … seems to be used in a rather general situation, but without any explanation how to prove it". For q = 1, their equality M̃(Sᶜ) = M(S⁰)^d is E_{Sᶜ}(1/w) = L²_{Sᶜ}(1/w), so the remark's last sentence is accurate.

### New literature statements (§1.1, abstract, after Lemma 7.1)

- **Urbanik.** I read Urbanik, Colloq. Math. 86 (2000), from the published PDF.
  - **Λ(X).** Λ(X) is the family of Q with [X,Q] = [X*,Qᶜ]^⊥. For X in the class K₀, which corresponds to admissible spectral densities w, [X,Q] corresponds to E_Q(w) and [X*,Qᶜ]^⊥ to L²_Q(w). So "A ∈ Λ(X)" is exactly E_A(w) = L²_A(w).
  - **Propositions 2.4–2.7.** These give, respectively: invariance under finite modifications, passage to the complement for the dual, the half-lines A_n and B_n, and finite and cofinite sets, all for X ∈ K₀. This matches the paper's sentence.
- **Frank and Klotz.** I read the arXiv source of Frank–Klotz.
  - **ℤ-exactness.** For all q and all W with W and W⁻¹ integrable, the definition requires M̃(ℤ∖S) = M(S)^d. For q = 1 this is E_{ℤ∖S}(1/w) = L²_{ℤ∖S}(1/w), which is equivalent to E_S(w) = L²_S(w) by the duality g ↦ g/w. So "the corresponding identity" is accurate.
  - **The cited results.** Lemma 3.8 covers complements, Theorem 3.9 finite modifications, Corollary 3.10 finite and cofinite sets, and Theorem 3.11 shows that ℕ is ℤ-exact.
  - **The Miamee–Pourahmadi credit.** Before Theorem 3.11, FK write that a version of it "was given in [MiP, Lemma 3.6]". So "as Frank and Klotz note" is accurate.
  - **The quotation.** "seems to be a difficult problem, in general" is verbatim.
- **Finite unions of intervals.** A finite union of intervals in ℤ is finite, cofinite, or a finite modification of a half-line. So Urbanik's propositions together with Theorem 6.3 do give 𝒫(A) for all such A, and in particular Corollary 7.4(a). The abstract's parenthesis and the sentence after Lemma 7.1 are accurate: Lemma 7.1(i) and (iv) correspond to [FK, Lemma 3.8 and Theorem 3.9] through Theorem 6.3.
- **Periodic sets.** Neither Urbanik nor FK treat periodic sets or subgroups. Their duality theorems (FK 3.2, 3.6 and 3.7; Urbanik 3.1–3.3) are distance formulas, not exactness results. So "Theorem D apart from the case of finite unions of intervals" is a fair novelty claim.
- **Miamee–Pourahmadi (1988).** I could read only the abstract. It describes the main theorem as a duality between M ⊂ L^p(W) and "a subspace N (related to M)" of L^q(W^s). This fits FK's description of MiP's investigations as "careful" (as opposed to CMP and Cheng). The paper makes no claim about [MiP, Theorem 3.1].
- **M-basis wording.**
  - "M-basis (a complete and minimal system whose biorthogonal system is complete)" is the standard definition.
  - "(for p = 2: hereditarily complete)" for strong M-bases agrees with Section 6.

### Novelty statement

- **Search.** Beyond the cited sources, I read:
  - Klotz–Riedel (2002);
  - Pourahmadi–Inoue–Kasahara (2007);
  - Kasahara–Pourahmadi–Inoue (arXiv:0708.3895);
  - Klotz–Mädler, *Duality results for a general trigonometric approximation problem* (arXiv:1711.07708).
- **Result.** None of them exhibits a weight and a set for which E_A(w) ≠ L²_A(w). None notes that [CMP, Theorem 1] or Cheng's Theorem 4.1 is false; FK only call the general question difficult.
- **Conclusion.** The claim that the refutation of the case p = 2 of [CMP, Theorem 1] is a new consequence is accurate. The rest of the novelty paragraph remains accurate and hedged.

### New bibliography entries (checked against Crossref)

- **[CMP]** *Some extremal problems in L^p(w)*, Proc. Amer. Math. Soc. 126 (1998), no. 8, 2333–2340. DOI 10.1090/S0002-9939-98-04275-0. Correct.
- **[FK]** Math. Nachr. 244 (2002), 64–77. DOI 10.1002/1522-2616(200210)244:1<64::AID-MANA64>3.0.CO;2-P. Correct, but the issue number (no. 1) is missing; see R2.
- **[MiP]** J. London Math. Soc. (2) 38 (1988), no. 1, 133–145. DOI 10.1112/jlms/s2-38.1.133. Correct. "Szegő" is the correct spelling; Crossref has "Szegö".
- **[Ur]** Colloq. Math. 86 (2000), no. 2, 153–162. DOI 10.4064/cm-86-2-153-162. Correct.
- **Ordering.** All four entries are in alphabetical order.

### Compilation

- I copied `main.tex` to `/tmp/audit2_rev3` and ran `latexmk -pdf`. Exit status 0, two passes, 14 pages.
- `main.log` has no warnings, no undefined references or citations, and no over- or underfull boxes.
- `pdftotext` output is identical to the shipped `main.pdf`. The new passages (abstract, §1.1, Remark 6.7, the sentence after Lemma 7.1, bibliography) typeset correctly, with no "??".
- Metadata: Author "Paata Ivanisvili", Creator and Producer empty.
- Company names appear only in the final acknowledgment line (line 622), verbatim.

---

## Re-review, round 4

Files checked: `main.tex` (md5 `0744f01b…`, 681 lines) and `main.pdf` (md5 `7fc12c13…`, 14 pages). I compared `main.tex` with my round-3 copy (md5 `bb66b732…`). Exactly four lines changed, and nothing else:

- line 7: `pdfauthor={Curated by Paata Ivanisvili}`;
- line 51: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`;
- line 456: the R1 sentence in Remark 6.7;
- line 639: the R2 version of the [FK] entry.

I did not read `AUDIT_paper_1.md` or anything under `targets/`.

### FINAL VERDICT: PASS

Both required changes from round 3 are applied verbatim, in the right places, and introduce no error. The new author line is applied consistently. Nothing further is required.

### The changes

- **R1 (Remark 6.7).** The sentence "Urbanik proved this inequality [Ur, Theorem 3.2], and equality when E_S(w) = L²_S(w) [Ur, Theorem 3.1]; the example below shows that this hypothesis cannot be dropped." is inserted verbatim.
  - It comes directly after "with equality if and only if ĥ(0) = 0 for every h ∈ 𝒩" and directly before the example ("Now let 0 ≠ h ∈ …"), so "the example below" refers correctly.
  - The attributions are the ones I checked in round 3. Urbanik's Theorem 3.2 is the inequality σ(X,Q)σ(X*,Q*) ≥ 1 for all Q ⊂ ℤ∖{0}. His Theorem 3.1 is the equality for Q ∈ Λ(X), which for an admissible weight means E_S(w) = L²_S(w).
  - The rest of the remark is unchanged.
- **R2 ([FK]).** The entry now ends, verbatim, "Math. Nachr. 244 (2002), no. 1, 64–77; arXiv:math/0106056. Section and result numbers refer to the arXiv version."
  - The identifier is correct: arXiv:math/0106056v1 is the only version, and its journal reference is Math. Nachr. 244 (2002), 64–77.
  - Every [FK] locator in the paper matches that version, as checked in round 3. The issue number agrees with Crossref.
- **Author line.** This change was made on the owner's instruction and is not a content change.
  - With the installed amsart (v2.20.6) and LaTeX kernel (2023-11-01), `\NoCaseChange` suppresses amsart's uppercasing. The title block and every even-page running head therefore read exactly "Curated by Paata Ivanisvili", and the PDF Author field is the same.
  - The name occurs nowhere else in the source.
  - The even-page running head is now in mixed case, next to the uppercase title on odd pages. This follows from the requested exact wording and is not an error.
  - This wording replaces the author rule of my original brief ('author "Paata Ivanisvili" only'); I checked the paper against the new wording.

### Compilation

- I copied `main.tex` to `/tmp/audit2_rev4` and ran `latexmk -pdf`. Exit status 0, two passes, 14 pages.
- `main.log` has no warnings, no undefined references or citations, and no over- or underfull boxes. The output contains no "??".
- `pdftotext` output is identical to the shipped `main.pdf`. The R1 sentence and the [FK] entry typeset correctly.
- Metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Company names appear only in the final acknowledgment line (line 622), verbatim.
