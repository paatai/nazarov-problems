Curated by Paata Ivanisvili

# N125: the stable non-vanishing hypothesis for HCIZ integrals — obstruction note (constructor A)

**Update, 30 December 2026: (H) is proved.** Theorem Q of `../turan-constant-four-T` (hostile audit VALID; blind reconstruction PROVED, with another proof) is Theorem 4.1 of `paper/turan-canonical-mean` (final, two paper audits): a sum of n exponentials with complex frequencies of modulus at most σ has at most n−1 zeros in every open disc of radius κ(n−1)/σ, κ > 0 absolute. The proof does not use the cumulant bound of Section 3 below; it uses the Borel transform, Laplace's method and the logarithmic convexity of domains of power series. The rest of this note is the state of 22 December.

Written 00:40–01:20 PT, 22 December 2026. **Outcome: no theorem; no counterexample.** This note records what was checked, why the
methods of `targets/halasz-gap-inequality/` (gap inequality, interpolation at Chebyshev points) and of `targets/turan-small-sets/`
(vector zero-counting lemma) do not give the hypothesis, the smallest missing lemma, and numerical evidence.

## 1. The statements

$\mathcal E_n$: $p(z)=\sum_{k=1}^nc_ke^{i\lambda_kz}\not\equiv0$, $c_k,\lambda_k\in\mathbb C$, $|\lambda_k|\le1$.

* **Problem 1** (sheet N125): is there $\delta>0$ with $N_p(D)\le n-2+l$ for every disc $D$ of radius $\delta l$, all $n,l\in\mathbb N$?
* **(H)** (stable non-vanishing; J. Novak, arXiv:2006.04304v1, Conjecture 1.1 and its consequence, and arXiv:2203.10746v1, Theorem 1.2):
  there is $\varepsilon>0$ with $\int_{U(n)}\exp(zn\operatorname{Tr}AUBU^{-1})dU\ne0$ for $|z|\le\varepsilon$ and diagonal $A,B$ with entries of modulus
  $\le1$, for all $n$. By the Harish-Chandra formula (criterion (vi) of the sheet) this is: **no $p\in\mathcal E_n$ has $n$ zeros in a
  closed disc of radius $\varepsilon n$.** (H) implies Problem 1 (sheet, derivation with Tijdeman's bound), and is strictly stronger in form:
  Problem 1 only needs $N_p(D(z_0,r))\le n-1+r/\delta$, while (H) asks for the exact count $n-1$ up to radius $\varepsilon n$.

## 2. Status of (H) in the literature (checked)

Both of Novak's preprints are single "preliminary" versions. In arXiv:2203.10746 the proof is reduced (Theorem 4.8 there) to bounds
$\frac{\xi^d}{d!}\|\Phi^d_{Nk}\|\le R_kN^{-2k}$ for $1\le d\le tN^2$; Theorem 4.9 proves them for $d\le N$; §4.7 ("the Plancherel mechanism")
treats only $d=N+1$ without external fields. In arXiv:2006.04304, §4.3 ("Feynman extension") and Theorem 4.4 use the expansion
$\langle\omega_\alpha\Omega_N^{-1}\omega_\beta\rangle=\sum_{r\le s}(-1/N)^r\vec W^r(\alpha,\beta)+O(N^{-s-1})$ for all $d\le N^2/4$ and then sum the
error terms over $d\le N^2/4$ and $\alpha,\beta\vdash d$; the uniformity of the $O(\cdot)$ in $d,\alpha,\beta$, which is what the sum needs, is
not shown. This is the same gap as in 2022. (Collins–Guionnet–Maurel-Segala, Adv. Math. 222 (2009), Theorem 0.1, treat real couplings
$z\in[-\varepsilon,\varepsilon]$ and prove analyticity of the *limit* free energy; they do not give non-vanishing of $I_N$ for complex $z$
uniformly in $N$.) So (H) is open, and N125 should stay conditional, as on the sheet.

## 3. Reformulation and the smallest missing lemma

Let $X=\mathrm{diag}(x_j)$, $\Lambda=\mathrm{diag}(\lambda_k)$, both traceless after the harmless normalization
$\mathbb E e^{\operatorname{Tr}(XU\Lambda U^*)}=e^{n\bar x\bar\lambda}\,\mathbb E e^{\operatorname{Tr}(X_0U\Lambda_0U^*)}$, and $T=\operatorname{Tr}(X_0U\Lambda_0U^*)$ under Haar
measure. (H) with constant $\varepsilon$ is equivalent (up to the value of $\varepsilon$) to the analyticity of $z\mapsto\log\mathbb Ee^{zT}$ on
$|z|\le1$ whenever $\|X\|\le\varepsilon n$, $\|\Lambda\|\le1$; a sufficient form is the

**Missing lemma (cumulant bound).** There is $C$ such that for all $n$, all traceless diagonal $X,\Lambda$ with $\|X\|\le\rho$,
$\|\Lambda\|\le1$, and all $m\ge2$: $|\kappa_m(T)|\le m!\,n^2\,(C\rho/n)^m$.

Then $\log\mathbb Ee^{zT}=\sum_m\kappa_mz^m/m!$ converges for $|z|<n/(C\rho)$, and (H) holds with $\varepsilon=1/(2C)$. What is known:
$m=2$ exactly ($\kappa_2=\operatorname{Tr}X_0^2\operatorname{Tr}\Lambda_0^2/(n^2-1)$, of size $\le16\rho^2$); fixed $m$, $n\to\infty$: the genus expansion gives the
order $n^{2-m}\rho^m$; $m\le n$ ("stable range"): Novak's Theorem 4.9 (2022) is of this type. For $m>n$ nothing uniform is known.
Concentration of measure on $U(n)$ gives only $\|T-\mathbb ET\|_{\psi_2}\lesssim\rho$, hence $|\kappa_m|\lesssim m!(C\rho)^m$, which proves
non-vanishing only for $\rho\lesssim1$: this is exactly the radius $0.26$ of the sheet's item (i). Even the intermediate radius
$\rho=c\sqrt n$ needs the cumulants beyond the stable range, because the crude bound $m!(C\rho)^m$ already diverges for $\rho>1/C$.

## 4. Why the gap-inequality methods do not apply

1. *Real-line values versus complex zeros.* The lattice/Chebyshev method of `halasz-gap-inequality` bounds values of an exponential sum
   at a real point by values on a symmetric real set. A disc of radius $r$ in $\mathbb C$ can contain $n$ zeros while $|p|$ is large on any
   given segment; and the frequencies of N125 are complex, so the even-part reduction gives $\cosh$-sums whose lattice values are Chebyshev
   polynomials at complex points — the inequality still holds (Theorem 1 there is valid for complex exponents), but it controls sizes, not
   zero counts.
2. *Zero counts from size bounds lose a constant factor.* Any argument "growth bound + Jensen" with the sharp growth
   $\max_{D(z_0,\gamma R)}|p|/\max_{D(z_0,R)}|p|\le\frac{\gamma^n}{\gamma-1}e^{(\gamma+1)R}$ (Balkema–Tijdeman) gives at most
   $(1+\varepsilon)(n-1)+C_\varepsilon r$ zeros in a disc of radius $r$ (this is Tijdeman's bound): the coefficient of $n-1$ is
   $\log\gamma/\log(\gamma-1)>1$. The same is true for the vector zero-counting lemma of `turan-small-sets` (counts $C(s+\Lambda+1)/\theta$).
   The exact count $n-1$ needs an argument of a different nature (Harish-Chandra plus concentration in the known case $l=1$).
3. *Comparison with the Taylor polynomial.* For $|z|\le r\ll n$, $p$ is close to a polynomial of degree $n-1$ only up to a relative error
   $(er/n)^n$, while a polynomial of degree $n-1$ can be as small as $(c/n)^n$ times its maximum on a circle avoiding its zeros; so Rouché's
   theorem gives "at most $n-1$ zeros" only for $r=O(1)$, again the known range.

## 5. Search for a counterexample to (H)

A counterexample would need $p\in\mathcal E_n$ with $n$ zeros in discs of radius $o(n)$. Known examples: $\sum_k e^{i\omega^kz}$ ($\omega$ a primitive
$n$-th root of unity) has its $n$ smallest zeros on a circle of radius $\approx(n!)^{1/n}\sim n/e$; for even $n$ the sheet's item (iii) shows a
zero of order $n-1$ plus one zero at distance $n/2+O(n^{1/3})$, i.e. $n$ zeros in a disc of radius $n/4+O(n^{1/3})$. Both are linear in $n$.
*Numerics* (`code_A/minrad.py`, `code_A/minrad2.py`; argument principle and Taylor coefficients from circle values, 30–40 digits; random
starts and hill climbing over the frequencies and over the shape of the zero set): minimal radii found $1.5708$ ($n=2$, exact value
$\pi/2$), $1.85$ ($n=3$), $2.22$ ($n=4$), $2.61$ ($n=5$), in each case at the roots-of-unity configuration, whose radius is close to
$(n!)^{1/n}$ ($1.82$, $2.21$, $2.61$). No configuration with a smaller radius was found; the search is weak (many random starts failed to
locate any zero in the search window), so this is evidence only. The heuristic cumulant scaling $\kappa_m\approx n^{2-m}\rho^m$ of §3 and
Novak's partial results also support (H).

## 6. Conclusion

No theorem and no counterexample. Smallest missing lemma: the uniform cumulant bound of §3 beyond the stable range $m\le n$ (equivalently,
Novak's bounds for $N<d\le tN^2$). The tools of this wave (real-line gap inequalities, Chebyshev interpolation, zero counting via Jensen)
stop at the known radius $O(1)$ for the exact count $n-1$.
