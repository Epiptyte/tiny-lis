import os;from bisect import*;f=os.listdir('/input')[0];a=[*map(int,open('/input/'+f).read().split())];p=1;w=open('/output/'+f[:-2]+'out','w')
while p<len(a):
 n=a[p];p+=1;d=[]
 for x in a[p:p+n]:j=bisect_left(d,x);d[j:j+1]=x,
 p+=n;print(len(d),file=w)
