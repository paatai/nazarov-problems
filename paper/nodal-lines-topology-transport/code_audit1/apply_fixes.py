# Curated by Paata Ivanisvili
# Applies the corrections C1-C6 of n091_AUDIT_paper_TT_1.md to a copy. Usage: python3 apply_fixes.py main.tex outdir
import sys, os
L=[('C1',r"Let $0<\theta\le\frac{\beta-5}4$, $\lambda=\log L$ and",r"Let $0<\theta\le\min\{1,\frac{\beta-5}4\}$, $\lambda=\log L$ and"),
('C2a',r"(4)~Let $n$ be odd. Almost every four-dimensional space",r"(4)~Let $n\ge11$ be odd. Almost every four-dimensional space"),
('C2b',r"For the random spherical harmonic of degree $n$ this gives four arms to the distance $c_\delta$ with probability at least $n^{-6-\delta}$.",r"For the random spherical harmonic of large degree $n$ this gives four arms to the distance $c_\delta$ with probability at least $n^{-6-\delta}$."),
('C3a',r"with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}. The usual tools",r"with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}. In \cite[Theorem~1.1]{FPP2} the lower bound is proved with every exponent $C>7$ and a constant that depends on $C$. The usual tools"),
('C3b',r"\quad(n\ge n_0,\ 1\le r\le n^{c_2}) ."+"\n"+r"\end{equation}",r"\quad(n\ge n_0,\ 1\le r\le n^{c_2}) ."+"\n"+r"\end{equation}"+"\n"+r"The numbers $C_2$ and $c_2$ are not explicit there. By \cite[Theorem~1.3]{FPP2} for every $\delta>0$ we have $\pi_4^{(n)}(r)\ge c_\delta r^{-5-\delta}$ if $n\ge n_\delta$ and $1\le r^{5/2+\delta}\le n$."),
('C3c',r"\bibitem{MN17}",r"\bibitem{FPP2}"+"\n"+r"Curated by Paata Ivanisvili, \emph{Four-arm saddles of random spherical harmonics and large nodal components, II}, companion paper, 2026."+"\n\n"+r"\bibitem{MN17}"),
('C4',r"An example is a field with a smooth spectral density that is carried by a thin annulus $\{1-\eps<|\om|<1+\eps\}$ and invariant under $\vr$, a random wave with a smoothed spectrum.",r"An example is a field for which the Fourier transform $\hat q$ is a smooth real function that is carried by a thin annulus $\{1-\eps<|\om|<1+\eps\}$ and invariant under $\vr$, a random wave with a smoothed spectrum."),
('C5',r"$\chi(r,\ell_0)\le C/r$ for $r\ge1$ \cite[Corollary~4.3]{MRV23}.",r"$\chi(r,\ell_0)\le C/r$ for $r\ge1$ \cite[Proposition~4.2 and the proof of Corollary~4.3]{MRV23}.")]
t=open(sys.argv[1]).read(); os.makedirs(sys.argv[2],exist_ok=True)
for k,a,b in L:
    print(k,t.count(a)); assert t.count(a)==1,(k,t.count(a)); t=t.replace(a,b)
open(os.path.join(sys.argv[2],'main.tex'),'w').write(t)
