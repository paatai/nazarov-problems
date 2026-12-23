Curated by Paata Ivanisvili

# Can the logarithm in the concentration estimate of N087 (and N225) be removed? A note, no theorem on the question

Constructor A, Tuesday 22 December 2026, 04:52–05:07 PT.

**Question.** `targets/nodal-concentration-exponent` ([E]) proves $\mathbb P\{|N(f_n)/n^2-a|>\varepsilon\}\le2\exp(-c\varepsilon n/\log^{5/2}(1/\varepsilon))$ and, for the lower tail, the lower bound $\exp(-C\varepsilon n)$. Is the upper bound true without the logarithm? The same question arises for the random plane wave ([PW], `targets/plane-wave-concentration-exponent`).
**Result of this note.** One factor $\log^{1/2}$ comes from the proof only and can be removed by one line (Section 1, proved). A second reduction, to one logarithm, looks routine with the verified power saving for large components (Section 2, sketch, not claimed). The last logarithm needs a new estimate (Section 3); I could not prove it. **So the question stays open.**

## 1. The factor from the time integral [proved]

**Proposition 1.** In [E, Prop. 3.4] and in [PW, Prop. 3.4] the last term $M\,d\,\eta\sqrt{\ell_0}$ can be replaced by $M\,d\,\eta$:
$$|\mathbb E_Q\bar G-\mathbb E_P\bar G|\le C\Big(\sqrt\eta\,|\varpi|+M\sqrt{\eta D\tau_3\ell_0}+M\,d\,\eta\Big)\qquad\text{(in the plane with the additional term }\sqrt\eta K^3M/D).$$

*Proof.* Notation of [E, proof of Prop. 3.4]: $e_t=\mathbb E|u_t|^2$, $\int_0^1e_tdt\le2\eta D$, $\sigma_t=1-t+s_0$, $y_1=\mathbb E|\nabla M_t(X_t)|^2$, $y_2=\mathbb E\|\nabla^2M_t(X_t)\|_{HS}^2$. By [E, (3.4), (3.5)] and the comparison lemma there,
$$\sqrt{y_2(t)}\le\Big(y_2(0)+\int_0^t\frac{6M^2\tau_3}{\sigma_s^3}ds\Big)^{1/2}+\int_0^t\beta_2,\qquad\sqrt{y_1(t)}\le\Big(\int_0^ty_2\Big)^{1/2}+\int_0^t\beta_1,$$
$$\beta_1(s)\le\frac{\sqrt2Md}{D\,\sigma_s}\,e_s^{1/2},\qquad\beta_2(s)\le\frac{\sqrt6Md}{D\,\sigma_s^{3/2}}\,e_s^{1/2}.$$
By Minkowski's inequality $\big(\int_0^t(\int_0^r\beta_2)^2dr\big)^{1/2}\le\int_0^t\beta_2(s)(t-s)^{1/2}ds\le\frac{\sqrt6Md}D\int_0^t\sigma_s^{-1}e_s^{1/2}ds$. So the part of $\sqrt{y_1(t)}$ that comes from $\beta_1$ and $\beta_2$ is at most $\frac{CMd}D\int_0^t\sigma_s^{-1}e_s^{1/2}ds$, and its contribution to $\int_0^1\sqrt{y_1(t)}\,e_t^{1/2}dt$ is at most
$$\frac{CMd}D\int_0^1e_s^{1/2}\Big(\frac1{1-s}\int_s^1e_t^{1/2}dt\Big)ds\le\frac{2CMd}D\int_0^1e_tdt\le4CMd\,\eta$$
by the Cauchy–Schwarz inequality and Hardy's inequality $\big\|\frac1{1-s}\int_s^1h\big\|_{L^2(0,1)}\le2\|h\|_{L^2(0,1)}$. The other parts are estimated as in [E]: they give $\sqrt{\eta D\,y_2(0)}$ and $M\sqrt{\eta D\tau_3\ell_0}$. $\square$

(In [E] the integral over $s$ was estimated by the Cauchy–Schwarz inequality for each fixed $t$; this loses $\int\sigma_t^{-1}dt$.)

**Consequence.** The factor $\sqrt\ell$ in [E, Prop. 5.1] disappears, and [E, Theorems 1 and 4], [PW, Theorems 1 and 4] hold with $\log^2$ in place of $\log^{5/2}$. The rest of the proofs is unchanged.

## 2. The sum over the scales [sketch, not claimed]

With Proposition 1 the components of diameter about $L$ contribute $C(\ell+\ell^2/L)\eta$, $\ell=\log\frac1\eta$, and the sum over $L\le\frac1\eta$ gives $\ell^2\eta$. The bound $\psi^L\le C\ell/L$ used there is far from typical. Let $L\nu_L(x)$ be the number of components of diameter about $L$ near $x$. By `targets/nodal-large-components` (verified, Theorem 2) $\mathbb E\nu_r\le Cr^{-c}$. A component of diameter $L$ contains $cL/r$ non-overlapping arcs of span $r$, so $\nu_L(x)$ is at most $C$ times the average of the analogous quantity at scale $r$ over $B(x,4L)$. With the local entropy inequality in this disc this gives $\mathbb P\{\nu_L\ge\lambda\}\le\exp(-c\lambda^CL)$ for $\lambda\ge CL^{-c}$. So one can truncate $\psi^L$ at $L^{-1-c'}$; the truncated part contributes $L^{-1-c'}(L+\ell)\eta$, and the rest is a rare event of cost about $L^{1-c''}$. The sum over $L$ should then be $C\ell\,\eta$, that is, one logarithm. It comes from bounded $L$ and the number $d\approx L+\ell$ of modes that are kept.

## 3. The last logarithm: what is missing

*Why there is a logarithm.* Fix $L$, say $L=1$. The number of small components near $x$ changes only if $f$ has a nearly singular zero near $x$. If only the modes of order at most $K$ at $x$ are kept, the error is not small on the set where $|f|+|\nabla f|\le e^{-cK\log K}$ somewhere near $x$. To make this set smaller than $\eta$ one needs $K\ge c\ell/\log\ell$. Proposition 1 then charges $d\approx K$ for each unit of relative entropy, although at a nearly singular zero $z$ only one direction in the space of harmonics matters, the evaluation at $z$.

*The missing estimate.* Let $S_\delta(h)$ be the set of all $x$ such that $|h|+|\nabla h|\le\delta$ somewhere in $B(x,1)$; under $P$ its density is of order $\delta$. For the drift $u_t$ in $X_t=B_t+\int_0^tu$ one needs, with $\delta^2=1-t$ and $\Pi_x$ the projection to boundedly many modes at $x$,
$$\mathbb E\int_0^1\operatorname{avg}_x\mathbf 1\{x\in S_{\sqrt{1-t}}(X_t)\}\,\omega(1-t)\,|\Pi_xu_t|^2\,dt\ \le\ \frac CD\,\mathbb E\int_0^1|u_t|^2dt\tag{Q}$$
with a weight $\omega$ that grows like $\log\frac1{1-t}$, up to points $x$ of total density $O(\eta)$. In words: the energy of the drift must not sit on the sparse set of nearly singular zeros. The averaging inequality [E, (3.1)] gives (Q) only with $\omega=1$. The dangerous case is a drift that acts at the times with $1-t\approx\eta^2$, only near the set $S_\eta(X_t)$ of density $\eta$.

*Why it is plausible.* A harmonic $u$ of degree $n$ has $2n+1$ parameters, and its energy spreads along geodesic tubes of width at least $\sqrt n$; so it cannot follow a set that is irregular at the scale of the wavelength. For $S_\delta(B_t)$, that is, without the drift, (Q) follows from the concentration of the matrices $\operatorname{avg}_x\mathbf 1_{S_\delta(B_t)}(x)\Pi_x^*\Pi_x$ (not written out here).
*Why it is not soft.* $X_t$ is not $B_t$, and $Q$ can make about $\eta\sqrt n$ tubes atypical at the available cost. For general sets in place of $S_\delta$ an inequality of the form $\int|u|^2w\le C\|u\|^2\sup_{\text{tubes}}w$ would be enough; this is the Mizohata–Takeuchi conjecture, which is false by a logarithm (H. Cairo, arXiv:2502.06137). So a proof has to use that $S_\delta(X_t)$ is a random set, separately on typical tubes (gain from the density) and on atypical ones (few of them).

**Not useful.** Pointwise bounds in place of (Q): for one fixed $x$ the inequality behind Proposition 1 is false without averaging. For the indicator of a half-line in dimension one, a constant drift of energy $\sigma$ followed by a drift of energy $\theta^2\sqrt\sigma$ near the jump during the last time $\sigma$ changes the second-order term by about $\theta\sqrt\sigma$; with $\theta=\sigma^{1/4}$ this is $\sigma^{3/4}$ for the total energy $2\sigma$.
