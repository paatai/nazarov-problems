# Curated by Paata Ivanisvili
# Optional additions of paper audit 2 as exact replacements. Each old text occurs exactly once in the
# text of main.tex after fixes.diff. Usage: python3 optional_additions.py IN.tex OUT.tex 1 2 3 4
# (any subset of the numbers).
#  1 example for one-sided level sets (new Proposition after Proposition 7.1)
#  2 Theorem 3 also for x_3=|x_1|x_5
#  3 remark: V_J is the negative of the smallest cost
#  4 a single weight, both kinds of level sets: the constants of the two classes are equal (new Theorem 4 and Section 6)
import sys

O1, O2, O3 = [], [], []

# ---------------------------------------------------------------- O1: example for one-sided level sets
O1.append((r'For two-sided level sets an example shows that in general the weight has to be rearranged.',
           r'Examples show that in general the weight has to be rearranged.'))
O1.append((r'In general one cannot take $\tilde w=w$: Proposition~\ref{prop:example} contains an example for $G=\R\setminus(-1,1)$.',
           r'In general one cannot take $\tilde w=w$: Propositions~\ref{prop:example} and~\ref{prop:example1} contain examples for $G=\R\setminus(-1,1)$ and for $G=[1,\infty)$.'))
O1.append((r'Proposition~\ref{prop:example} shows only that the replacement in Theorem~\ref{thm:main} is not always possible with $\tilde w=w$.',
           r'Propositions~\ref{prop:example} and~\ref{prop:example1} show only that the replacement in Theorem~\ref{thm:main} is not always possible with $\tilde w=w$.'))
O1.append((r'In this section $G=\R\setminus(-1,1)$. We show that Theorem~\ref{thm:main} becomes false if one requires $\tilde w=w$.',
           r'We show that, for both sets $G$, Theorem~\ref{thm:main} becomes false if one requires $\tilde w=w$. We begin with $G=\R\setminus(-1,1)$.'))
NEW1 = r"""The sum is at least $-\frac7{12}-\frac5{66}=-\frac{29}{44}$.
\end{proof}

The same phenomenon occurs for $G=[1,\infty)$.

\begin{proposition}\label{prop:example1}
Let $w=1$ on $I_-$ and $w=\frac32$ on $I_+$. For step functions $\varphi$, $\psi$ on $I$ put
\[
\Pi_1(\varphi,\psi)=\frac1{|I|}\Bigl(w\{\psi\ge1\}-\int_I|\varphi|\,w\Bigr).
\]
\begin{enumerate}
\item[(i)] If $\av\varphi_I=2$, $\av\psi_I=-3$ and $\psi$ is a transform of $\varphi$ with multipliers in $\{-1,1\}$, then $\Pi_1(\varphi,\psi)\le-\frac9{16}-\frac{3\sqrt6}8<-\frac{59}{40}$.
\item[(ii)] For every $\eta>0$ there are step functions $\varphi$, $\psi$ with $\av\varphi_I=2$, $\av\psi_I=-3$ such that $\psi$ is a transform of $\varphi$ with multipliers in $[-1,1]$ and $\Pi_1(\varphi,\psi)>-\frac{59}{40}-\eta$.
\end{enumerate}
\end{proposition}

If $\tilde\varphi$, $\tilde\psi$ satisfied (b) and (c) of Theorem~\ref{thm:main} with $G=[1,\infty)$ and $\tilde w=w$, then $\Pi_1(\tilde\varphi,\tilde\psi)\ge\Pi_1(\varphi,\psi)-2\delta/|I|$. This is again a contradiction for the functions in (ii), if $\eta$ and $\delta$ are small.

\begin{proof}
We use the coordinates $p$ and $q$. Let $U_1(p,q)$ be the supremum of $|\{\tilde\psi\ge1\}|-\int_0^1|\tilde\varphi|$ over all step functions $\tilde\varphi$, $\tilde\psi$ on $[0,1)$ with the position $(p,q)$ such that $\tilde\psi$ is a transform of $\tilde\varphi$ with multipliers in $\{-1,1\}$. As in (U1) and (U2) we see that $U_1$ is biconcave, that $U_1\ge-|\xi|$, that $U_1=1-|\xi|$ if $\min(p,q)\le0$, and that $U_1\le f_1$ for every biconcave function $f_1$ with $f_1\ge1-|\xi|$ on $\{p+q\le0\}$ and $f_1\ge-|\xi|$ on $\{p+q>0\}$. With $a=\min(p,q)$ and $b=\max(p,q)$ let
\[
f_1=\begin{cases}1-(b-a)&\text{if }a\le0,\\[2pt](1-a)(1-b)&\text{if }a>0,\ b\le1,\\[2pt](b-a)\Bigl(\dfrac1b-1\Bigr)&\text{if }a>0,\ b>1.\end{cases}
\]
This function has the required properties. The two lower bounds are clear. Since $f_1$ is symmetric and continuous, it remains to show that it is concave in $p$ for fixed $q$. If $q\le0$, then $f_1=1-|p-q|$. If $0<q\le1$, the derivative with respect to $p$ is $1$ for $p<0$, $-(1-q)$ for $0<p<1$ and $-1+q/p^2$ for $p>1$. If $q>1$, it is $1$ for $p<0$, $1-\frac1q$ for $0<p<q$ and $-1+q/p^2$ for $p>q$. In all cases it is nonincreasing.

\emph{Proof of} (i). The starting point is $(p,q)=(1,3)$. As in the proof of Proposition~\ref{prop:example}, $\Pi_1(\varphi,\psi)$ is at most the supremum over $s\in\R$ of the two concave functions
\[
A_1(s)=\tfrac12f_1(1+s,3)+\tfrac34f_1(1-s,3),\qquad B_1(s)=\tfrac12f_1(1,3+s)+\tfrac34f_1(1,3-s).
\]
We have $f_1(p,3)=p-2$ for $p\le0$ and $f_1(p,3)=\frac23p-2$ for $0\le p\le3$. So $A_1(s)=\frac12(s-1)-\frac12(s+2)=-\frac32$ for $-2\le s\le-1$, and hence $A_1\le-\frac32$ on $\R$. Moreover $f_1(1,q)=2-q-\frac1q$ for $q\ge1$. For $0\le s\le2$ we put $t=3-s$ and use $\frac1{6-t}-\frac18-\frac t{16}=\frac{(t-2)^2}{16(6-t)}\ge0$. This gives
\[
B_1(s)=-\frac12-\frac t4-\frac3{4t}-\frac1{2(6-t)}\le-\frac9{16}-\Bigl(\frac{9t}{32}+\frac3{4t}\Bigr)\le-\frac9{16}-2\sqrt{\frac{27}{128}}=-\frac9{16}-\frac{3\sqrt6}8 .
\]
Since $B_1(0)=-\frac53$, $B_1(1)=-\frac32$ and $B_1(2)=-\frac85$, the concave function $B_1$ attains its maximum over $\R$ in $[0,2]$. Finally $-\frac32<-\frac9{16}-\frac{3\sqrt6}8<-\frac{59}{40}$, because $\frac{73}{80}<\frac{3\sqrt6}8<\frac{15}{16}$.

\emph{Proof of} (ii). The points $(p,q)=(0,\frac72)$ and $(2,\frac52)$ have the midpoint $(1,3)$, and $\Delta p\,\Delta q<0$. So for the interval $I$ we can use a multiplier in $[-1,1]$ (it is $\frac13$), start on $I_-$ from the first point and on $I_+$ from the second one, and continue with multipliers in $\{-1,1\}$. The values of $\Pi_1$ that we obtain are arbitrarily close to $\frac12U_1(0,\frac72)+\frac34U_1(2,\frac52)$. Here $U_1(0,\frac72)=-\frac52$. Since $U_1(0,\frac52)=-\frac32$, $U_1(\frac52,\frac52)\ge0$ and $U_1$ is concave in $p$, we have $U_1(2,\frac52)\ge-\frac15\cdot\frac32=-\frac3{10}$. The sum is at least $-\frac54-\frac9{40}=-\frac{59}{40}$.
\end{proof}
"""
O1.append(("The sum is at least $-\\frac7{12}-\\frac5{66}=-\\frac{29}{44}$.\n\\end{proof}\n", NEW1))

# ---------------------------------------------------------------- O2: the boundary points x_3=|x_1|x_5
O2.append(("x_3>|x_1|x_5,\\qquad 0<x_5\\le x_4\\le Qx_5,\n", "x_3\\ge|x_1|x_5,\\qquad 0<x_5\\le x_4\\le Qx_5,\n"))
O2.append((r' (Its domain in \cite[(3.2)]{NRVV18} also contains the points with $x_3=|x_1|x_5$. At these points $\varphi$ does not change its sign and vanishes almost everywhere on $\{w>x_5\}$; we do not consider them.)',
           r' The domain \eqref{eq:domain} is the one in \cite[(3.2)]{NRVV18}.'))
O2.append((r'and we have to show that $\bB_{[-1,1]}\le b$.',
           r'and we have to show that $\bB_{[-1,1]}\le b$. We first consider points with $x_3>|x_1|x_5$.'))
O2.append((r'We fix $x_1$, $x_2$ and $x_4$ and consider $b$ for $x_3$, $x_5$ with \eqref{eq:domain}.',
           r'We fix $x_1$, $x_2$ and $x_4$ and consider $b$ for $x_3$, $x_5$ with \eqref{eq:domain} and $x_3>|x_1|x_5$.'))
O2.append((r"Let $x_5<x_5'$, and let \eqref{eq:domain} hold for both.",
           r"Let $x_5<x_5'$, let \eqref{eq:domain} hold for both, and let $x_3>|x_1|x_5'$."))
NEW2 = r"""Taking the supremum over all triples we get $b(x)\ge\bB_{[-1,1]}(x)$.

\subsection*{The points with \texorpdfstring{$x_3=|x_1|x_5$}{x\_3=|x\_1|x\_5}}
Let $x$ be such a point, and let $(\varphi,\psi,w)$ be a triple in the definition of $\bB_{[-1,1]}(x)$. If $x_1=0$, then $\varphi=0$ and $\psi=x_2$, and there is nothing to prove. Replacing $\varphi$ by $-\varphi$ if necessary, we may assume that $x_1>0$. Since $\int_I(|\varphi|w-\varphi x_5)=0$ and $w\ge x_5$ almost everywhere, we have $\varphi\ge0$, and $w=x_5$ almost everywhere on $\{\varphi>0\}$. So for large $n$ the weight $E_nw$ is equal to $x_5$ on $\{\varphi>0\}$, the triple $(\varphi,\psi,E_nw)$ has the data $x$, and $(E_nw)\{\psi\in G_0\}=w\{\psi\in G_0\}$. Hence we may assume that $w$ is a step function.

For $r>0$ and $s\in\R$ let $\beta(r,s)=b(r,s,rx_5,x_4,x_5)$. If we put data on the two halves of $I$ as in (2), we see that $\beta$ is midpoint concave on all segments in $\{r>0\}$ on which $s-r$ or $s+r$ is constant. Since $0\le\beta\le x_4$, it follows as in Section~\ref{s:two} that $\beta$ is continuous.

Let $0<\delta<1$. We apply Theorem~\ref{thm:main} as above, with $\delta|I|$ in place of $\delta$, and obtain $\tilde w$, $\tilde\varphi$ and $\tilde\psi=x_2+T^I_{\tilde\eps}\tilde\varphi$ with $\tilde\eps_J\in\{-1,1\}$. Let $C$ denote constants that do not depend on $\delta$. Since $\int_I\tilde\varphi=x_1|I|$ and $\int_I|\tilde\varphi|\,\tilde w\le(x_1x_5+\delta)|I|$,
\[
2x_5\int_I\max(-\tilde\varphi,0)+\int_I|\tilde\varphi|\,(\tilde w-x_5)=\int_I|\tilde\varphi|\,\tilde w-x_5\int_I\tilde\varphi\le\delta|I| .
\]
All values of $\tilde w$ are values of $w$. So the function $\varphi_0=\max(\tilde\varphi,0)\one_{\{\tilde w=x_5\}}$ satisfies $\int_I|\tilde\varphi-\varphi_0|\le C\delta$. For small $\delta$ let $\hat\varphi=x_1\varphi_0/\av{\varphi_0}_I$ and $\hat\psi=x_2+T^I_{\tilde\eps}\hat\varphi$. The triple $(\hat\varphi,\hat\psi,\tilde w)$ has the data $x$, and $\int_I|\tilde\varphi-\hat\varphi|\le C\delta$. By the weak-type inequality of Burkholder \cite[Theorem~1.3]{Bu84} for the Lebesgue measure, $|\hat\psi-\tilde\psi|<\sqrt\delta$ outside a set of measure at most $C\sqrt\delta$. If $G_0=[0,\infty)$, then $\hat\psi+\sqrt\delta\in G_0$ at all other points of $\{\tilde\psi\in G_0\}$, and therefore
\[
\beta(x_1,x_2+\sqrt\delta)\ge|I|^{-1}w\{\psi\in G_0\}-C\sqrt\delta .
\]
If $G_0=\R\setminus(-1,1)$, we consider $\hat\varphi/(1-\sqrt\delta)$ and $\hat\psi/(1-\sqrt\delta)$ and obtain the same bound for $\beta\bigl(x_1/(1-\sqrt\delta),x_2/(1-\sqrt\delta)\bigr)$. Let $\delta\to0$. Since $\beta$ is continuous, $b(x)=\beta(x_1,x_2)\ge|I|^{-1}w\{\psi\in G_0\}$. This proves Theorem~\ref{thm:bellman}.\qed
"""
O2.append(("Taking the supremum over all triples we get $b(x)\\ge\\bB_{[-1,1]}(x)$. This proves Theorem~\\ref{thm:bellman}.\\qed\n", NEW2))

# ---------------------------------------------------------------- O3: V_J is the value function
NEW3 = r"""So $-g_J\in\cG_J$, and $V_J\le-g_J$.
\end{proof}

\begin{remark}\label{rem:value}
In fact $g_J=-V_J$; we do not need this. Let $m=\max_Iw$. A strategy at $J$ with the start $P$ and the defect $d$ has a cost of at least $-V_J(P)-md$. We show this by induction on the smallest $k$ such that $\nu$, $\tilde\varphi$ and $\tilde\psi$ are constant on the dyadic intervals of length $2^{-k}$. If $k=0$, then $J$ is a leaf by Lemma~\ref{lem:copies}(i), and the cost is $m_J|\xi(P)|$. This is equal to $-V_J(P)$ if $J\notin T$ or $P\in R$. Otherwise $P\in S$, so $\tilde\psi\notin G$, $d=1$ and $-V_J(P)\le m_J\le m$. If $k\ge1$, then the restrictions to the two halves of $[0,1)$ are strategies, either at $J_-$ and $J_+$ or both at $J$, and their starts form an axis-parallel pair with the midpoint $P$. So the claim follows from $W_J\le V_J$ or from the biconcavity of $V_J$.
\end{remark}
"""
O3.append(("So $-g_J\\in\\cG_J$, and $V_J\\le-g_J$.\n\\end{proof}\n", NEW3))

# ---------------------------------------------------------------- O4: a single weight, both kinds of level sets
O4 = []
O4.append((r"No formula for the Bellman functions is used. For one-sided level sets the proof is based on homogeneity.",
           r"The constants are equal even for every single weight. For one-sided level sets the proof is based on homogeneity."))
O4.append(("We have $\\bB_{[-1,1]}(x)=\\bB_{\\{-1,1\\}}(x)$ for all $x$ with \\eqref{eq:domain}, for $G_0=[0,\\infty)$ and for $G_0=\\R\\setminus(-1,1)$.\n\\end{theorem}\n",
"We have $\\bB_{[-1,1]}(x)=\\bB_{\\{-1,1\\}}(x)$ for all $x$ with \\eqref{eq:domain}, for $G_0=[0,\\infty)$ and for $G_0=\\R\\setminus(-1,1)$.\n\\end{theorem}\n" + r"""
In Theorem~\ref{thm:main} the weight is rearranged. The next theorem keeps the weight, but not the mean of $\varphi$.

\begin{theorem}\label{thm:single}
Let $G=[1,\infty)$ or $G=\R\setminus(-1,1)$. Let $w$ be a weight on $I$ with $\essinf_Iw>0$, let $\varphi$ and $\psi$ be step functions on $I$ such that $\psi$ is a transform of $\varphi$ with multipliers in $[-1,1]$, and let $\delta>0$. Then there are step functions $\tilde\varphi$ and $\tilde\psi$ on $I$ such that $\tilde\psi$ is a transform of $\tilde\varphi$ with multipliers in $\{-1,1\}$ and
\[
\av{\tilde\psi}_I=\av\psi_I,\qquad\int_I|\tilde\varphi|\,w\le\int_I|\varphi|\,w+\delta,\qquad w\{\tilde\psi\in G\}\ge w\{\psi\in G\}-\delta .
\]
Consequently, if $[w]_{A_1(I)}<\infty$, then the best constants in \eqref{eq:weak} for this single weight $w$ and for the two sets $\cE$ are equal, and the same holds for \eqref{eq:weak2}. This is also true on the line for every $w$ with $[w]_{A_1}<\infty$.
\end{theorem}

This contains Theorem~\ref{thm:const}, and the proof in Section~\ref{s:single} does not use Theorem~\ref{thm:main}. By Proposition~\ref{prop:example} one cannot always keep both the weight and the mean of $\varphi$.
"""))
O4.append((r"For a single weight $w$ on $I$ one can ask whether the best constants in \eqref{eq:weak} for this $w$ and for the two classes of multipliers are equal; the same question arises for \eqref{eq:weak2}. We do not know the answer.",
           r"By Theorem~\ref{thm:single} the best constants in \eqref{eq:weak} and in \eqref{eq:weak2} for a single weight are the same for the two classes of multipliers."))
SEC = r"""
\section{A single weight: proof of Theorem \ref{thm:single}}\label{s:single}

\subsection*{Strategies without rearrangement}
Let $w$, $\varphi$, $\psi$ be as in the theorem. Let $N$ be so large that $\varphi$ and $\psi$ are constant on the leaves, that is, on the intervals $J\in\cD(I)$ with $|J|=2^{-N}|I|$, and let $T=\{\psi\in G\}$. Nodes are defined as in Section~\ref{s:prep}, but $w$ need not be constant on the leaves. For a node $J$ let $w_J=\av w_J$ and $m_J=\essinf_Jw>0$. A \emph{plain strategy} on $J$ with the start $P$ is a pair $(\tilde\varphi,\tilde\psi)$ of step functions on $J$ with the position $P$ on $J$ such that $\tilde\psi$ is a transform of $\tilde\varphi$ with multipliers in $\{-1,1\}$. Its cost is $\av{|\tilde\varphi|w}_J$, and its defect is $|J|^{-1}|\{t\in J\cap T:\tilde\psi(t)\notin G\}|$. Two plain strategies on $J_-$ and $J_+$ whose starts form an axis-parallel pair can be put together as in \eqref{eq:concat}; the cost and the defect are the arithmetic means.

Let $g=|\xi|$ on $R$, and for $P=(p,q)\in S$ let $g(P)=p+q$ if $G=[1,\infty)$ and $g(P)=p+q-2pq$ if $G=\R\setminus(-1,1)$. The function $g$ is continuous, and $g\ge|\xi|$.

\begin{lemma}\label{lem:plain}
Let $J$ be a node, $P\in\R^2$ and $\eta>0$.
\begin{enumerate}
\item[(i)] If $P\in R$, there is a plain strategy on $J$ with the start $P$, a cost of at most $m_J|\xi(P)|+\eta$ and a defect of at most $\eta$.
\item[(ii)] If $J$ is a leaf and $J\subset T$, there is a plain strategy on $J$ with the start $P$, a cost of at most $w_Jg(P)+\eta$ and a defect of at most $\eta$.
\item[(iii)] If $J$ is a leaf and $J\cap T=\emptyset$, there is a plain strategy on $J$ with the start $P$, the cost $w_J|\xi(P)|$ and the defect $0$.
\end{enumerate}
\end{lemma}

\begin{proof}
(i) We argue as in the proof of Lemma~\ref{lem:cost}(a) with an interval $L\in\cD(J)$ such that $|L|\le\eta|J|$ and $|\xi(P)|\av w_L\le m_J|\xi(P)|+\eta$. It exists by the differentiation theorem.

(iii) Take constant functions.

(ii) If $P\in R$, this follows from (i). Let $P=(p,q)\in S$. We first consider the constant weight $1$. For $G=[1,\infty)$ there is a plain strategy with the start $P$, a cost of at most $g(P)+\eta/w_J$ and a defect of at most $\eta$ by the proof of Lemma~\ref{lem:onesided}(b). For $G=\R\setminus(-1,1)$ this follows from the convexity of the smallest cost in $p$ (see the end of the proof of Lemma~\ref{lem:VJ}) and from Lemma~\ref{lem:cost}(a), because $g(P)=(1-p)|\xi(0,q)|+p\,|\xi(1,q)|$. Let $(\tilde\varphi,\tilde\psi)$ be this strategy, so $\av{|\tilde\varphi|}_J\le g(P)+\eta/w_J$. If we interchange the functions on the two halves of an interval of $\cD(J)$, we obtain another plain strategy with the same start and the same defect. We claim that by such changes one can achieve $\av{|\tilde\varphi|w}_J\le w_J\av{|\tilde\varphi|}_J$. We use induction on the number $k$ for which $\tilde\varphi$ and $\tilde\psi$ are constant on the intervals of length $2^{-k}|J|$; for $k=0$ the claim is clear. Let $k\ge1$ and $c_\pm=\av{|\tilde\varphi|}_{J_\pm}$. By the induction hypothesis we can achieve a cost of at most $\frac12(w_{J_+}c_++w_{J_-}c_-)$, and, if we first interchange the two halves of $J$, a cost of at most $\frac12(w_{J_+}c_-+w_{J_-}c_+)$. The arithmetic mean of these two numbers is $w_J\av{|\tilde\varphi|}_J$. So one of them is not larger than that.
\end{proof}

\subsection*{Configurations}
Let $\mathcal T$ be a set of nodes that contains $I$ and has the following property: for every $K\in\mathcal T$ either both halves of $K$ belong to $\mathcal T$, or no proper subinterval of $K$ does. In the first case $K$ is called an \emph{inner node}, in the second case an \emph{end node} of $\mathcal T$; we also require that every $K\in\mathcal T$ with $K\ne I$ is a half of an inner node. If there are $\tau$ end nodes, then there are $\tau-1$ inner nodes. A \emph{configuration} $X$ on $\mathcal T$ consists of a point $P_J\in\R^2$ for every end node $J$, with $P_J\in R$ if $J$ is not a leaf. We define $P_K=\frac12(P_{K_+}+P_{K_-})$ for the inner nodes $K$. The configuration is called \emph{admissible} if the pairs $(P_{K_+},P_{K_-})$ are admissible for all inner nodes $K$ and if $p+q=1-\av\psi_I$ for $P_I=(p,q)$. Its cost is
\[
\Gamma(X)=\sum_J\frac{|J|}{|I|}\,\gamma_J(P_J),\qquad\gamma_J=\begin{cases}w_J\,g&\text{if $J$ is a leaf and }J\subset T,\\ w_J|\xi|&\text{if $J$ is a leaf and }J\cap T=\emptyset,\\ m_J|\xi|&\text{if $J$ is not a leaf},\end{cases}
\]
where the sum is over all end nodes. In all cases $\gamma_J\ge m_J|\xi|$.

\begin{proposition}\label{prop:config}
There are a set $\mathcal T$ and an admissible configuration $X$ on $\mathcal T$ with $\Gamma(X)\le\av{|\varphi|w}_I$ for which all pairs $(P_{K_+},P_{K_-})$, $K$ an inner node, are axis-parallel.
\end{proposition}

\begin{proof}
\emph{Minimal configurations.} On every $\mathcal T$ there are admissible configurations; for instance, all $P_J$ can be equal to the same point $(p,q)\in R$ with $p+q=1-\av\psi_I$. We fix $\mathcal T$ and consider the admissible configurations whose cost is at most some constant. For them $|\xi(P_J)|$ is bounded for all end nodes, hence for all nodes in $\mathcal T$. By \eqref{eq:length} the differences $P_{K_+}-P_{K_-}$ are bounded, and since $p+q=1-\av\psi_I$ for $P_I$, all points $P_J$ are bounded. The set of the admissible configurations is closed and $\Gamma$ is continuous. So $\Gamma$ attains its minimum, and the set of the minimal configurations is compact. There are only finitely many sets $\mathcal T$. Let $\Gamma^*$ be the smallest cost of an admissible configuration on any of them. The positions of $(\varphi,\psi)$ on the leaves form an admissible configuration on the set of all nodes, and its cost is $\av{|\varphi|w}_I$. So $\Gamma^*\le\av{|\varphi|w}_I$. Among the sets $\mathcal T$ on which $\Gamma^*$ is attained we choose one with the smallest number $\tau$ of end nodes. Let $\mathcal X$ be the compact set of the admissible configurations on $\mathcal T$ with the cost $\Gamma^*$. If $\tau=1$, there is no inner node, and we are done. Let $\tau\ge2$.

\emph{Inner nodes.} For $X\in\mathcal X$ we have $P_K\in S$ for every inner node $K$. Otherwise we remove all proper subintervals of $K$ from $\mathcal T$. Then $K$ becomes an end node, and
\[
|K|\,m_K|\xi(P_K)|\le\sum_{J\subset K}|J|\,m_J|\xi(P_J)|\le\sum_{J\subset K}|J|\,\gamma_J(P_J),
\]
where the sums are over the end nodes $J\subset K$ of $\mathcal T$. So $\Gamma^*$ is attained on a smaller set, a contradiction. It follows that $P_J\ne(0,0)$ for the end nodes $J$, and also $P_J\ne(1,1)$ if $G=\R\setminus(-1,1)$. Indeed, $J$ is a half of an inner node $K$, and $P_K=(p,q)\in S$. If $P_J=(0,0)$, the point of the other half of $K$ is $2P_K$, and $\Delta p\,\Delta q=4pq>0$; if $P_J=(1,1)$, then $\Delta p\,\Delta q=4(1-p)(1-q)>0$ in the same way. But the pair is admissible.

\emph{Good directions.} Let $X\in\mathcal X$, and let $J$ be an end node. There are a vector $e_J\ne0$ and a number $\lambda_J$ such that for all $t\in\R$ with small $|t|$
\begin{equation}\label{eq:good}
\gamma_J(P_J+te_J)\le\gamma_J(P_J)+\lambda_Jt,\qquad\text{and}\qquad P_J+te_J\in R\ \text{ if $J$ is not a leaf.}
\end{equation}
If $J$ is a leaf with $J\cap T=\emptyset$, or if $P_J$ is an interior point of $R$, we take $e_J=(1,1)$ and $\lambda_J=0$, because $|\xi|$ is constant on the lines parallel to $(1,1)$. If $P_J=(p,q)$ lies on the boundary of $S$, then one of its coordinates, say $q$, is equal to $0$, or to $1$ if $G=\R\setminus(-1,1)$, and $\xi(P_J)\ne0$ by the last paragraph. We take $e_J=(1,0)$: the points $P_J+te_J$ lie in $R$, and $\gamma_J$ is a multiple of $|\xi|$ on $R$, so it is an affine function of $t$ for small $|t|$. If $P_J=(p,q)\in S$, then $J$ is a leaf and we may assume that $J\subset T$. We take $e_J=(1,1)$, because $g(P_J+te_J)$ is equal to $g(P_J)+2t$ or to $g(P_J)+2(1-p-q)t-2t^2$.

\emph{Counting.} We consider sets $A$ of inner nodes together with the choice of one of the two coordinates for every $K\in A$, such that there is an $X\in\mathcal X$ for which $P_{K_+}$ and $P_{K_-}$ agree in the chosen coordinate for every $K\in A$. We take a set $A$ with the largest possible number of elements. Let $\mathcal X_A$ be the set of the corresponding $X$; it is compact. Suppose that $A$ does not contain all inner nodes. Let $X\in\mathcal X_A$ be a configuration for which $\sum_J|P_J|^2$ is as large as possible, and let $e_J$, $\lambda_J$ be as in \eqref{eq:good}. For real numbers $t_J$ and $s$ let $X_s$ be the configuration with the points $P_J+st_Je_J$. We require that the sum $p+q$ for the point $P_I$ does not change, and that for every $K\in A$ the two points $P_{K_+}$ and $P_{K_-}$ still agree in the chosen coordinate. These are at most $1+(\tau-2)$ homogeneous linear equations for the $\tau$ numbers $t_J$. So they have a solution $(t_J)\ne0$. If $K$ is an inner node that is not in $A$, then $\Delta p\,\Delta q<0$ for the pair $(P_{K_+},P_{K_-})$ by the choice of $A$, and this remains true for small $|s|$. So $X_s$ is an admissible configuration on $\mathcal T$ for small $|s|$. By \eqref{eq:good}
\[
\Gamma^*\le\Gamma(X_s)\le\Gamma^*+s\sum_J\frac{|J|}{|I|}\lambda_Jt_J .
\]
This holds for positive and for negative $s$; so the sum is $0$, $\Gamma(X_s)=\Gamma^*$ and $X_s\in\mathcal X_A$ for small $|s|$. But $\sum_J|P_J+st_Je_J|^2$ is a strictly convex function of $s$, so it is not maximal at $s=0$. This contradicts the choice of $X$. Hence $A$ contains all inner nodes, and every $X\in\mathcal X_A$ has the required properties.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm:single}]
Let $X$ be as in Proposition~\ref{prop:config}, and let $\eta>0$. For every end node $J$ we take a plain strategy on $J$ with the start $P_J$ from Lemma~\ref{lem:plain}, with a cost of at most $\gamma_J(P_J)+\eta$ and a defect of at most $\eta$. We put them together and obtain a plain strategy $(\tilde\varphi,\tilde\psi)$ on $I$ with the start $P_I$, a cost of at most $\Gamma(X)+\eta\le\av{|\varphi|w}_I+\eta$ and a defect of at most $\eta$. Since $p+q=1-\av\psi_I$ for $P_I$, we have $\av{\tilde\psi}_I=\av\psi_I$. Moreover $w\{\tilde\psi\in G\}\ge w(T)-w\{t\in T:\tilde\psi(t)\notin G\}$, and the last set has measure at most $\eta|I|$. Since $w$ is integrable, the first assertion follows if $\eta$ is small.

Let $[w]_{A_1(I)}<\infty$. The estimate for signs implies that for multipliers in $[-1,1]$, with the same constant, as in Section~\ref{s:constants}: for step functions $\varphi$ and $\psi=T^I_\eps\varphi$ we use the first part of the theorem with $\av\psi_I=0$, and for $\varphi\in L^1(I,w)$ we use $\varphi_n=E_n\varphi$ and $\int_I|\varphi_n|\,w\le\int_I|\varphi|\,E_nw\to\int_I|\varphi|\,w$. Let now $w$ be a weight on $\R$ with $[w]_{A_1}<\infty$. The last two parts of Section~\ref{s:constants} show that the best constant for $w$ on the line is the supremum of the best constants for the restrictions of $w$ to the intervals $I\in\cD$; the periodic extension is not needed, because $w$ is given on $\R$. So the assertion for the line follows from that for the intervals.
\end{proof}
"""
O4.append((r"So this function is constant, and we obtain a contradiction to the choice of the step.",
           r"""So this function is constant, and we obtain a contradiction to the choice of the step.

For Theorem~\ref{thm:single} we count. The unknowns are the positions of $(\varphi,\psi)$ on the intervals at which a strategy ends. For each of them there is a direction in which the cost is affine or concave. Every step with $\eps=\pm1$ is one linear condition, and the prescribed mean of $\psi$ is one more. Only if all steps are of this kind, there are as many conditions as intervals. Otherwise a configuration with the smallest cost can be moved along a line without a change of the cost, and this can be excluded by an extremal choice."""))
O4.append(("Adding the two estimates we obtain $C^\\R_\\cE(Q)\\le C_\\cE(Q)$. This completes the proof of Theorem~\\ref{thm:const}.\\qed\n",
           "Adding the two estimates we obtain $C^\\R_\\cE(Q)\\le C_\\cE(Q)$. This completes the proof of Theorem~\\ref{thm:const}.\\qed\n" + SEC))


def apply(s, L):
    for old, new in L:
        n = s.count(old)
        assert n == 1, (n, old[:100])
        s = s.replace(old, new)
    return s


if __name__ == '__main__':
    s = open(sys.argv[1], encoding='utf-8').read()
    for k in sys.argv[3:]:
        s = apply(s, {'1': O1, '2': O2, '3': O3, '4': O4}[k])
    open(sys.argv[2], 'w', encoding='utf-8').write(s)
    print('applied:', ' '.join(sys.argv[3:]))
