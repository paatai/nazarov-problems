Curated by Paata Ivanisvili

# Report R1 on Part I (lines 62-126 as far as needed, 162-238, 240-331, 332-383, 384-513)

## Verdict

All numbered statements of this part (Lemmas l:changes, l:longer, l:conc, l:few, l:mu, l:stairs, Theorem t:ball,
Lemmas l:rooms3, l:reflect, l:reduction, l:lagrange, l:flex, l:insert, l:many, l:typical, and Theorem t:low) are true
exactly as printed, together with the standing assumptions of their sections. The proofs prove them. At every place
where one of them is applied the hypotheses hold.

FATAL: 0. MAJOR: 1 (only by the letter: one unnumbered sentence of the running text is false as printed in a case that
the paper never uses). MINOR: 2.

## Issues

### 1. MAJOR by the letter, harmless in effect. Line 166 (Section 2.1)

Old text:

> Whether $s$ can be changed in $Q$ depends only on the weights in $Q$ and on the following data: these blocks, as paths without orientation; for each block the sites of $s$ next to it; and the information which block contains the first or the last site of $s$. Indeed, a change replaces each block by another path in $\into Q$ with the same number of sites that can be attached to the same sites.

This is false if the whole path lies in $\into Q$. The definition of a change requires $t_1=s_1$, and the listed data do
not say which end of the block is $s_1$.

Counterexample, for every $d\ge2$ and $Q=B_3$, so $\into Q=B_2$. Let $\omega_{e_1}=0$ and let all other weights be $1$.
Let $s=(0,e_1)$ and $\tilde s=(e_1,0)$. For both paths the data are the same: one block $\{0,e_1\}$ without orientation,
no sites next to it, and this block contains the first and the last site.
- $s$ cannot be changed in $Q$: $t_1=0$, and $t_2\ne e_1$ is a neighbour of $0$ with weight $1\ne\omega_{e_1}$.
- $\tilde s$ can be changed in $Q$: take $t=(e_1,2e_1)$, with the same weight $0+1$.

If one reads "the sites of $s$ next to it" without the information to which end they are attached, then the sentence also
fails for a block that contains only the first site. Example: $d=3$, $Q=B_3$, $u=(1,1,1)$, $\omega_{(1,0,0)}=0$ and all
other weights $1$. The path $((0,1,1),(0,0,1),(1,0,1),u)$ can be changed to $((0,1,1),(0,1,0),(1,1,0),u)$, and the path
$((1,0,1),(0,0,1),(0,1,1),u)$ cannot be changed.

New text (it repairs both cases; the last sentence now also contains the condition on the first site):

> Whether $s$ can be changed in $Q$ depends only on the weights in $Q$ and on the following data: these blocks, as paths without orientation; for each block the sites of $s$ next to it; and the first and the last site of $s$, if they lie in $\into Q$. Indeed, a change keeps the first site of $s$ and replaces each block by a path in $\into Q$ with the same number of sites that can be attached to the same sites.

Why the new text is true: a block with a site next to it at both ends can be passed in either direction, so its
orientation does not matter. If the first site (or the last site) is known, then the direction in which its block is
passed is known. A computer search over short planar paths with random weights (all paths with at most $5$ sites near a
ball and near a square $Q$, and samples with at most $6$ sites for irregular sets $Q$) found many pairs of paths that
contradict the old text and none that contradicts the new text.

Consequences for the paper: none. In \eqref{e:Xdiff} (lines 440-444) both paths start at $0$ and neither ends in
$\into{Q'}$, and the steps at all sites of $\into{Q'}$ agree. In Part II (lines 715 and 741) both ends of the paths lie
outside of the square. No other line has to be changed.

### 2. MINOR. Line 184 (proof of Lemma l:longer)

The proof speaks of "the last $bk$ sites of $s$" and later removes up to $bk$ sites. This needs $n\ge bk$, which is true
but is not said.

Missing argument: every $Q_j$ contains a site of $s$. Suppose that $s\cap Q_j=\emptyset$ and that $s'$ is a variant of $s$
in $Q_j$. Every step of $s'$ with an end outside of $Q_j$ is a step of $s$, so both its ends lie outside of $Q_j$. Since
$s'$ starts outside of $Q_j$, it never enters $Q_j$. So it has the same sites, steps and first site as $s$, hence $s'=s$,
a contradiction. Therefore $n\ge m\ge2bk$.

Old text:

> Let $k=\lfloor m/(2b)\rfloor$. At most $bk\le\frac m2$ of the sets $Q_j$ contain one of the last $bk$ sites of $s$.

New text:

> Let $k=\lfloor m/(2b)\rfloor$. Every set $Q_j$ contains a site of $s$, since otherwise $s$ has no variant in $Q_j$. So $bk\le\frac m2\le n$. At most $bk$ of the sets $Q_j$ contain one of the last $bk$ sites of $s$.

### 3. MINOR. Line 389 (missing words)

"Of them" refers to the balls in which $s$ can be changed. A site belongs to at most $\abs{B_M}$ of these balls, in
general not to exactly so many (for example if $X(s)=0$). The conclusion $X(s)\le\abs{B_M}\abs s$ is correct.

Old text:

> and a site belongs to $\abs{B_M}$ of them.

New text:

> and a site belongs to at most $\abs{B_M}$ of them.

## Statement by statement: what was tried

- **Definitions (lines 64-95).** One site: $t_1=s_1$ forces $t=s$, so nothing can be changed, as it should be. First or last
  site in $\into Q$, empty $\into Q$, path that does not visit $\into Q$: consistent. "If $s\in\Pi_n$, then $t\in\Pi_n$" is right.
- **l:changes.** $k=0$, $n=1$, first or last site in one $\into{Q_j}$, blocks with one site, sites in $Q_j\setminus\into{Q_j}$:
  true. The step from $s^I_i$ to $s^I_{i+1}$ is right also if $s_{i+1}\in Q_j\setminus\into{Q_j}$, because then
  $t^j_{i+1}=s_{i+1}$.
- **l:longer.** $m=0$, $k=0$, closed sites of $s$ in $Q_j$, sets that $s$ does not visit (they cannot occur, see issue 2):
  true. The removed sites lie outside of $Q_1,\dots,Q_k$, so the paths $t^I$ remain different.
- **l:conc.** $u=0$, $f_s$ with fewer than $m$ weights: true. (Only $S\ne\emptyset$, $b>0$ and $m\ge1$ have a meaning.)
- **l:few.** $n=1$, $l=0$, empty red paths ($r_i=0$; the hypothesis for $r=0$ gives $C_0\ge1$), $p'=0$: true for all $n\ge1$.
- **l:mu.** Small $k$ is covered by the constant $C$. All three parts are true.
- **l:stairs.** $d=2$ (then $\varrho=0$), sites with coordinates $0$, several equal maximal coordinates: true for $m\ge m_0$.
  The condition $m\ge m_0$ is needed, and it is in the statement: for $d=2$, $m=2$ the property would require at least
  $\abs{L_2}-\abs{L_1}=4$ disjoint staircases, each with at least $3$ sites on $L_2$, but $\abs{L_2}=8$.
- **t:ball.** Last site outside of $B_M$; on $L_M$ as the end of a piece; on $L_M$ as a block with one site; inside of
  $B_{M-1}$; only one piece (no link is needed); exactly two live ends at the start (no link is needed); all sites of $L_M$
  are live ends; $r$ is only the step $\{g_1,g_2\}$: true. The hypothesis that the first site lies outside of $B_M$ is used
  (the first block is a piece), and it is in the statement. A block with one site outside of $B_{M-1}$ lies on $L_M$, so
  dropping it does not contradict (1).
- **l:rooms3.** $g_1$ or $g_2$ in a corner of $D$, $d=2$ (only one $y$) and $d\ge3$: true. The construction works for all
  $K\ge19$. For $r=\cZ$ without the step $\{g_1,g_2\}$ the application in Section 5 needs exactly what is stated.
- **l:reflect.** First or last site of $s$ equal to $w_j$ or $w_j'$, direction from $d_j'$ to $d_j$, $d\ge3$: true. A block
  that consists only of $d_j$ is impossible, because $d_j$ has only one neighbour among the sites of $s$ outside of $R_j$.
- **l:reduction, l:lagrange.** True. $\E X(\sigma)$ is finite, because $hX(\sigma)\le L_0-L$ and both variables are integrable.
- **l:flex, l:insert.** True for every $n\ge1$, for maximisers that end in $\into Q$, on the sphere of $Q$ or outside of $Q$.
  The condition $0\notin Q$ is needed for Theorem t:ball; it is a standing assumption since line 436. The size of $M$
  depends only on $d$ and $\mu$, although $h$ depends on $M$, because only $2(4M+1)^dh<1$ is used.
- **l:many.** One site, paths that do not start at $0$, balls that contain $0$: true for all paths.
- **l:typical, t:low.** True; both conclusions of t:low are proved with the same $M$.
- **Corollary c:open** follows literally from Theorems t:plane, t:low and t:high.

## Applications

| line | applied | hypotheses |
|---|---|---|
| 205, 233, 399 | l:conc | $m=n$, $b=1$ for $M_n$; $m=(4M+1)^dn$, $b=2$ for $M_n^h$: hold |
| 237 | l:few | open sites, $\mathbb G=\Z^d$, $p<\pc(\Z^d)$: hold |
| 310 | l:stairs | only on levels $m\ge m_0$, also in the second of two steps and until $D^+\supset B_{m_0}$ is reached: hold |
| 327, 350 | Menger | the graphs are $2$-connected, both pairs of end sites consist of different sites, trivial paths are allowed: hold |
| 385 | l:rooms3 | $g_1$, $g_2$ are neighbours on the boundary of $D$, side $2N+1$: hold |
| 403 | l:changes | $s\in\SAW_n$, disjoint balls: hold |
| 436 | t:ball | first site $0\notin Q$, $s$ visits $\into Q$, $r$ runs in $D$ from $g_1$ to $g_2$: hold |
| 455 | l:reflect | $0\notin Q$, last site not in $N_j$, $s\cap N_j=\cZ\cap N_j$: hold |
| 465 | l:flex | for $\omega'$, after it has been shown that the maximiser visits $\into Q$: hold |
| 505-513 | l:insert, l:many, l:typical, l:lagrange, l:reduction | $0\notin Q$ for l:insert, all balls for l:many, at most $\abs{B_M}$ balls subtracted: hold |

I also looked at the places in Parts II and III where l:few, l:longer, l:reflect and l:mu(1) are used (lines 676, 751,
784, 902, 916). Their hypotheses hold there.

## Proofs

Every inequality of the part was derived again. In particular the following are right:
- the counting and the choice of $a$ in l:few; the subadditivity argument in l:mu(1);
- in l:stairs: the levels, the shares $p_j(x)$, the bounds $1-\frac1{2\bar d}$, $1$, $1-\frac1{4\bar d^2}$, $1$, $1$ on the
  levels $1,\dots,5$, the factor $1+C\tau^{-m/d}$ for coordinates near $0$, and the rounding of the flow;
- in t:ball: \eqref{e:valid}, the number $3k_1$ of used sites, the degree $4d-2$, the bound $8d-3$, $N_0-2\le24dk$ and
  \eqref{e:fewer}, the end of the construction in both cases;
- in l:rooms3: all distances, and that no connecting segment meets a box $N_j$;
- \eqref{e:price}, \eqref{e:sprime}, \eqref{e:Xdiff}, both cases in l:flex, the chain in l:insert, the double counting in
  l:many, the constants in l:typical, and the resampling in the proof of t:low.

## Computations (one process, files in /tmp/r1_check)

- Line 166: the first counterexample was confirmed for $d=2,3,4$, the second one for $d=3$; the old and the new data were
  compared as described in issue 1.
- l:stairs: disjoint chains as in the proof exist, and the conclusion of the lemma holds literally, for $d=2$,
  $6\le m\le40$; $d=3$, $11\le m\le30$; $d=4$, $m=17,18$. The bounds of the flow on the five levels were confirmed in exact arithmetic for $d\le7$ (for a bounded range of
  the numbers $t_j$). For $d=3$ the largest load of the flow tends to $1$ exponentially fast ($1.0006$ for $m=600$).
- t:ball: the construction was carried out literally, with all assertions of the proof tested: $d=2$, $M\le200$; $d=3$,
  $M=216$ completely and $M=40$ until at most two live ends were left; full and partial occupation of $L_M$, Cases E and I.
  For real lattice paths in the plane ($M=64,80$) properties (1) and (3) and $s'\cap D=r$ were checked for all four positions
  of the last site.
- l:rooms3: the closed path was constructed and all properties were checked for $d=2$, $19\le K\le59$ and all pairs $g_1,g_2$,
  and for samples of pairs with $d=3$ ($K\le41$) and $d=4$ ($K\le21$), corners included.
