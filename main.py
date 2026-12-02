import os,json,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
B=lambda i:1<<i
I=lambda r,f:(r<<2)+(f-(r&1))//2
SB=[0]*32;SW=[0]*32;SK=[0]*32
JB,JW,JK=[[[] for _ in range(32)] for _ in range(3)]
VB=[0]*32;VW=[0]*32;VK=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);c=3*(2<r<5)
 VB[i]=100+r*5+6*(r<1)+c
 VW[i]=100+(7-r)*5+6*(r>6)+c
 VK[i]=300+c
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   j=I(a,b);SK[i]|=B(j);(SB if dr>0 else SW)[i]|=B(j)
   a,b=r+2*dr,f+2*df
   if 0<=a<8 and 0<=b<8:
    o=j;j=I(a,b);JK[i].append((o,j));(JB if dr>0 else JW)[i].append((o,j))
def gen(S,bl):
 M,K,m,k=S;E=~(M|K|m|k)&2**32-1;R=[];JT=JB if bl else JW
 def dfs(s,ki,pa,cp,A):
  M2,K2,m2,k2=A;E2=~(M2|K2|m2|k2)&2**32-1;en2=m2|k2;f=0
  for o,l in (JK if ki else JT)[s]:
   if en2>>o&1 and E2>>l&1:
    f=1;cr=(l>>2==7) if bl else (l>>2==0)
    a=M2&~B(s);b=K2&~B(s);c=m2&~B(o);d=k2&~B(o)
    if ki or cr:b|=B(l)
    else:a|=B(l)
    if cr and not ki:R.append((pa+(l,),cp|B(o),ki))
    else:dfs(l,ki,pa+(l,),cp|B(o),(a,b,c,d))
  if not f and len(pa)>1:R.append((pa,cp,ki))
 for x,ki in((M,0),(K,1)):
  while x:
   q=x&-x;x-=q;i=q.bit_length()-1;dfs(i,ki,(i,),0,S)
 if R:return R
 SM=SB if bl else SW
 for x,T,ki in((M,SM,0),(K,SK,1)):
  while x:
   q=x&-x;x-=q;i=q.bit_length()-1;y=T[i]&E
   while y:
    t=y&-y;y-=t;R.append(((i,t.bit_length()-1),0,ki))
 return R
def ap(S,mv,bl):
 M,K,m,k=S;pa,cp,ki=mv;s=pa[0];t=pa[-1]
 M&=~B(s);K&=~B(s);m&=~cp;k&=~cp
 if ki or ((t>>2==7) if bl else (t>>2==0)):K|=B(t)
 else:M|=B(t)
 return (m,k,M,K)
def ev(S,bl):
 M,K,m,k=S;E=~(M|K|m|k)&2**32-1;s=0;u=0
 for x,V,A,g in((M,VB if bl else VW,SB if bl else SW,1),(K,VK,SK,1),(m,VW if bl else VB,SW if bl else SB,-1),(k,VK,SK,-1)):
  while x:
   q=x&-x;x-=q;i=q.bit_length()-1;s+=g*V[i];u+=g*(A[i]&E).bit_count()
 return s+u
N=[0];TT={};BD=16000
class X(Exception):pass
def od(g,S,bl):
 g.sort(key=lambda v:(-(v[1].bit_count()*100+200*(v[1]&S[3]).bit_count()),v[2]))
 e=TT.get(S+(bl,))
 if e and e[3] in g:g.remove(e[3]);g.insert(0,e[3])
 return g
def sr(S,bl,d,a,b,p,q=0):
 N[0]+=1
 if N[0]>BD:raise X
 if d==0:
  g=gen(S,bl)
  if not g:return -99999
  s=ev(S,bl)
  if s>=b:return b
  a=max(a,s)
  if q>=10 or not g[0][1]:return a
  for mv in od(g,S,bl):
   if not mv[1]:break
   c=-sr(ap(S,mv,bl),not bl,0,-b,-a,p+1,q+1)
   if c>a:a=c
   if a>=b:break
  return a
 z=S+(bl,);e=TT.get(z)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 g=gen(S,bl)
 if not g:return -99999+p
 g=od(g,S,bl);o=a;w=-99999;v=None
 for i,mv in enumerate(g):
  r=d-1-(i>3 and d>2 and mv[1]==0)
  x=-a-1 if i else-b
  A=ap(S,mv,bl);c=-sr(A,not bl,r,x,-a,p+1)
  if c>a and(i or r<d-1):c=-sr(A,not bl,d-1,-b,-a,p+1)
  if c>w:w=c;v=mv
  a=max(a,w)
  if a>=b:break
 TT[z]=(d,w,2 if w<=o else 1 if w>=b else 0,v)
 return w
def best(S,bl):
 g=gen(S,bl)
 if not g:return None
 if len(g)==1:return g[0]
 N[0]=0;r=g[0];d=1
 try:
  while d<13:
   a=-99999;c=r
   for mv in od(g,S,bl):
    w=-sr(ap(S,mv,bl),not bl,d-1,-99999,-a,1)
    if w>a:a=w;c=mv
   r=c;d+=1
 except X:pass
 return r
def sq(i):
 return chr(97+(i&3)*2+(i>>2&1))+str((i>>2)+1)
def ps(p):
 a=p.split();z=[0,0,0,0]
 for i,c in enumerate(a[0]):
  if c!='.':z["bBwW".index(c)]|=1<<i
 bl=a[1]=='b'
 return (tuple(z) if bl else (z[2],z[3],z[0],z[1])),bl
def post(r,o):
 q=urllib.request.Request(U+r,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with urllib.request.urlopen(q,timeout=30) as s:return json.load(s)
def main():
 while 1:
  g=post("/game",{});t=g.get("status")
  if t=="done":
   print("done",g.get("wins"),g.get("draws"),g.get("losses"));break
  if t!="your_move":continue
  S,bl=ps(g["position"]);mv=best(S,bl)
  if mv is None:
   post("/resign",{"game":g["game"]});continue
  ms="".join(sq(i) for i in mv[0])
  try:post("/move",{"game":g["game"],"move":ms})
  except urllib.error.HTTPError:
   try:post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   except Exception:post("/resign",{"game":g["game"]})
if __name__=="__main__":main()
