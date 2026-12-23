"""Writes fixes.diff (all findings of AUDIT_paper_1.md) for main.tex.
Every old text must occur exactly once.  Usage: python3 make_fixes.py MAIN_TEX OUTPUT_FOLDER"""
import sys, os, subprocess, tempfile
src, out = sys.argv[1], sys.argv[2]
s0 = open(src, encoding='utf-8').read()

def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:90])
    return s.replace(old, new)

s = s0
# 1: coordinates of the harmonics in Section 11.2
s = rep(s, r"We discretized the block of the mode $4$ with spherical harmonics of degree at most $90$. Its determinant",
        r"We discretized the block of the mode $4$ with spherical harmonics of degree at most $90$ in the coordinates $(x_1,x_2,x_3/3)$, in which $K(a)$ is less elongated. Its determinant")
s = rep(s, r"and with harmonics of degree at most $60$, gives for $a=0.155578$",
        r"and with harmonics of degree at most $60$ in the same coordinates, gives for $a=0.155578$")
# 2: what the number 4.6e-9 refers to
s = rep(s, r"In random directions, and with a different quadrature, they agree with those of $K_2$ up to $4.6\cdot10^{-9}$. For the first-order perturbation alone the difference is up to $3\cdot10^{-4}$.",
        r"In eight random directions, and with a different quadrature, they agree with those of $K_2$ up to $4.6\cdot10^{-9}$; on the grid of $456$ directions that is used in Newton's method, up to $2.5\cdot10^{-8}$. For the first-order perturbation alone the difference in the eight directions is up to $3.4\cdot10^{-4}$.")
# 3: what the cited manuscript states, and where the missing symmetry comes from
s = rep(s, r"According to an unrefereed manuscript \cite{He26} there are bodies without a centre of symmetry, arbitrarily close to the ball, for which this function is constant; the proof also uses a weighted circle transform.",
        r"According to an unrefereed manuscript \cite{He26} there are smooth convex bodies, arbitrarily close to the ball but not balls, for which this function is constant; the proof also uses a weighted circle transform.")
s = rep(s, r"and $\frac12(A-A)$ has the same perimeter as $A$. So the largest perimeters do not distinguish the bodies in Theorem~\ref{t:main} either.",
        r"and $\frac12(A-A)$ has the same perimeter as $A$. So the bodies of \cite{He26} that are close enough to the ball have no centre of symmetry \cite[Corollary~A.1]{P1}, and the largest perimeters do not distinguish the bodies in Theorem~\ref{t:main} either.")
# 4: notation c_1, c_2 (Section 1.7: positive constants)
s = rep(s, r"There are numbers $c_1(\delta),c_2(\delta)=O(\delta)$ such that $e_\delta=h_\delta-G_{c,\tau}''+c_1(\delta)\phi_1+c_2(\delta)\phi_2$ has the two vanishing moments.",
        r"There are real numbers $\varsigma_1(\delta),\varsigma_2(\delta)=O(\delta)$ such that $e_\delta=h_\delta-G_{c,\tau}''+\varsigma_1(\delta)\phi_1+\varsigma_2(\delta)\phi_2$ has the two vanishing moments.")
# 5: choice of m_0
s = rep(s, r"If $l_\alpha$ is the degree of $Y_\alpha$ and $m_0$ is even, then $|c_{\alpha\beta}|",
        r"We take $m_0$ even. If $l_\alpha$ is the degree of $Y_\alpha$, then $|c_{\alpha\beta}|")

with tempfile.TemporaryDirectory() as d:
    for k, t in (('a', s0), ('b', s)):
        os.mkdir(f'{d}/{k}'); open(f'{d}/{k}/main.tex', 'w', encoding='utf-8').write(t)
    r = subprocess.run(['diff', '-u', '--label', 'a/main.tex', '--label', 'b/main.tex', 'a/main.tex', 'b/main.tex'], cwd=d, capture_output=True, text=True)
    open(os.path.join(out, 'fixes.diff'), 'w', encoding='utf-8').write(r.stdout)
