# AUDIT_paper_1 — referee report on `paper/nazarov-q11/main.tex`

**Paper:** "Parseval's identity for functions with disjoint spectra fails: an answer to a question of F. Nazarov" (Paata Ivanisvili; 12 pp.)
**Audited version:** `main.tex` md5 `98b40ced3acbb5794fbfdf36832b3646` (640 lines), `main.pdf` md5 `fa0dd86a3ff2fd09482048e414fd5b2e`, repository HEAD `9ccb3df`.
**Auditor:** paper auditor #1. `AUDIT_paper_2.md` was not read. No git write command was run; this file is the only file written in the repository (scratch work lives in `/tmp/audit1_nq11/`).

---

## VERDICT: PASS WITH MINOR REVISIONS

I found no mathematical error. Every statement and every proof line was checked by hand, and the explicit formulas were also checked numerically to 25–40 digits (Section 3.9). The question is quoted verbatim with a working archived URL, the novelty statement is honest, all ten references are accurate, the writing rules are met, and the paper compiles cleanly. The items below are editorial. None affects correctness, and the paper would be acceptable even without them.

**Minor revisions (requested):**

- **M1 (Remark 3.2, line 223).** "In any counterexample to (1.1)" is ill-formed, because (1.1) is a list of hypotheses rather than a statement. Write "In any pair satisfying (1.1) with ∫ f ḡ dm ≠ 0". In the same remark, "f, g ∉ L² … in accordance with Theorem 4.3" should say what Theorem 4.3(i) actually gives: f and g cannot *both* lie in L². That each of them separately fails to be in L² is a fact about this particular pair, not a consequence of Theorem 4.3.
- **M2 (Theorem 4.1, lines 292 and 301–316).** The letter j means the coefficient index in (a) (f̂(Nj), f̂(s−N(j+1))) and the translate index t_j in the proof. The letter k is already taken (k = N−1−s), so rename one of them, for example f̂(Nl) in (a).
- **M3 (cross-reference).** Theorems B, C and D each have a sentence in the body naming where they are proved (lines 356, 433, 573). Theorem A does not. Add "Theorem A is Theorem 3.1(a)–(c)" after Theorem 3.1. They define the same pair and make the same claims; Theorem 3.1(b) additionally lists the coefficients.

**Optional suggestions:**

- **O1.** Give arXiv version numbers for [PRY] and [Se], since the paper cites internal numbering (PRY Proposition 3.4 and Remark 3.8; Semenov Question 1). I checked these numbers against the currently posted versions and they match.
- **O2.** The converse in Lemma 6.2 (minimality of {e_n} in L²(w) implies 1/w ∈ L¹) is Kolmogorov's classical minimality criterion for stationary sequences (1941); a one-line attribution would help. It would also help to mention that "hereditarily complete exact system" is called a *strong Markushevich basis* in the Banach-space literature. Adding the synonym (and perhaps the keyword) makes the paper easier to find and makes the literature check easier to reproduce.
- **O3.** Theorem 5.1 could record that F, G ∈ L^p(ℝ) for every p < 2. This follows from the same periodization bound applied to |f|^p and φ^p, and mirrors Theorem A.
- **O4.** Remark 6.6 could say outright that Theorem 6.4(a) contradicts the assertion of [PRY, Remark 3.8] as posted in arXiv:2608.14393. That remark extends their L^∞ Proposition 3.4 to L² generators with f ḡ > 0. Given how garbled the remark is, the current "compare" is acceptable.
- **O5.** Section 1.1 could add a half-sentence noting the following. Theorem 6.3 is elementary, so any previously known example of {e_n} failing to be hereditarily complete in some admissible L²(w) would already be a counterexample to Nazarov's question in disguise. The residual risk from [Kaz] and [Ni] therefore bears, in principle, on the answer itself and not only on Section 6. The existing sentence "we cannot rule out that some of them are known in some form" already covers this, so this is optional.

---

## 1. Compilation (request item 6)

- Procedure: `cp -r /workspace/paper/nazarov-q11 /tmp/audit1_nq11/`, delete the copied `main.pdf`, then `latexmk -pdf -interaction=nonstopmode main.tex` (Latexmk 4.83, pdfTeX 1.40.25, TeX Live 2023).
- Exit code 0; 12 pages, US letter.
- `main.log` contains no warnings, no undefined or multiply defined references or citations, no overfull or underfull boxes, and no errors. The only line matching "warning" is the load line of the `infwarerr` package.
- PDF metadata: Title correct, Author "Paata Ivanisvili", Creator, Producer, Subject and Keywords empty.
- The freshly built PDF differs from the committed `main.pdf` in only 66 bytes (creation date and document ID), so the committed PDF is current.
- `pdftotext` output was read in full. The text renders correctly, all cross-references resolve, and the bibliography URL is printed correctly. The PDF link annotation points to `https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html`.

## 2. Nazarov's question: verbatim quote and archived URL (request item 2)

- The quoted text (lines 64–67) matches problem 11 of the archived page exactly, letter for letter, once the page's `<b>` tags are removed. The title "Product of two integrable functions with disjoint spectra" also matches. Sources checked:
  - `data/pdf/W001/unsolvedbody_20080828.html`, lines 180–186. The 2006, 2008 and 2010 captures are byte-identical (md5 `c2c34084…`).
  - Block W001-Q11 in `catalog/papers/W001.md`.
  - The live archived URL, fetched again during this audit. It resolves and contains the identical problem 11 text.
- [Naz] gives the 28 August 2008 capture, labels the page "(undated)" and "Problem 11", and attributes it to the UW–Madison mathematics department page. All of this is correct.

## 3. Line-by-line mathematics (request item 1)

### 3.1 Preliminaries (Section 2)

- **Principal branch (line 131).** (1+ζ)^c = exp(c Log(1+ζ)) for |ζ| ≤ 1, ζ ≠ −1. Since Re(1+ζ) > 0, the multiplicativity in c and the conjugation rule hold. This addresses earlier fix F-1, and Theorem A repeats "with the principal branch".
- **(H1)–(H3).** These are standard facts from Duren. (H3), the Smirnov step, is correctly reduced to two facts: H^{1/2} ⊂ N⁺, and N⁺ ∩ L^p ⊂ H^p (Duren, Theorem 2.11).
- **Lemma 2.1.** The identity |1+z|² = (1−ρ)² + 4ρ cos²(θ/2) gives the integrable majorant 2 + |cos(θ/2)|^{−β}. Dominated convergence then yields the coefficients and membership in H¹. The coefficients binom(−β, k) are nonzero, and h_β ∈ L^p iff pβ < 1.
- **Lemma 2.2.** Ĥ(Nk) = e^{ikc} ĥ(k), and Ĥ(n) = 0 when N ∤ n.
- **Lemma 2.3.** Parts (i)–(iii) are correct, including the identity T_j = Σ_ρ f_{ρ+j} ḡ_ρ obtained by averaging against ω^{−jk}.

### 3.2 Theorem 3.1 (= Theorem A)

- The key identity e^{it}Φ² = 1/(2 cos t) gives e^{−it}Φ̄ = sgn(cos t)Φ. Hence f = (1+σ)Φ, g = (e^{it} + σe^{−it})Φ and f ḡ = 1 + σ, where σ = sgn(cos t), so ∫ f ḡ dm = 1.
- Coefficients. The functions e^{−it}Φ̄, e^{it}Φ and e^{−2it}Φ̄ have coefficients Φ̂(−n−1), Φ̂(n−1) and Φ̂(−n−2), because the c_k are real. This gives spec f = A★ and spec g = ℤ ∖ A★, since all c_k ≠ 0.
- f, g ∈ L^p for every p < 2. Neither is in L², because of the singularity |cos t|^{−1/2}.
- Part (d) is correct, including the factor i in Φ on (π/2, 3π/2), where τ = t − π.

### 3.3 Corollary 3.3, Proposition 3.4 and Remark 3.5

- **Corollary 3.3.** The coefficients sit at ±(4k+1) and ±(4k+3), real and even. On {cos 2t > 0} the phase is e^{i(t−τ/2)} = (−1)^l = sgn(cos t). This was recommendation R1 of the hostile audit and is now included.
- **Proposition 3.4.**
  - ψ(θ) = h_{1/2}(2θ+π), and β_k = (−1)^k c_k = binom(2k, k)·4^{−k} > 0.
  - The spectra are A★ and {1, 5, 9, …} ∪ {−2, −6, …}.
  - ab = 1/(1−ζ) and a b̄ = i(1+ζ)|ψ|². Therefore f ḡ = 2Re(ζ/(1−ζ)) + 2Re(2i cos t |ψ|²) = −1 + 0.
- **Remark 3.5.**
  - u_r = 2Re(w/(1+w)) = 1 − P_{r²}(2t−π), checked algebraically and numerically.
  - |re^{−it} + r³e^{it}| = r|1+w|, so |v_r| = r exactly.
  - In the weak limit f_r ḡ_r dm → f ḡ dm − ½(δ_{π/2} + δ_{−π/2}), a mass of −1 escapes, −½ at each of the points ±π/2. This is consistent with ∫ f ḡ dm = 1 while ∫ f_r ḡ_r dm = 0.

### 3.4 Section 4: constant products and the Lebesgue scale

- **Theorem 4.1.** This is the harder construction. Every step checks:
  - The conjugated translates are conj(f(t_j)) = x + ω^{−sj}y.
  - x^N = ζ^k(1+ζ)^{−k} and (−y)^N = −ζ^{N−s}(1+ζ)^{−k}, using (−1)^N λ^N = −1. Then D = ζ^k(1+ζ)^{1−k}.
  - The product of the conj(f(t_j)) equals D, because gcd(s, N) = 1.
  - The finite geometric identity gives the polyphase components g_ρ = x^{N−1−m}(−y)^m / D, with |g_ρ| = |1+ζ|^{α−1}. Therefore g ∈ L^q for every q < 1/(1−α).
  - conj(g_0) = ζ(1+ζ)^{α−1} = e^{iNt}h_{1−α}(Nt), so spec g_0 ⊂ Nℤ_{<0}.
  - g_s = (−1)^{N−1}λ^{N−1}e^{ist}h_{1−α}(Nt), so spec g_s ⊂ s + Nℤ_{≥0}.
  - Hence spec g ∩ A_{N,s} = ∅.
  - Numerically checked for 38 triples (N, s, λ): two admissible values of λ for each of the 19 admissible pairs (N, s) with N ≤ 9. This includes even N, where necessarily λ ≠ 1.
- **Example 4.2.** The three terms of g have the stated spectra, and f̄g = 2Re(ζ/(1+ζ)) = 1.
- **Theorem 4.3 (= Theorem B).** The threshold is stated in the correct direction, which addresses fix F-2.
  - (i): Fejér means, with the case p = ∞ handled by swapping roles (σ_n g → g in L¹).
  - (ii): J = (1 − 1/q, 1/p) is a nonempty open subset of (0, 1). Choose a prime N with N|J| > 2. Two consecutive integers j, j+1 in NJ ⊂ (0, N) force 1 ≤ j ≤ N − 2. Then s = N − 1 − j satisfies gcd(s, N) = 1 and α = j/N ∈ J.
  - The remark that Proposition 3.4 with −g also realizes (ii) for p, q < 2 is correct.

### 3.5 Section 5: the real line

- φ̂(ξ) = 8π(1 − 4|ξ|)_+. I verified this analytically via sin²(x/8) = (1 − cos(x/4))/2 and ∫(1 − cos ax)/x² dx = π|a|, and numerically to 20 digits.
- The bounds 0 ≤ φ ≤ min(1, 64/x²) and S(φ) < ∞ hold, as does the periodization inequality ∫_ℝ |h|ψ ≤ 2π S(ψ)‖h‖_{L¹(𝕋)}.
- (σ_n f)φ → F in L¹(ℝ), so the Fourier transforms converge uniformly, and this gives the support inclusions. The two supports are at distance ≥ ½, and ∫ F Ḡ = ∫(1 + sgn cos x)φ² > 0.
- Remark 5.2 (inversion plus Fubini) is correct.

### 3.6 Section 6: hereditary completeness (Theorem C)

- **Lemma 6.1.** All three equivalences hold, and the orthogonal complement of the mixed system is M_J ⊖ X_J.
- **Lemma 6.2.**
  - Cauchy–Schwarz gives ‖h‖₁ ≤ ‖1/w‖₁^{1/2}‖h‖_{L²(w)}.
  - Completeness holds because w > 0 a.e. The biorthogonal system is e_n/w, and ⟨h, e_n/w⟩_w = ĥ(n).
  - Converse: a biorthogonal k satisfies k̄w ≡ 1, so ∫ 1/w = ‖k‖² < ∞. This is Kolmogorov's criterion (see O2).
- **Theorem 6.3.**
  - (⇒) Take f = h and g = hw. Then ĝ(n) = conj⟨e_n, h⟩_w = 0 on A, and ∫ f ḡ = ‖h‖² > 0. The conjugations are correct in the source.
  - (⇐) Take w = (1+|g|)/(1+|f|). The bounds |f|²w ≤ |f| + |fg| and |g|²/w ≤ |g| + |fg| make Λ(h) = ∫ h ḡ bounded on L²(w). Λ vanishes on E_A(w) and Λ(f) ≠ 0.
- **Theorem 6.4.**
  - (a) w₁ = |cos t|^{½ sgn cos t}. The integrability bookkeeping is correct, and Λ(f) = 1. Numerically, ∫|g|²/w₁ dm = 1.8756, so dist(f, E_{A★}(w₁)) ≥ 0.730 while ‖f‖_{L²(w₁)} = 1.292.
  - (b) w = |g| = 1/|f| is correct for both constant-product pairs.
- **Remark 6.5.** P₊h = ½(h + i h̃ + ĥ(0)), where h̃ is the conjugate function. The identity S_n = e_{−n}P₊(e_n·) − e_{n+1}P₊(e_{−n−1}·) holds, so S_n is uniformly bounded for A₂ weights [HMW], and E_A(w) = L²_A(w). w₁ ∉ A₂: both averages are of order ε^{−1/2}. The sentence "not a summation basis" (recommendation R2 of the hostile audit) is included, and the source [BBB, §1.1] supports it.
- **Remark 6.6.** The unitary map h ↦ w^{1/2}h sends the mixed system to {w^{1/2}e_n} ∪ {w^{−1/2}e_n}. With φ = w₁^{1/2} and ψ = w₁^{−1/2}, both lie in L², φψ̄ ≡ 1, and the woven system is not wovenly complete. This is correct.

### 3.7 Section 7: eventually periodic spectra (Theorem D)

- **Lemma 7.1, parts (i)–(v).** All correct. In (iv), ∫ f q̄, ∫ p ḡ and ∫ p q̄ are finite sums of terms f̂(n)·conj(ĝ(n)), each zero because spec f ∩ spec g = ∅. In (v), spec g_k ⊂ kℤ ∖ A′.
- **Definition 7.2.** Correct, including uniqueness of the end patterns.
- **(7.1)–(7.2).** I checked the source, because text extraction drops overlines. ρ + Nj ≥ 0 iff j ≥ 0 for 0 ≤ ρ ≤ N − 1.
  - Plus-only classes: F_ρ ∈ H¹ and conj(G_ρ) ∈ H¹₀.
  - Minus-only classes: conj(F_ρ) ∈ H¹₀ and G_ρ ∈ H¹.
  - 𝒯 = U* + conj(V*), with U(0) = V(0) = 0.
- **Theorem 7.3 and Corollary 7.4.** Correct; for N = 1 any two patterns are nested.
- **Remark 7.5.** F₀ = G₁ = h_{1/2}, conj(G₀) = conj(F₁) = ζh_{1/2}, and U = V = ζ/(1+ζ). This lies in H^p for p < 1 but not in H¹, and 𝒯 = 1. Correct.
- **Proposition 7.6.**
  - T_{s−r} = f_s ḡ_r and T_{r−s} = f_r ḡ_s, which uses that the residues 0, ±(s−r) are distinct.
  - The AM–GM bound for |U*V*|^{1/2} holds.
  - The elementary inequality |u| ≤ 2|u + v̄| + √2|uv|^{1/2} holds, applied with v = V*.
- **Lemma 7.7.** A_{N,u} ∩ uℤ = uA_{N,1}, then Lemma 7.1(v) applies.
- **Theorem 7.8 (clean cosets).**
  - N′ = N/d ≥ 2, u is a unit modulo N′, and du ≡ s − r (mod N).
  - dA_{N′,u} = Nℤ_{≥0} ∪ (du + Nℤ_{<0}), with 0 < du < N.
  - The modified set A″ and the passage to the complement in the type-both case are correct.
- **Corollary 7.9.**
  - (a): s − r has order 2, so C = {r, s}.
  - (b): for N = 2, the classes are 0 and 1.
  - (c): for N = 3, the third class is plus-only or minus-only, and the normalization to A_III is correct.
- **Remark 7.10.** C = {r, s} forces s − r ≡ 3k/2 (mod 3k), hence k is even and 3 | s − r, a contradiction.

### 3.8 Section 8 (open problems), abstract and introduction

- **Problem 1.** The Hardy-space data for A_III are right. So is the claim that the argument of Proposition 7.6 settles the question whenever |U*V*|^{1/2} ∈ L¹.
- **Problem 2.** The N = 4 example has classes plus-only, minus-only, neither and both, in that order. I checked that Theorem 7.8 fails to apply to it at every period 4k: d is odd, so by the Chinese remainder theorem C meets both a type-neither class and a type-both class. The paper says only "not covered by Theorem 7.8", which is accurate.
- **Abstract and introduction.** Every claim matches the body. This includes:
  - "on the Lebesgue scale the answer is complete";
  - "even for spectra at positive distance";
  - "first undecided case has period three";
  - the single-cut argument (f ḡ is in H^{1/2} and vanishes at 0, then Smirnov's theorem). This addresses fix F-3.

### 3.9 Independent numerical verification (mpmath; scripts in `/tmp/audit1_nq11/`)

| Claim | Max error |
|---|---|
| Thm 3.1(c): f ḡ = 1 + sgn cos t (300 random points) | 2e−37 |
| Thm 3.1(d): explicit forms on (−π/2, 3π/2) | 6e−39 |
| Cor 3.3: Im f₂, Im g₂; closed form of f₂; f₂g₂ = 1 + sgn cos 2t | ≤ 3e−38 |
| Prop 3.4: f ḡ = −1; ψ = h_{1/2}(2θ+π) | 2e−38 |
| Prop 3.4: spectra via quadrature of f̂(n), ĝ(n) for \|n\| ≤ 9; ∫ f ḡ = −1 | off-spectrum ≤ 6e−14 (quadrature error) |
| Rem 3.5: \|v_r\| = r; u_r = 1 − P_{r²}; f_r ḡ_r = u_r + v_r from the series | ≤ 5e−40 |
| Thm 4.1: conj(g₀), g_s and \|g_ρ\| closed forms (38 cases, N ≤ 9, including even N and λ ≠ 1) | 4e−32 |
| Ex 4.2: f̄g = 1 and g = 1/f̄ | 4e−36 |
| Thm 5.1: φ̂ = 8π(1−4\|ξ\|)₊ at 5 points | 3e−20 |

## 4. Classification claims stay within what was verified

- The paper asserts the full classification only for N = 2 (Corollary 7.9(b)), proved via Theorem 7.3 and Theorem 7.8.
- For N = 3 it states exactly what is proved: everything except the class of A_III, which is posed as Problem 1.
- The heuristic type classification in §9.1 of the constructor's notes (fix F-4 of the hostile audit) is not imported.
- No general-N claim exceeds Theorem 7.3, Theorem 7.8, Proposition 7.6 and Remark 7.10, and Problem 2 is posed as open.

## 5. Novelty and literature (request item 3)

The statement in Section 1.1 is honest. It says "as far as we can tell … new", adds that some constructions may be known in some form, and discloses partial access to two sources. I checked each cited claim against the source:

- **[BBB] (arXiv:1112.5551; Adv. Math. 235).** Every attribution is accurate:
  - Thm 1.1: the orthogonal complement of the mixed system has dimension ≤ 1.
  - Thm 1.2: the mixed system is complete when the biorthogonal part has D₊ > 0.
  - Thm 1.3: an exact system that is not hereditarily complete exists.
  - §1: history; Markus.
  - §1.1: "any nonhereditarily complete system … is not a summation basis".

  The contrast the paper draws is fair. BBB work with non-integer frequencies and weight 1 (Semenov: A₂ weights). Theorem C has integer frequencies, non-A₂ weights, and an incomplete mixed system whose biorthogonal part has density ½, so no analogue of BBB Theorem 1.2 can hold.
- **[Se] (arXiv:2503.18131).** The author, title, the weight class w ≍ (π−|t|)^α with 0 < α < 1, and Question 1 all match.
- **[Kaz].** zbMATH Zbl 0676.42029 gives Anal. Math. 13 (1987), no. 3, 173–197, an exact match. The paper's summary ({M(x)e^{inx}} with N consecutive frequencies removed, an Abel-summation basis characterized by an A_p-type condition) agrees with the zbMATH review. The paper discloses "seen only a review".
- **[Ni].** Chapter 4, "An Introduction to Weighted Fourier Analysis", contains §4.1.1 Minimal Sequences, §4.1.2 Bases and §4.6 Exponential Bases in L²(𝕋, μ), as the paper describes. Confirmed from the CUP front matter. The paper discloses "seen only its table of contents".
- **[PRY] (arXiv:2608.14393).**
  - Proposition 3.4: f, g ∈ L^∞ with f ḡ > 0 (or < 0) a.e. implies woven completeness.
  - Remark 3.8: extends this to L². The paper's example refutes that extension; see O4.
- **Residual risk.** I read the full texts of BBB, Semenov and PRY and found no overlap. The full texts of [Kaz] and of [Ni] Ch. 4 (including Exercise 4.9.2 "Multipliers versus bases") remain unseen, by me as well. Two targeted web searches under the synonym "strong M-basis" found the trigonometric system treated as strong only in L¹ and C(𝕋), and no example of the paper's kind. Search-engine summaries asserting otherwise were not supported by their own sources and contradict the verified Theorem 6.4(a). Nothing found suggests that the answer to Nazarov's question (Theorems A and B) is known; see O5 for the in-principle caveat.

## 6. References (request item 4)

All ten entries are cited in the text, and every citation resolves.

| Key | Check | Status |
|---|---|---|
| BBB | zbMATH: Adv. Math. 235, 525–554 (2013); arXiv text read | correct |
| Du | Duren, *Theory of H^p spaces*, Pure Appl. Math. 38, 1970; Thm 2.11 = N⁺ ∩ L^p ⊂ H^p | correct |
| HMW | zbMATH: Trans. AMS 176, 227–251 (1973) | correct |
| Ka | Katznelson, 3rd ed., Cambridge Math. Library, 2004 | correct |
| Kaz | zbMATH Zbl 0676.42029 | correct |
| Ma | zbMATH confirms the translation, Math. USSR-Izv. 4 (1970), 670–696; the original pagination, Izv. 34 (1970), 662–688, is plausible but was not independently checked | correct |
| Naz | archived URL resolves; problem 11 present | correct |
| Ni | CSAM 179, 2019, translated from the French | correct |
| PRY | arXiv:2608.14393, authors and title match | correct |
| Se | arXiv:2503.18131, author and title match | correct |

Publisher names (Academic Press, CUP) are omitted, evidently because of the no-company-names rule; the series and city are given. This is acceptable. Version numbers for the two arXiv preprints are optional (O1).

## 7. Writing rules (request item 5)

- **Author.** The only author is `\author{Paata Ivanisvili}` (line 51). There is no `\thanks`, `\address` or `\email`. The PDF Author field is "Paata Ivanisvili".
- **Company names.** A case-insensitive search of the source and of the PDF text for Grok, Cursor, xAI, OpenAI, Anthropic, Google, Microsoft, model and tool names, "AI" and "agent" finds exactly one line: line 604, "This work was done with Grok Bot and Cursor agents.", the final line before the bibliography. (One extra hit, "Cambridge Mathematical Library", is a false positive of the pattern "mathematica".) "Cambridge" appears only as a series name or city.
- **PDF metadata.** Creator and Producer are empty, and `\pdfsuppressptexinfo=-1` is set.

## 8. Status of earlier project findings (`targets/nazarov-q11/`)

- **NOTE.md corrections (inverted threshold; explicit principal branch):** both reflected (Theorem 4.3/B; Section 2.1 and Theorem A).
- **audit_hostile.md fixes:**
  - F-1 (state the branch): done.
  - F-2 (threshold direction): done.
  - F-3 (single-cut wording): done, and correct.
  - F-4 (heuristic period-2 typing): not imported.
- **audit_hostile.md recommendations:**
  - R1 (real even example): Corollary 3.3.
  - R2 ("not a summation basis"): Remark 6.5.
  - R3 (a single point j/N ∈ J with 1 ≤ j ≤ N−2 suffices): reflected. The proof of Theorem 4.3(ii) uses only α = j/N; the consecutive integer j+1 serves only to guarantee j ≤ N−2.
- **Pai–Rocha–Yu Remark 3.8:** handled in Remark 6.6.
- **Agreement with earlier verifications:** my conclusions agree with AUDIT.md and with blind_reconstruction.md / blind_reconstruction_2.md (claims 1–5; the f ḡ ≡ −1 pair is Proposition 3.4).

---

## Re-review of revised version (incl. novelty check)

**Re-reviewed version:** `main.tex` md5 `bc6086a8a17f31ef94df11dd770f006b` (656 lines; last changed in commit `ef14cfe`) and `main.pdf` md5 `ed2d05614e8425373ee8091ca2565c51` (13 pp.), read together with `REVISIONS.md`. I compared it with the version audited above (`git diff 9ccb3df`): 35 lines were inserted and 19 deleted, in 22 hunks, and I checked every hunk. Apart from the index renaming in Theorem 4.1(a) (M2), the only changed statement is Theorem 5.1 (O3). `AUDIT_paper_2.md` was not read. No git write command was run, and this file is still the only repository file I wrote; scratch work is in `/tmp/audit1_nq11/`.

### FINAL VERDICT: PASS

All three required changes (M1–M3) are made correctly. So are the optional items O1–O5 and the changes prompted by the second report. No new error was introduced, and the paper compiles cleanly.

On novelty, I found no earlier weight w with w, 1/w ∈ L¹ for which {e^{int}} was known to fail hereditary completeness in L²(w), either in [PRY] or anywhere else. So the negative answer to Nazarov's question was not already implicit in [PRY, Theorem 3.7] combined with a known weight. In fact [PRY, Remark 3.8] asserts that no such weight exists.

The novelty statement in Section 1.1 is accurate as it stands. It claims the results as new, credits the 'only if' direction of Theorem C to [PRY], and discloses the residual risk from [Kaz] and [Ni]. No change of wording is required. Optional suggestions S1–S4 are listed in R6.

### R1. Required changes M1–M3

- **M1: done.** Remark 3.2 (line 225) now reads: "In any pair satisfying (1.1) with ∫ f ḡ dm ≠ 0, both spectra are infinite … By Theorem 4.3(i), f and g cannot both lie in L² in such a pair; for the pair of Theorem 3.1, neither of them does." Both claims are correct. The first is Theorem 4.3(i) with p = q = 2. For the second, in Theorem 3.1 |f|² = 2/cos t on {cos t > 0} and |g|² = 2 sin²t/|cos t| on {cos t < 0}, and neither is integrable.
- **M2: done.** Theorem 4.1(a) (line 294) now writes the coefficients with l: f̂(Nl) = binom(−α, l) and f̂(s − N(l+1)) = λ̄ binom(−α, l) for l ≥ 0. The proof (line 301) says "at s − N − Nl, l ≥ 0". Now j indexes only the translates t_j, and k only denotes N − 1 − s. I rechecked the coefficients from a = Σ_l binom(−α, l) e^{iNlt}.
- **M3: done.** Line 222, directly after the proof of Theorem 3.1, reads "Theorem A is Theorem 3.1(a)–(c)."

### R2. Other changes (all checked; no new error)

- **O1.** [PRY] is now cited as arXiv:2608.14393v1, which is still the only version (14 Aug 2026). [Se] is cited as arXiv:2503.18131v4, which is still the current version (29 Sep 2026). The internal numbers cited from these preprints match these versions: PRY Proposition 3.4, Theorem 3.7, Remarks 3.8 and 3.18(c), and Semenov Question 1.
- **O2.** Section 6 now says that a hereditarily complete exact system is a "strong Markushevich basis", citing [LL], and the keyword was added. [LL] is J. Approx. Theory 79 (1994), no. 2, 243–259, confirmed via Crossref (DOI 10.1006/jath.1994.1127). After Lemma 6.2, the converse is credited to Kolmogorov's minimality criterion [Ko] (Bull. Moskov. Gos. Univ. Mat. 2 (1941), no. 6, 1–40). Both attributions are correct. In Hilbert space a hereditarily complete exact system automatically has a complete biorthogonal system, so the two terms mean exactly the same thing.
- **O3.** Theorem 5.1 now states that F, G ∈ L^p(ℝ) for 1 ≤ p < 2.
  - The proof's bound ∫|F|^p ≤ 2π S(φ^p) ‖f‖_p^p is correct, with S(φ^p) < ∞ for p ≥ 1.
  - The sentence extending this to Proposition 3.4 and Theorem 4.1 (where F Ḡ = ±φ²) is correct.
  - Remark 5.2 now states its hypotheses: if F, G ∈ L¹(ℝ) have disjoint spectra, F Ḡ ∈ L¹ and ∫ F Ḡ ≠ 0, then both spectra are unbounded. The proof is correct: if supp Ĝ is compact then Ĝ ∈ L¹, so Fourier inversion and Fubini apply, and the argument is symmetric in F and G.
- **O4.** Remark 6.6 now has three paragraphs, all correct.
  - Paragraph 1: the unitary map h ↦ w^{1/2}h from L²(w) onto L², together with Lemma 6.1, shows that {e_n} is hereditarily complete in L²(w) exactly when the woven system generated by w^{1/2} and w^{−1/2} is wovenly complete.
  - Paragraph 2: restating [PRY, Theorem 3.7] in terms of spectra is legitimate, because the L¹-closed span of {e_n}_{n∈J} is {h ∈ L¹ : spec h ⊂ J} (Fejér means). Also f ḡ = |p|² φψ̄ = |p|², so ∫ f ḡ = ‖p‖₂².
  - Paragraph 3: "Theorem 6.4(a) contradicts [PRY, Remark 3.8]" is correct. Take a nonzero h ∈ L²_{A★}(w₁) ⊖ E_{A★}(w₁), which exists by Theorem 6.4(a), and put p = w₁^{1/2}h.
    - Then ‖p‖₂ = ‖h‖_{L²(w₁)} > 0.
    - pψ = h has spectrum in A★.
    - pφ = w₁h has spectrum in ℤ∖A★, because its n-th Fourier coefficient is ⟨h, e_n⟩_{w₁} = 0 for n ∈ A★.
    - Since φ = w₁^{1/2} and ψ = w₁^{−1/2} lie in L² with φψ̄ ≡ 1 > 0, this is a genuine counterexample to Remark 3.8 as posted.
  - One small slip in paragraph 2: the identification with the proof of Theorem 6.3 interchanges f and g. See S2.
- **O5.** The residual-risk sentence was added at the end of the [Kaz]/[Ni] paragraph of Section 1.1.
- **Changes prompted by the second report:**
  - [PRY, Theorem 3.7] is now credited for the 'only if' direction of Theorem C after Theorem C (line 104), in Section 1.1 (lines 122 and 126), and in Remark 6.6. The credit is accurate; see R4.
  - A new paragraph after Example 4.2 (line 344) notes that [PRY, Remark 3.18(c)] is a special case of Theorem 4.3(i). This is correct. If f ∈ L^p and 1/f ∈ L^{p′}, then ∫ f · conj(1/f̄) dm = 1 ≠ 0, so by Theorem 4.3(i) the spectra of f and 1/f̄ are not disjoint. The absolutely summable case falls under p = ∞. Theorem 4.1, where 1/p + 1/q > 1, lies outside this range.
  - Remark 3.5 now uses the notation ζ_r = r²e^{2it} and Φ_r = (1 + ζ_r)^{−1/2}. The formulas are the same as before, renamed, and correct.
  - In Corollary 7.9(c) the third class is now called ℓ instead of t. Correct.
- The abstract, the statements of Theorems A–D, and all other proofs are unchanged.

### R3. Compilation of a temporary copy

- **Procedure:** `cp -r` to `/tmp/audit1_nq11/rev2/`, delete the copied PDF, then `latexmk -pdf -interaction=nonstopmode main.tex`.
- **Log:** exit code 0 after three pdflatex passes. No warnings, no undefined or multiply defined references or citations, and no overfull or underfull boxes.
- **Output:** 13 pages. PDF metadata: Title correct, Author "Paata Ivanisvili", and Creator, Producer, Subject and Keywords empty.
- **Committed PDF is current.** The fresh PDF has the same size as the committed `main.pdf` and differs in 68 bytes (creation date and document ID). Their `pdftotext` outputs are identical. The md5 sums and page count stated in `REVISIONS.md` agree with what I found.
- **Rendering:** I read the rendered text of every changed passage, and all cross-references resolve. The numbering of theorems, lemmas and remarks is as cited in this section.
- **Writing rules** are still met. The only author is Paata Ivanisvili. The only company or tool names are in line 614, "This work was done with Grok Bot and Cursor agents.", the final line before the bibliography.

### R4. Novelty check

**Question.** Before this paper, was a weight w with w, 1/w ∈ L¹(𝕋) known for which {e^{int}}_{n∈ℤ} is not hereditarily complete in L²(w)?

**Answer: not in any source I could find.** The table lists what I checked; I read primary texts unless the table says otherwise.

| Source | Content relevant here | Integer exponentials not HC in an admissible L²(w)? |
|---|---|---|
| Pai–Rocha–Yu, arXiv:2608.14393v1 (read in full) | Theorem 3.7 (the characterization); Proposition 3.4 (φ, ψ ∈ L^∞ with φψ̄ > 0 implies wovenly complete); examples with trigonometric polynomials and with disjoint spectra | No. Remark 3.8 asserts the opposite (see below) |
| Baranov–Belov–Borichev, Adv. Math. 235 (2013), Section 1 | history of non-HC systems (Hamburger, Markus, Nikolski 1969, Dovbysh–Nikolski–Sudakov); non-HC exponentials with non-integer frequencies in L²(−π, π) | No |
| Baranov–Belov–Borichev, Geom. Funct. Anal. 25 (2015), no. 2, 417–452, Section 1.6 | list of the known constructions of non-strong M-bases: Markus; Nikolski, Dovbysh, Sudakov; Larson–Wogen, Azoff–Shehada, Katavolos–Lambrou–Papadakis (tridiagonal matrices applied to the standard basis of ℓ²); de Branges kernels | No |
| Baranov–Belov, "Spectral synthesis for operators and systems" (EMS Newsletter feature) | Markus, DNS, BBB; "weighted" appears only for Fock-type spaces and Muckenhoupt-type basis criteria | No |
| Dovbysh–Nikolski, Zap. Nauchn. Sem. LOMI 65 (1976), 183–188 (Russian original, read in full) | projection of complete biorthogonal pairs; explicit matrix deformation in H₀ ⊕ K ⊕ H₁ with dim K = 1; says Markus's example was essentially the only earlier one | No |
| Dovbysh–Nikolski–Sudakov, Zap. Nauchn. Sem. LOMI 73 (1977), 52–69 (Russian text searched) | pairs of quasicomplementary subspaces; non-HC families close to orthonormal bases | No |
| Khrushchev–Nikolski, Trudy MIAN 176 (1987), Sections 157–166 (Russian text searched) | HC is equivalent to spectral synthesis; Markus; the DN/DNS constructions; Gurarii. It poses no problem about {zⁿ} in weighted L² | No |
| Semenov, arXiv:2503.18131 (v1 and v4) | non-integer frequencies in L²(w) with w ≍ (π − \|t\|)^α, an A₂ weight | No |
| Lambrou–Longstaff 1994; Kazarian–Zink, Trans. AMS 349 (1997); Kazarian, arXiv:1903.02620 | strong M-bases in c and c₀; multiplicative completions {Mφ_n}; completeness and minimality of {M e^{ikx}e^{imy}} | No |
| Zikkos, arXiv:2509.03434 | Müntz systems {x^{λ_n}} in weighted L²(A); hereditary completeness in the closed span (positive results only) | No |
| Linear and Complex Analysis Problem Book 3 (LNM 1573–1574), table of contents and the relevant problems | spectral-synthesis problems for invariant subspaces of spaces of analytic functions | No |

- **Dovgoshey.** I found no relevant work by Dovgoshey. The name presumably means L. N. Dovbysh (Dovbysh–Nikolski 1976 and Dovbysh–Nikolski–Sudakov 1977), both covered above.
- **Why the classical constructions cannot contain such a weight:**
  - The abstract constructions (DN, DNS, Gurarii) produce some system in some space, not integer exponentials in L²(w).
  - A translation-invariant banded deformation of the standard basis of ℓ²(ℤ) is a system {P e_n} in L²(𝕋) with P a trigonometric polynomial. Such a system is a Riesz basis if P has no zeros, and otherwise it is not even minimal, because 1/|P|² ∉ L¹. So tridiagonal-type examples cannot produce integer exponentials in a weighted L² either.
  - Every admissible power weight |t − t₀|^a (−1 < a < 1) is an A₂ weight, and so is every finite product of such weights with distinct points t₀. For A₂ weights {e_n} is a basis (Hunt–Muckenhoupt–Wheeden; Remark 6.5), so the literature on power-weighted spaces cannot contain an example. The paper's w₁ = |cos t|^{½ sgn cos t} is not A₂, because its exponent jumps from ½ to −½ at ±π/2.
- **The negative answer was not implicit in [PRY].** [PRY, Theorem 3.7] together with any admissible non-HC weight would give a counterexample, but [PRY] contains no such weight. Its Remark 3.8 claims the opposite. For φ, ψ ∈ L² with φψ̄ > 0 (for example φ = w^{1/2} and ψ = w^{−1/2}), it asserts that the woven system is complete. That would make {e_n} hereditarily complete in L²(w) for every admissible w. Combined with the paper's 'if' direction of Theorem C, Remark 3.8 would therefore imply a *positive* answer to Nazarov's question. [PRY] thus points the other way, and Theorem 6.4(a) refutes its Remark 3.8 (Remark 6.6).
- **Residual risk.** As the paper itself discloses, I could not see the full text of Kazarian 1987 [Kaz] or of Chapter 4 of Nikolski's *Hardy Spaces* [Ni]. Two facts reduce this risk.
  - Nikolski co-authored DN76 and KN87, which survey the known non-HC examples and contain no weighted one.
  - BBB15 Section 1.6 lists the known constructions without one, and it appeared in 2015, after the 2012 French original of [Ni].
- **Disregarded web summaries.** Web-search "summaries" claiming that w, 1/w ∈ L¹ suffices for the strong M-basis property were not supported by the sources they cited, and they contradict Theorem 6.4(a). I disregarded them.

### R5. What the paper may call new

**May be called new.** I found no antecedent for any of these, and the hedge "as far as we can tell" in Section 1.1 remains appropriate.

1. **The negative answer to Nazarov's question and all the counterexamples:** Theorem A (= Theorem 3.1), Corollary 3.3, Proposition 3.4, Theorem 4.1 with Example 4.2, and Theorem 5.1. Theorem A may be presented as the answer to the question, not merely as "an explicit/elementary counterexample", because to my knowledge no earlier counterexample exists, explicit or implicit.
2. **Theorem B(ii)** (= Theorem 4.3(ii)): for every pair of exponents with 1/p + 1/q > 1 there are counterexamples f ∈ L^p and g ∈ L^q with f ḡ ≡ 1.
3. **The 'if' direction of Theorem C**, which uses the weight w = (1 + |g|)/(1 + |f|) in the second half of the proof of Theorem 6.3, and the equivalence for each set A in Theorem 6.3. Theorem C as a whole may be claimed as long as the credit for the 'only if' direction stays.
4. **Theorem 6.4.** It gives explicit admissible weights for which {e_n} is exact, has a complete biorthogonal system, and is not hereditarily complete: w₁ = |cos t|^{½ sgn cos t} in part (a), and in part (b) w = |g| = 1/|f| for the constant-product pairs of Proposition 3.4 and Theorem 4.1. As far as I can determine these are the first such weights for the integer exponential system. The paper may say "to our knowledge the first", but need not. The resulting refutation of [PRY, Remark 3.8] in Remark 6.6 is also new.
5. **Section 7:** Theorem D and its supporting results (Theorems 7.3 and 7.8, Proposition 7.6, Corollaries 7.4 and 7.9). I found no antecedent.

**Not new.** All of these are credited or presented as tools.

- **The 'only if' direction of Theorem C:** a non-HC admissible weight gives a counterexample, via f = h and g = hw. This is elementary duality and also follows from [PRY, Theorem 3.7]. It is credited after Theorem C, in Section 1.1, and in Remark 6.6.
- **Theorem B(i)** (= Theorem 4.3(i)) is standard (Fejér means), and [PRY, Remark 3.18(c)] is a special case of it.
- **The single-cut case** is Smirnov's theorem (credited).
- **Lemma 6.1** (hereditary completeness is equivalent to completeness of all mixed systems) is standard; compare [BBB, Section 1], which the paper cites with the definition. Dovbysh–Nikolski (1976, p. 183) call it known and almost obvious.
- **The converse in Lemma 6.2** is Kolmogorov's criterion (credited).
- **Remark 6.5** is Hunt–Muckenhoupt–Wheeden (credited).

### R6. Optional wording suggestions (not required for PASS)

- **S1 (abstract; recommended).** After "…in every space L²(w) with w, 1/w ∈ L¹(𝕋)", insert "(one direction also follows from a characterization of woven completeness due to Pai, Rocha and Yu)". This brings the abstract in line with Section 1.1.
- **S2 (Remark 6.6, last sentence of paragraph 2).** Replace "This is the first half of the proof of Theorem 6.3, where f = w^{−1/2}p and g = w^{1/2}p with p = w^{1/2}h." by "Up to interchanging f and g (and J and ℤ∖J), this is the first half of the proof of Theorem 6.3, where f = w^{−1/2}p and g = w^{1/2}p with p = w^{1/2}h." The preceding sentence has f = pφ = w^{1/2}p, so the roles are swapped.
- **S3 (Section 1.1, line 124).** After "…but not hereditarily complete" (the sentence citing [BBB, Section 1] for the classical constructions), optionally add "; see also [BBB2, Section 1.6]. None of these constructions is a system of integer exponentials in a weighted space". Here [BBB2] = A. Baranov, Yu. Belov, A. Borichev, *Spectral synthesis in de Branges spaces*, Geom. Funct. Anal. 25 (2015), no. 2, 417–452. This makes the literature check reproducible.
- **S4 (Section 1.1, line 122).** Change "as far as we can tell the results of this note are new" to "as far as we can tell the main results of this note are new", because Lemma 6.1 and Theorem 4.3(i) are standard. Alternatively, mark Lemma 6.1 as standard.
