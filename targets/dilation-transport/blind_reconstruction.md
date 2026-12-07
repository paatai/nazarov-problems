# Blind reconstruction — target `dilation-transport` (level 1)

**Role.** Blind reconstructor, **level 1**: only the hypotheses and the claimed conclusions stated in the task message were used.

**Blindness record.** I read `targets/ROLES.md`, `problems/N104-*/problem.tex` and `problems/N105-*/problem.tex`. I did not open, list or grep any other file of `targets/dilation-transport/`, and I did not read `STATE.md`, `PROGRESS.md` or the git history. I needed no literature for the proofs below, and I consulted none. Scratch code is in `/tmp/blind`; small copies are in `targets/dilation-transport/code_blind/`.

**Verdicts (details in §4).**
- **T1: VALID (reconstructed).** A complete transport proof is given in §1. It uses no rearrangement and no localization, and it uses κ-concavity only through the convexity of the two monotone model maps \(\mu\to\nu_\kappa\).
- **P7: VALID (reconstructed).** An explicit construction is given in §2, with all verifications, for every \(\delta\in(0,1)\).

---

## 0. Notation and conventions

- \(K=(a_K,b_K)\) with \(-\infty\le a_K<b_K\le\infty\). \(\mu\) is a \(\kappa\)-concave probability measure on \(K\) with a positive density \(p\) on \(K\) (as in the setting).
- \(F(x)=\mu((a_K,x))\) and \(R(x)=\mu((x,b_K))=1-F(x)\). By convention \(F(a_K)=0\), \(R(a_K)=1\), \(F(b_K)=1\), \(R(b_K)=0\). Write \(|\cdot|\) for Lebesgue measure and \(B:=K\setminus A\).
- **Power means.** For \(\theta\in[0,1]\) and \(X,Y\ge 0\):
  - \(M_\kappa(X,Y;\theta)=(\theta X^\kappa+(1-\theta)Y^\kappa)^{1/\kappa}\) for \(\kappa\ne0\);
  - \(M_0(X,Y;\theta)=X^\theta Y^{1-\theta}\);
  - for \(\kappa\le 0\), \(M_\kappa(X,Y;\theta):=0\) if \(XY=0\).

  \(M_\kappa\) is positively 1-homogeneous: \(M_\kappa(\lambda X,\lambda Y;\theta)=\lambda M_\kappa(X,Y;\theta)\).
- \(\Phi(s):=M_\kappa(s,1;\delta)=(\delta s^\kappa+1-\delta)^{1/\kappa}\) (and \(\Phi(s)=s^\delta\) for \(\kappa=0\)). This is the right-hand side of T1.
- \(L(g):=1-\Phi(1-g)\) for \(0\le g<1\).
- **Model.** \(c_\kappa=1/\kappa\) for \(\kappa>0\) and \(c_\kappa=\infty\) for \(\kappa\le0\).
  - Tail: \(\tau_\kappa(u):=\nu_\kappa((u,c_\kappa))=(1-\kappa u)^{1/\kappa}\), or \(e^{-u}\) for \(\kappa=0\), on \([0,c_\kappa)\).
  - Density: \(\rho_\kappa(u)=(1-\kappa u)^{1/\kappa-1}\), or \(e^{-u}\). It is positive and **nonincreasing** on \((0,c_\kappa)\) for every \(\kappa\le1\); for \(\kappa=1\) it is constant equal to 1 on \((0,1)\).
  - Since \(\tau_\kappa^\kappa=1-\kappa u\) (or \(\log\tau_0=-u\)) is affine,
  \[
  \tau_\kappa\big((1-\theta)u+\theta v\big)=M_\kappa\big(\tau_\kappa(v),\tau_\kappa(u);\theta\big),\qquad u,v\in[0,c_\kappa),\ \theta\in[0,1].\tag{0.1}
  \]

## 1. Claim T1

**Theorem (T1).** Let \(\kappa\in(-\infty,1]\), let \(\mu\) be \(\kappa\)-concave on \(K\), let \(A\subset K\) be Borel, \(\delta\in(0,1)\), and suppose \(\mu(A_\delta)>0\). Then \(\mu(A)\ge\Phi(\mu(A_\delta))\).

### 1.1 Elementary facts

**Lemma 1.**
- (a) \(\Phi\) is increasing and concave on \((0,1]\), with \(\Phi(1)=1\).
- (b) \(L\) is nondecreasing and convex on \([0,1)\), with \(L(0)=0\). Hence \(L\) is superadditive: \(\sum_j L(g_j)\le L(\sum_j g_j)\) for every countable family \(g_j\ge0\) with \(\sum_j g_j<1\).

*Proof.* (a) For \(\kappa=0\), \(\Phi(s)=s^\delta\). For \(\kappa\neq0\),
\[\Phi'(s)=\delta s^{\kappa-1}\Phi(s)^{1-\kappa}=\delta\,(\Phi(s)/s)^{1-\kappa},\qquad \Phi(s)/s=\big(\delta+(1-\delta)s^{-\kappa}\big)^{1/\kappa}.\]
The ratio \(\Phi(s)/s\) is nonincreasing in \(s\). For \(\kappa>0\) the base decreases and the exponent is positive; for \(\kappa<0\) the base increases and the exponent is negative. Since \(1-\kappa\ge0\), \(\Phi'\) is positive and nonincreasing.

(b) The first part follows from (a). Let \(a,b\ge0\) with \(0<a+b<1\). Convexity and \(L(0)=0\) give \(L(a)\le\frac{a}{a+b}L(a+b)\) and \(L(b)\le\frac{b}{a+b}L(a+b)\); add the two. Induction gives finite sums. For countable sums, \(\sum_{j\le n}L(g_j)\le L(\sum_{j\le n}g_j)\le L(\sum_j g_j)\) because \(L\) is nondecreasing. \(\square\)

### 1.2 The monotone model maps (the only use of κ-concavity)

**Lemma 2.** Put \(S_+:=\tau_\kappa^{-1}\circ R\) and \(S_-:=\tau_\kappa^{-1}\circ F\), both maps \(K\to(0,c_\kappa)\).
- (i) \(S_+\) is an increasing homeomorphism of \(K\) onto \((0,c_\kappa)\), \(S_-\) is a decreasing one, and \((S_\pm)_\#\mu=\nu_\kappa\).
- (ii) **\(S_+\) and \(S_-\) are convex.**
- (iii) \(T:=S_+^{-1}:(0,c_\kappa)\to K\) is increasing and **concave**, and \(T_\#\nu_\kappa=\mu\). Its left derivative \(T'_-\) is finite, positive and nonincreasing on \((0,c_\kappa)\).

*Proof.* (i) \(R:K\to(0,1)\) is a decreasing homeomorphism, because the density is positive and there are no atoms. \(\tau_\kappa:[0,c_\kappa)\to(0,1]\) is also a decreasing homeomorphism. Moreover \(\nu_\kappa((S_+(x),c_\kappa))=R(x)=\mu(\{S_+>S_+(x)\})\). So the Borel probability measures \((S_+)_\#\mu\) and \(\nu_\kappa\) agree on all half-lines, hence coincide. The same argument works for \(S_-\).

(ii) Let \(x,y\in K\) and \(t\in(0,1)\). Apply \(\kappa\)-concavity to the half-lines \((x,b_K)\) and \((y,b_K)\). Their Minkowski combination is \((tx+(1-t)y,\,b_K)\), so
\[R(tx+(1-t)y)\ \ge\ M_\kappa(R(x),R(y);t).\tag{1.1}\]
Recall \(\tau_\kappa^{-1}(r)=(1-r^\kappa)/\kappa\) for \(\kappa\ne0\) and \(-\log r\) for \(\kappa=0\).
- \(\kappa\in(0,1]\): (1.1) says \(R^\kappa\) is concave, so \(S_+=(1-R^\kappa)/\kappa\) is convex.
- \(\kappa=0\): \(\log R\) is concave, so \(S_+=-\log R\) is convex.
- \(\kappa<0\): raising (1.1) to the power \(\kappa<0\) reverses it. So \(R^\kappa\) is convex, and \(S_+=(R^\kappa-1)/|\kappa|\) is convex.

The left half-lines \((a_K,x)\) give the same conclusions for \(F\) and \(S_-\).

(iii) The inverse of an increasing convex homeomorphism between open intervals is increasing and concave. Concavity makes \(T'_-\) finite on the open interval and nonincreasing. It is also positive: if \(T'_-(b)=0\), then \(T'_+\le0\) on \([b,c_\kappa)\), so \(T\) would be nonincreasing there, which contradicts strict monotonicity. \(\square\)

*Remark (density form of the hypothesis).* Suppose one takes the density condition as the definition: \(p^{\kappa/(1-\kappa)}\) concave, \(\log p\) concave, or \(p^{\kappa/(1-\kappa)}\) convex. Then (1.1) for half-lines is the one-dimensional Borell–Brascamp–Lieb inequality, which applies since \(\alpha=\kappa/(1-\kappa)\ge-1\).

*Sketch.* All means below have weights \(1-\theta\) on index 0 and \(\theta\) on index 1, and \(x_\theta=(1-\theta)x_0+\theta x_1\). For \(x_0<x_1\), define the increasing \(C^1\) maps \(m_i:(0,1)\to(x_i,b_K)\) by \(\mu((x_i,m_i(s)))=sR(x_i)\), and put \(m_\theta=(1-\theta)m_0+\theta m_1\), which maps into \((x_\theta,b_K)\). Then
\[R(x_\theta)\ge\int_0^1p(m_\theta)\,m_\theta'\,ds,\qquad p(m_\theta)\ge M_\alpha(p(m_0),p(m_1)),\qquad m_\theta'=M_1\big(R(x_0)/p(m_0),\,R(x_1)/p(m_1)\big).\]
The generalized Hölder inequality \(M_\alpha(a_0,a_1)\,M_1(c_0/a_0,c_1/a_1)\ge M_\kappa(c_0,c_1)\) (same weights) then gives (1.1). The task's setting states the two definitions as equivalent (Borell's characterization), so the proof below uses the measure inequality directly.

### 1.3 Transfer lemma (weighted one-sided sparsity implies Lebesgue one-sided sparsity)

**Lemma 3.** Let \(u_0<b\) and \(\delta\in(0,1)\). Let \(w:(u_0,b]\to(0,\infty)\) be nonincreasing and bounded on \([v,b]\) for every \(v\in(u_0,b)\). Let \(\varphi:(u_0,b)\to[0,1]\) be measurable (for instance \(\varphi=1_E\)) and assume
\[\int_v^b \varphi\,w\ \le\ \delta\int_v^b w\qquad\text{for every } v\in(u_0,b).\tag{1.2}\]
Then \(\int_v^b\varphi\le\delta(b-v)\) for every \(v\in(u_0,b)\). In particular \(\int_{u_0}^b\varphi\le\delta(b-u_0)\).

*Proof.* Let \(f:=\varphi-\delta\) and \(H(v):=\int_v^b f\). \(H\) is continuous on \((u_0,b]\) with \(H(b)=0\). Suppose \(H(v_0)>0\) for some \(v_0\in(u_0,b)\), and let \(v^*\) be a maximum point of \(H\) on \([v_0,b]\). Then \(M:=H(v^*)>0\), so \(v^*<b\).

For \(\lambda>0\), the set \(U_\lambda:=\{t\in(v^*,b):w(t)>w(b)+\lambda\}\) is an initial segment of \((v^*,b)\), because \(w\) is nonincreasing; let \(c_\lambda\in[v^*,b]\) be its right end. Fubini applies, since \(|f|\le1\) and \(\int_0^\infty|U_\lambda|\,d\lambda=\int_{v^*}^b(w-w(b))<\infty\). The layer-cake formula gives
\[\int_{v^*}^b f\,w = w(b)\int_{v^*}^b f+\int_0^\infty\!\!\int_{U_\lambda}f\,dt\,d\lambda = w(b)M+\int_0^\infty\big(H(v^*)-H(c_\lambda)\big)\,d\lambda\ \ge\ w(b)M>0,\]
because \(H(c_\lambda)\le M\). This contradicts (1.2) at \(v=v^*\). Finally let \(v\downarrow u_0\). \(\square\)

*The direction of monotonicity matters.* The weight must be heavier far from the anchor \(b\). For an increasing weight the lemma fails. Example: \(u_0=0\), \(b=2\), \(\delta=\tfrac12\), \(w=0.1\) on \((0,1)\), \(w=1\) on \([1,2]\), \(E=(0,1.05)\). Condition (1.2) holds on each of the ranges \(v\ge1.05\), \(1\le v<1.05\) and \(v<1\) (checked by hand), yet \(|E|=1.05>\delta\cdot 2\). The LP check in §3 confirms this numerically.

### 1.4 Bathtub

**Lemma 4.** Let \(\rho\ge0\) be nonincreasing on \((u_0,c)\), and let \(\varphi:(u_0,c)\to[0,1]\) be measurable with \(\int\varphi\le\ell\le c-u_0\). Then \(\int\varphi\rho\le\int_{u_0}^{u_0+\ell}\rho\).

*Proof.* Let \(\ell'=\int\varphi\), \(I_0=(u_0,u_0+\ell')\) and \(\lambda:=\inf_{I_0}\rho\ge\sup_{(u_0+\ell',c)}\rho\). Then \(\int_{I_0^c}\varphi=\int_{I_0}(1-\varphi)\), so
\[\int\varphi\rho-\int_{I_0}\rho=\int_{I_0^c}\varphi\rho-\int_{I_0}(1-\varphi)\rho\le\lambda\Big(\int_{I_0^c}\varphi-\int_{I_0}(1-\varphi)\Big)=0.\]
Finally \(\ell'\le\ell\) and \(\rho\ge0\). \(\square\)

### 1.5 One-sided piece: transfer of the model's equality case

**Proposition 5.** Let \(a_K\le\gamma<\beta<b_K\) (the value \(\gamma=a_K\) is allowed). Let \(B'\subset(\gamma,\beta)\) be Borel with
\[|B'\cap(s,\beta)|\le\delta(\beta-s)\qquad\text{for every }s\in(\gamma,\beta)\qquad\text{(right anchor }\beta).\tag{1.3}\]
Then
\[\mu(B')\ \le\ R(\gamma)-M_\kappa\big(R(\beta),R(\gamma);\delta\big).\tag{1.4}\]
*Mirror statement.* Let \(a_K<\alpha<\gamma\le b_K\) and let \(B''\subset(\alpha,\gamma)\) be Borel with \(|B''\cap(\alpha,s)|\le\delta(s-\alpha)\) for all \(s\in(\alpha,\gamma)\). Then
\[\mu(B'')\le F(\gamma)-M_\kappa(F(\alpha),F(\gamma);\delta).\tag{1.5}\]

*Proof.*
1. **Model coordinates.** Put \(u_0:=S_+(\gamma)\) (with \(u_0:=0\) if \(\gamma=a_K\)) and \(b:=S_+(\beta)\in(u_0,c_\kappa)\). Let \(E:=S_+(B')=T^{-1}(B')\subset(u_0,b)\), which is Borel.
2. **Change of variables.** Fix \(v\in(u_0,b)\) and put \(s:=T(v)\in(\gamma,\beta)\). On \([v,b]\), \(T\) is increasing and Lipschitz, being concave on an open interval. Hence \(|T(Z)|=\int_Z T'_-\) for every Borel \(Z\subset[v,b]\): \(Z\mapsto|T(Z)|\) is the Lebesgue–Stieltjes measure of the absolutely continuous \(T\), and \(T'=T'_-\) a.e. Since \(B'\cap(s,\beta)=T(E\cap(v,b))\) and \((s,\beta)=T((v,b))\), condition (1.3) reads \(\int_{E\cap(v,b)}T'_-\le\delta\int_v^bT'_-\). This is (1.2) with \(w=T'_-\), which is positive, nonincreasing and bounded on each \([v,b]\) by Lemma 2(iii).
3. **Transfer.** Lemma 3 gives \(|E|\le\delta(b-u_0)\).
4. **Bathtub.** Since \(T_\#\nu_\kappa=\mu\), we have \(\mu(B')=\nu_\kappa(E)\). Lemma 4 with \(\rho=\rho_\kappa\) gives \(\mu(B')\le\nu_\kappa\big((u_0,\,(1-\delta)u_0+\delta b)\big)\).
5. **Model identity.** By (0.1), with \(\tau_\kappa(u_0)=R(\gamma)\) and \(\tau_\kappa(b)=R(\beta)\),
\[\nu_\kappa\big((u_0,(1-\delta)u_0+\delta b)\big)=\tau_\kappa(u_0)-\tau_\kappa\big((1-\delta)u_0+\delta b\big)=R(\gamma)-M_\kappa(R(\beta),R(\gamma);\delta).\]
6. **Mirror.** Apply the above to the reflected measure \(\check\mu:=\mu\circ(-\,\cdot)\) on \(-K\), with the set \(-B''\) and the anchor \(-\alpha\). \(\check\mu\) is \(\kappa\)-concave because \(-(tX+(1-t)Y)=t(-X)+(1-t)(-Y)\), and its right tail is \(F(-\,\cdot)\). Equivalently, run the same argument with \(S_-\). \(\square\)

*Equivalent form: an end gap of a restricted measure.* \(\mu_\gamma:=\mu|_{(\gamma,b_K)}/R(\gamma)\) is \(\kappa\)-concave on \((\gamma,b_K)\), and its increasing model map \(\tau_\kappa^{-1}(R/R(\gamma))\) is an affine function of \(S_+\): it equals \((S_+-S_+(\gamma))/R(\gamma)^\kappa\) for \(\kappa\ne0\), and \(S_+-S_+(\gamma)\) for \(\kappa=0\). So (1.4) is exactly the end-gap case \(\gamma=a_K\) of (1.4) for \(\mu_\gamma\), rescaled by \(R(\gamma)\): \(R(\gamma)\big(1-\Phi(R(\beta)/R(\gamma))\big)=R(\gamma)-M_\kappa(R(\beta),R(\gamma);\delta)\). In this sense every gap is handled through end gaps only.

*Meaning.* For \(\gamma=a_K\), (1.4) reads \(\mu(B')\le1-\Phi(R(\beta))=L(\mu((a_K,\beta)))\). Equality holds for \(\mu=\nu_\kappa\) and \(B'=(0,\delta b)\), which is exactly the model equality case \(A=(a,c_\kappa)\), \(A_\delta=[a/\delta,c_\kappa)\), \(b=a/\delta\). So Proposition 5 transports the model's equality configuration to \(\mu\) through the concave monotone map \(T\). Lemma 3 is where concavity of \(T\), i.e. \(\kappa\)-concavity of \(\mu\), is consumed.

### 1.6 Closed core and gaps

**Lemma 6.** Let \(G:=\{x\in K:\ |A\cap\Delta|\ge(1-\delta)|\Delta|\ \text{for every interval }\Delta\subset K\text{ with }x\in\Delta\}\).
- (i) \(A_\delta=A\cap G\).
- (ii) \(G\) is relatively closed in \(K\).
- (iii) \(|G\setminus A|=0\). Hence \(\mu(G)=\mu(A_\delta)\) and \(\mu(B\cap G)=0\).
- (iv) \(K\setminus G\) is a disjoint union of countably many open intervals \(I_j=(\alpha_j,\beta_j)\), the *gaps*. Each \(\alpha_j\) lies in \(G\cup\{a_K\}\) and each \(\beta_j\) in \(G\cup\{b_K\}\). If \(G\ne\emptyset\), no gap equals \(K\).
- (v) If \(\alpha\in G\), then \(|B\cap[\alpha,s)|\le\delta(s-\alpha)\) for all \(s\in(\alpha,b_K)\), and \(|B\cap(s,\alpha]|\le\delta(\alpha-s)\) for all \(s\in(a_K,\alpha)\).

*Proof.*
- (i) This is the definition.
- (ii) Let \(x_n\in G\) with \(x_n\to x\in K\), and let \(\Delta\subset K\) be an interval containing \(x\).
  - If \(x\) is interior to \(\Delta\), then \(x_n\in\Delta\) for large \(n\).
  - If \(x\) is an endpoint of a nondegenerate \(\Delta\), say the left one, put \(\Delta_\varepsilon:=\Delta\cup(x-\varepsilon,x]\subset K\) (possible since \(K\) is open). Then \(x_n\in\Delta_\varepsilon\) eventually, so \(|A\cap\Delta_\varepsilon|\ge(1-\delta)|\Delta_\varepsilon|\). Since \(|\Delta_\varepsilon\setminus\Delta|=\varepsilon\to0\), the inequality passes to \(\Delta\); this also works when \(|\Delta|=\infty\).
  - Degenerate \(\Delta\) are trivial.
- (iii) If \(x\in G\), then \(|A\cap(x-r,x+r)|\ge2(1-\delta)r\) for all small \(r\). By the Lebesgue density theorem, a.e. point of \(K\setminus A\) has density \(0\) for \(A\). So \(G\setminus A\) is null, and \(\mu\ll\) Lebesgue.
- (iv) \(K\setminus G\) is open. An endpoint of a component that lies in \(K\) cannot lie in the open set \(K\setminus G\).
- (v) Apply the defining property at \(\alpha\) to the bounded intervals \([\alpha,s)\) and \((s,\alpha]\), and use \(|B\cap\Delta|=|\Delta|-|A\cap\Delta|\). \(\square\)

### 1.7 One gap

**Proposition 7.** Assume \(G\neq\emptyset\) and let \(I=(\alpha,\beta)\) be a gap. Then \(\mu(B\cap I)\le L(\mu(I))\).

*Proof.* Let \(x:=F(\alpha)\) and \(y:=R(\beta)\). Then \(x=0\) iff \(\alpha=a_K\), \(y=0\) iff \(\beta=b_K\), and \(x+y=1-\mu(I)\in(0,1]\).

**Split point.** Let \(t:=x/(x+y)\). Since \(x+y\le1\), we have \(x\le t\le1-y\). So there is \(\gamma\in[\alpha,\beta]\) with \(F(\gamma)=t\) and \(R(\gamma)=y/(x+y)\); take \(\gamma=\alpha\) if \(x=0\) and \(\gamma=\beta\) if \(y=0\).

The pieces are nondegenerate. Since \(\mu(I)>0\) we have \(x+y<1\). Hence if \(x>0\) then \(t>x\), so \(\gamma>\alpha\); and if \(y>0\) then \(1-t-y=y(1-x-y)/(x+y)>0\), so \(\gamma<\beta\).

By Lemma 6(iv,v), the piece \(B\cap(\alpha,\gamma)\) satisfies the hypothesis of (1.5) with left anchor \(\alpha\in G\); the piece is empty if \(x=0\). Likewise \(B\cap(\gamma,\beta)\) satisfies (1.3) with right anchor \(\beta\in G\); it is empty if \(y=0\). Proposition 5 and the 1-homogeneity of \(M_\kappa\) then give
\[\mu(B\cap I)\le\big[t-M_\kappa(x,t;\delta)\big]+\big[(1-t)-M_\kappa(y,1-t;\delta)\big] =1-\tfrac{x}{x+y}M_\kappa(x+y,1;\delta)-\tfrac{y}{x+y}M_\kappa(x+y,1;\delta)=1-\Phi(1-\mu(I)),\]
which is \(L(\mu(I))\). This uses \((x,t)=\frac{x}{x+y}(x+y,1)\) and \((y,1-t)=\frac{y}{x+y}(x+y,1)\). When \(x=0\) the first bracket is \(0-M_\kappa(0,0)=0\), and symmetrically when \(y=0\). \(\square\)

*Remark (the split is optimal).* \(M_\kappa(\cdot,\cdot;\delta)\) is concave and 1-homogeneous on \([0,\infty)^2\) for \(\kappa\le1\), hence superadditive. So every split \(t\) gives \(M_\kappa(x,t)+M_\kappa(y,1-t)\le\Phi(x+y)\), i.e. a bound \(\ge L(\mu(I))\). Equality holds at \(t=x/(x+y)\); for \(\kappa<1\) only there, while for \(\kappa=1\) every \(t\) works because \(M_1\) is linear. In words: the best two-sided transport bound for an interior gap is exactly the end-gap (model) value of the same mass. This remark is not needed for the proof.

### 1.8 Proof of T1

By Lemma 6(iii), \(\mu(G)=\mu(A_\delta)>0\), so \(G\neq\emptyset\) and \(\mu(B)=\sum_j\mu(B\cap I_j)\). By Proposition 7 and Lemma 1(b),
\[\mu(B)\le\sum_jL(\mu(I_j))\le L\Big(\sum_j\mu(I_j)\Big)=L(1-\mu(G)),\]
since \(\sum_j\mu(I_j)=1-\mu(G)<1\). Hence \(\mu(A)=1-\mu(B)\ge\Phi(\mu(G))=\Phi(\mu(A_\delta))\). \(\blacksquare\)

### 1.9 Remarks on T1

1. **Use of the hypotheses.**
   - \(\kappa\)-concavity enters only through Lemma 2(ii): the monotone transports \(\nu_\kappa\to\mu\) are concave, and so are their mirror images. It is used only for pairs of half-lines, via (1.1) and its left analogue.
   - Only part of the \(\delta\)-property is used. At each gap endpoint lying in \(K\), we need the one-sided inequalities for the bounded intervals \([\alpha,s)\) and \((s,\beta]\) that lie inside the closure of that gap.
   - There is no rearrangement and no localization.
   - The proof works verbatim with \(1_B\) replaced by any measurable \(\varphi:K\to[0,1]\) (fractional sets). This is what the LP experiments in §3 test.
2. **By-product (not audited).** The proof gives T1 for every probability measure with positive density on \(K\) whose two tails \(R\) and \(F\) satisfy (1.1) and its left analogue. For \(\kappa=0\), this means: the survival function and the distribution function are both log-concave. This class is strictly larger than the log-concave measures. Example [numerical]: \(p\propto e^{-x^2/2}(1+0.005\cos30x)\) on \((-3,3)\) has \(\max(\log p)''\approx3.5>0\), but \(\max(\log F)''=\max(\log R)''\approx-0.014<0\) on a grid of spacing \(10^{-5}\). For this \(p\), the per-gap LP of §3 shows no violation. This remark is not part of the verdict.
3. **Sharpness.** Equality holds for \(\mu=\nu_\kappa\) and \(A=(a,c_\kappa)\): a single end gap, with equality in Proposition 5 and in Lemma 1(b).
4. **Why the full one-sided condition is needed.** Lemma 3 needs (1.2) for **every** \(v\), i.e. (1.3) for every \(s\in(\gamma,\beta)\). P7 shows that the weaker family of conditions along a plan's own segments is not enough.

---

## 2. Claim P7 (obstruction)

**Setting.** \(\kappa=0\), \(K=(-\infty,0)\), \(\mu(dx)=e^x\,dx\), \(\delta\in(0,1)\), \(m\in(0,1)\), \(C=[\log m,0)\), so \(\mu(C)=1-m\). The increasing map pushing \(\mu|_C/(1-m)\) onto \(\mu\) is determined by \(e^{T(x)}=(e^x-m)/(1-m)\), i.e. \(T(x)=\log\frac{e^x-m}{1-m}\), with \(T(x)<x\) on \((\log m,0)\).

**Claim.** For every \(\delta\in(0,1)\) there are \(m\in(0,1)\) and a Borel set \(B\subset(-\infty,\log m)\) (a countable union of intervals) with the following properties: \(A:=K\setminus B\supset C\); \(|A\cap[T(x),x]|\ge(1-\delta)(x-T(x))\) for every \(x\in(\log m,0)\); and \(\mu(A)<\mu(C)^\delta\).

### 2.1 Reduction to one variable

Write \(B=\log m-B':=\{\log m-z:\ z\in B'\}\) with \(B'\subset(0,\infty)\). Put \(h_m(y):=y+\log(1+(1-m)e^{-y})\) for \(y\ge0\).

**Change of variable.** For \(y>0\) let \(x_y:=\log m+\log(1+(1-m)e^{-y})\). Then:
- \(x_y\in(\log m,0)\), because \(m(1+(1-m)e^{-y})<m(2-m)<1\);
- \(e^{x_y}-m=m(1-m)e^{-y}\), so \(T(x_y)=\log m-y\);
- \(x_y-T(x_y)=h_m(y)\).

**Which segments matter.** Every \(x\in(\log m,0)\) with \(T(x)<\log m\) equals \(x_y\) for \(y=\log m-T(x)\). If \(T(x)\ge\log m\), then \([T(x),x]\subset C\subset A\) and the condition holds trivially. For \(x=x_y\), \(B\cap[T(x),x]=B\cap[\log m-y,\log m)\), whose measure is \(|B'\cap(0,y]|\). Since \(|A\cap J|+|B\cap J|=|J|\) for every segment \(J\), the segment condition for all \(x\in(\log m,0)\) is equivalent to
\[|B'\cap(0,y]|\le\delta\,h_m(y)\qquad\text{for every }y>0.\tag{2.1}\]

**Masses.** \(\mu(B)=\int_Be^x\,dx=m\int_{B'}e^{-z}\,dz\). So \(\mu(A)<\mu(C)^\delta\) is equivalent to
\[m\int_{B'}e^{-z}\,dz>1-(1-m)^\delta.\tag{2.2}\]

### 2.2 Construction

**Facts about \(h_m\).** \(h_m(0)=\log(2-m)>0\) and \(h_m'(y)=\frac1{1+(1-m)e^{-y}}\in(0,1)\).

**The prefix length \(y_0\).** Let \(y_0=y_0(m,\delta)>0\) be the unique root of \((1-\delta)y=\delta\log(1+(1-m)e^{-y})\). The left side increases from \(0\) and the right side decreases and is positive, so the root is unique, and \(y\le\delta h_m(y)\iff y\le y_0\). In particular \(y_0=\delta h_m(y_0)\).

**The comb.** Fix \(\tau>0\). Put \(c_j:=y_0+j\tau\) for \(j\ge0\) and \(r_j:=\delta\big(h_m(c_j)-h_m(c_{j-1})\big)\in(0,\delta\tau)\) for \(j\ge1\). Define
\[B':=(0,y_0]\ \cup\ \bigcup_{j\ge1}(c_j-r_j,\,c_j].\]
Inside the cell \((c_{j-1},c_j]\), the set \(B'\) is the right-hand sub-interval of length \(r_j\). This is a "lagging comb" realising the fractional density \(\delta h_m'\) on \((y_0,\infty)\).

### 2.3 Verification of (2.1)

First, \(|B'\cap(0,c_j]|=y_0+\sum_{i\le j}r_i=\delta h_m(y_0)+\delta(h_m(c_j)-h_m(c_0))=\delta h_m(c_j)\). Now take \(y>0\):
- **\(y\in(0,y_0]\):** \(|B'\cap(0,y]|=y\le\delta h_m(y)\) by the choice of \(y_0\).
- **\(y\in[c_{j-1},c_j-r_j]\):** \(|B'\cap(0,y]|=\delta h_m(c_{j-1})\le\delta h_m(y)\), because \(h_m\) is increasing.
- **\(y\in[c_j-r_j,c_j]\):** \(|B'\cap(0,y]|=\delta h_m(c_j)-(c_j-y)\le\delta h_m(y)\), because \(\delta(h_m(c_j)-h_m(y))\le\delta(c_j-y)\le c_j-y\) (\(h_m\) is 1-Lipschitz).

These cases cover all \(y>0\). (Condition (2.1) holds with equality at every \(c_j\).)

### 2.4 Mass estimate

Since \(e^{-c_j}\ge e^{-\tau}e^{-z}\) for \(z\ge c_{j-1}\),
\[\int_{B'}e^{-z}dz\ \ge\ (1-e^{-y_0})+\sum_{j\ge1}r_je^{-c_j}\ \ge\ (1-e^{-y_0})+e^{-\tau}\delta\int_{y_0}^\infty h_m'(z)e^{-z}dz\ \ge\ e^{-\tau}c_0(m),\]
where
\[c_0(m):=(1-e^{-y_0})+\delta\int_{y_0}^\infty h_m'e^{-z}dz.\]
**Closed form.** Substituting \(v=e^{-z}\) and using the definition of \(y_0\),
\[c_0(m)=1-e^{-y_0}+\frac{(1-\delta)y_0}{1-m}.\]
**Lower bound.** With \(M^*(z):=\min(z,\delta h_m(z))\), integration by parts (\(M^*\) is Lipschitz, \(M^*(0)=0\)) gives
\[c_0(m)=\int_0^\infty M^{*\prime}e^{-z}dz=\int_0^\infty M^*(z)e^{-z}dz=\delta+\int_0^\infty D_m(z)e^{-z}dz,\qquad D_m(z):=\min\big((1-\delta)z,\ \delta\log(1+(1-m)e^{-z})\big)\ge0.\]
For \(m\le\tfrac12\) and \(v=e^{-z}\le1\), we have \(\log(1+(1-m)v)\ge\log(1+v/2)\ge v/2-v^2/8\ge\tfrac38v\). So for \(z\in[0,1]\), \(D_m(z)\ge\min\big((1-\delta)z,\tfrac{3\delta}{8e}\big)\ge\min\big(1-\delta,\tfrac{3\delta}{8e}\big)z\). Hence
\[c_0(m)-\delta\ \ge\ \varepsilon_\delta:=\Big(1-\frac2e\Big)\min\Big\{1-\delta,\ \frac{3\delta}{8e}\Big\}>0\qquad(0<m\le\tfrac12).\]

### 2.5 Choice of parameters and conclusion

**Upper bound for the right side of (2.2).** Taylor's formula for \((1-m)^\delta\), with \((1-\xi)^{\delta-2}\le4\) for \(\xi\le\tfrac12\), gives
\[1-(1-m)^\delta\le\delta m+2\delta(1-\delta)m^2\qquad(0<m\le\tfrac12).\]
**Parameters.** Choose
\[m:=\min\Big\{\tfrac12,\ \frac{\varepsilon_\delta}{8\delta(1-\delta)}\Big\},\qquad \tau:=\frac{\varepsilon_\delta}{2(\delta+\varepsilon_\delta)}.\]
Then \(2\delta(1-\delta)m\le\varepsilon_\delta/4\). Also \(e^{-\tau}\ge\frac{\delta+\varepsilon_\delta/2}{\delta+\varepsilon_\delta}\), because \(\log(1+x)\ge x/(1+x)\) with \(x=\frac{\varepsilon_\delta/2}{\delta+\varepsilon_\delta/2}\). Therefore
\[\mu(B)\ \ge\ m e^{-\tau}(\delta+\varepsilon_\delta)\ \ge\ m(\delta+\varepsilon_\delta/2)\ >\ m(\delta+\varepsilon_\delta/4)\ \ge\ \delta m+2\delta(1-\delta)m^2\ \ge\ 1-(1-m)^\delta.\]
This is (2.2), i.e. \(\mu(A)<(1-m)^\delta=\mu(C)^\delta\). Together with §2.3, which gives the segment condition for every \(x\in(\log m,0)\), this proves P7. \(\blacksquare\)

### 2.6 Remarks on P7

- **The mechanism.** Every plan segment \([T(x),x]\) that meets \(B\) also contains the piece \([\log m,x]\subset C\). Its length \(\log(1+(1-m)e^{-y})\) is a "free credit" of good set. The greedy profile \(\min(y,\delta h_m(y))\) spends this credit near \(\log m\). That is the heavy end of \(\mu|_{(-\infty,\log m)}\), and the result is an excess of order \(m\,(c_0(m)-\delta)\) over \(\delta m\approx L(m)\).
- **Consistency with T1.** In the constructed \(A\), the point \(\log m\notin A_\delta\): the interval \((\log m-y_0,\log m]\subset B\) has \(|B\cap\cdot|=y_0>\delta y_0\). So \(C\not\subset A_\delta\), as T1 requires.
- **P7 does not affect T1.** The proof in §1 uses the full one-sided condition at the anchor, not only the plan's segments.

---

## 3. Numerical evidence (evidence only, not proof)

The code is in `/tmp/blind` (copies in `code_blind/`).

**(a) Per-gap bound (Proposition 7) by LP.** I used the fractional relaxation: \(\varphi\in[0,1]\) constant on each cell. Constraints at cell edges are exact for such \(\varphi\), because both sides are affine in the free endpoint inside a cell, so every LP point is a genuine fractional configuration. I maximised \(\mu(B\cap I)\) under the left- and right-anchor constraints of a gap \(I\).
- **Coverage:** 10 values of κ (1, 0.75, 0.5, 0.25, 0.1, 0, −0.2, −0.5, −1, −3), with random κ-concave densities on \((0,1)\), random end and interior gaps, and random δ; 200 cells.
- **Result:** \(\max(\mathrm{LP}-L(\mu(I)))=5.6\cdot10^{-16}\), i.e. no violation.
- **One-sided pieces** (Proposition 5, right anchor only, arbitrary \(\gamma\)): \(\max(\mathrm{LP}-\text{bound})=3.8\cdot10^{-15}\).
- **Model check:** for \(\nu_\kappa\) with \(\kappa=0.25,0.5,1\), the LP for end gaps equals \(L\) to \(\le3\cdot10^{-10}\) (the equality case).
- **Tightness:** interior gaps are typically strict, with median relative slack 3–11%. They are tight for \(\kappa=1\), and nearly tight only when \(L\approx1\) (very peaked densities).

**(b) Lemma 3 by LP.** Maximise \(\int\varphi\) under (1.2):
- with a **nonincreasing** weight, the optimum equals \(\delta\). Over 40 trials with three weight families (`tl_precise.py`), \(\max_v\big(|E\cap(v,b)|/(b-v)\big)-\delta\le1.4\cdot10^{-15}\) for every optimizer and every suffix;
- with the **reversed (increasing)** weight, the optimum is far above \(\delta\) (e.g. 0.91 vs \(\delta=0.69\)). So the monotonicity direction is essential.

**(c) P7 construction.** I checked it directly on the plan segments \([T(x),x]\) (\(10^5\) values of \(x\)) and in the reduced variable (\(2\cdot10^5\) values of \(y\) plus all interval endpoints).

| δ | m | τ | μ(C)^δ − μ(A) | max over y of (\|B'∩(0,y]\| − δh) |
|---|---|---|---|---|
| 0.02 | 0.00465 | 0.0176 | 3.5e-05 | 1.6e-12 |
| 0.10 | 0.00506 | 0.0176 | 1.8e-04 | 1.0e-13 |
| 0.30 | 0.00651 | 0.0176 | 5.9e-04 | 6.7e-15 |
| 0.50 | 0.00911 | 0.0176 | 1.1e-03 | 1.9e-12 |
| 0.70 | 0.01519 | 0.0176 | 1.8e-03 | 4.9e-12 |
| 0.90 | 0.03670 | 0.0143 | 2.3e-03 | 6.1e-12 |
| 0.98 | 0.03370 | 0.0027 | 5.6e-04 | 2.7e-11 |

- The parameters \((m,\tau)\) are the explicit ones from §2.5.
- The last column is floating-point rounding: (2.1) is tight at every \(c_j\) by construction.
- Larger margins appear with non-explicit \(m\). For example \(\delta=0.5\), \(m=0.3\) gives \(\mu(A)=0.8202<\mu(C)^\delta=0.8367\).
- In every case \(c_0(m)-\delta\ge\varepsilon_\delta\) numerically; e.g. \(0.122\ge0.018\) at \(\delta=0.5\).

**(d) End-to-end check of T1** (`full_check.py`).
- **Setup:** \(B\) is a union of grid cells: end intervals, random intervals and combs. The closed core \(G\) is computed exactly at nodes via prefix-min and suffix-max of \(D(z)=|B\cap(0,z)|-\delta z\). This is exact for unions of cells, since extreme values of a piecewise-linear function occur at nodes.
- **Coverage:** 307 nontrivial random cases (\(\mu(G)>0\)) over 7 values of κ.
- **Result:** \(\min\big(\mu(A)-\Phi(\mu(A_\delta))\big)=-1.1\cdot10^{-16}\). The equality cases are the uniform measure with an end gap.

**(e) By-product probe** (`byproduct.py`): see §1.9(2).

**(f) Algebraic identities** (`identities.py`). Over 20,000 random draws of (κ, δ, u, v, θ, x, y), with κ ranging from −10 to 1:
- the model identity (0.1) holds to relative error \(4.7\cdot10^{-14}\);
- the split identity \([t-M_\kappa(x,t;\delta)]+[(1-t)-M_\kappa(y,1-t;\delta)]=1-\Phi(x+y)\) at \(t=x/(x+y)\) holds to absolute error \(2.9\cdot10^{-15}\).

---

## 4. Verdicts (level 1)

**T1: VALID (reconstructed, level 1).** The complete proof is in §1. Its mechanism:
- the closed core \(G\) of \(A_\delta\) and its gaps;
- a per-gap bound \(\mu(B\cap I)\le L(\mu(I))\), summed by superadditivity of the convex function \(L(g)=1-\Phi(1-g)\);
- an interior gap is split at \(\gamma\) with \(F(\gamma):R(\gamma)=F(\alpha):R(\beta)\);
- each one-sided piece is handled by the increasing (resp. decreasing) monotone map to \(\nu_\kappa\), which is convex by κ-concavity on half-lines, plus the weighted-to-Lebesgue sparsity transfer (Lemma 3, weight \(T'_-\) nonincreasing) and a bathtub step with the nonincreasing model density;
- the identity (0.1) and the 1-homogeneity of \(M_\kappa\) make the two piece bounds add up exactly to the end-gap (model) value.

There is no rearrangement and no localization. No step is missing.

**P7: VALID (reconstructed, level 1).** §2 gives an explicit set: the greedy prefix \((\log m-y_0,\log m)\) plus a lagging comb of density \(\delta h_m'\) further left, with explicit \(m,\tau\) for every δ. It is verified rigorously, and the numerics in §3(c) confirm it.

**Comparison with the written proof.** Not performed: strict blindness forbids reading the target's files. The coordinator should compare the mechanism above with the written one. Points worth comparing:
1. how interior gaps are handled (here: the split point \(F(\gamma)=F(\alpha)/(F(\alpha)+R(\beta))\) and homogeneity);
2. which part of the δ-property is used (here: only one-sided conditions inside each gap's closure);
3. whether the transfer lemma's monotone direction matches (here the weight \(T'_-\) is nonincreasing as one approaches the anchor, i.e. heavier far from the anchor);
4. the measure-zero step \(|G\setminus A|=0\).
