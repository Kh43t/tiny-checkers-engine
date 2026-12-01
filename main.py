import json,os,urllib.request as u
N=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in range(32)]
def t(s,k):
 r,f=s//4,(s%4)*2+(s//4)%2
 r+=1-2*(k>1);f+=2*(k%2)-1
 return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
S=[[t(s,k)for k in range(4)]for s in range(32)]
A=((0,1),(2,3),(0,1,2,3))
P=[int(c,36)-1 for c in"09591110266358847bb8cffbghhh1110"]
G=[int(c,36)-6 for c in"06936c936cf9cif99fic9fc639c63960"]
C=(0xF0000000,0xF)
B=W=K=0
H=[0]*2048
D=L=0;I=1e6
class E(Exception):pass
def jp(s,a,k,d,o,v,w,r,m,c):
 j=False
 for x in d:
  y=S[s][x]
  if y<0 or not v>>y&1:continue
  t=S[y][x]
  if t<0 or o>>t&1:continue
  j=True;z=w|1<<y
  if not k and r>>t&1:m.append(a|t<<5|1<<10);c.append(z)
  else:jp(t,a,k,d,o^1<<y,v^1<<y,z,r,m,c)
 if not j and w:m.append(a|s<<5);c.append(w)
def gen(s):
 u=(B,W)[s];v=(W,B)[s];o=B|W;r=C[s];m=[];c=[];j=[]
 x=u
 while x:
  l=x&-x;a=l.bit_length()-1;x^=l;k=K>>a&1;d=A[2 if k else s]
  jp(a,a,k,d,o^l,v,0,r,m,c)
  if not m:
   for q in d:
    t=S[a][q]
    if t>=0 and not o>>t&1:j.append(a|t<<5|(1<<10 if not k and r>>t&1 else 0))
 return (m,c) if m else (j,[0]*len(j))
def ev(s):
 m=p=n=0
 for x,g in((B,1),(W,-1)):
  while x:
   l=x&-x;a=l.bit_length()-1;x^=l;n+=1
   if K>>a&1:m+=g*130;p+=g*(G[a]if g>0 else G[31-a])
   else:m+=g*100;p+=g*(P[a]if g>0 else P[31-a])
 z=m+p+m*(24-n)//96
 return z if s==0 else -z
def mk(m,c,s):
 global B,W,K
 f=m&31;t=m>>5&31;r=m>>10&1;w=K>>f&1;k=c&K
 a=1<<f;b=1<<t
 if s==0:B^=a|b;W&=~c
 else:W^=a|b;B&=~c
 K&=~c
 if w:K^=a|b
 elif r:K^=b
 return w|k<<1
def um(m,c,s,q):
 global B,W,K
 f=m&31;t=m>>5&31;r=m>>10&1;w=q&1;k=q>>1
 a=1<<f;b=1<<t
 if s==0:B^=a|b;W^=c
 else:W^=a|b;B^=c
 K^=k
 if w:K^=a|b
 elif r:K^=b
def sr(d,al,be,s,n):
 global D
 D+=1
 if D>L:raise E
 if n>=40:return 0
 m,c=gen(s)
 if not m:return -9e4
 if d<=0 and not c[0]:return ev(s)
 best=-I
 o=sorted(range(len(m)),key=lambda i:-(60000+1000*c[i].bit_count() if c[i] else 40000 if m[i]>>10&1 else H[s*1024+(m[i]&1023)]))
 for j,i in enumerate(o):
  x=m[i];y=c[i];q=mk(x,y,s);h=0 if y else n+1
  if j==0:v=-sr(d-1,-be,-al,1-s,h)
  else:
   r=d-1
   if d>=3 and j>=3 and not y and not x>>10&1:r=d-2
   v=-sr(r,-al-1,-al,1-s,h)
   if v>al:
    if r<d-1:v=-sr(d-1,-al-1,-al,1-s,h)
    if v>al and v<be:v=-sr(d-1,-be,-al,1-s,h)
  um(x,y,s,q)
  if v>best:best=v
  if v>al:al=v
  if al>=be:
   if not y:H[s*1024+(x&1023)]+=d*d
   break
 return best
def ch(s,n,l,p):
 if len(l)<=1:return l[0]
 global D,L,B,W,K
 L=15000-4000*(p>=40)-4000*(p>=100)
 m,c=gen(s)
 b0,w0,k0=B,W,K
 o=[[0,x,y]for x,y in zip(m,c)];best=(o[0][1],o[0][2]);D=0
 for d in range(1,25):
  try:
   al=-I
   for i in range(len(o)):
    x,y=o[i][1],o[i][2];q=mk(x,y,s)
    v=-sr(d-1,-I,-al,1-s,0 if y else n+1)
    um(x,y,s,q);o[i][0]=-v
    if v>al:al=v;best=(x,y)
   o.sort()
  except E:break
 B,W,K=b0,w0,k0
 return ps(best[0],best[1],s)
def ps(m,c,s):
 f=m&31;t=m>>5&31
 if not c:return N[f]+N[t]
 o=(B|W)&~(1<<f);k=K>>f&1;d=A[2 if k else s];r=C[s]
 def g(a,w,p):
  if a==t and w==c:return p
  if w==c or(not k and a!=f and r>>a&1):return None
  for e in d:
   y=S[a][e]
   if y<0 or not c>>y&1 or w>>y&1:continue
   x=S[y][e]
   if x<0 or(o>>x&1 and not w>>x&1):continue
   z=g(x,w|1<<y,p+(x,))
   if z:return z
 return "".join(N[a]for a in g(f,0,(f,)))
def po(p,d):
 r=u.Request(V+p,json.dumps(d).encode(),{"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception:return{"_e":1}
def mn():
 global V,B,W,K
 V=os.environ["MAKEFUN_ENV_URL"]
 while 1:
  g=po("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   a,b,e=g["position"].split();s=b=="w";n=int(e);l=g["legal_moves"]
   B=W=K=0
   for i,a in enumerate(a):
    v=".bBwW".index(a)
    if v:B|=1<<i if v<3 else 0;W|=1<<i if v>2 else 0;K|=1<<i if v%2==0 else 0
   if not l:break
   try:v=ch(s,n,l,g["plies"])
   except Exception:v=l[0]
   h=po("/move",{"game":g["game"],"move":v})
   if "_e" in h:h=po("/move",{"game":g["game"],"move":l[0]})
   if "_e" in h:break
   g=h
if __name__=="__main__":mn()
