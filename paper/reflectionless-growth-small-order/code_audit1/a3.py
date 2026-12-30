# Curated by Paata Ivanisvili
# Remark 6.1: 0<A<pi for s>3 with (6.1), small theta; and a pair without (6.1); the expansion for l=0, y->0
import mpmath as mp
from a2f import A
mp.mp.dps=30
psi=mp.digamma
def gap(s,d): return psi(mp.mpf(3)/2)+psi(mp.mpf(d+1)/2)-psi(mp.mpf(s)/2)-psi(mp.mpf(d-s)/2)
for s,d in ((4,6),(4,8),(4,11),(4,15),(5,12),(5.5,11),(7.3,11),(20,22),(6,12),(4,16)):
    s=mp.mpf(s); g=gap(s,d); mx=-mp.inf; mn=mp.inf
    for th in (mp.mpf('1e-3'),mp.mpf('1e-5')):
        for l in list(range(0,12))+[30,300]:
            for j in range(-20,17):
                y=mp.mpf(10)**(mp.mpf(j)/4); a=A(l,y,s,d,th)[0]; mx=max(mx,(a-mp.pi)/min(y,1)); mn=min(mn,a)
    y=mp.mpf('1e-4'); th=mp.mpf('1e-9'); c=(mp.pi-A(0,y,s,d,th)[0])/y
    print('s=%s d=%d: (6.1) gap %s; max (A-pi)/min(y,1) = %s; min A = %s; slope at l=0: %s'%(mp.nstr(s,3),d,mp.nstr(g,5),mp.nstr(mx,4),mp.nstr(mn,3),mp.nstr(c,5)))
