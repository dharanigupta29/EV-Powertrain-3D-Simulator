
import matplotlib.pyplot as plt

conditions = ["Flat", "Uphill", "Downhill"]

time_taken = [4.0, 5.1, 3.3]
energy_used = [0.07021, 0.09073, 0.05750]
distance = [35.96, 47.02, 29.21]

# Graph 1: Time comparison
plt.figure(figsize=(8, 5))
plt.bar(conditions, time_taken)
plt.title("EV Acceleration Time Comparison")
plt.xlabel("Road Condition")
plt.ylabel("Time (seconds)")
plt.grid(axis="y")
plt.show()

# Graph 2: Energy comparison
plt.figure(figsize=(8, 5))
plt.bar(conditions, energy_used)
plt.title("EV Energy Consumption Comparison")
plt.xlabel("Road Condition")
plt.ylabel("Energy (kWh)")
plt.grid(axis="y")
plt.show()

# Graph 3: Distance comparison
plt.figure(figsize=(8, 5))
plt.bar(conditions, distance)
plt.title("EV Distance Travelled Comparison")
plt.xlabel("Road Condition")
plt.ylabel("Distance (meters)")
plt.grid(axis="y")
plt.show()
