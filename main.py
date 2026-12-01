import json,os,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
F=lambda i:(i%4)*2+(i//4)%2
def sq(r,f):return r*4+(f-r%2)//2
def q(a,b):return sq(a,b) if 0<=a<8 and 0<=b<8 and not (a+b)%2 else -1
ST=[];JM=[];MD=[]
for i in range(32):
 r=i//4;f=F(i);s=[];j=[];m=[]
 for dr,df in ((-1,-1),(-1,1),(1,-1),(1,1)):
  s.append(q(r+dr,f+df));j.append(q(r+2*dr,f+2*df));m.append(s[-1])
 ST.append(tuple(s));JM.append(tuple(j));MD.append(tuple(m))
PSB=[5*(i//4)+2*(2<=F(i)<=5) for i in range(32)]
PSW=PSB[::-1]
KPS=[3*(2<=i//4<=5 and 2<=F(i)<=5) for i in range(32)]
CR=lambda v,t:v%2 and (t>=28 if v==1 else t<=3)
INF=10**7;TT={};HIS=[[0]*32 for _ in range(32)];KIL=[[None,None] for _ in range(128)]
NOD=0
class AB(Exception):pass
def ev(b,side):
 e=n=0
 for s,v in enumerate(b):
  if v==1:e+=100+PSB[s];n+=1
  elif v==2:e+=175+KPS[s];n+=1
  elif v==3:e-=100+PSW[s];n+=1
  elif v==4:e-=175+KPS[s];n+=1
 e+=e*(24-n)//48
 return e if side==0 else -e
def _cap(b,s,v,ds,foe,path,taken,vict,out):
 f=False
 for k in ds:
  t=JM[s][k]
  if t<0:continue
  m=MD[s][k]
  if b[t] or not b[m] or b[m]//3!=foe:continue
  f=True;w=b[m];b[s]=0;b[m]=0;b[t]=v
  if CR(v,t):out.append((path+(t,),taken+(m,),vict+(w,),1))
  else:_cap(b,t,v,ds,foe,path+(t,),taken+(m,),vict+(w,),out)
  b[t]=0;b[m]=w;b[s]=v
 if not f and taken:out.append((path,taken,vict,0))
def gen(b,side):
 caps=[];qui=[]
 ds=(2,3) if not side else (0,1)
 for s in range(32):
  v=b[s]
  if not v or v//3!=side:continue
  d=ds if v%2 else (0,1,2,3)
  _cap(b,s,v,d,1-side,(s,),(),(),caps)
  for k in d:
   t=ST[s][k]
   if t>=0 and not b[t]:qui.append(((s,t),(),(),CR(v,t)))
 return caps if caps else qui
def do(b,mv):
 p=b[mv[0][0]];b[mv[0][0]]=0
 for t in mv[1]:b[t]=0
 q=2 if p==1 and mv[3] else 4 if p==3 and mv[3] else p
 b[mv[0][-1]]=q;return p
def un(b,mv,p):
 b[mv[0][-1]]=0
 for t,w in zip(mv[1],mv[2]):b[t]=w
 b[mv[0][0]]=p
def order(ms,tt,pl):
 ms.sort(key=lambda mv:(mv==tt)*10**6+((10000+sum(175 if w%2==0 else 100 for w in mv[2])) if mv[1] else HIS[mv[0][0]][mv[0][-1]]+(4000 if mv in KIL[pl] else 0)),reverse=True)
def sr(b,side,dep,al,be,nc,pl):
 global NOD
 NOD+=1
 if NOD>BUD:raise AB
 if nc>=40:return 0
 key=(bytes(b),side,nc);e=TT.get(key);tt=None
 if e and e[0]>=dep:
  tt=e[3]
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
 ms=gen(b,side)
 if not ms:return -90000+pl
 if dep<=0 and not ms[0][1]:return ev(b,side)
 order(ms,tt,pl)
 a0=al;bv=-INF;best=None
 for mv in ms:
  p=do(b,mv)
  v=-sr(b,1-side,dep-1,-be,-al,0 if mv[1] else nc+1,pl+1)
  un(b,mv,p)
  if v>bv:bv=v;best=mv
  if v>al:al=v
  if al>=be:
   if not mv[1]:
    KIL[pl][1]=KIL[pl][0];KIL[pl][0]=mv;HIS[mv[0][0]][mv[0][-1]]+=dep*dep
   break
 TT[key]=(dep,bv,2 if bv<=a0 else 0 if bv<be else 1,best)
 if len(TT)>99999:TT.clear()
 return bv
def choose(b,side,nc,legal,pl):
 if len(legal)<=1:return legal[0]
 global NOD,BUD
 BUD=12000 if pl<60 else 8000 if pl<120 else 5000
 ms=gen(b,side)
 if not ms:return legal[0]
 best=ms[0]
 for dep in range(1,13):
  NOD=0
  try:
   al=-INF;bb=None
   order(ms,None,0)
   if best in ms:ms.remove(best);ms.insert(0,best)
   for mv in ms:
    p=do(b,mv)
    v=-sr(b,1-side,dep-1,-INF,-al,0 if mv[1] else nc+1,1)
    un(b,mv,p)
    if v>al:al=v;bb=mv
   best=bb
  except AB:break
 return "".join(chr(97+F(s))+str(s//4+1) for s in best[0])
def post(p,d):
 r=u.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:return {"_e":str(e)}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  fld=g["position"].split();b=bytearray(32)
  for i,ch in enumerate(fld[0]):b[i]=".bBwW".index(ch)
  side=0 if fld[1]=="b" else 1;nc=int(fld[2]);legal=g["legal_moves"]
  if not legal:break
  try:mv=choose(b,side,nc,legal,g["plies"])
  except Exception:mv=legal[0]
  h=post("/move",{"game":g["game"],"move":mv})
  if "_e" in h:
   h=post("/move",{"game":g["game"],"move":legal[0]})
   if "_e" in h:break
  g=h
