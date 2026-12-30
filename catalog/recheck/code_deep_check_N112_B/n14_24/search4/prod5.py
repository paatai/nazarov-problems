# Curated by Paata Ivanisvili
# production driver for the covariance position (floating-point search + immediate rigorous check of (P) and (S)); the state is saved after every cell, so that it can be stopped and resumed.
# usage: python3 prod5.py n theta dC dr tag tlimit [kw]      exit code 0: finished, 10: more to do
import sys,os,re,pickle,time,subprocess,hashlib; sys.path.insert(0,"/tmp/work112B/n14"); sys.path.insert(0,"/tmp/work112B/n14/v4")
from cell6 import *; from cert4 import *; from sdp12 import solve12; from sdp13 import solve13; import vs4
V='/tmp/work112B/n14/v4/'
def finex(xg,N=31): return np.unique(np.concatenate([np.linspace(xg[i],xg[i+1],N) for i in range(len(xg)-1)]))
def stopper(lo=4e-4,frac=.4):
    def f(i,hist):
        ep=-i.cost_primal; ed=-i.cost_dual; hist.append((i.iterations,ep,ed,i.res_primal,i.res_dual))
        if i.res_primal<1e-8 and ep>lo and ep>frac*ed: return True
        return bool(i.res_primal<1e-7 and i.res_dual<1e-7 and ed<2e-5)
    return f
def settings(n,cl,kw):
    kw=dict(kw); na=kw.pop('na',None)
    if na==4: kw['xf']=tuple(float(min(.93,q/np.sqrt(n))) for q in (2.3,2.9,3.4,3.9))
    a=dict(BASE,Yb=True,zc=True,mult=('eta','lam','gam','mu','beta','b4'),Emax=.03,dk=(5,),xf=tuple(float(min(.93,q/np.sqrt(n))) for q in (2.4,3.0,3.7)),stop=stopper(),lin_solver=None,mar=3e-3,mar2=1e-4,vb=300.,ls=list(range(2,42,2))+[46,54,64,80,100,130,180,300,600]); a.update(kw); return a
def attempt5(n,cl,th,kw,tries=3):
    B=cell4(n,*cl,th)
    if B is None: return 'empty',None,''
    a=settings(n,cl,kw); st_=a.pop('st',1.5); a['dlines']=[lines_for(n,*cl,k) for k in a['dk']]; xg_=ngrid(B.r,B.R,st=tuple(q*st_ for q in (.012,.009,.022,.035,.022,.012))); ex=[float(q) for q in .5*(xg_[1:]+xg_[:-1])]; log=''
    for it in range(tries):
        P=solve13(B,xg=xg_,extra_x=ex,bar=dict(lo=1.5e-4,frac=.4,inf=5e-5),**{k:v for k,v in a.items() if k not in ('lin_solver','stop','tol','maxit')}); log+=' [%.1es %dit %.1fs'%(P.eps,P.it,P.time)
        if not P.eps>5e-5 or P.status=='Infeasible': return 'infeasible',float(P.eps),log+']'
        D=from_prob4(P,cl); D['_short']=True; x=finex(P.xg); mg=margins4(D,x); sp=spectral4(D); log+=' fine %.0e neg %d%s%s]'%(mg.min(),(mg<=0).sum(),'' if mg.min()>0 else ' at rho '+','.join('%.3f'%(1/x[i]) for i in range(1,len(x)-1) if mg[i]<=0 and mg[i]<=mg[i-1] and mg[i]<=mg[i+1]),'' if sp[0]>0 else ' spectral %.0e l=%s'%sp)
        if mg.min()>0 and sp[0]>0:
            t=text4(D); o=subprocess.run([V+'vp4','60000'],input=t,capture_output=True,text=True).stdout
            if 'P_VERIFIED' in o:
                open(V+'tmp_%d.txt'%os.getpid(),'w').write(t); ok,why=vs4.check(vs4.read4(V+'tmp_%d.txt'%os.getpid())[0]); os.remove(V+'tmp_%d.txt'%os.getpid())
                if ok:      # the results of the two rigorous checks are kept together with the checksum of the checked text
                    D['eps']=float(P.eps); D['_sha']=hashlib.sha256(t.encode()).hexdigest(); D['_P']=re.search(r'(?m)^0 (.*)$',o)[1]; D['_S']='sl4 n=%d S_VERIFIED %s'%(n,why); return 'ok',D,log
                log+=' (S) fails: '+why; return 'spectral',float(P.eps),log
            log+=' vp4 fails'
        if not sp[0]>0 and isinstance(sp[1],int) and sp[1]>0: a['ls']=sorted(set(a['ls'])|{sp[1]-2,sp[1],sp[1]+2}-{0})
        loc=[i for i in range(1,len(x)-1) if mg[i]<=mg[i-1] and mg[i]<=mg[i+1] and mg[i]<.5*P.eps]; ex=ex+[float(x[i]) for i in sorted(loc,key=lambda i:mg[i])[:12]]
    return 'defects',float(P.eps),log
def rrange(n,th,C1,C2):
    Cs=list(np.linspace(C1,C2,40))+([th] if C1<th<C2 else []); return min(L0(C,n)*max(1.0,th/C) for C in Cs)*(1-1e-5),min(1.0,Sn(n)*L0(C2,n))*(1+1e-7)
def main(n,th,dC,dr,tag,tlimit,kw):
    fn=V+'state_%s.pkl'%tag; t0=time.time()
    if os.path.exists(fn): S=pickle.load(open(fn,'rb')); S['stack']+=[tuple(q) for q in S['fail']]; S['fail']=[]      # failed cells are tried again
    else: S=dict(n=n,theta=th,front=th/Sn(n)*(1-1e-9),end=brentq(lambda C:L0(C,n)-1,1.0,3.0)*(1+1e-9),stack=[],dC=dC,dr=dr,out=[],fail=[],ns=0,cpu=0.0,best=9.0)
    # states written before the kink C=theta was treated exactly: add the thin missing cell below the first cell of the column that contains theta
    low=[D['cell'] for D in S['out'] if D['cell'][0]<th<D['cell'][1]]
    if low:
        cl=min(low,key=lambda q:q[2]); lo=rrange(n,th,cl[0],cl[1])[0]
        if cl[2]>lo: S['stack'].append((cl[0],cl[1],float(lo),float(cl[2])*(1+1e-7))); print("n=%d: thin cell below r0=%.6f from %.6f"%(n,cl[2],lo),flush=True)
    def save(): pickle.dump(S,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); open(V+'cov_%s.txt'%tag,'w').write('# Curated by Paata Ivanisvili\n'+''.join(text4(D) for D in S['out']))
    while time.time()-t0<tlimit:
        if not S['stack']:
            if S['front']>=S['end']: save(); print("# n=%d finished: certificates %d, failures %d, attempts %d, cpu %.0fs"%(n,len(S['out']),len(S['fail']),S['ns'],S['cpu']),flush=True); return 0
            C1=S['front']; w=S['dC']; N=max(1,int(np.ceil((S['end']-C1)/w-.15))); C2=S['end'] if N==1 else C1+(S['end']-C1)/N; lo,hi=rrange(n,th,C1,C2); S['stack']=[(float(C1),float(C2),float(lo),float(hi))]; S['front']=float(C2); S['bad']=9.0
        C1,C2,lo,hi=S['stack'].pop()
        if lo>=hi: continue
        N=max(1,int(np.ceil((hi-lo)/S['dr']-.15))); r2=hi if N==1 else lo+(hi-lo)/N; cl=(C1,C2,lo,float(r2)); tc=time.process_time(); tw=time.time(); sv=S.setdefault('speed',{}); ls_='faer'; st,D,log=attempt5(n,cl,th,dict(dict(lin_solver=ls_),**kw)); w_=re.findall(r'(\d+)it (\d+\.?\d*)s',log); sv[ls_]=(sum(float(q[1]) for q in w_)/max(1,sum(int(q[0]) for q in w_)) if w_ else sv.get(ls_,9.0)); log=' '+ls_+log; S['ns']+=1; S['cpu']+=time.process_time()-tc
        print("n=%d C=[%.4f,%.4f] r0=[%.4f,%.4f] %s %s (%d attempts, cpu %.0fs, wall %.0fs)"%(n,*cl,st,log,S['ns'],S['cpu'],time.time()-tw),flush=True)
        if st in ('ok','empty'):
            if st=='ok': S['out'].append(D); e=D['eps']; S['dr']=float(np.clip((r2-lo)*(1.3 if e>6e-3 else (1.15 if e>1.2e-3 else 1.0)),.008,min(.14,.85*S.get('bad',9.0))))   # .85 x the height of the last failure
            S['stack'].append((C1,C2,float(r2),hi))
        elif r2-lo>(.012 if C2-C1<.08 else .02): S['stack'].append((C1,C2,lo,hi)); S['bad']=float(r2-lo); S['dr']=(r2-lo)*.6
        elif C2-C1>.01: m=.5*(C1+C2); S['dC']=max(.02,.7*S['dC']); S['stack']+=[(m,C2,max(lo,rrange(n,th,m,C2)[0]),rrange(n,th,m,C2)[1]),(C1,m,max(lo,rrange(n,th,C1,m)[0]),rrange(n,th,C1,m)[1])]
        else: S['fail'].append(cl); S['stack'].append((C1,C2,float(r2),hi))
        save()
    print("# n=%d time limit: certificates %d, C up to %.4f of %.4f, cpu %.0fs"%(n,len(S['out']),S['front'],S['end'],S['cpu']),flush=True); return 10
if __name__=="__main__":
    n=int(sys.argv[1]); sys.exit(main(n,float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],float(sys.argv[6]),eval(sys.argv[7]) if len(sys.argv)>7 else {}))
