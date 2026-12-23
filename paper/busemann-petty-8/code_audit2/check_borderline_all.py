# gamma_n for every 3 <= n <= 90, exact (independent program border2.py)
import importlib.util,io,contextlib
from fractions import Fraction as F
spec=importlib.util.spec_from_file_location('b','check_borderline.py'); b=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(b)
ok=True
for n in range(3,91):
    be=F(-8*(n*n-4*n-7),(n+1)*(n+12)); f=b.S([{},{4:F(1)},{6:be}]); D=b.deficit(f,n); E=b.deficit(b.I(f,n),n); c=F(9,(n+1)**2)
    g=F(5184*(n-1)*(n-2)*b.pn(n),(n+1)**3*(n+2)**4*(n+3)*(n+4)**2*(n+5)*(n+6)**2*(n+8)*(n+10)*(n+12)**2*(n+14))
    ok&= D[2]==F(24*(n-1)*(n+1),(n+2)**2*(n+4)*(n+6)) and all(E[i]-c*D[i]==0 for i in range(4)) and E[4]-c*D[4]==g and g>0
print('formulas for a, gamma_n and gamma_n > 0 confirmed for 3 <= n <= 90:',ok)
