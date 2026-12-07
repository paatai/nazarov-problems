STATUS: FINAL (2026-12-07 23:55 UTC) — blind reconstruction, LEVEL 1 (statements only; no key lemmas given). Q1: VALID WITH FIXES (false as written: quantifier over $r$, $u_n\not\equiv0$); Q2: VALID WITH FIXES (last sentence needs $r\le\pi/2$); Q3: INVALID as written, corrected version proved. Numerics in `code_blind/` (evidence only). Read: `targets/ROLES.md`,
`blind_statements.md`, `NOTE.md` §§1–3 only, NPS §6 (`data/src/P034/main.tex`). Not read: `NOTE.md` §4ff, `constructor_A.md`, `code_A/`, any audit file.

# Blind reconstruction — target quasisymmetry-scale (claims Q1–Q3)

## Verdict table

| Claim | Verdict | Key idea |
|---|---|---|
| **Q1** | **VALID WITH FIXES** — false as written | As written, either vacuous ($u_n\equiv0$ is allowed) or, with $u_n\not\equiv0$, **false**: for every nonzero $u$ vanishing at $\mathbf n$, $\mathrm{ratio}(u,B(\mathbf n,r))\to\frac12$ as $r\to0$ (Lemma 1.1), so no single $u_n$ works for *all* $r\le c/n$. **Fixes** (minor, fully specified): require $u_n\not\equiv0$, and either let $u$ depend on $r$, or restrict to $r\in[c/(8n),c/n]$ (then one $u_n$ gives $\le17/\log n$ for $n\ge n_0(c)$, Remark 1.8(b)). **Corrected (Theorem 1, proved):** for every $c<j_{0,1}$, $n\ge n_0(c)$ and **each** $r\in(0,c/n]$ there is $u=u_{n,r}\in\mathcal H_n\setminus\{0\}$, $u(\mathbf n)=0$ exactly, $\mathrm{ratio}(u,B(\mathbf n,r))\le 3/\log n$ (so $17/\log n$ holds a fortiori; $(1+o(1))/\log n$ is reachable). One $u$ serves all $r'\in[r/K,r]$ with $(2K+o(1))/\log n$. Question (b): **YES**, $r_n=c/n$. Mechanism: stereographic transplantation $T_n$ (= NPS's Lemma 6.1 basis) has an exact formula $T_ng(\zeta)=g(\zeta)+\int_\Gamma g(t\zeta)K_n(x,t)\,dt$ with **polynomial** kernel, so the path $\Gamma$ can be bent around the half-strip where the NPS function is huge; $T_n1=P_n(\cos\vartheta)$ gives the background $-P_n(\cos\vartheta)\le-\frac12J_0(c)<0$ on $B(\mathbf n,c/n)$, which is exactly where $c<j_{0,1}$ is used. |
| **Q2** | **VALID WITH FIXES** | (i) "not $\le0$ on a closed disc of radius $>\vartheta_{n,1}$": TRUE, sharp ($-P_n(\langle x,\cdot\rangle)$ at radius $\vartheta_{n,1}$); proof by Green's identity against the zonal harmonic + ODE uniqueness. (ii) $\vartheta_{n,1}\le j_{0,1}\lambda_n^{-1/2}$: TRUE, even $\vartheta_{n,1}<j_{0,1}/(n+\frac12)$ (Sturm comparison). (iii) "Consequently …": TRUE if $r\le\pi/2$ (more generally if $w<\pi-2\vartheta_{n,1}$), via a disc of radius $(r-w/2)/2$ in $D\setminus S$; **FALSE as written** for some caps larger than a hemisphere (explicit example, $n$ even $\ge4$, $r=\pi-\vartheta_{n,1}/4$, $w=\pi-\vartheta_{n,1}$). Irrelevant at the wavelength scale. |
| **Q3** | **INVALID as written**; corrected version VALID | Counterexample for every $n\ge1$: $f=-P_n(\langle y,\cdot\rangle)$, $s\downarrow\vartheta_{n,1}$: $\mathrm{ratio}(f,B(y,s))\to0$ while $\min_{x\in\{f=0\}}\mathrm{ratio}(f,B(x,2s))\ge m_0>0$ (numerically $\approx0.44$–$0.57$); so no constant (not just 4) works. The inclusion goes the other way: **corrected (proved):** if $s>\vartheta_{n,1}$ and $\mathrm{ratio}(f,B(y,2s))\le\varepsilon$, there is a zero $x\in B(y,s)$ with $\mathrm{ratio}(f,B(x,s))\le4\cos^2(s/2)\,\varepsilon\le4\varepsilon$ (centring halves the radius). |

All proofs below are my own; at level 1 I did not see the constructor's proof, so "agreement" can only be checked against the one-line mechanism given in the task file, which matches §1.

---

## 0. Conventions and standard facts

* $\mathbb S^2\subset\mathbb R^3$, $\mathbf n=(0,0,1)$, colatitude $\vartheta=\mathrm{dist}(\cdot,\mathbf n)$, longitude $\varphi$. **Stereographic coordinate** (from the south pole):
  $\zeta=\tan(\vartheta/2)e^{i\varphi}=(x_1+ix_2)/(1+x_3)$. Then $|\zeta|^2/(1+|\zeta|^2)=\sin^2(\vartheta/2)$, the area element is
  $dA=4(1+|\zeta|^2)^{-2}\,dA_\zeta$, the metric is conformal, $\Delta_{\mathbb S^2}=\frac14(1+|\zeta|^2)^2\Delta_\zeta$, and
  $B(\mathbf n,r)=\{|\zeta|\le\tan(r/2)\}$ for $0<r<\pi$ (a round disc).
* $\mathrm{Area}\,B(x,r)=2\pi(1-\cos r)$ for $0\le r\le\pi$; $B(x,r)=\mathbb S^2$ for $r\ge\pi$.
* **Ferrers functions.** (F1) DLMF 14.3.1 with $\mu=-j$: $\mathsf P_n^{-j}(\cos\vartheta)=\tan^j(\vartheta/2)\,{}_2F_1(-n,n+1;1+j;\sin^2\frac\vartheta2)/j!$.
  (F2) For $0\le j\le n$, $\mathsf P_n^{-j}(\cos\vartheta)e^{ij\varphi}\in\mathcal H_n\otimes\mathbb C$: by DLMF 14.9.3 and 14.6.1 it equals
  $\frac{(n-j)!}{(n+j)!}P_n^{(j)}(x_3)(x_1+ix_2)^j$, which is NPS Lemma 6.1 (Groemer, Lemma 3.5.3). (F3) $P_n(\cos\vartheta)={}_2F_1(-n,n+1;1;\sin^2\frac\vartheta2)$.
  [Numerically/symbolically re-checked: `code_blind/transplant_check.py` (a), (b).]
  *Self-contained proof that $U_j:=\zeta^jF_j(x)$, $F_j={}_2F_1(-n,n+1;1+j;\cdot)$, $x=|\zeta|^2/(1+|\zeta|^2)$, lies in $\mathcal H_n\otimes\mathbb C$ for
  $0\le j\le n$* (this is all that Lemma 1.2(a) uses). With $s=|\zeta|^2$, $U=\zeta^jh(s)$: $\Delta_\zeta U=4\partial_\zeta\partial_{\bar\zeta}U=4\zeta^j\big((j+1)h'+sh''\big)$, so
  $\Delta_{\mathbb S^2}U=-\lambda_nU$ reads $(j+1)h'+sh''+\lambda_n(1+s)^{-2}h=0$; substituting $s=x/(1-x)$, $h(s)=F(x)$ this becomes
  $x(1-x)F''+\big((1+j)-2x\big)F'+n(n+1)F=0$, the hypergeometric equation with $(a,b,c)=(-n,n+1,1+j)$, of which $F_j$ is the solution regular at $0$.
  So $U_j$ is an eigenfunction on $\mathbb S^2\setminus\{-\mathbf n\}$. By Euler's transformation $F_j(x)=(1-x)^j\,{}_2F_1(1+j+n,\,j-n;\,1+j;\,x)$, and for
  $j\le n$ the last factor is a polynomial; hence $|U_j|=|\zeta|^j(1+|\zeta|^2)^{-j}|\mathrm{poly}(x)|$ stays bounded as $\zeta\to\infty$, the singularity at
  $-\mathbf n$ is removable (bounded solution of $\Delta U=-\lambda_nU$ in a punctured disc), and $U_j$ is a global eigenfunction with eigenvalue
  $\lambda_n$, i.e. $U_j\in\mathcal H_n\otimes\mathbb C$. (For $j>n$ the factor ${}_2F_1(1+j+n,j-n;1+j;x)$ is not a polynomial and $U_j$ is unbounded
  near $-\mathbf n$.)
* **Mehler–Heine** (Szegő, *Orthogonal Polynomials*, Thm 8.1.1): $P_n(\cos(y/n))\to J_0(y)$ uniformly on compact sets.
* **Legendre zeros.** $P_n$ ($n\ge1$) has $n$ simple zeros in $(-1,1)$; the largest is $\cos\vartheta_{n,1}\ge0$, so $0<\vartheta_{n,1}\le\pi/2$; $P_n>0$ on $(\cos\vartheta_{n,1},1]$ and $P_n'(\cos\vartheta_{n,1})>0$.
* **NPS function** (NPS §6.1, (6.2)–(6.3), proof there; I re-checked that the $\bar\partial$-correction $u$ is bounded: on the layer $\Pi''\setminus\Pi'$ one has $|e^{e^\zeta}|\le e$ on $\{-1<x\le0\}$ and $\le\exp(-e^x/2)$ on $\{x>0,\ 2\pi/3<|y|\le4\pi/3\}$, an integrable bounded density, so its Cauchy transform is bounded): there are an entire $E$ and $c_4\ge1$ with
  $|E(z)|\le c_4$ for $z\notin\Pi_+:=\{\mathrm{Re}\,z\ge0,\ |\mathrm{Im}\,z|\le\pi/2\}$ and $|E(z)-e^{e^z}|\le c_4$ for $z\in\Pi_+$.
  Since $|e^{e^z}|=\exp(e^{\mathrm{Re}\,z}\cos\mathrm{Im}\,z)$, in particular $|E(z)|\le c_4+\exp(e^{\mathrm{Re}\,z})$ for all $z$.

---

## 1. Q1

### 1.1 Q1 is false as written (uniformity in $r$)

**Lemma 1.1.** Let $n\ge1$, $u\in\mathcal H_n$, $u\not\equiv0$, $u(\mathbf n)=0$. Then $\mathrm{ratio}(u,B(\mathbf n,r))\to\frac12$ as $r\to0$.

*Proof.* In the coordinate $\zeta$, $u$ is real-analytic near $0$ and $\Delta_\zeta u=-4\lambda_n(1+|\zeta|^2)^{-2}u$. Since $u\not\equiv0$ on $\mathbb S^2$ and $u$ is
real-analytic, $u\not\equiv0$ near $0$; write $u=\sum_{k\ge K}p_k$ (homogeneous parts), $p_K\not\equiv0$, $K\ge1$ because $u(0)=0$. The lowest homogeneous
part of $\Delta_\zeta u$ is $\Delta p_K$ (degree $K-2$), while every homogeneous part of the right-hand side has degree $\ge K$. Hence $\Delta p_K=0$, i.e.
$p_K=\mathrm{Re}(a\zeta^K)$ with $a\ne0$. For $|\xi|\le1$, $s^{-K}u(s\xi)\to\mathrm{Re}(a\xi^K)$ uniformly as $s\to0$. $\mathrm{Re}(a\xi^K)$ is positive on $K$
open sectors of total angle $\pi$ and negative on the other $K$; off the $2K$ nodal rays (a null set) $\mathbf 1\{u(s\xi)>0\}\to\mathbf 1\{\mathrm{Re}(a\xi^K)>0\}$, so by
dominated convergence $|\{\xi\in\mathbb D:u(s\xi)>0\}|\to\pi/2$. On $\{|\zeta|\le s\}$ the spherical density varies by the factor $(1+s^2)^2\to1$. Hence
$\mathrm{ratio}(u,B(\mathbf n,2\arctan s))\to\frac12$. $\square$

**Consequence.** Read literally, Q1 is satisfied by $u_n\equiv0$ (ratio $0$; non-vanishing is not required — the same omission is in question (b) of
`NOTE.md`). With the evidently intended requirement $u_n\not\equiv0$, Q1 as written ("there is $u_n$ … for every $r\le c/n$") is **false** for every
$n>e^{34}$ (where $17/\log n<\frac12$): by Lemma 1.1 every admissible $u_n$ has ratio $>17/\log n$ on all sufficiently small discs $B(\mathbf n,r)$.
The quantifiers must be "for every $r$ there is $u$", or $r$ must stay in a range $[c/(Kn),c/n]$ (Remark 1.8(b)).

### 1.2 Corrected statement

**Theorem 1.** For every $c\in(0,j_{0,1})$ there is $n_0(c)$ such that for every $n\ge n_0(c)$ and every $r\in(0,c/n]$ there is $u=u_{n,r}\in\mathcal H_n$,
$u\not\equiv0$, with $u(\mathbf n)=0$ and
$$\mathrm{ratio}(u,B(\mathbf n,r))\le\frac{3}{\log n}\qquad\Big(\le\frac{7}{\log\lambda_n}\Big).$$
In particular ($r=c/n$) question (b) has the answer **YES**, with $r_n=c/n$, $r_n\sqrt{\lambda_n}\to c$, for every $c\in(0,j_{0,1})$, i.e. $(b_c)$ holds for
all $c<j_{0,1}$; Q1's bound $17/\log n$ (which is $\le35/\log\lambda_n$ for $n\ge8$) holds a fortiori.

### 1.3 The transplantation and its polynomial-kernel formula

For a polynomial $g(\zeta)=\sum_{j=0}^nb_j\zeta^j$ of degree $\le n$ define, for $\zeta\in\mathbb C\cong\mathbb S^2\setminus\{-\mathbf n\}$,
$$T_ng(\zeta):=\sum_{j=0}^nb_j\,\zeta^jF_j(x),\qquad F_j(x):={}_2F_1(-n,n+1;1+j;x),\qquad x=x(\zeta)=\frac{|\zeta|^2}{1+|\zeta|^2}=\sin^2\frac\vartheta2 .$$

**Lemma 1.2.** (a) $T_ng$ is (the restriction of) an element of $\mathcal H_n\otimes\mathbb C$; hence $\mathrm{Re}\,T_ng\in\mathcal H_n$.
(b) $T_ng(\mathbf n)=b_0$, and $T_n1=P_n(\cos\vartheta)$.
(c) For every $\zeta$ and every piecewise $C^1$ path $\Gamma\subset\mathbb C$ from $0$ to $1$,
$$T_ng(\zeta)=g(\zeta)+\int_\Gamma g(t\zeta)\,K_n(x,t)\,dt,\qquad K_n(x,t):=\sum_{m=1}^n\frac{(-n)_m(n+1)_m}{m!\,(m-1)!}\,x^m(1-t)^{m-1}.$$
(d) $|K_n(x,t)|\le\sum_{m\ge1}\frac{(\lambda_nx)^m|1-t|^{m-1}}{m!\,(m-1)!}$.

*Proof.* (a) By (F1), $\zeta^jF_j(x)=j!\,\mathsf P_n^{-j}(\cos\vartheta)e^{ij\varphi}$, in $\mathcal H_n\otimes\mathbb C$ for $0\le j\le n$ by (F2).
(b) $\zeta^j=0$ at $\zeta=0$ for $j\ge1$; $F_0(x)=P_n(\cos\vartheta)$ by (F3) and $P_n(1)=1$.
(c) Since $(1+j)_m=(j+m)!/j!$ and $\int_0^1t^j(1-t)^{m-1}dt=j!(m-1)!/(j+m)!$, for $m\ge1$
$\frac{(-n)_m(n+1)_m x^m}{(1+j)_m\,m!}=\int_0^1t^j\,\frac{(-n)_m(n+1)_m}{m!(m-1)!}x^m(1-t)^{m-1}dt$. Summing over $1\le m\le n$ and adding the term $m=0$:
$F_j(x)=1+\int_0^1t^jK_n(x,t)\,dt$. Multiply by $b_j\zeta^j$ and sum over $j$: $T_ng(\zeta)=g(\zeta)+\int_0^1g(t\zeta)K_n(x,t)\,dt$. For fixed $\zeta$ the integrand
is a **polynomial in $t$** ($x$ is frozen at the value of the endpoint $\zeta$), so by Cauchy's theorem $[0,1]$ may be replaced by any path $\Gamma$ from $0$ to $1$.
(d) $|(-n)_m(n+1)_m|=\prod_{i=0}^{m-1}(n-i)(n+1+i)=\prod_{i=0}^{m-1}(\lambda_n-i(i+1))\le\lambda_n^m$. $\square$

(Remark: $T_n$ is NPS's transplantation $z^j\mapsto L_N^{(j)}(x_3)z^j/L_N^{(j)}(1)$ written in the coordinate $\zeta$ instead of $z=x_1+ix_2=2\zeta/(1+|\zeta|^2)$.
NPS need $\delta_N M_N<\kappa_N$, i.e. a radius so small that every multiplier $F_j(x)$ is within $\kappa_N/M_N$ of $1$. At radius $\asymp1/n$ the multipliers
differ from $1$ by $O(1)$ — $F_j(x)\approx j!(2/\varrho)^jJ_j(\varrho)$, $\varrho=n\vartheta$ — and the coefficients of the NPS polynomials are huge with
cancellation, so a coefficientwise estimate is hopeless; (c) replaces it.)

### 1.4 The NPS function, normalized

Fix $R>0$ with $e^{e^R}\ge3c_4+1$ and put $\Psi(w):=E(w+R)/E(R)-1$ (entire, $\Psi(0)=0$), and
$\theta_R:=(e^{e^R/2}+c_4+1)/(e^{e^R}-c_4)$, so $\theta_R\to0$ as $R\to\infty$.

**Lemma 1.3.** (i) $|\Psi(w)+1|\le\theta_R$ if $|\mathrm{Im}\,w|\ge\pi/2$.
(ii) $|\Psi(w)+1|\le\theta_R$ if $\mathrm{Re}\,w\le0$ and $e^{\mathrm{Re}\,w}\cos(\mathrm{Im}\,w)\le\frac12$.
(iii) $|\Psi(w)+1|\le2$ if $\mathrm{Re}\,w\le0$.
(iv) $\sup_{|w|\le s}|\Psi(w)|\le(2+c_4)\exp(e^{R+s})$ for $s\ge0$.

*Proof.* $|E(R)|\ge e^{e^R}-c_4\ge2c_4+1$. (i) If $|\mathrm{Im}\,w|>\pi/2$ or $\mathrm{Re}(w+R)<0$, then $w+R\notin\Pi_+$ and $|E(w+R)|\le c_4$; if
$|\mathrm{Im}\,w|=\pi/2$ and $w+R\in\Pi_+$, $|E(w+R)|\le c_4+\exp(e^{\mathrm{Re}(w+R)}\cos\frac\pi2)=c_4+1$. Divide by $|E(R)|$.
(ii),(iii) Let $\mathrm{Re}\,w\le0$, $q:=e^{\mathrm{Re}\,w}\cos\mathrm{Im}\,w\le1$. If $w+R\notin\Pi_+$, $|\Psi+1|\le c_4/(e^{e^R}-c_4)\le\theta_R\le2$. If $w+R\in\Pi_+$,
$|E(w+R)|\le c_4+\exp(e^Rq)$, so $|\Psi+1|\le(c_4+e^{e^R})/(e^{e^R}-c_4)\le2$ (as $e^{e^R}\ge3c_4$), and $\le\theta_R$ if $q\le\frac12$.
(iv) $|E(w+R)|\le c_4+\exp(e^{R+s})$ for $|w|\le s$, so $|\Psi|\le1+c_4+\exp(e^{R+s})\le(2+c_4)\exp(e^{R+s})$ (using $|E(R)|\ge1$). $\square$

So $\Psi\approx-1$ (to within $\theta_R$) except on the "bad set" $\{\mathrm{Re}\,w>0,|\mathrm{Im}\,w|<\frac\pi2\}\cup\{|w|<1.75\}$ (cf. (ii): $q>\frac12$,
$\mathrm{Re}\,w\le0$, $|\mathrm{Im}\,w|<\frac\pi2$ force $-\log2<\mathrm{Re}\,w\le0$, $|\mathrm{Im}\,w|<\frac\pi3$, hence $|w|<\log2+\frac\pi3<1.75$), and $|\Psi|$ is
astronomically large in most of the half-strip.

### 1.5 Taylor truncation at degree $n$

Write $\Psi(w)=\sum_{k\ge1}a_kw^k$, $\Phi_n(w):=\sum_{k=1}^na_kw^k$ (so $\Phi_n(0)=0$), $\rho_n:=\frac12\log n$, $\varepsilon_n:=\sup_{|w|\le\rho_n}|\Psi-\Phi_n|$.

**Lemma 1.4.** There is $n_2(R)$ such that $\varepsilon_n\le2(2+c_4)(2/3)^n$ for $n\ge n_2(R)$.

*Proof.* Put $s_k:=\log k-\log\log k-R$. For $k$ with $s_k>0$, Cauchy's inequality on $|w|=s_k$ and Lemma 1.3(iv) give
$|a_k|\le(2+c_4)e^{e^{R+s_k}}s_k^{-k}=(2+c_4)e^{k/\log k}s_k^{-k}$. For $|w|\le\rho_n$ and $k>n$ (so $\rho_n\le\frac12\log k$):
$|a_kw^k|\le(2+c_4)q_k^k$, $q_k:=e^{1/\log k}\log k/(2s_k)\to\frac12$. Take $n_2(R)$ with $s_k>0$, $q_k\le\frac23$ for $k>n_2(R)$; then
$\varepsilon_n\le(2+c_4)\sum_{k>n}(2/3)^k=2(2+c_4)(2/3)^n$. $\square$

### 1.6 The background

**Lemma 1.5.** Let $c\in(0,j_{0,1})$, $\beta:=J_0(c)>0$. There is $n_1(c)$ with $P_n(\cos\vartheta)\ge\beta/2$ for all $n\ge n_1(c)$, $\vartheta\in[0,c/n]$.

*Proof.* $J_0'=-J_1<0$ on $(0,j_{1,1})$, $j_{1,1}=3.83\ldots>j_{0,1}$, so $\min_{[0,c]}J_0=J_0(c)>0$; apply Mehler–Heine uniformly on $[0,c]$. $\square$

(This is the **only** place where $c<j_{0,1}$ enters. Numerically, $\min_{[0,c/n]}P_n(\cos\vartheta)$ is $-0.0037$ for $c=2.4$, $n=100$ and $+0.0019$ for
$n=1000$ (`zeros_check.py`): $n_0(c)$ must blow up as $c\uparrow j_{0,1}$.)

### 1.7 Proof of Theorem 1

Fix $c\in(0,j_{0,1})$, $\beta=J_0(c)$.

*Kernel constant.* For $n\ge1$, $r\le c/n$ and $|\zeta|\le\tan(r/2)$: $x=\sin^2(\vartheta/2)\le r^2/4$, so $\lambda_nx\le n(n+1)c^2/(4n^2)\le c^2/2$. By Lemma 1.2(d),
for $|t|\le1$ (so $|1-t|\le2$): $|K_n(x,t)|\le K_c:=\sum_{m\ge1}\frac{(c^2/2)^m2^{m-1}}{m!(m-1)!}=\frac c2I_1(2c)<\infty$.

*Parameters (all depending on $c$ only).* $M:=\max\{\pi,\ 30K_c/\beta\}$; $R=R(c)$ with $e^{e^R}\ge3c_4+1$ and $\theta_R\le\beta/(12(1+2K_c))$;
$n_0(c)\ge\max\{n_1(c),n_2(R)\}$ such that for all $n\ge n_0(c)$: $\varepsilon_n\le\min\{\frac1{20},\beta/(12(1+2K_c))\}$, $\rho_n>M$, $\log n\ge6M^2$ and
$(1+\tan^2\frac c{2n})^2\le1.1$.

*Construction.* Let $n\ge n_0(c)$, $r\in(0,c/n]$, $\delta:=\tan(r/2)$, $f(\zeta):=\Phi_n(\rho_n\zeta/\delta)$ — a polynomial of degree $\le n$ with $f(0)=0$ —
and $u:=\mathrm{Re}\,T_nf$. By Lemma 1.2(a),(b): $u\in\mathcal H_n$ and $u(\mathbf n)=\mathrm{Re}\,f(0)=0$ **exactly**. Explicitly
$u=\mathrm{Re}\sum_{k=1}^na_k(\rho_n/\delta)^kk!\,\mathsf P_n^{-k}(\cos\vartheta)e^{ik\varphi}$. By linearity and Lemma 1.2(b),
$$T_nf=T_n(f+1)-P_n(\cos\vartheta).$$

*Good set.* For $\zeta\in B(\mathbf n,r)$ put $W:=\rho_n\zeta/\delta$ ($|W|\le\rho_n$) and
$G:=\{\zeta:\ M\le|W|\le\rho_n\}\setminus\{\zeta:\ \mathrm{Re}\,W>0,\ |\mathrm{Im}\,W|\le\pi/2\}$.

**Claim.** $|T_n(f+1)(\zeta)|\le\beta/3$ for $\zeta\in G$. Consequently $u(\zeta)\le\beta/3-P_n(\cos\vartheta)\le\beta/3-\beta/2<0$ on $G$ (Lemma 1.5, since
$\vartheta\le r\le c/n$); in particular $u\not\equiv0$.

*Proof of the claim.* Choose a path $\gamma$ in the $w$-plane from $0$ to $W$:
Case A ($\mathrm{Re}\,W\le0$): $\gamma=[0,W]$. Case B ($\mathrm{Re}\,W>0$, hence $|\mathrm{Im}\,W|>\pi/2$ as $\zeta\in G$):
$\gamma=[0,i\sigma\frac\pi2]\cup[i\sigma\frac\pi2,W]$, $\sigma=\mathrm{sgn}\,\mathrm{Im}\,W$. Apply Lemma 1.2(c) to $g=f+1$ with $\Gamma=\gamma/W$
(substitute $t=w/W$; note $g(t\zeta)=\Phi_n(tW)+1$):
$$T_n(f+1)(\zeta)=\big(\Phi_n(W)+1\big)+\frac1W\int_\gamma\big(\Phi_n(w)+1\big)K_n\big(x,\tfrac wW\big)\,dw .$$
*Geometry:* $\gamma$ lies in the closed disc $\{|w|\le|W|\}$ (convexity; $\frac\pi2<M\le|W|$), so on $\gamma$: $|w/W|\le1$, $|K_n|\le K_c$, $|w|\le\rho_n$ hence
$|\Phi_n-\Psi|\le\varepsilon_n$; and $\mathrm{length}(\gamma)\le|W|+\pi\le2|W|$.
*Pointwise bounds on $\gamma$* (Lemma 1.3). Case A: every $w\in\gamma$ has $\mathrm{Re}\,w\le0$, so $|\Psi(w)+1|\le2$, and $|\Psi(w)+1|\le\theta_R$ unless
$|\mathrm{Im}\,w|<\frac\pi2$ and $e^{\mathrm{Re}\,w}\cos\mathrm{Im}\,w>\frac12$, which forces $|w|<1.75$; the radial segment meets $\{|w|<1.75\}$ in length $<1.75$.
Case B: on $[0,i\sigma\frac\pi2]$, $\mathrm{Re}\,w=0$, so $|\Psi+1|\le2$, and $\le\theta_R$ unless $|\mathrm{Im}\,w|<\pi/3$ (length $<1.75$); on
$[i\sigma\frac\pi2,W]$, $\mathrm{Im}\,w$ moves monotonically from $\sigma\frac\pi2$ to $\mathrm{Im}\,W$, so $|\mathrm{Im}\,w|\ge\frac\pi2$ and $|\Psi+1|\le\theta_R$
(this is where the path *avoids the half-strip where $\Psi$ is huge*).
*Endpoint:* $|\Psi(W)+1|\le\theta_R$: in Case B by (i); in Case A by (i) if $|\mathrm{Im}\,W|\ge\frac\pi2$, and otherwise
$\mathrm{Re}\,W\le-(M^2-\pi^2/4)^{1/2}<-\log2$, so (ii) applies.
Hence, using $(2+\varepsilon_n)\cdot1.75<3.6$ and $|W|\ge M$,
$$|T_n(f+1)(\zeta)|\le(\theta_R+\varepsilon_n)+\frac{K_c}{|W|}\Big[3.6+2|W|(\theta_R+\varepsilon_n)\Big]\le(1+2K_c)(\theta_R+\varepsilon_n)+\frac{3.6K_c}{M}\le\frac\beta6+0.12\,\beta<\frac\beta3 .\ \square$$

*Area.* $\{u>0\}\cap B(\mathbf n,r)\subset B(\mathbf n,r)\setminus G\subset\{|W|<M\}\cup\{\mathrm{Re}\,W>0,\ |\mathrm{Im}\,W|\le\frac\pi2,\ |W|\le\rho_n\}$. In the
$W$-plane this set has area $\le\pi M^2+\pi\rho_n$ (the half-strip part lies in $[0,\rho_n]\times[-\frac\pi2,\frac\pi2]$), while $B(\mathbf n,r)$ corresponds to
$\{|W|\le\rho_n\}$, of area $\pi\rho_n^2$. $\zeta\mapsto W$ is a homothety, and the spherical density $4(1+|\zeta|^2)^{-2}$ on $\{|\zeta|\le\delta\}$ lies in
$[4(1+\delta^2)^{-2},4]$. Therefore
$$\mathrm{ratio}(u,B(\mathbf n,r))\le(1+\delta^2)^2\Big(\frac1{\rho_n}+\frac{M^2}{\rho_n^2}\Big)=(1+\delta^2)^2\Big(\frac2{\log n}+\frac{4M^2}{\log^2n}\Big)\le\frac{1.1\,(2+0.67)}{\log n}<\frac3{\log n}.$$
Finally $\log\lambda_n\le2\log(n+1)\le2.2\log n$ gives $3/\log n\le6.6/\log\lambda_n$. $\blacksquare$

### 1.8 Remarks (uniformity, constants, sharpness of the hypotheses)

(a) **Uniformity in $n$.** Every $n\ge n_0(c)$ works (not a subsequence); the constant $3$ is uniform in $c$; only $n_0$ depends on $c$, through
$\beta=J_0(c)$, $K_c$, $M\approx30K_c/\beta$, $R(c)$ and the Mehler–Heine rate. $n_0(c)$ is astronomically large ($\log n_0\ge6M^2$) and $\to\infty$ as $c\uparrow j_{0,1}$.

(b) **Uniformity in $r$.** For $r'\in(0,r]$ the same $u=u_{n,r}$ satisfies, by the same inclusion, $\mathrm{ratio}(u,B(\mathbf n,r'))\le(1+\delta^2)^2(1/\rho'+M^2/\rho'^2)$
with $\rho'=\rho_n\tan(r'/2)/\tan(r/2)\ge\rho_n(r'/r)\cos^2(r/2)$. Hence one $u$ works on the whole range $r'\in[r/K,r]$ with $(2K+o(1))/\log n$
(e.g. $K=8$ gives $\le17/\log n$ for large $n$). It cannot work down to $r'\to0$ (Lemma 1.1): the bound degenerates once $r'\lesssim r/\log n$.

(c) **Constant.** With $\rho_n=(1-\eta)\log n$ instead of $\frac12\log n$ (Lemma 1.4 with $q_k\to1-\eta$) the same proof gives
$\mathrm{ratio}\le(1+o(1))/((1-\eta)\log n)$; so $(1+o(1))/\log n=(2+o(1))/\log\lambda_n$ is reachable at $r=c/n$. Not optimized further.

(d) **Why the path must be bent.** For $W=\frac{\rho_n}2+i(\frac\pi2+1)$ the straight segment $[0,W]$ stays in the half-strip for
$\tau\le0.61$ ($w=\tau W$); at $\tau=\frac12$, $w=\frac{\rho_n}4+1.285i$ and $|\Psi(w)+1|\approx\exp\big(e^R(e^{\rho_n/4}\cos1.285-1)\big)=\exp\big(e^R(0.28\,n^{1/8}-1)\big)$,
superpolynomially large in $n$: the straight (Vekua-type) formula gives no control. The polynomial kernel makes the formula path-independent; this is
the whole point.

(e) **Role of $c<j_{0,1}$.** Used only in Lemma 1.5. For $c>j_{0,1}$: $\vartheta_{n,1}<j_{0,1}/(n+\frac12)<c/n$ (Prop. 2.2), so $-P_n(\cos\vartheta)>0$ on the
annulus $\vartheta_{n,1}<\vartheta<\min(c/n,\vartheta_{n,2})$, of area fraction $\to1-(j_{0,1}/c)^2$ (for $c\le j_{0,2}$), and this construction fails.
By Prop. 2.3 no construction whose positivity set lies in a strip of width $w$ around a diameter can work for $r>2\vartheta_{n,1}+w/2$. The endpoint
$c=j_{0,1}$ is not covered by this proof.

(f) **Exact vanishing.** $u(\mathbf n)=0$ holds exactly because $\Psi(0)=0$, the Taylor polynomial has no constant term, and $T_n(\zeta^j)(\mathbf n)=0$ for $j\ge1$.

---

## 2. Q2

### 2.1 No non-positive disc of radius $>\vartheta_{n,1}$

**Proposition 2.1.** Let $n\ge1$, $f\in\mathcal H_n$, $f\not\equiv0$, $x\in\mathbb S^2$, $s>\vartheta_{n,1}$. Then $f$ is not $\le0$ on $B(x,s)$.
The threshold is sharp: $-P_n(\langle x,\cdot\rangle)\le0$ on $B(x,\vartheta_{n,1})$.

*Proof.* Suppose $f\le0$ on $B(x,s)$. Let $Z:=P_n(\langle x,\cdot\rangle)\in\mathcal H_n$ and $C:=B(x,\vartheta_{n,1})$, a cap with smooth boundary
($0<\vartheta_{n,1}\le\pi/2$). Then $Z=0$ on $\partial C$ and its outer normal derivative is
$\partial_\nu Z=\frac{d}{d\vartheta}P_n(\cos\vartheta)\big|_{\vartheta_{n,1}}=-\sin\vartheta_{n,1}\,P_n'(\cos\vartheta_{n,1})<0$. Green's second identity on $C$, with
$\Delta f=-\lambda_nf$, $\Delta Z=-\lambda_nZ$:
$0=\int_C(f\Delta Z-Z\Delta f)\,dA=\oint_{\partial C}(f\partial_\nu Z-Z\partial_\nu f)\,d\ell=\oint_{\partial C}f\,\partial_\nu Z\,d\ell .$
The integrand is continuous and $\ge0$ ($f\le0$, $\partial_\nu Z<0$), so $f=0$ on $\partial C$. Since $s>\vartheta_{n,1}$, $\partial C$ lies in the interior of
$B(x,s)$, where $f\le0$; so every point of $\partial C$ is an interior maximum of $f$ and $\nabla f=0$ on $\partial C$. In geodesic polar coordinates
$(\vartheta,\varphi)$ about $x$ write $f=\sum_{|k|\le n}c_k\,y_k(\vartheta)e^{ik\varphi}$, $y_k(\vartheta)=\mathsf P_n^{|k|}(\cos\vartheta)$ (the standard basis of
$\mathcal H_n\otimes\mathbb C$ adapted to the pole $x$). Taking the $k$-th Fourier coefficient of $f(\vartheta_{n,1},\cdot)=0$ and of
$\partial_\vartheta f(\vartheta_{n,1},\cdot)=0$: $c_ky_k(\vartheta_{n,1})=c_ky_k'(\vartheta_{n,1})=0$. But $y_k\not\equiv0$ solves
$y''+\cot\vartheta\,y'+(\lambda_n-k^2/\sin^2\vartheta)y=0$, which is regular at $\vartheta_{n,1}\in(0,\pi)$, so $(y_k,y_k')(\vartheta_{n,1})\ne(0,0)$. Hence all
$c_k=0$, $f\equiv0$: contradiction. (If $s\ge\pi$, $B(x,s)=\mathbb S^2$ and the same argument applies.) $\square$

### 2.2 The first zero

**Proposition 2.2.** For $n\ge1$: $\vartheta_{n,1}<\dfrac{j_{0,1}}{n+\frac12}<\dfrac{j_{0,1}}{\sqrt{n(n+1)}}=j_{0,1}\lambda_n^{-1/2}$.

*Proof.* Let $\nu=n+\frac12$. A direct computation from $Z''+\cot\vartheta\,Z'+\lambda_nZ=0$ ($Z=P_n(\cos\vartheta)$) shows that $y:=\sqrt{\sin\vartheta}\,Z$ satisfies
$y''+q_1y=0$, $q_1=\nu^2+\frac1{4\sin^2\vartheta}$; likewise $v:=\sqrt\vartheta\,J_0(\nu\vartheta)$ satisfies $v''+q_2v=0$, $q_2=\nu^2+\frac1{4\vartheta^2}$; and
$q_1>q_2$ on $(0,\pi)$. Suppose $\vartheta_{n,1}\ge\vartheta_*:=j_{0,1}/\nu$ (note $\vartheta_*\le2.405/1.5<\pi$). Then $y>0$, $v>0$ on $(0,\vartheta_*)$ and
$\mathcal W:=yv'-y'v$ satisfies $\mathcal W'=(q_1-q_2)yv>0$ there. Writing $y=\sqrt\vartheta\,g$, $v=\sqrt\vartheta\,h$ with $g,h$ smooth near $0$,
$\mathcal W=\vartheta(gh'-g'h)\to0$ as $\vartheta\to0^+$; hence $\mathcal W(\vartheta_*)>0$. But $v(\vartheta_*)=0$, $v'(\vartheta_*)=-\nu\sqrt{\vartheta_*}J_1(j_{0,1})<0$
and $y(\vartheta_*)\ge0$, so $\mathcal W(\vartheta_*)=y(\vartheta_*)v'(\vartheta_*)\le0$: contradiction. The second inequality is $(n+\frac12)^2>n(n+1)$. $\square$

(Checked numerically for $n\le200$ and $n\in\{300,500,1000,2000,3000\}$, `zeros_check.py`; e.g. $n=10$: $0.228944<0.229031<0.229291$.)

### 2.3 The strip consequence

**Proposition 2.3 (corrected form).** Let $n\ge1$, $f\in\mathcal H_n\setminus\{0\}$, $D=B(x,r)$, $\ell$ a geodesic diameter of $D$ (the arc of length $2r$
centred at $x$ on a great circle $\Gamma\ni x$), $w\ge0$, $S=\{y:\mathrm{dist}(y,\ell)<w/2\}$. If $r>2\vartheta_{n,1}+w/2$ **and** $w<\pi-2\vartheta_{n,1}$
(automatic when $r\le\pi/2$), then $f$ is not $\le0$ on $D\setminus S$.

*Proof.* (Automatic: $r\le\pi/2$ gives $w/2<r-2\vartheta_{n,1}\le\pi/2-2\vartheta_{n,1}$.) Put $r':=\min(r,\pi-w/2)$; both entries exceed $2\vartheta_{n,1}+w/2$, so
$s:=(r'-w/2)/2>\vartheta_{n,1}$; put $d:=(r'+w/2)/2\le\pi/2$. Let $N$ be a unit normal of the plane of $\Gamma$ and $p:=\cos d\,x+\sin d\,N$ (distance $d$ from
$x$ along the great circle orthogonal to $\Gamma$ at $x$). Then $\mathrm{dist}(p,\Gamma)=\arcsin|\langle p,N\rangle|=d$. For $y\in B(p,s)$:
$\mathrm{dist}(y,x)\le s+d=r'\le r$, so $y\in D$; and $\mathrm{dist}(y,\ell)\ge\mathrm{dist}(y,\Gamma)\ge d-s=w/2$ (distance to a set is 1-Lipschitz), so
$y\notin S$. Thus $B(p,s)\subset D\setminus S$ with $s>\vartheta_{n,1}$, and Prop. 2.1 applies. $\square$

**The unrestricted statement is false for large caps.** Let $n\ge4$ be even, $\vartheta:=\vartheta_{n,1}$ ($<2.405/4.5<2\pi/7$ by Prop. 2.2), $p$ a pole of
$\Gamma$, $f:=-P_n(\langle p,\cdot\rangle)$, $r:=\pi-\vartheta/4$, $w:=\pi-\vartheta$. Then $r>2\vartheta+w/2\iff\vartheta<2\pi/7$: true. Let $y\in D\setminus S$,
$\alpha:=\mathrm{dist}(y,\Gamma)$, $y_\Gamma$ its nearest point on $\Gamma$ (if $\alpha<\pi/2$). If $y_\Gamma\in\ell$, $\mathrm{dist}(y,\ell)=\alpha$, and
$\alpha\ge w/2$ gives $\mathrm{dist}(y,\{\pm p\})=\frac\pi2-\alpha\le\vartheta/2$. Otherwise $y_\Gamma$ lies on the complementary arc (length $2\pi-2r=\vartheta/2$),
within $\vartheta/4$ of an endpoint $e$ of $\ell$; by spherical Pythagoras $\cos\mathrm{dist}(y,e)=\cos\alpha\cos\mathrm{dist}(y_\Gamma,e)\ge\cos\alpha\cos(\vartheta/4)$, and
$\mathrm{dist}(y,e)\ge\mathrm{dist}(y,\ell)\ge\frac\pi2-\frac\vartheta2$ gives $\cos\alpha\le\sin(\vartheta/2)/\cos(\vartheta/4)<\sin\vartheta$, i.e.
$\mathrm{dist}(y,\{\pm p\})<\vartheta$. So $D\setminus S\subset B(p,\vartheta)\cup B(-p,\vartheta)$, where $f\le0$ ($n$ even, so $P_n(\langle p,y\rangle)=P_n(\cos\mathrm{dist}(y,\pm p))\ge0$
there). Hence $f\not\equiv0$ is $\le0$ on $D\setminus S$ although $r>2\vartheta_{n,1}+w/2$. (Confirmed by sampling for $n=4,6,10,30$: `q2_large_disc.py`,
$\max_{D\setminus S}f\approx-0.67$.) This is a degenerate regime ($r>\pi/2$, $w\approx\pi$) and does not affect the use at radius $\asymp1/n$.

---

## 3. Q3

### 3.1 Q3 as written is false

**Proposition 3.1.** For every $n\ge1$ and every $C<\infty$ there are $f\in\mathcal H_n\setminus\{0\}$, $y$, $s>\vartheta_{n,1}$ and $\varepsilon>0$ with
$\mathrm{ratio}(f,B(y,s))\le\varepsilon$ but $\mathrm{ratio}(f,B(x,2s))>C\varepsilon$ for **every** zero $x$ of $f$. (With $C=4$ this refutes Q3.)

*Proof.* $n=1$: $f=-x_3$, $y=\mathbf n$, $s=\frac\pi2+\tau$. $\mathrm{ratio}(f,B(\mathbf n,s))=-\cos s/(1-\cos s)=\sin\tau/(1+\sin\tau)=:\varepsilon$; the zeros
form the equator, $B(x,2s)=\mathbb S^2$ (as $2s>\pi$), and $\mathrm{ratio}=\frac12>C\varepsilon$ for small $\tau$ ($\sin\tau<1/7$ for $C=4$).

$n\ge2$: $f:=-P_n(\langle y,\cdot\rangle)$; its zero set $\mathcal N=\bigcup_k\{\mathrm{dist}(\cdot,y)=\vartheta_{n,k}\}$ is compact. Every zero is a sign change with
positive-area positive side: if $f\le0$ on an open $U\ni x_0$, $f(x_0)=0$, then $\Delta f=-\lambda_nf\ge0$ on $U$ and the strong maximum principle gives
$f\equiv0$ on $U$, hence everywhere (analyticity). Thus $g(x_0,s):=\mathrm{ratio}(f,B(x_0,2s))>0$ on $\mathcal N\times[\vartheta_{n,1},\pi/2]$; $g$ is continuous
($\mathrm{Area}(B(x,\rho)\triangle B(x',\rho'))\to0$), so $m_0:=\min g>0$. On the other hand, for $\vartheta_{n,1}<s<\min(\vartheta_{n,2},\pi/2)$ the positive set of
$f$ in $B(y,s)$ is the annulus $\vartheta_{n,1}<\mathrm{dist}(\cdot,y)\le s$, so
$\varepsilon(s):=\mathrm{ratio}(f,B(y,s))=\dfrac{\cos\vartheta_{n,1}-\cos s}{1-\cos s}\to0$ as $s\downarrow\vartheta_{n,1}$. Choose $s$ with $C\varepsilon(s)<m_0$. $\square$

Quantitatively (`q3_counterexample.py`, exact 1-D quadrature of the areas): with $s=1.01\,\vartheta_{n,1}$, $\varepsilon\approx0.0197$ and
$\min_{x\in\mathcal N}\mathrm{ratio}(f,B(x,2s))=0.568,\,0.443,\,0.493,\,0.492,\,0.492,\,0.492$ for $n=2,5,10,20,50,100$; with $s=1.05\,\vartheta_{n,1}$,
$4\varepsilon\approx0.34$–$0.37$ and the minimum is still $0.445$–$0.572$. Since $\varepsilon\to0$ while the minimum stays $\approx\frac12$, no bound
"$\le\phi(\varepsilon)$" with $\phi(0^+)=0$ can hold.

The error in Q3 is an inclusion in the wrong direction: a zero $x\in B(y,s)$ gives $B(y,s)\subset B(x,2s)$, which bounds the positive area in $B(y,s)$
by that in $B(x,2s)$, not conversely.

### 3.2 Corrected statement

**Proposition 3.2.** Let $n\ge1$, $f\in\mathcal H_n\setminus\{0\}$, $s>\vartheta_{n,1}$, and $\mathrm{ratio}(f,B(y,2s))\le\varepsilon$. Then there is a zero
$x\in B(y,s)$ of $f$ with
$$\mathrm{ratio}(f,B(x,s))\le\frac{\mathrm{Area}\,B(2s)}{\mathrm{Area}\,B(s)}\,\varepsilon\le4\varepsilon\qquad(=4\cos^2(s/2)\,\varepsilon\ \text{ if }2s\le\pi).$$
Equivalently: if $s>2\vartheta_{n,1}$ and $\mathrm{ratio}(f,B(y,s))\le\varepsilon$, some zero $x\in B(y,s/2)$ has $\mathrm{ratio}(f,B(x,s/2))\le4\varepsilon$.

*Proof.* By Prop. 2.1 applied to $f$ and to $-f$, $f$ takes a positive and a negative value on $B(y,s)$, which is path-connected; so $f(x)=0$ for some
$x\in B(y,s)$. Then $B(x,s)\subset B(y,2s)$, so $\mathrm{Area}(\{f>0\}\cap B(x,s))\le\varepsilon\,\mathrm{Area}\,B(2s)$. Finally
$\mathrm{Area}\,B(2s)/\mathrm{Area}\,B(s)=(1-\cos2s)/(1-\cos s)=4\cos^2(s/2)\le4$ if $2s\le\pi$, and $\le4\pi/(2\pi(1-\cos s))\le2$ if $2s>\pi$ (then $s>\pi/2$). $\square$

So "centring is free beyond the wavelength" survives in the corrected form: a non-centred disc of radius $s>2\vartheta_{n,1}$ (in particular
$s\ge2j_{0,1}\lambda_n^{-1/2}$) with ratio $\le\varepsilon$ yields a disc of radius $s/2$ centred at a zero with ratio $\le4\varepsilon$. For question (b) this
loses only a factor $2$ in the radius and $4$ in the constant.

---

## 4. Numerical evidence (`code_blind/`, single-threaded; evidence only)

* `transplant_check.py`: (a) $\zeta^jF_j(x)=j!\,\mathsf P_n^{-j}(\cos\vartheta)e^{ij\varphi}$ to relative error $3\times10^{-37}$ ($n=3,12,40$, all $j\le n$);
  (b) sympy: $\zeta^jF_j$ solves $\Delta_\zeta U+4\lambda_n(1+|\zeta|^2)^{-2}U=0$ exactly for all $0\le j\le n\le6$, and for $j\ge1$,
  ${}_2F_1(-n,n+1;1+j;1)=0$ iff $j\le n$ (for $j>n$, $\zeta^jF_j$ is unbounded as $\zeta\to\infty$, i.e. singular at $-\mathbf n$, so degree $\le n$ is
  necessary); (c) the kernel formula of Lemma 1.2(c)
  along the straight path and a bent complex path, error $4\times10^{-39}$; (d) the kernel bound of Lemma 1.2(d).
* `zeros_check.py`: Prop. 2.2 for $n\le3000$ (tested values); $\min_{[0,c/n]}P_n(\cos\vartheta)\to J_0(c)$ for $c=1,2,2.3,2.4$.
* `q3_counterexample.py`: the numbers in §3.1.
* `q2_large_disc.py`: the large-cap example in §2.3.

* `q1_toy_mechanism.py`, `q1_toy_diagnostics.py`: the Q1 mechanism at the wavelength scale with the toy entire function
  $\Psi(w)=\exp(50(e^w-1))-1$ (same properties as the normalized NPS function on $|w|\le3<3\pi/2$), $\rho=3$, $n=10^5$, $r=c/n$. The values of the genuine
  $u\in\mathcal H_n$ are computed by the path formula of Lemma 1.2(c) applied to the entire $\Psi+1$ (path independent; differs from the degree-$n$
  truncation by $(1+2K_c)\times$ Taylor tail, Cauchy bound $<e^{-49000}$). On a 120×120 grid of $\{|W|\le3\}$: off the half-strip
  $\{\mathrm{Re}\,W>0,|\mathrm{Im}\,W|\le\frac\pi2\}$, $u<0$ everywhere, with $\max u=-0.511,-0.223,-0.054$ for $c=1.5,2.0,2.3$ (i.e. $\approx-J_0(c)$, attained
  at the edge of the disc); the integral term is $\approx4\times10^{-3}$ in modulus; straight and bent paths agree to 10 digits; inside the half-strip $u$
  takes huge values of both signs ($+2\times10^{37}$, $-10^{21}$). So the positive set lies in the half-strip (area fraction $0.314$ at $\rho=3$). Evidence for the
  mechanism and the signs only; the asymptotic regime $\log n\gg M^2$ of the proof is far beyond computation.
* `q1_direct_vs_path.py`: for the genuine harmonic ($n=300$, $A=5$, $\rho=2$, $c=2$), the direct sum $\sum_ka_kW^kF_k(x)$ over the degree-$n$ Taylor
  polynomial (60 digits; cancellation scale $2\times10^{12}$) agrees with the bent-path integral of the entire $\Psi+1$ to $|\mathrm{diff}|\le4\times10^{-14}$ at
  five points off the half-strip, where $u=-0.34,-0.67,-0.29,-0.18,-0.22$. This validates Lemma 1.2(c), the path deformation and the scaling in the
  regime $r\asymp1/n$ on an actual element of $\mathcal H_{300}$.
* The Euler-transformation identity used in §0 was checked in exact rational arithmetic ($n\le40$, all $j\le n$, three values of $x$): no mismatch.

## 5. Comparison with the constructor's proof

Not performed (forbidden at level 1). The mechanism announced in the task file — exact integral formula for the NPS transplantation with polynomial
kernel, integration path avoiding the region where the NPS function is huge, order-one distortion equal to the background $-P_n(\cos\vartheta)$ — is
exactly what is reconstructed in §1 (Lemma 1.2(c), the paths of Cases A/B, Lemma 1.5). Points the auditor should check in the written proof:
(1) the quantifier over $r$ and $u_n\not\equiv0$ (§1.1); (2) that the path stays in the disc where the degree-$\le n$ truncation is accurate and in
$\{|t|\le1\}$ (or some bounded $t$-region) where the kernel is bounded uniformly in $n$; (3) the contribution of the bounded portion of the path near
$0$, which is $O(1/|W|)$, not small, and must be beaten by excising $\{|W|<M\}$ (area fraction $M^2/\rho_n^2$); (4) $c<j_{0,1}$ used through a lower bound
of $P_n(\cos\vartheta)$ uniform on the disc; (5) Q3's direction of inclusion.
