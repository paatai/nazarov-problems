# Curated by Paata Ivanisvili
import numpy as np, subprocess, sys
rng=np.random.default_rng(3)
def ifs(maps,ratio,N,depth):
    k,d=maps.shape; x=np.zeros((N,d))
    for j in range(depth): x=x*ratio+maps[rng.integers(k,size=N)]
    return x
def run(nm,Y,s,per,M,base=0.03):
    inp='%d %d %.12f\n'%(Y.shape[1],Y.shape[0],s)+' '.join('%.7g'%v for v in Y.ravel())
    o=subprocess.run(['./ent',str(base),str(per),str(M)],input=inp,capture_output=True,text=True).stdout
    print('##',nm,'s=%.3f'%s); print(o,flush=True)
if __name__=="__main__":
    N=int(sys.argv[1]); M=int(sys.argv[2]); which=sys.argv[3:]
    h=np.sqrt(3)/2; ex={}
    ex['gasket']=(np.array([[0,0],[1,0],[.5,h]])*0.5,0.5,np.log(3)/np.log(2))
    ex['4corner']=(np.array([[0,0],[1,0],[0,1],[1,1]])*0.75,0.25,1.0)
    ex['carpet']=(np.array([(i,j) for i in range(3) for j in range(3) if (i,j)!=(1,1)])/3.,1/3.,np.log(8)/np.log(3))
    ex['cantor1d']=(np.array([[0.],[2/3.]]),1/3.,np.log(2)/np.log(3))
    ex['vicsek']=(np.array([[1,1],[0,1],[2,1],[1,0],[1,2]])/3.,1/3.,np.log(5)/np.log(3))
    ex['dust3d']=(np.array([(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)])*0.75,0.25,1.5)
    for nm in which:
        m,r,s=ex[nm]; run(nm,ifs(m.astype(float),r,N,14),s,1/r,M)
