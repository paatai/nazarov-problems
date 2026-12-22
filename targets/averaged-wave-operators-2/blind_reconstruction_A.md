Curated by Paata Ivanisvili

# Blind reconstruction A — N013, averaged wave operators, second pass (level 1)

Statements: `blind_statements_A.md` (md5 43b54925a93659477fff2905a0d70b62) and `blind_statements_B3.md` (md5 43b366afd8724821dbfd797421cc5109). Tuesday 22 December 2026. No other file of the target folder was opened; no hints.

*Conventions.* $U$ is the multiplication by $e^{ix}$. For a bounded operator $X$ and $m(t)=\sum_k\hat m(k)e^{ikt}$ with $\sum|\hat m(k)|<\infty$ let $T_m(X)=\sum_k\hat m(k)U^kXU^{-k}$; so $\|T_m(X)\|\le\|m\|_A\|X\|$, $\|m\|_A=\sum|\hat m(k)|$, and if $X$ has a kernel $K(x,y)$ (always with respect to $\mu$), then $T_m(X)$ has the kernel $m(x-y)K(x,y)$. $T_m$ is weakly continuous on bounded sets. Put
$$\theta_N(t)=\frac1N\sum_{n=1}^N\sin nt=\frac{\cos\frac t2-\cos(N+\frac12)t}{2N\sin\frac t2},\qquad D_N(X)=T_{2i\theta_N}(X),\qquad s(t)=\frac1{2\sin(t/2)} .$$
If $K(x,y)=e^{-i(x+y)/2}M(x,y)/(e^{ix}-e^{iy})$..., we shall always write kernels in the form $K(x,y)=\mathsf N(x,y)\,s(x-y)$; since $e^{ix}-e^{iy}=e^{i(x+y)/2}\,i/s(x-y)$, the kernel of $XU-UX$ is $-i\,e^{ix/2}\mathsf N(x,y)e^{iy/2}$, so $\operatorname{rank}(XU-UX)$ is the rank of $\mathsf N$. $C,c>0$ are absolute constants unless said otherwise.
