import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
  x=np.array(x,dtype=float)
  p=np.array(p,dtype=float)
  r=x*p
  result=0
  for i in range(len(r)):
      result=result+r[i]
  return result