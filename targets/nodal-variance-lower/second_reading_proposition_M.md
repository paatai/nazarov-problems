Curated by Paata Ivanisvili

# Second reading of Proposition M (`audit_hostile_C.md`, Section 3)

22 December 2026, 01:46–01:47 PT, by the author of `constructor_A3.md`. Proposition M and its proof are due to auditor C. I derived every step again. The upper bound (b) was also proved independently in `blind_reconstruction_C.md`.

## Verdict: VALID

| Part | Statement | Verdict |
|---|---|---|
| (M1), (a) | $\lvert\langle e_i^x,e_{i'}^y\rangle\rvert\le C(1+\lvert i\rvert)(1+\lvert i'\rvert)D^{-1/2}$; $\lvert\kappa_q\rvert\le C_qD^{-q/2}$ for $D=\bar d(x,y)\ge1$ | VALID |
| (b) | $\operatorname{Var}N_\rho(f_n)\le Cn^2\log n$ | VALID |
| (c) | $\operatorname{Var}N_\rho(f_n)/(n^2\log n)\to b_4(\rho)^2$, $b_4(\rho)=\frac83\nu^{(4)}(0)$ | VALID (one sentence should be added, see below) |
| (d) | $\operatorname{Var}N_\rho(R;F)\le CR^2\log R$, and $\operatorname{Var}N_\rho(R;F)/(R^2\log R)\to b_4(\rho)^2/8$ | VALID |

So Theorem C may be stated as $c\,n^2\le\operatorname{Var}N_\rho(f_n)\le C\,n^2\log n$, with the limit in (c). Whether $b_4(\rho)\ne0$ is not proved, for no $\rho$; the simulations of the audit indicate it.

## What I checked

1. *(M1).* With $m=\max(\lvert i\rvert,\lvert i'\rvert,1)$ the three cases $\{m\le c_5\sqrt n,\ D\ge100(m+2)\}$, $\{D<100(m+2)\}$, $\{m>c_5\sqrt n\}$ cover everything. In the third one $D\le\pi\nu_n/2\le4n\le4m^2/c_5^2$, so $1\le2m/(c_5D^{1/2})$. If $\bar d(x,y)=d(x,-y)$, use that the elements of $\mathcal H_n$ are even or odd. $\sum_I\lvert A_I\rvert\prod_l(1+\lvert i_l\rvert)<\infty$ uniformly in $n$ by (7.1), because $\epsilon_M$ decays faster than every power.
2. *(b).* $\int^{Cn}D^{-2}D\,dD=O(\log n)$ for $q=4$; the orders $q\ge5$ are integrable by Lemma 6.1 with $q_1=5$.
3. *(c), Step 1.* $w=(\sin\theta)^{1/2}\lambda_k$ solves $w''+N^2w=(k^2-\frac14)w/\sin^2\theta$. By Duhamel's formula from $\frac\pi2$ and $\lvert w\rvert\le C_kn^{-1/2}$, $\lvert w-w_0\rvert\le\frac{C_k}{N}n^{-1/2}\cot\theta\le C_kn^{-1/2}/r$. Parity about $\frac\pi2$: $\cos(N\theta-\frac{k\pi}2-\frac\pi4)$ up to the sign for $n+k$ even and odd. Normalization: $\int_0^{\pi/2}w_0^2=\frac1{2N}(1+O_k(\frac{\log n}n))$, so the amplitude is $(\frac2{\pi N})^{1/2}(1+O_k(\frac{\log n}n))$. For each $n$ there is one sign for all $r$; it is $+$ for large $n$ by comparison with $J_k$ at a fixed $r$.
4. *(c), Step 2.* On $d(z,x)=1$: $d(z,y)=D-\cos\varphi+O(\frac1D)$; seen from $y$, in the parallel frame, $z$ lies in the direction $\pi+O(\frac1D)$. This gives the factor $(-1)^{k'}$, and $\int e^{-i\cos\varphi}\cos k\varphi\,d\varphi=2\pi(-i)^kJ_k(1)$ gives $\overline{\hat e_i(0)}$; the factor $J_k(1)$ cancels. The result is $(\frac2{\pi\nu_n\sin\theta})^{1/2}\operatorname{Re}[\hat e_i(0)\overline{\hat e_{i'}(0)}e^{-i(N\theta-\pi/4)}]$, as stated. For $i=i'=0$ it is the classical asymptotics of $P_n$. *Numerical check:* for $k,k'\le4$, three distances and $n=400,1600$ the difference between the exact value and the formula, multiplied by $D^{3/2}$, is at most $19.7$, with no growth in $n$.
5. *(c), Step 3.* The product of four factors expands over $\sigma\in\{0,\pi\}^4$, because $2\operatorname{Re}\zeta=\zeta+\bar\zeta$ and $\hat e_i(\pi)=\overline{\hat e_i(0)}$. The six balanced $\sigma$ give $\frac6{24}b_4^2(2\pi\nu_n\sin\theta)^{-2}$, and $8\pi\nu_n^2\cdot2\pi\nu_n^2\int\frac{b_4^2\sin\theta\,d\theta}{16\pi^2\nu_n^2\sin^2\theta}=b_4^2\nu_n^2\log n+O(n^2)$. The other $\sigma$ carry $e^{\pm2iN\theta}$ or $e^{\pm4iN\theta}$, and $\int_{C/n}^{\pi/2}e^{2iN\theta}\frac{d\theta}{\sin\theta}=O(1)$.
   *To be added:* the order of the limits. For fixed $M$ (indices $\le M$) the error terms are $O_M(D^{-3}\log D)$, which is integrable; so the claim holds up to $\epsilon_M'n^2\log n$. Let $n\to\infty$ first, with $A_I^{(n)}\to A_I$ (Section 8 of `constructor_A3.md`), then $M\to\infty$.
6. *The coefficient.* $b_4=64\,[T^4]\nu=\frac{64}{24}\nu^{(4)}(0)$ from Lemma 7.3, Step 1, since $2^4(2!)^2=64$.
7. *(d).* Order 2: $\Psi_2(\theta_1,\theta_1+\pi+\beta)=\alpha_0+2\sum_k\alpha_k\cos k\beta$ is even in $\beta$ and vanishes at $\beta=0$ because $\sum_iA_{(i,i)}=0$; so it is $O(\beta^2)$, and $\operatorname{Var}J_2\mathcal N_R\le C\int\beta^4\min(R^4,R\lvert\beta\rvert^{-3})d\beta\le CR$. Order 4: $\pi R^2\cdot\int^R\frac{b_4^2}{16\pi^2r^2}2\pi r\,dr=\frac{b_4^2}8R^2\log R$. The boundary term $\Delta_R$ is bounded by $CR$.
8. *Plausibility of the lead at the end of Section 3* (not proved, not used): the formula for the limit $\rho\downarrow2j$ also gives the coefficient of $T^2$: $\langle\frac12w_0^2K-\frac12\sigma^2\rangle_\phi=\frac K4-\frac K4=0$ for every $p$. This agrees with $b_2=0$. The average for $T^4$ is $\frac{2p^2-4p+1}{32}K^2$; I get the same.
