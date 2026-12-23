Curated by Paata Ivanisvili

# Hostile audit A of `nodal-concentration-exponent/constructor_A.md` (N087)

Audited file: md5 48223b161b2221c7a4430d0bf5717ac1 (statements file: md5 106b948dd366440c957967209cd9dba5). FINAL VERSION, Tuesday 22 December 2026, 02:56 PT. No `blind_*` file of this folder was opened. Notation as in the audited file: $D=2n+1$, $\ell=\log(1/\eta)$, [C] = `targets/nodal-variance-cubic/constructor_A.md`.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: $\mathbb P\{\lvert N/n^2-a\rvert>\varepsilon\}\le2\exp(-c\varepsilon n/\log^{5/2}(1/\varepsilon))$, $n\ge n_0(\varepsilon)$ | **VALID** |
| Theorem 2: $\mathbb P\{N/n^2<a-\varepsilon\}\ge e^{-C\varepsilon n}$, $n\ge n_0(\varepsilon)$ | **VALID** |
| Corollary 3: $p_*=1$ | **VALID** |
| Theorem 4: $H(Q\vert P)\le\eta D$ implies $\lvert\mathbb E_QN-\mathbb E_PN\rvert\le C\eta\log^{5/2}(1/\eta)n^2$, $n\ge n_1(\eta)$ | **VALID** |
| Proposition 3.4 and Lemmas 3.1–3.3, 4.1–4.5, Proposition 5.1 | **VALID** |
| Remark 7.3 (centred at $\mathbb EN(f_n)$ the bound holds for $n\ge\varepsilon^{-C}$) | correct; the proof gives $n\ge\varepsilon^{-5}$ (Section 3 below) |
| Remarks 7.1 (level $\ell\neq0$), 7.4, 7.5 (plane) | heuristic or not written out; not claims, not to be recorded |

Novelty: **new as far as I can tell** (Theorems 1, 2, 4). No fix is needed for validity; seven editorial points are in Section 5.

**Status of the problem N087: solved.** The printed question ("it would be nice to reduce the power 15 of $\varepsilon$ to something more reasonable") and the goal of the sheet ("ideally determine the optimal exponent $p_*$") are both answered: $p_*=1$, with a proof in both directions. What remains is a refinement: whether the logarithm can be removed.

## 1. Line by line

### Section 3
- **(3.1), Lemma 3.1.** $\Pi_x\Pi_x^*=I_d$, so the average of $\Pi_x^*\Pi_x$ has trace $d$; it commutes with $SO(3)$, and $H$ is irreducible of real type, so it is $\frac dDI$. The two inequalities are duality plus $\|\Pi_xB\Pi_x^*\|_{HS}\le\|\Pi_xB\|_{HS}$ ($\Pi_x^*$ is an isometry). Correct.
- **(3.2).** I compared with J. Lehec (Ann. IHP 49 (2013), arXiv:1006.3028). Proposition 1 there: for a Brownian motion on *any* filtered space and any adapted drift the entropy is at most half of the energy. Theorem 2 there: equality is attained by an adapted drift on Wiener space. This is what is used. In Lemma 3.2 the process $\Pi_xB$ is a Brownian motion for the large filtration and $\Pi_xu$ is adapted to it, so Proposition 1 applies.
- **Lemma 3.2.** First claim: average of $\frac12\mathbb E\int|\Pi_xu|^2$ with (3.1). Third claim: $\log(1+p(e^\theta-1))\le pe^\theta=\sqrt p$ for $\theta=\frac12\log\frac1p$. Correct.
- **Lemma 3.3.** $\operatorname{avg}_y\min(1,CK^2/r)^{3/2}\le Cn^{-2}(K^4+K^3\sqrt n)$ on a hemisphere, the other one by symmetry; times $D$: $C(K^4/n+K^3/\sqrt n)\le CK^3n^{-1/2}$ for $K^2\le n$. Correct.
- **Proposition 3.4.** (3.3): the tensor of the derivatives of order $j$ is $\sigma^{-j/2}$ times the chaos component of order $j$ of a function bounded by $M$, with the factor $\sqrt{j!}$. (3.4): two applications of (3.1), one factor $\frac dD$ each. (3.5): $\langle(\Pi_x^*)^{\otimes3}T,(\Pi_y^*)^{\otimes3}T'\rangle=\langle T,t_{xy}^{\otimes3}T'\rangle$. Itô's formula for $\nabla M_t(X_t)$ and $\nabla^2M_t(X_t)$: the components solve the backward heat equation and have bounded derivatives because $s_0>0$, so the local martingales are martingales and $y_1,y_2$ are absolutely continuous. Comparison: $(\sqrt y)'\le(\sqrt{A})'+\beta$, $A=y(0)+\int\alpha$. Time integrals: $\int_0^t\sigma^{-3}\le\frac12\sigma_t^{-2}$, $\int_0^t\sigma^{-2}\le\sigma_t^{-1}$, $\int_0^1\sigma^{-1}\le\ell_0$. The drift enters only through $\int\mathbb E|u_t|^2dt\le2\eta D$; no pointwise bound in $t$ and no sup-norm bound is used. $\nabla M_0(0)=0$ because $F$ is even. $\nabla^2M_0(0)=bI$ with $Db=\varpi$, so $y_2(0)=\varpi^2/D$ and $\eta Dy_2(0)=\eta\varpi^2$. Correct.

### Section 4
- **Lemma 4.1.** The cells of the grid have diameter $\frac{\sqrt2}4L<\frac L2$; the geodesics differ from the images of the lines by $O(L^3/\nu^2)$. Jensen's formula on $|t|\le16L$; $\log\sup=16L+\log S_j$. $|\mathbf k|^2=P_n(\cosh(2\operatorname{Im}t/\nu))\le e^{2|\operatorname{Im}t|}$; $\int_{|t|\le16L+1}e^{2|\operatorname{Im}t|}\le C\sqrt Le^{32L}$. Correct.
- **Lemma 4.2.** Correct, with $\kappa_1\ge3$; both kinds of terms give at most $C\eta$ before the factor $CL^{-2}$.
- **(4.1), Lemma 4.3.** (a): at most $CL^2\beta_0^{-2.2}$ net points, density bounded, volume $C\beta_0^3$, and $L^2\le4\eta^{-2}$: total $C\eta^{14}$. (b): zero sets move by at most $2\beta_0^3$, there are at most $CL^2$ relevant curves of the *solution* $u_a$ ([C, Lemma 4.2]); the perturbation $v$ need not be a solution. Correct.
- **Lemma 4.4.** $\frac{2A\ell}L\cdot\frac2{5\ell}(\eta^{5/2}+d\eta)\le C(1+\frac\ell L)\eta$. The cancellation of $\ell$ between the height of the truncation and the factor $1/\log(1/p)$ of Lemma 3.2 is correct. $\beta_0^{-8}64^{-K}\le\eta^5$ for large $C_3$. Correct.
- **Lemma 4.5.** $\mathbb E[|z|^2-d\,|\,y]=(|y|^2-d)/(1+s_0)$. $\sum_{|k|\le n}\hat\sigma_k=0$ since $\hat\psi$ depends on $f/|f|$ only. $|\hat\sigma_k|\le C2^{-|k|/12}$ for $|k|>K$ passes to the truncated functional, because $\min(\cdot,A\ell/L)$ is a contraction. Correct.

### Section 5
$Md\le C\ell(1+\ell/L)$, $\ell_0\le C\ell$; $\sum_L(\ell+\ell^2/L)\sqrt\ell\,\eta\le C\ell^{5/2}\eta$. $N_>\le2\pi\nu n/(2L_1)\le C\eta n^2$ holds for every spherical harmonic with regular nodal set, hence $Q$-almost surely. In the proof of Theorem 1 the two one-sided events are treated separately, each by its own conditional law; so both signs are covered. Correct.

### Section 6
- **Step 1.** $\#\mathsf B\le\varrho^2n+2$, $H\le(\varrho^2n+2)\frac{C_0}{2\varrho}\le C_0\varrho n$ for $n\ge2/\varrho^2$. Data processing: $H\ge\frac12\log\frac1{P(\mathcal A)}-\log2$. Correct.
- **Step 2.** (6.2)–(6.4) correct. The indicator is squeezed between even polynomials; the boundary has measure $0$. $v(\psi)=\frac2\pi\arccos\frac{\cos\varrho}{\cos\psi}\ge c\sqrt{\varrho^2-\psi^2}$. (6.4) is uniform up to the poles.
- **Step 3.** (6.5) is deterministic: a small curve that touches the weights of $S^-$ lies in $S$ and has a point of maximal latitude, where $\partial_1f'=0$; every other small curve has its whole integral in $X\setminus S^-$. (i) uses [C, Lemma 4.4] with $u=f$ and an arbitrary random solution $u'=f'$; that is how [C] states it. (iii) The Jacobian at a zero of $(f',\partial_1f')$ is $|\partial_2f'||\partial_1^2f'|$; $f'$ and $\partial_1f'$ are independent at a point; adding $\lambda f'$ (which is $0$) replaces $m^2$ by $n^2-m^2=O(\varrho^2n^2)$ on $\mathsf B$. This is the reason why the band is almost empty. The limit of the integral is at most $\frac C{\mathfrak m}\int(\varrho^2-\psi^2)^{-1/2}d\psi=C\varrho/C_0$. Correct.
- **Step 4.** $(1-\sin\varrho)a+\frac{a\varrho}{16}+\frac{a\varrho}8+\frac{a\varrho}{16}\le a-0.65a\varrho$. The order of the choices ($C_0$, $\varrho$, $\rho$, $\delta$, $n$) is consistent. Correct.
- **Corollary 3.** Correct for the definition of $p_*$ on the sheet.

## 2. Quotations of [C]

Checked against the file: Lemma 3.2 and Corollary 3.3 (operator norm of the correlation of the modes at two points, for all $K$ and all pairs of points); Lemma 4.2 (at most $Cr^2$ closed nodal curves of a solution in $B(x,r)$, $r\le\nu/10$); Lemma 4.3 (bounds, equivariance, scaling); Lemma 4.4 ($u$ has the law of $f$, $u'$ is an arbitrary random solution); Corollary 4.5 ($K\ge C_2L$, error $C2^{-K/12}$); the total length $\le2\pi\nu n$. All are quoted correctly, with absolute constants, uniformly in $n$ and in $1\le L\le\nu/40$. In the audited file $L\le2/\eta$ is fixed while $n\to\infty$, so the range is respected.

## 3. The points of attack

1. **A perturbation that is not small in sup norm.** There is no perturbation of the function in the upper bound; two *laws* are compared. The drift may be concentrated in space or in time. Test 1: a deterministic shift $h$, $|h|^2=2\eta D$; the change of a smoothed bounded even local functional is at most $CM\operatorname{avg}_x|\Pi_xh|^2=2CMd\eta$ for every $h$, also if $h$ is concentrated. Test 2: replace the sphere by $D/d$ independent blocks; then $D\tau_3=d$ is not small, and the proposition gives only $M\sqrt{d\eta}$ (up to the logarithm), which is the true order for blocks. So the hypothesis that is responsible for the linear bound is $D\tau_3\to0$ (few parameters, many places), and it is used honestly.
2. **Uniformity in $\varepsilon$ and $n$; does $n_0(\varepsilon)$ hide something?** The constants $c,C,\varepsilon_0,\eta_0$ are absolute. I collected all conditions on $n$ in Theorem 4: $K^2\le n$, $L\le\nu/40$, and $M^2\eta D\tau_3\ell_0\le C\eta^2$, that is $n^{1/2}\ge C\ell^3(L+\ell)^3/(L^2\eta)$; all follow from $n\ge C\ell^{12}\eta^{-4}$. So with $\mathbb EN(f_n)$ in the place of $an^2$ Theorem 1 holds for $n\ge\varepsilon^{-5}$ and small $\varepsilon$. With $an^2$ one needs in addition a rate for $\mathbb EN(f_n)/n^2\to a$, for which I know no reference. The theorem of Nazarov and Sodin has an arbitrary $C(\varepsilon)$, so it is itself a statement for $n\ge n_0(\varepsilon)$; Theorem 1 is a full answer to the printed question. *Two consequences must be said on the sheet:* (a) no variance bound follows from Theorem 1 beyond trivial ones, because it is silent for $n<n_0(\varepsilon)$; the sentence "Any admissible $p$ gives $\operatorname{Var}N(f_n)\lesssim n^{4-2/p}$" on the present sheet is true only for bounds that are uniform in $n$; (b) the older theorem of this project (exponent $3+\gamma$, all $n\ge1$, centred at a median) is not contained in the new one and stays on the sheet.
3. **The logarithm.** $\ell^{5/2}$ is made of $\ell$ (height $A\ell/L$ of the truncation), $\ell$ (number of dyadic scales) and $\ell^{1/2}$ (time integral of $\sigma_t^{-1}$). Correct count. It is probably an artefact.
4. **The lower bound.** The shift does lower the count by $\varepsilon n^2$ at the cost $C\varepsilon n$. Confirmed by the numerics below.
5. **Signs.** Upper bound for both signs. The lower bound is for the lower tail only. This is enough for $p_*$. For the upper tail alone no lower bound is claimed; the sheet should not suggest one.
6. **Sphere against plane.** (3.1) uses the irreducibility of $H$ and has no exact analogue on a disc. Remark 7.5 proposes the inequality of Agmon and Hörmander; this is plausible, but it is not written out (boundary terms, components that meet the boundary, the size of $\varpi$ without exact invariance). **There is nothing to record for N225.**

## 4. Numerics (`code_audit_A/sim_band.py`; $n=100$, 300 samples per law)

$\mathbb E_PN/n^2=0.0611\pm0.0002$. Law $P'$ of Section 6 (the claim: relative drop close to $\sin\varrho$ for large $C_0$, cost proportional to $\varrho n$):

| $\varrho$ | $\sin\varrho$ | drop, $C_0=6$ | drop, $C_0=20$ | drop, $C_0=60$ | entropy$/(\varrho n)$ for $C_0=6,20,60$ |
|---|---|---|---|---|---|
| 0.2 | 0.199 | 0.126 | 0.178 | 0.220 | 2.6, 9.4, 29 |
| 0.3 | 0.296 | 0.187 | 0.269 | 0.313 | 2.7, 10.2, 32 |
| 0.4 | 0.389 | 0.231 | 0.318 | 0.373 | 2.3, 9.0, 29 |

Law $Q_s$: variance $1+s$ for $|m|\ge n/2$ (the claim: change of the mean at most linear in $\eta$, up to logarithms):

| $s$ | $\eta$ | $(\mathbb E_{Q_s}N-\mathbb E_PN)/n^2$ | divided by $\eta$ |
|---|---|---|---|
| 0.5 | 0.024 | $-0.0011\pm0.0003$ | $-0.045$ |
| 1 | 0.078 | $-0.0034\pm0.0003$ | $-0.043$ |
| 2 | 0.229 | $-0.0081\pm0.0003$ | $-0.035$ |
| 4 | 0.607 | $-0.0146\pm0.0003$ | $-0.024$ |

A change of order $\sqrt\eta$ would make the last column grow by the factor $5$ when $\eta$ decreases from $0.607$ to $0.024$. Both tests agree with the theorems. A run with $n=40$ gives the same picture.

## 5. Editorial points (none affects validity)

- E1. Lemma 4.2: say that $A$ is at least the constant in $\psi^L_x\le C$, so that nothing is truncated for $L=1$.
- E2. Lemma 4.1: if $u$ vanishes on a whole geodesic $\mathbf c_j$, then $\log^-|u(q_j)|=\infty$ and the claim is empty.
- E3. Step 1 of Section 6: the condition is $n\ge2/\varrho^2$.
- E4. Section 6: say that Theorem 2 is for the lower tail only, and that nothing is claimed about a lower bound for the upper tail.
- E5. Remark 7.3: "for $n\ge\varepsilon^{-C}$" can be made precise: $n\ge\varepsilon^{-5}$, $\varepsilon\le\varepsilon_0$.
- E6. Proposed sheet text: after "for every $p>1$ and for no $p<1$" add that $p=1$ itself is open.
- E7. Sheet: correct the sentence on the variance (point 2(a) above) and replace the heuristic bound $p_*\ge\frac12$ and the guess $p_*=2$.

## 6. Literature and novelty

Read again for this audit: F. Nazarov, M. Sodin (Amer. J. Math. 131 (2009), arXiv:0706.2409), Theorem 1.1, Remark 1.2 and the end of the proof ($c(\varepsilon)\simeq\varepsilon^{15}$; the lower bound $\mathbb P\{N<\kappa n^2\}\ge e^{-C(\kappa)n}$ has no rate as $\kappa\uparrow a$); Y. Rozenshein (IMRN, DOI 10.1093/imrn/rnw226, arXiv:1604.00638), Theorem 1.3: $c(\varepsilon)\gtrsim\varepsilon^{(d+2)^2-1}$, which is $15$ for $d=2$; L. Priya (Ann. IHP Probab. Stat. 62 (2026) 1926–1968, arXiv:2012.10302), Theorems 1.6, 1.9 and 1.10: exponent $16$; Theorem 1.8: $\mathbb P\{N_R\le\kappa\pi R^2\}\ge e^{-C_\kappa R}$, again without a rate in $\kappa$. So before this file nothing better than $15$ was in the literature, this project had $3+\gamma$, and no non-trivial lower bound for the exponent was known.

Searches of 22 December 2026 (02:35–02:52 PT): arXiv (concentration and large deviations of nodal counts; component counts of Gaussian fields; second-order concentration with the Föllmer drift), Crossref, and all works since 2023 that cite the first three papers. Nearest results: critical point holes of Gaussian fields (arXiv:2612.12353: probability $e^{-R^{d-1+o(1)}}$ of no critical point in a ball for random waves; no $\varepsilon$), exponential concentration for zeros of random trigonometric polynomials (arXiv:1912.12051), over- and undercrowding of zeros of stationary processes (Feldheim, Feldheim, Priya). None treats the dependence on $\varepsilon$ for nodal counts. Tools: Föllmer drift and local entropies are classical (Föllmer; Lehec; Carlen–Cordero-Erausquin, Geom. Funct. Anal. 19 (2009) 373–405); second-order concentration for *smooth* functions with vanishing first chaoses is known (Adamczak–Wolff, Probab. Theory Related Fields 162 (2015) 531–586). The bibliographic data of the audited file are correct. New as far as I can tell: Theorems 1, 2, 4 and Proposition 3.4 for discontinuous local functionals averaged over the group.

## 7. Entries of the sheet N087

- "Best known exponent: $p=15$", "local versions", "the rate $n$ is sharp": correct, stay.
- "Heuristic limit … $p_*\ge\frac12$": to be replaced. The strategy with a zonal harmonic costs $e^{-c\sqrt\varepsilon n}$; Theorem 2 gives the cheaper cost $e^{-C\varepsilon n}$ and is proved.
- "The catalog's guess $p_*=2$": refuted ($p_*=1$).
- "Any admissible $p$ gives $\operatorname{Var}N\lesssim n^{4-2/p}$": needs "if the bound is uniform in $n$".
- "Open: the optimal exponent": to be replaced by the open points of Section 8.
- Theorem with $3+6/m$: stays (uniform in $n$; median), as an earlier result.

## 8. Accepted wording for the sheet

> **Theorem A (the optimal exponent is 1).** There are absolute constants $c,C,\varepsilon_0>0$, and for every $\varepsilon\in(0,\varepsilon_0]$ an $n_0(\varepsilon)$, such that for all $n\ge n_0(\varepsilon)$
> $$\mathbb P\Big\{\Big|\frac{N(f_n)}{n^2}-a\Big|>\varepsilon\Big\}\le2\exp\Big(-\frac{c\,\varepsilon}{\log^{5/2}(1/\varepsilon)}\,n\Big),\qquad\mathbb P\Big\{\frac{N(f_n)}{n^2}<a-\varepsilon\Big\}\ge e^{-C\varepsilon n}.$$
> So Theorem 1.1 of Nazarov and Sodin holds with $c(\varepsilon)=c_p\,\varepsilon^p$ for every $p>1$ and for no $p<1$: $p_*=1$.
>
> **Theorem B (change of the law).** If $Q$ is a probability law on the spherical harmonics of degree $n$ whose relative entropy with respect to the law of $f_n$ is at most $\eta(2n+1)$, $0<\eta\le\eta_0$, then $|\mathbb E_QN-\mathbb EN(f_n)|\le C\eta\log^{5/2}(1/\eta)\,n^2$ for $n\ge n_1(\eta)$.
>
> *Open:* whether $c(\varepsilon)=c\varepsilon$ is admissible (removal of the logarithm); a lower bound for the upper tail $\mathbb P\{N(f_n)>(a+\varepsilon)n^2\}$ of the same order; the limit of $-\frac1n\log\mathbb P$. Theorem A says nothing for $n<n_0(\varepsilon)$, so it gives no new bound for the variance.

Status line: "verified (passed hostile audit and blind reconstruction) — solved: the optimal exponent is 1", after the blind reconstruction is positive.
