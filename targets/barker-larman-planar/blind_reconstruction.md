# Blind reconstruction — target barker-larman-planar (N116 = P137-Q5)

**Level 1.** Inputs used: `targets/ROLES.md`; `NOTE.md` sections 1–3 only (source, statement and notation, known results); the
source survey text (`data/pdf/P137.txt`, §7). Not read: `NOTE.md` §§4–6, `constructor_A*.md`, `audit_hostile.md`, `code_A/`.
Disclosure: reading `NOTE.md` from line 1 also displayed the four-line STATUS header above §1 (it states that constructor A has unaudited partial
results and numerical evidence for a counterexample near $\sqrt2B$ and $(2/\sqrt3)B$, with one missing lemma); it contains no proofs and was not used.
Barker–Larman's paper was not consulted; every argument below is reconstructed from the hypotheses.
Scratch code (sanity checks only, never used as proof): `code_blind/checks.py` (runs in a few seconds, one core).

Status: complete. Comparison with the written proofs (`constructor_A*.md`) was **not** performed — reading them is forbidden for this role in this
task — so the verdicts below mean "the stated claim was reconstructed independently, with a complete proof"; agreement of method is for the
coordinator to check.

## Verdicts

| Statement | Verdict | Key idea |
|---|---|---|
| H1 (first variation; $\ker L_\sigma$) | **VALID** | Implicit differentiation of $\sigma_t^{-1}=\mathrm{id}-2\arctan r_t$; $L_\sigma h=0\iff$ the signed measure $\mu=h\,d\theta$ satisfies $\mu\circ\sigma=-\mu$, so $\sigma$ swaps $\mu^\pm$ and preserves $\lvert\mu\rvert$: unique ergodicity of $\sigma^2$ (irrational case); $\lvert\mu\rvert$ lives on $\operatorname{Fix}\sigma^N$ and $\mu=(-1)^N\mu$ on $\operatorname{int}\operatorname{Fix}\sigma^N$ (rational case); explicit twisted push-forward of a bump for $N$ even |
| H2 (equal chords) | **VALID** | Pointwise lemma (any two bodies): $\operatorname{sgn}(r_1-r_2)(\sigma_i\theta)=\operatorname{sgn}(\tilde r_1-\tilde r_2)(\theta)$, because the shorter chord end on $L_\theta$ lies inside the other body and is the far end of the next chord; with equal chords $\tilde r_1-\tilde r_2=-(r_1-r_2)$; the rest is bookkeeping |
| H3 (intersection count) | **VALID** | $\partial K_1\cap\partial K_2\cong Z$; with $m<\infty$ components, $\sigma_1$ rotates the $m$ gaps by $c$, sign alternation forces the orbit length $n$ to be even, $\rho=c'/n$, and $\rho\in(0,\tfrac12)$ excludes $n=2$; so $m\ge n\ge4$. Near $\sec\beta\,B$: $\lvert\rho-\beta/\pi\rvert\le\eta/\pi$ while $\lvert c'/n-p/q\rvert\ge1/(nq)$ ($n$ even, $q$ odd), so $m\ge n\ge\pi/(q\eta)$ |

Interpretation fixed for H1: "$C^1$ family" = $(t,\theta)\mapsto r_{K_t}(\theta)$ jointly $C^1$ (§1.1). Bonus (§4, not requested): an area identity
gives an independent proof of the content of Barker–Larman's Lemma 2 (equal chords and $K_1\ne K_2$ force $\rho(\sigma_{K_1})=p/N$ with $N$ even,
$N\ge4$; irrational or odd-denominator rotation number forces $K_1=K_2$).

## 0. Conventions and basic facts used throughout

Identify $\mathbb R^2=\mathbb C$, $S^1=\mathbb R/2\pi\mathbb Z$ (functions on $S^1$ = $2\pi$-periodic functions on $\mathbb R$; arcs are
oriented counterclockwise). Then $u(\theta)=e^{i\theta}$, $v(\theta)=(\sin\theta,-\cos\theta)=-ie^{i\theta}$ and
$$x(\theta,s)=u(\theta)+s\,v(\theta)=e^{i\theta}(1-is),\qquad |x(\theta,s)|=\sqrt{1+s^2},\quad \arg x(\theta,s)=\theta-\arctan s .$$

**(F0) Exterior points.** Let $|P|>1$, $P=e^{i\psi}/\cos a$ with $a=\arccos(1/|P|)\in(0,\pi/2)$. Then $P\in L_\theta$ iff
$\langle P,u(\theta)\rangle=\cos(\psi-\theta)/\cos a=1$ iff $\theta\equiv\psi\pm a$, and
$e^{i(\psi\pm a)}(1\mp i\tan a)=e^{i(\psi\pm a)}e^{\mp ia}/\cos a=P$, i.e. $P=x(\psi+a,\tan a)=x(\psi-a,-\tan a)$.
So every point outside $B$ lies on exactly two tangent lines, on the positive side ($s>0$) of exactly one of them and on the negative
side of the other; $(\theta,s)\mapsto x(\theta,s)$ is a bijection $S^1\times(0,\infty)\to\mathbb C\setminus B$ (and
$S^1\times(-\infty,0)\to\mathbb C\setminus B$).

**(F1) Chords.** Let $K\in\mathcal K$. Since $u(\theta)\in B\subset\operatorname{int}K$, $K\cap L_\theta=\{x(\theta,s):-\tilde r_K(\theta)\le s\le r_K(\theta)\}$
with $r_K,\tilde r_K>0$. Every point of the relative interior of this segment lies on $[u(\theta),E)$ for one of its endpoints $E$, hence in
$\operatorname{int}K$ (if $a\in\operatorname{int}K$, $b\in K$ then $[a,b)\subset\operatorname{int}K$). So $L_\theta\cap\partial K$ consists of exactly
the two endpoints $\Phi_K(\theta):=x(\theta,r_K(\theta))$ and $\Psi_K(\theta):=x(\theta,-\tilde r_K(\theta))$, and a point $x(\theta,s)$, $s>0$, lies in
$\operatorname{int}K$ iff $s<r_K(\theta)$, in $K$ iff $s\le r_K(\theta)$ (similarly for $s<0$ with $\tilde r_K$).

**(F2) Continuity.** $r_K,\tilde r_K$ are continuous: upper semicontinuity because $K$ is closed; lower semicontinuity because for
$0\le s<r_K(\theta)$ the point $x(\theta,s)$ is in $\operatorname{int}K$ (F1), so $x(\theta',s)\in K$ for $\theta'$ near $\theta$.

**(F3) Boundary parametrizations.** $\Phi_K,\Psi_K:S^1\to\partial K$ are homeomorphisms. Injectivity: (F0) (the positive-side
representation of a point is unique; same for the negative side). Surjectivity: $P\in\partial K$ has $|P|>1$, so $P=x(\theta,s)$ with $s>0$ by (F0), and by
(F1) $s=r_K(\theta)$. Continuity by (F2); a continuous bijection from a compact space onto a Hausdorff space is a homeomorphism.
Consequently $K=\operatorname{conv}\Phi_K(S^1)$ is determined by $r_K$: $K_1=K_2\iff r_{K_1}\equiv r_{K_2}$.

**(F4) The Poncelet map.** With $a=\arctan\tilde r_K(\theta)$: $\Psi_K(\theta)=e^{i\theta}(1+i\tan a)=e^{i(\theta+a)}/\cos a=x(\theta+2a,\tan a)$ by (F0);
this is a point of $\partial K$ on the positive side of $L_{\theta+2a}$, so by (F1) $\Psi_K(\theta)=\Phi_K(\sigma_K\theta)$ with
$\sigma_K(\theta)=\theta+2\arctan\tilde r_K(\theta)$ and $r_K(\sigma_K\theta)=\tilde r_K(\theta)$. Hence $\sigma_K=\Phi_K^{-1}\circ\Psi_K$ is a
homeomorphism of $S^1$. Its lift $\tilde\sigma_K(\theta)=\theta+2\arctan\tilde r_K(\theta)$ is continuous on $\mathbb R$, commutes with $+2\pi$ and is
injective (if $\tilde\sigma_K(a)=\tilde\sigma_K(b)$ then $a=b+2\pi k$ and $\tilde\sigma_K(a)=\tilde\sigma_K(b)+2\pi k$, so $k=0$), hence strictly increasing:
$\sigma_K$ preserves orientation. Symmetrically $\Phi_K(\theta)=x(\theta-2b,-\tan b)$, $b=\arctan r_K(\theta)$, gives
$\sigma_K^{-1}(\theta)=\theta-2\arctan r_K(\theta)$ and $\tilde r_K\circ\sigma_K^{-1}=r_K$. *(Numerical check of $r\circ\sigma=\tilde r$: error $2\cdot10^{-15}$.)*

**(F5) Rotation numbers** (Poincaré; standard, e.g. Katok–Hasselblatt, *Introduction to the Modern Theory of Dynamical Systems*, Ch. 11).
For an orientation-preserving homeomorphism $f$ of $S^1$ with lift $\tilde f$, $\rho(\tilde f)=\lim_n(\tilde f^n(x)-x)/(2\pi n)$ exists and is independent of
$x$; $\rho(f)=\rho(\tilde f)\bmod 1$, $\rho(f^k)=k\rho(f)$. $f$ has a periodic point iff $\rho(f)\in\mathbb Q$; if $\rho(f)=p/N$ in lowest terms then
$\operatorname{Fix}(f^N)\neq\emptyset$ and every periodic point has least period exactly $N$. For $\sigma_K$ we always use the lift $\tilde\sigma_K$:
$2\arctan\tilde r_K$ is continuous with values in $(0,\pi)$, hence in $[\delta,\pi-\delta]$ for some $\delta>0$, so
$$\rho(\sigma_K):=\rho(\tilde\sigma_K)\in[\tfrac{\delta}{2\pi},\tfrac12-\tfrac{\delta}{2\pi}]\subset(0,\tfrac12).$$
In particular $\rho(\sigma_K)\not\equiv 0,\tfrac12 \pmod 1$, and $\sigma_K$ has no periodic point of period $1$ or $2$; if $\rho(\sigma_K)=p/N$ in lowest terms then $N\ge3$.

**(F6) Finitely many permuted arcs.** Let $f$ be an orientation-preserving homeomorphism of $S^1$ with a lift $\tilde f$, and let
$J_0,\dots,J_{m-1}$ ($1\le m<\infty$) be pairwise disjoint open arcs, numbered in counterclockwise cyclic order, which $f$ permutes:
$f(J_k)=J_{\pi(k)}$. Then there is $c\in\mathbb Z$ with $\pi(k)\equiv k+c\pmod m$ for all $k$, and $\rho(\tilde f)=c/m$.
*Proof.* Write $J_k=(a_k,b_k)$ (counterclockwise from $a_k$ to $b_k$). An orientation-preserving homeomorphism maps the arc $(a_k,b_k)$ onto the arc
$(f a_k,f b_k)$, so $f(a_k)=a_{\pi(k)}$; the $a_k$ are distinct (two open arcs with the same initial point intersect). Choose lifts
$\tilde a_0<\tilde a_1<\dots<\tilde a_{m-1}<\tilde a_0+2\pi$ and put $\tilde a_{k+jm}=\tilde a_k+2\pi j$: a strictly increasing enumeration, indexed by
$\mathbb Z$, of all lifts of the $a_k$. $\tilde f$ is an increasing bijection of $\mathbb R$ mapping this set onto itself, hence it shifts indices by a
constant: $\tilde f(\tilde a_k)=\tilde a_{k+c}$. So $\pi(k)\equiv k+c$ and $\tilde f^n(\tilde a_0)=\tilde a_{nc}$, whence
$\rho(\tilde f)=\lim_n(\tilde a_{nc}-\tilde a_0)/(2\pi n)=c/m$ (because $|\tilde a_j-\tilde a_0-2\pi j/m|<2\pi$ for all $j$). $\square$

---

## 1. H1 (first variation and the kernel of $L_\sigma$) — verdict **VALID**

### 1.1 Hypothesis made precise
"$C^1$ family": $K_t\in\mathcal K$ for $|t|<t_0$ and $R(t,\theta):=r_{K_t}(\theta)$ is $C^1$ on $(-t_0,t_0)\times\mathbb R$. Write $r=r_{K_0}$,
$\tilde r=\tilde r_{K_0}$, $\sigma=\sigma_{K_0}$, $h=\partial_tR(0,\cdot)\in C(S^1)$. (Some such joint regularity is needed: $\sigma'$ must exist; if
$\partial K_0$ has a corner, $r_{K_0}$ is not differentiable there.)

### Lemma 1.1 (regularity of the Poncelet map)
If $K\in\mathcal K$ and $r_K\in C^1$, then $\sigma_K$ is a $C^1$ diffeomorphism with $\sigma_K'>0$, $\tilde r_K=r_K\circ\sigma_K\in C^1$, and
$\sigma_K'(\theta)=1/\varphi'(\sigma_K\theta)$ where $\varphi=\sigma_K^{-1}=\mathrm{id}-2\arctan r_K$.

*Proof.* $\varphi$ is $C^1$ and (lift) increasing, so $\varphi'\ge0$; it suffices to show $\varphi'(\theta)\ne0$ for every $\theta$ (then the inverse function
theorem gives the claims). Put $P(\theta)=\Phi_K(\theta)=e^{i\theta}(1-ir(\theta))$, $r=r_K$. Then
$P'(\theta)=e^{i\theta}\big(r+i(1-r')\big)\neq0$ because $r>0$; by (F3) $P$ is an injective regular $C^1$ parametrization of $\partial K$. At a point where
the boundary of a convex body is a regular $C^1$ curve, the tangent line is a supporting line (if a supporting line $H$ at $P(\theta)$ did not contain the
direction $P'(\theta)$, then $P(\theta\pm\tau)=P(\theta)\pm\tau P'(\theta)+o(\tau)$ would lie strictly on both sides of $H$ for small $\tau>0$).
On the other hand $P(\theta)=\Psi_K(\varphi\theta)=e^{i\varphi(\theta)}(1+ir(\theta))$ (because $\tilde r_K\circ\varphi=r_K$, F4), so
$$P'(\theta)=e^{i\varphi}\big(-\varphi' r+i(\varphi'+r')\big).$$
If $\varphi'(\theta)=0$, then $P'(\theta)=ir'(\theta)e^{i\varphi(\theta)}$, a nonzero multiple of $v(\varphi(\theta))$, so the tangent line of $\partial K$ at
$P(\theta)$ would be $L_{\varphi(\theta)}$ (which passes through $P(\theta)$). But $L_{\varphi(\theta)}$ contains $u(\varphi(\theta))\in\operatorname{int}K$, so it is not a
supporting line — contradiction. $\square$

### Proposition 1.2 (first variation). Under 1.1, for every $\theta$: $\partial_t\ell_{K_t}(\theta)|_{t=0}=h(\theta)+h(\sigma\theta)\sigma'(\theta)=:(L_\sigma h)(\theta)$.

*Proof.* Let $\varphi_t(s)=s-2\arctan R(t,s)$ (lift). It is $C^1$ in $(t,s)$, for each $t$ an increasing homeomorphism of $\mathbb R$ with inverse
$\tilde\sigma_{K_t}$ (F4), and $\partial_s\varphi_0=\varphi'>0$ (Lemma 1.1). By the implicit function theorem at $(0,\tilde\sigma(\theta))$ the equation
$\varphi_t(s)=\theta$ has a $C^1$ solution $s(t)$ near $\tilde\sigma(\theta)$ for small $|t|$; by injectivity of $\varphi_t$, $s(t)=\tilde\sigma_{K_t}(\theta)$. Thus
$$\partial_t\tilde\sigma_{K_t}(\theta)\big|_{0}=-\frac{\partial_t\varphi_t(\sigma\theta)|_0}{\varphi'(\sigma\theta)}=\frac{2h(\sigma\theta)}{1+r(\sigma\theta)^2}\,\sigma'(\theta).$$
By (F4) applied to $K_t$, $\ell_{K_t}(\theta)=R(t,\theta)+R(t,\tilde\sigma_{K_t}(\theta))$; the chain rule ($R\in C^1$) gives
$$\partial_t\ell_{K_t}(\theta)|_0=h(\theta)+h(\sigma\theta)+r'(\sigma\theta)\frac{2h(\sigma\theta)\sigma'(\theta)}{1+r(\sigma\theta)^2}
=h(\theta)+h(\sigma\theta)\Big[1+\sigma'(\theta)\big(1-\varphi'(\sigma\theta)\big)\Big]=h(\theta)+h(\sigma\theta)\sigma'(\theta),$$
using $2r'(s)/(1+r(s)^2)=1-\varphi'(s)$ and $\varphi'(\sigma\theta)\sigma'(\theta)=1$. $\square$

*Numerical check* (`code_blind/checks.py`, random smooth convex body, random smooth perturbation, central differences): max deviation
$4\cdot10^{-10}$ against $\max|\partial_t\ell|\approx2.6$.

### 1.3 The kernel of $L_\sigma$
Let $\sigma$ be an orientation-preserving $C^1$ diffeomorphism of $S^1$ ($\sigma'>0$ continuous), $h\in C(S^1)$, $h+(h\circ\sigma)\sigma'=0$, and let
$\mu=h\,d\theta$ (finite signed Borel measure).

**Step 1: $\mu(\sigma A)=-\mu(A)$ for every Borel $A$.** For an arc $[a,b]$ (lift, $a<b\le a+2\pi$), by the substitution rule for the $C^1$ increasing
$\tilde\sigma$: $\mu(\sigma[a,b])=\int_{\tilde\sigma(a)}^{\tilde\sigma(b)}h=\int_a^bh(\tilde\sigma x)\tilde\sigma'(x)dx=-\mu([a,b])$ (for $b=a+2\pi$ this gives
$\mu(S^1)=-\mu(S^1)=0$). Both measures are atomless, so the finite signed measures $A\mapsto\mu(\sigma A)$ and $A\mapsto-\mu(A)$ agree on $S^1$ and on the
intervals $[a,b)\subset[0,2\pi)$, a $\pi$-system generating the Borel sets; the class where they agree is a Dynkin system, so they agree on all Borel
sets ($\pi$–$\lambda$ theorem).

**Step 2: $|\mu|$ is $\sigma$-invariant and $\sigma$ swaps $\mu^\pm$.** Partitions of $\sigma A$ are images of partitions of $A$, so
$|\mu|(\sigma A)=\sup\sum|\mu(\sigma A_i)|=|\mu|(A)$. With $\mu^\pm=\tfrac12(|\mu|\pm\mu)=h^\pm d\theta$: $\mu^+(\sigma A)=\mu^-(A)$, $\mu^-(\sigma A)=\mu^+(A)$.
Hence $\mu^\pm$ are $\sigma^2$-invariant, $\mu^+(S^1)=\mu^-(S^1)$, and for every $k$: $\mu(\sigma^kA)=(-1)^k\mu(A)$, $|\mu|(\sigma^kA)=|\mu|(A)$.

**Step 3: $\rho(\sigma)$ irrational $\Rightarrow h\equiv0$.** $\sigma^2$ is an orientation-preserving homeomorphism with $\rho(\sigma^2)=2\rho(\sigma)$ irrational,
hence uniquely ergodic (standard: Katok–Hasselblatt Ch. 11; sketch: every invariant probability is atomless, gives zero mass to the plateaus of the
Poincaré semiconjugacy $H$ to $R_{2\rho}$ — these are wandering arcs — and pushes forward under $H$ to the unique $R_{2\rho}$-invariant probability,
normalized Lebesgue measure; so it is determined by $\nu(I)=\mathrm{Leb}(H(I))/2\pi$). Let $\nu$ be the invariant probability. If $c:=\mu^+(S^1)>0$, then
$\mu^+=c\nu$ and $\mu^-=c\nu$ (same mass $c$, also $\sigma^2$-invariant), so $\mu^+=\mu^-$; but $\mu^+$ and $\mu^-$ are concentrated on the disjoint sets
$\{h>0\}$, $\{h<0\}$, so $c=\mu^+(\{h>0\})=\mu^-(\{h>0\})=0$, a contradiction. Hence $\mu^\pm=0$, $h=0$ a.e., and $h\equiv0$ by continuity.

**Step 4: $\rho(\sigma)=p/N$ in lowest terms.** Let $F=\operatorname{Fix}(\sigma^N)$, nonempty and closed (F5).

(i) *$h=0$ on $\overline{S^1\setminus F}$.* Let $I$ be a component of $S^1\setminus F$ (an open arc, possibly $S^1$ minus one point). $\sigma^N$ fixes its
endpoints, so $\sigma^N(I)=I$. Let $\tilde\sigma$ be the lift with $\rho(\tilde\sigma)=p/N$, so that $\tilde\sigma^N(\tilde x)=\tilde x+2\pi p$ at every lift of a point of
$F$ (F5). On a lift $(a,b)$ of $I$, $f=\tilde\sigma^N-2\pi p$ is increasing, fixes $a,b$ and has no fixed point in $(a,b)$, so
(intermediate value theorem) $f(x)-x$ has constant sign there, say $>0$. For $x_0\in(a,b)$ the sequence $x_k=f^k(x_0)$, $k\in\mathbb Z$, is strictly
increasing and its limits as $k\to\pm\infty$ are fixed points of $f$ in $[a,b]$, i.e. $b$ and $a$. So $(a,b)=\bigsqcup_{k\in\mathbb Z}[x_k,x_{k+1})$ and,
$|\mu|$ being $\sigma^N$-invariant, all pieces have the same $|\mu|$-mass; as the total is $\le|\mu|(S^1)<\infty$, $|\mu|(I)=0$. Thus $\int_{S^1\setminus F}|h|=0$;
$h$ is continuous and $S^1\setminus F$ open, so $h=0$ on $S^1\setminus F$ and on its closure.

(ii) *On $U=\operatorname{int}F$:* for Borel $A\subset U$, $\sigma^N(A)=A$, so $\mu(A)=\mu(\sigma^NA)=(-1)^N\mu(A)$.

* **$N$ odd:** $\mu(A)=0$ for all Borel $A\subset U$, so $h=0$ on $U$. Then $h=0$ on $(S^1\setminus F)\cup\operatorname{int}F$, whose complement
  $\partial F$ is closed with empty interior; so this set is dense and $h\equiv0$.
* **$N$ even, $\sigma^N\neq\mathrm{id}$ on every nonempty open arc** (i.e. $\operatorname{int}F=\emptyset$): $S^1\setminus F$ is dense, so $h\equiv0$ by (i).
* **$N$ even, $\sigma^N=\mathrm{id}$ on a nonempty open arc $U$:** pick $x\in U$. Its least period is $N$ (F5), so $x,\sigma x,\dots,\sigma^{N-1}x$ are
  distinct; by continuity choose an open arc $U_0\ni x$, $U_0\subset U$, with $U_0,\sigma U_0,\dots,\sigma^{N-1}U_0$ pairwise disjoint. Take
  $g\in C_c(U_0)$, $g\not\equiv0$, and define $h(\sigma^k\eta)=(-1)^kg(\eta)/(\sigma^k)'(\eta)$ for $\eta\in U_0$, $0\le k\le N-1$, and $h=0$ off
  $W=\bigcup_{k<N}\sigma^kU_0$. $h$ is continuous ($g$ has compact support in $U_0$, $(\sigma^k)'>0$ continuous). Check $h(\sigma\theta)\sigma'(\theta)=-h(\theta)$:
  for $\theta=\sigma^k\eta$, $k\le N-2$: $h(\sigma\theta)\sigma'(\theta)=(-1)^{k+1}g(\eta)\sigma'(\sigma^k\eta)/(\sigma^{k+1})'(\eta)=(-1)^{k+1}g(\eta)/(\sigma^k)'(\eta)=-h(\theta)$;
  for $\theta=\sigma^{N-1}\eta$: $\sigma\theta=\sigma^N\eta=\eta$ and $(\sigma^N)'=1$ on the open set $U_0$, so
  $h(\sigma\theta)\sigma'(\theta)=g(\eta)\,(\sigma^N)'(\eta)/(\sigma^{N-1})'(\eta)=g(\eta)/(\sigma^{N-1})'(\eta)=(-1)^{N}\,(-h(\theta))=-h(\theta)$ since $N$ is
  even (this is the only place where evenness enters); off $W$ both sides vanish because $\sigma(W)=W$. So $0\ne h\in\ker L_\sigma$.

Hence: irrational $\rho$ or odd $N$ $\Rightarrow$ $\ker L_\sigma=0$; even $N$ $\Rightarrow$ ($\ker L_\sigma\ne0\iff\sigma^N=\mathrm{id}$ on a nonempty open arc).
(Only Step 1 uses $\sigma\in C^1$; Steps 2–4 use only that $\sigma$ is a homeomorphism with $\mu\circ\sigma=-\mu$.)

### 1.4 The disc $\sec\beta\cdot B$, $\beta\in(0,\pi/2)$
Here $r=\tilde r\equiv\tan\beta$ ($L_\theta$ is at distance $1$ from the centre, so it meets the circle of radius $\sec\beta$ at distance
$\sqrt{\sec^2\beta-1}=\tan\beta$ from $u(\theta)$ on either side), so
$\sigma(\theta)=\theta+2\beta$, $\sigma'\equiv1$, and $L_\sigma h=h+h(\cdot+2\beta)$: $\ker L_\sigma=\{h\in C(S^1):h(\theta+2\beta)=-h(\theta)\}$ verbatim.
Consistency with 1.3 (Fourier: $\hat h(k)(1+e^{2ik\beta})=0$): the kernel is nonzero iff $e^{2ik\beta}=-1$ for some $k$, iff $\beta/\pi=p/N$ in lowest terms with
$N$ even (then $p$ is odd and $\cos(N\theta/2)$ is in the kernel), exactly as predicted since $\sigma^N=\mathrm{id}$.

**Verdict H1: VALID** (with the hypothesis read as in 1.1).

---

## 2. H2 (two bodies with equal chords) — verdict **VALID**

Notation: $r_i=r_{K_i}$, $\tilde r_i=\tilde r_{K_i}$, $\sigma_i=\sigma_{K_i}$, $\Phi_i=\Phi_{K_i}$, $\Psi_i=\Psi_{K_i}$, $d=r_1-r_2$, $Z=\{d=0\}$ (closed by F2).

### Lemma 2.1 (pointwise sign lemma; no hypothesis on the chords)
For all $K_1,K_2\in\mathcal K$, $\theta\in S^1$ and $i\in\{1,2\}$:
$$\operatorname{sgn}(r_1-r_2)(\sigma_i\theta)=\operatorname{sgn}(\tilde r_1-\tilde r_2)(\theta).$$
*Proof.* $\Psi_1(\theta),\Psi_2(\theta)$ lie on the negative side of $L_\theta$ at parameters $-\tilde r_1(\theta),-\tilde r_2(\theta)$.

*Case $\tilde r_1(\theta)<\tilde r_2(\theta)$.* Then $\Psi_1(\theta)$ lies on the open segment $(u(\theta),\Psi_2(\theta))\subset\operatorname{int}K_2$ (F1). By (F4)
$\Psi_1(\theta)=\Phi_1(\sigma_1\theta)=x(\sigma_1\theta,r_1(\sigma_1\theta))$, a point on the positive side of $L_{\sigma_1\theta}$ lying in $\operatorname{int}K_2$, so
by (F1) $r_1(\sigma_1\theta)<r_2(\sigma_1\theta)$. Also $\Psi_2(\theta)\notin K_1$ (it lies on $L_\theta$ beyond the endpoint $\Psi_1(\theta)$ of $K_1\cap L_\theta$), and
$\Psi_2(\theta)=\Phi_2(\sigma_2\theta)=x(\sigma_2\theta,r_2(\sigma_2\theta))$ is on the positive side of $L_{\sigma_2\theta}$ and outside $K_1$, so by (F1)
$r_2(\sigma_2\theta)>r_1(\sigma_2\theta)$. Both signs are $-1=\operatorname{sgn}(\tilde r_1-\tilde r_2)(\theta)$.

*Case $\tilde r_1(\theta)>\tilde r_2(\theta)$:* the same with $K_1,K_2$ interchanged.

*Case $\tilde r_1(\theta)=\tilde r_2(\theta)$:* $\sigma_1\theta=\sigma_2\theta=:\theta'$ and $r_1(\theta')=\tilde r_1(\theta)=\tilde r_2(\theta)=r_2(\theta')$. $\square$

*Numerical check:* 16000 tests on random pairs of smooth convex bodies (no chord condition), 0 violations.

### Proposition 2.2 (H2)
Let $K_1,K_2\in\mathcal K$ with $\ell_{K_1}=\ell_{K_2}=:\ell$. Then $\tilde r_1-\tilde r_2=-(r_1-r_2)=-d$, so Lemma 2.1 gives, for **every** $\theta$ and $i=1,2$,
$$(\star)\qquad \operatorname{sgn}d(\sigma_i\theta)=-\operatorname{sgn}d(\theta).$$
(a) *$Z\neq\emptyset$:* otherwise $d$ is continuous (F2) and nonvanishing on the connected $S^1$, hence of constant sign, contradicting $(\star)$.
(b) *Invariance:* by $(\star)$, $d(\theta)=0\iff d(\sigma_i\theta)=0$, i.e. $\sigma_i^{-1}(Z)=Z$, equivalently $\sigma_i(Z)=Z=\sigma_i^{-1}(Z)$; also
$\sigma_i(S^1\setminus Z)=S^1\setminus Z$.
(c) *$\sigma_1=\sigma_2$ on $Z$:* for $\theta\in Z$, $\tilde r_1(\theta)=\ell(\theta)-r_1(\theta)=\tilde r_2(\theta)$, so $\sigma_1\theta=\theta+2\arctan\tilde r_1(\theta)=\sigma_2\theta$
(same identity for the lifts); likewise $\sigma_1^{-1}\theta=\theta-2\arctan r_1(\theta)=\sigma_2^{-1}\theta$.
(d) *Sign alternation off $Z$:* this is $(\star)$ for $\theta\notin Z$, for $\sigma_1$ and for $\sigma_2$ (and, applied at $\sigma_i^{-1}\theta$, also for $\sigma_i^{-1}$).
(e) *$\rho(\sigma_1)=\rho(\sigma_2)$:* fix $\theta_0\in Z$ and a lift $\tilde\theta_0$. By (b), (c) and induction, $\tilde\sigma_1^n(\tilde\theta_0)=\tilde\sigma_2^n(\tilde\theta_0)$ for
all $n\ge0$ (the iterates stay over $Z$, where the lifts $\theta\mapsto\theta+2\arctan\tilde r_i(\theta)$ coincide). By (F5),
$\rho(\tilde\sigma_1)=\lim(\tilde\sigma_1^n\tilde\theta_0-\tilde\theta_0)/2\pi n=\rho(\tilde\sigma_2)$, equality of real numbers in $(0,\tfrac12)$. $\square$

Remarks. (i) None of (a)–(e) uses $K_1\ne K_2$; that hypothesis only says $Z\ne S^1$ (F3). (ii) The proof gives slightly more than stated: $(\star)$
holds on all of $S^1$, for $\sigma_1^{\pm1}$ and $\sigma_2^{\pm1}$, and the whole forward and backward orbits of a point of $Z$ under $\sigma_1$ and $\sigma_2$
coincide. (iii) Comparison with Barker–Larman's Lemma 2 (as summarized in NOTE §3: equal chords and $K\ne M$ imply that Poncelet polygons exist and have an even
number of vertices) — that statement is stronger than H2; an independent proof of it is sketched in §4 below (area identity), but it is **not**
needed for H1–H3.

**Verdict H2: VALID.**

---

## 3. H3 (intersection count) — verdict **VALID**

### Lemma 3.1 ($Z$ is a copy of $\partial K_1\cap\partial K_2$)
For any $K_1,K_2\in\mathcal K$: $\Phi_1(Z)=\partial K_1\cap\partial K_2$, and $\Phi_1|_Z$ is a homeomorphism onto it. Hence $Z$ and $\partial K_1\cap\partial K_2$ have the
same number of connected components.
*Proof.* $\theta\in Z\Rightarrow\Phi_1(\theta)=x(\theta,r_1(\theta))=x(\theta,r_2(\theta))=\Phi_2(\theta)\in\partial K_2$. Conversely, if $P\in\partial K_1\cap\partial K_2$ then
$P=\Phi_1(\theta)=\Phi_2(\theta')$ (F3); both are positive-side representations, so $\theta=\theta'$ and $r_1(\theta)=r_2(\theta)$ by (F0). $\Phi_1$ is a
homeomorphism (F3), so is its restriction. $\square$

### Proposition 3.2 (structure when $Z$ has finitely many components)
Let $K_1\neq K_2$ in $\mathcal K$, $\ell_{K_1}=\ell_{K_2}$, and suppose $Z$ has finitely many components, $m$. Then $m\ge1$, $S^1\setminus Z$ has exactly $m$
components $J_0,\dots,J_{m-1}$ (counterclockwise order), $\sigma_1$ permutes them as $J_k\mapsto J_{k+c}$ ($c\in\mathbb Z$, indices mod $m$), and
$$\rho(\sigma_1)=\rho(\sigma_2)=c/m=c'/n\ \text{ in lowest terms, with } n \text{ even},\ n\ge4,\ n\mid m .$$
In particular $m\ge4$.

*Proof.* $m\ge1$ by H2(a), and $Z\ne S^1$ by (F3) since $K_1\ne K_2$. The components of $Z$ are finitely many disjoint points or closed arcs
$C_0,\dots,C_{m-1}$ in cyclic order, and $S^1\setminus Z$ is the disjoint union of the $m$ open gaps between $C_k$ and $C_{k+1}$ (one gap if $m=1$), which are
its components. By H2(b) $\sigma_1$ is a homeomorphism with $\sigma_1(S^1\setminus Z)=S^1\setminus Z$, so it permutes these components; (F6) gives $c$ with
$J_k\mapsto J_{k+c}$ and $\rho(\tilde\sigma_1)=c/m$. On each $J_k$, $d$ is continuous and nonvanishing, so it has a constant sign $\varepsilon_k$; by H2(d)
$\varepsilon_{k+c}=-\varepsilon_k$. Put $g=\gcd(c,m)$ ($=m$ if $c=0$), $n=m/g$, $c'=c/g$; then $\gcd(c',n)=1$, and $jc\equiv0\pmod m$ iff $n\mid j$. Hence
$\varepsilon_0=\varepsilon_{nc}=(-1)^n\varepsilon_0$, so $n$ is even, and then $c'$ is odd. If $n=2$, $\rho(\tilde\sigma_1)=c'/2\in\tfrac12+\mathbb Z$, contradicting
$\rho(\tilde\sigma_1)\in(0,\tfrac12)$ (F5). So $n\ge4$ and $m=gn\ge4$. Finally $\rho(\sigma_2)=\rho(\sigma_1)$ by H2(e). $\square$

### Theorem 3.3 (H3, first part)
If $\ell_{K_1}=\ell_{K_2}$ and $\partial K_1\cap\partial K_2$ has at most $3$ connected components, then $K_1=K_2$.
*Proof.* If $K_1\ne K_2$, then by Lemma 3.1 and H2(a) $Z$ has $m\in\{1,2,3\}$ components, contradicting Proposition 3.2 ($m\ge4$). $\square$

The three cases, unpacked: $m=1$: the single gap would be mapped to itself although $d$ changes sign under $\sigma_1$. $m=3$: gap orbits have length
$1$ or $3$, odd, incompatible with sign alternation. $m=2$: $\sigma_1$ must swap the two gaps, so $\sigma_1^2$ fixes their endpoints and $\sigma_1$ would
have a point of period $\le2$. This is impossible: if $\sigma_1\theta=\theta'$, $\sigma_1\theta'=\theta$, both endpoints $\Phi_1(\theta)\ne\Psi_1(\theta)$ of the chord on
$L_\theta$ would lie on $L_{\theta'}$ (as $\Psi_1(\theta)=\Phi_1(\theta')$, $\Phi_1(\theta)=\Psi_1(\theta')$), forcing $L_{\theta'}=L_\theta$, $\theta'=\theta$, $\Psi_1(\theta)=\Phi_1(\theta)$.
(This is the "no Poncelet digon" fact; it is exactly why the bound is $3$ and not $1$.)

### Theorem 3.4 (H3, second part)
Let $\beta\in(0,\pi/2)$ with $\beta/\pi=p/q$ in lowest terms, $q$ odd. Let $K_1\neq K_2$ in $\mathcal K$, $\ell_{K_1}=\ell_{K_2}$, $\|r_{K_1}-\tan\beta\|_\infty\le\eta$,
$\eta>0$. Then $\partial K_1\cap\partial K_2$ has at least $\pi/(q\eta)$ connected components.

*Proof.* If $Z$ has infinitely many components we are done (Lemma 3.1). Otherwise Proposition 3.2 applies: $\rho(\tilde\sigma_1)=c'/n$ with $n$ even,
$c'$ odd, and the number of components is $m\ge n$.

(i) $|\rho(\tilde\sigma_1)-\beta/\pi|\le\eta/\pi$. Indeed $\|\tilde r_1-\tan\beta\|_\infty=\|r_1\circ\sigma_1-\tan\beta\|_\infty\le\eta$ ($\sigma_1$ is a bijection), and
$|\arctan y-\arctan z|\le|y-z|$, $\beta=\arctan\tan\beta$; so $|\tilde\sigma_1(\theta)-\theta-2\beta|\le2\eta$ for all $\theta$. Summing along an orbit,
$|\tilde\sigma_1^k(\theta)-\theta-2k\beta|\le2k\eta$; divide by $2\pi k$ and let $k\to\infty$.

(ii) $|c'/n-p/q|\ge1/(nq)$: $c'/n-p/q=(c'q-pn)/(nq)$, where $c'q$ is odd (product of odd numbers) and $pn$ is even, so the integer numerator is odd,
hence nonzero.

Therefore $1/(nq)\le\eta/\pi$, i.e. $n\ge\pi/(q\eta)$, and $m\ge n\ge\pi/(q\eta)$. $\square$

Remarks. (a) Only the closeness of $K_1$ to $\sec\beta\cdot B$ is used; "$q$ odd" enters only in (ii) (for $q$ even, $\rho(\sigma_1)=p/q$ is not excluded —
consistent with H1, where even denominators are exactly where $\ker L_\sigma$ can be nonzero). (b) Using $|\arctan y-\arctan z|\le|y-z|/(1+\xi^2)$ with
$\xi\ge\tan\beta-\eta$ one gets the slightly stronger $m\ge\pi\,(1+(\tan\beta-\eta)^2)/(q\eta)$ for $\eta<\tan\beta$. (c) The bound is informative only
when $\pi/(q\eta)>4$ (otherwise Theorem 3.3 is stronger). (d) By §4 below, the case distinction "finitely/infinitely many components" can be avoided:
$\rho(\sigma_1)=p'/N$ with $N$ even always, and the count is $\ge N\ge\pi/(q\eta)$.

**Verdict H3: VALID** (both parts).

---

## 4. Beyond the requested statements: the area identity (an independent proof of BL Lemma 2's content)

Not needed for H1–H3; recorded because it is short and strengthens H3. Proof level: complete except that the Lipschitz regularity in Lemma 4.1 is
proved in sketch form (standard convex geometry).

### Lemma 4.1 (regularity of $r_K$, sketch)
For $K\in\mathcal K$, $r_K,\tilde r_K$ are Lipschitz and $\sigma_K$ is bi-Lipschitz.
*Sketch.* Take $\varepsilon>0$, $A$ with $(1+\varepsilon)B\subset K\subset AB$. The radial function $\varrho$ of $K$ about $0$ is Lipschitz (standard), and at a.e.
$\psi$ the boundary has a tangent line (= supporting line) making an angle $\gamma\in(0,\pi)$ with the position vector, with $\varrho'/\varrho=\cot\gamma$; since
every supporting line has distance $\varrho\sin\gamma\ge1+\varepsilon$ from $0$, $|\cot\gamma|\le\sqrt{\varrho^2-(1+\varepsilon)^2}/(1+\varepsilon)$. Put
$a(\psi)=\arccos(1/\varrho(\psi))$. By (F0), $\varrho(\psi)e^{i\psi}=\Phi_K(\psi+a)=\Psi_K(\psi-a)$, so $r_K(\psi+a(\psi))=\sqrt{\varrho(\psi)^2-1}$ and
$\sigma_K^{-1}=(\mathrm{id}-a)\circ(\mathrm{id}+a)^{-1}$. A.e. $|a'|=|\cot\gamma|/\sqrt{\varrho^2-1}\le1/(1+\varepsilon)$, so $\mathrm{id}\pm a$ are increasing bi-Lipschitz
homeomorphisms (derivatives in $[\varepsilon/(1+\varepsilon),2]$), and the claims follow ($\tilde r_K=r_K\circ\sigma_K$).

### Lemma 4.2 (area identity)
Let $\ell_{K_1}=\ell_{K_2}$ and let $J$ be a component of $S^1\setminus Z$. Then $\sigma_1(J)=\sigma_2(J)$ is a component of $S^1\setminus Z$ and
$$\int_{\sigma_1J}d\,d\theta=-\int_Jd\,d\theta,\qquad\text{hence}\qquad\int_{\sigma_1J}|d|=\int_J|d|>0 .$$
*Proof.* Let $(a,b)$ be a lift of $J$ ($a<b\le a+2\pi$; the endpoints project into $Z$). By H2(c) $\tilde\sigma_1=\tilde\sigma_2$ at $a$ and $b$, so
$\sigma_1J=\sigma_2J$ (projection of $(\tilde\sigma_1a,\tilde\sigma_1b)$), a component of $S^1\setminus Z$ by H2(b). For $i=1,2$, $\tilde\sigma_i=\mathrm{id}+2\arctan\tilde r_i$ is
Lipschitz and increasing (Lemma 4.1), so the substitution rule and the chain rule for Lipschitz functions give, with $r_i\circ\sigma_i=\tilde r_i$ (F4),
$$\int_{\tilde\sigma_ia}^{\tilde\sigma_ib}r_i(y)\,dy=\int_a^b\tilde r_i(x)\Big(1+\frac{2\tilde r_i'(x)}{1+\tilde r_i(x)^2}\Big)dx=\int_a^b\tilde r_i\,dx+\Big[\log(1+\tilde r_i^2)\Big]_a^b .$$
Subtract the two identities: the limits on the left coincide, $\tilde r_1=\tilde r_2$ at $a,b$ (they lie over $Z$ and $\ell_1=\ell_2$), and $\tilde r_1-\tilde r_2=-d$.
So $\int_{\sigma_1J}d=-\int_Jd$; $d$ has constant (opposite, by $(\star)$) signs on $J$ and $\sigma_1J$, which gives the second identity, and $\int_J|d|>0$ since $d$ is
continuous and nonzero on $J$. $\square$

(This is the integrated, nonlinear form of Step 1 of §1.3, $\mu\circ\sigma=-\mu$; geometrically it is the invariance of $d\theta\,ds$ under the chord map $T_\ell$,
whose Jacobian determinant in $(\theta,r)$ is $-1$: for $w=\ell(\theta)-r$, $\det\begin{pmatrix}1+2\ell'/(1+w^2)&-2/(1+w^2)\\ \ell'&-1\end{pmatrix}=-1$; numerically
$|\det DT+1|\le5\cdot10^{-10}$, and the one-body identity above is checked to $3\cdot10^{-14}$.)

### Corollary 4.3 (BL Lemma 2, reconstructed)
Let $K_1\ne K_2$ in $\mathcal K$ with $\ell_{K_1}=\ell_{K_2}$. Then $\rho(\sigma_1)=\rho(\sigma_2)=p/N$ in lowest terms with $N$ **even**, $N\ge4$; every component
$J$ of $S^1\setminus Z$ satisfies $\sigma_1^NJ=J$, with $J,\sigma_1J,\dots,\sigma_1^{N-1}J$ distinct; and $\partial K_1\cap\partial K_2$ has at least $N$ components.
In particular, if $\rho(\sigma_{K_1})$ is irrational or a fraction with odd denominator, then $\ell_{K_2}=\ell_{K_1}$ forces $K_2=K_1$ (no smoothness needed,
no Denjoy-type exception).
*Proof.* Take a component $J$ of $S^1\setminus Z\ne\emptyset$. All $\sigma_1^kJ$ ($k\in\mathbb Z$) are components, and by Lemma 4.2 applied to each of them
they all have the same mass $\int|d|=\int_J|d|>0$. If they were pairwise distinct (hence disjoint) the total would exceed $\int_{S^1}|d|<\infty$. So
$\sigma_1^kJ=J$ for some $k\ge1$; $\sigma_1^k$ fixes the endpoints of $J$, so $\rho(\sigma_1)=p/N\in\mathbb Q$ and the endpoints have least period $N$ (F5);
hence $\sigma_1^NJ=J$, and $(\star)$ forces $N$ even; $N\ne2$ by (F5), so $N\ge4$. If $\sigma_1^jJ=J$ with $0<j<N$, $\sigma_1^j$ would fix an endpoint,
contradicting least period $N$. Between cyclically consecutive arcs among the $N$ distinct components $\sigma_1^jJ$ there are points of $Z$, and points of $Z$
in different such gaps lie in different components of $Z$; so $Z$ — hence $\partial K_1\cap\partial K_2$ (Lemma 3.1) — has $\ge N$ components. $\rho(\sigma_2)=\rho(\sigma_1)$ by H2(e). $\square$

Consequence for H3(ii): $p'/N\ne p/q$ with $N$ even, $q$ odd gives $N\ge\pi/(q\eta)$ exactly as in Theorem 3.4, now without the finite/infinite case split.

---
