import numpy as np

def fitness(x):
    return -(x - 150)**2 + 10000

def genetic_algorithm():
    population = np.random.randint(50, 300, 10)

    for _ in range(20):
        fitness_values = [fitness(x) for x in population]
        parents = population[np.argsort(fitness_values)[-2:]]

        child = int(np.mean(parents))
        population = np.append(population, child)

    best = max(population, key=fitness)
    return int(best)