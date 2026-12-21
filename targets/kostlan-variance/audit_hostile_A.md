# kostlan-variance (N094) — Hostile audit A of `constructor_A.md`

Curated by Paata Ivanisvili. Role: hostile auditor (audit A), with literature duty.

**Version audited.** `constructor_A.md`, md5 `6030a210a2fc1d6287619b785a89778a`, 682 lines, commit `1baf3ef4`, together with
`code_A/` (md5: `two_point.py` cf90b287…, `time_integral.py` e965b05e…, `mc_kostlan_s2.py` d38c3fd7…). Templates consulted:
`targets/nodal-variance/constructor_A.md`, `targets/nodal-variance/audit_hostile.md`, `paper/nodal-variance/main.tex`.
`blind_reconstruction_A.md` was not opened. My own code and its outputs are in `code_hostile_A/`.

Status of this file: **final**. Section numbers "§x" refer to `constructor_A.md`; "N096" refers to `targets/nodal-variance/`.

---

## 0. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 1** ($\operatorname{Var}N(f_n)\le C_mn^{m/2}$, all $m\ge2$, $n\ge1$, $C_m$ effective) | **VALID WITH FIXES.** The proof is correct as written. The fixes (1 and 3 below) correct the account of prior work and the credit, not the mathematics. |
| **Corollary 2** (nodal domains) | **VALID** |
| **Theorem B** (pivotal identity for Kostlan, all $m\ge2$, $n\ge3$) | **VALID** |
| Lemma 3.5′ (jump $\lvert J\rvert\le2$, all $m$, all Morse indices) | VALID |
| Lemma 3.4′ ($H^{D-1}(\Delta_{sing})=0$) | VALID. A shorter proof is available because the exceptional set $Z_n$ is empty (Fix 2). |
| Prop. 5.2, Lemmas 5.1, 5.3′, 5.4′, Remark 5.5 | VALID |
| Lemmas 6.1–6.4 (Kostlan two-point non-degeneracy) | VALID: hand check, plus an independent 40-digit check for 40 values of $n$ from 3 to $10^6$ and the Bargmann–Fock limit ($m=2,3$) |
| §7 (final integration), small $n$, effectiveness of $C_m$ | VALID |
| Numerics (`code_A/`) | Reproduced exactly. An independent Monte Carlo (different sampler, different counter) agrees within error. |
| Novelty of the $n^{m/2}$ bound | NEW AS FAR AS WE CAN TELL (my own searches agree). However, the statement "before this, only the trivial bound $n^{2m}$ was available" is **wrong**: bounds of order $n^m$ up to logarithms follow from published results (Fix 1). |

**Summary.** I found no mathematical error. I re-derived every step of §§2–8 by hand and re-ran the constructor's deterministic
numerics, which gave identical output. Independent code confirms every numerical input of the proof: the monomial basis with random frames,
40-digit arithmetic, and a different Monte Carlo.

The fixes concern two points:
- **Prior work.** The prior-bound statement in §1 and §11 overlooks the bound $O((n\log n)^m)$ that follows from Diatta–Lerario's
  low-degree approximation theorem. Combined with Nazarov–Sodin's law of large numbers this improves to $o(n^m(\log n)^{m/2})$.
- **Credit.** The new near-diagonal time-integral bound (Lemma 5.4′ with Lemmas 6.2–6.3) is the spherical counterpart of the
  near-diagonal estimates of Beliaev–McAuley–Muirhead [BMM25, Lemmas 6–7 and Prop. 2], which work in every dimension.

A side finding gives an optional simplification (Fix 2): for Kostlan, full two-point non-degeneracy holds for every $n\ge3$, since two
double points impose independent conditions on forms of degree $\ge3$. This shortens Lemma 3.4′ and Lemma 6.4(a).

---

## Fixes (all minor and fully specified)

1. **Prior bound (required).** Make the following changes:
   - §1, lines 58–60: replace "Before this, only the trivial bound … was available (…)" by the paragraph below.
   - §11, line 577: replace "(or any $O(n^a)$ with $a<2m$)" by "(or any $O(n^a)$ with $a<m$)", and add the paragraph below.
   - The "Novelty" line of `AUDIT.md` ("before, only the trivial bound $n^{2m}$ was known"): same replacement.
   - Add to §13: [DL22] D. N. Diatta, A. Lerario, *Low-degree approximation of random polynomials*, Found. Comput. Math. 22 (2022),
     no. 1, 77–97; arXiv:1812.10137.

   Paragraph:
   > No variance bound for the number of components of Kostlan zero sets is stated in the literature. Bounds of order $n^m$ up to
   > logarithms follow from published results. By the low-degree approximation theorem of Diatta–Lerario [DL22, Prop. "polycon" and the
   > theorem after it], for every $a>0$, with probability $1-O(n^{-a})$ the pair $(\mathbb S^m,Z(f_n))$ is diffeomorphic to
   > $(\mathbb S^m,Z(q))$ with $\deg q\le\sqrt{bn\log n}$. Since $b(Z(q))\le c(\deg q)^m$ (Milnor; stated in [DL22, proof of the
   > rich-topology theorem]), this gives $\operatorname{Var}N\le\mathbb EN^2=O((n\log n)^m)$. Together with the law of large numbers
   > [NS16, Thm 3] it gives $o(n^m(\log n)^{m/2})$. Theorem 1 improves these bounds to the volume order $n^{m/2}\asymp\mathbb EN$.
2. **$Z_n=\emptyset$ (optional simplification).** After Lemma 6.4 add: "In fact $s_n>0$ on $(0,\pi\sqrt n)$ for every $n\ge3$. For $q\ne\pm p$
   the $2m+2$ functionals $(f(p),\nabla_Tf(p),f(q),\nabla_Tf(q))$ are linearly independent on forms of degree $n\ge3$." The proof is in
   §2.3 below. With this, the stratum $\Sigma_{\rho_0}$, $\rho_0\in Z_n$, of Lemma 3.4′ is empty, and Lemma 6.4(a) follows from
   $\sigma_2\ge\sigma_1>0$. The written argument is correct without this change.
3. **Credit (required).** Add the following sentence in three places: the row "Lemma 5.4′" of the table "What is transplanted and what is
   new", §8.2, and the paragraph "Expected objection" of §11:
   > Lemma 5.4′, together with Lemmas 6.2–6.3, is the spherical counterpart of the near-diagonal estimate of [BMM25] (arXiv numbering).
   > There, Lemma 6 gives $\det\operatorname{Cov}(f(0),f^t(x),\nabla f(0),\nabla f^t(x))\ge c\max\{(1-t)^{1/2},|x|\}^{2d}(1-t)$ for
   > $|x|\le1$ (interior strata, $d'=d$). Lemma 7 bounds the conditional Hessian moments, the analogue of Lemma 5.3′. Proposition 2
   > integrates the resulting intensity in $t$ and $x$ in every dimension $d$. Here
   > $\det\Sigma_t\ge\varepsilon^2(\varepsilon^2+\sigma_2/4)^m$ with $\varepsilon^2=1-t^2$ and $\sigma_2\asymp\rho^2$ near the diagonal,
   > which has the same shape. New here is the proof for Kostlan on the sphere: the exact factorization
   > $\det\Sigma_t=\prod_i(1-t^2+t^2\sigma_i)$ and the explicit lower bounds on $\sigma_2$, uniform in $n$. The mechanism is not new.

   In the "Expected objection" paragraph, also replace "a new time-integral bound (the N096 route fails for $m\ge3$)" by "a
   time-integral bound replacing N096's (whose Minkowski route fails for $m\ge3$), the analogue of [BMM25]'s near-diagonal estimate".
4. **Bibliographic (minor).** [BMR20]: add "no. 6, 2845–2893, DOI 10.1214/20-AOP1438".

No other change is needed.

---

## 1. Re-run of the constructor's numerics

Both deterministic scripts were re-run unchanged, single-threaded, under `nice -n 10`, with output to `/tmp` (not saved in the repository).
- `code_A/two_point.py`: output identical to `code_A/two_point_output.txt`.
- `code_A/time_integral.py`: output identical to `code_A/time_integral_output.txt` apart from timing lines. For example,
  $V_n=307.05,302.58,307.44,308.12$ and $308.20$ (Bargmann–Fock) for $m=2$, and $962.89,996.06,1068.05,1077.69,1078.79$ for $m=3$.
- `code_A/mc_kostlan_s2.py` (Monte Carlo) was not re-run in full because of its cost. An independent Monte Carlo with a different sampler
  and a different counter replaces it (§3.4).

---

## 2. Line-by-line audit of the proof

### 2.1 Setting, (C0)–(C2), F1–F6
Checked by hand.
- (C0)–(C2) are the derivatives of $(x\cdot y/n)^n$, and F1 ($A=I$) follows.
- The geodesic-process representation $k(\rho)=\cos^n(\rho/\sqrt n)=\mathbb E e^{i\rho\Lambda}$ with
  $\Lambda=(\varepsilon_1+\dots+\varepsilon_n)/\sqrt n$ is correct. So are $m_2=1$, $m_4=3-2/n$ ($\mathbb E(\sum\varepsilon_i)^4=3n^2-2n$)
  and $m_6=15-30/n+16/n^2$ ($\mathbb E(\sum\varepsilon_i)^6=15n^3-30n^2+16n$).
- F2: $H(u,u)=X''(0)$ along a geodesic, so $\operatorname{Var}H(u,u)=k^{(4)}(0)=m_4$. The polarization bound $\operatorname{Var}H(u,w)\le3$
  is correct (the true value is $1-1/n$; see §3.1).
- F3, F5 and F6 are correct.
- F4 (Milnor, Thm 2 of [Mil64]: $b_0\le d(2d-1)^m$ for the real variety $\{f=0,\ |u|^2=1\}\subset\mathbb R^{m+1}$) is correct. Only
  finiteness for fixed $n$ is used, as claimed.

### 2.2 Lemma 3.1, Lemma 3.2 (★), Corollary 3.3
Correct.
- In (★) the Jacobian is exactly $\lvert\det H_\xi(p)\rvert$, because $(Y,e_1Y,\dots,e_mY)$ is orthonormal (F1). So the block matrix $DF$
  has the stated form and $\det(DF^TDF)=\det H^2$. There is no extra factor ($\lambda_1=1$, $\det A=1$).
- Cor. 3.3(a) uses $\lvert\det H_\xi(p)\rvert\le C_n\lvert\xi\rvert^m$, which is fine.

### 2.3 Lemma 3.4′ ($H^{D-1}(\Delta_{sing})=0$): attack point 2
All four items of the constructor's attack point 2 check out:
- $\Delta_{sing}\subset\Delta_{deg}\cup\pi_3(W_2)$. If no level-0 critical point is degenerate, and no two level-0 critical points satisfy
  $q\neq\pm p$, then $C_0(\xi)=\{\pm p\}$ (F3) and $\xi\in\Delta_{reg}$. Non-degeneracy at $-p$ follows from F3.
- The rank of the stacked $(2m+2)\times D$ matrix is $(m+1)+\operatorname{rank}S$ (Schur complement, $A=I$).
- For $0<\rho_0<\pi\sqrt n$, $\Sigma_{\rho_0}=\{d(p,q)=\rho_0\}$ is a regular level set of $(p,q)\mapsto p\cdot q$ (its differential
  vanishes only at $q=\pm p$), hence a compact smooth $(2m-1)$-manifold. A smooth family of linear maps of constant rank has a smooth kernel
  bundle, and the dimension count gives $D-2$ in both strata. $Z_n$ is discrete in $(0,\pi\sqrt n)$ because $s_n$ is real-analytic and
  $s_n(\pi\sqrt n/2)=1$. This needs $n\ge3$: for $n=2$, $k''(\pi\sqrt n/2)=1$.
- A countable union of $(D-2)$-manifolds has a $\sigma$-finite $H^{D-2}$ image under the smooth map $\pi_3$, hence an $H^{D-1}$-null image.

**Finding (a simplification, not an error): $Z_n=\emptyset$ for every $n\ge3$, i.e. full non-degeneracy (ND$_n$) holds for Kostlan.**
For $q\neq\pm p$ the $2m+2$ linear functionals $\xi\mapsto(f_\xi(p),\nabla_Tf_\xi(p),f_\xi(q),\nabla_Tf_\xi(q))$ are linearly independent
on forms of degree $n\ge3$ ("two double points impose independent conditions on forms of degree $\ge3$").

*Proof.* Work on the unit sphere.
1. For a form $F$ of degree $n$, the value and the tangential gradient at $p$ determine the full gradient by Euler's relation
   $p\cdot\nabla F(p)=nF(p)$. So it suffices to realize any 1-jet $(a,b)$ at $p$ with $p\cdot b=na$ by a form whose 1-jet at $q$ vanishes
   (and symmetrically with $p$ and $q$ exchanged).
2. Since $p,q$ are linearly independent, there is a linear form $\ell$ with $\ell(p)=1$ and $\ell(q)=0$.
3. Put $F=\ell^2G$, with $G$ a form of degree $n-2\ge1$ such that $G(p)=a$ and $\nabla G(p)=b-2a\nabla\ell$. This target is consistent with
   Euler's relation for $G$, because $p\cdot(b-2a\nabla\ell)=na-2a=(n-2)a$. In coordinates with $p=e_0$ it is realized by
   $G=ax_0^{n-2}+x_0^{n-3}\sum_{i\ge1}(b-2a\nabla\ell)_ix_i$.
4. Then $F$ has 1-jet $(a,b)$ at $p$ and vanishing 1-jet at $q$.

Hence the Gram matrix $\Sigma_1$ is non-singular and $s_n(\rho)>0$ on $(0,\pi\sqrt n)$. Consequences:
- in Lemma 3.4′ the second bullet ($\Sigma_{\rho_0}$, $\rho_0\in Z_n$) is vacuous;
- Lemma 6.4(a) has a two-line qualitative proof ($\sigma_2\ge\sigma_1>0$).

The constructor's argument is nevertheless correct as written. The finding is confirmed numerically: the smallest singular value is
positive in §3.1, and $\det S/\min(1,\rho)^{2m+6}$ is bounded below in §3.2. For $n=2$ (ND) fails (rank 5 of 6 at $\rho=\pi\sqrt2/2$, §3.1),
as it must, since then $F=\ell^2G$ is unavailable.

### 2.4 Lemma 3.5′ (jump $\lvert J\rvert\le2$): attack point 1
Checked step by step; correct in every dimension and for every index.
- *Step 1.* $k_0(\pm p_0)=(\pm1)^n$, and $f_{\xi_0}$ and $k_0$ have the same parity. So $g=f_{\xi_0}/k_0$ is even, and the Morse index of
  $g$ is the same at $\pm p_0$. The chart $\phi\circ(-\mathrm{id})$ on $E_-$ puts $g$ in the same normal form $Q$. Correct.
- *(M1)–(M3).* For $1\le k\le m-1$: on $\{Q=c\}\cap S_\delta$, $|y'|^2=(\delta^2-c)/2$ and $|y''|^2=(\delta^2+c)/2$, both positive for
  $|c|<\delta^2$. So the gradients of $Q$ and $|y|^2$ are independent and $\Sigma_c=S^{k-1}\times S^{m-k-1}$. Also
  $I_c\cong D^k\times S^{m-k-1}$ for $c>0$ and $I_c\cong S^{k-1}\times D^{m-k}$ for $c<0$.
  For $k\in\{0,m\}$, $\{Q=c\}\cap S_\delta=\emptyset$ and (M1)–(M2) hold vacuously (convention $S^{-1}=\emptyset$); $I_c$ is a small
  sphere for one sign of $c$ and empty for the other. Correct.
- *Lemma 3.5′.E (Ehresmann with boundary).* Correct.
  - In a boundary chart the local fields $(\partial_{x_j}\pi)^{-1}\partial_{x_j}$, $j\ge2$, are tangent to $\partial\mathcal Z$ and lift
    $\partial_\kappa$. Convex combinations preserve both properties, and properness gives completeness over compact subintervals.
  - The hypotheses hold. $\mathcal Z$ is a manifold with boundary because $0$ is a regular value of $(x,\kappa)\mapsto f_\kappa(x)$ on
    $M'\times I$ and on $\partial M'\times I$, by (M1) and $\nabla f_\kappa\ne0$ on $Z(f_\kappa)\cap M'$ for $|\kappa|<\kappa_0$.
  - $\pi$ restricted to $\mathcal Z$ (resp. $\partial\mathcal Z$) is a submersion exactly because $\nabla_xf_\kappa\ne0$
    (resp. $\nabla_{\partial M'}f_\kappa\ne0$) on the zero set.
- *Labelling.* Correct.
  - $\partial\mathcal Z=\bigcup_\kappa(\Sigma^+_\kappa\sqcup\Sigma^-_\kappa)\times\{\kappa\}$ is trivialized by the model map of (M2)
    (note $\kappa_0<\delta^2/2$), so its components are the $\Gamma_\sigma$.
  - The flow preserves $\partial\mathcal Z$, so the connected trajectory of $\sigma$ stays in $\Gamma_\sigma$, and
    $\Theta_\kappa(\sigma)=\sigma(\kappa)$ (both are components of $\partial W_\kappa$).
  - Hence the incidence data on the $W$ side do not depend on $\kappa$.
- *Lemma 3.5′.G (gluing).* Correct. The key point is right: a point of $P\cap P'$ lies in $\Sigma$, whose component is an edge joining $P$
  and $P'$.
- *Cases.* All correct.
  - ($\alpha$) $k\in\{0,m\}$: there are no ports, and an isolated vertex appears or disappears, so the change is exactly 1.
  - ($\beta$) $2\le k\le m-2$: one port and a connected inner part for both signs, so the change is 0.
  - ($\gamma$) $m\ge3$, $k=1$: $c>0$ gives one vertex on both ports ($D^1\times S^{m-2}$ is connected because $m-2\ge1$), and $c<0$ gives
    two leaves. The change is $\mathbf 1[w_1\not\sim w_2]\le1$; $k=m-1$ is symmetric.
  - ($\delta$) $m=2$, $k=1$: the formula $b_0=b_0(\mathcal G^0)-\#\mathsf P+\#(\mathsf P\vee\mathsf M_\pm)$ is right, and
    $\#(\mathsf P\vee\mathsf M)\in\{1,2\}$.
- *Antipodal interaction.* Correct. The two balls are disjoint and carry the same $c=-\kappa$. The one-ball bound of Step 4 is proved for
  an arbitrary remaining graph $\mathcal G^0$, which may contain the other ball's vertices. So switching $E_+$ and then $E_-$ gives
  $\lvert J\rvert\le2$.
- *Remarks.* For $m\ge3$, $J$ can be odd ($k=1$: each ball contributes $0$ or $\pm1$). For $k\in\{0,m\}$, $J=\pm2$ exactly. Only
  $\lvert J\rvert\le2$ is used downstream. The sign rule ($J\mathbf v$ is well defined) follows from $Y(-p)=(-1)^nY(p)$.

### 2.5 Lemma 3.6 and §4 (Theorem B): attack point 7
I re-read N096 Lemma 3.6 and N096 §4 against the Kostlan setting. Nothing uses $m=2$ or Courant:
- continuity of $\Phi$ needs only that $\Delta$ is closed and Lebesgue-null and that $N$ is bounded (F4);
- the heat identity and the Gaussian bounds are dimension-free;
- the two integrations by parts need $DN=J\mathbf vH^{D-1}\llcorner\Delta_{reg}$, $\lvert J\rvert\le2$, boundedness of $N$ and
  $\lvert DN\rvert(B_R)\le C_nR^{D-1}$;
- Mehler's formula needs $N\in L^2$.

Milnor's bound (any finite bound for fixed $n$) suffices. VALID.

### 2.6 §5: attack points 3 and 6
- *Prop. 5.2.* Correct. The constant $\frac14$ is right:
  - on $\Delta_{reg}$, $\sum_{C_0(\xi)\times C_0(\eta)}\lvert K\rvert=4\lvert K(p(\xi),p(\eta))\rvert$ (F3), and (★) has constant 1;
  - in Lemma 5.1, $\sqrt{\det TT^*}=\det A=1$;
  - $TW=(U_X(p),U_{X^t}(q))$ has covariance $\Sigma_t$, because $\operatorname{Cov}(U_X(p),U_{X^t}(q))=tB$;
  - $p_{TW}(0)=(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}$.

  Since $\lVert B\rVert\le1$, $\Sigma_t\succeq(1-t^2)I$ is non-singular for every $t<1$ and every $(p,q)$, including $q=\pm p$. So the
  conditioning in Lemma 5.3′ is well defined on all of $\mathbf M\times\mathbf M$.
- *Lemma 5.3′.* Correct.
  - Conditional covariance is at most the unconditional one (PSD order), and the conditional law is centred.
  - $\mathbb E(\det H)^2\le m!\sum_\pi\mathbb E\prod_iH_{i\pi(i)}^2$, followed by generalized Hölder.
  - Gaussian $2m$-th moments are $(2m-1)!!\sigma^{2m}$.
  - The constant $(m!)^2(2m-1)!!3^m$ is right.
- *Lemma 5.4′.* Correct, for every $m\ge2$.
  - With $A=I$, $\det\Sigma_t=\det(I-t^2B^TB)=\prod_i(1-t^2+t^2\sigma_i)$.
  - On $[0,\frac12]$ each factor is $\ge\frac34$.
  - On $[\frac12,1)$ put $\varepsilon=\sqrt{1-t^2}$, so $dt=-(\varepsilon/t)d\varepsilon$. The $i=1$ factor is $\ge\varepsilon^2$ and the
    other $m$ factors are $\ge\varepsilon^2+\sigma_2/4$. The $\varepsilon^{-1}$ from the first factor cancels against $\varepsilon\,d\varepsilon$.
  - The substitution $\varepsilon=\frac{\sqrt{\sigma_2}}2u$ gives exactly $2^m\mathcal I_m\sigma_2^{-(m-1)/2}$.
- *Remark 5.5.* Correct. The Minkowski route gives the integrand $\rho^{-2(m-1)/(m+1)}$ against $\rho^{m-1}d\rho$, which is integrable iff
  $m<3$. So the N096 route does fail for $m\ge3$, and Lemma 5.4′ is a genuine fix (with an analogue in [BMM25]; Fix 3).

### 2.7 §6 (Kostlan two-point structure): attack points 4 and 5
Hand check:
- *Lemma 6.1.* Correct.
  - With $r(s,s')=k(s-s')$: $\operatorname{Cov}(X(0),X'(\rho))=k'(\rho)$, $\operatorname{Cov}(X'(0),X(\rho))=-k'(\rho)$ and
    $\operatorname{Cov}(X'(0),X'(\rho))=-k''(\rho)$.
  - Transverse directions decouple by (C1)–(C2), since $e_j\perp p,q$. The transverse covariance is $\cos^{n-1}\theta\,\delta_{jl}$.
  - $S_2=I-B_2^TB_2$ has off-diagonal entry $-k'(k+k'')$.
  - (c): under $\theta\mapsto\pi-\theta$, $k\mapsto(-1)^nk$, $k'\mapsto(-1)^{n-1}k'$ and $k''\mapsto(-1)^nk''$. So the diagonal of $S_2$ and
    $\tau$ are unchanged, and the off-diagonal entry flips sign.
  - The spectrum does not depend on the frames: §3.1 uses random frames and matches the closed form to $7\cdot10^{-15}$.
- *(6.0).* Correct. Only $\sigma_-$ can lie below $\min(\sigma_+,\tau)$, so $\sigma_2\ge\min(\sigma_+,\tau)$; this needs at least one copy
  of $\tau$, i.e. $m\ge2$. $S_2\succeq0$ gives $\sigma_+\ge\frac12\operatorname{tr}S_2\ge\frac12\max$ diagonal.
- *Lemma 6.2.* Correct, uniformly in $n\ge3$ ($m_4\in[\frac73,3]$, $m_6\le15$).
  - $\rho-\rho^3m_4/6\le-k'\le\rho$.
  - $1-a\le-k''\le1-a+b$ with $a=\rho^2m_4/2\le\frac37$ and $b=\rho^4m_6/24\le a$. The last inequality needs $\rho^2\le12m_4/m_6$, which holds
    since $12\cdot\frac73/15=\frac{28}{15}>\frac27$.
  - $k''^2\le1-2a+2b+a^2$.
  - Hence $(S_2)_{22}\ge\rho^2(m_4-1)-\rho^4(\frac{m_6}{12}+\frac{m_4^2}4)\ge\frac43\rho^2-\frac72\rho^4\ge\frac13\rho^2$ for $\rho^2\le\frac27$.
  - $\tau\ge\frac{14}{25}\rho^2$, via $\cos\theta\le e^{-\theta^2/2}$, $(n-1)/n\ge\frac23$ and $1-e^{-x}\ge x/(1+x)$.
- *Lemma 6.3.* Correct.
  - $k^2+k'^2=(1-u)^{n-1}(1+(n-1)u)\le(1+x)e^{-x}$ and $\tau\ge1-e^{-x}$.
  - Jordan's inequality on $[0,\frac\pi2]$ gives $x\ge x_*=16/(21\pi^2)$, uniformly in $n\ge3$.
  - Monotonicity, and $\frac12(1-(1+x)e^{-x})\le1-e^{-x}$.
  - $c_*\approx1.415\cdot10^{-3}$.
- *Lemma 6.4.* Correct. (a) follows from 6.2, 6.3 and 6.1(c). (b): at $\theta=\pi/2$, $B=0$ for $n\ge3$. See §2.3 for the stronger
  statement $s_n>0$.

Independent high-precision verification for many $n$ and in the Bargmann–Fock limit is in §3.2. The analytic large-$n$ argument is the
constructor's own: every inequality above is uniform in $n\ge3$ through $m_4\in[\frac73,3]$ and $m_6\le15$. I checked it and found no
hidden $n$-dependence. Numerically the minima are monotone in $n$ and converge to their Bargmann–Fock values (§3.2).

### 2.8 §7 (final integration), small $n$, effectiveness: attack point 8
- $\Phi'\le4\iint\lvert K\rvert\gamma_t$, and Prop. 5.2 turns $4\cdot\frac14$ into 1.
- Then Lemma 5.3′, and Lemma 5.4′ with $\sigma_2\ge\rho'^2/6$ for $\rho'\le\rho_*$ or $\sigma_2\ge c_*$ in the middle range, plus the
  symmetry 6.1(c).
- Polar coordinates on $\mathbb S^m(\sqrt n)$: $dV(q)=(\sqrt n\sin(\rho/\sqrt n))^{m-1}d\rho\,d\omega$ and
  $\operatorname{Vol}(\mathbf M)=\lvert\mathbb S^m\rvert n^{m/2}$.
- After folding $\rho\mapsto\pi\sqrt n-\rho$ only $[0,\pi\sqrt n/2]$ is used, where $\cos^n\theta\le e^{-\rho^2/2}$ is valid, and
  $\int_0^\infty e^{-\rho^2/2}(\rho^{m-1}+1)d\rho=2^{m/2-1}\Gamma(\frac m2)+\sqrt{\pi/2}$.
- All integrands are non-negative after $\lvert J\rvert\le2$, so Tonelli applies in $(t,\xi,\eta)$.
- $\operatorname{Var}N=\Phi(1)-\Phi(0)$, with $\Phi$ continuous on $[0,1]$ and $\Phi'$ dominated by an integrable function, so
  $\operatorname{Var}N=\int_0^1\Phi'$.
- For $n\le2$, $N\le M_{2,m}=2\cdot3^m$ a.s.
- Every constant is explicit, and no compactness argument is used. VALID.

### 2.9 Corollary 2 (nodal domains)
Each component of $Z$ is a closed hypersurface with the global normal $\nabla f\ne0$, hence orientable. Alexander duality gives
$b_0(\mathbb S^m\setminus Z)=N+1$ for $m\ge2$. VALID.

---

## 3. Independent numerics (`code_hostile_A/`)

All runs are single-threaded under `nice -n 10`, with at most two processes at a time. None of this code shares anything with
`code_A/`.

### 3.1 `two_point_monomial.py` → `two_point_monomial_output.txt`
This check uses the exact monomial basis $Y_\alpha=(n!/\alpha!)^{1/2}n^{-n/2}x^\alpha$ on $\mathbb S^m(\sqrt n)$, exact ambient derivatives
and random orthonormal tangent frames. It is independent of the constructor's closed forms and geodesic frames.
- **Spectrum and F1.** The spectrum of $S$ (the Schur complement of the $(2m+2)\times D$ jet matrix) matches the closed form of Lemma 6.1
  to $6.6\cdot10^{-15}$ ($m=2,3,4$; $n=3,\dots,16$; 7 distances each). $\lvert A-I\rvert\le8.1\cdot10^{-15}$.
- **F2.** $\operatorname{Var}H(u,u)=3-2/n$, $\operatorname{Var}H(u,w)=1-1/n$ ($u\perp w$), $\operatorname{Cov}(H_{aa},H_{bb})=1$,
  $\operatorname{Cov}(H_{aa},f)=-1$ and $\operatorname{Cov}(H,\nabla f)=0$.
- **Conditional Hessian.** Conditionally on $U(p)=0$, the Hessian is exactly $\sqrt{1-1/n}\cdot$GOE: diagonal variance $2(1-1/n)$,
  off-diagonal variance $1-1/n$, independent entries. So the bound $\operatorname{Var}\le3$ used in Lemma 5.3′ holds with room.
- **(ND$_n$).** The smallest singular value of the two-point jet matrix is positive for $\rho\in[0.2,\pi\sqrt n-0.2]$, $m=2,3$ and
  $n=3,4,5,6,8,12$. It is $\ge5.4\cdot10^{-4}$, with the minimum at the smallest $\rho$, as expected from $s_n\asymp\rho^{2m+6}$.
- **Control $n=2$.** Rank $5<6$ at $\rho=\pi\sqrt2/2$.

### 3.2 `sigma2_scan.py` → `sigma2_scan_output.txt`
Setup:
- 40 significant digits.
- $S$ is computed from the ambient formulas (C0)–(C2) as $A_q-B^TA^{-1}B$ in geodesic frames, not from the closed form of Lemma 6.1.
- $n=3,\dots,30,40,50,64,100,128,256,500,1000,4096,10^4,10^5,10^6$ and the Bargmann–Fock limit; $m=2,3$.
- Up to 400 values of $\rho$ per $n$: 60 log-spaced points down to $10^{-3}\rho_*$, 300 linear points, 40 geometric points, and the mirrored
  points.

**ALL CHECKS PASSED.** Selected values ($m=2$; the $m=3$ values in the first four rows are identical):

| quantity (claim) | $n=3$ | $n=10$ | $n=1000$ | Bargmann–Fock |
|---|---|---|---|---|
| $\min\sigma_2/\rho^2$ on $(0,\rho_*]$ (Lemma 6.2: $\ge1/6$) | 0.616 | 0.797 | 0.869 | 0.870 |
| $\min(S_2)_{22}/\rho^2$ on $(0,\rho_*]$ ($\ge1/3$) | 1.040 | 1.305 | 1.406 | 1.407 |
| $\min\tau/\rho^2$ on $(0,\rho_*]$ ($\ge14/25$) | 0.616 | 0.797 | 0.869 | 0.870 |
| $\min\sigma_2$ on $[\rho_*,\pi\sqrt n/2]$ (Lemma 6.3: $\ge c_*\approx1.42\cdot10^{-3}$) | 0.176 | 0.228 | 0.248 | 0.249 |
| $\min\det S/\min(1,\rho)^{2m+6}$ (no zero, i.e. $Z_n=\emptyset$) | 0.0040 | 0.0145 | 0.0209 | 0.0209 |

- On the middle range the minimum of $\sigma_2$ is attained at its left end $\rho=\rho_*$, so $c_*$ is conservative by a factor above 100.
- Near the diagonal $\sigma_2=\tau$, since $\sigma_-\asymp\rho^6$ is $\sigma_1$.
- All minima increase with $n$ and converge to the Bargmann–Fock values.
- Antipodal symmetry of the spectrum (Lemma 6.1(c)) holds to $2.3\cdot10^{-35}$, and $\lvert A-I\rvert\le2.3\cdot10^{-38}$.
- Runtime is 53 s.

### 3.3 `time_integral_check.py` → `time_integral_check_output.txt`
The spectrum comes from the closed form at 80 digits. The $t$-integral is computed by adaptive quadrature after the substitution
$\varepsilon=\sqrt{1-t^2}$, with breakpoints at $\sqrt{\sigma_1}$ and $\sqrt{\sigma_2}$.
- **Lemma 5.4′ holds with room.** $J(\rho):=\int_0^1(\det\Sigma_t)^{-1/2}dt$ is at most 0.187 ($m=2$), 0.132 ($m=3$), 0.082 ($m=4$) and
  0.027 ($m=6$) times the bound $C_1(m)\sigma_2^{-(m-1)/2}$ of Lemma 5.4′, for $n=3,10,1000$ and Bargmann–Fock.
- **The order is sharp.** $\rho^{m-1}J(\rho)$ is constant to 5 digits on $\rho\in[10^{-3},1.7\cdot10^{-3}]$; for example 1.311 ($m=2$) and
  0.7854 ($m=3$) in the Bargmann–Fock limit. So $J\asymp\rho^{1-m}$: the diagonal singularity is exactly the integrable one used in §7, and
  the order in Lemma 5.4′ cannot be improved.
- **$V_n$.** $V_n:=n^{-m/2}\iint\lvert K\rvert J\,dV\,dV$ equals 307.05, 302.58, 307.44, 308.20 for $m=2$ ($n=3,10,100$, BF) and 962.89, 996.06,
  1068.05, 1078.79 for $m=3$. These are the values of `code_A/time_integral_output.txt`, computed by different code.

### 3.4 `mc_cubesphere.py` (driver `run_mc.sh`) → `mc_cubesphere_output.txt`
An independent Monte Carlo on $\mathbb S^2$.
- **Sampler.** The monomial basis itself: exact covariance $(u\cdot v)^n$, no truncation.
- **Counter.** Piecewise-linear interpolation on the triangulated cube sphere $\{v\in\mathbb Z^3:\max|v_i|=K\}$, radially projected. The
  nodal domains of the interpolant are the connected components of the same-sign edge graph, and $N$ is the number of domains minus 1.
- **Mesh.** $h\le\sqrt n/K$ in the rescaled metric.

Results (± one standard error):

| $n$ | samples | $h$ | $\mathbb EN$ | $\operatorname{Var}N/n$ | constructor (§9): $\mathbb EN$, $\operatorname{Var}N/n$ |
|---|---|---|---|---|---|
| 16 | 4000 | 0.1 | 5.42(4) | 0.360(9) | 5.34, 0.351(8) |
| 32 | 4000 | 0.1 | 9.02(6) | 0.377(9) | 9.02, 0.376(8) |
| 32 | 2000 | 0.07 | 9.03(8) | 0.379(12) | — |
| 32 | 2000 | 0.14 | 9.01(8) | 0.362(12) | — |
| 64 | 3000 | 0.1 | 16.05(9) | 0.362(9) | 16.06, 0.363(8) |
| 128 | 1500 | 0.1 | 30.07(18) | 0.384(14) | 30.26, 0.398(9) |

The two Monte Carlos agree within about 1.5 standard errors at every $n$. The count is stable when the mesh is halved, and $\operatorname{Var}N/n$ stays between 0.36 and 0.39 for
$16\le n\le128$. This is evidence only. Runtime is 19 s to 17 min per row, single-threaded.

---

## 4. The constructor's attack list (§12), point by point

1. **Lemma 3.5′(b): survives** (§2.4). Details:
   - (M1)–(M3) are correct for all $k$, including the vacuous cases $k\in\{0,m\}$, and the index is the same at $\pm p_0$ ($g$ even).
   - The gluing lemma is correct, and so is Ehresmann with boundary.
   - The Labelling step is right: boundary components are carried to their model continuations, because the flow preserves
     $\partial\mathcal Z$ and (M2) trivializes $\partial\mathcal Z$.
   - Cases ($\alpha$)–($\delta$) give the stated changes, and the antipodal pair gives $\lvert J\rvert\le2$.
2. **Lemma 3.4′: survives** (§2.3). All four sub-claims are correct; moreover $Z_n=\emptyset$ (Fix 2).
3. **Lemma 5.4′: survives** (§2.6, §3.3). The factorization requires $A=I$, which holds (F1, checked to $10^{-38}$), and the substitution is
   correct. Numerically the bound has slack of at least 5 and is sharp in order.
4. **Lemma 6.1: survives** (§2.7, §3.1). The signs, the block decoupling and the frame independence are confirmed; the monomial check uses
   random frames.
5. **Lemmas 6.2–6.3: survive** (§2.7, §3.2). They are uniform in $n\ge3$, and (6.0) needs $m\ge2$, which holds.
6. **Lemma 5.3′ and Prop. 5.2: survive** (§2.2, §2.6). The constant $\frac14$ is correct, and the Jacobian is $\lvert\det H\rvert$ with no
   extra factor.
7. **§4 and Lemma 3.6: survive** (§2.5). Nothing uses $m=2$, and any finite bound on $N$ replaces Courant.
8. **§7: survives** (§2.8). The polar formula and the Gaussian decay after folding are correct.

**Beyond the list**, all of the following were checked and survive:
- Measurability of $N$: $N$ is locally constant off the closed null set $\Delta$.
- Non-singularity of $\Sigma_t$ for all $t<1$, including at $q=\pm p$.
- Tonelli and the fundamental theorem of calculus in $t$ (§2.8).
- The exact conditional Hessian law (§3.1).
- Frame independence (§3.1).
- The quantity bounded is the one asked in N094: $\operatorname{Var}N(f_L)$ with $L=\sqrt n$, so Theorem 1 reads
  $\operatorname{Var}N\lesssim L^m$.
- The claim in §10 that [NS20] does not apply as stated. Regularity in [NS20, §2] needs $|k_L(d)|\lesssim(1+d)^{-\gamma}$ up to $d=\pi L$,
  while for Kostlan $|k_L(\pi L)|=1$. Correct.
- (ND$_n$) for $n\ge3$ (§2.3), which is stronger than what the proof needs.

---

## 5. Literature and novelty

### 5.1 The prior-bound statement in §1 and §11 is wrong (Fix 1)
§1 says: "Before this, only the trivial bound $\operatorname{Var}N\le(\max N)^2\lesssim n^{2m}$ was available". §11 says that no bound
$O(n^a)$ with $a<2m$ was found. No variance bound is *stated* in the literature, but much better bounds follow at once from published
results. Below, $\max N\lesssim n^m$ (for example by a stereographic chart and the affine Milnor–Thom bound).
- **From [NS16, Thm 3].** [NS16, Theorem 3] is the manifold version of the law of large numbers, and Kostlan is one of the examples there. It
  gives $\mathbb E\lvert N/n^{m/2}-\nu\rvert\to0$. Hence
  $\operatorname{Var}N\le\mathbb E(N-\nu n^{m/2})^2\le(\max N+\nu n^{m/2})\,\mathbb E\lvert N-\nu n^{m/2}\rvert=o(n^{3m/2})$.
- **From Diatta–Lerario [DL22].** D. N. Diatta, A. Lerario, *Low-degree approximation of random polynomials*, Found. Comput. Math. 22
  (2022), no. 1, 77–97; arXiv:1812.10137. Read in the source:
  - Their Proposition `prop:polycon` and the theorem after it: for every $a>0$ there is $b>0$ such that, with probability $1-O(n^{-a})$,
    $(\mathbb S^m,Z(f_n))$ is diffeomorphic to $(\mathbb S^m,Z(q))$ with $\deg q\le\sqrt{bn\log n}$.
  - $b(Z(q))\le c(\deg q)^m$, as stated in the proof of their rich-topology theorem, citing Milnor.
  - So $N\le C(n\log n)^{m/2}$ outside an event of probability $O(n^{-a})$. Taking $a=m$ gives
    $\operatorname{Var}N\le\mathbb EN^2=O((n\log n)^m)$.
  - Combined with [NS16, Thm 3] as above, even $\operatorname{Var}N=o\big(n^m(\log n)^{m/2}\big)$.

The honest statement is therefore:
- no variance bound for Kostlan component counts is stated in the literature;
- the best bound derivable from published results is of order $n^m$ up to logarithms;
- we found no published or derivable bound $O(n^a)$ with $a<m$;
- Theorem 1 improves this to the volume order $n^{m/2}\asymp\mathbb EN$.

This does not affect the novelty of Theorem 1. The "exponential rarefaction" results ([DL22, Theorem `thm:constraint1`]; Gayet–Welschinger)
concern counts of order $n^m$ and give nothing better for the variance.

### 5.2 Checks of the constructor's literature statements
Sources were read in `/tmp` and not saved.
- **[NS16].** Kostlan is one of the examples (normalized kernel $(x\cdot y)^n$, scaling $L=\sqrt n$, Gaussian spectral measure).
  Theorem 3 is convergence in mean. Correct as cited.
- **[BMR20].** The Kostlan corollaries are exactly as described: mixing $\alpha\le c_1e^{-c_2n}$ for stratified sets in an open hemisphere;
  lower concentration with exponent $n^{d/(d+2)}$ for super-additive counts with a law of large numbers; the remark on antipodal degeneracy.
  Correct. Bibliographic data: Ann. Probab. 48 (2020), no. 6, 2845–2893.
- **[AGLS25]** (arXiv:2501.10226 v2). The Kostlan results are Theorems 1.15 (moments), 1.16 (CLT) and 1.17 (LLN), all for the
  nodal-volume measure of $P_n:\mathbb S^d\to\mathbb R^k$. Critical-point results are stated for stationary fields (and families with a
  stationary local limit). There is no Euler characteristic statement. "Thms 1.15–1.16" is correct.
- **[BMM25]** (arXiv:2303.07823, read in the source; arXiv numbering).
  - Theorem 4 (variance upper bound, $\operatorname{Var}\le cR^d\int_{\Lambda_{2R}}\tilde K$) is as quoted in §8.2.
  - Its proof bounds the variance by $\int_0^1\iint\lvert K\rvert\,dp_t\,dt$ and controls the near-diagonal part by Proposition 2 in
    every dimension. Proposition 2 rests on Lemma 6 (determinant lower bound) and Lemma 7 (conditional Hessian moments). Lemma 5.4′ with
    Lemmas 6.2–6.3, and Lemma 5.3′, re-prove these two inputs for Kostlan on the sphere (Fix 3).
- **[NS20].** The regularity condition is as the constructor says (§4 above), so its lower bound $\operatorname{Var}N\ge L^\sigma$ does
  not apply to Kostlan as stated.
- **Identifiers.** All arXiv identifiers cited in §11 and §13 exist, with matching titles and authors (checked with the arXiv API on
  2026-12-20). The journal data of [BMM24] and [BMM25] match the problem file.

### 5.3 My own searches (2026-12-20)
- **arXiv API** (titles, abstracts and authors). Queries: Kostlan AND variance; Kostlan AND (components | Betti | "Euler characteristic");
  "random real algebraic" AND variance; "number of nodal components"; "Euler characteristic" AND variance AND random. Author queries:
  Dalmao, Letendre, Armentano, Bürgisser, Lerario, Gayet, Welschinger, Beliaev, McAuley, Muirhead.
- **OpenAlex citing works** (`filter=cites:`). Union of the works citing eight seeds, 193 distinct works:
  - [NS16] (164);
  - [DL22] (21);
  - [BMR20] (23);
  - [BMM24] (18);
  - [BMM25] (5);
  - Beliaev–McAuley–Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields* (15);
  - Beliaev–Muirhead–Wigman, *Russo–Seymour–Welsh estimates for the Kostlan ensemble of random polynomials* (22);
  - [McA26] (2).

  I filtered the union by (Kostlan | polynomial | algebraic) and (variance | fluctuation | concentration | second moment | central limit)
  and read every hit.
- **Result.** No paper states a variance bound, of any order better than trivial, for the number of components (or nodal domains) of
  Kostlan zero sets on $\mathbb S^m$ or $\mathbb R\mathbf P^m$. The 2026 papers of Azaïs–Dalmao–De Castro (arXiv:2606.17665, 2611.09459)
  concern suprema and critical points of the Kostlan field, not nodal components.

### 5.4 Related counts (Euler characteristic, Betti numbers, local counts) and how they relate
- **Local functionals: variance of volume order is known.** None of these is a component count, and none implies Theorem 1.
  - *Kostlan polynomials in one variable ($m=1$).* The number of real zeros has variance $\sim c\sqrt n$ and satisfies a CLT (Dalmao,
    C. R. Math. Acad. Sci. Paris 353 (2015), 1141–1145; arXiv:1504.05355). This is the $m=1$ instance of the volume order $n^{m/2}$; for
    $m=1$ the component count is the zero count.
  - *Square Kostlan systems.* The number of real roots has variance of order $n^{m/2}$ (Armentano–Azaïs–Dalmao–León, Proc. Amer. Math. Soc.
    146 (2018), 5437–5449; arXiv:1703.08163; CLT in arXiv:1801.06331).
  - *Volume of the zero set.* In rescaled units, the variance of the volume of Kostlan zero sets is of order $n^{m/2}$ (Letendre, Trans.
    Amer. Math. Soc. 371 (2019), 4129–4192, order $d^{r-m/2}$ in the unscaled metric; Letendre–Puchol; [AGLS25] Thms 1.15–1.16).

  These are local (Kac–Rice) functionals, so a two-point Kac–Rice computation gives their variance directly. The component count is
  non-local, which is why Theorem 1 needs the pivotal identity.
- **Euler characteristic.** Only expectations are known for Kostlan-type random hypersurfaces (Bürgisser, arXiv:math/0606755; Letendre,
  arXiv:1408.2107). I found no variance result for Kostlan.
  - For $m$ even, $Z$ is a closed odd-dimensional manifold, so $\chi(Z)=0$ deterministically.
  - For $m$ odd, $\chi(Z)=2\chi(\{f\ge0\})$ is a local functional: an alternating count of critical points, accessible by Kac–Rice.
  - Either way $\chi$ does not determine $N=b_0(Z)$. For $m=3$, $\chi(Z)=\sum_i(2-2g_i)$ mixes the number of components with their genera;
    for $m=2$, $\chi(\{f>0\})=2P-N$, where $P$ is the number of positive domains, so it does not determine $N$.

  So a variance bound for $\chi$, even if it existed, would neither imply nor be implied by Theorem 1.
- **Betti numbers.** Expectations only: Gayet–Welschinger [GW14], [GW16], Fyodorov–Lerario–Lundberg [FLL15], and Wigman. Exponential
  rarefaction of near-maximal topology: Gayet–Welschinger, and [DL22]. One-sided concentration and mixing: [BMR20]. No variance bounds.

### 5.5 Novelty verdict
For Theorem 1 and Corollary 2: **NEW AS FAR AS WE CAN TELL**, with Fix 1 to the description of prior bounds.

The method is not new. It is the Beliaev–McAuley–Muirhead route of [BMM25]:
- write the variance as a time integral of a pivotal term;
- bound the pivotal term by $\lvert K\rvert$ times a two-point Kac–Rice density;
- control the near diagonal by a determinant estimate.

That route is adapted to the sphere using N096's finite-dimensional BV/heat-flow identity. [McA26] explicitly anticipates that the
covariance formula of [BMR20], proved on manifolds, "may offer a route to establishing limit theorems for ensembles of Gaussian fields on
manifolds with suitable stationary local limits". A referee would call Theorem 1 an expected adaptation of a known method. It is
nevertheless a new theorem for a named open case: the problem file lists Kostlan's ensemble on $\mathbb S^m$ as open.

### 5.6 Fair credit line
> Theorem 1 (and Corollary 2) is the spherical counterpart, for Kostlan's ensemble, of the Euclidean volume-order variance bound of
> Beliaev–McAuley–Muirhead [BMM25, Theorem 4], proved along their route: a time-interpolation formula for the variance, the pivotal term
> bounded by $\lvert K\rvert$ times a two-point Kac–Rice density, and their near-diagonal estimates [BMM25, Lemmas 6–7, Prop. 2]. On
> the sphere, the covariance formula of [BMR20]/[BMM25] is replaced by the finite-dimensional BV/heat-flow pivotal identity
> of N096 (this repository). The new ingredients are:
> - the jump bound in every dimension and Morse index;
> - the null singular discriminant;
> - explicit two-point non-degeneracy of the Kostlan field, uniform in $n$.
>
> Previously, only bounds of order $n^m$ up to logarithms were derivable ([DL22] with [NS16]).

---

## Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- Sun Dec 20 11:17 PM PST 2026: audit started. Constructor report, N096 constructor report, N096 hostile audit and N096 paper read.
- Sun Dec 20 11:36 PM PST 2026: constructor's deterministic numerics re-run (identical). All cited arXiv identifiers verified.
  Line-by-line check of §2–§8 done by hand; no mathematical error found. Prior-bound statement found wrong ([DL22], [NS16]).
  $Z_n=\emptyset$ observed.
- Sun Dec 20 11:55 PM PST 2026: independent numerics done (monomial basis, 40-digit scan for 40 values of $n$ and BF, time integral) and
  Monte Carlo for $n=16,32,64$. [BMM25] near-diagonal estimate compared with Lemma 5.4′ (Fix 3). Related counts (Euler characteristic,
  local counts) checked. Final verdict written. Monte Carlo $n=128$ still running.
- Mon Dec 21 12:06 AM PST 2026: Monte Carlo $n=128$ done ($\operatorname{Var}N/n=0.384(14)$, constructor 0.398(9)). [BMM25] Lemma 7
  added to the credit comparison. File final.

---

## Suggested sheet wording

*Progress label for N094:* "claimed, audit pending" until blind reconstruction A is also VALID; then "verified (passed hostile audit and
blind reconstruction)". Add the disclosure sentence that `targets/ROLES.md` (continuation-run rules) requires for sheets with new progress.

**Answer (partial; Kostlan's ensemble).** For Kostlan's ensemble on $\mathbb S^m$, with $m\ge2$ and $L=\sqrt n$, we prove
$$\operatorname{Var}N(f_n)\le C_m\,n^{m/2}=C_mL^m\qquad\text{for all }n\ge1,$$
with an effective constant $C_m$. The same bound holds for the number of nodal domains, which equals $N+1$. Since
$\mathbb EN\asymp L^m$, this is the upper half of the natural guess $\operatorname{Var}N\asymp L^m$. The matching lower bound remains open.
The lower bound of Nazarov–Sodin (2020) does not apply as stated, because the Kostlan kernel does not decay at antipodal points.

**Progress.** The proof transfers the finite-dimensional BV/heat-flow pivotal identity of N096 to Kostlan polynomials on $\mathbb S^m$. It
shows that the number of components jumps by at most 2 across the discriminant, in every dimension and for every Morse index. It then
bounds the resulting two-point Kac–Rice integral using explicit two-point non-degeneracy of the Kostlan field, uniform in $n$. This is the
spherical counterpart of the Euclidean volume-order bound and near-diagonal estimate of Beliaev–McAuley–Muirhead [BMM25].

Previously no variance bound was stated for this ensemble. Bounds of order $n^m$ up to logarithms follow from the low-degree approximation
theorem of Diatta–Lerario [DL22] together with the Nazarov–Sodin law of large numbers [NS16]. In "Previous results", the bullet
"Compact manifolds: only weak bounds" can add: "for Kostlan, $\operatorname{Var}N=o(n^m(\log n)^{m/2})$ follows from [DL22] and [NS16]".

*[numerical]* Monte Carlo on $\mathbb S^2$ gives $\operatorname{Var}N/n\approx0.35$–$0.40$ for $16\le n\le1024$. An independent
Monte Carlo reproduces this for $16\le n\le128$. This is evidence only.
