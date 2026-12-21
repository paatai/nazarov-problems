# Blind reconstruction B — N196, claims M1–M5 (FIID perfect matchings of Cayley graphs)

**Mode.** Blind reconstruction, level 1 (statements only). Written on 2026-12-20 (Pacific).

**Sources used.**
- The N196 sheet `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex`.
- `targets/fiid-matchings/blind_statements_B.md` (statements M1–M5 and the reading rules).
- `targets/fiid-matchings/blind_reconstruction_A.md`, used only for the statement of J1, which is applied
  without proof as permitted. Every other lemma used below is proved here.
- Published papers and preprints, downloaded to /tmp. Every theorem cited by number was read in the primary text:
  - Bowen–Kun–Sabok, arXiv:2106.01988 (Thm 1.4, Question 1.5, Def. 5.1, Prop. 5.2, Lemma 9.1, Prop. 9.7);
  - Conley–Gaboriau–Marks–Tucker-Drob, arXiv:2104.07431 (Thm 2.1, Lemma 2.10);
  - Csóka–Lippner, arXiv:1211.2374 (Thm 1.1);
  - Weilacher, arXiv:2104.14646 (Thm 2, Prop. 1);
  - Bencs–Hrušková–Tóth, arXiv:2101.12577 (§6);
  - Bartholdi–Kaimanovich–Nekrashevych, arXiv:0802.2837 (Thm 1.2, Example 1.6);
  - Bartholdi–Pochon, arXiv:0712.4005 (Thm 1);
  - Bartholdi–Grigorchuk–Šunić, *Branch groups*, arXiv:math/0510294 (§1.6).
- Also consulted:
  - Lyons–Nazarov, arXiv:0911.0092;
  - Timár, arXiv:0909.1090;
  - Bowen–Girão–Jardón-Sánchez–Terlov, arXiv:2509.15000;
  - Kun–Tóth, arXiv:2512.17071;
  - Bernshteyn–Bowen–Weilacher, arXiv:2606.11558;
  - Murray, arXiv:2501.07352.

**Files not opened.** In `targets/fiid-matchings/` I opened only `blind_statements_B.md`,
`blind_reconstruction_A.md`, this file and `code_blind_B/`. In particular these were not opened:
- `constructor_A.md` and `constructor_B.md`;
- `code_B/`;
- `audit_hostile_A.md` and `audit_hostile_B.md`;
- every `code_hostile_*` folder;
- `AUDIT.md`.

**Code.** `targets/fiid-matchings/code_blind_B/`.
- `m5b_slabs.py` gives the exact certificates for M5(b).
- The `m2_*.py` scripts run checks of the M2 local lemma. They support it but are not part of the proof
  (Section M2.8).

## Verdicts

| Claim | Verdict |
|---|---|
| M1 (two finite subgroups; kagome lattice) | **VALID** |
| M2 (every Cayley graph of p3) | **VALID**: new complete proof (local lemma + connected toast, §M2) |
| M3 (two generators of order 3; Fabrykowski–Gupta and Gupta–Sidki facts) | **VALID** |
| M4 (two-ended groups: (a) $\mathbb Z$-type with $\lvert\Delta\rvert$ odd, (b) $D_\infty$-type) | **VALID** |
| M5 (slab criterion; the $\mathbb Z\times A_4$ example) | **VALID**; $P\cap\{1,2,3,4\}=\{2,3,4\}$ (exact) |

No claim is NOT RECONSTRUCTED.

**Side findings.**
1. M1 settles both examples that the "What remains open" paragraph of the N196 sheet lists:
   - the kagome lattice;
   - the triangular lattice viewed as $\mathrm{Cay}(\langle a,b,c\mid a^3=b^3=c^3=abc=1\rangle,\{a^{\pm1},b^{\pm1},c^{\pm1}\})$.
     Take $A=\langle a\rangle$, $B=\langle b\rangle$; $\langle a,b\rangle$ is the whole group because $c=(ab)^{-1}$.
2. M1 and M2 together show that **every** Cayley graph of the wallpaper group p3 has an FIID perfect matching.
   This answers BKS Question 1.5 for every Cayley graph of this amenable, non-abelian, one-ended group.

---

## 0. Conventions and elementary lemmas

**0.1. Setting.**
- $\Gamma$ is finitely generated and $S\subseteq\Gamma\setminus\{1\}$ is finite, symmetric and generating.
- $\mathrm{Cay}(\Gamma,S)$ has the edges $\{g,gs\}$, and $\Gamma$ acts by left multiplication. Labels:
  $\Omega=[0,1]^\Gamma$ with product Lebesgue measure $\mathbf P$ and $(\gamma\omega)_g=\omega_{\gamma^{-1}g}$.
- $\Omega_0\subseteq\Omega$ is the set of labellings with pairwise distinct values. It is Borel, invariant and
  conull. The action on $\Omega_0$ is free: $(\gamma\omega)_\gamma=\omega_1\neq\omega_\gamma$ for $\gamma\neq1$.
- All factors are built on an invariant conull Borel set $\Omega'\subseteq\Omega_0$ and set to $\emptyset$ elsewhere,
  so they are equivariant everywhere.

**0.2. Choosing by labels.** Let $\omega\in\Omega_0$ and let $\mathcal C$ be a finite nonempty set of finite edge
sets, or of points, defined from the graph.
- To "choose by labels" means: encode each candidate by the decreasingly sorted list of the labels it involves,
  then take the lexicographically largest encoding. For an edge set, encode each edge as the pair (larger label,
  smaller label) of its endpoints.
- Distinct candidates have distinct encodings. Left multiplication by $\gamma$ carries $(\omega,\mathcal C)$ to
  $(\gamma\omega,\gamma\mathcal C)$ and preserves labels, so the choice commutes with the action.
- The choice is Borel in $\omega$ whenever $\mathcal C$ is determined by finitely many coordinates.

**0.3. Lemma T (transport).** Let $\varphi:H_1\to H_2$ be an isomorphism with $\varphi(T_1)=T_2$, and let $M_1$
be an $H_1$-FIID perfect matching of $\mathrm{Cay}(H_1,T_1)$. Then $M_2(\omega):=\varphi(M_1(\omega\circ\varphi))$
is an $H_2$-FIID perfect matching of $\mathrm{Cay}(H_2,T_2)$.

*Proof.*
1. $\varphi$ maps $\{h,ht\}$ to $\{\varphi(h),\varphi(h)\varphi(t)\}$, so it is a graph isomorphism.
2. $\omega\circ\varphi$ is i.i.d. uniform.
3. For $\gamma\in H_2$: $((\gamma\omega)\circ\varphi)_h=\omega_{\gamma^{-1}\varphi(h)}=(\varphi^{-1}(\gamma)\cdot(\omega\circ\varphi))_h$.
   Hence $M_2(\gamma\omega)=\varphi(\varphi^{-1}(\gamma)M_1(\omega\circ\varphi))=\gamma M_2(\omega)$. $\square$

**0.4. Lemma F (finite groups).** Let $H$ be finite and suppose $\mathrm{Cay}(H,T)$ has a perfect matching $M_0$.
Let $m(\omega)$ be the vertex with the largest label. Then $M(\omega):=m(\omega)M_0$ on $\Omega_0$ is an $H$-FIID
perfect matching.

*Proof.* We have $m(\gamma\omega)=\gamma m(\omega)$, and left multiplication is a graph automorphism. $\square$

**0.5. Coset sections.** Let $H\le\Gamma$ be finite.
- Put $Y_H:=\{\omega\in\Omega_0:\ \omega_1>\omega_h\ \forall h\in H\setminus\{1\}\}$.
- For $\omega\in\Omega_0$ and a left coset $C=gH$, let $h_C(\omega)$ be the element of $C$ with the largest label,
  and put $y_C(\omega):=h_C(\omega)^{-1}\omega$.

Then:
- (i) $y_C(\omega)\in Y_H$, because $(h^{-1}\omega)_x=\omega_{hx}$ and $h_CH=C$.
- (ii) $C\mapsto y_C(\omega)$ is a bijection from $\Gamma/H$ onto $Y_H\cap\Gamma\omega$.
  - Injectivity follows from freeness.
  - Surjectivity: if $\gamma\omega\in Y_H$, then $\omega_{\gamma^{-1}}>\omega_{\gamma^{-1}h}$ for all
    $h\in H\setminus\{1\}$. So $\gamma^{-1}=h_C(\omega)$ for $C=\gamma^{-1}H$, and $y_C(\omega)=\gamma\omega$.
- (iii) $y_{\gamma C}(\gamma\omega)=y_C(\omega)$, because $(\gamma\omega)_{\gamma x}=\omega_x$ gives
  $h_{\gamma C}(\gamma\omega)=\gamma h_C(\omega)$.

Consequences:
- A $\Gamma$-invariant adjacency on $\Gamma/H$ (or on $\Gamma/H\sqcup\Gamma/K$) transfers to a Borel graph on
  $Y_H$ (resp. $Y_H\times\{H\}\sqcup Y_K\times\{K\}$) whose components are copies of the coset graph.
- Its connectedness relation is the restriction of the orbit relation, so it is measure preserving for the
  restricted measure.
- Conversely, by (iii), a Borel structure on the section (a subforest, a toast, a partition, a choice) induces on
  $\Gamma/H$, for each $\omega$, a structure $\Sigma_\omega$ with $\Sigma_{\gamma\omega}=\gamma\Sigma_\omega$.
- If a property holds for $\mu$-a.e. point of the section, it holds on every orbit of an invariant conull set.
  The saturation of a null set under a countable measure-preserving equivalence relation is null.

**0.6. Total ergodicity.** If $H\le\Gamma$ is infinite, the $H$-action on $(\Omega,\mathbf P)$ is mixing, hence
ergodic.

*Proof.*
1. Let $E,F$ be cylinder events depending on finite coordinate sets $I,J$. Then
   $\mathbf P(hE\cap F)=\mathbf P(E)\mathbf P(F)$ unless $hI\cap J\neq\emptyset$, i.e. unless $h\in JI^{-1}$,
   a finite set.
2. Approximating by cylinders, this gives $\mathbf P(hE\cap F)\to\mathbf P(E)\mathbf P(F)$ as $h\to\infty$ in $H$,
   for all measurable $E,F$.
3. If $E$ is $H$-invariant, then $\mathbf P(E)=\mathbf P(E)^2$. $\square$

---

## M1 — VALID

**Claim.**
- Let $A,B\le\Gamma$ be finite with $\langle A\cup B\rangle$ infinite. Then every $\mathrm{Cay}(\Gamma,S)$ with
  $S\supseteq(A\cup B)\setminus\{1\}$ has a $\Gamma$-FIID perfect matching.
- In particular, the kagome lattice $\mathrm{Cay}(p3,\{a^{\pm1},b^{\pm1}\})$ has a p3-FIID perfect matching.
- If $\lvert A\rvert$ or $\lvert B\rvert$ is even, $S$ contains an involution $s$ and $\{\{g,gs\}\}$ is an invariant
  perfect matching.

**Proof.**

*Step 1 (even order).* Suppose $\lvert A\rvert$ or $\lvert B\rvert$ is even.
- By Cauchy's theorem there is an involution $s\in(A\cup B)\setminus\{1\}\subseteq S$.
- $M:=\{\{g,gs\}:g\in\Gamma\}$ is a perfect matching: $g$ lies only in $\{g,gs\}=\{gs,(gs)s\}$.
- $M$ is deterministic and $\gamma M=M$. This proves the last sentence of the claim.

From now on $\lvert A\rvert,\lvert B\rvert$ are odd.

*Step 2 (reduction to $\Gamma_0$).*
- Put $\Gamma_0:=\langle A\cup B\rangle$ and $T:=(A\cup B)\setminus\{1\}$. $T$ is symmetric,
  $T\subseteq S$ and $\langle T\rangle=\Gamma_0$.
- By J1 it suffices to find a $\Gamma_0$-FIID perfect matching of $\mathrm{Cay}(\Gamma_0,T)$.
- In that graph every left coset $gA$ and every $gB$ is a clique: for distinct $x,y\in A$ we have
  $x^{-1}y\in A\setminus\{1\}\subseteq T$.

*Step 3 (parity sets give matchings).* Call $X\subseteq\Gamma_0$ a **parity set** if, for every $g$,
$\lvert X\cap gA\rvert$ is odd and $\lvert X\cap gB\rvert$ is even.
- Given a parity set, pair up the elements of $gA\setminus X$ inside each $A$-coset; there are
  $\lvert A\rvert-\text{odd}$, an even number.
- Pair up the elements of $X\cap gB$ inside each $B$-coset; there is an even number of them.
- Each vertex $g$ is paired exactly once: inside $gB$ if $g\in X$, inside $gA$ if $g\notin X$. Every pair is an
  edge, because cosets are cliques.
- So a parity set yields a perfect matching. If $X$ is equivariant and the pairings are chosen by labels (0.2),
  the matching is equivariant.

*Step 4 (the coset graph $\mathcal T$).*

Definition.
- The nodes are $\Gamma_0/A\sqcup\Gamma_0/B$.
- $gA$ and $hB$ are adjacent iff $gA\cap hB\neq\emptyset$ (a simple graph).
- For such an edge $e$, let $r(e)$ be the element of $gA\cap hB$ with the largest label.

Properties.
- (i) $\mathcal T$ is locally finite: $gA$ meets only the cosets $gaB$ ($a\in A$), and symmetrically.
- (ii) $\mathcal T$ is connected. Write $g=x_1\cdots x_n$ with $x_i\in A\cup B$, and put $g_i:=x_1\cdots x_i$.
  Then $g_{i-1}$ and $g_i$ share an $A$-coset or a $B$-coset. So the nodes $g_iA,g_iB$ form a connected chain from
  $\{A,B\}$ to $\{gA,gB\}$.
- (iii) $\Gamma_0$ acts on $\mathcal T$ with two node orbits and finite node stabilisers $gAg^{-1}$, $gBg^{-1}$.
  By the Švarc–Milnor lemma $\mathcal T$ is quasi-isometric to $\Gamma_0$, so it has the same number of ends.
- (iv) $\Gamma_0$ is infinite and not two-ended. Suppose it were two-ended.
  - By Scott–Wall [SW79, Theorem 5.12] (cited in BKS, proof of Prop. 9.7) there is a finite normal $N$ with
    $\Gamma_0/N\cong\mathbb Z$ or $D_\infty$.
  - The images of $A$ and $B$ are finite of odd order. $\mathbb Z$ has no nontrivial finite subgroup, and the
    nontrivial finite subgroups of $D_\infty$ have order 2.
  - So $A,B\subseteq N$ and $\Gamma_0\subseteq N$ is finite, a contradiction.
  - By Freudenthal–Hopf, $\Gamma_0$ and hence $\mathcal T$ have one or infinitely many ends.

*Step 5 (parity join from a one-ended forest).* Let $F$ be a spanning forest of $\mathcal T$ all of whose
components are one-ended trees.
- Every edge $e\in F$ has exactly one finite side in $F\setminus e$.
- Put $e$ in $J$ iff that finite side contains an odd number of $A$-nodes.

Claim: every $A$-node has odd $J$-degree and every $B$-node even $J$-degree.
- At a node $v$, let $a_1,\dots,a_r$ be the numbers of $A$-nodes in the finite subtrees hanging below $v$ (its
  children), and let $o:=\#\{i:a_i \text{ odd}\}$.
- The edge from $v$ towards the end (its parent edge) has $[v\text{ is an }A\text{-node}]+\sum a_i$ $A$-nodes on
  its finite side.
- If $v$ is an $A$-node, the parent edge is in $J$ iff $o$ is even, so $\deg_J v\in\{o+1,o\}$ is odd.
- If $v$ is a $B$-node, the parent edge is in $J$ iff $o$ is odd, so $\deg_J v$ is even.

Put $X:=\{r(e):e\in J\}$.
- $r(e)\in gA$ iff $e$ is incident to $gA$, and distinct edges at $gA$ have representatives in distinct
  $B$-cosets.
- Hence $\lvert X\cap gA\rvert=\deg_J(gA)$ and likewise for $B$-nodes, so $X$ is a parity set.

*Step 6 (an FIID one-ended forest).* Use 0.5 with the two subgroups $A,B$.
- Let $\mathcal G$ be the Borel graph on $\mathbb X:=Y_A\times\{A\}\sqcup Y_B\times\{B\}$ induced by the adjacency
  of $\mathcal T$.
- $\mathcal G$ is locally finite, aperiodic and nowhere two-ended: its components are copies of $\mathcal T$.
- $\mathcal G$ is measure preserving: its connectedness relation is the restriction of the measure-preserving
  relation (orbit relation)$\times$(full relation on $\{A,B\}$).

**[CGMTD, Theorem 2.1]**, verbatim: "Suppose that G is a measure preserving aperiodic locally finite Borel graph on
a standard probability space (X, µ). Then G has a Borel a.e. one-ended spanning subforest if and only if G is
µ-nowhere two-ended."
- So $\mathcal G$ has a Borel a.e. one-ended spanning subforest.
- Discard the null saturation of the vertices that do not lie in one-ended trees. This leaves an invariant conull
  $\Omega'$ on which the induced forest $F_\omega$ on $\mathcal T$ has only one-ended components and
  $F_{\gamma\omega}=\gamma F_\omega$.
- Steps 5 and 3 then give a Borel, equivariant perfect matching. This proves the first sentence of the claim.

*Kagome lattice.* In p3 $=G_L$ take $a(z)=\zeta z$ and $b(z)=\zeta z+1$, both of order 3.
- $ab^{-1}(z)=z-1$ is a translation, so $\langle a,b\rangle$ is infinite.
- $\{a^{\pm1},b^{\pm1}\}=(\langle a\rangle\cup\langle b\rangle)\setminus\{1\}$, so M1 applies. $\square$

---

## M2 — VALID

**Claim.** For every finite symmetric generating set $S$ of p3, $\mathrm{Cay}(p3,S)$ has a p3-FIID perfect matching.
It suffices to treat "triangles plus lines", $\mathrm{Cay}(\langle a,t\rangle,\{a^{\pm1},t^{\pm1}\})$.

### M2.0. Reduction to triangles plus lines

Work in $G_L=\{z\mapsto\zeta^kz+\mu\}$, $L=\mathbb Z[\zeta]$. Every element is either a translation, or a rotation of
order 3 about the unique fixed point $\mu/(1-\zeta^k)$. Let $S$ be a finite symmetric generating set.

- **Case 1: $S$ contains rotations $\rho_1,\rho_2$ with different centres.**
  - Replacing $\rho_2$ by $\rho_2^{-1}$ if necessary, both have linear part $\zeta$. Then $\rho_1\rho_2^{-1}$ is a
    nontrivial translation, so $\langle\rho_1,\rho_2\rangle$ is infinite.
  - $S\supseteq(\langle\rho_1\rangle\cup\langle\rho_2\rangle)\setminus\{1\}=\{\rho_1^{\pm1},\rho_2^{\pm1}\}$.
  - M1 applies.
- **Case 2: all rotations in $S$ have the same centre $c$.** $S$ contains a rotation, since otherwise $\langle S\rangle$
  would be abelian. The rotations in $S$ are therefore exactly $a,a^{-1}$, where $a$ is the rotation about $c$ with
  linear part $\zeta$. The rest of $S$ consists of translations, at least one of them, since $\langle a\rangle$ is
  finite.
  - **Case 2a: two non-parallel translations $t_1,t_2\in S$.**
    - $\langle t_1,t_2\rangle\cong\mathbb Z^2$ with $t_1,t_2\mapsto e_1,e_2$, and
      $\mathrm{Cay}(\langle t_1,t_2\rangle,\{t_1^{\pm1},t_2^{\pm1}\})$ is the square grid.
    - The square grid is bipartite, and $\mathbb Z^2$ is not virtually cyclic, hence not $\mathbb Z\ltimes\Delta$
      with $\Delta$ finite.
    - By [BKS, Theorem 1.4] the square grid of $\mathbb Z^2$ has an FIID perfect matching. Lemma T transfers it to
      $\langle t_1,t_2\rangle$, and J1 lifts it to $\mathrm{Cay}(p3,S)$.
  - **Case 2b: all translations in $S$ are parallel.** Pick a translation $t\in S$. Then
    $T=\{a^{\pm1},t^{\pm1}\}\subseteq S$ is symmetric, and by J1 it suffices to treat
    $\mathrm{Cay}(\langle a,t\rangle,T)$.

*Normalisation.* Let $t(z)=z+v$ with $v\in L\setminus\{0\}$, and $\varphi(z)=(z-c)/v$. Conjugation
$g\mapsto\varphi g\varphi^{-1}$ sends:
- $a$ to $\alpha(z)=\zeta z$, since multiplication by $v$ commutes with $z\mapsto\zeta z$;
- $t$ to $\tau(z)=z+1$.

It is an injective homomorphism. Its image $\langle\alpha,\tau\rangle$ contains $\tau$ and
$\alpha\tau\alpha^{-1}(z)=z+\zeta$, hence all translations by $L$, and it contains $\alpha$. So the image is $G_L$.

By Lemma T, it remains to prove:

> **Theorem M2\*.** $G_{TL}:=\mathrm{Cay}(G_L,\{\alpha^{\pm1},\tau^{\pm1}\})$ has a $G_L$-FIID perfect matching.

### M2.1. The group, the graph, and its points

- Write $(\mu,k)$ for $z\mapsto\zeta^kz+\mu$ ($\mu\in L$, $k\in\mathbb Z/3$). Products are compositions.
- Right multiplication:
  - $(\mu,k)\alpha=(\mu,k+1)$ gives the triangle edges;
  - $(\mu,k)\tau=(\mu+\zeta^k,k)$ gives the line edges.
- Left multiplication by $\gamma=(\nu,l)$ sends $(\mu,k)$ to $(\zeta^l\mu+\nu,k+l)$.
- The **point** $\mu$ is the triangle $P(\mu)=\{(\mu,0),(\mu,1),(\mu,2)\}$, a left coset of $\langle\alpha\rangle$.
- $T_L$ is the triangular lattice on $L$: $\mu\sim\mu'$ iff $\mu'-\mu\in\{\pm1,\pm\zeta,\pm\zeta^2\}$.
- $\gamma$ acts on points by the isometry $\mu\mapsto\zeta^l\mu+\nu$ of $T_L$.
- The vertex $(\mu,k)$ ("port $k$ of $\mu$") carries exactly the two line edges to $(\mu\pm\zeta^k,k)$. These lie
  over the two $T_L$-edges at $\mu$ parallel to $\zeta^k$.

### M2.2. Directions, classes, valid sets

Let $\varepsilon=e^{i\pi/3}$ and $u_k:=\varepsilon^k$ ($k\in\mathbb Z/6$), so $\{u_k\}=\{\pm1,\pm\zeta,\pm\zeta^2\}$.
"Position $k$ at $p$" means the point $p+u_k$.

- **(F1)** $u_k+u_{k+2}=u_{k+1}$, since $1+\varepsilon^2=\varepsilon$.
- **(F2)** For $k\neq l$, the points $p+u_k$ and $p+u_l$ are adjacent iff $k-l\equiv\pm1\pmod 6$.
- **(F3)** The common neighbours of $p$ and $p+u_k$ are exactly $p+u_{k-1}$ and $p+u_{k+1}$. This uses (F1),
  $u_{k+1}-u_k=u_{k+2}$ and $u_{k-1}-u_k=u_{k-2}$.

*Classes.*
- The **class** of the $T_L$-edge $\{p,p+u_k\}$ is $k\bmod 3$. It is well defined because $u_{k+3}=-u_k$.
- Since $u_0=1$, $u_2=\zeta$, $u_4=\zeta^2$, an edge of class $k\bmod3$ is parallel to $\zeta^{-k\bmod 3}$. So the
  class determines the port, and vice versa.

**Valid sets.** For $R\subseteq L$, a set $D\subseteq E(T_L[R])$ is **valid for $R$** if:
- every $p\in R$ has odd $D$-degree; and
- the $D$-edges at each point have pairwise different classes.

Hence $D$-degrees lie in $\{1,3\}$.

**Top-right extreme.** For finite nonempty $R$, $x_0(R)$ maximises $(\mathrm{Im},\mathrm{Re})$ lexicographically.
Then $x_0+u_0$, $x_0+u_1$, $x_0+u_2\notin R$. Write:
- $W=x_0+u_3$, $SW=x_0+u_4$, $SE=x_0+u_5$;
- $NE=x_0+u_1$, $NW=x_0+u_2$, $E=x_0+u_0$.

**Runs.** Let $R$ be $T_L$-connected and $p\in R$. A run is a maximal set of cyclically consecutive positions $k$
with $p+u_k\in R$.
- Every component of $R\setminus\{p\}$ contains a neighbour of $p$.
- Neighbours in one run lie in one component (F2).
- So $R\setminus\{p\}$ has at most as many components as $p$ has runs. That is at most 3, and exactly 3 only for
  three single alternate positions.

### M2.3. A valid set on $L$ gives a perfect matching

**Lemma 2.3.** Let $D$ be valid for $L$. Let $M_D$ consist of:
- the line edges $(\mu,\kappa)$–$(\mu+\zeta^\kappa,\kappa)$ for all $\{\mu,\mu+\zeta^\kappa\}\in D$; and
- for each $\mu$ with $\deg_D\mu=1$, whose $D$-edge has port $\kappa$, the triangle edge
  $(\mu,\kappa+1)$–$(\mu,\kappa+2)$.

Then $M_D$ is a perfect matching of $G_{TL}$, and $M_{\gamma D}=\gamma M_D$.

*Proof.* Consider the vertex $(\mu,k)$.
- If $\mu$ has a $D$-edge of port $k$, there is exactly one, because classes at $\mu$ are distinct. Then $(\mu,k)$
  is covered by exactly that line edge, and not by a triangle edge.
- Otherwise $\deg_D\mu=1$, since degree 3 would use all three ports. The $D$-edge has some port $\kappa\neq k$, and
  $(\mu,k)$ is covered exactly once, by the triangle edge.

Equivariance: $\gamma=(\nu,l)$ maps the line edge $(\mu,\kappa)$–$(\mu+\zeta^\kappa,\kappa)$ to the line edge of
port $\kappa+l$ over $\gamma\{\mu,\mu+\zeta^\kappa\}$. It also maps port $\kappa$ of $\mu$ to port $\kappa+l$ of
$\gamma\mu$. $\square$

### M2.4. The local lemma

> **Lemma LL.** Every finite $T_L$-connected $R\subseteq L$ with $\lvert R\rvert$ even has a valid set.

> **Lemma RL (rooted).** Let $\beta$ be finite and $T_L$-connected with $\lvert\beta\rvert$ odd, $p\in\beta$ and
> $j\in\mathbb Z/6$, and suppose $p+u_{j-1},p+u_j,p+u_{j+1}\notin\beta$ ("$p$ is exposed in direction $j$").
> Then there is $D\subseteq E(T_L[\beta])$ such that:
> - (i) every $q\in\beta\setminus\{p\}$ has odd $D$-degree;
> - (ii) $\deg_Dp\in\{0,2\}$;
> - (iii) the $D$-edges at each point have pairwise different classes;
> - (iv) no $D$-edge at $p$ has class $j\bmod3$.

Both are proved by one strong induction on the size.
- LL for size $n$ uses LL for smaller sizes and RL for sizes $\le n-1$.
- RL for size $n$ uses both lemmas for sizes $\le n-1$.

**Proof of RL.** If $\lvert\beta\rvert=1$, take $D=\emptyset$.

*Case 1: every component $C$ of $\beta\setminus\{p\}$ is even.* Take $D=\bigcup_C D_C$ with $D_C$ valid for $C$
(LL). Then $\deg_Dp=0$.

*Case 2: some component is odd.*
- Then $p+u_{j+3}\notin\beta$. Otherwise every $\beta$-neighbour of $p$ (positions $j+2,j+3,j+4$) would be adjacent
  to $p+u_{j+3}$ (F2), so $\beta\setminus\{p\}$ would be connected and even.
- So $N_\beta(p)\subseteq\{q_a:=p+u_{j+2},\ q_b:=p+u_{j+4}\}$.
- $\beta\setminus\{p\}$ has even size, an odd component, and at most two components. So it has exactly two odd
  components: $\beta_a\ni q_a$ and $\beta_b\ni q_b$.

Exposure of $q_a$ in direction $j+5$ in $\beta_a$:
- $q_a+u_{j+5}=p$;
- $q_a+u_{j+4}=p+u_{j+3}\notin\beta$ (F1 with $k=j+2$);
- $q_a+u_{j}=p+u_{j+1}\notin\beta$ (F1 with $k=j$).

Exposure of $q_b$ in direction $j+1$ in $\beta_b$:
- $q_b+u_{j+1}=p$;
- $q_b+u_{j+2}=p+u_{j+3}$;
- $q_b+u_j=p+u_{j+5}=p+u_{j-1}\notin\beta$ (F1 with $k=j+4$).

By induction let $D_a=\mathrm{RL}(\beta_a,q_a,j+5)$ and $D_b=\mathrm{RL}(\beta_b,q_b,j+1)$. Put
$D:=D_a\cup D_b\cup\{pq_a,pq_b\}$. Check:
- $p$ has degree 2, with classes $j+2$ and $j+4\equiv j+1\pmod 3$. These are distinct and both differ from $j$.
- Since $p-q_a=u_{j+5}$, the edge $pq_a$ has class $j+5\pmod 3$, which $D_a$ avoids at $q_a$. Also
  $\deg_{D_a}q_a\in\{0,2\}$ becomes odd.
- Symmetrically for $q_b$, using $p-q_b=u_{j+1}$.
- All other points keep their odd degrees. $\square$

**Proof of LL.** For $\lvert R\rvert=0$ take $D=\emptyset$; for $\lvert R\rvert=2$, the single edge. Let
$\lvert R\rvert\ge4$.

**(a) $R$ has a cut vertex $c$.** $R\setminus\{c\}$ has odd size, so it has 1 or 3 odd components (at most 3 by
Runs).
- **(a1) One odd component $\beta_1$.** Take valid sets (LL) for $\beta_1\cup\{c\}$, which is connected, even and
  smaller than $R$ because another component exists, and for each other component, which is even. Their union is
  valid for $R$.
- **(a2) Three odd components.** Then $c$ has three single runs at positions $m,m+2,m+4$.
  - Let $c_i=c+u_{m+2i}$ and let $\beta_i\ni c_i$ be the components ($i=0,1,2$).
  - $c_i$ is exposed in direction $j_i:=m+2i+3$ in $\beta_i$:
    - $c_i+u_{j_i}=c$;
    - $c_i+u_{j_i\pm1}$ are the common neighbours of $c_i$ and $c$ (F3), i.e. $c+u_{m+2i\pm1}$, which are not
      in $R$.
  - Take $D_i=\mathrm{RL}(\beta_i,c_i,j_i)$ and $D:=D_0\cup D_1\cup D_2\cup\{cc_0,cc_1,cc_2\}$.
  - Check: $c$ has degree 3 with classes $m,m+2,m+4\bmod3$, all distinct. Each $c_i$ gets degree in
    $\{1,3\}$, and the class $j_i\bmod3$ of $cc_i$ is avoided by $D_i$ at $c_i$.

**(b) No cut vertex, and some edge $xy$ of $T_L[R]$ lies in no triangle of $T_L[R]$.**
- $R\setminus\{x\}$ is connected and odd.
- With $x=y+u_j$, the point $y$ is exposed in direction $j$ in $R\setminus\{x\}$: the points $y+u_{j\pm1}$ are the
  common neighbours of $x,y$ (F3), which are not in $R$.
- Take $D:=\mathrm{RL}(R\setminus\{x\},y,j)\cup\{xy\}$.

**(c) No cut vertex, and every edge of $T_L[R]$ lies in a triangle of $T_L[R]$.** Let $x_0=x_0(R)$, so
$N_R(x_0)\subseteq\{W,SW,SE\}$.
- $\deg_Rx_0\ge2$: a single neighbour would be a cut vertex.
- $SW\in R$. Otherwise $N_R(x_0)=\{W,SE\}$, and the edge $x_0W$ would need a common neighbour in $R$. But the common
  neighbours are $NW$ and $SW$ (F3), and neither is in $R$.
- Put $Q:=R\setminus\{x_0\}$, which is connected and odd.

*(c1) $W\in R$.* We show that $Q\setminus\{W\}$ is connected. Then $\{x_0W\}\cup D'$, with $D'$ valid for
$R\setminus\{x_0,W\}$ (LL), is valid.
- Neighbours of $W$ outside $Q$ or $R$:
  - $W+u_0=x_0$;
  - $W+u_1=x_0+u_2=NW\notin R$ (F1);
  - $W+u_2$ has larger imaginary part than $x_0$.
- So $N_Q(W)\subseteq\{W+u_3,W+u_4,W+u_5\}$, with $W+u_5=SW\in Q$ (F1).
- It suffices that these neighbours lie in one component of $Q\setminus\{W\}$:
  - If $W+u_4\in Q$, it is adjacent to both other positions.
  - If $W+u_4,W+u_3\notin Q$, the only neighbour is $SW$.
  - If $W+u_4\notin Q\ni W+u_3$, the edge $W(W+u_3)$ needs a common neighbour, $W+u_2$ or $W+u_4$ (F3). Neither
    is in $R$, a contradiction.

*(c2) $W\notin R$.* Then $N_R(x_0)=\{SW,SE\}$. Call $y\in\{SW,SE\}$ **good** if all components of
$R\setminus\{x_0,y\}$ are even. For a good $y$, $\{x_0y\}\cup\bigcup_C D_C$ is valid (LL on the components). We show
that $SW$ and $SE$ cannot both be bad.
- *Neighbours of $SW$.*
  - $SW+u_1=x_0\notin Q$;
  - $SW+u_2=x_0+u_3=W\notin R$;
  - $SW+u_0=x_0+u_5=SE$.
  
  So the $Q$-positions of $SW$ lie on the path of positions $3,4,5,0$, and position $0$ is occupied.
  - If position 3 is occupied, the edge $SW(SW+u_3)$ needs a common neighbour, $SW+u_2=W$ or $SW+u_4$ (F3). So
    position 4 is occupied.
  - Hence, if $SW$ is bad (at least two runs on this path), position 5 is empty, position 4 is occupied, and
    $N_Q(SW)\subseteq\{SE,SW+u_3,SW+u_4\}$.
  - So $Q\setminus\{SW\}$ has exactly two components, both odd: $D_1\ni SE$ and $C_1\ni SW+u_4$, with
    $N_Q(SW)\subseteq\{SE\}\cup C_1$.
- *Neighbours of $SE$.*
  - $SE+u_2=x_0$;
  - $SE+u_1=x_0+u_0=E\notin R$;
  - $SE+u_3=x_0+u_4=SW$.
  
  So the $Q$-positions of $SE$ lie on the path $3,4,5,0$ with position 3 occupied.
  - If position 0 is occupied, the edge $SE(SE+u_0)$ needs $SE+u_1=E$ or $SE+u_5$, so position 5 is occupied.
  - Hence, if $SE$ is bad, position 4 is empty and position 5 is occupied. Then $Q\setminus\{SE\}$ has exactly two
    odd components, $D_2\ni SW$ and $C_2\ni SE+u_5$, with $N_Q(SE)\subseteq\{SW\}\cup C_2$.
- *Both bad is impossible.*
  - $C_2\cup\{SE\}$ is connected and avoids $SW$, so it lies in $D_1$. Similarly $C_1\cup\{SW\}\subseteq D_2$, so
    $C_1\cap C_2=\emptyset$.
  - Put $M:=D_1\setminus(\{SE\}\cup C_2)$. Then $\lvert M\rvert=\text{odd}-1-\text{odd}$ is odd, so $M\neq\emptyset$.
  - A $Q$-neighbour $z$ of $m\in M$ lies in $M$:
    - $z\neq SW$ and $z\neq SE$, by the neighbour lists above;
    - $z\notin C_1$, since otherwise $m$ would be in the component $C_1$ of $Q\setminus\{SW\}$;
    - $z\notin C_2$, likewise.
  - So no edge leaves $M$ in $Q$. Since $Q$ is connected and $SW\notin M$, this is a contradiction. $\square$

### M2.5. Surrounding cycles and the peeling lemma

$T_L$ is drawn in $\mathbb C$ with straight edges, which meet only at common endpoints. A cycle of $T_L$ is
therefore a simple polygon.
- **(P1)** A $T_L$-path from the interior to the exterior of a cycle $Z$ contains a vertex of $Z$ (Jordan curve
  theorem).
- **(P2)** A point whose imaginary part exceeds that of every vertex of $Z$ is exterior to $Z$.

For finite $U$, let $I(U)$ be the unique infinite component of $L\setminus U$; $T_L$ is one-ended. Every point with
imaginary part larger than $\max\mathrm{Im}\,U$ lies in $I(U)$, because that half-plane is connected.

> **Fact S.** If $A\subseteq L$ and $p\notin A$ lies in a finite component $H$ of $L\setminus A$, then $T_L[A]$ contains
> a cycle whose interior contains $p$.

*Proof.*
1. Let $\mathcal Q$ be the union of the closed lattice triangles having a vertex in $H$.
   - Let $e$ be an edge on $\partial\mathcal Q$. The other triangle at $e$ has no vertex in $H$, so the endpoints
     of $e$ are not in $H$.
   - The endpoints of $e$ are adjacent to a vertex of $H$, hence lie in $A$.
2. Let $Z$ be the set of edges separating a triangle of $\mathcal Q$ from a triangle of the unbounded component
   $\mathcal O$ of $\mathbb C\setminus\mathcal Q$.
   - Two non-$\mathcal Q$ triangles sharing an edge lie in the same component of $\mathbb C\setminus\mathcal Q$.
   - So around each vertex, the $Z$-edges are the two boundary edges of each maximal run of $\mathcal O$-triangles.
     Every vertex therefore has even $Z$-degree.
3. A generic ray from $p$ starts inside $\mathcal Q$ (all six triangles at $p$ lie in $\mathcal Q$) and ends in
   $\mathcal O$. It enters or leaves $\mathcal O$ exactly when it crosses a $Z$-edge, so it crosses $Z$ an odd number
   of times.
4. Decompose $Z$ into edge-disjoint cycles (Veblen). Some cycle is crossed an odd number of times, so it surrounds
   $p$. Its edges join points of $A$. $\square$

> **Lemma PC (peeling).** Let $U\subseteq L$ be finite, $T_L$-connected, with $\lvert U\rvert$ odd. Then some $x\in U$
> has a neighbour in $I(U)$ and every component of $U\setminus\{x\}$ is even.

*Proof.* Strong induction on $\lvert U\rvert$; the case $\lvert U\rvert=1$ is clear. Let $x_0=x_0(U)$.
- $NE\in I(U)$, so $x_0$ is a candidate. If all components of $U\setminus\{x_0\}$ are even, take $x=x_0$.
- Otherwise $U\setminus\{x_0\}$ has at least two components, one per run of $x_0$ on the positions $3,4,5$. This
  forces $SW\notin U$, $W,SE\in U$, and exactly two components $C_W\ni W$ and $C_{SE}\ni SE$, both odd.
- The only edge between $C_{SE}$ and $U\setminus C_{SE}=\{x_0\}\cup C_W$ is $x_0SE$. A cycle crosses an edge cut an
  even number of times, so every cycle $Z$ of $T_L[U]$ lies in $C_{SE}$ or in $\{x_0\}\cup C_W$.
- In both cases $x_0\notin Z$: in $\{x_0\}\cup C_W$ the point $x_0$ has only one neighbour, $W$.

*Claim 1: $SW\in I(U)$.*
- Otherwise Fact S gives a cycle $Z\subseteq T_L[U]$ around $SW$, with $x_0\notin Z$.
- The path $SW,x_0,NE$ avoids $Z$ and joins the interior to the exterior (P2). This contradicts (P1).

*Claim 2: if $y\notin U$, $y\in I(C_{SE})$ and $y$ is adjacent to some $x'\in C_{SE}$, then $y\in I(U)$.*
- Otherwise Fact S gives a cycle $Z\subseteq T_L[U]$ around $y$.
- $Z\not\subseteq C_{SE}$: $y$ reaches infinity avoiding $C_{SE}$, so it cannot be enclosed by a cycle inside
  $C_{SE}$ (P1).
- So $Z\subseteq\{x_0\}\cup C_W$ and $x_0\notin Z$.
- The edge $yx'$ misses $Z$, so $x'$ is interior to $Z$. The set $C_{SE}$ is connected and disjoint from $Z$, so $SE$
  is interior too.
- But the path $SE,x_0,NE$ avoids $Z$ and ends outside $Z$, a contradiction.

*Conclusion.* By induction, $C_{SE}$ has a point $x'$ with a neighbour $y\in I(C_{SE})$ such that all components of
$C_{SE}\setminus\{x'\}$ are even.
- The components of $U\setminus\{x'\}$ are those of $C_{SE}\setminus\{x'\}$, except that $\{x_0\}\cup C_W$ merges
  with the component containing $SE$ (if $x'\neq SE$).
- That merged component has size $\text{even}+1+\text{odd}$; if $x'=SE$, the set $\{x_0\}\cup C_W$ is a component
  of size $1+\text{odd}$. All components are even.
- If $y\notin U$, then $y\in I(U)$ by Claim 2.
- If $y\in U$, then $y\in\{x_0\}\cup C_W$ is adjacent to $C_{SE}$, so $y=x_0$ and $x'=SE$. In that case $x'$ is
  adjacent to $SW\in I(U)$ (Claim 1 and F2).
- So $x:=x'$ works. $\square$

### M2.6. An FIID partition into connected even pieces

**The point graphing.** Use 0.5 with $H=\langle\alpha\rangle$.
- Points are left cosets $P(\mu)$. Let $Y:=Y_{\langle\alpha\rangle}$ carry the Borel graph $\mathcal G_Y$ induced
  by $T_L$.
- $\mathcal G_Y$ is locally finite (degree 6), measure preserving, and every component is a copy of $T_L$, hence
  one-ended.
- $\mathcal G_Y$ is hyperfinite: $G_L$ is amenable (virtually $\mathbb Z^2$), so its orbit relation is hyperfinite
  on an invariant conull set (Ornstein–Weiss 1980; Connes–Feldman–Weiss 1981). Restrictions of hyperfinite
  relations are hyperfinite.

**[BKS, Proposition 5.2]**: "Any locally finite, one-ended hyperfinite graphing G admits a connected toast structure
a.e."
- [BKS, Definition 5.1]: a Borel collection $\mathcal K$ of finite connected sets with:
  - (1) $\bigcup_{K}E(K)=E(G)$;
  - (2) for $K,K'\in\mathcal K$, either $(K\cup N(K))\cap K'=\emptyset$, or $K\cup N(K)\subseteq K'$, or
    $K'\cup N(K')\subseteq K$;
  - (3) $K\setminus\bigcup_{K'\subsetneq K}K'$ is connected.
- After discarding an invariant null set, every orbit carries such a toast $\mathcal K_\omega$ on $L$, with
  $\mathcal K_{\gamma\omega}=\gamma\mathcal K_\omega$ (0.5).

**Consequences of (1)–(3)**, for each $\omega$ in the remaining invariant conull set:
- **(T1) Every finite connected $F$ lies in a tile.** Add the edges of a spanning tree of $F$ one at a time. A tile
  containing the edges added so far meets the tile of the next edge. By (2) the two are nested, and the larger one
  contains both.
- **(T2) Every tile $K$ has a parent and finitely many children.**
  - The tiles containing $K$ form a chain. $K\cup N(K)$ lies in a tile strictly larger than $K$, so the chain has a
    smallest member above $K$: the parent.
  - The children of $K$ are its maximal proper subtiles. Two children $K',K''$ satisfy $(K'\cup N(K'))\cap K''=\emptyset$.
- **(T3) Own parts.** Put $K^\circ:=K\setminus\bigcup_{\text{children}}K'$.
  - $K^\circ$ is connected by (3), and $N(K')\subseteq K^\circ$ for every child $K'$, so $K^\circ\neq\emptyset$.
  - Each point lies in $K^\circ$ for exactly one tile $K$: the smallest tile containing it.

**Defect passing.** Process tiles from the bottom up.
- For a tile $K$, put $U_K:=K^\circ\cup\{x_{K'}:K'\text{ a child of }K\text{ with a defect}\}$.
- If $\lvert U_K\rvert$ is even, $U_K$ is a **piece**.
- If $\lvert U_K\rvert$ is odd, choose by labels a point $x_K$ as in Lemma PC. The components of
  $U_K\setminus\{x_K\}$ are pieces, and $x_K$ is the **defect** of $K$.

This is well defined:
- *$U_K$ is connected.* Each defect $x_{K'}$ has a neighbour outside $K'$ (see below). That neighbour lies in
  $N(K')\subseteq K^\circ$.
- *$I(U_K)$ is the infinite component of $L\setminus K$.*
  - Points of $K'\setminus\{x_{K'}\}$ have all their neighbours in $K'\cup N(K')\subseteq K'\cup U_K$.
  - So every component of $L\setminus U_K$ lies inside one child, or is a component of $L\setminus K$.
  - Hence the neighbour of $x_K$ in $I(U_K)$ lies in $N(K)$.

Every point lies in exactly one piece.
- A point $v$ lies in $U_K$ for the tile $K$ with $v\in K^\circ$.
- If $v=x_K$, it moves to $U_{P}$ for the parent $P$. There $v\neq x_P$, because $x_P$ has a neighbour outside $P$,
  while all neighbours of $v$ lie in $K\cup N(K)\subseteq P$.
- So $v$ ends in a piece of $K$ or of $P$, and in no other $U$.

Pieces are finite, $T_L$-connected and even. Whether $R$ is a piece of $K$ is decided by the finitely many tiles inside
$K$, so the partition $\mathcal P_\omega$ is Borel. Choices are made by labels, so $\mathcal P_{\gamma\omega}=\gamma\mathcal P_\omega$.

### M2.7. Assembly

1. On the invariant conull set of M2.6, choose by labels a valid set $D_R$ for each piece $R\in\mathcal P_\omega$
   (Lemma LL), and put $D_\omega:=\bigcup_R D_R$.
2. Degrees and classes are checked inside pieces, so $D_\omega$ is valid for $L$.
3. $D_{\gamma\omega}=\gamma D_\omega$.
4. By Lemma 2.3, $M(\omega):=M_{D_\omega}$ is a $G_L$-FIID perfect matching of $G_{TL}$. This proves Theorem M2\*.
5. Lemma T and J1, as in M2.0, give the claim for every $S$.

The geometric notions (top-right extreme, positions) are used only inside existence proofs. Every actual choice is
made by labels, so equivariance is unaffected. $\square$

### M2.8. Computer checks (corroboration only, not used in the proof)

- `m2_local_lemma.py`: exhaustive search finds a valid set for every connected set of even size $\le10$. Connected
  sets ("fixed polyhexes") counted by size $1,\dots,10$: 1, 3, 11, 44, 186, 814, 3652, 16689, 77359, 362671.
- `m2_constructive_lemma.py` runs the proof of M2.4 literally as an algorithm, with every claim of the proof as an
  assertion.
  - Inputs: all connected even sets of size $\le10$ (3 + 44 + 814 + 16689 + 362671 = 380221 sets), plus 1015
    random connected even sets of size up to 200.
  - Result: no assertion failed, and every output passed an independent validity check.
- `m2_thick_pm_test.py`: every thick even set of size $\le12$ has a perfect matching of $T_L[R]$. This is not needed.
- `m2_reduction_test.py` and `m2_good_tree_test.py` record two discarded approaches, which fail already at size 6:
  - a bounded domino/Y reduction at the extreme point;
  - "good spanning trees".

---

## M3 — VALID

**Claim.** Every infinite group $\Gamma=\langle a,t\rangle$ with $a,t$ of order 3 has a $\Gamma$-FIID perfect matching
for $S=\{a^{\pm1},t^{\pm1}\}$ and for every finite symmetric $S\supseteq\{a^{\pm1},t^{\pm1}\}$.

*Proof.* Apply M1 with $A=\langle a\rangle$ and $B=\langle t\rangle$:
- $\langle A\cup B\rangle=\Gamma$ is infinite;
- $(A\cup B)\setminus\{1\}=\{a^{\pm1},t^{\pm1}\}\subseteq S$. $\square$

**Group-theoretic facts.** Let $a$ be the rooted automorphism of the ternary tree that permutes the three subtrees
cyclically.
- The **Fabrykowski–Gupta group** is $\langle a,b\rangle$ with $b=(a,1,b)$.
- The **Gupta–Sidki group** is $\langle a,t\rangle$ with $t=(a,a^{-1},t)$.
- See [BKN, Example 1.6]: the GGS groups with $d=3$ and $(\varepsilon_i)=(1,0)$, resp. $(1,-1)$.
  Also [BGŠ, §1.6.3–1.6.4].

1. **Two generators of order 3.** $a$ has order 3. Since $b^3=(a^3,1,b^3)=(1,1,b^3)$, induction on the level shows
   that $b^3$ acts trivially, while $b\neq1$. The same holds for $t$. [BKN, Example 1.6] states that these groups
   are "generated by two order $d$ elements".
2. **Infinite.**
   - Gupta–Sidki: [GS83] (N. Gupta, S. Sidki, *On the Burnside problem for periodic groups*, Math. Z. 182 (1983),
     385–388) prove it is an infinite 3-group.
   - Fabrykowski–Gupta: it has intermediate growth ([FG85] J. Indian Math. Soc. 49 (1985) 249–256; [FG91] ibid. 56
     (1991) 217–228). The first complete proof is [BP09, Theorem 1] (Bartholdi–Pochon, Groups Geom. Dyn. 3 (2009)
     525–539). Intermediate growth implies infinite.
3. **Amenable.** [BKN, Theorem 1.2] (Bartholdi–Kaimanovich–Nekrashevych, Duke Math. J. 154 (2010) 575–598) shows
   that the group $\mathfrak{BA}$ of bounded automatic automorphisms is amenable. Both groups are subgroups of it
   [BKN, Example 1.6]. For Fabrykowski–Gupta, subexponential growth also gives amenability.
4. **Not virtually nilpotent.**
   - Gupta–Sidki is an infinite finitely generated torsion group. A finitely generated virtually nilpotent torsion
     group is finite: a finite-index subgroup is finitely generated, and finitely generated nilpotent torsion groups
     are finite.
   - Fabrykowski–Gupta has intermediate growth, while virtually nilpotent groups have polynomial growth (Wolf, Bass).
5. **One-ended.**
   - An infinite finitely generated amenable group has 1 or 2 ends. A group with infinitely many ends splits
     nontrivially over a finite subgroup (Stallings) and contains a non-abelian free subgroup.
   - A two-ended group is virtually $\mathbb Z$ ([SW79, Thm 5.12]), hence virtually nilpotent, which item 4 excludes.

So both groups satisfy the hypotheses of M3. Both are amenable and their Cayley graphs for $\{a^{\pm1},t^{\pm1}\}$
contain triangles, so neither Csóka–Lippner nor BKS Theorem 1.4 covers them.

---

## M4 — VALID

**Structure.** By [SW79, Theorem 5.12] (P. Scott, T. Wall, *Topological methods in group theory*, LMS Lecture Notes
36 (1979); cited in BKS, proof of Prop. 9.7), a two-ended finitely generated $\Gamma$ has a finite normal $\Delta$
with $\Gamma/\Delta\cong\mathbb Z$ or $D_\infty$.

**(a) $\Gamma/\Delta\cong\mathbb Z$, $\lvert\Delta\rvert$ odd: no Cayley graph has a $\Gamma$-FIID perfect matching.**

*Proof.* Let $\pi:\Gamma\to\mathbb Z$ be the quotient map and $r:=\max_{s\in S}\lvert\pi(s)\rvert$. Each level
$\pi^{-1}(n)$ is a coset of $\Delta$, of odd size.

*Cut counts.* For a perfect matching $M$, let $c_n(M)$ be the number of $M$-edges with one end in
$\pi^{-1}((-\infty,n])$ and the other in $\pi^{-1}((n,\infty))$. It is finite, since such edges start in levels
$n-r+1,\dots,n$.

*Parity alternates.*
- Classify the $M$-edges at level $n$ as going down ($e_<$), going up ($e_>$) or staying inside ($e_=$). Let
  $e_{\rm long}$ be the number of edges jumping over level $n$.
- Then $c_{n-1}=e_<+e_{\rm long}$ and $c_n=e_>+e_{\rm long}$.
- Also $e_<+e_>+2e_==\lvert\Delta\rvert$ is odd.
- So $c_n\equiv c_{n-1}+1\pmod 2$, hence $c_n\equiv c_0+n$.

*Contradiction.* Suppose $M$ is a $\Gamma$-FIID perfect matching, and let $E:=\{\omega: c_0(M(\omega))\text{ even}\}$.
This set is measurable: it is a condition on finitely many edges.
- For $\gamma$ with $\pi(\gamma)=k$, the translate $\gamma$ maps cut $-k$ onto cut 0. So
  $c_0(M(\gamma\omega))=c_{-k}(M(\omega))\equiv c_0(M(\omega))+k$.
- Hence $E$ is invariant under the infinite subgroup $\pi^{-1}(2\mathbb Z)$, so $\mathbf P(E)\in\{0,1\}$ (0.6).
- But for $\pi(\gamma_1)=1$ we get $\gamma_1^{-1}E=E^c$, so $\mathbf P(E)=1/2$. $\square$

**(b) $\Gamma/\Delta\cong D_\infty$: every Cayley graph has a $\Gamma$-FIID perfect matching.**

*Proof.*
1. The image of $S$ generates $D_\infty=\mathbb Z\rtimes\mathbb Z/2$, so it is not contained in the index-2
   translation subgroup. Some $s\in S$ maps to a reflection, which has order 2.
2. Then $s^2\in\Delta$, so $s$ has finite order, and the order is even.
3. $\mathrm{Cay}(\langle s\rangle,\{s^{\pm1}\})$ is an even cycle, or $K_2$, and has a perfect matching.
4. Lemma F gives a $\langle s\rangle$-FIID perfect matching, and J1 lifts it to $\mathrm{Cay}(\Gamma,S)$. $\square$

---

## M5 — VALID

**(a) If $\gcd P=1$, then $G=\mathrm{Cay}(\Gamma,S)$ has a $\Gamma$-FIID perfect matching.**

*Proof.*
1. **$P$ is closed under addition.** If $\ell,\ell'\in P$, then $\pi^{-1}(\{1..\ell+\ell'\})$ is the disjoint union
   of $\pi^{-1}(\{1..\ell\})$ and $\gamma\pi^{-1}(\{1..\ell'\})$, for any $\gamma$ with $\pi(\gamma)=\ell$. Left
   multiplication is a graph automorphism. A numerical semigroup with $\gcd 1$ contains every $n\ge N$ for some $N$.
2. **Markers.** Let $\lambda_k:=\max\{\omega_g:\pi(g)=k\}$; these are i.i.d. and continuous. Call $k$ a **marker**
   if $\lambda_k>\lambda_j$ for all $0<\lvert j-k\rvert\le N$.
   - Distinct markers are more than $N$ apart.
   - The events $\{k_0+m(2N+1)\text{ is a marker}\}$, $m\ge0$, are independent with probability $1/(2N+1)$. By the
     second Borel–Cantelli lemma, a.s. there are infinitely many markers in both directions.
3. **Blocks.** For consecutive markers $m<m'$ we have $m'-m\in P$. The block $\pi^{-1}(\{m+1..m'\})$ is a left
   translate of $\pi^{-1}(\{1..m'-m\})$, so its induced subgraph has a perfect matching. Choose one by labels (0.2).
4. **Equivariance.** $\lambda_k(\gamma\omega)=\lambda_{k-\pi(\gamma)}(\omega)$, so markers and blocks are
   equivariant. The union of the block matchings is a $\Gamma$-FIID perfect matching. $\square$

**(b) The example $\Gamma=\mathbb Z\times A_4$, $S=\{(1,c),(-1,c^{-1}),(0,c'),(0,c'^{-1})\}$, $c=(0\,1\,2)$,
$c'=(1\,2\,3)$.** Permutations compose right to left: $(gh)(x)=g(h(x))$. Edges are $\{(n,g),(n+1,gc)\}$ and
$\{(n,g),(n,gc'^{\pm1})\}$.

- **$S$ generates $\Gamma$.**
  - $(1,c)(0,c')(1,c)^{-1}=(0,cc'c^{-1})$ and $cc'c^{-1}=(0\,3\,2)\notin\langle c'\rangle$.
  - $A_4$ has no subgroup of order 6, so two 3-cycles in different cyclic subgroups generate $A_4$. Hence
    $\{0\}\times A_4\subseteq\langle S\rangle$.
  - Then $(1,c)(0,c^{-1})=(1,e)\in\langle S\rangle$.
  - `m5b_slabs.py` also confirms that the level-0 subgroup has order 12.
- **$P\cap\{1,2,3,4\}=\{2,3,4\}$, exactly.** $\Delta=\{0\}\times A_4$ and $\pi$ is the projection.
  - $\ell=1\notin P$: inside one level only the $c'$-edges remain. The level splits into the 4 left cosets of
    $\langle c'\rangle$, which are triangles of odd size.
  - $\ell=2\in P$: $(1,g)$–$(2,gc)$ for all $g\in A_4$ is a perfect matching.
  - $\ell=3\in P$: explicit perfect matching of the 36 vertices (checked edge by edge in `m5b_slabs.py` and by hand):
    - $c$-edges, levels 1–2:
      - $(1,e)$–$(2,(012))$;
      - $(1,(01)(23))$–$(2,(132))$;
      - $(1,(023))$–$(2,(013))$;
      - $(1,(031))$–$(2,(123))$.
    - $c'$-edges in level 1:
      - $\{(123),(132)\}$, $\{(012),(013)\}$;
      - $\{(021),(02)(13)\}$, $\{(032),(03)(12)\}$.
    - $c$-edges, levels 2–3:
      - $(2,e)$–$(3,(012))$, $(2,(01)(23))$–$(3,(132))$;
      - $(2,(021))$–$(3,e)$, $(2,(023))$–$(3,(013))$;
      - $(2,(02)(13))$–$(3,(031))$, $(2,(031))$–$(3,(123))$;
      - $(2,(032))$–$(3,(01)(23))$, $(2,(03)(12))$–$(3,(023))$.
    - $c'$-edges in level 3: $\{(021),(02)(13)\}$, $\{(032),(03)(12)\}$.

    Each level is covered exactly once:
    - level 1: 4 + 8;
    - level 2: 4 + 8, two disjoint sets of elements;
    - level 3: 8 + 4.
  - $\ell=4=2+2\in P$. The script also lists an explicit matching.
  - Since $2,3\in P$, $\gcd P=1$ and (a) applies.
- **No symmetric $T\subseteq S$ is settled by the earlier results.** The symmetric subsets are
  $\emptyset$, $\{(1,c)^{\pm1}\}$, $\{(0,c')^{\pm1}\}$ and $S$. For the three proper ones, the hypothesis of J1 is
  provably false, not merely unknown.
  - $T=\emptyset$: $\mathrm{Cay}(\{1\},\emptyset)$ is a single vertex, which has no perfect matching. It is
    trivially bipartite and $\{1\}$ is not of the form $\mathbb Z\ltimes\Delta$, so the bipartite criterion must
    require $T\neq\emptyset$ (as `blind_reconstruction_A.md` notes for its J3).
  - $T=\{(1,c)^{\pm1}\}$: $\langle T\rangle\cong\mathbb Z$, and the Cayley graph is the bi-infinite path.
    - It lies in the BKS exceptional class ($\Delta$ trivial, of odd order 1), and by M4(a) it has no FIID perfect
      matching.
    - It is not abelian of free rank at least 2.
    - M1 does not apply, since torsion-free groups have no nontrivial finite subgroups.
  - $T=\{(0,c')^{\pm1}\}$: $\langle T\rangle\cong C_3$, a triangle of odd order with no perfect matching.
  - $T=S$, where none of the listed results applies:
    - The Cayley graph is not finite.
    - It is not bipartite: it contains the triangles $\{g,g(0,c'),g(0,c')^2\}$.
    - It is not abelian.
    - For M1, a finite subgroup $A$ with $A\setminus\{1\}\subseteq S$ consists of $1$ and torsion elements of $S$,
      i.e. $A\subseteq\langle(0,c')\rangle$. Then $\langle A\cup B\rangle$ is finite.

---

## Literature findings

- **M1.**
  - If $\Gamma$ is non-amenable, the conclusion holds for every Cayley graph by Csóka–Lippner [CL, Theorem 1.1]: "Let
    Γ be a finitely generated non-amenable group … there is a factor of IID on G that is almost surely a perfect
    matching."
  - For amenable $\Gamma$ and non-bipartite graphs I found no published result. BKS Question 1.5 is open, and the
    December 2026 recheck in the N196 sheet found no answer.
  - The tool used here, a measurable one-ended spanning subforest, is [CGMTD, Theorem 2.1]. In the hyperfinite case it
    is also [CGMTD, Lemma 2.10], Timár [Tim19, Corollary 2] (as cited in the BKS footnote to Prop. 5.2), and
    Bowen–Girão–Jardón-Sánchez–Terlov.
  - The parity-set/parity-join argument of Steps 3–5 does not appear in the papers I read.
  - Bencs–Hrušková–Tóth [BHT, §6] note that the triangular and kagome lattices are Cayley graphs of
    $\langle a,b,c\mid a^3=b^3=c^3=abc=e\rangle$ and $\langle a,b\mid a^3=b^3=(ab)^3=e\rangle$. They ask (Question
    6.1) about FIID perfect matchings and related structures; they construct none for these lattices.
- **M2.** No prior result found. The published ingredients are:
  - [BKS, Proposition 5.2] (connected toast);
  - hyperfiniteness of amenable actions (Ornstein–Weiss);
  - [BKS, Theorem 1.4] for the $\mathbb Z^2$ subcase of the reduction.

  The local lemma (M2.4) and the peeling lemma (M2.5) are, to my knowledge, new.
- **M3.** The FIID statement is new for amenable groups, by M1. References for the group facts:
  - [GS83] Math. Z. 182 (1983) 385–388;
  - [FG85] J. Indian Math. Soc. (N.S.) 49 (1985) 249–256, and [FG91] ibid. 56 (1991) 217–228;
  - [BP09, Theorem 1] (first complete proof of intermediate growth for Fabrykowski–Gupta);
  - [BKN, Theorem 1.2 and Example 1.6] (amenability; both are GGS groups generated by two elements of order 3);
  - [BGŠ, §1.6] for the definitions.
- **M4.**
  - Part (a) is proved for *bipartite* Cayley graphs in [BKS, Lemma 9.1(i)] and [BKS, Theorem 1.4], first bullet. The
    argument there (Claim 9.2 and the odd cut counts) does not use bipartiteness.
  - Weilacher [Wei, Proposition 1] proves the Baire-measurable analogue for $\Gamma=\Delta\times\mathbb Z$ with
    $\lvert\Delta\rvert$ odd and any $S$.
  - [BHT, §6] use the same parity argument for $H\times P$ with $\lvert V(H)\rvert$ odd.
  - Part (b) is the second paragraph of the proof of [BKS, Proposition 9.7] (a generator with image of order two has
    even order). It is stated for bipartite graphs, but the argument is general.
  - The structure theorem is [SW79, Theorem 5.12].
- **M5.**
  - I did not find (a) stated in the literature. Its block construction parallels the Borel construction in
    [BKS, Lemma 9.1(ii)] (bipartite, $\lvert\Delta\rvert$ even).
  - For the example (b):
    - Weilacher's [Wei, Theorem 2(2)] covers only abelian $\Delta\times\mathbb Z$, and $\mathbb Z\times A_4$ is not
      abelian.
    - [BKS, Theorem 1.4] needs a bipartite graph, and this one contains triangles.
    - Csóka–Lippner needs non-amenability.
  - So the example is not covered by the literature I found.

**References (short keys).**
- [BKS] M. Bowen, G. Kun, M. Sabok, arXiv:2106.01988.
- [CGMTD] C. Conley, D. Gaboriau, A. Marks, R. Tucker-Drob, arXiv:2104.07431.
- [CL] E. Csóka, G. Lippner, Groups Geom. Dyn. 11 (2017); arXiv:1211.2374.
- [Wei] F. Weilacher, Israel J. Math. 263 (2024); arXiv:2104.14646.
- [BHT] F. Bencs, A. Hrušková, L. M. Tóth, Discrete Math. 347 (2024); arXiv:2101.12577.
- [BKN] L. Bartholdi, V. Kaimanovich, V. Nekrashevych, Duke Math. J. 154 (2010) 575–598; arXiv:0802.2837.
- [BP09] L. Bartholdi, F. Pochon, Groups Geom. Dyn. 3 (2009) 525–539; arXiv:0712.4005.
- [BGŠ] L. Bartholdi, R. Grigorchuk, Z. Šunić, *Branch groups*; arXiv:math/0510294.
- [GS83], [FG85], [FG91]: as above.
- [SW79] P. Scott, T. Wall, in *Homological Group Theory*, LMS Lecture Note Ser. 36 (1979).
- [Tim19] Á. Timár, as cited in [BKS].
