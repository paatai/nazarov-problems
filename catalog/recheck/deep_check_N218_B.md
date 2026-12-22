Curated by Paata Ivanisvili

# N218: independent reading B of "Pinned p-mean relaxation on finite graphs"

Source: Z. He, *Pinned p-mean relaxation on finite graphs*, version 1.0, first published 21 December 2026, 9 pp., preprint WRS-P011775, https://worldresearchstate.com/research/papers/WRS-P011775/v/1/ (PDF md5 bbce647a3bb55d1545e821042bda2656; its sha256 agrees with the one in the publication record). "ANP" = Amir, Nazarov, Peres, arXiv:2508.19411v1; "GPZ" = Gan, Peres, Zuo, arXiv:2512.05424v2.

22 December 2026. First version 02:50 PT; Sections 1 to 8 were final at 02:52 PT (md5 5ed3cc1820a11bbeb11060f0c03a9b1b), before I opened the other report; Section 9 and the sentence in brackets in Section 7 were added afterwards. This is the final version. *Independence.* I wrote paper audit 2 of our own paper on N218, so I knew the problem and our proof. I read He's text from the end (Sections 3, 2.3, 2.2, 2.1, then 5, 4) and wrote down my verdict before I opened the sheet N218. For this reading I opened neither the other report, nor a sweep file, nor the files on N218 in `targets/`.

## 1. Verdict

**VALID.** Sections 2 and 3 prove the theorem (1) of the text completely, for p ≥ 2, for p < 2, and for the lower bounds. The text is short. Some routine details are left to the reader; I supplied all of them (Section 4), and none changes a statement. No gap, no false statement.

**The conjecture of Amir, Nazarov and Peres for p > 2 is proved in this text**, with β*_p = β_p.

Sections 4.3 and 5 (two negative answers to questions of GPZ) are VALID. Sections 4.1 and 4.2 are VALID too, but their "sharp graph bound" is a finite approximation scheme and not a formula in terms of the graph.

## 2. The theorem and the question

*Notation.* n = number of inner vertices, B = boundary set (nonempty, of any size), f_0 with values in [0,1], τ(ε) = first time with ‖f_t−h‖_∞ ≤ ε, β_p = max{3, 2p/(p−1)}.

**Theorem that follows (He, (1)).** Let 1 < p < ∞. There is C_p such that for all n ≥ 1, all finite connected simple graphs with n inner vertices, all B, all f_0 and all ε ∈ (0,½]

- E τ(ε) ≤ C_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)} if 1 < p < 2,
- E τ(ε) ≤ C_p n^{β_p} log(1/ε) if p ≥ 2.

There are c_p > 0 and n_p such that for n ≥ n_p and ε ∈ (0,½] these orders are attained. For p ≥ 2 one graph with |B| ≤ 2 and one f_0 serve for all ε, and the lower bound holds for *every* order of the updates (the proof gives this; the theorem states only the mean for random order). On 0 < ε < 1 the upper bound for p ≥ 2 holds with 1+log(1/ε).

**ANP, Question 6.2, verbatim.** "Given 1<p<∞, what can be said about the asymptotics of τ*_p(ε)? For p>2, we expect that there are absolute constants C_p, β*_p such that for every connected graph G=(V∪B,E) with |V|=n inner vertices, every initial profile f_0:V∪B→[0,1] and every ε>0, E[τ*_p(ε)] < C_p n^{β*_p} log(1/ε); we conjecture that this holds with β*_p=β_p."

| Part of the question | Answer in He's text |
|---|---|
| conjecture for p > 2, with β*_p = β_p | **Yes**, for 0 < ε ≤ ½. n counts the inner vertices only, B is arbitrary, no factor log n. ("Every ε>0" is impossible as printed: for f_0 = 1 inside and 0 on B the time is ≥ 1 for all ε < 1. He says so.) |
| "what can be said about the asymptotics", worst case over all graphs with n inner vertices | **Yes, for every 1 < p < ∞**: the exact order jointly in n and ε |
| the same for a given graph | only formally (Section 4.2 of the text) |

*Comparison with GPZ, Theorem 1.2.* There N = |V∪B| counts all vertices, and the bound for p ≥ 2 has log(N/ε). So both points that were open for p > 2 (inner vertices only; log(1/ε)) are settled by He.

## 3. Statement by statement (in the order in which I read)

| Statement | Verdict | What I checked |
|---|---|---|
| §3, p < 2 | VALID | GPZ Thm 4.8 with N = D = n: hypotheses, every order of the updates, ε ∈ (0,½]. I read the proof: Lemma 4.5 and Claim 4.6 line by line (exponent 2+2/q, q = p−1), and the case ε > 1/16, which goes back to ANP Thm 5.9 (read as well). Padding by inner leaves at a boundary vertex changes nothing |
| §3, 2 ≤ p ≤ 3 | VALID | path of length ⌊n/2⌋ from B to a clique; n inner vertices in total; energy ≤ L^{1−p}; clique values differ by ≤ L^{(1−p)/p}; cost of a move ≥ c_p(k−1)s^p; Hölder gives t ≥ c_p n^{2p/(p−1)} |
| §3, p ≥ 3 | VALID | path with both ends in B; quadratic energy 4/L; a move s costs 2s²; t ≥ cL³. Dynamics on a path do not depend on p |
| §3, restart | VALID | the block bound holds for every order of the updates, so monotonicity and homogeneity (zero boundary) give values > 2^{−j}v after j blocks. This is what produces log(1/ε) |
| §2.3 (3), (4) | VALID | Bregman remainder of \|x\|^p; Cauchy–Schwarz and Hölder; boundary edges paid by Y |
| §2.3.1 (5) | VALID | for *every* set S of inner vertices: weights k+1−i, only D_if ≥ 0 on S and the whole cut are used; Chebyshev's sum inequality; both cases p ≤ 3 and p ≥ 3 |
| §2.3.2 (6) | VALID | subadditivity of x^α; p = 2 needs only ∂S ≠ ∅; each edge pays Σu_k² ≤ \|dg\|² |
| §2.3.2 (7) | VALID | test function (1−f)g², product rule, P ≤ 4Y and Σ\|df\|^{p−1}\|d(g²)\| ≤ 4Y; layer cake with density 2s; Jensen |
| §2.3.3 (8), first sweep, summation | VALID | all exponents; H ≤ C_p n² after the first sweep whatever \|B\| is; both ranges of bands |
| §2.2 (p < 2) | VALID | sign of the discarded boundary terms; path argument with plateaus; reverse Minkowski inequality; drift ≥ c_p n^{−2}M^{1/q}; sum over scales |
| §2.1 | VALID | monotonicity, two envelopes, τ ≤ τ⁺+τ⁻, 0 ≤ r_i ≤ g_i ≤ 1 |
| §5 | VALID | (P1), expectation bound, eigenvalue, second half of the argument; fast side from GPZ Prop. 1.6 |
| §4.3 | VALID | \|V\| = 2N, \|E\| = 3N−1, diameter ≤ 4, trajectory unchanged by edges inside B |
| §4.1, §4.2 | VALID | U and d are finite and positive by compactness; (G1); F_L ≤ T ≤ F_L+ηT; H_L ≤ F_L ≤ 2H_L |

*Section 4 as an answer.* GPZ, Question 6.2, asks for "precise graph-dependent bounds" for the maximum over f_0, and whether E τ ≤ C|I||E|Diam(G)log(n/ε) holds for p > 2 as it does for p = 2. The second part is answered: **no, for every p > 2**, even with inner degrees ≤ 3 (§4.3). For the first part §4.2 gives, for each graph, a finite optimization problem whose value is T up to a factor 1−η. Its size is exponential in L ≥ U log(|E|/(dη)), and U is itself a maximum over all profiles. This is correct, and it shows that T can be computed; it does not express T by known quantities of the graph. I would not call the first part solved.

*Section 5 as an answer.* GPZ, Question 6.1: is T_{p₂} ≤ C(p₁,p₂)T_{p₁} for all 1 < p₁ < p₂, all graphs and all ε ∈ (0,½]? **No:** it fails for p₁ = 2 and every p₂ > 2, on trees of maximal degree 3, by a factor ≥ c_p N²/log N. (Other pairs p₁ < p₂ are not treated.)

## 4. What is only sketched, and how it is completed

U(s) = |s|^{p−2}s, q = p−1, α = (p−2)/(p−1), a = max(1,2/q), β = 2+a, df = f_i−f_j, dg likewise, g = f−h, w = |df|^{p−2}.

**4.1. Constants in (3) (p ≥ 2).** Three elementary facts are used: (i) |x|^p−|y|^p−pU(y)(x−y), (ii) (U(x)−U(y))(x−y) are both comparable to (x−y)²(|x|^{p−2}+|x−y|^{p−2}); (iii) |U(x)−U(x−r)| ≤ C_p r(|x|^{p−2}+r^{p−2}). The text names (i). For (ii) and (iii) use the integral of U′. (ii) is "the scalar estimate used in (3)" of §2.3.3. In the sum of the remainders over the edges the linear terms vanish, since Σ_e U(dh)dg = Σ_{i∈I} g_iD_ih = 0.

**4.2. The last claim of (3).** H ≤ pΣg_iD_if by convexity. By (iii) and the balance at the updated value D_if ≤ C(r_iΣ_jw_ij + d_ir_i^{p−1}). Then Σg_ir_iΣ_jw_ij ≤ (Σr_i²Σ_jw_ij)^{1/2}W^{1/2} and Σd_ig_ir_i^{p−1} ≤ (Σd_ir_i^p)^{q/p}(Σd_ig_i^p)^{1/p}.

**4.3. Exponents in (5).** α/(1−α) = p−2, so the sum is Σ_{l_i>0} l_i^{3−p}. It enters with the exponent 1−α = 1/(p−1). If p ≤ 3 it is ≤ n^{4−p}, and n^α·n^{(4−p)/(p−1)} = n^{2/(p−1)}. If p ≥ 3 it is ≤ n, and n^α·n^{1−α} = n. Together this is n^a. The rank distances of the l_i later neighbours are ≥ 1,2,…,l_i because the graph is simple; with Chebyshev, l_iΣ_jb_ij ≤ 2Σ_j(j−i)b_ij.

**4.4. The inequality (7).** Testing D_if ≥ 0 with (1−f_i)g_i² ≥ 0 gives Σ_e U(df)d((1−f)g²) ≥ 0. With d((1−f)g²) = avg(1−f)·d(g²) − avg(g²)·df this is P := Σavg(g²)|df|^p ≤ Σ|df|^{p−1}|d(g²)| =: R. By Cauchy–Schwarz and (g_i+g_j)² ≤ 4avg(g²), R ≤ 2(PY)^{1/2}, so P ≤ 4Y and R ≤ 4Y. An edge belongs to ∂{g>s} exactly for s between g_j and g_i, so ∫₀¹2sF(S_s)ds = R. An inner edge lies in S_s exactly for s < min(g_i,g_j), so ∫₀¹2sΣ_{ij⊂S_s}w ds = Σw·min(g_i,g_j)². Now (5) and Jensen's inequality for the probability density 2s and the concave function x^α give W ≤ 2Y+3C n^a(4Y)^α.

**4.5. The inequality (8).** If the first term in (3) dominates, H ≤ CZ^{1/2}W^{1/2}, so H/Z ≤ CW/H; and Y^{α−1} = Y^{−1/q}. If the second dominates, H^p ≤ CZ^qG with G = Σd_ig_i^p, so (H/Z)^q ≤ CG/H. By (4), (G/H)^{1/q} ≤ C(1+n^{2/q}min(n, H^{−1/q})).

**4.6. The energy after the first sweep.** Just after an update of i to the value x ≥ h_i, the two balance equations give 0 ≤ Σ_{b∈B}[U(x−f_b)−U(h_i−f_b)] = −Σ_{j∈I}[U(x−f_j)−U(h_i−h_j)] ≤ 2(n−1). Multiply by x−h_i ∈ [0,1] and use (ii): the boundary edges at i contribute at most C_pn to Y, for any number of boundary neighbours. This depends only on f_i, so it remains true until the next update of i, after which the same estimate holds again. The inner edges contribute at most n² to Y. The first sweep costs nΣ_{k≤n}1/k on average, which is ≤ n log(en).

**4.7. "Summation up to exit".** H does not increase. In the band s < H ≤ 2s each step lowers H on average by at least the bound Z/n ≥ c s/(n·min{n^{1+a}, 1+n^as^{−1/q}}), whatever the past is. So the mean number of steps in the band is at most 2s divided by this number. The same for A when p < 2. Total for p ≥ 2: from C_pn² to n^{−q}, C(n log(en)+n^{2+a}), since Σ_s s^{−1/q} is geometric and is ≤ Cn at the lower end; from n^{−q} to cε^pn^{−q}, Cn^{2+a}log(1/ε). At the end M^p ≤ n^{p−1}Y ≤ ε^p.

**4.8. The path in §2.2.** Let i ∈ I have no strictly lower neighbour. Then D_if ≥ 0 forces all its neighbours to have the value f_i. If this held on the whole component of i in {f = f_i} ∩ I, and no boundary vertex were adjacent to it, this component would be a component of the graph without boundary vertices. So the path leaves every plateau downwards or ends in B. It is simple and has at most n edges. At the last inner vertex the boundary neighbour is replaced by the lowest one, which is the one that was kept.

**4.9. The dichotomy in §2.2.** On the path Σ|df| ≤ 1 and Σ|dg| ≥ M. If the edges with |dg| ≥ |df| carry half of Σ|dg|, the right side of (2) is ≥ cM^{1+q}/n^q, otherwise ≥ cM²/n^q (Cauchy–Schwarz and Σ|df|^{1−q} ≤ n^q). Since M ≤ 1, both are ≥ cM²/n^q. Dividing by CM gives Σd′_ir_i^q ≥ cM/n^q.

**4.10. Lower bounds.** n_p: for 2 ≤ p ≤ 3 one needs L^{(1−p)/p} ≤ ¼, so L ≥ 16 is enough; for p ≥ 3 the number of sites within L/256 of the centre is 2⌊L/256⌋+1 ≥ L/256, and each of them has moved by at least 1−2/256−5/8 > ⅓. The bounds on t are bounds for t moves in any order, which gives the integer b in the restart. After j blocks f ≥ 2^{−j}v holds on all vertices and "> 2^{−j}v" where v > 0. With j = ⌊log₂(1/ε)⌋ this gives ‖f−h‖_∞ > ε at time jb and before, and j ≥ ½log₂(1/ε) for ε ≤ ½.

**4.11. The cited Theorem 4.8 of GPZ.** In the proof of their Lemma 4.5 the block length t* must be an integer; take its integer part (t* ≥ 1 for large L, M). Condition (b) of Claim 4.6 is monotone in t*, and the loss is a factor 2. For ε ∈ (1/16,½] they use their Theorem 4.2, that is ANP, Theorem 1.9 (converse part), for which ANP prove the version with every order of the updates (Theorem 5.9 for degree ≍ n). I also know a second, different proof of the whole statement (part (c) of the theorem on lower bounds in our paper on N218).

**4.12. Section 5.** With s ↦ F′(s) ≥ (p−1)q₀^{p−2}, q₀ = 1/N+(x_{i+1}−x_{i−1})/2 ≥ 1/(2N) (from δ ≤ 1/(2N)), 0 ≤ a−z ≤ a^{p−1}/((p−1)q₀^{p−2}) ≤ a(2Nδ)^{p−2} = a/N². Further 1−(1−N^{−2})cos(π/N) ≤ (π²/2+1)/N² < 6/N², and t = ⌊mN²/24⌋ ≥ 2 for N ≥ 4.

## 5. The weakest points, and why they hold

1. **(5) is used for the level sets of g, not of f.** The ordered cut argument in GPZ is for level sets of f. Here S = {g > s} or a prefix in the order of g, so f may have edges in both directions across ∂S. The proof uses only D_if ≥ 0 for i ∈ S and the absolute flux through the whole cut, boundary edges included. That is enough.
2. **No dependence on |B|.** Three places are critical. In (4) the boundary part of the degree sum is paid by Y itself. In (6) and (7) boundary edges occur only in cuts or with min(g_i,g_j) = 0. The starting energy is handled by 4.6. For p < 2 the discarded boundary terms have the right sign because the updated value is ≥ h_i.
3. **No factor log n.** It would come from the start H ≈ n² down to H ≈ n^{−q}, i.e. from ≈ log n bands, if each cost n·n^{1+a}. By (7) the bands with large H are cheaper, and their costs form a geometric series. At the end the passage from H to the maximum norm costs only the constant factor in cε^pn^{−q}, because the bands are counted from n^{−q} and not from n².
4. **log(1/ε) in the lower bound.** The energy at the original scale gives only one block. The restart needs the block bound for every order of the updates and from every profile above 2^{−j}v; the first is true because the energy argument does not use randomness, the second by monotonicity.
5. **Uniformity in ε for p < 2.** The threshold in GPZ, Lemma 4.5, does not depend on ε: a ≤ 2K_pε^{1/q}L^{−1}M^{−1/q} ≤ ε/4 needs only 1/q ≥ 1.

*Attempts to refute.* p = 2: the time is about n·t_B with the largest mean hitting time t_B of B, and t_B is of order n² for a path and n³ for a clique with a path; this gives n⁴ = n^{β_2}, as claimed. A star (n log n) and a clique with one boundary vertex (n³) are below the bound. |B| → ∞ at one vertex: this vertex is close to h after its first update, consistent with 4.6. The exponents are continuous at p = 2 (from above) and at p = 3. The example of ANP on K₄ (n = 2, p < 2) is consistent. n = 1: one update suffices.

*Numerical test (evidence only, no part of the argument; `code_N218_B/ratios.c`, `ratios.txt`).* I computed the quotients of the two sides of (2)–(8) along trajectories from f_0 = 1 on graphs with 6 to 48 inner vertices (6 to 24 for p < 2) and up to 144 boundary vertices (random graphs, clique with a path, layers), for p ∈ {2, 2.4, 3, 4.5} and p ∈ {1.25, 1.5, 1.8}; (5) also for random sets S. All quotients stay bounded in n: (5) ≤ 0.71, (6) ≤ 0.32, (7) ≤ 0.76, (8) ≤ 0.90, H/n² ≤ 0.06 after the first sweep, Σd′_ir_i^q ≥ 1.5 M/n^q.

## 6. Comparison with our sheet N218

I opened the sheet after Sections 1 to 5 were settled.

| Item of our sheet | In He's text? |
|---|---|
| (1) p ≥ 2: C_p n^{β_p}log(1/ε) | **contained** (this is the conjecture) |
| (1) refinement C_p n³D^{θ_p}log(1/ε), D = average inner degree | not stated. It follows from his proof if one uses Σl_i ≤ nD/2 in (5) and nD in place of n² in (4) (checked by me) |
| (2) p < 2: C_p n^{2p/(p−1)}ε^{−(2−p)/(p−1)} | **contained** |
| (2) refinement n^{(2p−1)/(p−1)}D^{1/(p−1)} | not stated; follows from his proof with Σd′_i ≤ 2nD |
| (2) log(1/ε) for constant boundary values, p < 2 | not stated; follows from his theorem by rescaling at each scale 2^{−k} |
| (3) lower bounds | **contained in substance** (large n, ε ≤ ½; ours has \|B\| = 1 for p ≥ 2 and all ε < 1). For p ≥ 2 his bound holds for every order of the updates; our sheet states this only for p < 2 |
| (4) p = 2: order n(t_B+log n) for every graph | **not contained** |
| (5) upper bounds for an arbitrary order (number of sweeps), cyclic order | **not contained** |
| (6) consensus without boundary, no factor log n | **not contained** |
| earlier result: degrees ≤ 2 at the inner vertices, 2n³⌈log₂(1/ε)⌉ for all p | not contained for p < 3 (his exponent is then > 3, and for p < 2 he has a power of ε) |

He has, and our sheet does not: the lower bound n³log(1/ε) for every order of the updates for p ≥ 3; the two negative answers to GPZ, Questions 6.1 and 6.2 (second part); the approximation scheme for a given graph.

*The methods are different.* He follows the energy: a second estimate of the weighted mass, (7), makes the energy fall faster while it is large. Our proof works with the maximum norm (stability estimate, barrier, exponential moments). The two proofs are independent of each other.

## 7. Provenance and reception

One named author with a university affiliation. One version, no referee report. The text has no statement about automated assistance; the index of the site marks its three results as proved by the author and checked by an automated review. The file was made on 20 December 2026, 18:23 PT, and first published on 21 December 2026. [`sweep3_F.md` and `sweep3_G_he.md`: public in the author's code repository since 20 December, 20:15 PT, that is 21 December, 04:15 UTC.] Our own proof is about one day younger (first commit of this repository that contains it: 21 December 2026, 21:48 PT). So the priority for the conjecture and for the worst-case order is He's. Our proof was found independently.

Search on 22 December 2026, 02:45 PT (publication page, arXiv, DataCite, Zenodo, web): no later version, no erratum, no objection, no comment, no other proof. GPZ is still at version 2 (3 November 2026), which leaves both points open for p > 2.

## 8. Proposed text for the sheet

*Literature status:* SOLVED (preprint, not refereed): the conjecture is true. He \cite[(1)]{He26}; two readers of this project checked the proof independently.

*Previous results, new item:* \textbf{Solution.} Z.~He \cite{He26} (version~1.0, first published on 21~December 2026, unrefereed) proves the conjecture with $\beta_p^*=\beta_p$, and more: for every $1<p<\infty$, all large $n$ and all $\epsilon\in(0,\frac12]$ the supremum of $\E[\tau_p^*(\epsilon)]$ over all graphs with $n$ inner vertices, all boundary sets and all $f_0$ has the order $n^{2p/(p-1)}\epsilon^{-(2-p)/(p-1)}$ if $1<p<2$ and $n^{\beta_p}\log\frac1\epsilon$ if $p\ge2$; the upper bounds hold for all $n\ge1$. The same paper answers two questions of \cite{GPZ} in the negative: for $p>2$ the maximal expected time on a given graph is not bounded by $C_p|V||E|\operatorname{diam}(G)\log(N/\epsilon)$, and it is not bounded by a constant times the one for $p=2$.

*Bibliography:* \bibitem{He26} Z.~He, \emph{Pinned $p$-mean relaxation on finite graphs}, unrefereed preprint WRS-P011775, version~1.0, 21~December 2026; \url{https://worldresearchstate.com/research/papers/WRS-P011775/v/1/}.

## 9. Comparison with reading A

Reading A (`deep_check_N218_A.md`, final version 02:46 PT) was opened at 02:53 PT. **Both readings have the same result for every statement:** Sections 2 to 5 of the text are correct, no gap, nothing to repair. They also agree on the match with Question 6.2, on Section 4.2 (correct, but not a bound in terms of simple parameters of the graph), on the two negative answers to GPZ, and on the list of what is not in the text. Both found independently that the factors with D follow from his method and that log(1/ε) for constant boundary values follows by rescaling. No contradiction.

Points that only one reading has:

- *A, Section 5:* a two-line proof of the fast side at p = 2 without GPZ, Proposition 1.6. An update replaces |x_i| by at most (|x_{i−1}|+|x_{i+1}|)/3, so E Σ|x_i(t)| ≤ (1−1/(3m))^t Σ|x_i(0)|. I checked it. So the negative answer to Question 6.1 does not depend on GPZ.
- *A, Section 2:* the constants of the proof tend to infinity for p ↓ 1, p ↑ 2 and p → ∞. Correct. For p ↑ 2 this is unavoidable. Put ϱ = (2−p)/(p−1). For zero boundary values the time can be ≥ c n^{2p/(p−1)}log(1/ε) with c bounded below near p = 2, and for ε = e^{−1/ϱ} we have ε^{−ϱ} = e but log(1/ε) = 1/ϱ.
- *B, 4.11:* the integer part of t* in the proof of GPZ, Lemma 4.5.

*One more statement of ours that is not in his text* (it is named in the final version of our paper): the mean time in which the error is halved is ≤ C_pn³D^{θ_p} for p ≥ 2, **whatever the size δ of the error is**. I compared this with his estimates. Let the error be δ, so 0 ≤ g ≤ δ. The same proofs give H ≤ C_pn²δ² after the first sweep, and W ≤ C_p(Y+n^aδ^{2/q}Y^α) in place of (7). So the bands from n²δ² down to δ²n^{−q} cost Cn^β together. But H guarantees that the error is halved only when H ≤ c_pδ^pn^{−q}, and for p > 2 there are about (p−2)log₂(1/δ) further bands of full cost. So his argument gives C_pn^β(1+(p−2)log(1/δ)) for one halving. The uniform bound is an additional result for p > 2.

*Other places that are touched.* Sheet N217, item "Boundary analogue": GPZ, Question 6.1, has the answer no. The same author has a two-page text on Question 6.1 of ANP itself, *A star obstruction to comparing consensus times from the same initial profile* (WRS-P011937, 21 December 2026). I read it: correct; one leaf of a star at 1, p₁ = 2 and p₂ = p > 2 fixed, ε a negative power of the size, or ε = 1/6 and p₂ growing. This is the example of Theorem A on the sheet N217, which was recorded on 5 December 2026 and is therefore earlier; Theorem B there (all three parameters fixed) is stronger.
