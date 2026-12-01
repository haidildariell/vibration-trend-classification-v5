import json,os
M=lambda a:sorted(a)[len(a)//2]
def S(t,v):
 s=sorted(v);z=list(zip(s,s[1:]));R=lambda p:p[1]/p[0];p=max(z[:len(z)*4//5],key=R)
 if R(p)<1.5:p=max(z,key=R)
 th=p[0]if R(p)>1.5 and p[0]*4<s[-1]else 0
 A=[p for p in zip(t,v)if p[1]>th]
 if len(A)<15 or A[-1][0]-A[0][0]<14:return"insufficient_data",None
 t,v=zip(*A);n=len(v)
 if n>400:w=n//400+1;t=t[::w];v=v[::w];n=len(v)
 bk=-1;bc=1.24
 for k in range(6,n-6):
  if t[k-1]-t[0]<10 or t[-1]-t[k]<14:continue
  a=M(v[:k]);u=v[k:];c=M(u)/a;w=v[k+10:]
  if w and M(v[k:k+10])>1.5*a and M(w)<1.45*a:
   for j in range(k,k+10):
    if v[j]>1.5*a:return"spike_recovery",t[j]
  if c>bc:bc=c;bk=k
 if bk>=0:
  u=v[bk:];a=M(v[:bk]);o=t[bk];q=len(u)//3;lv=(a+M(u))/2;j=max(6,bk-25)
  while j<n-6 and M(v[j:j+6])<lv:j+=1
  o=t[j]
  if M(u[2*q:])/M(u[:q])>1.45:
   for j in range(bk):
    if M(v[j:j+10])>1.25*a:o=t[j];break
   return"sustained_rise",o
  return"step_stable",o
 for m in range(2,6):
  b=M(v[:-m])
  if min(v[-m:])>1.3*b>v[-m-1] and t[-1]-(t[-m-1]+t[-m])/2<7:return"insufficient_data",None
 return"no_change",None
I=os.getenv("MAKEFUN_INPUT_DIR","/input");O=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
for f in os.listdir(I):
 if f[-3:]==".in":
  d=json.load(open(I+"/"+f));L,X=S(*d.values())
  open(O+"/"+f[:-2]+"out","w").write(json.dumps({"label":L,"onset_time":X}))
