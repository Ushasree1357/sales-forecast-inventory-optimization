import numpy as np

def pso():
    particles = np.random.randint(50, 300, 10)
    best = particles[0]

    for _ in range(20):
        for p in particles:
            if abs(p - 150) < abs(best - 150):
                best = p

    return int(best)