import wide,json
out=wide.simulate(15,32,0.01,0.01,80,wide.INIT_RING(3),False,'nd',1)
json.dump(out,open('nd.json','w'))
