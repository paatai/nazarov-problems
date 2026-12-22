Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target constant-potential-flat; sheets N051, N052(b))

Object: `constructor_A.md`, final version, md5 38a108a5d72ac70d57974ecd64f45e66 (announced in `MAIN_READY.txt`, 21 December 2026, 22:51 PT). An earlier draft was read first; the final version was then read completely and is the only object of the verdicts. No `blind_*` report was read. Scripts and papers only in /tmp.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1**: every $(d-1)$-AD-regular reflectionless measure in $\mathbb R^d$, $d\ge2$, is $c\mathcal H^{d-1}$ on a hyperplane | **VALID** |
| **Theorem 2**: every $1\le n<d$; $\liminf_{R\to\infty}E(x_0,R)<\varepsilon(d,n,c_0,C_0)$ implies flat | **VALID** |
| **Theorem 3**: stationary potential whose infimum over $\operatorname{supp}\mu$ is attained; no lower regularity | **VALID** |
| **Proposition 4**: Lipschitz stationary potential, unique up to constants | **VALID** |
| Lemmas 2.1–2.6, Corollary 2.5, 3.1, 3.2, 4.1, 5.1 | **VALID** |
| Identity of the definition (1.1) with the definitions of Jaye–Nazarov | correct |

No mathematical fix is needed. Three fixes of wording and credit are required before anything goes to a sheet (Section 6).

**Novelty.** Theorem 1 for $d\ge3$: new as far as I can tell. Theorem 2: not stated anywhere I found, but its analytic core is already in the unrefereed 2026 preprint on N046, and this must be said. Theorem 3: known when $u$ is constant on the support; the version with the infimum is a small extension.

## 2. Definition of reflectionless

* Jaye–Nazarov, arXiv:1507.08329, Section 2.3: $\langle T(f\mu),\psi\rangle_\mu=\iint K(x-y)\frac12[f(y)\psi(x)-\psi(y)f(x)]$ for $\psi\in\mathrm{Lip}_0$, and for $\psi\equiv1$ one adds $\int T(f\mu)(1-\psi)d\mu$ with $\psi=1$ near $\operatorname{supp}f$. Take $\operatorname{supp}f\subset B_{N/2}$ and $\psi=1$ on $B_N$. The part $|x|,|y|<N$ is the first term of (1.1). The parts $|x|\ge N>|y|$ and $|y|\ge N>|x|$ are equal by oddness and together with the last integral give $\int_{|x|\ge N}\int K(x-y)f(y)$; subtract $K(x)\int f=0$. So (1.1) is the same number. The class (all Lipschitz $f$ with compact support and mean zero) is the same.
* arXiv:1307.1156, (8.2) and (8.5): $\langle\widetilde C_\mu(1),\psi\rangle=0$ for mean-zero $\psi$. This is $-\langle T(\psi\mu),1\rangle$ by oddness. There $\mu$ is also assumed to have bounded truncations; this is not used here. arXiv:1409.8556, Section 4: same definition.
* AD-regular in the sources: $\mu(B(x,r))\le\Lambda r^s$ for all balls and $\ge\Lambda^{-1}r^s$ for $x\in\operatorname{supp}\mu$ and all $r>0$. Same as here, so supports are unbounded. The measure $0$ is excluded.
* Question 1.2(b) of the source has exactly these hypotheses. So Theorem 1 answers it for $s=d-1$, and the Ahlfors-regular half of Question 4.10 of Tolsa (arXiv:2607.16457) for $n=d-1$.
* Exact computer check for discrete measures ($(d,n)=(3,2),(4,2),(4,3),(5,2)$): (1.1) does not depend on $N$; $e\cdot\langle R(f\mu),1\rangle$ is minus the difference of the two sides of (3.1); the identity $(A-B)(p^2A-q^2B)=(pA-qB)^2-AB(p-q)^2$ and the sign of the dropped term are right.

## 3. Line by line

| Statement | Verdict | What was checked |
|---|---|---|
| Lemma 2.1 | VALID | Closed balls: upper bound from open balls and points $x_k\to x$, lower bound from compact balls, so $c_0,C_0$ do not change. Reflectionless in the limit: corrected tests $f-a_kg$, diagonal part $O(s)$, second term of (1.1) $O(1/N)$, both uniform in $k$; spheres $\lvert x\rvert=N$ null for almost all $N$ |
| Prop. 4: $u_0$, $P(X)$ | VALID | $g(x-y)=g(y)-K(y)\cdot x+O(\lvert x\rvert^2\lvert y\rvert^{-d})$; $\nabla u_0\in L^p_{loc}$ needs the lower bound (volume of the $t$-neighbourhood of the support). $\partial_iT_{ij}[v]=2\Delta v\,\partial_jv$. $\mu*\rho_\epsilon$ has growth $r^{d-1}$ uniformly in $\epsilon$, so the antisymmetrized kernel $\le C\lvert x-y\rvert^{2-d}$ is uniformly integrable. Test of (2.1) by hand: unit circle ($d=2$, both sides $-8\pi^3$ for $X=x$) and unit sphere ($d=3$, both sides $-64\pi^3$) |
| Prop. 4: the vector $A$, (S) | VALID | $P(fe)=-e\cdot\langle R(f\mu),1\rangle$ with the renormalized kernel ($K(x-y)+K(y)=-[K(y-x)-K(y)]$); hence $P(X)=\int A\cdot X\,d\mu$; replacing $u_\epsilon$ by $u_\epsilon-A\cdot x$ subtracts exactly this. The converse holds too: (S) is equivalent to reflectionless |
| Prop. 4: Lipschitz bound | VALID | $P(\theta e_i)=A_im$; all terms with $K(y)$ cancel; the splitting with $\zeta$ is legitimate because $\lvert z-y\rvert\ge2t$ there; three terms $\le Ct^{d-1}\le Cm$. For $d=2$ the second one is $t^{-1}\cdot t^2$. (For measures with upper growth only, Corollary 7.2 of arXiv:1409.8556 gives the bound in another way) |
| Prop. 4: uniqueness | VALID | The divergence of $T[u+b\cdot x]-T[u]$ is $2b\,\Delta u$; only (S), $\Delta u=w_d\mu\ne0$ and the Lipschitz bound are used |
| Lemma 2.2 | VALID | $\int\eta\lvert\nabla u_k\rvert^2=-\int u_k\nabla\eta\cdot\nabla u_k-w_d\int\eta u_kd\mu_k$ converges, so there is strong convergence in $L^2_{loc}$; no lower regularity in the first part |
| **Lemma 2.3** (contact points) | VALID | On the support: $\lvert y+re\rvert\ge\max(r,\lvert y\rvert-r)\ge\lvert y\rvert/2$. The $e$-component of $K(z_r-y)$ is $-(r+v)\lvert y+re\rvert^{-d}$; $v^-\le\lvert y\rvert^2/2t$ costs $C\int_{\lvert y\rvert<t}\lvert y\rvert^{2-d}/t\le C$. So $\int\lvert v\rvert\lvert y\rvert^{-d}<\infty$ near $x_0$, and $r^{-d}\int_{B_r}\lvert v\rvert\to0$. The bound is used only at the points $z_r\notin G$ |
| Lemma 2.4 | VALID | (i) a strip of width $sr$ inside $L$ has mass $\le Csr^{d-1}$, against Lemma 2.3. (ii) $u$ is even by uniqueness; Fatou's theorem; $w_d\mu=2u_d^+\mathcal H^{d-1}$; the tangential fluxes give $u_d^+u_j^+=0$ a.e. and $u_d^+\ge c$ |
| Corollary 2.5 | VALID | The pairing uses only points of $L$ and the kernel $x/\lvert x\rvert^{n+1}$, so $\mu$ is a codimension-one measure in $\mathbb R^{n+1}$ |
| Lemma 2.6 | VALID | $E\le C_0^{1/2}$ (plane through $x_0$) takes care of all scales above $2^Jr$ |
| Lemma 3.1 | VALID | Signs: with $f=\theta^2w$ the last term of (3.1) is $-\iint\theta(y)^2w(y)^2\lvert x-y\rvert^{-n-1}\le0$ and sits on the right side, so it may be dropped. Annuli: $2^{-j(n+2)}2^{jn/2}2^{j(n+3)/2}=2^{-j/2}$ |
| **Lemma 3.2**, Step 1 | VALID | $n+1$ well-spread good points for each pair of consecutive scales; tilt $\le Cs_k2^{j/2}$; sum over scales dominated by the last one; above the scale $t_0^2/s_k^2$ the trivial bound suffices. $b_k\to0$ |
| Lemma 3.2, Steps 2–3 | VALID | The limit is in the class, lies in $L$, equals $h_0\mathcal H^n$ by 2.5. $\lvert x-y\rvert\le q$ gives the factor $q$ in (3.4); no concentration, so norms converge |
| Lemma 3.2, Steps 4–5 | VALID | Order: $k\to\infty$, then $q'\to0$, $q\to0$, $N'\to\infty$. Near-diagonal part $\le C_Nq^{1/2}$ by the energy, tail $\le CN'^{-1/2}$. Collecting the terms gives $\int f\cdot L\eta=0$ for $\int\eta=0$, with $\lvert L\eta\rvert\le C(1+\lvert x\rvert)^{-n-2}$. Only mean-zero tests are needed: $\hat\psi/\lvert\xi\rvert$ vanishes at $0$. Growth $\int_{B_q}\lvert f\rvert^2\le Cq^{n+3}$ forces degree $\le1$ |
| Lemma 3.2, Step 6 and iteration | VALID | Excess $o(s_k)$ at scale $1/2$, so any exponent below $1$ would do. In the iteration $s_j\le s_0$ and the horizon condition holds with $r_j$, $s_j$ |
| **Lemma 4.1** (a)–(c) | VALID | (4.1) at all points of $G\cap B_1$; $\omega(q)=C(s_1q^{1/2})^{2/(n+2)}$; graph with constant $\le1/10$ |
| Lemma 4.1 (d) no holes | VALID | A blow-up at the edge of a hole would have support in half of a hyperplane, against Lemma 2.4 |
| Lemma 4.1 (e), (f) | VALID | Every blow-up at $x$ is $m\lvert y\cdot\nu_x\rvert$, so $u$ has derivative $0$ along the graph. $u>0$ off the graph by compactness at the scale of the distance, $m_0>0$ from $c_0$ |
| Lemma 4.1 (g) | VALID | $w^\pm$ subharmonic, $\sigma^++\sigma^-=w_d\mu$, density of $\sigma^+$ equals $\frac12$ at every point. Cross-check: on a $C^{1,1/2}$ graph (S) and Fatou's theorem give directly $[u_\nu]\nabla_\tau u=0$ and $(u_\nu^+)^2=(u_\nu^-)^2$, that is $\nabla_\tau u=0$, $u_\nu^+=-u_\nu^->0$ |
| **Lemma 5.1** (slope attained) | VALID | $\lvert\nabla u\rvert^2$ is subharmonic off $G$; $u$ is affine in $O$. Each nearest point is a contact point, so Lemmas 2.3, 2.6 and 4.1 apply there; unique continuation gives $G=\{y_d=a_0\}$ near it. The distance function is differentiable because the nearest point is unique; $O$ is open and closed in $\{z_d>a\}$. On the other side the slope is again $M$, so the same argument applies |
| **Theorem 2** | VALID | $\varepsilon=2^{-J(n+2)/2}s_0$; $E(x_0,q)\le C(q/R_i)^{1/2}\to0$ for each fixed $q$ |
| **Theorem 1**, Step 1 | VALID | $l$ is affine on $B(y,q)$; $c_0(q/2)^{d-1}\le Cq^{d-2}tr$ |
| Theorem 1, Step 2 | VALID | In the limit the distance to the support is $1$ and the slope at $0$ is $1=\sup$; Lemma 5.1 |
| Theorem 1, Steps 3, 4 | VALID | $s_1,J,r_0,\varepsilon$ belong to the class with constants $c_0/M,C_0/M$ and are fixed before $t$; $t$ is fixed before $k$. If $q_k=\infty$, Theorem 2 applies to $\mu$ itself at the point $x'$ |
| **Theorem 1, Step 5** | VALID | $rF(x,r)$ is Lipschitz in $r$, so $F(x_k,q_k)=t$. After rescaling, $E(x'_k,\cdot)\le s_1$ at the $J+1$ fixed scales $2^jr_0\le1/8$, then at all larger scales with the factor $2^{j/2}$. Lemma 4.1 at $x'_k$ gives $h_k$ on a ball of fixed size around $0$. There $\lvert\nabla h_k\rvert\le1$ on *both* sides of the zero set and $\lvert\nabla h_k(0)\rvert\to1$; the strong maximum principle gives $\lvert\nabla h\rvert\equiv1$; so the limit attains its maximal slope, is in $F_L$, and $F_k(0,1)\to0$, against $F_k(0,1)=t$ |
| **Theorem 3**, (8.1) | VALID | Recomputed. Numerical test with a potential that is *not* zero on its support ($d=2$, $u=\lvert h\rvert-0.2$, $h=\mathrm{Re}(z-1+0.3z^2)$, four radii): both sides agree to 5–6 digits, including the term with $\int_{B_r}u\,d\mu$ |
| Theorem 3, (8.2)–(8.5) | VALID | $W(0+)=W(\infty)=0$ by compactness; so $u$ is homogeneous about every point of $G$ and $u=0$ on $G$; translations; dimension count. $\lvert\operatorname{supp}\mu\rvert=0$ is **not** used, and neither is a lower mass bound |

## 4. Attempts to break it

1. **Parallel hyperplanes.** $u=\sum m_i|x_d-a_i|+\beta x_d$, $m_i>0$. (S) on the $i$-th plane: $\beta+\sum_{j\ne i}\pm m_j=0$. Lowest minus highest plane: $\sum_{j\ne1}m_j+\sum_{j\ne N}m_j=0$, so $N=1$.
2. **Crossing hyperplanes.** On $L_1$ the tangential gradient of the other terms jumps across $L_1\cap L_2$, but it must vanish on $L_1$. Excluded.
3. **Half-hyperplanes, holes, one-sided supports.** An edge point is touched by a ball of the complement whose centre lies in the hyperplane, so by Lemma 2.3 the tangent measures there live in $e^\perp$ with $e$ parallel to the hyperplane. Excluded by 2.4(i). Non-separating supports are not special in the proof: near regular points both sides may belong to the same component.
4. **Cones.** Contact points are dense in $G$, and they are regular, so $u$ is locally constant on a dense open part of $G$. For a cone $u(\lambda x)=\lambda u(x)$ (uniqueness), hence $u=0$ on $G$, and Theorem 3 applies. Partial independent check: $\varphi=u|_{S^{d-1}}$ satisfies $\Delta_S\varphi+(d-1)\varphi=0$ in each component of $\{\varphi\neq0\}$ with zero boundary values, so each component has first Dirichlet eigenvalue $d-1$; by Sperner's inequality it fills at least half of the sphere. So if there are at least two components, there are exactly two and they are hemispheres. (The case of one component, a cone that does not separate, is excluded by the translation argument (8.4), not by this check.)
5. **$d=2$.** (S) says that $(\partial u)^2$ is holomorphic. It is entire and bounded, hence constant, and $u=c+m|x\cdot e-a|$. Agrees with Theorem 1 and with Proposition 8.5 of arXiv:1307.1156. Locally, $u=|\mathrm{Re}\,z^{3/2}|$ satisfies (S) with three rays as support; its density is $\approx r^{1/2}$ at the junction (no lower regularity) and its growth is $r^{3/2}$ (no upper regularity at infinity).
6. **Two-valued harmonic functions.** The same model times $\mathbb R^{d-2}$, and the global examples with quadratic growth (Donaldson–Yan models, see arXiv:2609.13059, Remark 1.4), are $|h|$ with $h$ two-valued. They have unbounded slope. For slope bounded and $u$ constant on the support, the known Liouville theorem for two-valued $C^{1,\alpha}$ harmonic functions (Simon–Wickramasekera, arXiv:1012.5028, Corollary 2.6) agrees with Theorem 1.
7. **One-phase Bernoulli solutions (hairpin, catenoid type).** There $w>0$ in $\Omega$, $|\nabla w|=1$ on $\partial\Omega$, $w=0$ outside. $T[w]\nu$ is $\nu$ on one side and $0$ on the other, so (S) fails: $\mathcal H^{d-1}|_{\partial\Omega}$ is not reflectionless (the mean of the two boundary gradients is $\pm\frac12\nu$, not constant). They are critical for $\int|\nabla w|^2+|\{w>0\}|$, not for $\int|\nabla w|^2$. The proof also stops at the right place: Step 5 needs $|\nabla h|\le M$ on both sides of $\partial\Omega$. For the planar hairpin ($z=\zeta+\sinh\zeta$, $h=\mathrm{Re}\cosh\zeta$, $|\nabla h|=|\tanh(\zeta/2)|$) the slope is $<1$ inside, $1$ on $\partial\Omega$, and $>1$ on the other side of $\partial\Omega$.
8. **Does the argument prove too much?** In codimension $>1$ it does not: $|\nabla u|^2$ is not subharmonic for the potential $|x|^{1-n}$, and Theorem 1 is not claimed. Without a lower bound it stops in Step 2: the limit of the rescaled measures can vanish near the point.
9. **Loss of slope between the scales $t_k$ and $q_k$** (the only dangerous point, since $q_k/t_k\to\infty$). There is none: $h_k$ is one harmonic function on a ball of fixed size, and only the two numbers $\sup|\nabla h_k|\le1$ and $|\nabla h_k(0)|\ge1-\frac1k$ are used.

## 5. Literature

*Searches (21 December 2026, 22:50–23:08 PT):* arXiv, sorted by date: `reflectionless` with Riesz (4 hits) and with measure (35 most recent), `"stationary harmonic functions"` (3), `"Riesz transform"` with Ahlfors (25) and with flat (7), `"harmonic 1-forms"` with Liouville (2), `"reflection law"`; works citing arXiv:1507.08329 and arXiv:1307.1156 (one citation index, 6 and 7 works, none relevant; the lists for the other sources were not available); six web searches. Latest relevant item: Chen–Liu–Liu, arXiv:2609.32179 (26 September 2026), which states the codimension-one AD-regular case as open, as do arXiv:2512.14534 and arXiv:2607.16457.

* **Theorem 1.** No classification for $d\ge3$, $n=d-1$ found. In potential-theoretic form (Lipschitz $u$, $\Delta u\ge0$ a measure, $\operatorname{div}T[u]=0$) the plane is treated by Rodiac, SIAM J. Math. Anal. 48 (2016), arXiv:1504.07457 (near points of the support with nonzero slope $u=c\pm|H|$, $H$ harmonic); for higher dimension I found only an abstract of work in progress (Pham, 2025: such a $u$ is not $C^1$ unless it is harmonic), no classification. **New as far as I can tell.**
* **Theorem 2.** For reflectionless measures Lemma 3.2 is the case of zero oscillation of Proposition 6.3 and Theorem 6.4 of the unrefereed preprint DOI 10.83295/x64v-efgw (there with an $L^2$ bound, which for AD-regular reflectionless measures follows from Lemma 7.1 of arXiv:1409.8556 and the $T(1)$ theorem); Corollary 2.5 corresponds to its Lemma 3.3. This project had already derived "flat at infinity implies flat" from it (`targets/reflectionless-liouville/blind_reconstruction_A.md`, Section 5.1). The proof here is self-contained, needs no $L^2$ bound, and proves the planar case in a different and shorter way. **The statement is new as far as I can tell, the mechanism is not.**
* **Theorem 3.** If $u=c$ on $G$, then $|u-c|$ belongs to the class of segregated critical configurations: Tavares–Terracini, Calc. Var. 45 (2012), arXiv:1002.3822, Lemma 6.1 (homogeneous of degree one implies that the zero set is a hyperplane), with the monotonicity of the frequency (degree $\ge1$ at a zero, $\le1$ at infinity for Lipschitz functions). **Known in this case.** The infimum version uses the sign of the extra term in the formula of Weiss; small extension.
* The withdrawal of arXiv:2503.23318 (version 2, 16 May 2025) is reported correctly in Section 10 of the report; it is not used.
* Proposition 3.1 of arXiv:1507.08329 (checked in the source): if all $s$-AD-regular reflectionless measures of $T$ are flat, then boundedness of $T$ on $L^2(\mu)$ gives a Carleson condition for the non-LCV cubes, hence uniform rectifiability. So Theorem 1 gives another proof of the Nazarov–Tolsa–Volberg theorem, without the maximum principle of that paper. The statement in Section 9 of the report is correct.

## 6. Required fixes (wording and credit only: F1–F3; F4 is a caution)

* **F1.** Section 12, "each coordinate function is harmonic on $\operatorname{supp}\mu$ for the jump kernel". Correct: harmonic *up to an additive constant*. The condition is tested only with functions of mean zero, and the equation is renormalized at infinity.
* **F2.** Credit for Theorem 2 and Lemma 3.2 as in Section 5. Section 10 of the report says only that "this idea is also used" in the preprint.
* **F3.** Theorem 3 must not be presented as new for $u$ constant on the support.
* **F4 (caution for the recorder).** Item (1) of the N052 sheet (UR domains) allows densities $0<h\le C$ without a positive lower bound; it is *not* contained in Theorem 1 and stays. So do item (3) (rotation-invariant measures, no lower regularity) and item (4)(a) (convex hull, one direction, real $s$). Contained in Theorems 1 and 2: item (2) for AD-regular measures, and the two "in particular" statements of item (4)(b) (half-space in codimension one; bounded distance from an $n$-plane, because then $E(x_0,R)\le C/R$).

Remarks, no action needed: in Section 7, Step 1, the case $F(x,r)=0$ needs no separate treatment, because $t>0$. The reference to the sheet for Proposition 3.1 can be replaced by a reference to the source.

## 7. Accepted wording for the sheets

(To be used only after a positive blind reconstruction.)

**N052 (new first item of the progress section; the sheet has to define the environment `theorem*`).**

\begin{theorem*}
Let $d\ge2$, and let $\mu$ be a $(d-1)$-AD-regular measure on $\mathbb R^d$ that is reflectionless for the $(d-1)$-Riesz transform. Then $\mu=c\,\mathcal H^{d-1}|_L$ for a hyperplane $L$ and a constant $c>0$.
\end{theorem*}
\noindent So the answer to (b) is yes for $s=d-1$. (For $d=2$ this is contained in \cite[Proposition~8.5 of the arXiv version]{JN14}.) No bound on $L^2(\mu)$ is assumed. By \cite[Proposition~3.1]{JN19} this gives another proof of the theorem of Nazarov, Tolsa and Volberg \cite{NToV14}.

\begin{theorem*}
Let $1\le n<d$ be integers and $0<c_0\le C_0$. There is $\varepsilon=\varepsilon(d,n,c_0,C_0)>0$ with the following property. Let $\mu$ be reflectionless for the $n$-Riesz transform, $c_0r^n\le\mu(B(x,r))\le C_0r^n$ for all $x\in\operatorname{supp}\mu$, $r>0$. If
$$\liminf_{R\to\infty}\ \inf_P\ R^{-n-2}\int_{B(x_0,R)}\operatorname{dist}(y,P)^2\,d\mu(y)<\varepsilon$$
for one $x_0\in\operatorname{supp}\mu$ (infimum over affine $n$-planes), then $\mu=c\,\mathcal H^n|_L$ for an $n$-plane $L$ and $c>0$.
\end{theorem*}
\noindent (The improvement of flatness behind this statement is also in the unrefereed preprint \cite[Theorem~6.4]{UR26}; the proof here is self-contained.)

*Main ideas.* As in Section 12 of the report, with F1: "each coordinate function $v$ solves $\mathrm{p.v.}\int(v(x)-v(y))|x-y|^{-n-1}d\mu(y)=\mathrm{const}$ on $\operatorname{supp}\mu$, in a weak sense, renormalized at infinity".

*What remains.*
\begin{itemize}
\item (a) for non-integer $s\in(1,d-1)$, as before.
\item (b) for integers $2\le s\le d-2$ (so $d\ge4$), when no blow-down of $\mu$ is close to an $s$-plane.
\item The question of Tolsa \cite[Question~4.10]{Tol26} for measures with $\mu(B(x,r))\le Cr^n$ but without a lower bound, for all $2\le n\le d-1$, including $n=d-1$. (Question~1.2(b) itself assumes the lower bound.)
\end{itemize}

**N051.** The first theorem with $n=d-1$: "The answer is yes for $n=d-1$ (all $d\ge3$); the $L^2(\mu)$ bound in the definition of a good measure is not needed." Then the second theorem. *What remains:* $2\le n\le d-2$ (so $d\ge4$), for measures without a blow-down close to an $n$-plane. The problem as stated on the sheet ($2\le n\le d-1$) is therefore answered in part: do not write "solved" without "for $n=d-1$".

**Not to be claimed:** any classification for $2\le n\le d-2$; anything about measures without lower regularity in terms of reflectionlessness (Theorem 3 is a statement about stationary potentials); N046 (codimension $>1$).

Finished: Monday 21 December 2026, 23:09 PT.
