import json
from kappa import lock
if __name__=='__main__':
    S=json.load(open('small.json'))
    r=lock(34,55,0.01,S['21/34@0.01']['mid'],S['13/21@0.01']['mid'])
    json.dump(r,open('l55.json','w'),indent=1)
