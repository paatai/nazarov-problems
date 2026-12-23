// Curated by Paata Ivanisvili
// N197: the algorithm itself on a random d-regular multigraph (pairing model), with the reversal; the program checks independence.
// The schedule is the rule of the text, applied to the actual counts. Compile: g++ -O2 -o simulation simulation.cpp
// Usage: ./simulation d n D seed C [trace]   (with "trace": one line for the state before every round)
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> vi;
static const int K=9;
struct Node{ int p[K]; signed char deg; signed char st; }; // st: 0 live, 1 retired
struct Ev{ int type; int c; int u,v; int m; int M; vi pu,pv,ex; vector<int> cp, nb; };
int main(int argc,char**argv){
  int d=atoi(argv[1]); int n=atoi(argv[2]); unsigned long long seed=atoll(argv[4]);
  mt19937_64 rng(seed); uniform_real_distribution<double> U01(0,1);
  if((long long)n*d%2) n++;
  int N=n*d; vi mate(N),perm(N); iota(perm.begin(),perm.end(),0); shuffle(perm.begin(),perm.end(),rng);
  for(int i=0;i<N;i+=2){mate[perm[i]]=perm[i+1];mate[perm[i+1]]=perm[i];} vi().swap(perm);
  vector<Node> nd(n); nd.reserve(n*3/2+10); vi owner(N);
  vector<vi> lst(K+1);
  for(int i=0;i<n;i++){nd[i].deg=d;nd[i].st=0;for(int j=0;j<d;j++){nd[i].p[j]=i*d+j;owner[i*d+j]=i;}lst[d].push_back(i);}
  vector<char> closed(N,0),sel(n,0),pm(N,0); vi hit(n,0),tag(n,-1),usedtag(n,-1);
  auto grow=[&](){sel.push_back(0);hit.push_back(0);tag.push_back(-1);usedtag.push_back(-1);};
  vi dum,ndum; vector<Ev> H; long long base=0,bonus=0; long long iso=0;
  double D=atof(argv[3]), CC=atof(argv[5]); int k,star; double q; int rd=0; bool dbg=argc>6;
  for(;;){
    // adaptive schedule: the rule of the text, applied to the actual counts
    static vector<long long> cn(K+1); for(int i=1;i<=K;i++){ vi keep; keep.reserve(lst[i].size()); for(int id:lst[i]) if(nd[id].st==0&&nd[id].deg==i) keep.push_back(id); lst[i].swap(keep); cn[i]=lst[i].size(); }
    long long T=0; for(int i=1;i<=K;i++) T+=i*cn[i]; double S=(double)(T+(long long)dum.size())/n; if(!(CC*sqrt(S*d)>1)){ if(dbg){ printf("E 0 0 0 %.17g %lld",S,base); for(int i=1;i<=9;i++) printf(" %lld",cn[i]); printf("\n"); } break; }
    double M=sqrt(S/d)/D; vector<double> x(K+1); for(int i=1;i<=K;i++) x[i]=(double)cn[i]/n;
    if(false){}
    star=1; if(20*x[1]>M) k=1; else if(10*x[2]>M) k=2; else { int j=0; for(int i=1;i<=K;i++) if(10*x[i]>M) j=i; if(j==0) break; k=j; star=0; if(d>=4&&j<=d){ if(10*x[3]>M){k=3;star=1;} else if(d>=5&&10*x[4]>M){k=4;star=1;} } }
    q=min(1.0,(star?1:3)*M/x[k]); if(dbg){ printf("R %d %d %.17g %.17g %lld",k,star,q,S,base); for(int i=1;i<=9;i++) printf(" %lld",cn[i]); printf("\n"); }
    vi cen; vi&Lk=lst[k]; // compact and sample
    double lq=log1p(-q); long long pos=-1;
    if(q>=1){cen=Lk;} else for(;;){double u=1-U01(rng); double g=floor(log(u)/lq); if(g>1e15)break; pos+=1+(long long)g; if(pos>=(long long)Lk.size())break; cen.push_back(Lk[pos]);}
    for(int c:cen) tag[c]=rd;
    vi touched; auto act=[&](int s){ if(closed[s]) return; int p=mate[s]; closed[s]=1; closed[p]=1; int v=owner[p]; if(nd[v].st==0&&tag[v]!=rd){ if(hit[v]==0) touched.push_back(v); hit[v]++; } };
    // stubs of centres and dummy stubs: every active stub exposes its partner once
    for(int c:cen) for(int j=0;j<k;j++) act(nd[c].p[j]);
    for(int s:dum) act(s);
    ndum.clear();
    if(star){
      for(int c:cen){
        nd[c].st=1; int lv[K]; bool ok=true;
        for(int j=0;j<k&&ok;j++){int p=mate[nd[c].p[j]]; int v=owner[p]; if(nd[v].st!=0||tag[v]==rd||hit[v]!=1) ok=false; lv[j]=v;}
        if(!ok) continue;
        sort(lv,lv+k,[&](int a,int b){return nd[a].deg<nd[b].deg;});
        if(k>=3){ for(int j=0;j<k;j++) if(nd[lv[j]].deg<3||nd[lv[j]].deg>7) ok=false; if(k==3&&nd[lv[2]].deg<4) ok=false; if(k==4&&nd[lv[2]].deg+nd[lv[3]].deg<8) ok=false; if(!ok) continue; }
        for(int j=0;j<k;j++) usedtag[lv[j]]=rd;
        base++; Ev e; e.c=c; e.type=0; e.M=-1; e.m=0; e.u=lv[0]; e.v=k>=2?lv[1]:-1;
        for(int j=0;j<k;j++){ int v=lv[j]; vi ext; for(int r=0;r<nd[v].deg;r++) if(!closed[nd[v].p[r]]) ext.push_back(nd[v].p[r]); else if(j<2&&k==2) e.cp.push_back(nd[v].p[r]);
          if(k==1||j>=2){ for(int s:ext) ndum.push_back(s); if(j>=2) e.ex.push_back(v);} else if(j==0) e.pu=ext; else e.pv=ext; }
        if(k==1){ e.type=1; }
        else { int m=e.pu.size()+e.pv.size(); e.m=m; e.type=k==2?2:3;
          if(m==0){ base++; e.type=4; }
          else if(m>K){ e.type=5; for(int s:e.pu)ndum.push_back(s); for(int s:e.pv)ndum.push_back(s); }
          else { Node M; M.deg=m; M.st=0; int r=0; for(int s:e.pu)M.p[r++]=s; for(int s:e.pv)M.p[r++]=s; int id=nd.size(); nd.push_back(M); grow(); for(int j=0;j<m;j++) owner[M.p[j]]=id; e.M=id; lst[m].push_back(id); } }
        H.push_back(move(e));
      }
    } else {
      for(int c:cen){ Ev e; e.type=6; e.c=c; e.m=k; for(int j=0;j<k;j++){ int s=nd[c].p[j]; int v=owner[mate[s]]; int w=(nd[v].st==0&&tag[v]!=rd)?v:-1; e.cp.push_back(s); e.nb.push_back(w);} H.push_back(move(e)); }
      for(int c:cen) nd[c].st=1;
    }
    for(int v:touched){ if(usedtag[v]==rd){ nd[v].st=1; hit[v]=0; continue; }
      int r=0; for(int j=0;j<nd[v].deg;j++) if(!closed[nd[v].p[j]]) nd[v].p[r++]=nd[v].p[j]; nd[v].deg=r; hit[v]=0;
      if(r==0){ nd[v].st=1; sel[v]=1; base++; iso++; } else lst[r].push_back(v); }
    dum.swap(ndum); rd++;
  }
  // offers: neighbour must be a retained passive node with state "excluded" after the round. An isolate has sel=1 already.
  for(long long t=(long long)H.size()-1;t>=0;t--){ Ev&e=H[t];
    if(e.type==6){ int j=0; vi of; for(size_t r=0;r<e.cp.size();r++) if(e.nb[r]>=0&&!sel[e.nb[r]]) of.push_back(e.cp[r]);
      if((int)of.size()==e.m){ sel[e.c]=1; bonus++; } else for(int s:of) pm[s]=1; (void)j; }
    else if(e.type==1||e.type==5) sel[e.c]=1;
    else if(e.type==4){ sel[e.u]=sel[e.v]=1; }
    else { if(sel[e.M]){ sel[e.u]=sel[e.v]=1; }
      else if(e.type==3){ sel[e.c]=1; for(int s:e.pu)pm[s]=0; for(int s:e.pv)pm[s]=0; }
      else { bool fu=true,fv=true; for(int s:e.pu) fu&=pm[s]; for(int s:e.pv) fv&=pm[s];
        // e.cp: the two leaf stubs towards the centre
        int su=-1,sv=-1; for(int s:e.cp){ if(owner[s]==e.u) su=s; else sv=s; }
        if(fu){ sel[e.u]=1; if(sv>=0) pm[sv]=1; } else if(fv){ sel[e.v]=1; if(su>=0) pm[su]=1; } else sel[e.c]=1; } } }
  long long cnt=0,bad=0; for(int i=0;i<n;i++) cnt+=sel[i];
  for(int s=0;s<N;s++) if(s<mate[s]&&sel[s/d]&&sel[mate[s]/d]) bad++;
  printf("d %d n %d seed %llu rounds %d base %.7f bonus %.7f total %.7f selected %.7f conflicts %lld nodes %zu\n",d,n,seed,rd,(double)base/n,(double)bonus/n,(double)(base+bonus)/n,(double)cnt/n,bad,nd.size());
}
