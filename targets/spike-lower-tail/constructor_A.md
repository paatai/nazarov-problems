Curated by Paata Ivanisvili

# N095, twelfth pass, rank 1: high-frequency spectral spikes and the nodal hole probability (constructor A)

**STATUS: PROVED** — Theorem S (a)–(d) is proved in full (§§2–9), with the exact versions of all cited theorems; the stretch (e)
is proved (§10: for $\kappa>0$ and $C^2$ paths, $\log R$ is replaced by $\log(2+|\lambda_0|)$), using Lemmas 8.1–8.3 of
`targets/ns09-lower-tail/constructor_A.md` (audited there). Consequence (Corollary 10.1): for $m\ge2$, $C^2$ paths,
$(\rho1)$–$(\rho3)$ and $S$ convex with $0\in S$, a lower tail at speed $R^m$ forces $\rho=p\,d\lambda$ with $p\in L^\infty_{\rm loc}$
and $p(\lambda)\le C\log(2+|\lambda|)$. Literature (§11): new as far as we can tell; the mechanism is credited to
Feldheim–Feldheim–Lakshmi Priya, Proposition 1.1 ($m=1$), and to sheet item (18).

Checkpoint log (PT, from `TZ=America/Los_Angeles date`):
- 10:21 start; read `targets/ROLES.md`, the Rank 1 section and reserve R2 of `targets/TWELFTH_PASS_CANDIDATES.md`, the N095
  sheet (items (16)–(18), (20), credits, "Still open"), `targets/ns09-lower-tail/constructor_A.md` §8 (Lemmas 8.1–8.3,
  Theorem 4) and §3 (Lemmas 3.1–3.2), `targets/ns09-lower-tail/AUDIT.md` (fixes F1–F9, V2-1–V2-6),
  `targets/rm-lower-tail/constructor_A.md` §10 (Proposition D).
- 10:27 third-party sources downloaded to `/tmp/spikeA/` (NS16 arXiv:1507.02017; Lakshmi Priya arXiv:2012.10302v1; Hegde
  arXiv:2612.12353v1; Feldheim–Feldheim–Muirhead arXiv:2605.20587; Kurlberg–Wigman arXiv:1406.7449 and arXiv:1707.00766).
- 10:35 checkpoint: §§1–6 written.
- 10:50 checkpoint: §7 (b), §8 (c), (c$'$), §9 (d) and §10 (e) written; hypotheses of NS16 App. C.2/C.3, Lakshmi Priya
  Theorems 1.6/1.8 and her definition (13) of $N_r$, and Hegde Theorem 1.3 re-checked against the sources in `/tmp/spikeA/`.
- 10:58 complete version: §§11–13 written; self-check of §§2–10 (Remark 6.2(iii) corrected, Remark 6.2(v) on uniformity in
  $\rho$ added); bibitems re-checked against Crossref; numerical sanity checks in `code_A/` (ledger N1); §13 adjusted to the
  current sheet, which now has items (1)–(22).

---

## 0. Conventions

- $m\ge2$ unless stated otherwise. $F$ is a centred stationary Gaussian field on $\mathbb R^m$ with continuous covariance
  $K(x)=\mathbb E F(x)F(0)=\int e^{i\lambda\cdot x}\,d\rho(\lambda)$; $\rho$ is a finite symmetric Borel measure (Bochner).
  This is the convention of Hegde (arXiv:2612.12353, §1) and of Lakshmi Priya (arXiv:2012.10302: her plane waves satisfy
  $\Delta F+F=0$, Remark 1.4). NS16 write $e^{2\pi i\lambda\cdot x}$; in their convention replace $\rho(B(\lambda,r))$ by
  $\rho_{NS}(B(\lambda/2\pi,r/2\pi))$. All statements below are insensitive to this: only $c$ and the threshold $|\lambda|\ge1$
  change, and any fixed positive threshold works (Remark 6.2(iii)).
- $M_j:=\int|\lambda|^jd\rho(\lambda)$. The standing moment hypothesis is $M_{2+2a}<\infty$ for some $a>0$; put
  $b:=\min(a,1)$. NS16's $(\rho1)$ is $M_4<\infty$, so $(\rho1)$ gives the hypothesis with $a=1$.
- $S\subset\mathbb R^m$ is a non-empty bounded open set (not necessarily convex, not necessarily containing $0$);
  $\rho_S:=\sup_{x\in S}|x|<\infty$; $K_R:=\overline{RS}\subset\overline{B(0,R\rho_S)}$.
- $Z(f)=f^{-1}(0)$; $N_S(R;f)$ is the number of connected components of $Z(f)$ contained in $RS$ (NS16, §1.1: "the number of
  the connected components of $Z(F)$ that are contained in $S(R)$").
- $B(\lambda,r)$ is the open ball; $\rho^\sharp(r):=\sup_{|\lambda|\ge1}\rho(B(\lambda,r))$.
- $\mathbb P_*$ is inner probability. Under $(\rho1')$ ($M_{2+2\alpha}<\infty$ with $\alpha>\frac m{m+1}$) and $(\rho3)$,
  $N_S(R;F)$ is measurable for the completed σ-field (`targets/ns09-lower-tail/constructor_A.md`, Lemma 3.2, verified), so
  $\mathbb P_*=\mathbb P$ there; under $(\rho1)$–$(\rho3)$ in particular. Without these hypotheses every lower bound below holds
  for $\mathbb P_*$, because it is proved by exhibiting a measurable event contained (up to a null set) in $\{N_S(R;F)=0\}$.
- $|\nabla a|^2=\sum_j|\partial_ja|^2$ for complex-valued $a$.

## 1. Statement (Theorem S) and claim ledger

**Theorem S.** Let $m\ge2$, let $\rho$ be a finite symmetric Borel measure on $\mathbb R^m$ with $M_{2+2a}<\infty$ for some
$a>0$, let $F$ be the centred stationary Gaussian field with spectral measure $\rho$, and let $S$ be a non-empty bounded open set.

- **(a)** There are $c=c(m,\rho_S)>0$ and $C,R_0<\infty$, depending only on $m$, $a$, $\rho_S$ and upper bounds
  $\bar M_0,\bar M_2,\bar M_{2+2b}$ for $M_0,M_2,M_{2+2b}$ (the same constants serve every $\rho$ obeying these bounds), such that
  for $R\ge R_0$
  $$\mathbb P_*\{N_S(R;F)=0\}\ \ge\ \tfrac18\exp\Bigl(-\frac{C\log R}{\rho^\sharp(c/R)}\Bigr)\qquad(\exp(-\infty):=0).$$
- **(b)** If $\limsup_{r\to0}\rho^\sharp(r)/(r^m\log\frac1r)=\infty$, then $\liminf_{R\to\infty}R^{-m}\bigl(-\log\mathbb P_*\{N_S(R;F)=0\}\bigr)=0$;
  if the ratio tends to $\infty$, then $R^{-m}\log\mathbb P_*\{N_S(R;F)=0\}\to0$. Hence, if for some $\kappa>0$ there are
  $c_1>0$, $C_1$ with $\mathbb P^*\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\le C_1e^{-c_1R^m}$ for all large $R$ (a lower tail at
  speed $R^m$; under $(\rho1)$–$(\rho3)$ and $\nu>0$ any $\kappa\in(0,\nu)$), then there are $C,r_0$ with
  $\rho(B(\lambda,r))\le Cr^m\log\frac1r$ for all $|\lambda|\ge1$, $0<r\le r_0$.
- **(c)** For every $\varepsilon\in(0,m)$ there is an explicit even $C^\infty$ density $p>0$ on $\mathbb R^m$, bounded on bounded
  sets, with all moments finite (so $\rho=p\,d\lambda$ satisfies $(\rho1)$–$(\rho4)$ and $\nu>0$), such that
  $-\log\mathbb P\{N_S(R;F)=0\}\le CR^\varepsilon\log R$ for $R\ge R_0$. More generally (c$'$): for every function
  $\omega(R)\to\infty$ there is such a density with $\mathbb P\{N_S(R;F)=0\}\ge R^{-\omega(R)}$ for all large $R$.
- **(d)** ($m=2$.) For every atomless symmetric probability measure $\nu$ on the unit circle,
  $\mathbb P\{N_R(F_\nu)=0\}\ge\frac18\exp(-C\log R/\omega^*_\nu(c/R))$, $\omega^*_\nu(\delta)$ the largest $\nu$-mass of an arc of
  length $\delta$; with Lakshmi Priya's Theorem 1.6 this gives, for every $\kappa\in[0,c_{NS}(\nu))$,
  $a/\omega_\nu(1/R)-C'\le-\log\mathbb P\{N_R(F_\nu)\le\kappa\pi R^2\}\le C\log R/\omega_\nu(1/R)$: her speed is sharp up to
  $\log R$ for every atomless $\nu$ (her Theorem 1.8 proves sharpness for positive densities with $\sqrt\psi\in C^5$).

**Claim ledger** (tags as in `targets/ROLES.md`).

| # | Claim | Tag | Where |
|---|---|---|---|
| L1 | Spectral split $F=\operatorname{Re}(Ae^{i\lambda_0\cdot x})+G$: $A$ circular, spectrum in $B(0,r)$, $\mathbb E|A(0)|^2=4\rho(B(\lambda_0,r))$, $G$ independent of $A$ with spectral measure $\rho\lvert_{\mathbb R^m\setminus(B_+\cup B_-)}\le\rho$ | [proved] | §2 |
| L2 | Deterministic lemma: under $|a|\ge t$, $|\nabla a|\le t|\lambda_0|/4$, $|g|\le t/4$, $|\nabla g|\le t|\lambda_0|/4$ on $\overline{RS}$, no component of $Z(\operatorname{Re}(ae^{i\lambda_0\cdot x})+g)$ lies in $RS$ ($m\ge2$, any bounded $S$) | [proved] | §3 |
| L3 | Amplitude event: $\mathbb P\{\inf_{\overline{RS}}|A|\ge t,\ \sup_{\overline{RS}}|\nabla A|\le t/4\}\ge\frac38e^{-t^2/\rho(B(\lambda_0,c/R))}$ for $t^2\ge4\rho(B(\lambda_0,c/R))$, $c\le c(m,\rho_S)$, uniformly in $\lambda_0$ and in the measure | [proved] | §4 |
| L4 | Remainder: $\mathbb P\{\sup_{\overline{RS}}(|G|\vee|\nabla G|)\le C_1\sqrt{\log R}\}\ge\frac12$, $C_1$ independent of $\lambda_0$ and of the removed balls | [proved] | §5 |
| S(a) | Theorem S(a) | [proved] | §6 |
| S(b) | Theorem S(b), including the necessary condition $\sup_{\lvert\lambda\rvert\ge1}\rho(B(\lambda,r))=O(r^m\log\frac1r)$ | [proved] | §7 |
| S(c) | Theorem S(c) ($-\log\mathbb P\{N_S=0\}\le CR^\varepsilon\log R$ for an explicit smooth even positive density, bounded on bounded sets, all moments finite, $(\rho1)$–$(\rho4)$) and (c$'$) ($\mathbb P\{N_S=0\}\ge R^{-\omega(R)}$ for any $\omega\to\infty$) | [proved] | §8 |
| S(d) | Theorem S(d): (9.1) with absolute constants for every probability measure on $\mathbb S^1$; with Lakshmi Priya's Theorem 1.6, her speed $1/\omega_\nu(1/R)$ is sharp up to $\log R$ for every atomless $\nu$, at every $\kappa\in[0,c_{NS}(\nu))$; $c_{NS}(\nu)>0$ for every atomless $\nu$ (NS16 App. C.3) | [proved] | §9 |
| S(e) | Theorem S(e): for $\kappa>0$, $C^2$ paths, $(\rho1)$, $(\rho3)$, any bounded open $S$: $\mathbb P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\ge\frac14\exp(-C_\kappa\log(2+\lvert\lambda_0\rvert)/\rho(B(\lambda_0,c/R)))$ for all $R\ge1$, $\lvert\lambda_0\rvert\ge1$ | [proved] (uses Lemmas 8.1–8.3 of `targets/ns09-lower-tail/constructor_A.md`, audited there) | §10 |
| C10.1 | Corollary 10.1: $m\ge2$, $C^2$ paths, $(\rho1)$–$(\rho3)$, $S$ convex $\ni0$, a lower tail at speed $R^m$ for one $\kappa>0$ $\Rightarrow$ $\rho=p\,d\lambda$, $p\in L^\infty_{\rm loc}$, $p(\lambda)\le C\log(2+\lvert\lambda\rvert)$ | [proved] (with (18)(b) for $\lvert\lambda\rvert\le1$) | §10 |
| N1 | Elementary inequalities used in §§3, 4, 7, 9, 10 checked on fine grids; planar illustration of Lemma 3.1: at its threshold $t=\max(4\sup\lvert G\rvert,4\sup\lvert\nabla G\rvert/\lvert\lambda_0\rvert)$ no nodal domain of $t\cos(\lambda_0x_1+\phi)+G$ lies inside $[-24,24]^2$ (6 samples of $G$, $\lambda_0\in\{1,3\}$; also none at half the threshold; 29–42 such domains at $t=0$) | [numerical] | `code_A/checks.py`, `code_A/checks_output.txt` |
| LIT | Literature verdicts | see §11 | §11 |

---

## 2. The spectral split (deliverable 1)

**Lemma 2.1 (spectral split).** [proved] Let $\lambda_0\in\mathbb R^m$ and $0<r\le|\lambda_0|$; put $B_+=B(\lambda_0,r)$,
$B_-=-B_+=B(-\lambda_0,r)$, $B=B_+\cup B_-$ (so $B_+\cap B_-=\emptyset$, $B=-B$). On the probability space of $F$ there are a
complex-valued process $A$ and a real process $G$ such that:
1. $A$ has $C^1$ paths (indeed $C^\infty$), $G$ has $C^1$ paths, and almost surely
   $F(x)=\operatorname{Re}\bigl(A(x)e^{i\lambda_0\cdot x}\bigr)+G(x)$ for **all** $x\in\mathbb R^m$ (for the $C^1$ version of $F$);
2. $\{\operatorname{Re}A(x),\operatorname{Im}A(x),G(y):x,y\in\mathbb R^m\}$ is a centred jointly Gaussian family, and
   $$\mathbb E\bigl[A(x)\overline{A(y)}\bigr]=4\int_{B_+}e^{i(\lambda-\lambda_0)\cdot(x-y)}\,d\rho(\lambda),\qquad
   \mathbb E\bigl[A(x)A(y)\bigr]=0\quad(x,y\in\mathbb R^m);$$
   in particular $A$ is circular, its spectral measure $4\rho_0$, $\rho_0:=(\tau_{-\lambda_0})_*(\rho\lvert_{B_+})$, is carried by
   $B(0,r)$, and $\mathbb E|A(0)|^2=4\rho(B_+)$;
3. $\mathbb E[G(x)G(y)]=\int_{\mathbb R^m\setminus B}e^{i\lambda\cdot(x-y)}\,d\rho(\lambda)$: $G$ is stationary with spectral
   measure $\rho_G:=\rho\lvert_{\mathbb R^m\setminus B}\le\rho$;
4. the processes $A$ and $G$ are independent.

*Proof.* *The isometry.* Let $L^2_h(\rho)=\{g\in L^2(\rho;\mathbb C):g(-\lambda)=\overline{g(\lambda)}\ \rho\text{-a.e.}\}$, a real
Hilbert space with $\langle g,h\rangle=\int g\bar h\,d\rho$ (real, because $\rho$ is symmetric: the substitution
$\lambda\mapsto-\lambda$ maps $\int g\bar h\,d\rho$ to its conjugate). Put $e_x(\lambda)=e^{i\lambda\cdot x}\in L^2_h(\rho)$. The real
span of $\{e_x\}$ is dense in $L^2_h(\rho)$: if $g\in L^2_h(\rho)$ is orthogonal to every $e_x$, the finite complex measure
$g\,d\rho$ has vanishing Fourier transform, so $g=0$ $\rho$-a.e. Let $H_F\subset L^2(\mathbb P)$ be the closed real span of
$\{F(x)\}$. Since $\langle e_x,e_y\rangle=K(x-y)=\mathbb E F(x)F(y)$, $e_x\mapsto F(x)$ extends to a linear isometry
$J:L^2_h(\rho)\to H_F$ (onto). Extend it complex-linearly: for $g\in L^2(\rho;\mathbb C)$ put $g^*(\lambda)=\overline{g(-\lambda)}$,
$g_1=\frac12(g+g^*)$, $g_2=\frac1{2i}(g-g^*)$ (both in $L^2_h$, $g=g_1+ig_2$) and $J_{\mathbb C}g=Jg_1+iJg_2$. Then
$$\mathbb E[J_{\mathbb C}g\,J_{\mathbb C}h]=\int g(\lambda)h(-\lambda)\,d\rho(\lambda),\qquad
\mathbb E[J_{\mathbb C}g\,\overline{J_{\mathbb C}h}]=\int g\bar h\,d\rho .$$
Indeed both sides of the first identity are complex-bilinear, and for Hermitian $g,h$ the left side is
$\langle g,h\rangle=\int g\bar h\,d\rho=\int g(\lambda)h(-\lambda)d\rho$; the second follows from the first and
$\overline{J_{\mathbb C}h}=J_{\mathbb C}(h^*)$ (as $h^*=h_1-ih_2$). Also $\operatorname{Re}J_{\mathbb C}g=Jg_1$.

*Definitions.* $A(x):=2J_{\mathbb C}\bigl(e^{i(\lambda-\lambda_0)\cdot x}\mathbf 1_{B_+}(\lambda)\bigr)$ and
$G(x):=J\bigl(e_x\mathbf 1_{\mathbb R^m\setminus B}\bigr)$ (Hermitian because $B=-B$). For $g=e_x\mathbf 1_{B_+}$ we have
$g^*=e_x\mathbf 1_{B_-}$, so $\operatorname{Re}\bigl(e^{i\lambda_0\cdot x}A(x)\bigr)=\operatorname{Re}\bigl(2J_{\mathbb C}(e_x\mathbf 1_{B_+})\bigr)
=J\bigl(e_x(\mathbf 1_{B_+}+\mathbf 1_{B_-})\bigr)=J(e_x\mathbf 1_B)$, using $B_+\cap B_-=\emptyset$. Hence
$\operatorname{Re}(e^{i\lambda_0\cdot x}A(x))+G(x)=J(e_x)=F(x)$ almost surely, for each $x$.

*Covariances.* By the two identities: $\mathbb E[A(x)\overline{A(y)}]=4\int_{B_+}e^{i(\lambda-\lambda_0)\cdot(x-y)}d\rho$;
$\mathbb E[A(x)A(y)]=4\int e^{i(\lambda-\lambda_0)\cdot x}e^{i(-\lambda-\lambda_0)\cdot y}\mathbf 1_{B_+}(\lambda)\mathbf 1_{B_+}(-\lambda)\,d\rho=0$
because $\mathbf 1_{B_+}(\lambda)\mathbf 1_{B_+}(-\lambda)=\mathbf 1_{B_+\cap B_-}(\lambda)=0$; $\mathbb E[G(x)G(y)]=\int_{B^c}e^{i\lambda\cdot(x-y)}d\rho$;
$\mathbb E[G(x)\overline{A(y)}]=2\int e_x\mathbf 1_{B^c}\overline{e^{i(\lambda-\lambda_0)\cdot y}}\mathbf 1_{B_+}d\rho=0$ and
$\mathbb E[G(x)A(y)]=2\int e_x(\lambda)\mathbf 1_{B^c}(\lambda)e^{i(-\lambda-\lambda_0)\cdot y}\mathbf 1_{B_+}(-\lambda)\,d\rho=0$ (as
$\mathbf 1_{B^c}\mathbf 1_{B_-}=0$). Taking real and imaginary parts, $G(x)$ is uncorrelated with $\operatorname{Re}A(y)$ and
$\operatorname{Im}A(y)$. All these variables lie in $H_F$, a Gaussian Hilbert space, so the family in 2. is jointly centred
Gaussian, and uncorrelated subfamilies of a jointly Gaussian family generate independent σ-fields: 4. holds. The covariance
of $A$ is $4\int e^{i\xi\cdot(x-y)}d\rho_0(\xi)$ with $\rho_0$ carried by $B(0,r)$, and $\mathbb E|A(0)|^2=4\rho(B_+)$.

*Versions.* $\operatorname{Re}A$, $\operatorname{Im}A$ and $G$ are real stationary Gaussian fields (e.g.
$\mathbb E[\operatorname{Re}A(x)\operatorname{Re}A(y)]=\frac12\operatorname{Re}\mathbb E[A(x)\overline{A(y)}]$), with spectral measures
carried by $\overline{B(0,r)}$ (compact) for $\operatorname{Re}A,\operatorname{Im}A$, and $\rho_G\le\rho$ for $G$; in all cases
$\int|\lambda|^{2+2b}<\infty$. The first part of the proof of Lemma 3.1 of `targets/ns09-lower-tail/constructor_A.md`
(mean-square derivatives, $\mathbb E|D_jX(x)-D_jX(y)|^2\le C|x-y|^{2b}$, Kolmogorov–Chentsov, identification of the pathwise
derivative) uses only $\int|\lambda|^{2+2b}<\infty$ and gives $C^1$ versions whose derivatives are the continuous versions of
the mean-square derivatives; for $A$ the same argument applied to every derivative gives $C^\infty$ paths. Fix these versions
and the $C^1$ version of $F$. Both sides of $F=\operatorname{Re}(Ae^{i\lambda_0\cdot x})+G$ are continuous and agree a.s. at every
point of $\mathbb Q^m$ simultaneously, hence a.s. everywhere. $\square$

*Remark 2.2.* Circularity is exactly where $r\le|\lambda_0|$ (disjointness of $B_\pm$) enters; for $\lambda_0=0$ the analogous
low-frequency part is real, which is the setting of the (18)(a) shift. The identity $\mathbb E|A(0)|^2=4\rho(B_+)$ matches the
Cameron–Martin norm $\|h\|_H^2=1/(2\rho(B))$ of the unit-amplitude wave packet of `ns09-lower-tail` Lemma 8.2(i): with
$h=t\operatorname{Re}(e^{i\lambda_0\cdot x}\psi)$, $\frac12\|h\|_H^2=t^2/(4\rho(B_+))=t^2/\mathbb E|A(0)|^2$, which is the exponent in
$\mathbb P\{|A(0)|\ge t\}=e^{-t^2/\mathbb E|A(0)|^2}$.

## 3. The deterministic lemma (deliverable 2)

**Lemma 3.1 (no compact component).** [proved] Let $m\ge2$, let $E\subset\mathbb R^m$ be bounded, $\lambda_0\ne0$,
$u=\lambda_0/|\lambda_0|$, $t>0$, $a\in C^1(\mathbb R^m;\mathbb C)$, $g\in C^1(\mathbb R^m;\mathbb R)$, and
$f(x)=\operatorname{Re}\bigl(a(x)e^{i\lambda_0\cdot x}\bigr)+g(x)$. Suppose that at every $x\in\overline E$:
$$\text{(i) }|a(x)|\ge t,\quad\text{(ii) }|\nabla a(x)|\le\tfrac14t|\lambda_0|,\quad\text{(iii) }|g(x)|\le\tfrac14t,\quad
\text{(iv) }|\nabla g(x)|\le\tfrac14t|\lambda_0| .$$
Then (1) $|\partial_uf(x)|\ge0.46\,t|\lambda_0|$ at every $x\in\overline E$ with $f(x)=0$; (2) no connected component of $Z(f)$ is
contained in $E$. In particular, with $E=RS$: $N_S(R;f)=0$.

*Proof.* (1) Let $x\in\overline E$, $f(x)=0$, $z=a(x)e^{i\lambda_0\cdot x}$. Then $\operatorname{Re}z=-g(x)$, so
$|\operatorname{Re}z|\le t/4$, while $|z|=|a(x)|\ge t$; hence $|\operatorname{Im}z|\ge(t^2-t^2/16)^{1/2}=\frac{\sqrt{15}}4t$. Now
$\partial_uf=\operatorname{Re}(\partial_ua\,e^{i\lambda_0\cdot x})+\operatorname{Re}(i|\lambda_0|z)+\partial_ug
=\operatorname{Re}(\partial_ua\,e^{i\lambda_0\cdot x})-|\lambda_0|\operatorname{Im}z+\partial_ug$, and $|\partial_ua|=|u\cdot\nabla a|\le|\nabla a|$
(Cauchy–Schwarz in $\mathbb C^m$), $|\partial_ug|\le|\nabla g|$. So
$|\partial_uf(x)|\ge|\lambda_0|t\bigl(\frac{\sqrt{15}}4-\frac14-\frac14\bigr)>0.46\,t|\lambda_0|$.

(2) Let $\Gamma$ be a component of $Z(f)$ with $\Gamma\subset E$. Components of the closed set $Z(f)$ are closed, so $\Gamma$ is
compact and non-empty. Let $p\in\Gamma$. By (1), $\partial_uf(p)\ne0$; write $x=y+su$ with $y\in u^\perp$, $s\in\mathbb R$, and
$p=y_p+s_pu$. By the implicit function theorem there are an open ball $D_p\subset u^\perp$ around $y_p$, $\delta_p>0$ and a
continuous (indeed $C^1$) $\varphi_p:D_p\to(s_p-\delta_p,s_p+\delta_p)$ such that, with
$U_p=\{y+su:y\in D_p,|s-s_p|<\delta_p\}$, $Z(f)\cap U_p=\{y+\varphi_p(y)u:y\in D_p\}$. This graph is connected and contains
$p\in\Gamma$, so it is contained in the component $\Gamma$; hence $\Gamma\cap U_p$ is that graph. As $m\ge2$, pick a unit vector
$v\in u^\perp$. On $\Gamma\cap U_p$, $x\cdot v=(y+\varphi_p(y)u)\cdot v=y\cdot v$, and $y\mapsto y\cdot v$ has no local maximum on
the open ball $D_p\subset u^\perp$ (move $y$ in the direction $v$). Hence no point of $\Gamma$ is a local maximum of
$x\mapsto x\cdot v$ on $\Gamma$, contradicting the compactness of $\Gamma$. $\square$

*Remarks 3.2.* (i) No convexity of $S$ and no $0\in S$ is used; $f$ need only be $C^1$ near $\overline E$. (ii) The lemma fails
for $m=1$ (zeros of $\cos$ are compact components); this is where $m\ge2$ enters, as in Theorem 4(c) of `ns09-lower-tail`.
(iii) The event is **not** a critical-point hole: on it $f$ has many critical points near the crests of the wave; this is why
Hegde's critical-point-hole shifts (gradient-dominating, arXiv:2612.12353 §§2.2, 5) and this construction are different
(§11).

## 4. The amplitude event (deliverable 3, first half)

**Cited theorem D (Dudley's entropy bound).** Let $(X_t)_{t\in T}$ be a centred Gaussian process on a countable set $T$, with
canonical metric $d(s,t)=(\mathbb E|X_s-X_t|^2)^{1/2}$, and let $N(T,d,\varepsilon)$ be the least number of $d$-balls of radius
$\varepsilon$ covering $T$. Then $\mathbb E\sup_TX_t\le K_D\int_0^\infty\sqrt{\log N(T,d,\varepsilon)}\,d\varepsilon$ with a universal
constant $K_D$. (E.g. Adler–Taylor, *Random Fields and Geometry*, Springer 2007, Theorem 1.3.3, stated for a $d$-compact
parameter set with the integral up to $\operatorname{diam}(T)/2$; Ledoux–Talagrand, *Probability in Banach Spaces*, 1991,
Theorem 11.17. For continuous processes on a compact $T\subset\mathbb R^m$ we apply it to a countable dense subset, which
has the same supremum.) Hypotheses used: centred, Gaussian, countable (or separable) index set; nothing else.

**Lemma 4.1 (amplitude, normalized).** [proved] Let $\mu$ be a Borel probability measure on $\overline{B(0,1)}\subset\mathbb R^m$
and let $\mathcal B$ be a centred circular complex Gaussian field with $C^1$ paths,
$\mathbb E[\mathcal B(y)\overline{\mathcal B(y')}]=k(y-y')$, $k(y)=\int e^{i\eta\cdot y}d\mu(\eta)$, $\mathbb E[\mathcal B(y)\mathcal B(y')]=0$.
There are $M_1=M_1(m)$, $\delta_*=\delta_*(m)\in(0,\frac14]$ and $M_*=3+4M_1$ such that for every $s\ge1$ and
$0<\delta\le\delta_*$
$$\mathbb P\Bigl\{\inf_{|y|\le\delta}|\mathcal B(y)|\ge s,\ \sup_{|y|\le\delta}|\nabla\mathcal B(y)|\le M_*s\Bigr\}\ \ge\ \tfrac38e^{-4s^2}.$$

*Proof.* *Regression.* Put $\mathcal B^\perp(y)=\mathcal B(y)-k(y)\mathcal B(0)$. By circularity,
$\mathbb E[\mathcal B^\perp(y)\overline{\mathcal B(0)}]=k(y)-k(y)=0$ and
$\mathbb E[\mathcal B^\perp(y)\mathcal B(0)]=\mathbb E[\mathcal B(y)\mathcal B(0)]-k(y)\mathbb E[\mathcal B(0)^2]=0$. For complex $X,Y$,
$\mathbb E[X\bar Y]=\mathbb E[XY]=0$ gives (adding and subtracting real and imaginary parts) that all four real covariances
between $(\operatorname{Re}X,\operatorname{Im}X)$ and $(\operatorname{Re}Y,\operatorname{Im}Y)$ vanish. So the process
$\mathcal B^\perp$ (hence also $\nabla\mathcal B^\perp$, a pathwise limit of difference quotients) is independent of $\mathcal B(0)$.
$\mathcal B(0)$ is standard circular: $\operatorname{Re}\mathcal B(0),\operatorname{Im}\mathcal B(0)$ i.i.d. $N(0,\frac12)$, so
$|\mathcal B(0)|^2\sim\mathrm{Exp}(1)$ and $\mathbb P\{2s\le|\mathcal B(0)|\le3s\}=e^{-4s^2}-e^{-9s^2}\ge\frac12e^{-4s^2}$ for $s\ge1$.
Also $k(0)=1$, so $\mathcal B^\perp(0)=0$; $|k(y)-1|\le\int|e^{i\eta\cdot y}-1|d\mu\le|y|$; $|\nabla k(y)|=|\int i\eta e^{i\eta\cdot y}d\mu|\le1$.

*A uniform bound for $\nabla\mathcal B^\perp$.* Let $T=\overline{B(0,1)}$. For each $j$, $\mathbb E[\partial_j\mathcal B(y)\overline{\partial_j\mathcal B(y')}]
=\int\eta_j^2e^{i\eta\cdot(y-y')}d\mu$, so $\mathbb E|\partial_j\mathcal B(y)|^2\le1$ and
$\mathbb E|\partial_j\mathcal B(y)-\partial_j\mathcal B(y')|^2=\int\eta_j^2|e^{i\eta\cdot y}-e^{i\eta\cdot y'}|^2d\mu\le|y-y'|^2$. Hence each
of the $2m$ real processes $X\in\{\operatorname{Re}\partial_j\mathcal B,\operatorname{Im}\partial_j\mathcal B\}$ has variance $\le1$
and canonical metric $d_X(y,y')\le|y-y'|$, so $N(T,d_X,\varepsilon)\le(1+2/\varepsilon)^m$ for $\varepsilon<1$ and $=1$ for
$\varepsilon\ge1$. Theorem D gives $\mathbb E\sup_TX\le K_DI_m$, $I_m:=\int_0^1\sqrt{m\log(1+2/\varepsilon)}\,d\varepsilon<\infty$, and
$\mathbb E\sup_T|X|\le\mathbb E|X(0)|+\mathbb E\sup_TX+\mathbb E\sup_T(-X)\le1+2K_DI_m$. With $|\nabla\mathcal B|\le\sum_j(|\operatorname{Re}\partial_j\mathcal B|+|\operatorname{Im}\partial_j\mathcal B|)$
and $|\nabla k(y)\mathcal B(0)|\le|\mathcal B(0)|$, $\mathbb E|\mathcal B(0)|\le1$:
$$\mathbb E\sup_{|y|\le1}|\nabla\mathcal B^\perp(y)|\ \le\ M_1:=2m(1+2K_DI_m)+1,$$
a constant depending only on $m$ (uniform in $\mu$).

*The event.* Let $E_1=\{2s\le|\mathcal B(0)|\le3s\}$, $E_2=\{\sup_{|y|\le1}|\nabla\mathcal B^\perp(y)|\le4M_1\}$; they are independent,
$\mathbb P(E_1)\ge\frac12e^{-4s^2}$ and $\mathbb P(E_2)\ge\frac34$ (Markov). Put $\delta_*=\min(\frac14,\frac1{8M_1})$. On
$E_1\cap E_2$, for $|y|\le\delta\le\delta_*$: $|\mathcal B^\perp(y)|=|\mathcal B^\perp(y)-\mathcal B^\perp(0)|\le|y|\sup|\nabla\mathcal B^\perp|\le4M_1\delta\le\frac12\le\frac s2$
(mean value inequality along the segment $[0,y]$); $|\mathcal B(y)|\ge|k(y)||\mathcal B(0)|-|\mathcal B^\perp(y)|\ge(1-\delta)2s-\frac s2\ge s$;
$|\nabla\mathcal B(y)|\le|\nabla k(y)||\mathcal B(0)|+|\nabla\mathcal B^\perp(y)|\le3s+4M_1\le M_*s$. So the probability is at least
$\frac12e^{-4s^2}\cdot\frac34$. $\square$

**Corollary 4.2 (amplitude event for $A$).** [proved] Let $A$ be as in Lemma 2.1 with $\rho(B_+)>0$, $\sigma_A^2:=4\rho(B_+)$,
and suppose $r=c/R$ with $R\ge1$ and $0<c\le c_0:=\min\bigl(\delta_*/\rho_S,\ 1/(4M_*)\bigr)$. Then for every $t\ge\sigma_A$
$$\mathbb P\Bigl\{\inf_{K_R}|A|\ge t,\ \sup_{K_R}|\nabla A|\le\tfrac t4\Bigr\}\ \ge\ \tfrac38\exp\Bigl(-\frac{t^2}{\rho(B_+)}\Bigr).$$

*Proof.* $\mathcal B(y):=A(y/r)/\sigma_A$ is centred, circular, $C^1$, with
$\mathbb E[\mathcal B(y)\overline{\mathcal B(y')}]=\rho(B_+)^{-1}\int e^{i\xi\cdot(y-y')/r}d\rho_0(\xi)=\int e^{i\eta\cdot(y-y')}d\mu(\eta)$, where
$\mu$ is the image of $\rho_0/\rho(B_+)$ under $\xi\mapsto\xi/r$, a probability measure carried by $B(0,1)$. Apply Lemma 4.1 with
$s=t/\sigma_A\ge1$ and $\delta=c\rho_S\le\delta_*$. For $x\in K_R$, $|rx|\le rR\rho_S=c\rho_S=\delta$, so on the event of Lemma 4.1:
$|A(x)|=\sigma_A|\mathcal B(rx)|\ge\sigma_As=t$ and $|\nabla A(x)|=\sigma_Ar|\nabla\mathcal B(rx)|\le rM_*t\le cM_*t\le t/4$ (as
$r=c/R\le c$). The probability is $\ge\frac38e^{-4s^2}=\frac38e^{-4t^2/\sigma_A^2}=\frac38e^{-t^2/\rho(B_+)}$. $\square$

*Remark 4.3.* The gradient condition is cheap because of the scale separation: $A$ varies on the scale $R/c$, so
$|\nabla A|\approx(c/R)|A|$, far below $t|\lambda_0|/4$ for every $|\lambda_0|\ge1$. The drift term $\nabla k\cdot\mathcal B(0)$ is
not small in the $y$-variables (the mean $\int\eta\,d\mu$ need not vanish), which is why the event caps $|\mathcal B(0)|\le3s$; the
planner's bound $|1-a|\le C(c\operatorname{diam}S)^2$ is replaced here by the first-order bound $|k(y)-1|\le|y|$, which suffices.

## 5. The remainder, uniformly in $\lambda_0$ and the removed balls (deliverable 3, second half)

**Cited theorem BTIS (Borell–TIS inequality).** Let $(X_t)_{t\in T}$ be a centred Gaussian process, almost surely bounded on
$T$ (countable, or separable with a.s. continuous paths on a compact metric $T$), and $\sigma_T^2=\sup_T\mathbb E X_t^2$. Then
$\mathbb E\sup_TX_t<\infty$ and $\mathbb P\{\sup_TX_t-\mathbb E\sup_TX_t>u\}\le e^{-u^2/(2\sigma_T^2)}$ for $u>0$. (Adler–Taylor 2007,
Theorem 2.1.1.) Hypotheses used: centred Gaussian, a.s. bounded, separable.

**Lemma 5.1 (remainder).** [proved] Assume $M_{2+2a}<\infty$, $b=\min(a,1)$. There is
$C_1=C_1(m,b,M_0,M_2,M_{2+2b},\rho_S)$, non-decreasing in $M_0,M_2,M_{2+2b}$, such that for every $\lambda_0$, every
$r\in(0,|\lambda_0|]$, the field $G$ of Lemma 2.1 satisfies, for every $R\ge2$,
$$\mathbb P\Bigl\{\sup_{K_R}|G|\le C_1\sqrt{\log R},\ \sup_{K_R}|\nabla G|\le C_1\sqrt{\log R}\Bigr\}\ \ge\ \tfrac12 .$$

*Proof.* Write $G_0=G$, $G_j=\partial_jG$ ($1\le j\le m$); $G_j$ is the continuous version of the mean-square derivative
(Lemma 2.1), with $\mathbb E[G_j(x)G_j(y)]=\int\lambda_j^2e^{i\lambda\cdot(x-y)}d\rho_G$. As $\rho_G\le\rho$:
$\operatorname{Var}G_0\le M_0$, $\operatorname{Var}G_j\le M_2$; and, using $1-\cos\theta\le\min(2,\theta^2/2)\le2|\theta|^{2b}$,
$$\mathbb E|G_j(x)-G_j(y)|^2=2\int\lambda_j^2(1-\cos\lambda\cdot(x-y))\,d\rho_G\le4M_{2+2b}|x-y|^{2b}\ (j\ge1),\qquad
\mathbb E|G_0(x)-G_0(y)|^2\le M_2|x-y|^2 .$$
These bounds do not depend on $\lambda_0$ or $r$. Let $Q=z+[0,1]^m$, $z\in\mathbb Z^m$. With $d_j(x,y)\le L_j|x-y|^{b_j}$
($L_0=M_2^{1/2}$, $b_0=1$; $L_j=2M_{2+2b}^{1/2}$, $b_j=b$), $N(Q,d_j,\varepsilon)\le(1+\frac{\sqrt m}2(L_j/\varepsilon)^{1/b_j})^m$, and
$N=1$ for $\varepsilon\ge L_jm^{b_j/2}$. Theorem D gives $\mathbb E\sup_QG_j\le K_DJ_j$,
$J_j:=\int_0^{L_jm^{b_j/2}}\sqrt{m\log(1+\frac{\sqrt m}2(L_j/\varepsilon)^{1/b_j})}\,d\varepsilon<\infty$, so with $\sigma^2:=\max(M_0,M_2)$,
$\mathbb E\sup_Q|G_j|\le\sigma+2K_DJ_j$. Consider the process $X(x,j,\epsilon)=\epsilon G_j(x)$ on
$T=Q\times\{0,\dots,m\}\times\{\pm1\}$: centred Gaussian, continuous in $x$, $\sup_TX=\max_j\sup_Q|G_j|$,
$\mathbb E\sup_TX\le\mathcal T:=\sum_j(\sigma+2K_DJ_j)$, $\sigma_T\le\sigma$. By BTIS,
$\mathbb P\{\max_j\sup_Q|G_j|>\mathcal T+u\}\le e^{-u^2/(2\sigma^2)}$. The lattice cubes meeting $K_R\subset[-R\rho_S,R\rho_S]^m$ number
at most $N_R=(2R\rho_S+2)^m$. With $u=\sigma\sqrt{2\log(2N_R)}$ and a union bound, with probability $\ge\frac12$ every $|G_j|$ is
$\le\mathcal T+u$ on $K_R$, so $\sup_{K_R}|G|\le\mathcal T+u$ and $\sup_{K_R}|\nabla G|\le\sqrt m(\mathcal T+u)$. Finally
$C_1:=\sqrt m\sup_{R\ge2}(\mathcal T+\sigma\sqrt{2\log(2(2R\rho_S+2)^m)})/\sqrt{\log R}<\infty$, and every quantity is
non-decreasing in the moments. $\square$

*Remark 5.2.* The uniformity is elementary because the removed part only lowers the spectral measure: $\rho_G\le\rho$
dominates variances and canonical metrics pointwise, so no comparison theorem (Slepian, Sudakov–Fernique) is needed;
Fernique's theorem is not used either. The only place where the moment $M_{2+2a}$, $a>0$, enters is the Hölder bound for
$d_j$, $j\ge1$.

## 6. Theorem S(a) assembled (deliverable 4, part (a))

**Proof of Theorem S(a).** [proved] Let $c:=c_0=\min(\delta_*/\rho_S,1/(4M_*))$ (Corollary 4.2; depends only on $m$ and $\rho_S$;
$c\le\frac1{12}$), let $C_1$ be as in Lemma 5.1, $R_0:=\max\bigl(2,\exp(M_0/(4C_1^2))\bigr)$, $R\ge R_0$, $r=c/R$. If
$\rho^\sharp(r)=0$ there is nothing to prove. Otherwise choose $\lambda_0$ with $|\lambda_0|\ge1$ and
$\rho(B(\lambda_0,r))\ge\frac12\rho^\sharp(r)>0$. Since $r<1\le|\lambda_0|$, Lemma 2.1 applies. Put $t:=4C_1\sqrt{\log R}$; then
$t^2\ge16C_1^2\log R_0\ge4M_0\ge4\rho(B_+)=\sigma_A^2$. Let
$$E_A=\Bigl\{\inf_{K_R}|A|\ge t,\ \sup_{K_R}|\nabla A|\le\tfrac t4\Bigr\},\qquad
E_G=\Bigl\{\sup_{K_R}|G|\le\tfrac t4,\ \sup_{K_R}|\nabla G|\le\tfrac t4\Bigr\}.$$
They are events (suprema over a countable dense subset of $RS$, by continuity), $E_A\in\sigma(A)$, $E_G\in\sigma(G)$, so they
are independent (Lemma 2.1(4)). By Corollary 4.2, $\mathbb P(E_A)\ge\frac38\exp(-t^2/\rho(B_+))\ge\frac38\exp(-2t^2/\rho^\sharp(r))$;
by Lemma 5.1 ($t/4=C_1\sqrt{\log R}$), $\mathbb P(E_G)\ge\frac12$. On $E_A\cap E_G$, intersected with the full-measure event of
Lemma 2.1(1), the hypotheses of Lemma 3.1 hold on $\overline{RS}=K_R$ with $a=A$, $g=G$ (for (ii), (iv) use
$t/4\le t|\lambda_0|/4$), so $N_S(R;F)=0$. Hence
$$\mathbb P_*\{N_S(R;F)=0\}\ \ge\ \tfrac3{16}\exp\Bigl(-\frac{32C_1^2\log R}{\rho^\sharp(c/R)}\Bigr)\ \ge\ \tfrac18\exp\Bigl(-\frac{C\log R}{\rho^\sharp(c/R)}\Bigr),\qquad C=32C_1^2.\ \square$$

**Remarks 6.2.** (i) Only $\rho$ finite and symmetric with $M_{2+2a}<\infty$ is used; $(\rho2)$, $(\rho3)$ and $(\rho4)$ are not.
They matter only for the interpretation (the law of large numbers and $\nu>0$). (ii) $S$ may be any non-empty bounded open set.
(iii) The threshold $|\lambda|\ge1$ can be replaced by $|\lambda|\ge\lambda_{\min}$ for any fixed $\lambda_{\min}\in(0,1)$: take
$t=4C_1\sqrt{\log R}/\lambda_{\min}$ and $c=\lambda_{\min}c_0$ (then $r<\lambda_{\min}\le|\lambda_0|$ and Corollary 4.2 gives
$|\nabla A|\le cM_*t\le t\lambda_{\min}/4$); only $c$ and $C$ change. The threshold cannot simply be dropped
in this proof: Lemma 2.1 needs $r\le|\lambda_0|$ and Lemma 3.1 needs $|\nabla G|\le t|\lambda_0|/4$, so the cost grows like
$|\lambda_0|^{-2}$ as $\lambda_0\to0$; frequencies near $0$ are the different mechanism of (18)(a) (a positive low-frequency
bump), which gives the analogous bound with $\rho(B(0,c/R))$. (iv) Consistency: for a bounded density $\rho^\sharp(r)\le\|p\|_\infty\omega_mr^m$ and (a) gives only
$e^{-CR^m\log R}$, compatible with every known volume-speed lower tail ((1), (11), (16)); for the random plane wave
$\rho^\sharp(r)\asymp r$ and (a) gives $e^{-CR\log R}$, compatible with Lakshmi Priya's $e^{-cR}$ upper bound and with Hegde's
$p_R\ge e^{-CR\log R}$ (Example 1.5 of arXiv:2612.12353).
(v) *Uniformity in $\rho$.* $\rho$ enters the proof only through $C_1$ of Lemma 5.1, a non-decreasing function of
$M_0,M_2,M_{2+2b}$ that may therefore be computed from upper bounds $\bar M_j$, and through the inequality $t^2\ge4M_0$, which holds
for $R\ge\max(2,\exp(\bar M_0/(4\bar C_1^2)))$ with $\bar C_1$ computed from the bounds. So $c$, $C$, $R_0$ depend on $\rho$ only
through $\bar M_0,\bar M_2,\bar M_{2+2b}$; this is used in S(c$'$) and S(d).

---

## 7. Proof of Theorem S(b)

Let $c,C,R_0$ be as in (a). Corollary 4.2 holds for every $c\in(0,c_0]$, so we may assume $c\le1$. For $0<r<1$ put
$\varphi(r):=\rho^\sharp(r)/(r^m\log\frac1r)\in[0,\infty)$. For $R\ge R_0$ (so $R\ge2>c$) let $r=c/R\in(0,1)$; then
$\log R=\log c+\log\frac1r\le\log\frac1r$ and (a) gives
$$R^{-m}\bigl(-\log\mathbb P_*\{N_S(R;F)=0\}\bigr)\ \le\ R^{-m}\log8+\frac{C\,c^{-m}r^m\log R}{\rho^\sharp(r)}\ \le\
R^{-m}\log8+\frac{C\,c^{-m}}{\varphi(c/R)}\qquad(1/0:=\infty).\tag{7.1}$$

(i) If $\limsup_{r\to0}\varphi(r)=\infty$, pick $r_k\to0$ with $\varphi(r_k)\to\infty$ and put $R_k:=c/r_k$. Then $R_k\to\infty$
and (7.1) at $R=R_k$ tends to $0$; since the left side is $\ge0$, the $\liminf$ is $0$.

(ii) If $\varphi(r)\to\infty$ as $r\to0$, (7.1) tends to $0$ along all $R\to\infty$.

(iii) Suppose $\mathbb P^*\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\le C_3e^{-c_3R^m}$ for $R\ge R_1$, with $\kappa,c_3>0$. As
$\operatorname{vol}(RS)=R^m\operatorname{vol}(S)>0$, $\{N_S(R;F)=0\}\subset\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}$, so
$\mathbb P_*\{N_S(R;F)=0\}\le C_3e^{-c_3R^m}$ and $\liminf_RR^{-m}(-\log\mathbb P_*\{N_S(R;F)=0\})\ge c_3>0$. By (i),
$\limsup_{r\to0}\varphi(r)<\infty$: there are $C_2<\infty$ and $r_0\in(0,1)$ with $\rho(B(\lambda,r))\le C_2r^m\log\frac1r$ for all
$|\lambda|\ge1$ and $0<r\le r_0$. $\square$

**Remarks 7.1.** (i) *Combination with (18)(b).* (18)(b) (S convex, $0\in S$, $(\rho1)$–$(\rho3)$, $m\ge2$, $C^2$ paths) gives a
locally bounded density $p$ when the lower tail has speed $R^m$; it cannot see spikes escaping to infinity, since each bounded set
may carry a bounded density. S(b) controls exactly the escaping part. Together: for $m\ge2$, $C^2$ paths, $(\rho1)$–$(\rho3)$ and a
lower tail at speed $R^m$ for one $\kappa\in(0,\nu)$, $\rho=p\,d\lambda$ with $p$ locally bounded and
$\sup_{\lambda\in\mathbb R^m}\rho(B(\lambda,r))\le C r^m\log\frac1r$ for $r\le r_0$ (for $|\lambda|<1$ use $p\le\|p\|_{L^\infty(B(0,2))}$).
(ii) *What is left between (16) and S(b).* (16) needs the amalgam-type condition (CM), which forces a bounded density. The
necessary condition of (i) allows unbounded densities with logarithmically growing spikes, e.g.
$p=e^{-|\lambda|^2}+\sum_{k\ge1}k\,[\psi(e^{k}(\lambda-ke_1))+\psi(e^{k}(\lambda+ke_1))]$ with $\psi$ as in §8: a ball of radius
$r\le\frac1{10}$ meets at most one bump; if $r\le e^{-k}$ its bump mass is $\le k\,\omega_mr^m\le\omega_mr^m\log\frac1r$, and if
$r>e^{-k}$ it is $\le k\,\omega_me^{-mk}\le\omega_mr^m\log\frac1r$ because $r\mapsto r^m\log\frac1r$ increases on $(0,e^{-1/m})$.
S(a) gives only $e^{-CR^m}$ for such $p$. For fields with $C^2$ paths this example is settled by §10 (Corollary 10.1: no
lower tail at speed $R^m$, since $p(ke_1)\ge k\gg\log(2+k)$); what remains open is listed in Remark 10.2(iii).
(iii) Only finiteness, symmetry and $M_{2+2a}<\infty$ are used in (i)–(ii) of the proof; the hypothesis of (iii) is
meaningful only when $\nu>0$.

---

## 8. Proof of Theorem S(c) and (c$'$)

Fix $m\ge2$. Let $\psi\in C_c^\infty(\mathbb R^m)$ be radial with $0\le\psi\le1$, $\psi=1$ on $B(0,\frac12)$ and
$\operatorname{supp}\psi\subset B(0,1)$ (standard mollifier construction). Let $p_0(\lambda)=e^{-|\lambda|^2}$, $\lambda_k=k e_1$.
For sequences $H_k>0$ and $0<w_k\le e^{-k}$ ($k\ge1$) put
$$p(\lambda)=p_0(\lambda)+\sum_{k\ge1}H_k\bigl[\psi\bigl(\tfrac{\lambda-\lambda_k}{w_k}\bigr)+\psi\bigl(\tfrac{\lambda+\lambda_k}{w_k}\bigr)\bigr].\tag{8.1}$$

**Lemma 8.1.** (P1) $p\in C^\infty(\mathbb R^m)$, bounded on bounded sets. (P2) $p$ is even. (P3) $p\ge p_0>0$, so
$\operatorname{spt}\rho=\mathbb R^m$ for $\rho=p\,d\lambda$. (P4) $\int|\lambda|^jp\,d\lambda\le\int|\lambda|^jp_0\,d\lambda+2\omega_m
\sum_k(k+1)^jH_kw_k^m$ for $j\ge0$. (P5) If $\sum_k(k+1)^4H_kw_k^m<\infty$, then $\rho$ satisfies $(\rho1)$–$(\rho4)$ of NS16, so
$\nu=\nu(\rho)>0$ and NS16 Theorem 1 applies; $F$ has $C^2$ paths if $\sum_k(k+1)^{6}H_kw_k^m<\infty$, and $C^\infty$ paths if
all these moments are finite. (P6) For $r\ge w_k/2$: $\rho^\sharp(r)\ge\rho(B(\lambda_k,w_k/2))\ge H_k\omega_m(w_k/2)^m$; for
$r\le w_k/2$: $\rho^\sharp(r)\ge H_k\omega_mr^m$.

*Proof.* (P1) The $k$-th pair of bumps is supported in $B(\pm ke_1,w_k)\subset B(\pm ke_1,e^{-1})$. Distinct centres are at
distance $\ge1>2e^{-1}$, so the supports are pairwise disjoint, and a bounded set meets finitely many of them: the sum is locally
finite. (P2) $p_0$ is even, and $\psi$ radial gives $\psi((-\lambda-\lambda_k)/w_k)=\psi((\lambda+\lambda_k)/w_k)$, so $\lambda\mapsto-\lambda$
swaps the two bumps of each pair. (P3) clear. (P4) On $B(\pm\lambda_k,w_k)$, $|\lambda|\le k+1$, and
$\int H_k\psi((\lambda\mp\lambda_k)/w_k)d\lambda\le H_k\omega_mw_k^m$. (P5) $(\rho1)$ is $M_4<\infty$, i.e. (P4) with $j=4$;
$(\rho2)$: $\rho$ is absolutely continuous; $(\rho3)$: $\operatorname{spt}\rho=\mathbb R^m$ is not contained in a hyperplane;
$(\rho4)$: by NS16 Appendix C.2 (Majer's criterion, stated under $(\rho3)$: $(\rho4)$ holds when the interior of the convex hull
of $\operatorname{spt}\rho$ contains a point of $\operatorname{spt}\rho$, "in particular, condition $(\rho4)$ is satisfied when
$0\in\operatorname{spt}(\rho)$"), here $\operatorname{spt}\rho=\mathbb R^m$. Then NS16 Theorem 1 gives $\nu>0$ and $N(R)/\operatorname{vol}(B(R))\to\nu$ a.s. and in $L^1$
($N(R)$ the count in the ball $B(R)$; also in $RS$ for convex $S\ni0$ by NS16 §1.2). Paths: $M_{2k+2\alpha}<\infty$ for some
$\alpha>0$ gives $C^k$ paths (Kolmogorov–Chentsov for $\partial^\beta F$, $|\beta|\le k$; standard). (P6) $p\ge H_k$ on
$B(\lambda_k,w_k/2)$ and $|\lambda_k|\ge1$. $\square$

**Proof of S(c).** Fix $\varepsilon\in(0,m)$, take $w_k=e^{-k}$, $H_k=w_k^{-(m-\varepsilon)}=e^{(m-\varepsilon)k}$. Then
$H_kw_k^m=e^{-\varepsilon k}$, so all moments are finite by (P4), and Lemma 8.1 gives (P1)–(P5) (all claims of S(c) except the
bound). $p$ is unbounded ($p(\lambda_k)\ge H_k\to\infty$), so (16) does not apply ((CM) forces a bounded density). For
$0<r\le1/(2e)$ let $k=\lfloor\log\frac1{2r}\rfloor\ge1$; then $2r\le w_k<2er$, so by (P6)
$\rho^\sharp(r)\ge H_k\omega_mr^m>(2er)^{-(m-\varepsilon)}\omega_mr^m=\omega_m(2e)^{\varepsilon-m}r^\varepsilon$. By (a), for
$R\ge\max(R_0,2ec)$ (so $c/R\le1/(2e)$),
$$-\log\mathbb P\{N_S(R;F)=0\}\le\log8+\frac{C(2e)^{m-\varepsilon}}{\omega_mc^\varepsilon}R^\varepsilon\log R\le C'R^\varepsilon\log R.$$
Here $\mathbb P_*=\mathbb P$ by §0, as $(\rho1)$–$(\rho3)$ hold. Consequently
$\mathbb P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\ge e^{-C'R^\varepsilon\log R}$ for every $\kappa>0$: no lower tail at any
speed $R^{\varepsilon'}$, $\varepsilon'>\varepsilon$, although $\rho$ has a smooth positive density, locally bounded, with all
moments finite. $\square$

**Proof of S(c$'$).** Let $\omega:[1,\infty)\to(0,\infty)$ with $\omega(R)\to\infty$. Take $H_k=e^{-k}w_k^{-m}$, so
$H_kw_k^m=e^{-k}$ and, by (P4), $M_j\le\int|\lambda|^jp_0+2\omega_m\sum_k(k+1)^je^{-k}=:\mu_j$ whatever the $w_k\le e^{-k}$. The
constants of (a) (with $a=1$) depend on $\rho$ only through upper bounds for $M_0,M_2,M_4$ (§1 and Remark 6.2(v)), so
$c=c(m,\rho_S)$ and the constants $C^*$, $R_0^*$ of (a) for the bounds $\mu_0,\mu_2,\mu_4$ serve for every choice of $(w_k)$. Put $\Theta_k:=3+2^mC^*\omega_m^{-1}e^k$ (increasing) and
$R'_k:=\inf\{R'\ge\max(R_0^*,e):\ \omega(R)\ge\Theta_k\ \text{for all }R\ge R'\}<\infty$ (non-decreasing in $k$). Choose
$$w_k:=\min\bigl(e^{-k},\,2c/R'_{k+1}\bigr),$$
non-increasing with $w_k\to0$. Let $R>2c/w_1$ and let $k\ge2$ be the index with $2c/w_{k-1}<R\le2c/w_k$. Then $c/R\ge w_k/2$, so
$\rho^\sharp(c/R)\ge2^{-m}\omega_me^{-k}$ by (P6); and $R>2c/w_{k-1}\ge R'_k$, so $R\ge\max(R_0^*,e)$ and $\omega(R)\ge\Theta_k$. By
(a), using $\log8\le3\log R$,
$$-\log\mathbb P\{N_S(R;F)=0\}\le\log8+2^mC^*\omega_m^{-1}e^k\log R\le\Theta_k\log R\le\omega(R)\log R.\ \square$$
For instance $\omega(R)=\log R$ gives $\mathbb P\{N_S(R;F)=0\}\ge e^{-\log^2R}$ for large $R$. The method cannot give
$R^{-C}$: $\rho^\sharp\le M_0$, and the factor $\log R$ is the Borell–TIS level of $G$ (Remark 5.2). Whether an atomless $\rho$
can have $\mathbb P\{N_S(R;F)=0\}\ge R^{-C}$ is not addressed.

---

## 9. Proof of Theorem S(d): monochromatic planar waves

Let $m=2$, let $\nu$ be an atomless symmetric Borel probability measure on $\mathbb S^1=\{|\lambda|=1\}$, and let $F_\nu$ be the
centred stationary Gaussian field with spectral measure $\nu$ (so $\Delta F_\nu+F_\nu=0$ a.s.). $N_R(F_\nu):=N_{B(0,1)}(R;F_\nu)$,
the number of components of $Z(F_\nu)$ contained in the open disc $B(0,R)$; this is Lakshmi Priya's $N_R$ (arXiv:2012.10302,
§4, (13), with the Euclidean metric: "$N_r(f):=\#\{$nodal components of $f$ contained in $B(r)\}$").
- $\omega^*_\nu(\delta):=\sup_\theta\nu(A(\theta,\delta))$, $A(\theta,\delta)$ the closed arc of length $\delta$ centred at $e^{i\theta}$.
- Lakshmi Priya's modulus (her Notation before Theorem 1.6, §1.4.1): identify $\nu$ with a measure on $[0,2\pi)$, $\Phi_\nu(t):=\nu([0,t])$ for $t\in[0,2\pi]$,
  $\Phi_\nu=0$ on $(-\infty,0)$ and $=1$ on $(2\pi,\infty)$; $\omega_\nu(\delta):=\sup\{|\Phi_\nu(t)-\Phi_\nu(s)|:|t-s|\le\delta\}$.

**Lemma 9.1.** (i) $\omega_\nu(\delta)\le\omega^*_\nu(\delta)\le2\omega_\nu(\delta)$. (ii) $\omega_\nu(K\delta)\le K\omega_\nu(\delta)$ for
integers $K\ge1$. (iii) For $0<r\le1$: $\rho^\sharp(r)=\sup_{|\lambda|\ge1}\nu(B(\lambda,r))\ge\omega^*_\nu(2r)$. (iv)
$\omega_\nu(\delta)\to0$ as $\delta\to0$.

*Proof.* (i) For $s<t\le s+\delta$, $|\Phi_\nu(t)-\Phi_\nu(s)|=\nu((s,t]\cap[0,2\pi])$, the mass of an arc of length $\le\delta$.
Conversely an arc $A(\theta,\delta)$ either avoids the angle $0$, and is $[s,s+\delta]\subset[0,2\pi]$ with mass
$\Phi_\nu(s+\delta)-\Phi_\nu(s)$ (no atoms), or is $[0,a]\cup[2\pi-b,2\pi]$ with $a+b=\delta$ and mass $\le2\omega_\nu(\delta)$.
(ii) Split $[s,t]$ into $K$ intervals of length $\le\delta$. (iii) For $\lambda=e^{i\theta}$, $B(\lambda,r)\cap\mathbb S^1$ is the open
arc centred at $\lambda$ of length $4\arcsin(r/2)>2r$, which contains $A(\theta,2r)$. (iv) $\Phi_\nu$ is continuous (no atoms) on
the compact $[-1,2\pi+1]$ and constant outside, hence uniformly continuous. $\square$

(For $|\lambda|>1$, $\nu(B(\lambda,r))\le\nu(B(\lambda/|\lambda|,r))$ since the nearest-point map to the closed disc is 1-Lipschitz
and fixes $\mathbb S^1$; so in fact $\rho^\sharp(r)=\sup_\theta\nu(B(e^{i\theta},r))$, but only (iii) is used.)

**Cited theorems.**
- *Lakshmi Priya, arXiv:2012.10302v1, Theorem 1.6.* Hypotheses: $\nu$ is a symmetric probability measure on $\mathbb S^1$ without
  atoms, $F_\nu$ the associated Gaussian plane wave. Conclusion: there are $a_\nu>0$ (depending on $\nu$) and $A>0$ such that for every
  $\varepsilon>0$ and $R>0$, $\mathbb P\{|N_R(F_\nu)/(\pi R^2)-c_{NS}(\nu)|>\varepsilon\}\le A\exp(-a_\nu\varepsilon^{16}/\omega_\nu(1/R))$.
  (Her Result 1.2 and Remark 1.4 give $c_{NS}(\nu)>0$ under these hypotheses, citing NS16.)
- *Lakshmi Priya, Theorem 1.8.* Hypotheses: $\nu$ has a density $\psi>0$ with respect to the uniform measure on $\mathbb S^1$, with
  $\sqrt\psi\in C^5(\mathbb S^1)$. Conclusion: for every $\kappa>0$ small enough there is $C_\kappa$ with
  $\mathbb P\{N_R(F_\nu)/(\pi R^2)\le\kappa\}\ge e^{-C_\kappa R}$ for every $R>0$ (sharpness of Theorem 1.6 for such $\nu$, where
  $\omega_\nu(1/R)\asymp1/R$).
- *NS16 Theorem 1 and Appendix C.3.* Under $(\rho1)$–$(\rho4)$, $\nu(\rho)>0$. Appendix C.3: $(\rho4)$ may be checked with
  $\operatorname{spt}\mu$ in the real-analytic closure of $\operatorname{spt}\rho$; for $m=2$ and an infinite
  $\operatorname{spt}\rho\subset\mathbb S^1$ that closure is $\mathbb S^1$, and $\mu$ = the uniform measure on $\mathbb S^1$
  (Fourier transform $J_0(|x|)$, positive at $0$, negative on a circle) works. (Approximating $\mu$ in the $C(Q)$-dual sense keeps
  the strict inequalities of $(\rho4)$ on the compact set $\partial D$ and at the interior point, which is why the closure suffices.)

**Lemma 9.2.** For atomless symmetric $\nu$ on $\mathbb S^1$: $(\rho1)$–$(\rho4)$ hold and $c_{NS}(\nu)=\nu(\rho)>0$.

*Proof.* $(\rho1)$: compact support. $(\rho2)$: no atoms. $(\rho3)$: a line through $0$ meets $\mathbb S^1$ in two points, which
carry no mass. $(\rho4)$: an atomless measure has infinite support, so NS16 Appendix C.3 applies. $\square$

**Proof of S(d).** Here $M_j=\int|\lambda|^jd\nu=1$ for every $j$, and $\rho_S=1$ for $S=B(0,1)$. So (a) (with $a=1$) gives absolute
constants $c\in(0,1]$, $C$, $R_0$ — the same for every probability measure on $\mathbb S^1$ — with, by Lemma 9.1(iii),(i),
$$\mathbb P\{N_R(F_\nu)=0\}\ \ge\ \tfrac18\exp\Bigl(-\frac{C\log R}{\omega^*_\nu(2c/R)}\Bigr)\ \ge\
\tfrac18\exp\Bigl(-\frac{C\log R}{\omega_\nu(2c/R)}\Bigr)\ \ge\ \tfrac18\exp\Bigl(-\frac{CK\log R}{\omega_\nu(1/R)}\Bigr),\qquad
R\ge R_0,\tag{9.1}$$
with $K=\lceil1/(2c)\rceil$ (Lemma 9.1(ii): $\omega_\nu(1/R)\le K\omega_\nu(2c/R)$). ($\mathbb P_*=\mathbb P$ by §0.) Now fix
$\kappa\in[0,c_{NS}(\nu))$ and put $\varepsilon=\frac12(c_{NS}(\nu)-\kappa)>0$. Then
$\{N_R=0\}\subset\{N_R\le\kappa\pi R^2\}\subset\{|N_R/\pi R^2-c_{NS}(\nu)|>\varepsilon\}$, so Theorem 1.6 and (9.1) give, for
$R\ge R_0$,
$$\frac{a_\nu\varepsilon^{16}}{\omega_\nu(1/R)}-\log A\ \le\ -\log\mathbb P\{N_R(F_\nu)\le\kappa\pi R^2\}\ \le\
-\log\mathbb P\{N_R(F_\nu)=0\}\ \le\ \log8+\frac{CK\log R}{\omega_\nu(1/R)}.\tag{9.2}$$
By Lemma 9.1(iv), $1/\omega_\nu(1/R)\to\infty$, so the speed $s_\kappa(R):=-\log\mathbb P\{N_R(F_\nu)\le\kappa\pi R^2\}$ satisfies
$c'/\omega_\nu(1/R)\le s_\kappa(R)\le C'\log R/\omega_\nu(1/R)$ for large $R$: Theorem 1.6 is sharp up to the factor $\log R$ for
every atomless $\nu$, at every $\kappa<c_{NS}(\nu)$ including the hole $\kappa=0$. $\square$

**Remarks 9.3.** (i) Under the hypotheses of Theorem 1.8, $\psi$ is bounded above and below, $\omega_\nu(\delta)\asymp\delta$, and
(9.1) is $e^{-CR\log R}$: weaker by $\log R$ than her $e^{-C_\kappa R}$ for small $\kappa>0$, but it covers $\kappa=0$ (her
theorem is for small positive $\kappa$) with absolute constants.
(ii) *New cases.* (1) $\psi(\theta)=c_\gamma|\sin\theta|^{-\gamma}$, $0<\gamma<1$: symmetric, positive, unbounded at
$\theta\in\{0,\pi\}$, $\omega_\nu(\delta)\asymp\delta^{1-\gamma}$; (9.2) gives
$e^{-CR^{1-\gamma}\log R}\le\mathbb P\{N_R\le\kappa\pi R^2\}\le Ae^{-aR^{1-\gamma}}$. Here $\sqrt\psi\notin C^5$ (Theorem 1.8 does
not apply) and $\nu$ is not Ahlfors regular (ball masses $\asymp r^{1-\gamma}$ at $e^{i0}$, $\asymp r$ elsewhere), so Hegde's
Theorem 1.3 does not apply. (2) Singular continuous $\nu$ with varying local dimension (e.g. $\frac12(\nu_1+\nu_2)$ with $\nu_i$
symmetrized Cantor-type measures of different dimensions $s_1<s_2$ on disjoint arcs): $\omega_\nu(\delta)\asymp\delta^{s_1}$ and
(9.2) gives the speed $R^{s_1}$ up to $\log R$; $\nu$ is not Ahlfors regular. (3) For $s$-Ahlfors regular $\nu$ on $\mathbb S^1$,
Hegde's Theorem 1.3 with his enclosed-extremum remark gives $\mathbb P\{N_R=0\}\ge e^{-CR^s\log^3R}$ ($e^{-CR\log R}$ if $s=1$);
(9.1) improves $\log^3R$ to $\log R$ for $s<1$.
(iii) The constants $c$, $C$, $R_0$, $K$ in (9.1) and in the upper bound of (9.2) are absolute; only the lower bound in (9.2)
depends on $\nu$ and $\kappa$ (through $a_\nu$, $A$ and $\varepsilon$).

---

## 10. Stretch (e): $\log R$ replaced by $\log(2+|\lambda_0|)$ for lower deviations ($\kappa>0$, $C^2$ paths)

**Cited lemmas** (`targets/ns09-lower-tail/constructor_A.md` §8, tagged [proved] there and checked in
`targets/ns09-lower-tail/AUDIT.md`, fix F5 = route (B) for Lemma 8.3). $H$ is the Cameron–Martin space of $F$,
$\|\int e^{i\lambda\cdot x}g\,d\rho\|_H=\|g\|_{L^2(\rho)}$ for Hermitian $g$.
- *Lemma 8.1.* For $h\in H$ and $E$ measurable for the completed law of $F|_D$: $\mathbb P(F\in E)\ge\mathbb P(F+h\in E)^2e^{-\|h\|_H^2}$.
- *Lemma 8.2(i).* If $B=B(\lambda_0,r)$, $\rho(B)>0$, $|\lambda_0|\ge r$, then $h_*(x)=\operatorname{Re}(e^{i\lambda_0\cdot x}\psi(x))$,
  $\psi(x)=\rho(B)^{-1}\int_Be^{i(\lambda-\lambda_0)\cdot x}d\rho(\lambda)$, lies in $H$ with $\|h_*\|_H^2=1/(2\rho(B))$, and
  $|\psi-1|\le r|x|$, $|\nabla\psi|\le r$, $|\nabla^2\psi|\le r^2$ (also $|\psi|\le1$).
- *Lemma 8.3.* Let $m\ge2$, let $F$ have $C^2$ paths and satisfy $(\rho1)$, $(\rho3)$, let $h\in C^2(\mathbb R^m)$ be deterministic,
  $G=F+h$, $O$ bounded open. For an orthonormal basis $(e_1,\dots,e_m)$, $\mathcal C=\{e\in\mathbb S^{m-1}:\angle(e,e_1)<0.05\}$,
  $(f_1(e),\dots,f_m(e))$ the image of the basis under the rotation in $\operatorname{span}(e_1,e)$ taking $e_1$ to $e$, and
  $Y_e=(G,\partial_{f_2(e)}G,\dots,\partial_{f_m(e)}G)$:
  $\ \mathbb E N(G;O)\le\sup_{e\in\mathcal C}\int_O\mathbb E[|\det DY_e(x)|\mid Y_e(x)=0]\,p_{Y_e(x)}(0)\,dx$.
- Measurability: under $(\rho1)$, $(\rho3)$, $N(F+h;O)$ is measurable for the completed law (Lemma 3.2 there, applied to $F+h$ as
  in its proof of Theorem 4(b)).

**Theorem S(e).** Let $m\ge2$, let $F$ have $C^2$ paths and satisfy $(\rho1)$ and $(\rho3)$, let $S$ be a non-empty bounded open
set and $\kappa>0$. Put $c:=\min(\frac1{100},\frac1{20\rho_S})$ and $\Lambda:=\int\lambda\lambda^{\mathsf T}d\rho$. There is
$C_\kappa=C(\kappa,m,K(0),\Lambda,M_4)<\infty$ such that for all $R\ge1$ and all $\lambda_0$ with $|\lambda_0|\ge1$,
$$\mathbb P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\ \ge\ \tfrac14\exp\Bigl(-\frac{C_\kappa\log(2+|\lambda_0|)}{\rho(B(\lambda_0,c/R))}\Bigr).\tag{10.1}$$

*Proof.* Fix $R\ge1$, $|\lambda_0|\ge1$, $r:=c/R\le\frac1{100}$, $B:=B(\lambda_0,r)$, and assume $\rho(B)>0$ (otherwise (10.1) is
trivial). Let $h:=A\,h_*$ with $A\ge1$ chosen in Step 3. For $x\in\overline{RS}$, $|x|\le\rho_SR$, so $r|x|\le\frac1{20}$ and
$|\psi(x)|\ge0.95$; write $e^{i\lambda_0\cdot x}\psi(x)=a(x)+ib(x)$, so $a^2+b^2\ge0.9$ and $|b|\le1$. Then $h=Aa$,
$\nabla h=A(-b\lambda_0+\operatorname{Re}(e^{i\lambda_0\cdot x}\nabla\psi))$, and
$$|h|\le A,\qquad|\nabla h|\le A(|\lambda_0|+r)\le1.01A|\lambda_0|,\qquad|\nabla^2h|\le A(|\lambda_0|+r)^2\le1.03A|\lambda_0|^2.\tag{10.2}$$
Take $e_2:=\lambda_0/|\lambda_0|$ and $e_1\perp e_2$ ($m\ge2$), complete to an orthonormal basis, and let $\mathcal C$, $f_j(e)$, $Y_e$
be as in Lemma 8.3; the rotation angle is $<0.05$, so $\angle(f_2(e),e_2)<0.05$. Put $Z_e:=(F,\partial_{f_2}F,\dots,\partial_{f_m}F)$
and $v_e:=(h,\partial_{f_2}h,\dots,\partial_{f_m}h)$, so $Y_e=Z_e+v_e$.

*Step 1 (density).* $Z_e(x)\sim N(0,\Sigma_e)$ with $\Sigma_e=\operatorname{diag}(K(0),(f_i^{\mathsf T}\Lambda f_j)_{i,j\ge2})$, since
$F(x)$ and $\nabla F(x)$ are independent ($\nabla K(0)=0$). $\Lambda$ is positive definite by $(\rho3)$ ($u^{\mathsf T}\Lambda u=\int(\lambda\cdot u)^2d\rho=0$
would put $\rho$ on $u^\perp$). With $\sigma_-:=\min(K(0),\lambda_{\min}(\Lambda))>0$, $\sigma_+:=\max(K(0),\lambda_{\max}(\Lambda))$:
$p_{Y_e(x)}(0)=p_{Z_e(x)}(-v_e(x))\le(2\pi\sigma_-)^{-m/2}\exp(-|v_e(x)|^2/(2\sigma_+))$. Now
$\partial_{f_2}h=A(-(\lambda_0\cdot f_2)\,b+\operatorname{Re}(e^{i\lambda_0\cdot x}\partial_{f_2}\psi))$ with
$|\lambda_0\cdot f_2|\ge|\lambda_0|\cos0.05\ge0.998$ and $|\partial_{f_2}\psi|\le r\le0.01$, so $|\partial_{f_2}h|\ge A(0.998|b|-0.01)_+$
and
$$|v_e|^2\ge h^2+(\partial_{f_2}h)^2\ge A^2\bigl(a^2+b^2-0.004b^2-0.02|b|\bigr)\ge A^2(0.9-0.024)\ge0.8A^2$$
(if $0.998|b|<0.01$, use $a^2\ge0.9-10^{-4}$ instead). Hence $p_{Y_e(x)}(0)\le(2\pi\sigma_-)^{-m/2}e^{-0.4A^2/\sigma_+}$ on
$\overline{RS}$, uniformly in $e\in\mathcal C$. This is where $|\lambda_0|\ge1$ is used: wherever the wave is small, its derivative
across the wave fronts is large.

*Step 2 (Jacobian).* On $\{Y_e(x)=0\}$, $|\det DY_e(x)|=|\partial_{f_1}G|\,|\det(\partial_{f_i}\partial_{f_j}G)_{i,j\ge2}|$ (expand
along the first row, which is $(\partial_{f_1}G,0,\dots,0)$). $W:=(\partial_{f_1}F,(\partial_{f_i}\partial_{f_j}F)_{i,j\ge2})(x)$ and
$Z_e(x)$ are jointly Gaussian; given $Z_e(x)=z$, $W$ is Gaussian with mean $L_ez$, $\|L_e\|\le\|\operatorname{Cov}(W,Z_e)\|/\sigma_-
\le C(M_0,M_2,M_4)/\sigma_-$, and covariance $\le\operatorname{Cov}(W)$ (entries $\le M_2+M_4$). With $\partial_{f_1}G=W_1+\partial_{f_1}h$,
$\partial_{f_i}\partial_{f_j}G=W_{ij}+\partial_{f_i}\partial_{f_j}h$, Hölder's inequality and Gaussian moments give, by (10.2),
$$\mathbb E[|\det DY_e(x)|\mid Y_e(x)=0]\le C_F\,(1+|v_e|+|\nabla h|+|\nabla^2h|)^m\le C_F\,(6A|\lambda_0|^2)^m,$$
$C_F=C(m,\sigma_-,M_0,M_2,M_4)$ (using $|v_e|\le|h|+|\nabla h|$, $A\ge1$, $|\lambda_0|\ge1$).

*Step 3 (count).* Lemma 8.3 with $O=RS$ gives
$\mathbb E N(F+h;RS)\le C_5A^m|\lambda_0|^{2m}e^{-0.4A^2/\sigma_+}\operatorname{vol}(RS)$, $C_5:=6^mC_F(2\pi\sigma_-)^{-m/2}$. Let
$C_6:=\sup_{A>0}A^me^{-0.2A^2/\sigma_+}<\infty$ and
$$A^2:=1+5\sigma_+\bigl[2m\log(2+|\lambda_0|)+\log_+(2C_5C_6/\kappa)\bigr].$$
Then $A^me^{-0.4A^2/\sigma_+}\le C_6e^{-0.2A^2/\sigma_+}\le C_6(2+|\lambda_0|)^{-2m}\min(1,\kappa/(2C_5C_6))$, so
$\mathbb E N(F+h;RS)\le\frac\kappa2\operatorname{vol}(RS)$, and by Markov's inequality
$\mathbb P\{N(F+h;RS)<\kappa\operatorname{vol}(RS)\}\ge\frac12$.

*Step 4 (transfer).* Lemma 8.1 with $E_\kappa=\{N(\cdot\,;RS)<\kappa\operatorname{vol}(RS)\}$ and $\|h\|_H^2=A^2/(2\rho(B))$ gives
$\mathbb P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\ge\frac14\exp(-A^2/(2\rho(B)))$. As $\log(2+|\lambda_0|)\ge\log3$,
$A^2\le C_\kappa\log(2+|\lambda_0|)$ with $C_\kappa:=1/\log3+5\sigma_+[2m+\log_+(2C_5C_6/\kappa)/\log3]$. $\square$

**Corollary 10.1.** Let $m\ge2$, let $F$ have $C^2$ paths and satisfy $(\rho1)$–$(\rho3)$, and let $S$ be bounded, open, convex,
$0\in S$. If for some $\kappa>0$ there are $c_1>0$, $C_1$ with $\mathbb P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\le C_1e^{-c_1R^m}$ for
all large $R$, then $\rho=p\,d\lambda$ with $p\in L^\infty_{\rm loc}$ and $p(\lambda)\le C\log(2+|\lambda|)$ for a.e. $\lambda\in\mathbb R^m$.

*Proof.* By (10.1), for large $R$ and $|\lambda_0|\ge1$: $C_\kappa\log(2+|\lambda_0|)/\rho(B(\lambda_0,c/R))\ge c_1R^m-\log(4C_1)\ge
\frac12c_1R^m$, i.e. $\rho(B(\lambda,r))\le C_7\log(2+|\lambda|)\,r^m$ for $|\lambda|\ge1$, $0<r\le r_0$, with $C_7=2C_\kappa/(c_1c^m)$.
Let $U\subset\{|\lambda|>1\}$ be open with $\log(2+|\lambda|)\le L$ on $U$, $K\subset U$ compact and $K\subset V\subset U$, $V$ open.
The balls $B(\lambda,r)$, $\lambda\in K$, $r<\min(r_0,\operatorname{dist}(K,V^c))$, cover $K$; the Besicovitch covering theorem gives a
countable subcover of overlap $\le N_m$, so $\rho(K)\le C_7L\omega_m^{-1}N_m|V|$; letting $|V|\downarrow|K|$ and using inner
regularity, $\rho|_U\le C_7LN_m\omega_m^{-1}\,d\lambda$. Applied to $U_j=\{\max(1,j)<|\lambda|<j+2\}$ with $L=\log(4+j)\le2\log(2+|\lambda|)$
on $U_j$, this gives a density $p\le2C_7N_m\omega_m^{-1}\log(2+|\lambda|)$ on $\{|\lambda|>1\}$. By (18)(b) (the contrapositive of
its first sentence), $\rho|_{B(0,2)}$ is absolutely continuous with a bounded density. $\square$

**Remarks 10.2.** (i) For $\kappa>0$ and $C^2$ paths, (10.1) replaces the factor $\log R$ of (a) by $\log(2+|\lambda_0|)$. It says
nothing about holes: a first-moment bound only controls $\mathbb P\{N\ge\kappa\operatorname{vol}\}$, and for $\{N=0\}$ the factor
$\log R$ is the Borell–TIS level of $\sup_{RS}|G|$ (or, by first moments, $\log\operatorname{vol}(RS)$).
(ii) The polynomial factor $|\lambda_0|^{2m}$ comes from the Jacobian (second derivatives of the shift) and forces
$A^2\asymp\log|\lambda_0|$; whether $\log(2+|\lambda|)$ can be removed from Corollary 10.1 (i.e. whether a bounded density is
necessary) is not addressed.
(iii) *What remains between (16) and Corollary 10.1* (for $C^2$ fields): densities with $p\le C\log(2+|\lambda|)$ that violate the
amalgam condition of (16), in particular bounded densities outside the amalgam class; e.g. spikes of height $\log k$ (or $1$) and
width $e^{-k}$ at $ke_1$ added to $e^{-|\lambda|^2}$.
(iv) For the density of S(c), (10.1) with $|\lambda_k|=k\le\log R$ gives
$\mathbb P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\ge\exp(-C_\kappa'R^\varepsilon\log\log R)$ for large $R$.
(v) Every bounded open $S$ is allowed in (10.1) (Lemma 8.3 takes any bounded open $O$); convexity enters only through (18)(b) in
Corollary 10.1.

---

## 11. Literature (deliverable 6)

**Searches done** (10:21–10:52 PT; raw outputs in `/tmp/spikeA/`).
1. *arXiv API* (`https://export.arxiv.org/api/query`, helper `/tmp/spikeA/arxq.sh`, newest first, 60 results per query):
   `abs:"nodal components"` (17 hits, all screened); `abs:"nodal" AND abs:"hole probability"` (0);
   `abs:"nodal components" AND abs:"large deviation"` (0); `abs:"nodal domains" AND abs:"lower concentration"` (0);
   `abs:"nodal components" AND abs:"lower tail"` (0); `abs:"nodal components" AND abs:"plane wave"` (0);
   `abs:"Nazarov-Sodin" AND abs:"concentration"` (2); `abs:Nazarov AND abs:Sodin AND abs:lower` (6);
   `abs:nodal AND abs:Gaussian AND abs:hole` (2, unrelated); `abs:nodal AND abs:Gaussian AND abs:deviations` (4);
   `abs:"nodal" AND abs:"spectral measure" AND abs:"deviation"` (0); `all:"hole probability" AND all:"stationary Gaussian"` (0);
   `all:"nodal" AND all:"undercrowding"` (0); `all:"nodal" AND all:"spectral measure" AND all:"lower tail"` (0);
   `all:"number of nodal domains" AND all:"exponential" AND all:"stationary"` (0); `all:"nodal" AND all:"Cameron-Martin"` (0).
2. *Citation index* (OpenAlex): the works citing NS16 (OpenAlex W2964120864, DOI 10.15407/mag12.03.205; 164 citing records
   retrieved, titles screened, list in `/tmp/spikeA/oa_cites_ns16.txt`). Those on deviations, holes or concentration: Hegde 2026
   (arXiv:2612.12353), Lakshmi Priya (AIHP 2026), an overcrowding estimate for the nodal volume (IMRN 2022), BMM25, MW26, Ancona's
   rarefaction paper, ANW25 ($m=1$), fluctuation and variance papers. None treats spectral concentration away from the origin and
   nodal holes or lower tails.
3. *Web search*: "probability of no nodal components stationary Gaussian field singular spectral measure high frequency lower
   bound"; "lower deviations/lower tail number of nodal domains Gaussian field spectral density unbounded 2025 2026"; bibliographic
   searches for Feldheim–Feldheim–Lakshmi Priya, Kurlberg–Wigman, Sartori, Rivera. Found: Hegde 2026; Rivera, *Hole probability
   for nodal sets of the cut-off Gaussian free field*, Adv. Math. 319 (2017) 1–39 (persistence of the cut-off GFF on a surface:
   the nodal set avoids a domain, a different event); Rivera, *Expected number of nodal components for cut-off fractional Gaussian
   fields* (arXiv:1801.06999); BMW19; Sartori, EJP 29 (2024) (universality of $c_{NS}$ for non-Gaussian spherical harmonics;
   unrelated to tails); Kurlberg–Wigman, Adv. Math. 330 (2018) 516–552.
4. Full texts read in the relevant places: NS16 (§1, Appendix C), Lakshmi Priya arXiv:2012.10302v1 (§1.4, §4 notation, Theorems
   1.6, 1.8), Hegde arXiv:2612.12353v1 (§1.1, Theorems 1.1, 1.3, Example 1.5), Feldheim–Feldheim–Muirhead arXiv:2605.20587 (abstract,
   Theorems 1–5 list), Feldheim–Feldheim–Lakshmi Priya arXiv:2303.14808v3 (Theorems 1, 2, Proposition 1.1, §3, §1.6),
   Kurlberg–Wigman arXiv:1707.00766 (§1, proof of Theorem 1.5, Appendix).

**Closest works and how they relate.**
- *Feldheim–Feldheim–Lakshmi Priya* (J. Anal. Math. 158 (2026) 211–232; arXiv:2303.14808), Proposition 1.1 and §3, $m=1$: "estimating
  the probability that $F$ closely imitates a pure wave". The same split (one Gaussian coefficient on the normalized indicator of
  $\pm I$, $I$ a frequency window of width $\frac1{5T}$, the rest independent) gives
  $\mathbb P(N(T)/T\in[\frac{X-2\varepsilon}\pi,\frac{X+2\varepsilon}\pi])\ge e^{-cT}$, with every $c>0$ allowed if
  $\mu([X-\delta,X+\delta])/2\delta$ is unbounded; after their Conjecture 3 they note that exponential concentration fails away from
  $\pm\pi\mathbb E N(1)$ for an unbounded density or a singular component. In $m=1$ a pure wave of frequency $X$ has $X/\pi$ zeros per
  unit length, so spectral mass at high frequency produces *overcrowding*; in $m\ge2$ a pure wave has *no* compact nodal component,
  which is what Lemma 3.1 exploits. They control the remainder by small-ball probabilities $e^{-c_LT}$ (Anderson's inequality and the
  Gaussian correlation inequality); at volume scale this would cost $e^{-cR^m}$, so we use Borell–TIS at level $\sqrt{\log R}$.
  This is the precedent of S(a) and must be credited.
- *Sheet item (18)* (`targets/ns09-lower-tail`): (18)(a) is a low-frequency positive bump with Borell–TIS (as in the sharpness part of
  (11), also FFM26); S(a) moves this to frequencies $|\lambda_0|\ge1$ with a random circular amplitude instead of a deterministic shift,
  and needs Lemma 3.1 instead of positivity. (18)(b) handles bounded frequencies with a Kac–Rice count; S(e) is its proof with the
  dependence on $|\lambda_0|$ made explicit (Steps 1–3 of §10 are new; Lemmas 8.1–8.3 are cited).
- *Hegde* (arXiv:2612.12353): Theorem 1.1 bounds critical-point holes above by $\exp(-c/m_R)$, $m_R=\sup_\eta\nu(B(\eta,1/R))$ for the
  weighted measure $\nu=|\xi|^2(1+|\xi|^2)^{\lfloor d/2\rfloor+1}\mu$, a local-mass quantity of the same kind as $\rho^\sharp$, for the
  smaller event; Theorem 1.3 gives $cR^s\le I_R\le CR^s(\log R)^{d+1}$ for symmetric $s$-Ahlfors-regular compactly supported spectral
  measures with spanning support under (A) or (B) ($CR^s\log R$ if $s=d$, or $s=d-1$ and $E\subset\mathbb S^{d-1}$), and with his remark
  that a closed nodal curve encloses an extremum this bounds $\mathbb P\{N=0\}$ below. S(a) gives $e^{-CR^s\log R}$ for nodal holes of
  every compactly supported $s$-Ahlfors-regular spectrum $\rho\ne\delta_0$ (with the threshold of $\rho^\sharp$ lowered to $|\lambda_1|$
  for some $\lambda_1\in\operatorname{spt}\rho\setminus\{0\}$, Remark 6.2(iii)), and $e^{-C\log R/\rho^\sharp(c/R)}$ for every $\rho$,
  for the larger event $\{N_S=0\}$.
- *Lakshmi Priya* (AIHP 62 (2026); arXiv:2012.10302): Theorems 1.6 and 1.8 as quoted in §9. S(d) shows that the speed of Theorem 1.6 is
  sharp up to $\log R$ for every atomless $\nu$; she proves sharpness (without $\log R$, for small $\kappa>0$) when $\psi>0$,
  $\sqrt\psi\in C^5$.
- *Kurlberg–Wigman* (Adv. Math. 330 (2018); arXiv:1707.00766), Appendix: for the uniform measure on three antipodal pairs of the unit
  circle, a stable wave configuration without compact nodal domains gives
  $\mathbb P\{N(f_\rho;R)/(4R^2)<\varepsilon\text{ for all }R\ge R_0\}>0$ — the atomic endpoint of S(a) (no concentration at all).
- *RV19, BMR20, BMW19 (Definition 1.4, nodal lower concentration), McA26*: polynomial lower-tail bounds under covariance decay. They
  are upper bounds on the lower tail and are compatible with S(a); S(b), (c) show that under the NS16 axioms alone no volume-speed (or
  even $R^\varepsilon$-speed) lower tail can hold.
- *FFM26* (arXiv:2605.20587): persistence for spectral singularities at the origin (the low-frequency mechanism of (18)(a) and (20));
  unrelated to spikes at $|\lambda|\ge1$, where the hole is not a persistence event ($F$ changes sign throughout $RS$).

**Verdicts.**
| Claim | Verdict |
|---|---|
| L1 (spectral split), L3, L4 | KNOWN techniques (Gaussian Hilbert space, regression, Dudley, Borell–TIS); the split is that of FFP26 §3 for $m=1$ |
| L2 (Lemma 3.1) | elementary; NEW AS FAR AS WE CAN TELL as a stated lemma (that a pure plane wave has no compact nodal component is folklore; KW18 use a stable configuration of this kind) |
| S(a) | NEW AS FAR AS WE CAN TELL for $m\ge2$ (every finite symmetric $\rho$ with $M_{2+2a}<\infty$, frequencies escaping to infinity, any bounded open $S$); mechanism credited to FFP26 Proposition 1.1 ($m=1$) and (18)(a) |
| S(b) | NEW AS FAR AS WE CAN TELL; complements (18)(b) |
| S(c), (c$'$) | NEW AS FAR AS WE CAN TELL: no example satisfying $(\rho1)$–$(\rho4)$ with a smooth positive locally bounded density and subexponential-in-$R^\varepsilon$ nodal holes was found |
| S(d) | NEW AS FAR AS WE CAN TELL for general atomless $\nu$; known special cases: Pri26 Theorem 1.8 (stronger there), Heg26 Theorem 1.3 (Ahlfors-regular $\nu$, up to $\log^3R$) |
| S(e), Corollary 10.1 | NEW AS FAR AS WE CAN TELL; the method is that of (18)(b) |

---

## 12. Steps an auditor should attack hardest

1. **Lemma 3.1** (§3): that near every zero in $\overline{RS}$ the zero set is a graph over an open ball of $u^\perp$, that a compact
   component $\Sigma\subset RS$ attains $\max_\Sigma x\cdot v$ at a point where the graph representation gives a contradiction, and the use
   of $m\ge2$; check that the hypotheses are needed only on $\overline{RS}$ although $\Sigma$ is a component of $Z(F)$ in $\mathbb R^m$.
2. **Lemma 2.1**: circularity of $A$ needs $B_+\cap(-B_+)=\emptyset$; the factor $4$ in $\mathbb E|A(0)|^2$; independence of $A$ and $G$
   (orthogonality of real and imaginary parts to $J(\cdot\,\mathbf 1_{\mathbb R^m\setminus B})$).
3. **Lemma 4.1 / Corollary 4.2**: the regression $B^\perp=B-k(y)B(0)$ with $\nabla k(0)\ne0$ in general (hence the cap $|B(0)|\le3s$);
   uniformity of $M_1$ over all probability measures on the unit ball; the scale condition $c\le c_0$ so that $R\bar S$ has
   normalized diameter $\le\delta_*$.
4. **Lemma 5.1**: uniformity of $C_1$ in $\lambda_0$ and in the removed balls through $\rho_G\le\rho$ and the canonical-metric bound
   with $b=\min(a,1)$; the count $N_R$ of unit cubes; the Dudley constant.
5. **Assembly of S(a)** (§6): $\lambda_0$ with $\rho(B(\lambda_0,r))\ge\frac12\rho^\sharp(r)$ (the supremum need not be attained), the
   condition $t\ge\sigma_A$, the value of $R_0$; inner probability when $(\rho1')$ or $(\rho3)$ fail.
6. **S(c$'$)**: that the constants of (a) depend on $\rho$ only through upper bounds for $M_0,M_2,M_4$ (Remark 6.2(v)), so that
   $(w_k)$ can be chosen after them; the index bookkeeping with $R'_k$.
7. **S(d)**: arcs versus balls (Lemma 9.1(iii)), $\omega_\nu$ versus $\omega^*_\nu$, the use of Theorem 1.6 "for every $\varepsilon>0$
   and every $R>0$", and $c_{NS}(\nu)>0$ via NS16 Appendix C.3 (NS16's $2\pi$ convention is harmless: $(\rho4)$ is dilation invariant).
8. **S(e)** (§10): the lower bound $|v_e|^2\ge0.8A^2$ (it uses $|\lambda_0|\ge1$, $r\le0.01$, $r\rho_SR\le\frac1{20}$ and only
   one transverse derivative); the conditional moment bound in Step 2; that Lemma 8.3 applies (its hypotheses: $C^2$ paths,
   $(\rho1)$, $(\rho3)$, deterministic $C^2$ shift, bounded open $O$); measurability of $E_\kappa$ for $F+h$.
9. **Corollary 10.1**: the Besicovitch step and the use of (18)(b) (which needs $S$ convex, $0\in S$, $(\rho1)$–$(\rho3)$) for
   $|\lambda|\le1$.

---

## 13. Proposed text for the N095 sheet (item number left as (N); nothing has been put into the sheet)

**Answer box.** Replace "and for $m\ge2$ and $C^2$ paths a lower tail at speed $R^m$ forces a locally bounded spectral density." by:

> and for $m\ge2$ and $C^2$ paths a lower tail at speed $R^m$ forces a spectral density $p\in L^\infty_{\rm loc}$ with
> $p(\lambda)=O(\log(2+|\lambda|))$; without such control at high frequencies the probability of having no nodal component in $RS$
> can be as large as $e^{-CR^\varepsilon\log R}$, even for smooth positive spectral densities with all moments finite, and for
> planar monochromatic waves Lakshmi Priya's speed is sharp up to $\log R$ for every atomless spectral measure.

**Item.**
```latex
\item[(N)] \emph{High-frequency spectral spikes.} Let $m\ge2$, let $F$ be a centred stationary Gaussian field on $\R^m$ with
covariance $\int e^{i\lambda\cdot x}d\rho(\lambda)$, where $\int|\lambda|^{2+2a}d\rho<\infty$ for some $a>0$, let $S$ be a
non-empty bounded open set, let $N_S(R;F)$ be the number of components of $Z(F)$ contained in $RS$ (inner probability if it is not
measurable; it is under $(\rho1)$--$(\rho3)$), and let $\rho^\sharp(r)=\sup_{|\lambda|\ge1}\rho(B_r(\lambda))$.
(a) There are $c=c(m,S)>0$ and $C,R_0<\infty$ with $\P\{N_S(R;F)=0\}\ge\frac18\exp(-C\log R/\rho^\sharp(c/R))$ for $R\ge R_0$.
The threshold $1$ in $\rho^\sharp$ may be replaced by any fixed $\lambda_{\min}>0$ (this changes $c$ and $C$).
(b) If $\rho^\sharp(r)/(r^m\log\frac1r)$ is unbounded as $r\to0$, then $\limsup_{R\to\infty}R^{-m}\log\P\{N_S(R;F)=0\}=0$. So a lower
tail at speed $R^m$ forces $\rho(B_r(\lambda))\le Cr^m\log\frac1r$ for $|\lambda|\ge1$ and small $r$.
(c) For $\varepsilon\in(0,m)$, $\psi$ a radial $C^\infty$ bump with $\mathbf 1_{B_{1/2}}\le\psi\le\mathbf 1_{B_1}$ and
$p(\lambda)=e^{-|\lambda|^2}+\sum_{k\ge1}e^{(m-\varepsilon)k}\bigl[\psi(e^k(\lambda-ke_1))+\psi(e^k(\lambda+ke_1))\bigr]$, the
spectral density $p$ is even, smooth, positive, bounded on bounded sets, with all moments finite and $(\rho1)$--$(\rho4)$, and
$-\log\P\{N_S(R;F)=0\}\le CR^\varepsilon\log R$ for large $R$. For every $\omega(R)\to\infty$ a density of the same kind has
$\P\{N_S(R;F)=0\}\ge R^{-\omega(R)}$ for large $R$.
(d) Let $m=2$, let $\nu$ be an atomless symmetric probability measure on $\mathbb S^1$, $F_\nu$ the field with spectral measure
$\nu$, $N_R$ the number of components of $Z(F_\nu)$ contained in $B(R)$, and $\omega_\nu$ the modulus of continuity of the
distribution function of $\nu$ as in \cite{Pri26}. There are absolute constants $C,R_0$ with
$\P\{N_R=0\}\ge\frac18\exp(-C\log R/\omega_\nu(1/R))$ for $R\ge R_0$. With \cite[Theorem~1.6]{Pri26}, for every
$\kappa\in[0,c_{NS}(\nu))$, $a/\omega_\nu(1/R)-C'\le-\log\P\{N_R\le\kappa\pi R^2\}\le C\log R/\omega_\nu(1/R)$, $a=a(\nu,\kappa)>0$.
(e) If $F$ has $C^2$ paths and satisfies $(\rho1)$ and $(\rho3)$, then for every $\kappa>0$ there are $c=c(S)>0$ and
$C_\kappa<\infty$ with
\[
\P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\ge\tfrac14\exp\bigl(-C_\kappa\log(2+|\lambda_0|)/\rho(B_{c/R}(\lambda_0))\bigr)
\qquad(R\ge1,\ |\lambda_0|\ge1).
\]
Hence, with (18)(b), for $C^2$ paths, $(\rho1)$--$(\rho3)$ and $S$ convex with $0\in S$, a lower tail at speed $R^m$ for one
$\kappa>0$ forces $\rho=p\,d\lambda$ with $p\in L^\infty_{\rm loc}$ and $p(\lambda)\le C\log(2+|\lambda|)$.
```

**Proof in brief.**
```latex
(N)(a): take $|\lambda_0|\ge1$ with $\rho(B_{c/R}(\lambda_0))\ge\frac12\rho^\sharp(c/R)$ and split
$F=\operatorname{Re}(A(x)e^{i\lambda_0\cdot x})+G$ by restricting the spectral measure to $B_{c/R}(\pm\lambda_0)$: $A$ is a circular
complex Gaussian field with spectrum in $B_{c/R}(0)$ and $\E|A(0)|^2=4\rho(B_{c/R}(\lambda_0))$, independent of $G$, whose spectral
measure is at most $\rho$. With $t\asymp\sqrt{\log R}$ the event $\{\inf_{R\bar S}|A|\ge t,\ \sup_{R\bar S}|\nabla A|\le t/4\}$ costs
$\exp(-Ct^2/\rho(B_{c/R}(\lambda_0)))$ (regression on $A(0)$ and Dudley's bound), and $\{\sup_{R\bar S}(|G|+|\nabla G|)\le t/4\}$ has
probability at least $\frac12$ (Borell--TIS on unit cubes and a union bound, uniformly in $\lambda_0$). On both events every zero of $F$
in $R\bar S$ has $|\partial_uF|\ge0.46\,t|\lambda_0|$, $u=\lambda_0/|\lambda_0|$, so $Z(F)\cap R\bar S$ is locally a graph over open
balls of $u^\perp$ and a linear function $x\cdot v$, $v\perp u$, has no local maximum on it; a compact component in $RS$ would carry
one ($m\ge2$). (b), (c) and (d) follow from (a): in (c) the bump pair at $\pm ke_1$ with $e^{-k}\asymp R^{-1}$ gives
$\rho^\sharp(c/R)\gtrsim R^{-\varepsilon}$, and $(\rho4)$ holds by \cite[Appendix~C.2]{NS16}; in (d) arcs of length $2r$ lie in balls of
radius $r$, $\omega_\nu$ is subadditive, and $c_{NS}(\nu)>0$ by \cite[Appendix~C.3]{NS16}. (e) is the proof of (18)(b) with the
Cameron--Martin shift $A\operatorname{Re}(e^{i\lambda_0\cdot x}\psi)$, $\psi$ the normalized spectral bump on $B_{c/R}(\lambda_0)$: as
$|\lambda_0|\ge1$, at every point of $RS$ the shift and its derivative across the wave fronts together have length at least $0.89A$, so the
Kac--Rice integrand is at most $CA^m|\lambda_0|^{2m}e^{-cA^2}$ and $A^2\asymp\log(2+|\lambda_0|)$ makes the mean count less than
$\frac\kappa2\operatorname{vol}(RS)$; the bound on $p$ follows by Besicovitch covering.
```

**Credit** (to follow the paragraph on (22), the last item when this file was written).
```latex
(N) is new as far as we can tell. Its mechanism, a field that imitates a pure wave of large random amplitude at a frequency carrying
much spectral mass, is that of \cite[Proposition~1.1]{FFP26} for $m=1$, where a pure wave of frequency $X$ has $X/\pi$ zeros per unit
length, so spectral mass at high frequency causes overcrowding of zeros; for $m\ge2$ a pure wave has no compact nodal component,
which is what (N)(a) uses. (N)(a) is the mechanism of (18)(a) moved away from the origin, and (N)(e) is the proof of (18)(b) with the
dependence on the frequency made explicit. For compactly supported symmetric $s$-Ahlfors-regular spectral measures (under the
conditions of \cite[Theorem~1.3]{Heg26}), \cite[Theorem~1.3]{Heg26} bounds critical-point holes, hence $\P\{N_S(R;F)=0\}$, below by
$e^{-CR^s(\log R)^{m+1}}$; (N)(a) gives $e^{-CR^s\log R}$ there and applies to every spectral measure. For $m=2$, \cite[Theorem~1.8]{Pri26} proves the sharpness of \cite[Theorem~1.6]{Pri26}, without the factor
$\log R$ and for small $\kappa>0$, for spectral densities $\psi>0$ with $\sqrt\psi\in C^5$; (N)(d) gives it up to $\log R$ for every
atomless $\nu$, including $\kappa=0$. For spectral measures with finitely many atoms the count need not concentrate at all
\cite[Appendix]{KW18}.
```

**"Still open".** Replace "the lower tail at speed $R^m$ for stationary fields with a bounded spectral density outside the
Cameron--Martin condition of (16), and for locally bounded spectral densities that are unbounded at infinity (between (16) and (18));"
by:
```latex
the lower tail at speed $R^m$ for stationary fields with a bounded spectral density outside the Cameron--Martin condition of (16),
and, for $C^2$ fields, with an unbounded spectral density $p\le C\log(2+|\lambda|)$ (between (16) and (N)(e)); whether the factor
$\log(2+|\lambda_0|)$ in (N)(e), and the factor $\log R$ in (N)(a) and (N)(d), can be removed;
```

**Bibitems** (new; data checked at 10:57 PT against Crossref, `api.crossref.org/works/<DOI>`: J. Anal. Math. 158, no. 1,
211–232, online 3 Dec 2025, print May 2026; Adv. Math. 330, 516–552, May 2018; titles and authors also against the arXiv API
records of 2303.14808v3 and 1707.00766v3).
```latex
\bibitem{FFP26} N.~D.~Feldheim, O.~N.~Feldheim, M.~E. Lakshmi Priya, \emph{A sharp transition in zero overcrowding and undercrowding
probabilities for stationary Gaussian processes}, J.\ Anal.\ Math.\ \textbf{158} (2026), no.~1, 211--232, DOI 10.1007/s11854-025-0426-8;
arXiv:2303.14808 (proposition numbers refer to the arXiv version).
\bibitem{KW18} P.~Kurlberg, I.~Wigman, \emph{Variation of the Nazarov--Sodin constant for random plane waves and arithmetic random
waves}, Adv.\ Math.\ \textbf{330} (2018), 516--552, DOI 10.1016/j.aim.2018.03.026; arXiv:1707.00766.
```
Existing bibitems used unchanged: NS16 (Appendix C is in arXiv:1507.02017), Pri26, Heg26. Audit record line to add after the audit:
"item (N): `targets/spike-lower-tail/AUDIT.md`".
