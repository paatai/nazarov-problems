# Pattern for Statement G: box B of side K0; the rings 0..5 (frame) are open, D_B = {6..K0-7}^2 is closed except the sites of one path r
# from e1=(6,m) to e2=(6,m+1) that runs through 3x3 rooms. A room has exactly two open neighbours, at two opposite corner sites
# (all open sites of B are taken into account, also the frame).
import sys
K0=int(sys.argv[1]); m=K0//2; lo,hi=6,K0-7; e1,e2=(6,m),(6,m+1)
yl,yh=lo+1,hi-1                                             # rooms stay at distance >= 2 from the frame
def room(x,y,d,up):                                          # lower left corner (x,y); d=+1: left to right; up: enters at the bottom, leaves at the top
    c=[(i,j) for j in range(3) for i in (range(3) if j%2==0 else range(2,-1,-1))]
    if not up: c=[(i,2-j) for i,j in c]
    if d<0: c=[(2-i,j) for i,j in c]
    return [(x+i,y+j) for i,j in c]
nrow=(yh-yl+2)//4; nrow-=nrow%2; x0=10; ncol=(hi-1-x0-2+2)//4; ncol-=ncol%2   # even: a row leaves at its entering height; the last row ends at the left
r=[(6,y) for y in range(m,yl-1,-1)]+[(7,yl),(8,yl),(9,yl)]; rooms=[]
for k in range(nrow):
    y=yl+4*k; d=1 if k%2==0 else -1; cols=range(ncol) if d==1 else range(ncol-1,-1,-1)
    for t,c in enumerate(cols):
        R=room(x0+4*c,y,d,t%2==0); rooms.append(R); r+=R
        if t<ncol-1: a=R[-1]; r.append((a[0]+d,a[1]))
    if k<nrow-1:
        a=r[-1]; r+=[(a[0]+d,a[1])]+[(a[0]+2*d,yy) for yy in range(a[1],y+5)]+[(a[0]+d,y+4)]
a=r[-1]; r+=[(9,a[1]),(8,a[1]),(7,a[1])]+[(6,yy) for yy in range(a[1],m,-1)]
S=set(r); assert len(S)==len(r),'not self-avoiding'
assert all(abs(p[0]-q[0])+abs(p[1]-q[1])==1 for p,q in zip(r,r[1:])),'not a path'
assert r[0]==e1 and r[-1]==e2 and all(lo<=x<=hi and lo<=y<=hi for x,y in r),'not in D_B'
inB=lambda p:0<=p[0]<K0 and 0<=p[1]<K0
inD=lambda p:lo<=p[0]<=hi and lo<=p[1]<=hi
is_open=lambda p:(not inD(p)) or p in S
for R in rooms:
    Rs=set(R); doors=[(p,q) for p in R for q in ((p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)) if q not in Rs and is_open(q)]
    assert len(doors)==2 and {doors[0][0],doors[1][0]}=={R[0],R[-1]},doors
    assert abs(R[0][0]-R[-1][0])==2 and abs(R[0][1]-R[-1][1])==2
frame=K0*K0-(K0-12)**2
print('K0',K0,'rooms',len(rooms),'frame sites',frame,'rooms > frame:',len(rooms)>frame,'open sites in D_B',len(r))
