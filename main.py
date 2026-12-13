import os;c,=os.listdir('/input');f=iter(open('/input/'+c).read().split());y=open('/output/'+c,'w')
for _ in range(int(next(f))):
 n,h=int(next(f)),int(next(f))+1;e=' '*h+' '.join(next(f)for _ in range(n))+' '*h;r=[e.find('S')];s={r[0]:0}
 for i in r:
  for a in i+1,i-1,i+h,i-h:
   if e[a]>'#'and a not in s:s[a]=s[i]+1;r+=[a]
 print(s.get(e.find('E'),-1),file=y)
