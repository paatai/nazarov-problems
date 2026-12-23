Curated by Paata Ivanisvili

# Second reading of the extension to $C^2$ paths (`audit_hostile_F.md`, Section 7)

22 December 2026, 03:07–03:09 PT, by the author of `constructor_A6.md`. The Proposition ("Theorem H holds with $C^2$ paths instead of $C^3$ paths") and its proof are due to auditor F. I compared every step with Sections 3–7 of `constructor_A6.md`.

## Verdict: VALID

| Part | Verdict |
|---|---|
| 1. Section 3, marked points, Lemma 6.1 with $C^2$ in place of $C^3$ | VALID |
| 2. Genericity by Sard's theorem | VALID |
| 3. Lemma 4.1 for $C^2$ functions | VALID |
| Items (3), (4), (8), (15) of the sheet N225 are contained in the Proposition | VALID |
| Consequence for the central limit theorem (McAuley, arXiv:2601.04002, Theorem 2.3) | VALID, hypotheses checked in the source |

## What I checked

1. *Where A6 uses three derivatives.* (i) Lemma 3.1(a),(b) need only $\mathbb E|\nabla^2F|^2<\infty$, and this holds for $C^2$ paths. (ii) In Lemma 3.1(d) the density argument works in $C^2(\{|y|\le1\})$: a functional on $C^2$ that vanishes on the Cameron–Martin functions is a distribution with compact support, as before; the regression functions $b_0,b_i$ are in $C^2$, since $\int|\xi|^4d\mu<\infty$. (iii) If $\|v+|y|^2\|_{C^2}<\frac1{4d}$, then $\frac74I\le-\nabla^2\Phi\le\frac94I$ on $B(p,1)$. (iv) Step 3 of Section 7 uses the expansion of $z(x)$ only through $|w|\le|z(x)|\le C(1+|w|)$ and $g_t(x)=\theta_p+O(\delta|w|^2)$. Both follow from (iii) without third derivatives. The last term of (6.1), $|\nabla\Phi(p+y)-\nabla^2\Phi(p)y|\le C|y|^2$, is not needed.
2. *Sard.* $Y(s)=y_0(s)+T_sg$ with $y_0=(\Phi,\nabla\Phi)\in C^1$; $T_s$ is onto $\mathbb R^{d+1}$, because $T_sT_s^*$ is the covariance matrix of $\delta(g_t,\nabla g_t)(x)$, which is non-degenerate for large $R$. $\Psi^{-1}(0)$ is a $C^1$ manifold of dimension $N$, and Sard's theorem for $C^1$ maps between manifolds of equal dimension is correct. A regular value $\xi$ of the projection is a value for which $0$ is regular for $\Psi(\cdot,\xi)$. A countable cover by compact sets $K$ finishes the argument. This gives isolated events, also on the faces, and hypothesis (iii) in Theorem 6.2 of Azaïs–Wschebor. Events at $t\in\{0,1\}$ and interior events on $\partial D_R$ are excluded by Bulinskaya's lemma, for which $C^1$ paths are enough.
3. *The local model.* With $r_t=u_t-q_t$, $|r_t|\le\omega(|x|)|x|^2+C|t||x|$ and $|\nabla r_t|\le\omega(|x|)|x|+C|t|$. For $v_{t,s}=u_t-s\chi r_t$ the term $|\nabla\chi||r_t|\le\frac C\epsilon(\omega|x|^2+C|t||x|)$ is of the same size on $B_\epsilon$. So a critical zero has $|x|\le C|t|$ and then $|c||t|\le Ct^2$. The isotopy in $s$ is supported in $B_\epsilon$ and needs only $v_{t,s}\in C^2$. For $s=1$ the only event in $B_\epsilon$ is $(0,0)$, with the exact quadratic model near it. Several events at the same time are treated one after the other in disjoint balls. The sign rule for maxima follows from the model.
4. *Central limit theorem.* Let $F$ be normalized with $C^4$ paths and let $\widetilde K(x)=\sup_{|y-x|\le1}|K(y)|$ be integrable. Then the assumptions (Basic) and (CovDecay-Int) of McAuley hold: the spectral measure is absolutely continuous, $K\to0$, and the first two derivatives of $K$ tend to $0$ by interpolation, because higher derivatives are bounded. He counts components that meet the cube and do not meet its boundary; this is the count of Theorem H. So
$$R^{-d/2}\big(N_\star(R)-\mathbb EN_\star(R)\big)\to N(0,\sigma^2)\ \text{ in law},\qquad\sigma^2>0,$$
for every $d\ge2$, every level $\ell$, and for level-set and excursion-set components. In his Theorem 2.7 the hypothesis $\sigma>0$ is automatic for these two counts.

## Remark on the sheets

Theorem H can be stated with $C^2$ paths. Point 4 can be added to N225 as a corollary, with the central limit theorem credited to McAuley; new is only that the limit is never degenerate.
