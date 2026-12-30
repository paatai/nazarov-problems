# Curated by Paata Ivanisvili
# F(t) for three ellipses; F'' = int dalpha <M v,v>, v=(W1,W2,W3,Y1,Y2,Y3); total alpha-derivatives with parameters (a,b,C ; lam ; c1 ; c) added.
import numpy as np, sys
gx,gw=np.polynomial.legendre.leggauss(60); th=(gx+1)*np.pi/4; tw=gw*np.pi/4
def weights(u):  # I_k, K_k, J  (u: 3 numbers); s = umin sin(th)
    m=u.min(); s=m*np.sin(th); ds=m*np.cos(th)*tw*2; e=np.sqrt(np.maximum(u[:,None]**2-s**2,1e-300)); E=e.prod(0)
    I=np.array([(e[(k+1)%3]*e[(k+2)%3])**2/E @ ds if False else np.sum((e[(k+1)%3]*e[(k+2)%3])**2/E*ds) for k in range(3)]); K=np.array([np.sum(s**2*e[k]**2/E*ds) for k in range(3)]); return I,K,np.sum(s**4/E*ds)
def mat(u,x,h,par,wts=None):
    a,b,C,lam,c1,c=par; I,K,J=weights(u) if wts is None else wts; M=np.zeros((6,6))
    def add(p,q,val): M[p,q]+=val/2; M[q,p]+=val/2
    for (i,j,k) in ((0,1,2),(1,2,0),(2,0,1)):
        W=lambda n:n; Y=lambda n:n+3; xi,xj=x[i]-x[k],x[j]-x[k]; D=x[i]-x[j]; f,fAi,fAj=I[k],K[j],K[i]
        # quantities of the form (alpha + beta A_i + gamma A_j) -> f*alpha + fAi*beta + fAj*gamma
        g=lambda al,be=0.,ga=0.: f*al+fAi*be+fAj*ga
        n=(xi+xj,xi,xj)
        add(W(i),W(i),g(h[j]**2)); add(Y(i),Y(i),g(h[j]**2)); add(W(j),W(j),g(h[i]**2)); add(Y(j),Y(j),g(h[i]**2))
        add(W(i),W(j),2*g(h[k]**2-xi*xj,-xi*xj,-xi*xj)); add(Y(i),Y(j),-6*f*h[i]*h[j]); add(W(i),Y(j),-2*h[j]*xi*g(2,1,0)); add(W(j),Y(i),-2*h[i]*xj*g(2,0,1))
        add(Y(i),Y(i),f*h[j]**2); add(Y(j),Y(j),f*h[i]**2); add(Y(i),Y(j),-2*f*h[i]*h[j])
        for (p,q,xp,xq) in ((i,j,xi,xj),(j,i,xj,xi)):   # U W_p Y_q, U=a h_q+b h_p+C sqrt(h_p h_q)
            r=np.sqrt(h[p]*h[q]); U=a*h[q]+b*h[p]+C*r; dU=-2*xp*(b*h[p]+C*r/2)-2*xq*(a*h[q]+C*r/2)
            add(W(p),Y(q),g(n[0]*U+dU,n[1]*U,n[2]*U)); add(Y(p),Y(q),2*f*U*h[p]); add(W(p),W(q),-2*f*U*h[q])
        z=lam*xi+(1-lam)*xj; z0=lam*(h[i]**2-h[k]**2-xi*xi)+(1-lam)*(h[j]**2-h[k]**2-xj*xj)
        add(W(i),W(j),2*g(z0+z*n[0],z*n[1],z*n[2])); add(Y(i),W(j),4*f*z*h[i]); add(W(i),Y(j),4*f*z*h[j])
        q0=g(h[i]**2-h[j]**2-xi*xi+xj*xj+D*n[0],D*n[1],D*n[2])
        add(W(i),W(i),c1*q0); add(W(j),W(j),-c1*q0); add(W(i),Y(i),4*c1*f*D*h[i]); add(W(j),Y(j),-4*c1*f*D*h[j])
        add(Y(i),Y(i),c*q0); add(Y(j),Y(j),-c*q0); add(W(i),Y(i),-4*c*f*D*h[i]); add(W(j),Y(j),4*c*f*D*h[j])
        # index term for k: chi_k=x_i-x_j
        add(W(k),W(k),K[k]*D*D); add(Y(k),Y(k),2*K[k]*D*D); add(Y(k),W(i),-2*K[k]*D*h[k]); add(Y(k),W(j),2*K[k]*D*h[k]); add(W(i),W(i),K[k]*h[k]**2); add(W(j),W(j),K[k]*h[k]**2); add(W(i),W(j),-2*K[k]*h[k]**2)
    l=np.array([x[1]-x[2],x[2]-x[0],x[0]-x[1],0,0,0]); return M+J*np.outer(l,l)
def curves(g,al): # g: list of 2x2
    w=np.stack([np.cos(al),np.sin(al)]); wp=np.stack([-np.sin(al),np.cos(al)]); u=[];x=[];h=[];n=[]
    for G in g:
        p=G.T @ w; pp=G.T @ wp; uu=np.sqrt((p**2).sum(0)); u.append(uu); x.append((p*pp).sum(0)/uu**2); h.append(abs(np.linalg.det(G))/uu**2); n.append(p/uu)
    return np.array(u),np.array(x),np.array(h),n
def F(g,na=240):
    al=2*np.pi*np.arange(na)/na; u,x,h,_=curves(g,al); tot=0
    for q in range(na):
        I,K,J=weights(u[:,q]); tot+=I[2]*(1-x[0,q]*x[1,q])+I[0]*(1-x[1,q]*x[2,q])+I[1]*(1-x[0,q]*x[2,q])
    return tot*2*np.pi/na
if __name__=="__main__":
    rng=np.random.default_rng(3); Z=np.diag([1.,-1]); par0=(1,0,0,.5,.5,.75)
    for case in range(3):
        g=[np.eye(2)+.35*rng.normal(size=(2,2)) for _ in range(3)]; d=rng.normal(size=3); ex=lambda t:[G @ np.diag([np.exp(t*dd),np.exp(-t*dd)]) for G,dd in zip(g,d)]
        ep=.02; F2=(F(ex(ep))+F(ex(-ep))-2*F(g))/ep**2; na=240; al=2*np.pi*np.arange(na)/na; u,x,h,n=curves(g,al); out=[]
        for par in (par0,(1.5,-.5,0,.5,.5,.5),(0,0,0,.3,0,0)):
            tot=0; 
            for q in range(na):
                v=np.concatenate([[d[i]*(n[i][0,q]**2-n[i][1,q]**2) for i in range(3)],[-2*d[i]*n[i][0,q]*n[i][1,q]*np.sign(np.linalg.det(g[i])) for i in range(3)]]); tot+=v @ mat(u[:,q],x[:,q],h[:,q],par) @ v
            out.append(tot*2*np.pi/na)
        print('F\'\' finite diff',F2,' from matrices',out,'ratio',np.array(out)/F2)
