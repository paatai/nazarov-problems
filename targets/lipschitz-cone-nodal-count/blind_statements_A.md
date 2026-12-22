Curated by Paata Ivanisvili

# Statements only (level 1): the boundary doubling index in C^1 domains, dimension d >= 3

## Setting and definitions

Let $d\ge3$. Points of $\mathbb R^d$ are written $y=(y',y_d)$, $y'\in\mathbb R^{d-1}$, $y_d\in\mathbb R$; $B(x,r)$ is the open ball, $B_r=B(0,r)$.
For a Lipschitz function $f:\mathbb R^{d-1}\to\mathbb R$ with $f(0)=0$ put
$$\Omega_f=\{y\in\mathbb R^d:\ |y|<1,\ y_d>f(y')\},\qquad S_f=\{y\in\mathbb R^d:\ |y|<1,\ y_d=f(y')\}.$$
So $\Omega_f$ is a domain, $0\in S_f\subset\partial\Omega_f$, and inside the ball $B_1$ the domain is the region above the graph of $f$.

For $h\in C(\overline{\Omega_f})$, $h\not\equiv0$, harmonic in $\Omega_f$, and for $x\in\overline{\Omega_f}$, $r>0$, let
$$H_h(x,r)=\int_{B(x,r)\cap\Omega_f}h^2\,dy,\qquad N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)}$$
($N_h(x,r)$ is the *doubling index* of $h$ in $B(x,r)$).

**The question behind the statements** (A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, Geom. Funct. Anal. 31 (2021), 1219–1244, remark after Lemma 4). Let $h\not\equiv0$ be harmonic in $\Omega_f$,
continuous on $\overline{\Omega_f}$, and $h=0$ on $S_f$. Is
$$\sup\{N_h(x_0,r):\ x_0\in S_f\cap B_{1/4},\ 0<r<1/16\}<\infty\ ?$$
(It is known that the answer is yes if $\nabla f$ has a Dini modulus of continuity, if $\Omega_f$ is convex, and for $d=2$.)

## Claims

**Theorem 1 ($d=3$).** For every $\varepsilon>0$ there are
- a function $f\in C^1(\mathbb R^2)\cap C^\infty(\mathbb R^2\setminus\{0\})$ with $f(0)=0$, $\nabla f(0)=0$, $\sup|\nabla f|\le\varepsilon$ and $f(y')=0$ for $|y'|\ge\frac12$, and
- a function $h\in C(\overline{\Omega_f})$, $h\not\equiv0$, harmonic in $\Omega_f$, with $h=0$ on $\overline{S_f}$,

such that
$$\lim_{r\to0+}N_h(0,r)=+\infty .$$

**Theorem 2 ($d\ge4$).** For every $d\ge4$ and $\varepsilon>0$ there are $f\in C^1(\mathbb R^{d-1})$ with $f(0)=0$, $\nabla f(0)=0$, $\sup|\nabla f|\le\varepsilon$, of class $C^\infty$ outside the
$(d-3)$-dimensional subspace $\{y_1=y_2=0\}$ of $\mathbb R^{d-1}$, and $h\in C(\overline{\Omega_f})$, $h\not\equiv0$, harmonic in $\Omega_f$, $h=0$ on $\overline{S_f}$, such that $\lim_{r\to0+}N_h(0,r)=+\infty$.

**Corollary 3.** For the functions $h$ of Theorems 1 and 2: for every $K<\infty$ there is $C_K$ with $\sup_{\Omega_f\cap B_r}|h|\le C_Kr^K$ for $0<r<1$. Consequently, for every $d\ge3$:
(a) the answer to the question above is **no**, even if one assumes that the boundary is of class $C^1$, that its Lipschitz constant is as small as we like, and (for $d=3$) that the boundary is $C^\infty$ except at one point;
(b) strong unique continuation at the boundary fails for $C^1$ domains: a nonzero harmonic function that vanishes on an open piece of the boundary of a $C^1$ domain can vanish to infinite order at a point of this piece.

## What may be used without proof

Standard facts only: existence, uniqueness, maximum principle and continuity up to the boundary for the Dirichlet problem in bounded Lipschitz domains; the Lax–Milgram theorem, Sobolev and Caccioppoli
inequalities; spectral theory of the Dirichlet Laplacian on a spherical cap and elementary Sturm–Liouville theory for the associated Legendre equation; Brouwer's fixed point theorem.

## What is not claimed

No rate for $N_h(0,r)\to\infty$, no explicit or optimal modulus of continuity of $\nabla f$ (by the known positive results it cannot be Dini), no explicit constants. Nothing for $d=2$, where the answer
to the question is yes. Nothing about the number of nodal domains of $h$. No claim that such behaviour is typical, or that it can occur at many boundary points at once.
