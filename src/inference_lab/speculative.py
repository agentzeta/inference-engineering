def verify(draft,target_next,prefix):
 out=list(prefix);accepted=0
 for token in draft:
  expected=target_next(out)
  if token!=expected:out.append(expected);return out,accepted
  out.append(token);accepted+=1
 return out,accepted
