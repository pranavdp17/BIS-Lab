import numpy as np
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
Y = np.array([0, 0, 0, 1])
def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -50, 50)))
def fitness(p):
    w1, w2, b = p
    output = sigmoid(X[:, 0] * w1 + X[:, 1] * w2 + b)
    return np.mean((Y - output) ** 2)
particles = np.random.uniform(-2, 2, (10, 3))
velocity = np.zeros((10, 3))
best_personal = particles.copy()
best_scores = np.array([fitness(p) for p in particles])
best_global = best_personal[np.argmin(best_scores)].copy()
for i in range(100):
    for j in range(10):
        r1 = np.random.rand(3)
        r2 = np.random.rand(3)
        velocity[j] = (0.5 * velocity[j]
                       + 1.5 * r1 * (best_personal[j] - particles[j])
                       + 1.5 * r2 * (best_global - particles[j]))
        particles[j] = particles[j] + velocity[j]
        score = fitness(particles[j])
        if score < best_scores[j]:
            best_scores[j] = score
            best_personal[j] = particles[j].copy()
    best_global = best_personal[np.argmin(best_scores)].copy()
print("Best weights and bias:", best_global)
print("Final error:", fitness(best_global))
output = sigmoid(X[:, 0] * best_global[0]
                 + X[:, 1] * best_global[1]
                 + best_global[2])
print("Neural Network Predictions:")
print((output >= 0.5).astype(int))