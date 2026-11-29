import unittest,sys;sys.path.insert(0,'src')
from inference_lab.kv_cache import TieredCache
from inference_lab.grammar import decode_json
from inference_lab.router import complexity_route
from inference_lab.semantic_cache import Cache
from inference_lab.autoscaler import desired_replicas
from inference_lab.quantize import int4_symmetric,dequantize
from inference_lab.speculative import verify
from inference_lab.edge import infer
class T(unittest.TestCase):
 def test_kv(self):c=TieredCache(1,1);[c.put(str(i),i) for i in range(3)];self.assertEqual(c.get('0'),0)
 def test_json(self):self.assertEqual(decode_json(['{"a":1}'])['a'],1)
 def test_router(self):self.assertEqual(complexity_route('prove and compare this long mathematical statement')['route'],'large')
 def test_cache(self):c=Cache(.8);c.put('hello world','x');self.assertEqual(c.get('hello world'),'x')
 def test_scale(self):self.assertEqual(desired_replicas(401,100,2),3)
 def test_quant(self):q,s=int4_symmetric([-1,0,1]);self.assertLess(max(abs(a-b) for a,b in zip([-1,0,1],dequantize(q,s))),.2)
 def test_spec(self):self.assertEqual(verify(['a','x'],lambda x:'a' if not x else 'b',[])[1],1)
 def test_edge(self):self.assertEqual(infer(lambda x:1/0,lambda x:'ok','p')['backend'],'local')
if __name__=='__main__':unittest.main()
