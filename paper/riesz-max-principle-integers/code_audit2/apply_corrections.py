# Curated by Paata Ivanisvili
# Replacements proposed by paper audit 2 (N047), each old text must occur exactly once.
R=[]
R.append(("W0",r"""Let $L\ge2$, and let $\psi_i$""",r"""Let $L\ge L_0$ with a large constant $L_0=L_0(d)$, and let $\psi_i$"""))
R.append(("W1",r"""By Lemma~\ref{lem:form}, $\mathcal Q_i(\lambda_i)\ge0$.

\begin{lemma}\label{lem:windows}""",r"""

Since $a$ is nonincreasing, $w\le w_i$, and $\frac{w_i}w$ is not bounded at distances that are much smaller than $r_{i+2}$. Therefore we smooth $\lambda_i$ at the relative scale $e^{-L}$ before we use the form. Let $\varsigma(\sigma,O)=\varsigma_1(\sigma)\varsigma_2(O)$ be a smooth probability density on $\R\times SO(d)$ with support in the $e^{-L}$-neighbourhood of $(0,I)$, $\varsigma\le Ce^{L(1+d(d-1)/2)}$ and $\varsigma_2(O'OO'^{-1})=\varsigma_2(O)$. For a signed measure $\lambda$ on $\R^d\setminus\{0\}$ let $\lambda^\sharp$ be the mean of the images of $\lambda$ under the maps $v\mapsto e^\sigma Ov$ with respect to $\varsigma$. We have $K(e^\sigma Ov)=e^{-s\sigma}OK(v)$, and the mean of $O$ is $\gamma_1I$ with $|\gamma_1-1|\le Ce^{-L}$. So
\begin{equation}\label{eq:sharp}
P_{\lambda^\sharp}(r)=\gamma_1\int\varsigma_1(\sigma)\,e^{-s\sigma}P_\lambda(e^{-\sigma}r)\,d\sigma .
\end{equation}
In particular $P_{\lambda_i^\sharp}(r)=0$ for large $r$, and $\mathcal Q_i(\lambda_i^\sharp)\ge0$ by Lemma~\ref{lem:form}.

\begin{lemma}\label{lem:windows}"""))
R.append(("W2",r"""\sum_{i\ge2}\int\chi(x)\mathcal Q_i(\lambda_i^x)\,d\mu(x)\le""",r"""\sum_{i\ge2}\int\chi(x)\mathcal Q_i\bigl((\lambda_i^x)^\sharp\bigr)\,d\mu(x)\le"""))
R.append(("W3",r"""(2) \emph{Freezing $a$.} For $e^{-(i+2)L}\le r\le e^{-(i-1)L}$ we have""",r"""(2) \emph{Freezing $a$.} For $e^{-(i+3)L}\le r\le3e^{-(i-1)L}$ we have"""))
R.append(("W4",r"""So the difference of the kernels $\Tsym$ for $w$ and for $w_i$ satisfies \eqref{eq:k1} on the window with the additional factor $C(\delta L^2+\one_{\{l_1<e^{-L}l_2\}})$. For $l_1<e^{-L}l_2$ we have $1\le L^{-2}(1+\log\frac{l_2}{l_1})^2$. By \eqref{eq:k2}""",r"""Let $T^i$ be the kernel $\Tsym$ for $w_i$ in place of $w$, and let $T^{i,\sharp}(v,u)$ be the mean of $T^i(gv,g'u)$, where $g=e^\sigma O$ and $g'=e^{\sigma'}O'$ are independent with the density $\varsigma$. Then $\iint T^i\,d\lambda^\sharp\,d\lambda^\sharp=\iint T^{i,\sharp}\,d\lambda\,d\lambda$. We claim that on the window
\begin{equation}\label{eq:smooth}
|T^{i,\sharp}-\Tsym|\le C\bigl(\delta L^2+e^{-L/2}+\one_{\{l_1<e^{-L/2}l_2\}}\bigr)\,l_1^{1-s}l_2^{-s-1}\bigl(\wh(l_1)+\wh(l_2)\bigr).
\end{equation}
Let first $l_1\ge C_0e^{-L}l_2$, with a large constant $C_0=C_0(d)$, or $l_1\ne|v-u|$. Then all distances that occur are at least $e^{-(i+3)L}$, and $w_i\le Cw$ there. So $|T^i-\Tsym|$ is at most $C\delta L^2$ times the right side of \eqref{eq:k1}. Also, $T^i$ is Lipschitz with the constant $C\frac{l_2}{l_1}$ times this right side with respect to the group variables, so $|T^{i,\sharp}-T^i|$ is at most $Ce^{-L}\frac{l_2}{l_1}$ times it. Let now $l_1=|v-u|<C_0e^{-L}l_2$ and $\kappa=e^{-L}|v|\ge e^{-(i+2)L}$. The law of $gv$ has a density of at most $C\kappa^{-d}$, and $|gv-g'u|\le C\kappa$. Since $s-1+2a_i<d$, the mean of $|gv-g'u|^{1-s}w_i(|gv-g'u|)$ is at most $C\kappa^{1-s}w_i(\kappa)\le C\kappa^{1-s}\wh(\kappa)\le Cl_1^{1-s}\wh(l_1)$, where the last step is \eqref{eq:w} with $2l_0<s-1$; and the mean of $|gv-g'u|^{1-s}$ is at most $C\kappa^{1-s}\le Cl_1^{1-s}$. So \eqref{eq:k1} for $T^i$ gives $|T^{i,\sharp}|\le Cl_1^{1-s}l_2^{-s-1}(\wh(l_1)+\wh(l_2))$. This proves \eqref{eq:smooth}. For $l_1<e^{-L/2}l_2$ we have $1\le4L^{-2}(1+\log\frac{l_2}{l_1})^2$. By \eqref{eq:k2}"""))
R.append(("W5",r"""With \eqref{eq:k1} and Schur's test the terms of $\iint\Tsym d\lambda_id\lambda_i$ that contain $\nu_i$""",r"""By \eqref{eq:smooth} the kernel $T^{i,\sharp}$ satisfies \eqref{eq:k1} on the window. With Schur's test the terms of $\iint T^{i,\sharp}d\lambda_id\lambda_i$ that contain $\nu_i$"""))
R.append(("W6",r"""We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$.""",r"""We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$. By \eqref{eq:sharp}, $|P_{\lambda_i^\sharp}(r)-P_{\lambda_i}(r)|$ is at most $Ce^{-L}|P(x,r)|+Cr^{-s}\mu_x(A_r)$ with $A_r=\{v:|\log\frac{|v|}r|\le e^{-L}\}$, and $r^{-s}\mu_x(A_r)\le C\theta(x,2r)$. By Fubini's theorem $\int\wh(r)\,\theta(x,2r)\,r^{-s}\mu_x(A_r)\frac{dr}r\le Ce^{-L}\int\wh\,\theta^2\frac{dr}r$. With \eqref{eq:P} the replacement of $P_{\lambda_i^\sharp}$ by $P_{\lambda_i}$ costs at most $Ce^{-L/2}(E+1+\eps^2W)$."""))
R.append(("W7",r"""Let $\delta L^2\le1$ and $L\ge L(\zeta)$.""",r"""Let $\delta L^2\le1$ and $L\ge L(\zeta,k)$."""))
R.append(("W8",r"""\mathcal Q_i(\lambda_i)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i])'(t)\bigr|^2dt,""",r"""\mathcal Q_i(\lambda_i^\sharp)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i^\sharp])'(t)\bigr|^2dt,"""))
R.append(("W9",r"""We replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms""",r"""As $\varsigma_2$ is a class function, $M_{k\iota}[\lambda^\sharp](t)=\gamma_k\int\varsigma_1(\sigma)e^{-(s+a_i)\sigma}M_{k\iota}[\lambda](t+\sigma)\,d\sigma$ with $|\gamma_k-1|\le C_ke^{-L}$. So $\zeta^i*M_{k\iota}[\lambda_i^\sharp]$ is $\gamma_k$ times the convolution of $M_{k\iota}[\lambda_i]$ with a function that differs from $\zeta^i$ by $O(e^{-L})$ in $C^1$, and we may replace $\lambda_i^\sharp$ by $\lambda_i$. Then we replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms"""))
R+=[
('M1a','Eiderman and Nazarov \\cite[Conjecture~1.1]{EN18} conjectured that for these measures','The following well-known conjecture is stated in \\cite[Conjecture~1.1]{EN18}: for these measures'),
('M1b','Eiderman and Nazarov conjectured that $\\sup_{\\R^d}|R^s\\mu|','A well-known conjecture, stated by Eiderman and Nazarov, says that $\\sup_{\\R^d}|R^s\\mu|'),
('M2',"for fixed $h$ and large $m$ $e(x_m,t'-h)^2\\le Ce^{3h/2}e_m^2$.","for fixed $h$ and large $m$ $\\mathcal M(x_m,t'-h)\\,e(x_m,t'-h)^2\\le8e^{3h/2}\\mathcal M'e_m^2$, that is, $\\int\\dist(y,L_m^h)^2\\varpi(e^{-h}y)\\,d\\sigma_m\\le Ce^{(n+2)h+3h/2}e_m^2$."),
('M3','around the points of $L\\cap B(0,1)$, converges uniformly','around the points of $B(0,1)$, converges uniformly'),
]
import sys
if __name__=="__main__":
    t=open(sys.argv[1]).read()
    for k,o,n in R:
        c=t.count(o); print(k,"occurrences:",c); assert c==1
        t=t.replace(o,n)
    open(sys.argv[2],"w").write(t)
