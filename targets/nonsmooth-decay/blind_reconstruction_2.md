# Blind reconstruction 2 — nonsmooth decay: claims C7, C9, C10, C1-ext

**Reconstruction level: 2.** I was given the statements and the statements of the key lemmas, but not the proofs.

**Verdict scale.** The task used VALID / VALID WITH FIXES / INVALID / UNABLE TO DECIDE. UNABLE TO DECIDE corresponds to INCONCLUSIVE in `ROLES.md`; it is not used below.

**Sources read.**
- `targets/ROLES.md`.
- `targets/nonsmooth-decay/NOTE.md`, sections 1–3 only.
- `data/src/P134/main.tex` (Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022), arXiv:2203.14862).
- `paper/backward-uniqueness/main.tex`, for Theorem KV and Lemma `lem:reduction`.
- External: M. Johanis and L. Zajíček, arXiv:2403.14317v2 (cited as JZ below). Its source was downloaded to `/tmp/jz`, not into the repository.

**Not opened:** `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, `code_A/`. "The statement" below always means the claim as given to me in the task message.

**Other:** no git write commands were run. Scratch code is in `/tmp/br2`; it is not in the repository and ran on at most 2 cores. The numbers used are copied into §7.

---

## 0. Verdicts

| Claim | Verdict | Main point |
|---|---|---|
| C7 (Theorem 7) | **VALID WITH FIXES** (minor; the fixes concern the justification, not the statement) | The Benedek–Calderón–Panzone (BCP) theorem needs the kernel (Hörmander) condition. The Mikhlin bounds quoted in Lemma 6.1 are not its hypothesis. The kernel bounds hold with explicit constants (§2.1). Localisation uses a cutoff on $x'$ and a Neumann series in $L^2\cap L^p$ (§2.3). |
| C9 (Theorem 9) | **VALID** | I give an independent proof with a simpler sequential construction (§3). It gives the admissible constant $c_*=1/(4\ln 2\,(P_1^2+\tfrac12))=1.207\cdot10^{-4}$. The stated $c_*\approx6.6\cdot10^{-6}$ is smaller, hence also admissible. |
| C10 (Corollary 10) | **VALID** as stated, **but not sharp** | Theorem 9 gives the upper bound only for $p\ge 1/c_*$; for $2<p<1/c_*$ a trivial example is needed (§4). The lower bound improves from $c/p$ to $c/\sqrt p$, so $\gamma_p^{\rm opt}\asymp p^{-1/2}$ (§2.2, §4). |
| C1-ext | **VALID** | The rank-one jet $G=g'\otimes x'/\|x'\|^2$ satisfies (W) (§5.3). JZ Theorem 34 (arXiv v2 numbering), checked verbatim, applies with $C=\max\{1,C_A\}$ (§5.1). |

**New observation (beyond the claims).** For every bounded self-adjoint $A$ and every $p>2$,
$$\|T_A\|_{L^p(\mathbb R;\mathbb H)\to L^p(\mathbb R;\mathbb H)}\le 4\sqrt{2p}.$$
The proof dominates $T_A$ pointwise by an $L^2(\mu)$-valued Hardy–Littlewood maximal function and then applies the Fefferman–Stein inequality. Conversely, for $A=\mathrm{diag}(2^{-n})$ the norm is at least $(0.1198+o(1))\sqrt p$. Hence $C_p\asymp\sqrt p$, not $p$. Consequences:
- $\dfrac{1}{8\sqrt{2p}}\le\gamma_p^{\rm opt}\le\dfrac{c_*^{-1/2}}{\sqrt p}\approx\dfrac{91}{\sqrt p}$ for all $p>2$, i.e. $\gamma_p^{\rm opt}\asymp p^{-1/2}$.
- The optimal exponent in Theorem 9 satisfies $c_*\gamma^2\le\beta(\gamma)<128\gamma^2$ for $\gamma\le 1/16$. So Theorem 9 is sharp in order.

---

## 1. Setting; the reduction lemma for decaying curves

**Setting.**
- Equation: $(Ax)'=-x+\mathcal G(x)$ on $(0,\infty)$, with $A$ bounded self-adjoint on a real separable Hilbert space $\mathbb H$.
- Hypothesis (H$_\gamma$): $\mathcal G(0)=0$ and $\operatorname{Lip}\mathcal G\le\gamma$.
- Weak solution: $x\in L^2_{\rm loc}$, $Ax\in H^1_{\rm loc}$, and the equation holds a.e.
- $T_A:=\mathcal F^{-1}m\,\mathcal F$ with $m(\omega)=(i\omega A+I)^{-1}$, acting on $L^2(\mathbb R;\mathbb H_{\mathbb C})$.

**Lemma (R′), decaying curves.** `lem:reduction` (paper, lines 171–176) assumes $x(t)=0$ for $t\ge t'$. Its proof uses this only to get $0\in S$ and $\mathcal G_0(0)=0$. The constructions in C9 and C1-ext decay but never vanish, so they need the following variant.

Assume:
- $x:[0,\infty)\to\mathbb H$ is continuous and $Ax\in C^1$;
- $g:=(Ax)'+x$, with $x(t)\to0$ and $g(t)\to0$ as $t\to\infty$;
- the chord condition $\|g(s)-g(t)\|\le\Lambda\|x(s)-x(t)\|$ holds for all $s,t\ge0$.

Letting $t\to\infty$ gives $\|g(s)\|\le\Lambda\|x(s)\|$. So $\mathcal G_0(x(t)):=g(t)$, $\mathcal G_0(0):=0$ is well defined and $\Lambda$-Lipschitz on $S:=x([0,\infty))\cup\{0\}$. Theorem KV extends it, and the rest of the proof is unchanged. This is trivial, but it should be stated (discrepancy D4).

---

## 2. C7 (Theorem 7)

### 2.1 Lemma 6.1 via Benedek–Calderón–Panzone: the hypotheses checked

Write $A=\int\alpha\,dE_\alpha$. For $\alpha\neq0$ let
$$k_\alpha(t)=|\alpha|^{-1}e^{-|t|/|\alpha|}\,\mathbf 1[\alpha t>0],\qquad \widehat{k_\alpha}(\omega)=(1+i\omega\alpha)^{-1}\quad(\hat f(\omega)=\textstyle\int f e^{-i\omega t}).$$
Then
$$T_Au=K*u+E(\{0\})u,\qquad K(t)=\int_{\alpha\neq0}k_\alpha(t)\,dE_\alpha\quad (t\neq0).$$

- **(K0)** $\|T_A\|_{L^2\to L^2}=\sup_\omega\|m(\omega)\|\le1$ (Plancherel holds for $\mathbb H$-valued functions).
- **(K1)** $K$ is norm-continuous on $\mathbb R\setminus\{0\}$, and $\|K(t)\|=\sup_\alpha|k_\alpha(t)|\le\sup_{a>0}a^{-1}e^{-|t|/a}=\dfrac1{e|t|}$.
- **(K2)** $\|K'(t)\|\le\sup_{a>0}a^{-2}e^{-|t|/a}=\dfrac{4}{e^2t^2}$, with the maximum at $a=|t|/2$.
- **(K3)** Hörmander condition. If $|t|>2|s|$, then $t$ and $t-s$ have the same sign, so
  $$\|K(t-s)-K(t)\|\le\frac{4|s|}{e^2(|t|-|s|)^2}\le\frac{16|s|}{e^2t^2},\qquad \int_{|t|>2|s|}\|K(t-s)-K(t)\|\,dt\le\frac{16}{e^2}.$$
- **(K4)** For $u\in L^\infty_c(\mathbb R;\mathbb H)$ and $t\notin\operatorname{supp}u$, $T_Au(t)=\int K(t-s)u(s)\,ds$; the $E(\{0\})$ term vanishes off the support.

These are exactly the hypotheses of the vector-valued Calderón–Zygmund theorem of Benedek–Calderón–Panzone (see Grafakos, *Classical Fourier Analysis*, §5.6, or García-Cuerva–Rubio de Francia, Ch. V):
- the operator is bounded on $L^r$ for one $r$ (here $r=2$);
- it is represented by a kernel off the support;
- the kernel satisfies the Hörmander condition.

Conclusions:
- $T_A$ is weak (1,1) with constant $\le c\,(1+16/e^2)$.
- For $1<p\le2$, Marcinkiewicz (plus Riesz–Thorin near $p=2$) gives $\|T_A\|_{p\to p}\le c/(p-1)$.
- The symbol $m(\omega)^*=(I-i\omega A)^{-1}$ belongs to $T_{-A}$, so $T_A^*=T_{-A}$, and duality gives $\|T_A\|_{p\to p}\le c\,(p-1)$ for $p\ge2$.

All constants are uniform in $A$, so Lemma 6.1 as stated ($C_p$ depends only on $p$, and $C_p\lesssim p$) is **correct**. Numerically, $\sup|t|\|K(t)\|=1/e$, $\sup t^2\|K'(t)\|=4/e^2$, and the Hörmander integral is at most $0.589\le16/e^2$ (§7.6).

**Fix (minor).** The bounds quoted in the claim, $\|m(\omega)\|\le1$ and $\|\omega m'(\omega)\|\le\frac12$, are correct: $\|\omega m'(\omega)\|=\sup_\alpha\frac{|\omega\alpha|}{1+\omega^2\alpha^2}=\frac12$. But they are the hypotheses of an operator-valued Mikhlin theorem, not of BCP. One must either verify (K1)–(K4), as above, or cite a Mikhlin theorem valid for operator-valued symbols on Hilbert space. The Mikhlin route gives a worse explicit $p$-dependence, which matters for C10.

### 2.2 Lemma 6.1′ (sharper): $C_p\le4\sqrt{2p}$ for $p>2$, and $C_p\gtrsim\sqrt p$ in general

**Lemma 6.1′.** For every bounded self-adjoint $A$, every $p\in(2,\infty)$ and every $u\in L^2\cap L^p(\mathbb R;\mathbb H)$,
$$\|T_Au\|_{L^p}\le 4\sqrt{2p}\,\|u\|_{L^p}.$$

*Proof.* Complexify $\mathbb H$; the norms are unchanged.

**(a) Diagonalise $A$.**
- By the spectral theorem there are a σ-finite measure space $(M,\mu)$, a bounded real measurable $a$ on $M$, and a unitary $U:\mathbb H_{\mathbb C}\to L^2(M,\mu)$ with $UAU^{-1}=$ multiplication by $a$.
- Identify $L^2(\mathbb R;L^2(M))=L^2(\mathbb R\times M)$ and put $\tilde u(t,m)=(Uu(t))(m)$.
- The partial Fourier transform in $t$ is unitary on $L^2(\mathbb R\times M)$ and acts fiberwise. Hence, for a.e. $m$, $(UT_Au)(\cdot,m)=S_{a(m)}\tilde u(\cdot,m)$, where $S_b=\mathcal F^{-1}(1+i\omega b)^{-1}\mathcal F$, $S_0=I$, and $S_bf=k_b*f$ for $b\neq0$. (Both sides are bounded and agree on tensors $\varphi\otimes\xi$.)

**(b) Pointwise domination.** Let $b>0$ and $f\in L^2(\mathbb R)$. Write $k_b(s)=\int_s^\infty b^{-2}e^{-r/b}\,dr$ for $s>0$. Then
$$|k_b*f(t)|\le\int_0^\infty b^{-2}e^{-r/b}\Big(\int_0^r|f(t-s)|\,ds\Big)dr\le Mf(t)\int_0^\infty\frac{r}{b^2}e^{-r/b}\,dr=Mf(t),$$
where $M$ is the uncentred Hardy–Littlewood maximal operator; $[t-r,t]$ contains $t$.
- For $b<0$ the same holds with $[t,t+r]$.
- For $b=0$, $|f|\le Mf$ a.e.
- Joint measurability holds because $M$ is a countable supremum over rational intervals.

Hence, for a.e. $t$,
$$\|T_Au(t)\|_{\mathbb H}\le\Big(\int_M\big(M\tilde u(\cdot,m)\big)(t)^2\,d\mu(m)\Big)^{1/2}.$$

**(c) Fefferman–Stein for $L^2(\mu)$-valued functions.**
- *Weighted inequality.* For every weight $w\ge0$, $\int(Mf)^2w\le16\int|f|^2\,Mw$. The weak (1,1) bound $w(\{Mf>\lambda\})\le\frac2\lambda\int|f|\,Mw$ follows from the one-dimensional covering lemma with overlap 2. Interpolating with the trivial $L^\infty$ bound by Marcinkiewicz gives the constant 16.
- *Unweighted bound.* $\|M\|_{L^s}\le2\,(2s/(s-1))^{1/s}$.
- *Duality.* Put $r=p/2$, so $r'=p/(p-2)$ and $2r'/(r'-1)=p$; hence $\|M\|_{L^{r'}}\le2p$. For $w\ge0$ with $\|w\|_{r'}\le1$, Tonelli and Hölder give
$$\iint\big(M\tilde u(\cdot,m)\big)^2w\,dt\,d\mu\le16\iint|\tilde u|^2\,Mw\,dt\,d\mu\le16\,\|u\|_{L^p}^2\,\|Mw\|_{r'}\le32p\,\|u\|_{L^p}^2.$$

Taking the supremum over $w$ gives $\|T_Au\|_p^2\le32p\,\|u\|_p^2$. ∎

**Lower bound (sharpness).** Let $A=\mathrm{diag}(2^{-n})_{n\ge1}$ and $I_m=[\ell_m,r_m)=[1-2^{1-m},1-2^{-m})$. Let $u=e_m$ on $I_m$ and $u=0$ off $[0,1)$, so $\|u\|_p=1$.
- Mode $n$ of $T_Au$ is $k_{2^{-n}}*\mathbf 1_{I_n}$.
- For $t\in I_m$ and $n<m$ it equals $(1-e^{-1})e^{-2^n(t-r_n)}\ge(1-e^{-1})e^{-1}$.
- Hence $\|T_Au(t)\|\ge(1-e^{-1})e^{-1}\sqrt{m-1}$ on $I_m$, and for every integer $N\ge1$,
$$\|T_A\|_{p\to p}\ge(1-e^{-1})e^{-1}\,2^{-(N+1)/p}\sqrt N .$$
- Taking $N=\lceil p/(2\ln2)\rceil$ gives $(c_0+o(1))\sqrt p$ with $c_0=(1-e^{-1})e^{-3/2}(2\ln 2)^{-1/2}=0.1198$.
- Numerically, with the exact formula (§7.7), $\|T_Au\|_p/\sqrt p=0.1204$ at $p=2048$, and the local growth exponent is $0.49$.

So $C_p\asymp\sqrt p$. The $O(p)$ in Lemma 6.1 is true but not sharp (discrepancy D2).

### 2.3 Localisation (proof of Theorem 7)

Let $p>2$ and $\gamma\le\gamma_p:=\min\{\frac14,\frac1{2C_p}\}$. Let $x\in L^\infty$ be a weak solution and $\delta>0$.

**Step 0.** Nazarov–Zumbrun steps 1–2 (valid for $\gamma\le\frac14$; `NOTE.md` §§1–3) give $x\in H^1_{\rm loc}((0,\infty))$ and $y:=x'\in L^2((\delta/2,\infty);\mathbb H)$.

**Step 1.**
- $\mathcal G\circ x$ is locally absolutely continuous: $\|\mathcal G(x(t))-\mathcal G(x(s))\|\le\gamma\int_s^t\|y\|$.
- $\mathbb H$ has the Radon–Nikodým property, so $h:=(\mathcal G\circ x)'$ exists a.e. and $\|h\|\le\gamma\|y\|$.
- Hence $Ay=(Ax)'=-x+\mathcal G(x)$ lies in $H^1_{\rm loc}\cap L^\infty$, with $\|Ay\|_\infty\le(1+\gamma)\|x\|_\infty$ and $(Ay)'=-y+h$.

**Step 2.**
- Take $\chi\in C^\infty$ with $\chi=0$ on $(-\infty,\delta/2]$, $\chi=1$ on $[\delta,\infty)$, and $0\le\chi'\le4/\delta$.
- Then $z:=\chi y\in L^2(\mathbb R;\mathbb H)$, $Az\in H^1(\mathbb R)$, and $(Az)'+z=\chi h+\chi' Ay$.
- Set $B(t)v:=\langle v,y(t)\rangle h(t)/\|y(t)\|^2$ if $y(t)\neq0$, and $B(t)=0$ otherwise. $B$ is strongly measurable, $\|B(t)\|\le\gamma$, and $B(t)z(t)=\chi(t)h(t)$ a.e.
- Since $z$ and $(Az)'$ are in $L^2$, taking Fourier transforms gives
$$z=T_A(Bz)+f,\qquad f:=T_A(\chi'Ay)\in L^2\cap L^p,$$
because $\chi'Ay$ is bounded with compact support.

**Step 3.** No a priori $L^p$ bound is assumed.
- $\Phi(w):=T_A(Bw)+f$ is a contraction on $X=L^2\cap L^p$, normed by $\max(\|\cdot\|_2,\|\cdot\|_p)$, with factor $\max(\gamma,C_p\gamma)\le\frac12$.
- Its fixed point $w_*$ is also the unique fixed point of $\Phi$ on $L^2$ (factor $\le\frac14$). Since $z$ is a fixed point in $L^2$, $z=w_*\in L^p$.
- Therefore
$$\|x'\|_{L^p(\delta,\infty)}\le\|z\|_p\le2\|f\|_p\le2C_p\|\chi'\|_p(1+\gamma)\|x\|_\infty\le 2C_p\cdot\tfrac4\delta\big(\tfrac\delta2\big)^{1/p}\cdot\tfrac54\|x\|_\infty .$$
- Hölder's inequality gives $x\in C^{0,1-1/p}([\delta,\infty))$.

Two pitfalls this route avoids:
- applying $T_A$ to $x'$ on all of $(0,\infty)$, where there is no $L^2$ control near 0;
- absorbing $\|z\|_p$ into the left-hand side without knowing it is finite.

With Lemma 6.1′, Theorem 7 holds with $\gamma_p=\dfrac{1}{8\sqrt{2p}}$ for every $p>2$.

### 2.4 Verdict on C7: VALID WITH FIXES (minor)

- **Fix 1.** Justify BCP through the kernel bounds (K1)–(K4), not through the Mikhlin bounds.
- **Fix 2,** if the written proof does not already do this: run the Neumann series in $L^2\cap L^p$ and use uniqueness in $L^2$, to avoid the circular a priori $L^p$ assumption.
- **Remark.** $C_p\lesssim p$ is not sharp; $C_p\asymp\sqrt p$ (§2.2).

---

## 3. C9 (Theorem 9): independent construction and proof

### 3.1 Profile

- Let $h(s)=1/(1+\exp(1/s-1/(1-s)))$ on $(0,1)$, with $h=0$ for $s\le0$ and $h=1$ for $s\ge1$.
- Let $\theta(v):=h(v+2)$, which rises from 0 at $v=-2$ to 1 at $v=-1$.
- Let $\Psi(v):=e^{-v}\theta(v)$ and $\psi:=\Psi'+\Psi=e^{-v}\theta'(v)$. Then $\operatorname{supp}\psi\subset[-2,-1]$ and $\int\psi e^v=1$.
- Let $P_1:=\sup|\psi'|$. Since $\psi(-2)=\psi(-1)=0$, $|\psi(v)|\le P_1\operatorname{dist}(v,\{-2,-1\})$.
- **Numerical value.** $P_1\le54.6507$: the grid maximum is $54.5681$ at $v=-1.7939$, and the grid error bound is $8.3\cdot10^{-2}$ (§7.1).
- Any profile of this type needs $P_1\ge1/\!\int_{-2}^{-1}\mathrm{dist}(v,\{-2,-1\})e^v\,dv=17.56$.

### 3.2 The curve

**Operator.** Take $\mathbb H=\ell^2$ with basis $e_0,e_1,\dots$, and set $Ae_0=e_0$ and $Ae_n=\alpha_ne_n$ with $\alpha_n=2^{-n}$ for $n\ge1$.

**Parameters.** $1<\kappa\le\sqrt2$, $q=\kappa/2$, $\lambda,c_0>0$, and $a_n=\lambda q^n$, so $2^na_n=\lambda\kappa^n$.

**Modes.**
$$x_0=c_0e^{-t},\quad g_0=0;\qquad x_n(t)=a_n\Psi\big(2^n(t-1)\big),\quad g_n(t)=a_n\psi\big(2^n(t-1)\big)\ (n\ge1).$$
Then $\alpha_nx_n'+x_n=g_n$ exactly, for every $n\ge0$.

**Structure.**
- Mode $n$ is forced only on $I_n=[\ell_n,r_n]=[1-2^{1-n},1-2^{-n}]$. The $I_n$ tile $[0,1)$, so exactly one mode is forced at any time.
- Mode $n$ vanishes before $I_n$ and decays freely after it: for $t\ge r_n$, $x_n(t)=a_ne^{-2^n(t-1)}$ and $x_n'(t)=-\lambda\kappa^ne^{2^n(1-t)}$. In particular $x_n'(1)=-\lambda\kappa^n$, matching the statement's amplitudes $\Lambda_n=\Lambda\kappa^n$.

**Regularity.**
- $x=\sum x_ne_n$ converges uniformly, since $|x_n|\le e^2a_n$.
- $(Ax)'=\sum a_n\Psi'(2^n(t-1))\,e_n$ converges uniformly.
- So $x$ is continuous, $Ax\in C^1$, and $g=(Ax)'+x=\sum g_ne_n$.

### 3.3 Two lower bounds (for $s<t$, $d=t-s$)

- **(L1) Clock.** $c_0(e^{-s}-e^{-t})\ge c_0e^{-1}d$ if $t\le1$, and $\ge c_0e^{-1}(1-s)$ if $s<1\le t$.
- **(L2) Free modes.** If $s\ge\ell_m$, every mode $k<m$ is free on $[s,\infty)$, decreasing, and satisfies $|x_k'|\ge\lambda\kappa^k$ on $[s,1]$. Hence $|x_k(s)-x_k(t)|\ge\lambda\kappa^k d$ if $t\le1$, and $\ge\lambda\kappa^k(1-s)$ if $t\ge1$.

**Clock condition (C):** $c_0^2e^{-2}\ge\lambda^2\kappa^2/(\kappa^2-1)=\lambda^2\sum_{k\le0}\kappa^{2k}$. The clock thus plays the role of the "virtual" modes $k\le0$.

Under (C), for $s\in I_m$ and $s<t\le1$,
$$D:=\|x(s)-x(t)\|^2\ge\lambda^2d^2\sum_{k\le m-1}\kappa^{2k}=\frac{\lambda^2d^2\kappa^{2m}}{\kappa^2-1}.$$
For $t\ge1$ the same bound holds with $d$ replaced by $1-s$.

### 3.4 Chord condition

Let $N:=\|g(s)-g(t)\|^2$. Each forcing satisfies $|g_n(\tau)|\le\lambda\kappa^nP_1\operatorname{dist}(\tau,\{\ell_n,r_n\})$ and $|g_n'|\le\lambda\kappa^nP_1$. Take $s<t$.

- **Case A: $s,t\ge1$.** $N=0$.
- **Case B: $s\in I_m$, $t\ge1$.** $N\le\lambda^2P_1^2\kappa^{2m}(1-s)^2$, so $N/D\le P_1^2(\kappa^2-1)$.
- **Case C: $s,t\in I_m$.** $N\le\lambda^2P_1^2\kappa^{2m}d^2$, so $N/D\le P_1^2(\kappa^2-1)$.
- **Case D: $s\in I_m$, $t\in I_n$, $n>m$.** $N\le\lambda^2P_1^2\big[\kappa^{2m}(r_m-s)^2+\kappa^{2n}(t-\ell_n)^2\big]$.
  - If $n=m+1$: $N\le\lambda^2P_1^2\kappa^{2m+2}d^2$, so $N/D\le\kappa^2(\kappa^2-1)P_1^2\le2(\kappa^2-1)P_1^2$.
  - If $n\ge m+2$: the first term contributes at most $(\kappa^2-1)P_1^2$ to $N/D$. For the second, $\kappa^{2n}(t-\ell_n)^2\le q^{2n}$, and $d\ge2^{-m-1}$ gives $D\ge\lambda^2q^{2m}/(4(\kappa^2-1))$. So it contributes at most $4q^{2(n-m)}(\kappa^2-1)P_1^2\le4q^4(\kappa^2-1)P_1^2\le(\kappa^2-1)P_1^2$.
- **The point $0$:** handled by Lemma (R′).

Hence the chord constant is $\Lambda\le P_1\sqrt{2(\kappa^2-1)}$.

### 3.5 Parameters and the exponent

**Choices.**
- $\kappa^2:=1+\gamma^2/(2P_1^2)$, so $\Lambda\le\gamma$.
- $c_0:=\varepsilon/(1+e^3)$.
- $\lambda:=c_0\sqrt{\kappa^2-1}/(e\kappa)$, i.e. equality in (C).

**Decay.** $\Psi(2^n(t-1))\le e^3e^{-t}$ and $\sum a_n^2\le\lambda^2$, so $\|x(t)\|\le(c_0+e^3\lambda)e^{-t}\le\varepsilon e^{-t}$.

**Exponent.** Set $\beta:=\log_2\kappa$. Then
$$\beta=\frac{1}{2\ln2}\ln\Big(1+\frac{\gamma^2}{2P_1^2}\Big)\ge\frac{\gamma^2}{4\ln2\,(P_1^2+\gamma^2/2)}\ge c_*\gamma^2,\qquad c_*=\frac1{4\ln2\,(P_1^2+\frac12)}=1.2074\cdot10^{-4}\quad(\gamma\le1).$$

**Nonlinearity.** By Lemma (R′) there is $\mathcal G$ with (H$_\gamma$) and $\mathcal G(x(t))=g(t)$.

### 3.6 The properties claimed in Theorem 9

- **Lower bound on $x'$ after $t=1$.** For $0<t-1\le\frac12$, choose $n$ with $2^{-n-1}<t-1\le2^{-n}$. Then $\|x'(t)\|\ge\lambda\kappa^ne^{-1}\ge\lambda e^{-1}2^{-\beta}(t-1)^{-\beta}$.
- **Lower bound on $x'$ before $t=1$.** For $t\in I_m$ with $m\ge2$ (i.e. $t\ge\frac12$), $\|x'(t)\|\ge|x_{m-1}'(t)|\ge\lambda\kappa^{m-1}\ge\lambda\kappa^{-1}(1-t)^{-\beta}$.
- **Upper bound.** Summing the active mode and the free modes gives $\|x'(t)\|\le C(\gamma)|t-1|^{-\beta}$.
- **Increments.** For $0<h\le\frac12$, choose $n$ with $2^{-n-1}<h\le2^{-n}$. Then
  - $\|x(1+h)-x(1)\|\ge a_n(1-e^{-1/2})\ge\lambda(1-e^{-1/2})h^{1-\beta}$;
  - $\|x(1-h)-x(1)\|\ge a_n(e^{2^nh}-1)\ge\lambda\kappa^nh\ge\lambda2^{-\beta}h^{1-\beta}$.
- **Integrability.** $x'\notin L^p$ near $t=1$ if and only if $p\beta\ge1$.
- **Smoothness.** $x$ is $C^\infty$ on $[0,1)\cup(1,\infty)$. On $[0,r_M]$ only modes $0,\dots,M$ are nonzero; on $[1+\eta,\infty)$ every derivative series converges uniformly.

### 3.7 Comparison with the statement

- **Algebra.** The stated $c_*=(2C_*^2\ln2)^{-1}\approx6.6\cdot10^{-6}$ with $C_*=329.55$ is consistent with a chord bound of the form $\Lambda\le C_*\sqrt{1-\kappa^{-2}}$, since $-\tfrac12\log_2(1-x)\ge x/(2\ln2)$.
- **Admissibility.** The stated $c_*$ is smaller than mine, so it is admissible.
- **What cannot be checked.** The value $C_*=329.55$ depends on the constructor's profile and estimates, which I did not see. My construction has the effective constant $\sqrt2\,P_1\kappa\approx77.3$.

### 3.8 The order $\gamma^2$ is sharp

Let $\gamma\le1/16$. By §2.2–2.3, $x'\in L^p((\delta,\infty))$ for every $p\in(2,1/(128\gamma^2)]$, and trivially for $p\le2$. A solution with $\|x'(t)\|\ge c|t-t_0|^{-\beta}$ near $t_0$ therefore has $\beta<128\gamma^2$. So the best exponent is $\beta(\gamma)\asymp\gamma^2$.

### 3.9 Verdict on C9: VALID

The numerical checks are in §7.2–7.5.

---

## 4. C10 (Corollary 10)

**Definition.** $\gamma_p^{\rm opt}$ is the supremum of the $\gamma$ such that, for every $A$ and every $\mathcal G$ with (H$_\gamma$), every bounded weak solution has $x'\in L^p_{\rm loc}((0,\infty))$. The defining property is monotone in $\gamma$, because (H$_{\gamma'}$) implies (H$_\gamma$) for $\gamma'\le\gamma$.

**Lower bound.** Theorem 7 with Lemma 6.1 gives $\gamma_p^{\rm opt}\ge\gamma_p\ge c/p$, as claimed. With Lemma 6.1′, $\gamma_p^{\rm opt}\ge\dfrac1{8\sqrt{2p}}$.

**Upper bound, $p\ge1/c_*$.** Take $\gamma=(c_*p)^{-1/2}\le1$ in Theorem 9. Then $p\beta\ge pc_*\gamma^2=1$, so $x'\notin L^p_{\rm loc}$, and $\gamma_p^{\rm opt}\le(c_*p)^{-1/2}$.

**Upper bound, $2<p<1/c_*$.** Theorem 9 with $\gamma\le1$ does not reach this range, so a separate argument is needed. Take $A=0$ and $\mathcal G=\mathrm{Id}$, so $\gamma=1$. The equation reads $0=0$, so every bounded measurable $x$ is a weak solution, for example $x=\mathbf 1_{[1,\infty)}e_1$, and its derivative is not in $L^p_{\rm loc}$. Hence $\gamma_p^{\rm opt}\le1<(c_*p)^{-1/2}$.
- The range is $p<8.3\cdot10^3$ with my $c_*$, or $p<1.5\cdot10^5$ with the stated one.

So $C=c_*^{-1/2}$ works for all $p>2$: $C=91.0$ with my $c_*$, or $C=388$ with the stated one. In summary,
$$\frac{1}{8\sqrt{2p}}\le\gamma_p^{\rm opt}\le\frac{91.0}{\sqrt p}\qquad\text{for all } p>2 .$$

**Verdict on C10: VALID** as stated. The claimed lower bound $c/p$ is true but not sharp.

---

## 5. C1-ext (a $C^1$ version of Theorem 1)

### 5.1 The cited theorem, checked in arXiv:2403.14317v2

**Numbering.** In arXiv v2 all environments share one counter. The relevant ones are:
- Definition 8: (LE);
- Definition 16: (LA$_k$);
- Definition 22: strict derivative relative to a set $A$;
- Definition 24: condition (W);
- Example 9: pairs with (LE);
- Example 20: pairs with (LA$_k$);
- Theorem 34: label `t:basic-C1-Lip`;
- Theorem 40: label `t:Ck_outside-Lip`;
- Example 41: pairs with both properties.

I did not check the numbering of the journal version.

**Definitions.**
- **(LE) with constant $C$:** every $L$-Lipschitz $f:A\to Y$, with $A\subset X$ arbitrary, has a $CL$-Lipschitz extension to $X$.
- **(LA$_k$) with constant $C$:** for every $L$-Lipschitz $f:U_X\to Y$ ($U_X$ the open unit ball) and every $\varepsilon>0$, there is a $CL$-Lipschitz $g\in C^k(U_X;Y)$ with $\sup_{U_X}\|f-g\|\le\varepsilon$.
- **(W):** $G:A\to\mathcal L(X,Y)$ is continuous, and for each $a\in A$, $G(a)$ is a strict derivative of $f$ at $a$ relative to $A$.

**Theorem 34 (verbatim content).** Let $X$ be normed and $Y$ Banach, and let $(X,Y)$ have (LE) and (LA$_1$), both with the same $C\ge1$. Let $\Omega$ be open and connected, and $A\subset\Omega$ relatively closed. If $f$ is $L$-Lipschitz, satisfies (W) with $G$, and $\sup_A\|G\|\le L$, then $f$ extends to a $16C^3L$-Lipschitz $g\in C^1(\Omega;Y)$ with $Dg=G$ on $A$.

**Theorem 40.** Under the same hypotheses plus (LA$_k$), the extension is $17C^3L$-Lipschitz and $C^k$ on $\Omega\setminus A$.

**The pair $(\ell^2,\ell^2)$.**
- (LE) holds with $C=1$ by Kirszbraun–Valentine (JZ Example 9).
- (LA$_1$), and in fact (LA$_\infty$), holds with some constant $C_A$ by JZ Example 20(b): an unconditional basis plus a $C^\infty$ Lipschitz bump; JZ cite Hájek–Johanis, *Smooth Analysis in Banach Spaces*, Cor. 7.87. JZ do not make $C_A$ explicit.
- Both properties hold with $C:=\max\{1,C_A\}$. Every infinite-dimensional separable $\mathbb H$ is isometric to $\ell^2$, so $C$ is an absolute constant.

### 5.2 The construction: §3 with $\kappa=1$

**Construction.** Take $a_n=\lambda2^{-n}$, with the same profile, clock and operator as in §3. Then $\|x(t)\|\le(c_0+e^3\lambda)e^{-t}$.

**Chord bounds.** With $\kappa=1$, (L1) and (L2) give $D\ge d^2\big(c_0^2e^{-2}+\lambda^2(m-1)\big)$, with $(1-s)^2$ in place of $d^2$ when $t\ge1$. The cases of §3.4 give $N\le\lambda^2P_1^2d^2$, respectively $\lambda^2P_1^2(1-s)^2$; in Case D, use $a^2+b^2\le(a+b)^2$. Hence:
- the global chord constant is $\Lambda\le e\lambda P_1/c_0$;
- the chord constant on $[\ell_{m_0},\infty)$ is $\Lambda_{\rm loc}(m_0)\le P_1\big(m_0-1+c_0^2e^{-2}\lambda^{-2}\big)^{-1/2}\to0$ as $m_0\to\infty$.

**Behaviour at $t=1$.**
- $\|x'(t)\|\ge\lambda\sqrt{m-1}$ on $I_m$, and $\|x'(t)\|\asymp\sqrt{\log(1/|t-1|)}$.
- $\|x(1+h)-x(1)\|\ge\lambda(1-e^{-1})\,h\,\lfloor\log_2(1/h)\rfloor^{1/2}$, so $x$ is not Lipschitz near $t=1$. This is statement (iii).

### 5.3 The jet and condition (W): statement (ii)

**The set $S$.** Let $S=x([0,\infty))\cup\{0\}$. The clock makes $x$ injective. Setting $x(\infty):=0$ makes $x:[0,\infty]\to S$ a continuous bijection from a compact space, hence a homeomorphism; in particular $S$ is compact.

**The jet.** Define $f(x(t)):=g(t)$ and $f(0):=0$. Define
$$G(x(t))\,v:=\frac{\langle v,x'(t)\rangle}{\|x'(t)\|^2}\,g'(t)\quad(t<1),\qquad G:=0\ \text{on } x([1,\infty))\cup\{0\}.$$

**Continuity and size of $G$.** $\|G(x(t))\|=\|g'(t)\|/\|x'(t)\|$, which is at most $\lambda P_1/(c_0e^{-1})$ by the clock, and at most $P_1/\sqrt{m-1}$ on $I_m$ by the free modes. The second bound tends to 0 as $t\to1^-$. So $G$ is norm-continuous on $S$ and $\sup\|G\|\le e\lambda P_1/c_0$.

**Strict derivative at $x(t_1)$, $t_1<1$.**
- Since $G(\tau)x'(\tau)=g'(\tau)$, we have $g(r)-g(s)-G(t_1)(x(r)-x(s))=\int_s^r\big(G(\tau)-G(t_1)\big)x'(\tau)\,d\tau$.
- Moreover $\int_s^r\|x'\|\le\big(\sup_{[0,(1+t_1)/2]}\|x'\|\big)(r-s)\le C\|x(r)-x(s)\|$ by (L1).
- So the difference quotient is at most $C\sup_{[s,r]}\|G(\tau)-G(t_1)\|\to0$.

**Strict derivative at $x(1)$.** Here $G=0$, and the quotient is $\|g(s)-g(r)\|/\|x(s)-x(r)\|\le\Lambda_{\rm loc}\to0$.

**At $x(t_1)$ with $t_1>1$, and at $0$.** On a relative neighbourhood $f=0$ and $G=0$, so there is nothing to check.

Hence $(f,G)$ satisfies (W), which proves statement (ii).

### 5.4 Application of Theorem 34

- Set $L:=e\lambda P_1/c_0$, and apply Theorem 34 with $X=Y=\Omega=\mathbb H$ and $A=S$. This gives $F\in C^1(\mathbb H;\mathbb H)$ that is $16C^3L$-Lipschitz, with $F|_S=f$ and $DF=G$ on $S$.
- Choose $\lambda:=\gamma c_0/(16C^3eP_1)$ and $c_0=\varepsilon/(1+e^3)$, and put $\mathcal G:=F$.
- Then $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\operatorname{Lip}\mathcal G\le\gamma$, $\|x(t)\|\le\varepsilon e^{-t}$, and $(Ax)'=-x+\mathcal G(x)$ for every $t\ge0$. This is statement (i).
- Theorem 40 even gives $\mathcal G\in C^\infty(\mathbb H\setminus S)$, at the cost of the constant $17C^3L$.

### 5.5 Verdict on C1-ext: VALID

---

## 6. Discrepancies with the statements

- **D1 (C7).** Lemma 6.1 quotes the Mikhlin-type bounds $\|m\|\le1$ and $\|\omega m'\|\le\frac12$ (both correct), but BCP's hypothesis is the kernel/Hörmander condition. Fixed by (K1)–(K4) in §2.1.
- **D2 (C7, C10, C9).** $C_p\lesssim p$ is correct but not sharp: $C_p\asymp\sqrt p$ (Lemma 6.1′ and the lower bound in §2.2). Consequences:
  - Corollary 10's lower bound improves to $\gamma_p^{\rm opt}\ge1/(8\sqrt{2p})$, so $\gamma_p^{\rm opt}\asymp p^{-1/2}$.
  - Theorem 9's $\beta\ge c_*\gamma^2$ is sharp in order: $\beta<128\gamma^2$ for $\gamma\le1/16$.
- **D3 (C10).** For "all $p>2$", Theorem 9 alone gives the upper bound only for $p\ge1/c_*$. For smaller $p$ one needs the trivial example $A=0$, $\mathcal G=\mathrm{Id}$, or something equivalent. If the written proof already does this, there is no issue.
- **D4 (C9, C1-ext).** `lem:reduction` is stated for curves vanishing after $t'$. Decaying curves need the variant (R′) of §1, which is trivial but should be stated.
- **D5 (C9).** My admissible $c_*=1.21\cdot10^{-4}$ comes from an explicit profile with $P_1=54.65$. The stated $c_*\approx6.6\cdot10^{-6}$ is also admissible. The stated $C_*=329.55$ cannot be checked without the constructor's profile.
- **D6 (C1-ext).** "Theorem 34" matches the arXiv v2 numbering; the journal numbering is unchecked. The (LA$_1$) constant for $(\ell^2,\ell^2)$ is finite and absolute but not explicit in JZ.
- **D7 (C1-ext), wording only.** In my "suitable version" the bumps end at $r_n=1-2^{-n}$, not all at $t_0=1$ as in the description of Theorem 1. The free decay then gives $x_n'(1)=-\lambda$ for every $n$, so the mechanism is the same.

No claim is INVALID.

---

## 7. Numerical checks

Scripts are in `/tmp/br2`: `profile.py`, `chord.py`, `growth_u.py`, `kappa1_u.py`, `clocktest.py`, `misc_checks.py`, `lp_growth.py`, `lp_growth2.py`. They use Python with numpy, scipy and mpmath. The numerics test the inequalities on truncated curves (finitely many modes, finite grids); they are evidence, not proofs.

### 7.1 Profile (`profile.py`, mpmath)

| Quantity | Value |
|---|---|
| $\sup\lvert h'\rvert$ | 2.000000 |
| $\sup\lvert h''\rvert$ | ≈ 9.841014 |
| $\sup\psi$ | ≈ 9.446371 |
| $\sup\lvert\psi'\rvert$ on the grid | 54.568102, at $v=-1.79394$ |
| Grid error bound | ≤ $8.26\cdot10^{-2}$ |
| $P_1$ used | 54.6507 |
| Crude bound $e^2(\sup\lvert h'\rvert+\sup\lvert h''\rvert)$ | 87.49 |
| $\int\psi e^v$ | 1 |
| $c_*=1/(4\ln2(P_1^2+\frac12))$ | $1.2074\cdot10^{-4}$ |
| Lower bound on $P_1$ for any profile of this type | 17.5579 |

### 7.2 Chord ratios with growing amplitudes (`chord.py` on a $t$-grid with 24–40 modes; `growth_u.py` on a $u=1-t$ grid with 120 modes)

$c_0$ is set at the clock threshold and $\lambda=1$. The table gives $\sup N/D$ divided by $P_1^2(\kappa^2-1)$; the proved bound is 2.

| $\kappa^2-1$ | $\sup N/D\,/\,(P_1^2(\kappa^2-1))$ |
|---|---|
| 0.5 | 0.207–0.213 |
| 0.1 | 0.366–0.38 |
| 0.01 | 0.81–0.83 |

The ratios over infinitesimal pairs are similar. The maximiser lies in the self-similar regime near $t=1$, and the values are stable under changes of the number of modes and the grid density.

### 7.3 The clock condition is necessary (`clocktest.py`, 24 modes, 48 points per interval)

$\sup N/D$ for $c_0$ equal to a fraction of the threshold $e\kappa\lambda/\sqrt{\kappa^2-1}$:

| $\kappa^2-1$ | Proved bound | $1\times$ | $0.3\times$ | $0.1\times$ | $c_0=0$ |
|---|---|---|---|---|---|
| 0.1 | 597 | 112.6 | 421.5 | 3645.7 | $5.3\cdot10^6$ |
| 0.01 | 59.7 | 24.6 | 94.3 | 379.6 | $5.3\cdot10^6$ |

Without a clock of size about $\lambda/\sqrt{\kappa^2-1}$ the chord constant blows up.

### 7.4 $\kappa=1$, the C1-ext curve (`kappa1_u.py`, $c_0=\lambda=1$)

**Global ratio.** $\sup N/D=2725$, below the proved $e^2P_1^2\approx2.21\cdot10^4$.

**Local ratios.** With $\mathrm{eff}=m_0-1+e^{-2}$ and the supremum over $s,t\ge\ell_{m_0}$:

| $m_0$ | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|
| $\mathrm{eff}\cdot\sup N/D$ | 842.8 | 1323.4 | 1793.8 | 2162.2 | 2404.1 | 2545.0 |

All values are at most $P_1^2=2987$. This confirms $\Lambda_{\rm loc}^2=O(1/m_0)$; empirically $\Lambda_{\rm loc}^2\approx P_1^2/(m_0+17)$.

**Jet.** $\mathrm{eff}\cdot\sup\|G\|^2$ rises from 831 to 2732, also below $P_1^2$.

**Implementation note.** A first version froze at $\sup N/D=37.1$ for $m_0\ge64$. This was catastrophic cancellation in $e^{2^ku}-e^{2^ku'}$ that underestimated $D$. The fix subtracts a constant vector and uses `expm1`.

### 7.5 Exponents (`misc_checks.py`)

Log-log slopes of $\|x'(t)\|$ and of $\|x(1\pm h)-x(1)\|$ match $-\beta$ and $1-\beta$ to four digits:

| $\kappa^2-1$ | $\beta$ | Slope of $\lVert x'\rVert$ | Slope of increments |
|---|---|---|---|
| 0.5 | 0.29248 | −0.2925 | 0.7075 |
| 0.1 | 0.06875 | −0.0688 | 0.9311 |

### 7.6 Kernel constants (`misc_checks.py`)

| Quantity | Value | Bound |
|---|---|---|
| $\sup\lvert t\rvert\,\lVert K(t)\rVert$ | 0.367879 | $1/e$ |
| $\sup t^2\lVert K'(t)\rVert$ | 0.541341 | $4/e^2$ |
| Hörmander integral (supremum over $s$) | 0.5889 | $16/e^2=2.1654$ |

### 7.7 Growth of $\|T_A\|_{p\to p}$ for $A=\mathrm{diag}(2^{-n})$ (`lp_growth2.py`)

The test function is $u=e_m$ on $I_m$, so $\|u\|_p=1$. The computation uses exact formulas and log-sum-exp, with 8000 modes and 256 points per interval.

| $p$ | 2 | 8 | 32 | 128 | 512 | 2048 |
|---|---|---|---|---|---|---|
| $\lVert T_Au\rVert_p$ | 0.6065 | 0.6900 | 0.8748 | 1.4526 | 2.7617 | 5.4484 |
| $\lVert T_Au\rVert_p/\sqrt p$ | 0.429 | 0.244 | 0.155 | 0.128 | 0.1221 | 0.1204 |

- The local exponent between $p=512$ and $p=2048$ is $0.490$, and the ratio approaches the limit $0.1198$ predicted in §2.2. Numerics can only confirm the lower bound $\|T_A\|_{p\to p}\gtrsim\sqrt p$; the matching upper bound $4\sqrt{2p}$ is Lemma 6.1′, proved in §2.2.
- **Caution.** The smooth forcing $u=g'$ of the Theorem 1 curve (`lp_growth.py`) shows no growth for $p\le128$: the ratio stays at 0.16–0.20, because $\|g'\|_p$ itself climbs towards $\sup|g'|\approx P_1$. A flat test function is needed to see the $\sqrt p$ growth.
