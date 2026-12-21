# Blind reconstruction A — target `reflectionless-codim-one` (problem N052)

Curated by Paata Ivanisvili.

Level: 1 (statements only). Inputs read: `blind_statements_A.md`, `targets/ROLES.md`, the N052 sheet
`problems/N052-*/problem.tex`, and published literature only. No other file of `targets/reflectionless-codim-one/` was read.

## Verdicts

| Claim | Verdict | Proviso |
|---|---|---|
| R1 (Theorem A) | VALID | $\Omega\neq\emptyset$ (part of the definition of a UR domain in HMT, Definition 3.1.7; for $\Omega=\emptyset$ one has $\mu=0$ and the conclusion fails trivially) |
| R2(a) | VALID | none (reduction to R1) |
| R2(b) | VALID | the two-sided corkscrew condition is understood at all scales $r<R$, with $R=\infty$ when $\partial\Omega$ is unbounded (the convention of HMT, Definition 3.1.8, and of the David–Jerison theorem); a version with corkscrews only at small scales is not covered by my reduction |
| R3 (Theorem C) | VALID | none; the proof is elementary (no singular-integral theory) |

All proofs are written for the definition of Jaye–Nazarov 2019 (JN19, §2.3), which is the weaker hypothesis; they apply
verbatim to the definition of Jaye–Nazarov 2013 (JN13, Definition 4.2). See §0.3.

## Log
- 2026-12-20 23:35 PST — file created. Preliminary plan:
  - R1: weak (distributional) two-phase argument. With F = renormalised Riesz transform of μ minus a constant, the
    reflectionless condition plus the Gauss–Green formula on Ω give div G = curl G = 0 for G = (1 − 2·1_Ω)F; G is then an
    entire harmonic vector field of logarithmic growth, hence constant, which forces ν constant and h constant.
  - R2: reduce to R1 (Lipschitz graphs and two-sided corkscrew domains with Ahlfors regular boundary are UR domains).
  - R3: for a radial measure the (smoothly truncated) Riesz field is radial; for s < d−1 the kernel has positive
    divergence (d−1−s)|x|^{−s−1}, so each sphere produces a strictly outward field; for s = d−1 Newton's shell theorem.
  - Preliminary verdicts (to be confirmed below): R1 VALID, R2 VALID, R3 VALID.
- 2026-12-20 23:49 PST — full write-up of §§0–3 and §§4–6 (proofs, citations, literature, folklore). Verdicts confirmed.
- 2026-12-20 23:57 PST — §7 (numerical evidence) and §8 (final verdicts) appended; sections renumbered.

---

## 0. Conventions and preliminary facts

### 0.1 Notation

- $d\ge 2$, $0<s<d$, $K_s(z)=z/|z|^{s+1}$, $K:=K_{d-1}$, $\omega:=\mathcal H^{d-1}(S^{d-1})$.
- "Measure" means positive Radon measure; $\mu$ has *$s$-growth* if $\mu(B(x,r))\le C_0r^s$ for all $x\in\mathbb R^d$, $r>0$.
- $\mathrm{Lip}_0$ is the space of compactly supported Lipschitz functions.
- Fix $\eta\in C^\infty([0,\infty))$, nondecreasing, $\eta=0$ on $[0,\tfrac12]$, $\eta=1$ on $[1,\infty)$, and set
  $$K_s^{(\varepsilon)}(z):=K_s(z)\,\eta(|z|/\varepsilon),\qquad 0<\varepsilon<1 .$$
  Then $K_s^{(\varepsilon)}\in C^\infty(\mathbb R^d)$ is odd, $O(d)$-equivariant ($K_s^{(\varepsilon)}(Oz)=OK_s^{(\varepsilon)}(z)$),
  equals $K_s$ on $\{|z|\ge\varepsilon\}$, and $|K_s^{(\varepsilon)}(z)|\le\min(|z|^{-s},(\varepsilon/2)^{-s})$.
- For $s=d-1$ write $K^{(\varepsilon)}=K^{(\varepsilon)}_{d-1}$. Since $\operatorname{div}K=0$ on $\mathbb R^d\setminus\{0\}$,
  $$\operatorname{div}K^{(\varepsilon)}(z)=K(z)\cdot\nabla[\eta(|z|/\varepsilon)]=\varepsilon^{-1}\eta'(|z|/\varepsilon)|z|^{1-d}=\omega\,\rho_\varepsilon(z),
  \qquad \rho(z):=\omega^{-1}\eta'(|z|)|z|^{1-d},\ \ \rho_\varepsilon(z):=\varepsilon^{-d}\rho(z/\varepsilon). \tag{0.1}$$
  The function $\rho$ is radial, nonnegative, bounded, supported in $\{\tfrac12\le|z|\le1\}$, and
  $\int\rho=\omega^{-1}\int_0^\infty\eta'(r)r^{1-d}\,\omega r^{d-1}\,dr=1$. Moreover $K^{(\varepsilon)}=\nabla[g_\varepsilon(|z|)]$ with
  $g_\varepsilon'(r)=r^{1-d}\eta(r/\varepsilon)$, so $\partial_iK^{(\varepsilon)}_j=\partial_jK^{(\varepsilon)}_i$ for all $i,j$. $\quad(0.2)$

### 0.2 Lemma 0 (smoothed form of the pairing)

Let $\mu$ have $s$-growth. Write $\langle T(f\mu),\psi\rangle_\mu$ for the JN19 pairing, as in the brief.

1. $\mu$ has no atoms; $\sup_x\int_{B(x,1)}|x-y|^{1-s}\,d\mu(y)<\infty$, hence
   $\iint_{S\times S}|x-y|^{1-s}\,d\mu\,d\mu<\infty$ for every compact $S$; and $\int_{|x|\ge1}|x|^{-s-1}\,d\mu(x)<\infty$.
   (So $\mu$ is "diffuse" and has "restricted growth at infinity" in the sense of JN19, §2.3.)
2. For $f,\psi\in\mathrm{Lip}_0$,
   $$\tfrac12\iint K_s(x-y)\,[f(y)\psi(x)-\psi(y)f(x)]\,d\mu(x)\,d\mu(y)=\lim_{\varepsilon\to0}\iint K_s^{(\varepsilon)}(x-y)f(y)\psi(x)\,d\mu(y)\,d\mu(x).$$
   The same holds with $K_s^{(\varepsilon)}$ replaced by any odd kernel $L_\varepsilon$ with $|L_\varepsilon(z)|\le A\min(|z|^{-s},\varepsilon^{-s})$
   and $L_\varepsilon=K_s$ on $\{|z|\ge\varepsilon\}$ (for instance the JN13 kernel $z/\max(\varepsilon,|z|)^{s+1}$).
3. For $f\in\mathrm{Lip}_0$ with $\int f\,d\mu=0$,
   $$\langle T(f\mu),1\rangle_\mu=-\lim_{\varepsilon\to0}\int f\,\widetilde F_\varepsilon\,d\mu,\qquad
   \widetilde F_\varepsilon(y):=\int\big[K_s^{(\varepsilon)}(y-x)-K_s(-x)\mathbf 1_{\{|x|>1\}}\big]\,d\mu(x),$$
   where the integral defining $\widetilde F_\varepsilon(y)$ converges absolutely for every $y$. In particular, $\mu$ is
   reflectionless if and only if $\lim_{\varepsilon\to0}\int f\widetilde F_\varepsilon\,d\mu=0$ for all such $f$.

*Proof.* (1) On $\{2^{-k-1}\le|x-y|<2^{-k}\}$ one has $|x-y|^{1-s}\le2^{|s-1|}2^{k(s-1)}$, so
$\int_{B(x,1)}|x-y|^{1-s}d\mu(y)\le2^{|s-1|}\sum_{k\ge0}2^{k(s-1)}\mu(B(x,2^{-k}))\le2^{|s-1|}C_0\sum_k2^{-k}$, and
$\int_{|x|\ge1}|x|^{-s-1}d\mu\le\sum_{k\ge0}2^{-k(s+1)}\mu(B(0,2^{k+1}))\le C_0 2^s\sum_k2^{-k}$.

(2) Both integrals on the right converge absolutely (bounded kernel, compact supports). Exchanging $x$ and $y$ and using
oddness, the right-hand integral equals $\tfrac12\iint K_s^{(\varepsilon)}(x-y)H(x,y)\,d\mu\,d\mu$ with
$H(x,y)=f(y)\psi(x)-\psi(y)f(x)$. $H$ vanishes off $S\times S$, $S=\operatorname{supp}f\cup\operatorname{supp}\psi$, and
$|H(x,y)|\le(\|f\|_\infty\|\psi\|_{\rm Lip}+\|\psi\|_\infty\|f\|_{\rm Lip})|x-y|$. So the integrand is dominated by
$C|x-y|^{1-s}\mathbf 1_{S\times S}$, which is integrable by (1). It converges to $K_s(x-y)H(x,y)$ off the diagonal, which is
$\mu\otimes\mu$-null. Dominated convergence gives the claim; the argument only used the two properties of $L_\varepsilon$ listed.

(3) Choose $R\ge1$ with $\operatorname{supp}f\subset B(0,R)$ and a cutoff $\psi\in\mathrm{Lip}_0$, $\psi=1$ on $B(0,2R)$. Put
$T^{(\varepsilon)}(f\mu)(x)=\int K_s^{(\varepsilon)}(x-y)f(y)\,d\mu(y)$; for $|x|\ge2R$ this equals $T(f\mu)(x)$. By (2) and the
definition, $\langle T(f\mu),1\rangle_\mu=\lim_\varepsilon\int T^{(\varepsilon)}(f\mu)\,d\mu$. This integral converges absolutely:
$|T^{(\varepsilon)}(f\mu)|\le(\varepsilon/2)^{-s}\|f\|_{L^1(\mu)}$ everywhere, and for $|x|\ge2R$, by $\int f\,d\mu=0$,
$T^{(\varepsilon)}(f\mu)(x)=\int[K_s(x-y)-K_s(x)]f(y)\,d\mu(y)=O(R|x|^{-s-1})$. The same bounds show that
$(x,y)\mapsto[K_s^{(\varepsilon)}(x-y)-K_s(x)\mathbf 1_{\{|x|>1\}}]f(y)$ is $\mu\otimes\mu$-integrable. Since $\int f\,d\mu=0$, Fubini
and oddness give $\int T^{(\varepsilon)}(f\mu)\,d\mu=\int f(y)\int[K_s^{(\varepsilon)}(x-y)-K_s(x)\mathbf 1_{\{|x|>1\}}]\,d\mu(x)\,d\mu(y)
=-\int f\widetilde F_\varepsilon\,d\mu$. The absolute convergence of $\widetilde F_\varepsilon(y)$ follows from boundedness of the
integrand on $\{|x|\le2|y|+2\}$ and $|K_s(y-x)-K_s(-x)|\le C|y||x|^{-s-1}$ on $\{|x|>2|y|+2\}$, together with (1). $\square$

### 0.3 The two definitions

- **JN19** (§2.3; the brief's definition): $\langle T(f\mu),1\rangle_\mu=0$ for all $f\in\mathrm{Lip}_0$ with $\int f\,d\mu=0$, for
  diffuse $\mu$ with restricted growth at infinity (both implied by $s$-growth, Lemma 0(1)).
- **JN13**: $K_\delta(x)=x/\max(\delta,|x|)^{s+1}$ (JN13 writes $\Omega(x)$ for the numerator); $\mu$ is *$\Lambda$-nice* if
  $\mu(B(x,r))\le\Lambda r^s$; Definition 3.3: "A measure µ is called Λ-good (for the CZO T) if it is Λ-nice, and
  $\|T_{\mu,\delta}\|_{L^2(\mu)\to L^2(\mu)}\le\Lambda$ for every δ > 0"; Definition 4.2: "A Λ-good measure µ is said to be
  reflectionless (for a CZO T) if $\langle T_\mu(1),\psi\rangle_\mu=0$, for all $\psi\in \mathrm{Lip}_0(\mathbb R^d)$ with
  $\int\psi\,d\mu=0$", where by (4.1), for a ball $B\supset\operatorname{supp}\psi$, $z\in B$, and $\varphi\in L^2(\mu)$ with
  $\varphi\equiv1$ on $2B$, $0\le\varphi\le1$:
  $\langle T_\mu(1),\psi\rangle_\mu=\langle T_\mu(\varphi),\psi\rangle_\mu+\big\langle\int(1-\varphi(y))[K(\cdot-y)-K(z-y)]\,d\mu(y),\psi\big\rangle_\mu$.

**Lemma 0.3.** If $\mu$ is $\Lambda$-good and $\psi\in\mathrm{Lip}_0$, $\int\psi\,d\mu=0$, then
$\langle T_\mu(1),\psi\rangle_\mu^{\rm JN13}=-\langle T(\psi\mu),1\rangle_\mu^{\rm JN19}$.

*Proof.* Take $\varphi\in\mathrm{Lip}_0$ (allowed in (4.1)). By JN13, $\langle T_\mu(\varphi),\psi\rangle_\mu=\lim_\delta\iint K_\delta(x-y)\varphi(y)\psi(x)\,d\mu\,d\mu$,
which by Lemma 0(2) (with $L_\delta=K_\delta$) equals $\tfrac12\iint K(x-y)[\varphi(y)\psi(x)-\psi(y)\varphi(x)]\,d\mu\,d\mu=-\langle T(\psi\mu),\varphi\rangle_\mu$
(antisymmetry). In the second term of (4.1), Fubini (justified by the decay bound in Lemma 0(3), or JN13 Lemma 4.1) and
$\int\psi\,d\mu=0$ give $\int(1-\varphi(y))\int K(x-y)\psi(x)\,d\mu(x)\,d\mu(y)=-\int T(\psi\mu)(1-\varphi)\,d\mu$. Adding, and using $\varphi$ as the
JN19 cutoff ($\varphi=1$ on $2B$, a neighbourhood of $\operatorname{supp}\psi$), gives the claim. $\square$

Consequences. (i) JN13-reflectionless implies JN19-reflectionless; so every statement of the form "JN19-reflectionless
$\Rightarrow$ conclusion" implies its JN13 version. All proofs below assume only JN19. (ii) For $\mu=h\sigma$ as in R1 the
measure is automatically $\Lambda$-good (Remark 1.5 below), so for R1 and R2 the two definitions are equivalent.

---

## 1. R1 (Theorem A): VALID

**Statement.** $d\ge2$, $\Omega$ a (nonempty) UR domain, $\Gamma=\partial\Omega$, $\sigma=\mathcal H^{d-1}|_\Gamma$, $\mu=h\sigma$ with $h$
Borel, $0<h\le C$ $\sigma$-a.e. If $\mu$ is reflectionless for the $(d-1)$-Riesz transform, then $\Omega$ is an open half-space,
$\Gamma$ is a hyperplane, and $h$ is $\sigma$-a.e. constant.

### 1.1 External results used (exact statements and hypothesis checks)

Reference [HMT]: S. Hofmann, M. Mitrea, M. Taylor, *Singular integrals and elliptic boundary problems on regular
Semmes–Kenig–Toro domains*, IMRN 2010, no. 14, 2567–2865 (numbering of the published version / arXiv text).
Here $m=n+1=d$.

- **[HMT, (2.1.1) and Proposition 2.1.1].** For a closed Ahlfors regular $\Sigma$ with $\sigma=\mathcal H^n\lfloor\Sigma$, "the
  associated Hardy-Littlewood maximal operator $Mf(X):=\sup_{r>0}$ ⨍$_{Y\in\Sigma:|X-Y|<r}|f(Y)|\,d\sigma(Y)$ (2.1.3) is bounded on
  $L^p(\Sigma,d\sigma)$ for each $p\in(1,\infty)$." Hypothesis: $\Gamma$ is Ahlfors regular (part of the UR-domain hypothesis).
- **[HMT, Definition 3.1.7].** "A nonempty, proper open subset Ω of $\mathbb R^{n+1}$ is called a UR domain provided ∂Ω is
  uniformly rectifiable and also $\mathcal H^n(\partial\Omega\setminus\partial_*\Omega)=0$. (3.1.22)" This coincides with the brief's
  definition (with $\Omega\ne\emptyset$, which the brief leaves implicit).
- **[HMT, (3.2.1)–(3.2.4) and Proposition 3.2.1]** (credited there to David, "Proposition 4 bis of [28]"). For
  $k\in C^N(\mathbb R^{n+1}\setminus\{0\})$ with $k(-X)=-k(X)$ and $k(\lambda X)=\lambda^{-n}k(X)$ for all $\lambda>0$ (3.2.1), set
  $T_\varepsilon f(X)=\int_{Y\in\partial\Omega,\,|X-Y|>\varepsilon}k(X-Y)f(Y)\,d\sigma(Y)$ and $T_*f=\sup_{\varepsilon>0}|T_\varepsilon f|$.
  "Assume $\Omega\subset\mathbb R^{n+1}$ is a UR domain. Take $p\in(1,\infty)$. There exist $N\in\mathbb Z_+$ and $C\in(0,\infty)$,
  each depending only on p along with the Ahlfors regularity and UR constants of ∂Ω, with the following property. If k
  satisfies (3.2.1), then $\|T_*f\|_{L^p(\partial\Omega,d\sigma)}\le C\|k|_{S^n}\|_{C^N}\|f\|_{L^p(\partial\Omega,d\sigma)}$ (3.2.5) for each
  $f\in L^p(\partial\Omega,d\sigma)$." Hypothesis check: $\Omega$ is a UR domain; I use $p=2$ and $k=K_j$, $K_j(x)=x_j/|x|^d$,
  which is $C^\infty$ off $0$, odd, and homogeneous of degree $-(d-1)=-n$.
- **Sets of locally finite perimeter [HMT, §2.2], with the textbook sources cited there ([36] = Evans–Gariepy).**
  - (2.2.17): "Ω has locally finite perimeter ⇐⇒ $\mathcal H^{m-1}(\partial_*\Omega\cap K)<\infty$, ∀ K ⊂ $\mathbb R^m$ compact. Cf. [36],
    p. 222." (Federer's criterion; Evans–Gariepy 1992, p. 222.)
  - (2.2.5)–(2.2.8): if Ω has locally finite perimeter, $\sigma_\Omega=\mathcal H^{m-1}\lfloor\partial^*\Omega$ and the Gauss–Green
    formula $\int_\Omega\operatorname{div}v\,dx=\int_{\partial^*\Omega}\langle\nu,v\rangle\,d\mathcal H^{m-1}$ holds for
    $v\in C_0^\infty(\mathbb R^m,\mathbb R^m)$, with $\nu$ the measure-theoretic outer unit normal ($\partial^*\Omega$ = reduced
    boundary; De Giorgi's structure theorem: Evans–Gariepy 1992, Ch. 5; Maggi, Ch. 15).
  - (2.2.15): "$\mathcal H^{m-1}(\partial_*\Omega\setminus\partial^*\Omega)=0$ (cf. [36], p. 208)" (Federer's theorem; Maggi,
    Ch. 16).
  - (2.2.10)–(2.2.11) (cf. [36], p. 203): for $x\in\partial^*\Omega$, with $H^\pm(x)=\{y:\pm\langle\nu(x),y-x\rangle\ge0\}$,
    $\Omega^+=\Omega$, $\Omega^-=\mathbb R^m\setminus\Omega$: $\lim_{r\to0}r^{-m}\mathcal L^m(B_r(x)\cap\Omega^\pm\cap H^\pm(x))=0$.
- Weyl's lemma and the interior derivative estimate for harmonic functions (Evans, *PDE*, §2.2.3, Theorem 7:
  $|D^\alpha u(x_0)|\le C_kr^{-d-k}\|u\|_{L^1(B(x_0,r))}$ for $|\alpha|=k$).

Not used: a.e. existence of principal values on UR sets ([HMT, Proposition 3.3.2]), jump relations, or any transpose
identity for principal-value operators. The weak-compactness device of Step 3 below replaces all of them; the only
singular-integral input is the maximal bound (3.2.5).

### 1.2 Proof

**Step 0 (geometry of $\Omega$).** $\Gamma\ne\emptyset$ because $\emptyset\ne\Omega\ne\mathbb R^d$ and $\mathbb R^d$ is connected;
lower Ahlfors regularity then gives $\sigma(\Gamma)>0$, so $\mu\ne0$. Upper Ahlfors regularity gives
$\mathcal H^{d-1}(\Gamma\cap B(0,R))\le CR^{d-1}$ for $R\ge1$ and $\mu(B(x,r))\le C'r^{d-1}$ for all $x$, $r$ (if $B(x,r)$ meets $\Gamma$
at $x'$, then $B(x,r)\subset B(x',2r)$). In particular $\mu$ has $(d-1)$-growth, so Lemma 0 applies with $s=d-1$, and
$|\Gamma|=0$ (Lebesgue). Since $\partial_*\Omega\subset\Gamma$, (2.2.17) shows that $\Omega$ has locally finite perimeter. By
(2.2.15) and the hypothesis $\mathcal H^{d-1}(\Gamma\setminus\partial_*\Omega)=0$, $\mathcal H^{d-1}(\Gamma\setminus\partial^*\Omega)=0$, i.e.
$\sigma=\mathcal H^{d-1}\lfloor\partial^*\Omega$, and (2.2.8) becomes
$$\int_\Omega\operatorname{div}v\,dx=\int_\Gamma\langle\nu,v\rangle\,d\sigma\qquad(v\in C_c^\infty(\mathbb R^d;\mathbb R^d)). \tag{GG}$$
Equivalently, $\nabla\mathbf 1_\Omega=-\nu\sigma$ in $\mathcal D'$. Moreover, for every $y\in\partial^*\Omega$ (hence for $\sigma$-a.e.
$y\in\Gamma$) and the radial bump $\rho$ of (0.1),
$$(\rho_\varepsilon*\mathbf 1_\Omega)(y)\to\tfrac12\qquad(\varepsilon\to0). \tag{1.1}$$
Indeed $\int\rho_\varepsilon(y-z)\mathbf 1_{H^-(y)}(z)\,dz=\tfrac12$ by radial symmetry, and the difference is at most
$\|\rho\|_\infty\varepsilon^{-d}\big(|B_\varepsilon(y)\cap\Omega\cap H^+(y)|+|B_\varepsilon(y)\setminus\Omega\cap H^-(y)|\big)\to0$ by (2.2.11).

**Step 1 (the smoothed field).** With $K^{(\varepsilon)}$ from §0.1 let
$$\widetilde F_\varepsilon(y)=\int\big[K^{(\varepsilon)}(y-x)-K(-x)\mathbf 1_{\{|x|>1\}}\big]\,d\mu(x),\qquad
\widetilde F(y)=\int\big[K(y-x)-K(-x)\mathbf 1_{\{|x|>1\}}\big]\,d\mu(x).$$
$\widetilde F_\varepsilon\in C^\infty$ (all derivatives of $K^{(\varepsilon)}$ are bounded, and $|\partial^\alpha K(y-x)|\le C|x|^{-d}$ for
$|\alpha|\ge1$ and $|x|$ large, which is $\mu$-integrable at infinity by Lemma 0(1)), and by (0.1)–(0.2)
$$\operatorname{div}\widetilde F_\varepsilon=\omega\,(\rho_\varepsilon*\mu),\qquad\partial_i\widetilde F_{\varepsilon,j}=\partial_j\widetilde F_{\varepsilon,i}. \tag{1.2}$$
$\widetilde F$ is defined Lebesgue-a.e. and $\widetilde F_\varepsilon\to\widetilde F$ in $L^1_{\rm loc}(\mathbb R^d)$: indeed
$|\widetilde F_\varepsilon(y)-\widetilde F(y)|\le\int_{|x-y|<\varepsilon}|y-x|^{1-d}\,d\mu(x)$, and
$\int_{B_R}\int_{|x-y|<\varepsilon}|y-x|^{1-d}\,d\mu(x)\,dy\le\omega\varepsilon\,\mu(B_{R+1})$. Finally, for $R\ge2$,
$$\int_{B_R}|\widetilde F|\,dy\le CR^d\log R. \tag{1.3}$$
For $|y|<R$: $|\widetilde F(y)|\le\int_{|x|<2R}|y-x|^{1-d}d\mu+\int_{1<|x|<2R}|x|^{1-d}d\mu+CR\int_{|x|\ge2R}|x|^{-d}d\mu$. The last
two terms are $O(\log R)$ and $O(1)$ by dyadic summation with $(d-1)$-growth. The first has
$\int_{B_R}dy\le\mu(B_{2R})\sup_x\int_{B_R}|y-x|^{1-d}dy\le CR^{d-1}\cdot\omega R$.

**Step 2 (uniform local $L^2(\sigma)$ bound).** For every $R\ge1$, $\sup_{0<\varepsilon<1}\|\widetilde F_\varepsilon\|_{L^2(\sigma\lfloor B(0,R))}<\infty$.
For $y\in\Gamma\cap B(0,R)$ split
$\widetilde F_\varepsilon(y)=\int K^{(\varepsilon)}(y-x)g(x)\,d\sigma(x)-v_R+w_R(y)$ with $g=h\mathbf 1_{B(0,4R)}\in L^2(\sigma)$,
$v_R=\int_{1<|x|<4R}K(-x)\,d\mu$ (a constant vector), and $w_R(y)=\int_{|x|\ge4R}[K(y-x)-K(-x)]\,d\mu$ with
$|w_R|\le CR\int_{|x|\ge4R}|x|^{-d}d\mu\le C'$ (here $K^{(\varepsilon)}=K$ because $|y-x|\ge3R>\varepsilon$). Since
$K^{(\varepsilon)}=K$ on $\{|z|\ge\varepsilon\}$ and $|K^{(\varepsilon)}|\le(\varepsilon/2)^{1-d}$,
$$\Big|\int K^{(\varepsilon)}(y-x)g(x)\,d\sigma(x)-T_\varepsilon g(y)\Big|\le(\varepsilon/2)^{1-d}\int_{\overline B(y,\varepsilon)}|g|\,d\sigma\le C\,Mg(y),$$
using $\sigma(B(y,2\varepsilon))\le C(2\varepsilon)^{d-1}$. Hence $|\widetilde F_\varepsilon|\le T_*g+CMg+|v_R|+C'$ on $\Gamma\cap B(0,R)$
(componentwise, with $k=K_j$), and (3.2.5) with $p=2$ together with Proposition 2.1.1 gives the bound.

**Step 3 (the weak limit is constant; the only use of $h>0$).** By Step 2, weak sequential compactness in the Hilbert
spaces $L^2(\sigma\lfloor B(0,m);\mathbb R^d)$, and a diagonal argument, there are $\varepsilon_k\downarrow0$ and
$\Lambda\in L^2_{\rm loc}(\sigma;\mathbb R^d)$ with $\widetilde F_{\varepsilon_k}|_\Gamma\rightharpoonup\Lambda$ weakly in
$L^2(\sigma\lfloor B(0,m))$ for every $m$. Fix $g_0\in\mathrm{Lip}_0$ with $\int g_0\,d\mu=1$ (possible since $\mu\ne0$) and set
$c':=\int g_0h\Lambda\,d\sigma$. For $g\in\mathrm{Lip}_0$ with $\int g\,d\mu=0$, weak convergence, Lemma 0(3), and the
reflectionless hypothesis give
$$\int gh\Lambda\,d\sigma=\lim_k\int g\widetilde F_{\varepsilon_k}\,d\mu=-\langle T(g\mu),1\rangle_\mu=0.$$
Applying this to $g-(\int g\,d\mu)g_0$ gives $\int gh(\Lambda-c')\,d\sigma=0$ for every $g\in\mathrm{Lip}_0$. Thus the locally finite
vector measure $h(\Lambda-c')\sigma$ annihilates $C_c^\infty$, hence vanishes: $h(\Lambda-c')=0$ $\sigma$-a.e. As $h>0$
$\sigma$-a.e., $\Lambda=c'$ $\sigma$-a.e.

**Step 4 (identities on $\Omega$ and on $\mathbb R^d$).** Let $\varphi\in C_c^\infty(\mathbb R^d)$, $\operatorname{supp}\varphi\subset B(0,m)$.
Apply (GG) to $v=\varphi\widetilde F_\varepsilon$ and to $v=\varphi(\widetilde F_{\varepsilon,j}e_i-\widetilde F_{\varepsilon,i}e_j)$, using (1.2):
$$\int_\Omega\nabla\varphi\cdot\widetilde F_\varepsilon\,dx+\omega\int_\Omega\varphi\,(\rho_\varepsilon*\mu)\,dx=\int_\Gamma\varphi\,\nu\cdot\widetilde F_\varepsilon\,d\sigma,\qquad
\int_\Omega(\partial_i\varphi\,\widetilde F_{\varepsilon,j}-\partial_j\varphi\,\widetilde F_{\varepsilon,i})\,dx=\int_\Gamma\varphi(\nu_i\widetilde F_{\varepsilon,j}-\nu_j\widetilde F_{\varepsilon,i})\,d\sigma,$$
and on all of $\mathbb R^d$: $\int\nabla\varphi\cdot\widetilde F_\varepsilon=-\omega\int\varphi\,(\rho_\varepsilon*\mu)$,
$\int(\partial_i\varphi\widetilde F_{\varepsilon,j}-\partial_j\varphi\widetilde F_{\varepsilon,i})=0$. Let $\varepsilon=\varepsilon_k\to0$:
- volume terms converge by $L^1_{\rm loc}$ convergence;
- $\omega\int_\Omega\varphi(\rho_\varepsilon*\mu)\,dx=\omega\int(\rho_\varepsilon*(\varphi\mathbf 1_\Omega))\,d\mu\to\frac\omega2\int\varphi\,d\mu$, by (1.1),
  $|\rho_\varepsilon*(\varphi\mathbf 1_\Omega)-\varphi\,(\rho_\varepsilon*\mathbf 1_\Omega)|\le\varepsilon\|\nabla\varphi\|_\infty$, and dominated
  convergence ($\mu$-a.e. point of $\Gamma$ lies in $\partial^*\Omega$); similarly $\omega\int\varphi(\rho_\varepsilon*\mu)\to\omega\int\varphi\,d\mu$;
- boundary terms converge by Step 3 ($\varphi\nu_j\in L^2(\sigma\lfloor B(0,m))$) to $\int_\Gamma\varphi\,\nu\cdot c'\,d\sigma=\int_\Omega\nabla\varphi\cdot c'\,dx$
  and to $\int_\Gamma\varphi(\nu_ic'_j-\nu_jc'_i)\,d\sigma=\int_\Omega(\partial_i\varphi c'_j-\partial_j\varphi c'_i)\,dx$ (by (GG) with constant fields).

With $F:=\widetilde F-c'\in L^1_{\rm loc}(\mathbb R^d;\mathbb R^d)$ this gives, for all $\varphi\in C_c^\infty$ and all $i,j$,
$$\int_\Omega\nabla\varphi\cdot F=-\tfrac\omega2\int\varphi\,d\mu,\quad\int_\Omega(\partial_i\varphi F_j-\partial_j\varphi F_i)=0,\quad
\int_{\mathbb R^d}\nabla\varphi\cdot F=-\omega\int\varphi\,d\mu,\quad\int_{\mathbb R^d}(\partial_i\varphi F_j-\partial_j\varphi F_i)=0. \tag{1.4}$$

**Step 5 (two-phase gluing and Liouville).** Put $G:=(1-2\mathbf 1_\Omega)F$. Subtracting twice the $\Omega$-identities from the
whole-space ones in (1.4): $\int\nabla\varphi\cdot G=0$ and $\int(\partial_i\varphi G_j-\partial_j\varphi G_i)=0$, i.e. $\operatorname{div}G=0$
and $\operatorname{curl}G=0$ in $\mathcal D'$. Hence $\Delta G_j=\sum_i\partial_i(\partial_iG_j-\partial_jG_i)+\partial_j\operatorname{div}G=0$ in
$\mathcal D'$, and by Weyl's lemma $G$ is (a.e. equal to) a harmonic vector field. By (1.3), $\int_{B_R}|G|\le CR^d\log R$, so
the interior estimate gives $|\nabla G(x_0)|\le Cr^{-d-1}\int_{B(0,r+|x_0|)}|G|\to0$ as $r\to\infty$. Thus $G\equiv a$ for a
constant $a\in\mathbb R^d$, and $F=(1-2\mathbf 1_\Omega)a$ a.e. (recall $|\Gamma|=0$).

**Step 6 (conclusion).** Insert $F=a-2a\mathbf 1_\Omega$ into the whole-space identities of (1.4) and use (GG):
$-2\int_\Gamma\varphi\,(a\cdot\nu)\,d\sigma=-\omega\int_\Gamma\varphi h\,d\sigma$ and
$-2\int_\Gamma\varphi(\nu_ia_j-\nu_ja_i)\,d\sigma=0$ for all $\varphi$. Hence, $\sigma$-a.e.,
$$2\,a\cdot\nu=\omega h,\qquad \nu_ia_j=\nu_ja_i\ \ (1\le i,j\le d). \tag{1.5}$$
Since $h>0$ $\sigma$-a.e. and $\sigma\ne0$, $a\ne0$; the second relation and $|\nu|=1$ give $\nu=\pm a/|a|$, and the first selects
$\nu=e:=a/|a|$ and $h=2|a|/\omega$ $\sigma$-a.e. So $h$ is a.e. constant and $\nabla\mathbf 1_\Omega=-e\sigma$.

*Constant normal implies half-space.* Let $u_\delta=\mathbf 1_\Omega*\rho_\delta$. Then $\nabla u_\delta=-e\,(\sigma*\rho_\delta)$ is
parallel to $e$ with $e\cdot\nabla u_\delta\le0$, so $u_\delta(x)=g_\delta(x\cdot e)$ with $g_\delta$ smooth and nonincreasing. As
$\delta\to0$, $u_\delta\to\mathbf 1_\Omega$ in $L^1_{\rm loc}$; hence $(g_\delta)$ is Cauchy in $L^1_{\rm loc}(\mathbb R)$, with a limit $g$, and $\mathbf 1_\Omega(x)=g(x\cdot e)$ a.e., where $g$ is an a.e. limit of
nonincreasing functions with values in $\{0,1\}$ a.e. Hence $g=\mathbf 1_{(-\infty,t)}$ a.e. for some $t\in[-\infty,\infty]$, and
$t\notin\{\pm\infty\}$ since $\nabla\mathbf 1_\Omega=-e\sigma\ne0$. So $|\Omega\,\triangle\,H|=0$ with $H=\{x\cdot e<t\}$.

*From a.e. to everywhere.* (i) $\Omega\setminus\overline H$ is open and null, hence empty; so $\Omega\subset\operatorname{int}\overline H=H$.
(ii) If $p\in H\setminus\Omega$, then every ball $B(p,r)$ meets $H$ in positive measure, hence meets $\Omega$; so $p\in\Gamma$.
(iii) $\partial_*\Omega=\partial_*H=\partial H$, because the measure-theoretic boundary depends only on the a.e. class.
(iv) If $p\in H\setminus\Omega$, take $r<\operatorname{dist}(p,\partial H)$. Then $\Gamma\cap B(p,r)\subset H$ is disjoint from
$\partial H=\partial_*\Omega$, so $\Gamma\cap B(p,r)\subset\Gamma\setminus\partial_*\Omega$, which is $\mathcal H^{d-1}$-null. But $p\in\Gamma$, and
lower Ahlfors regularity gives $\mathcal H^{d-1}(\Gamma\cap B(p,r))\ge cr^{d-1}>0$, a contradiction. Hence $\Omega=H$ and
$\Gamma=\partial H$ is a hyperplane. $\blacksquare$

### 1.3 Where each hypothesis enters, and why none can be dropped

- $h\le C$: $(d-1)$-growth of $\mu$ (needed for the definition, for Lemma 0, and for (1.3)), and $g\in L^2(\sigma)$ in Step 2.
- $h>0$ $\sigma$-a.e.: only in Step 3 (to cancel $h$ in $h(\Lambda-c')=0$) and in Step 6 (to get $a\ne0$). It cannot be dropped:
  for $\Omega=\{x_d<0\}\setminus\overline B(-3e_d,1)$ (a UR domain, even two-sided corkscrew with Ahlfors regular boundary)
  and $h=\mathbf 1_{\{x_d=0\}}$, $\mu=\mathcal H^{d-1}|_{\{x_d=0\}}$ is reflectionless (flat measure), but $\Omega$ is not a half-space.
- $\mathcal H^{d-1}(\Gamma\setminus\partial_*\Omega)=0$: in Step 0 (so that (GG) sees all of $\sigma$) and in Step 6(iv). It cannot be
  dropped: $\Omega=\mathbb R^d\setminus\{x_d=0\}$, $\mu=\mathcal H^{d-1}|_{\{x_d=0\}}$.
- Uniform rectifiability: only through the maximal bound (3.2.5) in Step 2. Lower Ahlfors regularity: $\sigma\ne0$ and
  Step 6(iv). $\Omega\neq\emptyset$: Step 0.
- Growth at infinity is essential for Liouville. Formally, for a harmonic polynomial $p$ of degree $\ge2$, $\Omega=\{p>0\}$
  and $\mu=|\nabla p|\,\mathcal H^{d-1}|_{\{p=0\}}$ have the same "glued harmonic field" structure ($G=\nabla p$ up to
  normalisation), but $\mu$ violates $(d-1)$-growth. This is the familiar obstruction in two-phase free boundary problems
  (Kenig–Preiss–Toro, Theorem 3.15).

**Remark 1.5 ($\Lambda$-goodness of $h\sigma$).** For the JN13 kernel $K_\delta$, $|K_\delta(z)-K(z)\mathbf 1_{\{|z|>\delta\}}|\le\delta^{1-d}\mathbf 1_{\{|z|\le\delta\}}$,
so as in Step 2, $|T_{\mu,\delta}f|\le T_*(hf)+CM(hf)$ on $\Gamma$, and
$\|T_{\mu,\delta}f\|_{L^2(\mu)}\le\|h\|_\infty^{1/2}\|T_*(hf)+CM(hf)\|_{L^2(\sigma)}\le C\|h\|_\infty\|f\|_{L^2(\mu)}$ uniformly in $\delta$. With the
growth bound of Step 0, $\mu$ is $\Lambda$-good. By Lemma 0.3 the two definitions coincide for these measures.

---

## 2. R2 (corollaries): VALID

### 2.1 R2(a): Lipschitz graphs

Let $\Gamma=\{(x',A(x'))\}$ with $A$ $L$-Lipschitz, and $\Omega=\{x_d<A(x')\}$. Then $\Omega$ is open, nonempty, proper, with
$\partial\Omega=\Gamma$.
- $\Gamma$ is Ahlfors regular: $\Gamma\cap B(X,r)$ contains the graph over $B'(x',r/\sqrt{1+L^2})$ and is contained in the graph
  over $B'(x',r)$; apply the area formula.
- $\Gamma$ is uniformly rectifiable (HMT Definition 3.1.4): use the graph map itself as the Lipschitz parametrisation.
- Two-sided corkscrew at all scales. For $X=(x',A(x'))$ and $r>0$, the points $Y_\pm=X\pm\frac r2e_d$ satisfy
  $|Y_\pm-X|<r$ and $Y_-\in\Omega$, $Y_+\in\mathbb R^d\setminus\overline\Omega$. Moreover
  $\operatorname{dist}(Y_\pm,\Gamma)\ge\frac r{2\sqrt{1+L^2}}$, since $|Y_\pm-(z',A(z'))|^2\ge t^2+(\frac r2-Lt)_+^2\ge\frac{r^2}{4(1+L^2)}$ with
  $t=|z'-x'|$.
- By (3.1.25) (see §2.2), $\partial_*\Omega=\Gamma$.

So $\Omega$ is a UR domain. If $\mu=h\mathcal H^{d-1}|_\Gamma$ with $0<h\le C$ is reflectionless, R1 shows that $\Omega$ is a half-space,
so $\Gamma$ is a (non-vertical) hyperplane and $h$ is constant. $\blacksquare$

### 2.2 R2(b): two-sided corkscrew domains with Ahlfors regular boundary

*Convention.* The interior and exterior corkscrew conditions (HMT, Definition 3.1.8: "for each $X\in\partial\Omega$ and $r\in(0,R)$
there exists $Y=Y(X,r)\in\Omega$ ... such that $|X-Y|<r$ and $\operatorname{dist}(Y,\partial\Omega)>M^{-1}r$", and the same for
$\mathbb R^d\setminus\overline\Omega$) hold with $R=\infty$ when $\partial\Omega$ is unbounded. When $\partial\Omega$ is bounded, any $R>0$ is
allowed. NTA domains in the sense of HMT, Definition 3.1.8 ("If Ω is unbounded, the NTA condition also requires that
R = ∞"), and two-sided chord-arc domains satisfy this convention.

*Claim.* Such $\Omega$ (nonempty, proper, open; connectedness is not needed) is a UR domain. This is [HMT, Corollary 3.1.9]:
"If Ω ⊆ $\mathbb R^{n+1}$ is a domain satisfying a two-sided corkscrew condition and whose boundary is Ahlfors regular, then
Ω is a UR domain." For completeness, and because the corollary is stated for "domains", here is the verification for
open sets.
1. $\partial_*\Omega=\partial\Omega$ ([HMT, (3.1.25)]). For $x\in\partial\Omega$ and small $r$, the corkscrew balls
   $B(Y_\pm,r/M)\subset B(x,2r)$ lie in $\Omega$ and in $\mathbb R^d\setminus\overline\Omega$ respectively (each is connected and
   misses $\partial\Omega$). So both densities in (2.2.14) have positive $\limsup$.
2. Uniform rectifiability via [HMT, Proposition 3.1.5] (David–Jerison; ball version by Semmes): "Let Σ ⊂ $\mathbb R^{n+1}$ be
   closed and Ahlfors regular. Assume Σ satisfies the following "two disks" condition. There exists $C_0\in(0,\infty)$ such
   that for each x ∈ Σ and r > 0, there exist two n-dimensional disks, with centers at a distance ≤ r from x, radius
   $r/C_0$, contained in two different connected components of $\mathbb R^{n+1}\setminus\Sigma$. (If Σ is compact, one can pick
   $R_0\in(0,\infty)$ and restrict attention to $r\in(0,R_0]$.) Then Σ is uniformly rectifiable." Hypothesis check: take the
   $n$-disks through the corkscrew points $Y_\pm(x,r)$ with radius $r/M$. They lie in $B(Y_+,r/M)\subset\mathbb R^d\setminus\overline\Omega$
   and $B(Y_-,r/M)\subset\Omega$. These lie in different components of $\mathbb R^d\setminus\partial\Omega$, since a connected set
   meeting both $\Omega$ and $\mathbb R^d\setminus\overline\Omega$ meets $\partial\Omega$. The convention supplies all $r>0$ (unbounded
   boundary) or all $r\le R_0<R$ (compact boundary).

R1 now applies. For bounded $\Omega$, or more generally bounded $\partial\Omega$, the conclusion is impossible, so R2(b) then says:
no measure $h\sigma$ with $0<h\le C$ on $\partial\Omega$ is reflectionless. $\blacksquare$

*Scale caveat.* If corkscrews are only assumed for $r<R<\infty$ while $\partial\Omega$ is unbounded, Proposition 3.1.5 does not
apply at large scales, and I do not claim that $\partial\Omega$ is UR. The proof of R1 uses the maximal bound only locally
(Step 2 for each fixed $R$), so a local-scale version of R2(b) would follow from a local version of (3.2.5). I have not
reconstructed that variant. It is not needed for the claim as stated under the standard convention.

---

## 3. R3 (Theorem C): VALID

**Statement.** $d\ge2$, $0<s\le d-1$, $\mu$ invariant under all rotations about the origin, $\mu(B(x,r))\le C_0r^s$. If $\mu$ is
reflectionless for the $s$-Riesz transform, then $\mu=0$.

### 3.1 Polar disintegration

$\mu(\{0\})=0$ (Lemma 0(1)). Let $\nu$ be the push-forward of $\mu$ under $x\mapsto|x|$ (a Radon measure on $(0,\infty)$), and
$\sigma_t$ the normalised surface measure on $S_t=\{|x|=t\}$. For $d\ge2$, $SO(d)$ acts transitively on $S^{d-1}$ and the normalised surface
measure $\bar\sigma$ is the unique $SO(d)$-invariant probability measure on $S^{d-1}$. Averaging over the Haar measure of $SO(d)$
and using invariance of $\mu$, for every bounded (or nonnegative) Borel $\Phi$:
$$\int\Phi\,d\mu=\int_{(0,\infty)}\int\Phi\,d\sigma_t\,d\nu(t). \tag{3.1}$$
(Only $SO(d)$-invariance is used.)

### 3.2 Reduction to a one-dimensional identity

Fix $g\in C_c^\infty((0,\infty))$ and put $f(x)=g(|x|)x_1/|x|$. Then $f\in\mathrm{Lip}_0$ and $\int f\,d\mu=0$ by (3.1) (oddness in $x_1$).
By Lemma 0(3) with $K_s^{(\varepsilon)}$ from §0.1, reflectionlessness gives $\lim_{\varepsilon\to0}\int f\widetilde F_\varepsilon\,d\mu=0$.

*Structure of $\widetilde F_\varepsilon$.* By (3.1), applied to the $\mu$-integrable integrand of $\widetilde F_\varepsilon(y)$, and since
$\int K_s(-x)\,d\sigma_t(x)=0$:
$$\widetilde F_\varepsilon(y)=\int_{(0,\infty)}\Phi_\varepsilon(y,t)\,d\nu(t),\qquad\Phi_\varepsilon(y,t):=\int K_s^{(\varepsilon)}(y-x)\,d\sigma_t(x),$$
absolutely convergent ($|\Phi_\varepsilon|\le(\varepsilon/2)^{-s}$, and for $t>2|y|+2$,
$|\Phi_\varepsilon(y,t)|=|\int[K_s(y-x)-K_s(-x)]d\sigma_t|\le C|y|t^{-s-1}$, which is $\nu$-integrable by Lemma 0(1)). Equivariance of
$K_s^{(\varepsilon)}$ and invariance of $\sigma_t$ give $\Phi_\varepsilon(Oy,t)=O\Phi_\varepsilon(y,t)$ for $O\in O(d)$. Taking for $O$ the
reflections $x_j\mapsto-x_j$, $j\ge2$, which fix $y=re_1$, shows $\Phi_\varepsilon(re_1,t)\parallel e_1$. Hence
$$\Phi_\varepsilon(y,t)=k_\varepsilon(|y|,t)\,\frac{y}{|y|},\quad k_\varepsilon(r,t):=e_1\cdot\int K_s^{(\varepsilon)}(re_1-x)\,d\sigma_t(x),\qquad
\widetilde F_\varepsilon(y)=\tau_\varepsilon(|y|)\frac y{|y|},\quad\tau_\varepsilon(r)=\int k_\varepsilon(r,t)\,d\nu(t).$$
By (3.1) and $\int\theta_1^2\,d\bar\sigma=1/d$:
$\int f\,\widetilde F_{\varepsilon,1}\,d\mu=\frac1d\int g\,\tau_\varepsilon\,d\nu$. Therefore
$$\lim_{\varepsilon\to0}\iint g(r)\,k_\varepsilon(r,t)\,d\nu(t)\,d\nu(r)=0\qquad\text{for all }g\in C_c^\infty((0,\infty)). \tag{$\star$}$$
Note that $k_\varepsilon(r,t)=k(r,t):=e_1\cdot\int K_s(re_1-x)\,d\sigma_t(x)$ whenever $|r-t|\ge\varepsilon$ (then $|re_1-x|\ge\varepsilon$ on $S_t$).

### 3.3 Case $0<s<d-1$

**Lemma 3.1.** For $s<d-1$ and all $r,t>0$ (including $r=t$), $k(r,t)$ is given by an absolutely convergent integral and
$$k(r,t)\ \ge\ \frac{(d-1-s)\,|B_r|}{\omega\,r^{d-1}\,(r+t)^{s+1}}\ >0 .$$

*Proof.* Absolute convergence: $\sup_p\int|p-x|^{-s}d\sigma_t(x)=c_{d,s}\,t^{-s}<\infty$ (by scaling; $c_{d,s}<\infty$ because
$\bar\sigma$ has $(d-1)$-dimensional growth and $s<d-1$).
The field $V(y)=\int K_s(y-x)\,d\sigma_t(x)$ is equivariant, so $V(y)=k(|y|,t)\,y/|y|$, and its outward flux through $S_r$ is
$k(r,t)\,\omega r^{d-1}$. By Fubini this flux equals $\int\Psi(x)\,d\sigma_t(x)$, where $\Psi(x)$ is the outward flux of
$Y_x(y)=K_s(y-x)$ through $S_r$. Now $\operatorname{div}_yK_s(y-x)=(d-1-s)|y-x|^{-s-1}>0$ for $y\ne x$, and
$|y-x|\le r+t$ on $B_r$.
- If $|x|=t>r$: $Y_x$ is smooth on $\overline B_r$, so $\Psi(x)=(d-1-s)\int_{B_r}|y-x|^{-s-1}dy$.
- If $t<r$: excise $B_\delta(x)$. The flux of $Y_x$ out of $\partial B_\delta(x)$ is $\omega\delta^{d-1-s}\ge0$, so
  $\Psi(x)\ge(d-1-s)\int_{B_r\setminus B_\delta(x)}|y-x|^{-s-1}dy$ for every small $\delta$.
- If $t=r$: for $\lambda\in[\frac12,1)$, $|y-\lambda x|^2=(1-\lambda)^2r^2+\lambda|y-x|^2\ge\frac12|y-x|^2$ on $S_r$, so dominated
  convergence gives $\Psi(x)=\lim_{\lambda\uparrow1}\Psi(\lambda x)$, and the previous case applies to each $\Psi(\lambda x)$.

In all cases $\Psi(x)\ge(d-1-s)|B_r|(r+t)^{-s-1}$. $\square$

*Conclusion for $s<d-1$.* Let $\operatorname{supp}g\subset[a,b]\subset(0,\infty)$. On $[a,b]\times(0,b+2]$,
$|k_\varepsilon(r,t)|\le\int|re_1-x|^{-s}d\sigma_t(x)$ is bounded uniformly in $\varepsilon$: use $|re_1-x|\ge a/2$ if $t<a/2$, and
the uniform bound from Lemma 3.1 otherwise. For $t>b+2$, $k_\varepsilon=k=O(t^{-s-1})$, which is $\nu$-integrable. Also
$k_\varepsilon\to k$ pointwise: exactly for $t\ne r$, and by dominated convergence on $S_r$ for $t=r$. Dominated convergence in
($\star$) gives $\int g\,\tau\,d\nu=0$ for all $g$, where $\tau(r)=\int k(r,t)\,d\nu(t)$. If $\nu\ne0$, Lemma 3.1 gives $\tau(r)>0$ for
every $r>0$. Taking $g\ge0$, $g\not\equiv0$ on $\operatorname{supp}\nu$ is a contradiction. Hence $\nu=0$ and $\mu=0$.

### 3.4 Case $s=d-1$

Here $\operatorname{div}K^{(\varepsilon)}=\omega\rho_\varepsilon$ by (0.1). The flux computation of Lemma 3.1, now with a smooth field and no
excision, gives $k_\varepsilon(r,t)\,\omega r^{d-1}=\int\big[\int_{B_r}\omega\rho_\varepsilon(y-x)\,dy\big]d\sigma_t(x)$, i.e.
$$k_\varepsilon(r,t)=r^{1-d}\,m_\varepsilon(r,t),\qquad m_\varepsilon(r,t)=\int(\rho_\varepsilon*\mathbf 1_{B_r})\,d\sigma_t\in[0,1].$$
Here $m_\varepsilon=1$ if $t\le r-\varepsilon$, $m_\varepsilon=0$ if $t\ge r+\varepsilon$, and $m_\varepsilon(r,r)=(\rho_\varepsilon*\mathbf 1_{B_r})(re_1)\to\frac12$ (the
half-space comparison of (1.1) at a smooth boundary point). This is Newton's shell theorem in smoothed form. So
$k_\varepsilon\to r^{1-d}[\mathbf 1_{t<r}+\frac12\mathbf 1_{t=r}]$ pointwise, with $|k_\varepsilon|\le a^{1-d}\mathbf 1_{t<b+1}$ on
$\operatorname{supp}g\times(0,\infty)$. Dominated convergence in ($\star$) gives $\int g\,\tau\,d\nu=0$ for all $g$, where
$$\tau(r)=r^{1-d}\big[\nu((0,r))+\tfrac12\nu(\{r\})\big]\ \ge\ \tfrac12\,r^{1-d}\,\nu((0,r]).$$
Hence $\tau=0$ $\nu$-a.e., and for every $R>0$
$$0=\int_{(0,R]}r^{d-1}\tau(r)\,d\nu(r)\ \ge\ \tfrac12\int_{(0,R]}\nu((0,r])\,d\nu(r)=\tfrac14\Big[\nu((0,R])^2+\sum_{r\le R}\nu(\{r\})^2\Big]\ \ge\ \tfrac14\nu((0,R])^2 .$$
So $\nu=0$ and $\mu=0$. $\blacksquare$

### 3.5 Remarks on R3

- Only the JN19 definition and the growth bound are used; the JN13 version follows by Lemma 0.3(i). No $L^2(\mu)$ bound,
  no uniform rectifiability, and no principal values are needed.
- The mechanism for $s<d-1$ is positivity of $\operatorname{div}K_s=(d-1-s)|z|^{-s-1}$. This is the same observation as
  JN19 Lemma 9.3, which computes the divergence of $\psi_{1/2}*R_\mu(1)$ as $b\int d(\psi*\mu)(y)/|x-y|^{s+1}$ for $s<d-1$ and as
  $b(\psi*\mu)$ for $s=d-1$. Rotation invariance turns the sign of the divergence into a sign of the field.
- For $s=d-1$ the statement is not a corollary of R1: a radial measure with $(d-1)$-growth need not live on a hypersurface
  (for example, $\nu=$ Lebesgue measure on $[1,2]$).
- For $s\in(d-1,d)$ the divergence is negative and the argument says nothing; that range is JN19, Proposition 3.3, for
  all measures.

---

## 4. Literature check (as of 2026-12-20)

- **Chen–Liu–Liu, arXiv:2609.32179 (Sept. 2026, unrefereed).**
  - Results:
    - Theorem 1.1: an orthogonal-energy identity.
    - Theorem 1.2: rigidity for $n$-reflectionless measures $a\,\mathcal H^n$ on Lipschitz graphs, assuming finite
      $\dot H^{1/2}$ energy $[\varphi]_{1/2}<\infty$, two-sided density bounds $0<c_0\le a\le C_0$, and $a-a_\infty\in L^2$.
    - Theorem 1.3: measures flat outside a compact set.
  - They work in any codimension, with reflectionlessness in the uniformly-$L^2$-bounded class.
  - Comparison: in codimension one, R2(a) is strictly stronger (no energy, no $L^2$ deviation, no lower density bound), and
    R1 covers non-graph UR domains. Neither R1 nor R2 is in CLL26.
- **Tolsa, ICM 2026 (arXiv:2607.16457), Question 4.10.**
  - Verbatim: "Let n be an integer such that 2 ≤ n ≤ d − 1. If µ is a reflectionless measure with polynomial n-growth (or
    even n-Ahlfors regular) for the n-Riesz transform, then is µ n-flat?" and "Only in the case n = 1 is the answer to
    this question known, and it is true, as shown by Jaye and Nazarov".
  - Tolsa's definition there includes $L^2(\mu)$ boundedness and "$R^n\mu$ is constant µ-a.e.".
  - R1 is a special case of Question 4.10 with $n=d-1\ge2$ (measures with bounded density on boundaries of UR domains); the
    survey treats it as open.
- **Jaye–Nazarov 2014 (arXiv:1307.1156), Proposition 8.5.** "Suppose that µ is a non-trivial reflectionless good AD-regular
  measure. Then µ = c$H^1_L$ for a line L, and a positive constant c > 0." (Cauchy kernel, JN13-type definition.)
  - For $d=2$ this contains R1/R2 when additionally $h\ge c>0$ (then $h\sigma$ is good and AD-regular).
  - R1 for $d=2$ without a lower bound on $h$ is not literally covered, since AD regularity of $\mu$ fails.
- **Works citing JN19 (16 items in a public bibliographic citation index, checked 2026-12-20).** None contains R1, R2 or R3. Checked: the Tolsa ICM survey;
  the Dąbrowski–Tolsa memoir; Hoffman–Jaye 2025; a Mattila survey; David–Mayboroda; Tolsa arXiv:2512.14534
  (Corollary 1.4 there is unrelated); Jaye–Nazarov–Reguera–Tolsa (Mem. AMS 2020); the Jaye–Nazarov companion papers;
  the Jaye–Nazarov–Tolsa square-function paper; Tolsa 2021; Engelstein–Jeznach–Mayboroda; two papers of Perstneva;
  CLL26; Cao 2026.
- **Two-phase harmonic-measure literature.**
  - Kenig–Preiss–Toro (JAMS 2009), Theorem 3.15: blow-ups with $\omega^+_\infty=\omega^-_\infty$ give $u^+_\infty-u^-_\infty$ a
    harmonic polynomial, proved by showing the glued function is weakly harmonic. This is the same gluing as Step 5.
  - Azzam–Mourgoglou–Tolsa (CPAM 2017, arXiv:1602.01397), (4.3)–(4.4): Riesz transform of harmonic measure.
  - These give the mechanism, but in the harmonic-measure setting (the measure is harmonic measure, not a given density
    with a reflectionless hypothesis). I found no statement equivalent to R1.
- **R3.**
  - $0<s<1$: Prat–Tolsa 2015 (arXiv:1502.01483), Theorem 1.1: "There are no non-trivial reflectionless measures for the
    s-dimensional Riesz transform if 0 < s < 1". Their definition (p. 2) requires "µ has no point masses, $R^s_\mu$ is
    bounded in $L^2(\mu)$". So it covers R3 for $s\in(0,1)$ under the JN13 definition (for all measures, not only radial
    ones), but not under the JN19 definition.
  - $s\in(d-1,d)$: JN19, Proposition 3.3 (outside R3's range).
  - JN19, Proposition 10.2: "Let s ∈ (0, d). The only reflectionless measure µ for the s-Riesz transform satisfying
    (10.2) is the zero measure", where (10.2) is the finite energy $\iint|x-y|^{1-s}\,d\mu(x)\,d\mu(y)<\infty$.
    - Under $s$-growth, (10.2) holds for every compactly supported $\mu$ (Lemma 0(1)), and for every finite $\mu$ when
      $s\ge1$.
    - So R3 is already known for compactly supported radial measures (all $s$) and for finite radial measures
      ($1\le s\le d-1$).
    - The content of R3 beyond JN19 is the case of radial measures of infinite energy. Example: infinite total mass, as in
      $\nu=\sum_{k\ge0}2^{ks}\delta_{2^k}$, i.e. $\mu=\sum_k2^{ks}\sigma_{2^k}$, which has $s$-growth.
  - Apart from these special cases, I found no published statement of R3 for $1\le s\le d-1$, under either definition.
    For $0<s<1$ under the JN19 definition and infinite-energy radial $\mu$, I also found none.

## 5. Folklore assessment

- **R1/R2.** Every ingredient is classical:
  - mollified jump relations, via the half-density (1.1);
  - the maximal bound of David/HMT;
  - the De Giorgi–Federer theory;
  - two-phase gluing into a harmonic field, as in Kenig–Preiss–Toro and Kenig–Toro;
  - Liouville.

  An expert could regard the argument as folklore-level. Two non-routine points:
  - Removing the lower bound on $h$ by weak compactness (Step 3) rather than by a.e. principal values. This also makes the
    proof independent of the transpose identity.
  - The final topological step (iv), which uses $\mathcal H^{d-1}(\partial\Omega\setminus\partial_*\Omega)=0$ a second time.

  I found the statement itself in none of the sources above, and Tolsa (2026) lists the codimension-one case as open in
  general.
- **R3.**
  - The case $s=d-1$ is a direct consequence of Newton's shell theorem (folklore).
  - The case $s<d-1$ rests on positivity of $\operatorname{div}K_s$, as in JN19 Lemma 9.3. Once rotation invariance is
    imposed, it is a short exercise.

  - For compactly supported (or, when $s\ge1$, finite) radial measures, R3 is already a corollary of JN19,
    Proposition 10.2.

  I would classify R3 as folklore-level but not in print in this form.

## 6. Comparison with the written proof

Not performed: the brief forbids reading the constructor's file. This reconstruction is independent.

## 7. Numerical evidence (`code_blind_A/`; evidence only, never proof)

Appended 2026-12-20 23:57 PST. All runs used `nice -n 10` with at most 2 threads, and each run took under 2 seconds.
Outputs are stored next to the scripts (`*.out`).

- **`r3_kernel_check.py` (R3, Lemma 3.1 and §3.4).** Computes $k(r,t)$ by a one-dimensional polar integral, for
  $d=2,\dots,5$, seven values of $s\in(0,d-1)$ each, and $r/t\in[10^{-2},10^2]\cup\{1\}$.
  - For $s<d-1$: $k>0$ in all cases, and $k/(\text{lower bound of Lemma 3.1})\ge1.010$. The bound is asymptotically sharp
    as $r/t\to0$.
  - For $s=d-1$: the shell formula ($r^{1-d}$ inside, $0$ outside, $\frac12r^{1-d}$ on the sphere) holds to relative error
    $\le2\cdot10^{-14}$.
- **`r1_periodic_graph_lsq.py` (R1/R2(a), $d=2$).**
  - Setup: for $2\pi$-periodic graphs $x_2=aA(x_1)$, the script discretises $h\mapsto T(h\sigma)$ on $\Gamma$ spectrally
    (conjugate-function FFT plus a smooth trapezoidal remainder). It computes the smallest singular value $\sigma_{\min}$
    of this map modulo constants, over real (signed) $h$.
  - Results:
    - $a=0$: $\sigma_{\min}\approx10^{-15}$, attained by $h=1$.
    - $A=\sin t$: $\sigma_{\min}\approx2.22\,a$ for $a\in[0.01,0.4]$.
    - $A=\sin t+\frac12\cos3t$: $\sigma_{\min}\approx4.0\,a$ for small $a$, and $1.46$ at $a=0.4$.
    - All values are identical for $N=64,128,256$.
  - Interpretation: no density, not even a signed one, makes $T(h\sigma)$ constant on these non-flat graphs. This is
    consistent with R1 and R2(a), and stronger than what R1 asserts. Periodic measures have linear growth, and the graph
    domains are UR domains.
- **`r1_operator_crosscheck.py`.** The spectral operator agrees with an independent brute-force principal value
  (symmetric midpoint rule with $2^{16}$ and $2^{17}$ nodes plus Richardson extrapolation) to $\le4\cdot10^{-11}$, at three
  boundary points for $a=0.1$ and $a=0.4$.

## 8. Final verdicts

- **R1: VALID** (with the standard convention $\Omega\ne\emptyset$). Complete proof in §1.
- **R2(a): VALID.** Lipschitz graph domains are UR domains; see §2.1.
- **R2(b): VALID** under the standard all-scales corkscrew convention; see §2.2.
- **R3: VALID.** Elementary proof in §3.
- **Definitions:** every proof assumes only the JN19 definition and therefore also covers JN13 (Lemma 0.3). For R1/R2
  the two definitions are equivalent (Remark 1.5).
