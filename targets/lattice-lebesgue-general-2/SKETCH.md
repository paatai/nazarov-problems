Curated by Paata Ivanisvili

# SKETCH — N223, second general attempt (constructor A)

Started 22 December 2026, 04:17 PT. This sketch: 06:20 PT. Main problem of the task: N223 (only problem of the task).

Notation as on the sheet: $\|A\|=\int_{\mathbb T^n}\lvert\sum_{k\in A}e(k\cdot x)\rvert dx$, (Q*$_n$) = the lattice statement ($Q_N\subset R\subset[-CN,CN]^n\Rightarrow\|R\|\ge c(C)\ln^nN$).

## Ideas tried, and how they fail or survive

1. **Counterexample among open sets by scale separation** (dust at scale $1/N_j$ for each $N_j$, each piece an open neighbourhood of a lattice pattern). *Fails.* A dust piece built for $N_j$ becomes, at every later scale $N_k\gg N_j$, a family of fat blobs, and the norm of (blob pattern) is at least (norm of one blob) x (norm of the pattern), so it only adds. A counterexample at a sequence of scales would need the lattice statement to fail in a robust form (for all supersets of $Q_N$ and of finitely many given squares).
2. **General lower bound growing faster than $\ln N$ for all $W$, by fibres (Hanson) and restriction to cosets.** *Fails, with a precise reason.* If $\|R\|\le K\ln N$, then for every $q\le N^{1/2}$ each class mod $q$ meets $\ge\sigma N$ junk columns. Ranking the columns by the moduli $q_i=N^{i\delta}$ they still "fill" gives nested families; each stable level contributes only about $\delta\ln N\cdot\ln(1/\delta)$, and the number of levels is at most $1/(2\delta)$; so the method stops at $O(\ln N)$. One would need the inverse Littlewood theorem (as on the sheet).
3. **Positive measure instead of interior points.** *Settled, trivially negative:* $W=[0,1]^n\setminus\mathbb Q^n$ has measure 1 and empty interior, and $NW\cap\mathbb Z^n=\emptyset$ for every integer $N$. A closed set of positive measure without rational points does the same.
4. **Robust localization at one boundary piece, without exposedness.** *Survives; chosen target.* The multiscale localization of `lattice-lebesgue` (Theorem A there) uses frequency boxes $\{\|t_1\|\asymp2^{-a},\|t_2\|\asymp2^{-b}\}$. A lattice quadrant is seen on every box. A straight edge is seen exactly on the boxes with $2^{b-a}\asymp$ slope. A curved arc has all slopes near a point with horizontal tangent, so for $\asymp\ln^2N$ pairs $(a,b)$ there is a point of the arc whose tangent matches the box, and the arc is flat there at that scale. Junk of small density changes each box by at most (density)$^{1/2}$. So one curved arc, perturbed by thin junk, gives $\ln^2N$, wherever it lies and whatever $W$ is elsewhere.

## Target

- **Lemma E** (matched slanted edges are certified on the boxes), **Theorem X** (lattice form: quadrants and matched edges with small weighted density), **Theorem Y** (geometric form: one $C^2$ arc with non-zero curvature and rational tangent direction, junk of small density in bands along the arc $\Rightarrow$ (N) for $n=2$).
- **Example:** a disc with exponentially thin cusps, inwards and outwards, attached at a dense set of points, at all scales. This is the "model case" named as open on the sheet (for a curved base). None of the earlier results applies: every exposed point may be a cusp tip, and the junk has positive area.

## What stays open

(Q*$_2$) and the conjecture for general $W$: a counterexample must have junk of positive band density, at most pairs of scales, along every curved arc and at every corner with rational sides.
