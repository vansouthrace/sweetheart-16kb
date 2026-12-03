import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
f=sorted(x for x in os.listdir('/input')if x.endswith('.in'))[0]
d=json.load(open('/input/'+f,encoding='utf-8'))
n=d['name'];m=d['message']
s={w.lower()for w in W(m)if len(w)>2}
R=[]
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if s&{w.lower()for w in W(t)if len(w)>2}:
   for w in W(t):
    if w[0].isupper()and w!='I'and w not in R:R.append(w)
N=[w for w in W(m)if w[0].isupper()and w!='I']
r=[];c=''
for w in N:
 if len(c)+len(w)+1>100:
  if c:r.append(c)
  c=w
 else:c=c+' '+w if c else w
if c:r.append(c)
j=', '.join(R);w=M[d['mood']]
p=f"{n}, {w}! my sweetheart, I remember {j}."if R else f"{n}, {w}! my sweetheart, tell me more."
if len(p)>400:p=f"{n}, {w}! sweetheart {j}."
if len(p)>400:p=f"{n}, {w}! {j}."
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':p,'remember':r},ensure_ascii=False)+'\n')
