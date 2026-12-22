Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (complement to N099: a dichotomy with a rate for the boundary doubling index; moduli beyond Dini)

**Target:** `targets/boundary-doubling-modulus/constructor_A.md`, md5 abb15fa3b56afed4377c9df06dea3ca3 (unchanged at the end of the audit).
**Time:** 22 December 2026, 01:01 PT to 01:50 PT.
**Read:** the target, `MAIN_READY.txt`; `constructor_A.md`, `constructor_A2.md` and the preliminary audit note of `targets/lipschitz-cone-nodal-count` (called *the companion* below; its audit is not finished, and I did not audit it); the sheet N099. No `blind_*` file was opened.
**Own programs:** `code_audit_A/` (`resolvent.py`, `planar_crossing.py`, `cone_exponents.py`, outputs `.txt`).

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **Lemma 4** (no crossing of half-integers, uniform in the degree $k$) | **VALID** | The principle is known in qualitative or non-uniform form (Kriventsov–Li at the boundary; Jiang–Wang in the interior, S2). The condition $\tau\mu_k\le c_1$, linear in the degree and without an a priori bound, is new at the boundary as far as I can tell; its interior counterpart is in Koch–Tataru (S1) |
| **Theorem 1** (dichotomy with the rate $c_2/\omega(128r)-C_2$) | **VALID** | "Bounded or tending to infinity" is **KNOWN** (Kriventsov–Li, Theorem 1.3), as the target says. The rate: new as far as I can tell |
| **Theorem 2, Corollary 3** (bounded index for some moduli that are not Dini) | **VALID** | New as far as I can tell at the boundary of $C^1$ domains. The **interior analogue with the same borderline $\varepsilon/\log(1/r)$ is KNOWN** (Koch–Tataru 2001) and has to be cited (S1) |
| Lemmas 1.1, 2.1, 2.2 | **VALID** | Known in substance, as the target says |

I found no mathematical error and no gap. The required fixes concern credits, one wrong lemma number and wording. The result is **consistent with the companion** (Section 4). It deserves a place on the sheet N099, as a complement to the negative answer.

## 2. Findings

### Serious (credit only)

**S1. Koch–Tataru is not cited.** H. Koch, D. Tataru, *Carleman estimates and unique continuation for second-order elliptic equations with nonsmooth coefficients*, Comm. Pure Appl. Math. 54 (2001), 339–360 (I read the author's version; numbers refer to it).
- *Theorem 1.* Strong unique continuation holds at $0$ for $\partial_i(g^{ij}\partial_ju)=0$ if the sup norms of $|x||\nabla g|$ on dyadic annuli are small in weak $\ell^1$. This allows $|x||\nabla g|\le\varepsilon/\log(1/|x|)$ with small $\varepsilon$, which is the borderline of Corollary 3; the Dini sum diverges.
- *Proposition 5.1.* For exponents $\kappa$ that stay away from the spectrum ("half integers", their Section 4), the Carleman estimate is stable under perturbations with $|g-I|+|x||\nabla g|\ll\kappa^{-1}$. This is the interior counterpart of Step 3 of Lemma 4.
- *It does not imply Theorem 2.* After flattening, a $C^1$ boundary gives $|g-I|\lesssim\omega$, but no bound for $\nabla g$. Step 3 does not need one, because the error is kept in divergence form. Theorem 2 also bounds the index uniformly in the boundary point.
- *It does cover a subclass (sketch, mine).* Let $f$ be smooth off $p$ with $|\nabla^jf|\le C\omega(r)r^{1-j}$ for $j=2,3$, $r$ the distance to $p$. Flatten with the graph and the normal both mollified at the scale of the distance to the boundary, and reflect oddly. The new metric is Lipschitz off $p$ and satisfies $|x||\nabla g|\lesssim\omega(C|x|)$. So for such domains strong unique continuation at $p$ for $\omega\le\varepsilon/\log(1/r)$ follows from their theorem.
- *Different in the proof.* For larger perturbations Koch and Tataru use convex weights. Here the growth bound of LMNN keeps the index in the range $\kappa\le c/\omega$, where the power weight suffices.

**S2. The closest interior version of Lemma 4 is not cited.** W. Jiang, J. Wang, arXiv:2609.17224 (September 2026), Theorem 3.8, following Y. Huang, W. Jiang, arXiv:2309.08089: almost monotonicity of the doubling index for equations with continuous coefficients. They assume a bound $\Lambda$ for the index at all points and scales, and the modulus $\theta$ must satisfy $\theta(\kappa r_0)\le C^{-\Lambda}\epsilon^{C\Lambda}$. Combined with the growth bound, a condition that is exponential in the index would need $e^{C_*W}\ll\log\frac1\omega$ (with $W$ as in m2); this fails for $\omega=c'/\log\frac1r$, so it would not give Corollary 3. This comparison shows best what is new in Lemma 4: the condition is linear in the index, and nothing is assumed about smaller scales.

### Minor

**m1. Wrong lemma number.** The inequality called "Theorem KN; [LMNN, Lemma 2]" is **Lemma 3** of arXiv:2104.09012 and Lemma 3.1 of Kukavica–Nyström. (Lemma 2 of LMNN is a quantitative Cauchy uniqueness theorem.) The hypotheses, including $C^3$, are quoted correctly.

**m2. An equivalent, more transparent hypothesis for Theorem 2 (mine).** Put $W(r)=\int_r^1\omega(t)\,dt/t$. For nondecreasing $\omega$,
$$\liminf_{r\to0}\omega(r)e^{C_*W(r)}=0\iff W(r)-\tfrac1{C_*}\log\log\tfrac1r\ \text{ is not bounded below as }r\to0 .$$
*Proof.* Let $s=\log\frac1r$. If $\omega e^{C_*W}\ge c>0$ for small $r$, then $\frac{d}{ds}e^{C_*W}=C_*\omega e^{C_*W}\ge C_*c$, hence $W\ge\frac1{C_*}\log s-C$. Conversely, let $\omega(r_j)e^{C_*W(r_j)}=\varepsilon_j\to0$ and define $r_j'$ by $\log\frac{r_j}{r_j'}=\frac1{\omega(r_j)}$. By monotonicity $W(r_j')\le W(r_j)+1$, and $\log\log\frac1{r_j'}\ge\log\frac1{\omega(r_j)}=C_*W(r_j)+\log\frac1{\varepsilon_j}$. So $W(r_j')-\frac1{C_*}\log\log\frac1{r_j'}\le1-\frac1{C_*}\log\frac1{\varepsilon_j}\to-\infty$. $\square$
*Consequence.* If the index is unbounded at a point $p$, then $W(r)\ge\frac1{C_*}\log\log\frac1r-C$ for small $r$. (By (4.1) at $p$ and the second alternative of Theorem 1, $\omega e^{C_*W}\ge c$ near $0$.)

**m3. $d=2$.** The proofs are correct for $d=2$, but there the index is always bounded, for every Lipschitz domain (sheet, item (2)). So the second alternative of Theorem 1 never occurs in the plane, and the content is $d\ge3$. Say this.

**m4. Remark 1 (heuristics).** With slopes of order $J/N$ and $J$ degrees gained in a bounded number of scales, the resulting modulus is of order $1/\log(1/r)$ for *every* $J$, also for $J=1$. The choice $J\approx\log N$ is not explained. I suppose that it is meant for a new mode that is created with an amplitude like a power of $1/N$. Add half a sentence or drop "$J\approx\log N$".

**m5. References to add.** (i) Tolsa, Comm. Pure Appl. Math. 76 (2023), 305–336, see Section 5. (ii) Zhu–Zhuge, arXiv:2303.02046, Remark 3.6: bounded index under a Dini-type condition on a one-sided modulus (stated without proof). (iii) Banerjee–Garofalo is named without a reference: J. Differential Equations 261 (2016), 6718–6757. (iv) Optional: Jeznach, arXiv:2507.23614: for general coefficients the essentially sharp modulus for unique continuation is log-Lipschitz. A flattened $C^1$ boundary has much less regular coefficients, so the boundary problem is special.

**m6.** The header mentions 01:02 PT; the file is from 00:59 PT.

## 3. Check of the proofs

**Lemma 1.1.** Correct. $|p+z+\lambda e|<\frac14+\frac{\sqrt2}4<1$; the sign of $F$ at $\lambda=\pm|z|$ needs only $\sqrt2\,\omega(2s)<1$; $\operatorname{Lip}g\le\omega/(1-\omega)$.

**Lemma 2.1.** Star-shapedness: $k(t)\le2\tau R(1-t)$, correct. $D_\sigma$ is star-shaped with respect to a small ball, so it is a Lipschitz domain and $u_\sigma$ exists; its boundary values are continuous at the edge because $|u|\le\epsilon_\sigma$ there. All inclusions hold ($|x_1-z_\sigma|<0.08R_1$, $\gamma\ge3.25\tau R_1$). The limit $\sigma\to0$ is justified.

**Lemma 2.2.** Correct; on a grid, the largest value of (quotient of the logarithms $-1)/v$ is $4.60\le7$.

**Lemma 4. There is no compactness argument; the proof is a perturbation argument with constants that do not depend on $k$.** The degree enters only through the products $\tau\mu_k$, $\tau\lambda$, $\tau(\kappa+d)$, $a\mu_k$, and each of them is at most $C(d,m)c_1$.
- *Step 1.* $e^x\le1+2x$ and $4C_1(m+3)c_1\le1$ give $i\ge m+4$. Correct.
- *Step 2.* The slopes of $G$ lie within $3a\lambda$ of $\lambda$, and $\lambda a=a\mu/\log2\le C(m)c_1$. So $H(r)=e^{g_0}r^\lambda(1+O(C(m)c_1))$ although $\lambda$ may be large. This is the point where uniformity could fail, and it does not. $|A-I|\le\tau(1+\tau)\le3\tau$.
- *Step 3.* Identity (3.7) and the factorization of the symbol: checked symbolically. The largest values of the five multipliers for $k\le3000$, $n\le5000$ (with all $n$ near $\kappa$), a grid in $\xi$ and $d\in\{2,3,4,7,20\}$ are $1.90,\ 1.14,\ 0.33,\ 0.80,\ 2.40$ (claimed: at most $4,2,1,1,4$); they occur at small $k$. At an integer $\kappa$ they are infinite, as they must be. The orthogonality of $\nabla_\theta Y_j$, the weak form of the equation and the weighted Caccioppoli inequality are correct; $18\tau(\kappa+d)\le18d\,\tau(1+\mu)\le\frac1{12}$. The final constants ($14$, $3$, $400$) follow.
- *Step 4.* The density formula and the scaling in $\ell$ are correct. The order of choices $\phi_0\to m\to c_1$ is consistent: $m$ depends only on $\phi_0$.
- *Second look (mine, heuristic).* Put $a_j=\langle U,Y_j\rangle$ and $b_j=(\partial_t+\kappa+n+d-2)a_j-\Phi_{r,j}$. Then $(\partial_t+\kappa-n)b_j=(n+d-2)\Phi_{r,j}-\langle\Phi_\theta,\nabla_\theta Y_j\rangle$ (checked symbolically). After division by $\kappa+n$ this is a first-order system with spectral gap $|\kappa-n|\ge\frac12$ and a perturbation of size $\tau\kappa$. So a solution of nearly constant size on a long interval is impossible if $\tau\kappa$ is small. This explains the uniformity in $k$.
- *Numerical test* (`planar_crossing.py`, exact solutions by a conformal map; half-plane at large scales, sector with slopes $\tan b$ at small scales). For $k=1,4,16,48$ the critical value of $\tan b\cdot\mu_k$ is $2.00,\ 1.34,\ 1.16,\ 1.11$ and tends to $\frac\pi2\log2=1.09$. At $0.5$ and $0.9$ times the critical angle the index does not cross $\mu_k$, at $1.1$ times it does. So the condition $\tau\mu_k\le c_1$ has the right order.

**Theorem 1.** (a) The interval lengths $\delta+4v$ and $\delta-2v$ and the bound $N\ge\sigma/3$ hold ($\log\frac{1.75}{1.25}=0.336$); so $N_h(p,\rho')\le N+288c_1\le N+1$, since $c_1\le\frac1{432}$. (b) $\mu_k\le N+d+3$ in both cases $k=1$ and $k\ge2$, hence $\bar\tau(1+\mu_k)\le c_1/2$. The passage to all radii by $\rho'\in(\frac r2,r]$ is correct. The two alternatives exclude each other, since $\omega(0+)=0$. Constants: $c_2,C_2$ depend on $d$, $\rho_0$ on $L,\omega$.

**Theorem 2.** The iteration (4.1) uses Lemma 2.2 at the scales $2^jr\le\rho_0/2$ with the flatness of that scale; the comparison of the sum with the integral is correct, and $128\rho_0\le\frac12$. $C_*=2C_1/\log2$ is absolute. $r_1$ depends only on $d,\omega,\rho_0,M$, so $\Phi$ depends only on $d,L,\omega$. The three ranges of $\rho$ are covered. The bound $S(h)\le\Phi(M(h))$ is close to the quantitative form asked for at the end of the sheet; the differences are that $\Phi$ depends also on $\omega$ and that $M(h)$ includes the scales down to $\rho_0/2$. Section 6 of the target should say this.

**Corollary 3.** Correct, and both examples violate the Dini condition. For small $c$ it improves the bound $A(\log(e\rho_0/r))^{122c}$ of item (3c) of the sheet to boundedness.

**Remarks 3 and 4** (order of the condition; Lipschitz domains with small constant): correct.

## 4. Consistency with the companion; what is known about the modulus

**The two results are consistent.** In stage $n$ of the companion the degree goes from $N$ to $N+1$ with the help of a cone of half-angle $\frac\pi2\mp\delta$ in which two exponents have changed their order. By Lemma 4 this needs $\delta N\ge c$. I computed the smallest $\delta$ for which the order changes (`cone_exponents.py`, independent of the companion's code):

| degree $N$ | 13 | 25 | 51 | 101 | 201 | 401 |
|---|---|---|---|---|---|---|
| $N\tan\delta$, zonal mode overtakes sectoral mode | 3.00 | 2.38 | 2.07 | 1.90 | 1.79 | 1.72 |

The products decrease, and first-order perturbation theory gives the limit $\frac\pi2$. For the other type of stage they are similar ($2.97$ at $N=8$, $1.72$ at $N=402$). For $N=7$ I found no change of order up to $\delta=0.6$. So the companion must start with a large degree when the slopes are small, as Theorem 1 at $r=\rho_0$ demands. The slopes that the companion still needs at smaller scales are bounded by $\omega(128r)$, because $\omega$ is one nondecreasing modulus for all scales. So there is also no conflict in the annuli where its domain is exactly a half-space. In the plane there are no two such families of modes, in agreement with m3.

**What is known now** ($W(r)=\int_r^1\omega\,dt/t$; the line marked (c) depends on the companion, whose audit is running):

| Case | Boundary doubling index |
|---|---|
| $d=2$, every Lipschitz domain | bounded (sheet, item (2)) |
| $d\ge3$, $W$ bounded (Dini) | bounded (Adolfsson–Escauriaza; Kukavica–Nyström) |
| $d\ge3$, $W(r)-\frac1{C_*}\log\log\frac1r$ not bounded below; e.g. $\omega\le c'/\log\frac1r$ with $c'<1/C_*$ | bounded (this target) |
| $d\ge3$, some modulus $\omega\to0$, not explicit, and every larger one | can be unbounded, even with vanishing of infinite order (c) |
| $d\ge3$, any $C^1$ example with unbounded index at $p$ | $N_h(p,r)>c_2/\omega(128r)-C_2$ and $W(r)\ge\frac1{C_*}\log\log\frac1r-C$ for small $r$ (this target) |
| every $C^1$ domain, almost every boundary point (surface measure) | bounded at the point (Tolsa's bound for the lower limit, with the dichotomy of Kriventsov–Li) |

**Not known:** any explicit modulus with unbounded index; in particular $\omega=C/\log(1/r)$ with large $C$, or $\omega=(\log\frac1r)^{-a}$ with $a<1$. So the sharp modulus is open. The borderline $1/\log(1/r)$ is plausible (heuristics of the target; interior theorem of Koch and Tataru), but nothing proves it from the negative side: the companion chooses its step sizes and scales by compactness, so it gives no rate.

## 5. Attributions and literature

| Statement | Source | Result |
|---|---|---|
| Limit of the index at conical points; Step 1 by compactness, with a scale depending on $\mu$ and $\Omega$ | Kriventsov–Li, Theorem 1.3 and Section 2.1 | correct |
| Three radii inequality in star-shaped domains | Kukavica–Nyström, Lemma 3.1; LMNN, Lemma 3 | correct, wrong number (m1) |
| Growth by $1+C\tau$ per scale | LMNN, Lemma 4 | correct |
| Bounded index in Dini domains | Kukavica–Nyström, Theorem 2.2; Adolfsson–Escauriaza (abstract read; Kenig–Zhao, arXiv:2107.06324, Remark 2.10, cite its Theorem 0.4) | correct |
| Dini sharp for the size of singular sets, "a different quantity" | Kenig–Zhao, arXiv:2212.01541, Theorem 1.2 and Remarks 1.4 | correct. Their examples are planar domains times $\mathbb R^{d-2}$ with positive functions, so there the index is bounded |
| Convex domains | Adolfsson–Escauriaza–Kenig | correct. McCurdy, arXiv:1907.02640 (Lemmas 3.4, 4.3: monotone and uniformly bounded frequency), also treats convex domains only; the target does not mention him, and no citation is needed |
| Tolsa: not mentioned in the target | arXiv:2004.10721, Theorem 1.1: for Lipschitz graphs with small slope, in particular $C^1$, $\{\partial_\nu h=0\}$ has surface measure zero | should be cited. He says that his proof does not ensure that the frequency is locally uniformly bounded "(or even pointwise bounded!)"; this fits both N099 results |

*Read or searched for the relevant passages:* arXiv:1907.02640, 2004.10721, 2104.09012, 2212.01541, 2303.02046, 2305.00612, 2307.10517, 2405.05044, 2507.23614, 2609.17224, 2612.29179; Koch–Tataru; Kukavica–Nyström (statements and the beginning of the proof). *Abstract only:* Adolfsson–Escauriaza; arXiv:2402.08881, 2405.12718, 2512.07297, 2608.01683, 2609.21988, 2610.15465.
*Searched:* papers citing Kukavica–Nyström (65), Adolfsson–Escauriaza (106), Tolsa (32), Kriventsov–Li (5); 20 arXiv queries (boundary unique continuation, doubling index, frequency, non-Dini, log-Lipschitz, Osgood); 8 web searches. I found no boundary result for non-convex $C^1$ domains beyond Dini, and no counterexample with an explicit modulus. A paper of December 2025 (arXiv:2512.07297) still says that for Lipschitz domains the boundedness of the doubling index is unknown.

## 6. Wording that I accept for the sheet N099

Compiled with the present sheet in /tmp: no overfull boxes. The item number and the references to other items have to be adapted when the companion is recorded.

```latex
\item[(7)] \emph{Complement for $C^1$ domains: a dichotomy with a rate, and boundedness beyond the Dini condition.} Let $d\ge2$, let $\Omega$ be a domain with
$\Omega\cap B(0,1)=\{y\in B(0,1):y_d>f(y')\}$, $f\in C^1$, $f(0)=0$, $|\nabla f|\le L$ and $|\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|)$, where $\omega$ is positive
and nondecreasing and $\omega(0+)=0$. Let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B(0,1)$, and let
$p\in\partial\Omega\cap B(0,\frac14)$.\\
(a) There are $c,C>0$, depending only on $d$, and $\rho_0>0$, depending only on $L$ and $\omega$, such that $N_h(p,r)\le\frac c{\omega(128r)}-C$ for one
$r\in(0,\rho_0]$ implies $N_h(p,\rho)\le N_h(p,r)+C$ for all $\rho\in(0,r]$. So either $N_h(p,\cdot)$ is bounded on $(0,\rho_0]$, or
$N_h(p,r)>\frac c{\omega(128r)}-C$ for all $r\in(0,\rho_0]$.\\
(b) There is an absolute constant $C_*$ such that $\sup\{N_h(p,r):p\in\partial\Omega\cap B(0,\frac14),\ 0<r<\frac1{16}\}<\infty$ whenever
$\int_r^1\omega(t)\frac{dt}t-\frac1{C_*}\log\log\frac1r$ is not bounded below as $r\to0$; for example, if $\omega(r)\le\frac{c'}{\log(1/r)}$ for small $r$ with
$c'<\frac1{C_*}$. The supremum is then bounded in terms of $d,L,\omega$ and the supremum of $N_h(p,r)$ over the same $p$ and $\frac{\rho_0}2\le r<\frac1{16}$. So the
Dini condition $\int_0\omega(t)\frac{dt}t<\infty$ is not necessary.\\
\emph{Idea.} The value $\mu_k=(2k+1+d)\log2$ of $N$ belongs to the exponent $k+\frac12$, at distance $\frac12$ from the exponents $1,2,\dots$ of the half-space. If
$\partial\Omega\cap B(p,64r)$ is a Lipschitz graph with constant $\tau$ and $\tau\mu_k\le c_1(d)$, then $N_h(p,\cdot)$ cannot pass from below $\mu_k-\frac12$ at the scale $r$
to above $\mu_k$ at a scale $2^{-i}r$: otherwise $|x-p|^{-k-1/2}h$ would have nearly constant mean square over many scales, which contradicts an $L^2$ estimate for the
Laplacian with the weight $|x-p|^{-k-1/2}$ whose constant does not depend on $k$. This gives (a). By \cite[Lemma~4]{LMNN21} the index grows at most by the factor $1+C\omega$
per dyadic scale; under the hypothesis of (b) it is therefore below the threshold in (a) at some scale.\\
\emph{Credit.} That $N_h(p,\cdot)$ is bounded or tends to infinity is due to Kriventsov and Li \cite[Theorem~1.3]{KL25}. The interior analogue of (b) is known: Koch and
Tataru \cite[Theorem~1]{KT01} prove strong unique continuation at $0$ for equations $\partial_i(g^{ij}\partial_ju)=0$ with
$|x||\nabla g(x)|\le\varepsilon/\log(1/|x|)$, $\varepsilon$ small; also there the exponents of the weights have to avoid the spectrum, and perturbations of size $c/\kappa$ are harmless for the
exponent $\kappa$. In the interior, for continuous coefficients, Jiang and Wang \cite[Theorem~3.8]{JW26} prove almost monotonicity of the index under a condition that is exponential in an a priori bound
for the index. New as far as we can tell: the rate in (a), which is linear in the index and needs no a priori bound, and (b) at the boundary of $C^1$ domains.\\
\emph{Open} for $d\ge3$: is the index bounded for $\omega(r)=\frac C{\log(1/r)}$ with large $C$, or for any other explicit modulus not covered by (b)? For every $C^1$ domain and
every $h$ with unbounded index at $p$ one has $N_h(p,r)>\frac c{\omega(128r)}-C$ and $\int_r^1\omega(t)\frac{dt}t\ge\frac1{C_*}\log\log\frac1r-C'$ for small $r$. For $d=2$ the index is always bounded, by (2).
```

New bibliography entries:

```latex
\bibitem{KT01} H.~Koch, D.~Tataru, \emph{Carleman estimates and unique continuation for second-order elliptic equations with nonsmooth coefficients}, Comm.\ Pure
Appl.\ Math.\ \textbf{54} (2001), no.~3, 339--360.
\bibitem{JW26} W.~Jiang, J.~Wang, \emph{Geometric sets of elliptic equations with Dini coefficients}, arXiv:2609.17224 (2026).
```

Add Tolsa's paper to "Previous results", if the companion's record does not do it. The sheet must not say that $1/\log(1/r)$ is the sharp order.

## 7. Required fixes

1. **S1, S2:** cite Koch–Tataru (Theorem 1 and Proposition 5.1) as the interior analogue with the same borderline, and Jiang–Wang (Theorem 3.8) for the non-uniform interior version of Lemma 4.
2. **m1:** LMNN Lemma 3 (not Lemma 2); Kukavica–Nyström Lemma 3.1.
3. **m3:** state that for $d=2$ the index is always bounded.
4. **m4–m6:** explain or drop $J\approx\log N$; add the missing references; correct the time; say how $S(h)\le\Phi(M(h))$ differs from the quantitative question on the sheet.
5. Optional: **m2**, the equivalent hypothesis with $\log\log\frac1r$ (used in the accepted wording; proof in m2).

No fix changes a proof. An errata section in the target and the text of Section 6 on the sheet are enough.
