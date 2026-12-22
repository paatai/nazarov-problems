Curated by Paata Ivanisvili

# Paper audit 1: `paper/saw-maximal-paths-plane`, *On the number of maximal self-avoiding paths*

22 December 2026, times in PT.

## Verdict: ACCEPT WITH FIXES

**0 FATAL, 0 MAJOR, 1 MINOR** (one word in the proof of Lemma 11.5). All proofs are complete and correct. The theorems, the abstract and the introduction claim nothing that is not proved.

| | md5 |
|---|---|
| audited `main.tex` (27 pages, in the folder since 14:00) | 09e4df4c89555cd9ca7bc4cccb11b0ec |
| `code_audit1/fixes.diff` | 91916e844bf8bc628d160bc9c1ee1dc1 |
| `main.tex` after `fixes.diff` | 5789507fec26fa01f72550cedcbccd0f |

`fixes.diff` was tested on a copy: it applies with `patch -p1`, and three runs of `pdflatex` give 27 pages without warnings and without overfull or underfull lines.

## 1. The text changed during the audit

I started with the `main.tex` of 13:26 (md5 26e27f23627ff5658d31a373934c1825, 26 pages). At 14:00 it was replaced by the present text. I compared the two files and read every changed line. The changes are one sentence of the introduction (Part IV) and parts of Section 11.

**The former text had one MAJOR error; the present text does not have it.** As fact (F2) it quoted the estimate [GM, (5.1)]: two sites x, y in infinite open clusters are not joined in the smallest box that contains the cubes of side 2K+1 around x and y, with probability at most e^{-αK}. The source states this for all x and y, and the quotation was accurate. But the statement is false if α does not depend on x − y. Let K be fixed and let y = x + L e_1. Each of the L − 1 cross-sections of the box between x and y is completely closed with the same positive probability, independently of the others. So for L → ∞ the probability that x and y are joined in the box tends to 0, while both lie in infinite clusters with probability at least θ(p)² > 0. The proof used (F2) only for two sites of a cube of side 3K, so Theorem 1.3 was never in danger. The present text does not quote (5.1). It proves what it needs as Lemma 11.1, and it uses only [GM, Theorem A].

## 2. The proofs

I derived each step again. "New form" is the mark in STATUS.md for statements that nobody except the author had read in this form. I read Sections 7.3 to 10 twice and the rest once.

| Statement | New form | Result |
|---|---|---|
| Lemmas 2.1–2.5 | | complete and correct |
| Lemma 3.1 (staircases) | | complete and correct; bounds of the flow on the levels 1–5 and the case of zero coordinates derived again |
| Theorem 3.2 (re-linking in a ball) | end of the proof | complete and correct |
| Lemmas 4.1, 4.2 (rooms) | yes | complete and correct |
| Section 5, Theorem 1.2 | constants | complete and correct, including the statement on the disjoint balls |
| Proposition 6.1 (links along a curve) | yes | complete and correct |
| Lemma 6.2, Theorem 6.3, Lemma 6.4 | yes | complete and correct |
| Lemmas 7.1, 7.2 (curves) | yes | complete and correct |
| Theorem 1.5 (comparison) | | complete and correct |
| Proposition 7.3 (strict inequality) | yes | complete and correct |
| Proposition 7.4 | | complete and correct |
| Lemma 7.5 | yes | complete and correct |
| Lemmas 8.1, 8.2 | | complete and correct; c_M does not depend on the size of the squares Q_a |
| Lemmas 9.1, 9.2 | 3×3 room | complete and correct |
| Lemma 10.1, proof at p_c | | complete and correct; the order of the choices π, M, K, ε is consistent |
| Lemma 11.1 (local uniqueness) | Step 3 | complete and correct, see Section 3 |
| Lemma 11.2, Proposition 11.3 | | complete and correct with the new cubes (K odd, centre Kz) |
| Lemmas 11.4, 11.5, Theorem 1.3 | | complete and correct, apart from one word (Section 4) |
| Theorem 1.1, Corollary 1.4 | | follow as stated; the cases p < p_c, p > p_c and p = p_c are all covered |

## 3. Lemma 11.1, the only long new passage

- **Step 1.** The wedge F is connected, and its critical probability is smaller than 1. In G = 2kF + Λ_k the inequalities x_1/2 − 5k ≤ x_2 ≤ 2x_1 + 5k hold (even with 3.5k on the left).
- **Step 2.** The ends of the three paths lie on the boundary of the square in the claimed order. The corner (−k,−k) and the site 0 are on the same side of γ' ∪ γ'', because x_1 + x_2 ≥ 3a/2 − O(k) on these paths. So the projections meet in a site. This site is a function of the first random set, and the second set is independent of it.
- **Step 3.** This step needs two free coordinates among x_2, …, x_d, so it needs d ≥ 3, which is assumed. A face of the shell has thickness 2k+1, exactly the thickness of Q_a. The conditions a ≤ m/4 and "towards 0 or at most m/2" keep Q_a in the face. The number of moves is bounded.
- **Step 4.** The shells are independent of the cubes inside them, and the events A_j decrease.
- **Use in Lemma 11.2.** The two concentric cubes have radii (3K−1)/2 and (5K−1)/2, so r − ϱ = K.

## 4. Issue

**MINOR 1** (line 999, last sentence of the proof of Lemma 11.5). For given S and ω' the statement concerns the sum over all possible ω, not each single one. The bound for each single ω is also true, but it is not enough for the lemma.

Old text (occurs once):

```
and their probability is at most $p^{-\abs S}$ times the probability of $\omega'$.
```

New text:

```
and their total probability is at most $p^{-\abs S}$ times the probability of $\omega'$.
```

**STATUS.md (not the paper).** Several entries are still placeholders (`@@TIME@@`, `@@BLIND3@@`, `@@BALL@@`, `@@TEX@@`, `@@PDF@@`, `@@FALL@@`, `@@CODE@@`, `@@BLINDA4@@`, `@@SEC6@@`). It says 25 references; the paper has 26.

## 5. Citations

Compared with the source:

| Citation | Result |
|---|---|
| [DKNPS], Theorems 1 and 2, Section 1 | correct, and the quotation is word for word; Theorem 2 is for end points in a cone away from the axes, which the paper does not contradict |
| [GM], Theorem A, Section 5(b), Section 5(c) | correct, and the source treats site percolation |
| [GM, (5.1)] | now mentioned only as the model of Lemma 11.1 ("a variant"), which is correct |
| [Ti, Lemma 2] | correct; in Lemma 9.2 it is applied to the connected complement of X |
| [Ta, Theorem 4.1.1] | correct |
| [I] (companion paper), Theorem B, Sections 7 and 8, the bound with u_n = c√n/ln n | correct; title and version agree |

**Not opened:** [Ke4, (2.15)–(2.19)] (the journal page did not give the text), [Ke3, Proposition 5.8], [Ru, Theorem 1], [RS, (3.6)], [KZ, Corollary 3], [BE], [BK85], [AV] and the papers cited only for context. The facts for which they are cited are standard, and I used them as the paper states them. The numbers of these results are therefore not confirmed here.

## 6. Abstract, introduction, credit, house style

- The abstract states the weaker bound for d ≥ 3 above p_c as such. Section 1.6 lists what is open: d ≥ 3 at p_c, the exponential bound for d ≥ 3 above p_c, and paths between two given points.
- Novelty is claimed with "as far as we know". The predecessors of the tools are named.
- Author line, `pdfauthor` and the sentence in the Acknowledgments have the required form. There are no e-mail addresses. All 26 references are cited.

## 7. Programs in `code_audit1/`

They are evidence only. No proof in the paper uses a computer.

- `check_flow.py` (Lemma 3.1). Without zero coordinates the bounds hold on all levels for d = 2, 3, 4, 5. With zero coordinates I tested d = 3: the flow has the required property for m = 900, 2000, 4000, 6000, but **not for m = 30, 90, 300**. This agrees with the lemma, which is stated for m ≥ m_0(d), and it shows that m_0 is not small for this flow.
- `check_H.py` (Lemma 6.4). The path H and the rooms, built from the text, have all stated properties for K = 378, 379, 420, 601, 1000. The bound k ≥ n_1K/7 fails for K = 200, n_1 = 1 (26 rooms); the estimate in the proof needs K ≥ 378. This is covered by "K sufficiently large". For K = 420 and K = 1000 the lower bound for |H| is negative, so there the test says nothing about it.
- `check_local.py` (Lemma 11.1). It tests the geometry of Steps 1 to 3 for small k, with d = 3 and d = 4 in Step 3. At most 28 diagonal moves were needed. It does not simulate percolation.

## 8. Not checked

The programs in `code/`, which were still being changed at 13:49, and the text in `fallback/`. I did not open the report or the files of the second auditor.
