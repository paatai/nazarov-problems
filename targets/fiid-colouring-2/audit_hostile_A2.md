Curated by Paata Ivanisvili

# Hostile audit A2 of `targets/fiid-colouring-2/constructor_A2.md` (N193, second report)

Audited file: `constructor_A2.md`, md5 `7fef943e218104ae0764eafb8192bba0` (178 lines). Started 07:20 PT, final version 07:45 PT, 22 December 2026. No `blind_*` file was opened. My programs for Propositions 2 and 3 were written before I read the constructor's code.

## 1. Verdicts

| claim | verdict | novelty |
|---|---|---|
| Theorem 1 (two colour classes with an infinite component if $k\le1+d/2$) | **VALID**, both kinds of invariance | elementary; the second half is a known theorem on invariant forests applied to one pair of colours; the statement for colourings was not found |
| Proposition 2 (no overlap gap for 2 and 3 copies) | **VALID**; verified again with an own interval program; one rounding slip in the constructor's program, without effect (F3) | small computation in a known framework; not found |
| Proposition 3 (density of FIID independent sets, average degree of the rest) | **VALID** | **known in substance, and better bounds are published** (F4) |
| remarks, numerical parts, proposed sheet text | fixes F1, F5, F6, F7 | |

No gap in a proof. The status "obstruction, no further value decided" is right. N193 stays partial.

## 2. Points of attack

### Theorem 1

* *Averaging.* $\sum_{a<b}e_{ab}=d$ (every neighbour of $o$ belongs to exactly one pair), $\sum_{a<b}(p_a+p_b)=k-1$, and $e_{ab}=0$ if $p_a+p_b=0$. So some pair has $p_a+p_b>0$ and $e_{ab}\ge\frac d{k-1}(p_a+p_b)$. Since adjacent colours differ, $e_{ab}=\mathbb E[\deg_F(o);o\in F]$. Correct, also if some colours have probability $0$ and for $k=2$ ($F=T_d$).
* *Mass transport.* $M$ is a measurable, nonnegative function of $\varphi$ and is diagonally invariant. For $\mathrm{Aut}(T_d)$ no theory of unimodular groups is needed: for all $u,v$ there is an automorphism that exchanges $u$ and $v$, so $\mathbb EM(o,v)=\mathbb EM(v,o)$. For $\Gamma$: $\mathbb EM(o,\gamma o)=\mathbb EM(\gamma^{-1}o,o)$, and $\gamma\mapsto\gamma^{-1}o$ is a bijection $\Gamma\to V$, because the action is simply transitive. Both cases are correct.
* *Strict inequality.* $\mathbb E[2-2/|C(o)|;o\in F]<2\mathbb P(o\in F)$, since $\mathbb P(o\in F)>0$ and $|C(o)|<\infty$. So the borderline case $k=1+d/2$, for example $(4,3)$ and $(6,4)$, is included. Correct.
* *Unimodularity is necessary.* For a transitive group that is not unimodular the theorem is false. Let $\Lambda$ be the stabilizer of an end, let $U$ be uniform on $\{0,1,2\}$, and colour a vertex by (level with respect to the end $+\,U$) mod $3$. This is a $\Lambda$-invariant proper $3$-colouring of $T_d$ for every $d$, and every component of two colour classes is a star with $d$ vertices; for $d\ge4$ we have $3\le1+d/2$. So the words "or under a group $\Gamma$ that acts simply transitively" must not be replaced by "a transitive group" (the paper draft uses general transitive groups $\Lambda$ in its definitions).
* *Known results.* See F2. The step "average degree at least $2$ implies infinite components" is, for forests in a graph with a transitive unimodular group, exactly Exercise 8.10 in Lyons and Peres, *Probability on Trees and Networks* (2016). It goes back to Häggström (1997; $\mathrm{Aut}(T_d)$-invariant bond percolation with edge density at least $2/d$) and to Benjamini, Lyons, Peres and Schramm (1999; Theorem 2.4, Remarks 2.7 and 4.3). The direct proof in the text is correct and short, so it can stay.

### Proposition 2

* *Formulas.* The weight and the constraint are invariant under permutations of the colours and of the copies, so $\mu_s$ is uniform inside the types; $H(\nu_s)=\log Z-2\log s\sum\mu_iD_i$ is right. For $s\le e^{-14}$: $Z\ge N_{00}=k(k-1)$, $\mu_i\le q_i$, $-(1-Q)\log(1-Q)\le Q$, and $q_i<1/e$. Correct. At $s=1$ the value is $m$ times the one-copy value $c=\log k+\frac d2\log(1-\frac1k)$, for $s\to0$ it tends to $c$ (checked numerically).
* *Overlap.* $\frac{d}{d\log s}\mathbb E[D(x)]=\frac12\mathrm{Var}(D(x)+D(x'))>0$. So the overlap is strictly decreasing in $s$, and every value in $[\frac1k,1)$ is taken exactly once.
* *Own program* (`entropy_check.py`, ball arithmetic with 120 bits): all pairs of states are listed and the uniformity inside the types is checked; the bound uses the mean value theorem with an enclosure of the derivative $\frac d2|\log s|\,\mathrm{Var}(Y)+(d-1)\mathrm{Cov}(Y,\log\mu_s(x))$, $Y=D(x)+D(x')$, on $e^{-20}\le s\le1$ and an elementary bound for smaller $s$. All twelve cases are verified with 60 to 185 cells. The smallest computed value of the left side is $c$ up to $10^{-5}$, near $s=0$.
* *Rounding.* See F3.
* *Meaning.* The conclusion "this method cannot exclude $k$ colours" is justified in the following sense: for every value of the overlap there is a law that satisfies the inequality. The law of one copy on an edge does not depend on $s$ (uniform on ordered pairs of different colours), so this is also true if the law of one copy is prescribed. The laws $\nu_s$ also satisfy the correlation bound $2\sqrt{d-1}/d$ for coupled copies at distance one (floating point, `density_check.py`, part 3; for $(5,3)$ the ratio tends to the bound $0.8$ as $s\to1$).

### Proposition 3

* $f_d$, $f_d'(0+)=\infty$, $f_d''<0$, $f_d(\frac12)=(1-\frac d2)\log2$: correct. Hence $x\le x_d<\beta_d$. The average degree $d(1-2x)/(1-x)$ follows directly from the law on an edge; it is decreasing. The entropy inequality is quoted correctly (Backhausz, Gerencsér and Harangi, inequality (1); full automorphism group, finitely many states).
* Own check with ball arithmetic: all sixteen numbers are right, and $f_d(\beta_d-2\cdot10^{-5})>0$, so the $\beta_d$ are sharp up to rounding.
* The bound is not the best known one: see F4.

### Numerical statements used on the sheet

* *Breakdown of the second phase* (`rest_degree_sim.cpp`: another first phase, random regular graphs, $N=10^5$ and $10^6$). Three colours: only $O(1)$ conflicts for average degree $\le4.08$, a positive fraction from $4.17$ on. This agrees with "about $4.1$". Four colours: $O(1)$ conflicts up to $6.69$, a positive fraction from $6.79$ on. So the value is about $6.75$, not "about $7$" (F5).
* First row of the table in Section 4: reproduced ($4.5\,\%$, $3.5\,\%$, $4.9\,\%$). The other rows were not checked.
* *Planted model* (`planted_check.cpp`, other program, other estimator for the growth factor). For $(8,4)$, $(9,4)$, $(11,5)$, $(12,5)$, $(13,5)$ and eight values of $t$ the numbers $p,p'$ agree with the table within the statistical error; the growth factors agree where they are largest. (For large $t$ my estimator is too small, because few messages carry most of the influence.) So for $(8,4)$, $(11,5)$, $(12,5)$ no reconstruction is visible, with or without side information; $(9,4)$ is reconstructible at $t=0$; $(13,5)$ is **not** reconstructible at $t=0$, only after $3$ to $6$ percent of the colours are revealed. The Gaussian channel was not tested.

## 3. Required fixes (all minor)

* **F1** (Remark (2) after Theorem 1). (a) Add "with positive probability; almost surely if the law is ergodic, for instance for FIID colourings". (b) Delete the last sentence ("In particular one cannot hope to reach …"). It does not follow, and it is false as it stands: take an FIID proper colouring $\varphi$ and give the vertices of a sparse FIID set the colour of a neighbour. The new colouring has few errors, and exchanging two colours in sets with one vertex gives $\varphi$ back. Correct replacement: "In particular, for these $(d,k)$ there is no invariant proper colouring for which all components of two colour classes (Kempe components) are finite."
* **F2** (Theorem 1, and Section 7 "probably known; we did not find it stated"). Add the sources of the second half: Häggström, Ann. Probab. 25 (1997), 1423–1436; Benjamini, Lyons, Peres and Schramm, Geom. Funct. Anal. 9 (1999), 29–66, Theorem 2.4, Remarks 2.7 and 4.3; Lyons and Peres (2016), Theorem 8.16 and Exercise 8.10. The averaging over pairs of colours is the known proof for finite graphs that an acyclic $k$-colouring of a $d$-regular graph needs $k>1+\frac d2$ (Fertin, Godard and Raspaud, Inform. Process. Lett. 87 (2003), 51–58; I read the statement and a proof in arXiv:2309.11212, Theorem 2 and Corollary 1).
* **F3** (`code_A2/entropy_curve.py`). The function `eta` converts interval end points of 80 bits with `mpf(...)`; the default precision of `mpf` is 53 bits with rounding to nearest. So its results are not enclosures: for 20000 random points the exact value was outside each time, by at most $4.2\cdot10^{-17}$ (`rounding_test.py`). This cannot matter for a margin of at least $0.04$, and with `mp.prec=200` the output is identical. Fix: add `from mpmath import mp; mp.prec=200` at the top.
* **F4** (Proposition 3, Section 3). The number $x_d$ is the classical first moment bound for independent sets in random $d$-regular graphs (Bollobás 1981; for $d=3$ the equation gives his $0.45906$). An FIID independent set can be copied to random regular graphs, so all upper bounds for their independence ratio apply, and better ones are published: McKay (1987), Lelarge and Oulamara (J. Stat. Phys. 173 (2018), 917–940), Harangi (J. Stat. Phys. 190 (2023), no. 3, Paper 60; arXiv:2204.01353, Table 1 and appendix). They give:

  | $d$ | 5 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
  |---|---|---|---|---|---|---|---|---|
  | density of an FIID independent set less than | 0.37918 | 0.33082 | 0.31193 | 0.29552 | 0.28111 | 0.26832 | 0.25686 | 0.24653 |
  | average degree of the rest more than | 1.946 | 3.539 | 4.373 | 5.224 | 6.089 | 6.966 | 7.852 | 8.746 |

  The proposition can stay as a self-contained weaker statement, but the text must say this, and the sheet should use these numbers.
* **F5** (end of Section 3). (a) "about $7$ (four colours)" should be "about $6.8$"; the report's own Section 4 has $0.7$ to $1.5\,\%$ conflicts for $(11,5)$ at the ideal density, that is, at average degree $6.83$. (b) With F4 the case $d=11$ is then in the same situation as $d=8,9$: the rest has average degree more than $6.96$. (c) "no refinement of the first phase can save this approach" is a conclusion from experiments: write "it seems that no refinement …".
* **F6** (proposed sheet text). (a) "one cannot take one colour class … " claims a theorem, but one premise is experimental. (b) The last sentence is wrong for $T_{13}$: without revealed colours the $5$-colourings of $T_{13}$ show no reconstruction. Use the wording in Section 5.
* **F7** (Section 5, "Why this is plausible"). The observation of the spins through Brownian motions and the conjecture are due to Nam, Sly and Zhang (Comm. Math. Phys. 389 (2022), 1009–1046; arXiv:2012.09484), who proved a part of the range for large $d$; the preprint that is quoted builds on them. Its statement is quoted correctly.

## 4. Additions that I offer (mine, one check only)

* **Theorem 1 is sharp.** If $k>1+\frac d2$, then $T_d$ has an $\mathrm{Aut}(T_d)$-invariant proper $k$-colouring for which all components of two colour classes are finite. *Proof.* Let first $k-1\le d<2(k-1)$, $m=k-1$, $j=d-m$. Take $k$ classes with $m$ vertices each. For every vertex choose $j$ of the $m$ other colours, such that in each class every other colour is chosen by exactly $j$ vertices (cyclic scheme). For each pair of classes join the vertices so that a vertex has degree $2$ towards the colours it has chosen and degree $1$ towards the others: one path through all vertices of degree $2$ with one end in each class, and single edges for the remaining vertices of degree $1$; this is possible because $m-j\ge1$. The result is a finite $d$-regular graph $G$ with a proper $k$-colouring for which two classes always induce a union of paths. Choose a uniformly random vertex of $G$ and a uniformly random covering map $T_d\to G$ that takes $o$ to it, and lift the colouring. The law is invariant, and paths lift to paths of the same length. If $k>d+1$, use the colouring for $k=d+1$. $\square$ (Construction checked for all 108 pairs with $3\le d\le20$, $1+\frac d2<k\le d+1$: `theorem1_sharp.py`.) This concerns invariant colourings; for FIID colourings I do not know whether the range is sharp.
* **More than one infinite path.** If $k<1+\frac d2$, then with positive probability some component of the two classes has infinitely many ends and critical probability $p_c<1$. Indeed finite components have average degree less than $2$, so the average degree given that the component of $o$ is infinite is more than $2$; use Benjamini, Lyons, Peres and Schramm, Theorem 7.2 and Proposition 7.1 (Häggström 1997 for $\mathrm{Aut}(T_d)$).
* **On Section 5.** The two degrees where (N) fails only after some colours are revealed, $d=13$ for $q=5$ and $d=17$ for $q=6$, are exactly the numbers $c_{\mathrm{SP}}$ in Table I of Zdeborová and Krząkała (first nontrivial solution at $m=0$); for $q=7,8$ these are $21$ and $26$. This fits the good behaviour at $(20,7)$ and, in my runs, at $(25,8)$ (largest factor about $0.92$).

## 5. What deserves a place, and accepted wording

* **Sheet:** two sentences (Propositions 3 and 2) and, if wanted, the sentence on the uniform colourings. Theorem 1 is not needed there.
* **Paper `fiid-two-phase-colourings`:** the first two sentences below in "Open questions" (1), and Theorem 1 as a short remark with credits. Propositions 2 and 3 should not become numbered results. Statement (A) and its numerics stay in the target folder.

*Sheet N193, paragraph "Still open", after "the exact values for $d\ge14$" (keep the sentence on the asymptotics):*

```latex
For $d=8$ and $d=9$ the rule with two phases seems to be out of reach. By the known upper bounds for the independence ratio of random regular graphs \cite{Har}, every FIID independent set of $T_8$ has density less than $0.312$. So the rest has average degree more than $4.37$ (for $d=9$: more than $5.22$), whatever the first phase is, and in experiments the second phase with three colours breaks down when this average is above about $4.1$. The overlap method with two or three coupled copies does not exclude the smaller value either: for $(d,k)=(5,3)$, $(8,4)$, $(9,4)$, $(11,5)$, $(12,5)$, $(13,5)$ every value of the overlap is compatible with the edge--vertex entropy inequality.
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

## 6. Literature

Opened: Backhausz–Gerencsér–Harangi (arXiv:1706.04937), Harangi (arXiv:2204.01353), Hoppen–Wormald (arXiv:1308.0266, Table 8.1), Zdeborová–Krząkała (arXiv:0704.1269, Table I: quoted correctly), Benjamini–Lyons–Peres–Schramm and Lyons–Peres (authors' versions), Ayre–Coja-Oghlan–Greenhill (arXiv:1812.09691, Table 1). Abstract only: Häggström. Searched on 22 December 2026 (arXiv, Crossref, web): two colour classes with infinite components in invariant colourings, Kempe components on trees, acyclic colourings, overlap methods for colourings of small degree. No source states Theorem 1 for invariant colourings or Proposition 2 for these pairs. The known densities in Section 3 are right: $0.2880$ for $d=8$ is still the best proved value (Wormald 1995). No text of an older copy of this repository appeared in the searches.

## 7. Files

`code_audit_A2/`: `entropy_check.py`, `entropy_check.out` (Proposition 2); `rounding_test.py`, `rounding_test.out` (F3); `density_check.py`, `density_check.out` (Proposition 3, F4); `theorem1_sharp.py`, `theorem1_sharp.out` (Section 4, necessity of unimodularity); `rest_degree_sim.cpp`, `rest_degree_sim.out`; `planted_check.cpp`, `planted_check.out`.
