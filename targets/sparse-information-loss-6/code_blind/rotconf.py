# Curated by Paata Ivanisvili
# structured f: shells R_i=rho^i, each shell carries its mass near one direction d_i -> h_s(0) nearly constant, b(s) rotates
from adv import *
rng=np.random.default_rng(int(sys.argv[1])) if len(sys.argv)>1 else np.random.default_rng(0)
def structured(N,K,rho,width,rng,blocks=True):
    i=np.arange(K)-K//2; R=rho**i
    dirs=np.concatenate([np.eye(3),-np.eye(3)])
    Y=np.zeros((N,K,3))
    for n in range(N):
        L=rng.integers(1,8); d=[]
        while len(d)<K: 
            v=dirs[rng.integers(6)] if rng.random()<0.7 else (lambda a:a/np.linalg.norm(a))(rng.normal(size=3))
            d+= [v]*L
        Y[n]=R[:,None]*np.array(d[:K])
    s0=(width*R)**2/2*np.ones((N,K))
    w=np.ones((N,K))*R**3
    lw=np.log(w)-3*np.log(R+np.sqrt(s0)+1)
    return lw,Y,np.log(s0)
if __name__=='__main__':
    th=structured(4000,40,1.25,0.2,rng); c=batch(*th)
    y=c['P'];D=c['D'];p=np.linalg.norm(c['du'][:,1:],axis=1); r=c['du'][:,0]
    print('y quantiles',np.round(np.quantile(y,[0,.1,.5,.9]),3),'D',np.round(np.quantile(D,[.1,.5,.9,1]),2))
    i=np.argsort(p/np.sqrt(D))[:8]
    for j in i: print('y %.3f D %.2f |p| %.3f r %.3f B eig'%(y[j],D[j],p[j],r[j]),np.round(np.linalg.eigvalsh(c['A'][j][1:,1:]),2))
