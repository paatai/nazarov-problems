Curated by Paata Ivanisvili

# Paper audit 1 — *Sharp worst-case bounds for asynchronous ℓ^p-relaxation with boundary values* (problem N218)

**Object:** `main.tex`, md5 e7c52376806a235f55862aaf0dee72e6 (17 pages, draft 1), read completely. **Time:** 22 December 2026, 01:27 PT to 02:16 PT. The proofs were checked before the target folder was opened. `AUDIT_paper_2.md` was not read.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 15.** All theorems are correct as printed, and all proofs are complete. The fixes concern the scope of some sentences, three short missing arguments, credit, and one misprint in a proof. All of them are in `code_audit1/fixes.diff` (tested: `patch -p1` in the paper folder, 17 pages, no warnings, no overfull boxes).

A second patch, `code_audit1/optional.diff`, contains two stronger statements with proofs (Section 6). It is not needed for the verdict and needs a second reader.

## 2. The statements that earlier checks do not cover

| Statement | Proof | Remarks |
|---|---|---|
| **Proposition 7.2** (recursion at every update; carries Theorems 1 and 2) | **complete and correct** | see Section 3 |
| **Proposition 8.3** (path, every order of the updates) | **complete and correct** | one misprint (minor 10); credit (minor 9) |
| **Remark 4.2** (power of n) | **correct** | existence of F is missing for the clique example; the two examples show more, namely that both powers are optimal (minor 7) |
| **Remark 6.2** (synchronous updates) | **correct**, proof complete | wording (minor 8) |
| **Remark 7.3** (constants for p in compact sets) | **correct** | no reason is given; added (minor 15) |
| **Remark 11.1** (multiple edges) | **correct** | treats only p = 2, while the conjecture concerns p > 2; the same graph works for every p (minor 13) |
| **"The dependence on D cannot be improved"** (after Theorem 3), **"right order in n and D"** (after Theorem 6) | **correct** | the deduction from the sources is missing (minor 3, 5) |

## 3. Proposition 7.2, step by step

1. *Lemma 7.1.* The reduction to Y = 1/4 and (7.1) are right. Lower bound for the left side: by (2.4) and ⅛(1+|a|) ≤ |a+¼|+|a| ≤ 2(1+|a|), for both signs of p−2. Upper bound for the right side: by (2.6); for p < 2 the bound (1+|a_i|)/(|s|+x) ≤ max{1, 5/(4x)} is right. κ exists because ω(0) = 0 < c_* and ω grows polynomially. It depends only on p. The weights q_i contain only the a_i.
2. *Application.* With a_v = (𝓜F(u)−F(v))/λ, X_v = (f_t(v)−F(v))/λ, Y = (𝓜f_t(u)−𝓜F(u))/λ both equations are (2.2), since φ is multiplicative, and the new value satisfies (f_{t+1}(u)−F(u))/λ = Y−1. So the weights do not depend on f_t, and the expectation of the right side is Σ_v q_{u,v}e_t(v).
3. *Recursion.* e_{t+1}(u) ≤ (1−1/n)μ_t + (1/2n)μ_t on I, and e_t = 1 on B. Hence μ_t ≤ max{1, (1−1/(2n))^t μ_0}, and μ_0 = e^{κδ/λ}. So μ_t = 1 for t ≥ 2κnδ/λ.
4. *Union bound.* κδ/(4λ) ≥ 2n², because A ≥ 1 and D ≥ 1 give δ/λ ≥ 4n² (also for p < 2). n·e^{−2n²} < 1/4 for every n ≥ 1.
5. *Use in Theorems 1 and 2.* The proposition is applied to f, h and to 1−f, 1−h, conditionally on the past; Lemma 2.3(b) keeps the bound if a trial fails. For constant boundary values it is applied with δ = 1 and h = 0 to values in [−1,1]; both one-sided hypotheses hold.

**Proposition 8.3.** (8.3) gives f_t ≥ M_t g_0 for every order. The dual measure, the unfolding (the sites i and −i are not neighbours, so one step is at most two elementary steps), the increments z of a and z² of r, a² ≤ 2s·r and r ≤ 2a^{1/2} are right. So a^{1/2} ≤ (4s)^{1/3} ≤ n/4 and M_{t+s} ≥ ¾M_t. From ε ≤ 1/2 one gets k ≥ 3, and s ≥ n³/512 for n ≥ 7.

## 4. The other proofs

Every step was derived again.
- **Section 2, Lemma 3.1, Proposition 4.1, Proposition 5.1:** correct. Points that I checked with special care: equal values of F in Lemma 3.1; independence of the number of boundary neighbours in Step 2 (g(u) ≥ s_u gives s_u^{p−2} ≤ C·a_{uv}); inflow from B in Step 4 (it is contained in σ_u); the martingale bound M_k ≥ ρ_y(X_k) and the factor 4 in (4.17); the use of Lemma 3.1 for the classes 𝓢_j; in Proposition 5.1 the absorption of the boundary terms.
- **Theorem 5, Lemma 6.1:** correct. **Theorem 3:** (a) correct also for ε near 1 (t ≥ n is used); (b) correct (submartingale, bounded increments, 𝔼τ < ∞); (c) correct, recursion (8.2) included.
- **Theorem 4:** correct (coupling with a binomial variable, both optional stopping arguments). **Theorem 6:** correct.

## 5. Optimality in D: the sources

Gan–Peres–Zuo, version 2, Theorem 1.3: for every N ≥ C_p and 2 ≤ D ≤ N there is a graph with **at most N vertices** and **average degree of the whole graph at most D** for which τ_p(ε) ≥ c_pN^{(2p−1)/(p−1)}D^{1/(p−1)}ε^{−(2−p)/(p−1)} (1 < p < 2, every ε ∈ (0,1/2]) or τ_p(1/2) ≥ c_pN³D^{θ_p} (p ≥ 2), for every order of the updates. Amir–Nazarov–Peres, Theorem 1.9: the same at ε = 1/2 without boundary.

In the paper n and D refer to the inner vertices. The two sentences are nevertheless right: for these graphs n ≤ N and nD ≤ N·D_0 (D_0 is the D of the source), so n³D^{θ_p} ≤ n^{3−θ_p}(N·D_0)^{θ_p}, and our upper bound forces n ≥ c_pN and then D ≥ c_pD_0 if p < 3. For p < 2 the argument is the same. For p ≥ 3 there is no dependence on D.

I also read the proofs of these lower bounds: Amir–Nazarov–Peres, Theorems 5.1, 5.7, 5.9, Lemmas 5.6, 5.12, Theorem 5.13; Gan–Peres–Zuo, Theorem 4.2, Lemma 4.5 with Claim 4.6, Theorem 4.8. I found no error. Both papers are unrefereed.

## 6. Optional statements (`optional.diff`, to be applied after `fixes.diff`; second reader needed)

1. **Theorem 3(c) on one graph for all ε ∈ (0,1/2].** With the values 0 and 1/2 instead of 0 and 1 at the two ends one has h = 1/4 on K and y(0) = 3/4, and the proof works for all ε ≤ 1/2 without the case ε > 1/4. Then the lower bounds for p < 2 and p ≥ 2 have the same form.
2. **For 2 ≤ p ≤ 3 the order n³D^{θ_p}log(1/ε) is attained jointly in n, D and ε** (new Proposition 8.3; half of the accordion graph of Amir, Nazarov and Peres with one boundary vertex). Their barrier shows that the profile "1 on the accordion, linear on the two paths" keeps 5/8 of its height during cn³D^{θ_p} updates in any order; since f_t is superharmonic, this can be iterated. The paper claims the dependence on D for p ≥ 2 only at ε = 1/2.

## 7. Minor points

| # | Place | Point | Fix |
|---|---|---|---|
| 1 | Abstract | "for all graphs": by Remark 11.1 the graph must be simple; the initial values also lie in [0,1] | wording |
| 2 | after Theorem 3 | "(c) … for all n and ε": Theorem 3(c) has n ≥ 24, and the claim is false for n = 1, where τ_p(ε) ≤ 1 | "for all n ≥ 24 and all ε ∈ (0,1/2]" |
| 3 | after Theorem 3 | dependence on D: in the source the size is "at most N" and the degree is that of the whole graph; the deduction is missing | three sentences (Section 5) |
| 4 | after Theorem 5 | "the bounds of Theorems 1 and 2 hold … in cyclic order": Theorem 5 does not contain the last statement of Theorem 2 (constant boundary values, log(1/ε)) | one sentence: rescale as in the proof of Theorem 2 |
| 5 | after Theorem 6 | as 3; also "each fixed ε" means ε ∈ (0,1/2] | one sentence |
| 6 | Section 1.3 | Gan's result for expanders has the exact order n log n, and for trees there is also a factor of the maximal degree | wording |
| 7 | Remark 4.2 | existence of F with F−𝓜F = λ in the second example; the examples show that neither the power of n nor that of D can be lowered | half a sentence each |
| 8 | Remark 6.2 | "removes the factor log n": in the source it is the logarithm of the number of all vertices | wording |
| 9 | before Proposition 8.3 | the estimate for the spreading of mass is quoted by Amir, Nazarov and Peres from Paterson, Peres, Thorup, Winkler and Zwick, *Maximum overhang*, Amer. Math. Monthly 116 (2009), 763–787 | citation added |
| 10 | proof of Proposition 8.3 | "j ↦ \|i−j\| is linear on {i−1,i,i+1}" is false as printed; meant is j ↦ \|k−j\| for the other sites k ≠ i | corrected |
| 11 | Section 9 | f_t(u) = 𝔼^Z f_0(X_t) is the relation with the fragmentation process in Elboim–Peres–Peretz, Section 3 | credit |
| 12 | Section 10 | for p = 2 the proof is that of Elboim–Peres–Peretz, Theorem 2.1(b) (bound for the energy that is independent of its initial value, then repeated halving) | credit |
| 13 | Remark 11.1 | only p = 2 is treated; for every p an update on this path is a weighted mean with the weights m^{1/(p−1)}, so the example works for every p | one sentence |
| 14 | Open questions | the star is the example in Gan–Peres–Zuo, Remark 5.6 | citation |
| 15 | Remark 7.3 | no reason for the claim | one sentence |

## 8. Citations, claims, form

- **Citations.** Opened and compared: Amir–Nazarov–Peres (Theorems 1.2, 1.7, 1.9, 5.1, Proposition 1.8, Question 6.2; the quotation is verbatim); Gan–Peres–Zuo, version 2 (Theorems 1.2, 1.3, 4.2, 4.8, Corollaries 1.4, 1.5, Proposition 1.6, Remark 5.6, Question 6.2; the quotation is verbatim, the title of version 2 is right); Gan; Elboim–Peres–Peretz, Theorem 2.1(b), journal data; the earlier paper of this project (its Section 9 has four problems, and Theorems 1–4 answer them). All theorem numbers are right.
- **Novelty.** Searches in arXiv on 22 December 2026 found no other work on this problem. The list "So the following is new" is fair; with minor 9, 11, 12 and 14 the credit is complete.
- **More than the sheet:** only the statements of Section 2 and the average degree in Theorems 5 and 6; all have proofs in the paper.
- **Form.** Author line, PDF author and the Acknowledgments sentence are as required; no other mention of tools; no e-mail address; no overfull lines. After the fixes the list has 6 references (`STATUS.md` says 5).

## 9. Numerical tests (evidence only; `code_audit1/`, own programs, one process)

- Lemma 7.1: κ = 2 was enough in all trials for 1.3 ≤ p ≤ 10, κ = 4.3 for p = 1.1.
- Proposition 4.1: (F−h)/(n²D^{θ_p}λ) ≤ 1 for paths, cliques with paths, accordions and random graphs, 2 ≤ p ≤ 8; on paths it is 1 for p ≥ 3. Proposition 5.1 with h = 0: quotient ≤ 0.62.
- Lemmas 8.1, 8.2 and M_{t+s} ≥ ¾M_t hold for greedy, cyclic and random orders. Proposition 7.2: the inequality for one update holds along the dynamics. Lemma 10.2: quotient ≥ 4. Remark 11.1: 𝔼_1H_B = 2^{n+1}−3.

## 10. Where I am least sure

- The lower bounds that give the optimality in D come from two unrefereed preprints. I read their proofs once.
- "New as far as we know" rests on searches; no citation index was used.
- `optional.diff` has been read only by me.
