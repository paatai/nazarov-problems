# constructor_A — zygmund-union (P005-Q3 / N132)

Mechanism assigned/chosen: **spectral (Hilbert–Schmidt) decomposition of $T_E=P_\Lambda\chi_EP_\Lambda$ + Nazarov's
local-estimate machinery used as a black box**. Every claim is tagged. Notation as in `NOTE.md`:
$\mathcal Z_R=\{\Lambda: R(\Lambda)\le R\}$, $\hat\chi_E(r)=\int_E e^{-irt}d\mu(t)$, $s(E)=\sup_{r\ne0}|\hat\chi_E(r)|$,
$L^2_\Lambda$, $C(E,\Lambda)$; $\Lambda=\Lambda_1\sqcup\Lambda_2$ (disjoint WLOG), $f=g+h$, $g\in L^2_{\Lambda_1}$, $h\in L^2_{\Lambda_2}$.

**Summary.** Statement attacked: (S) (uniform in $\Lambda_1,\Lambda_2\in\mathcal Z_R$); (W) for all pairs is equivalent to it (A1.3). Not settled.
Proved: (S) for shift-type unions (uniformly in the shifts), anchored unions (incl. two lacunary sequences), and, for *every*
union, on sets $E$ that are unions of $\le k$ arcs or their dilation preimages (bound depending on $k$). (S) is equivalent to a uniform
count of singular values of the cross compression $X_E=P_{\Lambda_2}\chi_EP_{\Lambda_1}$ near $\mu(E)$ (Lemma S), equivalently to the $k$-uniformity of
the $k$-arc bounds, because extremal sets for finite $\Lambda\subset[a,a+N]$ are unions of $\le N$ arcs (A7.1(d)). No counterexample found numerically.

Status summary (details below).
| # | Statement | Tag |
|---|---|---|
| A0 | elementary facts: $\Lambda(4)$ bound, large-set bound, bathtub bound $s(E)\le\sin(\pi\mu(E))/\pi$ | [proved] |
| A1 | (S) ⇔ finite version ⇔ anti-concentration; (S) for $R$ ⇔ (W) for every pair in $\mathcal Z_R$ | [proved] |
| A2 | Abstract Nazarov scheme: bad-subspace hypothesis (H) ⇒ explicit bound; hence (S) ⇔ Lemma K ⇔ Lemma X | [proved, modulo N93 Cor. 3.5′ (cited)] |
| A3 | $\Lambda\subset\bigcup_{j\le J}(\Gamma+s_j)$, $\Gamma\in\mathcal Z_R$: $C(E,\Lambda)\le F_{R,J}(\mu(E))$, uniform in the shifts; in particular $\Lambda_1\cup(\Lambda_1+r)$ uniformly in $r$ | [proved, modulo A2] |
| A4 | Anchored unions (bounded unanchored cross multiplicity): $C(E,\Lambda)\le F_{R,K}(\mu(E))$; two lacunary sequences (any ratio $q_0>1$); A4′: $\le T$ heavy cross differences | [proved, modulo A2 and N93 Thm 3.6] |
| A5 | Fixed $E$, general union: $\int_E|f|^2\ge(\mu(E)-s(E)-\varepsilon)\|f\|^2$ off an explicit finite set of frequencies | [proved] |
| A6 | (S) restricted to finite unions of $k$ arcs and their periodizations $\{Dt\in F\}$, bound $F_{R,k}(\mu(E))$ uniform in the spectra (A6-arc: $k=1$, second proof) | [proved, modulo N93 Cor. 3.5′ (A6) / §§3.1–3.2 + Lemma 3.3 (A6-arc)] |
| A7 | Smallest missing lemma = Lemma S (uniform count of singular values of the cross compression $X_E$ near $\mu(E)$), ⇔ (S); evidence | [open]; equivalence [proved] |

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

**(d) Two-term Turán bound.** For $s\ne0$, $\int_E|c_1+c_2e^{ist}|^2d\mu=m(|c_1|^2+|c_2|^2)+2\operatorname{Re}(c_1\bar c_2\hat\chi_E(s))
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
$p_j$, $\operatorname{spec}p_j\subset A_j\cup B_j$, $\|p_j\|=1$, $\int_{E_j}|p_j|^2<1/j$. Let $d_j=\operatorname{diam}(A_j\cup B_j)$,
WLOG $A_j\cup B_j\subset[0,d_j]$. Choose inductively, for $j=1,2,\dots$: first a prime $D_j>\max_{i<j}\max(d_i,D_i)$ that divides
**no nonzero element of the finite set** $\Delta_{<j}:=\{x-y:\ x,y\in\bigcup_{i<j}(N_i+D_i(A_i\cup B_i))\}$, then an integer
$N_j>4\sum_{i<j}(N_i+D_id_i)+4D_jd_j$ (super-lacunary). Put
$\Lambda_1=\bigcup_j(N_j+D_jA_j)$, $\Lambda_2=\bigcup_j(N_j+D_jB_j)$, $q_j(t)=e^{iN_jt}p_j(D_jt)$, $\tilde E_j=\{t:D_jt\in E_j\}$.
Since $t\mapsto D_jt$ preserves $\mu$: $\|q_j\|=1$, $\mu(\tilde E_j)=\mu(E_j)\ge m$, $\int_{\tilde E_j}|q_j|^2=\int_{E_j}|p_j|^2<1/j$,
and $\operatorname{spec}q_j\subset(N_j+D_jA_j)\cup(N_j+D_jB_j)$. So $C(\tilde E_j,\Lambda_1\cup\Lambda_2)>j$.
*$R(\Lambda_1)\le R$* (same for $\Lambda_2$). A nonzero difference $x-y$, $x\in N_j+D_jA_j$, $y\in N_k+D_kA_k$, is of *type* $(j,k)$.
Sizes: type $(j,j)$ differences are nonzero multiples of $D_j$ with $|r|\le D_jd_j<N_j/4$; type $(j,k)$, $j>k$, lie in
$I_{jk}=[N_j-N_k-D_jd_j-D_kd_k,\ N_j-N_k+D_jd_j+D_kd_k]\subset(N_j/4,\ 2N_j)$ (use $N_k,D_jd_j,D_kd_k<N_j/4$), and type $(k,j)$ in $-I_{jk}$.
Claim: one value $r\ne0$ is never of two different types. (a) $(j,k)$ vs $(j',k')$, $j>k$, $j'>k'$, $j>j'$: $I_{j'k'}\subset(-\infty,N_j/4)$
since $N_{j'}+D_{j'}d_{j'}+D_{k'}d_{k'}<N_j/4$. (b) $(j,k)$ vs $(j,k')$, $k>k'$: equality $D_ja-D_ka''-N_k=D_jb-D_{k'}b''-N_{k'}$ gives
$D_j(a-b)=(N_k+D_ka'')-(N_{k'}+D_{k'}b'')\in\Delta_{<j}\setminus\{0\}$ (nonzero by the sizes), contradicting the choice of $D_j$.
(c) $(j,k)$, $j\ne k$, vs $(i,i)$: if $i\le\max(j,k)$ then $|r|>N_{\max(j,k)}/4>D_id_i$; if $i>\max(j,k)$ then $r\in\Delta_{<i}\setminus\{0\}$ is
not a multiple of $D_i$. (d) $(i,i)$ vs $(i',i')$, $i<i'$: $D_{i'}(a-a')=D_i(b-b')$ forces $D_{i'}\mid(b-b')$, impossible as $0<|b-b'|\le d_i<D_{i'}$.
Multiplicities within one type: type $(j,j)$: $\le R(A_j)\le R$. Type $(j,k)$, $j>k$: $D_ja-D_ka'=D_jb-D_kb'$ gives
$D_j(a-b)=D_k(a'-b')$, so $D_j\mid(a'-b')$ with $|a'-b'|\le d_k<D_j$: $a'=b'$, $a=b$; multiplicity 1. Hence $R(\Lambda_1)\le R$. ∎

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

*Explicit size* ($J=2$): $N(\mu)=\lceil 2304R/(\pi^4\mu^6)\rceil\approx 23.7R\mu^{-6}$, $n(\mu)=\max\{N(\mu/2),8(1+R)\}\approx1514R\mu^{-6}$,
so $\log C(E,\Lambda)\le(4n/\mu+1)\log W(\mu)+\log 2\lesssim (8n^2/\mu)\log(n^5/\mu^2)\lesssim R^2\mu^{-13}\log(2R/\mu)$ — far worse than
Nazarov's $\mu^{-2-\varepsilon}$, but depending on $(R,\mu(E))$ only. (Corrected from an earlier save, which had $R$ instead of $R^2$.)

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
super-lacunary $N_k$ and every element of every $J_k$ repeated infinitely often (union not in any $\mathcal Z_{R'}$, but $K_\varphi\le1$);
**two Hadamard sequences** $\Lambda_1=\{N_k\}$, $\Lambda_2=\{M_k\}\subset\mathbb N$, both with ratio $\ge3$ (so $R(\Lambda_i)=1$), e.g. $M_k=N_k+s_k$
with arbitrary $s_k$: with $\varphi(\mu)$ = a nearest point of $\Lambda_1$ (ties broken arbitrarily), $K_\varphi\le 2$ [proved: let
$\mu=N_j+r\in\Lambda_2$, $\varphi(\mu)\ne N_j$, so some $N_k\ne N_j$ has $|\mu-N_k|\le|r|$. If $r>0$: $N_k\in(N_j,N_j+2r]$, so $3N_j\le N_k\le N_j+2r$,
$N_j\le r$, $\mu\in(r,2r]$; this interval contains at most one element of $\Lambda_2$ (ratio $\ge3$), and $\mu$ determines $N_j=\mu-r$: at most one
pair. If $r<0$: $N_k\in[N_j-2|r|,N_j)$, so $N_j-2|r|\le N_j/3$, $N_j\in(|r|,3|r|]$ (as $\mu\ge1$); this interval contains at most one element
of $\Lambda_1$, which determines $\mu$: at most one pair]. Hence any union of two Hadamard sequences (ratio $\ge3$) satisfies
$C(E,\Lambda_1\cup\Lambda_2)\le F_{1,2}(\mu(E))$, uniformly in the sequences.
*Any ratio $q_0>1$* [proved]: if $\Lambda_1,\Lambda_2\subset\mathbb N$ both have ratio $\ge q_0>1$, then $R(\Lambda_i)\le R(q_0):=1+\log\frac{q_0}{q_0-1}/\log q_0$ (if
$N_j-N_k=r>0$ then $r\ge N_j-N_{j-1}\ge(1-1/q_0)N_j$, so $N_j\in[r,\frac{q_0r}{q_0-1}]$) and nearest-point anchoring has $K_\varphi\le K(q_0):=1+\log\frac{3q_0-1}{q_0-1}/\log q_0$:
an unanchored pair $(\lambda,\mu)$, $r=\mu-\lambda$, has some $\lambda'\in\Lambda_1\setminus\{\lambda\}$ with $|\mu-\lambda'|\le|r|$, so $0<|\lambda-\lambda'|\le2|r|$ and
$\lambda,\lambda'\le Y:=\frac{2q_0|r|}{q_0-1}$; if $r>0$ then $\mu\in(r,Y+r]$ (at most $K(q_0)$ elements of $\Lambda_2$; $\mu$ determines $\lambda$), if $r<0$ then
$\lambda\in(|r|,Y]$ (at most $K(q_0)$ elements of $\Lambda_1$; $\lambda$ determines $\mu$). So $C(E,\Lambda_1\cup\Lambda_2)\le F_{R(q_0),K(q_0)}(\mu(E))$.
(Such a union is a Sidon set in the sense of harmonic analysis; whether this case also follows from the literature on those sets was not checked.)

**Corollary A4′ (few heavy cross differences) [proved, modulo A4].** Let $\rho_{12}(r)=\#\{(\lambda,\mu)\in\Lambda_1\times\Lambda_2:\mu-\lambda=r\}$. If
$H:=\{r:\rho_{12}(r)>K\}$ has $|H|\le T$, then $C(E,\Lambda_1\cup\Lambda_2)\le F_{R,K+RT}(\mu(E))$.
*Proof.* Order $H$. For $\mu\in\Lambda_2$ with $H(\mu):=\{r\in H:\mu-r\in\Lambda_1\}\ne\emptyset$ put $\varphi(\mu)=\mu-\min H(\mu)$; otherwise let $\varphi(\mu)\in\Lambda_1$ be
arbitrary. An unanchored pair $(\mu-r,\mu)$ with $r\notin H$: at most $\rho_{12}(r)\le K$ of them. With $r\in H$: then $\mu-r'\in\Lambda_1$ for some
$r'\in H\setminus\{r\}$, so $(\mu-r')-(\mu-r)=r-r'$ is a difference of $\Lambda_1$; for each $r'$ at most $R$ such $\mu$, so at most $R(T-1)$ pairs.
Hence $K_\varphi\le K+RT$; apply A4. ∎
(The test case of A7.2 has $H\supset[1,q]$ typically, so $T\ge q$: this bound is not uniform there.)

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

## A6. (S) for finite unions of $k$ arcs and their periodizations [proved, modulo N93 Cor. 3.5′ and the form of $\tilde E'$ in its proof]

$\mathcal K_k$ := unions of at most $k$ disjoint closed arcs (positive measure). $\mu_*:=1-1/(16(1+R))$.

**Theorem A6.** Let $R,k\ge1$. There is $F_{R,k}:(0,1]\to(0,\infty)$ with $C(E,\Lambda_1\cup\Lambda_2)\le F_{R,k}(\mu(E))$ for all disjoint
$\Lambda_1,\Lambda_2\in\mathcal Z_R$ and all $E=\{t:Dt\in F\}$, $D\in\mathbb N$, $F\in\mathcal K_k$. Explicitly $F_{R,k}(\mu)=2W_k(\mu)^{\lceil128k(1+R)/\mu^2\rceil}$,
$W_k(\mu)=\big(A'''n^3\cdot16k^2(16(1+R))^2/\mu^4\big)^{2n}\big(1+(n+1)\tfrac{192}{\pi^2\mu^3}\big)$, $n=N_k(\mu/2)$, where $N_k(m)=4RL(4L+5)$, $L=\lceil10k^2(1+R)/m^6\rceil$;
so $\log F_{R,k}(\mu)\le B\,k^5(1+R)^4\mu^{-14}\log(2kR/\mu)$, $B$ absolute.

*Extra input from the proof of N93 Cor. 3.5′* (l. 3536–3545, 3599, 3657–3684; periodic corrections l. 3840–3876): the set $\tilde E'$ produced
there is $\tilde E\cap\bigcup\{J\text{ white}\}$, where the $J$ are the arcs of a partition of $\mathbb T$ into equal arcs of length $M'\tau$ and $J$ is
*white* iff $\mu(J\setminus\tilde E)\ge\gamma|J|$ with $\gamma=\nu/(8\mu(\tilde E))>0$; or (branch $M\tau>1$) the conclusion holds with $(\mathbb T\setminus\tilde E)\cup\tilde E'=\mathbb T$.

*Step 1 ((H) on $\mathcal K_k$).* For $F'\in\mathcal K_k$, $\mu(F')=m$: $|\hat\chi_{F'}(r)|\le k/(\pi|r|)$, so $\varepsilon_L(F')^2\le4k^2/(\pi^2L)$ and, as in A6-arc Step 1
below, A5 with $L=\lceil10k^2(1+R)/m^6\rceil$ gives $S_{F'}$, $|S_{F'}|\le N_k(m)$, with $\int_{F'}|u|^2\ge\frac{\pi^2m^3}{24}\|u\|^2$ if $\hat u|_{S_{F'}}=0$.

*Step 2 (choice of the shift).* Let $E\in\mathcal K_k$, $\mu(E)=\mu<\mu_*$, $\psi(s)=\mu(E\setminus(E+s))$ ($=\mu(\tilde E\setminus(\tilde E+s))$). $\psi$ is continuous,
subadditive ($x\in E\setminus(E+s_1+s_2)$ ⇒ $x\notin E+s_1$ or $x\in(E+s_1)\setminus(E+s_1+s_2)$), and $\int_0^1\psi=\mu(1-\mu)$. If $\psi\le\eta$ on $[0,s_0]$
then $\psi(s)\le\lceil s/s_0\rceil\eta$ everywhere, so $\mu(1-\mu)\le(1/s_0+1)\eta$. With $s_0=\mu/(2k)$ there is $s_1\in(0,s_0]$ with
$\nu:=\psi(s_1)\ge\mu(1-\mu)s_0/2\ge\mu^2(1-\mu_*)/(4k)$. Put $n=N_k(\mu/2)$, $\tau=s_1/n$.

*Step 3 ($EP_{\rm loc}$).* For $t\in(0,\tau)$: if $E=\bigcup_i[a_i,b_i]$, then $E''_t:=\bigcup_{b_i-a_i>nt}[a_i,b_i-nt]\subset\bigcap_{j=0}^n(E-jt)=E_t$, $E''_t\in\mathcal K_k$,
$\mu(E''_t)\ge\mu-knt\ge\mu/2$. Choose $a_j$, $\sum|a_j|^2=1$, with $u=\sum_{j=0}^na_jf_{jt}$, $\hat u|_{S_{E''_t}}=0$ (at most $n$ conditions). Then
$\|u\|^2\le\frac{192}{\pi^2\mu^3}\int_{E''_t}|u|^2\le\frac{192}{\pi^2\mu^3}(n+1)\int_E|f|^2=:\kappa^2$. So $f\in EP^n_{\rm loc}(\tau,\kappa)$, and $\psi(n\tau)=\nu$.

*Step 4 (expansion stays in $\mathcal K_k$).* Cor. 3.5′ gives $E_1:=E\cup\tilde E'\supset E$, $\mu(E_1)\ge\mu+\nu/2$, $\int_{E_1}|f|^2\le W_k(\mu)\int_E|f|^2$ (insert
$1/\nu^2\le16k^2/(\mu^4(1-\mu_*)^2)$ and $\mu(\tilde E)\le1$). By the extra input, $E_1=\mathbb T$ or $E_1=E\cup\bigcup\{J\text{ white}\}$, and white means
$\mu(J\cap E)\ge\gamma|J|>0$. **Claim: $E_1\in\mathcal K_k$.** Call a maximal union of consecutive white $J$'s a *run*. An arc $I$ of $E$ meets at most one
run: otherwise $I$ (connected) contains a whole arc of the circle between two runs, hence a black $J$; but then $J\subset E$, so $J$ is white.
Each run meets some arc of $E$ (it carries $E$-mass). So #runs $\le$ #arcs of $E$ meeting a run, and every component of $E_1$ either
contains a run or is an arc of $E$ meeting no run: at most $k$ components. ∎(claim)

*Step 5 (iteration).* Let $\mathcal C_k(\mu)=\sup\{C(E,\Lambda):\Lambda\in\mathcal U_R,E\in\mathcal K_k,\mu(E)\ge\mu\}$; $\mathcal C_k\le2$ on $[\mu_*,1]$ (A0(b)). $W_k$ is
nonincreasing, so with $\delta_k(\mu)=\mu^2(1-\mu_*)/(8k)\le\nu/2$: $\mathcal C_k(\mu)\le W_k(\mu)\,\mathcal C_k(\mu+\delta_k(\mu))$; after $\lceil1/\delta_k(\mu)\rceil=\lceil128k(1+R)/\mu^2\rceil$
steps the measure exceeds $\mu_*$.

*Step 6 (periodization).* As in Step 5 of the arc proof below: $C(\{Dt\in F\},\Lambda)\le\max_jC(F,\Lambda^{(j)})$. ∎

*Consequence.* A failure of (S) needs sets $E$ that are not uniformly approximable by boundedly many arcs: if $E'\in\mathcal K_k$,
$\mu(E')\ge\mu(E)/2$ and $\mu(E'\setminus E)\le1/(16(1+R)F_{R,k}(\mu(E)/2)^2)$, then $C(E,\Lambda)\le2F_{R,k}(\mu(E)/2)$ (Λ(4) + Hölder). Fat Cantor sets and other
sets without interior at the relevant scale are the remaining case, matching A5.

### A6-arc. Arcs and periodized arcs by doubling (alternative proof for $k=1$, using N93 §§3.1–3.2 and Lemma 3.3 only)

**Theorem A6-arc.** Let $R\ge1$, $\Lambda_1,\Lambda_2\in\mathcal Z_R$ disjoint, and let $E=\{t:Dt\in I\}$ with $D\in\mathbb N$ and $I\subset\mathbb T$ an
arc (so $\mu(E)=|I|=:\mu$, normalized length). Then $C(E,\Lambda_1\cup\Lambda_2)\le W_a(\mu)^{\lceil\log_2(1/\mu)\rceil}$ (and $\le W_a(\mu)$ if
$\mu\ge1/2$), where with $L=\lceil 640(1+R)/\mu^6\rceil$, $n=4RL(4L+5)$ and the absolute constant $A\ge1$ of N93 Lemma 3.3,
$$W_a(\mu)=2(2A)^{2n}\Big[1+4(4n)^{2n}\{200(n+1)\}^{4n}(n+1)\tfrac{192}{\pi^2\mu^3}\Big].$$
Consequently $\log C(E,\Lambda)\le B\,R^3\mu^{-12}\log^2(2R/\mu)$, $B$ absolute: (S) holds on this class of sets, uniformly in the spectra.

*Cited results* (stated with hypotheses; draft line numbers).
- (N93 §1 + §3.2, l. 3374–3480, valid verbatim for 1-periodic functions, l. 3796–3824.) Let $f\in EP^n_{\rm loc}(\tau,\kappa)$ on the circle,
  i.e. for every $t\in(0,\tau)$ there are $a_0,\dots,a_n$, $\sum|a_k|^2=1$, with $\|\sum_ka_kf_{kt}\|_{L^2(\mathbb T)}\le\kappa$, $f_{kt}(z)=f(e^{2\pi ikt}z)$.
  Then there are $\lambda_1,\dots,\lambda_n\in\mathbb R$ and $\Phi\ge0$ with $\|\Phi\|_{L^2(\mathbb T)}\le\{200(n+1)\}^{2n}\kappa$ such that for every
  $M\ge1$ and every interval $J$ of length $\le\min(M\tau,1)$ (view $f$ as 1-periodic on $\mathbb R$) some $p_J(x)=\sum_{j\le n}c_je^{2\pi i\lambda_jx}$
  satisfies $|f-p_J|\le M^n\Phi$ on $J$.
- (N93 Lemma 3.3, l. 3491.) If $p$ is an exponential polynomial of order $n$ with imaginary exponents, $I$ an interval, $e\subset I$,
  $|e|>0$, then $\|p\|_{L^2(I)}\le\{A|I|/|e|\}^{n-1/2}\|p\|_{L^2(e)}$.

*Step 1 (Lemma K on arcs).* For an arc $I'$ of length $m$: $s(I')=\sup_{r\ne0}|\sin(\pi mr)/(\pi r)|\le\sin(\pi m)/\pi$ and
$\varepsilon_L(I')^2=\sum_{0<|r|\le L}\frac{r^2}{(L+1)^2}|\hat\chi_{I'}(r)|^2+\sum_{|r|>L}|\hat\chi_{I'}(r)|^2\le\frac{2L}{\pi^2(L+1)^2}+\frac2{\pi^2L}\le\frac4{\pi^2L}$
(as $|\hat\chi_{I'}(r)|\le1/(\pi|r|)$). With $L_a(m)=\lceil10(1+R)/m^6\rceil$ we get $2(1+R)^{1/2}\varepsilon_L\le\frac{4(1+R)^{1/2}}{\pi\sqrt L}\le\frac{\pi^2m^3}{24}$
(since $9216/\pi^6<10$), so A5 gives $S_{I'}$, $|S_{I'}|\le N_a(m):=4RL_a(m)(4L_a(m)+5)$, with
$\int_{I'}|u|^2\ge\frac{\pi^2m^3}{24}\|u\|^2$ whenever $\hat u|_{S_{I'}}=0$. $N_a$ and $K_a(m):=24/(\pi^2m^3)$ are nonincreasing.

*Step 2 ($EP_{\rm loc}$).* Let $E$ be an arc, $|E|=\mu<1$, $n:=N_a(\mu/2)$ (this is the $n$ of the theorem), $\tau:=\mu/(2n)$. For $t\in(0,\tau)$,
$E_t:=\bigcap_{k=0}^ne^{-2\pi ikt}E$ is an arc of length $\mu-nt\ge\mu/2$, so $|S_{E_t}|\le n$. Given $f\in L^2_\Lambda$, pick $a_k$ ($\sum|a_k|^2=1$)
with $u:=\sum_{k=0}^na_kf_{kt}$ satisfying $\hat u|_{S_{E_t}}=0$ ($n$ linear conditions, $n+1$ unknowns; $u\in L^2_\Lambda$). By Step 1 and
Cauchy–Schwarz, $\|u\|^2\le K_a(\mu/2)\int_{E_t}|u|^2\le K_a(\mu/2)\sum_k\int_{E_t}|f_{kt}|^2\le(n+1)K_a(\mu/2)\int_E|f|^2=:\kappa^2$, since
$e^{2\pi ikt}E_t\subset E$. So $f\in EP^n_{\rm loc}(\tau,\kappa)$. Note $K_a(\mu/2)=192/(\pi^2\mu^3)$.

*Step 3 (doubling).* Let $J\supset E$ be the concentric arc of length $\min(2\mu,1)$; $|J|\le4n\tau$, so with $M=4n$ the cited
approximation gives $p_J$ with $|f-p_J|\le(4n)^n\Phi$ on $J$. Lemma 3.3 with $e=E$, $|J|/|E|\le2$:
$\|f\|_{L^2(J)}\le\|p_J\|_{L^2(J)}+(4n)^n\|\Phi\|\le(2A)^{n-1/2}\big(\|f\|_{L^2(E)}+(4n)^n\|\Phi\|\big)+(4n)^n\|\Phi\|
\le(2A)^{n-1/2}\big(\|f\|_{L^2(E)}+2(4n)^n\|\Phi\|\big)$. Squaring and inserting $\|\Phi\|^2\le\{200(n+1)\}^{4n}\kappa^2$:
$\int_J|f|^2\le W_a(\mu)\int_E|f|^2$.

*Step 4 (iteration).* Let $\mathcal A(\mu)=\sup\{C(E,\Lambda):\Lambda\in\mathcal U_R,\ E\text{ an arc},\ |E|\ge\mu\}\in[1,\infty]$ (nonincreasing). For an arc
$E$ with $|E|=\mu'\ge\mu$: $\|f\|^2\le C(J,\Lambda)\int_J|f|^2\le\mathcal A(\min(2\mu',1))W_a(\mu')\int_E|f|^2$, and $W_a$ is nonincreasing, so
$\mathcal A(\mu)\le W_a(\mu)\,\mathcal A(\min(2\mu,1))$ in $[0,\infty]$, with $\mathcal A(1)=1$. After $\lceil\log_2(1/\mu)\rceil$ steps the claim follows for arcs.

*Step 5 (periodized arcs).* For $E=\{Dt\in I\}$ write $f(t)=\sum_{j=0}^{D-1}e^{ijt}F_j(Dt)$, $\operatorname{spec}F_j\subset\Lambda^{(j)}:=\{(\lambda-j)/D:\lambda\in\Lambda,\
\lambda\equiv j\ (D)\}$. Substituting $t=(s+2\pi k)/D$ and using Parseval for the discrete Fourier transform in $k$:
$\int_E|f|^2=\sum_j\int_I|F_j|^2$ and $\|f\|^2=\sum_j\|F_j\|^2$. Each $\Lambda^{(j)}=\Lambda^{(j)}_1\sqcup\Lambda^{(j)}_2$ with $\Lambda_i^{(j)}$ an affine image of a
subset of $\Lambda_i$, so $R(\Lambda_i^{(j)})\le R$. Hence $C(E,\Lambda)\le\max_jC(I,\Lambda^{(j)})\le\mathcal A(|I|)$. ∎

*Size.* $n\le 4R(641(1+R)\mu^{-6})(2565(1+R)\mu^{-6})\le 7\cdot10^6R(1+R)^2\mu^{-12}$, $\log W_a\le 7n\log(Bn)$, giving the stated bound.

*Remarks.* (i) For a *fixed* $\Lambda$ the weak form on arcs is trivial: if arcs $E_j\to E_\infty$ had $C(E_j,\Lambda)\to\infty$, then a fixed arc
$E'\Subset E_\infty$ lies in all $E_j$ for large $j$, and $C(E_j,\Lambda)\le C(E',\Lambda)<\infty$ (Mikheev + $\Lambda(4)$). A6 is the uniform statement.
(ii) This proof needs (H) only for the sets $E_t$ (arcs again) and replaces Corollary 3.5′ by a doubling step that keeps the class of
arcs. The doubling step itself does not extend to $k$ arcs (components of $J$ can have small $E$-density); Theorem A6 above handles
$k$ arcs through Corollary 3.5′ instead, using that its expansion step preserves $\mathcal K_k$. Neither argument reaches general $E$:
(H) is not known for general sets (that is Lemma K).
(iii) Rotations and the periodization of Step 5 preserve the class; A6 holds for every $E$ that is a rotation of $\{Dt\in I\}$.
(iv) Alternative one-step proof for an arc with $\mu<7/8$ [proved, modulo N93 Cor. 3.5′ in its periodic form, l. 3846–3876]: with
$\tilde E=\mathbb T\setminus E$, $\psi(s)=\mu(\tilde E\setminus e^{2\pi is}\tilde E)=s$ for $s\le\min(\mu,1-\mu)$, so in the proof of A2 $\sigma=\nu=\mu/(2n)$,
$\tau=\nu/n$, and Nazarov's $M=8n\mu(\tilde E)/\nu$ has $M\tau=8(1-\mu)>1$. In that branch of the periodic Corollary 3.5 the whole period is one white
interval and the conclusion is $\int_{\mathbb T}|f|^2\le(A'''n^3/\nu^2)^{2n}(\tilde\kappa^2+\kappa^2)$, i.e. $C(E,\Lambda)\le(4A'''n^5/\mu^2)^{2n}(1+(n+1)K_a(\mu/2))$ with
$n=N_a(\mu/2)$, no iteration. For $\mu\ge7/8$ use a sub-arc of length $7/8$. (For $k\ge2$ arcs use Theorem A6: there $\psi$ can plateau,
e.g. at $k\cdot$gap when the gaps are short, so the shift must be chosen as in its Step 2.)

---------------------------------------------------------------------------------------------------------------------------

## A7. The smallest missing lemma, and evidence

**A7.1 Reformulation as a singular-value statement [proved].** Write $T_E=\begin{pmatrix}G_1&X_E^*\\X_E&G_2\end{pmatrix}$ on
$\ell^2(\Lambda_1)\oplus\ell^2(\Lambda_2)$ with $G_i=\mu(E)I+Q_i$, $\|Q_i\|_{HS}^2\le R\mu(E)(1-\mu(E))$ (N93 step (i)), and the **cross compression**
$X_E=P_{\Lambda_2}\chi_EP_{\Lambda_1}$, matrix $(\hat\chi_E(\mu-\lambda))_{\mu\in\Lambda_2,\lambda\in\Lambda_1}$ (up to the sign convention). Let $\sigma_1\ge\sigma_2\ge\dots$
be its singular values. $T_0:=\begin{pmatrix}\mu I&X_E^*\\X_E&\mu I\end{pmatrix}$ has spectrum $\{\mu\pm\sigma_k\}\cup\{\mu\}$, and by min-max, for $\delta>0$,
$\#\{{\rm eig}(T_E)<c\}\le\#\{\sigma_k>\mu-c-\delta\}+2R\mu/\delta^2$ and $\#\{\sigma_k>\mu-c\}\le\#\{{\rm eig}(T_E)<c+\delta\}+2R\mu/\delta^2$. Hence

> **Lemma S$_R$ (missing).** There are $N_R(m)<\infty$, $\delta_R(m)>0$ such that for all disjoint $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and all
> $E$ with $\mu(E)=m$: $\#\{k:\sigma_k(X_E)>m-\delta_R(m)\}\le N_R(m)$.

is equivalent to Lemma K$_R$, hence (A2) to (S)$_R$ and (A1.3) to (W) for all pairs. (K⇒S: if $\#\{{\rm eig}(T_E)<1/K\}\le N$, the
second inequality with $c=\delta=1/(2K)$ gives S$_R$ with $\delta_R=1/(2K)$, $N_R=N+8R\mu K^2$. S⇒K: the first inequality with
$c=\delta=\delta_R/2$ gives K with $1/K=\delta_R/2$, count $\le N_R+8R\mu/\delta_R^2$. In particular (S) gives S$_R$ with $\delta_R=1/(2F_R)$.)
Known about $X_E$ [proved]: (a) $\|X_E\|_{\rm ess}\le s(E)\le\sin(\pi m)/\pi<m$ (A5: ess. spectrum of $T_E$ in $[m-s(E),1]$ and $Q_i$ compact),
so for each $E$ only finitely many $\sigma_k$ exceed $m-\delta$ once $\delta<m-s(E)$; the issue is uniformity in $E$. (b) Structure:
$X_E=\sum_{r\ne0}\hat\chi_E(r)S_r$ (entrywise), $S_r$ the partial isometry $e_\lambda\mapsto e_{\lambda+r}$ on $D_r:=\Lambda_1\cap(\Lambda_2-r)$; the "cherry
bound" $|D_r\cap D_{r'}|\le R$, $|(D_r+r)\cap(D_{r'}+r')|\le R$ for $r\ne r'$ holds. (c) $X_E$ is in general **not compact** (shift case:
$X_E=\hat\chi_E(\pm1)U+{\rm HS}$, $U$ the shift isometry), so no Schatten-norm bound can work; A3/A4 succeed by moving the
non-compact part into finite "fibers" bounded below by a Turán lemma, and the rest is Hilbert–Schmidt. The fibers there do not
depend on $E$; in general they would have to (A5 chooses them by the Fourier scale $L$ of $E$, which is not uniform).
(d) **Extremal sets have bounded arc complexity relative to the diameter** [proved]. Let $\Lambda\subset[a,a+N]$ be finite, $\mu(E)\ge m$, and $f$ a
bottom eigenvector of $T_E$. $|f|^2-c^2$ is a real trigonometric polynomial of degree $\le N$, so it has at most $2N$ zeros unless $|f|\equiv c$; choose
$c$ with $\mu\{|f|<c\}=m$ and put $E'=\overline{\{|f|<c\}}$, a union of at most $N$ arcs. By the bathtub principle $\int_{E'}|f|^2\le\int_E|f|^2$ (if $|f|\equiv c$,
$\int_E|f|^2\ge m\|f\|^2=\int_{E'}|f|^2$ for any $E'$), so $C(E',\Lambda)\ge C(E,\Lambda)$. With A1.1: **(S)$_R$ ⇔ $\sup_k\mathcal C_k(m)<\infty$ for every $m$**, where
$\mathcal C_k$ is the optimal constant on $\mathcal K_k$ (A6, Step 5). A6 proves $\mathcal C_k(m)\le F_{R,k}(m)<\infty$ for each $k$; the $k$-dependence enters only
through the Fourier tail $\varepsilon_L(F')\le2k/(\pi\sqrt L)$ of $k$-arc sets in Step 1 and through the shift range $s_0=\mu/(2k)$ in Step 2. The missing
lemma can be stated as "Lemma K on $\bigcup_k\mathcal K_k$ with $N,K$ independent of $k$": by approximation in measure and A0(a)
($|\int_{E'}|u|^2-\int_{E''}|u|^2|\le2(1+R)^{1/2}\mu(E'\triangle E'')^{1/2}\|u\|^2$) this is Lemma K for all sets, hence (S) by A2 (not by A6, whose Step 2
is $k$-dependent).

**A7.2 Smallest open test case.** $\Lambda_1=A$ a dense Sidon set (e.g. Erdős–Turán $A_p=\{2px+(x^2\bmod p)\}$), $\Lambda_2=\{a+i(a):a\in A\}\in\mathcal Z_R$
with displacements $1\le i(a)\le q$, $q\to\infty$ (e.g. $q\asymp p$, the typical gap). A3 gives a bound depending on the number of distinct
displacements, $J=|i(A)|+1\le q+1$ (since $\Lambda\subset\bigcup_{s\in\{0\}\cup i(A)}(A+s)$), so the open case is $|i(A)|\to\infty$; A4 gives one
depending on $K_\varphi\le q$; A6 covers unions of $k$ arcs uniformly in $q$ but not in $k$; nothing covers general $E$ uniformly in
$q$. By A5 and A6 a counterexample in this family needs sets $E$ with slowly decaying Fourier tail that are not approximable (in the
sense of the Consequence of A6) by boundedly many arcs. Here $X_E=X^{\rm anch}+X^{\rm un}$ with
$X^{\rm anch}e_a=\hat\chi_E(i(a))e_{a+i(a)}$ (all singular values $\le s(E)<m$) and $X^{\rm un}$ of unanchored cross multiplicity $\le q$.

**A7.3 Evidence.**
- [proved] The essential part is uniform (A7.1(a)); A3, A4 cover all shift-type, anchored and lacunary situations for every $E$, and
  A6 covers every union in $\mathcal U_R$ for sets of bounded arc complexity.
- [heuristic, not a proof] Steinhaus model: if $e^{i\lambda t}$ ($\lambda\in\Lambda_1$) behaved like independent Steinhaus variables $w_\lambda$, independent of
  the low-frequency variables in $e^{ii(\lambda)t}$, then $f=\sum_\lambda w_\lambda(c_\lambda+d_\lambda e^{ii(\lambda)t})$ is, conditionally, a Steinhaus linear form with
  coefficient norm $\sum_\lambda|c_\lambda+d_\lambda e^{ii(\lambda)t}|^2$, whose integral over any $F$ is $\ge(\mu(F)-s(F))\|f\|^2$ (bathtub, termwise); this gives
  uniform anti-concentration. Dense Sidon sets are far from independent, so this is only a heuristic.
- [numerical] `code_A/probe.py`, `probe2.py` (grid $G=2^{15}$, alternating minimization: bottom eigenvector of $T_E$ ↔ $E$ = sublevel set of
  measure $m$, 6 starts × ≤40 iterations; the output is an upper bound for $\inf_E\lambda_{\min}(T_E)$, i.e. a lower bound for $\sup_EC(E,\Lambda)$). At
  $m=1/2$, $A=A_p$, $p=7,\dots,53$ ($|A|=p$): single Sidon set of size $2p$: $\lambda_{\min}\approx0.12$–$0.14$; $A\cup(A+1)$: $0.028\to0.058$
  (increasing in $p$); $A\cup\{a+i(a)\}$, $i(a)$ uniform in $[1,p]$: $0.04$–$0.065$; uniform in $[1,4]$: mostly $0.04$–$0.065$ with
  isolated dips to $0.002$–$0.011$ at small $p$ (local clusters of 4–5 nearby frequencies, finite-configuration effects); $A\cup A'$
  ($A'$ a second Erdős–Turán-type set): $0.011$–$0.068$. Structured $B$ ($2A+1$, $N+7-A$, $A+(a\bmod3)+1$, block-dependent shifts,
  $A+(x^2\bmod7)+1$), $p=11,\dots,61$: all in $[0.018,0.07]$, no downward trend. At $m=1/4$ (`probe_m025.txt`): single $0.020$–$0.029$;
  $A\cup(A+1)$: $0.0015\to0.0063$; random displacements: $0.003$–$0.018$ for $p\ge13$ (dips to $10^{-6}$–$10^{-4}$ at $p\le11$, local clusters).
  *Optimizing $B$ itself* (`search.py`: 1500 local moves of single elements of $B$, constraint $R(B)\le2$, $A=A_p$, $m=1/4$, start $B=A+1$;
  `search_m025.txt`): $\inf\lambda_{\min}$ found $=3.2\cdot10^{-6},\,7.3\cdot10^{-5},\,2.6\cdot10^{-4},\,3.8\cdot10^{-4}$ for $p=11,17,23,31$
  (optimized unions have $R(A\cup B)=5$–$8$: the search builds local clusters). Same search over *single* sets $S$, $|S|=2p$
  (`search_single.py`, `search_single_m025.txt`): $R(S)\le2$: $6.8\cdot10^{-4},\,4.1\cdot10^{-3},\,2.6\cdot10^{-3}$; $R(S)\le4$:
  $3.1\cdot10^{-7},\,5.1\cdot10^{-6},\,3.4\cdot10^{-5}$ ($p=11,17,23$). So at these sizes optimized unions of two $\mathcal Z_2$-sets behave like
  single sets with $R\approx3$–$4$: a finite-configuration effect, no union-specific mechanism detected. Confirmed by `diagnose.py`
  (`diagnose_m025.txt`): for the optimized $B$ at $p=17,23,31$ the bottom eigenvector has participation number $\approx2.2$ and $>99\%$ of its
  mass on three consecutive integers ($\{388,389,390\}\subset B$; $\{739\}\subset A$, $\{740,741\}\subset B$; $\{885,886,887\}\subset B$), i.e. the search found
  small quadratic polynomials $e^{ixt}(c_0+c_1e^{it}+c_2e^{2it})$, allowed already inside one $\mathcal Z_2$ set; only at $p=11$ is it spread over $A$ and $B$
  (participation $6.1$).
  *Test case A7.2 directly* (`search_disp.py`, `disp_p17.txt`: local search over the displacement function $i:A\to[1,q]$,
  $R(B)\le2$, $m=1/4$, 2 restarts × 500 moves): $p=17$, $q=1,2,4,8,16,34$: $\inf\lambda_{\min}=1.5\cdot10^{-3},\,4.6\cdot10^{-4},\,7.2\cdot10^{-5},\,4.6\cdot10^{-4},
  \,8.4\cdot10^{-6},\,4.8\cdot10^{-5}$: not monotone in $q$ (search noise), and never below the single-set level $5.1\cdot10^{-6}$ for $R(S)\le4$ at the
  same size. $p=31$ (`disp_p31.txt`, 400 moves), $q=1,2,4,8,16,32,62$: $5.4\cdot10^{-3},\,5.1\cdot10^{-4},\,3.9\cdot10^{-3},\,3.0\cdot10^{-3},\,3.7\cdot10^{-3},
  \,3.0\cdot10^{-3},\,1.1\cdot10^{-3}$: no trend in $q$, and larger than at $p=17$ (small configurations are easier to make bad).
  This is weak evidence for (S) at small sizes only: any finite union has finite $R(\Lambda_1\cup\Lambda_2)$, so numerics at $|\Lambda|\le122$
  cannot separate "bounded below by a tiny constant" from "tends to 0"; the informative families are those where $R(\Lambda_1\cup\Lambda_2)$
  grows with $p$ (shift and displacement unions), and there $\inf_E\lambda_{\min}$ does not decrease.

**A7.4 Failed routes [failed].**
- *Large spectrum split.* $\chi_E=\psi_\eta+\rho_\eta$ with $\psi_\eta$ = the part on $\{|\hat\chi_E|\ge\eta\}$ ($\le m/\eta^2$ frequencies): the remainder need
  not be small in operator norm on $L^2_\Lambda$ even for one Sidon set $A$, $|A|=N$. Rigorous version (unbounded multiplier): for
  $g=N^{-1/2}\sum_{a\in A}e^{iat}$, $\rho=|g|^2-1$ has $\|\hat\rho\|_\infty=1/N$, $\|\rho\|_2^2=1-1/N$, and $\langle\rho g,g\rangle=\|g\|_4^4-1=1-1/N$ [proved].
  Bounded version [heuristic, CLT]: $F=\{|g|^2\ge1\}$ should give $\langle(\chi_F-\mu(F))g,g\rangle\approx1/e$ with $\sup_{r\ne0}|\hat\chi_F(r)|=O(1/N)$.
  So smallness of coefficients cannot replace the HS count; only the *count* of large eigenvalues matters.
- *Schatten-$p$ bounds* for the off-fiber part: fail by A7.1(c) (backtracking walks give $\operatorname{tr}(X^*X)^{p}=\infty$).
- *Average cross multiplicity.* $\sum_r\rho_{12}(r)^2\le(1+R)|\Lambda_1||\Lambda_2|$ (additive energy) is only an average bound and gives
  counts growing with $|\Lambda|$.
- *Fiberwise HS in the test case.* With fibers $\{a,a+i(a)\}$ the diagonal part is uniform (two-term bound $\pi^2m^3/12$), but the
  unanchored cross part has $\|X^{\rm un}\|_{HS}^2$ up to $\max_r|(A-A)\cap[r-q,r-1]|\,\mu(E)\asymp q\,\mu(E)$ for dense Sidon $A$ and suitable $E$,
  so the HS count of A4 grows with $q$; any proof must count large singular values without HS.

**A7.5 Suggested next steps.** (1) Lemma K on $\bigcup_k\mathcal K_k$ with $N,K$ independent of $k$ (A7.1(d)): replace the Fourier-tail input in
A6 Step 1 by a local argument at the scale of the arcs. (2) Test case with $J=|i(A)|$ distinct displacements: improve the dependence
on $J$ in A3 (currently through the $J$-term Turán bound and $J^2R$ in the HS count) to something summable or logarithmic. (3) For a
counterexample: the Steinhaus heuristic (A7.3) must fail, so look for dense Sidon $A$ whose displaced differences $(a-a')+i(a)$
have strong additive structure, together with sets $E$ of unbounded arc complexity.
