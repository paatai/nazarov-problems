Curated by Paata Ivanisvili

# Hostile audit A of the addendum `constructor_A2.md` (Theorem S, Corollaries S1 and S2)

Audited file: `constructor_A2.md`, md5 `c7aa0fd1e00d33cff2331ecab8c07106`. Audit: 22 December 2026, 01:40–03:20 PT; the verdicts are those of the version of 02:49 PT, later changes concern only the optional §5a and wording. At 03:10 PT the recorder appended errata to the addendum (md5 now `d4b5c6be292c902ff8e4a7618628f2b0`, text above them unchanged); they agree with this report. No `blind_*` file of this target was opened before the verdicts were on file. Notation: \(n\ge3\), \(p_0=\frac n{n-2}\), \(\Gamma\) the fundamental solution, \(N=\Gamma*\mathbf 1_\Omega\).

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Step 1: \(|\nabla N|^2\le\frac{n-2}nN\) | **VALID** | **KNOWN**: V. G. Tkachev (2005, 2018), with the same sharp constant; credit required |
| Theorem S: \(t^{p_0}|\{f>t\}|\) is non-increasing for \(f\ge0\) superharmonic on \(\mathbb R^n\) | **VALID** | new as far as I can tell |
| Corollary S1: \(\int_{\partial\Omega}\frac{dS}{|\partial_\nu u|}\ge\frac n{n-2}|\Omega|\) | **VALID** | new as far as I can tell |
| Corollary S2: the same for fixed points of \(M_0^K\), every \(K\) | **VALID** | new as far as I can tell |

**Required fix: one, a credit (§3.1).** No mathematical gap. §5 of the addendum is marked there as heuristics; I agree with it as heuristics and it is not audited as a proof. An optional addition for this section (a version of Theorem S with an error term) is in §5a.

## 2. Line-by-line check

**Step 1.** \(\nabla N(0)=\frac1{|S^{n-1}|}\int_\Omega\frac y{|y|^n}dy\), \(N(0)=\frac1{(n-2)|S^{n-1}|}\int_\Omega\frac{dy}{|y|^{n-2}}\). The integrand is positive iff \(|y|^2<\frac{n-2}\kappa\,e\cdot y\): a ball of radius \(\rho=\frac{n-2}{2\kappa}\) with \(0\) on its boundary. For it \(|\nabla N|=\frac\rho n\), \(N=\frac{\rho^2}{n(n-2)}\) at \(0\), and the value is \(\frac\rho n-\frac\rho{2n}=\frac\rho{2n}=\frac{n-2}{4n\kappa}\). Minimizing \(\kappa N+\frac{n-2}{4n\kappa}\) gives \(\sqrt{(n-2)N/n}\) (if \(N(0)=0\), then \(|\Omega|=0\)). Only measurability and boundedness of \(\Omega\) are used; \(N\in C^1\) because \(\mathbf 1_\Omega\in L^\infty\) has compact support. Correct.
*Independent proof (mine).* Let \(\ell(\omega)=|\{\rho>0:\rho\omega\in\Omega\}|\). In polar coordinates \(\nabla N(0)=\frac1{|S^{n-1}|}\int\omega\,\ell(\omega)\,d\omega\), and \(N(0)=\frac1{(n-2)|S^{n-1}|}\int\!\int_{\rho\omega\in\Omega}\rho\,d\rho\,d\omega\ge\frac1{2(n-2)|S^{n-1}|}\int\ell^2d\omega\). As \(\int(e\cdot\omega)_+^2d\omega=\frac{|S^{n-1}|}{2n}\), the Cauchy–Schwarz inequality gives \(e\cdot\nabla N(0)\le\sqrt{(n-2)N(0)/n}\). Equality forces \(\Omega=\{|y|^2<c\,e\cdot y\}\) up to a null set. This is shorter than the text and could replace it.

**Step 2.**
- For a regular value \(t\) the set \(\Omega=\{g>t\}\) is bounded (\(g\to0\)), its boundary is \(\{g=t\}\) and smooth. \(D\) has no bounded component (minimum principle), but this is not needed.
- *Green's identity.* The outer normal of \(D\) on \(\partial\Omega\) is \(-\nu\), so \(\int_D(N\Delta g-g\Delta N)=-\int_{\partial\Omega}(N\partial_\nu g-g\,\partial_\nu N)+O(R^{2-n})\). With \(\Delta N=0\) in \(D\), \(g=t\) on \(\partial\Omega\): \(-\int N\partial_\nu g=\int_DN\Delta g-t\int\partial_\nu N\). \(N\in C^1(\mathbb R^n)\), so \(\partial_\nu N\) is the same from both sides, and \(-\int_{\partial\Omega}\partial_\nu N=-\int_\Omega\Delta N=|\Omega|\). As \(\Delta g=-\varrho\le0\), the last term \(-\int_DN\varrho\) has the right sign. The term at infinity is \(O(R^{2-n}R^{1-n}R^{n-1})\to0\) for \(n\ge3\). Correct.
- *Cauchy–Schwarz* with \(N^{1/2}=(N|\nabla g|)^{1/2}|\nabla g|^{-1/2}\); \(|\nabla g|\) is bounded below on the compact regular level set, so all integrals are finite. (2.1) follows. Correct.
- *Coarea with critical values:* \(V(s)-V(t)=|\{s<g\le t\}|\ge|\{s<g\le t,\nabla g\ne0\}|=\int_s^t\int_{\{g=\tau\}}|\nabla g|^{-1}dS\,d\tau\) (a.e. \(\tau\) is regular by Sard). Critical sets of positive measure only help. Correct.
- *Gronwall:* \((t/s)^{p_0}=1+p_0\int_s^t(t/\tau)^{p_0}\frac{d\tau}\tau\) gives \(Z\ge p_0Y\) with \(Y(s)=\int_s^tZ\frac{d\tau}\tau\), \(Z\) bounded on \([s,t]\), \(Y\) Lipschitz, \((s^{p_0}Y)'=s^{p_0-1}(p_0Y-Z)\le0\), \(Y(t)=0\); so \(Y\ge0\), \(Z\ge0\). Correct; \(V\) need not be continuous.

**Step 3.** \(\Gamma*\mu\not\equiv\infty\) makes \(\mu\) locally finite, so \(\mu|_{B(0,j)}*\phi_j\in C_c^\infty\). \(g_j\le g\) by the mean value inequality; \(g_j\to g\) (even everywhere, because radial means of a superharmonic function increase to its value). As \(g_j\le g\), \(\mathbf 1_{\{g_j>t\}}\to\mathbf 1_{\{g>t\}}\) at every point where \(g_j\to g\), *also on the set \(\{g=t\}\)*, where all terms are \(0\). So level sets of positive measure do no harm. Fatou and the inclusion give \(|\{g_j>t\}|\to|\{g>t\}|\), also if the limit is \(\infty\). Correct.

**Step 4.** The greatest harmonic minorant of \(f\ge0\) is \(\ge0\), hence a constant \(b\) (Liouville). \(\frac{t-b}{s-b}\ge\frac ts\) for \(b<s<t\). If \(\mu\ne0\), then \(f>b\) everywhere, so \(|\{f>s\}|=\infty\) for \(s\le b\). Correct.

**S1.** The proof applies to \(u\) with \(t=1\): \(u\) is harmonic in \(D\) and \(C^1\) up to \(\partial\Omega\). If \(\mathbb R^n\setminus\overline\Omega\) has a bounded component, then \(\partial_\nu u=0\) on its boundary and the left side is \(+\infty\); otherwise \(|\partial_\nu u|>0\) by Hopf's lemma. Equality for balls: recomputed. *Addition:* equality holds only for balls, because equality in Step 1 at one boundary point already forces \(\Omega\) to be a ball.

**S2.** \(A_rf\le f\) a.e. for each \(r\); \(A_r\) commutes with mollification; the first order term vanishes by symmetry; \(a=|K|^{-1}\int_Kyy^{\mathsf T}dy\) is positive definite; \(\Delta(f_\epsilon\circ a^{1/2})=(\sum a_{ij}\partial_{ij}f_\epsilon)\circ a^{1/2}\le0\). Only \(f\in L^1_{\rm loc}\) is used. The superharmonic representative is \(\ge0\) everywhere because it is the limit of its means. Correct.

**§4.** Items 1 and 2 recomputed: correct (for the ellipsoid \(\int dS/|\partial_\nu u|=\frac12|E|\bigl(\sum a_i^{-2}\bigr)\prod a_i\int_0^\infty\prod(a_i^2+s)^{-1/2}ds\)). Item 3: the code was rerun, same numbers.

## 3. Fixes

1. **Required (credit in Step 1).** Add: "This inequality is due to V. G. Tkachev: Corollary 2.2 of *Subharmonicity of higher dimensional exponential transforms* (Oper. Theory Adv. Appl. 156, 2005, 257–277; arXiv:0902.2742) contains it for points outside the support, in a stronger form; see also the inequality after (5) in *Sharp pointwise gradient estimates for Riesz potentials with a bounded density* (Anal. Math. Phys. 8 (2018), 711–730; arXiv:1803.11376). For points of the support remove a small ball around the point and let its radius tend to \(0\)." (With \(d_\omega x=dx/|B|\) his \(U_\rho\) is \(nN\), so \(|\nabla U_\rho|^2<(n-2)U_\rho\) is exactly Step 1.) The verdict line of §4 should say that Step 1 is known.
2. *Optional.* Step 4 proves more: with \(b=\inf f\), \(t\mapsto(t-b)^{p_0}|\{f>t\}|\) is non-increasing on \((b,\infty)\).
3. *Optional.* An equivalent form that readers will find easier to compare: \(r^{n-2}f^*(r)\) is non-decreasing in \(r\), where \(f^*\) is the symmetric decreasing rearrangement. (For the spherical means of \(f\) this is classical.) For the equilibrium potential \(u\) of \(\Omega\): \(u^*\ge u_{\Omega^*}\), where \(\Omega^*\) is the ball with \(|\Omega^*|=|\Omega|\).
4. *Optional.* The limit \(s\to0\) gives the isocapacitary inequality without symmetrization.

## 4. Literature

*Question of the task: is Theorem S known?* I did not find it, nor S1 or S2.
- **The usual symmetrization does not give it.** For \(f=\Gamma*\mu\), coarea, Cauchy–Schwarz and the isoperimetric inequality give \(-V'\ge\mathrm{Per}(\{f>t\}^*)^2/\mu(\{f>t\})\). To deduce \(-tV'\ge p_0V\) one would need \(\mu(\{f>t\})\le t\,\mathrm{cap}(\{f>t\}^*)\), the reverse of the isocapacitary inequality. Talenti's theorem bounds \(f^*\) from above, Theorem S bounds it from below. A shortcut through \(|\partial\Omega|^2\ge\frac n{n-2}\mathrm{cap}(\Omega)|\Omega|\) is impossible too: this fails for two distant balls of different radii (\(0.894<1\) for radii \(1\) and \(0.2\), \(n=3\)).
- **Planar analogue, known:** Z. Błocki and W. Zwonek, *Estimates for the Bergman kernel and the multidimensional Suita conjecture*, New York J. Math. 21 (2015), 151–161, Theorem 3: \(e^{-2t}|\{G<t\}|\) is non-decreasing for the Green function of a planar domain. There the isoperimetric inequality is enough, because the flux and the area scale in the same way. They conjecture the version for the pluricomplex Green function in \(\mathbb C^n\) and show that it is equivalent to a lower bound for \(\int_{\partial\Omega}d\sigma/|\nabla G|\), the analogue of S1. This paper should be cited.
- Agostiniani–Mazzieri (arXiv:1606.02489) and their \(p\)-versions (Fogagnolo–Mazzieri–Pinamonti): exponents \(\beta\ge\frac{n-2}{n-1}\); \(\beta=-2\) is not covered, as the addendum says. Borghini–Mascellani–Mazzieri (arXiv:1705.09940): sphere theorems and the capacity–volume inequality, not S1. Oronzio (arXiv:2504.04093): volume comparison \(|\{4\pi G\ge\frac1t\}|\ge\frac{4\pi}3t^3\) for the Green function with one pole on 3-manifolds of non-negative scalar curvature; an equality in \(\mathbb R^3\). Błocki, Math. Z. 308 (2024): counterexamples to Talenti's estimate for Monge–Ampère equations; not Theorem S.
- *Fixed points:* Korry; Martín–Soria; Zbarsky (no fixed points in \(L^p\), \(p\le\frac n{n-2}\), for every \(K\)). S2 is a quantitative form of this.
- Searches of 22 December 2026: arXiv abstracts (20 queries: superharmonic, capacitary or equilibrium potential, level sets, volume, rearrangement, hitting probability, Heintze–Karcher, isocapacitary, Newtonian potential), Crossref (7 queries), web.

**Novelty verdict:** Step 1 KNOWN. Theorem S, S1, S2: NEW AS FAR AS I CAN TELL; the proof is short and a specialist in potential theory may know the statement.

## 5. Numerics (`code_audit_A/theorem_S.py`, `theorem_S.txt`)

1. Step 1, \(n=3,4,5\), 150 random unions of balls each: the largest value of \(|\nabla N|^2/(\frac{n-2}nN)\) is \(1.02\)–\(1.03\), at balls that touch the point (exact value \(1\); the excess is the discretization), the median \(0.26\)–\(0.41\).
2. Theorem S, \(n=3\), 12 random systems of 2–8 charges, not collinear, half of them smoothed, 24 levels over four decades, \(4.2\cdot10^6\) points each: no increase of \(t^3|\{f>t\}|\) beyond \(2.7\) standard errors in 276 comparisons.
3. S1 for 1200 random ellipsoids, \(n=3,\dots,6\): the quotient of the two sides is at least \(1.01\).

4. The inequality (E2) of Section 5a, `center_free_hardy.py`, `center_free_hardy.txt`, \(n=3\): the quotient \(\int(-\Delta g)W_g\,dx\,/\int g^3dx\) is negative for one Gaussian (\(-0.447\) on the grid, exact value \(-\frac49\)), for two Gaussians, for a narrow one on a wide one (\(-0.29\)) and for five random sums (\(-0.59\) to \(-1.39\)).

## 5a. Addition of the auditor (optional): Theorem S with an error term for arbitrary \(g\ge0\)

§5 of the addendum asks for a version for functions that are not superharmonic. The proof of Step 2 gives one. Let \(0\le g\in C_c^\infty(\mathbb R^n)\), \(n\ge3\), \(V(t)=|\{g>t\}|\), \(N_t=\Gamma*\mathbf 1_{\{g>t\}}\), \(q=p_0-1=\frac2{n-2}\).

(E1) For a.e. \(t>0\): \(\ -tV'(t)\ge p_0V(t)-\frac{p_0}t\int_{\{g<t\}}N_t\,\Delta g\,dx\).

(E2) \(\int_{\mathbb R^n}(-\Delta g)\,W_g\,dx\le0\), where \(W_g(x)=\int\Gamma(x-y)\bigl(g(y)^q-g(x)^q\bigr)_+dy\).

*Proof.* Let \(t\in(0,\max g)\) be a regular value, \(\Omega=\{g>t\}\), \(X=\int_{\partial\Omega}N_t|\nabla g|\,dS>0\). Green's identity of Step 2 reads \(X=tV+\int_{\{g<t\}}N_t\Delta g\,dx=:tV(1+\delta)\), \(\delta>-1\). Step 1 and Cauchy–Schwarz give \(V^2\le\frac{n-2}nX\int_{\partial\Omega}|\nabla g|^{-1}dS\), so \(-tV'\ge\frac{p_0V}{1+\delta}\ge p_0V(1-\delta)\). This is (E1); for \(t>\max g\) it is trivial. Hence the measure \(d(t^{p_0}V)\) is at most \(p_0t^{p_0-2}\int_{\{g<t\}}N_t\Delta g\,dx\,dt\). Its total mass is \(0\), because \(g\) is bounded and has compact support. Fubini's theorem and \(\int_{g(x)}^\infty t^{p_0-2}N_t(x)\,dt=\frac1qW_g(x)\) give (E2). ∎

For radial decreasing \(g\), (E2) is Hardy's inequality \(\int|x|^2|\nabla\varphi|^2dx\ge\frac{n^2}4\int\varphi^2dx\) with the sharp constant, for \(\varphi=g^{p_0/2}\) (short computation with Newton's theorem). So (E2) is a sharp inequality of Hardy type without a centre. (If \(\Delta g\le0\), then the last term of (E1) is \(\ge0\) and (E1) is the inequality used in Step 2.) For the endpoint \(p=\frac n{n-2}\) in N029 the error is \(\int(\Delta g)_+W_g\,dx\). What is missing is a bound of it by \(C\int(M_0g-g)(M_0g)^q\,dx\): near a small structure in the field of a large one \(W_g\) is much larger than the natural weight, and there one has to use averages over larger balls. I did not carry this out.

## 6. Accepted wording

The result does not answer a question of N029. (03:15 PT: recorded in the meantime as item (xiii) of the sheet N029; I have read this item: correct.) If it is also wanted on the sheet of N023 (fixed points), I accept this remark:

```latex
\emph{Superlevel sets of fixed points.} Let $n\ge3$ and $p_0=\frac n{n-2}$. If $f\ge0$ is superharmonic on $\R^n$, then $t\mapsto t^{p_0}\,|\{f>t\}|$ is non-increasing on $(0,\infty)$; equivalently, $r^{n-2}f^*(r)$ is non-decreasing, where $f^*$ is the symmetric decreasing rearrangement of $f$. For $f=|x|^{2-n}$ the function is constant. The same holds for every $0\le f\in L^1_{\rm loc}(\R^n)$ with $M_0f=f$ a.e., where $M_0$ is the centered maximal operator of any centrally symmetric convex body $K$, because a linear image of $f$ is then superharmonic. This is a quantitative form of the known fact that $M_0$ has no non-zero fixed point in $L^p(\R^n)$ for $p\le p_0$. Idea: let $\Omega=\{f>t\}$ and let $N$ be the Newtonian potential of $\mathbf 1_\Omega$. Tkachev's sharp inequality $|\nabla N|^2\le\frac{n-2}nN$, Green's identity $\int_{\partial\Omega}N|\nabla f|\,dS\le t|\Omega|$ and the Cauchy--Schwarz inequality give $\int_{\partial\Omega}|\nabla f|^{-1}dS\ge\frac n{n-2}\,\frac{|\Omega|}t$; integrate over $t$. For the equilibrium potential $u$ of a bounded open set $\Omega$ with smooth boundary this reads $\int_{\partial\Omega}|\partial_\nu u|^{-1}dS\ge\frac n{n-2}|\Omega|$, with equality for balls only. The planar analogue for Green functions is due to B\l ocki and Zwonek (2015), where the isoperimetric inequality is enough. New for $n\ge3$ as far as we can tell.
```

Not to be claimed: any consequence for the order of \(\varepsilon^*(n,p,\lambda)\) at \(p=\frac n{n-2}\); this stays open (§5 of the addendum; `audit_hostile_A.md`, R3).
