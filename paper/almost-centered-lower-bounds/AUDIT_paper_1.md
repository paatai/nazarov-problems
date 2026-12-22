Curated by Paata Ivanisvili

# Paper audit 1 — `paper/almost-centered-lower-bounds` (N029), draft 1

Tuesday 22 December 2026, 06:59–07:19 PT. The report of the other auditor was not opened.
Audited file: `main.tex`, md5 f7157c844c52eacd46ab63b4855bbe1e (938 lines, 18 pages), the same at the start and at the end.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 6. All theorems, propositions, lemmas and remarks are correct as printed, and all proofs are complete and correct. The paper claims nothing beyond its theorems.

`code_audit1/fixes.diff` (`patch -p1` in the folder, md5 1a39e89300b5008e64f9b85c07bbbeb2): all fixes. The patched copy compiles three times without warnings, undefined references or overfull boxes, 18 pages.

## Issues (all MINOR; exact texts in `fixes.diff`)

**m1. End of Section 1.3.** "The problem sheet contains the first three of them": outdated. Since 06:53 PT the sheet also has Theorem 4 (item (xvi)). New: "the first four".

**m2. Proposition 4.1, Step 4.** The formula P_{ρ²}f − f = ½∫₀^{ρ²}ΔP_sf ds holds in L^p as an improper integral at 0; the integrand is only O(1/s). After A_ρ is applied the integral converges absolutely, as the paper says later. Added: "the integrals are improper at 0".

**m3. After Theorem 4.** "p₀(K) = ∞ does not happen for bodies close to a ball": it is also known for products of a Euclidean ball of dimension d ≥ 3 with another body (then p₀ ≤ d/(d−2), Proposition 5 of the companion paper on the centered operator). Added.

**m4. 1.2, ε*_K(p,0) > 0 for p < p₀(K).** Only a companion paper is cited, but the abstract uses this fact ("no decay as λ → 0"). The reason is one line: apply the inequality for q > p to f^{p/q} and use (2.2). Added; the citation stays.

**m5. Open problem (2), the exponent n/(n−2) for balls.** The sheet has a further result that passed both checks (item (xv)): for radial functions that do not increase with |x| the order is exactly λ. One sentence added.

**m6. Two missing credits.** (a) Lemma 2.4: the proofs with Brownian motion under the Lebesgue measure and reversed time are Rota's argument; the survey of Deleaval, Guédon and Maurey has them in Sections 1.3, 1.4 and 2 with the same martingale. The paper only says "well known". (b) 1.3: "We compare them with the heat semigroup" reads as new; Gaussian kernels are used in Bourgain's paper on cubes, see Section 8 of the survey. One sentence added in each place.

## Proofs: line-by-line check

I derived every step again. "Correct" means: complete and correct as printed. In the second column: how often the statement had been checked before.

| Statement | Before | Result |
|---|---|---|
| Lemma 2.1, Lemma 2.2 (own proof), Lemma 2.3 | — | correct; all constants free of n and K |
| Lemma 2.4 (Brownian proof), Lemma 2.5 | — | correct |
| **Prop. 3.1** (gain by a shift) | twice | correct |
| **Prop. 4.1** (small oscillation) | twice | correct |
| **Theorem 5 ⇒ Theorem 1** | twice; the inradius once | correct, also with ϱ_K |
| Remark 5.1 (a)–(c) | not | correct |
| Lemmas 6.1, 6.2, **Theorem 2** | twice | correct |
| Lemma 7.1, **Theorem 3(a)** | twice | correct |
| **Theorem 3(b)** for all K; balls and p = n/(n−2) | not (new); twice | correct |
| Lemma 7.2, **Theorem 3(c)**, sharpness of (1.4) | twice | correct |
| Lemmas 8.1–8.3, Prop. 8.5, **Theorem 4** | twice | correct |
| Lemma 8.4 (new proof) | not in this form | correct |
| Remark 8.6 | once | correct |
| **Lemma 9.2, Prop. 9.1** | not | correct |

**The points of the order and of `STATUS.md`.**
1. *Shift (Prop. 3.1).* w and −w have the same law, so I₁ = −½E∫(W(x+rw)−W(x))(u(x+rw)−u(x)); both factors are bounded through (2.6), with the Hilbert–Schmidt norm, so no trace and no factor n appears. v may depend on x and t, because (3.1) holds for every admissible v. ‖v‖_K ≤ μr/ϱ_K ≤ λr. I₃: Lemma 2.3(iii) with |v| ≤ √t. The integration over t needs 𝓑 < ∞ (Lemma 2.5(i)) and p ≥ 3 (a square function and a power p−3 ≥ 0). With ε = μ/(2C_p) the factor is μ²/(4C_p).
2. *Doob's inequality (Prop. 4.1, Step 1).* E[m_T; m* ≥ α] = αP(m* ≥ α) for all α > m₀ outside a countable set: here continuity is used. Integration against (p−1)α^{p−2} gives exactly E[(m*)^{p−1}(m*−m_T)] = (E(m*)^p − m₀^p)/p. (4.1) follows with ‖m*‖ ≥ ‖f‖ in both terms. ‖P_Tf‖_p → 0.
3. *Comparison with the heat semigroup (Step 4).* The decomposition (4.3); R_σ is bounded on L^{2p} by Lemma 2.3(ii) and has the norm C√σ/ρ on L² by Lemma 2.2; 1/p = (1−θ)/(2p) + θ/2 gives θ = 1/(p−1); Hölder's inequality and the summation over k are right. This is where p > 2 is used.
4. *Dimension and body.* Only Borell's lemma, the inequality of Burkholder, Davis and Gundy for scalar martingales, Doob's inequality and Lemma 2.2 enter. None of the constants depends on n or K.
5. *Exponent 2max(p,3).* p ≥ 3: ‖f+h‖^p ≥ ‖f‖^p + ‖h‖^p. p < 3: f^{p/3} in L³ gives λ⁶.
6. *Theorem 2.* (6.1) uses only that S is convex and that the slabs are periodic in x₁: at most L intervals on every line, error Lδ, for every K. The limit δ → 0, then ε → 0, is right, since the sets {M1_G ≥ s} are bounded.
7. *Theorem 3(a).* 2^p·16κ5ⁿ(8/5)^p = ½; both uses of Vitali's lemma are correct (radii bounded for fixed k; factors 4 → 20 and 2/5 → 2). F_k = f_k where f ≥ 2^{k+1}. c(n,p) does not depend on K, because (7.1) is a normalization by a linear map.
8. *Balls.* Theorem 3(a) and (c) give the exact order λ² for p > n/(n−2). For p = n/(n−2): ∫u_R^p = |B|(1+n log R), the part |x| ≥ 2R is O(1), so ε* ≤ (1+λ)ⁿ − 1. The paper says correctly that the order at this exponent is open.
9. *C³ boundary.* d ∈ C³ and T ∈ C², so Ψ = dTχ(d) is C² up to the boundary with inner normal derivative τ; the sign in (8.4) is right.
10. *Polytopes.* Hoffman's theorem gives (8.5); the cut-off near the faces of dimension n−2 costs O(λs) → 0, so ΔΨ_t has no singular part there. Lemma 8.4: 1/D_t ≤ 1/dist(·,P), two-dimensional integral over |y″| < s; comparison of the potentials for |ξ| ≥ 2R and |ξ| ≤ 2R. Prop. 8.5: Λ is chosen after the constants, and C/Λ ≤ c_θ/2.
11. *Compactness (Section 8.4).* (8.9) at the point x_j outside Y_j; relative compactness in L¹(RK) from the self-adjointness of A_s; F̂(0) ≤ 1; the averages over v_j + K converge.
12. *Lemma 9.2.* Moments of ζ, exponent C₁ν/s², J₁ ≤ 3ν, J₂ ≤ 1 + 3C₂ν; J₃: values at the end points (4e^{C₁/2}ν/n)^{n/2} and e^{C₁}ν^{n/2}, ∫ds/s = ½log(n/4), and n·log n·2^{−n} is bounded. The case n = p = 3 is the only one that is excluded.

**Tests with own code** (evidence only, `code_audit1/`). `check_lemma92.py`: the smallest constant in Lemma 9.2 for |y−z|^{2−n} and for (1+|y|²)^{−(n−2)/2}, three values of α, n = 3 to 160: bounded in n (α = 5/6: between 0.9 and 4.0). `check_cube.py`: Proposition 8.5 for the cube in ℝ³ and F = |x|^{−1/2}: the excess divided by λ² stays below 6 for λ from 0.2 to 0.0125.

## Literature

Opened and compared: Ivanisvili–Jaye–Nazarov (Theorems 1, 2, Corollary 1, Lemma 1, Section 2 with the constant (1+1/((p−1)B(n)))^{1/p}; the quotation from §1.1 is verbatim), Zbarsky (Theorem 1; p₀(K) is his; cube and cross-polytope), the survey of Deleaval, Guédon and Maurey (Poisson semigroup in Bourgain's proof for p = 2), Pan–Dong, Lerner 2026, Kosz et al. (titles, subject). The numbers and hypotheses of all statements that are quoted from the companion papers and from the sheet agree with those texts: Theorems 1, 2 and Proposition 4 of the paper on the centered operator; Theorems A, E, F, I and Sections 11, 12 of the paper on dimension-free bounds; item (ix) of the sheet. In (ii) of 1.3 the range p ≥ 1+λ is right.
Not opened: Borell, Burkholder–Davis–Gundy, Gilbarg–Trudinger, Hoffman, Stein's books, Bourgain, Carbery, Müller, Korry. The statements that are used from them are standard and are used correctly.
Bibliographic data: 17 entries compared with Crossref, no discrepancy. Korry (2001) and Ivanisvili–Jaye–Nazarov (volume and pages) are not complete there.
The credit is fair, and "as far as we know … new" is justified; I know of no earlier dimension-free bound for 0 < λ < 1 and general K.

## Style

Author line, `pdfauthor`, the Acknowledgments sentence (once): in order. No internal jargon, no e-mail addresses, no other names of this project. All references are cited. The text is clear and self-contained; the abstract has 266 words and agrees with the theorems.
