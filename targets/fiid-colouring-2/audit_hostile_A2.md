Curated by Paata Ivanisvili

# Hostile audit A2 of `targets/fiid-colouring-2/constructor_A2.md` (N193, second report)

Audited file: `constructor_A2.md`, md5 `7fef943e218104ae0764eafb8192bba0` (178 lines). Started 07:20 PT, final version 08:10 PT, 22 December 2026. No `blind_*` file was opened. My programs for Propositions 2 and 3 were written before I read the constructor's code.

## 1. Verdicts

| claim | verdict | novelty |
|---|---|---|
| Theorem 1 (two colour classes with an infinite component if $k\le1+d/2$) | **VALID**, both kinds of invariance | elementary; the second half is a known theorem on invariant forests, applied to one pair of colours; not found for colourings |
| Proposition 2 (no overlap gap for 2 and 3 copies) | **VALID**; verified again with an own interval program; one rounding slip in the constructor's program, without effect (F3) | small computation in a known framework; not found |
| Proposition 3 (density of FIID independent sets, average degree of the rest) | **VALID** | **known in substance; better bounds are published** (F4) |
| "Status: obstruction"; "the failure for $(8,4)$ and $(11,5)$ is not a matter of fine tuning" (Section 4); "no refinement of the first phase can save this approach" (Section 3) | **NOT CONFIRMED; for $(11,5)$ contradicted by my experiments** (Section 2, F5) | |
| proposed sheet text | not acceptable as written (F6); replacement in Section 6 | |

The three proved statements have no gap. N193 stays partial. Nothing in Section 2 is proved.

## 2. The main point: a better choice of the colour changes the numerical picture

*The rule.* The report tries a least-damage colour only in one phase and with the vertices ordered by the damage itself (Section 4, row 6: $3.5$–$5.4\,\%$, $2.3$–$3.5\,\%$, $5.4$–$5.6\,\%$ conflicts); for two phases it mentions no such choice. I tried another order (**least damage** in what follows): the next vertex is one with the smallest number of free colours and, among these, with the most uncoloured neighbours; it takes the free colour that is free at the **smallest number of its uncoloured neighbours** (ties at random); vertices with one free colour are coloured at once. The rule treats all colours alike.

*One phase, no special colour class.* Two independent tests: simulation on random $d$-regular graphs with $N=10^6$ (`least_damage.cpp`; the final colouring is checked edge by edge), and the deterministic equations for the densities of the types (number of free colours, number of uncoloured neighbours) (`least_damage_ode.cpp`, floating point; the rule works if the branching number of the forced chains stays below $1$ until the uncoloured components are finite).

| $(d,k)$ | conflicts, $N=10^6$ | longest forced chain | largest branching number |
|---|---|---|---|
| $(7,4)$ | 0 | 367 | 0.869 |
| $(10,5)$ | 0 | 66 | 0.665 |
| $(14,6)$ | 0 | 368 | 0.855 |
| $(17,7)$ | 0 | 38 | 0.576 |
| $(18,7)$ | 0 | 1012 | 0.927 |
| $(21,8)$ | 0 | 42 | 0.641 |
| $(5,3)$, $(8,4)$, $(11,5)$, $(15,6)$, $(19,7)$ | 4.5, 2.8, 0.8, 1.3, 1.1 % | positive fraction | reaches 1 too early |

In the equations the colours are compared only if at most $3$ are free (for $(10,5)$, $(17,7)$, $(21,8)$) or at most $4$ (for the others); otherwise the colour is random. For $(7,4)$ and $(10,5)$ it is even enough to compare them when exactly two are free (branching numbers $0.877$ and $0.735$). *Controls:* with random free colours both programs reproduce the proved range $(4,3)$, $(6,4)$, $(9,5)$, $(13,6)$ and the proved failure for $(5,3)$, $(7,4)$, $(10,5)$, $(14,6)$. The formula for the least-damage step with two free colours was compared with an enumeration in exact arithmetic (four cases).

*Two phases, $(11,5)$.* Phase 1: independent set, smallest number of available neighbours first, and among 16 random candidates the one whose neighbours have the most available neighbours (density $0.250$; average degree of the rest $7.33$). Phase 2: least damage with four colours. Result: $0$ to $3$ conflicts for $N=10^6$ (6 runs, longest chains $732$ to $1892$), $1$ conflict for $N=3\cdot10^6$ (longest chain $1604$). So the number of conflicts does not grow with $N$, as it must be for a rule that works on the tree. For comparison: $(13,6)$ with random free colours, which is proved to work, has $9$ conflicts and a chain of length $6137$ for $N=10^6$. With two candidates in phase 1 (density $0.247$) the rule still works, with one candidate (density $0.2445$) it is at the border. With random free colours in phase 2 there are $0.23\,\%$ conflicts after the same phase 1.

*No contradiction with Theorem C* of `targets/fiid-three-colouring/audit_extension_B.md`: it assumes random free colours and says that it does not cover "colour choices that depend on the neighbours of the activated vertex".

*Why a proof seems possible for one phase.* Proposition 7 of `targets/fiid-three-colouring/constructor_A.md` uses that, given that both ends of an edge are uncoloured, the two sides are independent, and that the lists are uniformly random given their size. Least damage keeps this: if $v,w$ are adjacent and both stay uncoloured, a neighbour $z\ne v$ of $w$ looks at the list of $w$, which depends on the side of $w$ only; and the rule commutes with permutations of the colours. Only the first-order expansion (Lemma 6) changes: the expected number of neighbours with $l$ free colours that lose the colour is no longer $a\,e_l\,l/k$ but
$$A(l)=a\,e_l\sum_t\binom ct\binom{k-c}{l-t}\binom kl^{-1}R_t,$$
where $(a,c)$ is the type of the chosen vertex, $e_l$ is the law of the list size at a uniformly random uncoloured neighbour, and $R_t$ is the probability that the chosen colour lies in a given set of $t$ of the $c$ free colours if one neighbour has exactly these free. The system becomes nonlinear (rational, denominators $S$ and $h$), with fewer than $100$ types for $d\le18$. So one needs a validated integration in place of the linear certificate. This is a sketch, one check only.

*What it would give.* From one phase: $\chi_{\mathrm{IID}}(T_{14})\le6$ (sheet: $\le7$), $\chi_{\mathrm{IID}}(T_{17}),\chi_{\mathrm{IID}}(T_{18})\le7$ (sheet: $\le8$), $\chi_{\mathrm{IID}}(T_{21})\le8$ (sheet: $\le10$), and a much simpler proof of $\chi_{\mathrm{IID}}(T_7)=4$ and $\chi_{\mathrm{IID}}(T_{10})=5$, without the $390$ classes of `constructor_A.md`. From two phases: $\chi_{\mathrm{IID}}(T_{11})=5$; this is harder, since the rest after phase 1 has many classes of edges. For $(8,4)$ and $(12,5)$ the rule fails clearly ($1.0\,\%$ and $2.3\,\%$ conflicts with two phases); $(15,6)$ is closer ($0.12\,\%$).

## 3. Points of attack

### Theorem 1

* *Averaging.* $\sum_{a<b}e_{ab}=d$, $\sum_{a<b}(p_a+p_b)=k-1$, and $e_{ab}=0$ if $p_a+p_b=0$. So some pair has $p_a+p_b>0$ and $e_{ab}\ge\frac d{k-1}(p_a+p_b)$; and $e_{ab}=\mathbb E[\deg_F(o);o\in F]$, since adjacent colours differ. Correct, also if some colours have probability $0$ and for $k=2$.
* *Mass transport.* $M$ is measurable, nonnegative and diagonally invariant. For $\mathrm{Aut}(T_d)$: for all $u,v$ some automorphism exchanges $u$ and $v$, so $\mathbb EM(o,v)=\mathbb EM(v,o)$ directly. For $\Gamma$: $\mathbb EM(o,\gamma o)=\mathbb EM(\gamma^{-1}o,o)$, and $\gamma\mapsto\gamma^{-1}o$ is a bijection $\Gamma\to V$. Both correct.
* *Strict inequality.* It needs $\mathbb P(o\in F)>0$ and $|C(o)|<\infty$; both hold. So the case $k=1+d/2$, for example $(4,3)$ and $(6,4)$, is included.
* *Unimodularity is necessary.* For the stabilizer $\Lambda$ of an end the theorem is false: colour a vertex by (level with respect to the end $+\,U$) mod $3$, $U$ uniform. This is a $\Lambda$-invariant proper $3$-colouring of $T_d$, and every component of two colour classes is a star with $d$ vertices; for $d\ge4$ we have $3\le1+d/2$. So "or under a group $\Gamma$ that acts simply transitively" must not become "a transitive group" (the paper draft uses general transitive groups $\Lambda$).

### Proposition 2

* *Formulas:* correct (uniformity inside the types; $H(\nu_s)$; the bounds for $s\le e^{-14}$). At $s=1$ the value is $m$ times the one-copy value $c=\log k+\frac d2\log(1-\frac1k)$; for $s\to0$ it tends to $c$. The overlap is strictly decreasing in $s$, because $\frac d{d\log s}\mathbb ED(x)=\frac12\mathrm{Var}(D(x)+D(x'))>0$.
* *Own program* (`entropy_check.py`, ball arithmetic with 120 bits): list of all pairs of states; mean value theorem with an enclosure of the derivative $\frac d2|\log s|\mathrm{Var}(Y)+(d-1)\mathrm{Cov}(Y,\log\mu_s(x))$, $Y=D(x)+D(x')$, for $e^{-20}\le s\le1$; elementary bound for smaller $s$. All twelve cases are verified (60 to 185 cells). The smallest computed value is $c$, near $s=0$.
* *Meaning.* "This method cannot exclude $k$ colours" is justified in this sense: every value of the overlap is compatible with the inequality. The law of one copy on an edge does not depend on $s$ (uniform on ordered pairs of different colours). The laws $\nu_s$ also satisfy the correlation bound $2\sqrt{d-1}/d$ for coupled copies (floating point, `density_check.py`).

### Proposition 3

* Concavity, $f_d(\frac12)=(1-\frac d2)\log2$, the root and the average degree $d(1-2x)/(1-x)$: correct. The entropy inequality is quoted correctly (Backhausz, Gerencsér and Harangi, inequality (1)). Own ball arithmetic: all sixteen numbers are right, and $f_d(\beta_d-2\cdot10^{-5})>0$.

### Other numerical statements

* *Planted model* (`planted_check.cpp`, other estimator for the growth factor): for $(8,4)$, $(9,4)$, $(11,5)$, $(12,5)$, $(13,5)$ and eight values of $t$ the table is confirmed within the statistical error; the growth factors agree near their maxima (for large $t$ my estimator is too small). $(9,4)$ is reconstructible at $t=0$; $(13,5)$ is **not**, it becomes so after $3$ to $6$ percent of the colours are revealed. The Gaussian channel was not tested.
* First row of the table in Section 4: reproduced. The other rows were not checked.

## 4. Required fixes

* **F1** (Remark (2) after Theorem 1). (a) Add "with positive probability; almost surely if the law is ergodic, for instance for FIID colourings". (b) Delete the last sentence ("In particular one cannot hope to reach …"). It does not follow, and it is false as it stands: give the vertices of a sparse FIID set the colour of a neighbour; the new colouring has few errors, and exchanging two colours in sets with one vertex restores the old one. Correct replacement: "In particular, for these $(d,k)$ there is no invariant proper colouring for which all components of two colour classes are finite."
* **F2** (credit for Theorem 1). The second half: Häggström, Ann. Probab. 25 (1997), 1423–1436; Benjamini, Lyons, Peres and Schramm, Geom. Funct. Anal. 9 (1999), 29–66, Theorem 2.4, Remarks 2.7 and 4.3; Lyons and Peres, *Probability on Trees and Networks* (2016), Theorem 8.16 and Exercise 8.10 (numbers of the authors' online version). The averaging over pairs is the known proof that an acyclic $k$-colouring of a finite $d$-regular graph needs $k>1+\frac d2$ (Fertin, Godard and Raspaud, Inform. Process. Lett. 87 (2003), 51–58; read in arXiv:2309.11212, Theorem 2 and Corollary 1).
* **F3** (`code_A2/entropy_curve.py`). `eta` converts interval end points of 80 bits with `mpf(...)`, which rounds to nearest with 53 bits. So its results are not enclosures: at 20000 random points the exact value was outside each time, by at most $4.2\cdot10^{-17}$ (`rounding_test.py`). This cannot matter for a margin of at least $0.04$; with `mp.prec=200` the output is identical. Fix: `from mpmath import mp; mp.prec=200`.
* **F4** (Proposition 3 and Section 3). $x_d$ is the classical first moment bound for random $d$-regular graphs (Bollobás 1981; for $d=3$ the equation gives his $0.45906$). An FIID independent set can be copied to random regular graphs, so all upper bounds for their independence ratio apply. Better ones: McKay (1987), Lelarge and Oulamara (J. Stat. Phys. 173 (2018), 917–940), Harangi (J. Stat. Phys. 190 (2023), no. 3, Paper 60; arXiv:2204.01353, Table 1 and appendix). They give:

  | $d$ | 5 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
  |---|---|---|---|---|---|---|---|---|
  | density less than | 0.37918 | 0.33082 | 0.31193 | 0.29552 | 0.28111 | 0.26832 | 0.25686 | 0.24653 |
  | average degree of the rest more than | 1.946 | 3.539 | 4.373 | 5.224 | 6.089 | 6.966 | 7.852 | 8.746 |

* **F5** (status line, end of Section 3, text after the table in Section 4). The breakdown at average degree "about $4.1$" and "about $7$" depends on the choice of the colour. My runs: $4.1$ and $6.75$ with random free colours, about $4.4$ and $7.4$ with least damage. So (a) "not a matter of fine tuning" must be deleted for $(11,5)$ (Section 2); (b) "no refinement of the first phase can save this approach" is supported only for $d=9$ (average degree more than $5.22$); for $d=8$ the bound $4.37$ is about at the breakdown value, although the densest independent sets in my simulations (density $0.2945$) give only $4.66$; (c) the status should be "no further value decided; for $d=11$ experiments with another colour choice succeed".
* **F6** (proposed sheet text). (a) "one cannot take one colour class …" claims a theorem from experiments and conflicts with F5. (b) The last sentence is wrong for $T_{13}$ without revealed colours. Use Section 6.
* **F7** (Section 5, "Why this is plausible"). The observation of the spins through Brownian motions and the conjecture are due to Nam, Sly and Zhang (Comm. Math. Phys. 389 (2022), 1009–1046; arXiv:2012.09484). The statement of the quoted preprint is reproduced correctly.
* **F8** (sheet N193, paragraph "Limits of the methods"; not part of the audited file). "If all colours are treated alike, the greedy method with forced colours gives $k$-colourings of $T_d$ exactly for …" is too strong: Theorem C needs that a chosen vertex takes a uniformly random free colour. Least damage treats all colours alike and is not covered. Also "In numerical experiments it fails for … $(14,6)$" depends on phase 1: with the denser independent set of Section 2 (density $0.219$) and random free colours in phase 2 there was no conflict for $N=10^6$ (one run). Add "with the first phase described above".

## 5. Additions that I offer (mine, one check only)

* **Theorem 1 is sharp.** If $k>1+\frac d2$, then $T_d$ has an $\mathrm{Aut}(T_d)$-invariant proper $k$-colouring for which all components of two colour classes are finite. *Proof.* Let first $k-1\le d<2(k-1)$, $m=k-1$, $j=d-m$. Take $k$ classes of $m$ vertices. Every vertex chooses $j$ of the $m$ other colours, such that in each class every other colour is chosen by exactly $j$ vertices (cyclic scheme). For each pair of classes join the vertices so that a vertex has degree $2$ towards the colours it has chosen and degree $1$ towards the others: one path through all vertices of degree $2$ with one end in each class, and single edges for the other vertices; this is possible because $m-j\ge1$. This gives a finite $d$-regular graph $G$ with a proper $k$-colouring for which two classes always induce a union of paths. Lift it to $T_d$ by a uniformly random covering map onto the component of a uniformly random vertex, which is the image of $o$. The law is invariant, and paths lift to paths of the same length. If $k>d+1$, use the colouring for $k=d+1$. $\square$ (Checked for all 108 pairs with $3\le d\le20$, $1+\frac d2<k\le d+1$: `theorem1_sharp.py`.) For FIID colourings the question is open to me.
* **More than one infinite path.** If $k<1+\frac d2$, then with positive probability some component of the two classes has infinitely many ends and critical probability less than $1$ (Benjamini, Lyons, Peres and Schramm, Theorem 7.2 and Proposition 7.1: the average degree in infinite components is more than $2$).
* **On Section 5.** The degrees where (N) fails only after some colours are revealed, $13$ for $q=5$ and $17$ for $q=6$, are the numbers $c_{\mathrm{SP}}$ in Table I of Zdeborová and Krząkała; for $q=7,8$ these are $21$ and $26$. This fits $(20,7)$ and, in my runs, $(25,8)$ (largest factor about $0.92$).

## 6. What deserves a place, and accepted wording

* **Sheet:** the correction F8, and two sentences (Propositions 2 and 3). Theorem 1 is not needed there.
* **Paper `fiid-two-phase-colourings`:** Theorem 1 as a short remark with credits. Not Propositions 2 and 3 as numbered results.
* **Before the paper goes on:** decide whether the one-phase rule of Section 2 is worked out first. If it can be proved, it contains the main theorem of the draft ($d=7$ and $d=10$) with a shorter proof and more degrees.

*Sheet, "Limits of the methods", first sentence:*

```latex
If every chosen vertex takes a uniformly random free colour, the greedy method with forced colours gives $k$-colourings of $T_d$ exactly for $d\le4,6,9,13$ if $k=3,4,5,6$.
```

*Sheet, "Still open", to be added (keep the present text):*

```latex
The overlap method with two or three coupled copies does not exclude the smaller value in these cases: for $(d,k)=(5,3)$, $(8,4)$, $(9,4)$, $(11,5)$, $(12,5)$, $(13,5)$ every value of the overlap is compatible with the edge--vertex entropy inequality. For $d=9$ a dense first colour class does not help either. By the known upper bounds for the independence ratio of random regular graphs \cite{Har}, every FIID independent set of $T_9$ has density less than $0.2956$, so the rest has average degree more than $5.22$, and in experiments greedy rules with three colours fail when this average is above about $4.4$.
```

*Optional (numerical, a possible route):*

```latex
A possible route to $\chi_{\mathrm{IID}}(T_8)=4$ and $\chi_{\mathrm{IID}}(T_{11})=\chi_{\mathrm{IID}}(T_{12})=5$ would be a proof that the uniform proper colourings of these trees with $4$ and $5$ colours are factors of i.i.d. In numerical experiments these colourings cannot be reconstructed from far away, even if in addition a random set of colours is revealed. For $4$ colours on $T_9$ they can, and for $5$ colours on $T_{13}$ they can as soon as a few percent of the colours are revealed.
```

*Paper, remark (Theorem 1):*

```latex
\begin{remark}
Let $k\le1+\frac d2$, and let $\ph$ be a random proper $k$-colouring of $T_d$ whose law is invariant under $\Aut(T_d)$ or under $\Gamma$. Then there are two colours such that the subgraph induced by the vertices with these colours has an infinite component with positive probability (almost surely, if $\ph$ is an FIID colouring). In fact, every neighbour of a vertex $o$ belongs to exactly one pair of colours together with $o$. So the mean numbers of these neighbours have the sum $d$ over all pairs of colours, and the probabilities that $o$ has a colour of the pair have the sum $k-1$. Hence for some pair the mean degree of $o$ in the induced subgraph, given that $o$ belongs to it, is at least $\frac d{k-1}\ge2$. If all components were finite, this mean degree would be less than $2$ by the mass transport principle; see \cite[Exercise~8.10]{LP} and \cite{Hag,BLPS}. The same count shows that an acyclic $k$-colouring of a finite $d$-regular graph needs $k>1+\frac d2$ \cite{FGR}.
\end{remark}
```

*Bibliography.* Har: V. Harangi, *Improved replica bounds for the independence ratio of random regular graphs*, J. Stat. Phys. 190 (2023), no. 3, Paper 60; arXiv:2204.01353. LP: R. Lyons, Y. Peres, *Probability on Trees and Networks*, Cambridge University Press, 2016. Hag: O. Häggström, *Infinite clusters in dependent automorphism invariant percolation on trees*, Ann. Probab. 25 (1997), no. 3, 1423–1436. BLPS: I. Benjamini, R. Lyons, Y. Peres, O. Schramm, *Group-invariant percolation on graphs*, Geom. Funct. Anal. 9 (1999), no. 1, 29–66. FGR: G. Fertin, E. Godard, A. Raspaud, *Acyclic and k-distance coloring of the grid*, Inform. Process. Lett. 87 (2003), no. 1, 51–58.

## 7. Literature

Opened: Backhausz–Gerencsér–Harangi (arXiv:1706.04937), Harangi (arXiv:2204.01353), Hoppen–Wormald (arXiv:1308.0266, Table 8.1), Zdeborová–Krząkała (arXiv:0704.1269, Table I: quoted correctly), Benjamini–Lyons–Peres–Schramm and Lyons–Peres (authors' versions), Ayre–Coja-Oghlan–Greenhill (arXiv:1812.09691, Table 1). Abstract only: Häggström. Searched on 22 December 2026 (arXiv, Crossref, web): two colour classes with infinite components in invariant colourings, Kempe components on trees, acyclic colourings, overlap methods for colourings of small degree. No source states Theorem 1 for invariant colourings or Proposition 2 for these pairs. Rules that choose the vertex with the fewest free colours and the least constraining colour are common heuristics; I did not search for an analysis of the least-damage choice on regular graphs. The best proved density for $d=8$ is still $0.2880$ (Wormald 1995). No text of an older copy of this repository appeared in the searches.

## 8. Files

`code_audit_A2/`, programs with outputs of the same name: `entropy_check.py` (Proposition 2), `rounding_test.py` (F3), `density_check.py` (Proposition 3, F4), `theorem1_sharp.py` (Section 5, and necessity of unimodularity), `least_damage.cpp` and `least_damage_ode.cpp` (Section 2), `rest_degree_sim.cpp` (F5, random free colours), `planted_check.cpp`.
