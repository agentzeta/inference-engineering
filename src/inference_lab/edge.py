def infer(cloud,local,prompt):
 try:return {'backend':'cloud','result':cloud(prompt)}
 except Exception:return {'backend':'local','result':local(prompt)}
