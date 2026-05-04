import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import random

# Load dataset
data = load_iris()
X = data.data
y = data.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# Initialize population (antibodies = different k values for KNN)
def initialize_population(size):
    return [random.randint(1, 10) for _ in range(size)]

# Fitness function (accuracy)
def fitness(k):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    return accuracy_score(y_test, predictions)

# Selection (best antibodies)
def selection(population):
    population = sorted(population, key=lambda x: fitness(x), reverse=True)
    return population[:3]

# Cloning
def cloning(selected):
    clones = []
    for antibody in selected:
        clones.extend([antibody] * 3)  # 3 clones each
    return clones

# Mutation (slight change in k)
def mutation(clones):
    mutated = []
    for k in clones:
        if random.random() < 0.5:
            k = k + random.choice([-1, 1])
            k = max(1, min(10, k))  # keep in range
        mutated.append(k)
    return mutated

# Replace worst with new ones
def replacement(population, new_clones):
    combined = population + new_clones
    combined = sorted(combined, key=lambda x: fitness(x), reverse=True)
    return combined[:6]

# CSA Algorithm
def clonal_selection():
    population = initialize_population(6)
    print("Initial Population:", population)

    for generation in range(5):
        print(f"\nGeneration {generation+1}")

        # Selection
        selected = selection(population)
        print("Selected (Best):", selected)

        # Cloning
        clones = cloning(selected)
        print("Clones:", clones)

        # Mutation
        mutated = mutation(clones)
        print("Mutated Clones:", mutated)

        # Replacement
        population = replacement(population, mutated)
        print("New Population:", population)

    # Best solution
    best = max(population, key=lambda x: fitness(x))
    print("\nBest k value:", best)
    print("Best Accuracy:", fitness(best))

# Run
clonal_selection()