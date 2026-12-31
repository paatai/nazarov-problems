# Curated by Paata Ivanisvili
# m = 2, X = disc, p_0 = 0 -> infinity: is V = {(c_1,c_2)} convex? Distances of midpoints of support points from V.
import sys
from loewner_V import *
def test(p,dirs,label):
    p=jnp.array(p); S=[]
    for lam in dirs:
        h,c,th=support(lam,p,starts=4); S.append((h,c,th,lam))
    print(label,'p =',np.asarray(p))
    for h,c,th,lam in S: print('   lam',np.round(lam,3),' h = %.5f'%h,' c =',np.round(c,4))
    worst=(0,None)
    for i in range(len(S)):
        for j in range(i):
            mid=(S[i][1]+S[j][1])/2; d,c,_=dist(mid,p,starts=3,init=[S[i][2],S[j][2]]); worst=max(worst,(d,(j,i)))
    print('   largest distance of a midpoint from V: %.5f  pair %s'%worst); return S
r=lambda a,b:np.array([np.exp(1j*a),np.exp(1j*b)])/np.sqrt(2)
if __name__=='__main__':
    D=[r(0,np.pi),r(np.pi,0),r(np.pi/2,-np.pi/2),r(-np.pi/2,np.pi/2),r(0,0),r(np.pi,np.pi)]
    test([0.5+0j,-0.5+0j],D,'opposite')
    test([0.5+0j,0.6+0j],D,'close')
