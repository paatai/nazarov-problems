Curated by Paata Ivanisvili

# Blind reconstruction A — N223 (slug lattice-lebesgue-general-2), level 1

Input: `blind_statements_A.md` (md5 8afddfc8be82f6aba1dd889fe9c0de26) and the rules `RULES_BLIND2.md`. No other file of the target folder, no sheet, no paper and no git history was opened. **`blind_hints_A.md` was not opened** (level 1, no hints). Task received 07:24 PT, 22 December 2026; this text 07:55–08:40 PT (first version). Own numerics: `code_blind_A/check_models.py`, output `check_models.out`.

## 0. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Lemma E | **VALID** | the proof gives $\ge\frac1\pi\ln\frac76-\frac{13}{L_2}\ge0.048$ |
| Theorem X | **VALID** | for quadrants even $\tau=0.0486$ is admissible |
| Theorem Y(a) | **VALID** | |
| Theorem Y(b) | **VALID** | |
| Corollary Z, disc version | **VALID** | from Y(a) |
| Corollary Z, corner version | **VALID** | from Y(b) |

No correction of the statements is needed. Route in short: (i) an exact formula for one-sided sums (Abel summation) gives Lemma E and the quadrant bound; (ii) Theorem X follows from disjointness of the boxes $D_{a,d}$, a positive convolution kernel (overlap at most 4) and Cauchy–Schwarz; (iii) for Theorem Y one chooses about $\frac14\log_2^2N$ pairs $(a,d)$ (curved case) or $\log_2^2N$ pairs (corner); in the curved case the model edge is the tangent line at a point $\xi$ where $g'(\xi)$ matches $L_2/L_1$, and $\xi$ is chosen in a short interval by **averaging the junk over $\xi$** (this is where the freedom $\frac56\le|\alpha|\frac{L_1}{L_2}\le\frac65$ is used); (iv) Corollary Z: the junk of the cusps is counted with (C1), (C2).

## 1. Notation and two identities

$e(x)=e^{2\pi ix}$, $L_1=2^a$, $L_2=2^d$. Since $\hat\beta\ge0$, $\hat\beta(0)=1$, $\hat\beta(y)\le\min\bigl(1,\frac{64}{\pi^2y^2}\bigr)$, and $\sum_m\hat\beta(m/L)<\infty$, Poisson summation (both sides continuous, Fourier coefficients equal) gives
$$P_L(\phi):=\sum_{m\in\mathbb Z}\hat\beta(m/L)e(m\phi)=L\sum_{j\in\mathbb Z}\beta(L(\phi-j))\ \ge0,\qquad\int_{\mathbb T}P_L=1,\qquad P_L=0\ \text{ for }\|\phi\|\ge\tfrac1{8L}. \tag{1.1}$$
In particular $\sum_m\hat\beta(m/L)=P_L(0)=8L$. With $c_0=8/\pi$ and $\omega_L(m)=\min(1,(c_0L/m)^2)$ we have $w_{a,d}(m)\le\omega_{L_1}(m_1)\omega_{L_2}(m_2)$ and, for $L\ge2^{10}$ and $M\ge c_0L+1$,
$$\sum_{m}\omega_L(m)^2\le7L,\qquad\sum_{|m|\ge M}\omega_L(m)^2\le\frac{2(c_0L)^4}{3(M-1)^3}. \tag{1.2}$$

**Lemma 1 (one-sided sums).** Let $L\ge1$, $n\in\mathbb Z$, $t\in\mathbb R$ with $\|t\|>\frac1{8L}$, and $\theta(s)=t-s/L$. Then
$$\sum_{m\ge n}\hat\beta(m/L)e(mt)=\int\beta(s)\frac{e(n\theta(s))}{1-e(\theta(s))}ds=\tfrac12\hat\beta(n/L)e(nt)+\tfrac i2\int\beta(s)\,e(n\theta(s))\cot(\pi\theta(s))\,ds .$$
*Proof.* The left side converges absolutely, so by Abel's theorem it is $\lim_{r\to1^-}\sum_{m\ge n}\hat\beta(m/L)e(mt)r^{m-n}$. For $r<1$ insert $\hat\beta(m/L)=\int\beta(s)e(-ms/L)ds$ and sum the geometric series: $\int\beta(s)\frac{e(n\theta)}{1-re(\theta)}ds$. For $s\in\operatorname{supp}\beta=[-\frac18,\frac18]$ we have $\|\theta(s)\|\ge\|t\|-\frac1{8L}>0$, so $|1-re(\theta)|$ is bounded below uniformly in $r$ and $s$; dominated convergence gives the first identity. The second one is $\frac1{1-e(\theta)}=\frac12+\frac i2\cot(\pi\theta)$ and $\int\beta(s)e(n(t-s/L))ds=e(nt)\hat\beta(n/L)$. $\square$

Lemma 1 was checked numerically against direct sums (error $\le1.4\cdot10^{-7}$, `check_models.out`).

## 2. Quadrants and matched edges

On $D_{a,d}$ we write $t_1=u_1/L_1$, $t_2=u_2/L_2$ with $\frac12\le|u_i|<1$ (representatives in $(-\frac12,\frac12]$).

**Lemma Q (quadrants).** For $a\ge2$, $g_L(t):=\sum_{m\ge0}\hat\beta(m/L)e(mt)$ satisfies $\int_{S_a}|g_{L_1}|\ge\frac1\pi\ln(2\cos(\pi2^{-a-1}))$. Hence for a quadrant $S$ at $v$ and $a,d\ge14$: $\int_{D_{a,d}}\bigl|\sum_{k\in S}w_{a,d}(k-v)e(k\cdot t)\bigr|dt\ge(0.2206)^2\ge0.0486\ge0.017$.

*Proof.* By Lemma 1 with $n=0$, $g_L(t)=\frac12+\frac i2\int\beta(s)\cot(\pi(t-s/L))ds$, so $|g_L(t)|\ge\frac12|\int\beta(s)\cot(\pi(t-s/L))ds|$. For $t\in[2^{-a-1},2^{-a})$ the points $t-s/L$ lie in $(0,\frac12)$, where $\cot(\pi\cdot)$ is positive and convex; Jensen's inequality for the probability density $\beta$ (mean $0$) gives $\int\beta(s)\cot(\pi(t-s/L))ds\ge\cot(\pi t)$. Since the coefficients are real, $g_L(-t)=\overline{g_L(t)}$. So $\int_{S_a}|g_L|\ge\int_{2^{-a-1}}^{2^{-a}}\cot(\pi t)dt=\frac1\pi\ln\frac{\sin(\pi2^{-a})}{\sin(\pi2^{-a-1})}$. For a quadrant $\{\sigma_i(k_i-v_i)\ge0\}$ the sum factorizes: its modulus is $|g_{L_1}(\sigma_1t_1)||g_{L_2}(\sigma_2t_2)|$, and $D_{a,d}=S_a\times S_d$. For $a\ge14$, $\frac1\pi\ln(2\cos(\pi2^{-15}))>0.22063$. $\square$

**Lemma E — proof.** Let $S=\{k:k_2-v_2\ge y_0+\alpha(k_1-v_1)\}$, $|y_0|\le1$, $\alpha'=\alpha L_1/L_2$, $\frac56\le|\alpha'|\le\frac65$, $a,d\ge14$.

*Reductions.* (i) The complement: $\sum_{k\in\mathbb Z^2}w(k-v)e(k\cdot t)=e(v\cdot t)P_{L_1}(t_1)P_{L_2}(t_2)=0$ on $D_{a,d}$ by (1.1), so the sums over $S$ and over $\mathbb Z^2\setminus S$ have the same modulus there. (ii) $\alpha<0$: the substitution $m_1\to-m_1$, $t_1\to-t_1$ (which preserves $\hat\beta$ and $D_{a,d}$) reduces to $\alpha>0$. (iii) The factor $e(v\cdot t)$ is irrelevant; put $m=k-v$.

So let $\alpha>0$, $G(t)=\sum_{m_2\ge y_0+\alpha m_1}\hat\beta(m_1/L_1)\hat\beta(m_2/L_2)e(m\cdot t)$ (absolutely convergent), and $n(m_1)=\lceil y_0+\alpha m_1\rceil$. Fix $t\in D_{a,d}$ and put $\theta(s)=t_2-s/L_2$; then $\frac3{8L_2}\le|\theta|\le\frac9{8L_2}$ and $\operatorname{sign}\theta=\operatorname{sign}t_2$. Lemma 1 in $m_2$ for each $m_1$ gives $G=A+B$,
$$A=\tfrac12\sum_{m_1}\hat\beta(\tfrac{m_1}{L_1})\hat\beta(\tfrac{n(m_1)}{L_2})e(m_1t_1+n(m_1)t_2),\qquad B=\tfrac i2\int\beta(s)\cot(\pi\theta)\sum_{m_1}\hat\beta(\tfrac{m_1}{L_1})e(m_1t_1+n(m_1)\theta)\,ds .$$
$|A|\le\frac12\cdot8L_1$. Write $n(m_1)\theta=(y_0+\alpha m_1)\theta+r\theta$ with $r\in[0,1)$. Since $|\cot(\pi\theta)|\le\frac1{\pi|\theta|}$ and $|e(x)-1|\le2\pi|x|$, replacing $e(r\theta)$ by $1$ changes $B$ by at most $\frac12\cdot\frac{1}{\pi|\theta|}\cdot8L_1\cdot2\pi|\theta|=8L_1$; then, by (1.1), the sum over $m_1$ becomes $e(y_0\theta)P_{L_1}(t_1+\alpha\theta)$. Replacing $e(y_0\theta)$ by $1$ costs at most $|y_0|\int\beta(s)P_{L_1}(t_1+\alpha\theta(s))ds$, whose integral over $D_{a,d}$ is $\le|S_d|=\frac1{L_2}$. Hence
$$\int_{D_{a,d}}|G|\ge\int_{D_{a,d}}|B_1|-\frac{13}{L_2},\qquad B_1=\tfrac i2\int\beta(s)\cot(\pi\theta)P_{L_1}(t_1+\alpha\theta)ds .$$
In $B_1$ the integrand has the constant sign of $t_2$, so $|B_1|=\frac12\int\beta|\cot(\pi\theta)|P_{L_1}(t_1+\alpha\theta)ds$, and $|\cot(\pi\theta)|\ge\frac{1-10^{-7}}{\pi|\theta|}$ (as $\pi|\theta|<10^{-3}$). Since $|\alpha\theta|\le\frac{1.35}{L_1}$, no periodic copy interferes and $P_{L_1}(t_1+\alpha\theta)=L_1\beta(u_1+\alpha'(u_2-s))$. Changing variables ($dt=du/(L_1L_2)$, $\frac1{|\theta|}=\frac{L_2}{|u_2-s|}$):
$$\int_{D_{a,d}}|B_1|\ge\frac{1-10^{-7}}{2\pi}\,\mathcal I(\alpha'),\qquad\mathcal I(\alpha')=\int\beta(s)\int_{\frac12\le|u_2|<1}\frac1{|u_2-s|}\int_{\frac12\le|u_1|<1}\beta(u_1+\alpha'(u_2-s))\,du_1\,du_2\,ds .$$
For $u_2>0$ keep only $u_1\in[-1,-\frac12]$; there $\int_{-1}^{-1/2}\beta(u_1+c)du_1=1$ if $c=\alpha'(u_2-s)\in[\frac58,\frac78]$. With $c$ as variable,
$$\mathcal I(\alpha')\ge2\int\beta(s)\ln^+\frac{\min(\frac78,\alpha'(1-s))}{\max(\frac58,\alpha'(\frac12-s))}ds$$
(the factor $2$: the part $u_2<0$ is equal to the part $u_2>0$, by $(u,s)\to(-u,-s)$). For $\frac56\le\alpha'\le\frac65$, $|s|\le\frac18$ the ratio is $\ge\frac76$: indeed $\frac78\ge\frac76\cdot\frac58$; $\alpha'(\frac12-s)\le\frac65\cdot\frac58=\frac34=\frac67\cdot\frac78$; $\alpha'(1-s)\ge\frac56\cdot\frac78=\frac76\cdot\frac58$; and $\alpha'(1-s)\ge\frac76\alpha'(\frac12-s)\iff\frac5{12}\ge-\frac s6$. Hence $\mathcal I\ge2\ln\frac76$ and
$$\int_{D_{a,d}}|G|\ge\frac{1-10^{-7}}{\pi}\ln\frac76-\frac{13}{2^{14}}\ge0.04907-0.00080>0.048>0.035 .\qquad\square$$
Numerically (`check_models.out`) the integral is $0.162$ for $\alpha'=\frac56,\frac65$ and $0.194$ for $\alpha'=1$ ($L_1,L_2\in\{32,64,128\}$, $y_0\in\{0,0.7\}$), equal to the limit value $\mathcal I(\alpha')/(2\pi)$; the quadrant value is $0.0492$.

## 3. Theorem X — proof

Let $f(t)=\sum_{k\in R}e(k\cdot t)$. For $(a,d)\in P$ let $F_{a,d}(t)=\sum_{k\in R}w_{a,d}(k-v)e(k\cdot t)$, $v=v_{a,d}$. Then $F_{a,d}=f*\Psi$ with $\Psi(t)=\sum_kw_{a,d}(k-v)e(k\cdot t)=e(v\cdot t)\Phi_{a,d}(t)$, $\Phi_{a,d}=P_{L_1}\otimes P_{L_2}\ge0$ (by (1.1)). Hence $|F_{a,d}|\le|f|*\Phi_{a,d}$ and
$$\sum_{(a,d)\in P}\int_{D_{a,d}}|F_{a,d}|\le\int_{\mathbb T^2}|f(s)|\sum_{(a,d)}(\mathbf 1_{D_{a,d}}*\Phi_{a,d})(s)\,ds\le4\|R\| .$$
For the last step: $\mathbf 1_{D_{a,d}}*\Phi_{a,d}=(\mathbf 1_{S_a}*P_{L_1})\otimes(\mathbf 1_{S_d}*P_{L_2})$; each factor is $\le1$ and vanishes unless $\|s_1\|\in[3\cdot2^{-a-3},9\cdot2^{-a-3}]$ (support of $P_L$, (1.1)); for fixed $s_1$ this holds for at most two values of $a$ (the admissible $2^{-a}$ lie in an interval of ratio $3<4$). The same holds in $s_2$, so the sum is $\le4$.

Let $G_{a,d}=\sum_{k\in S_{a,d}}w_{a,d}(k-v)e(k\cdot t)$. By Parseval and Cauchy–Schwarz, with $|D_{a,d}|=|S_a||S_d|=\frac1{L_1L_2}$,
$$\int_{D_{a,d}}|F_{a,d}-G_{a,d}|\le|D_{a,d}|^{1/2}\Bigl(\sum_{k\in R\triangle S_{a,d}}w_{a,d}(k-v)^2\Bigr)^{1/2}=\delta_{a,d}(R\triangle S_{a,d},v)^{1/2}.$$
So $\int_{D_{a,d}}|F_{a,d}|\ge\bigl[\int_{D_{a,d}}|G_{a,d}|-\delta^{1/2}\bigr]_+\ge[\tau-\delta^{1/2}]_+$ by Lemma Q and Lemma E, and the theorem follows. $\square$

## 4. Theorem Y — proof

Throughout, $R=\mathbb Z^2\cap(NW+z)$; for $k\in\mathbb Z^2$ write $\frac{k-z}N=p_0+(\xi',\eta')$; $T_N=\{k:|\xi'|,|\eta'|\le r_0\}$, $\Omega_N=\{k:\frac{k-z}N\in\Omega\}$. For $k\in T_N$: $k\in R\triangle\Omega_N\iff k\in J_{N,z}$. Hence for any model $S$ at $v$,
$$L_1L_2\,\delta_{a,d}(R\triangle S,v)\le\underbrace{\sum_{k\notin T_N}w(k-v)^2}_{\Sigma_{\rm out}}+\underbrace{\sum_{k\in T_N\cap(\Omega_N\triangle S)}w(k-v)^2}_{\Sigma_{\rm geo}}+\underbrace{\sum_{k\in J_{N,z}}w(k-v)^2}_{\Sigma_J}. \tag{4.1}$$
By Theorem X it suffices to find a set $P_N$ of pairs and models with $\delta\le\delta_{\max}:=10^{-4}$ for every pair and with $\#P_N$ large. $C$ denotes absolute constants.

### 4.1. Case (b), the corner

Let $q=z+Np_0$, $v=(\lceil q_1\rceil,\lceil q_2\rceil)$, $S=\{k:k_1\ge v_1,k_2\ge v_2\}$ (a quadrant at $v$). For integers, $k_i\ge v_i\iff k_i\ge q_i$, so $S\cap T_N=\Omega_N\cap T_N$ and $\Sigma_{\rm geo}=0$. Given $\varepsilon>0$ (fixed below), take $s,L$ from the hypothesis and let
$$P_N=\{(a,d):\ \max(2^{14},L\ln^2N)\le2^a,2^d\le\epsilon_3Ns\},\qquad\#P_N\ge(\log_2N-2\log_2\ln N-C(\epsilon_3,s,L))^2 .$$
*Junk.* Let $\mathcal B_{j_1j_2}=\{k:|k_i-q_i|\le2^{j_i}L_i\}$, $j_i\ge0$, as long as $2^{j_i}L_i\le Ns$; by hypothesis ($\ell_i=2^{j_i}L_i/N\in[\frac{L\ln^2N}N,s]$) $\#(J\cap\mathcal B_{j_1j_2})\le\varepsilon2^{j_1+j_2}L_1L_2$. A point of $\mathcal B_{j_1j_2}$ outside $\mathcal B_{j_1-1,j_2}\cup\mathcal B_{j_1,j_2-1}$ has $|k_i-v_i|\ge2^{j_i-1}L_i-1$ for $j_i\ge1$, hence $w^2\le\prod_i\min(1,(c_0/(2^{j_i-1}-2^{-13}))^4)$. Summing, $\sum_{k\in J,\ |k_i-q_i|\le Ns}w^2\le C\varepsilon L_1L_2$. Points with $|k_i-q_i|>Ns$ for some $i$ (this includes $k\notin T_N$, as $s\le r_0/4$) contribute by (1.2) at most $C L_1L_2\bigl((\frac{L_1}{Ns})^3+(\frac{L_2}{Ns})^3\bigr)\le C\epsilon_3^3L_1L_2$. So $\delta\le C(\varepsilon+\epsilon_3^3)\le10^{-4}$ for suitable $\varepsilon,\epsilon_3$.
*Conclusion.* $\|R\|\ge\frac14(0.017-0.01)\#P_N\ge\frac{0.007}{4\ln^22}\ln^2N\,(1-o(1))=0.00364\ln^2N(1-o(1))\ge10^{-3}\ln^2N$ for $N\ge N_0$. $\square$

### 4.2. Case (a), the curved edge

*Reductions.* $g''$ is continuous and $|g''|\ge\lambda$, so it has a constant sign; by the reflection $(x_1,x_2)\to(x_1,-x_2)$ (which preserves $\|\cdot\|$ and turns the hypothesis into the same hypothesis for $-g$) we may assume $\lambda\le g''\le\Lambda$. The two choices of $\Omega$ (above/below the graph) are treated together: the model is a closed upper half-plane or its complement.

*Parameters.* Fix $\epsilon_2>0$ and $\varepsilon>0$ (chosen at the end, depending on $\lambda,\Lambda,r_0$); take $s,L$ from the hypothesis for $\varepsilon$; fix $s'\le s$ with $1.2s'\le r_0/4$, $\Lambda(1.2s')^2\le r_0/4$, $\lambda s'<1$; fix $d_*\ge\max(20,\log_2L)$. Let $\eta=\frac\lambda{5\Lambda}$ and
$$P_N=\Bigl\{(a,d):\ d\ge d_*,\ j:=a-d\ge1,\ \Lambda N^{-1/2}\le2^{-j}\le\lambda s',\ \frac{\Lambda2^{2a-d}}N\le\epsilon_2\Bigr\}.$$
For fixed $j$ the admissible $d$ form an interval of length $\log_2N-2j-O(1)$, and $j$ runs up to $\frac12\log_2N-O(1)$; hence $\#P_N\ge\frac14\log_2^2N-C'\log_2N$ with $C'$ depending on the parameters.

Fix $(a,d)\in P_N$, $\rho=2^{-j}=L_2/L_1$. Let $\xi_0$ solve $g'(\xi_0)=\rho$; since $\lambda\xi\le g'(\xi)\le\Lambda\xi$, $\xi_0\in[\rho/\Lambda,\rho/\lambda]\subseteq[N^{-1/2},s']$. On $I_0=[\xi_0,(1+\eta)\xi_0]$: $\rho\le g'\le\rho+\Lambda\eta\xi_0\le\frac65\rho$. Note
$$\frac{L_1}{N\xi_0}\le\frac{\Lambda L_1^2}{NL_2}\le\epsilon_2,\qquad\frac{N\xi_0^2}{L_2}\ge\frac{NL_2}{\Lambda^2L_1^2}\ge\frac1{\Lambda\epsilon_2},\qquad\frac{L_1}{Nr_0}\le\epsilon_2 . \tag{4.2}$$
*Models.* For $\xi\in I_0$: $q=z+N(p_0+(\xi,g(\xi)))$, $\alpha=g'(\xi)$, $v=v(\xi)=(\lfloor q_1\rfloor,\lfloor q_2-\alpha(q_1-\lfloor q_1\rfloor)\rfloor)$, $y_0=q_2-v_2-\alpha(q_1-v_1)\in[0,1)$, and $S(\xi)=\{k:k_2-v_2\ge y_0+\alpha(k_1-v_1)\}$ (if $\Omega$ lies above the graph) or its complement. Then $k\in S\iff\eta'\ge\ell_\xi(\xi'):=g(\xi)+g'(\xi)(\xi'-\xi)$, the tangent line; it is a matched edge ($\alpha L_1/L_2\in[1,\frac65]$).

*$\Sigma_{\rm out}$.* As $\xi\le1.2s'$ and $|g(\xi)|\le\frac\Lambda2(1.2s')^2$, $k\notin T_N$ forces $|k_1-v_1|\ge\frac{Nr_0}2$ or $|k_2-v_2|\ge\frac{Nr_0}2$ (large $N$); by (1.2) and (4.2), $\Sigma_{\rm out}\le C\epsilon_2^3L_1L_2$.

*$\Sigma_{\rm geo}$.* By convexity $\ell_\xi\le g\le\ell_\xi+\frac\Lambda2(\xi'-\xi)^2$, so in $T_N$ the set $\Omega_N\triangle S$ is $\{\ell_\xi(\xi')\le\eta'\le g(\xi')\}$ (with one strict inequality). In the column $k_1=v_1+m_1$ it has at most $\frac\Lambda{2N}(|m_1|+1)^2+1$ points. With $w^2\le\omega_{L_1}(m_1)^2$: $\Sigma_{\rm geo}\le\sum_{m_1}\omega_{L_1}(m_1)^2(\frac\Lambda{2N}(|m_1|+1)^2+1)\le C\frac{\Lambda L_1^3}N+7L_1$, i.e. $\Sigma_{\rm geo}/(L_1L_2)\le C\epsilon_2+7\cdot2^{-d_*}$.

*$\Sigma_J$, averaged over $\xi\in I_0$.* For $k\in J$ put $\Delta_k=N(\eta'-g(\xi'))$ (signed vertical distance to the dilated curve). If $v_1(\xi)=n$ and $m=k-v(\xi)$, then (direct computation)
$$m_1=k_1-n,\qquad m_2=\Delta_k+\alpha m_1+\gamma+\vartheta,\qquad0\le\gamma\le\tfrac\Lambda{2N}(|m_1|+1)^2,\ \vartheta\in[0,1). \tag{4.3}$$
For each integer $n$, $\{\xi:v_1(\xi)=n\}$ is an interval of length $\le\frac1N$. Hence $\int_{I_0}w(k-v(\xi))^2d\xi\le\frac1N\sum_n\omega_{L_1}(k_1-n)^2\sup\omega_{L_2}(m_2)^2$. Let $H=\min(\frac{3L_2}{\epsilon_2},\frac{N\xi_0^2}2)$. For $|m_1|\le\frac{|\Delta|}{4\alpha}$ with $|\Delta|\le H$, (4.2)–(4.3) give $\gamma\le\frac{\epsilon_2\Delta^2}{32L_2}(1+o(1))\le\frac{|\Delta|}4$, hence $|m_2|\ge\frac{|\Delta_k|}2-1$; for larger $|m_1|$ we have $|m_1|\ge\frac{|\Delta_k|L_1}{4.8L_2}$.
- *Near junk* ($\xi'\in[\frac{\xi_0}8,8\xi_0]$, $|\Delta_k|\le H$), dyadic classes $|\Delta_k|\le L_2$ ($j=0$) and $2^{j-1}L_2<|\Delta_k|\le2^jL_2$: each point has $\int_{I_0}w^2d\xi\le\frac{CL_1}N2^{-3j}$, and the class has at most $\#\{k\in J:\frac{k-z}N\in B(\xi_0,\frac{2^jL_2}N)\}\le\varepsilon N\xi_02^jL_2$ points (hypothesis with $x=\xi_0\in[N^{-1/2},s]$, $h=2^jL_2/N\in[\frac LN,\xi_0^2]$, because $L_2\ge L$ and $2^jL_2\le2H\le N\xi_0^2$). Sum: $\frac1{\eta\xi_0}\int_{I_0}\Sigma_J^{\rm near}\le\frac{C\varepsilon}\eta L_1L_2$.
- *Far points* ($\xi'\in[\frac{\xi_0}8,8\xi_0]$, $|\Delta_k|>H$; all lattice points, not only junk): uniformly in $\xi$, by (1.2), the weight is $\le CL_1L_2(\frac{L_2}H)^3\le C\max(\epsilon_2,\Lambda\epsilon_2)^3L_1L_2$.
- *Points with $\xi'\notin[\frac{\xi_0}8,8\xi_0]$*: $|m_1|\ge\frac78N\xi_0-1$, weight $\le CL_1L_2(\frac{L_1}{N\xi_0})^3\le C\epsilon_2^3L_1L_2$.

So there is $\xi^*\in I_0$ (measurability: $v(\xi)$ is a Borel function) with $\Sigma_J(\xi^*)\le\frac1{|I_0|}\int_{I_0}\Sigma_J\le C(\frac\varepsilon\eta+\epsilon_2^3+\Lambda^3\epsilon_2^3)L_1L_2$. Take the model $S(\xi^*)$ at $v(\xi^*)$. Altogether $\delta\le C(\epsilon_2+\Lambda^3\epsilon_2^3+\frac{\Lambda\varepsilon}{\lambda})+7\cdot2^{-d_*}\le10^{-4}$ for suitable $\epsilon_2,\varepsilon,d_*$.
*Conclusion.* By Theorem X, $\|R\|\ge\frac14(0.035-0.01)(\frac14\log_2^2N-C'\log_2N)=\frac{0.025}{16\ln^22}\ln^2N-C''\ln N\ge0.0032\ln^2N-C''\ln N\ge10^{-3}\ln^2N$ for $N\ge N_0$. $\square$

*Remark.* Without the averaging over $\xi$ the proof would fail: the hypothesis bounds the junk only in long strips $B(x,h)$ (length $\sim N\xi_0\gg L_1$), so all of it could sit next to one fixed point $v$. The slack $\frac56\le\alpha'\le\frac65$ allows $\gtrsim\eta N\xi_0/L_1$ disjoint positions.

## 5. Corollary Z — proof

### 5.1. Disc version
Apply Y(a) with $p_0=(0,1)$, $r_0=\frac12$ ($Q_0=Q_*$), $g(\xi)=\sqrt{1-\xi^2}-1$ ($g(0)=g'(0)=0$, $1\le|g''|\le(4/3)^{3/2}$), $\Omega=\{\eta<g(\xi)\}=D\cap Q_*$. Then $Q_*\cap(W\triangle\Omega)=Q_*\cap(W_0\triangle D)\subseteq\bigcup_i\overline{C_i}$, and all cusps lie in $Q_*$. Facts: $\overline{C_i}$ projects to $\xi\in[x_i-\varphi(h_i),x_i+\varphi(h_i)]$ ($\varphi$ increasing), its points have $\epsilon_i(\eta-Y_i)\in[0,h_i]$, and $|\sqrt{1-\xi^2}-Y_i|\le0.27\varphi(h_i)$ there; $\varphi(h_i)\le\varphi(|x_i|)\le e^{-4}|x_i|$ by (C2).

Fix $\varepsilon$; we show the count bound with $s$ small and $L$ large. Let $N\ge L$, $N^{-1/2}\le x\le s$, $\frac LN\le h\le x^2$. A cusp meeting $B(x,h)$ has $x_i\in I':=[\frac x9,9x]$. Junk points of $B(x,h)$:
1. in cusps with $h_i<\frac1N$: within vertical distance $2$ of the dilated circle, at most $5$ per column, at most $5(8Nx+1)\le45Nx\le\frac\varepsilon4N^2xh$ if $L\ge180/\varepsilon$;
2. a cusp with $h_i\ge\frac1N$ meets at most $2N\varphi(h_i)+1$ columns and has at most $N\min(h_i,2h)+1\le4N\min(h_i,h)$ points per column in the strip. By (C1) with $I'$, the number of cusps with $h_i\in[2^{-k-1},2^{-k})$ in $I'$ is $\le K(18x2^k+k+2)$, and $h_i\le9x$ by (C2). Hence
 $\sum_i4N\min(h_i,h)\le4KN\bigl[18x(\log_2(Nh)+3)+h(\log_2N+4)^2\bigr]\le\frac\varepsilon4N^2xh$ when $Nh\ge L$ and $Nx\ge N^{1/2}$ are large (i.e. $L$ large), and
 $\sum_i8N^2\varphi(h_i)\min(h_i,h)\le8N^2h\sum_i\varphi(h_i)\le8N^2h\cdot36Kx(\log_2\frac1{18x}+4)e^{-1/(18x)}\le\frac\varepsilon4N^2xh$ for $x\le s$ small (using $\varphi(2^{-k})=2^{-k}e^{-2^k}$).
So $\#\{k\in J_{N,z}:\frac{k-z}N\in B(x,h)\}\le\varepsilon N^2xh$, and Y(a) gives (N) with $10^{-3}$. $\square$

### 5.2. Corner version
Apply Y(b) with $p_0=0$, $r_0=\frac12$, $\Omega=[0,\frac12]^2$; the junk lies in the closures of the cusps (boundary conventions do not matter: a full line of lattice points has at most $2N\ell_2+1$ points in the box, which is $\le\varepsilon N^2\ell_1\ell_2/10$ when $N\ell_1\ge L\ln^2N$, $L$ large). For the box $|\xi'|\le\ell_1$, $|\eta'|\le\ell_2$ and the vertical cusps (the horizontal ones are symmetric): only cusps with $x_i\le1.02\ell_1$ meet it; those with $h_i<\frac1N$ give $\le5(2N\ell_1+1)$ points; the others give, as above,
$\sum_i4N\min(h_i,\ell_2)\le4KN\bigl[2.04\ell_1(\log_2(N\ell_2)+3)+2\ell_2(\log_2N+3)^2\bigr]$ and $\sum_i8N^2\varphi(h_i)\min(h_i,\ell_2)\le CKN^2\ell_2\ell_1\log\frac1{\ell_1}e^{-1/(2.04\ell_1)}$. All are $\le\frac\varepsilon6N^2\ell_1\ell_2$ when $N\ell_i\ge L\ln^2N$ with $L$ large and $\ell_1\le s$ small. (The term $2\ell_2(\log_2N)^2$, i.e. the $\log_2\frac2s$ part of (C1) — cusps accumulating at the corner — is exactly why Y(b) needs $\ell_1\ge\frac{L\ln^2N}N$.) So Y(b) applies. $\square$

## 6. Numerics (evidence only; `code_blind_A/`)
`check_models.py` (output `check_models.out`): Lemma 1 against direct sums; the quadrant integrals ($0.2219$ per factor, product $0.0492$; lower bound $0.0487$); the matched-edge integrals for $(L_1,L_2)=(64,64),(128,32)$, $\alpha'\in\{\frac56,1,\frac65\}$, $y_0\in\{0,0.7\}$: $0.162$–$0.194$, in agreement with the limit $\mathcal I(\alpha')/(2\pi)$ (so the constant $0.035$ of Lemma E is conservative by a factor of about $4.6$).

## 7. Literature
(To be completed after the search; see the final version.)
