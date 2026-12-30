Curated by Paata Ivanisvili

# N129, Theorems U and Q of `n129P_blind_reconstruction.md` (Sections 5.4, 5.5): hostile audit

Audited file: md5 d6a018b12a4cbe183b7e5351a0e645e6. Started 29 December 2026, 21:03 PT; this version 21:20 PT.

## Verdicts

| Theorem | Verdict |
|---|---|
| **Theorem U** (arbitrary real h_k, constant 2e, geometric mean of \|p\| over E; 2e is best for every N) | **VALID** |
| **Theorem Q** (arbitrary real h_k, constant 4, sup over E) | **VALID** |

No gap, no wrong constant. Theorem Q can replace Theorem U in the paper (U stays of interest, because its right side is a geometric mean). Section 5 below has a shorter proof of Theorem Q (about 1½ pages, LaTeX): Lemma 8, the parameters s, c, η and the cases m = 2 and m ≥ 3 are not needed, and the last inequality is 4/(πe)^{1/2} = 1.3688 < log 4 = 1.3863. **I wrote this version myself; nobody else has read it.** The proof in the audited file is complete without it.

## 1. Table: step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| U, one factor | the quotient abs(f/f(t₀)) is ≥ min(1, δ(t)/r₀), for r ≠ 1 and r = 1; r₀ = 0; h = 0; h < 0 | correct |
| U, claim m(r) ≤ 2Lr/r₀ | windows disjoint (2r₀ ≤ d); x + r₀ ≤ t₀ ∈ I; both cases α ≤ x, α > x (the second one: q ≤ r₀); 5316 random tests | correct |
| U, integral | r* = βr₀/(2L) ≤ r₀/2; value −1 − log(2L/β) | correct |
| U, best constant | limit ((1 − β/2)2e/β)^N; domination for 0 < h ≤ π | correct |
| Q, μ_F | image of 1_F dt/β under v is Lebesgue measure on [0,1]; reflection: w(v) = w(1−v) | correct |
| Q, Step 1 | see 3(A): t₀ depends on p, μ on E, I, t₀ only; it is the same for all factors; Jensen; one of I₁, I₂ may be a point | correct |
| Q, Step 2 | normalisation; only x₁ can be negative; zeros > 1 are harmless; (5.4); m = 0, 1, with p₀ > 0: (t+p₀)/(1+p₀) ≥ t | correct |
| Q, Step 3 | the bound with e^η for ζ ≤ s and ζ > s; (5.5); p₀ = 0, 0 < p₀ ≤ c, p₀ > c; 144 238 random geometries | correct |
| Q, Lemma 7 | identity: own proof, see 3(B); brute force, error < 5·10⁻⁶; estimate: own derivation; largest quotient X/bound found by optimisation: 0.994 | correct |
| Q, Lemma 8 | R′ = −H, principal value 0, both cases K ≥ τ, K < τ; P concave on [0,1/2]; constants 4K^{1/2}, (4/9)K^{3/2} | correct |
| Q, Step 5 | every printed number in interval arithmetic (30 digits); the two functions of ζ on 4000 subintervals of [0.36, 0.5]: sup ≤ 1.37817 (m = 2, with the bound of Lemma 8 for P), ≤ 1.37567 (m ≥ 3), both < 1.38629 | correct, rigorous |

## 2. Issues

**Fatal: none. To be fixed: none.** Cosmetic, for the paper:
1. Theorem U: add "p ≢ 0" (or exp(−∞) = 0). For p ≢ 0 the function log|p| is integrable over E.
2. Step 3: (5.5) uses on F∖(windows) only log(1/ρ) ≤ 0 ≤ η + log(1/β) + max_j log⁺(…); one clause should say so.
3. Lemma 7: the maximum is taken over all W > 0, so it does no harm if W* > 1. The integral of log M over D is well defined, because M ≥ (v(1−v))^{1/2} on D.
4. The split of I at t₀ in Step 1 is essential and should be stressed. With the arcsine measure of the whole set E the inequality is false: for the Example of Section 6, δ = 0.01, it would give 6.013 ≤ log(4/δ) = 5.991; with the split it is 5.540.

## 3. The points that decide the validity (own derivations)

**(A) Order of the choices, reduction to one factor.** p is given; then t₀ with |p(t₀)| = max_I|p|; then the measure μ = Σq_iμ_{E_i}, which depends only on E, I, t₀. The claim (★) is applied to each factor f_k with the same μ, and f_k(t₀) ≠ 0 for all k. So Σ_k∫log|f_k/f_k(t₀)|dμ is one integral of log|p/p(t₀)| over one probability measure on E. μ depends on p through t₀; this is allowed, since the inequality is proved for one p at a time. Multiple factors and h_k = 0 need no extra argument.

**(B) Lemma 7, identity.** Under ω, s = (v/(1−v))^{1/2} has the law of |S|, S a Cauchy variable, and (v−τ)/(v(1−v))^{1/2} = (1−τ)s − τ/s = g(s). The function g maps the upper half-plane into itself, g(i) = i, and g is odd. So g(S) is again a Cauchy variable, and ω{|v−τ| < R(v(1−v))^{1/2}} = P(|S| < R) = (2/π)arctan R. This agrees with the trigonometric proof in the text. (It also gives ∫log|v−τ|dω = −log 4.)

**(C) A zero x₁ = −p₀ < 0 to the left of J.** Its window still meets J, and (5.4) becomes weaker by p₀. The text gains this back from c/(t+p₀) ≤ (c−p₀)/t for t + p₀ < c, which is p₀(c−p₀−t) ≥ 0, and from t ≥ βv(t): so K₁ = c − p₀. Then ΣK_j = mc − p₀ ≤ mc₀ − p₀(1−mc₀) ≤ mc₀, because mc₀ < 0.53 < 1. I checked the three cases p₀ = 0, p₀ ≤ c, p₀ > c by hand and with random geometries: correct.

**(D) How much room is there?** Direct minimisation of D = ∫log|f/f(t₀)|dμ_F − log(|F|/(4|J|)) over d, ζ, r and F (unions of intervals): for one relevant zero inf D = 0 (h → 0, F short); for m = 2, 3, 4, 5, 8 the smallest values found are 0.263, 0.328, 0.368, 0.396, 0.451; for m = 50, 200, 1000 the sets that I tried gave more than 0.65. So for m ≥ 2 the true margin seems to be about 0.26, and the small margin of Step 5 (0.005) is only a loss of the method. Direct tests of Theorem Q with 840 optimised products (N ≤ 12; h_k zero, negative, equal, up to 60 and more; zeros real or complex; E the worst sublevel sets) gave no quotient above ½ (up to the grid error 3 %), so even ½(4|I|/|E|)^N may be true; this is not proved.

## 4. The question of the sheet; novelty

(1) The sheet asks for the best constant A in sup_I|p| ≤ (A|I|/|E|)^{n−1} sup_E|p| for sums of n exponentials and measurable E. Theorem Q gives A = 4, which is best possible, for the sums that are products of N ≤ n−1 factors a + be^{iht}. For products with many different h_k one has n up to 2^N, and the exponent N is much better than n−1. For sums with few terms that do not factor into few binomials (for instance 1 + z + z⁵, z = e^{it}) the exponent N is worse than n−1. General sums with n ≥ 3 terms stay open.
(2) A short search (Remez, Turán–Nazarov, products of binomials) found only results for algebraic and trigonometric polynomials (Remez; Erdélyi; Nazarov; Tikhonov–Yuditskii, one frequency) and Nazarov's inequality with the exponent n−1 and a large constant. I found no inequality for products with arbitrary frequencies. This was a search of a few minutes, not a proof of novelty.

## 5. A self-contained, shorter proof of Theorem Q (LaTeX, compiled, about 1½ pages)

What differs from the audited text: (i) the identity of Lemma 7 is proved with the Cauchy law, and this gives ∫log|v−τ|dω = −log 4 as well; (ii) for m ≥ 2 the function log(sin(πr₀/d)/sin(πδ/d)) is bounded by an average of the functions log⁺(K/δ) over a probability measure λ in K. This replaces the cut at s = 0.36 with the loss η. Then Lemma 7 alone is enough for all m ≥ 2; Lemma 8 and the two cases of Step 5 disappear. Used from outside: Jensen's inequality, the harmonic measure of the half-plane, and the partial fractions of the cotangent.

Checks of this version: written out and read twice; `short_proof_check.py` compares the three links ∫log(1/ρ)dμ_F − log(1/β) ≤ ∫X(K)dλ(K) ≤ bound on 1048 random configurations (no violation; largest value of the bound 1.32296); the last inequality was verified in interval arithmetic on 5000 subintervals of [0, 1/2]. **A second reader should go through it before it is printed.**

```latex
\begin{theorem}\label{t:Q}
Let $p(t)=\prod_{k=1}^N(a_k+b_ke^{ih_kt})$ with $a_k,b_k\in\mathbb C$ and arbitrary $h_k\in\mathbb R$. For every bounded interval $I$ and every measurable $E\subset I$ with $|E|>0$
\[
\sup_I|p|\le\Bigl(\frac{4|I|}{|E|}\Bigr)^N\sup_E|p| .
\]
\end{theorem}

Let $\omega$ be the arcsine law, $d\omega=w\,dv$, $w(v)=\frac1{\pi\sqrt{v(1-v)}}$, $0<v<1$. It is the image of $\frac{d\theta}\pi$ on $(0,\pi)$ under $v=\sin^2\frac\theta2$, and then $\sqrt{v(1-v)}=\frac12\sin\theta$.

\begin{lemma}\label{l:arc}
Let $0\le\tau\le1$. \textup{(a)} $\omega\{v:|v-\tau|<R\sqrt{v(1-v)}\}=\frac2\pi\arctan R$ for $R>0$. \textup{(b)} $\int\log|v-\tau|\,d\omega(v)=-\log4$. \textup{(c)} If $v_1,\dots,v_m\in[0,1]$, $K_1,\dots,K_m\ge0$ and $\kappa=\sum_jK_j$, then $\int\max_j\log^+\frac{K_j}{|v-v_j|}\,d\omega(v)\le\bigl(\frac{32\kappa}{\pi e}\bigr)^{1/2}$.
\end{lemma}

\begin{proof}
(a) Let $S$ have the Cauchy law $\frac{dx}{\pi(1+x^2)}$. Under $\omega$ the variable $s=\tan\frac\theta2$ has the law of $|S|$. As $v=\frac{s^2}{1+s^2}$, we have $\frac{v-\tau}{\sqrt{v(1-v)}}=g(s)$ with $g(z)=(1-\tau)z-\frac\tau z$. The function $g$ maps the upper half-plane into itself and $g(i)=i$; since the Cauchy law is the harmonic measure at $i$, $g(S)$ has the Cauchy law. As $g$ is odd, $|g(s)|$ has the law of $|S|$. This is (a).

(b) By (a) $\log\frac{|v-\tau|}{\sqrt{v(1-v)}}$ has the law of $\log|S|$, whose mean is $0$, because $S$ and $1/S$ have the same law. And $\int\log\sqrt{v(1-v)}\,d\omega=\frac1\pi\int_0^\pi\log\frac{\sin\theta}2\,d\theta=-\log4$.

(c) Let $M(v)=\max_jK_j\sqrt{v(1-v)}/|v-v_j|$, $D=\{v:\max_jK_j/|v-v_j|>1\}$ and $W=\omega(D)$; we may assume $W>0$. By (a) $\omega\{M>y\}\le\sum_j\frac2\pi\arctan\frac{K_j}y\le\frac Ay$ with $A=\frac{2\kappa}\pi$. So
\[
\int_D\log M\,d\omega\le W\log\frac AW+\int\log^+\frac{MW}A\,d\omega\le W\log\frac AW+\int_{A/W}^\infty\frac{A\,dy}{y^2}=W\log\frac AW+W .
\]
In the variable $\theta$ the set $D$ has the measure $\pi W$, and $\log\frac2{\sin\theta}$ is symmetric about $\frac\pi2$ and decreases on $(0,\frac\pi2]$. Since $\sin W\alpha\ge W\sin\alpha$ for $0\le\alpha\le\frac\pi2$ and $0\le W\le1$,
\[
\int_D\log\frac1{\sqrt{v(1-v)}}\,d\omega\le\frac2\pi\int_0^{\pi W/2}\log\frac2{\sin\theta}\,d\theta\le W\int_0^1\log\frac2{W\sin(\pi x/2)}\,dx=W\log\frac4W .
\]
The integral in (c) is the sum of the two left sides. So it is at most $W\bigl(\log\frac{8e\kappa}\pi-2\log W\bigr)$, and the maximum of this function of $W>0$ is $2\bigl(\frac{8\kappa}{\pi e}\bigr)^{1/2}$.
\end{proof}

For a bounded measurable $F\subset\mathbb R$ with $\beta=|F|>0$ let
\[
V(t)=\frac{|F\cap(-\infty,t)|}\beta,\qquad d\mu_F(t)=\frac1\beta\,w(V(t))\,\mathbf 1_F(t)\,dt .
\]
Then $|V(s)-V(t)|\le|s-t|/\beta$. Since $|\{t\in F:V(t)\le y\}|=\beta y$ for $0\le y\le1$, $\mu_F$ is a probability measure on $F$, and its image under $V$ is $\omega$.

\begin{lemma}\label{l:one}
Let $J$ be a compact interval, $t_0$ an \emph{end point} of $J$, $F\subset J$ measurable, $|F|>0$, $f(t)=a+be^{iht}$, $h\in\mathbb R$, $f(t_0)\ne0$. Then $\int\log\bigl|\frac f{f(t_0)}\bigr|\,d\mu_F\ge\log\frac{|F|}{4|J|}$.
\end{lemma}
\begin{proof}
By an affine change of variable $J=[0,1]$ and $t_0=1$ (reflections are allowed, since $w(v)=w(1-v)$). So $\beta=|F|\le1$, and we have to show $\int\log\frac1\rho\,d\mu_F\le\log\frac1\beta+\log4$ for $\rho=|f/f(1)|$. This is clear if $|f|$ is constant. Otherwise let $h>0$ (complex conjugation), $d=\frac{2\pi}h$ and $-\frac ab=re^{i\varphi}$, $r>0$. Let $Z=\{t:ht-\varphi\in2\pi\mathbb Z\}$, $\delta(t)=\operatorname{dist}(t,Z)\le\frac d2$ and $r_0=\delta(1)$. Then $|f(t)|^2=|b|^2\bigl((1-r)^2+4r\sin^2\frac{\pi\delta(t)}d\bigr)$. If $r_0=0$, then $\rho\ge1$. Let $r_0>0$. Since $\frac{A+Bs^2}{A+Bs_0^2}\ge\min(1,\frac{s^2}{s_0^2})$ for $A,B\ge0$,
\begin{equation}\label{e:rho}
\rho(t)\ge\min\Bigl(1,\frac{\sin(\pi\delta(t)/d)}{\sin(\pi r_0/d)}\Bigr).
\end{equation}
Let $x_1<\dots<x_m$ be the points $x\in Z$ for which $(x-r_0,x+r_0)$ meets $[0,1]$. These windows are disjoint, because $2r_0\le d$; $\delta(t)=|t-x_j|$ on the $j$-th one, and $\rho\ge1$ on the rest of $[0,1]$. We have $x_1>-r_0$, and $x_m\le1-r_0$, because $|x-1|\ge r_0$ for $x\in Z$, and the windows of the $x\ge1+r_0$ do not meet $[0,1]$. Hence with $q=\max(0,-x_1)<r_0$
\begin{equation}\label{e:geo}
(m-1)d+r_0\le1+q,\qquad\text{and so}\qquad(2m-1)r_0\le1+q .
\end{equation}
Only $x_1$ can be negative. Let $v_j=V(\max(x_j,0))$. For $t\in[0,1]$ we have $|t-x_j|\ge\beta|V(t)-v_j|$ if $x_j\ge0$; if $x_1<0$, then $v_1=0$ and $t\ge\beta V(t)$.

\emph{The case $m\le1$.} If $m=0$, then $\rho\ge1$. Let $m=1$, so $r_0\le1+q$. Then $\rho(t)\ge\beta|V(t)-v_1|$ on $[0,1]$. This is clear where $\rho\ge1$. In the window $\rho(t)\ge|t-x_1|/r_0$, because $\sin$ is concave on $[0,\frac\pi2]$; if $x_1\ge0$, then $r_0\le1$; if $x_1=-q<0$, then $\rho(t)\ge\frac{t+q}{1+q}\ge t\ge\beta V(t)$. So $\int\log\frac1\rho\,d\mu_F\le\log\frac1\beta-\int\log|v-v_1|\,d\omega(v)=\log\frac1\beta+\log4$ by Lemma~\ref{l:arc}(b).

\emph{The case $m\ge2$.} Since $x\cot x=1-2\sum_{k\ge1}\frac{x^2}{k^2\pi^2-x^2}\le1-\frac{x^2}3$ for $0<x<\pi$, we get for $0<\delta<r_0$
\[
\log\frac{\sin(\pi r_0/d)}{\sin(\pi\delta/d)}=\int_\delta^{r_0}\frac\pi d\cot\frac{\pi y}d\,dy\le\int_\delta^{r_0}Q(y)\frac{dy}y=\int\log^+\frac K\delta\,d\lambda(K),\qquad Q(y)=1-\frac{\pi^2y^2}{3d^2},
\]
where $\lambda$ is the probability measure on $(0,r_0]$ with $\lambda([y,r_0])=Q(y)$; note that $Q$ decreases from $1$ to $Q(r_0)>0$. By \eqref{e:rho}, $\log\frac1{\rho(t)}\le\int\max_j\log^+\frac K{|t-x_j|}\,d\lambda(K)$ for $t\in[0,1]$. Fix $K\in(0,r_0]$. Let $K_j=K$ if $x_j\ge0$, and $K_1=\max(K-q,0)$ if $x_1=-q<0$. Then for almost every $t\in F$
\begin{equation}\label{e:shift}
\log^+\frac K{|t-x_j|}\le\log\frac1\beta+\log^+\frac{K_j}{|V(t)-v_j|} .
\end{equation}
This is clear if $x_j\ge0$, because $\beta\le1$. If $x_1=-q<0$, the left side is $0$ unless $t+q<K$, and then $\frac K{t+q}\le\frac{K-q}t\le\frac{K-q}{\beta V(t)}$, because $(K-q)(t+q)-Kt=q(K-q-t)\ge0$. Now Lemma~\ref{l:arc}(c) gives
\[
\int\log\frac1\rho\,d\mu_F\le\log\frac1\beta+\int\Bigl(\frac{32\kappa(K)}{\pi e}\Bigr)^{1/2}d\lambda(K),\qquad\kappa(K)=\sum_jK_j .
\]
\emph{We have $\kappa(K)\le\frac{mK}{1+q}$.} This is clear if $q=0$. If $0<q\le K$, then $\kappa(K)=mK-q$, and $mK\le mr_0\le1+q$ by \eqref{e:geo}, so $(mK-q)(1+q)-mK=q(mK-1-q)\le0$. If $q>K$, then $\kappa(K)=(m-1)K$, and $(2m-1)q<(2m-1)r_0\le1+q$ gives $(m-1)(1+q)\le m$.

Moreover $\int\sqrt K\,d\lambda(K)=\int_0^{r_0}\frac{Q(y)}{2\sqrt y}\,dy=\sqrt{r_0}\,\bigl(1-\frac{\pi^2\zeta^2}{15}\bigr)$ with $\zeta=\frac{r_0}d\in(0,\frac12]$, and by \eqref{e:geo} $\frac{mr_0}{1+q}\le\frac{m\zeta}{m-1+\zeta}\le\frac{2\zeta}{1+\zeta}$. So the last integral is at most
\[
\Bigl(\frac{64}{\pi e}\cdot\frac{\zeta}{1+\zeta}\Bigr)^{1/2}\Bigl(1-\frac{\pi^2\zeta^2}{15}\Bigr)<\Bigl(\frac{16}{\pi e}\Bigr)^{1/2}<\log4 .
\]
For the first inequality note that $\frac{\pi^2}{15}>0.65$ and $(1-u)^2\le(1+u)^{-2}$ for $0\le u<1$; so it is enough that $G(\zeta)=(1+\zeta)(1+0.65\,\zeta^2)^2-4\zeta>0$ on $[0,\frac12]$. Here $G'$ is increasing, $G'(\frac12)<-0.38$ and $G(\frac12)>0.027$. The second one holds because $\pi e>8.5>(4/\log4)^2=8.32\dots$.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{t:Q}]
Let $I$ be compact, $L=|I|$, $\beta=|E|$, and let $|p(t_0)|=\max_I|p|$; we may assume that this is positive. The point $t_0$ divides $I$ into two intervals $I_1$, $I_2$ of lengths $L_1$, $L_2$. Let $E_i=E\cap I_i$, $q_i=|E_i|/\beta$, and $\mu=\sum_{q_i>0}q_i\mu_{E_i}$. This is a probability measure on $E$, and it is the same for all factors $f$ of $p$. By Lemma~\ref{l:one} and by Jensen's inequality
\[
\int\log\Bigl|\frac f{f(t_0)}\Bigr|\,d\mu\ge\sum_{q_i>0}q_i\log\frac{q_i\beta}{4L_i}=\log\frac\beta{4L}-\sum_{q_i>0}q_i\log\frac{L_i}{q_iL}\ge\log\frac\beta{4L}-\log\sum_{q_i>0}\frac{L_i}L\ge\log\frac\beta{4L} .
\]
We add these inequalities over the $N$ factors: $\log\sup_E|p|\ge\int\log|p|\,d\mu\ge\log|p(t_0)|-N\log\frac{4L}\beta$.
\end{proof}
```

For the paper one can add: the constant 4 is best possible (Proposition D: one frequency h → 0, Chebyshev polynomials); and the proof gives log sup_I|p| ≤ N log(4|I|/|E|) + ∫log|p| dμ with the probability measure μ on E, which depends only on E, I and the maximum point t₀.

## 6. Programs (`EX/n129Q_audit_code/`, one core each; outputs in the files *.out)

| Program | Purpose |
|---|---|
| `step5_rigorous.py` | all numbers of Step 5 and both functions of ζ, interval arithmetic |
| `lemmas_check.py` | Lemma 7 (identity, estimate), Lemma 8, Step 3 |
| `star_attack.py` | minimisation of D in (★) over F, d, ζ, r |
| `special_cases.py` | m up to 1000, E close to I, h → 0, r ≠ 1, the Example |
| `theoremQ_direct.py` | direct attack on Theorems Q and U with worst sublevel sets |
| `theoremU_check.py` | (5.3) with exact integration near the zeros. Reason: the grid in `theoremQ_direct.py` gave two small positive values for Theorem U, N = 1 (0.03, 0.06). They come from sets of 30 grid points with one point very near a zero; with exact integration the maximum over 5316 tests is −0.010 |
| `short_proof_check.py` | Section 5 above |

Not checked: Sections 1–4, 5.1–5.3, 6, 7 of the audited file (audited before), except that Proposition D is used for "best possible".
