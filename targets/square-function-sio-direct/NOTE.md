Curated by Paata Ivanisvili

**Superseded for $0<s\le1$ (22 December 2026, 01:38 PT):** direct proofs of all implications between (i), (ii), (iii) are in `constructor_A.md`. The obstruction below was found for methods that treat each vertex separately; it is avoided there by symmetrization and null forms. For $s>1$ see `constructor_A3.md` and `constructor_A4.md` (they rest on Theorem A′ of `constructor_A2.md`; verified, see `AUDIT.md`, Parts 2 and 3): direct proofs of (iii)⇒(i) and (ii)⇒(i) for all pairs with $\min(s,d-s)\le13$ or $d\le51$. For non-integer $s$ in all dimensions `constructor_A5.md` gives a short proof of (iii)⇒(iv)⇒(i) without compactness, but through the Wolff energy (`AUDIT.md`, Part 4); this does not answer the question. Open, for integers and non-integers: $d\ge52$, $s>13$, $d-s>13$, except some further settled pairs.

# N058: direct proof of (iii) ⇒ (ii) or (ii) ⇒ (i) in Theorem 1.3 of Jaye–Nazarov–Tolsa. OBSTRUCTION note (22 December 2026, 00:21 PT)

**Outcome.** No proof was found. This note records where the direct argument stops (a loss of $\sqrt{\log N}$ for $N$ scales), what exactly is missing, one reformulation, and the special cases in which a direct proof is immediate. Nothing here answers the question of the sheet. The note was not audited, and no literature search was made for the small facts in it; some of them are certainly known.

Notation: $\mu(B(x,r))\le C_0r^s$; $t_j=2^{-j}$; $K_j(x)=t_j^{-s-1}x\,\varphi_j(|x|/t_j)$ with profiles $\varphi_j$ in a bounded subset of $C^1_c([0,2))$; $R_jf(x)=\int K_j(x-y)f(y)d\mu(y)$.

## 1. What the direct argument gives [proved]
**Proposition.** Let $\sum_j\|R_jf\|^2_{L^2(\mu)}\le C_1\|f\|^2$ for all $f$. Then for all $|a_j|\le1$ and every set of $N$ consecutive scales $\big\|\sum_ja_jR_j\big\|_{L^2(\mu)\to L^2(\mu)}\le C\sqrt{\log(2+N)}$.

*Proof.* Let $Q$ be a cube, $u_j=R_j\mathbf 1_Q$, $j<k=j+m$. (a) $|\langle u_j,u_k\rangle_{L^2(\mu|_Q)}|\le\|u_j\|\|u_k\|$, and $\sum\|u_j\|^2\le C_1\mu(Q)$. (b) $K_k$ is odd, so $\langle u_j,R_k\mathbf 1_Q\rangle_{L^2(\mu|_Q)}=\frac12\iint_{Q\times Q}(u_j(x)-u_j(y))\cdot K_k(x-y)\,d\mu d\mu$, and
$|u_j(x)-u_j(y)|\le C|x-y|/t_j$; hence the scalar product is $\le C2^{-m}\mu(Q)$. Use (a) for $m\le\log_2(2+N)$ and (b) for larger $m$: $\|\sum a_ju_j\|^2_{L^2(\mu|_Q)}\le C\log(2+N)\mu(Q)$. The $T1$ theorem for antisymmetric kernels and measures of growth $s$ (Nazarov–Treil–Volberg, Tolsa) finishes the proof. $\square$

The trivial bound is $C\sqrt N$. For (iii) ⇒ (ii) there is one more difficulty, noted in the task: (iii) concerns one fixed profile $\varphi$, and the square functions for other radial profiles do not follow linearly if the Mellin transform of $u^{s+1}\varphi(u)$ has a zero on the critical line.

## 2. Where it stops
(a) and (b) are the only two facts used, and they do not suffice: $\|u_j\|^2=\mu(Q)/N$ for $N$ scales is compatible with both and with $\sum_{j<k}|\langle u_j,u_k\rangle|\approx\log N\,\mu(Q)$. Any bound of the form $\delta^{2-\eta}2^{-\alpha m}$ ($\delta=\|u_j\|\mu(Q)^{-1/2}$, $\eta>0$) has the same defect. What is needed is

> **Missing lemma (linear control).** $|\langle u_j,u_{j+m}\rangle|\le C2^{-\alpha m}\sum_i2^{-\alpha\min(|i-j|,|i-j-m|)}\|u_i\|^2$, with the square functions of finitely many profiles on the right.

Errors that are cubic in $\delta$ are harmless, because $\min(\delta^3,2^{-m})\le\delta^22^{-m/3}$. By a Taylor expansion $\langle u_j,u_k\rangle\approx\frac12\int\operatorname{tr}\big(\nabla u_j(x)\,M_k(x)\big)d\mu(x)$ with the second moment matrix $M_k(x)=\int(x-y)\otimes K_k(x-y)d\mu(y)$; the first factor is an average of $\mu$ with an *even* kernel. For a small perturbation $(1+b)\,\mathcal H^s|_V$ of a plane the
lemma is true by Plancherel's theorem on $V$ (a Calderón reproducing formula expresses the even averages through the odd ones). For general $\mu$ no substitute for this formula was found that does not first show that $\mu$ is close to a plane, i.e. that does not produce the Jones or Wolff energy on the way. The same linear control is the core of (ii) ⇒ (i): the moments of degree $3,5,\dots$ of $\mu$ at the scale $t_j$ have to be bounded, in
the $\ell^2$ sense and linearly, by moments of degree $1$; compactness gives only $o(1)$ in terms of $\delta$, which is not enough.

## 3. A reformulation of (ii) ⇒ (i)
$\frac{Ax}{|Ax|^{s+1}}\psi(|Ax|)$, $A\in GL(d)$ near the identity: differentiation in $A$ produces $(v\cdot x)(x^TBx)^mg(|x|)$, and these span all products of odd polynomials with radial functions. So (ii) ⇒ (i) is, up to the summation over the degree, the statement that (ii) is invariant under $\mu\mapsto A_\#\mu$, uniformly for $A$ near the identity. A direct proof of this *linear invariance* would answer the question; I have none.

## 4. Special cases where a direct proof is immediate (symmetrization)
* $0<s<1$, (ii) ⇒ (i) from the single kernel $\psi\equiv1$. For an odd kernel $k$ with $|k|\le|x|^{-s}$, $|\nabla k|\le|x|^{-s-1}$ let $p_k(x,y,z)=\sum_{cyc}k(x-y)k(x-z)$, $\ell$ = the longest side. If $|x-z|$ is the shortest side, $p_k=k(x-z)[k(x-y)-k(z-y)]+k(y-x)k(y-z)$, so $|p_k|\le C\ell^{-2s}$ for $s\le1$, while $p\ge c\,\ell^{-2s}$ for the Riesz kernel if $s<1$ (Prat).
  Hence $\|T_k\mathbf 1_Q\|^2_{L^2(\mu|_Q)}\le C\|R\mathbf 1_Q\|^2_{L^2(\mu|_Q)}+C\mu(Q)$, and the $T1$ theorem applies. (This is the method of Mateu–Prat–Verdera; the triple integral of $\ell^{-2s}$ is the Wolff energy up to constants, so the energy is only not named.)
* $s=1$, homogeneous kernels $k(x)=|x|^{-1}\omega(x/|x|)$, $\omega$ smooth and odd: in the plane $|p_k|\le C\,c(x,y,z)^2$ with the Menger curvature $c$ (sketch: expand near collinear triples, the terms of order $0$ and $1$ in the angle cancel; for degenerate triangles checked to leading order and numerically only), so again the Cauchy transform controls $T_k$ through testing on cubes. For non-homogeneous kernels $p_k\ne0$ on collinear triples, and the argument fails.

## 5. Recommendation
Leave N058 open. The smallest target worth another attempt is the missing lemma of Section 2 for $s=1$, $d=2$, where $\iiint c^2$ is available as a positive quantity.
