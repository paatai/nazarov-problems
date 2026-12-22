# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bergman-angular-mass-sectors. OPTIONAL addition B (it needs a second check):
#   new Theorem 4 and new Section 7: the best constant in Theorem 1 lies between c*eps^K and C*eps^2,
#   with absolute constants; the lower bound is a second proof of Theorem 1.
# Usage: python3 make_optional_b.py <old main.tex> <new main.tex>
# Every old text must occur exactly once. The script and the diff can be used before or after fixes.diff and optional_a.diff.
import sys

FIXES = [
    ("B1", r"""\subsection{What remains open}
The constant $\delta(\eps)$ is obtained by compactness, and we have no explicit lower bound for it. The function $f(z)=z$ shows that $\delta(\eps)\le\eps/\pi$. We do not know the order of the best constant as $\eps\to0$.
""", r"""\subsection{The size of the constant}
Let $\delta_*(\eps)$ be the largest number $\delta(\eps)$ for which Theorem~\ref{t:main} holds. The proof in Section~\ref{s:proofa} uses compactness and gives no lower bound for it. In Section~\ref{s:size} we give a second proof of Theorem~\ref{t:main}. It is longer, but it shows that $\delta_*(\eps)$ is at least a power of $\eps$.

\begin{theorem}\label{t:size}
There are absolute constants $c>0$ and $K$ such that $c\,\eps^K\le\delta_*(\eps)\le c^{-1}\eps^2$ for $0<\eps\le1$.
\end{theorem}

The upper bound holds even if only univalent functions are admitted in the definition of $\delta_*(\eps)$. The proof gives $K=37$. We do not know the order of $\delta_*(\eps)$ as $\eps\to0$.
"""),
    ("B2", r"""a constant $\kappa\in(0,1)$ is extremal, with $\varphi\equiv1$.
""", r"""a constant $\kappa\in(0,1)$ is extremal, with $\varphi\equiv1$.

\section{The size of the constant}\label{s:size}

In this section we prove Theorem~\ref{t:size}. Since $\delta_*$ is non-decreasing, the lower bound in it contains Theorem~\ref{t:main} for all $\eps\in(0,\pi)$. The letters $c$ and $C$ denote positive absolute constants, which may change from line to line, and $D(a,R)=\{z\in\C:|z-a|<R\}$.

\begin{proof}[Proof of the upper bound]
Since $\delta_*(\eps)\le1$, we may assume that $\eps\le\frac\pi4$. Then $\alpha=2-\frac{2\eps}\pi\in[\frac32,2)$. As in Section~\ref{s:sharp}, the function $f(z)=1-(1-z)^{-\alpha}$ is univalent in $\D$ and $f(0)=0$. We write $1-z=te^{i\phi}$, $|\phi|<\frac\pi2$; then $z\in\D$ if and only if $0<t<2\cos\phi$. The points with $t<1$ and $|\phi|<\frac\pi4$ show that
\[
\|f\|_1\ge\frac\pi2\int_0^1(t^{-\alpha}-1)\,t\,dt=\frac\pi2\Bigl(\frac\pi{2\eps}-\frac12\Bigr)\ge\frac c\eps .
\]
Let $z\in\D$ and $f(z)\in\Sigma_\eps$. If $t^{-\alpha}\ge2$, then \eqref{e:angle}, whose proof is valid for $r=1$ too, gives $t<2\cos\phi\le2(\frac\pi2-|\phi|)<\frac{2\pi}\alpha t^\alpha$, and so $t>(\frac\alpha{2\pi})^{1/(\alpha-1)}\ge(\frac3{4\pi})^2>\frac1{20}$. If $t^{-\alpha}<2$, then $t>\frac12$. In both cases $|f(z)|\le1+20^2=401$. Since $|f'(z)|=\alpha t^{-\alpha-1}\ge\frac3{16}$ and $f$ is injective, the area of $f^{-1}(\Sigma_\eps)$ is at most $(\frac{16}3)^2\cdot401^2\eps$. Hence $\int_{f^{-1}(\Sigma_\eps)}|f|\dA\le C\eps\le C\eps^2\|f\|_1$.
\end{proof}

The idea of the lower bound is as follows. Let $F$ be as in Section~\ref{s:circle}. Over a point $b\in\R$ we go up in a flat cone with vertex $b$, from the height $t$ to the first scale $s$ at which $F$ takes a value in $\{0\}\cup\Sigma_{\eps/2}$. Below this scale $F$ omits the sector $\Sigma_{\eps/2}$ in a domain that is almost a half-plane. So the mean values of $|F|$ at the height $t$ exceed those at the height $s$ at most by a factor $C(s/t)^{1-\eps/(2\pi)}$, in which $C$ is absolute (Lemma~\ref{l:good}). At the scale $s$ the set $F^{-1}(\Sigma_\eps)$ carries at least a power of $\eps$ of the local mass (Lemma~\ref{l:onescale}). Since the exponent $1-\eps/(2\pi)$ is less than $1$, we can integrate over $t$.

From now on let $0<\eps\le1$,
\[
\nu=2-\frac\eps\pi\in\bigl(\tfrac53,2\bigr),\qquad Z=\{0\}\cup\bigl\{w\ne0:|\arg w|\le\tfrac\eps2\bigr\} .
\]
For a holomorphic function $G$ and a Borel set $E$ in its domain let $S(G;E)=\int_{E\cap G^{-1}(\Sigma_\eps)}|G|\dA$. If $G$ is holomorphic in a neighbourhood of $\overline{D(z,R)}$ and has no value in $Z$ on this closed disc, then $-G=\varphi^\nu$ near it, with $\varphi$ holomorphic and $\re\varphi>0$, because $(\pi-\frac\eps2)/\nu=\frac\pi2$. Since $|\varphi'(z)|\le\frac2R\re\varphi(z)$, we get
\begin{equation}\label{e:harnack}
|G'(z)|\le\frac4R|G(z)| .
\end{equation}

\begin{lemma}\label{l:channel}
Let $H$ be a bounded holomorphic function in $\D$ and $m>0$. Let $\Theta_m$ be the set of the $\theta\in(-\eps,\eps)$ for which there is $z$ with $|z|\le\frac12$, $|H(z)|\ge m$ and $\arg H(z)=\theta$. Then $S(H;\D)\ge\frac m4|\Theta_m|$.
\end{lemma}

\begin{proof}
We may assume that $H$ is not constant. The change of variables $w=H(z)$ and polar coordinates $w=\varrho e^{i\theta}$ give
\[
S(H;\D)=\int_{\Sigma_\eps}|w|\sum_{H(z)=w}\frac1{|H'(z)|^2}\dA(w)=\int_{-\eps}^\eps Q(\theta)\,d\theta,\qquad Q(\theta)=\int_0^\infty\varrho^2\sum_{H(z)=\varrho e^{i\theta}}\frac1{|H'(z)|^2}\,d\varrho .
\]
Let $\theta\in\Theta_m$ be such that $H'\ne0$ at all points where $H\ne0$ and $\arg H=\theta$. This excludes at most countably many $\theta$. Let $z_0$ be a point as in the definition of $\Theta_m$ and $\varrho_0=|H(z_0)|\ge m$. We lift the ray: there is a curve $z(\varrho)$, $\varrho_0\le\varrho<\varrho_1$, with $z(\varrho_0)=z_0$ and $H(z(\varrho))=\varrho e^{i\theta}$, and we take $\varrho_1$ maximal. As $H$ is bounded, $\varrho_1<\infty$. The curve is not contained in a compact subset of $\D$, since otherwise it could be continued beyond $\varrho_1$. So its length is at least $\frac12$. As $|z'(\varrho)|=1/|H'(z(\varrho))|$, the Cauchy--Schwarz inequality gives
\[
\frac14\le\Bigl(\int_{\varrho_0}^{\varrho_1}\frac{d\varrho}{|H'(z(\varrho))|}\Bigr)^2\le\int_{\varrho_0}^\infty\frac{d\varrho}{\varrho^2}\int_{\varrho_0}^{\varrho_1}\frac{\varrho^2\,d\varrho}{|H'(z(\varrho))|^2}\le\frac{Q(\theta)}{\varrho_0} .
\]
So $Q(\theta)\ge\frac m4$ for almost all $\theta\in\Theta_m$.
\end{proof}

\begin{lemma}[one scale]\label{l:onescale}
If $G$ is holomorphic in a neighbourhood of $\overline{D(a,2R)}$ and has a value in $Z$ on $\overline{D(a,R)}$, then
\[
S\bigl(G;D(a,2R)\bigr)\ge c\,\eps R^2\sup_{D(a,R)}|G| .
\]
\end{lemma}

\begin{proof}
\emph{Step 1. For every $B\ge1$ there is $c(B)>0$, independent of $\eps\in(0,1]$, such that $S(H;\D)\ge c(B)\eps$ for every holomorphic $H$ in $\D$ with $|H|\le B$, $|H(0)|=1$ and a value in $Z$ on $\{|z|\le\frac14\}$.} Suppose that this is false for some $B$. Then there are $\eps_j\in(0,1]$ and functions $H_j$ with these properties for $\eps=\eps_j$ such that $S_j:=S(H_j;\D)\le\eps_j/j$; here $S$ and $Z$ are defined with $\eps_j$. Let $z_j$, $|z_j|\le\frac14$, be a point with $H_j(z_j)\in Z$. We may assume that $z_j\to z_0$ and that $H_j\to H$ locally uniformly in $\D$. Then $|H(0)|=1$, so $H\not\equiv0$. Let $m>0$. By Lemma~\ref{l:channel}, $|\Theta_m|\le4S_j/m<\eps_j/2$ for all large $j$, where $\Theta_m$ is defined with $H_j$ and $\eps_j$. Hence there are $\theta_j\in(-\eps_j,-\frac{\eps_j}2)$ and $\theta_j'\in(\frac{\eps_j}2,\eps_j)$ such that $|H_j(z)|<m$ whenever $|z|\le\frac12$ and $\arg H_j(z)\in\{\theta_j,\theta_j'\}$.

Suppose first that $H(z_0)\ne0$. We remove from $\{|z|<\frac12\}$ small closed discs around the zeros of $H$ in $\{|z|\le\frac12\}$, such that the remaining open set $U$ is connected and contains $z_0$. There is $m>0$ with $|H|\ge2m$ on $U$. For large $j$ we have $|H_j|\ge m$ on $U$. So the connected set $H_j(U)$ does not contain $0$ and does not meet the two rays with the arguments $\theta_j$ and $\theta_j'$, while $z_j\in U$ and $|\arg H_j(z_j)|\le\frac{\eps_j}2$. Hence $H_j(U)\subset\Sigma_{\eps_j}$ and $S_j\ge m|U|$, a contradiction.

Now let $H(z_0)=0$. There are $m>0$ and a circle around $z_0$ of radius less than $\frac14$ on which $|H|\ge2m$. For large $j$ we have $|H_j|\ge m$ on this circle, and $H_j$ has a zero inside it. By the argument principle $\arg H_j$ takes all values on the circle, in particular $\theta_j$. This is a contradiction, too.

\emph{Step 2. The general case.} We may assume that $a=0$, $R=1$ and $G\not\equiv0$. For $|z|<2$ let $d(z)=2-|z|$, and let $N$ be the set of the $z$, $|z|<2$, such that $G$ has a value in $Z$ on $\overline{D(z,d(z)/8)}$. This set is closed in $D(0,2)$, and it contains a point $z_1$ with $|z_1|\le1$. By \eqref{e:harnack} we have $|G'(z)|\le32|G(z)|/d(z)$ if $z\notin N$. So if $\gamma$ is a path from $z$ to $z'$ in $D(0,2)$ and no point of $\gamma$, except possibly $z'$, is in $N$, then
\[
|G(z)|\le\exp\Bigl(32\int_\gamma\frac{|d\zeta|}{d(\zeta)}\Bigr)|G(z')| .
\]
Let $q=\sup_N|G|d^2<\infty$. If $|z|\le1$, we follow the segment from $z$ to $z_1$ up to its first point in $N$; there $d\ge1$. Hence $\sup_{D(0,1)}|G|\le e^{64}q$, and $q>0$. Now choose $z_2\in N$ with $|G(z_2)|d_2^2\ge\frac q2$, where $d_2=d(z_2)$. If $|z-z_2|<\frac{d_2}2$, we follow the segment from $z$ to $z_2$ up to its first point $z'$ in $N$. On the segment $d\ge\frac{d_2}2$, so that
\[
|G(z)|\le e^{32}|G(z')|\le e^{32}\frac{4q}{d_2^2}\le8e^{32}|G(z_2)| .
\]
So Step~1 with $B=8e^{32}$ applies to $H(\zeta)=G(z_2+\frac{d_2}2\zeta)/|G(z_2)|$, and
\[
S\bigl(G;D(0,2)\bigr)\ge\frac{d_2^2}4\,|G(z_2)|\,S(H;\D)\ge\frac{c(B)}8\,\eps\,q\ge c\,\eps\sup_{D(0,1)}|G| .\qedhere
\]
\end{proof}

Let now $F$ be holomorphic in $\H$. We call a point $w=u+iv\in\H$ \emph{bad} if $F$ has a value in $Z$ on $\overline{D(w,\frac v8)}$; otherwise $w$ is \emph{good}. The set of the bad points is closed in $\H$. If $w$ is bad, then by Lemma~\ref{l:onescale}
\begin{equation}\label{e:bad}
v^2|F(w)|\le\frac C\eps\,S\bigl(F;D(w,\tfrac v4)\bigr) .
\end{equation}
If $w$ is good, then $|F'(w)|\le32|F(w)|/v$ by \eqref{e:harnack}. For a path $\gamma$ in $\H$ let $\ell(\gamma)=\int_\gamma|dw|/\im w$. If $\gamma$ goes from $w_0$ to $w_1$ and all its points, except possibly $w_1$, are good, then
\begin{equation}\label{e:path}
|F(w_0)|\le e^{32\ell(\gamma)}|F(w_1)| .
\end{equation}

\begin{lemma}[good regions]\label{l:good}
Let $0<\eta\le\frac1{10}$, $0<t\le\frac s{100}$ and $b_0\in\R$, let $E$ be a non-empty compact subset of $[b_0-\frac s8,b_0+\frac s8]$, and put
\[
y(u)=\frac t2+\eta\min_{b\in E}|u-b|,\qquad\Omega=\{u+iv:\ v>y(u),\ |u+iv-b_0|<s\},\qquad\xi=b_0+\frac{is}2 .
\]
If all points of $\overline\Omega$ are good, then
\[
\int_E|F(b+it)|\,db\le C\,s\,\Bigl(\frac st\Bigr)^{1-\frac\eps\pi+2\eta}|F(\xi)| .
\]
\end{lemma}

\begin{proof}
$F$ has no value in $Z$ in a neighbourhood of $\overline\Omega$. So $-F=\varphi^\nu$ there, with $\varphi$ holomorphic and $\re\varphi>0$. The set $\Omega$ is a Jordan domain that contains $\xi$. Let $\omega$ be its harmonic measure with respect to $\xi$.

(a) \emph{For $\lambda>0$ we have $\omega\{|\varphi|\ge\lambda\}\le2|\varphi(\xi)|/\lambda$.} For $\re\zeta\ge0$ the number $\re\frac\zeta{\zeta+\lambda}=\frac{|\zeta|^2+\lambda\re\zeta}{|\zeta+\lambda|^2}$ is non-negative, it is at least $\frac12$ if $|\zeta|\ge\lambda$, and it is at most $|\zeta|/\lambda$. So (a) follows from the mean value property of the harmonic function $\re\frac\varphi{\varphi+\lambda}$.

(b) \emph{For $b\in E$ let $J_b=\{u+iy(u):|u-b|<\frac t8\}\subset\partial\Omega$. Then $\omega(J_b)\ge c\,(t/s)^{1+\eta}$.} Let $h(w)$ be the harmonic measure of $J_b$ in $\Omega$ with respect to $w$, and let $p=b+\frac{it}2\in\partial\Omega$. Since $y(u)\ge\frac t2$ for all $u$, the set $\Omega\cap D(p,\frac t8)$ is contained in the half-disc $\{w\in D(p,\frac t8):\im w>\frac t2\}$. Let $g_0(w)$ be the harmonic measure in this half-disc of its diameter. By the maximum principle $h\ge g_0$ in $\Omega\cap D(p,\frac t8)$. If $|w-p|\le\frac t{16}$ and $\zeta=\frac8t(w-p)$, then $|\zeta|\le\frac12$ and
\[
g_0(w)=1-\frac2\pi\arg\frac{1+\zeta}{1-\zeta}\ge1-\frac2\pi\arcsin\frac45>\frac25 .
\]
Next, let $\psi_0=\frac\pi2-\arctan\eta$ and $\mu=\frac\pi{2\psi_0}$. The sector $\{p+i\varrho e^{i\psi}:0<\varrho<\frac{3s}4,\ |\psi|<\psi_0\}$ is contained in $\Omega$, because there $\im w>\frac t2+\eta|\re w-b|\ge y(\re w)$ and $|w-b_0|<\frac{3s}4+\frac s8+\frac t2<s$. In the part $\varrho>\frac t{16}$ of this sector we compare $h$ with the harmonic function
\[
g(p+i\varrho e^{i\psi})=\frac25\Bigl[\Bigl(\frac t{16\varrho}\Bigr)^\mu-\Bigl(\frac{t\varrho}{16(3s/4)^2}\Bigr)^\mu\Bigr]\cos\mu\psi .
\]
It vanishes for $|\psi|=\psi_0$ and for $\varrho=\frac{3s}4$, and it is at most $\frac25$ for $\varrho=\frac t{16}$. So $h\ge g$ there. For $\xi=p+i\varrho e^{i\psi}$ we have $0.49s\le\varrho\le0.52s$ and $|\tan\psi|\le0.26$. Since $1<\mu\le1+\eta$, it follows that $\omega(J_b)=h(\xi)\ge g(\xi)\ge c(t/s)^\mu\ge c(t/s)^{1+\eta}$.

(c) \emph{Conclusion.} Let $b\in E$ and $w\in J_b$. The segment from $b+it$ to $w$ lies in $\overline\Omega$, its points have imaginary parts at least $\frac t2$, and its length is less than $t$. So \eqref{e:path} gives $|\varphi(b+it)|\le C_5|\varphi(w)|$ with an absolute constant $C_5$. Let $\lambda>0$ and $E_\lambda=\{b\in E:|\varphi(b+it)|\ge\lambda\}$. Let $b_1,\dots,b_n$ be a maximal system of points of $E_\lambda$ with mutual distances at least $\frac t4$. Then $|E_\lambda|\le\frac{nt}2$, the arcs $J_{b_i}$ are pairwise disjoint, and $|\varphi|\ge\lambda/C_5$ on them. By (a) and (b), $nc(t/s)^{1+\eta}\le2C_5|\varphi(\xi)|/\lambda$. Therefore
\[
|E_\lambda|\le C\,s\,\Bigl(\frac st\Bigr)^\eta\frac{|\varphi(\xi)|}\lambda,\qquad\text{and}\qquad E_\lambda=\emptyset\ \text{ if }\ \lambda>\Lambda:=C\Bigl(\frac st\Bigr)^{1+\eta}|\varphi(\xi)| .
\]
Since $\nu-1\ge\frac23$, we obtain
\[
\int_E|F(b+it)|\,db=\nu\int_0^\Lambda\lambda^{\nu-1}|E_\lambda|\,d\lambda\le C\,s\,\Bigl(\frac st\Bigr)^\eta|\varphi(\xi)|\,\Lambda^{\nu-1}\le C\,s\,\Bigl(\frac st\Bigr)^{\eta+(1+\eta)(\nu-1)}|\varphi(\xi)|^\nu .
\]
The exponent is $\nu-1+\eta\nu\le1-\frac\eps\pi+2\eta$, and $|\varphi(\xi)|^\nu=|F(\xi)|$.
\end{proof}

\begin{proof}[Proof of the lower bound]
Let $f$ be holomorphic in $\D$, $f(0)=0$, and $S=\int_{f^{-1}(\Sigma_\eps)}|f|\dA$. We show that $\|f\|_1\le C\eps^{-37}S$. Let $F(w)=f(e^{iw})$ and $\eta=\frac\eps{4\pi}<\frac1{10}$, so that the exponent in Lemma~\ref{l:good} is $1-\frac\eps{2\pi}$. For an interval $T\subset(0,2)$ let $S_F(T)=S(F;\{0\le u<2\pi,v\in T\})$; then $S_F(T)\le e^4S$. Since $f(0)=0\in Z$, Lemma~\ref{l:onescale} with $a=0$ and $R=0.49$ gives
\begin{equation}\label{e:top}
|f(z)|\le\frac C\eps S\quad(|z|\le0.49),\qquad|F(u+iv)|\le\frac C\eps S\quad(v\ge\tfrac34) .
\end{equation}
So it remains to estimate the integral of $|F(b+it)|$ over $0\le b<2\pi$, $0<t<\frac34$.

\emph{The stopping scale.} For $b\in\R$ and $0<r_1\le r_2$ let
\[
\Gamma(b;r_1,r_2)=\{u+iv:\ v\ge\eta|u-b|,\ r_1\le|u+iv-b|\le r_2\},
\]
a compact subset of $\H$. For $0<t<\frac34$ let $\sigma(b,t)$ be the supremum of all $\sigma\in[\frac t2,1]$ for which $\Gamma(b;\frac t2,\sigma)$ contains no bad point, and $\sigma(b,t)=\frac t2$ if there is no such $\sigma$. The function $\sigma$ is lower semicontinuous, because the set of the bad points is closed in $\H$. For the same reason, if $\sigma_0:=\sigma(b,t)<1$, then there is a bad point $w'\in \Gamma(b;\frac t2,\sigma_0)$, and $|w'-b|=\sigma_0$. In this case let $\gamma_{b,t}$ be the arc of the circle $\{|w-b|=\sigma_0\}$ from $b+i\sigma_0$ to $w'$. On this arc $\im w\ge\im w'\ge\frac{\eta\sigma_0}2$, and $\ell(\gamma_{b,t})\le\log\frac4\eta$.

Let $s_k=2^{-k-1}$, let $k(b,t)$ be the smallest $k\ge0$ with $\frac98s_k<\sigma(b,t)$, and $s(b,t)=s_{k(b,t)}$. Then $\frac98s(b,t)<\sigma(b,t)\le\frac94s(b,t)$.

\emph{Case 1: $s(b,t)<100t$ and $\sigma(b,t)=1$.} Then $t>\frac1{200}$, and the points of the segment from $b+it$ to $b+\frac{3i}4$ are good. By \eqref{e:path} and \eqref{e:top} we have $|F(b+it)|\le\frac C\eps S$. The contribution of these points to the integral is at most $\frac C\eps S$.

\emph{Case 2: $s(b,t)<100t$ and $\sigma_0=\sigma(b,t)<1$.} Then $\frac t2\le\sigma_0\le225t$. We go from $b+it$ on the vertical line to $b+i\sigma_0$ and then along $\gamma_{b,t}$, up to the first bad point $w''$. By \eqref{e:path}, $|F(b+it)|\le C\eta^{-32}|F(w'')|$. Moreover $\frac{\eta t}4\le\im w''\le1$. Hence, by \eqref{e:bad},
\[
t^2|F(b+it)|\le C\eta^{-34}\eps^{-1}S\bigl(F;D(w'',\tfrac14\im w'')\bigr)\le C\eta^{-34}\eps^{-1}S\bigl(F;\{|u-b|\le300t,\ \tfrac{\eta t}8\le v\le300t,\ v<2\}\bigr) .
\]
We divide by $t^2$ and integrate over $b$ and $t$. By Tonelli's theorem and the periodicity of $F$ the contribution of these points is at most
\[
C\eta^{-34}\eps^{-1}\,S_F((0,2))\,\sup_{0<v<2}\int_{v/300}^{8v/\eta}\frac{600t}{t^2}\,dt\le C\eta^{-35}\eps^{-1}S .
\]

\emph{Case 3: $s(b,t)\ge100t$.} Fix $t$ and $k$ with $s:=s_k\ge100t$, and let $X$ be the set of all $b\in\R$ with $k(b,t)=k$. We divide $[0,2\pi)$ into $\lceil8\pi/s\rceil$ intervals of equal length; this length is between $\frac s5$ and $\frac s4$. Let $I$ be one of them, $b_I$ its centre, and suppose that $X\cap I$ has positive measure. Let $E\subset X\cap I$ be compact and not empty. We apply Lemma~\ref{l:good} with $b_0=b_I$. If $w=u+iv\in\overline\Omega$ and $b$ is a point of $E$ nearest to $u$, then $v\ge\frac t2+\eta|u-b|$ and $|w-b|\le s+\frac s8$. So $w\in \Gamma(b;\frac t2,\frac98s)$, and $w$ is good because $\frac98s<\sigma(b,t)$. As $E$ is arbitrary, the lemma gives
\begin{equation}\label{e:interval}
\int_{X\cap I}|F(b+it)|\,db\le C\,s\,\Bigl(\frac st\Bigr)^{1-\frac\eps{2\pi}}|F(\xi_I)|,\qquad\xi_I=b_I+\frac{is}2 .
\end{equation}
To estimate $|F(\xi_I)|$ we take a point $b\in X\cap I$. If $\sigma(b,t)=1$, then $k=0$, and we go from $\xi_I$ on segments to $b+\frac{is}2$ and to $b+\frac{3i}4$. All these points are good, and $|F(\xi_I)|\le\frac C\eps S$ by \eqref{e:path} and \eqref{e:top}. If $\sigma_0=\sigma(b,t)<1$, we go from $\xi_I$ to $b+\frac{is}2$, to $b+i\sigma_0$, and then along $\gamma_{b,t}$, up to the first bad point $w''$. It lies on $\gamma_{b,t}$, since all points of $\Gamma(b;\frac t2,\sigma)$ are good for $\sigma<\sigma_0$. So $\frac{\eta s}2\le\im w''\le\frac94s$, and \eqref{e:path} and \eqref{e:bad} give
\[
s^2|F(\xi_I)|\le C\eta^{-34}\eps^{-1}S\bigl(F;D(w'',\tfrac14\im w'')\bigr)\le C\eta^{-34}\eps^{-1}S(F;Q_I),\qquad Q_I=\bigl\{|u-b_I|\le3s,\ \tfrac{\eta s}4\le v\le3s\bigr\} .
\]
We insert this in \eqref{e:interval} and sum over $I$. The translates of the sets $Q_I$ by multiples of $2\pi$ cover every point at most $C$ times, and for $k=0$ the number of the intervals $I$ is at most $C$. Hence
\[
\int_{X\cap[0,2\pi)}|F(b+it)|\,db\le\frac Cs\Bigl(\frac st\Bigr)^{1-\frac\eps{2\pi}}\Bigl(\eta^{-34}\eps^{-1}S_F\bigl([\tfrac{\eta s_k}4,3s_k]\bigr)+\one_{\{k=0\}}\eps^{-1}S\Bigr) .
\]
Now we integrate over $t\in(0,\frac s{100})$, where
\[
\frac1s\int_0^s\Bigl(\frac st\Bigr)^{1-\frac\eps{2\pi}}dt=\frac{2\pi}\eps,
\]
and sum over $k$. Every $v\in(0,2)$ is in $[\frac{\eta s_k}4,3s_k]$ for at most $C\log\frac1\eta$ values of $k$. So the contribution of Case~3 is at most $C\eta^{-35}\eps^{-2}S$.

As $\eta=\frac\eps{4\pi}$, the three cases and \eqref{e:top} give $\|f\|_1\le C\eps^{-37}S$.
\end{proof}
"""),
]


def main():
    src, dst = sys.argv[1:3]
    s = open(src, encoding="utf8").read()
    for tag, old, new in FIXES:
        n = s.count(old)
        assert n == 1, (tag, n, old[:80])
        s = s.replace(old, new)
    open(dst, "w", encoding="utf8").write(s)


main()
