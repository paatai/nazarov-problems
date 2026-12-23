Curated by Paata Ivanisvili

# Supplement to `constructor_A2.md`: a self-contained proof of the Nash–Moser theorem in the form used in Section 5

22 December 2026, 11:20–11:30 PT. `constructor_A2.md` (md5 4e6fb612d4a3fa2815ff8188c901de4b) is not changed. The theorem is due to Saint Raymond [SR89] in this form (schemes of Moser and Nash; the interpolation argument for $C^\infty$ convergence is Sergeraert's). The proof is written out here so that the report does not depend on the exact wording of the source. Only the dependence of the smallness on the constants matters for us.

**Setting.** $|\cdot|_s$ is the norm of $H^s(\mathbb R)$, $\|\cdot\|_s$ the norm of $H^s(\Omega)$, $\Omega\subset\mathbb R$ a bounded open interval, $s\ge0$. For $\theta\ge1$ let $S_\theta$ be the Fourier multiplier with the function $1_{|\xi|\le\theta}$. Then
$$|S_\theta v|_s\le(2\theta)^{s-t}|v|_t\ (s\ge t),\qquad|v-S_\theta v|_s\le\theta^{s-t}|v|_t\ (s\le t),\qquad|v|_{(1-\lambda)s+\lambda t}\le|v|_s^{1-\lambda}|v|_t^\lambda .\tag{1}$$

**Theorem.** Let $\ell\ge1$ be an integer, $\delta>0$, and let $\Phi:\{v\in H^\infty(\mathbb R):|v|_{3\ell}<\delta\}\to H^\infty(\Omega)$ be such that along segments in its domain $\Phi$ is twice continuously differentiable with values in $H^{2\ell}(\Omega)$. Suppose that for all $v$ in the domain and all $h,h'\in H^\infty(\mathbb R)$
$$\|\Phi(v)\|_s\le C_s(1+|v|_{s+\ell})\ (s\ge\ell),\quad\|\Phi'(v)h\|_{2\ell}\le C|h|_{3\ell},\quad\|\Phi''(v)(h,h')\|_{2\ell}\le C|h|_{3\ell}|h'|_{3\ell},\tag{2}$$
and that there is a map $\psi(v):H^\infty(\Omega)\to H^\infty(\mathbb R)$ with $\Phi'(v)\psi(v)f=f$ and
$$|\psi(v)f|_s\le C_s\big(\|f\|_{s+\ell}+|v|_{s+\ell}\|f\|_{2\ell}\big)\quad(s\ge\ell).\tag{3}$$
There is a number $\eta>0$, which depends only on $\ell,\delta,C$ and on $C_s$ for $s\le T$, where $T=T(\ell)$, such that $\|\Phi(0)\|_{2\ell}\le\eta$ implies the existence of $v\in H^\infty(\mathbb R)$ with $\Phi(v)=0$ and $|v|_{3\ell}\le\frac\delta2$.

*Proof.* Let $N=8\ell+4$ and let $T$ be so large that $T\ge N+5\ell+6$ and $\frac{2\ell}{T-3\ell}\le\frac1{N+4}$. In this proof $c$ denotes constants that depend only on $\ell,\delta,C$ and $C_s$, $s\le T$. Let $\theta_0\ge2$, $\theta_{k+1}=\theta_k^{5/4}$, $v_0=0$ and
$$h_k=-\psi(v_k)\Phi(v_k),\qquad v_{k+1}=v_k+S_{\theta_k}h_k .$$
*Claim.* If $\theta_0$ is larger than some $c$ and $\|\Phi(0)\|_{2\ell}\le\theta_0^{-4}$, then for all $k\ge0$
$$\text{(a)}\ |v_k|_{3\ell}\le\tfrac\delta2,\qquad\text{(b)}\ 1+|v_k|_T\le\theta_k^N,\qquad\text{(c)}\ \|\Phi(v_k)\|_{2\ell}\le\theta_k^{-4}.$$
For $k=0$ this is clear. Suppose it holds for $0,\dots,k$.

*High norms.* By (3), (2) and (a), for $\ell\le s$,
$$|h_k|_s\le C_s\big(\|\Phi(v_k)\|_{s+\ell}+|v_k|_{s+\ell}\|\Phi(v_k)\|_{2\ell}\big)\le C_s'(1+|v_k|_{s+2\ell}).\tag{4}$$
With $s=T-2\ell$ and (1): $1+|v_{k+1}|_T\le1+|v_k|_T+(2\theta_k)^{2\ell}|h_k|_{T-2\ell}\le c\,\theta_k^{2\ell}\theta_k^N\le\theta_k^{\frac54N}=\theta_{k+1}^N$, because $\frac N4=2\ell+1$ and $\theta_0\ge c$. This is (b) for $k+1$. Also $|h_k|_{T-2\ell}\le c\,\theta_k^N$.

*Low norms.* By (3) with $s=\ell$ and (a), (c): $|h_k|_\ell\le c\,\theta_k^{-4}$. Interpolate $3\ell$ between $\ell$ and $T-2\ell$, with $\lambda=\frac{2\ell}{T-3\ell}$, $\lambda(N+4)\le1$:
$$|h_k|_{3\ell}\le c\,\theta_k^{-4(1-\lambda)+N\lambda}\le c\,\theta_k^{-3}.\tag{5}$$
So $|v_{k+1}|_{3\ell}\le\sum_{j\le k}|h_j|_{3\ell}\le c\sum_j\theta_j^{-3}\le c\,\theta_0^{-3}\le\frac\delta2$ if $\theta_0\ge c$; this is (a) for $k+1$, and the segment from $v_k$ to $v_{k+1}$ is in the domain.

*The error.* Since $\Phi(v_k)+\Phi'(v_k)h_k=0$,
$$\Phi(v_{k+1})=-\Phi'(v_k)(h_k-S_{\theta_k}h_k)+\int_0^1(1-\tau)\Phi''(v_k+\tau S_{\theta_k}h_k)(S_{\theta_k}h_k,S_{\theta_k}h_k)\,d\tau .$$
By (2), (1), (5) and $|h_k|_{T-2\ell}\le c\,\theta_k^N$,
$$\|\Phi(v_{k+1})\|_{2\ell}\le c\,\theta_k^{3\ell-(T-2\ell)+N}+c\,\theta_k^{-6}\le c\,\theta_k^{-6}\le\theta_k^{-5}=\theta_{k+1}^{-4}.$$
This is (c), and the claim is proved. Fix such a number $\theta_0=\theta_0(\ell,\delta,C,(C_s)_{s\le T})$ and put $\eta=\theta_0^{-4}$.

*Convergence in $H^\infty$.* Let $s\ge T$. As above, (4) gives $1+|v_{k+1}|_{s}\le c_s\theta_k^{2\ell}(1+|v_k|_{s})$ with a constant $c_s$; so the numbers $(1+|v_k|_s)\theta_k^{-N}$ do not increase as soon as $c_s\theta_k^{-1}\le1$, and $1+|v_k|_s\le c_s'\theta_k^N$ for all $k$. By (4) $|h_k|_{s-2\ell}\le c_s''\theta_k^N$ for every $s$. Interpolating with $|h_k|_\ell\le c\,\theta_k^{-4}$ we get $|h_k|_s\le c_s'''\theta_k^{-3}$ for every $s$. So $v_k$ converges in every $H^s(\mathbb R)$ to a function $v\in H^\infty(\mathbb R)$, $|v|_{3\ell}\le\frac\delta2$, and
$\|\Phi(v)\|_{2\ell}\le\|\Phi(v_k)\|_{2\ell}+C|v-v_k|_{3\ell}\to0$. $\square$

**Use in Section 5 of `constructor_A2.md`.** $\Phi=\Phi_\varepsilon$, $0<\varepsilon<\varepsilon_1$. The constants in (2), (3) do not depend on $\varepsilon$, so $\eta$ does not depend on $\varepsilon$, and $\|\Phi_\varepsilon(0)\|_{2\ell}\to0$ as $\varepsilon\to0$. The differentiability of $\Phi_\varepsilon$ is contained in the smoothness of $\Psi$.

[SR89] X. Saint Raymond, *A simple Nash–Moser implicit function theorem*, Enseign. Math. (2) 35 (1989), 217–226.
