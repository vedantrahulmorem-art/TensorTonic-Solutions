import numpy as np

def entropy_node(y: list[int]) -> float:
    v,c=np.unique(y,return_counts=True)
    p=c/len(y)
    entropy=-np.sum(p*np.log2(p))
    return float(entropy)
    