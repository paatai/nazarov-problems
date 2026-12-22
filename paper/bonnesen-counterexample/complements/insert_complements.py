# Curated by Paata Ivanisvili
# Inserts the complements (targets/bonnesen-complements, both checks final and VALID) into the paper.
# usage: insert_complements.py IN.tex OUT.tex
import re, sys

src = open(sys.argv[1]).read()


def rep(old, new, cnt=1):
    global src
    n = src.count(old)
    if n != cnt:
        print("PROBLEM", n, repr(old[:90])); sys.exit(1)
    src = src.replace(old, new)


# ------------------------------------------------------------------ the marked place
a = src.index("%%% ====")
b = src.rindex("%%% ====")
b = src.index("\n", b) + 1
intro = r"""\subsection{Complements}\label{ss:compl}
We add three results that are related to Theorem~\ref{t:main}. The proofs are in Section~\ref{s:compl}. The first result concerns sections and projections of other dimensions.

\begin{theorem}\label{t:lower}
Let $d\ge3$ and $1\le k\le d-1$. There are two convex bodies $K_1,K_2\subset\R^d$ that are not congruent, such that for every $k$-dimensional linear subspace $V$ of $\R^d$
\[
\max_{\xi\in\R^d}\vol_k\big(K_1\cap(V+\xi)\big)=\max_{\xi\in\R^d}\vol_k\big(K_2\cap(V+\xi)\big)\qquad\text{and}\qquad\vol_k(K_1|V)=\vol_k(K_2|V).
\]
\end{theorem}

The bodies depend on $k$. For $k=1$ the theorem is classical: one can take a ball and a body of constant width. For odd $k\ge3$ it follows from \cite[Theorem~2]{NRZ13}, and for even $k$ from Theorem~\ref{t:main}, by a simple argument with bodies of revolution. If maximal sections are replaced by sections through the origin, then there are pairs that work for all $k$ at the same time \cite[Section~2]{RY13}.

The second result shows that in Theorem~\ref{t:main} the boundaries of the two bodies cannot both be real-analytic.

\begin{theorem}\label{t:equator}
Let $d\ge3$, and let $K_1,K_2\subset\R^d$ be bodies of revolution about $\R e$ with boundaries of class $C^\infty$ and of positive curvature, $h_{K_i}(v)=H_i(\ip ve)$. Suppose that $P_{K_1}=P_{K_2}$ on $\bS^{d-1}$ and that $M_{K_1}=M_{K_2}$ in a neighbourhood of $e$. Then there are $\sigma\in\{1,-1\}$ and $c\in\R$ such that the function $H_2(y)-H_1(\sigma y)-cy$ is flat at $y=0$, that is, it vanishes there together with all its derivatives. If both boundaries are real-analytic, then $K_2=\sigma K_1+ce$.
\end{theorem}

For the bodies of Theorem~\ref{t:main} the functions $H_1$ and $H_2$ coincide near $0$, but not everywhere. So flatness at $0$ cannot be replaced by equality in the first statement. By \cite[Theorem~D]{Iv}, quoted in (c) above, the second statement has the following consequence. \emph{Let $K_1$ be a body of revolution, let $K_2$ be a convex body, and let both have real-analytic boundaries of positive curvature. If $M_{K_1}=M_{K_2}$ and $P_{K_1}=P_{K_2}$, then $K_1$ and $K_2$ are congruent.}

The third result concerns pairs with equal central sections in addition, in odd dimensions; see question~(1) in Section~\ref{ss:open}. As before, $A_K(u)=\vol_{d-1}(K\cap u^\perp)$ if $0$ is an interior point of $K$. We write $\nr\cdot k$ for the norm of $C^k[-1,1]$.

\begin{theorem}\label{t:three}
Let $d\ge3$ be odd. There is an integer $r$ that depends only on $d$, and for all positive numbers $C_0,C_1,C_2,\dots$ there is $\delta>0$ with the following property. Let $K_1,K_2\subset\R^d$ be bodies of revolution about $\R e$ with the support functions $H_i(\ip ve)$, $H_i\in C^\infty[-1,1]$, $\nr{H_i-1}r<\delta$, and let $a$ and $b$ be the difference and the sum of the odd parts of $H_1$ and $H_2$. If
\[
\nr ak\le C_k\nr a0\quad\text{and}\quad\nr bk\le C_k\nr b0\qquad\text{for all }k\ge0
\]
and if $A_{K_1}=A_{K_2}$, $M_{K_1}=M_{K_2}$ and $P_{K_1}=P_{K_2}$, then $K_2=K_1$ or $K_2=-K_1$.
\end{theorem}

\begin{corollary}\label{c:fam}
Let $d\ge3$ be odd, $\eps_0>0$, and let $H_1,H_2\in C^\infty((-\eps_0,\eps_0)\times[-1,1])$ satisfy $H_1(0,\cdot)=H_2(0,\cdot)=1$. Suppose that for every $\eps$ the functions $H_i(\eps,\ip ve)$ are the support functions of two convex bodies with the same functions $A$, $M$ and $P$. Then there is $\sigma\in\{1,-1\}$ such that $\sup_y|H_2(\eps,y)-H_1(\eps,\sigma y)|=O(|\eps|^N)$ for every $N$ as $\eps\to0$.
\end{corollary}

So if in some odd dimension there are pairs of bodies of revolution arbitrarily close to the ball for which all three functions are equal, then the difference or the sum of their odd parts must oscillate more and more as the bodies approach the ball. In even dimensions $d\ge4$ such pairs exist arbitrarily close to the ball \cite{NRZ13}. As far as we know, Theorem~\ref{t:lower} for even $k$ and Theorems~\ref{t:equator} and~\ref{t:three} are new.

"""
src = src[:a] + intro + src[b:].lstrip("\n")

# ------------------------------------------------------------------ open questions, organization, abstract
rep(r"For even $d\ge4$ there are \cite{NRZ13}." + "\n",
    r"For even $d\ge4$ there are \cite{NRZ13}. Theorem~\ref{t:three} is a partial result for bodies of revolution near the ball." + "\n")
rep(r"Are there two non-congruent convex bodies in $\R^d$, $d\ge3$ odd, with real-analytic boundaries and the same functions $M_K$ and $P_K$?",
    r"Are there two non-congruent convex bodies in $\R^d$, $d\ge3$, with real-analytic boundaries of positive curvature and the same functions $M_K$ and $P_K$? By Section~\ref{ss:compl} neither of them can be a body of revolution.")
rep(r"and Section~\ref{s:zero} the proof of Theorem~\ref{t:zero}.",
    r"Section~\ref{s:zero} the proof of Theorem~\ref{t:zero}, and Section~\ref{s:compl} the proofs of the results of Section~\ref{ss:compl}.")
rep(r"although it has none among polynomials." + "\n" + r"\end{abstract}",
    r"although it has none among polynomials. If both bodies have real-analytic boundaries of positive curvature and one of them is a body of revolution, however, then they are congruent if the two functions agree." + "\n" + r"\end{abstract}")

rep(r"near the equator $\{\ip ve=0\}$ of the sphere, but not everywhere.",
    r"near the equator $\{\ip ve=0\}$ of the sphere, but not everywhere. By Theorem~\ref{t:equator} below this cannot be avoided.")

# ------------------------------------------------------------------ the new section
sec = r"""\section{Proofs of the complements}\label{s:compl}

We use the notation of Section~\ref{s:rev}; in particular $m=\frac{d-2}2$. If a body of revolution about $\R e$ has a boundary of class $C^\infty$ and of positive curvature, then $h_K(v)=H(\ip ve)$ with $H\in C^\infty[-1,1]$, because $h_K$ is a smooth function on the sphere that is invariant under the rotations about $\R e$, and $p_H,q_H>0$, because these numbers are the principal radii of curvature. Conversely, see Lemma~\ref{l:support}. Lemmas \ref{l:support}, \ref{l:proj} and \ref{l:sect} hold for all these bodies. Nothing else from Sections \ref{s:rev}--\ref{s:zero} is used below, except where it is said, and several letters of those sections get a new meaning.

\subsection{Sections and projections of lower dimension}
\begin{proof}[Proof of Theorem~\ref{t:lower}]
\emph{The case $k=1$.} Let $|w|=1$. The largest length of a chord of $K$ parallel to $w$ is $\max\{t:tw\in K-K\}$, and the length of $K|\R w$ is $h_{K-K}(w)$. So both functions depend only on $K-K$. Let $K_1$ be the unit ball and let $K_2$ have the support function $1+\eps\ip ve^3$ with a small $\eps>0$ (Lemma~\ref{l:support}). Then $h_{K_2-K_2}=2$, so $K_2-K_2=K_1-K_1$, but $K_2$ is not a ball.

\emph{The case $2\le k\le d-1$.} Let $n=k+1$. Let $K_1',K_2'\subset\R^n$ be two bodies of revolution about a common axis $\R e'$, $|e'|=1$, that are not congruent and satisfy $M_{K_1'}=M_{K_2'}$ and $P_{K_1'}=P_{K_2'}$. For $n\ne4$ they exist by Theorem~\ref{t:main}, and for $n=4$ by \cite[Theorem~2]{NRZ13}. We have $K_i'=\{te'+w:t\in J_i,\ w\perp e',\ |w|\le\varrho_i(t)\}$ with compact intervals $J_i$ and concave functions $\varrho_i\ge0$. Let $K_i=\{te+w:t\in J_i,\ w\perp e,\ |w|\le\varrho_i(t)\}\subset\R^d$. These are convex bodies of revolution about $\R e$.

Let $V$ be a $k$-dimensional subspace of $\R^d$, and let $K$ be one of the bodies $K_i$ and $K'$ the corresponding body $K_i'$. Choose a subspace $W$ of dimension $n$ that contains $V$ and $e$. The linear map that is the identity on $W$ and $-1$ on $W^\perp$ fixes $e$, so it maps $K$ to itself. Hence for $\xi\in K$ the orthogonal projection $\xi|W$ is the midpoint of two points of $K$, and $K|W=K\cap W$. An isometry $W\to\R^n$ with $e\mapsto e'$ maps $K\cap W$ to $K'$. Let $u\in\R^n$ be the image of a unit normal of $V$ in $W$. As $V\subset W$, we have $K|V=(K\cap W)|V$, and therefore $\vol_k(K|V)=P_{K'}(u)$. If $\xi\in\R^d$, then the orthogonal projection to $W$ acts on $K\cap(V+\xi)$ as a translation, and it maps this set into $(K\cap W)\cap(V+\xi|W)$. So the largest volume of a section of $K$ by a translate of $V$ is $M_{K'}(u)$. This shows that the two functions are the same for $K_1$ and $K_2$.

Suppose that $K_2=gK_1$ with an isometry $g$ of $\R^d$. If $K_1$ is a ball, then so is $K_2$, with the same radius, and $K_1'$ and $K_2'$ are congruent balls, a contradiction. If $K_1$ is not a ball, then $g(\R e)=\R e$ by the argument at the end of Section~\ref{s:nm}. So $\varrho_2(t)=\varrho_1(\pm t-c)$ with a constant $c$, and $K_1'$ and $K_2'$ are congruent, again a contradiction.
\end{proof}

\subsection{Bodies of revolution with the same projections}
For $g\in C^\infty[-1,1]$ let $g^\natural=g-yg'$. This operation preserves the parity, and $p_H=H^\natural$.

\begin{lemma}\label{l:same}
\begin{enumerate}
\item[(i)] For every even function $F\in C^\infty[-1,1]$ there is exactly one even function $g\in C^\infty[-1,1]$ with $g^\natural=F$, and $\nr gk\le C_k\nr F{k+2}$ for all $k\ge0$. If $F(y)=O(|y|^{2n})$ as $y\to0$ for some $n\ge1$, then $g(y)=O(|y|^{2n})$.
\item[(ii)] Let $p_{H_i},q_{H_i}>0$ for $i=1,2$, and let $P_{K_{H_1}}=P_{K_{H_2}}$. Let $E_i$ and $O_i$ be the even and the odd part of $H_i$, and let $a=O_1-O_2$ and $b=O_1+O_2$. Then
\begin{equation}\label{e:evenpart}
(E_1-E_2)^\natural=-\Gamma\,a^\natural\,b^\natural
\end{equation}
with a function $\Gamma\in C^\infty[-1,1]$. If $H_1,H_2\to1$ in $C^{k+1}[-1,1]$, then $\Gamma\to\frac{d-2}2$ in $C^k[-1,1]$.
\end{enumerate}
\end{lemma}

\begin{proof}
(i) For $y\ne0$ we have $(g/y)'=-g^\natural/y^2$. So $g^\natural=0$ implies $g=\mathrm{const}\cdot y$, and an even function of this kind is $0$. This proves uniqueness. The function
\[
g(y)=F(0)-y\int_0^y\frac{F(t)-F(0)}{t^2}\dd t
\]
is even and satisfies $g^\natural=F$. As $F'(0)=0$, the integrand is $\int_0^1(1-\theta)F''(\theta t)\dd\theta$. This gives the bounds. The last statement is clear, since $F(0)=0$ in this case.

(ii) By Cauchy's formula the cosine transform of $s_{H_1}(\ip ve)-s_{H_2}(\ip ve)$ vanishes, $s_H=p_H^{d-2}q_H$. By the Funk--Hecke formula \cite[Section~3.4]{Gro96} the cosine transform multiplies spherical harmonics of even degree by numbers different from $0$; so it is injective on even continuous functions, and the even part of $s_{H_1}-s_{H_2}$ is $0$. Let $\Theta$ be the even part of $p_{H_1}^{d-1}-p_{H_2}^{d-1}$. The operator in the proof of Lemma~\ref{l:proj}(i) preserves the parity, and so $(1-y^2)\Theta'=(d-1)y\,\Theta$. This means that the derivative of $(1-y^2)^{\frac{d-1}2}\Theta$ is $0$. As this function vanishes at $y=1$, we get $\Theta=0$, that is,
\begin{equation}\label{e:evenpow}
p_{H_1}(y)^{d-1}+p_{H_1}(-y)^{d-1}=p_{H_2}(y)^{d-1}+p_{H_2}(-y)^{d-1}\qquad(-1\le y\le1).
\end{equation}
The even and the odd part of $p_{H_i}$ are $E_i^\natural>0$ and $O_i^\natural$. Let $G(\varrho,\omega)=\sum_{j\ge0}\binom{d-1}{2j}\varrho^{d-1-2j}\omega^j$. Then \eqref{e:evenpow} says that $G\big(E_1^\natural,(O_1^\natural)^2\big)=G\big(E_2^\natural,(O_2^\natural)^2\big)$. The differences of the arguments are $(E_1-E_2)^\natural$ and $(O_1^\natural)^2-(O_2^\natural)^2=a^\natural b^\natural$. We have $\partial_\varrho G>0$ for $\varrho>0$, $\omega\ge0$. So \eqref{e:evenpart} holds with $\Gamma=\int_0^1\partial_\omega G/\int_0^1\partial_\varrho G$, where the integrals are taken along the segment between the two pairs of arguments. At $(\varrho,\omega)=(1,0)$ the quotient is $\binom{d-1}2/(d-1)=\frac{d-2}2$.
\end{proof}

\subsection{Proof of Theorem~\ref{t:equator}}
\emph{Normalization.} A translation of $K_i$ along $\R e$ adds a linear function to $H_i$ and does not change $M_{K_i}$ and $P_{K_i}$. So we may assume that $H_1'(0)=H_2'(0)=0$. Let $E_i$, $O_i$, $a$, $b$ and $\Gamma$ be as in Lemma~\ref{l:same}(ii). Suppose first that $a$ or $b$ is flat at $0$. Then $(E_1-E_2)^\natural$ is flat at $0$ by \eqref{e:evenpart}, and so is $E_1-E_2$ by Lemma~\ref{l:same}(i). If $a$ is flat, then $H_2-H_1=-(E_1-E_2)-a$ is flat. If $b$ is flat, then $H_2(y)-H_1(-y)=-(E_1-E_2)(y)+b(y)$ is flat. In both cases the first statement of the theorem is proved.

Suppose from now on that neither $a$ nor $b$ is flat at $0$. We shall see that then $M_{K_1}\ne M_{K_2}$ at some points near $e$. As $a$ and $b$ are odd and $a'(0)=b'(0)=0$, there are $i,j\ge1$ and even functions $\hat a,\hat b\in C^\infty[-1,1]$ with
\begin{equation}\label{e:orders}
a(y)=y^{2i+1}\hat a(y),\qquad b(y)=y^{2j+1}\hat b(y),\qquad\al:=\hat a(0)\ne0,\qquad\beta:=\hat b(0)\ne0 .
\end{equation}
Let $n=i+j+1$. By Lemma~\ref{l:same}, $g:=E_1-E_2$ satisfies $g(y)=y^{2n}\hat g(y)$ with an even function $\hat g\in C^\infty[-1,1]$. Let $E=E_2$, $\varrho_0=E(0)$ and $q_0=E(0)+E''(0)$. These numbers are positive, since $\varrho_0=p_{H_2}(0)$ and $q_0=q_{H_2}(0)$.

\emph{Scaling.} For $f\in C^\infty[-1,1]$ let $X_f=yf+(1-y^2)f'$. Let $H\in C^\infty[-1,1]$ and $H'(0)=0$. In the definition of $S_H$ in Lemma~\ref{l:sect} we put $x=r^2$, $\tau=r\varsigma$ and $y=rt$ with $r>0$. Since $1-d+2m+1=0$, all outer powers of $r$ cancel, and
\begin{equation}\label{e:scaled}
S_H(r^2,r\varsigma)=\kappa\int\big[(1-r^2t^2)\,p_H(rt)^2-(1-r^2)(\varsigma-Z(t))^2\big]_+^m\,Z'(t)\dd t,\qquad Z(t)=\frac{X_H(rt)}r .
\end{equation}
Here we used that $X_H'=q_H$. We apply this formula to
\begin{equation}\label{e:Hfam}
H=E+\lambda r^{1-2i}a+\mu r^{1-2j}b+\nu r^{2-2n}g
\end{equation}
with real parameters $\lambda,\mu,\nu$. Then
\begin{equation}\label{e:PZ}
p_H(rt)=E^\natural(rt)+r^2(\lambda P_a+\mu P_b+\nu P_g),\qquad Z=Z_E+\lambda Z_a+\mu Z_b+\nu Z_g ,
\end{equation}
where $P_a=r^{-1-2i}a^\natural(rt)$, $P_b=r^{-1-2j}b^\natural(rt)$, $P_g=r^{-2n}g^\natural(rt)$, and
\[
Z_E=r^{-1}X_E(rt),\qquad Z_a=r^{-2i}X_a(rt),\qquad Z_b=r^{-2j}X_b(rt),\qquad Z_g=r^{1-2n}X_g(rt).
\]
By \eqref{e:orders} and the parity of the functions, all these expressions are smooth functions of $(r^2,t)$, also at $r=0$, for $t$ in a fixed interval and small $r$. For $r=0$ we have
\begin{equation}\label{e:rzero}
Z_E=q_0t,\quad Z_a=(2i+1)\al t^{2i},\quad P_a=-2i\al t^{2i+1},\quad Z_b=(2j+1)\beta t^{2j},\quad P_b=-2j\beta t^{2j+1}.
\end{equation}
We write $\Psi(t)$ for the square bracket in \eqref{e:scaled}, with \eqref{e:PZ} inserted. If all parameters $r,\varsigma,\lambda,\mu,\nu$ are $0$, then $\Psi=\varrho_0^2-q_0^2t^2$. So if the parameters are small, then $\Psi$ has two simple zeros $t_-<0<t_+$ near $\pm\varrho_0/q_0$, and it is positive between them. Let $\Sigma(r^2,\varsigma,\lambda,\mu,\nu)=\kappa\int_{t_-}^{t_+}\Psi^mZ'\dd t$. As in the proof of Proposition~\ref{p:max}(iii), see \eqref{e:fold}, $\Sigma$ is a smooth function of the five variables in a neighbourhood of $0$. For $r=0$ we have $\Psi=\varrho_0^2-(\varsigma-Z)^2$, and if we take $Z$ as the variable of integration, then we see that $\Sigma$ is a constant $\Sigma_0$. Hence
\begin{equation}\label{e:Sigma}
\Sigma=\Sigma_0+r^2\,\Phi(r^2,\varsigma,\lambda,\mu,\nu)
\end{equation}
with a smooth function $\Phi$.

\emph{The function $\Phi$ for $r=0$ and $\nu=0$.} Let $\nu=0$ and write $Z=Z_0+r^2Z_2+O(r^4)$. By \eqref{e:rzero}, $Z_0=q_0t+\xi(t)$ with $\xi(t)=(2i+1)\al\lambda t^{2i}+(2j+1)\beta\mu t^{2j}$. We have $E^\natural(rt)=\varrho_0-\frac12E''(0)r^2t^2+O(r^4)$ and $\varrho_0^2+\varrho_0 E''(0)=\varrho_0 q_0$. So the derivative of $\Psi$ with respect to $r^2$ at $r=0$ is
\[
-\varrho_0 q_0\,t^2-4\varrho_0\,\eta(t)+(\varsigma-Z_0)^2+2(\varsigma-Z_0)Z_2,\qquad\eta(t)=i\al\lambda t^{2i+1}+j\beta\mu t^{2j+1} .
\]
The derivative of $\Sigma$ with respect to $r^2$ at $r=0$ is $\kappa\int(m\Psi^{m-1}\partial_{r^2}\Psi\,Z_0'+\Psi^mZ_2')\dd t$. We integrate the last term by parts; since $\partial_t\Psi=2(\varsigma-Z_0)Z_0'$ for $r=0$, the terms with $Z_2$ cancel. Hence
\[
\Phi(0,\varsigma,\lambda,\mu,0)=\kappa m\int\big(\varrho_0^2-(\varsigma-Z_0)^2\big)_+^{m-1}\big[-\varrho_0 q_0\,t^2-4\varrho_0\,\eta(t)+(\varsigma-Z_0)^2\big]Z_0'\dd t .
\]
We take $w=Z_0/q_0$ as a new variable. Let $O(3)$ denote terms of order at least three in $(\lambda,\mu)$. We have $t=w-\frac1{q_0}\xi(w)+\frac1{q_0^2}\xi(w)\xi'(w)+O(3)$. As $2\eta'(w)=w\xi'(w)$, we obtain
\begin{align*}
-\varrho_0 q_0\,t^2&=-\varrho_0 q_0\,w^2+2\varrho_0\,w\,\xi(w)-\frac{\varrho_0}{q_0}\big(\xi^2+2w\,\xi\xi'\big)(w)+O(3),\\
-4\varrho_0\,\eta(t)&=-4\varrho_0\,\eta(w)+\frac{2\varrho_0}{q_0}\,w\,\xi\xi'(w)+O(3).
\end{align*}
In the sum the terms with $w\xi\xi'$ cancel, and $w\xi(w)-2\eta(w)=\vartheta(w)$ with $\vartheta(w)=\al\lambda w^{2i+1}+\beta\mu w^{2j+1}$. With $Y=q_0w-\varsigma$ we get
\begin{equation}\label{e:Phi}
\Phi(0,\varsigma,\lambda,\mu,0)=\kappa m\int(\varrho_0^2-Y^2)_+^{m-1}\Big[-\frac{\varrho_0}{q_0}(\varsigma+Y)^2+Y^2+2\varrho_0\,\vartheta\Big(\frac{\varsigma+Y}{q_0}\Big)-\frac{\varrho_0}{q_0}\,\xi\Big(\frac{\varsigma+Y}{q_0}\Big)^2\Big]\dd Y+O(3).
\end{equation}

\emph{The maximum over $\varsigma$.} Let $W_0=\int(\varrho_0^2-Y^2)_+^{m-1}\dd Y$ and $\ang f=\frac1{W_0}\int(\varrho_0^2-Y^2)_+^{m-1}f(Y/q_0)\dd Y$. For $\lambda=\mu=0$ the right side of \eqref{e:Phi} is $\mathrm{const}-\kappa m\frac{\varrho_0}{q_0}W_0\varsigma^2$. So there is $\varsigma_1>0$ such that for small $(r,\lambda,\mu,\nu)$ the function $\Phi$ has exactly one critical point $\varsigma \in[-\varsigma_1,\varsigma_1]$, which is a non-degenerate maximum. The maximal value $\Phi_*(r^2,\lambda,\mu,\nu)$ is a smooth function. The function $\vartheta$ is odd, $\vartheta'=\xi$, and $\xi$ is even. So up to terms of order at least three in $(\varsigma,\lambda,\mu)$ the right side of \eqref{e:Phi} is
\[
\mathrm{const}+\kappa m\frac{\varrho_0}{q_0}W_0\big[-\varsigma^2+2\ang\xi \varsigma-\ang{\xi^2}\big],\qquad\text{and}\quad\Phi_*(0,\lambda,\mu,0)=\mathrm{const}-\kappa m\frac{\varrho_0}{q_0}W_0\big(\ang{\xi^2}-\ang\xi^2\big)+O(3).
\]
It follows that
\begin{equation}\label{e:cov}
\gamma:=\partial_\lambda\partial_\mu\Phi_*(0,0,0,0)=-2\kappa m\frac{\varrho_0}{q_0}W_0\,(2i+1)(2j+1)\,\al\beta\,\big(\ang{t^{2i+2j}}-\ang{t^{2i}}\ang{t^{2j}}\big)\ne0 ,
\end{equation}
because the last factor is the covariance of $t^{2i}$ and $t^{2j}$, two strictly increasing functions of $|t|$, with respect to a probability density, and so it is positive.

\emph{Parity.} If $(t,\varsigma,\lambda,\mu)$ is replaced by $(-t,-\varsigma,-\lambda,-\mu)$, then in \eqref{e:PZ} $p_H(rt)$ does not change and $Z$ changes its sign. So $\Sigma$ and $\Phi$ are invariant under $(\varsigma,\lambda,\mu)\mapsto(-\varsigma,-\lambda,-\mu)$, and $\Phi_*(r^2,-\lambda,-\mu,\nu)=\Phi_*(r^2,\lambda,\mu,\nu)$. Hence the function $\Phi_*(r^2,\lambda,\mu,0)-\Phi_*(r^2,-\lambda,\mu,0)$ is odd in $\lambda$ and odd in $\mu$, and
\begin{equation}\label{e:oddodd}
\Phi_*(r^2,\lambda,\mu,0)-\Phi_*(r^2,-\lambda,\mu,0)=2\lambda\mu\,(\gamma+o(1))\qquad\text{as }(r,\lambda,\mu)\to0 .
\end{equation}

\emph{Conclusion.} We have $O_1=\frac12(b+a)$ and $O_2=\frac12(b-a)$. So $H_1=E+g+O_1$ and $H_2=E+O_2$ are the functions \eqref{e:Hfam} for the parameters
\[
(\lambda,\mu,\nu)=\big(\tfrac12r^{2i-1},\tfrac12r^{2j-1},r^{2n-2}\big)\qquad\text{and}\qquad(\lambda,\mu,\nu)=\big(-\tfrac12r^{2i-1},\tfrac12r^{2j-1},0\big) .
\]
Let $r>0$ be small and $\ip ue=(1-r^2)^{1/2}$. By Lemma~\ref{l:sect} and \eqref{e:scaled}, for $|\varsigma|\le \varsigma_1$ the volume of $K_i\cap(u^\perp+r\varsigma\ip ueu)$ is $\Sigma$ at these parameters; note that a section of $K_i$ is convex, so the set on which the bracket in \eqref{e:scaled} is positive is an interval. As a function of $\varsigma$ this volume has a critical point at which it is positive, and by Brunn's theorem this is its global maximum. So $M_{K_i}(u)=\Sigma_0+r^2\Phi_*$ at these parameters. If we replace $\nu=r^{2n-2}$ by $0$, then $\Phi_*$ changes by $O(r^{2n-2})=O(r^{2i+2j})$. By \eqref{e:oddodd}
\[
M_{K_1}(u)-M_{K_2}(u)=r^2\Big[\tfrac12r^{2i+2j-2}(\gamma+o(1))+O(r^{2i+2j})\Big]=\tfrac12r^{2i+2j}\,(\gamma+o(1))\qquad(r\to0).
\]
This is different from $0$ for all small $r>0$, a contradiction. So the first statement of the theorem is proved.

\emph{Real-analytic boundaries.} If the boundary of $K_i$ is real-analytic and has positive curvature, then $h_{K_i}$ is real-analytic on $\bS^{d-1}$, and $H_i(y)=h_{K_i}\big(ye+\sqrt{1-y^2}\,\theta\big)$, $\theta\in\bS^{d-1}\cap e^\perp$, is real-analytic on $(-1,1)$. So $H_2(y)-H_1(\sigma y)-cy$ is real-analytic on $(-1,1)$ and flat at $0$. Hence it vanishes on $[-1,1]$, and this means that $K_2=\sigma K_1+ce$. \qed

\subsection{A lemma on Abel integrals}
Let $d\ge3$ be odd; then $m-1=\frac{d-4}2$ is not an integer. For $f\in C[0,1]$ let
\[
\cJ f(\varrho)=\int_0^\varrho f(y)\,(\varrho^2-y^2)^{m-1}\dd y\qquad(0<\varrho\le1).
\]

\begin{lemma}\label{l:J}
Let $f\in C[0,1]$ and $0\le\al<\beta\le1$.
\begin{enumerate}
\item[(i)] If $f=0$ on $[0,\al)$ and $\cJ f=0$ on $(\al,\beta)$, then $f=0$ on $[0,\beta)$.
\item[(ii)] If $\al>0$ and $f=\cJ f=0$ on $(\al,\beta)$, then $f=0$ on $[0,\beta)$.
\item[(iii)] If $\al>0$ and $\cJ f=0$ on $(\al,\beta)$, then $f$ coincides on $(\al,\beta)$ with a function that is real-analytic on $(\al,\infty)$.
\end{enumerate}
\end{lemma}

\begin{proof}
Let $\varphi(t)=\frac{f(\sqrt t)}{2\sqrt t}$ for $0<t\le1$. This function is integrable, and $\cJ f(\sqrt t)=\int_0^t\varphi(t')(t-t')^{m-1}\dd t'=\Gamma(m)\,\cI^m\varphi(t)$, where $\cI^\cdot$ denotes the fractional integrals with the base point $0$. Let $n=m+\frac12=\frac{d-1}2$. Then $\cI^{1/2}\cI^m\varphi=\cI^n\varphi$, and $(\cI^n\varphi)^{(n)}=\varphi$ on $(0,1]$.

(i) In this case $\cI^m\varphi=0$ on $(0,\beta^2)$. So $\cI^n\varphi=0$ and $\varphi=0$ on $(0,\beta^2)$.

(iii) Let $\al^2<t<\beta^2$. As $\cI^m\varphi=0$ on $(\al^2,\beta^2)$, we have
\[
\cI^n\varphi(t)=\frac1{\Gamma(\frac12)}\int_0^{\al^2}(t-t')^{-1/2}\,\cI^m\varphi(t')\dd t' .
\]
The right side extends to a holomorphic function of $t$ in $\{\re t>\al^2\}$, and $\varphi$ is its derivative of order $n$ on $(\al^2,\beta^2)$. So $f(y)=2y\,\varphi(y^2)$ has the stated property.

(ii) For $\varrho\in(\al,\beta)$ we have $\cJ f(\varrho)=\int_0^\al f(y)(\varrho^2-y^2)^{m-1}\dd y$. The right side is a real-analytic function of $\varrho>\al$, so it vanishes for all $\varrho>\al$. For $\varrho\ge2\al$ we expand it into a power series in $\varrho^{-2}$. Since $m-1$ is not an integer, no binomial coefficient $\binom{m-1}j$ is $0$, and we obtain $\int_0^\al f(y)\,y^{2j}\dd y=0$ for all $j\ge0$. By Weierstrass' theorem $f=0$ on $[0,\al]$.
\end{proof}

\begin{lemma}\label{l:fg}
Let $f,g\in C^\infty[0,1]$ satisfy $fg=0$ on $[0,1]$ and $\cJ f\cdot\cJ g=0$ on $(0,1)$. Then $f=0$ or $g=0$.
\end{lemma}

\begin{proof}
Suppose that $f\ne0$ and $g\ne0$. Let $y_f=\sup\{y\in[0,1]:f=0\text{ on }[0,y)\}$, define $y_g$ in the same way, and let $y_f\le y_g$; otherwise we exchange $f$ and $g$. We have $y_g<1$. Let $D=(y_g,1)$.

(1) \emph{There is no nonempty open interval in $D$ on which $f$ and $\cJ f$ vanish, and none on which $g$ and $\cJ g$ vanish.} Let $(\al,\beta)$ be such an interval for $f$; we may assume $\al>0$. By Lemma~\ref{l:J}(ii) $f=0$ on $[0,\beta)$, so $y_f\ge\beta>y_g$, a contradiction. For $g$ we get $y_g\ge\beta>y_g$ in the same way.

(2) Let $D_f=\{\varrho\in D:\cJ f(\varrho)\ne0\}$ and $D_g=\{\varrho\in D:\cJ g(\varrho)\ne0\}$. These sets are open and disjoint. On $D_g$ we have $\cJ f=0$. So by (1) $f\ne0$ on a dense subset of $D_g$, and since $fg=0$, we get $g=0$ on $D_g$. In the same way $f=0$ on $D_f$. The set $D_f\cup D_g$ is dense in $D$: on an open interval with $\cJ f=\cJ g=0$ the sets $\{f\ne0\}$ and $\{g\ne0\}$ would be open and dense by (1), but they are disjoint.

(3) \emph{Every interval $(y_g,y_g+\eta)$, $\eta>0$, meets $D_f$ and $D_g$.} If it does not meet $D_f$, then $D_g$ is dense in it, so $g=0$ on it, and by continuity $g=0$ on $[0,y_g+\eta)$, against the definition of $y_g$. If it does not meet $D_g$, then $\cJ g=0$ on it, and $g=0$ on $[0,y_g)$; by Lemma~\ref{l:J}(i) again $g=0$ on $[0,y_g+\eta)$.

(4) By (3) there are $\varrho_0\in D_g$ and $\varrho_1\in D_f$ with $\varrho_0<\varrho_1$. Let $(\al,\beta)$ be the largest open interval in $D$ that contains $\varrho_0$ and on which $\cJ f=0$. Then $\beta\le\varrho_1<1$. If $\al=0$, then $y_f=y_g=0$, and Lemma~\ref{l:J}(i) gives $f=0$ on $[0,\beta)$, a contradiction. So $\al>0$. Since the interval is maximal, $D_f$ meets $(\beta,\beta+\eta)$ for every $\eta>0$. On the open set $D_f$ all derivatives of $f$ vanish, so by continuity $f^{(k)}(\beta)=0$ for all $k\ge0$. By Lemma~\ref{l:J}(iii) $f$ coincides on $(\al,\beta)$ with a function that is real-analytic on $(\al,\infty)$. All its derivatives vanish at $\beta$, so $f=0$ on $(\al,\beta)$. As $\cJ f=0$ on this interval as well, this contradicts (1).
\end{proof}

For even $d\ge4$ the lemma is false, because then $(\varrho^2-y^2)^{m-1}$ is a polynomial: one can take $f$ with support in an interval $[y_1,y_2]\subset(0,1)$ and with $\int f(y)y^{2j}\dd y=0$ for $0\le j\le m-1$, and $g$ with support in $[y_2,1]$.

\subsection{Proof of Theorem~\ref{t:three}}
\emph{Two functionals.} Let $x\in(0,1)$, and let $u\in\bS^{d-1}$ with $\ip ue=(1-x)^{1/2}$. For $H\in C^\infty[-1,1]$ near $1$ let $\mathcal A(H)=A_{K_H}(u)$ and $\mathcal B(H)=M_{K_H}(u)$. By Lemma~\ref{l:sect}
\[
\mathcal A(H)=S_H(x,0),\qquad\mathcal B(H)=\max_\tau S_H(x,\tau).
\]
By \eqref{e:N1} the function $N_1(x,\tau,\cdot)$ has two simple zeros in $(-1,1)$ if $|\tau|$ is small. The function $S_1(x,\tau)=\kappa\,x^{\frac{1-d}2}\mathrm B(\frac12,m+1)\,\big(x-x(1-x)\tau^2\big)^{m+\frac12}$ has a non-degenerate maximum at $\tau=0$. The evaluation $(H,y)\mapsto H(y)$ is a map of class $C^k$ on $C^k[-1,1]\times(-1,1)$. So by the implicit function theorem and the representation \eqref{e:fold} there is an integer $r_1$, which depends only on $d$, such that $(H,\tau)\mapsto S_H(x,\tau)$ extends to a function of class $C^3$ in a neighbourhood of $(1,0)$ in $C^{r_1}[-1,1]\times\R$. By Brunn's theorem $\mathcal B(H)=S_H(x,\tau)$ at the only critical point $\tau=\tau(H)$ near $0$. Hence $\mathcal A$ and $\mathcal B$ are twice continuously differentiable in a neighbourhood of $1$ in $C^{r_1}[-1,1]$, which may depend on $x$. We write $D\mathcal S$ and $D^2\mathcal S$ for the derivatives at $H=1$ of $\mathcal S\in\{\mathcal A,\mathcal B\}$. We have $\mathcal S(H(-\,\cdot))=\mathcal S(H)$, because $K_{H(-\,\cdot)}=-K_H$.

\emph{A sequence of counterexamples.} We show that the theorem holds with $r=r_1+3$. Suppose that for some numbers $C_k$ there is no such $\delta$. Then there are pairs $(H_{1,n},H_{2,n})$, $n\ge1$, that satisfy the hypotheses of the theorem and $\nr{H_{i,n}-1}r\to0$, but for the corresponding bodies $K_2\ne\pm K_1$. We use the notation of Lemma~\ref{l:same}(ii), with the index $n$. If $a_n=0$ or $b_n=0$, then $E_{1,n}=E_{2,n}$ by \eqref{e:evenpart} and Lemma~\ref{l:same}(i), and $H_{2,n}=H_{1,n}$ or $H_{2,n}=H_{1,n}(-\,\cdot)$, which is excluded. So $\al_n:=\nr{a_n}0>0$ and $\beta_n:=\nr{b_n}0>0$. If we replace $H_{2,n}$ by $H_{2,n}(-\,\cdot)$, then $a_n$ and $b_n$ are exchanged and all hypotheses remain true. So we may assume that $\al_n\le\beta_n$. By hypothesis $a_n/\al_n$ and $b_n/\beta_n$ are bounded in $C^k[-1,1]$ for every $k$. After passing to a subsequence
\[
\frac{a_n}{\al_n}\to a_*,\qquad\frac{b_n}{\beta_n}\to b_*\qquad\text{in }C^\infty[-1,1],
\]
where $a_*$ and $b_*$ are odd and $\nr{a_*}0=\nr{b_*}0=1$. By Lemma~\ref{l:same} $\frac{E_{1,n}-E_{2,n}}{\al_n\beta_n}$ converges in $C^{r_1}[-1,1]$ to an even function $E_*\in C^\infty[-1,1]$ with
\begin{equation}\label{e:Estar}
E_*^\natural=-\tfrac{d-2}2\,a_*^\natural\,b_*^\natural .
\end{equation}

\emph{Second order.} We claim that for every $x\in(0,1)$ and for $\mathcal S\in\{\mathcal A,\mathcal B\}$
\begin{equation}\label{e:second}
D\mathcal S[E_*]+\tfrac12D^2\mathcal S[a_*,b_*]=0 .
\end{equation}
We omit the index $n$. By hypothesis $\mathcal S(E_1+O_1)=\mathcal S(E_2+O_2)$. First, $\mathcal S(E_1+O_1)-\mathcal S(E_2+O_1)=\al\beta\,(D\mathcal S[E_*]+o(1))$ by the mean value theorem. For $0\le\theta\le1$ let $O^\theta=\frac12b+(\theta-\frac12)a$; so $O^1=O_1$ and $O^0=O_2$. Since $\mathcal S(E_2+O)$ is an even function of the odd function $O$, its derivative in the direction $a$ vanishes at $O=0$. Hence
\[
\mathcal S(E_2+O_1)-\mathcal S(E_2+O_2)=\int_0^1D\mathcal S_{E_2+O^\theta}[a]\dd\theta=\int_0^1\!\!\int_0^1D^2\mathcal S_{E_2+\theta'O^\theta}[O^\theta,a]\dd\theta'\dd\theta .
\]
We have $D^2\mathcal S_{E_2+\theta'O^\theta}=D^2\mathcal S+o(1)$ uniformly in $\theta,\theta'$, and $\nr{O^\theta}{r_1}\nr a{r_1}\le C(\al+\beta)\al\le2C\al\beta$. As $\int_0^1O^\theta\dd\theta=\frac12b$, the right side is $\frac12D^2\mathcal S[b,a]+o(\al\beta)$. We add the two parts, divide by $\al\beta$ and let $n\to\infty$.

\emph{Central sections.} If $f\in C^2(\bS^{d-1})$ is small, then the convex body with the support function $1+f$ has the radial function $1+f-\frac12|\nabla f|^2+O(\nr f{C^2}^3)$ with the spherical gradient $\nabla$. Indeed, the boundary point with the normal $v$ is $(1+f)v+\nabla f$; its norm is $1+f(v)+\frac12|\nabla f(v)|^2+O(\nr f{C^2}^3)$, its direction is $w=v+\nabla f(v)+O(\nr f{C^2}^2)$, and $f(v)=f(w)-|\nabla f(w)|^2+O(\nr f{C^2}^3)$. Therefore
\[
A_K(u)=\frac1{d-1}\int_{\bS^{d-1}\cap u^\perp}\Big(1+(d-1)\big(f-\tfrac12|\nabla f|^2\big)+\tfrac{(d-1)(d-2)}2f^2\Big)+O(\nr f{C^2}^3).
\]
For functions $f(\ip\theta e)$ and $g(\ip\theta e)$ of $y=\ip\theta e$ we have $\ip{\nabla f}{\nabla g}=(1-y^2)f'g'$. So \eqref{e:second} for $\mathcal A$ says that
\[
\int_{\bS^{d-1}\cap u^\perp}\Big[E_*+\tfrac{d-2}2\,a_*b_*-\tfrac12(1-y^2)\,a_*'b_*'\Big]=0,\qquad y=\ip\theta e .
\]
This holds for all $u$ with $0<\ip ue<1$, and by continuity and symmetry for all $u\in\bS^{d-1}$. The integrand is an even function on the sphere. By the Funk--Hecke formula the integrals over the sections $\bS^{d-1}\cap u^\perp$ determine an even continuous function. So
\begin{equation}\label{e:Astar}
E_*=\tfrac12(1-y^2)\,a_*'b_*'-\tfrac{d-2}2\,a_*b_* .
\end{equation}
Let $w=a_*'b_*'$. We have $a_*^\natural b_*^\natural=(a_*b_*)^\natural+y^2w$ and $\big(\frac12(1-y^2)w\big)^\natural=\frac12(1+y^2)w-\frac12y(1-y^2)w'$. If we insert \eqref{e:Astar} into \eqref{e:Estar}, then the terms with $a_*b_*$ cancel, and we get
\[
y(1-y^2)\,w'=\big(1+(d-1)y^2\big)w .
\]
On $(0,1)$ the solutions are $w=C\,y\,(1-y^2)^{-d/2}$. Since $w$ is bounded, $C=0$. As $w$ is even, it follows that
\begin{equation}\label{e:prod1}
a_*'\,b_*'=0\qquad\text{on }[-1,1].
\end{equation}

\emph{Maximal sections.} As $\partial_\tau S_H(x,\tau)=0$ at $\tau=\tau(H)$ and $\tau(1)=0$, the chain rule gives $D\mathcal B=D\mathcal A$ and
\[
D^2\mathcal B[f,g]=D^2\mathcal A[f,g]-\frac{\mathcal L[f]\,\mathcal L[g]}{\partial_\tau^2S_1(x,0)},\qquad\mathcal L[f]=\partial_\tau\Big|_{\tau=0}\frac{\partial}{\partial r}\Big|_{r=0}S_{1+rf}(x,\tau).
\]
The proof of Lemma~\ref{l:var} works for $H=1$, all $x\in(0,1)$ and small $|\tau|$. By \eqref{e:N1}, with $y=(1-x)\tau+Y$,
\[
\frac{\partial}{\partial r}\Big|_{r=0}S_{1+rf}(x,\tau)=2m\kappa\,x^{\frac{3-d}2}\int\big(x-x(1-x)\tau^2-Y^2\big)_+^{m-1}f\big((1-x)\tau+Y\big)\dd Y .
\]
Hence $\mathcal L[f]=2m\kappa\,x^{\frac{3-d}2}(1-x)\int(x-Y^2)_+^{m-1}f'(Y)\dd Y$. For odd $f$ this is a positive multiple of $\cJ(f')(\sqrt x)$. We subtract \eqref{e:second} for $\mathcal A$ from \eqref{e:second} for $\mathcal B$ and obtain $\mathcal L[a_*]\,\mathcal L[b_*]=0$ for all $x\in(0,1)$, that is,
\begin{equation}\label{e:prod2}
\cJ(a_*')\cdot\cJ(b_*')=0\qquad\text{on }(0,1).
\end{equation}
By \eqref{e:prod1}, \eqref{e:prod2} and Lemma~\ref{l:fg}, $a_*'=0$ or $b_*'=0$ on $[0,1]$. An odd function whose derivative vanishes is $0$. This contradicts $\nr{a_*}0=\nr{b_*}0=1$, and Theorem~\ref{t:three} is proved. \qed

\begin{proof}[Proof of Corollary~\ref{c:fam}]
Let $a(\eps,\cdot)$, $b(\eps,\cdot)$, $E_i(\eps,\cdot)$ be defined as in Lemma~\ref{l:same}(ii). Suppose that neither $a$ nor $b$ is flat at $\eps=0$ as a function of $\eps$ with values in $C^\infty[-1,1]$. By Taylor's formula $a(\eps,y)=\eps^k(a^0(y)+\eps a^1(\eps,y))$ with $k\ge1$, $a^0\in C^\infty[-1,1]$, $a^0\ne0$, and a smooth function $a^1$, and there is a similar formula for $b$. So there are $\eps_1>0$ and numbers $C_j$ with $\nr{a(\eps,\cdot)}j\le C_j\nr{a(\eps,\cdot)}0$ and $\nr{b(\eps,\cdot)}j\le C_j\nr{b(\eps,\cdot)}0$ for all $j\ge0$ and $|\eps|\le\eps_1$, and neither function vanishes identically for $0<|\eps|\le\eps_1$. By Theorem~\ref{t:three} the second body is $\pm$ the first one if $\eps$ is small, so $a(\eps,\cdot)=0$ or $b(\eps,\cdot)=0$, a contradiction. Hence $a$ or $b$ is flat at $\eps=0$. By \eqref{e:evenpart} and Lemma~\ref{l:same}(i), $\nr{E_1(\eps,\cdot)-E_2(\eps,\cdot)}0=O(|\eps|^N)$ for all $N$. If $a$ is flat, then the statement holds with $\sigma=1$, and if $b$ is flat, then it holds with $\sigma=-1$.
\end{proof}

"""
k = src.index("\\subsection*{Acknowledgments}")
src = src[:k] + sec + src[k:]

# ------------------------------------------------------------------ macros and reference
rep(r"\newcommand{\cI}{\mathcal{I}}" + "\n", r"\newcommand{\cI}{\mathcal{I}}" + "\n" + r"\newcommand{\cJ}{\mathcal{J}}" + "\n" + r"\newcommand{\ang}[1]{\langle#1\rangle}" + "\n")
rep(r"\DeclareMathOperator{\Ext}{Ext}" + "\n", r"\DeclareMathOperator{\Ext}{Ext}" + "\n" + r"\DeclareMathOperator{\re}{Re}" + "\n")
rep(r"\bibitem[GSW97]{GSW97}", r"""\bibitem[Gro96]{Gro96}
H.~Groemer, \emph{Geometric Applications of Fourier Series and Spherical Harmonics}, Encyclopedia Math. Appl. \textbf{61}, Cambridge Univ. Press, Cambridge, 1996.

\bibitem[GSW97]{GSW97}""")
open(sys.argv[2], "w").write(src)
print("ok")
