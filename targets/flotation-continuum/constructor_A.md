# Constructor A — route R1 (implicit-function route, Lipschitz version) for `flotation-continuum`

Author of record: Paata Ivanisvili. Constructor A, first pass (did not read `constructor_B.md`).
Source: Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin, Rev. Un. Mat. Argentina 69 (2026) 93–108 (journal pages below;
the Apr 2025 preprint numbers Lemma 2.3 as "Lemma 2.1", eq. (2.1) as "(1)", (3.1) as "(3)").

Tag convention: **[proved §x]** = complete written proof in this file at §x (constructor level; per `ROLES.md` it still needs
hostile audit + blind reconstruction); **[paper, re-checked]** = result of the paper, whose proof I re-read line by line;
**[conditional on X]**; **[numerical]** = evidence only; **[failed]**; **[not attempted]**.

---------------------------------------------------------------------------------------------------------------------------

## 0. Results in one page

Fix $l=4k+1\ge5$. Notation as in the paper's §4 and in §1 below: $E(s,\alpha)$ is the scalar defined (p. 106) by
$F_\alpha(1+s\cos l\theta+\varphi_{s,\alpha})=E(s,\alpha)\cos l\theta$, where $\varphi_{s,\alpha}\in C_l'$ is the fixed point of the paper's map $H_s$.

**Theorem A (continuous family).** [proved §7, using Lemma 2.3, Claim 2.1 and Claim 4.1 of the paper, all re-checked in §1.3]
There are $s_0>0$, $\eta>0$, $C<\infty$ (depending on $l$) such that:
1. for every $s\in(0,s_0]$ there is **exactly one** $\alpha=\alpha(s)\in[\alpha_l-\eta,\alpha_l+\eta]$ with $E(s,\alpha)=0$; moreover
   $|\alpha(s)-\alpha_l|\le C\sqrt s$ and $|\alpha(s')-\alpha(s'')|\le C|s'-s''|/\sqrt{\max(s',s'')}$;
2. $\rho_s:=1+s\cos l\theta+\varphi_{s,\alpha(s)}$ (with $\rho_0:=1$) satisfies $\|\rho_{s'}-\rho_{s''}\|_C\le(1+C\sqrt{s_0})|s'-s''|$ on $[0,s_0]$;
3. $\rho_s$ is the radial function of a convex body $K_s$ with $(K_s)_{\delta(\alpha(s))}=\cos\alpha(s)\,K_s$, where
   $\delta(\alpha)=\alpha-\sin\alpha\cos\alpha$. So $K_s$ is homothetic to its convex body of flotation. It has the symmetries of the
   regular $l$-gon, is not an ellipse and is not centrally symmetric. The map $s\mapsto K_s$ is Lipschitz in the Hausdorff metric.

**Theorem B (pairwise affine non-equivalence).** [proved §8] For $s'\neq s''$ in $(0,s_0]$, $K_{s'}$ and $K_{s''}$ are not affinely
equivalent. The proof has three parts:
- an affine map between two such bodies is a linear similarity (Lemma 8: centroid plus inertia argument);
- the frequency ratio $N_l(K)=|\widehat{\rho_K}(l)|/\widehat{\rho_K}(0)$ is invariant under similarities (Lemma 9);
- $s\mapsto N_l(K_s)=s/(1+m_s)$ is strictly increasing (Lemma 9(c)).

So the statement of NOTE §2 holds in its strong ("ideal") form.

**How R1 is realised.** The literal R1 hypothesis "$E$ is $C^1$ in $\alpha$" is **not proved** [not attempted]. It is replaced by a
Lipschitz transversality estimate, which is all the implicit-function step needs [proved §6, Prop. 6(c)]:
$$\Big|\tfrac{E(s,\alpha')-E(s,\alpha'')}{s}-\big(\mu_l(\alpha')-\mu_l(\alpha'')\big)\Big|\le C\sqrt s\,|\alpha'-\alpha''|,\qquad
\mu_l'(\alpha_l)=-\frac{\cos(2\beta_l/l)+\sin\beta_l}{\cos(\beta_l/l)}<0 .$$
The two new ingredients behind it, neither of which is in the paper, are:
- **Lemma 4** [proved §4]: every fixed point $\rho_{s,\alpha}$ is Lipschitz with $\mathrm{Lip}(\rho_{s,\alpha})\le C\sqrt s$. Reason: at a fixed point,
  $\cos\alpha\,\rho=\rho_\delta+E\cos l\theta$, and $\rho_\delta$ is the radial function of a convex body squeezed between two
  concentric discs whose radii differ by $O(s)$.
- **Lemma 5, the mixed lemma** [proved §5]: for $\|\rho-1\|_C\le\Gamma$, $\mathrm{Lip}(\rho)\le\Lambda$ (both small), and
  $\alpha',\alpha''$ in a compact subinterval of $(0,\pi/2)$,
  $$\big\|\rho_{\delta(\alpha')}-\rho_{\delta(\alpha'')}-(\cos\alpha'-\cos\alpha'')-(T_{\alpha'}-T_{\alpha''})(\rho-1)\big\|_C\le C\,\Gamma(\Gamma+\Lambda)\,|\alpha'-\alpha''| .$$
  That is, the $\alpha$-increment of the floating-body map is quasi-linear in $\rho$ with an error of second order. The paper's
  Lemma 2.3 does not give this; it controls the $\rho$-increment at fixed $\alpha$ only.

**Where the paper's own argument is incomplete** (details in §1.3):
- (G1) The intermediate value step (p. 107) produces *some* $\alpha(s)$. Nothing in the paper gives uniqueness of the zero, or a
  continuous or measurable choice. The estimate $E=\mu_l(\alpha)s+O(s^{3/2})$ (p. 107) does not control the $\alpha$-variation of the
  $O(s^{3/2})$ remainder, and this is the precise missing point; Lemmas 4–5 supply it.
- (G2) The affine-equivalence paragraph (p. 107) only asserts that an affine map must be a "rotation and dilation". Reflections
  must also be allowed (harmless, since they also preserve the ratio), and the isotropy argument is not written; Lemma 8 writes it.
- (G3) The "differing 10 times" claim is correct as stated (the ratio lies in $[s/2,2s]$; even a factor $>4$ suffices).
- Everything else in §4 checks out: Claim 4.1, Claim 4.2 (with constants uniform near $\alpha_l$), and the continuity of
  $\alpha\mapsto\varphi_{s,\alpha}$. A remark on constants is in §1.3.

**Numerics** [numerical, §5.7]: on test bodies in $C_5$, the left side of Lemma 5 divided by $|\alpha'-\alpha''|$ scales like
$\varepsilon^2$ for $\rho=1+\varepsilon w$:
- ratio to $\varepsilon^2$ is $43.6, 43.1, 41.4, 36.7$ for $\varepsilon=0.00125,\dots,0.01$ on a smooth body, and constant $17.6$ for a
  Lipschitz triangle wave;
- the naive first-order quantity scales like $\varepsilon$.

---------------------------------------------------------------------------------------------------------------------------

## 1. Setting, notation, and the results of the paper that are used

### 1.1 Notation

- Functions live on $\mathbb R/2\pi\mathbb Z$, and $\|\cdot\|$ is the sup norm. $e(\theta)=(\cos\theta,\sin\theta)$, and
  $W^\pm(\theta,t)$ are the half-planes of p. 93.
- A *star body* is $K=\{re(\varphi):0\le r\le\rho(\varphi)\}$ with $\rho>0$ continuous (its radial function).
- For $0<\delta<\mathrm{vol}_2K$, $t_\rho(\theta,\delta)$ is the level with $\mathrm{vol}_2(K\cap W^+(\theta,t_\rho(\theta,\delta)))=\delta$. Then
  $K_\delta=\bigcap_\theta W^-(\theta,t_\rho(\theta,\delta))$ and $\rho_\delta$ is its radial function (p. 93–94).
- $\delta(\alpha):=\alpha-\sin\alpha\cos\alpha=\mathrm{vol}_2(B\cap W^+(\theta,\cos\alpha))$ (Figure 1, p. 95). Note $\delta'(\alpha)=2\sin^2\alpha$, and
  $\alpha(\delta)$ denotes the inverse function. I write $\rho_{[\alpha]}:=\rho_{\delta(\alpha)}$; the paper writes $\rho_\delta$ with $\delta$ tied
  to $\alpha$.
- $T_\alpha f(\theta)=\frac1{2\sin\alpha}\int_{\theta-\alpha}^{\theta+\alpha}f$, $F_\alpha(\rho)=\cos\alpha\,\rho-\rho_{[\alpha]}$, and
  $dF_\alpha=\cos\alpha\,\mathrm{Id}-T_\alpha$. The last is the Fourier multiplier
  $\mu_k(\alpha)=\cos\alpha-\frac{\sin k\alpha}{k\sin\alpha}$, with $\mu_0(\alpha)=\cos\alpha-\frac\alpha{\sin\alpha}$ (p. 103).
- $C_l$ = continuous even $2\pi/l$-periodic functions, and $C_l'=\{f\in C_l:\ f\perp\cos l\theta\}$ (p. 104).
- $\Pi_l f:=\frac1\pi\int_0^{2\pi}f(\theta)\cos l\theta\,d\theta$, so $|\Pi_lf|\le\frac4\pi\|f\|$. Also $Pf:=f-(\Pi_lf)\cos l\theta$, so $\|P\|\le3$ (p. 104).
- $S_\alpha:=(dF_\alpha|_{C_l'})^{-1}$ (Claim 4.1), and $H_{s,\alpha}(\varphi):=\varphi-S_\alpha PF_\alpha(1+s\cos l\theta+\varphi)$ (p. 105).
- $\varphi_{s,\alpha}$ is the fixed point of $H_{s,\alpha}$ (Lemma 1 below), $\rho_{s,\alpha}:=1+s\cos l\theta+\varphi_{s,\alpha}$, and
  $E(s,\alpha):=\Pi_lF_\alpha(\rho_{s,\alpha})$. Since $PF_\alpha(\rho_{s,\alpha})=0$ we have $F_\alpha(\rho_{s,\alpha})=E(s,\alpha)\cos l\theta$, which is the
  paper's definition on p. 106.
- $\alpha_l=\frac\pi2-\frac{\beta_l}l$, where $\beta_l\in(0,\frac\pi2)$ solves $\cos\beta=\frac l2\sin\frac{2\beta}l$ (p. 103).

Elementary facts used repeatedly:
- **(M1)** Each multiplier operator $dF_\alpha$ maps $C_l'$ into $C_l'$ and $\cos l\theta\mapsto\mu_l(\alpha)\cos l\theta$. Hence $P\,dF_\alpha(\cos l\theta)=0$
  and $\Pi_l\,dF_\alpha(g)=0$ for $g\in C_l'$. [proved: the operators preserve each frequency]
- **(M2)** $\|dF_\alpha\|_{C\to C}\le1+\frac\pi2$ and $\|dF_{\alpha'}-dF_{\alpha''}\|_{C\to C}\le C|\alpha'-\alpha''|$ for $\alpha',\alpha''$ in a compact subset of
  $(0,\pi/2)$. [proved: write $T_\alpha f=c(\alpha)\int_{\theta-\alpha}^{\theta+\alpha}f$ with $c=1/(2\sin\alpha)$. Then
  $\|T_{\alpha'}f-T_{\alpha''}f\|\le|c(\alpha')-c(\alpha'')|\,2\alpha'\|f\|+c(\alpha'')\,2|\alpha'-\alpha''|\,\|f\|$.]
- **(M3)** Both $F_\alpha$ and $P$ preserve the class $C_l$ (the floating body inherits all symmetries of the body; p. 104).
  Hence $H_{s,\alpha}$ maps $C_l'$ into $C_l'$. [paper, re-checked: the construction of $K_\delta$ is equivariant under the isometries
  fixing 0]

### 1.2 Quoted results of the paper

**(Q1) Claim 2.1 (p. 96).** "If $\pi\Gamma\frac{1+\Gamma}{2\sin\alpha}<\cos\alpha$, then $t_\pm$ are well defined and satisfy
$|t_\pm-\cos\alpha|<\pi\Gamma\frac{1+\Gamma}{2\sin\alpha}$." Here $\mathrm{vol}_2((1\pm\Gamma)B\cap W^+(\theta,t_\pm))=\delta$ with $\delta=\delta(\alpha)$.
[paper, re-checked]

Consequence (stated on p. 102, line "$t_-B\subset K_\delta\subset t_+B$"). If $(1-\Gamma)B\subset K\subset(1+\Gamma)B$, then by monotonicity of
$t\mapsto\mathrm{vol}_2(K\cap W^+(\theta,t))$ in $K$ we get $t_-\le t_\rho(\theta,\delta)\le t_+$ for all $\theta$. Hence
$t_-B\subset K_\delta\subset t_+B$. [paper, re-checked]

**(Q2) Lemma 2.3 (p. 97).** "For every compact interval $I\subset(0,\frac\pi2)$, there exist $\gamma=\gamma(I)\in(0,1)$ and
$L=L(I)\in(0,+\infty)$ such that if $\alpha\in I$, $0<\Gamma<\gamma$, and $K_1,K_2$ are two star-shaped bodies with continuous radial
functions $\rho_1,\rho_2$ respectively satisfying $\|\rho_j-1\|_C\le\Gamma$, $j=1,2$, then
$$\Big|\rho_{1,\delta}(\theta)-\rho_{2,\delta}(\theta)-\frac1{2\sin\alpha}\int_{\theta-\alpha}^{\theta+\alpha}(\rho_1-\rho_2)\Big|\le
L\big(\Gamma\|\rho_1-\rho_2\|_{L^1}+Q_{L\sqrt\Gamma}|\rho_1-\rho_2|(\theta)\big),$$
where $Q_\sigma f(\theta)=\int_{\theta-\alpha-\sigma}^{\theta-\alpha+\sigma}f+\int_{\theta+\alpha-\sigma}^{\theta+\alpha+\sigma}f$." [paper, re-checked; see §1.3]

**(Q2′) C-norm form (p. 104).** "$\|\rho_{1,\delta}-\rho_{2,\delta}-T(\rho_1-\rho_2)\|_C\le L\sqrt\Gamma\|\rho_1-\rho_2\|_C$ with
$\Gamma=\max(\|\rho_1-1\|_C,\|\rho_2-1\|_C)$." [proved from (Q2): $Q_\sigma|f|\le4\sigma\|f\|$ and $\Gamma\|f\|_{L^1}\le2\pi\sqrt\Gamma\|f\|$ for
$\Gamma\le1$, so one may take $L'=L(2\pi+4L)$.]
Combined with $F_\alpha(\rho_1)-F_\alpha(\rho_2)=dF_\alpha(\rho_1-\rho_2)-[\rho_{1,[\alpha]}-\rho_{2,[\alpha]}-T_\alpha(\rho_1-\rho_2)]$ this gives
$$\|F_\alpha(\rho_1)-F_\alpha(\rho_2)-dF_\alpha(\rho_1-\rho_2)\|\le L_0\sqrt\Gamma\,\|\rho_1-\rho_2\|.\tag{1.1}$$

**(Q3) Claim 4.1 (p. 104, proof pp. 104–105).** "The linear mapping $dF_\alpha=\cos\alpha\,\mathrm{Id}-T$ is invertible on $C_l'$ and the norm
of the inverse (as an operator from $C_l'$ to itself) is uniformly bounded for $\alpha$ sufficiently close to $\alpha_l$." [paper,
re-checked]

**(Q4) Claim 4.2 (p. 105, proof pp. 105–106).** "When $s$ is small enough, the mapping $H_s$ sends the closed ball in $C_l'$ of radius
comparable to $s^{3/2}$ to itself and is a contraction in that ball." [paper, re-checked; restated with uniform constants as Lemma 1]

**(Q5) p. 106–107.** The map $(\alpha,\varphi)\mapsto H_s(\varphi)$ is uniformly continuous in $\alpha$. Hence "the fixed point $\varphi_s$ also
depends on $\alpha$ continuously", and $E(s,\alpha)=\mu_l(\alpha)s+O(s^{3/2})$ uniformly for $\alpha$ near $\alpha_l$ (p. 107). [paper,
re-checked; re-proved with better (Lipschitz) bounds in Prop. 6]

**(Q6) p. 107 (verbatim).** "Since $\mu_l(\alpha)$ changes sign at $\alpha_l$, we see that $E(s,\alpha)$ also changes sign in a short interval
around $\alpha_l$ if $s$ is small enough. But then, by the intermediate value theorem, for any sufficiently small $s$, there exists
$\alpha=\alpha(s)$ in a small neighborhood of $\alpha_l$ for which $E(s,\alpha)=0$."

**(Q7) pp. 107–108**: the affine paragraph quoted in NOTE §1.

### 1.3 Re-check of the paper's arguments; notes on incompleteness

**Lemma 2.3.** I re-checked every step on pp. 98–100:
- the decomposition of $\mathrm{vol}_2(K\cap W^+)$ through the cone $C_\alpha(\theta)$;
- the inclusion into $C_{\alpha_+}\setminus C_{\alpha_-}$. Case analysis: if $x=re(\varphi)\in W^+\setminus C_\alpha$ with $r\le1+\Gamma$, then
  $\cos\varphi\ge t/(1+\Gamma)\ge\cos\alpha_+$; if $x\in C_\alpha\setminus W^+$ with $r>1-\Gamma$, then $\cos\varphi<t/(1-\Gamma)\le\cos\alpha_-$;
- the area of the sector parts;
- the chord-length sandwich. This holds for star bodies, not only convex ones: the chord of $K$ contains the chord of
  $(1-\Gamma)B$ and is contained in that of $(1+\Gamma)B$;
- the elementary inequality $ax-b|x|\le y+z\Rightarrow x\le\dots$;
- the reduction of the minimum to $|\theta-\theta'|\le L\sqrt\Gamma$;
- the final division by $\cos(\theta-\theta')\in[1-L\Gamma,1]$. The extra error $|X|(\frac1{\cos}-1)\le L\Gamma|X|$ with
  $|X|\le C\|\rho_1-\rho_2\|_{L^1}$ is absorbed into $L\Gamma\|\rho_1-\rho_2\|_{L^1}$.

I found no gap; the constants are implicit but uniform in $\alpha\in I$. [paper, re-checked]

**Claim 4.1.**
- $\mu_0<0$ because $\alpha/\sin\alpha>1>\cos\alpha$.
- For $m\ge2$, $|\sin(mx)|<m|\sin x|$ when $\sin x\ne0$, and $\sin(l\alpha_l)=l\sin\alpha_l\cos\alpha_l\neq0$. Hence $\mu_{ml}(\alpha_l)>0$.
- For large $m$, $|\sin(ml\alpha)/(ml\sin\alpha)|\le1/(ml\sin(\alpha_l/2))$.
- So $\inf_{m\ge2}\mu_{ml}(\alpha)\ge c_l>0$ near $\alpha_l$.
- The $C$-bound comes from $S=(\cos\alpha)^{-1}(\mathrm{Id}+TS)$, where $T:L^2\to C$ is bounded and $S$ is bounded on $(L^2_l)'$. This also
  shows that $S$ maps $C_l'$ into $C_l'$.

Correct. [paper, re-checked]

**Claim 4.2.** Correct. It uses $P\,dF_\alpha(\cos l\theta)=0$ (M1) and $S_\alpha P\,dF_\alpha=\mathrm{Id}$ on $C_l'$. The constants $L(\alpha,l)$ and $\gamma(\alpha)$
are uniform near $\alpha_l$, as the paper says, because (Q2) is uniform on compact $I$ and (Q3) is uniform. [paper, re-checked]

**(Q5).** Correct. Two side remarks: the multipliers $\mu_k$ are even Lipschitz in $\alpha$ uniformly in $k$, since
$|\partial_\alpha\frac{\sin k\alpha}{k\sin\alpha}|\le\frac1{\sin\alpha}+\frac1{k\sin^2\alpha}$; and $\rho_{\delta}$ is Lipschitz in $\delta$ by the scaling
$\rho_{t^2\delta}=t(t^{-1}\rho)_\delta$ plus (Q2′). Neither is needed below: Prop. 6 gives an independent proof with explicit Lipschitz
rates. [paper, re-checked]

**(G1) Gap: uniqueness and continuity of $\alpha(s)$.** The intermediate value argument (Q6) gives existence only. To select
$\alpha(s)$ continuously by the IFT, or by monotonicity, one needs the $\alpha$-difference quotient of $E(s,\cdot)/s$ to stay close to
$\mu_l'$. The paper's tools do not give this:
- (Q2) controls $\rho\mapsto\rho_{[\alpha]}$ at fixed $\alpha$ only;
- the Lipschitz bound $\|\rho_{[\alpha']}-\rho_{[\alpha'']}\|\le L|\alpha'-\alpha''|$ has a constant of order 1, not $o(1)$ as $\rho\to1$.

Inserted into the scheme of Prop. 6, these give $E(s,\alpha')-E(s,\alpha'')=(\mu_l(\alpha')-\mu_l(\alpha''))s+O(|\alpha'-\alpha''|)$, which says
nothing about monotonicity. The missing statement is exactly Lemma 5, applied to the Lipschitz radial functions supplied by
Lemma 4. [proved §§4–6 that the gap closes]

**(G2) Gap: the affine paragraph.**
- "Combination of rotation and dilation" should read "linear similarity $x\mapsto\lambda Ux$, $U\in O(2)$": reflections can occur, and
  they also preserve the ratio, so this is harmless.
- "Any other affine transformation will destroy the isotropic position or shift $K_s$ off center" is asserted without proof. It is
  true; Lemma 8 gives the proof via centroid and inertia matrix.
- The "ratio between $s/2$ and $2s$" is true. In fact it equals $s/(1+m_s)$ with $|m_s|\le Cs^{3/2}$ (Lemma 9(b)).

[proved §8]

<!-- CONTINUE -->
