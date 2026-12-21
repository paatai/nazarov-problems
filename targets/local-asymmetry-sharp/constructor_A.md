Curated by Paata Ivanisvili

# The sharp local asymmetry bound $a/\log\lambda$ on smooth surfaces (N081), and the scale at which $1/\log\lambda$ asymmetry stops (N083(a))

- **Problems.** Main target N081 (catalog P034-Q1): remove the factor $\sqrt{\log\log\lambda}$ from the local asymmetry theorem of
  Nazarov, Polterovich and Sodin (NPS). Second result, by the same method: N083, question (a) (catalog P034-Q3), the slowest decay of radii at which
  the $1/\log\lambda$ asymmetry can occur.
- **Times (PT, Monday 21 December 2026).** Target chosen 12:58; first complete version of this report 13:11; last revision: see the last line of the file.
- **STATUS: PROVED (constructor's proof, not yet audited).**

**What exactly is proved.** *(Part I, N081, complete answer.)* Let $(S,g)$ be a compact connected surface without boundary with a $C^\infty$ metric. There is
$a=a(g)>0$ such that for every $\lambda\ge3$, every real eigenfunction $\Delta_gf+\lambda f=0$, $f\not\equiv0$, and every metric disc $D$ of radius below the
injectivity radius with $\{f>0\}\cap\frac12D\ne\varnothing$,
$$\operatorname{Area}(\{f>0\}\cap D)\ \ge\ \frac{a}{\log\lambda}\operatorname{Area}(D).$$
This is the conjecture on the sheet; by NPS Theorem 1.5 the order $1/\log\lambda$ is best possible. The companion form for Schrödinger equations (NPS
Theorem 3.2 without $\sqrt{\log\log}$) is proved too. *(Part II, N083(a), complete answer.)* For $\lambda\ge\lambda_0(g)$ and every such disc $D$ of radius
$R\ge\lambda^{-1/2}$ the bound improves to $\frac{b}{\log\lambda}\,(1+\log\min(R\sqrt\lambda,\log\lambda))$, $b=b(g)>0$. Hence a ratio $\le C/\log\lambda_i$ with a
fixed $C$ along $\lambda_i\to\infty$ forces $r_i=O(\lambda_i^{-1/2})$: the wavelength is the slowest possible scale. On the round sphere every sequence with
$r_i=O(\lambda_i^{-1/2})$ does occur, by Theorem (D) on the N083 sheet (verified earlier in this project), so the admissible radii are characterised exactly.

**What is not claimed.** No explicit constants. No statement for metrics that are less regular than $C^\infty$. No matching upper bound for the factor
$\log\min(R\sqrt\lambda,\log\lambda)$ in Part II (known examples have a factor of order $R\sqrt\lambda$ there). Nothing in dimension $\ge3$. The question N082
(bi-Lipschitz factorization) is not touched; it is by-passed.

**External inputs.** (i) The doubling estimate of Donnelly–Fefferman in the form of NPS Theorem 4.1; (ii) isothermal coordinates; (iii) for the "conversely" in
Part II only, the verified theorem (D) of the N083 sheet. Everything else (up to textbook facts on harmonic and holomorphic functions) is proved below.

**The idea in three lines.** Write $F=\varphi u$ with a positive solution $\varphi$, and let $v$ be the $\varphi^2$-conjugate of $u$. NPS pass to $u+iv$, which is
only quasiregular, and lose in the area distortion. Instead, $g=\varphi u+iv/\varphi$ satisfies $\bar\partial g=(\bar\partial\log\varphi)\,\bar g$, so by the
Bers–Vekua similarity principle $g=e^{s}G$ with $G$ holomorphic, $G(0)=0$ and $|s|\le\sup|\nabla\log\varphi|$ small. Hence $F=\operatorname{Re}(e^sG)>0$ wherever
$|\arg G|<\pi/3$, and the area of that set is $\ge c/\log(\text{doubling})$ by the NPS argument for sectors (this is a theorem of Nazarov and Sodin, 2004).

---

## 1. Claim ledger

| id | claim | tag |
|---|---|---|
| L1–L3 | Vekua equation for $g=\varphi u+iv/\varphi$; similarity principle with $\lvert s\rvert\le\frac12$; bound of $g$ by $u$ | [proved] §3 |
| L4–L6 | Variation of the argument: area of the preimage of a sector between two radii; upper and lower comparison with growth | [proved] §4 |
| T1 | Planar theorem for $\operatorname{div}(\varphi^2\nabla u)=0$ | [proved] §5 |
| T2 | Schrödinger form: $\operatorname{Area}\{F>0\}\ge c/\log\beta^*(F)$ (NPS Thm 3.2 without $\sqrt{\log\log}$) | [proved] §5 |
| T3 | **N081**: ratio $\ge a/\log\lambda$ for every disc, every $\lambda\ge3$, every smooth closed surface | [proved] §6 |
| T4 | ratio $\ge\frac b{\log\lambda}(1+\log\min(R\sqrt\lambda,\log\lambda))$ for $R\ge\lambda^{-1/2}$, $\lambda\ge\lambda_0(g)$ | [proved] §7 |
| C5(i) | ratio $\le C/\log\lambda_i$, $\lambda_i\to\infty$ $\Rightarrow$ $r_i\sqrt{\lambda_i}$ bounded (all closed smooth surfaces) | [proved] §7 |
| C5(ii) | on the round sphere every sequence with $r_i\sqrt{\lambda_i}$ bounded occurs | [conditional on Theorem (D) of the N083 sheet, which is verified] §7 |
| Num | $G$ holomorphic and $\{\lvert\arg G\rvert<\pi/3\}\subset\{F>0\}$ in an explicit double-exponential example | [numerical] `code_A/check_similarity.py` |

Numerical check (evidence only; $q=\frac18$, Taylor coefficients of $\exp(e^{\varrho z})$, $\varrho=1,2,3$): residual of the equation of Lemma 1 at most $4\cdot10^{-7}$; $\sup|s|\le0.022$, below $\sup|\nabla\log\varphi|=0.064$; the Cauchy formula reproduces $G$ with relative error
$\le2\cdot10^{-6}$, while for $g$ itself the error is $\ge10^{-3}$; no grid point violates (3.2).

---

## 2. Notation and precise statements

$\mathbb D=\{|z|<1\}$, $D(x,r)=\{|z-x|<r\}$; for a continuous $h$: $M_h(x,r)=\max_{|z-x|\le r}|h|$ and $M_h(r)=M_h(0,r)$. $c,C$ denote positive absolute
constants that may change from line to line. "Area" in the plane is Lebesgue measure, also written $|\cdot|$. For a nonzero complex number $w$, "$|\arg w|<\gamma$"
means that some value of the argument lies in $(-\gamma,\gamma)$. $\partial=\frac12(\partial_x-i\partial_y)$, $\bar\partial=\frac12(\partial_x+i\partial_y)$.

**Hypothesis (H).** $\varphi\in C^1(\mathbb D)$, $\varphi>0$, $\varphi(0)=1$, $|\nabla\log\varphi|\le\frac12$ on $\mathbb D$; $u\in C^1(\mathbb D)$ is real,
$u\not\equiv0$, and $\operatorname{div}(\varphi^2\nabla u)=0$ in $\mathcal D'(\mathbb D)$. (Then $e^{-1/2}\le\varphi\le e^{1/2}$.)

**Theorem 1.** Assume (H) and $u(0)=0$. Then $|\{z:|z|<\tfrac14,\ u(z)>0\}|\ \ge\ \dfrac{c}{\log(3+\beta)}$, where $\beta=\log\dfrac{M_u(3/4)}{M_u(1/8)}$.

**Theorem 2 (Schrödinger form).** Let $q\in L^\infty(\mathbb D)$ be real, $\|q\|_\infty\le\frac18$, and let $F\in C^1(\mathbb D)$ be real, $F\not\equiv0$, $F(0)=0$,
$\Delta F+qF=0$ in $\mathcal D'(\mathbb D)$. Then
$$|\{|z|<\tfrac14,\ F>0\}|\ \ge\ \frac{c}{\log(3+\beta)},\qquad\beta=\log\frac{M_F(3/4)}{M_F(1/8)}.$$
In particular $\operatorname{Area}\{F>0\}\ge c/\log\beta^*(F)$ with $\beta^*(F)=\max(\beta(F),3)$ and $\beta(F)=\sup_{D\subset\mathbb D}\log(\max_D|F|/\max_{\frac12D}|F|)$ as in NPS
Theorem 3.2, because $\beta\le\log(M_F(\frac34)/M_F(\frac3{32}))\le3\beta(F)$ (if $\beta(F)=\infty$ the bound is empty).

**Theorem 3 (N081).** As stated in the status paragraph.

**Theorem 4.** Let $(S,g)$ be as above. There are $\lambda_0\ge3$ and $b>0$, depending only on $g$, such that for $\lambda\ge\lambda_0$, every real eigenfunction $f\not\equiv0$ with
eigenvalue $\lambda$ and every metric disc $D$ of radius $R\in[\lambda^{-1/2},\operatorname{inj}(S))$ with $\{f>0\}\cap\frac12D\ne\varnothing$,
$$\frac{\operatorname{Area}(\{f>0\}\cap D)}{\operatorname{Area}(D)}\ \ge\ \frac b{\log\lambda}\Bigl(1+\log\min(R\sqrt\lambda,\ \log\lambda)\Bigr).$$

**Corollary 5 (N083(a)).** (i) Let $f_i$ be eigenfunctions on $(S,g)$ with eigenvalues $\lambda_i\to\infty$, and $D_i$ discs of radius $r_i<\operatorname{inj}(S)$ centred at zeros of $f_i$, with
$\operatorname{Area}(\{f_i>0\}\cap D_i)\le\frac C{\log\lambda_i}\operatorname{Area}(D_i)$. Then $\limsup r_i\sqrt{\lambda_i}\le\max(1,e^{C/b})$. (ii) On the round $\mathbb S^2$, for degrees $n_i\to\infty$ and radii
$r_i\in(0,\pi)$, such $f_i\in\mathcal H_{n_i}$ and $D_i$ exist with some constant $C$ if and only if $\sup_ir_i\sqrt{\lambda_i}<\infty$.

(In (i), if the disc is centred at a zero then $\{f_i>0\}$ meets $\frac12D_i$: a nonzero eigenfunction takes both signs near each of its zeros, by the strong maximum principle.)

---

## 3. The generalized analytic function and the similarity principle

**Lemma 1.** Assume (H). There is a unique real $v\in C^1(\mathbb D)$ with $v(0)=0$, $v_x=-\varphi^2u_y$, $v_y=\varphi^2u_x$. For every real constant $\kappa$ the function
$g=\varphi u+i(v+\kappa)/\varphi\in C^1(\mathbb D)$ satisfies
$$\bar\partial g=b\,\bar g,\qquad b:=\bar\partial\log\varphi,\qquad|b|=\tfrac12|\nabla\log\varphi|\le\tfrac14 .$$

*Proof.* The field $P=\varphi^2\nabla u=(P_1,P_2)$ is continuous and divergence free in $\mathcal D'$. For $\varepsilon>0$ let $P^\varepsilon=P*\rho_\varepsilon$ be a standard mollification on
$(1-\varepsilon)\mathbb D$; it is smooth and divergence free, so $v^\varepsilon(z)=\int_0^1\bigl(-P_2^\varepsilon(tz)x+P^\varepsilon_1(tz)y\bigr)dt$ satisfies
$\nabla v^\varepsilon=(-P_2^\varepsilon,P_1^\varepsilon)$ and $v^\varepsilon(0)=0$. As $\varepsilon\to0$, $v^\varepsilon$ and $\nabla v^\varepsilon$ converge locally uniformly; the limit is $v$. Uniqueness is
clear, since $\mathbb D$ is connected. Put $V=v+\kappa$. Then
$$2\bar\partial(\varphi u)=2u\bar\partial\varphi+\varphi(u_x+iu_y),\qquad
2\bar\partial\frac{iV}\varphi=\frac i\varphi(v_x+iv_y)-\frac{2iV\bar\partial\varphi}{\varphi^2}=\frac i\varphi\varphi^2(-u_y+iu_x)-\frac{2iV\bar\partial\varphi}{\varphi^2}
=-\varphi(u_x+iu_y)-\frac{2iV\bar\partial\varphi}{\varphi^2}.$$
Adding, $\bar\partial g=\bar\partial\varphi\,(u-iV/\varphi^2)=\frac{\bar\partial\varphi}\varphi(\varphi u-iV/\varphi)=b\bar g$. For real $\varphi$, $|\bar\partial\log\varphi|=\frac12|\nabla\log\varphi|$. $\square$

**Lemma 2 (similarity principle).** Let $g\in C^1(\mathbb D)$, $g\not\equiv0$, $\bar\partial g=b\bar g$ with $b$ continuous and $|b|\le\frac14$. There are a continuous $s:\mathbb D\to\mathbb C$ with
$|s|\le\frac12$ and a holomorphic $G\not\equiv0$ on $\mathbb D$ with $g=e^sG$.

*Proof.* Let $b_1=b\,\bar g/g$ where $g\ne0$, and $b_1=0$ where $g=0$ and outside $\mathbb D$. This is measurable, $|b_1|\le\frac14$. Put
$s(z)=\frac1\pi\int_{\mathbb D}\frac{b_1(w)}{z-w}dA(w)$. For every $z$, $\int_{\mathbb D}\frac{dA(w)}{|z-w|}\le\int_{\mathbb D}\frac{dA(w)}{|w|}=2\pi$ (among sets of area $\pi$ the integral of the decreasing function
$|z-w|^{-1}$ is largest for the disc centred at $z$). Hence $|s|\le\frac1\pi\cdot\frac14\cdot2\pi=\frac12$. $s$ is continuous on $\mathbb C$ and tends to $0$ at infinity (convolution of a bounded compactly supported
function with a locally integrable kernel that is bounded and vanishing at infinity off the origin), and $\bar\partial s=b_1$ in $\mathcal D'(\mathbb C)$, since $1/(\pi z)$ is a fundamental solution of
$\bar\partial$. Let $s_\varepsilon=s*\rho_\varepsilon$: smooth, $s_\varepsilon\to s$ uniformly, $\bar\partial s_\varepsilon=b_1*\rho_\varepsilon\to b_1$ in $L^1$. For $\eta\in C_c^\infty(\mathbb D)$,
$$\int e^{-s_\varepsilon}g\,\bar\partial\eta=-\int\eta\,e^{-s_\varepsilon}\bigl(\bar\partial g-g\,\bar\partial s_\varepsilon\bigr)\ \longrightarrow\ \int e^{-s}g\,\bar\partial\eta=-\int\eta\,e^{-s}(b\bar g-g\,b_1)=0,$$
because $gb_1=b\bar g$ everywhere (both sides vanish where $g=0$). So $G=e^{-s}g$ is continuous with $\bar\partial G=0$ in $\mathcal D'$, hence holomorphic (Weyl's lemma), and $G\not\equiv0$. $\square$

**Consequence.** Assume (H), let $g=\varphi u+i(v+\kappa)/\varphi$ with a real constant $\kappa$, and $g=e^sG$ as in Lemmas 1 and 2 ($g\not\equiv0$ since $u\not\equiv0$). Then
$$e^{-1/2}|g|\le|G|\le e^{1/2}|g|,\qquad|g|\ge|\varphi u|\ge e^{-1/2}|u|,\tag{3.1}$$
$$\{z\in\mathbb D:\ G(z)\ne0,\ |\arg G(z)|<\tfrac\pi3\}\ \subset\ \{u>0\},\tag{3.2}$$
and $G(0)=0$ if $u(0)=0$ and $\kappa=0$. Indeed $\varphi u=\operatorname{Re}(e^sG)=e^{\operatorname{Re}s}|G|\cos(\arg G+\operatorname{Im}s)$, and $\frac\pi3+\frac12<1.548<\frac\pi2$. If $u(0)=0$ and $\kappa=0$, then $g(0)=0$ because $v(0)=0$.

*Unique continuation.* Under (H), $u$ does not vanish identically on any disc $D(x,\varepsilon)\subset\mathbb D$: otherwise $\nabla v=0$ there, so with $\kappa=-v(x)$ the function $g$, hence $G$, vanishes on this disc, so $G\equiv0$, a contradiction. In particular
$M_u(x,\varepsilon)>0$, and all quotients of maxima below are well defined.

**Lemma 3 (the conjugate function is controlled by $u$).** Assume (H), let $x\in\mathbb D$, $0<R\le1-|x|$ and $g_x=\varphi u+i(v-v(x))/\varphi$. Then $M_{g_x}(x,R/2)\le C_1M_u(x,3R/4)$ with an absolute $C_1$.

*Proof.* *Reduction to $x=0$, $R=1$.* Put $\tilde u(z)=u(x+Rz)$, $\tilde\varphi(z)=\varphi(x+Rz)/\varphi(x)$. These satisfy (H): the gradient of $\log\varphi$ is multiplied by $R\le1$, and
$\tilde u\not\equiv0$ by unique continuation. The conjugate function of $\tilde u$ is $\tilde v(z)=(v(x+Rz)-v(x))/\varphi(x)^2$, and
$\tilde\varphi\tilde u+i\tilde v/\tilde\varphi=g_x(x+R\,\cdot)/\varphi(x)$. Since $e^{-1/2}\le\varphi(x)\le e^{1/2}$, it suffices to treat $x=0$, $R=1$, $g=g_0$.

Let $M=M_u(3/4)$, $Q=\frac58\mathbb D$, and let $\eta$ be the radial function equal to $1$ on $Q$, to $0$ for $|z|\ge\frac34$, and linear in $|z|$ in between; $|\nabla\eta|\le8$. Testing the equation with the Lipschitz
compactly supported function $\eta^2u$ (allowed by mollification, as $\varphi^2\nabla u$ is continuous) gives
$\int\varphi^2\eta^2|\nabla u|^2=-2\int\varphi^2\eta u\nabla u\cdot\nabla\eta$, so by Cauchy–Schwarz
$\int_Q\varphi^2|\nabla u|^2\le4\int\varphi^2u^2|\nabla\eta|^2\le CM^2$. Hence $\int_Q|\nabla v|^2=\int_Q\varphi^4|\nabla u|^2\le CM^2$, and with $\bar v$ the mean of $v$ over $Q$, the Poincaré inequality gives
$\int_Q|v-\bar v|^2\le CM^2$. The function $\hat g=\varphi u+i(v-\bar v)/\varphi$ satisfies the equation of Lemma 1. If $\hat g\equiv0$ then $u\equiv0$, which is excluded. So Lemma 2 gives $\hat g=e^{\hat s}\hat G$, and for $|z|\le\frac12$,
since $D(z,\frac18)\subset Q$, the mean value property gives
$|\hat G(z)|^2\le\frac{64}\pi\int_Q|\hat G|^2\le C\int_Q|\hat g|^2\le C\int_Q(u^2+(v-\bar v)^2)\le CM^2$. Therefore $|v-\bar v|\le CM$ on $\frac12\overline{\mathbb D}$; at $z=0$ this reads $|\bar v|\le CM$, so $|v|\le CM$ and
$|g|\le CM$ on $\frac12\overline{\mathbb D}$. $\square$

---

## 4. Variation of the argument

This section is the argument of NPS §2 in the sector form and with the monotone characteristic $\Omega$ of Nazarov–Sodin [NS04, §§2–3]; proofs are included for completeness.

Let $f\not\equiv0$ be holomorphic in a neighbourhood of $\{|z|\le r_*\}$, $Z_f$ its zeros counted with multiplicity, $|Z_f|$ the set of their moduli. For $r\in(0,r_*]\setminus|Z_f|$ let $n(r)$ be the number of zeros in
$r\mathbb D$, write $f=e^{h_r}\prod_{\zeta\in Z_f,|\zeta|<r}(z-\zeta)$ with $h_r$ holomorphic in a neighbourhood of $\{|z|\le r\}$, and put
$$\Omega(r)=\Omega(r,f)=2\pi n(r)+\operatorname*{osc}_{|z|=r}\operatorname{Im}h_r,\qquad\omega(r)=\max_L\Delta_L\arg f,$$
where $L$ runs over the arcs of $\{|z|=r\}$ traversed counterclockwise, the full circle (with any starting point) included, and $\Delta_L\arg f$ is the increment of a continuous branch of $\arg f$ along $L$. The maximum is attained, by compactness.

**(O1) $\Omega$ is nondecreasing.** On an interval of radii without zeros $h_r$ does not depend on $r$ (up to a constant) and the oscillation of the harmonic function $\operatorname{Im}h_r$ over $\{|z|=r\}$ equals its oscillation over $\{|z|\le r\}$, which increases. If
exactly $m\ge1$ zeros $\zeta_1,\dots,\zeta_m$ have modulus $r_1$ and $r<r_1<r'$ with no other zero of modulus in $[r,r']$, then $h_r=h_{r'}+\sum_j\log(z-\zeta_j)$ in $r_1\mathbb D$, and each $\arg(z-\zeta_j)$ has oscillation
$\le\pi$ on $r_1\mathbb D$. So $\Omega(r)\le2\pi(n(r')-m)+\operatorname{osc}_{|z|=r'}\operatorname{Im}h_{r'}+\pi m\le\Omega(r')$.

**(O2) $\frac12\Omega(r)\le\omega(r)\le\Omega(r)$.** For $|\zeta|<r$ the function $\theta\mapsto\arg(re^{i\theta}-\zeta)$ is increasing, with total increment $2\pi$. So
$\Delta_L\arg f\le\operatorname{osc}\operatorname{Im}h_r+2\pi n(r)$. If $2\pi n(r)\ge\frac12\Omega(r)$, take for $L$ the full circle. Otherwise $\operatorname{osc}\operatorname{Im}h_r>\frac12\Omega(r)$; take the arc from a minimum point of $\operatorname{Im}h_r$ to a
maximum point: $\Delta_L\arg f\ge\operatorname{osc}\operatorname{Im}h_r$.

If $f(0)=0$ then $n(r)\ge1$, so $\Omega(r)\ge2\pi$ and $\omega(r)\ge2\pi$ for all $r>0$.

**Lemma 4 (area of the preimage of a sector).** Let $f\not\equiv0$ be holomorphic near $\{|z|\le r_1\}$, $f(0)=0$, $0<r_0<r_1$, $r_0,r_1\notin|Z_f|$, $0<\gamma\le\frac\pi2$, and $S_\gamma=\{z:f(z)\ne0,|\arg f(z)|<\gamma\}$. Then
$$|S_\gamma\cap\{r_0<|z|<r_1\}|\ \ge\ \frac{\gamma^2}{6400}\,\frac{(r_1-r_0)^2}{2+\log_2(\Omega(r_1)/\Omega(r_0))}.$$

*Proof.* *Step 1 (one annulus).* Let $r_0\le t<R\le r_1$, $t,R\notin|Z_f|$ and $\Omega(t)\ge\frac12\Omega(R)$. We show $|S_\gamma\cap\{t<|z|<R\}|\ge\frac{\gamma^2}{6400}(R-t)^2$. Let $M=\Omega(R)\ge2\pi$, $\delta=\frac12(R-t)$,
$E_+=S_\gamma\cap\{t<|z|<R-\delta\}$, $\mathsf a=|E_+|$.

Lower bound. For $r\in(t,R-\delta)\setminus|Z_f|$, (O1) and (O2) give $\omega(r)\ge\frac12\Omega(t)\ge\frac M4$; also $\omega(r)\ge2\pi$. So $\omega(r)\ge2\pi m$ with the integer $m=\max(1,\lfloor M/(8\pi)\rfloor)\ge M/(16\pi)$. Let $L$ be an arc with
$\Delta_L\arg f\ge2\pi m$. The image of $L$ under a continuous branch of $\arg f$ contains an interval of length $2\pi m$, and this interval meets $\bigcup_{l\in\mathbb Z}(2\pi l-\gamma,2\pi l+\gamma)$ in measure $2\gamma m$. Since a $C^1$ function $\alpha$ of one
variable satisfies $|\alpha(A)|\le\int_A|\alpha'|$ for measurable $A$, we get $\int_{\{|z|=r\}\cap S_\gamma}|\nabla\arg f|\,|dz|\ge2\gamma m\ge\frac{\gamma M}{8\pi}$. Integrating over $r$,
$\iint_{E_+}|\nabla\arg f|\,dA\ge\delta\frac{\gamma M}{8\pi}$.

Upper bound. $|\nabla\arg f|\le|\nabla\operatorname{Im}h_R|+\sum_{|\zeta|<R}|z-\zeta|^{-1}$, where the number of terms is $n(R)\le\frac M{2\pi}$ and $\operatorname{osc}_{|z|\le R}\operatorname{Im}h_R\le M$. For a harmonic $H$ on a disc of radius $\delta$ with centre $z$,
$|\nabla H(z)|\le\frac2\delta\sup|H|$; applied to $\operatorname{Im}h_R$ minus the midrange, it gives $|\nabla\operatorname{Im}h_R|\le\frac2\delta\cdot\frac M2=\frac M\delta$ on $|z|<R-\delta$. Also $\iint_{E_+}\frac{dA}{|z-\zeta|}\le2\sqrt{\pi\mathsf a}$ (rearrangement). Hence
$\delta\frac{\gamma M}{8\pi}\le M\bigl(\frac{\mathsf a}\delta+\sqrt{\mathsf a/\pi}\bigr)$, that is, $\frac\gamma{8\pi}\le X+\sqrt{X/\pi}$ with $X=\mathsf a/\delta^2$. If $X<\gamma^2/1600$, then
$X+\sqrt{X/\pi}<\gamma\bigl(\frac\gamma{1600}+\frac1{40\sqrt\pi}\bigr)<0.016\gamma<\frac\gamma{8\pi}$, a contradiction. So $\mathsf a\ge\frac{\gamma^2}{1600}\delta^2=\frac{\gamma^2}{6400}(R-t)^2$.

*Step 2 (summation).* Let $k=\lceil\log_2(\Omega(r_1)/\Omega(r_0))\rceil\ge0$, $\rho_{-1}=r_0$ and, for $0\le j\le k$, $\rho_j=\sup\{r\in[r_0,r_1]\setminus|Z_f|:\Omega(r)\le2^j\Omega(r_0)\}$. Then $r_0\le\rho_0\le\dots\le\rho_k=r_1$. If $r\in(\rho_{j-1},\rho_j)\setminus|Z_f|$, then
$\Omega(r)\le2^j\Omega(r_0)$ by (O1), and $\Omega(r)>2^{j-1}\Omega(r_0)$ for $j\ge1$, while $\Omega(r)\ge\Omega(r_0)$ for $j=0$. So Step 1 applies to all $t<R$ in $(\rho_{j-1},\rho_j)\setminus|Z_f|$; letting $t\downarrow\rho_{j-1}$, $R\uparrow\rho_j$ we get area
$\ge\frac{\gamma^2}{6400}(\rho_j-\rho_{j-1})^2$ in each annulus. Sum over the $k+1$ annuli and use Cauchy–Schwarz: $\sum_j(\rho_j-\rho_{j-1})^2\ge\frac{(r_1-r_0)^2}{k+1}$, and $k+1\le2+\log_2(\Omega(r_1)/\Omega(r_0))$. $\square$

**Lemma 5 (growth bounds $\Omega$ from above).** Let $G\not\equiv0$ be holomorphic near $\{|z|\le\frac12\}$ and $L=\log(M_G(\frac12)/M_G(\frac18))$. Then $\Omega(r,G)\le160L$ for every $r\in(0,\frac14]\setminus|Z_G|$.

*Proof.* Let $\zeta_1,\dots,\zeta_N$ be the zeros in $|z|<\frac38$, $B_j(z)=\frac{2(z-\zeta_j)}{1-4\bar\zeta_jz}$ (Blaschke factors of $\frac12\mathbb D$: $|B_j|=1$ on $|z|=\frac12$), and $H=G/\prod_jB_j$. Then $|H|\le M:=M_G(\frac12)$ on $|z|\le\frac12$ and $H$ has no
zeros in $\frac38\mathbb D$. Take $|z_0|\le\frac18$ with $|G(z_0)|=m:=M_G(\frac18)$. With $a=2z_0$, $b=2\zeta_j$: $|B_j(z_0)|=\bigl|\frac{a-b}{1-\bar ba}\bigr|\le\frac{|a|+|b|}{1+|a||b|}\le\frac{1/4+3/4}{1+3/16}=\frac{16}{19}$. So
$m\le M(\frac{16}{19})^N$ and $N\le L/\log\frac{19}{16}\le6L$.

Let $H=e^h$ in $\frac38\mathbb D$ and $p=\log M-\operatorname{Re}h\ge0$. Since $|B_j(z_0)|\le1$, $p(z_0)\le\log(M/m)=L$. By Harnack's inequality in $\frac38\mathbb D$, $p(0)\le\frac{3/8+1/8}{3/8-1/8}p(z_0)\le2L$ and, for $|z|\le\frac14$,
$p(z)\le\frac{3/8+1/4}{3/8-1/4}p(0)\le10L$; and $|\nabla p(z)|\le\frac2{1/8}p(z)\le160L$ (for a positive harmonic function on a disc of radius $\rho$, $|\nabla p|\le\frac2\rho p$ at the centre). As $|\nabla\operatorname{Im}h|=|\nabla\operatorname{Re}h|$, the oscillation of
$\operatorname{Im}h$ on $|z|\le\frac14$ is at most $\frac12\cdot160L=80L$.

Let $r\le\frac14$, $r\notin|Z_G|$. Then $h_r=h+\sum_{|\zeta_j|<r}\log\frac2{1-4\bar\zeta_jz}+\sum_{r<|\zeta_j|<3/8}\log B_j$ up to a constant. On $|z|\le r$: $|4\bar\zeta_jz|<\frac38$, so $\arg(1-4\bar\zeta_jz)$ has oscillation $\le\pi$; and for $|\zeta_j|>r$, $\arg(z-\zeta_j)$ has
oscillation $\le\pi$. So $\operatorname{osc}\operatorname{Im}h_r\le80L+2\pi N$, and $\Omega(r,G)\le80L+4\pi N\le(80+24\pi)L\le160L$. $\square$

**Lemma 6 (growth bounds $\Omega$ from below; used in §7 only).** Let $f\not\equiv0$ be holomorphic near $\{|z|\le r_0\}$, $r_0\notin|Z_f|$, $0<r_b<r_a\le\frac12r_0$. Then $\log\frac{M_f(r_a)}{M_f(r_b)}\le\bigl(2+\log\frac{r_a}{r_b}\bigr)\Omega(r_0,f)$.

*Proof.* $f=e^{h}P$ with $h=h_{r_0}$, $P=\prod_{|\zeta|<r_0}(z-\zeta)$ of degree $n\le\Omega/2\pi$, $\Omega=\Omega(r_0,f)$. On $|z|\le\frac12r_0$, $|\nabla\operatorname{Re}h|=|\nabla\operatorname{Im}h|\le\frac2{r_0/2}\cdot\frac\Omega2=\frac{2\Omega}{r_0}$, so $\operatorname{Re}h$ oscillates by at
most $2r_a\cdot\frac{2\Omega}{r_0}\le2\Omega$ on $|z|\le r_a$. Since $z^{-n}P(z)$ is holomorphic near $\infty$, the maximum principle in $|z|\ge r_b$ gives $M_P(r_a)\le(r_a/r_b)^nM_P(r_b)$. Combine. $\square$

---

## 5. Proofs of Theorems 1 and 2

**Theorem 1.** Let $g=\varphi u+iv/\varphi=e^sG$ as in §3, so $G(0)=0$. Choose $r_0\in(\frac19,\frac18)$ and $r_1\in(\frac15,\frac14)$ that are not moduli of zeros of $G$. By (3.2) and Lemma 4 with $\gamma=\frac\pi3$, and $\Omega(r_0,G)\ge2\pi$,
$$|\{|z|<\tfrac14,\ u>0\}|\ \ge\ \frac c{2+\log_2(\Omega(r_1,G)/2\pi)} .$$
By Lemma 5, $\Omega(r_1,G)\le160\log\frac{M_G(1/2)}{M_G(1/8)}$. By (3.1) and Lemma 3 (with $x=0$, $R=1$), $M_G(\frac12)\le e^{1/2}M_g(\frac12)\le CM_u(\frac34)$ and $M_G(\frac18)\ge e^{-1/2}M_g(\frac18)\ge e^{-1}M_u(\frac18)$. So $\Omega(r_1,G)\le C(1+\beta)$ and
the denominator is $\le C\log(3+\beta)$. $\square$

*(Alternative: instead of Lemmas 4 and 5, quote [NS04, Theorem 1.5]: for a nonzero analytic $f$ on $\mathbb D$ with $f(0)=0$ and every sector $S$ of opening $\alpha$, $\operatorname{Area}(f^{-1}S\cap\mathbb D)\ge c\alpha/\log\max(\beta(\mathbb D,f),2)$, with
$\beta(\mathbb D,f)=\log(\sup_{\mathbb D}|f|/\max_{\frac12\mathbb D}|f|)$; apply it to $f(z)=G(z/2)$ and $\alpha=2\pi/3$. This gives Theorem 1 with $\{|z|<\frac12\}$ in place of $\{|z|<\frac14\}$, which is enough for Theorem 3.)*

**Lemma 7 (positive solution).** Let $q\in L^\infty(\mathbb D)$ be real, $\|q\|_\infty\le\frac18$. There is $\varphi_0\in C^1(\mathbb D)$ with $\Delta\varphi_0+q\varphi_0=0$ in $\mathcal D'(\mathbb D)$, $\frac{30}{31}\le\varphi_0\le\frac{32}{31}$ and $|\nabla\log\varphi_0|\le\frac4{15}$.

*Proof.* (NPS Lemma 3.3, with a gradient bound.) Let $\mathsf G(z,w)=\frac1{2\pi}\log\bigl|\frac{1-z\bar w}{z-w}\bigr|\ge0$ and $Th(z)=\int_{\mathbb D}\mathsf G(z,w)h(w)dA(w)$ for $h\in L^\infty(\mathbb D)$. Then $Th\in C^1(\mathbb D)$, $-\Delta Th=h$ in $\mathcal D'$, and
$\|Th\|_\infty\le\|h\|_\infty\sup_z\frac{1-|z|^2}4=\frac14\|h\|_\infty$. Moreover
$$\partial_z\mathsf G(z,w)=-\frac1{4\pi}\,\frac{1-|w|^2}{(1-z\bar w)(z-w)},\qquad|\nabla_z\mathsf G|=2|\partial_z\mathsf G|=\frac{1-|w|^2}{2\pi|1-z\bar w||z-w|}\le\frac1{\pi|z-w|},$$
because $|1-z\bar w|\ge1-|w|$. So $\|\nabla Th\|_\infty\le\frac1\pi\cdot2\pi\|h\|_\infty=2\|h\|_\infty$. The operator $h\mapsto T(qh)$ has norm $\le\frac1{32}$ on $L^\infty$, so $\varphi_0=\sum_{j\ge0}(Tq)^j1$ converges, $\varphi_0=1+T(q\varphi_0)$, $|\varphi_0-1|\le\frac{1/32}{1-1/32}=\frac1{31}$,
$\Delta\varphi_0=-q\varphi_0$ and $|\nabla\varphi_0|\le2\cdot\frac18\cdot\frac{32}{31}=\frac8{31}$. Hence $|\nabla\log\varphi_0|\le\frac8{31}\cdot\frac{31}{30}=\frac4{15}$. $\square$

**Theorem 2.** Let $\varphi=\varphi_0/\varphi_0(0)$ and $u=F/\varphi\in C^1(\mathbb D)$. Then $\varphi^2\nabla u=\varphi\nabla F-F\nabla\varphi$. For $C^1$ functions with bounded distributional Laplacians (locally) the product rule (by mollification) gives
$\operatorname{div}(\varphi^2\nabla u)=\varphi\Delta F-F\Delta\varphi=-q\varphi F+q\varphi F=0$. So (H) holds ($\frac4{15}\le\frac12$), $u(0)=0$ and $\{u>0\}=\{F>0\}$. As $\max\varphi/\min\varphi\le\frac{16}{15}$, $\log\frac{M_u(3/4)}{M_u(1/8)}\le\log\frac{16}{15}+\log\frac{M_F(3/4)}{M_F(1/8)}$, and
Theorem 1 gives the claim. For the last sentence: with the closed discs $\{|z|\le\frac34\},\{|z|\le\frac38\},\{|z|\le\frac3{16}\}$, $\log\frac{M_F(3/4)}{M_F(3/32)}$ is a sum of three doubling exponents, so $\beta\le3\beta(F)$ and $\log(3+3\beta(F))\le\log(4\beta^*(F))\le3\log\beta^*(F)$. $\square$

---

## 6. Proof of Theorem 3 (N081)

**Facts used about $(S,g)$.** All constants $R_0,c_g,C_g,a_1$ depend only on $g$; $d$ is the distance, $B(p,r)$ open metric discs, $m(p,r)=\max_{\overline{B(p,r)}}|f|$.

- **(F1) Isothermal charts.** There is $R_0\in(0,1)$ such that for each $p\in S$ there is a smooth diffeomorphism $\psi_p$ of $\{|z|<R_0\}$ onto an open set of $S$ with $\psi_p(0)=p$, $\psi_p^*g=\varrho_p|dz|^2$, $\frac12\le\varrho_p\le2$. (Cover $S$ by finitely many
  isothermal charts $\chi_j$, $g=\mu_j|dw|^2$ with $\mu_j$ bounded above and below and Lipschitz on slightly smaller domains; by a Lebesgue number argument each $p$ has a chart in which a Euclidean disc of fixed radius about $\chi_j(p)$ is available; put
  $\psi_p(z)=\chi_j^{-1}(\chi_j(p)+\mu_j(\chi_j(p))^{-1/2}z)$, so that $\varrho_p(0)=1$, and shrink the radius. The same charts are used in NPS §4.2.) Consequences: for $0<\tau<R_0$ and $|z|\le\tau$, $d(\psi_p(z),p)\le\sqrt2\,\tau$; and $\overline{B(p,\tau/\sqrt2)}\subset\psi_p(\{|z|\le\tau\})$.
  (The first by the length of the segment. For the second, a minimizing geodesic from $p$ of length $\le\tau/\sqrt2$ has, as long as it stays in the chart, Euclidean length $\le\tau$, so it cannot leave $\{|z|\le\tau\}$.) More generally, if $|z'|+\tau<R_0$ then
  $\overline{B(\psi_p(z'),\tau/\sqrt2)}\subset\psi_p(\overline{D(z',\tau)})\subset\overline{B(\psi_p(z'),\sqrt2\tau)}$. In the chart, $\Delta(f\circ\psi_p)+\lambda\varrho_p\,(f\circ\psi_p)=0$, and $dA_g=\varrho_p\,dA$.
- **(F2) Doubling** (Donnelly–Fefferman [DF88]; NPS (1.6) and Theorem 4.1: "For any metric disc $D\subset S$, $\beta(D,f_\lambda)\le a_1\sqrt\lambda$"): $m(p,r)\le e^{a_1\sqrt\lambda}m(p,r/2)$ for all $p\in S$, $0<r<\operatorname{inj}(S)$, $\lambda\ge3$.
- **(F3) Area.** $c_gr^2\le\operatorname{Area}(B(p,r))\le C_gr^2$ for $p\in S$, $0<r\le\operatorname{diam}S$ (the upper bound for all $r>0$).
- **(F4) Density of zeros.** There is $\lambda_1=\lambda_1(g)$ such that for $\lambda\ge\lambda_1$ every disc $B(y,6\lambda^{-1/2})$ contains a zero of $f$. *Proof.* Let $\tau<6\lambda^{-1/2}/\sqrt2$, with $\lambda$ so large that $6\lambda^{-1/2}<R_0$. Suppose $f$ has no zero in $B(y,6\lambda^{-1/2})$, say $f>0$ there. Let
  $\eta(\psi_y(z))=J_0(j|z|/\tau)$ for $|z|\le\tau$ ($j=j_{0,1}<2.405$ the first zero of $J_0$), and $\eta=0$ elsewhere. $\eta$ is Lipschitz with support in $\psi_y(\{|z|\le\tau\})\subset B(y,6\lambda^{-1/2})$, where $f>0$. Writing $\eta=fw$ with $w$ Lipschitz,
  $\int|\nabla\eta|^2=\int f^2|\nabla w|^2+\int\nabla f\cdot\nabla(fw^2)=\int f^2|\nabla w|^2+\lambda\int f^2w^2\ge\lambda\int\eta^2dA_g$. By conformal invariance $\int|\nabla\eta|^2=\frac{j^2}{\tau^2}\int_{|z|<\tau}(\eta\circ\psi_y)^2dA\le\frac{2j^2}{\tau^2}\int\eta^2dA_g$. So $\lambda\le2j^2/\tau^2$ for every such $\tau$,
  i.e. $\lambda\le2j^2\lambda/18<0.65\lambda$, a contradiction. $\square$

**Step 1 (discs centred at zeros, up to the wavelength scale).** Let $R_1=\min(\frac14,R_0,\frac12\operatorname{inj}(S))$. *There is $a_2=a_2(g)>0$ such that for $\lambda\ge3$, every zero $p$ of $f$ and every $0<R'\le R_1\lambda^{-1/2}$,*
$$\operatorname{Area}(\{f>0\}\cap B(p,R'))\ \ge\ a_2\,\frac{R'^2}{\log\lambda}.\tag{6.1}$$
Let $t=R'/\sqrt2<R_0$ and $F(z)=f(\psi_p(tz))$, $|z|<1$. Then $F(0)=0$, $\Delta F+qF=0$ with $q=t^2\lambda\varrho_p(tz)$, $0\le q\le R'^2\lambda\le R_1^2\le\frac18$, and $F\not\equiv0$: a nonzero eigenfunction does not vanish on a nonempty open set (Aronszajn; or from (F2): if $f=0$ on a small disc about $p'$, repeated doubling gives $f=0$ on $B(p',r)$ for all $r<\operatorname{inj}(S)$, so the interior of $\{f=0\}$ is open and closed). By (F1), $M_F(\frac34)\le m(p,\sqrt2\cdot\frac34t)=m(p,\frac34R')\le m(p,R')$ and
$M_F(\frac18)\ge m(p,\frac t{8\sqrt2})=m(p,\frac{R'}{16})$. Four applications of (F2) give $\beta=\log\frac{M_F(3/4)}{M_F(1/8)}\le4a_1\sqrt\lambda$. By Theorem 2, $|\{F>0\}|\ge\frac c{\log(3+4a_1\sqrt\lambda)}\ge\frac{c'(g)}{\log\lambda}$ for $\lambda\ge3$. Since
$\psi_p(\{|z|<t\})\subset B(p,R')$ and $dA_g\ge\frac12dA$, the area in (6.1) is $\ge\frac12t^2|\{F>0\}|=\frac14R'^2|\{F>0\}|$.

**Step 2 (all discs).** Let $D=B(x,R)$, $R<\operatorname{inj}(S)$, $y\in\frac12D$ with $f(y)>0$, and let $\Lambda=\max(24,\operatorname{inj}(S)\lambda_1^{1/2})$.

*Case I: $R\le\Lambda\lambda^{-1/2}$.* If $f>0$ on $B(y,\frac R4)\subset D$, then $\operatorname{Area}(\{f>0\}\cap D)\ge c_g\frac{R^2}{16}\ge\frac{c_g}{16C_g}\operatorname{Area}(D)$, which is enough since $\log\lambda\ge\log3>1$. Otherwise $f$ has a zero $p$ in the connected set $B(y,\frac R4)$, and
$B(p,\frac R4)\subset D$. Apply (6.1) with $R'=\min(\frac R4,R_1\lambda^{-1/2})\ge R\min(\frac14,\frac{R_1}\Lambda)$: the area is $\ge a_3\frac{R^2}{\log\lambda}\ge\frac{a_3}{C_g}\frac{\operatorname{Area}(D)}{\log\lambda}$.

*Case II: $R>\Lambda\lambda^{-1/2}$.* Then $\lambda>(\Lambda/R)^2\ge\lambda_1$, so (F4) applies. Put $\sigma_1=6\lambda^{-1/2}<\frac R4$. Let $\{y_i\}_{i\le n}\subset B(x,\frac R2)$ be a maximal set with pairwise distances $\ge4\sigma_1$. The discs $B(y_i,4\sigma_1)$ cover $B(x,\frac R2)$, so
$nC_g(4\sigma_1)^2\ge c_g\frac{R^2}4$. Each $B(y_i,\sigma_1)$ contains a zero $p_i$. The discs $B(p_i,\sigma_1)\subset B(y_i,2\sigma_1)$ are pairwise disjoint and lie in $B(x,\frac R2+2\sigma_1)\subset D$. By (6.1) with $R'=\min(\sigma_1,R_1\lambda^{-1/2})\ge c(g)\sigma_1$,
$\operatorname{Area}(\{f>0\}\cap D)\ge n\,a_2\frac{R'^2}{\log\lambda}\ge a_4\frac{R^2}{\log\lambda}\ge\frac{a_4}{C_g}\frac{\operatorname{Area}(D)}{\log\lambda}$. $\square$

---

## 7. Proof of Theorem 4 and Corollary 5

Throughout $\sigma:=\frac14\lambda^{-1/2}$ and $\lambda\ge\lambda_0(g)$, where $\lambda_0$ is chosen so that for all $\lambda\ge\lambda_0$: $\sigma<\min(R_0,\frac12\operatorname{inj}(S))$; $\lambda\ge\lambda_1$ (F4); $(\log\lambda)^{1/3}\ge\max(128,\log\log\lambda)$; and
$(\log\lambda)^{1/3}\lambda^{-1/2}<\operatorname{inj}(S)$. For a zero $p$ of $f$ put
$$F_p(z)=f(\psi_p(\sigma z)),\ |z|<1;\qquad\mathsf a_p=|\{|z|<\tfrac14:F_p(z)>0\}|\in(0,\tfrac\pi{16}].$$
$F_p$ solves $\Delta F_p+qF_p=0$ with $0\le q\le\sigma^2\lambda\cdot2=\frac18$, $F_p(0)=0$, $F_p\not\equiv0$; $\mathsf a_p>0$ by Theorem 2. Fix
$$t=2^{-11},\qquad s_a=\tfrac{\sqrt2}{64},\qquad s_b=\tfrac t{\sqrt2},\qquad s_a/s_b=2^6,$$
and define the *outer* and *inner* growth exponents
$$E_p=\log\frac{M_{F_p}(3/4)}{M_{F_p}(1/8)}\ge0,\qquad I_p=\log\frac{m(p,s_a\sigma)}{m(p,s_b\sigma)}\ge0,\qquad\ell(p)=\log_2(1+I_p).$$
By (F2) (six doublings) $I_p\le6a_1\sqrt\lambda$, so $0\le\ell(p)\le H:=C_5\log\lambda$ with $C_5=C_5(g)$.

**Step 1 (small positive area forces growth).** *There are absolute constants $c_0,C_2>0$ with*
$$\log_2(1+E_p)\ \ge\ \log_2(1+I_p)+\frac{c_0}{\mathsf a_p}-C_2\qquad\text{for every zero }p.\tag{7.1}$$
Let $\varphi,u$ be as in the proof of Theorem 2 for $F=F_p$ (so $F_p=\varphi u$) and $g=\varphi u+iv/\varphi=e^sG$. Choose $r_0\in(\frac18,\frac9{64})$, $r_1\in(\frac{15}{64},\frac14)$ that are not moduli of zeros of $G$. By (3.2) and Lemma 4 ($\gamma=\frac\pi3$),
$\mathsf a_p\ge\frac{c_0}{2+\log_2(\Omega(r_1)/\Omega(r_0))}$ with $c_0=\frac{\pi^2}{57600}(\frac3{32})^2$, $\Omega(r)=\Omega(r,G)$. So $\log_2\Omega(r_1)\ge\log_2\Omega(r_0)+\frac{c_0}{\mathsf a_p}-2$. As in the proof of Theorem 1, Lemma 5, (3.1) and Lemma 3 give $\Omega(r_1)\le C(1+E_p)$. On the other
side, Lemma 6 with $r_a=\frac1{32}$, $r_b=\frac25s_b$ gives $\log\frac{M_G(1/32)}{M_G(2s_b/5)}\le C\,\Omega(r_0)$. Here
$M_G(\frac1{32})\ge cM_{F_p}(\frac1{32})\ge c\,m(p,s_a\sigma)$ by (3.1) and (F1) (as $\sqrt2s_a=\frac1{32}$), and by (3.1), Lemma 3 (with $x=0$, $R=\frac45s_b$) and (F1), $M_G(\frac25s_b)\le CM_u(\frac35s_b)\le CM_{F_p}(\frac35s_b)\le C\,m(p,\frac{3\sqrt2}5s_b\sigma)\le C\,m(p,s_b\sigma)$. Hence $I_p\le C+C\Omega(r_0)$, and since
$\Omega(r_0)\ge2\pi$, $1+I_p\le C\,\Omega(r_0)$. Combining the three estimates gives (7.1).

**Step 2 (growth is inherited by a nearby zero).** *There are absolute constants $C_3,C_4$ such that, if $E_p\ge C_3$, there is a zero $p'$ of $f$ with $d(p,p')\le2\sigma$ and*
$$\log_2(1+I_{p'})\ \ge\ \log_2(1+E_p)-C_4.\tag{7.2}$$
Write $F=F_p$, $u,\varphi,v$ as in Step 1. Let $|y|\le\frac34$ with $|F(y)|=M_F(\frac34)$, $n=1536=\frac34t^{-1}$, $x_i=\frac iny$, $0\le i\le n$, so $|x_{i+1}-x_i|\le t$. Put $\mu(x)=M_F(x,t)$; it is positive by unique continuation (§3). Since $\mu(x_0)=M_F(t)\le M_F(\frac18)$ and $\mu(x_n)\ge M_F(\frac34)$, there is $i<n$ with $\mu(x_{i+1})\ge e^W\mu(x_i)$, $W:=E_p/1536$. Let $x=x_i$. As $D(x_{i+1},t)\subset D(x,2t)$,
$$M_F(x,2t)\ \ge\ e^{W}M_F(x,t).\tag{7.3}$$
*A zero near $x$.* Let $g_x=\varphi u+i(v-v(x))/\varphi=e^{s'}G'$ (Lemmas 1 and 2; $|s'|\le\frac12$, $G'$ holomorphic on $\mathbb D$). Suppose $F$ has no zero in $D(x,8t)\subset\mathbb D$, say $F>0$ there (else change the sign of $F$). As
$F=e^{\operatorname{Re}s'}|G'|\cos(\arg G'+\operatorname{Im}s')$, $G'$ has no zeros in $D(x,8t)$, and a continuous branch of $\arg G'$ on this disc takes its values in one translate of the interval $(-\frac\pi2-\frac12,\frac\pi2+\frac12)$, whose length $\pi+1$ is less than $2\pi$. So
$|\nabla\log|G'||=|\nabla\arg G'|\le\frac2{6t}\cdot\frac{\pi+1}2$ on $D(x,2t)$, and $|G'|\le e^{(\pi+1)/3}|G'(x)|\le e^{3/2}|G'(x)|$ on $\overline{D(x,2t)}$. Since $v-v(x)$ vanishes at $x$, $|G'(x)|\le e^{1/2}|g_x(x)|=e^{1/2}F(x)$. Hence
$M_F(x,2t)\le M_{g_x}(x,2t)\le e^{1/2}M_{G'}(x,2t)\le e^{5/2}F(x)\le e^{5/2}M_F(x,t)$, which contradicts (7.3) if $W>\frac52$. So, if $C_3$ is large, $F$ has a zero $z'\in D(x,8t)$; then $|z'|<\frac34+8t$, and $p'=\psi_p(\sigma z')$ is a zero of $f$ with $d(p,p')\le\sqrt2(\frac34+8t)\sigma<2\sigma$.

*Three circles.* With the same $g_x=e^{s'}G'$: by Hadamard's three circles theorem on the circles of radii $\frac23t<9t<12t$ about $x$ (all in $\mathbb D$), $M_{G'}(x,9t)\le M_{G'}(x,\tfrac23t)^\alpha M_{G'}(x,12t)^{1-\alpha}$ with $\alpha=\frac{\log(4/3)}{\log18}\in(0,1)$. By
(3.1) for $g_x$ and Lemma 3 (with $R=\frac43t$ and $R=24t$, both $\le1-|x|$), $M_{G'}(x,\frac23t)\le CM_u(x,t)$ and $M_{G'}(x,12t)\le CM_u(x,18t)$; and $|F|=|\varphi u|\le|g_x|\le e^{1/2}|G'|$. With (7.3),
$$M_F(x,9t)\le C\,M_F(x,t)^\alpha M_F(x,18t)^{1-\alpha}\le C\bigl(e^{-W}M_F(x,2t)\bigr)^\alpha M_F(x,18t)^{1-\alpha}\le Ce^{-\alpha W}M_F(x,18t).$$
Since $D(z',t)\subset D(x,9t)$ and $D(x,18t)\subset D(z',26t)\subset\mathbb D$: $M_F(z',t)\le Ce^{-\alpha W}M_F(z',26t)$. By (F1) (scaled by $\sigma$), $\overline{B(p',s_b\sigma)}\subset\psi_p(\sigma\overline{D(z',t)})$ and $\psi_p(\sigma\overline{D(z',26t)})\subset\overline{B(p',26\sqrt2t\sigma)}\subset\overline{B(p',s_a\sigma)}$, because
$26t<\frac1{64}$. So $I_{p'}\ge\alpha W-C=\frac\alpha{1536}E_p-C$. If $C_3$ is large this gives $1+I_{p'}\ge c(1+E_p)$, which is (7.2).

**Step 3 (the combined step).** Choose an absolute $\mathsf a_*\in(0,1)$ so small that $\frac{c_0}{\mathsf a_*}\ge\max\bigl(8,\ 2(C_2+C_4),\ C_2+\log_2(1+C_3)\bigr)$. *If $p$ is a zero with $\mathsf a_p\le\mathsf a_*$, there is a zero $p'$ with $d(p,p')\le2\sigma$ and*
$$\ell(p')\ \ge\ \ell(p)+\frac{c_0}{2\mathsf a_p}.\tag{7.4}$$
Indeed (7.1) gives $\log_2(1+E_p)\ge\frac{c_0}{\mathsf a_p}-C_2\ge\log_2(1+C_3)$, so Step 2 applies, and $\ell(p')\ge\log_2(1+E_p)-C_4\ge\ell(p)+\frac{c_0}{\mathsf a_p}-C_2-C_4$.

**Step 4 (cells).** Let $\{y_Q\}$ be a maximal set of points of $S$ with pairwise distances $\ge\sigma$, and assign to each point of $S$ one nearest $y_Q$. This partitions $S$ into cells $Q\subset\overline{B(y_Q,\sigma)}$, $\operatorname{diam}Q\le2\sigma$. For a cell containing a zero of $f$ let $\ell(Q)=\sup\{\ell(p):p\in Q,f(p)=0\}\in[0,H]$ and fix a
zero $p(Q)\in Q$ with $\ell(p(Q))\ge\ell(Q)-1$; put $\mathsf a_Q=\mathsf a_{p(Q)}$. If $\mathsf a_Q\le\mathsf a_*$, let $p'$ be given by (7.4) for $p=p(Q)$ and let $Q^+$ be the cell containing $p'$. Then, because $\frac{c_0}{4\mathsf a_Q}\ge2$,
$$\ell(Q^+)\ \ge\ \ell(p')\ \ge\ \ell(Q)-1+\frac{c_0}{2\mathsf a_Q}\ \ge\ \ell(Q)+\frac{c_0}{4\mathsf a_Q},\qquad d(p(Q),p(Q^+))\le2\sigma+2\sigma=\lambda^{-1/2}.\tag{7.5}$$
Every point $w\in S$ lies in $B(p(Q),\sigma)$ for at most $25C_g/c_g$ cells $Q$ (then $d(w,y_Q)\le2\sigma$, and the discs $B(y_Q,\frac\sigma2)$ are disjoint and contained in $B(w,\frac52\sigma)$). Since $\psi_{p}(\sigma\{|z|<\frac14,F_p>0\})\subset\{f>0\}\cap B(p,\sigma)$ and $dA_g\ge\frac12dA$, for every set $\mathcal Q$ of cells,
$$\operatorname{Area}\Bigl(\{f>0\}\cap\bigcup_{Q\in\mathcal Q}B(p(Q),\sigma)\Bigr)\ \ge\ \frac{c_g}{25C_g}\cdot\frac{\sigma^2}2\sum_{Q\in\mathcal Q}\mathsf a_Q.\tag{7.6}$$

**Step 5 (discs of radius $K\lambda^{-1/2}$, $128\le K\le(\log\lambda)^{1/3}$).** Let $R=K\lambda^{-1/2}<\operatorname{inj}(S)$ (true for $\lambda\ge\lambda_0$) and $D=B(x,R)$. *Claim:* $\operatorname{Area}(\{f>0\}\cap D)\ge b_1\frac{\log K}{\log\lambda}R^2$, $b_1=b_1(g)>0$.

*(i)* Suppose some zero $p\in B(x,\frac R2)$ has $\mathsf a_p>\mathsf a_*$. Then the area is $\ge\frac12\sigma^2\mathsf a_*=\frac{\mathsf a_*}{32K^2}R^2\ge\frac{\mathsf a_*}{32}(\log\lambda)^{-2/3}R^2$, and $(\log\lambda)^{-2/3}\ge\frac{\log\log\lambda}{\log\lambda}\ge\frac{\log K}{\log\lambda}$ for $\lambda\ge\lambda_0$.

*(ii)* Suppose $\mathsf a_p\le\mathsf a_*$ for all zeros $p\in B(x,\frac R2)$. Let $16\le\rho\le\frac K4$ and let $\mathsf B=B(y,\rho\lambda^{-1/2})$ with $y\in B(x,\frac R4)$; then $\mathsf B\subset B(x,\frac R2)$. By (F4) there is a zero in $B(y,6\lambda^{-1/2})$; let $Q_0$ be its cell. Then $d(p(Q_0),y)\le6\lambda^{-1/2}+2\sigma=6.5\lambda^{-1/2}$.
Define $Q_{i+1}=Q_i^+$ as long as $p(Q_i)\in\mathsf B$. By (7.5), $d(p(Q_i),y)\le(6.5+i)\lambda^{-1/2}$, so $p(Q_0),\dots,p(Q_n)\in\mathsf B$ for $n=\lfloor\rho\rfloor-7\ge\rho-8\ge\frac\rho2$. By (7.5), $\ell(Q_i)$ is strictly increasing, so the cells $Q_0,\dots,Q_{n-1}$ are distinct, and
$$\sum_{i=0}^{n-1}\frac{c_0}{4\mathsf a_{Q_i}}\le\ell(Q_n)-\ell(Q_0)\le H .$$
So fewer than $\frac n2$ of the indices $i<n$ satisfy $\mathsf a_{Q_i}<\frac{c_0n}{8H}$, and therefore *at least $\frac n2\ge\frac\rho4$ distinct cells $Q$ with $p(Q)\in\mathsf B$ satisfy $\mathsf a_Q\ge\frac{c_0n}{8H}\ge\frac{c_0\rho}{16H}$.*

Now take a maximal set of centres $y_1,\dots,y_J\in B(x,\frac R4)$ with pairwise distances $\ge2\rho\lambda^{-1/2}$. The discs $\mathsf B_j=B(y_j,\rho\lambda^{-1/2})$ are disjoint, and $JC_g(2\rho\lambda^{-1/2})^2\ge c_g(R/4)^2$, so $J\ge\frac{c_g}{64C_g}\frac{K^2}{\rho^2}$. Cells with $p(Q)$ in different $\mathsf B_j$ are different. With $\mathcal Q=\{Q:p(Q)\in B(x,\frac R2)\}$,
$$\#\Bigl\{Q\in\mathcal Q:\ \mathsf a_Q\ge\frac{c_0\rho}{16H}\Bigr\}\ \ge\ J\cdot\frac\rho4\ \ge\ c(g)\,\frac{K^2}\rho\qquad\Bigl(16\le\rho\le\frac K4\Bigr).$$
Integrating the distribution function,
$$\sum_{Q\in\mathcal Q}\mathsf a_Q=\int_0^\infty\#\{Q\in\mathcal Q:\mathsf a_Q\ge\tau\}\,d\tau\ \ge\ \int_{16}^{K/4}c(g)\frac{K^2}\rho\cdot\frac{c_0}{16H}\,d\rho\ =\ c'(g)\,\frac{K^2}H\log\frac K{64}\ \ge\ \frac{c'(g)}7\,\frac{K^2\log K}H,$$
as $\log\frac K{64}\ge\frac17\log K$ for $K\ge128$. The discs $B(p(Q),\sigma)$, $Q\in\mathcal Q$, lie in $B(x,\frac R2+\sigma)\subset D$. So (7.6), $\sigma^2K^2=\frac1{16}R^2$ and $H=C_5\log\lambda$ give the claim.

**Step 6 (all discs).** Let $D=B(x,R)$ be as in Theorem 4 and $K=R\sqrt\lambda\ge1$. If $K<128$, Theorem 3 gives the bound, since $1+\log128<6$. If $K\ge128$, let $K_*=\min(K,(\log\lambda)^{1/3})\ge128$ (for $\lambda\ge\lambda_0$) and $R_*=K_*\lambda^{-1/2}\le R$. If $R_*>\frac R2$, use $B(x,R_*)\subset D$ and Step 5. If
$R_*\le\frac R2$, take a maximal set of points in $B(x,\frac R2)$ with pairwise distances $\ge2R_*$; the discs of radius $R_*$ about them are disjoint, lie in $D$, and their number is $\ge\frac{c_g}{16C_g}\frac{R^2}{R_*^2}$. By Step 5 in each of them, $\operatorname{Area}(\{f>0\}\cap D)\ge b_2\frac{\log K_*}{\log\lambda}R^2$. Finally
$\log K_*\ge\frac13\log\min(K,\log\lambda)$ and $\log K_*\ge\log128\ge1$, so $\log K_*\ge\frac16(1+\log\min(K,\log\lambda))$. With (F3) this is Theorem 4. $\square$

**Corollary 5.** (i) Suppose $r_i\sqrt{\lambda_i}\ge1$ and $\lambda_i\ge\lambda_0$. Theorem 4 gives $1+\log\min(r_i\sqrt{\lambda_i},\log\lambda_i)\le C/b$. As $\log\lambda_i\to\infty$, for large $i$ the minimum is $r_i\sqrt{\lambda_i}$, so $r_i\sqrt{\lambda_i}\le e^{C/b}$. (ii) Necessity is (i) (with $\operatorname{inj}(\mathbb S^2)=\pi$). Conversely let $r_i\sqrt{\lambda_i}\le c$ for all $i$. By item (D) of
the N083 sheet (verified: hostile audit B and blind reconstruction B in `targets/quasisymmetry-scale/AUDIT.md`): for $k\ge1$ with $c<j_{k,1}$, every $n\ge n_0(k,c)$ and every $r\in(0,c/n]$ there is $u\in\mathcal H_n$, $u\not\equiv0$, vanishing at the north pole $\mathbf n$, with ratio $\le8.1k/\log\lambda_n$ on $B(\mathbf n,r)$. Since
$r_i\le c/\sqrt{\lambda_i}<c/n_i$, this applies for all large $i$; for the finitely many remaining $i$ any $f_i\in\mathcal H_{n_i}\setminus\{0\}$ with a zero at the centre will do if $C\ge\log\lambda_i$ (the constant in (ii) may depend on the sequence). $\square$

---

## 8. What this means for the sheets

- **N081: answered completely (conjecture proved).** The conjecture box on the sheet is Theorem 3, and the companion form is Theorem 2. With NPS Theorem 1.5 the order $1/\log\lambda$ is optimal. NPS suspected that the double logarithm "reflects a deficiency in our method"; this is confirmed.
- **N083(a): answered completely.** The slowest admissible rate is exactly the wavelength: a sequence of radii is admissible on the round sphere if and only if $r_i=O(\lambda_i^{-1/2})$. The sheet's other open point, "a lower bound that grows with $c$" on caps of radius $c/n$ centred at zeros, is also answered: for
  $n\ge n_0(c)$ the ratio is $\ge b'(1+\log^+c)/\log\lambda_n$ with an absolute $b'>0$ (Theorem 3 for $c\le2$, Theorem 4 for larger $c$).
- **N082** stays as it is: whether a bi-Lipschitz factorization exists is not decided, but its main motivation is gone.
- **Still open:** the exact order of the minimal ratio on discs of radius $K\lambda^{-1/2}$ as a function of $K$ (between $\log K/\log\lambda$, Theorem 4, and $CK/\log\lambda$, item (D) of N083); rough metrics; dimension $\ge3$ (N084).

## 9. Literature and novelty

**Read.** NPS (arXiv:math/0402412v2, full text): Theorems 1.4, 1.5, 2.2, 2.3, Lemmas 2.6, 2.13, 3.3, 3.4, 3.9, Theorem 3.2, Theorem 4.1, §5, §7.1, §7.2. F. Nazarov, M. Sodin, *Coarse equidistribution of the argument of entire functions of finite order*, Mat. Fiz. Anal. Geom. 11 (2004), no. 4, 492–506, arXiv:math/0410341v1 (full text):
Theorem 1.5 is the sector theorem used in §5; it does not mention eigenfunctions or the double logarithm. Logunov–Malinnikova, review (Curr. Dev. Math. 2018), §3.7: "The extra factor of log log λ is the price payed for using quasiconformal mappings." Muirhead–Wigman, arXiv:2604.22567v2 (May 2026), introduction and acknowledgements: the bound "is sharp up to the
factor" $\sqrt{\log\log\lambda_j}$. Levitin–Mangoubi–Polterovich, *Topics in Spectral Geometry* (2023; text of 29 May 2023 with errata and addenda), searched for the local asymmetry theorem: only a remark on doubling exponents cites NPS. Z. Wang, arXiv:2609.11444 (HTML text) searched: harmonic functions only.

**Searched (21 December 2026).** OpenAlex list of works citing NPS (52 records returned, all titles scanned; newest 17 December 2026: a preprint on nodal length with boundary, no asymmetry statement in its abstract); OpenAlex full-text search "Sign and area in nodal geometry" with "log log" (12 records); arXiv API: "similarity principle" with eigenfunctions / nodal / unique continuation
(0 / 0 / 2 hits, the two on Landis' conjecture in the plane), "Vekua", "pseudo-analytic", "generalized analytic" with nodal or eigenfunction (nothing relevant), "local asymmetry" with eigenfunctions (2: NPS and Mangoubi), "sign distribution" with eigenfunctions (1: Muirhead–Wigman), author searches Logunov–Nazarov, Sodin and Mangoubi, "doubling index" with "positivity" (4: Wang's preprint, the rest unrelated), "quasiconformal" with eigenfunctions and nodal (1, unrelated); three web searches, two for a removal of the double
logarithm and one for the scale question of NPS §7.2 (nothing beyond NPS, Muirhead–Wigman and the review). The search engine's own summary calls the quasiconformal map a "similarity principle"; the papers it cites do not do this.

**Verdicts.**
- Lemmas 1 and 2: KNOWN in substance (Bers, Vekua: generalized analytic functions; the representation $F=\operatorname{Re}(e^sG)$ of real solutions is classical and has been used in unique continuation).
- Lemmas 4–6 and Theorem 1 for $\varphi\equiv1$: KNOWN (NPS Theorem 2.3; Nazarov–Sodin 2004, Theorem 1.5 and its Main Lemma). Our proof is a rearrangement of theirs.
- Theorems 1 ($\varphi\not\equiv1$), 2, 3: NEW AS FAR AS WE CAN TELL. The new point is only the combination: replace the quasiconformal change of variables by the similarity principle and use a sector of opening less than $\pi$. A forthcoming paper of Logunov and Nazarov on quasi-symmetry at a fixed scale is cited as "to appear" by Muirhead–Wigman; we could not see it.
- Theorem 4 and Corollary 5: NEW AS FAR AS WE CAN TELL (the multi-scale counting of cells along growth paths was not found anywhere).

**Credit.** The strategy (Donnelly–Fefferman doubling, reduction to wavelength discs, argument variation) is that of NPS; the sector statement is due to Nazarov and Sodin.

## 10. Steps an auditor should attack hardest

1. (3.2): the sign and the size of $\operatorname{Im}s$; that $G(0)=0$ requires the normalization $v(0)=0$; that (H) holds after dividing by $\varphi_0(0)$.
2. Lemma 3, in particular the use of a second representation ($\hat g$ with $v-\bar v$) and the scaling to discs $D(x,R)$; it is used with several radii in §7.
3. Lemma 4, Step 1: the count of full periods and the constants; Step 2: the definition of $\rho_j$.
4. (F2) is used for metric discs of all radii below $\operatorname{inj}(S)$ and all $\lambda\ge3$: compare with the exact statement of NPS Theorem 4.1 and Donnelly–Fefferman.
5. §7, Step 2: the chain of discs, the existence of a zero in $D(x,8t)$, three circles, and the radii ($8t$, $9t$, $18t$, $26t$); the change from the chart at $p$ to metric discs at $p'$.
6. §7, Steps 4–5: that the cells on a path are distinct, that the path stays in $\mathsf B$ for at least $\rho/2$ steps, that cells are counted once for disjoint $\mathsf B_j$, and the integration over $\rho$.
7. §7, Step 5(i): the only place where $K\le(\log\lambda)^{1/3}$ is used.

The weakest step, in the sense of having the most moving parts, is §7, Step 2. Part I does not depend on it.

## 11. Proposed sheet text

### 11.1 N081 (status line and section "Our progress")

```latex
\textbf{Our progress:} claimed, audit pending: the conjecture is proved (the factor $\sqrt{\log\log\lambda}$ is removed), see below.

\section{Our progress}
claimed, audit pending --- complete answer.

\begin{quote}
\textbf{Answer: yes.} \emph{Theorem.} Let $(S,g)$ be a compact connected surface with a $C^\infty$ Riemannian metric. There is
$a=a(g)>0$ such that for every $\lambda\ge3$, every real $f_\lambda\not\equiv0$ with $\Delta_gf_\lambda+\lambda f_\lambda=0$ and every
metric disc $D$ of radius less than the injectivity radius with $S_+(\lambda)\cap\frac12D\ne\varnothing$,
\[
\operatorname{Area}(S_+(\lambda)\cap D)\ \ge\ \frac a{\log\lambda}\,\operatorname{Area}(D).
\]
By \cite[Thm.~1.5]{NPS} the order $1/\log\lambda$ is sharp. \emph{Schr\"odinger form.} There is an absolute $c>0$ such that if
$q\in L^\infty(\mathbb D)$ is real, $\|q\|_\infty\le\frac18$, $\Delta F+qF=0$ in $\mathbb D$, $F\not\equiv0$ is real and $F(0)=0$, then
$\operatorname{Area}\{F>0\}\ge c/\log\beta^*(F)$.

\emph{Proof in brief.} Let $\varphi$ be the positive solution of \cite[Lemma~3.3]{NPS}; besides $\varphi\approx1$ one has
$|\nabla\log\varphi|\le C\|q\|$. Let $u=F/\varphi$ and let $v$, $v(0)=0$, be the conjugate function: $v_x=-\varphi^2u_y$,
$v_y=\varphi^2u_x$. Instead of $u+iv$, which is only quasiregular, take $G_0=\varphi u+iv/\varphi$. A direct computation gives
$\bar\partial G_0=(\bar\partial\log\varphi)\,\overline{G_0}$. By the similarity principle of Bers and Vekua, $G_0=e^sG$ with $G$
holomorphic in $\mathbb D$, $G(0)=0$ and $|s|\le\frac12$. Hence $F=\operatorname{Re}(e^sG)>0$ wherever $|\arg G|<\pi/3$. For a holomorphic
$G$ with $G(0)=0$ the set where $\arg G$ lies in a fixed sector has area at least $c/\log(\text{doubling exponent of }G)$: this is a
theorem of Nazarov and Sodin \cite[Thm.~1.5]{NS04}, proved like \cite[Thm.~2.3]{NPS}. The doubling exponents of $G$ and $F$ are
comparable. No change of variables is made, so nothing is lost. The passage to surfaces is that of \cite[\S5]{NPS}: isothermal
coordinates, the Donnelly--Fefferman bound $\beta(D,f_\lambda)\le a\sqrt\lambda$, and the density of the nodal set at the wavelength scale.

\emph{Credit.} The strategy is that of \cite{NPS}; the sector theorem is due to Nazarov and Sodin \cite{NS04}; the similarity principle is
classical \cite{Bers,Vek}. New, as far as we can tell, is their combination, which avoids quasiconformal maps.

\noindent\emph{What remains:} nothing for the question as stated. On discs of radius much larger than $\lambda^{-1/2}$ the bound can be
improved, see problem N083.
\end{quote}

% new bibliography entries
\bibitem{NS04} F.~Nazarov, M.~Sodin, \emph{Coarse equidistribution of the argument of entire functions of finite order}, Mat.\ Fiz.\
Anal.\ Geom.\ \textbf{11} (2004), no.~4, 492--506; arXiv:math/0410341.
\bibitem{Bers} L.~Bers, \emph{Theory of pseudo-analytic functions}, Institute for Mathematics and Mechanics, New York University, 1953.
\bibitem{Vek} I.~N.~Vekua, \emph{Generalized analytic functions}, Pergamon Press, London, 1962.
```

### 11.2 N083 (addition to "Our progress"; the status of question (a) changes to answered)

```latex
\emph{Third pass (claimed, audit pending): question (a) is answered; the wavelength is the slowest possible scale.}
\begin{itemize}
\item[(F)] Let $(S,g)$ be a compact connected surface with a $C^\infty$ metric. There are $\lambda_0$ and $b>0$, depending only on $g$, such
that for $\lambda\ge\lambda_0$, every real eigenfunction $f_\lambda\not\equiv0$ and every metric disc $D$ of radius
$R\in[\lambda^{-1/2},\operatorname{inj}(S))$ with $S_+(\lambda)\cap\frac12D\ne\varnothing$,
\[
\frac{\operatorname{Area}(S_+(\lambda)\cap D)}{\operatorname{Area}(D)}\ \ge\ \frac b{\log\lambda}\bigl(1+\log\min(R\sqrt\lambda,\log\lambda)\bigr).
\]
\item[(G)] Consequently, if $\operatorname{Area}(\{f_i>0\}\cap D_i)\le C\operatorname{Area}(D_i)/\log\lambda_i$ with a fixed $C$, $\lambda_i\to\infty$ and
$D_i$ centred at zeros of $f_i$, then $r_i\sqrt{\lambda_i}$ is bounded. With (D): on $\mathbb S^2$ a sequence of radii $r_i\in(0,\pi)$ is
admissible in question (a) if and only if $\sup_ir_i\sqrt{\lambda_i}<\infty$.
\end{itemize}
\emph{Proof in brief.} Use the representation $F=\operatorname{Re}(e^sG)$ of problem N081 in discs of radius $\frac14\lambda^{-1/2}$ centred at
zeros $p$. If the positivity set has area $\mathsf a_p$ (in rescaled units) in such a disc, the variation of $\arg G$, hence the
doubling exponent, grows at least by the factor $2^{c/\mathsf a_p}$ between two fixed radii. By propagation of smallness (three circles for
$G$) a comparable doubling exponent is found around another zero at distance $O(\lambda^{-1/2})$, so the step can be iterated. The
logarithms of the doubling exponents are at most $C\log\lambda$ \cite{DF88}; so along a path of $m$ steps
$\sum1/\mathsf a_{p}\le C\log\lambda$, and at least half of its cells have $\mathsf a_p\ge cm/\log\lambda$. Hence every disc of radius
$\rho\lambda^{-1/2}$ contains at least $c\rho$ cells with $\mathsf a_p\ge c\rho/\log\lambda$. Summing over disjoint discs, and then over all
scales $1\ll\rho\ll K$, gives the total $\ge cK^2\log K/\log\lambda$ in a disc of radius $K\lambda^{-1/2}$.

\noindent\emph{Still open:} the exact dependence of the smallest ratio on $K=R\sqrt\lambda$, between $\log K/\log\lambda$ (F) and
$CK/\log\lambda$ (D).
```

(For N082 a one-line remark is enough: the application to N081 no longer needs a bi-Lipschitz map.)

## 12. References (data checked on 21 December 2026 with Crossref, arXiv or the journal page, except where marked)

- [NPS] F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005), no. 4, 879–910, DOI 10.1353/ajm.2005.0030; arXiv:math/0402412v2 (theorem numbers follow v2).
- [NS04] F. Nazarov, M. Sodin, *Coarse equidistribution of the argument of entire functions of finite order*, Mat. Fiz. Anal. Geom. 11 (2004), no. 4, 492–506; arXiv:math/0410341v1.
- [DF88] H. Donnelly, C. Fefferman, *Nodal sets of eigenfunctions on Riemannian manifolds*, Invent. Math. 93 (1988), 161–183, DOI 10.1007/BF01393691.
- [Vek] I. N. Vekua, *Generalized analytic functions*, Pergamon Press, 1962 (Chapter III, pp. 130–220, DOI 10.1016/B978-0-08-009693-3.50009-2). The similarity principle is proved here, so no theorem number is needed.
- [Bers] L. Bers, *Theory of pseudo-analytic functions*, lecture notes, New York University, 1953 (from memory; not looked up).
- [LM] A. Logunov, E. Malinnikova, *Review of Yau's conjecture on zero sets of Laplace eigenfunctions*, Curr. Dev. Math. 2018, 179–212, DOI 10.4310/CDM.2018.v2018.n1.a4; arXiv:1908.01639.
- [MW26] S. Muirhead, I. Wigman, *Sign-balance of random Laplace eigenfunctions*, arXiv:2604.22567v2 (2026).
- [Item (D)] `problems/N083-*/problem.tex`, section "Our progress", second pass; proofs in `targets/quasisymmetry-scale/constructor_B.md` and `paper/quasisymmetry-scale/`.

Last revision: 13:25 PT, 21 December 2026 (after two internal read-throughs by fresh readers, one per part, which found no error in the proofs; their wording fixes are included).
