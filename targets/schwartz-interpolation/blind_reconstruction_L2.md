# N163 — Blind reconstruction, LEVEL 2

**Level: 2.** I was given the statements of the key steps, with the proofs withheld. Role: blind reconstructor.

**Blindness record.** In `targets/schwartz-interpolation/` I opened only `level2_statements.md`, and I wrote only this file.
I did not open `STATE.md`, `PROGRESS.md` or any git history. I used these other sources:
- `targets/ROLES.md`;
- `problems/N163-…/problem.tex`;
- the Kulikov–Nazarov–Sodin source `data/src/P138/main.tex` ([KNS]; I read lines 280–580, 636–800, 990–1130 and 1507–1830);
- in `/tmp`: the arXiv source of Cassese–Ramos, arXiv:2503.15733 ([CR]; only their counterexample passage, lines 1610–1660 of
  their `main.tex`);
- D. Vogt's preprint *Interpolation of nuclear operators and a splitting theorem for exact sequences of Fréchet spaces*
  (Wuppertal manuscript N_12; statement of Thm 3.4 and the definitions in its §3);
- the published chapter abstract of Meise–Vogt §30, which gives the statement of 30.1 verbatim.

Because of strict blindness I cannot compare my proofs with the written proof. The verdicts below rate the *statements*, on the
basis of my own reconstruction. Scratch code: `/tmp/l2num/` (numerics, evidence only, §15).

---

## 0. Summary of verdicts

| Statement | Verdict |
|---|---|
| Conventions R1, R2, facts (F1)–(F3), (S1)–(S4) | correct (F1 and R1 are cited from [KNS]; S4 is cited; the rest is re-proved in §2) |
| Lemma 2.1 | VALID (reconstructed) |
| Proposition 2.2 | VALID (reconstructed) |
| Lemma 2.3 | VALID (reconstructed) |
| Definitions (DN), (Ω) | agree verbatim with Vogt N_12 §3 and with Meise–Vogt |
| Theorem 2.4 (cited) | correctly cited. The Fréchet–Hilbert version (Meise–Vogt 30.1; Vogt N_12 Thm 3.4) applies, and its hypotheses hold here (§6) |
| K-closedness definition, trivial reverse inequality | VALID |
| Proposition 2.5 | VALID (reconstructed); the quantifiers are exactly right (§7) |
| Corollary 2.6 | VALID |
| Remark (necessity) | VALID |
| Lemma 3.1 | VALID (reconstructed) |
| **Lemma A** | **VALID (reconstructed)**, with the class $\mathfrak C_\theta$ defined as in §1.2 (the statements file does not define it). It needs $\Phi(0)=0$ (§9.5). KNS's Claim 3 (`claim:auxPhi`) can *not* be reused verbatim: it hides a weight dependence. A homogeneous replacement is given in §9.4 |
| **Lemma B** | **VALID (reconstructed)** (§10) |
| Lemma 5.1 | VALID (elementary) |
| **Theorem 5.2** | **VALID (reconstructed)** (§12) |
| **Main Theorem** | **VALID (reconstructed)**, modulo the cited results listed in §13 |

**Overall verdict (level 2): VALID (reconstructed).** I found no false statement and no step I could not prove. The places where
care is genuinely needed are:
- the homogeneous Fourier-side bound in Lemma A (§9.4);
- the "phase-space balance" $W_0(R_\tau)=V_0(\rho_\tau)$ in Lemma B (§10);
- the removal of the added points in Theorem 5.2, which is uniform in $\tau$ because $\min(1,\tau^2)w_{k_0}\le\tilde w_\tau$ (§12, Step 4).

§14 explains why the argument does not contradict the Cassese–Ramos counterexample.

---

## 1. Conventions

### 1.1 Notation
$\hat f(\xi)=\int f(x)e^{-2\pi i x\xi}dx$, so $\|f'\|_2^2=4\pi^2\int\xi^2|\hat f|^2$ and $\hat{\hat f}(x)=f(-x)$. $\langle x\rangle=(1+x^2)^{1/2}$.
$\mathcal H=\{f\in L^2:\ \int(1+x^2)|f|^2+\int(1+\xi^2)|\hat f|^2<\infty\}$; it is Fourier invariant, $\mathcal H\subset H^1(\mathbb R)$, and
functions in $\mathcal H$ are continuous, with $|f(x)|\le\sqrt\pi\|f\|_{H^1}$.
$H_s=\mathcal H_{s,p,q}$ with $\|f\|_{H_s}^2=\int(1+|x|^{2ps})|f|^2+\int(1+|\xi|^{2qs})|\hat f|^2$ and $s\ge s_0=1/\min(p,q)$. Then
$ps\ge1$ and $qs\ge1$, so $H_s\subset\mathcal H$ continuously: $1+x^2\le2(1+|x|^{2ps})$.

This weighting is the right one: it is the one KNS's §6.1 actually proves, with $\Phi_T(U^2)\approx|x|^{2ps}$ and
$\Psi_T(V^2)\approx|\xi|^{2qs}$. The norm formula printed at KNS line 412 has the indices interchanged, while the set definition
there ($f\in H_{qs}$, $\hat f\in H_{ps}$) is consistent with this weighting.

$\Gamma=\Lambda\sqcup M$, $w_s(\lambda)=(1+|\lambda|)^{(2s-1)p+1}$, $w_s(\mu)=(1+|\mu|)^{(2s-1)q+1}$, $\ell_s=\ell^2(\Gamma,w_s)$,
$E=\bigcap_{s\ge s_0}\ell_s$, $Tf=((f(\lambda))_\lambda,(\hat f(\mu))_\mu)$.
The exponents are affine in $s$, so for $k=(1-\vartheta)k_0+\vartheta m$
$$w_k=w_{k_0}^{1-\vartheta}w_m^{\vartheta},\qquad \|y\|_{\ell_k}\le\|y\|_{\ell_{k_0}}^{1-\vartheta}\|y\|_{\ell_m}^{\vartheta}\quad\text{(Hölder)}.\tag{1.1}$$
Also $w_s\le w_{s'}$ for $s\le s'$.

### 1.2 The class $\mathfrak C_\theta$
The statements file uses $\mathfrak C_\theta$ without defining it ("convex weights of bounded growth"). I use the following
definition, which is the minimal one under which Lemma A can hold and Lemma 5.1 makes sense.

> $\mathfrak C_\theta$ ($\theta\ge1$) is the set of $C^1$ functions $\Phi:[0,\infty)\to[0,\infty)$ that are convex and
> non-decreasing, satisfy $\Phi(0)=0$, and satisfy $t\Phi'(t)\le\theta\,\Phi(t)$ for all $t>0$.

Elementary properties, for $\Phi\in\mathfrak C_\theta$, $s\ge0$, $\Lambda_0\ge1$:
- **(P1)** $\Phi(\Lambda_0 s)\ge\Lambda_0\Phi(s)$, by convexity and $\Phi(0)=0$.
- **(P2)** $\Phi(\Lambda_0 s)\le\Lambda_0^{\theta}\Phi(s)$. Indeed $\frac{d}{dr}[r^{-\theta}\Phi(r)]=r^{-\theta-1}(r\Phi'(r)-\theta\Phi(r))\le0$ on $(0,\infty)$.
- **(P3)** $\Phi'(s)\le\theta\Phi(s)/s$ for $s>0$; this is the definition.
- **(P4)** If $a\ge1$ then $\Psi(s):=\Phi(s^a)$ belongs to $\mathfrak C_{a\theta}$. Indeed, it is the composition of the non-decreasing
  convex $\Phi$ with the convex increasing $s^a$, $\Psi(0)=0$, and $s\Psi'(s)=as^a\Phi'(s^a)\le a\theta\Psi(s)$.
- **(P5)** If $\Phi\in\mathfrak C_\theta$ and $c,d>0$, then $c\,\Phi(\cdot/d)\in\mathfrak C_\theta$.

Here $C^1$ convex functions have $\Phi'$ non-decreasing, and $\Phi(y)-\Phi(x)\ge\Phi'(x)(y-x)$ for all $x,y\ge0$.

### 1.3 Two elementary tools
**(T1) The K-functional of a weighted $\ell^2$ couple.** Let $\omega_0,\omega_1>0$ be weights on a countable set, and set
$K(\tau,y)=\inf_{y=y_0+y_1}(\|y_0\|_{\ell^2(\omega_0)}+\tau\|y_1\|_{\ell^2(\omega_1)})$. Then
$$\textstyle\sum\min(\omega_0,\tau^2\omega_1)|y|^2\le 2K(\tau,y)^2 .$$
*Proof.* $\min(\omega_0,\tau^2\omega_1)|y_0+y_1|^2\le2\omega_0|y_0|^2+2\tau^2\omega_1|y_1|^2$; sum, and use $A^2+B^2\le(A+B)^2$. $\square$
The converse, $K\le\sqrt2(\sum\min(\cdot)|y|^2)^{1/2}$, holds by splitting $y$ pointwise; it is not needed.

**(T2) Peetre's inequality and weighted Young's inequality.**
$\langle x\rangle^{2r}\le2^r\langle x-y\rangle^{2r}\langle y\rangle^{2r}$ for $r\ge0$. If a weight satisfies
$\omega(x)\le A\langle x-y\rangle^{2r}\omega(y)$ for all $x,y$, then
$$\|\omega^{1/2}(\phi*h)\|_2\le A^{1/2}\,\|\langle\cdot\rangle^r\phi\|_1\,\|\omega^{1/2}h\|_2 .$$
To see this, bound $\omega(x)^{1/2}|\phi*h(x)|\le A^{1/2}\int|\phi(x-y)|\langle x-y\rangle^r\,\omega(y)^{1/2}|h(y)|dy$ and apply Young's
$L^1*L^2$ inequality. The weights $\min(\langle x\rangle^{2r_0},\tau^2\langle x\rangle^{2r_1})$ with $0\le r_0\le r_1$ satisfy the
hypothesis with $A=2^{r_1}$, $r=r_1$, uniformly in $\tau>0$.

---

## 2. The facts used (R1, R2, F1–F3, S1–S4)

**R1 (KNS Claim 1, lines 440–468).** This is cited. I read the proof: it is a greedy thinning, and it is correct for each of the
four half-sequences. Zero coefficients for the discarded nodes turn a formula for the sub-pair into a formula for the pair.

**R2 (symmetry).** Write $(\Lambda,M)\mapsto(M,-\Lambda)$ with parameters $(q,p)$.
- Supercriticality and separation are preserved. Reflection maps the gap $(\lambda_j,\lambda_{j+1})$ to a gap of the same length,
  now weighted by $|\lambda_{j+1}|^{p-1}$ instead of $|\lambda_j|^{p-1}$. The gaps tend to $0$, so $|\lambda_{j+1}|/|\lambda_j|\to1$
  and the limsup is unchanged. The separation definition is already symmetric.
- $\|\hat f\|_{\mathcal H_{s,q,p}}=\|f\|_{\mathcal H_{s,p,q}}$, since
  $\int(1+|x|^{2qs})|\hat f(x)|^2+\int(1+|\xi|^{2ps})|f(-\xi)|^2$ is exactly the $H_{s,p,q}$ norm of $f$.
- $T'\hat f=JTf$, where $J$ is the reindexing $\lambda\mapsto-\lambda$, $\mu\mapsto\mu$. $J$ is an isometry
  $\ell_s(\Lambda\sqcup M;p,q)\to\ell_s(M\sqcup(-\Lambda);q,p)$ for every $s$, because the weight of a node depends only on the
  parameter attached to its set.
- $\mathcal F$ and $J$ are simultaneously isometric at all levels. Hence they preserve K-functionals of the couples
  $(H_{k_0},H_m)$ and $(\ell_{k_0},\ell_m)$, map $X$ onto $X'$ and $E$ onto $E'$, and transport formulas:
  $f=\mathcal F^{-1}\hat f=\sum_\lambda f(\lambda)\mathcal F^{-1}b'_{-\lambda}+\sum_\mu\hat f(\mu)\mathcal F^{-1}a'_\mu$, where
  $a'_\mu$ and $b'_\nu$ ($\nu\in-\Lambda$) are the coefficient functions of the pair $(M,-\Lambda)$.

**(F1) KNS Theorem 2, lines 474–489.** This is cited, and its hypotheses hold: a separated supercritical pair and $s\min(p,q)\ge1$.
The conclusion holds for every $f\in\mathcal H$. If $f\in\mathcal H$ and $Tf\in\ell_s$, then $f\in H_s$.

I checked the proof (§6, lines 1507–1830). §6.1 proves the lower bound with finitely many added points, for $f\in\mathcal H$ with
finite sums. §6.2 removes the added points, for $f\in H_s$, by Duffin–Schaeffer together with the completeness given by KNS
Theorem 1-UP. Lines 1754–1758 give the regularity. §6.3 gives the upper bound, using separation.

Independently, the regularity clause and the added-point lower bound follow from my Lemma A (§9.6). Only the removal of the
added points at one fixed level (Duffin–Schaeffer plus Theorem 1-UP) is used as a black box. Its constant $c_s$ is not explicit,
but it enters the K-closedness proof only once, at the single level $k_0$.

**(F2)** $|f(x)|\le\int|\hat f|\le\sqrt\pi(\int(1+\xi^2)|\hat f|^2)^{1/2}\le\sqrt{2\pi}\|f\|_{H_s}$, using
$1+\xi^2\le2(1+|\xi|^{2qs})$ for $qs\ge1$. The same bound holds for $\hat f$.

**(F3) KNS Lemma 3.1, `wirt1`.** Proof, for $g$ absolutely continuous on $[\alpha,\beta]$ with $g'\in L^2$. Let $\ell$ be the
linear interpolant of $g$ at $\alpha,\beta$, and $h=g-\ell$. Then:
- $\int|h|^2\le(\frac{\beta-\alpha}{\pi})^2\int|h'|^2$ (the classical inequality, since $h(\alpha)=h(\beta)=0$);
- $\int|h'|^2=\int|g'|^2-|g(\beta)-g(\alpha)|^2/(\beta-\alpha)\le\int|g'|^2$, because $h'\perp1$;
- $|g|^2\le(1+\varepsilon)|h|^2+(1+\varepsilon^{-1})|\ell|^2$;
- $\int|\ell|^2\le(\beta-\alpha)\max(|g(\alpha)|^2,|g(\beta)|^2)$. $\square$

**(S1) $C_c^\infty$ is dense in $H_s$.** The given proof is correct. Spatial truncation $\chi(x/n)f$ converges by dominated
convergence. On the Fourier side, $h\mapsto h*\phi_n$ with $\phi_n=n\hat\chi(n\cdot)$, $\int\phi_n=\chi(0)=1$, is uniformly bounded
on $L^2(\langle\xi\rangle^{2qs})$ by (T2): $\|\langle\cdot\rangle^{qs}\phi_n\|_1\le\|\langle\cdot\rangle^{qs}\hat\chi\|_1$ for $n\ge1$.
It converges on $C_c$, hence strongly. Finally, mollify, using $|\hat\rho_\epsilon|\le1$ and dominated convergence.

**(S2) $\bigcap_sH_s=\mathcal S$, with the same topology.** The inclusion $\mathcal S\hookrightarrow\bigcap H_s$ is continuous.
Conversely, let $x^jf\in L^2$ and $\xi^k\hat f\in L^2$ for all $j,k$. Put $g=\hat f$; then $g^{(i)}=\mathcal F((-2\pi ix)^if)\in L^2$
and $\xi^lg\in L^2$ for all $i,l$.

Claim: $\xi^lg^{(i)}\in L^2$ for all $i,l$. By induction on $i$, it suffices to treat $\xi^lg'$. With $\chi_R(\xi)=\chi(\xi/R)$,
integration by parts on the compact support gives
$$Y_R^2:=\|\xi^l\chi_Rg'\|_2^2\le Y_R\big(2l\|\xi^{l-1}g\|_2+2\|\chi'\|_\infty\|\xi^lg\|_2\big)+\|g''\|_2\|\xi^{2l}g\|_2 .$$
So $Y_R$ is bounded uniformly in $R$, and $\xi^lg'\in L^2$.

Hence $\xi^lg^{(i)}\in L^1$. Then $x^jf^{(k)}$ is, up to constants, the inverse Fourier transform of the $L^1$ function
$\partial^j(\xi^k\hat f)$, so it is bounded. Thus $f\in\mathcal S$. The identity map between the Fréchet spaces $\mathcal S$ and
$(\bigcap H_s,(\|\cdot\|_{H_s}))$ is a continuous bijection, hence a topological isomorphism by the open mapping theorem.

**(S3)** Let $\Lambda$ be $p$-separated. On $[r,2r]$ the gaps are $\ge c(1+2r)^{1-p}$, so $\#(\Lambda\cap\pm[r,2r])\le C(1+r)^p$, and
dyadic summation gives $\sum(1+|\lambda|)^{-2p}<\infty$. Likewise for $M$. So $\sum_\gamma w_s/w_{s+1}<\infty$, and
$\sum_\gamma(w_s/w_{s+2})^{1/2}\le(\sum w_s/w_{s+1})^{1/2}(\sum w_{s+1}/w_{s+2})^{1/2}<\infty$. By the Grothendieck–Pietsch criterion,
$E$ is a nuclear Köthe echelon space. Moreover
$$\textstyle\sum_\gamma|x_\gamma|\,\|e_\gamma\|_{\ell_s}=\sum_\gamma|x_\gamma|w_s^{1/2}\le\|x\|_{\ell_{s+1}}\big(\sum_\gamma w_s/w_{s+1}\big)^{1/2},\tag{2.1}$$
so $x=\sum x_\gamma e_\gamma$ converges absolutely in $E$.

**(S4)** This is cited: $\mathcal S\cong\mathfrak s$ by the Hermite expansion. The (Ω) inequality for $\mathfrak s$ is the Hölder
computation in the statements file; I checked it. For $k\le q$ it is trivial, because the dual norms decrease in the index.
(DN) and (Ω) are isomorphism invariants.

---

## 3. Lemma 2.1 — VALID

(a) $\|Tf\|_{\ell_s}\le C_s^{1/2}\|f\|_{H_s}$ and $\|f\|_{H_s}\le c_s^{-1/2}\|Tf\|_{\ell_s}$ by (F1), and the $H_s$ norms generate the
topology of $\mathcal S$ by (S2). So $T:\mathcal S\to E$ is continuous and injective, with continuous inverse on $X=T(\mathcal S)$.
$X$ is closed: if $Tf_n\to y$ in $E$, then $(f_n)$ is Cauchy in every $H_s$, hence in $\mathcal S$; so $f_n\to f$ and $Tf=y$.

(b) $H_s$ is complete. It is a closed subspace of $L^2(1+|x|^{2ps})\times L^2(1+|\xi|^{2qs})$ via $f\mapsto(f,\hat f)$. So
$X_s=T(H_s)$ is closed in $\ell_s$ by the two-sided bound. $\mathcal S$ is dense in $H_s$ by (S1), so $X$ is $\ell_s$-dense in $X_s$.

(c) Let $s\le s'$ and $y=Tf\in X_s\cap\ell_{s'}$ with $f\in H_s\subset\mathcal H$. By the regularity clause of (F1), $f\in H_{s'}$.
If moreover $y\in E$, then $f\in\bigcap_{s'}H_{s'}=\mathcal S$; this is (S2), equivalently KNS Corollary 1. The reverse inclusions
are trivial. $\square$

## 4. Proposition 2.2 — VALID

Let $P:E\to X$ be a continuous projection and $R=T^{-1}P:E\to\mathcal S$. Then $R$ is continuous and $RT=\mathrm{id}_{\mathcal S}$.
Put $a_\lambda=Re_\lambda$ and $b_\mu=Re_\mu$.

Continuity of $R$ gives, for each $s$, an $s'\ge s$ and a $C$ with $\|Ry\|_{H_s}\le C\|y\|_{\ell_{s'}}$ for $y\in E$. This is (i),
with $N=((2s'-1)\max(p,q)+1)/2$, since $\|e_\gamma\|_{\ell_{s'}}=w_{s'}(\gamma)^{1/2}$.

For $x\in E$, (2.1) gives $\sum_\gamma|x_\gamma|\|Re_\gamma\|_{H_s}\le C\sum|x_\gamma|w_{s'}^{1/2}<\infty$ for every $s$. So
$\sum x_\gamma Re_\gamma$ converges absolutely in $\mathcal S$ to $Rx$, continuously in $x$; this is (ii). Note that $E$ is
exactly the set of rapidly decreasing sequences on $\Gamma$. Taking $x=Tf$ gives the formula.

(iii) By density of finite sequences, $R$ extends to a bounded operator $R_s:\ell_{s'}\to H_s$. For $f\in H_{s'}$, $Tf\in\ell_{s'}$,
and $Tf=\sum(Tf)_\gamma e_\gamma$ unconditionally in $\ell_{s'}$. So $R_sTf=\sum(Tf)_\gamma a_\gamma$ unconditionally in $H_s$.
Finally $R_sT=\mathrm{id}$ on $H_{s'}$: both sides are continuous $H_{s'}\to H_s$ and agree on the dense subspace $\mathcal S$. $\square$

## 5. Lemma 2.3 — VALID

The quotient seminorms of the increasing fundamental system $(\|\cdot\|_{\ell_s})$ form an increasing fundamental system on $E/X$.
By Lemma 2.1(b), $\operatorname{dist}_{\ell_s}(x,X)=\operatorname{dist}_{\ell_s}(x,X_s)=\|(I-P_s)x\|_{\ell_s}$, where $P_s$ is the
orthogonal projection of $\ell_s$ onto $X_s$. So $q_s$ is Hilbertian.

$q_s$ is a norm: if $q_s(Qx)=0$, then $x\in X_s\cap E=X$ by Lemma 2.1(c), so $Qx=0$.

Quotients and closed subspaces of nuclear spaces are nuclear. $X\cong\mathcal S\cong\mathfrak s$ has (Ω) by (S4). $\square$

## 6. Theorem 2.4 — correctly cited; hypotheses verified

- **Meise–Vogt, *Einführung in die Funktionalanalysis* (1992), 30.1 Splittingsatz.** I checked the wording via the published
  chapter abstract: "Seien E, F, G Fréchet-Hilberträume und $0\to F\xrightarrow{j}G\xrightarrow{q}E\to0$ eine kurze exakte Sequenz
  mit stetigen linearen Abbildungen. Hat E die Eigenschaft (DN) und F die Eigenschaft (Ω), so zerfällt die Sequenz, d.h. q
  besitzt eine stetige lineare Rechtsinverse und j besitzt eine stetige lineare Linksinverse."
- **Vogt, N_12, Theorem 3.4.** It is the same statement. Its §3 defines (DN) as
  $\exists p\,\forall k\,\exists K,C:\ \|\cdot\|_k^2\le C\|\cdot\|_p\|\cdot\|_K$, and (Ω) as
  $\forall p\,\exists q\,\forall Q\,\exists0<\vartheta<1,C:\ \|\cdot\|_q^*\le C\|\cdot\|_p^{*1-\vartheta}\|\cdot\|_Q^{*\vartheta}$. These
  are the definitions in the statements file. The preprint's introduction says the result was first proved by Vogt–Wagner under
  the assumption that one of the spaces is nuclear.

Hypotheses in our application:
- $F=X$ with the induced Hilbertian seminorms $\|\cdot\|_{\ell_s}|_X$; $G=E$; and $E/X$ with the $q_s$.
- All three are Fréchet–Hilbert, and all are nuclear.
- The sequence $0\to X\hookrightarrow E\xrightarrow{Q}E/X\to0$ is topologically exact, because $X$ is closed and carries the
  induced topology.
- $X$ has (Ω) by Lemma 2.3.

So (DN) of $E/X$ implies that $X$ is complemented. Both formulations apply.

## 7. Proposition 2.5, Corollary 2.6, Remark — VALID

**K-closedness, reverse inequality.** For $u=u_0+u_1$:
$K(\tau,Tu;\ell_{k_0},\ell_m)\le C_{k_0}^{1/2}\|u_0\|_{H_{k_0}}+\tau C_m^{1/2}\|u_1\|_{H_m}$. This is fine.

**Proof of 2.5.** Fix $k_0$. Given $k>k_0$, put $m:=2k-k_0$, so $w_k=(w_{k_0}w_m)^{1/2}$. Let $C$ be the $(k_0,m)$ K-closedness
constant. Let $x\in E$ with $Qx\ne0$, and set $\delta_0=q_{k_0}(Qx)>0$ and $\delta_1=q_m(Qx)>0$ (these are norms by Lemma 2.3).
Let $\epsilon>0$.

1. Pick $f_0,f_1\in\mathcal S$ with $\|x-Tf_0\|_{\ell_{k_0}}\le(1+\epsilon)\delta_0$ and $\|x-Tf_1\|_{\ell_m}\le(1+\epsilon)\delta_1$.
2. Put $u=f_0-f_1\in H_{k_0}$. Then $Tu=(x-Tf_1)-(x-Tf_0)$, so $K(\tau,Tu;\ell_{k_0},\ell_m)\le(1+\epsilon)(\delta_0+\tau\delta_1)$.
3. By K-closedness, $u=u_0+u_1$ with $\|u_0\|_{H_{k_0}}+\tau\|u_1\|_{H_m}\le C(1+\epsilon)^2(\delta_0+\tau\delta_1)$.
4. Put $g:=f_1+u_1=f_0-u_0\in H_m$. Then:
   - $x-Tg=(x-Tf_0)+Tu_0$, so $\|x-Tg\|_{\ell_{k_0}}\le c(\delta_0+\tau\delta_1)$;
   - $x-Tg=(x-Tf_1)-Tu_1$, so $\|x-Tg\|_{\ell_m}\le c(\delta_1+\tau^{-1}\delta_0)$;
   
   with $c=(1+\epsilon)^2(1+C\max(C_{k_0},C_m)^{1/2})$.
5. Choose $\tau=\delta_0/\delta_1$. Then (1.1) with $\vartheta=\frac12$ gives $\|x-Tg\|_{\ell_k}^2\le4c^2\delta_0\delta_1$.
6. $Tg\in X_m\subset X_k$, and $q_k(Qx)=\operatorname{dist}_{\ell_k}(x,X_k)$ by Lemma 2.1(b). Hence
   $$q_k^2\le4c^2\,q_{k_0}\,q_{2k-k_0}\qquad(k>k_0).$$
   For $k\le k_0$, $q_k^2\le q_{k_0}^2\le q_{k_0}q_m$ for any $m\ge k_0$.

This is (DN) with dominating norm $q_{k_0}$: one $k_0$, then for every $k$ one $m$ and one $C$. $\square$

**Quantifiers.** Exactly what is needed is used: one fixed $k_0$, and K-closedness for the pairs $(k_0,2k-k_0)$, $k>k_0$. The
K-closedness constant may depend on $m$, which matches "$\exists m,C$" in (DN). No uniformity in $m$ is needed.

**Corollary 2.6.** Combine: Proposition 2.5 gives (DN) of $E/X$, Theorem 2.4 (§6) gives complementedness, and Proposition 2.2
gives the formula.

**Remark (necessity).** If $X$ is complemented by $P$, then $E/X\cong\ker P$, a closed subspace of $E$. $E$ has (DN) by (1.1),
and (DN) passes to closed subspaces. This is correct.

## 8. Lemma 3.1 — VALID

Let $\ell=(1-\varepsilon)/(2t)$ and let $\mathcal I$ be the set of components of $\mathbb R\setminus\Gamma$ that meet
$(\upsilon-1,\upsilon+1)$. Every other component is disjoint from $(\upsilon-1,\upsilon+1)$, so $g=0$ a.e. on it. $\Gamma$ is
countable. Hence $\int|g|^2=\sum_{J\in\mathcal I}\int_J|g|^2$, where each $J=(\alpha_J,\beta_J)$ has $\alpha_J,\beta_J\in\Gamma$
and $\beta_J-\alpha_J\le\ell$.

Apply (F3) on each $J$ and sum. The $J$ are disjoint, and every $\gamma$ is an endpoint of at most two of them. Using
$\|g'\|_2^2=4\pi^2\int\xi^2|\hat g|^2$ and $(1+\varepsilon)(1-\varepsilon)^2\le1$:
$$t^2\|\hat g\|_2^2\le\int\xi^2|\hat g|^2+C_\varepsilon\,t\,S,\qquad S=\sum_\gamma|g(\gamma)|^2 .\tag{8.1}$$
Here $S$ is a finite sum, since $\Gamma$ is locally finite.

If $\int\Phi(\xi^2)|\hat g|^2=\infty$ there is nothing to prove. Otherwise rewrite (8.1) as
$\int_{|\xi|\le t}(t^2-\xi^2)|\hat g|^2\le\int_{|\xi|>t}(\xi^2-t^2)|\hat g|^2+C_\varepsilon tS$ and multiply by $\Phi'(t^2)\ge0$.
By convexity:
- $\Phi(t^2)-\Phi(\xi^2)\le\Phi'(t^2)(t^2-\xi^2)$ for $|\xi|\le t$;
- $\Phi'(t^2)(\xi^2-t^2)\le\Phi(\xi^2)-\Phi(t^2)$ for $|\xi|>t$.

All integrals are finite, so rearranging gives the claim. Only convexity, monotonicity and $C^1$ are used; $\Phi(0)=0$ is not
needed here. $\square$

---

## 9. Lemma A — VALID (with §1.2)

Assume $p\ge2\ge q$, $a=p-1\ge1$, $b=q-1=1/a\le1$, and $\theta\ge1$. Fix a real $F\in C_c^\infty(-1,1)$ with $\int F^2=1$ (the
"fixed bump"), and put $\kappa(K,\vartheta):=\int|\hat F(\eta)|^2(1+|\eta|/K)^{2\vartheta}d\eta$. By dominated convergence,
$\kappa(K,\vartheta)\downarrow1$ as $K\to\infty$.

### 9.1 Choice of the parameters (all independent of $\Phi$)
1. **Gap bound.** For $x\notin\Lambda$, let $I_\Lambda(x)$ be the component of $\mathbb R\setminus\Lambda$ containing $x$. Choose
   $\alpha'$ with $\limsup|\lambda_j|^a(\lambda_{j+1}-\lambda_j)<\alpha'<\alpha_\Lambda<\frac12$.
   - For $x>0$ in a gap $(\lambda_j,\lambda_{j+1})$ with $j$ large: $|x|\le\lambda_{j+1}$ and
     $\lambda_{j+1}/\lambda_j\le1+\alpha'\lambda_j^{-1-a}\to1$.
   - For $x<0$: $|x|\le|\lambda_j|$.

   Hence there is $X_\Lambda$ with $|I_\Lambda(x)|\le\alpha_\Lambda|x|^{-a}$ for $|x|\ge X_\Lambda$. Similarly
   $|I_M(\xi)|\le\alpha_M|\xi|^{-b}$ for $|\xi|\ge X_M$. Put $\alpha=\max(\alpha_\Lambda,\alpha_M)\in(0,\frac12)$ and
   $X_0=\max(X_\Lambda,X_M)$.
2. **Gain constants.** Put $\varepsilon=(1-2\alpha)/2$ and $\sigma=\big((1+2\alpha)/(4\alpha)\big)^{1/3}>1$, so that
   $2\alpha\sigma^3=1-\varepsilon$.
3. **The scale $K$.** Choose $K\ge2$ with:
   - (K1) $K-1\ge X_0$;
   - (K2) $(K/(K-1))^a\le\sigma$; then also $(K/(K-1))^b\le\sigma$;
   - (K3) $\kappa(K,a\theta)\le\sigma$; then also $\kappa(K,\theta)\le\sigma$.
4. **The added points.** $F_\Lambda=h\mathbb Z\cap[-2K-1,2K+1]$ with $h=(1-\varepsilon)/(2\sigma^2K^a)$, and
   $F_M=h'\mathbb Z\cap[-2K-1,2K+1]$ with $h'=(1-\varepsilon)/(2\sigma^2K^b)$.

**Comparison of $U$ (and of $V$).** For $|x-y|\le1$ we have $\sigma^{-1}U(y)\le U(x)\le\sigma U(y)$. If $|x|\le K$,
then $U(x)=K^a\le U(y)$. If $|x|>K$, then $U(y)\ge(|x|-1)^a\ge U(x)/\sigma$ by (K2). By symmetry, the same holds for $V$ with
exponent $b$.

**Gap property (G).** For every $\upsilon$, every component of $\mathbb R\setminus\Lambda'$ meeting $(\upsilon-1,\upsilon+1)$ is a
bounded interval of length $\le(1-\varepsilon)/(2\sigma^2U(\upsilon))$.
- If $|\upsilon|>K$: such a component contains a point $x$ with $|x|>K-1\ge X_0$, and is contained in $I_\Lambda(x)$. So its
  length is at most $\alpha(|\upsilon|-1)^{-a}\le\alpha\sigma|\upsilon|^{-a}=(1-\varepsilon)/(2\sigma^2U(\upsilon))$.
- If $|\upsilon|\le K$: it contains some $x\notin\Lambda'$ with $|x|<K+1$. With $j=\lfloor x/h\rfloor$, both $jh$ and $(j+1)h$
  lie in $[-2K-1,2K+1]$ (as $h<1$), so the component lies in $(jh,(j+1)h)$ and has length $\le h=(1-\varepsilon)/(2\sigma^2K^a)$.

The same holds for $M'$ with $V$.

### 9.2 The space side
Let $\Phi\in\mathfrak C_\theta$ and $f\in\mathcal H$. If $\Phi\equiv0$ there is nothing to prove. For $\upsilon\in\mathbb R$, put
$g_\upsilon=fF_\upsilon$ with $F_\upsilon=F(\cdot-\upsilon)$. Then $g_\upsilon\in\mathcal H$ and
$\operatorname{supp}g_\upsilon\subset[\upsilon-1,\upsilon+1]$. Apply Lemma 3.1 with $\Gamma=\Lambda'$ and $t=\sigma^2U(\upsilon)$,
which is allowed by (G). Integrate in $\upsilon$ (Tonelli).

**Left side.** For $|x-\upsilon|<1$, $\sigma^4U(\upsilon)^2\ge\sigma^2U(x)^2$, so by monotonicity and (P1)
$$\int\Phi(\sigma^4U(\upsilon)^2)F(x-\upsilon)^2d\upsilon\ \ge\ \sigma^2\,\Phi(U(x)^2).$$
The integrated left side is therefore $\ge\sigma^2A_\Phi(f)$.

**Sample term.** By (P3), $C_\varepsilon t\Phi'(t^2)\le C_\varepsilon\theta\sigma^{-2}\Phi(\sigma^4U(\upsilon)^2)/U(\upsilon)$. For
$|\upsilon-\lambda|<1$, monotonicity and (P2) give
$$\Phi(\sigma^4U(\upsilon)^2)\le\Phi(\sigma^6U(\lambda)^2)\le\sigma^{6\theta}\Phi(U(\lambda)^2),\qquad 1/U(\upsilon)\le\sigma/U(\lambda).$$
Since $\int F(\lambda-\upsilon)^2d\upsilon=1$, the integrated sample term is
$\le C_1\sum_{\Lambda'}|f(\lambda)|^2\Phi(U(\lambda)^2)/U(\lambda)$, with $C_1=C_\varepsilon\theta\sigma^{6\theta-1}$.

**Fourier term.** $\widehat{g_\upsilon}(\xi)=\int\hat f(\xi-\eta)\hat F(\eta)e^{-2\pi i\upsilon\eta}d\eta$, and
$\eta\mapsto\hat f(\xi-\eta)\hat F(\eta)$ lies in $L^1\cap L^2$, because $\hat f\in L^2\cap L^\infty$. By Plancherel in $\upsilon$,
$$\iint\Phi(\xi^2)|\widehat{g_\upsilon}(\xi)|^2d\xi\,d\upsilon=\iint|\hat f(\zeta)|^2|\hat F(\eta)|^2\Phi((\zeta+\eta)^2)\,d\zeta\,d\eta .$$
Put $r=\langle\zeta\rangle_K\ge\max(K,|\zeta|)$. By monotonicity and (P2),
$$\Phi((\zeta+\eta)^2)\le\Phi\big(r^2(1+|\eta|/r)^2\big)\le(1+|\eta|/K)^{2\theta}\,\Phi(r^2).\tag{9.1}$$
So the Fourier term is $\le\kappa(K,\theta)B_\Phi(f)\le\sigma B_\Phi(f)$. Altogether:
$$\sigma^2A_\Phi(f)\le\sigma B_\Phi(f)+C_1S_\Lambda,\qquad S_\Lambda=\sum_{\Lambda'}|f(\lambda)|^2\Phi(U(\lambda)^2)/U(\lambda).\tag{9.2}$$
No finiteness assumption was used in (9.2).

### 9.3 The frequency side, and the conclusion
Apply the same argument to $\hat f\in\mathcal H$, whose Fourier transform is $f(-\cdot)$. Use the sampling set $M'$, the
function $V$, and the convex function $\Psi(s)=\Phi(s^a)\in\mathfrak C_{a\theta}$ (P4); this is where $a\ge1$, i.e. $p\ge2$, is
used. Since $ab=1$:
- $\Psi(V(\xi)^2)=\Phi(\langle\xi\rangle_K^2)$;
- $\Psi(\langle y\rangle_K^2)=\Phi(U(y)^2)$.

Hence
$$\sigma^2B_\Phi(f)\le\sigma A_\Phi(f)+C_2S_M,\qquad S_M=\sum_{M'}|\hat f(\mu)|^2\Phi(\langle\mu\rangle_K^2)/V(\mu),\quad C_2=C_\varepsilon a\theta\sigma^{6a\theta-1}.\tag{9.3}$$
If $A_\Phi,B_\Phi<\infty$, add (9.2) and (9.3) and subtract:
$$A_\Phi(f)+B_\Phi(f)\le C_A(S_\Lambda+S_M),\qquad C_A=\frac{C_\varepsilon\,a\theta\,\sigma^{6a\theta-1}}{\sigma(\sigma-1)}.$$
The quantities $K$, $F_\Lambda$, $F_M$ and $C_A$ depend only on $\alpha$, $X_0$ (that is, on $(\Lambda,M)$), $p$, $\theta$ and $F$.
They do not depend on $\Phi$. Separation was not used. $\square$

### 9.4 Uniformity, and where KNS §6.1 cannot be copied verbatim
In KNS §6.1 the weight enters in three places.

1. **The shift comparison** (KNS Claim 2): $\Phi_T(\sigma^2U(\upsilon)^2)\ge(1-\varepsilon_1)\Phi_T(\sigma^2U(x)^2)$. Here it is
   replaced by monotonicity plus $U(\upsilon)\ge U(x)/\sigma$. This is homogeneous of degree 1 in $\Phi$.
2. **The sample coefficient.** KNS bound $\Phi_T'$ by the pure power. Here it is bounded through (P2)–(P3). This is homogeneous.
3. **The Fourier convolution** (KNS Claim 3, `claim:auxPhi`): $\Phi_T(|\xi+\eta|^2)\le(1+\delta)\Phi_T(\xi^2)+C_\delta|\eta|^{2\theta}$.
   This gives $\int|\hat F|^2\Phi_T(|\xi+\eta|^2)\le(1+\delta)\Phi_T(\xi^2)+C'_\delta$. The *additive* constant $C_\delta'$ is then
   absorbed by "$K$ big enough", which needs $\Phi(K^2)\ge C'_\delta/\delta$. That is a lower bound on the *size* of the weight. For
   the K-weights $\Phi_\tau$ of Lemma 5.1, $\Phi_\tau(K^2)\le\frac{\theta_1}{\theta_0}\tau^2K^{2\theta_1}\to0$ as $\tau\to0$. So
   $K$, the added sets and the constants would have to depend on $\tau$, and the argument would not be uniform.

   The replacement (9.1) is multiplicative, $\int|\hat F|^2\Phi((\zeta+\eta)^2)\le\kappa(K,\theta)\Phi(\langle\zeta\rangle_K^2)$.
   It holds because $\Phi$ is evaluated at $r=\langle\zeta\rangle_K\ge K$, where the relative perturbation $|\eta|/r\le|\eta|/K$
   is small, and the growth bound (P2) is scale-free.

There is no compactness step and no removal of points in Lemma A: the added points stay in $\Lambda'$ and $M'$. The only
non-explicit constant in the whole K-closedness proof is $c_{k_0}$ of (F1) at the single level $k_0$ (§12, Step 4).

*For the coordinator's comparison with the written proof:* check that its §3 uses a homogeneous bound like (9.1), not KNS
Claim 3 verbatim.

### 9.5 On the definition of $\mathfrak C_\theta$
The hypothesis $\Phi(0)=0$, more precisely (P1), is essential: it is the gain $\sigma^2$. Without it, Lemma A would
include $\Phi\equiv1$. That would be a lower frame bound $\|f\|_2^2+\|\hat f\|_2^2\lesssim$ (samples with weights
$U^{-1},V^{-1}$) at a level below $s_0$, and this argument does not give it. Lemma 5.1 is consistent with §1.2.

### 9.6 Corollary: added-point lower bound and regularity, independently of KNS §6.1
Let $f\in\mathcal H$, $s\ge s_0$, $\theta=qs$, and suppose $\sum_\Lambda w_s|f|^2+\sum_Mw_s|\hat f|^2<\infty$. Take
$\Phi_T(t)=t^\theta$ for $t\le T$, extended linearly with slope $\theta T^{\theta-1}$ for $t>T$. Then $\Phi_T\in\mathfrak C_\theta$.

$B_{\Phi_T}(f)\le C_T\int(1+\xi^2)|\hat f|^2<\infty$, and (9.2) gives $A_{\Phi_T}(f)<\infty$. The weights satisfy
$\Phi_T(U^2)/U\le U^{2\theta-1}\le K^{e}w_s$, where $e=(2s-1)p+1$. The added points contribute finitely, by (F2). Lemma A then
bounds $A_{\Phi_T}+B_{\Phi_T}$ uniformly in $T$. Letting $T\to\infty$ (monotone convergence) gives $f\in H_s$, together with the
lower bound with added points.

---

## 10. Lemma B — VALID

Let $\delta=m-k_0$, and let $\chi\in C_c^\infty$ satisfy $0\le\chi\le1$, $\chi=1$ on $[-1,1]$ and $\operatorname{supp}\chi\subset[-2,2]$.
Put $D_\chi=\int\langle z\rangle^{\max(p,q)m}(|\hat\chi(z)|+|\check\chi(z)|)dz$.

**Large $\tau$.** Put $\tau_0=2^{-\max(p,q)\delta/2}$. For $\tau\ge\tau_0$: $\tilde W_\tau\ge\tau_0^2W_0$ and
$\tilde V_\tau\ge\tau_0^2V_0$, because $W_1\ge W_0$ and $V_1\ge V_0$. So $K\le\|u\|_{(0)}\le\tau_0^{-1}N_\tau(u)$.

**Small $\tau$: $0<\tau<\tau_0$.** Define $R,\rho$ by $\langle R\rangle^{2p\delta}=\tau^{-2}=\langle\rho\rangle^{2q\delta}$. Then
$\langle R\rangle^2,\langle\rho\rangle^2\ge2$, so $R,\rho\ge1$. The following hold.
- (B1) $\tilde W_\tau=\tau^2W_1$ on $|x|\le R$ and $\tilde W_\tau=W_0$ on $|x|\ge R$, because $\tau^2W_1/W_0=\tau^2\langle x\rangle^{2p\delta}$
  increases in $|x|$. The same holds for $\tilde V_\tau$ with $\rho$.
- (B2) **Phase-space balance:** $W_0(R)=\langle R\rangle^{2pk_0}=\tau^{-2k_0/\delta}=\langle\rho\rangle^{2qk_0}=V_0(\rho)$.
- (B3) $\tau^2W_1\le4^{p\delta}\tilde W_\tau$ on $|x|\le2R$, and $\tau^2V_1\le4^{q\delta}\tilde V_\tau$ on $|\xi|\le2\rho$.
  This uses $\langle2R\rangle^2\le4\langle R\rangle^2$.
- (B4) $\tilde W_\tau\ge\tau^2$, since $\tau<1$.

**Decomposition.** Let $P_\rho u=\mathcal F^{-1}(\chi(\cdot/\rho)\hat u)=\phi_\rho*u$ with $\phi_\rho=\rho\check\chi(\rho\cdot)$.
Put $u_1=\chi(\cdot/R)\,P_\rho u$ and $u_0=u-u_1$. Write $\chi_R=\chi(\cdot/R)$, $\chi_\rho=\chi(\cdot/\rho)$ and
$\psi_R=\mathcal F\chi_R=R\hat\chi(R\cdot)$. By (T2), with $\|\langle\cdot\rangle^r\phi_\rho\|_1,\|\langle\cdot\rangle^r\psi_R\|_1\le D_\chi$
(as $\rho,R\ge1$),
$$\textstyle\int\tilde W_\tau|P_\rho u|^2\le2^{pm}D_\chi^2\int\tilde W_\tau|u|^2 .\tag{10.1}$$

(i) Space side of $u_1$: $\tau^2\int W_1|u_1|^2\le4^{p\delta}\int\tilde W_\tau|P_\rho u|^2\le4^{p\delta}2^{pm}D_\chi^2\int\tilde W_\tau|u|^2$,
by (B3) and (10.1).

(ii) Frequency side of $u_1$: $\hat u_1=\psi_R*(\chi_\rho\hat u)$. The weight $\tau^2V_1$ satisfies (T2) with $A=2^{qm}$, and
$\chi_\rho\hat u$ is supported in $|\eta|\le2\rho$, where (B3) applies. Hence
$\tau^2\int V_1|\hat u_1|^2\le2^{qm}D_\chi^2\,4^{q\delta}\int\tilde V_\tau|\hat u|^2$.

(iii) Space side of $u_0$: $u_0=(1-\chi_R)u+\chi_R(u-P_\rho u)$. The first piece gives
$\int_{|x|\ge R}W_0|u|^2=\int_{|x|\ge R}\tilde W_\tau|u|^2$. For the second, by (B2) and (B1):
$$\int\chi_R^2W_0|u-P_\rho u|^2\le W_0(2R)\int_{|\xi|\ge\rho}|\hat u|^2\le\frac{4^{pk_0}W_0(R)}{V_0(\rho)}\int_{|\xi|\ge\rho}V_0|\hat u|^2=4^{pk_0}\int_{|\xi|\ge\rho}\tilde V_\tau|\hat u|^2 .$$

(iv) Frequency side of $u_0$: $u_0=(u-P_\rho u)+(1-\chi_R)P_\rho u$, so $\hat u_0=(1-\chi_\rho)\hat u+h$ with
$h=\mathcal F((1-\chi_R)P_\rho u)$. The first piece is $\le\int_{|\xi|\ge\rho}\tilde V_\tau|\hat u|^2$. For $h$, split:
- On $|\xi|\le4\rho$, by Plancherel, (B2), (B1) and (10.1):
  $$\int_{|\xi|\le4\rho}V_0|h|^2\le V_0(4\rho)\int_{|x|\ge R}|P_\rho u|^2\le\frac{16^{qk_0}V_0(\rho)}{W_0(R)}\int_{|x|\ge R}W_0|P_\rho u|^2\le16^{qk_0}2^{pm}D_\chi^2\int\tilde W_\tau|u|^2 .$$
- On $|\xi|>4\rho$, $\chi_\rho\hat u$ vanishes, so $h=-\psi_R*(\chi_\rho\hat u)$, and $|\xi-\eta|\ge|\xi|/2$ on the support. With
  $|\hat\chi(z)|\le c_N\langle z\rangle^{-N}$, Cauchy–Schwarz on $|\eta|\le2\rho$, and $\|u\|_2^2\le\tau^{-2}\int\tilde W_\tau|u|^2$ (B4):
  $$\int_{|\xi|>4\rho}V_0|h|^2\le c_N^2R^{2}(R/2)^{-2N}\,4\rho\,\tau^{-2}\int_{|\xi|>4\rho}\langle\xi\rangle^{2qk_0}|\xi|^{-2N}d\xi\cdot\int\tilde W_\tau|u|^2 .$$
  Since $\tau^{-2}=\langle R\rangle^{2p\delta}\le(2R^2)^{p\delta}$ and $\langle\xi\rangle^2\le2\xi^2$ for $|\xi|\ge1$, the prefactor is
  $\le C\,R^{2-2N+2p\delta}\rho^{2+2qk_0-2N}$. This is $\le C$ for $N=\lceil p\delta+qk_0\rceil+2$, because $R,\rho\ge1$.

Collecting: $\|u_0\|_{(0)}^2+\tau^2\|u_1\|_{(1)}^2\le C_B'^2N_\tau(u)^2$, so $K(\tau,u)\le\sqrt2C_B'N_\tau(u)$. Also $u_1\in H_m$
by (i) and (ii). $C_B$ depends only on $p,q,k_0,m$ and $\chi$. $\square$

**Simultaneous control of the tails.** The cutoff $u_1$ is localized near the box $[-2R,2R]\times[-2\rho,2\rho]$, on which the
K-weights equal the upper weights $\tau^2W_1$, $\tau^2V_1$ up to constants (B3). The error $u_0$ lives where the K-weights equal the
lower weights. The two cross terms are exchanged between $x$ and $\xi$ through (B2): the space-side error is a frequency tail
(iii), and the frequency-side error is a space tail (iv). The far tail of $\hat h$ costs a power of $\tau^{-1}$, which is
polynomial in $R$ and is beaten by the Schwartz decay of $\hat\chi$. The reverse inequality $N_\tau\le\sqrt2K$ is (T1) applied
to the functions.

## 11. Lemma 5.1 — VALID

- On $[0,1]$: $\psi'=\theta_1s^{\theta_1-1}$ and $\psi''\ge0$ (as $\theta_1>1$).
- On $[1,\infty)$: $\psi'=\theta_1s^{\theta_0-1}$ and $\psi''=\theta_1(\theta_0-1)s^{\theta_0-2}\ge0$ (as $\theta_0\ge1$).
- So $\psi\in C^1$ with $\psi'(1)=\theta_1$, and it is convex, non-decreasing, with $\psi(0)=0$.
- Growth: on $[0,1]$, $s\psi'/\psi=\theta_1$. On $[1,\infty)$, $s\psi'\le\theta_1\psi$ is equivalent to
  $(s^{\theta_0}-1)(1-\theta_1/\theta_0)\le0$, which holds.
- Comparison: $\psi=\phi$ on $[0,1]$. On $[1,\infty)$, $\psi-s^{\theta_0}=(\frac{\theta_1}{\theta_0}-1)(s^{\theta_0}-1)\ge0$, and
  $\psi\le\frac{\theta_1}{\theta_0}s^{\theta_0}$.
- Scaling: $\Phi_\tau\in\mathfrak C_{\theta_1}$ by (P5). Moreover $t_*^{\theta_0}\phi(t/t_*)=\min(t^{\theta_0},t_*^{\theta_0-\theta_1}t^{\theta_1})$,
  and $t_*^{\theta_0-\theta_1}=\tau^2$. $\square$

## 12. Theorem 5.2 — VALID

**Reduction.** By R2 (§2), K-closedness for $(\Lambda,M)$ is equivalent to K-closedness for $(M,-\Lambda)$. So assume
$p\ge2\ge q$; then $s_0=1/q$.

**Setup.** Put $\theta_0=qk_0\ge1$ and $\theta_1=qm>\theta_0$. Apply Lemma A with $\theta=\theta_1$, obtaining $K$, $F_\Lambda$,
$F_M$, $C_A$, and let $\Phi_\tau$ be as in Lemma 5.1. Recall $aq=p$. Let $u\in H_{k_0}\subset\mathcal H$ and $\tau>0$, and put
$\tilde w_\tau=\min(w_{k_0},\tau^2w_m)$ on $\Gamma$.

**Step 1 (weights).** $\langle x\rangle^2\le2\max(K,|x|)^2$ and $U(x)^{2\theta_j}=\max(K,|x|)^{2p\cdot(k_0\text{ or }m)}$. So
$\tilde W_\tau\le2^{pm}\min(U^{2\theta_0},\tau^2U^{2\theta_1})\le2^{pm}\Phi_\tau(U^2)$, and likewise
$\tilde V_\tau\le2^{qm}\Phi_\tau(\langle\xi\rangle_K^2)$. Hence $N_\tau(u)^2\le2^{pm}(A_{\Phi_\tau}(u)+B_{\Phi_\tau}(u))$.

Both quantities are finite: $A_{\Phi_\tau}(u)\le\frac{\theta_1}{\theta_0}K^{2pk_0}\int\langle x\rangle^{2pk_0}|u|^2<\infty$, and
similarly for $B$.

**Step 2 (Lemma A).** $A+B\le C_A(S_{\Lambda'}+S_{M'})$.

**Step 3 (sample weights on $\Gamma$).** $\Phi_\tau(U(\lambda)^2)/U(\lambda)\le\frac{\theta_1}{\theta_0}\min(U^{2\theta_0-1},\tau^2U^{2\theta_1-1})$,
and $U(\lambda)^{2\theta-1}=\max(K,|\lambda|)^{(2k-1)p+1}$. The exponent is $\ge p-1>0$ for $k\ge1/q$. With
$\max(K,|\lambda|)\le K(1+|\lambda|)$ this is $\le\frac{\theta_1}{\theta_0}K^{(2m-1)p+1}\tilde w_\tau(\lambda)$. For $\mu$ the exponent
is $(2k-1)q+1\ge3-q\ge1$, and the same bound holds. Only the non-negativity of these exponents is used, in
$\max(K,|\gamma|)^e\le K^e(1+|\gamma|)^e$.

**Step 4 (removing the added points, uniformly in $\tau$).** Let $\gamma\in(F_\Lambda\setminus\Lambda)\cup(F_M\setminus M)$; then
$|\gamma|\le2K+1$, and its weight is $\le\frac{\theta_1}{\theta_0}\min(1,\tau^2)(2K+1)^{(2m-1)p+1}$. By (F2) and the lower frame
bound of (F1) at the single level $k_0$:
$$|u(\gamma)|^2,|\hat u(\gamma)|^2\le2\pi\|u\|_{H_{k_0}}^2\le2\pi c_{k_0}^{-1}\|Tu\|_{\ell_{k_0}}^2 .$$
The key pointwise inequality is
$$\min(1,\tau^2)\,w_{k_0}\le\min(w_{k_0},\tau^2w_m)=\tilde w_\tau .$$
For $\tau\ge1$ use $w_m\ge w_{k_0}$; for $\tau<1$ use $\tau^2w_{k_0}\le w_{k_0}$ and $\tau^2w_{k_0}\le\tau^2w_m$. Hence
$\min(1,\tau^2)\|Tu\|_{\ell_{k_0}}^2\le\sum_\Gamma\tilde w_\tau|(Tu)_\gamma|^2$. So the added-point terms are at most
$C_4\sum_\Gamma\tilde w_\tau|Tu|^2$, with $C_4=\#(F_\Lambda\cup F_M)\frac{\theta_1}{\theta_0}(2K+1)^{(2m-1)p+1}2\pi c_{k_0}^{-1}$.
This is independent of $\tau$.

**Step 5 (assembly).** By (T1), $\sum_\Gamma\tilde w_\tau|Tu|^2\le2K(\tau,Tu;\ell_{k_0},\ell_m)^2$. With Lemma B and the
equivalence $\|\cdot\|_{(j)}\asymp\|\cdot\|_{H}$ (via $1+|x|^{2r}\le2\langle x\rangle^{2r}\le2^{r+1}(1+|x|^{2r})$):
$$K(\tau,u;H_{k_0},H_m)\le C\,C_BN_\tau(u)\le C'\big[(\tfrac{\theta_1}{\theta_0}K^{(2m-1)p+1}+C_4)\,C_A\,2^{pm}\cdot2\big]^{1/2}K(\tau,Tu;\ell_{k_0},\ell_m).$$
The constant does not depend on $\tau$ or $u$. $\square$

## 13. Main Theorem — VALID (reconstructed)

The chain is:
1. R1 (KNS Claim 1) reduces to separated pairs.
2. Theorem 5.2 gives $(s_0,m)$-K-closedness for every $m>s_0$; R2 is applied inside it if $p<2$.
3. Proposition 2.5 gives (DN) of $E/X$.
4. Lemma 2.3 gives (Ω) of $X$ and the Fréchet–Hilbert and nuclear structure.
5. Theorem 2.4 shows the sequence splits.
6. Proposition 2.2 gives the formula, (i), (ii) and (iii); zeros are inserted for the nodes removed in step 1.

**Cited results this rests on** (hypotheses checked):
- KNS Theorem 2, including its regularity clause. Its lower bound rests on KNS Theorem 1-UP (uniqueness), via Duffin–Schaeffer.
  Only its use at the single level $k_0$ and the upper bound are not re-proved here.
- KNS Claim 1.
- The splitting theorem (Meise–Vogt 30.1 / Vogt N_12 Thm 3.4 / Vogt–Wagner 1980).
- $\mathcal S\cong\mathfrak s$ and (Ω) of $\mathfrak s$.
- The Grothendieck–Pietsch criterion.

The proof is non-constructive, because the splitting theorem gives no formula for the projection.

## 14. Why level-wise frame bounds are not enough, and what is used beyond them

**The example.** [CR] (their `main.tex`, lines 1617–1657) take $G:f\mapsto(\hat f(n))_{n\in\mathbb Z}$ on
$\mathcal D([0,2\pi])$. It satisfies two-sided frame bounds on $H^s_0([0,2\pi])$ for every $s$, and $G(\mathcal D)\cong\mathfrak s$,
which has (DN) and (Ω). Yet the sequence $0\to\mathcal D\to\mathfrak s\to\mathbb C^{\mathbb N}\to0$ (Borel map) does not split,
because $\omega=\mathbb C^{\mathbb N}$ has no continuous norm. In the language of §§3–7:
- the $\ell_s$-closure of $X$ is $X_s=G(H^s_0)$, and $X_s\cap\ell_{s'}\supsetneq X_{s'}$ (jets at $0$ of order between $s$ and $s'$);
- so the $q_s$ are not norms (Lemma 2.1(c) and Lemma 2.3 fail), and (DN) fails;
- K-closedness fails too. Take a smooth periodic $u\in H^{k_0}_0$ with $u^{(k_0)}(0)\ne0$. Then
  $K(\tau,Gu;\ell_{k_0},\ell_m)\le\tau\|Gu\|_{\ell_m}=O(\tau)$, while $K(\tau,u;H^{k_0}_0,H^m_0)/\tau\to\infty$, since $u\notin H^m_0$.

Notably, in that example the sequence-side analogue of Lemma A holds trivially (Parseval). What fails is the analogue of
**Lemma B**: the K-functional of the function couple $(H^{k_0}_0,H^m_0)$ is not the min-weight norm of the Fourier coefficients,
because of the boundary conditions.

**What the present proof uses beyond the level-wise bounds.**
1. **The regularity clause of (F1).** The level-$s$ lower bound holds for *all* $f$ in the big space $\mathcal H$, with both sides
   possibly infinite. This gives $X_s\cap\ell_{s'}=X_{s'}$, so the $q_s$ are norms.
2. **Lemma A.** Lower frame bounds hold for the non-power weights $\min(w_{k_0},\tau^2w_m)$, uniformly in $\tau$. This is a property
   of the KNS mechanism (local Poincaré–Wirtinger plus convexity, with constants that see only the growth exponent), not a
   consequence of the bounds at the power weights.
3. **Lemma B.** The function scale $H_s$, being defined by weights on $f$ and $\hat f$ over all of $\mathbb R$, is an exact
   "weighted-$L^2$-like" interpolation couple. Its K-functional is the min-weight norm, by the phase-space box cutoff.

Items 2 and 3 together are K-closedness, a quantitative two-level statement. It implies item 1, by the Gagliardo argument:
$K(\tau,u)\le C\tau$ for all $\tau$ implies $u\in H_m$, by reflexivity. Through Proposition 2.5 it is exactly what (DN) of
$E/X$ needs.

## 15. Numerical sanity check [numerical] (evidence only)

This section is not part of any proof. A minimum over a finite-dimensional subspace is only an *upper* bound for the infimum
over $H_{k_0}$, so the computation could have refuted Theorem 5.2 (by tending to $0$), but it cannot confirm it.

**What is computed.** Scratch script `/tmp/l2num/kclosed_check.py` (at most 2 threads).
- Parameters: $p=q=2$, so $s_0=\frac12$; $k_0=\frac12$ and $m\in\{1,\frac32,2\}$.
- Nodes: $\Lambda=M=\{\operatorname{sign}(j)\sqrt{a|j|}\}_{j\in\mathbb Z}$. This is the KNS example ([KNS] lines 307–320): it is
  separated, supercritical for $a<1$ and subcritical for $a>1$; $a=1$ is the Radchenko–Viazovska pair.
- Subspace: $V_N=\operatorname{span}\{h_0,\dots,h_{N-1}\}$, the Hermite functions, with $\hat h_n=(-i)^nh_n$.
- Quantity:
  $$\lambda(\tau,N)=\min_{0\ne u\in V_N}\frac{\sum_\Gamma\tilde w_\tau|(Tu)_\gamma|^2}{N_\tau(u)^2},\qquad \tilde w_\tau=\min(w_{k_0},\tau^2w_m).$$
  Steps 1–4 of §12 prove exactly $N_\tau(u)^2\le C\sum_\Gamma\tilde w_\tau|Tu|^2$ with $C$ independent of $\tau$. So the
  reconstruction predicts $\inf_{\tau,N}\lambda(\tau,N)>0$ for supercritical pairs.
- Method: a generalized Hermitian eigenvalue problem. Integrals use the trapezoid rule with step $2\cdot10^{-3}$ on
  $|x|\le\sqrt{(2N+1)/(2\pi)}+6$; $\tau$ runs over 26 log-spaced values in $[10^{-4},10]$.

**Results.** Each entry is $\min_\tau\lambda(\tau,N)$. In every supercritical case this minimum is attained at $\tau\ge1$, that is,
at the pure level-$k_0$ weight.

| pair | $N=25$ | $50$ | $100$ | $200$ | $300$ | $400$ | value at $\tau=10^{-4}$ (level $m$) |
|---|---|---|---|---|---|---|---|
| $a=0.6$, $m=1$ | 0.611 | 0.527 | 0.508 | 0.472 | 0.459 | 0.446 | 1.16 |
| $a=0.6$, $m=\frac32$ | 0.611 | 0.527 | 0.508 | 0.472 | | | 1.57 |
| $a=0.9$, $m=1$ | 0.0352 | 0.0298 | 0.0252 | 0.0223 | | | 0.125–0.142 |
| $a=0.9$, $m=2$ | 0.0352 | 0.0298 | 0.0252 | 0.0223 | | | 0.90 |
| $a=0.95$, $m=1$ | 5.3e-3 | 4.4e-3 | 3.8e-3 | 3.2e-3 | 3.0e-3 | 2.8e-3 | 0.024–0.029 |
| $a=1.05$, $m=1$ (subcritical) | 1.1e-5 | 2.2e-10 | $\le10^{-14}$ | $\le10^{-14}$ | | | |
| $a=1.2$, $m=1$ (subcritical) | 4.5e-9 | $\le10^{-14}$ | $\le10^{-14}$ | $\le10^{-14}$ | | | |
| $a=1.3$ and $a=2$ (subcritical) | $\le5\cdot10^{-11}$ | $\le10^{-14}$ | $\le10^{-14}$ | $\le10^{-14}$ | | | |

The rows for $a\in\{0.6,0.9,1.3,2\}$ with $N\le200$ use the full 26-point $\tau$ grid. The rows for $a\in\{0.95,1.05,1.2\}$ use
$\tau\in\{10^{-3},0.1,0.3,0.6,1,10\}$, so their last column is the value at $\tau=10^{-3}$. The columns $N=300,400$ use
$\tau\in\{0.1,0.3,0.6,1\}$. "$\le10^{-14}$" means machine zero; some computed values there are slightly negative.

**Observations.**
1. **No dip at mixed weights.** For every supercritical pair and every $N$, mixing the two weights never gave a smaller ratio
   than the pure level-$k_0$ weight. For example, at $a=0.6$, $m=1$, $N=200$ the profile is: 1.157 for $\tau\le0.1$, then 1.141
   ($\tau=0.25$), 1.080 ($0.4$), 0.855 ($0.63$), and 0.472 for $\tau\ge1$. It decreases monotonically from the level-$m$ value to
   the level-$k_0$ value. This is more than Theorem 5.2 needs, which is only a uniform positive lower bound.
2. **The test detects failure.** The transition at the critical density is sharp. At $a=0.95$ the minimum stays near
   $3\cdot10^{-3}$, while at $a=1.05$ it collapses to machine zero by $N=100$. This matches non-uniqueness for subcritical pairs.
3. **Slow decrease in $N$.** In the supercritical cases the minimum decreases slowly as $N$ grows; at $a=0.6$ it is 0.472, 0.459
   and 0.446 for $N=200,300,400$. The minimizer stays concentrated near the phase-space origin: its weighted root-mean-square
   $|x|$ and $|\xi|$ are 0.8, 1.0 and 1.3 at $N=100,200,400$. This is consistent with convergence from above to the positive
   level-$k_0$ constant of KNS Theorem 2, which covers the endpoint $s=s_0$ (its hypothesis is $s\min(p,q)\ge1$). Finite-$N$
   numerics cannot determine that limit.

**Limitation.** For $m=1$ the two weights cross at $\langle x\rangle=1/\tau$. For $N\le400$ the effective support is
$|x|,|\xi|\lesssim11$, so mixed weights are genuinely probed only for $\tau\in[0.1,1]$. For $m=2$ the crossing is at
$\langle x\rangle=\tau^{-1/3}$, and the probed window widens to about $[10^{-3},1]$. Outside these windows, $\lambda(\tau,N)$ is
just the level-$m$ or level-$k_0$ ratio.
