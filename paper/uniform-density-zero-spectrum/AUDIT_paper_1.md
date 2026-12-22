Curated by Paata Ivanisvili

# Paper audit 1 — `paper/uniform-density-zero-spectrum` (N161), draft 1

*A function with support of finite measure and spectrum of uniform density zero.* Audited file: `main.tex`, md5 f62bc7b28ce7e754944c16a339c26422 (unchanged at the end of the audit), `main.pdf`, md5 3d9182e1ba69e16d223ec37feca721cd, 18 pages. Tuesday 22 December 2026. The file of the second paper audit and the files of the parallel checks of Theorems 1–3 were not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 13.** All numbered statements are correct as printed and all proofs are complete. The fixes concern wording, one constant with two meanings and a few places where half a sentence is missing. The paper can be merged with `fixes.diff` as it is.

| Statement | Checked before | This audit (every line of the printed proof) |
|---|---|---|
| Theorem 1 (every measurable f, uniform density zero) | target: only the weaker form | proof complete and correct |
| Theorem 2 (Schwartz functions, arbitrarily slow growth) | target: f with compact support, f ≠ 0 | proof complete and correct |
| Theorem 3(a) (Schwartz function F, power of log R) | no | proof complete and correct |
| Theorem 3(b) (at least c log R for smooth functions) | no | proof complete and correct |
| Proposition 5.1 (small changes, almost indicator functions) | no | proof complete and correct |
| Theorem 4, Corollary 7.2, Proposition 7.1 | target, twice | correct; also the new last lines (every x ∈ Q) and Remark 7.3(c) |
| Lemmas 2.1–2.4, 3.1, 4.2, 6.1, Propositions 4.1, 4.3, Corollary 4.4 | partly | correct |
| Remarks 7.3, 8.1, 8.2 | no | correct |
| Remark 8.3 (pulse trains) | – | a sketch without proof; should be called a sketch (fix 11) |

`code_audit1/fixes.diff`: 13 fixes, tested on a copy (`patch -p1`; compiles without warnings and without overfull lines, 18 pages). `code_audit1/optional_which.diff`: one optional remark, to be applied after `fixes.diff`; it needs a second check (Section 5).

## 2. Line by line

**Lemma 2.1.** Σa_k = π²/24 < 1. The number of factors with a_k|x| ≥ 2 is ⌊(|x|/8)^{1/2}⌋. Supports and values of κ, ψ̂, ζ: right. ∫χ_{1/2} = 1 gives the partition of unity.

**(2.1), (2.2), Lemma 2.2.** 3 < π. The two integrals in (2.3) agree (substitution x = m+y). (2.5): the first bound has the weight in j, the second one in m; geometric mean. The Fourier series of û(x)κ(x−m) on |x−m| < π and the multiplication by ψ̂(x−m): right. The two sides of (2.4) are continuous, so (2.4) holds for every t.

**Lemma 2.3.** |t|^{1/2}+|j−t|^{1/2} ≥ ⅓(T^{1/2}+|j|^{1/2}+|t|^{1/2}) for |t| ≥ T. For |m| ≥ 8 and |x−m| ≤ 1: |x|−3 ≥ |m|−4 ≥ |m|/2; the factor T is absorbed, since T^{1/2}(|m|/2)^{1/2} ≥ ½(T^{1/2}+(|m|/2)^{1/2}). Right.

**Lemma 2.4.** Bernoulli: (1−1/(24M))^{2M} ≥ 11/12. Off (−ε,ε): |D| ≤ π/(Lε) ≤ ½. Right.

**Lemma 3.1.** L ≤ 16πT/η+1 ≤ 52T/η, M ≤ 2T, 1/ε ≤ K. (3.5): G_n = Σv_kθ_{n−k}, |v_k| ≤ 1; for |n| > K, H_n = −G_n, geometric mean of the two bounds; for |n| ≤ K the bound sup|H| ≤ CK4^{−M}. Number of integers k: ≤ 3Tλ/π+1 ≤ 2Tλ, since Tλ ≥ 3; so |{b ≠ 0}| ≤ 2Tλ·4ε/λ = η. Derivatives of ψζ(·/T) are bounded uniformly in T ≥ 1. Nothing except b depends on λ. The identity (3.2) and the bounds were also tested numerically (Section 6).

**Section 4.1, Proposition 4.1.** Σ_n(1+|n|)^{−2} = π²/3−1. (4.4) is what one gets from (3.2) at t−j_p. μ_{p_i} depends on λ_1,…,λ_{i−1} only (induction). (4.10): A_N = (A_{N−1}∖{p_N})∪{p_Nq}, disjoint, because a child has one parent and stands after it. F+Σ_{i≤N}h_{p_i} = Σ_{A_N}g_p−Σ_{i>N}B_{p_i}, and A_N ⊂ {p_i: i > N}. Dominated convergence with the weight Ξ. In (c) the union is locally finite, hence closed. Right.

**Lemma 4.2, Proposition 4.3, Corollary 4.4.** The sum in (4.11) is ≤ C(T²/η)^{12}e^{−c_2T^{1/2}} = C·C_1^{24}y^{144}e^{−c_2C_1^{1/2}y}. Exponents: η_p^{−2}·η_p^{−3} = η_p^{−5}, η_r³·η_r^{−5} = η_r^{−2}. (4.14) by induction from (4.2). Uniform convergence by the M-test. Right.

**Section 5.1 (Theorem 2).** (5.2): Σ(1+|j|)^{−12+4+6}. (5.4) holds for all large λ_i. (5.6): at most n_i intervals from X_1,…,X_i, and the other centres have distances ≥ 2π+ρ_{i+1}. With i maximal such that ρ_i ≤ 2R: 2π(n_i+2) ≤ ½ω(R). The reduction to complex F (Q∪(−Q), factor 2) is right.

**Section 5.2 (Theorem 1).** *Order of the choices:* δ_n first; then the bound (4.15) for Ψ_{n,l}, which depends only on δ_n; then f_n, hence d_n and Y_{n,l}; the frequencies last. This is consistent. (5.7): uniform continuity near the support, and |φ_σ(s)| ≤ C_Bσ^{B−1}|s|^{−B} away from it. The Fourier series of S_{n,l} (Poisson) and the constant in (5.9), independent of D: right. *Step 3:* the distance of Z_x and Z_{x′} is at least max(ν,ν′); 1+π < 5. *Step 4:* the number N_0 depends on ν_0, but it is finite and disappears for R → ∞; then ν_0 → ∞ for fixed n_0 (d_\* is fixed), then n_0 → ∞. Right.

**Proposition 5.1.** (a) without the correction of f_1, whose spectrum is compact. (b) N_{12}(f−f∗φ_σ) → 0: the part with f̂ because φ̂(0) = 1, the part with f by the mean value theorem and the decrease of f′. (c) right, F has values in [−δ/2, 1+δ/2].

**Section 6.1 (Theorem 3(a)).** Lemma 6.1: η_{pq} ≥ cη_p³T_p^{−4}S_{pq}^{−12}, 3·43+48 = 177, S_p ≤ (S_{pq}/c_3)^{1/6}, 177/6 = 29.5, 41.5 < 43. T_p²/η_p ≤ S_p^{67}. The factor e^{−2(S_{pq}−S_p)} is used once for S_p^{67} and once for the claim, with the same constant C. S_0 depends only on f, δ, a. Choice of λ_i: 2K_i·#Y·2τ ≤ CS_p^{67+110}e^{S_p^{1/2}/2} < Λ_i. (6.6): S_p^{67} ≤ CS_{pq}^{11.2}, e^{S_p^{1/2}} ≤ e^{CS_{pq}^{1/12}}. Schwartz bounds: e^{−S_p} against e^{2dS_p^{1/2}}. Counting: ρ_{i+1} > 2R, n_i ≤ C(2 log 2R)^{220}. Right.

**Section 6.2 (Theorem 3(b)).** Nazarov's inequality with an absolute constant; the normalization of the Fourier transform changes only the constant. |Σ_R| ≥ (2s log R+log c_F)/(C_N|S|). Right.

**Proposition 7.1.** F_{k,I}²−F_k² is small in L¹, uniformly in k. For M ∉ I with f_M = 0 the linear term disappears in the limit, as it should. Φ ∈ L²(𝕋^∞;H¹(ℝ)). Right. In the application the index N = N_p+ke_p determines p and k (the last nonzero entry), so (b) is possible although every p has infinitely many children.

**Theorem 4.** Step 1: the four cases for z; F_r² and F_r have the same Fourier transform. Step 2: G_r(t) = F_{−r}(t+r). Step 3: right; 1 and √2 give β = 0 a.e., and the last lines give it for every x ∈ Q. Corollary 7.2: right; the two forms of the hypothesis are equivalent (Q = −Q gives λ(x)+λ(−x) = 2λ_0, so Q ⊂ (Λ−λ_0)+[−W+|λ_0|, W−|λ_0|]). Remark 7.3(a): v is continuous, and v(r) ≥ v(nr)/n. (b): right. (c): if all F_r were translates of 1_S, then r(α(x)−cx) ∈ 2πℤ for all r, so α(x) = cx; hence a set as in (c) is a counterexample for [JK, Problem 2(b)].

**Section 8.** Remarks 8.1, 8.2 right. The components have bounded lengths if D\* < 1. The Poisson formula in Remark 8.3 is right.

## 3. Issues (all MINOR; exact replacements in `fixes.diff`)

1. After Theorem 2: "the order of growth is the best possible" – there is no order of growth in the theorem. New: "In this sense Theorem 2 is the best possible."
2. After Theorem 2: "In general this is possible only if F is large" – give the reason: ∫F = 0, so sup|F−f| ≥ δ^{−1}|∫f|.
3. Section 1.3: "In these theorems the new function has a uniformly convergent Fourier series or integral" is not exact for [KP], where the partial Fourier integrals are uniformly bounded (their Theorems 1.3, 1.8).
4. Section 1.5: Ψ grows *at most* like a power of |t|.
5. Section 2.2: "admissible" is the same as "Schwartz function"; say so.
6. Section 5.2, Step 2: the letter C_1 is the constant of Lemma 4.2; use C′ and say on what it depends.
7. Lemma 6.1: (4.14) was proved for other numbers T_p, and 𝒫_r was defined only inside another proof; say that (4.14) uses only (4.2).
8. Section 7.1: give an explicit condition that ensures (a).
9. Theorem 4, Step 3: "and this tends to 0" refers to the wrong side of the inequality.
10. After Problem 2: by Theorem 3(b) the growth is larger than log R, not only "between".
11. Remark 8.3: call it a sketch on which nothing depends.
12. Section 1.5: the spectrum of the left side "consists of" finitely many intervals; correct is "is contained in" (g may have a smaller spectrum).
13. Abstract: "none with ω(R) = o(log R)" is weaker than Theorem 3(b), which gives "none with ω(R) = O(log R)".

## 4. Citations and credit

Opened today: Nazarov–Olevskii (theorem, construction, remark; the quotation is exact), Amit–Olevskii (Theorem 1), Jaming–Kolountzakis (Lemma 2.1, Problem 2(b), Proposition 2.7), Kozma–Olevskii (Theorem 1), Kislyakov–Perstneva (introduction, Theorems 1.3, 1.8), Aleksandrov 2008 (Theorem 5.12, with Π = ℝ, and its proof), Olevskii 1985 (Section 1; it confirms the sentence on Arutyunyan), Ivanishvili–Kislyakov 2010 (introduction). All are quoted correctly, except for the point in fix 3. [Iv]: Theorem 1, Problems 1 and 3 have these numbers.
Not opened: Nazarov 1993 (Section 3.5 and the inequality are quoted as in the companion paper, where they were checked against the Russian original), Bourgain–Brezis–Mironescu (Theorem B.1), Kislyakov 1984, 2018, Benedicks, Kargaev–Volberg (their results are quoted as in Nazarov–Olevskii and Kislyakov–Perstneva).
Bibliographic data: all DOIs were compared with Crossref; they agree (Aleksandrov: pages 327–374 by the publisher's page).
*Earlier work.* Web searches of 22 December 2026 (uniform density of the spectrum, support of finite measure, correction theorems, annihilating pairs): no earlier answer to the question. Related, not needed in the paper: arXiv:2609.20805 (Kozma, Nitzan, Olevskii and others, completeness of exponentials on sets of finite measure).
The abstract and the introduction claim nothing beyond the theorems. House style (author line, acknowledgment, pdf data): in order.

## 5. Optional remark (`optional_which.diff`; needs a second check)

On Problem 3. (i) The proof of Theorem 2 uses only N_{12}(f) < ∞, so it covers all f with compact support and 24 continuous derivatives. (ii) The function F of this proof has an integrable Fourier transform: ‖ĥ_p‖_1 ≤ Cα_pV_p(0) ≤ Cα_pT_p²/η_p, and Σ_pα_pT_p²/η_p ≤ CΣ_r|c_r|η_r^{−2} < ∞. (iii) By [Ol, Theorem 2.1] with p = 1 there is a Hölder continuous function (order ½) that coincides with no absolutely convergent Fourier series on any set of positive measure. So for some continuous f with compact support no function F with integrable Fourier transform is equal to f off a small set, and Problem 3 needs another method. The diff contains the complete proof.

## 6. Numerical checks

`code_audit1/check_steps.py`, output `check_steps.txt` (not used in any proof): (2.2) to 10^{−13}; (2.4) for u_T with T = 3 to 7·10^{−5} (truncated sums); Lemma 2.4 for three pairs (L,M); the identity (3.2) for η = 1, T = 3 and λ = 1, 3.7, 41 to 5·10^{−3} at sup V = 275 (the size of the truncation error), |{b ≠ 0}| ≤ 0.33 ≤ η; Σ_lf_{n,l} = f_n to 10^{−15}, and the constant in (5.9) does not grow with D.
