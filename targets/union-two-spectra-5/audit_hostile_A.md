Curated by Paata Ivanisvili

# N132: hostile audit of `targets/union-two-spectra-5/constructor_A.md` (Zygmund type inequality for unions of two spectra)

**VERDICT: VALID.** No fatal error and no gap. All claims of Sections 1, 5, 6 and 7 are proved as stated, in particular Theorem 9 and Theorem 13. Two small additions and three cosmetic points (Section 4). The full question (all pairs, mu(E) <= 1/2) stays open, as the text says.

- Text: md5 b7371d49a6213db07afc14e167d4fbfe (version of 00:30 PT), frozen as `n132_A5_audit_version.md`. I had read the version of 00:22 PT (md5 104f3c3d...) before; the diff is three changed lines and the new Section 7.
- Time: 30 December 2026, 00:23–00:58 PT. No blind report was opened. Sheet N132: md5 2f9b34ab50059cff4ccab8851dc3c1ad.
- Programs: `n132_A5_audit_code/` (evidence and counts only).

## 1. Claims

| Claim | Verdict | Remark |
|---|---|---|
| Lemma 1, Remark 1 (many functions -> one function) | VALID | the idea (few bad directions, enlarge E by a shift) is Nazarov's; credit is missing |
| Lemma 2 | VALID | |
| Theorem 1 (transfer) | VALID | constants depend on J, T and the function c_M only |
| Corollary 2 (one spectrum) | VALID | new short proof of Nazarov's theorem, without an explicit bound |
| Corollary 3 (R(K_T) <= R') | VALID | |
| Corollary 4 (graphs on B_4-sets) | VALID | |
| Corollaries 5, 6 | VALID | |
| Theorem 7, Corollary 8 (clusters) | VALID | contains items (ii), (iii) of the sheet |
| Proposition 12 | VALID | key step; own derivation in Section 3 |
| Theorem 9, Corollaries 10, 11 (few special pairs) | VALID | own derivation in Section 3 |
| "Known cases contained in Theorem 9" | VALID WITH ADDITION | issue 1 (growth factors >= 3) |
| Theorem 13, addition for two spectra, Corollary 14 | VALID | own derivation in Section 3 |
| "The question is not solved", no explicit bound | correct | |

## 2. Steps checked

| Step | What I checked | Result |
|---|---|---|
| Lemma 1, Step 1 | measure of the bad translations, Gram matrix, E* of measure >= 1/2, use of (2.1) at m = 1/2 | correct |
| Lemma 1, Step 2 | d constant on (a,b), shift t_n (continuity, mean mu(E)^2), kappa_n -> 0, gain delta/2 | correct |
| Theorem 1 | sum of abs(rho)^2 = 1/N, H_j^(0) = p_j, at most jT terms, recursion for p_J,...,p_1 | correct |
| Theorem 7 | at most K terms, D-part >= c(m) | correct |
| Prop. 12 | 3c/32+eta_0 against c/4-3q_0/N; components with at most J points | correct |
| Theorem 9 | Hall, (6.a), (6.b), 2J classes, (6.c), order of constants | correct |
| Theorem 13 | partition into q^L sets, t*, Lemma 2 at m^2/2, Jensen, Parseval, order eps_1, q -> L, L_2 -> N, eps | correct |
| Addition, J = 2 | H is not positive: only int_E abs(H) <= eps^{1/2} is used; Gamma need not contain -k | correct |

## 3. The points that decide the validity (own derivation)

Let ϱ = N^{-1}Σ|γ_l|², ρ(λ,λ') = N^{-1}Σγ̂_l(λ)conj γ̂_l(λ'), so ϱ̂(r) = Σ_{λ−λ'=r}ρ(λ,λ'), Σ|ρ|² = 1/N.

**A. If ϱ is small on E, its Fourier mass is not on few frequencies (Prop. 12).** Suppose ϱ = h+e with ‖e‖ < η_0, h real with at most 2L frequencies ≠ 0. Let φ ≥ 0 be a polynomial in h that is ≥ ½ where |h| ≤ t/2 and ≤ c/32 where |h| ≥ t. Then ∫φϱ is small: at most t+‖e‖+c/32, because ϱ ≤ t+|e| where |h| < t. On the other hand φ has a spectrum S' whose size depends on L and c only. Each Λ^{(j)} has at most R pairs for each difference; so after removal of q_0 points (their weight in ϱ is at most q_0/N) no two points of the same Λ^{(j)} are joined by a chain of at most J steps from S'. Hence the chains have at most J points (pigeonhole), φ does not see products from different chains, and ∫φ|γ|² ≥ ½Σ_C∫_{|h|≤t/2}|γ_C|² ≥ (c/2)‖γ‖² by the theorem for sets of J points. As |h| ≤ t/2 on a part of E of measure ≥ m/2, this is legitimate. The numbers: 7c/32 > 13c/128. This is the only place where the structure "J sets from 𝒵_R" is used beyond Hilbert–Schmidt sums.

**B. Special pairs live on few frequencies (Theorem 9).** Orient the special pairs such that each point receives at most d (Hall). For a fixed r the partners of the assigned points λ ∈ Λ^{(j)} form a subset of Y_r^j = (Λ^{(j)}−r)∩Λ. Two of these sets have at most R common points, each of weight ≤ 1/N; so fewer than ⌈2/ε_1⌉ of them have weight > ε_1. For all other r Cauchy–Schwarz gives |w(r)|² ≤ 2Jε_1·o(r), and Σ_ro(r) ≤ 2d. So w is small in ℓ² outside boundedly many r, u and v are O(N^{-1/2}), and A gives ∫_Eϱ > η_0. The density condition (a) is used only for the orientation, and (3.1) only for #(Y_r∩Y_{r'}) ≤ R. I tested both inequalities on PG(2,q), q = 2, 3, 5 (`proof_steps.py`).

**C. A uniform set of popular differences is harmless (Theorem 13).** Now ϱ = h+W+e with W ∈ L²_Γ, h with at most L frequencies. On a set 𝔹 of measure ≥ q^{−L} the translates of h differ by at most 2πB/q. For many pairs t, t* ∈ 𝔹 the set E_t = (E−t)∩(E−t*) has measure ≥ m²/2, and there both translates of ϱ are small. So W_t−W_{t*} is small in L¹(E_t), and it lies in L²_Γ; uniformity of 𝓜 makes it small in L²(𝕋). Averaging over t: Σ|g(k)|²|χ(k)−e(kt*)|² ≤ ζ², and |χ(k)| > ½ for at most 8q^L/m² numbers k. So W has its mass on boundedly many frequencies, up to 2ζ, and A gives the contradiction. The bound for ‖h‖ needs Σ_{all r}|w(r)|² ≤ 4Jd, which is B with ρ(Y) ≤ 1. There is no circle: ε_1 and q are chosen from η_0, J, d, m, c_𝓜(m²/4); then L, L_2; then N; then ε.

## 4. Issues

1. **To be fixed (addition), Section 6, "Known cases", growth factors ≥ 3.** Theorem 9 also needs R(Λ_1), R(Λ_2) ≤ R; Corollary 4 proves this only for B_4-sets, and growth ≥ 3 does not give a B_4-set (1+1+1+9 = 3+3+3+3). *Add:* "Also R(Λ_1), R(Λ_2) ≤ 1. A difference of two edge sums has the coefficients 1_e−1_f ∈ {−1,0,1}^V, so it determines e∖f and f∖e. If e∩f = ∅, these sets are e and f. Otherwise they are {a} and {c}, and the common vertex is a common neighbour of a and c, which is unique because 𝒢 has no 4-cycle. For r_a−r_b the claim is clear."
2. **To be fixed (credit), Section 2.** *Add:* "The scheme of Lemma 1 (only boundedly many bad directions, then enlargement of E by a shift) is that of Nazarov's proof of [N93, Theorem 3.6]; here it is used in a non-quantitative form."
3. Cosmetic, MAIN_READY and Section 6: "contains item (x)". Item (x) is a negative statement on partitions into clusters. Write "the unions in item (x)".
4. Cosmetic, proof of Theorem 13, choice of N(m): add "and N(m) ≥ ⌈2/ε_1⌉²R".
5. Cosmetic, Theorem 9: say that Φ is not explicit.

*Optional (explicit bounds).* (2.1) says that the compression of χ_E to L²_Λ has fewer than N(m) eigenvalues ≤ ε(m). This is hypothesis (N2) of Proposition "Nazarov" in `paper/zygmund-union` with N(·)−1 and 1/ε(·); (N1) holds for unions of J sets from 𝒵_R. So for Theorem 9 Lemma 1 can be replaced by that proposition, and Φ becomes explicit if ψ in Prop. 12 is chosen explicitly. I did not carry this out.

## 5. Examples

- *Graph family.* Search for bad sets E (upper bounds for inf ∫_E|f|²; evidence only), μ(E) = ½ / ¼: star 0.063 / 0.0080, path 0.071 / 0.0060, Petersen graph 0.070 / 0.0057, PG(2,2) 0.062 / 0.0052; with a shorter search PG(2,2) 0.076 / 0.024 and PG(2,3) 0.090 / 0.030. No decrease with the degree.
- *Clusters*, Γ a B_2-set with 6, 10, 14 elements, μ(E) = ½: Γ∪(Γ+1): 0.0012 in all three cases; Γ∪(Γ+s): 0.037, 0.043, 0.048; anchored: 0.048, 0.049, 0.051.
- *Pairs that are not covered* (`reguli.py`, p = 2, 3, 5). Points x: the 2×2 matrices over 𝔽_p; L: cosets of a⊗𝔽_p²; M: cosets of 𝔽_p²⊗b. Λ_1 = {r_x+s_L : x ∈ L}, Λ_2 = {r_x+t_M : x ∈ M}. Both graphs have no 4-cycle, M(s_L−t_M) = p, every point has p+1 such partners, and R(𝒦_T) ≥ p+1 for T < p. No decomposition into J sets from 𝒵_R and no 𝒫 satisfies (a), (b) of Theorem 9 with constants independent of p: each of the p³(p+1)² differences s_L−t_M with L∩M ≠ ∅ has p representations, at most JR of them inside one class and at most J²T mixed and not special; so there are at least p³(p+1)²(p−JR−J²T) special pairs, while (a) allows 2dp⁴(p+1). For labels with growth ≥ 3 the second statement of (xv) gives the bound, and if one of the two sets lies to the left of the other, (xvi)(b) does. For general labels (only R ≤ 1, the two sets interlace) I know no proof.

## 6. What the theorem adds, items (ii) and (iii), what is open

**What it adds to the sheet.** (1) For all E of positive measure the bound holds for every union of J spectra with (3.1) in which the pairs with a popular difference have bounded density: for two spectra it is enough that each point of *one* of them has at most d partners b with M(a−b) > T (Corollary 10). No growth condition, no condition on signs, on the size of M(k) or on E is needed. (2) The remaining popular differences may form any set of a uniform family, for example a set with (3.1) (Theorems 1 and 13), and this can be iterated. (3) A new short proof of Nazarov's theorem without an explicit bound. (4) A counterexample must have finite sets with arbitrarily many popular partners per point on average, for every T, and popular differences that are not contained in a uniform family after removal of any 𝒫 of bounded density.

**Items (ii), (iii).** Yes, both are contained, twice: in Theorem 7 (Corollary 8 (a), (b)) and in Theorem 9, with constants that depend on R, J, respectively R, K_0, only. I checked the hypotheses: (ii) 𝒫 = pairs with the same γ, d = J, T = R; (iii) 𝒫 = {φ(λ′),λ′}, d = 1, T = max(K_0,1). The sheet states these items with functions that are not explicit, so nothing is lost in the statements. The case of two lacunary sequences in (iii) uses, as before, that they have such a map φ (Corollary 1.4 of the paper). The first statement of (xv) is contained in Theorem 9 (with the addition in issue 1).

**Not contained:** the second statement of (xv) (Section 5), (xiii), (xiv), and (xvi), for example one spectrum on each side of 0 with arbitrary popular differences k > 0.

**Still open.** The question itself: two sets with R ≤ 1 and μ(E) ≤ ½ without further conditions. The pairs of Section 5 with general labels, for which the two sets interlace, are concrete test cases. Also open: explicit bounds for the new theorems.

**Does it answer the printed question?** No. It is a partial result; the text says so.

**Novelty and credit.** One web search: no result on unions of spectra with (3.1) was found besides Nazarov's question (Kovrizhkin 2002 treats one thickened spectrum). This is not an exhaustive search. To be credited: Nazarov 1993 for the theorem on one spectrum and for the scheme of Lemma 1; Hilbert–Schmidt sums as in Zygmund and Nazarov. The localization by a polynomial in ϱ (Prop. 12) and the orientation of the special pairs are new as far as I can tell.

## Working notes
- 00:24 PT: Section 2 derived again. Lemma 1: d(m) finite and monotone; Step 1 (translates f(.+t_j), Gram matrix, E* of measure >= 1/2); Step 2 (b in (0,1), d constant = d_0 on (a,b), shift t_n by continuity and the mean mu(E)^2, kappa_n -> 0 because otherwise d(c) >= d_0+1, gain of measure delta/2, b+delta/2 < 1): correct. Remark 1: correct. Lemma 2 (Chebyshev, 2 sigma/m): correct.
- 00:25 PT: Section 3 (Theorem 1) derived again: Hilbert-Schmidt norm 1/N, H_j^(0) = p_j by disjointness, at most jT terms outside Gamma_j, (3.a), smallness on E through S_j = 1 - sum_{i>j} P_i, Lemma 2 for A_j, recursion omega_j, choice s_* -> N -> epsilon: correct. Section 4: Corollaries 2-6 correct (Cor. 3: Lambda_2 without Lambda_1, R({0} u K_T) <= R'+2; Cor. 4: both edge cases, K_1 inside {r_v}; Cor. 5: order of the families; Cor. 6: c(m) is an infimum over mu(E) >= m).
- 00:26 PT: Section 5 (Theorem 7, Corollary 8 (a)-(d)) derived: W^ has at most K terms, D >= c(m), constants J^2 R, 2R+2K_0, 2n+n^2: correct. Section 6 first derivation: Prop. 12 (h real, |h| <= 1+2L, psi depends on c and L only, (1) 3c/32+eta_0, (2) mu(E'') >= m/2, (3) components of at most J points after removing q_0 points, (4) 7c/32 > 13c/128); Theorem 9 (Hall orientation, (6.a), intersections Y_r n Y_r' <= R, (6.b) Bonferroni, 2J classes, sum of o(r) <= 2d, (6.c), order eta_0 -> eps_1 -> I, L -> N_0 -> N); Corollaries 10, 11: correct so far.
- 00:28 PT: comparison with the sheet (md5 2f9b34ab...): (ii), (iii) are contained in Theorem 9 and in Theorem 7 (hypotheses checked). DOUBTS on the side claims: (1) Cor. 4 asks for uniqueness of sums of 4 terms WITH repetition; growth >= 3 does not give this (1+1+1+9 = 3+3+3+3), so "Cor. 4 with growth >= 3 is item (xv)" is wrong as printed; the proof needs only uniqueness of sums with coefficients -1, 0, 1 and at most 4 terms, which growth >= 3 gives. (2) (x) is a negative statement, it cannot be "contained". (3) the second half of (xv) (several sets of numbers +-N_i, +-N_i+-N_j) is probably NOT contained in Theorem 9: two affine planes on the same points.
- 00:29 PT: doubt (3) CONFIRMED. I = F_p^4, two disjoint spreads of planes; Lambda_1 = {r_x+s_L : x in L}, Lambda_2 = {r_x+t_M : x in M}, all labels growing by factors >= 3. Both graphs have no 4-cycle, so R <= 1, and the pair is of the kind of the second half of (xv). s_L-t_M has |L n M| in {0,1,p} representations; every point has exactly p+1 partners of multiplicity p (program spreads.py: p = 2: 3, p = 3: 4). Counting: each of the p^3(p+1)(p^2+1) rich differences has p representations; in any decomposition into J sets from Z_R at most JR of them are not mixed and at most J^2 T are mixed and not special; so at least p^3(p+1)(p^2+1)(p-JR-J^2T) special pairs, but (a) allows d*2p^4(p^2+1). False for large p. So Theorem 9 does not contain (xv) in full. In the papers (ii), (iii) are stated with functions that are not explicit, so the containment of (ii), (iii) loses nothing.
- 00:30 PT: proof_steps.py: random and concentrated orthonormal systems on PG(2,q), q = 2, 3, 5 (exact integers 5^v as labels): sum|rho|^2 = 1/N, (3.a), (6.a), (6.b), (6.c), sum o(r) <= 2d hold in all 144 cases.
- 00:52 PT: new version frozen, diff taken.
- 00:53 PT: changed lines 5, 31, 117: correct. My doubts (1) and (3) are settled by the new wording ("neither hypothesis implies the other": 1+1+1+9 = 3+3+3+3; "second statement of (xv) not claimed"). For growth factors >= 3 also R(Lambda_1), R(Lambda_2) <= 1 is needed; it follows from the uniqueness of sums with coefficients -1,0,1 and from the absence of 4-cycles (positive part e\f, negative part f\e), but line 117 does not say it.
- Section 7, Theorem 13, derived line by line: K = -K inside Gamma by (b*); splitting u, v, w, g; sum of |w(r)|^2 over all r <= 4Jd (rho(Y) <= 1); B = 1+(4Jd)^{1/2}; partition of T into q^L sets, |e(rt)-e(rt')| <= 2 pi/q; mean over BxB = int (average)^2 >= m^2, relative measure >= m^2/2, choice of t*; int over E_t <= 2 eps (rho >= 0); Lemma 2 with m^2/2 gives (4 sigma_2/m^2) c(m^2/4)^{-1/2}; Jensen for chi; Parseval gives at most 4/mu(B') <= 8q^L/m^2 frequencies; order eps_1, q -> L, L_2 -> N(m), eps(m): no circle: CORRECT.
- Addition for two spectra: int_E |H| <= eps^{1/2}; positivity of rho is not needed for H; classes a in Lambda_1 (b in Y_r^1) and b in Lambda_2 (a in Y_{-r}^2); rho^(r) = g12^(r)+conj g12^(-r)+u'(r); remainder 2+sqrt2 <= 4; Prop. 12 with 2(L+L_2) frequencies: CORRECT. Corollary 14: CORRECT (also if Lambda_1, Lambda_2 meet).
- 00:56 PT: numerical searches for bad sets E (alternating between E and the lowest eigenvector; values = upper bounds for inf int_E |f|^2, evidence only). Graph family: star 0.063 / 0.0080, path 0.071 / 0.0060, Petersen 0.070 / 0.0057, PG(2,2) 0.062 / 0.0052 for mu(E) = 1/2 / 1/4; with a shorter search PG(2,2) 0.076 / 0.024, PG(2,3) 0.090 / 0.030. Clusters with a B_2-set Gamma of 6, 10, 14 elements: Gamma u (Gamma+1): 0.0012, 0.0012, 0.0012; Gamma u (Gamma+s): 0.037, 0.043, 0.048; anchored: 0.048, 0.049, 0.051 (mu(E) = 1/2). No decrease with the size, as the theorems say.
- 00:57 PT: reguli.py (p = 2, 3, 5): V = 2x2 matrices over F_p, L = cosets of a(x)F_p^2, M = cosets of F_p^2(x)b. Lambda_1 = {r_x+s_L : x in L}, Lambda_2 = {r_x+t_M : x in M}: no 4-cycles (R <= 1 for labels with growth >= 3), M(s_L-t_M) = p, every point has p+1 partners with M = p, codegree of the graph of rich pairs p+1, so R(K_T) >= p+1 for T < p. For p -> infinity neither Theorem 9 nor Corollary 3 applies with fixed constants. For labels with growth >= 3 the second statement of (xv) gives the bound.

---
## Correction (30 December 2026, 01:20 PT, by the auditor)

The report above was written against the sheet with md5 2f9b34ab50059cff4ccab8851dc3c1ad, which did not yet contain the items (xx)–(xxiii). Two sentences are superseded by the present sheet (md5 559868bc45b94ff5da2bbac49afc32c0).

1. *Section 6, "What it adds".* For two spectra the bound for special pairs of bounded density (Corollary 10) is contained in item (xxi)(a), in a one-sided form. New are J ≥ 3, the uniform families, Theorem 1 and Theorem 7.
2. *Section 5, "Pairs that are not covered".* The pairs Λ_1 = {r_x+s_L}, Λ_2 = {r_x+t_M} are covered by item (xx)(b), if all other differences have boundedly many representations. *Proof.* Let A′ ⊂ Λ_1, B′ ⊂ Λ_2 be finite, n = max{#A′,#B′}, A′_L = {x : r_x+s_L ∈ A′}, B′_M = {x : r_x+t_M ∈ B′}; so ν(L,M) := #(A′_L∩B′_M) is the number of representations of s_L−t_M. Two points lie in at most one L and in at most one M. So for K ≥ 2, Σ_{M:ν≥K}ν² ≤ 4Σ_Mν(ν−1)/2 ≤ 2(#A′_L)² for each L, and the same with L and M exchanged. Let 0 < δ < 1. The L with #A′_L ≤ δn contribute at most 2δn², the M with #B′_M ≤ δn also. At most δ^{−2} pairs (L,M) remain, and those with ν ≤ n/K contribute at most δ^{−2}n²/K². With δ = K^{−1/2} the sum over K ≤ ν ≤ n/K is at most 5K^{−1/2}n². ∎ (`code_audit_A/grid_check.py` is a small test.) So these pairs are not candidates for a counterexample. They still show that Theorem 9, and Corollary 3 with a fixed R′, do not contain item (xx).

The verdict on the audited text is not affected.

**Second dated correction (30 December 2026, 02:54 PT; from the merge of the paper audits).** The pairs of Section 5 that are called "not covered" are covered not only by item (xx)(b). If every combination of the labels with coefficients −1, 0, 1 determines its coefficients, then Theorem 7 applies to them with the clusters C_x = {r_x+s_L : x ∈ L} ∪ {r_x+t_M : x ∈ M}, 𝓜 = 𝒵_1 and K = 2, also if the two sets interlace.
