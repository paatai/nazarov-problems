Curated by Paata Ivanisvili

# N110, sixteenth file: statements for blind reconstruction (no hints)

Problem id: N110. PARTIAL: the question of the source is not decided by these statements.

**Setting.** For a convex body $K\subset\mathbb R^d$ and a unit vector $u$: $P_K(u)$ is the volume of the projection of $K$ to $u^\perp$, $A_K(u,t)=\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})$, $M_K(u)=\max_tA_K(u,t)$.
$E\cong\mathbb R^{15}$ is the space of traceless Hermitian $4\times4$ matrices with $\langle x,y\rangle=\operatorname{tr}xy$; $SU(4)$ acts on $E$ by conjugation. $\mathbb R^d=E\oplus F$ is an orthogonal sum, $\dim F\ge0$, and $SU(4)$ acts trivially on $F$. No smoothness and no closeness to a ball is assumed.

**Theorem 58.** Let $K\subset\mathbb R^d$ be an $SU(4)$-invariant convex body for which $P_K$ and $M_K$ are constant. Then $K$ is a ball.

(May be used: a convex body with $P_K\equiv M_K\equiv$ const is a ball. Computer-assisted proofs with rigorous arithmetic are allowed.)

**Corollary 62.** Let $K\subset\mathbb R^d$ be a convex body with constant $P_K$ and $M_K$ that is invariant under a non-trivial compact connected group which acts polarly on a subspace $E$ (some linear subspace of $E$ meets every orbit, and meets the orbits orthogonally) and trivially on $E^\perp$. Then $K$ is a ball, except possibly if every irreducible factor of the group has a Weyl group of type $A_3$ with multiplicity $1$ or $4$, $A_r$ ($r\ge4$), $D_{2j+1}$ ($j\ge2$), or $E_6$.
(May be used: Theorem 58, and the same statement with the longer list of exceptions $A_r$ ($r\ge3$), $D_{2j+1}$ ($j\ge2$), $E_6$.)
