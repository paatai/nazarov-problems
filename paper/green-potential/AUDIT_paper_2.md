# Paper audit 2 — paper/green-potential

Auditor: paper auditor 2 (of two, independent). Started 2026-12-07 07:55 UTC.
Audited version: `main.tex` md5 383f2998ae9acf7055572f369b8f9257, `main.pdf` md5 d8672b881952f4331906b05aed772bfd (18 pp.).
Scratch code: `code_audit2/` (single-threaded).

Status of this file: **complete**. Verdict: **PASS WITH MINOR REVISIONS** (R1, R2: wording about the source; optional O1–O7).
Blind checks: items 5, 7, 8 and 9 are all **VALID**.

---

## Part I. Blind derivations (written before reading the paper's proofs)

Procedure: for items 5, 7, 8, 9 of `STATUS.md` I read only the statements in `main.tex` (and the definitions they
use), derived each claim myself, and wrote the derivation below before opening the corresponding proof. The only proofs I had
seen at this point were those of Lemmas 2.1–2.3 and 2.5 (standard) and, by accident while paging, Prop. 4.2 (auditor 1's item 2,
irrelevant to my items).

Notation as in the paper: \(m(r)=(\log(e/r))^{-1/2}\), \(\nu([1-r,1))=m(r)\), \(w=w_0+|1+t|^2/4\), \(v=|1-t|^2/4\);
\(\alpha=\log2/\log3\), \(c_0=3^{-6}\), \(s_k=(2/9)^k\), \(C_F=4/(1-\alpha)\).

### B5. Lemmas 5.2–5.3

**5.2(a).** \(\int P_\rho\,dm=1\), so \(\|w_0\|_1=\nu([0,1))=1\) and \(\int|1+t|^2/4\,dm=\frac12\): \(\|w\|_1=\frac32\).
For \(\rho\le\frac12\), \(P_\rho(t)\ge(1-\rho)/(1+\rho)\ge\frac13\); hence \(w\ge w_0\ge\frac13\nu([0,\frac12))=\frac13(1-m(\frac12))=c_1\approx0.0772\).
For the bound on \(|1-t|^2w\): with \(c=\cos\theta\), \(|1-t|^2P_\rho(t)=(2-2c)(1-\rho^2)/(1+\rho^2-2\rho c)\), whose \(c\)-derivative has the sign of
\(-2(1-\rho)^2<0\); the maximum is at \(c=-1\) and equals \(4(1-\rho)/(1+\rho)\le4\). Also \(|1-t|^2|1+t|^2/4=|1-t^2|^2/4\le1\).
So \(\Lambda\le5\) (in fact \(\Lambda\le4+1\), and numerically \(\sup\approx4\)). Lemma 5.1 gives
\(\|H\|\le\frac12(\sqrt5+2\sqrt{3/2})=\frac12(\sqrt5+\sqrt6)=2.3428<\frac52\). **Agrees with the statement.**

**5.2(b).** \(P_\rho(t)=\operatorname{Re}\frac{1+\rho t}{1-\rho t}\), so its Poisson extension is
\(\operatorname{Re}\frac{1+\rho z}{1-\rho z}=\frac{1-\rho^2|z|^2}{|1-\rho z|^2}=u_\rho(z)\); \(\frac{|1\pm t|^2}4=\frac{1\pm\operatorname{Re}t}2\).
For \(u=\operatorname{Re}F\), \(u'=F'/2\): \(u_\rho'=\rho/(1-\rho z)^2\), and the linear terms give \(\pm\frac14\). Differentiation under
\(d\nu\) is justified by \(|\rho/(1-\rho z)^2|\le(1-|z|)^{-2}\). **Agrees.**

**5.3.** \(\zeta=1-re^{i\alpha}\), \(0<r\le\frac12\), \(|\alpha|\le\pi/6\).
(a) \(1-|\zeta|^2=2r\cos\alpha-r^2\ge r(\sqrt3-\frac12)\ge r\); \(1-|\zeta|\ge(1-|\zeta|^2)/2\ge r/2\); \(P(\zeta,1)=(1-|\zeta|^2)/r^2\ge1/r\).
(b) \(v(\zeta)=\frac12r\cos\alpha\in[\frac{\sqrt3}4r,\frac r2]\).
(c) \(1-\rho\zeta=(1-\rho)+\rho re^{i\alpha}\) lies in the cone spanned by \(1\) and \(e^{i\alpha}\), so
\(|\arg(1-\rho\zeta)^{-2}|\le\pi/3\) and \(\operatorname{Re}(1-\rho\zeta)^{-2}\ge\frac12|1-\rho\zeta|^{-2}>0\) for every \(\rho\). For
\(\rho\in[1-r,1)\): \(\rho\ge\frac12\), \(|1-\rho\zeta|\le(1-\rho)+\rho r\le2r\), so the integrand is \(\ge\frac12\cdot\frac12\cdot\frac1{4r^2}=\frac1{16r^2}\), and
\(\operatorname{Re}w'\ge\nu([1-r,1))/(16r^2)=m(r)/(16r^2)\) (the other terms, including \(\frac14\), are \(\ge0\)).
(d) \(u_\rho(\zeta)\le|1+\rho\zeta|/|1-\rho\zeta|\le2/\operatorname{Re}(1-\rho\zeta)\) and
\(\operatorname{Re}(1-\rho\zeta)=(1-\rho)+\rho r\cos\alpha\ge\min(1,\frac{\sqrt3}2r)=\frac{\sqrt3}2r\) (linear in \(\rho\)); so
\(w(\zeta)\le\frac4{\sqrt3\,r}+1\le\frac{4/\sqrt3+1/2}{r}<\frac{2.81}r\le\frac5r\).
(e) \(K=\frac14G(|w'|)\). Integrate over \(\{\eta=1-r'e^{i\beta}: r\le r'\le2r,\ |\beta|\le\pi/6\}\subset S\) (this needs \(2r\le\frac12\), i.e.
\(r\le\frac14\)). There \(|w'(\eta)|\ge m(r')/(16r'^2)\ge m(r)/(64r^2)\); by (2.1),
\(G(\zeta,\eta)\ge\frac{(1-|\zeta|^2)(1-|\eta|^2)}{2|1-\bar\zeta\eta|^2}\ge\frac{r\cdot r}{2(3r)^2}=\frac1{18}\), since
\(|1-\bar\zeta\eta|\le|1-\bar\zeta|+|1-\eta|\le3r\); the area is \(\frac\pi3\cdot\frac{(2r)^2-r^2}2=\frac{\pi r^2}2\). Hence
\(K(\zeta)\ge\frac14\cdot\frac1{18}\cdot\frac{m(r)}{64r^2}\cdot\frac{\pi r^2}2=\frac{\pi}{9216}m(r)\). **Exactly \(c_K=\pi/9216\).**

Consequences used in Theorem 5.4 (checked for consistency): on \(S\), \(w(\eta)\ge\int_{[1-r',1)}u_\rho\,d\nu\ge m(r')/(4r')\)
(as \(1-\rho^2|\eta|^2\ge1-|\eta|^2\ge r'\) and \(|1-\rho\eta|\le2r'\)); with \(G(z,\eta)\ge(1-|z|^2)r'/16\) on \(S\) and \(\int_0m^2dr/r=\infty\),
(i)–(iv) all follow (for (i), (iv) by Fatou as \(x\to1\) with the kernel \(\frac{1-|\eta|^2}{|1-x\eta|^2}\to P(\eta,1)\ge1/r'\)).

**Blind verdict B5: VALID.**

### B7. Corollary 5.6

\(w_n\le w\) on \(\T\) (restricting \(\nu\)), so \(|1-t|^2w_n\le5\) and \(\|w_n\|_1\le\frac32\); Lemma 5.1 gives \(\|H\|<\frac52\).
\(P_\rho\le(1+\rho)/(1-\rho)\le2n\) for \(\rho\le1-\frac1n\), so \(w_n\le2n+1\) and \(v\le1\): bounded.
(8.2): \(w_n(\zeta)\uparrow w(\zeta)\) pointwise on \(\D\) (monotone in the measure), so \(G(|v'|^2w_n)(x)\uparrow G(|v'|^2w)(x)\) by monotone
convergence; Theorem 5.4(i) gives \(x\) with \(G(|v'|^2w)(x)/v(x)>2C\), and then the ratio for \(w_n\) exceeds \(C\) for large \(n\).
(8.3): \(w_n'\to w'\) pointwise on \(\D\) (dominated convergence in \(\rho\)); Fatou gives
\(\liminf_nG(|w_n'|^2v)(z)\ge G(|w'|^2v)(z)=\infty\) while \(w_n(z)\le w(z)<\infty\). The best constants are finite for each \(n\) by
Proposition 4.1 (bounded weights), and tend to \(\infty\).

**Blind verdict B7: VALID** (relies on Theorem 5.4(i), (ii), checked above).

### B8. The (8.4) route

**Lemma 6.1 (zero lemma).** \((\Hl\omega)'=-\int d\omega/(x-y)^2<0\) on a gap \(G=(a,b)\). At \(a^+\) the positive part
\(\int_{y\le a}d\omega/(x-y)\to\int d\omega/(a-y)=\infty\) (since \(\omega([a-3^{-j},a])=2^{-j}\) for large \(j\)), while the rest stays bounded;
symmetrically \(-\infty\) at \(b^-\). Hence exactly one zero. Quantitative part: let \(g=|G|=3^{-k-1}\), \(Q=[a-g,b+g]\), \(x=a+\theta g\),
\(0<\theta\le3^{-6}\). Split \(\omega=\omega|_Q+\omega|_{E\setminus Q}\).
Far part: by (K1), \(\operatorname{dist}(x,E\setminus Q)\ge g+3g=4g\), so by the tail bound of (G1) it is at most
\(C_F(4g)^{\alpha-1}=C_F4^{\alpha-1}\frac32(\frac32)^k\le9.75(\frac32)^k\).
Local part: by self-similarity \(\Hl(\omega|_Q)(x)=(\frac32)^k\Hl\omega(u)\), \(u=\frac13+\theta/3\), and \(\Hl\omega\) decreases on
\((\frac13,\frac23)\), so for \(\theta\le3^{-6}\) it is \(\ge\Hl\omega(\frac13+3^{-7})\ge\sum_{j\ge0}\frac{2^{-j-2}}{3^{-7}+3^{-j-1}}-\frac{1/2}{1/3-3^{-7}}
\ge25.15-1.51\) (the rings \([\frac13-3^{-j-1},\frac13-3^{-j-2})\) carry mass \(2^{-j-2}\) at distance \(\le3^{-j-1}\)).
So \(\Hl\omega(x)\ge(\frac32)^k(23.6-9.75)>0\) for \(0<x-a\le3^{-6}g\), and symmetrically \(<0\) near \(b\). Hence
\(\operatorname{dist}(z,\R\setminus G)>3^{-6}|G|\). (Numbers: `code_audit2/blind_numbers.py`.) **c₀ = 3⁻⁶ confirmed, with margin.**

**(G1).** An interval of length \(<3^{-k}\) meets at most one Cantor interval of generation \(k\) (distinct ones are separated by a
gap of length \(\ge3^{-k}\)); with \(3^{-k-1}\le2t<3^{-k}\) this gives \(\omega(B(y,t))\le2^{-k}\le2^{1+\alpha}t^\alpha<4t^\alpha\) (and \(\le1\le4t^\alpha\) for
\(t\ge\frac12\)). Layer cake: \(\int_{|x-y|\ge t}\frac{d\omega}{|x-y|}\le\int_0^{1/t}4\lambda^{-\alpha}d\lambda=\frac4{1-\alpha}t^{\alpha-1}\).
For \(\zeta=\xi+i\eta\): \(|x-\zeta|^2\ge\max(R^2,(x-\xi)^2)\) on \(E\), so the integral is \(\le R^{-2}\) and, by layer cake,
\(\le\int_0^{R^{-2}}4\lambda^{-\alpha/2}d\lambda=\frac8{2-\alpha}R^{\alpha-2}\). **Agrees.**

**(G2).** Since \(\sigma(Q)=\frac95(2/9)^\ell=\frac95|Q|^{2-\alpha}\) for a Cantor interval of generation \(\ell\). If \(t\ge\operatorname{dist}(y,E)\), \(B=B(y,t)\)
contains a point of \(E\), so every atom \(z\in B\) has \(c_03^{-k(z)-1}\le\delta_z\le2t\), i.e. \(3^{-k(z)}\le6t/c_0\). Let \(\ell_0\) be the least
\(k\ge0\) with \(3^{-k}\le6t/c_0\). If \(\ell_0\ge1\), \(3^{-\ell_0}>2t/c_0>2t=|B|\), so \(B\) meets at most one Cantor interval of generation \(\ell_0\),
which contains all atoms of \(B\). So \(\sigma(B)\le\frac95(6t/c_0)^{2-\alpha}\) — half the stated \(C_\sigma\). **Agrees (with a factor 2 to spare).**

**(G3).** For \(x\in E\) in the generation-\(k\) interval \(I_x\): its own atom is at distance \(\ge c_03^{-k-1}\), contributing \(\le3c_0^{-1}(\frac23)^k\);
the \(2^{k-j-1}\) atoms whose interval branches off at generation \(j<k\) are at distance \(\ge3^{-j-1}\), contributing
\(\le(\frac49)^k\sum_{j<k}(\frac32)^{j+1}\le3(\frac23)^k\). Total \(\le3(1+c_0^{-1})(\frac23)^k\). **Agrees.**

**(G4).** For \(z\in Z_k\): atoms inside \(Q_z\) other than \(z\) (mass \(\frac45(2/9)^k\), distance \(\ge c_03^{-k-1}\)) give \(\frac{36}{5c_0^2}2^k\); for each
ancestor generation \(j<k\), the ancestor's atom (distance \(\ge\delta\ge c_03^{-j-1}\)) and the sibling subtree (mass \(\frac95(2/9)^{j+1}\), distance
\(\ge3^{-j-1}\)) give \(2^j(\frac9{c_0^2}+\frac{18}5)\). Sum \(\le2^k(\frac{81}{5c_0^2}+\frac{18}5)\le\frac{99}{5c_0^2}2^k\). **Exactly \(C_3\).**

**Prop. 6.4, \(A_2\).** For \(I\) with centre \(c\), length \(\ell\), and \(\zeta=c+i\ell\): \(|x-\zeta|^2\le2(\ell^2+\operatorname{dist}(x,I)^2)\), so
\(P(\mu,I)\le2\ell\int d\mu/|x-\zeta|^2\). With \(R=\max(\ell,\operatorname{dist}(c,E))\): \(\int d\omega/|x-\zeta|^2\le\frac8{2-\alpha}R^{\alpha-2}\) (G1);
\(\int_{|x-c|\ge R}d\sigma/|x-c|^2\le\frac2\alpha C_\sigma R^{-\alpha}\) (G2 and layer cake, all radii \(\ge R\ge\operatorname{dist}(c,E)\)) and
\(\int_{|x-c|<R}d\sigma/|x-\zeta|^2\le C_\sigma R^{2-\alpha}\ell^{-2}\). Hence
\(P(\sigma,I)P(\omega,I)\le4\cdot\frac8{2-\alpha}C_\sigma(\frac2\alpha\frac{\ell^2}{R^2}+1)\le\frac{32}{2-\alpha}(\frac2\alpha+1)C_\sigma\le\frac{32C'}{2-\alpha}\).
**Agrees (my constant is smaller).**

**Prop. 6.4, testing (my proof).**
(T1) Let \(k_0\) be the least generation of an atom in \(I\). By (K2) \(I\cap E\) lies in one Cantor interval of generation \(k_0\), so
\(\omega(I)\le2^{-k_0}\), and \(\sigma(I)\ge s_{k_0}\). For \(x\in I\cap E\), \(|H_{\epsilon,\delta}(\one_I\sigma)(x)|\le\sum_{k\ge k_0}\sum_{Z_k}s_z/|x-z|\le9(1+c_0^{-1})(\frac23)^{k_0}\) by (G3).
So the left side is \(\le81(1+c_0^{-1})^2(\frac49)^{k_0}2^{-k_0}\le81(1+c_0^{-1})^2\sigma(I)\), for every truncation. **Agrees with the first entry of \(\mathscr T^2\).**
(T2) Key cancellation: for an atom \(z\) and \(r>0\), \(\Phi_z(r)=\int_{|y-z|<r}\frac{d\omega(y)}{y-z}=-\int_{|y-z|\ge r}\frac{d\omega(y)}{y-z}\), so
\(|\Phi_z(r)|\le C_Fr^{\alpha-1}\), and \(\Phi_z(\delta_z)=0\). For a full Cantor interval \(P\) of generation \(g\) and an atom \(z\in P\):
\(H_{\epsilon,\delta}(\one_P\omega)(z)=H_{\epsilon,\delta}\omega(z)-H_{\epsilon,\delta}(\one_{E\setminus P}\omega)(z)\), the second term is \(\le C_F|P|^{\alpha-1}\) by (K1), and
\(|H_{\epsilon,\delta}\omega(z)|\le C_F\delta^{\alpha-1}\one_{\delta_z<\delta}+C_F\epsilon^{\alpha-1}\one_{\delta_z<\epsilon}\). Atoms of \(P\) with \(\delta_z<\delta\) have
\(c_03^{-k-1}<\delta\); with \(K\) the least such generation, their \(\sigma\)-mass is \(\le\frac952^{-g}(\frac49)^K\) and \(\delta^{2\alpha-2}<c_0^{2\alpha-2}(\frac94)^{K+1}\), so
\(\sum_{z\in P,\delta_z<\delta}s_z\delta^{2\alpha-2}\le\frac{81}{20}c_0^{-2(1-\alpha)}2^{-g}\) (same for \(\epsilon\)). Hence
\(\sum_{z\in P}s_z|H_{\epsilon,\delta}(\one_P\omega)(z)|^2\le3C_F^2(\frac95+\frac{81}{10}c_0^{-2(1-\alpha)})\,\omega(P)\) — the term
\(\frac{81}{20}C_F^2c_0^{-2(1-\alpha)}\) of \(C_\Sigma\) appears here.
General \(I\): with \(z_0\) the atom of least generation \(k_0\) in \(I\) and \(Q=Q_{z_0}=Q_L\cup G\cup Q_R\), all atoms of \(I\) and \(I\cap E\) lie in \(Q\)
(otherwise \(I\) would contain an atom of smaller generation). So \(\one_I\omega=\one_{J_L}\omega+\one_{J_R}\omega\) with \(J_L=I\cap Q_L\) anchored at the
right end of \(Q_L\) and \(J_R\) anchored at the left end of \(Q_R\). The atom \(z_0\) contributes \(\le s_{z_0}(\omega(I)/\delta_{z_0})^2\le\frac9{c_0^2}\omega(I)\);
the cross terms between \(J_L\) and \(J_R\) (separated by \(|G|\)) contribute \(\le\frac95\omega(J_{R})\), resp. \(\frac95\omega(J_L)\). An anchored \(J\) is,
up to an \(\omega\)-null set, a disjoint union of full Cantor intervals \(P_i\) of distinct generations \(g_i\) (the right children of the Cantor
intervals containing the free endpoint); its atoms are either inside some \(P_i\) (self term as above; cross terms \(\le3(\frac32)^{g_i}\) by (K1),
total \(\le\frac{81}5\omega(P_i)\)) or are the atoms of the chain of Cantor intervals containing the free endpoint (at most one per generation
\(k\), each with \(|H|\le3(1+c_0^{-1})(\frac32)^k\) by the trivial bound, and \(\omega(J)\ge2^{-k-1}\)), contributing \(\le36(1+c_0^{-1})^2\omega(J)\).
Altogether \(\int_I|H_{\epsilon,\delta}(\one_I\omega)|^2d\sigma\le C\,\omega(I)\) with an absolute \(C\), uniformly in \(\epsilon<\delta\).
**Qualitative conclusion agrees; my constant differs from the paper's \(4C_\Sigma\) (to be compared with the written proof).**

**Corollary 6.5.** For finitely supported \(g\), take \(\epsilon<\min\delta_z\) and \(\delta>1\): on \(E\),
\(H_{\epsilon,\delta}(g\sigma)=-\sum g(z)s_z/(x-z)\). **Agrees.**

**Lemma 7.1.** (a) \(\int W_N=\sum_{k<N}2^ks_k\le\frac95\); \(\int V_N=1\) (Fubini); distinct atoms of \(Z_{<N}\) are \(\ge2d_N\) apart and
\(\epsilon_N<d_N\), so the \(J_z\) are disjoint, lie in gaps (as \(\delta_z\ge d_N>\epsilon_N\)), and the supports are \(\ge d_N-2\epsilon_N\ge d_N/2\) apart.
(b) \(\|F\|^2_{L^2(V_N)}=\int_E\frac1{2\epsilon}\int_{-\epsilon}^{\epsilon}|F(y+u)|^2du\,d\omega(y)\). For \(y\in E\), \(|u|,|\tau|\le\epsilon\):
\(|\frac1{y+u-z-\tau}-\frac1{y-z}|\le\frac{16}7\frac\epsilon{|y-z|^2}\) (as \(2\epsilon\le|y-z|/8\)). With \(g(z)=\) mean of \(\varphi\) on \(J_z\), the main
term is \(\sum g(z)s_z/(y-z)\), bounded by Corollary 6.5 by \(\mathfrak N(\sum s_z|g(z)|^2)^{1/2}\le\mathfrak N\|\varphi\|_{L^2(W_N)}\); the error,
by Cauchy–Schwarz and \(|y-z|\ge d_N\), is \(\le\frac{16}7\epsilon(\frac95)^{1/2}d_N^{-2}\|\varphi\|=\frac17(\frac95)^{1/2}\|\varphi\|<0.2\|\varphi\|\). **Agrees.**

**Lemma 7.2.** \(\|\Hl(\varphi W)\|^2_{L^2(V)}\le2\sum_m\int|\Hl(\varphi W_m)|^2V_m+2\sum_m\int|\sum_{n\ne m}\Hl(\varphi W_n)|^2V_m\); on \(L_m\),
\(|\Hl(\varphi W_n)|\le d_{nm}^{-1}\|W_n\|_1^{1/2}\|\varphi\|_{L^2(W_n)}\), and Cauchy–Schwarz in \(n\) gives the second sum \(\le\Sigma\|\varphi\|^2\). **Agrees.**
(Interchange of \(\Hl\) with the infinite sum: \(\varphi W\in L^1\) and weak type (1,1).)

**Prop. 7.3.** Left end of \(L_n\) minus right end of \(L_m\) (\(n<m\)) is \(\ge2^{-n-1}-\frac{25}{128}8^{-n}\ge2^{-n-2}\). Then
\(\Sigma\le\frac95\cdot16\sum_{n\ne m}8^{-n-m}4^{\min(n,m)}=\frac95\cdot16\cdot\frac2{105}=0.549\), so \(\|\Hl(\varphi W)\|^2\le2(\mathfrak N+1)^2+1.1\);
\(\|W\|_1\|V\|_1\le\frac9{35}\cdot\frac17<1\), and Lemma 2.6(i) gives \(\|H\|\le\frac2\pi(2(\mathfrak N+1)^2+3)^{1/2}\). **Agrees.**

**Lemma 7.4.** Near \(\hat z\), \(\widehat W_N\) is a smeared atom of mass \(\lambda s_z\) and half-width \(\lambda\epsilon\); (2.?) "smeared" checked:
\(|t-\zeta|\in[\frac34r,\frac54r]\), \(h_\mu'=s/(\pi((\zeta-x_0)^2-\delta^2))\), \(|h_\mu'|\ge\frac{16}{17}\frac s{\pi r^2}\ge\frac45\frac s{\pi r^2}\); (normal) checked.
(a) \(|\cW'|=\frac12|h_W'|\ge\frac12(\frac45\frac{\lambda s_z}{\pi r^2}-X)\) and \(\cW\le\eta(\frac{16}9\frac{\lambda s_z}{\pi r^2}+X)\), where \(X=\frac1\pi\sum\text{mass}/\text{dist}^2\)
over the other smeared atoms (distance \(\ge\frac{13}{16}\lambda|z-z'|\), so by (G4) \(X\le\frac{1.52\,C_32^k}{\pi\lambda}\)) and the other copies
(\(X\le42/\pi\)). Since \(\frac{\lambda s_z}{\pi r^2}\ge\frac{9\cdot2^k}{\pi\rho^2\lambda}=\frac{576\cdot2^k}{\pi c_0^2\lambda}\) and \(1.52C_3=30.1/c_0^2\),
\(X\le0.06\frac{\lambda s_z}{\pi r^2}\) and \(|\cW'|/\cW\ge\frac12\cdot\frac{0.74}{1.84}\eta^{-1}>\frac1{12\eta}\). (This is where \(\rho=c_0/8\) is used.)
(b) For every \(t\) in the support of \(V\) (all copies), \(|\xi-t|\ge\frac{13}{16}\lambda\delta_z\ge2\eta\); by (normal), \(\partial_\eta\cV>0\) termwise and
\(|\cV'|\ge\frac12\partial_\eta\cV\ge\frac{6}{25\pi}\int\frac{\widehat V_N(t)dt}{(\xi-t)^2}\ge\frac6{25\pi}\cdot\frac{256}{361}\lambda^{-1}\int\frac{d\omega(y)}{|z-y|^2}\), and
\(\int d\omega/|z-y|^2\ge2\cdot2^{-k-1}/(\frac23 3^{-k})^2=\frac94(\frac92)^k\). This gives \(0.38(\frac92)^k/(\pi\lambda)\ge\frac{96}{625\pi}(\frac92)^k\lambda^{-1}\). **Agrees.**
(c) Positivity and (smeared). (d) Other copies give \(\cV\)-contributions \(\le74\eta/\pi\), while \(\PH[\widehat V_N]\ge0.69\eta/(\pi\lambda)\); this
needs \(8^N\) large (\(N\ge3\) suffices). Disjointness: radii \(\rho\lambda|G_z|<\frac18\lambda\delta_z\). Area: polar coordinates give
\(\sqrt2(\rho\lambda|G_z|-4\lambda\epsilon)\ge\rho\lambda|G_z|/\sqrt2\) iff \(\rho|G_z|\ge8\epsilon\), true as \(d_N\le\frac14\). **Agrees.**

**Prop. 7.5.** Test functions \(F=\varphi\widehat W_N\) (\(\varphi=\varphi_z\) on \(T_N(J_z)\)) and \(G=\widehat V_N\); Lemma 2.6(ii) and (a)–(d) give
\((H_0f,g)\ge\frac29\cdot\frac{64}{15625\pi^2}\cdot\frac{\rho\lambda}{\sqrt2}\sum_z\varphi_z3^{-k(z)-1}\), \(\|f\|\le(\lambda\sum\varphi_z^2s_z/\pi)^{1/2}\),
\(\|g\|\le(\lambda/\pi)^{1/2}\); optimizing, \(\max\sum\varphi_za_z/(\sum\varphi_z^2s_z)^{1/2}=(\sum a_z^2/s_z)^{1/2}=\sqrt N/3\). Result:
\(\|H_0\|\ge\frac{128}{15625\pi^2}\cdot\frac{\pi\rho\sqrt N}{27\sqrt2}=c_\star\sqrt N\). **Exactly the stated \(c_\star\).**

**Theorem D.** Glued pair: bounded \(H\) (Prop. 7.3), \(\|H_0\|\ge c_\star\sqrt N\) for every \(N\ge3\) (Prop. 7.5), so \(\|H_0\|=\infty\);
supports in the arc \(\Phi([0,1])\); the weights vanish on the gaps between the \(L_n\) and inside each \(L_n\). **Agrees.**

**Blind verdict B8: VALID** (modulo the comparison of the (T2) constant with the written proof).

### B9. Theorem E for \(\|H_0\|\) (single copy)

\(\widehat W_N,\widehat V_N\) are bounded and vanish outside \(L_N\subset(0,1)\); (7.3) gives the line bound \(\mathfrak N+1\); Lemma 2.6(i) with
\(\|\widehat W_N\|_1\|\widehat V_N\|_1\le\frac95 64^{-N}<1\) gives \(\|H\|\le\frac2\pi((\mathfrak N+1)^2+1)^{1/2}\); Prop. 7.5 gives \(\|H_0\|\ge c_\star\sqrt N\to\infty\)
(finite for each \(N\) by Prop. 4.1(iii)). With Corollary 5.6, \(B=\max(\frac52,\frac2\pi((\mathfrak N+1)^2+1)^{1/2})\) works for all three statements.

**Blind verdict B9: VALID.**

---

## Part II. Comparison with the paper's proofs (items 5, 7, 8, 9)

Read after Part I was saved. Every displayed step was rechecked; constants recomputed in `code_audit2/blind_numbers.py`.

**Lemma 5.2 (lines 455–459).** Same as mine except the bound \(|1-t|^2P_\rho\le4(1-\rho^2)\), obtained from
\(|1-t|\le(1-\rho)+|\rho-t|\le2|t-\rho|=2|1-\rho t|\): correct and shorter. (b) identical. **VALID.**

**Lemma 5.3 (lines 472–480).** (a)–(c), (e) identical to my derivation, including \(1-\bar\zeta\zeta'=re^{-i\alpha}\zeta'+se^{i\beta}\), the area
\(\frac\pi2r^2\) and \(G\ge\frac1{18}\); \(c_K=\frac1{18}\cdot\frac1{64}\cdot\frac14\cdot\frac\pi2=\frac\pi{9216}\). (d) uses
\(|1-\rho\zeta|^2\ge(1-\rho)^2+\rho^2r^2\) and a split at \(\rho=\frac12\): \(w_0\le\frac4r\), plus \(1\le\frac1r\); correct. **VALID.**

**Theorem 5.4 (lines 494–530), checked as part of duty 2.** (ii): the density bound
\(\frac r2\cdot\frac{m^2}{256r^4}\cdot\frac{\sqrt3r}4\) with \(dA=r\,dr\,d\alpha\) gives \(\frac\pi3\cdot\frac{\sqrt3}{2048}\int m^2dr/r\) — correct. (iii): density
\(\frac r2\cdot c_Km\cdot\frac m{16r^2}\cdot\frac14\cdot\frac2r=\frac{c_Km^2}{64r^2}\) and \(\frac{\pi c_K}{192}\) — correct. (i): a different route from mine,
by the exact identity \(\int_\D P(\zeta,1)u_\rho\,dA=\pi\sum_k\rho^{|k|}/(|k|+1)\ge\pi\log\frac1{1-\rho}\) (Fourier series in \(\varphi\); \(u_\rho(\zeta)=P(\rho\zeta,1)\)) and
the layer-cake computation \(\int\log\frac1{1-\rho}\,d\nu=\int_0^\infty(1+\lambda)^{-1/2}d\lambda=\infty\) (uses that \(\nu\) has no atoms, true as \(m\) is
continuous) — correct. (iv): \(\frac1r\cdot c_Km\cdot\frac m{16r^2}\cdot\frac r{20}\) and \(\frac{\pi c_K}{960}\) — correct. **VALID.**

**Corollary 5.6 (lines 542–544).** For (8.2) the paper gets the explicit lower bound \(\frac\pi{16}\int_{[0,1-1/n]}\log\frac1{1-\rho}\,d\nu\to\infty\)
from the proof of 5.4(i) (the liminf as \(x\to1\) is at most the supremum); for (8.3) it uses \(w_n(0)=\|w_n\|_1\le\frac32\), pointwise convergence
\(w_n'\to w'\) and Fatou at \(z=0\) — same as my argument. **VALID.**

**Lemma 6.1 (lines 561–567).** Simpler than mine: it evaluates \(\Hl\omega\) at the single point \(x=a+3^{-6}|G|\) and uses monotonicity.
Rightmost generation-\((k+7)\) interval of \(L\): mass \(2^{-k-7}\), within \(2\cdot3^{-k-7}\) of \(x\), giving \(\frac34(\frac32)^{k+6}\); \(|\Hl(\omega|_R)(x)|\le3(\frac32)^k\)
(distance \(\ge|G|/2\)); \(E\setminus Q\) covered by the siblings of the ancestors, \(\le\sum_{m<k}(\frac32)^{m+1}\le3(\frac32)^k\). Margin
\(\frac34(\frac32)^6-6=2.54>0\). Existence and uniqueness of the zero follow from the intermediate value theorem and strict monotonicity.
**VALID**, \(c_0=3^{-6}\) confirmed (my route gives the same constant with a larger margin).

**Lemma 6.2 (lines 593–605).** (G1): "meets at most two generation-\(j\) intervals if \(3^{-j-1}<t\le3^{-j}\)" (three would force length
\(\ge3^{1-j}>2t\)), \(2\cdot2^{-j}<2(3t)^\alpha=4t^\alpha\); layer cake correct. (G2): via \(y'\in E\), \(B(y,t)\subset B(y',2t)\); "meets at most two"
is true (in fact at most one, as \(4t<3^{-m}\)), giving \(C_\sigma=\frac{18}5(6/c_0)^{2-\alpha}\) — correct, with a factor 2 to spare. (G3) and (G4): identical to my
derivation; the mass \((1+\frac25)(\frac29)^m\) and \(\frac{63}{5c_0^2}2^m\) are right, total \(\frac{36+63}{5c_0^2}=\frac{99}{5c_0^2}\). **VALID.**

**Prop. 6.4 (lines 632–664).** \(A_2\): the reduction \(P(\mu,I)\le2\pi\PH[\mu](c_I+i|I|)\) and the case split \(R\ge1\) / \(R<1\) are correct; the
three bounds \(\frac2\alpha C_\sigma\), \(4C_\sigma\) (\(d\le\eta\)) and \(8C_\sigma\) (\(d>\eta\), using that only the atom \(z^\sharp\) of the gap of \(\xi\) can be closer than
\(d\)) give \(S\le(\frac2\alpha+8)C_\sigma\eta^{-2}R^{2-\alpha}\le C'\eta^{-2}R^{2-\alpha}\), and \(\frac8{2-\alpha}\ge1\) covers \(R\ge1\). Constant \(\frac{32C'}{2-\alpha}\) correct.
Testing \(\sigma\): identical to mine. Testing \(\omega\): the decomposition \(H_{\epsilon,\delta}(\one_I\omega)(z)=h_z(I\cap B^\circ_\delta)-h_z(I\cap B_\epsilon)\), the
cancellation (ii) from \(\Hl\omega(z)=0\), and the pointwise bound (6.2) are correct (\(e_I(z)\ge\delta_z>0\); outside an open or closed ball of radius
\(r\) one has \(|x-z|\ge r\)). Boundary atoms: at most two per generation; \(2\sum_k\min(A2^{-k},B'\Omega^22^k)\le8\sqrt{AB'}\Omega\) checked
(geometric sums on each side of \(k_*\)), \(\sqrt{AB'}=\frac92C_Fc_0^{\alpha-2}\). Bulk atoms: maximal Cantor intervals \(Q\subset I\), \(e_I\ge|Q|\);
the case \(r\ge|Q|\) gives \(\frac95C_F^2\omega(Q)\le\frac{81}{20}C_F^2c_0^{-2(1-\alpha)}\omega(Q)\); the case \(r<|Q|\) uses the lower bound
\(r\ge c_03^{-k_r-1}\) (correct direction) and \((\frac49)^{k_1}\le(\frac49)^{k_r}\). \(\mathscr T^2\le\max(81(1+c_0^{-1})^2,4C_\Sigma)\) correct. The paper's argument
for (T2) is shorter than mine (the \(\Omega^2\delta_z^{-2}\) bound handles the atoms near the endpoints of \(I\) without my anchored-interval
decomposition) and gives a smaller constant. **VALID.**

**Corollary 6.5 (lines 673–675).** Same as mine. **VALID.**

**Lemma 7.1 (lines 692–700).** (a) correct (boundedness of \(W_N\), \(V_N\) is not argued but is immediate from the definitions:
\(W_N\le\max s_z/(2\eps_N)\), \(V_N\le1/(2\eps_N)\)). (b) Slightly different from mine: it compares \(\Hl(\varphi W_N)\) with \(F\) pointwise on the
support of \(V_N\) (error \(\frac14\int|\varphi|W_N\), using \(|x-y|,|x-z|\ge d_N/2\)) and then \(F(x+u)\) with \(F(x)\) (error \(\frac18(\frac95)^{1/2}\|\varphi\|\));
\((\frac14+\frac18)(\frac95)^{1/2}=0.503<1\). Correct. **VALID.**

**Lemma 7.2 (lines 708–717).** Same as mine, with the interchange of \(\Hl\) and the series justified (absolute convergence on \(L_m\) when
\(\|V_m\|_1>0\), \(L^1\) convergence and weak type (1,1)). **VALID.**

**Copies and Prop. 7.3 (lines 718–743).** \(2^{-n-1}-\frac{25}{128}8^{-n}\ge2^{-n-2}\) iff \(4^n\ge\frac{25}{32}\): true. The copy bound (7.3): both sides
scale by \(8^{-n}\) under \(y=T_n(t)\) (the paper does not mention the Jacobian, but the identity it states plus this remark gives (7.3)).
\(\Sigma\le\frac{288}{525}\) recomputed (`blind_numbers.py`: 0.5486). **VALID.**

**Lemma 7.4 (lines 776–811).** Distance estimates (i)–(iii): \(\rho|G_z|+\eps\le\frac3{16}c_0|G_z|\) correct; (iii) uses \(\lambda=8^{-N}\le2^{-N-3}\) and
\(2\lambda\le2^{-N-3}\), true for \(N\ge2\). (a): \(\frac{4C_3\rho^2}9=\frac{4\cdot99}{5\cdot64\cdot9}=\frac{11}{80}\) exactly; other copies \(\frac{4608}{35\pi}=41.9<42\);
\(42\le\frac1{20}\frac9{\pi\rho^2}\) since \(\rho=1/5832\); then \(\frac45-\frac{11}{80}-\frac1{20}=0.6125\ge\frac12\) and \(\frac{16}9+\frac{11}{80}+\frac1{20}=1.965\le3\), so
\(|\cW'|\ge\frac{\hat s}{4\pi r^2}\ge\cW/(12\eta)\). (b): all of \(V\) is at horizontal distance \(\ge2\eta\), every part contributes positively to \(\partial_\eta\cV\);
\(\int_{Q_z^\eps}V_N\ge\omega(Q_z)\) and \(|\xi'-x|\le\frac54|Q_z|\) give \(\frac{12}{25\pi}\cdot\frac{16}{25}(\frac92)^k\lambda^{-1}\), half of which is \(\frac{96}{625\pi}(\frac92)^k\lambda^{-1}\).
(d): \(\frac{16}{25}8^N\ge\frac{16}{25}\cdot512>\frac{512}7\) for \(N\ge3\). Area: \(8\eps=c_0^29^{-N}/2\le\rho3^{-N}\) iff \(c_03^{-N}\le\frac14\). All correct. **VALID.**

**Prop. 7.5 (lines 820–834).** Test function \(\varphi_z=(\frac32)^{k(z)}\) (the optimizer of my Cauchy–Schwarz step); \(\int\varphi^2\widehat W_N=\lambda N\);
constant \(\frac29\cdot\frac{16}{25}\cdot\frac12\cdot\frac1{12}\cdot\frac{96}{625}\cdot\frac1{\pi^2}=\frac{c_4}9\); \((\frac92)^k3^{-k-1}=\frac13(\frac32)^k\); the sum is \(\lambda N\);
\(\|f\|\|g\|\le\lambda\sqrt N/\pi\). Gives exactly \(c_\star=\frac{\pi c_4\rho}{27\sqrt2}\), as in my derivation. **VALID.**

**Theorems D and E (lines 838–844).** Identical to my derivations B8, B9. In the proof of Theorem E the use of Lemma 2.6(i) needs
\(\|\widehat W_N\|_1\|\widehat V_N\|_1\le1\); this holds (\(\le\frac9564^{-N}\)) but is not said (optional O-item below). **VALID.**

### Verdicts on my blind-check items

| Item | Content | Verdict |
|---|---|---|
| 5 | Lemmas 5.2–5.3: \(\Lambda\le5\), \(\|H\|<\frac52\), sector estimates, \(c_K=\pi/9216\) | **VALID** |
| 7 | Corollary 5.6 (Theorem E for (8.2), (8.3)) | **VALID** |
| 8 | (8.4) route: Lemma 6.1 (\(c_0=3^{-6}\)), Lemma 6.2, Prop. 6.4 (\(A_2\le32C'/(2-\alpha)\), \(\mathscr T^2\)), Cor. 6.5, Lemmas 7.1, 7.2, Prop. 7.3, Lemma 7.4 (\(\rho=c_0/8\)), Prop. 7.5 (\(c_\star\)), Theorem D | **VALID** |
| 9 | Theorem E for \(\|H_0\|\) via a single copy, \(B=\max(\frac52,\frac2\pi((\mathfrak N+1)^2+1)^{1/2})\) | **VALID** |

---

## Part III. The other proofs (duty 2)

All read line by line after Parts I–II were written (including auditor 1's items, which I did not blind-check).

- **Lemmas 2.1–2.3, (2.1), Lemma 2.5 (lines 166–239).** Standard; checked. Lemma 2.3: \(f^2\le P[f^2/w]\,w\le P[f^2/w]\,W\), Lemma 2.2(b), and
  Lemma 2.1 at \(z=0\) give the constant \(2\pi\Lambda^2/c\). (2.1): \(\log\frac1y\ge\frac{1-y^2}2\) and \(1-y^2=(1-|z|^2)(1-|\zeta|^2)/|1-\bar z\zeta|^2\);
  the middle bound uses \(|1-\bar z\zeta|\le2\), \(1-|\zeta|^2\ge1-|\zeta|\). **Correct.**
- **Lemma 2.6 (lines 262–295; auditor 1's item 11).** \(\tau=-\pi+2\arctan t\), so \(\cot\frac{\theta-\tau}2=\cot(\arctan x-\arctan t)=\frac{1+tx}{x-t}\) and
  \(d\tau=\frac{2dt}{1+t^2}\); the partial fractions and \(c_F=\frac1\pi\int F\frac{t-i}{1+t^2}\) (from \(Hf=\tilde f-i\hat f(0)\)) are right; the principal-value
  correspondence and the density argument are fine. (i): \(\|f\|^2\ge\frac1{2\pi}\|\tilde\varphi\|^2_{L^2(W)}\) and \(\|Hf\|^2\le\frac2{\pi^3}(B^2+\|W\|_1\|V\|_1)\|\tilde\varphi\|^2\) give
  \(\frac2\pi(B^2+\|W\|_1\|V\|_1)^{1/2}\). (ii): \(\Phi(t)-\Phi(\zeta)=\frac{2i(t-\zeta)}{(t+i)(\zeta+i)}\), \(1-|\Phi(\zeta)|^2=\frac{4\eta}{|\zeta+i|^2}\),
  \(P_{\Phi(\zeta)}(\Phi(t))=\frac{\eta(1+t^2)}{|t-\zeta|^2}\); conformal invariance of \(|w'/w||v'/v|\,dA\); \(1-|\Phi(\zeta)|\ge\frac{2\eta}9\) for \(|\zeta|\le2\). **Correct.**
- **Prop. 3.1 (lines 303–323).** Expansion of \(b\), the coefficient computation, \(\int f_+k=0\), the extension to \(L^1\), and the test function
  \(f=\bar kw\) (\(\|f\|^2=\int fk=\frac{w(z)}{1-|z|^2}\), \(\|K\|^2_{L^2(v)}=\frac{v(z)}{1-|z|^2}\)) all check. **Correct**, constant 1.
- **Remark 3.2 (auditor 1's item 1).** For \(e^{i\theta}\in-I\), \(\frac{\theta-\tau}2\in[\frac\pi2-\delta,\frac\pi2+\delta]\), so \(|\cot|\le\tan\delta\); \(\|w\|_1=\|v\|_1=1\) and
  \(w(0)v(0)=1\), so the ratio \(\sup wv/\|f\mapsto\tilde f\|^2\ge\cot^2\delta\to\infty\). **Correct.** (Here \(-I\) means the antipodal arc \(\{-t:t\in I\}\); clear enough.)
- **Prop. 4.1 (lines 340–350).** (ii) \(s=\|v\|_\infty v-v^2\), \(\Delta s=-8|v'|^2\), \(8G(|v'|^2)\le2\pi\|v\|_\infty v\). (iii) \(W=w+\kappa(P[w^2]-w^2)\), \(w\le W\le2w\),
  \(-\Delta W=8\kappa|w'|^2\), constant \(2\pi\cdot4/(8\kappa)=\pi\|w\|_\infty\). **Correct.**
- **Prop. 4.2 (lines 354–366; auditor 1's item 2).** \(|\cot|\le2/d\) on \(J\times I\); \(|u'|\le u/(1-|z|^2)\) from \(u'=\int u\,t(t-z)^{-2}dm\); density
  \(\le(1-|z|^2)^{-1}\); \(\max(|s-z|,|t-z|)\ge d/2\) and \(\int_\D P_z(s)\,dA=\pi\) give \(h\le8\pi/d^2\). **Correct.**
- **Prop. 4.3 (lines 379–406; auditor 1's item 3).** Hessian of \(B=x-x^{-1}y^{-2}\): \(-d^2B=\frac2{x^3y^2}[(h_1+ah_2)^2+2a^2h_2^2]\), minimum over
  \(ah_2\) is \(\frac23h_1^2\); \(-\Delta s\ge\frac{16}{3Q^2}|v'|^2/v\); (b)–(c) constants \(\frac{3\pi}8Q^3\), \(\frac{3\pi}2Q^3\) (Lemma 2.3 with \(\Lambda=2\),
  \(c=\frac{16}{3Q^3}\), \(\varrho=v\)); (d) \(-\Delta\log(wv)=4|w'|^2/w^2+4|v'|^2/v^2\), \(K\le\frac\pi4Q\log Q\); \(G(|v'|^2/v^3)\le\frac\pi4w\) from \(s=w-1/v\);
  \(\frac12(\frac{3\pi}8Q^2+\frac\pi4Q)\cdot\frac\pi4Q\log Q=\frac{\pi^2}{64}Q^2(3Q+2)\log Q\). Last paragraph: Cauchy–Schwarz and Prop. 3.1. **Correct.**
- **Prop. 4.4 (lines 410–416; auditor 1's item 4).** \(w\le W=w+G(F)\le(1+C)w\) by (8.3); the regularity of \(G(F)\) (split by a cut-off \(\chi\);
  Harnack for the far part, which is finite because \(G(F)\le Cw\); logarithmic potential of \(F\chi\in C_c^\infty\) plus a harmonic term) is
  correct; Lemma 2.3 with \(c=2\pi\), \(\Lambda=1+C\) gives \((1+C)^2\). **Correct.**
- **Lemma 8.1, Cor. 8.2, remark (lines 850–888; auditor 1's item 10).** \(\|f\|^2\le a\); \(x\cot x\ge\cot1=0.642>\frac12\) on \((0,1]\) and
  \(\frac{\theta+\delta}2\le0.625\); \(\tilde f\ge\frac{2a}{3\theta}\); Cauchy–Schwarz with \(\int_\Gamma dm/|\theta|=\frac1\pi\log\frac1{2\delta}\). Cor. 8.2:
  \(|1-\rho e^{i\theta}|^2\le2\delta^2\), \(P_\rho\ge\frac1{4\delta}\), \(m(\delta)-m(\frac\delta2)\ge\frac{\log2}{2^{5/2}L^{3/2}}\) (as \(L\ge\log2\)),
  \(\frac{\log2}{16\sqrt2}=0.0306\ge\frac1{36}\); the final bound \(\to\infty\). The general inequality \(A\delta\log^2\frac1{2\delta}\le\frac{9\pi^3B^2}4\int v^{-1}\) follows.
  **Correct.**
- **Four-pair splitting remark (item 12).** I checked the stated implication: with \(f_1=fw/(w+U)\), \(f_2=fU/(w+U)\) one has
  \(\|f_1\|_{L^2(w^{-1})},\|f_2\|_{L^2(U^{-1})}\le\|f\|_{L^2((w+U)^{-1})}\) and \(\|Hf\|^2_{L^2(v+U)}=\|Hf\|^2_{L^2(v)}+\|Hf\|^2_{L^2(U)}\). **Correct**; it is
  presented as an idea, "We have not carried this out" (line 898).

(Constants script and build: see Part V.)

---

## Part IV. Labelling, credits and citations (duties 3–4)

Sources used: `data/src/P011/main.tex` (the source TeX); arXiv sources of 1201.4319 [LSSU], 1001.4043 [LSUT], 1003.1596 [NTV05]
and the PDF of math/9711209v1 [NTV97], all fetched to `/tmp` only (nothing written into the repository).

### IV.1 Labelling

- **Verified list vs. beyond.** Every item of the "beyond the verified list" section of `STATUS.md` (items 1–12) has a complete written
  proof in the paper, and I checked all of them (Parts I–III). The items of the verified list are not overstated: Theorem A is labelled
  known (Treil's argument), Theorem B(i) "known in substance" (Petermichl–Wittwer), and the Cantor pair as due to [LSUT]. No result
  is claimed that the paper does not prove.
- **The answer to the source's question** (line 150, abstract line 46) is exactly what is proved:
  - (8.1) is necessary for all weights (Theorem A);
  - (8.2), (8.3), (8.5) and (8.6) are not necessary in the classes (R1)–(R3) and (R5) (Theorem C, Remark 5.5);
  - (8.4) is not necessary in the class (R1) (Theorem D);
  - open: (8.4) in (R2)–(R5) and for doubling weights (Problem 8.3), and (8.2), (8.3), (8.5), (8.6) in (R4) (Problem 8.4).
    Both problems are stated as questions (lines 890–896).
- **Vanishing weights are stated wherever it matters:**
  - abstract (line 46: "Here the weights vanish on sets of positive measure", and the last sentence on the a.e.-positive case);
  - the statement of Theorem D (line 131), the table (line 146) and the summary (line 150);
  - line 731, the proof of Theorem D (line 839), and §8 (lines 891, 898).

  Theorem E (line 134) says only "bounded weights". This is true as written, although the single-copy weights used for \(\|H_0\|\) vanish
  outside \(L_N\). The vanishing can be removed at no cost (O7 below).
- **Table of classes (lines 140–148), checked.**
  - Theorem C: yes for (R1), (R2), (R3), (R5); no for (R4), because \(v^{-1}=\sin^{-2}(\theta/2)\notin L^1\).
  - Theorem D: (R1) only. Vanishing on a set of positive measure excludes (R2), and (R3)–(R5) are contained in (R2).
- **Credits:**
  - Theorem A: Treil's argument, recorded by Sarason [Sa], and [NTV05, §3]. I checked that §3 of arXiv:1003.1596 ("Necessity in the Main
    Theorem") contains the Blaschke-factor commutator argument for measures on \(\T\).
  - Theorem B(i): Petermichl–Wittwer.
  - The pair: [LSUT, Theorem 10.1].
  - The two-weight theorem: [LSSU] + [L]; Hytönen [Hy] for the removal of the restriction on common point masses.
  - Zheng [Zh], [TVZ] and Nazarov [N] are cited for the earlier conditions.
- **Novelty wording.** "New as far as we can tell" (line 156) and "as far as we can tell the necessity of the latter has not been studied"
  are suitably hedged. "Heuristically, (8.4) fails … for the same reason as the dual pivotal condition" is labelled as a heuristic.
  I also confirmed that the Theorem C pair is not doubling, so Problem 8.3 (doubling version) is not trivially settled by it.
- **Is class (R1) allowed by the source's formulation?** Yes.
  - In the source introduction (TeX lines 211–247), Nazarov, Treil and Volberg start from measures, reduce to \(d\mu=u\,dt\),
    \(d\nu=v\,dt\), put \(w:=u^{-1}\), and state that the uniform boundedness of \(T_\sigma:L^2(u)\to L^2(v)\) "is equivalent to the uniform
    boundedness of the operators \(M_v^{1/2}T_\sigma M_w^{1/2}\) in usual (non-weighted) \(L^2\)". They then use "\(T_\sigma:L^2(w^{-1})\to L^2(v)\)"
    as a synonym (line 247).
  - Section 8 uses the same notation for \(H\) (TeX lines 2013, 2083, 2089). It nowhere requires \(w,v>0\) a.e. (the proof assumes \(w,v\)
    continuous "because the estimates … are independent from these assumptions").
  - The \(M_v^{1/2}(\cdot)M_w^{1/2}\) formulation makes sense for weights vanishing on sets of positive measure. In the original measure
    language, \(w=0\) on a set would mean \(u=+\infty\) there.
  - So (R1) is a legitimate reading. The paper presents it as one of five classes and leaves the a.e.-positive case open. This is honest.
  - **However**, the attribution at line 103 ("In their introduction Nazarov, Treil and Volberg formulate the two-weight problem as the
    boundedness on \(L^2\) of \(M_v^{1/2}HM_w^{1/2}\)") is inaccurate in detail. The source never writes \(M_v^{1/2}HM_w^{1/2}\); its introduction
    writes \(M_v^{1/2}T_\sigma M_w^{1/2}\) for the Haar multipliers. The same applies to line 231 ("which is the formulation of [NTV97]").
  - Line 107 calls "boundedness on trigonometric polynomials" "the literal setting of [NTV97]". The source's test functions are
    *continuous* functions (source line 2120, "Let \(f,g\) be continuous real valued functions on \(\T\)"), as the paper itself says at line 103.
    In (R3) the two coincide, so nothing mathematical depends on this.

  → **R1.**

### IV.2 Citations

- **Quotation (lines 96–98).** It is verbatim against source lines 2024–2027 (the double space after "another" in the TeX is immaterial). It
  is on p. 29 of the arXiv PDF (math/9711209v1, 36 pp.; checked with `pdftotext`), and Theorems 8.2 and 8.3 are on p. 30. The citation
  "Section 8, p. 29" is correct.
- **"which they recall in the same paragraph" (line 100).** The earlier conditions (Zheng's theorem, Sarason's question, Nazarov's
  counterexample, [TVZ]) are recalled in the *preceding* paragraph (source lines 2008–2022). In the PDF, the quoted sentence opens a new
  indented paragraph. → **R2.**
- **Zheng's condition.** The source writes \(\sup v^{1+\eta}(z)w^{1+\eta}(z)\) in its Poisson-extension notation, which is ambiguous. The paper's
  \(\sup P[v^{1+\eta}]P[w^{1+\eta}]\) is the correct reading: at \(\eta=0\) it is (8.1), consistent with the Nazarov remark.
- **Theorems 8.2 and 8.3** (source lines 2081–2114), the form and kernel of \(H_0\) (lines 2063–2075), the Remark (lines 2093–2101), "We leave
  Theorem 8.3 to the reader" (line 2118) and Theorem 0.3 (lines 357–372) are all restated faithfully. The paper's reading of Theorem 8.3
  is flagged as a reading and is irrelevant to necessity.
- **The two misprints are real and correctly fixed.**
  - The Poisson kernel is printed as \(\frac{1-|z|^2}{|1-\bar zt|}\) (source line 2032).
  - The source says "\(\Delta(G(\mu))=\mu\)" (line 2037), whereas \(\Delta G(\mu)=-2\pi\mu\) for \(G(z,\zeta)=\log\bigl|\frac{1-\bar z\zeta}{z-\zeta}\bigr|\).
  - Neither affects (8.2)–(8.6).
- **[LSSU] = Theorem 1.3 of arXiv:1201.4319.** This is `t:main`; theorems share the equation counter, and it follows (1.1) and (1.2).
  - Hypotheses: locally finite positive Borel measures with no common point masses; \(P(\sigma,I)P(w,I)\le\mathscr A_2\); both testing
    inequalities.
  - Conclusion: the inequality with \(\sup_{0<\epsilon<\delta}\), and \(\mathscr N\approx\mathscr A_2^{1/2}+\mathscr T\).
  - \(P(\mu,I)\) and \(H_{\epsilon,\delta}\) (including the sign) are defined exactly as in the paper's line 610.
  - In the testing conditions the truncations are suppressed. The paper says so (line 622) and verifies every truncation uniformly, so the
    theorem applies under any reading.
  - It is applied with input \(\mu=\sigma\) (atoms) and output \(\nu=\omega\) (non-atomic, so there are no common point masses). This is the
    direction used in Corollary 6.5 and Lemma 7.1, where the input \(W_N\) comes from \(\sigma\) and the output \(V_N\) from \(\omega\).
  - The abstract of 1201.4319 confirms that the sufficiency proof is split with Part II [L].

  Theorem 6.3 of the paper matches exactly.
- **[LSUT] = Theorem 10.1 of arXiv:1001.4043.** This is `t.example`, the first numbered item of §10, "A Counterexample to the Pivotal
  Conditions". The pair is \((\omega,\sigma)\) with
  \(\sigma=\sum s^k_j\delta_{z^k_j}\), where \(z^k_j\) is the unique zero of \(H\omega\) in the gap \(G^k_j\) and \(s^k_j=(\frac13)^k(\frac23)^k=(\frac29)^k\), \(k\ge0\).
  This is exactly the paper's pair (lines 569–573). LSUT show that it fails the dual pivotal condition, and they deduce boundedness from
  their main theorem. Both statements in line 156 are correct.
- **Bibliography (14 items).** The data are plausible and agree with my knowledge and with the Crossref/zbMATH notes in `STATUS.md`.
  - The [N] title and year are as in the source's own bibliography (source line 2493).
  - "Theorem numbers refer to the arXiv version" is stated for [LSSU] and [LSUT].
  - "preprint, 2005" for [NTV05] matches the arXiv comment cited in `STATUS.md`.

## Part V. Constants and build (duties 2 and 5)

- **`code/check_constants.py`.** Rerun with `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1` in 0.8 s. The output is
  byte-identical to `code/check_constants.txt`: 47 `[OK]` lines and "ALL CHECKS PASSED".
  - The script covers every elementary constant I recomputed by hand: \(\frac{11}{80}\), \(\frac{4608}{35\pi}<42\), \(\frac{96}{625}\), \(\Sigma\le\frac{288}{525}\), \(c_\star\),
    \(C_\Sigma\), the numbers of §8, and so on.
  - My independent `code_audit2/blind_numbers.py` agrees on all shared numbers.
  - Part 3 of the script (the zero lemma for generations 0–3) is numerical evidence only. Lemma 6.1 is proved analytically, and I checked
    that proof (Part II).
- **Build.** I copied `main.tex` to `/tmp` and ran three `pdflatex` passes.
  - The pass-3 log has no warnings, no undefined references or citations, and no over- or underfull boxes. The PDF has 18 pages and
    478 962 bytes.
  - The rebuilt PDF is byte-identical to the committed `main.pdf` once `/CreationDate`, `/ModDate` and `/ID` are removed, and the
    `pdftotext` outputs are identical. **The committed PDF is current.**
  - Auxiliary files existed only in `/tmp` and were removed.
  - The md5s of `main.tex` and `main.pdf` are unchanged at the end of the audit.
- **Metadata (`pdfinfo` of the committed PDF).** Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty (`\pdfsuppressptexinfo`
  is set).
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 40). It appears uncapitalized on the title page and in the
  running heads.
- **Acknowledgment (lines 900–901).** It is exactly the prescribed sentence, checked character by character.
  - A search of `main.tex` and of the PDF text for company, AI-lab and product names finds no other occurrence. The matches for "llm"
    are inside "Bellman".
  - The bibliography names only academic publishers, which is normal citation form.
- **Hygiene.** Third-party sources are in `/tmp` only. My scratch is one 2.4 kB script in `code_audit2/`. I ran no git write commands.

---

## Verdict: **PASS WITH MINOR REVISIONS**

The mathematics is correct throughout:
- all four blind-checked items (5, 7, 8, 9) are **VALID**;
- every other proof checks;
- every constant is confirmed;
- the build and metadata are clean.

The required changes are wording only. They concern how the source's setting is described.

**R1 (lines 103, 107, 231): describe the source's formulation accurately.**
- Line 103: replace "In their introduction Nazarov, Treil and Volberg formulate the two-weight problem as the boundedness on \(L^2\) of
  \(M_v^{1/2}HM_w^{1/2}\), where \(M_u\) is multiplication by \(u\); this makes sense for weights that vanish on sets of positive measure." with
  "In their introduction Nazarov, Treil and Volberg identify boundedness from \(L^2(w^{-1})\) to \(L^2(v)\) with the boundedness on \(L^2\) of
  \(M_v^{1/2}TM_w^{1/2}\), where \(M_u\) is multiplication by \(u\) (they do this for their Haar multipliers \(T=T_\sigma\)), and in Section 8 they
  use the same notation for \(H\). For \(H\) this is the boundedness of \(M_v^{1/2}HM_w^{1/2}\) on \(L^2\), which makes sense for weights that
  vanish on sets of positive measure."
- Line 107: replace "boundedness on trigonometric polynomials, which is the literal setting of~\cite{NTV97}, is the same as" with
  "boundedness on continuous functions, which are the test functions in the proof of~\cite[Theorem~8.2]{NTV97}, or on trigonometric
  polynomials, is the same as".
- Line 231: replace "which is the formulation of~\cite{NTV97}." with "which is the formulation used in~\cite{NTV97} (there for Haar
  multipliers)."

**R2 (line 100).** Replace "which they recall in the same paragraph" with "which they recall in the preceding paragraph".

After the edits: run three pdflatex passes, check that there are no warnings and that the metadata are unchanged, and remove the
auxiliary files.

**Optional (O1–O7):**
- **O1 (line 843, proof of Theorem E).** State \(\|\widehat W_N\|_1\|\widehat V_N\|_1\le\frac95 64^{-N}<1\). Lemma 2.6(i) needs this to give the
  constant \(\frac2\pi((\mathfrak N+1)^2+1)^{1/2}\).
- **O2 (lines 687 and 693, Lemma 7.1(a)).** Add the one-line reason for boundedness: \(W_N\le\max_z s_z/(2\eps_N)\) and \(V_N\le1/(2\eps_N)\).
- **O3 (line 723).** Mention that both sides of (7.3) scale by the Jacobian \(8^{-n}\) under \(y=T_n(t)\).
- **O4 (line 600, (G2)).** "Meets at most two" can be "at most one", since \(4t<3^{-m}\) and distinct generation-\(m\) Cantor intervals are
  \(\ge3^{-m}\) apart. This halves \(C_\sigma\); it is harmless as written.
- **O5 (lines 46, 156, 612).** "Lacey, Sawyer, Shen, Uriarte-Tuero and Lacey" reads like a typo. Suggest "Lacey, Sawyer, Shen and
  Uriarte-Tuero~\cite{LSSU}, completed by Lacey~\cite{L}".
- **O6 (line 150 and abstract).** Optionally add "in the class (R1)" after "none of the other conditions is" in the abstract. The next
  sentences already qualify it, so this is not required.
- **O7 (after line 844; possible strengthening of Theorem E).** Theorem E holds with weights bounded above **and below**, that is, in
  class (R4).
  - For the single copy, replace \((w,v)\) by \((w+\epsilon,v+\epsilon)\). The four-pair splitting of line 898 gives
    \(\|H\|\le(B_1^2+\epsilon\|w\|_\infty)^{1/2}+(\epsilon(\|v\|_\infty+\epsilon))^{1/2}\), where \(B_1\) is the single-copy bound.
  - \(|w'|/(w+\epsilon)\uparrow|w'|/w\) as \(\epsilon\downarrow0\), and the same holds for \(v\). Also \(\|f\|_{L^2((w+\epsilon)^{-1})}\le\|f\|_{L^2(w^{-1})}\). So by monotone
    convergence, the test functions of Prop. 7.5 give \(\liminf_{\epsilon\to0}\|H_0\|\ge c_\star\sqrt N\).
  - For (8.2) and (8.3), use \((w_n,v+\epsilon)\): \(G(|v'|^2w_n)(x)/(v(x)+\epsilon)\to G(|v'|^2w_n)(x)/v(x)\), and \(G(|w_n'|^2(v+\epsilon))\ge G(|w_n'|^2v)\).
  - So in (R4) the constants in (8.2)–(8.4) are not controlled by \(\|H\|\). This complements Problem 8.4 and shows that Theorem E is not
    an artefact of vanishing weights.

Finished 2026-12-07 08:26 UTC (VM clock).

---

## Re-review (round 1)

Re-reviewed version: `main.tex` md5 a4c64725207ee0f67f8387c6a9cbc71e, `main.pdf` md5 69db8f08bf549512e0018b2c69854ac8 (19 pp.).
Started 2026-12-07 08:50 UTC (VM clock). Status: **complete**. Verdict: **PASS**.

### A. The two strengthenings: my derivations, written before reading the new text in `main.tex`

(I had read `REVISIONS.md`, which summarizes both arguments. I derived S1 before opening it, and S2 is my own O7 from round 1. The
derivations below are complete in themselves.)

**S1. Proposition 4.2 with constant \(2/d\).** Setting: \(w=0\) outside a closed arc \(I\), \(v=0\) outside a closed arc \(J\), and
\(|e^{i\theta}-e^{i\tau}|\ge d>0\) for \(e^{i\theta}\in J\), \(e^{i\tau}\in I\).
- Let \(f\in L^2(w^{-1})\subset L^1\). Then \(f=0\) a.e. outside \(I\).
- On \(J\), the conjugate function is the limit of the conjugate Poisson integrals. Their kernels converge to
  \(\frac1{2\pi}\cot\frac{\theta-\tau}2\) uniformly for \(\tau\in I\), \(\theta\in J\). So, for every \(e^{i\theta}\in J\),
  \(Hf(e^{i\theta})=\tilde f(e^{i\theta})-i\hat f(0)=\frac1{2\pi}\int_If(e^{i\tau})\bigl(\cot\alpha-i\bigr)\,d\tau\), with \(\alpha=\frac{\theta-\tau}2\notin\pi\mathbb Z\).
- \(\cot\alpha-i=\frac{\cos\alpha-i\sin\alpha}{\sin\alpha}=\frac{e^{-i\alpha}}{\sin\alpha}\), so \(|\cot\alpha-i|=\frac1{|\sin\alpha|}=\frac2{|e^{i\theta}-e^{i\tau}|}\le\frac2d\).
- Hence \(|Hf|\le\frac2d\|f\|_{L^1(m)}\le\frac2d\|w\|_1^{1/2}\|f\|_{L^2(w^{-1})}\) on \(J\) (Cauchy–Schwarz, (2.2)), and
  \(\|Hf\|_{L^2(v)}\le\frac2d\|w\|_1^{1/2}\|v\|_1^{1/2}\|f\|_{L^2(w^{-1})}\). **S1 is correct.**

**S2. Theorem E for weights bounded below, with \(B+1\).** Let \((w,v)\) be one of the pairs used in the proof of Theorem E: the
\((w_n,v)\) of Cor. 5.6, or a single copy. They are bounded weights with \(\|H\|\le B\), and the relevant constant is \(>C\). Let \(\epsilon>0\).
- *Norm.* For \(f\in L^2((w+\epsilon)^{-1})\) put \(f_1=\frac{fw}{w+\epsilon}\) and \(f_2=\frac{f\epsilon}{w+\epsilon}\).
  - Then \(f_1=0\) on \(\{w=0\}\), \(\int|f_1|^2/w\le\int|f|^2/(w+\epsilon)\) and \(\int|f_2|^2/\epsilon\le\int|f|^2/(w+\epsilon)\).
  - Both are in \(L^2\), since \(w\) is bounded.
  - \(\|Hf_1\|^2_{L^2(v+\epsilon)}=\|Hf_1\|^2_{L^2(v)}+\epsilon\|f_1\|^2_2\le(B^2+\epsilon\|w\|_\infty)\|f\|^2\), using that \(H\) is unitary on \(L^2\).
  - \(\|Hf_2\|^2_{L^2(v+\epsilon)}\le(\|v\|_\infty+\epsilon)\|f_2\|^2_2\le\epsilon(\|v\|_\infty+\epsilon)\|f\|^2\).
  - So \(\|H\|_{(w+\epsilon,v+\epsilon)}\le(B^2+\epsilon\|w\|_\infty)^{1/2}+(\epsilon(\|v\|_\infty+\epsilon))^{1/2}\le B+1\) for small \(\epsilon\).
- *Constants.* The Poisson extension of \(u+\epsilon\) is \(u(z)+\epsilon\), with the same derivative.
  - (8.2): \(\sup_z\frac{G(|v'|^2(w+\epsilon))}{v+\epsilon}\ge\frac{G(|v'|^2w)(z_0)}{v(z_0)+\epsilon}\to\frac{G(|v'|^2w)(z_0)}{v(z_0)}\) for each \(z_0\).
  - (8.3): \(\frac{G(|w'|^2(v+\epsilon))(z_0)}{w(z_0)+\epsilon}\ge\frac{G(|w'|^2v)(z_0)}{w(z_0)+\epsilon}\to\frac{G(|w'|^2v)(z_0)}{w(z_0)}\).
  - \(\|H_0\|\): an admissible pair \((f,g)\) for \((w,v)\) is admissible for \((w+\epsilon,v+\epsilon)\), since the norms decrease. The
    integrand \(fg\frac{|w'|}{w+\epsilon}\frac{|v'|}{v+\epsilon}(1-|z|)\) increases to \(fg\frac{|w'|}{w}\frac{|v'|}{v}(1-|z|)\), because \(w(z),v(z)>0\) on \(\D\) for
    nonzero weights. By monotone convergence, \((H_0^\epsilon f,g)\to(H_0f,g)\).
  - Hence each constant exceeds \(C\) for small \(\epsilon\).
- The weights \(w+\epsilon\), \(v+\epsilon\) are bounded and \(\ge\epsilon\), so they are in (R4). **S2 is correct.**

### B. Comparison with the revised text

- **S1 (new ll. 355, 359).** The proof is exactly my derivation:
  - \(Hf=\tilde f-i\hat f(0)\), the integral without principal value on \(J\), \(|\cot\frac{\theta-\tau}2-i|=|\sin\frac{\theta-\tau}2|^{-1}\le2/d\), and then (2.2).
  - The normalization is right: \(\frac1{2\pi}\int|f|\,d\tau=\|f\|_{L^1(m)}\).
  - The statement now says that \(\dist\) is Euclidean distance in \(\mathbb C\), which is what the proof uses.
  - The \(H_0\) bound \(8\pi/d^2\) is unchanged. The only other use of Prop. 4.2 (l. 906, the supports cannot lie in disjoint closed arcs)
    is qualitative.
  - **Verdict: VALID.**
- **S2 (Remark 7.6, new ll. 846–853; clause at l. 138).** Every step coincides with my derivation:
  - the splitting \(f_1\), \(f_2\) and the norm bounds;
  - unitarity of \(H\);
  - the displayed bound \((\|H\|^2+\epsilon\|w\|_\infty)^{1/2}+(\epsilon(\|v\|_\infty+\epsilon))^{1/2}\);
  - the unchanged derivatives \(w'\), \(v'\) for (8.2) and (8.3);
  - admissibility and monotone convergence for \(\|H_0\|\);
  - the lower-limit argument, applied to the pairs of the proof of Theorem E.

  The monotone convergence implicitly uses \(w(z),v(z)>0\) on \(\D\), which holds for nonzero weights. "In particular, also in (R4)" is
  right, since bounded weights that are bounded below satisfy \(w^{\pm1},v^{\pm1}\in L^1\). "With \(B+1\) in place of \(B\)" is right, because the
  limit of the norm bound is \(\|H\|\le B\). The clause at l. 138 says no more than the remark.
  - **Verdict: VALID.**

### C. Required changes of both audits

Each was checked against the word-level diff of the audited file (md5 383f2998…, from the repository history, read-only) and the new
file. The changed lines are exactly those listed in `REVISIONS.md`: 46, 94, 100, 103, 107, 111, 138, 156, 231, 355, 359, 533, 612, 693, 723,
843, the new ll. 846–853, and the bibliography lines 926 and 929. Nothing else changed.

- **My R2 (l. 100):** "preceding paragraph". Applied correctly.
- **My R1 merged with audit 1's R2 (ll. 103, 107, 231), checked against `data/src/P011/main.tex`.**
  - The introduction is the source's section 0 (TeX ll. 83–422).
  - It states the equivalence with \(M_v^{1/2}T_\sigma M_w^{1/2}\) for the Haar multipliers, uniformly in \(\sigma\) (ll. 233–247).
  - It also states it for the positive operator \(T_0\), in Theorem 0.2(4) (ll. 348–350): "\(T_0\) is bounded from \(L^2(w^{-1})\) to \(L^2(v)\), or,
    equivalently, the operator \(M_v^{1/2}T_0M_w^{1/2}\) is bounded in \(L^2\)". Naming both \(T_\sigma\) and \(T_0\) is therefore accurate, and more
    complete than either audit's text.
  - Section 8 begins "operator \(H\) (defined first on trigonometric polynomials)" (ll. 1971–1972). It uses the notation
    "\(H\) … from \(L^2(w^{-1})\) to \(L^2(v)\)" (ll. 2013, 2083) and never writes \(M_v\) or \(M_w\).
  - The proof of Theorem 8.2 uses continuous real-valued \(f,g\) (l. 2120).
  - The new l. 103 states exactly this. It presents the \(H\)-version as the paper's transcription ("For \(H\) the formulation of their
    introduction becomes …").
  - At l. 107, both trigonometric polynomials and continuous functions are dense subsets of \(L^2(w^{-1})\) when \(w^{-1}\in L^1\) (they
    contain the trigonometric polynomials and are bounded), so "is the same as boundedness on \(L^2(w^{-1})\) (Lemma 2.5)" is correct.
  - L. 231 is consistent with l. 103.
  - **Applied correctly and completely.**
- **Consequential change in Remark 5.5 (l. 533).** "Since \(w^{-1}\in L^\infty\), trigonometric polynomials and continuous functions belong to
  \(L^2(w^{-1})\), so \(H\) is bounded on them; this is the setting of [NTV97, Section 8] described in (R3)." Correct.
- **Audit 1's R1 (l. 111).** "(R4) ⊂ (R3), (R4) ⊂ (R5), (R5) ⊂ (R2); in (R3) \(w>0\) a.e., while no condition is imposed on \(v\)." I checked
  each claim:
  - \(w^{-1}\in L^1\) gives (R3);
  - \(|\log x|\le x+x^{-1}\) gives (R4) ⊂ (R5);
  - \(\log w,\log v\in L^1\) forces \(w,v>0\) a.e.;
  - \(w^{-1}\in L^1\) forces \(w>0\) a.e., and (R3) constrains \(v\) only by being a weight.

  The inclusions that remain in use are now all true. The table (ll. 140–148) is still right:
  - Theorem C is in (R3) since \(w\ge c_1\), and in (R2) since \(v>0\) off \(t=1\);
  - Theorem D is not in (R3) or (R4), because its \(w\) vanishes on a set of positive measure, so \(w^{-1}\notin L^1\);
  - Theorem D is not in (R2) or (R5) for the same reason.

  The summary (l. 151) and Problem 8.3 (l. 899) do not use the false inclusion. **Applied correctly.**

### D. Optional changes (other than S1, S2)

- **L. 46 (abstract).**
  - "…none of the other conditions is, the condition on \(H_0\) for weights that may vanish on sets of positive measure" is correct, though
    slightly elliptical, and consistent with the rest of the abstract.
  - "Lacey, Sawyer, Shen and Uriarte-Tuero, completed by Lacey" is correct. The same wording is used at ll. 156 and 612.
- **L. 94.** "The tags (8.1)–(8.6) always denote the conditions above; they are unrelated to Lemma 8.1, Corollary 8.2 and Problems 8.3 and
  8.4". The labels render as these numbers in the PDF. Correct.
- **L. 533.** The reasons for \(\log w,\log v\in L^1\) are right:
  - \(\log c_1\le\log w\le w\);
  - \(\log v\le0\) because \(v\le1\);
  - \(\int\log v\,dm=2\int\log|1-t|\,dm-\log4=-2\log2\), using Jensen, \(\int\log|1-t|\,dm=0\).
- **L. 693.** \(W_N\le1/(2\eps_N)\), because the \(J_z\) are disjoint and \(s_z\le1\); \(V_N\le1/(2\eps_N)\), because \(\omega(\R)=1\). Correct.
- **L. 723.** Under \(y=T_nt\) with \(dy=8^{-n}dt\), \(T_nx-T_nt=8^{-n}(x-t)\), and symmetric truncations correspond. So
  \(\Hl(\varphi\widehat W_n)(T_nx)=\Hl((\varphi\circ T_n)W_n)(x)\), and both squared norms acquire the factor \(8^{-n}\). Correct.
- **L. 843.** \(\|\widehat W_N\|_1\|\widehat V_N\|_1\le\frac958^{-N}\cdot8^{-N}=\frac9564^{-N}<1\). Correct.
- **Ll. 926, 929.** arXiv:1201.4319v11 and 1001.4043v7. The arXiv abstract pages (fetched to `/tmp`) list v11 and v7 as the latest versions,
  and these are the versions whose sources I checked in round 1 (`t:main` = Theorem 1.3, `t.example` = Theorem 10.1). Correct.

None of these adds a claim beyond what is stated and verified above.

### E. Declined items

- **My O4 ((G2): "at most one").** The reason given is sound. The text is correct as written, only finiteness of \(C_\sigma\) matters, and
  changing it would alter constants reproduced by `check_constants.py` and recorded in `STATUS.md`.
- **Audit 1's O2 (exponent \(Q^{5/2}\)).** The reason given is sound. The exponent plays no role, and the proof is reused verbatim in
  Prop. 4.4.

### F. Build, metadata, writing rule, hygiene

- **Build.** Three `pdflatex` passes of the new `main.tex` in `/tmp`.
  - The pass-3 log has no warnings, no undefined references or citations, and no over- or underfull boxes. The PDF has 19 pages and
    484 890 bytes.
  - The rebuild equals the committed `main.pdf` byte-for-byte after removing `/CreationDate`, `/ModDate` and `/ID`, and the `pdftotext`
    outputs are identical. **The committed PDF is current.**
  - Auxiliary files were removed (all in `/tmp`).
- **Metadata (`pdfinfo` of the committed PDF).** Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- **Author line.** It is unchanged (`\author{\NoCaseChange{…}}`, l. 40) and renders uncapitalized.
- **Writing rule.** The acknowledgment (l. 909) is unchanged from the audited file (diff). A name scan of `main.tex` and the PDF text finds
  no other company, AI-lab or product name.
- **Hygiene.** No files were added to the paper directory except `REVISIONS.md`, and no third-party sources are in the repository.

### G. Constants

`code/` is unchanged between the audited and the revised commit. `code/check_constants.py` was rerun single-threaded: the output is
byte-identical to `code/check_constants.txt`, with 47 `[OK ]` lines and "ALL CHECKS PASSED".

### H. Corrections to my round-1 report (no effect on the verdicts)

- **Part IV, table of classes.** I justified "Theorem D is in (R1) only" by "(R3)–(R5) are contained in (R2)". That inclusion is false for
  (R3), as audit 1 found. The conclusion stands, because Theorem D's \(w\) vanishes on a set of positive measure, so \(w^{-1}\notin L^1\).
- **Parts I–II and O3.** I called the copy bound "(7.3)". In the PDF it is (7.2), `eq:copybound`; (7.3) is `eq:gradP`.

### I. Observation for the coordinator (optional, unaudited; not part of the verdict)

§8 (l. 906) proposes adding a small positive \(U\) to both weights of Theorem D, and says "We have not carried this out". A sketch
suggests that this is elementary if \(U\) is piecewise constant and adapted to each copy.

Setup:
- Let \(\Lambda_N=\Phi(L_N)\), and let \(A_N\supset\Lambda_N\) be pairwise disjoint arcs tiling \(\T\) together with an outer arc \(A_0\). For
  example, take \(A_N=\Phi([3\cdot2^{-N-2},3\cdot2^{-N-1}])\).
- Then \(\dist(\Lambda_N,\T\setminus A_N)\ge c2^{-N}\).
- Put \(U=\sum_N\eta_N\one_{A_N}+\eta_0\one_{A_0}\), with \(\eta_N\le\eps_N\) and \(\sum\eta_N\) small.

Boundedness of \(H\), by the four-pair splitting of l. 906:
- \((U,U)\) is bounded since \(U\in L^\infty\).
- In \((U,v)\) and \((w,U)\), the same-arc parts are bounded by unitarity of \(H\), because \(\eta_N\|v_N\|_\infty,\eta_N\|w_N\|_\infty\le\frac12\).
- The separated parts are bounded by the pointwise bound of Prop. 4.2, with \(\sum_N\|v_N\|_1 4^N<\infty\) and \(\sum_N\|w_N\|_1 4^N<\infty\).

Lower bound for \(\|H_0\|\):
- The cone sets of copy \(N\) form a compact subset of \(\D\).
- On it, the four requirements \(U\le w\), \(U\le v\), \(|U'|\le\frac12|w'|\) and \(|U'|\le\frac12|v'|\) hold if, in addition,
  \(\eta_N\le\frac14\min(w,v)\) there, which is \(\gtrsim9^{-N}\). The contributions of the other arcs are \(O(2^{-N})\) relative to the copy's own
  sizes from Lemma 7.4.
- Then \(\|H_0\|\ge c_\star\sqrt N/16\) for every \(N\).

Consequences:
- The resulting pair would be in (R2), and even in (R5), since \(\sum|A_N|\log(1/\eta_N)<\infty\).
- This would answer the first question of Problem 8.3, and its (R5) case, negatively. (R3), (R4) and doubling would remain open.

If pursued, this needs the full protocol (constructor, hostile audit, blind check) before any claim. As it stands, the paper's statements
("We do not know …", "remains open", "We have not carried this out") are not false.

### Verdict (round 1): **PASS**

- Both strengthenings (S1, Prop. 4.2 with \(2/d\); S2, Remark 7.6) are VALID.
- All required changes of both audits are applied correctly and completely.
- The optional changes are correct and add no other claim. The declined items have sound reasons.
- The build, PDF currency, metadata, writing rule and constants all check.

No required change remains.

Finished 2026-12-07 09:00 UTC (VM clock).
