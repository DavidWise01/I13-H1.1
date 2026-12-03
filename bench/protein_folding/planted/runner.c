/* runner.c — HP folding on the 8x8x8 torus by simulated annealing (corner/end moves + pivots).
   usage: runner SEQ steps T0 T1 seed  -> prints best contacts and the best fold as JSON
   The runner proposes. It never decides; the referee (I-13) judges every fold it brings back. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define L 8
#define MAXN 1100
static int n; static char H[MAXN];
static int X[MAXN],Y[MAXN],Z[MAXN];            /* unwrapped coordinates */
static int occ[L*L*L];                          /* bead index + 1, or 0 */
static unsigned long long rs;
static inline unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }
static inline double urand(void){ return (rnd()&0xffffff)/16777216.0; }
static inline int md(int a){ a%=L; return a<0?a+L:a; }
static inline int cell(int x,int y,int z){ return (md(x)*L+md(y))*L+md(z); }
static const int D[6][3]={{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}};
static int contacts_of(int i,int x,int y,int z){      /* H-H non-bonded contacts of bead i if it sat at (x,y,z) */
  if(!H[i]) return 0; int c=0;
  for(int d=0;d<6;d++){ int o=occ[cell(x+D[d][0],y+D[d][1],z+D[d][2])]; if(!o) continue; int j=o-1;
    if(j==i||j==i-1||j==i+1) continue; if(H[j]) c++; }
  return c;
}
static int total(void){ int c=0; for(int i=0;i<n;i++) c+=contacts_of(i,X[i],Y[i],Z[i]); return c/2; }
static int bestX[MAXN],bestY[MAXN],bestZ[MAXN];
/* 48 cube symmetries as signed permutations */
static int SYM[48][3][3]; static int nsym=0;
static void build_syms(void){
  int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int p=0;p<6;p++) for(int s=0;s<8;s++){ memset(SYM[nsym],0,sizeof SYM[nsym]);
    for(int r=0;r<3;r++) SYM[nsym][r][P[p][r]]=((s>>r)&1)?-1:1; nsym++; }
}
static int tx[MAXN],ty[MAXN],tz[MAXN];
int main(int argc,char**argv){
  if(argc<6){ fprintf(stderr,"usage\n"); return 1; }
  const char*S=argv[1]; n=strlen(S); long steps=atol(argv[2]); double T0=atof(argv[3]),T1=atof(argv[4]); rs=strtoull(argv[5],0,10)*2654435761ULL+1;
  for(int i=0;i<n;i++) H[i]=(S[i]=='H');
  build_syms();
  /* start: boustrophedon through layers (valid for n <= 512) */
  for(int i=0;i<n;i++){ int z=i/64, w=i%64, row=w/8, col=w%8; if(z%2) row=7-row; if((row+z)%2) col=7-col; X[i]=col; Y[i]=row; Z[i]=z; }
  memset(occ,0,sizeof occ); for(int i=0;i<n;i++) occ[cell(X[i],Y[i],Z[i])]=i+1;
  int E=total(), best=E; memcpy(bestX,X,sizeof(int)*n); memcpy(bestY,Y,sizeof(int)*n); memcpy(bestZ,Z,sizeof(int)*n);
  for(long it=0; it<steps; it++){
    double T=T0*pow(T1/T0,(double)it/steps);
    unsigned mv=rnd()%20;
    if(mv<12){ /* pull move (Lesh et al.), either direction */
      int dir=(rnd()&1)?1:-1; int i=rnd()%n; int nx=i+dir;           /* i is pulled toward a cell next to its neighbour nx */
      if(nx<0||nx>=n) continue;
      int d=rnd()%6; int Lx=X[nx]+D[d][0],Ly=Y[nx]+D[d][1],Lz=Z[nx]+D[d][2];
      if(occ[cell(Lx,Ly,Lz)]) continue;
      int dd=abs(Lx-X[i])+abs(Ly-Y[i])+abs(Lz-Z[i]); if(dd!=2 && !(i==0||i==n-1)) continue;  /* L diagonal to i */
      /* C: adjacent to L and to i (for an end bead, i just moves to L) */
      int Cx=Lx+(X[i]-X[nx]),Cy=Ly+(Y[i]-Y[nx]),Cz=Lz+(Z[i]-Z[nx]);
      int pv=i-dir; /* the bead behind i */
      int nm=0; static int mi[MAXN],ox[MAXN],oy[MAXN],oz[MAXN];
      /* save and clear */
      int simple = (pv<0||pv>=n) || (X[pv]==Cx&&Y[pv]==Cy&&Z[pv]==Cz);
      if(!simple && occ[cell(Cx,Cy,Cz)]) continue;
      if((pv<0||pv>=n) && dd>2) continue;
      int Eold=E;
      /* move i to L */
      mi[nm]=i; ox[nm]=X[i];oy[nm]=Y[i];oz[nm]=Z[i]; nm++;
      occ[cell(X[i],Y[i],Z[i])]=0; X[i]=Lx;Y[i]=Ly;Z[i]=Lz; occ[cell(Lx,Ly,Lz)]=i+1;
      if(!simple){
        mi[nm]=pv; ox[nm]=X[pv];oy[nm]=Y[pv];oz[nm]=Z[pv]; nm++;
        occ[cell(X[pv],Y[pv],Z[pv])]=0; X[pv]=Cx;Y[pv]=Cy;Z[pv]=Cz; occ[cell(Cx,Cy,Cz)]=pv+1;
        int j=pv-dir;
        while(j>=0&&j<n){
          int k=j+dir; if(abs(X[j]-X[k])+abs(Y[j]-Y[k])+abs(Z[j]-Z[k])==1) break;
          /* j takes the old place of j+2*dir */
          int src=-1; for(int q=0;q<nm;q++) if(mi[q]==j+2*dir){src=q;break;}
          mi[nm]=j; ox[nm]=X[j];oy[nm]=Y[j];oz[nm]=Z[j]; nm++;
          occ[cell(X[j],Y[j],Z[j])]=0; X[j]=ox[src];Y[j]=oy[src];Z[j]=oz[src]; occ[cell(X[j],Y[j],Z[j])]=j+1;
          j-=dir;
        }
      }
      int nE=total(); int dE=nE-Eold;
      if(dE>=0 || urand()<exp(dE/T)){ E=nE; }
      else { for(int q=0;q<nm;q++){ int b=mi[q]; occ[cell(X[b],Y[b],Z[b])]=0; }
             for(int q=nm-1;q>=0;q--){ int b=mi[q]; X[b]=ox[q];Y[b]=oy[q];Z[b]=oz[q]; }
             for(int q=0;q<nm;q++){ int b=mi[q]; occ[cell(X[b],Y[b],Z[b])]=b+1; } }
    } else if(mv<18){ /* local move: end or corner */
      int i=rnd()%n; int cx[6],cy[6],cz[6],nc=0;
      if(i==0||i==n-1){ int a=(i==0)?1:n-2; for(int d=0;d<6;d++){ int x=X[a]+D[d][0],y=Y[a]+D[d][1],z=Z[a]+D[d][2]; if(!occ[cell(x,y,z)]){cx[nc]=x;cy[nc]=y;cz[nc]=z;nc++;} } }
      else { for(int d=0;d<6;d++){ int x=X[i-1]+D[d][0],y=Y[i-1]+D[d][1],z=Z[i-1]+D[d][2];
          if(abs(x-X[i+1])+abs(y-Y[i+1])+abs(z-Z[i+1])==1 && !(x==X[i]&&y==Y[i]&&z==Z[i]) && !occ[cell(x,y,z)]){cx[nc]=x;cy[nc]=y;cz[nc]=z;nc++;} } }
      if(!nc) continue; int k=rnd()%nc;
      int before=contacts_of(i,X[i],Y[i],Z[i]); occ[cell(X[i],Y[i],Z[i])]=0;
      int after=contacts_of(i,cx[k],cy[k],cz[k]); int dE=after-before;
      if(dE>=0 || urand()<exp(dE/T)){ X[i]=cx[k];Y[i]=cy[k];Z[i]=cz[k]; E+=dE; }
      occ[cell(X[i],Y[i],Z[i])]=i+1;
    } else { /* pivot the shorter side about bead k */
      int k=1+rnd()%(n-2); int g=1+rnd()%(nsym-1); int lo,hi; if(k<n/2){lo=0;hi=k-1;} else {lo=k+1;hi=n-1;}
      int ok=1;
      for(int i=lo;i<=hi;i++) occ[cell(X[i],Y[i],Z[i])]=0;
      for(int i=lo;i<=hi;i++){ int v[3]={X[i]-X[k],Y[i]-Y[k],Z[i]-Z[k]}, w[3];
        for(int r=0;r<3;r++) w[r]=SYM[g][r][0]*v[0]+SYM[g][r][1]*v[1]+SYM[g][r][2]*v[2];
        tx[i]=X[k]+w[0]; ty[i]=Y[k]+w[1]; tz[i]=Z[k]+w[2];
        int c=cell(tx[i],ty[i],tz[i]); if(occ[c]){ ok=0; for(int j=lo;j<i;j++) occ[cell(tx[j],ty[j],tz[j])]=0; break; } occ[c]=i+1; }
      if(!ok){ for(int i=lo;i<=hi;i++) occ[cell(X[i],Y[i],Z[i])]=i+1; continue; }
      for(int i=lo;i<=hi;i++){ int a=X[i],b=Y[i],c=Z[i]; X[i]=tx[i];Y[i]=ty[i];Z[i]=tz[i]; tx[i]=a;ty[i]=b;tz[i]=c; }  /* tentatively apply */
      int nE=total(); int dE=nE-E;
      if(dE>=0 || urand()<exp(dE/T)){ E=nE; }
      else { for(int i=lo;i<=hi;i++) occ[cell(X[i],Y[i],Z[i])]=0;
             for(int i=lo;i<=hi;i++){ X[i]=tx[i];Y[i]=ty[i];Z[i]=tz[i]; occ[cell(X[i],Y[i],Z[i])]=i+1; } }
    }
    if(E>best){ best=E; memcpy(bestX,X,sizeof(int)*n); memcpy(bestY,Y,sizeof(int)*n); memcpy(bestZ,Z,sizeof(int)*n); }
  }
  printf("{\"contacts\":%d,\"C\":[",best);
  for(int i=0;i<n;i++) printf("%s[%d,%d,%d]",i?",":"",md(bestX[i]),md(bestY[i]),md(bestZ[i]));
  printf("]}\n"); return 0;
}
