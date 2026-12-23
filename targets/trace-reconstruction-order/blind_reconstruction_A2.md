Curated by Paata Ivanisvili

# N203, part A2 — independent blind reconstruction

- Statements: `blind_statements_A2.md`, md5 `3918f863717c3595de8d4ee68041f47b`. Rules: `/tmp/work/RULES_BLIND2.md`. No other file of the target folder, no sheet N203 and no git history was opened. No hints file was used (level 1).
- Work: 07:07–07:25 PT and from 08:37 PT (the first session ended with a tool error before a report was saved). First version of this report: 08:50 PT.
- Code: `code_blind_A2/` (all scripts run with `nice -n 10`, one core).

## Verdicts

| Statement | Verdict | Remark |
|---|---|---|
| O1 | VALID | proved in a stronger, localized form (O1-loc below) with an explicit absolute \(c_*\) |
| O1, "moreover" | VALID | \(C_{L,s}=\lVert\tau\rVert_1A_s\), where \(\sigma(x)=(1-x)^s\tau(x)\) |
| O2 | VALID | Chebyshev's inequality for the lengths of the traces |
| O3 | VALID | needs the localized form of O1, which the proof of O1 gives |
| O4, first inequality | VALID | orthogonality of the products \(\prod_{v\in S}Z_v\) |
| O4, second inequality | INVALID as stated; VALID if \(S_0\ge1\) | counterexample with \(b=1\), \(d=0\), \(S_0=1/w_1\), \(S_1=1\) |
| O3' | VALID | induction on \(\mathbb E_V[B(V)^2]\) |
| O4' | VALID if \(S_0\ge1\) (even with \(S_b^{-d-2(b+1)}\)) | for \(S_0<1\): not decided |

## 0. Notation and three facts about the binomial law

\(b_N(k)=2^{-N}\binom Nk\) (\(0\) outside \(0\le k\le N\)); \(\Delta f(k)=f(k)-f(k-1)\); \((f*b)(h)=\sum_zf(z)b(h-z)\). For a finitely supported \(f\) let \(m_0(f)=\sum_zf(z)\), \(m_1(f)=\sum_z zf(z)\).

**(F1)** For \(s\ge1\): \(\sup_k|\Delta^sb_N(k)|\le A_sN^{-(s+1)/2}\) with \(A_s=\pi^{-1}2^{(3s+1)/2}\Gamma(\frac{s+1}2)\) (\(A_1=4/\pi\), \(A_2\approx3.19\)).
*Proof.* \(b_N(k)=\frac1{2\pi}\int_{-\pi}^{\pi}(\frac{1+e^{i\theta}}2)^Ne^{-ik\theta}d\theta\), so \(\Delta^sb_N(k)=\frac1{2\pi}\int(1-e^{i\theta})^s(\frac{1+e^{i\theta}}2)^Ne^{-ik\theta}d\theta\). With \(|1-e^{i\theta}|=2|\sin\frac\theta2|\), \(|\frac{1+e^{i\theta}}2|=|\cos\frac\theta2|\), \(|\sin t|\le|t|\) and \(\cos t\le e^{-t^2/2}\) on \([0,\frac\pi2]\) (all Taylor coefficients of \(\log\cos\) are negative):
\(|\Delta^sb_N(k)|\le\frac{2^{s+1}}\pi\int_0^\infty t^se^{-Nt^2/2}dt=\frac{2^s}\pi(\frac2N)^{\frac{s+1}2}\Gamma(\frac{s+1}2)\). \(\square\) (Numerically sharp for \(s=1,2\): `o1_numeric.txt`, part (3).)

**(F2)** (de Moivre–Laplace local limit theorem) \(\sup_k|\sqrt N\,b_N(k)-\sqrt{2/\pi}\,e^{-(2k-N)^2/(2N)}|\to0\) as \(N\to\infty\). Consequently there are absolute \(c_1>0\) (e.g. \(c_1=1/20\)) and \(N_*\) such that for \(N\ge N_*\):
(i) \(b_N(k)\ge c_1/\sqrt N\) whenever \(|2k-N|\le2\sqrt N+2\);
(ii) \(|\Delta b_N(k)|\ge c_1/(2N)\) for all \(k\in J_N:=\{k\in\mathbb Z:\frac{\sqrt N}2\le2k-N-1\le\sqrt N\}\).
For (ii): \(\Delta b_N(k)=b_N(k-1)\frac{N+1-2k}k\), \(k\le N\), and (i) applies to \(k-1\). \(J_N\) is an interval of integers of length about \(\sqrt N/4\), nonempty for \(N\ge16\).

**(F3)** (Taylor expansion) If \(f\) is supported in \([0,L-1]\), then \((f*b_N)(h)=m_0(f)b_N(h)-m_1(f)\Delta b_N(h)+R(h)\) with \(|R(h)|\le\frac{L^2}2\lVert f\rVert_1\sup|\Delta^2b_N|\).
*Proof.* For \(z\ge0\): \(b(h-z)=b(h)-z\Delta b(h)+\sum_{k=0}^{z-1}\sum_{l=0}^{k-1}\Delta^2b(h-l)\). \(\square\)

## 1. Theorem O1

For \(D\ge1\) let \(P=\{\sigma=1\}\), \(M=\{\sigma=-1\}\) and \(f_D=\mathbf 1_{P\cap(P-D)}-\mathbf 1_{M\cap(M-D)}\); put \(f_0=\sigma\).

**Identity.** \(\sigma(z)\chi(z+D)+\chi(z)\sigma(z+D)=2f_D(z)\) for \(D\ge1\) (check the nine cases of \((\sigma(z),\sigma(z+D))\)). Hence \(g_1=f_0*b_N\) and \(g_2(\cdot,D)=2f_D*b_N\).

**Lemma A.** If \(\sigma\ne0\), then \((m_0(f_D),m_1(f_D))\ne(0,0)\) for some \(D\in\{0,\dots,L-1\}\).

*Proof.* Suppose all these moments vanish. Let \(p(x)=\sum_{z\in P}x^z\), \(m(x)=\sum_{z\in M}x^z\). \(m_0(f_0)=0\) gives \(|P|=|M|\), so \(P,M\ne\emptyset\) (as \(\sigma\ne0\)). \(m_0(f_D)=0\) says that \(P\) and \(M\) have the same number of pairs at distance \(D\) (\(D\ge1\); for \(D\ge L\) both are \(0\)). Hence
\[R(x):=p(x)p(1/x)=m(x)m(1/x).\]
For \(D\ge1\), \(\sum_{a,b\in P,\,b-a=D}(a+b)=2\sum_{a\in P\cap(P-D)}a+D\,r_P(D)\), so \(m_1(f_D)=0\) (with the equal pair counts) says that these sums agree for \(P\) and \(M\); for \(D=0\) this is \(m_1(f_0)=0\), and negative \(D\) follow by symmetry. These sums are the coefficients of \(\partial_y[p(y/x)p(xy)]_{y=1}=x p'(x)p(1/x)+x^{-1}p'(1/x)p(x)\). With \(\varphi_p=xp'/p\) we get \(R(x)[\varphi_p(x)+\varphi_p(1/x)]=R(x)[\varphi_m(x)+\varphi_m(1/x)]\), and \(R\not\equiv0\). If \(p(x)=x^k\prod_{i=1}^n(x-\alpha_i)\) (\(\alpha_i\ne0\); leading coefficient \(1\)), then
\[\varphi_p(x)+\varphi_p(1/x)=(2k+n)+\sum_i\Bigl[\frac{\alpha_i}{x-\alpha_i}-\frac{\alpha_i^{-1}}{x-\alpha_i^{-1}}\Bigr].\]
Its residue at \(\gamma\ne0\) is \(\gamma(n_p(\gamma)-n_p(1/\gamma))\) (\(n_p\) = multiplicity of a root), and its value at \(\infty\) is \(2k+n=\min P+\max P\). The identity \(R_p=R_m\) gives \(n_p(\gamma)+n_p(1/\gamma)=n_m(\gamma)+n_m(1/\gamma)\). Together, \(n_p(\gamma)=n_m(\gamma)\) for all \(\gamma\ne0\) (for \(\gamma=\pm1\) directly from \(R\)). As both polynomials have leading coefficient \(1\), \(p(x)=x^tm(x)\) for some integer \(t\), and \(\min P+\max P=\min M+\max M\) gives \(t=0\). So \(P=M\), impossible for disjoint nonempty sets. \(\square\)

Exhaustive check: `lemma_moments.py`, all nonzero \(\sigma\) with \(L\le11\) (`lemma_moments.txt`; also the identity).

**O1-loc (stronger form).** Let \(c_*=c_1/4\). There is \(N_0(L)\) such that for \(N\ge N_0(L)\) and every nonzero \(\sigma\in\{-1,0,1\}^L\) there is \(D\in\{0,\dots,L-1\}\) with \(|F_D(h)|\ge c_*/N\) for **all** \(h\in J_N\), where \(F_0=g_1\) and \(F_D=g_2(\cdot,D)\) for \(D\ge1\).

*Proof.* Take \(D\) from Lemma A, \(f=f_D\); \(\lVert f\rVert_1\le L\), \(|m_1(f)|\le L^2\). If \(m_0(f)\ne0\): by (F3), (F1), (F2)(i), \(|f*b_N(h)|\ge c_1N^{-1/2}-(L^2A_1+L^3A_2)N^{-1}\ge c_*/N\) on \(\{|2h-N|\le2\sqrt N+2\}\supset J_N\) for large \(N\). If \(m_0(f)=0\ne m_1(f)\): \(|f*b_N(h)|\ge|\Delta b_N(h)|-\frac12L^3A_2N^{-3/2}\ge\frac{c_1}{2N}-\frac{L^3A_2}{2N^{3/2}}\ge\frac{c_1}{4N}\) on \(J_N\) once \(\sqrt N\ge2L^3A_2/c_1\). The factor \(2\) in \(g_2\) only helps. \(\square\)

O1 follows, since \(J_N\ne\emptyset\). Numerically the worst \(\sigma\) is \((1,-1)\) with \(N\max|g_1|\to2\sqrt{2/\pi}e^{-1/2}\approx0.968\); on \(J_N\) the minimum over all \(\sigma\) with \(L\le6\) of \(\max_D\min_{J_N}N|F_D|\) is \(\approx0.72\) (`o1_numeric.txt`).

**"Moreover".** \(\sum_z\sigma_zz^i=0\) for \(i<s\) is equivalent to \(\sigma^{(i)}(1)=0\) for \(i<s\) (the operators \((x\frac d{dx})^i\) and \(\frac{d^i}{dx^i}\) at \(x=1\) are triangular combinations of each other), i.e. \(\sigma(x)=(1-x)^s\tau(x)\) with \(\tau\in\mathbb Z[x]\) of degree \(\le L-1-s\), \(\lVert\tau\rVert_1\le C_{L,s}'\). Then \(g_1=\sigma*b_N=\tau*\Delta^sb_N\) and \(|g_1|\le\lVert\tau\rVert_1A_sN^{-(s+1)/2}\) by (F1). Check: Thue–Morse words, `o1_numeric.txt`, part (2). \(\square\)

## 2. Lemma O2

Let \(\ell_k\sim\mathrm{Bin}(km,p)\) be the length of the trace of \(w^k\) (each of the \(km\) bits survives independently with probability \(p\)). For any threshold \(T\), \(1-\mathrm{TV}=\sum_x\min(P_k(x),P_{k+1}(x))\le\sum_{|x|\ge T}P_k(x)+\sum_{|x|<T}P_{k+1}(x)=\Pr(\ell_k\ge T)+\Pr(\ell_{k+1}<T)\). With \(T=(k+\frac12)mp\) and Chebyshev's inequality (variances \(kmpq\) and \((k+1)mpq\), deviation \(mp/2\)):
\(1-\mathrm{TV}\le\frac{4kmpq}{(mp)^2}+\frac{4(k+1)mpq}{(mp)^2}=\frac{4(2k+1)q}{mp}\). \(\square\)

## 3. Model M, Proposition O3

**Recursion.** For a vertex \(x\) and a set \(S\) of leaves below \(x\) let \(a(t)=\mathbb E[\prod_{v\in S}n_v]\) for the subtree of \(x\) started with type \(t\); write \(a(t)=A+Bt\), so \(B=c_x(S)/2\) and \(A+B=a(+1)\in[0,1]\). Let \(I\) be a vertex of level \(j\) with shift \(Y\). (a) If \(S\) lies below one child \(h\): \(c_I(S)=c_h(S)\,G_1(h)\), \(G_1(h)=\mathbb E\sigma(h-Y)\). (b) If \(S=S_1\cup S_2\) with \(S_k\) below the children \(h_1<h_2=h_1+D\) and both have the same function \(a\) (same relative position; subtrees of one level are identically distributed, and independent given their types), then
\[c_I(S)=2(A+B)B\,(G_1(h_1)+G_1(h_2))-2B^2\,G_2(h_1,D),\]
\(G_2(h,D)=\mathbb E[\sigma(h-Y)\chi(h+D-Y)+\chi(h-Y)\sigma(h+D-Y)]\).
*Proof of (b).* Given \(Y\) and \(t_I\), \(a(t_{h_k})=u_k+v_kt_I\) with \(u_k=A+B(1-\chi_k)\), \(v_k=B\sigma_k\); the product has \(t_I\)-coefficient \(u_1v_2+u_2v_1\) (and \(t_I^2=1\)), so \(c_I=2\mathbb E[u_1v_2+u_2v_1]\). \(\square\)

In labels \(h\in\{0,\dots,w_j-1\}\), \(G_i(h)=g_i(h+\lfloor N_j/2\rfloor-\lfloor w_j/2\rfloor)\) (functions of O1 for \(Y'\sim\mathrm{Bin}(N_j,\frac12)\)).

**Proof of O3.** By induction on \(j\): every vertex of level \(j\) has a set of \(2^j\) leaves (same relative position for all vertices of the level) with \(|c|\ge2\beta_j\). Level \(0\): \(S=\{v\}\), \(c=0-1\), \(|c|=1=2\beta_0\). Step \(j-1\to j\): \(|B|\ge\beta:=\beta_{j-1}\). By O1-loc there is \(D\) with \(|F_D|\ge c_*/N_j\) on \(J_{N_j}\); \(D=0\) is impossible because \(|g_1|\le\beta c_*/(4N_j)<c_*/N_j\). Choose \(k\in J_{N_j}\) and the label \(h_1=k-\lfloor N_j/2\rfloor+\lfloor w_j/2\rfloor\); then \(0\le h_1\) and \(h_1+D\le\frac{w_j}2+\frac{\sqrt{N_j}}2+L_j\le w_j-1\) because \(w_j\ge4\sqrt{N_j}+2L_j+8\). By (b),
\[|c_I(S)|\ge2B^2\frac{c_*}{N_j}-2|B|\cdot2\cdot\frac{\beta c_*}{4N_j}=\frac{c_*}{N_j}|B|(2|B|-\beta)\ge\frac{c_*\beta^2}{N_j}=2\beta_j,\]
since \(x\mapsto x(2x-\beta)\) is increasing for \(x\ge\beta\). \(\square\)

## 4. Corollary O4

\(G_{+1}-G_{-1}=\sum_Sc(S)\prod_{v\in S}Z_v\). For \(S\ne S'\) the products are orthogonal (a vertex of \(S\triangle S'\) occurs once, \(\mathbb EZ_v=0\), independence), and \(\mathbb E\prod_{v\in S}Z_v^2=\varepsilon_0^{|S|}\). So \(\lVert G_{+1}-G_{-1}\rVert^2=\sum_Sc(S)^2\varepsilon_0^{|S|}\ge4\beta_b^2\varepsilon_0^{2^b}\) by O3. **First inequality VALID.**

Second inequality. Unrolling, \(\beta_b=(\frac{c_*}2)^{2^b-1}2^{-2^b}\prod_jN_j^{-2^{b-j}}\), so \(4\beta_b^2=\frac{16}{c_*^2}(\frac{c_*}4)^{2^{b+1}}\prod_jN_j^{-2^{b+1-j}}\). With \(N_j\le w_j^2\le(S_j/S_{j-1})^2\) and summation by parts,
\(\log\prod_jN_j^{-2^{b+1-j}}\ge-4\log S_b-\sum_{j=1}^{b-1}2^{b+1-j}\log S_j+2^{b+1}\log S_0\). If \(S_0\ge1\), then \(\log S_j\le2^{j-b}\log S_b\) gives \(\ge-(2b+2)\log S_b\), and \(\varepsilon_0^{2^b}=S_0^{-d2^b}\ge S_b^{-d}\); as \(c_*<1\) the claim follows. **VALID for \(S_0\ge1\).**

**Counterexample for \(S_0<1\).** \(b=1\), \(\sigma=(1,-1,-1,1)\) (\(s=2\), so \(|g_1|\le C N^{-3/2}\le c_*/(8N)\) for large \(N\)), \(w_1=\lceil4\sqrt{N_1}+16\rceil\), \(S_1=1\), \(S_0=1/w_1\), \(d=0\) (\(\varepsilon_0=1\)). All hypotheses hold. The claim gives \(\lVert G_{+1}-G_{-1}\rVert^2\ge(c_*/4)^4\), a fixed number. But for \(b=1\) the \(n\)-leaves are \(Y+M\) (\(\tau=+1\)) or \(Y+P\) (\(\tau=-1\)), \(P=\{0,3\}\), \(M=\{1,2\}\), so \(c(S)=0\) for \(|S|\ge3\), and \(\sum_Sc(S)^2=\sum_hg_1(h)^2+\sum_hb(h-1)^2+\sum_hb(h)^2\le C'N_1^{-1/2}\to0\). (Exact values: `code_blind_A2`, to be added.) **Correction: add \(S_0\ge1\).**

## 5. Model M', Proposition O3'

For \(x\) of level \(i\le b-1\) with parent \(P\) (offset \(V_P\sim\mathrm{Bin}(M_i,\frac12)\)), the subtree of \(x\) is determined by \(V_P\) (through \(Y_x\)), \(H_x\), \(V_x\) and deeper variables; given \(V_P=v\) it is independent of the ancestors. Let \(a_x(t,v)=A(v)+B(v)t\) be the expectation of \(\prod_Sn\) for this subtree started with type \(t\) and parent offset \(v\); siblings are independent given their types and the common offset.

**Claim.** Every vertex of level \(i\le b-1\) has a set \(S\) of \(2^i\) leaves (same relative position on the level) with \(\mathbb E_{V\sim\mathrm{Bin}(M_i,1/2)}[B(V)^2]\ge k_i\).
Level \(0\): \(B\equiv-\frac12\), \(\mathbb EB^2=\frac14=k_0\).
Step at \(u\) of level \(j\) (\(1\le j\le b-1\)), children \(h_1,h_2=h_1+D\) with the same function \(A(\cdot)+B(\cdot)t\) of the shared offset \(V_u\): as in (b), with \(H_u\) and \(V_u\) independent,
\[B_u(v)=\mathbb E_{V}[(A+B)B]\,(G_1(h_1,v)+G_1(h_2,v))-K\,G_2(h_1,D,v),\qquad K=\mathbb E_V[B(V)^2]\ge k_{j-1},\]
where \(G_i(\cdot,v)\) are taken for \(Y_u=v+H_u-\lfloor M_j/2\rfloor-\lfloor N_j/2\rfloor+\lfloor w_j/2\rfloor\). By "moreover", \(|G_1|\le\eta_j\); \(|\mathbb E_V[(A+B)B]|\le\sqrt K\). With \((x-y)^2\ge\frac{x^2}2-y^2\):
\(\mathbb E[B_u(V)^2]\ge\frac12K^2\Lambda-4\eta_j^2K\), \(\Lambda=\mathbb E_{V\sim\mathrm{Bin}(M_j)}[G_2(h_1,D,V)^2]\).
*Choice of \(h_1,D\):* \(s_j\ge2\) gives \(m_0(\sigma)=m_1(\sigma)=0\), so Lemma A gives \(D\ge1\), and O1-loc gives \(|F_D|\ge c_*/N_j\) on \(J_{N_j}\). \(G_2(h,D,v)=F_D(h+\lfloor M_j/2\rfloor+\lfloor N_j/2\rfloor-\lfloor w_j/2\rfloor-v)\). Let \(k_c\) be the middle point of \(J_{N_j}\) and \(h_1=\lfloor w_j/2\rfloor+k_c-\lfloor N_j/2\rfloor\) (a valid label with \(h_1+D\le w_j-1\)). Then \(G_2(h_1,D,V)\) is evaluated in \(J_{N_j}\) whenever \(|V-\lfloor M_j/2\rfloor|\le\sqrt{N_j}/8-2\), an event of probability \(\ge c_5\sqrt{N_j}/\sqrt{M_j+N_j}\) (absolute \(c_5\); \(b_M(v)\ge c/\sqrt M\) for \(|v-M/2|\le\sqrt M+1\), and probability \(1\) if \(M=0\)). Hence \(\Lambda\ge c_*^2c_5N_j^{-3/2}(M_j+N_j)^{-1/2}=\lambda_j\) with \(c_4=c_*^2c_5\).
*Conclusion of the step:* \(f(K)=\frac12\Lambda K^2-4\eta_j^2K\) is increasing for \(K\ge k_{j-1}\) (as \(4\eta_j^2\le\frac14k_{j-1}^2\lambda_j\)), and \(f(k_{j-1})\ge\frac12\lambda_jk_{j-1}^2-\frac1{16}\lambda_jk_{j-1}^2\ge k_j\) (\(k_{j-1}\le\frac14\)).
**Root.** \(Y_R\) is a plain binomial shift, and the children share \(V_R\). With \(K\ge k_{b-1}\), O1-loc (and \(D\ge1\) since \(|g_1|\le\eta_b<c_*/N_b\)):
\(|c_R(S)|\ge2K\frac{c_*}{N_b}-4\eta_b\sqrt K\ge\frac{c_*}{N_b}(2K-k_{b-1}\sqrt K)\ge\frac{c_*}{N_b}k_{b-1}\) (using \(4\eta_b\le k_{b-1}c_*/N_b\); \(2K-k\sqrt K\) is increasing for \(K\ge k\) and equals \(\ge k\) at \(K=k\le1\)). \(\square\) (For \(b=1\) the children are leaves and \(K=\frac14\).)

## 6. Corollary O4'

As in §4, \(\lVert G_{+1}-G_{-1}\rVert^2\ge(k_{b-1}c_*/N_b)^2\varepsilon_0^{2^b}\). \(\lambda_j\ge c_4w_j^{-4}\) (as \(M_j+N_j\le w_j^2\)), so \(\log k_{b-1}\ge-C2^b-4\sum_{j=1}^{b-1}2^{b-1-j}\log w_j\), and with \(w_j\le S_j/S_{j-1}\), summation by parts, \(S_0\ge1\) and \(\log S_j\le2^{j-b+1}\log S_{b-1}\): \(\sum_{j=1}^{b-1}2^{b-1-j}\log w_j\le\frac b2\log S_{b-1}\le\frac b4\log S_b\). With \(N_b\le S_b\) and \(\varepsilon_0^{2^b}\ge S_b^{-d}\): \(\lVert G_{+1}-G_{-1}\rVert^2\ge S_b^{-d-2(b+1)}e^{-C2^b}\), better than claimed. The proof uses \(S_0\ge1\) (as in O4); whether O4' holds for \(S_0<1\) is not decided here.

## 7. Literature

To be done after the proofs (rules).
