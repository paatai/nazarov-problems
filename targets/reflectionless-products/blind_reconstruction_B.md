# Blind reconstruction B — reflectionless-products (problem N060), second pass

Author line: Curated by Paata Ivanisvili.

**Role.** Blind reconstructor B. Task: prove or refute, with my own proofs, the claims R1–R5 of
`blind_statements_B.md`.

**Reading log.**
- Read: `targets/ROLES.md` and `blind_statements_B.md`.
- Read: the final paper `paper/reflectionless-products/main.tex`, in full. I took the definitions from it and used
  Theorem A, Lemmas `lem:local`, `lem:field`, `lem:truncated`, `lem:pointwise` and Proposition G(i), (ii).
- Read: `NOTE.md`. The file reader displayed the whole file. I used §§1–3. §§4–8 contain only claim tags and
  one-line summaries, no proofs, and nothing from them is used below.
- Read: `data/src/P111/main.tex`, only a search for the definitions of restricted growth and reflectionless (TeX
  lines 420–427). They agree with the paper.
- Literature: M. M. Fall, *Entire s-harmonic functions are affine*, Proc. AMS 144 (2016) 2587–2592. I checked the
  statement of Theorem 1.1 and the definition of $L^1_s$ in the published text.
- **Not opened:** `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, every audit file (`AUDIT.md`,
  `audit_hostile.md`, `code_hostile/`, `paper/.../AUDIT_paper_*.md`, `code_audit*/`, `STATUS.md`, `REVISIONS.md`),
  the earlier blind pass (`blind_reconstruction.md`, `code_blind/`), and all git history.

Scratch code and outputs are in `code_blind_B/`. All numerics are evidence only; no proof below uses them.

## Verdict summary

| claim | status | remark |
|---|---|---|
| R1 (Thm B1): $t_+^{\beta/2}dt$ is $k$-reflectionless | **[proved]** | Restricted growth, (H1) and $W_\nu\equiv-\frac{2}{2-\beta}$ on $(0,\infty)$ are all verified. Among $t_+^\gamma dt$, $\gamma=\beta/2$ is the only reflectionless exponent, both in $(\beta-1,\beta)$ and in the whole admissible range $(-1,\beta)$. |
| R2 (Thm B2): $\delta_{-1}+c_\beta t_+^{\beta/2}\big(\frac1{1+t}+\frac{2-\beta}{2\beta}\big)dt$ | **[proved]** | The key identity is proved by a Mellin–Barnes argument. The coefficient $\frac{2-\beta}{2\beta}$ is the only one that works. |
| R3 (Thm B3): half-line support and $\int^\infty\tau^{-\beta}d\nu<\infty$ imply a single atom | **[proved]** | Virial argument with clamps plus a growth lemma. (H1) is **not** needed. |
| R4 (Thm B4): $\nu_{\lambda,\kappa}$ is reflectionless for some $\kappa\in[\beta,1+\beta)$ | **[proved]** | In fact $\kappa\in(\beta,1+\beta)$: the endpoint $\kappa=\beta$ is impossible. |
| R5 (Prop B7): $W_\nu$ constant Lebesgue-a.e. implies $\nu=c\,m_1$ | **[proved]** | Two proofs: via Fall's Liouville theorem, and a self-contained Fourier proof. |

**Level reached: Level 2 (R1–R5).** I found no false claim.

Three by-products, each proved below unless marked numerical:
- In R4 the endpoint $\kappa=\beta$ is impossible ($D(\beta)=1$).
- For $\kappa=\beta/2$ the measure $\nu_{\lambda,\beta/2}$ has field identically $0$ on its atoms but is **not**
  reflectionless, by R3. This is a discrete analogue of Proposition G; there (H1) fails.
- Numerically, $\kappa^*(\lambda)\to1+\beta/2$ as $\lambda\downarrow1$, which is consistent with R1 in the continuum limit.

---------------------------------------------------------------------------------------------------------------

## 1. Setting and the tools taken from the paper

Throughout, $\beta\in(0,1)$ and $k(t)=\operatorname{sign}(t)|t|^{-\beta}$ with $k(0)=0$, so that $k(\lambda x)=\lambda^{-\beta}k(x)$
for $\lambda>0$. Here $\nu$ is a locally finite Borel measure on $\mathbb R$; atoms are allowed.

- $\nu$ has **restricted growth** if $\int(1+|t|)^{-1-\beta}d\nu<\infty$.
- A point $t$ is **admissible** if $\int_{|\tau-t|<1}|k(t-\tau)|d\nu(\tau)<\infty$.
- At admissible $t$ the **field** is the absolutely convergent integral
$$W_\nu(t)=\int_{\mathbb R}\big[k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\big]\,d\nu(\tau).$$
  The point $\tau=t$ is included, with $k(0)=0$.
- $\ell_\nu(g)$ is defined for $g\in\mathrm{Lip}_0(\mathbb R)$ with $\int g\,d\nu=0$ as in the paper.
- $\nu$ is **$k$-reflectionless** if it has restricted growth and $\ell_\nu(g)=0$ for all such $g$.
- **(H1)** means $\iint_{I\times I}|k(t-\tau)|\,d\nu\,d\nu<\infty$ for every bounded interval $I$. It is **not** part of
  the definition. It is the hypothesis under which reflectionlessness becomes the pointwise statement
  "$W_\nu$ is constant $\nu$-a.e." (the paper's sense of "the field is constant on the support").

Tools from the paper. I re-read each proof line by line and found no gap.

- **(T1)** `lem:field`(b). If $p,q$ are admissible, then $W_\nu(p)-W_\nu(q)=\int[k(p-\tau)-k(q-\tau)]\,d\nu(\tau)$, absolutely
  convergent.
- **(T2)** `lem:local`(b), the localisation formula, and `lem:truncated`:
  $\ell_\nu(g)=-\lim_{\varepsilon\to0}\int gW^{(J)}_\varepsilon d\nu$. Both are valid for every $\nu$ with restricted growth.
- **(T3)** `lem:pointwise`. Under (H1), $\nu$-a.e. point is admissible, $\ell_\nu(g)=-\int gW_\nu\,d\nu$, and $\nu$ is
  $k$-reflectionless iff $W_\nu$ is constant $\nu$-a.e.
- **(T4)** Theorem A. For $\mu=m_{d-1}\otimes\nu$, $\mu$ is reflectionless for the $s$-Riesz transform, $s=d-1+\beta$,
  iff $\nu$ is $k$-reflectionless.

I also need a local version of (T3).

**Lemma 1.1 (local pointwise criterion).** Let $\nu$ have restricted growth and let $O$ be an open interval. Assume
$\iint_{I\times I}|k|\,d\nu\,d\nu<\infty$ for every compact interval $I\subset O$. Then:
- $\nu$-a.e. point of $O$ is admissible;
- $\ell_\nu(g)=-\int gW_\nu\,d\nu$ for every $g\in\mathrm{Lip}_0(\mathbb R)$ with $\operatorname{supp}g\subset O$ and
  $\int g\,d\nu=0$.

*Proof.* Let $\operatorname{supp}g\subset[a,b]\subset O$, choose $\eta\in(0,1)$ with $I'=[a-\eta,b+\eta]\subset O$, choose
$R>\max(|a|,|b|)+1$ (so that $[a,b]\subset(-R+1,R-1)$, as `lem:truncated` and (eq. farbound) require), and let
$J=(-R,R)$.
- *Admissibility.* By Tonelli on $I'\times I'$, $\int_{I'}|k(t-\tau)|d\nu(\tau)<\infty$ for $\nu$-a.e. $t\in I'$. Such
  points with $t\in(a-\eta/2,b+\eta/2)$, $\eta<1$, are admissible, because the remaining part of the window
  $|\tau-t|<1$ is at distance $\ge\eta/2$ from $t$.
- *Domination.* For admissible $t\in[a,b]$, $W^{(J)}_\varepsilon(t)\to W^{(J)}(t)$. Using the bound (eq. farbound) of the
  paper,
$$|W^{(J)}_\varepsilon(t)|\le\int_{I'}|k(t-\tau)|\,d\nu(\tau)+\eta^{-\beta}\nu(J)+\beta R^{2+\beta}\int_{\mathbb R\setminus J}|\tau|^{-1-\beta}d\nu .$$
  The right-hand side is $\nu$-integrable over $[a,b]$ by the local hypothesis on $I'$.
- *Conclusion.* Dominated convergence and `lem:field`(a) give
  $\ell_\nu(g)=-\int g\,(W_\nu+C_J)\,d\nu=-\int gW_\nu\,d\nu$, since $\int g\,d\nu=0$. $\square$

---------------------------------------------------------------------------------------------------------------

## 2. R1: $t_+^{\beta/2}dt$ is $k$-reflectionless   **[proved]**

Let $\nu_\gamma=t_+^\gamma\,dt$, and write $W_\gamma:=W_{\nu_\gamma}$.

**Lemma 2.1.** Let $\gamma\in(-1,\beta)$.
- (a) $\nu_\gamma$ is locally finite and has restricted growth.
- (b) For $A>0$, $\iint_{[0,A]^2}|t-\tau|^{-\beta}(t\tau)^\gamma\,dt\,d\tau=2B(\gamma+1,1-\beta)\int_0^At^{1+2\gamma-\beta}dt$. Hence
  (H1) holds iff $\gamma>\beta/2-1$. On compact subintervals of $(0,\infty)$ the local hypothesis of Lemma 1.1 always
  holds.
- (c) Every $t\neq0$ is admissible.

*Proof.*
- (a) $\gamma>-1$ gives local integrability. Restricted growth holds because $\gamma-1-\beta<-1$.
- (b) By symmetry the integral is $2\int_0^At^\gamma\int_0^t(t-\tau)^{-\beta}\tau^\gamma\,d\tau\,dt$. The substitution
  $\tau=tu$ turns the inner integral into $t^{1-\beta+\gamma}B(\gamma+1,1-\beta)$. The last integral is finite iff
  $2+2\gamma-\beta>0$. On a compact $I\subset(0,\infty)$ the density is bounded and $|k|$ is locally integrable.
- (c) Near $t\ne0$ the density is bounded and $|t-\tau|^{-\beta}$ is integrable. $\square$

For $\gamma=\beta/2$: restricted growth holds since $\beta/2<\beta$, and (H1) holds since $\beta/2>\beta/2-1$.

**Lemma 2.2 (scaling).** Let $\gamma\in(\beta-1,\beta)$ and $p:=1+\gamma-\beta\in(0,1)$. For $t\neq0$ and $\lambda>0$,
$$W_\gamma(\lambda t)+\tfrac1p=\lambda^p\big(W_\gamma(t)+\tfrac1p\big).$$
Hence $W_\gamma(t)=A_\pm|t|^p-\frac1p$ for $\pm t>0$, where $A_+=W_\gamma(1)+\frac1p$ and $A_-=W_\gamma(-1)+\frac1p$.
For $\gamma=\beta-1$ (that is, $p=0$) the same computation gives $W_\gamma(\lambda t)=W_\gamma(t)+\log\lambda$.

*Proof.* For $\tau>0$ we have $-k(-\tau)=\tau^{-\beta}$. Substitute $\tau=\lambda\sigma$ and use the homogeneity of $k$:
$$W_\gamma(\lambda t)=\lambda^{1+\gamma-\beta}\int_0^\infty\big[k(t-\sigma)+\sigma^{-\beta}\mathbf 1_{\{\sigma>1/\lambda\}}\big]\sigma^\gamma d\sigma
=\lambda^p\Big[W_\gamma(t)+\int_0^\infty\sigma^{\gamma-\beta}\big(\mathbf 1_{\{\sigma>1/\lambda\}}-\mathbf 1_{\{\sigma>1\}}\big)d\sigma\Big].$$
For both $\lambda>1$ and $\lambda<1$ the last integral equals $(1-\lambda^{-p})/p$. The integrals are split legitimately:
$W_\gamma(t)$ converges absolutely by (c), and the correction is an integral of $\sigma^{\gamma-\beta}$ over a compact
subinterval of $(0,\infty)$. So $W_\gamma(\lambda t)=\lambda^pW_\gamma(t)+(\lambda^p-1)/p$. Applying this with $t=\pm1$ and
$\lambda=|t'|$ gives $W_\gamma(t')+\frac1p=|t'|^p\big(W_\gamma(\pm1)+\frac1p\big)$ for $\pm t'>0$. If $p=0$, the correction is
$\int_{1/\lambda}^1\sigma^{-1}d\sigma=\log\lambda$. $\square$

**Lemma 2.3 (the constants).** Let $\gamma\in(\beta-1,\beta)$ and $p=1+\gamma-\beta$. Then
$$A_+(\gamma)=B(\gamma+1,1-\beta)-\frac{\gamma}{p}B(\beta-\gamma,1-\beta)
=\frac{2\cos(\pi\beta/2)\,\Gamma(1-\beta)\Gamma(1+\gamma)}{\Gamma(2+\gamma-\beta)\,\sin(\pi(\beta-\gamma))}\;\sin\!\big(\pi(\tfrac\beta2-\gamma)\big),$$
$$A_-(\gamma)=-\frac{\Gamma(1+\gamma)\Gamma(\beta-1-\gamma)}{\Gamma(\beta)}>0 .$$
In particular $A_+(\gamma)=0$ iff $\gamma=\beta/2$, and
$$A_-(\beta/2)=\frac{\Gamma(1+\beta/2)\Gamma(\beta/2)}{(1-\beta/2)\Gamma(\beta)} .$$

*Proof of the formula for $A_+$.* We have
$$W_\gamma(1)=\int_0^1(1-\tau)^{-\beta}\tau^\gamma d\tau+\int_1^\infty\big[\tau^{-\beta}-(\tau-1)^{-\beta}\big]\tau^\gamma d\tau .$$
The first term is $B(\gamma+1,1-\beta)$. In the second substitute $\tau=1/u$. With $a:=\beta-\gamma-1=-p\in(-1,0)$ it
becomes
$$\mathcal J(a)=\int_0^1u^{a-1}\big[1-(1-u)^{-\beta}\big]du .$$
Use the decomposition $1-(1-u)^{-\beta}=[1-(1-u)^{1-\beta}]-u(1-u)^{-\beta}$. Both pieces are integrable against
$u^{a-1}$: the first is $\sim(1-\beta)u$ at $0$ and $a>-1$; the second gives $B(a+1,1-\beta)$. Integrate the first
piece by parts with $u^a/a$; the boundary term at $0$ vanishes, being $O(u^{a+1})$. This gives
$$\int_0^1u^{a-1}[1-(1-u)^{1-\beta}]du=\frac1a-\frac{1-\beta}aB(a+1,1-\beta),$$
and therefore
$$\mathcal J(a)=\frac1a-\frac{a+1-\beta}{a}B(a+1,1-\beta).$$
Now $a+1=\beta-\gamma$, $a+1-\beta=-\gamma$ and $a=-p$, so $\mathcal J(a)=-\frac1p-\frac\gamma pB(\beta-\gamma,1-\beta)$. Adding
$\frac1p$ gives the first expression for $A_+$.

*Trigonometric form.* By the reflection formula, $\Gamma(\beta-\gamma)\Gamma(1-\beta+\gamma)=\pi/\sin(\pi(\beta-\gamma))$ and
$\Gamma(1-\gamma)\Gamma(\gamma)=\pi/\sin(\pi\gamma)$. Hence
$$\frac\gamma p\,\frac{\Gamma(\beta-\gamma)}{\Gamma(1-\gamma)}=\frac{\Gamma(1+\gamma)}{\Gamma(2+\gamma-\beta)}\,\frac{\sin(\pi\gamma)}{\sin(\pi(\beta-\gamma))},$$
and at $\gamma=0$ both sides are $0$. Therefore
$$A_+=\frac{\Gamma(1-\beta)\Gamma(1+\gamma)}{\Gamma(2+\gamma-\beta)}\Big[1-\frac{\sin\pi\gamma}{\sin\pi(\beta-\gamma)}\Big],$$
and $\sin\pi(\beta-\gamma)-\sin\pi\gamma=2\cos\frac{\pi\beta}2\sin\pi(\frac\beta2-\gamma)$.

*Zeros of $A_+$.* For $\gamma\in(\beta-1,\beta)$, every factor other than $\sin\pi(\frac\beta2-\gamma)$ is positive:
- $\cos\frac{\pi\beta}2>0$ and $\Gamma(1-\beta)>0$;
- $\Gamma(1+\gamma)>0$ because $1+\gamma>\beta>0$;
- $\Gamma(2+\gamma-\beta)>0$;
- $\sin\pi(\beta-\gamma)>0$ because $\beta-\gamma\in(0,1)$.

Since $\frac\beta2-\gamma\in(-\frac\beta2,1-\frac\beta2)\subset(-1,1)$, $A_+$ vanishes iff $\gamma=\beta/2$.

*Direct check at $\gamma=\beta/2$.* $B(1+\frac\beta2,1-\beta)=\frac{\beta/2}{1-\beta/2}B(\frac\beta2,1-\beta)$, which is
exactly $\frac{\gamma}{p}B(\beta-\gamma,1-\beta)$ at $\gamma=\beta/2$.

*Proof of the formula for $A_-$.* On the strip $\Sigma=\{-1<\operatorname{Re}\gamma<\beta\}$ put
$$\Psi(\gamma)=\int_0^\infty\big[-(1+\tau)^{-\beta}+\tau^{-\beta}\mathbf 1_{\{\tau>1\}}\big]\tau^\gamma d\tau .$$
- The integral converges absolutely and locally uniformly on $\Sigma$ (at $\infty$ the bracket is $O(\tau^{-1-\beta})$),
  so $\Psi$ is holomorphic on $\Sigma$, and $W_\gamma(-1)=\Psi(\gamma)$ for real $\gamma$.
- For $-1<\gamma<\beta-1$ the two pieces converge separately, and
  $\Psi(\gamma)=-B(\gamma+1,\beta-\gamma-1)+\frac1{\beta-1-\gamma}$.
- The function $\tilde\Psi(\gamma)=-\Gamma(\gamma+1)\Gamma(\beta-\gamma-1)/\Gamma(\beta)-\frac1{1+\gamma-\beta}$ is
  meromorphic on $\Sigma$, with the only possible pole at $\gamma=\beta-1$. There the singular parts
  $-\frac1{\beta-1-\gamma}$ and $+\frac1{\beta-1-\gamma}$ cancel, so $\tilde\Psi$ is holomorphic on $\Sigma$.
- $\Psi=\tilde\Psi$ on $(-1,\beta-1)$, hence on $\Sigma$ by the identity theorem. So
  $A_-=W_\gamma(-1)+\frac1p=-\Gamma(1+\gamma)\Gamma(\beta-1-\gamma)/\Gamma(\beta)$.

It is positive because $\beta-1-\gamma\in(-1,0)$ makes $\Gamma(\beta-1-\gamma)<0$. Finally
$\Gamma(\frac\beta2-1)=-\Gamma(\frac\beta2)/(1-\frac\beta2)$. $\square$

**Theorem 2.4 (R1).** The measure $\nu=t_+^{\beta/2}dt$ has restricted growth, satisfies (H1), and
$W_\nu(t)=-\frac2{2-\beta}$ for every $t>0$. Hence $\nu$ is $k$-reflectionless. Consequently $(x_d)_+^{(s-d+1)/2}\,dm_d$ is
reflectionless for the $s$-Riesz transform in $\mathbb R^d$, and Problem `prob:halfline` has a negative answer.

*Proof.*
1. Restricted growth and (H1): Lemma 2.1 with $\gamma=\beta/2>\beta/2-1$.
2. The field: Lemmas 2.2 and 2.3 with $p=1-\beta/2$ give $W_\nu(t)=A_+(\beta/2)t^p-\frac1p=-\frac2{2-\beta}$ for all $t>0$.
3. Since $\nu(\{0\})=0$ and $\nu((-\infty,0))=0$, $W_\nu$ is constant $\nu$-a.e. By (T3), $\nu$ is $k$-reflectionless.
4. In $\mathbb R^d$: $(s-d+1)/2=\beta/2$, so $(x_d)_+^{(s-d+1)/2}dm_d=m_{d-1}\otimes\nu$, and (T4) applies.
5. Problem `prob:halfline`: the support of $\nu$ is $[0,\infty)$ and $\nu$ is not a single atom. $\square$

*Why this does not contradict Proposition G.* For $\gamma=\beta/2-1$ the field vanishes on $(0,\infty)$, but (H1) fails
(Lemma 2.1(b)) and the pairing detects the endpoint. For $\gamma=\beta/2$, (H1) holds, so (T3) applies. As a direct
numerical check that there is no endpoint defect, I evaluated $\ell_\nu(g)$ from the localisation formula for a $g$ with
$g(0)=1$ (§7(b)). The result is $\approx10^{-21}$ at 20 digits, while the same code reproduces $\Theta$ of Proposition G.

**Corollary 2.5 (the exponent is unique).** For $\gamma\in(-1,\beta)$, which is exactly the range where $t_+^\gamma dt$ is
locally finite with restricted growth, $\nu_\gamma$ is $k$-reflectionless iff $\gamma=\beta/2$. In particular, among
$\beta-1<\gamma<\beta$ the exponent $\beta/2$ is the only one.

*Proof.* The case $\gamma=\beta/2$ is Theorem 2.4. For $\gamma=\beta/2-1$ use Proposition G(ii). In every other case,
$W_\gamma$ is continuous and strictly monotone on $(0,\infty)$:
- $\gamma\in(\beta-1,\beta)\setminus\{\beta/2\}$: $W_\gamma=A_+t^p-\frac1p$ with $A_+\neq0$ and $p\in(0,1)$, by
  Lemmas 2.2 and 2.3.
- $\gamma=\beta-1$: $W_\gamma=W_\gamma(1)+\log t$.
- $\gamma\in(-1,\beta-1)\setminus\{\beta/2-1\}$: the plain field converges, so $W_\gamma=V(1)t^{p}-\frac1p$ with $p<0$,
  where $V(1)=B(\gamma+1,1-\beta)-B(\beta-\gamma-1,1-\beta)$. This is $\neq0$ because $a\mapsto B(a,1-\beta)$ is strictly
  decreasing, as in the proof of Proposition G(i).

Pick $0<t_1<t_2$ with $W_\gamma(t_1)\neq W_\gamma(t_2)$, and nonnegative $b_i\in\mathrm{Lip}_0$ supported in
$(t_i-\delta,t_i+\delta)\subset(0,\infty)$ with $\int b_id\nu=1$. Put $g=b_1-b_2$. Then $\int g\,d\nu=0$ and, by Lemma 1.1
with $O=(0,\infty)$ (valid by Lemma 2.1(b)), $\ell_\nu(g)=-\int gW_\gamma\,d\nu\to W_\gamma(t_2)-W_\gamma(t_1)\neq0$ as
$\delta\to0$. Lemma 1.1 is needed here because (H1) fails for $\gamma\le\beta/2-1$. $\square$

---------------------------------------------------------------------------------------------------------------

## 3. R2: a mixed reflectionless measure   **[proved]**

Throughout this section $c_\beta=\sin(\pi\beta/2)/\pi$, $\rho_1(\tau)=\tau_+^{\beta/2}(1+\tau)^{-1}$ and $C=\frac{2-\beta}{2\beta}$.

**Lemma 3.1 (key identity).** For $t>0$,
$$F(t):=\int_0^\infty k(t-\tau)\,\tau^{\beta/2}(1+\tau)^{-1}d\tau=-\frac{\pi}{\sin(\pi\beta/2)}(1+t)^{-\beta},$$
that is, $c_\beta F(t)=-(1+t)^{-\beta}$. The integral converges absolutely.

*Proof.* Absolute convergence: the integrand is $O(\tau^{-1-\beta/2})$ at $\infty$, and the singularity at $\tau=t$ is
integrable.

*Step 1: two Mellin–Barnes representations.* For $0<c<1$, $f(x)=e^{cx}/(1+e^x)$ is in $L^1(\mathbb R)$. Its Fourier
transform is $\int_0^\infty\tau^{s-1}(1+\tau)^{-1}d\tau=\pi/\sin(\pi s)=\Gamma(s)\Gamma(1-s)$ with $s=c+iy$, which is in
$L^1(dy)$ because $|\sin\pi(c+iy)|\ge\max(\sin\pi c,\sinh\pi|y|)$. By Fourier inversion, for every $\tau>0$,
$$(1+\tau)^{-1}=\frac1{2\pi}\int_{\mathbb R}\Gamma(s)\Gamma(1-s)\,\tau^{-s}\,dy .$$
Likewise, for $0<c'<\beta$ and $s'=c'+iy$,
$$(1+t)^{-\beta}=\frac1{2\pi}\int_{\mathbb R}\frac{\Gamma(s')\Gamma(\beta-s')}{\Gamma(\beta)}\,t^{-s'}dy,$$
the transform $B(s',\beta-s')$ being integrable by Stirling's formula.

*Step 2: Fubini.* Choose $c\in(1-\beta/2,1)$. Then
$$\iint|k(t-\tau)|\,\tau^{\beta/2-c}\,|\Gamma(s)\Gamma(1-s)|\,d\tau\,dy=\int_0^\infty|t-\tau|^{-\beta}\tau^{\beta/2-c}d\tau\cdot\int\frac{\pi\,dy}{|\sin\pi s|}<\infty ,$$
because $\beta/2-c>-1$ and $\beta/2-c-\beta<-1$. So
$$F(t)=\frac1{2\pi}\int\Gamma(s)\Gamma(1-s)\Big[\int_0^\infty k(t-\tau)\tau^{\gamma}d\tau\Big]dy,\qquad\gamma=\tfrac\beta2-s .$$

*Step 3: the inner integral.* Here $\operatorname{Re}\gamma\in(\beta/2-1,\beta-1)$. Substitute $\tau=tu$, and $u=1/v$ on
$(1,\infty)$. This gives $t^{1+\gamma-\beta}M(\gamma)$ with $M(\gamma)=B(\gamma+1,1-\beta)-B(\beta-\gamma-1,1-\beta)$, which is
legitimate for complex $\gamma$ since all real parts are positive. With the reflection formula, as in Lemma 2.3,
$$M(\gamma)=\frac{\Gamma(1-\beta)\Gamma(1+\gamma)}{\Gamma(2+\gamma-\beta)}\cdot\frac{2\cos\frac{\pi\beta}{2}\,\sin\pi(\frac\beta2-\gamma)}{\sin\pi(\beta-\gamma)} .$$

*Step 4: simplification.* Put $s'=s-1+\beta/2$, so $\operatorname{Re}s'\in(0,\beta/2)$. Then
- $1+\gamma=\beta-s'$ and $2+\gamma-\beta=1-s'$;
- $\sin\pi(\frac\beta2-\gamma)=\sin\pi s$;
- $\sin\pi(\beta-\gamma)=\sin\pi(1+s')=-\sin\pi s'$;
- $t^{1+\gamma-\beta}=t^{-s'}$.

Using $\pi/\sin\pi s'=\Gamma(s')\Gamma(1-s')$,
$$\Gamma(s)\Gamma(1-s)M(\tfrac\beta2-s)=\frac{\pi}{\sin\pi s}\cdot\frac{\Gamma(1-\beta)\Gamma(\beta-s')}{\Gamma(1-s')}\cdot\frac{2\cos\frac{\pi\beta}2\sin\pi s}{-\sin\pi s'}=-2\cos\tfrac{\pi\beta}2\,\Gamma(1-\beta)\,\Gamma(s')\Gamma(\beta-s').$$

*Step 5: conclusion.* By Step 1 with $c'=c-1+\beta/2$,
$$F(t)=-2\cos\tfrac{\pi\beta}2\,\Gamma(1-\beta)\Gamma(\beta)\,(1+t)^{-\beta}=-\frac{\pi}{\sin(\pi\beta/2)}(1+t)^{-\beta},$$
since $\Gamma(1-\beta)\Gamma(\beta)=\pi/\sin\pi\beta$ and $\sin\pi\beta=2\sin\frac{\pi\beta}2\cos\frac{\pi\beta}2$. $\square$

**Theorem 3.2 (R2).** The measure
$$\nu=\delta_{-1}+c_\beta\,\rho(t)\,dt,\qquad\rho(t)=t_+^{\beta/2}\Big(\frac1{1+t}+\frac{2-\beta}{2\beta}\Big),$$
is $k$-reflectionless. It has a nonzero absolutely continuous part and a nonzero singular part, so Problem `prob:mixed`
has a positive answer. In $\mathbb R^d$,
$$\mathcal H^{d-1}|_{\{x_d=-1\}}+c_\beta(x_d)_+^{\beta/2}\Big(\frac1{1+x_d}+\frac{2-\beta}{2\beta}\Big)dm_d$$
is reflectionless for the $s$-Riesz transform and is neither absolutely continuous nor singular with respect to $m_d$.

*Proof.*

*Restricted growth.* $\rho(t)=O(t^{\beta/2})$ at $\infty$.

*(H1).* On a bounded $I$:
- the atom–atom term is $0$ because $k(0)=0$;
- the atom–density term is $\le2c_\beta\int_I\rho$, since $|{-1}-\tau|\ge1$ for $\tau\ge0$;
- the density–density term is finite because $\rho$ is locally bounded on $[0,\infty)$.

*Admissibility.* Every $t>0$ is admissible. The point $-1$ is admissible: its window $(-2,0)$ carries only the atom
itself, which contributes $k(0)=0$.

So by (T3) it suffices to show that $W_\nu(-1)=W_\nu(t)$ for all $t>0$; then $W_\nu$ is constant $\nu$-a.e., because
$\nu(\{0\})=0$. Write $W_0:=W_{\beta/2}$ (Section 2) and $I_1=\int_1^\infty\tau^{-\beta/2}(1+\tau)^{-1}d\tau$. Since
$|{-1}|=1$ is not $>1$, the atom contributes no renormalisation term. Since $\rho_1$ is integrable against $|k|$ at
infinity, its renormalisation is the constant $\int_1^\infty\tau^{-\beta}\rho_1=I_1$.

*Field at $t>0$.* By Lemma 3.1 and Theorem 2.4,
$$W_\nu(t)=k(t+1)+c_\beta\big[F(t)+I_1\big]+c_\beta C\,W_0(t)=(1+t)^{-\beta}-(1+t)^{-\beta}+c_\beta I_1-c_\beta C\tfrac{2}{2-\beta}=c_\beta\big(I_1-\tfrac1\beta\big).$$

*Field at $-1$.* The self-interaction is $0$. Lemma 2.3 gives $W_0(-1)=A_-(\beta/2)-\frac2{2-\beta}$, and the Beta integral
$\int_0^\infty(1+\tau)^{-1-\beta}\tau^{\beta/2}d\tau=B(1+\frac\beta2,\frac\beta2)$ gives the rest:
$$W_\nu(-1)=c_\beta\Big[-B(1+\tfrac\beta2,\tfrac\beta2)+I_1\Big]+c_\beta C\Big[A_-(\tfrac\beta2)-\tfrac2{2-\beta}\Big]
=c_\beta\big(I_1-\tfrac1\beta\big)+c_\beta\Big[C\,A_-(\tfrac\beta2)-B(1+\tfrac\beta2,\tfrac\beta2)\Big].$$
The last bracket vanishes:
$$C\,A_-(\tfrac\beta2)=\frac{2-\beta}{2\beta}\cdot\frac{2}{2-\beta}\cdot\frac{\Gamma(1+\frac\beta2)\Gamma(\frac\beta2)}{\Gamma(\beta)}=\frac{\Gamma(1+\frac\beta2)\Gamma(\frac\beta2)}{\Gamma(1+\beta)}=B(1+\tfrac\beta2,\tfrac\beta2).$$
Hence $W_\nu(-1)=W_\nu(t)$.

*$\mathbb R^d$.* Apply (T4) to $m_{d-1}\otimes\nu$. The atom gives the hyperplane $\{x_d=-1\}$, and the density part is
absolutely continuous. $\square$

**Remarks.**
- (a) *The coefficient is forced.* For a general coefficient $C'$ in place of $C$, $W_\nu(-1)-W_\nu(t)=c_\beta(C'-C)A_-(\beta/2)$
  with $A_-(\beta/2)>0$. So $C'=\frac{2-\beta}{2\beta}$ is the only value that works. Numerically,
  $W(-1)-W(1)=\pm0.467$ at $C'=C(1\pm\frac12)$ for $\beta=0.3$.
- (b) *Interpretation (heuristic, not used).* Since the field of $\tau_+^{\beta/2-1}$ vanishes on $(0,\infty)$
  (Proposition G(i)), Lemma 3.1 is equivalent to
  $$c_\beta\int_0^\infty k(t-\tau)\,\tau^{\beta/2-1}(1+\tau)^{-1}d\tau=(1+t)^{-\beta}\quad(t>0).$$
  The measure $c_\beta\tau_+^{\beta/2-1}(1+\tau)^{-1}d\tau$ has total mass $1$; it is the classical hitting distribution of
  $[0,\infty)$ from $-1$ for the symmetric $(2-\beta)$-stable process (a balayage of $\delta_{-1}$).

---------------------------------------------------------------------------------------------------------------

## 4. R3: half-line support plus the moment condition gives a single atom   **[proved]**

Standing assumptions for this section: $\nu\neq0$ is $k$-reflectionless, $\operatorname{supp}\nu\subset[0,\infty)$, and
$\int_1^\infty\tau^{-\beta}d\nu<\infty$. Equivalently, by local finiteness, $M:=\int(1+|\tau|)^{-\beta}d\nu<\infty$. Put
$$N(S)=\nu([0,S]),\qquad T(x)=\int_{(x,\infty)}t^{-\beta}d\nu(t)\to0\ \ (x\to\infty).$$
(H1) is **not** assumed.

**Lemma 4.1.** For every $g\in\mathrm{Lip}_0(\mathbb R)$ the integral
$$Q_\nu(g)=\iint k(t-\tau)\,[g(\tau)-g(t)]\,d\nu(t)\,d\nu(\tau)$$
converges absolutely, and $Q_\nu(g)=2\ell_\nu(g)$ whenever $\int g\,d\nu=0$.

*Proof.* Let $\operatorname{supp}g\subset[-A,A]$.
- *Near the diagonal.* For $|t-\tau|\le1$ the integrand is bounded by $\mathrm{Lip}(g)|t-\tau|^{1-\beta}$; on the diagonal
  it is $0$. It vanishes unless $t,\tau\in[-A-1,A+1]$, a set of finite $\nu\otimes\nu$-measure.
- *Away from the diagonal.* For $|t-\tau|>1$ it is bounded by $|t-\tau|^{-\beta}(|g(t)|+|g(\tau)|)$. For $\tau\in[-A,A]$,
  $$\int_{|t-\tau|>1}|t-\tau|^{-\beta}d\nu(t)\le\nu([-3A-1,3A+1])+2^\beta\int_{|t|>2A}|t|^{-\beta}d\nu(t)<\infty .$$
  Integrate against $|g(\tau)|d\nu(\tau)$; the other term is symmetric.

Now take $J$ as in (T2) and split $Q_\nu(g)$ over $J\times J$, $J^c\times J$, $J\times J^c$ and $J^c\times J^c$. The splitting
is legitimate by absolute convergence.
- The $J\times J$ piece is twice the double integral in (eq. local1).
- The $J^c\times J^c$ piece is $0$.
- The two mixed pieces are equal after exchanging the variables, since $k$ is odd. Together they give
  $2\int_{J^c}k(g\nu)\,d\nu$.

Hence $Q_\nu(g)=2\ell_\nu(g)$, as in Lemma `lem:Q`(a) of the paper, where finiteness of $\nu$ was used only for this
absolute convergence. $\square$

**Consequence.** $Q_\nu$ is linear on $\mathrm{Lip}_0$ and, by Lemma 4.1 and reflectionlessness, vanishes on
$\{g:\int g\,d\nu=0\}$. Fix $e\in\mathrm{Lip}_0$ with $\int e\,d\nu=1$ and put $\Lambda:=Q_\nu(e)$. Applying the vanishing
to $g-(\int g\,d\nu)e$ gives
$$Q_\nu(g)=\Lambda\int g\,d\nu\qquad\text{for every }g\in\mathrm{Lip}_0 .\tag{4.1}$$

*The clamp functions.* For $S>0$ let $\tilde h_S(t)=(S-|t|)_+\in\mathrm{Lip}_0$; on $[0,\infty)$ it equals $(S-t)_+$. Put
$\varphi_S(t)=\min(t,S)$, so $\tilde h_S=S-\varphi_S$ on $\operatorname{supp}\nu$, and
$$H(S)=\int\tilde h_S\,d\nu=\int_{[0,S)}(S-t)\,d\nu(t).$$
Here $H(S)>0$ for $S>\inf\operatorname{supp}\nu$, and $H(S)\ge\frac S2N(\frac S2)$.

Since $\varphi_S$ is nondecreasing and $k(t-\tau)$ has the sign of $t-\tau$,
$$Q_\nu(\tilde h_S)=\iint k(t-\tau)\big[\varphi_S(t)-\varphi_S(\tau)\big]d\nu\,d\nu=\iint|t-\tau|^{-\beta}\,|\varphi_S(t)-\varphi_S(\tau)|\,d\nu\,d\nu=:E(S)\ge0 .$$
By (4.1), $E(S)=\Lambda H(S)$ for all $S$. In particular $\Lambda\ge0$.

**Lemma 4.2 (bounds for $E$).** For $S>0$,
$$E(S)\le2\big(1+2^{1-\beta}\big)S^{1-\beta}N(2S)^2+2^{1+\beta}\,T(2S)\,H(S).$$

*Proof.* By symmetry $E=2\iint_{\tau<t}(t-\tau)^{-\beta}(\varphi_S(t)-\varphi_S(\tau))$, and pairs with $\tau\ge S$ contribute
$0$. Split the remaining region into three parts.
- $0\le\tau<t\le S$: the integrand is $(t-\tau)^{1-\beta}\le S^{1-\beta}$, so this part is $\le S^{1-\beta}N(S)^2$.
- $\tau<S<t\le2S$: the integrand is $(t-\tau)^{-\beta}(S-\tau)\le(t-\tau)^{1-\beta}\le(2S)^{1-\beta}$, so this part is
  $\le(2S)^{1-\beta}N(S)N(2S)$.
- $\tau<S$, $t>2S$: here $t-\tau\ge t/2$, so this part is $\le2^\beta\int_{t>2S}t^{-\beta}d\nu\int_{\tau<S}(S-\tau)d\nu=2^\beta T(2S)H(S)$.

Multiply by $2$ and use $N(S)\le N(2S)$. $\square$

**Lemma 4.3 (growth).**
- (a) $N(S)=o(S^\beta)$ as $S\to\infty$.
- (b) Let $N$ be nondecreasing with $N(S)=o(S^\beta)$ and $N\not\equiv0$. Then for every $c>0$ the inequality
  $N(2S)^2\ge c\,S^\beta N(S/2)$ fails for arbitrarily large $S$.

*Proof.*
- (a) For $1\le a<S$, $N(S)\le N(a)+(1+S)^\beta\int_{(a,S]}(1+\tau)^{-\beta}d\nu$. Hence
  $\limsup_S N(S)/S^\beta\le\int_{(a,\infty)}(1+\tau)^{-\beta}d\nu$, which tends to $0$ as $a\to\infty$.
- (b) Suppose the inequality holds for all $S\ge S_0$. Enlarging $S_0$, we may assume $x_0:=N(S_0/2)>0$. Put $S_j=4^jS_0$
  and $x_j=N(S_j/2)$. Since $2S_j=S_{j+1}/2$, we get $x_{j+1}^2\ge cS_0^\beta4^{j\beta}x_j$. Write
  $x_j=b\,4^{j\beta}y_j$ with $b=cS_0^\beta4^{-2\beta}$; then $y_{j+1}^2\ge y_j$. By induction
  $\log y_j\ge2^{-j}\min(\log y_0,0)\to0$, so $x_j\ge\frac b2 4^{j\beta}$ for large $j$. Thus
  $N(S_j/2)/(S_j/2)^\beta\ge\frac b2(2/S_0)^\beta>0$ along $S_j\to\infty$, contradicting (a). $\square$

**Theorem 4.4 (R3).** Under the standing assumptions, $\nu=c\,\delta_p$ for some $c>0$ and $p\ge0$.

*Proof.*

*Step 1: $\Lambda=0$.* Suppose $\Lambda>0$. Choose $S_1$ with $2^{1+\beta}T(2S)\le\Lambda/2$ for $S\ge S_1$. Lemma 4.2 and
$E=\Lambda H$ give $\frac\Lambda2H(S)\le2(1+2^{1-\beta})S^{1-\beta}N(2S)^2$. With $H(S)\ge\frac S2N(\frac S2)$ this becomes
$$N(2S)^2\ge c\,S^\beta N(S/2),\qquad c=\Lambda/(8(1+2^{1-\beta})),$$
for all $S\ge S_1$. This contradicts Lemma 4.3. Hence $\Lambda=0$.

*Step 2: no off-diagonal mass.* By Step 1, $E(S)=0$ for every $S>0$. So, for each $S\in\mathbb N$,
$\varphi_S(t)=\varphi_S(\tau)$ for $\nu\otimes\nu$-a.e. $(t,\tau)$ with $t\neq\tau$. Intersecting over $S\in\mathbb N$, a.e.
such pair satisfies $\min(t,S)=\min(\tau,S)$ for all $S$, hence $t=\tau$. So $\nu\otimes\nu(\{t\neq\tau\})=0$.

*Step 3: a single point.* If $\operatorname{supp}\nu$ contained two points, disjoint neighbourhoods $I_p,I_q$ would give
$\nu\otimes\nu(\{t\ne\tau\})\ge\nu(I_p)\nu(I_q)>0$. So $\operatorname{supp}\nu=\{p\}$, and $\nu=\nu(\{p\})\delta_p$. $\square$

**Remarks.**
- (a) *No (H1) and no finiteness.* The proof uses neither (H1) nor finiteness of $\nu$; it extends Theorem F of the paper
  in the half-line case. The moment condition is used three times: for absolute convergence of $Q_\nu$ on
  $\mathrm{Lip}_0$ (which makes $\Lambda$ meaningful), in $N(S)=o(S^\beta)$, and in $T(2S)\to0$. It is exactly what R1
  and R4 violate, as they must: $\int^\infty\tau^{-\beta}\tau^{\beta/2}d\tau=\infty$, and for $\nu_{\lambda,\kappa}$ the
  integral is $\sum_m\lambda^{m(\kappa-\beta)}=\infty$ when $\kappa\ge\beta$.
- (b) *A discrete analogue of Proposition G.* Take $\kappa=\beta/2$ in R4. The plain field
  $V(t)=\sum_{q\in\lambda^{\mathbb Z}}q^{\beta/2}k(t-q)$ converges absolutely at atoms, and the involution $q\mapsto1/q$ of
  $\lambda^{\mathbb Z}$ satisfies $q^{-\beta/2}k(1-1/q)=-q^{\beta/2}k(1-q)$. Hence $V(1)=0$. By the exact self-similarity
  $V(\lambda t)=\lambda^{\kappa-\beta}V(t)$ (valid for $\kappa<\beta$), $V=0$ on every atom, so $W$ is constant
  $\nu$-a.e. Yet R3 applies ($\int^\infty\tau^{-\beta}d\nu=\sum_m\lambda^{-m\beta/2}<\infty$), so
  $\nu_{\lambda,\beta/2}$ is **not** $k$-reflectionless. Consistently, (H1) fails at $\kappa=\beta/2$: using
  $|p-q|\le q$ for $p<q$,
  $$\iint_{[0,A]^2}|k|\,d\nu\,d\nu\ge\frac{2}{\lambda^\kappa-1}\sum_{q\le A}q^{2\kappa-\beta}=\infty .$$
  This explains the hypothesis $\kappa>\beta/2$ in R4. Numerically
  $D(\beta/2)\approx10^{-26}$ for all tested $\lambda$ (§7(d)).
- (c) *Numerical consistency.* For $\kappa\in(\beta/2,\beta]$, (H1) holds, so by R3 we must have $D(\kappa)\neq0$, hence
  $D>0$ by continuity from $D(\beta)=1$. Numerically $\min_{(\beta/2,\beta]}D>0$ on a grid for 12 pairs
  $(\beta,\lambda)$, with $D\downarrow0$ only as $\kappa\downarrow\beta/2$ (§7(d)).

---------------------------------------------------------------------------------------------------------------

## 5. R4: self-similar atomic half-line examples   **[proved]**

Let $\lambda>1$, $\Lambda_\lambda=\lambda^{\mathbb Z}$, and $\nu=\nu_{\lambda,\kappa}=\sum_{q\in\Lambda_\lambda}q^\kappa\delta_q$; this is
$\sum_j\lambda^{-j\kappa}\delta_{\lambda^{-j}}$.

**Lemma 5.1.** Let $\beta/2<\kappa<1+\beta$.
- (a) $\nu$ is locally finite and has restricted growth.
- (b) (H1) holds.
- (c) Every atom is admissible.

*Proof.*
- (a) $\nu([0,A])=\sum_{q\le A}q^\kappa<\infty$, since the sum is geometric as $q\to0$. Restricted growth:
  $\sum_{q>1}q^{\kappa-1-\beta}=\sum_{m\ge1}\lambda^{m(\kappa-1-\beta)}<\infty$.
- (b) For $p<q$ in $\Lambda_\lambda$ we have $q\ge\lambda p$, so $q-p\ge(1-\lambda^{-1})q$. For $I\subset[-A,A]$,
  $$\iint_{I\times I}|k|\,d\nu\,d\nu\le2(1-\lambda^{-1})^{-\beta}\sum_{q\le A}q^{\kappa-\beta}\sum_{p<q}p^\kappa=\frac{2(1-\lambda^{-1})^{-\beta}}{\lambda^\kappa-1}\sum_{q\le A}q^{2\kappa-\beta}<\infty ,$$
  because $2\kappa-\beta>0$.
- (c) At an atom $p$, the atoms $q<p$ contribute $\le(p(1-\lambda^{-1}))^{-\beta}\sum_{q<p}q^\kappa$, and only finitely
  many atoms lie in $(p,p+1)$. $\square$

**Lemma 5.2 (scaling).** For admissible $t$, $W_\nu(\lambda t)=\lambda^{\kappa-\beta}\big(W_\nu(t)+1\big)$.

*Proof.* Substitute $q=\lambda r$; this is a bijection of $\Lambda_\lambda$, and the rearrangement is allowed by absolute
convergence. With $k(\lambda x)=\lambda^{-\beta}k(x)$,
$$W_\nu(\lambda t)=\lambda^{\kappa-\beta}\sum_rr^\kappa\big[k(t-r)-k(-r)\mathbf 1_{\{r>1/\lambda\}}\big]=\lambda^{\kappa-\beta}\Big[W_\nu(t)-\sum_{r\in\Lambda_\lambda\cap(1/\lambda,1]}r^\kappa k(-r)\Big].$$
The only $r$ in $(1/\lambda,1]$ is $r=1$, and $1^\kappa k(-1)=-1$. The self-term ($q=\lambda t$, $r=t$) is $k(0)=0$ on both
sides. $\square$

**Lemma 5.3.** Put $D(\kappa):=W_\nu(\lambda)-W_\nu(1)$. By (T1),
$$D(\kappa)=(\lambda-1)^{-\beta}(1+\lambda^\kappa)-\sum_{j\ge1}\lambda^{-j\kappa}\big[(1-\lambda^{-j})^{-\beta}-(\lambda-\lambda^{-j})^{-\beta}\big]-\sum_{m\ge2}\lambda^{m\kappa}\big[(\lambda^m-\lambda)^{-\beta}-(\lambda^m-1)^{-\beta}\big].$$
Here the first two terms come from the atoms $q=1$ and $q=\lambda$, the first series from $q=\lambda^{-j}<1$, and the second
series from $q=\lambda^m>\lambda$. All brackets are positive. Then:
- (i) $D$ is continuous on $(0,1+\beta)$;
- (ii) $D(\beta)=1$;
- (iii) $D(\kappa)\to-\infty$ as $\kappa\uparrow1+\beta$.

*Proof.*
- (i) The $j$-series is dominated by $(1-\lambda^{-1})^{-\beta}\lambda^{-j\kappa_0}$ for $\kappa\ge\kappa_0>0$. For the
  $m$-series, by the mean value theorem the bracket is $\le\beta(\lambda-1)(\lambda^m-\lambda)^{-1-\beta}$, so the $m$-th
  term is $\le C\lambda^{m(\kappa_1-1-\beta)}$ for $\kappa\le\kappa_1<1+\beta$. Apply the M-test.
- (ii) For $M\ge1$, substitute $q=\lambda r$:
  $$\sum_{q\le\lambda^M}q^\beta k(\lambda-q)=\sum_{r\le\lambda^{M-1}}r^\beta k(1-r).$$
  Both truncated sums converge absolutely near $q=0$. Hence the partial sum
  $\sum_{q\le\lambda^M}q^\beta[k(\lambda-q)-k(1-q)]=-\lambda^{M\beta}k(1-\lambda^M)=\lambda^{M\beta}(\lambda^M-1)^{-\beta}\to1$.
  The full series converges absolutely, so $D(\beta)=1$. (Equivalently, Lemma 5.2 with $\kappa=\beta$ gives
  $W(\lambda)=W(1)+1$.)
- (iii) The $m$-th term of the second series increases in $\kappa$. At $\kappa=1+\beta$ it is
  $\ge\beta(\lambda-1)(\lambda^m-1)^{-1-\beta}\lambda^{m(1+\beta)}\ge\beta(\lambda-1)$, which is not summable. By monotone
  convergence the series tends to $+\infty$, while the other terms stay bounded. $\square$

**Theorem 5.4 (R4).** For every $\lambda>1$ there is $\kappa\in(\beta,1+\beta)$ such that $\nu_{\lambda,\kappa}$ is
$k$-reflectionless. Consequently $\sum_j\lambda^{-j\kappa}\mathcal H^{d-1}|_{\{x_d=\lambda^{-j}\}}$ is reflectionless for the
$s$-Riesz transform: parallel hyperplanes in a half-space accumulating at $\{x_d=0\}$, a second negative answer to
`prob:halfline`. Moreover $\kappa=\beta$ never works.

*Proof.*
1. By Lemma 5.3 and the intermediate value theorem there is $\kappa\in(\beta,1+\beta)$ with $D(\kappa)=0$.
2. Put $a_j=W_\nu(\lambda^{-j})$. Lemma 5.2 gives $a_{j-1}=\lambda^{\kappa-\beta}(a_j+1)$, and $D(\kappa)=0$ means
   $a_{-1}=a_0$. Hence $a_0=\lambda^{\kappa-\beta}(a_0+1)$.
3. Induction in both directions shows $a_j=a_0$ for all $j$:
   - downwards, $a_{j-1}=\lambda^{\kappa-\beta}(a_0+1)=a_0$;
   - upwards, $a_j=\lambda^{\beta-\kappa}a_{j-1}-1=(a_0+1)-1=a_0$.
4. So $W_\nu$ is constant on the atoms, that is, $\nu$-a.e. By Lemma 5.1 ((H1), $\kappa>\beta>\beta/2$) and (T3),
   $\nu$ is $k$-reflectionless. The statement in $\mathbb R^d$ is (T4).
5. If $\kappa=\beta$, Lemma 5.2 gives $a_{j-1}=a_j+1$, so the field is never constant on the atoms. $\square$

(Corollary `cor:discrete` of the paper is not applicable, because the support accumulates at $0$; (T3) is used directly.)

**Numerics (§7(c)).** For $\beta\in\{0.3,0.5,0.8\}$ and $\lambda\in\{1.25,2,5,30\}$:
- $D(\beta)=1$ to 25 digits;
- $D$ has exactly one sign change on a 100-point grid of $(\beta,1+\beta)$;
- at the root, $|W(\lambda^{-i})-W(1)|\le3\cdot10^{-22}$ for $i=-6,\dots,10$, computed directly and independently of
  Lemma 5.2.

Example roots: $\kappa^*=1.1594533$ ($\beta=0.3,\lambda=2$), $1.2709465$ ($\beta=0.5,\lambda=2$), $1.6337123$
($\beta=0.8,\lambda=30$). As $\lambda\downarrow1$, $\kappa^*\to1+\beta/2$ (for $\beta=0.3$: $1.15034,1.15011,1.150024$ at
$\lambda=1.1,1.05,1.02$). This is consistent with R1, since $q^\kappa$ on $\lambda^{\mathbb Z}$ approximates
$t^{\kappa-1}dt$. Uniqueness of $\kappa$ is not claimed.

---------------------------------------------------------------------------------------------------------------

## 6. R5: constant field Lebesgue-a.e. gives $\nu=c\,m_1$   **[proved]**

For $\varphi\in C_c^\infty(\mathbb R)$ define
$$L\varphi(\tau)=\beta\int_0^\infty u^{-1-\beta}\big[2\varphi(\tau)-\varphi(\tau+u)-\varphi(\tau-u)\big]du .$$
This is $\frac{\beta}{C_{1,\beta/2}}(-\Delta)^{\beta/2}\varphi$ in the normalisation of Fall. Its Fourier symbol is
$m(\xi)=2\beta|\xi|^\beta\int_0^\infty v^{-1-\beta}(1-\cos v)\,dv$, a positive multiple of $|\xi|^\beta$.

**Lemma 6.1.** Let $\nu$ be locally finite with restricted growth. Then:
- (a) Lebesgue-a.e. $t$ is admissible, and $W_\nu\in L^1_{\rm loc}(dt)$.
- (b) $|L\varphi(\tau)|\le C_\varphi(1+|\tau|)^{-1-\beta}$.
- (c) For every $\varphi\in C_c^\infty$, $\int W_\nu\varphi'\,dt=-\int L\varphi\,d\nu$. So $W_\nu'=L\nu$ in $\mathcal D'$.

*Proof.*
- (a) By Tonelli, $\int_a^b\int_{|\tau-t|<1}|t-\tau|^{-\beta}d\nu\,dt\le\frac{2}{1-\beta}\nu([a-1,b+1])$. For
  $\int_a^b|W_\nu|\,dt<\infty$ argue as in (c), with $\varphi'$ replaced by $\mathbf 1_{[a,b]}$.
- (b) Let $\operatorname{supp}\varphi\subset[-A,A]$. For $|\tau|\le2A$, split at $u=1$, using $|2\varphi(\tau)-\varphi(\tau+u)-\varphi(\tau-u)|\le\|\varphi''\|_\infty u^2$
  for $u<1$ and $\le4\|\varphi\|_\infty$ for $u\ge1$. For $|\tau|>2A$, $\varphi(\tau)=0$ and $\varphi(\tau\pm u)\neq0$ forces
  $u\ge|\tau|/2$, so $|L\varphi(\tau)|\le2\beta(|\tau|/2)^{-1-\beta}\|\varphi\|_{L^1}$.
- (c) *Fubini.* For $|\tau|\le2A+2$ the inner integrals are bounded. For $|\tau|>2A+2$,
  $|k(t-\tau)-k(-\tau)|\le\beta A2^{1+\beta}|\tau|^{-1-\beta}$ when $|t|\le A$, which is integrable by restricted growth.
  Hence
  $$\int W_\nu\varphi'\,dt=\int d\nu(\tau)\int[k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}]\varphi'(t)\,dt=\int d\nu(\tau)\int k(t-\tau)\varphi'(t)\,dt,$$
  using $\int\varphi'=0$.
  *The inner integral.* With $\psi_\tau(u)=\varphi(\tau+u)+\varphi(\tau-u)-2\varphi(\tau)$, we have
  $\int k(t-\tau)\varphi'(t)\,dt=\int_0^\infty u^{-\beta}\psi_\tau'(u)\,du$. Integrate by parts; the boundary terms vanish,
  being $O(u^{2-\beta})$ at $0$ and $O(u^{-\beta})$ at $\infty$. The result is $\beta\int_0^\infty u^{-1-\beta}\psi_\tau\,du=-L\varphi(\tau)$. $\square$

**Theorem 6.2 (R5).** If $\nu$ is a locally finite measure with restricted growth and $W_\nu$ is constant Lebesgue-a.e.,
then $\nu=c\,m_1$ with $c\ge0$. Conversely, $W_{c\,m_1}$ is constant (Proposition B), so this is an equivalence.

*Proof A (Fall's theorem).* By Lemma 6.1(c), $\int L\varphi\,d\nu=0$ for all $\varphi\in C_c^\infty$.
1. *Mollify.* Let $\nu_\varepsilon=\rho_\varepsilon*\nu\in C^\infty$, with $\rho_\varepsilon\ge0$ a mollifier supported in
   $[-\varepsilon,\varepsilon]$, $\varepsilon\le1$. Then $\int|\nu_\varepsilon|(1+|x|)^{-1-\beta}dx\le C\int(1+|\tau|)^{-1-\beta}d\nu<\infty$,
   that is, $\nu_\varepsilon\in L^1_{\beta/2}$ in Fall's notation.
2. *Harmonicity.* $L$ commutes with convolution, and Fubini is justified by Lemma 6.1(b). So
   $\int\nu_\varepsilon\,L\varphi\,dx=\int L(\check\rho_\varepsilon*\varphi)\,d\nu=0$. Thus $(-\Delta)^{\beta/2}\nu_\varepsilon=0$ in
   $\mathcal D'(\mathbb R)$.
3. *Liouville.* By Fall, Theorem 1.1, with $s=\beta/2\in(0,\frac12]$, $\nu_\varepsilon\equiv c_\varepsilon$ is constant.
   (Without the "constant for $s\le\frac12$" clause: an affine function lies in $L^1_{\beta/2}$ only if it is constant.)
4. *Limit.* $\nu_\varepsilon\to\nu$ vaguely, so $c_\varepsilon$ converges (test against a fixed bump) and $\nu=c\,m_1$ with
   $c\ge0$. $\square$

*Proof B (self-contained, Fourier).* $\nu$ is a tempered distribution, since $\nu([-R,R])=O(R^{1+\beta})$.

1. *Extension to Schwartz functions.* $\int L\varphi\,d\nu=0$ extends from $C_c^\infty$ to $\varphi\in\mathcal S$. Let
   $\varphi_R=\varphi\chi(\cdot/R)$ and $\eta_R=\varphi-\varphi_R$, which vanishes on $[-R,R]$ and has derivatives up to
   order 2 bounded by $C_N(1+|x|)^{-N}$ uniformly in $R\ge1$.
   - For $|\tau|\le R/2$: $|L\eta_R(\tau)|\le2\beta(R/2)^{-1-\beta}\|\eta_R\|_{L^1}$, and
     $\nu([-R,R])=o(R^{1+\beta})$ by restricted growth.
   - For $|\tau|>R/2$: $|L\eta_R(\tau)|\le C(1+|\tau|)^{-1-\beta}$ uniformly in $R$, by the splitting of Lemma 6.1(b).

   Hence $\int|L\eta_R|\,d\nu\to0$.
2. *Fourier side.* For $\psi\in C_c^\infty(\mathbb R\setminus\{0\})$, put $\theta=\hat\psi$ and $\varphi=\mathcal F^{-1}(\hat\theta/m)\in\mathcal S$
   (note $\hat\theta/m\in C_c^\infty(\mathbb R\setminus\{0\})$). By Fourier inversion and Fubini, $L\varphi=\theta$. So
   $\langle\hat\nu,\psi\rangle=\int\theta\,d\nu=0$, and $\operatorname{supp}\hat\nu\subset\{0\}$.
3. *Conclusion.* $\nu$ is a polynomial density $P$, with $P\ge0$ and $\int(1+|t|)^{-1-\beta}P<\infty$. This forces
   $\deg P<\beta<1$, so $P\equiv c\ge0$. $\square$

**Remarks.** R5 contains Proposition H of the paper: there periodicity was used only to run the Fourier argument.
It does not settle `prob:full`, because reflectionlessness gives constancy of $W_\nu$ only $\nu$-a.e. (Remark `rem:H`).

---------------------------------------------------------------------------------------------------------------

## 7. Numerical evidence (mpmath, 25–30 digits; files in `code_blind_B/`)

Quadrature: tanh–sinh with power substitutions $x=L w^{24}$ at every algebraic endpoint singularity (without them,
truncation of the node set near endpoints lost up to 6 digits), and exact binomial series for the tails at infinity.

- **(a) `check_R1.py a` → `out_R1a.txt`.** For $\beta\in\{0.3,0.5,0.8\}$,
  $\gamma\in\{\beta/2,\beta/2\pm0.1,\beta-0.95,\beta-0.05\}$ and $t\in\{0.01,0.3,1,2.7,25,-0.2,-1,-7\}$: quadrature of
  the renormalised field agrees with $A_\pm|t|^p-\frac1p$ (Lemmas 2.2 and 2.3) to $\le1.5\cdot10^{-28}$. For
  $\gamma=\beta/2$, $W(0.01)=W(25)=-2/(2-\beta)$ to 20 digits.
- **(b) `check_R1.py b`, `pred_R1b.py` → `out_R1b.txt`.** Direct pairing $\ell_\nu(g)$ from (eq. local1), with
  $g=(2-t)^2(a+bt)$ on $[0,2]$, $g(0)=1$, $\int g\,d\nu=0$, at 20 digits:
  - $\gamma=\beta/2$: $\ell=6\cdot10^{-22}$ ($\beta=0.5$) and $5\cdot10^{-21}$ ($\beta=0.8$);
  - $\gamma=\beta/2-1$: $\ell=16.4748734997$ and $6.98008051784$, equal to $\Theta$ of Proposition G to 12 digits
    (calibration of the code);
  - $\gamma=\beta/2+0.1$: $\ell=-0.181527136068$ and $-0.0884467768316$, equal to the prediction
    $-A_+\int g\,t^p\,d\nu$ to 12 digits.
- **(c) `check_R2.py` → `out_R2.txt`.**
  - The key identity at $t\in\{0.001,0.2,1,3.5,40\}$ holds to $\le2\cdot10^{-31}$.
  - $|W_\nu(t)-W_\nu(-1)|\le2\cdot10^{-30}$ at the same $t$, and $W_\nu(-1)=c_\beta(I_1-1/\beta)$ to 22 digits.
  - Changing the coefficient by $\pm50\%$ gives $W(-1)-W(1)=\pm0.32$ to $\pm0.47$.
- **(d) `check_R4.py`, `scan_R4_low.py`, `kappa_limit_R4.py` → `out_R4*.txt`.** The R4 data quoted in §5. In addition:
  - $D>0$ on $(\beta/2,\beta]$ (R3 consistency);
  - $D(\beta/2)=O(10^{-26})$ (Remark 4.4(b));
  - $D<0$ for $\kappa<\beta/2$;
  - $\kappa^*\to1+\beta/2$ as $\lambda\downarrow1$.

---------------------------------------------------------------------------------------------------------------

## 8. Verdicts

- **R1 — VALID [proved].** Self-contained apart from (T3) and (T4), whose proofs in the paper I re-checked. The "also
  check" question is answered positively, in the stronger form of Corollary 2.5.
- **R2 — VALID [proved].** Lemma 3.1 is proved independently (Mellin–Barnes); the constant $(2-\beta)/(2\beta)$ is forced.
- **R3 — VALID [proved]**, without (H1). Main tools: Lemma 4.1 (absolute convergence of $Q_\nu$ under the moment
  condition), identity (4.1), and the growth Lemma 4.3.
- **R4 — VALID [proved]**, with the sharper range $\kappa\in(\beta,1+\beta)$.
- **R5 — VALID [proved]** (Fall's theorem, or the self-contained Fourier proof).

**Level 2 reached.** No claim refuted. Since the constructor files are forbidden, I could not compare my proofs with
theirs. The only places where the stated claims are imprecise, without being wrong, are:
- the range $[\beta,1+\beta)$ in R4, which can be sharpened to $(\beta,1+\beta)$;
- the hypothesis $\kappa>\beta/2$ in R4 is essential: at $\kappa=\beta/2$ the field is constant on the support, but the
  measure is not reflectionless (Remark 4.4(b)).
