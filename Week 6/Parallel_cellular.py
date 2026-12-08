import numpy as np
import matplotlib.pyplot as plt
road = np.zeros(20, dtype=int)
road[[2, 5, 8, 12]] = 1
history = [road.copy()]
for step in range(10):
    new_road = np.zeros(20, dtype=int)
    for i in range(20):
        if road[i] == 1:
            next_cell = (i + 1) % 20
            if road[next_cell] == 0:
                new_road[next_cell] = 1
            else:
                new_road[i] = 1
    road = new_road.copy()
    history.append(road.copy())
plt.figure(figsize=(10, 5))
for i, state in enumerate(history):
    for j in range(20):
        if state[j] == 1:
            plt.scatter(j, i, color='blue')
plt.title("Traffic Simulation using Parallel Cellular Algorithm")
plt.xlabel("Road Cell Position")
plt.ylabel("Time Step")
plt.xticks(range(20))
plt.yticks(range(11))
plt.grid()
plt.show()