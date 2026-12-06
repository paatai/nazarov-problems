# Blind reconstruction: mini-observations O1, O2, O4, O5

- Role: blind reconstructor (`targets/ROLES.md`). **Level 1**: only the original hypotheses (catalogue entries and source TeX) and the
  one-line claimed conclusions given in the task message.
- Phase 1 sources read: `targets/ROLES.md`; `catalog/papers/P077.md` (P077-Q2), `P026.md` (P026-Q1), `P089.md` (P089-Q1),
  `W001.md` (W001-Q3); `data/src/P077/main.tex` (§1.1, §5.1); `data/src/P026/main.tex` (§3 comparison lemma, §6.2). P089 has no
  TeX, so I used the poster text `data/pdf/P089.txt` and, for the exact wording of the inequality, the published version
  `data/src/P107/main.tex` (§1.1, the theorem `mth`/inequality `maxin` and the remark after it).
- **Not opened before Phase 1 was written:** `targets/mini-observations/NOTE.md`, any other file in `targets/mini-observations/`, and
  `catalog/openness/*`.
- Numerics: throwaway scripts in `/tmp/blindcheck/` (outside the repository). They are evidence only and are not used in any proof.

---

## PHASE 1 (blind)

### O1 — P077-Q2: one-sided bump, Hilbert transform

**Source question** (P077 §5.1). Weights are non-negative functions (P077 §1.1, symmetric formulation), and
\(\|f\|_{L^\Phi(I)}=\inf\{\lambda>0:\ |I|^{-1}\int_I\Phi(f/\lambda)\le1\}\). The question: is there a reasonable Young function \(\Phi\) such
that \(\sup_I\langle w\rangle_I\|v\|_{L^\Phi(I)}<\infty\) implies that \(M_{v^{1/2}}TM_{w^{1/2}}\) is bounded on \(L^2\) for all bounded
Calderón–Zygmund operators \(T\)?

**Claim.** No. There are weights on \(\mathbb R\) with \(\sup_I\langle w\rangle_I\|v\|_{L^\infty(I)}<\infty\) for which
\(M_{v^{1/2}}HM_{w^{1/2}}\) is unbounded on \(L^2\).

**Example.** \(w=\mathbf 1_{[0,1]}\) and \(v=1/\mathcal Mw\), where \(\mathcal M\) is the uncentered Hardy–Littlewood maximal operator.
Explicitly \(\mathcal Mw=1\) on \([0,1]\), \(\mathcal Mw(x)=1/x\) for \(x\ge1\), and \(\mathcal Mw(x)=1/(1-x)\) for \(x\le0\), so
\[
v(x)=\max\{1,\;x,\;1-x\}.
\]
Proof of the formula for \(x>1\): let \(I=[a,b]\ni x\). If \(a\le0\), then \(\langle w\rangle_I\le1/(b-a)\le1/x\). If \(0<a\le1\), then
\(\langle w\rangle_I\le(1-a)/(x-a)\le1/x\), because \(a(x-1)\ge0\). If \(a>1\), the average is \(0\). Equality holds for \(I=[0,x]\). The case
\(x<0\) is symmetric.

*Step 1 (the \(L^\infty\) one-sided bump holds).* For \(x\in I\) we have \(\mathcal Mw(x)\ge\langle w\rangle_I\), so \(v(x)\le1/\langle w\rangle_I\)
whenever \(\langle w\rangle_I>0\). Hence \(\langle w\rangle_I\,\|v\|_{L^\infty(I)}\le1\) for every interval \(I\). When
\(\langle w\rangle_I=0\) the product is \(0\), because \(v\) is locally bounded.

*Step 2 (every Young function).* Let \(\Phi\) be any Young function and \(t_\Phi:=\sup\{t\ge 0:\Phi(t)\le1\}\in(0,\infty]\). With
\(\lambda=2\|f\|_{L^\infty(I)}/t_\Phi\) we get \(f/\lambda\le t_\Phi/2\), so \(\Phi(f/\lambda)\le1\) and
\(\|f\|_{L^\Phi(I)}\le2\|f\|_{L^\infty(I)}/t_\Phi\). Therefore \(\sup_I\langle w\rangle_I\|v\|_{L^\Phi(I)}\le2/t_\Phi<\infty\) for every
\(\Phi\), in particular for every \(\Phi\) with \(\int^\infty dt/\Phi(t)<\infty\).

*Step 3 (unboundedness).* For \(x\ge2\),
\(H\mathbf 1_{[0,1]}(x)=\frac1\pi\int_0^1\frac{dy}{x-y}=\frac1\pi\log\frac{x}{x-1}\ge\frac1{\pi x}\), using \(\log\frac1{1-s}\ge s\).
Take \(f=\mathbf 1_{[0,1]}\), so that \(w^{1/2}f=f\), and \(g_N=x^{-1/2}\mathbf 1_{[2,N]}\). The supports are separated, so no principal
value is involved, and \(v(x)=x\) on \([2,N]\):
\[
\big\langle M_{v^{1/2}}HM_{w^{1/2}}f,\;g_N\big\rangle=\frac1\pi\int_2^N\log\frac{x}{x-1}\,dx\ \ge\ \frac1\pi\log\frac N2,
\qquad \|f\|_2=1,\quad \|g_N\|_2=\big(\log\tfrac N2\big)^{1/2}.
\]
The normalized form is therefore at least \(\frac1\pi(\log\frac N2)^{1/2}\to\infty\). So the operator is unbounded even in the weakest
sense (the bilinear form on separated, compactly supported \(L^2\) functions). Directly,
\(v^{1/2}H(w^{1/2}f)\notin L^2\), because \(\int_2^\infty x(\pi x)^{-2}\,dx=\infty\). \(\square\)

**Status: claim O1 proved.** P077-Q2 has a negative answer for every Young function \(\Phi\), already for \(T=H\) on \(\mathbb R\).

Remarks.
- The joint \(A_2\) condition holds (\(\langle v\rangle_I\langle w\rangle_I\le1\)). What fails is the tail (Poisson) condition: the
  necessary condition \(\langle w\rangle_I\,\mathcal P(I,v)<\infty\), with \(\mathcal P(I,v)=\int\frac{|I|\,v(x)}{(|I|+\operatorname{dist}(x,I))^2}dx\),
  fails because \(v\) grows linearly. A bump on \(v\) alone gives no control of the tail of \(v\).
- Orientation. Pérez's theorem, quoted in P077 §5.1 as (bump_max1), says that \(\sup_I\langle v\rangle_I\|w\|_{L^\Phi(I)}<\infty\) with
  \(\int^\infty dt/\Phi<\infty\) implies that \(M_{v^{1/2}}\mathcal MM_{w^{1/2}}\) is bounded. Exchange the names of the weights: our
  pair gives a bounded \(M_{w^{1/2}}\mathcal MM_{v^{1/2}}\). But \(M_{w^{1/2}}HM_{v^{1/2}}=-(M_{v^{1/2}}HM_{w^{1/2}})^*\) is unbounded. So
  for \(H\) the one-sided bump fails in both orientations, while for \(\mathcal M\) it works in one of them. Also
  \(M_{v^{1/2}}\mathcal MM_{w^{1/2}}\) is unbounded, since \(\int v\,(\mathcal M\mathbf 1_{[0,1]})^2=\int\mathcal Mw=\infty\).
- Weights positive a.e. also work. Take \(w=\mathbf 1_{[0,1]}+(1+|x|)^{-3}\) and \(v=1/\mathcal Mw\). Then \(\mathcal Mw\le C/(1+|x|)\):
  on intervals of length \(\ge|x|/2\) the average is \(\le2\|w\|_1/|x|\), and shorter intervals lie in \(\{|y|\ge|x|/2\}\). So
  \(v\ge c(1+|x|)\). Steps 1–3 repeat verbatim, using \(H(w^{1/2}\mathbf 1_{[0,1]})(x)\ge1/(\pi x)\) for \(x\ge2\).

### O2 — P026-Q1: the "ideal" level-set bound \(|E|^c\)

**Hypotheses** (P026 §6.2). \(u\) is subharmonic on \(\mathbb C\), with Riesz measure \(\mu=(2\pi)^{-1}\Delta u\) compactly supported and
\(\mu(\mathbb C)\le1\). Also \(u\le0\) on \([0,1]\), \(E\subset[0,1]\), \(|E|>0\), and \(u\le-\delta\) on \(E\). The "ideal" bound is
\(|\{x\in[0,1]:u(x)\le-c\delta\}|\ge|E|^c\) for \(0<c<1\). Write \(m_u(t)=|\{x\in[0,1]:u(x)\le-t\}|\). The strongest test is
\(E=\{u\le-\delta\}\cap[0,1]\), and then the bound reads \(m_u(c\delta)\ge m_u(\delta)^c\). (The sets are unchanged under
\((u,\delta)\mapsto(\lambda u,\lambda\delta)\). Both examples below have \(\mu(\mathbb C)=1\) in the standard normalization, under which
\(\frac1n\log|P|\) has mass \(1\), as in the paper's polynomial setting.)

**(a) The claimed example.** Take \(u(z)=\tfrac12\log|4z(1-z)|=\tfrac12\log|z|+\tfrac12\log|1-z|+\log2\). Then
\(\mu=\tfrac12\delta_0+\tfrac12\delta_1\), and \(u\le0\) on \([0,1]\) because \(4x(1-x)\le1\). Now \(u(x)\le-t\) iff \(4x(1-x)\le e^{-2t}\),
so the sublevel set is \([0,x_-]\cup[x_+,1]\) with \(x_\pm=\frac12(1\pm\sqrt{1-e^{-2t}})\), and
\[
m(t)=1-\sqrt{1-e^{-2t}}=\frac{e^{-2t}}{1+\sqrt{1-e^{-2t}}}.
\]
Put \(s=e^{-2\delta}\) and \(a=\sqrt{1-s}\in(0,1)\). Then \(m(c\delta)<m(\delta)^c\iff(1+a)^c<1+\sqrt{1-(1-a^2)^c}\). This holds for
**every** \(a\in(0,1)\) and \(c\in(0,1)\), by three facts:
- \((1+a)^c\le1+ca\), by concavity of \(t\mapsto t^c\);
- \(ca<\sqrt c\,a\);
- \(1-(1-a^2)^c\ge ca^2\), by Bernoulli's inequality \((1-y)^c\le1-cy\).

So for this \(u\) the ideal bound fails for every \(\delta>0\) and every \(c\in(0,1)\). Moreover
\(m(c\delta)/m(\delta)^c=(1+a)^c/(1+\sqrt{1-s^c})\to2^{c-1}\) as \(\delta\to\infty\). Hence any bound of the form \(\kappa|E|^c\) needs
\(\kappa\le2^{c-1}<1\). **Status: claim O2 proved.**
Numerics: the ratio is \(<1\) on the whole grid \(c\in[0.01,0.99]\), \(\delta\in[10^{-4},316]\), and it tends to \(2^{c-1}\) (to 8 digits at
\(\delta=200\)).

**(b) Stronger, beyond the claim: no constant factor rescues the ideal bound.** For \(0<\alpha\le\tfrac12\) let
\[
u_\alpha(z)=\alpha\log|z|+(1-\alpha)\log|z-2|-\log2+H(\alpha),\qquad H(\alpha)=-\alpha\log\alpha-(1-\alpha)\log(1-\alpha).
\]
Here \(\mu=\alpha\delta_0+(1-\alpha)\delta_2\) has mass \(1\) and compact support. On \((0,1]\),
\(u_\alpha(x)=\alpha\log\frac{x}{2\alpha}+(1-\alpha)\log\frac{2-x}{2-2\alpha}\). Its derivative \(u_\alpha'=\frac\alpha x-\frac{1-\alpha}{2-x}\)
vanishes only at \(x^*=2\alpha\in(0,1]\), so \(u_\alpha\) increases on \((0,x^*]\) and decreases on \([x^*,1]\), with \(u_\alpha(x^*)=0\).
Hence \(u_\alpha\le0\) on \([0,1]\), and \(u_\alpha(1)=-\log2+H(\alpha)>-1\).

For \(t\ge1\) this gives \(\{u_\alpha\le-t\}\cap[0,1]=[0,x_t]\), where \(x_t\in(0,2\alpha)\) solves \(u_\alpha(x_t)=-t\), that is
\(x_t=2\alpha e^{-t/\alpha}\big(\frac{1-\alpha}{1-x_t/2}\big)^{(1-\alpha)/\alpha}\). Since \(1-\alpha<1-x_t/2<1\),
\[
2\alpha(1-\alpha)^{(1-\alpha)/\alpha}e^{-t/\alpha}\ \le\ x_t\ \le\ 2\alpha e^{-t/\alpha}.
\]
Fix \(c\in(0,1)\) and take \(\delta=1/c\), so that both levels \(c\delta=1\) and \(\delta\) are \(\ge1\). With \(E=[0,x_\delta]\):
\[
\frac{|\{u_\alpha\le-c\delta\}\cap[0,1]|}{|E|^c}=\frac{x_1}{x_\delta^{\,c}}\le\frac{2\alpha e^{-1/\alpha}}{\big(2\alpha(1-\alpha)^{(1-\alpha)/\alpha}e^{-1/(c\alpha)}\big)^c}
=(2\alpha)^{1-c}(1-\alpha)^{-c(1-\alpha)/\alpha}\le4^c(2\alpha)^{1-c}\xrightarrow[\alpha\to0]{}0 .
\]
The last step uses \((1-\alpha)^{(1-\alpha)/\alpha}\ge(1-\alpha)^{1/\alpha}\ge\frac14\) on \((0,\tfrac12]\), since
\(\alpha\mapsto\log(1-\alpha)/\alpha\) is decreasing.

So for every \(c\in(0,1)\) and every \(\kappa>0\) there is an admissible triple \((u,E,\delta)\) with
\(|\{u\le-c\delta\}\cap[0,1]|<\kappa|E|^c\). **A bound \(\kappa(c)|E|^c\) with \(\kappa(c)>0\) independent of \(u\) is false.** Only bounds
with an exponent loss can hold, like the authors' expected "asymptotic" \(|E|^{c+\epsilon}\), or bounds with a constant that depends on
\(|E|\). There is no conflict with \(|E|^{c+\epsilon}\): here \(|E|\le2\alpha e^{-1/(c\alpha)}\) is super-exponentially small in
\(1/\alpha\).

With \(\alpha=1/n\), \(u_\alpha\) is \(\frac1n\log\big(|P|/\|P\|_{[0,1]}\big)\) for \(P(x)=x(2-x)^{n-1}\). So the loss \(\gamma>0\) in the
comparison lemma of P026 §3 cannot be removed even at the price of a multiplicative constant.
Numerics (mpmath, 60 digits, \(c=\tfrac12\), \(\delta=2\)): the ratio is \(0.278\) for \(\alpha=0.1\), \(0.0860\) for \(\alpha=0.01\) and
\(0.0271\) for \(\alpha=0.001\). These match \((2\alpha(1-\alpha)^{(1-\alpha)/\alpha})^{1-c}\) to 6 digits; \(c=0.25\) and \(c=0.75\) behave
alike.

### O4 — P089-Q1: centered maximal function at the endpoint \(p=n/(n-2)\)

**Exact inequality from the source.** This is poster inequality (1), which is P107 inequality `maxin`, with homothety parameter
\(k=\lambda=0\) and \(K\) the Euclidean unit ball. It asks for \(A=A(p,n)>1\) such that
\[
\|M_0f\|_{L^p(\mathbb R^n)}\ \ge\ A\,\|f\|_{L^p(\mathbb R^n)}\qquad\text{for all }0\le f\in L^p(\mathbb R^n),\qquad
M_0f(x)=\sup_{r>0}\frac1{|B(x,r)|}\int_{B(x,r)}f .
\]
The source's Remark 1 shows failure for \(n\ge3\), \(p>n/(n-2)\), via the fixed point \(\min\{|x|^{2-n},1\}\). P107 adds that for
\(p\le n/(n-2)\) there are no nonzero fixed points, so \(\|M_0f\|_p>\|f\|_p\) for each \(f\ne0\). At the endpoint the question is
therefore whether the inequality holds uniformly.

**Claim.** For \(n\ge3\) and \(p=n/(n-2)\) no \(A>1\) exists, i.e. \(\inf_{f\ne0}\|M_0f\|_p/\|f\|_p=1\).

**Proof.** Let \(g(x)=\min\{|x|^{2-n},1\}\), \(R\ge2\), and \(f_R=(g-R^{2-n})_+\). Write \(\omega_n=|B_1|\) and \(\sigma_{n-1}=n\omega_n\).

1. \(g\) is superharmonic on \(\mathbb R^n\): it is the minimum of the superharmonic \(|x|^{2-n}\) (whose average over any ball
   \(B(x,r)\) is \(\le|x|^{2-n}\)) and the constant \(1\). So every centered ball average of \(g\) is \(\le g\) at the centre, i.e.
   \(M_0g\le g\). Since \(0\le f_R\le g\), we get \(M_0f_R\le g\). Since \(f_R\) is continuous, \(M_0f_R\ge f_R\). Also \(f_R\) is
   supported in \(\bar B(0,R)\), and \(\|f_R\|_1\le\int_{B_R}g\le\omega_n+\sigma_{n-1}R^2/2\le C_nR^2\).
2. Lower bound. On \(1\le|x|\le R/2\), \(f_R=|x|^{2-n}\big(1-(|x|/R)^{n-2}\big)\ge(1-2^{2-n})|x|^{2-n}\), and \((2-n)p=-n\). Hence
   \(\|f_R\|_p^p\ge(1-2^{2-n})^p\,\sigma_{n-1}\log(R/2)\).
3. Upper bound for \(\|M_0f_R\|_p^p-\|f_R\|_p^p\), region by region:
   - \(|x|<R\): \((M_0f_R)^p-f_R^p\le g^p-(g-R^{2-n})^p\). On \(|x|\le1\) this is \(\le pR^{2-n}\). On \(1\le|x|<R\), write
     \(|x|=Rs\). The integrand equals \(R^{-n}s^{-n}[1-(1-s^{n-2})^p]\), so the integral is
     \(\sigma_{n-1}\int_{1/R}^1s^{-1}[1-(1-s^{n-2})^p]\,ds\le\sigma_{n-1}\,p\int_0^1s^{n-3}ds=\sigma_{n-1}p/(n-2)\).
   - \(R\le|x|<2R\): \(M_0f_R\le|x|^{2-n}\), so the integral is \(\le\sigma_{n-1}\log2\).
   - \(|x|\ge2R\): a ball \(B(x,r)\) meets \(\operatorname{supp}f_R\) only if \(r\ge|x|-R\ge|x|/2\), so
     \(M_0f_R(x)\le\|f_R\|_1/(\omega_n(|x|/2)^n)\le C_n'R^2|x|^{-n}\). The integral is
     \(\le C_n'^{\,p}\sigma_{n-1}R^{2p}(2R)^{n-np}/(np-n)\), which does not depend on \(R\), because \(np-n=2p\) exactly when
     \(p=n/(n-2)\).

   Hence \(\|M_0f_R\|_p^p\le\|f_R\|_p^p+K_n\) with \(K_n\) independent of \(R\).
4. Therefore
   \(1\le\|M_0f_R\|_p/\|f_R\|_p\le\big(1+K_n/((1-2^{2-n})^p\sigma_{n-1}\log(R/2))\big)^{1/p}\to1\) as \(R\to\infty\), at rate
   \(O(1/\log R)\). \(\square\)

**Status: claim O4 proved.**
Numerics (\(n=3\), \(p=3\), radial ball averages computed through spherical means): \(\|M_0f_R\|_3^3-\|f_R\|_3^3\approx0.07\)–\(0.08\) for
\(R=10,\dots,10^5\), while \(\|f_R\|_3^3\approx4\pi(\log R-1.5)\). The ratio \(\|M_0f_R\|_3/\|f_R\|_3\) goes from \(1.0018\) at
\(R=10\) to \(1.00022\) at \(R=10^5\).
For \(p<n/(n-2)\) this family proves nothing: the main term and the error terms both scale like \(R^{\,n-(n-2)p}\). This is consistent with
the endpoint being special.

### O5 — W001-Q3: almost periodicity at the centre

**Literal question.** The \(f_k\) are analytic in \(\mathbb D\) and continuous on \(\bar{\mathbb D}\). For each \(z\in\mathbb T\) the
sequence \((f_k(z))\) is almost periodic. Must \((f_k(0))\) be almost periodic? I read "almost periodic" in the Bohr sense: for every
\(\varepsilon>0\) the set of \(\varepsilon\)-almost periods \(\{\tau:\sup_k|a_{k+\tau}-a_k|<\varepsilon\}\) is relatively dense. The index set
is not specified, and no bound uniform in \(k\) is assumed.

**(a) One-sided index \(k\ge0\).** Take \(f_k(z)=z^k\). For \(z\in\mathbb T\), \(|z^{k+\tau}-z^k|=|z^\tau-1|\), and
\(\{\tau\ge1:|z^\tau-1|<\varepsilon\}\) is relatively dense (Dirichlet/Kronecker), so \((z^k)\) is almost periodic. But
\(f_k(0)=\delta_{k0}\), and \(|a_\tau-a_0|=1\) for every \(\tau\ge1\). So there is no \(\varepsilon\)-almost period for \(\varepsilon\le1\), and
\((f_k(0))\) is not almost periodic.

**(b) Two-sided index \(k\in\mathbb Z\).** The construction:
- Arcs \(J_n=\{e^{i\theta}:\frac1{n+1}\le\theta\le\frac1n\}\), \(n\ge1\). Each \(z\in\mathbb T\) lies in at most two of them, and the
  point \(1\) lies in none.
- \(\varphi_n\in C^\infty(\mathbb T)\), real, with \(\varphi_n=-n\) off \(J_n\), \(\varphi_n\ge-n\), and \(\int_{\mathbb T}\varphi_n\,dm=0\).
  For example \(\varphi_n=-n+n\rho_n\), where \(\rho_n\ge0\) is smooth, supported in \(J_n\), with \(\int\rho_n\,dm=1\).
- \(h_n=\exp(\varphi_n+i\tilde\varphi_n)\), the outer function with \(\tilde\varphi_n(0)=0\). Since \(\varphi_n\in C^\infty\), \(h_n\) is
  analytic in \(\mathbb D\) and \(C^\infty\) on \(\bar{\mathbb D}\). On \(\mathbb T\), \(|h_n|=e^{\varphi_n}\), and \(h_n(0)=e^{\int\varphi_n dm}=1\).
- For every \(z\in\mathbb T\), \(h_n(z)\to0\): \(|h_n(z)|=e^{-n}\) for all but at most two \(n\).
- Define \(f_0\equiv0\) and \(f_k=h_{\nu(k)+1}\) for \(k\ne0\), where \(\nu\) is the 2-adic valuation. Each \(f_k\) lies in the disc
  algebra.

*The hypothesis holds.* Fix \(z\in\mathbb T\) and put \(\varepsilon_N(z)=\sup_{n>N}|h_n(z)|\to0\). Let \(S_N(k)=f_k(z)\) when \(k\ne0\) and
\(\nu(k)<N\), and \(S_N(k)=0\) otherwise. Then \(S_N\) is \(2^N\)-periodic, because "\(\nu(k)<N\)" and the value of \(\nu(k)\) in that case
depend only on \(k\bmod2^N\). Also \(\sup_k|f_k(z)-S_N(k)|\le\varepsilon_N(z)\). So \((f_k(z))_{k\in\mathbb Z}\) is limit-periodic, hence
Bohr almost periodic.

*The conclusion fails.* \(f_k(0)=1\) for \(k\ne0\) and \(f_0(0)=0\). For \(\tau\ne0\), the index \(k=-\tau\) gives
\(|f_0(0)-f_{-\tau}(0)|=1\), so there is no \(\varepsilon\)-almost period for \(\varepsilon\le1\). \(\square\)

Robustness: replace \(\int\varphi_n\,dm=0\) by \(\int\varphi_n\,dm=n\log4\). Then \(f_k(0)=4^{\nu(k)+1}\) for \(k\ne0\), whose averages over
\([-N,N]\) grow like \(N\). This sequence is not almost periodic in the Bohr, Stepanov, Weyl or Besicovitch sense, while every
\((f_k(z))\), \(z\in\mathbb T\), is still limit-periodic. In this construction necessarily \(\sup_k\|f_k\|_\infty=\infty\). The bounded
version is not addressed here.

**Status: claim O5 proved** (both index conventions).

### Phase 1 summary

| Item | Phase 1 result (blind, level 1) |
|---|---|
| O1 | Claim true, proved. \(w=\mathbf 1_{[0,1]}\), \(v=1/\mathcal Mw=\max\{1,x,1-x\}\); the tail of \(v\) breaks \(H\). |
| O2 | Claim true, proved. Moreover no constant \(\kappa(c)>0\) works (family \(u_\alpha\), ratio \(\le4^c(2\alpha)^{1-c}\)). |
| O4 | Claim true, proved, for inequality (1)/`maxin` with \(k=0\), balls: the truncated Green function \(f_R\) gives ratio \(1+O(1/\log R)\). |
| O5 | Claim true, proved. One-sided: \(z^k\). Two-sided: 2-adic limit-periodic family of outer functions. |

---

## PHASE 2 (comparison; written after Phase 1 above was complete)

Read only now: `targets/mini-observations/NOTE.md` (items O1, O2, O4, O5) and the openness blocks
`catalog/openness/A1_bellman.md` (P077-Q2, plus summary lines 20 and 26), `E1_uncertainty.md` (P026-Q1), `A2_weights.md`
(P089-Q1), `W001_unsolved_page.md` (W001-Q3). The Phase 1 text above was not edited after these files were opened.

### O1 — verdict: **VALID** (level 1)
- Written claim: \(w=\mathbf 1_{[0,1]}\), \(v=1+|x|\), condition \(\le3\), \(\int v|H(w^{1/2}\mathbf 1_{[0,1]})|^2=\infty\). This is my example up
  to replacing \(v=\max\{1,x,1-x\}=1/\mathcal Mw\) by the comparable \(1+|x|\). I checked the constant 3: if \(|I|\le1\) and \(I\) meets
  \([0,1]\), then \(I\subset[-1,2]\); if \(|I|>1\), then \(\langle w\rangle_I\le1/|I|\) and \(\sup_Iv\le|I|+2\). The divergence is the
  same computation as my Step 3. The reconstruction succeeded and agrees.
- Minor issues, none affecting the claim:
  1. "\(\|v\|_{L^\Phi(I)}\le\|v\|_{L^\infty(I)}\) for normalized \(\Phi\)" needs the normalization \(\Phi(1)\le1\). In general the
     constant is \(2/t_\Phi\) (my Step 2), which is still finite for every Young function.
  2. The openness block says the localized version "shows that the failure is not caused by tails" / "ruling out tails as the only
     cause". The localized pair (\(w=\mathbf 1_{[0,\delta]}\), \(v=(|x|+\delta)/\delta\) on \([-1,1]\)) is exactly the dilate, by
     \(\delta\), of the first example truncated to \([-1/\delta,1/\delta]\). Its \(\log(1/\delta)\) is the same Poisson-tail divergence
     at scale \(\delta\). It rules out growth at infinity, not the tail mechanism. Suggested wording: "not caused by the behaviour of
     \(v\) at infinity". I checked that the norm\(^2\) is \(\ge\pi^{-2}\log(1/(2\delta))\) and the condition is \(\le3\). The gluing
     remark is plausible: gaps \(G\gg1/\delta_{\min}\) keep the condition bounded, and the norm is at least the norm on each copy.
  3. The weak-type remark (P087 Thm 3.2) is outside the level-1 claim and was not checked. For the test function
     \(f=\mathbf 1_{[0,1]}\) the stated behaviour does hold: \(\lambda^2v\{|H(w^{1/2}f)|>\lambda\}\) stays bounded and tends to
     \(\pi^{-2}\) as \(\lambda\to0\).
- An addition that may be worth recording: for this pair, Pérez's theorem gives a bounded \(M_{w^{1/2}}\mathcal MM_{v^{1/2}}\), while
  \(M_{w^{1/2}}HM_{v^{1/2}}\) is unbounded (Phase 1, O1 remarks). So the example also separates \(\mathcal M\) from \(H\) under the same
  one-sided condition.

### O2 — verdict: **VALID for the claim as given (the literal ideal bound fails; a factor \(<1\) is necessary). INVALID for the NOTE's framing "fails by a constant factor / so only a bound \(\kappa(c)|E|^c\) can hold / (Minor: constants only)" and for the openness status "STILL OPEN for the corrected form \(\ge\kappa(c)|E|^c\)"**
- Agreement: the written example \(u=\frac12\log(4x(1-x))\), with limit \(2^{c-1}\), is the same as my Phase 1 (a). I also proved that
  for this \(u\) the ideal bound fails for every \(\delta>0\), not only asymptotically. The unequal-mass formula in the openness block
  (masses \(m\in(\frac12,1)\) at \(0\) and \(1-m\) at \(1\), limit \(e^{-H(m)(1-c)/m}\)) agrees with my local analysis: the ratio is
  \(K_0^{1-c}\) with \(K_0=e^{-H(m)/m}\).
- **Problem found.** The corrected form \(|\{u\le-c\delta\}\cap[0,1]|\ge\kappa(c)|E|^c\) with \(\kappa(c)>0\) is **false** (Phase 1, O2 (b)).
  The family \(u_\alpha=\alpha\log|z|+(1-\alpha)\log|z-2|-\log2+H(\alpha)\) has mass \(1\), \(\max_{[0,1]}u_\alpha=0\) at \(x=2\alpha\),
  and \(E=\{u_\alpha\le-1/c\}\cap[0,1]\). It gives ratio \(\le4^c(2\alpha)^{1-c}\to0\); numerically \(0.0271\) at \(c=\frac12\),
  \(\alpha=10^{-3}\). The checker's family keeps the second atom on \([0,1]\), which forces \(m>\frac12\) (otherwise the atom at \(1\)
  dominates) and gives \(\approx4^{c-1}\). Moving the second atom off the interval, to \(2\), removes its sublevel piece and lets the
  dominant mass \(\alpha\) go to \(0\). Then \(K_0=2\alpha(1-\alpha)^{(1-\alpha)/\alpha}\to0\). The block's own "suggested angle (search for
  configurations with ratio \(\to0\))" is thus answered, negatively for the corrected form.
- Required fixes:
  - NOTE O2: replace "fails by a constant factor … So only a bound \(\kappa(c)|E|^c\) can hold … (Minor: constants only)" by "fails by
    an unbounded factor; no bound \(\kappa(c)|E|^c\) with \(\kappa(c)>0\) holds".
  - E1 openness, P026-Q1: change "STILL OPEN for the corrected form" accordingly. What remains open is whether a bound with an exponent
    loss holds, such as the authors' asymptotic \(|E|^{c+\epsilon}\) for \(|E|\le\kappa(\epsilon,c)\), or a logarithmic loss. In the
    family \(u_\alpha\) the ratio is \(\asymp_c(\log(1/|E|))^{-(1-c)}\) at \(\delta=1/c\), so a bound of the form
    \(\kappa(c)|E|^c(\log(e/|E|))^{c-1}\) is not excluded by this family. This is a pointer, not a claim.
  - Consequence for P026 itself: with \(\alpha=1/n\) this is \(P(x)=x(2-x)^{n-1}\). So the comparison lemma's loss \(\gamma>0\) cannot be
    replaced by a multiplicative constant.

### O4 — verdict: **VALID** (level 1)
- The written argument uses the same truncated Newtonian potential \(f_R=(\min(|x|^{2-n},1)-R^{2-n})_+\). I checked its three pointwise
  bounds:
  - \(M_0f_R\le f_R+R^{2-n}\) on \(B_R\): this is \(M_0f_R\le g\);
  - \(M_0f_R\le R^{2-n}\) on \(B_{2R}\setminus B_R\);
  - \(M_0f_R\lesssim R^2|x|^{-n}\) off \(B_{2R}\).

  These give \(\int_{B_R}(M_0f_R-f_R)^p\le\omega_n\), \(\int_{B_{2R}\setminus B_R}\le2^n\omega_n\), and an \(R\)-independent outer part
  because \(np-n=2p\). So \(\|M_0f_R-f_R\|_p=O(1)\) and, by Minkowski, the ratio is \(1+O((\log R)^{-1/p})\). This is correct. My
  version gets the sharper \(1+O(1/\log R)\), which is not needed.
- The inequality the written argument addresses (\(\|M_0f\|_p\ge(1+\varepsilon)\|f\|_p\) for all \(0\le f\in L^p\), centered, balls) is
  exactly poster (1) / P107 `maxin` with \(k=0\), \(K=B_1\). The remark that Korry's theorem gives no fixed point at the endpoint, so the
  failure is only non-uniformity, matches P107 `main.tex` line 202. No issues.

### O5 — verdict: **VALID** (level 1)
- The written construction is the same as mine (Phase 1, O5 (b)): outer functions \(\varphi_m\) with \(|\varphi_m|=e^{-m}\) off disjoint
  arcs \(J_m\), \(\varphi_m(0)=1\), \(f_k=\varphi_{\nu_2(k)+1}\), \(f_0=0\). This gives limit-periodic boundary sequences and
  \(f_k(0)=1-\delta_{k0}\). The one-sided case \(z^k\) is also the same. The only difference is cosmetic: pairwise disjoint closed arcs
  (at most one hit) versus my arcs sharing endpoints (at most two). Both need, and have, infinitely many arcs accumulating at a point
  outside all of them.
- Optional strengthening: with \(\varphi_m(0)=4^m\), \(f_k(0)\) is not almost periodic in any of the Bohr, Stepanov, Weyl or Besicovitch
  senses. This guards against a reader who takes "almost periodic" in a mean sense, where \(1-\delta_{k0}\) would count as almost
  periodic.
- The bounded-version reduction in the openness block is outside this item and was not audited.

### Final verdicts (level 1)

| Item | Verdict | Note |
|---|---|---|
| O1 | **VALID** | Same example. Fix the "normalized \(\Phi\)" constant; reword "not caused by tails". |
| O2 | **VALID** (literal claim) / **INVALID** (the NOTE's "constants only" framing and the open status of the corrected form) | New: no \(\kappa(c)>0\) works; \(u_\alpha\) gives ratio \(\le4^c(2\alpha)^{1-c}\to0\). |
| O4 | **VALID** | Same truncated-potential argument; checked line by line. |
| O5 | **VALID** | Same 2-adic outer-function construction. |
