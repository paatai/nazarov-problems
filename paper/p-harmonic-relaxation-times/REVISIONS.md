Curated by Paata Ivanisvili

# Revisions: paper/p-harmonic-relaxation-times

## From draft 1 to the final version (22 December 2026)

Draft 1 (`main.tex` md5 e7c52376806a235f55862aaf0dee72e6, 17 pages) was read by both paper auditors: ACCEPT WITH FIXES, fatal 0, major 0, minor 15 (audit 1) and 8 (audit 2). All fixes are applied (part A). After the audits an earlier proof of the main theorem became known; title, abstract and introduction were rewritten (part B). The numbers of all theorems, lemmas, propositions and remarks are those of draft 1.

### A. Fixes of the two paper audits

| Point | Place | Done |
|---|---|---|
| 1: no. 1 | abstract | "connected simple graph", "initial values in [0,1]"; the abstract is new, see part B |
| 1: no. 2; 2: m1 | after Theorem 3 | "for all n ≥ 24 and all ε ∈ (0,1/2]"; for n = 1 one update suffices |
| 1: no. 3; 2: m2 | after Theorem 3 | optimality in D: comparison of N, D₀ of the source with n, D; text of audit 1 |
| 1: no. 4 | after Theorem 5 | cyclic order and constant boundary values, p < 2: rescaling |
| 1: no. 5; 2: m2 | after Theorem 6 | the same comparison; "for each fixed ε ∈ (0,1/2]" |
| 1: no. 6; 2: m8 | Section 1.3 | Gan's results: wording of audit 1, and Corollary 4.6 from audit 2 |
| 1: no. 7 | Remark 4.2 | existence of F; neither power can be lowered |
| 1: no. 8 | Remark 6.2 | "the logarithm of the number of vertices" |
| 1: no. 9; 2: m3 | before Proposition 8.3 | credit to Paterson, Peres, Thorup, Winkler and Zwick; new reference [8] |
| 1: no. 10 | proof of Proposition 8.3 | the function j ↦ \|k−j\| for the other sites k ≠ i |
| 1: no. 11 | Section 9 | credit: fragmentation process, Elboim–Peres–Peretz, Section 3 |
| 1: no. 12 | Section 10 | credit: Elboim–Peres–Peretz, Theorem 2.1(b), for p = 2 |
| 1: no. 13 | Remark 11.1 | the example with multiple edges for every p |
| 1: no. 14 | open questions | the star is the example in Gan–Peres–Zuo, Remark 5.6 |
| 1: no. 15; 2: m7 | Remark 7.3 | both: reasons for the bounded constants, and the lower bound c/(eϱ) for C_p as p ↑ 2 |
| 2: m4 | Section 1.4 | Theorem 3(b) is the standard argument with the first eigenfunction |
| 2: m5 | Section 1.1 | "almost surely"; "for 1 < p < ∞" |
| 2: m6 | Section 1.3 | grammar of the sentence on Remark 5.6 of Gan–Peres–Zuo |
| 2: m8 | Section 1.3 | Andersson's thesis (2009); new reference [2] |

The steps that a fix changes were checked again: the comparison of N, D₀ with n, D (exponents 3−θ_p ≥ 2 and 2); Remark 4.2; Remark 7.3 (joint continuity in (p,a,b); ratio 4^(−1/(p−1)); ε^ϱ log(1/ε) = 1/(eϱ) at ε = e^(−1/ϱ), and e^(−1/ϱ) ≤ 1/2 for p near 2); the change of r in Proposition 8.3; weighted means in Remark 11.1. The sources of the new citations were opened: Elboim–Peres–Peretz (Section 3, (3.2)–(3.3); Theorem 2.1(b) and its proof), Gan (abstract, Corollary 4.6, Theorem 8.2), Andersson (Chapters 2 and 4), Crossref for *Maximum overhang*.

### B. Changes because of the paper of Z. He

Z. He, *Pinned p-mean relaxation on finite graphs*, version 1.0, first published on 21 December 2026 (WRS-P011775), contains the main theorem in terms of n = |I|: the conjecture for p > 2, and the order for every 1 < p < ∞, uniformly in 0 < ε ≤ 1/2. It also has the lower bounds for p ≥ 2 for every order of the updates, bounds for a given graph, and negative answers to two questions of Gan, Peres and Zuo.

1. **Title.** Old: "Sharp worst-case bounds for asynchronous ℓ^p-relaxation with boundary values". New: "Sharp bounds for asynchronous ℓ^p-relaxation with boundary values: an independent proof and refinements". Date line "22 December 2026".
2. **Abstract.** New: it names He's theorem and its date, calls the proof an independent one by a different method, and lists the stronger statements.
3. **Section 1.1.** New last paragraph with He's theorem, displayed as (1.2).
4. **Section 1.2.** After Theorem 1: credit; the bound for the time in which the error is halved. After Theorem 3: "Theorems 1–3 contain (1.2)". After Theorem 5: reference to He for p ≥ 3.
5. **Section 1.3** (new title "What was known, and what is added here"). The paragraph "So the following is new" is replaced by: an account of He's results; the list (i)–(v) of the statements that are not in his text; the remark that item (i) can also be obtained from his text; credits for Theorem 3. On the four questions in Section 9 of the earlier paper: He answers three of them too.
6. **Section 1.4.** He's method is named; credit for the counting argument to Gan, Peres and Zuo. Section 3 has the same credit before Lemma 3.1.
7. **Section 7.** The bound for one scale, which was a sentence in the proof of Theorems 1 and 2, is now the display (7.3). The proof is the same.
8. **Section 8.** He uses the graph Γ₁ as well; Proposition 8.3 is no longer presented as a result of this paper alone. **Section 10:** a decay rate that grows with the energy is also in his Section 2.3.
9. **Open question (1).** He's extremal problems for a given graph; the diameter bound is false for every p > 2 (his Section 4.3), so that this part of the question is removed.
10. **References.** New: [6] He. In all 8 references (draft 1: 5).

**The sentences of part B were not read by the paper auditors.** They contain no new theorem. The statements about his text agree with the two complete readings of it (`catalog/recheck/deep_check_N218_A.md`, `deep_check_N218_B.md`; both: no gap).

### C. Not applied
The optional parts of both audits are not in the paper, because the task asked only for the fixes. The merger read them as a second reader and found no error (see `STATUS.md`): `code_audit1/optional.diff` (Theorem 3(c) on one graph for all ε ≤ 1/2; the order n³D^(θ_p) log(1/ε) jointly in n, D and ε for 2 ≤ p ≤ 3) and `code_audit2/optional.diff` ((A) p = ∞ without the factor log n; (B) no diameter bound for p > 2). Part (B) is now also in the paper of He, with a similar example.
