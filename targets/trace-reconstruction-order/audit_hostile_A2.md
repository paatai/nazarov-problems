Curated by Paata Ivanisvili

# Hostile audit A, part 2 — `constructor_A2.md` (N203, an obstruction in two models)

22 December 2026, 07:07–07:15 PT.

**Audited version:** `constructor_A2.md`, md5 **3e47ae20fe9c01bca982612e5ff6b1d4**, and `blind_statements_A2.md`, md5 3918f863717c3595de8d4ee68041f47b, as in `MAIN_READY_A2.txt` (07:02 PT). No blind reconstruction was opened.
QLB is the unrefereed lower-bound manuscript on the sheet. I compared the models with its Sections 2, 5, 6 and 7.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem O1 (one- and two-point terms of a rigid motif) | **VALID** |
| Lemma O2 (cost of hiding a shift) | **VALID** |
| Proposition O3 (model M) | **VALID**; one sentence of the proof should be added (F3) |
| Corollary O4 | **VALID WITH FIX** F1 (S_0 ≥ 1) |
| Proposition O3' (model M', shared offsets) | **VALID WITH FIX** F2 (M_b is not defined; put M_b = 0) |
| Corollary O4' | **VALID WITH FIXES** F1, F2 |
| "One step of depth b certifies at most d + 2(b+2) + o(1), the iteration at most (6+o(1)) log₂ log n" | **correct** in model M' for the L² method; the wording must be changed (F5) |
| Description of the models | **honest**; one more difference to QLB must be named (F4) |
| Section 5 (variants, evidence in the other direction) | heuristic; not for the sheet |

**Strengthening (mine, Section 5; not checked by anybody else):** the hypotheses on vanishing moments and on small singleton terms are not needed, and the cap improves to d + 2(b+1), or to d + 2(b−1) if the space for the hidden bits is counted. The proof is half a page and replaces O3 and O3'.

**For the sheet:** yes, three or four sentences, as a statement about a model (Section 6). Not in the first lines of the sheet.

## 2. The proofs, checked line by line

- **O1.** Δ_D = −(χσ'+σχ')/2 and Δ_0 = −σ; passing from D to −D keeps (M_0, M_1) ≠ (0,0). By Proposition 3 of part 1 some D works. Taylor's formula with ∇ is exact; |R| ≤ L2^L max_{i≥2}‖∇^iφ‖. The bound φ(⌊N/2⌋) ≥ (4N)^{−1/2} holds for even and odd N. At y_1 = ⌊N/2⌋+⌈√N⌉: |N−2y_1+1| ≥ 2√N−2, and the ratio estimate e^{−15} needs t(t+1) ≤ 3N, true for N ≥ 400. Both cases of the conclusion are right. c_* is absolute, N_0 depends only on L.
- **O2.** Data processing for the length, Chebyshev twice. Correct for all k, m.
- **O3.** Given Y_I the two subtrees are independent in model M. The coefficient of t is (A+B)B(g_1+g_1') − B²g_2, and A+B = f(1) ∈ [0,1]. The induction is right. The labels lie in the window.
- **O4.** Orthogonality of the monomials; Σ 2^{b−j}·2(log S_j − log S_{j−1}) = 2 log S_b + Σ_{1≤j<b} 2^{b−j} log S_j − 2^b log S_0 ≤ (b+1) log S_b. The last step drops −2^b log S_0, so S_0 ≥ 1 is used.
- **O3'.** The three estimates for the binomial law hold for N ≥ 900. (In (a) the distance is at most 2√N+4, not 2√N+3; t(t+1) ≤ 5N is still true.) The set of v with x_j − v ∈ I is right, and so is Q_j ≥ λ_j, also for M_j < 900 and M_j = 0. Siblings are exchangeable, so k_j = E_V[(E_H B_j)²]. The error term is at most (3/2)η_j, and (a−e)² ≥ a²/2 − e². At the root |c(S)| ≥ (2 − 3/4)·k̂_{b−1}c_*/N_b.
- **O4'.** log(4/λ_j) ≤ log(4/c_4) + 4 log(S_j/S_{j−1}); the sum telescopes as in O4; N_b ≤ S_b costs 2 log S_b. Correct.
- **Iteration.** Σ b_i ≤ log₂ log n + O(1), because each step raises log S by a factor ≥ 2^b. The factors exp(−C2^b) change the exponents by O(1/log S_0) in each step, and these errors have a bounded sum.

## 3. Is the model faithful to QLB?

| Point | QLB | Model M' |
|---|---|---|
| Likelihood | (7.1): G_± = E_d Π_v(1 + ½(1−τ_v)Z_v), Z_v independent and centred | the same identity |
| Shifts | given the report, the unrevealed bits are fair and independent (Section 6.4); Y = V+H with a common V in the middle half of a group (6.4) | the same, for all windows |
| **Numbers of hidden bits** | differ from vertex to vertex; the revealed bits add known displacements, which also differ | the same M_j, N_j at all vertices of one level |
| Motif | Thue–Morse of high order | patterns with at least 2 vanishing moments; singletons small |
| Lengths | a_j = 2a_{j−1}+ε; T_j² ≥ N^ε T_{j+1}t_j; κ_j < a_j−a_{j−1} | S_j ≥ S_{j−1}², M_j+N_j ≤ w_j², w_j ≤ S_j/S_{j−1}: satisfied by QLB's choice |
| Closeness | L^r norm of the score, r ≥ 2 | L² norm, which is not larger |

So M' is a fair model. The third row is a real difference that Section 4.3 does not name: in QLB two siblings are not exchangeable once the report is fixed, and the argument "correlation = square" needs two siblings with the same numbers of hidden bits in the whole forced subtree. This is plausible, because there are far more siblings than possible numbers. It is not proved. "QLB's step obeys the cap" must therefore stay marked as unproved, as it is.

Model M alone is not a good model of QLB. By Lemma O2 a pair of runs of total length R hides on average at most 4qR/(pS_{j−1}²) orders. If the hidden bits of every vertex must fit into its own word, then N_j ≤ C·S_j/S_{j−1}², and the computation of O4 shows for d ≥ 2 that a step gives **no gain at all**. The gain of QLB comes only from the shared offsets. So the sheet should mention only M'.

**What the obstruction means.** It bounds from below the L² distance of the surrogate laws, so no estimate of the score in L^r, r ≥ 2, can give a better exponent. It does not bound the total variation distance of true traces, it does not concern other observations or other words, and it says nothing about T(n).

## 4. Required fixes

- **F1.** O4 and O4': add S_0 ≥ 1.
- **F2.** O3' and O4': add M_b = 0 (in the hypotheses for j = b). In Section 4.1(a) write t ≤ 2√N+4.
- **F3.** O3, choice of (h_j, D_j): add that the D found in the proof of O1 is not 0, because D = 0 would give |g_1| ≥ c_*/N_j at one of the two points, against the smallness of the singletons.
- **F4.** Section 4.3: add the third row of the table above to the list of differences.
- **F5.** Sections 3.4 and 4 and item 4 of `MAIN_READY_A2.txt`: "certifies at most log T(n) <= (4 + o(1)) …" reads like an upper bound for T(n). Write: "the method cannot give a lower bound for log T(n) larger than (4+o(1))(log n) log₂ log n" (6 in place of 4 for M').

These are errata for the end of the file; no proof changes.

## 5. Strengthening (mine; not checked by anybody else)

**Theorem S.** Take model M' with M_b = 0 (model M is the case M_j = 0) and put n_j = M_j+N_j. Let all patterns σ^{(j)} be nonzero, n_j ≥ N_0(L_j) with N_0 from Theorem O1, and w_j ≥ 4√n_j + 2L_j + 8. Let β_0 = 1/2 and β_j = (c_*/(4n_j))·β_{j−1}². Then there is a nonempty set S of **at most** 2^b leaves with |c(S)| ≥ 2β_b.

*Proof.* A configuration of level 0 is a leaf. A configuration of level j ≥ 1 is a vertex of level j with one or two occupied children, at chosen labels, which carry congruent configurations of level j−1. For a vertex in a configuration let F(t;y) = A(y)+B(y)t be the expectation of the product of the n_v over its leaves, given its type t and its shift y; for a leaf F(t) = (1−t)/2. Always 0 ≤ F ≤ 1. Two siblings c, c' with congruent configurations have shifts V+H_c, V+H_{c'} (up to a constant) with i.i.d. H's that are independent of V. Put

> b = E B(Y_c), κ = E B(Y_c)B(Y_{c'}) = E_V[(E_H B)²], a = E F(1;Y_c)B(Y_{c'}) = E_V[(E_H F(1;·))(E_H B)].

Then κ ≥ b² by Jensen's inequality, κ ≤ 1/4, and |a| ≤ √κ by the Cauchy–Schwarz inequality.

*Claim:* for every j there is a configuration of level j with |E B| ≥ β_j. For j = 0 this is |−1/2|. Let a configuration of level j−1 with b, κ, a be given. The shift of a vertex of level j is distributed as Bin(n_j, 1/2) up to a constant. Let g_1, g_2 be the functions of Theorem O1 for σ^{(j)} and n_j, and let α be the largest value of |g_1| for labels in the window.
- *One child*, at a label where α is attained: B_u(y) = bσ(h−y), so |E B_u| = |b|α.
- *Two children*, at labels h, h+D: as in Section 4.1, B_u(y) = a(σ(ξ)+σ(ξ+D)) − κΓ(ξ) with ξ = h−y, so E B_u = a(g_1(x)+g_1(x+D)) − κg_2(x,D).

If α ≥ √κ·c_*/(4n_j), take one child: |E B_u| ≥ |b|√κ·c_*/(4n_j) ≥ b²c_*/(4n_j). Otherwise α < c_*/(8n_j). By Theorem O1 and its proof there are x and D in the window with |g_2(x,D)| ≥ c_*/n_j; D = 0 is impossible, since it would give α ≥ c_*/n_j. Take two children: |E B_u| ≥ κc_*/n_j − 2√κ·α ≥ κc_*/(2n_j) ≥ b²c_*/(2n_j). This proves the claim. At the root c(S) = 2E B(Y_R). ∎

**Corollary S.** Let the leaf observations be as in O4, eps_0 = S_0^{−d} ≤ 1, S_0 ≥ 1, n_j ≤ (S_j/S_{j−1})² and S_j ≥ S_{j−1}².
1. ‖G_+ − G_−‖² ≥ S_b^{−d−2(b+1)}·(c_*/8)^{2^{b+1}}.
2. If moreover d ≥ 2 and n_b ≤ C·S_b/S_{b−1}² with C ≥ 1, then ‖G_+ − G_−‖² ≥ S_b^{−d−2(b−1)}·(c_*/(8C))^{2^{b+1}}.

*Proof.* (1) is the proof of O4 with 4n_j/c_* in place of 2N_j/c_*; note eps_0^{|S|} ≥ eps_0^{2^b}. (2) With s_j = log S_j, Σ_{j<b} 2^{b−j}·2(s_j−s_{j−1}) + s_b − 2s_{b−1} = Σ_{j=1}^{b} 2^{b−j}s_j − 2^b s_0 ≤ b·s_b − 2^b s_0. So c(S)²eps_0^{2^b} is at least S_b^{−2b}·S_0^{−(d−2)2^b} times the constant, and S_0^{2^b} ≤ S_b. ∎

The extra hypothesis in (2) is what Lemma O2 gives for the root: the hidden pairs of runs lie in a word of length S_b. QLB's choice satisfies it. So in this model one step raises the exponent by at most 2(b−1)+o(1): nothing for b = 1, like QLB's own gain (b−1)/4 − 1/20. The iteration cannot give a lower bound for log T(n) larger than (2+o(1))(log n) log₂ log n. QLB proves (1/4−o(1))(log n) log₂ log n.

**Points to attack in a second check:** |a| ≤ √κ (it needs that V is common and the H's are i.i.d.); that B_u does not depend on the children's shifts after averaging; the case α ≥ √κ·c_*/(4n_j); the use of the window in the definition of α.

## 6. Is it worth recording? Accepted wording

Yes. It explains why the known construction stops at (log n) log log n, and it is a proved statement. It belongs at the end of the first part of "Our progress", not in the first lines of the sheet. The constant is irrelevant there.

```latex
\smallskip
\noindent\emph{On the method of \cite{QLB}.} One step of \cite{QLB} passes from words of length about $N^{2^{-b}}$ to words of length $N$ and
raises the exponent $D$ of the bound $N^D$ by about $\frac b4$. We studied a simplified model of this step: sign patterns with vanishing moments
on $b$ nested scales, hidden by binomial shifts that are partly common to neighbouring words, with equally many hidden bits at all places of one
scale. In this model a step cannot raise the exponent by more than a constant times $b$, as long as closeness is measured by the $L^2$ norm of the
likelihood ratio and the terms with a single sign are negligible, as in \cite{QLB}. So in the model the iteration gives no lower bound for
$\log T(n)$ beyond $C(\log n)\log\log n$, with an absolute constant $C$. This is a statement about the model; it says nothing about $T(n)$ itself
or about other methods.
```

If Theorem S passes a second check, "sign patterns with vanishing moments" becomes "arbitrary sign patterns", and "and the terms with a single sign are negligible, as in \cite{QLB}" is dropped.

Do not write "the method of \cite{QLB} cannot give more", "log T(n) is of order …", or anything that sounds like an upper bound for T(n).

**Novelty:** none is claimed, rightly. I know of no discussion of the limits of this method.

## 7. Numerics (evidence only), `code_audit_A2/`

- `check_O1_exhaustive.py`: all sign patterns of length ≤ 7 (≤ 6 for N = 6400). The smallest value of N·max(|g_1|,|g_2|) is 0.96–0.97, for the pattern (1,−1); at the two points of the proof it is 0.44–0.47. Lemma O2: no violation for words of length ≤ 3 and up to 12 letters, with exact trace laws.
- `check_models.py`: the recursions for A(y), B(y) agree with a sum over all shifts in 300 random cases, exactly (42 of them with c(S) ≠ 0). The step of Theorem S holds in all 400 exact and 3000 floating-point models of depth ≤ 5; both cases occur (one child 7301 times, two children 1534 times), and the constant 1/4 is attained. The telescoping sums hold for 200 000 random sequences of lengths.
- The author's scripts `check_O1.py` and `check_O3prime.py` reproduce their stored outputs. In the second one only 7 of the 40 cases have c(S) ≠ 0.
