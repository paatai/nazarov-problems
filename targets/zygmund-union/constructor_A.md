# constructor_A — zygmund-union (P005-Q3 / N132)

Mechanism assigned/chosen: **spectral (Hilbert–Schmidt) decomposition of $T_E=P_\Lambda\chi_EP_\Lambda$ + Nazarov's
local-estimate machinery used as a black box**. Every claim is tagged. Notation as in `NOTE.md`:
$\mathcal Z_R=\{\Lambda: R(\Lambda)\le R\}$, $\hat\chi_E(r)=\int_E e^{-irt}d\mu(t)$, $s(E)=\sup_{r\ne0}|\hat\chi_E(r)|$,
$L^2_\Lambda$, $C(E,\Lambda)$; $\Lambda=\Lambda_1\sqcup\Lambda_2$ (disjoint WLOG), $f=g+h$, $g\in L^2_{\Lambda_1}$, $h\in L^2_{\Lambda_2}$.

Status summary (details below).
| # | Statement | Tag |
|---|---|---|
| A0 | elementary facts: $\Lambda(4)$ bound, large-set bound, bathtub bound $s(E)\le\sin(\pi\mu(E))/\pi$ | [proved] |
| A1 | (S) ⇔ finite version ⇔ anti-concentration; (S) for $R$ ⇔ (W) for every pair in $\mathcal Z_R$ | [proved] |
| A2 | Abstract Nazarov scheme: bad-subspace hypothesis (H) ⇒ explicit bound; hence (S) ⇔ Lemma K ⇔ Lemma X | [proved, modulo N93 Cor. 3.5′ (cited)] |
| A3 | $\Lambda\subset\bigcup_{j\le J}(\Gamma+s_j)$, $\Gamma\in\mathcal Z_R$: $C(E,\Lambda)\le F_{R,J}(\mu(E))$, uniform in the shifts; in particular $\Lambda_1\cup(\Lambda_1+r)$ uniformly in $r$ | [proved, modulo A2] |
| A4 | Anchored unions (bounded unanchored cross multiplicity): $C(E,\Lambda)\le F_{R,K}(\mu(E))$ | [proved, modulo A2 and N93 Thm 3.6] |
| A5 | Fixed $E$, general union: $\int_E|f|^2\ge(\mu(E)-s(E)-\varepsilon)\|f\|^2$ off an explicit finite set of frequencies | [proved] |
| A6 | (S) restricted to arcs $E$ (and to $D$-periodic copies of arcs) | [proved, modulo N93 §3.2 (cited)] |
| A7 | Smallest missing lemma = Lemma X (uniform essential angle), with evidence | [open] |

---------------------------------------------------------------------------------------------------------------------------

## A0. Elementary facts [proved]

**(a) $\Lambda(4)$.** If $\Gamma\in\mathcal Z_R$ and $u\in L^2_\Gamma$, then $|u|^2=\|u\|_2^2+\sum_{r\ne0}c_re^{irt}$ with
$c_r=\sum_{\gamma-\gamma'=r}\hat u(\gamma)\overline{\hat u(\gamma')}$ (at most $R$ terms), so by Cauchy–Schwarz
$\sum_{r\ne0}|c_r|^2\le R\sum_{\gamma\ne\gamma'}|\hat u(\gamma)|^2|\hat u(\gamma')|^2\le R\|u\|_2^4$ and $\|u\|_4^4\le(1+R)\|u\|_2^4$.
For $f=g+h$: $\|f\|_4\le\|g\|_4+\|h\|_4\le(1+R)^{1/4}(\|g\|_2+\|h\|_2)\le(1+R)^{1/4}\sqrt2\|f\|_2$, i.e.
$\|f\|_4^2\le 2(1+R)^{1/2}\|f\|_2^2$. More generally for $f=\sum_{j\le J}e^{is_jt}u_j$, $u_j\in L^2_\Gamma$ with disjoint
$\operatorname{spec}(e^{is_jt}u_j)$: $\|f\|_4^2\le J(1+R)^{1/2}\|f\|_2^2$.

**(b) Large sets.** With (a) and Hölder, $\int_{E^c}|f|^2\le\mu(E^c)^{1/2}\|f\|_4^2$. Hence if $\mu(E^c)\le 1/(16(1+R))$ then
$\int_E|f|^2\ge\frac12\|f\|^2$ for all $f\in L^2_{\Lambda_1\cup\Lambda_2}$ (resp. $\mu(E^c)\le1/(4J^2(1+R))$ in the $J$-translate case).

**(c) Bathtub.** For $r\ne0$ and $\mu(E)=m$: $|\hat\chi_E(r)|=\sup_\theta\int_E\cos(rt-\theta)\,d\mu\le\int_{\{\cos(rt-\theta)>\cos\pi m\}}\cos(rt-\theta)\,d\mu
=\frac1{2\pi}\int_{-\pi m}^{\pi m}\cos\varphi\,d\varphi=\frac{\sin\pi m}{\pi}$ (the map $t\mapsto rt$ preserves $\mu$). Since
$x-\sin x\ge x^3/6-x^5/120\ge x^3/12$ on $[0,\pi]$: $m-s(E)\ge m-\frac{\sin\pi m}\pi\ge\frac{\pi^2m^3}{12}$.

**(d) Two-term Turán bound.** For $s\ne0$, $\int_E|c_1+c_2e^{ist}|^2d\mu=m(|c_1|^2+|c_2|^2)+2\operatorname{Re}(c_1\bar c_2\hat\chi_E(-s))
\ge(m-s(E))(|c_1|^2+|c_2|^2)\ge\frac{\pi^2m^3}{12}(|c_1|^2+|c_2|^2)$.
**$J$-term bound** (from N93 Theorem 1.4, $\|p\|_W\le(14/\mu(E))^{J-1}\sup_E|p|$ for $p=\sum_{j\le J}c_jz^{m_j}$, via Chebyshev
as in N93 Lemma 3.3): $\|p\|_2^2\le\frac2{\mu(E)}\big(\frac{28}{\mu(E)}\big)^{2J-2}\int_E|p|^2$. Put
$\rho_J(m):=\frac m2\big(\frac m{28}\big)^{2J-2}$ ($\rho_2(m):=\pi^2m^3/12$ may be used instead for $J=2$).

---------------------------------------------------------------------------------------------------------------------------

## A1. Reductions [proved]

Let $\mathcal U_R$ = all $\Lambda_1\cup\Lambda_2$ with $\Lambda_i\in\mathcal Z_R$, and for $m\in(0,1]$
$\Phi_R(m):=\sup\{C(E,\Lambda):\Lambda\in\mathcal U_R,\ \mu(E)\ge m\}\in(0,\infty]$. (S) ⇔ $\Phi_R<\infty$ on $(0,1]$.

**A1.1 (finite sets suffice).** $\Phi_R(m)=\sup$ over *finite* $\Lambda\in\mathcal U_R$ (subsets of members of $\mathcal U_R$ are members).
*Proof.* "≥" trivial. If $C(E,\Lambda)>M$ there is $f\in L^2_\Lambda$, $\|f\|=1$, $\int_E|f|^2<1/M$; Fourier truncations
$f_N\to f$ in $L^2$ give $\|f_N\|\to1$, $\int_E|f_N|^2\to\int_E|f|^2$, so some finite truncation has $C(E,\operatorname{spec}f_N)>M$. ∎

**A1.2 (anti-concentration form).** (S) holds iff there is $\delta_R:(0,1]\to(0,1]$ with
$\mu\{|f|<\delta_R(m)\|f\|_2\}<m$ for all $f\in L^2_\Lambda$, $\Lambda\in\mathcal U_R$, $m\in(0,1]$.
*Proof.* If (S): put $\delta_R(m)^2:=1/(2\Phi_R(m))$; if $F=\{|f|<\delta\|f\|\}$ had $\mu(F)\ge m$ then
$\|f\|^2\le\Phi_R(m)\int_F|f|^2\le\Phi_R(m)\delta^2\|f\|^2=\frac12\|f\|^2$, impossible. Conversely, if $\mu(E)\ge m$ then
$\mu(E\cap\{|f|\ge\delta_R(m/2)\|f\|\})\ge m/2$, so $\int_E|f|^2\ge\frac m2\delta_R(m/2)^2\|f\|^2$. ∎

**A1.3 (weak ⇔ strong).** If (S) fails for $R$ then there are $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and $m>0$ with
$\sup\{C(E,\Lambda_1\cup\Lambda_2):\mu(E)\ge m\}=\infty$. Hence "(W) for all pairs in $\mathcal Z_R$" ⇔ (S) for $R$.

*Proof.* Assume $\Phi_R(m)=\infty$. By A1.1 there are finite $A_j\subset\Lambda_1^{(j)}$, $B_j\subset\Lambda_2^{(j)}$ with
$\Lambda_i^{(j)}\in\mathcal Z_R$, WLOG $A_j\cap B_j=\emptyset$, sets $E_j$ with $\mu(E_j)\ge m$ and trigonometric polynomials
$p_j$, $\operatorname{spec}p_j\subset A_j\cup B_j$, $\|p_j\|=1$, $\int_{E_j}|p_j|^2<1/j$. Let $d_j=\operatorname{diam}(A_j\cup B_j)$.
Choose primes $D_1<D_2<\dots$ with $D_k>\max_{i<k}d_i$, and integers $N_j$ growing so fast that
$N_j>4\sum_{i<j}(N_i+D_id_i)+4D_jd_j$ for all $j$ (super-lacunary). Put
$\Lambda_1=\bigcup_j(N_j+D_jA_j)$, $\Lambda_2=\bigcup_j(N_j+D_jB_j)$, $q_j(t)=e^{iN_jt}p_j(D_jt)$, $\tilde E_j=\{t:D_jt\in E_j\}$.
Since $t\mapsto D_jt$ preserves $\mu$: $\|q_j\|=1$, $\mu(\tilde E_j)=\mu(E_j)\ge m$, $\int_{\tilde E_j}|q_j|^2=\int_{E_j}|p_j|^2<1/j$,
and $\operatorname{spec}q_j\subset(N_j+D_jA_j)\cup(N_j+D_jB_j)$. So $C(\tilde E_j,\Lambda_1\cup\Lambda_2)>j$.
*$R(\Lambda_1)\le R$:* let $x-y=r\ne0$ with $x=N_j+D_ja$, $y=N_k+D_ka'$. If $j=k$, $r=D_j(a-a')$ with $0<|a-a'|\le d_j$; the
super-lacunarity puts all differences with $j\ne k$ in $\{|r|>N_{\max(j,k)}/2\}$ and the within-block ones in $\{|r|\le D_jd_j\}$,
and the intervals $[N_j-N_k-D_jd_j-D_kd_k,\,N_j-N_k+D_jd_j+D_kd_k]$ ($j>k$) are pairwise disjoint and disjoint from all
within-block ranges. (i) Within-block: $D_j(a-a')=D_k(b-b')$, $j<k$, nonzero, forces $D_k\mid(a-a')$ (distinct primes),
impossible as $0<|a-a'|\le d_j<D_k$; so a within-block difference value occurs in one block only, with $\le R(A_j)\le R$
representations. (ii) Cross-block, fixed $(j,k)$, $j>k$: $D_ja-D_ka'=D_jb-D_kb'$ gives $D_j(a-b)=D_k(a'-b')$; then $D_j\mid(a'-b')$
with $|a'-b'|\le d_k<D_j$, so $a'=b'$, $a=b$: multiplicity 1. Hence $R(\Lambda_1)\le\max(R,1)=R$; same for $\Lambda_2$. ∎

*Remark.* So the two forms in the problem sheet are equivalent; the problem is a uniform statement about finite sets. The
construction also shows that any counterexample can be realized inside one fixed pair $\Lambda_1,\Lambda_2$.

---------------------------------------------------------------------------------------------------------------------------

## A2. Nazarov's scheme with an abstract bad-subspace hypothesis [proved, modulo N93 Corollary 3.5′]

**Hypothesis (H) for $\Lambda\subset\mathbb Z$ with data $(N,K,\mu_*)$**: $N:(0,1]\to\mathbb Z_{\ge0}$, $K:(0,1]\to[1,\infty)$
nonincreasing, $\mu_*<1$, $N(\mu)=0$ for $\mu\ge\mu_*$, and for every measurable $E'$ with $\mu(E')>0$ there is a subspace
$V_{E'}\subset L^2_\Lambda$, $\dim V_{E'}\le N(\mu(E'))$, with $\|u\|^2\le K(\mu(E'))\int_{E'}|u|^2$ for $u\in L^2_\Lambda\ominus V_{E'}$.

**Cited result (N93, Corollary 3.5′, draft l. 3889; proof §3.3 + periodic corrections l. 3825–3872).** Let
$\mu(\tilde E\setminus e^{2\pi in\tau}\tilde E)=\nu$, $f\in EP^n_{\rm loc}(\tau,\kappa)$ (circle version: for each $t\in(0,\tau)$
some $\sum_{k=0}^n a_kf_{kt}$, $\sum|a_k|^2=1$, $f_{kt}(z)=f(e^{2\pi ikt}z)$, has norm $\le\kappa$), $\int_{\mathbb T\setminus\tilde E}|f|^2\le\tilde\kappa^2$,
$\tau\le1$. Then there is $\tilde E'\subset\tilde E$, $\mu(\tilde E')\ge\nu/2$, with
$\int_{(\mathbb T\setminus\tilde E)\cup\tilde E'}|f|^2\le(A'''n^3\mu(\tilde E)^2/\nu^2)^{2n}(\tilde\kappa^2+\kappa^2)$, $A'''$ absolute.
(No spectral hypothesis on $f$.)

**Proposition A2.** If $\Lambda$ satisfies (H) with $(N,K,\mu_*)$, put $n(\mu):=\max\{N(\mu/2),\lceil 1/(2(1-\mu_*))\rceil,1\}$,
$W(\mu):=(4A'''n^5/\mu^2)^{2n}(1+(n+1)K(\mu/2))$ ($n=n(\mu)$). Then for every $E$ with $\mu(E)=\mu>0$
$$C(E,\Lambda)\le K(\mu_*)\,W(\mu)^{\,4n(\mu)/\mu+1}.$$

*Proof* (Nazarov's argument of draft l. 4021–4262 with his two inputs replaced by (H)). Let $\mathcal C(\mu):=\sup\{C(E,\Lambda):\mu(E)\ge\mu\}$.
For $\mu\ge\mu_*$, (H) with $V=\{0\}$ gives $\mathcal C(\mu)\le K(\mu_*)$. Let $\mu(E)=\mu<\mu_*$, $\tilde E=\mathbb T\setminus E$,
$n=n(\mu)$, $\psi(s)=\mu(\tilde E\setminus e^{2\pi is}\tilde E)$ (continuous, $\psi(0)=0$, $\int_0^1\psi=\mu(E)\mu(\tilde E)\ge\mu/(2n)$
because $\mu(\tilde E)>1-\mu_*\ge1/(2n)$). Let $\sigma$ be the least $s$ with $\psi(s)=\mu/(2n)$ and $\tau=\sigma/n\le1$. For
$t\in(0,\tau)$, $E_t=\bigcap_{k=0}^ne^{-2\pi ikt}E$ has $\mu(E_t)\ge\mu-\sum_{k=1}^n\psi(kt)\ge\mu/2$. Given $f\in L^2_\Lambda$ put
$\tilde\kappa^2=\int_E|f|^2$. Since $\dim V_{E_t}\le N(\mu(E_t))\le N(\mu/2)\le n$, there are $a_k$ with $\sum|a_k|^2=1$ and
$u=\sum_{k=0}^na_kf_{kt}\perp V_{E_t}$ ($u\in L^2_\Lambda$ by rotation invariance of the spectrum). Then
$\|u\|^2\le K(\mu/2)\int_{E_t}|u|^2\le K(\mu/2)(n+1)\tilde\kappa^2=:\kappa^2$ (Cauchy–Schwarz and $\int_{E_t}|f_{kt}|^2\le\int_E|f|^2$).
So $f\in EP^n_{\rm loc}(\tau,\kappa)$. Corollary 3.5′ with $\nu=\mu/(2n)$, $\mu(\tilde E)\le1$ gives $E_1=E\cup\tilde E'$,
$\mu(E_1)\ge\mu+\mu/(4n)$, $\int_{E_1}|f|^2\le W(\mu)\int_E|f|^2$, hence $\|f\|^2\le\mathcal C(\mu+\frac\mu{4n})W(\mu)\int_E|f|^2$, i.e.
$\mathcal C(\mu)\le W(\mu)\,\mathcal C(\mu+\mu/(4n(\mu)))$ in $[0,\infty]$. $W$ is nonincreasing and $\mu/(4n(\mu))$ nondecreasing,
so starting from $\mu$ at most $4n(\mu)/\mu+1$ steps reach $[\mu_*,1]$. ∎

**Corollary A2 (reformulation of (S)).** Define
- **Lemma K$_R$**: there are nonincreasing $N_R,K_R$ such that for all $\Lambda\in\mathcal U_R$ and all $E$, $T_E=P_\Lambda\chi_EP_\Lambda$
  has at most $N_R(\mu(E))$ eigenvalues (with multiplicity, i.e. $\operatorname{rank}1_{[0,1/K_R(\mu(E)))}(T_E)\le N_R(\mu(E))$) below $1/K_R(\mu(E))$;
- **Lemma X$_R$**: there are $n_R(m)$, $\delta_R(m)>0$ such that for disjoint $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and $\mu(E)=m$ there are
  $V_i\subset L^2_{\Lambda_i}$, $\dim V_i\le n_R(m)$, with
  $|\int_Eg\bar h|\le(1-\delta_R(m))(\int_E|g|^2)^{1/2}(\int_E|h|^2)^{1/2}$ for $g\in L^2_{\Lambda_1}\ominus V_1$, $h\in L^2_{\Lambda_2}\ominus V_2$.

Then (S)$_R$ ⇔ K$_R$ ⇔ X$_R$. *Proof.* (S)⇒K: $N\equiv0$. K⇒(S): A0(b) gives the large-set part with $\mu_*=1-1/(16(1+R))$, then
Proposition A2. X⇒K: by N93 step (i) (draft l. 3912–4020) applied to $\Lambda_i$ alone, off a subspace $W_i\subset L^2_{\Lambda_i}$
of dimension $\le 4R/m$, $\int_E|g|^2\ge\frac m2\|g\|^2$ (same for $h$); for $f\perp V_1+V_2+W_1+W_2$ (these lie in the orthogonal
pieces $L^2_{\Lambda_i}$), with $a=\int_E|g|^2$, $b=\int_E|h|^2$: $\int_E|f|^2\ge a+b-2(1-\delta)\sqrt{ab}\ge\delta(a+b)\ge\frac{\delta m}2\|f\|^2$.
K⇒X: put $V_i=P_{\Lambda_i}W$, $W$ the bad space of $T_E$, $c=1/K_R$. For $g\perp V_1,h\perp V_2$ and all $t>0,|\theta|=1$:
$tg+\theta h/t\perp W$, so $t^2a+b/t^2-2|z|\ge c(t^2\|g\|^2+\|h\|^2/t^2)$ with $z=\int_Eg\bar h$; at $t^4=b/a$ this gives
$|z|\le\sqrt{ab}-c\|g\|\|h\|\le(1-c)\sqrt{ab}$. ∎

So **the Turán/local-estimate half of Nazarov's proof transfers verbatim; (S) is exactly a uniform spectral-counting statement.**

---------------------------------------------------------------------------------------------------------------------------

## A3. Finitely many translates of one Zygmund set [proved, modulo A2]

**Theorem A3.** Let $\Gamma\in\mathcal Z_R$, $s_1,\dots,s_J\in\mathbb Z$ distinct, $\Lambda\subset\bigcup_{j=1}^J(\Gamma+s_j)$. Then $\Lambda$
satisfies (H) with $N(\mu)=\lceil 4J^2R/\rho_J(\mu)^2\rceil$ ($\mu<\mu_*$), $K(\mu)=2/\rho_J(\mu)$, $\mu_*=1-1/(4J^2(1+R))$ (and
$N=0$, $K=2$ above $\mu_*$). Hence $C(E,\Lambda)\le F_{R,J}(\mu(E))$ with $F_{R,J}$ from Proposition A2 — independent of
$\Gamma$ and of the shifts $s_j$. In particular for $\Lambda_2\subset\Lambda_1+r$ ($J=2$, $\rho_2(m)=\pi^2m^3/12$):
$C(E,\Lambda_1\cup\Lambda_2)\le F_{R,2}(\mu(E))$ **uniformly in $r$** (the "shifted case" of the openness block).

*Proof.* Partition $\Lambda=\bigsqcup_j\Lambda^{(j)}$ with $\Lambda^{(j)}\subset\Gamma+s_j$; $\Gamma_j:=\Lambda^{(j)}-s_j\subset\Gamma$. For
$f\in L^2_\Lambda$ define $U(\gamma)\in\mathbb C^J$, $U(\gamma)_j=\hat f(\gamma+s_j)$ if $\gamma\in\Gamma_j$, else $0$. Then
$f\mapsto U$ is an isometry onto $H_\Lambda=\{U\in\ell^2(\Gamma;\mathbb C^J):U(\gamma)_j=0\ (\gamma\notin\Gamma_j)\}$ and
$$\int_E|f|^2=\sum_{\gamma}\int_E\Big|\sum_jU(\gamma)_je^{is_jt}\Big|^2d\mu+\sum_{\gamma\ne\gamma'}\sum_{j,k}U(\gamma)_j\overline{U(\gamma')_k}\,
\hat\chi_E(\gamma'+s_k-\gamma-s_j)=:\langle D_EU,U\rangle+\langle\mathcal Q_EU,U\rangle .$$
By A0(d), $\langle D_EU,U\rangle\ge\rho_J(\mu(E))\|U\|^2$. $\mathcal Q_E$ is self-adjoint ($\chi_E$ real) and, for fixed $(j,k)$,
$\sum_{\gamma\ne\gamma'}|\hat\chi_E(\gamma'-\gamma+s_k-s_j)|^2\le R\sum_{d\ne0}|\hat\chi_E(d+s_k-s_j)|^2\le R\mu(E)$ (each $d\ne0$ has
$\le R$ representations in $\Gamma$; Parseval). So $\|P\mathcal Q_EP\|_{HS}^2\le J^2R\mu(E)$ ($P$ = projection on $H_\Lambda$). If
$|\sigma_1|\ge|\sigma_2|\ge\dots$ are its eigenvalues, $(n+1)\sigma_{n+1}^2\le J^2R\mu(E)$, so with $n=N(\mu(E))$ and $V$ the span of
the first $n$ eigenvectors, $|\langle\mathcal Q_EU,U\rangle|\le\frac{\rho_J}2\|U\|^2$ for $U\perp V$, whence
$\int_E|f|^2\ge\frac{\rho_J(\mu(E))}2\|f\|^2$. Monotonicity: $\rho_J$ is nondecreasing, so $N,K$ are nonincreasing. Large sets: A0(b). ∎

*Explicit size* ($J=2$): $n(\mu)\approx 16\cdot 4R\cdot144/(\pi^4\mu^6)\cdot 64\lesssim 10^4R\mu^{-6}$, so
$\log C(E,\Lambda)\lesssim R\mu^{-13}\log(R/\mu)$ — far worse than Nazarov's $\mu^{-2-\varepsilon}$, but depending on $(R,\mu(E))$ only.

---------------------------------------------------------------------------------------------------------------------------

## A4. Anchored unions [proved, modulo A2 and N93 Theorem 3.6]

An *anchoring* is a map $\varphi:\Lambda_2\to\Lambda_1$. Its *unanchored cross multiplicity* is
$K_\varphi:=\sup_{r}\#\{(\lambda,\mu)\in\Lambda_1\times\Lambda_2:\lambda-\mu=r,\ \varphi(\mu)\ne\lambda\}$.

**Theorem A4.** If $\Lambda_1,\Lambda_2\in\mathcal Z_R$ are disjoint and some anchoring has $K_\varphi\le K$, then
$C(E,\Lambda_1\cup\Lambda_2)\le F_{R,K}(\mu(E))$.

*Proof.* Write $f=\sum_{\lambda\in\Lambda_1}e^{i\lambda t}p_\lambda(t)$, $p_\lambda=\hat g(\lambda)+\sum_{\mu\in\varphi^{-1}(\lambda)}\hat h(\mu)e^{i(\mu-\lambda)t}$.
$\operatorname{spec}p_\lambda\subset\{0\}\cup(\varphi^{-1}(\lambda)-\lambda)$, a translate of a subset of $\Lambda_2$ plus one point, hence in
$\mathcal Z_{R+2}$. By N93 Theorem 3.6, $\int_E|p_\lambda|^2\ge\|p_\lambda\|^2/C_{\rm Naz}(\mu(E),R+2)$, and $\sum_\lambda\|p_\lambda\|^2=\|f\|^2$.
The remaining part of $\int_E|f|^2$ is the sum over ordered pairs $(\nu,\nu')\in\Lambda^2$ with different anchors (anchor of
$\lambda\in\Lambda_1$ is $\lambda$, of $\mu$ is $\varphi(\mu)$) of $\hat f(\nu)\overline{\hat f(\nu')}\hat\chi_E(\nu'-\nu)$; for each $r\ne0$ the number
of such pairs with $\nu'-\nu=r$ is $\le R+R+K+K$, so this operator is self-adjoint Hilbert–Schmidt with norm$^2\le 2(R+K)\mu(E)$.
As in A3, (H) holds with $K(\mu)=2C_{\rm Naz}(\mu,R+2)$, $N(\mu)=\lceil 8(R+K)C_{\rm Naz}(\mu,R+2)^2\rceil$; A0(b) and A2 conclude. ∎

Examples: $\Lambda_2\subset\Lambda_1+r$ ($\varphi(\mu)=\mu-r$, $K_\varphi\le R$); "star" blocks $N_k+(\{0\}\cup J_k)$ with
super-lacunary $N_k$ and every element of every $J_k$ repeated infinitely often (union not in any $\mathcal Z_{R'}$, but $K_\varphi\le1$).

---------------------------------------------------------------------------------------------------------------------------

## A5. Fixed $E$: essential lower bound for an arbitrary union [proved]

**Proposition A5.** Let $\Lambda_1,\Lambda_2\in\mathcal Z_R$ be disjoint, $\mu(E)=m$, $L\in\mathbb N$,
$\varepsilon_L(E):=\|\chi_E-\sigma_L\chi_E\|_2$ ($\sigma_L$ = Fejér mean). There is $S\subset\Lambda$ with $|S|\le4RL(4L+5)$ such
that for every $f\in L^2_\Lambda$ with $\hat f|_S=0$:
$$\int_E|f|^2\ge\big(m-s(E)-2(1+R)^{1/2}\varepsilon_L(E)\big)\|f\|^2\ \ge\ \big(\tfrac{\pi^2m^3}{12}-2(1+R)^{1/2}\varepsilon_L(E)\big)\|f\|^2 .$$

*Proof.* $\psi:=\sigma_L\chi_E$ is real, $\hat\psi(0)=m$, $|\hat\psi(r)|\le|\hat\chi_E(r)|\le s(E)$ ($r\ne0$), $\hat\psi(r)=0$ for $|r|>L$.
$|\int(\chi_E-\psi)|f|^2|\le\varepsilon_L\|f\|_4^2\le2(1+R)^{1/2}\varepsilon_L\|f\|^2$ (A0(a)). Let $S_i=\{x\in\Lambda_i:\exists x'\in\Lambda_i,
0<|x-x'|\le L\}$ ($|S_i|\le2LR$), $S_3$ = elements of $\Lambda_1$ (resp. $\Lambda_2$) having two distinct elements of $\Lambda_2$ (resp.
$\Lambda_1$) within distance $L$ (two such partners $y\ne y'$ give $0<|y-y'|\le2L$: $\le4LR$ ordered pairs, each with $\le2L+1$
candidates; so $|S_3|\le8LR(2L+1)$). Let $S=S_1\cup S_2\cup S_3$ and $\hat f|_S=0$. Then $\int\psi|g|^2=m\|g\|^2$,
$\int\psi|h|^2=m\|h\|^2$ (all off-diagonal terms need two elements of $\Lambda_i$ at distance $\le L$), and
$\int\psi g\bar h=\sum_{(\lambda,\mu)\in\mathcal M}\hat g(\lambda)\overline{\hat h(\mu)}\hat\psi(\mu-\lambda)$ over pairs with $|\lambda-\mu|\le L$ and
$\lambda,\mu\notin S_3$, which form a **matching** $\mathcal M$. So $|\int\psi g\bar h|\le s(E)\sum_{\mathcal M}|\hat g(\lambda)||\hat h(\mu)|\le s(E)\|g\|\|h\|$ and
$\int\psi|f|^2\ge m(\|g\|^2+\|h\|^2)-2s(E)\|g\|\|h\|\ge(m-s(E))\|f\|^2$. Combine; A0(c). ∎

*Consequences.* (i) For each fixed $E$, the essential spectrum of $T_E$ on $L^2_{\Lambda_1\cup\Lambda_2}$ lies in $[\mu(E)-s(E),1]$
[proved]; with Mikheev's uniqueness this re-proves $C(E,\Lambda)<\infty$, and shows that any failure of (S)/(W) must come
from bad subspaces of **unbounded dimension**, produced by sets $E$ whose Fourier tail $\varepsilon_L(E)$ decays slowly (fine-scale
structure). (ii) Lemma K holds uniformly on any family of sets with $\sup_E\varepsilon_L(E)\to0$ as $L\to\infty$.

---------------------------------------------------------------------------------------------------------------------------

## A6. (S) for arcs [proved, modulo N93 §3.2 and Lemma 3.3 (cited)] — details in progress

(written up in the next save)

## A7. Missing lemma and evidence — in progress
