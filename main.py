import json,os,urllib.request as u
N=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in range(32)]
def t(s,k):
 r,f=divmod(s,4);f=f*2+r%2;r+=1-2*(k>1);f+=2*(k%2)-1
 return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
S=[[t(s,k)for k in range(4)]for s in range(32)]
A=((0,1),(2,3),(0,1,2,3))
P=[int(c,36)-1 for c in"09591110266358847bb8cffbghhh1110"]
G=[int(c,36)-6 for c in"06936c936cf9cif99fic9fc639c63960"]
C=(0xF0000000,0xF)
B=W=K=0
H=[0]*2048
T={}
D=L=0;I=1e6
class E(Exception):pass
def jp(p,g,k,d,o,v,w,r,m,c):
 h=0
 for x in d:
  y=S[p][x]
  if y<0 or not v>>y&1:continue
  z=S[y][x]
  if z<0 or o>>z&1:continue
  h=1;w2=w|1<<y
  if not k and r>>z&1:m.append(g|z<<5|1<<10);c.append(w2)
  else:jp(z,g,k,d,o^1<<y,v^1<<y,w2,r,m,c)
 if not h and w:m.append(g|p<<5);c.append(w)
def gen(s):
 e=(B,W)[s];f=(W,B)[s];q=B|W;r=C[s];m=[];c=[];j=[]
 while e:
  l=e&-e;a=l.bit_length()-1;e^=l;k=K>>a&1;d=A[2 if k else s]
  jp(a,a,k,d,q^l,f,0,r,m,c)
  if not m:
   for y in d:
    w=S[a][y]
    if w>=0 and not q>>w&1:j.append(a|w<<5|(not k and r>>w&1)<<10)
 return (m,c) if m else (j,[0]*len(j))
def ev(s):
 m=p=n=0
 for x,g in((B,1),(W,-1)):
  while x:
   l=x&-x;a=l.bit_length()-1;x^=l;n+=1
   m+=g*(175 if K>>a&1 else 100)
   p+=g*((G if K>>a&1 else P)[a if g>0 else 31-a])
 z=m+p+m*(24-n)//96
 return z if s==0 else -z
def mk(m,c,s):
 global B,W,K
 f=m&31;t=m>>5&31;r=m>>10&1;w=K>>f&1;k=c&K
 a=1<<f;b=1<<t
 if s:W^=a|b;B&=~c
 else:B^=a|b;W&=~c
 K&=~c
 if w:K^=a|b
 elif r:K^=b
 return w|k<<1
def um(m,c,s,q):
 global B,W,K
 f=m&31;t=m>>5&31;r=m>>10&1;w=q&1;k=q>>1
 a=1<<f;b=1<<t
 if s:W^=a|b;B^=c
 else:B^=a|b;W^=c
 K^=k
 if w:K^=a|b
 elif r:K^=b
def sr(d,al,be,s,n):
 global D
 D+=1
 if D>L:raise E
 if n>=40:return 0
 k=(B,W,K,s,n);e=T.get(k);tm=e[3]if e else 0
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]>0:al=max(al,e[1])
  elif e[2]<0:be=min(be,e[1])
  if al>=be:return e[1]
 a0=al
 m,c=gen(s)
 if not m:return -9e4
 if d<=0 and not c[0]:return ev(s)
 best=-I;bm=0
 o=sorted(range(len(m)),key=lambda i:(-(m[i]==tm),-((c[i].bit_count()+60)*1000 if c[i] else 40000 if m[i]>>10&1 else H[m[i]&1023])))
 for j,i in enumerate(o):
  x=m[i];y=c[i];q=mk(x,y,s);h=0 if y else n+1
  if j==0:v=-sr(d-1,-be,-al,1-s,h)
  else:
   v=-sr(d-1,-al-1,-al,1-s,h)
   if v>al and v<be:v=-sr(d-1,-be,-al,1-s,h)
  um(x,y,s,q)
  if v>best:best=v;bm=x
  if v>al:al=v
  if al>=be:
   if not y:H[x&1023]+=d*d
   break
 if d>1 and len(T)<250000:T[k]=(d,best,(best>=be)-(best<=a0),bm)
 return best
def ch(s,n,l,p):
 if len(l)<=1:return l[0]
 global D,L,B,W,K
 L=15000-4000*((p>=40)+(p>=100))
 m,c=gen(s);snap=(B,W,K);D=0
 r=[[0,x,y]for x,y in zip(m,c)];bm=(m[0],c[0])
 for d in range(1,25):
  try:
   al=-I
   for i in range(len(r)):
    x,y=r[i][1],r[i][2];q=mk(x,y,s)
    v=-sr(d-1,-I,-al,1-s,0 if y else n+1)
    um(x,y,s,q);r[i][0]=-v
    if v>al:al=v;bm=(x,y)
   r.sort()
  except E:break
 B,W,K=snap
 return ps(bm[0],bm[1],s)
def ps(m,c,s):
 f=m&31;t=m>>5&31
 if not c:return N[f]+N[t]
 o=(B|W)&~(1<<f);k=K>>f&1;d=A[2 if k else s];r=C[s]
 st=[(f,0,(f,))]
 while st:
  a,w,p=st.pop()
  if a==t and w==c:break
  if w==c or(not k and a!=f and r>>a&1):continue
  for e in d:
   y=S[a][e]
   if y<0 or not(c^w)>>y&1:continue
   x=S[y][e]
   if x<0 or(o&~w)>>x&1:continue
   st.append((x,w|1<<y,p+(x,)))
 return "".join(N[a]for a in p)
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
   for i,q in enumerate(a):
    v=".bBwW".index(q)
    if v:
     z=1<<i
     if v<3:B|=z
     else:W|=z
     if v%2==0:K|=z
   if not l:break
   try:v=ch(s,n,l,g["plies"])
   except Exception:v=l[0]
   for w in(v,l[0]):
    h=po("/move",{"game":g["game"],"move":w})
    if "_e" not in h:break
   else:break
   g=h
if __name__=="__main__":mn()
