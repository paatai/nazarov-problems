Curated by Paata Ivanisvili

# Second reading for N197: T. Correia, "Certified local algorithms for independent sets and Max-Cut in large-girth regular graphs"

22 December 2026. Started 02:31 PT. The verdict and Sections 1–3 were written (02:53 PT) before I opened Section 1.1 of `sweep3_D.md` or the folder `code_N197_bounds/`; the comparison is in Section 4.

**Source.** Version 1.0, dated 16 December 2026, 7 pages, DOI 10.5281/zenodo.25269244; one named author. Not refereed; automated assistance disclosed by the author ("independent human specialist peer review and formalization … remain pending"). I read the copy that the first reader had stored in /tmp (PDF md5 `70190625689d7589307aabd4daafea24`), and made no request to the site. The program of the author, `verify_large_girth_indep.py`, was not available to me and is not used here.

**Scope.** Section 3 complete (Lemma 3.1, Proposition 3.2, proof of Theorem 1, Table 2), and Sections 1 and 2 as far as they concern independent sets. Theorem 2 (Max-Cut, Section 4) and Section 5 were not checked.

## 1. Verdict

**Theorem 1 is correct, and its proof is complete up to a few lines that I supply below.** For every d ∈ {3,4,5,6} some local algorithm of finite radius has on every d-regular graph of sufficiently large girth an expected density above the stated number. So
i_∞(3) ≥ 0.445464, i_∞(4) ≥ 0.400880, i_∞(5) ≥ 0.365276, i_∞(6) ≥ 0.336039,
and the same bounds hold for the independence ratio α*_d of random d-regular graphs, because all but O(1/n) of the vertices of a random d-regular graph have a tree as neighbourhood of any fixed radius.

The result rests on a finite computation. I repeated it with my own program, written from the text alone, in exact integer arithmetic. It reproduces every entry of Table 2:

| d | rounds | base | reversal bonus | total | claimed |
|---|---|---|---|---|---|
| 3 | 51654 | 0.445256293664 | 0.000208489344 | 0.445464783009 | > 0.445464 |
| 4 | 7165 | 0.400404400000 | 0.000476430539 | 0.400880830540 | > 0.400880 |
| 5 | 9493 | 0.364687984388 | 0.000588627173 | 0.365276611561 | > 0.365276 |
| 6 | 12641 | 0.335554497393 | 0.000484988607 | 0.336039486000 | > 0.336039 |

(Decimals cut off after 12 digits. The comparison with the claimed numbers is exact. Program and output: `code_N197_bounds/second_reading_exact.py`, `second_reading_output.txt`.)

## 2. What I checked, line by line

| Statement | Verdict |
|---|---|
| Populations and stubs in one forward round | VALID |
| Star rounds k = 1, 2, 3, 4: contraction and reward | VALID |
| Roundings are realized by coins | VALID; one sentence is inaccurate for the first round, harmless |
| Lemma 3.1 (pairing lemma) | VALID |
| Reversal rules (i)–(iii), Proposition 3.2 (invariant, size) | VALID WITH A FIX: one case is not mentioned; proof below |
| Proposition 3.2 (lower propagation) | VALID |
| Proof of Theorem 1: finite radius, transfer to large girth | VALID |
| Table 2 | VALID, recomputed |

**Forward round.** Let S = z² be the number of open stubs, T the number of live ones. The active stubs are the ka stubs of the active centres and all S−T dummies. With ka = T−ze their number is S−ze = z(z−e). A passive stub has an active partner with probability (z−e)/z, so a passive node of degree i has h hits with probability C(i,h)((z−e)/z)^h(e/z)^{i−h}. The stubs that stay open are the passive stubs with a passive partner: ze·(e/z) = e². All of them belong to passive nodes, because Σiy_i = T−ka = ze. So the new z is e, exactly. A given active stub hits a passive node of degree i that has no other hit with probability (iy_i/S)(e/z)^{i−1}, and the k stubs of a centre are independent; this gives w_J with the multinomial factor.

**Rewards.** k = 1: a node of degree 1 is taken and its neighbour excluded. k = 2: the usual contraction of a node w of degree 2 with its neighbours u, v to a node M of degree i+j−2; M selected stands for {u,v}, M excluded for one of u, v, w. So the reward 1 per star, plus the later reward of M, is correct, also for m = 0 (M is isolated, total reward 2) and for m > 9 (M excluded). k = 3, 4: the leaves of largest degree are excluded first. A retained node all of whose stubs are hit has only excluded neighbours (dummies, unused centres, centres of a deletion round), because the leaves of used stars are not in these classes.

**Coins.** e = L⌈(T−kt)/(Lz)⌉ gives ka ≤ kt, so a ≤ t ≤ x_k. T and ze are divisible by L, hence by k. The text says "L divides z"; for the first round z = dU = d·10²² is not divisible by 2520, but e is, and this suffices. (The program confirms the divisibility in every round.) Every floor is a thinning with a fixed probability, so the forward masses are exact and not approximations; no error analysis is needed.

**Lemma 3.1.** The number of rounds is fixed and n → ∞. Given the past, the pairing of the open stubs is uniform. Bounded explorations from finitely many given nodes are disjoint and meet no short cycle with probability 1−O(1/n), so the frequencies concentrate, and the futures of finitely many given live nodes are asymptotically independent and depend only on their degrees. (Two given nodes are adjacent with probability O(1/n). So the correlation between the leaves of the same star is not in conflict with the lemma.) The k neighbours of a centre are such nodes: after the centre has been removed they lie in different components of the tree. The marks are exchangeable, because the rules do not distinguish ports.

**Invariant.** For every open edge at most one endpoint is selected or has a mark ("permission") on the edge. I checked each type of edge that is restored in one round:
- passive–dummy, passive–unused centre, dummy–dummy, centre–centre: at most the passive node is selected; no marks.
- deletion centre–passive: an offer comes only from an excluded passive node, which has no mark on the restored edge. So the centre may be selected or marked there. Several centres at the same passive node do not disturb each other.
- inside a star: exactly one of u, v, w is selected if M is excluded, u and v if M is selected. The new mark of v on vw is allowed, because w is excluded without marks.
- *external edges of a star (the case that is not in the text).* Let e be an edge between a leaf u of a composite M and a node X, open after the round. X is a passive node, a dummy, or a leaf of another composite M' that is unfolded in the same round. Suppose u is selected or has a mark on e after unfolding. If M was selected, then M' (or X) is neither selected nor marked on e. If M was excluded, then u is selected only if all external ports of u, in particular e, were marked in M, and u keeps a mark on e only if M had it. So in all cases M was selected or marked on e, and by the invariant X, or M', was neither selected nor marked on e. If X is a leaf of M', then X is not selected (M' is not selected, and the external port e of X is not marked in M'), and X has no mark on e. For k = 3, 4 the marks of an excluded composite are dropped and only the centre is selected. So the invariant holds after the simultaneous unfolding of all stars. ∎
- l = i−1 and c−l = j−1 cannot hold together, since c ≤ i+j−3; and the new numbers of marks are at most j−1 and i−1.

At the end all edges are open and the selected nodes form an independent set. Its size is the base reward plus one for every centre selected in a deletion round.

**Lower propagation.** P_{jc} is a lower bound for the conditional probability of the colour c given the degree j after the round. All transitions have non-negative coefficients. The split of c marks among i−1 and j−1 external ports is hypergeometric. In a deletion round the probability p that an active stub receives an offer is at least H/A ≥ b/V, so thinning to exactly b/V is possible, and the number of offers of a centre is binomial with parameters k and b/V, because its neighbours are different nodes with independent futures.

**Large girth.** After T_0 rounds everything is decided by the ball of a finite radius R. On a d-regular graph of girth > 2R+2 every such ball is the same tree with the same labels, so the expected density is equal to the value on the tree, without an error term. The numerical value of the radius is irrelevant for i_∞(d).

## 3. Tests

- *Exact program* (`code_N197_bounds/second_reading_exact.py`, about 110 lines, integers only; written from Section 3 of the text). Besides Table 2 it gives a second value for the density: the lower bound for the mass of selected original vertices at the end of the reversal. It agrees with base + bonus in all 16 printed digits for every d. This is an independent check of the reward accounting. In every round the program also verifies 0 < e < z, 0 < a ≤ x_k, T ≤ S, the divisibility by k, and that the colour masses do not exceed the populations.
- *Simulation* (`code_N197_bounds/second_reading_simulation.cpp`, random pairing with 3–6 million vertices, coarse parameters (D,C) so that there are 186 to 1350 rounds). The sets produced have no conflicting edge, and base and bonus agree with the exact recursion for the same parameters within the statistical error: for example d = 3, (400,20): 0.43997 and 0.00031 against 0.439952 and 0.000322; d = 5, (400,20): 0.360896 and 0.000701 against 0.360943 and 0.000700.
- *Remark.* For d = 4, 5 and about 1000 rounds the finite system with activation probabilities fixed in advance is unstable: fluctuations of relative size 10^{−3} are amplified, and the simulation leaves the predicted path. With probabilities computed from the actual populations, or with few rounds, it follows the prediction. This does not affect the proof, which concerns the limit n → ∞ for a fixed number of rounds and the exact expectation on the tree.
- *Upper bounds.* The values are below the known upper bounds 0.45079, 0.41110, 0.37918, 0.35290 for d = 3, 4, 5, 6 quoted in the text.

## 4. Comparison with the first reading (written after the verdict)

- *Verdict.* The same: no gap in Section 3 of the text.
- *Numbers.* The first reader's program `recursion.py` and mine were written separately, both from the text. They give the same numbers of rounds and the same base, bonus and total, in all 16 digits that both print. So a common misreading of the text is the only way in which both could be wrong; the two simulations, which run the algorithm itself on random graphs, speak against it.
- *Only in this report:* the case of an open edge between the leaves of two stars that are unfolded in the same round (Section 2, external edges); the remark on the divisibility of z in the first round; the second accounting through the mass of selected vertices; the instability of the finite system when the activation probabilities are fixed in advance.
- *Only in the first report:* the comparison of one simulated path with the one-step predictions of the recursion (`along_trajectory.py`).
- *Checked by neither reader:* Theorem 2 of the text (Max-Cut) and its Section 5.

## 5. Earlier lower bounds: two corrections

The sheet N197, the index entry and earlier records of this project, and also Section 1.1 of `sweep3_D.md`, name 0.4361 (Csóka, Gerencsér, Harangi, Virág) as the best proved lower bound for d = 3 before this preprint, and the first version of my change of the sheet repeated it. This is wrong.

1. *d = 3.* C. Hoppen and N. Wormald (Combinatorica 38 (2018), 619–664, arXiv:1308.0266, Theorem 9.2) prove the bound α₀ = 0.43757463… for cubic graphs of large girth, hence α*₃ ≥ 0.43757. Csóka (arXiv:1602.02747, footnote 2) says that this number has no proved error bound. But it is an explicit integral of a rational function,
α₀ = ∫₀¹ 3(1−p)(2p⁵+9p⁴+18p³+22p²+8p+1) / (2(1+p)(p⁴+4p³+8p²+14p+3)) dp.
I derived this formula again from the vectors (9.2)–(9.5) of their proof, after comparing each vector with its defining sum (power series, first 24 coefficients). Lower and upper sums in exact integers give 0.437572 ≤ α₀ ≤ 0.437577 (`code_N197_bounds/hoppen_wormald_d3.py`). The arXiv text has two misprints: in the case (9.4) the expected output is 8p²(p²+1)/((1+p)⁵(1−p)), printed with 8p; and the denominator of dy₄/dp contains 1+p, printed 1−p² (the printed formula would give 1.0422). The stated constant is right. I did not check the general theorem on prioritized algorithms that the proof uses (Theorem 8.1 there, refereed).
2. *d = 5, 6.* The values 0.35930 and 0.33296 are due to W. Duckworth and M. Zito (Theoret. Comput. Sci. 410 (2009), 5236–5243) for random regular graphs. Hoppen and Wormald carry them over to large girth (Table 8.1 and the text before it).

The new bounds are not affected. For d = 3 the gain over the best earlier proved bound is 0.0079, over the uncertified value of Csóka 0.00014.

## 6. Files changed

- `problems/N197-limiting-independence-ratio-of-random-regular-gr/problem.tex`, `problem.pdf`: the item "Lower bounds" (new bounds, checked twice; earlier bounds with the credits of Section 5), further question (i), and the references Hoppen–Wormald and Duckworth–Zito. The status line is unchanged.
- `catalog/openness/G_prob_comb.md`: one dated line in P061-Q5 and one in P061-Q6.
- `catalog/recheck/second_reading_N197_Correia.md` (this report).
- `catalog/recheck/code_N197_bounds/`: `second_reading_exact.py`, `second_reading_simulation.cpp`, `second_reading_output.txt`, `hoppen_wormald_d3.py` (new; the files of the first reader are unchanged).
- For the index, the log and the progress file: `N197.yaml` (`our_status`, then `status_refs`), `N197.md`, handed to the coordinator.

Not changed: the sheets N193 and N196 (they do not quote these numbers) and `sweep3_D.md` (record of the first reader; see Section 5).

Finished: 22 December 2026, 03:16 PT.
