STATUS: COMPLETE (2026-12-07, ~17:55 UTC). Verdicts: C1 VALID · C2 VALID · C3 VALID (stated constants reproduced) · C4 VALID (stated
constants) · C5 VALID (reading "C² arc" as regular C² arc) · C6 INVALID as literally stated (missing hypothesis $r\le N$; counterexample
$R=Q_N$, $r\to\infty$) — VALID once $r\le N$ is added (or $r\to\min(r,N)$); its "in particular" (one-sided lattice case) VALID.

# Blind reconstruction C (level 1) — target lattice-lebesgue, claims C1–C6

| claim | verdict | key idea of my proof |
|---|---|---|
| C1 | VALID | $F_{f\hat\mu(\cdot-v)}=\int e(v\cdot s)F_f(\cdot-s)\,d\mu(s)$; Minkowski + Fubini. |
| C2 | VALID | localise by a product Fejér tent ($\ge\frac14$ on $\bar B(p,\frac{r-4}3)$, support in $B(p,r)$) using C1; Hanson's fibre inequality along the admissibility direction $\pi$, fibres ordered from the vertex; MPS on fibre $i$ (it has $\ge\lambda_Ci-q$ points of weight $\ge\frac14$); $\sum\ln i/i\approx\frac12\ln^2$. Complementary type: subtract the tent ($\|\text{tent}\|_W=1$). Right-angle numbers (0.0318, 2.41) reproduced for the convex type. |
| C3 | VALID | same engine; fibres $\{x_1=m\}$ from the extreme of $K$; Brunn gives section $\ge\lambda h$ at depth $h\le H$, hence $\ge\lceil\lambda i\rceil-1$ points on fibre $i$; constant $C_0^2/16=\frac14\cdot\frac12\cdot\frac12$. |
| C4 | VALID | the square's corner $(1,1)$ is a clean right-angle corner of radius $(\frac12-e^{-1})N$ (spikes stay at distance $\ge(\frac12-e^{-1})N$); apply C2. |
| C5 | VALID | (a) a rational direction near an exposed point with singleton face gives small caps, then C3; (b) extremality forces admissibility, then C2; (c) a point of nonzero curvature gives (a), otherwise $W$ is a polygon and an extreme point of $\operatorname{conv}W$ gives (b). |
| C6 | INVALID as stated; VALID with $r\le N$ | $R=Q_N$ satisfies the hypothesis for every $r$, but the bound $\to\infty$; with $r\le N$, $R\cap B(v,r)$ is a clean right-angle corner. |

**Level 1.** Inputs used: `blind_statements_C.md`, `NOTE.md` §§1–5, and the tools listed in `blind_statements_C.md`. No other file
of this target was opened (not `constructor_B.md`, not `constructor_A.md`, not `NOTE.md` §6, no audit file, not `blind_statements_D.md`,
no other agent's code or notes, not the paper). No literature beyond the listed tools was needed. Code (evidence only):
`code_blindC/` (2 scripts, 12 KB, single-threaded). Because the blindness rule forbids reading the written proof, the "compare with
the written proof" step of the protocol is left to the coordinator; all constants below are my own.

## 0. Conventions

- $\|f\|_W=\int_{\mathbb T^2}|F_f|$, $\|A\|=\|1_A\|_W$. For finitely supported $u$ on $\mathbb Z$: $\|u\|_{W(\mathbb Z)}=\int_{\mathbb T}|\sum_n u(n)e(ns)|\,ds$.
  A function on $\mathbb Z^2$ supported on one column $\{k_1=m\}$ has 2-D norm equal to the 1-D norm of $n\mapsto f(m,n)$ (its $|F|$ does
  not depend on $t_1$); this is how "$\|f_{m_j}\|_W$" in Hanson's inequality is read.
- $\ln_+x=\max(\ln x,0)$ for $x>0$ and $\ln_+x=0$ for $x\le0$; the statements' "$\ln^2x$" is $\ln_+^2x$. $H_n=\sum_{j\le n}1/j\ge\ln(n+1)$.
- $B(p,r)$ is the open disc, $\bar B(p,r)$ the closed one. Every disc hypothesis in C2, C3, C6 is weaker for the open disc (or, for
  "$K_H\subset B(p,\rho)$", is used only in the weaker form $K_H\subset\bar B(p,\rho)$), so the proofs cover both readings.
- $0<C_0\le1$ (MPS with one term). MPS also holds when the frequencies are listed in decreasing order (substitute $t\mapsto-t$) and
  when some $u_j$ vanish.
- For primitive $\pi\in\mathbb Z^2$: $\tau=(-\pi_2,\pi_1)$, $|\tau|=|\pi|$, $\ell_m=\{k\in\mathbb Z^2:\pi\cdot k=m\}$. $|E|$ = length (1-D
  Lebesgue measure) of a subset $E$ of a line.

## 1. Tools in the form used, and four lemmas

Given tools: (T1) invariance of $\|\cdot\|_W$ under integer translations, $f\mapsto f\circ U^{-1}$ ($U\in GL_2(\mathbb Z)$), modulations;
(T2) MPS; (T3) Hanson's weighted fibre inequality (columns $\{k_1=m\}$); (T4) Fejér kernel
$K_M(s)=\sum_{|n|<M}(1-|n|/M)e(ns)=M^{-1}(\sin\pi Ms/\sin\pi s)^2\ge0$, $\int_{\mathbb T}K_M=1$; (T5) Brunn: for a compact convex $K$ and a
unit vector $u$, $h\mapsto|K\cap\{u\cdot x=\min_Ku\cdot x+h\}|$ is concave on $[0,w]$, $w$ = width of $K$ in direction $u$.
Two standard convexity facts: (F1) if $K$ is convex, $z\in\operatorname{int}K$, $y\in K$, then $[z,y)\subset\operatorname{int}K$;
consequently, if $\operatorname{int}K\ne\emptyset$ and $\inf_Ku\cdot x<c<\sup_Ku\cdot x$, the line $\{u\cdot x=c\}$ meets $\operatorname{int}K$
(join an interior point to a point of $K$ on the other side of the line). (F2) If a line $L$ meets $\operatorname{int}K$, then
$\operatorname{int}K\cap L=\operatorname{relint}(K\cap L)$ (for $x\in\operatorname{relint}(K\cap L)$ and $z\in\operatorname{int}K\cap L$, $z\neq x$,
write $x\in(z,y)$ with $y\in K\cap L$ and use (F1)).

**Lemma 1 (fibres along a primitive direction).** Let $\pi$ be primitive.
(a) There is $U\in GL_2(\mathbb Z)$ with first row $\pi$; for such $U$ and $m\in\mathbb Z$, $n\mapsto U^{-1}(m,n)$ is a bijection
$\mathbb Z\to\ell_m$ with $U^{-1}(m,n+1)-U^{-1}(m,n)=\pm\tau$.
(b) (Hanson along $\pi$.) For finitely supported $g$ on $\mathbb Z^2$ put $g_m(n)=g(U^{-1}(m,n))$ and let $m_1<\dots<m_J$ be the $m$ with
$g_m\ne0$. Then $\|g\|_W\ge C_0\sum_j\|g_{m_j}\|_{W(\mathbb Z)}/j$.
(c) An open segment of length $s$ on a line $\{\pi\cdot x=m\}$, $m\in\mathbb Z$, contains at least $\lceil s/|\pi|\rceil-1$ points of
$\mathbb Z^2$; a union of $q'$ disjoint open segments of total length $s$ on that line contains at least $s/|\pi|-q'$ of them.

*Proof.* (a) Bézout gives $a\pi_1+b\pi_2=1$; $U=\begin{pmatrix}\pi_1&\pi_2\\-b&a\end{pmatrix}$ has determinant 1. Since $(Uk)_1=\pi\cdot k$,
$U^{-1}(\{m\}\times\mathbb Z)=\ell_m$. The vector $d=U^{-1}e_2\in\mathbb Z^2$ satisfies $\pi\cdot d=0$, so $d\in\mathbb Z\tau$ ($\gcd(\pi_1,\pi_2)=1$), and
$d$ is primitive ($U^{-1}$ is unimodular), so $d=\pm\tau$. (b) Apply (T3) to $g\circ U^{-1}$, whose columns are the $g_m$, and use (T1).
(c) By (a) the lattice points of the line form an arithmetic progression with step $|\tau|=|\pi|$; an open interval of length $s$
contains at least $\lceil s/|\pi|\rceil-1\ge s/|\pi|-1$ terms of such a progression. Sum over the $q'$ segments. $\square$

**Lemma 2 (localiser).** Let $p\in\mathbb R^2$, $\rho\ge0$, $v\in\mathbb Z^2$ with $|v_i-p_i|\le\frac12$, $M=\lceil2\rho+1\rceil$, and
$\psi(k)=(1-|k_1-v_1|/M)_+(1-|k_2-v_2|/M)_+$. Then $\psi=\hat\mu(\cdot-v)$ for the probability measure $d\mu=K_M(s_1)K_M(s_2)\,ds$;
$0\le\psi\le1$; $\psi\ge\frac14$ on $\mathbb Z^2\cap\bar B(p,\rho)$; $\operatorname{supp}\psi\subset B(p,3\rho+4)$; $\|\psi\|_W=1$; and
$\|g\psi\|_W\le\|g\|_W$ for every $g\in\ell^1(\mathbb Z^2)$.

*Proof.* $\hat\mu(k)=\hat K_M(k_1)\hat K_M(k_2)=(1-|k_1|/M)_+(1-|k_2|/M)_+$ by (T4). If $|k-p|\le\rho$ then $|k_i-v_i|\le\rho+\frac12\le M/2$, so
each factor is $\ge\frac12$. If $\psi(k)\ne0$ then $|k_i-v_i|\le M-1\le2\rho+1$, so $|k-p|\le\sqrt2(2\rho+1)+\frac1{\sqrt2}=2\sqrt2\rho+\frac3{\sqrt2}<3\rho+4$.
$F_\psi(t)=e(v\cdot t)K_M(t_1)K_M(t_2)$ has $\int|F_\psi|=1$. The last claim is C1 (§2). $\square$

**Lemma 3 (fibre engine).** Let $S\subset\mathbb Z^2$ be finite, $\pi$ primitive, $m_0\in\mathbb Z$, $\psi\ge0$ as in Lemma 2, $\theta\in(0,1]$,
$I\ge1$, and $n_1,\dots,n_I\ge0$ integers, such that
(i) $\pi\cdot k\ge m_0$ for all $k\in S\cap\operatorname{supp}\psi$;
(ii) $\psi(k)\ge\theta$ for every $k\in S$ with $m_0\le\pi\cdot k\le m_0+I$;
(iii) $\#(S\cap\ell_{m_0+i})\ge n_i$ for $1\le i\le I$.
Then $\|1_S\psi\|_W\ge C_0^2\,\theta\sum_{i=1}^I\ln(1+n_i)/(i+1)$.

*Proof.* Let $g=1_S\psi$ and use Lemma 1(b). By (i) every nonzero fibre $g_m$ has $m\ge m_0$, so the fibre $m_0+i$, if nonzero, is
$g_{m_j}$ with $j\le i+1$; dropping the other (nonnegative) terms, $\|g\|_W\ge C_0\sum_{i=1}^I\|g_{m_0+i}\|_{W(\mathbb Z)}/(i+1)$. By (ii)
all $N_i:=\#(S\cap\ell_{m_0+i})\ge n_i$ points of $S$ on $\ell_{m_0+i}$ carry weights $\psi\in[\theta,1]$ (so they all lie in
$\operatorname{supp}\psi$), and these are exactly the nonzero entries of $g_{m_0+i}$. MPS (frequencies in increasing order) gives
$\|g_{m_0+i}\|_{W(\mathbb Z)}\ge C_0\theta\sum_{j=1}^{N_i}1/j=C_0\theta H_{N_i}\ge C_0\theta\ln(1+n_i)$. $\square$

**Lemma 4 (sums).** For $\lambda>0$ and integers $q\ge1$, $J\ge1$:
(A) $\sum_{i=1}^J\ln_+(\lambda i)/i\ \ge\ \frac12\big[\ln_+^2(\lambda(J+1))-\ln^2(e+\lambda)\big]$;
(B) $\sum_{i=1}^J\ln_+(\lambda i-q+1)/i\ \ge\ \frac12\big[\ln_+^2(\lambda(J+1)/2)-\ln^2(q+e+\lambda)\big]$.

*Auxiliary (unimodal sums).* Let $s\le J$ be positive integers and $\varphi\ge0$ on $[s-1,\infty)$, nondecreasing on $[s-1,x^*]$ and
nonincreasing on $[x^*,\infty)$ for some $x^*\in[s-1,\infty]$. Then $\sum_{i=s}^J\varphi(i)\ge\int_{s-1}^{J+1}\varphi-\sup\varphi$; and if
$\varphi$ is nonincreasing on $[s,\infty)$ then $\sum_{i=s}^J\varphi(i)\ge\int_s^{J+1}\varphi$.
*Proof.* The second claim: $\varphi(i)\ge\int_i^{i+1}\varphi$. For the first let $k=\lfloor x^*\rfloor\ge s-1$. For $s\le i\le k$,
$\varphi(i)\ge\int_{i-1}^i\varphi$; for $i\ge k+1$, $\varphi(i)\ge\int_i^{i+1}\varphi$. If $k\ge J$ the sum is $\ge\int_{s-1}^J\varphi$; if $k<J$
it is $\ge\int_{s-1}^{k}\varphi+\int_{k+1}^{J+1}\varphi=\int_{s-1}^{J+1}\varphi-\int_k^{k+1}\varphi$. In both cases the loss is $\le\sup\varphi$. $\square$

*Proof of Lemma 4.* For $a>0$ let $\varphi_a(x)=\ln_+(ax)/x$ ($x>0$), $\varphi_a(0)=0$: it vanishes on $[0,1/a]$, increases on $[1/a,e/a]$,
decreases on $[e/a,\infty)$, $\sup\varphi_a=a/e$, and $\int_y^{z}\varphi_a=\frac12[\ln_+^2(az)-\ln_+^2(ay)]$ for $0\le y\le z$.
(A) If $\lambda\ge e$, $\varphi_\lambda$ is nonincreasing on $[1,\infty)$ and the sum is $\ge\int_1^{J+1}\varphi_\lambda=\frac12[\ln_+^2(\lambda(J+1))-\ln^2\lambda]$.
If $\lambda<e$, the auxiliary bound with $s=1$ gives $\ge\frac12\ln_+^2(\lambda(J+1))-\lambda/e$, and $\lambda/e\le\frac12\ln^2(e+\lambda)$ on
$[0,e]$ because $D(\lambda)=\frac12\ln^2(e+\lambda)-\lambda/e$ has $D'=\ln(e+\lambda)/(e+\lambda)-1/e\le0$ and $D(e)=\frac12(1+\ln2)^2-1=0.433>0$.
(B) Let $a=\lambda/2$, $x_1=2(q-1)/\lambda$, $s=\max(1,\lceil x_1\rceil)$. For $i\ge x_1$, $\lambda i-q+1\ge\lambda i/2$, so the left side is
$\ge\sum_{i=s}^J\varphi_a(i)$. Note $as\le a\max(1,x_1+1)=q-1+\lambda/2<q+e+\lambda$. If $s>J$ then $a(J+1)\le as$ and the right side
is $<0$. Let $s\le J$.
Case 1, $as\ge e$: $\varphi_a$ is nonincreasing on $[s,\infty)$, so the sum is $\ge\frac12[\ln_+^2(a(J+1))-\ln^2(as)]$, and $as<q+e+\lambda$.
Case 2, $as<e$, $s=1$: auxiliary bound with $s=1$: the sum is $\ge\frac12\ln_+^2(a(J+1))-a/e$, and $a/e=\lambda/(2e)<1$; if $\lambda\ge0.4$ then
$\frac12\ln^2(q+e+\lambda)\ge\frac12\ln^2(4.118)=1.0017$, and if $\lambda<0.4$ then $\lambda/(2e)<0.08<\frac12\ln^2(1+e)=0.862$.
Case 3, $as<e$, $s\ge2$: then $s=\lceil x_1\rceil$, $x_1>1$, $q-1=ax_1\le as<e$, so $q\in\{2,3\}$, and $a<e/2$. As $\varphi_a$ is nondecreasing on
$[s-1,e/a]$ with $e/a>s$, the auxiliary bound gives $\ge\frac12[\ln_+^2(a(J+1))-\ln_+^2(a(s-1))]-\frac12$, and $a(s-1)<ax_1=q-1$; finally
$\ln^2(q-1)+1\le\ln^2(q+e)$ for $q=2,3$ ($1\le2.41$, $1.48\le3.04$). $\square$

(Grid checks of (A), (B) for $\lambda\in[10^{-3},10^3]$, $q\le39$, $J\le2\cdot10^4$: minimal slack 0.50 and 0.86, `code_blindC/calc_lemmas.py`.)

## 2. C1 (localization) — VALID

Let $g(k)=f(k)\hat\mu(k-v)$; $|\hat\mu|\le1$, so $g\in\ell^1$. Since $\sum_k|f(k)|<\infty$, Fubini gives
$$F_g(t)=\sum_kf(k)\int e(-(k-v)\cdot s)\,d\mu(s)\,e(k\cdot t)=\int e(v\cdot s)\,F_f(t-s)\,d\mu(s).$$
Hence $|F_g(t)|\le\int|F_f(t-s)|\,d\mu(s)$, and by Tonelli ($F_f$ is continuous) and translation invariance of Haar measure,
$\|g\|_W\le\int\!\!\int|F_f(t-s)|\,dt\,d\mu(s)=\|f\|_W$. $\square$ (Holds verbatim for complex $\mu$ with $\|\mu\|\le1$.)
Numerically: random complex $f$ on a $40\times40$ box and random Fejér tents give $\max\|f\psi\|_W/\|f\|_W=0.27$; $\|\psi\|_W=1.000$.

## 3. C3 (convex caps) — VALID, with the stated constants (slightly better: $\lambda\lfloor H\rfloor$ in place of $\lambda(H-2)$)

**Theorem 3.** Let $K\subset\mathbb R^2$ be compact convex and $\pi\in\mathbb Z^2$ primitive ($\pi=e_1$ is the stated case). Put
$m_K=\min_K\pi\cdot x$, $K_h=\{x\in K:\pi\cdot x\le m_K+h\}$ and $\sigma(h)=|K\cap\{\pi\cdot x=m_K+h\}|/|\pi|$ (0 if empty). Let $H>0$,
$\lambda=\sigma(H)/H$, $\rho\ge0$, $p\in\mathbb R^2$ with $K_H\subset\bar B(p,\rho)$, $B=B(p,3\rho+4)$, and $R\subset\mathbb Z^2$ finite with either
(conv) $\mathbb Z^2\cap\operatorname{int}K\cap B\subset R\cap B\subset K$, $\varepsilon=0$, or (compl) $(\mathbb Z^2\cap B)\setminus K\subset R\cap B\subset\mathbb Z^2\setminus\operatorname{int}K$, $\varepsilon=1$. Then
$$\|R\|\ \ge\ \tfrac{C_0^2}{16}\big[\ln_+^2(\lambda\lfloor H\rfloor)-\ln^2(e+\lambda)\big]-\varepsilon .$$
For $\pi=e_1$, $\sigma$ is the usual section length and $\lfloor H\rfloor>H-2$, so this contains C3 as stated; the side conditions
$H\ge3$, $\rho\ge1$ are not needed. For general $\pi$ this is "the same in any primitive lattice direction", with depth measured by
$\pi\cdot x$ and the section length in lattice units (Euclidean length divided by $|\pi|$, i.e. the length after a $GL_2(\mathbb Z)$ change
of variables sending $\pi\cdot x$ to $x_1$); see Remark 9.2.

*Proof.* Step 1 (reduction). Let $S=R\cap B$ (conv) or $S=(\mathbb Z^2\cap B)\setminus R$ (compl). In both cases $S\subset B$ and
$\mathbb Z^2\cap\operatorname{int}K\cap B\subset S\subset K$ (compl: a lattice point of $\operatorname{int}K\cap B$ is not in $R$; a point of $S$
outside $K$ would lie in $(\mathbb Z^2\cap B)\setminus K\subset R$). Let $\psi$ be the localiser of Lemma 2 for $(p,\rho)$. As
$\operatorname{supp}\psi\subset B$, $1_R\psi=1_S\psi$ (conv) and $1_R\psi=\psi-1_S\psi$ (compl). By C1 and $\|\psi\|_W=1$,
$\|R\|\ge\|1_R\psi\|_W\ge\|1_S\psi\|_W-\varepsilon$.
Step 2 (trivial cases). If $\sigma(H)=0$ or $\lfloor H\rfloor\le1$, the bracket is $\le\ln_+^2\lambda-\ln^2(e+\lambda)<0$. Otherwise
$K\cap\{\pi\cdot x=m_K+H\}$ is a nondegenerate segment and $K$ also has a point with $\pi\cdot x=m_K$, so $K$ is not contained in a line,
$\operatorname{int}K\neq\emptyset$, and $H\le w:=\max_K\pi\cdot x-m_K$.
Step 3 (hypotheses of Lemma 3) with $m_0=\lceil m_K\rceil$, $\theta=\frac14$, $I=\lfloor H\rfloor-1\ge1$.
(i) $S\subset K\subset\{\pi\cdot x\ge m_K\}$ and $\pi\cdot k\in\mathbb Z$, so $\pi\cdot k\ge m_0$.
(ii) If $k\in S$ and $\pi\cdot k\le m_0+I$ then $\pi\cdot k<m_K+1+\lfloor H\rfloor-1\le m_K+H$, so $k\in K_H\subset\bar B(p,\rho)$ and $\psi(k)\ge\frac14$.
(iii) For $1\le i\le I$ let $h_i=m_0+i-m_K\in[i,i+1)$; then $0<h_i<\lfloor H\rfloor\le H\le w$. By (F1) the line $L_i=\{\pi\cdot x=m_0+i\}$
meets $\operatorname{int}K$; by Brunn (T5) ($\sigma$ concave on $[0,w]$, $\sigma(0)\ge0$) $\sigma(h_i)\ge(h_i/H)\sigma(H)\ge\lambda i$; by (F2)
$\operatorname{int}K\cap L_i$ is an open segment of length $|\pi|\sigma(h_i)$, which by Lemma 1(c) contains $\ge\lceil\sigma(h_i)\rceil-1\ge\lceil\lambda i\rceil-1$
lattice points. They lie in $\mathbb Z^2\cap\operatorname{int}K\cap K_H\subset\mathbb Z^2\cap\operatorname{int}K\cap B\subset S$. So $n_i=\lceil\lambda i\rceil-1$
works, and $1+n_i\ge\max(1,\lambda i)$.
Step 4. Lemma 3, then $i+1\le2i$, then Lemma 4(A) with $J=I$:
$\|1_S\psi\|_W\ge\frac{C_0^2}4\sum_{i=1}^I\frac{\ln_+(\lambda i)}{i+1}\ge\frac{C_0^2}8\sum_{i=1}^I\frac{\ln_+(\lambda i)}{i}\ge\frac{C_0^2}{16}\big[\ln_+^2(\lambda\lfloor H\rfloor)-\ln^2(e+\lambda)\big]$. $\square$

## 4. C2 (clean corners) — VALID

**Theorem 4.** Let $C=\bigcup_{j=1}^q\Sigma_j$ be admissible with $(\pi,\gamma)$ as in the definition, and $\lambda_C:=|C\cap\{\pi\cdot x=1\}|/|\pi|$
(so the fibre $\{\pi\cdot x=\pi\cdot p+h\}$ of $p+C$ has lattice length $\lambda_Ch$; $\lambda_C>0$). Let $R\subset\mathbb Z^2$ be finite with a clean corner of type $C$ and
radius $r>4$ at $p\in\mathbb R^2$; $\varepsilon=0$ for the convex type, $1$ for the complementary type; $Y:=\lfloor\gamma|\pi|(r-4)/3\rfloor$. Then
$$\|R\|\ \ge\ \tfrac{C_0^2}{16}\big[\ln_+^2(\lambda_CY/2)-\ln^2(q+e+\lambda_C)\big]-\varepsilon,\tag{4.1}$$
$$\text{and, if }q=1:\quad\|R\|\ \ge\ \tfrac{C_0^2}{16}\big[\ln_+^2(\lambda_CY)-\ln^2(e+\lambda_C)\big]-\varepsilon.\tag{4.2}$$
Consequently, with $c_1=\lambda_C\gamma|\pi|/12$: for $r\ge8+6/(\gamma|\pi|)$, $\|R\|\ge\frac{C_0^2}{16}[\ln_+^2(c_1r)-\ln^2(q+e+\lambda_C)]-\varepsilon$, and
for $r\ge r_0(C):=\max\{8+6/(\gamma|\pi|),\,2/c_1\}$,
$\|R\|\ge\frac{C_0^2}{32}\ln^2r-c'(C)$ with $c'(C)=\frac{C_0^2}{16}[\ln^2c_1+\ln^2(q+e+\lambda_C)]+\varepsilon$. So $c(C)=C_0^2/32$ is even absolute.

*Proof.* Step 1 (reduction). Let $B=B(p,r)$ and $S=R\cap B$ (convex type) or $S=(\mathbb Z^2\cap B)\setminus R$ (complementary type). In both
cases $S\subset B$ and $\mathbb Z^2\cap(p+C^\circ)\cap B\subset S\subset p+C$ (complementary: a lattice point of $(p+C^\circ)\cap B$ is not in $R$;
a point of $S$ outside $p+C$ would lie in $(\mathbb Z^2\cap B)\setminus(p+C)\subset R$). Let $\rho=(r-4)/3$ and $\psi$ the localiser of
Lemma 2 for $(p,\rho)$; $\operatorname{supp}\psi\subset B(p,3\rho+4)=B$. As in Theorem 3, $\|R\|\ge\|1_S\psi\|_W-\varepsilon$.
Step 2. If $Y\le1$ the right sides of (4.1), (4.2) are negative. Let $Y\ge2$, $m_0=\lceil\pi\cdot p\rceil$, $\theta=\frac14$, $I=Y-1\ge1$.
Admissibility gives, for $y\in C$, $\gamma|\pi||y|\le\pi\cdot y$.
(i) $S\subset p+C\subset\{\pi\cdot x\ge\pi\cdot p\}$, so lattice points of $S$ have $\pi\cdot k\ge m_0$.
(ii) If $k\in S$, $\pi\cdot k\le m_0+I$, then $y=k-p\in C$ and $\pi\cdot y<I+1=Y\le\gamma|\pi|\rho$, so $|y|<\rho$ and $\psi(k)\ge\frac14$.
(iii) For $1\le i\le I$ let $h=m_0+i-\pi\cdot p\in[i,i+1)$. Each sector meets the line $\{\pi\cdot y=h\}$ in its interior (if
$z\in\operatorname{int}\Sigma_j$ then $\pi\cdot z>0$ and $(h/\pi\cdot z)z\in\operatorname{int}\Sigma_j$), so by (F2) $O_j:=\operatorname{int}\Sigma_j\cap\{\pi\cdot y=h\}$ is the
open segment $\operatorname{relint}(\Sigma_j\cap\{\pi\cdot y=h\})$. Their union $O\subset C^\circ\cap\{\pi\cdot y=h\}$ differs from
$C\cap\{\pi\cdot y=h\}=h\,(C\cap\{\pi\cdot y=1\})$ by at most $2q$ points, so $|O|=h|\pi|\lambda_C$, and $O$ is a disjoint union of at most $q$ open
segments (its components; each contains some $O_j$). By Lemma 1(c), $p+O$ contains at least $\lambda_Ch-q\ge\lambda_Ci-q$ lattice points of
$\ell_{m_0+i}$. They lie in $p+C^\circ$, and in $B(p,\rho)\subset B$ by the computation in (ii); hence in $S$. So $n_i=\max(0,\lceil\lambda_Ci-q\rceil)$
works and $1+n_i\ge\max(1,\lambda_Ci-q+1)$ (for $q=1$: $\ge\max(1,\lambda_Ci)$).
Step 3. Lemma 3, $i+1\le2i$, and Lemma 4(B) (Lemma 4(A) if $q=1$) with $J=I$, $I+1=Y$, give (4.1) and (4.2).
Consequences: $Y\ge\gamma|\pi|(r-4)/3-1$, and $\frac12(\gamma|\pi|(r-4)/3-1)\ge\gamma|\pi|r/12$ iff $r\ge8+6/(\gamma|\pi|)$; so $\lambda_CY/2\ge c_1r$. If also
$c_1r\ge2$, then $\ln^2(c_1r)=(\ln r+\ln c_1)^2\ge\frac12\ln^2r-\ln^2c_1$. $\square$

**Corollary 4.1 (right angle).** For $C=[0,\infty)^2$ take $\pi=(1,1)$: $x_1+x_2\ge|x|$ on $C$, so $\gamma=1/\sqrt2$ and $\gamma|\pi|=1$;
$C\cap\{x_1+x_2=1\}$ has length $\sqrt2$, so $\lambda_C=1$; $q=1$. By (4.2), for every $r>4$,
$$\|R\|\ge\tfrac{C_0^2}{16}\big[\ln_+^2\lfloor(r-4)/3\rfloor-\ln^2(1+e)\big]-\varepsilon\ \ge\ \tfrac{C_0^2}{16}\big[\ln_+^2(0.0318\,r)-2.41\big]-\varepsilon,$$
since $\ln^2(1+e)=1.725<2.41$, and $\lfloor(r-4)/3\rfloor\ge(r-7)/3\ge0.0318r$ for $r\ge7.74$, while $\ln_+(0.0318r)=0$ for $r<31.4$ (for $r\le4$
the right side is negative anyway). With $\varepsilon=0$ this is exactly the stated right-angle bound, valid for all $r$ (the restriction
$r\ge45$ is not needed). By (T1) the same holds for every $GL_2(\mathbb Z)$-image of the right angle, e.g. $(-\infty,0]^2$. (Grid check of the
second inequality for $4<r\le2\cdot10^6$: minimal slack $0.043$, `calc_lemmas.py`.) The general formula (4.1) for the right angle also
gives the stated numbers: $\ln^2(q+e+\lambda_C)=\ln^2(2+e)=2.4070$, and $\lfloor(r-4)/3\rfloor/2\ge0.0318r$ for $r\ge8.7$.

## 5. C4 (Example O) — VALID, with the stated constants

**Theorem 5.** For all real $N>0$ and $b\in\mathbb R^2$, $A=\mathbb Z^2\cap(NW_O+b)$ satisfies
$\|A\|\ge\frac{C_0^2}{16}[\ln_+^2(0.0042\,N)-2.41]\ge\frac{C_0^2}{16}[\ln_+^2(0.0041\,N)-2.41]$; hence C4 (for $N\ge343$ and in fact for all $N$).

*Proof.* Only $0\le g\le e^{-1}$ is used. Let $c_*=\frac12-e^{-1}=0.13212$. Points $(2-s,y)$ of $T_1$ have $y\le\frac12+e^{-1}=1-c_*$. The
rotations by $\pi/2,\pi,3\pi/2$ about $(\frac12,\frac12)$ are $(x,y)\mapsto(1-y,x),(1-x,1-y),(y,1-x)$, so points of $T_2$ have $x\le1-c_*$, points of
$T_3$ have $x=s-1\le0$, points of $T_4$ have $y=s-1\le0$. Hence none of the $T_i$ meets the open disc $B((1,1),c_*)$, and since $c_*<1$,
$W_O\cap B((1,1),c_*)=[0,1]^2\cap B((1,1),c_*)=((1,1)+(-\infty,0]^2)\cap B((1,1),c_*)$. Scaling by $N$ and translating by $b$: with
$p=N(1,1)+b$ and $r=c_*N$, $A\cap B(p,r)=\mathbb Z^2\cap(p+(-\infty,0]^2)\cap B(p,r)$, a clean corner of convex type
$(-\infty,0]^2=-[0,\infty)^2$ and radius $r$. Corollary 4.1 (with $k\mapsto-k$) gives $\|A\|\ge\frac{C_0^2}{16}[\ln_+^2(0.0318c_*N)-2.41]$, and
$0.0318c_*=0.0042014$. (Also $c_*N\ge45$ iff $N\ge340.6$, so $N\ge343$ meets the stated side condition $r\ge45$, which Corollary 4.1 does
not need.) $W_O$ is bounded and contains $B((\frac12,\frac12),\frac12)$, and for $b=0$, $L_N(W_O)=\|A\|\ge\frac{C_0^2}{32}\ln^2N$ once
$(\ln N-5.50)^2-2.41\ge\frac12\ln^2N$, i.e. $\ln N\ge19.1$. So the conjecture holds for $W_O$. $\square$

Remark. The corner used is a corner of the square, not an extreme point of $\operatorname{conv}W_O$ (whose extreme points are the four spike tips). The
spikes' shape plays no role.

## 6. C6 (one corner) — INVALID as literally stated (missing hypothesis $r\le N$); VALID with it; "in particular" part VALID

**(a) Counterexample to the literal statement.** Take any $N\ge1$, $R=Q_N$, any corner $v$, and any $r>0$. Then $R\setminus Q_N=\emptyset$
avoids $B(v,r)$, but $\|Q_N\|=(\int_{\mathbb T}|\sum_{n<N}e(ns)|\,ds)^2$ is a fixed number while $\frac{C_0^2}{16}[\ln^2(0.0318r)-2.41]\to\infty$ as
$r\to\infty$. Concretely, for $N=1$ ($\|Q_1\|=1$) the claimed inequality fails for every
$r>31.45\exp\big(\sqrt{2.41+16/C_0^2}\big)$, whatever the value of $C_0\in(0,1]$ (with $C_0=4/\pi^2$, the largest value the Dirichlet kernel allows,
this is $r>6.9\cdot10^5$; FFT values $\|Q_2\|=1.62$, $\|Q_8\|=3.35$, $\|Q_{64}\|=7.13$ give thresholds $\approx10^{7},10^{9},10^{13}$).

**(b) Corrected statement (VALID).** If $Q_N\subset R\subset\mathbb Z^2$ is finite and $R\setminus Q_N$ avoids $B(v,r)$ for a corner $v$ of $Q_N$, then
$\|R\|\ge\frac{C_0^2}{16}[\ln_+^2(0.0318\min(r,N))-2.41]$; in particular the stated bound holds when $r\le N$.
*Proof.* The maps $k\mapsto(N-1-k_1,k_2)$, $k\mapsto(k_1,N-1-k_2)$ and their composite are an element of $GL_2(\mathbb Z)$ followed by an
integer translation, hence preserve $\|\cdot\|$ (T1); they are isometries, map $Q_N$ onto itself and permute the corners. So let $v=0$ and
$r':=\min(r,N)$; $R\setminus Q_N$ avoids $B(0,r')$, so $R\cap B(0,r')=Q_N\cap B(0,r')$. A lattice point $k\in[0,\infty)^2$ with $|k|<r'\le N$ has
$0\le k_i<N$, i.e. $k\in Q_N$; hence $R\cap B(0,r')=\mathbb Z^2\cap[0,\infty)^2\cap B(0,r')$, a clean corner of convex type $[0,\infty)^2$ and radius
$r'$ at $p=0$. Apply Corollary 4.1. $\square$

**(c) One-sided lattice statement (VALID).** If $Q_N\subset R\subset[0,CN]^2$, every $k\in R\setminus Q_N$ has $k\ge0$ and some $k_i\ge N$,
so $|k|\ge N$: $R\setminus Q_N$ avoids $B(0,N)$. By (b), $\|R\|\ge\frac{C_0^2}{16}[\ln_+^2(0.0318N)-2.41]\ge\frac{C_0^2}{32}\ln^2N$ for
$\ln N\ge12.3$, with constants independent of $C$. This is $(Q^*_2)$ in the one-sided case.

## 7. C5 (tame planar sets) — VALID (reading "C² arc" as a regular C² arc)

**Lemma 5 (extremality forces admissibility).** Let $W\subset\mathbb R^2$ be bounded, $x_0$ an extreme point of $\operatorname{conv}\bar W$, $U$ an open
neighbourhood of $x_0$ and $C$ a cone with $(x_0+C^\circ)\cap U\subset W$. Then $C$ is admissible.
*Proof.* $C=\overline{C^\circ}$ (each closed convex sector with nonempty interior is the closure of its interior), so for $g\in G:=C\cap S^1$ and
$\delta>0$ with $B(x_0,2\delta)\subset U$, $x_0+\delta g\in\overline{(x_0+C^\circ)\cap U}\subset\bar W$. If $0\in\operatorname{conv}G$, Carathéodory gives
$0=\sum_{j\le3}\lambda_jg_j$ with $g_j\in G$, $\lambda_j\ge0$, $\sum\lambda_j=1$, so $x_0=\sum_j\lambda_j(x_0+\delta g_j)$ is a nontrivial convex combination of
points of $\bar W\setminus\{x_0\}$, contradicting extremality. So $0\notin\operatorname{conv}G$ (compact), and strict separation gives a unit $u$ and
$\delta'>0$ with $u\cdot g\ge\delta'$ on $G$. Choose a primitive $\pi$ with $|\pi/|\pi|-u|<\delta'/2$; then $\pi\cdot x\ge(\delta'/2)|\pi||x|$ on $C$. $\square$

**Lemma 6 (rational caps at a curved boundary piece).** Let $K\subset\mathbb R^2$ be closed convex, $B_0$ an open disc, and $A\subset\partial K\cap B_0$
connected and not contained in a line. Then there is $x_0\in A$ such that for every $\eta>0$ there are a primitive $\pi$ and $h_0>0$ with:
$m:=\min_K\pi\cdot x$ is attained, the cap $K_{h_0}=\{x\in K:\pi\cdot x\le m+h_0\}$ is compact and contained in $B(x_0,\eta)$, and the section
$K\cap\{\pi\cdot x=m+h_0\}$ has positive length.
*Proof.* (1) $\operatorname{int}K\ne\emptyset$, since otherwise $K$, hence $A$, lies in a line. (2) For $x\in\partial K$ let $N(x)\subset S^1$ be the set of
unit inner normals ($u\cdot(y-x)\ge0$ for all $y\in K$): nonempty (supporting line), a closed arc of length $<\pi$ (it is the trace on $S^1$
of a closed convex cone, pointed because $\operatorname{int}K\ne\emptyset$), hence connected; and $\{(x,u):u\in N(x)\}$ is closed. (3)
$N(A):=\bigcup_{x\in A}N(x)$ is connected: if $N(A)=O_1\sqcup O_2$ with $O_i$ nonempty and relatively open, each $N(x)$ lies in one $O_i$; the sets
$A_i=\{x\in A:N(x)\subset O_i\}$ partition $A$, are nonempty, and are closed in $A$ (if $x_n\in A_1$, $x_n\to x\in A$, pick $u_n\in N(x_n)$ and a limit
point $u\in N(x)$; $u\in\overline{O_1}\cap N(A)=O_1$), contradicting connectedness of $A$. (4) $N(A)$ has two points: if $N(A)=\{u\}$, every
$x\in A$ minimizes $u\cdot y$ on $K$, so $A$ lies in a line. Hence $N(A)$ contains a nondegenerate open arc $J_0$. (5) For a unit $u$ let
$F(u)=\{x\in K:u\cdot x=\inf_Ku\cdot y\}$. The set $E$ of $u$ for which $F(u)$ has more than one point is countable: for $u\ne u'$ in $E$, $F(u)\cap F(u')$
has at most one point (two common points would make the two supporting lines equal, forcing $u'=u$, or $u'=-u$ which is excluded by
$\operatorname{int}K\ne\emptyset$). Let $E_n=\{u\in E:|F(u)\cap B(0,n)|\ge1/n\}$. For $u\in E_n$ the sets $F(u)\cap B(0,n)$ are segments in
$\partial K\cap B(0,n)\subset\partial(K\cap\bar B(0,n))$ overlapping pairwise in at most one point, so their total length is at most the perimeter
of the convex set $K\cap\bar B(0,n)$, which is $\le2\pi n$; hence $\#E_n\le2\pi n^2$, and $E=\bigcup_nE_n$ is countable. (6) Pick
$u_0\in J_0\setminus E$. As $u_0\in N(x)$ for some $x\in A$, $F(u_0)=\{x_0\}$ with $x_0\in A$. (7) Every $d\ne0$ in the recession cone of $K$ has
$u_0\cdot d>0$ ($\ge0$ since the infimum is finite; $=0$ would put $x_0+\mathbb R_+d$ into $F(u_0)$), so by compactness $u_0\cdot d\ge\delta|d|$ there,
and for $|u-u_0|<\delta/2$ all sublevel sets $\{x\in K:u\cdot x\le c\}$ have trivial recession cone, i.e. are compact; then $F(u)\neq\emptyset$ is
compact. (8) For each $\eta>0$ there is $\delta''\in(0,\delta/2)$ with $F(u)\subset B(x_0,\eta/2)$ for $|u-u_0|<\delta''$: otherwise take $u_n\to u_0$,
$x_n\in F(u_n)$, $|x_n-x_0|\ge\eta/2$, and $y_n=x_0+\frac\eta2(x_n-x_0)/|x_n-x_0|\in K$; then $u_n\cdot y_n\le u_n\cdot x_0$, and a limit point $y$ satisfies
$y\in K$, $|y-x_0|=\eta/2$, $u_0\cdot y\le u_0\cdot x_0$, i.e. $y\in F(u_0)=\{x_0\}$, absurd. (9) Take a primitive $\pi$ with $|\pi/|\pi|-u_0|<\delta''$.
The caps $K_h$ are compact by (7), decrease as $h\downarrow0$, and $\bigcap_{h>0}K_h=F(\pi/|\pi|)\subset B(x_0,\eta/2)$, so $K_{h_1}\subset B(x_0,\eta)$ for some
$h_1>0$. With $w=\sup_K\pi\cdot x-m\in(0,\infty]$ and $h_0=\min(h_1,w/2)$, the line $\{\pi\cdot x=m+h_0\}$ meets $\operatorname{int}K$ by (F1), so the
section has positive length. $\square$

**Proof of (a).** Let $x_0$ be as in Lemma 6, $d_0=\operatorname{dist}(x_0,\mathbb R^2\setminus B_0)>0$, $\rho_0=d_0/7$, and take $\pi,h_0$ from Lemma 6
with $\eta=\rho_0$. Let $\sigma_0=|K\cap\{\pi\cdot x=m+h_0\}|/|\pi|>0$, $\lambda=\sigma_0/h_0$, $K'=K\cap\bar B(x_0,6\rho_0)$ (compact convex). Since the
minimizers and the cap $K_{h_0}$ lie in $B(x_0,\rho_0)$, $K'$ has the same $\min\pi\cdot x$, the same cap $K'_{h_0}=K_{h_0}$ and the same section at
depth $h_0$. For $N\ge4/(3\rho_0)$ and $b\in\mathbb R^2$ put $R=\mathbb Z^2\cap(NW+b)$, $K'_N=NK'+b$, $p=Nx_0+b$, $\rho=N\rho_0$, $H=Nh_0$. Then the
$\pi$-cap of $K'_N$ of depth $H$ is $NK_{h_0}+b\subset B(p,\rho)$, its section at depth $H$ has lattice length $N\sigma_0$, so its $\lambda$ is the
same $\lambda$, and $B(p,3\rho+4)\subset B(p,6N\rho_0)\subset NB_0+b$. On $B(p,6N\rho_0)$, $K'_N$ and $NK+b$ coincide together with their interiors, so
the hypothesis $\operatorname{int}K\cap B_0\subset W\cap B_0\subset K$ (resp. $B_0\setminus K\subset W\cap B_0\subset B_0\setminus\operatorname{int}K$) gives the
convex (resp. complementary) sandwich of Theorem 3 for $R$ and $K'_N$ on $B(p,3\rho+4)$. Theorem 3 (direction $\pi$) yields
$\|R\|\ge\frac{C_0^2}{16}[\ln_+^2(\lambda\lfloor Nh_0\rfloor)-\ln^2(e+\lambda)]-1\ge\frac{C_0^2}{32}\ln^2N$ for $N\ge N_0(W)$, uniformly in $b$. $\square$

**Proof of (b).** By Lemma 5, $C$ is admissible. Let $B(x_0,r_U)\subset U$, where $U$ is the neighbourhood in which
$(x_0+C^\circ)\cap U\subset W\cap U\subset x_0+C$. For $N>0$, $b\in\mathbb R^2$, $R=\mathbb Z^2\cap(NW+b)$ and $p=Nx_0+b$, cones being dilation invariant,
$\mathbb Z^2\cap(p+C^\circ)\cap B(p,Nr_U)\subset R\cap B(p,Nr_U)\subset p+C$: a clean corner of convex type $C$, radius $Nr_U$. Theorem 4 gives
$\|R\|\ge\frac{C_0^2}{32}\ln^2(Nr_U)-c'(C)\ge\frac{C_0^2}{64}\ln^2N$ for $N\ge N_0(W)$, uniformly in $b$. $\square$

**Proof of (c).** Reading: each arc is $\gamma([0,1])$ for a $C^2$ embedding with $\gamma'\ne0$, and a point common to two distinct arcs is an
endpoint of at least one of them (this covers the strict and the "T-junction" readings). $W=\operatorname{cl}(\operatorname{int}W)$ is compact.
*Case 1: some arc $\Gamma$ has nonzero curvature at a point of its relative interior.* By continuity of the curvature we may pick such a point
$x_1$ that is not an endpoint of any arc; then $x_1$ lies on no other arc, and every other arc, being compact, has positive distance from $x_1$;
the same holds for the parts of $\Gamma$ away from $x_1$ (embedding). In coordinates given by a rigid motion with $x_1=0$ and tangent $e_1$,
$\Gamma$ near $0$ is the graph of $\phi\in C^2(-\delta,\delta)$, $\phi(0)=\phi'(0)=0$, and after a reflection $\phi''>0$ on $(-\delta,\delta)$; so
$\phi\ge0$. Choose $\delta_1<\delta$ so small that $B_0:=B(0,\delta_1)$ satisfies $\partial W\cap B_0=\operatorname{graph}\phi\cap B_0$. Since $\phi$ is
convex with minimum at 0 and $\sqrt{\delta_1^2-x^2}$ decreases in $|x|$, $U^\pm:=\{(x,y)\in B_0:\pm(y-\phi(x))>0\}$ are both connected (each is the
region between two continuous graphs over an interval), and $B_0\setminus\partial W=U^+\sqcup U^-$. A connected set disjoint from $\partial W$ lies in
$\operatorname{int}W$ or in $\mathbb R^2\setminus W$. Not both $U^\pm\subset\operatorname{int}W$ (then $B_0\subset W$ as $W$ is closed, but $0\in\partial W$), and not
both $\subset\mathbb R^2\setminus W$ (then $\operatorname{int}W\cap B_0=\emptyset$, contradicting $0\in W=\operatorname{cl}(\operatorname{int}W)$). Let
$K=\{(x,y):|x|\le\delta_1,\ \phi(x)\le y\le\delta_1+1\}$: closed, convex ($\phi$ convex), $K\cap B_0=U^+\cup(\operatorname{graph}\phi\cap B_0)$,
$\operatorname{int}K\cap B_0=U^+$. If $U^+\subset\operatorname{int}W$ then $W\cap B_0=K\cap B_0$ (convex version of (a)); if $U^-\subset\operatorname{int}W$ then
$W\cap B_0=B_0\setminus\operatorname{int}K$ and $B_0\setminus K=U^-\subset W$ (complementary version). A small arc of $\operatorname{graph}\phi$ around 0 lies in
$\partial K\cap B_0$, is connected, and is not contained in a line ($\phi''>0$). Undo the rigid motion (it maps discs to discs and convex
sets to convex sets; (a) involves the lattice only through $R$) and apply (a).
*Case 2: every arc has zero curvature everywhere.* Then every arc is a segment. Let $x_0$ be an extreme point of $\operatorname{conv}W$; then
$x_0\in W$ and $x_0\notin\operatorname{int}W$, so $x_0\in\partial W$. $x_0$ is in the relative interior of no segment of $W$ (extremality), so it is an
endpoint of every arc containing it; these arcs leave $x_0$ in distinct directions (two arcs with the same direction would share relative-interior
points). For small $\delta$, $\partial W\cap B(x_0,\delta)$ is a union of $s\ge1$ radii, and $B(x_0,\delta)\setminus\partial W$ is a union of $s$ open sectors,
each contained in $\operatorname{int}W$ or in $\mathbb R^2\setminus W$. Since every point of a radius is a limit of points of $\operatorname{int}W$, at least one
adjacent sector is in $\operatorname{int}W$; so $W\cap B(x_0,\delta)$ is the union of the closed sectors lying in $\operatorname{int}W$ (intersected with the disc).
If $s=1$ this would be the whole disc, contradicting $x_0\in\partial W$; so $s\ge2$. Splitting each such closed sector of angle $\ge\pi$ into
two or three closed convex sectors gives a cone $C$ with $(x_0+C^\circ)\cap B(x_0,\delta)\subset W\cap B(x_0,\delta)\subset x_0+C$. Apply (b). $\square$

"Hence the conjecture when $W$ contains a ball": in each case $L_N(W)\ge c\ln^2N$ for $N\ge N_0(W)$ (take $b=0$), with $c=C_0^2/64$ absolute.

## 8. Numerics (evidence only; `code_blindC/`, numpy FFT, single-threaded)

- `calc_lemmas.py`: Lemma 4(A) on $\lambda\in[10^{-3},10^3]$ (403 values incl. $\lambda=e$), $J\le2\cdot10^4$: minimal slack 0.50. Lemma 4(B),
  $q\le39$: minimal slack 0.86. Right-angle chain of Corollary 4.1 for $4<r\le2\cdot10^6$: minimal slacks 0.078 (sum vs. middle) and 0.043
  (middle vs. stated form).
- `wiener_checks.py` (Riemann sums of $|F|$ on oversampled FFT grids; e.g. $\|Q_2\|$ computed as 1.6185 vs. exact $(4/\pi)^2=1.6211$):
  C1 ratio $\le0.27$ on 20 random trials; $\|\psi\|_W=1.000$ for a tent; clean right-angle corners $R=\mathbb Z^2\cap(p+[0,\infty)^2)\cap B(p,r)$,
  $r=24,48,96$: $\|R\|=6.68,9.33,12.87$ and $\|1_R\psi\|=2.23,2.88,3.64$, far above the proved $C_0^2\cdot(0.09,0.33,0.62)$ (any $C_0\le1$);
  $\|\mathbb Z^2\cap(NW_O+b)\|=9.19,12.94,17.98,21.88$ for $N=20,40,80,120$ (vs. $\ln^2N=8.97,13.61,19.20,22.92$) — consistent with
  $\ln^2$ growth, but such ranges cannot separate $\ln^2N$ from slower rates (`NOTE.md` §5), and the stated C4 bound is vacuous for
  $N<1152$ anyway.

## 9. Remarks: interpretations, and what I could not check

**9.1 The general explicit formula in C2.** The stated form $\frac{C_0^2}{16}[\ln^2(\ell_C\gamma'r/(12\kappa))-\ln^2(q+e+\ell_C)]-\varepsilon$ uses
$\ell_C,\gamma',\kappa$, which are not defined in my statement file. Theorem 4 has the same prefactor $C_0^2/16$ and, reading $\ell_C$ as
$\lambda_C$ (lattice length of $C\cap\{\pi\cdot x=1\}$), the same subtracted term $\ln^2(q+e+\ell_C)$; its main term is $\lambda_C\gamma|\pi|r/12$
for $r\ge8+6/(\gamma|\pi|)$. So Theorem 4 implies the stated formula whenever $\gamma'/\kappa\le\gamma|\pi|$, which I cannot check without the
definitions. For the right angle the stated numbers are implied (Corollary 4.1); note $2.41=\ln^2(2+e)$, consistent with $\ell_C=\lambda_C=1$.
The qualitative claim $\|R\|\ge c(C)\ln^2r-c'(C)$, $c(C)>0$, is fully proved, with $c=C_0^2/32$ absolute.

**9.2 C3 "in any primitive lattice direction".** Proved (Theorem 3) with depth measured by $\pi\cdot x$ and the section length in lattice units
(Euclidean length divided by $|\pi|$), discs in the original coordinates. If $\sigma$ meant the Euclidean section length, my proof gives the
bound with $\lambda/|\pi|$ in place of $\lambda$; I did not decide whether the Euclidean reading holds with the stated constants.

**9.3 Complementary type in the right-angle line of C2.** That line carries no $\varepsilon$. For the convex type it is proved exactly as
stated (for all $r$). For the complementary type my bound is the stated one minus 1 (the localiser's norm); the gap between (4.2) and the
stated form grows like $\ln r$, so the $\varepsilon$-free version follows only for $r\ge r_1(C_0)$, and with $C_0$ not explicit I get no
explicit threshold. I read the right-angle line as the $\varepsilon=0$ instance of the general formula; C4 and C6 use only the convex type.

**9.4 Reading of "C² arc" in C5(c).** I assume regular $C^2$ arcs ($\gamma'\ne0$). If singular $C^2$ parametrizations were admitted,
$\partial W$ could be a polygonal line with infinitely many accumulating vertices (e.g. $\partial W_O$ has such a $C^\infty$ parametrization);
Case 2 of the proof then fails and I have no proof in that generality (although $W_O$ itself is covered by C4).

**9.5 Side conditions.** $r\ge r_0(C)$ (C2), $H\ge3$ and $\rho\ge1$ (C3), $r\ge45$ (right angle), $N\ge343$ (C4) are not needed in my proofs;
C6 needs the added hypothesis $r\le N$ (or $\min(r,N)$ in the conclusion). In my proofs the factor $\frac1{16}$ is
$\frac14$ (tent minimum on $\bar B(p,\rho)$) $\times\frac12$ ($\frac1{i+1}\ge\frac1{2i}$) $\times\frac12$ ($\int\ln x/x=\frac12\ln^2$).
