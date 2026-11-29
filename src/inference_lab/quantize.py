def int4_symmetric(values):
 m=max((abs(x) for x in values),default=0);scale=m/7 if m else 1.;q=[max(-8,min(7,round(x/scale))) for x in values];return q,scale
def dequantize(q,scale):return [x*scale for x in q]
