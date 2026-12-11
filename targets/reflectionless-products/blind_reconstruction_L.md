# Blind reconstruction L (twelfth pass, level 1) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 (statements only). Statements: `blind_statements_L.md`, R1–R6. Version of the paper used for black boxes:
`paper/reflectionless-products/main.tex`, version 9 (FINAL).

## Verdicts

| statement | verdict |
|---|---|
| R1 (one-sided Riemann inequality) | **PROVED** |
| R2(a) (existence, uniqueness up to translation) | **PROVED** (Theorem 15.12, which is marked (†), is not used; reproved in §2) |
| R2(b) (merging lemma) | **PROVED** (from R4 and R1 at $t=0$; the hypothesis on the gap on the other side is not needed) |
| R3(a) ($\psi$ strictly log-convex) | **PROVED** |
| R3(b) (monotone harmonic measure) | **PROVED** (4-point inequality + "touching" lemma + continuity in the weights) |
| R4 (merging never shrinks the other gaps) | **PROVED**, in a stronger form: the inequality is strict, and it also holds for the two gaps next to the merged particle |
| R5(a) (gap theorem, lattice weights) | **PROVED** |
| R5(b) (gap theorem, all weights) | **PROVED** |
| R6 (consequence for (NS)) | **PROVED** (from R5(b) and Theorem 16.12(a)) |

No corrections are needed. One strengthening: R4 holds with strict inequality and also for the gaps next to the merged particle
(§5, Theorem 5.1). The level stays 1 (statements only); I did not use any level-2 hint.

## Black boxes used (paper v9, exact numbers)

* **Lemma 3.6** (`lem:periodic`) (i)–(iii): $\Phi_1$ is 1-periodic and odd, vanishes on $\frac12\mathbb Z$; for $y\in(0,1)$,
  $\Phi_1(y)=\sum_{n\ge0}[(y+n)^{-\beta}-(1-y+n)^{-\beta}]$ (absolutely convergent); $\Phi_1$ is real-analytic on $\mathbb R\setminus\mathbb Z$ with
  $\Phi_1'(y)=-\beta\sum_{n\ge0}[(y+n)^{-1-\beta}+(1-y+n)^{-1-\beta}]<0$ on $(0,1)$; $\Phi_1>0$ on $(0,\frac12)$.
* **Corollary 3.7** (`cor:periodic`): a periodic discrete measure is $k$-reflectionless iff $E(q_0)=\dots=E(q_{n-1})$.
* **Lemma 15.1** (`lem:potential`): $\mathcal V$ is continuous, even, 1-periodic and bounded; $\mathcal V-f(|\cdot|)$ is $C^1$ on $(-1,1)$, where
  $f(r)=-r^{1-\beta}/(1-\beta)$; $\mathcal V$ is $C^1$ on $\mathbb R\setminus\mathbb Z$ with $\mathcal V'=-\Phi_1$; the bound (15.2)
  $|\Phi_1(z)|\le2|z|_{\mathbb Z}^{-\beta}+C_0$; $\mathcal V$ is strictly convex on $[0,1]$.
* **Theorem 16.12(a)** (`thm:LG`), used as a black box only in R6 (its proof uses Lemmas 16.5–16.8, Lemma 15.5, Proposition 15.6,
  Lemma 15.7 and Theorem ND).
* The statement (NS) of §17.1 (line "(NS) Let $\nu$ be $k$-reflectionless and satisfy (H1) ... Then $\nu(A'')=0$").

Not used: Theorem 15.12 (marked (†)), Lemma 16.10, Lemma 16.14, any remark, any numerical statement.

## Files read

`targets/ROLES.md`; `targets/reflectionless-products/blind_statements_L.md`; `paper/reflectionless-products/main.tex` (preamble,
§1.1–1.2, §1.10–1.13 (intro to Section 15/16 results and the verification paragraphs), §3, §15, §16, the statement (NS) in §17.1);
the first 120 lines of `constructor_K.md`; `blind_statements_K.md`. I did **not** open `constructor_L.md`, `code_L/`,
`audit_hostile_L.md`, `AUDIT.md`, `NOTE.md`, `STATE.md` or anything else about the twelfth pass. Own scratch code:
`code_blind_L/core.py`, `code_blind_L/tests.py`, output `code_blind_L/tests_out.txt` (evidence only, §9).

---

## 0. Notation and elementary facts

$\ell:=\log\psi$ on $(0,1)$. Indices are mod $n$ with $q_{r+n}=q_r+1$. For $q\in\bar\Omega_n=\{q_0\le q_1\le\dots\le q_{n-1}\le q_0+1\}$ put
$$E_n(q)=\tfrac12\sum_{\sigma,\tau=0}^{n-1}c_\sigma c_\tau\,\mathcal V(q_\sigma-q_\tau)=\tfrac12\mathcal V(0)\sum_\sigma c_\sigma^2+\sum_{0\le\sigma<\tau\le n-1}c_\sigma c_\tau\,\mathcal V(q_\tau-q_\sigma).$$

**(F1) $\psi$.** By Lemma 3.6(iii), $\psi=-\Phi_1'$ is given on $(0,1)$ by $\psi(z)=\beta\sum_{j\ge0}[(z+j)^{-1-\beta}+(1-z+j)^{-1-\beta}]$.
On $[\epsilon,1-\epsilon]$ the series of $k$-th derivatives are dominated by $C_k\sum_j(\epsilon+j)^{-1-\beta-k}$, so $\psi\in C^\infty(0,1)$ with
termwise derivatives; $\psi>0$ and $\psi(1-z)=\psi(z)$ (the two sums swap). Extended 1-periodically and evenly, $\psi(x)$ for
$x\notin\mathbb Z$ is its value at the representative of $|x|$ in $(0,1)$; then $\frac{d}{dx}\Phi_1(x)=-\psi(x)$ for all $x\notin\mathbb Z$ (by
oddness and periodicity of $\Phi_1$). $\Phi_1$ is strictly decreasing on $(0,1)$.

**(F2) $\kappa_\beta<\frac1e<\frac12$**, since $\log\kappa_\beta=\log(1-\beta)/\beta<-1$. Hence $2\kappa_\beta<1$, $\frac32\kappa_\beta<1$, $2\kappa_\beta^2<1$.

**(F3) The energy.** On $\bar\Omega_n$ each difference $q_\tau-q_\sigma$ ($\sigma<\tau$) lies in $[0,1]$ and depends linearly on $q$; $\mathcal V$ is
convex on $[0,1]$ (Lemma 15.1), so $E_n$ is convex and continuous on $\bar\Omega_n$ and invariant under $q\mapsto q+\lambda\mathbf 1$. On $\Omega_n$
all $q_\rho-q_\tau$ ($\rho\ne\tau$) lie in $(-1,1)\setminus\{0\}$, so (using $\mathcal V'=-\Phi_1$, $\mathcal V'$ odd, $\Phi_1(0)=0$)
$$\partial E_n/\partial q_\rho=c_\rho\sum_{\tau\ne\rho}c_\tau\mathcal V'(q_\rho-q_\tau)=-c_\rho E_q(q_\rho).$$
$E_n$ is $C^2$ on $\Omega_n$ with Hessian $H(q)=\sum_{\sigma<\tau}c_\sigma c_\tau\psi(q_\tau-q_\sigma)(e_\sigma-e_\tau)(e_\sigma-e_\tau)^{\mathsf T}$ (weighted
Laplacian of the complete graph, positive conductances): $v^{\mathsf T}Hv=\sum_{\sigma<\tau}c_\sigma c_\tau\psi(\cdot)(v_\sigma-v_\tau)^2$ vanishes only for
$v\in\mathbb R\mathbf 1$.

**(F4) Equilibria are minimizers.** $q\in\Omega_n$ is an equilibrium iff $\nabla E_n(q)=0$ (by (F3); recall the common value of $E_q$ at the
particles is $0$ automatically since $\sum_rc_rE_q(q_r)=\sum_{r,\sigma}c_rc_\sigma\Phi_1(q_r-q_\sigma)=0$). A critical point of a convex $C^1$
function on the open convex set $\Omega_n$ is a global minimizer on $\Omega_n$, hence on $\bar\Omega_n$ (density and continuity).

**Lemma M (splitting a coincidence lowers the energy).** Let $n\ge2$, $q\in\bar\Omega_n$, $\rho$ an index with
$B_0=\{\tau\ne\rho:q_\tau\equiv q_\rho\ (\mathrm{mod}\ 1)\}\ne\emptyset$, and let $q^\delta$ be $q$ with $q_\rho$ replaced by $q_\rho+s\delta$ ($s\in\{\pm1\}$
fixed). If $q^\delta\in\bar\Omega_n$ for small $\delta>0$, then $E_n(q^\delta)<E_n(q)$ for all small $\delta>0$.

*Proof.* By evenness, $E_n(q^\delta)-E_n(q)=\sum_{\tau\ne\rho}c_\rho c_\tau[\mathcal V(q_\rho-q_\tau+s\delta)-\mathcal V(q_\rho-q_\tau)]$. For $\tau\in B_0$ the bracket
is $\mathcal V(\delta)-\mathcal V(0)$ (periodicity, evenness) $=f(\delta)+[g(\delta)-g(0)]$ with $g=\mathcal V-f(|\cdot|)\in C^1(-1,1)$, i.e.
$=-\delta^{1-\beta}/(1-\beta)+O(\delta)$. For $\tau\notin B_0\cup\{\rho\}$, $|q_\rho-q_\tau|_{\mathbb Z}\ge\eta_0>0$; for $\delta<\eta_0/2$ the segment from
$q_\rho-q_\tau$ to $q_\rho-q_\tau+s\delta$ stays at $|\cdot|_{\mathbb Z}\ge\eta_0/2$, where $|\mathcal V'|=|\Phi_1|\le2(\eta_0/2)^{-\beta}+C_0$ by (15.2), so the
bracket is $O(\delta)$. Hence $E_n(q^\delta)-E_n(q)\le-c_\rho c(B_0)\delta^{1-\beta}/(1-\beta)+C\delta<0$ for small $\delta$. $\square$

---

## 1. R1 — PROVED

**Decomposition.** For $y\in(0,1)$ and $N\ge1$, regrouping the partial sums of Lemma 3.6(i),
$$\sum_{n=0}^{N}[(y+n)^{-\beta}-(1-y+n)^{-\beta}]=y^{-\beta}+\sum_{n=1}^N[(n+y)^{-\beta}-(n-y)^{-\beta}]-(N+1-y)^{-\beta},$$
so $\Phi_1(y)=y^{-\beta}+F(y)$ with $F(y)=\sum_{n\ge1}[(n+y)^{-\beta}-(n-y)^{-\beta}]$. On compact subsets of $(-1,1)$ the series for $F$ and
its termwise derivatives converge uniformly (terms $O(n^{-1-\beta})$), so $F$ is smooth on $(-1,1)$, $F(0)=0$,
$F'(y)=-\beta\sum_{n\ge1}[(n+y)^{-1-\beta}+(n-y)^{-1-\beta}]<0$ and $F''(y)=\beta(1+\beta)\sum_{n\ge1}[(n+y)^{-2-\beta}-(n-y)^{-2-\beta}]<0$ on
$(0,1)$. So $F$ is decreasing and concave on $[0,1)$ (and integrable near $1$, since the only singular term is $-(1-y)^{-\beta}$).

**The power part.** Fix $W\in(0,1]$ and put $A(t)=\frac1W\int_t^{t+W}z^{-\beta}dz$ for $t\ge0$, $u(t)=A(t)^{-1/\beta}$. $A$ is continuous and positive
on $[0,\infty)$ and $C^1$ on $(0,\infty)$ with $A'(t)=-\frac\beta W\int_t^{t+W}z^{-1-\beta}dz$, so
$$u'(t)=-\tfrac1\beta A^{-1/\beta-1}A'=A(t)^{-(1+\beta)/\beta}\cdot\tfrac1W\int_t^{t+W}z^{-1-\beta}dz\ \ge1,$$
by Jensen's inequality for the convex map $x\mapsto x^{(1+\beta)/\beta}$ applied to $z^{-\beta}$ under the uniform probability on $[t,t+W]$:
$A(t)^{(1+\beta)/\beta}\le\frac1W\int_t^{t+W}z^{-1-\beta}dz$. Also $u(0)=(W^{-\beta}/(1-\beta))^{-1/\beta}=\kappa_\beta W$. By the mean value theorem
$u(t)\ge t+\kappa_\beta W$, i.e.
$$\tfrac1W\int_t^{t+W}z^{-\beta}dz\le(t+\kappa_\beta W)^{-\beta}\qquad(t\ge0).$$

**The remainder.** For $0\le t\le1-W$, Jensen's inequality for the concave $F$ on $[t,t+W)$ gives $\frac1W\int_t^{t+W}F\le F(t+\frac W2)$.

**Conclusion.** For $0<\kappa\le\kappa_\beta$ we have $0<t+\kappa W\le t+\kappa_\beta W<t+\frac W2<1$ (F2), and both $z^{-\beta}$ and $F$ decrease, so
$$\Phi_1(t+\kappa W)=(t+\kappa W)^{-\beta}+F(t+\kappa W)\ge(t+\kappa_\beta W)^{-\beta}+F(t+\tfrac W2)\ge\tfrac1W\int_t^{t+W}\Phi_1(z)\,dz.\qquad\square$$
(At $t=0$, $\kappa=\kappa_\beta$ the power part is an equality; $\kappa_\beta$ is the largest constant for which the power part holds at $t=0$.)

---

## 2. R2(a) — PROVED

$n=1$: $E_q(q_0)=c_0\Phi_1(0)=0$ for every $q_0$, so every $q_0$ is an equilibrium. Let $n\ge2$.

*Existence.* $K=\bar\Omega_n\cap\{q_0=0\}$ is compact and nonempty, $E_n$ is continuous; let $q$ minimize $E_n$ on $K$. By translation
invariance $q$ minimizes $E_n$ on $\bar\Omega_n$. Suppose $q\notin\Omega_n$: some gap $\gamma_s=q_{s+1}-q_s$ vanishes ($q_n=q_0+1$). As
$\sum_s\gamma_s=1$, there is $b$ with $\gamma_{b-1}=0<\gamma_b$. Moving $q_b$ to $q_b+\delta$, $0<\delta<\gamma_b$, keeps the order (new gaps
$\gamma_{b-1}=\delta$, $\gamma_b-\delta$), and $q_{b-1}\equiv q_b$ (mod 1), so Lemma M gives a configuration in $\bar\Omega_n$ (translated back into
$K$ if $b=0$) of smaller energy, a contradiction. So $q\in\Omega_n$ is an interior minimizer, $\nabla E_n(q)=0$, and by (F4) $q$ is an
equilibrium.

*Uniqueness up to translation.* Let $q,q'$ be equilibria. By (F4) both minimize $E_n$ on $\Omega_n$. $h(s)=E_n((1-s)q+sq')$ is convex on
$[0,1]$ with $h(0)=h(1)=\min$, hence constant. Now $h(s)=\mathrm{const}+\sum_{\sigma<\tau}c_\sigma c_\tau\mathcal V(\Delta_{\sigma\tau}(s))$ with affine
$\Delta_{\sigma\tau}(s)\in(0,1)$; a positive combination of convex functions that is affine has all summands affine, and $\mathcal V$ is strictly convex
on $[0,1]$, so every $\Delta_{\sigma\tau}$ is constant: $q'_\tau-q'_\sigma=q_\tau-q_\sigma$ for all $\sigma<\tau$, i.e. $q'-q\in\mathbb R\mathbf1$. $\square$

**Lemma C (continuity in the weights; used in R5(b)).** Let $q^{(c)}$ be the equilibrium with $q_0=0$. Then $c\mapsto q^{(c)}$ is continuous on
$(0,\infty)^n$. *Proof.* $q^{(c)}$ minimizes $E_n^{(c)}$ on $K$ (F4). If $c^k\to c$, any limit point $\bar q\in K$ of $q^{(c^k)}$ satisfies, for all $p\in K$,
$E^{(c)}_n(\bar q)=\lim E^{(c^k)}_n(q^{(c^k)})\le\lim E^{(c^k)}_n(p)=E_n^{(c)}(p)$ (joint continuity in $(c,q)$). So $\bar q$ minimizes $E^{(c)}_n$ on $K$;
by the existence proof it is an equilibrium, and by uniqueness $\bar q=q^{(c)}$. $\square$

**Lemma S (scaling).** The equilibria for $c$ and for $\lambda c$, $\lambda>0$, coincide (the equations $E_q(q_r)=0$ are homogeneous in $c$).

---

## 3. R3(a) — PROVED

Write $\psi=\sum_if_i$ with $f_i(z)=\beta w_i^{-1-\beta}$, $w_i=z+j$ or $1-z+j$ ($j\ge0$), $w_i'=\pm1$. Then $f_i'=\mp\beta(1+\beta)w_i^{-2-\beta}$,
$f_i''=\beta(1+\beta)(2+\beta)w_i^{-3-\beta}$, and $f_if_i''-(f_i')^2=\beta^2(1+\beta)w_i^{-4-2\beta}>0$, i.e. $(f_i')^2/f_i<f_i''$. With termwise
differentiation (F1) and Cauchy–Schwarz,
$$(\psi')^2=\Big(\sum_i\sqrt{f_i}\,\frac{f_i'}{\sqrt{f_i}}\Big)^2\le\sum_if_i\cdot\sum_i\frac{(f_i')^2}{f_i}<\psi\,\psi''.$$
Hence $\ell''=(\psi\psi''-\psi'^2)/\psi^2>0$ on $(0,1)$: $\psi$ is strictly log-convex, and $\ell'$ is strictly increasing. Moreover
$\ell(1-z)=\ell(z)$, so $\ell'(1-z)=-\ell'(z)$. $\square$

---

## 4. R3(b) — PROVED

**Lemma Q (non-crossing beats crossing).** For $0<b<c<d<1$: $\ \psi(b)\,\psi(d-c)>\psi(c)\,\psi(d-b)$.

*Proof.* Let $m_d(z)=\ell(z)-\ell(d-z)$ on $(0,d)$. The claim is $m_d(b)>m_d(c)$. Now
$m_d'(z)=\ell'(z)+\ell'(d-z)=\ell'(d-z)-\ell'(1-z)<0$, because $\ell'(z)=-\ell'(1-z)$, $d-z<1-z$ and $\ell'$ is strictly increasing (R3(a)). $\square$

(Interpretation: for four points $a<b'<c'<d'$ on an arc of length $<1$, the product of $\psi$ over the non-crossing pairs
$(a,b'),(c',d')$ exceeds that over the crossing pairs $(a,c'),(b',d')$: put $b=b'-a$, $c=c'-a$, $d=d'-a$.)

**Setting.** Fix $n\ge3$, $q\in\Omega_n$, $c$, $r$. Put $N=n-1$, and for $j=0,\dots,N$ let node $j$ be particle $r+1+j$, with position
$x_j=q_{r+1+j}-q_{r+1}$, so $0=x_0<x_1<\dots<x_N=L:=1-\gamma_r<1$, weight $c'_j=c_{r+1+j}$, and $u_j=\eta_{r+1+j}$. Since
$q_{r+1+i}-q_{r+1+j}\equiv x_i-x_j$ (mod 1) and $\psi$ is even and 1-periodic, the equations are
$$\textstyle\sum_{i\ne j}c'_i\,\psi(x_j-x_i)\,(u_j-u_i)=0\quad(1\le j\le N-1),\qquad u_0=1,\ u_N=0,$$
with $\psi(x_j-x_i)=\psi(|x_j-x_i|)$, $|x_j-x_i|\in(0,L]$. The claim is $u_0>u_1>\dots>u_N$.

**Existence, uniqueness, strict maximum principle.** For the unknowns $(u_j)_{1\le j\le N-1}$ the matrix with diagonal
$D_j=\sum_{i\ne j}c'_i\psi(x_j-x_i)$ and off-diagonal entries $-c'_i\psi(x_j-x_i)$ is strictly diagonally dominant by rows (the boundary
columns $i=0,N$ are missing from the row sums), hence invertible: $u$ exists and is unique, and depends continuously on $c$ (Cramer). Each
interior $u_j$ is an average of all other values with positive weights, including $u_0=1$ and $u_N=0$; if $M=\max_{1\le j\le N-1}u_j$ were
$\ge1$, attained at $j$, then $M\le(1-\theta)\max(M,1)=(1-\theta)M<M$ with $\theta=c'_N\psi(x_j-x_N)/D_j>0$; so $M<1$, and likewise
$\min u_j>0$. Thus $0<u_j<1$ for $1\le j\le N-1$. (For $n=3$ this is already the claim.)

**Lemma T (touching).** If $u_0\ge u_1\ge\dots\ge u_N$, then $u_0>u_1>\dots>u_N$.

*Proof.* Suppose $u_{s-1}=u_s=:t$. Since $0<u_j<1$ in the interior, $2\le s\le N-1$, so $s-1,s$ are interior nodes, and $0\in\{j<s-1\}$,
$N\in\{j>s\}$. Let $f=u-t$: $f_j\ge0$ for $j\le s-1$, $f_j\le0$ for $j\ge s$, $f_0=1-t>0$. The equations at $s$ and $s-1$ read
$\sum_{j\notin\{s-1,s\}}c'_j\psi(x_s-x_j)f_j=0=\sum_{j\notin\{s-1,s\}}c'_j\psi(x_{s-1}-x_j)f_j$ (the terms $j=s-1,s$ vanish). Let
$\rho_j=\psi(x_s-x_j)/\psi(x_{s-1}-x_j)$. For $j'<s-1<s<j$, Lemma Q with $b=x_{s-1}-x_{j'}$, $c=x_s-x_{j'}$, $d=x_j-x_{j'}\le L<1$ gives
$\psi(x_{s-1}-x_{j'})\psi(x_j-x_s)>\psi(x_s-x_{j'})\psi(x_j-x_{s-1})$, i.e. $\rho_{j'}<\rho_j$. Choose $\lambda$ with
$\max_{j<s-1}\rho_j<\lambda<\min_{j>s}\rho_j$. Then
$$0=\sum_{j\notin\{s-1,s\}}c'_j\psi(x_{s-1}-x_j)(\rho_j-\lambda)f_j,$$
where every term is $\le0$ (for $j<s-1$: $\rho_j-\lambda<0$ and $f_j\ge0$; for $j>s$: $\rho_j-\lambda>0$ and $f_j\le0$) and the term $j=0$
is $<0$ (as $f_0>0$). Contradiction. $\square$

**Continuity method.** Fix the positions $x$ and the boundary weights $c'_0,c'_N$; for $\epsilon>0$ let $c^\epsilon$ have interior weights
$\epsilon$. Dividing the interior equations by $\epsilon$:
$c'_0\psi(x_j)(u_j-1)+c'_N\psi(L-x_j)u_j+\epsilon\sum_{i\ \mathrm{interior}}\psi(x_j-x_i)(u_j-u_i)=0$ (note $\psi(x_j-x_N)=\psi(L-x_j)$).
Since $0<u<1$, as $\epsilon\to0$
$$u_j\to u^0_j=\frac{c'_0\psi(x_j)}{c'_0\psi(x_j)+c'_N\psi(L-x_j)}=\Big(1+\tfrac{c'_N}{c'_0}e^{-m_L(x_j)}\Big)^{-1},$$
which is strictly decreasing in $x_j\in(0,L)$ because $m_L$ is strictly decreasing (proof of Lemma Q with $d=L$). Hence for small
$\epsilon$, $u(c^\epsilon)$ is strictly decreasing. Let $c(\theta)=(1-\theta)c^\epsilon+\theta c'$, $\theta\in[0,1]$ (positive weights), and
$\Theta=\{\theta:u(c(\theta))\text{ strictly decreasing}\}$. $0\in\Theta$; $\Theta$ is open in $[0,1]$ (finitely many strict inequalities between
continuous functions); $\Theta$ is closed, since a limit of strictly decreasing vectors is weakly decreasing, hence strictly decreasing by
Lemma T. So $\Theta=[0,1]$, and $1=\eta_{r+1}>\eta_{r+2}>\dots>\eta_{r+n-1}>\eta_{r+n}=0$. $\square$

Remark. Only two properties of $\psi$ are used: $\log\psi$ is strictly convex and symmetric about $\frac12$ (Lemma Q needs exactly
$\ell'(z)+\ell'(d-z)<0$ for $0<z<d<1$). The weights $c$ cancel in all ratios used.

---

## 5. R4 — PROVED (strict, and also for the two adjacent gaps)

**Theorem 5.1.** Let $n\ge3$, $q^{**}$ the equilibrium for $c$, $q^*$ the equilibrium for the weights with $r,r+1$ merged into a particle
$a$ of weight $c_r+c_{r+1}$ (other labels kept). Then, in lifted coordinates,
(i) $q^*_{\sigma+1}-q^*_\sigma>q^{**}_{\sigma+1}-q^{**}_\sigma$ whenever $\sigma,\sigma+1\notin\{r,r+1\}$;
(ii) $q^*_{r+2}-q^*_a>q^{**}_{r+2}-q^{**}_{r+1}$ and $q^*_a-q^*_{r-1}>q^{**}_r-q^{**}_{r-1}$.

*Proof.* By cyclic relabeling let $r=0$. For $g\in[0,1)$ let $K_g=\{q\in\bar\Omega_n:q_0=0,\ q_1=g\}$ (compact; meets $\Omega_n$ if $g>0$, as $n\ge3$).

*Step 1 (unique constrained minimizer).* Let $g\in(0,1)$ and let $q$ minimize $E_n$ on $K_g$. If some gap vanishes (never $\gamma_0=g$), take a
maximal run $\gamma_i=\dots=\gamma_j=0$, $1\le i\le j\le n-1$, $\gamma_{i-1},\gamma_{j+1}>0$; the coinciding block is particles $i,\dots,j+1$ (particle
$n$ = particle $0$ shifted by 1). If $j+1\le n-1$, move particle $j+1\ (\ge2)$ to the right by $\delta<\gamma_{j+1}$; if $j+1=n$, then $i\ge2$
(otherwise $q_1=\dots=q_n=1$, i.e. $g=1$) and we move particle $i$ to the left by $\delta<\gamma_{i-1}$. Particles $0,1$ are not moved, the order is
kept, and Lemma M lowers the energy: contradiction. So minimizers lie in $\Omega_n$. On the relatively open convex set $K_g\cap\Omega_n$,
$E_n$ is strictly convex ((F3): $v^{\mathsf T}Hv>0$ for $v\ne0$ with $v_0=v_1=0$), so the minimizer $Q(g)$ is unique and it is the only critical
point of $E_n|_{K_g\cap\Omega_n}$, i.e. the only $q\in K_g\cap\Omega_n$ with $E_q(q_\sigma)=0$ for $2\le\sigma\le n-1$ (by (F3)).
For $g=0$: if $q_0=q_1$ then $E_n(q)=E^*_{n-1}(\tilde q)$ exactly, where $\tilde q$ is the merged configuration and $E^*_{n-1}$ its energy
(group the terms of particles $0,1$: $\frac12\sum_{\sigma,\tau\in\{0,1\}}c_\sigma c_\tau\mathcal V(0)=\frac12(c_0+c_1)^2\mathcal V(0)$ and
$\sum_{\sigma\in\{0,1\},\tau\ge2}$ gives $(c_0+c_1)\sum_{\tau\ge2}c_\tau\mathcal V(q_0-q_\tau)$). So by §2 the minimizer $Q(0)$ on $K_0$ is unique, and
it is $q^*$ normalized with the merged particle at $0$.

*Step 2 (continuity on $[0,1)$).* For $g,g'\in[0,1)$ the map $h_{g\to g'}:K_g\to K_{g'}$, $q_\sigma\mapsto g'+(q_\sigma-g)\frac{1-g'}{1-g}$ ($\sigma\ge2$),
preserves the order, and $h_{g\to g'}\to\mathrm{id}$ uniformly as $g'\to g$. If $g_k\to g$, a limit point $\bar q$ of $Q(g_k)$ lies in $K_g$ and for
$p\in K_g$: $E_n(\bar q)=\lim E_n(Q(g_k))\le\lim E_n(h_{g\to g_k}(p))=E_n(p)$, so $\bar q=Q(g)$.

*Step 3 (derivative).* For $g\in(0,1)$ consider $\Psi(g,y)=(E_q(q_\sigma))_{2\le\sigma\le n-1}$, $q=(0,g,y)$. $\Psi$ is real-analytic near
$(g,Q(g))$ and $\partial\Psi_\sigma/\partial y_\tau=c_\tau\psi(q_\sigma-q_\tau)$ ($\tau\ne\sigma$), $\partial\Psi_\sigma/\partial y_\sigma=-\sum_{\tau\ne\sigma}c_\tau\psi(q_\sigma-q_\tau)$:
$D_y\Psi=-\mathrm{diag}(c)^{-1}\mathcal L_{II}$ with $\mathcal L_{II}$ the Dirichlet block ($I=\{2,\dots,n-1\}$) of the weighted Laplacian, which is positive
definite. The implicit function theorem gives a $C^1$ branch of zeros of $\Psi$ through $Q(g)$, which by the uniqueness in Step 1 is $Q$.
Differentiating $E_{Q}(Q_\sigma)=0$ (with $\frac{d}{dg}\Phi_1(Q_\sigma-Q_\tau)=-\psi(Q_\sigma-Q_\tau)(\dot Q_\sigma-\dot Q_\tau)$):
$$\textstyle\sum_{\tau\ne\sigma}c_\tau\psi(Q_\sigma-Q_\tau)(\dot Q_\sigma-\dot Q_\tau)=0\ (2\le\sigma\le n-1),\qquad\dot Q_0=0,\ \dot Q_1=1.$$
So $\dot Q(g)=\eta$ of R3(b) for $(Q(g),c,r=0)$, and by R3(b), for the gaps $\gamma_s(g)=Q_{s+1}(g)-Q_s(g)$, $1\le s\le n-1$ ($Q_n=Q_0+1$,
$\dot Q_n=0=\eta_n$): $\gamma_s'(g)=\eta_{s+1}-\eta_s<0$.

*Step 4.* $q^{**}-q^{**}_0\mathbf 1\in K_{\gamma^{**}_0}$ minimizes $E_n$ on $\bar\Omega_n$ (F4), so it equals $Q(\gamma^{**}_0)$. Each $\gamma_s$ ($1\le s\le n-1$)
is continuous on $[0,1)$ and strictly decreasing on $(0,1)$, so $\gamma_s(0)>\gamma_s(\gamma^{**}_0)$. For $2\le s\le n-2$ this is (i). For $s=1$:
$\gamma_1(0)=Q_2(0)-Q_1(0)=q^*_2-q^*_a$ (merged particle at $0$), compared with $q^{**}_2-q^{**}_1$; for $s=n-1$: $\gamma_{n-1}(0)=1-Q_{n-1}(0)$,
the gap from particle $n-1$ to the merged particle, compared with $q^{**}_n-q^{**}_{n-1}=q^{**}_0+1-q^{**}_{n-1}$. This is (ii). $\square$

**Corollary 5.2 (blocks; the "consequently" of R4).** Merging a block $B$ of $p\ge2$ consecutive particles of an equilibrium with $n'$
particles does not decrease (indeed strictly increases, if $p\le n'-2$) any gap between two consecutive particles outside $B$.
*Proof.* If $p\ge n'-1$ there is no such gap. Otherwise merge $B$ by $p-1$ successive merges of two neighbours; before the $i$-th merge
there are $n'-i+1\ge3$ particles, so Theorem 5.1(i) applies, the gaps in question are never adjacent to the merged pair, and all intermediate
configurations are the (unique, §2) equilibria for the intermediate weights. $\square$

---

## 6. R2(b) — PROVED

Let $q^{**},B,y_i,\ell,q^*$ be as in R2(b) ($n$ particles, $2\le p<n$). Assume $q^{**}_{b+p}-y_p\ge\ell$. Translate so that
$q^{**}_{b+p}=0=q^*_{b+p}$ (labels of particles outside $B$ are kept in $q^*$). Let $R=\{b+p,b+p+1,\dots,b+n-1\}$ be the particles outside $B$
(cyclic order) and, for $\sigma\in R\setminus\{b+p\}$, let $w_\sigma=q^{**}_\sigma$, $w^*_\sigma=q^*_\sigma$ be the lifted positions; then
$0<w_\sigma<q^{**}_{b+n}=y_1+1<1$ and $0<w^*_\sigma<q^*_a+1<1$, because the block (resp. the atom) lies after $b+n-1$ and before $b+p+n$. Put
$t_i=-y_i$ (so the block particle $i$ sits at $1-t_i$ mod 1); $0<t_p\le\dots\le t_1=-y_1<1$. Let $g^*=q^*_{b+p}-q^*_a=-q^*_a\in(0,1)$.

*Monotone positions.* $w_\sigma$ is the sum of the gaps between consecutive particles of $R$ from $b+p$ to $\sigma$; all these gaps are
between two consecutive particles outside $B$, so by Corollary 5.2, $w^*_\sigma\ge w_\sigma$, hence $\Phi_1(w^*_\sigma)\le\Phi_1(w_\sigma)$.

*Equations at particle $b+p$.* Using oddness and periodicity ($\Phi_1(-x)=-\Phi_1(x)$, $\Phi_1(1-x)=-\Phi_1(x)$),
$E_{q^*}(0)=0$ and $E_{q^{**}}(0)=0$ read
$$pm\,\Phi_1(g^*)=\sum_{\sigma\in R\setminus\{b+p\}}c_\sigma\Phi_1(w^*_\sigma),\qquad m\sum_{i=1}^p\Phi_1(t_i)=\sum_{\sigma\in R\setminus\{b+p\}}c_\sigma\Phi_1(w_\sigma).$$
Hence $\Phi_1(g^*)\le\frac1p\sum_i\Phi_1(t_i)$ (also if $R=\{b+p\}$, where both sides vanish).

*Spacing.* $t_i=(q^{**}_{b+p}-y_p)+\sum_{k=i}^{p-1}(y_{k+1}-y_k)\ge(p-i+1)\ell$, and $p\ell\le t_1<1$. As $\Phi_1$ decreases on $(0,1)$,
$\frac1p\sum_i\Phi_1(t_i)\le\frac1p\sum_{j=1}^p\Phi_1(j\ell)\le\frac1{p\ell}\int_0^{p\ell}\Phi_1$ (since $\ell\Phi_1(j\ell)\le\int_{(j-1)\ell}^{j\ell}\Phi_1$).

*R1 at $t=0$, $W=p\ell\le1$:* $\frac1{p\ell}\int_0^{p\ell}\Phi_1\le\Phi_1(\kappa_\beta p\ell)$. So $\Phi_1(g^*)\le\Phi_1(\kappa_\beta p\ell)$, and since $\Phi_1$ is strictly
decreasing on $(0,1)$, $g^*\ge\kappa_\beta p\ell$. The left statement follows by the reflection $q\mapsto-q$ (reversed order), which maps
equilibria to equilibria (oddness of $\Phi_1$), or by the mirror computation at particle $b-1$. $\square$

Note: the right-gap conclusion uses only the internal spacing of $B$ and the gap on the right, not the gap on the left.

---

## 7. R5 — PROVED

**(a)** $n=1$: the only gap is $1\ge2\kappa_\beta^2$ (F2). Let $n\ge2$, $c_r=k_rm$.

*(1) unit–unit gaps $\ge m$.* $N$ units of weight $m$ equally spaced form an equilibrium: $E(q_r)=m\sum_{j=0}^{N-1}\Phi_1(j/N)=0$ (pair $j$ with
$N-j$; oddness, periodicity). By §2 it is the equilibrium; all gaps equal $m$. The equilibrium $q$ for $c$ is obtained from it by merging
the consecutive blocks of $k_r$ units ($k_r\ge2$) one after another (uniqueness, §2). A unit–unit gap of $q$ is a gap between two consecutive
particles that belong to no merged block, so by Corollary 5.2 it never decreases: it is $\ge m$. This holds for every equilibrium with
weights in $m\mathbb Z_{\ge1}$ summing to $1$.

*(2) atom (weight $W=pm$, $p\ge2$) – neighbouring unit $u$: gap $\ge\kappa_\beta W$.* Let $q^{**}$ be the equilibrium for the weights of $c$ with
this atom split back into $p$ units (a configuration of the same type, with $\ge p+1$ particles). By (1) for $q^{**}$, the internal gaps of the
block and the gap between the block and $u$ are $\ge m$. R2(b) with $\ell=m$ (on the side of $u$) gives the gap $\ge\kappa_\beta pm=\kappa_\beta W$.

*(3) neighbouring atoms $A,A'$, weights $W=pm\ge W'=p'm\ge2m$: gap $\ge2\kappa_\beta^2W$.* Let $q^{**}$ be the equilibrium with $A$ split into
$p$ units (and $A'$ merged). In $q^{**}$, $A'$ is an atom whose neighbour on the side of $A$ is a unit, so by (2) for $q^{**}$ that gap is
$\ge\kappa_\beta W'\ge2\kappa_\beta m$; the internal gaps of the block are $\ge m$ by (1). R2(b) with $\ell=\min(m,\kappa_\beta W')\ge2\kappa_\beta m$
(F2: $2\kappa_\beta<1$) gives the gap $\ge\kappa_\beta p\cdot2\kappa_\beta m=2\kappa_\beta^2\max(W,W')$. (If $A,A'$ are neighbours on both sides, $n=2$,
each gap is treated in the same way.) $\square$

**(b)** $n=1$: $1\ge2\kappa_\beta^2$. Let $n\ge2$; by Lemma S assume $\sum c=1$. *Rational $c$*: $c_r=k_r/N$, $N=\sum k_r\ge2$, $m=1/N$. By (a):
unit–unit: $\gamma\ge m\ge2\kappa_\beta^2m$; atom–unit: $\gamma\ge\kappa_\beta W\ge\frac32\kappa_\beta\cdot\kappa_\beta W\ge\kappa_\beta^2(W+m)$ (as
$m\le W/2$, $\frac32\kappa_\beta<1$); atom–atom: $\gamma\ge2\kappa_\beta^2\max(W,W')\ge\kappa_\beta^2(W+W')$. So
$q_{r+1}-q_r\ge\kappa_\beta^2(c_r+c_{r+1})$. *General $c$*: take rational positive $c^k\to c$ with $\sum c^k=1$; by Lemma C the normalized
equilibria converge, and the closed inequality passes to the limit. $\square$

---

## 8. R6 — PROVED

Let $\nu_\star$, $M_\star$, the discretizations, $T_n,T,\nu_n,\nu$ be as in Theorem 16.12(a). By Theorem 16.12(a), every $\nu_n$ is a
$k$-reflectionless discrete configuration $\sum_rc_r\sum_j\delta_{q_r+j}$, $q\in\Omega_{n'}$; by Corollary 3.7 and the remark in §0 (F4),
$q$ is an equilibrium for its weights. By R5(b), $\gamma_r\ge\kappa_\beta^2(c_r+c_{r+1})/\sum_sc_s=2\kappa_\beta^2\hat\mu_r$, i.e. every gap has ratio
$\ge2\kappa_\beta^2$: every $\nu_n$ satisfies (DG$_{2\kappa_\beta^2}$). Theorem 16.12(a) with $\kappa=2\kappa_\beta^2$ gives: $\nu=T_\#\nu_\star$ has
properties (i)–(v) of Theorem ND (in particular it is $k$-reflectionless), satisfies PLG$(4M_\star/\kappa)=$PLG$(2M_\star/\kappa_\beta^2)$, which is
the stated bound $\nu(\{\tau:0<|\tau-t|<r\})\le(2M_\star/\kappa_\beta^2)r$ for $t\in\operatorname{supp}\nu$, $0<r\le1$, satisfies (H1), and
$\nu(A''\cap[0,1))=\mu([0,1))=(\nu_\star)_{\rm na}([0,1))>0$. Such $\nu_\star$ exist: e.g. the first example after Theorem ND (Lebesgue
measure plus atoms $2^{-j}$ at $r_j+\mathbb Z$), for which (★) is checked in the paragraph after the proof of Theorem ND in §15.3, and
$(\nu_\star)_{\rm na}=m_1\ne0$. So there is a $k$-reflectionless $\nu$ with (H1) and $\nu(A'')>0$, contradicting (NS) of §17.1:
(NS) is false. $\square$

(Consequences recorded by Theorem 16.12(a) as well: $\nu_{\rm na}\le(2M_\star/\kappa_\beta^2)m_1$, absolutely continuous with bounded density.)

---

## 9. Numerical evidence (not used in any proof)

`code_blind_L/core.py` ($\Phi_1,\psi$ by 60 terms + Euler–Maclaurin tail, checked against mpmath Hurwitz zeta to $2\cdot10^{-10}$;
equilibria by damped Newton, residuals $\le2\cdot10^{-9}$), `code_blind_L/tests.py`, output `code_blind_L/tests_out.txt`, for
$\beta\in\{0.1,0.3,0.5,0.8,0.95\}$:
* R1 on a grid ($W\in[10^{-3},1]$, 7 values of $t$): $\min[\Phi_1(t+\kappa_\beta W)-\mathrm{avg}]>0$ ($3\cdot10^{-4}$ to $1.5\cdot10^{-3}$).
* R3(b): 300 random $q\in\Omega_n$ (not equilibria), $3\le n\le11$, weights $e^{U(-8,8)}$, random $r$, per $\beta$: no violation.
* R4: 60 random equilibria per $\beta$ ($3\le n\le9$, weights $e^{U(-4,4)}$), merge a random neighbouring pair: all non-adjacent gaps and
  both adjacent gaps increased (smallest increase $\approx2\cdot10^{-11}$ resp. $1.2\cdot10^{-4}$), consistent with Theorem 5.1.
* R5(b): 60 random equilibria per $\beta$: $\min_r\gamma_r/(\kappa_\beta^2(c_r+c_{r+1})/\sum c)\ge4.0$ (far from sharp).

## 10. Comparison

I could not compare with the twelfth-pass write-up (not allowed to open it). Logical structure of this reconstruction:
R1, R2(a), R3(a) $\Rightarrow$ R3(b) (Lemma Q, Lemma T, continuity in the weights) $\Rightarrow$ R4 (integrate $\eta$ along the constrained
equilibria $Q(g)$, $g\downarrow0$) $\Rightarrow$ R2(b) (R4 for the other gaps + force balance at the neighbour + R1 at $t=0$) $\Rightarrow$ R5(a)
(merge from the equally spaced unit configuration) $\Rightarrow$ R5(b) (rational approximation, Lemma C) $\Rightarrow$ R6 (Theorem 16.12(a) with
$\kappa=2\kappa_\beta^2$). The only black boxes are Lemma 3.6, Corollary 3.7, Lemma 15.1, Theorem 16.12(a) and the statement (NS).
