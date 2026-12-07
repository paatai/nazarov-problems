STATUS: IN PROGRESS (2026-12-07 ~17:15 UTC) — §§0–2 written; §§3–9 being written. Provisional verdicts: C1 VALID, C2 VALID, C3 VALID,
C4 VALID, C5 VALID (regular C² arcs), C6 INVALID as literally stated (needs r ≤ N), VALID with r ≤ N.

# Blind reconstruction C (level 1) — target lattice-lebesgue, claims C1–C6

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
$\ge\sum_{i=s}^J\varphi_a(i)$. Note $as<a\max(1,x_1+1)\le q-1+\lambda/2<q+e+\lambda$. If $s>J$ then $a(J+1)\le as$ and the right side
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
(the number of lattice points per unit of $\pi$-depth; $\lambda_C>0$). Let $R\subset\mathbb Z^2$ be finite with a clean corner of type $C$ and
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
