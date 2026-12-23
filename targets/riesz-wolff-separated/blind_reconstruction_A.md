Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `riesz-wolff-separated` (problems N041, N045, N056)

Monday 21 December 2026, started 15:30 PT, finished 16:03 PT. Files read in the repository: `blind_statements_A.md`, `targets/ROLES.md`, the problem sheets
N041, N045, N056. No other file of the target folder was listed or opened, no git history was used, and the repository was not searched.
Literature was read from the web and kept in /tmp.

## Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| P1 (main) | **VALID**, complete proof (§§1–4) | stronger form proved: `mu(3Q)` can be replaced by `mu(Q)`, and the cube `Q` by any Borel set |
| P2 | **VALID**, complete proof (§3) | the term `Λ²μ(E)` and the growth hypothesis are superfluous; the estimate is two-sided (§7) |
| P3 | **VALID**, complete proof (§§5–6) | with explicit examples; already `sup_t‖R_{μ,t}1‖_{L²(μ)} = ∞` in the unboundedness statement |
| P4 (literature) | **VALID ONLY AFTER A CORRECTION** (§9) | as worded it is too broad: for homogeneous corner-type Cantor sets with the natural measure the lower bound is in print for all `0<s<d`, including sets with `0<H^s(E)<∞` and zero lower density. For the class of P1 nothing in print was found |

Small corrections to the statements are listed in §10. No result from the literature is used in the proofs of P1–P3; only Fubini, Minkowski and
Doob's maximal inequality are used.

**Route in five lines.** Average the truncations to replace `K` by the bounded odd kernel `K_t(z)=z|z|^{-1}max(|z|,t)^{-s}`. Test the potential
`F` of `μ` against the mean-zero functions `ψ_P(x)=(x−x_P)1_P(x)/diam P`; these form a Bessel system in `L²(μ)`. The part of `F` that comes
from `P` itself gives, after symmetrization, `½∬_{P×P}|x−y|max(|x−y|,t)^{-s} ≥ c·diam P·D(P)μ(P)` (virial identity, no restriction on `s`).
The part that comes from outside `P` is seen only through its oscillation on `P`, which is at most `C n_0^{-κ/d} Σ_k 2^{-k} D(P^{(k)})`,
`P^{(k)}` the k-th ancestor, `κ=½min(1,d−s)`. For `n_0` large this is absorbed. The gain `n_0^{-κ/d}` exists because `s<d`.

## 0. Conventions

- Cells are non-empty. $\ell(P)=\operatorname{diam}P$. For a cell with $\ell(P)>0$ and $n=n(P)$ put $\sigma(P)=c_1n^{-1/d}\ell(P)$. So (B1) says
  that distinct children are at distance $\ge\sigma(P)$, and (B2) says
$$\ell(P_i)\le\tfrac12\sigma(P)\le\tfrac12\ell(P).\tag{0.1}$$
- "$\mu$ on $E$" means $\mu(\mathbb R^d\setminus E)=0$. We may assume $\mu(E)>0$.
- A cell with $\ell(P)=0$ is one point. It has no children, $\mu(P)=0$ because $\mu$ has no atoms, and $D(P)$ is not defined. All sums over cells
  are over the set $\mathcal D$ of cells of positive diameter.
- $E$ has generation $0$, the children of a cell of generation $k$ have generation $k+1$. By (0.1) no cell is its own descendant; two cells are
  disjoint or nested; each cell $P\ne E$ has a unique parent; each generation is finite. $P^{(k)}$ is the $k$-th ancestor of $P$
  ($1\le k\le$ generation of $P$), and $\mathcal D_k(P)$ is the set of $k$-th generation descendants of $P$ in $\mathcal D$.
- The cells of zero diameter form a countable, hence $\mu$-null set. So $\mu$-a.e. $x\in E$ has an infinite chain
  $E=P_0(x)\supset P_1(x)\supset\cdots$ of cells of positive diameter, with $\ell(P_k(x))\to0$.
- $B$ and $\bar B$ are open and closed balls. $C,c>0$ depend only on $d,s,A,c_1$; **they never depend on $n_0$**. Vector valued functions carry the
  Euclidean norm.
- $\kappa=\frac12\min(1,d-s)\in(0,\frac12]$, $\;M=A(3/c_1)^d\ge1$, $\;a=\frac{c_1}4(2A)^{-1/d}$.

## 1. Geometry

**Lemma 1.** Let $P\in\mathcal D$, $n=n(P)$.

(a) If $P'$ is a child of $P$, then $\operatorname{dist}(P',E\setminus P')\ge\sigma(P)\ge2\ell(P')$.

(b) For $x\in P$ and $r>0$, $\mu(P\cap\bar B(x,r))\le A\mu(P)\bigl(n^{-1/d}+\frac{2r}{c_1\ell(P)}\bigr)^d$. In particular
$$\mu(P\cap\bar B(x,r))\le M\mu(P)\Bigl(\frac r{\ell(P)}\Bigr)^d\qquad(x\in P,\ r\ge\sigma(P)).\tag{1.1}$$

(c) If $n_0\ge2^{d+1}A$, then $(\mu\times\mu)\{(x,y)\in P\times P:|x-y|>a\,\ell(P)\}\ge\frac12\mu(P)^2$.

*Proof.* (a) Let $y\in E\setminus P'$ and let $R$ be the smallest cell that contains $P'$ and $y$. Then $R\supseteq P$. If $R_1$ is the child of $R$
containing $P'$, then $y\in R\setminus R_1$, so $\operatorname{dist}(y,P')\ge\sigma(R)$ by (B1). If $R=P$ this is the claim. Otherwise
$R_1\supseteq P$ and $\sigma(R)\ge2\ell(R_1)\ge2\ell(P)\ge\sigma(P)$ by (0.1). The last inequality in (a) is (0.1).

(b) Let $P_i$, $i\in I$, be the children that meet $\bar B(x,r)$, and pick $y_i\in P_i\cap\bar B(x,r)$. By (B1) the balls $B(y_i,\sigma(P)/2)$ are
disjoint, and they lie in $B(x,r+\sigma(P)/2)$. Comparing volumes, $\#I\le(1+2r/\sigma(P))^d$. By (B3),
$\mu(P\cap\bar B(x,r))\le\#I\,A\mu(P)/n\le A\mu(P)(n^{-1/d}+2rn^{-1/d}/\sigma(P))^d$, and $n^{-1/d}/\sigma(P)=1/(c_1\ell(P))$. If $r\ge\sigma(P)$, then
$n^{-1/d}=\sigma(P)/(c_1\ell(P))\le r/(c_1\ell(P))$, which gives (1.1).

(c) Put $r=a\ell(P)$ in (b). Here $n^{-1/d}\le n_0^{-1/d}\le\frac12(2A)^{-1/d}$ and $2a/c_1=\frac12(2A)^{-1/d}$, so
$\mu(P\cap\bar B(x,a\ell(P)))\le A\mu(P)\cdot\frac1{2A}=\frac12\mu(P)$ for every $x\in P$. Integrate the complement over $x\in P$. ∎

**Lemma 2 (growth).** If $x\in E$ has an infinite chain, then $\mu(\bar B(x,r))\le M\sup_kD(P_k(x))\,r^s$ for all $r>0$.

*Proof.* Write $P_k=P_k(x)$, $\ell_k=\ell(P_k)$, $\sigma_k=\sigma(P_k)$; $\ell_{k+1}\le\sigma_k/2$, $\sigma_k<\ell_k$. If $r\ge\ell_0$, then
$\mu(\bar B(x,r))\le\mu(E)=D(E)\ell_0^s\le D(E)r^s$. If $\ell_{k+1}\le r<\sigma_k$, then $\bar B(x,r)\cap E\subset P_{k+1}$ by Lemma 1(a), so
$\mu(\bar B(x,r))\le D(P_{k+1})\ell_{k+1}^s\le D(P_{k+1})r^s$. If $\sigma_k\le r<\ell_k$, then $\bar B(x,r)\cap E\subset P_k$ by Lemma 1(a) (trivially for
$k=0$), and (1.1) gives $\mu(\bar B(x,r))\le MD(P_k)\ell_k^{s}(r/\ell_k)^d\le MD(P_k)r^s$. These ranges cover $(0,\infty)$. ∎

## 2. The regularized kernel

For $t>0$ let $K_t(z)=\dfrac{z}{|z|\max(|z|,t)^s}$ for $z\ne0$ and $K_t(0)=0$. It is odd, $|K_t|\le t^{-s}$, and
$K_t(z)=\min(1,(|z|/t)^s)K(z)$. Put
$$D_t(P)=\frac{\mu(P)}{\max(\ell(P),t)^s},\qquad F_G(x)=\int_GK_t(x-y)\,d\mu(y)\ (G\subset E\text{ Borel}),\qquad F=F_E .$$
$D_t(P)=D(P)$ if $\ell(P)\ge t$, and $D_t(P)\le D(P)$ always. All functions $F_G$ are bounded by $t^{-s}\mu(E)$.

**Lemma 3 (averaging).** $\|F\|_{L^2(\mu)}\le M_*:=\sup_{u>0}\|R_{\mu,u}1\|_{L^2(\mu)}$.

*Proof.* For $z\ne0$, $\min(1,(|z|/t)^s)=\int_0^t1_{\{|z|>u\}}\,w(u)\,du$ with $w(u)=su^{s-1}t^{-s}$, and $\int_0^tw=1$. By Fubini
($\int_0^t|K(z)|1_{\{|z|>u\}}w(u)du\le t^{-s}$ and $\mu$ is finite) $F(x)=\int_0^tR_{\mu,u}1(x)\,w(u)\,du$. Apply Minkowski's integral inequality. ∎

**Lemma 4 (oscillation).** There is $C_4=C_4(d,s,A,c_1)$ such that for $P\in\mathcal D$ and $x,x'\in P$
$$|F_{E\setminus P}(x)-F_{E\setminus P}(x')|\le C_4\,n_0^{-\kappa/d}\sum_{k\ge1}2^{-k}D_t(P^{(k)}),\tag{2.1}$$
the sum being over the ancestors of $P$. More precisely, the part of the left side coming from $y\in P^{(k)}\setminus P^{(k-1)}$ is at most
$C_42^{-k}n_0^{-\kappa/d}D_t(P^{(k)})$ (with $P^{(0)}=P$).

*Proof.* $E\setminus P$ is the disjoint union of the sets $P^{(k)}\setminus P^{(k-1)}$. Fix $k$ and write $Q=P^{(k)}$, $Q_1=P^{(k-1)}$ (a child of $Q$),
$\ell=\ell(Q)$, $\sigma=\sigma(Q)$. Let $y\in Q\setminus Q_1$. Then $|x-y|\ge\sigma\ge2\ell(Q_1)\ge2|x-x'|$, so the segment from $x-y$ to $x'-y$ stays in
$\{|z|\ge\frac12|x-y|\}$. Off the origin $K_t$ is continuous and piecewise smooth, with $|\nabla K_t(z)|=t^{-s}|z|^{-1}$ for $|z|<t$ (when $d\geq 2$; it is $0$ when $d=1$) and
$|\nabla K_t(z)|\le\max(1,s)|z|^{-s-1}$ for $|z|>t$. So $|\nabla K_t(z)|\le C|z|^{-1}\max(|z|,t)^{-s}$ and
$$|K_t(x-y)-K_t(x'-y)|\le C\,|x-x'|\;|x-y|^{-1}\max(|x-y|,t)^{-s}.$$
Split $Q\setminus Q_1$ into the annuli $A_j=\{2^{-j-1}\ell<|x-y|\le2^{-j}\ell\}$, $j\ge0$. Only those with $2^{-j}\ell\ge\sigma$ occur. On $A_j$ the last two
factors are at most $2^{(j+1)(1+s)}\ell^{-1}\max(\ell,t)^{-s}$, because $\max(2^{-j-1}\ell,t)\ge2^{-j-1}\max(\ell,t)$. By (1.1), with $x\in Q$ and radius
$2^{-j}\ell\ge\sigma(Q)$, $\mu(Q\cap A_j)\le M\mu(Q)2^{-jd}$. Hence
$$\int_{Q\setminus Q_1}|x-y|^{-1}\max(|x-y|,t)^{-s}d\mu(y)\le\frac{C}{\ell}D_t(Q)\sum_{0\le j\le\log_2(\ell/\sigma)}2^{j(1+s-d)}
\le\frac C\ell D_t(Q)\Bigl(\frac\ell\sigma\Bigr)^{1-\kappa},$$
since $1+s-d\le1-2\kappa\le1-\kappa$ and $1-\kappa\ge\frac12$ (so the geometric sum with ratio $2^{1-\kappa}\ge\sqrt2$ is at most $4(\ell/\sigma)^{1-\kappa}$).
Finally $|x-x'|\le\ell(P)\le2^{-(k-1)}\ell(Q_1)\le2^{-k}\sigma$ by (0.1). So the part coming from $Q\setminus Q_1$ is at most
$C2^{-k}D_t(Q)(\sigma/\ell)^{\kappa}$, and $\sigma/\ell=c_1n(Q)^{-1/d}\le n_0^{-1/d}$. ∎

**Lemma 5 (virial identity).** Let $n_0\ge2^{d+1}A$, $P\in\mathcal D$, $x_P\in\mathbb R^d$. Then
$$\int_PF_P(x)\cdot(x-x_P)\,d\mu(x)=\frac12\iint_{P\times P}\frac{|x-y|}{\max(|x-y|,t)^s}\,d\mu(x)d\mu(y)\ \ge\ \frac a4\,\ell(P)\,D_t(P)\,\mu(P).$$

*Proof.* The left side is $\iint_{P\times P}K_t(x-y)\cdot(x-x_P)\,d\mu d\mu$ (bounded kernel, finite measure). Exchange $x$ and $y$, use that $K_t$ is odd, and average
the two expressions: we get $\frac12\iint K_t(x-y)\cdot(x-y)$, and $K_t(z)\cdot z=|z|\max(|z|,t)^{-s}\ge0$. On the set of pairs in Lemma 1(c) this is at least
$a\ell(P)\max(\ell(P),t)^{-s}$. ∎

**Lemma 6 (Bessel system).** For $P\in\mathcal D$ with $\mu(P)>0$ let $x_P=\mu(P)^{-1}\int_Px\,d\mu$ and $\psi_P(x)=\ell(P)^{-1}(x-x_P)1_P(x)$. Then
$|\psi_P|\le1$, $\int\psi_Pd\mu=0$, and for every $f\in L^2(\mu;\mathbb R^d)$
$$\sum_P\mu(P)^{-1}\Bigl|\int f\cdot\psi_P\,d\mu\Bigr|^2\le3\|f\|^2_{L^2(\mu)} .$$

*Proof.* $x_P$ is in the convex hull of $P$, so $|x-x_P|\le\ell(P)$ on $P$. If $P''\in\mathcal D_k(P')$, $k\ge1$, and $x_0\in P''$, then
$|\int\psi_{P'}\cdot\psi_{P''}d\mu|=|\int_{P''}(\psi_{P'}(x)-\psi_{P'}(x_0))\cdot\psi_{P''}(x)d\mu|\le\frac{\ell(P'')}{\ell(P')}\mu(P'')\le2^{-k}\mu(P'')$. For disjoint cells the
integral is $0$. So for finitely many real $a_P$
$$\Bigl\|\sum_Pa_P\mu(P)^{-1/2}\psi_P\Bigr\|^2\le\sum_Pa_P^2+2\sum_{k\ge1}2^{-k}\sum_{P'}\sum_{P''\in\mathcal D_k(P')}|a_{P'}a_{P''}|\Bigl(\frac{\mu(P'')}{\mu(P')}\Bigr)^{1/2}\le3\sum_Pa_P^2,$$
because by Cauchy–Schwarz the inner double sum is at most
$\bigl(\sum_{P'}a_{P'}^2\sum_{P''\in\mathcal D_k(P')}\mu(P'')/\mu(P')\bigr)^{1/2}\bigl(\sum_{P''}a_{P''}^2\bigr)^{1/2}\le\sum_Pa_P^2$. The claim follows by duality: put
$a_P=\mu(P)^{-1/2}\int f\cdot\psi_Pd\mu$ on a finite set of cells; then $\sum a_P^2=\int f\cdot\sum a_P\mu(P)^{-1/2}\psi_P\,d\mu\le\|f\|(3\sum a_P^2)^{1/2}$. ∎

## 3. The main estimate; proof of P2

**Theorem A.** For $d\ge1$, $0<s<d$, $A\ge1$, $0<c_1\le1$ there are $n_0$ and $C$ depending only on $d,s,A,c_1$ such that for every compact $E$ with an
$(n_0,c_1)$-branching structure and every finite non-atomic $A$-balanced measure $\mu$ on $E$
$$\sum_{P\in\mathcal D}D(P)^2\mu(P)\le C\sup_{u>0}\|R_{\mu,u}1\|^2_{L^2(\mu)} .$$
No growth or boundedness assumption is made (the right side may be infinite).

*Proof.* Let $n_0\ge2^{d+1}A$ satisfy $C_4n_0^{-\kappa/d}\le a/8$; this is possible because $C_4$ and $a$ do not depend on $n_0$. Fix $t>0$ and let $\mu(P)>0$. On $P$ we have
$F=F_P+F_{E\setminus P}$. By Lemma 5, by $\int\psi_Pd\mu=0$, $|\psi_P|\le1$, and by Lemma 4,
$$\frac a4D_t(P)\mu(P)\le\int F_P\cdot\psi_P\,d\mu=\int F\cdot\psi_Pd\mu-\int_P\bigl(F_{E\setminus P}(x)-F_{E\setminus P}(x_0)\bigr)\cdot\psi_P(x)\,d\mu(x)$$
$$\le\Bigl|\int F\cdot\psi_Pd\mu\Bigr|+C_4n_0^{-\kappa/d}\mu(P)\sum_{k\ge1}2^{-k}D_t(P^{(k)})\qquad(x_0\in P).$$
Divide by $\mu(P)^{1/2}$ and take the $\ell^2$-norm over the finite set $\mathcal D^{(m)}$ of cells $P \in \mathcal{D}$ of generation $\le m$ with $\mu(P)>0$. With
$S_m=\bigl(\sum_{P\in\mathcal D^{(m)}}D_t(P)^2\mu(P)\bigr)^{1/2}<\infty$, Lemma 6 and the triangle inequality in $\ell^2$ give
$$\frac a4S_m\le\sqrt3\,\|F\|+C_4n_0^{-\kappa/d}\sum_{k\ge1}2^{-k}\Bigl(\sum_{P\in\mathcal D^{(m)}}D_t(P^{(k)})^2\mu(P)\Bigr)^{1/2}\le\sqrt3\,\|F\|+C_4n_0^{-\kappa/d}S_m ,$$
because for fixed $k$ the cells $P$ with $P^{(k)}=Q$ are disjoint subsets of $Q$, and $Q\in\mathcal D^{(m)}$. Absorb the last term: $S_m\le\frac{8\sqrt3}a\|F\|\le\frac{8\sqrt3}aM_*$
by Lemma 3. Let $m\to\infty$: $\sum_{\ell(P)\ge t}D(P)^2\mu(P)\le\sum_PD_t(P)^2\mu(P)\le192a^{-2}M_*^2$. Let $t\to0$. ∎

**P2** is contained in Theorem A; neither $\Lambda<\infty$ nor the term $\Lambda^2\mu(E)$ is needed. (If $\Lambda<\infty$ is assumed, a direct comparison of $R_{\mu,t}1$ with
$\int_{E\setminus P}K(x-y)d\mu(y)$, $P\ni x$ the maximal cell of diameter $\le t$, gives an error $\le C\Lambda$ and the statement as worded in the brief. The average over
truncations in Lemma 3 avoids this error.)

**Remark 3.1 (many children, or separated scales).** Replace (B2) by $\operatorname{diam}P_i\le\alpha\,\sigma(P)$ with $0<\alpha\le\frac12$, and assume in addition to (B3) that
$\mu(P_i)\le(1-\eta)\mu(P)$ for some $\eta\in(0,\frac12]$ (automatic if $n_0\ge2A$). Then the conclusion of Theorem A holds as soon as
$\alpha n_0^{-\kappa/d}\le\varepsilon_0(d,s,A,c_1,\eta)$. Indeed the last step of Lemma 4 gains the factor $2\alpha$. In Lemma 1(c), cells with $n(P)<2^{d+1}A$ are treated directly: pairs in
different children have measure $\ge\mu(P)^2-\max_i\mu(P_i)\mu(P)\ge\eta\mu(P)^2$ and mutual distance $\ge\sigma(P)\ge c_1(2^{d+1}A)^{-1/d}\ell(P)$. So $n_0=2$ is allowed if the
scales are strongly separated. This covers the lower bound of Eiderman–Volberg quoted in §9: with their parameters $T,\alpha$, the sets $Q_{p,i}\cap E$ are cells that satisfy (B1) with $c_1=1/(2T\sqrt d)$
and the modified (B2) with $4T\sqrt d\,\alpha$ in place of $\alpha$ (cells of the last generation of a finite stage have no children; for them only the bound of Lemma 1(c) is needed).

## 4. Proof of P1

**First inequality.** Let $P\in\mathcal D$. $P$ and its descendants form an $(n_0,c_1)$-branching structure of the set $P$, and $\mu|_P$ is finite, non-atomic and $A$-balanced on
it. Also $\|R_{\mu|_P,u}1\|_{L^2(\mu|_P)}\le\|R_{\mu,u}1_P\|_{L^2(\mu)}\le\|R_\mu\|\mu(P)^{1/2}$. Theorem A for $\mu|_P$ gives
$$\sum_{P'\subset P}D(P')^2\mu(P')\le N\mu(P),\qquad N:=C\|R_\mu\|^2 .\tag{4.1}$$
In particular $D(P)^2\le N$ if $\mu(P)>0$. (For a cell of zero diameter both sides of every inequality in P1 are $0$.)

**Theorem B (Wolff energy).** Let $E$ have an $(n_0,c_1)$-branching structure ($n_0\ge2$ arbitrary), let $\mu$ be finite, non-atomic and $A$-balanced on $E$, and assume (4.1) for all
$P\in\mathcal D$ with some $N<\infty$. Then for every $f\ge0$ in $L^2(\mu)$
$$\int_E\int_0^\infty\Bigl(\frac1{r^s}\int_{B(x,r)}f\,d\mu\Bigr)^2\frac{dr}r\,d\mu(x)\le C N\|f\|^2_{L^2(\mu)} .\tag{4.2}$$
Consequently $W(\mu,G)\le CN\mu(G)$ for **every Borel set** $G$.

*Proof.* The consequence is (4.2) for $f=1_G$, since $W(\mu,G)=\int_G\int_0^\infty(r^{-s}\int_{B(x,r)}1_Gd\mu)^2\frac{dr}rd\mu(x)$. For $\mu(P)>0$ let $\langle f\rangle_P$ be the mean of $f$ over
$P$; let $g_P=\langle f\rangle_{P_i}$ on each child $P_i$ of $P$ with $\mu(P_i)>0$, and $\Delta_Pf=g_P-\langle f\rangle_P1_P$. Let $x$ have an infinite chain with
$\mu(P_k(x))>0$ for all $k$ ($\mu$-a.e. $x$), and use the notation of Lemma 2.

*(0)* For $r\ge\ell_0$, $\int_{B(x,r)}f\le\mu(E)\langle f\rangle_E$; the contribution to the inner integral is at most $\frac1{2s}D(P_0)^2\langle f\rangle_{P_0}^2$.
*(1)* For $\ell_{k+1}\le r<\sigma_k$, $B(x,r)\cap E\subset P_{k+1}$ (Lemma 1(a)); the contribution is at most $\frac1{2s}D(P_{k+1})^2\langle f\rangle_{P_{k+1}}^2$.
*(2)* Let $\sigma_k\le r<\ell_k$ and $P=P_k$. Then $B(x,r)\cap E\subset P$. A child $P_i$ that meets $B(x,r)$ has $\ell(P_i)\le\sigma_k/2\le r/2$, so it lies in $B(x,2r)$. Hence
$\int_{B(x,r)}fd\mu\le\int_{P\cap B(x,2r)}g_Pd\mu\le\langle f\rangle_P\,\mu(P\cap B(x,2r))+\int_{P\cap B(x,2r)}|\Delta_Pf|d\mu$.

By (1.1), $\mu(P\cap B(y,2r))\le m_r:=M\mu(P)(2r/\ell(P))^d$ for all $y\in P$, $r\ge\sigma(P)$. By Cauchy–Schwarz and Fubini,
$\int_P(\int_{P\cap B(x,2r)}|\Delta_Pf|d\mu)^2d\mu(x)\le m_r\int_P\int_{P\cap B(x,2r)}|\Delta_Pf(y)|^2d\mu(y)d\mu(x)\le m_r^2\|\Delta_Pf\|^2$. Since $s<d$,
$\int_0^{\ell(P)}r^{-2s-1}m_r^2dr=C\mu(P)^2\ell(P)^{-2s}=CD(P)^2$. So the contribution of the ranges (2) with $P_k(x)=P$, integrated over $x\in P$, is at most
$CD(P)^2\bigl(\langle f\rangle_P^2\mu(P)+\|\Delta_Pf\|^2\bigr)$. Summing over all cells, the left side of (4.2) is at most
$$C\sum_PD(P)^2\mu(P)\langle f\rangle_P^2+C\sup_PD(P)^2\sum_P\|\Delta_Pf\|^2 .$$
The $\Delta_Pf$ are orthogonal martingale differences, so the second term is at most $CN\|f\|^2$. The first is at most $4CN\|f\|^2$ by the Carleson embedding theorem. Proof of the
latter: let $f^*(x)=\sup_{P\ni x}\langle f\rangle_P$. For $\lambda>0$ the cells with $\langle f\rangle_P>\lambda$ are contained in the disjoint maximal ones $R_j$, whose union is $\{f^*>\lambda\}$ up to a null set, and
(4.1) gives $\sum_{\langle f\rangle_P>\lambda}D(P)^2\mu(P)\le N\sum_j\mu(R_j)=N\mu\{f^*>\lambda\}$. Multiply by $2\lambda$, integrate in $\lambda$, and use Doob's inequality
$\|f^*\|_{L^2(\mu)}\le2\|f\|_{L^2(\mu)}$. ∎

For $f=1$ we have $\Delta_Pf=0$ and the estimates (0)–(2) are pointwise:
$$\int_0^\infty\Bigl(\frac{\mu(B(x,r))}{r^s}\Bigr)^2\frac{dr}r\le C\sum_{k\ge0}D(P_k(x))^2\qquad\text{for }\mu\text{-a.e. }x .\tag{4.3}$$

**Conclusion.** (4.1) is the first inequality of P1. Theorem B with $G=P$ and $G=Q$ gives $W(\mu,P)\le C\|R_\mu\|^2\mu(P)$ and
$$W(\mu,Q)\le C\|R_\mu\|^2\mu(Q)\le C\|R_\mu\|^2\mu(3Q)\qquad\text{for every cube }Q .$$
So P1 holds, and for this class the conclusion of the Mateu–Prat–Verdera conjecture holds in its original form, with $\mu(Q)$ on the right.

## 5. Proof of P3

Let $\mu$ be as in P1. Then $\int_E\int_0^\infty(\mu(B(x,r))r^{-s})^2\frac{dr}rd\mu(x)=W(\mu,E)\le C\|R_\mu\|^2\mu(E)<\infty$, so the inner integral is finite for $\mu$-a.e. $x$. At such a point
$2^{-2s}\log2\,(\mu(B(x,r))r^{-s})^2\le\int_r^{2r}(\mu(B(x,u))u^{-s})^2\frac{du}u\to0$ as $r\to0$, that is $\mu(B(x,r))=o(r^s)$.

Let moreover $H^s(\operatorname{supp}\mu)<\infty$. For $\varepsilon>0$, $j\ge1$ let $G_{\varepsilon,j}=\{x\in\operatorname{supp}\mu:\mu(\bar B(x,r))\le\varepsilon r^s\text{ for }0<r<1/j\}$. Cover it by sets $U_i$ of
diameter $<1/j$ that meet it, with $\sum(\operatorname{diam}U_i)^s\le H^s(\operatorname{supp}\mu)+1$, and pick $x_i\in U_i\cap G_{\varepsilon,j}$. Since $U_i\subset\bar B(x_i,\operatorname{diam}U_i)$
(and points have measure $0$), $\mu^*(G_{\varepsilon,j})\le\varepsilon(H^s(\operatorname{supp}\mu)+1)$. The sets increase with $j$ and their union has full measure, so
$\mu(\mathbb R^d)\le\varepsilon(H^s(\operatorname{supp}\mu)+1)$ for every $\varepsilon>0$, and $\mu=0$.

The unboundedness statement is the contrapositive. Theorem A gives more: if $\mu\ne0$ is finite, non-atomic, $A$-balanced on $E$ and $H^s(\operatorname{supp}\mu)<\infty$, then
already $\sup_t\|R_{\mu,t}1\|_{L^2(\mu)}=\infty$. Otherwise $\sum_PD(P)^2\mu(P)<\infty$, so $\sum_kD(P_k(x))^2<\infty$ for $\mu$-a.e. $x$, and (4.3) and the argument above give $\mu=0$.

## 6. Examples for P3, and non-vacuity of P1

**Example 1 ($0<H^s(E)<\infty$, zero lower density at every point).** Let $c_1=\frac1{2\sqrt d}$, $A=1$, and let $n_0=n_0(d,s,1,c_1)$ be as in P1. Choose integers $m_k\to\infty$ with
$m_k^d\ge n_0$ and $m_k^{d/s-1}\ge4\sqrt d$. Let $L_0=1$, $L_k=m_k^{-d/s}L_{k-1}$. Start with $[0,1]^d$; in each cube of side $L_{k-1}$ with lowest vertex $z$ place the $m_k^d$ closed
cubes of side $L_k$ with lowest vertices $z+\frac{L_{k-1}-L_k}{m_k-1}j$, $j\in\{0,\dots,m_k-1\}^d$. Let $E$ be the resulting Cantor set and $\mu$ the measure that gives mass
$(m_1\cdots m_k)^{-d}=L_k^s$ to each of the cubes of generation $k$. The cells are the sets $E\cap\tilde Q$, $\tilde Q$ a cube of the construction.

- The vertices of every cube of the construction belong to $E$, so a cell of generation $k$ has diameter exactly $\sqrt dL_k$.
- (B1): two children of a cell of generation $k-1$ are separated, in some coordinate, by at least
  $\frac{L_{k-1}-m_kL_k}{m_k-1}\ge\frac{L_{k-1}}{m_k}(1-m_k^{1-d/s})\ge\frac{L_{k-1}}{2m_k}=c_1(m_k^d)^{-1/d}\sqrt dL_{k-1}$.
- (B2): $\sqrt dL_k\le\frac{c_1}2m_k^{-1}\sqrt dL_{k-1}$ is the condition $m_k^{d/s-1}\ge4\sqrt d$.
- (B3) holds with $A=1$, and $\mu$ is non-atomic. $D(P)=d^{-s/2}$ for every cell.
- $H^s(E)\le\liminf_k(m_1\cdots m_k)^d(\sqrt dL_k)^s=d^{s/2}$. By Lemma 2, $\mu(\bar B(x,r))\le Cr^s$ for $x\in E$, so $H^s(E)\ge\mu(E)/C>0$.
- For $x\in E$ and $r_k=\frac{L_{k-1}}{2m_k}$, Lemma 1(a) gives $B(x,r_k)\cap E\subset P_k(x)$, so
  $\mu(B(x,r_k))/r_k^s\le L_k^s(2m_k/L_{k-1})^s=2^sm_k^{s-d}\to0$.

So the lower $s$-density of $\mu$ is $0$ at every point of $E$, and $R_\mu$ is unbounded by P3. Since the cells of one generation are translates of each other, $\mu$ is a multiple of $H^s|_E$.
The theorem of Vihtilä does not apply to this set, for any non-integer $s$.

**Example 2 (P1 is not vacuous).** The same construction with $m_k=m$ fixed and large and $L_k=m^{-\beta}L_{k-1}$, $1<\beta<d/s$, gives a class member with $D(P_k)=Cm^{(\beta s-d)k}$. By the annulus
computation of Lemma 4 (with exponent $s<d$), $\int|K(x-y)|d\mu(y)\le C\sum_kD(P_k(x))\le C$, so $R_\mu$ is bounded by Schur's test and $\mu\ne0$.

## 7. Second proof (quasi-orthogonality) and a two-sided estimate

This is an independent check of Theorem A; it also shows that the sum in P2 is the right quantity. For $x\in P\in\mathcal D$ let $P_1(x)$ be the child containing $x$,
$T_P(x)=\int_{P\setminus P_1(x)}K_t(x-y)d\mu(y)$, and $T_P=0$ off $P$.

**Proposition C.** (i) $|T_P|\le CD_t(P)$. (ii) $\int T_Pd\mu=0$. (iii) If $P''\in\mathcal D_k(P')$, $k\ge1$, then
$|\int T_{P'}\cdot T_{P''}d\mu|\le C2^{-k}n_0^{-\kappa/d}D_t(P')D_t(P'')\mu(P'')$. (iv) If $n_0\ge2^{d+1}A$, then $\|T_P\|^2_{L^2(\mu)}\ge\frac{a^2}{16}D_t(P)^2\mu(P)$. Consequently, for every
finite $\mathcal F\subset\mathcal D$, $\|\sum_{\mathcal F}T_P\|^2\le C\sum_{\mathcal F}D_t(P)^2\mu(P)$ for all $n_0\ge2$, and $\|\sum_{\mathcal F}T_P\|^2\ge c\sum_{\mathcal F}D_t(P)^2\mu(P)$ if $n_0\ge n_0(d,s,A,c_1)$.

*Proof.* (i) With the annuli of Lemma 4 and (1.1), $|T_P(x)|\le\int_{P\setminus P_1(x)}\max(|x-y|,t)^{-s}d\mu(y)\le CD_t(P)\sum_{j\ge0}2^{j(s-d)}$. (ii) is oddness, the integral being absolutely
convergent. (iii) By (ii) the integral equals $\int_{P''}(T_{P'}(x)-T_{P'}(x_0))\cdot T_{P''}(x)d\mu(x)$, $x_0\in P''$. By the second part of Lemma 4 the first factor is
$\le C2^{-k}n_0^{-\kappa/d}D_t(P')$; use (i) for the second. (iv) As in Lemma 5,
$\int_PT_P\cdot(x-x_P)d\mu=\frac12\iint|x-y|\max(|x-y|,t)^{-s}d\mu d\mu$ over pairs in different children of $P$. Pairs with $|x-y|>a\ell(P)$ are of this kind, because
$\ell(P_i)\le\frac{c_1}2n_0^{-1/d}\ell(P)\le a\ell(P)$. So the integral is $\ge\frac a4\ell(P)D_t(P)\mu(P)$, while it is $\le\ell(P)\mu(P)^{1/2}\|T_P\|$ if $x_P\in P$. Finally, by (iii) and
$D_t(P')D_t(P'')\le\frac12(D_t(P')^2+D_t(P'')^2)$, the sum of all off-diagonal terms is at most
$2Cn_0^{-\kappa/d}\sum_{k\ge1}2^{-k}\sum_{\mathcal F}D_t(P)^2\mu(P)$. ∎

If $\mathcal F$ is the set of cells of generation $<m$, then $\sum_{\mathcal F}T_P(x)=\int_{E\setminus P_m(x)}K_t(x-y)d\mu(y)\to F(x)$ boundedly for $\mu$-a.e. $x$. So
$c\sum_PD_t(P)^2\mu(P)\le\|F\|^2\le C\sum_PD_t(P)^2\mu(P)$, which gives Theorem A again. Moreover
$|R_{\mu,t}1(x)-F(x)|\le t^{-s}\mu(\bar B(x,t))\le M\sup_kD(P_k(x))$ by Lemma 2. Hence, for $n_0$ large,
$$c\sum_PD(P)^2\mu(P)\le\sup_{t>0}\|R_{\mu,t}1\|^2_{L^2(\mu)}\le C\sum_PD(P)^2\mu(P) .$$

**Characterization (context only; (c)⇒(a) is imported).** For the class of P1 the following are equivalent: (a) $\|R_\mu\|<\infty$; (b) (4.1) holds for all cells with some $N<\infty$;
(c) $W(\mu,Q)\le N'\mu(Q)$ for all cubes with some $N'<\infty$. (a)⇒(b)⇒(c) is proved above. (c)⇒(a) is the known sufficiency of the Wolff condition, for $0<s<d$ and every $s$-dimensional
Calderón–Zygmund operator: Jaye–Nazarov, *Reflectionless measures II*, first theorem of Appendix A (arXiv:1507.08329); its hypothesis is $\int_Q\int_0^\infty(\mu(Q\cap B(x,r))r^{-s})^2\frac{dr}r\,d\mu(x)\le C_0\mu(Q)$ for every cube $Q$, which is (c). So in this class the conclusions asked for in N041 and N045 hold, and the question of N056 has
a positive answer, because the class of homogeneous kernels contains the Riesz kernel.

## 8. Checks of the statement

- **Scaling.** $\mu\to\lambda\mu$ multiplies both sides of the inequalities of P1 by $\lambda^3$; a dilation by $\lambda$ multiplies both by $\lambda^{-2s}$.
- **Not trivially true or false.** Example 2 has $R_\mu$ bounded and $\mu\ne0$; Example 1 has $D(P)$ constant and $R_\mu$ unbounded.
- **Integer $s$.** The natural enemies are $s$-planes. They are excluded: $n$ points with mutual distances $\ge c_1n^{-1/d}\ell$ in an $s$-dimensional ball of radius $\ell$ satisfy
  $n\le(1+2n^{1/d}/c_1)^s$, so $n\le C(d,s,c_1)$ because $s<d$. For $n_0$ large in terms of $c_1$ no cell lies in an $s$-plane. This is why integers are allowed.
- **Large $c_1$.** For $d\ge2$ and $c_1$ close to $1$ there may be no $(n_0,c_1)$-branching structure at all for large $n_0$ (packing density $<1$). Then P1 is vacuous. For
  $c_1\le\frac1{2\sqrt d}$ the class is non-empty for every $n_0$ (§6).
- **$d=1$, unbounded $n(P)$, cells of measure zero, cells of zero diameter** are covered by the proof as written.
- **Where the hypotheses enter.** (B1), (B3): inside $P$, at scales between $\sigma(P)$ and $\ell(P)$, $\mu$ has $d$-dimensional growth (1.1). $s<d$: the sums over annuli and the gain
  $n_0^{-\kappa/d}$. $n_0$ large: used only to absorb the influence of the ancestors. The virial lower bound uses no property of $s$.
- **What is not covered.** Cells with a bounded number of children and comparable scales (e.g. the corner Cantor sets with $2^d$ children). There the tail
  $\sum_k2^{-k}D(P^{(k)})$ is comparable with $D(P)$ and cannot be absorbed; this is the hard case treated by Tolsa for homogeneous sets.

**Numerical check (evidence only, not used in any proof).** `code_blind_A/check_blind_A.py`, output in `code_blind_A/results_blind_A.txt`. 120 finite random structures with 2–4 generations
(up to 19683 points), $(d,s)\in\{(1,0.5),(2,1),(3,1),(3,1.5),(3,2),(3,2.5),(4,1.5),(4,2.5)\}$, $8\le n\le125$. Four kinds of positions (grid, random, crowded in a corner, near the boundary), equal or unequal masses (balance constant $A\le6.3$),
child sizes equal or spread over two decades. (B1) holds with $c_1$ between 0.25 and 0.89, and (B2) is asserted in the code. The virial identity and $\int_PT_Pd\mu=0$ hold to $10^{-14}$. The ratio
$\|F\|^2/\sum_PD(P)^2\mu(P)$ was never below 0.67 (never below 1.16 in the 64 runs with non-integer $s\in(1,d-1)$), and the sum of the absolute values of the off-diagonal terms $\int T_{P'}\cdot T_{P''}d\mu$ was at most
6.5% of $\sum_PD(P)^2\mu(P)$.

## 9. P4: the literature

Versions read are indicated; numbering is that of the version read.

| Source | Range of $s$ | Class | Relation to P1–P3 |
|---|---|---|---|
| Mateu–Tolsa, Proc. LMS 89 (2004), Thm 1.1 (author's PDF) | all $0<s<d$ | corner Cantor sets $E(\lambda)$, $2^d$ children, $2^{-d/s}\le\lambda_n\le\lambda_0<\frac12$, natural measure | $\Vert R\mu\Vert^2\approx\sum\theta_n^2$ on finite stages. "Riesz transforms truncated at different scales behave in a quasiorthogonal way" |
| Tolsa, J. Geom. Anal. 21 (2011), Thms 1.1, 3.1 (arXiv:1001.2986v2) | all $0<s<d$ | the same sets, only $0<\lambda_n\le\tau_0<\frac12$ | $\Vert R\mu\Vert^2\approx\sum\theta_n^2$, $\gamma_s\approx\dot C_{\frac23(d-s),\frac32}$ |
| Eiderman–Volberg, Indiana 60 (2011), Thms 2.2, 2.3 (arXiv:1012.0941v1) | all $0<s<d$ | "regularized" corner-type sets, natural measure | the same two-sided estimate. The proof (Lemmas 4.1, 4.2) is the scheme of §7, with a separation parameter $\alpha$ in place of $n_0^{-1}$ and with a lower bound that uses the symmetry of the set |
| Eiderman–Nazarov–Volberg, Proc. LMS 101 (2010), Thm 4.6 and §8 (arXiv:0801.1855) | all $0<s<d$ | every $\mu$: $\Vert R_\mu\Vert^2\le C\sup_x\int_0^\infty(\mu(B(x,r))r^{-s})^2\frac{dr}r$; in §8 a lower bound for suitably shifted copies of a homogeneous Cantor set | the opposite direction; special sets |
| Mateu–Prat–Verdera (2005), as quoted in the papers below | $0<s<1$ | all measures | contains P1 for $s<1$ |
| Jaye–Nazarov–Reguera–Tolsa, Mem. AMS 1293 (2020), Thm 1.1 (arXiv:1602.02821) | $d-1<s<d$ | all locally finite non-atomic measures | contains P1 for these $s$ |
| Reguera–Tolsa, Trans. AMS 368 (2016), Thm 1.1 (arXiv:1402.3104) | $d-1<s<d$ | general Cantor sets, children of comparable size, all measures with bounded density | "we have to restrict ourselves to $d-1<s<d$ due to the use of a maximum principle" |
| Eiderman–Nazarov–Volberg, J. Anal. Math. 122 (2014) (arXiv:1109.2260); Jaye–Nazarov–Volberg (2013), Thm 1.1 (arXiv:1204.2135) | $d-1<s<d$ | all measures (qualitative; weak type bound for an exponential potential) | contains the qualitative part of P3 for these $s$ |
| Vihtilä (1996), as quoted in the papers above | $s\notin\mathbb Z$ | positive lower density | complements P3 |
| Jaye–Nazarov (arXiv:1604.02014), Jaye–Nazarov–Tolsa (arXiv:1612.04754) | $s\notin\mathbb Z$ | all measures, but boundedness of a whole class of operators is assumed | different hypothesis |
| Dąbrowski–Tolsa (arXiv:2106.00303) | $s=d-1$ | codimension one | outside $(1,d-1)$ |

**The claim as worded is too broad.** The Cantor sets of Tolsa and of Eiderman–Volberg include sets with $0<H^s(E)<\infty$ and zero lower $s$-density, for every $0<s<d$. Example: fix $\tau_0\in(2^{-d/s},\frac12)$ and
$q=2^{-d}\tau_0^{-s}<1$, and take $\lambda_n=\tau_0$ except at a sparse sequence $n=n_k$, $n_{k+1}-n_k\to\infty$, where $\lambda_{n_k}$ is chosen so that $\theta_{n_k}=1$; between two such indices
$\theta_{n_k+i}=q^i$, and the exceptional $\lambda_{n_k}$ are $\le2^{-d/s}<\tau_0$. Then $\sup_n\theta_n<\infty$ and $\theta_{n_k}=1$ give $0<H^s(E)<\infty$. For $n=n_{k+1}-1$ and
$r=(1-2\tau_0)\ell_{n-1}$ a ball $B(x,r)$, $x\in E$, meets only one cube of generation $n$, so $\mu(B(x,r))/r^s\le C\theta_n\to0$. Here $\sum\theta_n^2=\infty$, so Tolsa's Theorem 3.1 gives
$\|R\mu_N\|_{L^2(\mu_N)}\to\infty$ on the finite stages $E_N$, for non-integer $s\in(1,d-1)$ as well. Jaye and Nazarov (*Reflectionless measures II*, §1) summarize: "The problem is understood for all
$s\in(0,d)$ if the measure is precisely the $s$-dimensional Hausdorff measure restricted to a Cantor-type set", citing these two papers. Jaye, Nazarov and Volberg (2013, §1) write that the conjecture "has been
proven for all $s$" for "Cantor sets with certain additional geometric properties", with the same citations.

**Corrected statement.** For $1<s<d-1$ I found no published statement that contains P1–P3 for general branching structures (arbitrary positions, children of different sizes, arbitrary balanced measures).
What supports this:
- Tolsa (2011), §6, item 2, asks whether the comparability holds if the dilation factors depend on the cube, and explains that the homogeneity of $E_N$ "is essential" in the proof.
- Reguera–Tolsa answer this only for $d-1<s<d$. Jaye–Nazarov–Reguera–Tolsa (2020), §1, state that for $s>1$ earlier results "concerned only particular types of Cantor measures" and that $(1,d-1)\setminus\mathbb Z$ is open.
- I went through the titles of the papers citing Tolsa (2011), Eiderman–Volberg (2011), Jaye–Nazarov–Reguera–Tolsa (2020) (OpenAlex) and Reguera–Tolsa (2016) (OpenCitations, which may be incomplete). None is about this class for
  $1<s<d-1$.
- arXiv title and abstract searches ("s-Riesz transform", Riesz transform with non-integer / Cantor / totally disconnected / reflectionless, "Wolff energy") and web searches gave nothing further. A 2026 preprint on rigidity of
  reflectionless measures (arXiv:2609.32179) is about integer dimensions and measures that are flat at infinity.
- "Corner quasiconformal Cantor sets": I did not find a paper under this name. The quasiconformal papers I checked (arXiv:0907.4188, 0907.4933, 1002.1038) are planar, and $(1,d-1)$ is empty for $d=2$.

**Integer $s$.** P4 speaks of non-integer $s$ only, but P1 also covers integers. For integers $2\le s\le d-2$ I found nothing in print beyond the special sets above. For $s=1$ and $s=d-1$ there are strong theorems for general
measures ($\beta$-numbers and curvature, respectively Dąbrowski–Tolsa); I did not check whether they imply P1. A footnote in Jaye–Nazarov–Tolsa (arXiv:1612.04754, §1) says that the Wolff criterion is sharp for integer $s$ "if one
knows in advance that $\mu$ is supported on a Cantor type set"; it gives no hypotheses and refers to Mattila (1996), which I did not read.

**Credit for the ingredients.** Neither tool of §§2–3 is new. Testing against $(x-x_0)1_B$ is in the proof of Lemma 3.5 of Jaye–Nazarov–Reguera–Tolsa (used there to get the growth condition).
Mean-zero Lipschitz functions adapted to cubes as a Riesz system, and the principle "large oscillation coefficients imply finite Wolff energy", are in Jaye–Nazarov's papers and in §5 (Lemma 5.1) of the same memoir. The quasi-orthogonality of §7 is
in Mateu–Tolsa and Eiderman–Volberg. What seems to be new is that for large branching these tools give the full estimate for all positions and all balanced measures, with no restriction on $s$.
A write-up should say this.

## 10. Corrections and suggestions for the statements

1. $D(P)$ is not defined for cells of zero diameter. Say that sums run over cells of positive diameter (cells of zero diameter have $\mu$-measure $0$).
2. P1: replace $\mu(3Q)$ by $\mu(Q)$; the cube may be any Borel set (Theorem B).
3. P2: drop the hypothesis $\mu(B(x,r))\le\Lambda r^s$ and the term $\Lambda^2\mu(E)$ (Theorem A); the estimate is then two-sided (§7).
4. P3: the unboundedness holds in the stronger form $\sup_t\|R_{\mu,t}1\|_{L^2(\mu)}=\infty$; in the example the lower density is $0$ at every point of $E$.
5. P4: exclude the homogeneous corner-type Cantor sets with natural measure (Mateu–Tolsa, Tolsa, Eiderman–Volberg), and quote them as the closest results.
6. Optional: Remark 3.1 (few children but strongly separated scales).
