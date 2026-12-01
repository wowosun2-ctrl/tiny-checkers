import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
S=[-1]*128
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s*4+d]=x*4+(y>>1)
C=[-3,0,2,4,4,2,0,-3];PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);PM[s]=r*6+C[f]+(6 if r==0 else 2 if r==1 else 0);PK[s]=(14-abs(2*r-7)-abs(2*f-7))*2
V=175;M=100000;TT={};KI=[[0,0] for _ in range(128)];HI=[0]*2048;ND=0;LM=15000;CR=(15<<28,15)
class A(Exception):pass
def jp(fr,sq,kg,sd,oc,th,cp,pa,mv):
 a=0;lo,hi=(0,3) if kg else ((0,1) if sd==0 else (2,3))
 for d in range(lo,hi+1):
  ms=S[sq*4+d]
  if ms<0:continue
  ld=S[ms*4+d]
  if ld<0 or oc>>ld&1 or not th>>ms&1:continue
  a=1;c=cp|1<<ms
  if not kg and CR[sd]>>ld&1:mv.append((fr,ld,c,1,pa+(ld,)))
  else:jp(fr,ld,kg,sd,oc&~(1<<ms),th&~(1<<ms),c,pa+(ld,),mv)
 if not a and cp:mv.append((fr,sq,cp,0,pa))
def gn(um,uk,tm,tk,sd):
 oc=um|uk|tm|tk;th=tm|tk;mv=[];p=um|uk
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1;jp(s,s,uk>>s&1,sd,oc^b,th,0,(s,),mv)
 if mv:return mv
 p=um|uk
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1;kg=uk>>s&1;lo,hi=(0,3) if kg else ((0,1) if sd==0 else (2,3))
  for d in range(lo,hi+1):
   t=S[s*4+d]
   if t>=0 and not oc>>t&1:mv.append((s,t,0,1 if not kg and CR[sd]>>t&1 else 0,(s,t)))
 return mv
def dm(um,uk,tm,tk,sd,q,fr,to,cp,cw):
 if uk>>fr&1:uk=uk&~(1<<fr)|1<<to
 else:
  um&=~(1<<fr)
  if cw:uk|=1<<to
  else:um|=1<<to
 tm&=~cp;tk&=~cp
 return tm,tk,um,uk,1-sd,0 if cp else q+1
def ev(um,uk,tm,tk,sd):
 s=0
 for bb,t,bs,sg,us in ((um,PM,100,1,1),(uk,PK,V,1,1),(tm,PM,100,-1,0),(tk,PK,V,-1,0)):
  m=bb
  while m:
   b=m&-m;m^=b;i=b.bit_length()-1;s+=sg*(bs+t[i if us^sd else 31-i])
 n=(um|uk|tm|tk).bit_count();mt=(um.bit_count()-tm.bit_count())*100+(uk.bit_count()-tk.bit_count())*V
 return s+mt*(24-n)//96
def sr(um,uk,tm,tk,sd,q,d,al,be,pl):
 global ND
 ND+=1
 if ND>LM:raise A
 if q>=40:return 0
 k=um|uk<<32|tm<<64|tk<<96|sd<<128|q<<129;e=TT.get(k);tmv=None
 if e:
  tmv=e[3]
  if e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>=be:return e[2]
   if e[1]==2 and e[2]<=al:return e[2]
 mv=gn(um,uk,tm,tk,sd)
 if not mv:return -M+pl
 if d<=0:
  cp=[m for m in mv if m[2]]
  if not cp:return ev(um,uk,tm,tk,sd)
  mv=cp
 def sc(m):
  if tmv and m==tmv:return 2000000
  v=m[2].bit_count()*1000+(500 if m[3] else 0);kk=m[0]*32+m[1]
  if KI[pl][0]==kk or KI[pl][1]==kk:v+=5000
  return v+HI[sd*1024+kk]
 mv.sort(key=sc,reverse=True)
 bs=-M;bmv=None;oa=al
 for m in mv:
  fr,to,cp,cw,pa=m;a,b,c,w,ns,nq=dm(um,uk,tm,tk,sd,q,fr,to,cp,cw)
  v=-sr(a,b,c,w,ns,nq,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bmv=m
  if v>al:al=v
  if al>=be:
   kk=fr*32+to
   if not cp:
    if KI[pl][0]!=kk:KI[pl][1]=KI[pl][0];KI[pl][0]=kk
    HI[sd*1024+kk]+=d*d
   break
 TT[k]=(d,0 if oa<bs<be else 1 if bs>=be else 2,bs,bmv)
 return bs
def nm(s):return chr(97+(s&3)*2+((s>>2)&1))+str((s>>2)+1)
def ps(p):
 t=p.split();s=t[0];sd=0 if t[1]=='b' else 1;B=[0,0,0,0];MP={'b':0,'B':1,'w':2,'W':3}
 for i,ch in enumerate(s):
  if ch in MP:B[MP[ch]]|=1<<i
 o=sd*2
 return B[o],B[o+1],B[2-o],B[3-o],sd,int(t[2])
def po(pa,bo):
 q=R.Request(U+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q) as r:return json.load(r)
def ch(p):
 global ND
 um,uk,tm,tk,sd,q=ps(p)
 mv=gn(um,uk,tm,tk,sd)
 if len(mv)==1:return "".join(nm(s) for s in mv[0][4])
 bs=-M;bt=None;dp=1;ND=0
 while dp<=64:
  try:
   cb=None;cs=-M
   for m in mv:
    fr,to,cp,cw,pa=m;a,b,c,w,ns,nq=dm(um,uk,tm,tk,sd,q,fr,to,cp,cw)
    v=-sr(a,b,c,w,ns,nq,dp-1,-M,M,1)
    if v>cs:cs=v;cb=m
   bt=cb;bs=cs
  except A:break
  if abs(bs)>=M-1000:break
  dp+=1
 return "".join(nm(s) for s in bt[4])
if __name__=="__main__":
 while True:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=po("/move",{"game":g["game"],"move":ch(g["position"])})
