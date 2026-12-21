
import matplotlib.pyplot as plt

# Battery parameters
battery_capacity = 60
initial_soc = 80
consumption = 0.15  # kWh/km

# Calculate usable battery energy
usable_energy = battery_capacity * initial_soc / 100

# Generate distance and SOC data
distances = []
soc_values = []

for distance in range(0, 321, 20):

    energy_used = distance * consumption

    remaining_energy = usable_energy - energy_used

    remaining_soc = (remaining_energy / battery_capacity) * 100

    distances.append(distance)
    soc_values.append(max(0, remaining_soc))

# Plot SOC vs Distance
plt.figure(figsize=(8, 5))

plt.plot(distances, soc_values, marker="o", label="Battery SOC")

plt.title("EV Battery SOC vs Driving Distance")
plt.xlabel("Distance (km)")
plt.ylabel("Battery SOC (%)")

plt.grid(True)
plt.legend()

plt.ylim(0, 100)

plt.show()
