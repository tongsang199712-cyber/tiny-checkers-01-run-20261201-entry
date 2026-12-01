import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
SQ=[""]*32
R=[0]*32
L=[0]*32
N=[[] for _ in range(32)]
J=[[] for _ in range(32)]
M={}
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;SQ[i]=F[f]+str(r+1);R[i]=r;L[i]=f
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   j=x*4+(y-x%2)//2;N[i].append((j,a))
   x2,y2=r+2*a,f+2*b
   if 0<=x2<8 and 0<=y2<8:
    l=x2*4+(y2-x2%2)//2;J[i].append((j,l,a));M[(i,l)]=j
T={}
C=[0]
CAP=20000
INF=10**9
def jm(b,i,p,s,t):
 o=[]
 for m,l,d in J[i]:
  if b[m]*s<0 and not b[l] and (abs(p)==2 or d==s):
   v=b[m];b[i]=0;b[m]=0;b[l]=p
   c=abs(p)==1 and l//4==(7 if s>0 else 0)
   if c:b[l]=2*s
   if c:o.append(t+[l])
   else:
    q=jm(b,l,p,s,t+[l]);o+=q if q else [t+[l]]
   b[i]=p;b[m]=v;b[l]=0
 return o
def gn(b,s):
 c=[];m=[]
 for i,p in enumerate(b):
  if p*s>0:
   c+=jm(b,i,p,s,[i])
   for j,d in N[i]:
    if not b[j] and (abs(p)==2 or d==s):m.append((i,j))
 return (c,1) if c else (m,0)
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   r=R[i];f=L[i]
   if abs(p)==1:v=100+(r if p>0 else 7-r)*6+(5 if (p>0 and r==0) or (p<0 and r==7) else 0)
   else:v=200+(f if f<4 else 7-f)*3
   t+=v if p>0 else -v
 if n<11:t+=t//4
 return t*s
def do(b,mv,s):
 p=b[mv[0]];b[mv[0]]=0;cs=[]
 for a,c in zip(mv,mv[1:]):
  if abs(a//4-c//4)==2:
   k=M[(a,c)];cs.append((k,b[k]));b[k]=0
 cr=abs(p)==1 and mv[-1]//4==(7 if s>0 else 0)
 b[mv[-1]]=2*s if cr else p
 return p,cs
def un(b,mv,s,p,cs):
 b[mv[0]]=p;b[mv[-1]]=0
 for k,v in cs:b[k]=v
def sr(b,s,d,a,be,q):
 C[0]+=1
 if C[0]>CAP:return ev(b,s)
 k=(tuple(b),s)
 e=T.get(k)
 if e and e[0]>=d:
  if e[3]==0:return e[1]
  if e[3]==1 and e[1]>a:a=e[1]
  if e[3]==2 and e[1]<be:be=e[1]
  if a>=be:return e[1]
 ms,cp=gn(b,s)
 if not ms:return -10000-d
 if d<=0:
  if not cp or q<=0:return ev(b,s)
  q-=1;d=0
 bm=e[3] if e else None
 ms.sort(key=lambda mv:(-len(mv),-(mv[-1]//4==(7 if s>0 else 0))))
 if bm and bm in ms:ms.remove(bm);ms.insert(0,bm)
 bs=-INF;bv=ms[0];a0=a
 for mv in ms:
  p,cs=do(b,mv,s)
  sc=-sr(b,-s,d-1,-be,-a,q)
  un(b,mv,s,p,cs)
  if sc>bs:bs=sc;bv=mv
  if bs>a:a=bs
  if a>=be:break
 T[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bv)
 return bs
def pick(b,s):
 ms,cp=gn(b,s)
 if len(ms)==1:return ms[0]
 C[0]=0;best=ms[0]
 for D in range(2,10):
  C[0]=0;n0=0;bs=-INF;bv=best
  ms.sort(key=lambda mv:(-len(mv),-(mv[-1]//4==(7 if s>0 else 0))))
  if best in ms:ms.remove(best);ms.insert(0,best)
  for mv in ms:
   p,cs=do(b,mv,s)
   sc=-sr(b,-s,D-1,-INF,INF,10)
   un(b,mv,s,p,cs)
   if sc>bs:bs=sc;bv=mv
  if C[0]>CAP:break
  best=bv
  if n0==C[0] or C[0]*3>CAP:break
 return best
def post(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
def brd(pos):
 b=[0]*32
 for i,ch in enumerate(pos.split()[0]):
  b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return b
def choose(pos,legal):
 b=brd(pos);s=1 if pos.split()[1]=="b" else -1
 try:
  mv=pick(b,s)
  st="".join(SQ[x] for x in mv)
  if st in legal:return st
 except Exception:pass
 return legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
  except Exception:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
