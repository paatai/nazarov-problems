Curated by Paata Ivanisvili

# Paper audit 1 of `paper/factory-moments-characterization` (N186), draft 1

22 December 2026. FINAL, 06:58 PT (work from 06:32 PT; first version 06:53 PT).

| File | md5 |
|---|---|
| audited `main.tex` (1098 lines, 24 pages) | df96965d509e37187744af788a8f2657 |
| `code_audit1/fixes.diff` | 299ec8df88ede1c3bd4a40409efe6e04 |
| `code_audit1/optional.diff` (to be applied after `fixes.diff`; needs a second check) | 0f2af018e5d6d4df5e4d8db0017b2a4d |

*Which file.* The task named the md5 49ab7e4e…. The file in the folder has df96965d…, the md5 in STATUS.md, and it did not change during the audit. I found no file with the other md5. The PDF in the folder has the same text as a fresh build.

## Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 11 MINOR)

All theorems, corollaries, propositions, lemmas and remarks are correct as printed, and all proofs are complete. I derived every step again and found no gap. The fixes concern one sentence of the abstract that says more than the paper proves, the description of three sources, and five places where a short step is left to the reader.

I judged the paper on its own. I read `audit_hostile_A.md` of the target only after my own first pass through all proofs. I have not opened the report of the other auditor.

## 1. What was checked

"OK": every line derived again, constants and quantifiers as printed.

| Place | Result |
|---|---|
| Section 2.1, (2.1)–(2.3), (a)–(e) | OK |
| Lemma 2.1 | OK. (a): D(p‖y) = ℓ²∫₀¹ r v(x_r)dr, K″(r) = ℓ²v(x_{1+r}), so K(t) ≤ (1+e²)tD < 9tD. (b): the tilted mean is z |
| Lemma 2.2 | OK in both cases, also for p = 0, 1 |
| Section 2.4, Lemma 2.3 | OK. The number of continuations of decided outcomes never exceeds the number that has to be decided at the next time; so the model of [HNP] is covered |
| Lemma 3.1, Lemma 3.2, Proposition 3.3 | OK. In Step 2 of Lemma 3.2 the iteration ends at n_k ≥ 1/v, and (nv)^{γθ} ≤ (16^k c_A)^{γ2^{−k}} is bounded; so the constant is uniform as p → 0. Step 3 needs the exponent γ+1 and has it |
| Lemma 3.4 | OK. The three cases cover everything; ζ is chosen after the constant C₁ of (R2) |
| Section 4, (1) ⟹ (2) | OK for (U) and (P). Both end points and the interior |
| Lemma 5.1 | OK. The loss of undecided mass on one level is at most log 2, and all i in (5.5) stay on the level. The bound does not depend on the number of scales |
| (2) ⟹ (3), (3) ⟺ (4) | OK. The argument is not circular: (4)_c ⟹ (3)_{c/√2} ⟹ (1) ⟹ (2) ⟹ (3) for every constant, and (3)_{2c} ⟹ (4)_c |
| Lemma 6.2, Lemma 6.3 | OK. The moments in Lemma 6.3 follow from (2.1) and (2.3) |
| Theorem 6.1 | OK. Order of the parameters: C₃, B, ε, λ, K, κ; none depends on i or p. In (6.6) every k satisfies k ≤ 2k_* or k ≥ 4k_*; exponent of B in the first range at most −3/2, factor B^{−10} in the second |
| Lemma 7.1 | OK, also a(p) ≥ p/2 and the order p₀, L, N₀ |
| Lemma 7.2 | OK; two short steps should be written out (fixes 8, 9) |
| Lemma 7.3 | OK. (T2): probability of 𝒢 at least ½. (T3): the claim needs only s ≥ (log 4)^{1/2}, no monotonicity of the widths |
| Section 7.4 | OK. (6.1) holds; f(X)+Z ∈ [0,1]; the cost after a success is multiplied by a(p) |
| Section 8 (Theorem 1.2) | OK. One function f for all systems of widths; only the point p depends on the system |
| Section 9 (Corollaries 1.5–1.8, Proposition 1.9) | OK. In Proposition 1.9(a) the exceptional set S has measure at most ¾d_k |

**Statements that had fewer than two checks** (list in STATUS.md). For each of them: proof complete and correct.

| Statement | Result |
|---|---|
| Lemma 2.3 (fair tosses), Theorem 6.1 | complete and correct |
| Remark 7.4 (for α > 1 the condition (E) follows, uniform case) | complete and correct. (7.5) for n ≥ 8 uses only (7.1) and continuity, and n = 8 gives |f(x)−f(0)| ≤ Cx |
| Remark 9.1 (weighted local sums) | correct. The last step, from the bound of ω₀(1/n) to (E), is not written (fix 11) |
| Remark 9.2(b) (cusps, all α) | complete and correct |
| Remark 9.2(c) (x^α, x log(e/x)) | complete and correct. b_m(f;y) ≤ Cy^α(my)^{−(q+1)/2} is decreasing in y, which is used for y ≥ p/4. Control: the sums in (1.6) stay below 2 for p down to 10^{−10} in seven cases (`check_remark92c.py`) |
| Proposition 10.1 (compactness, quasi-seminorm) | complete and correct. The family found by compactness is good for every finite F, and U_n is the supremum over the finite F, which are directed |
| Changes against the report: Lagrange interpolation in 1.9(a), mollification in 1.7(b), a(p) ≥ p/2 | complete and correct |

*Independent support for the two critical steps.*
- *Necessity, Lemma 5.1(b).* It says that, for all but εL^{λκ²} of L scales k, the undecided mass M_k(x) is at least a constant times M_m(y) for all x at distance at most κ(log L)^{1/2}k^{−1/2} from y. Long's Lemma 2.6 is an averaged, two-sided form of this, with the same order of the distance, and has a different proof (chain rule for the relative entropy).
- *Sufficiency, Theorem 6.1, near an end point with β > 0.* Let 0 < β < 1, T = S_{β,γ} with large γ, and g₀(p) = ½p^β. The hypotheses hold, and the theorem gives an estimator with E_pN_Z ≤ Cp^{β−1}. This is the exact order: a factory for ¼ + ½p^β has Σ_{n≤1/p}P_0(N>n) ≥ c′p^{β−1} by the inequality ω₀(δ) ≤ E_0 min{1,Nδ} of Section 4, and P_p(N>n) ≥ ¼P_0(N>n) for n ≤ 1/p.

*Consistency with known results.* Theorem A of [FM] follows from Corollary 1.6(a) (split f into differences of best approximations). Theorem 2.2 of Long (functions with (U) whose local sums at 0 diverge) agrees with (E) and the restriction nv(p) ≥ 1. For integers α the function in Remark 9.2(b) is not a polynomial, as it must be.

*Numerical controls (evidence only, no part of a proof; `code_audit1/`).*
- `check_inequalities.py`: (2.1), (2.2), (a)–(c), Lemma 2.1, the claim in Lemma 2.2, L ≤ 36D, 1 − ¾p ≤ (1−p)^{1/2}; 400,000 points each, no violation.
- `check_remark92c.py`: Remark 9.2(c), see above. `check_prop19.py`: the claim n ≤ n_* in Proposition 1.9(a), 12.6 million random configurations; the quotient stays below 35.
- `check_stages_end_point.py`: Theorem 6.1 near an end point with β = 0.5 and 0.8, in the Poisson limit p → 0, with the comparison function of Lemma 3.1 in place of μ_n and with small parameters (four stages, times k up to 3·10^7). After every stage |g_i| ≤ 0.004·A_i, with no growth from stage to stage. The numerical tests of the target treat only β = 0 there.

## 2. Issues, all MINOR, with the replacements of `fixes.diff`

The patch (13 replacements; old and new texts also in `code_audit1/replacements.txt`) applies with `patch -p1` in the paper folder. The result compiles without warnings: 24 pages, no overfull or underfull boxes.

1. **Abstract, last sentence, and Section 1.5.** "None of the classical Besov or Triebel–Lizorkin conditions of order 2α" is said for all parameters, but the paper treats three spaces. *New:* "none of the conditions that define the classical spaces B^{2α}_{∞,1}, B^{2α}_{∞,∞} and F^{2α}_{∞,1}"; in Section 1.5 "none of the following three classical conditions". (The general statement is true; see Section 3.)
2. **Section 1.1.** Say that the numbers of results in [HNP] are those of arXiv:0808.1936v3.
3. **After Theorem 1.4.** One sentence that says where each implication is proved. The equivalence of (3) and (4) uses all other implications, and the reader should know it.
4. **Section 1.6, Mendo.** "Found factories that are asymptotically optimal as p → 0" is too general. By the abstract of the paper this holds for functions whose derivative grows at least like f(p)/p, and among the factories that are fast in the sense of Nacu and Peres. *New:* "for some of these functions … among all factories that are fast in the sense of [NP]".
5. **Section 1.6, Long.** "Uniformly in the interior" does not say what Proposition 2.4 of Long says: the parts of the sums with nv(p) ≥ 1 are bounded uniformly in p ∈ (0,1). Theorem 2.1 is for 0 < p < 1. Both sentences and the next one ("the complete sums") are adapted.
6. **Section 1.6, Farrell.** "Bounded error probabilities" is no condition if the bound is ½ or more, and Farrell's theorem is a lower bound. *New:* "with error probabilities of at most ¼ needs, for suitable p arbitrarily close to p₀, an average number of tosses of at least a constant times |p−p₀|^{−2} log log(1/|p−p₀|)".
7. **Section 1.6.** The test of Kolmogorov, Erdős, Feller and Petrowsky has no reference. *New:* P. Erdős, Ann. of Math. 43 (1942), 419–436 (data checked).
8. **Proof of Lemma 7.2(a).** Lemma 7.1(a) is stated for p ≤ ½, but I_n(p) can contain points larger than ½. Trivial, because then a(p) ≥ 1/8; one clause added.
9. **Proof of Lemma 7.2(b), Step 3.** The step ends with b′_n ≤ Cn^{−β}. For (n,p) ∈ 𝒬 with nv ≤ c₅ the lemma claims a bound of another form; one sentence added (n^{−β} ≤ v^β ≤ c₅^γ v^β(nv)^{−γ}).
10. **Section 8, before (8.4).** The bound |p−z| ≤ (5/4)𝔰2^j m^{−1/2} uses θ_L ≤ 1. Added: "If L₀ is large, then θ_L ≤ 1 and".
11. **Remark 9.1, end.** The step from the bound of ω₀(1/n) to (E) is added (α ≥ 1: at once; α < 1: sum over n and exchange the sums).

## 3. Optional addition (`optional.diff`; one reader, needs a second check)

*Statement (new Remark 9.2(d)).* Let 0 < ϱ, r ≤ ∞. Membership in B^{2α}_{∞,r} with r < ∞ is not necessary for (U). Membership near ½ in any other space B^{2α}_{ϱ,r} or F^{2α}_{ϱ,r} is not sufficient for (P). With it the original sentence of the abstract is correct for all parameters, and the patch restores it.

*Proof.* The function f_ε of Remark 9.2(a) has (U), and E_k(f_ε) has the exact order k^{−2α}, so Σk^{−1}(k^{2α}E_k)^r = ∞. For the rest take f = ½ + c₀(x−½)₊^{2α}, which does not have (P). Let g(x) = x₊^{2α}, and let φ be a Schwartz function whose Fourier transform has compact support in ℝ∖{0}. Since ĝ is smooth outside 0, G = φ∗g is a Schwartz function, and by homogeneity φ_j∗g(x) = 2^{−2αj}G(2^j x). So 2^{2αj}‖φ_j∗g‖_ϱ = 2^{−j/ϱ}‖G‖_ϱ. This settles B^{2α}_{ϱ,r} for ϱ < ∞ and B^{2α}_{∞,∞}, and F^{2α}_{ϱ,r} for ϱ < ∞ by B^{2α+1/ϱ}_{ϱ,∞} ⊂ F^{2α}_{ϱ,r}. For F^{2α}_{∞,r}, r < ∞, the mean over an interval of length 2^{−i} of Σ_{j≥i}|2^{2αj}φ_j∗g|^r is at most 2^iΣ_{j≥i}2^{−j}‖G‖_r^r = 2‖G‖_r^r. The low frequencies of g are smooth, and cut-off functions are multipliers.

## 4. Citations and credit

Opened and compared: [HNP] (arXiv v3), [NP], [Lon] (version 1, complete), [Ta], [KKLS], [LKPR], [FM], the abstract of [Me], [Oc] (dated 16 December 2026). Bibliographic data of all 13 entries with a DOI agree with Crossref (which gives no pages for [McL]). For [Be], [Fa], [LC] and [An] I rely on the audits of [FM]; [An] was not opened.

| Citation | Result |
|---|---|
| Quotation from [HNP], Section 7, p. 28 | exact ("that that" is in the original); the remark on the identity in brackets is right |
| [HNP, Theorems 8, 13, Result 11] | right |
| [NP, Propositions 22, 23, Question 3] | right; the quotation is exact |
| [Lon, Theorems 1.1, 2.1, 2.2, 2.5, Propositions 2.4, 2.7] | right, after fix 5. "In substance" for the case φ = 1 of Theorem 1.2 is fair: Theorem 2.5 of Long gives not (U), Proposition 2.7 not (P), there with overlapping trees |
| [Ta, Theorem 1.1, Propositions 3.3, 4.3], [LKPR, Lemma 2.1], [KKLS] | right |
| [FM, Theorems A, B, 7.6, Proposition 7.9, Remark 7.10] | right |

*Novelty.* The paper claims Theorems 1.1 and 1.4, Corollaries 1.5 and 1.6(a) and Proposition 1.9 as new "as far as we know". I agree. A search of 06:47 PT (arXiv: Bernoulli factory, Bernoulli factories, new coins from old, dice enterprise; the server of Long's preprint, still version 1) shows nothing newer.

## 5. Style

Author line, pdfauthor, Acknowledgments sentence: right. No e-mail addresses, no names of tools or companies apart from that sentence, no internal words. No undefined references, no unused macros, no uncited entries. The abstract mentions the free choice. "What stays open" is honest: a criterion without a choice, the pointwise case, values 0 and 1.

*What depends on others.* The unrefereed texts [Ta], [Lon], [An], [KKLS] are marked as such. No proof of the main theorems uses them; [Ta] is used only for one bullet in Section 1.5, [FM] only for Remark 9.2(a).

## 6. Is N186 solved by this theorem in the sense of the source?

Yes, with one reservation about the form of the answer. The source asks "which functions f can be simulated with a finite α moment, i.e., when is there a simulation algorithm …". Theorem 1.1 answers this for every α > 0, for all f: [0,1] → (0,1), which is the class of the source, in the model of the source (Lemma 2.3), and for both readings of "< ∞", with a condition that is necessary and sufficient and contains only f. It is not a paraphrase of the definition: by Corollary 1.5 only the sizes of the local errors b_n(f;p) and the behaviour at 0 and 1 matter, and Proposition 1.9 decides a family of examples exactly. The sentence about Besov smoothness is a suspicion about the form, not the question. It is confirmed in part (local approximation with the step Δ_n, boundary effects) and refuted in part (the spaces B^{2α}_{∞,1}, B^{2α}_{∞,∞}, F^{2α}_{∞,1} do not give the criterion). The reservation: the criterion contains a free choice, a ranking of the scales for every pair (m,y). Who reads "precise criterion" as an explicit norm or formula will call this open; for (U) the choice can be removed by compactness, but not in an explicit way, and for (P) not even so. In the terms of the status audits this is a B: "solved" is right if the sheet, `our_status` and `short_title` name the free ranking and say that a criterion without a choice is open. One formal point: the blind reconstruction of the target is not finished. Its preliminary version of 06:45 PT confirms the necessity of (E), the equivalence of (3) and (4) for some constant, and Corollary 1.5, but Theorems 1.1, 1.2 and 1.4 are not reconstructed yet. It reports no error. Until it is complete, the label "passed hostile audit and blind reconstruction" is not available for N186.
