import numpy as np

def aco():
    ants = np.random.randint(50, 300, 10)
    best = min(ants, key=lambda x: abs(x - 150))
    return int(best)