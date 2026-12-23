# Curated by Paata Ivanisvili
# Control for Claim 4: fill the neighbourhood of a corner of a large equilateral triangle with copies of a given convex polygon (floating point, tolerance 1e-7).
# At every step the uncovered angle (< 180 degrees) that is smallest is taken; the piece that touches its first ray has a corner there and a side on this ray.
# Result for given angles and sides: the number of positions tried until every branch has died, or 'alive' if the depth limit is reached.
import math, sys, random
EPS=1e-7
def polygon(al,s):                                   # corners of Q, corner j between side j-1 and side j; al in degrees
    P=[(0.0,0.0)]; d=0.0
    for j in range(len(s)):
        x,y=P[-1]; P.append((x+s[j]*math.cos(d),y+s[j]*math.sin(d))); d+=math.pi-math.radians(al[(j+1)%len(s)])
    assert math.hypot(P[-1][0],P[-1][1])<1e-6,(al,s,P[-1]); return P[:-1]
def place(Q,j,mirror,v,phi):                         # corner j at v, the piece lies to the left of the ray phi from v, one side on this ray
    k=len(Q); R=[(x,-y) for x,y in Q][::-1] if mirror else Q; i=(k-1-j) if mirror else j
    a=R[i]; b=R[(i+1)%k]; t=phi-math.atan2(b[1]-a[1],b[0]-a[0]); c,s=math.cos(t),math.sin(t)
    return [(v[0]+c*(x-a[0])-s*(y-a[1]),v[1]+s*(x-a[0])+c*(y-a[1])) for x,y in R]
def overlap(P,R):                                    # interiors of convex polygons (counterclockwise) meet?
    for A,B in ((P,R),(R,P)):
        k=len(A)
        for i in range(k):
            (x0,y0),(x1,y1)=A[i],A[(i+1)%k]; nx,ny=y1-y0,x0-x1; l=math.hypot(nx,ny)
            if min((nx*(x-x0)+ny*(y-y0))/l for x,y in B)>-EPS: return False
    return True
def sector(P,v):                                     # directions covered by P at v: (start, length) or None
    k=len(P)
    for i in range(k):
        if math.hypot(P[i][0]-v[0],P[i][1]-v[1])<1e-6:
            a=math.atan2(P[(i+1)%k][1]-v[1],P[(i+1)%k][0]-v[0]); b=math.atan2(P[i-1][1]-v[1],P[i-1][0]-v[0]); return a%(2*math.pi),(b-a)%(2*math.pi)
    for i in range(k):
        (x0,y0),(x1,y1)=P[i],P[(i+1)%k]; l=math.hypot(x1-x0,y1-y0); c=((x1-x0)*(v[1]-y0)-(y1-y0)*(v[0]-x0))/l; t=((x1-x0)*(v[0]-x0)+(y1-y0)*(v[1]-y0))/l
        if abs(c)<1e-6 and 1e-6<t<l-1e-6: return math.atan2(y1-y0,x1-x0)%(2*math.pi),math.pi
    return None
def run(al,s,depth=60,limit=20000):
    Q=polygon(al,s); big=1000*max(s); D=[(0,0),(big,0),(big/2,big*math.sqrt(3)/2)]; count=[0]; deepest=[0]
    inside=lambda P: all(y>-EPS and math.sqrt(3)*x-y>-EPS for x,y in P)
    def gap(pieces):
        best=None; pts=[(0.0,0.0)]+[c for P in pieces for c in P]; seen=[]
        for v in pts:
            if any(math.hypot(v[0]-u[0],v[1]-u[1])<1e-6 for u in seen): continue
            seen.append(v); on1=abs(v[1])<1e-6; on2=abs(math.sqrt(3)*v[0]-v[1])<1e-6
            free=(0.0,math.pi/3) if on1 and on2 else (0.0,math.pi) if on1 else (4*math.pi/3,math.pi) if on2 else (0.0,2*math.pi)
            sec=[x for x in (sector(P,v) for P in pieces) if x]
            if free[1]<6: sec.append(((free[0]+free[1])%(2*math.pi),2*math.pi-free[1]))
            sec.sort(); m=len(sec)
            for i in range(m):
                e=sec[i][0]+sec[i][1]; g=(sec[(i+1)%m][0]-e)%(2*math.pi) if m>1 else 2*math.pi-sec[i][1]
                if g>2*math.pi-1e-6: g=0
                if 1e-6<g<math.pi-1e-6 and (best is None or g<best[0]-1e-9): best=(g,v,e%(2*math.pi))
        return best
    def dfs(pieces):
        deepest[0]=max(deepest[0],len(pieces))
        if len(pieces)>=depth or count[0]>limit: return True
        g=gap(pieces)
        if g is None: return True
        for j in range(len(Q)):
            if math.radians(al[j])>g[0]+1e-6: continue
            for mir in (0,1):
                P=place(Q,j,mir,g[1],g[2]); count[0]+=1
                if inside(P) and not any(overlap(P,R) for R in pieces) and dfs(pieces+[P]): return True
        return False
    alive=dfs([]); return ('alive' if alive else 'dead'),count[0],deepest[0]
def closed(al,free):                                 # sides from the free ones: free = values of s_3..s_k, s_1,s_2 from the closing equation
    k=len(al); th=[0.0]
    for j in range(1,k): th.append(th[-1]+math.pi-math.radians(al[j]))
    X=sum(f*math.cos(t) for f,t in zip(free,th[2:])); Y=sum(f*math.sin(t) for f,t in zip(free,th[2:])); s2=-Y/math.sin(th[1]); s1=-X-s2*math.cos(th[1]); return [s1,s2]+list(free)
if __name__=='__main__':
    print('controls: equilateral triangle',run([60,60,60],[1,1,1],depth=25),' kite',run([60,90,120,90],[math.sqrt(3),1,1,math.sqrt(3)],depth=25),
          ' trapezoid 1,1,1,2',run([60,60,120,120],[2,1,1,1],depth=25))
    random.seed(5); r3=math.sqrt(3)
    orders={'P2':[60,90,120,150,120],'P3':[60,90,150,120,120],'P4 abdec':[30,90,135,165,120],'P4 abedc':[30,90,165,135,120],'P4 abecd':[30,90,165,120,135],'P4 abdce':[30,90,135,120,165]}
    for name,al in orders.items():
        res={}; mx=0; md=0; tested=0; grid=[a/4 for a in range(1,17)]
        samples=[[random.choice(grid) for _ in range(3)] for _ in range(150)]+[[random.uniform(.05,2) for _ in range(3)] for _ in range(100)]
        if name=='P2': samples+=[[u,1.0,1.0] for u in grid if u<r3]
        for f in samples:
            s=closed(al,f)
            if min(s)<1e-3: continue
            r=run(al,s); tested+=1; res[r[0]]=res.get(r[0],0)+1; mx=max(mx,r[1]); md=max(md,r[2])
        print(name,al,'pentagons tested',tested,res,'positions tried at most',mx,'pieces placed at most',md,flush=True)
    res={}; mx=md=tested=0
    for y in [125,130,140,145,150,150,150,155,165,175]:
        for t in range(25):
            x=1.0; e=random.choice([.1,.25,.5,.75,.9]) if t%2 else random.uniform(.02,.98); f=e*math.sin(math.radians(180-(300-y)))/math.sin(math.radians(180-y)); f=e*math.sin(math.radians(180-y))/math.sin(math.radians(180-(300-y)))
            s4=math.sqrt(e*e+f*f+e*f); s3=x-e; s5=s3 if t%3 else random.choice([.25,.5,1,1.5,2,random.uniform(.05,2)]); s=[x,x+s5+f,s3,s4,s5]
            r=run([120,60,60,y,300-y],s); tested+=1; res[r[0]]=res.get(r[0],0)+1; mx=max(mx,r[1]); md=max(md,r[2])
    print('P1 (120,60,60,y,300-y), pentagons tested',tested,res,'positions tried at most',mx,'pieces placed at most',md)
