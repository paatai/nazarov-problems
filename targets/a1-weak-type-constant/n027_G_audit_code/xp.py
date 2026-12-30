# Curated by Paata Ivanisvili
# X_P (least biconcave majorant of g with P on the diagonal) on the grid, its taut string psi, comparison with phi. usage: xp.py file Q P
import numpy as np, sys
def load(fn):
    f=open(fn,'rb'); n=int(np.fromfile(f,np.int32,1)[0]); x=np.fromfile(f,float,n); g=np.fromfile(f,float,n*n).reshape(n,n); return n,x,g
def hull1(x,v):
    st=[]
    for t in range(len(x)):
        while len(st)>=2:
            a,b=st[-2],st[-1]
            if (v[b]-v[a])*(x[t]-x[a])<=(v[t]-v[a])*(x[b]-x[a]): st.pop()
            else: break
        st.append(t)
    return np.interp(x,x[st],v[st])
def XP(x,g,P,it=400):
    h=g.copy(); n=len(x); i=np.arange(n); m=x>1e-9; h[i[m],i[m]]=np.maximum(h[i[m],i[m]],P)
    for k in range(it):
        o=h.copy()
        for r in range(n): h[r,:]=hull1(x,h[r,:])
        h=np.maximum(h,h.T)
        if np.max(h-o)<1e-12: break
    return h
if __name__=='__main__':
    n,x,g=load(sys.argv[1]); P=float(sys.argv[3]); h=XP(x,g,P)-P
    f=open('xp.bin','wb'); np.array([n],np.int32).tofile(f); x.tofile(f); h.tofile(f); f.close()
