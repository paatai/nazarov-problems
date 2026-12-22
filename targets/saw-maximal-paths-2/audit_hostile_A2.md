Curated by Paata Ivanisvili

# Hostile audit A2 — target `saw-maximal-paths-2`, part 2 (N210, the case in which the largest value has probability close to 1)

22 December 2026, 08:55 PT (started 08:37 PT). **Final version.**

Object: `constructor_A_part2.md`, md5 acb0c711bc9ad7e0b564f587431ebb17 (128 lines). It uses Lemmas 3.2, 5.1, 5.5 of `constructor_A.md` (audited in `audit_hostile_A.md`, md5 beee4d6286b9ba47366a0792bd461611). I did not open `blind_statements_A2.md`, `SKETCH.md` or any reconstruction.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Section 2 (Lemma 2.1: bumps, free turns, flexible boxes, free regions give $2^{cm-1}$ paths) | **VALID** (G1: regions without ends of the path) |
| Section 3 (Lemmas 3.1–3.3: a path without bumps and free turns fills typical squares) | **VALID** |
| Section 4 (Lemma 4.1: re-linking along the boundary of a domain; Lemma 4.2) | **VALID**; own implementation, no failure |
| Section 5 (longest traces; Lemmas 5.2, 5.4–5.6) | **VALID** |
| Section 6 (Lemma 6.1: $\lambda^h<\lambda$) | **VALID** |
| **Claim D** ($d=2$, site percolation with $0<q\le q_0$: $\mathbb P(1\le N_n\le2^{\delta n})\le e^{-\delta n}$, confined case included) | **VALID** |
| **Claim D′** (hence the conjecture in the plane for every finite law with $\mathbb P(\omega_0=\max)\ge1-q_0$) | **VALID** |

No gap; two small additions to the text (Section 5). The constant $q_0$ is absolute but not computed; the proof as written needs $q_0\le10^{-114}$ or so.

With part 1 the conjecture is proved in the plane for all finite laws with $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^2)$ or $\ge1-q_0$. **N210 stays partial.** Open: $d=2$ with $p_c^{\rm site}\le\mathbb P(\omega_0=\max)<1-q_0$, and every non-constant law in $d\ge3$.

**Novelty:** new as far as I can tell (Section 6).

## 2. The five points of the task

**2.1 The confined case.** No infinite cluster and no distance to infinity is used, so there is nothing special about a finite open component or a fjord. For $s\in O_n$ let $V$ be the set of the squares of side $K$ that $s$ visits: $V$ is connected, contains the square of $0$, and $|V|\ge n/K^2$. If the open component of $0$ has fewer than $n$ sites, then $N_n=0$ and the event does not occur. If $0$ is enclosed by closed sites, or $s$ runs in a thin fjord, then the barrier is a $*$-connected closed set of large diameter. By property (i) of Lemma 3.2 it cannot cut the neighbourhood of a typical square into two large parts; so the squares in which it confines $s$ are not typical. By 7.1 fewer than $e|V|$ squares of $V$ are not typical, for all $V$ at once, outside an event of probability $2^{1-n/K^2}$. In a typical square $s$ sees the unique large set $G$ of Lemma 3.2 whether or not it belongs to an infinite cluster. Correct.

**2.2 The skeleton for $p$ close to $1$.** Two objects are used, both local. (i) $G\subset(3Q)^{(2)}\setminus Z^+$, connected, with $|Q\setminus G|\le K^2/100$; a connected subset of $(3Q)^{(2)}$ of diameter $\ge K/2$ meets $G$. (ii) The domain $R(Q)$ whose boundary runs through good blocks (all sites within distance $40$ open), with $Q^{(w)}\subset R(Q)\subset Q$. I checked the definition of $R(Q)$: a block of $R(Q)$ with a side on the boundary lies in the component $R_0$; its neighbour outside lies in $X'$; hence it is good. $R(Q)$ and its complement are connected, so there is no vertex with alternating blocks, and the boundary is one simple polygon with sides $\ge40$. Also tested on $300$ random block configurations.

**2.3 Contour counts and $q_0$.** $81^l$ bounds the number of $*$-connected sets of $l$ sites through a point; $l/25$ of the sites are at mutual distance $\ge3$, which gives independence. The conditions on $q$ are finitely many and absolute: the sums $\sum_ll\,81^lP^{l/25}$ with $P=5q$ (Lemma 3.2) and $P\le14\,400q$ (5.3), $10^4q$ small (Lemma 5.2), $10^6q\le10^{-2}$ (Lemma 5.5), $24q\le10^{-2}$ (Lemma 6.1), $q\le10^{-2}$ (reduction). No condition involves $K$, $K_0$ or $n$. Correct.

**2.4 Conjecture $\Leftrightarrow$ (Sat).** I re-read S8 and S14/S14′ of the earlier part. If $\pi$ is maximal and $S\subset\pi$ is the set of its sites with value $<1$, raise the values on $S$ to $1$: then $W'_\sigma\le M_n+\sum_{S}(1-\omega_z)=n$ (sites) for every $\sigma$, with equality only for $\sigma$ maximal in $\omega$ and $S\subset\sigma$. So the open paths of the new environment are maximal paths of the old one; the entropy of $S$ is $e^{nH(C\delta)}$ and the change of measure costs $p^{-C\delta n}$, both absorbed by (Sat). With $\mathbb P(M_n\le n-m)\le40^{-(m-1)}$ ($q\le0.01$) the implication (Sat) $\Rightarrow$ conjecture follows; the converse is trivial. $q_0\le0.01$ is implied. Correct.

**2.5 Uniformity in $n$.** Order of the choices: $q$; $K_0,h$ (Lemma 6.1); $e=(\lambda-\lambda^h)/200>0$; $\theta\le e/100$; $K$ with $128\,\pi_K^{e/25}\le\frac12$; $\rho=e/(1000K^2)$. All depend on $q$ only. $n$ enters only through $n>9K^2$, through $193\,e|V|K^2>20K^2+e|V|$, and through the bound $2^{1-n/K^2}$. There is no circular choice: $K_0,h$ are fixed before $K$. Correct.

## 3. Line by line

- *Lemma 2.1.* A unit square is the support of at most one bump or free turn (a bump has exactly two sites of $s$ in it, a free turn three), so supports meet at most $8$ others. Bumps lengthen the path by $2$; at most $m''$ of the disjoint steps end after time $n-2m''$; after the insertion the first $n$ sites still contain all inserted sites, and these determine $J$. Free regions: step $j$ changes neither the sites and steps outside $R_j$ nor the steps between $R_j$ and its complement, so the traces in the other regions stay. Correct with G1.
- *Lemma 3.1.* Recomputed. Exhaustive check of all local pictures on the eight sites around $o$: without a bump or free turn at $o$ there are exactly two, the two pinwheels, and in both all four neighbours of $o$ belong to the path.
- *Lemma 3.2.* Crossings of the strips of height $K/10$; cells of diameter $\le K/5$; the variance of $|Q\setminus G|$ after truncation at $(\log K)^2$. Correct.
- *Lemma 3.3.* A site of $(3Q)^{(2)}\setminus Z^+$ that is neither on $s$ nor next to $s$ has no neighbour in $(3Q)^{(2)}\setminus Z^+$ of the other two kinds; so $G$ is of one type, and $s$ meets $G$. $4v\le2(|s\cap Q|+4K)$ and $0.99K^2\le\frac32|s\cap Q|+2K$. Correct.
- *Lemma 4.1 (i).* At convex corners of $R$ the situation is that of a square; at reflex corners $G_1$ and $G_2$ are disjoint and every port has its own neighbour on $G_2$; strips along sides that are not neighbours are at distance $\ge28$. All steps between $R$ and its complement are kept and none is created, as the definition of a free region requires. *(ii).* A half strand has one effective end; I went through (E3) for half strands: $p,q\in P$ and one of them on a half strand excludes $n_p=n_q=d$ and $n_p=c$ again. $G(M)$ consists of cycles, and after $k$ merger steps there is one. Correct with G2.
- *Lemma 4.2.* $1976+2\cdot490\cdot986=968\,256$. Correct.
- *5.1.* $T(Q)\subset T(Q_i)$ and $X_Q\ge\sum X_{Q_i}$ give subadditivity of $m^h$; the lower bound for $m(Q)$ follows from $\mathbb Em(Q)\ge\lambda K^2$ and the upper tail. The same $T(Q)$ occurs in the lower bound (Lemma 5.4) and in the upper bound (7.2). Correct.
- *Lemma 5.2.* Cyclic order of the quarters around a spanning tree; Hamiltonian paths of a $50\times50$ square between any two sites of different colour; the crossing steps always lead from one colour to the other, so the parities fit around the cycle. Correct.
- *Lemma 5.4.* $z$ contains $s_0\cap R'$; the links around $R'$ have depth $\le5$ and the road starts at depth $6$, so $z$ does not meet itself. Correct.
- *Lemma 5.5.* In a fully open square of side $1000$ all numbers of sites in $[10\,200,968\,000]$ of the right parity are reached in at least two ways. The ranges of the totals overlap, since $2\cdot957\,800>10^6$; the largest total is at least $|z|-64\,002$, the smallest at most $0.04K^2+2\cdot10^6$. Correct.
- *Lemma 5.6.* Parity from the common ends; kept strands have at most $0.06\,\theta K^2$ sites; the two choices of $r$ give two different traces. Correct.
- *Lemma 6.1.* A room is closed except for two doors, and a door has exactly two open neighbours; so a maximiser that contains the room and its doors passes it in one strand from $x$ to $y$, also if it has many other strands in $B$. (o1) is needed, and used correctly, for a maximiser of the new environment that has only kept strands in $B$. The number of rooms spoiled by $24K_0+1$ missing sites is at most twice this number. The resampling is as in part 1: one box at a time, cost $q^{K_0^2}$, no multiplicity. Correct.
- *7.2.* If $R(Q)$ is not free, then $|s\cap R(Q)|>|z|-64\,100\ge(\lambda-2e)K^2$. Summation gives $n\ge|V|(\lambda-5e)K^2-18K^2$, and few flexible boxes give $n\le|V|(\lambda-198e)K^2+2K^2+e|V|$. Contradiction for large $n$. Correct.

*Consistency.* $\delta$ must tend to $0$ as $q\to0$: by the earlier part (`targets/saw-maximal-paths/audit_hostile_C.md`, Section 1) there are regions of $n$ sites with boundary $O(\sqrt n)$ and exactly one path with $n$ sites from $0$ when all sites of the region are open; so $\mathbb P(N_n=1)\ge p^nq^{O(\sqrt n)}$ and $\delta\le\ln\frac1p$ (up to $o(1)$). The proof respects this: fully open squares of side $K$ are not typical for large $K$ (there $m^h(Q)$ can be close to $K^2$, while $\lambda^h<\lambda<1$), and the rooms have side $\ge40/q$.

## 4. Numerical tests (own programs, `code_audit_A2/`; evidence only)

| Program | Result |
|---|---|
| `domain_check.cpp` | Lemma 4.1, own implementation, blocks of side $20$ to $40$, domains of up to $9$ blocks (more after filling holes). The result is compared with the statement only: ends, sites and steps outside $R$, steps between $R$ and its complement, depth of the other sites, $r$. 1 397 cases with random dense paths (727 of kind (i), 670 of kind (ii)), up to 145 strands that are not kept; 25 200 abstract port patterns with random connections outside $R$, on average 134 ports. No failure |
| `lemma31.py` | all local pictures around $o$ (Lemma 3.1) |
| `local_checks.py` | Lemma 3.1 on random paths; the rooms of side $5,9,13,17,41,81$; the layout of the gadget of Lemma 6.1 for five pairs $(K_0,m_1)$: $H$ is a path from $e_1$ to $e_2$, rooms closed except for the doors, doors with exactly two open neighbours; Lemma 4.2; the domains of 5.3 for 300 random block configurations |
| `constants.py` | the numerical conditions of Lemmas 3.2, 5.5, 5.6 and of 7.1, 7.2 |

## 5. Fixes

- **G1 (Lemma 2.1, 7.2).** If $R$ contains an end of $s$, then no path $s'$ with both ends outside $R$ has the trace of $s$, and $R$ is "free" for an empty reason. Require in Lemma 2.1 that the regions contain no end of $s$, and count in the claim of 7.2 only squares $Q$ without an end of $s$ in $Q$. The bound $|V'|\ge(1-3e)v-18$ does not change.
- **G2 (Lemma 4.1 (ii)).** Say that $\mathrm{Ob}$ also contains the corners that are end sites of half strands.
- **G3 (sheet).** Say that $q_0$ is not computed and is very small. For $0.99\le\mathbb P(\omega_0=\max)<1-q_0$ the results (1)–(3) of the sheet remain the best known; they stay on the sheet.

## 6. Novelty

Twelve further arXiv queries on 22 December 2026, 08:50 PT (longest paths and cycles in percolation, Hamiltonian paths, self-avoiding walks on percolation clusters and dilute lattices, number of open paths), in addition to those of `audit_hostile_A.md`. Closest: Lacoin (arXiv:1203.6051, 1212.4641: growth rate of the number of open self-avoiding walks on the infinite cluster), Comets–Popov–Vachkovskaia (arXiv:0707.0818), Garet–Gouéré–Marchand (arXiv:1312.2571), Fukushima–Junk (arXiv:2103.13687), all three on oriented percolation. None gives an exponential bound for the probability that there are few but not zero open paths of length $n$. Known ingredients: Peierls bounds, Hamiltonian paths in rectangles (Itai, Papadimitriou, Szwarcfiter 1982), subadditivity, resampling of one box (van den Berg–Kesten 1993). New as far as I can tell: the theorem; the alternative "many local changes, or almost longest in every typical square"; the re-linking lemma for domains; the strict inequality $\lambda^h<\lambda$ for longest open traces.

## 7. Wording that I accept for the sheet

> **Theorem (plane).** Let $d=2$. (a) If the law of $\omega_0$ has finite support and $\mathbb P(\omega_0=\max\Theta)<p_c^{\rm site}(\mathbb Z^2)$, then there is $\delta>0$ with $\mathbb P(|\Pi^{(n)}_{\max}|\le2^{\delta n})\le e^{-\delta n}$ for all large $n$. (b) There is an absolute constant $q_0>0$ (very small, not computed) such that the same holds if $1-q_0\le\mathbb P(\omega_0=\max\Theta)$. Equivalently for $1-q_0\le p<1$: in site percolation on $\mathbb Z^2$ with parameter $p$ the number $N_n$ of open self-avoiding paths with $n$ sites from $0$ satisfies $\mathbb P(1\le N_n\le2^{\delta n})\le e^{-\delta n}$ for all large $n$, with $\delta=\delta(p)>0$.

> *Proof of (b) in brief.* If a path $s$ of $n$ open sites has linearly many places where it can be lengthened by two sites, or flipped at a turn, or re-arranged inside a fixed box, or re-routed inside a large square without changing its length, then there are exponentially many such paths. Otherwise $s$ fills almost all squares of side $K$ that it visits, and in each of them it is almost a longest open trace. By a strict inequality, proved by resampling one box, almost longest traces have a positive density of boxes in which they can be re-arranged. This is a contradiction. The number of exceptional squares is controlled by a union bound over connected sets of squares; so it does not matter whether the open cluster of $0$ is finite.

For the head line: "partial — in the plane the conjecture holds, with the exponential count and the exponential probability, for every finite law whose largest value has probability less than $p_c^{\rm site}(\mathbb Z^2)$ (for example for a fair coin) or at least $1-q_0$, where $q_0>0$ is an absolute, very small constant; open: the range between $p_c^{\rm site}(\mathbb Z^2)$ and $1-q_0$ in the plane, and all dimensions $d\ge3$".

Statements on the sheet that must change: "the exponential count is not proved for any law"; "(Sat) is open for every $q>p_c^{\rm site}(\mathbb Z^d)$"; "for $d=2$ and $q\ge0.99$ the missing case is the confined one" (now only for $0.99\le q<1-q_0$).

## 8. Files

I wrote only this report and `code_audit_A2/`. No git command that writes. Third-party papers only in /tmp.

| File | md5 |
|---|---|
| `code_audit_A2/constants.py` | 82f5ba8c60e0c871e81f864a5fe37ed2 |
| `code_audit_A2/constants.txt` | 018a6eb38a51dfc64a9802d626c1c866 |
| `code_audit_A2/domain_check.cpp` | e92d5c6dec3e7e0c7d01cbfa8680d434 |
| `code_audit_A2/domain_check.txt` | b36566bac0a89c457c9a3873d49dd9e5 |
| `code_audit_A2/lemma31.py` | 0a1c3412fbd822544b79b61acf6d224e |
| `code_audit_A2/lemma31.txt` | 11dae692c34bc77b2a5dbd8a27c42d76 |
| `code_audit_A2/local_checks.py` | ab648ae6ec20d36f4fa378cd442210f0 |
| `code_audit_A2/local_checks.txt` | aba574a95cd75e31042d110af33653ca |
