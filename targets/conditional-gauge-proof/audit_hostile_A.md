# Hostile audit — target `conditional-gauge-proof` (N174), constructor A

Role: hostile auditor (`targets/ROLES.md`). Date: 2026-12-09.
Version audited: `constructor_A.md`, "Version 2 (complete draft, §0–§9)", file of 2026-12-09 12:35, together with `code_A/ratio_M_theta.py`.

- No git write command was run. Files written: this file, and the folder `code_hostile_A/` (scripts plus one `.out` per script). All runs used `nice -n 10` and at most 2 threads.
- **Read in full:** `ROLES.md`, `NOTE.md`, `constructor_A.md`, `problems/N174-…/problem.tex`, `code_A/ratio_M_theta.py`.
- **Primary source:** Frazier–Nazarov–Verbitsky (FNV), arXiv:1403.3945v1, downloaded to `/tmp/fnv/fnv.pdf` (text in `/tmp/fnv/fnv.txt`). Page numbers below refer to arXiv v1.
- **Secondary sources**, used for exact hypotheses:
  - McConnell, Trans. Amer. Math. Soc. 318 (1990) 721–733, §1 (full text);
  - Chen–Song, Ann. Probab. 30 (2002) 1313–1339, §§1–4 (full text);
  - Chung, *The gauge and conditional gauge theorem*, Sém. Probab. XIX, LNM 1123 (1985) 496–503;
  - the abstract of Zhao, Z. Wahrsch. 65 (1983) 13–18;
  - R. J. Williams and M. Cranston, survey essays in *Selected Works of K. L. Chung* (2008; republished on Celebratio Mathematica, 2012), used for theorem numbers in the Chung–Zhao book;
  - Zeddini–Sari, Opuscula Math. 42 (2022) 489–519, §2, which quotes the 3G statements of Zhao 1986 and Kalton–Verbitsky 1999;
  - *A survey of elliptic Kato classes…*, Arab J. Math. Sci. (2011), DOI 10.1016/j.ajmsc.2010.12.003.
- **Not accessible:** the full texts of Cranston–Fabes–Zhao 1988 and of the Chung–Zhao book (both paywalled). I quote theorem numbers in them only where a secondary source gives them.

Notation is as in `constructor_A.md`: generator $\Delta$, $G$ the Green function of $-\Delta$, $h=G(\cdot,y)$, $Y=\int_0^\zeta q(X_t)dt$, $m=E^y_xY$, $u_y=E^y_\cdot e^Y$, $\theta=\sup Gq$, $M=\sup_{x,y}G_2/G$.

---

## 0. Verdicts

| # | item (place in `constructor_A.md`) | verdict |
|---|---|---|
| 1 | Lemma R and Corollary 2.2 (§2.1–2.2) | **VALID** |
| 2 | Theorem K′ and the 3G constant (2.1); the remarks on bounded Lipschitz domains (§2.3) | **VALID WITH FIXES** (F1, F2) |
| 3 | §2.4: CGT ⇒ (S$_q$); $\lambda_1$ inequality; constant potentials | **VALID WITH FIXES** (F3, F4, F5) |
| 4 | Theorem 3.1 and Corollary 3.2 (Kelvin); quotation of FNV Thm 3.1 | **VALID WITH FIXES** (F6). The novelty claim is wrong (N1, serious) |
| 5 | Lemma 4.1, Corollary 4.2, Proposition 4.3, Corollary 4.4, the "Variant", and the remarks on ML1 (§4, §7) | **VALID WITH FIXES** (F7–F10) |
| 6 | §5 (Schur test; energy form; trace inequality; spectral Jensen step) | **VALID** (optional precision F11) |
| 7 | §6 (numerics of 6.1; Example 6.2) | **VALID** (typo F12) |
| 8 | Novelty table (§8) | **needs correction** (N1–N4) |

**Fatal issues: none.** No claim tagged [proved] in `constructor_A.md` is false, and every inequality I rechecked holds with the stated constants.

**Serious issues: one, N1 (a novelty error, not a validity error).** The Kelvin equivalence (Cor. 3.2) is FNV §3 in Euclidean dress: FNV's modifier calculus with the Hansen–Netuka modifier $m=G(\cdot,y)$. See §4 and §8.

**Minor issues:** F1–F12 below, each with a full fix, plus the novelty downgrades N2–N4.

As constructor A says itself, nothing in the file is a probabilistic proof of (1.10), either under $\|T\|<1$ or for the full range $\theta<1$.

---

## 1. Lemma R and Corollary 2.2 — VALID

**Pathwise identity.** Put $R_t=\int_t^\zeta q(X_s)ds$, which is nonincreasing.

- If $Y<\infty$, then $t\mapsto e^{R_t}$ is absolutely continuous with derivative $-q(X_t)e^{R_t}$ a.e., so $e^Y=1+\int_0^\zeta q(X_t)e^{R_t}dt$.
- If $Y=\infty$, the right side is also $+\infty$. Let $t_0=\inf\{t:R_t<\infty\}$.
  - If $R_t<\infty$ for $t>t_0$, then $\int_{t_0}^\zeta qe^{R}=\lim_{s\downarrow t_0}(e^{R_s}-1)=\infty$.
  - If $R_t=\infty$ for all $t<\zeta$, then $q(X_t)>0$ on a set of positive measure, and $q(X_t)\cdot\infty$ integrates to $\infty$.

So the identity holds in $[0,\infty]$ in every case.

**Markov property at a fixed time.** The $h$-process has semigroup $P^h_tf=P_t(fh)/h$. This semigroup is sub-Markov because $h$ is excessive, so the $h$-process is a right process on $\Omega\setminus\{y\}$. It does not reach $y$ before $\zeta$, because points are polar for $n\ge2$. On $\{t<\zeta\}$ one has $\zeta\circ\theta_t=\zeta-t$, hence $Y\circ\theta_t=R_t$. Therefore
$$E^y_x[q(X_t)e^{R_t};t<\zeta]=E^y_x[q(X_t)u_y(X_t);t<\zeta],$$
where $u_y$ is Borel on $\Omega\setminus\{y\}$. Tonelli finishes the proof. The moment version, with $Y^k/k!=\int_0^\zeta q(X_t)R_t^{k-1}/(k-1)!\,dt$, is identical.

At the kernel level, Lemma R is the resolvent identity $\mathcal G=G+G(q\mathcal G)$; see for instance Chen–Song 2002, Thm 3.3, eq. (22).

**Corollary 2.2.**

- (a) $E^y_x e^Y\le1+\Gamma_y m\le e^{\Gamma_y m}$. An essential supremum of $u_y$ with respect to $q\,dz$ would already suffice.
- (b) The induction is correct: $\sup\phi_k\le M_y\sup\phi_{k-1}$ gives $\sup\phi_{k-1}\le M_y^{k-1}$, and $\phi_k\le\phi_1\sup\phi_{k-1}$ gives $\phi_k(x)\le m\,M_y^{k-1}$.
- (c) $u_y\le e^{Cm}\le e^{CM_y}$. This yields "$C\le\Gamma\le e^{CM}$" for the best constants, and the equivalence in the bounded regime $M<\infty$.

Cosmetic: $\theta_t$ (the shift) clashes with $\theta$ (the Kato norm).

## 2. Theorem K′ and the 3G constant — VALID WITH FIXES

**K′.** Summing 2.2(b) with Tonelli gives $E^y_xe^Y\le1+m/(1-M)$. Correct.

**(2.1).** Convexity of $t^{n-2}$ gives
$$(|x-z|+|z-y|)^{n-2}\le 2^{n-3}\big(|x-z|^{n-2}+|z-y|^{n-2}\big),$$
and dividing by $|x-z|^{n-2}|z-y|^{n-2}$ gives (2.1).

- **Attained at the midpoint:** yes. With $r=|x-y|/2$, both sides equal $2^{n-2}c_nr^{2-n}$.
- For $n\ge4$ the midpoint is the only equality case: equality in the convexity step forces $|x-z|=|z-y|$, and equality in the triangle inequality forces $z\in[x,y]$.
- For $n=3$ the constant is $1$ and equality holds on the whole segment.
- Numerical check (`constants_check.out`), with $4\cdot10^5$ random triples for each $n=3,\dots,6$: the random maxima stay $\le2^{n-3}$, and the midpoint value is exactly $2^{n-3}$.
- The consequence $M\le 2^{n-2}\theta$ is literally in FNV, in the proof of Thm 3.2 (p. 16): $K(x,z)K(y,z)\le\kappa K(x,y)[K(x,z)+K(y,z)]$, hence $K_2\le\kappa K[T1(x)+T1(y)]$. For the Newtonian kernel $\kappa=2^{n-3}$.

**Bounded Lipschitz domains (free kernel on the right).** The statement is correct for bounded Lipschitz domains, $n\ge3$: Cranston–Fabes–Zhao, TAMS 307 (1988) 171–194. Two citing papers confirm it:

- Chen–Song 2002, Example 1: "The above 3G inequality holds, for example, when $D$ is a bounded Lipschitz domain";
- McConnell 1990, p. 722: "A related, but less precise, inequality was proved in [CFZ] for bounded Lipschitz domains in $d$ dimensions."

For bounded $C^{1,1}$ domains the original source is Zhao, J. Math. Anal. Appl. 116 (1986) 309–334, as quoted by Zeddini–Sari 2022, eq. (2.3). I could not verify the theorem number inside CFZ.

**Version with $G_D$ on the right.** It is false, as A says. Take $x,y$ at distance $\varepsilon$ from $\partial D$ with $|x-y|\asymp1$, and $z$ in the interior. Then the left side is $\asymp\varepsilon\cdot\varepsilon/\varepsilon^2=1$, while the right side is $\asymp\varepsilon$.

In dimension $n=2$ the correct conformally invariant form keeps $G_D$ on the right but adds a constant: McConnell 1990, Thm 1.1, $G(x,z)^{-1}G(x,y)G(y,z)\le c[G(x,y)+G(y,z)]+c$. See also Zhao (Seminar on Stochastic Processes 1987, 283–294) and Herbst–Zhao's note on the 3G theorem for $d=2$ (1989).

**Modifier inequality** $M\le2\kappa\sup_xG_D(qm)(x)/m(x)$. The derivation is correct: divide the quasi-metric 3G for $G/(m\otimes m)$ by $G(x,y)/(m(x)m(y))$. In the literature:

- for bounded $C^{1,1}$ domains and $n\ge3$, it is the $\delta$-weighted 3G of Kalton–Verbitsky, TAMS 351 (1999) (Selmi for $n=2$);
- for the half-space it is Chen–Song 2002, Prop. 4.4, (33);
- for domains with the boundary Harnack principle it is Hansen, JFA 226 (2005) (FNV case (4));
- it is also the condition "$\sup Tm/m<\infty$" of FNV Cor. 3.5(b).

A does not claim novelty for it.

- **F1.** The text writes "$G_D(x,z)G_D(z,y)/G_D(x,y)\le c_3(|x-z|^{2-n}+|z-y|^{2-n})$" and then "K′ applies when $2c_3\sup_x\int_Dc_n|x-z|^{2-n}q(z)dz<1$". The factor $c_n$ is inconsistent with the first normalization. **Fix:** write the condition as $2c_3\sup_x\int_D|x-z|^{2-n}q(z)\,dz<1$, or state the 3G with $c_n|\cdot|^{2-n}$.
- **F2.** Add the exact references above (CFZ 1988 for Lipschitz domains with $n\ge3$; Zhao 1986 for $C^{1,1}$; McConnell 1990, Thm 1.1 for $n=2$). Replace "attained at the midpoint" by "attained at the midpoint (and, for $n=3$, at every point of $[x,y]$)".

## 3. §2.4 (CGT ⇒ (S$_q$)) — VALID WITH FIXES

**The inequality $\lambda_1(-\Delta-q)\ge(1-\|T\|)\lambda_1(-\Delta)$.** It is correct. The best constant in $\int\varphi^2q\le c\int|\nabla\varphi|^2$ equals $\|T\|$: by duality and Cauchy–Schwarz in the energy space, $(\int\varphi fq)^2\le\|\nabla\varphi\|_2^2\langle G(fq),fq\rangle\le\|\nabla\varphi\|_2^2\|T\|\|f\|^2_{L^2(q)}$. Then $\int|\nabla\varphi|^2-\int q\varphi^2\ge(1-\|T\|)\int|\nabla\varphi|^2\ge(1-\|T\|)\lambda_1\int\varphi^2$.

**"So $(D,q)$ is gaugeable (gauge theorem)": wrong attribution.** The gauge theorem (Chung–Rao; Zhao 1983 for Kato-class $q$) is the dichotomy "the gauge is $\equiv\infty$ or bounded". The implication "$\lambda_1>0\Rightarrow$ gaugeable" is the **spectral criterion**:

- Chung–Zhao 1995, **Thm 4.19**: if $m(D)<\infty$ and $q$ is in the Kato class, then $(D,q)$ is gaugeable iff $\lambda(D,q)=\sup\operatorname{spec}(\tfrac12\Delta+q)<0$ (statement and number as quoted by Williams 2008);
- Aizenman–Simon 1982, Thm A.4.1, for the "if" part on bounded domains.

Normalization check: with generator $\Delta$, the gauge of $(X,q)$ is the gauge of $(B,q/2)$, and the condition becomes $\sup\operatorname{spec}(\tfrac12\Delta+\tfrac12q)<0\iff\lambda_1(-\Delta-q)>0$. This is consistent.

**What the three cited works actually contain.**

- **Zhao 1983** (Z. Wahrsch. 65, 13–18) is **not** a conditional gauge theorem on bounded domains. Its abstract and Chung 1985 show three things:
  - (i) In a ball $B\subset\mathbb R^d$, $d\ge3$, the conditional gauge with **boundary** poles (Brownian motion conditioned to exit at $z\in\partial B$) is bounded if $\sup_{x\in B}\int_B|q(y)||x-y|^{2-d}dy$ is small enough.
  - (ii) An elementary proof of the Aizenman–Simon Harnack inequality.
  - (iii) Thm 7: the **gauge theorem** for $q\in K_d^{\rm loc}$ on bounded domains. Chung 1985 says Zhao "extended the theorem to $q\in K_d$ for a bounded domain in $\mathbb R^d$, $d\ge3$; he also did the case $d=2$ in yet unpublished notes".

  In §2.4, Zhao 1983 is therefore the reference for the Kato-class gauge theorem, not for the CGT. The description of Zhao 1983 in `NOTE.md` §3.3 ("bounded domains, $q$ in $K_n$, interior poles: gauge $\not\equiv\infty\Rightarrow\sup_{x,y}E^y_xe^Y<\infty$") is inaccurate for the same reason.
- **CFZ 1988:** the CGT on bounded Lipschitz domains for Kato-class $q$ (and more general operators), $d\ge3$. Both poles may lie in $\bar D$ (McConnell 1990, p. 722), so interior poles are covered.
- **Chung–Zhao 1995:** a book account. The conditional gauge material is in Chapter 7 (Williams 2008). I could not verify the theorem numbers for the 3G theorem and the CGT.
- **$n=2$** (A's "or $n=2$ with the logarithmic Kato class") needs a reference.
  - McConnell 1990, Thm 1.4: CGT for planar domains of finite area whose complementary components have diameter $\ge\eta$ (this covers bounded Lipschitz planar domains), with potentials in a class containing $K_2$ for bounded $D$, and boundary poles.
  - Interior poles follow from his 3G Thm 1.1 by the route of Chen–Song 2002, §3: the CGT via the gauge theorem for the conditioned process.
  - See also Zhao (Seminar on Stochastic Processes 1987).

With these corrections, the hypotheses A uses (bounded Lipschitz, $n\ge3$, $q\ge0$ in the Kato class, $\|T\|<1$) are exactly those of CFZ combined with Chung–Zhao Thm 4.19. The conclusion $\Gamma(D,q)<\infty$ and the step through 2.2(a) are correct.

**Constant potentials.** $\|T\|=c\|G\|_{L^2\to L^2}=c/\lambda_1(D)$ is correct. The claim is true but **vacuous as a uniformity statement**: for each value of $\|T\|$ there is exactly one constant potential, $q=\|T\|\lambda_1(D)1_D$. So "$C=C(D,\|T\|)$" adds nothing beyond finiteness of $\Gamma$ for that single $q$, and says nothing about uniformity over the class $\{\|T\|\le\rho\}$.

- **F3.** Replace "so $(D,q)$ is gaugeable (gauge theorem)" by "so $(D,q)$ is gaugeable (spectral criterion: Chung–Zhao 1995, Thm 4.19; Aizenman–Simon 1982, Thm A.4.1)".
- **F4.** Cite the CGT as "CFZ 1988 (bounded Lipschitz domains, $d\ge3$; Kato class; poles in $\bar D$)". Cite Zhao 1983 only for the Kato-class gauge theorem. For $n=2$ cite McConnell 1990 (Thms 1.1 and 1.4) and Zhao 1987/88, or restrict §2.4 to $n\ge3$. Correct `NOTE.md` §3.3 accordingly.
- **F5.** Add one sentence: "for constant potentials the class $\{\|T\|=\rho\}$ is a singleton, so this is not evidence for uniformity in $q$." The ledger entry L4 should drop the parenthesis "(and (S) for constant potentials)", or carry this caveat.

## 4. Theorem 3.1 and Corollary 3.2 (Kelvin) — VALID WITH FIXES; novelty claim wrong

**Substitution redone.** Use $|I(a)-I(b)|=|a-b|/(|a-y||b-y|)$ and $|\det DI(w)|=|w-y|^{-2n}$, with $z_i=I(w_i)$ and $x=I(x^*)$. Then:

- $G(z_i,z_{i+1})=G(w_i,w_{i+1})\,|w_i-y|^{n-2}|w_{i+1}-y|^{n-2}$;
- $G(x,z_1)=G(x^*,w_1)\,|x^*-y|^{n-2}|w_1-y|^{n-2}$;
- $G(z_k,y)=c_n|w_k-y|^{n-2}$ and $G(x,y)=c_n|x^*-y|^{n-2}$;
- $q(z_i)dz_i=q^*(w_i)\,|w_i-y|^{4-2n}dw_i$.

Every $|w_i-y|$ appears with total exponent $(n-2)+(n-2)+(4-2n)=0$; this covers the first and last points and the case $k=1$. The factors $c_n|x^*-y|^{n-2}$ cancel. Hence
$$\frac{E^y_x[Y^k]}{k!}=\int G(x^*,w_1)q^*(w_1)G(w_1,w_2)\cdots q^*(w_k)\,dw=\frac{E_{x^*}\big[(\int_0^\infty q^*(B_s)ds)^k\big]}{k!}.$$
Correct.

Numerical check (`kelvin_check.out`), $n=3$, $q=1_{B(0,1)}$, $y=2e_1$, $x=-2e_1$; the inversion maps $B(0,1)$ onto $B(\tfrac43e_1,\tfrac13)$:

| $k$ | conditioned side | Kelvin side |
|---|---|---|
| 1 | $G_2/G=0.3182380$ (equals the closed form $R(2)/2$, §7) | $Gq^*(x^*)=0.3182373$ (quadrature error) |
| 2 | $0.13170\pm0.00007$ (Monte Carlo) | $0.1311\pm0.0007$ (Monte Carlo) |

**Unitarity and intertwining.** Let $U\varphi(w)=|w-y|^{2-n}\varphi(I(w))$.

- $\int(U\varphi)^2q^*dw=\int\varphi^2q\,dz$, which is the same substitution.
- $U$ is onto, with inverse $U^{-1}\psi(z)=|z-y|^{2-n}\psi(I(z))$ (use $|I(w)-y|=|w-y|^{-1}$).
- The intertwining holds **pointwise**: $T_{q^*}U\varphi(w)=|w-y|^{2-n}(T_q\varphi)(I(w))=U T_q\varphi(w)$, because $U\varphi(w')q^*(w')dw'=|z'-y|^{2-n}\varphi(z')q(z')dz'$ and $G(w,w')=G(z,z')|z-y|^{n-2}|z'-y|^{n-2}$.

Hence $\|T_{q^*}\|=\|T_q\|$, including the value $\infty$.

**Side claims.**

- $M_y=\sup_{w\ne y}Gq^*(w)$ equals $\sup_wGq^*$, because $Gq^*$ is superharmonic and so $Gq^*(y)=\lim_{\varepsilon\to0}\text{avg}_{B(y,\varepsilon)}Gq^*$.
- $Gq(z)=E^y_{I(z)}\int_0^\zeta q^*$ is the case $k=1$ with the roles of $q$ and $q^*$ exchanged.
- The path-level remark is correct and classical: inversion maps Brownian motion to the $h$-process with $h=|\cdot-y|^{2-n}$, run with the clock $\int|B_s-y|^{-4}ds$. For a reference covering $\alpha$-stable processes, including $\alpha=2$, see Bogdan–Żak, *On Kelvin transformation*, J. Theoret. Probab. 19 (2006).

**Corollary 3.2.** The equivalence holds with the same $\rho$ and $C$: $p\mapsto q=p^*$ and $z\mapsto x=I(z)$ form a bijection that preserves $\|T\|$, and $(p^*)^*=p$, $I\circ I=\mathrm{id}$.

**FNV Thm 3.1, exact statement** (p. 14):

> Let $(\Omega,\omega)$ be a σ-finite measure space. Suppose that $K$ is a quasi-metric kernel with constant $\kappa$ on $(\Omega,\omega)$, and $T$ is the corresponding integral operator. Then there exists $c=c(\kappa)>0$ such that the minimal positive solution $u_0$ of the equation $u=Tu+1$ satisfies (3.1) $u_0\ge e^{cT1}$. If $\|T\|<1$, then there exists $C=C(\kappa,\|T\|)>0$ such that (3.2) $u_0\le e^{CT1}$.

A quotes it correctly.

- For $K=c_n|x-y|^{2-n}$ and $\omega=p\,dx$, Kac's formula gives $u_0=1+\sum_jT^j1=E_z e^{\int_0^\infty p(B_s)ds}$ and $T1=Gp$.
- $\kappa=2^{n-3}$ (and $\kappa=1$ for $n=3$).
- FNV's proof gives a constant that is uniform over $\|T\|\le\rho$: choose $\alpha\in(1,\rho^{-1})$ and use $\|S\|\le(1-\alpha\rho)^{-1}$.

So (ii) holds with $C=C(n,\rho)$, and by Cor. 3.2 so does (i).

- **F6 (minor gap).** Statement (i) concerns $q\in L^1_{\rm loc}$ (`NOTE.md` §2), so one must check that $p\mapsto p^*$ preserves local integrability at $y$. Add the following. If $\|T_p\|<\infty$, apply the trace inequality, extended from $C_c^\infty$ by Fatou, to the capacitary potential $\varphi_R=\min(1,(R/|z-y|)^{n-2})$. This gives
$$\int_{B(y,1/R)}p^*=\int_{|z-y|>R}|z-y|^{4-2n}p(z)\,dz\le(n-2)|S^{n-1}|\,R^{2-n}\,\|T_p\|<\infty.$$
Away from $y$, $I$ is a diffeomorphism of $\mathbb R^n\setminus\{y\}$ that maps compact sets to compact sets.

**N1 (serious; novelty).** The claim "Cor. 3.2: NEW AS FAR AS WE CAN TELL" is not tenable. Theorem 3.1 and Cor. 3.2 are FNV's modifier calculus, specialised to the modifier $m=G(\cdot,y)$ and made geometric by inversion:

- **FNV p. 19, properties (a)–(e)** for a modifier $m$, with $\tilde K=K/(m\otimes m)$ and $\tilde\omega=m^2\omega$:
  - (a) $\tilde K_j=K_j/(m\otimes m)$;
  - (b) $f\in L^2(\omega)\Rightarrow\tilde f=f/m\in L^2(\tilde\omega)$;
  - (c) $\tilde T^j\tilde f=T^jf/m$;
  - (d) $\tilde T^j1=T^jm/m$;
  - (e) $\|\tilde T\|_{L^2(\tilde\omega)}=\|T\|_{L^2(\omega)}$.
- **FNV pp. 20–21**, credited to Hansen–Netuka, Math. Z. 270 (2012), Prop. 8.1: if $D=1/K$ satisfies the Ptolemy inequality, then $m=K(\cdot,w)$ is a quasi-metric modifier.
- **FNV Cor. 3.4** (p. 20): $u_0=m+\sum_jT^jm\le m\,e^{C(Tm)/m}$.

Take $K=G$ and $m=G(\cdot,y)$. Then $u_0=\sum_{j\ge1}G_j(\cdot,y)=\mathcal G(\cdot,y)$ and $Tm/m=G_2(\cdot,y)/G(\cdot,y)$. So Cor. 3.4 with this modifier is literally (1.8) at the pole $y$, deduced from Thm 3.1 for $(\tilde K,\tilde\omega)$.

For the Newtonian kernel, $\tilde K(z,z')=c_n^{-2}G(Iz,Iz')$ and $\tilde\omega=c_n^2\,I^{-1}_{\#}(q^*dw)$. In other words $(\tilde K,\tilde\omega)$ is $(G,q^*dw)$ transported by $I$. Under this dictionary:

| constructor A | FNV §3 |
|---|---|
| the unitary $U$ | $f\mapsto f/m$, up to $c_n$ and composition with $I$ |
| the norm identity | (e) |
| the moment identity | (a), (d) |

The converse direction is also in FNV. They prove Thm 3.1 from Thm 1.1 by adding a far point (pp. 14–15), which says that the unconditioned problem is a conditioned problem with pole at infinity.

Kelvin-transform reductions are also a standard tool in conditional gauge theory:

- Chen–Song 2002, Prop. 4.3: "Using the Kelvin transform, one can similarly prove…";
- Herbst–Zhao, Duke Math. J. 59 (1989) (sphere at infinity in the Martin boundary);
- Ufuktepe–Zhao, Proc. Amer. Math. Soc. 126 (1998), where the planar 3G is proved via the Kelvin transform.

**Correct tag:** KNOWN in substance (FNV §3 with the Hansen–Netuka modifier, plus the classical Kelvin transform). Present it as a remark with these citations.

## 5. §4: Lemma 4.1, Corollary 4.2, Proposition 4.3 — VALID WITH FIXES

**Lemma 4.1.**

- *Kernel proof.* $\int G_j(y,z)\nu(dz)=T^{j-1}(G\nu)(y)\le\|G\nu\|_\infty T^{j-1}1(y)$, because $T$ preserves positivity. For $j=1$ one needs $G\nu(y)\le\|G\nu\|_\infty$ at the point $y$ itself. This holds even with the Lebesgue essential supremum, because $G\nu$ is superharmonic and so $G\nu(y)$ is the limit of its ball averages.
- *Path proof.* The PCAF exists in the strict sense because $G\nu$ is bounded (Fukushima–Oshima–Takeda, Thm 5.1.6). For $\nu$ a sphere it is simply local time on the sphere. The normalization $E_zL_\infty=G\nu(z)$ agrees with the generator-$\Delta$ convention. The Fubini step and the Markov step are correct.

**Corollary 4.2.** The proof is correct, but **F7** applies: Newton's formula is misprinted. For the normalized surface measure, the correct formula is
$$G\sigma_{y,R}(z)=c_n\max(R,|z-y|)^{2-n},$$
which is constant inside the sphere and Newtonian outside. As printed, $c_n\min(R,|z-y|)^{2-n}$ would be unbounded near $y$, and the next step "$\le c_nR^{2-n}$" would fail. With "max" everything holds. The rest is correct: symmetry of $\mathcal G$, the identity $u_y(z)=\mathcal G(z,y)/G(z,y)$ for every $z\ne y$, and Khasminskii's bound $g\le(1-\theta)^{-1}$.

**Proposition 4.3.** The steps check out:

- the strong Markov property at $\tau$ for $E_x\int_0^\infty e^{A_t}f(X_t)dt$ with $f$ supported near $y$, where $f(X_t)=0$ for $t<\tau$;
- uniform exit distribution from the centre (rotation invariance);
- the disintegration $E_x[e^{A_\tau}\phi(X_\tau)]=\int u^B(x,w)\phi(w)\sigma(dw)$, valid for any version of $u^B$; the essential supremum does not depend on the version;
- $\|G\sigma_{x,r}\|_\infty=c_nr^{2-n}=2^{n-2}G(x,y)$, because $r=|x-y|/2$; the factor $2^{n-2}$ is correct;
- scaling: if $q_\lambda(z)=\lambda^2q(\lambda z+a)$, then $Gq_\lambda(x)=Gq(\lambda x+a)$, so $\theta$ is invariant. Under $X'_s=rX_{s/r^2}+x$ one has $\int_0^{\tau'}q(X')=\int_0^{\tau_1}q_r(X)$, so the boundary conditional gauge of $B(x,r)$ from $x$ becomes that of $B(0,1)$ from $0$. $\Lambda$ is well defined;
- the monotone-convergence extension: $\mathrm{LHS}_j\uparrow\mathrm{LHS}$, and $\mathrm{RHS}_j\le\mathrm{RHS}$ because $\theta_j\le\theta$ and $u^B_j\le u^B$ a.e.

- **F8.** "Assume first $q$ bounded with compact support (then $\mathcal G$ is continuous off the diagonal)" is asserted without proof. It is not elementary when $2^{n-2}\theta\ge1$, because then the Neumann bound $G_j\le(2^{n-2}\theta)^{j-1}G$ diverges. The claim is true (by the CGT on $\mathbb R^n$, Zhao, TAMS 334 (1992)), but neither the truncation nor the continuity is needed.
  - **Fix.** $\mathcal G(x,\cdot)$ and $\mathcal G(w,\cdot)$ are superharmonic on $\mathbb R^n$: they are increasing sums of Newtonian potentials of positive measures, and not $\equiv\infty$ by Lemma 4.1.
  - The strong Markov argument gives $\mathcal G(x,z)=\int u^B(x,w)\mathcal G(w,z)\sigma(dw)$ for a.e. $z$ near $y$.
  - Hence
  $$\mathcal G(x,y)=\lim_{\varepsilon\to0}\text{avg}_{B(y,\varepsilon)}\mathcal G(x,\cdot)\le\operatorname{ess\,sup}u^B\cdot\limsup_{\varepsilon\to0}\int\sigma(dw)\,\text{avg}_{B(y,\varepsilon)}\mathcal G(w,\cdot)\le\operatorname{ess\,sup}u^B\int\mathcal G(w,y)\sigma(dw),$$
  by the mean-value inequality for superharmonic functions. This proves Prop. 4.3 directly, for every $q\ge0$.

**Corollary 4.4.** It is correctly conditional on ML1.

**"Variant" (Harnack).** The chain argument is correct. The constant $3^n$ is **exact**: the supremum of $K(z,w)/K(z',w)$ over $z,z'\in\bar B(z_0,r)$ and $w\in\partial B(z_0,2r)$ equals $3^n$, attained at $z=z_0+r\hat w$, $z'=z_0-r\hat w$ (`constants_check.out`). (A crude separate bound on the two factors would give $\tfrac43\,3^n$; that bound is not sharp.)

**ML1.**

- **F9.** The "Partial" bound uses the boundary 3G only from the point $0$. Khasminskii's lemma for Brownian motion conditioned to exit at $w$ needs $\sup_z\int G_B(z,z')q(z')K(z',w)/K(z,w)\,dz'$ over **all** starting points $z\in B$. **Fix:** use the boundary 3G $G_B(z,z')K(z',w)/K(z,w)\le c_b(|z-z'|^{2-n}+|z'-w|^{2-n})$ for all $z,z'\in B$, which is standard for the ball. The bound $\Lambda\le(1-2c_b\theta)^{-1}$ then follows.
- **F10.** "FNV (via Thm 3.2 for the ball's modifiable kernel)" should read **Cor. 3.5**, the modifiable version. The argument is short:
  - $\|T_B\|\le\theta$;
  - $M_B\le2c_3\theta$ by the free-kernel 3G in the ball;
  - Cor. 3.5 together with Thm 1.1 gives $\mathcal G_B\le e^{C(n,\theta)\,2c_3\theta}G_B$;
  - the resolvent identity for the Poisson kernel then gives $u^B(0,w)=1+\int\mathcal G_B(0,z)q(z)K(z,w)dz/K(0,w)\le1+e^{C\,2c_3\theta}\,2c_b\theta$ for $\sigma$-a.e. $w$, with no boundary limits needed.

  So ML1 is true (analytically), as A says.

## 6. §5 — VALID

**5.1 (Schur test).**

- If $\varphi>0$ and $T\varphi\le\rho\varphi$, Schur's test gives $\|T\|\le\rho$.
- The $\varphi$-process has Green function $G(x,z)\varphi(z)/\varphi(x)$, so Khasminskii gives $\sup E^\varphi e^{A}\le(1-\rho)^{-1}$.
- Converse:
  - $\psi=Gf\in L^2(\omega)$, since $\int(Gf)^2q\le\|T\|\langle f,Gf\rangle<\infty$;
  - $F=\sum_k\rho^{-k}T^k\psi$ converges in $L^2(\omega)$ and $F\ge0$;
  - $\varphi=\psi+\rho^{-1}G(qF)$ equals $F$ $\omega$-a.e., so $G(q\varphi)=G(qF)=\rho(\varphi-\psi)\le\rho\varphi$ **everywhere**;
  - $\varphi\ge Gf>0$, and $\varphi$ is finite q.e. because $qF\,dx$ has finite energy. Correct.
- **F11 (optional precision).** The "obstruction" remark is right up to $\rho$ versus $\rho'$.
  - If $c_1h\le\varphi\le c_2h$ and $G(q\varphi)\le\rho\varphi$, then for every $\rho'>\rho$ the function $C\varphi$ with $C=(c_1(1-\rho/\rho'))^{-1}$ is a supersolution of $u=h+G(qu/\rho')$.
  - Therefore the conditional gauge of $q/\rho'$ is bounded, by $Cc_2$.
  - Conversely, a bounded conditional gauge of $q/\rho$ yields such a $\varphi$ with $\rho$ itself.

**5.2 (energy form).**

- $\langle\mu,G_{k+1}\mu\rangle=\langle f,T^{k-1}f\rangle_\omega$ with $f=G\mu$.
- The trace step $\int(G\mu)^2q\le\|T\|\int|\nabla G\mu|^2$ holds, and needs no approximation argument: by Cauchy–Schwarz for the positive definite kernel $G$, $(\int G\mu\,g\,q)^2=\langle\mu,G(gq)\rangle^2\le\langle\mu,G\mu\rangle\langle g,Tg\rangle_\omega\le\|T\|\langle\mu,G\mu\rangle\|g\|^2_\omega$, and $\langle\mu,G\mu\rangle=\int|\nabla G\mu|^2$.
- The total is $\langle\mu,G\mu\rangle(1+\|T\|/(1-\|T\|))=\langle\mu,G\mu\rangle/(1-\|T\|)$.

**Converse (spectral Jensen step).**

- Take $\mu=\varphi q\,dx$; then $\langle\mu,\mathcal G\mu\rangle=\sum_{j\ge1}\langle\varphi,T^j\varphi\rangle$.
- $\lambda\mapsto\lambda/(1-\lambda)$ is convex and increasing on $[0,1)$. Jensen for the spectral probability measure gives a lower bound $\ge\|\varphi\|^2\bar\lambda/(1-\bar\lambda)$ with $\bar\lambda\ge r-\varepsilon$.
- Comparing with $C\langle\varphi,T\varphi\rangle\le Cr\|\varphi\|^2$ gives $1/(1-r)\le C$.
- If $r\ge1$, the same Jensen bound (termwise, $\int\lambda^jd\nu\ge\bar\lambda^j\|\varphi\|^2$) gives a contradiction.
- One may take $\varphi\ge0$, since $\langle|\varphi|,T|\varphi|\rangle\ge|\langle\varphi,T\varphi\rangle|$.

This is the operator-monotone inversion $A\ge cB>0\Rightarrow A^{-1}\le c^{-1}B^{-1}$, which is known (as A says).

## 7. §6 — VALID

**6.1, rerun.** `code_A/ratio_M_theta.py`, rerun unchanged (`rerun_A.out`), reproduces every number in A's text. Max over axis pairs: $x_1=-0.7304$, $y_1=0.7304$, ratio $1.26163$.

**Independent closed form** (`prolate_ratio.py`). Use prolate spheroidal coordinates with foci $x,y$ (centre $m$, half focal distance $a$). The integrand becomes $|x-y|\,dz/(|x-z||z-y|)=2a^2\,d\xi\,d\eta\,d\phi$, so
$$R=\frac{I}{2\pi}=2a^2\cdot\operatorname{Area}\{(\xi,\eta)\in[1,\infty)\times[-1,1]:\ m^2+2ma\xi\eta+a^2(\xi^2+\eta^2-1)\le1\}.$$
For symmetric pairs $x=-se_1$, $y=se_1$:
$$R(s)=2s+2(1+s^2)\arctan s-4s^2\quad(s\le1),\qquad R(s)=2(1+s^2)\arctan(1/s)-2s\quad(s\ge1).$$
Consequences:

- $R(1)=\pi-2$ exactly, which A observed "to 5 digits".
- $R(2)=10\arctan\tfrac12-4=0.636476$.
- $R(0.1)=0.361331$, $R(0.4)=1.042775$, $R(0.6)=1.229941$, $R(0.7)=1.259963$, $R(0.8)=1.253150$.
- The maximum over **all** axis pairs is attained at the symmetric pair $s^*=0.730360$, the root of $1+s\arctan s=2s$, with $R(s^*)=1.261626$ and $1/R(s^*)=0.792628$. A Nelder–Mead search from five starts and 300 random pairs agree.

All of A's values are confirmed. The closed form turns L9 into an elementary **proved** statement: $M/\theta\ge R(s^*)>1.26$.

Caveat on wording: "Khasminskii for $P^y$ fails" means only that the sufficient condition $M<1$ fails.

**6.2, estimate by estimate.**

- $G_H=c_n|x-z|^{2-n}\varphi(t)$ follows from $|x-\bar z|^2=|x-z|^2+4x_nz_n$, and $a_n\min(1,t)\le\varphi\le b_n\min(1,t)$.
- The balls $B_k$ are disjoint, since $B_{k+1}$ lies in heights $[\tfrac38,\tfrac58]s_k$ and $B_k$ in $[\tfrac34,\tfrac54]s_k$.
- (i), the bound on $\theta_H$:
  - one ball contributes $\le b\,s_k^{-2}\cdot\frac{(s_k/4)^2}{2(n-2)}=\frac{b}{32(n-2)}$;
  - if $s_k\ge4r$: $|x-z|\ge s_k/2$ and $G_H\le Cx_nz_n|x-z|^{-n}$, so the contribution is $\le Cb\,r/s_k$, and the dyadic sum is $\le Cb/2$;
  - if $s_k\le r/4$: $|x-z|\ge r/2$, so the contribution is $\le Cb(s_k/r)^{n-2}$, a geometric sum;
  - at most 4 dyadic $s_k$ lie in $(r/4,4r)$.
- (ii), the lower bound on $E^y_xY$:
  - for $z\in B_k$ with $k\le K$: $|x-z|\in[s_k/4,1.78s_k]$, $t\ge3s_K/(32s_k)$, $G_H(z,y)\ge cs_k$, $G_H(x,y)\le Cs_K$;
  - hence the conditioned density is $\ge c's_k^{2-n}$, and $E^y_xY\ge c''bK$.
- **F12 (typo).** "the term of $B_k$ is $\le1/(32(n-2))$" should read "$\le b/(32(n-2))$".
- The ball case is only sketched. It works with $G_B\asymp|x-z|^{2-n}\min(1,\delta_x\delta_z/|x-z|^2)$, but it should be written out if L10 keeps the tag [proved] for the ball.

**Numerical confirmation** (`halfspace_example.py`, $n=3$, $b=1$):

- $\theta_H$ is computed **exactly** via $G_H1_B(x)=\Phi_B(x)-\Phi_B(\bar x)$, where $\Phi_B$ is the Newton potential of a uniform ball. Over 4429 candidate points, $\sup\theta_H\approx0.0455$.
- $E^y_xY$ at $x=\tfrac{s_K}2e_3$, $y=e_3$, by Gauss quadrature on each ball:

| $K$ | 1 | 4 | 8 | 12 | 16 |
|---|---|---|---|---|---|
| $E^y_xY$, sum over $k\le K$ | 0.0164 | 0.0488 | 0.0894 | 0.1300 | 0.1707 |

The increment is about $0.0102$ per step: linear growth, so $M_H=\infty$ while $\theta_H\le0.046\,b$.

## 8. Novelty assessment

| claim | A's verdict | audit verdict |
|---|---|---|
| Lemma R; Cor. 2.2(a)(b) | known technique; the remark NEW (immediate) | **KNOWN / folklore.** (a) is the resolvent identity $\mathcal G=G+G(q\mathcal G)$ (Chen–Song 2002, Thm 3.3, (22)) bounded through $\sup u$. (b) is the standard Khasminskii moment bound $E_xA^k\le k!\,E_xA\,(\sup E A)^{k-1}$, applied to $P^y$. No novelty should be claimed (**N2**). |
| Cor. 2.2(c) | NEW (immediate) | Immediate. Acceptable as an "observation", not a result. |
| Thm K′, (2.1) | known in substance | **Agree.** (2.1) and $M\le2^{n-2}\theta$ are FNV p. 16 (proof of Thm 3.2) with $\kappa=2^{n-3}$. Khasminskii for conditioned Brownian motion under small conditional Kato norm: Zhao 1983 (balls); Chen–Song 2002 (the CGT as the gauge theorem for the conditioned process). |
| §2.4 | deduction NEW (immediate) | Immediate. The constant-potential part is vacuous (F5). |
| Thm 3.1 / Cor. 3.2 | Cor. 3.2 NEW | **KNOWN in substance (N1, serious):** FNV §3, (a)–(e) and Cor. 3.4 with the Hansen–Netuka modifier $m=G(\cdot,y)$, plus the classical Kelvin transform (Bogdan–Żak 2006; Kelvin reductions in Herbst–Zhao 1989, Chen–Song 2002 Prop. 4.3, Ufuktepe–Zhao 1998). |
| Lemma 4.1 | known type | **Agree** (one line: $T^{j}(G\nu)\le\|G\nu\|_\infty T^j1$). |
| Cor. 4.2, Prop. 4.3, Cor. 4.4 | NEW | **New as far as I can tell, but elementary** (Lemma 4.1 + Newton + strong Markov). Cor. 4.4 is conditional on ML1, which A itself places at the level of a scale-invariant Harnack inequality. Do not present these as progress on (1.10) (**N3**). |
| 5.1, 5.2 | KNOWN | **Agree.** |
| 6.1 | numerical | Now an exact closed form (§7). Trivial. |
| 6.2 | phenomenon known in spirit; example NEW | **Phenomenon KNOWN** (**N4**). Chen–Song 2002, Prop. 4.4 characterises the conditional Kato class $S_\infty$ on the half-space by the $\delta$-weighted potential $\int(y_1/x_1)G_D(x,y)|q(y)|dy$, which A's $q$ makes unbounded while $G_Hq$ stays bounded. The $\delta$-weighted 3G is Kalton–Verbitsky 1999 and Chen–Song (33). The 3G norm $a_q=\sup_{x,y}\int G_DG_D/G_D\,|q|$ (that is, $M$) versus Green-boundedness is a standard theme of the "Kato class $K(D)$" literature (Mâagli–Zribi 2005; Zeddini–Sari 2022; the survey cited above). The explicit dyadic example appears new but is elementary. |

**Searches behind this table** (in addition to A's own):

- full text of FNV §3;
- full text of Chen–Song 2002 and McConnell 1990;
- Chung 1985; Zhao 1983 (abstract);
- the Cranston and Williams survey essays;
- web searches on "Kelvin transform" with "conditional gauge" / "inversion" / "Schrödinger" / "$|x|^{-4}V(x/|x|^2)$";
- web searches on the CFZ 3G and CGT hypotheses, on Chung–Zhao theorem numbers, and on the Mâagli–Zribi and Zeddini Kato classes.

None of the works seen, including FNV's citing works as screened in `NOTE.md` §3.5, gives a probabilistic proof of (1.10). The openness of N174 is unaffected.

**Bottom line on novelty.** Constructor A contains no new theorem of substance. Its useful content is organisational:

- the bounded-regime equivalence "(S) $\iff\sup u<\infty$" (immediate);
- the reduction Prop. 4.3 → ML1 (new as far as I can tell, elementary);
- the half-space example locating the unbounded regime already under Kato smallness (the phenomenon is known).

## 9. Fix list (all minor and fully specified; N1 is a novelty correction)

| fix | place | change |
|---|---|---|
| F1 | §2.3 | Write the K′ condition as $2c_3\sup_x\int_D|x-z|^{2-n}q(z)dz<1$ (drop $c_n$), or normalise the 3G with $c_n|\cdot|^{2-n}$. |
| F2 | §2.3 | Add CFZ 1988 (Lipschitz, $n\ge3$), Zhao 1986 ($C^{1,1}$), McConnell 1990 Thm 1.1 ($n=2$, $G_D$ plus a constant). Note that for $n=3$ equality holds on all of $[x,y]$. |
| F3 | §2.4 | "gauge theorem" → "spectral criterion: Chung–Zhao 1995, Thm 4.19; Aizenman–Simon 1982, Thm A.4.1". |
| F4 | §2.4, `NOTE.md` §3.3 | Zhao 1983 is the Kato-class gauge theorem (Thm 7 there) plus boundary-pole conditional gauge in balls under smallness. The CGT is CFZ 1988. For $n=2$ cite McConnell 1990 Thms 1.1 and 1.4 (and Zhao 1987/88), or restrict to $n\ge3$. |
| F5 | §2.4, ledger L4 | State that the constant-potential class with given $\|T\|$ is a singleton, so there is no uniformity content. |
| F6 | §3, Cor. 3.2 | Add the $L^1_{\rm loc}$ preservation line: $\int_{B(y,1/R)}p^*\le(n-2)|S^{n-1}|R^{2-n}\|T_p\|$. |
| F7 | §4, Cor. 4.2 | $G\sigma_{y,R}=c_n\max(R,|\cdot-y|)^{2-n}$ (not min). |
| F8 | §4, Prop. 4.3 | Replace "q bounded with compact support ⇒ $\mathcal G$ continuous" by the superharmonic mean-value argument of §5 above. This also makes the truncation unnecessary. |
| F9 | §7, ML1 "Partial" | Use the boundary 3G from every starting point $z\in B$. |
| F10 | §7, ML1 "Evidence" | "Thm 3.2" → "Cor. 3.5"; give the three-line argument of §5 above. |
| F11 (optional) | §5.1 | "bounded conditional gauge of $q/\rho$" → "of $q/\rho'$ for every $\rho'>\rho$" (with $\rho$ in the converse). |
| F12 | §6.2 (i) | "$\le1/(32(n-2))$" → "$\le b/(32(n-2))$". |
| N1 | §0, §3, §8 | Retag Cor. 3.2 as KNOWN in substance (FNV §3 with the Hansen–Netuka modifier $G(\cdot,y)$, plus classical Kelvin) and add the citations. |
| N2–N4 | §8 | Downgrade as in the table of §8. |

Suggested ledger changes in `NOTE.md`:

- **L5**: keep [proved], with the novelty corrected.
- **L9**: can become [proved], with the closed form $R(s)$ of §7.
- **L4**: [proved, citing CGT] after F3–F5.
- **L1–L3, L6–L8, L10**: [proved] confirmed, L10 for the half-space; the ball needs a written proof.

## Appendix. Scratch code (`code_hostile_A/`)

| script | output | what it checks |
|---|---|---|
| `rerun_ratio_M_theta_A.py` (copy of A's script) | `rerun_A.out` | reproduces A's §6.1 numbers exactly |
| `prolate_ratio.py` | `prolate_ratio.out` | exact prolate-spheroidal reduction, closed form $R(s)$, maximum over axis pairs $1.261626$ at $s^*=0.730360$ |
| `halfspace_example.py` | `halfspace_example.out` | Example 6.2 for $n=3$: exact $\theta_H$ (sup $\approx0.0455b$); $E^y_xY$ linear in $K$ (slope $\approx0.0102b$) |
| `kelvin_check.py` | `kelvin_check.out` | Theorem 3.1 for $k=1$ (quadrature) and $k=2$ (Monte Carlo) |
| `constants_check.py` | `constants_check.out` | 3G constant $2^{n-3}$ attained at the midpoint ($n=3..6$); Poisson-kernel ratio supremum exactly $3^n$ ($n=2,3,4$) |
