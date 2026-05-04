import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# Load dataset (Antigens)
data = load_iris()
X = data.data
y = data.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Normalize (Preprocessing)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# -------------------------------
# AIPR: Create Antibodies (Class Centers)
# -------------------------------
antibodies = {}
for label in np.unique(y_train):
    antibodies[label] = np.mean(X_train[y_train == label], axis=0)

print("Antibodies (Class Centers):")
for k, v in antibodies.items():
    print(f"Class {k}: {v}")

# -------------------------------
# Classification using Affinity (Distance)
# -------------------------------
def classify(sample):
    distances = {}
    for label, center in antibodies.items():
        dist = np.linalg.norm(sample - center)  # Euclidean distance
        distances[label] = dist
    
    # Select class with minimum distance (highest affinity)
    return min(distances, key=distances.get)

# Predict
predictions = []
for sample in X_test:
    predictions.append(classify(sample))

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("\nPredictions:", predictions[:10])
print("Actual:", y_test[:10])
print("\nAccuracy:", accuracy)