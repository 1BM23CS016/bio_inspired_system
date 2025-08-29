import random

def objective_function(x):
    return -x**2 + 10*x + 5

POP_SIZE = 10
MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.8
GENERATIONS = 10
X_MIN, X_MAX = 0, 10

population = [random.uniform(X_MIN, X_MAX) for _ in range(POP_SIZE)]

best_solution = None
best_fitness = -float('inf')

for gen in range(GENERATIONS):
    fitnesses = [objective_function(ind) for ind in population]

    current_best_idx = max(range(len(fitnesses)), key=lambda i: fitnesses[i])
    if fitnesses[current_best_idx] > best_fitness:
        best_fitness = fitnesses[current_best_idx]
        best_solution = population[current_best_idx]

    print(f"Generation {gen+1}: Best fitness = {best_fitness:.4f}, Best solution = {best_solution:.4f}")

    selected_parents = []
    for _ in range(POP_SIZE):
        i1, i2 = random.sample(range(POP_SIZE), 2)
        if fitnesses[i1] > fitnesses[i2]:
            selected_parents.append(population[i1])
        else:
            selected_parents.append(population[i2])

    next_population = []
    for i in range(0, POP_SIZE, 2):
        parent1 = selected_parents[i]
        parent2 = selected_parents[i+1] if i+1 < POP_SIZE else selected_parents[i]

        if random.random() < CROSSOVER_RATE:
            child1 = child2 = (parent1 + parent2) / 2
        else:
            child1, child2 = parent1, parent2

        if random.random() < MUTATION_RATE:
            child1 += random.gauss(0, 0.5)
        if random.random() < MUTATION_RATE:
            child2 += random.gauss(0, 0.5)

        child1 = max(X_MIN, min(X_MAX, child1))
        child2 = max(X_MIN, min(X_MAX, child2))

        next_population.append(child1)
        if len(next_population) < POP_SIZE:
            next_population.append(child2)

    population = next_population

print("\n--- Finished ---")
print(f"Best solution found: x = {best_solution:.4f}")
print(f"Maximum function value: f(x) = {best_fitness:.4f}")
