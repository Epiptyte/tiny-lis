from glob import*;from bisect import*;f,=glob('/input/*');a=map(int,open(f).read().split()[1:]);w=open(f.replace('in','out'),'w')
for n in a:
 d=[]
 for x in map(next,[a]*n):j=bisect_left(d,x);d[j:j+1]=[x]
 print(len(d),file=w)