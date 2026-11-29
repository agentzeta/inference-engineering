class TieredCache:
 def __init__(self,gpu=2,cpu=4):self.limits={'gpu':gpu,'cpu':cpu};self.tiers={'gpu':{},'cpu':{},'nvme':{}};self.tick=0
 def put(self,key,value):self.tick+=1;self.tiers['gpu'][key]=(value,self.tick);self._rebalance()
 def get(self,key):
  for tier in ('gpu','cpu','nvme'):
   if key in self.tiers[tier]:v,_=self.tiers[tier].pop(key);self.put(key,v);return v
  raise KeyError(key)
 def _rebalance(self):
  for a,b in [('gpu','cpu'),('cpu','nvme')]:
   while len(self.tiers[a])>self.limits[a]:k=min(self.tiers[a],key=lambda x:self.tiers[a][x][1]);self.tiers[b][k]=self.tiers[a].pop(k)
