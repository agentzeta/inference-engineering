import time,statistics
def run(fn,items,warmup=1):
 for x in items[:warmup]:fn(x)
 xs=[]
 for x in items:t=time.perf_counter();fn(x);xs.append(time.perf_counter()-t)
 return {'n':len(xs),'median_s':statistics.median(xs) if xs else None,'raw_s':xs}
