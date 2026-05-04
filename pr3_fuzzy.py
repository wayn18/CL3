# Fuzzy Set Operations

# Define fuzzy sets as dictionaries
A = {'x1': 0.5, 'x2': 1.0, 'x3': 0.75}
B = {'x1': 0.6, 'x2': 0.8, 'x3': 0.4}

print("Fuzzy Set A:", A)
print("Fuzzy Set B:", B)

# 1. Union
union = {}
for key in A:
    union[key] = max(A[key], B[key])

print("\nUnion (A ∪ B):", union)

# 2. Intersection
intersection = {}
for key in A:
    intersection[key] = min(A[key], B[key])

print("Intersection (A ∩ B):", intersection)

# 3. Complement of A
complement_A = {}
for key in A:
    complement_A[key] = 1 - A[key]

print("Complement of A:", complement_A)

# 4. Difference (A - B)
difference = {}
for key in A:
    difference[key] = min(A[key], 1 - B[key])

print("Difference (A - B):", difference)

# 5. Cartesian Product (Relation R)
R = {}
for i in A:
    for j in B:
        R[(i, j)] = min(A[i], B[j])

print("\nCartesian Product R (A x B):")
for key, value in R.items():
    print(f"{key}: {value}")

# Define another relation S (just for demo)
S = {
    ('x1', 'y1'): 0.5, ('x1', 'y2'): 0.7,
    ('x2', 'y1'): 0.6, ('x2', 'y2'): 0.8,
    ('x3', 'y1'): 0.9, ('x3', 'y2'): 0.4
}

print("\nRelation S:")
for key, value in S.items():
    print(f"{key}: {value}")

# 6. Max-Min Composition (R o S)
composition = {}

for i in A:
    for k in ['y1', 'y2']:
        values = []
        for j in B:
            if (i, j) in R and (j, k) in S:
                values.append(min(R[(i, j)], S[(j, k)]))
        if values:
            composition[(i, k)] = max(values)

print("\nMax-Min Composition (R o S):")
for key, value in composition.items():
    print(f"{key}: {value}")