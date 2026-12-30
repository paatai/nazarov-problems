Curated by Paata Ivanisvili

# N165, statements A7: level 2 hints (definitions and statements of the key lemmas, without their proofs)

Taken word for word from the constructor's text (LaTeX), 30 December 2026. Proofs are removed. Task: prove each statement yourself, then derive Statement 2 (Theorem t:main below) and Statement 1. If a statement is false or needs an extra hypothesis, say so. Everything that you prove counts at level 2.

\section{Setting}\label{s:0}
Fix $\eps\in(0,\frac1{100}]$. Let $0<\kappa\le\kappa_0(\eps)$, $\ell=\log\frac1\kappa$, and
\[
a=\kappa^\eps,\qquad D=\lfloor\ell^8\rfloor,\qquad D_3=\kappa^{-\eps/2},\qquad D_2=D\lceil\kappa^{-\eps}\rceil .
\]
$c,C$ are positive constants that depend only on $\eps$ (and on the number of derivatives, if derivatives are estimated); $\ell^C$ is a power of $\ell$ with such an exponent; both may change from line to line. We consider
\begin{equation}\label{SQG}
\Theta_t+u\cdot\nabla\Theta+\kappa\Lambda\Theta=0,\qquad u=\nabla^\perp\psi=(-\partial_2\psi,\partial_1\psi),\quad\psi=\Lambda^{-1}\Theta .
\end{equation}

\begin{theorem}\label{t:main}
For $0<\kappa\le\kappa_0(\eps)$ there is a smooth function $\Theta_0$, odd in $x_1$ and periodic with the periods $2D$ in $x_1$ and $2D_2$ in $x_2$, such that $\|\Theta_0\|_\infty\le1$, $\|\nabla\Theta_0\|_\infty\le C\ell$, and the solution of \eqref{SQG} satisfies $\|\nabla\Theta(t)\|_\infty\ge\kappa^{-1+3\eps}$ for some $t\le C\ell$.
\end{theorem}

\emph{Domain.} All functions are functions on the cylinder $\mathsf C=(\R/2D\Z)\times\R$ and odd in $x_1$; so they are also odd with respect to $x_1=D$. The solution $\Theta(\cdot,t)$ is in addition $2D_2$-periodic in $x_2$. Let $H=(0,D)\times\R$, $k(z)=\frac1{2\pi}|z|^{-3}$. Let $p_s$ be the heat kernel of $H$ with zero boundary values. From $\Lambda^{-1}=\pi^{-1/2}\int_0^\infty s^{-1/2}e^{s\Delta}ds$ and $\Lambda=\frac1{2\sqrt\pi}\int_0^\infty s^{-3/2}(1-e^{s\Delta})ds$ we get for bounded odd $f$ and $x\in H$
\begin{equation}\label{kern}
\Lambda^{-1}f(x)=\int_Hg(x,y)f(y)\,dy,\qquad\Lambda f(x)=\int_H(f(x)-f(y))k^-(x,y)\,dy+e(x_1)f(x)
\end{equation}
(the second formula for $f\in C^{1,\alpha}_{loc}$, principal value), where $g,k^-$ are symmetric, depend on $x_2,y_2$ only through $|x_2-y_2|$,
\[
0<g\le\frac1{2\pi|x-y|},\quad0<k^-\le k(x-y),\quad e(x_1)\ge\frac c{x_1}\ (0<x_1\le\tfrac D2),\quad e(D-x_1)=e(x_1),
\]
and $|\nabla^jg|\le C|x-y|^{-1-j}e^{-c|x-y|/D}$, $k^-\le C|x-y|^{-3}e^{-c|x-y|/D}$. (The bounds from above follow from $p_s\le\frac1{4\pi s}e^{-|x-y|^2/4s}$ and $p_s\le Cs^{-1}e^{-|x-y|^2/Cs-cs/D^2}$; $e$ is the killing rate, which is larger than for the half-plane, where it is $\frac2{\pi x_1}$.) By domain monotonicity of heat kernels $g$ is at least the corresponding kernel of every subdomain.

\emph{Hypothesis for contradiction.} Let $T_0=C_0\ell$ with a constant $C_0$ chosen in Section~\ref{s:4}. We assume
\begin{equation}\label{hyp}
\|\nabla\Theta(t)\|_\infty\le\kappa^{-1}\qquad(0\le t\le T_0).
\end{equation}
Then $\|u\|_\infty\le C\ell$ for $t\le T_0$, by \eqref{kern} and $|\Theta|\le1$ (split the integral at $|x-y|=\kappa$).

\emph{Overview.} Section~\ref{s:1}: a steady flow (without dissipation) with a hyperbolic point $O$ at the origin. Near the axes $\Theta_*=0$. The fluid that comes to $O$ along the $x_1$-axis has started far away on the same axis, and the fluid that leaves along the $x_2$-axis does not come back before the time $T_0$. Section~\ref{s:2}: this flow is stable for the time $T_0$ up to errors that are powers of $\kappa$. Section~\ref{s:3}: near the axes $|\Theta|\le Ca$. Section~\ref{s:4}: a small front $\eta_0\approx a\operatorname{sgn}x_1$ on the $x_2$-axis is compressed by the strain at $O$ to the width $\kappa^{1-\eps}$. Up to this width the dissipation, the velocity of the front itself and the change of the background are small perturbations of the transport by the steady flow; iteration gives an approximate front $B$ with an error $\kappa^K$, for every $K$. Section~\ref{s:5}: $\Theta$ stays close to $B$, because the distance of the level lines of $\Theta$ and $B$ grows at most like a fixed power of $\kappa^{-1}$. For this we use a functional $p$, a density of wave activity (cf.\ the paper of the project for the history), in a form in which the dissipation has a sign for every reference function $B$.

\emph{Order of the constants.} $\eps$; the absolute constants $C_0$ and $C_3$ (Section~\ref{s:5}); $K$; $N$; $k_0=2N+4$; $C_1$ (Section~\ref{s:4}); $\kappa_0$. Every constant depends only on those before it.
\section{A steady flow with a hyperbolic point}\label{s:1}
Let $F(s)=\operatorname{sgn}(s)\min\{1,(|s|-1)_+\}$ and $\Phi(s)=\int_0^sF$. $F$ is odd, non-decreasing, $1$-Lipschitz, and $F=0$ on $[-1,1]$.

\begin{proposition}\label{p:kink}
There is an absolute constant $A>0$ such that for large $D$ there is $\psi_*\in C^{1}(\mathsf C)$, odd in $x_1$ and in $x_2$, with $\Lambda\psi_*=F(\psi_*)=:\Theta_*$ and the following properties. Let $u_*=\nabla^\perp\psi_*$, $\varphi_*(x_2)=u_{*2}(0,x_2)=\partial_1\psi_*(0,x_2)$, $U_0(x_1)=-u_{*1}(x_1,0)=\partial_2\psi_*(x_1,0)$.
\begin{enumerate}
\item[(a)] $\partial_2\psi_*\ge0$ on $H$; $\psi_*(D-x_1,x_2)=\psi_*(x)$; $\partial_1\psi_*\ge0$ for $0<x_1<\frac D2$, $x_2>0$.
\item[(b)] $\Theta_*=1$ on $E=\{A\le x_1\le D-A,\ x_2\ge A\}$. $|\psi_*|\le CD$, $|\nabla\psi_*|\le C\log D$. For $0<x_1\le\frac D2$, $x_2>0$: $\psi_*(x)\ge c\min\{1,x_1\}\min\{1,x_2\}$.
\item[(c)] $\varphi_*'\ge0$ on $\R$ and $\varphi_*'\ge c$ on $[-1,1]$; $U_0'\ge0$ on $[0,\frac D2)$ and $U_0'\ge c$ on $[0,1]$. So $\varphi_*(s)\ge c\min\{1,s\}$ and $U_0(s)\ge c\min\{1,s\}$ for $s>0$ ($s\le\frac D2$ for $U_0$).
\item[(d)] For $m\ge1$: $|\nabla^m\psi_*|\le C(\log D)^m$ on $\{|\psi_*|\le\frac34\}$, and $|\nabla^m\psi_*|\le C$ on $\{|\psi_*|\le\frac34,\ |x|\le2\}$.
\end{enumerate}
\end{proposition}

(proof omitted)

\emph{Leaves.} Let $\psi_\infty(x_1)=\lim_{x_2\to\infty}\psi_*(x)$ and $\psi_n^\infty(x_1)=\lim_{x_2\to\infty}\psi_n(x)$ (monotone limits). By dominated convergence $\Lambda\psi_\infty=F(\psi_\infty)$, $\psi_{n+1}^\infty=\Lambda^{-1}F(\psi_n^\infty)$, $\psi_0^\infty=\Lambda^{-1}\operatorname{sgn}$; the sequence $\psi_n^\infty$ decreases to a function $\psi_m\ge\psi_\infty$ with $\Lambda\psi_m=F(\psi_m)$.

\begin{lemma}\label{l:limit}
$\psi_m=\psi_\infty$ if $D$ is large.
\end{lemma}
(proof omitted)

\begin{lemma}\label{l:far}
For $x_2\ge D^3$ we have $|\psi_\infty-\psi_*|+|\nabla(\psi_\infty-\psi_*)|\le e^{-x_2/D^2}$ if $D$ is large. On $\{|\psi_\infty|\le\frac34\}$ the same holds for the derivatives of order $m$, with $Ce^{-x_2/D^2}$ on the right.
\end{lemma}
(proof omitted)

\emph{The periodic background.} Since $\psi_*$ is odd with respect to $x_1=0$ and even with respect to $x_1=\frac D2$, we have $\psi_*(x_1+D,x_2)=-\psi_*(x)$. Let $\Theta_b$, $\psi_b$ be the functions on $\mathsf C$ with
\begin{equation}\label{per}
f(x_1+D,x_2+D_2)=f(x)
\end{equation}
that are equal to $\Theta_*$, $\psi_*$ for $|x_2|\le\frac14D_2$, equal to $F(\psi_\infty)$, $\psi_\infty$ for $\frac14D_2+1\le x_2\le\frac12D_2$ and to the negatives of these functions for $-\frac12D_2\le x_2\le-\frac14D_2-1$, with a smooth partition of unity in between. By Lemma~\ref{l:far}
\begin{equation}\label{bstar}
|\Theta_b-\Theta_*|+|\psi_b-\psi_*|+|\nabla(\psi_b-\psi_*)|\le e^{-\kappa^{-\eps/2}}\qquad\text{for }|x_2|\le\tfrac34D_2 ,
\end{equation}
and all statements of Proposition~\ref{p:kink}(d) hold for $\psi_b$. The equation \eqref{SQG} and the class of odd functions are invariant under translations by $D$ in $x_1$ and by any number in $x_2$; so near $x_2=D_2$ the background is a steady state of the same kind.
\section{Stability for a time of order \texorpdfstring{$\log(1/\kappa)$}{log(1/kappa)}}\label{s:2}
Let $|z_0|\le\frac12D_2$ and $\varrho(x_2)=\exp\{-(1+(x_2-z_0)^2/D_3^2)^{1/2}\}$. So $|\varrho'|\le\varrho/D_3$, $\varrho(y_2)\le e^{|x_2-y_2|/D_3}\varrho(x_2)$ and $\int_{\mathsf C}\varrho\le CDD_3$.

\emph{A family of leaves.} For $x\in H$ let $\Psi^\lambda(x)=\psi_*(x_1,x_2+\tan\frac{\pi\lambda}2)$ if $|\lambda|<1$. For $1\le\lambda\le2$ let $\Psi^\lambda$ be a path from $\psi_\infty$ to $\psi_0^\infty$ that runs through all $\psi_n^\infty$ and is linear between $\psi_{n+1}^\infty$ and $\psi_n^\infty$; let $\Psi^\lambda=(\lambda-1)\psi_0^\infty$ for $\lambda\ge2$, and $\Psi^\lambda=-\Psi^{-\lambda}$ for $\lambda\le-1$. By (a) and Lemma~\ref{l:limit} $\lambda\mapsto\Psi^\lambda(x)$ is continuous, non-decreasing and onto $\R$; $\Psi^0=\psi_*$. Moreover
\begin{equation}\label{leaf}
\Lambda\Psi^\lambda-F(\Psi^\lambda)\ \begin{cases}=0,&|\lambda|<1,\\ \ge0,&\lambda\ge1,\\ \le0,&\lambda\le-1.\end{cases}
\end{equation}
For $\Psi=(1-s)\psi_{n+1}^\infty+s\psi_n^\infty$ this holds because $\Lambda\Psi\ge\Lambda\psi^\infty_{n+1}=F(\psi_n^\infty)\ge F(\Psi)$ (note that $\Lambda\psi_n^\infty\ge\Lambda\psi_{n+1}^\infty$), and $\Lambda((\lambda-1)\psi_0^\infty)=\lambda-1\ge1\ge F$ for $\lambda\ge2$.

\begin{lemma}\label{l:min}
Let $h$ be a $C^{1,1/4}$ function on $\mathsf C$, odd in $x_1$, with $|h|\le\ell^C$, $|\nabla h|\le\ell^C$. Then
\[
J_\varrho(h):=\frac12\int_{\mathsf C}\varrho\,h\Lambda h-\int_{\mathsf C}\varrho\,[\Phi(\psi_*+h)-\Phi(\psi_*)-F(\psi_*)h]\ \ge\ -\frac{\ell^C}{D_3}\int_{\mathsf C}\varrho|h| .
\]
\end{lemma}

(proof omitted)

\begin{proposition}\label{p:stab}
Let $\Theta$ be a solution of \eqref{SQG} as in Section~\ref{s:0}, with $\|\Theta_0\|_\infty\le1$, \eqref{hyp}, and $|\Theta_0-\Theta_b|\le4a$. Then for $0\le t\le T_0$ and every $z_0\in\R$
\[
\int_{|x_2-z_0|\le D_3}\bigl(|\Theta-\Theta_b|^2+|\psi-\psi_b|^2\bigr)dx\le\kappa^{\eps/5}.
\]
\end{proposition}

(proof omitted)

\begin{remark}
There is no spectral gap in this argument, and no modulation: the drift of the flow in the $x_2$-direction is contained in $y$, which may grow linearly in time.
\end{remark}
\section{Large values stay away from the axes}\label{s:3}
\begin{lemma}\label{l:size}
Let $\Theta$ be as in Proposition~\ref{p:stab}. There is $C$ (depending on $\eps$) with $|\Theta(x,t)|\le Ca$ for $|\psi_b(x)|\le\frac12$ and $0\le t\le T_0$.
\end{lemma}
(proof omitted)
\section{The equation near the axes and an approximate front}\label{s:4}
\subsection{Data} Let $r=a$, and let $\eta_0\in C^\infty(\R)$ be odd, $2D$-periodic, even with respect to $\frac D2$, $\eta_0(x_1)=\frac{2a}\pi\arctan\frac{x_1}r$ for $|x_1|\le\frac D4$, $|\eta_0|\le a$, $|\eta_0'|\le1$. Let $K\ge1$ be an integer, fixed in Section~\ref{s:5}; it depends only on $\eps$. The datum is
\begin{equation}\label{datum}
\Theta_0=(1-2a)\Theta_b+\eta_0(x_1),\quad\text{convolved with a radial mollifier at the scale }\kappa^{10K}.
\end{equation}
It is smooth, odd in $x_1$, has the periods $2D$, $2D_2$, $\|\Theta_0\|_\infty\le1$, $\|\nabla\Theta_0\|_\infty\le C\log D$, $|\Theta_0-\Theta_b|\le4a$. So Proposition~\ref{p:stab} and Lemma~\ref{l:size} apply.

\subsection{Localization} Let $s_1=\ell^{-C_1}$, $L=\ell^4$, $\iota=\ell^{-3C_1}$, where $C_1$ is large; it depends only on $\eps$ (it is larger than the constants $C$ in the exponents of $\log D$ and $\ell$ that occur in the estimates of $u_*$ below up to the order $k_0$, a number that depends on $K$ and $\eps$). For $1\le\lambda\le2$ let
\[
\mathcal D_\lambda=\{x:\ |\psi_*(x)|<\lambda s_1,\ |x_1|<\lambda L,\ |x_2|<\lambda L\},\qquad\mathcal D_\sharp=\{x:\ |\psi_*(x)|<2s_1,\ |x_1|,|x_2|<\tfrac52L\}.
\]
By Proposition~\ref{p:kink}(b) $\min\{1,|x_1|\}\min\{1,|x_2|\}\le Cs_1$ on $\mathcal D_\sharp$. Let $\vartheta$ be a radial cut-off, $\vartheta=1$ on $B(0,\frac12)$, $\vartheta=0$ outside $B(0,1)$, $q_1(z)=\frac{\vartheta(z/\iota)}{2\pi|z|}$, $k_1=\vartheta(\cdot/\iota)k$, $\kappa_\iota=\kappa\int(k-k_1)\le\ell^C\kappa$, and
\[
v[f]=\nabla^\perp(q_1*f),\qquad\Lambda_1f(x)=\int(f(x)-f(x+z))k_1(z)\,dz,\qquad g=\kappa\,(k-k_1)*\Theta .
\]
On $\mathcal D_\sharp$ the solution satisfies
\begin{equation}\label{loc}
\Theta_t+(u_*+V+v[\Theta])\cdot\nabla\Theta+\kappa\Lambda_1\Theta+\kappa_\iota\Theta=g,\qquad V=\nabla^\perp\bigl[(\Lambda^{-1}-q_1*)(\Theta-\Theta_b)+\Lambda^{-1}(\Theta_b-\Theta_*)\bigr],
\end{equation}
because $\Lambda^{-1}\Theta=\psi_*+\Lambda^{-1}(\Theta_b-\Theta_*)+\Lambda^{-1}(\Theta-\Theta_b)$, and $\Theta_b=\Theta_*=0$ within the distance $\iota$ of $\mathcal D_\sharp$. The functions $V_1$ and $g$ are odd in $x_1$. The function $\Theta_b-\Theta_*$ vanishes for $|x_2|\le\frac14D_2$, so by \eqref{bstar} and the exponential decay of the kernel its part of $V$ is at most $e^{-\kappa^{-\eps/3}}$ on $\mathcal D_\sharp$, with all derivatives. The other kernels of $V$ and $g$ are smooth. So by Proposition~\ref{p:stab}, for all orders $m\le k_0$,
\begin{equation}\label{Vg}
|\nabla^mV|\le\kappa^{\eps/11},\qquad|\nabla^mg|\le\ell^C\kappa .
\end{equation}
By Lemma~\ref{l:size} and \eqref{hyp}, $|\Theta|\le Ca$ and $|v[\Theta]|\le Ca\ell$ on $\mathcal D_\sharp$.

\subsection{The steady flow near the axes} Let $X(s)=X(s;t,x)$ be the trajectory of $u_*$ with $X(t)=x$. The speed is at most $C\log D$, $\psi_*$ is constant along it. So for $x\in\mathcal D_\sharp$, $0\le s\le t\le C\ell$, it stays in $\mathcal D^*=\{|\psi_*|<2s_1,\ |x_1|,|x_2|<3L\}$. We write $\gamma=(\log D)^C$ for factors that may change from line to line; $\gamma\le\ell^{o(1)}$. We use Proposition~\ref{p:kink}: $u_{*1}$ is odd in $x_1$ and even in $x_2$, $u_{*2}$ is even in $x_1$ and odd in $x_2$; on both axes
\begin{equation}\label{axes}
\partial_1u_{*1}(0,x_2)=-\varphi_*'(x_2)\le0,\qquad\partial_1u_{*1}(x_1,0)=-U_0'(x_1)\le0 .
\end{equation}

\emph{Width.} For $|x_2|\le3L$ let $h(x_2,t)=r\exp\bigl(-\int_0^t\varphi_*'(X_2(s))ds\bigr)$, $X(s)=X(s;t,(0,x_2))$. Then $h\le r$, $(\partial_t+\varphi_*\partial_2)h=-\varphi_*'h$, and since $\frac d{ds}\log|\varphi_*(X_2)|=\varphi_*'(X_2)$,
\begin{equation}\label{h}
h(x_2,t)=r\,\frac{\varphi_*(X_2(0))}{\varphi_*(x_2)},\qquad\Bigl|\frac{\partial_2h}h\Bigr|=\Bigl|\frac{\varphi_*'(X_2(0))-\varphi_*'(x_2)}{\varphi_*(x_2)}\Bigr|\le\gamma,
\end{equation}
with the bound $C$ for $|x_2|\le2$ ($\varphi_*'$ is even). Let $\rho(x,t)=\min\{1,|x_1|+h(x_2,t)\}$. \emph{The time $T$} is the first time at which $\min_{|x_2|\le3L}h(x_2,T)=\kappa^{1-\eps}$. As $h(0,t)=re^{-\sigma t}$, $\sigma=\varphi_*'(0)\ge c$, we have $T\le\sigma^{-1}\ell$; we take $C_0=1/c$ in Section~\ref{s:0}. If $|x_2|\ge\ell^2$, then $|X_2(0)|\ge1$ and $h\ge r/\gamma$; so the minimum is attained at a point $x_2^*$ with $|x_2^*|\le\ell^2$.

\begin{lemma}\label{l:flow}
Let $x\in\mathcal D_\sharp$, $0\le s\le t\le T$, $X=X(s;t,x)$, $\rho=\rho(x,t)$, $\rho_s=\rho(X,s)$. For $1\le i+j\le k_0$
\[
|\partial_1^i\partial_2^jX_1|\le\ell^C\rho_s\rho^{-i},\qquad|\partial_1^i\partial_2^jX_2|\le\ell^C\rho^{-i},\qquad\text{and}\qquad\partial_1X_1\ge c\,\rho_s/\rho .
\]
Moreover $|X_1(0;t,x)|\le CL|x_1|\,r/h(x_2,t)$, and $|X_1(0;t,x)|\ge c|x_1|r/h(x_2,t)$ if $|X_1(0;t,x)|\le\frac12$.
\end{lemma}
(proof omitted)

\subsection{Classes of functions} Let $\Xi(x,t)=X_1(0;t,x)$, an odd function of $x_1$, and
\[
\cG(x,t)=\frac{a\,r}{r+|\Xi(x,t)|}\,;\qquad\frac{ar}{4L}\le\cG\le a .
\]
$\cG$ is constant along the trajectories of $u_*$. By the last statement of Lemma~\ref{l:flow} and $h\le r$, $h\ge\kappa^{1-\eps}$,
\begin{equation}\label{Grho}
\frac a{\rho(x,t)}\le\frac{CL\,\cG(x,t)}{h(x_2,t)}\le\ell^C\kappa^{-1+\eps}\cG(x,t).
\end{equation}
Let $\lambda_n=2-\frac n{8N}$, $0\le n\le 4N$, and $\mathcal D^{(n)}_t=\{|\psi_*|<\lambda_ns_1,\ |x_1|,|x_2|<\lambda_nL+C_2\ell(T-t)\}$ with $C_2\ell\ge\|u_*\|_\infty$ on $\mathcal D^*$; so $\mathcal D^{(n)}_t\subset\mathcal D_\sharp$. These domains are backward invariant: if $x\in\mathcal D^{(n)}_t$, then $X(s;t,x)\in\mathcal D^{(n)}_s$. The $\iota$-neighbourhood of $\mathcal D^{(n+1)}_t$ lies in $\mathcal D^{(n)}_t$. For $m\ge0$, $\mathsf M>0$ let $\mathfrak S_m(\mathsf M)$ be the set of the functions $f$ on $\bigcup_t\mathcal D^{(n)}_t\times\{t\}$, odd in $x_1$, with
\[
|\partial_1^i\partial_2^jf|\le\mathsf M\rho^{-i}\cG\qquad(0\le i+j\le m).
\]
Let $\mathfrak S'_m(\mathsf M)$ be defined in the same way, with the condition $|f|\le\mathsf Ma$ for $i=j=0$. On a disc $B(x,\ell^{-C}\rho(x,t))$ the functions $\rho$ and $\cG$ change at most by the factor $2$, by \eqref{h} and Lemma~\ref{l:flow}.

\begin{lemma}\label{l:transport}
If $f_t+u_*\cdot\nabla f=S$ on $\mathcal D^{(n)}$, $f(\cdot,0)=0$ and $S\in\mathfrak S_m(\mathsf M)$, then $f\in\mathfrak S_m(\ell^C\mathsf M)$. The function $B^{(0)}=\eta_0(\Xi)$ is in $\mathfrak S'_m(\ell^C)$, $B^{(0)}_t+u_*\cdot\nabla B^{(0)}=0$ and $B^{(0)}=\eta_0$ at $t=0$. Here $m\le k_0$.
\end{lemma}
(proof omitted)

\begin{lemma}\label{l:ops}
Let $f\in\mathfrak S'_{m+2}(\mathsf M)$ on $\mathcal D^{(n)}$ (in particular this holds if $f\in\mathfrak S_{m+2}(\mathsf M)$), $m+2\le k_0$. Then on $\mathcal D^{(n+1)}$ for $i+j\le m$
\begin{gather*}
|v_1[f]|\le\ell^C\mathsf Ma|x_1|,\qquad|\partial_1^i\partial_2^jv_1[f]|\le\ell^C\mathsf Ma\,\rho^{1-i},\qquad|\partial_1^i\partial_2^jv_2[f]|\le\ell^C\mathsf Ma\,\rho^{-i},\\
|\partial_1^i\partial_2^j\kappa\Lambda_1f|\le\kappa^\eps\ell^C\mathsf M\rho^{-i}\cG .
\end{gather*}
\end{lemma}
(proof omitted)

\subsection{The approximate front}\label{ss:B} Put $c_2=\frac\eps{12}$. For $1\le n\le N$ let $B^{(n)}$ be the solution of $B^{(n)}_t+u_*\cdot\nabla B^{(n)}=S^{(n)}$, $B^{(n)}(\cdot,0)=0$,
\[
S^{(n)}=-(V\cdot\nabla+\kappa\Lambda_1+\kappa_\iota)B^{(n-1)}-\sum_{i+j=n-1}v[B^{(i)}]\cdot\nabla B^{(j)}+\delta_{n1}\,g .
\]
\begin{proposition}\label{p:front}
Let $k_0=2N+4$. Then $B^{(n)}\in\mathfrak S_{k_0-2n}(\kappa^{nc_2})$ on $\mathcal D^{(n)}$ for $1\le n\le N$ and small $\kappa$. Let $B=\sum_{n=0}^NB^{(n)}$, $b=\partial_1B$, $U=u_*+V+v[B]$. Then on $\mathcal D^{(N+1)}$
\begin{equation}\label{Beq}
B_t+U\cdot\nabla B+\kappa\Lambda_1B+\kappa_\iota B=g+S_B,\qquad|S_B|\le\kappa^{Nc_2}\cG,
\end{equation}
$B(\cdot,0)=\eta_0$, $|B|\le2a$, and
\begin{equation}\label{Bprop}
\ell^{-C}\rho^{-1}\cG\le b\le\ell^C\rho^{-1}\cG,\qquad|\partial_2B|\le\ell^C\cG .
\end{equation}
\end{proposition}
(proof omitted)
\section{Stability of the front and end of the proof}\label{s:5}
Let $w=\Theta-B$ on $\mathcal D_{3/2}\times[0,T]$; note that $\mathcal D_{3/2}$ and its $\iota$-neighbourhood lie in $\mathcal D^{(N+1)}_t$. We have $|w|\le Ca$, $|\nabla w|\le2\kappa^{-1}$, and so $|v[w]|\le Ca\ell$ on $\mathcal D_{3/2-1/100}$. By \eqref{loc} and \eqref{Beq} $u=u_*+V+v[\Theta]=U+v[w]$.

\subsection{The functional} Let $\mathbf e_1=(1,0)$, $d=\ell^{-2C_1}$ and for $x\in\mathcal D_{3/2}$
\begin{equation}\label{p}
p(x,t)=\max_{|e|\le d}P(x,t;e),\qquad P(x,t;e)=e\,\Theta(x,t)-\int_0^eB(x+s\mathbf e_1,t)\,ds .
\end{equation}
(The points $x+s\mathbf e_1$ lie in $\mathcal D^{(N+1)}_t$, because $|\nabla\psi_*|\,d\le\ell^{-C_1-1}$.) $p\ge P(x,t;0)=0$, and $p$ is Lipschitz continuous. If $e$ is the maximum point, then $e$ has the sign of $w(x)$; if $|e|<d$, then $\Theta(x)=B(x+e\mathbf e_1)$; if $e=d$, then $\delta_w:=\Theta(x)-B(x+d\mathbf e_1)\ge0$ (for $e=-d$ let $\delta_w=\Theta(x)-B(x-d\mathbf e_1)\le0$; $\delta_w=0$ if $|e|<d$). So
\begin{equation}\label{pw}
w(x)=\int_0^eb(x+s\mathbf e_1)ds+\delta_w,\qquad p(x)=\int_0^es\,b(x+s\mathbf e_1)ds+e\,\delta_w ,
\end{equation}
where both terms of $p$ are $\ge0$.

\begin{lemma}\label{l:pw}
On $\mathcal D_{3/2}$: $\rho w^2\le\ell^Ca\,p$, $\ a|\delta_w|\le\ell^Ca\,p$, $\ e^2\le\ell^C\kappa^{-2\eps}p$.
\end{lemma}
(proof omitted)

\subsection{Evolution of \texorpdfstring{$p$}{p}} Let $x\in\mathcal D_{5/4}$, and let $p$ be differentiable at $(x,t)$, with the maximum point $e$. The function $p-P(\cdot,\cdot;e)\ge0$ vanishes at $(x,t)$. So the derivatives of $p$ there are those of $P(\cdot,\cdot;e)$, with $e$ fixed. By \eqref{loc}, \eqref{Beq} and $u=U+v[w]$ we get $p_t+u\cdot\nabla p=I_1+I_2+I_3+I_4$, where $x_s=x+s\mathbf e_1$ and
\begin{align*}
I_1&=\int_0^e(U(x_s)-U(x))\cdot\nabla B(x_s)\,ds,\qquad I_2=-v[w](x)\cdot\int_0^e\nabla B(x_s)\,ds,\\
I_3&=-\kappa\Bigl(e\,\Lambda_1\Theta(x)-\int_0^e\Lambda_1B(x_s)\,ds\Bigr),\\
I_4&=-\kappa_\iota\int_0^e(\Theta(x)-B(x_s))\,ds+\int_0^e(g(x)-g(x_s))\,ds-\int_0^eS_B(x_s)\,ds .
\end{align*}

\begin{lemma}\label{l:I}
With a constant $C_3$ that depends only on $\eps$, not on $K$, for small $\kappa$
\[
p_t+u\cdot\nabla p+\kappa\Lambda_1p\le C_3\,p-w\,v_1[w]+\ell^C\rho|w||v_2[w]|+\kappa^{Nc_2}.
\]
\end{lemma}
(proof omitted)

\subsection{The weighted integral} Let $\chi\in C^\infty(\R)$ be non-decreasing, $\chi=0$ on $(-\infty,\frac12]$, $\chi=1$ on $[1,\infty)$, and
\[
\omega(x)=\chi_c(x)\exp\Bigl\{-2K\ell\Bigl[\chi\Bigl(\frac{|\psi_*(x)|}{s_1}\Bigr)+\chi\Bigl(\frac{|x_1|}L\Bigr)+\chi\Bigl(\frac{|x_2|}L\Bigr)\Bigr]\Bigr\},
\]
where $\chi_c$ is a smooth cut-off, $\chi_c=1$ on $\mathcal D_1$, $\chi_c=0$ outside $\mathcal D_{9/8}$, $|\nabla^m\chi_c|\le\ell^C$ for $m\le2$. So $\omega=1$ on $\mathcal D_{1/2}$, and $\omega\le\kappa^{2K}$ outside $\mathcal D_1$. Where $\chi_c=1$, $|\nabla^m\omega|\le(\ell^{C_1+3})^m\omega$, $m\le2$; since $\iota\,\ell^{C_1+3}\le1$, $\omega$ changes on discs of radius $\iota$ at most by a constant factor, up to an error $\le\kappa^{2K}$. Let $\mathcal W(t)=\int\omega p\,dx$. We have $0\le p\le1$, and the domains have the area $\le\ell^C$.

\begin{lemma}\label{l:A2}
$\int\omega\rho\,v_2[w]^2dx\le\ell^C\int\omega\rho w^2dx+\kappa^K$.
\end{lemma}
(proof omitted)

\begin{proposition}\label{p:W}
If $K$ is large (depending on $\eps$), then $\mathcal W(T)\le\kappa^{10}$.
\end{proposition}
(proof omitted)

