import numpy as np
import random
import matplotlib.pyplot as plt

# -------------------------------
# 1. Define Cities (coordinates)
# -------------------------------
cities = np.array([
    [0, 0], [1, 5], [5, 2], [6, 6], [8, 3]
])

n_cities = len(cities)

# -------------------------------
# 2. Distance Matrix
# -------------------------------
def distance_matrix(cities):
    n = len(cities)
    dist = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            dist[i][j] = np.linalg.norm(cities[i] - cities[j])
    return dist

dist_matrix = distance_matrix(cities)

# -------------------------------
# 3. ACO Parameters
# -------------------------------
n_ants = 5
n_iterations = 50
alpha = 1   # pheromone importance
beta = 2    # distance importance
rho = 0.1   # evaporation rate
Q = 100

# Initialize pheromone
pheromone = np.ones((n_cities, n_cities))

# -------------------------------
# 4. Path Length Function
# -------------------------------
def path_length(path):
    length = 0
    for i in range(len(path) - 1):
        length += dist_matrix[path[i]][path[i+1]]
    length += dist_matrix[path[-1]][path[0]]  # return to start
    return length

# -------------------------------
# 5. ACO Algorithm
# -------------------------------
best_path = None
best_length = float('inf')

for iteration in range(n_iterations):
    all_paths = []
    all_lengths = []

    for ant in range(n_ants):
        path = [random.randint(0, n_cities - 1)]

        while len(path) < n_cities:
            current = path[-1]
            probabilities = []

            for next_city in range(n_cities):
                if next_city not in path:
                    tau = pheromone[current][next_city] ** alpha
                    eta = (1 / dist_matrix[current][next_city]) ** beta
                    probabilities.append(tau * eta)
                else:
                    probabilities.append(0)

            probabilities = np.array(probabilities)
            probabilities = probabilities / probabilities.sum()

            next_city = np.random.choice(range(n_cities), p=probabilities)
            path.append(next_city)

        length = path_length(path)
        all_paths.append(path)
        all_lengths.append(length)

        if length < best_length:
            best_length = length
            best_path = path

    # -------------------------------
    # 6. Pheromone Evaporation
    # -------------------------------
    pheromone *= (1 - rho)

    # -------------------------------
    # 7. Pheromone Update
    # -------------------------------
    for path, length in zip(all_paths, all_lengths):
        for i in range(len(path) - 1):
            pheromone[path[i]][path[i+1]] += Q / length
        pheromone[path[-1]][path[0]] += Q / length

# -------------------------------
# 8. Output
# -------------------------------
print("Best Path:", best_path)
print("Best Distance:", best_length)

# -------------------------------
# 9. Plot Result
# -------------------------------
best_cities = cities[best_path]
best_cities = np.vstack([best_cities, best_cities[0]])

plt.plot(best_cities[:, 0], best_cities[:, 1], 'bo-')
plt.title("ACO - Shortest Path")
plt.show()