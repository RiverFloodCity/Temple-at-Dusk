import sys,json
for z in sys.argv[1:]:
 f=json.load(open('plans/'+('S' if z.isdigit() else '')+z+'.json'))
 print(z,f['end'])
 for k,(p,q,l,y) in f['views'].items():
  if not any(x in k for x in ['Audition','NW','sighting']):print(k,*(tuple(round(a,2) for a in i) for i in (p,q)),l,y)
