Curated by Paata Ivanisvili

# Paper audit 1: `paper/fiid-three-colouring` (problem N193)

- **Audited version:** `main.tex`, md5 `8fd20217b7ea4d0ccdc6e99b76ad5ce5` (frozen version of 23:27 PT, 21 December 2026; 12 pages). The md5 was the same at the start (23:29 PT, 21 December) and at the end (00:14 PT, 22 December 2026).
- `main.pdf`, md5 `f403fef61e1f428ac6abfd99b1fb519c`: its text agrees with a fresh build of this `main.tex`.
- **Fixes:** `code_audit1/fixes.diff`, md5 `74adff3741bda00518de094a50aac79f` (use `patch -p1` in the paper folder). Tested on a copy: all 14 replacements together compile in three runs with no warning, no overfull or underfull box and no undefined reference (13 pages; page 13 holds references only).
- All numbers of statements, equations and references are those of the audited version. Remark 3.4 (k = d) and Proposition 3.6 (large degree), which the task named first, belong to an older draft and are no longer in the paper.

## 1. Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 2, MINOR 8.** I found no error in any statement and no gap in any proof. Both major points are missing credit in the introduction:

- **F1 (MAJOR).** The bound (1+o(1)) d/log d for the full group Aut(T_d) is presented as a gain over the literature. It follows from a published theorem of Bernshteyn (Invent. Math. 2023), which the paper does not cite.
- **F2 (MAJOR).** The greedy algorithm with forced colours, and its range k log k on random graphs, are due to Achlioptas and Molloy (FOCS 1997). The paper does not cite them and credits a later paper.

## 2. Every statement

"Yes" means: proof complete and correct as printed.

| Statement | Proof complete and correct | Remarks |
|---|---|---|
| **Checked before only by the writer** | | |
| Lemma 3.4 | **yes** | Section 3.1 |
| Proposition 3.5 | **yes** | Section 3.2; one half-line should be added (F9) |
| Remark 2.5 | **yes** | Section 3.3 |
| Remark 2.6 | **yes** | Section 3.4 |
| Corollary 1.4, approximate number and general base spaces | **yes** | Section 3.5; wording F10 |
| **Checked before by two readers** | | |
| Theorem 1.1 (criterion) | yes | Sections 4.1, 4.2 |
| Theorem 1.2 (d−1 ≤ k log k) | yes | from Proposition 3.5, Lemmas 3.2, 3.3, 3.6 |
| Theorem 1.3 (table) | yes | |
| Theorem 1.5 (lower bound) | yes | Section 4.4; k is not introduced in the statement (F6) |
| Lemma 2.1, (R1)–(R3), (M1), (M2), (2.5), (2.6) | yes | |
| Lemma 2.2 | yes | |
| Lemma 2.3, Corollary 2.4 | yes | Section 4.1 |
| Lemmas 3.1, 3.2, 3.3 | yes | all coefficients recomputed (Section 4.3) |
| Remark after Lemma 3.3 | yes | g − xg′ < 0 at 2/5 for (5,3), (7,4), (10,5), (13,6) |
| Lemma 3.6 (monotonicity in d) | yes | |
| Remark 4.1 | yes | |
| Formulas of Section 1.4 | yes | one of them is not immediate (F7) |

The paper claims nothing beyond its theorems. Compared with the problem sheet it adds the cases n = 4, 5, 6, the approximate number and general base spaces in Corollary 1.4, and Remarks 2.5 and 2.6. All of this is proved in the paper. The case d = 13 of the sheet is left out, as STATUS.md explains.

## 3. The statements checked before only by the writer

### 3.1 Lemma 3.4: proof complete and correct
With n = d−1 and a_m = P(J_m ≥ 2), conditioning on the number m of coloured neighbours gives g = Σ binom(n,m)(1−x)^m x^(n−m) a_m. In x g′ the index shift uses (m+1) binom(n,m+1) = (n−m) binom(n,m), and the formula of the paper follows. The identity a_m − a_(m+1) = (2/k) P(J_m = 2) holds because J falls by at most one in each step. So g − xg′ is the stated convex combination, also at x = 0 and x = 1. The term m = n is P(J_n ≥ 2) > 0, since k ≥ 3. I also confirmed the resulting identity as an identity of polynomials for 3 ≤ k ≤ 7 and 3 ≤ d ≤ 14.

### 3.2 Proposition 3.5: proof complete and correct
- *Coupling H(m,i−1) ≥ H(m,i):* the new sequence is uniform on [i−1], and if the old one exhausts [i], the new one exhausts [i−1]. Correct.
- *(3.4):* the ratio of the two probabilities is (k−j)/(j+1) · (1 − 1/(k−j))^m · H(m,k−j−1)/H(m,k−j), and log(1−1/N) ≥ −1/(N−1). Correct.
- *The number z:* for j = 3 inequality (3.4) gives exactly z/4. For j = 2 it gives (k−2)/3 · k^(−3/(k−3)) · e^(−m/k). This is at least z/3 because 3/(k−3) ≤ 4/(k−4). The paper does not say this (F9).
- *Constants:* the minimum of 1 + z/3 + z²/12 − 2 log z is at z = √13 − 1 and equals 0.51897…; 2 log(1/θ) at k = 100 is 0.44468…, and it decreases in k. Correct.
- *6 ≤ k ≤ 99:* the reduction to the largest d and the recursion for N_m(i) are correct. I repeated the check with a different formula for N_m(i) (inclusion–exclusion). All inequalities hold. The smallest quotient is 1.12615…, at k = 6, d−1 = 10, m = 6, so "more than 1.12" is right.
- For comparison: the estimate for k ≥ 100 already works for k ≥ 84. So the two ranges overlap safely.

### 3.3 Remark 2.5: proof complete and correct
If the messages become constant, then F(t) = P(τ(Z) > t) is continuous, because the time of Z is one of countably many uniform variables. It satisfies F(0) = 1 and F(t) ≤ 1−t, so it takes every value in (0,1]. As a limit of (2.6) it solves y = (1−t)g(y), and it is the largest solution. Therefore R(x) > R(F(t)) for all x > F(t). Since F takes all values, R = x/g is strictly increasing, and xg′ ≤ g on (0,1]. This argument uses neither (1.2) nor Lemma 2.2. The sentence on simulations is supported by my own runs: for (d,k) = (5,3) the largest chain has 72.8 %, 73.3 % and 72.9 % of the vertices for 10⁵, 10⁶ and 4·10⁶ vertices.

### 3.4 Remark 2.6: proof complete and correct
The map h exists since every vertex of B has at least d−1 ≥ k−1 neighbours farther from o. The event concerns only labels outside B, the conditions are independent, and each has positive probability (x(t) > 0 by Lemma 2.2, so (1.2) is used here, as it must be). For w ∈ W all signals that enter Z(v,w) have times larger than t > U_w, so Z(v,w) = (U_w, h(w)). The induction towards o is correct: at each v ≠ o the k−1 colours different from h(v) have arrived before time t < U_v. At o the same holds in (2.10). The case r = 0 is included.

### 3.5 Corollary 1.4 for the approximate number and general base spaces: proof complete and correct
- *Upper bounds:* the approximate number is at most the exact one.
- *Lower bounds:* from c: A → [k] with μ(A) > 1−ε one gets an equivariant map with P(φ_u = φ_v) ≤ 2ε on every edge, and Theorem 1.5 applies. Theorem 1.5 is stated for such maps.
- *General base:* Bowen's Theorem 1.1 says that all Bernoulli shifts with nontrivial base over a countable group that contains a nonabelian free group are factors of each other. There is no condition on the entropy or on atoms, so every (K,κ) of the corollary is covered. If X → X′ is a factor map, the pull-back of colourings shows that both numbers of X are at most those of X′. Here there are factor maps in both directions, so the numbers are equal. This agrees with Theorems 6.46 and 6.47 of Kechris and Marks.
- Only the wording of the definitions needs a small change (F10): the shifts are free only outside a null set, and the words "this number" follow the definition of the approximate number, but the exact one is meant.

## 4. The points listed in STATUS.md

### 4.1 Lemma 2.3
*Case 0* is (R2) with the time t. *Case 1.* Given (A_i,B_i), the event Q_i has probability at most (1+(d−2)L)(t−s), because U_v and the A_j, j ≠ i, are independent of this pair, and x_(n−1) has the Lipschitz constant L. If Q_i fails, then s is the time U_w of a vertex w ∈ V(v,w_i). So s is different from U_v and from the times of all A_j, and N is constant on [s,t].
- If U_v < s or |N(s)| ≥ k−1, both times are smaller than s, and the inputs agree before s; (R2) gives A = B.
- Otherwise a time ≤ t of A needs |N(s)| = k−2 and the missing colour from A_i. The conditional probability is (1−r) · P(|N_(d−2)(x_(n−1)(r))| = k−2) · 2/k = (1−r) g′(x_(n−1)(r))/(d−1) by (2.2). For F_i′ the same holds with x_n, since the messages B_j have the index n. The sum over i and over the two events is M_n ρ_(n−1)(t).

*Case 2:* 2·binom(d−1,2) = K₂. The case n = 1 (A_i = ∅) is covered. *Step 2:* M + K₁/λ + K₂η = (1+M)/2; the step h = η/(4L) gives an increase of at most 2Lh = η/2. So finitely many steps lead from 0 to T. Correct.

### 4.2 Theorem 1.1, the two uses of (R2)
The times a and b belong to disjoint sets V(u,v) and V(v,u), so a ≠ b. *At v:* the inputs of (2.9) and (2.10) differ by one signal with time b > a, so they agree up to time a, and (R2) with t = a gives φ_v = α. *At u:* for every t < a the inputs agree up to time t. If τ_u ≤ t for such a t, then (R2) would give τ_u = b > a. So τ_u ≥ a, the signal (a,α) counts at time τ_u, and (R1) gives φ_u ≠ α. Equivariance and measurability are correct; Ω₁ is invariant.

### 4.3 Lemma 3.3 and the other numbers
I computed g in three ways (Markov chain, formula (3.1), direct count of colour sequences). All printed polynomials, factorizations and Bernstein coefficients are correct, also the rounding for (12,6). Sturm chains confirm P > 0 on [0,1]. For k = 3, 4, 5, 6 they also show that (1.2) holds for d ≤ 4, 6, 9, 12, respectively, and fails for the next two degrees.

### 4.4 Theorem 1.5
*Step 1:* the free product structure and (4.1) are correct. *Step 2:* before step i the only known value at the point y_(i−1) belongs to σ_(i−1)^(−1), which is not σ_i. So the next point is uniform on at least n−2m points, also for an involution, where up to 2(i−1)+1 points are excluded. *Step 3:* the bound P(G) ≥ (n+1)^(−k) is correct. The exponents are n for a permutation and n/2 for an involution, and b + a/2 = d/2. The order of the limits (δ → 0, then θ → ∞) is right. *Step 4:* the four values are 1/2, 64/81, 59049/65536 and 4¹⁵/5¹³.

## 5. Computations (`code_audit1/`)

| Program | Result |
|---|---|
| `recompute.py` | all numbers of Sections 1, 3.1–3.3 and 4 (Step 4) in exact arithmetic; everything agrees |
| `prop35.py` | Lemma 3.4 as a polynomial identity; (3.3) for 6 ≤ k ≤ 99; every inequality of the case k ≥ 100 for k = 100,…,130, 200, 400 and all m |
| `step3.py` | (4.3) and both moment bounds of Theorem 1.5, Step 3, for all colour vectors with n ≤ 6; exact |
| `trees.py` | 6000 random finite trees: φ from (2.9), (2.10) is proper and equals the sequential rule of Section 1.4; the messages are the rule with u never coloured; 200,000 random tests of (R1)–(R3) |
| `messages.cpp`, `pool.cpp` | the law (2.6) of the times confirmed. P(Z_n ≠ Z_(n+1)) falls below 0.001 for (4,3), (6,4), (9,5) (n ≤ 240) and to 0.023 at n = 200 for (12,6), with falling ratios, as the proof of Lemma 2.3 predicts; it stays near 0.70 for (5,3) and near 0.53 for (7,4) |
| `sim.cpp` | the rule on random regular graphs: at most 10 conflicts on 10⁶–2·10⁶ vertices for (4,3), (6,4), (9,5), (12,6), longest chain 1091; x(t) and the offspring mean (1−t)g′(x(t)) agree with the simulation |

The program of the paper, `code/check.py`, was run again; the output is identical to `code/check.out`. It does what Section 3.4 says. The last three rows are evidence only; the proofs do not need them.

## 6. Literature

I opened the sources. The following citations are correct in content, numbering and bibliographic data: Lyons–Nazarov, Section 5 (quotation); Thornton, Theorems 1.1, 1.2, 2.18 and Problem 4.1 (quotations; still a preprint); problem list of the American Institute of Mathematics, Problem 1.1 (quotation; the list still states it as open); Kechris–Marks, Problem 6.61 and Theorems 6.46, 6.47; Conley–Marks–Tucker-Drob, Corollary 5.4; Bernshteyn 2019, Theorem 1.1, and 2022, Section 3; Marks, Theorem 1.2; Bowen, Theorem 1.1; Rahman–Virág, Theorem 2.1; Backhausz–Gerencsér–Harangi, inequality (1) and Section 1.1 (with the credits to Bowen, Rahman–Virág and Backhausz–Szegedy); Shi–Wormald I (main result) and II, Theorems 1.1 and 1.3 (with the credit to Molloy and Reed); Gamarnik–Goldberg, Section 3; Aronesty, Section 1.

*Priority.* I searched for exact FIID 3-colourings of T_4 and exact 4-colourings of T_5 and T_6 and found none. A preprint of 2026 on spectral theory of Borel graphs (arXiv:2602.05185) still quotes only the approximate value 3 for F_2; its general lower bound gives 3 for F_3, which is weaker than (1.3). "As far as we know" is the right wording.

## 7. Issues and replacements

### F1. MAJOR (credit, Sections 1.2 and 1.3)
After Theorem 1.2 the paper says that it gives the asymptotically optimal bound "with the full symmetry group Aut(T_d)", and that for the groups Γ this bound is due to Bernshteyn. So the reader must think that the case of Aut(T_d) is new. But Theorem 1.2 of A. Bernshteyn, *Distributed algorithms, the Lovász Local Lemma, and descriptive combinatorics*, Invent. Math. 233 (2023), says: for every ε > 0 and all large d, every Borel graph of maximum degree d without cycles of length at most 4 has μ-measurable chromatic number at most (1+ε)d/log d, for every Borel probability measure μ. Apply this to the quotient of the set of injective labellings by the stabilizer of a vertex in Aut(T_d). This quotient is a standard Borel space with a graph whose components are copies of T_d, and its measurable colourings are exactly the Aut(T_d)-FIID colourings. The same graph is used in the proof of Corollary 3.2 of the paper of Bernshteyn that is already cited as [8]. The explicit condition d−1 ≤ k log k for every d is not in that work and remains a contribution of the paper.

**F1a.** Old (occurs once):

```latex
these bounds give $\chi^{F_n}_{\mathrm{FIID}}(T_{2n})=(2+o(1))\frac n{\log n}$; see \cite[Section~3]{Ber2}.
```

New:

```latex
these bounds give $\chi^{F_n}_{\mathrm{FIID}}(T_{2n})=(2+o(1))\frac n{\log n}$; see \cite[Section~3]{Ber2}. Later Bernshteyn proved that every Borel graph of maximum degree $d$ without cycles of length at most four has, for every Borel probability measure on its vertex set, a proper colouring with $(1+o(1))\frac d{\log d}$ colours outside a null set \cite[Theorem~1.2]{Ber3}. We may apply this to the graph that $T_d$ induces on the quotient of $[0,1]^V$ by the stabilizer of a vertex in $\Aut(T_d)$; compare the proof of \cite[Corollary~3.2]{Ber2}. So $\chif(T_d)=(1+o(1))\frac d{\log d}$ is known.
```

**F1b.** Old (occurs once):

```latex
So Theorem~\ref{t:all} gives the asymptotically optimal upper bound, with the full symmetry group $\Aut(T_d)$. For the groups $\Gamma$ this asymptotic bound is due to Bernshteyn. For small degrees we obtain the following values.
```

New:

```latex
So Theorem~\ref{t:all} contains the asymptotically optimal upper bound of Bernshteyn, with an explicit condition for every $d$. The leading term $k\log k$ is the same as in the theorem of Achlioptas and Molloy on random graphs. For small degrees we obtain the following values.
```

**F1c.** Old (occurs once):

```latex
\bibitem{Bow}
L.~Bowen,
```

New:

```latex
\bibitem{Ber3}
A.~Bernshteyn, \emph{Distributed algorithms, the Lov\'asz Local Lemma, and descriptive combinatorics}, Invent. Math. \textbf{233} (2023), no.~2, 495--542; arXiv:2004.04905.

\bibitem{Bow}
L.~Bowen,
```

### F2. MAJOR (credit, Section 1.2)
D. Achlioptas and M. Molloy, *The analysis of a list-coloring algorithm on a random graph*, FOCS 1997, introduced the algorithm that always colours a vertex with the smallest list of available colours; so forced vertices come first. Their Theorem 2: it succeeds asymptotically almost surely for average degree c ≤ k log k − (3/2)k and every k ≥ 3, and it fails for c ≥ (1+ε)k log k and large k. This is the same leading term as in Theorem 1.2. The paper names only the later work of Achlioptas and Moore, who say themselves that they generalize this algorithm. Thornton writes that he adapts the argument of Achlioptas and Moore; the last sentence below follows him.

**F2a.** Old (occurs once):

```latex
They used a greedy algorithm with forced colours and differential equations; such an algorithm was used before by Achlioptas and Moore \cite{AM} for random graphs of average degree four. Thornton's proof is based on the same algorithm.
```

New:

```latex
They used a greedy algorithm with forced colours and differential equations. Such an algorithm was introduced by Achlioptas and Molloy \cite[Theorem~2]{AMo}. For every $k\ge3$ it finds asymptotically almost surely a proper $k$-colouring of a random graph of average degree $c$ if $c\le k\log k-\frac32k$, and for $\eps>0$ and large $k$ it fails if $c\ge(1+\eps)k\log k$. Achlioptas and Moore \cite{AM} refined it for three colours, and treated random graphs of average degree $4.03$ and random $4$-regular graphs. Thornton's proof is based on their argument.
```

**F2b.** Old (occurs once):

```latex
\bibitem{AM}
D.~Achlioptas and C.~Moore,
```

New:

```latex
\bibitem{AMo}
D.~Achlioptas and M.~Molloy, \emph{The analysis of a list-coloring algorithm on a random graph}, Proceedings of the 38th Annual Symposium on Foundations of Computer Science, IEEE, 1997, 204--212.

\bibitem{AM}
D.~Achlioptas and C.~Moore,
```

*Remark.* The problem sheet N193 has the same two gaps (item "Upper bound" in its Section 2 and the paragraph "Credit"). The sheet was not part of this audit; the two references should be added there as well.

### F3. MINOR (Section 1.1)
The logarithm is never specified, but explicit conditions such as d−1 ≤ k log k depend on its base.

**F3.** Old (occurs once):

```latex
$\E$ for expectation and $[k]$ for $\{1,\dots,k\}$.
```

New:

```latex
$\E$ for expectation and $[k]$ for $\{1,\dots,k\}$; $\log$ is the natural logarithm.
```

### F4. MINOR (Section 1.1)
Problem 6.61 of Kechris and Marks asks for the exact and for the approximate number.

**F4.** Old (occurs once):

```latex
ask for the measurable chromatic number of the shift of $F_n$ for all $n$.
```

New:

```latex
ask for the measurable chromatic number of the shift of $F_n$ for all $n$, and for its approximate version, which is defined in Section~\ref{s:free}.
```

### F5. MINOR (after Corollary 1.4)
Problem 1.2 of the same list asks for the approximate number of the shift of F_2. By Thornton's theorem and the last part of Corollary 1.4 it is 3. This should be said where Problem 1.1 is settled.

**F5.** Old (occurs once):

```latex
due to Thornton \cite[Theorem~2.18]{Th}. The definition
```

New:

```latex
due to Thornton \cite[Theorem~2.18]{Th}; so the number in Problem~1.2 of \cite{AIM} is also $3$. The definition
```

### F6. MINOR (Theorem 1.5)
The integer k is not introduced in the statement.

**F6.** Old (occurs once):

```latex
Let $\Gamma$ act simply transitively on $V$ by automorphisms of $T_d$, $d\ge3$. Suppose that for every
```

New:

```latex
Let $d\ge3$ and $k\ge1$ be integers, and let $\Gamma$ act simply transitively on $V$ by automorphisms of $T_d$. Suppose that for every
```

### F7. MINOR (Section 1.4)
"See (2.2)" is not enough for the mean number (1−t)g′(x(t)). The computation is as follows. Write x = x(t). A vertex v that is forced by one neighbour has d−1 other neighbours. Given that these d−1 neighbours show exactly k−2 colours, one of them is uncoloured with probability x·P(|N_(d−2)(x)| = k−2)/P(|N_(d−1)(x)| = k−2). Given that it is uncoloured, it has U > t and exactly k−2 colours at its own other neighbours with probability (1−t)·P(|N_(d−1)(x)| = k−2)/x. The colour of v is one of its two missing colours with probability 2/k. The product of these three numbers and of d−1 is (1−t)g′(x) by (2.2). The simulation confirms the formula.

**F7.** Old (occurs once):

```latex
is $(1-t)g_{d,k}'(x(t))$; see \eqref{eq:dg}. By
```

New:

```latex
is $(1-t)g_{d,k}'(x(t))$; this follows from \eqref{eq:dg} by a short computation. By
```

### F8. MINOR (Section 1.5, question (4))
Thornton asks a question of the same kind; it should be mentioned.

**F8.** Old (occurs once):

```latex
By \cite{CMT} four colours suffice.
```

New:

```latex
By \cite{CMT} four colours suffice. (Thornton \cite[Problem~4.2]{Th} asks the analogous question for five colours and all $6$-regular treeings.)
```

### F9. MINOR (proof of Proposition 3.5)
For j = 2 the step from (3.4) to z/3 needs the inequality 3/(k−3) ≤ 4/(k−4) for the exponents.

**F9.** Old (occurs once):

```latex
Then \eqref{eq:ratio} gives $\P(J_m=3)\ge\frac z3\P(J_m=2)$ and $\P(J_m=4)\ge\frac z4\P(J_m=3)$. Hence
```

New:

```latex
Since $\frac3{k-3}\le\frac4{k-4}$, \eqref{eq:ratio} gives $\P(J_m=3)\ge\frac z3\P(J_m=2)$ and $\P(J_m=4)\ge\frac z4\P(J_m=3)$. Hence
```

### F10. MINOR (Section 5)
The definitions are given for free actions, but the shifts are free only outside a null set, and for general base spaces this is not mentioned at all. In addition, "this number" follows the definition of the approximate number, but the measurable chromatic number is meant.

**F10a.** Old (occurs once):

```latex
Let $\Gamma\curvearrowright(X,\mu)$ be a free probability measure preserving action. Its \emph{Schreier graph}
```

New:

```latex
Let $\Gamma\curvearrowright(X,\mu)$ be a probability measure preserving action that is free outside a null set. (The Bernoulli shifts below have this property: the labels in $[0,1]^\Gamma$ are almost surely pairwise different, and every element $\gamma\ne e$ of $F_n$ has infinite order.) We remove an invariant null set and suppose that the action is free. Its \emph{Schreier graph}
```

**F10b.** Old (occurs once):

```latex
$(\gamma\omega)_\beta=\omega_{\gamma^{-1}\beta}$, which is free almost everywhere, this number is $\chiG(T_d)$.
```

New:

```latex
$(\gamma\omega)_\beta=\omega_{\gamma^{-1}\beta}$, the measurable chromatic number is $\chiG(T_d)$.
```

## 8. Form

Author line, author entry of the PDF file and the sentence in the Acknowledgments are exactly as prescribed; there is no other mention of tools or persons of the project. Novelty is claimed with "As far as we know". Title and abstract are accurate. No undefined symbol besides F3 and F6, no internal jargon, no layout problem. Not counted as issues: the macros `\R`, `\Z` and `\Var` are defined but not used.

I did not look for better constants and found no stronger statement that would need a separate file.
