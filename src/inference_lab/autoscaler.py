def desired_replicas(pending_tokens,tokens_per_second=100,max_wait_seconds=2,min_replicas=0,max_replicas=32):
 if min(pending_tokens,tokens_per_second,max_wait_seconds)<0 or tokens_per_second<=0 or max_wait_seconds<=0:raise ValueError('positive capacity required')
 import math;return max(min_replicas,min(max_replicas,math.ceil(pending_tokens/(tokens_per_second*max_wait_seconds))))
