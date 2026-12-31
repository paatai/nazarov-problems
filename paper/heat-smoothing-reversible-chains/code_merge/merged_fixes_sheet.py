# Curated by Paata Ivanisvili
# Change of the sheet problems/N213-heat-smoothing-conjecture-mendel-naor-real-value/problem.tex for version 1.0 of paper/heat-smoothing-reversible-chains: (place, reason, old, new).
# Usage: python3 merged_fixes_sheet.py old.tex new.tex
S = [
('Section "Our progress", list of the papers', 'the sentence "There is no paper on (xiv)-(xxii) yet" is not true any more; new entry for the paper',
 r'''Items (vii)--(xxii) are newer and are not in this paper. There is no paper on (xiv)--(xxii) yet; complete proofs are in the target folders.\\''',
 r'''Items (vii)--(xxii) are newer and are not in this paper. There is no paper on (xiv)--(xviii) yet; complete proofs are in the target folders.\\
Paper on (xix)--(xxii): Curated by Paata Ivanisvili, \emph{Heat smoothing on spectral subspaces of reversible Markov chains}
(\texttt{paper/heat-smoothing-reversible-chains/main.pdf}, version~1.0, 15~pp.; paper final, passed two independent paper audits). Two bounds are sharper there: in (xix)(b) the lower bound has $L^{-\omega_p}$, $\omega_p=\frac2\pi\arcsin(1-\frac2p)<1-\frac2p$, and in (xxii)(c) the factor $2e^{2t}-1$ is replaced by $1+\frac{2(p-1)}p(e^{2t}-1)$, so the last exponent is $-(p-1)\,t\,I_p(f)$. New there: for sums of measure preserving involutions that do not commute the linear rate is false for every $p>2$. Not in the paper: the remark on a constant factor in front in (xix)(a), the surface in (xix)(c), the factor $e^{-3}$ and the bound for the energy in (xx), the form in $L^2$ in (xxi)(a), the statement on Gauss space in (xxi)(b), and (xxi)(c); for these the complete proofs are in the target folder.\\'''),
]


def apply(s):
    for place, why, old, new in S:
        assert s.count(old) == 1, (place, s.count(old))
        s = s.replace(old, new)
    return s


if __name__ == '__main__':
    import sys
    open(sys.argv[2], 'w').write(apply(open(sys.argv[1]).read()))
    print(len(S), 'change applied')
