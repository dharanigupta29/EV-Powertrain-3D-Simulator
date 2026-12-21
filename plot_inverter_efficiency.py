
import matplotlib.pyplot as plt

from inverter_model import calculate_inverter_power

dc_power = 52.36

efficiencies = [85, 90, 95, 97, 99]

ac_power_values = []
loss_values = []

for efficiency in efficiencies:

    ac_power, losses = calculate_inverter_power(
        dc_power, efficiency
    )

    ac_power_values.append(ac_power)
    loss_values.append(losses)

# Graph 1: Efficiency vs AC output power
plt.figure(figsize=(8, 5))
plt.plot(efficiencies, ac_power_values, marker="o")
plt.title("Inverter Efficiency vs AC Output Power")
plt.xlabel("Inverter Efficiency (%)")
plt.ylabel("AC Output Power (kW)")
plt.grid(True)
plt.show()

# Graph 2: Efficiency vs Power losses
plt.figure(figsize=(8, 5))
plt.plot(efficiencies, loss_values, marker="o")
plt.title("Inverter Efficiency vs Power Losses")
plt.xlabel("Inverter Efficiency (%)")
plt.ylabel("Power Losses (kW)")
plt.grid(True)
plt.show()
