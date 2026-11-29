def schedule(requests,prefill_workers,decode_workers):
 return [{'id':r['id'],'prefill':i%prefill_workers,'decode':i%decode_workers} for i,r in enumerate(requests)]
