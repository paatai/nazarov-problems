Curated by Paata Ivanisvili

# Second check of Proposition N ($b_\rho<0$ for all $\rho$ slightly above $2j$)

Object: Section 4 of `targets/nodal-small-components-clt/audit_hostile_A.md`. The file was edited while I read it; Sections 4.1–4.7 did not change (compared line by line at 02:48 PT; md5 of the file then `783bb588ddb0d0432e3efe800834d721`).
Work of 22 December 2026, 02:13 PT to the time at the end. I first read only the statement and the idea, derived the formula, the constant and the frozen modes myself, and then read the proof line by line. No `blind_*` file was opened. Code: `code_check_N/` (own programs; no verdict depends on them).

## 1. Verdict

**Proposition N is CONFIRMED.** There is $\delta>0$ with $b_\rho<0$ for all $\rho\in(2j,2j+\delta)$, and $b_\rho=-(\frac7{48}+o(1))K_D^2\nu_\rho(0)$ for $\rho=2j+D$, $D\downarrow0$. I found no gap and no wrong constant. So for these $\rho$ Theorem 1 holds without the condition $b_\rho\ne0$: the variance has exact order $n^2\log n$ and the central limit theorem holds (for $n\ge n_1(\rho)$).

The proof gives **no explicit $\delta$**, and it gives **no other $\rho$** (Section 6). Optional remarks for the author: Section 7.

## 2. Answers to the three questions

**Which components appear when $\rho$ crosses $2j$?** Only almost circular ones around one extremum of $g$. Let $\Omega$ be the interior. It is one nodal domain, since two would need area $2\pi j^2>\pi\rho^2/4$. By Faber–Krahn $|\Omega|\ge\pi j^2$, by the isodiametric inequality $|\Omega|\le\pi(j+\frac D2)^2$. Put the origin at the extremum; then $a_1=0$. The width of the curve in direction $\phi$ is $2j+2x(\phi)+q(\phi)$, where $x$ is linear in the even modes and $q$ is quadratic in the odd modes with
$\overline q=\sum_{k\,\mathrm{odd}}2\kappa_k^2|u_k|^2\big(\frac{1+k^2}j+2\delta_k\big)>0$, $u_k=a_k/a_0$. As $x$ has mean $0$ and $2x+q\le D$:
even modes satisfy $\kappa_k|u_k|\le CD$, odd ones $\kappa_k|u_k|\le C\sqrt D$. So the even modes up to $K$ and the odd ones up to about $K/2$ are frozen, where $\kappa_K\approx D$.

**Is there a jump of $\nu_\rho$?** No. $\nu_\rho(0)=0$ for $\rho\le2j$, and for $\rho>2j$ it is positive but smaller than every power of $D$:
$$\nu_\rho(0)=\exp\big(-(\tfrac58+o(1))K_D^2\log K_D\big)=\exp\Big(-\big(\tfrac58+o(1)\big)\frac{\log^2(1/D)}{\log\log(1/D)}\Big)$$
($\frac12$ from the even modes, $\frac18$ from the odd ones). The sign of $b_\rho$ is therefore a statement about the *ratio* $b_\rho/\nu_\rho(0)$.

**The fourth derivative in $T$.** By Cameron–Martin all dependence on $T$ goes into the weight $e^{T\ell-T^2\sigma^2/2}$, $\ell=\cos\varphi\,P+\sin\varphi\,R$, where $P$ contains $a_0$ and the even modes and $R$ the odd ones. Averaging the fourth Hermite polynomial over $\varphi$ gives $\frac38X$ and $b_\rho=\frac83[T^4]\nu_\rho=\frac1{24\pi}\mathbb E[W\Phi X]$, as in Lemma N1. The factor $e^{-T^2w_1^2}$ of the Kac–Rice density is what makes $V_o$ contain the two dimensions of $a_1$.

## 3. A shorter form of the last step (mine)

For every rotation invariant event that depends only on $a/a_0$, with a weight homogeneous of degree 2 (as $W$), and every finite set $I$ of modes,
$$\langle X_I\rangle=-2(V_e^2+2V_eV_o-V_o^2)+\operatorname{Var}(P_I^2+R_I^2)+4(V_e-V_o)\langle R_I^2\rangle .\tag{1}$$
*Proof.* $X_I=(P^2+R^2)^2-(6V_e+2V_o)P^2-(6V_o+2V_e)R^2+3V_e^2+3V_o^2+2V_eV_o$. By rotation invariance $\langle P^2+R^2\rangle=\langle a_0^2+2S\rangle$, and this is $V=V_e+V_o$, because $a_0^2+2S$ is independent of $a/a_0$ and has the $\chi^2_V$ law. Insert $\langle P^2\rangle=V-\langle R^2\rangle$. $\square$

*Consequences.* (i) Section 4.7 needs only $\operatorname{Var}(P^2+R^2)=o(K^2)$ and $\langle R^2\rangle=o(K)$, and both follow from Lemma N5. (ii) If the modes in $I$ are exactly frozen, then $P^2+R^2=a_0^2$ has variance $2V$ and
$$\langle X\rangle=-2(V_e^2+2V_eV_o-V_o^2-V_e-V_o).\tag{2}$$
With the *effective* numbers $V_e,V_o$ this agrees with the simulated values within 1 per cent for $D\le10^{-4}$, while the leading term alone is off by 12, 6 and 3 per cent at $D=10^{-4},10^{-12},10^{-40}$ (Section 5). (iii) The sign is negative if and only if $V_o<(1+\sqrt2)V_e+O(1)$. Here $V_o/V_e\to\frac12$, so there is a wide margin.

## 4. Check of the proof, step by step

| Step | What I did | Result |
|---|---|---|
| (N1) | rederived: density of $\nabla G(0)$, $W=\frac14\lvert b_0^2-\lvert b_2\rvert^2\rvert$, marks $1/m$, $\gamma$ unique for $\rho<2\sqrt2j$ | correct |
| $X_I$, $V_e$, $V_o$ | rederived; mean over $\varphi$ of $\ell^4-6\sigma^2\ell^2+3\sigma^4$ is $\frac38X$ | correct |
| Lemma N1 | (N6) and the two-constants step recomputed ($1-\frac2\pi\arctan\frac43=0.4097$, so $30\cdot0.4=12$; Cauchy's estimate costs $M^2=K^8$). The map $S_\lambda$: change of density and volume bounded; the diameter grows at rate $\ge\frac D2$ | correct |
| Input from the target | Lemma 4.3 is applied for $\lvert T\rvert\le1$; allowed, since $\lVert\cos(y_1+\varphi)\rVert_{C^2}\le1$. The constants stay bounded as $\rho\downarrow2j$: they use only $\rho>4$ and a density bound on $[3,\rho+2]$ | correct |
| Lemma N2 | (i) $\frac34\le h\le\frac4\pi\arctan\sqrt d$ gives $d\ge0.446$; (ii) $H_e^2\le R^2-Rp$ and the area formula; (iii) $\lambda_2(B_+)\approx2.5\ge2$ | correct |
| (N3), $q_u$ | rederived (curve to second order, then support function $u+u'^2/2j$); products of even and odd modes cancel in the width | correct |
| Lemma N3 | bootstrap $D^{1/4}\to D^{1/5}\to D^{2/5}\to\sqrt D\to K^{10}D$; tail: $D^{-8}J_k(4)\le e^{-12K\log K+O(K)}$ for $k\ge20K$ | correct |
| (A), (B), (C) | recomputed. (B): the exponent of $D$ is $128K-8$, and $64K^2\log K$ is lost; (C) against (A) leaves $K^{-20\lvert I\rvert+O(1)}\le K^{-9K}$ | correct for large $K$, see 7(c) |
| (N5) | $k_o=\frac K2\big(1+\frac{\log2+o(1)}{\log K}\big)>\frac K2$. So $q$ has frequencies beyond $k_e$, about $\frac{\log 2}2\frac K{\log K}$ of them; this is where the error of Lemma N5 comes from | correct |
| Lemma N4 | $\mathbb E[X_M\mid a_0,a_I]=X_I$; errors $K^{-37}$, $K^{-36}$, hence $\eta=K^{-33}$; (N7) | correct |
| (N8) | density of $a_0$ for given $u$ is $\lvert a_0\rvert^{2+2\lvert I\rvert}e^{-\mathcal Q/2}$ | correct |
| Lemma N5 | see below | correct |
| 4.7 | done again with (1) | correct |

*Lemma N5 (the decisive one).* The danger is that $O(1)$ threshold modes take a positive fraction of $\mathcal Q\approx\frac32K$; since $S\le\mathcal Q/2$ is all one has for free, this would change the constant and could change the sign. The argument excludes it. $A[\beta]$ is log-concave and rotation invariant, so $A[\beta]\le A[\overline\beta]$: this gives the upper bound (N10). For the lower bound the frequencies of $q$ in $\pm\mathcal E'$ are removed by a translation. The frequencies in $\mathcal T_e$ cannot be differences $k-l$ (these are smaller than $k_o$), so they are sums with random phases, $O(K^{-1/2})$.
The frequencies beyond $k_e$ use only odd $k>k_e-k_o$, and making these modes smaller by $1/\log K$ costs $e^{-O(K\log\log K/\log K)}$. $\tau$ has the law Beta$(|\mathcal O|,n_e+1)$ with mean $\to\frac15$. All steps hold. The softer variant (average over $D$) is also correct and confirms the conclusion for some $\rho$ in every interval by a different argument.

## 5. Attempts to break it

1. **Normalization and sign against a published theorem.** With $\Phi\equiv1$ the formula counts *all critical points*. By quadrature $\langle X\rangle=-0.66666667$ and $\nu=\frac1{2\sqrt3\pi}$, hence $576\,b^2=1.00000000\cdot\frac1{27\pi^2}$. This is the constant of Cammarota–Wigman (arXiv:1510.00339, Theorem 1.1: $\operatorname{Var}=\frac1{3^3\pi^2}\ell^2\log\ell+O(\ell^2)$), and the negative sign is that of Cammarota–Marinucci (arXiv:1907.05810).
2. **Direct count without Kac–Rice and without modes** (`direct_count.cpp`): components of $g+T\cos(y_1+\varphi)$ on a grid, area $1.75\cdot10^7$. Values of $10^4\cdot\frac83T^{-4}(\nu_\rho(T)-\nu_\rho(0))$, compared with (N1) at the same $T$ (`palm_T.cpp`, own code):

| $\rho$ | $T=0.7$: count / (N1) | $T=0.9$ | $T=1.1$ | $10^4b_\rho$ (mine) | audit |
|---|---|---|---|---|---|
| 5.5 | $-9.7(10)$ / $-9.7(3)$ | $-7.3(4)$ / $-7.7(2)$ | $-5.6(2)$ / $-5.9(1)$ | $-13.8(2)$ | $-13.3(2)$ |
| 6.0 | $-19.8(16)$ / $-21.4(4)$ | $-16.3(6)$ / $-17.2(3)$ | $-12.9(3)$ / $-13.2(3)$ | $-29.7(3)$ | $-29.3(4)$ |
| 6.5 | $-25.2(19)$ / $-27.5(5)$ | $-21.3(7)$ / $-22.3(4)$ | $-17.0(3)$ / $-17.4(3)$ | $-38.2(3)$ | $-37.9(4)$ |

3. **Threshold modes for very small $D$** (`model_law.cpp`, a hit-and-run sampler, different from the audit's program). The last column is $\sum\langle|a_k|^2\rangle$ over the modes that are neither frozen nor free; Lemma N5 needs $o(K)$, and it seems to be bounded.

| $D$ | $K$ | $\langle X\rangle$ | formula (2) | $\langle X\rangle/K^2$ (limit $-3.5$) | partly frozen |
|---|---|---|---|---|---|
| $10^{-2}$ | 6 | $-144.2(4)$ | $-148$ | $-4.00$ | 0.50 |
| $10^{-4}$ | 9 | $-277.4(7)$ | $-279$ | $-3.42$ | 0.64 |
| $10^{-8}$ | 13 | $-607(1)$ | $-609$ | $-3.59$ | 0.19 |
| $10^{-12}$ | 17 | $-1037(2)$ | $-1037$ | $-3.59$ | 0.11 |
| $10^{-20}$ | 23 | $-1927(4)$ | $-1930$ | $-3.64$ | 0.09 |
| $10^{-40}$ | 38 | $-5010(15)$ | $-5015$ | $-3.47$ | 0.01 |
| $10^{-80}$ | 62 | $-14330(170)$ | $-14260$ | $-3.73(5)$ | 0.22 |

4. **Can the sign be positive for a similar event?** Yes. For the event $\max_{2\le k\le7}|u_k|<0.8$ with weight $W$, $\langle X\rangle=+3.5(7)$; and by (2) it is positive when many more odd than even modes are frozen. So the negative sign is not automatic. It comes from the geometry: the diameter constrains the even modes to first order and the odd ones only to second order.

## 6. Does the argument give more values of $\rho$?

**No further $\rho$, and no explicit $\delta$.** The error in Lemma N5 is of relative size $\log\log K/\log K$. Even with bounded $S$, the expansion of the diameter with the stated powers of $K$ needs $K^{16}\sqrt D<1$, that is $D<10^{-50}$ or so. For $\rho$ at a fixed distance from $2j$ only 2 to 4 modes are constrained, and point 4 of Section 5 shows that the sign then depends on the exact shape of the event. By (1), what is missing for other $\rho$ is an upper bound for the conditional variance of $P^2+R^2$ (the squared amplitude of the plane wave component in a random direction), given a small component at $0$. For $5\le\rho\le7$ the sign is numerically certain (audit and Section 5), but not proved.

**What it does give in addition.**
- *Windows.* For every fixed $\theta>1$ and all small $D$ the number of components with diameter in $(2j+D,2j+\theta D]$ (in units $1/n$) also has a negative coefficient. By (N7) and Lemma N5 $\frac{d\log\nu}{d\log D}=(\frac54+o(1))K$, so $b_{2j+\theta D}/b_{2j+D}\to\infty$. By linearity in Theorem 1(b) variance and central limit theorem follow for the window. This is proved.
- *Other counts (sketch, not needed here).* For components of **length** $\le2\pi j+D$, or enclosed **area** $\le\pi j^2+D$, the constraint is a positive definite diagonal form in all modes $k\ge2$, for the length $\pi\sum_{k\ge2}2\kappa_k^2|u_k|^2(\frac{1+k^2}j+2\delta_k)\le D$. So even and odd modes freeze equally, $V_e,V_o=K'+O(1)$ with $K'=K_{\sqrt D}$. Lemma N5 becomes trivial, because each $|a_k|^2$ is a truncated exponential variable with mean $\le1$. The result is $\langle X\rangle=-(4+o(1))K'^2$, $b=-(\frac16+o(1))K'^2\nu$. The second-order formulas were tested numerically (`length_area.py`). Monte Carlo at 2 per cent above the minimum: $24b/\nu=-48(1)$ (length), $-44(1)$ (area). To be checked before use: closeness to a disc (Bonnesen's inequality for the length, a quantitative Faber–Krahn inequality for the area), and stability in the sense of Corollary 4.4 for these counts.
- *A lead, not a proof.* If $\rho\mapsto b_\rho$ were real analytic on an interval $(2j,\rho_1)$, then $b_\rho\ne0$ there outside a discrete set. In favour: the diameter has no critical configurations except nodal curves of constant width, since values of solutions at finitely many points can be prescribed, so all longest chords can be shortened at once. I have no proof of analyticity.

## 7. Optional remarks for the author

(a) Use (1) in 4.7, and quote (2) next to the leading term in the table of Section 5.
(b) Lemma N1: add that $\|\cos(y_1+\varphi)\|_{C^2}\le1$, so that Lemma 4.3 of the target applies up to $|T|=1$ (Lemma 6.2 there is stated for $|T|\le\frac14$).
(c) (B): the bound is $e^{-64K^2\log K+cK^2}$ with $c\approx300$, so "$\le e^{-63K^2\log K}$" needs $\log K>300$. This is harmless for $D\downarrow0$. Much less is needed (anything below the lower bound (A) with some room), but no reader should expect a usable $\delta$.
(d) (N2), (N4), even modes: $\kappa_k|u_k|\le CD$ holds without powers of $K$ in the model, because $D-2x-q\ge0$ has mean at most $D$ and $|\hat q_k|\le C\overline q$.

## 8. Wording that I would accept

"There is $\delta>0$ such that $b_\rho<0$ for all $\rho\in(2j,2j+\delta)$; so for these $\rho$ the variance is $576\,b_\rho^2n^2\log n+O(n^2)$ with $b_\rho\ne0$, and the central limit theorem holds. ($\delta$ is not explicit. For other $\rho$ the sign is known only numerically: $b_\rho<0$ for all tested $\rho$.)"

Completed on Tuesday 22 December 2026, 02:51 PT.
