# Literature check — target jlm-constants (LITERATURE role)

Date: 2026-12-06. Scope: the novelty of the claims in the `NOTE.md` ledger (J0–J4), as proved in `constructor_A.md`:
- the value of the variance constant $c_1$;
- J0 = Proposition 3: $\operatorname{Var}n(R)=c_1R+O(1)$;
- J3 = Theorem 1 = (T1′): Gaussian moderate deviations and an LDP for $(n(R)-R^2)/t_R$, with rate $z^2/(2c_1)$, whenever
  $t_R/\sqrt R\to\infty$ and $t_R(\log R)^{15}/R\to0$;
- J4 = Corollary 2 = (T1): $\lim_{R\to\infty}R^{1-2\alpha}\log\mathbb P\{|n(R)-R^2|>\delta R^\alpha\}=-\delta^2/(2c_1)$ for $\alpha\in(\frac12,1)$;
- the technical ingredients J1 = Lemma 6 (decoupling for long arcs) and J2 = Proposition 7 (variance of the long-arc sum).

Correctness is not assessed here (the audit is pending).

Conventions. As in `targets/gef-basins/literature.md`:
- KNOWN = stated or proved in a source we read; the statement is quoted.
- NEW AS FAR AS WE CAN TELL (NEW-AFAWCT) = not found after the searches logged in §5.
- Every quotation was checked against the primary text (arXiv TeX source or full page text). Summaries returned by the general
  web search were used only to locate primary texts; two of them were wrong (§5.5).
- Items marked "(not opened)" come from secondary citations.
- Statement and equation numbers are those of the arXiv versions, by our count, unless stated otherwise.

Normalization throughout: $f(z)=\sum_{k\ge0}\zeta_kz^k/\sqrt{k!}$, zero intensity $1/\pi$ per unit area, $n(R)$ = number of zeros in
$\{|z|\le R\}$, $\mathbb En(R)=R^2$, circumference $2\pi R$.

## 1. Verdicts

| Claim | Verdict | Closest prior work |
|---|---|---|
| Variance constant: $\operatorname{Var}n(R)\sim c_1R$ with $c_1=\zeta(3/2)/(4\sqrt\pi)=0.3684687400\ldots$; per unit boundary length $\kappa=\zeta(3/2)/(8\pi^{3/2})=0.0586436213\ldots$, and $c_1=2\pi\kappa$ | **KNOWN** | Forrester–Honner 1999, §4.2 (per unit length); Shiffman–Zelditch 2008, Thm 1.1 ($\nu_{11}=\kappa$); Nazarov–Sodin 2011, §1.2, and ICM 2010, eq. (1.2); Kiro–Nishry 2021, Thm 1.4 (prints $\zeta(3/2)/(4\sqrt\pi)$ for the disk); Buckley–Sodin 2017, Thm 1 |
| The alternative value $\zeta(3/2)/(8\sqrt\pi)=0.1842343700\ldots$ | **wrong by a factor 2** in this normalization; no source uses it for the planar disk | It appears, correctly, only in Buckley 2014, Thm 2(a), for hyperbolic disks, whose circumference is $\sim\pi/(1-r)$ |
| J0 = Prop. 3: $\operatorname{Var}n(R)=c_1R+O(1)$ | leading term **KNOWN**. The $O(1)$ remainder is **not stated in any source found** (all give $o(R)$); it is a routine consequence of the exact formula in Nazarov–Sodin 2011, Thm 1.1 | NS 2011, Thm 1.1; Shiffman–Zelditch 2008, Thm 1.1, and Shiffman 2021 (remainders for compact manifolds that correspond to $O(R^{2\epsilon})$, §2.4) |
| J3 = Theorem 1 = (T1′): Gaussian MDP / LDP for $n(R)$ at the scales $t_R$ | **NEW-AFAWCT** | NSV 2008, Thm 1 (exponents only, $R^{\pm\epsilon}$ losses); Tsirelson 2008 (= ICM 2010, Thm 1.4) and Tsirelson V 2019, eq. (1.6): Gaussian MDP for *smooth* linear statistics only; Fenzl–Lambert 2022 (Ginibre analogue) |
| J4 = Corollary 2 = (T1): the limit equals $-\delta^2/(2c_1)=-2\sqrt\pi\,\delta^2/\zeta(3/2)=-1.3569672\ldots\,\delta^2$ | the value was **expected heuristically** (NSV 2008 remark; GN survey Conj. 5.1 for the Coulomb-gas analogue; openness check P067-Q6). The rigorous result is **NEW-AFAWCT**; it answers the ICM 2010 §1.4.3 question on $(\frac12,1)$ in tail form | GN survey 2018, Conj. 5.1, Remark 5.1, Thm 5.2; Fenzl–Lambert 2022, eq. (JLM93), Prop. 1.2, Thm 2.7 (Ginibre: $-\log\mathbb P=\frac{x^2}2r^{2\gamma-1}(\sqrt\pi+o(1))$) |
| J1 = Lemma 6, with the block geometry: arcs of length $(\log R)^3$, gaps $\asymp\sqrt{\log R}$ | **NEW-AFAWCT** (a technical extension of NSV Lemma 12) | NSV Lemma 12 (unit arcs). None of the 36 works citing NSV extends it |
| J2 = Prop. 7: $N\sigma_L^2=4\pi^2c_1R\,(1+o(1))$ | the per-unit-length constant $2\pi c_1=\frac{\sqrt\pi}2\zeta(\frac32)=2.3151574\ldots$ is **KNOWN** for fixed dilated curves (Buckley–Sodin 2017, Thm 1). The version needed here, for $R$-dependent arcs of polylogarithmic length, is not stated there (**NEW-AFAWCT**, routine-looking) | Buckley–Sodin 2017, Thm 1 |
| Point-probability version $\mathbb P\{n(R)=\lfloor R^2+bR^\alpha\rfloor\}$, $\alpha\in(\frac12,1)$ (GN's formulation) | not claimed; open | It would need a local limit theorem at the moderate scale |
| Perimeter-order cumulant bounds $\lvert\kappa_m(n(R))\rvert\le(m!)^{1+\gamma}C^mR$ (the avoided Statulevičius route) | not found; open | NS CMP 2012 (area order $O_k(R^2)$); Krishnapur–Yogeshwaran 2026 and Zhu–Guo 2026 (smooth statistics, sum rules) |

## 2. Evidence, claim by claim

### 2.1 Variance constant: KNOWN, $c_1=\zeta(3/2)/(4\sqrt\pi)$
All statements below use intensity $1/\pi$.
- **P. J. Forrester, G. Honner**, "Exact statistical properties of the zeros of complex random polynomials", J. Phys. A 32 (1999)
  2961–2981, DOI 10.1088/0305-4470/32/16/006, arXiv:cond-mat/9812388, **§4.2** "Fluctuation formulas in the infinite system".
  - Perimeter formula (TeX label `3.asb`): "whenever $\Lambda$ can be generated by a dilation from a fixed domain $\Lambda_0$, and the
    charge sum rule ... holds, the number variance has the asymptotic behaviour
    $\lim_{|\Lambda|\to\infty}\Sigma_2(\Lambda)/|\partial\Lambda|=-\frac1\pi\int_{\mathbb R^2}d\vec r\,|\vec r|\,\rho^T_{(2)}(\vec r,\vec 0)$".
  - Its value (TeX label `3.asb1`, eq. (4.16) by our count):
    "$\lim_{|\Lambda|\to\infty}\Sigma_2(\Lambda)/|\partial\Lambda|=\frac1{8\pi^{3/2}}\zeta(\frac32)=0.0586436\cdots$", obtained from
    $\int_0^\infty t^{1/2}e^{-t}/(1-e^{-t})\,dt=\frac{\sqrt\pi}2\zeta(\frac32)$.
  - $|\partial\Lambda|$ is the perimeter, so for the disk $\operatorname{Var}n(R)\sim2\pi R\cdot0.0586436=0.3684687\,R$.
  - FH add that Prosen's numerical evaluation for the disk agrees with this value (not opened).
- **B. Shiffman, S. Zelditch**, "Number variance of random zeros on complex manifolds", GAFA 18 (2008) 1422–1475,
  DOI 10.1007/s00039-008-0686-3, arXiv:math/0608743, **Theorem 1.1**: "$\operatorname{Var}(\mathcal N^U_N)=N^{m-1/2}\,[\nu_{mm}
  \operatorname{vol}_{2m-1}(\partial U)+O(N^{-\frac12+\epsilon})]$, where $\nu_{mm}$ is a universal positive constant. In particular,
  $\nu_{11}=\frac{\zeta(3/2)}{8\pi^{3/2}}$."
  - Normalization: the expected zero density is $c_1(L^N,h^N)=\frac N\pi\,\omega$ (their §2). After rescaling lengths by $\sqrt N$ the
    density is $1/\pi$, so $\nu_{11}$ is the per-unit-length constant $\kappa$.
  - The curve case is the 2005 preprint arXiv:math/0512652, Theorem 1.1, with the same constant.
- **F. Nazarov, M. Sodin**, "Fluctuations in random complex zeroes: asymptotic normality revisited", IMRN 2011, no. 24, 5720–5759,
  DOI 10.1093/imrn/rnr007, arXiv:1003.4251 (TeX `data/src/P064/main.tex`, lines 273–302).
  - §1.2 quotes FH: "$\mathbb V(R,1_G)=\frac{\zeta(3/2)+o(1)}{8\pi^{3/2}}\,R\,L(\partial G)$" (line 280).
  - Theorem 1.1 is the exact formula $\operatorname{Var}n(R,h)=R^2\int|\hat h(\lambda)|^2M(\lambda/R)\,dm(\lambda)$.
- **F. Nazarov, M. Sodin**, "Random complex zeroes and random nodal lines", Proc. ICM 2010, Vol. III, 1450–1484,
  DOI 10.1142/9789814324359_0106, arXiv:1003.4237, eq. (1.2): the same statement as NS 2011.
- **A. Kiro, A. Nishry**, "Fluctuations for zeros of Gaussian Taylor series", J. Lond. Math. Soc. 104 (2021) 1172–1203,
  DOI 10.1112/jlms.12457, arXiv:1911.13051, **Theorem 1.4** (label `thm:var_asymp`): for a type I admissible covariance function $G$,
  "$\operatorname{Var}n_f(r)=(1+o(1))\frac{\zeta(3/2)}{4\sqrt\pi}\sqrt{b(r^2)}$", where $a(r)=rG'(r)/G(r)$ and $b(r)=ra'(r)$.
  - For the GEF, $G(z)=e^z$, so $a(r)=b(r)=r$ and $\operatorname{Var}n(r)\sim\frac{\zeta(3/2)}{4\sqrt\pi}\,r$. Their example with
    $a(r)\sim\alpha r^\alpha$ gives "$\frac{\zeta(3/2)}{4\sqrt\pi}\cdot\alpha r^\alpha$", which is this case for $\alpha=1$.
  - **This is the only source found that prints the disk constant $\zeta(3/2)/(4\sqrt\pi)$ itself.**
- **J. Buckley, M. Sodin**, "Fluctuations of the increment of the argument for the Gaussian entire function", J. Stat. Phys. 168
  (2017) 300–330, DOI 10.1007/s10955-017-1813-z, arXiv:1608.05590, **Theorem 1**:
  "$\operatorname{Var}\Delta_R(\Gamma)=\big(\frac{\sqrt\pi}2\zeta(\frac32)+o(1)\big)\,\mathcal L(\Gamma,\Gamma)\,R$".
  - Here $\Delta_R(\Gamma)$ is "the increment of the argument of $f(Rz)$ along $\Gamma$" and $\mathcal L$ is the signed length.
  - For $\Gamma$ the unit circle, $\Delta_R=2\pi n(R)$ and $\mathcal L=2\pi$, so
    $\operatorname{Var}n(R)\sim\frac{\sqrt\pi}2\zeta(\frac32)\cdot\frac{2\pi R}{4\pi^2}=c_1R$.
- Consistent restatements:
  - Krishnapur–Yogeshwaran 2026 (Indian J. Pure Appl. Math., DOI 10.1007/s13226-026-01080-9, arXiv:2411.08848), GEF example: the
    smooth-statistic constant $\zeta(3)/(16\pi)$, attributed to FH.
  - Shiffman 2021 (J. Geom. Anal., arXiv:2001.05550), display labelled `number1`:
    "$\operatorname{Var}(\mathcal N^U_k)=\frac{\zeta(3/2)}{8\pi^{3/2}}\operatorname{Length}(\partial U)\,k^{1/2}+O(k^\epsilon)$".

**Where $\zeta(3/2)/(8\sqrt\pi)$ comes from.** **J. Buckley**, "Fluctuations in the zero set of the hyperbolic Gaussian analytic
function", IMRN (2014), DOI 10.1093/imrn/rnt269, arXiv:1307.6674.
- Eq. (1) quotes FH for the flat GAF of intensity $L/\pi$: "$\frac{\zeta(3/2)}{8\pi^{3/2}}\sqrt L|\partial D|(1+o(1))$".
- **Theorem 2(a)**: "as $L\to\infty$ and $r\to1^-$, $\mathbb V[n_L(r)]=\frac{\zeta(3/2)}{8\sqrt\pi}\frac{\sqrt L}{1-r}(1+o(1))$".
- With intensity $\frac L\pi\frac{dm}{(1-|z|^2)^2}$, the length of the circle $\{|z|=r\}$ in the matching metric $|dz|/(1-|z|^2)$ is
  $2\pi r/(1-r^2)\sim\pi/(1-r)$. So Theorem 2(a) is $\kappa\cdot\pi\sqrt L/(1-r)$, consistent with FH.
- For the planar disk the circumference is $2\pi R$, which gives $2\pi\kappa=\zeta(3/2)/(4\sqrt\pi)$.
- Using $\zeta(3/2)/(8\sqrt\pi)$ in (T1) would double the rate: $-2.7139\,\delta^2$ instead of $-1.3570\,\delta^2$.

**Independent checks (ours).**
1. Numerical quadrature of the FH perimeter formula. The bulk two-point function is $\rho_{(2)}=\pi^{-2}h(x)$, with
   $h(x)=((\sinh^2x+x^2)\cosh x-2x\sinh x)/\sinh^3x$ and $x=|r|^2/2$. Written stably in $q=e^{-2x}$ at 50 digits, the quadrature
   reproduces $\zeta(3/2)/(8\pi^{3/2})=0.0586436213476444$ to 15 digits. The charge sum rule $\int\rho^T_{(2)}=-1/\pi$ also holds,
   which fixes the normalization.
2. Large-$R$ evaluation of NS 2011, Theorem 1.1, for $h=1_{\mathbb D}$, where $\hat h(\lambda)=J_1(2\pi|\lambda|)/|\lambda|$. Replacing
   $J_1(2\pi\rho)^2$ by its mean $1/(2\pi^2\rho)$ gives
   $\operatorname{Var}n(R)\approx\pi^2R^{-2}\sum_{a\ge1}a^{-3}\int_0^\infty\rho^2e^{-\pi^2\rho^2/(aR^2)}d\rho=\frac{\zeta(3/2)}{4\sqrt\pi}R$.
3. Constructor A's numerics of the exact NS formula (`NOTE.md` §3) give $\operatorname{Var}n(R)-c_1R=+0.0199,+0.0045,+0.0012,+0.0007$
   at $R=2,8,32,64$. With the alternative constant these differences would be about $0.18R$.

### 2.2 Theorem 1 and Corollary 2: NEW-AFAWCT
**What the GEF literature has on $(\frac12,1)$.**
1. **NSV 2008**: F. Nazarov, M. Sodin, A. Volberg, CMP 284 (2008) 833–865, DOI 10.1007/s00220-008-0646-7, arXiv:0707.3863.
   - Theorem 1: $e^{-R^{\phi(\alpha)+\epsilon}}<\mathbb P\{|n(R)-R^2|>R^\alpha\}<e^{-R^{\phi(\alpha)-\epsilon}}$.
   - The introduction gives the variance only as "$cR+o(R)$ ... with an explicitly computed positive $c$" (FH). No constant appears in
     the exponent.
   - Remark after Theorem 1 (TeX `data/src/P042/JLM_15.tex`, lines 434–437): "in the range $\tfrac12<\alpha<1$, the exponent
     $\phi(\alpha)=2\alpha-1$ is universal and seems to be determined by the asymptotic normality at the endpoint $\alpha=\tfrac12$".
     This is the heuristic behind the value $-\delta^2/(2c_1)$.
2. **ICM 2010**, §1.4.3, asks for the limit (quoted in `NOTE.md` §1). No later paper answers it for $\alpha\le1$.
3. **S. Ghosh, A. Nishry**, "Point processes, hole events, and large deviations: random complex zeros and Coulomb gases", Constr.
   Approx. 48 (2018) 101–136, DOI 10.1007/s00365-018-9418-6, arXiv:1810.03268 (arXiv v1 numbering).
   - Conjecture 5.1 (the JLM law) concerns the $\beta$-Ginibre ensemble and point probabilities:
     $\mathbb P[n(R)=\lfloor R^2+bR^a\rfloor]=\exp(-\beta\,\psi\,R^{\varphi(a)}(1+o(1)))$, with $\psi=c_\beta b^2$ for $\frac12<a<1$,
     where "$c_\beta$ is some constant depending on $\beta$".
   - Remark 5.1: "It seems that no such expression is known for $a=1$ (even when $\beta=2$). The constant $c_\beta$ is derived from the
     (conjectured) central limit theorem (CLT) for $n(R)$."
   - On large fluctuations of the GEF count $n_F(R)$ it states only NSV (Thm 5.1) and Theorem 5.2:
     $\mathbb P[n_F(R)=\lfloor R^2+bR^a\rfloor]=\exp(-\frac{2|b|^3}3R^{3a-2}(1+o(1)))$ for $a\in(\frac43,2)$. It adds: "The lower bound
     in the above asymptotics can, in fact, be shown to hold for $a\in(1,2)$". Nothing on $(\frac12,1]$ beyond NSV.
4. **B. Tsirelson**, "Moderate deviations for random fields and random complex zeroes", arXiv:0801.1050 (2008), restated as ICM 2010
   Theorem 1.4. Also "Linear response and moderate deviations: hierarchical approach. V", arXiv:1909.03238 (2019), eq. (1.6).
   - Statement: $\lim\frac1{c^2}\log\mathbb P\big(n(r,h)-\mathbb En(r,h)\ge\frac{c\sigma}r\|\Delta h\|\big)=-\frac12$ as $r,c\to\infty$
     with $(c\log^2r)/r\to0$, for $h\in C^2_0$ (also for continuous compactly supported $h$ applied to the field $\log|F|$).
   - This is a Gaussian MDP for smooth statistics, whose variance is $O(r^{-2})$. It says nothing about indicators (`NOTE.md` §5).
   - These are the only GEF moderate-deviation theorems found.
5. **A. Nishry, O. Yakir**, "Large charge fluctuations in the hierarchical Coulomb gas", Probab. Math. Phys. 6 (2025) 1245–1290,
   DOI 10.2140/pmp.2025.6.1245, arXiv:2403.03603.
   - JLM-type exponents for a hierarchical model.
   - For planar models it states that the JLM law (at the level of exponents) "is proved in [Fenzl–Lambert, JLM, Shirai] for
     the case $\beta=2$", and cites NSV for GEF zeros. No GEF constant.
6. **GEF papers from 2024–2026.** These are the 7 arXiv abstracts containing "Gaussian entire" submitted since 2024 (§5.3). None
   concerns deviations of $n(R)$:
   - sampling (Buckley–Marceca–Singer);
   - repulsion between zeros and critical points (Haimi–Odelius–Romero);
   - smallest gaps (Feng–Yao);
   - hole probabilities for other weights (Du);
   - sum rules (Zhu–Guo);
   - Weyl–Heisenberg zeros (Feldheim–Haimi–Koliander–Romero, PTRF 195 (2026) 1699–1764). There "moderate deviations" means
     variance-order fluctuations (hyperuniformity), not an MDP;
   - averaged fields (Abreu–Shirai).

**Determinantal analogue (Ginibre): KNOWN, by a method that is unavailable for GEF zeros.**

7. **M. Fenzl, G. Lambert**, "Precise deviations for disk counting statistics of invariant determinantal processes", IMRN 2022,
   no. 10, 7420–7494, DOI 10.1093/imrn/rnaa341, arXiv:2003.07776. For the infinite Ginibre process with intensity $1/\pi$:
   - Eq. (JLM93): "$-\log\mathbb P[\xi(D_r)-r^2\ge xr^\gamma]=\frac{x^2}2r^{2\gamma-1}(\sqrt\pi+o(1))$" for $\frac12\le\gamma<1$.
   - Proposition 1.2, locally uniformly for $y\in\mathbb R_+$:
     $\mathbb P[\xi(D_r)-r^2\ge ry]=e^{-rI(y)}\sqrt{\frac{I''(y)}{2\pi r}}\,\frac{\psi(I'(y))}{1-e^{-I'(y)}}\,(1+O(r^{-1}))$.
     The authors add: "Since our estimates are uniform, [Prop. 1.2] covers the full regime $\gamma\le1$ in (JLM93), including correction
     terms."
   - Theorem 2.7 gives the rates in all regimes for Ginibre-type (polyanalytic) ensembles.
   - Since $\operatorname{Var}\xi(D_r)\sim r/\sqrt\pi$, (JLM93) is exactly the Ginibre analogue of Corollary 2.
   - The proof rests on Kostlan's theorem (the moduli are independent) and on mod-phi convergence. GEF zeros are not determinantal,
     and no such representation is known for them.
8. **T. Shirai**, "Large deviations for the fermion point process associated with the exponential kernel", J. Stat. Phys. 123
   (2006) 615–629, DOI 10.1007/s10955-006-9026-x, Theorem 1.1: the Ginibre LDP at $\gamma=2$, with rate function
   $\frac14\big(2(x+1)^2\log(x+1)-x(3x+2)\big)$. Not opened; as recalled in Fenzl–Lambert §2 and in GN survey eq. (ShiraiLDP).
9. **Physics.**
   - Jancovici–Lebowitz–Manificat, J. Stat. Phys. 72 (1993): not opened; cited via NSV and GN.
   - Lacroix-A-Chez-Toine, Garzón, Calva, Castillo et al., Phys. Rev. E 100 (2019) 012137: Ginibre, intermediate regime. According to
     Fenzl–Lambert, it obtains the same rate function and (JLM93) by physical methods; abstract only.
10. **Other models with exact (determinantal or explicit) structure.**
    - Fyodorov–Khoruzhenko–Prellberg 2024 (arXiv:2412.06086): conditional hyperbolic GAF, precise moderate-to-large deviations.
    - Waknin 2025 (Israel J. Math. 269, 587–615): overcrowding for hyperbolic GAF zeros; orders of magnitude only.
    - Ai–Fang–Hou 2026 (arXiv:2608.17509): Hardy–Szegő zero process; LDP for horizontal window counts.
    - Ai–Guo–Zhou 2026 (arXiv:2609.06583): functional CLT via factorial cumulants.
    - Kopelevitch 2026: Ginibre conditioned on overcrowding.

**Cumulant and general MDP machinery (why it does not already give the result).**

11. Błaszczyszyn–Yogeshwaran–Yukich, Ann. Probab. 47 (2019) 835–895 (arXiv:1606.03988), and Fenzl 2019 (arXiv:1909.13274).
    - They give cumulant bounds and MDPs for stabilizing functionals of point processes with fast decay of correlations. GEF zeros
      are one admissible input process. The variance there is of volume order.
    - For $n(R)$ the variance is of perimeter order, and volume-order cumulant bounds do not reach the moderate range (the
      Statulevičius threshold, `NOTE.md` §5).
    - The same applies to the cumulant-method survey of Döring–Jansen–Schubert 2022.
12. Nazarov–Sodin, "Correlation functions for random complex zeroes: strong clustering and local universality", CMP 310 (2012)
    75–98, DOI 10.1007/s00220-011-1397-4, arXiv:1005.4113, §4: "$|s_k(h)|\le C_kA(\mathrm{spt}(h))\|h\|_\infty^k$". This is
    $O_k(R^2)$ for the disk, with unspecified $C_k$.
13. Two recent papers on cumulants and sum rules.
    - Krishnapur–Yogeshwaran 2026 (arXiv:2411.08848): surface-order covariance asymptotics for indicators of hyperuniform processes,
      and CLTs for Sobolev and Hölder statistics. No deviation results.
    - Zhu–Guo 2026 (arXiv:2610.23697): the marginal sum rules
      $\int\rho^T_k(z_1,\dots,z_{k-1},w)\,dA(w)=-(k-1)\rho^T_{k-1}$ for GEF zeros. Their closing remark says their variance bound "does
      not apply directly to sharp disk indicators".
    - No perimeter-order cumulant bound for $n(R)$ was found anywhere.

**Conclusion.** On the moderate range, the GEF literature contains only NSV's exponents and Tsirelson's MDP for smooth statistics.
We found neither the exact constant on $(\frac12,1)$ nor the MDP at the scales $t_R$ of (H). The value $-\delta^2/(2c_1)$ itself was
expected: NSV's remark, GN Conjecture 5.1 for the Coulomb-gas analogue, and the openness check P067-Q6.

### 2.3 Lemma 6, the long-arc block scheme, Proposition 7
- Lemma 6 extends NSV Lemma 12 (approximation by independent GEFs on unit arcs) to arcs of length up to $(\log R)^4$ with gaps
  $\asymp\sqrt{\log R}$, and adds an $L^2$ bound. None of the 36 OpenAlex citers of NSV contains such an extension. Titles and
  abstracts were screened, and the GEF-relevant keyword hits were opened (§5.1).
- Proposition 7. Buckley–Sodin 2017, Theorem 1, gives the per-unit-length variance $\frac{\sqrt\pi}2\zeta(\frac32)=2\pi c_1$ of the
  argument increment, but only for fixed curves dilated by $R$. Prop. 7 needs it for $N\asymp R/(\log R)^3$ arcs of length
  $(\log R)^3$, with relative error $O((\log R)^{-1/2})$. That uniform statement is not in Buckley–Sodin; the constructor derives it
  from the NS formula. Cite Buckley–Sodin as a consistency check.

### 2.4 Proposition 3 (the $O(1)$ remainder)
- Every statement found gives $o(R)$:
  - FH (a limit);
  - NS 2011 (line 280) and ICM (1.2);
  - Kiro–Nishry, Thm 1.4 ("$(1+o(1))$");
  - Buckley–Sodin, Thm 1 ("$+o(1)$").
- Shiffman–Zelditch 2008 and Shiffman 2021 have absolute remainders $O(N^\epsilon)$, resp. $O(k^\epsilon)$, on compact manifolds. In
  GEF scaling ($R\leftrightarrow\sqrt N$) that is $O(R^{2\epsilon})$, which is weaker than $O(1)$, and these results do not concern the
  GEF itself.
- So "$\operatorname{Var}n(R)=c_1R+O(1)$" should be presented as derived here from NS Thm 1.1, which is routine, not as known.

## 3. Standard references used by the constructor (statement numbers)
- NS variance theorem: Nazarov–Sodin, IMRN 2011, Theorem 1.1 (verified, TeX `data/src/P064/main.tex` lines 290–302).
- NSV Lemmas 5, 8, 10, 11, 12 (arXiv v2 numbering): checked by the constructor (`NOTE.md` §3), not re-checked here.
- Gärtner–Ellis theorem and exponential equivalence: Dembo–Zeitouni, *Large Deviations Techniques and Applications*, 2nd ed.
  (1998), Theorems 2.3.6 and 4.2.13, as cited by the constructor (not re-opened here).
- For the avoided cumulant route:
  - Saulis–Statulevičius, *Limit Theorems for Large Deviations* (1991) (not opened);
  - Döring–Eichelsbacher, "Moderate deviations via cumulants", J. Theoret. Probab. 26 (2013), arXiv:1012.5027 (abstract only).

## 4. Remarks for the write-up
1. Write $c_1=\zeta(3/2)/(4\sqrt\pi)$.
   - Attribute it to FH 1999, §4.2: per unit length $\zeta(3/2)/(8\pi^{3/2})$, times the circumference $2\pi R$.
   - Cite NS 2011, Theorem 1.1 (exact formula), and Kiro–Nishry 2021, Theorem 1.4 (prints the disk constant).
   - Add a footnote: $\zeta(3/2)/(8\sqrt\pi)$ is the hyperbolic-disk normalization of Buckley 2014, Theorem 2(a), not the planar disk.
2. Present Corollary 2 as the first exact constant in the JLM law for GEF zeros in the moderate range.
   - It answers the ICM 2010 §1.4.3 question on $(\frac12,1)$ in tail form, and confirms the expectation in NSV's remark.
   - Cite GN survey Conjecture 5.1 and Remark 5.1, which are stated for Coulomb gases and point probabilities.
3. Cite Fenzl–Lambert 2022, and Shirai 2006 at $\gamma=2$, as the Ginibre analogue.
   - Rates: Ginibre $\frac{\sqrt\pi}2=0.8862$, GEF $\frac{2\sqrt\pi}{\zeta(3/2)}=1.3570$. Their ratio $4/\zeta(3/2)$ is the inverse ratio of
     the variance constants.
   - Stress that Kostlan's independence structure is not available for GEF zeros.
4. Cite Tsirelson (ICM 2010, Thm 1.4; Tsirelson V, eq. (1.6)) as the only earlier GEF moderate-deviation result. It concerns smooth
   statistics; explain why smoothing cannot reach indicators.
5. Cite Buckley–Sodin 2017, Theorem 1, for the per-unit-length constant behind Proposition 7.
6. State that $\operatorname{Var}n(R)=c_1R+O(1)$ is derived here from NS Theorem 1.1; we did not find it stated.
7. Do not claim the point-probability version; it would need a local limit theorem.
8. The perimeter-order cumulant bounds needed for the Statulevičius route remain unproved (NS 2012 is of area order). The proof
   method, block decoupling plus the exact variance formula, is therefore itself part of the contribution.

## 5. Search log (queries and hit counts)

### 5.1 OpenAlex citing works (`filter=cites:<Wid>`), with titles and abstracts
| Anchor | OpenAlex id | Citers returned |
|---|---|---|
| NSV, CMP 2008 | W2061876422 | 36 |
| Nazarov–Sodin, IMRN 2011 | W1792499074 | 63 |
| Sodin–Tsirelson I, Israel J. Math. 144 (2004) | W2963352718 | 154 |
| Forrester–Honner 1999 | W1977521142 | 138 |
| Shiffman–Zelditch, GAFA 2008 | W1974067147 | 108 |
| Tsirelson, arXiv:0801.1050 | W1508380523 | 8 |
| Nazarov–Sodin, ICM 2010 | W2158396684 | 38 |
| Ghosh–Nishry survey 2018 | W2794405040 | 30 |
| Buckley–Sodin 2017 | W2515707586 | 15 |
| Fenzl–Lambert 2022 | W3012296383 | 59 |
| Nazarov–Sodin, CMP 2012 (clustering) | W2076424421 | 53 |
| Błaszczyszyn–Yogeshwaran–Yukich 2019 | W2782820543 | 61 |
| Ghosh–Lebowitz survey 2017 | W2512704078 | 72 |

**Screening.** Titles and abstracts were matched against
`moderate|large deviation|deviation|cumulant|Jancovici|JLM|rate function|number variance|variance of the number|counting statistic|disk counting|number of zeros`,
plus `Gaussian entire|Ginibre|Coulomb|hyperuniform|fluctuation` for the wider lists. Every title was then reviewed by hand.

**Keyword hits, core anchors.**
- NSV: 11 hits. Tsirelson 2008; Nishry 2013 (thesis); Sandier–Serfaty 2015; Ghosh–Lebowitz 2017; GN survey and GN CPAM 2018;
  Fenzl–Lambert; Nishry–Yakir 2025; Waknin 2025; Leblé 2026 (one-component plasma hyperuniformity); Ai–Guo–Zhou 2026.
- NS 2011: 14 hits. Among them: Buckley 2014; Buckley–Ortega-Cerdà–Massaneda 2014; Leblé–Serfaty 2016; Feldheim 2018 (variance for
  shift-invariant GAFs); BYY 2019; Tsirelson V; Nazarov–Sodin 2020 (nodal domains); Kiro–Nishry 2021; FHKR 2026; Zhu–Guo 2026.
- Sodin–Tsirelson I: 29 hits. Among them: Hough 2005 (large deviations with diffusing coefficients); Krishnapur 2006;
  Shiffman–Zelditch–Zrebiec 2008; Drewitz–Liu–Marinescu 2023–2025 (large deviations of zero currents on Riemann surfaces);
  Liu–Zielinski 2025.
- Tsirelson 2008: 3 hits (Merlevède–Peligrad–Rio 2009; Tsirelson IV and V).
- GN survey: 13 hits (mostly Coulomb gases and real or elliptic Ginibre).

**Keyword hits, other anchors.**
- Fenzl–Lambert: determinantal disk-counting papers. Charlier 2022; Charlier–Lenells 2023; Ameur–Charlier–Cronvall–Lenells 2023;
  Byun–Lee 2026; Le Doussal–Schehr 2025; Bourgade–Le Doussal–Schehr 2026; Ma–Wang 2024; Ma–Meng 2026.
- NS 2012 and BYY: cumulant-method papers for other functionals. Gass 2023 (real zeros); Heerten–Hirsch–Otto 2023/2025;
  Sakihara–Tsunoda 2026; Feng–Götze–Yao 2023 (determinantal processes on spheres).

**Outcome.** None of these works contains an MDP or an exact JLM constant for the GEF disk count.

### 5.2 OpenAlex relevance searches
These are loose relevance matches over title, abstract and full text. The top 15 were inspected in each case.

| Query | Hits | Top results |
|---|---|---|
| moderate deviations zeros Gaussian entire function | 105,782 | FHKR 2026, FKP 2024, Krishnapur 2006, Tsirelson V, Buckley–Sodin, Waknin; nothing new |
| large deviations number of zeros Gaussian entire function | 383,363 | Kuryliak–Skaskiv (hole probabilities), Krishnapur 2006, Sodin 2009, Hough 2005, HKR 2022; nothing new |
| variance number of zeros Gaussian entire function disk | 27,236 | Kiro–Nishry, Zhu–Guo, HKR 2022, Haimi–Odelius–Romero, Shiffman–Zelditch 2005, NSV; nothing new |

### 5.3 arXiv API (abstract field unless noted)
| Query | Hits |
|---|---|
| abs:"moderate deviations" AND abs:zeros AND abs:Gaussian | 8 (Tsirelson V, FHKR; the rest unrelated) |
| abs:"moderate deviation" AND abs:"Gaussian entire" | 2 (Tsirelson V, FHKR) |
| abs:"large deviations" AND abs:"Gaussian entire" | 0 |
| abs:"large deviation" AND abs:"random complex zeroes" | 0 |
| abs:"random complex zeroes" | 4 (Tsirelson 2008, NSV, NS 2011, NS 2012) |
| abs:Jancovici | 18 (NSV, Nishry–Yakir, GN survey, Thoma 2022; the rest Coulomb-system physics) |
| abs:"Jancovici" AND abs:"Lebowitz" | 5 (NSV, Nishry–Yakir, GN survey, Thoma, Ganguly–Sarkar) |
| abs:"number variance" AND abs:zeros AND abs:Gaussian | 9 (none on the GEF disk constant beyond the known ones) |
| abs:cumulants AND abs:"Gaussian entire" | 2 (Zhu–Guo, BYY) |
| abs:"moderate deviations" AND abs:Ginibre | 1 (Döring–Eichelsbacher, Wigner determinants) |
| abs:"moderate deviation" AND abs:determinantal AND abs:counting | 1 (Döring–Eichelsbacher 2010) |
| abs:"disk counting" | 21 (determinantal disk-counting papers; others unrelated) |
| abs:"Gaussian entire" AND abs:fluctuations | 4 (Buckley–Sodin, NS 2012, HKR, Abreu–Shirai) |
| abs:"hyperuniform" AND abs:"Gaussian entire" | 2 (HKR, FHKR) |
| abs:"Gaussian analytic" AND abs:"number of zeros" AND abs:disk AND abs:deviation | 1 (FKP 2024) |
| ti:"moderate deviations" AND abs:"point process" | 8 (Poisson, Hawkes, stabilizing functionals) |
| abs:"Gaussian entire" AND submittedDate:[2024–2026] | 7 (listed in §2.2, item 6) |
| abs:zeros AND abs:"Gaussian analytic" AND abs:deviation AND submittedDate:[2023–2026] | 1 (FKP 2024) |
| au:Krishnapur AND au:Yogeshwaran | 1 (arXiv:2411.08848) |
| au:Shiffman AND ti:"asymptotic expansion" AND ti:variance | 1 (arXiv:2001.05550) |
| au:Ai AND au:Hou AND abs:zeros | 16 (2 relevant: arXiv:2608.17509, 2611.24656) |
| au:Ai AND au:Guo AND abs:zeros | 21 (1 relevant: arXiv:2609.06583) |

### 5.4 zbMATH Open (document search API)
| Query | Hits |
|---|---|
| Jancovici-Lebowitz-Manificat | 2 (NSV; Thoma 2024, Coulomb gas overcrowding) |
| moderate deviations zeros Gaussian entire | 3 (FKP 2024; Krishnapur 2006; FHKR 2026) |
| large deviations zeros Gaussian entire function | 3 (Du 2026; Krishnapur 2006; Nishry–Wennman 2024) |
| number variance zeros Gaussian entire | 5 (NSV; Doche–Mendès France 2006; HKR 2022; Kiro–Nishry 2021; Nishry 2013) |

### 5.5 General web search
Four queries, used only to locate primary texts:
- "moderate deviations number of zeros Gaussian entire function disk exact constant Jancovici-Lebowitz-Manificat";
- "moderate deviation principle zero counting Gaussian analytic function zeros disk 2025 2026 arXiv";
- variance constant with "zeta(3/2)" and "8 sqrt(pi)";
- "cumulants of the number of zeros of the Gaussian entire function in a disk ...".

Results:
- Sources found: Tsirelson V, NSV, ICM 2010, Tsirelson 2008, GN survey, Fenzl–Lambert, Waknin 2025, FKP 2024, a 2026 annulus CLT
  preprint (arXiv:2610.34229; a self-dual Szegő GAF), NS 2011, Shiffman–Zelditch 2005 and 2008, Buckley 2014, NS 2012, Gass 2023,
  Zhu–Guo.
- **Two returned summaries were wrong and were discarded.**
  - One asserted an "exact constant $-1/2$" for $n(r)$, citing Tsirelson V. Tsirelson's eq. (1.6) is for smooth $n(r,h)$ normalized by
    $\sigma\|\Delta h\|/r$.
  - The other asserted $O(R)$ cumulants for the disk count, citing NS 2012. The quoted source gives $C_kR^2$ (area order).

### 5.6 Documents read (full text or the relevant sections)
- From the TeX sources:
  - NSV 2008 (TeX `data/src/P042`, §1 and the remark after Thm 1);
  - NS 2011 (TeX `data/src/P064`, §1.2 and Thm 1.1);
  - ICM 2010 (TeX `data/src/P067`, §1.1 and §1.4);
  - Forrester–Honner 1999 (§4);
  - Shiffman–Zelditch 2008 (§1, §2);
  - Shiffman 2021 (§1 and the number-variance display);
  - Kiro–Nishry 2021 (§1, examples);
  - Buckley–Sodin 2017 (§1);
  - Sodin–Tsirelson I (variance section);
  - GN survey 2018 (§5);
  - Tsirelson V 2019 (§1);
  - Nishry–Yakir 2025 (introduction);
  - Fenzl–Lambert 2022 (§§1–2);
  - FHKR 2026;
  - Krishnapur–Yogeshwaran 2026 (abstract, introduction and the GEF examples);
  - Zhu–Guo 2026.
- From the arXiv full page text: Buckley 2014 (eq. (1), Theorems 1–2).
- Abstracts only: Ai–Fang–Hou 2026, Ai–Guo–Zhou 2026, Kopelevitch 2026, FKP 2024, Waknin 2025.
- Not opened: Shirai 2006 (no abstract in the index; described from Fenzl–Lambert §2 and the GN survey), Jancovici–Lebowitz–Manificat
  1993, Prosen (FH ref. [10]).

### 5.7 Earlier searches
`catalog/openness/C1_random_zeros.md` (2026-12-06) records:
- P067-Q6:
  - OpenAlex full text "Jancovici-Lebowitz-Manificat" → 30;
  - cites:W2516520039 (GN CPAM) → 24;
  - arXiv abs:Jancovici AND abs:Lebowitz → 5;
  - arXiv abs:"moderate deviations" AND abs:zeros AND abs:gaussian → 8;
  - arXiv abs:"large deviations" AND abs:"entire function" → 2;
  - web: two phrasings, nothing new.
- P067-Q7: OpenAlex full text "moderate deviations" Tsirelson "Gaussian entire function" → 10.

None of these found an exact constant on $(\frac12,1]$ for the GEF.
