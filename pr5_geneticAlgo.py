import random

# Fitness function (maximize x^2)
def fitness(x):
    return x * x

# Generate initial population
def create_population(size):
    return [random.randint(0, 31) for _ in range(size)]  # values from 0 to 31

# Selection (choose best 2)
def selection(population):
    population = sorted(population, key=lambda x: fitness(x), reverse=True)
    return population[:2]

# Crossover (single point)
def crossover(parent1, parent2):
    # Convert to binary (5 bits)
    p1 = format(parent1, '05b')
    p2 = format(parent2, '05b')

    point = random.randint(1, 3)

    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]

    return int(child1, 2), int(child2, 2)

# Mutation
def mutation(x):
    x_bin = list(format(x, '05b'))
    index = random.randint(0, 4)

    # Flip bit
    x_bin[index] = '1' if x_bin[index] == '0' else '0'

    return int(''.join(x_bin), 2)

# Genetic Algorithm
def genetic_algorithm():
    population = create_population(6)

    print("Initial Population:", population)

    for generation in range(5):
        print(f"\nGeneration {generation + 1}")

        # Selection
        parent1, parent2 = selection(population)
        print("Selected Parents:", parent1, parent2)

        # Crossover
        child1, child2 = crossover(parent1, parent2)
        print("Children after Crossover:", child1, child2)

        # Mutation
        child1 = mutation(child1)
        child2 = mutation(child2)
        print("Children after Mutation:", child1, child2)

        # New population
        population = [parent1, parent2, child1, child2] + create_population(2)
        print("New Population:", population)

    # Final best solution
    best = max(population, key=lambda x: fitness(x))
    print("\nBest Solution:", best)
    print("Best Fitness:", fitness(best))


# Run GA
genetic_algorithm()