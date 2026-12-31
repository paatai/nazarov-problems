# Curated by Paata Ivanisvili
# n017 B3, Lemma 7.1 for K=|x-y|^-3 (n=2, N=3), tested on random multiscale chains. x sits at the origin of a chain of rings A_i={2^(i-1)<=|y|_inf<2^i}, i=1..h (cubes R_i of side ~2^i around x; ring distance ~ side, i.e. gamma=0).
# sigma: in each ring up to 3 atoms with random y1 offset and mass on many scales; w: atoms with random x1 offset in every ring and near x. Normalized so that A^2-type products int_{R_i} int_{R_i}(x1-y1)^2 ds dw <= 2^(6i) (condition (A)) for all i.
# In most trials one far ring is mirrored (y1 -> 2x1-y1) and rescaled so that T1_S(x)=0 (forced cancellation). Second run: sign changing kernel (x2-y2)/|x-y|^4 (control).
# For each P=R_p that is a peak: e=Z_P(x); if |T_B|<e/8 and |T_S|<e/16, compute the best constant in the CONCLUSION of the key estimate for this point:
#   c = min over R_i, i>=p, of e^2 / ( n_{R_i}^2 * 2^{C1(i-p)} ), with C1=2N+8 and with C1=2N+8 replaced by steps where sigma or Z grows (the general alternative (N)) through dynamic programming.
import numpy as np, sys
rng=np.random.default_rng(3); N=3; eps=.01; BB=8*N+16
def ker(D,kind):
    r2=(D**2).sum(-1); return D[...,0]/r2**1.5 if kind=='pos' else D[...,0]*D[...,1]/r2**2
def trial(kind):
    h=rng.integers(4,22); Y=[];S=[];ring=[]; X=[];W=[];rx=[]
    base=10**rng.uniform(-6,0); 
    for i in range(1,h+1):
        for _ in range(rng.integers(0,4)):
            r=2.**i*rng.uniform(.5,1); y1=base*rng.normal()*2.**(rng.uniform(0,1)*i*rng.choice([0,.5,1])); y1=np.clip(y1,-r,r); Y.append((y1,r*rng.choice([-1,1]))); S.append(10**rng.uniform(-3,3)*2.**(rng.choice([0,2,4])*i)); ring.append(i)
        for _ in range(rng.integers(0,3)):
            r=2.**i*rng.uniform(.5,1)*.99; X.append((base*rng.normal()*2.**(rng.uniform(0,1)*i*rng.choice([0,.5,1])),r*rng.choice([-1,1]))); W.append(10**rng.uniform(-3,6)); rx.append(i)
    if len(Y)<2: return None
    X.append((base*rng.normal()*10**rng.uniform(0,2),0.)); W.append(10**rng.uniform(-6,0)); rx.append(0)
    Y=np.array(Y);S=np.array(S);ring=np.array(ring);X=np.array(X);W=np.array(W);rx=np.array(rx); x=X[-1]
    if rng.random()<.9:
        kx=ker(x[None]-Y,kind)*S; E=np.array([kx[ring==i].sum() for i in range(h+1)]); c=[i for i in range(2,h+1) if E[i]!=0]
        if len(c)>=1:
            i0=c[rng.integers(len(c))] if rng.random()<.5 else c[-1]; rest=E.sum()-E[i0]
            if rest!=0:
                if rest*E[i0]>0:
                    m=ring==i0
                    if kind=='pos' or rng.random()<.5: Y[m,0]=2*x[0]-Y[m,0]
                    else: Y[m,1]=-Y[m,1]
                kx=ker(x[None]-Y,kind)*S; e0=kx[ring==i0].sum()
                if e0*rest<0: S[ring==i0]*=-rest/e0
    A=max((W[rx<=i][:,None]*S[ring<=i][None]*(X[rx<=i][:,None,0]-Y[ring<=i][None,:,0])**2).sum()/2.**(2*N*i) for i in range(1,h+1))
    if A==0: return None
    S=S/A                                      # now (A) holds with constant 1
    D=X[:,None]-Y[None]; k=ker(D,kind)*S
    tests=max(((k[:,(ring<=i)].sum(1)**2*W).sum()/S[ring<=i].sum()) for i in range(1,h+1) if (ring<=i).any())
    return h,Y,S,ring,X,W,rx,k,tests
for kind in ('pos','sign'):
  worst=[]; cnt=0; nU=nN=0
  while cnt<int(sys.argv[1]):
      t=trial(kind); cnt+=1
      if t is None: continue
      h,Y,S,ring,X,W,rx,k,tests=t
      if tests>1: S=S/tests; k=k/tests; tests=1.
      kx=k[-1]; Z=np.array([np.abs(kx[ring==i]).sum() for i in range(h+1)]); E=np.array([kx[ring==i].sum() for i in range(h+1)]); TS=E.sum(); TX=k.sum(1)
      sR=np.array([S[ring<=i].sum() for i in range(h+1)]); wR=np.array([W[rx<=i].sum() for i in range(h+1)]); IT=np.array([(W[rx<=i]*TX[rx<=i]**2).sum() for i in range(h+1)]); n2=(sR+IT)/wR
      # best[p]: smallest log2 loss q with Z_p^2 <= 2^q * n_R^2 *(gains): dynamic programming from the top, moves: end at R_i (loss 2N(i-p)), light step+growth as in (N)
      for p in range(1,h+1):
          e=Z[p]
          if e<=0 or any(Z[r]>4*2.**(-(1-eps)*(p-r))*e for r in range(1,p)): continue
          if abs(TS)>=e/16: nU+=1; continue
          if any(Z[r]>0 for r in range(p+1,h+1))==False and False: continue
          nN+=1
          # (N) with constant c: reachable states P_l; (N1) slack and (N2) slack allowed up to factor c, search the smallest c on a log grid
          def need(l0):
              seen={l0:0.}; best=1e9; st=[l0]
              while st:
                  l=st.pop(); cl=seen[l]
                  for I in range(0,h-l+1):
                      lack=max(0.,np.log2(S[ring<=l].sum()/max(sR[l+I],1e-300))+BB*I) if I>0 else 0.
                      c1=max(cl,lack)
                      for Ip in range(0,min(3,h-l-I+1)):
                          i=l+I+Ip
                          if n2[i]>0: best=min(best,max(c1,np.log2(Z[l]**2/n2[i])-2*N*I))
                      for D_ in range(1,h-l-I+1):
                          m=l+I+D_
                          if Z[m]>0:
                              c2=max(c1,2*(np.log2(Z[l]/Z[m])+(1-4*eps)*D_))
                              if c2<best and c2<seen.get(m,1e9): seen[m]=c2; st.append(m)
              return best
          worst.append((need(p),h,p))
  worst.sort(reverse=True); w=[a[0] for a in worst]
  print(kind+': trials %d; peaks with (U): %d; peaks that need (N): %d; log2 of the constant needed in (N): max %.1f, 99.9%% %.1f, 99%% %.1f, median %.1f'%(cnt,nU,nN,w[0],w[int(len(w)*.001)],w[int(len(w)*.01)],w[len(w)//2]))
  for lo,hi in ((4,9),(9,14),(14,22)): v=[a[0] for a in worst if lo<=a[1]<hi]; print('  number of scales h in [%d,%d): max log2 constant %.1f  (%d cases)'%(lo,hi,max(v) if v else -1,len(v)))
