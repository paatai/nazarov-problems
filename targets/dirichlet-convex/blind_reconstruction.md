# Blind reconstruction of Claim C (target `dirichlet-convex`)

**Level 1** (only the statement of Claim C was given). Role: blind reconstructor.
Blindness: no other file of this target folder was opened, listed or grepped, and no version-control history about it was read.
Sources used: the problem sheet `problems/N137-discrete-versus-continuous-dirichlet-kernels-for/problem.tex`, the standard
references in §7, and my own scratch code in `code_blind/` (`model.py`, `direct.py`, `constants.py`).

Author line (if one is needed): Curated by Paata Ivanisvili.

---

## 0. Outcome

All three parts of Claim C reconstruct, with constants at least as good as the stated ones:

* **Existence of the limit (Theorem A).** For every \(a\ge b>0\),
  \(\lambda^{-1/2}\tilde L_\lambda\to \frac{ab}{\pi}\cdot\frac{2}{\pi}\int_Q h^{-3/2}\) and
  \(\lambda^{-1/2}L_\lambda\to \frac{ab}{\pi}\int_Q \mathbb E\big|\sum_{m\in\mathbb Z^2} h(\xi+m)^{-3/2}\cos\vartheta_m\big|\,d\xi\),
  where \(h(\xi)=\sqrt{a^2\xi_1^2+b^2\xi_2^2}\) and \((\vartheta_m)\) are i.i.d. uniform on \([0,2\pi)\).
  So \(\rho(a,b)\) exists, depends only on \(t=a/b\), and is the "random-phase" ratio (2.3) below.
* **Decisive lower bound (Theorem B2).** For \(t\ge 2\),
  \(\rho\ge \kappa\log(t/2)\) with \(\kappa=\pi/(4\sqrt3\,B(\tfrac12,\tfrac14))=0.0864683\ldots\), and also
  \(\rho\ge 0.12228\log(t/2)-0.03291\) (equivalently \(\rho\ge 0.12228\log(a/b)-0.11767\)).
* **\(\rho\ge1\) and upper bound (Theorems B1, B3).** \(\rho\ge 1\) for all \(t\); \(\rho\le 2.893\) for \(1\le t\le 2\) and
  \(\rho\le 2.989+0.2901\log(t/2)\) for \(t\ge2\). Both imply the stated \(\rho\le 3.12+0.434\log^+(a/(2b))\).
* **Supplement (Proposition C, beyond Claim C).** \(\rho(t)/\log t\to\Gamma(\frac34)/(2\Gamma(\frac14))=0.16899\ldots\) as \(t\to\infty\).
  This sharp slope lies inside the window \([0.0864,0.434]\) of Claim C.

**Mechanism.** By Poisson summation (applied to a smoothed indicator), \(D_\lambda\) is the periodization
\(\sum_m \tilde D_\lambda(\xi+m)\). Stationary phase gives
\(\lambda^{-1/2}\tilde D_\lambda(\eta)\approx \frac{ab}{\pi}h(\eta)^{-3/2}\cos(2\pi\lambda h(\eta)-\frac{3\pi}{4})\),
and the phases \(\lambda h(\xi+m)\bmod 1\) become jointly equidistributed as \(\lambda\to\infty\), because no nontrivial integer
combination of the functions \(h(\cdot+m)\) is constant (each is singular at its own point \(-m\)). For a long ellipse, at a
frequency \(\xi\) with \(1/t\ll|\xi_1|\le 1/2\) about \(t|\xi_1|\) aliases \(m=(0,m_2)\) have comparable size, and their
random sum has \(L^2\) size \(\asymp 1/(t|\xi_1|)\) (in units where \(b=1\)), which is much larger than the single continuous term.
Integrating \(d\xi_1/|\xi_1|\) from \(1/t\) to \(1/2\) gives \(\log t\), while the continuous kernel only gives \(O(1/t)\).

---

## 1. Notation, elementary facts, cited theorems

Throughout \(a\ge b>0\), \(E=E_{a,b}\), \(t=a/b\ge1\), \(e(x)=e^{2\pi i x}\), \(Q=[-\frac12,\frac12]^2\), \(|\cdot|\) is the
Euclidean norm and \(|\cdot|_\infty\) the max norm. \(\lambda\) is real and all limits are \(\lambda\to\infty\) with \(a,b\) fixed.

\(h(\xi):=\sqrt{a^2\xi_1^2+b^2\xi_2^2}\) (the support function of \(E\)). Elementary facts:

* (h1) \(h(s\xi)=|s|h(\xi)\), and \(b|\xi|\le h(\xi)\le a|\xi|\).
* (h2) \(|\{h\le r\}|=\pi r^2/(ab)\). Hence \(\int_{\{h\le s\}}h^{-3/2}=4\pi s^{1/2}/(ab)\) and
  \(\int_{\{h\ge s\}}h^{-5/2}=4\pi s^{-1/2}/(ab)\), with both integrals over \(\mathbb R^2\).
* (h3) \(h\) is real-analytic on \(\mathbb R^2\setminus\{0\}\) and not differentiable at \(0\). If \(h\) had a gradient \(p\) at \(0\), then
  \(|s|h(v)=h(sv)=s\,p\cdot v+o(s)\) would force \(h(v)=0\) for all \(v\).
* (h4) For \(\xi\in Q\) and \(m\in\mathbb Z^2\setminus\{0\}\): \(|\xi+m|\ge|m|_\infty-\frac12\ge \frac12|m|_\infty\), hence
  \(h(\xi+m)\ge \frac b2|m|_\infty\ge \frac b2\). Since \(\#\{m:|m|_\infty=n\}=8n\), the sums
  \(K_\alpha:=\sum_{m\ne0}(\frac12|m|_\infty)^{-\alpha}\) are finite for \(\alpha>2\).

Cited standard facts (with hypotheses):

* (F1) *Fourier transform of the unit disc.* For \(v\in\mathbb R^2\setminus\{0\}\), \(\int_{|u|\le1}e(u\cdot v)\,du=J_1(2\pi|v|)/|v|\)
  (Grafakos, *Classical Fourier Analysis*, App. B, Fourier transforms of radial functions; Stein–Weiss, Ch. IV §3).
* (F2) *Bessel bounds.* (a) \(|J_1(z)|\le z/2\) for \(z\ge0\) (DLMF 10.14.4, valid for \(\nu\ge-\frac12\), real argument).
  (b) Hankel's expansion with error bounds (DLMF 10.17.3 and §10.17(iii): for real \(\nu\), \(z>0\), and at least \(\nu-\frac12\)
  retained terms, the remainder is bounded by the first neglected term). For \(\nu=1\) this gives
  \(J_1(z)=\sqrt{2/(\pi z)}\,(P\cos\omega-Q\sin\omega)\) with \(\omega=z-\frac{3\pi}4\), \(|P-1|\le\frac{15}{128z^2}\) and
  \(|Q|\le\frac{3}{8z}+\frac{315}{3072z^3}\). Hence for \(z\ge1\),
  \(J_1(z)=\sqrt{2/(\pi z)}\,(\cos\omega+r(z))\) with \(|r(z)|\le C_2/z\) and \(C_2=0.6\).
  Also \(C_1:=\sup_{z>0}z^{1/2}|J_1(z)|\le\sqrt{2/\pi}\,(1+C_2)<1.3\).
  Only \(r(z)=O(1/z)\) and \(C_1<\infty\) are used below; the numerical values of \(C_1,C_2\) play no role.
* (F3) *Poisson summation.* If \(f\in C_c^\infty(\mathbb R^2)\), then \(\sum_{k\in\mathbb Z^2}f(k)=\sum_{m\in\mathbb Z^2}\hat f(m)\),
  where \(\hat f(\eta)=\int f(x)e(-x\cdot\eta)dx\), and both series converge absolutely (Stein–Weiss, Ch. VII §2, Poisson summation
  formula; the hypothesis there is \(|f(x)|+|\hat f(x)|\le C(1+|x|)^{-2-\delta}\) for some \(\delta>0\), which holds for \(C_c^\infty\)
  functions).
* (F4) *Real-analytic functions.* Let \(U\subset\mathbb R^d\) be open and connected and \(F:U\to\mathbb R\) real-analytic. If \(F\not\equiv0\),
  then \(\{F=0\}\) is Lebesgue-null (e.g. Krantz–Parks, *A Primer of Real Analytic Functions*; Mityagin, *The zero set of a real
  analytic function*). If \(F\) vanishes on a nonempty open subset, then \(F\equiv0\) (identity theorem).
* (F5) The Riemann–Lebesgue lemma on \(\mathbb R\), the inverse function theorem, the fact that \(C^1\) maps between open subsets of
  \(\mathbb R^2\) send null sets to null sets, and the real Stone–Weierstrass theorem on compact Hausdorff spaces.
* (F6) *Independent series.* If \((Y_m)\) are independent, mean zero, and \(\sum\mathbb E Y_m^2<\infty\), then \(\sum Y_m\) converges a.s. and
  in \(L^2\), for any enumeration, to the same limit (Kolmogorov's one-series theorem together with orthogonality).

**Fixed mollifier.** Fix \(\varphi\in C_c^\infty(\mathbb R^2)\) that is even, \(\ge0\), has \(\int\varphi=1\) and
\(\operatorname{supp}\varphi\subset\{|x|\le\frac12\}\). Let \(\Phi(\eta):=\int\varphi(x)e(x\cdot\eta)dx\). Then \(\Phi\) is real, even,
Schwartz, \(|\Phi|\le1\), \(\Phi(0)=1\). For \(\varepsilon\in(0,1]\) put \(\varphi_\varepsilon(x)=\varepsilon^{-2}\varphi(x/\varepsilon)\),
so that \(\int\varphi_\varepsilon(x)e(x\cdot\eta)dx=\Phi(\varepsilon\eta)\) and \(\operatorname{supp}\varphi_\varepsilon\subset\{|x|\le\varepsilon/2\}\).

---

## 2. Theorem A: the limit exists and equals a random-phase integral

Let \((\vartheta_m)_{m\in\mathbb Z^2}\) be i.i.d. uniform on \([0,2\pi)\). For \(\xi\in Q\setminus\{0\}\), (h4) gives
\(\sum_m h(\xi+m)^{-3}\le h(\xi)^{-3}+K_3b^{-3}<\infty\). By (F6) the series
\[X_\xi:=\sum_{m\in\mathbb Z^2}h(\xi+m)^{-3/2}\cos\vartheta_m\]
converges a.s. and in \(L^2\), with \(\mathbb E X_\xi^2=\frac12\sum_m h(\xi+m)^{-3}\). Put
\[J_{a,b}:=\int_Q h^{-3/2}\,d\xi,\qquad N_{a,b}:=\int_Q\mathbb E|X_\xi|\,d\xi .\]
Both are finite: \(\mathbb E|X_\xi|\le(\mathbb E X_\xi^2)^{1/2}\le h(\xi)^{-3/2}+K_3^{1/2}b^{-3/2}\), which is integrable by (h2).

> **Theorem A.** As \(\lambda\to\infty\) through the reals,
> \[\lambda^{-1/2}\tilde L_\lambda(E)\to\frac{ab}{\pi}\cdot\frac2\pi J_{a,b},\qquad \lambda^{-1/2}L_\lambda(E)\to\frac{ab}{\pi}N_{a,b}.\]
> Hence \(\rho(a,b)=\lim L_\lambda/\tilde L_\lambda\) exists and \(\rho(a,b)=N_{a,b}/(\frac2\pi J_{a,b})\).
> With \(g_t(\eta):=\sqrt{t^2\eta_1^2+\eta_2^2}\) we have \(h=b\,g_t\), so \(J_{a,b}=b^{-3/2}J(t)\) and \(N_{a,b}=b^{-3/2}N(t)\), where
> \(J(t)=\int_Q g_t^{-3/2}\) and \(N(t)=\int_Q\mathbb E|\sum_m g_t(\xi+m)^{-3/2}\cos\vartheta_m|\,d\xi\). Therefore
> \[\rho(a,b)=\rho(t):=\frac{N(t)}{\frac2\pi J(t)}.\tag{2.3}\]

(Positivity \(N\ge\frac2\pi J>0\) is Lemma 7(a) below.)

### 2.1 The continuous kernel in closed form

**Lemma 1.** For \(\xi\ne0\), \(\tilde D_\lambda(\xi)=\lambda ab\,J_1(2\pi\lambda h(\xi))/h(\xi)\), and \(|\tilde D_\lambda|\le|\lambda E|=\pi ab\lambda^2\).
Consequently:

* (2.1) Let \(V_\lambda:=\{\xi:2\pi\lambda h(\xi)<1\}\), so \(|V_\lambda|=1/(4\pi ab\lambda^2)\). If \(\xi\notin V_\lambda\), then
  \(\lambda^{-1/2}\tilde D_\lambda(\xi)=\frac{ab}{\pi}h(\xi)^{-3/2}\big[\cos(2\pi\lambda h(\xi)-\tfrac{3\pi}4)+r(2\pi\lambda h(\xi))\big]\).
* (2.2) For all \(\eta\ne0\), \(|\tilde D_\lambda(\eta)|\le C_1(2\pi)^{-1/2}ab\,\lambda^{1/2}h(\eta)^{-3/2}\).

*Proof.* Substitute \(x=\lambda(au_1,bu_2)\), so \(dx=\lambda^2ab\,du\) and \(x\cdot\xi=u\cdot v\) with \(v=\lambda(a\xi_1,b\xi_2)\) and
\(|v|=\lambda h(\xi)\). Then (F1) gives \(\tilde D_\lambda(\xi)=\lambda^2ab\,J_1(2\pi\lambda h)/(\lambda h)\).
For (2.1), insert (F2b) and use \(\sqrt{2/(\pi\cdot2\pi\lambda h)}=1/(\pi\sqrt{\lambda h})\). For (2.2), use \(|J_1(z)|\le C_1z^{-1/2}\). \(\square\)

### 2.2 Equidistribution of the phases

**Lemma 2 (non-degenerate phases).** Let \(F\subset\mathbb Z^2\) be finite, \(n\in\mathbb Z^F\setminus\{0\}\), and
\(H(\xi):=\sum_{m\in F}n_m h(\xi+m)\). Then for every \(w\in L^1(Q)\), \(\int_Q w(\xi)\,e(\lambda H(\xi))\,d\xi\to0\) as \(\lambda\to\infty\).

*Proof.* Let \(U:=\mathbb R^2\setminus(-F)\). It is open and connected, and \(H\) is real-analytic on \(U\) by (h3).

(i) *\(H\) is not constant on \(U\).* Pick \(m_0\in F\) with \(n_{m_0}\ne0\), put \(\xi_0=-m_0\), and choose \(r>0\) so that
\(B(\xi_0,r)\) contains no other point of \(-F\). On \(B(\xi_0,r)\setminus\{\xi_0\}\) we have \(H(\xi)=n_{m_0}h(\xi-\xi_0)+R(\xi)\),
with \(R\) real-analytic on all of \(B(\xi_0,r)\). If \(H\equiv c\), then \(h(\zeta)=(c-R(\xi_0+\zeta))/n_{m_0}\) for \(0<|\zeta|<r\).
The right side is \(C^1\) at \(\zeta=0\), and \(h\) is continuous, so \(h\) would be differentiable at \(0\), contradicting (h3).

(ii) *\(Z:=\{\xi\in U:\nabla H(\xi)=0\}\) is null.* If both \(\partial_1H\) and \(\partial_2H\) vanished identically, \(H\) would be constant on the
connected set \(U\). So some \(\partial_iH\not\equiv0\), and \(Z\subset\{\partial_iH=0\}\) is null by (F4).

(iii) *Change of variables.* \(V:=\operatorname{int}Q\cap U\setminus Z\) is open and \(Q\setminus V\) is null. Fix \(\xi^*\in V\) and let
\(e\) be the unit vector with \(e^\perp=(e_2,-e_1)=\nabla H(\xi^*)/|\nabla H(\xi^*)|\). The map \(\Psi(\xi)=(H(\xi),e\cdot\xi)\) has Jacobian
\(\nabla H\cdot e^\perp=|\nabla H(\xi^*)|\ne0\) at \(\xi^*\), so it is a \(C^1\)-diffeomorphism from a neighbourhood \(W\subset V\) of
\(\xi^*\) onto an open set (F5). Cover \(V\) by countably many such \(W_j\) (Lindelöf). If \(S\subset\mathbb R\) is null, then
\(H^{-1}(S)\cap W_j=\Psi_j^{-1}((S\times\mathbb R)\cap\Psi_j(W_j))\) is null (F5). Hence the finite (complex) measure
\(\nu(S):=\int_{V\cap H^{-1}(S)}w\) is absolutely continuous, \(\nu=p(s)\,ds\) with \(p\in L^1(\mathbb R)\), and
\(\int_Qw\,e(\lambda H)=\int_{\mathbb R}e(\lambda s)p(s)\,ds\to0\) by Riemann–Lebesgue. \(\square\)

**Lemma 3 (joint equidistribution).** Let \(F\subset\mathbb Z^2\) be finite, \(\mathbb T=\mathbb R/\mathbb Z\), and let
\(\Gamma:(\bar Q\setminus\{0\})\times\mathbb T^F\to\mathbb R\) be continuous with \(|\Gamma(\xi,\theta)|\le w(\xi)\) for some \(w\in L^1(Q)\). Then
\[\int_Q\Gamma\big(\xi,(\lambda h(\xi+m)\bmod1)_{m\in F}\big)\,d\xi\ \longrightarrow\ \int_Q\int_{\mathbb T^F}\Gamma(\xi,\theta)\,d\theta\,d\xi .\]

*Proof.* Fix \(\delta\in(0,\frac14)\), let \(Q_\delta:=\bar Q\setminus B(0,\delta)\) (compact) and \(K:=Q_\delta\times\mathbb T^F\). The finite sums
\(\sum_ju_j(\xi)P_j(\theta)\), with \(u_j\in C(Q_\delta)\) real and \(P_j\) real trigonometric polynomials, form a subalgebra of \(C(K;\mathbb R)\)
that contains the constants and separates points. By Stone–Weierstrass there is such a sum \(A_\delta\) with
\(\sup_K|\Gamma-A_\delta|\le\delta\). Write \(P_j(\theta)=\sum_n p_{j,n}e(n\cdot\theta)\) (a finite sum over \(n\in\mathbb Z^F\)). Substituting
\(\theta_m=\lambda h(\xi+m)\) turns \(e(n\cdot\theta)\) into \(e(\lambda H_n(\xi))\) with \(H_n=\sum_m n_mh(\cdot+m)\). By Lemma 2
(with \(w=\mathbf 1_{Q_\delta}u_j\)),
\(\int_{Q_\delta}u_jP_j(\lambda h(\cdot+m))\to p_{j,0}\int_{Q_\delta}u_j=\int_{Q_\delta}u_j\int P_j\). Therefore
\(\limsup_\lambda\big|\int_Q\Gamma(\xi,\lambda h)-\int_Q\!\int\Gamma\big|\le2\delta+2\int_{Q\cap B(0,\delta)}w\), and this tends to \(0\)
as \(\delta\to0\). \(\square\)

### 2.3 Proof of Theorem A: continuous part

Split \(Q=(Q\cap V_\lambda)\cup(Q\setminus V_\lambda)\).

* \(\lambda^{-1/2}\int_{Q\cap V_\lambda}|\tilde D_\lambda|\le\lambda^{-1/2}\pi ab\lambda^2|V_\lambda|=\lambda^{-1/2}/4\to0\).
* By (2.1), (F2b) and (h2), the remainder contributes at most
  \(\int_{\{h\ge 1/(2\pi\lambda)\}}h^{-3/2}\,\frac{C_2}{2\pi\lambda h}=\frac{2C_2\sqrt{2\pi}}{ab}\lambda^{-1/2}\to0\).
* \(\int_{Q\cap V_\lambda}h^{-3/2}\le 4\pi(2\pi\lambda)^{-1/2}/(ab)\to0\).
* Lemma 3 with \(F=\{0\}\), \(\Gamma(\xi,\theta)=h(\xi)^{-3/2}|\cos(2\pi\theta-\frac{3\pi}4)|\) and \(w=h^{-3/2}\) gives
  \(\int_Qh^{-3/2}|\cos(2\pi\lambda h-\frac{3\pi}4)|\to\frac2\pi J_{a,b}\).

Hence \(\lambda^{-1/2}\tilde L_\lambda\to\frac{ab}\pi\cdot\frac2\pi J_{a,b}\). \(\square\)

### 2.4 Smoothing and the boundary layer

**Lemma 4 (Poisson for smoothed indicators).** For \(\mu>0\), \(\varepsilon\in(0,1]\), let \(\chi_{\mu,\varepsilon}:=\mathbf 1_{\mu E}*\varphi_\varepsilon\in C_c^\infty\).
Then for every \(\xi\in\mathbb R^2\),
\[\sum_{k\in\mathbb Z^2}\chi_{\mu,\varepsilon}(k)\,e(k\cdot\xi)=\sum_{m\in\mathbb Z^2}\tilde D_\mu(\xi+m)\,\Phi(\varepsilon(\xi+m)),\]
and the series converges absolutely.

*Proof.* Apply (F3) to \(f(x)=\chi_{\mu,\varepsilon}(x)e(x\cdot\xi)\). Then \(\hat f(m)=\chi^\vee(\xi-m)\), where
\(\chi^\vee(\eta):=\int\chi_{\mu,\varepsilon}(x)e(x\cdot\eta)dx=\tilde D_\mu(\eta)\Phi(\varepsilon\eta)\) by the convolution theorem. Replace
\(m\) by \(-m\). \(\square\)

**Lemma 5 (lattice points near \(\partial(\lambda E)\)).** For \(\varepsilon\in(0,1]\) and \(\lambda>2\varepsilon/b\),
\[\#\{k\in\mathbb Z^2:\operatorname{dist}(k,\partial(\lambda E))<\varepsilon\}\le 8\pi a\varepsilon\lambda+C_3(\varepsilon)\lambda^{1/2},\]
where \(C_3(\varepsilon):=2C_1\pi^{-1/2}ab^{-1/2}\sum_{m\ne0}|\Phi(\varepsilon m)||m|^{-3/2}<\infty\).

*Proof.* Let \(\lambda_{1,2}=\lambda\pm2\varepsilon/b\) and \(\psi:=(\mathbf 1_{\lambda_1E}-\mathbf 1_{\lambda_2E})*\varphi_\varepsilon\). Then
\(\psi\ge0\) since \(\lambda_2E\subset\lambda_1E\). We use \(b\bar B\subset E\) and \(\mu E+\nu E=(\mu+\nu)E\).

Let \(\operatorname{dist}(x,\partial(\lambda E))<\varepsilon\).

* \(x+\frac\varepsilon2\bar B\subset\lambda E+\frac{3\varepsilon}2\bar B\subset(\lambda+\frac{3\varepsilon}{2b})E\subset\lambda_1E\).
* If some \(y\in\lambda_2E\) had \(|y-x|\le\varepsilon/2\), then \(y+2\varepsilon\bar B\subset\lambda_2E+\frac{2\varepsilon}bE=\lambda E\),
  so \(B(x,\frac{3\varepsilon}2)\subset\lambda E\) and \(\operatorname{dist}(x,\partial(\lambda E))\ge\frac{3\varepsilon}2\), a contradiction.

So \(\psi(x)=1\) there. Hence the count is at most \(\sum_k\psi(k)=\sum_m\psi^\vee(m)\) by (F3).

* The \(m=0\) term is \(|\lambda_1E|-|\lambda_2E|=\pi ab(\lambda_1^2-\lambda_2^2)=8\pi a\varepsilon\lambda\).
* For \(m\ne0\), \(|\psi^\vee(m)|\le|\Phi(\varepsilon m)|(|\tilde D_{\lambda_1}(m)|+|\tilde D_{\lambda_2}(m)|)\). By (2.2), \(\lambda_2<\lambda_1\le2\lambda\)
  and \(h(m)\ge b|m|\), this is at most \(2C_1\pi^{-1/2}ab^{-1/2}\lambda^{1/2}|\Phi(\varepsilon m)||m|^{-3/2}\). The resulting sum over \(m\ne0\)
  converges because \(\Phi\) is Schwartz. \(\square\)

### 2.5 Proof of Theorem A: discrete part

Fix \(\varepsilon\in(0,1]\) and let \(\lambda>\max(2\varepsilon/b,1/(\pi b))\). Write \(\chi=\chi_{\lambda,\varepsilon}\),
\(D^\varepsilon_\lambda(\xi):=\sum_k\chi(k)e(k\cdot\xi)\) and
\(\mathcal E^\varepsilon_\lambda:=D_\lambda-D^\varepsilon_\lambda=\sum_k(\mathbf 1_{\lambda E}(k)-\chi(k))e(k\cdot\xi)\) (finite sums).

**Step 1 (smoothing error).** If \(\operatorname{dist}(k,\partial(\lambda E))>\varepsilon/2\), the disc \(k+\frac\varepsilon2\bar B\) misses
\(\partial(\lambda E)\). Being connected, it lies in \(\operatorname{int}(\lambda E)\) or in the complement of \(\lambda E\), so
\(\chi(k)=\mathbf 1_{\lambda E}(k)\). Always \(|\mathbf 1_{\lambda E}(k)-\chi(k)|\le1\). By Parseval on \(Q\) (\(|Q|=1\)) and Lemma 5,
\[\|\mathcal E^\varepsilon_\lambda\|_{L^1(Q)}\le\|\mathcal E^\varepsilon_\lambda\|_{L^2(Q)}\le\big(8\pi a\varepsilon\lambda+C_3(\varepsilon)\lambda^{1/2}\big)^{1/2}.\]

**Step 2 (asymptotic form).** By Lemma 4, \(D^\varepsilon_\lambda(\xi)=\sum_m\tilde D_\lambda(\xi+m)\Phi(\varepsilon(\xi+m))\). Put
\(c^\varepsilon_m(\xi):=\Phi(\varepsilon(\xi+m))h(\xi+m)^{-3/2}\). For \(\xi\in Q\setminus V_\lambda\), every argument satisfies
\(2\pi\lambda h(\xi+m)\ge1\): for \(m=0\) by definition, for \(m\ne0\) by (h4) and \(\lambda\ge1/(\pi b)\). So by (2.1),
\[\lambda^{-1/2}D^\varepsilon_\lambda=\tfrac{ab}{\pi}\,(S^\varepsilon_\lambda+R^\varepsilon_\lambda),\qquad
S^\varepsilon_\lambda(\xi):=\sum_mc^\varepsilon_m(\xi)\cos(2\pi\lambda h(\xi+m)-\tfrac{3\pi}4),\qquad
|R^\varepsilon_\lambda(\xi)|\le\tfrac{C_2}{2\pi\lambda}\sum_mh(\xi+m)^{-5/2}.\]

* By (h2) and (h4), \(\int_{Q\setminus V_\lambda}|R^\varepsilon_\lambda|\le\frac{C_2}{2\pi\lambda}\big(4\pi(2\pi\lambda)^{1/2}/(ab)+K_{5/2}b^{-5/2}\big)\to0\).
* On \(V_\lambda\): \(|\lambda^{-1/2}D^\varepsilon_\lambda|\le\pi ab\lambda^{3/2}+C'(\varepsilon)\) by (2.2), where
  \(C'(\varepsilon)=C_1(2\pi)^{-1/2}ab\,b^{-3/2}\sup_{\xi\in Q}\sum_{m\ne0}(\frac12|m|_\infty)^{-3/2}|\Phi(\varepsilon(\xi+m))|<\infty\).
  Since \(|V_\lambda|=1/(4\pi ab\lambda^2)\), the integral over \(V_\lambda\) tends to \(0\). Likewise \(\int_{Q\cap V_\lambda}|S^\varepsilon_\lambda|\to0\).

Hence \(\lambda^{-1/2}\int_Q|D^\varepsilon_\lambda|=\frac{ab}\pi\int_Q|S^\varepsilon_\lambda|+o(1)\).

**Step 3 (equidistribution with infinitely many aliases).** Since \(|\Phi(\eta)|\le C_\Phi(1+|\eta|)^{-3}\) and \(|\xi+m|\ge\frac12|m|_\infty\),
\[\tau_M(\varepsilon):=\sup_{\xi\in Q}\sum_{|m|_\infty>M}|c^\varepsilon_m(\xi)|\le C_\Phi\sum_{|m|_\infty>M}(1+\tfrac\varepsilon2|m|_\infty)^{-3}(\tfrac b2|m|_\infty)^{-3/2}\to0\qquad(M\to\infty).\]
Let \(F_M=\{|m|_\infty\le M\}\) and let \(S^{\varepsilon,M}_\lambda\) be the sum over \(F_M\). Then
\(|\int_Q|S^\varepsilon_\lambda|-\int_Q|S^{\varepsilon,M}_\lambda||\le\tau_M(\varepsilon)\). Apply Lemma 3 with \(F=F_M\) and
\(\Gamma(\xi,\theta)=|\sum_{m\in F_M}c^\varepsilon_m(\xi)\cos(2\pi\theta_m-\frac{3\pi}4)|\), which is continuous on
\((\bar Q\setminus\{0\})\times\mathbb T^{F_M}\) and dominated by \(\sum_{F_M}|c^\varepsilon_m|\in L^1(Q)\). This gives
\(\int_Q|S^{\varepsilon,M}_\lambda|\to N^M_\varepsilon:=\int_Q\mathbb E|\sum_{F_M}c^\varepsilon_m\cos\vartheta_m|\); the shifted phases
\(2\pi\theta_m-\frac{3\pi}4\) are again i.i.d. uniform. With \(N_\varepsilon:=\int_Q\mathbb E|\sum_mc^\varepsilon_m\cos\vartheta_m|\) we have
\(|N^M_\varepsilon-N_\varepsilon|\le\tau_M(\varepsilon)\). Since \(M\) is arbitrary, \(\int_Q|S^\varepsilon_\lambda|\to N_\varepsilon\).

**Step 4.** Steps 1–3 and \(|\,\|f\|_1-\|g\|_1|\le\|f-g\|_1\) give
\[\limsup_{\lambda\to\infty}\big|\lambda^{-1/2}L_\lambda-\tfrac{ab}\pi N_\varepsilon\big|\le\limsup_\lambda\lambda^{-1/2}\|\mathcal E^\varepsilon_\lambda\|_{L^1(Q)}\le(8\pi a\varepsilon)^{1/2}.\]

**Step 5 (\(\varepsilon\to0\)).** For \(\xi\in Q\setminus\{0\}\) let \(X^\varepsilon_\xi:=\sum_mc^\varepsilon_m(\xi)\cos\vartheta_m\). By (F6),
\[\mathbb E|X^\varepsilon_\xi-X_\xi|\le\Big(\tfrac12\sum_m(1-\Phi(\varepsilon(\xi+m)))^2h(\xi+m)^{-3}\Big)^{1/2}\to0,\]
by dominated convergence for series (pointwise \(\Phi(\varepsilon\eta)\to1\), \(|1-\Phi|\le2\), \(\sum h^{-3}<\infty\)). Also
\(|\mathbb E|X^\varepsilon_\xi|-\mathbb E|X_\xi||\le\sqrt2(\sum_mh(\xi+m)^{-3})^{1/2}\in L^1(Q)\). Dominated convergence on \(Q\) gives
\(N_\varepsilon\to N_{a,b}\). Combined with Step 4, for every \(\varepsilon\),
\(\limsup\lambda^{-1/2}L_\lambda\le\frac{ab}\pi N_\varepsilon+\sqrt{8\pi a\varepsilon}\) and
\(\liminf\lambda^{-1/2}L_\lambda\ge\frac{ab}\pi N_\varepsilon-\sqrt{8\pi a\varepsilon}\). Letting \(\varepsilon\to0\) gives
\(\lambda^{-1/2}L_\lambda\to\frac{ab}\pi N_{a,b}\). \(\square\)

**Limit interchanges used, and why they are legal.**

* \(\lambda\to\infty\) before \(M\to\infty\): the tail bound \(\tau_M(\varepsilon)\) is uniform in \(\lambda\).
* \(\lambda\to\infty\) before \(\varepsilon\to0\): Step 4 is a bound on limsup and liminf for each fixed \(\varepsilon\).
* \(\delta\to0\) in Lemma 3: domination by \(w\).
* \(\varepsilon\to0\) inside \(\mathbb E\) and \(\int_Q\): dominated convergence, Step 5.

---

## 3. Theorem B: bounds for \(\rho(t)\)

By Theorem A it suffices to bound \(N(t)\) and \(J(t)\) (normalisation \(b=1\), \(a=t\), \(g=g_t\)). Put
\[\Sigma_t(\xi):=\sum_{m\in\mathbb Z^2}g_t(\xi+m)^{-3},\qquad A(t):=\int_Q\Sigma_t(\xi)^{1/2}\,d\xi,\qquad c_0:=\int_{\mathbb R}(1+s^2)^{-3/4}ds=B(\tfrac12,\tfrac14)=5.2441151\ldots\]

**Lemma 7 (random cosine series).** Let \((c_m)\in\ell^2\) be real, \(s^2=\sum c_m^2\), and \(X=\sum_mc_m\cos\vartheta_m\). Then:

* (a) \(\mathbb E|X|\ge\frac2\pi|c_{m_0}|\) for every \(m_0\);
* (b) \(\mathbb E X^2=s^2/2\) and \(\mathbb E X^4\le\frac34s^4\); hence \(s/\sqrt6\le\mathbb E|X|\le s/\sqrt2\).

*Proof.* (a) \(Y:=X-c_{m_0}\cos\vartheta_{m_0}\) is independent of \(\vartheta_{m_0}\) and has \(\mathbb EY=0\) (an \(L^2\) limit of mean-zero
sums). By Fubini and Jensen in \(Y\), \(\mathbb E|X|\ge\mathbb E|c_{m_0}\cos\vartheta_{m_0}+\mathbb EY|=\frac2\pi|c_{m_0}|\).

(b) For a finite partial sum, symmetry and independence give
\(\mathbb E X_n^4=\frac38\sum c_m^4+\frac34\sum_{m\ne m'}c_m^2c_{m'}^2=\frac34s_n^4-\frac38\sum c_m^4\le\frac34s^4\), using
\(\mathbb E\cos^2=\frac12\) and \(\mathbb E\cos^4=\frac38\). Along an a.s. convergent subsequence, Fatou gives \(\mathbb EX^4\le\frac34s^4\).
Hölder with exponents \(\frac32\) and \(3\) gives \(\mathbb EX^2\le(\mathbb E|X|)^{2/3}(\mathbb EX^4)^{1/3}\), so
\(\mathbb E|X|\ge(s^2/2)^{3/2}(\frac34s^4)^{-1/2}=s/\sqrt6\). The upper bound is Cauchy–Schwarz. \(\square\)

**Lemma 8 (lattice sums of a symmetric decreasing function).** Let \(f:\mathbb R\to[0,\infty)\) be even, integrable, and nonincreasing on
\([0,\infty)\), and let \(y_0\in\mathbb R\). Then \(\int f-f(0)\le\sum_{m\in\mathbb Z}f(y_0+m)\le\int f+f(0)\).

*Proof.* Upper bound: by periodicity take \(y_0\in[-\frac12,\frac12]\). For \(m\ge1\) and \(s\in[y_0+m-1,y_0+m]\) we have
\(|s|\le y_0+m\), because \(y_0+m-1\ge-(y_0+m)\) is equivalent to \(y_0+m\ge\frac12\). So \(f(y_0+m)\le\int_{y_0+m-1}^{y_0+m}f\), and the
sum over \(m\ge1\) is at most \(\int_{y_0}^\infty f\). By evenness the sum over \(m\le-1\) is at most \(\int_{-\infty}^{y_0}f\), and the
\(m=0\) term is at most \(f(0)\).

Lower bound: take \(y_0\in[0,1)\). For \(j\ge0\), \(f(y_0+j)\ge\int_{y_0+j}^{y_0+j+1}f\); for \(j\ge1\), \(f(j-y_0)\ge\int_{j-y_0}^{j-y_0+1}f\).
So the sum is at least \(\int_{y_0}^\infty f+\int_{1-y_0}^\infty f\ge\int f-y_0f(0)-(1-y_0)f(0)\). \(\square\)

**Lemma 9 (bounds for \(J\)).** For \(t\ge1\): \(\frac{2\sqrt2}{t}\,(c_0-2t^{-1/2})\le J(t)\le\frac{2\sqrt2\,c_0}{t}\).

*Proof.* Substituting \(x=|y|s/t\) gives \(\int_{\mathbb R}(t^2x^2+y^2)^{-3/4}dx=c_0\,t^{-1}|y|^{-1/2}\), and
\(\int_{-1/2}^{1/2}|y|^{-1/2}dy=2\sqrt2\); this gives the upper bound. For the lower bound, the removed part \(|x|>\frac12\) is at most
\(\int_{|x|>1/2}(t|x|)^{-3/2}dx=4\sqrt2\,t^{-3/2}\). \(\square\)

(Numerically this lower bound is nearly sharp: \(tJ(t)=9.4005, 10.8793, 12.0129, 13.4187\) for \(t=1,2,4,16\), against lower bounds
\(9.1757, 10.8326, 12.0042, 13.4184\), and upper bound \(14.8326\).)

**Lemma 10 (lower bound for \(A\); the aliasing column).** For \(t\ge2\):
\[A(t)\ge\frac2t\log\frac t2\qquad\text{and}\qquad A(t)\ge\frac2t\Big(\sqrt2\log\frac t2-I_*\Big),\]
where \(I_*:=\int_0^1\frac{\sqrt2-\sqrt{2-v}}{v}dv=2\big[(\sqrt2-1)-\sqrt2\log\frac{2\sqrt2}{\sqrt2+1}\big]=0.3805537\ldots\)

*Proof.* Keep only the column \(m_1=0\). With \(u=t|\xi_1|>0\), Lemma 8 applied to \(f(y)=(u^2+y^2)^{-3/2}\) (where \(\int f=2/u^2\) and
\(f(0)=u^{-3}\)) gives
\[\Sigma_t(\xi)\ge\sum_{m_2\in\mathbb Z}(u^2+(\xi_2+m_2)^2)^{-3/2}\ge\frac2{u^2}-\frac1{u^3}\ \Big(\ge\frac1{u^2}\text{ if }u\ge1\Big).\]
Integrate over \(\{1/t\le|\xi_1|\le\frac12\}\times[-\frac12,\frac12]\). The first bound gives \(2\int_{1/t}^{1/2}\frac{d\xi_1}{t\xi_1}=\frac2t\log\frac t2\).
For the second, \(\frac2t\int_1^{t/2}u^{-1}(2-u^{-1})^{1/2}du\); substituting \(v=1/u\), this equals
\(\frac2t\big(\sqrt2\log\frac t2-\int_{2/t}^1\frac{\sqrt2-\sqrt{2-v}}vdv\big)\ge\frac2t(\sqrt2\log\frac t2-I_*)\). The closed form of \(I_*\)
follows from \(w=\sqrt{2-v}\). \(\square\)

**Lemma 11 (upper bound for \(A\)).** For \(t\ge1\), \(A(t)\le J(t)+T_2(t)+T_3(t)\) with
\[tT_2(t)\le2\big[2F(t)+\sqrt2K(t/2)\big],\qquad tT_3(t)\le\big(2(\pi^2-4)+(14\zeta(3)-8)/t\big)^{1/2},\]
where \(F(T)=\int_0^T(1+s^2)^{-3/4}ds\le c_0/2\) and \(K(T)=\int_0^Tu^{-1}\big(1-(1+4u^2)^{-1/2}\big)^{1/2}du\). Moreover
\(K(T)\le\sqrt2T\) for \(T\le1/\sqrt2\), and \(K(T)\le1+\log(\sqrt2T)\) for \(T\ge1/\sqrt2\).

*Proof.* Split \(\Sigma_t\) into three parts: the term \(m=0\); the terms with \(m_1=0\ne m_2\); the terms with \(m_1\ne0\). Then use
\(\sqrt{x+y+z}\le\sqrt x+\sqrt y+\sqrt z\). The first part integrates to \(J(t)\).

*Column \(m_1=0\), \(m_2\ne0\).* For \(|\xi_2|\le\frac12\), \(|\xi_2+m_2|\ge|m_2|-\frac12\), and each value \(j-\frac12\) (\(j\ge1\)) arises for two \(m_2\).
So the column is at most \(C(u):=2\sum_{j\ge1}(u^2+(j-\frac12)^2)^{-3/2}\). Comparing the terms \(j\ge2\) with an integral,
\[C(u)\le2(u^2+\tfrac14)^{-3/2}+\frac2{u^2}\big(1-(1+4u^2)^{-1/2}\big),\]
because \(\int_{1/2}^\infty(u^2+y^2)^{-3/2}dy=u^{-2}(1-(1+4u^2)^{-1/2})\). Take square roots and integrate:
\(T_2\le\frac2t\int_0^{t/2}C(u)^{1/2}du\). Here \(\int_0^{t/2}\sqrt2(u^2+\frac14)^{-3/4}du=2F(t)\), and the second piece gives \(\sqrt2K(t/2)\).
The integrand of \(K\) is at most \(\min(\sqrt2,1/u)\), because \((1+x)^{-1/2}\ge1-x/2\); this gives the bounds on \(K\).

*Columns \(m_1\ne0\).* Here \(v=t|\xi_1+m_1|\ge t/2\). Lemma 8 gives \(\sum_{m_2}(v^2+(\xi_2+m_2)^2)^{-3/2}\le2v^{-2}+v^{-3}\). For
\(|x|\le\frac12\), \(\sum_{m\ne0}(x+m)^{-2}\) and \(\sum_{m\ne0}|x+m|^{-3}\) are even and increasing in \(|x|\) (their derivatives are
\(2\sum_{j\ge1}[(j-x)^{-3}-(j+x)^{-3}]>0\) and \(3\sum_{j\ge1}[(j-x)^{-4}-(j+x)^{-4}]>0\) for \(x\in(0,\frac12]\)). At \(x=\frac12\) they equal
\(\pi^2-4\) and \(14\zeta(3)-8\). Take the supremum over \(Q\). \(\square\)

> **Theorem B.** For every \(t\ge1\):
>
> * **(B1)** \(\rho(t)\ge1\).
> * **(B2)** \(\rho(t)\ge\frac1{\sqrt6}A(t)/(\frac2\pi J(t))\). Consequently, for \(t\ge2\),
>   \(\rho(t)\ge\kappa\log(t/2)\) with \(\kappa=\pi/(4\sqrt3\,c_0)=0.0864683\ldots\), and \(\rho(t)\ge\sqrt2\kappa\log(t/2)-\kappa I_*=0.1222846\log(t/2)-0.0329059\).
> * **(B3)** \(\rho(t)\le\frac1{\sqrt2}A(t)/(\frac2\pi J(t))\). Consequently \(\rho(t)\le2.8929\) for \(1\le t\le2\), and
>   \(\rho(t)\le2.9888+0.2901\log(t/2)\) for \(t\ge2\).
>
> In particular \(\max\{1,0.0864\log(t/2)\}\le\rho(t)\le3.12+0.434\log^+(t/2)\), which is Claim C.

*Proof.* \(N(t)=\int_Q\mathbb E|X_\xi|\), with coefficients \(c_m=g_t(\xi+m)^{-3/2}\) and \(s=\Sigma_t(\xi)^{1/2}\).

* (B1): Lemma 7(a) with \(m_0=0\) gives \(N\ge\frac2\pi J\).
* (B2), (B3): Lemma 7(b) gives \(A/\sqrt6\le N\le A/\sqrt2\).
* (B2) numbers: Lemma 10 and \(J\le2\sqrt2c_0/t\) give \(\rho\ge\frac1{\sqrt6}\cdot\frac2t\log\frac t2\cdot\frac\pi2\cdot\frac t{2\sqrt2c_0}=\frac{\pi}{4\sqrt3c_0}\log\frac t2\),
  and the same computation with the second bound of Lemma 10.
* (B3) numbers: \(\rho\le\frac\pi{2\sqrt2}\big(1+(tT_2+tT_3)/(tJ)\big)\).
  * For \(t\ge2\): \(2F\le c_0\), \(K(t/2)\le1+\frac12\log2+\log\frac t2\), \(tT_3\le(2(\pi^2-4)+(14\zeta(3)-8)/2)^{1/2}=4.0192\) and
    \(tJ\ge2\sqrt2(c_0-\sqrt2)=10.8326\). So \(tT_2+tT_3\le18.3161+2\sqrt2\log\frac t2\), and
    \(\rho\le1.110721\,(2.69083+0.261103\log\frac t2)=2.98876+0.290013\log\frac t2\).
  * For \(1\le t\le2\): \(2F(t)\le2F(2)\le2(1+2^{-3/4})\), \(K(t/2)\le K(1)\le1+\frac12\log2\),
    \(tT_3\le(2(\pi^2-4)+14\zeta(3)-8)^{1/2}=4.5352\) and \(tJ\ge2\sqrt2(c_0-2)=9.1757\). So \(tT_2+tT_3\le14.7223\) and
    \(\rho\le1.110721\cdot2.604481=2.892850\).

  (These arithmetic constants were recomputed to 30 digits in `code_blind/constants.py`.)
* Claim C: \(\kappa>0.0864\). For \(t<2\), \(\log(t/2)<0\le1\le\rho\). And \(2.989\le3.12\), \(0.2901\le0.434\). \(\square\)

**Corollary (negative answer with absolute constants).** Given \(C<\infty\), pick \(t\) with \(\kappa\log(t/2)>C\). Then for \(W=E_{t,1}\)
(compact, convex, \(0\) interior), \(L_\lambda(W)/\tilde L_\lambda(W)\to\rho(t)>C\). So \(L_\lambda(W)>C\tilde L_\lambda(W)\) for all large
\(\lambda\), and no \(\lambda_0(W)\) can work for \(C\). The lower comparison is not contradicted: \(\rho\ge1\), so
\(L_\lambda\ge(1-o(1))\tilde L_\lambda\) for every ellipse.

---

## 4. Supplement: the exact logarithmic rate, and remarks

This section is not needed for Claim C. It identifies the sharp slope.

> **Proposition C** [proved, modulo the standard (F7)].
> \(\displaystyle\lim_{t\to\infty}\frac{\rho(t)}{\log t}=\frac{\sqrt\pi}{2c_0}=\frac{\Gamma(3/4)}{2\,\Gamma(1/4)}=0.1689945\ldots\)

**(F7) Lindeberg replacement.** Let \(U_1,\dots,U_n\) be independent, mean zero, with finite third moments, and let \(G_1,\dots,G_n\) be
independent centred Gaussians with \(\mathbb EG_i^2=\mathbb EU_i^2\). For \(f\in C^3(\mathbb R)\) with \(\|f'''\|_\infty<\infty\),
\[\big|\mathbb Ef(\textstyle\sum U_i)-\mathbb Ef(\sum G_i)\big|\le\frac{\|f'''\|_\infty}6\sum_i\big(\mathbb E|U_i|^3+\mathbb E|G_i|^3\big).\]
This is the classical replacement argument: swap one variable at a time and Taylor-expand to third order.

**Lemma 12 (quantitative Gaussian approximation of \(\mathbb E|X|\)).** In the setting of Lemma 7, let \(s>0\) and
\(\delta:=\sup_m|c_m|/s\). Then \(|\mathbb E|X|-s/\sqrt\pi|\le2.15\,\delta^{1/3}s\).

*Proof.* First take finitely many terms. Let \(U_m=c_m\cos\vartheta_m\), so \(\mathbb E|U_m|^3=\frac4{3\pi}|c_m|^3\), and let
\(G_m\sim N(0,c_m^2/2)\), so \(\mathbb E|G_m|^3=|c_m|^3/\sqrt\pi\). Then \(G=\sum G_m\sim N(0,s^2/2)\) and \(\mathbb E|G|=s/\sqrt\pi\).
Take \(f_\eta(x)=\sqrt{x^2+\eta^2}\): it satisfies \(||x|-f_\eta(x)|\le\eta\), and \(\|f_\eta'''\|_\infty=3(4/5)^{5/2}\eta^{-2}/2\le0.8587\eta^{-2}\)
(maximum at \(x=\eta/2\)). By (F7) and \(\sum|c_m|^3\le\delta s^3\),
\(|\mathbb E|X|-s/\sqrt\pi|\le2\eta+\frac{0.8587}{6}(\frac4{3\pi}+\frac1{\sqrt\pi})\eta^{-2}\delta s^3\le2\eta+0.1415\,\eta^{-2}\delta s^3\).
Put \(\eta=\delta^{1/3}s\). For infinitely many terms, apply this to the partial sums and let them increase: \(\mathbb E|X_n|\to\mathbb E|X|\)
by \(L^2\) convergence, \(s_n\to s\), and \(\sup|c_m|/s_n\le\delta s/s_n\to\delta\). \(\square\)

*Proof of Proposition C.* Fix \(\omega\ge1\), let \(t\ge2\omega\), and put \(R:=\{\xi\in Q:\omega/t\le|\xi_1|\le\frac12\}\).

* *Coefficients on \(R\).* For \(\xi\in R\), let \(u=t|\xi_1|\in[\omega,t/2]\). Every coefficient satisfies \(c_m^2=g_t(\xi+m)^{-3}\le u^{-3}\): for
  \(m_1=0\), \(g_t\ge t|\xi_1|=u\); for \(m_1\ne0\), \(g_t\ge t|\xi_1+m_1|\ge t/2\ge u\). From the proof of Lemma 10,
  \(s^2\ge2u^{-2}-u^{-3}\ge u^{-2}\). So \(\delta\le u^{-1/2}\le\omega^{-1/2}\), and Lemma 12 gives
  \(|\mathbb E|X_\xi|-s/\sqrt\pi|\le2.15\,\omega^{-1/6}s\) on \(R\).
* *Comparison of \(N\) and \(A\).* Using \(0\le\mathbb E|X_\xi|\le s/\sqrt2\) off \(R\),
  \[|N(t)-A(t)/\sqrt\pi|\le2.15\,\omega^{-1/6}A(t)+(\tfrac1{\sqrt2}+\tfrac1{\sqrt\pi})\int_{Q\setminus R}s .\]
* *The region off \(R\).* The proof of Lemma 11, restricted to \(|\xi_1|<\omega/t\), gives
  \(t\int_{Q\setminus R}s\le tJ+2(2F(2\omega)+\sqrt2K(\omega))+tT_3\le2\sqrt2c_0+2c_0+2\sqrt2(1+\log(\sqrt2\omega))+4.54\).
  This is \(O(1+\log\omega)\), uniformly in \(t\).
* *Size of \(A\).* Lemmas 10 and 11 give \(2(\sqrt2\log\frac t2-I_*)\le tA(t)\le2\sqrt2\log\frac t2+O(1)\), so \(tA(t)/\log t\to2\sqrt2\).

Hence \(\limsup_t|tN(t)/\log t-2\sqrt2/\sqrt\pi|\le2.15\,\omega^{-1/6}\cdot2\sqrt2\) for every \(\omega\), so \(tN(t)/\log t\to2\sqrt2/\sqrt\pi\).
With \(tJ(t)\to2\sqrt2c_0\) (Lemma 9),
\(\rho(t)/\log t=\frac\pi2\cdot\frac{tN/\log t}{tJ}\to\frac\pi2\cdot\frac{2\sqrt2/\sqrt\pi}{2\sqrt2c_0}=\frac{\sqrt\pi}{2c_0}\). \(\square\)

The numerical slopes of the model (§5) are \(\approx0.162\) per unit of \(\log t\) at \(t\approx2\cdot10^3\), and they increase towards
\(0.169\), consistent with Proposition C. The true slope \(0.169\) lies inside the window \([0.0865, 0.434]\) of Claim C.

**Remarks.**

* **Where the constant \(0.0864\) comes from.** \(0.0864683=\pi/(4\sqrt3B(\frac12,\frac14))\) is exactly what one gets from the fourth-moment
  Khintchine constant \(1/\sqrt6\), keeping only the alias column \(m_1=0\), the crude bound \(\Sigma\ge u^{-2}\) for \(u\ge1\), and
  \(J\le2\sqrt2c_0/t\). The stated lower constant is therefore consistent with this route. Replacing \(1/\sqrt6\) by the Gaussian value
  \(1/\sqrt\pi\) (which Lemma 12 justifies where all coefficients are small) and using the second bound of Lemma 10 gives exactly the
  slope \(0.169\) of Proposition C. None of this is needed for Claim C.
* **Where the stated upper constants could come from.** \(3.12\) and \(0.434\) are weaker than what Lemma 11 gives (\(2.99\) and \(0.29\)).
  Any cruder bound for \(T_2\), \(T_3\) or \(J\) along the same lines gives constants of this type.

---

## 5. Numerical evidence (evidence only; not used in any proof)

Code: `code_blind/model.py` evaluates the random-phase formula (2.3). It uses Gauss–Legendre panels in \(\xi\) (14 nodes per panel),
a Poisson-resummed column sum for \(\Sigma_t\), \(3\times81\) explicit aliases, and an exact Gaussian average for the remaining aliases.
The explicit phases are averaged by Monte Carlo with 20000 samples, drawn independently for each \(\xi_1\)-row. Repeated runs with
other seeds and grids agree to about \(\pm0.002\).

A first run reused the same phase samples for all \(\xi\). Its errors did not average out, and it was biased upward by about 0.5–0.8%;
it is superseded by the table below.
`code_blind/direct.py` computes \(L_\lambda\) exactly up to quadrature. It writes \(D_\lambda=\sum_{k_2}e(k_2\xi_2)D_{N(k_2)}(\xi_1)\),
uses an FFT in \(\xi_2\) and a midpoint rule with oversampling 4. \(\tilde L_\lambda\) is computed by an exact polar reduction to a 1-D
integral. Both direct routines were checked against brute force for a small case (agreement to \(10^{-4}\) relative).

**Model values** of (2.3), with the two Khintchine-type bounds of Lemma 7(b):

| \(t\) | \(tJ\) | \(tA\) | \(A/(\sqrt6\cdot\frac2\pi J)\) | \(\rho_{\rm model}\) | \(A/(\sqrt2\cdot\frac2\pi J)\) |
|---:|---:|---:|---:|---:|---:|
| 1 | 9.4005 | 10.5907 | 0.7225 | 1.0866 | 1.2513 |
| 2 | 10.8793 | 12.4742 | 0.7353 | 1.1045 | 1.2735 |
| 4 | 12.0129 | 14.4125 | 0.7694 | 1.1468 | 1.3326 |
| 8 | 12.8342 | 16.3673 | 0.8178 | 1.2123 | 1.4165 |
| 16 | 13.4187 | 18.3264 | 0.8758 | 1.2888 | 1.5170 |
| 32 | 13.8326 | 20.2866 | 0.9405 | 1.3753 | 1.6290 |
| 64 | 14.1255 | 22.2470 | 1.0100 | 1.4700 | 1.7493 |
| 128 | 14.3326 | 24.2075 | 1.0831 | 1.5708 | 1.8760 |
| 256 | 14.4790 | 26.1680 | 1.1590 | 1.6748 | 2.0074 |
| 512 | 14.5826 | 28.1285 | 1.2370 | 1.7819 | 2.1425 |
| 1024 | 14.6558 | 30.0890 | 1.3166 | 1.8913 | 2.2804 |
| 4096 | 14.7442 | 34.0101 | 1.4792 | 2.1158 | 2.5621 |

The increments of \(\rho_{\rm model}\) per doubling of \(t\) are \(0.018, 0.042, 0.066, 0.077, 0.087, 0.095, 0.101, 0.104, 0.107, 0.109\), and
about \(0.112\) per doubling between \(t=1024\) and \(4096\) (i.e. \(0.162\) per unit of \(\log t\)). They increase slowly towards
\(0.169\cdot\log2=0.117\), as Proposition C predicts. The increments of \(tA\) per doubling increase from \(1.88\) to \(1.9605=2\sqrt2\log2\) (reached from
\(t=128\) on), as Lemmas 10–11 predict.

**Direct ratios** \(L_\lambda/\tilde L_\lambda\) (with \(b=1\), \(a=t\); generic \(\lambda\)):

| \(t\) | \(\lambda\) values | direct ratios | model \(\rho(t)\) |
|---:|---|---|---:|
| 1 | 50.37, 100.37, 200.37, 400.37, 800.37, 1600.37 | 1.0953, 1.0917, 1.0900, 1.0885, 1.0888, 1.0881 | 1.0866 |
| 8 | 25.37, 50.37, 100.37, 200.37, 400.37, 800.37 | 1.2241, 1.2196, 1.2170, 1.2149, 1.2137, 1.2129 | 1.2123 |
| 32 | 25.37, 50.37, 100.37, 200.37 | 1.3963, 1.3896, 1.3853, 1.3824 | 1.3753 |
| 128 | 12.37, 25.37, 50.37, 100.37, 200.37, 400.37 | 1.6155, 1.5996, 1.5899, 1.5840, 1.5798, 1.5770 | 1.5708 |
| 512 | 12.37, 25.37, 50.37, 100.37, 200.37 | 1.8407, 1.8203, 1.8075, 1.7997, 1.7942 | 1.7819 |
| 1024 | 6.37, 12.37, 25.37 | 1.9927, 1.9577, 1.9348 | 1.8913 |

Non-generic \(\lambda\) (lattice points on \(\partial(\lambda E)\)) changes nothing visible:

* \(t=1\): \(\lambda=100\) gives \(1.0910\) (against \(1.0917\) at \(100.37\)); \(\lambda=325\), where \(325^2=5^4\cdot13^2\) has many
  representations, gives \(1.0894\) (against \(1.0889\)).
* \(t=2\): \(\lambda=400\) gives \(1.1049\) (against \(1.1051\) at \(400.37\)); the model value is \(1.1045\).

In every row the direct ratio decreases monotonically in \(\lambda\) towards the model value. At the largest \(\lambda\) tested the gaps are
\(0.2\%\) (\(t=1\), \(\lambda=1600\)), \(0.05\%\) (\(t=8\), \(\lambda=800\)), \(0.5\%\) (\(t=32\), \(\lambda=200\)), \(0.4\%\) (\(t=128\), \(\lambda=400\)),
\(0.7\%\) (\(t=512\), \(\lambda=200\)) and \(2.3\%\) (\(t=1024\), only \(\lambda b=25\)). The gaps shrink as \(\lambda b\) grows.

The predicted limits of the normalised quantities are \(\tilde L_\lambda/\sqrt\lambda\to\frac2{\pi^2}tJ(t)\) and
\(L_\lambda/\sqrt\lambda\to\rho(t)\cdot\frac2{\pi^2}tJ(t)\). For \(t=1\) these are \(1.9049\) and \(2.0699\), against observed \(1.8903\) and
\(2.0568\) at \(\lambda=1600\). Both converge slowly: \(\tilde L_\lambda/\sqrt\lambda\) at rate about \(\lambda^{-1/2}\), and \(L_\lambda/\sqrt\lambda\)
somewhat more slowly. The ratio grows like a logarithm of \(t\), as predicted.

---

## 5a. Self-audit: the points a referee should check

These are the places where an error would most plausibly hide, with the reason each one holds.

1. **The Poisson summation step.** The aliasing series \(\sum_m\tilde D_\lambda(\xi+m)\) does not converge absolutely, since
   \(|\tilde D_\lambda|\asymp|\xi|^{-3/2}\) is not summable on \(\mathbb Z^2\). It is never used. Only the mollified identity of Lemma 4 is
   used, where everything is absolutely convergent. The price of mollifying is the boundary layer of Step 1, whose size
   \(\le(8\pi a\varepsilon\lambda+O_\varepsilon(\lambda^{1/2}))^{1/2}\) is then removed by \(\varepsilon\to0\) after \(\lambda\to\infty\).
2. **The lattice count in Lemma 5** needs only \(o(\lambda)\). It is obtained from the same Poisson identity applied to a smooth majorant of the
   boundary layer, so no lattice-point theorem (van der Corput or Hlawka type) is needed.
3. **Equidistribution for every real \(\lambda\to\infty\), not only for almost every \(\lambda\).** This holds because Lemma 2 is a
   Riemann–Lebesgue statement in \(\lambda\) for a fixed absolutely continuous push-forward measure. No arithmetic property of \(a\), \(b\)
   or \(\lambda\) enters. The disc \(a=b\) and rational \(a/b\) are included, and the integer-\(\lambda\) numerics agree.
4. **Non-degeneracy of the phases.** Every nontrivial integer combination \(\sum n_mh(\cdot+m)\) is non-constant, because each \(h(\cdot+m)\) has
   its own cone singularity at \(-m\). Real-analyticity carries non-constancy from a neighbourhood of \(-m_0\), which lies outside \(Q\) when
   \(m_0\ne0\), back into \(Q\).
5. **Infinitely many aliases inside \(\mathbb E|\cdot|\).** For fixed \(\varepsilon\) the tail \(\tau_M(\varepsilon)\to0\) uniformly in \(\xi\) and
   \(\lambda\). As \(\varepsilon\to0\), the \(L^2(\mathbb P)\) continuity of Step 5 is dominated by
   \(\sqrt2\,(\sum_mh(\xi+m)^{-3})^{1/2}\le\sqrt2\,(h(\xi)^{-3/2}+K_3^{1/2}b^{-3/2})\in L^1(Q)\).
6. **The singularity of the \(m=0\) term at \(\xi=0\).** It is handled by \(V_\lambda\) (area \(O(\lambda^{-2})\)) and by integrable domination in
   Lemma 3.
7. **Constants in Theorem B.** Every constant is either a closed form (\(c_0=B(\frac12,\frac14)\), \(I_*\), \(\pi^2-4\), \(14\zeta(3)-8\)) or an
   elementary bound (\(F(2)\le1+2^{-3/4}\), \(K(T)\le1+\log(\sqrt2T)\)). All were recomputed to 30 digits in `code_blind/constants.py`.
   The two Bessel facts used were checked numerically in `code_blind/bessel_check.py`: \(\max_{z\ge1}z|r(z)|=0.375\le0.6\) and
   \(\sup z^{1/2}|J_1|=0.825\).
8. **Where the logarithm comes from.** Only the alias column \(m_1=0\) is used. It contributes \(\Sigma_t\ge(t|\xi_1|)^{-2}\) for
   \(|\xi_1|\ge1/t\) (Lemma 8 and \(\int(u^2+y^2)^{-3/2}dy=2/u^2\)). This is where convexity with curvature, through the \(|\eta|^{-3/2}\)
   decay, and elongation, through the factor \(t\), interact.

---

## 6. Verdicts (level 1)

| Part | Verdict | Constants obtained |
|---|---|---|
| (1) Decisive: \(\liminf L_\lambda/\tilde L_\lambda\ge c\log(a/b)-C'\) | **VALID** | \(\rho\ge\kappa\log(a/(2b))\), \(\kappa=\pi/(4\sqrt3B(\frac12,\frac14))=0.08647>0.0864\); also \(\rho\ge0.12228\log(a/b)-0.11767\) |
| (2) Existence of the limit \(\rho(a,b)\) | **VALID** | \(\rho=N/(\frac2\pi J)\), formula (2.3); depends only on \(a/b\) |
| (3a) \(\rho\ge1\) | **VALID** | Jensen applied to the \(m=0\) alias |
| (3b) Upper bound \(\rho\le3.12+0.434\log^+(a/(2b))\) | **VALID** | stronger: \(\rho\le2.893\) (\(t\le2\)) and \(\rho\le2.989+0.2901\log(t/2)\) (\(t\ge2\)) |
| Consequence: no absolute \(C\) for convex \(W\) | **VALID** | ellipses \(E_{t,1}\) with \(t\to\infty\) |
| Supplement (not part of Claim C): exact slope | proved here (Proposition C, uses the standard Lindeberg bound (F7)) | \(\rho(t)/\log t\to\Gamma(\frac34)/(2\Gamma(\frac14))=0.16899\) |

No step failed, so no missing lemma is reported. The comparison with the written proof was not performed because of the strict blindness
constraint of this task; the coordinator should do it. Note that the stated constant \(0.0864\) coincides with \(\pi/(4\sqrt3B(\frac12,\frac14))\)
from §4, which suggests the written proof uses the same route.

---

## 7. References (standard)

* L. Grafakos, *Classical Fourier Analysis*, 3rd ed., Springer GTM 249 (2014), Appendix B (Bessel functions; Fourier transform of the ball).
* E. M. Stein, G. Weiss, *Introduction to Fourier Analysis on Euclidean Spaces*, Princeton (1971), Ch. IV §3 (radial Fourier transforms) and Ch. VII §2 (Poisson summation).
* NIST Digital Library of Mathematical Functions, §10.14 (inequalities) and §10.17 (Hankel expansions and error bounds).
* G. N. Watson, *A Treatise on the Theory of Bessel Functions*, 2nd ed. (1944), §7.32 (error bounds in Hankel's expansion).
* S. G. Krantz, H. R. Parks, *A Primer of Real Analytic Functions*, 2nd ed., Birkhäuser (2002) (zero sets, identity theorem).
* B. S. Mityagin, *The zero set of a real analytic function*, Mat. Zametki 107 (2020) (zero sets are null).
* F. L. Nazarov, A. N. Podkorytov, St. Petersburg Math. J. 7 (1996), 663–680 (the question; cited from the problem sheet).
