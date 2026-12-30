/* Curated by Paata Ivanisvili : UNFINISHED (see solveH.c), not used in any proof: one sweep of the midpoint condition. Strip [m,m+1], u-cell c (light point), v-cell d (heavy point), a=(u+v)/2 */
static double mid(void){double ch=0;static double*PM=0,*EP;static int*K0;long w=2*n+1;double Pq0=pk(0)*Q;if(!PM){PM=malloc(8L*2*(K+1)*w);EP=malloc(8L*n*(K+1));K0=malloc(4*n);}
 #define PM_(r,k,x) PM[((r)*(K+1L)+(k))*w+(x)]
 for(int m=0;m<n;m++){
  for(int r=0;r<2;r++)for(int x=0;x<w;x++){double q=1e9;for(int k=0;k<=K;k++){double t=.5*(A(k,x/2,m+r)+A(k,(x+1)/2,m+r))+pk(k)*Q;if(t<q)q=t;PM_(r,k,x)=q;}}
  for(int c=0;c<n;c++){int k0=0;for(;k0<K;k0++)if(A(k0,c,m)<=-mu&&A(k0,c+1,m)<=-mu&&A(k0,c,m+1)<=-mu&&A(k0,c+1,m+1)<=-mu)break;K0[c]=k0;
   double last=0;for(int k=0;k<K;k++){double e=Q-.25*(A(k,c,m)+A(k,c+1,m)+A(k,c,m+1)+A(k,c+1,m+1)-A(k+1,c,m)-A(k+1,c+1,m)-A(k+1,c,m+1)-A(k+1,c+1,m+1))/(pk(k+1)-pk(k));if(e<last)e=last;if(e>Q-1)e=Q-1;EP[c*(K+1L)+k]=last=e;}EP[c*(K+1L)+K]=Q-1;}
  for(int d=0;d<n;d++){int i=K;double hi=1e9;for(int k=K;k>=0;k--){double t=fmax(fmax(A(k,d,m),A(k,d+1,m)),fmax(A(k,d,m+1),A(k,d+1,m+1)))+pk(k)*Q;if(t<hi-1e-12){hi=t;i=k;}}if(hi<=Pq0)continue;
   double lo=fmin(fmin(A(i,d,m),A(i,d+1,m)),fmin(A(i,d,m+1),A(i,d+1,m+1)))+pk(i)*Q;int k1=-1,k2=0,kp=K0[d];while(k1<K&&pk(k1+1)*Q<=lo)k1++;while(k2<K&&pk(k2)*Q<hi)k2++;
   for(int c=0;c<n;c++){if(c==d)continue;
    #define OKM(q,z) (PM_(0,(q)-1,2*(z))>=A(q,z,m)+pk(q)*Q+(m>0&&(z)>0?1e-11:0)&&PM_(1,(q)-1,2*(z))>=A(q,z,m+1)+pk(q)*Q+((z)>0?1e-11:0))
    if(kp==0||(OKM(kp,c)&&OKM(kp,c+1)))continue;
    if(OKM(K,c)&&OKM(K,c+1)&&OKM(K,d)&&OKM(K,d+1))continue;
    double*ep=EP+c*(K+1L);
    #define CHK(j,ev,ka,kb) {double e_=(ev),f2=.5*(1+e_/Q);for(int r=0;r<2;r++)for(int u=c;u<=c+1;u++)for(int t=d;t<=d+1;t++){int x=u+t;double R=.5*(A(j,u,m+r)+pk(j)*(Q-e_))+f2*(A(i,t,m+r)+pk(i)*Q)+mm;\
      if(m+r==0||x<2||PM_(r,kb,x)>=R)continue;for(int k=(ka);k<=(kb);k++){double dd=R+TA*((kb)-k)-.5*(A(k,x/2,m+r)+A(k,(x+1)/2,m+r))-pk(k)*Q;if(dd>0){if(dd>ch)ch=dd;dirty[k]=1;int y=x/2;A(k,y,m+r)+=dd;A(k,m+r,y)=A(k,y,m+r);if(x&1){y++;A(k,y,m+r)+=dd;A(k,m+r,y)=A(k,y,m+r);}}}}}
    if(k1>=0)CHK(k1,ep[k1],0,k1)
    for(int j=k1+1;j<k2;j++){double e0=j>0?ep[j-1]:0;CHK(j,e0,0,j)CHK(j,ep[j],0,j)CHK(j,0.,j,j)}
    if(k2>0)CHK(k2,ep[k2-1],0,k2)
   }}}
 return ch;}
