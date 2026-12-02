import os,json,urllib.request
D=0xAA55AA55AA55AA55;A=0x101010101010101;Hh=A<<7;DK=(7,9,-7,-9)
def dfs(s,ki,pa,cp,A,R,bl):
 M2,K2,m2,k2=A;E2=~(M2|K2|m2|k2);en2=m2|k2;f=0
 for d in(7,9,-7,-9):
  if ki or(d>0)==bl:
   o=s+d;l=s+2*d;f2=1-2*(d%4==3)
   if o>>6==0 and l>>6==0 and(o&7)==(s&7)+f2 and(l&7)==(s&7)+2*f2 and en2>>o&1 and E2>>l&1:
    f=1;j(A,s,o,l,ki,pa,cp,R,bl)
 if not f and len(pa)>1:R.append((pa,cp,ki))
def j(A,s,o,l,ki,pa,cp,R,bl):
 M2,K2,m2,k2=A;cr=l>>3==bl*7
 a=M2&~(1<<s);b=K2&~(1<<s);cc=m2&~(1<<o);dd=k2&~(1<<o)
 if ki or cr:b|=1<<l
 else:a|=1<<l
 if cr and not ki:R.append((pa+(l,),cp|1<<o,ki))
 else:dfs(l,ki,pa+(l,),cp|1<<o,(a,b,cc,dd),R,bl)
def gen(S,bl,c=0):
 M,K,m,k=S;E=~(M|K|m|k)&D;R=[];en=m|k
 DM=(7,9)if bl else(-7,-9)
 for X,ki,Y in((M,0,DM),(K,1,DK)):
  for d in Y:
   F=A|A<<1 if d in(7,-9)else Hh|Hh>>1
   ov=(X&~F)<<d if d>0 else (X&~F)>>-d;cn=ov&en;ln=(cn<<d if d>0 else cn>>-d)&E
   while ln:
    t=ln&-ln;ln^=t;l=t.bit_length()-1;s=l-2*d;o=l-d;j(S,s,o,l,ki,(s,),1<<o,R,bl)
 if R:return R
 for X,ki,Y in((M,0,DM),(K,1,DK)):
  for d in Y:
   f2=1-2*(d%4==3);x=X
   while x:
    q=x&-x;x^=q;s=q.bit_length()-1;t=s+d
    if t>>6==0 and(t&7)==(s&7)+f2 and E>>t&1:
     if c:return[]
     R.append(((s,t),0,ki))
 return R or None
def ap(S,mv,bl):
 M,K,m,k=S;pa,cp,ki=mv;s=pa[0];t=pa[-1]
 M&=~(1<<s);K&=~(1<<s);m&=~cp;k&=~cp
 if ki or t>>3==bl*7:K|=1<<t
 else:M|=1<<t
 return (m,k,M,K)
def ev(S,bl):
 M,K,m,k=S;E=~(M|K|m|k)&D;C=0xFFFF<<24
 cm,cn,ck,cq=map(int.bit_count,(M,m,K,k))
 s=100*(cm-cn+3*(ck-cq))+3*(((M|K)&C).bit_count()-((m|k)&C).bit_count())
 mm=M|m;S7=0
 for q in range(1,8):S7+=(mm>>(q<<3)).bit_count()
 a=(7*cm-S7,S7-7*cn)[bl]
 b=(M>>56*(not bl)&255).bit_count()-(m>>56*bl&255).bit_count()
 Q=A|Hh;e=(M&Q).bit_count()-(m&Q).bit_count()
 DM=(7,9)if bl else(-7,-9);DN=(-DM[0],-DM[1]);u=0
 for X,g,Y in((M,1,DM),(K,1,DK),(m,-1,DN),(k,-1,DK)):
  for z in Y:
   F=A if z in(7,-9)else Hh
   u+=g*(((X&~F)<<z if z>0 else (X&~F)>>-z)&E).bit_count()
 n=cm+cn+ck+cq;h=max(0,n-6)/18;return s+a*(24-39*h)+b*(26-29*h)+e*(-27+44*h)+u
N=[0];TT={};H=[0]*4096
X=KeyError
def od(g,S,bl):
 g.sort(key=lambda v:(-(100*(v[1].bit_count()+2*(v[1]&S[3]).bit_count())+(v[1]==0)*H[v[0][0]<<6|v[0][-1]]//8),v[2]))
 e=TT.get(S+(bl,))
 if e and e[3] in g:g.insert(0,g.pop(g.index(e[3])))
 return g
def sr(S,bl,d,a,b,p,q=0):
 N[0]+=1
 if N[0]>20e3:raise X
 if d==0:
  g=gen(S,bl,1)
  if g is None:return-1e5
  s=ev(S,bl)
  if s>=b:return b
  a=max(a,s)
  if q>=10 or not g:return a
  for mv in od(g,S,bl):
   a=max(a,-sr(ap(S,mv,bl),not bl,0,-b,-a,p+1,q+1))
   if a>=b:break
  return a
 z=S+(bl,);e=TT.get(z)
 if e and e[0]>=d and(e[2]==0 or(e[1]>=b if e[2]==1 else e[1]<=a)):return e[1]
 g=gen(S,bl)
 if not g:return-1e5+p
 g=od(g,S,bl);o=a;w=-1e5;v=None
 for i,mv in enumerate(g):
  r=d-1-(i>3)*(d>2)*(mv[1]==0)
  x=-a-1 if i else-b
  A=ap(S,mv,bl);c=-sr(A,not bl,r,x,-a,p+1)
  if c>a and(i or r<d-1):c=-sr(A,not bl,d-1,-b,-a,p+1)
  if c>w:w=c;v=mv
  a=max(a,w)
  if a>=b and mv[1]==0:H[mv[0][0]<<6|mv[0][-1]]+=d
  if a>=b:break
 TT[z]=(d,w,(w>=b)-(w<=o),v)
 return w
def best(S,bl):
 g=gen(S,bl)
 if not g:return None
 if len(g)==1:return g[0]
 N[0]=0;r=g[0];d=1;v=-1e5
 try:
  while d<13:
   a=v-50;c=r
   for mv in od(g,S,bl):
    if(w:=-sr(ap(S,mv,bl),not bl,d-1,-1e5,-a,1))>a:a=w;c=mv
   v=a;r=c;d+=1
 except X:pass
 return r
def ps(p):
 z=[0]*5
 for i,c in enumerate(p[:32]):
  z["bBwW.".find(c)]|=1<<2*i+i//4%2
 bl=p[33]=='b'
 return (tuple(z[:4]) if bl else (*z[2:4],*z[:2])),bl
def post(r,o):return json.load(urllib.request.urlopen(os.getenv("MAKEFUN_ENV_URL")+r,json.dumps(o).encode()))
def main():
 while 1:
  g=post("/game",{});t=g["status"]
  if t=="done":
   print(t,g["wins"],g["draws"],g["losses"]);break
  if t!="your_move":continue
  S,bl=ps(g["position"]);mv=best(S,bl);G=g["game"];P=lambda m:post("/move",{"game":G,"move":m});R=lambda:post("/resign",{"game":G})
  if mv is None:R();continue
  ms="".join(chr(97+i%8)+str(i//8+1)for i in mv[0])
  try:P(ms)
  except Exception:
   try:P(g["legal_moves"][0])
   except Exception:R()
__name__=="__main__"and main()
