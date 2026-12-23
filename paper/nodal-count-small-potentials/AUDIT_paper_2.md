Curated by Paata Ivanisvili

# Paper audit 2: "Small potentials on the sphere and eigenfunctions with few nodal domains" (N092)

Final version, Monday 21 December 2026, 23:51 PT (first version with the verdict on the main theorems: 23:41 PT). Audited file: `main.tex`, md5 7672f2db797af61fbfd760264b6d9ee1 at the start and at the end (17 pages, compiles without warnings).

**Independence.** `STATUS.md` and the target folder were opened only after the verdict on the main theorems had been written down. The other paper audit was not opened.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 8. Theorems 1, 3, 4 and Corollary 2 are correct as printed, and the proofs are complete and correct. All minor points concern the text around the theorems. `code_audit2/fixes.diff` applies with `patch -p1` and compiles without warnings (17 pages).

## 2. Statements and proofs

Every step was derived again.

| Statement | Verdict | What was checked |
|---|---|---|
| (2.1)–(2.4), Lemma 2.1 | correct | Orbits κ^{-1}(ω); R_a f̄ is the mean of R_a f, hence ‖f̄‖_{C¹} ≤ ‖f‖_{C¹}; c_l = P_l(0) ≠ 0 for even l; X_V(−ω) = X_V(ω). |
| (S1)–(S6) | correct | Compared with Appendix E of Dyatlov–Zworski, version 1.0: E.16, E.17, E.22, E.33, E.42–E.44, (E.2.15). Sign conventions agree. |
| Lemma 2.2, (2.5), (2.6) | correct | Ellipticity off [3/4,3/2]; no loss of mass; the constant 1/4 in (2.6). |
| Lemma 3.1 (two equations) | correct, uniform in t | (i) spectral gap 2n. (iii) G₀ solves the homological equation, since the boundary term 2π·f(ρ)/2π remains and the mean vanishes; Π_n[−h²Δ,Op(G)]Π_n = 0; (1−Π_n)Op(v)Π_n = O(h²/h). Applying Π_n to (ii) gives Π_nVψ = EΠ_nψ after division by t ≠ 0, so no constant depends on t ∈ (0,T]. |
| Lemma 4.1 (Weinstein) | correct, uniform in t | ‖P_n−Π_n‖_{HS}² = O(nh²), rank ≤ 4n+2, so trace norm O(1). The operator Π_nOp(v^m) does not contain t. The limit follows from Schur's lemma, transitivity on S*S² and dominated convergence. |
| Lemma 5.1 (limit measures) | correct | (b) [H_t,B] = t[V,B], again division by t; symbol iΣ∂_jg(ℓ)R_jV; the part (1−X)ψ_k is O(h²) in every H^s_h. (c) X_V has no zeros on ±Γ, so invariant measures are unique up to factors; realness makes ν even and fixes both factors. |
| Proposition 6.1 | correct | Lagrangian graphs, hence closed forms. Division of symbols that vanish at y = y_k (convex square, Taylor). On supp b one has M_k ≥ (ϱ/4)². (h/i)∂_jA = O(h) gives **amplitudes bounded in H¹**, hence compact in L². Modulus: Jacobian \|∂_τV̄(ω)\|. |
| Lemma 6.2 | correct | The convergence is in measure on 𝒢; elliptic estimate with p = 2, then p = 4. |
| Lemma 7.1 (two waves, stability) | correct | At a zero of f: \|sin u\| ≥ s₀, so ∂_uf has a fixed sign on each interval (πm,π(m+1)); exactly one zero; at most ρ+3 components; R₀ = (2ρ+π)/s suffices. Holds for all angles, not only for orthogonal waves. |
| Proposition 7.2, Theorem 4 | correct | IMS localization with r ≥ 1; Faber–Krahn type bound (7.2); at most C₆r² domains per disc and at most 3r+3 per good disc; discs without good points are counted by area. C₀ is absolute. The subsequence does not depend on r, ε. |
| Lemma 8.1 | correct | (a) normalized gradient flow, η ≤ γ/2. (b) the numbers 4m, 5m, 2m₁ are consistent: zeros stay simple, one per interval, and the two slopes differ by at least m. |
| Lemmas 8.2, 8.3, Remark 8.4 | correct | \|φ′\| = \|x₂\|/sin²θ; difference 4(1−E²)x₁x₃/\|x₂\|; both components of the level set are closed curves with non-zero gradient; g_k and V₀ = (8/3)(x₃⁴−x₁⁴) for p = 2 recomputed. |
| **Theorem 1** | correct | Order of choices r, γ, p, η. C¹-closeness is enough because only V̄ and ∇V̄ near the circles enter. f(V̄) = 1 on {2γ < \|b_p\| < 1−2γ}. n₀ depends on V and T only. |
| Lemma 8.5 | correct | The two test vectors lie in x^⊥; on C_x the function b₀ is A+B cos(2θ−2θ₀), and E lies strictly between its extreme values; s = d−2E ∈ (d₁,d₂) gives an ellipse in the open disc. |
| Lemma 8.6 | correct | (8.3) and P_ε recomputed; P_ε(e₂) = (d₃−d₁)/4−3ε/16 > 0 for \|ε\| < d₃−d₁; elimination Y sin²2w = 0. |
| **Theorem 3** | correct | c and ε₀ do not depend on ε, V, t; \|V̄−b₀\| ≤ \|J\|/6. |
| **Corollary 2** | correct | The cone ∪_{s>0} s·{‖V′−V₀‖_{C¹} < η} is open in C¹, hence in C² and C^∞. Theorem 1 with T = s. "δ-poor" concerns *all* real eigenfunctions of an eigenvalue, so the statement holds for **every orthonormal eigenbasis**. N ≤ D−1 by Cheng's theorem and Euler's formula. The upper density statement needs δ < a, as printed. |

**The four items that `STATUS.md` lists as not checked twice.**
1. *Remark 9.1 (t = 0):* proof complete and correct. B maps 𝓗_n to itself, so ⟨[V,B]ψ,ψ⟩ = E⟨Bψ,ψ⟩−E⟨ψ,B*ψ⟩ = 0; all later arguments use only −Δψ = n(n+1)ψ and (3.3).
2. *Lemma 8.1 (b):* proof complete and correct (see the table).
3. *Lemma 8.5:* proof complete and correct (see the table).
4. *Jung–Zelditch and Macià–Rivière:* both opened. The sentence on Jung–Zelditch agrees with their abstract and Theorem 1. The numbers of Macià–Rivière are right (Propositions 2.2, 2.3, 4.2, Theorem 4.3 of the arXiv version).

## 3. Issues (all MINOR; replacements in `fixes.diff`)

| No. | Place | Issue | Replacement |
|---|---|---|---|
| m1 | Section 1.4, last paragraph | "then almost every C_x meets {V̄ = E} in four points" is not true for a fixed E ≠ saddle value: near x₂ = 0 there is an open set of x whose circles do not meet the level set. Lemma 8.5 says the right thing. | "for all x outside a set of small measure" |
| m2 | Abstract | "the perturbation may be a metric or a potential" is wrong wording; and the negative answer concerns individual eigenfunctions. | "one may perturb the metric or add a potential"; "of individual eigenfunctions" |
| m3 | Section 1.3 | "Randomly chosen eigenfunction" can also mean a random linear combination. For long spectral windows and every smooth metric the law of large numbers is then known. The reader should be told. | One sentence with Nazarov–Sodin (2016), Theorem 3, and Sarnak–Wigman (2019), (1.1)–(1.4) |
| m4 | Section 1.4 | Kurlberg–Wigman state in Lemma 6.1 that a constant vanishes. The observation on two waves is in the first proof of that lemma, for orthogonal directions. | "first proof of Lemma 6.1 … for orthogonal η₁, η₂; a linear change of variables gives the general case" |
| m5 | Section 1.4 | The step "two equations ⇒ amplitudes bounded in H¹" is a weak form of a standard characterization. | Reference to Hörmander IV, Definition 25.1.1 |
| m6 | Section 1.5 | Single eigenfunctions with few nodal domains are not mentioned. | Lewy (1977); Haldane (thesis, McGill, 2008), Theorem 3.3, for −Δ+tV with V depending on the degree |
| m7 | Section 2.2 | f ↦ f̄ is the Funk transform, and Lemma 2.1 is classical. | One sentence |
| m8 | Remark 9.5 | The means for Gaussian harmonics come from 12 and 6 samples. | Give the numbers |

House style: author line, pdfauthor, acknowledgment sentence and "as far as we know" are in order. No claim goes beyond the theorems. The paper contains more than the present sheet (Theorem 1, uniformity in t); `STATUS.md` gives the two checks for this, and the proofs were checked here again.

## 4. Citations

All 20 entries exist with the printed data (Crossref; AMS page for the lecture notes). The quotations from the ICM paper (Section 6.5, Theorem 5.7), the lecture notes (Section 4.3, Question 8) and the slides (Question 4) are exact. Cheng's Theorem 2.5 covers (Δ+h)f = 0 with smooth h (confirmed through later papers that quote it). The claims on Aiba–Suzuki, Eswarathasan–Kolokolnikov, Bourgain, Buckley–Wigman, Blum–Gnutzmann–Smilansky agree with the abstracts. Two web searches and an arXiv search found no earlier version of the results.

## 5. Numerical tests (own program `code_audit2/own_test.py`, output `own_output.txt`; evidence only)

The program uses the full operator −Δ+tV on 13 to 17 neighbouring degrees (not only Π_nVΠ_n), matrices from ladder formulas, and a saddle-point rule for near crossings. Nothing is shared with `code/`.

1. *Amplitude law (6.2), which carries the proof and is not tested in the paper.* V = −x₁²+x₃²+x₁⁴, t = 1, n = 150, 150 random points with four intersections, two-wave fit on discs of radius 7/n with the predicted wave vectors: fitted/predicted amplitude has median 1.000 and 10–90 % range 0.996–1.004, including the constant c_*; the logarithms of the ratios a₁/a₂ have correlation 0.999 and slope 1.001. For n = 100 the results are the same for t = 0.001, 1, 10.
2. *Weinstein's formula.* Moments m = 1,…,4 of E_{n,j}(t) against those of V̄, n = 20,…,160, t = 0.001, 1, 10: differences of order n^{-2} or smaller, uniformly in t.
3. *Nodal counts, same V (ε = 1).* D/n² = 0.060, 0.029, 0.013 for n = 40, 80, 160, that is D ≈ 2.1n to 2.4n; the same for t = 0.001 and t = 10 at n = 80. *Control ε = 0 (separable):* D/n² = 0.248, 0.230, 0.233. So the quartic term changes the order from n² to n, as Remark 9.3 says.
4. *Remark 9.5.* For V̄₀ = b₁₀ my program gives, for all 121 functions with n = 60, mean 0.0402 and maximum 0.0656, and for n = 120 (every third function) mean 0.0205 and maximum 0.0331. The paper's output has 0.0402, 0.0656, 0.0203, 0.0331. The numbers quoted in the remark agree with `code/output.txt`.
