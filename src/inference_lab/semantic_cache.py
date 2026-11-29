import math,re
def vec(s):
 d={};
 for w in re.findall(r'[a-z0-9]+',s.lower()):d[w]=d.get(w,0)+1
 return d
def similarity(a,b):
 a,b=vec(a),vec(b);dot=sum(v*b.get(k,0) for k,v in a.items());na=math.sqrt(sum(v*v for v in a.values()));nb=math.sqrt(sum(v*v for v in b.values()));return dot/(na*nb) if na*nb else 0
class Cache:
 def __init__(self,threshold=.9):self.t=threshold;self.rows=[]
 def put(self,q,a):self.rows.append((q,a))
 def get(self,q):
  hits=[(similarity(q,x),a) for x,a in self.rows];return max(hits)[1] if hits and max(hits)[0]>=self.t else None
