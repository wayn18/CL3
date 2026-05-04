import random
from deap import base, creator, tools, algorithms

# -------------------------------
# 1. Define Fitness and Individual
# -------------------------------
creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Individual", list, fitness=creator.FitnessMax)

# -------------------------------
# 2. Toolbox Setup
# -------------------------------
toolbox = base.Toolbox()

# Each gene = random number (0 or 1)
toolbox.register("attr_bool", random.randint, 0, 1)

# Individual = list of 5 genes
toolbox.register("individual", tools.initRepeat, creator.Individual, toolbox.attr_bool, n=5)

# Population = list of individuals
toolbox.register("population", tools.initRepeat, list, toolbox.individual)

# -------------------------------
# 3. Fitness Function
# -------------------------------
def evaluate(individual):
    return sum(individual),  # comma is important (tuple)

toolbox.register("evaluate", evaluate)

# -------------------------------
# 4. Genetic Operators
# -------------------------------
toolbox.register("mate", tools.cxTwoPoint)
toolbox.register("mutate", tools.mutFlipBit, indpb=0.2)
toolbox.register("select", tools.selTournament, tournsize=3)

# -------------------------------
# 5. Main Algorithm
# -------------------------------
def main():
    population = toolbox.population(n=6)

    print("Initial Population:")
    for ind in population:
        print(ind)

    # Run Genetic Algorithm
    algorithms.eaSimple(population, toolbox,
                        cxpb=0.5,   # crossover probability
                        mutpb=0.2,  # mutation probability
                        ngen=5,     # number of generations
                        verbose=False)

    print("\nFinal Population:")
    for ind in population:
        print(ind, "Fitness:", ind.fitness.values)

    # Best individual
    best = tools.selBest(population, 1)[0]
    print("\nBest Individual:", best)
    print("Best Fitness:", best.fitness.values)

# Run
main()