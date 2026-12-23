Curated by Paata Ivanisvili

# Addendum A2 to `constructor_A.md` (halasz-gap-inequality): an $L^1$ form, small measurable sets, and why holes need a condition

Written 00:20–00:50 PT, 22 December 2026. `constructor_A.md` is unchanged (md5 in `MAIN_READY.txt`). Notation, Lemmas 1–6 and
Theorem 2 are those of `constructor_A.md`; $f(x)=\sum_{j\le n}b_je^{\lambda_jx}$ with complex $b_j,\lambda_j$,
$E_a=[-1,-a]\cup[a,1]$, $C_2=\sqrt{5\beta}$, $\beta=(128e/\pi)^4$.

**Status: PROVED (Theorem 5, Corollary 6, Proposition 7); not audited.**

## Claims

> **Theorem 5** ($L^1$ form). There is an absolute constant $C_5$ such that for all $n\ge1$, $a\in(0,\frac14]$ and all $f$,
> $$|f(0)|\le C_5\,n^{3/2}e^{C_5na}\int_{E_a}|f(x)|\,dx .$$
> Consequently, for $1\le p\le\infty$, $|f(0)|\le2C_5n^{3/2}e^{C_5na}\|f\|_{L^p(E_a)}$.
>
> **Corollary 6** (small measurable sets anywhere). For every $n\ge1$ and every measurable $E\subset[-1,1]$ with $|E|\le\frac1{256n}$:
> $|f(0)|\le4C_2\,n\sup_{[-1,1]\setminus E}|f|$.
>
> **Proposition 7** (some condition on the holes is necessary in Theorem 2). For all integers $q\ge1$ and $K\ge q$ there is an exponential
> sum $f$ with $q$ real frequencies such that $f(0)=q$ and $f(k/K)=0$ for every $k\in\{1,\dots,K\}$ not divisible by $q$. Hence Theorem 2
> fails, for every constant, if the hypothesis $J\subset\{1,\dots,K-8n+2\}$ is dropped (take $n=q$ and $J=\{k\le K:\ q\mid k\}$).

> **Corollary 3′** (a little mass near the ends is allowed). There is an absolute constant $C_3'$ such that for all $n\ge1$, $\eta\in(0,1]$,
> every measurable $E\subset[-1,1]$ with $|E\cap\{x:1-\eta\le|x|\le1\}|\le\frac\eta{64n}$ and all $f$,
> $$|f(0)|\le\frac{C_3'\,n}{\sqrt\eta}\exp\Bigl(\frac{C_3'(1+n|E|)}\eta\Bigr)\sup_{[-1,1]\setminus E}|f| .$$
> (Corollary 3 is the case of measure $0$ near the ends; Corollary 6 is, up to constants, the case $\eta=1$.)

*Proof of Corollary 3′.* Take $K=\lceil16n/\eta\rceil$, $v$ uniform on $[1-\frac\eta2,1]$, $E_+=\{|x|:x\in E\}$ and $J_v=\{1\le k\le K:kv/K\in E_+\}$
as in §4.9 of `constructor_A.md`. (i) For $k>K-8n$ we have $k\ge(1-\frac\eta2)K$ (as $\eta K\ge16n$), so $kv/K\ge(1-\frac\eta2)^2\ge1-\eta$, and
$\mathbb P(k\in J_v)=\frac{2K}{k\eta}|E_+\cap I_k|\le\frac4\eta|E_+\cap[1-\eta,1]|\le\frac4\eta|E\cap\{1-\eta\le|x|\le1\}|$; summing over the $8n$
values $k\in(K-8n,K]$, the probability that $J_v$ meets $(K-8n,K]$ is $\le\frac{32n}\eta\cdot\frac\eta{64n}=\frac12$. (ii) As in §4.9(iii),
$\mathbb E|J_v|\le\frac1\eta+4K|E|$, so $\mathbb P(|J_v|>4(\frac1\eta+4K|E|))\le\frac14$. Hence some $v$ has $J_v\subset\{1,\dots,K-8n\}$ and
$|J_v|\le4(\frac1\eta+4K|E|)\le\frac{4+272n|E|}\eta$. Theorem 2 for $g_v(x)=f(vx)$ gives the claim, with $C_3'=\max(\sqrt{17}C_2,\,272\log C_2)$
(the lattice points $\pm kv/K$, $k\notin J_v$, lie in $[-1,1]\setminus E$). $\square$

## Proof of Theorem 5

Let $K=16n$ and, for $v\in[\frac12,1]$, $J_v=\{k\ge1:\ kv/K<a\}$. Then $\max J_v<aK/v\le2aK\le8n$ (as $a\le\frac14$), so
$J_v\subset\{1,\dots,K-8n+2\}$, and $|J_v|\le2aK=32na$. Apply the construction of §4.7 of `constructor_A.md` to $g_v(x)=f(vx)$ (exponents
$v\lambda_j$; $g_v(0)=f(0)$; even part $c_v(x)=c(vx)$, $c(x)=\frac12(f(x)+f(-x))$). It gives a polynomial $R^{(v)}=\sum_{k\le K}\hat R^{(v)}_kT_k$ with
$$|f(0)|\le\sum_{k\notin J_v}|\hat R^{(v)}_k|\,|c(kv/K)|,\qquad \max_k|\hat R^{(v)}_k|\le\Bigl(\sum_{k\ge1}|\hat R^{(v)}_k|^2\Bigr)^{1/2}\le\sqrt{2(8n-1)\Lambda_{J_v}}\le46\sqrt n\,C_2^{\,32na},$$
by Lemma 2 and Lemma 6(c) ($\Lambda_J\le128(4|J|+1)\beta^{|J|}\le128\cdot(5\beta)^{|J|}$). For $k\notin J_v$, $kv/K\ge a$. Average over $v$
uniform on $[\frac12,1]$:
$$|f(0)|\le46\sqrt n\,C_2^{32na}\cdot2\sum_{k=1}^K\int_{1/2}^1|c(kv/K)|\,\mathbf 1[kv/K\ge a]\,dv
=92\sqrt n\,C_2^{32na}\int_a^1|c(y)|\sum_{k:\,Ky\le k\le2Ky}\frac Kk\,dy ,$$
substituting $y=kv/K$ in each term. For $y\ge a$ there are at most $Ky+1$ integers $k\in[Ky,2Ky]$, each with $K/k\le1/y$; so the inner sum
is $\le K+\frac1y\le16n+\frac1a$. Since $|c(y)|\le\frac12(|f(y)|+|f(-y)|)$, $\int_a^1|c|\le\frac12\int_{E_a}|f|$. Hence
$$|f(0)|\le46\sqrt n\,(16n+a^{-1})\,C_2^{32na}\int_{E_a}|f| .\tag{A2.1}$$
If $a\ge a_n:=\min(\frac1n,\frac14)$, then $a^{-1}\le\max(n,4)\le4n$ and (A2.1) gives $|f(0)|\le920\,n^{3/2}e^{32na\log C_2}\int_{E_a}|f|$. If
$a<a_n$, apply this with $a_n$ in place of $a$ and use $\int_{E_{a_n}}|f|\le\int_{E_a}|f|$ and $na_n\le1$. So $C_5=\max(920C_2^{32},\,32\log C_2)$
works. The $L^p$ statement follows from Hölder's inequality on $E_a$ ($|E_a|\le2$). $\square$

## Proof of Corollary 6

Let $K=16n$, $E_+=\{|x|:x\in E\}$ ($|E_+|\le|E|$) and, for $v\in[\frac12,1]$, $J_v=\{1\le k\le K:\ kv/K\in E_+\}$. For $v$ uniform on
$[\frac12,1]$, $kv/K$ is uniform on $I_k=[\frac k{2K},\frac kK]$, so $\mathbb P(k\in J_v)=\frac{2K}k|E_+\cap I_k|$, and
$$\mathbb E|J_v|=\sum_{k=1}^K\frac{2K}k|E_+\cap I_k|=2K\int_{E_+}\sum_{k:\,y\in I_k}\frac1k\,dy\le2K\int_{E_+}\frac{Ky+1}{\max(Ky,1)}\,dy\le4K|E|=64n|E|\le\tfrac14 ,$$
because $y\in I_k$ forces $Ky\le k\le2Ky$ (at most $Ky+1$ integers $k\ge1$, each $\ge\max(Ky,1)$), and $\frac{Ky+1}{\max(Ky,1)}\le2$. So
$\mathbb P(J_v\neq\emptyset)\le\frac14$ and some $v$ has $J_v=\emptyset$. For this $v$ apply Theorem 2 to $g_v(x)=f(vx)$ with $J=\emptyset$:
the points $\pm kv/K$, $1\le k\le K$, lie in $[-1,1]\setminus E$, and $|f(0)|\le C_2\sqrt{16n^2}\sup_{[-1,1]\setminus E}|f|$. $\square$

## Proof of Proposition 7

Let $f(x)=\sum_{l=0}^{q-1}e^{2\pi ilKx/q}$ (real frequencies $2\pi lK/q$). Then $f(k/K)=\sum_{l=0}^{q-1}e^{2\pi ilk/q}$, which is $q$ if $q\mid k$
and $0$ otherwise; in particular $f(0)=q$. With $n=q$ and $J=\{k\le K: q\mid k\}$, the right side of Theorem 2 vanishes. $\square$

*Remark.* In this example $|f|$ is large between the lattice points, so it is no counterexample to the continuous statements; it shows
that holes which form a subprogression reaching the end of the lattice cannot be handled by any choice of $R$. In Corollary 3 the
random lattice step and the free outer part of the window avoid this resonance. For measurable sets $E$ of measure much larger than
$1/n$ spread over the whole window, every lattice of about $16n$ points per window radius has about $8n|E|$ holes among its last $8n$
points, so the method of `constructor_A.md` does not apply; this is the precise point where the general case of N234 (interior maximum,
arbitrary measurable $E$) and the complex-exponent analogue of the Borwein–Erdélyi pointwise Remez inequality remain open.

## Two further related results (found after `constructor_A.md` was finalized)

1. F. L. Nazarov, Algebra i Analiz 5 (1993), **Proposition 4.4** ("the interpolation Turán lemma", checked in the author's archived draft):
   for exponential polynomials of order $n$ with arbitrary complex exponents, $|p(x)|\le\{A/m_E(x)\}^{n-1}\sup_E|p|$, where $m_E(x)$ is the
   smaller of the two one-sided Hardy–Littlewood maximal densities of $E$ at $x$ (no dependence on the exponents). For $E=E_a$ this gives
   $(A/(1-a))^{n-1}$, which does not tend to $1$ as $a\to0$. Theorem 1 of `constructor_A.md` is the "complete" form of this lemma for
   symmetric sets around $x$: the loss tends to a polynomial factor as $a\to0$ and is $e^{O(na)}$ in general.
2. Encyclopedia of Mathematics, article "Turán theory", item F, attributed to Halász: for $z_1,\dots,z_n\ne0$ and
   $S=[-m_1-n,-m_1-1]\cup[m_2+1,m_2+n]$ there is $k\in S$ with $|g(k)|\ge(\frac n{8e(m+n)})^n|g(0)|$, $g(k)=\sum b_jz_j^k$,
   $m=\max(m_1,m_2)$. This is a two-sided power-sum inequality with $n$ indices on each side and a constant of Turán type; it does not
   give the exponent $O(n\cdot\text{gap}/\text{window})$.

Neither result changes the novelty verdict of §6 of `constructor_A.md`.

## Literature for A2

Theorem 5 at $a\to0$ is a centre Nikolskii inequality in $L^1$; such inequalities with factor $O(n)$ are known (P. Borwein, T. Erdélyi,
Proc. Amer. Math. Soc. 134 (2006), 3243–3246, for $p\in(0,2]$), and the one-sided $L^2$ form $|f(0)|\le cn\|f\|_{L^2[0,1]}$ is due to G. Kós
(Acta Math. Hungar. 119 (2008)), with constants improved by Erdélyi and Denisov. The two-sided form with the factor $e^{Cna}$ for complex
exponents: NEW AS FAR AS WE CAN TELL (same searches as in §6 of `constructor_A.md`). Corollary 6 is a direct consequence of Theorem 2
(low novelty). Proposition 7 is an elementary remark.

## Errata after the audit (added by the recorder, 01:40 PT, 22 December 2026)

The text above is unchanged (md5 of the audited text ead8326b2ca207152d994083cb2ded4e). Required by `audit_hostile_A.md`; no proof changes.

- **F6 (Proposition 7).** Assume q ≥ 2; for q = 1 no lattice point is left. In the last sentence take K ≥ 8q, as Theorem 2 needs K ≥ 8n.
- **F1 ("Two further related results", item 2).** With the usual lattice this theorem of Halász gives |f(0)| ≤ (8e(a+1))^n max_{a≤|x|≤a+1}|f| for all complex exponents; see E1 in Section 11 of `constructor_A.md`.
- **O3 (Corollary 6, optional).** A shorter proof (audit, Section 5) gives more: |f(0)| ≤ √(8n/3) sup_{[−1,1]∖E}|f| for |E| ≤ 1/(32n).
