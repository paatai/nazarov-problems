# Curated by Paata Ivanisvili
import numpy as np,sys
f=open(sys.argv[1],'rb'); N=np.fromfile(f,np.int32,1)[0]; W=N+1
M=np.fromfile(f,float,W*W).reshape(W,W); B=np.fromfile(f,float,W*W).reshape(W,W); h=1/N
u0,u1,v0,v1=map(float,sys.argv[2:6]); st=int(sys.argv[6]); tol=1e-3
def cls(i,j):
    huu=(B[i+1,j]+B[i-1,j]-2*B[i,j])/h**2; hvv=(B[i,j+1]+B[i,j-1]-2*B[i,j])/h**2
    u,v=i*h,j*h; c=''
    SV=.5*B[i,2*j]+u*v*(1-u) if 2*j<=N else -1; SH=.5*B[2*i,j]+u*v*(1-v) if 2*i<=N else -1
    cv=B[i,j]-SV<1e-9; ch=B[i,j]-SH<1e-9
    H=abs(huu)<tol; V=abs(hvv)<tol
    if H and V: return 'b' if not (cv or ch) else 'B'
    if H: return '-' if not (cv or ch) else '='
    if V: return '|' if not (cv or ch) else '!'
    if cv and ch: return 'X'
    if cv: return 'V'
    if ch: return 'H'
    return '.'
print("rows: v decreasing from %.3f to %.3f; columns: u from %.3f to %.3f; b bilinear, | affine in v, - affine in u, V/H vertical/horizontal jump contact"%(v1,v0,u0,u1))
for j in range(int(v1*N),int(v0*N)-1,-st):
    print("%.3f "%(j*h)+''.join(cls(i,j) for i in range(int(u0*N),int(u1*N)+1,st)))
