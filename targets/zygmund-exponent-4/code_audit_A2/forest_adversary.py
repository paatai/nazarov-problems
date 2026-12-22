# Curated by Paata Ivanisvili
# theorem_X.md, (D1) and (D2), with the constants of the proof (A=1, eps=1/200, holes of relative size up to 1e-5, batches of 10 scales, ratio 2).
# Adversary: below one component c the tree of attached holes is made as large as possible. In every cell of every finer scale that can contain an
# attached hole one is placed: at the largest allowed distance eps*d_B from an earlier component, next to it, or at random. Exact integers.
# Checked: every point of a descendant is within 1.2*eps*d_B^+ of c; the total length of the descendants is at most beta_B*d_B^+. Evidence only.
import random, sys, bisect
def run(rnd,batches,sizes,mode):
    n_sc=sum(batches); unit=10**6; d=[unit*200*2**(n_sc-1-i) for i in range(n_sc)]; dplus=d[0]     # scales below c; d_B^+ = d[0]
    c=(0,rnd.choice([0,1,d[0]//10**5]),0); comps=[c]; off=rnd.randrange(d[0]); tot=0; far=0; sig=[]; k=0; count=0
    for size,m in zip(sizes,batches):
        a=k; dB=d[a]; eps=dB//200; assert eps*200==dB; sig.append(0.0); new=[]
        starts=sorted(comps)
        for j in range(a,a+m):
            h=max(1,int(d[j]*size)); sig[-1]+=h/d[j]; cells={}
            for p in starts:                                  # cells of scale j that can contain a hole attached to p
                for q in range((p[0]-eps-h+off)//d[j],(p[1]+eps+h+off)//d[j]+1): cells.setdefault(q,[]).append(p)
            for q,ps in cells.items():
                lo=q*d[j]-off; hi=lo+d[j]-h; cand=[]
                for p in rnd.sample(ps,min(3,len(ps))):
                    cand+= [p[0]-eps-h,p[1]+eps] if mode==0 else ([p[0]-h//2-1,p[1]-h//2] if mode==1 else [p[0]-h-rnd.randint(0,eps),p[1]+rnd.randint(0,eps)])
                cand=[x for x in cand if lo<=x<=hi]
                if not cand: continue
                x=rnd.choice(cand); y=x+h
                if any(p[0]<=x and y<=p[1] for p in ps): continue          # contained in an earlier component: deleted
                if min(max(0,p[0]-y,x-p[1]) for p in ps)<=eps: new.append((x,y,j)); tot+=h; count+=1
        comps+=new; k+=m
        for x,y,_ in new: far=max(far,c[0]-x,y-c[1])
    beta=4.1*sum(s*4.0**-i for i,s in enumerate(sig))
    assert far*200<=1.2*dplus,'(D1)'
    assert tot<=beta*dplus,'(D2)'
    return count,far*200/dplus,tot/(beta*dplus)
rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); best=[0,0,0]; R=0
for rep in range(int(sys.argv[2]) if len(sys.argv)>2 else 6):
    for mode in (0,1,2):
        for batches,sizes in (((10,10),(1e-5,1e-5)),((10,10),(1e-7,1e-5)),((10,10,10),(1e-5,1e-5,1e-5)),((10,12,10),(1e-6,1e-6,1e-5))):
            if len(batches)==3 and rep: continue
            r=run(rnd,batches,sizes,mode); R+=1; best=[max(u,v) for u,v in zip(best,r)]
print('%d trees, largest number of descendants %d; largest distance %.3f*eps*d_B^+ (allowed 1.2); largest length/(beta_B d_B^+) %.3f (allowed 1)'%(R,*best))
