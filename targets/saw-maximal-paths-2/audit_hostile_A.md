Curated by Paata Ivanisvili

# Hostile audit A — target `saw-maximal-paths-2` (N210, exponentially many maximal self-avoiding paths)

22 December 2026, 08:26 PT (started 07:44 PT). **Final version.**

Object: `constructor_A.md`, md5 5247ef067cedffb23f909ff2fe669e4f (231 lines). I did not open `blind_statements_A.md`, `SKETCH.md` or any reconstruction. The file `constructor_A_part2.md`, which appeared in the folder while I was working, is not covered by this audit; I did not read it.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Section 3: Lemma 3.2 (from flexible boxes to $2^{X/K^d}$ paths), 3.3, Lemmas 3.4, 3.5 | **VALID** |
| Section 4: Lemmas 4.1, 4.2 (reduction to an estimate in the mean without length constraint) | **VALID** |
| **Claim B** = Lemma 5.1 (re-linking in the plane), with Lemma 5.5 (corner blocks) | **VALID**; the finite check repeated with own code: 282 800 cases, no failure |
| Section 6 (gadget; Lemmas 6.2, 6.3), Section 7 (Lemmas 7.1, 7.2, the resampling 7.3) | **VALID** |
| **Claim A′** ($d=2$, $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^2)$: every maximal path is flexible in $\ge\delta n$ disjoint squares) | **VALID** |
| **Claim A** (same laws: $\mathbb P(N_n\le2^{\delta n})\le e^{-\delta n}$) | **VALID** |
| **Claim C** ($d\ge3$, conditional on the re-linking property $(R_d)$) | **VALID WITH FIXES** (F1: the constants $\beta,\varepsilon,h$ must depend on $d$; F2: position of $e_1,e_2$) |

No gap in the plane. **N210 stays partial:** the conjecture is proved in $d=2$ for all laws whose top value has probability below $p_c^{\rm site}(\mathbb Z^2)$, with the full exponential count and the full exponential probability. Open: top value with probability $\ge p_c^{\rm site}$ (any $d$), and $d\ge3$ below $p_c^{\rm site}$, where only $(R_d)$ is missing.

**Novelty:** new as far as I can tell (Section 6).

## 2. What I checked, line by line

### 2.1 The frame (Sections 3, 4)

- *Definition 3.1, Lemma 3.2 (from A′ to A).* The alternatives in pairwise disjoint boxes $Q_1,\dots,Q_k$ are independent: $t^j$ differs from $s$ only at times $i$ with $s_i\in Q_j^\circ$, and the neighbours $s_{i\pm1}$ of such a site lie in $Q_j$, so in no other $Q_l^\circ$. Hence $s^J$ is a path for each of the $2^k$ sets $J$, its sites are distinct, $|s^J|=n$, $s^J_1=0$, $W(s^J)=M_n$, and $J\mapsto s^J$ is injective because $t^j\ne s$. One of the $K^d$ residue classes of translates contains $\ge X(s)/K^d$ boxes. Correct.
- *3.3.* Talagrand's convex distance inequality with $a=\mathbf 1_I|I|^{-1/2}$; $f_s$ may depend on $s$. For $M_n^h$: $W_s-hX(s)$ depends on $\le(2K+1)^dn$ sites and changes by at most $1+hK^d\le2$ if one weight is changed, because a site lies in $K^d$ boxes. Correct.
- *Lemma 3.4.* The union bound over the $\le(2n+1)^d$ starting points costs $(N\log N)^{1/2}$, which is absorbed by $Bn^{2/3}$. Correct.
- *Lemma 3.5.* **This is the only place where $\mathbb P(\omega_0=\max)<p_c^{\rm site}$ is used**: exponential decay of the open cluster gives $\mu<1$ through the van den Berg–Kesten inequality for $l+1\le an+1$ disjoint open pieces; the number of compositions is $\binom nl$. Correct. Everything later uses only $0<\mu<1$, that is, that a site has a price strictly between $0$ and $1$.
- *Lemma 4.1.* If $\mathbb EM_n^h\le\mathbb EM_n-\kappa n$, then outside an event of probability $e^{-cn}$ every maximal $s$ has $X(s)\ge\frac{\kappa n}{4h}$. Correct. (The same holds for all near-maximal paths, see S1 in Section 8.)
- *Lemma 4.2.* $M_n^h\le L^h+\mu n$, $L^h\le L^0-hX(s^h)$, $\mathbb EL^0=o(n)$. I checked the case distinction $k\le n$, $k>n$ in $e_1k-\varepsilon|k-n|\le e_1n$ and the summability. Correct. This step removes the length constraint and the influence of the free end: from here on paths of all lengths compete, and only $\mathbb EX(s^h)\ge c_1n$ is needed.

### 2.2 The re-linking lemma (Claim B)

Ways to enter and leave the square. A strand that is full has both ends on the ring $G_1$; a full strand with one site is a corner. The strand that contains the last site can end anywhere in $Q$.

- *(E1).* Two effective ends of one strand coincide only for $\{c,p\}$, $\{c,q\}$, since no site is adjacent to two corners. Correct.
- *(E2).* $d\in\mathrm{Ob}$ forces $p,q\in\mathrm{Ob}$, because $d\notin G_1$ is an inner site of its strand. Correct.
- *(E3).* I went through all continuations of the strands at $p$ and $q$ (next site $c$, $a$, $d$, resp. $c$, $b$, $d$). If $p,q\in P$, then at least one of $a,b$ is not in $P$. Correct. This excludes the only configuration in which the corner cannot be passed ($p$ and $q$ both need $d$).
- *5.3.* $G(M)$ is one path plus cycles; a merger joins two different components, one of which is a cycle; after step $j$ the sites $p_1,\dots,p_{2j+2}$ lie in one component; every cycle contains a site of $P$. So $G(M_{k-1})$ is a single path that contains all pieces. The partner of $p_{2j}$ in $M_{j-1}$ is $p_{2u-1}$, $u$ the beginning of the current run of mergers; so outer pairs of different runs do not overlap and two layers suffice. The states change as in (5.1), and $A_{2k}$ has the state N0, $A_1$ the state S0 or N1. Correct, also for $k=1$ and for arcs that pass several corners.
- *5.4.* In the side zones a ring site is used by at most one link, a site of the second ring by at most one outer link; obstacles lie in the corner blocks only. Correct.
- *Lemma 5.5.* Repeated with an own program (C++, Dijkstra with a boundary-hugging cost, separate verification from the statement): the enumeration gives the same number of cases, 282 800, all solved.
- *5.6.* For $K\ge20$ the access step lies in a side zone, and the sites $(t,m),(t,m+1)$, $2\le t\le5$, belong to no link. In the state S0 also $(1,m),(1,m+1)$ are free. The number of sites in $Q\setminus D$ is at most $8K+82$. Correct.
- *Steps outside $Q$.* All steps between two sites outside $Q$ are kept, and no new one arises. If $s$ ends in $Q$ (Case II), the new last site is the neighbour $y\notin Q$ of the last entry; $y$ is not in $Q'^\circ$ for any translate $Q'$ disjoint from $Q$. So fact (c) of 3.1 applies: $X$ changes only through the $\le(2K-1)^2$ translates that meet $Q$, also if pieces are traversed backwards.

Own test of the whole construction (Section 4): no failure.

### 2.3 Gadget and resampling

- *6.1.* The core is a Hamiltonian path of the $5\times5$ block between the middles of the left and right side, and its mirror image is a different one. The path $H$ was built for all $80\le K<420$ and some larger $K$: self-avoiding, inside $D'$, from $(7,m)$ to $(7,m+1)$, the squares $N_j$ disjoint and $H\cap N_j$ as claimed. $J\ge K^2/100$ and $|H|\ge K^2/4$ hold for $K\ge262$.
- *Lemma 6.2.* The two cases $g+e-z\ge0$ and $<0$ of (4.1) both give $\lambda_0(g+z)\le e+4K^2h$. The competitor $s^*$ has another length than $s$; this is allowed, because the supremum in $L^h$ is over all lengths. In an undamaged $N_j$ without the last site of $s$ exactly two steps of $s$ leave $B_j$, so $s$ passes all $25$ sites in one block between $x_j$ and $y_j$; the reflection keeps the length, the weight ($\omega=1$ on $B_j$) and the ends. Correct.
- *Lemma 6.3.* $(1-\mu)(\frac14-\frac1{16}-\frac1{32})K^2-30K-1>2$ for large $K$; a path that avoids $D$ does not gain, because $\eta=0$ on $Q\setminus D$. Correct.
- *Lemma 7.1.* Double counting over all translates; the boundary layer costs $24K|s|$. Correct (it gives even $\beta|s|/2$).
- *7.3 (measure and multiplicity).* There is no multi-valued map. For fixed $Q$ the event $F_Q$ (every maximiser is flexible in $Q$) contains $\{\omega=\eta\text{ on }Q\}\cap\{\omega|_{Q^c}\in\operatorname{proj}O_Q\}$, and the two factors are independent; so $\mathbb P(F_Q)\ge p_*^{K^2}\mathbb P(O_Q)$. Summation over $Q$ is linearity of the mean, so overlaps of boxes play no role. The maximiser may change completely after the resampling; the proof does not use that it stays near $s$. Correct.
- *Origin.* Boxes with $0\in Q$ (at most $K^2$) are left out. *Free end.* At most one $N_j$ contains it; in Case I and for a last strand in $Q$ the path $s^*$ may end elsewhere, which is allowed.

### 2.4 Claim C

The implication is correct after two small repairs, F1 and F2 in Section 5. $(R_d)$ itself is open for $d\ge3$; it is not claimed.

## 3. Comparison with the source and with the earlier part

- *Source* (arXiv:1801.05777v1, Section 1, read): length = number of sites, start at $0$, finite set of values; Theorem 1 is the directed case; the non-directed case is called "very likely" there. The method of the source (turns, bifurcations, multi-valued map, Lemma 6 there) is not used here. The directed theorem holds for all finite laws; the new theorem needs $\mathbb P(\omega_0=\max)<p_c^{\rm site}$ and $d=2$.
- *Earlier part* (`targets/saw-maximal-paths/`): for laws whose top value percolates the conjecture is equivalent to (Sat); for $q\ge0.99$ in the plane a weak form with $\sqrt n/\ln n$. The new result covers the complementary range, in which (Sat) is trivial and gives nothing. The statement "for every law and in every dimension open" on the sheet must be changed. The obstructions (6)(a)–(c) of the sheet are not contradicted: on a tree there are no squares, and the reflection of a block uses them.

## 4. Numerical tests (own programs, `code_audit_A/`)

| Program | Result |
|---|---|
| `corner_check.cpp` | Lemma 5.5: 282 800 cases, all solved, every solution verified separately |
| `relink_check.cpp` | Lemma 5.1, own implementation of 5.2–5.6; the result is checked only against the statement (first site, sites and steps outside $Q$, intersection with $D$, number of sites, last site). 10390 random dense self-avoiding paths ($20\le K\le31$, up to 40 strands in $Q$, the last site inside and outside $Q$) and 58820 abstract port patterns with arbitrary, also non-planar, connections outside $Q$: 0 failures |
| `gadget_check.py` | the path $H$ of 6.1 for $80\le K<420$ and $K=500,777,1000$ |
| `small_n.cpp` | exact numbers $N_n$ for Bernoulli weights, $n\le18$, $\mathbb P(\omega_0=1)=0.2,\,0.35,\,0.5$: the mean of $\log_2N_n$ grows linearly, about $0.3n$ to $0.4n$ (evidence only; for such $n$ also $N_n=1$ occurs) |

## 5. Fixes

- **F1 (Claim C, constants).** $\beta=\frac{1-\mu}{16}$ and $\varepsilon\le\frac{1-\mu}{32}$ are adapted to $|H|\ge K^2/4$. With cores in cells of $8\times8\times3^{d-2}$ sites one has only $|H|\approx\frac{25}{64\cdot3^{d-2}}K^d$, which is less than $\frac3{32}K^d$ for $d\ge4$. Let $\gamma_d>0$ with $|H|\ge\gamma_dK^d$ and take $\beta=\frac{1-\mu}4\min(\gamma_d,\frac14)$, $\varepsilon\le\frac{1-\mu}8\gamma_d$, $h\le(2K)^{-d}$ (this is the bound for the number of translates that meet $Q$). Then Lemmas 6.2, 6.3 and 7.1 hold as stated in Section 8.
- **F2 (Claim C, $(R_d)$).** Require that $e_1,e_2$ have different neighbours in $D'$, for instance that they are not on an edge of $D$; or let $H$ start with a walk on the boundary of $D$.
- **F3 (sheet, "Open").** Write: "laws whose top value has probability at least $p_c^{\rm site}(\mathbb Z^d)$ (if the top value percolates, the conjecture is equivalent to (Sat)); and, for $d\ge3$, laws whose top value has probability below $p_c^{\rm site}(\mathbb Z^d)$, where only the re-linking lemma is missing". The present wording can be read as if for $d\ge3$ only the lemma were missing for all laws.
- **F4 (references).** For "$0.556<p_c^{\rm site}(\mathbb Z^2)$" cite J. van den Berg, A. Ermakov, Random Structures Algorithms 8 (1996), no. 3, 199–212 (checked with Crossref). For Lemma 3.5 the sheet needs one reference for exponential decay in subcritical site percolation (Menshikov; Aizenman–Barsky; or Antunović–Veselić).

- **F5 (sheet, "Proof in brief").** "since $\mu<1$ exactly below the percolation threshold" says more than is proved: $\mu<1$ below $p_c^{\rm site}$ is Lemma 3.5 and $\mu=1$ holds if the top value percolates; the threshold itself is not treated. Write "since $\mu<1$ if $\mathbb P(\omega_0=\max)<p_c^{\rm site}$".

## 6. Novelty

Searches on 22 December 2026, 07:51–07:53 PT: 24 arXiv queries (greedy lattice paths and animals; maximal, optimal and longest self-avoiding paths; undirected and non-directed last-passage percolation; number of maximal paths, optimal paths, geodesics; patterns in geodesics; strict inequalities), the list of works citing the source (OpenAlex: six, as in the earlier searches). No paper treats the number of maximal self-avoiding paths of fixed length. Closest:

- first-passage percolation: Nakajima (J. Stat. Phys. 174 (2019)), Jacquet (Electron. J. Probab. 28 (2023); Stochastic Process. Appl. 179 (2025)): exponentially many geodesics, patterns in every geodesic with exponential probability. There the length is free and subpaths of geodesics are geodesics;
- greedy lattice paths and animals (Cox–Gandolfi–Griffin–Kesten; Gandolfi–Kesten; Lee; Hammond, arXiv:math/0411459; Chang–Zheng, arXiv:2202.07558; Verges, arXiv:2410.15771; Baslingker–Spivak–Virág, arXiv:2611.24341): linear growth of $M_n$, integrability conditions, geometry; no count of maximisers;
- Lacoin (2014) and Fukushima–Junk (2022): number of open paths in percolation.

Known ingredients, credited in Section 10 of the report: resampling of one box and strict inequalities (van den Berg–Kesten 1993), concentration (Talagrand), patterns with exponential probability (Jacquet; Andjel–Vares). New as far as I can tell: the theorem; the Lagrange function that removes the length constraint; the re-linking lemma with two layers; the gadget. The proof is short, and nothing in it is a routine transfer of the directed case.

## 7. Wording that I accept for the sheet

The theorem in Section 12 of `constructor_A.md` is correct as it stands; the proof in brief with F5, "Open" with F3. For the head: "partial — in the plane the conjecture holds, with the exponential count and the exponential probability, for every finite law whose largest value has probability less than $p_c^{\rm site}(\mathbb Z^2)$ (for example for a fair coin); open: laws whose largest value has probability at least $p_c^{\rm site}$, and dimensions $d\ge3$".

## 8. Remarks (own; not needed for the claims)

**S1 (near-maximal paths; immediate).** *Under the hypothesis of Claim A there are $c,\delta>0$ such that, except with probability $e^{-\delta n}$, every $s\in SAW_n$ with $W_s\ge M_n-cn$ is flexible in at least $\delta n$ pairwise disjoint squares. So every value $v\ge M_n-cn$ that is attained on $SAW_n$ is attained by at least $2^{\delta n}$ paths.* Proof: outside the exceptional event of Lemma 4.1, $M_n^h\le M_n-\frac{\kappa n}2$; if $W_s\ge M_n-\frac{\kappa n}4$, then $hX(s)\ge W_s-M_n^h\ge\frac{\kappa n}4$. Lemma 3.2 does not use that $s$ is maximal, since all paths $s^J$ have the weight $W_s$.

**S2 (towards $(R_d)$, $d\ge3$; an idea, not a proof).** (i) It is enough to join ports that are ends of *different* pieces; then no cycle arises and no merger is needed. A port has only one forbidden partner, so among two neighbouring ports at least one is allowed. (ii) For $d=3$ take an edge of the cube parallel to $e_3$ and use the letters of Section 5 in the slice $x_3=z$. If $p$ and $q$ are both ports and belong to different pieces, join them through $d$. If they are the two ends of one piece, join $p$ with $a$ and $q$ with $b$ (or move them to $a$, $b$ if these sites are free); if $a$ and $b$ are the two ends of one piece as well, join $p$ with $a$ and lead $q$ through $d$ to $(1,2,z)$. If only $p$ is a port and $a$ is its partner, lead $p$ through $d$ and $(2,1,z)$ to $b$. So the lines next to an edge can be freed of ports inside each slice, away from the vertices of the cube. (iii) The ports on the four side faces can be ordered along the rings of successive slices, traversed alternately in the two directions; then the two layers of Section 5.4 can be used. What remains is the neighbourhood of the vertices (for $d\ge4$: of all faces of codimension $\ge3$), where the slices of different edges overlap. I did not work this out.

## 9. Files

I wrote only this report and `code_audit_A/`. No git command that writes. Third-party papers only in /tmp.

| File | md5 |
|---|---|
| `code_audit_A/corner_check.cpp` | fff00fecd7d6f045361f76ad8b71022a |
| `code_audit_A/corner_check.txt` | 4b6d9037821a92c2ee0af7e45362f090 |
| `code_audit_A/gadget_check.py` | af97548f39d73d276f197ccbf646e95b |
| `code_audit_A/gadget_check.txt` | ce9516299309b3cf4509dc5b6a92482f |
| `code_audit_A/relink_check.cpp` | 3ef5fa9062e2336d5bdc94f38a39c3cd |
| `code_audit_A/relink_check.txt` | 84ff116a516f1bd4e9c9d5db3aad8820 |
| `code_audit_A/small_n.cpp` | 3d7621c68b0ab49c754d2cae8215472d |
| `code_audit_A/small_n.txt` | c6ab7337bba9594ceeb43d5926a0a0ea |
