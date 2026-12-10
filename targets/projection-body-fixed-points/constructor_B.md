# Constructor B (second pass) — Lemma S and Lemma M (target `projection-body-fixed-points`, N108)

Curated by Paata Ivanisvili

Final version, 2026-12-10. Scripts and outputs are in `code_B/` (see `code_B/README.md`). "AFAWCT" means "as far as we can tell".

## Summary

**Notation.** $T=\mathrm{diag}(a,a,b)$. (FP) is $\Pi K=TK$ and (P2) is $\Pi^2K=cK$. For a body of revolution about $e_3$, the generating density is written $g(v)=\psi(v_3^2)$, $t\in[0,1]$, with $t=0$ at the equator. With the normalization $\Pi K=2\pi^2K$ the ball is $\psi\equiv1$.

**Lemma S (bodies of revolution).**
1. **Reduction** [proved; KNOWN, elementary]. Lemma S is equivalent to: a strictly convex zonoid of revolution with $\Pi K=cK$ is a ball (§1).
2. **Scalar equation** [proved; NEW AFAWCT]. $\Pi K=2\pi^2K$ is equivalent to
   $$\psi(1-s)=U(s)\,W(s),\qquad W(s)=\tfrac2\pi\!\int_0^1\!\sqrt{\tfrac{1-x}{x}}\,\psi(sx)\,dx,\qquad U(s)=\tfrac2\pi\!\int_0^1\!\sqrt{\tfrac{x}{1-x}}\,\psi(sx)\,dx .$$
   Equivalently $sW(s)^2=\int_{1-s}^1\psi$. Geometric form: for every polar cap of normals, the area of its shadow equals $2\pi$ times its generating flux (§3). The ingredients are KNOWN: the curvature tensor of a zonoid (Goodey–Weil) and the eigenvalues $\alpha_g,\ \alpha_g+t\alpha_g'$ (Mielke–Sulz 2026). Checked numerically against constructor A's independent code.
3. **Regularity** [proved; NEW AFAWCT]. If $\psi\in L^p$ for some $p>2$ (e.g. bounded), then $\psi\in C^\infty[0,1]$, $\psi>0$, and $K\in C^\infty_+$ (§4).
   - **Near-ball corollary** [proved using Ivaki's KNOWN $C^2$ theorem; NEW AFAWCT]. For every $M$ there is $\varepsilon(M)>0$: if $\Pi Z=\mathrm{diag}(a,a,b)Z$ for a zonoid of revolution whose reduced body has curvature function with $L^p$ norm $\le M$ ($p>2$) and is $(1+\varepsilon)$-close to an ellipsoid in Banach–Mazur distance, then $Z$ is an ellipsoid (Cor. 4.2). Saroglou–Zvavitch note that Banach–Mazur closeness alone does not control curvature.
4. **Monotone theorem** [proved; NEW AFAWCT]. If $\psi$ is monotone, or more generally its running mean $\tau^{-1}\int_0^\tau\psi$ is monotone, then $K$ is a ball. Hence Lemma S holds whenever the curvature function of $T^{1/2}Z$ is monotone in the polar angle of the normal (§5).
5. **Polynomial theorem** [proved; NEW AFAWCT]. If $g$ is a polynomial restricted to $S^2$, then $\psi\equiv1$. No positivity is needed (§6).
6. **Jets** [proved; NEW AFAWCT]. $\psi(1)=\psi(0)^2$, $\psi'(1)=-\psi(0)\psi'(0)$, and in general a triangular pole–equator recursion. The jets do not close up; the triangular-jet route used in $\mathbb R^4$ [failed] here (§6).
7. **Jensen inequality** [proved; NEW AFAWCT; no rotational symmetry needed]. Every solution of $\Pi K=\pi K$ with a continuous positive curvature function satisfies $\log f\ge\frac1\pi\mathcal R\log f$ pointwise. Hence $\int_{S^2}\log f_K\le0$, with equality iff $K$ is a ball. Combined with KNOWN inequalities, $\langle f^{3/4}\rangle\le1\le\langle f\rangle$ for solutions of revolution (§2).
8. **Numerics** [numerical; NEW AFAWCT].
   - About 600 searches with two methods found no positive nonconstant solution.
   - There are three real-analytic sign-changing solutions, for example $\psi(0)=5.070034786528$, $\psi(1)=\psi(0)^2$, negative exactly on $(0.129,0.793)$.
   - So positivity must enter any proof, and the analytic-continuation route fails as formulated (§7, §8).

**Lemma M.**

9. **[col_n] is impossible for every $n\ge2$** [proved; NEW AFAWCT]. We evaluate $\Pi^2K$ at the pole of a planar summand through the special atom $z_*$, extending constructor A's Theorem 3.5. Consequently, a (FP) solution with finitely many atoms is strictly convex, a linear image of a prism, or of type [np_n], $n\ge3$ (§9).
10. **[np_n], $n\ge3$** [proved; NEW AFAWCT; the exclusion itself is open]. For every line $\ell=q\vee p$ through the off-line atom $q$, the planar summand satisfies $|D_\ell|<|s_q[-q,q]+s_p[-p,p]|$, and in normalized coordinates the matching constant satisfies $\kappa_\ell>4h_K(\mathrm{pole}\,\ell)$ (§9).

**Smallest missing lemma** (§11). **(S\*)** Every positive $C^\infty$ solution of $\psi(1-s)=U(s)W(s)$ satisfies $\int_0^1\log\psi(t)\,t^{-1/2}dt\ge0$.
- With items 3 and 7, (S\*) implies Lemma S for generating densities in $L^p$, $p>2$.
- Alternative sufficient lemma: the running mean of every positive solution is monotone (item 4).
- For Lemma M, what remains is to exclude [np_n] for $n\ge3$.

---

## 1. Setting and reduction

**Notation.**
- $\sigma$ is spherical Lebesgue measure and $ds$ is arc length on great circles.
- $\mathcal C\mu(u)=\int|\langle u,v\rangle|\,d\mu(v)$ is the cosine transform, and $\mathcal R\varphi(u)=\int_{S^2\cap u^\perp}\varphi\,ds$ is the Funk transform.
- An origin-symmetric zonoid is $Z(\mu)$ with $h_{Z(\mu)}=\mathcal C\mu$ ($\mu$ even, uniquely determined).
- $h_{\Pi K}=\frac12\mathcal C S_K$, i.e. $\Pi K=Z(S_K/2)$.
- $\Pi(AK)=|\det A|A^{-T}\Pi K$, hence $\Pi^2(AK)=|\det A|\,A\,\Pi^2K$.

**Proposition 1.1** [proved; KNOWN, elementary]. Let $T=\mathrm{diag}(a,a,b)$ with $a,b>0$. Then $\Pi K=TK$ iff $K':=T^{1/2}K$ satisfies $\Pi K'=(a^2b)^{1/2}K'$. The map $K\mapsto K'$ preserves ellipsoids, strict convexity, and rotational symmetry about $e_3$.

*Proof.* $\Pi K'=(\det T)^{1/2}T^{-1/2}\Pi K$. This equals $(\det T)^{1/2}T^{-1/2}TK=(\det T)^{1/2}K'$ iff $\Pi K=TK$. $\square$

For a body of revolution, the normal form $\mathrm{diag}(aU,b)$ with $U$ a planar rotation acts as $\mathrm{diag}(a,a,b)$, because $UK=K$. Signs are absorbed by central symmetry.

Hence **Lemma S $\iff$ Lemma S$_0$:** *a strictly convex zonoid of revolution with $\Pi K=cK$ is a ball.* Scaling changes $c$ linearly, so $c$ may be fixed.

## 2. Curvature tensor of a zonoid; the Jensen inequality

**Lemma 2.1** [proved; KNOWN in substance]. Let $g\in C(S^2)$ be even and $h=\mathcal Cg$. Then $h\in C^2(S^2)$ and
$$\nabla^2h(u)+h(u)I_{u^\perp}=2M_g(u),\qquad M_g(u):=\int_{S^2\cap u^\perp}g(v)\,v\otimes v\,ds(v).$$
The trace is the Goodey–Weil identity $(\Delta+2)\mathcal Cg=2\mathcal Rg$.

*Proof.* Let $H(x)=\int|\langle x,v\rangle|g\,d\sigma$ be the 1-homogeneous extension.
1. By dominated convergence, $\nabla H(x)=\int\mathrm{sign}\langle x,v\rangle\,v\,g\,d\sigma$.
2. For $w\in\mathbb R^3$, the difference $\nabla H(x+\varepsilon w)-\nabla H(x)$ is $2\int\pm v\,g$ over the thin band between the great circles $x^\perp$ and $(x+\varepsilon w)^\perp$.
3. By the coarea formula, dividing by $\varepsilon$ gives in the limit $2|x|^{-1}\int_{x^\perp}\langle w,v\rangle v\,g\,ds$, uniformly for continuous $g$.
4. So $D^2H(x)=2|x|^{-1}M_g(x/|x|)$ is continuous on $\mathbb R^3\setminus0$.
5. For a 1-homogeneous $C^2$ function, $D^2H(u)|_{u^\perp}=\nabla^2h+hI$ and $D^2H(u)u=0$. $\square$

**Corollary 2.2** [proved; KNOWN in substance]. Let $K$ be origin-symmetric with continuous positive curvature function $f$ ($S_K=f\sigma$). Then $\Pi K=\pi K$ iff
$$A(u):=\nabla^2h_K+h_KI=\tfrac1\pi\int_{S^2\cap u^\perp}f(v)\,v\otimes v\,ds(v)\quad\forall u,\qquad\text{and then } f=\det A. \tag{★★}$$

*Proof.* $\Pi K=\pi K$ iff $h_K=\mathcal C(f/2\pi)$; then apply Lemma 2.1. Conversely, (★★) implies that $h_K-\mathcal C(f/2\pi)$ is linear, hence $0$ by symmetry. $\square$

**Theorem 2.3 (Jensen inequality)** [proved; NEW AFAWCT]. Under the hypotheses of Corollary 2.2, with $\Pi K=\pi K$, for every $u\in S^2$:
$$\log f(u)\ \ge\ \tfrac1\pi\,\mathcal R(\log f)(u),\qquad \sqrt{f(u)}\ \le\ \tfrac1{2\pi}\mathcal Rf(u).$$
Consequently $\int_{S^2}\log f\,d\sigma\le0$, with equality iff $K$ is the unit ball. For $\Pi K=cK$: $\int_{S^2}\log f_K\,d\sigma\le8\pi\log(c/\pi)$.

*Proof.*
1. Let $e_1',e_2'$ be an orthonormal eigenbasis of $A(u)$. The eigenvalues are $\lambda_i=\int f\,d\nu_i$, where $d\nu_i=\frac1\pi\langle v,e_i'\rangle^2ds$ is a probability measure on the great circle $u^\perp$.
2. Jensen's inequality gives $\log\lambda_i\ge\int\log f\,d\nu_i$. Summing, and using $\langle v,e_1'\rangle^2+\langle v,e_2'\rangle^2=1$ on $u^\perp$: $\log f(u)=\log\lambda_1\lambda_2\ge\frac1\pi\mathcal R\log f(u)$.
3. AM–GM gives $\sqrt{\lambda_1\lambda_2}\le\frac{\lambda_1+\lambda_2}2=\frac1{2\pi}\mathcal Rf$.
4. Integrate over $S^2$ using $\int_{S^2}\mathcal R\varphi\,d\sigma=2\pi\int_{S^2}\varphi\,d\sigma$. This gives $\int\log f\ge2\int\log f$, i.e. $\int\log f\le0$.
5. Equality forces equality in Jensen for every $u$. Then $f$ is constant on every great circle ($\nu_i$ has positive density off two points, and $f$ is continuous). Hence $f$ is constant, so $K$ is a ball, of radius 1 since $\Pi K=\pi K$.
6. The general $c$ follows by scaling with $\lambda=\pi/c$, using $f_{\lambda K}=\lambda^2f_K$. $\square$

**Remark 2.4** [proved, combining KNOWN inequalities]. Normalize $\Pi K=\pi K$ and write $\langle\varphi\rangle=(4\pi)^{-1}\int_{S^2}\varphi\,d\sigma$.
- $\int h_K=\frac1{2\pi}\int\mathcal Cf=\int f$, i.e. mean width equals surface area. Minkowski's inequality $(\int h)^2\ge4\pi S$ then gives $\langle f\rangle\ge1$.
- For bodies of revolution, Mielke–Sulz (2026) give $|K|\le|B|$. The affine isoperimetric inequality $\Omega^4\le3^4\omega_3^2|K|^2$, with $\Omega=\int f^{3/4}d\sigma$, gives $\langle f^{3/4}\rangle\le(|K|/|B|)^{1/2}\le1$.
- So the convex function $F(\alpha)=\log\langle f^\alpha\rangle$ satisfies $F(0)=0$, $F'(0)=\langle\log f\rangle\le0$ (Theorem 2.3), $F(3/4)\le0$ and $F(1)\ge0$.
- Any reverse bound, either $F'(0)\ge0$ or $F(\alpha_0)\ge0$ for some $\alpha_0\in(0,3/4)$, forces $K$ to be a ball. (In the second case, convexity forces $F(3/4)=0$, i.e. equality in the affine isoperimetric inequality.) This is the shape of the missing lemma (S\*).

## 3. Bodies of revolution: the scalar equation

**Setting.**
- $K$ is an origin-symmetric body of revolution about $e_3$ with $\Pi K=2\pi^2K$.
- Then $h_K=\mathcal C(S_K/4\pi^2)$, so $K=Z(\mu)$ with $\mu=S_K/(4\pi^2)$ zonal.
- When $\mu$ has a density, $g(v)=\psi(v_3^2)$ with $\psi\ge0$ and $\int_0^1\psi\,t^{-1/2}dt<\infty$.
- $W$ and $U$ are defined as in the Summary. For $\psi\equiv1$, $W=U=1$.

**Proposition 3.1** [proved]. Let $\psi\in C[0,1]$ and let $u\in S^2$ have polar angle $\theta\in(0,\pi/2]$, $s=\sin^2\theta$. Then $M_g(u)$ has eigenvalue $\pi U(s)$ on the meridional unit vector and $\pi W(s)$ on the latitudinal unit vector.

*Proof.*
1. Parametrize $u^\perp\cap S^2$ by $v(\varphi)=\cos\varphi\,e_{\rm lat}+\sin\varphi\,e_{\rm mer}$. Then $v_3^2=s\sin^2\varphi$.
2. The cross term $\int\psi(s\sin^2\varphi)\cos\varphi\sin\varphi\,d\varphi$ vanishes.
3. With $x=\sin^2\varphi$: $\int_0^{2\pi}\psi(s\sin^2\varphi)\cos^2\varphi\,d\varphi=2\int_0^1\psi(sx)\sqrt{(1-x)/x}\,dx=\pi W(s)$. Similarly, the $\sin^2\varphi$ integral gives $\pi U(s)$. $\square$

**Theorem 3.2 (scalar equation)** [proved; NEW AFAWCT]. Let $K=Z(\psi(v_3^2)\sigma)$ with $\psi\in C[0,1]$. Then $\Pi K=2\pi^2K$ iff
$$\psi(1-s)=U(s)\,W(s)\qquad(0\le s\le1). \tag{E}$$

*Proof.*
1. By Lemma 2.1 and Proposition 3.1, the curvature function at a normal with $\sin^2\theta=s$ is $\det(2M_g)=4\pi^2UW$.
2. So $\Pi K=Z(S_K/2)$ has generating density $2\pi^2U(s)W(s)$ at that normal, where $u_3^2=1-s$.
3. By uniqueness of even generating measures, $\Pi K=2\pi^2K$ iff $2\pi^2UW=2\pi^2\psi(1-s)$. $\square$

**Proposition 3.3 (equivalent forms)** [proved]. Let $\psi\in C[0,1]$, $m=\int_0^1\psi$, $A_e(\tau)=\tau^{-1}\int_0^\tau\psi$ (equatorial running mean) and $A_p(s)=s^{-1}\int_{1-s}^1\psi$ (polar running mean).

- (a) $U=W+2sW'$ on $(0,1]$, i.e. $UW=(sW^2)'$. Hence (E) is equivalent to
  $$sW(s)^2=\int_{1-s}^1\psi(t)\,dt\qquad(0\le s\le1). \tag{E'}$$
- (b) $W=\mathcal A[A_e]$, where $\mathcal Af(s)=\int_0^1f(sx)\,\frac{dx}{\pi\sqrt{x(1-x)}}$ is an average over dilations. So (E') reads $(\mathcal A A_e)^2=A_p$.
- (c) Riemann–Liouville form: $W(s)=\pi^{-1/2}s^{-1}I^{3/2}[t^{-1/2}\psi](s)$. So (E') is $\big(I^{3/2}[t^{-1/2}\psi]\big)^2=\pi s\int_{1-s}^1\psi$. With $dm=2\pi t^{-1/2}\psi\,dt$ this becomes $(I^{3/2}m)^2=2\pi^2s\int_{[1-s,1]}\sqrt t\,dm$, which makes sense for any zonal generating measure. That it holds for every solution follows by weak continuity [sketch].
- (d) **Geometric meaning.** Let $\hat K=K/2\pi$, so $\Pi\hat K=\pi\hat K$.
  - At a normal with polar angle $\theta$, the principal radii of $\hat K$ are $R_1=U(s)$ (meridional) and $R_2=W(s)$ (rotational).
  - $r(\theta)=R_2\sin\theta$ is the distance to the axis of the boundary point with that normal, so $r(\theta)^2=sW^2$. The relation in (a) is the Codazzi relation $dr/d\theta=R_1\cos\theta$.
  - Since $\hat K=Z(\hat\mu)$ with $\hat\mu=\psi\sigma/2\pi$, (E') says
    $$\pi r(\theta)^2=\pi\int_{\{|v_3|\ge\cos\theta\}}|v_3|\,d\hat\mu(v).$$
    The left side is half the area of the shadow (on the equatorial plane) of the two polar caps of normals $|v_3|\ge\cos\theta$, i.e. $\frac12\int_{\rm caps}|v_3|\,dS_{\hat K}$.
  - So (E') is exactly $S_{\hat K}=2\pi\hat\mu$ tested against the functions $|v_3|\mathbf 1_{|v_3|\ge\cos\theta}$, which determine a zonal measure. *The fixed-point equation for bodies of revolution says: shadow of every polar cap = $2\pi\times$ generating flux of that cap.*

*Proofs.*
- (a) $W(s)=\frac2\pi s^{-1}\int_0^s(s-y)^{1/2}y^{-1/2}\psi(y)dy$, so $(sW)'=\frac1\pi\int_0^s(s-y)^{-1/2}y^{-1/2}\psi\,dy$. Writing $y^{1/2}=s\,y^{-1/2}-(s-y)y^{-1/2}$ inside $U$ gives $U=2(sW)'-W=W+2sW'$. Since $sW^2\to0$ as $s\to0$, (E) integrates to (E').
- (b) Integrate by parts in $W$, with $\psi(sx)=s^{-1}\partial_x\Psi(sx)$ where $\Psi(\tau)=\int_0^\tau\psi$, and use $\partial_x\sqrt{(1-x)/x}=-\tfrac12x^{-3/2}(1-x)^{-1/2}$.
- (c) Direct substitution.
- (d) For (E'): $\int_{v_3\ge\cos\theta}v_3\psi(v_3^2)d\sigma=\pi\int_{1-s}^1\psi$. $\square$

**Numerical checks** [numerical] (`code_B/scalar_eq.py`, `scalar_eq.json`):
- Ball residual: $10^{-16}$.
- Closed forms for the zonoid densities $\psi_E(t)=((1-t)/\alpha^2+t/\beta^2)^{-2}$ of ellipsoids: $W=\alpha^4\beta q^{-1/2}$ and $U=\alpha^4\beta^3q^{-3/2}$ with $q=\alpha^2s+\beta^2(1-s)$, reproduced to $5\cdot10^{-12}$.
- (a) holds to $10^{-10}$.
- Comparison with constructor A's independent discretization `code_A/rev_zonoid.py` (one $\Pi$ step):
  - maximum relative cell error $1.3\cdot10^{-3}$, median $10^{-4}$;
  - cumulative error $\le3.6\cdot10^{-5}$;
  - total masses agree to all printed digits.

## 4. Regularity

**Theorem 4.1** [proved; NEW AFAWCT]. Let $\psi\ge0$, $\psi\not\equiv0$, $\psi\in L^p(0,1)$ for some $p>2$ (for instance $g\in L^p(S^2)$, or $\psi$ bounded) satisfy (E') for all $s\in(0,1]$. Then $\psi$ agrees a.e. with a strictly positive function in $C^\infty[0,1]$, and $K\in C^\infty_+$. All $C^k$ norms are bounded in terms of $\|\psi\|_{L^p}$.

(For such $\psi$, $\Pi K=2\pi^2K$ does imply (E'). The shadow identity $\int_{\rm cap}v_3\,dS_K=\pi r_K(\theta)^2$ holds for every convex body of revolution. The relation $r_K(\theta)=2\pi\sqrt s\,W(s)$ extends from continuous to $L^p$ densities by approximation, since $\mathcal C$ maps weakly convergent $L^p$ densities ($p>1$) to $C^1$-convergent support functions.)

*Proof.* Write $C^\gamma(I)$ for Hölder spaces with non-integer $\gamma$ on a closed interval $I$.

*Step 0: from $L^p$ to $L^\infty$.*
- For $s\in[\frac12,1]$, Hölder's inequality gives $U(s)\le C\|(s-\cdot)^{-1/2}\|_{L^{p'}}\|\psi\|_{L^p}$ and $W(s)\le C\|y^{-1/2}\|_{L^{p'}}\|\psi\|_{L^p}$. Both are finite because $p'<2$.
- So $\psi(\tau)=U(1-\tau)W(1-\tau)$ is bounded on $[0,\frac12]$.
- Then for $s\le\frac12$, $U(s),W(s)\le\|\psi\|_{L^\infty[0,1/2]}$ (since $\int u=\int w=1$), so $\psi(1-s)=UW$ is bounded on $[\frac12,1]$.
- For $p\le2$ this step fails. The power-law bookkeeping of Remark 4.3(ii) shows that $p=2$ is exactly critical.

*Step 1: transfer near $s=1$ (pole to equator).* For $s\in[\frac12,1]$:
- $W(s)=\frac2\pi s^{-1}\int_0^s(s-y)^{1/2}y^{-1/2}\psi\,dy$ and $U(s)=\frac2\pi s^{-1}\int_0^s(s-y)^{-1/2}y^{1/2}\psi\,dy$.
- Split $\psi=\chi\psi+(1-\chi)\psi$, with $\chi$ smooth, $\chi=1$ on $[\frac14,1]$ and $\chi=0$ on $[0,\frac18]$.
- The $(1-\chi)$ parts are $C^\infty$ in $s\in[\frac12,1]$.
- The $\chi$ parts are $s^{-1}I^{3/2}$, respectively $s^{-1}I^{1/2}$, of functions supported in $[\frac18,1]$.
- By the Hardy–Littlewood theorem, $I^\beta:C^\gamma\to C^{\gamma+\beta}$ and $I^{1/2}:L^\infty\to C^{1/2}$.
- So $\psi\in C^\gamma[\frac18,1]$ implies $U,W\in C^{\gamma+1/2}[\frac12,1]$. By (E), $\psi(\tau)=U(1-\tau)W(1-\tau)\in C^{\gamma+1/2}[0,\frac12]$.

*Step 2: transfer near $s=0$ (equator to pole).*
- $W(s)=\int_0^1w(x)\psi(sx)dx$ and $sW'(s)=-\int_0^1(xw(x))'\psi(sx)dx$. The second identity holds for continuous $\psi$ by approximation; $w$ and $(xw)'$ are integrable.
- Differentiating under the integral sign shows that $\psi\in C^\gamma[0,\frac12]$ implies $W,\,sW'\in C^\gamma[0,\frac12]$.
- Hence $U=W+2sW'\in C^\gamma[0,\frac12]$, and $\psi(1-s)=UW$ gives $\psi\in C^\gamma[\frac12,1]$.

*Step 3: bootstrap.*
- Starting from $L^\infty$ (Step 0), Step 1 gives $\psi\in C^{1/2}[0,\frac12]$ (a continuous representative) and Step 2 gives $\psi\in C^{1/2}[\frac12,1]$.
- Each further round gains $\frac12-\varepsilon$, which avoids integer exponents. Hence $\psi\in C^\infty[0,1]$.

*Step 4: positivity.*
1. $U(s),W(s)>0$ as soon as $\psi\not\equiv0$ on $[0,s]$. Let $s_0=\inf\mathrm{supp}\,\psi$.
2. If $s_0>0$, then (E) gives $\psi=0$ on $(1-s_0,1]$, so $s_0\le\frac12$. It also gives $\psi(1-s)>0$ for $s>s_0$, i.e. $\psi>0$ on $[0,1-s_0)\supset[0,s_0)$, a contradiction.
3. So $s_0=0$, $\psi>0$ on $[0,1)$, and $\psi(1)=\psi(0)^2>0$.
4. Finally $h=\mathcal Cg\in C^\infty$, and $\nabla^2h+hI=2M_g$ has eigenvalues $2\pi U,2\pi W>0$. $\square$

**Corollary 4.2 (Lemma S near the ball, for $L^p$-bounded curvature)** [proved, using Ivaki's KNOWN $C^2$ local uniqueness; NEW AFAWCT]. Fix $p>2$. For every $M>0$ there is $\varepsilon(M)>0$ with the following property. Let $K$ be a zonoid of revolution with $\Pi K=2\pi^2K$, generating density $\psi(v_3^2)$ with $\|\psi\|_{L^p}\le M$ (e.g. $\psi\le M$), and $d_H(K,2\pi B)<\varepsilon(M)$. Then $K=2\pi B$.

Consequently, a zonoid of revolution $Z$ with $\Pi Z=\mathrm{diag}(a,a,b)Z$ is an ellipsoid as soon as its reduced, normalized body $K$ (Proposition 1.1, scaled to $\Pi K=2\pi^2K$) has $\|\psi\|_{L^p}\le M$ and $d_{BM}(K,B)<1+\varepsilon'(M)$.

*Proof.* Suppose $K_j\ne2\pi B$ are solutions with $\|\psi_j\|_{L^p}\le M$ and $K_j\to2\pi B$.
1. Steps 0–3 of Theorem 4.1 are bounded linear or bilinear estimates. So $\|\psi_j\|_{C^k[0,1]}\le C_k(M)$ for every $k$.
2. By Arzelà–Ascoli a subsequence converges, $\psi_j\to\psi_\infty$ in every $C^k$. The limit solves (E) and generates the Hausdorff limit $2\pi B$. By uniqueness of generating measures, $\psi_\infty\equiv1$.
3. By Lemma 2.1, $\nabla^2h_{K_j}+h_{K_j}I=2M_{g_j}\to2M_1$ uniformly, so $h_{K_j/2\pi}\to1$ in $C^2(S^2)$.
4. By Ivaki's theorem (in a $C^2$-neighbourhood of the unit ball, the only solutions of $\Pi^2K=cK$ are origin-centred ellipsoids), $K_j/2\pi$ is an ellipsoid of revolution $E=\mathrm{diag}(\alpha,\alpha,\beta)B$ for large $j$.
5. But $\Pi E=\pi\,\mathrm{diag}(\alpha\beta,\alpha\beta,\alpha^2)B$ is homothetic to $E$ only if $\alpha=\beta$. This is a contradiction.

For the Banach–Mazur version [sketch]: the John ellipsoid of $K$ is an ellipsoid of revolution $E_j=\mathrm{diag}(\alpha_j,\alpha_j,\beta_j)B$. With $A_j=\mathrm{diag}(\alpha_j,\alpha_j,\beta_j)^{-1}$ we get $\Pi(A_jK_j)=c|\det A_j|A_j^{-2}(A_jK_j)$. Since $A_jK_j\to B$, this forces $\alpha_j/\beta_j\to1$, so after scaling $K_j\to B$ in Hausdorff distance. $\square$

Saroglou–Zvavitch (2017) prove convergence to the ball when the curvature density is close to constant. They point out that closeness in Banach–Mazur distance does not control the curvature. Corollary 4.2 shows that, for bodies of revolution solving (FP), an $L^p$ bound ($p>2$) on the curvature suffices, because of the smoothing built into (E).

**Remarks 4.3.**
- (i) [proved, sketch] For an arbitrary zonal generating measure $m$ solving the measure form (c), the same transfers work on distribution functions. The first round gives $C^{1/2}$ for the distribution function of $\sqrt t\,dm$ on $[0,1-\varepsilon]$. Iterating in the interior gives $C^{1-}$, then $C^{3/2-}$, hence a Hölder density and then a $C^\infty$ density on $(0,1)$. Thus every solution of revolution has $\psi\in C^\infty(0,1)$; only the endpoints need the hypothesis $\psi\in L^p$, $p>2$. At $t=0$ the exponent $\frac12$ is critical (an atom at the equator produces exactly $s^{1/2}$).
- (ii) [heuristic] Power-law blow-ups $\psi\sim t^{-\gamma}$ are excluded by exponent matching. The pole gets $(1-t)^{-2\gamma}$, which forces $\gamma=\frac12$ at the equator, and then $(1-t)^{-1}$ is not integrable.
- (iii) [open] Removing the $L^p$ ($p>2$) hypothesis: the critical case $p=2$, and general generating measures at the endpoints.

## 5. The monotone theorem

**Theorem 5.1** [proved; NEW AFAWCT]. Let $\psi\ge0$, $\psi\not\equiv0$, $\int_0^1\psi\,t^{-1/2}dt<\infty$, satisfy (E') for $s\in(0,1]$. If $A_e(\tau)=\tau^{-1}\int_0^\tau\psi$ is monotone on $(0,1]$ (in particular if $\psi$ is monotone), then $\psi=1$ a.e., so $K$ is a ball.

Geometrically, with $\hat K$ and $r(\theta)$ as in Proposition 3.3(d): if $(r(\pi/2)^2-r(\theta)^2)/\cos^2\theta$ is monotone in $\theta\in[0,\pi/2)$, then $K$ is a ball.

*Proof.* Let $m=\int_0^1\psi$. By (E') at $s=1$, $m=W(1)^2$. By (E') at $s=1-\tau$, $\tau A_e(\tau)=m-\int_\tau^1\psi=m-(1-\tau)W(1-\tau)^2$. Hence
$$A_e(\tau)-m=\frac{1-\tau}{\tau}\big(W(1)^2-W(1-\tau)^2\big)\qquad(0<\tau<1). \tag{5.1}$$
- *Case $A_e$ nondecreasing.* $W=\mathcal AA_e$ is an average of the dilates $A_e(sx)$, so $W$ is nondecreasing and $W(1-\tau)\le W(1)$. Since $W\ge0$, (5.1) gives $A_e\ge m$. But $A_e\le A_e(1)=m$. So $A_e\equiv m$, hence $\psi=m$ a.e., and (E') gives $m^2=m$, i.e. $m=1$.
- *Case $A_e$ nonincreasing.* All inequalities reverse.
- The geometric form follows because $\int_0^\tau\psi=r(\pi/2)^2-r(\theta)^2$ when $\cos^2\theta=\tau$. $\square$

**Corollary 5.2 (Lemma S under a monotonicity hypothesis)** [proved; NEW AFAWCT]. Let $Z$ be a zonoid of revolution with $\Pi Z=\mathrm{diag}(a,a,b)Z$ and absolutely continuous generating measure. Suppose the curvature function of $\mathrm{diag}(\sqrt a,\sqrt a,\sqrt b)Z$ is monotone in the polar angle of the normal, or more generally has monotone running mean $A_e$. Then $Z$ is an ellipsoid.

(Proof: Proposition 1.1 and Theorem 5.1. The curvature function of the reduced body is $4\pi^2\psi(v_3^2)$ after scaling.)

**Remark 5.3 (one-sided information is not enough)** [proved / failed].
- (5.1) gives, for every solution, $\mathrm{sign}(A_e(\tau)-m)=\mathrm{sign}(W(1)-W(1-\tau))$.
- So $W\le W(1)$ everywhere iff $A_e\ge m$ everywhere. In that case $W=\mathcal AA_e\ge m$, so $m\le1$.
- We found no contradiction from this one-sided information alone. The monotone theorem needs both directions, which monotonicity of $A_e$ supplies.

## 6. Polynomial densities and jets

**Theorem 6.1** [proved; NEW AFAWCT]. Let $\psi\not\equiv0$ be a polynomial solving (E'). Equivalently, $g$ is the restriction of a polynomial to $S^2$, or $\mu$ has a finite spherical-harmonic expansion. Then $\psi\equiv1$. No positivity is used.

*Proof.*
1. Let $\deg\psi=n$ with leading coefficient $a_n\ne0$. Then $W$ is a polynomial of degree $n$ with leading coefficient $a_nb_n$, where $b_n=\int_0^1w(x)x^ndx=\frac2\pi B(n+\frac12,\frac32)=C_n/4^n>0$ ($C_n$ the Catalan numbers).
2. So $sW^2$ has degree $2n+1$, while $\int_{1-s}^1\psi$ has degree $n+1$. Hence $n=0$.
3. Then $\psi\equiv\kappa$ with $\kappa^2=\kappa$, so $\kappa=1$.

(A zonal polynomial on $S^2$ is a polynomial in $v_3$; evenness makes it a polynomial in $v_3^2$.) $\square$

**Proposition 6.2 (jets)** [proved; NEW AFAWCT]. Let $\psi\in C^\infty[0,1]$ solve (E'), and set $a_k=\psi^{(k)}(0)/k!$ and $a'_j=(-1)^j\psi^{(j)}(1)/j!$. Then
$$a'_j=(j+1)\sum_{k+l=j}b_kb_l\,a_ka_l\qquad(j\ge0),\qquad b_k=C_k/4^k=1,\tfrac14,\tfrac18,\tfrac5{64},\dots$$
In particular:
- $\psi(1)=\psi(0)^2$;
- $\psi'(1)=-\psi(0)\psi'(0)$;
- $\psi''(1)=\frac34\psi(0)\psi''(0)+\frac38\psi'(0)^2$.

If $\psi(0)\neq0$, the jet map from $t=0$ to $t=1$ is a triangular bijection; its diagonal is $2(j+1)b_j\psi(0)$.

*Proof.* Compare the Taylor expansions at $s=0$ of $sW(s)^2=s\big(\sum b_ka_ks^k\big)^2$ and of $\int_0^s\psi(1-u)du=\sum a'_js^{j+1}/(j+1)$. $\square$

**Corollary 6.3** [proved]. For a positive smooth solution, $\psi'(0)$ and $\psi'(1)$ have opposite signs unless both vanish.

**Remark 6.4** [failed]. In the triangular-jet arguments of the $\mathbb R^4$ Busemann–Petty work, the jets at one point close up into an algebraic system that forces constancy. Here the relations only couple the jet at $t=0$ to the jet at $t=1$, and every finite jet at $t=0$ is compatible. The global information enters only as $s\to1$ (through $W(1)=\sqrt m$, $U(1)$). Jets alone cannot give Lemma S.

## 7. Numerical experiments

All runs use Chebyshev collocation in $t$ (Chebyshev points; $n=40$–$160$ coefficients) and Gauss–Jacobi quadrature for $W$ and $U$. They were run at `nice -n 10` with at most 2 threads.

**7.1 Linearization at $\psi\equiv1$** [numerical; KNOWN in substance]. The derivative of $\psi\mapsto(UW)(1-\cdot)$ at $1$ is $\frac1\pi\mathcal R$ on zonal functions, with eigenvalues $2P_{2k}(0)=2,-1,\frac34,-\frac58,\frac{35}{64},\dots$. The computed spectrum matches to $10^{-12}$ (`newton_search_n40.json`).
- $2$ is the scaling mode.
- $-1$ is the degree-2 (ellipsoid) mode.
- $|2P_{2k}(0)|<1$ for $k\ge2$.

This is consistent with the KNOWN local uniqueness near the ball: Saroglou–Zvavitch 2017; Ivaki (2017/2018, $C^2$ neighbourhoods).

**7.2 Search for solutions** [numerical].

| Method (n = 40–48) | Starts | Constant 1 | Zero | Not converged / stalled | Nonconstant |
|---|---|---|---|---|---|
| Newton on (E) | 200 | 136 | 20 | 25 | 19, all sign-changing (one spurious, unstable as $n\to2n$) |
| Levenberg–Marquardt in $\log\psi$ (positivity enforced) | 400 | 388 | – | 2 stall at residual 0.445; 10 invalid starts | **0 positive** |
| Deflated Newton | 400 | – | – | – | 2 new genuine sign-changing solutions (+2 spurious) |

Files: `newton_search_n40.json`, `positive_search.json`, `signed_solution.json`.

**7.3 Sign-changing solutions** [numerical; NEW AFAWCT]. All three satisfy the jet identity $\psi(1)=\psi(0)^2$ of Proposition 6.2, which is an independent check.

For $S_1$ and $S_2$, the first- and second-order jet identities also hold to relative accuracy $10^{-10}$–$10^{-13}$ (`code_B/jets_check.py`). For example, $S_1$ has $\psi'(0)=-148.36$ and $\psi''(1)=29567.1$.

| | $\psi(0)$ | $\psi(1)$ | sign pattern | $\int_0^1\psi$ | Bernstein $\rho$ | resolution check |
|---|---|---|---|---|---|---|
| $S_1$ | 5.070034786528 | 25.70525273661 | $<0$ exactly on $(0.129,0.793)$, min $-0.8231$ at $t\approx0.52$ | 0.84106504 | 1.685 | residual $3\cdot10^{-14}$; $n=80$ vs $160$ differ by $5.7\cdot10^{-9}$ |
| $S_2$ | −1.5250987175 | 2.3259260981 | one sign change in $(0.4,0.5)$, min $-1.904$ | 0.62822421 | 2.46 | $n=48,64,96$ agree to $10^{-11}$ (`second_signed.json`) |
| $S_3$ | −10.98846 | 120.7465 | – | – | – | stable in $n$, coefficient tail $2.4\cdot10^{-4}$ at $n=48$ |

These are fixed points of the extension of $\Pi$ to generalized zonoids ($h=\mathcal Cg$ with $g$ signed). Their principal radii $2\pi U,2\pi W$ change sign, so they are not convex.

Consequences:
- (i) Any proof of Lemma S must use positivity (or a substitute such as monotonicity) in an essential way. The polynomial theorem is the only result here that does not need it.
- (ii) The scalar equation has nonconstant real-analytic solutions. So "analytic $\Rightarrow$ ball" arguments that ignore positivity are false.

**7.4 The Jensen and AM–GM inequalities alone are insufficient** [numerical] (`jensen_pair.json`). Write $\ell=\log\psi$ and $\mathcal T=\frac1{2\pi}\mathcal R$. SLSQP finds nonconstant zonal $\ell$ with oscillation $8$ (the imposed box limit) satisfying both pointwise consequences of Theorem 2.3, $\ell\ge2\mathcal T\ell$ and $e^{\ell/2}\le\mathcal Te^{\ell}$, to $10^{-13}$.

**7.5 Lemma M bookkeeping** [numerical / symbolic]. See §9.

## 8. Routes that failed or remain conditional

- **Analytic continuation** [failed]. The plan was to track exponents of complex singularities through (E), using $\alpha(1-\zeta)=\alpha(\zeta)+\frac12$, so that analytic implies entire, which implies polynomial, which gives the ball by Theorem 6.1. $S_1$ and $S_2$ are real-analytic with finite Bernstein radius, so the plan fails. It ignores zeros of $U,W$ at singular points and non-algebraic singularities. Positivity would have to be injected.
- **Contraction** [failed]. The map $\psi\mapsto(UW)(1-\cdot)$ is order-preserving but homogeneous of degree 2, so the Hilbert projective metric only gives Lipschitz constant $2$. At the ball, the projective linearization has the neutral eigenvalue $-1$: the degree-2 mode, which reflects the ellipsoid 2-cycles of $\Pi$. So the normalized map is not a strict contraction near the ball in any norm.
- **Variational** [failed].
  - Solutions of $\Pi K=cK$ are exactly the interior critical points of the scale-invariant functional $F(\mu)=|Z(\mu)|/\langle\mathcal C\mu,\mu\rangle^{3/2}$: $\delta|Z|=2\langle\nu,h_{\Pi Z}\rangle$ and $\delta\langle\mathcal C\mu,\mu\rangle=2\langle\nu,h_Z\rangle$.
  - The ball is a saddle. Along the degree-$k$ zonal harmonic, the second variation of $\log F$ has the sign of $\lambda_k[\lambda_k(1-\frac{k(k+1)}2)-\pi]$, where $\lambda_k$ are the cosine-transform multipliers.
  - For $k=2$ ($\lambda_2=\frac\pi2$) it is negative; for $k=4$ ($\lambda_4=-\frac\pi{12}$) it is positive.
  - Checked numerically in `code_B/saddle_check.py`: second differences match the predicted coefficients $-0.15000$, $+0.0017363$, $-0.0029293$ ($k=2,4,6$) to $10^{-6}$ relative.
- **One-sided comparison** (Remark 5.3), the **Jensen pair** (7.4) and **jets** (Remark 6.4) [failed].
- **Dynamics** [proved remark; conditional conclusion].
  - The Petty functional $P(K)=|\Pi K|/|K|^2$ satisfies $P(\Pi K)\le P(K)$ (KNOWN), so it is a continuous Lyapunov function for the normalized iteration $N$ on the compact space of normalized bodies of revolution.
  - By LaSalle's principle, every $\omega$-limit set consists of (P2) solutions.
  - Together with constructor A's result that revolution (P2) solutions are cylinders or strictly convex: Lemma S for (P2) holds iff every orbit of $N$ converges to the ball or to the cylinder.
  - The cylinder repels strictly convex perturbations (paper, Prop. cyl), and all numerical orbits converge to the ball. **[conditional]** Lemma S follows from global convergence of $N$ on strictly convex bodies of revolution. We have no proof of this convergence.

## 9. Lemma M: mixed configurations

**Conventions.** We use constructor A's §3: atoms, rich lines, line parts and the diffuse part; Lemma 3.1; Theorem 3.3 (types [col_n], [np_n]).
- $E_i=e_i^\perp$, and $J_i$ is the rotation by $90^\circ$ in $E_i$.
- Mixed projection bodies: $\Pi K=\sum_{X,Y}\Pi(X,Y)$ over the summands of $K$, with $h_{\Pi(X,Y)}(u)=V(X|u^\perp,Y|u^\perp)$.
- For a unit segment direction $p$: $2\Pi(s[-p,p],Y)=4sJ_p(Y|p^\perp)$, with $h(u)=4s\,h_Y(u\times p)$.
- For a planar body $D\subset E_2$ and $u\in E_2$: $h_{2\Pi(D,Y)}(u)=4h_D(J_2u)\,h_Y(e_2)$.

How the generating measure of $\Pi K$ splits (Lemma 3.1 and its proof):
- pairs (diffuse, anything non-atomic) and pairs of planar bodies on different lines give the diffuse part $W$;
- (atom $p$, body not containing $p$) gives the line part on $p^\perp$;
- pairs inside one rich line, and (atom, atom), give atoms.

(P2) is $GL$-invariant, because $\Pi^2(AK)=|\det A|A\Pi^2K$.

**Theorem 9.1 ([col_n] is impossible)** [proved; NEW AFAWCT]. For no $n\ge2$ does a convex body of type [col_n] satisfy $\Pi^2K=cK$. Hence none satisfies $\Pi K=TK$.

*Setup.* [col_n] (Thm 3.3(c)): the diffuse part $\mu_d\ne0$; the $n$ atoms lie on a line $L\in\mathcal L_c$; and the $n$ lines of $\mathcal L_c=\mathcal R$ all pass through one atom $z_*\in L$.
- Pick another atom $p\in L$ and a line $\ell\in\mathcal L_c\setminus\{L\}$.
- Apply $A\in GL(3)$ with $Az_*\parallel e_1$, $Ap\parallel e_2$, $A\ell=E_2=\mathrm{span}(e_1,e_3)$; then $L=E_3$. Write
  $$K=Z+C+D+\textstyle\sum_mD_m+s_1I_1+s_2I_2+\sum_ks_kI_{p_k}.$$
- Here:
  - $Z$ is strictly convex (diffuse part);
  - $C\subset E_3$, $D\subset E_2$ and $D_m\subset\ell_m$ are 2-dimensional planar bodies, where $\ell_m=\mathrm{span}(e_1,\hat w_m)$, $\hat w_m=(0,\cos\phi_m,\sin\phi_m)$, are the other $n-2$ lines;
  - $I_1=[-e_1,e_1]$ and $I_2=[-e_2,e_2]$, and the remaining $n-2$ atoms $p_k\in E_3$ give segments $s_kI_{p_k}$;
  - $\eta_2=h_Z(e_2)$, $H_2=h_K(e_2)$, $\delta_3=h_D(e_3)>0$.

*Structure of $\Pi K$.*
- Atoms: at the poles of rich lines, all lying on $E_1$: $e_3$ with mass $a_3=|C+s_1I_1+s_2I_2+\sum s_kI_{p_k}|$, $e_2$ with mass $a_2=|D+s_1I_1|$, and $n_m=e_1\times\hat w_m$ with mass $a_m=|D_m+s_1I_1|$.
- Line parts:
  - $G_1=4s_1J_1(Z|E_1)\subset E_1$, because every rich line passes through $e_1$;
  - $G_2=2\Pi(s_2I_2,Z+D+\sum D_m)\subset E_2$;
  - $G_k=2\Pi(s_kI_{p_k},Z+D+\sum D_m)\subset p_k^\perp$.
- Diffuse part $W\supseteq\Pi Z$ (as a Minkowski summand).
- The only rich line of $\Pi K$ through its atom $e_2$ is $E_1$: $e_2\notin E_2$, and $e_2\notin p_k^\perp$ because $p_k\nparallel e_1$.

So by Lemma 3.1(2), the line part of $\Pi^2K$ on $E_2$ is $4a_2J_2\big((W+G_2+\sum G_k)|E_2\big)$. The line part of $cK$ on $E_2$ is $cD$. By uniqueness of the decomposition,
$$(W+G_2+\textstyle\sum G_k)|E_2=\kappa_2J_2D,\qquad\kappa_2=c/(4a_2). \tag{9.1}$$

*Direct computation.* The terms of $W+G_2+\sum G_k$ involving $D$ add up to $2\Pi(D,\,Z+C+\sum D_m+s_2I_2+\sum s_kI_{p_k})$. On $E_2$ its support function is $4h_D(J_2u)\cdot H_2$; note $h_D(e_2)=0=\langle e_1,e_2\rangle$. Hence
$$(W+G_2+\textstyle\sum G_k)|E_2=4H_2J_2D+A_2,\qquad A_2\supseteq(\Pi Z)|E_2\neq\{0\}.$$
With (9.1), $(\kappa_2-4H_2)h_{J_2D}=h_{A_2}\ge0$ and $\not\equiv0$. Since $h_{J_2D}>0$ on $E_2\setminus0$, this gives $\kappa_2>4H_2$.

*Evaluation at $e_2$.* From $\Pi^2K=cK$, $cH_2=h_{\Pi^2K}(e_2)=|\Pi K|E_2|$. Now $\Pi K|E_2=\kappa_2J_2D+X[-e_3,e_3]$, where:
- $G_1|E_2$ is a segment along $e_3$ of half-length $h_{G_1}(e_3)=4s_1\eta_2$;
- $n_m|E_2=\langle n_m,e_3\rangle e_3$;
- $e_2|E_2=0$.

Hence $X=4s_1\eta_2+a_3+\sum_ma_m|\cos\phi_m|$. With $a_3=|A'|+4s_1h_{A'}(e_2)$, where $A':=C+s_2I_2+\sum s_kI_{p_k}$, and $a_m|\cos\phi_m|-4s_1h_{D_m}(e_2)=|\cos\phi_m||D_m|$:
$$X=|A'|+4s_1H_2+\textstyle\sum_m|\cos\phi_m||D_m|.$$
The area formula gives $|\Pi K|E_2|=\kappa_2^2|D|+4X\kappa_2\delta_3$. Using $c=4a_2\kappa_2$ and $a_2=|D|+4s_1\delta_3$, the evaluation equation becomes (checked symbolically in `code_B/lemma_m_algebra.py`)
$$(\kappa_2-4H_2)|D|=-4\delta_3\Big(|A'|+\textstyle\sum_m|\cos\phi_m||D_m|\Big)<0,$$
because $|A'|\ge|C|>0$. This contradicts $\kappa_2>4H_2$. $\square$

**Corollary 9.2** [proved; NEW AFAWCT]. Let $K\subset\mathbb R^3$ satisfy $\Pi K=TK$, with finitely many atoms in its generating measure. Then $K$ is strictly convex, a linear image of a prism, or of type [np_n] with $n\ge3$. (Constructor A, Corollary 3.6, plus Theorem 9.1.)

**Numerical check** [numerical] (`code_B/lemma_m_check.py`). For $n=2$ the direct-computation identity is checked on test bodies $K=rB^3+C+D+s_1I_1+s_2I_2$ (discs $C\subset E_3$, $D\subset E_2$). For $u\in E_2$:
$$|K|u^\perp|-h_{G_1}(u)-a_3|u_3|=|Z|u^\perp|+2V(Z|u^\perp,C|u^\perp)+4H_2h_D(J_2u)+4s_2h_Z(J_2u)=\pi r^2+r\,\mathrm{per}(C|u^\perp)+4H_2R_D+4s_2r,$$
where $Z=rB^3$ and $D$ has radius $R_D$. The analogous $E_3$ identity is also checked. The discrepancy is $5.3\cdot10^{-4}$, $1.3\cdot10^{-4}$, $3.3\cdot10^{-5}$ for $4\cdot10^4$, $1.6\cdot10^5$, $6.4\cdot10^5$ angular nodes. It decreases linearly, which is the discretization error at kinks, so the identity is exact in the limit.

**Proposition 9.3 ([np_n], necessary conditions)** [proved; NEW AFAWCT]. Let $K$ be of type [np_n], $n\ge3$: atoms $p_1,\dots,p_{n-1}$ on $L$, one atom $q\notin L$, and $\mathcal L_c$ the $n$ lines they span. Suppose $\Pi^2K=cK$. Then for every line $\ell=q\vee p_i$ with planar summand $D_\ell$ and segments $s_q[-q,q]$, $s_i[-p_i,p_i]$ (unit $q,p_i$):
$$\kappa_\ell>4h_K(\mathrm{pole}\,\ell)\quad\text{(in the normalized coordinates below)},\qquad |D_\ell|<|s_q[-q,q]+s_i[-p_i,p_i]|=4s_qs_i|q\times p_i|.$$
The area inequality is affine invariant. For [np_3] (a triangle), every planar summand $C_{ij}$ satisfies $|C_{ij}|<4s_is_j|p_i\times p_j|$.

*Proof.*
1. Normalize $q=e_3$, $p_i=e_1$, and a second atom of $L$ to $e_2$. Then $L=E_3$, $\ell=E_2$, $q\vee e_2=E_1$, and $D=D_\ell\subset E_2$.
2. The rich lines of $\Pi K$ through its atom $e_2$ are $L$ and $E_1$. The same matching as in Theorem 9.1 gives $(W+G_2+\sum G_k)|E_2=\kappa_2J_2D=4H_2J_2D+A_2$, so $\kappa_2>4H_2$.
3. Now $\Pi K|E_2=\kappa_2J_2D+X_3[-e_3,e_3]+X_1[-e_1,e_1]$, with $X_3=|A|+4s_1H_2$ and $X_1=X_1'+4s_qH_2$. Here:
   - $A=C+s_2I_2+\sum s_kI_{p_k}$;
   - $X_1'=|D'|+4s_2h_{D'}(e_3)+\sum_k\frac{|\langle p_k,e_2\rangle|}{|p_k|}\big(|D_k|+4s_k|p_k|h_{D_k}(e_3)\big)>0$;
   - $D'\subset E_1$ and $D_k\subset\mathrm{span}(e_3,p_k)$ are the other planar summands.
4. Evaluate at $e_2$, using $c=4a_2\kappa_2$ and $a_2=|D|+4s_1\delta_3+4s_q\delta_1+4s_1s_q$ with $\delta_j=h_D(e_j)$. This gives (symbolically checked)
   $$(\kappa_2-4H_2)(\kappa_2|D|-16s_1s_qH_2)=-\big(4\kappa_2\delta_3|A|+4\kappa_2\delta_1X_1'+4X_1'|A|+16s_1H_2X_1'+16s_qH_2|A|\big)<0.$$
5. Hence $\kappa_2|D|<16s_1s_qH_2$, and $|D|<16s_1s_qH_2/\kappa_2<4s_1s_q$. $\square$

**Status of [np_n]** [open]. Unlike [col_n], the extra atom $q$ adds the rectangle term $4s_1s_q$ to $a_2$, and the sign argument then gives only an inequality. Excluding [np_n] needs further equations, for instance the atom-mass matching $\nu(\{\pm\mathrm{pole}\,\ell\})=c\,s_\ell$ combined with evaluations at the other face normals. We did not complete this.

## 10. Novelty table

| Result | Tag | Novelty |
|---|---|---|
| Reduction to $\Pi K=cK$ (Prop. 1.1) | proved | KNOWN (elementary; $GL$-covariance) |
| Curvature tensor of a zonoid (Lemma 2.1), (★★) | proved | KNOWN in substance (Goodey–Weil trace formula; Mielke–Sulz 2026 eigenvalues $\alpha_g$, $\alpha_g+t\alpha_g'$) |
| Jensen inequality, $\int\log f\le0$ (Thm 2.3) | proved | NEW AFAWCT |
| $\langle f^{3/4}\rangle\le1\le\langle f\rangle$ (Rem. 2.4) | proved | combination of KNOWN inequalities (Minkowski; affine isoperimetric; Mielke–Sulz 2026) |
| Scalar equation (E)/(E'), shadow = flux form (Thm 3.2, Prop. 3.3) | proved | NEW AFAWCT |
| Regularity for densities in $L^p$, $p>2$ (Thm 4.1) | proved | NEW AFAWCT |
| Lemma S for $L^p$-bounded ($p>2$) curvature near the ball in Banach–Mazur distance (Cor. 4.2) | proved (uses Ivaki's $C^2$ theorem) | NEW AFAWCT (upgrades the $C^2$ / $L^\infty$-curvature neighbourhoods of Ivaki and Saroglou–Zvavitch to Hausdorff neighbourhoods plus a curvature bound, for bodies of revolution) |
| Monotone theorem, Corollary 5.2 | proved | NEW AFAWCT |
| Polynomial theorem (Thm 6.1) | proved | NEW AFAWCT |
| Jet recursion, sign rule (Prop. 6.2) | proved | NEW AFAWCT |
| Linearization $\frac1\pi\mathcal R$, eigenvalues $2P_{2k}(0)$ | proved/numerical | KNOWN in substance; local uniqueness KNOWN (Saroglou–Zvavitch 2017; Ivaki 2017/18) |
| Sign-changing analytic solutions $S_1,S_2,S_3$ | numerical | NEW AFAWCT |
| No positive nonconstant solution | numerical | consistent with the first pass (paper §numrev) |
| Ball is a saddle of $F$; failure of contraction, jets, analytic route | failed | NEW AFAWCT (negative results) |
| Lyapunov/LaSalle reformulation | proved remark | KNOWN in substance (monotonicity of $P$: Petty, Schneider; used by Saroglou–Zvavitch) |
| [col_n] excluded, $n\ge2$ (Thm 9.1) | proved | NEW AFAWCT (extends constructor A, Thm 3.5) |
| [np_n] area conditions (Prop. 9.3) | proved | NEW AFAWCT |

**Novelty searches** (web; titles and abstracts, plus full text where accessible).
- Mielke–Sulz 2026 (Petty's conjectured projection inequality for bodies of revolution): they have the eigenvalue formulas but not the fixed-point equation (E) or its consequences.
- Saroglou–Zvavitch 2017 (iterations of $\Pi$; local results near the ball).
- Ivaki (projection-body fixed points near the ball; $C^2$ stability).
- Petty 1971 (Euler–Lagrange equation $\Pi^2K=cK$ of $P$).
- Weil 1971 (polytopes).
- Goodey–Weil (cosine/Radon transform identities).
- Projection bodies of bodies of revolution: nothing beyond the above.
- A web page dated September 2026 describes a preprint claiming Petty's conjecture in dimensions $\ge4$; we have not verified it, and it does not address fixed points of $\Pi$.

We found no source containing (E), the monotone or polynomial theorems, the Jensen inequality, or the exclusion of [col_n].

## 11. Smallest missing lemma

**Lemma S\* (reverse Jensen).** *If $\psi\in C^\infty[0,1]$ is positive and $\psi(1-s)=U(s)W(s)$ on $[0,1]$, then*
$$\int_0^1\log\psi(t)\,\frac{dt}{\sqrt t}\ \ge\ 0 .$$

**Why it suffices.**
- $\int_0^1\log\psi\,t^{-1/2}dt=\frac1{2\pi}\int_{S^2}\log g\,d\sigma$, and for the normalized body $g$ is the curvature function up to the factor $4\pi^2$, which is removed by passing to $\hat K$.
- So S\* is the reverse of Theorem 2.3, which therefore holds with equality, forcing the ball.
- With Theorem 4.1 and Proposition 1.1, S\* gives Lemma S for every zonoid of revolution with generating density in $L^p$, $p>2$.
- Removing the $L^p$ hypothesis needs the endpoint regularity of Remark 4.3(iii).

**What a proof must use.**
- Positivity in an essential way. Without it, the equation has the nonconstant solutions $S_1$–$S_3$ (§7.3), and the two pointwise inequalities of Theorem 2.3 alone are insufficient (§7.4).
- The full nonlocal coupling of the poles to the equator.

**Alternative sufficient lemmas.**
- The running mean $\tau^{-1}\int_0^\tau\psi$ of a positive solution is monotone (Theorem 5.1).
- $\langle f^{\alpha_0}\rangle\ge1$ for some $\alpha_0<3/4$ (Remark 2.4).

**For Lemma M.** What remains is the exclusion of [np_n], $n\ge3$. By Proposition 9.3, a counterexample would need every planar summand on a line through $q$ to be smaller than the parallelogram of its two segments.
