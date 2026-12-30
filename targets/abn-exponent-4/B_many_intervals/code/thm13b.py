# Curated by Paata Ivanisvili
# Theorem 13, Part 2: sigma_*(h)=1-2 max u_S, S=(-1/4,0) u (h,h+3/4), by complete elliptic integrals (mpmath, 30 digits, tanh-sinh), and the explicit lower bound D_low
import mpmath as mp
mp.mp.dps=30
def maxu(l1,l2,h):
    e=[-mp.mpf(l1),mp.mpf(0),mp.mpf(h),mp.mpf(h)+mp.mpf(l2)]
    # theta'(x)=(x-x1)(x-x2)/sqrt(prod(x-e)); int_{S_j} theta' dx=0 (j=1,2)
    def I(k,a,b,up=None):
        oth=[y for y in e if y!=a and y!=b]
        up=mp.pi if up is None else up
        f=lambda t:(lambda x: x**k/mp.sqrt(abs((x-oth[0])*(x-oth[1]))))((a+b)/2-(b-a)/2*mp.cos(t))
        return mp.quad(f,[0,up/8,up/2,7*up/8,up])
    A=mp.matrix(2,2);r=mp.matrix(2,1)
    for j,(a,b) in enumerate(((e[0],e[1]),(e[2],e[3]))):
        A[j,0]=I(1,a,b);A[j,1]=I(0,a,b);r[j]=-I(2,a,b)
    s=mp.lu_solve(A,r); p,q=s[0],s[1]; disc=mp.sqrt(p*p/4-q); xs=[-p/2-disc,-p/2+disc]; H=[]
    for j,(a,b) in enumerate(((e[0],e[1]),(e[2],e[3]))):
        x=xs[j]; up=mp.acos(((a+b)/2-x)/((b-a)/2)); H.append(abs(I(2,a,b,up)+p*I(1,a,b,up)+q*I(0,a,b,up)))
    return max(H)
def Dlow(v,sig,h):
    g=(sig-2*(1+h)*v)/(2*(1-sig)); H0=1/(2*(1+h)); G=H0+g
    if g<=v*v/G or g*(2*H0+g)<v*v: return mp.mpf(0)
    return 2*v*mp.sqrt(1-(1+2*g)**-2)*(1-mp.atan(v*mp.sqrt(g*(2*H0+g))/((G-v*v/G)*(g-v*v/G)))/mp.pi)
if __name__=="__main__":
    print('check h->: interval',maxu(.25,.75,mp.mpf(10)**-25))
    grid=[.0366,.0345,.032,.029,.025,.02,.0135,.0065,.002,.0002]
    sg=[1-2*maxu(.25,.75,h) for h in grid]
    for k in range(len(grid)-1):
        hi,lo=mp.mpf(grid[k]),grid[k+1]; s=sg[k+1]; s4=mp.floor(s*10**4)/10**4
        best=max((Dlow(mp.mpf(i)/1000,s4,hi),i) for i in range(20,80)); a=hi/(1+hi)
        print('h in [%.4f,%.4f]: sigma_*(%.4f)=%s >= %.4f, v=%.3f, D_low=%.5f >= a=%.5f  ratio %.3f'%(lo,hi,lo,mp.nstr(s,8),float(s4),best[1]/1000,float(best[0]),float(a),float(best[0]/a)))
    print('r1(.0366)=',float((1+2*.0366)/mp.pi*mp.log(mp.cot(mp.pi*.0366/(2*(1+2*.0366))))))
