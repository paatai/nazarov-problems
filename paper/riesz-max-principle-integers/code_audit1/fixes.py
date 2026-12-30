# Curated by Paata Ivanisvili
# Paper audit 1 of riesz-max-principle-integers (N047): all proposed corrections as pairs (old text, new text).
# usage: python3 fixes.py main.tex patched.tex      (checks that every old text occurs exactly once)
import sys

F = []


def fix(num, old, new):
    F.append((num, old, new))


# ---------------------------------------------------------------- Issue 1 (major): Section 4.5, Lemma 4.4
fix("1a", r"""This is the form $\mathcal Q_w$ for the pure power $w_i$ in place of $w$. By Lemma~\ref{lem:form}, $\mathcal Q_i(\lambda_i)\ge0$.
""", r"""This is the form $\mathcal Q_w$ for the pure power $w_i$ in place of $w$.

If $|v-u|$ is much smaller than $r_i$, then $w_i(|v-u|)$ can be much larger than $w(|v-u|)$. Therefore we smooth $\lambda_i$ before we use the positivity. Let $\kappa=e^{-L}$, let $(\vartheta,X)$ be a random element of the unit ball of $\R\times\mathfrak{so}(d)$ with a smooth density, and let $gv=e^{\kappa\vartheta}e^{\kappa X}v$; so $g$ is a random dilation and rotation. For a signed measure $\lambda$ let $\lambda^\kappa$ be the mean of the images of $\lambda$ under $g$. For $v\ne0$ we have $|gv-v|\le C\kappa|v|$, and $gv$ has a density that is at most $C(\kappa|v|)^{-d}$. Since $K(gv)=e^{-s\kappa\vartheta}e^{\kappa X}K(v)$,
\[
P_{\lambda^\kappa}(r)=\EE\bigl[e^{-s\kappa\vartheta}e^{\kappa X}P_\lambda(e^{-\kappa\vartheta}r)\bigr].
\]
So $\lambda_i^\kappa$ has a bounded density and compact support in $\R^d\setminus\{0\}$, $P_{\lambda_i^\kappa}(r)=0$ for large $r$, and $\mathcal Q_i(\lambda_i^\kappa)\ge0$ by Lemma~\ref{lem:form}.
""")
fix("1b", r"""If $\delta L^2\le1$, then
\[
\sum_{i\ge2}\int\chi(x)\mathcal Q_i(\lambda_i^x)\,d\mu(x)\le""", r"""There is $L_0$ such that for $L\ge L_0$ and $\delta L^2\le1$
\[
\sum_{i\ge2}\int\chi(x)\mathcal Q_i\bigl((\lambda_i^x)^\kappa\bigr)\,d\mu(x)\le""")
fix("1c", r"""(2) \emph{Freezing $a$.} For $e^{-(i+2)L}\le r\le e^{-(i-1)L}$ we have $|\log\frac w{w_i}|\le C\delta L^2$, and $r|(w-w_i)'|$, $|h-(1-a_i)w_i|$ and $r|(h-(1-a_i)w_i)'|$ are at most $C\delta L^2w$. The function $G$ enters only through differences, that is, through the values of $h$ between $l_1$ and $l_3$. So the difference of the kernels $\Tsym$ for $w$ and for $w_i$ satisfies \eqref{eq:k1} on the window with the additional factor $C(\delta L^2+\one_{\{l_1<e^{-L}l_2\}})$. For $l_1<e^{-L}l_2$ we have $1\le L^{-2}(1+\log\frac{l_2}{l_1})^2$. By \eqref{eq:k2} the total error is at most $C(\delta L^2+L^{-2})(E+1)$.
""", r"""(2) \emph{Freezing $a$.} Let $\Tsym_i$ be the kernel $\Tsym$ for the weight $w_i$, and let $\widetilde T_i(v,u)$ be the mean of $\Tsym_i(gv,g'u)$, where $g'$ is an independent copy of $g$. Then the first term of $\mathcal Q_i(\lambda_i^\kappa)$ is $-\iint\widetilde T_i\,d\lambda_i\,d\lambda_i$. Let $v,u$ be in the window, that is, $\psi_i(t_v)\psi_i(t_u)\ne0$. For $e^{-(i+2)L}\le r\le3e^{-(i-1)L}$ we have $|\log\frac w{w_i}|\le C\delta L^2$, and $r|(w-w_i)'|$, $|h-(1-a_i)w_i|$ and $r|(h-(1-a_i)w_i)'|$ are at most $C\delta L^2w$. The function $G$ enters only through differences, that is, through the values of $h$ between $l_1$ and $l_3$. The weight $w_i$ satisfies \eqref{eq:w}, so \eqref{eq:k1} holds for $\Tsym_i$ with $w_i$ in place of $\wh$; and the proof of \eqref{eq:k1} shows that $|v||\nabla_v\Tsym_i|+|u||\nabla_u\Tsym_i|$ is at most $\frac{Cl_3}{|v-u|}$ times this bound.

If $|v-u|\ge\kappa^{1/2}|v|$, then $l_1\ge e^{-(i+2)L}$. So $|\Tsym-\widetilde T_i|$ is at most $C(\delta L^2+\kappa^{1/2})$ times the right side of \eqref{eq:k1}.

Let $|v-u|<\kappa^{1/2}|v|$ and $l=\max\{|v-u|,\kappa|v|\}$. The point $gv-g'u$ has a density that is at most $C(\kappa|v|)^{-d}$, and its distance from $v-u$ is at most $C\kappa|v|$. Since $2a_1<d-s$, the mean of $|gv-g'u|^{1-s}\bigl(w_i(|gv-g'u|)+w_i(|v|)\bigr)$ is at most $Cl^{1-s}(w_i(l)+w_i(|v|))$. As $l\ge e^{-(i+2)L}$, we get
\[
|\widetilde T_i(v,u)|\le C\,l^{1-s}|v|^{-s-1}\bigl(\wh(l)+\wh(|v|)\bigr).
\]
Here $1\le\frac C{L^2}(1+\log\frac{l_2}{l_1})^2$. So \eqref{eq:k2} with the factor $\frac C{L^2}$ bounds the contribution of these pairs to the integrals of $|\Tsym|$, and of $|\widetilde T_i|$ if $|v-u|\ge\kappa|v|$. For $|\widetilde T_i|$ and $|v-u|<\kappa|v|$ we take $y=x+v$ as the base point and integrate in $u$ first. By \eqref{eq:w} these pairs contribute at most
\[
C\int_{B(0,3)}\int_0^1\kappa\,\theta(y,2\kappa r)\,\theta(y,2r)\bigl(\wh(\kappa r)+\wh(r)\bigr)\frac{dr}r\,d\mu(y)\le C\kappa^{1-\max\{a_1,l_0\}}(E+1).
\]
So the total error is at most $C(\delta L^2+L^{-2})(E+1)$.
""")
fix("1d", r"""the integral of $|u-v|^{1-s}\wh(|u-v|)$ over the part $\{|u-v|<\frac12|v|\}$ of a sphere $\{|u|=q\}$ is at most $C|v|^{d-s}\wh(|v|)$, by \eqref{eq:w}. With \eqref{eq:k1} and Schur's test the terms of $\iint\Tsym d\lambda_id\lambda_i$ that contain $\nu_i$""", r"""the integral of $|u-v|^{1-s}w_i(|u-v|)$ over the part $\{|u-v|<\frac12|v|\}$ of a sphere $\{|u|=q\}$ is at most $C|v|^{d-s}w_i(|v|)$, and $g'$ maps such spheres to such spheres. With \eqref{eq:k1} for $\Tsym_i$ and Schur's test the terms of $\iint\widetilde T_i\,d\lambda_id\lambda_i$ that contain $\nu_i$""")
fix("1e", r"""(4) \emph{The terms with $|P|^2$.} We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$.
""", r"""(4) \emph{The terms with $|P|^2$.} We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$. Let $A_r=\{e^{-\kappa}r\le|v|\le e^\kappa r\}$. By the formula for $P_{\lambda^\kappa}$ we have $|P_{\lambda_i^\kappa}(r)-\psi_i(\log\frac1r)P(x,r)|\le C\kappa|P(x,r)|+Cr^{-s}\mu_x(A_r)$. Here $(r^{-s}\mu_x(A_r))^2\le C\theta(x,3r)\,r^{-s}\mu_x(A_r)$, and $\int\one_{A_r}(v)\frac{dr}r=2\kappa$ for every $v\ne0$. So the replacement of $P_{\lambda_i^\kappa}$ by $\psi_iP$ costs at most $C\kappa^{1/2}\int\wh(r)\bigl(|P(x,r)|^2+\theta(x,8r)^2\bigr)\frac{dr}r$ over the window, extended by a constant factor. Use \eqref{eq:P}.
""")
fix("1f", r"""\mathcal Q_i(\lambda_i)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i])'(t)\bigr|^2dt,
\]""", r"""\mathcal Q_i(\lambda_i^\kappa)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i^\kappa])'(t)\bigr|^2dt,
\]""")
fix("1g", r"""\zeta^i*M_{k\iota}[\lambda_i](t)=e^{a_it}\int\zeta\bigl(t-\log\tfrac1{|v|}\bigr)|v|^{-s}Y_{k\iota}(\hat v)\,d\lambda_i(v).
\]
We replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms""", r"""\zeta^i*M_{k\iota}[\lambda_i^\kappa](t)=e^{a_it}\int\zeta\bigl(t-\log\tfrac1{|v|}\bigr)|v|^{-s}Y_{k\iota}(\hat v)\,d\lambda_i^\kappa(v).
\]
We replace $\lambda_i^\kappa$ by $\lambda_i$; as $|gv-v|\le C\kappa|v|$, this costs $O(\kappa)$ times expressions of the kind mentioned below. Then we replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms""")

# ---------------------------------------------------------------- Issue 2 (minor): what was known for d-1<s<d
fix("2", r"""and for $d-1<s<d$ \cite{ENV14}; for""", r"""and for $d-1<s<d$ (\cite{ENV14} for smooth densities, \cite[Proposition~3.7]{MP} for continuous ones); for""")

# ---------------------------------------------------------------- Issue 3 (minor): what was known about Theorem 3
fix("3", r"""with \eqref{eq:good}, $n=s$ \cite[Proposition~8.1]{Z}.""", r"""with \eqref{eq:good}, $n=s$ \cite[Proposition~8.1]{Z}. For $1<s<\frac43+\eta_d$ and for $n<s<n+\eta$ with $n$ as in Theorem~\ref{thm:mp} the measure is zero without the assumption \eqref{eq:sq} \cite[Theorem~1]{CI}, \cite[Theorem~1]{Z}.""")

# ---------------------------------------------------------------- Issue 4 (cosmetic): the case E_R=0
fix("4", r"""\item[(i)] \emph{At most $m$ eigenvalues""", r"""\item[(i)] \emph{If $E_R(x)>0$, then at most $m$ eigenvalues""")

# ---------------------------------------------------------------- Issue 5 (cosmetic): the function g in the proof of Theorem 2
fix("5", r"""Let $f,g$ be as in \eqref{eq:pair}. Let $f_j=f-c_jf_0$ with a fixed Lipschitz function $f_0\ge0$ of compact support, $\int f_0\,d\mu>0$, and $c_j\to0$""", r"""Let $f$ be as in \eqref{eq:pair}, and let $f_0\ge0$ be a fixed Lipschitz function of compact support with $\int f_0\,d\mu>0$. We choose $g$ with $g=1$ near $\supp f\cup\supp f_0$. Let $f_j=f-c_jf_0$ with $c_j\to0$""")

# ---------------------------------------------------------------- Issue 6 (cosmetic): de Bruijn's identity
fix("6", r"""de~Bruijn's identity \cite[Theorem~17.7.2]{CoverThomas} gives""", r"""de~Bruijn's identity (\cite[Theorem~17.7.2]{CoverThomas} for $d=1$; the proof for $\R^d$ is the same) gives""")

if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for num, old, new in F:
        c = s.count(old)
        print("fix %-3s old text found %d time(s)" % (num, c))
        assert c == 1
        s = s.replace(old, new)
    open(sys.argv[2], "w").write(s)
