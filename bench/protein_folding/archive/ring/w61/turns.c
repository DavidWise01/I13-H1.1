// FOUR TURNS AROUND ONE SINGLET (w61, 2026-12-10). At bead p the chain from p on is turned by U,B,I,S (identity = the singlet).
// Depth 1: every bead x 4.  Depth 2: every pair of beads x 4 x 4.  Segment: beads i<j on one lattice line, interior turned
// by the 3 isometries that fix that line (180 about it + the 2 mirrors containing it). Ring 32x4x4, wrap-aware.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 300
static const int L[3]={32,4,4};
static int H[N], P0[N][3], B0[N][3], occ[512];
static const int T[4][3]={{1,-1,-1},{-1,1,1},{-1,-1,-1},{1,1,-1}}; // U B I S (diagonal sign flips)
static const char *TN="UBIS";
static int idx(int*p){return (p[0]*4+p[1])*4+p[2];}
static int wrap(int v,int l){v%=l;return v<0?v+l:v;}
static int score(int P[N][3]){ // -1 if illegal
  memset(occ,-1,sizeof occ);
  for(int i=0;i<N;i++){int k=idx(P[i]);if(occ[k]>=0)return -1;occ[k]=i;}
  int c=0;
  for(int i=0;i<N;i++){if(!H[i])continue;
    for(int a=0;a<3;a++)for(int s=-1;s<=1;s+=2){int q[3]={P[i][0],P[i][1],P[i][2]};q[a]=wrap(q[a]+s,L[a]);
      int j=occ[idx(q)];if(j>i&&H[j]&&j!=i+1)c++;}}
  return c;}
static void build(int Bd[N][3],int P[N][3]){for(int a=0;a<3;a++)P[0][a]=P0[0][a];
  for(int i=1;i<N;i++)for(int a=0;a<3;a++)P[i][a]=wrap(P[i-1][a]+Bd[i-1][a],L[a]);}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r");char hs[N+2];fscanf(f,"%s",hs);for(int i=0;i<N;i++){H[i]=hs[i]=='H';for(int a=0;a<3;a++)fscanf(f,"%d",&P0[i][a]);}fclose(f);
  int knownbad=argc>2;
  if(knownbad)memcpy(P0[5],P0[9],sizeof P0[5]);
  for(int i=0;i<N-1;i++)for(int a=0;a<3;a++){int d=wrap(P0[i+1][a]-P0[i][a],L[a]);if(d==L[a]-1)d=-1;B0[i][a]=d;}
  int base=score(P0);printf("BASE %d\n",base);if(knownbad)return 0;
  static int Bd[N][3],P[N][3];long legal=0,tot=0,chg=0;int best=-1,bp=0,bt=0;
  // depth 1
  for(int p=0;p<N-1;p++)for(int t=0;t<4;t++){
    for(int i=0;i<N-1;i++)for(int a=0;a<3;a++)Bd[i][a]=i>=p?B0[i][a]*T[t][a]:B0[i][a];
    build(Bd,P);int s=score(P);tot++;if(s>=0){legal++;if(s!=base)chg++;if(s>best){best=s;bp=p;bt=t;}}}
  printf("D1 tried %ld legal %ld (%.3f%%) score-changing %ld best %d (bead %d turn %c)\n",tot,legal,100.0*legal/tot,chg,best,bp,TN[bt]);
  // legal depth-1 by how many beads swing
  int sw[6]={0};for(int p=0;p<N-1;p++)for(int t=0;t<4;t++){for(int i=0;i<N-1;i++)for(int a=0;a<3;a++)Bd[i][a]=i>=p?B0[i][a]*T[t][a]:B0[i][a];
    build(Bd,P);if(score(P)>=0){int m=N-1-p;sw[m<=10?0:m<=50?1:m<=150?2:m<=290?3:4]++;}}
  printf("D1 legal by beads swung: <=10:%d 11-50:%d 51-150:%d 151-290:%d >290:%d\n",sw[0],sw[1],sw[2],sw[3],sw[4]);
  // depth 2
  legal=tot=chg=0;int best2=-1;int hist[N+1];memset(hist,0,sizeof hist);
  for(int p1=0;p1<N-1;p1++)for(int p2=p1+1;p2<N-1;p2++)for(int t1=0;t1<4;t1++)for(int t2=0;t2<4;t2++){
    for(int i=0;i<N-1;i++)for(int a=0;a<3;a++){int v=B0[i][a];if(i>=p1)v*=T[t1][a];if(i>=p2)v*=T[t2][a];Bd[i][a]=v;}
    build(Bd,P);int s=score(P);tot++;if(s>=0){legal++;if(s!=base)chg++;if(s>best2)best2=s;hist[s]++;}}
  printf("D2 tried %ld legal %ld (%.4f%%) score-changing %ld best %d\n",tot,legal,100.0*legal/tot,chg,best2);
  printf("D2 legal scores:");for(int s=N;s>=0;s--)if(hist[s])printf(" %d:%d",s,hist[s]);printf("\n");
  // segment turns
  legal=tot=chg=0;int best3=-1,bi=0,bj=0;int hs3[N+1];memset(hs3,0,sizeof hs3);
  for(int i=0;i<N;i++)for(int j=i+2;j<N;j++){int same=0,ax=-1;for(int a=0;a<3;a++){if(P0[i][a]==P0[j][a])same++;else ax=a;}
    if(same==3)continue; if(same!=2)continue; // on one line along axis ax
    for(int k=0;k<3;k++){ // k: which isometry fixing the line: 0 = 180 about it, 1,2 = mirror one of the two other axes
      memcpy(P,P0,sizeof P);int o[2],n=0;for(int a=0;a<3;a++)if(a!=ax)o[n++]=a;
      for(int m=i+1;m<j;m++){for(int q=0;q<2;q++){if(k==0||k==q+1)P[m][o[q]]=wrap(2*P0[i][o[q]]-P0[m][o[q]],L[o[q]]);}}
      int s=score(P);tot++;if(s>=0){legal++;if(s!=base)chg++;hs3[s]++;if(s>best3){best3=s;bi=i;bj=j;}}}}
  printf("SEG tried %ld legal %ld (%.3f%%) score-changing %ld best %d (beads %d-%d)\n",tot,legal,tot?100.0*legal/tot:0,chg,best3,bi,bj);
  printf("SEG legal scores:");for(int s=N;s>=0;s--)if(hs3[s])printf(" %d:%d",s,hs3[s]);printf("\n");
  return 0;}
