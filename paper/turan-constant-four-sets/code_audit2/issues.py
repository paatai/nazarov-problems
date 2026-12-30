# Curated by Paata Ivanisvili
# (number, class, place, reason, [(file, old, new)])
P='main.tex'; S='sheet.tex'
I=[]
I.append((1,'minor','Remark 5.1',
r'''"we do not know whether these costs can occur in all steps at the same time" is wrong: they can, and the example is the one of Remark 2.4. Let $|I|=1$, $p(t)=(1-e^{i\omega t})^m$, $|1-e^{i\omega x_0}|=2$, and let $E$ be the set $\{t\in I:|1-e^{i\omega t}|\le c\}$ with $|E|=\delta$. Then $S_0=m\omega$, and $p'=-im\omega e^{i\omega t}(1-e^{i\omega t})^{m-1}$, $p'-im\omega p=-im\omega(1-e^{i\omega t})^{m-1}$. So for both choices of $\lambda$ we have $|q_1|=S_0|1-e^{i\omega t}|^{m-1}$, and by induction $|q_{i+1}|/(S_i|q_i|)=1/|1-e^{i\omega t}|$ in every step. Every step costs $\int\log\frac2{|1-e^{i\omega t}|}\,d\mu\to\beta(\delta)$, and $D_\mu(p)$ is $m$ times this number. So (5.1) is sharp, and $e^{\beta(\delta)}$ is the exact base if $\sup_E|p|$ is replaced by the geometric mean of $|p|$ over $E$. What is not known is the best constant for $\sup_E|p|$.''',
[(P,r'''So for lists with a large spread the constant $4$ is not the natural one. By Remark~\ref{rem:sharp} the cost $\beta(\delta)$ of one step is exact, but we do not know whether these costs can occur in all steps at the same time. For one progression with a large step the constant is smaller, see (b) in Section~\ref{ss:limits}.''',
r'''So for lists with a large spread the constant $4$ is not the natural one. The proof gives more: in the theorem $\sup_E|p|$ can be replaced by the geometric mean $\exp\bigl(\frac1{|E|}\int_E\log|p|\,dt\bigr)$. For the geometric mean the costs $\beta(\delta)$ in \eqref{eq:spreadsteps} are exact, also if all steps are taken together. Let $|I|=1$, $p(t)=(1-e^{i\omega t})^m$, $|1-e^{i\omega x_0}|=2$ and $E=\{t\in I\,\colon\ |1-e^{i\omega t}|\le c\}$ with $|E|=\delta$. Then $|q_{i+1}|/(S_i|q_i|)=1/|1-e^{i\omega t}|$ for every $i<m$. So every step costs $\int\log\frac2{|1-e^{i\omega t}|}\,d\mu$, which tends to $\beta(\delta)$ for $\omega\to\infty$ by Remark~\ref{rem:sharp}, and $D_\mu(p)$ is $m$ times this number. For the supremum over $E$ we do not know the best constant. For one progression with a large step it is smaller, see (b) in Section~\ref{ss:limits}.''')]))
I.append((2,'cosmetic','Abstract, (1)',
r'''The text says that $r$ depends only on $\theta$ and on a lower bound for $|E|/|I|$. This is right for the constant 4. For "every constant larger than $2/\theta$" the number $r_0(\delta_0,\theta,A)$ of Corollary 1.2 depends also on the constant.''',
[(P,r'''There is no condition on the frequencies, and every constant larger than $2/\theta$ is sufficient.''',
r'''There is no condition on the frequencies. Every constant larger than $2/\theta$ is sufficient, with a number $r$ that depends also on this constant.''')]))
I.append((3,'cosmetic','Proof of Proposition 5.2',
r'''Lemma 2.3(c) asks $B>0$, but $\sup_{J_i}w$ can be $0$.''',
[(P,r'''such that $\sum_iB_i|J_i|\le1+\eta'$ for $B_i=\sup_{J_i}w$.''',
r'''such that $\sum_iB_i|J_i|\le1+\eta'$ with numbers $B_i>0$ for which $w\le B_i$ on $J_i$.''')]))
I.append((4,'cosmetic','Sheet N129, Section on the constant 4, item (g)',r'''The same point as in issue 2.''',
[(S,r'''There is no factor, and every constant larger than $2/\theta$ is possible in place of $4$.''',
r'''There is no factor, and every constant larger than $2/\theta$ is possible in place of $4$; then $r$ depends also on this constant.''')]))
OPT=[]
OPT.append(('a',r'''Theorem 1.3: the geometric mean (see issue 1) can be put into the statement. The proof needs no change; for lists with multiplicities $\log|p_\nu|\to\log|p|$ in $L^1(I)$ by (2.1).''',
r'''\sup_I|p|\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\sup_E|p|
\]
for all measurable $E\subset I$ with $|E|>0$ and all $p\in\HL$.
\end{theorem}''',
r'''\sup_I|p|\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\exp\Bigl(\frac1{|E|}\int_E\log|p|\,dt\Bigr)\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\sup_E|p|
\]
for all measurable $E\subset I$ with $|E|>0$ and all $p\in\HL$, $p\ne0$.
\end{theorem}'''))
