import json
def decode_json(tokens):
 text=''.join(tokens);obj=json.loads(text)
 if not isinstance(obj,dict):raise ValueError('object required')
 return obj
