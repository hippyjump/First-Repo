import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# 1. Generate white noise
# -------------------------------
np.random.seed(42)  # reproducible
n = 50  # number of points
data = np.random.normal(0, 1, n)  # mean 0, std 1

# -------------------------------
# 2. Plot the white noise
# -------------------------------
plt.plot(data, marker='o', linestyle='-')
plt.title("White Noise")
plt.grid(True)

# -------------------------------
# 3. Save the plot to a file
# -------------------------------
plt.savefig("stationary_ts.png", dpi=300) #dpi stands for dots per inch, 300 is high
plt.show()