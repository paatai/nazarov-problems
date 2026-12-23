Curated by Paata Ivanisvili

# Hostile audit A3 of N161: the stronger forms (statements A–E)

22 December 2026. FINAL VERSION, 07:38 PT. (First version 07:15 PT. New since then: fix F4, the details in Sections 3–6, and a better place for the reference in F1.)
Statements: `MAIN_READY_A3.txt` (md5 583c93aa373cc8d02fd069b1fa6a9555).
Proofs: `paper/uniform-density-zero-spectrum/main.tex`, audited md5 **f62bc7b28ce7e754944c16a339c26422**: Theorems 1, 2, 3 and Proposition 5.1 with everything they use (Sections 2–6). Theorem 4, Corollary 7.2 and Proposition 7.1 were checked in `audit_hostile_A2.md` and are not part of this audit.
No `blind_*` file for these statements was opened. The two audits of the paper were read after the first version was saved; F4 comes from there.

## 1. Verdicts

| Statement | Place in the paper | Verdict |
|---|---|---|
| A: every measurable f with \|{f≠0}\| < ∞ can be changed on a set of measure ≤ δ into F ∈ C_0∩L¹ with D*(spec F) = 0 and a gap (−a,a) | Theorem 1 | **VALID** |
| B: for Schwartz f and every ω(R)→∞: \|spec F∩(x−R,x+R)\| ≤ ω(R) for all x and all R ≥ R_0 | Theorem 2 | **VALID** |
| C: without the gap \|F−f\| ≤ δ everywhere; for 1_S values in [−δ,1+δ] | Proposition 5.1 | **VALID** |
| D: a Schwartz function F with \|spec F∩(x−R,x+R)\| ≤ C(log R)^C | Theorem 3(a) | **VALID WITH FIXES**: the range is R ≥ 3, not R ≥ 2 (F4); one word of `MAIN_READY_A3.txt` (F3) |
| E: lower bound c log R in H^s, s > 0; the quotient by log R tends to ∞ for Schwartz F | Theorem 3(b) | **VALID**; direct consequence of Nazarov's inequality, and so credited |

Together: **VALID WITH FIXES**. There is no gap in the mathematics. The fixes are one missing reference (F1), one statement that can be made stronger without work (F2), one word (F3) and the range of R in one estimate (F4).

## 2. Fixes

The changes for the paper are in `paper/uniform-density-zero-spectrum/code_audit2/fixes_from_audit_A3.diff`. It applies to the audited version and also after each of the two diffs of the paper audits.

**F1 (required, reference).** The discussion of correction theorems does not mention
P. P. Kargaev, *Nonlocal almost differential operators and interpolation by functions with sparse spectrum*, Mat. Sb. (N.S.) 128(170) (1985), no. 1, 133–142 (Russian); English transl., Math. USSR-Sb. 56 (1987), no. 1, 131–140, doi 10.1070/SM1987v056n01ABEH003028.
I read the English text. Two facts are relevant.
(1) Theorem 2: let A ⊂ ℤ, A = −A, and suppose that for every natural number l there is a natural number N with ℤ∩⋃_{k=1}^{l}[Nk−l, Nk+l] ⊂ A. Then every function g on the circle with an absolutely convergent Fourier series can be changed on an open set of measure < ε into a function of the same class with spectrum in A, with norm at most C(ε)‖g‖.
(2) The proof of his Theorem 1 (Sections 3, 6, 7) gives for every function φ with φ(x)↓0 a function w ≠ 0 with an absolutely convergent Fourier series that vanishes on a set of positive measure and satisfies Σ_{n∈spec w, n≠0} φ(|n|) < ∞. So the number of points of spec w in (−R,R) can grow as slowly as we like.
Both facts concern windows with centre 0. The sets A in (1) contain arbitrarily long intervals of integers, so their uniform density is one. In (2) the part of the spectrum that is added at step j is placed in ⋃_{0<|k|≤2l_j+1}[N_jk−l_j, N_jk+l_j]. The numbers l_j are unbounded: otherwise spec w would be a finite union of sequences that are lacunary in the sense of Hadamard, and w could not vanish on a set of positive measure. So the novelty of A–D is not affected. But this is the closest predecessor for absolutely convergent series, and it has to be cited in the paper and, in half a sentence, on the sheet.

**F2 (recommended).** The abstract ("but none with ω(R) = o(log R)") and the text before Theorem 3 ("it cannot be o(log R)") are weaker than what the paper proves. By the second part of Theorem 3(b), no nonzero Schwartz function that vanishes off a set of finite measure satisfies the estimate with ω(R) = O(log R). (The last sentence before Section 1.3, on Sobolev spaces of positive order, is right with o(log R).)

**F3 (statement D in `MAIN_READY_A3.txt`; the paper is right).** "every f with |f(t)|+|f̂(t)| ≤ C exp(−c|t|^{1/2}) can be changed on a set of measure δ into such an F": "such an F" includes that F vanishes off a set of finite measure, and this holds only if f does. Correct: "into a Schwartz function F with this estimate".

**F4 (required; found by paper audit 2, M1; missed in the first version of this audit).** The estimate |spec F∩(x−R,x+R)| ≤ C(log R)^C is stated for R ≥ 2 with one constant C. At R = 2 the right side is C(log 2)^C ≤ 1.004 for every C, while an interval of length 4 may lie in the spectrum. The proof gives C′(log R)^{220}. For R ≥ 3 we have log R > 1, and one constant is enough. So the range is R ≥ 3, in Theorem 3(a) and in statement D. Nothing else depends on this.

## 3. The check of the proofs

Every estimate was derived again by hand.

| Step | What was checked |
|---|---|
| Lemma 2.1 | Σ1/(4k²) = π²/24 < 1. The number of factors with a_k\|x\| ≥ 2 is ⌊(\|x\|/8)^{1/2}⌋. The supports of κ, ψ̂, ζ; [−3,3] ⊂ (−π,π) |
| Lemma 2.2 | the two formulas for c_{j,m} agree; Fourier series on \|x−m\| < π; geometric mean of the bounds in j and in m |
| Lemma 2.3 | for \|m\| ≥ 8 and \|x−m\| ≤ 1: ψ̂(x) = 0 and \|x\|−3 ≥ \|m\|/2; the factor T is absorbed |
| Lemma 2.4 | β ≥ 1/(2πL√M); \|D\| ≤ π/(Lε) ≤ ½ off (−ε,ε) |
| Lemma 3.1 | L ≤ 52T/η, K = ML ≤ 104T²/η, ε ≥ 1/K. H_n = −G_n for \|n\| > K, and the geometric mean gives the factor 2^{−M}. At most 3Tλ/π+1 ≤ 2Tλ intervals of length 4ε/λ, total 8Tε = η. The numbers γ_q = c_{j,m}(u_T)G_n + H_n·1_{j=m=0} and the polynomial V do not depend on λ. This is the point on which everything rests |
| Proposition 4.1 | the identity for one piece; the induction with the sets A_N (a child has one parent and stands after it); convergence in the sense of tempered distributions by dominated convergence with Ξ; a locally finite union of intervals is closed |
| Lemma 4.2 | (T²/η)^{12} = C_1^{24}y^{144} with y = η^{−1/8}, against exp(−c_2C_1^{1/2}y) |
| Proposition 4.3, Corollary 4.4 | Σ_{p∈𝒫_r}α_pη_p^{−5} ≤ 2\|c_r\|η_r^{−5}; 1+\|j_p−j_r\| ≤ (η_r/η_p)^{1/2}; exponents 2+3 = 5 and 3−5 = −2. The bound of Ψ depends only on δ |
| Theorem 2 | the numbers K_i, hence n_i and ρ_i, are known before the frequencies; the condition λ_i ≥ \|μ_{p_i}\|+a+2π+ρ_i+max\|y\| gives (5.4); a window with ρ_i ≤ 2R < ρ_{i+1} meets at most n_i+2 intervals |
| Theorem 1 | order of the choices: δ_n; the bound for Ψ_{n,l}; f_n and d_n; the frequencies. The weighted bound for f_{n,l} has a constant independent of n and l (Poisson summation). Exceptional sets: Σ2ⁿδ_n = δ/2. Distances of the sets Z_x: at least max(ν,ν′). In Step 4 first R→∞ (N_0 is fixed), then ν_0→∞ (d_* is fixed), then n_0→∞ |
| Proposition 5.1 | (a) f_1 is not corrected and has a compact spectrum; (b) N_{12}(f−f∗φ_σ) → 0; (c) Lusin/Urysohn, then (a) with δ/2 |
| Theorem 3(a) | 3·43+48 = 177, 177/6+12 = 41.5 < 43; 24+43 = 67; 43/2 < 25; 43+67 = 110; 110+67 = 177; 2·110 = 220. The number S_0 depends only on f, δ, a. The excluded set of frequencies has measure at most CS^{177}exp(½S^{1/2}) < Λ_i. Derivatives of the B_p: exp(−S_p) against exp(2dS_p^{1/2}). **The last line needs R ≥ 3 (F4)** |
| Theorem 3(b) | Nazarov's inequality with an absolute constant (opened: St. Petersburg Math. J. 5 (1994), 663–717); R^{−2s} against exp(C\|S\|\|Σ_R\|) |

**Special cases.** f = 0 or δ ≥ |{f≠0}|: F = 0 is allowed, and nothing else is claimed. f without compact support in B: F then does not vanish off a set of finite measure, and the statement does not say so. ω not monotone, or small for small R: only R ≥ R_0 is claimed. Real f: Re F with the spectrum in Q∪(−Q); the factor 2 is taken into account. The spectrum is the closed support; the set Q is closed in all three constructions, so closures cost nothing.

**Numerical tests** (in /tmp, not used in any proof): the expansion (2.4) for u_T with T = 3; Lemma 2.4 for three pairs (L,M); the identity (3.2) for η = 1, T = 3 and λ = 1 and 37.3 (error 2·10^{−3} at size 175, from the truncation); H_n = −G_n for |n| > K to 10^{−14}; |{b≠0}| ≤ 0.32 ≤ η; the counting bound (5.6) in 200 random configurations; the separation in Step 3 of Theorem 1 with exact integers; the constant in F4.

## 4. Credits

- **Men'shov.** The principle (each piece gets its own part of the frequency axis) and the single step are his. The paper says so. Olevskii 1985, Section 1, confirms the description, also for Arutyunyan. The sets in all these theorems contain arbitrarily long intervals or translates of all compact sets.
- **"Kashin–Kosov".** I found no paper with these names. Probably meant: B. S. Kashin, G. G. Kosheleva, *An approach to "correction" theorems*, Vestnik Moskov. Univ. Ser. I Mat. Mekh. 1988, no. 4, 6–9. Its subject is the uniform convergence and the summability of the Fourier series of the corrected function, not the spectrum. No credit is needed.
- **Bourgain.** He appears in the paper through Bourgain–Dyatlov (uniqueness for fractal spectra) and Bourgain–Brezis–Mironescu, Theorem B.1. Both are quoted correctly. I found no work of his on functions with small support and spectrum of small uniform density.
- **Nazarov–Olevskii.** The quotation is exact, and the case x = 0 with arbitrarily slow growth, even for indicator functions, is credited to them.
- **Benedicks; Amrein–Berthier.** ω cannot be bounded. Right.
- **Kislyakov 1984, Ivanishvili–Kislyakov 2010, Kislyakov 2018, Kislyakov–Perstneva 2021.** The contents are right. The sentence that in all these theorems the new Fourier series converges uniformly is not exact for the last paper (uniformly bounded partial integrals). Both paper audits correct it.
- **Kargaev 1985.** Missing, see F1.
- **Aleksandrov 2008 (Theorem 5.12), Kozma–Olevskii 2001 (Theorem 1).** Right. In Kozma–Olevskii the coefficients are not square summable in general, so their theorem does not give a function in L² with such a spectrum that vanishes on a set of positive measure.
- *Optional:* A. Olevskii, A. Ulanovskii, *On the Szegő–Kolmogorov prediction theorem*, Israel J. Math. 246 (2021), 335–351, Section 6, use a correction theorem to show that the exponentials with frequencies off a sparse set are not complete in a weighted space on the circle. This fits Remark 8.2 of the paper.

## 5. Novelty

A–D are new as far as I can tell. Searches of 22 December 2026: arXiv, zbMATH, Crossref, OpenAlex (works that cite Olevskii 1985, Arutyunyan 1984, Kislyakov 1984, Kargaev 1987), web, also in Russian. I searched also for two reformulations: gap series on the circle (gaps tending to infinity; Zygmund's problem, Erdős–Rényi 1962, Mikheev 1975, Bonami–Révész 2009) and completeness of exponentials after removal of a sparse set of frequencies. I found no function, neither on ℝ nor on the circle, that is square integrable, vanishes on a large set in the sense of the question and has a spectrum of uniform density zero, and no correction theorem with such spectra. E is a direct consequence of Nazarov's inequality; I did not find it stated.

## 6. Wording that I accept on the sheet

> **Stronger forms.** Let δ > 0 and X > 0. (A) Let f: ℝ → ℂ be measurable with |{f ≠ 0}| < ∞. There is F ∈ L¹(ℝ)∩C₀(ℝ) with |{F ≠ f}| ≤ δ such that spec F has uniform density zero and does not meet (−X,X). (B) If f is a Schwartz function and ω(R) → ∞, one can have |spec F∩(x−R,x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R₀. (C) Without the gap (−X,X) one can have in addition |F−f| ≤ δ on ℝ, in (B) for every f and in (A) if f is continuous and has compact support. So for every set S of finite measure and 0 < δ ≤ 1 there is a real F ∈ L¹(ℝ)∩C₀(ℝ) with values in [−δ,1+δ] that is equal to 1_S off a set of measure δ and has a spectrum of uniform density zero. (D) There is a Schwartz function F ≠ 0 that vanishes off a set of finite measure and satisfies |spec F∩(x−R,x+R)| ≤ C(log R)^C for all x ∈ ℝ and all R ≥ 3. (E) If F ∈ L²(ℝ), F ≠ 0, vanishes off a set of finite measure and ∫|ξ|^{2s}|F̂(ξ)|²dξ < ∞ for some s > 0, then |spec F∩(−R,R)| ≥ c log R for all large R, with some c > 0; for a Schwartz function F the quotient |spec F∩(−R,R)|/log R tends to infinity.
> *Credit.* (A)–(D) are new as far as we can tell. They are correction theorems in the sense of Men'shov; in the earlier theorems of this kind with a sparse spectrum the prescribed set contains arbitrarily long intervals (Arutyunyan; Kislyakov; for absolutely convergent Fourier series Kargaev 1985). (E) follows directly from Nazarov's quantitative form of the theorem of Benedicks, Amrein and Berthier.

The status of the problem does not change: solved for F ∈ L²(ℝ), open for indicator functions. The function in (C) is continuous, so it is not an indicator function.
