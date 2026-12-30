# Curated by Paata Ivanisvili
# Numerical test for Theorem U: combs H = J = 0, m = 1, tau = reflections of intervals I_k of the circle.
# Discrete version of the minimum problem (0.1): traces f on {u=0}, f(tau(v)) = f(v) at the inner nodes of the
# intervals, end points of the intervals are free nodes (they are points, so they impose nothing in WW).
import numpy as np
def comb_equal(n):  return [1.0/n]*n
def comb_geo(r,n):  a=[r**k for k in range(n)]; s=sum(a); return [x/s for x in a]
def comb_pow(p,n):  a=[(k+1.0)**(-p) for k in range(n)]; s=sum(a); return [x/s for x in a]
def comb_cantor(depth,ratio):
    segs=[(0.0,1.0)]; gaps=[]
    for d in range(depth):
        new=[]
        for a,b in segs:
            L=b-a; gaps.append((a+ratio*L,b-ratio*L)); new+= [(a,a+ratio*L),(b-ratio*L,b)]
        segs=new
    return gaps
def tau_table(N,intervals):
    # intervals: list of (start,end) in units of the circle; returns partner index or -1
    t=-np.ones(N,int)
    for a,b in intervals:
        i0=int(round(a*N)); i1=int(round(b*N))
        for i in range(i0+1,i1):
            t[i%N]=(i0+i1-i)%N
    return t
def solve(N,intervals):
    t=tau_table(N,intervals); idx=-np.ones(N,int); m=0
    for i in range(N):
        if idx[i]<0:
            idx[i]=m
            if t[i]>=0: idx[t[i]]=m
            m+=1
    k=np.fft.fftfreq(N,1.0/N); lam=np.abs(k)
    row=np.real(np.fft.ifft(lam))*2*np.pi/N*1.0
    # K_ij = (2 pi/N)*row-type circulant
    I=np.arange(N); K=np.real(np.fft.ifft(lam))[(I[:,None]-I[None,:])%N]*(2*np.pi/N)
    R=np.zeros((m,m)); 
    KB=np.zeros((N,m)); np.add.at(KB.T,idx,K.T)      # columns summed
    R=np.zeros((m,m)); np.add.at(R,idx,KB)
    v=2*np.pi*I/N; out=[]
    for c in (np.cos(v),np.sin(v)):
        rhs=np.zeros(m); np.add.at(rhs,idx,2*c*(2*np.pi/N))
        g=np.linalg.solve(R+np.ones((m,m))/m,rhs); f=g[idx]; w=f-c
        out.append((f,2*np.mean(w*np.exp(1j*v)),w))
    a1P=out[0][1]; a1Q=1j*out[1][1]
    # Dirichlet integral of P-Q: P-Q holomorphic in q, coefficients c_n ; D = pi sum n|c_n|^2
    def coeffs(w): 
        h=np.fft.fft(w)/N; return np.array([2*h[-n] for n in range(1,N//2)])
    cP=coeffs(out[0][2]); cQ=1j*coeffs(out[1][2]); n=np.arange(1,N//2)
    return a1P,a1Q,np.pi*np.sum(n*np.abs(cP-cQ)**2)/(2*np.pi), cP,cQ
def intervals_from_lengths(L):
    e=np.concatenate([[0],np.cumsum(L)]); return [(e[i],e[i+1]) for i in range(len(L))]
if __name__=='__main__':
    tests={'4 equal':lambda N:intervals_from_lengths(comb_equal(4)),
           'geometric 1/2':lambda N:intervals_from_lengths(comb_geo(0.5,40)),
           'power k^-1.5':lambda N:intervals_from_lengths(comb_pow(1.5,20000)),
           'power k^-2':lambda N:intervals_from_lengths(comb_pow(2,5000)),
           'Cantor 1/4':lambda N:comb_cantor(9,0.25),
           'Cantor 0.4':lambda N:comb_cantor(12,0.4)}
    for name,fn in tests.items():
        line=name.ljust(16)
        for N in (256,512,1024,2048,4096):
            a1P,a1Q,s2,_,_=solve(N,fn(N))
            line+=f'  N={N}: s={np.real(a1P-a1Q):.4f} (D/2pi={s2:.4f}, Im={np.imag(a1P-a1Q):.1e})'
        print(line,flush=True)
