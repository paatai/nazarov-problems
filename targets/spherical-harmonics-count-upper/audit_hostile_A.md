Curated by Paata Ivanisvili

# Hostile audit A: `spherical-harmonics-count-upper` (N089)

Final version, 22 December 2026 (Pacific time). Audited files: `constructor_A.md` (05:56 PT, md5 3d27bee5db7983b3058d04d1ff126034) and the supplement `constructor_A2.md` (06:09 PT, md5 2b04ed213471a15aec3cc5b109db25a0). The supplement has its own section (Section 6) and its own verdict. Of the blind files only `blind_statements_A.md` was opened. Own code: `code_audit_A/`.

Notation as in the constructor's file: $Z=Z(f)$, $N(f)$ components of $Z(f)$, $D(f)$ nodal domains, $j_1=j_{0,1}=2.40482\ldots$, $\theta_n$ the first zero of $P_n(\cos\theta)$, (FK) Faber–Krahn on the sphere, (I) the isoperimetric inequality on the sphere, (S) sign change near every zero.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem 1: $N(f)\le n/\sin\theta_n$; odd $n$: $N(f)\le1+(n-1)/\sin\theta_n$; $\kappa_N\le1/j_1=0.4158\ldots$ | **VALID** (every $n\ge1$, also for singular $f$); credits F1–F4 | new as far as we can tell |
| Corollary 2(a): $\kappa_N<\frac12\le\kappa_D$ | **VALID** | new as far as we can tell ($\kappa_D\ge\frac12$ is known) |
| Corollary 2(b): maximisers of $D$ are singular, quantitative form | **VALID WITH FIXES** (credit: the formula is Leydold's Lemma 8) | new as far as we can tell for $n\ge7$; for $2\le n\le6$ it follows from Harnack's bound |
| Corollary 2(c): $\max N=1,2,3,6$ for $n=1,2,3,4$ | **VALID WITH FIXES** (credit: Harnack for $n\le3$) | only the upper bound 6 for $n=4$ |
| Theorem 3: (a) almost minimal components are rare, (b) $\kappa_N<1/j_1$ | **VALID** | new as far as we can tell |
| Theorem 4(a): $S^d$ | **VALID** | new as far as we can tell |
| Theorem 4(b): flat tori | **VALID WITH FIXES** (credit to Jung, reference for exponential sums) | new as far as we can tell |
| Theorem 5 (supplement `constructor_A2.md`) | **VALID**; the text proposed for the sheet needs fix S1 (Section 6) | new as far as we can tell |

No gap was found in any proof. All fixes concern credits, references and wording (Section 2).

## 2. Required fixes (to be appended to `constructor_A.md` as errata)

**F1 (credit, Jung).** Add to Section 6 and use on the sheet: J. Jung, *Bounding the number of nodal domains of eigenfunctions without singular points on the square*, Israel J. Math. 238 (2020), 1–11, arXiv:1712.09457. He bounds the number of *components of the nodal set*, by counting zeros on a mesh of lines which almost every component must meet twice. Results: at most $(\frac2\pi+O(j^{-1/2}))\,j$ nodal domains for eigenfunctions of the unit square without singular points (Pleijel's constant is $4/j_1^2=0.69$, $\frac2\pi=0.637$), and at most $(\frac2\pi\cos(\theta-\epsilon)+O(j^{-1/2}))\,j$ on $\mathbb R^2/\mathbb Z^2$ for eigenfunctions without singular points whose frequencies avoid a sector of angle $2\theta$. So the idea "components are fewer than the bound for domains allows, count zeros on lines" is not new; new are the use of length together with (FK) and (I), the sphere, and no condition on $f$. Two sentences must be changed:
- Status: "No better upper bound for components was known" becomes "No better upper bound for the components on the sphere was known for large $n$ (for small $n$: Harnack's bound; for the square and for some tori: Jung 2020)".
- Section 5: "For the first time the upper bound for components is not the one for domains" becomes "On the sphere, for large $n$, this is the first upper bound for components which is not the one for domains, as far as we can tell".

For comparison: Theorem 4(b) gives $(\frac1{j_1}+o(1))\,j=0.416\,j$ on every flat torus. In Jung's theorem $2\theta\le\frac\pi2$, because the frequencies are invariant under rotation by $\frac\pi2$; so his constant is at least $\frac{\sqrt2}\pi=0.450$.

**F2 (credit, Leydold 1996).** J. Leydold, Topology 35 (1996), 301–321, has
- the formula in Corollary 2(b): Lemma 8, "Euler's theorem for spherical harmonics", $\mu(u)-\nu(u)-\iota(u)=1$ with $\mu=D$, $\iota=N$, $\nu=\sum(\operatorname{ord}-1)$;
- the first half of Lemma 1.3: Section 2 there states, without proof and without excluding singular curves, that at most one component is invariant under $x\mapsto-x$ and that there is one if the degree is odd.

The parity of $N$ for non-singular $f$ is in A. Eremenko, D. Jakobson, N. Nadirashvili (2007), Introduction. The proofs in the constructor's file are correct and may stay; only the inequality $\mathcal H^1(K_0)\ge2\pi$ and its use are not in these papers.

**F3 (previous results, Harnack).** The zero set of $f$ is a double cover of a real projective curve of degree $n$. Harnack's theorem gives
$$N\le n^2-3n+4\ (n\text{ even}),\qquad N\le n^2-3n+3\ (n\text{ odd}).$$
(Leydold 1996, proof of Proposition 1, for irreducible curves. The space $\mathcal H_n\otimes\mathbb C$ has no common zero in $\mathbb C^3\setminus\{0\}$: it contains $(a\cdot x)^n$ for all $a$ with $a\cdot a=0$. So by Bertini's theorem a generic $f\in\mathcal H_n$ defines a smooth, hence irreducible, complex curve, and by the proof of Lemma 2.1 the bound holds for all $f$.) This is better than the bounds $n^2-2n+2$, $(n-1)^2+3$ quoted on the sheet. Consequences to be stated:
- (c): for $n\le3$ the values $1,2,3$ follow from Harnack's bound. For $n=4$ Harnack's bound is 8, Theorem 1 and parity give 6; that 6 is attained is Leydold's thesis (1993; $k^2+k$ components in degree $2k$).
- (b): for $2\le n\le6$ it follows from Harnack's bound ($D=N+1\le3,4,9,14,23$ against $M_n=4,8,12,18,24$). For $n=7$ Harnack's bound allows $32=M_7$. So the new range is $n\ge7$.
- Theorem 1 is better than Harnack's bound for every $n\ge4$ ($7.87<8$ for $n=4$, $10.46<13$ for $n=5$; for $n\ge6$ from $1/\sin\theta_n\le0.4858(n+0.53)$).

**F4 (credit, Lemma 1.2).** For plane domains the step "(FK) and the isoperimetric inequality give perimeter $\ge2\pi j_1/\sqrt\lambda$ for every nodal domain" is in J. Brüning, D. Gromes, *Über die Länge der Knotenlinien schwingender Membranen*, Math. Z. 124 (1972), 79–82, and in P. Bérard, B. Helffer, *Remarks on the boundary set of spectral equipartitions*, Phil. Trans. R. Soc. A 372 (2014), 20120492, arXiv:1203.3566, formula (3.3). It is used there for lower bounds of the length, not for counting components. The principle "a nodal domain costs length $\ge c/\sqrt\lambda$ by (FK) and the isoperimetric inequality, and the total length is at most $C\sqrt\lambda$" is also used, without constants, in D. Jakobson, D. Mangoubi, *Tubular neighborhoods of nodal sets and Diophantine approximation*, Amer. J. Math. 131 (2009), 1109–1135, arXiv:0707.4045, Section 10.3 (a proof communicated by M. Sodin), and in Nazarov–Sodin (2009), Claims 2.3 and 2.4. So the new points of Theorem 1 are the two sharp constants and the fact that an arc belongs to one component but to two nodal domains.

**F5 (credit, Lemma 2.1).** This is Proposition 1 of `paper/spherical-harmonic-components` (folklore). Cite it.

**F6 (reference, Theorem 4(b)).** The bound $\frac{\lambda S}\pi+M-1$ for the zeros of an exponential sum with $M$ real frequencies in $[-\lambda,\lambda]$ on an interval of length $S$: G. Pólya, Münch. Sitzungsber. 1920, 285–290; R. E. Langer, *On the zeros of exponential sums and integrals*, Bull. Amer. Math. Soc. 37 (1931), 213–239.

**F7 (wording).**
- Section 5, last sentence: "To go from $1/\pi$ to $\frac14$" cannot be meant, because $\kappa_N>\frac14$ is known. Write "To go below $1/\pi$ one has to use the sphere globally".
- Lemma 3.4: "bounded, connected and simply connected open sets".
- The sentence on a random search on flat tori in Section 5 was not checked and should not go on the sheet.

**F8 (the source).** Nazarov and Sodin (ICM 2010, Section 5.2) write about $N(g)$, the number of *components*: "Simple examples show that it cannot be less than $(\frac12+o(1))n^2$". The examples are separable harmonics, whose nodal sets are connected; the sentence is true for $D$. By Theorem 1 it is false for $N$ for all large $n$. The sheet already separates $\kappa_N$ and $\kappa_D$; it should now say this explicitly.

## 3. What was checked, attack by attack

**Length of $Z(f)$, also for singular $f$.** $\mathcal H^1(Z)\le2\pi n$ is V. M. Gichev, *Some remarks on spherical harmonics*, arXiv:0705.2547, Theorem 3, formulas (19) and (22), with Lemma 5 for the $2n$ zeros on a great circle. The proof given is complete: $Z$ is a compact real-analytic set of dimension 1, hence rectifiable of finite length; Crofton's formula holds for rectifiable sets and counts points without multiplicity; the at most $n$ great circles contained in $Z$ have measure 0. Equality holds for $\sin^n\theta\cos n\varphi$ ($n$ great circles).

**Lower bound for one component.** The components need not be simple closed curves, and the proof does not use that they are. $S^2\setminus K$ is disconnected (Mayer–Vietoris, correct for every component $K$ of $Z$, since $f$ has both signs near $K$ and $V\cap Z=K$). Let $U$ be a component of $S^2\setminus K$ with $|U|\le2\pi$: it exists since there are at least two. $\partial U\subset K$; $U$ contains a whole nodal domain, so $|U|\ge|B(\theta_n)|$. $U$ has finite perimeter and $P(U)\le\mathcal H^1(\partial U)\le\mathcal H^1(K)$. $a(4\pi-a)$ increases on $[0,2\pi]$ and $|U|\le2\pi$, so both sides of $K$ are taken into account correctly. $4\pi^2\sin^2\theta_n$ is the right value. Equality holds for the smallest circle of a zonal harmonic, so Lemma 1.2 is sharp for every $n$. The lengths of different components add up, because the components are disjoint and finite in number.

**Odd $n$.** The graph of components and nodal domains is a tree also for singular $f$: connectedness (two nonempty disjoint closed sets would cover $S^2$), and each component $U$ of $S^2\setminus K$ contains exactly one nodal domain adjacent to $K$ (an annular region near the boundary of the simply connected set $U$ is free of zeros). $x\mapsto-x$ exchanges the signs, so it fixes no nodal domain; it fixes a component; two fixed components would give a fixed nodal domain on the path between them. An invariant component meets every great circle in at least two points, so its length is at least $2\pi$. Correct.

**Values for $n\le4$.** $n/\sin\theta_n=1$ and $2.449$ for $n=1,2$; $1+2/\sin\theta_3=4.162$; $4/\sin\theta_4=7.868$. For even $n$ the parity is used only for a non-singular maximiser, which exists by Lemma 2.1. The example for $n=4$ was checked by hand (signs at the 8 crossings and at the poles) and numerically: 6 components, of lengths between $1.125$ and $1.258$ times $2\pi\sin\theta_4$. In degree 5 Theorem 1 gives $N\le9$; the largest number found in a random search is 7.

**Corollary 2(b).** Formula, Sturm comparison (2.1) ($q_y<q_w$ on $(0,\frac\pi2]$, sign of the Wronskian), $\sin x\ge0.856x$ on $[0,0.9507]$, $\sqrt{n^2+n+2/5}\le n+0.53$ for $n\ge2$, and both final inequalities: correct.

**Theorem 3.**
- *Lemma 3.1.* All zeros are moved to the closed lower half-plane; this does not change $\operatorname{Re}G=T'/T$ on the real line. $\omega\circ G$ is bounded, harmonic and periodic, and continuous up to the real line except at finitely many points, so its mean does not depend on the height. The value at $-id$ gives $|\{\cdot\}|\le8n/\lambda$. Correct.
- *Lemma 3.2.* The three exceptional sets, the near zeros (at most $4K_1$), $g''$, $g'(0)$: all constants recomputed, correct.
- *Lemma 3.3.* $|c_m|J_{|m|}(\rho)\le J_0(\rho)$ and $\rho\uparrow j_1$. Correct.
- *Lemma 3.4.* Compactness in BV, equality in the isoperimetric inequality, and the extra length $\frac{3\beta}4$ of a tentacle or of a hole which enters $B(0,j_1-2\beta)$; $\partial D_k$ is connected because $D_k$ is bounded and simply connected. Correct. This is where "only almost minimal ovals" is used, and it is used only for (3.1), (3.2).
- *3.2.* The small side $\Omega_i$ of an almost minimal component is a single nodal domain (two nodal domains would need twice the area), simply connected, and the $\Omega_i$ are pairwise disjoint. Uniformity in $i$ by taking worst cases. Correct.
- *(3.3).* Expectation $\#\mathcal I_k\sin\frac{j_1-2\delta}n$, minus at most $2\pi\delta n$ arcs inside $E(C)$, because these arcs are disjoint and have length at least $\sqrt\delta/n$. With $\delta=\eta/8$: $2.15\,\eta n-0.79\,\eta n>\eta n$. Correct.
- *Lemma 3.5.* The point $t_k\in J_i\setminus E(C)$ gives the bound in the complex disc of radius $R$ in units of $|c_i|$; the same holds for $i'$ in units of $|c_{i'}|$; the discs overlap, so the two limits are proportional. $G(t)=J_0(\sqrt{d^2+t^2})$ is even and symmetric about $t_0\ge\sqrt\delta>0$, so it has the real period $2t_0$; it tends to 0 along the real line. Contradiction. Correct. The final count $\frac\pi{10}\eta n<\eta n$ is correct.
- *(a) implies (b).* Correct. The proof gives no explicit gain, and none is claimed.
- *Consistency.* The hexagonal pattern in Remark 2 has density $\frac{\sqrt3}{2\pi}=0.2757$ and length ratio $1.00036$. So Theorem 3(a) is no contradiction to known patterns, but for $\eta<0.27$ a local proof cannot give $\varepsilon>0.0004$.

**Theorem 4(a).** Same proof; $H_1(S^d)=0$ for $d\ge2$; Crofton gives $\mathcal H^{d-1}(Z)\le n\sigma_{d-1}$. The quotient against the bound for domains is $0.6012,0.6667,0.7184,\ldots,0.9894$ for $d=2,3,4,\ldots,12$, above 1 for $d=13$.

**Theorem 4(b), components that are not contractible.** A component $K$ with $\mathcal H^1(K)<\frac s2$ has diameter less than $\frac s2$, so it lies in an embedded disc and its lift is a compact component of the zero set of the lift of $f$. Every component which is not contractible has length at least $s$ and belongs to the second group, which has at most $\lambda|\mathbb T|/s$ members. In the plane a bounded component $U$ of the complement of the lift contains a nodal domain, so $\mathcal H^1(K)\ge2\pi j_1/\lambda$. The length bound $\frac12\lambda|\mathbb T|$ is correct: the average of $|e\cdot\nu|$ is $\frac2\pi$, and the term $M-1$ disappears as $S\to\infty$.

## 4. Numerical tests (evidence only)

- `check_components.py/.txt`: marching triangles on an icosphere, degrees 2 to 25. For random harmonics the total length is at most $0.998\cdot2\pi n$, the shortest component is never shorter than $2\pi\sin\theta_n$ (ratio $\ge1.000$), $N$ is always below the bound, the parity is right, and for odd $n$ the longest component has length $\ge2\pi$. Zonal harmonics: ratio $1.0000$.
- `check_lemmas.py/.txt`: (2.1), the inequalities of Corollary 2(b), Harnack's bound against Theorem 1, Lemmas 3.1 and 3.2, three tori, the hexagonal pattern, the quotients of Theorem 4(a). No violation.
- `search_n5.py/.txt`: degree 5.
- `check_theorem5.py/.txt`: Section 6.

## 5. Literature and novelty

Read in the relevant sections: Gichev (2009); Leydold (1996); Eremenko–Jakobson–Nadirashvili (2007), which quotes $n^2+O(n)$ and, for large $n$, Pleijel's $0.69n^2$ for the components; Nazarov–Sodin (2009, 2010), which quote $(n+1)^2$, $n^2$ and $0.69n^2$ for $N$; Jakobson–Mangoubi (2009); Bérard–Helffer (2014, 2016); Jung (2020); Zelditch's survey arXiv:1205.2812 (from Pleijel's bound: for large $n$ nodal sets are not M-curves). Searched for components, ovals, length and isoperimetric arguments: Bourgain and Steinerberger on Pleijel's theorem (domains only), Buckley–Wigman (2016), Jung–Zelditch, Bobkov (2018), Badger–Jeznach (2026). The titles of all papers which cite Eremenko–Jakobson–Nadirashvili, Gichev, Leydold, Nazarov–Sodin (2009) or Jung were checked (about 330 entries), and the arXiv titles on nodal sets and nodal domains from April to December 2026; also web searches with the statement in words and with the constant $1/j_{0,1}$. Nothing with a better bound for the components on the sphere was found. V. N. Karpushkin's papers were seen only through reviews and quotations; his bounds have leading constant 1.

**Novelty verdict.** Theorem 1 with the constant $1/j_{0,1}$, Corollary 2(a), Corollary 2(b) for $n\ge7$, $\max N=6$ for $n=4$, Theorem 3, Theorem 4 and Theorem 5: **new as far as we can tell**. All ingredients of Theorem 1 are classical and the proof is half a page, so the sheet must not say more than this.

## 6. Supplement `constructor_A2.md` (Theorem 5): separate verdict

**VALID.** For all $0\ne f\in\mathcal H_n$, $t>0$: $\mathcal H^1(Z(f))\le\frac{2\pi}t(\frac12\log P_n(\cosh2t)+\kappa(f))$, and at most $(\Theta(K)/j_1+o(1))n^2$ components if $\kappa(f)\le K$.

Checked:
- The mean of $\log|\sin\frac{s+iy}2|$ is $\frac{|y|}2-\log2$. A real zero gives $\frac t2$; a conjugate pair with imaginary parts $\pm y$ gives $\frac12(|t-y|+|t+y|)-|y|=\max(t-|y|,0)$. Multiple real zeros only help.
- $\mathbb E\,m(t)=\mathbb E\log|T(it)|$: the law of $(q,e)$ is invariant under the rotation in its plane. $\log|T(s+it)|$ is bounded above for fixed $f$ and $t$, so Tonelli's theorem applies; $\mathbb E\,m(t)\ge\mathbb E\,m(0)=\frac1{4\pi}\int\log|f|>-\infty$, so nothing is infinite.
- Schur's lemma: $w=\cosh t\,q+i\sinh t\,e$ is moved by rotations of $(q,e)$, and $\mathcal H_n\otimes\mathbb C$ is irreducible. The addition theorem holds for complex vectors with $w\cdot w=1$ as an identity of polynomials; $w\cdot\bar w=\cosh2t$. So $\mathbb E|f(w)|^2=P_n(\cosh2t)\,\frac1{4\pi}\int f^2$. Confirmed to 12 digits by an exact quadrature on the rotation group for degrees 3, 7, 12.
- Mehler–Heine at imaginary argument gives $I_0(2\tau)$; $\Theta(K)<1$ because $\log I_0(2\tau)=2\tau-\frac12\log(4\pi\tau)+o(1)$. $\Theta(\frac12)/j_1=0.35598$ and $\Theta(\log2)/j_1=0.38688$ confirmed.
- (5.1) against measured lengths for random, zonal, separable and sectoral harmonics of degrees 8, 16, 24: no violation.

**Required fix S1 (wording of the sheet text; the same phrase is in Section 1 of the supplement).** "Sequences with more components must have strongly varying amplitudes" is misleading for $K=\frac12$. Typical random harmonics of large degree have $\kappa(f)\to\frac12(\gamma+\log2)=0.635$, where $\gamma$ is Euler's constant; so they are already outside the class $\kappa\le\frac12$. (Zonal harmonics have $\kappa(f)\to\frac12\log(2\pi)-\frac12=0.419$; for the separable harmonics with $m=\frac n2$, $\kappa(f)$ grows linearly in $n$.) Use $K=\log2$, which contains the zonal and the typical random harmonics, with the value $0.387n^2$, and state the conclusion as "$\kappa(f)>\log2$".

**Novelty:** new as far as we can tell; Jensen's formula on complexified great circles and the reproducing kernel are standard, as the supplement says. The supplement is a side result; one sentence on the sheet is enough.

## 7. Wording accepted for the sheet

```latex
\item[(4)] \emph{Upper bound for components.} Let $\theta_n$ be the first zero of $\theta\mapsto P_n(\cos\theta)$. Every
$0\ne g\in\mathcal H_n$ satisfies
\[
  N(g)\le\frac n{\sin\theta_n},\qquad N(g)\le1+\frac{n-1}{\sin\theta_n}\ \text{ if $n$ is odd};\qquad\text{hence}\quad
  \kappa_N\le\frac1{j_{0,1}}=0.4158\ldots
\]
The constant is not attained: $\kappa_N<1/j_{0,1}$ (without an explicit gain), because for every $\eta>0$ there is
$\varepsilon>0$ such that for large $n$ at most $\eta n^2$ components have length $\le(1+\varepsilon)2\pi\sin\theta_n$.
\item[(5)] \emph{Consequences.} $\kappa_N<\frac12\le\kappa_D$, so the two constants differ; the lower bound
$(\frac12+o(1))n^2$ quoted in \cite{NS10} holds for nodal domains, not for nodal components. For $n\ge2$ a harmonic with the
maximal number of nodal domains has a singular nodal set (for $n\le6$ this follows already from Harnack's bound). The maximum of
$N$ on $\mathcal H_n$ is $1,2,3,6$ for $n=1,2,3,4$ (for $n\le3$ by Harnack's bound).
\item[(6)] \emph{Other manifolds.} On $\mathbb S^d$ the same argument gives
$\limsup n^{-d}\max N\le j_{\frac d2-1,1}^{-(d-1)}$, which is better than the bound for nodal domains for $2\le d\le12$. On a flat
torus $\mathbb T$ with systole $s$ an eigenfunction with eigenvalue $\lambda^2>0$ has at most
$\frac{\lambda^2|\mathbb T|}{4\pi j_{0,1}}+\frac{\lambda|\mathbb T|}s$ nodal components.
\item[(7)] \emph{Flat harmonics.} Let $\kappa(g)$ be the logarithm of the quotient of the quadratic and the geometric mean of
$|g|$. Harmonics with $\kappa(g)\le\log2$ (among them the zonal and the typical random harmonics of large degree) have at most
$(0.387+o(1))n^2$ nodal components.
```

Proof in brief: "Components are counted by length. A great circle meets $Z(g)$ in at most $2n$ points, so $Z(g)$ has length at most $2\pi n$ (Gichev). Some component of the complement of a nodal component has area at most $2\pi$ and contains a nodal domain; by the Faber–Krahn and the isoperimetric inequality the component has length at least $2\pi\sin\theta_n$, and $n\sin\theta_n\to j_{0,1}$. For the strict inequality: a component of almost minimal length is almost a circle of radius $j_{0,1}/n$, and inside it $g\approx cJ_0(n\,\cdot)$. On most great circles this persists outside, by a growth lemma for trigonometric polynomials; two such components at bounded distance would give $J_0(\sqrt{d^2+t^2})$ a real period."

Credit line: "Length: Gichev 2009. Lower bound for the perimeter of a nodal domain: Brüning–Gromes 1972; the comparison of this bound with the total length, without constants: Jakobson–Mangoubi 2009 (argument of Sodin). Counting components instead of domains, by zeros on lines: Jung 2020 (square and some tori). Euler's formula for spherical harmonics and Harnack's bound: Leydold 1996. Faber–Krahn on the sphere: Sperner 1973. All ingredients of (4) are classical; the statements (4)–(7) are new as far as we can tell."

For "Previous results":

```latex
\item \emph{Harnack's bound.} $Z(g)$ is a double cover of a real projective curve of degree $n$. Harnack's theorem (see
\cite{Ley96}, Section~2) gives $N(g)\le n^2-3n+4$ for even $n$ and $N(g)\le n^2-3n+3$ for odd $n$.
\item \emph{Components on the square and on tori.} Jung \cite{Jun20} counts nodal components by their intersections with a mesh of
lines. An eigenfunction of the unit square with number $j$ and without singular points has at most
$(\frac2\pi+O(j^{-1/2}))\,j$ nodal domains; a similar bound holds on $\R^2/\Z^2$ if the frequencies avoid a sector.
```

Changes elsewhere on the sheet: head line and "Still open" ("any upper bound for $\kappa_N$ better than the Pleijel-type bound" is now done; open: the value of $\kappa_N\in[0.25108,\,0.41583)$, an explicit upper bound below $1/j_{0,1}$, the value of $\kappa_D$); "Previous results": add Harnack's bound and Jung; "Best known now": $\kappa_N\in[0.25108,\,1/j_{0,1})$.

In `paper/spherical-harmonic-components/main.tex` the open problems (lines 900 and 902: "Is $\kappa_N$ equal to the corresponding constant for nodal domains?" and "Upper bounds") are answered by Corollary 2(a) and Theorem 1; lines 47 and 76 quote the old upper bound.

## 8. Optional remark (mine, not checked by a second person)

*The square.* Let $u$ be a Dirichlet eigenfunction of the unit square with eigenvalue $\lambda^2$. The odd reflections extend it to an eigenfunction on a torus of area 4. Every closed component of $\{u=0\}$ in the open square gives 4 components on the torus, and at most $O(\lambda)$ components touch the boundary (arcs end only at zeros of the normal derivative, which on each side is a trigonometric polynomial of degree at most $\lambda/\pi$ in $\pi x$ or $\pi y$; count the zeros with multiplicity). Theorem 4(b) gives at most $\frac{\lambda^2}{4\pi j_1}+O(\lambda)$ components, that is $(\frac1{j_1}+o(1))\,j=0.416\,j$ for the $j$-th eigenvalue. For eigenfunctions without singular points in the open square this bounds the number of nodal domains and improves Jung's constant $\frac2\pi=0.637$.
