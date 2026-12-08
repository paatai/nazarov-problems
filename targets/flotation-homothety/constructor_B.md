# Constructor B — flotation-homothety (N123, second pass): Problem `prob:local`

Second pass, 2026-12-08. Target: Problem `prob:local` of `paper/flotation-homothety/main.tex` (line 541):

> Are there $m\ge2$, $\gamma>0$ and $\varepsilon>0$ such that every origin-symmetric convex body $K$ with $K^D=\lambda K$ for some
> $D\in(\frac12-\varepsilon,\frac12)$ and $\lambda>0$, and with $\|h_{AK}-1\|_{C^m}<\gamma$ for some $A\in GL(2)$, is an ellipse?

Tags: **[proved]** = complete proof written in this file by this constructor, *not yet audited* (by `targets/ROLES.md` nothing counts
as proved until a hostile audit and a blind reconstruction both rate it VALID); **[conditional on X]**; **[numerical]** = evidence
only, used in no proof; **[failed]**. Scratch code: `code_B/` (outputs `*.txt`).

---

## 0. Summary

**Verdict: Problem `prob:local` has a positive answer, with $m=9$, $\varepsilon=\frac1{25}$ and an absolute $\gamma>0$ [proved;
unaudited].**

**Theorem B.**
- **(a)** Let $K$ be an origin-symmetric convex body with $h_K=1+f$, where $f\in C^9(\mathbb T)$, $\hat f_0=\hat f_{\pm2}=0$ and
  $\|f\|_{C^9}\le\Gamma_0:=2\cdot10^{-6}$. If $K^D=\lambda K$ for some $D\in(0,\frac12)$ and $\lambda\in(0,\frac15]$, then $K=B$.
- **(b)** There is an absolute constant $\gamma>0$ such that every origin-symmetric convex body $K$ with $K^D=\lambda K$ for some
  $D\in(\frac{12}{25},\frac12)$ and $\lambda>0$, and with $\|h_{AK}-1\|_{C^9}<\gamma$ for some $A\in GL(2)$, is an ellipse.
  One can take $\gamma=\min\{0.06,\ \Gamma_0/C_9\}$, where $C_9$ is the absolute constant of the normalisation Lemma B5.

**Corollaries [proved, given Theorem B].**
- **(C1)** Take $m=9$ in Corollary `cor:compact`: let $\alpha\in(0,1]$, $0<r\le R$, $M'>0$, and let $\mathcal C$ be the class of
  origin-symmetric convex bodies with $rB\subset K\subset RB$ and $\|h_K\|_{C^{9,\alpha}}\le M'$. Then there is $\varepsilon>0$ such
  that every $K\in\mathcal C$ with $K^D=\lambda K$ for some $D\in(\frac12-\varepsilon,\frac12)$ and $\lambda>0$ is an ellipse.
- **(C2)** Combined with [ANRSY, Thm 1.1]: for every $D_0\in(0,\frac12)$ there is $\gamma(D_0)>0$ such that every origin-symmetric
  $K$ with $K^D=\lambda K$ for some $D\in[D_0,\frac12)$ and $\lambda>0$, and with $\|h_{AK}-1\|_{C^9}<\gamma(D_0)$ for some
  $A\in GL(2)$, is an ellipse. The neighbourhood is uniform up to $D=\frac12$, which is what [ANRSY]'s method does not give
  (paper, Remark `rem:multipliers`).

**Mechanism.** The obstruction is recorded in constructor A §7 ("Lemma L\*") and in the paper's Remark `rem:multipliers`. On the
Fourier modes $k\equiv2\pmod 4$, the linearisation of $\Phi_\lambda$ at the disc has multiplier $m_k\asymp\lambda^2k^2$ (for
$k\lambda\lesssim1$; this is [ANRSY]'s $\mu_k\asymp\lambda^3$ in another normalisation). The quadratic remainder of $\Phi_\lambda$,
however, is $O(\|f\|^2)$ with no factor $\lambda^2$ (numerically confirmed, §11). The implicit-function argument therefore gives only
$\|f\|\lesssim\lambda^{-2}\|f\|^2$. The proof below avoids that division by $\lambda^2$. It rests on three exact facts.
1. **An exact $\lambda^2$ factorisation:** $\Phi_\lambda-\Phi_0=\lambda^2\mathcal E_\lambda$ with
   $\mathcal E_\lambda(h)(\theta)=\frac14\int_0^{h(\theta)}(h(\theta)-\sigma)^2\,\partial_u^2\ell(\theta,\lambda\sigma)\,d\sigma$. The
   map $h\mapsto\mathcal E_\lambda(h)$ is $C^2$ along segments, with bounds uniform in $\lambda\in(0,\frac15]$, and $\mathcal E_0=\Psi_2$
   (Lemma B3).
2. **A sign condition and an integral identity:** for a solution, $\Phi_0=c-\lambda^2\mathcal E_\lambda$. Lemma `lem:FFpsi`
   ($\Phi_0\circ\psi\le\Phi_0$) then gives $\mathcal G:=\mathcal E_\lambda\circ\psi-\mathcal E_\lambda\ge0$. The substitution
   $t=\psi(\theta)$ gives the identity $\int_0^\pi\mathcal G\,\psi'=\int_0^\pi\mathcal E_\lambda\,(1-\psi')$, whose right side is
   quadratic in $f$. A nonnegative function with quadratically small integral has quadratically small Fourier coefficients (Lemma B4).
3. **Multipliers uniform in $\lambda$:**
   - On $k\equiv2\pmod4$, the linear part of $\mathcal G$ at the disc is $-\frac{2m_k}{\lambda^2}\hat f_k$, and
     $\frac{m_k}{\lambda^2}\ge\frac{16}{\pi^2}$ for all $\lambda\in(0,\frac12]$ and $|k|\ge6$.
   - On $k\equiv0\pmod4$, the equation $\Phi_\lambda\equiv c$ itself is uniformly non-degenerate: $m_k\ge\frac{\sqrt3}2-\frac13$
     (Lemma B1).

Hence, after a normalisation that kills $\hat f_0,\hat f_{\pm2}$ (Lemma B5), every Fourier coefficient satisfies
$|\hat f_k|\le1416\,\|f\|_{C^3}^2$ with a constant independent of $\lambda$. Interpolating $C^3$ between this $\ell^\infty$ bound and
$C^9$ (Lemma B6) then forces $f=0$. In words: the paper proves its Theorem 1.1 by handling the $\psi$-odd part of the equation with
Lemma `lem:FFpsi` *in the limit* $\lambda\to0$. Here that is done quantitatively at positive $\lambda$, and dividing by $\lambda^2$
*before* linearising removes the degeneracy.

**Not claimed / remaining gaps (§12).**
- The value $m=9$ is not optimal. Problem `prob:local` with $m=2$ (equivalently: no non-elliptic solutions converging to an ellipse
  in $C^2$) is **not** proved here.
- Not proved: solutions with non-smooth Radon limits, such as the hexagon.
- Not proved: Question (Q) for a single $D$ without closeness assumptions.

---

## 1. Step 0: openness re-check [done]

Searched on 2026-12-08:
- the arXiv API with `all:"homothety conjecture"` and with `all:flotation OR all:"floating body" OR all:"floating bodies"`, both
  sorted by submission date;
- two web searches (homothety conjecture / body of flotation / origin-symmetric / $D\to\frac12$ / Radon curve / polar intersection
  body, 2026).

Nothing newer than 2026-12-06 on this question was found. The newest relevant items are already cited in the paper: [FRSY]
(arXiv 2610.10229, 2026-10-07), [ANRSY] (journal version, online 2025-12-09) and [Za] (arXiv 2507.11850). Newer floating-body
items (arXiv 2611.24618, gravitational illumination bodies; 2611.18381, the Ulam floating body problem; 2611.16052; 2611.11309)
concern different problems. Problem `prob:local` is open as far as this check can tell. Proceeding.

---

## 2. Facts used from the paper (exact statements, with hypotheses)

Notation as in the paper:
- $e(\theta)=(\cos\theta,\sin\theta)$ and $e'(\theta)=e(\theta+\frac\pi2)$;
- $h=h_K$ is the support function and $\rho=\rho_K$ the radial function;
- $\ell(\theta,u)=\mathrm{vol}_1(K\cap\{\langle x,e(\theta)\rangle=u\})$;
- $\|g\|=\sup|g|$ and $\|g\|_{C^m}=\sum_{j\le m}\|g^{(j)}\|$;
- $B$ is the unit disc and $\mathsf r=h+h''$.

For an origin-symmetric body, $h$ is $\pi$-periodic.

- **(P0) Affine invariance** (paper, §1.1): $(AK)^D=A(K^D)$ for $A\in GL(2)$.
- **(P1) Proposition `prop:reform`.** Let $K$ be an origin-symmetric convex body. For $\lambda\in(0,1]$ put
  $\Phi_\lambda(\theta)=\frac12\int_0^{h(\theta)}\ell(\theta,\lambda v)\,dv$ and $\Phi_0(\theta)=\frac12h(\theta)\ell(\theta,0)
  =h(\theta)\rho(\theta+\frac\pi2)$. For $D\in(0,\frac12)$ and $\lambda>0$: $K^D=\lambda K$ iff $\lambda<1$ and
  $\Phi_\lambda\equiv c:=\frac{(1/2-D)|K|}{2\lambda}$.
- **(P2) Proposition `prop:limit`(b).** If $K$ is origin-symmetric, $rB\subset K\subset RB$, and $K^D=\lambda K$ with
  $D\in(0,\frac12)$ and $\lambda>0$, then $\frac{r^2}{\pi R^2}\lambda\le\frac12-D$.
- **(P3) Fact (S3).** If $g\in C^2(\mathbb T)$ is positive and $g+g''\ge0$, then $g$ is the support function of a convex body.
  (If $g$ is $\pi$-periodic, that body is origin-symmetric, since $h_{-L}(\theta)=h_L(\theta+\pi)$.)
- **(P4) The class $\mathcal K(r,R,\mathsf r_-,\mathsf r_+)$ and (K1)–(K3).** This is the set of origin-symmetric $K$ with
  $h\in C^2(\mathbb T)$, $r\le h\le R$ and $\mathsf r_-\le\mathsf r\le\mathsf r_+$. For such $K$:
  - $x(\beta)=h(\beta)e(\beta)+h'(\beta)e'(\beta)$ parametrises $\partial K$, and $x'=\mathsf r e'$;
  - $\psi(\theta)$ is the normal angle at $y(\theta)=\rho(\theta+\frac\pi2)e'(\theta)$;
  - $\psi$ is $C^1$ and increasing (it equals $\phi^{-1}(\cdot+\frac\pi2)$ with $\phi$ an increasing $C^1$ diffeomorphism), and
    $\psi(\theta+\pi)=\psi(\theta)+\pi$.
- **(P5) Lemma `lem:chord`.** Let $K\in\mathcal K$, $\theta\in\mathbb R$, $|u|<h(\theta)$.
  - There is a unique $\beta_+(\theta,u)\in(\theta,\theta+\pi)$ such that $x(\beta_+)=ue(\theta)+b(\theta,u)e'(\theta)$ is the endpoint
    of the chord at level $u$ with the larger $e'(\theta)$-coordinate. It is the unique root in $(\theta,\theta+\pi)$ of
    $\langle x(\beta),e(\theta)\rangle=u$; the left side is strictly decreasing there, with derivative
    $-\mathsf r(\beta)\sin(\beta-\theta)$.
  - $\ell(\theta,u)=b(\theta,u)+b(\theta,-u)$.
  - $\partial_ub=-\cot(\beta_+-\theta)$ and $\partial_u^2b=-1/(\mathsf r(\beta_+)\sin^3(\beta_+-\theta))$.
  - $\beta_+(\theta,0)=\psi(\theta)$.
  - The proof gives $\min h\le|u|+(\max h)\sin(\beta_+-\theta)$, i.e. $\sin(\beta_+-\theta)\ge(\min h-|u|)/\max h$.
- **(P6) Lemma `lem:FFpsi`.** For $K\in\mathcal K$ and $F=\Phi_0(K)$: $F(\psi(\theta))\le F(\theta)$ for every $\theta$.
- **(P7) Lemma `lem:psi2`** (used only in a remark): $\Psi_2(K)=\frac1{12}h^3\partial_u^2\ell(\cdot,0)$.
- **(P8) Corollary `cor:compact`.** Let $m\ge2$, $\alpha\in(0,1]$, $0<r\le R$, $M>0$, and let $\mathcal C$ be the class of
  origin-symmetric convex bodies with $rB\subset K\subset RB$ and $\|h_K\|_{C^{m,\alpha}}\le M$. For every $\eta>0$ there is
  $\varepsilon>0$ such that if $K\in\mathcal C$ and $K^D=\lambda K$ with $D\in(\frac12-\varepsilon,\frac12)$ and $\lambda>0$, then
  $\|h_K-h_E\|_{C^m}<\eta$ for some ellipse $E$ centred at the origin.
- **(P9) The reduction paragraph after Problem `prob:local`.** Let $E=TB$ with $T$ symmetric positive definite, $rB\subset K\subset RB$
  and $\|h_K-h_E\|_{C^m}<\eta\le\frac r2$. Then $\|h_{T^{-1}K}-1\|_{C^m}\le C(m,r,R)\|h_K-h_E\|_{C^m}$.
- **(P10) [ANRSY, Theorem 1.1]** (as quoted in the paper, line 70, and checked against the journal version on 2026-12-08). For every
  compact interval $I\subset(0,\frac12)$ there exists $\gamma>0$ such that if $K^D=\lambda K$ for some $D\in I$ and $\lambda>0$, $K$
  is origin-symmetric, and $(1-\gamma)B\subset K\subset(1+\gamma)B$, then $K$ is an ellipse.

Nothing else from the paper is used. In particular, Theorem `thm:main` is not used.

---

## 3. Conventions and standing assumptions

- **Fourier coefficients.** $\hat g_k=\frac1{2\pi}\int_0^{2\pi}g(\theta)e^{-ik\theta}d\theta$. If $g$ is $\pi$-periodic, then
  $\hat g_k=0$ for odd $k$ and $\hat g_k=\frac1\pi\int_0^\pi g\,e^{-ik\theta}d\theta$, so
  $$|\hat g_k|\le\tfrac1\pi\|g\|_{L^1(0,\pi)}\le\|g\| .\tag{3.1}$$
- **Shift.** $(Tg)(\theta):=g(\theta+\frac\pi2)$, so $\widehat{(Tg)}_k=i^k\hat g_k$. For even $k$, $i^k=+1$ if $k\equiv0$ and $i^k=-1$
  if $k\equiv2\pmod 4$.
- **The disc.** For $h\equiv1$: $\ell(\theta,u)=2\sqrt{1-u^2}$, $\beta_+(\theta,u)=\theta+\arccos u$, $\psi_0(\theta)=\theta+\frac\pi2$
  and $\Phi_0\equiv1$.
- **(SA) Standing assumptions.**
  - $f\in C^4(\mathbb T)$ is real and $\pi$-periodic, with $\|f\|_{C^4}\le\eta_0:=\frac1{10}$; write $a_j:=\|f\|_{C^j}$, so
    $a_0\le a_1\le\dots\le a_4\le\frac1{10}$.
  - For $s\in I:=(-\frac14,\frac54)$ put $h_s:=1+sf$, $\mathsf r_s:=h_s+h_s''=1+s\,\mathsf r_f$ with $\mathsf r_f:=f+f''$, and let
    $K_s$ be the body with $h_{K_s}=h_s$.
  - $\lambda\in(0,\lambda_0]$ with $\lambda_0:=\frac15$, and $u_0:=\lambda_0\rho_+=\frac{11}{50}$.
  - Note $|\mathsf r_f^{(j)}|\le a_{j+2}$ for $j=0,1,2$.

**Lemma B0 (the segment stays in the class) [proved].**
- (i) For $s\in I$: $\|h_s-1\|_{C^4}\le\frac18$. Hence $h_s,\mathsf r_s\in[\frac78,\frac98]$, and $K_s$ exists, is origin-symmetric and
  lies in $\mathcal K(\frac78,\frac98,\frac78,\frac98)$.
- (ii) For $s\in[0,1]$: $h_s,\mathsf r_s\in[\rho_-,\rho_+]:=[\frac9{10},\frac{11}{10}]$ and $|s\,\mathsf r_f'|,|s\,\mathsf r_f''|,|h_s'|\le\kappa:=\frac1{10}$.

*Proof.* We have $|s|\,\|f\|_{C^4}\le\frac54\cdot\frac1{10}=\frac18$. Then $|h_s-1|\le|s|a_0$, $|\mathsf r_s-1|\le|s|(|f|+|f''|)\le|s|a_2$,
$|h_s'|\le|s|a_1$, and $|s\mathsf r_f^{(j)}|\le|s|a_{j+2}$. By (P3), $h_s$ is a support function: it is positive, $C^2$, and has
$h_s+h_s''=\mathsf r_s>0$. It is $\pi$-periodic, so $K_s=-K_s$. $\square$

---

## 4. Lemma B1: the multipliers [proved]

For $\lambda\in(0,1)$ and even $k\ne0$ put
$$m_k(\lambda):=\sqrt{1-\lambda^2}-\frac{\sin(k\arccos\lambda)}{k\lambda},\qquad\beta:=\arcsin\lambda\in(0,\tfrac\pi2).$$

**(a) Form.** $m_k=\cos\beta+(-1)^{k/2}\frac{\sin k\beta}{k\sin\beta}$. So $m_k=\cos\beta-\frac{\sin k\beta}{k\sin\beta}$ for
$k\equiv2$, $m_k=\cos\beta+\frac{\sin k\beta}{k\sin\beta}$ for $k\equiv0\pmod 4$, $m_{-k}=m_k$, and $m_{\pm2}=0$.

*Proof.* $\arccos\lambda=\frac\pi2-\beta$. For even $k$, $\sin(k(\frac\pi2-\beta))=-\cos(\frac{k\pi}2)\sin k\beta=-(-1)^{k/2}\sin k\beta$,
and $\sqrt{1-\lambda^2}=\cos\beta$, $\lambda=\sin\beta$. Then $m_{\pm2}=\cos\beta-\frac{2\sin\beta\cos\beta}{2\sin\beta}=0$. $\square$

(This is [ANRSY]'s multiplier up to a factor: $m_k=\frac{\cos\beta}{\sin\beta}\mu_k(\alpha)$ with $\alpha=\frac\pi2-\beta$; compare
Remark `rem:multipliers`.)

**(b) Lower bounds.** Let $0<\lambda\le\frac12$, so that $0<\beta\le\frac\pi6$.
$$m_k\ge c_0:=\tfrac{\sqrt3}2-\tfrac13>0.53\quad(k\equiv0\bmod4,\ k\ne0),\qquad m_k\ge c_m\lambda^2,\ \ c_m:=\tfrac{16}{\pi^2}>1.62\quad(k\equiv2\bmod4,\ |k|\ge6).$$

*Proof.* By evenness take $k>0$. Two facts:
- On $[0,\frac\pi6]$, $\sin\beta\ge\frac3\pi\beta$ (concavity of $\sin$ on $[0,\pi]$; equality at $0$ and $\frac\pi6$). So $k\beta>\pi$
  implies $k\sin\beta>3$.
- $\cos\beta\ge\frac{\sqrt3}2$.

*$k\equiv0$.* If $k\beta\le\pi$, then $\sin k\beta\ge0$ and $m_k\ge\cos\beta\ge\frac{\sqrt3}2$. If $k\beta>\pi$, then
$m_k\ge\cos\beta-\frac1{k\sin\beta}>\frac{\sqrt3}2-\frac13$.

*$k\equiv2$, $k\ge6$.* Write $\mathrm{sinc}\,x=\frac{\sin x}x$, so that
$m_k=\frac{k\beta}{k\sin\beta}\,[\mathrm{sinc}(2\beta)-\mathrm{sinc}(k\beta)]$; this is the identity
$k\sin\beta\cos\beta=\frac k2\sin2\beta=k\beta\,\mathrm{sinc}(2\beta)$.
- *Case $k\beta\le\pi$.* We have $-\mathrm{sinc}'(x)=\frac{\sin x-x\cos x}{x^2}=\frac1{x^2}\int_0^xt\sin t\,dt$, because
  $(\sin x-x\cos x)'=x\sin x$. Next, $g(x):=x^{-3}\int_0^xt\sin t\,dt=\int_0^1\sigma^2\,\mathrm{sinc}(x\sigma)\,d\sigma$ (substitute
  $t=x\sigma$) is non-increasing on $(0,\pi]$, since $\mathrm{sinc}$ is decreasing on $[0,\pi]$. Hence $g(x)\ge g(\pi)=\pi^{-2}$, i.e.
  $-\mathrm{sinc}'(x)\ge x/\pi^2$ on $(0,\pi]$. Integrating over $[2\beta,k\beta]\subset(0,\pi]$ gives
  $\mathrm{sinc}(2\beta)-\mathrm{sinc}(k\beta)\ge\frac{(k^2-4)\beta^2}{2\pi^2}$. As $\beta\ge\sin\beta=\lambda$ and $k^2-4\ge32$,
  $m_k\ge\frac{(k^2-4)\beta^2}{2\pi^2}\ge\frac{16}{\pi^2}\lambda^2$.
- *Case $k\beta>\pi$.* Here $m_k\ge\cos\beta-\frac1{k\sin\beta}>\frac{\sqrt3}2-\frac13>0.53\ge2.1\lambda^2\ge\frac{16}{\pi^2}\lambda^2$.
  $\square$

[numerical] On a grid with $\lambda\in[10^{-4},\frac12]$ (4000 points) and $k\le4000$: $\min m_k/(16\lambda^2/\pi^2)=1.83$ for
$k\equiv2$, $k\ge6$, and $\min m_k/c_0=1.22$ for $k\equiv0$ (`code_B/check_linear.txt`, item 3).

**(c) First variations at the disc.** Let $f$ satisfy (SA) (§3) and $h_s=1+sf$. Then, for $\lambda\in(0,\lambda_0]$,
$$\partial_s\Phi_\lambda(h_s)\big|_{s=0}=L_\lambda f,\qquad (L_\lambda f)(\theta)=\sqrt{1-\lambda^2}\,f(\theta)+\frac12\int_0^1\frac{f(\theta+\arccos\lambda v)+f(\theta-\arccos\lambda v)}{\sqrt{1-\lambda^2v^2}}\,dv,$$
$$\partial_s\Phi_0(h_s)\big|_{s=0}=f+Tf,\qquad \widehat{(L_\lambda f)}_k=m_k\hat f_k,\qquad\widehat{(f+Tf)}_k=(1+i^k)\hat f_k .$$

*Proof.* The formula for $\partial_s\Phi_\lambda$ is Lemma B3(d) below with $s=0$, using:
- $\ell(\theta,\lambda)=2\sqrt{1-\lambda^2}$ for the disc;
- $\partial_s\ell(\theta,u)|_{s=0}=\frac{f(\theta+\arccos u)+f(\theta+\pi-\arccos u)}{\sqrt{1-u^2}}$, from Lemma B2(c) with
  $\beta_+(\theta,\pm u)=\theta+\arccos(\pm u)$, $\arccos(-u)=\pi-\arccos u$ and $\sin(\arccos u)=\sqrt{1-u^2}$;
- $\pi$-periodicity of $f$.

On $f=e^{ik\theta}$ the substitution $a=\arccos(\lambda v)$, $da=-\lambda\,dv/\sqrt{1-\lambda^2v^2}$, gives
$$\frac12\int_0^1\frac{2\cos(k\arccos\lambda v)}{\sqrt{1-\lambda^2v^2}}dv=\frac1\lambda\int_{\arccos\lambda}^{\pi/2}\cos ka\,da=\frac{\sin\frac{k\pi}2-\sin(k\arccos\lambda)}{k\lambda}=-\frac{\sin(k\arccos\lambda)}{k\lambda}.$$
$L_\lambda$ is a bounded translation-invariant operator, so Fubini gives $\widehat{(L_\lambda f)}_k=m_k\hat f_k$.

For $\Phi_0(h_s)=h_s(\theta)\,b_s(\theta,0)$ (as $\ell(\theta,0)=2b(\theta,0)$), Lemma B2(c) gives
$\partial_s|_{s=0}=f(\theta)\cdot1+1\cdot f(\theta+\frac\pi2)/\sin\frac\pi2$. $\square$

[numerical] Finite differences confirm both multipliers to $10^{-7}$ for $\lambda\in\{0.2,0.05,0.01\}$ and
$k\in\{4,6,8,10,14\}$ (`check_linear.txt`, item 1).

---

## 5. Lemma B2: chord endpoints along the segment $h_s=1+sf$ [proved]

Assume (SA). Let $U:=\{(\theta,u,s):\theta\in\mathbb R,\ |u|<\frac78,\ s\in I\}$, and let $\beta_+(\theta,u;s)$ and $b(\theta,u;s)$ be the
objects of (P5) for $K_s$. They are defined on $U$, since $|u|<\frac78\le h_s(\theta)$ there. Write
$$\beta=\beta_+,\quad \tau=\beta-\theta,\quad S=\sin\tau,\quad C=\cos\tau,\quad P=\mathsf r_s(\beta),\quad \omega=f(\beta)C-f'(\beta)S,\quad Q=PS^3,\quad \Xi:=\partial_u^2b=-\frac1Q .$$

**(a) Regularity.** $\beta_+\in C^3(U)$, $b\in C^3(U)$ with $b=h_s(\beta)S+h_s'(\beta)C$, and $\Xi\in C^2(U)$.

*Proof.* Let $x_s(\beta)=h_s(\beta)e(\beta)+h_s'(\beta)e'(\beta)$ and
$G(\beta,\theta,u,s):=\langle x_s(\beta),e(\theta)\rangle-u=h_s(\beta)\cos(\beta-\theta)-h_s'(\beta)\sin(\beta-\theta)-u$. Since $f\in C^4$,
$G\in C^3(\mathbb R^3\times I)$, and $\partial_\beta G=-\mathsf r_s(\beta)\sin(\beta-\theta)$. By Lemma B0(i) and (P5), for
$(\theta,u,s)\in U$ the number $\beta_+$ is the unique zero of $G(\cdot,\theta,u,s)$ in $(\theta,\theta+\pi)$, and $\partial_\beta G\ne0$
there. Near each point of $U$, the implicit function theorem gives a $C^3$ solution $\tilde\beta$ through $\beta_+$. By continuity
$\tilde\beta-\theta\in(0,\pi)$ nearby, so $\tilde\beta=\beta_+$ by uniqueness. The formula for $b=\langle x_s(\beta_+),e'(\theta)\rangle$
follows from $\langle e(\beta),e'(\theta)\rangle=S$ and $\langle e'(\beta),e'(\theta)\rangle=C$. Then $b\in C^3$, because
$(\beta,s)\mapsto h_s(\beta),h_s'(\beta)$ are $C^3$. Also $P=1+s\,\mathsf r_f(\beta_+)\in C^2$ and $S>0$, so $\Xi\in C^2$. The formula
$\partial_u^2b=-1/Q$ is (P5). $\square$

**(b) Angles.** For $s\in[0,1]$: $S\ge\sigma_0:=\frac35$ when $|u|\le u_0$, and $S\ge\sigma_*:=\frac9{11}$ when $u=0$.

*Proof.* By (P5) and Lemma B0(ii), $S\ge(\min h_s-|u|)/\max h_s\ge(\frac9{10}-\frac{11}{50})/\frac{11}{10}=\frac{34}{55}>\frac35$,
and $S\ge\frac{9/10}{11/10}$ at $u=0$. $\square$

**(c) Formulas.** On $U$:
$$\partial_s\beta=\frac{\omega}{PS},\qquad \partial_s^2\beta=\frac{G_{\beta\beta}(\partial_s\beta)^2+2G_{\beta s}\partial_s\beta}{PS},\quad G_{\beta\beta}=-\mathsf r_s'(\beta)S-PC,\quad G_{\beta s}=-\mathsf r_f(\beta)S,$$
$$\partial_\theta\beta=\frac{b}{PS},\qquad \partial_sb=\frac{f(\beta)}{S},\qquad \partial_s^2b=-\frac{\omega^2}{PS^3}.$$

*Proof.* The partial derivatives of $G$ at $(\beta_+,\theta,u,s)$ are:
- $G_s=f(\beta)C-f'(\beta)S=\omega$;
- $G_\theta=h_s(\beta)S+h_s'(\beta)C=b$;
- $G_\beta=-PS$;
- $G_{ss}=0$, since $G$ is affine in $s$;
- $G_{\beta s}=-\mathsf r_f(\beta)S$ and $G_{\beta\beta}=-\mathsf r_s'(\beta)S-\mathsf r_s(\beta)C$.

Differentiating $G(\beta_+,\theta,u,s)=0$ once in $s$ and once in $\theta$ gives the first-order formulas. Differentiating twice in $s$
gives $G_{\beta\beta}(\partial_s\beta)^2+2G_{\beta s}\partial_s\beta+G_{ss}+G_\beta\partial_s^2\beta=0$.

For $b$: $\partial_s[x_s(\beta_+)]=f(\beta)e(\beta)+f'(\beta)e'(\beta)+\partial_s\beta\,P\,e'(\beta)$, since $\partial_\beta x_s=\mathsf r_se'$.
Pairing with $e'(\theta)$ gives
$$\partial_sb=f(\beta)S+f'(\beta)C+\frac{\omega C}{S}=\frac{f(\beta)(S^2+C^2)}{S}=\frac{f(\beta)}S.$$
Then $\partial_sS=C\partial_s\beta$, so
$$\partial_s^2b=\frac{(f'(\beta)S-f(\beta)C)\,\partial_s\beta}{S^2}=-\frac{\omega\,\partial_s\beta}{S^2}=-\frac{\omega^2}{PS^3}.\qquad\square$$

**(d) Bounds.** For $s\in[0,1]$ and $|u|\le u_0$:
- $|\partial_s\beta|\le c_1a_1$ and $|\partial_s^2\beta|\le c_2a_1a_2$;
- $|\partial_ub|\le\frac43$, $|\partial_sb|\le a_0/\sigma_0$ and $|\partial_s^2b|\le a_1^2/(\rho_-\sigma_0^3)$;
- $|\Xi|\le\Xi_0$, $|\partial_s\Xi|\le\Xi_1a_2$ and $|\partial_s^2\Xi|\le\Xi_2a_3^2$.

For $s=1$ and $|u|\le u_0$: $|\partial_\theta\beta-1|\le c_8a_2$ and $|\partial_\theta\Xi|\le c_9a_3$. The constants are given in Table 1,
with $\rho_\pm=1\pm\frac1{10}$, $\sigma_0=\frac35$, $\kappa=\frac1{10}$ and $Q_-:=\rho_-\sigma_0^3=\frac{243}{1250}$. Exact values were
computed by `code_B/constants.py`, output in `constants.txt`.

| constant | definition | value |
|---|---|---|
| $c_1$ | $1/(\rho_-\sigma_0)$ | $50/27\approx1.852$ |
| $c_2$ | $c_1^2\,((\rho_++\kappa)c_1+2)$ | $95000/6561\approx14.48$ |
| $c_3$ | $1+\kappa c_1$ | $32/27\approx1.185$ |
| $c_4$ | $2c_1+\kappa c_1^2+\kappa c_2$ | $\approx5.495$ |
| $c_5$ | $c_1^2+c_2$ | $\approx17.91$ |
| $c_6$ | $c_3+3\rho_+c_1$ | $197/27\approx7.296$ |
| $c_7$ | $c_4+6c_3c_1+6\rho_+c_1^2+3\rho_+c_5$ | $\approx100.4$ |
| $\Xi_0$ | $1/Q_-$ | $\approx5.144$ |
| $\Xi_1$ | $c_6/Q_-^2$ | $\approx193.1$ |
| $\Xi_2$ | $c_7/Q_-^2+2c_6^2/Q_-^3$ | $\approx1.715\cdot10^4$ |
| $c_8$ | $2c_1$ | $100/27\approx3.704$ |
| $c_9$ | $\big((1+\kappa c_8)+3\rho_+c_8\big)/Q_-^2$ | $\approx359.7$ |

*Proof.* Throughout, use B0(ii), (b), $a_0\le a_1\le a_2\le a_3\le\kappa$, $|C|,|S|\le1$, and $P\in[\rho_-,\rho_+]$, so that
$1/(PS)\le c_1$ and $Q\ge Q_-$.
1. $|\omega|\le|f(\beta)|+|f'(\beta)|\le a_1$. Hence $|\partial_s\beta|\le c_1a_1$, $|\partial_sb|\le a_0/\sigma_0$ and
   $|\partial_s^2b|\le a_1^2/(\rho_-\sigma_0^3)$. Also $|\partial_ub|=|\cot\tau|\le\sqrt{1-\sigma_0^2}/\sigma_0=\frac43$.
2. $|G_{\beta\beta}|\le\kappa+\rho_+$ and $|G_{\beta s}|\le a_2$. So
   $|\partial_s^2\beta|\le c_1[(\rho_++\kappa)c_1^2a_1^2+2a_2c_1a_1]\le c_1^2[(\rho_++\kappa)c_1+2]a_1a_2$.
3. $P_s=\mathsf r_f(\beta)+s\mathsf r_f'(\beta)\partial_s\beta$, so $|P_s|\le a_2+\kappa c_1a_1\le c_3a_2$.
4. $P_{ss}=2\mathsf r_f'(\beta)\partial_s\beta+s\mathsf r_f''(\beta)(\partial_s\beta)^2+s\mathsf r_f'(\beta)\partial_s^2\beta$, so
   $|P_{ss}|\le2a_3c_1a_1+\kappa c_1^2a_1^2+\kappa c_2a_1a_2\le c_4a_3^2$.
5. $S_s=C\partial_s\beta$ and $S_{ss}=-S(\partial_s\beta)^2+C\partial_s^2\beta$. So $|S_s|\le c_1a_1$ and $|S_{ss}|\le c_5a_2^2$.
6. $Q_s=P_sS^3+3PS^2S_s$ and $Q_{ss}=P_{ss}S^3+6P_sS^2S_s+6PSS_s^2+3PS^2S_{ss}$. So $|Q_s|\le c_6a_2$ and $|Q_{ss}|\le c_7a_3^2$.
7. $\Xi=-1/Q$ gives $\partial_s\Xi=Q_s/Q^2$ and $\partial_s^2\Xi=Q_{ss}/Q^2-2Q_s^2/Q^3$, whence the three $\Xi$ bounds.
8. Take $s=1$. Then $b-PS=f(\beta)S+f'(\beta)C-\mathsf r_f(\beta)S$, so $|b-PS|\le a_1+a_2\le2a_2$ and
   $|\partial_\theta\beta-1|=|b-PS|/(PS)\le c_8a_2$. Moreover $\partial_\theta\Xi=Q_\theta/Q^2$, with $Q_\theta=P_\theta S^3+3PS^2S_\theta$,
   $P_\theta=\mathsf r_f'(\beta)\partial_\theta\beta$ and $S_\theta=C(\partial_\theta\beta-1)$. Hence
   $|Q_\theta|\le a_3(1+c_8\kappa)+3\rho_+c_8a_2\le Q_-^2c_9a_3$. $\square$

[numerical] Five-point finite differences in $s$ and central differences in $\theta$ confirm the formulas in (c): relative errors are
$\le6\cdot10^{-4}$ for the second derivatives and $\le2\cdot10^{-9}$ for the first. On 6 random $f$ with $\|f\|_{C^4}=0.1$, at 200
random points with $|u|\le0.22$, every bound in (d) holds; the largest ratio actual/bound is $0.49$, for $|\partial_s\beta|$
(`check_derivs.txt`).

---

## 6. Lemma B3: the functionals along the segment [proved]

Assume (SA), $s\in[0,1]$ and $\lambda\in(0,\lambda_0]$. Write $H:=h_s(\theta)$, $\Lambda(\theta,u;s):=\Xi(\theta,u;s)+\Xi(\theta,-u;s)$, and
$$\mathcal E_\lambda(h_s)(\theta):=\frac14\int_0^H(H-\sigma)^2\,\Lambda(\theta,\lambda\sigma;s)\,d\sigma .$$
Note that $|\lambda\sigma|\le\lambda_0\rho_+=u_0$ for $0\le\sigma\le H$, so Lemma B2(d) applies to the integrand.

**(a) Exact factorisation.** $\Phi_\lambda(h_s)-\Phi_0(h_s)=\lambda^2\,\mathcal E_\lambda(h_s)$, and $\mathcal E_\lambda(h_s)$ is $\pi$-periodic.
Also $\mathcal E_\lambda(h_s)\to\frac{H^3}{12}\Lambda(\theta,0;s)=\Psi_2(K_s)$ as $\lambda\to0$, by (P7); this is not used.

*Proof.* Fix $\theta$ and $s$. By (P5) and B2(a), $\ell(\theta,u)=b(\theta,u)+b(\theta,-u)$ is $C^2$ and even on $[-u_0,u_0]$, with
$\partial_u^2\ell=\Lambda$. So $\partial_u\ell(\theta,0)=0$, and Taylor's formula gives
$\ell(\theta,u)=\ell(\theta,0)+\int_0^u(u-w)\Lambda(\theta,w)\,dw$. By the definitions in (P1),
$$\Phi_\lambda-\Phi_0=\frac12\int_0^H\!\!\int_0^{\lambda v}(\lambda v-w)\Lambda(\theta,w)\,dw\,dv\overset{w=\lambda\sigma}{=}\frac{\lambda^2}2\int_0^H\Lambda(\theta,\lambda\sigma)\int_\sigma^H(v-\sigma)\,dv\,d\sigma=\lambda^2\mathcal E_\lambda .$$
For origin-symmetric bodies, $h$ is $\pi$-periodic and $\ell(\theta+\pi,u)=\ell(\theta,-u)=\ell(\theta,u)$, so $\Phi_\lambda$ and
$\Phi_0$ are $\pi$-periodic. $\square$

**(b) Second $s$-derivative.** $s\mapsto\mathcal E_\lambda(h_s)(\theta)$ is $C^2$ on $[0,1]$, and
$$\partial_s^2\mathcal E_\lambda(h_s)=\frac14\int_0^H\Big[2f(\theta)^2\Lambda+4(H-\sigma)f(\theta)\,\partial_s\Lambda+(H-\sigma)^2\partial_s^2\Lambda\Big]d\sigma,\qquad |\partial_s^2\mathcal E_\lambda(h_s)|\le c_E\,a_3^2,$$
where $c_E:=\frac14\big[4\rho_+\Xi_0+4\rho_+^2\Xi_1+\frac23\rho_+^3\Xi_2\big]\approx4044$.

*Proof.* Let $g(\sigma,s):=(H(s)-\sigma)^2\Lambda(\theta,\lambda\sigma;s)$ with $H(s)=1+sf(\theta)$. For $s\in I$ and
$0\le\sigma\le H(s)\le\frac98$ we have $|\lambda\sigma|\le0.225<\frac78$, so $g$ is $C^2$ there by B2(a). Since $g(H(s),s)=0$,
Leibniz's rule gives $\partial_s\mathcal E=\frac14\int_0^H\partial_sg\,d\sigma$. Since $\partial_sg$ also vanishes at $\sigma=H$, we get
$\partial_s^2\mathcal E=\frac14\int_0^H\partial_s^2g\,d\sigma$, using $H'=f(\theta)$ and $H''=0$. By B2(d),
$|\Lambda|\le2\Xi_0$, $|\partial_s\Lambda|\le2\Xi_1a_2$ and $|\partial_s^2\Lambda|\le2\Xi_2a_3^2$. Use $\int_0^H(H-\sigma)^j\,d\sigma=\frac{H^{j+1}}{j+1}$,
$H\le\rho_+$, and $a_0^2,a_0a_2\le a_3^2$. $\square$

**(c) The $\theta$-derivative at $s=1$.** $\mathcal E_\lambda(h_1)\in C^1(\mathbb T)$, and $\|\partial_\theta\mathcal E_\lambda(h_1)\|\le c_{E'}a_3$, where
$c_{E'}:=\frac14\big[2\rho_+^2\Xi_0+\frac23\rho_+^3c_9\big]\approx82.9$.

*Proof.* As in (b), the boundary term vanishes, so
$\partial_\theta\mathcal E=\frac14\int_0^H[2(H-\sigma)f'(\theta)\Lambda+(H-\sigma)^2\partial_\theta\Lambda]\,d\sigma$. Here
$|\partial_\theta\Lambda|\le2c_9a_3$ by B2(d). $\square$

**(d) $\Phi_\lambda$ along the segment.** $s\mapsto\Phi_\lambda(h_s)(\theta)$ is $C^2$ on $[0,1]$, and
$$\partial_s\Phi_\lambda(h_s)=\tfrac12\ell(\theta,\lambda H)f(\theta)+\tfrac12\int_0^H\partial_s\ell(\theta,\lambda v)\,dv,$$
$$\partial_s^2\Phi_\lambda(h_s)=\tfrac\lambda2f(\theta)^2\,\partial_u\ell(\theta,\lambda H)+f(\theta)\,\partial_s\ell(\theta,\lambda H)+\tfrac12\int_0^H\partial_s^2\ell(\theta,\lambda v)\,dv,\qquad |\partial_s^2\Phi_\lambda(h_s)|\le c_\Phi a_1^2,$$
where $c_\Phi:=\frac43\lambda_0+\frac2{\sigma_0}+\frac{\rho_+}{\rho_-\sigma_0^3}\approx9.258$.

*Proof.* $\ell$ is $C^3$ on $U$ by B2(a). Apply Leibniz's rule twice, with $H'=f(\theta)$ and $H''=0$. By B2(d):
$|\partial_u\ell|\le\frac83$, $|\partial_s\ell|\le2a_0/\sigma_0$ and $|\partial_s^2\ell|\le2a_1^2/(\rho_-\sigma_0^3)$. $\square$

**(e) The conjugation map.** $\psi_{h_s}(\theta)=\beta_+(\theta,0;s)$. Moreover
$$\|\psi_{h_1}-\psi_0\|\le c_{\psi0}a_1,\qquad \|1-\psi_{h_1}'\|\le c_{\psi1}a_2,\qquad \psi_{h_1}'\ge\tfrac9{11},$$
with $c_{\psi0}:=1/(\rho_-\sigma_*)=\frac{110}{81}$ and $c_{\psi1}:=2/(\rho_-\sigma_*)=\frac{220}{81}$.

*Proof.* The first claim is (P5).
- By the mean value theorem in $s$ and B2(b),(c) at $u=0$: $|\psi_{h_1}-\psi_0|\le\sup_s|\omega|/(PS)\le a_1/(\rho_-\sigma_*)$.
- $\psi_{h_1}'=\partial_\theta\beta_+(\theta,0;1)=b/(PS)$, and $|b-PS|\le2a_2$ as in B2(d), step 8.
- $b(\theta,0)=\rho_K(\theta+\frac\pi2)\ge\min h\ge\rho_-$ and $PS\le\rho_+$. $\square$

[numerical] $\mathcal E_\lambda$ computed from its definition agrees with $(\Phi_\lambda-\Phi_0)/\lambda^2$ to $10^{-13}$
(`check_linear.txt`, item 2). The quadratic remainders of $\Phi_\lambda$, $\mathcal E_\lambda$ and $\mathcal G$ (below) converge as
$\lambda\to0$ (`check_remainders.txt`, §11).

---

## 7. Lemma B4: the sign condition and the integral identity [proved]

Let $K$ be an origin-symmetric convex body with $h_K=1+f$, $f$ as in (SA). Put $\mathcal E:=\mathcal E_\lambda(h_1)$, $\psi:=\psi_{h_1}$
and $\mathcal G:=\mathcal E\circ\psi-\mathcal E$.

**(a) Identity (every such $K$).** $\displaystyle\int_0^\pi\mathcal G\,\psi'\,d\theta=\int_0^\pi\big(\mathcal E(\theta)-\mathcal E(\theta_0)\big)\big(1-\psi'(\theta)\big)\,d\theta$
for every $\theta_0\in\mathbb R$.

**(b) Sign (solutions).** If $K^D=\lambda K$ for some $D\in(0,\frac12)$ and $\lambda\in(0,\lambda_0]$, then $\mathcal G\ge0$ on $\mathbb R$.

**(c) $L^1$ bound (solutions).** In the situation of (b),
$$\|\mathcal G\|_{L^1(0,\pi)}\le\frac{11}9\cdot\frac\pi2\|\mathcal E'\|\cdot\pi\|1-\psi'\|\le C_G\,a_2a_3,\qquad C_G:=\frac{11\pi^2}{18}c_{E'}c_{\psi1}\approx1358 .$$

*Proof.* (a) By (P4), $\psi$ is an increasing $C^1$ bijection of $\mathbb R$ with $\psi(\theta+\pi)=\psi(\theta)+\pi$; this applies because
$K\in\mathcal K(\frac9{10},\frac{11}{10},\frac9{10},\frac{11}{10})$ by B0. $\mathcal E$ is continuous and $\pi$-periodic by B3(a). Hence
$\int_0^\pi\mathcal E(\psi)\psi'=\int_{\psi(0)}^{\psi(0)+\pi}\mathcal E=\int_0^\pi\mathcal E$, so $\int_0^\pi\mathcal G\psi'=\int_0^\pi\mathcal E(1-\psi')$.
Finally, $\int_0^\pi(1-\psi')=\pi-(\psi(\pi)-\psi(0))=0$.

(b) By (P1), $\lambda<1$ and $\Phi_\lambda(h_1)\equiv c$. By B3(a), $F:=\Phi_0(K)=c-\lambda^2\mathcal E$. By (P6), $F\circ\psi\le F$, i.e.
$c-\lambda^2\mathcal E\circ\psi\le c-\lambda^2\mathcal E$. Divide by $\lambda^2>0$.

(c) By (b), $\mathcal G=|\mathcal G|$, and by B3(e), $\psi'\ge\frac9{11}$. So $\frac9{11}\|\mathcal G\|_{L^1(0,\pi)}\le\int_0^\pi\mathcal G\psi'$. A
$\pi$-periodic $C^1$ function attains its maximum and minimum at points at distance $\le\frac\pi2$ modulo $\pi$, so
$|\mathcal E(\theta)-\mathcal E(\theta_0)|\le\operatorname{osc}\mathcal E\le\frac\pi2\|\mathcal E'\|$. Apply (a), then B3(c),(e). $\square$

*Remarks.*
- Being a solution enters the proof only through (P1) and (P6): (P1) is used in Step A and in (b), and (P6) only in (b).
- Without (b), $\|\mathcal G\|_{L^1}$ is only $O(\|f\|)$. The linear part of $\mathcal G$, which is $-\frac{2m_k}{\lambda^2}\hat f_k$ on
  $k\equiv2$, has mean zero but is not small in $L^1$. [numerical] For a fixed non-solution body $h=1+\varepsilon f$, the two sides of
  (a) agree to $10^{-17}$ and are $\approx1.1\cdot10^3\varepsilon^2$ uniformly in $\lambda\in\{0.2,0.05,0.01\}$, while
  $\int_0^\pi|\mathcal G|\approx36\,\varepsilon$ (`check_identity.txt`).

---

## 8. Lemma B5: normalisation [proved; $C_M$ not explicit]

**Lemma B5.** Let $M\ge4$. There is $C_M<\infty$, depending only on $M$, with the following property. Let $L$ be an origin-symmetric
convex body with $h_L=1+f_1$ and $\eta:=\|f_1\|_{C^M}\le\eta_1:=0.06$. Then there are a symmetric traceless $S$ with $\|S\|_{op}<3\eta$
and a $t>0$ such that $L':=t\,e^SL$ satisfies $h_{L'}=1+f$ with $f\in C^M$, $\hat f_0=\hat f_{\pm2}=0$, and $\|f\|_{C^M}\le C_M\eta$.

*Proof.* *Step 1 (support functions).* Let $T$ be symmetric positive definite, and let $\vartheta_T(\theta)$ be the polar angle of
$Te(\theta)$, chosen with $|\vartheta_T(\theta)-\theta|<\frac\pi2$; this is possible since $\langle Te(\theta),e(\theta)\rangle>0$. Then
$h_{TL}(\theta)=\max_{x\in L}\langle x,Te(\theta)\rangle=|Te(\theta)|\,h_L(\vartheta_T(\theta))$, i.e.
$$h_{TL}=|Te|+|Te|\cdot f_1\circ\vartheta_T .$$

*Step 2 (killing $\hat h_{\pm2}$).* For $z=\nu e^{2i\omega}\in\mathbb C$ let
$S_z:=\nu\begin{pmatrix}\cos2\omega&\sin2\omega\\ \sin2\omega&-\cos2\omega\end{pmatrix}$. Then $e^{S_z}$ has eigenvalues $e^{\pm\nu}$
with eigenvectors $e(\omega)$ and $e(\omega+\frac\pi2)$, so
$$|e^{S_z}e(\theta)|^2=\cosh2\nu+\sinh2\nu\cos(2\theta-2\omega).$$
Let $\Gamma(z):=\widehat{(h_{e^{S_z}L})}_2$ and $\Gamma_0(z):=\widehat{(|e^{S_z}e|)}_2$. The map $\Gamma$ is continuous, and by Step 1 and
(3.1), $|\Gamma-\Gamma_0|\le e^{|z|}\|f_1\|$.

Substituting $x=2\theta-2\omega$ gives $\Gamma_0(z)=\gamma_2(\nu)e^{-2i\omega}$, where
$\gamma_2(\nu)=\frac1{2\pi}\int_0^{2\pi}g_\nu(x)\cos x\,dx$ and $g_\nu=\sqrt{A+B\cos x}$ with $A=\cosh2\nu$, $B=\sinh2\nu$. Since
$(g_\nu-\sqrt A)\cos x=\frac{B\cos^2x}{g_\nu+\sqrt A}\ge\frac{B\cos^2x}{2e^\nu}$ and $\int_0^{2\pi}\cos x=0$,
$$\gamma_2(\nu)\ge\frac{\sinh2\nu}{4e^\nu}\ge\frac\nu{2e^\nu}.$$
If $f_1=0$ take $S=0$. Otherwise put $\rho:=3\|f_1\|\le0.18$. On $|z|=\rho$,
$|\Gamma-\Gamma_0|\le\frac{\rho e^\rho}3<\frac\rho{2e^\rho}\le|\Gamma_0|$, because $e^{2\rho}<1.5$. Hence:
- $\Gamma_0+\tau(\Gamma-\Gamma_0)$, $\tau\in[0,1]$, has no zero on $|z|=\rho$;
- so $\Gamma|_{|z|=\rho}$ has the winding number of $\Gamma_0|_{|z|=\rho}=\frac{\gamma_2(\rho)}\rho\bar z$, namely $-1$;
- if $\Gamma$ had no zero in $|z|\le\rho$, then $r\mapsto\Gamma(rz)$ would contract $\Gamma|_{|z|=\rho}$ in $\mathbb C\setminus\{0\}$, a
  contradiction.

So $\Gamma(z)=0$ for some $|z|<\rho$. Since $h$ is real, $\widehat{(h_{e^{S_z}L})}_{-2}=\overline{\Gamma(z)}=0$. Put $S:=S_z$.

*Step 3 (scaling).* Let $t:=\pi/\int_0^\pi h_{e^SL}$. Then $h_{L'}=t\,h_{e^SL}$ has mean $1$ and vanishing $\pm2$ coefficients.

*Step 4 ($C^M$ bound).* The maps $(S,\theta)\mapsto|e^Se(\theta)|$ and $(S,\theta)\mapsto\vartheta_{e^S}(\theta)-\theta$ are real-analytic,
$2\pi$-periodic in $\theta$, and equal to $1$ and $0$ at $S=0$. By compactness of $\{\|S\|\le0.18\}\times[0,2\pi]$ there is $C'_M$ with,
for $\|S\|\le0.18$,
$$\||e^Se|-1\|_{C^M}\le C'_M\|S\|,\qquad \||e^Se|\|_{C^M}\le C'_M,\qquad \|\vartheta_{e^S}'\|_{C^{M-1}}\le C'_M .$$
By Faà di Bruno's formula, $\|f_1\circ\vartheta_{e^S}\|_{C^M}\le C''_M\|f_1\|_{C^M}$. By Leibniz, $\|uv\|_{C^M}\le2^M\|u\|_{C^M}\|v\|_{C^M}$.
Hence $\|h_{e^SL}-1\|_{C^M}\le(3C'_M+2^MC'_MC''_M)\eta=:C'''_M\eta$.

Next, $t^{-1}=\frac1\pi\int_0^\pi h_{e^SL}\ge e^{-0.18}(1-\eta)>0.78$, so $t<1.29$, and
$|t-1|=t\,|\widehat{(h_{e^SL}-1)}_0|\le1.29\,C'''_M\eta$. Since $f=t(h_{e^SL}-1)+(t-1)$, we get $\|f\|_{C^M}\le2.6\,C'''_M\eta$. $\square$

---

## 9. Lemma B6: interpolation [proved]

**Lemma B6.** Let $M\ge5$, and let $f\in C^M(\mathbb T)$ be real and $\pi$-periodic, with $\hat f_k=0$ for $|k|<4$. Put
$a:=\sup_k|\hat f_k|$ and $\Gamma:=\|f\|_{C^M}$. Then
$$\|f\|_{C^3}\le8\Big(2+\frac1{M-4}\Big)a^{1-4/M}\,\Gamma^{4/M};\qquad\text{for }M=9:\ \ \|f\|_{C^3}\le17.6\,a^{5/9}\Gamma^{4/9}.$$

*Proof.* We have $|\hat f_k|\le\min\{a,\Gamma|k|^{-M}\}$, since $\hat f_k=(ik)^{-M}\widehat{(f^{(M)})}_k$, and $a\le\|f\|\le\Gamma$. As
$M\ge5$, the Fourier series of $f^{(j)}$, $j\le3$, converge absolutely, so
$\|f\|_{C^3}\le\sum_{j\le3}\sum_k|k|^j|\hat f_k|\le4\sum_k|k|^3|\hat f_k|=8\sum_{n\ge1}n^3|\hat f_n|$; here $|k|^j\le|k|^3$ on the
support and $|\hat f_{-n}|=|\hat f_n|$. If $a=0$ there is nothing to prove.

Otherwise let $N:=(\Gamma/a)^{1/M}\ge1$ and $K=\lfloor N\rfloor$. Then:
- $\sum_{n\le K}n^3a=a\big(\frac{K(K+1)}2\big)^2\le aN^4$;
- $\sum_{n\ge K+1}\Gamma n^{3-M}\le\Gamma\big[(K+1)^{3-M}+\frac{(K+1)^{4-M}}{M-4}\big]\le aN^M\big[N^{3-M}+\frac{N^{4-M}}{M-4}\big]\le aN^4\big(1+\frac1{M-4}\big)$.

So $\sum_{n\ge1}n^3|\hat f_n|\le(2+\frac1{M-4})aN^4$, and $aN^4=a^{1-4/M}\Gamma^{4/M}$. $\square$

*Why $M=9$:* Steps A and B below give $a\lesssim\|f\|_{C^3}^2$. With Lemma B6 this closes iff $2(1-\frac4M)>1$, i.e. $M>8$.

---

## 10. Proof of Theorem B and of the corollaries

Constants: $C_A:=\frac{c_\Phi}{2c_0}\approx8.690$; $C_B:=\frac{C_G}\pi+c_{E'}c_{\psi0}+c_E\approx4588.4$;
$C_*:=\max\{C_A,\frac{\pi^2}{32}C_B\}\approx1415.2$. All are computed in `constants.txt`.

### Proof of Theorem B(a) [proved]

Let $K$ be as in (a), and put $\Gamma:=\|f\|_{C^9}\le\Gamma_0=2\cdot10^{-6}$. Then $\|f\|_{C^4}\le\Gamma\le\frac1{10}$, so (SA) holds, with
$a_3\le\Gamma$. By (P1), $\lambda<1$ and $\Phi_\lambda(h_1)\equiv c$.

**Step A: modes $k\equiv0\pmod4$, $k\ne0$.** By B3(d) and Taylor's formula on $[0,1]$,
$$c=\Phi_\lambda(h_1)=\Phi_\lambda(h_0)+L_\lambda f+N_\lambda,\qquad N_\lambda:=\int_0^1(1-s)\,\partial_s^2\Phi_\lambda(h_s)\,ds,\qquad \|N_\lambda\|\le\tfrac{c_\Phi}2a_1^2 .$$
Here $\Phi_\lambda(h_0)=\int_0^1\sqrt{1-\lambda^2v^2}\,dv$ is constant, and $\partial_s\Phi_\lambda(h_s)|_{s=0}=L_\lambda f$ by B1(c). Taking the
$k$-th Fourier coefficient with $k\ne0$ gives $0=m_k\hat f_k+\widehat{(N_\lambda)}_k$. As $\lambda\le\frac15$, B1(b) and (3.1) give
$$|\hat f_k|\le\frac{c_\Phi}{2c_0}a_1^2\le C_A\,a_3^2 .$$

**Step B: modes $k\equiv2\pmod4$, $|k|\ge6$.** Let $\mathcal E,\psi,\mathcal G$ be as in Lemma B4. Since $\psi_0=\mathrm{id}+\frac\pi2$,
$$\mathcal G=(T\mathcal E-\mathcal E)+(\mathcal E\circ\psi-\mathcal E\circ\psi_0).$$
By B3(b) and Taylor's formula,
$\mathcal E=\mathcal E_\lambda(h_0)+\partial_s\mathcal E_\lambda(h_s)|_{s=0}+N^{\mathcal E}$, where
$N^{\mathcal E}:=\int_0^1(1-s)\partial_s^2\mathcal E_\lambda(h_s)\,ds$ and $\|N^{\mathcal E}\|\le\frac{c_E}2a_3^2$.
- $\mathcal E_\lambda(h_0)$ is constant.
- By B3(a), $\partial_s\mathcal E_\lambda(h_s)|_{s=0}=\lambda^{-2}\,\partial_s[\Phi_\lambda(h_s)-\Phi_0(h_s)]_{s=0}=\lambda^{-2}(L_\lambda f-f-Tf)$.
  By B1(c), its $k$-th coefficient is $\lambda^{-2}(m_k-1-i^k)\hat f_k$.

For $k\equiv2\pmod4$ we have $i^k=-1$, so
$$\widehat{(T\mathcal E-\mathcal E)}_k=(i^k-1)\big[\lambda^{-2}m_k\hat f_k+\widehat{N^{\mathcal E}}_k\big]=-\frac{2m_k}{\lambda^2}\hat f_k-2\widehat{N^{\mathcal E}}_k .$$
The functions $\mathcal E\circ\psi$ and $\mathcal E\circ\psi_0$ are $\pi$-periodic, because $\psi(\theta+\pi)=\psi(\theta)+\pi$, and
likewise for $\psi_0$. Applying (3.1) to each term, and the mean value theorem to the middle one,
$$\frac{2m_k}{\lambda^2}|\hat f_k|\le|\hat{\mathcal G}_k|+|\widehat{(\mathcal E\circ\psi-\mathcal E\circ\psi_0)}_k|+2|\widehat{N^{\mathcal E}}_k|\le\frac1\pi\|\mathcal G\|_{L^1(0,\pi)}+\|\mathcal E'\|\,\|\psi-\psi_0\|+2\|N^{\mathcal E}\| .$$
By B4(c), B3(c) and B3(e), the right side is at most $(\frac{C_G}\pi+c_{E'}c_{\psi0}+c_E)a_3^2=C_Ba_3^2$; here B4(c) is the only place
where the sign condition is used. By B1(b), $\frac{2m_k}{\lambda^2}\ge\frac{32}{\pi^2}$, so
$$|\hat f_k|\le\frac{\pi^2}{32}C_B\,a_3^2\le C_*a_3^2 .$$

**Step C: closing.** We have $\hat f_k=0$ for odd $k$ (by $\pi$-periodicity) and for $k\in\{0,\pm2\}$ (by hypothesis). By Steps A and B,
$a:=\sup_k|\hat f_k|\le C_*\|f\|_{C^3}^2$. By Lemma B6 with $M=9$, $\|f\|_{C^3}\le17.6\,a^{5/9}\Gamma^{4/9}$. If $a>0$, then
$a\le17.6^2C_*\,a^{10/9}\Gamma^{8/9}$, i.e.
$$1\le309.76\,C_*\,a^{1/9}\Gamma^{8/9}\le309.76\,C_*\,\Gamma\le309.76\cdot1415.2\cdot2\cdot10^{-6}<0.88,$$
using $a\le\Gamma$. This is a contradiction, so $a=0$, $f\equiv0$ and $K=B$. $\blacksquare$

### Proof of Theorem B(b) [proved]

Let $C_9$ be the constant of Lemma B5 with $M=9$, and put $\gamma:=\min\{\eta_1,\Gamma_0/C_9\}$. Let $K$, $D\in(\frac{12}{25},\frac12)$,
$\lambda>0$ and $A$ be as in (b). Then $L:=AK$ is origin-symmetric, and $L^D=\lambda L$ by (P0).

Lemma B5 applies to $L$ with $\eta:=\|h_L-1\|_{C^9}<\gamma\le\eta_1$. It gives $A':=te^SA$ such that $K':=A'K$ has $h_{K'}=1+f$,
$\hat f_0=\hat f_{\pm2}=0$ and $\|f\|_{C^9}\le C_9\eta\le\Gamma_0$. Again $K'^D=\lambda K'$.

Since $\|f\|\le\frac1{10}$, we have $\frac9{10}B\subset K'\subset\frac{11}{10}B$. By (P2),
$\lambda\le\frac{\pi(11/10)^2}{(9/10)^2}(\frac12-D)<\frac{121\pi}{81\cdot25}<0.188<\frac15$. By Theorem B(a), $K'=B$, so $K=A'^{-1}B$ is an
ellipse. $\blacksquare$

### Proof of (C1) [proved, given (P8), (P9)]

Let $\mathcal C$ be the class with $m=9$ and data $\alpha,r,R,M'$, and let $C=C(9,r,R)$ be the constant of (P9). Fix
$0<\eta<\min\{\frac r2,\gamma/C\}$, and let $\varepsilon_1$ be given by (P8) for this $\eta$. Put
$\varepsilon:=\min\{\varepsilon_1,\frac1{25}\}$.

Let $K\in\mathcal C$ with $K^D=\lambda K$ and $D\in(\frac12-\varepsilon,\frac12)$. By (P8), $\|h_K-h_E\|_{C^9}<\eta$ for an ellipse
$E=TB$, where $T$ is symmetric positive definite. By (P9), $\|h_{T^{-1}K}-1\|_{C^9}\le C\eta<\gamma$. Theorem B(b) with $A=T^{-1}$ shows
that $K$ is an ellipse. (This is exactly the deduction in the paper's paragraph after Problem `prob:local`.) $\blacksquare$

### Proof of (C2) [proved, given (P10)]

Let $I:=[\min\{D_0,\frac{12}{25}\},\frac{12}{25}]\subset(0,\frac12)$, let $\gamma_I$ be given by (P10), and put
$\gamma(D_0):=\min\{\gamma,\gamma_I\}$. Let $K$ satisfy the hypotheses.
- If $D>\frac{12}{25}$, apply Theorem B(b).
- If $D\in I$, put $K':=AK$. It is origin-symmetric, $K'^D=\lambda K'$ by (P0), and $\|h_{K'}-1\|<\gamma_I$. Hence
  $(1-\gamma_I)B\subset K'\subset(1+\gamma_I)B$, so $K'$ is an ellipse by (P10), and so is $K=A^{-1}K'$. $\blacksquare$

---

## 11. Numerical evidence [numerical; used in no proof]

All scripts are in `code_B/` and use `nb.py`:
- Newton's method for $\beta_+$;
- 40-point Gauss–Legendre quadrature for $\Phi_\lambda$ and for $\mathcal E_\lambda$, the latter computed from its definition with
  $\Xi=-1/(\mathsf r(\beta_+)\sin^3)$;
- Fourier-series bodies $h=1+\sum(a_k\cos k\theta+b_k\sin k\theta)$.

They were run with `nice -n 10` on one core.

1. **`check_linear.txt`.**
   - $D\Phi_\lambda(1)$ has multiplier $m_k$, with error $\le6.5\cdot10^{-7}$.
   - $D\mathcal G_\lambda(1)$ has multiplier $-2m_k/\lambda^2$ on $k\equiv2$ and $0$ on $k\equiv0$. Example values:
     $-10.03$ ($k=6$, $\lambda=0.2$), $-10.67$ ($k=6$, $\lambda=0.01$), $-63.94$ ($k=14$, $\lambda=0.01$).
   - $m_6/\lambda^2\to\frac{16}3$, consistent with $\frac{k^2-4}6$.
   - $\mathcal E_\lambda$ from its definition equals $(\Phi_\lambda-\Phi_0)/\lambda^2$ to $10^{-13}$.
   - On the grid, the multiplier lower bounds of B1(b) hold with factors $1.83$ ($k\equiv2$) and $1.22$ ($k\equiv0$).
2. **`check_remainders.txt`** (the decisive check). For $f=0.7\cos4\theta+\cos6\theta+0.3\cos8\theta+0.5\sin10\theta$ and
   $h=1+\varepsilon f$, $\varepsilon\in\{2\cdot10^{-3},10^{-3}\}$, the quadratic remainders divided by $\varepsilon^2$ converge as
   $\lambda=0.2\to0.005$:
   - $\Phi_\lambda$: $61.6\to112.8$;
   - $\mathcal E_\lambda$: $1284\to2017$;
   - $\mathcal G_\lambda$: $1993\to2707$.

   They agree between the two values of $\varepsilon$, so the remainders are genuinely quadratic and uniform in $\lambda$. By contrast,
   the naive route divides the $k\equiv2$ part of the $\Phi_\lambda$-remainder ($\approx48\varepsilon^2$) by $m_k$, giving
   $130,\ 3.5\cdot10^3,\ 3.6\cdot10^5$ at $\lambda=0.2,0.05,0.005$. This is the $\lambda^{-2}$ blow-up of constructor A's "Lemma L\*".
3. **`check_derivs.txt`.** The formulas of B2(c) match finite differences, and the bounds B2(d) hold on random bodies with
   $\|f\|_{C^4}=0.1$; the largest ratio actual/bound is $0.49$.
4. **`check_identity.txt`.** Identity B4(a) holds to $10^{-17}$, and both sides are $O(\varepsilon^2)$ uniformly in $\lambda$, whereas
   $\int|\mathcal G|=O(\varepsilon)$ for non-solutions.
5. **`constants.txt`.** All constants of Tables 1 and §§6–10. The critical value is
   $(17.6^2C_*)^{-1}=2.28\cdot10^{-6}>\Gamma_0$.

---

## 12. Remarks, remaining gaps, possible improvements

- **Where symmetry enters; consistency with [ANRSY, Thm 1.2].** The proof uses origin-symmetry through (P1), the
  Meyer–Reisner-based reformulation $\Phi_\lambda\equiv c$, and through (P6). [ANRSY]'s asymmetric non-elliptic solutions near the
  disc, with $D\to\frac12$, are therefore not in conflict with Theorem B.
- **Relation to the paper.** Corollary `cor:compact` says solutions in $C^{m,\alpha}$-bounded classes are $C^m$-close to ellipses as
  $D\to\frac12$. (C1) upgrades this, for $m=9$, to "are ellipses". Corollary `cor:isolation` and Theorem 1.1 are not needed. The
  paper's sentence "Problem `prob:local` does not follow from the method of [ANRSY]" remains true: the method here is different. It
  replaces the inversion of the degenerate linearisation on the $\psi$-odd modes by the sign condition B4(b), i.e. the quantitative form
  of the step "Lemma `lem:FFpsi` takes the place of the projection onto $\psi$-odd functions" in §`ss:linearization`.
- **Alternative to B4(c).** Remark `rem:defect` gives $0\le F-F\circ\psi\le C_{\rm def}(F')^2$, with the constant called $C_*$ there.
  With $F=c-\lambda^2\mathcal E$ this yields $0\le\mathcal G\le C_{\rm def}\lambda^2(\mathcal E')^2$, an $L^\infty$ bound with an extra
  factor $\lambda^2$. It is not needed and not used.
- **(G1) The value of $m$. Open: Problem `prob:local` with $m\in\{2,\dots,8\}$.**
  - The loss of derivatives is intrinsic to the method: $\partial_s^2\Xi$ contains $\mathsf r_f'=f'+f'''$. The multipliers give no
    smoothing on $k\equiv0$ (where $m_k\to\cos\beta$), nor on $k\equiv2$ with $|k|\gtrsim\lambda^{-1}$.
  - The $\ell^\infty$-Fourier bookkeeping then needs $M>8$. An $L^2$ version would plausibly give $M=7$: use the alternative $L^\infty$
    bound on $\mathcal G$ and Sobolev interpolation, from $\|f\|_{L^2}\lesssim\|f\|_{C^3}\|f\|_{H^3}$. This was not attempted.
  - The case $m=2$ is equivalent to excluding non-elliptic solutions that converge to an ellipse in $C^2$. It needs a genuinely
    different idea, e.g. a tame/Nash–Moser scheme or regularity theory for the equation $\Phi_\lambda\equiv c$. **Not claimed.**
- **(G2) Non-smooth limits. Open.** Symmetric solutions with $D\to\frac12$ whose normalised support functions are not bounded in
  $C^{9,\alpha}$; in particular, those with non-smooth Radon limits such as the affine-regular hexagon. Nothing here addresses them.
- **(G3) Question (Q). Open.** Question (Q) for a single $D\in(0,\frac12)$ without closeness to an ellipse.
- **(G4) Explicitness.** $\Gamma_0=2\cdot10^{-6}$ is explicit. $\gamma$ in Theorem B(b) is explicit up to the constant $C_9$ of
  Lemma B5, which is not computed. It depends only on the smooth maps $S\mapsto|e^Se|$ and $S\mapsto\vartheta_{e^S}$ on
  $\|S\|\le0.18$ and on Faà di Bruno coefficients.
- **For the auditor.** The points most worth checking:
  - the regularity and differentiation under the integral in B2(a) and B3(b), with $f\in C^4$ only;
  - the bound chain B2(d), steps 2–8. One arithmetic slip in $c_2$ was found and fixed during writing; all downstream constants were
    recomputed;
  - the Fourier bookkeeping in Step B, i.e. the sign of $(i^k-1)(m_k-1-i^k)=-2m_k$ for $k\equiv2$;
  - the degree argument in B5, Step 2.

---

## 13. Claims ledger

All **[proved]** items are this constructor's proofs, written in full above. They are **not yet audited** and count as proved only
after the hostile audit and the blind reconstruction both rate them VALID (`targets/ROLES.md`).

| # | Claim | Tag | Where |
|---|---|---|---|
| 0 | Openness re-check: nothing newer than 2026-12-06 settles Problem `prob:local` | done | §1 |
| 1 | B0: the segment $1+sf$, $s\in(-\frac14,\frac54)$, stays in $\mathcal K(\frac78,\frac98,\frac78,\frac98)$; bounds for $s\in[0,1]$ | [proved] | §3 |
| 2 | B1(a): $m_k=\cos\beta\pm\frac{\sin k\beta}{k\sin\beta}$, $m_{\pm2}=0$ | [proved] | §4 |
| 3 | B1(b): $m_k\ge\frac{16}{\pi^2}\lambda^2$ ($k\equiv2$, $\lvert k\rvert\ge6$), $m_k\ge\frac{\sqrt3}2-\frac13$ ($k\equiv0$), for $\lambda\le\frac12$ | [proved] | §4 |
| 4 | B1(c): first variations at the disc have multipliers $m_k$ ($\Phi_\lambda$) and $1+i^k$ ($\Phi_0$) | [proved] | §4 |
| 5 | B2: $C^3$ regularity of $\beta_+$ in $(\theta,u,s)$; formulas for $\partial_s\beta,\partial_s^2\beta,\partial_\theta\beta,\partial_sb,\partial_s^2b$; explicit bounds (Table 1) | [proved] | §5 |
| 6 | B3(a): exact factorisation $\Phi_\lambda-\Phi_0=\lambda^2\mathcal E_\lambda$ | [proved] | §6 |
| 7 | B3(b)–(e): $\lvert\partial_s^2\mathcal E_\lambda\rvert\le4044a_3^2$, $\lVert\mathcal E_\lambda'\rVert\le82.9a_3$, $\lvert\partial_s^2\Phi_\lambda\rvert\le9.26a_1^2$, bounds for $\psi$, all uniform in $\lambda\in(0,\frac15]$ | [proved] | §6 |
| 8 | B4(a): $\int_0^\pi\mathcal G\psi'=\int_0^\pi\mathcal E(1-\psi')$ (every body) | [proved] | §7 |
| 9 | B4(b): $\mathcal G=\mathcal E_\lambda\circ\psi-\mathcal E_\lambda\ge0$ for solutions (from (P1), (P6)) | [proved] | §7 |
| 10 | B4(c): $\lVert\mathcal G\rVert_{L^1(0,\pi)}\le1358\,a_2a_3$ for solutions | [proved] | §7 |
| 11 | B5: normalisation $\hat f_0=\hat f_{\pm2}=0$ with $\lVert f\rVert_{C^M}\le C_M\lVert f_1\rVert_{C^M}$, for $\lVert f_1\rVert_{C^M}\le0.06$ | [proved] ($C_M$ not explicit) | §8 |
| 12 | B6: $\lVert f\rVert_{C^3}\le17.6\,a^{5/9}\lVert f\rVert_{C^9}^{4/9}$ | [proved] | §9 |
| 13 | Steps A and B: $\sup_k\lvert\hat f_k\rvert\le1415.2\,\lVert f\rVert_{C^3}^2$ for normalised solutions, uniformly in $\lambda\in(0,\frac15]$ | [proved] | §10 |
| 14 | **Theorem B(a)**: normalised solutions with $\lVert f\rVert_{C^9}\le2\cdot10^{-6}$ and $\lambda\le\frac15$ are the disc | [proved] | §10 |
| 15 | **Theorem B(b)**: **Problem `prob:local` has a positive answer with $m=9$, $\varepsilon=\frac1{25}$, absolute $\gamma$** | [proved] | §10 |
| 16 | (C1): rigidity for $D$ near $\frac12$ in every $C^{9,\alpha}$-bounded class | [proved] (uses paper's Cor `cor:compact` and the reduction paragraph) | §10 |
| 17 | (C2): neighbourhood uniform on $[D_0,\frac12)$ | [proved] (uses [ANRSY, Thm 1.1]) | §10 |
| 18 | Multiplier formulas and lower bounds on a grid | [numerical] | §11 |
| 19 | Quadratic remainders of $\Phi_\lambda,\mathcal E_\lambda,\mathcal G$ bounded uniformly as $\lambda\to0$; naive route blows up like $\lambda^{-2}$ | [numerical] | §11 |
| 20 | Derivative formulas and bounds of B2 | [numerical] | §11 |
| 21 | Identity B4(a); $\int\lvert\mathcal G\rvert=O(\varepsilon)$ for non-solutions | [numerical] | §11 |
| 22 | The naive IFT/Lyapunov–Schmidt route at the disc with $\Phi_\lambda$-remainders | [failed] (loses $\lambda^{-2}$; replaced by Step B) | §0, §11 |
| 23 | Problem `prob:local` with $m<9$, in particular $m=2$ | open, not claimed | §12 |
| 24 | $M=7$ via $L^2$ bookkeeping | plausible, not attempted | §12 |
| 25 | Non-smooth Radon limits (hexagon); (Q) for a single $D$ | open | §12 |
