Curated by Paata Ivanisvili

# Hostile audit A of `targets/cantor-sums-pisot/constructor_A.md` (problem N190, part (b))

**Audited file:** md5 a79b4edfca34d87e90c154733be5cac3 (unchanged from start to end). Started 16:17 PT, first version 16:21 PT, this version 16:46 PT, 21 Dec 2026.
**Files:** `code_audit_A/n190_text.tex` (sheet text), `code_audit_A/check_audit.py`, `code_audit_A/check_audit_output.txt`. The blind reconstruction was not opened.

## 1. Verdicts

| item | proof | novelty |
|---|---|---|
| Lemmas 1, 2, 3 | **VALID** | standard |
| Theorem 1, Theorem 1′, both 1/a, 1/b integers | **VALID** | KNOWN: Branch, Theorem 1(1) (digits 0..d); anonymous preprint 2612.02339, Theorem 3.2 (all digit sets) |
| Theorem 1, Theorem 1′, not both integers | **VALID** | NEW AS FAR AS WE CAN TELL; every ingredient is known (Section 6) |
| Theorem 2 (i)–(iii) | **VALID** | routine; the irreducibility in (iii) is Perron's criterion (1907) |
| Corollary 3 (i)–(iii) | **VALID** | NEW AS FAR AS WE CAN TELL (as consequences of Theorem 1) |
| Corollary 3 (iv) | **VALID** | KNOWN (Branch) |
| Corollary 4 | **VALID** | integers KNOWN (Branch, Section 3); otherwise NEW AS FAR AS WE CAN TELL |
| Theorem 5 | **VALID** | KNOWN: Newhouse 1979; Astels 2000, Theorem 2.2(1), applied to pieces |
| Remarks 1–5 | **VALID** | Remark 2 for one set is Salem 1948 |
| Table of Section 7 | numbers confirmed by an independent count; numerical, used for nothing | — |

No step fails and no statement has to be changed. **The report needs fixes in credits and in the sheet text only (Section 3).**
**N190 stays partial.** Part (a) is untouched. In part (b) both answers occur; the pairs that satisfy neither criterion are open (Section 5).

## 2. What was checked, line by line

**Lemma 1.** Re-derived. For |z| > θ the coefficient of z^{−n−1} in 1/P is e_n = Σ_j (θ^{(j)})ⁿ/P′(θ^{(j)}), an integer because P is monic with integer coefficients. On |z| = 1 the term of θ is expanded in powers of z/θ and the others in powers of θ^{(j)}/z; this gives p_{−n−1} = −g_n for all n ∈ Z, with the stated signs. D = 1: c = 1, g_n = 0 for n ≥ 0, e_n = Nⁿ. No conjugate is 0, so 0⁰ does not occur. c > 0 holds since θ is the largest real root and is simple.

**Step 1 of Theorem 1′.** The series Σ_j d_j c θ^{k−j} converges absolutely, e_{k−j} = 0 for j > k, so the correction is a finite sum of integers and the rest is a subsum with weights in [0,w] of the g_n, n ≤ k. The interval [−wG⁻, wG⁺] has length wΛ and does not depend on k. Checked with exact integer parts for random digit strings, seven polynomials, w = 1, 2, 3 (script, part 3).

**Step 2.** 0 ≤ y ≤ M_2 gives |(t_kλ−ςs_l)y| < η; the length is L+2η = (1+L)/2 < 1. V contains ςs_l/t_k. Lemma 2 gives density for every N (lα−kβ−y = β·{(lα−y)/β}, and k → ∞ with l since α, β > 0).

**One λ for infinitely many scales; density point.** For λ ∈ U and every N there are k, l ≥ N with λ ∈ V^ς_{k,l}, and ς is the sign of λ; so (2) holds for infinitely many k with the *same* interval J_ς. The map z ↦ t_kz sends [u,u+1/t_k) onto a half-open interval of length 1, which meets J_ς+Z in measure exactly |J_ς| because |J_ς| < 1. The missing proportion (1−L)/2 is the same at all these scales, and one-sided intervals [u,u+h) are allowed since Leb([u−h,u+h]∖S) = o(h). Correct.

**G_δ, measurability, Baire.** S = K_1+λK_2 is compact, hence measurable. U_N is open; density is needed in R∖{0}, which is an open subset of R, so Baire applies. Upper semicontinuity: K_1+λK_2 lies in the |λ−λ_0|·max|y|-neighbourhood of K_1+λ_0K_2, and outer regularity for a compact set gives limsup f(λ) ≤ f(λ_0). So {f < 1/n} is open, {f = 0} is a G_δ, and it contains the dense set U. Complete.

**Theorem 1 from 1′.** λ ↦ λ(1−b)/(1−a) is a homeomorphism of R∖{0}; w_i = 1. Fine.

**Remark 2.** e_n is the nearest integer; e_n = 0 for n ≤ −n_0; the correction is finite. Correct. **Remark 3.** |Λ| = O(θ_2^{−l}) against Baker's bound; two vanishing forms give k ≠ k′, l ≠ l′ and a multiplicative relation. Correct.

**Theorem 2.** (i) −1/P has non-negative Laurent coefficients on |z| = 1 and value 1/|P(1)| at 1. (ii) g_n = θ′ⁿ/Δ for n ≥ 0 and (θ−1)(1+θ′) = Δ−B−1. (iii) Rouché with Az^{D−1}; exactly one zero outside; the factor that does not vanish at θ has constant term of modulus < 1, so a_0 ≠ 0 is really used; R has Wiener norm exactly (1+s)/A. All correct.

**Lemma 3, Corollary 3.** σ(θⁿ) = θⁿ forces |σ(θ)| = θ, so σ = id. Independence: degree D ≥ 2 against Q; Q(√13) ≠ Q(√5), Q(√21); degree 2 against D ≥ 3. Dimensions in interval arithmetic: 0.58015… + 0.48014… = 1.0602…; for ((3+√13)/2, x^D−5x^{D−1}+1) the infimum over D is log2/log((3+√13)/2) + log2/log5 = 1.01083…, so the line 1 is not touched. In (ii) the excess over 1 tends to 0 as D → ∞ but is positive for every D because θ_2 < 4. For D = 2..14 the script confirms with exact rational arithmetic: one zero outside the closed disc, irreducibility over Q, position of θ.

**Corollary 4.** Λ(P^{(n)}) ≤ θ^{−n}(1+o(1)); m_i ≥ 1 for large n, so the digit sets are admissible; the pieces d+θ^{−n}K are disjoint since m_i/(θ_iⁿ−1) → 1/3. Correct.

**Theorem 5.** α+β ≥ 1 ⟺ (p−2)(q−2) ≤ 1. Ties: only terms *strictly* smaller than u_i are counted (v_j with j ≥ j_0 and u_{i′} with i′ > i), so ties are harmless. v_{j_0−1} exists because u_i ≤ v_0; only finitely many terms violate u_i ≤ v_0 or v_j ≤ u_0. The greedy step is Kakeya's and is correct, also for equality R_n = w_n. Second derivation from the literature: a^iC_a and λb^jC_b have hulls a^i, λb^j and largest gaps a^i(1−2a), λb^j(1−2b); Astels's conditions hold iff ρ = λb^j/a^i ∈ [1−2a, 1/(1−2b)]. The quotient of the end points is ≥ 1/(ab) > 1/a, so for large j some i puts ρ into this window, and C_a+λC_b is a union of 2^{i+j} translates of an interval.

**Consistency.** For every pair counted, Theorem 5 and condition (1) never hold together, as it must be.

**Geometric test.** For λ = s_l/t_k the length of explicit covers of C_a+λC_b stays below (Λ_1+Λ_2)(1+λ+2/t_k), and it is visibly smaller than for 1.07λ (three pairs; script, part 4).

## 3. Fixes (all minor; none concerns a proof)

**F1. Section 8, bullet "Pisot numbers", replace by:**
"**Pisot numbers.** Step 1 for one set is classical. Salem (Trans. AMS 63 (1948), 595–598) writes λθ^m = c_m+δ_m with integers c_m, where λ = T(θ)/P′(θ), T ∈ Z[z], and shows that the set of the points Σ_{j≥1} ε_jθ^{−j} is of type H, so that C_a is a set of uniqueness, if (1) Σ_{m≥0}|δ_m| + λ/(θ−1) < 1. For T = 1 this is Λ(P) < 1; for general T it implies Σ_n‖cθⁿ‖ < 1 with c = λ, the one-set form of the condition in Remark 2. His final remark (large powers of θ) is the one-set form of the step θ → θⁿ in Corollary 4. That C_a is a set of uniqueness for every Pisot number 1/a is due to Salem and Zygmund (1955)."

**F2. Section 8, bullet "Integers", last three sentences, replace by:**
"The anonymous preprint (Theorem 3.2) treats all compact A, B with aA ⊂ A+Z, bB ⊂ B+Z (a, b independent integers) for which A+B does not cover R/Z; this contains Theorem 1′ for integer bases and arbitrary digit sets. In both papers multiplication by the integer base maps the set into itself modulo 1. For a non-integer Pisot number this is false, and Lemma 1 replaces it."

**F3. Section 8, paragraph "New", replace "Theorem 1, Theorem 1′ for non-integer Pisot numbers, Theorem 2 in this context, Corollary 3(i)–(iii), Corollary 4" by:**
"Theorems 1 and 1′ for pairs that are not both integers, Corollary 3(i)–(iii), Corollary 4 for pairs that are not both integers". Add to Theorem 2(iii): "(the irreducibility is Perron's criterion, J. reine angew. Math. 132 (1907))".

**F4. Section 8, bullet "Theorem 5", replace the second clause by:**
"after cutting C_a and λC_b into pieces of comparable size this is Astels, Trans. AMS 352 (2000), Theorem 2.2(1); part of it goes back to Newhouse."

**F5. Remark 3, last sentence, replace by:**
"So the method says nothing about algebraic λ. For λ = 1 there is a stronger obstruction: by Senge and Straus (1973) the measure μ_a∗μ_b has a Fourier transform tending to 0 when log b/log a ∉ Q, and such a measure cannot live on a set that misses a fixed interval modulo 1 at infinitely many scales (audit, 5.3)."

**F6. "Not claimed" (a) and Section 7, test case:** replace "for instance 1/a = 1+√2, 1/b = 5" by "for instance 1/a = 1+√2, 1/b ∈ {5,6,7}; for these pairs Remark 2 cannot help (audit, 5.1)".

**F7. Section 10:** use `code_audit_A/n190_text.tex`. The text of the report needs a new preamble line (`theorem*` is not defined in the sheet), gives no credit for the ingredients of (i), and does not say what the anonymous preprint already contains.

## 4. Relevance for the question

Source (Section 5 of arXiv:0905.3850): "Theorem 4.1 suggests that C_a+λC_b may have zero Lebesgue measure for some nonzero values of λ if 1/a and 1/b are Pisot numbers, but we do not have a proof." Theorem 1 proves this for infinitely many pairs that are not both integers; Theorem 5 shows that it is false for others, although the natural measures are singular for generic λ there too. The report claims exactly this. The negative half follows at once from Newhouse and Astels, and the text must say so (it does).

## 5. Three facts used in the sheet text (marked [A] there), and the pairs that stay open

**5.1. The criterion cannot be improved for (1+√2, q).** Let κ(θ) = inf_{c>0} Σ_{n∈Z}‖cθⁿ‖. *Then κ(N) = 1/(N−1) for integers N ≥ 3 and κ(1+√2) = (2+√2)/4.*
Proof. Let P = Σ_{i≤D} b_ix^i, let e_n be the nearest integer to cθⁿ, g_n = cθⁿ−e_n, σ = Σ|g_n| < ∞. Then r_n = Σ_i b_ig_{n+i} = −Σ_i b_ie_{n+i} is an integer and Σ|r_n| ≤ ‖P‖_1σ, where ‖P‖_1 = Σ|b_i|. Not all r_n vanish: otherwise e_n, which is 0 for n → −∞, would vanish identically and cθⁿ would be bounded. With G = Σg_nz^{−n} and R = Σr_nz^{−n} we have G = R/P on |z| = 1, so σ is the Wiener norm of R/P. *θ = N:* ‖P‖_1 = N+1; if σ < 1/(N−1), then Σ|r_n| < (N+1)/(N−1) ≤ 2, so R = ±z^m and σ = ‖1/P‖ = 1/(N−1), a contradiction. *θ = 1+√2:* ‖P‖_1 = 4; if σ < (2+√2)/4, then Σ|r_n| ≤ 3. Up to shift and sign these R form a finite list for gaps ≤ 24 in the support, and for a larger gap the norms of the two parts add up to an error < 0.01. The least norm is that of R = 1, namely (2+√2)/4; all others exceed 1.1 (script, part 6). ∎
So κ(1+√2)+κ(q) = (2+√2)/4+1/(q−1) = 1.1035…, 1.0535…, 1.0202… for q = 5, 6, 7.

**Pairs with 1/a = 1+√2 and an integer q = 1/b ≥ 3** (independent since Q(√2) ≠ Q; d_a+d_b > 1 iff q ≤ 25: 1.00178 for q = 25, 0.99919 for q = 26):

| q | (1/a−2)(q−2) | Λ(1+√2)+Λ(q) | result |
|---|---|---|---|
| 3, 4 | 0.414, 0.828 | > 1 | intervals for every λ (Theorem 5) |
| **5, 6, 7** | 1.243, 1.657, 2.071 | 1.104, 1.054, 1.020 | **covered by neither statement: open** |
| 8, …, 25 | > 1 | ≤ 0.9964 (exactly: 7√2 < 10) | null for generic λ (Theorem 1) |

So the examples 5, 6, 7 are right, and q = 8 is already decided. In degree ≤ 2 the independent count gives 888 pairs: 373 by (1), at least 159 more by Remark 2, 18 by Theorem 5, at most 338 left.

**5.2. Dichotomy.** *If log b/log a ∉ Q, then Z = {λ ≠ 0 : Leb(C_a+λC_b) = 0} is empty or a dense G_δ, and it is non-empty iff m := inf_{1≤λ≤1/b} f(λ) = 0, f(λ) = Leb(C_a+λC_b).*
Proof. For i, j ≥ 0, C_a+λC_b is a union of 2^{i+j} translates of a^i(C_a+λb^ja^{−i}C_b). Hence f(τa^ib^{−j}) ≤ 2^{i+j}a^if(τ) and f(λb^j) ≤ f(λ). If f(λ) = 0, then f vanishes at all λb^j, j ∈ Z, so m = 0. Conversely let τ_k ∈ [1,1/b], f(τ_k) → 0, τ_k → τ. For fixed i, j we get f(τ_ka^ib^{−j}) → 0. So for every ε > 0 the open set {f < ε} has every point τa^ib^{−j} in its closure; these points are dense in (0,∞). Baire's theorem and C_b = 1−C_b finish the proof. ∎

**5.3. λ = 1 is out of reach.** Let S be compact, t_k → ∞, and let t_kS miss a fixed open interval I modulo 1. Take a smooth 1-periodic φ ≥ 0, φ ≢ 0, supported in I+Z. If ν is a probability measure on S with ν̂ → 0, then 0 = ∫φ(t_kx)dν = φ̂(0)+Σ_{m≠0}φ̂(m)ν̂(−mt_k) → φ̂(0) > 0, a contradiction. By Senge and Straus (quoted in the introduction of the source) μ_a∗μ_b has this property when log b/log a ∉ Q. So no argument of this kind can give Leb(C_a+C_b) = 0. ∎

## 6. Novelty

**The three literature points of the coordinator (checked in the texts):**
1. *Salem 1948: confirmed.* The relevant parts (the condition, its form (2), the quadratic case, the final remark) were read in an indexed text of the paper; the publisher's page refused access. Wording: "Hence if the condition Σ₀^∞|δ_m| + λ/(θ−1) < 1 is satisfied, the set of points λθ^my has a contiguous interval of length larger than a fixed positive number, independent of m. … Thus, under the condition (1), the set Q is of the type H and consequently its homothetic P is a set of uniqueness." So the displayed condition is (1); his (2) is |T(θ)/P′(θ)|/(θ−1) + Σ_i|T(α_i)/P′(α_i)|/(1−|α_i|) < 1. For T = 1 condition (1) is Λ(P) < 1. It is more general, because λ = T(θ)/P′(θ) with T ∈ Z[z]; for 1+√3 he takes T = z+1. The page inside 595–598 was not visible, so none is cited.
2. *Anonymous preprint, Theorem 3.2: confirmed.* If K = {Σ_{j≥0} d_jp^{−j} : d_j ∈ D} with D ⊂ Z finite, then pK ⊂ K+Z, and modulo 1 the set K lies in an arc of length (max D−min D)/(p−1). So the theorem contains Theorem 1′ for independent integer bases and all digit sets (λ < 0: replace B by −B). **The number 2612.02339 is not an arXiv number:** it belongs to the preprint server named in the sheet; arXiv:2612.02339 is an unrelated paper on carbon nanotubes. The present entry [An26] of the sheet is correct and must not be changed to "arXiv".
3. *Astels 2000: confirmed.* Trans. AMS 352, no. 1, 133–170, Theorem 2.2(1): if |O_1| ≤ |I_2|, |O_2| ≤ |I_1| and τ(C_1)τ(C_2) ≥ 1, then C_1+C_2 = I_1+I_2. The derivation of Theorem 5 is in Section 2. (Theorem 2.4(1) there gives an interval without the size conditions.)

**Other credits.** Choice of λ: Lemma 4.2 of the source. Missing interval at infinitely many scales: Branch, and classically sets of type H. For quadratic Pisot numbers the type H property of one set is also stated by Esterle (Banach Center Publ. 30 (1994), 127–145). A one-set localization without error term is in R. Stephan's unrefereed notes on Bugeaud's Problem 10.61 (August 2026). An unrefereed web note on Erdős problem 125 (23 Sept 2026), Theorem 3.1, states that inf_τ Leb(C_3+τC_4) = 0 over 1 ≤ τ < 4, C_3, C_4 with digits 0, 1; with the argument of 5.2 this already gives the pair (3,4). None of these treats two different non-integer Pisot numbers.

**Searches (21 Dec 2026).** arXiv: 23 queries (Pisot, Cantor sets, sums, projections, sumsets, sets of uniqueness, with date windows up to 18 Dec 2026); 18 web searches; the preprint server of [An26] (three searches); the current version of Branch's repository (1.0.1, nothing on non-integers) and the list of his other repositories; the titles in a stored list of 40 papers that cite the source (a fresh query was refused). Full texts scanned by keywords ("Pisot", measure zero, null), not read in full: Jiang–Xi 2612.30267, Marchwicki 2612.25562, Luna 2612.23620, Gorodetski–Luna–Wood 2610.17005, Dong 2611.28162, Anttila–Fraser 2610.26119, Shmerkin–Usuki 2611.00962, Jin–Sahlsten 2611.12607, Algom–Rodriguez Hertz–Wang 2609.36035, Liang 2609.04684, Miwa 2609.03400, Fu–Wang–Zhu 2611.04956 (products with sets of uniqueness, not sums), Pourbarat 1306.5880 and 2411.14861, Rapaport 1502.05248 and 1703.09977, Simon–Vágó 1702.06785, Takahashi 1710.10066, Hochman–Shmerkin 0910.1956, Shmerkin 1609.07802, Wu 1609.08053, Anisca–Chlebovec (Nonlinearity 22 (2009)), Moreira–Muñoz Morales (Nonlinearity 16 (2003)). Results: Newhouse and Astels give Theorem 5. Hochman–Shmerkin, Peres–Shmerkin, Shmerkin 2019 and Wu 2019 give dimensions or slices, not null sums. Eroğlu's zero measure results (abstract, and the quotation in the source) concern d_a+d_b ≤ 1. Anisca–Chlebovec and Moreira–Muñoz Morales describe the topological type of sums. Pourbarat's Pisot result (in an earlier version of 1306.5880) is for powers of one Pisot number, that is, rational log b/log a. Takahashi treats perturbations. *Not opened:* Moreira–Yoccoz (generic smooth pairs, as quoted in the papers above) and the journal versions of Pourbarat's papers.
**Conclusion:** new as far as we can tell for pairs that are not both integers; a short combination of known ingredients, and it should be presented as such.

## 7. Sheet text

`code_audit_A/n190_text.tex`: header line; new version of the item on integers (Branch now cited from his text; the content of Theorem 3.2 of [An26] stated; both credits and the short proof kept); new last item of "Previous results"; section "Our progress"; bibliography (changed [Bra26]; new: Newhouse, Astels 2000, Salem 1948, Senge–Straus; bibliographic data checked). It uses only macros and environments of the present preamble. Compiled in a copy of the sheet in /tmp: 5 pages, no errors, no warnings, no overfull boxes. LABEL and the disclosure sentence are left to the coordinator. The clauses marked [A] are 5.1–5.3 above; they are not in the constructor's report and can be deleted without harm.

## 8. Open points of this audit

Nothing is unfinished in the proofs. The count of pairs by Remark 2 (159) uses finitely many multipliers in floating point: it is a lower bound for what Remark 2 gives and is labelled as numerical.
