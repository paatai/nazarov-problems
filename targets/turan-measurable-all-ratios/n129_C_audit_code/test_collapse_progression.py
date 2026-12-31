# Curated by Paata Ivanisvili
# Hostile audit of N129-C: for progressions with step h > 7 pi/(3|I|) the collapse of a gap DEcreases N(F) (Issue 4).
import sys; sys.argv=["x","1","0.001"]
import io,contextlib,importlib.util as u, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    s=u.spec_from_file_location("g","test_gap_closing.py"); g=u.module_from_spec(s); s.loader.exec_module(g)
for h in (2.2,2.3,2.4,2.6,3.0):
    H=h*np.pi; per=2/h; d=.02
    F=[(1-per-d/2,1-per),(1-d/2,1.)]; J=[(1-d,1.)]
    for m in (2,3):
        lam=H*(np.arange(m+1)-m/2); a=g.logN(lam,F)[0]/m; b=g.logN(lam,J)[0]/m
        print("h=%.1f pi m=%d: (1/m)log N(F)=%.4f  (1/m)log N(J)=%.4f  difference %.4f  predicted log(2 sin((h-2pi)/2))=%.4f"%(h,m,a,b,a-b,np.log(2*np.sin((H-2*np.pi)/2))))
