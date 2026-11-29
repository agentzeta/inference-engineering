def balanced_route(scores,loads,capacity):
 choices=sorted(range(len(scores)),key=lambda i:(-(scores[i]-.05*loads[i]),loads[i],i))
 for i in choices:
  if loads[i]<capacity:return i
 raise RuntimeError('all experts full')
