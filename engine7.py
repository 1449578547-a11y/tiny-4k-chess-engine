import os,json,random,urllib.request as U
EU=os.getenv('MAKEFUN_ENV_URL')
random.seed(987654321)
Z=[[random.getrandbits(64)for _ in range(128)]for _ in range(13)]
ZS=random.getrandbits(64);ZC=[random.getrandbits(64)for _ in range(16)];ZE=[random.getrandbits(64)for _ in range(128)]
def P(p,d):return json.load(U.urlopen(EU+p,json.dumps(d).encode()))
V=[0,100,320,330,500,900,0]
D8=[-17,-15,15,17,-16,-1,1,16];ND=[-33,-31,-18,-14,14,18,31,33]
DS=[ND,D8[:4],D8[4:],D8,D8]
CR=[13,15,15,15,12,15,15,14]+[15]*104+[7,15,15,15,3,15,15,11]+[15]*8
CS=[(1,4,6,(5,6),(4,5,6)),(2,4,2,(1,2,3),(2,3,4)),(4,116,118,(117,118),(116,117,118)),(8,116,114,(113,114,115),(114,115,116))]
def X(s):return[(ord(s[i//8*4+min(i&7,7-i&7)])-60)*5 for i in range(64)]
PS=[0,X("<<<<=>>9=;:<<<<@==>A>>@BFFFF<<<<"),X("68888:<<8<>C8=CD8<CC8=>=8:<<68::"),X("8::::<<<:<=>:=:>:<>>:>>>:<<<8:::"),X("<<=><<=><<=><<=><<=><<=>@@AA<<=="),X(":;<<;<=<<==><=>?<==>;<==;;<<:;<<"),X("=?@;=>?:988765544332322121102110")]
KEG=X("68:<8;=>:=CD<>DA<>DA:=CD8;=>68:<")
SQ=[i for i in range(128)if not i&136]
CV=[[0]*128 for _ in range(13)]
for p in range(1,6):
 for i in SQ:CV[p+6][i]=V[p]+PS[p][i-(i>>4)*8];CV[6-p][i^112]=-CV[p+6][i]
FM=[0]*8
for f in range(8):FM[f]=sum(1<<(r*8+f) for r in range(8))
PM=[[],[]];PP=[0,0,15,25,40,65,100,0]
for s in range(64):
 f=s&7;r=s>>3;m=[0,0]
 for df in(-1,0,1):
  ff=f+df
  if 0<=ff<8:
   for rr in range(r+1,8):m[0]|=1<<(rr*8+ff)
   for rr in range(r):m[1]|=1<<(rr*8+ff)
 PM[0]+=[m[0]];PM[1]+=[m[1]]
def BT(i):return 1<<(i-(i>>4)*8)
B=[6]*128;S=1;C=0;E=-1;K=[0,0];TT={};US=[];N=0;SC=0;CAP=60000
PB=[0,0];RB=[0,0];BB=[0,0];H=0;PHC={}
KL=[[0,0]for _ in range(512)];HH={};CNT=[0,0]
def atk(s,by,B=B):
 for o in(15,17):
  if not(s-o*by)&136 and B[s-o*by]==by+6:return 1
 for d in ND:
  if not(s+d)&136 and B[s+d]==2*by+6:return 1
 for k,d in enumerate(D8):
  t=s+d
  while not t&136:
   p=B[t]-6
   if p:
    if p==5*by or p==by*(3+(k>3))or(p==6*by and t==s+d):return 1
    break
   t+=d
 return 0
def gen(c,B=B):
 ms=[];ap=ms.append
 for i in SQ:
  p=B[i]-6
  if p*S<=0:continue
  t=abs(p)
  if t==1:
   d=16*S;tg=[]
   for dd in(d-1,d+1):
    j=i+dd
    if not j&136 and((B[j]-6)*S<0 or j==E):tg+=[j]
   j=i+d
   if B[j]==6:
    if not c or j<8 or j>111:tg+=[j]
    if not c and i>>4==(7-5*S)//2 and B[i+2*d]==6:ap(i|(i+2*d)<<7)
   for j in tg:
    if j<8 or j>111:
     for pr in(5,4,3,2):ap(i|j<<7|pr<<14)
    else:ap(i|j<<7)
  else:
   for d in DS[t-2]:
    j=i+d
    while not j&136:
     q=B[j]-6
     if q:
      if q*S<0:ap(i|j<<7)
      break
     if not c:ap(i|j<<7)
     if t//3!=1:break
     j+=d
   if t==6 and not c:
    for bt,f,u,e,w in CS:
     if i==f and C&bt and all(B[x]==6 for x in e)and all(not atk(x,-S)for x in w):ap(f|u<<7)
 return ms
def mk(m,B=B):
 global S,C,E,SC,US,H
 f=m&127;t=m>>7&127;pr=m>>14;p=B[f]-6;v=B[t]-6;cs=t
 if p*p==1 and t==E and not v:cs=t-16*S;v=B[cs]-6
 C0=C;E0=E
 H ^= ZS ^ Z[B[f]][f] ^ Z[S*pr+6 if pr else p+6][t]
 if v:H ^= Z[B[cs]][cs]
 if E0>=0:H ^= ZE[E0]
 if p*p==36 and abs(t-f)==2:
  rf,rt=(t+1,t-1)if t&7==6 else(t-2,t+1);H ^= Z[B[rf]][rf]^Z[B[rf]][rt]
 ci=S<0;tp=abs(p)
 if tp==1:
  PB[ci]^=BT(f)
  if pr:
   if pr==4:RB[ci]^=BT(t)
   elif pr==3:BB[ci]^=BT(t)
  else:PB[ci]^=BT(t)
 elif tp==4:RB[ci]^=BT(f)|BT(t)
 elif tp==3:BB[ci]^=BT(f)|BT(t)
 if v:
  tv=abs(v);ei=v<0
  if tv==1:PB[ei]^=BT(cs)
  elif tv==4:RB[ei]^=BT(cs)
  elif tv==3:BB[ei]^=BT(cs)
 if tp==6 and abs(t-f)==2:
  rf,rt=(t+1,t-1)if t&7==6 else(t-2,t+1);RB[ci]^=BT(rf)|BT(rt)
 US+=[(m,v,C,E,cs,SC,CNT[0],CNT[1])]
 SC+=CV[S*pr+6 if pr else B[f]][t]-CV[B[f]][f]
 if v:
  SC-=CV[B[cs]][cs];B[cs]=6
  if v*v>1:CNT[(1+S)//2]-=1
 if pr:CNT[(1-S)//2]+=1
 E=-1;B[f]=6;B[t]=S*pr+6 if pr else p+6
 if p*p==36:
  K[S<0]=t
  if abs(t-f)==2:rf,rt=(t+1,t-1)if t&7==6 else(t-2,t+1);r=B[rf];B[rf]=6;B[rt]=r;SC+=CV[r][rt]-CV[r][rf]
 C&=CR[f]&CR[t]
 H ^= ZC[C0]^ZC[C]
 if p*p==1 and abs(t-f)==32:E=(f+t)//2
 if E>=0:H ^= ZE[E]
 S=-S
 PHC[H]=PHC.get(H,0)+1
def unmk(B=B):
 global S,C,E,SC,H
 m=US[-1][0];f=m&127;t=m>>7&127;pr=m>>14;v=US[-1][1];cs=US[-1][4]
 PHC[H]=PHC.get(H,0)-1
 H ^= ZS ^ Z[B[t]][t] ^ Z[6-S if pr else B[t]][f]
 if v:H ^= Z[v+6][cs]
 if abs(B[t]-6)==6 and abs(t-f)==2:
  rf,rt=(t+1,t-1)if t&7==6 else(t-2,t+1);H ^= Z[B[rt]][rt]^Z[B[rt]][rf]
 Cp=C;Ep=E
 m,v,C,E,cs,SC,CNT[0],CNT[1]=US.pop();S=-S
 H ^= ZC[Cp]^ZC[C]
 if Ep>=0:H ^= ZE[Ep]
 if E>=0:H ^= ZE[E]
 ci=S<0
 if pr:
  PB[ci]^=BT(f)
  if pr==4:RB[ci]^=BT(t)
  elif pr==3:BB[ci]^=BT(t)
 else:
  tp=abs(B[t]-6)
  if tp==1:PB[ci]^=BT(f)|BT(t)
  elif tp==4:RB[ci]^=BT(f)|BT(t)
  elif tp==3:BB[ci]^=BT(f)|BT(t)
 if v:
  tv=abs(v);ei=v<0
  if tv==1:PB[ei]^=BT(cs)
  elif tv==4:RB[ei]^=BT(cs)
  elif tv==3:BB[ei]^=BT(cs)
 B[f]=S+6 if pr else B[t];B[t]=6
 if v:B[cs]=v+6
 if B[f]in(0,12):
  K[S<0]=f
  if abs(t-f)==2:rf,rt=(t+1,t-1)if t&7==6 else(t-2,t+1);r=B[rt];B[rt]=6;B[rf]=r;RB[ci]^=BT(rf)|BT(rt)
def sr(d,a,b,ply,B=B):
 global N,S,E,H
 N+=1
 if N>CAP:raise EOFError
 if ply and PHC.get(H,0)>1:return 0
 ic=atk(K[S<0],-S);q=0
 if d<=0:
  if ic:d=1
  else:
   q=1
   ph=CNT[0]+CNT[1]
   if ph>14:ph=14
   i0=K[0];a0=i0-(i0>>4)*8;i1=K[1];j1=i1^112;a1=j1-(j1>>4)*8
   ev=SC+(ph*PS[6][a0]+(14-ph)*KEG[a0]-ph*PS[6][a1]-(14-ph)*KEG[a1])//14
   ev+=30*((bin(BB[0]).count('1')>1)-(bin(BB[1]).count('1')>1))
   z=PB[0]
   while z:
    w=z&-z;s=w.bit_length()-1
    if not PB[1]&PM[0][s]:ev+=PP[s>>3]
    z^=w
   z=PB[1]
   while z:
    w=z&-z;s=w.bit_length()-1
    if not PB[0]&PM[1][s]:ev-=PP[7-(s>>3)]
    z^=w
   z=RB[0]
   while z:
    w=z&-z;s=w.bit_length()-1;fl=FM[s&7]
    if not PB[0]&fl:ev+=10+10*(not PB[1]&fl)
    z^=w
   z=RB[1]
   while z:
    w=z&-z;s=w.bit_length()-1;fl=FM[s&7]
    if not PB[1]&fl:ev-=10+10*(not PB[0]&fl)
    z^=w
   st=ev*S
   if st>=b:return st
   if st>a:a=st
 elif ic:d+=1
 tm=0
 if not q:
  k=H;tt=TT.get(k)
  if tt:
   tm=tt[3]
   if tt[0]>=d and(0==tt[2]or tt[2]==1 and tt[1]>=b or tt[2]==2 and tt[1]<=a):return tt[1]
  if d>=3 and not ic and CNT[(1-S)//2]and SC*S>=b and b<90000:
   e0=E;S=-S;E=-1;H ^= ZS
   if e0>=0:H ^= ZE[e0]
   v=-sr(d-3,-b,-b+1,ply+1)
   S=-S;E=e0;H ^= ZS
   if e0>=0:H ^= ZE[e0]
   if v>=b:return b
 best=-1e9;bm=0;o=[];a0=a;kk=KL[ply&511]
 for m in gen(q):
  f=m&127;v=B[m>>7&127]-6
  if m==tm:o+=[(200000<<18)|m]
  elif v:o+=[((100000+V[abs(v)]*16-abs(B[f]-6))<<18)|m]
  elif m==kk[0]:o+=[(90000<<18)|(1<<36)|m]
  elif m==kk[1]:o+=[(80000<<18)|(1<<36)|m]
  else:o+=[((1+min(HH.get(m,0),79000))<<18)|(1<<36)|m]
 o.sort()
 cnt=0
 for x in o[::-1]:
  m=x&262143
  if q:
   w=B[m>>7&127]-6
   if w and not(m>>14)and st+V[abs(w)]+175<a:continue
  mk(m)
  if atk(K[S>0],S):unmk();continue
  if q or cnt==0:v=-sr(d-1,-b,-a,ply+1)
  else:
   r=d>=3 and not ic and x&(1<<36)and((x>>18)&262143)<80000 and cnt>=2
   v=-sr(d-2 if r else d-1,-a-1,-a,ply+1)
   if r and v>a:v=-sr(d-1,-a-1,-a,ply+1)
   if a<v<b:v=-sr(d-1,-b,-a,ply+1)
  unmk();cnt+=1
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:
   if x&(1<<36)and((x>>18)&262143)<80000:
    if m!=kk[0]:kk[1]=kk[0];kk[0]=m
    HH[m]=HH.get(m,0)+d*d
   break
 if q:return a
 if best==-1e9:return-100000+ply if ic else 0
 TT[k]=(d,best,2*(best<=a0)or best>=b,bm)
 return best
def root(st):
 global S,C,E,N,SC
 def pz(fn):
  global S,C,E,SC,H,PHC
  B[:]=[6]*128;pt=fn.split();sq=112;SC=0;CNT[0]=CNT[1]=0;PB[:]=[0,0];RB[:]=[0,0];BB[:]=[0,0];H=0;PHC={}
  for ch in pt[0]:
   if ch=='/':sq-=24
   elif ch.isdigit():sq+=int(ch)
   else:
    p=' pnbrqk'.index(ch.lower())*(1-2*ch.islower())
    B[sq]=p+6;SC+=CV[p+6][sq];H ^= Z[p+6][sq]
    if abs(p)==6:K[p<0]=sq
    elif 1<abs(p)<6:CNT[p<0]+=1
    if abs(p)==1:PB[p<0]|=BT(sq)
    elif abs(p)==4:RB[p<0]|=BT(sq)
    elif abs(p)==3:BB[p<0]|=BT(sq)
    sq+=1
  S=1-(pt[1]=='b')*2;C=sum(1<<'KQkq'.index(ch)for ch in pt[2]if ch in'KQkq');E=-1
  if pt[3]!='-':E=(int(pt[3][1])-1)*16+ord(pt[3][0])-97
  H ^= ZC[C]
  if S<0:H ^= ZS
  if E>=0:H ^= ZE[E]
 HC={}
 gm=st.get('moves');sf=st.get('start_fen')
 if gm and sf:
  pz(sf);HC[H]=1
  for u in gm:
   for m in gen(0):
    if chr(97+(m&7))+str((m>>4&7)+1)+chr(97+(m>>7&7))+str((m>>11&7)+1)+('nbrq'[(m>>14)-2]if m>>14 else'')!=u:continue
    mk(m)
    if atk(K[S>0],S):unmk();continue
    break
   k=H;HC[k]=HC.get(k,0)+1
 pz(st['fen']);PHC[H]=1
 L=[]
 for m in gen(0):
  mk(m)
  if not atk(K[S>0],S):L+=[m]
  unmk()
 TT.clear();cb=L[0];ds={}
 for d in range(80):
  N=0;cs={}
  try:
   a=-1e9
   for m in L:
    mk(m);v=-sr(d-1,-1e9,-a,1);unmk()
    cs[m]=v
    if v>a:a=v;cb=m
   L.remove(cb);L.insert(0,cb);ds=cs
  except EOFError:break
 if ds:
  mk(cb);k0=H;unmk();c0=HC.get(k0,0)
  if c0>=2 or(c0>=1 and a>50):
   alt=0;av=-1e9
   for m2,v2 in ds.items():
    if m2==cb:continue
    mk(m2);k2=H;unmk()
    if HC.get(k2,0)>=2:continue
    if v2>av:av=v2;alt=m2
   if alt and(c0>=2 and av>-100 or av>=a-50):cb=alt
 return cb
if EU:
 st={}
 while st.get('status')!='done':
  if st.get('status')!='your_move':st=P('/game',{});continue
  lm=st['legal_moves']
  try:
   m=root(st);mv=chr(97+(m&7))+str((m>>4&7)+1)+chr(97+(m>>7&7))+str((m>>11&7)+1)+('nbrq'[(m>>14)-2]if m>>14 else'')
   if mv not in lm:mv=lm[0]
  except:mv=lm[0]
  st=P('/move',{'game':st['game'],'move':mv})
