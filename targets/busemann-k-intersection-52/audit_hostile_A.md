Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N118, Busemann's inequality for k-intersection bodies, all k < n/2)

Audited file: `targets/busemann-k-intersection-52/constructor_A.md`, md5 `29ba841028e9985446702696125483c2` (unchanged during the audit).
Rules: `/tmp/work/RULES_AUDIT2.md`. Started 08:06 PT, first version 08:34 PT, final version 08:38 PT, 22 December 2026. No `blind_*` file was opened. `constructor_A2.md` (further consequences) was not read and is not covered.
Own code: `code_audit_A/`.

## 1. Verdicts

| claim | verdict |
|---|---|
| Lemma A, Lemma B, Lemma C | **VALID** |
| Theorem 1, the inequality with the constant $A_{n,k}$, all $n\ge2$, all real $0<k<n/2$, all complex $F\in L^p(S)$ | **VALID** |
| Theorem 1, equality exactly for $F=c\langle Mx,x\rangle^{-(n-k)/2}$ | **VALID** |
| Lemma D (definition of $I_kK$ in Fourier form) | **VALID WITH FIXES** (one clause, R2) |
| Corollary 2 (the conjecture of the sheet, with equality cases) | **VALID** |
| Corollary 3 (reversed inequality for $k>n/2$, with equality cases) | **VALID** |
| Corollary 4 (Yaskin's Question 1, both ranges) | **VALID** |
| Corollary 5 (norm 1 of the spherical Radon transform between the dual exponents) | **VALID WITH FIXES** (one clause, R3) |
| Section 5 and Section 8 (meaning for the sheet, proposed text) | acceptable after R1, R4, R5; accepted wording in Section 8 below |
| Novelty | no earlier proof found; NEW AS FAR AS I CAN TELL, for the sharp constant and the equality cases |

So the question of the sheet is **solved**: the conjecture (5) of Alfonseca-Nazarov-Ryabogin-Yaskin is true for all $1\le k<n/2$ and all origin-symmetric star bodies for which $I_kK$ exists, with equality only for centred ellipsoids.
I tried to break the proof at each of the eight points of Section 7 of the file and at some others (Section 5 below) and did not succeed.

## 2. Required fixes (all minor, all fully specified; in the proofs of the file only R2 and R3 add one clause each)

**R1. "The derivative of $J$ at $G$" (Section 3 of the file and the proposed proof for the sheet, Section 8).** $J$ takes the value $+\infty$ in every neighbourhood of $G$: if $|G+\varepsilon h|>1$ on a set of positive measure (for example $h=G$), then
$|G+\varepsilon h|^{x+1}$ grows exponentially in $x$ and $J[G+\varepsilon h]=+\infty$ for all $\varepsilon>0$. So $J$ has no derivative at $G$ in the direction $h$ for general $h$. The proof in Section 4.3 is not affected: it uses only the two tangent inequalities
$\mathrm{Re}\,B(h,h)\ge0$ and $|a|^{x+1}\ge G^{x+1}+(x+1)G^x\,\mathrm{Re}\,h$, $h=a-G$, which are true pointwise and may be integrated. On the sheet the sentence must be replaced as in Section 8 below; in Section 3 of the file "its derivative at the Gaussian is" should be read as "it has at the Gaussian the supporting linear functional".

**R2. Lemma D(b).** After "The spherical Radon transform is injective on even continuous functions" the identity $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$ is known only outside the origin. Add: "The difference of the two sides is a distribution supported at $0$ and homogeneous of degree $-k>-n$, so it vanishes." (The file gives this argument later, in the proof of Corollary 4(b).)

**R3. Corollary 5.** For $f$ only in $L^{n/(n-k)}$ the defining relation of $R_kf$ has a meaning only for almost all $H$. Add: "(for smooth $f$ and all $H$; then by density, and for general $f$ for almost all $H$)".

**R4. Section 5, second bullet from the end.** Item (2) of the sheet is *not* independent of Theorem 1 in general: if all $k_i\le n/2$, it follows from Corollary 2 and Hölder's inequality with the exponents $n/k_i$ ($\sum k_i=n$),
$\int\prod\rho_{L_i}^{k_i}\le\prod(\int\rho_{L_i}^n)^{k_i/n}$, with equality for balls; the same argument gives always its last sentence ($\int\rho_{I_kK}^{jk}$ for $jk<n$). Only the case with one $k_i>n/2$ is additional. The rest of the bullet is correct: (1), (4) and the inequality in (9) are special cases; (3) and (7) are weaker (the right sides are at least $1$);
(6) is weaker by the theorem of Lutwak and Zhang; (8) follows for $k\ge n/4$; (5), the remainder term in (9), (8) for $k<n/4$ and (10) do not follow.

**R5. Proposed line "Literature status: SOLVED in this project ...".** The line "Literature status" describes the literature. It must stay "STILL OPEN for $1<k<n/2$ ...", and the solution belongs to "Our progress".

## 3. The proof, line by line (own derivations)

**Normalization (4.0).** $\kappa>n/4>k/2$ iff $k<n/2$. If $\int_S|F|^p=\omega$, then $N=|F|^{-1/(n-k)}$ satisfies $N^{-n}=|F|^p$, so $\int e^{-\pi N^2}=\frac1\omega\int_S|F|^p=1$. Correct.

**Lemma A.** (a): $\int e^{-\pi PN^2}=P^{-n/2}$ by scaling. (b): $u(x/\sqrt s)=u(x)$ because $u$ has degree $0$; the exponent is $-\pi N^2(1+1/s)$, so the integral is $s^{-n/2}(1+1/s)^{-n/2}=(1+s)^{-n/2}$. The phase of $F$ drops out, but only in this term; it does not drop out in (6), where the
sharp Hausdorff-Young inequality is used for the complex function $f$, which is allowed. By Plancherel $\int g(\xi)\overline{g(\sqrt s\xi)}d\xi=(1+s)^{-n/2}$: the transform of $s^{-n/2}f(\cdot/\sqrt s)$ is $g(\sqrt s\,\cdot)$. Correct.

**Lemma B.** $\int_1^\infty r^{2(k-1)}r^{-(n-1)}dr=\int_1^\infty r^{2k-n-1}dr<\infty$ iff $k<n/2$; so $\tilde A\in L^2(S)\subset L^1(S)$ and $|\xi|^{-k}\tilde A(\xi/|\xi|)$ is locally integrable, since $k<n$. First exchange: $\int_0^\infty t^{n-k-1}\int|f(tx)||\hat\varphi(x)|dx\,dt=m_0\int|F||\hat\varphi|<\infty$, as $F\in L^p(S)\subset L^1(S)$ has degree
$-n+k>-n$. Then $\int f(tx)\hat\varphi(x)dx=\int t^{-n}g(\xi/t)\varphi(\xi)d\xi$ (all functions in $L^1$), $t^{n-k-1}t^{-n}dt=t^{-k-1}dt=r^{k-1}dr$ with $r=1/t$, and the second exchange is justified by the first part. So $\hat F$ is the function (2), for $F$ only in $L^p(S)$. Correct. No continuity of $F$ and no symmetry is used.

**Lemma C, Step 1.** With $r=e^v$, $\sqrt s=e^{-t}$: $s^{\kappa-1}ds=2e^{-2\kappa t}dt$ and $r^{n-1}a(r)\overline{a(\sqrt sr)}dr=e^{nt/2}Ua(v)\overline{Ua(v-t)}dv$. So $B(a,a)=2\int_0^\infty e^{-2\beta t}\langle Ua,Ua(\cdot-t)\rangle dt$ with $\beta=\kappa-\frac n4$, and
$2\,\mathrm{Re}\int_0^\infty e^{-2\beta t+2\pi it\tau}dt=\frac{4\beta}{4\beta^2+4\pi^2\tau^2}>0$. This agrees with the file. For $\beta\le0$ the form is not bounded on $\mathcal H$: here $k<n/2$ is used.

**Lemma C, Step 2.** $B$ is sesquilinear and bounded on $\mathcal H$ ($|B(a,b)|\le\|a\|\|b\|/(\kappa-\frac n4)$), so $\mathrm{Re}B(a,a)=B(G,G)+\mathrm{Re}(B(h,G)+B(G,h))+\mathrm{Re}B(h,h)$. The term $B(h,G)$ has $G(\sqrt sr)=e^{-\pi sr^2}$. In $B(G,h)$, $\rho=\sqrt sr$ gives $r^{n-1}dr=s^{-n/2}\rho^{n-1}d\rho$ and $G(\rho/\sqrt s)=e^{-\pi\rho^2/s}$; with $x=1/s$,
$s^{\kappa-1-n/2}ds\to x^{-\kappa+1+n/2-2}dx=x^{n/2-\kappa-1}dx=x^{k/2-1}dx$, because $\frac n2-\kappa=\frac k2$. Correct. The sum of the three brackets is $x^{\kappa-1}$ on $(0,1)$ and $x^{k/2-1}+x^{\kappa-1}-x^{k/2-1}=x^{\kappa-1}$ on $(1,\infty)$; so $c\int_0^\infty x^{\kappa-1}e^{-\pi xr^2}dx=r^{-2\kappa}=r^{-(n-k)}$ and $r^{n-1}r^{-(n-k)}=r^{k-1}$. Correct.
Convexity: $z\mapsto|z|^{x+1}$ is convex and $C^1$ on $\mathbb C=\mathbb R^2$ for $x>0$; its gradient at $G>0$ is $(x+1)G^x$ in the real direction. The weight $w\ge0$ is multiplied after the division by $x+1$; $w>0$ on $(1,\infty)$ iff $\kappa>k/2$ iff $k<n/2$. Integration is allowed, since the linear terms converge absolutely by Tonelli ($c^{-1}\int r^{k-1}|h|dr$) and the terms with $G$ are finite; if $J[a]=+\infty$, there is nothing to prove.

**Lemma C, Step 3.** $B$ and the powers scale with $\lambda^{-n}$, $A$ with $\lambda^{-k}$; $|\zeta|=1$ does not change $J$. (4) for $G(\lambda\,\cdot)$ is an inequality between differentiable functions of $\lambda$ with equality at $\lambda=1$, so $nJ[G]=kA[G]$; Section 4.6 confirms it by a direct computation, which I repeated: $J[G]=\frac{\pi^\kappa}\omega\frac{\Gamma(k/2+1)}{\Gamma(n/2+1)}$ and with $\omega=2\pi^{n/2}/\Gamma(n/2)$ this is $\frac kn\cdot\frac12\pi^{-k/2}\Gamma(\frac k2)$.
(4) for $\zeta a(\lambda\,\cdot)$, multiplied by $\lambda^n$: $J[a]\ge\lambda^{n-k}|A[a]|-\lambda^n(A[G]-J[G])$. At $\lambda^k=|A[a]|/A[G]$ this is $\lambda^nJ[G]=J[G](|A[a]|/A[G])^{n/k}$. Correct; for $A[a]=0$ let $\lambda\to0$.

**(5).** $\int_S|B(a_\theta,a_\theta)|d\theta\le\int_0^1s^{\kappa-1-n/4}ds\,\|g\|_2^2<\infty$. So Fubini's theorem holds for the first term and Tonelli's for the second, and $J[a_\theta]<\infty$ for almost every $\theta$ (a consequence of (6)). $|\hat F(\theta)|=|A[a_\theta]|/m_0$ almost everywhere.

**(6).** $\|g\|_Q^Q\le(P^{1/P}Q^{-1/Q})^{nQ/2}(P^{-n/2})^{Q/P}=P^{\frac{nQ}{2P}-\frac{nQ}{2P}}Q^{-n/2}$. The constant is the one of Babenko and Beckner in the normalization $e^{-2\pi ix\xi}$ (see Section 4 below). All exponents $Q\ge2$ are needed. For $Q=2$ it is Plancherel.

**The end of 4.4.** The right side of (5) is at most $c\int_0^1s^{\kappa-1}(1+s)^{-n/2}ds+c\int_1^\infty w(x)(x+1)^{-n/2}dx=\omega J[G]$, since $\omega\int r^{n-1}e^{-\pi(1+s)r^2}dr=(1+s)^{-n/2}$. This gives $\int_S|\hat F|^q\le\omega(A[G]/m_0)^q$. Constant: $A[G]/m_0=\pi^{n/2-k}\Gamma(\frac k2)/\Gamma(\frac{n-k}2)$, which is the known transform of $|x|^{-n+k}$ on $S$ (check: $n=3$, $k=2$ gives $1/\pi$), and the factor $\omega^{1/q-1/p}=\omega^{2k/n-1}$. Correct.

**Equality (4.5).** Equality in (1) forces $\int_1^\infty w(x)[(x+1)^{-n/2}-\int|g|^{x+1}]dx=0$ with a nonnegative bracket and $w>0$, so (HY) is an equality for almost every $x>1$, $P=(x+1)/x\in(1,2)$; one such $x$ suffices. By Lieb's theorem $f=C\exp(-\langle Mx,x\rangle+\langle b,x\rangle)$, $b\in\mathbb C^n$. For almost every $\theta$ the identity holds for almost every $r$; comparison of polynomials in $r$
gives $\log|C|=0$, $\mathrm{Re}\langle b,\theta\rangle=0$, $\pi N^2=\langle M\theta,\theta\rangle$, and since $u(\theta)$ does not depend on $r$, $\mathrm{Im}\langle b,\theta\rangle=0$. Hence $b=0$, $u=C$. Correct for complex $F$. Conversely, the quotient in (1) is invariant under $F\mapsto F\circ T$: $\widehat{F\circ T}=|\det T|^{-1}\hat F(T^{-*}\cdot)$, and $\int_Sh(T\theta)d\theta=|\det T|^{-1}\int_Sh$ for $h$ of degree $-n$; exponents: $-1+\frac1q=-\frac1p$. Correct.

**Lemma D.** (a) I computed both asymptotics. Left: $\int\!\!\int\hat\Gamma(y,\varepsilon z')e^{-\pi|y|^2-\pi|z'|^2}$; the part $|y|>\varepsilon|z'|$ gives $\log\frac1\varepsilon\int_{S\cap H}\hat\Gamma+O(1)$ (degree $-k$, dimension $k$), the part $|y|<\varepsilon|z'|$ is $O(1)$. Right: $\int\!\!\int\Gamma(y,z)e^{-\pi|y|^2-\pi\varepsilon^2|z|^2}$; the part $|z|>|y|$ gives $\log\frac1\varepsilon\int_{S\cap H^\perp}\Gamma+O(1)$, the part $|z|<|y|$ is $O(1)$. The case $k=1$ is included. (b) The averages over $SO(n)$ are smooth outside $0$; the Radon transform for $k$-dimensional subspaces is injective on even continuous functions; the averages converge uniformly on $S$ to $F_K$ and $\|\cdot\|_L^{-k}$. Correct with R2.

**Corollary 2.** $\int_S|\hat F_K|^{n/k}=(\frac{n-k}k)^{n/k}n|L|$ and $\int_S|F_K|^{n/(n-k)}=n|K|$. The constant for balls is the $C_{n,k}=\kappa_n^{2k-n}\kappa_{n-k}^n/\kappa_k^n$ of the sheet. The equality statement passes from almost every $x$ to every $x$ by continuity. Conversely, for an ellipsoid $I_kK$ exists and is an ellipsoid. Correct.

**Corollary 3.** $L=I_kK$ iff $K=I_{n-k}L$. Corollary 2 for $L$ and $n-k<n/2$ gives $|K|^{n-k}\le C_{n,n-k}|L|^k$, which is the reversed inequality. Correct. The case $k=n-1$ is Busemann's inequality for $L$.

**Corollary 4.** (a) is Theorem 1. (b) $\hat F_K$ and $H$ differ by a distribution supported at $0$ of degree $-k>-n$, hence they are equal; $H\in L^{n/k}(S)$, and $n/k=n/(n-k')$ with $k'=n-k\in(0,\frac n2)$, so $H$ is an admissible function in Theorem 1 for $k'$; $H$ may change sign, which Theorem 1 allows; $\hat H=F_K$ because $F_K$ is even. Correct. If $\hat F_K\notin L^{n/k}(S)$, the left side is $+\infty$, as the file says.

**Corollary 5.** $A_{n,k}\omega^{1/p-1/q}$ is the value for $F=|x|^{-n+k}$, so the normalized inequality has constant $1$. In the notation of Yaskin (his operator $I_p$ with $I_p1=1$, real $0<p<n/2$) Theorem 1 says that the norm $L^{n/(n-p)}\to L^{n/p}$ is $1$; his Theorem 2 has $(n/2p)^{p/2}$.

## 4. Cited theorems against their sources

* **(HY), Babenko, Beckner.** Quoted in the introduction of M. Christ, arXiv:1406.1210v1, (1.1)-(1.3), with $e^{-2\pi ix\cdot\xi}$: $\|\hat f\|_q\le A_p^d\|f\|_p$, $p\in[1,2]$, $A_p=p^{1/2p}q^{-1/2q}$. This is the form in 4.0. Complex $f$ is allowed. Bibliographic data of Beckner's and Lieb's papers checked (Crossref).
* **(L), Lieb.** Same introduction, (1.4) and the sentence after it: for $p\in(1,2)$ all extremizers are $ce^{-Q(x)+x\cdot v}$, $v\in\mathbb C^d$, $c\in\mathbb C$, $Q$ a positive definite real quadratic form. This is the form in 4.0; functions $f$ with complex values are included. That $Q$ is real is not essential for the proof: the comparison on rays would exclude a complex $M$ as well, because $u(r\theta)$ does not depend on $r$. I did not have Lieb's paper itself; the constructor says the same.
* **Gressman, Stein** (author's preprint of 8 November 2005, read; J. Anal. Math. 100 (2006), 211-222): Theorem 1: for $1\le p\le2$, $z=-\frac Qp+i\tau$, $z\ne-Q$, every regular homogeneous distribution $F$ of degree $z$ satisfies $\|\hat F\|_{L^{p'}(S)}\le C(z)\|F\|_{L^p(S)}$, "a la Hausdorff-Young"; proof by the weak-type inequality. No sharp constant, no extremals. The credit in the file is right.
* **Yaskin** (arXiv:2208.03882v1; J. Funct. Anal. 2024): Question 1 is for real $0<p<n$, with (6) for $p<n/2$, (7) for $p>n/2$ and "equality if and only if $K$ is a centered ellipsoid". Corollary 4 answers it in full. The power of a function that may change sign is understood with the absolute value. His Theorems 2, 3, 5 are quoted correctly.
* **Definition of $I_kK$.** The survey and the sheet have $\mathrm{vol}_k(L\cap H)=\mathrm{vol}_{n-k}(K\cap H^\perp)$ for all $k$-dimensional $H$; the same in Lemma D.

## 5. Attempts to break the proof

1. *Is $k<n/2$ really used?* Yes, three times (Lemma B, $\beta>0$, $w>0$). For $k=n/2$ all three quantities degenerate together and (1) is Plancherel's identity; for $k>n/2$ the inequality (1) is false near ellipsoids, by Yaskin's local theorem. So the proof does not prove too much.
2. *Unbounded or vanishing $F$.* $F$ may vanish on a set of positive measure ($N=\infty$, $f=0$ there) and may be unbounded; Lemma A and Lemma B hold. Numerically, thin spikes and dents give quotients below $1$.
3. *Odd and complex $F$.* No parity is used in the proof. For the odd function $F=Y_1$ (a spherical harmonic of degree $1$) the quotient of the two sides of (1) is $0.877$, $0.925$, $0.739$ for $(n,k)=(5,2),(7,3),(3,1)$; it tends to $1$ as $k\to n/2$, as it must.
4. *$n=2$.* $0<k<1$, $\kappa=1-\frac k2>\frac12$. All steps hold. For even $F$ this is Lieb's inequality on the circle.
5. *Is it a trivial consequence of the Hausdorff-Young inequality with the exponents $p$, $q$?* No: for $F$ cut off to $\delta<|x|<1/\delta$ both sides grow like powers of $\log\frac1\delta$ with the different exponents $\frac1p>\frac1q$, so the limit gives nothing. The proof needs all $Q\ge2$ and the quadratic terms.
6. *Hidden assumption in (6):* $f\in L^P$ for all $P>0$ by Lemma A(a). *Hidden assumption in (5):* measurability of $\theta\mapsto J[a_\theta]$: $g$ is continuous. No gap.
7. *$J=+\infty$:* only the tangent argument may be used, not a derivative (R1).
8. *Statement (4) for functions $a$ that are not transforms of anything:* true for every $a\in\mathcal H$; tested (next section).

## 6. Numerical tests (own code, nothing taken from the constructor's code)

* `theorem1_test.py` (output `theorem1_test.txt`): the quotient of the two sides of (1) by multipliers of spherical harmonics $\gamma_l=(-i)^l\pi^{n/2-k}\Gamma(\frac{k+l}2)/\Gamma(\frac{n-k+l}2)$, for zonal functions of all degrees with complex coefficients, for functions of $|y|,|z|$, $\mathbb R^n=\mathbb R^a\times\mathbb R^b$ (non-convex bodies with spikes or dents), and for $n=3$ without any symmetry; $(n,k)=(5,2),(7,3),(3,1),(7,2),(9,4),(3,1.3),(4,1.9)$, and $(3,0.6)$ without symmetry.
  More than 6000 random functions; from each of them a monotone ascent was started: the largest quotient is $1.000000000$ up to rounding, and the ascent converges to $1$, not above; ellipsoids give $1.000000000$.
* `lemmaC_test.py` (`lemmaC_test.txt`): Lemma C for 600 random complex functions $a$ on a ray for each of seven pairs, not only transforms: (4) and (3) hold in all cases, the smallest quotient in (3) is $1.0003$; $J[G]/(\frac knA[G])=1.0000$; $\mathrm{Re}B(a,a)>0$; the first variation at $G$ in directions with $|G+\varepsilon h|\le1$ equals $\int r^{k-1}h$ with relative error below $2\cdot10^{-6}$; $J[1.01\,G]=\infty$ (R1). For $k>n/2$, $w<0$ and $\beta<0$.
* `pipeline_zonal.py` (`pipeline_zonal.txt`): the whole chain for complex zonal $F$ without symmetry, $(n,k)=(3,1),(5,2),(7,3),(3,1.3),(5,0.8)$; $g=\hat f$ is computed on rays by quadrature with a closed form of the radial integral. Relative error of (2): at most $1.6\cdot10^{-3}$. $(1+s)^{n/2}\int g\,\overline{g(\sqrt s\,\cdot)}=1.000$ (Lemma A(b), with the phase). $Q^{n/2}\int|g|^Q\le1$ for $Q=2,2.5,3,4,6$, equal to $1$ for $Q=2$ and for ellipsoids.
  The quotient in (3) is at least $1$ on every ray, $\int_SJ[a_\theta]d\theta\le\omega J[G]$, and for ellipsoids all are $1.00000$. Example $(5,2)$, complex $F$: $1.0173$ (minimum over the rays), $0.98634$, and $\int_S|\hat F|^q$ is $0.95291$ of its bound.
* `pipeline_test.py` (`pipeline_test.txt`): the same for $n=2$, $k=0.7$ and $0.3$, on two grids: a complex function on the circle without symmetry, an even function with two pairs of bumps (a non-convex body), and an ellipse. The chain holds; the smallest quotient in (3) is $1.0004$, for the ellipse all quantities are $1.00000$. (In a first run with linear interpolation one quotient was $0.9994$; with the finer rule it is $1.0010$. So this was an error of the quadrature.)

## 7. Novelty

Searches on 22 December 2026: arXiv (49 queries: $k$-intersection bodies, Busemann intersection inequality, sharp Hausdorff-Young, homogeneous distributions, cosine and Radon transforms, $L_p$ intersection bodies, Fourier mean bodies; authors Yaskin, Haddad, E. Milman, Gressman, Christ, Koldobsky, Paouris, Rubin, Ryabogin, Langharst), a citation index, web search. Results:

* Works citing Koldobsky-Paouris-Zymonopoulou 2011 (32), Yaskin 2024 (4), Gressman-Stein 2006 (2), the survey of 2023 (2), Adamczak-Paouris-Pivovarov-Simanjuntak 2024 (11): titles read, none treats the sharp inequality for $k\ge2$.
* Langharst, Manui, Zvavitch, arXiv:2601.20117v3, Theorem 15: the related inequality for Fourier mean bodies only for $p\in(0,1]$, $n/p\in\mathbb N$; "We do not know if (20) can hold for any $p>1$." So the gap was open there in 2026.
* Adamczak et al., arXiv:2211.16263, Theorem 2.3: exponents $p\in[-1,0)$ with $n/|p|\in\mathbb N$, that is $0<k\le1$. Paouris, Pivovarov, Simanjuntak, arXiv:2608.06081 (August 2026): new proof for $k=1$. Langharst, arXiv:2612.30263, and Gardner, arXiv:2612.18950 (both December 2026): Lieb-Thirring inequalities, and $L_p$ centroid bodies with $p\ge1$; not this question.
* Lin, Xiong, arXiv:2510.26381 and Milman, Shabelman, Yehudayoff (Invent. Math. 2025): intersection bodies of lower order in the sense of Lutwak, and $k=1$; other objects. You, arXiv:2611.34157 (November 2026), Theorem 1.3: "bi-dual $m$-intersection bodies", averages of powers of section volumes; another object, in spite of the name.
* Gressman-Stein: no sharp constant. No later paper with a sharp form was found. Haddad (2024-2026), Yaskin (2024-2026): nothing on this question. Recent work on sharp Hausdorff-Young inequalities (arXiv:2609.10424, 2611.02597) is about groups and quantum spaces.

Verdict: the sharp inequality for $1<k<n/2$ with $n/k\notin\mathbb N$, its complex form (Theorem 1) and the equality cases are **new as far as I can tell**. The proof is short and uses only known theorems; the new element is the convex functional $J$ on rays with the quadratic forms $\langle\hat f,\hat f(\sqrt s\,\cdot)\rangle$ in place of the exponents below $2$.

## 8. Accepted wording for the sheet

**Status lines** (first page):

```latex
\textbf{Literature status:} STILL OPEN for $1<k<n/2$ (see Section~\ref{sec:prev}); for every $n/2<k<n$ the question as printed in \cite{KPZ11} has a
negative answer, by \cite[Theorem~5]{Yas24} and duality.\\
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- solved: yes, the conjecture holds for all $1\le k<n/2$ and all origin-symmetric star bodies for which $I_kK$ exists,
with equality only for centred ellipsoids. For $n/2<k<n$ the reversed inequality holds, with the same equality cases. The result is the sharp form of the Hausdorff--Young inequality for homogeneous functions
of Gressman and Stein \cite{GS06}; it also answers Yaskin's question for real parameters (item (0) of Section~\ref{sec:our}).
```

**New first item and its proof** (the constructor's text with R1, R4 and small additions; it was test-compiled in a copy of the sheet, without overfull lines or undefined references):

```latex
\item[(0)] \textbf{The conjecture holds for all $1\le k<n/2$ and all star bodies}, with equality only for centred ellipsoids; for $n/2<k<n$ the reversed inequality holds, with the same
equality cases. More generally, let $0<k<n/2$ be real, $p=\frac n{n-k}$, $q=\frac nk$, and let $F\in L^p(S^{n-1})$ be a complex function, extended to $\R^n\setminus\{0\}$ as a homogeneous
function of degree $-n+k$. Then
\[
\|\widehat F\|_{L^q(S^{n-1})}\le A_{n,k}\|F\|_{L^p(S^{n-1})},
\]
where $A_{n,k}$ is the constant that gives equality for $F=|x|^{-n+k}$; for $F\ne0$ equality holds only for $F(x)=c\,\langle Mx,x\rangle^{-(n-k)/2}$ with $c\in\C$ and a positive definite matrix $M$. This is the
Hausdorff--Young inequality for homogeneous functions of Gressman and Stein \cite[Theorem~1]{GS06} with the sharp constant. It answers Yaskin's question for a real parameter
\cite[Question~1]{Yas24} with yes for all origin-symmetric star bodies and all real $0<k<n$, $k\ne n/2$ (for $k>n/2$ the left side of his inequality is $+\infty$ if $\widehat{\|\cdot\|_K^{-n+k}}$ is not a function in
$L^{n/k}(S^{n-1})$). Items (1), (3), (4), (6), (7) and the inequality in (9) without the remainder term are now special cases or weaker forms; (2) with all $k_i\le n/2$ and (8) with $k\ge n/4$ follow from (0) and
H\"older's inequality.

\smallskip\noindent\textbf{Proof of (0).} Let $\|F\|_p^p=|S^{n-1}|$, $N=|F|^{-1/(n-k)}$, $u=F/|F|$, $f=u\,e^{-\pi N^2}$ and $g=\widehat f$. Then $\int|f|^P=P^{-n/2}$ for all $P>0$, and
\[
\int g(\xi)\overline{g(\sqrt s\,\xi)}\,d\xi=\int f(x)\,\overline{s^{-n/2}f(x/\sqrt s)}\,dx=(1+s)^{-n/2}\qquad(s>0),
\]
because $u$ is homogeneous of degree $0$. By the sharp Hausdorff--Young inequality \cite{Bab61,Bec75}, $\int|g|^{Q}\le Q^{-n/2}$ for all $Q\ge2$. For $F=|x|^{-n+k}$ we have $g=e^{-\pi|\xi|^2}$ and equality. Since
$F$ is a multiple of $\int_0^\infty t^{n-k-1}f(t\,\cdot)\,dt$, $\widehat F(\theta)$ is, for almost every $\theta$, the same multiple of $A[a_\theta]=\int_0^\infty r^{k-1}a_\theta(r)\,dr$, where $a_\theta(r)=g(r\theta)$; the integral converges because $g$ is bounded and in $L^2$ and $k<n/2$.
Let $\kappa=\frac{n-k}2$, $c=\pi^\kappa/\Gamma(\kappa)$, $G(r)=e^{-\pi r^2}$, and for bounded functions $a$ on $(0,\infty)$ with $\int_0^\infty r^{n-1}|a|^2dr<\infty$
\[
J[a]=c\,\mathrm{Re}\int_0^1s^{\kappa-1}\!\int_0^\infty r^{n-1}a(r)\overline{a(\sqrt s\,r)}\,dr\,ds
+c\int_1^\infty\frac{x^{\kappa-1}-x^{k/2-1}}{x+1}\int_0^\infty r^{n-1}|a(r)|^{x+1}\,dr\,dx ,
\]
where the second term may be $+\infty$. The first term is a nonnegative quadratic form: after the substitution $r=e^v$ it is a convolution form with the kernel $e^{-(n-2k)|t|/2}$. The weight in the second term is positive because $\kappa>k/2$. Let $h=a-G$. The quadratic form is nonnegative on $h$, and
$|a|^{x+1}\ge G^{x+1}+(x+1)G^x\,\mathrm{Re}\,h$ for $x\ge1$ by convexity. Hence $J[a]-J[G]$ is at least
\[
c\,\mathrm{Re}\int_0^\infty r^{n-1}h\Bigl[\int_0^1x^{\kappa-1}G^x\,dx+\int_1^\infty x^{\frac k2-1}G^x\,dx+\int_1^\infty(x^{\kappa-1}-x^{\frac k2-1})G^x\,dx\Bigr]dr=\mathrm{Re}\int_0^\infty r^{k-1}h\,dr,
\]
since $c\int_0^\infty x^{\kappa-1}e^{-\pi xr^2}dx=r^{-(n-k)}$; the second integral comes from the factor $a(\sqrt s\,r)$, with $x=1/s$. So $J[a]\ge J[G]+\mathrm{Re}\,A[a]-A[G]$. Replace $a(r)$ by $\zeta a(\lambda r)$, $|\zeta|=1$, and optimize over
$\lambda>0$: $J[a]\ge J[G]\,(|A[a]|/A[G])^{n/k}$. Integrate this for $a=a_\theta$ over $\theta\in S^{n-1}$. By the two facts above $\int_{S^{n-1}}J[a_\theta]\,d\theta\le|S^{n-1}|\,J[G]$. This is the claim. If equality holds, then the Hausdorff--Young inequality is an equality for $f$ and almost all $Q>2$, so $f$ is a
Gaussian $C\exp(-\langle Mx,x\rangle+\langle b,x\rangle)$ by Lieb's theorem \cite{Lie90}; since $|f|=e^{-\pi N^2}$ and $u$ is homogeneous of degree $0$, $b=0$ and $u$ is constant. For $F=\|\cdot\|_K^{-n+k}$ we get the conjecture, since $\rho_{I_kK}^k=\frac k{n-k}\widehat F$ on $S^{n-1}$.
For $k>n/2$ apply the result to $\widehat F$ and $n-k$. $\square$
```

**What remains:** "Nothing in the statement of the problem." (The affine inequality for $\chi$ in the present text of this paragraph was only a possible route; it can be deleted or kept as a remark.)

**Credit** (add): "(0): with a constant that is not sharp the inequality is due to Gressman and Stein \cite{GS06}, and for even functions, with the constant $(n/2k)^{k/2}$, to Yaskin \cite{Yas24}. The proof uses the theorems of Babenko \cite{Bab61}, Beckner \cite{Bec75} and Lieb \cite{Lie90}. The sharp constant and the equality cases are new as far as we can tell, except for the cases listed in Section~\ref{sec:prev} and in (1) and (9)."

**Other places on the sheet that must be changed with (0):** the summary at the beginning of "Our progress" ("partial ...", "remains open"); in the item "Most recent confirmation of openness" nothing (it describes the literature); in (6) the clause "weaker than the conjecture and would follow from it" becomes "it now follows from (0)"; in (9) the sentences "In all other cases these are ... the first real $k$ ..." and "(9) gives no new pair of integers" should be put in the past tense or cut.

**Bibliography:** the three new entries of the file ([Bab61], [GS06], [Lie90]) are correct (Crossref: GS06 volume 100, pages 211-222, DOI 10.1007/BF02916761; Lie90 volume 102, pages 179-208, DOI 10.1007/BF01233426; Beckner volume 102, pages 159-182).
