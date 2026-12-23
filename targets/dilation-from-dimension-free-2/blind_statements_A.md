Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): from the dimension-free dilation inequality to the sharp one in a fixed dimension

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Definitions

- $\operatorname{mes}$ is one-dimensional Lebesgue measure on a segment, $|\cdot|$ is $n$-dimensional Lebesgue measure on $\mathbb R^n$. Throughout $\delta\in(0,1)$ is fixed.
- A probability measure $\nu$ on $\mathbb R^n$ is *log-concave* if it is a point mass or is carried by an affine subspace $E$ and has there a density (with respect to Lebesgue measure on $E$) of the form $e^{-V}$ with a convex function $V:E\to(-\infty,\infty]$. "$\nu$ is a measure on $K$" means $\nu(K)=1$. A measure is *log-affine on a segment* if its density there is proportional to $e^{sx}$ for some $s\in\mathbb R$ ($x$ = arc length).
- For an open convex set $K\subset\mathbb R^n$ and a Borel set $A\subset K$ let
$$A_\delta=\{x\in A:\ \operatorname{mes}(A\cap\Delta)\ge(1-\delta)\operatorname{mes}(\Delta)\ \text{for every segment }\Delta\subset K\text{ with }x\in\Delta\}.$$

*Known theorems (may be used, but only where a statement says so).*

(LC) [Nazarov, Sodin, Volberg] $\nu(A)\ge\nu(A_\delta)^\delta$ for every open convex $K\subset\mathbb R^n$, every $n$, every Borel $A\subset K$ and every log-concave $\nu$ on $K$. For normalized volume on a convex body this is $|A|\ge|A_\delta|^\delta|K|^{1-\delta}$ (1.1).

(SD) [Bobkov, Nazarov] $|A|^{1/n}\ge\delta|A_\delta|^{1/n}+(1-\delta)|K|^{1/n}$ for bounded $K\subset\mathbb R^n$ with $|A_\delta|>0$ (1.3).

(FG) [Fradelizi, Guédon 2004, Theorem 2, case $s=0$] Let $K\subset\mathbb R^n$ be compact and convex, $f:K\to\mathbb R$ upper semicontinuous, $P_f\neq\emptyset$ the set of log-concave probability measures $\lambda$ on $K$ with $\int f\,d\lambda\ge0$, and $\Phi$ a convex upper semicontinuous function on the set of all Borel probability measures on $K$ (weak topology). Then $\sup_{P_f}\Phi$ is attained at a point mass $\delta_x$ with $f(x)\ge0$ or at a log-affine probability measure $\lambda$ on a segment in $K$ with $\int f\,d\lambda=0$.

## 2. Statements

**Theorem 1.** Let $n\ge1$.

(a) For every $u\in(0,1)$ and $\varepsilon>0$ there are Borel sets $D\subset A\subset(0,1)^n$ with $|D|=u$ and $|A|\le u^\delta+\varepsilon$ such that $\nu(A)\ge\nu(D)^\delta$ for **every** log-concave probability measure $\nu$ on $(0,1)^n$.

(b) For every bounded open convex set $K\subset\mathbb R^n$, $K\ne\emptyset$, and every $\eta>0$ there are Borel sets $D\subset A\subset K$ with $|D|>0$ and $|A|\le\eta|K|$ such that $\nu(A)\ge\nu(D)^\delta$ for every log-concave probability measure $\nu$ on $K$.

**Theorem 2.** For an open convex set $K\subset\mathbb R^n$ ($n\ge1$ arbitrary) and a Borel set $A\subset K$, $B=K\setminus A$, let $A^\sharp$ be the set of all $x\in A$ such that
$$\nu\bigl(B\cap[y,x)\bigr)+\nu\bigl([x,z]\bigr)^\delta\le1\qquad\text{for all }y,z\in K\text{ with }x\in[y,z]\text{ and all log-concave probability measures }\nu\text{ on }[y,z].$$
Then, for all $n$, $K$, $A$:

1. $A_\delta\subset A^\sharp\subset A$. (Here (LC) may be used.)
2. If $\phi$ is an affine bijection of $\mathbb R^n$, then $\phi(A)^\sharp$, computed in $\phi(K)$, equals $\phi(A^\sharp)$.
3. If $A\subset A'\subset K$, then $A^\sharp\subset A'^\sharp$.
4. If $K'\subset K$ is open and convex, then $A^\sharp\cap K'\subset(A\cap K')^\sharp$, where the right side is computed in $K'$.
5. If $P:\mathbb R^N\to\mathbb R^n$ is affine and $\tilde K\subset\mathbb R^N$ is open and convex with $P(\tilde K)\subset K$, then $\tilde K\cap P^{-1}(A^\sharp)\subset(\tilde K\cap P^{-1}(A))^\sharp$, where the right side is computed in $\tilde K$.
6. $A^\sharp$ is universally measurable, and $\nu(A)\ge\nu(A^\sharp)^\delta$ for every log-concave probability measure $\nu$ on $K$.
7. For every $n$, $u\in(0,1)$ and $\varepsilon>0$ there is a Borel set $A\subset(0,1)^n$ with $|A^\sharp|\ge u$ and $|A|\le u^\delta+\varepsilon$. For every bounded open convex $K\ne\emptyset$ in $\mathbb R^n$ and every $\eta>0$ there is a Borel set $A\subset K$ with $|A^\sharp|>0$ and $|A|\le\eta|K|$.

**Proposition 3.** Let $A\mapsto A^\flat$ be an operation defined for all bounded open intervals $K$ and all Borel sets $A\subset K$, with measurable values $A^\flat\subset A$, such that 3 and 4 hold (for intervals) with $\flat$ in place of $\sharp$, and

(E) if $K=(y,z)$, $x\in A^\flat$ and $[x,z)\subset A$, then for every $z'>z$ the set $[x,z')$ is contained in $(A\cup[z,z'))^\flat$, computed in $(y,z')$; and the mirror image of this property holds.

If $|A|\ge|A^\flat|^\delta|K|^{1-\delta}$ for all bounded open intervals $K$ and all Borel $A\subset K$, then $A^\flat\subset A_\delta$ for all $K$ and $A$. (The operation $A\mapsto A_\delta$ has the property (E).)

**Corollary 5.** (The numbering follows the constructor's report; there is no Statement 4 here.) Let $A\mapsto A^\flat$ be an operation defined for all $n\ge1$, all open convex $K\subset\mathbb R^n$ and all Borel sets $A\subset K$, with universally measurable values $A^\flat\subset A$, that has the properties 3, 4 and 5 of Theorem 2 (with $\flat$ in place of $\sharp$). Suppose that for bounded open intervals it has the property (E) and satisfies $|A|\ge|A^\flat|^\delta|K|^{1-\delta}$. Then it satisfies (LC) and (SD), with $A^\flat$ in place of $A_\delta$, in all dimensions. (Here (LC) and (SD) for $A_\delta$ may be used.)

**Proposition 6.** Let $A\mapsto A^\flat$ be as in Proposition 3. If $A^\flat\ne\emptyset$, then $|K\setminus A|\le\delta\,|K\setminus A^\flat|$, which is (SD) for $n=1$ with $A^\flat$ in place of $A_\delta$. (Here neither (LC) nor (SD) may be used.)

## 3. Remarks on the statements

- By (LC) every triple $(K,A,A_\delta)$ satisfies the condition "$\nu(A)\ge\nu(D)^\delta$ for every log-concave $\nu$ on $K$" with $D=A_\delta$, and with $\nu$ = normalized volume this condition gives $|A|\ge|D|^\delta|K|^{1-\delta}$; so the bound $u^\delta$ in Theorem 1(a) cannot be lowered.
- (SD) with $D$ in place of $A_\delta$ would give $|A|\ge(\delta u^{1/n}+1-\delta)^n>u^\delta$ in Theorem 1(a), and $|A|\ge(1-\delta)^n|K|$ in Theorem 1(b).

## 4. What is not claimed

- It is not claimed that $D\subset A_\delta$ in Theorem 1; by (SD) this is impossible for small $\varepsilon$ and $\eta$.
- It is not claimed that (SD) cannot be derived from (LC) in every sense. Theorem 2 concerns arguments that use about $A\mapsto A_\delta$ only the properties 2--6; Corollary 5 and Proposition 6 show that (SD) does follow if (E) may be used as well.
- The proof of Corollary 5 may go through the known theorem (SD). A direct derivation for $n\ge2$ is not claimed.
