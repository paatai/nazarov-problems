# Curated by Paata Ivanisvili
# Optional additions of paper audit 2 as exact replacements. Each old text occurs exactly once in the
# text of main.tex after fixes.diff. Usage: python3 optional_additions.py IN.tex OUT.tex 1 2 3 4
# (any subset of the numbers).
#  1 example for one-sided level sets (new Proposition after Proposition 7.1)
#  2 Theorem 3 also for x_3=|x_1|x_5
#  3 remark: V_J is the negative of the smallest cost
#  4 one-sided level sets, a single weight: the constants of the two classes are equal (new Theorem 4 and Section)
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

# ---------------------------------------------------------------- O4: a single weight, one-sided level sets
O4 = []
O4.append((r"No formula for the Bellman functions is used. For one-sided level sets the proof is based on homogeneity.",
           r"For one-sided level sets the proof is based on homogeneity, and the constants are equal even for every single weight."))
O4.append(("We have $\\bB_{[-1,1]}(x)=\\bB_{\\{-1,1\\}}(x)$ for all $x$ with \\eqref{eq:domain}, for $G_0=[0,\\infty)$ and for $G_0=\\R\\setminus(-1,1)$.\n\\end{theorem}\n",
"We have $\\bB_{[-1,1]}(x)=\\bB_{\\{-1,1\\}}(x)$ for all $x$ with \\eqref{eq:domain}, for $G_0=[0,\\infty)$ and for $G_0=\\R\\setminus(-1,1)$.\n\\end{theorem}\n" + r"""
For one-sided level sets the constants of the two classes are equal even for every single weight. Let $w$ be a weight on $I$ with $[w]_{A_1(I)}<\infty$, and let $c_\cE(w)$ be the smallest constant $C$ such that \eqref{eq:weak} holds for this $w$, for all $\varphi\in L^1(I,w)$, all $\eps_J\in\cE$ and all $\lambda>0$. If $w>0$ is locally integrable on $\R$ and $[w]_{A_1}<\infty$, let $c^\R_\cE(w)$ be the best constant in the same estimate with $\R$ and $T_\eps$ in place of $I$ and $T^I_\eps$.

\begin{theorem}\label{thm:single}
If $w$ is a weight on $I$ with $[w]_{A_1(I)}<\infty$, then $c_{[-1,1]}(w)=c_{\{-1,1\}}(w)$. If $w$ is a weight on $\R$ with $[w]_{A_1}<\infty$, then $c^\R_{[-1,1]}(w)=c^\R_{\{-1,1\}}(w)$.
\end{theorem}

This contains the first part of Theorem~\ref{thm:const}, since $C_\cE(Q)$ is the supremum of $c_\cE(w)$ over all $I$ and all $w$ with $[w]_{A_1(I)}\le Q$. Theorem~\ref{thm:single} is about functions $\psi$ with a prescribed mean, while the mean of $\varphi$ is free. In Theorem~\ref{thm:main} both means are prescribed.
"""))
O4.append((r"For a single weight $w$ on $I$ one can ask whether the best constants in \eqref{eq:weak} for this $w$ and for the two classes of multipliers are equal; the same question arises for \eqref{eq:weak2}. We do not know the answer.",
           r"By Theorem~\ref{thm:single} the best constants in \eqref{eq:weak} for a single weight $w$ are the same for the two classes of multipliers. We do not know whether this is also true for \eqref{eq:weak2}."))
SEC = r"""
\section{A single weight: proof of Theorem \ref{thm:single}}\label{s:single}

In this section $G=[1,\infty)$ and $R=\R^2\setminus(0,\infty)^2$. Let $w$ be a weight on $I$ with $[w]_{A_1(I)}<\infty$. It need not be a step function, and it is not rearranged. The proof uses only homogeneity.

\subsection*{Plain strategies}
For $J\in\cD(I)$ let $m_J=\essinf_Jw>0$. Let $T\subset I$ be a finite union of intervals of $\cD(I)$. A \emph{plain strategy} on $J$ with the start $P$ is a pair $(\tilde\varphi,\tilde\psi)$ of step functions on $J$ with the position $P$ on $J$ such that $\tilde\psi$ is a transform of $\tilde\varphi$ with multipliers in $\{-1,1\}$. Its cost is $\av{|\tilde\varphi|w}_J$, and its defect is $|J|^{-1}|\{t\in J\cap T:\tilde\psi(t)<1\}|$. The cost is at least $m_J|\xi(P)|$. As in Lemma~\ref{lem:onesided}(a), a plain strategy with the start $P$ can be multiplied by $t>0$: this gives one with the start $tP$, the cost is multiplied by $t$, and the defect does not change. Plain strategies on $J_-$ and $J_+$ whose starts form an axis-parallel pair with the midpoint $P$ can be put together to a plain strategy on $J$ with the start $P$; the cost and the defect are the arithmetic means.

If $P\in R$ and $\eta>0$, then there is a plain strategy on $J$ with the start $P$, a cost of at most $m_J|\xi(P)|+\eta$ and a defect of at most $\eta$. This is shown as in the proof of Lemma~\ref{lem:cost}(a), where $L\in\cD(J)$ is now an interval with $|L|\le\eta|J|$ and $|\xi(P)|\av w_L\le m_J|\xi(P)|+\eta$; it exists by the differentiation theorem.

Let $\ell=(\alpha,\beta)$ be a pair of real numbers with $\alpha+\beta\ge0$. We write $\ell(P)=\alpha p+\beta q$ and $\|\ell\|=\max(|\alpha|,|\beta|)=\max(\alpha,\beta)$. For $\eta>0$ let $h^\eta_J(\ell)$ be the supremum of $\ell(P)$ over the starts $P$ of all plain strategies on $J$ with a cost of at most $1$ and a defect of at most $\eta$, and let $h_J(\ell)=\lim_{\eta\to0}h^\eta_J(\ell)\in[0,\infty]$. Here $h_J(\ell)\ge0$, because the constant functions $\tilde\varphi=0$, $\tilde\psi=1$ have the position $(0,0)$. The points $(1,0)$ and $(0,1)$ lie in $R$; so
\begin{equation}\label{eq:hlow}
h_J(\ell)\ge\|\ell\|/m_J .
\end{equation}
We shall use the following inequality for $X=(p,q)$ and $\ell=(\alpha,\beta)$ with $\alpha+\beta\ge0$:
\begin{equation}\label{eq:ellR}
\ell(X)=\alpha(p-q)+(\alpha+\beta)q\le|\alpha|\,|\xi(X)|\quad\text{if }q\le0,\qquad\ell(X)\le|\beta|\,|\xi(X)|\quad\text{if }p\le0 .
\end{equation}

\begin{proposition}\label{prop:single}
Let $\varphi$ and $\psi$ be step functions on $I$ that are constant on the intervals $J\in\cD(I)$ with $|J|=2^{-N}|I|$. Suppose that $\psi$ is a transform of $\varphi$ with multipliers in $[-1,1]$, and let $T=\{\psi\ge1\}$. For $J\in\cD(I)$ let $P_J$ be the position of $(\varphi,\psi)$ on $J$, and let $c_J=\av{|\varphi|w}_J$. Then
\[
\ell(P_J)\le h_J(\ell)\,c_J
\]
for all $J\in\cD(I)$ with $|J|\ge2^{-N}|I|$ and all $\ell=(\alpha,\beta)$ with $\alpha+\beta\ge0$ and $h_J(\ell)<\infty$.
\end{proposition}

\begin{proof}
We use induction from the small intervals to $I$. Note that $c_J\ge m_J|\xi(P_J)|$.

Let $|J|=2^{-N}|I|$. If $J\cap T=\emptyset$, then $(\varphi,\psi)$ is a plain strategy on $J$ with the cost $c_J$ and the defect $0$, and the assertion follows by scaling. Otherwise $\psi\ge1$ on $J$, so $P_J\in R$, and there are plain strategies on $J$ with the start $P_J$, costs that tend to $m_J|\xi(P_J)|\le c_J$ and defects that tend to $0$. Again the assertion follows by scaling.

Let $|J|>2^{-N}|I|$, and let the assertion hold for $J_+$ and $J_-$. Suppose that $h_J(\ell)<\infty$ and $\ell(P_J)>h_J(\ell)\,c_J$. We choose a number $h>h_J(\ell)$ with $\ell(P_J)>h\,c_J$. We shall show that for every $\eta>0$ there is a plain strategy on $J$ with a defect of at most $\eta$ whose start $P$ and whose cost $c$ satisfy $\ell(P)>h\,c$. By scaling, $h^\eta_J(\ell)\ge h$ for every $\eta>0$, a contradiction.

\emph{An axis-parallel pair.} Let $P_\pm=P_{J_\pm}$, $c_\pm=c_{J_\pm}$ and $a_\pm=\ell(P_\pm)-h\,c_\pm$. Then $a_++a_->0$. The roles of $J_+$ and $J_-$ can be exchanged; so let $a_+>0$. Since $h\ge\|\ell\|/m_J$ and $c_+\ge m_J|\xi(P_+)|$, \eqref{eq:ellR} shows that both coordinates of $P_+=(p_+,q_+)$ are positive. The pair $(P_+,P_-)$ is admissible, so $p_+\le p_-$ or $q_+\le q_-$. The roles of $p$ and $q$ can be exchanged, too (replace $\varphi$ by $-\varphi$ and $(\alpha,\beta)$ by $(\beta,\alpha)$); so let $q_+\le q_-$. We put $q=q_-$ and multiply $P_+$ and $c_+$ by $q/q_+\ge1$. Then $a_+$ does not decrease, and the inequalities of the induction hypothesis for $J_+$ remain true. So we have
\begin{equation}\label{eq:pairq}
P_+=(p_+,q),\quad P_-=(p_-,q),\quad q>0,\quad c_\pm\ge m_J|\xi(P_\pm)|,\quad a_++a_->0 .
\end{equation}

\emph{A plain strategy on $J_+$.} We claim that there is a plain strategy on $J_+$ with a defect of at most $\eta$ whose start $X_+$ has the second coordinate $q$ and whose cost $c'_+$ satisfies $\ell(X_+)-h\,c'_++a_->0$. Let $\ell'=(\alpha q,\beta q+a_-)$. Then $\alpha q+\beta q+a_-\ge0$, since otherwise
\[
h\,c_+<\ell(P_+)+a_-=\alpha(p_+-q)+(\alpha q+\beta q+a_-)<\|\ell\|\,|\xi(P_+)|\le h\,m_J|\xi(P_+)|\le h\,c_+ .
\]
Moreover $\ell'(P_+)=q(\ell(P_+)+a_-)>qh\,c_+$. By the induction hypothesis for $J_+$ and $\ell'$ we have $h_{J_+}(\ell')>qh$. So there is a plain strategy on $J_+$ with a defect of at most $\eta$ and a cost $c'\le1$ whose start $X=(x_p,x_q)$ satisfies $\ell'(X)>qh\ge qh\,c'$. If $x_q\le0$, then $\ell'(X)\le q|\alpha|\,|\xi(X)|\le q\|\ell\|\,c'/m_J\le qh\,c'$ by \eqref{eq:ellR}. So $x_q>0$. We multiply the strategy by $q/x_q$. The new start is $X_+=(qx_p/x_q,q)$, the new cost is $c'_+=qc'/x_q$, and
\[
\ell(X_+)+a_-=\frac{\alpha qx_p}{x_q}+\beta q+a_-=\frac{\ell'(X)}{x_q}>\frac{qh\,c'}{x_q}=h\,c'_+ .
\]

\emph{End of the proof.} Let $a'_+=\ell(X_+)-h\,c'_+$, so $a'_++a_->0$. The same argument with $J_-$ and $P_-$ in place of $J_+$ and $P_+$ and with $a'_+$ in place of $a_-$ gives a plain strategy on $J_-$ with a defect of at most $\eta$ whose start $X_-$ has the second coordinate $q$ and whose cost $c'_-$ satisfies $\ell(X_-)-h\,c'_-+a'_+>0$. The starts $X_+$ and $X_-$ form an axis-parallel pair. We put the two strategies together. The start $P=\frac12(X_++X_-)$ and the cost $c=\frac12(c'_++c'_-)$ of the new strategy satisfy $\ell(P)-h\,c>0$, and the defect is at most $\eta$.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm:single}]
Let $C=c_{\{-1,1\}}(w)$; we may assume that $C<\infty$. Let $\varphi$ be a step function on $I$, $\eps_J\in[-1,1]$, $\psi=T^I_\eps\varphi$ and $T=\{\psi\ge1\}\ne\emptyset$. Then $\varphi\ne0$. We use Proposition~\ref{prop:single} for $J=I$ and $\ell=(1,1)$. Since $\av\psi_I=0$, we have $\ell(P_I)=1$. So $h_I(\ell)\ge1/\av{|\varphi|w}_I$. Let $0<M<1/\av{|\varphi|w}_I$ and $\eta>0$. There is a plain strategy on $I$ with a cost of at most $1$ and a defect of at most $\eta$ whose start satisfies $p+q>M$. We multiply it by $1/(p+q)$ and obtain $(\tilde\varphi,\tilde\psi)$ with $\av{\tilde\psi}_I=0$. So $\tilde\psi=T^I_{\tilde\eps}\tilde\varphi$ with $\tilde\eps_J\in\{-1,1\}$, and
\[
w(T)-w\{t\in T:\tilde\psi(t)<1\}\le w\{\tilde\psi\ge1\}\le C\int_I|\tilde\varphi|\,w\le\frac{C|I|}M .
\]
The set $\{t\in T:\tilde\psi(t)<1\}$ has measure at most $\eta|I|$. Let $\eta\to0$ and $M\to1/\av{|\varphi|w}_I$. We get $w\{T^I_\eps\varphi\ge1\}\le C\int_I|\varphi|\,w$. By scaling the same holds with $\lambda$ in place of $1$.

Let now $\varphi\in L^1(I,w)$ and $\varphi_n=E_n\varphi$. As in Section~\ref{s:constants}, $T^I_\eps\varphi_n\to T^I_\eps\varphi$ almost everywhere and $\int_I|\varphi_n|\,w\le\int_I|\varphi|\,E_nw\to\int_I|\varphi|\,w$. By Fatou's lemma $w\{T^I_\eps\varphi>\lambda\}\le\frac C\lambda\int_I|\varphi|\,w$. This proves the first assertion.

Let $w$ be a weight on $\R$ with $[w]_{A_1}<\infty$. The choice of the multipliers for the ancestors of $I$ in Section~\ref{s:constants} shows that $c_\cE(w|_I)\le c^\R_\cE(w)$ for all $I\in\cD$; the periodic extension is not needed, because $w$ is given on $\R$. The last part of Section~\ref{s:constants} shows that $c^\R_\cE(w)\le\sup_{I\in\cD}c_\cE(w|_I)$. So $c^\R_\cE(w)=\sup_{I\in\cD}c_\cE(w|_I)$ for both sets $\cE$, and the second assertion follows from the first.
\end{proof}
"""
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
