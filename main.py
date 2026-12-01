import json,os,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
NB=[];JM={}
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 t=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  nf,nr=f+df,r+dr
  t.append(nr*4+(nf-nr%2)//2 if 0<=nf<8 and 0<=nr<8 else -1)
 NB.append(t)
for i in range(32):
 for d in range(4):
  m=NB[i][d]
  if m>=0 and NB[m][d]>=0:JM[i*32+NB[m][d]]=m
ADV=(0,3,6,10,15,21,28,0)
def caps(b,i,p,path,out):
 f=0
 for d in(range(4)if p.isupper()else((0,1)if p=='b'else(2,3))):
  m=NB[i][d]
  if m<0:continue
  l=NB[m][d]
  if l<0:continue
  e=b[m]
  if e!='.'and e.lower()!=p.lower()and b[l]=='.':
   f=1;b[m]='.';b[i]='.';b[l]=p
   if(p=='b'and l>27)or(p=='w'and l<4):out.append(path+[l])
   else:caps(b,l,p,path+[l],out)
   b[m]=e;b[i]=p;b[l]='.'
 if not f and len(path)>1:out.append(path)
def legal(b,s):
 out=[]
 for i in range(32):
  p=b[i]
  if p!='.'and p.lower()==s:caps(b,i,p,[i],out)
 if out:return out
 for i in range(32):
  p=b[i]
  if p!='.'and p.lower()==s:
   for d in(range(4)if p.isupper()else((0,1)if p=='b'else(2,3))):
    n=NB[i][d]
    if n>=0 and b[n]=='.':out.append([i,n])
 return out
def apply(b,mv):
 b=list(b);p=b[mv[0]]
 for a,c in zip(mv,mv[1:]):
  if abs(a-c)>5:b[JM[a*32+c]]='.'
 b[mv[0]]='.'
 if p=='b'and mv[-1]>27:p='B'
 if p=='w'and mv[-1]<4:p='W'
 b[mv[-1]]=p
 return b
def ev(b):
 s=0;T=0
 for i in range(32):
  p=b[i]
  if p=='.':continue
  T+=1;r=i//4;f=(i%4)*2+r%2;cb=3-abs(2*f-7)//2
  if p=='b':s+=100+ADV[r]+cb+(6 if r==0 else 0)
  elif p=='w':s-=100+ADV[7-r]+cb+(6 if r==7 else 0)
  elif p=='B':s+=298-(abs(2*f-7)+abs(2*r-7))//2
  else:s-=298-(abs(2*f-7)+abs(2*r-7))//2
 return s+s*(24-T)//150
ND=0
class A(Exception):pass
def S(b,s,d,a,be,nc,ply):
 global ND;ND+=1
 if ND>8000:raise A
 if nc>=40:return 0
 mv=legal(b,s)
 if not mv:return ply-10000
 cap=abs(mv[0][1]-mv[0][0])>5
 if d<=0 and not cap:
  e=ev(b)
  return e if s=='b' else -e
 o='w'if s=='b'else 'b'
 def k(m):
  v=0
  for x,y in zip(m,m[1:]):
   if abs(x-y)>5:v+=20+(6 if b[JM[x*32+y]].isupper()else 0)
  if(b[m[0]]=='b'and m[-1]>27)or(b[m[0]]=='w'and m[-1]<4):v+=8
  return v
 best=-99999
 for m in sorted(mv,key=k,reverse=True):
  v=-S(apply(b,m),o,d-1 if d>0 else 0,-be,-a,0 if cap else nc+1,ply+1)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def choose(b,s,nc):
 mv=legal(b,s)
 if len(mv)==1:return mv[0]
 global ND
 o='w'if s=='b'else 'b'
 best=mv[0]
 for d in range(1,25):
  ND=0
  try:
   a=-99999;bm=best
   for m in[best]+[x for x in mv if x!=best]:
    v=-S(apply(b,m),o,d-1,-99999,-a,0 if abs(m[1]-m[0])>5 else nc+1,1)
    if v>a:a=v;bm=m
   best=bm
  except A:break
 return best
def nm(mv):
 return"".join("abcdefgh"[(i%4)*2+i//4%2]+str(i//4+1)for i in mv)
def post(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(q))
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split()
  try:m=nm(choose(list(ps[0]),ps[1],int(ps[2])))
  except Exception:m=g["legal_moves"][0]
  try:g=post("/move",{"game":g["game"],"move":m})
  except urllib.error.HTTPError:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
