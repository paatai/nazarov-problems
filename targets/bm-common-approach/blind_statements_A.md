Curated by Paata Ivanisvili

# Blind statements (N150, target `bm-common-approach`)

Definitions, hypotheses and conclusions only. Please prove or refute each statement from scratch, without consulting any other file of this folder or of the folders `beurling-malliavin-common-method`, `beurling-malliavin-real-variable`.

## Definitions
* $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$; the spectrum of $f\in L^2(\mathbb R)$ is the support of $\hat f$. If it is compact, $f$ is a.e. equal to the restriction of an entire function, and this representative is meant.
* $dP(x)=\frac{dx}{\pi(1+x^2)}$, $L^1(P)=L^1(\mathbb R,dP)$.
* $\Lambda$ is a locally finite multiset of real numbers; "$f$ vanishes on $\Lambda$": at every $\lambda\in\Lambda$ to order at least its multiplicity; $\#(\Lambda\cap I)$ counts multiplicities.
* A countable family of pairwise disjoint bounded intervals $I$ is *short* if $\sum\frac{|I|^2}{1+\operatorname{dist}(0,I)^2}<\infty$, otherwise *long*. $D^*(\Lambda)$ is the supremum of all $d\ge0$ for which there is a long family with $\#(\Lambda\cap I)\ge d|I|$ for all its members.

## Statements

**A.** Let $\Omega\ge0$ be a Lipschitz function in $L^1(P)$, $D^*(\Lambda)<\sigma<\infty$, $M\ge1$. There is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$ and satisfies $|f(x)|\le(1+|x|)^{-M}e^{-\Omega(x)}$ for all $x\in\mathbb R$.

**H.** Let $F$ be an entire function of exponential type with $\int\log^+|F|\,dP<\infty$, $D^*(\Lambda)<\sigma<\infty$, $M\ge1$. There is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$ and satisfies $|f(x)|\max(1,|F(x)|)\le(1+|x|)^{-M}$ for all $x\in\mathbb R$.

**B.** If $f\in L^2(\mathbb R)$, $f\ne0$, has spectrum in an interval of length $\sigma$ and vanishes on $\Lambda$, then $D^*(\Lambda)\le\sigma$.

**C.** Assume the following statement (H): for every locally finite real multiset $\Lambda$ and every $\sigma>D^*(\Lambda)$ there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$. Then for every Lipschitz $\Omega\ge0$ in $L^1(P)$ and every $\sigma>0$ there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$ and
$|f|\le e^{-\Omega}$ on $\mathbb R$.

**D.** Let $\omega:\mathbb R\to[0,1]$ be an arbitrary function and $\sigma\ge0$. Equivalent are:
(i) for every $\sigma'>\sigma$ there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma']$ and $|f(x)|\le\omega(x)$ for all $x\in\mathbb R$;
(ii) for every $\sigma'>\sigma$ there are $\Lambda$ with $D^*(\Lambda)\le\sigma'$, a Lipschitz function $\ell\ge1$ in $L^1(P)$ and $c>0$ such that for all $x\in\mathbb R$
$$\omega(x)\ge c\,e^{-\ell(x)}\prod_{\lambda\in\Lambda,\ |x-\lambda|<\ell(x)}\frac{|x-\lambda|}{\ell(x)}.$$

**E.** Let $\omega:\mathbb Z\to[0,1]$ and $0\le\sigma<1$. Equivalent are:
(i) for every $\sigma'>\sigma$ there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma']$ and $|f(n)|\le\omega(n)$ for all $n\in\mathbb Z$;
(ii) for every $\sigma'>\sigma$ there is $Z\subset\mathbb Z$ with $D^*(Z)\le\sigma'$, $\omega>0$ on $\mathbb Z\setminus Z$ and $\sum_{n\in\mathbb Z\setminus Z}\frac{\log(1/\omega(n))}{1+n^2}<\infty$.

## Remark on admissible tools
Statement A contains the first Beurling–Malliavin theorem ($\Lambda=\emptyset$) and the hard half of the second one ($\Omega=0$), and B is the easy half; H contains the multiplier theorem ($\Lambda=\emptyset$); what is claimed is a proof of a certain kind. A reconstruction of A and H should use only textbook facts on $H^2$, outer functions and conjugate functions, covering arguments, elementary real analysis and explicit constructions; in particular
no form of the first Beurling–Malliavin theorem, of the multiplier theorem or of the completeness theorem. In C only (H), Jensen's formula and elementary arguments should be used. In D and E statements A and B may be used. If a statement can be reached only with other tools, please say so and still report whether it is true.
