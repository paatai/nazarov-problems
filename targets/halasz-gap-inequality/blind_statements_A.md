Curated by Paata Ivanisvili

# Blind statements A: a Turán-type inequality across a gap in the middle of an interval

Statements only. Prove or refute each of them from this file alone.

## Setting and notation

* $n\ge1$ is an integer, $b_1,\dots,b_n\in\mathbb C$ and $\lambda_1,\dots,\lambda_n\in\mathbb C$ are arbitrary (no separation, no sign condition, repetitions allowed), and
$$f(x)=\sum_{j=1}^n b_j e^{\lambda_j x},\qquad x\in\mathbb R .$$
The important special case is that of real frequencies, $\lambda_j=i\mu_j$ with $\mu_j\in\mathbb R$.
* For $0<a<1$ let $E_a=\{x\in\mathbb R:\ a\le|x|\le1\}=[-1,-a]\cup[a,1]$.
* $|E|$ is the Lebesgue measure of a set $E\subset\mathbb R$.
* "Absolute constant" means a number that does not depend on $n$, $a$, $b_j$, $\lambda_j$, $K$, $J$, $\eta$, $E$.

## Claims

**Theorem 1.** There is an absolute constant $C_1$ such that for all $n\ge1$, all $a\in(0,\frac12]$ and all $f$ as above,
$$|f(0)|\le C_1\,n\,e^{C_1 n a}\max_{x\in E_a}|f(x)| .$$

**Corollary 1** (the normalization of Halász, 1983). For all $n\ge1$, $a\in(0,1]$ and all $f$ as above,
$$|f(0)|\le C_1\,n\,e^{C_1 n a}\max_{a\le|x|\le a+1}|f(x)| ,$$
with the constant $C_1$ of Theorem 1.

**Theorem 2** (values on a lattice with holes). There is an absolute constant $C_2$ with the following property. Let $n\ge1$ and $K\ge 8n$ be integers, let $J\subset\{1,2,\dots,K-8n+2\}$ be any set (possibly empty), and let $f$ be as above. Then
$$|f(0)|\le C_2\sqrt{nK}\;C_2^{\,|J|}\max_{k\in\{1,\dots,K\}\setminus J}\ \max\bigl(|f(k/K)|,\,|f(-k/K)|\bigr).$$

**Corollary 3** (measurable exceptional sets away from the ends). There is an absolute constant $C_3$ such that for all $n\ge1$, all $\eta\in(0,1]$, every measurable set $E\subset[-1+\eta,\,1-\eta]$ and all $f$ as above,
$$|f(0)|\le \frac{C_3\,n}{\sqrt\eta}\exp\Bigl(\frac{C_3\,(1+n|E|)}{\eta}\Bigr)\sup_{x\in[-1,1]\setminus E}|f(x)| .$$

**Proposition 4** (the exponent is of the right order). For every odd $n=2m+1\ge1$, every $a\in(0,1)$ and every $\varepsilon>0$ there is $f$ as above with real frequencies such that
$$|f(0)|\ge(1-\varepsilon)\,T_m\Bigl(\frac{1+a^2}{1-a^2}\Bigr)\max_{x\in E_a}|f(x)|\ \ge\ \frac{1-\varepsilon}2\,e^{(n-1)a}\max_{x\in E_a}|f(x)| ,$$
where $T_m$ is the Chebyshev polynomial of degree $m$. Hence the exponent $C_1na$ in Theorem 1 cannot be replaced by $o(na)$.

## Black boxes

Any theorem published in a refereed journal or a standard monograph may be used, with an exact citation and a check of its hypotheses; for instance Turán-type lemmas for exponential sums or trigonometric polynomials (on arcs or on measurable subsets of the circle), Remez-type inequalities, Nikolskii-type inequalities, and standard facts about Chebyshev polynomials.

## Not claimed

* No value of the constants $C_1,C_2,C_3$ (they are not optimized, and the sharp constant in the exponent is not determined).
* Nothing about the one-sided situation (the value $f(0)$ compared with $\max_{a\le x\le1}|f|$ only), where an exponent of order $n\sqrt a$ is necessary.
* Nothing about measurable exceptional sets $E$ that reach the ends of the interval, and nothing about the maximum of $|f|$ over the whole interval when it is attained near an end; in particular the general case of the question "Turán's lemma with exponent $B(|E|)n$, $B(0+)=0$" is not claimed.
