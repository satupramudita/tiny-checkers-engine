import json as j,os,sys,urllib.request as u
R=[(i//4,(i%4)*2+(i//4&1)) for i in range(32)]
A=[chr(97+f)+str(r+1) for r,f in R]
V=[0,0,2,4,7,11,16,0]
I=[V[r]+(2<=r<=5)*(2<=f<=5)*3-(f in(0,7))+[0,0,8,0,4,0,8,0][f]*(r==0)for r,f in R]
Z=[3*(min(f,7-f)+min(r,7-r))-6 for r,f in R]
def S(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
B=[[]for _ in range(32)];W=[[]for _ in range(32)];K=[[]for _ in range(32)];C=[[]for _ in range(32)]
for s in range(32):
 r,f=R[s]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  t=S(r+d,f+e);l=S(r+2*d,f+2*e)
  if t>=0:
   K[s]+=[t]
   if d>0:B[s]+=[t]
   else:W[s]+=[t]
  if l>=0:C[s]+=[(t,l)]
def M(a,b):
 r1,f1=R[a];r2,f2=R[b];return S((r1+r2)//2,(f1+f2)//2)
def G(b,s,p,t,h,o):
 k=abs(t)==2
 for m,l in C[p]:
  if b[m] and(b[m]>0)!=(s>0) and not b[l] and(k or R[l][0]-R[p][0]==(2 if s>0 else -2)):
   n=b[:];n[m]=0;n[p]=0;c=not k and R[l][0]==(7 if s>0 else 0);n[l]=t if not c else 2*s
   if c:o+=[h+[l]]
   else:
    z=len(o);G(n,s,l,n[l],h+[l],o)
    if len(o)==z:o+=[h+[l]]
def V(b,s):
 c=[]
 for p in range(32):
  t=b[p]
  if t and(t>0)==(s>0):G(b,s,p,t,[p],c)
 if c:return c
 o=[]
 for p in range(32):
  t=b[p]
  if t and(t>0)==(s>0):
   for x in(K[p] if abs(t)==2 else B[p] if s>0 else W[p]):
    if not b[x]:o+=[[p,x]]
 return o
def Y(b,m):
 n=b[:];t=n[m[0]];n[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[z][0]-R[a][0])==2:n[M(a,z)]=0
 e=m[-1]
 if abs(t)==1 and R[e][0]==(7 if t>0 else 0):t=2 if t>0 else -2
 n[e]=t;return n
def E(b):
 s=m=n=0
 for p in range(32):
  t=b[p]
  if t:
   q=p if t>0 else 31-p;v=100 if abs(t)==1 else 130;w=I[q] if abs(t)==1 else Z[q];d=1 if t>0 else -1
   s+=d*(v+w);m+=d*v;n+=1
 return s+int(m*(24-n)/96)
N=0;G2=40000;T={};L={};H={}
def O(b,m,s,y,t=None):
 def k(v):
  z=0
  if t and v[0]==t[0] and v[-1]==t[1]:z+=1000
  for a,w in zip(v,v[1:]):
   if abs(R[w][0]-R[a][0])==2:
    x=b[M(a,w)];z+=abs(x)*10 if x else 0
  if abs(b[v[0]])==1 and R[v[-1]][0]==(7 if s>0 else 0):z+=50
  if y in L and L[y]==(v[0],v[-1]):z+=40
  return z+H.get((v[0],v[-1]),0)//16
 return sorted(m,key=k,reverse=True)
def Q(b,s,a,z,y):
 global N;N+=1;v=E(b)*s
 if v>=z:return z
 if v>a:a=v
 c=[]
 for p in range(32):
  t=b[p]
  if t and(t>0)==(s>0):G(b,s,p,t,[p],c)
 if not c:return a
 for m in O(b,c,s,y):
  x=-Q(Y(b,m),-s,-z,-a,y+1)
  if x>=z:return z
  if x>a:a=x
 return a
def X(b,s,d,a,z,y):
 global N;N+=1
 if N>G2:return 0
 if d<=0:return Q(b,s,a,z,y)
 k=(tuple(b),s,d);t=T.get(k);g=-1
 if t is not None:
  v,f,g,h=t
  if f==0 or(f==1 and v>=z)or(f==-1 and v<=a):return v
 m=V(b,s)
 if not m:return -100000+y
 m=O(b,m,s,y,(g,h) if g>=0 else None);e=-10**9;o=a;w=m[0]
 for i,v in enumerate(m):
  n=Y(b,v);q=len(v)==2 and abs(R[v[1]][0]-R[v[0]][0])==1;r=1 if i>2 and d>2 and q else 0
  if i==0:x=-X(n,-s,d-1,-z,-a,y+1)
  else:
   x=-X(n,-s,d-1-r,-a-1,-a,y+1)
   if a<x<z and N<=G2:x=-X(n,-s,d-1,-z,-a,y+1)
  if x>e:e=x;w=v
  if e>a:a=e
  if a>=z:
   if q:L[y]=(v[0],v[-1]);H[(v[0],v[-1])]=H.get((v[0],v[-1]),0)+d*d
   break
  if N>G2:break
 if N<=G2:T[k]=(e,1 if a>=z else -1 if e<=o else 0,w[0],w[-1])
 return e
def F(b,s):
 global N;N=0
 if len(T)>250000:T.clear()
 L.clear()
 m=V(b,s)
 if not m:return None,0
 if len(m)==1:return m[0],0
 e=m[0];r=0
 for d in range(1,11):
  a=-10**9;w=None;x=-10**9
  for v in O(b,m,s,0,(e[0],e[-1])):
   y=-X(Y(b,v),-s,d-1,-10**9,-a,1)
   if y>x:x=y;w=v
   if y>a:a=y
   if N>G2:break
  if N>G2:break
  if w is not None:e=w;r=d
 return e,r
def D(p):
 q=p.split();b=[]
 for c in q[0]:b.append({'.':0,'b':1,'B':2,'w':-1,'W':-2}[c])
 return b,1 if q[1]=='b' else -1
def P(a,d):
 r=u.Request(a,data=j.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(r,timeout=30) as z:return j.load(z)
def main():
 a=os.environ.get('MAKEFUN_ENV_URL','')
 if not a:return 2
 a=a.rstrip('/')
 while 1:
  g=P(a+'/game',{})
  if g.get('status')!='your_move':break
  b,s=D(g['position']);m,_=F(b,s)
  if m is None:P(a+'/resign',{'game':g['game']});continue
  P(a+'/move',{'game':g['game'],'move':''.join(A[x] for x in m)})
 return 0
if __name__=='__main__':sys.exit(main())
