
import matplotlib.pyplot as plt

from regenerative_braking import calculate_regenerative_braking

# Vehicle parameters
vehicle_mass = 1500
initial_speed = 60
final_speed = 0

# Different recovery efficiencies
efficiencies = [0, 20, 40, 60, 80, 100]

recovered_energy = []

for efficiency in efficiencies:

    result = calculate_regenerative_braking(
        vehicle_mass,
        initial_speed,
        final_speed,
        efficiency
    )

    braking, recovered, lost = result

    recovered_energy.append(recovered)

# Plot graph
plt.figure(figsize=(8, 5))

plt.plot(
    efficiencies,
    recovered_energy,
    marker="o",
    label="Recovered Energy"
)

plt.title("Regenerative Braking Efficiency vs Recovered Energy")
plt.xlabel("Recovery Efficiency (%)")
plt.ylabel("Recovered Energy (kWh)")

plt.grid(True)
plt.legend()

plt.show()
