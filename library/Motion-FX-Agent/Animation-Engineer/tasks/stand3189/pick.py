from now import F, NOW
for cart in [(35,-33),(34,-31),(33,-31),(37,-35)]:
  best=[]
  for fx in range(44,58):
    for fz in range(-44,-14):
      pos=dict(NOW); pos["dealerCart"]=cart; pos["feedbackStand"]=(fx,fz)
      bad,G=F.check(pos)
      if bad: continue
      g=G["feedbackStand"]
      m=min(F.poly_dist(g["poly"],G[o]["poly"]) for o in G if o!="feedbackStand")
      e=min(F.poly_dist(g["poly"],ep) for _,ep in F.EDGE)
      best.append((round(min(m,e*2),2),round(m,2),round(e,2),fx,fz))
  best.sort(reverse=True); print(cart,best[:5])
