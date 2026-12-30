Curated by Paata Ivanisvili

# Hostile audit: s = 2, growth of reflectionless measures along a sequence of radii (N055)

**Verdict: VALID** for both claims: the Theorem (1 < s ≤ 3, d > s, every g < 2s/3) and Section 3 (g = 2s/3). In particular for s = 2 and every d ≥ 4: R^{−g}μ(B(0,R)) is unbounded for every g ≤ 4/3. No fatal issue, nothing that has to be repaired in the proof; one fix concerns credit, the others are cosmetic. Started Tue Dec 29 09:58:00 PM PST 2026.

Text: `targets/riesz-s2-sequence/constructor_S2.md`, md5 5ae62542b3a670281adf2bc61db33be4. Short names: [JN19] Jaye–Nazarov II; [SF] `paper/riesz-square-function`; [RM] `paper/reflectionless-cubic-identity`; [Gr] `paper/reflectionless-growth`.

## Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| Section 0 | definition against [JN19, Section 2.3]; vacuous for d−1 < s < d; statement is about a sequence of radii only | OK |
| Section 1, (1), (2) | constant 2^s; scaling to Λ = 1 (the pairing is quadratic in μ); negation gives (2) with some A ≥ 1 | OK |
| Step 1 | limit χ → 1 with f(y)χ(x)−f(x)χ(y) = (f(y)−f(x))χ(x)+f(x)(χ(x)−χ(y)) and ∫(1+abs(y))^{−s}dμ < ∞; doubling radii T; c = 0 | OK |
| Step 2 | good radii, L(f) = 0 used once, first good radius, sum of θ(x,2^iδ) by the factor 1/4; bound independent of A | OK |
| Step 3 | K_{s,δ}∗ν = V_δ+χ_R𝒯_δ, tail with (2), weak limit with test functions fχ_R | OK |
| Step 4, representation and (4) | density a(1−a/(s+1))δ^{a−1} recomputed; O(a) from δ > 4R; mean of the exchange gives cosh; sum of the vertices y, z is K_σ(y−z)·(Φ(y)−Φ(z)); exponents 2hi and 1+h−abs(κ); sum over i gives R^{2h}/h | OK |
| Step 4, (5) | order of the limits: b → 0 for fixed a (κ²/h → a/2), continuity of ‖X_h‖ at h = a/2, then a → 0 | OK |
| Step 5, Q_x and ∫Q_x dν = ‖X_h‖² | bracket O(abs(y−x)^{1+h}), both parts absolutely integrable because σ < s | OK |
| Step 5(a), (7) | coordinates, α, decay of ∂_tα at both ends, constants C_1 and K_l from the composition formula, continuation (pole ζ = −1 only for l = 0); own program: closed form for ν = P_l(y)e^{−abs(y)²}dy, l = 0, 1, 2, 3, agreement up to 10^{−9} | OK |
| Step 5(b), (8) | A increasing also through a = −½ (arg(−½+iη)+arg(½+iη) = π); Θ_l > 0 for σ > 1; first bracket of (8) ≥ 0 exactly for σ ≤ 3; numerically on a grid, d = 3 to 60 | OK |
| Step 5(c), (9) | π−Θ_0 ≥ ∫η/(a²+η²)da ≥ cη; Θ_0 ~ 1/ξ and size ξ^{σ−1−d} at infinity; uniform for σ in [s−h_0, s] because d > s and because (8) is strict at σ = s = 3 | OK |
| Step 5(d), (10) | growth of ν_ε with a constant independent of ε (r < ε: density ≤ Cε^{s−d}); Q_x(ν_ε) → Q_x(ν); all terms ≥ 0, Fatou | OK; own program: at a point of the unit sphere S² (singular measure, s = 2) the partial sums of (7) increase to the exact value |
| Step 5(e), (6) | Plancherel in log r for the finite measure abs(y−x)^{−σ}dν; one vanishing moment suffices because of ξ² in (9); C_φ depends on d, s, φ only | OK |
| Step 6, (11), (12) | sum over shells needs s > 1; factor (τ/R)^{1/2}; U_τ on supp ν depends on μ in B(0,6R); iteration with Cη^{1/2}6^g ≤ ½ and 𝒮(R) ≤ CA³R^g | OK |
| Step 6, end | Fatou, F_r constant in r and → 0 by (2), point mass, no atoms | OK |
| Section 3, end point g = 2s/3 | 𝒜(R) decreasing; 𝒮(R) ≤ C𝒜(R)³; three ranges of τ; exponent −2(s/3−a); 𝒜 → 0 | OK |

## The points named in the task

- **Facts from other sheets.** None is used. The text proves the two lemmas of Jaye and Nazarov (Steps 1, 2), the formula (7) and the positivity (8) itself. From outside come only the convolution formula for Riesz kernels and spherical harmonics, Funk–Hecke, Plancherel, Stirling. The warning in Remark 2 is right: [SF, Lemma 4.5] has τ⁴ near 0 for all "good" pairs; ξ² needs the strict inequality, which (8) gives for σ ≤ 3.
- **Convergence for growth r².** ∫abs(x−y)^{−s}dμ(y) diverges logarithmically at x in general and is never used. Every integral has one of the forms: abs(x−y)^{1−s} near x (Steps 1–3), the kernel K_{s,δ} (Step 2), abs(x−y)^{−(s−a)} with a > 0 for the finite measure ν (Step 4), abs(y−x)^{h−σ} with s−σ+h = 2h > 0 (Step 5). At infinity μ enters only through ∫(1+abs(y))^{−s}dμ < ∞, that is through (2) with g < s.
- **Integration by parts at infinity.** There is none for μ. In Step 1 the cut-off f_T produces at most C(η+C_ηAT^{g−s})μ(B(0,2T)), and doubling radii T exist because of (2). The integration by parts in Step 5(a) is in t = log abs(y) for q_l, with convergent integrals in the strip −σ < Re ζ < −1.
- **Test field.** Only scalar cut-offs f_T and f near a good ball are used, and χ_R in Step 3; all are Lipschitz with compact support, and the mean value zero is not needed after c = 0.
- **Uniformity in Λ.** One may take Λ = 1, since the pairing is quadratic in μ. All constants C depend on d, s, φ, Φ only; A enters as A³. The exponent does not depend on Λ, μ, d. The radii R_j and the size of the lower bound do depend on μ.
- **All large R.** The assumption (2) is made for all r ≥ 1, so its negation gives a sequence of radii only. The text says so. For all large R the sheet has b_*(2) = 1/5 for s = 2; this is unchanged.

## The two points that decide the validity, derived again

**1. The energy identity (5) and one vanishing moment.** For a > 0 the kernel K_{s−a} is the mean of K_{s,δ} with the density a(1−a/(s+1))δ^{a−1}, because ∫_0^∞max(ρ,δ)^{−s−1}δ^{a−1}dδ = ρ^{a−s−1}(1/a+1/(s+1−a)). So the uniform bound and the weak convergence of K_{s,δ}∗ν pass to X_a. A weak limit alone gives only ‖V‖² ≤ liminf‖X_h‖², which is the wrong direction; (4) turns it into equality. In (4) the sum over the vertices y, z of a thin triangle is K_σ(y−z)·(Φ(y)−Φ(z)), so one factor 𝗆/𝖬 is gained; with growth s the shells sum to κ²2^{2hi}Σ_j(1+j)²2^{−j(1+h−abs(κ))}, and Σ_i gives R^{2h}/h. With b → 0 the error is C(a/2)R^aν(ℝ^d), which vanishes with a. In Step 5 the coefficient β_0(ξ) is comparable with ξ² near 0: π−Θ_0 ≥ A((d+1)/2)−A((d−σ)/2) ≥ ∫η/(u²+η²)du over an interval of length (σ+1)/2, and k_0(0) ≠ 0. A function φ with one vanishing moment has abs(M(ξ))² ≤ Cξ², so (6) holds for φ(t)t^{s−1} = (t^sΦ)′, and this is the derivative of the density in log r. For σ > 3 and large d the first bracket of (8) is negative, and the proof stops there.

**2. The iteration.** (3) and s > 1 bound V by A R^{g−s} and by Σ2^{−n}∫_{2^{−n}R}^Rabs(U_τ)dτ/τ. The part τ ≤ ηR is absorbed with the factor η^{1/2} into 𝒮(6R), the part τ ≥ ηR costs C_η(AR^{g−s})²·AR^g. So 𝒮(R) ≤ ½6^{−g}𝒮(6R)+C_ηA³R^{3g−2s}; as 𝒮(R) ≤ CA³R^g, the iteration converges, and 3g < 2s forces 𝒮 → 0. This is where 2s/3 comes from. No bound of ∫θ²dt/t (Wolff energy) at small scales is needed; for s = 2 it would be false for planes.

## Issues

**F1 (to be fixed; credit and exact novelty, Section 0).** For non-integer s the stated range is not new and not the best one: [RM, Theorem 3(b)] (`paper/reflectionless-cubic-identity`) has the larger exponent ⅔⌈s⌉ for all non-integer 1 < s < 3 with s < d−1, end point included; for s = 3 all g < 2 are known, by `paper/reflectionless-all-dimensions`, Theorem 1.2 (all d ≥ 4), and by [Gr, Theorem 3(i)] (d ≥ 5). The method (form Q_x for two Riesz transforms of nearby orders, square functions with one vanishing moment, iteration in R) is that of [RM, Sections 3 and 8] and [SF]. Text to add after the Theorem: "For non-integer s ∈ (1,3), s < d−1, a larger exponent, ⅔⌈s⌉, is known [RM, Theorem 3(b)], and for s = 3 all g < 2 are known [reflectionless-all-dimensions, Theorem 1.2]. So in the range 1 < s < d−1 of [JN19, Question 10.4] the theorem is new for s = 2, and for s = 3 at the end point g = 2. The method is that of [RM] and [SF]; new is the passage to equal orders, (4) and (5), which replaces the gain from the distance of s to the next integer."

**F2 (cosmetic).** State both parts together: "Then limsup_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g ≤ 2s/3; in particular for s = 2 and d ≥ 4 there are R_j → ∞ with μ(B(0,R_j)) ≥ R_j^{4/3}."

**F3 (cosmetic, Step 1).** After "let χ increase to 1 in the definition (Lipschitz constants → 0)" add: "dominated convergence applies, because f(y)χ(x)−f(x)χ(y) = (f(y)−f(x))χ(x)+f(x)(χ(x)−χ(y)), and because ∫K(x−y)f(y)dμ(y) = O(|x|^{−s}) for large |x|".

**F4 (cosmetic, end of Step 4).** After "let b → 0 for fixed a" add: "(X_h → X_{a/2} uniformly on supp ν as h → a/2 > 0)".

**F5 (cosmetic, Step 5(c)).** "so sin Θ_0 ≥ cη" → "so, as Θ_0 → π uniformly in σ, sin Θ_0 ≥ cη for small η".

**F6 (cosmetic, Step 5(d)).** After "hence Q_x(ν_ε) → Q_x(ν)" add: "(split at |y−x| = τ with ν({|y−x| = τ}) = 0; outside, p∗ϖ_ε and its gradient converge locally uniformly), and in the same way ∫|y−x|^{−σ−iξ}dν_ε(y) → ∫|y−x|^{−σ−iξ}dν(y) for every ξ".

## Tests against the statement

Planes (s = 2, growth R²) are allowed. The other reflectionless measures found in the project (sums of concentric spheres, `paper/reflectionless-products`, Theorem N; two orthogonal hyperplanes, sheet N060, (34)) have non-integer order s ∈ (d−1, d) and are not nice, because they charge hypersurfaces; so they do not test s = 2, and planes are the only example of order 2 that I know. A finite nice reflectionless measure would violate the theorem with g = 0; none exists by [JN19, Proposition 10.2]. For a measure that is not reflectionless, for example the sphere S², Steps 4 and 5 hold with V = 2πx, and (6) gives no contradiction because V does not tend to 0.

## Comparison with the theorem for s > 2 (repository folder `targets/riesz-all-dimensions-3`)

Its Theorem 3 (2 < s < d, every g < g_s) has g_s = min{4, s+½−(s+¼)^{1/2}} for 2 < s ≤ 7 and (s+1)/2 for s ≥ 7. `paper/reflectionless-all-dimensions`, Theorem 1.2, improves this to g_s = s−1 for 2 < s ≤ 5. Both use the fields |x−p|^{−κ}(x−p) with g < κ < s−1. At s = 2 this leaves only g < 1 = s/2, so the method cannot give an exponent above s/2 there. For 2 < s ≤ 3 the present exponent 2s/3 is larger than the one of the target (1.6972 against 2 at s = 3) and at least s−1, with equality at s = 3. There is no contradiction and neither proof uses the other. The present proof needs σ ≤ 3 in (8); the other one works for all s > 2.

## Does it answer the question; what is still open

It answers the version of [JN19, Question 10.4] for a sequence of radii in the last missing case s = 2, d ≥ 4 (exponent s/2+ε with ε = 1/3). The question as printed, for all large R, stays open for s = 2 and is not touched. For all large R and non-integer s the companion result [RM, Theorem 3(a)] has the exponent 2k/(3s+3−2k), k = ⌈s⌉; its formal value at s = k = 2 is 4/5, more than the 1/5 on the sheet. I did not examine whether the present method gives it.

## Novelty and credit

Three web searches, made between 22:06 and 22:08 (growth of reflectionless measures at infinity; integer order and Wolff energy; lower growth bound and Question 4.10 of Tolsa's survey, Proc. ICM 2026), gave no growth theorem for nice reflectionless measures of order 2. The nearest recent papers, of which I read hypotheses and main statements only, assume growth instead of proving it: arXiv:2609.32179 (cited on N051, N052) assumes μ(B(O,r)) ≥ a_0r^n for all large r, its (1.3); the preprint "Riesz transforms and uniform rectifiability in higher codimension" (24 September 2026) assumes n-Ahlfors–David regularity. A positive answer to Question 4.10 (is every reflectionless measure of growth n flat, 2 ≤ n ≤ d−1?) would give growth R^n for all large R when the Riesz transform is bounded. The search is short, not exhaustive, and I did not look for earlier results in codimension one (s = 2, d = 3; s = 3, d = 4), which is outside Question 10.4.

Credits needed: Jaye–Nazarov I, Lemma 7.1 and II, Lemma 10.1 (Steps 1, 2), [SF] (form and positivity), [RM] (method), see F1.

## Places that change if the result is accepted

- Sheet N055, line 38: in "holds for every $s\in(1,d-1)$, integer or not, except possibly for $s=2$ (when $d\ge4$)" delete "except possibly for $s=2$ (when $d\ge4$)"; line 299: delete the item "The same along a sequence of radii, for $s=2$ (when $d\ge4$)." Line 127: after "For $s=2$ the exponents are those below $1=\frac s2$, and nothing follows." add "(for $s=2$ see the theorem on $1<s\le3$ below)".
- `paper/reflectionless-all-dimensions/main.tex` (now being merged), line 234: "for a sequence of radii only $s=2$, $d\ge4$, remains"; line 1304, open problem (2) "The case $s=2$, $d\ge4$".

## Log

Pacific time, 29 December 2026: 21:58 start; 22:05 all steps derived again and own programs run (`n055_s2_audit_code/`: check_form.py, check_sphere.py with outputs). The text and the companion papers were only read; no blind reconstruction was opened. From 22:06 to 22:10 the citations of this report were compared with their sources; corrected in this pass: the exponent quoted for the target folder, the range for s = 3 in F1, the sentence on other examples, and the novelty paragraph (written before the searches had been made). Automated reader.
