Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (complement to N099: a dichotomy with a rate for the boundary doubling index; moduli beyond Dini)

**Target:** `targets/boundary-doubling-modulus/constructor_A.md`, md5 abb15fa3b56afed4377c9df06dea3ca3 (unchanged at the end of the audit).
**Time:** 22 December 2026, 01:01 PT to 01:34 PT.
**Read:** the target, `MAIN_READY.txt`; `constructor_A.md`, `constructor_A2.md` and the preliminary audit note of `targets/lipschitz-cone-nodal-count` (called *the companion* below; its audit is not finished); the sheet N099. No `blind_*` file was opened.
**Own programs:** `code_audit_A/` (`resolvent.py`, `planar_crossing.py`, `cone_exponents.py`, outputs `.txt`).

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **Lemma 4** (no crossing of half-integers, uniform in the degree $k$) | **VALID** | Qualitative principle known (Kriventsov–Li; Li; after Lin–Shen). The uniform version at the boundary: new as far as I can tell; the method is an $L^2$ Carleman estimate with power weights at half-integers, which is classical (S1) |
| **Theorem 1** (dichotomy with the rate $c_2/\omega(128r)-C_2$) | **VALID** | "Bounded or tending to infinity" is **KNOWN** (Kriventsov–Li, Theorem 1.3), as the target says. The rate: new as far as I can tell |
| **Theorem 2, Corollary 3** (bounded index for some moduli that are not Dini) | **VALID** | New as far as I can tell at the boundary of $C^1$ domains. The **interior analogue with the same borderline $\varepsilon/\log(1/r)$ is KNOWN** (Koch–Tataru 2001) and has to be cited (S1) |
| Lemmas 1.1, 2.1, 2.2 | **VALID** | Known in substance, as the target says |

I found no mathematical error and no gap. The required fixes concern credits, one wrong lemma number and wording. The result is **consistent with the companion** (Section 4). It deserves a place on the sheet N099, as a complement to the negative answer.

## 2. Findings

### Serious (credit)

**S1. The interior analogue is not cited.** H. Koch, D. Tataru, *Carleman estimates and unique continuation for second-order elliptic equations with nonsmooth coefficients*, Comm. Pure Appl. Math. 54 (2001), 339–360, Theorem 1: strong unique continuation at $0$ holds for $\partial_i g^{ij}\partial_ju=0$ if $|x||\nabla g|$ has small norm in weak $\ell^1$ over dyadic annuli (with sup norms on the annuli). This allows $|x||\nabla g|\le\varepsilon/\log(1/|x|)$ with small $\varepsilon$, that is exactly the borderline of Corollary 3, where the Dini sum diverges. Their weights must also avoid half-integers (their Section 4).
- *It does not imply Theorem 2.* After flattening, a $C^1$ boundary gives coefficients with $|g-I|\lesssim\omega$, but no bound for $\nabla g$. Theorem 2 also gives a bound for the index that is uniform in the boundary point.
- *It does cover a subclass.* If $f$ is smooth off $p$ with scale-invariant bounds $|\nabla^jf|\le C\omega(r)r^{1-j}$, $j\le3$ ($r$ the distance to $p$), then flattening with a regularized normal and odd reflection gives a metric with $|x||\nabla g|\lesssim\omega(C|x|)$. So for such domains strong unique continuation at $p$ for $\omega\le\varepsilon/\log(1/r)$ is a consequence of their theorem. (Remark mine, short computation.)
- *What is different in the proof.* Koch and Tataru point out that power weights are not stable under small perturbations of the operator, and use convex weights. Here the power weight $|x|^{-\kappa}$ is used only for $\kappa\le c/\tau$, where it is stable, and the growth bound of LMNN keeps the index in this range.
- Power weights at half-integers in $L^2$ are standard for perturbations of lower order; see for example Regbaoui, J. Differential Equations 141 (1997), 201–217, as used in arXiv:0802.1983.

### Minor

**m1. Wrong lemma number.** The inequality called "Theorem KN; [LMNN, Lemma 2]" is **Lemma 3** of arXiv:2104.09012 and Lemma 3.1 of Kukavica–Nyström. (Lemma 2 of LMNN is a quantitative Cauchy uniqueness theorem.) The hypotheses, including $C^3$, are quoted correctly.

**m2. A more transparent form of Theorem 2 (mine).** Put $W(r)=\int_r^1\omega(t)\,dt/t$ and $s=\log\frac1r$. If $\omega e^{C_*W}\ge c>0$ for small $r$, then $\frac{d}{ds}e^{C_*W}=C_*\omega e^{C_*W}\ge C_*c$, hence $W(r)\ge\frac1{C_*}\log\log\frac1r-C$. Consequences:
- The index is bounded whenever $W(r)-\frac1{C_*}\log\log\frac1r$ is not bounded below as $r\to0$; in particular if $W(r)=o(\log\log\frac1r)$. The hypothesis of Theorem 2 is slightly more general.
- If the index is unbounded at a point $p$, then $W(r)\ge\frac1{C_*}\log\log\frac1r-C$ for small $r$. (Combine (4.1) at $p$ with the second alternative of Theorem 1.)

**m3. $d=2$.** The proofs are correct for $d=2$, but there the index is always bounded, for every Lipschitz domain (sheet, item (2)). So the second alternative of Theorem 1 never occurs in the plane, and the content is $d\ge3$. Say this.

**m4. Remark 1 (heuristics).** With slopes of order $J/N$ and $J$ degrees gained in a bounded number of scales, the resulting modulus is of order $1/\log(1/r)$ for *every* $J$, also for $J=1$. The choice $J\approx\log N$ is needed only because a new mode is created with an amplitude like a power of $1/N$. Add this half sentence or drop "$J\approx\log N$".

**m5. Literature.** (i) Tolsa is not cited: Comm. Pure Appl. Math. 76 (2023), 305–336, Theorem 1.1 (in $C^1$ domains $\{\partial_\nu h=0\}$ has surface measure zero). He notes that his proof does not show that the frequency is bounded, not even at a point; this fits both N099 results. (ii) Zhu–Zhuge, arXiv:2303.02046, Remark 3.6: bounded index under a Dini-type condition on a one-sided modulus. (iii) Banerjee–Garofalo is named without a reference: J. Differential Equations 261 (2016), 6718–6757. (iv) The non-crossing principle in the interior: Z. Li, arXiv:2305.00612, after Lin–Shen. (v) McCurdy, arXiv:1907.02640, treats convex domains, where the frequency is monotone; there is nothing on moduli of continuity. No citation is needed. (vi) Jeznach, arXiv:2507.23614, treats general coefficients under an Osgood condition; this concerns regularity at small scales inside a ball and is not comparable.

**m6. Small points.** In Remark 2 the limit of Kriventsov–Li is $4^{2m}$ with $m$ a characteristic constant or $m=\infty$, so it lies in $(0,\infty]$. The header mentions 01:02 PT; the file is from 00:59 PT.

## 3. Check of the proofs

**Lemma 1.1.** Correct. $|p+z+\lambda e|<\frac14+\frac{\sqrt2}4<1$; the sign of $F$ at $\lambda=\pm|z|$ needs only $\sqrt2\,\omega(2s)<1$; $\operatorname{Lip}g\le\omega/(1-\omega)$.

**Lemma 2.1.** Star-shapedness: $k(t)\le2\tau R(1-t)$, correct. $D_\sigma$ is star-shaped with respect to a small ball, so it is a Lipschitz domain and $u_\sigma$ exists; its boundary values are continuous at the edge because $|u|\le\epsilon_\sigma$ there. All inclusions hold ($|x_1-z_\sigma|<0.08R_1$). The limit $\sigma\to0$ is justified.

**Lemma 2.2.** Correct; $\sup_v$ of (quotient of the logarithms $-1)/v$ is $4.61\le7$.

**Lemma 4. There is no compactness argument; the proof is a perturbation argument with constants that do not depend on $k$.** The degree enters only through the products $\tau\mu_k$, $\tau\lambda$, $\tau(\kappa+d)$, $a\mu_k$, and each of them is at most $C(d,m)c_1$.
- *Step 1.* $e^x\le1+2x$ and $4C_1(m+3)c_1\le1$ give $i\ge m+4$. Correct.
- *Step 2.* The slopes of $G$ lie within $3a\lambda$ of $\lambda$, and $\lambda a=a\mu/\log2\le C(m)c_1$. So $H(r)=e^{g_0}r^\lambda(1+O(C(m)c_1))$ although $\lambda$ may be large. This is the point where uniformity could fail, and it does not. $|A-I|\le\tau(1+\tau)\le3\tau$.
- *Step 3.* Identity (3.7) and the factorization of the symbol: checked symbolically. The suprema of the five multipliers over $k\le3000$, $n\le5000$, all $\xi$ and $d\in\{2,3,4,7,20\}$ are $1.90,\ 1.14,\ 0.33,\ 0.80,\ 2.40$ (claimed: at most $4,2,1,1,4$). At an integer $\kappa$ they are infinite, as they must be. The orthogonality of $\nabla_\theta Y_j$, the weak form of the equation and the weighted Caccioppoli inequality are correct; $18\tau(\kappa+d)\le18d\,\tau(1+\mu)\le\frac1{12}$. The final constants ($14$, $3$, $400$) follow.
- *Step 4.* The density formula and the scaling in $\ell$ are correct. The order of choices $\phi_0\to m\to c_1$ is consistent: $m$ depends only on $\phi_0$.
- *Second look (mine).* Put $a_j=\langle U,Y_j\rangle$ and $b_j=(\partial_t+\kappa+n+d-2)a_j-\Phi_{r,j}$. Then $(\partial_t+\kappa-n)b_j=(n+d-2)\Phi_{r,j}-\langle\Phi_\theta,\nabla_\theta Y_j\rangle$. After division by $\kappa+n$ this is a first-order system with spectral gap $|\kappa-n|\ge\frac12$ and a perturbation of size $\tau\kappa$. A solution of nearly constant size over a long interval is impossible if $\tau\kappa$ is small. This explains the uniformity in $k$ and shows that $\tau k\ll1$ is the natural condition.
- *Numerical test* (`planar_crossing.py`, exact solutions by a conformal map; half-plane at large scales, sector with slopes $\tan b$ at small scales): the index crosses $\mu_k$ only if $\tan b\cdot\mu_k$ is larger than about $1.1$, with the same threshold for $k=4,16,48$ (no crossing at $0.9$ of the critical angle, crossing at $1.1$). So the condition $\tau\mu_k\le c_1$ has the right order.

**Theorem 1.** (a) The interval lengths $\delta+4v$ and $\delta-2v$ and the bound $N\ge\sigma/3$ hold ($\log\frac{1.75}{1.25}=0.336$); the difference is at most $5.1v\sigma\le6v\sigma$, so $N_h(p,\rho')\le N+288c_1\le N+1$. (b) $\mu_k\le N+d+3$ in both cases $k=1$ and $k\ge2$, hence $\bar\tau(1+\mu_k)\le c_1/2$. The passage to all radii by $\rho'\in(\frac r2,r]$ is correct. The two alternatives exclude each other, since $\omega(0+)=0$. Constants: $c_2,C_2$ depend on $d$, $\rho_0$ on $L,\omega$.

**Theorem 2.** The iteration (4.1) uses Lemma 2.2 at the scales $2^jr\le\rho_0/2$ with the flatness of that scale; the comparison of the sum with the integral is correct, and $128\rho_0\le\frac12$. $C_*=2C_1/\log2$ is absolute. $r_1$ depends only on $d,\omega,\rho_0,M$, so $\Phi$ depends only on $d,L,\omega$. The three ranges of $\rho$ are covered. Hence also the quantitative form $S(h)\le\Phi(M(h))$ asked for on the sheet holds for these moduli.

**Corollary 3.** Correct, and both examples violate the Dini condition. It improves the explicit bound $A(\log(e\rho_0/r))^{122c}$ of item (3c) of the sheet to boundedness when $c$ is small.

**Remark 4** (Lipschitz domains with small constant): correct, the same proof.

## 4. Consistency with the companion; what is known about the modulus

**The two results are consistent.** In stage $n$ of the companion the degree goes from $N$ to $N+1$ with the help of a cone of half-angle $\frac\pi2\mp\delta$ in which two exponents have changed their order. By Lemma 4 this needs $\delta N\ge c$. I computed the smallest admissible $\delta$ (`cone_exponents.py`, independent of the companion's code):

| degree $N$ | 13 | 25 | 51 | 101 | 201 | 401 |
|---|---|---|---|---|---|---|
| slope · degree, zonal mode overtakes sectoral mode | 3.00 | 2.38 | 2.07 | 1.90 | 1.79 | 1.72 |

The products decrease to $\frac\pi2$; for the other type of stage the values are similar ($2.97$ at $N=8$ to $1.72$ at $N=402$). For small degrees there is no change of order at all, so the companion must start with a large degree when the slopes are small, as Theorem 1 at $r=\rho_0$ demands. In the companion $\omega(128r)$ is at least the slopes used at smaller scales, so $N_h(0,r)\ge c_2/\omega(128r)-C_2$ is respected at every scale. In the annuli where the companion's domain is exactly a half-space there is no conflict either, because $\omega$ is a global nondecreasing modulus. In the plane there are no two such families of modes, in agreement with m3.

**What is known now** ($W(r)=\int_r^1\omega\,dt/t$; the third line depends on the companion, whose audit is running):

| Case | Boundary doubling index |
|---|---|
| $d=2$, every Lipschitz domain | bounded (sheet, item (2)) |
| $d\ge3$, $W$ bounded (Dini) | bounded (Adolfsson–Escauriaza; Kukavica–Nyström) |
| $d\ge3$, some modulus $\omega\to0$, not explicit, and every larger one | can be unbounded, even with vanishing of infinite order (companion) |
| $d\ge3$, $\liminf\omega e^{C_*W}=0$; e.g. $W=o(\log\log\frac1r)$, or $\omega\le c'/\log\frac1r$ with $c'<1/C_*$ | bounded (this target) |
| $d\ge3$, any example with unbounded index at $p$ | $N_h(p,r)>c_2/\omega(128r)-C_2$ and $W(r)\ge\frac1{C_*}\log\log\frac1r-C$ for small $r$ |

**Not known:** any explicit modulus with unbounded index; in particular $\omega=C/\log(1/r)$ with large $C$, or $\omega=(\log\frac1r)^{-a}$ with $a<1$. So the sharp modulus is open. The borderline $1/\log(1/r)$ is plausible (heuristics of the target; interior theorem of Koch and Tataru), but nothing proves it from the negative side. The companion chooses its scales by compactness, so it gives no rate.

## 5. Attributions checked at the source

| Statement in the target | Source | Result |
|---|---|---|
| Limit of the index at conical points; Step 1 by compactness with a scale depending on $\mu$ and $\Omega$ | Kriventsov–Li, Theorem 1.3 and Section 2.1 (arXiv v1; same number in the journal) | correct, see m6 |
| Three radii inequality in star-shaped domains | Kukavica–Nyström, Lemma 3.1; LMNN, Lemma 3 | correct, wrong number (m1) |
| Growth by $1+C\tau$ per scale | LMNN, Lemma 4 | correct |
| Bounded index in Dini domains | Kukavica–Nyström, Theorem 2.2; Adolfsson–Escauriaza (abstract; full text not accessible) | correct |
| Dini sharp for the size of singular sets, "a different quantity" | Kenig–Zhao, arXiv:2212.01541, Theorem 1.2 and Remarks 1.4 | correct |

*Search:* papers citing Kukavica–Nyström (65), Adolfsson–Escauriaza (106), Tolsa and Kriventsov–Li; 15 arXiv queries on boundary unique continuation, doubling index, frequency, non-Dini and log-Lipschitz conditions; web searches. The closest recent papers were opened (arXiv:2305.00612, 2405.05044, 2507.23614, 2609.17224, 2612.29179). I found no boundary result for $C^1$ domains beyond Dini, and no counterexample with an explicit modulus.

## 6. Wording that I accept for the sheet N099

Compiled with the present sheet in /tmp: no overfull boxes. The item number and the references to other items have to be adapted when the companion is recorded.

```latex
\item[(7)] \emph{Complement for $C^1$ domains: a dichotomy with a rate, and boundedness beyond the Dini condition.} Let $d\ge2$ and
$\Omega\cap B(0,1)=\{y\in B(0,1):y_d>f(y')\}$ with $f\in C^1$, $f(0)=0$, $|\nabla f|\le L$ and $|\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|)$, where $\omega$ is positive
and nondecreasing and $\omega(0+)=0$. Let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B(0,1)$, and let
$p\in\partial\Omega\cap B(0,\frac14)$.\\
(a) There are $c,C>0$, depending only on $d$, and $\rho_0>0$, depending only on $L$ and $\omega$, such that $N_h(p,r)\le\frac c{\omega(128r)}-C$ for one
$r\in(0,\rho_0]$ implies $N_h(p,\rho)\le N_h(p,r)+C$ for all $\rho\in(0,r]$. So either $N_h(p,\cdot)$ is bounded on $(0,\rho_0]$, or
$N_h(p,r)>\frac c{\omega(128r)}-C$ for all $r\in(0,\rho_0]$.\\
(b) There is an absolute constant $C_*$ such that $\sup\{N_h(p,r):p\in\partial\Omega\cap B(0,\frac14),\ 0<r<\frac1{16}\}<\infty$ whenever
$\liminf_{r\to0}\omega(r)\exp\bigl(C_*\int_r^1\omega(t)\frac{dt}t\bigr)=0$; for example, if $\int_r^1\omega(t)\frac{dt}t=o(\log\log\frac1r)$, or if
$\omega(r)\le\frac{c'}{\log(1/r)}$ for small $r$ with $c'<\frac1{C_*}$. The supremum is then bounded in terms of $d,L,\omega$ and the values of $N_h(p,\cdot)$ on
$[\frac{\rho_0}2,\frac1{16})$. So the Dini condition $\int_0\omega(t)\frac{dt}t<\infty$ is not necessary.\\
\emph{Idea.} The value $\mu_k=(2k+1+d)\log2$ of $N$ belongs to the exponent $k+\frac12$, at distance $\frac12$ from the exponents $1,2,\dots$ of the half-space. If the boundary
has slopes at most $\tau$ at the scale $r$ and at all smaller scales and $\tau\mu_k\le c_1(d)$, then $N_h(p,\cdot)$ cannot pass from below $\mu_k-\frac12$ to above $\mu_k$ at
smaller scales: otherwise $r^{-k-1/2}h$ would have nearly constant mean square over many scales, which contradicts an $L^2$ estimate for the Laplacian with the weight
$|x|^{-k-1/2}$ whose constant does not depend on $k$. This gives (a). By \cite[Lemma~4]{LMNN21} the index grows at most by the factor $1+C\omega$ per dyadic scale; under
the hypothesis of (b) this keeps it below the threshold in (a).\\
\emph{Credit.} That $N_h(p,\cdot)$ is bounded or tends to infinity is due to Kriventsov and Li \cite[Theorem~1.3]{KL25}. The interior analogue of (b) is known: Koch and
Tataru \cite[Theorem~1]{KT01} prove strong unique continuation at $0$ for elliptic equations whose coefficients satisfy
$|x||\nabla g(x)|\le\varepsilon/\log(1/|x|)$ with small $\varepsilon$; also there the exponents of the weights have to avoid the spectrum. New as far as we can tell: the rate in (a), uniform in the
degree, and (b) at the boundary of $C^1$ domains.\\
\emph{Open} for $d\ge3$: is the index bounded for $\omega(r)=\frac C{\log(1/r)}$ with large $C$, or for any other explicit modulus not covered by (b)? For every $C^1$ domain and
every $h$ with unbounded index at $p$ one has $N_h(p,r)>\frac c{\omega(128r)}-C$ and $\int_r^1\omega(t)\frac{dt}t\ge\frac1{C_*}\log\log\frac1r-C'$ for small $r$. For $d=2$ the index is always bounded, by (2).
```

New bibliography entry:

```latex
\bibitem{KT01} H.~Koch, D.~Tataru, \emph{Carleman estimates and unique continuation for second-order elliptic equations with nonsmooth coefficients}, Comm.\ Pure
Appl.\ Math.\ \textbf{54} (2001), no.~3, 339--360.
```

Add Tolsa's paper to "Previous results", if the companion's record does not do it. The sheet must not say that $1/\log(1/r)$ is the sharp order.

## 7. Required fixes

1. **S1:** cite Koch–Tataru 2001, Theorem 1, as the interior analogue with the same borderline; say in Section 6 of the target that this kind of condition is known in the interior.
2. **m1:** LMNN Lemma 3 (not Lemma 2); Kukavica–Nyström Lemma 3.1.
3. **m3:** state that for $d=2$ the index is always bounded.
4. **m4–m6:** explain $J\approx\log N$; add the missing references; correct the range of the limit and the time.
5. Optional: **m2**, the formulation with $\int_r^1\omega\,dt/t$ and $\log\log\frac1r$ (used in the accepted wording; proof in m2).

No fix changes a proof. An errata section in the target and the text of Section 6 on the sheet are enough.
