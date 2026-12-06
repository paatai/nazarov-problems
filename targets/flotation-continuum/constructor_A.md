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
- the frequency ratio $N_l(K)=2|\hat c_l(K)|/\hat c_0(K)$ is invariant under similarities (Lemma 9). Here $\hat c_k$ are the Fourier
  coefficients of the radial function of $K$ about its centroid;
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
Combined with $F_\alpha(\rho_1)-F_\alpha(\rho_2)=dF_\alpha(\rho_1-\rho_2)-[\rho_{1,[\alpha]}-\rho_{2,[\alpha]}-T_\alpha(\rho_1-\rho_2)]$ this gives, with
$L_0:=L'(I)$ and for $\alpha\in I$, $\Gamma=\max_j\|\rho_j-1\|<\gamma(I)$,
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

---------------------------------------------------------------------------------------------------------------------------

## 2. Uniform contraction on a fixed ball (Claim 4.2 with uniform constants)

Fix once and for all $J_0=[\alpha_l-\eta_0,\alpha_l+\eta_0]\subset(0,\pi/2)$ on which (Q3) holds: $\|S_\alpha\|_{C_l'\to C_l'}\le M_S$ for $\alpha\in J_0$.
Let $\gamma_0,L_0$ be the constants of (Q2′)/(1.1) for $I=J_0$, and put $L_2:=3M_SL_0$. Write $a_-:=\min J_0$ and $a_+:=\max J_0$.

**Lemma 1.** [proved here, from (1.1), (M1), (M3), (Q3)] Choose $s_1\in(0,1)$ with
(a) $s_1+2L_2s_1^{3/2}<\gamma_0$ and (b) $L_2\,(s_1+2L_2s_1^{3/2})^{1/2}\le\frac12$. Put $r_1:=2L_2s_1^{3/2}$ and
$B_1:=\{\varphi\in C_l':\|\varphi\|\le r_1\}$. Then for every $(s,\alpha)\in[0,s_1]\times J_0$:
1. $H_{s,\alpha}(B_1)\subset B_1$, and $H_{s,\alpha}$ is a $\frac12$-contraction on $B_1$;
2. $H_{s,\alpha}$ maps $B(s):=\{\varphi\in C_l':\|\varphi\|\le2L_2s^{3/2}\}$ into itself. Hence the unique fixed point $\varphi_{s,\alpha}\in B_1$
   satisfies $\|\varphi_{s,\alpha}\|\le2L_2s^{3/2}$, and therefore $\|\rho_{s,\alpha}-1\|\le s+2L_2s^{3/2}$;
3. $\varphi_{0,\alpha}=0$ and $E(0,\alpha)=0$.

*Proof.* Take $\varphi_1,\varphi_2\in B_1$ and $\rho_j=1+s\cos l\theta+\varphi_j$. Then $\|\rho_j-1\|\le s_1+r_1<\gamma_0$.
- **Contraction.** By (1.1), $F_\alpha(\rho_1)-F_\alpha(\rho_2)=dF_\alpha(\varphi_1-\varphi_2)-R$ with $\|R\|\le L_0\sqrt{s_1+r_1}\,\|\varphi_1-\varphi_2\|$. By (M1),
  $dF_\alpha(\varphi_1-\varphi_2)\in C_l'$, so $S_\alpha P\,dF_\alpha(\varphi_1-\varphi_2)=\varphi_1-\varphi_2$. Hence $H(\varphi_1)-H(\varphi_2)=S_\alpha PR$ and
  $\|H(\varphi_1)-H(\varphi_2)\|\le3M_SL_0\sqrt{s_1+r_1}\,\|\varphi_1-\varphi_2\|\le\frac12\|\varphi_1-\varphi_2\|$ by (b).
- **Size of $H(0)$.** $F_\alpha(1)=\cos\alpha-1_{[\alpha]}=0$, since $B_{\delta(\alpha)}=\cos\alpha\,B$. Also $P\,dF_\alpha(\cos l\theta)=0$ by (M1). So
  $H(0)=-S_\alpha P[F_\alpha(1+s\cos l\theta)-F_\alpha(1)-dF_\alpha(s\cos l\theta)]$, and (1.1) with $\Gamma=s$ gives $\|H(0)\|\le L_2s^{3/2}$.
- **Part 1.** $\|H(\varphi)\|\le L_2s^{3/2}+\frac12\|\varphi\|\le L_2s_1^{3/2}+\frac12r_1=r_1$.
- **Part 2.** For $\|\varphi\|\le2L_2s^{3/2}$ (note $2L_2s^{3/2}\le r_1$): $\|H(\varphi)\|\le L_2s^{3/2}+\frac12\cdot2L_2s^{3/2}=2L_2s^{3/2}$. So $H$ has a fixed point in
  the complete set $B(s)$, and by uniqueness in $B_1$ it is $\varphi_{s,\alpha}$.
- **Part 3.** $H_{0,\alpha}(0)=-S_\alpha PF_\alpha(1)=0$. $\square$

Remark. The paper's fixed point (radius $2L(\alpha,l)s^{3/2}$, p. 106) is the same function whenever its ball lies in $B_1$, by
uniqueness. In any case, $\varphi_{s,\alpha}$ above is "the paper's construction with uniform constants". [proved]

---------------------------------------------------------------------------------------------------------------------------

## 3. The parametric Banach fixed point theorem used

**Lemma 2 (uniform contraction principle, quantitative form).** [proved] Let $X$ be a closed subset of a Banach space, $\mathcal P$ a
set, and for each $p\in\mathcal P$ let $H_p:X\to X$ be a $q$-contraction with $q<1$ independent of $p$ and fixed point $x_p$. Then for
all $p,p'\in\mathcal P$,
$$\|x_p-x_{p'}\|\le(1-q)^{-1}\,\|H_p(x_{p'})-x_{p'}\|=(1-q)^{-1}\,\|H_p(x_{p'})-H_{p'}(x_{p'})\| .$$
In particular, if $\mathcal P$ is a topological space and $p\mapsto H_p(x)$ is continuous for each $x$, then $p\mapsto x_p$ is continuous.

*Proof.* $\|x_p-x_{p'}\|=\|H_px_p-x_{p'}\|\le\|H_px_p-H_px_{p'}\|+\|H_px_{p'}-x_{p'}\|\le q\|x_p-x_{p'}\|+\|H_px_{p'}-x_{p'}\|$. $\square$

**Verification of the hypotheses** [proved from Lemma 1]: take $X=B_1$, $\mathcal P=[0,s_1]\times J_0$, $q=\frac12$. Since
$PF_{\alpha''}(1+s''\cos l\theta+\varphi_{s'',\alpha''})=0$, Lemma 2 gives, with $\varphi'':=\varphi_{s'',\alpha''}$,
$$\|\varphi_{s',\alpha'}-\varphi_{s'',\alpha''}\|\le2M_S\big\|P\big[F_{\alpha'}(1+s'\cos l\theta+\varphi'')-F_{\alpha''}(1+s''\cos l\theta+\varphi'')\big]\big\| .\tag{3.1}$$
Consequences:
- (3.1) only requires the *defect* of $\varphi''$ in the $(s',\alpha')$ equation to be small. Continuity of $\alpha\mapsto S_\alpha$ (the paper's
  p. 106–107 argument) is not needed: only the uniform bound $M_S$ enters.
- Mere continuity of the fixed point already follows from (3.1), the paper's Lipschitz continuity of $F_\alpha(\rho)$ in $\alpha$ (Q5), and
  (1.1) in $s$.
- The Lipschitz rates needed for uniqueness of $\alpha(s)$ follow from (3.1) together with Lemma 5 (§6).

---------------------------------------------------------------------------------------------------------------------------

## 4. Lipschitz regularity of the fixed points

**Lemma 3 (radial functions of convex bodies).** [proved] Let $Q$ be a compact convex set with $rB\subset Q\subset RB$, $0<r\le R$. Then
$\rho_Q$ is Lipschitz with $\mathrm{Lip}(\rho_Q)\le R\sqrt{R^2/r^2-1}$.

*Proof.* Fix $\varphi_1$ and $x_1=\rho_Q(\varphi_1)e(\varphi_1)\in\partial Q$. Let $n$ be an outer unit normal of a supporting line at $x_1$, so
$\langle y,n\rangle\le\langle x_1,n\rangle$ for all $y\in Q$.
- Since $rB\subset Q$, $\langle x_1,n\rangle\ge r>0$. So $n=e(\varphi_1+\psi)$ with $|\psi|<\pi/2$ and $\cos\psi=\langle x_1,n\rangle/|x_1|\ge r/R$, i.e.
  $|\tan\psi|\le\tau_0:=\sqrt{R^2/r^2-1}$.
- Take $y=\rho_Q(\varphi_2)e(\varphi_2)$ with $\Delta:=|\varphi_2-\varphi_1|$ so small that $\cos\Delta-\tau_0\sin\Delta>0$. Since
  $\cos(\varphi_2-\varphi_1-\psi)=\cos\psi\,[\cos(\varphi_2-\varphi_1)+\sin(\varphi_2-\varphi_1)\tan\psi]\ge\cos\psi\,(\cos\Delta-\tau_0\sin\Delta)$, the support
  inequality gives $\rho_Q(\varphi_2)\le\rho_Q(\varphi_1)/(\cos\Delta-\tau_0\sin\Delta)$.
- Hence $\rho_Q(\varphi_2)-\rho_Q(\varphi_1)\le R\,q(\Delta)$ with $q(\Delta):=\frac{1-\cos\Delta+\tau_0\sin\Delta}{\cos\Delta-\tau_0\sin\Delta}$. Exchanging $\varphi_1$ and
  $\varphi_2$ gives the same bound for $\rho_Q(\varphi_1)-\rho_Q(\varphi_2)$.
- For arbitrary $\varphi_1<\varphi_2$, split $[\varphi_1,\varphi_2]$ into $n$ equal steps and sum: $|\rho_Q(\varphi_2)-\rho_Q(\varphi_1)|\le nRq(\frac{\varphi_2-\varphi_1}n)$.
  This tends to $R\tau_0(\varphi_2-\varphi_1)$ because $q(\Delta)/\Delta\to\tau_0$. $\square$

**Lemma 4 (fixed points are $C\sqrt s$-Lipschitz).** [proved, from Lemma 1, (Q1), (1.1), Lemma 3] There are $s_2\in(0,s_1]$ and $C_E,C_\Lambda$
such that for all $s\in[0,s_2]$ and $\alpha\in J_0$:
$$\|\rho_{s,\alpha}-1\|\le2s,\qquad|E(s,\alpha)|\le C_Es,\qquad\mathrm{Lip}(\rho_{s,\alpha})\le C_\Lambda\sqrt s .$$

*Proof.* Choose $s_2\le s_1$ so small that $2L_2s_2^{1/2}\le1$, $L_0\sqrt{2s_2}\le1$ and $18\kappa s_2\le\cos a_+$, where $\kappa:=\pi/\sin a_-$.
The last condition gives $\kappa\Gamma\le\cos a_+/4$ and $3\kappa\Gamma/\cos a_+\le\frac13$ for $\Gamma\le2s_2$. Let $\rho:=\rho_{s,\alpha}$ and
$\Gamma:=\|\rho-1\|\le s+2L_2s^{3/2}\le2s$.
- **Size of $E$.** $|E|=|\Pi_lF_\alpha(\rho)|\le\frac4\pi\|F_\alpha(\rho)-F_\alpha(1)\|\le\frac4\pi(\|dF_\alpha\|+L_0\sqrt\Gamma)\Gamma\le C_Es$ by (1.1) and (M2).
- **Fixed-point identity.** $F_\alpha(\rho)=E\cos l\theta$ means
  $$\cos\alpha\;\rho=\rho_{[\alpha]}+E\cos l\theta .\tag{4.1}$$
- **Lipschitz bound for $\rho_{[\alpha]}$.** By (Q1) and its consequence, $t_-B\subset K_{[\alpha]}\subset t_+B$ with
  $|t_\pm-\cos\alpha|\le\kappa\Gamma$. (The hypothesis of (Q1) holds because $\pi\Gamma(1+\Gamma)/(2\sin\alpha)\le\kappa\Gamma<\cos\alpha$.) Moreover
  $K_{[\alpha]}$ is convex.
  With $R=t_+$, $r=t_-$ and $c=\cos\alpha\ge\cos a_+$:
  - $R/r\le(c+\kappa\Gamma)/(c-\kappa\Gamma)\le1+\frac{8\kappa\Gamma}{3c}$;
  - hence $R^2/r^2-1\le7\kappa\Gamma/\cos a_+$ once $3\kappa\Gamma/\cos a_+\le\frac13$;
  - by Lemma 3, $\mathrm{Lip}(\rho_{[\alpha]})\le2\sqrt{7\kappa\Gamma/\cos a_+}$.
- **Conclusion.** By (4.1), $\mathrm{Lip}(\rho)\le\big(2\sqrt{14\kappa s/\cos a_+}+lC_Es\big)/\cos a_+\le C_\Lambda\sqrt s$ for $s\le s_2$. $\square$

Remark. Lemma 4 holds for every $\alpha\in J_0$, not only at $\alpha=\alpha(s)$, because (4.1) holds for every fixed point. There is no
circularity: Lemma 3 uses only the convexity of the floating body, not Lemma 5. [proved]

---------------------------------------------------------------------------------------------------------------------------

## 5. The mixed lemma (new)

**Lemma 5.** [proved §5.1–5.6; uses only (Q1) from the paper] Let $I=[a_-,a_+]\subset(0,\pi/2)$ be compact. There exist
$\Gamma_0=\Gamma_0(I)\in(0,\frac14]$, $\Lambda_0=\Lambda_0(I)>0$ and $C_5=C_5(I)$ such that the following holds. Let $\rho$ be Lipschitz on $\mathbb R/2\pi\mathbb Z$
with $\|\rho-1\|\le\Gamma\le\Gamma_0$ and $\mathrm{Lip}(\rho)\le\Lambda\le\Lambda_0$, and let $K$ be its star body. Then for all $\alpha',\alpha''\in I$,
$$\Big\|\rho_{[\alpha']}-\rho_{[\alpha'']}-(\cos\alpha'-\cos\alpha'')-(T_{\alpha'}-T_{\alpha''})(\rho-1)\Big\|\le C_5\,\Gamma(\Gamma+\Lambda)\,|\alpha'-\alpha''| .$$

**Constants.**
- $\kappa:=\pi/\sin a_-$, $C_w:=2(1+2\kappa)/\sin(a_-/2)$, $w:=C_w\Gamma$, $c_g:=\frac14\sin(a_-/2)$, $\Lambda_0:=\frac12\sin(a_-/2)$.
- $\Gamma_0$ is small enough that: $C_w\Gamma_0\le\min(\frac{a_-}2,\frac{\pi/2-a_+}2)$; $\kappa\Gamma_0\le\frac18\cos a_+$; and the finitely many explicit
  smallness conditions in §5.2–5.5 hold. Each of these is of the form "a fixed multiple of $\Gamma_0$ is at most a fixed positive
  number depending on $I$".
- In this section, $O(X)$ denotes a quantity bounded by $C(I)\,X$.

Write $A(\theta,t):=\mathrm{vol}_2(K\cap W^+(\theta,t))$ and $g_\theta(\varphi):=\rho(\varphi)\cos(\varphi-\theta)$.

### 5.1 Single-chord structure

**Claim 5.1.** Let $\alpha\in I$, $\theta\in\mathbb R$ and $|t-\cos\alpha|\le2\kappa\Gamma$. Then
$$\{\varphi\in(\theta-\tfrac\pi2,\theta+\tfrac\pi2):\ g_\theta(\varphi)\ge t\}=[\varphi_-,\varphi_+],\qquad|\varphi_\pm-(\theta\pm\alpha)|<w .$$
Moreover $K\cap\{\langle x,e(\theta)\rangle=t\}$ is the segment with endpoints $\rho(\varphi_\pm)e(\varphi_\pm)$. Its length is
$$\ell(\theta,t)=\sqrt{\rho_+^2-t^2}+\sqrt{\rho_-^2-t^2},\qquad\rho_\pm:=\rho(\varphi_\pm),$$
and $(\theta,t)\mapsto\varphi_\pm(\theta,t)$ is continuous.

*Proof.*
- **Windows.** On $W_+:=[\theta+\alpha-w,\theta+\alpha+w]$ we have $\varphi-\theta\in[a_-/2,\pi/2)$ by the choice of $\Gamma_0$, so
  $\sin(\varphi-\theta)\ge\sin(a_-/2)$. The function $g_\theta$ is Lipschitz with
  $g_\theta'=\rho'\cos(\varphi-\theta)-\rho\sin(\varphi-\theta)\le\Lambda-\frac34\sin(a_-/2)\le-c_g$ a.e. Hence
  $g_\theta(\varphi)-g_\theta(\tilde\varphi)\le-c_g(\varphi-\tilde\varphi)$ for $\varphi>\tilde\varphi$ in $W_+$. Symmetrically, $g_\theta$ increases at rate $\ge c_g$ on
  $W_-:=[\theta-\alpha-w,\theta-\alpha+w]$.
- **Middle.** If $|\varphi-\theta|\le\alpha-w$, then by the mean value theorem $\cos(\alpha-w)-\cos\alpha\ge w\sin(\alpha-w)\ge w\sin(a_-/2)$. So
  $g_\theta\ge(1-\Gamma)\cos(\alpha-w)\ge\cos\alpha+2(1+2\kappa)\Gamma-\Gamma>\cos\alpha+2\kappa\Gamma\ge t$.
- **Outside.** If $\alpha+w\le|\varphi-\theta|<\pi/2$, then $\cos(\alpha+w)\le\cos\alpha-w\sin\alpha\le\cos\alpha-w\sin(a_-/2)$. So
  $g_\theta\le\cos(\alpha+w)+\Gamma<\cos\alpha-2\kappa\Gamma\le t$.
- **Endpoints.** On $W_+$, $g_\theta$ therefore drops strictly from a value $>t$ to a value $<t$, so it has a unique crossing $\varphi_+$. The same
  holds on $W_-$. This proves the first assertion.
- **The chord.** A point $x$ of the line $\{\langle x,e(\theta)\rangle=t\}$ (with $t>0$) has polar angle $\varphi\in(\theta-\frac\pi2,\theta+\frac\pi2)$ and
  $|x|=t/\cos(\varphi-\theta)$. So $x\in K$ iff $g_\theta(\varphi)\ge t$. The coordinate $u=t\tan(\varphi-\theta)$ along $e(\theta+\frac\pi2)$ is increasing in $\varphi$.
  At the endpoints, $t=\rho_\pm\cos(\varphi_\pm-\theta)$, so $u_\pm=\rho_\pm\sin(\varphi_\pm-\theta)$ and $u_\pm=\pm\sqrt{\rho_\pm^2-t^2}$.
- **Continuity.** Any limit point of $\varphi_+(\theta_n,t_n)$ as $(\theta_n,t_n)\to(\theta,t)$ is a crossing of $g_\theta=t$ in $W_+$, hence equals $\varphi_+(\theta,t)$. $\square$

### 5.2 $C^1$ structure of the area and of the level

**Claim 5.2.** Fix $\alpha\in I$ and let $U_\alpha:=\{(\theta,t):|t-\cos\alpha|<2\kappa\Gamma\}$.
- (a) $A\in C^1(U_\alpha)$, with $\partial_tA=-\ell(\theta,t)$ and $\partial_\theta A=\frac12(\rho_+^2-\rho_-^2)$.
- (b) $|t_\rho(\theta,\delta(\alpha))-\cos\alpha|\le\kappa\Gamma$ for all $\theta$. Near each $(\theta,\delta(\alpha))$ the level $t_\rho$ is $C^1$ in $(\theta,\delta)$, with
  $$\partial_\theta t_\rho=\frac{\rho_+^2-\rho_-^2}{2\ell},\qquad\partial_\delta t_\rho=-\frac1\ell\qquad(\text{evaluated at }t=t_\rho(\theta,\delta)).$$
  In particular $\delta\mapsto t_\rho(\theta,\delta)$ is $C^1$ on $\delta(I)$, and $|\partial_\theta t_\rho(\theta,\delta(\alpha))|\le C_1\Gamma$ with $C_1:=3/\sin a_-$.

*Proof.*
- **Lower bound on $\ell$.** On $U_\alpha$, $\ell\ge2\sqrt{(1-\Gamma)^2-(\cos\alpha+2\kappa\Gamma)^2}\ge\sin a_-$ for $\Gamma_0$ small.
- **$\partial_tA$ (Cavalieri).** For $t_1<t_2$ in the same fibre of $U_\alpha$, $A(\theta,t_1)-A(\theta,t_2)=\int_{t_1}^{t_2}\ell(\theta,u)\,du$. The integrand is
  continuous by Claim 5.1, so $\partial_tA=-\ell$, which is jointly continuous.
- **$\partial_\theta A$, polar formula.** For $t>0$, $K\cap W^+(\theta,t)=\{re(\varphi):|\varphi-\theta|<\frac\pi2,\ t\sec(\varphi-\theta)\le r\le\rho(\varphi)\}$. Hence
  $A(\theta,t)=\int h_{\theta,t}(\varphi)\,d\varphi$ with $h_{\theta,t}=\frac12(\rho(\varphi)^2-t^2\sec^2(\varphi-\theta))_+$.
- **$\partial_\theta A$, fixed integration interval.** Fix $(\theta_0,t_0)\in U_\alpha$, put $c':=\frac14(\frac\pi2-a_+)$ and
  $I_0:=[\theta_0-\frac\pi2+c',\theta_0+\frac\pi2-c']$. For $(\theta,t)$ near $(\theta_0,t_0)$ with $|\theta-\theta_0|\le c'$, Claim 5.1 puts the support of
  $h_{\theta,t}$ in $[\theta-\alpha-w,\theta+\alpha+w]\subset I_0$.
- **$\partial_\theta A$, dominated convergence.** On $I_0$, $\partial_\theta\frac12(\rho^2-t^2\sec^2(\varphi-\theta))=t^2\sec^2(\varphi-\theta)\tan(\varphi-\theta)$ is bounded, and
  $x\mapsto x_+$ is 1-Lipschitz. So the difference quotients of $h$ in $\theta$ are uniformly bounded. They converge to
  $t^2\sec^2(\varphi-\theta)\tan(\varphi-\theta)\mathbf 1_{(\varphi_-,\varphi_+)}(\varphi)$ for every $\varphi\notin\{\varphi_-,\varphi_+\}$. Dominated convergence gives
  $\partial_\theta A=\int_{\varphi_-}^{\varphi_+}t^2\sec^2(\varphi-\theta)\tan(\varphi-\theta)\,d\varphi=\frac{t^2}2[\tan^2(\varphi-\theta)]_{\varphi_-}^{\varphi_+}=\frac12(u_+^2-u_-^2)=\frac12(\rho_+^2-\rho_-^2)$,
  which is jointly continuous. This proves (a).
- **(b), location of the level.** (Q1) applies because $\pi\Gamma(1+\Gamma)/(2\sin\alpha)\le\kappa\Gamma<\cos\alpha$. Together with
  $(1-\Gamma)B\subset K\subset(1+\Gamma)B$ it gives $|t_\rho(\theta,\delta(\alpha))-\cos\alpha|\le\kappa\Gamma$.
- **(b), derivatives.** The $C^1$ implicit function theorem applies to $A(\theta,t)-\delta$, since $\partial_tA=-\ell\ne0$. The local solution
  coincides with $t_\rho$ because $A(\theta,\cdot)$ is strictly decreasing.
- **(b), bound on $\partial_\theta t_\rho$.** $|\rho_+^2-\rho_-^2|\le2\Gamma\cdot2(1+\Gamma)$ and $\ell\ge\sin a_-$. $\square$

### 5.3 First-order expansions at fixed $\alpha$

Fix $\alpha\in I$ and $\theta$. Let $t=t_\rho(\theta,\delta(\alpha))=\cos\alpha+\tau$ with $|\tau|\le\kappa\Gamma$. Put $r_\pm:=\rho_\pm-1$ and $r^0_\pm:=\rho(\theta\pm\alpha)-1$.

**(5.3a)** $|r_\pm-r^0_\pm|\le C_w\Lambda\Gamma$. [Because $|\varphi_\pm-(\theta\pm\alpha)|<w$ and $\mathrm{Lip}\rho\le\Lambda$.]

**(5.3b)** $\ell=2\sin\alpha+\dfrac{r_++r_--2\tau\cos\alpha}{\sin\alpha}+O(\Gamma^2)$.
- Write $\rho_\pm^2-t^2=\sin^2\alpha+X_\pm$ with $X_\pm=2r_\pm+r_\pm^2-2\tau\cos\alpha-\tau^2$, so $|X_\pm|\le(3+3\kappa)\Gamma\le\frac12\sin^2a_-$.
- For $a>0$ and $|X|\le a^2/2$: $|\sqrt{a^2+X}-a-\frac X{2a}|\le\frac{X^2}{2a^3}$. (The second derivative of $\sqrt{1+y}$ is at most $0.71$ in
  absolute value for $y\ge-\frac12$.)
- Hence $\sqrt{\rho_\pm^2-t^2}=\sin\alpha+\frac{r_\pm-\tau\cos\alpha}{\sin\alpha}+O(\Gamma^2)$. Add the two.

**(5.3c)** $\tau=T_\alpha(\rho-1)(\theta)+O(\Gamma^2)$.
- **Area formula.** By the polar formula, $A(\theta,t)=\frac12\int_{\varphi_-}^{\varphi_+}\rho^2-\frac{t^2}2[\tan(\varphi-\theta)]_{\varphi_-}^{\varphi_+}=\frac12\int_{\varphi_-}^{\varphi_+}\rho^2-\frac{t\ell}2$.
- **Endpoint offsets.** Let $a_+:=\varphi_+-\theta-\alpha$ and $a_-:=\theta-\alpha-\varphi_-$, so $|a_\pm|<w$.
  - $\frac12\int_{\varphi_-}^{\varphi_+}\rho^2=\alpha+\frac{a_++a_-}2+\int_{\theta-\alpha}^{\theta+\alpha}(\rho-1)+e_1$, where
    $|e_1|\le2w\Gamma+\frac12(2\alpha+2w)\Gamma^2=O(\Gamma^2)$.
  - From $\rho_\pm\cos(\alpha+a_\pm)=t$: $\cos(\alpha+a_\pm)-\cos\alpha=\frac{\tau-r_\pm\cos\alpha}{1+r_\pm}$, and also $=-a_\pm\sin\alpha+O(a_\pm^2)$. Hence
    $a_\pm=-\frac{\tau-r_\pm\cos\alpha}{\sin\alpha}+O(\Gamma^2)$.
- **The chord term.** Using (5.3b), $\frac{t\ell}2=\cos\alpha\sin\alpha+\tau\sin\alpha+\frac{\cos\alpha(r_++r_--2\tau\cos\alpha)}{2\sin\alpha}+O(\Gamma^2)$.
- **Collecting.** The $r_\pm$ terms cancel exactly, and
  $$A(\theta,t)=\delta(\alpha)+\int_{\theta-\alpha}^{\theta+\alpha}(\rho-1)-\tau\,\frac{1+\sin^2\alpha-\cos^2\alpha}{\sin\alpha}+O(\Gamma^2)
  =\delta(\alpha)+\int_{\theta-\alpha}^{\theta+\alpha}(\rho-1)-2\tau\sin\alpha+O(\Gamma^2).$$
  Since $A(\theta,t)=\delta(\alpha)$, this gives (5.3c). (This is the level version of Lemma 2.3; it needs no Lipschitz bound beyond
  Claim 5.1.)

**(5.3d)** $-\dfrac1\ell=\dfrac{d}{d\delta}\Big[\cos\alpha(\delta)+T_{\alpha(\delta)}(\rho-1)(\theta)\Big]_{\delta=\delta(\alpha)}+O(\Gamma(\Gamma+\Lambda))$.
- **Exact side.** Write $\ell=2\sin\alpha+y$ with $|y|=O(\Gamma)\le\frac12\sin\alpha$. Then $|\frac1\ell-\frac1{2\sin\alpha}+\frac y{4\sin^2\alpha}|\le\frac{2y^2}{(2\sin\alpha)^3}$, so
  $$-\frac1\ell=-\frac1{2\sin\alpha}+\frac{r_++r_-}{4\sin^3\alpha}-\frac{\tau\cos\alpha}{2\sin^3\alpha}+O(\Gamma^2).$$
  By (5.3a) and (5.3c), the right side equals
  $-\frac1{2\sin\alpha}+\frac{r^0_++r^0_-}{4\sin^3\alpha}-\frac{\cos\alpha\,T_\alpha(\rho-1)(\theta)}{2\sin^3\alpha}+O(\Gamma^2+\Lambda\Gamma)$.
- **Linear side.** For continuous $f=\rho-1$, use $\frac{d\alpha}{d\delta}=\frac1{2\sin^2\alpha}$ and
  $\frac d{d\alpha}T_\alpha f(\theta)=-\frac{\cos\alpha}{\sin\alpha}T_\alpha f(\theta)+\frac{f(\theta+\alpha)+f(\theta-\alpha)}{2\sin\alpha}$. This gives
  $\frac d{d\delta}[\cos\alpha+T_\alpha f(\theta)]=-\frac1{2\sin\alpha}-\frac{\cos\alpha\,T_\alpha f(\theta)}{2\sin^3\alpha}+\frac{f(\theta+\alpha)+f(\theta-\alpha)}{4\sin^3\alpha}$.
- The two sides agree up to the stated error.

### 5.4 Level functions: the mixed estimate

Let $\alpha''<\alpha'$ in $I$, $\delta^{(\prime)}=\delta(\alpha^{(\prime)})$, and define
$$\Delta(\theta):=t_\rho(\theta,\delta')-t_\rho(\theta,\delta''),\qquad M(\theta):=\cos\alpha'-\cos\alpha''+(T_{\alpha'}-T_{\alpha''})(\rho-1)(\theta).$$
**Claim 5.4.** $|\Delta(\theta)-M(\theta)|\le C\,\Gamma(\Gamma+\Lambda)|\alpha'-\alpha''|$ for all $\theta$.

*Proof.* By Claim 5.2(b), $\delta\mapsto t_\rho(\theta,\delta)$ is $C^1$ on $[\delta'',\delta']$ with derivative $-1/\ell$. The function
$\delta\mapsto\cos\alpha(\delta)+T_{\alpha(\delta)}(\rho-1)(\theta)$ is also $C^1$ there, and its increment over $[\delta'',\delta']$ is $M(\theta)$. Integrate (5.3d),
which holds with a uniform constant for every $\delta=\delta(\alpha)$, $\alpha\in I$, over $[\delta'',\delta']$. Finally use $|\delta'-\delta''|\le2|\alpha'-\alpha''|$.
$\square$

Two further facts about $M$ (with $f=\rho-1$, $\|f\|\le\Gamma$, $\mathrm{Lip}f\le\Lambda$):
- $|M(\theta)|\le C|\alpha'-\alpha''|$, by (M2).
- $|M(\theta)-M(\varphi)|\le C(\Gamma+\Lambda)|\theta-\varphi|\,|\alpha'-\alpha''|$. To see this, write $c(\alpha)=\frac1{2\sin\alpha}$ and
  $$(T_{\alpha'}-T_{\alpha''})f(\theta)=(c(\alpha')-c(\alpha''))\int_{\theta-\alpha'}^{\theta+\alpha'}f+c(\alpha'')\Big(\int_{\theta+\alpha''}^{\theta+\alpha'}f+\int_{\theta-\alpha'}^{\theta-\alpha''}f\Big).$$
  The $\theta$-variation of the first term is at most $C|\alpha'-\alpha''|\cdot2|\theta-\varphi|\Gamma$. That of the bracket is at most
  $2\int_{\alpha''}^{\alpha'}\sup|f(\theta\pm x)-f(\varphi\pm x)|\,dx\le2\Lambda|\theta-\varphi||\alpha'-\alpha''|$.

### 5.5 From levels to radial functions

The radial function of $K_\delta$ is (p. 99)
$$\rho_\delta(\varphi)=\min_{|\theta'-\varphi|<\pi/2}\frac{t_\rho(\theta',\delta)}{\cos(\theta'-\varphi)} .$$
The minimum is attained: the quotient is continuous and tends to $+\infty$ at the ends.

**Claim 5.5 (minimizers are $O(\Gamma)$-close).** For $\alpha\in I$, every minimizer $\theta^*$ for the direction $\varphi$ satisfies
$|\theta^*-\varphi|\le C_2\Gamma$ with $C_2:=\pi^2C_1/\cos a_+$.

*Proof.* Let $d=|\theta'-\varphi|\in(0,\pi/2)$. By Claim 5.2(b), $t(\theta')\ge t(\varphi)-C_1\Gamma d$. Also $1-\cos d\ge2d^2/\pi^2$, and
$t(\varphi)\ge\cos a_+-\kappa\Gamma\ge\frac12\cos a_+$. Hence $t(\theta')-t(\varphi)\cos d\ge t(\varphi)(1-\cos d)-C_1\Gamma d>0$ as soon as $d>C_2\Gamma$. So no
minimizer lies at distance $>C_2\Gamma$. (This improves the paper's $O(\sqrt\Gamma)$ localisation to $O(\Gamma)$ for Lipschitz $\rho$; the
improvement is essential below.) $\square$

**Proof of Lemma 5.** Fix $\varphi$. Let $\theta''$ be a minimizer for $\delta''$ and $\theta'$ a minimizer for $\delta'$. Then
$$\frac{\Delta(\theta')}{\cos(\theta'-\varphi)}\le\rho_{[\alpha']}(\varphi)-\rho_{[\alpha'']}(\varphi)\le\frac{\Delta(\theta'')}{\cos(\theta''-\varphi)} .$$
For $\vartheta\in\{\theta',\theta''\}$ we have $|\vartheta-\varphi|\le C_2\Gamma\le1$, so $0\le\sec(\vartheta-\varphi)-1\le(C_2\Gamma)^2$. Moreover:
- $|\Delta(\vartheta)|\le|M(\vartheta)|+C\Gamma(\Gamma+\Lambda)|\alpha'-\alpha''|\le C|\alpha'-\alpha''|$;
- $|\Delta(\vartheta)-M(\varphi)|\le|\Delta(\vartheta)-M(\vartheta)|+|M(\vartheta)-M(\varphi)|\le C\Gamma(\Gamma+\Lambda)|\alpha'-\alpha''|$, by Claim 5.4 and the variation bound
  (since $|\vartheta-\varphi|\le C_2\Gamma$).

Hence $\Delta(\vartheta)\sec(\vartheta-\varphi)=M(\varphi)+O(\Gamma(\Gamma+\Lambda)|\alpha'-\alpha''|)$ for both $\vartheta$, and the two-sided bound gives Lemma 5 at the
point $\varphi$. $\varphi$ was arbitrary. $\blacksquare$

### 5.6 Remarks on the hypotheses of Lemma 5

- The Lipschitz hypothesis is used in three places:
  - in Claim 5.1, to make the line meet $K$ in a single segment. For a merely continuous $\rho$ with oscillations of size $\Gamma$ on scales
    $\ll\Gamma$, the set $\{g_\theta\ge t\}$ near $\theta\pm\alpha$ can be a union of many intervals, and $\ell(\theta,\cdot)$ can jump;
  - in (5.3a);
  - in the variation bound for $M$ and in Claim 5.5.
- I believe Lemma 5 is false for general continuous $\rho$ in the $C$-ball. Heuristically, $\partial_\delta t=-1/\ell$ then has $O(\Gamma)$
  fluctuations not seen by the linearisation. This is not proved and not needed. [not attempted]
- Lemma 5 is a "$\partial_\alpha$ commutes with quasi-linearisation" statement. It is the precise ingredient missing from the paper's
  sketch (G1).

### 5.7 Numerical check of Lemma 5 [numerical]

Setup: $l=5$, $\alpha',\alpha''=\alpha_5\pm0.01$ with $\alpha_5=1.421666$. The quantities $t_\rho$ and $\rho_{[\alpha]}$ were computed from the exact formulas
$A=\frac12\int_{\varphi_-}^{\varphi_+}\rho^2-\frac{t\ell}2$ and $\rho_\delta=\min t/\cos$, using root finding and adaptive quadrature at tolerance about
$10^{-14}$, at 7 directions $\varphi\in[0,\pi/5]$. The script ran in a scratch session and was not saved. Two test bodies:
- smooth: $\rho=1+\varepsilon(\cos5\theta+\frac12\cos10\theta)$;
- Lipschitz, not $C^1$: $\rho=1+\varepsilon\cdot$(even triangle wave of period $2\pi/5$).

Column definitions:
- "Lemma 5 error" is $\max_\varphi|\rho_{[\alpha']}-\rho_{[\alpha'']}-M|/|\alpha'-\alpha''|$;
- "naive error" is $\max_\varphi|\rho_{[\alpha']}-\rho_{[\alpha'']}-(\cos\alpha'-\cos\alpha'')|/|\alpha'-\alpha''|$.

| body | $\varepsilon$ | Lemma 5 error | naive error | Lemma 5 error $/\varepsilon^2$ | $\max|\theta^*-\varphi|$ |
|---|---|---|---|---|---|
| smooth | 0.00125 | 6.81e-5 | 8.90e-4 | 43.6 | 0.0099 |
| smooth | 0.0025 | 2.69e-4 | 1.78e-3 | 43.1 | 0.0195 |
| smooth | 0.005 | 1.03e-3 | 3.57e-3 | 41.4 | 0.0376 |
| smooth | 0.01 | 3.67e-3 | 7.17e-3 | 36.7 | 0.0781 |
| triangle | 0.00125 | 2.74e-5 | 5.84e-4 | 17.6 | 0.0051 |
| triangle | 0.0025 | 1.10e-4 | 1.18e-3 | 17.6 | 0.0102 |
| triangle | 0.005 | 4.41e-4 | 2.38e-3 | 17.7 | 0.0203 |
| triangle | 0.01 | 1.76e-3 | 5.04e-3 | 17.6 | 0.0406 |

What this shows:
- the Lemma 5 quantity is quadratic in $\varepsilon$;
- the naive increment is linear in $\varepsilon$;
- the minimizer offset is linear (Claim 5.5).

The constants are large because $\cos\alpha_5\approx0.149$ is small: Claim 5.5 has $C_2\propto1/\cos a_+$.

Independent checks at $\varepsilon=0.02$, $\theta=0.3$:
- $\partial_\theta t$: finite difference $-0.0165272290$ vs formula $(\rho_+^2-\rho_-^2)/(2\ell)=-0.0165272289$;
- $\partial_\alpha t$: finite difference $-0.98680945385$ vs formula $-2\sin^2\alpha/\ell=-0.98680945386$.

Transversality values $\mu_l'(\alpha_l)$ (closed form vs finite difference, agreeing to 9 digits):

| $l$ | $\mu_l'(\alpha_l)$ |
|---|---|
| 5 | $-1.65264$ |
| 9 | $-1.66721$ |
| 13 | $-1.67055$ |
| 101 | $-1.67356$ |

These are evidence only.

---------------------------------------------------------------------------------------------------------------------------

## 6. Lipschitz dependence of $\varphi_{s,\alpha}$ and $E(s,\alpha)$; transversality

Let $s_3\in(0,s_2]$ be such that $2s_3\le\Gamma_0(J_0)$, $C_\Lambda\sqrt{s_3}\le\Lambda_0(J_0)$ and $2s_3<\gamma_0$. Then, by Lemma 4, Lemma 5 (with $I=J_0$)
applies to every $\rho_{s,\alpha}$ with $s\le s_3$ and $\alpha\in J_0$. Below, $C$ depends only on $l$ (through $J_0,M_S,L_0,L_2,C_\Lambda,C_5$).

**Proposition 6.** [proved] For all $s,s',s''\in[0,s_3]$ and $\alpha,\alpha',\alpha''\in J_0$, with $\bar s:=\max(s',s'')$:
- (a) $\|\varphi_{s,\alpha'}-\varphi_{s,\alpha''}\|\le C\,s^{3/2}|\alpha'-\alpha''|$;
- (b) $\|\varphi_{s',\alpha}-\varphi_{s'',\alpha}\|\le C\sqrt{\bar s}\,|s'-s''|$;
- (c) $\big|E(s,\alpha')-E(s,\alpha'')-(\mu_l(\alpha')-\mu_l(\alpha''))\,s\big|\le C\,s^{3/2}|\alpha'-\alpha''|$;
- (d) $\big|E(s',\alpha)-E(s'',\alpha)-\mu_l(\alpha)(s'-s'')\big|\le C\sqrt{\bar s}\,|s'-s''|$;
- (e) $|E(s,\alpha)-\mu_l(\alpha)s|\le C s^{3/2}$. This is the paper's estimate (p. 107), re-proved.

Consequently $E$ and $(s,\alpha)\mapsto\varphi_{s,\alpha}\in C_l'$ are jointly Lipschitz on $[0,s_3]\times J_0$, which settles F1 of the ledger.

*Proof.*
- **(a).** Let $\rho'':=\rho_{s,\alpha''}$ and $\varphi'':=\varphi_{s,\alpha''}$.
  - By (3.1) with $s'=s''=s$: $\|\varphi_{s,\alpha'}-\varphi''\|\le2M_S\|P[F_{\alpha'}(\rho'')-F_{\alpha''}(\rho'')]\|$.
  - Decomposition. Since $F_\alpha(\rho)=\cos\alpha\,\rho-\rho_{[\alpha]}$,
    $$F_{\alpha'}(\rho'')-F_{\alpha''}(\rho'')=(dF_{\alpha'}-dF_{\alpha''})(\rho''-1)-\mathfrak M,$$
    $$\mathfrak M:=\rho''_{[\alpha']}-\rho''_{[\alpha'']}-(\cos\alpha'-\cos\alpha'')-(T_{\alpha'}-T_{\alpha''})(\rho''-1).\tag{6.1}$$
    (Expand: $(\cos\alpha'-\cos\alpha'')\rho''=(\cos\alpha'-\cos\alpha'')(\rho''-1)+(\cos\alpha'-\cos\alpha'')$.)
  - The $\mathfrak M$ term. Lemma 4 gives $\|\rho''-1\|\le2s$ and $\mathrm{Lip}\rho''\le C_\Lambda\sqrt s$. So Lemma 5 gives
    $\|\mathfrak M\|\le C_5\cdot2s(2s+C_\Lambda\sqrt s)|\alpha'-\alpha''|\le Cs^{3/2}|\alpha'-\alpha''|$.
  - The linear term. By (M1), $P(dF_{\alpha'}-dF_{\alpha''})(\rho''-1)=P(dF_{\alpha'}-dF_{\alpha''})(s\cos l\theta+\varphi'')=(dF_{\alpha'}-dF_{\alpha''})\varphi''$, whose norm is
    at most $C|\alpha'-\alpha''|\cdot2L_2s^{3/2}$ by (M2) and Lemma 1. With $\|P\|\le3$, (a) follows.
- **(b).** Let $\varphi'':=\varphi_{s'',\alpha}$.
  - By (3.1) with $\alpha'=\alpha''=\alpha$: $\|\varphi_{s',\alpha}-\varphi''\|\le2M_S\|P[F_\alpha(\rho_1)-F_\alpha(\rho_2)]\|$, where $\rho_1:=1+s'\cos l\theta+\varphi''$ and
    $\rho_2:=1+s''\cos l\theta+\varphi''$. Both are within $2\bar s<\gamma_0$ of $1$.
  - By (1.1), $F_\alpha(\rho_1)-F_\alpha(\rho_2)=(s'-s'')dF_\alpha(\cos l\theta)-R$ with $\|R\|\le L_0\sqrt{2\bar s}|s'-s''|$. And $P\,dF_\alpha(\cos l\theta)=0$.
- **(c).** Let $\rho'=\rho_{s,\alpha'}$ and $\rho''=\rho_{s,\alpha''}$. Then
  $E(s,\alpha')-E(s,\alpha'')=\Pi_l[F_{\alpha'}(\rho')-F_{\alpha'}(\rho'')]+\Pi_l[F_{\alpha'}(\rho'')-F_{\alpha''}(\rho'')]$.
  - First term. By (1.1), $F_{\alpha'}(\rho')-F_{\alpha'}(\rho'')=dF_{\alpha'}(\varphi'-\varphi'')-R'$ with $\|R'\|\le L_0\sqrt{2s}\|\varphi'-\varphi''\|$, and
    $\Pi_l\,dF_{\alpha'}(\varphi'-\varphi'')=0$ by (M1). So the first term is at most $\frac4\pi L_0\sqrt{2s}\cdot Cs^{3/2}|\alpha'-\alpha''|$ by (a).
  - Second term. By (6.1) and (M1), it equals $\Pi_l(dF_{\alpha'}-dF_{\alpha''})(s\cos l\theta+\varphi'')-\Pi_l\mathfrak M=(\mu_l(\alpha')-\mu_l(\alpha''))s-\Pi_l\mathfrak M$, with
    $|\Pi_l\mathfrak M|\le\frac4\pi Cs^{3/2}|\alpha'-\alpha''|$.
- **(d).** By (1.1), $F_\alpha(\rho_{s',\alpha})-F_\alpha(\rho_{s'',\alpha})=dF_\alpha(\rho_{s',\alpha}-\rho_{s'',\alpha})-R$. Here:
  - $\Pi_l\,dF_\alpha g=\mu_l(\alpha)\Pi_lg$ for $g\in C_l$, and $\Pi_l(\rho_{s',\alpha}-\rho_{s'',\alpha})=s'-s''$ (since $\Pi_l\varphi=0$ on $C_l'$);
  - $\|R\|\le L_0\sqrt{2\bar s}\,\|\rho_{s',\alpha}-\rho_{s'',\alpha}\|\le L_0\sqrt{2\bar s}(1+C\sqrt{\bar s})|s'-s''|$, by (b).
- **(e).** This is (d) with $s''=0$, since $E(0,\alpha)=0$ (Lemma 1). $\square$

**Transversality** [proved]. Write $\psi(\beta):=\frac l2\sin\frac{2\beta}l-\cos\beta$ on $[0,\frac\pi2]$.
- **Existence and uniqueness of $\beta_l$.** $\psi$ is strictly increasing, with $\psi(0)=-1$ and $\psi(\frac\pi2)=\frac l2\sin\frac\pi l\ge1$. So $\beta_l$ is unique.
- **Identification with the zero of $\mu_l$.** With $\alpha=\frac\pi2-\frac\beta l$ and $l\equiv1\pmod4$: $\sin(l\alpha)=\cos\beta$, $\sin\alpha=\cos\frac\beta l$, $\cos\alpha=\sin\frac\beta l$.
  Hence $\mu_l(\alpha)=\psi(\beta)/(l\cos\frac\beta l)$, and $\mu_l(\alpha_l)=0$.
- **The derivative.** Differentiating directly,
  $$\mu_l'(\alpha)=-\sin\alpha-\frac{\cos l\alpha}{\sin\alpha}+\frac{\sin(l\alpha)\cos\alpha}{l\sin^2\alpha},$$
  and at $\alpha_l$ (where $\sin(l\alpha_l)=l\sin\alpha_l\cos\alpha_l$) this becomes
  $$\mu_l'(\alpha_l)=\frac{\cos2\alpha_l-\cos l\alpha_l}{\sin\alpha_l}=-\frac{\cos(2\beta_l/l)+\sin\beta_l}{\cos(\beta_l/l)}<0 .$$
  The last step uses $\cos2\alpha_l=-\cos\frac{2\beta_l}l$ and $\cos l\alpha_l=\cos(\frac{l\pi}2-\beta_l)=\sin\beta_l$.

This confirms the paper's claim that the crossing at $\alpha_l$ is transversal (p. 104). Numerically $\mu_5'(\alpha_5)=-1.6526$ [numerical].

Set $c_0:=\frac12|\mu_l'(\alpha_l)|$. Choose $\eta\in(0,\eta_0]$ with $\mu_l'\le-c_0$ on $J:=[\alpha_l-\eta,\alpha_l+\eta]$; this is possible since $\mu_l\in C^\infty(0,\pi/2)$.

**Proposition 7 (strict monotonicity; unique zero).** [proved] There is $s_0\in(0,s_3]$ such that for every $s\in(0,s_0]$:
1. $E(s,\alpha')-E(s,\alpha'')\le-\frac{c_0}2\,s\,(\alpha'-\alpha'')$ for $\alpha''<\alpha'$ in $J$;
2. $E(s,\alpha_l-\eta)>0>E(s,\alpha_l+\eta)$;
3. there is exactly one $\alpha(s)\in J$ with $E(s,\alpha(s))=0$; it lies in the interior of $J$ and $|\alpha(s)-\alpha_l|\le\frac{2C}{c_0}\sqrt s$.

*Proof.*
- **Part 1.** By 6(c), $E(s,\alpha')-E(s,\alpha'')\le-c_0s(\alpha'-\alpha'')+Cs^{3/2}(\alpha'-\alpha'')$. Require $C\sqrt{s_0}\le c_0/2$.
- **Part 2.** Since $\mu_l'\le-c_0$ on $J$ and $\mu_l(\alpha_l)=0$: $\mu_l(\alpha_l-\eta)\ge c_0\eta$ and $\mu_l(\alpha_l+\eta)\le-c_0\eta$. By 6(e),
  $E(s,\alpha_l-\eta)\ge c_0\eta s-Cs^{3/2}>0$ and $E(s,\alpha_l+\eta)\le-c_0\eta s+Cs^{3/2}<0$. Require $C\sqrt{s_0}<c_0\eta$.
- **Part 3.** $E(s,\cdot)$ is continuous (by 6(c)) and strictly decreasing, so the intermediate value theorem and Part 2 give a unique
  zero. For the bound: $|E(s,\alpha_l)|\le Cs^{3/2}$ by 6(e), while $|E(s,\alpha)-E(s,\alpha_l)|\ge\frac{c_0}2s|\alpha-\alpha_l|$ by Part 1. $\square$

Prop. 7 is route R1 in "Lipschitz IFT" form. It is exactly what is needed: strict monotonicity in $\alpha$ with a rate uniform in $s$, plus
joint continuity. $C^1$ regularity of $E$ in $\alpha$ is neither proved nor needed. [not attempted]

---------------------------------------------------------------------------------------------------------------------------

## 7. Theorem A: the continuous family

For $s\in(0,s_0]$, let $\alpha(s)$ be as in Prop. 7, and put $\varphi_s:=\varphi_{s,\alpha(s)}$ and $\rho_s:=1+s\cos l\theta+\varphi_s$. Put $\alpha(0):=\alpha_l$ and
$\rho_0:=1$.

**Theorem A.** [proved, from Props. 6–7, Lemma 1, and Lemma 8(i) below] There is $C$ such that:
1. $|\alpha(s')-\alpha(s'')|\le C|s'-s''|/\sqrt{\max(s',s'')}$ for $s',s''\in(0,s_0]$, and $\alpha$ is continuous on $[0,s_0]$;
2. $\|\rho_{s'}-\rho_{s''}\|\le(1+C\sqrt{s_0})|s'-s''|$ for $s',s''\in[0,s_0]$;
3. for $s\in(0,s_0]$, $\rho_s$ is the radial function of a **convex** body $K_s$ with $(K_s)_{\delta(\alpha(s))}=\cos\alpha(s)\,K_s$. Equivalently,
   $K_s^{D}=\cos\alpha(s)K_s$ for the density $D=\delta(\alpha(s))/\mathrm{vol}_2(K_s)$, so $K_s$ is homothetic to its convex body of flotation.
   $K_s$ is invariant under the dihedral group of the regular $l$-gon, **is not an ellipse**, and is not centrally symmetric;
4. $d_H(K_{s'},K_{s''})\le\|\rho_{s'}-\rho_{s''}\|$, so $s\mapsto K_s$ is Lipschitz in the Hausdorff metric, with $K_s\to B$ as $s\to0$.

*Proof.*
- **Part 1.** Let $s'\ge s''>0$, $\alpha'=\alpha(s')$ and $\alpha''=\alpha(s'')$. Then
  $$0=E(s',\alpha')-E(s'',\alpha'')=[E(s',\alpha')-E(s',\alpha'')]+[E(s',\alpha'')-E(s'',\alpha'')].$$
  - The first bracket is at least $\frac{c_0}2s'|\alpha'-\alpha''|$ in absolute value, by Prop. 7.1 (both points lie in $J$).
  - By 6(d), the second bracket is at most $(|\mu_l(\alpha'')|+C\sqrt{s'})|s'-s''|$.
  - $|\mu_l(\alpha'')|\le C|\alpha''-\alpha_l|\le C\sqrt{s''}\le C\sqrt{s'}$ by Prop. 7.3.
  - Hence $|\alpha'-\alpha''|\le C|s'-s''|/\sqrt{s'}$. Continuity at $0$ follows from Prop. 7.3.
- **Part 2.** For $s'\ge s''>0$, Prop. 6(a),(b) and Part 1 give
  $$\|\varphi_{s'}-\varphi_{s''}\|\le\|\varphi_{s',\alpha'}-\varphi_{s',\alpha''}\|+\|\varphi_{s',\alpha''}-\varphi_{s'',\alpha''}\|\le Cs'^{3/2}\frac{|s'-s''|}{\sqrt{s'}}+C\sqrt{s'}|s'-s''|\le C\sqrt{s_0}|s'-s''|.$$
  Add $|s'-s''|\,\|\cos l\theta\|$. For $s''=0$, use $\|\rho_{s'}-1\|\le s'+2L_2s'^{3/2}$ (Lemma 1).
- **Part 3, homothety and convexity.** $F_{\alpha(s)}(\rho_s)=E(s,\alpha(s))\cos l\theta=0$, i.e. $(\rho_s)_{[\alpha(s)]}=\cos\alpha(s)\,\rho_s$. Star bodies are determined by
  their radial functions, so $(K_s)_{\delta(\alpha(s))}=\cos\alpha(s)K_s$. Hence $K_s=(\cos\alpha(s))^{-1}(K_s)_{\delta(\alpha(s))}$ is convex, being a
  dilate of an intersection of half-planes. This is the paper's observation (p. 107).
- **Part 3, symmetry.** $\rho_s\in C_l$, so $K_s$ is invariant under the rotation $R$ by $2\pi/l$ and under $\theta\mapsto-\theta$.
- **Part 3, not an ellipse.** $\Pi_l\rho_s=s\ne0$, since $\Pi_l\cos l\theta=1$ and $\Pi_l\varphi_s=\Pi_l1=0$. So $\rho_s$ is not constant. If $K_s$ were an ellipse:
  - its centre is its centroid, which is fixed by $R$ and hence $0$;
  - so $K_s=\{x^{\mathsf T}Gx\le1\}$ with $G\succ0$, and $RK_s=K_s$ gives $R^{\mathsf T}GR=G$ (a positive definite form is determined by its unit
    ball);
  - Lemma 8(i) then gives $G=cI$, so $K_s$ is a disc centred at $0$ and $\rho_s$ is constant, a contradiction.
- **Part 3, not centrally symmetric.** A centre of symmetry would be the centroid $0$, forcing $\rho_s(\theta+\pi)=\rho_s(\theta)$. But
  $\Pi_l[\rho_s(\cdot+\pi)]=-\Pi_l\rho_s=-s$ because $l$ is odd.
- **Part 4.** Let $x=re(\varphi)\in K_{s'}$. If $r\le\rho_{s''}(\varphi)$, then $x\in K_{s''}$. Otherwise $\rho_{s''}(\varphi)e(\varphi)\in K_{s''}$ is at distance at most
  $\rho_{s'}(\varphi)-\rho_{s''}(\varphi)$. The same holds with the roles exchanged. $\square$

Remark (alternative without Lemma 5). Using only the paper's continuity statement (Q5) and the sign change (Q6), the zero set
$Z=\{(s,\alpha)\in[s_1',s_2']\times J:E=0\}$ is compact and meets every vertical line. Route R2 would then give a connected component of
$Z$ meeting both vertical sides. That is a connected set of solutions, not a continuous selection. I did not pursue this, because
Prop. 7 gives the unique, Lipschitz-continuous selection directly. [not attempted]

---------------------------------------------------------------------------------------------------------------------------

## 8. Affine classes: similarity lemma, frequency-ratio invariant, Theorem B

**Lemma 8.** [proved]
- (i) If $G$ is a real symmetric $2\times2$ matrix and $R_\omega^{\mathsf T}GR_\omega=G$ for a rotation $R_\omega$ with $\omega\notin\pi\mathbb Z$, then $G=cI$.
- (ii) Let $l\ge3$ and let $K_1,K_2\subset\mathbb R^2$ be compact with nonempty interior, each invariant under the rotation $R=R_{2\pi/l}$ about
  $0$. If $T(x)=Mx+b$ is an affine bijection with $T(K_1)=K_2$, then $b=0$ and $M=\lambda U$ with $\lambda>0$ and $U\in O(2)$. That is, $T$ is a linear
  similarity (a rotation or a reflection, composed with a dilation).

*Proof of (i).* Write $G=cI+N$ with $N=\begin{pmatrix}p&q\\q&-p\end{pmatrix}$. Then
$x^{\mathsf T}Nx=p(x_1^2-x_2^2)+2qx_1x_2=\mathrm{Re}\big((p-iq)(x_1+ix_2)^2\big)$. Hence $R_\omega^{\mathsf T}NR_\omega$ corresponds to $(p-iq)e^{2i\omega}$.
Invariance gives $(p-iq)(e^{2i\omega}-1)=0$, so $p=q=0$, because $e^{2i\omega}\ne1$.

*Proof of (ii).*
- **Centroid.** For $g(K):=\mathrm{vol}(K)^{-1}\int_Ky\,dy$, the change of variables $y=Tx$ gives $g(TK)=Tg(K)$. From $RK_i=K_i$ we get
  $g(K_i)=Rg(K_i)$. Since $R-I$ is invertible, $g(K_i)=0$. Hence $b=T(0)=T(g(K_1))=g(K_2)=0$.
- **Inertia.** Let $\Theta(K):=\int_Kyy^{\mathsf T}dy$, which is positive definite. In the paper's notation (p. 101), $I_K(x)=x^{\mathsf T}\Theta(K)x$, and
  "isotropic position" means $\Theta\propto I$. The change of variables gives $\Theta(MK)=|\det M|\,M\Theta(K)M^{\mathsf T}$ (paper: $I_{SK}(x)=|\det S|I_K(S^*x)$).
- **Isotropy is automatic.** $RK_i=K_i$ gives $R\Theta(K_i)R^{\mathsf T}=\Theta(K_i)$, so by (i) with $\omega=2\pi/l\notin\pi\mathbb Z$, $\Theta(K_i)=c_iI$ with $c_i>0$.
- **Conclusion.** $c_2I=|\det M|c_1MM^{\mathsf T}$. So $MM^{\mathsf T}=\lambda^2I$ with $\lambda^2=c_2/(c_1|\det M|)$, and $U:=M/\lambda\in O(2)$. $\square$

This makes rigorous the paper's sentence (p. 107): "the only chance to map it affinely to another $K_{s'}$ … is to use a combination of
rotation and dilation". Reflections must be added to the list, and the isotropy is a consequence of the $l$-fold symmetry. Answer to
F2: **the claim is true, with "similarity (possibly orientation-reversing)" in place of "rotation and dilation"**.

**Definition (frequency-ratio invariant).** Let $K$ be star-shaped with respect to its centroid $g(K)\in\mathrm{int}K$, and let $\rho^g_K$ be its
continuous radial function about $g(K)$. Put
$$\hat c_k(K):=\frac1{2\pi}\int_0^{2\pi}\rho^g_K(\theta)e^{-ik\theta}d\theta,\qquad N_l(K):=\frac{2|\hat c_l(K)|}{\hat c_0(K)} .$$
Here $2|\hat c_l|$ is the amplitude (sup norm) of the $l$-th Fourier component $2\,\mathrm{Re}(\hat c_le^{il\theta})$ of $\rho^g_K$, and $\hat c_0$ is the
$0$-th component. This is the paper's "ratio of the total size of the component of $\rho$ at the $l$-th frequency to the size of the
component at the $0$-th frequency".

**Lemma 9.** [proved]
- (a) $N_l(\sigma K)=N_l(K)$ for every similarity $\sigma(x)=\lambda Ux+b$ with $\lambda>0$ and $U\in O(2)$.
- (b) For $s\in(0,s_0]$: $g(K_s)=0$ and $N_l(K_s)=\dfrac s{1+m_s}$, where $m_s:=\frac1{2\pi}\int_0^{2\pi}\varphi_s$ and $|m_s|\le2L_2s^{3/2}$.
- (c) After possibly decreasing $s_0$: the function $\nu(s):=N_l(K_s)$ is Lipschitz and strictly increasing on $(0,s_0]$, and $\nu(s)\to0$ as $s\to0$.
  Hence $\nu$ is injective and $\nu((0,s_0])=(0,\nu(s_0)]$.

*Proof.*
- **(a), radial function of the image.** $g(\sigma K)=\sigma(g(K))$ and $\sigma K-\sigma(g)=\lambda U(K-g)$. Hence
  $\rho^g_{\sigma K}(\theta)=\lambda\rho^g_K(\theta-\omega)$ if $U$ is the rotation by $\omega$, and $\rho^g_{\sigma K}(\theta)=\lambda\rho^g_K(2\omega-\theta)$ if $U$ is the reflection in the
  line of angle $\omega$.
- **(a), Fourier coefficients.** $\hat c_k$ transforms into $\lambda e^{-ik\omega}\hat c_k$ in the first case and into $\lambda e^{-2ik\omega}\overline{\hat c_k}$ in the second
  (because $\rho$ is real). So $|\hat c_l|$ and $\hat c_0$ are both multiplied by $\lambda$.
- **(b).** $g(K_s)=0$ by Lemma 8(ii)'s centroid argument. The function $\rho_s=1+s\cos l\theta+\varphi_s$ is even, so $2|\hat c_l|=|\Pi_l\rho_s|=s$ (using
  $\Pi_l\varphi_s=0$), and $\hat c_0=1+m_s$. Finally $|m_s|\le\|\varphi_s\|\le2L_2s^{3/2}$ by Lemma 1.
- **(c).** From the proof of Theorem A.2, $|m_{s'}-m_{s''}|\le\|\varphi_{s'}-\varphi_{s''}\|\le C\sqrt{s_0}|s'-s''|$. For $s''<s'$,
  $$\nu(s')-\nu(s'')=\frac{(s'-s'')(1+m_{s'})-s'(m_{s'}-m_{s''})}{(1+m_{s'})(1+m_{s''})}\ \ge\ (s'-s'')\,\frac{1-2L_2s_0^{3/2}-Cs_0^{3/2}}{(1+2L_2s_0^{3/2})^2}>0$$
  for $s_0$ small. Continuity, monotonicity and $\nu(0+)=0$ give the image. $\square$

**Theorem B.** [proved, from Lemma 8, Lemma 9 and Theorem A] For $s'\ne s''$ in $(0,s_0]$, $K_{s'}$ and $K_{s''}$ are not affinely equivalent. Hence
$\{K_s\}_{s\in(0,s_0]}$ is a Lipschitz-continuous family of pairwise affinely non-equivalent, convex, non-elliptic bodies, each homothetic to
its convex body of flotation. In particular, the set of affine classes has the cardinality of the continuum.

*Proof.* Suppose $T(K_{s'})=K_{s''}$ with $T$ affine. Both bodies are $R_{2\pi/l}$-invariant (with $l\ge5$), so by Lemma 8(ii) $T=\lambda U$. By Lemma 9(a),
$\nu(s')=\nu(s'')$, and by Lemma 9(c), $s'=s''$. $\square$

Remark (robust weak form). Even without the Lipschitz control in Lemma 9(c), Lemma 9(b) and mere continuity of $s\mapsto\varphi_s$ give
$\nu(s)\in[s/(1+Cs^{3/2}),\,s/(1-Cs^{3/2})]$ with $\nu$ continuous. So $\nu((0,s_0])\supset(0,\nu(s_0)]$, and there are continuum many affine classes.
This also reproves the paper's "differing 10 times" statement: any ratio $s'/s''>(1+Cs_0^{3/2})/(1-Cs_0^{3/2})$ suffices. [proved]

---------------------------------------------------------------------------------------------------------------------------

## 9. Audit guide: the load-bearing steps, and what is *not* claimed

Load-bearing steps, in order of risk (my own assessment):
1. **Lemma 5, Claim 5.2** (§5.2).
   - Differentiation of $A=\int h_{\theta,t}$ in $\theta$ with $h=\frac12(\cdot)_+$: the domination is uniform on the fixed interval $I_0$, and the
     exceptional set is $\{\varphi_\pm\}$.
   - The $C^1$ implicit function theorem for $t_\rho(\theta,\delta)$.
   - Check that the interval $[\delta'',\delta']$ is covered, i.e. that for every intermediate $\delta=\delta(\alpha)$ the level lies in $U_{\alpha}$. This is
     (Q1) applied at that $\alpha$.
2. **Expansion (5.3c)**: the exact cancellation of the $r_\pm$ terms, which is what makes $\tau-T_\alpha(\rho-1)=O(\Gamma^2)$ hold without (5.3a).
3. **Claim 5.5**: the $O(\Gamma)$ localisation of minimizers. It uses $|\partial_\theta t_\rho|\le C_1\Gamma$, valid for all $\theta$, and is the step where the
   paper's $O(\sqrt\Gamma)$ would not suffice (it would give an $O(\Gamma)$ error).
4. **Lemma 4**:
   - the identity (4.1) holds at every fixed point, for every $\alpha\in J_0$;
   - $t_-B\subset K_{[\alpha]}\subset t_+B$ (Q1);
   - Lemma 3 gives $\mathrm{Lip}=O(\sqrt\Gamma)$. This rate is crude but sufficient, since Lemma 5 then gives $\Gamma(\Gamma+\Lambda)=O(s^{3/2})$.
5. **(3.1)**: both fixed points lie in the common ball $B_1$, on which every $H_{s,\alpha}$ is a $\frac12$-contraction (Lemma 1).
6. **Dependence on (Q2)**: Lemma 2.3 of the paper enters through (1.1) only. It is used in Lemma 1, Lemma 4 and Prop. 6(b)–(e). Prop. 6(a)
   and the $\alpha$-monotonicity (Prop. 7.1) also go through Lemma 5, which is self-contained apart from (Q1).
7. **Constants depend on $l$.**
   - Example: (Q1) needs $\kappa\Gamma<\cos\alpha$, and $\cos\alpha_l=\sin(\beta_l/l)\approx0.149$ for $l=5$.
   - Example: $\sec^2$-type constants in §5 grow with $l$.
   - Nothing is claimed uniformly in $l$.

Not claimed:
- that $E$ is $C^1$ in $\alpha$ [not attempted];
- (Fréchet) differentiability of $\rho\mapsto\rho_\delta$ on $C$ [not attempted];
- analyticity or smoothness of $s\mapsto K_s$ or of $\partial K_s$ [not attempted];
- uniformity of $s_0$ in $l$ [not attempted];
- that Lemma 5 fails for non-Lipschitz $\rho$ (heuristic only, §5.6) [not attempted].

---------------------------------------------------------------------------------------------------------------------------

## 10. Claim ledger (Constructor A)

| id | claim | tag | where |
|---|---|---|---|
| A0 | Lemma 2.3, Claim 2.1, Claim 4.1, Claim 4.2 of the paper are correct (constants uniform near $\alpha_l$) | [paper, re-checked] | §1.3 |
| A1 | Uniform contraction on a fixed ball $B_1$ for all $(s,\alpha)\in[0,s_1]\times J_0$; $\|\varphi_{s,\alpha}\|\le2L_2s^{3/2}$ | [proved] | §2 L1 |
| A2 | Quantitative uniform contraction principle (3.1) | [proved] | §3 L2 |
| A3 | Radial function of a convex $Q$, $rB\subset Q\subset RB$, is $R\sqrt{R^2/r^2-1}$-Lipschitz | [proved] | §4 L3 |
| A4 | $\mathrm{Lip}(\rho_{s,\alpha})\le C\sqrt s$, $|E(s,\alpha)|\le Cs$ | [proved] | §4 L4 |
| A5 | Mixed lemma: $\alpha$-increment of $\rho\mapsto\rho_{[\alpha]}$ is quasi-linear with error $C\Gamma(\Gamma+\Lambda)|\Delta\alpha|$ for Lipschitz $\rho$ | [proved] | §5 L5 |
| A5n | A5 scales as $\varepsilon^2$ on smooth and Lipschitz test bodies in $C_5$ | [numerical] | §5.7 |
| A6 | $(s,\alpha)\mapsto\varphi_{s,\alpha}$, $E(s,\alpha)$ jointly Lipschitz; $E=\mu_ls+O(s^{3/2})$ (F1) | [proved] | §6 P6 |
| A7 | $\mu_l'(\alpha_l)=-(\cos\frac{2\beta_l}l+\sin\beta_l)/\cos\frac{\beta_l}l<0$ (transversality) | [proved] | §6 |
| A8 | $E(s,\cdot)$ strictly decreasing on $J$ with rate $\frac{c_0}2s$; unique zero $\alpha(s)$, $|\alpha(s)-\alpha_l|\le C\sqrt s$ | [proved] | §6 P7 |
| A9 | $\alpha(\cdot)$ locally Lipschitz on $(0,s_0]$; $s\mapsto\rho_s$ Lipschitz into $C_l$; $K_s$ Hausdorff-Lipschitz (F4, R1 form) | [proved] | §7 Thm A |
| A10 | $K_s$ convex, homothetic to $(K_s)_{\delta(\alpha(s))}$ with ratio $\cos\alpha(s)$, not an ellipse, not centrally symmetric | [proved] | §7 Thm A |
| A11 | Affine map between two $R_{2\pi/l}$-invariant bodies ($l\ge3$) is a linear similarity (F2; paper's claim corrected to include reflections) | [proved] | §8 L8 |
| A12 | $N_l$ is similarity-invariant; $N_l(K_s)=s/(1+m_s)$, continuous and strictly increasing (F3) | [proved] | §8 L9 |
| A13 | $K_s$, $s\in(0,s_0]$, pairwise affinely non-equivalent (F4, strong form) | [proved] | §8 Thm B |
| A14 | $E$ is $C^1$ in $\alpha$ (literal R1 hypothesis) | [not attempted; replaced by A8] | §6, §9 |
| A15 | Paper's §4 leaves uniqueness/continuity of $\alpha(s)$ open (G1); affine paragraph incomplete (G2) | [proved: precise identification] | §1.3 |

All [proved] tags are constructor-level. Per `ROLES.md`, none of A1–A13 counts as proved until a hostile audit and a blind
reconstruction both rate it VALID. The minimal statements a blind reconstructor should be given are Lemma 4, Lemma 5 and Prop. 7.


## Post-audit fixes (applied by the coordinator, 2026-12-06 00:30 PT, from audit_hostile_A.md, verdict VALID WITH FIXES)
- F1: in Claim 5.2 shrink the θ-neighbourhood to c′/2 (the domination statement then holds on the whole neighbourhood; conclusion unchanged).
- F2: in Claim 5.1 ("Middle") replace the displayed step by
  (1−Γ)cos(α−w) ≥ (1−Γ)(cos α + 2(1+2κ)Γ) ≥ cos α + (1+4κ)Γ − 2(1+2κ)Γ² > cos α + 2κΓ, valid for every Γ < 1/2, hence under Γ₀ ≤ 1/4.
- F3: rename the endpoint offsets a± of §5.3(c) to b± (they clashed with the endpoints of I = [a−, a+]).
- F4: §5.7 numerics (evidence only): use full-grid sups (256-point grid: 1.061·10⁻³ = 42.4ε² at ε = 0.005, 4.088·10⁻³ = 40.9ε² at
  ε = 0.01); the ε² scaling stands.
