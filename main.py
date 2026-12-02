import os,sys,json,urllib.request as U
ST=[];JU=[]
for i in range(32):
 y=i//4;x=(i%4)*2+(y%2);s=[];j=[]
 for dx,dy in((-1,-1),(1,-1),(-1,1),(1,1)):
  nx,ny=x+dx,y+dy
  if 0<=nx<8 and 0<=ny<8:
   s.append(ny*4+(nx-(ny%2))//2);lx,ly=x+2*dx,y+2*dy
   j.append((ny*4+(nx-(ny%2))//2,ly*4+(lx-(ly%2))//2) if 0<=lx<8 and 0<=ly<8 else None)
  else:s.append(-1);j.append(None)
 ST.append(s);JU.append(j)
WM=[];BM=[];KK=[]
for i in range(32):
 y=i//4;x=(i%4)*2+(y%2);c=4 if 2<=x<=5 and 2<=y<=5 else 0;e=3 if x in(0,7)else 0
 BM.append(100+y*6+(7 if y==0 else 0)-e+c);WM.append(100+(7-y)*6+(7 if y==7 else 0)-e+c)
 KK.append(185+14-abs(2*x-7)-abs(2*y-7))
V={'.':0,'b':-1,'B':-2,'w':1,'W':2}
FW={1:(0,1),-1:(2,3)}
def J(b,i,s,p,o):
 q=b[i]
 for d in(range(4)if abs(q)==2 else FW[s]):
  j=JU[i][d]
  if j:
   m,l=j;w=b[m]
   if w*s<0 and b[l]==0:
    b[i]=0;b[m]=0;c=abs(q)==1 and(l<4 or l>=28);b[l]=q*2 if c else q
    if c:o.append((b[:],p+[l]))
    else:
     n=len(o);J(b,l,s,p+[l],o)
     if len(o)==n:o.append((b[:],p+[l]))
    b[i]=q;b[m]=w;b[l]=0
def G(b,s):
 o=[]
 for i in range(32):
  if b[i]*s>0:J(b,i,s,[i],o)
 if o:return o
 for i in range(32):
  q=b[i]
  if q*s<=0:continue
  for d in(range(4)if abs(q)==2 else FW[s]):
   n=ST[i][d]
   if n>=0 and b[n]==0:
    t=b[:];t[i]=0;t[n]=q*2 if abs(q)==1 and(n<4 or n>=28)else q;o.append((t,[i,n]))
 return o
def E(b):
 s=0
 for i in range(32):
  p=b[i]
  if p==1:s+=WM[i]
  elif p==-1:s-=BM[i]
  elif p==2:s+=KK[i]
  elif p==-2:s-=KK[i]
 return s
ND=[0];CP=[0];TT={}
class A(Exception):pass
def QS(b,s,a,be):
 ND[0]+=1
 if ND[0]>CP[0]:raise A
 m=G(b,s)
 if not m:return-100000
 if len(b)-b.count(0)==len(m[0][0])-m[0][0].count(0):return s*E(b)
 z=-10**9
 for n,_ in sorted(m,key=lambda m:-s*E(m[0])):
  z=max(z,-QS(n,-s,-be,-a));a=max(a,z)
  if a>=be:break
 return z
def S(b,s,d,a,be):
 ND[0]+=1
 if ND[0]>CP[0]:raise A
 if d==0:return QS(b,s,a,be)
 k=(bytes(v+2 for v in b),s,d);h=TT.get(k)
 if h is not None:return h
 m=G(b,s)
 if not m:return-100000-d
 z=-10**9
 for n,_ in sorted(m,key=lambda m:-s*E(m[0]))[:16]:
  z=max(z,-S(n,-s,d-1,-be,-a));a=max(a,z)
  if a>=be:break
 TT[k]=z;return z
def B(b,s):
 m=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 n=32-b.count(0);CP[0]=32000 if n<=10 else 15000 if n<=16 else 9500;ND[0]=0;TT.clear()
 o=sorted(m,key=lambda m:-s*E(m[0]));w=o[0];d=4
 while d<=26:
  try:
   z=-10**9;a=-10**9
   for n,p in o:
    c=-S(n,-s,d-1,-10**9,-a if a>-10**9 else 10**9)
    if c>z:z,w=c,(n,p)
    a=max(a,c)
   o=[w]+[t for t in o if t is not w]
  except A:break
  d+=2
  if z>90000:break
 return w
def Q(i):
 y=i//4;return"abcdefgh"[(i%4)*2+(y%2)]+str(y+1)
def main():
 url=os.environ.get("MAKEFUN_ENV_URL")
 if not url:return
 def post(p,body):
  r=U.Request(url+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
  return json.load(U.urlopen(r))
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   ps=g["position"].split();b=[V[c] for c in ps[0]];s=1 if ps[1]=="w"else-1
   mv=B(b,s);move=None
   if mv:
    t="".join(Q(i) for i in mv[1])
    if t in g["legal_moves"]:move=t
   if move is None:
    for n,p in G(b,s):
     t="".join(Q(i) for i in p)
     if t in g["legal_moves"]:move=t;break
   g=post("/move",{"game":g["game"],"move":move or g["legal_moves"][0]})
if __name__=="__main__":main()
