Curated by Paata Ivanisvili

# N110: polar groups with one good factor

Problem id: N110. Constructor A, thirteenth file (a corollary), Wednesday 30 December 2026, 2:37 AM PT. It uses Theorems 19, 20, 21 of `constructor_A5.md` ([A5]) and Theorem 39 of `constructor_A9.md` ([A9]).

**Status: PARTIAL for N110.** Together with the literature on polar representations the theorems of [A5], [A9] give the following complete statement on what is known for polar symmetry groups.

## 0. Claim

A compact connected group $G\subset O(E)$ acts *polarly* on the Euclidean space $E$ if some linear subspace (a section) meets all orbits and meets them orthogonally. By Dadok's theorem [Dadok 1985] there is a symmetric space whose isotropy representation has the same orbits as $G$ (after an isometry of $E$); it is a product of irreducible representations and a trivial one. So $E=E_0\oplus E_1\oplus\dots\oplus E_k$, $G$ is trivial on $E_0$, and the orbits of $G$ are the orbits of a product $G_1\times\dots\times G_k$ with $G_i$ irreducible and polar on $E_i$, with an irreducible Weyl group $W_i$ (the *type* of the factor).

> **Corollary 50.** Let $d\ge3$, $E\subset\mathbb R^d$, let $G\subset O(E)$ be compact, connected, polar on $E$ and not trivial, and let $K\subset\mathbb R^d$ be a convex body that is invariant under $G$ (acting trivially on $E^\perp$), with $P_K$ and $M_K$ constant. Then $K$ is a ball, except possibly if *every* factor $W_1,\dots,W_k$ is of type $A_r$ with $r\ge3$, $D_{2j+1}$ with $j\ge2$, or $E_6$.

In particular: a counterexample is not invariant under a group that acts on some subspace of dimension $\ge2$ transitively on the unit sphere; and the smallest dimension of a space $E$ on which the corollary leaves a polar group open is $9$ ($SO(4)$ on the traceless symmetric $4\times4$ matrices).

## 1. Proof

$K$ is a union of $G$-orbits, so it is a union of orbits of $G_1\times\dots\times G_k$ (these orbits are the same sets) and it is invariant under every $G_i$, acting on $E_i$ and trivially on $E_i^\perp$. So we can assume $k=1$, $E=E_1$, $G$ irreducible and polar on $E$.

An irreducible finite reflection group $W$ contains $-1$ if and only if all its exponents are odd; the irreducible Weyl groups without $-1$ are $A_r$ ($r\ge2$), $D_{2j+1}$ ($j\ge2$), $E_6$ [Bourbaki, Lie V, VI]. If $-1\in W$, then $-x\in Gx$ for all $x\in E$, because every orbit meets the section, on which $W$ acts by elements of $G$. So [A5, Theorem 20] applies ($\dim E\ge2$, since $G$ is connected and not trivial). This contains the case of rank one, in which $G$ is transitive on the unit sphere of $E$.
If $W$ is of type $A_2$, the section has dimension $2$, and the principal orbits are isoparametric hypersurfaces of $S(E)$ with three principal curvatures. By Cartan's theorem the orbits of $G$ are, up to an isometry, those of $SO(3)$, $SU(3)$, $Sp(3)$ or $F_4$ on the traceless Hermitian $3\times3$ matrices over $\mathbb R,\mathbb C,\mathbb H,\mathbb O$, $\dim E=5,8,14,26$. So $K$ is invariant under this group, and [A5, Theorems 19, 21] and [A9, Theorem 39] apply. $\square$

The smallest dimension: for type $A_3$ the multiplicity of the roots is $m\in\{1,2,4\}$ and $\dim E=3+6m\ge9$; for $A_r$, $r\ge4$, $\dim E=r+\frac{r(r+1)}2m\ge14$; for $D_5$ $\dim E\ge5+20=25$; for $E_6$ $\dim E\ge6+36=42$.

## 2. Remark on the remaining types

For type $A_3$ the method of rank two does not work directly: the kernels of the relations near the special directions are not definite (`log_A.md`, item 54) [numerical]. For the second-order equation in low degrees a relation with a different weight has the right sign for $A_3,\dots,A_6$ (`log_A.md`, item 35) [numerical].

## 3. Steps that an auditor should attack

(1) That invariance under $G$ implies invariance under each $G_i$. (2) The list of Weyl groups without $-1$. (3) Rank one: $\dim E\ge2$.

## 4. Proposed sentence for the sheet

> (ix') Let $K\subset\mathbb R^d$ be a convex body with constant $P_K$ and $M_K$ that is invariant under a compact connected group acting polarly on a subspace $E$ and trivially on $E^\perp$. Then $K$ is a ball, except possibly if the Weyl groups of all irreducible factors are of type $A_r$ ($r\ge3$), $D_{2j+1}$ ($j\ge2$) or $E_6$.
