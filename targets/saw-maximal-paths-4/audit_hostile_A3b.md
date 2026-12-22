Curated by Paata Ivanisvili

# Second hostile audit (A3b): `saw-maximal-paths-4`, part A3 (N210, every p in (p_c,1), every d >= 2)

22 December 2026. Audited file: `constructor_A3.md`, frozen 15:14 PT, md5 4c52391051dd5d65213fe21b9e245a00. I began with `coauthor_remarks_A3.md` (md5 4e51851f739bde4fb033c8d6f3212778) and read the frozen file completely afterwards. I also read `constructor_A2.md`, `NOTE_A3.md`, `AUDIT.md`, and `check_section6.md` (for Lemma L). Not opened: `audit_hostile_A3.md`, `reader_A3.md`, all `blind_*` files of this target. I am the author of no part of this target.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1**: for every d >= 2, p in (p_c^site(Z^d),1), pi > 0 there is M such that the one-box property (Pl) has probability >= 1-pi | **VALID** |
| **Theorem 2**: for every d >= 2 and every finite law with p_c^site(Z^d) < P(w_0 = max) < 1: P(N_n <= 2^{delta n}) <= e^{-delta n} for all large n | **VALID** |
| Remark in Section 1: P(1 <= number of open paths with n sites from 0 <= 2^{delta n}) <= e^{-delta n} for the same p | **VALID** (the same proof without Lemma A; in Lemma B all sites have weight 1) |
| (Ren) for site percolation, every p > p_c | **VALID**, with Theorem A and Section 5 (b), (5.7) of Grimmett and Marstrand and Lemma L (Section 4 below) |

**Required fixes: none.** Five remarks on the wording are in Section 6. I found two inexact places in the version before the freeze; both are already corrected in the frozen file (Section 5).

## 2. Line by line

| Item | Verdict | What I checked |
|---|---|---|
| Lemma A | VALID | x in A_j has \|x\|_1 <= n-2; S_j is closed with D = j+1, so the S_j are disjoint; A_0 empty; BK for m-fold disjoint occurrence in a finite region; min = 0, max = 1 |
| Lemma B | VALID | g <= K^d m'; the chosen boxes contain none of the last K^d m' sites, so nothing is removed in them; removed sites have weight <= 1 |
| Lemmas C, D | VALID | a block of t in U_a cannot begin and end at the same site; a second block would close a cycle; closings of one place lie in its own cube; (iii): the steps that are not common to all longest fillings show the M-boxes; the constant does not contain the size of Q |
| Proof of Theorem 2 | VALID | 8d^2 pi^{1/(8*17^d)} <= 1/2 fits the count (2d)^{2v}2^v; 24d/400 < 1/16; (eps+rho)K^d = 1/20; 3/4 of the boxes remain; number of data exp(C_d n (M/K) log K) against a constant c_M that does not depend on K |
| Lemma E | VALID | both limits; \|I\| = 1; (3) uses that neighbours of S_0 have the form y+e_j; growth 2^j against (2m+1)^d |
| Lemma F | VALID | f on U and on all its neighbours; B(y,9) in R'; both paths of 16 sites |
| Lemma G | VALID | B(y,k) in B(x',D_1); no ends of s in b*; x_0 in K_0; uniqueness of the filling is used here and nowhere else |
| 4.1, (4.1)-(4.4) | VALID | (g1) asks only for sets that meet the middle cube; this is enough in (4.1), (4.4), Lemmas 1, 2, 3; no large bad *-set follows from sum e^{-2j} l^d |
| Lemma 1 | VALID | A = blocks of X with holes filled; dA in XX; a neighbour block outside A has no site of X but one of K_z |
| Lemma 2 | VALID | (a) also if no component of W \ Z_i has more than half of the blocks; (d) variance; the remark after the proof (any open cluster whose sites in w are joined to the outside of w) |
| Lemma 3 | VALID | shift of a line e_1/nu_1-nu per level, length <= sqrt(d-1); the first K_z lies below -h, the last one above 2h; \|Z\| >= \|J\|; c_1 depends on L_1 and d only |
| Lemma 4 | VALID | Efron-Stein; for d = 2: F can increase only at sites of every minimal cut; \|Z\| <= F+(F+1)(log a)^2 |
| Lemmas 5, 6, 7 | VALID | Section 3 |
| Lemmas 8, 9 | VALID | Section 3 |
| Lemma 10, 7.2 | VALID | Section 3 |
| 7.3, Lemmas H, I, 7.4 | VALID | Section 3 |
| Section 8 | VALID | no circle: delta_1 needs c_1 and C_8 only; i_0 and eta_0 come after delta_1, l after i_0, R after l, M after R; larger i_0 makes (R_{i_0}) stronger, so 2^{1-i_0} <= theta/10 can be added |

## 3. The points named in the task

**3.1 Lemma 6.** Different u_i give different pieces, so the two connections are disjoint. Menger in the block B gives two disjoint paths from {u_i,u_j} to K_1; cut at the first site in K_1 they end at two different sites; one or both may be trivial. The longer arc of the Hamiltonian cycle has at least |K_1|/2+1 sites. All new sites are in E, so in b* and not on r. The exchange concerns two landings on ONE strand; half-strands on different strands are disjoint anyway. The new filling is strictly larger, so "longest" is enough here. A half-strand cannot end inside CC: it has more sites than CC, or it ends on the inner boundary of Q.

**3.2 Lemma 7.** (a) The map u -> y_u is at most 2d to 1, because the neighbours of y_u that are used are u itself or sites in different pieces. First exits of disjoint half-strands are different sites of H on dB(v,rho+1). (b) A site of B' next to X_rho leads to new sites of X_{rho+1}, since everything on the way is in H cap B(y,rho+1). The strand through y gives |X_rho| >= rho+1, so Lemma 1 can start at rho = M_0.

**3.3 Lemma 8, lower bound for N.** x_{k+1},...,x_j are in H, x_k is in B' and by Lemma 5 in B. In case (I) the landing site can come after x_j; then it is still above Lambda_0, because the path has no site of H in Lambda_0. In case (II) the pieces are disjoint for different paths; a piece that touches the lateral side or is fat is dropped, and both kinds are rare because the pieces are disjoint. The landing sites of (I) are different (disjoint paths), those of (II) are chosen outside them (Hall).

**3.4 Lemma 8, the count.** I tried to construct a half-strand that avoids the three lists. It leaves CC (3.1). Let x' be its first site outside CC, x the site before.
- *Side:* x has a neighbour with projection outside A^-, so x is in S(CC); x = y_i is excluded by (e6).
- *Below:* y_i has level >= t_0+1, x' has level < -h <= t_0. No step jumps over a half-open layer of thickness 1, also for oblique nu. The site in the layer is in CC, so in Lambda_0, and it is on r and in G_*, so in H.
- *Above:* the levels between 2h+2 sqrt(d) and 5h+4 sqrt(d) are passed inside CC. Since z' differs from a multiple of nu by at most sqrt(d), this part of CC is contained in Pi+z'. So the half-strand contains a crossing of Pi+z', and an open site of the cut.
- *Other cases:* a half-strand that enters Pi+z' and returns, or that wanders in CC, must still leave CC in one of the three ways; a half-strand that is cut at floor(ell/2) sites is longer than |CC|.
A site can be on two lists; the bound uses the sum of the three numbers. Hence 2N <= F'+(small), N >= F-(small), and F' and F differ by delta_1 a^{d-1}. No configuration escapes. The surplus must be small against c_1 only, so no information on a flow constant is needed.

**3.5 Mixed regions.** Lemma 8 speaks about flat interfaces only. A region where both phases have positive share on many scales is excluded by Lemma 2 together with the bound C_d l^{d-1} for the number of contacts (Lemma 7 (a)): at scale 2^{-i} there are at most C 2^{i(d-1)} mixed cubes.

**3.6 Lemma 9.** The crossings are prolonged into K_0 through the open rim of P; different crossings have different last sites in the layer tau = 1. The level -D_2 lies in K_0, so it contains no site of H and no site of r. So a half-strand can leave CC only through the sides or through Pi+z'. Lemma 1 is used at levels >= h/2 only. The flow F(Pi) depends on sites outside P only, so Lemma 3 can be applied before the pattern is inserted.

**3.7 Lemma 10.** Lemma 2 is used for fixed kappa and fixed scales only: kappa and i are fixed before j -> infinity; the constants c(kappa) are deterministic and do not depend on the scale. The probabilistic input is the finite list (R_{i_0}); i_0 and eta_0 come from the deterministic lemma. The perimeter bound is uniform in i. |XX| and |U \ XX| are positive, so the reduced boundary in U is not empty. In 7.2 the interface lies at level about -h/4, H is small below -h/2 and B' small above 0.

**3.8 Regular places.** (T1) is a statement about the i.i.d. configuration with everything that occurs in it, patterns included; so no conditioning is hidden there. "Regular next to xi" depends on sites outside P only. Inserting P does not separate sets that were joined, because the open sites of P in B(v,10l) are connected (T is far away). New members of the large cluster outside P lie within (log l)^3 of P. The corridor needs 3 log M places, each regular with probability close to 1, finite range: probability >= M^{-1/2}, against (M/log M)^d disjoint positions. Gamma contains at least 2 log M places of the corridor, so it is not enclosed by a small set. In case (alpha) near P the statements are used for the actual configuration, in case (beta) for sets outside P; I checked (H1)-(H3) in both cases. For i >= 1 in case (beta) U_{v_i} has distance >= l_1 from P, so a site of G_* in U_{v_i} is in the large cluster directly; for i = 0 the crossing at v_0 is used.

**3.9 The chain.** One step changes both numbers by at most theta l^d/100, both cannot be >= delta_2 l^d, their sum is >= 0.9 theta l^d; so the small phase stays the same. At v_0 it is H (Lemma 9), at v_q it is B' (Lemma 7 (b)). This is a contradiction.

## 4. (Ren) for site percolation

I read the text of Grimmett and Marstrand (first author's page). They "work throughout this paper with ... site percolation on the d-dimensional hypercubic lattice" (p. 440). Theorem A, Section 5 (b) and (5.7) agree with the quotations. (5.7) has a short proof there. (b) is deduced there from earlier work and p_c = p_c(slab). It also has a direct proof: choose a slab {0 <= x_1 <= k} that percolates at p; let h > 0 be the probability that a site of its first layer is joined to infinity in it. Each time the cluster of 0 reaches a new disjoint translate of this slab for the first time, it is joined to infinity there with probability >= h, independently of the past. So P(0 is joined to {x_1 = m}, finite cluster) <= (1-h)^{m/(k+1)-1}; the same for the other 2d-1 directions.

*Lemma L* (Appendix): I checked it line by line. VALID. (1) The wedge is connected and its closed cuts at distance t have at least ct sites. (2) The union of the two paths from t separates 0 from the end of the first path in the square, since x_1+x_2 >= 3s/4-O(k) on it; projected lattice paths that cross share a site; the extra sites over this site are independent of its choice. (3), (4) A bounded number of moves, Harris. (5) A_{j+1} is contained in A_j, and S_j is independent of the cube inside. The cubes in 4.1 have even sides (L is a multiple of 40) and a common centre, margin L/5.

*Why (5.1) must not be quoted.* The source states it for all x with a constant that depends on p only. For fixed m and |x| -> infinity it fails: some cross-section of the tube between 0 and x is completely closed with probability -> 1 (`code_audit_A3b/tube_51.txt`; d = 3, p = 0.5, m = 1: probability 0.86 for |x| = 1000). The frozen file does not use it.

*d = 2:* a *-connected closed set that separates two connected sets of diameter >= L/20 in the box has diameter > L/100. Correct.

## 5. Differences between the versions

In the version before the freeze (5.1) was used, and (4.4) was required for all v with |v-lk| <= 2l although "typically" was shown for one v without a rate. In the frozen file Lemma L replaces (5.1), and (4.4) is required for the finitely many v in l_1Z^d only. (In fact (4.4) follows from (P) alone: all *-components of bad blocks have fewer than d log l blocks, so the sets f(Z) have at most C(log l)^2 blocks, and from every block one reaches a block outside all of them within this distance.)
Compared with the remarks, the frozen file is more precise in Lemmas 8, 9 (hypotheses H1-H3), in 7.3 and in Lemma I, and it contains the complete proof of Theorem 2 without the equivalence with (Sat).

## 6. Remarks on the wording (optional)

- w1. (4.4): W should be the cube of the blocks z with b_z^+ in B(v,10l).
- w2. 7.1: add that a site of the large cluster in w is joined to distance (log l)^3, so by (b) it is in the infinite cluster except for a share o(1); then the ergodic theorem applies.
- w3. Lemma 6: the new filling is larger. So Sections 5 to 7 show more: in a typical box the strands come close to K_0 for every *longest* open filling; uniqueness is needed only in Lemma G.
- w4. 4.1, d = 2: an open crossing of a cube of side L/10 has diameter L/10-1; use the statement for diameter >= L/20.
- w5. Section 11, "Proof in brief": say that B has a positive share next to the reservoir (the same count at its face) and that along a chain of boxes from there to the path the share of B and H changes in small steps; "so somewhere it is flat" refers to a box in which both have a positive share.

I did not check `saw-maximal-paths-5`, which Section 10 mentions.

## 7. Tests (evidence only), `code_audit_A3b/`

- `links_test.py`, d = 2, 3: random open sites, a solid cube K_1, ARBITRARY strands. Lemma 5 for all contacts; the exchange of Lemma 6 carried out explicitly for 2620 pairs of landings (2025 connections through pieces), always a valid filling with more than ell new sites; the "Paths" part of Lemma 8 for 2692 disjoint crossings and all pairs of layers (19793 landings of kind (I), 4736 crossing pieces). No failure.
- `perimeter_test.py`: Lemma 7 (a) for all balls in which its premise holds (58128 balls with prepared strands, 44306 with arbitrary strands; 1473 and 5205 of them with contacts), largest quotient 1.5 against 3d; the growth step of (b) in 996 cases. No failure.
- `plate_geometry.py`, d = 2, 3, 4, 5: oblique plates; the part of CC at the levels of Pi+z' is in Pi+z'; every random walk from CC \ S(CC) that leaves CC meets one of the three lists; the constants in |S(Pi)|, |S(CC)|, |Pi| are bounded. No failure. (A first run with h < 4 sqrt(d) violated 5h+4 sqrt(d) <= 6h; this was a wrong parameter in the test.)
- `flow_plate.py`, d = 3, maximal flows through oblique plates and their translates, p = 0.36, 0.45, 0.6: F/a^2 is about 0.013, 0.06, 0.195 for a = 16, 28, 44 and all normals tried; the mean of |F-F'|/a^2 falls from 0.0092, 0.0142, 0.0215 (a = 16) to 0.0017, 0.0026, 0.0056 (a = 44). This agrees with Lemmas 3 and 4.

## 8. Novelty

**NEW AS FAR AS I CAN TELL.** Two searches (22 December 2026) found no paper on the number of maximal or of open self-avoiding paths of fixed length with an exponential probability bound. Known and different: the directed case (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius 2020; the non-directed case is called "very likely" there); growth rates of the number of open self-avoiding paths (Lacoin, arXiv:1203.6051). Nearest in spirit: a greedy lattice animal in a large box meets every box of the largest component of good boxes (Hammond, arXiv:math/0411459, Theorem 1.1; animals, not paths, and no counting); it would be fair to cite it next to w3.

## 9. Wording that I accept on the sheet

\textbf{Theorem (every dimension, the largest value percolates).} \emph{Let $d\ge2$ and $p_c^{\mathrm{site}}(\Z^d)<p<1$. Then there are $\delta>0$ and $n_0$, which depend on $d$ and on the law of $\omega_0$, with $\P(|\Pi^{(n)}_{\max}|\le2^{\delta n})\le e^{-\delta n}$ for all $n\ge n_0$. In particular, if the sites of $\Z^d$ are open independently with probability $p$, then the number $\mathcal N_n$ of open paths with $n$ sites that start at $0$ satisfies $\P(1\le\mathcal N_n\le2^{\delta n})\le e^{-\delta n}$ for all $n\ge n_0$.}

It contains Theorem 6, Theorem 7 for $p>p_c^{\mathrm{site}}(\Z^d)$, and Theorem 5 except for its last sentence (constants that depend only on $d$ for $p$ close to $1$). With Theorems 1, 3 and 7 the state of the problem is: *the conjecture is proved in every dimension $d\ge2$ for every finite law with $\P(\omega_0=\max\Theta)\ne p_c^{\mathrm{site}}(\Z^d)$, and also at $p_c^{\mathrm{site}}(\Z^d)$ for $d=2$ and for $d\ge d_0$. Open: $\P(\omega_0=\max\Theta)=p_c^{\mathrm{site}}(\Z^d)$ for $3\le d<d_0$; the point-to-point version; explicit constants.* 

"Proof in brief" of Section 11 is correct with w5. A version with w5, for the main ideas on the sheet:

As for Theorem~6 it is enough that in a typical large box every open path $\pi$, whose pieces are the unique longest system of disjoint open paths with the same ends, has a step to which a room of $18$ sites can be attached without contact to other sites of $\pi$. A typical box contains a very large cube $R$ of open sites with a small closed cube in its middle. If $\pi$ comes close to the inner part of $R$, it comes close to the middle of a face of the closed cube, and there is such a step, as for Theorem~6. Otherwise $R$ is a reservoir: two sites of $\pi$ that are joined to $R$ by disjoint open paths outside $\pi$ are very far apart on $\pi$, since the detour through $R$ would be longer. Let $B$ be the set of the open sites that are joined to $R$ outside $\pi$ by two disjoint paths, together with the open pieces that hang on $B$ and do not touch $\pi$, and let $H$ be the rest of the large open cluster; $H$ contains $\pi$. Near $\pi$ the set $H$ has a positive share of the sites, near $R$ the set $B$ has one, and in a box of side $l$ there are at most $Cl^{d-1}$ contacts between $B$ and $H$. So in some box between $R$ and $\pi$ both have a positive share, and there the interface is almost flat on some large scale. Through a flat plate $F$ disjoint open paths lead from $B$ to $H$, where $F$ is the size of a minimal cut. Almost all of them give different sites of $\pi$ that are joined to $R$ by disjoint paths, and from each of these sites two pieces of $\pi$ must leave the neighbourhood of the plate, through $H$. So almost $2F$ disjoint open paths cross a translate of the plate, whose minimal cut has about the same size $F$. This is a contradiction. The input from percolation is the theorem of Grimmett and Marstrand \cite{GM90}.

Final version: 22 December 2026, 15:20 PT (first version 15:18 PT).
