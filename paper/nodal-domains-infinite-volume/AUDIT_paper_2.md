Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (no fatal issue, no major issue; 5 minor, 5 cosmetic; all fixes are local changes of the text; no proof changes).
Paper: `paper/nodal-domains-infinite-volume/main.tex`, md5 04cfc7fefdf6b0af82b340e45736a625, 11 pages. Time: Tuesday 29 December 2026, 22:04 PT. Second paper auditor; the report of the other auditor was not opened.

## 1. Statements

| Statement | Verdict | What was recomputed |
|---|---|---|
| Lemma 2.1 | VALID | transform of μ is 1 at 0 and ≤ −1 on ∂D |
| Lemma 2.2 | VALID | covariance, density of ρ_1, M(r), support property |
| Facts (i), (ii), Lemma 2.3 | VALID | (i) from unicoherence of the sphere; the case ∂V = {∞} is treated |
| Lemma 3.1, (3.2), (3.3), part (a) | VALID | EA(0) ≤ 2mγ, (2m+2)√γ = ε, slab |
| Lemmas 3.2, 3.3, end of the proof, Theorem 1.1 | VALID | 1/16+1/16+2/16 = 1/4; both volumes; p_j does not depend on the L_j |
| Remark 3.4 | VALID | |
| Lemma 4.1 | VALID | |
| Lemma 4.2, Remark 4.3 | VALID | the law is isotropic, so the reflections are available; NDB, Theorem 4 has exactly these hypotheses |
| **Lemma 5.1** | VALID | see Section 2 below |
| Lemmas 5.2, 5.3 | VALID | π ≤ τ; 4τ/(1−8τ) = 1/10 at τ = 1/48; indices i ≥ −1, ι ∈ {0,−1} |
| Lemma 5.4 | VALID | order: first K, then n_0; n_0 = 1181 is enough |
| Lemma 6.1, Theorem 1.2 | VALID | order of the choices, see Section 2 |
| Consequences after Theorem 1.2 (ω = √g; diagonal argument) | VALID | |
| Lemma 7.1, Theorem 1.3, Remark 7.2 | VALID | erratum of DRRV read (first pages): it repairs Proposition 1.12, Theorem 1.1 stands |
| **Proposition 1.4** | VALID | see Section 2; second reader: yes |
| Text of Section 8 on GKR and on Theorems 2.2, 3.4 of Alexander | VALID WITH FIX | issue 3 (credit, lattice) |
| Section 1.4 | VALID WITH FIX | issues 2, 4, 5, 7, 10 |
| Abstract | VALID WITH FIX | issue 1 |
| Quotation of Nazarov–Sodin, conditions (ρ1)–(ρ4) | VALID | verbatim |

## 2. The seven points of STATUS.md

1. **K does not depend on n: true.** π_1(K) and π_2(K) are free of n (stationarity and scaling). K is fixed by π_1(K) ≤ 48^{-49}, 9π_2(K) ≤ ½·48^{-49}. Then the chain term is at most (n+2)²8^M16^{-M} ≤ (n+2)²2^{-n/4}, and n_0 is an absolute number.
2. **Independence with D = 4: true.** All squares used in (i) and (ii) lie in the closed nr-neighbourhood of Q (for (ii): Mr ≤ nr). For index distance ≥ 4 the neighbourhoods have distance ≥ 3nr − 2nr = nr. N has range r ≤ nr, the other field has range nr, and the two fields are independent.
3. **Case 2: true.** A bad large square within nr/4 of x ∈ Q is Q or touches Q. Otherwise the closure of the component of x in S' ∩ {|y−x| < nr/4} reaches distance nr/4, its cover by bad small squares is connected, and a chain of m squares covers at most mr; so m ≥ n/4, and the first M squares start at a square that meets Q. A random test (`check_two_scale_claim.py`, n = 2,…,16; 26238 large squares) found no exception.
4. **Order in Section 6: correct.** ℓ_0,…,ℓ_{j−1} determine K_{j+1}, n_{j+1}, p_{j+1}; then T_j; then R_j (needs ℓ_{j−1} ≥ n_jℓ_{j−2}, arranged one step before); then ℓ_j. T_j → ∞. Nothing is circular.
5. **Lemma 4.2: correct.** An independent proof is given in Section 4, item 1.
6. **Proposition 1.4: true; Theorem 2.2 of Alexander is false as printed.** I read his Sections 1–3 in the journal text. Definitions there: "Throughout, ψ is a continuous stationary random field on R²"; FKG property for all finite families; bounded level lines "with probability 1 … for every a"; (2.1) for each fixed a; "ergodic in each coordinate if it is ergodic with respect to horizontal and vertical translation separately". No reflection or other symmetry is assumed anywhere. ψ has all these properties: covariance > 0 (Pitt); it tends to 0 along both axes; variances 5/4, 5/2, 1/4 with zero covariances; and it has unbounded lines at every level. The proof of Theorem 2.2 (p. 1665) refers to GKR, whose hypothesis (1) contains both axis reflections. With the reflections added I followed the rest of his proof (all levels at once, critical level) and see no gap.
7. **Credits:** issues 2, 3, 4.

## 3. Issues

All replacements were tested together in a copy of main.tex outside the shared folder: it compiles without warnings (12 pages), and I looked at its pages 3 and 11 (issues 2–7 and 10).

### Issue 1 (minor). Abstract, line 41
The sentence is false as a statement about all such fields and contradicts Section 1.4: for example, for k(x) = (b−|x|²)exp(−|x|²/2), b > 2, all nodal domains are bounded (NDB, Theorem 4 and Corollary 5(iii)). On the other hand the question is also open for some fields with k ≥ 0 (open problem (4)).
Replace
```latex
For planar fields whose covariance tends to $0$ and changes sign, such as the random plane wave, the question remains open.
```
by
```latex
For planar fields whose covariance tends to $0$ the question remains open in general, and in particular for the random plane wave.
```

### Issue 2 (minor, credit). Section 1.4, line 110
The sheet mentions Beliaev's remark at this place, the paper does not. I compared it with his Section 4.3: "Some symmetry is also clearly necessary, without it there are obvious counterexamples." The sentence on atoms is optional; Kurlberg and Wigman, Section 2.3: "there are no compact domains at all".
Replace
```latex
We know of no earlier example of a planar field with $(\rho1)$--$(\rho4)$ for which $\vol(G_0)$ is infinite with positive probability.
```
by
```latex
Beliaev \cite[\S4.3]{Bel} remarks, without details, that there are ``obvious counterexamples'' to the similarity of planar nodal domains with critical percolation clusters if no symmetry is assumed. If $\rho$ has atoms, which $(\rho2)$ excludes, unbounded nodal domains are known: if $\rho$ consists of four equal atoms at $\pm e_1$ and $\pm e_2$, then almost surely all nodal domains are unbounded \cite[\S2.3]{KW}. We know of no earlier example of a planar field with $(\rho1)$--$(\rho4)$ for which $\vol(G_0)$ is infinite with positive probability.
```

### Issue 3 (minor, credit and precision). Section 8, line 442
The sentence follows the description of the lattice theorem of GKR, but the two examples are continuous fields. And one half of it is in GKR, p. 1148: "the question arises as to whether the set of given conditions is minimal … it is not hard to see that the separate ergodicity is a necessary part of the set of conditions, as the ergodicity under the whole group is not sufficient." The other half is new, as far as I know, and answers their question for the reflections; the lattice example is immediate and should be stated. (Proof checked: the lattice points with t_1−t_2 ∈ {hj, h(j+1)} form a nearest-neighbour staircase; the event has positive probability, and the sequence in j is mixing; FKG and ergodicity in each coordinate are inherited from ψ.)
Replace
```latex
Both hypotheses are needed, and for the same pair of axes. The law of $F_0$ is invariant under the reflections in the coordinate axes, but $F_0$ is not ergodic under the translations in the direction of $y$. The field $\psi$ is ergodic in each coordinate, but its law is not invariant under the reflections in the coordinate axes.
```
by
```latex
Both hypotheses are needed, and for the same pair of axes. The law of $F_0$ is invariant under the reflections in the coordinate axes, but $F_0$ is not ergodic under the translations in the direction of $y$. That ergodicity under the group of all translations is not sufficient was already remarked in \cite[p.~1148]{GKR}. The field $\psi$ is ergodic in each coordinate, but its law is not invariant under the reflections in the coordinate axes. It also gives an example on the lattice. Let $h>0$, and call a point of $h\Z^2$ occupied if $\psi>0$ there. This site percolation has all properties that are assumed in \cite{GKR}, except the invariance under the two reflections. Almost surely there are infinitely many $j\in\Z$ such that $F_0(s,\cdot)>0$ on $\R$ for $s=hj/\sqrt2$ and for $s=h(j+1)/\sqrt2$, and infinitely many $j\in\Z$ such that $F_0(s,\cdot)<0$ on $\R$ for these two values of $s$. The points of $h\Z^2$ on the two corresponding lines form an infinite staircase. So there are infinitely many infinite occupied clusters, which are separated by infinite vacant ones. The authors of \cite{GKR} ask whether their set of conditions is minimal; the example shows that the reflections cannot be omitted.
```

### Issue 4 (minor, literature). Section 1.4, open problem (1), line 116
The main known result on this problem and the standard conjecture are not cited (Muirhead, Rivera, Vanneuville, Ann. Probab. 2023; the companion paper cites them). Their Question 1.12 contains "What about if the assumption κ(x) → 0 is weakened to ergodicity?" The field of Theorem 1.1 (m = 2) gives a partial answer. (Proof checked: P{ξ_0(0) − A(0) > n} > 0 and P{ξ_0(0) + A(0) < −n} > 0 for every n, all coefficient processes together are mixing in s; so almost surely lines with F > n and lines with F < −n alternate infinitely often.)
Replace
```latex
This is open even for the random plane wave ($\rho$ uniform on a circle).
```
by
```latex
This is open even for the random plane wave ($\rho$ uniform on a circle). For $C^3$ fields with the symmetries of the square and with a condition of non-degeneracy, Muirhead, Rivera and Vanneuville proved that all components of $\{F=a\}$, $a\ne0$, are bounded \cite[Theorem~1.3]{MRV}, and they conjectured the same for $a=0$ \cite[Conjecture~1.11]{MRV}. They also asked whether $\{F\ge-\ell\}$ has a unique unbounded component for every $\ell>0$ if the symmetry is not assumed, or if the condition $k(x)\to0$ is weakened to ergodicity \cite[Question~1.12]{MRV}. If both changes are made, the answer is no: the field of Theorem~\ref{thm:main} with $m=2$ is ergodic, and by the argument of Section~\ref{sec:alex} almost surely $\{F\ge-\ell\}$ has infinitely many unbounded components for every $\ell\in\R$.
```

### Issue 5 (minor, precision). Section 1.4, line 112
Muirhead and Vanneuville assume the decay for the kernel q and its first derivatives (their Assumption 1.5), not for k. For q ≥ 0 this is almost the same, in general it is not. The sheet has the correct form.
Replace
```latex
who need only a decay of order $|x|^{-\beta}$ with $\beta>2$.
```
by
```latex
who write $F=q*W$ with a white noise $W$ and need only that $q$ and $\nabla q$ are $O(|x|^{-\beta})$ with some $\beta>2$.
```

### Issue 6 (cosmetic). Section 1.4, line 112
The theorem is stated for bond percolation on ℤ²; that the proof applies to level sets of fields is Comment 1 after the theorem.
Replace
```latex
By a theorem of K\"ohler-Schindler and Tassion \cite{KST} the
```
by
```latex
By a theorem of K\"ohler-Schindler and Tassion \cite[Theorem~1 and Comment~1]{KST} the
```

### Issue 7 (cosmetic). Section 1.4, line 110
Two hypotheses of Alexander's Theorem 3.4 (C¹ paths, k(0) > 0) are missing here.
Replace
```latex
If $k\ge0$ and $k(x)\to0$ as $|x|\to\infty$, and if the law is invariant under the reflections in two orthogonal axes, then
```
by
```latex
If $F\not\equiv0$ has $C^1$ paths, $k\ge0$ and $k(x)\to0$ as $|x|\to\infty$, and if the law is invariant under the reflections in two orthogonal axes, then
```

### Issue 8 (cosmetic). Section 5, line 291
The range was defined in Section 4 with the Euclidean distance; Section 5 uses the maximum norm.
Replace
```latex
In this section distances and diameters are taken in the norm $|x|_\infty=\max(|x_1|,|x_2|)$.
```
by
```latex
In this section distances and diameters are taken in the norm $|x|_\infty=\max(|x_1|,|x_2|)$. Since $|x|_\infty\le|x|$, fields of range $r$ are also independent on sets whose mutual distances in this norm are at least $r$.
```

### Issue 9 (cosmetic). Proof of Lemma 5.4, line 329
What is needed is a statement about all points of the squares, also for the squares in (i).
Replace
```latex
The squares of the chain in (ii) have distances at most $Mr\le nr$ from $Q$.
```
by
```latex
All points of the squares of the chain in (ii) have distance at most $Mr\le nr$ from $Q$, and so have all points of the large squares that touch $Q$.
```

### Issue 10 (cosmetic). Section 1.4, line 112
The conclusion also holds for γ = 1: the probability is R^{−ℓ²/2+o(1)} for every fixed ℓ < 0.
Replace
```latex
For $\gamma<1$ this excludes a polynomial bound for the diameter of $G_0$.
```
by
```latex
For $\gamma\le1$ this excludes a polynomial bound for the diameter of $G_0$ (for $\gamma=1$ let $\ell\to0$).
```

### Bibliography for issues 2 and 4
Insert before `[BG17]`, before `[Mui22]` and before `[MS24]`; data compared with Crossref.
```latex
\bibitem[Bel23]{Bel} D.~Beliaev, \emph{Smooth Gaussian fields and percolation}, Probab.\ Surv.\ \textbf{20} (2023), 897--937.

\bibitem[KW18]{KW} P.~Kurlberg, I.~Wigman, \emph{Variation of the Nazarov--Sodin constant for random plane waves and arithmetic random waves}, Adv.\ Math.\ \textbf{330} (2018), 516--552.

\bibitem[MRV23]{MRV} S.~Muirhead, A.~Rivera, H.~Vanneuville (with an appendix by L.~K\"ohler-Schindler), \emph{The phase transition for planar Gaussian percolation models without FKG}, Ann.\ Probab.\ \textbf{51} (2023), no.~5, 1785--1829.
```

## 4. Optional improvements

1. **Lemma 4.2 without Alexander's theorem.** Since the paper corrects that theorem, a proof that uses neither it nor GKR is welcome. Add to Remark 4.3 (line 276):
```latex
There is also a proof that uses neither \cite{Al} nor \cite{GKR}. The law of $F$ is isotropic, and $F$ is positively associated and has the law of $-F$. So by \cite[Theorem~1 and Comment~1]{KST} there is $c>0$ such that for every $n\ge1$ with probability at least $c$ there is a closed curve around $0$ in $\{n\le|x|_\infty\le3n\}$ on which $F<0$. Hence with probability at least $c$ every bounded set is surrounded by such a curve. This event is translation invariant, so its probability is $1$, and all components of $\{F\ge0\}$ are bounded.
```
2. After Theorem 1.1: "By \cite{NS} we have $\P\{\vol(G_0)<\infty\}>0$ under $(\rho1)$--$(\rho4)$, so $1-\eps$ cannot be replaced by $1$."
3. Section 1.1: Nazarov and Sodin normalize E F(x)² = 1 in their Section 1.2.1. Say that a constant factor does not change G_0.
4. Section 1.1, line 51: "the number of the components of Z(F) *contained* in the ball".
5. Open problem (3): for this field the unbounded component of {F > 0} is unique (F. Severo, Int. Math. Res. Not. 2024, no. 11, 9002–9009, Theorem 1.1). That the bounded components have a tail smaller than every power is only an assumption in M. McAuley, Ann. Appl. Probab. 36 (2026), 146–205 (Assumption 1.6), proved there for levels below −ℓ_c, not for the level 0. So the problem is open.
6. Case 1 in the proof of Lemma 5.1: the condition diam S_0 < nr is not used there (harmless).

## 5. Sheet (problem.tex, md5 82603058c8a035b62509b29a5fc701f5; header_solved.tex)

Theorems C, D, E, their proofs and outlines, the comments and the remark on Theorem 2.2 agree with the paper, and I found no wrong statement in Section 3.1 of the sheet. Three sentences should change:
* Line 159 (after this audit): replace "Two exceptions: the remark on a quoted theorem … by the audit only." by
```latex
One exception: item (8) in Section~\ref{sec:cond} was for $k\ge5$ checked by the audit only.
```
* Line 232 (after this audit): replace the last parenthesis "(This remark was found … by a second reader.)" by
```latex
(This remark was found in the audit of Theorems~C and~D. A second reader compared it with the text of the journal and confirmed it.)
```
* Line 220: "if $k$ changes sign and $k(x)\to0$" has the same defect as the abstract (issue 1); the list in the section "What remains open" is correct. Replace "whether $\P\{\operatorname{vol}(G_0)<\infty\}=1$ if $k$ changes sign and $k(x)\to0$, in particular for the random plane wave" by
```latex
whether $\P\{\operatorname{vol}(G_0)<\infty\}=1$ for every field with $k(x)\to0$, in particular for the random plane wave
```
Issues 3 and 4 (GKR p. 1148, lattice example, Question 1.12 of Muirhead, Rivera, Vanneuville) may be added to the sheet too. In STATUS.md of the paper "and all planar fields with k → 0 and covariance of variable sign, stay open" should read "and the question for all planar fields with k → 0 stay open".

## 6. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments: the prescribed sentence, verbatim. No other names of companies or products, no e-mail addresses. No undefined references, no "??" in the PDF; all 17 entries of the bibliography are cited, and their data agree with Crossref where an entry exists.

## 7. Sources

Opened and compared: Alexander 1996 and Gandolfi–Keane–Russo 1988 (journal texts); Nazarov–Sodin (arXiv 1507.02017); Duminil-Copin–Rivera–Rodriguez–Vanneuville (arXiv 2108.08008; of the erratum the first pages); Beliaev–Muirhead–Wigman (1901.09000: Section 1.2, Theorem 1.5); Muirhead–Vanneuville (1806.11545: Theorem 1.11); Muirhead–Severo (2206.10723: Theorem 1.4); Köhler-Schindler–Tassion (2011.04618: Theorem 1, Comment 1); Muirhead (2111.09059v2: Theorems 1.2, 1.5); Rivera (HAL hal-03320870: Theorem 1.2, Corollary 1.3); Carstens (1103.0901: Corollary 1); companion paper NDB (Theorem 4); for the corrections: Muirhead–Rivera–Vanneuville (2010.11770), Beliaev (2207.13448), Kurlberg–Wigman (1707.00766), McAuley (2403.03033), Severo (2208.04340). Theorem numbers of the arXiv versions were used.
Not opened: Nadler (Theorem 5.6), Azaïs–Wschebor, Pitt, Beffara–Gayet, Rivera–Vanneuville 2019. The facts quoted from them are standard or are confirmed in the texts above.

## 8. Programs (`n093_paper_audit_2_code/`)

* `check_two_scale_claim.py`: random test of the deterministic claim in Case 2 of the proof of Lemma 5.1; no exception among 26238 large squares.
* `check_constants_2.py`: exact constants of Sections 3 and 5 (n_0 = 1181), covariances of Section 8, staircases on hℤ² (h = 1/2).
No verdict depends on the programs.
