# Curated by Paata Ivanisvili
# one process for several dimensions: balanced search, covariance search, final verification on the files in final/ (same checking functions and programs as final/verify.sh), README and STATUS.
# usage: python3 alldim.py tlimit n:theta:b0:dC:dr:kw ...        exit code 0: everything finished, 10: more to do
import sys,os,re,time,io,gzip,pickle,hashlib,runpy,subprocess,contextlib,traceback
T0=time.time(); V='/tmp/work112B/n14/v4/'; D='/tmp/work112B/n14/'; F=D+'final/'; sys.path[:0]=[V,D]
import prodb,prod5,vs3,vs4,cover4
sh=lambda c: subprocess.run(c,shell=True,check=True)
def out(fn,f):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): f()
    open(fn,'w').write(b.getvalue()); return b.getvalue().strip().split('\n')[-1]
def verify(n,th,b0,left):
    R=F+'results/res'; sh('mkdir -p %ssearch4; cd %s && cp -p fmt4.h vp4.cpp vl4.cpp vp4 vl4 vs4.py cover4.py check_direct4.py check_ineq4.py %s && cp prod5.py prodb.py alldim.py cert4.py bsolve.py pdip.py barrier.cpp pdip.cpp loop2.sh %ssearch4/ && cd %s && cp METHOD.md METHOD4.md final/ && cp sdp13.py sdp6p.py sdp6q.py cell4.py cell6.py region.py final/search4/'%(F,V,F,F,D))
    for k in ('cov','bal'): sh('cp %s%s_n%d.txt %scerts/%s_n%d.txt; rm -f %scerts/%s_n%d.txt.gz'%(V,k,n,F,k,n,F,k,n))
    sh('{ echo "# Curated by Paata Ivanisvili"; echo "# lower bound of b=c/max rho in the balanced position: sum d_i k_xi_i(y)-A0+B0 y>=0 on [0,1)"; cat %saxial_n%d.json; } > %scerts/axial_n%d.txt'%(D,n,F,n))
    # the programs that are run are compiled from the sources in final/ (binaries are copied together with identical sources, otherwise compiled)
    for q in ('vp3','vl3'):
        if open(D+q+'.cpp').read()==open(F+q+'.cpp').read() and os.path.getmtime(D+q)>=os.path.getmtime(D+q+'.cpp'): sh('cp -p %s%s.cpp %s%s %s'%(D,q,D,q,F))
    for q in ('vp3','vl3','vp4','vl4'):
        if not os.path.exists(F+q) or os.path.getmtime(F+q)<os.path.getmtime(F+q+'.cpp'): sh('cd %s && g++ -O2 -frounding-math -ffp-contract=off -o %s %s.cpp'%(F,q,q))
    # every certificate of the final files is checked on its own; a result is stored under the checksum of the text of the certificate (resumable; nothing is reused if the text changes)
    res=[]; sf=V+'verify_n%d.pkl'%n; St=pickle.load(open(sf,'rb')) if os.path.exists(sf) else {}
    if os.path.exists(V+'state_n%d.pkl'%n):      # (P) and (S) were already run on the identical text (same checksum, same programs) when the certificate was found
        for C in pickle.load(open(V+'state_n%d.pkl'%n,'rb'))['out']:
            if '_sha' in C: St.setdefault(('cov','P',C['_sha']),C['_P']); St.setdefault(('cov','S',C['_sha']),C['_S'])
    for k,v,mod,rd in (('cov',4,vs4,vs4.read4),('bal',3,vs3,vs3.read)):
        tx=open('%scerts/%s_n%d.txt'%(F,k,n)).read(); h=hashlib.sha256(tx.encode()).hexdigest(); body=tx[tx.index('\n')+1:]; assert tx.startswith('# Curated')
        bl=[b for b in re.split(r'(?m)^(?=%s %d(?: \d+){8}$)'%('4' if v==4 else '[0-3]',n),body) if b.strip()]; assert ''.join(bl)==body
        for b in bl: assert len(b.split('\n')[0].split())==10
        for q in 'PSL':
            lines=["# Curated by Paata Ivanisvili","# checked file: certs/%s_n%d.txt, sha256 %s; one line for every certificate, each checked by its own run of the program on exactly this text"%(k,n,h)]; good=0
            for a,b in enumerate(bl):
                key=(k,q,hashlib.sha256(b.encode()).hexdigest())
                if key not in St:
                    if left()<12: pickle.dump(St,open(sf,'wb')); print("# n=%d time limit during the final check, %d results stored"%(n,len(St)),flush=True); sys.exit(10)
                    if q=='S':
                        t='%stmp_v_%d.txt'%(V,n); open(t,'w').write(b); L=rd(t); os.remove(t); assert len(L)==1; C=L[0]; ok,why=mod.check(C); nm='sl4' if v==4 else ("near" if C["near"] else (("sl" if C["sl"] else "cov") if C['cov'] else "bal")); St[key]="%s n=%d %s %s"%(nm,C['n'],"S_VERIFIED" if ok else "S_FAILED",why)
                    else:
                        o=subprocess.run([F+{'P':'vp','L':'vl'}[q]+str(v)],input=b,capture_output=True,text=True).stdout; m=re.search(r'(?m)^0 (.*)$',o); St[key]=m[1] if m else 'FAILED '+o.strip().replace('\n',' ')[-200:]
                r=St[key]; good+=(q+'_VERIFIED' in r); lines.append('%d %s'%(a,r))
            lines.append("certificates: %d, %s verified: %d"%(len(bl),q,good)); open('%s_%s_n%d_%s.txt'%(R,k,n,q),'w').write('\n'.join(lines)+'\n'); res.append('%s %s %d/%d'%(k,q,good,len(bl)))
        pickle.dump(St,open(sf,'wb'))
    def cov():
        print("# Curated by Paata Ivanisvili"); print(time.strftime('%a %b %d %H:%M:%S UTC %Y',time.gmtime())); g=cover4.Geo(n); cover4._up.clear(); pc,pb='%s_cov_n%d'%(R,n),'%s_bal_n%d'%(R,n)
        r1=cover4.axial(n,'%scerts/axial_n%d.txt'%(F,n),b0); r2=cover4.check_bal4(n,th,b0,cover4.parse(pb+'_P.txt',pb+'_S.txt',pb+'_L.txt'),g); r3=cover4.check_cov4(n,th,cover4.parse4(pc+'_P.txt',pc+'_S.txt',pc+'_L.txt'),g); print("RESULT n=%d: %s"%(n,"PROVED (external input: see METHOD4.md, Section 0)" if (r1 and r2 and r3) else "INCOMPLETE"))
    res.append(out('%s_cover_n%d.txt'%(R,n),cov)); print("n=%d final check: "%n+' | '.join(res),flush=True); runpy.run_path(V+'mkreadme.py'); runpy.run_path(V+'mkstatus.py'); return 'PROVED' in res[-1]
if __name__=="__main__":
    lim=float(sys.argv[1]); left=lambda: lim-(time.time()-T0)
    for n,th,b0 in ((19,1.04,.68),(20,1.03,.678),(21,1.03,.6765)):      # finished dimensions: certificates unchanged, only the delivery as plain text
        if not os.path.exists('%scerts/cov_n%d.txt'%(F,n)): verify(n,th,b0,left)
    for spec in sys.argv[2:]:
        n,th,b0,dC,dr,kw=spec.split(':'); n=int(n); th,b0,dC,dr=map(float,(th,b0,dC,dr)); mark=V+'dim_%d.done'%n
        if os.path.exists(mark) or os.path.exists(V+'skip_%d'%n): continue
        if left()<30: print("# time limit",flush=True); sys.exit(10)
        try:
            os.chdir(D)
            if not os.path.exists(D+'axial_n%d.json'%n):
                import axcert; axcert.cert(n,D+'axial_n%d.json'%n)
            if not os.path.exists(V+'bal_n%d.done'%n):
                if prodb.main(n,th,b0,'bal_n%d'%n,left(),{})==10: sys.exit(10)
                if not pickle.load(open(V+'state_bal_n%d.pkl'%n,'rb'))['fail']: open(V+'bal_n%d.done'%n,'w').write('done\n')
            os.chdir(V)
            rc=prod5.main(n,th,dC,dr,'n%d'%n,left(),eval(kw))
            if rc==10 and pickle.load(open(V+'state_n%d.pkl'%n,'rb'))['cpu']>900: print("# n=%d resists (more than 900 s of CPU): left, next dimension"%n,flush=True); open(V+'skip_%d'%n,'w').write('cpu budget\n'); continue
            if rc==10: sys.exit(10)
            ok=verify(n,th,b0,left); open(mark if ok else V+'dim_%d.failed'%n,'w').write(time.strftime('%d %b %Y %H:%M UTC\n',time.gmtime()))
        except SystemExit: raise
        except Exception: traceback.print_exc(); print("# n=%d: error, continue with the next dimension"%n,flush=True)
    print("# all done",flush=True); sys.exit(0)
