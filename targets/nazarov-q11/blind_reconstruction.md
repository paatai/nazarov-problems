# Blind reconstruction — Nazarov, "Unsolved problems", problem 11 (W001-Q11)

- **Role:** blind reconstructor. **Level:** 1 (original hypotheses and claimed conclusion only).
- **Inputs used in Phase 1:** `targets/ROLES.md`; the verbatim quote W001-Q11 in `catalog/papers/W001.md`; the level-1 statement in
  the task message. No file in `targets/nazarov-q11/` was opened before Phase 1 (sections 0–6) was written. Phase 2 (section 7,
  comparison with `constructor_A.md`) was written afterwards.

## 0. Statement, notation, result

$\mathbb T=\mathbb R/2\pi\mathbb Z$, $dm=dt/2\pi$, $z=e^{it}$. For $h\in L^1(\mathbb T)$: $\hat h(n)=\int_{\mathbb T}h\,\bar z^{\,n}\,dm$,
$\operatorname{spec}h=\{n\in\mathbb Z:\hat h(n)\ne0\}$. Elementary rules used throughout:
$\widehat{\bar h}(n)=\overline{\hat h(-n)}$ and $\widehat{z^kh}(n)=\hat h(n-k)$.

**Question (Nazarov).** $f,g\in L^1(\mathbb T)$, $|f||g|\in L^1(\mathbb T)$, $\operatorname{spec}f\cap\operatorname{spec}g=\emptyset$.
Must $\int_{\mathbb T}f\bar g\,dm=0$?

**Claim to reconstruct (level 1).** No: there are $f,g\in\bigcap_{p<2}L^p(\mathbb T)$ with complementary spectra and
$f\bar g\in L^\infty$ but $\int f\bar g\,dm\ne0$; the analogous statement on $\mathbb R$ also fails.

**Outcome of the reconstruction: the claim is correct.** With $\Phi(t)=(1+e^{2it})^{-1/2}$ (principal branch),
$$
f:=\Phi+\overline{z\Phi}=2\Phi\,\mathbf 1_{\{\cos t>0\}},\qquad
g:=z\Phi+\bar z\,\overline{z\Phi}=\bigl(z+\bar z\,\operatorname{sgn}\cos t\bigr)\Phi ,
$$
one has $\operatorname{spec}f=S:=\{0,2,4,\dots\}\cup\{-1,-3,-5,\dots\}$, $\operatorname{spec}g=\mathbb Z\setminus S$,
$f,g\in L^p$ exactly for $p<2$, $f\bar g=2\cdot\mathbf 1_{\{\cos t>0\}}$ a.e., and $\int f\bar g\,dm=1$.
Multiplying by a Schwartz function whose Fourier transform is supported in $(-\tfrac12,\tfrac12)$ transfers this to $\mathbb R$
(section 5).

## 1. The building block $\Phi$

For $\cos t\ne0$ we have $1+e^{2it}=2\cos t\,e^{it}$, whose real part is $2\cos^2t>0$. Put $\Phi(t)=(1+e^{2it})^{-1/2}$ with the
principal branch of $w\mapsto w^{-1/2}$ on $\mathbb C\setminus(-\infty,0]$. Since $(w^{-1/2})^2=w^{-1}$ and $|1+e^{2it}|=2|\cos t|$,
$$
\Phi^2=\frac1{1+z^2},\qquad |\Phi|^2=\frac1{2|\cos t|}\qquad(\cos t\ne0). \tag{1.1}
$$
Explicitly, $\Phi(t)=e^{-it/2}(2\cos t)^{-1/2}$ for $t\in(-\frac\pi2,\frac\pi2)$ and $\Phi(t)=e^{-i(t-\pi)/2}(2|\cos t|)^{-1/2}$ for
$t\in(\frac\pi2,\frac{3\pi}2)$ (the principal argument of $1+e^{2it}$ is $t$, resp. $t-\pi$).

Let $c_k:=\binom{-1/2}{k}=(-1)^k\binom{2k}{k}4^{-k}$, $k\ge0$; note $c_k\ne0$ and $|c_k|\le1$.

**Lemma 1 [proved].** $\Phi\in L^p(\mathbb T)$ iff $p<2$. Moreover $\hat\Phi(2k)=c_k$ for $k\ge0$ and $\hat\Phi(n)=0$ for every other
$n$; thus $\operatorname{spec}\Phi=\{0,2,4,\dots\}$.

*Proof.* $|\Phi|^p=(2|\cos t|)^{-p/2}$, integrable iff $p/2<1$.
For $0\le r<1$ set $\Phi_r(t)=(1+r^2e^{2it})^{-1/2}$ (principal branch; $\operatorname{Re}(1+r^2e^{2it})\ge1-r^2>0$). On $|\zeta|<1$
the principal branch of $(1+\zeta)^{-1/2}$ equals its binomial series $\sum_kc_k\zeta^k$ (both are analytic square roots of
$(1+\zeta)^{-1}$ on the disc with value $1$ at $\zeta=0$). As $|c_k|\le1$, $\Phi_r(t)=\sum_kc_kr^{2k}e^{2ikt}$ converges uniformly in
$t$, so $\hat\Phi_r(n)=c_kr^{2k}$ if $n=2k\ge0$ and $\hat\Phi_r(n)=0$ otherwise.
Pointwise: for $\cos t\ne0$, $1+r^2e^{2it}\to1+e^{2it}\in\{\operatorname{Re}w>0\}$, where $w^{-1/2}$ is continuous, so
$\Phi_r(t)\to\Phi(t)$.
Domination: for $\rho\in[0,1]$ and real $\varphi$, $|1+\rho e^{i\varphi}|\ge\frac14|1+e^{i\varphi}|$. Indeed, if $\rho\ge\frac12$ then
$|1+\rho e^{i\varphi}|^2=(1-\rho)^2+2\rho(1+\cos\varphi)\ge1+\cos\varphi=\frac12|1+e^{i\varphi}|^2$; if $\rho<\frac12$ then
$|1+\rho e^{i\varphi}|\ge1-\rho>\frac12\ge\frac14|1+e^{i\varphi}|$ because $|1+e^{i\varphi}|\le2$. With $\rho=r^2$, $\varphi=2t$:
$|\Phi_r(t)|\le2\,(2|\cos t|)^{-1/2}\in L^1(\mathbb T)$. By dominated convergence $\hat\Phi(n)=\lim_{r\to1}\hat\Phi_r(n)$. $\square$

**Lemma 2 (reflection identity) [proved].** $\overline{z\Phi}=\operatorname{sgn}(\cos t)\,\Phi$ for $\cos t\ne0$.

*Proof.* By (1.1), $z\Phi^2=\dfrac{z}{1+z^2}=\dfrac1{\bar z+z}=\dfrac1{2\cos t}$ is real. Hence
$\overline{z\Phi}=\overline{z\Phi}\,\bar\Phi\cdot\Phi/|\Phi|^2=\overline{z\Phi^2}\cdot\Phi/|\Phi|^2
=\dfrac{2|\cos t|}{2\cos t}\,\Phi=\operatorname{sgn}(\cos t)\,\Phi$. $\square$

## 2. The counterexample on $\mathbb T$

$$
f:=\Phi+\overline{z\Phi},\qquad g:=z\Phi+\bar z\,\overline{z\Phi}.
$$

**Proposition 1 [proved].**
1. (explicit form) $f=2\Phi\,\mathbf 1_{\{\cos t>0\}}$ and $g=(z+\bar z\operatorname{sgn}\cos t)\Phi$, i.e. $g=2\cos t\,\Phi$ on
   $\{\cos t>0\}$ and $g=2i\sin t\,\Phi$ on $\{\cos t<0\}$. Concretely: on $(-\frac\pi2,\frac\pi2)$,
   $f=2e^{-it/2}(2\cos t)^{-1/2}$ and $g=e^{-it/2}(2\cos t)^{1/2}$; on $(\frac\pi2,\frac{3\pi}2)$, $f=0$ and
   $g=2i\sin t\,e^{-i(t-\pi)/2}(2|\cos t|)^{-1/2}$.
2. (integrability) $f,g\in L^p(\mathbb T)$ for every $p<2$; neither lies in $L^2$.
3. (spectra) $\operatorname{spec}f=S=\{0,2,4,\dots\}\cup\{-1,-3,\dots\}$ and $\operatorname{spec}g=\mathbb Z\setminus S=\{1,3,5,\dots\}\cup\{-2,-4,\dots\}$.
4. (product) $f\bar g=|f||g|=2\cdot\mathbf 1_{\{\cos t>0\}}=1+\operatorname{sgn}\cos t$ a.e.; in particular $f\bar g\in L^\infty$.
5. (integral) $\int_{\mathbb T}f\bar g\,dm=1\ne0$, although $\hat f(n)\overline{\hat g(n)}=0$ for every $n$.

*Proof.* (1) Lemma 2 gives $f=(1+\operatorname{sgn}\cos t)\Phi$ and $g=z\Phi+\bar z\operatorname{sgn}(\cos t)\Phi$; the concrete formulas
follow from the explicit form of $\Phi$ in section 1.

(2) $|f|=2(2|\cos t|)^{-1/2}\mathbf 1_{\{\cos t>0\}}$; $|g|=(2|\cos t|)^{1/2}\le\sqrt2$ on $\{\cos t>0\}$ and
$|g|=2|\sin t|(2|\cos t|)^{-1/2}$ on $\{\cos t<0\}$. Near $t=\pm\frac\pi2$ these behave like $|\cos t|^{-1/2}$ on one side, so both
are in $L^p$ iff $p<2$.

(3) By the elementary rules, $\widehat{\overline{z\Phi}}(n)=\overline{\widehat{z\Phi}(-n)}=\overline{\hat\Phi(-n-1)}$ and
$\widehat{\bar z\,\overline{z\Phi}}(n)=\widehat{\overline{z\Phi}}(n+1)=\overline{\hat\Phi(-n-2)}$. Hence
$$
\hat f(n)=\hat\Phi(n)+\overline{\hat\Phi(-n-1)},\qquad \hat g(n)=\hat\Phi(n-1)+\overline{\hat\Phi(-n-2)}.
$$
By Lemma 1 the first term of $\hat f(n)$ is nonzero exactly for $n\in\{0,2,4,\dots\}$ and the second exactly for
$n\in\{-1,-3,\dots\}$; these index sets are disjoint, so there is no cancellation and
$\hat f(n)=c_{n/2}$ ($n\ge0$ even), $c_{(-n-1)/2}$ ($n\le-1$ odd), $0$ otherwise. Likewise $\hat g(n)=c_{(n-1)/2}$ ($n\ge1$ odd),
$c_{(-n-2)/2}$ ($n\le-2$ even), $0$ otherwise. All $c_k\ne0$.

(4) On $\{\cos t>0\}$: $f\bar g=2\Phi\cdot2\cos t\,\bar\Phi=4\cos t\,|\Phi|^2=2$ by (1.1). On $\{\cos t<0\}$: $f=0$.

(5) $\int f\bar g\,dm=2\,m(\{\cos t>0\})=1$. $\square$

So $f,g$ satisfy every hypothesis of the question ($f,g\in L^1$, $|f||g|\in L^1$, disjoint — in fact complementary — spectra), and
the integral is $1$ (or $2\pi$ with unnormalised arclength). **The answer to Nazarov's question is negative.**

**Independent cross-check of (3) for $f$ (closed form).** From (1),
$\hat f(n)=\frac1\pi\int_{-\pi/2}^{\pi/2}(2\cos t)^{-1/2}\cos\bigl((n+\tfrac12)t\bigr)\,dt$. Gradshteyn–Ryzhik 3.631.9,
$\int_0^{\pi/2}\cos^{\nu-1}x\cos(ax)\,dx=\dfrac{\pi}{2^\nu\nu\,B\bigl(\frac{\nu+a+1}2,\frac{\nu-a+1}2\bigr)}$ ($\operatorname{Re}\nu>0$), with
$\nu=\frac12$, $a=n+\frac12$, gives
$$
\hat f(n)=\frac{\sqrt\pi}{\Gamma\!\left(1+\frac n2\right)\Gamma\!\left(\frac{1-n}2\right)} .
$$
This vanishes exactly at the poles of the denominator, $n\in\{1,3,5,\dots\}\cup\{-2,-4,\dots\}=\mathbb Z\setminus S$, and reproduces
$c_k$ elsewhere ($n=0,-1\mapsto1$; $n=2,-3\mapsto-\frac12$; $n=4,-5\mapsto\frac38$; $n=6,-7\mapsto-\frac5{16}$).

## 3. Numerical sanity check [numerical]

30-digit tanh–sinh quadrature (split at $\pm\frac\pi2$, $0$, $\pi$) of $\hat f(n),\hat g(n)$ for $|n|\le10$ from the formulas in
Proposition 1(1): every predicted zero came out $\le2\cdot10^{-16}$ in modulus (limited by the endpoint singularities); every
predicted nonzero value matched $c_k\in\{1,-\frac12,\frac38,-\frac5{16},\frac{35}{128},-\frac{63}{256}\}$ to all printed digits;
$\int f\bar g\,dm=1.000000000000000$. The identities $\Phi+\overline{z\Phi}=2\Phi\mathbf 1_{\{\cos t>0\}}$,
$z\Phi+\bar z\overline{z\Phi}=$ (formula in (1)) and $f\bar g=1+\operatorname{sgn}\cos t$, with $\Phi$ computed from the principal
power, held at 200 random points to within $1.4\cdot10^{-26}$. Script (scratch, not saved in the repository):

```python
import mpmath as mp; mp.mp.dps = 30; pi = mp.pi
def f(t): return 2*mp.exp(-0.5j*t)*(2*mp.cos(t))**-0.5 if mp.cos(t) > 0 else mp.mpc(0)
def g(t):
    c = mp.cos(t)
    return mp.exp(-0.5j*t)*mp.sqrt(2*c) if c > 0 else 2j*mp.sin(t)*mp.exp(-0.5j*(t-pi))*(2*abs(c))**-0.5
B = [-pi/2, 0, pi/2, pi, 3*pi/2]
coef = lambda h, n: mp.quad(lambda t: h(t)*mp.exp(-1j*n*t), B)/(2*pi)
print([(n, mp.nstr(coef(f, n), 6), mp.nstr(coef(g, n), 6)) for n in range(-10, 11)])
print(mp.quad(lambda t: f(t)*mp.conj(g(t)), B)/(2*pi))
```

## 4. Mechanism (heuristic; the proof is section 2)

Split by parity of frequencies: $f_0=\Phi$ (spectrum $\{0,2,\dots\}$), $f_1=\overline{z\Phi}$ ($\{-1,-3,\dots\}$),
$g_0=\bar z^2\bar\Phi$ ($\{-2,-4,\dots\}$), $g_1=z\Phi$ ($\{1,3,\dots\}$). Then
$$
f_0\bar g_0=\frac{z^2}{1+z^2}=\frac12+\frac i2\tan t,\qquad f_1\bar g_1=\frac12-\frac i2\tan t,\qquad
f_0\bar g_1+f_1\bar g_0=(z+\bar z)|\Phi|^2=\operatorname{sgn}\cos t .
$$
Each piece separately has size $\asymp|\cos t|^{-1}$ and is not integrable; only the sums are. The nonzero integral comes from the
analytic function $F(z)=z^2/(1+z^2)$: $F(0)=0$, yet $\operatorname{Re}F=\frac12$ a.e. on $\mathbb T$. For $w=z^2$, $|w|=\rho<1$,
$\operatorname{Re}\frac w{1+w}=\frac12-\frac12\cdot\frac{1-\rho^2}{|1+w|^2}$; the Poisson term has mean $\frac12$ for every $\rho$
and concentrates at $w=-1$ (i.e. at $t=\pm\frac\pi2$) as $\rho\to1$. So the "Parseval mass" sits in point masses at the two singular
points, where the a.e. product $f\bar g$ cannot see it. The single structural fact that makes everything work is that $z\Phi^2$ is
real on $\mathbb T$ (Lemma 2), which makes $\Phi$ and $\overline{z\Phi}$ cancel on one half of the circle and double on the other.

Consistency with the known positive cases: neither $f$ nor $g$ is in $L^2$, so no pair $L^p\times L^{p'}$ applies; $S$ and
$\mathbb Z\setminus S$ are both infinite in both directions, so no cut separates them; and the parity components $f_j\bar g_j$ are
individually non-integrable, which is forced (if $f_0\bar g_0$ and $f_1\bar g_1$ were integrable, the question would reduce to the same
question for each parity class).

## 5. The line $\mathbb R$

Fourier transform on $\mathbb R$: $\hat h(\xi)=\int_{\mathbb R}h(x)e^{-ix\xi}\,dx$; for $h\in L^1(\mathbb R)$, $\operatorname{spec}h:=\operatorname{supp}\hat h$
(a closed set; $\hat h$ is continuous).

Fix $a\in(0,\frac12)$ and $\chi\in C_c^\infty((-a,a))$, $\chi\ge0$, $\chi\not\equiv0$; let $\psi(x)=\frac1{2\pi}\int\chi(\xi)e^{ix\xi}\,d\xi$.
Then $\psi$ is a Schwartz function with $\hat\psi=\chi$, and $\psi$ extends to a nonzero entire function, so its real zeros are
isolated and $|\psi|^2>0$ a.e. Regard $f,g$ of section 2 as $2\pi$-periodic functions on $\mathbb R$ and set
$$
f_{\mathbb R}:=f\psi,\qquad g_{\mathbb R}:=g\psi .
$$

**Proposition 2 [proved].**
1. $f_{\mathbb R},g_{\mathbb R}\in L^p(\mathbb R)$ for every $1\le p<2$ (in particular in $L^1(\mathbb R)$).
2. $|f_{\mathbb R}||g_{\mathbb R}|=2\cdot\mathbf 1_{\{\cos x>0\}}|\psi|^2\in L^1\cap L^\infty$, and
   $\int_{\mathbb R}f_{\mathbb R}\overline{g_{\mathbb R}}\,dx=2\int_{\{\cos x>0\}}|\psi|^2\,dx>0$.
3. $\operatorname{spec}f_{\mathbb R}=\bigcup_{n\in S}(n+\operatorname{supp}\chi)$ and $\operatorname{spec}g_{\mathbb R}=\bigcup_{n\notin S}(n+\operatorname{supp}\chi)$;
   these closed sets are disjoint, indeed at distance $\ge1-2a>0$.

*Proof.* (1) With $I_k=[2\pi k,2\pi(k+1)]$:
$\int_{\mathbb R}|f\psi|^p\le\sum_k\sup_{I_k}|\psi|^p\int_{I_k}|f|^p=2\pi\|f\|_{L^p(\mathbb T)}^p\sum_k\sup_{I_k}|\psi|^p<\infty$,
since $|\psi(x)|\le C(1+|x|)^{-2}$ and $f\in L^p(\mathbb T)$ by Proposition 1(2). Same for $g$.

(2) Immediate from Proposition 1(4); the integral is positive because $\{\cos x>0\}$ has positive measure and $|\psi|^2>0$ a.e.

(3) Let $h\in L^1(\mathbb T)$ and $\sigma_Nh=\sum_{|n|\le N}(1-\frac{|n|}{N+1})\hat h(n)e^{inx}$ its Fejér means, so
$\|\sigma_Nh-h\|_{L^1(\mathbb T)}\to0$. The estimate in (1) with $p=1$ gives $\|(\sigma_Nh-h)\psi\|_{L^1(\mathbb R)}\to0$, hence
$\widehat{(\sigma_Nh)\psi}\to\widehat{h\psi}$ uniformly on $\mathbb R$. Now
$\widehat{(\sigma_Nh)\psi}(\xi)=\sum_{|n|\le N}(1-\frac{|n|}{N+1})\hat h(n)\chi(\xi-n)$, and for each $\xi$ at most one $n$ has
$\chi(\xi-n)\ne0$ (because $\operatorname{supp}\chi\subset(-a,a)$ with $a<\frac12$). Letting $N\to\infty$,
$\widehat{h\psi}(\xi)=\hat h(n)\chi(\xi-n)$ when $|\xi-n|<\frac12$, and $=0$ when $\xi\in\frac12+\mathbb Z$. Applying this to
$h=f$ and $h=g$ and using Proposition 1(3) gives the supports. Each union is locally finite, hence closed; a point of the first and a
point of the second lie in $[n-a,n+a]$ and $[m-a,m+a]$ with $n\ne m$, so their distance is $\ge1-2a$. $\square$

So the line version fails as well, even with uniformly separated spectra and $f_{\mathbb R},g_{\mathbb R}\in L^1\cap L^{2-}$,
$f_{\mathbb R}\overline{g_{\mathbb R}}\in L^1\cap L^\infty$.

Remark (necessity of unbounded spectra on $\mathbb R$). If $\operatorname{supp}\hat g$ is compact, then $\hat g\in L^1$, Fourier
inversion holds for $g$, and Fubini gives $\int f\bar g\,dx=\frac1{2\pi}\int\hat f\,\overline{\hat g}\,d\xi=0$ for every
$f\in L^1(\mathbb R)$. So in any counterexample on $\mathbb R$ both spectra are unbounded (on $\mathbb T$: both infinite), as in
Proposition 2.

## 6. Claim ledger (Phase 1)

- [proved] Proposition 1: circle counterexample $f=2\Phi\mathbf 1_{\{\cos t>0\}}$, $g=(z+\bar z\operatorname{sgn}\cos t)\Phi$;
  complementary spectra, $f,g\in\bigcap_{p<2}L^p$, $f\bar g=2\cdot\mathbf 1_{\{\cos t>0\}}$, $\int f\bar g\,dm=1$.
- [proved] Proposition 2: line counterexample $f\psi$, $g\psi$ with $\operatorname{supp}\hat\psi\subset(-\frac12,\frac12)$.
- [proved] closed-form cross-check $\hat f(n)=\sqrt\pi/(\Gamma(1+\frac n2)\Gamma(\frac{1-n}2))$ (cited formula GR 3.631.9).
- [numerical] section 3 (evidence only).

## 7. Phase 2 — comparison with `constructor_A.md` (written after Phase 1 was complete)

- **Version audited:** `targets/nazarov-q11/constructor_A.md`, 771 lines, sha256 `8b99fbb2…dc7361437b7`, last commit `5468499`
  (2026-12-06 08:53 UTC).
- **Scope:** its counterexamples — Theorem 1 (circle), Theorem L (line), the additional family Theorem G with Lemma G5 and
  Cor 2.8 — and the derived counterexamples (Lemma I(iv)–(v), Lemma F0, Cor E2) at the level of their reductions. The positive
  results (Theorem N, Lemma 2C, Theorem F's case analysis, Prop E, §9) were **not** audited.

### 7.1 Theorem 1 versus Proposition 1: the same pair

- A's pair is $f=\Phi+e^{-it}\bar\Phi=\Phi+\overline{z\Phi}$, $g=e^{it}\Phi+e^{-2it}\bar\Phi=z\Phi+\bar z\,\overline{z\Phi}$:
  identical to Proposition 1 (same $\Phi$, same spectra $A_\star=S$ and $\mathbb Z\setminus S$, same
  $f\bar g=1+\operatorname{sgn}\cos t$, same integral $1$). A's explicit forms (d) agree with mine; e.g. on
  $(\frac\pi2,\frac{3\pi}2)$, $-\sqrt2\sin t\,|\cos t|^{-1/2}e^{-it/2}=2i\sin t\,e^{-i(t-\pi)/2}(2|\cos t|)^{-1/2}$. A's (a)–(c)
  are exactly the level-1 claim ($f,g\in\bigcap_{p<2}L^p$, complementary spectra, $|f\bar g|\le2$, $\int f\bar g\,dm=1$).
- The proof routes differ only cosmetically. A gets $\hat\Phi$ from Lemma L0 (binomial boundary function $h_{1/2}$) plus the
  dilation Lemma L0'; I used Abel means of $(1+r^2e^{2it})^{-1/2}$ directly. Both use dominated convergence with equivalent
  majorants (A: $|1+\rho e^{i\theta}|\ge\sqrt2|\cos(\theta/2)|$ for $\rho\ge\frac12$; mine: $|1+\rho e^{i\varphi}|\ge\frac14|1+e^{i\varphi}|$).
  A computes $f\bar g$ by expansion, $2\cos t|\Phi|^2+2\operatorname{Re}(e^{2it}\Phi^2)$; I used the reflection identity
  $\overline{z\Phi}=\operatorname{sgn}(\cos t)\Phi$.
- Checked line by line: the coefficient bookkeeping ($n$ and $-n-1$, resp. $n-1$ and $-n-2$, have opposite parity, so at most
  one term is nonzero and nothing cancels); $\operatorname{Re}\frac1{1+w}=\frac12$ on $\mathbb T\setminus\{-1\}$; the case
  $t=\pi+u$ in (d). No errors.
- Remark 1.1 (Poisson means: $u_r=1-P_{r^2}(2t-\pi)$, $v_r\to\operatorname{sgn}\cos t$ in $L^1$, hidden mass
  $-\frac12(\delta_{\pi/2}+\delta_{-\pi/2})$) is the rigorous form of my heuristic in section 4. I checked
  $|1+w|\ge\max(1-r^2,2r|\cos t|)$, $|v_r|\le3$ for $r\ge\frac12$, and $|v_r|\le4$ for $r<\frac12$.

### 7.2 Theorem L (line)

This is the same transference as Proposition 2: Fejér means of the periodic factor, times a cutoff whose Fourier transform is
supported in $(-\frac12,\frac12)$. A uses $\varphi=(\sin(\delta x/2)/(\delta x/2))^2$ with $\delta=\frac14$ instead of a
$C_c^\infty$ bump. Checked: the Fourier pair $\hat\varphi=(2\pi/\delta)(1-|\xi|/\delta)_+$; the periodisation bound with
$S(\varphi)<\infty$ (since $\varphi\le\min(1,4/(\delta x)^2)$); the vanishing of $\hat F$ where $\operatorname{dist}(\xi,\operatorname{spec}f)\ge\delta$
via uniform convergence; the separation $1-2\delta=\frac12$; and the positivity of $\int(1+\operatorname{sgn}\cos x)\varphi^2$
($\varphi$ vanishes only on $8\pi\mathbb Z\setminus\{0\}$). Valid. Optional: the same bound gives $F,G\in L^p(\mathbb R)$ for
$1\le p<2$.

### 7.3 Theorem G ($f\bar g\equiv1$, $N\ge3$): beyond the level-1 claim, checked anyway

- Step 1 ($\operatorname{spec}f=A_{N,s}$): correct.
- Step 2: $a(t_k)=a(t)$; $e^{i(s-N)t_k}=\omega^{sk}e^{i(s-N)t}$; $a^N=(1+\zeta)^{-k}$ since $k\in\mathbb Z$;
  $x^N=\zeta^k(1+\zeta)^{-k}$ by $\overline{1+\zeta}=\bar\zeta(1+\zeta)$; $(-y)^N=-\zeta^{N-s}(1+\zeta)^{-k}$ by
  $(-1)^N\lambda^N=-1$; $D=\zeta^k(1+\zeta)^{1-k}$ by $N-s-k=1$; and $\prod_k(x+\omega^{-sk}y)=x^N-(-y)^N$ because $s$ is a unit
  mod $N$. Correct.
- Steps 3–4: the geometric-sum inversion of $1/(x+u)$; the extraction $g_\rho=x^{N-1-m}(-y)^m/D$ with $sm\equiv-\rho$;
  $|g_\rho|=|1+\zeta|^{\alpha-1}$; $\bar g_0=\zeta(1+\zeta)^{\alpha-1}$;
  $g_s=(-1)^{N-1}\lambda^{N-1}e^{ist}(1+\zeta)^{\alpha-1}$ by $N-1-s-k=0$. Correct.
- Step 5 (through Lemma P(ii), whose proof is elementary and correct): $\hat g=0$ on $N\mathbb Z_{\ge0}$ and on
  $s+N\mathbb Z_{<0}$. Correct. Step 6: $f\bar g=1$. Correct.
- Lemma G5: I rederived the arc formula $f=(2\cos\frac\theta2)^{-\alpha}e^{-i\alpha\theta/2}(1+\mu_me^{-it})$ and the zero
  locations for $\lambda_0$. Correct. This only affects the "$\Leftrightarrow$" in Theorem G(a),(b), not the counterexample.
- Independent check of the anchor case $(N,s)=(3,1)$ [proved]: with $a=(1+e^{3it})^{-1/3}$, $f=a+e^{-2it}\bar a$ and
  $g=e^{it}a^2+e^{-3it}\bar a^2-e^{-it}|a|^2$, the product $\bar f g$ reduces by hand to
  $e^{3it}a^3+e^{-3it}\bar a^3=2\operatorname{Re}\frac\zeta{1+\zeta}=1$. The three terms of $g$ visibly have spectra in
  $1+3\mathbb Z_{\ge0}$, $3\mathbb Z_{\le-1}$ and $2+3\mathbb Z$, all disjoint from $\operatorname{spec}f=3\mathbb Z_{\ge0}\cup(1+3\mathbb Z_{<0})$.
- [numerical] (my scratch runs): the closed form above agrees with $1/\bar f$ to $1.5\cdot10^{-27}$ at 300 random points. For
  $(N,s)=(3,1)$ and $(5,2)$, quadrature of $\hat g(n)$ on $\operatorname{spec}f$ gives residuals of $3\cdot10^{-6}$ and
  $1.7\cdot10^{-6}$ at 20 digits, and $9\cdot10^{-9}$ and $1.3\cdot10^{-9}$ at 35 digits. The residual has the same modulus for
  every $n$ and shrinks with working precision, so it is cancellation in $f$ near its zeros; off $\operatorname{spec}f$,
  $|\hat g(n)|=O(1)$. $\int f\bar g\,dm=1$ for $(3,1),(4,1),(5,2)$.
- Cor 2.8: (i) is the standard Fejér argument and is correct in both sub-cases. (ii) is correct; one grid point
  $j/N\in(1-\frac1q,\frac1p)$ with $1\le j\le N-2$ already suffices, so asking for three consecutive points is harmless.

### 7.4 Derived counterexamples (checked at the level of the reductions)

- Lemma I(iv) (finite modification) is correct: the correction terms are trigonometric polynomials, and their pairings vanish
  termwise because $\operatorname{spec}f\cap\operatorname{spec}g=\emptyset$.
- Lemma I(v) (dilation) is correct.
- Lemma F0's reduction $B(N',u)\cap u\mathbb Z=u\cdot B(N',1)$ is correct.
- Cor E2's integrability bookkeeping is correct.

### 7.5 Verdict (level 1)

**VALID.** My independent reconstruction (Proposition 1) produced exactly constructor A's Theorem 1 pair, with a different but
equivalent proof. The line statement fails by the same transference as A's Theorem L. Theorem G, which is outside the level-1
claim, is also correct as written. No issue affects correctness. Optional polish:
1. state in Theorem 1 that $f,g\notin L^2$ (immediate from (d));
2. record $F,G\in L^p(\mathbb R)$ for $1\le p<2$ in Theorem L;
3. in Cor 2.8(ii), note that one grid point suffices.
