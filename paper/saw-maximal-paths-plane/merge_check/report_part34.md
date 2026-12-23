Curated by Paata Ivanisvili

# Referee report R3: Sections 8, 9, 10 (lines 801-917) and Section 11 (lines 919-1008)

Read: `main_merged.tex`, lines 1-260 and 760-1095, and for definitions also 517-537, 619-640, 665-683. No other file of the project was opened. Looked up only: the statements of the cited [Ti, Lemma 2], [GM, Theorem A, Section 5(b), 5(c), (5.1)], [KZ, Corollary 3], [Ke3, (2.15)-(2.19)].

## Verdict

**FATAL: 0. MAJOR: 0. MINOR: 6.**

All lemmas and propositions of this part are true as printed, once the words "path" (in a filling) and "partition into squares" are read as they are meant (issues 1 and 2). I found no degenerate case that breaks one of them. The proofs prove the statements, all hypotheses hold at every place of application, and the numbers are right. The six issues are missing words; none of them changes a constant or an argument. I count issue 1 as MINOR because only the words "without orientation" are missing, but it is the most important one: read literally, the sentence in italics in line 807 is false. Issue 2 is of the same kind.

## Issues

### 1. MINOR (line 807): the paths of a filling must be paths without orientation

By line 65 a path is a finite *sequence*. Then a strand and the reversed strand are different paths that join the same pair, and the sentence in italics at the end of line 807 is false. Example: `Q={0,1}^2`, `s=((-1,0),(0,0),(1,0),(2,0))`, the sites `(0,0)`, `(1,0)` open, `(0,1)`, `(1,1)` closed. A variant of `s` in `Q` has all its sites in `Q` open and keeps the steps `(-1,0)-(0,0)` and `(1,0)-(2,0)`, so it is `s`. Hence `s` is not variable in `Q`. But `((0,0),(1,0))` and `((1,0),(0,0))` are two longest open fillings of the link set. Literally, the hypothesis "unique longest" of Lemma l:surgery and the event of Lemma l:map would then never hold for a set `r` that has a place, and line 912 would fail. (The convention "we identify a path with the set of its sites" does not help: fillings with the same sites but different steps must be distinguished.) In line 166 the paper says "as paths without orientation"; here these words are missing.

Old text:
`An \emph{open filling} in $Q$ of a set of pairs is a set of disjoint open paths in $Q$ that join the pairs; for a pair $\{x,x\}$ the path is $x$.`

New text:
`An \emph{open filling} in $Q$ of a set of pairs is a set of disjoint open paths in $Q$ that join the pairs, where we do not distinguish between a path and the reversed path; for a pair $\{x,x\}$ the path is $x$.`

### 2. MINOR (line 160; used in lines 825, 834, 886, 906, 908, 910): a partition into squares must be a grid

`Z^2` has partitions into `M`-squares that are not grids: shift the columns of squares against each other. For such partitions some sentences are false.
- Line 834, "There are at most `81m` of them" and "at most `81` possibilities for the square `b`": for `M=2` and every second column shifted by 1, the square `b^*` meets 85 squares of the partition.
- Line 910, "There are `(K/M)^2` partitions of `Z^2` into `K`-squares that are unions of `M`-squares of our partition": if shifted columns are allowed, there are infinitely many.
- Line 908, "`v/648`" uses the 81 residue classes of a grid.

The statement of Lemma l:map stays true for every partition (at most 121 squares meet `b^*`), so only a definition is missing.

Old text:
`and we use the same bound for connected sets of squares in a partition of $\Z^2$ into equal squares.`

New text:
`and we use the same bound for connected sets of squares in a partition of $\Z^2$ into equal squares. Here a partition of $\Z^2$ into $K$-squares always means a grid, that is, the set of the squares $z+Kw+\{0,\dots,K-1\}^2$, $w\in\Z^2$, with a fixed $z\in\Z^2$.`

### 3. MINOR (line 868): hypothesis missing in the remark on strands

The strands of `s` in `Q` are defined only if both ends of `s` lie outside of `Q` (line 807). In Lemma l:places the ends lie only outside of `b^*`, so `s` may end in `Q\b^*`. Then the right side of the remark is not defined. In the only application (line 912) `Q` belongs to `Q_2` and contains no end of `s`, so nothing else changes. Also "a place of `s`" means a place of the set `{s}`, because places are defined for sets of disjoint paths.

Old text:
`If $b^*$ is contained in a square $Q$ and all sites of $s$ in $Q$ are open, then a place of $s$ in $b^*$ is also a place of the set of the strands of $s$ in $Q$.`

New text:
`If $b^*$ is contained in a square $Q$ that contains no end of $s$, and all sites of $s$ in $Q$ are open, then a place of $s$ (that is, of the set $\{s\}$) in $b^*$ is also a place of the set of the strands of $s$ in $Q$.`

### 4. MINOR (line 902): `p'<1` is missing

Lemma l:fewclosed is applied to the weights `1_{U_x<=p'}`. It needs the normalisation (line 81) and the assumption of Section 7 (line 666), that is, `p_c<p'<1`. For `p'>=1` these weights are constant, and `p'>1` is not a probability.

Old text: `Let $p'>p$ and $\eps'>0$.`

New text: `Let $p<p'<1$ and $\eps'>0$.`

### 5. MINOR (line 859): range of `k`

"for all `k`" is false for negative integers: for `k<=-1` the annulus lies in `|x|_infty<1`, and a curve in the sense of line 521 that surrounds `0` there would cross the four edges at `0` outside of sites, so the probability is 0. Only `k>=0` is used.

Old text: `that surrounds $0$ is at least a constant $c>0$ for all $k$;`

New text: `that surrounds $0$ is at least a constant $c>0$ for all integers $k\ge0$;`

### 6. MINOR (lines 871 and 876): `R` and `t_0` must be integers

`A_t` is defined for real `t>0`. The sentence "The event `{x in A_{t_0}}` depends only on sites with distance at most `t_0` from `x`" is false for non-integers (for `t_0=5/2` the event is `{x in A_3}` and depends on sites with distance 3), and `(2t_0+1)^2` is a number of residue classes only for an integer. In the same way "`2R`-square" and `|xi_h-xi_0|=R` need an integer `R`.

Old text (871): `Let $R$ be large, and let $M\ge100R$ be the smallest integer`
New text: `Let $R$ be a large integer, and let $M\ge100R$ be the smallest integer`

Old text (876): `where $t_0$ is a constant with $\Prob(0\in A_{t_0})\le10^{-5}$.`
New text: `where the integer $t_0\ge1$ is a constant with $\Prob(0\in A_{t_0})\le10^{-5}$.`

## 1. The statements, read literally, with degenerate cases

**l:surgery: true.**
- Empty set of pairs or `m=0`: trivial. A pair with a closed site, or pairs with a common site: there is no filling, so the hypothesis fails.
- Pair `{x,x}`: the path is `x`; it cannot carry a place, since `i<j`. By (P1) `x` has no neighbour in `U`, so it stays open.
- `j=i+1`: nothing on `tau` is closed. A passage then has an even number, at least 2, of sites in `U`, so the gain is at least 1. A filling that uses the step `tau_i tau_j` does not visit `U`.
- `U` next to a given end: possible only if this end is `tau_i` or `tau_j`; these sites stay open.
- Places in neighbouring squares: `U_a` and all its neighbours lie in `B_a`, so a surgery changes nothing at the other places.
- `U` may contain open sites, need not be connected, and may touch the sites of the segment.

**l:map: true.** `M=1`, `N=1`, `v=0`, squares `Q_a` with side less than `9M`, squares without pairs, pairs without filling: no problem. The constant is `c_M=1/(e C C')` with `C=min{p,1-p}^{-81M^2}` and `C'=81*2^{81}*2^{81M^2}`.

**l:entrance: true.** `xi` on `s` or near `s` is excluded by `rho>=100`; `rho=100` itself is fine (`a>=71`). A path with one site, or with an end at `y`, `y'` or `y''`, is excluded by the hypothesis on the ends, since these sites have distance at most `sqrt 2` from `y`. If `m+2` or `m-2` is not an index, then not both of `y'`, `y''` lie on `s`, and `y` is the only neighbour of `c` on `s`. Several nearest sites, `b=0`, `a=b` and `a=b+1` are fine.

**l:places: true.** If there is no such path, the property holds trivially. The property depends only on `b^*`, although condition (sparse2) does not.

**l:fewclosed2: true** (small `n` by the constant `C`).

**l:local: true.** `x=y` and `x` closed: the event is empty. `r-rho` small, or no `j>=1` with `rho<=Rj<=r`: covered by `C`. `d=3`: there are exactly two coordinates `x_2,x_3` for the diagonal moves, and this is enough.

**l:good: true.** `u_0=1` is covered by `C`. `K` is odd and at least 9 by line 949.

**p:geodesic: true.** If `0` is closed, then `C(0)` is empty and the event does not occur. Finite and infinite clusters are both covered.

**l:low: true** for `1<=m<=n`; for `m=1` the product is empty and the bound is trivial.

**l:raise: true**, also for `k<1` (then `S` is empty), `k=n`, non-integer `k`, `1<u<=2` and `n=1`. The hypothesis `k<=n` is not needed, but it does no harm.

**l:longer (180), l:fewclosed (788)**, which are used here: true, and the proofs are right. In l:longer a set in which `s` is variable is always visited by `s`, so `m<=n`. In l:fewclosed the case `g=0` is covered by `C`. The hypothesis `p>p_c` of l:fewclosed is the assumption of line 666.

**(F1)-(F3)** agree with the cited statements. These are for site percolation, with the same sets `2kF+B(k)`, `B(k)={-k,...,k}^d`. They also hold for `r=0` and `n=0`.

## 2. The applications

- **l:surgery in l:map (834):** used for each `a` with `r=r_a` and the places of `S` in `Q_a`; the squares `b^*` are disjoint and contained in `Q_a`. Two longest passages at a place have equally many steps, so each `b^*` contains a step of some but not all longest fillings.
- **l:entrance in l:places (888):** `xi`, `xi'` lie in `F`, so `rho>=100`. The sites `s_i`, `s_j` lie in `B(z,2M)` and the ends outside of `B(z,4M)`, so the ends are far away. `s_i`, `s_j` are nearest sites by their choice.
- **[Ti, Lemma 2] (882):** apply it to the connected set `Z^2\X` and a site of `X`. The visible boundary is exactly the set `∂X` of line 880, because `X` is connected. The lemma also covers infinite sets.
- **l:places (908, 912):** the events for disjoint `b^*` are independent. For `b^*` in `Q`, `Q` in `Q_2`: `s` visits `b`, has no end and no closed site in `Q`; so the lemma applies, and the place is a place of the set of the strands. Indeed `s_i,...,s_j` lie in one strand, and (P1) for `V(s)` implies (P1) for the subset `V(r)`, which contains `s_i`, `s_j`.
- **l:map with link sets that depend on `s` (912-914):** correct. The lemma is used for *fixed* data (partition, `Q_2`, link sets), and the sum over all data follows. The strands are the unique longest filling, so `r_a` is the set of the strands. `c_M` does not depend on `K`, so the choice of `K` is legitimate; `eps` is chosen after `K`.
- **l:longer (916):** the squares in `Q_1` are disjoint, have `K^2` sites, contain no end of `s`, and `s` is variable in them. `s` may have closed sites elsewhere; this is allowed. The lemma itself is right, including `bk<=n`.
- **l:fewclosed in l:fewclosed2 (902):** see issue 4. **l:mu(1)** with `e=(1-theta_1)eps`: right.
- **(F3):** the wedge has a critical probability smaller than 1 (Peierls argument), and the slab is `2kF+Lambda_k` with `F=Z^2x{0}`.
- **Harris:** all events are increasing in the first set, or in the open sites.
- **Independence in l:local:** the second set is independent of the first one, and `v` is a function of the first set; `S_j` does not meet `Lambda_{Rj}`.
- **l:local in l:good (956):** `B_z'=Kz+Lambda_rho`, `B_z''=Kz+Lambda_r` with the integers `rho=(3K-1)/2`, `r=(5K-1)/2`, so `r-rho=K`. The event `E^v` does not depend on the state of `v`.
- **l:good in p:geodesic:** `u_0=ceil(m/K^d)`, `v=s_i` in `B_z`; `s_{i-1}`, `s_{i+1}` lie in `B_z'` and are joined in `omega^{s_i}` with sites at distance at least `K`.
- **van den Berg-Kesten in l:low (988):** the sets `D_j={T=j+1, neighbour in A_j}` are disjoint, closed, contained in `{|x|_1<=n-1}`, and `D_j` alone is a witness for "no open path from `{|x|_1<=j-1}` to `{|x|_1=n-1}`". This event depends on finitely many sites, is decreasing, and has probability at most `q_j`.
- **l:low, l:raise, (openweak) in Theorem t:high:** use `floor(t)` in l:low; `k<=n` and `u>1` hold for large `n`.

## 3. The proofs: inequalities derived again

- **l:map:** `P(A) binom(N,m) <= (CC')^m`, `(CC'm/N)^m<=e^{-m}`, `m>=N/(eCC')-1`. Right.
- **l:entrance:** on `lambda_1` the worst case is `k=2`: `5-4a+2b<=5-2a<0`. On `lambda_2`: `5+2a-4b<=7-2b<0`, since `a<=b+1`. All sites called free are free.
- **l:places:** `81M^2R^{-3}*10R^2/M^2=810/R`; `(4R+1)^2*10^{-5}<=17*10^{-5}R^2<R^2/2000`. For `M>=100R` and large `R` one has `floor((2M+1)/(6R+1))^2>=M^2/(10R^2)`. Step 2: `(R/400)(R/5)=R^2/2000`. Step 3: at least `(R-19)/20` edges, so `|Gamma|>=R-19`; the longer arc has at least `(R-26)/2+2` sites. Step 4: a longest passage has `|K|+4` sites in `U`, and there are exactly two of them. All sites and all neighbours of `U` lie in `B(xi_0,R+103)`, and `s_i,...,s_j` in `B(xi_0,1.125R+101)`. Right.
- **t:plane at `p_c`:** `16M/K` is right (8 lines in each direction); by Markov's inequality both numbers are at most 3 times their means for some partition; `48/800<1/16`; `n/(20M^2)+2(K/M)^2<=v/16` for `n>=160K^2`; `3v/(4*81)=v/108>=ceil(n/(200M^2))` for large `n`; the number of data is at most `exp(10 n (M/K) ln K)` for large `n`. Right.
- **l:local:** for `x` in `G` one gets `x_1/2-3.5k<=x_2<=2x_1+5k`. The ends of the three paths are as printed, with `O(k)<=6k`. The union of the projections of `gamma'`, `gamma''` separates the lower left corner from the upper right corner of the square. It does not meet the region `x_1+x_2<3a/2-O(k)`, nor the part of the boundary between the end of `gamma` and the upper right corner. So the crossing is proved. Step 3: with `x_1=Rj+k+1` the coordinate `x_1` stays in `{Rj+1,...,m}`; the other bounds need only `2k<=m`. Step 4: right.
- **l:good, p:geodesic:** `2<=i_2-i_1<=b`, `m+b+b|Z|<=n` for `n>=4b`; the interior of a detour is not empty, does not meet `gamma`, and lies in its own cube `B_z''`. So the `2^{|Z|}` paths are different. Right.
- **l:low, l:raise, t:high:** the product of the `q_j` is at most `C^{m-1}e^{-cm(m-1)/2}`; there are at most `(n+1)^{ceil(k)-1}` sets with fewer than `k` sites. Right.

## 4. Machine checks (one process at a time; scripts in `/tmp/r3work`)

- **l:surgery:** all fillings enumerated before and after 623410 surgeries on boards 5x5 and 10x5 (90976 of them at two places in neighbouring squares; 211338 places with `j=i+1`, 568949 with a given end as `tau_i` or `tau_j`, 132500 surgeries with a pair `{x,x}`): no counterexample.
- **l:entrance:** all claims on free sites for 30181 sites `xi`; the statement for 34341 random paths (11075 with `y'` and `y''` on `s`): no counterexample.
- **l:places, Steps 3-4:** the tiles, the tree and `Gamma` for 399 random `*`-connected paths; the whole construction with `R=4000` for 59 synthetic paths, 13 of them with `s_{i+2}` or `s_{j-2}` next to `U`. (P1) and (P2) were tested literally and always held.
- **l:local, Step 2:** 30000 triples of paths always met. **p:geodesic:** 60 runs of the detour construction. **l:low:** the sets `D_j` in 300 configurations. **l:raise:** 4320 exact inequalities for `n<=3`. No failure.
