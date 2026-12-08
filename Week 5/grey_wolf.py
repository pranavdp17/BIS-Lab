import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
np.random.seed(42)
X = np.random.rand(300, 3)
y = 4 + 2*X[:, 0] + 3*X[:, 1] - X[:, 2] + np.random.normal(0, 0.3, 300)
y = np.clip(y, 1, 10)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
def fitness(wolf):
    trees = int(wolf[0])
    depth = int(wolf[1])
    model = RandomForestRegressor(
        n_estimators=trees, max_depth=depth, random_state=42
    )
    model.fit(X_train, y_train)
    prediction = model.predict(X_test)
    return mean_squared_error(y_test, prediction)
wolves = np.random.uniform([10, 2], [100, 15], (8, 2))
best_scores = []
best_fitness = float("inf")
for iteration in range(30):
    scores = [fitness(w) for w in wolves]
    order = np.argsort(scores)
    alpha = wolves[order[0]].copy()
    beta = wolves[order[1]].copy()
    delta = wolves[order[2]].copy()
    if scores[order[0]] < best_fitness:
        best_fitness = scores[order[0]]
        best_wolf = alpha.copy()
    a = 2 - 2 * iteration / 30
    for i in range(8):
        positions = []
        for leader in [alpha, beta, delta]:
            A = 2 * a * np.random.rand(2) - a
            C = 2 * np.random.rand(2)
            D = abs(C * leader - wolves[i])
            positions.append(leader - A * D)
        wolves[i] = np.clip(
            np.mean(positions, axis=0), [10, 2], [100, 15]
        )
    best_scores.append(best_fitness)
trees = int(best_wolf[0])
depth = int(best_wolf[1])
model = RandomForestRegressor(
    n_estimators=trees, max_depth=depth, random_state=42
)
model.fit(X_train, y_train)
prediction = model.predict(X_test)
print("Best Number of Trees:", trees)
print("Best Maximum Depth:", depth)
print("Mean Squared Error:", mean_squared_error(y_test, prediction))
print("Actual Ratings:", np.round(y_test[:5], 2))
print("Predicted Ratings:", np.round(prediction[:5], 2))
plt.plot(best_scores)
plt.xlabel("Iterations")
plt.ylabel("Minimum Prediction Error")
plt.title("GWO - Movie Rating Prediction")
plt.show()