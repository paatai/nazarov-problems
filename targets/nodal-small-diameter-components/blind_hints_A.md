Curated by Paata Ivanisvili

# Hints for the blind reconstruction, level 2 (statements of intermediate results, without proofs)

Read this file only after the attempt with `blind_statements_A.md` alone. Everything is in the plane; $\rho=2j+\eta$, $\eta>0$ small.

1. **Modes at a critical point.** $u(p+re^{i\theta})=\sum_ka_kJ_k(r)e^{ik\theta}$, $a_{-k}=(-1)^k\overline{a_k}$. Given that $0$ is a critical point of $g$, $a_1=0$, $a_0$ is real standard Gaussian, and $a_k$, $k\ge2$, are independent complex Gaussian with $\mathbb E|a_k|^2=1$. Call this law $\mathsf P$.

2. **Index formula.** At most one nodal component of diameter at most $\rho$ encloses a given point. With $\mathfrak D=\frac1{4\pi}(a_0^2-|a_2|^2)\mathbf 1\{0$ is enclosed by such a component$\}$, $w_k=\cos(\varphi+\frac{k\pi}2)$: $\nu_\rho(T)=\mathbb E_\varphi e^{-T^2w_1^2}\mathsf E\,\mathfrak D\big((a_k+Tw_k)_{k\ne1}\big)$. Consequently $b_\rho=\frac19\lim_{m\to\infty}\mathbb E_\varphi\mathsf E[\mathfrak D\,(X^4-12X^2Y+12Y^2)]$, $X=w_0a_0+\sum_{2\le k\le m}2w_k\operatorname{Re}a_k$, $Y=\frac12w_0^2+\sum_{1\le k\le m}w_k^2$.

3. **Shape and diameter.** Up to events of negligible probability, a component of diameter at most $2j+\eta$ around the critical point $0$ is a graph $r=j+\delta(\theta)$ with small $\delta$. With $d_k=\frac{a_k}{a_0}\frac{J_k(j)}{J_1(j)}$, $\delta_e=\sum_{k\text{ even}}2\operatorname{Re}(d_ke^{ik\theta})$, $\delta_o=\sum_{k\text{ odd}}2\operatorname{Re}(d_ke^{ik\theta})$, $\Lambda_k=J_k'(j)/J_k(j)$, $\delta_o^\Lambda=\sum_{k\text{ odd}}2\operatorname{Re}(\Lambda_kd_ke^{ik\theta})$ and $E_o=\delta_o\delta_o^\Lambda+\frac1{2j}(\delta_o^2+\delta_o'^2)$, the diameter is $2j+2\max_\theta(\delta_e+E_o)$ up to $O(\eta^{1+c})$. If $\delta_e+E_o\le\frac s2$ everywhere, then $|d_k|\le Cs$ for even $k$ and $\sum_{k\text{ odd}}k^2|d_k|^2\le Cs$.

4. **Pinned and free modes.** Let $K\sim\log(1/\eta)/\log\log(1/\eta)$ be the last $k$ with $J_k(j)\ge\eta$. About $\frac K2$ even and $\frac K4$ odd modes are pinned near $0$; one even and at most two odd modes are at the threshold; the others can be removed with a relative error $o(K^2)$ in the fourth-order expression.

5. **Scaling.** Under the law with density proportional to $(a_0^2-|a_2|^2)\mathbf 1\{\max_\theta(\delta_e+E_o)\le\frac\eta2\}$, for the modes in a finite set $\mathcal S$, the variable $a_0^2+2\sum_{k\in\mathcal S}|a_k|^2$ has the $\chi^2$ law with $3+2|\mathcal S|$ degrees of freedom.

6. **Averages over rotations.** For a log-concave, rotation invariant weight on the even modes, the measure of $\{\delta_e+G\le s\}$ does not decrease if the function $G$ is replaced by its mean, and for $\bar G\ge0$ the measure of $\{\delta_e+\mu G\le s\}$ is non-increasing in $\mu\ge0$. Consequently $\sum_{k\text{ odd}}|a_k|^2$ is stochastically smaller than for independent standard modes.

7. **Sign.** With $\mathsf e$ and $\mathsf o$ the numbers of even and odd modes below the threshold ($\mathsf e$ includes $\frac12$ for $k=0$, $\mathsf o$ includes $k=1$), $\mathsf Y=\mathsf e+\mathsf o$, and $Z$ the sum of $|a_k|^2$ over the odd threshold modes, the mean of $X^4-12X^2Y+12Y^2$ is at most the mean of $6(\mathsf o-Z)^2-\frac97(\mathsf Y-Z)^2-\frac98Z^2$ up to $o(K^2)$.
