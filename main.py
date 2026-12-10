import glob,bisect
f,=glob.glob('/input/*')
a=map(int,open(f).read().split()).__next__
o=open(f.replace('in','out'),'w')
for _ in' '*a():
 d=[]
 for _ in[0]*a():x=a();j=bisect.bisect(d,x-1);d[j:j+1]=x,
 print(len(d),file=o)