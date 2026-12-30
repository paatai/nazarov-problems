# Curated by Paata Ivanisvili
# signs of Y_k(x) = -d/dt_k log|q_t(x)/q_t(x*)| at points x of E, for the L2-extremal q (two clusters), t = zeros of q in E (completed by gap zeros)
import numpy as np, sys
from flint import acb_mat, acb, arb, ctx
import peaks
from peaks import *
def study(s,k,E,x0=0.0,verbose=True):
    m=2*k-1; cl,idx,c,zE=peaks.main(s,k,E,x0)
    t=[z for b in zE for z in b]; lab=['L']*len(zE[0])+['R']*len(zE[1])
    zall=realzeros(cl,idx,c,x0+1e-3,1.0,5000); extra=[z for z in zall if min(abs(float((z-w).mid())) for w in t)>1e-6]
    ga=[z for z in extra if E[0][1]<float(z.mid())<E[1][0]]
    need=m-len(t); 
    if need>0:
        ga=sorted(ga,key=lambda z:-float(z.mid()))[:need]; t+=ga; lab+=['G']*len(ga)
    if len(t)!=m: print("   zeros in E:",len(t),"need",need,"-> skip"); return
    A=acb_mat([ev(cl,idx,z) for z in t]+[ev(cl,idx,x0)]); 
    rhs=acb_mat([[(-val(cl,idx,c,t[j],1) if i==j else acb(0)) for j in range(m)] for i in range(m+1)]); X=A.solve(rhs)
    # evaluation points: midpoints between zeros + maxima of |q| in E
    xs=[]
    for (a,b) in E:
        g=np.linspace(a,b,600); v=np.array([abs(float((val(cl,idx,c,float(x)).real*arb(2)**0).log().mid())) if False else float(abs(val(cl,idx,c,float(x))).log().mid()) for x in g])
        pk=[i for i in range(len(g)) if (i==0 or v[i]>=v[i-1]) and (i==len(g)-1 or v[i]>=v[i+1])]; xs+= [(float(g[i]),v[i]) for i in pk]
    mx=max(v for _,v in xs); bad=0;tot=0; out=[]
    qd=val(cl,idx,c,x0,1)/val(cl,idx,c,x0)
    for x,v in xs:
        e=ev(cl,idx,x); q=val(cl,idx,c,x); Y=[-float((sum((e[r]*X[r,j] for r in range(m+1)),acb(0))/q).real.mid()) for j in range(m)]
        L=sum(y for y,l in zip(Y,lab) if l=='L'); R=sum(y for y,l in zip(Y,lab) if l!='L')
        side='L' if x<=E[0][1] else 'R'
        D=(float(qd.real.mid())+R) if side=='L' else -L
        neg=sum(1 for y,l,tt in zip(Y,lab,t) if (float(tt.mid())<x and y<0) or (float(tt.mid())>x and y>0)); bad+=neg; tot+=m
        out.append((round(x,3),side,round(v-mx,2),round(D/m,3),neg))
    print("   (x, block, log|q|-max, D(x)/m, number of k with wrong sign of Y_k):"); print("  ",out)
    print("   wrong signs in total: %d of %d;  max D/m over peaks: %.3f"%(bad,tot,max(o[3] for o in out)))
if __name__=="__main__":
    E=[(.1,.3),(.7,1.)]
    for s in (1.,2.,3.,4.): study(s,12,E)
