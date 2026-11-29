def complexity_route(prompt,threshold=12):
 score=len(prompt.split())+3*sum(prompt.lower().count(x) for x in ('prove','compare','derive','analyze'))
 return {'route':'large' if score>=threshold else 'small','score':score}
