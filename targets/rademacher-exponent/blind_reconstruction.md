STATUS (2026-12-07 23:02 UTC, blind reconstructor, level 1): COMPLETE (proofs written; numerics run). R1 VALID, R2 VALID,
R3 VALID (exponent 4; the NNS bad subspace must be redefined through $T_E$ plus one dimension for $b$, see F-1/F-2/F-4),
R4 VALID (elementary). No forbidden file was read.

# Blind reconstruction (level 1) — target rademacher-exponent, claims R1–R4

Curated by Paata Ivanisvili

**Level:** 1 (statements only). **Read:** `targets/ROLES.md`, `blind_statements.md`, `NOTE.md` §§1–3 (up to the end of §3.6),
the NNS TeX `data/src/P090/` in full (main file, the example in §4, Appendices A–C). **Not read:** `NOTE.md` §4 and later,
`constructor_A.md`, any audit file, `AUDIT.md`. **Comparison with the written proof:** not done here, because the written proof
is in a file I may not read. The coordinator should compare. Code: `code_blind/checks.py` (output in `code_blind/checks_output.txt`).

## Verdicts

| Claim | Verdict | Key idea |
|---|---|---|
| R1 | **VALID** | Take an orthonormal basis $g_1,\dots,g_d$ of a subspace on which $T_E<\nu/2$ and put $K=\sum_j\lvert g_j\rvert^2$. For each fixed $\theta$, $K(\cdot,\theta)=\xi^{T}M_\theta\xi$ with $M_\theta$ (a finite truncation of) a rank-$d$ orthogonal projection: operator norm $\le 1$ and Hilbert–Schmidt norm squared $\le d$. Hanson–Wright gives $\mu\{K<\tfrac34d\}\le2e^{-c_0d}$. A trace argument gives $\tfrac{d\nu}2>\int_EK\ge\tfrac34d(\nu-2e^{-c_0d})$, hence $d<c_0^{-1}\log\frac6\nu$. The gain over NNS comes from the operator-norm term in Hanson–Wright. Bilinear Khintchine sees only the Hilbert–Schmidt norm $\sqrt d$, so it gives a tail $e^{-c\sqrt d}$ and hence their $\log^2$. |
| R2 | **VALID** | Take $E=\{\xi_{2j}=\xi_{2j+1},\ 0\le j<d\}\times[-\frac14,\frac14]$, so $\nu=2^{-d-1}$. On $V=\mathrm{span}\{\varphi_{2j}-\varphi_{2j+1}\}$ one has *exactly* $\int_E\lvert g\rvert^2=(1-\frac2\pi)\,\nu\,\lVert g\rVert^2$. Hence the dimension is $\ge d=\log_2\frac1\nu-1$. A second example: fix $L$ signs and use trigonometric polynomials vanishing at the centre of an arc of length $\asymp L^{-3/2}$. |
| R3 | **VALID** (the inequality and all three corollaries). The suggested substitution needs the corrections F-1, F-2 and F-4 (§3.9). | Run the NNS scheme with $n(x)=\lceil A_1\log\frac2x\rceil$. The bad subspace becomes $\mathrm{Ran}\,1_{[0,\nu/2)}(T_{E'})+\mathbb C\,P_{\rm RF}(1_{E'}b)$, of dimension $\le\lceil c_0^{-1}\log\frac{12}x\rceil\le n$ (R1, plus one dimension for $b$). The long-sections step needs $n\ge160(1+\log\frac{2n}x)$, which is also of order $\log\frac2x$. Each step costs $e^{O(n\log(n/x))}=e^{O(\log^2(2/x))}$ and gains a factor $1+\frac1{4n}$, so a doubling takes about $\log\frac2x$ steps, and there are $\log_2\frac1\mu$ doublings. Hence $\log D(\mu)\lesssim\sum_jj\cdot j^2\asymp\log^4\frac2\mu$. Within the scheme, the exponent is exactly 4. |
| R4 | **VALID** | Apply the $L^2$ Turán lemma on each section $E_\omega$ to the exponential polynomial $\theta\mapsto f(\omega,\theta)-b(\omega)$, which has $N+1$ terms. Use $\lVert f(\omega,\cdot)\rVert_{L^2(\mathbb T)}=\lVert f\rVert_2$ and Jensen. This gives $\lVert f\rVert_2^2\le(\frac{20}{19})^2(A'/\mu(E))^{2N+1}\int_E\lvert f-b\rvert^2$ for every $N$. Exponent 2 is sharp in this class (NNS example). |

---

## 0. Conventions and tools

$\langle u,v\rangle=\int_Q u\bar v\,d\mu$; $P_{\rm RF}$ is the orthogonal projection of $L^2(Q)$ onto $L^2_{\rm RF}$; $\nu=\mu(E)$;
$T_E=P_{\rm RF}M_{1_E}|_{L^2_{\rm RF}}$, so $\langle T_Eg,g\rangle=\int_E|g|^2$.

**(0.1) Structure of $T_E$.** $\langle T_E\varphi_\ell,\varphi_k\rangle=\int_E\varphi_\ell\bar\varphi_k\,d\mu$, with diagonal entries
$\int_E|\varphi_k|^2=\nu$. So $T_E=\nu I+A_E$, where $A_E$ is the off-diagonal part (NNS §2.7). $A_E$ is Hilbert–Schmidt
with $\|A_E\|_{HS}^2\le\nu-\nu^2$, because $\{\varphi_\ell\bar\varphi_k\}_{k\ne\ell}$ is orthonormal and orthogonal to $1$. I checked this:
$\langle\varphi_\ell\bar\varphi_k,\varphi_{\ell'}\bar\varphi_{k'}\rangle=\mathbb E[\xi_k\xi_\ell\xi_{k'}\xi_{\ell'}]\int e((\ell-k-\ell'+k')\theta)d\theta$
vanishes unless $(k,\ell)=(k',\ell')$ for $k\ne\ell$, $k'\ne\ell'$.

**(0.2) Spectral subspace.** Let $W_E:=\mathrm{Ran}\,1_{[0,\nu/2)}(T_E)$.
- (a) If $g\in L^2_{\rm RF}$ and $g\perp W_E$, then $\int_E|g|^2\ge\frac\nu2\|g\|^2$.
- (b) If $g\in W_E\setminus0$, then $\int_E|g|^2<\frac\nu2\|g\|^2$.
- (c) If $V\subset L^2_{\rm RF}$ is a subspace with $\int_E|g|^2<\frac\nu2\|g\|^2$ on $V\setminus0$, then $\dim V\le\dim W_E$.

Proof: by the spectral theorem, with $\rho_g$ the spectral measure of $g$ for $T_E$. (a) $\langle T_Eg,g\rangle=\int_{[\nu/2,1]}\lambda\,d\rho_g$.
(b) $\int_{[0,\nu/2)}(\frac\nu2-\lambda)\,d\rho_g>0$. (c) If $\dim V>\dim W_E$, some $g\in V\setminus0$ is orthogonal to $W_E$, which contradicts (a).

**(F1) Sections.** Let $f=\sum a_k\varphi_k$. For **every** $\omega$, the series $\sum_ka_k\xi_k(\omega)e(k\theta)$ converges in $L^2(\mathbb T)$ to some
$F(\omega,\cdot)$ with $\|F(\omega,\cdot)\|^2_{L^2(\mathbb T)}=\sum|a_k|^2$. By dominated convergence, $F=f$ $\mu$-a.e. Hence
$\|f(\omega,\cdot)\|_{L^2(\mathbb T)}=\|f\|_2$ for a.e. $\omega$. Shifts $f_t(\omega,\theta)=f(\omega,\theta+t)$ act unitarily on $L^2_{\rm RF}$
($\varphi_k\mapsto e(kt)\varphi_k$), and $b_t=b$ for every random constant $b$.

**(F2) Subgaussian tail.** For $f\in L^2_{\rm RF}$ and $\lambda\ge0$: $\mu\{|f|>\lambda\|f\|_2\}\le4e^{-\lambda^2/4}$. Hence, for every measurable $F\subset Q$ with
$\mu(F)=\eta>0$,
$$\textstyle\int_F|f|^2\,d\mu\le4\eta\,(1+\log\frac4\eta)\,\|f\|_2^2 .$$
*Proof.* Let $S_N=\sum_{|k|\le N}a_k\varphi_k$ and fix $\theta$. Then $\mathrm{Re}\,S_N(\cdot,\theta)=\sum_k\mathrm{Re}(a_ke(k\theta))\xi_k$, and
Hoeffding gives $\mathcal P(|\mathrm{Re}\,S_N|\ge s)\le2e^{-s^2/(2\|f\|^2)}$; the same holds for the imaginary part. So
$\mathcal P(|S_N(\cdot,\theta)|>\lambda\|f\|)\le4e^{-\lambda^2/4}$. Integrate in $\theta$. Since $S_N\to f$ in measure, for $\lambda'<\lambda$ we get
$\mu\{|f|>\lambda\|f\|\}\le4e^{-\lambda'^2/4}$; let $\lambda'\uparrow\lambda$. For the second claim, normalise $\|f\|=1$ and set $s_0=4\log\frac4\eta$. Then
$\int_F|f|^2=\int_0^\infty\mu(F\cap\{|f|^2>s\})ds\le\int_0^\infty\min(\eta,4e^{-s/4})ds=\eta s_0+16e^{-s_0/4}=4\eta\log\frac4\eta+4\eta$. $\square$

**(F3) Turán–Nazarov lemma.** Let $p(t)=\sum_{k=0}^nc_ke^{i\lambda_kt}$ with $\lambda_k$ real and distinct, $J$ an interval, and $F\subset J$ measurable with $m(F)>0$. Then
$\sup_J|p|\le(Am(J)/m(F))^n\sup_F|p|$ (Nazarov, St. Petersburg Math. J. 5 (1994), Thm 1.5; NNS §2.3.1). The $L^2$ form used by NNS,
eq. (2.1), follows directly. Let $F'=\{x\in F:|p(x)|^2\le\frac2{m(F)}\int_F|p|^2\}$; Chebyshev gives $m(F')\ge\frac12m(F)$. Then
$\sup_J|p|^2\le(2Am(J)/m(F))^{2n}\frac2{m(F)}\int_F|p|^2$, hence
$$\textstyle\int_J|p|^2\le m(J)\sup_J|p|^2\le(A'm(J)/m(F))^{2n+1}\int_F|p|^2,\qquad A'=4A.$$

**(F4) Hanson–Wright** (Rudelson–Vershynin, Electron. Commun. Probab. 18 (2013), Thm 1.1). Let $X\in\mathbb R^N$ have independent mean-zero
coordinates with $\|X_i\|_{\psi_2}\le K$, and let $R$ be a real $N\times N$ matrix. Then for $t\ge0$,
$\mathcal P\{|X^TRX-\mathbb EX^TRX|>t\}\le2\exp[-c_{HW}\min(\frac{t^2}{K^4\|R\|_{HS}^2},\frac t{K^2\|R\|})]$, with $c_{HW}$ absolute. For Rademacher $X$, $K=K_R$ is
absolute. Put $c_0:=c_{HW}\min\{\frac1{16K_R^4},\frac1{4K_R^2}\}$.

---

## 1. R1 (dimension lemma) — VALID

**Lemma 1.1 (lower tail).** Let $g_1,\dots,g_d$ be orthonormal in $L^2_{\rm RF}$ and $K:=\sum_{j=1}^d|g_j|^2\in L^1(Q)$. Then
$\mu\{K<\frac34d\}\le2e^{-c_0d}$.

*Proof.* Write $g_j=\sum_ka_{jk}\varphi_k$ with $\sum_ka_{jk}\bar a_{j'k}=\delta_{jj'}$. For $N\in\mathbb N$ put $g^N_j=\sum_{|k|\le N}a_{jk}\varphi_k$ and
$K^N=\sum_j|g_j^N|^2$. Fix $\theta$ and let $U$ be the $(2N+1)\times d$ matrix with entries $U(k,j)=a_{jk}e(k\theta)$. Then
$$\textstyle K^N(\omega,\theta)=\sum_{|k|,|\ell|\le N}M_\theta(k,\ell)\,\xi_k\xi_\ell,\qquad M_\theta=UU^*,\quad M_\theta(k,\ell)=\sum_ja_{jk}\bar a_{j\ell}\,e((k-\ell)\theta).$$
$U^*U=(\sum_{|k|\le N}\bar a_{jk}a_{j'k})_{j,j'}$ is the Gram matrix of truncated orthonormal vectors, so $0\le U^*U\le I_d$. Hence
$\|M_\theta\|=\|U^*U\|\le1$, $\|M_\theta\|_{HS}^2=\mathrm{tr}((U^*U)^2)\le\mathrm{tr}(U^*U)\le d$, and $\mathrm{tr}\,M_\theta=\sum_j\sum_{|k|\le N}|a_{jk}|^2=:d_N\uparrow d$.

Since $\xi$ is real and $\mathrm{Im}\,M_\theta$ is antisymmetric ($M_\theta$ is Hermitian), $\xi^TM_\theta\xi=\xi^TR_\theta\xi$ with $R_\theta=\mathrm{Re}\,M_\theta$ real
symmetric, $\|R_\theta\|\le1$, $\|R_\theta\|_{HS}\le\sqrt d$ and $\mathbb E\,\xi^TR_\theta\xi=d_N$. By (F4), for $t\ge0$,
$\mathcal P_\omega\{K^N(\cdot,\theta)<d_N-t\}\le2\exp(-c_{HW}\min(t^2/(K_R^4d),t/K_R^2))$. Integrating in $\theta$ (Fubini) gives the same bound for $\mu\{K^N<d_N-t\}$.

Since $g^N_j\to g_j$ in $L^2(Q)$, we have $\|K^N-K\|_{L^1}\le\sum_j\|g^N_j-g_j\|(\|g^N_j\|+\|g_j\|)\to0$. Fix $0<\eta<d/8$ and take $N$ large with $d_N>d-\eta$. Then
$\{K<\frac34d\}\subset\{K^N<d_N-(\frac d4-2\eta)\}\cup\{|K^N-K|\ge\eta\}$. Let $N\to\infty$ and then $\eta\to0$:
$\mu\{K<\frac34d\}\le2\exp(-c_{HW}\min(\frac d{16K_R^4},\frac d{4K_R^2}))=2e^{-c_0d}$. $\square$

**Theorem 1.2 (R1).** For every measurable $E$ with $\nu=\mu(E)>0$: $\dim W_E<c_0^{-1}\log(6/\nu)$.

*Proof.* Let $V\subset W_E$ be any finite-dimensional subspace, $d=\dim V\ge1$, with orthonormal basis $g_1,\dots,g_d$, and $K$ as in Lemma 1.1.
By (0.2b), the Hermitian form $G(c)=\int_E|\sum_jc_jg_j|^2$ on $\mathbb C^d$ has all eigenvalues $<\frac\nu2$, so its trace satisfies
$\int_EK=\sum_jG(e_j)<\frac{d\nu}2$. On the other hand,
$$\textstyle\int_EK\ge\frac34d\,\mu(E\cap\{K\ge\frac34d\})\ge\frac34d\,(\nu-2e^{-c_0d}).$$
Hence $\nu-2e^{-c_0d}<\frac23\nu$, i.e. $e^{-c_0d}>\nu/6$, i.e. $d<c_0^{-1}\log(6/\nu)$. Since every finite-dimensional subspace of
$W_E$ obeys this bound, so does $W_E$ itself (in particular it is finite-dimensional). $\square$

**Remarks.** (i) *Where the improvement over NNS comes from.* The moment bound $\|\sum_{k\ne\ell}a_{k\ell}\xi_k\xi_\ell\|_p\le Cp\|a\|_{HS}$
(bilinear Khintchine, NNS §2.3.3) uses only $\|M_\theta\|_{HS}=\sqrt d$. With $p\asymp\sqrt d$ it gives $\mu\{K<\frac34d\}\le e^{-c\sqrt d}$, hence only
$d\lesssim\log^2(1/\nu)$, the NNS order. Hanson–Wright also uses $\|M_\theta\|\le1$ and gives $e^{-cd}$. The $e^{-cd}$ rate is sharp: for
$g_j=(\varphi_{2j}-\varphi_{2j+1})/\sqrt2$ one gets $K=d-\cos(2\pi\theta)\sum_j\xi_{2j}\xi_{2j+1}$.
(ii) The same proof with threshold $(1-\epsilon)\nu$ gives $\dim\mathrm{Ran}\,1_{[0,(1-\epsilon)\nu)}(T_E)\le C\epsilon^{-2}\log\frac C{\epsilon\nu}$. The upper
tail of $K$ similarly bounds the number of eigenvalues of $T_E$ above $(1+\epsilon)\nu$. This last bound is **not** needed in R3 (see F-1).
(iii) Lemma 1.1 and Theorem 1.2 use only that the real coefficients $\xi_k$ are independent, with mean zero, unit variance and a uniform
$\psi_2$ bound.

---

## 2. R2 (sharpness) — VALID

**Proposition 2.1.** For $d\ge1$ and $0<\epsilon\le\frac14$ let $A_d=\{\xi_{2j}=\xi_{2j+1},\ 0\le j<d\}$ and $E=A_d\times[-\epsilon,\epsilon]$, so that
$\nu=2^{1-d}\epsilon$. Then $\dim W_E\ge d$. With $\epsilon=\frac14$, $\nu=2^{-d-1}$ and $\dim W_E\ge\log_2\frac1\nu-1$. More generally, for every
$\nu\in(0,\frac14]$ there is such an $E$ with $\mu(E)=\nu$ and $\dim W_E\ge\lfloor\log_2\frac1\nu\rfloor-1$.

*Proof.* Let $V=\mathrm{span}\{h_j=\varphi_{2j}-\varphi_{2j+1}:0\le j<d\}$. The $h_j$ are orthogonal with $\|h_j\|^2=2$. For $g=\sum c_jh_j$ we have
$\|g\|^2=2\sum|c_j|^2$, and on $A_d$:
$$\textstyle g(\omega,\theta)=(1-e(\theta))\sum_jc_j\xi_{2j}(\omega)e(2j\theta).$$
$A_d$ is determined by the products $\xi_{2j}\xi_{2j+1}$, which are independent of $(\xi_{2j})_{j<d}$. So under $\mathcal P(\cdot|A_d)$ the $\xi_{2j}$ are still i.i.d.
Rademacher, and $\mathbb E[1_{A_d}|\sum_jc_j\xi_{2j}e(2j\theta)|^2]=2^{-d}\sum|c_j|^2$ for every $\theta$. Therefore
$$\textstyle\int_E|g|^2=2^{-d}\sum_j|c_j|^2\int_{-\epsilon}^{\epsilon}|1-e(\theta)|^2d\theta=2^{-d}\sum_j|c_j|^2\Big(4\epsilon-\frac{2\sin2\pi\epsilon}{\pi}\Big)
=\Big(1-\frac{\sin2\pi\epsilon}{2\pi\epsilon}\Big)\,\nu\,\|g\|^2 .$$
The factor increases in $\epsilon$ and equals $1-\frac2\pi<0.37<\frac12$ at $\epsilon=\frac14$. By (0.2c), $\dim W_E\ge\dim V=d$.

For a prescribed $\nu\le\frac14$, take $d=\lfloor\log_2\frac1\nu\rfloor-1\ge1$ and $\epsilon=\nu2^{d-1}\le\frac14$. $\square$

**Proposition 2.2 (second example).** Let $L\ge2$, $\epsilon=1/(10L^{3/2})$, $X_L=\{\xi_0=\dots=\xi_{L-1}=1\}$ and $E=X_L\times[-\epsilon,\epsilon]$, so
$\nu=2^{1-L}\epsilon$. Then $\dim W_E\ge L-1\ge\log(1/\nu)-1$ for $L\ge30$.

*Proof.* Take $V=\{\sum_{k<L}c_k\varphi_k:\sum c_k=0\}$. On $E$, $g=P(e(\theta))$ with $P(z)=\sum c_kz^k$ and $P(1)=0$. Then
$|P(e(\theta))|=|\sum c_k(e(k\theta)-1)|\le2\pi|\theta|(\sum k^2)^{1/2}\|c\|\le2\pi\epsilon L^{3/2}\|g\|/\sqrt3$. So
$\int_E|g|^2\le\nu\sup_E|g|^2\le(2\pi/(10\sqrt3))^2\nu\|g\|^2<0.14\,\nu\|g\|^2$. Finally, $\log\frac1\nu=(L-1)\log2+\log10+\frac32\log L\le L$ for $L\ge30$. $\square$

**Remarks.** Both examples give $\dim W_E/\log\frac1\nu\to1/\ln2\approx1.44$. So the best constant in R1 satisfies $c_0^{-1}\ge1/\ln2$. The mechanism is the
NNS one: fixing $d$ signs (or $d$ sign products) costs $2^{-d}$ in measure, and on that event a $d$-dimensional subspace of $L^2_{\rm RF}$
consists of functions vanishing at $\theta=0$. Numerics (evidence only, §5) confirm the exact factor $1-\frac2\pi$ and $\dim=L-1$, and show that, over the
product family "fixed signs × arc", the ratio $\dim W_E/\log(6/\nu)$ increases to about $1.22$ at $L=60$, below $1/\ln2$.

---

## 3. R3 ($\kappa^*\le4$) — VALID; the NNS scheme with $n\asymp\log(2/\mu)$ gives exactly exponent 4

### 3.1 Statement proved
For $x\in(0,1]$ let $D(x)$ be the best constant as in the task file (sets with $\mu(E)\ge x$). $D$ is nonincreasing and $D\ge1$
(take $E=Q$, $b=0$). **Claim:** $\log D(\mu)\le A_7\log^4(2/\mu)$ for all $\mu\in(0,1]$, with $A_7$ absolute. In particular
$\int_E|f-b|^2>0$ for every admissible triple $(E,f,b)$.

### 3.2 NNS lemmas used (verified line by line in Appendices A–C; valid for every $n\ge1$, absolute constants)
- **Lemma 2.1 (approximate spectrum).** If $g\in{\rm Exp}_{\tt loc}(n,\tau,\varkappa,\mathcal H)$, there are $n$ distinct reals $\Lambda$ with
  $\sum_m\|\hat g(m)\|^2\Theta^2_{\tau,\Lambda}(m)\le(A_0n)^{4n}\varkappa^2$. Checked:
  - $\delta=1/(8n(n+1))$, and Lemma A.1, $m(V_G)<\tau^2m(G)$; the inequality $\sum_{s\tau/2<k<s\tau}k<\tau^2s^2$ holds in all cases.
  - Claim U, via Turán with exponent $n$ for $n+1$ terms.
  - Covering $S$ by $\le n$ intervals; the counts of good and bad $t$ (they use $m(G)=2n(n+1)\delta/\tau=1/(4\tau)$).
  - Zero normalisation: $|z-\zeta|/|z-z_j|\le2/(1+|z_j|)$ on $|z|=1$, checked by monotonicity in $\cos\varphi$.
  - The choice of $t_0$: $m(\tilde G)\le8\delta n^2/\tau$, so the bad set has measure $<\tau/2$.
  - The bound $|q_{t_0}(e(t_0m))|\ge\delta^n\Theta(m)$ on $\bigcup I_j$.
  - Total constant: $4(n+1)(A/\delta)^{2n}+\delta^{-2n}\le(A_0n)^{4n}$.
- **Lemma 2.2 (local approximation).** For $M>1$ with $1/(M\tau)\in\mathbb N$ there are $\Phi\ge0$ with $\|\Phi\|_2\le(A_0n)^{2n}\varkappa$ and, on each partition
  interval $J$, exponential polynomials $p^J\in{\rm Exp}(\Lambda,\Omega)$ with $|g-p^J|\le M^n\Phi$ a.e. on $\Omega\times J$. Checked:
  - Lemma B.1: repeated integration gives the bound $m(J)^{n-1}\int_J|h|$.
  - $|m-\lambda_j|\le\frac3\tau\theta_\tau(m-\lambda_j)$ for $m\in I_k$, $\lambda_j\in\tilde I_k$, and $\theta_\tau(m-\lambda_j)=1$ for $\lambda_j\notin\tilde I_k$.
  - The $L^2$ bound for the maximal function, and $\|\Phi\|\le(1+nC(6\pi)^n)(A_0n)^{2n}\varkappa$.
- **Lemma 2.3 (spreading).** Let $g\in{\rm Exp}_{\tt loc}(n,\tau,\varkappa,L^2(\Omega))$ with $\tau<1$ and $\Delta:=\Delta_{n\tau}(E)>0$. Then there is
  $\tilde E=E\cup W\supset E$, **depending only on $(E,n,\tau)$**, with $\mu(\tilde E)\ge\mu(E)+\frac12\Delta$ and
  $\int_{\tilde E}|g-b|^2\le(A_2n^3/\Delta^2)^{2n+1}(\int_E|g-b|^2+\varkappa^2)$ for every $b\in L^2(\Omega)$. Checked:
  - Lemma C.1: on white intervals, the $L^2$ Turán lemma for $p^J-b$ (at most $n+1$ terms) gives $(C/\gamma)^{2n+1}$; the proof gives $M^{2n}$ (see F-3).
  - Lemma C.2: $\mu(W\cap E^c)\ge\Delta-\gamma-n/M$.
  - Case 1: $M\in[M_1,2M_1]$ with $M_1=8n/\Delta$ exists because $1/(M_1\tau)\ge1$; $\gamma=\Delta/8$.
  - Case 2: $M=1/\tau$, $\gamma=\Delta/2$, using the set $L=\{\delta(\omega)>\Delta/2\}$.
  - $W$ is defined through $M,\gamma$, which depend only on $n,\tau,\Delta$; hence the independence of $\tilde E$ from $g$, $\varkappa$, $b$.

### 3.3 The bad subspace with the random constant (replaces NNS §2.10)
**Lemma 3.1.** Let $F\subset Q$ with $y=\mu(F)>0$ and $b\in L^2(\Omega)$. Put $V_{F,b}:=W_F+\mathbb C\,P_{\rm RF}(1_Fb)$. Then
$\dim V_{F,b}\le\lceil c_0^{-1}\log(6/y)\rceil$, and for all $g\in L^2_{\rm RF}\ominus V_{F,b}$ and $c\in\mathbb C$:
$\int_F|g-cb|^2\ge\frac y2\|g\|_2^2$.

*Proof.* The dimension bound is R1 plus one. Expanding,
$\int_F|g-cb|^2=\langle T_Fg,g\rangle-2\mathrm{Re}(\bar c\langle g,1_Fb\rangle)+|c|^2\int_F|b|^2$. Here $\langle g,1_Fb\rangle=\langle g,P_{\rm RF}(1_Fb)\rangle=0$,
and $\langle T_Fg,g\rangle\ge\frac y2\|g\|^2$ by (0.2a). $\square$

So the bad subspace of NNS, which involves $b$, **is controlled by R1 at the cost of one extra dimension**, provided it is redefined through
$T_F$ rather than through $|\sigma_j(A_F)|\ge y/2$ (F-1).

### 3.4 Choice of $n$
For $x\in(0,\frac9{10})$ put $n(x)=\lceil A_1\log\frac2x\rceil$ with $A_1=\max\{10^4,\,3.3c_0^{-1}+1.3\}$. Write $L=\log\frac2x>0.79$. Then:
- **(N1)** $n(x)\ge\lceil c_0^{-1}\log\frac{12}x\rceil$, since $\lceil c_0^{-1}(\log6+L)\rceil\le c_0^{-1}(2.3L+L)+1.3L$.
- **(N2)** $n(x)\ge2$.
- **(N3)** $n(x)\ge160(1+\log\frac{2n(x)}x)$, since $A_1L-160(1+L+\log(A_1L+1))>0$ at $L=0.79$ and is increasing in $L$.

Moreover $n(\cdot)$ is nonincreasing and $n(x)\le2A_1\log\frac2x$.

### 3.5 One step: the dichotomy for a set $E$ with $\mu(E)=x\in(0,\frac9{10})$, $n=n(x)$
**(C$_E$)** means $\sup_t\Delta_t(E)\ge\frac x{2n}$, where $\Delta_t(E)=\mu((E+t)\setminus E)$.

**Case A: (C$_E$) fails. Many long sections (NNS §2.13–2.14).** Claim: $\|f\|^2\le\frac4x\int_E|f-b|^2$.

Let $\Omega_1=\{m(E_\omega)>1-\frac1n\}$. By Fubini, $\int_0^1\Delta_tdt=\int_\Omega m(E_\omega)(1-m(E_\omega))d\mathcal P$, and this is $<\frac x{2n}$.
On $\Omega\setminus\Omega_1$ we have $m(E_\omega)\le n\,m(E_\omega)(1-m(E_\omega))$. Hence $\int_{\Omega\setminus\Omega_1}m(E_\omega)<\frac x2$, so
$\mathcal P(\Omega_1)>\frac x2$; also $\mathcal P(\Omega_1)\le\frac n{n-1}x\le2x$ by (N2).

Split $\int_E|f-b|^2\ge\int_{\Omega_1}\int_{E_\omega}|f-b|^2=({\rm I})-({\rm II})$:
- $({\rm I})=\int_{\Omega_1}\int_{\mathbb T}|f-b|^2\ge(\frac{19}{20})^2\|f\|^2\mathcal P(\Omega_1)\ge\frac9{20}x\|f\|^2$, by (F1) and $|b|<\|f\|/20$.
- $({\rm II})=\int_F|f-b|^2$ with $F=\{\omega\in\Omega_1,\theta\notin E_\omega\}$ and $\mu(F)\le\mathcal P(\Omega_1)/n\le2x/n$. By (F2), using that $s(1+\log\frac4s)$ is
  increasing on $(0,4]$:
  $({\rm II})\le2\int_F|f|^2+2\int_F|b|^2\le\frac{16x}n(1+\log\frac{2n}x)\|f\|^2+\frac x{100n}\|f\|^2\le(\frac1{10}+\frac1{200})x\|f\|^2$,
  by (N3) and (N2).

Hence $\int_E|f-b|^2\ge0.345\,x\|f\|^2\ge\frac x4\|f\|^2$. (NNS's version of $({\rm II}_a)$, with Hölder and Khintchine, assumed $n\gtrsim p^2\mu^{-1/p}$; with
$n\asymp\log$ it has to be redone as above, see F-4.)

**Case B: (C$_E$) holds. Small shifts and spreading (NNS §2.11–2.12).**
- **(a) Choice of $\tau$.** $\Delta_t(E)=x-\mu(E\cap(E+t))$ is continuous, even, 1-periodic, and $\Delta_0=0$. So
  $s^*=\min\{s\in[0,\frac12]:\Delta_s=\frac x{2n}\}$ exists and $s^*>0$. Put $\tau=s^*/n\le\frac1{2n}<1$. Then $\Delta_{n\tau}(E)=\frac x{2n}$, and
  $\Delta_s(E)\le\frac x{2n}$ for $s\in[0,n\tau]$.
- **(b) (C$_\tau$).** For $t\in(0,\tau]$, $E'_t=\bigcap_{k=0}^n(E-kt)$ has $\mu(E'_t)\ge x-\sum_{k=1}^n\mu(E\setminus(E-kt))=x-\sum_{k=1}^n\Delta_{kt}(E)\ge\frac x2$.
- **(c) $f\in{\rm Exp}_{\tt loc}(n,\tau,\varkappa)$ for every $\varkappa>\varkappa_0$**, where $\varkappa_0^2:=\frac{4(n+1)}x\int_E|f-b|^2$. Fix $t$. By Lemma 3.1 and (N1),
  $\dim V_{E'_t,b}\le\lceil c_0^{-1}\log\frac{12}x\rceil\le n$. So some unit vector $a\in\mathbb C^{n+1}$ makes $g=\sum a_kf_{kt}$ orthogonal to $V_{E'_t,b}$.
  With $c=\sum a_k$:
  $$\textstyle\|g\|^2\le\frac2{\mu(E'_t)}\int_{E'_t}\big|\sum_ka_k(f_{kt}-b)\big|^2\le\frac4x\sum_k\int_{E-kt}|f_{kt}-b|^2=\frac{4(n+1)}x\int_E|f-b|^2=\varkappa_0^2 .$$
  The steps are Cauchy–Schwarz, $E'_t\subset E-kt$, and $b_{kt}=b$.
- **(d) Spreading.** Lemma 2.3 gives $\tilde E$, independent of $\varkappa$, with $\mu(\tilde E)\ge x(1+\frac1{4n})$ and, letting $\varkappa\downarrow\varkappa_0$,
  $$\textstyle\int_{\tilde E}|f-b|^2\le K(x)\int_E|f-b|^2,\qquad K(x):=\Big(\frac{4A_2n^5}{x^2}\Big)^{2n+1}\Big(1+\frac{4(n+1)}x\Big),\ n=n(x).$$
  Since $\log\frac{2n}x\le A_4\log\frac2x$, we get $\log K(x)\le A_3\,n\log\frac{2n}x\le A_5\log^2\frac2x$. $K$ is nonincreasing in $x$.

### 3.6 The iteration over doublings
Put $x^+:=\min\{x(1+\frac1{4n(x)}),\frac9{10}\}$; the map $x\mapsto x^+$ is nondecreasing. Define the orbit $x_0=\mu$, $x_{i+1}=x_i^+$, stopping at the first $s$
with $x_s\ge\frac9{10}$. Let $B(\mu):=\prod_{i<s}K(x_i)\cdot\max\{2,\frac4\mu\}$.

**Claim:** for every admissible triple with $\mu(E)\ge\mu$, $\|f\|^2\le B(\mu)\int_E|f-b|^2$. The proof is by induction on $s$.
- If $\mu(E)\ge\frac9{10}$: NNS §2.8 gives $\int_E|f-b|^2\ge(\mu(E)-\sqrt{\mu(E)-\mu(E)^2}-\frac1{10})\|f\|^2\ge\frac12\|f\|^2$.
- If $x'=\mu(E)\in[\mu,\frac9{10})$, apply §3.5 with $x'$. Case A gives the factor $\frac4{x'}\le\frac4\mu$. In Case B, $\mu(\tilde E)\ge x'^+\ge\mu^+$, and the orbit of
  $\mu^+$ has $s-1$ steps. The induction hypothesis at $\mu^+$, applied to $(\tilde E,f,b)$, gives
  $\|f\|^2\le B(\mu^+)\int_{\tilde E}|f-b|^2\le B(\mu^+)K(x')\int_E|f-b|^2\le K(\mu)B(\mu^+)\int_E|f-b|^2$, using that $K$ is nonincreasing.
- Both are $\le B(\mu)$, because $K\ge1$ and $B(\mu^+)\le\prod_{i\ge1}K(x_i)\max\{2,\frac4\mu\}$.

**Counting.** Consider the $x_i$ in the dyadic block $[2^{-j-1},2^{-j})$, $0\le j\le J=\lfloor\log_2\frac1\mu\rfloor$.
- Consecutive ratios are $\ge1+\frac1{4A_1(j+2)}$, so the block contains at most $1+8A_1(j+2)\log2\le7A_1(j+2)$ points.
- Each of them costs $\log K(x_i)\le A_5(j+2)^2$.

Hence
$$\textstyle\log D(\mu)\le\log B(\mu)\le\sum_{j=0}^{J}7A_1A_5(j+2)^3+\log\max\{2,\tfrac4\mu\}\le A_7\log^4\frac2\mu .$$
For $\mu\ge\frac9{10}$, $D\le2\le e^{A_7\log^4(2/\mu)}$. Heuristically, in integral form, the bound is $\int_\mu^1\underbrace{n(x)}_{\text{steps per unit }\log x}\cdot\underbrace{n(x)\log\frac{n(x)}x}_{\text{cost per step}}\frac{dx}x\asymp\int_\mu^1\log^3\frac2x\,\frac{dx}x\asymp\log^4\frac2\mu$. $\square$

### 3.7 Corollaries (all as stated in R3)
- **$\kappa^*\le4$.** This is the definition (and $b=0$ gives (DI$_4$)).
- **Small ball.** Let $E_\lambda=\{|f-b|<e^{-\lambda}\|f\|\}$ and $\eta=\mu(E_\lambda)>0$. Then $\|f\|^2\le e^{A_7\log^4(2/\eta)}e^{-2\lambda}\eta\|f\|^2$, so
  $\log\frac2\eta\ge(2\lambda/A_7)^{1/4}$, i.e. $\eta\le2e^{-c\lambda^{1/4}}$ with $c=(2/A_7)^{1/4}$.
- **Log-integrability** ($\|f\|=1$, $\|b\|_\infty<\frac1{20}$, $p\ge1$).
  - $\int(\log^-|f-b|)^p=\int_0^\infty p\lambda^{p-1}\mu\{|f-b|<e^{-\lambda}\}d\lambda\le2p\int_0^\infty\lambda^{p-1}e^{-c\lambda^{1/4}}d\lambda=8p\,\Gamma(4p)c^{-4p}$.
  - $\int(\log^+|f-b|)^p\le(\frac p{2e})^p\int|f-b|^2\le(\frac p{2e})^p(\frac{21}{20})^2$, since $(\log y)^p\le(\frac p{2e})^py^2$ for $y\ge1$.
  - Total: $\le(Cp)^{4p}$.

### 3.8 Ledger of every step whose cost depends on $n$

| Step (NNS) | Role of $n$ | NNS ($n\asymp\log^2$) | Here ($n\asymp\log\frac2x$) |
|---|---|---|---|
| §2.10 bad subspace | must have $\dim V_{E'_t,b}\le n$ | $[C'p^2\mu^{-1/p}]$ via HS counting | $\lceil c_0^{-1}\log\frac{12}x\rceil$ (R1 for $T_{E'_t}$, plus 1 for $b$; Lemma 3.1) |
| §2.14 long sections | needs $n\gtrsim\log\frac nx$ | automatic | condition (N3), large absolute $A_1$ |
| §2.12 choice of $\tau$, (C$_\tau$) | union bound over $n$ shifts, $\Delta_{n\tau}=\frac x{2n}$ | same | same |
| §2.11 small shifts | $\varkappa^2=\frac{4(n+1)}x\int_E$ | factor $O(n/x)$ | factor $O(n/x)$ |
| Lemma 2.1 approximate spectrum | $\delta=\frac1{8n(n+1)}$ | $(Cn)^{4n}$ | $e^{O(n\log n)}$ |
| Lemma 2.2 local approximation | $\|\Phi\|\le(Cn)^{2n}\varkappa$, $M^n$ with $M\le\frac{16n}\Delta=\frac{32n^2}x$ | $e^{O(n\log(n/x))}$ | $e^{O(n\log(n/x))}$ |
| Lemma C.1 Turán on white intervals | $(C/\gamma)^{2n+1}$, $\gamma=\Delta/8=\frac x{16n}$ | $e^{O(n\log(n/x))}$ | $e^{O(n\log(n/x))}$ |
| Lemma C.2 white part | $n/M\le\Delta/8$ | gain $\frac\Delta2=\frac x{4n}$ | gain $\frac x{4n}$ |
| **cost per step** | | $e^{O(\log^3)}$ | $e^{O(\log^2(2/x))}$ |
| **steps per doubling** | $\asymp n$ | $\log^2$ | $\log\frac2x$ |
| **doublings** | | $\log\frac1\mu$ | $\log\frac1\mu$ |
| **total $\log D(\mu)$** | | $\log^6$ | $\log^4$ |

**The exponent is exactly 4 within the scheme.** Each factor is forced:
- the per-step cost is at least $e^{cn\log(1/\gamma)}$, from the Turán exponent with $\gamma\asymp x/n$;
- the gain $x/(4n)$ is forced by the union bound in (C$_\tau$);
- $n\gtrsim\log\frac1x$ is forced both by the long-sections step and by R2. Take $E$ as in Proposition 2.1 with $\epsilon=\frac14$. Then
  $\Delta_s(E)=2^{-d}|s|$, so (C$_E$) holds with $n\tau=\frac1{4n}$. For $t\le\tau$, $E'_t=A_d\times[-\frac14,\frac14-nt]$. The computation of
  Proposition 2.1 on an arc $I$ gives $\int_{E'_t}|g|^2=(1-\mathrm{avg}_I\cos2\pi\theta)\,\mu(E'_t)\|g\|^2$ on $V$. Here $\mathrm{avg}_I\cos2\pi\theta=\frac{1+\cos2\pi nt}{\pi(1-2nt)}\ge\frac2\pi>\frac12$,
  so the bad subspace of $E'_t$ has dimension $\ge d\asymp\log\frac1x$. The scheme uses the bad subspace uniformly in $f$.

Going below 4 needs a new mechanism, e.g. a gain $\asymp x$ per step.

### 3.9 Statements that are false as written (with corrections)
- **F-1 (suggested substitution).** "Replace their bound for the dimension of the bad subspace by $n\asymp\log(1/\mu)$ from R1" is not literally
  applicable. NNS's $V_{E,b}$ is spanned by the $m$ eigenvectors of $A_E$ of largest $|\sigma|$, of both signs, with $m$ chosen so that $|\sigma_{m+1}|<\mu/2$,
  **plus** $P_{\rm RF}(1_Eb)$. R1 bounds only
  $\mathrm{Ran}\,1_{[0,\nu/2)}(T_E)$, i.e. the eigenvalues $\sigma<-\nu/2$, and says nothing about $b$.
  *Correction:* $V_{E,b}:=\mathrm{Ran}\,1_{[0,\nu/2)}(T_E)+\mathbb C\,P_{\rm RF}(1_Eb)$, of dimension $\le\lceil c_0^{-1}\log(6/\nu)\rceil$, with the same conclusion
  $\|g\|^2\le\frac2\nu\int_E|g-cb|^2$ (Lemma 3.1). The positive large eigenvalues are harmless. They can also be bounded by the upper Hanson–Wright tail, but this is not needed.
- **F-2 (NNS §2.11).** NNS prove $\|\sum a_kf_{kt}\|\le\varkappa$, while Definition 2.1 needs $<\varkappa$. If $\int_E|f-b|^2=0$, then $\varkappa=0$ and
  "$f\in{\rm Exp}_{\tt loc}(n,\tau,0)$" is false (that class is empty).
  *Correction:* $f\in{\rm Exp}_{\tt loc}(n,\tau,\varkappa)$ for every $\varkappa>\varkappa_0$. Since $\tilde E$ in Lemma 2.3 depends only on $(E,n,\tau)$, letting
  $\varkappa\downarrow\varkappa_0$ recovers the bound. A posteriori, $\int_E|f-b|^2>0$.
- **F-3 (NNS Lemma C.1).** The statement has $M^{2n+1}$; the proof gives $M^{2n}$, which is what the proof of Lemma 2.3 uses. Harmless: the stated version
  only costs one more factor $M\le16n/\Delta$.
- **F-4 (NNS §2.14 with the new $n$).** The step "recalling that $n\ge\frac12C''p^2\mu^{-1/p}$" is false for $n\asymp\log\frac2\mu$.
  *Correction:* the conclusion $({\rm II}_a)<\frac1{10}\mu\|f\|^2$ still holds under (N3), $n\ge160(1+\log\frac{2n}\mu)$, via (F2). So $n$ must satisfy **two** lower
  bounds of order $\log\frac2\mu$: the bad-subspace bound and the long-sections bound.
- (Already in NOTE §3.3.) NNS §4 has a misprint: $T_N=[-e^{CN},e^{CN}]$ should be $[-e^{-CN},e^{-CN}]$.

No statement in R1–R4 themselves is false.

---

## 4. R4 (few frequencies) — VALID (elementary)

**Proposition 4.1.** Let $f\in L^2_{\rm RF}$ have at most $N$ nonzero coefficients. Let $b\in L^\infty(\Omega)$ with $\|b\|_\infty<\|f\|_2/20$, and $\mu(E)>0$. Then
$$\textstyle\|f\|_2^2\le(\tfrac{20}{19})^2\,(A'/\mu(E))^{2N+1}\int_E|f-b|^2\,d\mu,$$
where $A'$ is the constant of (F3). If $N\le C\log(2/\mu(E))$, the factor is $\le\exp(C'\log^2(2/\mu(E)))$.

*Proof.* For each $\omega$, $p_\omega(\theta)=f(\omega,\theta)-b(\omega)$ is a trigonometric polynomial with at most $N+1$ frequencies ($\mathrm{supp}\,\hat f\cup\{0\}$), and
$\|p_\omega\|_{L^2(\mathbb T)}\ge\|f\|_2-|b(\omega)|\ge\frac{19}{20}\|f\|_2$. The last step uses $\|f(\omega,\cdot)\|_{L^2(\mathbb T)}=\|f\|_2$ for every $\omega$, since $|\xi_k|=1$.

By (F3) with $J=[0,1)$ and $F=E_\omega$ (trivial if $m(E_\omega)=0$), and since $A'/m(E_\omega)\ge1$ allows raising the exponent to $2N+1$:
$\int_{E_\omega}|p_\omega|^2\ge(m(E_\omega)/A')^{2N+1}(\frac{19}{20})^2\|f\|^2$.
Integrate over $\Omega$ and apply Jensen, $\int_\Omega m(E_\omega)^{2N+1}d\mathcal P\ge\mu(E)^{2N+1}$. $\square$

**Remarks.**
- The proof uses neither independence nor the $\pm1$ structure of the $\xi_k$, only $|\xi_k|=1$.
- It handles $b$ depending on all of $\omega$.
- Exponent 2 is sharp in this class. The NNS example ($2N+1$ terms, $\mu(E_N)=e^{-\Theta(N)}$, ratio $\ge e^{cN^2}$) satisfies $N\lesssim\log\frac1\mu$.

---

## 5. Numerics (evidence only; `code_blind/checks.py`, double precision, single-threaded, about 1 s)
- **Proposition 2.1, exact $T_E$ on $\mathrm{span}\{\varphi_0,\dots,\varphi_{2d-1}\}$, $d\le6$, $\epsilon=\frac14$.** $\nu=2^{-d-1}$, $\dim W_E=d$, and
  $\lambda_{\min}/\nu=0.3634=1-\frac2\pi$. This is the exact factor predicted.
- **Proposition 2.2, $L=10,\dots,160$.** $\dim W_E=L-1$ in every case. The maximum of $\int_E|g|^2/(\nu\|g\|^2)$ on $V$ is about $0.011$, against the proved bound $0.14$.
  $\dim/\ln(1/\nu)=0.75,0.95,1.12,1.24,1.32$, tending slowly to $1/\ln2$.
- **R1 sanity, family "fixed $L$ signs × arc".** The maximum over the arc length of $\dim W_E/\log(6/\nu)$ increases with $L$ (0.48 at $L=4$, 1.22 at $L=60$) and
  stays below $1/\ln2$. Random sign-dependent arcs ($L=8$, 300 trials) reach only 0.39.
- **Lemma 1.1 Monte Carlo of $\mu\{K<\frac34d\}$**, 4000 samples per $d$:

  | $d$ | pair-difference basis | random frame |
  |---|---|---|
  | 4 | 0.22 | 0.36 |
  | 8 | 0.095 | 0.24 |
  | 16 | 0.065 | 0.15 |
  | 32 | 0.024 | 0.059 |
  | 64 | 0.006 | 0.0055 |

  This is consistent with exponential decay in $d$. It does not estimate $c_0$.

None of this is used in the proofs.

## 6. Caveats
- **Constants.** $c_0$ is explicit only up to the Hanson–Wright constant. $A_1,\dots,A_7$ are absolute but not optimised.
- **Comparison.** I did not compare with the written proof (forbidden file). The coordinator should check that the written proof (i) uses the corrected bad
  subspace of F-1 (or an equivalent), (ii) re-verifies the long-sections step with $n\asymp\log$ (F-4), and (iii) obtains the same exponent 4.
- **Reliance on NNS.** Lemmas 2.1–2.3 were checked, not re-derived independently. They are used with $n\asymp\log$ exactly as stated, since their
  proofs place no restriction on $n$.
