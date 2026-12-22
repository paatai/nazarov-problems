Curated by Paata Ivanisvili

# Paper audit 2 — `paper/p-harmonic-relaxation-times` (N218)

Audited file: `main.tex`, md5 e7c52376806a235f55862aaf0dee72e6 (17 pages), the same at the start (01:27 PT) and at the end (02:12 PT, 22 December 2026). Read completely, line by line, after STATUS.md of the paper. The reports in the target folder were not opened, so this is an independent reading; `AUDIT_paper_1.md` was not opened either.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 8
All theorems are correct as stated, with complete proofs. The fixes concern one range of n, one missing sentence of reasoning, wording and credits. They are in `code_audit2/fixes.diff` (tested: 17 pages, no warnings).
Extra, not required: **two questions that the paper calls open can be answered.** Complete proofs are in `code_audit2/optional.diff` (to be applied after `fixes.diff`; 20 pages, no warnings). They need a second check.

## 1. Statements that were not covered by two checks
| Statement | Proof complete and correct? | What was checked |
|---|---|---|
| **Proposition 7.2** (recursion at every single update) | **yes** | Lemma 7.1 is applied with a_v = (𝓜F(u) − F(v))/λ; these numbers and the weights q_{u,v} do not contain f_t. The vertex updated at time t+1 is independent of f_t, so expectations can be taken term by term. On B, e_t = 1. κ depends on p only. μ_t = 1 for t ≥ 2κnδ/λ. Union bound: κδ/(4λ) ≥ 2n², and n·e^{−2n²} < 1/4 also for n = 1 (0.135) |
| **Lemma 7.1** | **yes** | (7.1); (1+\|a\|)/8 ≤ \|a+¼\|+\|a\| ≤ 2(1+\|a\|); both cases p ≥ 2, p < 2; existence of κ. The constant does not depend on d |
| **Proposition 8.3** (a path, every order) | **yes** | duality; unfolding at n (the sites i and −i do not interfere); a increases by z, r by z²; a² ≤ 2sr, r ≤ 2√a; s ≥ 1 needs n ≥ 7; k ≥ 3 because log 2/log(4/3) > 2 |
| **Remark 4.2** | **yes** | path: max F = n²λ exactly; clique with path: flow ≥ cn²λ^{p−1}, exponent 1 + 2/(p−1) = 2 + θ_p |
| **Remark 6.2** (synchronous updates) | **yes** | f_{t+1} ≤ F + max{s−λ,0} on V, also on B |
| **Remark 7.3** | **yes** | joint continuity in (a,b,p) on compact sets; Σ4^{−j/(p−1)}; see also m7 |
| **Remark 11.1** | **yes** | drift 1/3 away from the boundary; both sentences correct |
| "The dependence on D cannot be improved"; "right order in n and D" | **true, but the reason was missing in the text**: m2 | the lower bounds count all vertices and all edges. With n ≤ N, nD ≤ ND₀ and the upper bound C n^{a−b}(nD)^b, a − b ≥ 2, one gets n ≥ cN and, if b > 0, D ≥ cD₀ |

## 2. The other proofs
Re-derived step by step, no error: Lemmas 2.1–2.4; Lemma 3.1 (ties in F: levels slightly below and slightly above F(v_i); exponent 3−p; case p ≥ 3); Proposition 4.1 (Step 2 does not depend on the number of boundary neighbours; (4.12) by induction; inflow from B is contained in σ_u; (4.15) with Doob's inequality; Lemma 3.1 for the classes S_j, constant Σ4^{−j(1−θ)}); Proposition 5.1 (Step 2 for ties of h; Step 3 with t_i = 0 left out); Lemma 6.1; Theorem 5; Theorems 1, 2 (trials, constant boundary values); Lemmas 8.1, 8.2; Theorem 3(a) for ε up to 1; Theorem 3(b) (2 log 2·π²/8 = 1.71 ≤ 2; optional stopping); Theorem 3(c), (8.2) and the bracket for s ≤ ¼ and s ≥ ¼; Theorem 4, both bounds; Lemmas 10.1, 10.2 and Theorem 6.

## 3. Minor points (exact replacements in `fixes.diff`)
- **m1** (after Theorem 3). "By (c) the order in Theorem 2 is attained for all n and ε": (c) is stated for n ≥ 24, and for n = 1 the statement is false, because one update suffices. Now "for all n ≥ 24".
- **m2** (after Theorem 3 and after Theorem 6). The comparison that turns the lower bounds of the literature (all vertices, average degree of the whole graph) into statements about n and D is added in two sentences.
- **m3** (before Proposition 8.3, credit). The estimate with the quantities a and r is from Paterson–Peres–Thorup–Winkler–Zwick, *Maximum overhang*, Amer. Math. Monthly 116 (2009), 763–787; Amir–Nazarov–Peres quote it as their Proposition 5.2. Reference added.
- **m4** (Section 1.4). Theorem 3(b) is the standard argument with the first eigenfunction for linear dynamics; the text now says so.
- **m5** (Section 1.1). "converges almost surely"; the source turns to boundary values *for 1 < p < ∞* in Section 6 (for p = ∞ they are already in its Section 1.2).
- **m6** (Section 1.3). Grammar of the sentence about Remark 5.6 of Gan–Peres–Zuo.
- **m7** (Remark 7.3). The blow-up of C_p in Theorem 2 as p ↑ 2 is not an effect of the proof: with ε = e^{−1/ρ}, Theorem 3(a) gives C_p ≥ c_p/(eρ). Sentence replaced.
- **m8** (Section 1.3, literature). Added: K. T. Andersson, Master's thesis, Linköping 2009 (the same iteration in cyclic order: convergence, numerical experiments on the speed), and Gan, Corollary 4.6 (for p ≥ 2 and every graph: consensus time at most C_p log(n/ε) times the one for p = 2).

House style: author line, pdfauthor and the acknowledgment sentence are correct; no jargon, no overclaim in the abstract; "new, as far as we know" occurs once.

## 4. Citations (sources opened)
arXiv:2508.19411v1: Theorems 1.2, 1.7, 1.9, 5.1, Proposition 1.8, Section 6 with Question 6.2 (quotation exact). arXiv:2512.05424v2: Theorems 1.2, 1.3, 4.2, 4.8, Corollaries 1.4, 1.5, Proposition 1.6, Remark 5.6, Question 6.2 (quotation exact, title of version 2 correct). Elboim–Peres–Peretz: Theorem 2.1(b), bibliographic data. Gan, arXiv:2609.03856v1. The earlier paper of the project: Theorem on log(2n/ε), Section 9 with its four problems; Theorems 1–4 do answer them. All numbers in `main.tex` are right.

## 5. Literature search (22 December 2026)
arXiv (9 queries), OpenAlex (works citing the first two papers: 4 and 2; citing Elboim–Peres–Peretz: 11 listed), Crossref, Zenodo (8), DataCite (6; one refused), one further preprint server (6), web (3). **No other proof or claim of the conjecture, and no earlier bound without log n, was found.** Nothing on asynchronous Gauss–Seidel or coordinate descent for the graph p-Laplacian with a worst-case rate, except the papers cited. Glauber dynamics of the Gaussian free field from superharmonic data (arXiv:2609.27689) concerns p = 2 and the mixing profile; no overlap with Theorem 4.

## 6. Numerical tests (own program `code_audit2/audit2.c`, output `results.txt`; evidence only)
| Claim | Result |
|---|---|
| Lemma 3.1 (constant 8), random and hill climbing | largest quotient 0.97 |
| Lemma 7.1, 6000 configurations for each p | κ needed: 4.9 (p = 1.1), 2.3 (1.25), ≤ 1.1 for 1.5 ≤ p ≤ 8 |
| Propositions 4.1, 5.1, random graphs and clique with path | (F−h)/bound without constant ≤ 1.00 (p ≥ 2), ≤ 0.84 (p < 2) |
| (4.9), (4.12), (4.15) | ratio ≤ 0.54 of 1; error 10^{−15}; ≤ 1.25 of 5 |
| one step in Proposition 7.2 along the dynamics, κ = 2 | ≤ −0.94, needed ≤ −0.75 |
| Theorem 5, sweeps | ≤ 1.44 times the bound without constant |
| Lemmas 8.1, 8.2, five orders of updates | no violation; largest quotient in 8.2: 0.35 |
| Proposition 8.3, greedy, cyclic, random order, n ≤ 56 | τ ≥ 0.34 n³ log(1/ε) in all cases |
| Theorem 4 | 𝔼τ ≤ 1.06 n(t_B log(1/ε) + log n); 𝔼τ ≥ 1.7 times the claimed lower bound |

(Two errors of the test program itself were found and repaired; see the head of `results.txt`.)

## 7. Optional part: answers to two open questions of the paper (one reader only)
**(A) Open question (3): yes.** For p = ∞, 𝔼τ_∞(ε) ≤ C n³ log(1/ε), and C n² log(1/ε) sweeps suffice in every order. This removes log n from Theorem 1.7 and Proposition 1.8 of Amir–Nazarov–Peres; the order is attained on a path. *Idea:* a barrier with F − 𝓜F = λ(1 + log(1 + d_u)), d_u the number of inner neighbours. An update is bounded by the maximum over the neighbours, the exponential moment by the sum, and the factor 1 + d_u is paid by the larger step. *Stability:* F − h ≤ 20n²λ. This refines Lemma 3.3 of the source: along a path of steepest ascent with slopes between b₀/2 and b₀ every vertex has at most four neighbours on the path, so Σ(1 + d_u) ≤ 5n. Tests: quotient ≤ 2.1 on 55 000 structured graphs.

**(B) Open question (1), the special form asked for by Gan, Peres and Zuo (their Question 6.2): no.** For p > 2 there is no bound C|I||E| diam(G) log(N/ε). Take a path of n inner vertices between boundary values 0 and 1, give each vertex its own boundary leaf with exactly the harmonic value, and join all boundary vertices to one more inner vertex: |E| = 3n+3, diam ≤ 4. For small ε the leaves act only through the (p−1)-st power of the error, and 𝔼τ_p(ε) ≥ (n³/14) log(η/ε) for ε < η(n,p). The bound of this form *is* true for constant boundary values (with the largest distance to B in place of the diameter) and for consensus, where it generalizes Theorem 2.1(b) of Elboim–Peres–Peretz to p ≥ 2. Tests: the quotient by |I||E| diam·log doubles with n (0.12, 0.22, 0.42 for n = 6, 12, 24).

A second reader should look first at: the comparison principle (11.1) and its use of uniqueness for p = ∞; Lemma 11.1 (the window l − i ≤ 3); step (iii) of Proposition 11.2; (12.1) and the choice of η; the sentence in 12.1(a) that the proof of Proposition 7.2 applies with 1/λ ≥ 4n.

## 8. Files
`code_audit2/fixes.diff` (md5 fc2fbcb922506d60a895b6e283d7a82c), `code_audit2/optional.diff` (md5 437ca1cce27ca35fec59d0a475db0a38), `code_audit2/audit2.c`, `code_audit2/results.txt`. Usage in the paper folder: `patch -p1 < code_audit2/fixes.diff`, then, only after a second check, `patch -p1 < code_audit2/optional.diff`. After `fixes.diff` STATUS.md has to be updated (md5 values, 7 references instead of 5).
