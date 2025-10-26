import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

# A loses 2 MB/s to B, B loses 3 MB/s to A
A = np.array([[-2.0, 3.0],
              [ 2.0, -3.0]])

# Initial conditions: 100 MB in each processor
x0 = np.array([100.0, 100.0])

# Time range
t0, tf = 0, 5        # seconds
num_points = 500
t_grid = np.linspace(t0, tf, num_points)

# Solution
X = np.zeros((2, t_grid.size))
for i, t in enumerate(t_grid):
    X[:, i] = expm(A * t) @ x0

x1 = X[0, :]  # Processor A
x2 = X[1, :]  # Processor B

# plot on graph
plt.figure()
plt.plot(t_grid, x1, label="Processor A (x1)", linestyle='-')
plt.plot(t_grid, x2, label="Processor B (x2)", linestyle='--')
plt.axhline(120, linestyle=':', label="Equilibrium A = 120 MB")
plt.axhline(80, linestyle=':', label="Equilibrium B = 80 MB")
plt.xlabel("Time t (seconds)")
plt.ylabel("Data Amount (MB)")
plt.title("Data in Processor A and B Over Time (Asymmetric Flows)")
plt.legend(loc="best")
plt.grid(True)
plt.show()
