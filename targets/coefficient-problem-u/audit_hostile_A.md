Curated by Paata Ivanisvili

# Hostile audit A — target `coefficient-problem-u` (problem N139)

Audited text: `constructor_A.md`, md5 618c398a63025bb3033657e63d37c143 (22 December 2026, 00:22 PT). Audit: 00:29–01:05 PT, 22 December 2026. The files `blind_*` were not opened.
Sources read: F. L. Nazarov, The Bang solution of the coefficient problem (English text of the author, Parts 1–5) = [N97]; S. V. Kisliakov, A sharp correction theorem, Studia Math. 113 (1995), 177–196, pp. 177–183 of the printed paper = [Ki95]; the sheets N139–N142; `targets/u-large-bang`, `targets/large-spaces-2` (audit files).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: U(𝕋) solves the coefficient problem for every real system with (B) and ∫\|ψ_j\| ≥ β, ‖F‖_U ≤ C_0β^{−3}log(2/β) | **VALID** |
| Corollary: under (B), U(𝕋) is large if and only if inf_j ∫\|ψ_j\| > 0 | **VALID** |
| Theorem 2: every Banach space X ⊂ L² with property (A_θ), θ < 1, is large with respect to all such systems | **VALID** |
| Complex version (Section 7) | **VALID** |
| Match with the question of the source and of the sheet N139 | **exact; the answer is yes** |
| Fixes | four, all of wording (Section 7 below); no formula and no statement changes |
| Novelty | **new as far as I can tell** (Section 6) |

The proof is short but complete. I recomputed every line by hand; Section 2 records what was checked. I found no gap.

## 2. Line by line

**Lemma 1.** (a) With c_j = (h,ψ_j) on a finite set, Σc_j² = (h,Σc_jψ_j) ≤ ‖h‖_2(Σc_j²)^{1/2}. Correct. (b) Lipschitz bound by Cauchy–Schwarz and (a). *Weak continuity for infinite systems:* L − L_{J'} ≤ (Σ_{j∉J'}a_j²)^{1/2}‖F‖_2, so L is a uniform limit on bounded sets of finite sums of functions |(F,ψ_j)|, which are weakly continuous. Correct; only Σa_j² < ∞ and (B) are used, no density or orthogonality.

**Lemma 2.** (a) correct; the norm bounds all two-sided partial sums, the limit argument for completeness uses that S_{k,l}: L² → L^∞ is bounded for fixed k, l. (b) see Section 3 (point 1).

**Lemma 3 (a).** C = {|F − H| ≤ w} contains H, is convex, bounded in L² (|F − H| ≤ ρ on a probability space) and closed (a.e. convergent subsequence), hence weakly compact; a variable width w ≥ 0, also w = 0 on a set, makes no difference. L is weakly continuous there, −κ‖F − G‖² is weakly upper semicontinuous for κ ≥ 0. So the maximum exists. Correct.
**Lemma 3 (b).** F_* ± sτ ∈ C: on 𝒜 one has |F_* ± sτ − H| ≤ ρ/2 + s ≤ ρ = w, outside 𝒜 nothing changes. Second difference of a penalty: exactly 2s²‖τ‖_2² ≤ 2s²; total ≥ −2s²β²/16 = −s²β²/8. Second difference of |·|: |y+x| + |y−x| − 2|y| = 2(|x| − |y|)_+ ≥ 0, and ≥ 2(|x| − |y|); all other indices contribute ≥ 0, so nothing has to be known about them. (τ,ψ_j) ≥ β − μ(T∖𝒜)^{1/2}‖ψ_j‖_2 ≥ β/2 uses ‖ψ_j‖_2 ≤ 1 and μ(T∖𝒜) ≤ β²/4. With s = 4a_j/β: 2a_j(2a_j − |(F_*,ψ_j)|) ≤ 2a_j², i.e. |(F_*,ψ_j)| ≥ a_j. Correct. The lemma has room: in a search for the worst case the ratio |(F_*,ψ_j)|/a_j stayed above 2.2 (Section 5).

**Constants (4.1)–(4.4).** Recomputed by hand, by computer algebra and in exact rational arithmetic (`constants.py`, 23 checks): Σκ_i = β²π²/192; κ_1η_1ρ_1 = 1; M = 1 + 400/β; δ_i/ρ_i = κ_{i+1}η_{i+1}²ρ_i/(8M) ≤ η_{i+1}²/(32(i+1)²); ρ_i/δ_i = 800M(i+1)⁴2^{i−1}/β ≤ 320800β^{−2}2^{i−1}(i+1)⁴; 16Ση_i² = 0.00264β². All correct.

**Definition of the objects.** |f_i| ≤ w_i ≤ ρ_i holds by construction, so (A_θ) applies to f_i/ρ_i before anything is known about ‖f_i‖_2: no circularity. The f_i' need not be bounded; w_{i+1} = min(ρ_{i+1},(w_i − |f_i'|)_+) is measurable with values in [0,ρ_{i+1}].

**Step 1.** i = 1: 𝓛_1(0) = 0 and L(F_1) ≤ ‖F_1‖_2 give ‖F_1‖_2 ≤ 1/κ_1. (α) ‖f_l'‖_2 ≤ η_lρ_l + δ_l ≤ 2η_lρ_l; ‖G_b − G_a‖_2 ≤ 2η_1Σρ_l ≤ 4η_1ρ_1 = βρ_1/25; the set 𝒦 contains F_i, G_i and all F with |F − G_i| ≤ ρ_{i+1} + d, ‖d‖_2 ≤ δ_i (1/2 + 1/100 + 1/25 < 1); Lipschitz constant 1 + 2ρ_1Σκ_l ≤ 1 + β²ρ_1/8 = M. (β) correct. (γ) The pointwise inequality: |F − F^♭| = (|F − G_{i−1}| − w_i)_+ ≤ (w_{i+1} + |f_i'| − w_i)_+. If |f_i'| ≤ w_i, then w_{i+1} ≤ w_i − |f_i'| and the right side is 0. If |f_i'| > w_i, then w_{i+1} = 0 and the right side is |f_i'| − w_i ≤ |f_i'| − |f_i| ≤ |f_i' − f_i|. Both cases correct, F^♭ ∈ C_i, both functions lie in 𝒦. (δ) 𝓛_{i+1} = 𝓛_i − κ_{i+1}‖· − G_i‖_2², G_i ∈ C_{i+1} because w_{i+1} ≥ 0; hence κ_{i+1}‖F_{i+1} − G_i‖_2² = 𝓛_i(F_{i+1}) − 𝓛_{i+1}(F_{i+1}) ≤ [𝓛_i(F_i) + Mδ_i] − [𝓛_i(F_i) − Mδ_i] = 2Mδ_i. Correct. This is the heart of the proof: an L²-error δ_i costs only O(δ_i) in the functional, and the new quadratic penalty turns this into ‖f_{i+1}‖_2 = O(δ_i^{1/2}), which is much smaller than the height ρ_{i+1} of the next box.

**Step 2.** If w_l = ρ_l and |f_l'| ≤ ρ_l/2 at a point, then w_{l+1} = ρ_{l+1} there. So the holes {w_i < ρ_i} lie in the union of the sets {|f_l'| > ρ_l/2}, l < i, of measure ≤ 16η_l² each. Sum over all l < i, not only l = i − 1: correct, and this is why Ση_l² < ∞ is needed. **Step 3.** The hypotheses of Lemma 3 hold with H = G_{i−1}. Correct.

**Step 4.** For a_j > 0 the *largest* i with a_j ≤ βρ_i/8 exists, since βρ_1/8 = 400/β² ≥ 1 and ρ_i → 0; then a_j > βρ_i/16. F − F_i = (f_i' − f_i) + Σ_{l>i}f_l' has norm ≤ δ_i + 2η_{i+1}ρ_i ≤ βρ_i/10⁴ + βρ_i/100 < βρ_i/50 < 16a_j/50 < a_j/2. Correct. Since each index is used at one stage only, there is no uniformity problem for infinite systems, and no weak limit of solutions occurs. The series ΣAρ_i(ρ_i/δ_i)^θ converges exactly for θ < 1 (terms 2^{−i(1−θ)}i^{4θ}).

**Section 5 (Theorem 1).** With the logarithm the sum is ≤ C·C_Kρ_1(1 + log(1/β)). f_i' real, in U(𝕋); U(𝕋) is complete; F ∈ U(𝕋), real. Correct. **Section 6 (Corollary).** Correct; in the "only if" part the exceptional indices are distinct because no ∫|ψ_j| vanishes. **Section 7 (complex version).** Checked separately: Lemma 1(a) with conjugate coefficients; |y+x| + |y−x| ≥ 2max(|x|,|y|) for complex x, y; nearest point of a disc. For real ψ_j the real and the complex form of (B) are equivalent, so the complex version contains the characters.

## 3. The six points of the task

1. **Kislyakov's theorem.** [Ki95, §2.5, p. 183], read on the printed page: U^∞ is the space of f ∈ L^∞(𝕋) with finite norm sup{|Σ_{k≤j≤l} f̂(j)ζ^j| : ζ ∈ 𝕋, k, l ∈ ℤ, k ≤ l} (the page has the misprint f̂(n)ζ^n under the sum over j), that is, all two-sided partial sums, exactly ‖·‖_U. Theorem 4: "For every F ∈ L^∞(𝕋) with ‖F‖_∞ ≤ 1 and every 0 < ε ≤ 1 there exists a function G ∈ U^∞ with the following properties: |G| + |F − G| = |F|; m{F ≠ G} ≤ ε‖F‖_1; ‖G‖_{U^∞} ≤ const(1 + log ε^{−1})." The quotation in the target is exact. ε = δ²/4 gives ‖f − G‖_2 ≤ δ/2. Poisson means: S_{k,l}(P_r∗G) = P_r∗S_{k,l}G, positivity and mean 1 of P_r give ‖P_r∗G‖_U ≤ ‖G‖_U; P_r∗G has an absolutely convergent Fourier series, hence is a ‖·‖_U-limit of trigonometric polynomials. So g ∈ U(𝕋). Real part: ‖Re g‖_U ≤ ‖g‖_U because the set of all intervals [k,l] is symmetric. Correct. It is also the form in which [N97, Part 3] quotes the theorem ("there exists g ∈ U(𝕋) …"), and the 1979 theorem of the same author (quoted on p. 177 of [Ki95]) states it for continuous f, with uniform convergence, for the partial sums meant there.
   *Two-sided or symmetric sums.* The closure of the trigonometric polynomials in ‖·‖_U is the set of f for which S_{k,l}f → f uniformly as k → −∞, l → +∞ independently (elementary, checked). With symmetric sums S_{−n,n} only, the space is larger and the norm smaller, so the theorem holds for that reading too.
2. **Lemmas 1(b), 3(a), 3(b):** correct, see Section 2.
3. **Step 1 and the constants:** correct, see Section 2.
4. **Step 4:** correct, see Section 2.
5. **Theorem 2 against known spaces:** no contradiction; see Section 4.
6. **Literature:** see Section 6.

## 4. Attempts to refute Theorem 2; what it says about N141 and N142

*Meaning of (A_θ).* Up to constants it says L^∞ ⊂ (L²,X)_{η,∞} (real interpolation) with η = 1/(1+θ), so θ < 1 is η > 1/2.
*Spaces that are not large.* Sobolev, Lipschitz and BV spaces, and the example of Section 8.5: f = cos Nx, δ = 1/2 forces ‖g‖_X ≥ cN^s, so (A_θ) fails for every θ. A(𝕋) (absolutely convergent series): bounded polynomials with N coefficients of modulus N^{−1/2} force ‖g‖_A ≥ cN^{1/2}; fails. C_Λ and other spaces that are not dense in L²: fails with δ < dist. The space {f ∈ L²: P_Λf ∈ C(𝕋)}, Λ = ∪[2^n − r_n, 2^n + r_n] with r_n/2^n not bounded below (C_Λ is then not large by Kulikov–Saucedo–Tikhonov): a Riesz product over a long block of exponents n gives Σ|f̂(2^n)| ≤ 4‖P_Λf‖_∞ on every second n of the block, so the dual condition fails, and by the next remark (A_θ) fails for every θ. Consistent. *Spaces between L² and L^∞* (L^p, Lorentz, Orlicz): (A_0), large by [N97].
*General remark (proof).* If X satisfies (A_θ) for some finite θ, also θ ≥ 1, then Nazarov's dual condition (D) of N141 holds for every system with (B) and ∫|ψ_j| ≥ β: given b with Σb_j² = 1, [N97] gives f_0 with ‖f_0‖_∞ ≤ 5β^{−2}, |(f_0,ψ_j)| ≥ b_j; take g ∈ X with ‖f_0 − g‖_2 ≤ 1/2 and ‖g‖_X ≤ 5β^{−2}A(10β^{−2})^θ; then Σb_j|(g,ψ_j)| ≥ 1 − 1/2. So a space with (A_θ) for which (D) fails does not exist, and *a space with (A_θ), θ ≥ 1, that is not large would refute the conjecture N141*. Theorem 2 excludes this for θ < 1. The restriction θ < 1 comes from the first-order loss Mδ_i in Step 1: to repair coefficients of size s the functional must be known up to s², so functions of height s must be approximated with relative error s, at the cost s^{1−θ}. The loss is of first order in general, because Σε_ja_jψ_j is only in L² and the box is active on a small set. For orthonormal systems bounded in L^s, s > 2, every finite θ suffices, by the theorem of de Leeuw, Kahane and Katznelson. For general systems I do not know whether θ < 1 can be removed.
*N141, N142.* Let X satisfy (A_θ), θ < 1, and ‖f‖_X ≥ c_0‖f‖_p for some p > 2 (for U(𝕋): p = ∞, c_0 = 1). For every system with (B) the following are equivalent: (i) X is large; (ii) (D); (iii) the finite subsystems are solvable in X with one constant; (iv) inf_j‖ψ_j‖_{X*} > 0; (v) inf_j∫|ψ_j| > 0. Proof: (i)⇒(ii),(iii) by [N97, Part 1] (one constant serves for all (a_j)); (ii)⇒(iv) and (iii)⇒(iv) by looking at one index; (iv)⇒(v) since ‖ψ_j‖_{X*} ≤ c_0^{−1}‖ψ_j‖_{p'} and ‖ψ_j‖_{p'} ≤ ‖ψ_j‖_1^{1−t} with some t < 1, because ‖ψ_j‖_2 ≤ 1 and p' < 2; (v)⇒(i) is Theorem 2.
So for X = U(𝕋) and all Bessel systems the answers to N141 (duality) and to N142 (finite subsystems) are yes. This is worth recording, since [N97, Part 1] names U(𝕋) as the exceptional space for which the dual problem is hard. The general questions N141 and N142 are not touched: Theorem 2 says nothing about spaces that do not approximate L^∞ in this sense. The statement on the sheet N142 "a single general system, already for U(𝕋)" is no longer open.

## 5. Numerics (evidence only; `code_audit_A/`)

- `constants.py`, `constants.out`: all identities and inequalities of Section 4 (exact arithmetic).
- `lemma3_search.py`, `lemma3_search.out`: random search with hill climbing for a counterexample to Lemma 3(b) on finite probability spaces (1–6 functions, 3–9 atoms of very different masses, exact global maximum by enumeration of signs, holes in w, several penalties). Smallest ratio |(F_*,ψ_j)|/a_j found: 2.27. Control runs with weakened hypotheses (penalties 4β², or a bad set of measure 4β²) give ratios 0.12 and 0.00, so the test can see failures.
- `scheme_mp.py`, `scheme_mp.out`: the complete scheme with the constants of the proof in 60-digit arithmetic, 5 functions, 18 atoms with masses down to 10^{−40} (so ψ_j is unbounded, the errors h_i = f_i − f_i' exceed the box on some atoms and holes w_i < ρ_i occur), four adversarial choices of the errors, 22 or 36 stages, 40 runs. All inequalities of Steps 1–4 hold; the bounds (β), (γ) are used up to at most 10^{−3}, ‖f_i‖_2 ≤ 0.5η_iρ_i.
The constructor's simulation (`code_A/`) was read; it tests what it says.

## 6. Literature and novelty

Searches on 22 December 2026 (in addition to the sweeps of 6, 20 and 21 December, whose lists I read):
- *Works that cite [N97] or Lust-Piquard 1997* (zbMATH reference search, 9 documents; OpenAlex, 1; OpenCitations, 7; web): Lust-Piquard 1997; Ball's handbook chapter 2001 and his complex plank paper 2001; Green (spectral structure of sets); Lust-Piquard–Xu 2007; Davidson–Donsig 2007; Ajjanagadde et al. 2019 and the thesis of 2020 (coded apertures); Bochkarev 2021; Müller–Tomilov 2021; Ambrus 2023; Chelidze–Chobanyan–Giorgobiani–Tarieladze 2024; Esser–Jaffard–Vedel 2024; Saucedo–Tikhonov, J. Anal. Math. 158 (2026) = arXiv:2503.14133; Verreault's survey, Bull. LMS 58 (2026), §5.3; Kulikov–Saucedo–Tikhonov, arXiv:2605.06025; Bakaev–Yehudayoff, arXiv:2609.30409. I looked at the passages that cite [N97] in Ambrus, Saucedo–Tikhonov, Kulikov–Saucedo–Tikhonov, Verreault, Bakaev–Yehudayoff and in the thesis. Those about function spaces treat the characters only; none treats U(𝕋) with a general Bessel system.
- *Works that cite [Ki95]* (zbMATH, 16; OpenCitations, 16): correction theorems and interpolation (Anisimov–Kislyakov 2005, Stolyarov 2012, Kislyakov–Zlotnikov 2020, Kislyakov–Perstneva 2021, Tselishchev 2024, Rutsky 2024), factorization (Chalendar–Esterle 1998), systems of translates (Šikić, Slamić, Saliani, Radha). By their titles and abstracts none is on the coefficient problem.
- *Queries.* arXiv: "coefficient problem" with Bessel (1, irrelevant), with Bang (0), with plank (0), with Nazarov (0); "uniformly convergent Fourier series" (6); "correction theorem" with Fourier (4); "plank theorem" (14), "plank problem" (21), "plank" in math.FA and math.CA since June 2025 (4; the full texts do not mention the question); Kahane–Katznelson–de Leeuw (1); the papers of S. V. Kislyakov and B. S. Kashin on arXiv; "variational principle" with "Fourier coefficients" (0); "question of Nazarov" since 2020 (0). Crossref, 7 queries; zbMATH, 10 queries; 11 web searches (one in Russian, one for MathOverflow). Nothing on the question.
- *Not seen:* S. V. Kislyakov, Banach spaces and classical harmonic analysis, Handbook of the Geometry of Banach Spaces, Vol. 1 (2001), 871–898 (no access). It appeared after [N97] and should be looked at before a publication; the survey of 2026 and the papers of 2025–26 quoted above report no answer.

**Verdict: new as far as I can tell** — Theorem 1, the Corollary, and Theorem 2. Known ingredients, correctly credited in the target: the maximization of Σa_j|(F,ψ_j)| minus a quadratic functional is Bang's method in Nazarov's form (his Φ_B(f_ε) is the maximum over F ∈ B of 2(F,f_ε) − ‖F‖², so F_1 is his solution for L^∞ up to scaling); the correction theorem is Kislyakov's; quadratic penalties centred at almost maximum points are from Ekeland and Borwein–Preiss. New is the iteration in shrinking boxes, which replaces the weighted sum of functionals in [N97, Part 3] and makes the logarithm summable.
Since the question is well known in the field and the proof is short, unpublished knowledge cannot be excluded; I found no trace of it.

## 7. Fixes (wording only)

- **F1** (Sections 1, 12). Say what "uniformly convergent" means: S_{k,l}f → f uniformly as k → −∞ and l → +∞ independently. Add that the result holds a fortiori for symmetric partial sums.
- **F2** (Section 12, "This is Nazarov's argument for L^∞"). Read "a variant of Nazarov's argument": he changes one sign in Σε_ja_jψ_j and compares the projections; here the maximum point F_* itself is moved by ±sτ.
- **F3** (Sections 9, 12, "What remains open"). Read: "The best power of β (for real F it lies between β^{−2}, by Nazarov's two-point example transferred to two half circles, and β^{−3}log(2/β)); whether (A_θ) with θ ≥ 1 is sufficient; the general questions N141 and N142. For X = U(𝕋) and Bessel systems both N141 and N142 now have a positive answer."
- **F4** (Section 8.7). The remark about "the project's earlier notes" does not belong in any public text; it is not needed.

Optional additions (mine, each a two-line consequence; checked by me only):
- **S1.** By [Ki95, Theorem 1] the hypothesis of Theorem 2 holds, with log(1/δ), for every space with his properties A1 and A2 on a probability space (intersected with L²); by [Ki95, Corollary 1], for example, for the space of f ∈ L^∞(E), E ⊂ ℝⁿ of finite positive measure, whose convolutions with finitely many Calderón–Zygmund kernels are bounded. So these spaces are large with respect to all systems with (B) and (N_β) on E.
- **S2.** (Support problem.) Let E ⊂ 𝕋 be measurable and ∫_E|ψ_j| ≥ β for all j. Since |G| ≤ |F| in [Ki95, Theorem 4], Theorem 2 applies to {f ∈ U^∞: f = 0 off E} on E with normalized measure: there is F with bounded partial sums, F = 0 off E, |(F,ψ_j)| ≥ a_j. (With U^∞, not U(𝕋): the Poisson means destroy the support.)

## 8. Wording I accept on the sheet

Head: "verified (passed hostile audit and blind reconstruction) --- solved: yes. For every finite or countable system of real functions ψ_j ∈ L²(𝕋) with ‖Σc_jψ_j‖_2 ≤ (Σc_j²)^{1/2} and ∫_𝕋|ψ_j| ≥ β > 0, and all a_j ≥ 0 with Σa_j² ≤ 1, there is a real F with uniformly convergent Fourier series, |(F,ψ_j)| ≥ a_j for all j and ‖F‖_U ≤ C_0β^{−3}log(2/β), C_0 absolute. So under the Bessel inequality U(𝕋) is large if and only if inf_j∫|ψ_j| > 0."
General theorem: as in Section 12 of the target ("More generally, …"), with F1–F3. "New as far as we can tell." The only deep input, Kislyakov's correction theorem, must be named in the head or directly after the theorem.
All earlier partial results of the sheet are special cases: disjoint blocks with n functions each (divide by √n; the number K of intervals no longer enters), the criterion with test functions and uniformly minimal systems in L^q, q < 2 (their hypotheses give inf∫|ψ_j| > 0 by interpolation with ‖ψ_j‖_2 ≤ 1), bounded orthonormal systems, the logarithmic loss. The reduction to finite systems is no longer needed for N139 (it stays on N142 as item (vi)).

## 9. Sentences elsewhere that call the question open

- `problems/N140-*/problem.tex`: line 37 ("is still unproved" — true at the time of the source; add "see N139 for the answer"), line 53 ("Related open question"), lines 121–122 ("Nazarov's question about U(𝕋) … is not addressed").
- `problems/N141-*/problem.tex`: line 55 (U(𝕋) as the exception), line 98 (paragraph "Open": U(𝕋) can be added to H^∞ and the disc algebra), line 92 (item (vii), no change needed).
- `problems/N142-*/problem.tex`: line 29 (head), line 49 ("open in general (e.g. for U(𝕋) with other systems …)"), line 77 ("Natural test cases are U(𝕋) and …").
- `paper/hinf-large/main.tex`: lines 901–904, Remark "The space U(𝕋)" ("is not addressed here … We do not know a description of this kind"): still true, but a reference to the answer should be added in a later version. `paper/large-spaces/main.tex`: line 75 only reports the source; no change needed.
- `catalog/openness/E1_uncertainty.md`: blocks P014-Q1 (status lines 342–347 and the last line of 22 December) and P014-Q4 (last sentence "already for U(𝕋)"). `OPEN_STATUS.md`, `README.md`, `REPORT.md`, `STATE.md` are generated from the index. `catalog/papers/P014.md`, `CATALOG.md`: statement of the problem only.
- Index entries N139, N141, N142 (`problems.yaml`; the drafts in `/tmp/coord/hold/` say "Open: a single general system, already for U(𝕋)").
