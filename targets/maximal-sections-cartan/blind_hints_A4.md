Curated by Paata Ivanisvili

# Hints for the blind reader: maximal-sections-cartan, part A4

(From `constructor_A4.md`. Open only after an attempt without hints.)

**Statement 2.** Coordinates in the space of matrices: the middle eigenvalue $\lambda$ of $x$, its eigenline $v$, and the traceless part of $x$ on $v^\perp$. The volume element has the factor $|\det((x-\lambda)|_{v^\perp})|^m$. $K$ is described by $p:=-\det((x-\lambda)|_{v^\perp})\le z(\eta)/2$. The scalar product $\langle x,u\rangle$ depends only on the compression of $u$ to $v^\perp$; for a random $v$ the eigenvalues of this compression have the Dixon–Anderson density.

**Statement 3.** For $m=4$ all integrals over $(x,y)$ at $t=0$, $u=q$ are elementary. $\int_G|\langle x,g\cdot q\rangle|dg$ is found from its Laplacian: a multiple of $(139\xi^4+66\xi^2\eta^2-9\eta^4)/\xi^3$.

**Statement 1.**
1. $-q\in Gq$, so the largest section orthogonal to $q$ is central, and $P_K-M_K=(P_K-A_K)(q)$.
2. For $u=\cos\varepsilon\,q+\sin\varepsilon\,q'$, $m=4$: write $(p-k)_+=(p-k)+(k-p)_+$. The first part is a polynomial of degree $2$ in $t$. The second part is, to the order $4$ in $(\varepsilon,t)$, a multiple of $\int z^4(t+2\eta\varepsilon)^4d\eta$.
3. Compute $M_K-A_K$ up to $\varepsilon^4$ and insert it into the known relation. Use $(\tau+2\eta)^4\ge16\eta^4+32\eta^3\tau$, integrate by parts to bring in $\Lambda=\frac{z'}2+4\eta$, and use the Cauchy–Schwarz inequality against Statement 3. The final constant is $\frac{400}{729}\sqrt{\frac{13}5}<1$.
